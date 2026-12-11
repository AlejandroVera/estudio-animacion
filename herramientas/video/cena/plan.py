"""Plan del sketch vertical «La cena de empresa» (Chico rosa sentado a la mesa, el jefe —el comercial— de pie con su
copa dando el discurso, tres compañeros aburridos). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (L[i] = inicio de la frase i; T = n-ésima aparición de una palabra; Tt = primera desde un instante)."""
import json, os
I = 'img/'
VOZ = json.load(open('voz/cn.json'))
L = [f['inicio'] for f in VOZ['frases']]
FN = [f['fin'] for f in VOZ['frases']]
PAL = VOZ['palabras']
lim = lambda x: x.strip('¿?¡!.,;:…«»"').lower()


def T(palabra, n=0):
    return [p['inicio'] for p in PAL if lim(p['texto']) == lim(palabra)][n]


def Tt(palabra, desde):
    return [p['inicio'] for p in PAL if lim(p['texto']) == lim(palabra) and p['inicio'] >= desde][0]


C = I + 'cv_'
VIVAS = {'JEFE': {'habla': [], 'escucha': [], 'parpadeo': C + 'j_parp.png'},
         'ROSA': {'habla': [], 'escucha': [], 'parpadeo': C + 'r_parp.png'},
         'COMP': {'habla': [], 'escucha': []}}   # los compañeros de mesa solo se mueven con sus gestos (aplausos)


def G(t0, t1, quien, n):
    return {'t0': t0, 't1': t1, 'quien': quien, 'img': C + n + '.png'}


def charla(t0, gestos=(), **k):
    d = {'t0': t0, 'fondo': I + 'es_charla.jpg', 'zoom': 1.12, 'cx': 0.5, 'cy': 0.48,
         'hablan': {'ROSA': {I + 'es_charla.jpg': [C + 'rboca.png']}, 'JEFE': {I + 'es_charla.jpg': [C + 'jboca.png']}},
         'vivas': VIVAS, 'gestos': list(gestos)}
    d.update(k)
    return d


def esc(n, t0, hablan=None, **k):
    d = {'t0': t0, 'fondo': I + n + '.jpg', 'zoom': 1.02, 'cx': 0.5, 'cy': 0.5, 'bocas': {}, 'habla': bool(hablan)}
    if hablan:
        d['hablan'] = {q: {I + x + '.jpg': [I + cp + '_boca.png'] for x, cp in m.items()} for q, m in hablan.items()}
    d.update(k)
    return d


def ch(t, n): return {'t': t, 'fondo': I + n + '.jpg'}
def alt(a, b_, cada, hasta=999): return {'imgs': [I + a + '.jpg', I + b_ + '.jpg'], 'cada': cada, 'hasta': hasta}


