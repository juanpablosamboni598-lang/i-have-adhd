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
    for l in ([None] if plano == '*' else D['lineas']):
        if l is not None and l['plano'] != plano: continue
        if l is None: t = float(off)   # '*': segundos absolutos
        else: d = l['fin'] - l['ini']; t = l['ini'] + (float(off[1:]) * d if isinstance(off, str) and off.startswith('p') else float(off))
        a = carga(archivo)[: int(SR * 2.5)]
        if t < 0 or t >= D['dur']: continue
        if len(a) > SR * 0.3: a[-int(SR * 0.2):] *= np.linspace(1, 0, int(SR * 0.2))[:, None]
        a = a / (np.max(np.abs(a)) + 1e-9) * 10 ** (db / 20) * BAJA
        i = int(t * SR); pista[i:i + len(a)] += a[: N - i]
        usados.append((round(t, 2), plano, archivo, db))
sf.write(f'{F}/sfx.wav', pista, SR)
json.dump(usados, open(f'{F}/sfx_usados.json', 'w'), ensure_ascii=False, indent=0)
mus = f'{F}/musica.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{F}/voz_total.wav', '-af', 'apad=pad_dur=4,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=44100',
                '-t', str(round(D['dur'], 3)), f'{F}/voz_norm.wav'], check=True)   # aparte: dentro del grafo loudnorm cortaba los últimos segundos
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', f'{F}/voz_norm.wav', '-i', mus, '-i', f'{F}/sfx.wav', '-filter_complex',
       '[0:a]pan=stereo|c0=c0|c1=c0,asplit=2[v][vsc];'
       '[1:a]volume=-17dB[m0];[m0][vsc]sidechaincompress=threshold=0.04:ratio=6:attack=15:release=320[m];'
       '[2:a]volume=0dB[s];[v][m][s]amix=inputs=3:normalize=0:duration=longest,atrim=0:' + str(round(D['dur'], 3)) + ',alimiter=limit=0.84[o]',
       '-map', '[o]', '-ar', '44100', f'{F}/audio_final.wav']
subprocess.run(cmd, check=True)
# volumen final para redes (-14 LUFS, pico -1.5 dBTP), en un paso aparte
os.replace(f'{F}/audio_final.wav', f'{F}/audio_premaster.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{F}/audio_premaster.wav', '-af', 'apad=pad_dur=4,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100',
                '-t', str(round(D['dur'], 3)), f'{F}/audio_final.wav'], check=True)
print('mezcla lista', len(usados), 'sfx')
