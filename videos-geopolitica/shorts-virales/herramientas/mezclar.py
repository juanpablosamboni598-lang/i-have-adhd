"""Mezcla final: voz + música (con ducking) + SFX CC0 de sfx_lib en los mismos momentos que la referencia.
SFX bajos (regla del CLAUDE.md: nunca tapan la voz; y del kit: 15 % menos que la mezcla anterior).
Uso: python3 mezclar.py <carpeta> <ID> <sfx.json> -> <carpeta>/audio_final.wav
sfx.json: lista de [plano, segundos_desde_inicio_del_plano (o "p0.6" = 60 % del plano), carpeta/archivo, dB]"""
import sys, os, json, subprocess, numpy as np, soundfile as sf
F, ID, SFXJ = sys.argv[1], sys.argv[2], sys.argv[3]
R = '/home/user/vg/videos-geopolitica'
D = json.load(open(f'{R}/remotion/src/data{ID}.json'))
SR = 44100; N = int(D['dur'] * SR) + SR
pista = np.zeros((N, 2), np.float32)
BAJA = 10 ** (-1.4 / 20)   # 15 % menos de amplitud que el valor anotado
def carga(p):
    tmp = f'/tmp/sfx_{os.getpid()}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{R}/sfx_lib/{p}', '-ac', '2', '-ar', str(SR), tmp], check=True)
    a, _ = sf.read(tmp, dtype='float32'); return a
eventos = json.load(open(SFXJ)); usados = []
for plano, off, archivo, db in eventos:
    for l in D['lineas']:
        if l['plano'] != plano: continue
        d = l['fin'] - l['ini']
        t = l['ini'] + (float(off[1:]) * d if isinstance(off, str) and off.startswith('p') else float(off))
        a = carga(archivo)[: int(SR * 2.5)]
        if len(a) > SR * 0.3: a[-int(SR * 0.2):] *= np.linspace(1, 0, int(SR * 0.2))[:, None]
        a = a / (np.max(np.abs(a)) + 1e-9) * 10 ** (db / 20) * BAJA
        i = int(t * SR); pista[i:i + len(a)] += a[: N - i]
        usados.append((round(t, 2), plano, archivo, db))
sf.write(f'{F}/sfx.wav', pista, SR)
json.dump(usados, open(f'{F}/sfx_usados.json', 'w'), ensure_ascii=False, indent=0)
mus = f'{F}/musica.wav'
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', f'{F}/voz_total.wav', '-i', mus, '-i', f'{F}/sfx.wav', '-filter_complex',
       '[0:a]aresample=44100,pan=stereo|c0=c0|c1=c0,loudnorm=I=-15:TP=-1.5:LRA=9,asplit=2[v][vsc];'
       '[1:a]volume=-17dB[m0];[m0][vsc]sidechaincompress=threshold=0.04:ratio=6:attack=15:release=320[m];'
       '[2:a]volume=0dB[s];[v][m][s]amix=inputs=3:normalize=0:duration=longest,atrim=0:' + str(round(D['dur'], 3)) + ',alimiter=limit=0.89[o]',
       '-map', '[o]', '-ar', '44100', f'{F}/audio_final.wav']
subprocess.run(cmd, check=True)
print('mezcla lista', len(usados), 'sfx')
