#!/usr/bin/env python3
"""Editor v1 (estilo frío y general). Compositor cuadro a cuadro en Python.
Uso: python3 editor.py edl.json   (dentro de la carpeta del video)

edl.json:
 dur, fps
 voice: {file, gaps:[[t_insert, seg]]}         -> inserta silencios en la voz (t en tiempo original)
 shots: [{t0,t1, clip|"black", src, frame:1.0-1.7, push:[z0,z1], ox,oy (-1..1),
          ramp:[[t_local, speed],...], punch:[t_abs,...], whip_in:bool}]
 subs:  [{t0,t1, words:[[w, t_abs, key?]]}]     -> subtítulo en y=SUB_Y, palabra por palabra
 big:   [{t0,t1, lines:[[[w,t_abs,key?],...],...]}] -> texto grande a pantalla completa
 music: {file, vol, segs:[[t_out_start, t_out_end, src_start]]}, booms:[[t, gain]], sfx:[[file,t,gain]]
 amb:   [[t0,t1,type,gain]] type rain|wind|tick|traffic|typing
"""
import json, subprocess, sys, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

E = json.load(open(sys.argv[1]))
W, H = 1080, 1920; FPS = E.get('fps', 30); D = E['dur']; NF = int(round(D * FPS)); SR = 44100
SUB_Y = E.get('sub_y', 0.64); REF = E.get('sub_style') in ('ref', 'r5')
HERE = os.path.dirname(os.path.abspath(__file__))
F_SER = os.path.join(HERE, '..', 'fonts', 'InstrumentSerif-Italic.ttf')
F_SUB = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
F_KEY = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
F_BIG = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
ACC = (120, 172, 255); WHITE = (240, 243, 248)

