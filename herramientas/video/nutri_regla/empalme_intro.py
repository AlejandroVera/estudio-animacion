"""El arranque estaba mal («la locución está mal al comienzo»): la pregunta del gancho bajaba el tono al final (-7 semitonos,
no sonaba a pregunta) y estaba acelerada. Rehace las tres primeras frases con pausas de la propia voz (<break>), sin acelerar,
hace varias tomas, se queda con la que más sube en «baño?» y la empalma con el resto (desde «Esta mañana»).
Parte de voz/re_v2_orig y escribe voz/re_v2 (con intro_fin: voces_citas.py no recorta esas pausas)."""
import json, os, sys, subprocess, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('voz', '../voz.py')
sys.argv = ['voz.py', 'nada']
V = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(V)
except SystemExit:
    pass
ANA = 'eZxqQzb5CuYo3Kl6EXfZ'
intro = ('Si con la regla vas mucho más al baño, <break time="0.3s" /> no es por lo que has comido. '
         '<break time="0.35s" /> Es tu útero.')
despues = 'Esta mañana me viene una paciente con una libreta.'
viejo = json.load(open('voz/re_v2_orig.json'))['palabras']
w = [p for p in viejo if p['tipo'] == 'word']
i9 = next(i for i, p in enumerate(w) if p['texto'] == 'Esta')
corte = w[i9]['inicio'] - 0.08
y_old = V.leer('voz/re_v2_orig.mp3')
mejor = None
for k in range(12, 16):
    f = f'voz/_intro{k}'
    if not os.path.exists(f + '.json'):
        audio, al = V.api_voz(intro, ANA, despues=despues)
        open(f + '.mp3', 'wb').write(audio); json.dump(V.palabras_de(al), open(f + '.json', 'w'))
    P = [p for p in json.load(open(f + '.json')) if p['tipo'] == 'word']
    fb = P[-1]['fin']   # ahora es afirmación: se mide el final de «útero» (debe bajar, sin subir)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f + '.mp3', '-t', str(fb + 0.05), f + '_q.mp3'])
    t = float(subprocess.run(['python3', '../tono.py', f + '_q.mp3'], capture_output=True, text=True).stdout.split()[-1])
    print(k, 'sube %.1f' % t, 'dura %.2f' % P[-1]['fin'])
    if mejor is None or abs(t + 3) < abs(mejor[0] + 3):
        mejor = (t, f, P)
t, f, pal = mejor
print('elegida', f, t)
y = V.leer(f + '.mp3')
F = int(0.012 * V.SR)
seg = y[:int((pal[-1]['fin'] + 0.08) * V.SR)].copy(); seg[-F:] *= np.linspace(1, 0, F)
hueco = np.zeros(int(0.35 * V.SR), np.float32)
resto = y_old[int(corte * V.SR):].copy(); resto[:F] *= np.linspace(0, 1, F)
Y = np.concatenate([seg, hueco, resto])
off = (len(seg) + len(hueco)) / V.SR - corte
nuevas = [p for p in json.load(open(f + '.json'))] + [{**p, 'inicio': round(p['inicio'] + off, 3), 'fin': round(p['fin'] + off, 3)} for p in viejo if p['inicio'] >= corte]
V.escribir('voz/re_v2.mp3', Y)
json.dump({'palabras': nuevas, 'intro_fin': round(pal[-1]['fin'] + 0.4, 3)}, open('voz/re_v2.json', 'w'), ensure_ascii=False, indent=0)
print('dura', round(len(Y) / V.SR, 2))
