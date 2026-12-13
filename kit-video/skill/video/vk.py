#!/usr/bin/env python3
"""vk — kit audiovisual para Claude Code (ver, escuchar, comprender, editar, bajar).

Uso rápido:
  vk doctor [--completo]            estado de herramientas, claves y red
  vk analizar VIDEO|URL             análisis completo -> carpeta analisis_<nombre>/reporte.md
  vk hoja VIDEO [--cada S]          hojas de fotogramas con tiempo (para mirarlas con Read)
  vk frame VIDEO T [T ...]          fotogramas exactos en segundos
  vk escenas VIDEO [--umbral 0.3]   cortes de escena
  vk silencios VIDEO [--db -35 --min 0.4]
  vk ocr VIDEO [--cada 1]           textos en pantalla con su segundo
  vk audio VIDEO                    beats, golpes (onsets), volumen y espectrograma
  vk transcribir VIDEO [--modelo M] [--groq]   palabras con tiempos -> .json .srt .ass
  vk gemini VIDEO|URL "pregunta" [--fps N]     Gemini ve y oye el video (YouTube sin descargar)
  vk bajar URL [--audio]            YouTube/TikTok/Instagram con yt-dlp
  vk quitar-silencios VIDEO SALIDA [--db -35 --min 0.4 --margen 0.08]
  vk vertical VIDEO SALIDA [--modo blur|crop]   9:16 1080x1920
  vk horizontal VIDEO SALIDA                    16:9 1920x1080
  vk subtitular VIDEO SUBS.ass SALIDA           quema subtítulos (ASS/SRT)
"""
import argparse, json, os, re, shutil, subprocess, sys, time
from pathlib import Path

WHISPER = os.environ.get("KIT_WHISPER_MODEL", "large-v3-turbo")
GEMINI = os.environ.get("KIT_GEMINI_MODEL", "gemini-3.8-flash")
FONT = subprocess.run(["fc-match", "-f", "%{file}", "Inter:bold"], capture_output=True, text=True).stdout.strip() or "DejaVuSans-Bold"


# ----------------------------------------------------------------- utilidades
def sh(cmd, check=False, **kw):
    p = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kw)
    if check and p.returncode != 0:
        sys.exit(f"ERROR en {cmd[0]}: {p.stderr.strip()[-800:]}")
    return p


def ff(*args):
    return sh(["ffmpeg", "-hide_banner", "-y", "-loglevel", "error", *args], check=True)


def enc(*extra):
    return ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", *extra]


def info(path):
    p = sh(["ffprobe", "-v", "error", "-show_entries",
            "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels",
            "-of", "json", path], check=True)
    j = json.loads(p.stdout)
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), {})
    fps = v.get("r_frame_rate", "0/1").split("/")
    return {"duracion": round(float(j["format"].get("duration", 0)), 3), "ancho": v.get("width"), "alto": v.get("height"),
            "fps": round(int(fps[0]) / max(int(fps[1]), 1), 3), "video": v.get("codec_name"), "audio": a.get("codec_name"),
            "mb": round(int(j["format"].get("size", 0)) / 1e6, 2)}


def tc(s):
    m, s = divmod(float(s), 60)
    return f"{int(m):02d}:{s:06.3f}"


def is_url(x):
    return bool(re.match(r"https?://", str(x)))


# ----------------------------------------------------------------- ver
def hoja(video, cada=None, salida=None, cols=4, filas=3):
    d = info(video)["duracion"]
    por_hoja = cols * filas
    if cada is None:  # máximo ~8 hojas
        cada = max(0.5, round(d / (por_hoja * 8), 2)) if d > por_hoja * 8 * 0.5 else 0.5
        cada = max(cada, 1.0) if d > 30 else cada
    out = Path(salida or Path(video).with_suffix("")).parent / f"{Path(video).stem}_hojas"
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("hoja_*.png"):
        f.unlink()
    ff("-i", video, "-vf",
       f"fps=1/{cada},scale=384:-2,drawtext=fontfile={FONT}:text='%{{pts\\:hms}}':x=8:y=8:fontsize=22:"
       f"fontcolor=white:box=1:boxcolor=black@0.7:boxborderw=6,tile={cols}x{filas}:padding=6:margin=6",
       "-vsync", "vfr", out / "hoja_%02d.png")
    hojas = sorted(out.glob("hoja_*.png"))
    print(f"{len(hojas)} hojas, 1 fotograma cada {cada}s (los tiempos van impresos en cada cuadro):")
    for h in hojas:
        print(h)
    return hojas, cada


