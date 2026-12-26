"""Rehace cada frase (con pausa silenciosa delante) hasta 5 tomas y se queda la primera que: dice el texto exacto (sin
muletillas), empieza y acaba limpia y, si es pregunta, sube el tono (≥ 2,5); si no lo es, no sube (≤ 1,5)."""
import re, sys, json, shutil, subprocess, numpy as np
SR = 16000
NUM = {'12': 'doce', '15': 'quince', '50': 'cincuenta', '€': 'euros'}
norm = lambda s: re.sub(r'[^a-záéíóúñü ]', '', ' '.join(NUM.get(w, w) for w in re.findall(r'[\w€]+', s.lower())))
frases = [l.split(':', 1)[1].strip() for l in open('guion.txt') if re.match(r'[A-Z]+:', l)]
idx = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else range(len(frases))
def medir(f):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(float)
    W = 160; env = np.array([np.sqrt((x[k:k + W] ** 2).mean()) for k in range(0, len(x) - W, W)])
    bordes = max(env[:3].max(), env[-4:].max()) / env.max()
    ton = float(subprocess.run(['python3', '../tono.py', f], capture_output=True, text=True).stdout.strip().split('\n')[-1])
    txt = subprocess.run(['python3', '../voz.py', 'comprobar', f], capture_output=True, text=True).stdout.strip().split('\n')[-1]
    return bordes, ton, txt
for i in idx:
    preg = frases[i].endswith('?'); mejor = None
    for k in range(5):
        subprocess.run(['python3', '../dialogo.py', 'guion.txt', 'voz/fi_v1', '--hueco', '0.16', '--pausa', '13=0.9', '--cola', '0.25', '--previo', '--rehacer', str(i)], capture_output=True)
        f = f'voz/tomas/{i:02d}_e{k}'
        for e in ('mp3', 'json'): shutil.copy(f'voz/fi_v1_frases/{i:02d}.{e}', f'{f}.{e}')
        b, t, x = medir(f + '.mp3')
        ok_txt = norm(x) == norm(frases[i]); ok_t = t >= 2.5 if preg else t <= 1.5
        nota = (ok_txt, b < 0.1, ok_t, t if preg else -t)
        print(i, k, 'texto' if ok_txt else 'TEXTO MAL', 'bordes %.2f' % b, 'tono %.1f' % t, '|', x, flush=True)
        if mejor is None or nota > mejor[0]: mejor = (nota, f)
        if nota[:3] == (True, True, True): break
    for e in ('mp3', 'json'): shutil.copy(f'{mejor[1]}.{e}', f'voz/fi_v1_frases/{i:02d}.{e}')
    print('  ->', i, mejor[1], mejor[0], flush=True)
