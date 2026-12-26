"""Varias tomas de las frases indicadas (python3 tomas.py 1,3,5 4): cada toma se guarda en voz/tomas/NN_k y se mide."""
import sys, subprocess, shutil, json, numpy as np
idx = [int(x) for x in sys.argv[1].split(',')]; n = int(sys.argv[2])
SR = 16000
def medir(f):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(float)
    W = 160; env = np.array([np.sqrt((x[k:k + W] ** 2).mean()) for k in range(0, len(x) - W, W)])
    cola = env[-4:].max() / env.max(); cola = max(cola, env[:3].max() / env.max())
    ton = subprocess.run(['python3', '../tono.py', f], capture_output=True, text=True).stdout.strip().split('\n')[-1]
    txt = subprocess.run(['python3', '../voz.py', 'comprobar', f], capture_output=True, text=True).stdout.strip().split('\n')[-1]
    return cola, ton, txt
for i in idx:
    for k in range(n):
        subprocess.run(['python3', '../dialogo.py', 'guion.txt', 'voz/fi_v1', '--hueco', '0.16', '--preguntas', '4', '--pausa', '13=0.9', '--cola', '0.25', '--previo', '--rehacer', str(i)], capture_output=True)
        for e in ('mp3', 'json'): shutil.copy(f'voz/fi_v1_frases/{i:02d}.{e}', f'voz/tomas/{i:02d}_{k}.{e}')
        c, t, x = medir(f'voz/tomas/{i:02d}_{k}.mp3')
        print(i, k, 'cola %.2f' % c, 'tono', t, '|', x, flush=True)