def frame(video, tiempos, salida=None):
    out = Path(salida or Path(video).parent)
    res = []
    for t in tiempos:
        p = out / f"{Path(video).stem}_t{float(t):07.3f}.png"
        ff("-ss", str(t), "-i", video, "-frames:v", "1", p)
        res.append(p); print(p)
    return res


def escenas(video, umbral=0.3):
    p = sh(["ffmpeg", "-hide_banner", "-i", video, "-vf", f"select='gt(scene,{umbral})',showinfo", "-an", "-f", "null", "-"])
    cortes = [round(float(x), 3) for x in re.findall(r"pts_time:([0-9.]+)", p.stderr)]
    d = info(video)["duracion"]
    bordes = [0.0] + cortes + [d]
    tomas = [{"inicio": a, "fin": b, "dura": round(b - a, 3)} for a, b in zip(bordes, bordes[1:])]
    return {"cortes": cortes, "tomas": tomas, "cortes_por_minuto": round(len(cortes) / max(d, 0.01) * 60, 1),
            "toma_media_s": round(d / max(len(tomas), 1), 2)}


def silencios(video, db=-35, minimo=0.4):
    p = sh(["ffmpeg", "-hide_banner", "-i", video, "-af", f"silencedetect=noise={db}dB:d={minimo}", "-vn", "-f", "null", "-"])
    st = [max(0.0, float(x)) for x in re.findall(r"silence_start: (-?[0-9.]+)", p.stderr)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", p.stderr)]
    if len(en) < len(st):
        en.append(info(video)["duracion"])
    return [{"inicio": round(a, 3), "fin": round(b, 3)} for a, b in zip(st, en)]


def ocr(video, cada=1.0, lang="spa+eng"):
    import cv2, pytesseract
    cap = cv2.VideoCapture(str(video)); fps = cap.get(cv2.CAP_PROP_FPS) or 30
    d = info(video)["duracion"]; res = []; t = 0.0; prev = None
    langs = pytesseract.get_languages(config="")
    lang = "+".join(l for l in lang.split("+") if l in langs) or "eng"
    while t < d:
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps)); ok, fr = cap.read()
        if ok:
            g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
            txt = " ".join(pytesseract.image_to_string(g, lang=lang, config="--psm 11").split())
            txt = " ".join(w for w in txt.split() if len(w) > 1 or w.isalnum())
            if txt and txt != prev:
                res.append({"t": round(t, 2), "texto": txt})
            prev = txt
        t += cada
    return res


# ----------------------------------------------------------------- escuchar
def _wav(video, sr=16000):
    tmp = Path("/tmp") / f"vk_{Path(video).stem}_{sr}.wav"
    ff("-i", video, "-vn", "-ac", "1", "-ar", str(sr), tmp)
    return tmp


