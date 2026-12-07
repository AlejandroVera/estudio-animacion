"""Plan del vídeo vertical «Fibermaxxing» (Ana Cardo). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/fb.json'))['palabras']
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


def pac(*dibs, capa=None):
    return {'PACIENTE': {x: capa or dibs[0] for x in dibs}}


H = lambda pal, n=0: T(pal, n) - c       # corte justo antes de la palabra
RY = 1600
H = lambda pal, n=0: T(pal, n) - c
RY = 1600
P = [
    # «Mi paciente ha hecho fibermaxing.»
    esc('br_cocina', 0, zoom=1.08, cy=0.48, alterna=alt(['br_cocina', 'br_cocina_b'], 0.55), rotulos=[R(H('fibermaxing'), 'FIBERMAXXING', RY, 'rojo', 110)]),
    # «Lleva tres días sin salir del baño y dice que se siente ligerísima.»
    esc('br_bano', H('lleva'), zoom=1.08, cy=0.48, alterna=alt(['br_bano', 'br_bano_revista', 'br_bano_b', 'br_bano_avena'], 0.6, hasta=H('dice')),
        rotulos=[R(H('tres'), '3 DÍAS', 300, 'negro', 130)]),
    esc('br_flota', H('ligerísima') - 0.3, zoom=1.05, cy=0.48),
    # «Normal. Ya no le queda nada dentro.»
    esc('es_ana_ceja', H('normal'), ana('es_ana_ceja', 'es_ana_frente', capa='es_ana'), zoom=1.45, cy=0.34, cambios=[ch(H('nada'), 'es_ana_frente')]),
    # «Fibermaxing. Que es comer fibra como si mañana la prohibieran.»
    esc('br_super', H('fibermaxing', 1), zoom=1.08, cy=0.5, alterna=alt(['br_super', 'br_super_b'], 0.5),
        rotulos=[R(H('fibermaxing', 1), 'FIBERMAXXING', 300, 'rojo', 100)]),
    # «Lo vio en un vídeo de una chica que desayuna avena, come avena y cena avena. Y chía.»
    esc('br_influ', H('lo'), zoom=1.05, cy=0.5, cambios=[ch(H('y', 1) if False else Tt('y', T('cena')) + 0.6, 'br_influ_b')]),
    # «Chía hasta en el café.»
    esc('br_chia', H('chía', 1), zoom=1.05, cy=0.5),
    # «Cuarenta y dos millones de visualizaciones.»
    esc('br_influ_b', H('cuarenta'), zoom=1.3, cy=0.45, rotulos=[R(H('cuarenta'), '42.000.000', 1600, 'rojo', 120)]),
    # «Esta paciente, el mes pasado, no comía lentejas porque la hinchaban.»
    esc('br_lentejas', H('esta'), zoom=1.05, cy=0.48, rotulos=[R(H('mes'), 'HACE UN MES', 300, 'negro', 100)]),
    # «Ahora va por sesenta gramos de fibra al día. Lo recomendado son veinticinco.»
    esc('br_cuchara', H('ahora'), zoom=1.08, cy=0.48, alterna=alt(['br_cuchara', 'br_cuchara_b'], 0.45),
        rotulos=[R(H('sesenta'), '60 G', 1600, 'rojo', 170, H('lo', 1) if False else Tt('lo', T('día')) - c),
                 R(Tt('lo', T('día')) - c, 'RECOMENDADO: 25 G', 1600, 'verde', 90)]),
    # «Y casi sin agua, porque el agua no sale en el vídeo.»
    esc('br_cuchara_b', Tt('y', T('veinticinco')) - c, zoom=1.4, cx=0.62, cy=0.5),
    # «Me hace la videollamada desde el baño. Con fondo de azulejos.»
    esc('es_pantalla', H('me', 1) if False else Tt('me', T('vídeo', 1)) - c, zoom=1.05, cy=0.42, alterna=alt(['es_pantalla', 'es_pantalla_papel', 'es_pantalla_b', 'es_pantalla_avena'], 0.75)),
    # «Y yo, muy profesional, le explico que la fibra se sube poco a poco, unos gramos por semana, y siempre con agua.»
    esc('es_llamada', Tt('y', T('azulejos')) - c, ana('es_llamada', 'es_llamada_b', 'es_llamada_cuenta', 'es_llamada_senala', 'es_llamada_frente', capa='es_llamada'), zoom=1.45, cx=0.68, cy=0.5,
        cambios=[ch(H('explico'), 'es_llamada_senala'), ch(H('poco'), 'es_llamada_cuenta'), ch(H('siempre'), 'es_llamada_b')]),
    # «Que la fibra sin agua es cemento.»
    esc('br_cemento', Tt('que', T('agua', 2)) - c, zoom=1.05, cy=0.5),
    # «Y ella asiente y me dice que vale, pero que la del vídeo está monísima.»
    esc('es_pantalla_b', Tt('y', T('cemento')) - c, zoom=1.1, cy=0.42, alterna=alt(['es_pantalla_b', 'es_pantalla_pulgar', 'es_pantalla_b', 'es_pantalla_hombros'], 0.7, hasta=H('pero')),
        cambios=[ch(H('pero'), 'es_pantalla_chia')]),
    # «Le propongo un plan alternativo de alimentación. Y me pregunta cómo se llama eso. Pues comer bien.»
    esc('es_ana_si', H('propongo') - 0.25, ana('es_ana_si', 'es_ana', 'es_ana_dedo', 'es_ana_piensa', 'es_ana_jarras', capa='es_ana'), zoom=1.25, cy=0.38,
        cambios=[ch(H('propongo') - 0.25, 'es_ana_dedo'), ch(H('pregunta'), 'es_ana_piensa'), ch(H('pues'), 'es_ana_si')]),
    # «No, pero en inglés. Que si no tiene nombre en inglés no lo hace nadie.»
    esc('es_pantalla', Tt('no', T('bien')) - c, pac('es_pantalla', 'es_pantalla_b', 'es_pantalla_hombros', capa='es_pantalla'), zoom=1.1, cy=0.42,
        cambios=[ch(Tt('que', T('inglés')) - c, 'es_pantalla_hombros')]),
    # «Así que me lo invento. Watermaxing.»
    esc('es_ana_senala', Tt('así', T('nadie')) - c, ana('es_ana_senala', capa='es_ana'), zoom=1.25, cy=0.38),
    esc('es_agua', H('watermaxing') - 0.15, ana('es_agua'), zoom=1.15, cy=0.4, rotulos=[R(H('watermaxing'), 'WATERMAXXING', 1600, 'azul', 110)]),
    # «Lo apunta encantada.»
    esc('es_pantalla_apunta', Tt('lo', T('watermaxing')) - c, zoom=1.08, cy=0.42,
        cambios=[ch(T('encantada') + 0.35, 'es_pantalla_ensena')]),
]

GOLPES = [(H('lentejas'), 1.5, 0.55, 0.42), (H('veinticinco'), 1.25, 0.5, 0.45),
          (H('es', 2) if False else Tt('es', T('agua', 2)) - c, 1.45, 0.5, 0.65), (H('vídeo', 2), 1.35, 0.5, 0.4)]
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
EF += [[T('baño') - 0.1, 'cisterna', -16, 2.0], [T('ligerísima') - 0.1, 'magia', -16], [T('prohibieran') - 0.1, 'sting', -16],
       [T('millones') - 0.1, 'notificacion', -14], [T('hinchaban') - 0.1, 'trombon', -16, 1.5], [T('sesenta') - 0.05, 'ding', -14],
       [T('agua', 1) - 0.1, 'agua', -16, 1.5], [T('cemento') - 0.2, 'obra', -14, 2.0], [T('watermaxing') - 0.1, 'magia', -14],
       [T('apunta') + 0.1, 'boli', -12]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/fb.json', 'audio': 'voz/fb.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2,
                          'colores': {'PACIENTE': [255, 226, 40]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for p in P:
    print(round(p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'))
