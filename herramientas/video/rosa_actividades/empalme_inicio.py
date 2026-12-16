"""Rehace la PRIMERA frase (en la v1 «apuntarme a actividades» se oía «apuntarme actividades») y la empalma con el resto.
Deja voz/ac_v1b.* (luego voces_citas.py lee de ahí)."""
import json, sys, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('voz', '../voz.py')
sys.argv = ['voz.py', 'nada']
V = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(V)
except SystemExit:
    pass
frase = 'Mi psicólogo me ha dicho que si quiero conocer gente nueva, tengo que apuntarme a <break time="0.12s" /> actividades.'
resto = open('guion.txt').read().split('actividades.', 1)[1].strip()
viejo = json.load(open('voz/ac_v1.json'))['palabras']
pw = [w for w in viejo if w['tipo'] == 'word']
corte = pw[16]
assert corte['texto'].startswith('Que'), corte
y_old = V.leer('voz/ac_v1.mp3')
ELEGIR = 1   # la «a» más clara de las tres tomas
for intento in ([] if ELEGIR is not None else range(3)):
    audio, al = V.api_voz(frase, V.VOZ, despues=resto[:300])
    open(f'voz/_ini{intento}.mp3', 'wb').write(audio)
    pal = [w for w in V.palabras_de(al) if w['tipo'] == 'word']
    print(intento, len(pal), [(w['texto'], round(w['inicio'], 2), round(w['fin'], 2)) for w in pal[-3:]])
    json.dump(pal, open(f'voz/_ini{intento}.json', 'w'), ensure_ascii=False)

# --- empalme con la toma elegida (python3 empalme_inicio.py elegir N)
y = V.leer(f'voz/_ini{ELEGIR}.mp3'); pal = json.load(open(f'voz/_ini{ELEGIR}.json'))
a, act = pal[-2], pal[-1]
# el silencio de la pausa entre «a» y «actividades» se deja en 0,1 s
e = np.array([np.sqrt(np.mean(y[i:i + 441] ** 2)) for i in range(int(a['fin'] * V.SR), int(act['inicio'] * V.SR), 441)])
sil = np.nonzero(e < 30)[0]
s0 = int(a['fin'] * V.SR) + sil[0] * 441; s1 = int(a['fin'] * V.SR) + sil[-1] * 441 + 441
quita = max(0, (s1 - s0) - int(0.1 * V.SR))
c0 = s0 + (s1 - s0 - quita) // 2
y = np.concatenate([y[:c0], y[c0 + quita:]])
q = quita / V.SR
pal = [dict(w, inicio=w['inicio'] - (q if w['inicio'] > c0 / V.SR else 0), fin=w['fin'] - (q if w['fin'] > c0 / V.SR else 0)) for w in pal]
fin = pal[-1]['fin']
n0 = int((fin + 0.05) * V.SR)
hueco = np.zeros(int(0.12 * V.SR), np.float32)
b = y_old[int((corte['inicio'] - 0.06) * V.SR):]
out = np.concatenate([y[:n0], hueco, b])
V.escribir('voz/ac_v1b.mp3', out)
desp = (n0 + len(hueco)) / V.SR - (corte['inicio'] - 0.06)
nuevas = [dict(w, tipo='word') for w in pal] + [dict(w, inicio=w['inicio'] + desp, fin=w['fin'] + desp) for w in viejo if w['inicio'] >= corte['inicio'] - 0.01]
json.dump({'palabras': nuevas}, open('voz/ac_v1b.json', 'w'), ensure_ascii=False, indent=1)
print('silencio quitado', round(q, 2), 'desplazamiento', round(desp, 3))