def audio(video, salida=None):
    out = Path(salida or Path(video).parent)
    res = {}
    p = sh(["ffmpeg", "-hide_banner", "-i", video, "-af", "ebur128", "-vn", "-f", "null", "-"])
    m = re.findall(r"I:\s+(-?[0-9.]+) LUFS", p.stderr)
    res["volumen_LUFS"] = float(m[-1]) if m else None
    spec = out / f"{Path(video).stem}_espectrograma.png"
    sh(["ffmpeg", "-hide_banner", "-y", "-loglevel", "error", "-i", video, "-lavfi",
        "showspectrumpic=s=1200x300:legend=1:stop=8000:color=intensity", spec])
    res["espectrograma"] = str(spec)
    try:
        import librosa, numpy as np
        y, sr = librosa.load(str(_wav(video, 22050)), sr=22050, mono=True)
        tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
        on = librosa.onset.onset_detect(y=y, sr=sr, units="time", backtrack=False)
        res["bpm"] = round(float(np.atleast_1d(tempo)[0]), 1)
        res["beats_s"] = [round(float(x), 2) for x in librosa.frames_to_time(beats, sr=sr)]
        res["golpes_s"] = [round(float(x), 2) for x in on]
    except ImportError:
        res["aviso"] = "librosa no instalado: sin beats/golpes"
    return res


def transcribir(video, modelo=None, groq=False, idioma=None):
    base = Path(video).with_suffix("")
    words = []
    if groq or (os.environ.get("GROQ_API_KEY") and not modelo):
        import requests
        mp3 = Path("/tmp") / f"vk_{Path(video).stem}.mp3"
        ff("-i", video, "-vn", "-ac", "1", "-ar", "16000", "-b:a", "48k", mp3)
        r = requests.post("https://api.groq.com/openai/v1/audio/transcriptions",
                          headers={"Authorization": f"Bearer {os.environ['GROQ_API_KEY']}"},
                          files={"file": (mp3.name, open(mp3, "rb"))},
                          data={"model": "whisper-large-v3-turbo", "response_format": "verbose_json",
                                "timestamp_granularities[]": "word", **({"language": idioma} if idioma else {})},
                          timeout=600)
        r.raise_for_status(); j = r.json()
        words = [{"w": w["word"].strip(), "ini": round(w["start"], 3), "fin": round(w["end"], 3)} for w in j.get("words", [])]
        motor = "groq whisper-large-v3-turbo"
    else:
        from faster_whisper import WhisperModel
        m = WhisperModel(modelo or WHISPER, device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
        segs, inf = m.transcribe(str(_wav(video)), word_timestamps=True, vad_filter=True, language=idioma)
        for s in segs:
            for w in s.words or []:
                words.append({"w": w.word.strip(), "ini": round(w.start, 3), "fin": round(w.end, 3)})
        motor = f"faster-whisper {modelo or WHISPER}"
    texto = " ".join(w["w"] for w in words)
    (base.parent / f"{base.name}.palabras.json").write_text(json.dumps({"motor": motor, "palabras": words}, ensure_ascii=False, indent=1))
    srt = []
    for i, g in enumerate(_grupos(words, 7, 42), 1):
        srt.append(f"{i}\n{_srt_t(g[0]['ini'])} --> {_srt_t(g[-1]['fin'])}\n{' '.join(w['w'] for w in g)}\n")
    (base.parent / f"{base.name}.srt").write_text("\n".join(srt), encoding="utf-8")
    try:
        v = info(video); W, H = v["ancho"] or 1080, v["alto"] or 1920
    except SystemExit:
        W, H = 1080, 1920
    ass_karaoke(words, base.parent / f"{base.name}.ass", W, H)
    print(f"{motor}: {len(words)} palabras -> {base}.palabras.json / .srt / .ass")
    return {"motor": motor, "texto": texto, "palabras": words}


def _srt_t(s):
    h, r = divmod(s, 3600); m, r = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(r):02d},{int(round((r % 1) * 1000)) % 1000:03d}"


def _grupos(words, maxw=3, maxc=16):
    g, out = [], []
    for w in words:
        if g and (len(g) >= maxw or len(" ".join(x["w"] for x in g + [w])) > maxc or w["ini"] - g[-1]["fin"] > 0.6):
            out.append(g); g = []
        g.append(w)
    if g:
        out.append(g)
    return out


