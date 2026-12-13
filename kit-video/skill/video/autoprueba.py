#!/usr/bin/env python3
"""Pruebas reales de capacidades de video usando solo lo ya instalado (sin red).
Uso: python3 pruebas_video.py <carpeta_salida>"""
import json, re, subprocess, sys, time
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
FONT = subprocess.run(["fc-match", "-f", "%{file}", "Inter:bold"], capture_output=True, text=True).stdout.strip()
SRC = OUT / "fuente.mp4"
ASS = OUT / "subs.ass"
ST = {}
RESULTS = []


def sh(cmd, **kw):
    return subprocess.run([str(c) for c in cmd], capture_output=True, **kw)


def ff(*args):
    p = sh(["ffmpeg", "-hide_banner", "-y", "-loglevel", "error", *args], text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.strip()[-500:])


def info(path):
    p = sh(["ffprobe", "-v", "error", "-show_entries",
            "format=duration:stream=codec_type,codec_name,width,height", "-of", "json", path], text=True)
    j = json.loads(p.stdout)
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), {})
    return float(j["format"].get("duration", 0)), v.get("width"), v.get("height"), v.get("codec_name"), a.get("codec_name")


def enc(*extra):
    return ["-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", *extra]


def mean_vol(path, ss, t):
    p = sh(["ffmpeg", "-hide_banner", "-ss", ss, "-t", t, "-i", path, "-af", "volumedetect", "-vn", "-f", "null", "-"], text=True)
    m = re.search(r"mean_volume: (-?[0-9.]+|-inf) dB", p.stderr)
    return -120.0 if (not m or m.group(1) == "-inf") else float(m.group(1))


def top_atoms(path):
    names = []
    with open(path, "rb") as f:
        while True:
            h = f.read(8)
            if len(h) < 8:
                break
            size, typ = int.from_bytes(h[:4], "big"), h[4:8].decode("latin1")
            hdr = 8
            if size == 1:
                size, hdr = int.from_bytes(f.read(8), "big"), 16
            names.append(typ)
            if size == 0:
                break
            f.seek(size - hdr, 1)
    return names


def run(name, fn):
    t0 = time.time()
    try:
        ok, det = fn()
    except Exception as e:  # noqa
        ok, det = False, f"ERROR: {e}"
    RESULTS.append({"prueba": name, "ok": bool(ok), "detalle": det, "seg": round(time.time() - t0, 1)})


def dt(text, color):
    return (f"drawtext=fontfile={FONT}:text='{text}':fontsize=64:fontcolor={color}:"
            "x=(w-tw)/2:y=(h-th)/2:box=1:boxcolor=black@0.6:boxborderw=24")


# ---------- 1. Fuente sintética: 3 escenas (cortes en 4s y 8s), texto, audio con silencios ----------
def gen_source():
    aexpr = "if(between(t,3,5)+between(t,9,10),0,0.3*sin(2*PI*(440+220*floor(t/4))*t))"
    ff("-f", "lavfi", "-i", "color=c=0x1E3A8A:s=1280x720:r=30:d=4",
       "-f", "lavfi", "-i", "testsrc2=s=1280x720:r=30:d=4",
       "-f", "lavfi", "-i", "color=c=0x7C2D12:s=1280x720:r=30:d=4",
       "-f", "lavfi", "-i", f"aevalsrc='{aexpr}':s=48000:d=12",
       "-filter_complex",
       f"[0]{dt('ESCENA 1 - HOLA JUAN', 'white')}[a];[1]{dt('ESCENA 2 - OFERTA 2X1', 'yellow')}[b];"
       f"[2]{dt('ESCENA 3 - FIN', 'white')}[c];[a][b][c]concat=n=3:v=1:a=0[v]",
       "-map", "[v]", "-map", "3:a", *enc("-g", "30", "-c:a", "aac", "-b:a", "128k"), SRC)
    d, w, h, vc, ac = info(SRC)
    return abs(d - 12) < 0.15 and (w, h) == (1280, 720) and ac == "aac", f"{d:.2f}s {w}x{h} {vc}/{ac}"


