"""Plan del vídeo vertical «Ozempic» (Ana Cardo). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/oz.json'))['palabras']
lim = lambda x: x.strip('¿?¡!.,;:«»"…').lower()


def T(palabra, n=0):
    return [p['inicio'] for p in PAL if lim(p['texto']) == lim(palabra)][n]


def Tt(palabra, desde):
    return [p['inicio'] for p in PAL if lim(p['texto']) == lim(palabra) and p['inicio'] >= desde][0]


c, b = 0.06, 0.1


def esc(n, t0, hablan=None, **k):
    """hablan = {QUIEN: {dibujo: capa de boca}}"""
    d = {'t0': t0, 'fondo': I + n + '.jpg', 'zoom': 1.0, 'cx': 0.5, 'cy': 0.5, 'bocas': {}, 'habla': bool(hablan)}
    if hablan:
        d['hablan'] = {q: {I + x + '.jpg': [I + cp + '_boca.png'] for x, cp in m.items()} for q, m in hablan.items()}
    d.update(k)
    return d


def ana(*dibs, capa=None):
    return {'ANA': {x: capa or dibs[0] for x in dibs}}


def ch(t, n): return {'t': t, 'fondo': I + n + '.jpg'}


def alt(imgs, cada, desde=0, hasta=999):
    return {'imgs': [I + x + '.jpg' for x in imgs], 'cada': cada, 'desde': desde, 'hasta': hasta}


def R(t0, txt, y, col='negro', tam=120, t1=None, x=540):
    d = {'t0': t0, 'texto': txt, 'x': x, 'y': y, 'color': col, 'tam': tam, 'centro': True, 'fijo': True, 'caja': True}
    if t1:
        d['t1'] = t1
    return d


def sen(*dibs, capa=None):
    return {'SENORA': {x: capa or dibs[0] for x in dibs}}


H = lambda pal, n=0: T(pal, n) - c       # corte justo antes de la palabra
RY = 1600
H = lambda pal, n=0: T(pal, n) - c
RY = 1600
P = [
    # «Antes me pedían dietas.»
    esc('br_antes', 0, zoom=1.08, cy=0.45, rotulos=[R(H('dietas'), 'DIETAS', RY, 'negro', 140)]),
    # «Ahora me piden el pinchazo.»
    esc('br_ahora', H('ahora'), zoom=1.08, cy=0.45, rotulos=[R(H('pinchazo'), 'EL PINCHAZO', RY, 'rojo', 130)]),
    # «Entra una señora en la consulta,»
    esc('es_entra', H('entra'), zoom=1.1, cy=0.48),
    # «se sienta y, antes de decirme su nombre, me dice:»
    esc('es_senora', H('se'), ana('es_senora'), zoom=1.15, cy=0.45),
    # «Vengo a por lo del Ozempic.»
    esc('es_secreto', H('vengo'), sen('es_secreto'), zoom=1.05, cy=0.42),
    # «Le explico que soy nutricionista, que yo no receto.»
    esc('es_ana_si', H('le'), ana('es_ana_si', 'es_ana', capa='es_ana'), zoom=1.25, cy=0.38,
        alterna=alt(['es_ana_si', 'es_ana'], 0.7)),
    # «Y me mira decepcionada: ¿Y tú no podrías hacer algo para conseguírmela?»
    esc('es_decepcion', Tt('y', T('receto')) - c, sen('es_decepcion'), zoom=1.05, cy=0.42),
    # «Señora, soy nutricionista,»
    esc('es_ana_ceja', H('señora', 1), ana('es_ana_ceja', capa='es_ana'), zoom=1.4, cy=0.33),
    # «no camello.»
    esc('br_camello', H('no', 3) if False else Tt('no', T('nutricionista', 1)) - c, zoom=1.08, cy=0.45,
        alterna=alt(['br_camello', 'br_camello_b'], 0.35)),
    # «Le digo que es un medicamento para la diabetes.»
    esc('es_senora_b', H('medicamento'), ana('es_senora_b', capa='es_senora'), zoom=1.15, cy=0.45,
        rotulos=[R(H('diabetes'), 'DIABETES', RY, 'rojo', 130)]),
    # «Y me contesta que su prima no tiene diabetes y ha perdido doce kilos.»
    esc('es_senora_movil', Tt('y', T('diabetes')) - c, zoom=1.15, cy=0.45),
    esc('br_prima', H('prima'), zoom=1.05, cy=0.5, rotulos=[R(H('doce'), '-12 KG', 1550, 'rojo', 160)]),
    # «Yo le contesto que le puedo enseñar a comer. Hacemos un plan y le vuelvo a citar.»
    esc('es_senora_plan', Tt('yo', T('kilos')) - c, ana('es_senora_plan', capa='es_senora'), zoom=1.15, cy=0.45),
    # «A la semana siguiente me dice que lo ha comprado en una web que se llama tu farmacia barata punto com.»
    esc('br_web', Tt('a', T('citar')) - c, zoom=1.05, cy=0.5,
        rotulos=[R(H('semana'), 'UNA SEMANA DESPUÉS', 1480, 'negro', 90, H('tu')), R(H('tu'), 'tufarmaciabarata.com', 1650, 'rojo', 72)]),
    # «Las instrucciones están en ruso y quiere que le confirme si lo de dentro es lo que pone fuera.»
    esc('br_caja', H('las'), zoom=1.05, cy=0.5),
    # «Yo no lo sé. Ella tampoco.»
    esc('es_senora', Tt('yo', T('fuera')) - c, ana('es_senora'), zoom=1.15, cy=0.45),
    # «Pero ya se ha pinchado dos veces.»
    esc('es_secreto', H('pero'), zoom=1.05, cy=0.42, rotulos=[R(H('dos'), 'x2', 1600, 'rojo', 200)]),
    # «Me dice que aprendió a ponérselo de una chica con un millón de seguidores que usaba un filtro de orejas de conejo.»
    esc('br_influencer', Tt('me', T('veces')) - c, zoom=1.05, cy=0.5, rotulos=[R(H('millón'), '1.000.000 SEGUIDORES', 1700, 'negro', 70)]),
    # «Médica no es. Nutricionista tampoco.»
    esc('es_ana_ceja', H('médica'), ana('es_ana_ceja', capa='es_ana'), zoom=1.25, cy=0.38),
    # «Así que, cansada, he puesto un cartel en la fachada de la consulta: Aquí no hay Ozempic.»
    esc('es_fachada', H('así'), zoom=1.08, cy=0.5),
    # «Desde entonces entra todo el mundo a preguntar cuándo nos llega.»
    esc('br_cola', H('desde'), zoom=1.05, cy=0.5),
]

GOLPES = [(H('ozempic'), 1.45, 0.5, 0.4), (H('conseguírmela'), 1.35, 0.5, 0.42), (H('tu'), 1.45, 0.5, 0.42),
          (H('dentro'), 1.5, 0.5, 0.48), (H('filtro'), 1.5, 0.5, 0.35), (H('aquí'), 1.7, 0.8, 0.43),
          (H('llega'), 1.4, 0.6, 0.4)]
nuevos = []
for t, z, gx, gy in GOLPES:
    base = [p for p in P if p['t0'] <= t][-1]
    g = copy.deepcopy(base)
    f = g['fondo']
    for cmb in g.get('cambios', []):
        if cmb['t'] <= t:
            f = cmb['fondo']
    g.update(t0=t, zoom=z, cx=gx, cy=gy, fondo=f, cambios=[x for x in g.get('cambios', []) if x['t'] > t], golpe=True)
    if g.get('alterna', {}).get('hasta', 999) < t:
        g.pop('alterna')
    nuevos.append(g)
P = sorted(P + nuevos, key=lambda p: p['t0'])
FIN = PAL[-1]['fin'] + 2.0
EF = []
prev = None
for i, p in enumerate(P):
    if i and not p.get('golpe') and p['fondo'] != prev:
        EF.append([p['t0'] - 0.1, 'whoosh' if i % 2 else 'whoosh2', -16])
    if p.get('golpe'):
        EF.append([p['t0'] - 0.08, 'whoosh2', -18])
    for r in p.get('rotulos', []):
        if not p.get('golpe'):
            EF.append([r['t0'], 'pop', -14])
    prev = p['fondo']
EF += [[T('entra') - 0.1, 'puerta', -14], [T('decepcionada') + 0.2, 'trombon', -16, 1.5], [T('camello') - 0.1, 'sting', -14],
       [T('doce') - 0.05, 'ding', -14], [T('web') - 0.3, 'teclado', -16, 1.5], [T('ruso') - 0.1, 'magia', -18],
       [T('veces') - 0.1, 'tirita', -14], [T('millón') - 0.1, 'notificacion', -14], [T('cartel') - 0.1, 'rip', -14],
       [T('desde') - 0.1, 'murmullo', -18, 3.0]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/oz.json', 'audio': 'voz/oz.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2,
                          'colores': {'SENORA': [255, 226, 40]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for p in P:
    print(round(p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'))
