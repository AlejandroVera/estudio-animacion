"""La intro iba atropellada («la veo muy atropellada»): rehace el primer párrafo con pausas de la propia voz (<break>), sin
acelerar, y lo empalma con el resto de la locución original (desde «Nueve menos trece»). Parte de voz/np_v0 (la toma
original) y escribe voz/np_v1; luego voces_citas.py pone las voces de Lorena (y no recorta las pausas de la intro)."""
import json, os, sys, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('voz', '../voz.py')
sys.argv = ['voz.py', 'nada']
V = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(V)
except SystemExit:
    pass
ANA = 'eZxqQzb5CuYo3Kl6EXfZ'
intro = ('Ayer mi paciente tenía la cena de Navidad de su empresa. <break time="0.55s" /> Y me pidió permiso. '
         '<break time="0.4s" /> Para ir. <break time="0.65s" /> Le dije que sí, que es una cena, <break time="0.25s" /> no un examen. '
         '<break time="0.55s" /> Y me dice: <break time="0.3s" /> vale, pero te mando foto de cada plato antes de comérmelo. '
         '<break time="0.4s" /> Por si acaso.')
despues = 'Nueve menos trece. Foto. Un trozo de pan.'
viejo = json.load(open('voz/np_v0.json'))['palabras']
w = [p for p in viejo if p['tipo'] == 'word']
i9 = next(i for i, p in enumerate(w) if p['texto'] == 'Nueve')
corte = w[i9]['inicio'] - 0.12
y_old = V.leer('voz/np_v0.mp3')
if os.path.exists('voz/_intro_pal.json') and '--rehacer' not in sys.argv[1:] :
    PAL0 = json.load(open('voz/_intro_pal.json'))
else:
    audio, al = V.api_voz(intro, ANA, despues=despues)
    open('voz/_intro.mp3', 'wb').write(audio); PAL0 = V.palabras_de(al); json.dump(PAL0, open('voz/_intro_pal.json', 'w'))
y = V.leer('voz/_intro.mp3')
pal = [p for p in PAL0 if p['tipo'] == 'word']
F = int(0.012 * V.SR)
seg = y[:int((pal[-1]['fin'] + 0.08) * V.SR)].copy(); seg[-F:] *= np.linspace(1, 0, F)
hueco = np.zeros(int(0.45 * V.SR), np.float32)
resto = y_old[int(corte * V.SR):].copy(); resto[:F] *= np.linspace(0, 1, F)
Y = np.concatenate([seg, hueco, resto])
off = (len(seg) + len(hueco)) / V.SR - corte
nuevas = PAL0 + [{**p, 'inicio': round(p['inicio'] + off, 3), 'fin': round(p['fin'] + off, 3)} for p in viejo if p['inicio'] >= corte]
V.escribir('voz/np_v1.mp3', Y)
json.dump({'palabras': nuevas, 'intro_fin': round(pal[-1]['fin'], 3)}, open('voz/np_v1.json', 'w'), ensure_ascii=False, indent=0)
print('dura', round(len(Y) / V.SR, 2), 'intro', round(pal[-1]['fin'], 2), 's')