# ---------- 2. Cortes de escena ----------
def scenes():
    p = sh(["ffmpeg", "-hide_banner", "-i", SRC, "-vf", "select='gt(scene,0.3)',showinfo", "-an", "-f", "null", "-"], text=True)
    cuts = [round(float(x), 2) for x in re.findall(r"pts_time:([0-9.]+)", p.stderr)]
    ST["cuts"] = cuts
    ok = len(cuts) == 2 and abs(cuts[0] - 4) < 0.05 and abs(cuts[1] - 8) < 0.05
    return ok, f"cortes en {cuts} s (esperado 4.0 y 8.0)"


# ---------- 3. Silencios ----------
def silences():
    p = sh(["ffmpeg", "-hide_banner", "-i", SRC, "-af", "silencedetect=noise=-40dB:d=0.5", "-vn", "-f", "null", "-"], text=True)
    st = [float(x) for x in re.findall(r"silence_start: (-?[0-9.]+)", p.stderr)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", p.stderr)]
    sil = list(zip(st, en)); ST["sil"] = sil
    flat = [v for pair in sil for v in pair]
    ok = len(sil) == 2 and all(abs(a - b) < 0.15 for a, b in zip(flat, [3, 5, 9, 10]))
    return ok, "silencios " + ", ".join(f"{a:.2f}-{b:.2f}s" for a, b in sil) + " (esperado 3-5 y 9-10)"


# ---------- 4. Hoja de contacto (para que Claude "vea") ----------
def contact():
    out = OUT / "hoja_contacto.png"
    ff("-i", SRC, "-vf",
       f"fps=1,scale=384:-2,drawtext=fontfile={FONT}:text='%{{pts\\:hms}}':x=8:y=8:fontsize=22:"
       "fontcolor=white:box=1:boxcolor=black@0.7:boxborderw=6,tile=4x3:padding=6:margin=6",
       "-frames:v", "1", out)
    return out.exists(), "12 fotogramas (1 por segundo) con su tiempo, en una sola imagen"


# ---------- 5. OCR + fotograma exacto ----------
def ocr():
    import cv2, pytesseract
    cap = cv2.VideoCapture(str(SRC)); fps = cap.get(cv2.CAP_PROP_FPS) or 30

    def ocr_img(fr):
        h = fr.shape[0]
        g = cv2.cvtColor(fr[h // 2 - 80:h // 2 + 80], cv2.COLOR_BGR2GRAY)
        return " ".join(pytesseract.image_to_string(g, config="--psm 7").split())

    per_sec = {}
    for s in range(12):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(s * fps + fps // 2)); ok_, fr = cap.read()
        per_sec[s] = ocr_img(fr) if ok_ else ""
    secs = [s for s, t in per_sec.items() if "OFERTA" in t.upper()]
    first = None
    if secs:
        start = int((secs[0] - 1) * fps)
        cap.set(cv2.CAP_PROP_POS_FRAMES, start)
        for i in range(start, int(secs[0] * fps + fps)):
            ok_, fr = cap.read()
            if not ok_:
                break
            if "OFERTA" in ocr_img(fr).upper():
                first = i
                break
    ok = secs == [4, 5, 6, 7] and first is not None and abs(first - 120) <= 1
    tfirst = f"{first / fps:.3f}s" if first is not None else "?"
    return ok, f"'OFERTA' visible en los segundos {secs}; primer fotograma {first} (= {tfirst}); lectura s5: «{per_sec.get(5, '')}»"


# ---------- 6. Sincronía imagen-sonido ----------
def av_sync():
    import numpy as np

    def change_time(path):
        raw = sh(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"]).stdout
        x = np.frombuffer(raw, dtype=np.int16).astype(np.float32)
        win = 320; n = len(x) // win
        fr = np.zeros(n)
        for i in range(n):
            seg = x[i * win:(i + 1) * win]
            if np.abs(seg).mean() > 50:
                sp = np.abs(np.fft.rfft(seg * np.hanning(win), n=4096))
                fr[i] = np.argmax(sp) * 16000 / 4096
        for i in range(int(6 / 0.02), n - 1):
            if abs(fr[i] - 660) < 40 and abs(fr[i + 1] - 880) < 40:
                return (i + 1) * 0.02
        return None

    delayed = OUT / "audio_retrasado.mp4"
    ff("-i", SRC, "-c:v", "copy", "-af", "adelay=200:all=1", "-c:a", "aac", delayed)
    cut = ST.get("cuts", [4.0, 8.0])[-1]
    o0 = (change_time(SRC) - cut) * 1000
    o1 = (change_time(delayed) - cut) * 1000
    ok = abs(o0) <= 40 and abs(o1 - 200) <= 40
    return ok, f"desfase medido: original {o0:+.0f} ms; copia con audio retrasado {o1:+.0f} ms (esperado 0 y +200)"


# ---------- 7. Quitar silencios ----------
def cut_silences():
    d = 12.0; keep = []; cur = 0.0
    for a, b in ST["sil"]:
        if a - cur > 0.05:
            keep.append((cur, a))
        cur = b
    if d - cur > 0.05:
        keep.append((cur, d))
    n = len(keep)
    fc = (f"[0:v]split={n}" + "".join(f"[v{i}i]" for i in range(n)) + ";"
          + f"[0:a]asplit={n}" + "".join(f"[a{i}i]" for i in range(n)) + ";"
          + "".join(f"[v{i}i]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];"
                    f"[a{i}i]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}];" for i, (a, b) in enumerate(keep))
          + "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]")
    out = OUT / "sin_silencios.mp4"
    ff("-i", SRC, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", *enc("-c:a", "aac"), out)
    dd = info(out)[0]; exp = sum(b - a for a, b in keep)
    return abs(dd - exp) < 0.15, f"12s -> {dd:.2f}s (esperado ~{exp:.2f}s)"


# ---------- 8. Velocidad ----------
def speed():
    out = OUT / "velocidad_1_5x.mp4"
    ff("-i", SRC, "-filter_complex", "[0:v]setpts=PTS/1.5[v];[0:a]atempo=1.5[a]", "-map", "[v]", "-map", "[a]",
       *enc("-c:a", "aac"), out)
    dd = info(out)[0]
    return abs(dd - 8) < 0.15, f"12s a 1.5x -> {dd:.2f}s (esperado 8s)"


# ---------- 9. Zoom ----------
def zoom():
    out = OUT / "zoom.mp4"
    ff("-i", SRC, "-t", "4", "-vf",
       "zoompan=z='min(1+0.004*on,1.35)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1280x720:fps=30",
       "-an", *enc(), out)
    ff("-ss", "0.1", "-i", out, "-frames:v", "1", OUT / "zoom_ini.png")
    ff("-ss", "3.6", "-i", out, "-frames:v", "1", OUT / "zoom_fin.png")
    d, w, h, _, _ = info(out)
    return (w, h) == (1280, 720) and abs(d - 4) < 0.15, f"zoom progresivo 1.0->1.35 ({w}x{h}, {d:.2f}s)"


# ---------- 10. Transición ----------
def transition():
    out = OUT / "transicion.mp4"
    fc = ("[0:v]split=2[x1][x2];[x1]trim=0:4,setpts=PTS-STARTPTS[v1];[x2]trim=4:8,setpts=PTS-STARTPTS[v2];"
          "[v1][v2]xfade=transition=slideleft:duration=0.5:offset=3.5[v];"
          "[0:a]asplit=2[y1][y2];[y1]atrim=0:4,asetpts=PTS-STARTPTS[a1];[y2]atrim=4:8,asetpts=PTS-STARTPTS[a2];"
          "[a1][a2]acrossfade=d=0.5[a]")
    ff("-i", SRC, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", *enc("-c:a", "aac"), out)
    ff("-ss", "3.75", "-i", out, "-frames:v", "1", OUT / "transicion_mitad.png")
    dd = info(out)[0]
    return abs(dd - 7.5) < 0.15, f"transicion 'slide' de 0.5s: {dd:.2f}s (esperado 7.5s)"


# ---------- 11. Miniatura ----------
def thumbnail():
    out = OUT / "miniatura.jpg"
    ff("-ss", "5.5", "-i", SRC, "-frames:v", "1", "-vf",
       f"eq=saturation=1.4:contrast=1.1,drawtext=fontfile={FONT}:text='¡2X1 SOLO HOY!':fontsize=120:"
       "fontcolor=yellow:borderw=10:bordercolor=black:x=(w-tw)/2:y=h*0.10", "-q:v", "2", out)
    _, w, h, _, _ = info(out)
    return (w, h) == (1280, 720), f"JPG {w}x{h} con titulo grande"


# ---------- 12. Vertical 9:16 + subtitulos animados + logo + musica + SFX -> MP4 ----------
ASS_TEXT = r"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Centro,Inter,80,&H0000E6FF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,7,3,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.40,0:00:01.30,Centro,,0,0,0,,{\pos(540,1400)\fad(60,60)\fscx80\fscy80\t(0,120,\fscx108\fscy108)\t(120,220,\fscx100\fscy100)}{\k45}HOLA {\k45}JUAN
Dialogue: 0,0:00:01.30,0:00:03.00,Centro,,0,0,0,,{\pos(540,1400)\fad(60,60)\fscx80\fscy80\t(0,120,\fscx108\fscy108)\t(120,220,\fscx100\fscy100)}{\k40}ESTO {\k30}ES {\k30}UNA {\k70}PRUEBA
Dialogue: 0,0:00:04.20,0:00:06.00,Centro,,0,0,0,,{\pos(540,1400)\fad(60,60)\fscx80\fscy80\t(0,120,\fscx108\fscy108)\t(120,220,\fscx100\fscy100)}{\k90}OFERTA {\k90}2X1
Dialogue: 0,0:00:06.00,0:00:07.80,Centro,,0,0,0,,{\pos(540,1400)\fad(60,60)\fscx80\fscy80\t(0,120,\fscx108\fscy108)\t(120,220,\fscx100\fscy100)}{\k90}SOLO {\k90}HOY
Dialogue: 0,0:00:08.20,0:00:11.60,Centro,,0,0,0,,{\pos(540,1400)\fad(60,60)\fscx80\fscy80\t(0,120,\fscx108\fscy108)\t(120,220,\fscx100\fscy100)}{\k110}GRACIAS {\k110}POR {\k120}VER
"""


def final_vertical():
    ASS.write_text(ASS_TEXT, encoding="utf-8")
    logo = OUT / "logo.png"
    ff("-f", "lavfi", "-i", "color=c=black@0.0:s=460x130,format=rgba", "-vf",
       f"drawbox=x=0:y=0:w=iw:h=ih:color=0xE11D48@0.9:t=fill,drawtext=fontfile={FONT}:text='MI MARCA':"
       "fontsize=64:fontcolor=white:x=(w-tw)/2:y=(h-th)/2", "-frames:v", "1", logo)
    music = ("aevalsrc='0.07*(sin(2*PI*220*t)+sin(2*PI*277.18*t)+sin(2*PI*329.63*t))*(0.6+0.4*sin(2*PI*2*t))'"
             ":s=48000:d=12")
    sfx = "anoisesrc=d=0.4:c=pink:a=0.6:r=48000"
    fc = ("[0:v]split=2[bg][fg];"
          "[bg]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:2,eq=brightness=-0.08[bgb];"
          "[fg]scale=1080:-2[fgs];[bgb][fgs]overlay=(W-w)/2:(H-h)/2[base];"
          "[base][1:v]overlay=(W-w)/2:430[wl];"
          f"[wl]ass={ASS}[v];"
          "[3:a]highpass=f=700,afade=t=in:d=0.04,afade=t=out:st=0.12:d=0.28,asplit=2[s1][s2];"
          "[s1]adelay=3850:all=1[w1];[s2]adelay=7850:all=1[w2];"
          "[0:a][2:a][w1][w2]amix=inputs=4:duration=first:normalize=0,alimiter=limit=0.95[a]")
    out = OUT / "final_vertical.mp4"
    t0 = time.time()
    ff("-i", SRC, "-i", logo, "-f", "lavfi", "-i", music, "-f", "lavfi", "-i", sfx,
       "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", "12",
       *enc("-crf", "20", "-profile:v", "high", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart"), out)
    render = time.time() - t0
    d, w, h, vc, ac = info(out)
    atoms = top_atoms(out)
    fast = "moov" in atoms and "mdat" in atoms and atoms.index("moov") < atoms.index("mdat")
    v_src, v_out = mean_vol(SRC, "3.1", "0.6"), mean_vol(out, "3.1", "0.6")
    ok = (w, h) == (1080, 1920) and vc == "h264" and ac == "aac" and abs(d - 12) < 0.2 and fast and v_out > v_src + 20
    return ok, (f"{w}x{h} {vc}/{ac} {d:.2f}s, faststart={'si' if fast else 'no'}; volumen en tramo mudo 3.1-3.7s: "
                f"fuente {v_src:.0f} dB -> con musica {v_out:.0f} dB; render de 12s tardo {render:.1f}s")


# ---------- 13. Horizontal 16:9 desde el vertical ----------
def horizontal():
    out = OUT / "horizontal.mp4"
    fc = ("[0:v]split=2[bg][fg];[bg]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=24:2[b];"
          "[fg]scale=-2:1080[f];[b][f]overlay=(W-w)/2:0[v]")
    ff("-i", OUT / "final_vertical.mp4", "-filter_complex", fc, "-map", "[v]", "-map", "0:a", *enc("-c:a", "copy"), out)
    d, w, h, _, _ = info(out)
    return (w, h) == (1920, 1080), f"{w}x{h}, {d:.2f}s"


# ---------- 14. Espectrograma ----------
def spectrogram():
    out = OUT / "espectrograma.png"
    ff("-i", SRC, "-lavfi", "showspectrumpic=s=900x300:legend=1:stop=1200:color=intensity", out)
    return out.exists(), "imagen del audio (tiempo vs frecuencia)"


# ---------- 15. Imagen de verificacion ----------
def composite():
    from PIL import Image, ImageDraw, ImageFont
    fv = OUT / "final_vertical.mp4"
    stills = []
    for t in (1.0, 5.0, 9.0):
        p = OUT / f"v_{t:.0f}.png"; ff("-ss", str(t), "-i", fv, "-frames:v", "1", p); stills.append(p)
    ff("-ss", "2.0", "-i", OUT / "horizontal.mp4", "-frames:v", "1", OUT / "h_2.png")
    ff("-ss", "5.0", "-i", SRC, "-frames:v", "1", OUT / "src_5.png")
    font = ImageFont.truetype(FONT, 15)
    canvas = Image.new("RGB", (810, 480 + 152 * 2), "white")
    d = ImageDraw.Draw(canvas)

    def put(path, x, y, w, h, label):
        canvas.paste(Image.open(path).convert("RGB").resize((w, h)), (x, y))
        d.rectangle([x, y, x + int(d.textlength(label, font=font)) + 8, y + 20], fill="black")
        d.text((x + 4, y + 1), label, fill="white", font=font)

    for i, (p, t) in enumerate(zip(stills, (1, 5, 9))):
        put(p, i * 270, 0, 270, 480, f"9:16 final t={t}s")
    put(OUT / "miniatura.jpg", 0, 480, 270, 152, "miniatura")
    put(OUT / "transicion_mitad.png", 270, 480, 270, 152, "transicion (mitad)")
    put(OUT / "h_2.png", 540, 480, 270, 152, "16:9 desde 9:16")
    put(OUT / "zoom_ini.png", 0, 632, 270, 152, "zoom inicio")
    put(OUT / "zoom_fin.png", 270, 632, 270, 152, "zoom final")
    put(OUT / "src_5.png", 540, 632, 270, 152, "fuente t=5s")
    canvas.save(OUT / "verificacion.png")
    return True, "imagen de verificacion armada"


TESTS = [
    ("Crear video de prueba (3 escenas, texto, audio con silencios)", gen_source),
    ("Detectar cortes de escena", scenes),
    ("Detectar silencios y pausas", silences),
    ("Ver fotogramas: hoja de contacto con tiempos", contact),
    ("Leer texto en pantalla (OCR) y hallar el fotograma exacto", ocr),
    ("Medir sincronia imagen-sonido", av_sync),
    ("Eliminar silencios (cortar y unir)", cut_silences),
    ("Cambiar velocidad 1.5x", speed),
    ("Zoom progresivo", zoom),
    ("Transicion entre clips", transition),
    ("Miniatura con titulo", thumbnail),
    ("Vertical 9:16 + subtitulos animados + logo + musica + SFX -> MP4", final_vertical),
    ("Horizontal 16:9", horizontal),
    ("Espectrograma del audio", spectrogram),
    ("Imagen de verificacion visual", composite),
]

if __name__ == "__main__":
    for n, f in TESTS:
        run(n, f)
    print(sh(["ffmpeg", "-version"], text=True).stdout.splitlines()[0])
    for r in RESULTS:
        print(f"{'OK   ' if r['ok'] else 'FALLA'} | {r['prueba']} | {r['detalle']} | {r['seg']}s")
    print(f"TOTAL: {sum(r['ok'] for r in RESULTS)}/{len(RESULTS)} OK")
    (OUT / "resultados.json").write_text(json.dumps(RESULTS, ensure_ascii=False, indent=1), encoding="utf-8")
