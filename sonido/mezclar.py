"""Mezcla voz, efectos y musica con las reglas de analisis/guia_audio.md.  Uso: python sonido/mezclar.py plan.json salida.wav
plan.json: {"dur": 8.0,
 "voz":      [{"f": "n1.wav", "t": 0.2}],                         t = segundo en que entra
 "efectos":  [{"f": "golpe.wav", "t": 0.9, "nivel": "leve"}],     nivel: fuerte -6, medio -14, leve -20 dB frente a la voz; t = segundo del PICO (el contacto)
 "musica":   [{"f": "dron.wav", "t": 0, "hasta": 6.0}],           -20 dB frente a la voz al hablar, -15 en los huecos
 "silencios": [[5.0, 5.7]]}                                      corta musica y colas: silencio a proposito antes del golpe
Las rutas son relativas al plan. Salida: 48 kHz estereo, -14 LUFS, pico real <= -1 dB."""
import sys, os, json, subprocess, re, numpy as np, soundfile as sf
SR = 48000; p, sal = sys.argv[1:3]; J = json.load(open(p)); base = os.path.dirname(os.path.abspath(p)); N = int(J['dur'] * SR); NIV = dict(fuerte=-6, medio=-14, leve=-20)
def lee(f):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(base, f), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(r, np.float32).copy()
def pico(x): return np.sqrt(np.convolve(x ** 2, np.ones(1920) / 1920, 'same').max()) + 1e-9          # RMS de 40 ms
def pon(pista, x, i): a, b = max(0, i), min(N, i + len(x)); pista[a:b] += x[a - i:b - i] if b > a else 0
rampa = lambda m, n: np.convolve(np.pad(m, (n // 2, n - n // 2 - 1), 'edge'), np.ones(n) / n, 'valid')
voz, ef, mu, habla = (np.zeros(N) for _ in range(4)); V = 10 ** (-17 / 20)
for l in J.get('voz', []):
    x = lee(l['f']); on = np.abs(x) > .05 * np.abs(x).max(); x *= V / np.sqrt(np.mean(x[on] ** 2)); i = int(l['t'] * SR); pon(voz, x, i); habla[max(0, i):i + len(x)] = 1
for l in J.get('efectos', []):
    x = lee(l['f']); q = int(np.abs(x).argmax()); x *= V * 10 ** (l.get('db', NIV[l.get('nivel', 'leve')]) / 20) / pico(x); i = int(l['t'] * SR) - q; pon(ef, x, i)
    if l.get('nivel') == 'fuerte' and habla[min(N - 1, int(l['t'] * SR))]: print('OJO: efecto fuerte encima de una voz en', l['t'])
for l in J.get('musica', []):
    x = lee(l['f']); n = int((l.get('hasta', J['dur']) - l['t']) * SR); x = np.tile(x, n // len(x) + 1)[:n]; f = min(n // 2, int(.3 * SR)); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); x *= V / np.sqrt(np.mean(x ** 2)); pon(mu, x, int(l['t'] * SR))
mu *= 10 ** ((-15 - 5 * rampa(habla, int(.25 * SR))) / 20); corte = np.ones(N)
for a, b in J.get('silencios', []): corte[int(a * SR):int(b * SR)] = 0
corte = rampa(corte, int(.02 * SR)); fondo = (mu + ef) * corte; d = int(.011 * SR); L = voz + fondo; R_ = voz + ef * corte + np.roll(mu * corte, d)     # musica abierta, voz al centro
t = sal + '.t.wav'; sf.write(t, np.stack([L, R_], 1) * .5, SR, subtype='FLOAT'); m = subprocess.run(['ffmpeg', '-hide_banner', '-i', t, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; q = json.loads(m[m.rindex('{'):])
g = -14 - float(q['input_i']); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', t, '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.84:level=0:attack=2:release=60,aresample={SR}', '-c:a', 'pcm_s16le', sal], check=True); os.remove(t)
m = subprocess.run(['ffmpeg', '-hide_banner', '-i', sal, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; print(sal, 'LUFS', re.findall(r'I:\s+(-?[\d.]+)', m)[-1], '| pico', re.findall(r'Peak:\s+(-?[\d.]+)', m)[-1], 'dB')
