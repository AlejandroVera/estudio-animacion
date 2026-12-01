"""Plan del sketch vertical «El banco» (Chico rosa + el señor, sentados frente a una obra). Montar con
herramientas/shorts/montar_vertical.py plan.json salida.mp4. Todos los tiempos salen de la voz (L[i] = inicio de la frase i)."""
import json, os
I = 'img/'
VOZ = json.load(open('voz/bc.json'))
L = [f['inicio'] for f in VOZ['frases']]
PAL = VOZ['palabras']
lim = lambda x: x.strip('¿?¡!.,;:…«»"').lower()


def T(palabra, n=0):
    return [p['inicio'] for p in PAL if lim(p['texto']) == lim(palabra)][n]


C = I + 'cv_'
VIVAS = {'SENOR': {'habla': [], 'escucha': [], 'parpadeo': C + 's_parp.png'},
         'ROSA': {'habla': [], 'escucha': [], 'parpadeo': C + 'r_parp.png'}}


def G(t0, t1, quien, n):
    return {'t0': t0, 't1': t1, 'quien': quien, 'img': C + n + '.png'}


def charla(t0, gestos=(), **k):
    d = {'t0': t0, 'fondo': I + 'es_charla.jpg', 'zoom': 1.08, 'cx': 0.5, 'cy': 0.6,
         'hablan': {'ROSA': {I + 'es_charla.jpg': [C + 'rboca.png']}, 'SENOR': {I + 'es_charla.jpg': [C + 'sboca.png']}},
         'vivas': VIVAS, 'gestos': list(gestos), 'sub_y': 300}
    d.update(k)
    return d


def esc(n, t0, hablan=None, **k):
    d = {'t0': t0, 'fondo': I + n + '.jpg', 'zoom': 1.0, 'cx': 0.5, 'cy': 0.5, 'bocas': {}, 'habla': bool(hablan)}
    if hablan:
        d['hablan'] = {q: {I + x + '.jpg': [I + cp + '_boca.png'] for x, cp in m.items()} for q, m in hablan.items()}
    d.update(k)
    return d


def ch(t, n): return {'t': t, 'fondo': I + n + '.jpg'}
def alt(a, b_, cada): return {'imgs': [I + a + '.jpg', I + b_ + '.jpg'], 'cada': cada}


c = 0.08
P = [
    charla(0, [G(0, L[1] - c, 'ROSA', 'r_senala'),                                   # «¿qué están construyendo?»
               G(L[1] - c, T('vengo') - c, 'SENOR', 's_baston')]),                  # «pisos. ciento veinte»
    esc('br_primera', T('primera') - c),                                            # «desde que pusieron la primera piedra»
    charla(L[2] - c, [G(L[2] - c, L[3] - c, 'ROSA', 'r_palmas'),                    # «¿y cuándo fue eso?»
                      G(L[3] - c, L[3] - c, 'SENOR', 's_dedo')]),
    esc('br_pesetas', L[3] - c, zoom=1.9, cx=0.6, cy=0.25),                        # «cuando todavía…»: él en el banco ante el solar vacío
    esc('br_pesetas', T('pesetas') - c, zoom=1.9, cx=0.4, cy=0.75),                 # «…en pesetas»: paga en el kiosco con 100 pesetas
    charla(L[4] - c, [G(L[4] - c, L[5] - c, 'ROSA', 'r_ilusion'),                   # «¡pues igual me apunto!»
                      G(L[5] - c, T('protegen') - c, 'SENOR', 's_dedo')]),          # «sí, sí»
    esc('br_proteccion', T('protegen') - c),                                        # «protegen el precio, para que no baje»
    charla(L[6] - c, [G(L[6] - c, L[7] - c, 'ROSA', 'r_palmas'),                    # «¿y cuánto cuestan?»
                      G(L[7] - c, T('vendieron') - c, 'SENOR', 's_dagual')]),       # «da igual, ya no queda ninguno»
    esc('br_fondo', T('vendieron') - c, cambios=[ch(T('luxemburgo') - c, 'br_fondo_b')]),   # «…a un fondo de Luxemburgo»
    charla(L[8] - c, [G(L[8] - c, 99, 'ROSA', 'r_palmas')]),                       # «¿y para qué quiere un fondo…?»
    esc('br_alquiler', L[9] - c, cambios=[ch(T('ti') - c, 'br_alquiler_b')]),  # «para alquilártelos a ti»: el casero de Luxemburgo
    esc('es_hucha', L[10] - c, {'ROSA': {'es_hucha': 'es_hucha', 'es_hucha_b': 'es_hucha'}},
        alterna=alt('es_hucha', 'es_hucha_b', 0.3)),                                # «así no hay quién ahorre»: la hucha vacía, sale una polilla
    charla(L[11] - c, [G(L[11] - c, 99, 'SENOR', 's_pecho')]),                      # «yo me compré el mío…»
    esc('br_sarten', T('veinticinco') - c),
    esc('br_sarten', T('sartén') - c, zoom=1.6, cx=0.4, cy=0.5),                 # golpe a la sartén   # «a los veinticinco… una sartén»
    charla(L[12] - c, [G(L[12] - c, L[13] - c, 'ROSA', 'r_cruzado')]),               # (suspira) «¿y usted qué hace aquí…?»: los dos en el banco
    charla(L[13] - c, [G(L[13] - c, 99, 'SENOR', 's_pecho')]),                      # «¿yo? vigilando mi inversión»
    esc('es_llaves', T('comprado') - c, {'SENOR': {'es_llaves': 'es_llaves', 'es_llaves_b': 'es_llaves'}},
        alterna=alt('es_llaves', 'es_llaves_b', 0.45)),                             # «me he comprado tres»
]
FIN = PAL[-1]['fin'] + 2.0
EF = [[0.0, 'obra', -20, round(FIN, 2)], [T('primera') - 0.1, 'telarana', -12], [T('pesetas') + 0.25, 'caja', -18],
      [T('protegen'), 'cadenas', -11], [T('vendieron') - 0.1, 'whoosh2', -13], [T('luxemburgo') - 0.05, 'sello', -9],
      [L[9] - 0.12, 'whoosh2', -13], [T('ti'), 'caja', -14], [L[10] - 0.12, 'whoosh', -13], [L[10] + 0.2, 'llaves', -20], [T('veinticinco') - 0.12, 'whoosh2', -13],
      [T('sartén') - 0.05, 'sarten', -9], [L[12] - 0.5, 'suspiro', -11], [T('comprado') - 0.1, 'whoosh', -13],
      [T('tres') + 0.1, 'llaves', -9], [PAL[-1]['fin'] + 0.3, 'ding', -12],
      [L[3] - 0.12, 'whoosh', -16], [T('protegen') - 0.12, 'whoosh', -14], [T('primera') - 0.12, 'whoosh2', -14]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/bc.json', 'audio': 'voz/bc.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 250, 'tam': 88, 'max': 3, 'contorno': 14, 'mayusculas': True, 'cola': 0.2,
                          'colores': {'ROSA': [255, 100, 205], 'SENOR': [255, 226, 40]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for p in P:
    print(round(p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'))