# ---------------- color: tratamiento único ----------------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.47) / (H * 0.6)) ** 2)
VIG = np.clip(1.08 - 0.62 * r ** 2.2, 0.28, 1.0)[..., None].astype(np.float32)
rng = np.random.default_rng(3)
GRAIN = [(rng.standard_normal((H // 2, W // 2)).astype(np.float32)) for _ in range(6)]

NATURAL = E.get('grade') == 'natural'
def color(img, gain, off):
    f = img.astype(np.float32) / 255.0
    f = np.clip(f * gain + off, 0, 1)                         # normaliza exposición por clip
    y = f[..., 0] * 0.299 + f[..., 1] * 0.587 + f[..., 2] * 0.114
    if NATURAL:                                                # gradación natural (R5): color vivo, leve teal/naranja
        y3 = y[..., None]; f = y3 * 0.12 + f * 0.88
        f = f + np.clip(1 - y3 * 2.4, 0, 1) * np.array([-0.012, 0.004, 0.02], np.float32) + np.clip((y3 - 0.55) * 2, 0, 1) * np.array([0.02, 0.008, -0.012], np.float32)
        return np.clip((f - 0.5) * 1.08 + 0.5, 0, 1) * 255
    f = y[..., None] * 0.82 + f * 0.18                          # desatura casi todo
    y = y[..., None]
    shadow = np.clip(1 - y * 2.2, 0, 1); high = np.clip((y - 0.6) * 2.5, 0, 1)
    f = f + shadow * np.array([-0.015, 0.005, 0.045], np.float32) + high * np.array([-0.02, 0.0, 0.025], np.float32)
    f = np.clip((f - 0.5) * 1.16 + 0.5 - 0.015, 0, 1)            # contraste
    return f * 255

def finish(frame, fi):
    g = np.repeat(np.repeat(GRAIN[fi % 6], 2, 0), 2, 1)[..., None]
    return frame * VIG + g * 0.035 * 255

# ---------------- lectura de clips con rampa de velocidad ----------------
def src_dur(path):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                                capture_output=True, text=True).stdout)

def local_to_src(sh, tl):
    """integra la velocidad: devuelve segundos de fuente desde src."""
    ramp = sh.get('ramp') or [[0, 1.0]]
    pts = sorted(ramp); tot = 0.0; steps = 40
    dt = tl / steps if tl > 0 else 0
    for k in range(steps):
        t = (k + 0.5) * dt
        if t <= pts[0][0]: s = pts[0][1]
        elif t >= pts[-1][0]: s = pts[-1][1]
        else:
            for (a, sa), (b, sb) in zip(pts, pts[1:]):
                if a <= t <= b: s = sa + (sb - sa) * (t - a) / (b - a); break
        tot += s * dt
    return tot

class ShotReader:
    def __init__(self, sh):
        self.sh = sh; self.black = sh.get('clip') in ('black', 'color'); self.split = 'split' in sh
        if sh.get('band'): sh['_h'] = int(W / sh.get('band_ratio', 2.0)) // 2 * 2
        self.w, self.h = sh.get('_w', W), sh.get('_h', H)
        if self.split:
            n = len(sh['split']); ph = (H - 10 * (n - 1)) // n // 2 * 2
            self.panels = []
            for k, pn in enumerate(sh['split']):
                pn = dict(pn); pn['t0'] = pn['t']; pn['t1'] = sh['t1']; pn['_w'] = W; pn['_h'] = ph
                self.panels.append((k * (ph + 10), pn, ShotReader(pn)))
            return
        if self.black: return
        m = max(sh.get('frame', 1.0) * max(sh.get('push', [1, 1])), 1.0) * 1.14  # margen para punch
        self.m = m; self.CW, self.CH = int(self.w * m) // 2 * 2, int(self.h * m) // 2 * 2
        path = f"clips_raw/{sh['clip']}.mp4"; sd = src_dur(path)
        need = local_to_src(sh, sh['t1'] - sh['t0']) + 0.2
        src = min(sh.get('src', 0), max(0, sd - need - 0.05))
        self.src = src
        vf = f"fps={FPS},scale={self.CW}:{self.CH}:force_original_aspect_ratio=increase,crop={self.CW}:{self.CH}"
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(src), '-i', path, '-t', str(need + 0.5),
                                   '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        self.idx = -1; self.cur = None; self.fs = self.CW * self.CH * 3
        self.gain, self.off = None, None
    def frame_at(self, src_t):
        want = int(src_t * FPS)
        while self.idx < want:
            b = self.p.stdout.read(self.fs)
            if len(b) < self.fs: break
            self.cur = np.frombuffer(b, np.uint8).reshape(self.CH, self.CW, 3); self.idx += 1
        if self.gain is None and self.cur is not None:
            y = self.cur[::8, ::8].astype(np.float32).mean(2) / 255
            p50, p98 = np.percentile(y, 50), np.percentile(y, 98)
            tgt50, tgt98 = 0.24, 0.80
            g = (tgt98 - tgt50) / max(p98 - p50, 0.08); g = float(np.clip(g, 0.6, 2.2))
            self.gain = g * self.sh.get('expo', 1.0); self.off = float(np.clip(tgt50 - p50 * g, -0.35, 0.2))
        return self.cur
    def close(self):
        if self.split:
            for _, _, r in self.panels: r.close()
        elif not self.black: self.p.kill()

# ---------------- textos ----------------
from PIL import ImageChops
def font(p, s): return ImageFont.truetype(p, s)
FS_SUB = font(F_SUB, 66); FK_SUB = font(F_KEY, 72)
def render_word(w, key, big=False, size=150):
    f = font(F_BIG, size) if big else (FK_SUB if key else FS_SUB)
    outline = isinstance(key, str) and 'o' in key
    col = ACC if (key and key not in ('o',)) else WHITE
    tw = int(f.getlength(w)) + 40; th = int(f.size * 1.45)
    im = Image.new('RGBA', (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if outline:
        d.text((20, int(f.size * 0.12)), w, font=f, fill=(0, 0, 0, 0), stroke_width=max(5, size // 20), stroke_fill=col + (255,))
        al = im.split()[3]
        a = al.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.8))
    else:
        d.text((20, int(f.size * 0.12)), w, font=f, fill=col + (255,))
        al = im.split()[3]
        a1 = al.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(3)).point(lambda v: int(v * 0.85))
        a2 = al.filter(ImageFilter.GaussianBlur(12 if not big else 16)).point(lambda v: min(255, int(v * 1.3)))
        a = ImageChops.lighter(a1, a2)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(a)
    return np.array(Image.alpha_composite(sh, im)).astype(np.float32) / 255.0, f

def layout_line(words, big, size):
    items = []
    for w, t, k in words:
        arr, f = render_word(w, k, big, size); items.append([w, t, k, arr, f])
    space = items[0][4].getlength(' ') * (0.9 if big else 1.0)
    tot = sum(it[3].shape[1] - 40 for it in items) + space * (len(items) - 1)
    return items, tot, space

def norm(x): return (x[0], x[1], x[2] if len(x) > 2 else 0)
SUBS = []
for s in ([] if REF else E.get('subs', [])):
    items, tot, space = layout_line([norm(x) for x in s['words']], False, 66)
    x = (W - tot) / 2; pos = []
    for it in items:
        pos.append((x - 20, it)); x += it[3].shape[1] - 40 + space
    assert pos[0][0] + 20 >= W * 0.08 and x - space <= W * 0.92, ('subtítulo ancho', s)
    SUBS.append((s['t0'], s['t1'], pos))
# ---- estilo "ref" (fichas R1-R3): serif itálica + negrita con brillo azul, resaltador, armado al centro
R5 = E.get('sub_style') == 'r5'; REF = REF or R5
F_SEMI = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
FR_SER = font(F_SEMI if R5 else F_SER, E.get('ref_ser', 86)); FR_KEY = font(F_BIG, E.get('ref_key', 96)); FR_HI = font(F_KEY, E.get('ref_ser', 86) - 6)
FR_IT = font(F_SER, int(E.get('ref_ser', 86) * 1.25))
def render_ref(w, key):
    f = FR_KEY if key == 1 else (FR_HI if key == 'h' else (FR_IT if key == 'i' else FR_SER))
    tw = int(f.getlength(w)) + 60 + 40; th = int(f.size * 1.6); bl = int(f.size * 1.2)
    im = Image.new('RGBA', (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    col = ((120, 170, 255) if R5 else (150, 192, 255)) if key == 1 else WHITE
    d.text((50, bl), w, font=f, fill=col + (255,), anchor='ls')
    al = im.split()[3]
    if key == 1 and not R5:
        g = ImageChops.lighter(al.filter(ImageFilter.GaussianBlur(22)).point(lambda v: min(255, int(v * 3.0))), al.filter(ImageFilter.GaussianBlur(6)).point(lambda v: min(255, int(v * 1.4))))
        glow = Image.new('RGBA', im.size, (70, 130, 255, 0)); glow.putalpha(g)
        sh2 = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh2.putalpha(al.filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(v * 0.6)))
        out = Image.alpha_composite(Image.alpha_composite(glow, sh2), im)
    else:
        sh2 = Image.new('RGBA', im.size, (0, 0, 0, 0))
        sh2.putalpha(al.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.9)))
        out = Image.alpha_composite(sh2, im)
        if E.get('sub_halo'):                                    # halo oscuro amplio: legible sobre fondos blancos
            h = Image.new('RGBA', im.size, (0, 0, 0, 0)); h.putalpha(al.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(14)).point(lambda v: min(255, int(v * 1.6))))
            out = Image.alpha_composite(h, out)
    return np.array(out).astype(np.float32) / 255.0, f, bl

RSUBS = []
if REF:
    for s in E.get('subs', []):
        ws = [norm(x) for x in s['words']]; items = [(w, t, k) + render_ref(w, k) for w, t, k in ws]
        lines = [[]]; maxw = W * 0.80
        for it in items:
            cur = lines[-1]
            if s.get('stack') and cur and (it[2] == 1) != (cur[-1][2] == 1): lines.append([it]); continue
            wid = sum(x[3].shape[1] - 100 for x in cur) + 22 * len(cur) + it[3].shape[1] - 100
            if cur and wid > maxw: lines.append([it])
            else: cur.append(it)
        lh = [max(x[4].size for x in ln) * 1.08 for ln in lines]
        y = H * SUB_Y - sum(lh) / 2; pos = []
        for ln, h in zip(lines, lh):
            tot = sum(x[3].shape[1] - 100 for x in ln) + 22 * (len(ln) - 1); x = (W - tot) / 2; base = y + h * 0.82
            assert x >= W * 0.08, ('sub ref ancho', s)
            for it in ln:
                pos.append((x - 50, base - it[5], it)); x += it[3].shape[1] - 100 + 22
            y += h
        RSUBS.append((s['t0'], s['t1'], pos))

def draw_ref(frame, t, ox, oy):
    for t0, t1, pos in RSUBS:
        if not (t0 <= t < t1): continue
        out = min(1, (t1 - t) / 0.08)
        for x, y, (w, tw, k, arr, f, bl) in pos:
            if t < tw - 0.03: continue
            p = ease((t - tw + 0.03) / 0.12)
            if k == 'h':                                           # resaltador que se pinta de izq. a der.
                hw = (arr.shape[1] - 90) * ease((t - tw) / 0.25)
                y0 = int(y + bl - f.size * 0.78); y1 = int(y + bl + f.size * 0.16); x0 = int(x + 42)
                if hw > 2: frame[y0:y1, x0:int(x0 + hw)] = frame[y0:y1, x0:int(x0 + hw)] * (1 - 0.85 * out) + np.array((38, 92, 210), np.float32) * 0.85 * out
            sc = 1 + (0.0 if R5 else (0.30 if k == 1 else 0.10)) * (1 - ease((t - tw + 0.03) / 0.18))
            a2 = scaled(arr, sc) if sc > 1.002 else arr
            blit(frame, a2, x - (a2.shape[1] - arr.shape[1]) / 2 + ox * 0.4, y - (a2.shape[0] - arr.shape[0]) / 2 + oy * 0.4 + (0 if R5 else 10) * (1 - p), (min(1, p * 2.5) if R5 else p) * out)

# ---- collage de fotos que saltan (R3) y corchetes de enfoque (R2)
POPS = []
for pp in E.get('pops', []):
    im = Image.open(pp['img']).convert('RGBA'); pw = int(W * pp.get('w', 0.5)); ph = int(im.height * pw / im.width)
    im = im.resize((pw, ph), Image.LANCZOS)
    a = np.array(im).astype(np.float32) / 255.0
    if pp.get('grade', True):                                   # mismo tono frío que los clips
        lum = (a[..., 0] * 0.3 + a[..., 1] * 0.59 + a[..., 2] * 0.11)[..., None]
        a[..., :3] = np.clip(lum * np.array([0.90, 0.97, 1.08]) * pp.get('gain', 1.12), 0, 1)
    if pp.get('rot'): a = np.array(Image.fromarray((a * 255).astype(np.uint8)).rotate(pp['rot'], expand=True, resample=Image.BICUBIC)).astype(np.float32) / 255
    sh = Image.fromarray((a[..., 3] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))
    pad = np.zeros((a.shape[0] + 40, a.shape[1] + 40, 4), np.float32); pad[..., 3] = 0
    pad[28:28 + a.shape[0], 24:24 + a.shape[1], 3] = np.array(sh).astype(np.float32) / 255 * 0.7
    top = pad.copy(); top[20:20 + a.shape[0], 20:20 + a.shape[1]] = 0
    al = a[..., 3:4]; region = pad[20:20 + a.shape[0], 20:20 + a.shape[1]]
    region[..., :3] = a[..., :3] * al; region[..., 3:4] = al + region[..., 3:4] * (1 - al)
    region[..., :3] = np.where(region[..., 3:4] > 0, region[..., :3] / np.maximum(region[..., 3:4], 1e-4), 0)
    POPS.append((pp['t'], pp.get('t1', 1e9), pp['x'] * W, pp['y'] * H, pad))
def draw_pops(frame, t):
    for t0, t1, cx, cy, arr in POPS:
        if not (t0 <= t < t1): continue
        q = min(1, (t - t0) / 0.26); sc = 1.0 + 0.14 * math.sin(q * math.pi) * (1 - q * 0.3) if q < 1 else 1.0
        sc *= 0.55 + 0.45 * ease(q / 0.6); out = min(1, (t1 - t) / 0.1)
        if t1 < 1e8: sc *= 1 + 0.05 * (t - t0) / max(t1 - t0, 0.1)          # leve zoom mientras está en pantalla
        a2 = scaled(arr, sc) if abs(sc - 1) > 0.002 else arr
        blit(frame, a2, cx - a2.shape[1] / 2, cy - a2.shape[0] / 2, min(1, q * 3) * out)
def draw_brackets(frame, t):
    for t0, t1, cx, cy, bw, bh in E.get('brackets', []):
        if not (t0 <= t < t1): continue
        q = ease((t - t0) / 0.2); s = 1.18 - 0.18 * q; a = q * min(1, (t1 - t) / 0.1)
        w2, h2 = bw * W * s / 2, bh * H * s / 2; L = int(min(w2, h2) * 0.35); th = 6
        x0, x1, y0, y1 = int(cx * W - w2), int(cx * W + w2), int(cy * H - h2), int(cy * H + h2)
        for (xa, ya, dx, dy) in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
            for rx0, rx1, ry0, ry1 in [(min(xa, xa + dx * L), max(xa, xa + dx * L), min(ya, ya + dy * th), max(ya, ya + dy * th)),
                                       (min(xa, xa + dx * th), max(xa, xa + dx * th), min(ya, ya + dy * L), max(ya, ya + dy * L))]:
                frame[max(ry0, 0):ry1, max(rx0, 0):rx1] = frame[max(ry0, 0):ry1, max(rx0, 0):rx1] * (1 - a) + 245 * a

BIGS = []
for b in E.get('big', []):
    size = b.get('size', 150); lines = []
    lh = int(size * 1.08); y0 = H * b.get('y', 0.45) - lh * len(b['lines']) / 2
    for li, ln in enumerate(b['lines']):
        items, tot, space = layout_line([norm(x) for x in ln], True, size)
        x = (W - tot) / 2
        assert x >= W * 0.08 - 1, ('texto grande ancho', ln, tot)
        for it in items:
            lines.append((x - 20, y0 + li * lh, it)); x += it[3].shape[1] - 40 + space
    BIGS.append((b['t0'], b['t1'], lines, b.get('dim', 0.55), b.get('slam', True)))

def blit(frame, arr, x, y, alpha):
    h, w = arr.shape[:2]; x = int(round(x)); y = int(round(y))
    x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return
    a = arr[y0 - y:y1 - y, x0 - x:x1 - x]
    al = a[..., 3:4] * alpha
    frame[y0:y1, x0:x1] = frame[y0:y1, x0:x1] * (1 - al) + a[..., :3] * 255 * al

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def scaled(arr, sc):
    im = Image.fromarray((arr * 255).astype(np.uint8)); nw = max(1, int(im.width * sc)); nh = max(1, int(im.height * sc))
    return np.array(im.resize((nw, nh), Image.BILINEAR)).astype(np.float32) / 255

def draw_text(frame, t, ox, oy):
    for t0, t1, lines, dim, slam in BIGS:
        if t0 <= t < t1:
            frame *= (1 - dim * ease((t - t0) / 0.15))
            for x, y, (w, tw, k, arr, f) in lines:
                if t < tw - 0.02: continue
                p = ease((t - tw + 0.02) / (0.11 if slam else 0.14)); out = min(1, (t1 - t) / 0.12)
                sc = 1 + (0.55 if slam else 0.06) * (1 - p)
                a2 = scaled(arr, sc) if sc > 1.002 else arr
                blit(frame, a2, x - (a2.shape[1] - arr.shape[1]) / 2 + ox, y - (a2.shape[0] - arr.shape[0]) / 2 + oy,
                     min(1, p * 1.6) * out)
    for t0, t1, pos in SUBS:
        if t0 <= t < t1:
            out = min(1, (t1 - t) / 0.1)
            for x, (w, tw, k, arr, f) in pos:
                if t < tw - 0.03: continue
                p = ease((t - tw + 0.03) / 0.13)
                y = H * SUB_Y - arr.shape[0] / 2 + 10 * (1 - p) - (4 if k else 0)
                if k:
                    sc = 1 + 0.28 * (1 - ease((t - tw + 0.03) / 0.18))
                    a2 = scaled(arr, sc) if sc > 1.002 else arr
                    blit(frame, a2, x - (a2.shape[1] - arr.shape[1]) / 2 + ox * 0.4, y - (a2.shape[0] - arr.shape[0]) / 2 + oy * 0.4, p * out)
                    uw = (arr.shape[1] - 40) * ease((t - tw) / 0.22); uy = int(H * SUB_Y + arr.shape[0] * 0.30)
                    if uw > 2:
                        frame[uy:uy + 5, int(x + 20):int(x + 20 + uw)] = frame[uy:uy + 5, int(x + 20):int(x + 20 + uw)] * (1 - out) + np.array(ACC, np.float32) * out
                else:
                    blit(frame, arr, x + ox * 0.4, y + oy * 0.4, p * out)

# ---------------- efectos ----------------
IMPACTS = E.get('impacts', [[t, 1.0] for t, g in E.get('booms', [])])
def impact_state(t):
    sx = sy = chroma = flash = 0.0; zp = 1.0
    for ti, st in IMPACTS:
        dt = t - ti
        if 0 <= dt < 0.6:
            dec = math.exp(-dt * 9)
            sx += st * 26 * dec * math.sin(dt * 83 + ti * 7); sy += st * 20 * dec * math.cos(dt * 71 + ti * 3)
            chroma += st * 14 * math.exp(-dt * 10); flash = max(flash, st * 0.38 * max(0, 1 - dt / 0.1))
            zp *= 1 + 0.05 * st * math.exp(-dt * 8)
    for pt in PUNCHES:
        dt = t - pt
        if 0 <= dt < 0.3: chroma += 5 * (1 - dt / 0.3)
    return sx, sy, chroma, flash, zp
PUNCHES = [p for s in E['shots'] for p in s.get('punch', [])]

def chroma_fx(frame, k):
    k = int(round(k))
    if k < 1: return frame
    out = frame.copy(); out[..., 0] = np.roll(frame[..., 0], k, 1); out[..., 2] = np.roll(frame[..., 2], -k, 1)
    return out

def glitch_fx(frame, t, amt):
    r = np.random.default_rng(int(t * 1000)); out = chroma_fx(frame, 18 * amt)
    for _ in range(int(6 + 8 * amt)):
        y0 = int(r.integers(0, H - 40)); hh = int(r.integers(8, 90)); dx = int(r.integers(-90, 90) * amt)
        out[y0:y0 + hh] = np.roll(out[y0:y0 + hh], dx, 1)
        if r.random() < 0.3: out[y0:y0 + hh] = out[y0:y0 + hh] * 0.6 + np.array([40, 70, 140], np.float32) * 0.4
    return out

LEAK_BASE = None
def leak_fx(frame, p):
    global LEAK_BASE
    if LEAK_BASE is None:
        ly, lx = np.mgrid[0:H // 8, 0:W // 8].astype(np.float32)
        LEAK_BASE = (ly, lx)
    ly, lx = LEAK_BASE; cx = (-0.3 + 1.6 * p) * W / 8; cy = (0.3 + 0.3 * p) * H / 8
    g = np.exp(-(((lx - cx) / (W / 8 * 0.35)) ** 2 + ((ly - cy) / (H / 8 * 0.5)) ** 2))
    a = math.sin(math.pi * p)
    g = np.array(Image.fromarray((g * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255
    return frame + g[..., None] * np.array([110, 160, 255], np.float32) * a * 0.75

# lluvia en el cristal: textura vertical que cae
r3 = np.random.default_rng(5); RAIN = np.zeros((H * 2, W), np.float32)
for _ in range(900):
    x = int(r3.integers(0, W)); y = int(r3.integers(0, H * 2 - 140)); ln = int(r3.integers(30, 130)); a = float(r3.uniform(0.25, 1))
    RAIN[y:y + ln, x] = np.linspace(0, a, ln)
RAIN = np.array(Image.fromarray((RAIN * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32) / 255

def in_ranges(t, rs):
    for r_ in rs:
        if r_[0] <= t < r_[1]: return r_
    return None

def render_clip(rd, sh, t, fi, w, h, shk, zp):
    tl = t - sh['t0']; src = local_to_src(sh, tl)
    img = rd.frame_at(src)
    if img is None: return np.zeros((h, w, 3), np.float32)
    d = sh['t1'] - sh['t0']; z0, z1 = sh.get('push', [1.0, 1.06])
    z = sh.get('frame', 1.0) * (z0 + (z1 - z0) * (tl / max(d, 1e-3))) * zp
    for pt in sh.get('punch', []):
        if t >= pt: z *= 1 + 0.10 * ease((t - pt) / 0.18)
    z = min(max(z, 1.0), rd.m)
    cw = min(w * rd.m / z, rd.CW); ch = min(h * rd.m / z, rd.CH)
    hx = 0 if sh.get('still') else 5 * math.sin(t * 2.3 + sh['t0']) + 3 * math.sin(t * 5.1)
    hy = 0 if sh.get('still') else 4 * math.cos(t * 1.9 + sh['t0']) + 2 * math.sin(t * 4.3)
    cx = rd.CW / 2 + sh.get('ox', 0) * (rd.CW - cw) / 2 + (shk[0] + hx) * cw / w
    cy = rd.CH / 2 + sh.get('oy', 0) * (rd.CH - ch) / 2 + (shk[1] + hy) * ch / h
    cx = min(max(cx, cw / 2), rd.CW - cw / 2); cy = min(max(cy, ch / 2), rd.CH - ch / 2)
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    im = Image.fromarray(img).resize((w, h), Image.BILINEAR, box=box)
    return color(np.asarray(im), rd.gain, rd.off)

# ---------------- render de video ----------------
shots = E['shots']
for i, s in enumerate(shots):
    assert abs(s['t0'] - (shots[i - 1]['t1'] if i else 0)) < 1e-6, ('hueco entre planos', i)
if '--solo-audio' not in sys.argv:
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', 'edit_mudo.mp4'],
                          stdin=subprocess.PIPE)
    cur_i = -1; rd = None
    for fi in range(NF):
        t = fi / FPS
        while cur_i + 1 < len(shots) and t >= shots[cur_i + 1]['t0']:
            if rd: rd.close()
            cur_i += 1; rd = ShotReader(shots[cur_i])
        sh = shots[cur_i]
        sx, sy, chroma, flash, zp = impact_state(t)
        if rd.black:
            frame = np.zeros((H, W, 3), np.float32) + np.array(sh.get('rgb', [0, 0, 0]), np.float32)
        elif rd.split:
            frame = np.zeros((H, W, 3), np.float32)
            for y0, pn, prd in rd.panels:
                if t < pn['t']: continue
                p = ease((t - pn['t']) / 0.28); ph = pn['_h']
                pf = render_clip(prd, pn, t, fi, W, ph, (sx, sy), zp)
                dx = int((1 - p) * W * (1 if (y0 // max(ph, 1)) % 2 == 0 else -1))
                pf = np.roll(pf, dx, 1)
                if dx > 0: pf[:, :dx] = 0
                elif dx < 0: pf[:, dx:] = 0
                frame[y0:y0 + ph] = pf
        elif sh.get('band'):                                      # plano de cine: banda 2:1 con negro arriba/abajo
            frame = np.zeros((H, W, 3), np.float32); bh = rd.h; y0 = int(H * sh.get('band_y', 0.40) - bh / 2)
            frame[y0:y0 + bh] = render_clip(rd, sh, t, fi, W, bh, (sx * 0.5, sy * 0.5), zp)
        elif sh.get('card'):                                      # tarjeta inclinada sobre el mismo plano desenfocado (R5)
            full = render_clip(rd, sh, t, fi, W, H, (sx, sy), zp)
            bg = Image.fromarray(np.clip(full, 0, 255).astype(np.uint8)).resize((W // 8, H // 8), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
            frame = np.asarray(bg).astype(np.float32) * 0.55
            q = ease((t - sh['t0']) / 0.3); cs = sh.get('card_scale', 0.66) * (0.9 + 0.1 * q)
            cw, ch = int(W * cs), int(H * cs * 0.62)
            crop = Image.fromarray(np.clip(full, 0, 255).astype(np.uint8)).resize((cw, int(cw * H / W)), Image.BILINEAR)
            top = (crop.height - ch) // 2; crop = crop.crop((0, top, cw, top + ch)).convert('RGBA')
            crop = crop.rotate(sh.get('card_rot', -4) * (0.6 + 0.4 * q), expand=True, resample=Image.BICUBIC)
            ca = np.asarray(crop).astype(np.float32) / 255
            shd = np.zeros_like(ca); shd[..., 3] = np.asarray(Image.fromarray((ca[..., 3] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(18))).astype(np.float32) / 255 * 0.8
            blit(frame, shd, (W - ca.shape[1]) / 2 + 10, H * sh.get('card_y', 0.45) - ca.shape[0] / 2 + 16, q)
            blit(frame, ca, (W - ca.shape[1]) / 2, H * sh.get('card_y', 0.45) - ca.shape[0] / 2, 1.0)
        else:
            frame = render_clip(rd, sh, t, fi, W, H, (sx, sy), zp)
        for s2 in shots:                                          # motion blur en whip
            if s2.get('whip_in') and abs(t - s2['t0']) < 4 / FPS + 1e-6:
                k = 1 - abs(t - s2['t0']) * FPS / 4.5; n = 7; sh_px = int(150 * k)
                acc = np.zeros_like(frame)
                for j in range(n): acc += np.roll(frame, int((j - n / 2) * sh_px / n), axis=1)
                frame = acc / n
        if in_ranges(t, E.get('rain_fx', [])):
            off = int((t * 1400) % H); frame += RAIN[H - off:2 * H - off, :, None] * 255 * 0.16
        lk = in_ranges(t, E.get('leaks', []))
        if lk: frame = leak_fx(frame, (t - lk[0]) / (lk[1] - lk[0]))
        draw_pops(frame, t)
        frame = finish(frame, fi)
        draw_brackets(frame, t)
        draw_text(frame, t, sx * 0.6, sy * 0.6)
        draw_ref(frame, t, sx * 0.6, sy * 0.6)
        if chroma > 0.5: frame = chroma_fx(frame, chroma)
        gl = in_ranges(t, E.get('glitch', []))
        if gl: frame = glitch_fx(frame, t, 1 - (t - gl[0]) / (gl[1] - gl[0]) * 0.5)
        if in_ranges(t, E.get('invert', [])): frame = 255 - np.clip(frame, 0, 255)
        if flash > 0: frame = frame + (255 - frame) * flash
        for b in E.get('bars', []):                               # barras de cine
            if b[0] <= t < b[1]:
                bh = int(H * 0.085 * ease(min((t - b[0]) / 0.35, (b[1] - t) / 0.35)))
                if bh > 0: frame[:bh] = 0; frame[H - bh:] = 0
        ff.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
        if fi % 150 == 0: print('cuadro', fi, '/', NF, flush=True)
    rd.close(); ff.stdin.close(); ff.wait()

# ---------------- audio ----------------
def load(path):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()
N = int(D * SR)
v = load(E['voice']['file'])
parts = []; last = 0
for tg, seg in sorted(E['voice'].get('gaps', [])):
    parts += [v[int(last * SR):int(tg * SR)], np.zeros((int(seg * SR), 2), np.float32)]; last = tg
parts.append(v[int(last * SR):]); v = np.concatenate(parts)
voice = np.zeros((N, 2), np.float32); voice[:min(N, len(v))] = v[:N]
voice /= max(1e-6, np.abs(voice).max()); voice *= 0.7
env = np.abs(voice).mean(1); k = int(0.05 * SR)
env = np.convolve(env, np.ones(k) / k, 'same'); env = env / max(env.max(), 1e-6)
from scipy.ndimage import maximum_filter1d
env = maximum_filter1d(env, int(0.25 * SR)); env = np.convolve(env, np.ones(int(0.12 * SR)) / int(0.12 * SR), 'same')
duck = 1 - 0.62 * np.clip(env * 3, 0, 1)
m = E['music']; mus = load(m['file']); music = np.zeros((N, 2), np.float32)
for a0, a1, s0 in m['segs']:
    n = int((a1 - a0) * SR); seg = mus[int(s0 * SR):int(s0 * SR) + n]
    fade = np.ones(len(seg), np.float32); fi_ = min(int(0.04 * SR), len(seg)); fo = min(int(m.get('fade_out', 0.25) * SR), len(seg))
    fade[:fi_] = np.linspace(0, 1, fi_); fade[-fo:] *= np.linspace(1, 0, fo)
    music[int(a0 * SR):int(a0 * SR) + len(seg)] += seg * fade[:, None]
music *= m['vol'] * duck[:, None]
fx = np.zeros((N, 2), np.float32)
def add(arr, t, g):
    i = int(t * SR)
    if i < 0: arr = arr[-i:]; i = 0
    arr = arr[:N - i]; fx[i:i + len(arr)] += arr * g
cache = {}
for f, t, g in E.get('sfx', []):
    if f not in cache: a = load(f); cache[f] = a / max(1e-6, np.abs(a).max())
    add(cache[f], t, g)
from scipy.signal import butter, lfilter
r2 = np.random.default_rng(11)
for t0, t1, typ, g in E.get('amb', []):
    n = int((t1 - t0) * SR)
    if typ == 'rain':
        b, a = butter(2, [800 / (SR / 2), 7000 / (SR / 2)], 'band'); x = lfilter(b, a, r2.standard_normal((n, 2)), axis=0)
        dr = (r2.random((n, 2)) > 0.9994) * r2.standard_normal((n, 2)) * 4; x = x / np.abs(x).max() + lfilter(b, a, dr, axis=0) * 0.6
    elif typ == 'wind':
        b, a = butter(2, 380 / (SR / 2), 'low'); x = lfilter(b, a, r2.standard_normal((n, 2)), axis=0)
        x = x / np.abs(x).max() * (0.6 + 0.4 * np.sin(np.linspace(0, 3, n)))[:, None]
    elif typ == 'tick':
        x = np.zeros((n, 2), np.float32); c = load('sfx/click.wav'); c = c / np.abs(c).max()
        step = E.get('tick_rate', 0.5)
        for j in range(int((t1 - t0) / step)):
            i = int(j * step * SR); seg = c[:n - i]; x[i:i + len(seg)] += seg * (1 if j % 2 else 0.8)
    elif typ == 'traffic':
        b, a = butter(2, [60 / (SR / 2), 900 / (SR / 2)], 'band'); x = lfilter(b, a, r2.standard_normal((n, 2)), axis=0)
        x = x / np.abs(x).max() * (0.7 + 0.3 * np.sin(np.linspace(0, 9, n)))[:, None]
    elif typ == 'typing':
        tp = load('sfx/typing.wav'); x = tp[:n] / np.abs(tp).max()
        if len(x) < n: x = np.pad(x, ((0, n - len(x)), (0, 0)))
    elif typ == 'riser':
        tt = np.arange(n) / SR; nz = r2.standard_normal((n, 2)); x = np.zeros((n, 2))
        for j in range(8):
            fc = 300 * (12 ** ((j + 0.5) / 8)); b, a = butter(2, [fc * 0.8 / (SR / 2), min(fc * 1.25, 18000) / (SR / 2)], 'band')
            seg = slice(j * n // 8, n); x[seg] += lfilter(b, a, nz[seg], axis=0) * ((j + 1) / 8)
        x = x / np.abs(x).max() * (tt / tt[-1])[:, None] ** 2
        x[-int(0.01 * SR):] *= np.linspace(1, 0, int(0.01 * SR))[:, None]
        add(x.astype(np.float32), t0, g); continue
    else: continue
    fl = min(int(0.3 * SR), n // 3); w_ = np.ones(n, np.float32); w_[:fl] = np.linspace(0, 1, fl); w_[-fl:] = np.linspace(1, 0, fl)
    add((x * w_[:, None]).astype(np.float32), t0, g)
for t, g in E.get('booms', []):
    nn = int(SR * 2.4); tt = np.arange(nn) / SR; f = 50 * np.exp(-tt * 1.3) + 36
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 2.0); add(np.stack([x, x], 1).astype(np.float32), t, g)
mix = voice + music + fx
mix.astype(np.float32).tofile('mix.f32')
a1 = subprocess.run(['ffmpeg', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', 'mix.f32', '-af',
                     'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(a1[a1.rfind('{'):a1.rfind('}') + 1])
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
      f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'edit_mudo.mp4', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', 'mix.f32',
                '-af', ln, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '23', '-maxrate', '4M', '-bufsize', '8M',
                '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-t', str(D), '-movflags', '+faststart',
                E.get('out', 'final_v2.mp4')], check=True)
print('OK', E.get('out', 'final_v2.mp4'))
