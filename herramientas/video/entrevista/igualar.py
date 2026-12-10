"""Iguala el volumen de cada frase de la voz (voz/en_v1 -> voz/en; la entrevistadora salía a −38 LUFS: se sube y se limpia el soplido): cada voz de ElevenLabs sale a un nivel distinto."""
import json, re, subprocess
import numpy as np
SR = 44100
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'voz/en_v1.mp3', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                                 capture_output=True).stdout, np.int16).astype(float)
J = json.load(open('voz/en_v1.json'))
g = np.ones(len(x))
for f in J['frases']:
    o = subprocess.run(['ffmpeg', '-ss', str(f['inicio']), '-to', str(f['fin']), '-i', 'voz/en_v1.mp3', '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    l = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
    a, b = int(f['inicio'] * SR), int(f['fin'] * SR)
    g[a:b] = 10 ** ((-16 - l) / 20)
    print(f['quien'], round(l, 1))
k = np.ones(int(0.03 * SR)) / int(0.03 * SR); g = np.convolve(g, k, 'same')
y = x * g; y *= min(1, 0.95 * 32767 / np.abs(y).max())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'afftdn=nr=18:nf=-48', '-b:a', '192k', 'voz/en.mp3'],
               input=y.astype(np.int16).tobytes(), check=True)
# los tiempos van SIEMPRE con el audio (si no, al rehacer una frase el vídeo se desincroniza)
import shutil
shutil.copy('voz/en_v1.json', 'voz/en.json')