def ass_karaoke(words, path, W=1080, H=1920, y_rel=0.62, color="&H0000E6FF"):
    """Subtítulos estilo TikTok: 1-3 palabras, CENTRADOS (regla de Juan), palabra activa resaltada."""
    fs = int(H * 0.042) if H > W else int(H * 0.065)
    head = (f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nScaledBorderAndShadow: yes\n\n"
            "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, "
            "Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
            "MarginR, MarginV, Encoding\n"
            f"Style: Centro,Inter,{fs},{color},&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,{max(3, fs // 12)},3,5,"
            f"{int(W * .08)},{int(W * .08)},0,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    t = lambda s: f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}"
    lines = []
    for g in _grupos(words):
        k = "".join(f"{{\\k{max(1, int(round((w['fin'] - w['ini']) * 100)))}}}{w['w'].upper()} " for w in g).strip()
        pop = f"{{\\pos({W // 2},{int(H * y_rel)})\\fad(60,60)\\fscx85\\fscy85\\t(0,110,\\fscx106\\fscy106)\\t(110,200,\\fscx100\\fscy100)}}"
        lines.append(f"Dialogue: 0,{t(g[0]['ini'])},{t(g[-1]['fin'] + 0.05)},Centro,,0,0,0,,{pop}{k}")
    Path(path).write_text(head + "\n".join(lines) + "\n", encoding="utf-8")
    return path


# ----------------------------------------------------------------- comprender (Gemini)
def gemini(fuente, pregunta, fps=None, baja=False):
    key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not key:
        sys.exit("Falta GEMINI_API_KEY (gratis en aistudio.google.com). Ponla en las variables del entorno, no en el repo.")
    from google import genai
    from google.genai import types
    c = genai.Client(api_key=key)
    meta = types.VideoMetadata(fps=fps) if fps else None
    if is_url(fuente):
        part = types.Part(file_data=types.FileData(file_uri=fuente), video_metadata=meta)
    else:
        f = c.files.upload(file=str(fuente))
        while f.state.name == "PROCESSING":
            time.sleep(3); f = c.files.get(name=f.name)
        if f.state.name != "ACTIVE":
            sys.exit(f"Gemini no pudo procesar el archivo: {f.state.name}")
        part = types.Part(file_data=types.FileData(file_uri=f.uri, mime_type=f.mime_type), video_metadata=meta)
    cfg = types.GenerateContentConfig(media_resolution="MEDIA_RESOLUTION_LOW") if baja else None
    r = c.models.generate_content(model=GEMINI, contents=[part, pregunta + "\nResponde en español. Usa tiempos MM:SS."], config=cfg)
    u = getattr(r, "usage_metadata", None)
    print(r.text)
    if u:
        print(f"\n[tokens entrada {u.prompt_token_count}, salida {u.candidates_token_count}]")
    return r.text


# ----------------------------------------------------------------- bajar
def bajar(url, solo_audio=False, carpeta="descargas"):
    Path(carpeta).mkdir(exist_ok=True)
    cmd = ["yt-dlp", "--js-runtimes", "node", "--no-playlist", "-o", f"{carpeta}/%(extractor)s_%(id)s.%(ext)s",
           "--print", "after_move:filepath", "--write-auto-subs", "--sub-langs", "es.*,en.*", "--convert-subs", "srt"]
    if "tiktok" in url or "instagram" in url:
        cmd += ["--impersonate", "chrome"]
    ck = os.environ.get("KIT_COOKIES", str(Path.home() / ".config/kit-video/cookies.txt"))
    if Path(ck).exists():
        cmd += ["--cookies", ck]
    cmd += (["-x", "--audio-format", "mp3"] if solo_audio else ["-f", "bv*[height<=1920]+ba/b", "--merge-output-format", "mp4"])
    p = sh(cmd + [url])
    if p.returncode != 0:
        err = p.stderr.strip()[-600:]
        hint = ""
        if "not a bot" in err or "Sign in" in err:
            hint = ("\nYouTube bloqueó la IP de la nube. Opciones: 1) vk gemini URL 'pregunta' (analiza sin bajar); "
                    "2) sube el archivo al repo; 3) cookies en ~/.config/kit-video/cookies.txt (cuenta secundaria).")
        elif "login" in err.lower() or "cookies" in err.lower():
            hint = "\nPide sesión iniciada: pon cookies de una cuenta secundaria en ~/.config/kit-video/cookies.txt."
        elif "403" in err and "proxy" in err.lower() or "host_not_allowed" in err.lower():
            hint = "\nLa red del entorno bloquea el sitio: ponla en Full."
        sys.exit(f"yt-dlp falló: {err}{hint}")
    path = p.stdout.strip().splitlines()[-1]
    print(path)
    return path


# ----------------------------------------------------------------- editar
def quitar_silencios(video, salida, db=-35, minimo=0.4, margen=0.08):
    d = info(video)["duracion"]; keep = []; cur = 0.0
    for s in silencios(video, db, minimo):
        a, b = s["inicio"] + margen, s["fin"] - margen
        if a - cur > 0.05:
            keep.append((cur, a))
        cur = max(cur, b)
    if d - cur > 0.05:
        keep.append((cur, d))
    n = len(keep)
    if n == 0:
        sys.exit("Todo es silencio")
    fc = (f"[0:v]split={n}" + "".join(f"[v{i}i]" for i in range(n)) + f";[0:a]asplit={n}" + "".join(f"[a{i}i]" for i in range(n)) + ";"
          + "".join(f"[v{i}i]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];[a{i}i]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}];"
                    for i, (a, b) in enumerate(keep))
          + "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]")
    ff("-i", video, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", *enc(), salida)
    print(f"{d:.2f}s -> {info(salida)['duracion']:.2f}s ({n} tramos) -> {salida}")


def vertical(video, salida, modo="blur"):
    if modo == "crop":
        fc = "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[v]"
    else:
        fc = ("[0:v]split=2[bg][fg];[bg]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
              "boxblur=24:2,eq=brightness=-0.08[b];[fg]scale=1080:-2[f];[b][f]overlay=(W-w)/2:(H-h)/2,setsar=1[v]")
    ff("-i", video, "-filter_complex", fc, "-map", "[v]", "-map", "0:a?", *enc(), salida)
    print(salida, info(salida))


def horizontal(video, salida):
    fc = ("[0:v]split=2[bg][fg];[bg]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=24:2[b];"
          "[fg]scale=-2:1080[f];[b][f]overlay=(W-w)/2:0,setsar=1[v]")
    ff("-i", video, "-filter_complex", fc, "-map", "[v]", "-map", "0:a?", *enc(), salida)
    print(salida, info(salida))


def subtitular(video, subs, salida):
    filt = f"ass={subs}" if str(subs).endswith(".ass") else f"subtitles={subs}:force_style='FontName=Inter,Bold=1,Alignment=5'"
    ff("-i", video, "-vf", filt, "-map", "0:v", "-map", "0:a?", *enc(), salida)
    print(salida)


# ----------------------------------------------------------------- análisis completo
def analizar(fuente, sin_transcribir=False):
    video = bajar(fuente) if is_url(fuente) else fuente
    nombre = Path(video).stem
    out = Path(video).parent / f"analisis_{nombre}"; out.mkdir(exist_ok=True)
    r = {"archivo": str(video), "info": info(video)}
    print("· info / escenas / silencios"); r["escenas"] = escenas(video); r["silencios"] = silencios(video)
    print("· hojas de fotogramas"); hs, cada = hoja(video, salida=out / nombre); r["hojas"] = [str(h) for h in hs]
    print("· texto en pantalla"); r["ocr"] = ocr(video, cada=max(1.0, cada))
    print("· audio"); r["audio"] = audio(video, out)
    if not sin_transcribir:
        try:
            print("· transcripción"); r["transcripcion"] = transcribir(video)["texto"]
        except Exception as e:
            r["transcripcion"] = f"(no disponible: {e})"
    (out / "analisis.json").write_text(json.dumps(r, ensure_ascii=False, indent=1))
    i, e = r["info"], r["escenas"]
    md = [f"# Análisis de {nombre}", f"- {i['duracion']}s · {i['ancho']}x{i['alto']} · {i['fps']} fps · {i['mb']} MB",
          f"- Cortes: {len(e['cortes'])} ({e['cortes_por_minuto']}/min, toma media {e['toma_media_s']}s): " + ", ".join(tc(c) for c in e["cortes"][:60]),
          "- Silencios: " + (", ".join(f"{tc(s['inicio'])}-{tc(s['fin'])}" for s in r["silencios"]) or "ninguno"),
          f"- Audio: {r['audio'].get('volumen_LUFS')} LUFS, {r['audio'].get('bpm', '?')} BPM, {len(r['audio'].get('golpes_s', []))} golpes/SFX",
          "", "## Texto en pantalla"] + [f"- {tc(o['t'])} {o['texto']}" for o in r["ocr"][:80]] + \
         ["", "## Transcripción", str(r.get("transcripcion", "(omitida)")), "", "## Hojas para mirar (Read)"] + [f"- {h}" for h in r["hojas"]]
    (out / "reporte.md").write_text("\n".join(md), encoding="utf-8")
    print(f"\nListo: {out}/reporte.md  — ahora mira las hojas con Read y, si hace falta movimiento/sonido, usa vk gemini.")
    return out


# ----------------------------------------------------------------- doctor
def doctor(completo=False):
    import importlib.util as u
    ok = lambda b: "OK " if b else "-- "
    print("Herramientas:")
    for b in ["ffmpeg", "ffprobe", "yt-dlp", "node", "tesseract", "google-chrome"]:
        print(f"  {ok(shutil.which(b))}{b}")
    if shutil.which("ffmpeg"):
        bc = sh(["ffmpeg", "-hide_banner", "-buildconf"]).stdout
        print(f"  {ok('libass' in bc)}ffmpeg con libass (subtítulos)")
    if shutil.which("tesseract"):
        print(f"  {ok('spa' in sh(['tesseract', '--list-langs']).stdout)}OCR en español")
    print("Python:")
    for m in ["faster_whisper", "cv2", "pytesseract", "scenedetect", "librosa", "google.genai", "requests", "rembg", "yt_dlp_ejs"]:
        try:
            f = u.find_spec(m) is not None
        except Exception:
            f = False
        print(f"  {ok(f)}{m}")
    print("Claves (variables del entorno):")
    for k in ["GEMINI_API_KEY", "GROQ_API_KEY"]:
        print(f"  {ok(os.environ.get(k))}{k}")
    print(f"CPU {os.cpu_count()} · modelo whisper {WHISPER} · gemini {GEMINI}")
    print("Red:")
    for d in ["www.youtube.com", "www.tiktok.com", "www.instagram.com", "generativelanguage.googleapis.com", "api.groq.com", "huggingface.co"]:
        code = sh(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "6", f"https://{d}/"]).stdout
        print(f"  {ok(code not in ('000', '403') and code)}{d} ({code})")
    if completo:
        print("Pruebas reales externas:")
        tests = [("YouTube (metadatos)", ["yt-dlp", "--js-runtimes", "node", "--skip-download", "--print", "title",
                                          "https://www.youtube.com/watch?v=jNQXAC9IVRw"]),
                 ("TikTok (metadatos)", ["yt-dlp", "--impersonate", "chrome", "--skip-download", "--print", "title",
                                         "https://www.tiktok.com/@tiktok/video/7106594312292453675"])]
        for n, c in tests:
            p = sh(c, timeout=120) if shutil.which(c[0]) else None
            print(f"  {ok(p and p.returncode == 0)}{n}: {(p.stdout.strip() or p.stderr.strip()[-160:]) if p else 'sin yt-dlp'}")
        try:
            from faster_whisper import WhisperModel
            WhisperModel(WHISPER, device="cpu", compute_type="int8"); print(f"  OK whisper {WHISPER} cargado")
        except Exception as e:
            print(f"  -- whisper: {str(e)[:160]}")
        if os.environ.get("GEMINI_API_KEY"):
            try:
                gemini("https://www.youtube.com/watch?v=jNQXAC9IVRw", "¿Qué pasa en este video? Una frase.", baja=True)
                print("  OK Gemini vio un video de YouTube")
            except BaseException as e:
                print(f"  -- Gemini: {str(e)[:200]}")


# ----------------------------------------------------------------- CLI
def main():
    ap = argparse.ArgumentParser(prog="vk", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = ap.add_subparsers(dest="cmd", required=True)
    a = s.add_parser("doctor"); a.add_argument("--completo", action="store_true")
    a = s.add_parser("analizar"); a.add_argument("fuente"); a.add_argument("--sin-transcribir", action="store_true")
    a = s.add_parser("hoja"); a.add_argument("video"); a.add_argument("--cada", type=float)
    a = s.add_parser("frame"); a.add_argument("video"); a.add_argument("t", nargs="+")
    a = s.add_parser("escenas"); a.add_argument("video"); a.add_argument("--umbral", type=float, default=0.3)
    a = s.add_parser("silencios"); a.add_argument("video"); a.add_argument("--db", type=float, default=-35); a.add_argument("--min", type=float, default=0.4)
    a = s.add_parser("ocr"); a.add_argument("video"); a.add_argument("--cada", type=float, default=1.0)
    a = s.add_parser("audio"); a.add_argument("video")
    a = s.add_parser("transcribir"); a.add_argument("video"); a.add_argument("--modelo"); a.add_argument("--groq", action="store_true"); a.add_argument("--idioma")
    a = s.add_parser("gemini"); a.add_argument("fuente"); a.add_argument("pregunta"); a.add_argument("--fps", type=float); a.add_argument("--baja", action="store_true")
    a = s.add_parser("bajar"); a.add_argument("url"); a.add_argument("--audio", action="store_true")
    a = s.add_parser("quitar-silencios"); a.add_argument("video"); a.add_argument("salida"); a.add_argument("--db", type=float, default=-35)
    a.add_argument("--min", type=float, default=0.4); a.add_argument("--margen", type=float, default=0.08)
    a = s.add_parser("vertical"); a.add_argument("video"); a.add_argument("salida"); a.add_argument("--modo", default="blur", choices=["blur", "crop"])
    a = s.add_parser("horizontal"); a.add_argument("video"); a.add_argument("salida")
    a = s.add_parser("subtitular"); a.add_argument("video"); a.add_argument("subs"); a.add_argument("salida")
    x = ap.parse_args()
    J = lambda o: print(json.dumps(o, ensure_ascii=False, indent=1))
    c = x.cmd
    if c == "doctor": doctor(x.completo)
    elif c == "analizar": analizar(x.fuente, x.sin_transcribir)
    elif c == "hoja": hoja(x.video, x.cada)
    elif c == "frame": frame(x.video, x.t)
    elif c == "escenas": J(escenas(x.video, x.umbral))
    elif c == "silencios": J(silencios(x.video, x.db, x.min))
    elif c == "ocr": J(ocr(x.video, x.cada))
    elif c == "audio": J(audio(x.video))
    elif c == "transcribir": transcribir(x.video, x.modelo, x.groq, x.idioma)
    elif c == "gemini": gemini(x.fuente, x.pregunta, x.fps, x.baja)
    elif c == "bajar": bajar(x.url, x.audio)
    elif c == "quitar-silencios": quitar_silencios(x.video, x.salida, x.db, x.min, x.margen)
    elif c == "vertical": vertical(x.video, x.salida, x.modo)
    elif c == "horizontal": horizontal(x.video, x.salida)
    elif c == "subtitular": subtitular(x.video, x.subs, x.salida)


if __name__ == "__main__":
    main()