c = 0.08
J, R = 'JEFE', 'ROSA'
PERO = T('pero')
SOMOS2 = T('somos', 1)                  # «Somos una familia»
EN2 = Tt('en', L[2])                    # «En una familia…»
TODOS = T('todos')
PARA = Tt('para', L[4])
ENTRAN = T('entran')
A_LAS = Tt('a', T('prácticas'))         # «A las que vais a formar vosotros»
DE_NADA = Tt('de', L[8])
# aplausos tibios: los tres compañeros dan cuatro palmadas sin ganas
APL = [G(FN[0] + 0.15 + 0.32 * k, FN[0] + 0.47 + 0.32 * k, 'COMP', 'c_aplauden_a' if k % 2 == 0 else 'c_aplauden_b') for k in range(6)]
P = [
    charla(0, [G(0, T('ha') - c, J, 'j_dos'),                                    # «solo dos palabras»
               G(T('ha') - c, T('apretarse') - c, J, 'j_pecho'),                 # «ha sido un año duro, no os voy a engañar»
               ]),
    esc('br_cinturon', T('apretarse') - c, alterna=alt('br_cinturon', 'br_cinturon_b', 0.4)),   # «apretarse el cinturón, ajustar costes»
    charla(PERO - c, [G(PERO - c, SOMOS2 - c, J, 'j_palma'),                     # «pero si algo he aprendido… no somos una empresa»
                      G(SOMOS2 - c, L[1] - c, J, 'j_abre')] + APL +             # «somos una familia» (brinda hacia la mesa)
                     [G(L[1] - c, Tt('en', L[1]) - c, R, 'r_mano'),             # «Perdona, una pregunta» (levanta la mano)
                      G(Tt('en', L[1]) - c, L[2] - c, R, 'r_palmas'),           # «¿en enero va a haber subida de sueldo?»
                      G(L[2] - c, EN2 - c, J, 'j_senala'),                      # «Mira, eso es justo de lo que hablaba»
                      G(EN2 - c, TODOS - c, J, 'j_pecho')]),                    # «en una familia, cuando las cosas van mal»
    esc('br_roca', TODOS - c, alterna=alt('br_roca', 'br_roca_b', 0.45)),       # «todos arriman el hombro»
    charla(L[3] - c, [G(L[3] - c, L[4] - c, R, 'r_palmas'),                     # «¿Y cuando van bien?»
                      G(L[4] - c, PARA - c, J, 'j_hombro')]),                   # «Cuando van bien… se reinvierte»
    esc('br_yate', PARA - c, cambios=[ch(T('creciendo') - c, 'br_yate_b')]),    # «para que la familia siga creciendo»
    esc('es_pprosa', L[5] - c, {R: {'es_pprosa': 'es_pprosa'}}, cambios=[ch(FN[5] + 0.1, 'es_pprosa_b')]),   # «Ya.» y le mira escéptico
    esc('br_practicas', ENTRAN - c, alterna=alt('br_practicas', 'br_practicas_b', 0.5)),   # «entran dos personas nuevas en prácticas»
    charla(A_LAS - c, [G(A_LAS - c, FN[6] + 0.4, J, 'j_vosotros'),             # «a las que vais a formar vosotros»
                       G(A_LAS - c, 99, R, 'r_cruzado')]),
    esc('br_silencio', FN[6] + 0.4, cambios=[ch(FN[6] + 0.9, 'br_silencio_b')]),   # (silencio: aparece un grillo)
    charla(L[7] - c, [G(L[7] - c, T('postre') - c, J, 'j_aplaude')]),           # «¡Bueno! Que nadie se vaya sin probar el postre»
    esc('br_postre', T('postre') - c, alterna=alt('br_postre', 'br_postre_b', 0.3)),
    esc('es_ppjefe', L[8] - c, {J: {'es_ppjefe': 'es_ppjefe', 'es_ppjefe_b': 'es_ppjefe'}},
        cambios=[ch(DE_NADA - c, 'es_ppjefe_b')]),                              # «Recordad que la cena la paga la empresa» (en voz baja) / «¡De nada, chicos!»
    charla(FN[8] + 0.3, [G(FN[8] + 0.3, 99, R, 'r_camara')]),   # él mira a cámara
]
FIN = FN[-1] + 2.7
EF = [[T('apretarse') - 0.12, 'whoosh', -14], [T('ajustar') + 0.1, 'pop', -8],
      [PERO - 0.12, 'whoosh2', -16], [FN[0] + 0.15, 'aplauso', -14, 1.9],
      [TODOS - 0.12, 'whoosh', -14], [T('hombro') + 0.1, 'golpe', -12],
      [L[3] - 0.12, 'whoosh2', -16], [PARA - 0.12, 'whoosh', -14], [T('creciendo') - 0.05, 'confetti', -12, 1.5],
      [L[5] - 0.12, 'whoosh2', -16], [ENTRAN - 0.12, 'whoosh', -14], [ENTRAN + 0.5, 'papel', -12, 1.5],
      [A_LAS - 0.12, 'whoosh2', -16], [FN[6] + 0.45, 'grillo', -12, 1.8],
      [L[7] - 0.12, 'whoosh2', -16], [T('postre') - 0.12, 'whoosh', -14], [T('postre') + 0.2, 'trombon', -14, 1.3],
      [L[8] - 0.12, 'whoosh2', -16], [FN[8] + 0.3, 'whoosh', -16], [FN[8] + 0.6, 'sting', -14]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/cn.json', 'audio': 'voz/cn.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 88, 'max': 3, 'contorno': 14, 'mayusculas': True, 'cola': 0.15,
                          'colores': {'ROSA': [255, 100, 205], 'JEFE': [255, 226, 40]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for p in P:
    print(round(p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'))
