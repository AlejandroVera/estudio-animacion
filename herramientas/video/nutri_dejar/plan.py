"""Plan del vídeo vertical «Dejar el Ozempic» (Ana Cardo y la paciente de las croquetas). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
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
    d = {'t0': t0 - 0.08, 'vel': 0.015, 'texto': txt, 'x': x, 'y': y, 'color': col, 'tam': tam, 'centro': True, 'fijo': True, 'caja': True}
    if t1:
        d['t1'] = t1
    return d


def pac(*dibs, capa=None):
    return {'PACIENTE': {x: capa or dibs[0] for x in dibs}}


H = lambda pal, n=0: T(pal, n) - c
ANA_PIE = lambda *d: ana(*d, capa='es_ana')
F = lambda pal, desde: Tt(pal, desde) - c
P = [
    # «Cada vez tengo más pacientes que vienen a consulta para dejar el Ozempic.»
    esc('br_sala', 0, zoom=1.08, cy=0.5, cambios=[ch(H('consulta'), 'br_sala_c'), ch(H('ozempic'), 'br_sala_b')]),
    # «Con la inyección comían con la mitad de ganas.»
    esc('br_mesa', H('con'), zoom=1.15, cy=0.42, cambios=[ch(H('mitad'), 'br_mesa_b')]),
    # «Un año pasando por delante de la panadería»
    esc('br_panaderia', H('un'), zoom=1.05, cy=0.5, alterna=alt(['br_panaderia', 'br_panaderia_b'], 0.35), rotulos=[R(H('año'), '1 AÑO', 300, 'negro', 140)]),
    # «como quien pasa por delante de una notaría.»
    esc('br_notaria', H('como'), zoom=1.05, cy=0.5, alterna=alt(['br_notaria', 'br_notaria_b'], 0.35)),
    # «Y a las pocas semanas de dejarla,»
    esc('br_basura', F('y', T('notaría')), zoom=1.1, cy=0.5, cambios=[ch(H('dejarla'), 'br_basura_b')]),
    # «vuelve el hambre.»
    esc('br_nevera', H('vuelve'), zoom=1.12, cy=0.45, cambios=[ch(H('hambre'), 'br_nevera_b')], rotulos=[R(H('hambre'), 'HAMBRE', 1700, 'rojo', 170)]),
    # «No más que antes. La de siempre.»
    esc('es_ana_dedo', H('no'), ANA_PIE('es_ana_dedo', 'es_ana_si'), zoom=1.3, cy=0.36, cambios=[ch(F('la', T('antes')), 'es_ana_si')],
        rotulos=[R(H('no') + 0.08, 'HAMBRE', 1700, 'rojo', 170, H('la', 3) if False else F('la', T('antes')))]),
    # «Pero después de un año sin oírla, suena como el camión de la basura a las seis de la mañana.»
    esc('br_camion', H('pero'), zoom=1.1, cy=0.45, cambios=[ch(H('suena'), 'br_camion_b')],
        rotulos=[R(H('seis'), '6:00', 1680, 'rojo', 190)]),
    # «Una paciente me contó que se despertó a las tres pensando en croquetas. No en comérselas.»
    esc('br_tres', F('una', T('mañana')), zoom=1.08, cy=0.42, cambios=[ch(H('croquetas'), 'br_tres_b')], rotulos=[R(H('tres'), '3:00', 1680, 'rojo', 190)]),
    # «No en comérselas.»
    esc('es_ana_senala', F('no', T('croquetas')), ANA_PIE('es_ana_senala'), zoom=1.25, cy=0.38),
    # «En hacerlas.»
    esc('br_bechamel_b', H('en', 2) if False else F('en', T('comérselas')), zoom=1.1, cy=0.45, alterna=alt(['br_bechamel_b', 'br_bechamel_d'], 0.4)),
    # «Con bechamel casera.»
    esc('br_bechamel', F('con', T('hacerlas')), zoom=1.1, cy=0.45, alterna=alt(['br_bechamel', 'br_bechamel_c'], 0.25)),
    # «Ella, que no sabe ni hervir un huevo.»
    esc('br_huevo', H('ella'), zoom=1.1, cy=0.42, cambios=[ch(H('huevo'), 'br_huevo_b')]),
    # «Y lo que nadie te cuenta es que»
    esc('es_ana_frente', F('y', T('huevo')), ANA_PIE('es_ana_frente'), zoom=1.3, cy=0.36),
    # «el cuerpo defiende su peso.»
    esc('br_defiende', F('el', T('cuenta')), zoom=1.08, cy=0.48, cambios=[ch(H('defiende'), 'br_defiende_b')]),
    # «Los ensayos dicen que en un año vuelven dos tercios de lo perdido.»
    esc('br_grafica', H('los'), {'ANA': {'br_grafica': 'br_grafica_w', 'br_grafica_b': 'br_grafica_w'}}, zoom=1.1, cy=0.5, cambios=[ch(H('vuelven'), 'br_grafica_b')],
        rotulos=[R(H('dos'), '2/3 VUELVEN', 1700, 'rojo', 150)]),
    # «No es falta de voluntad.»
    esc('es_ana_ceja', F('no', T('perdido')), ANA_PIE('es_ana_ceja'), zoom=1.3, cy=0.36),
    # «Es fisiología, que tiene más fuerza de voluntad que tú.»
    esc('br_pulso', F('es', T('voluntad')), zoom=1.1, cy=0.45, cambios=[ch(H('fuerza'), 'br_pulso_b')],
        rotulos=[R(H('fisiología'), 'FiSiOLOGÍA', 300, 'verde', 140)]),
    # «Así que me piden un plan. Que funcione como el Ozempic, pero sin pincharse.»
    esc('br_plan', H('así'), zoom=1.05, cy=0.48, cambios=[ch(H('ozempic', 1), 'br_plan_b')],
        rotulos=[R(H('ozempic', 1), 'COMO OZEMPiC', 1560, 'azul', 120), R(F('sin', T('ozempic', 1)), 'SiN PiNCHAZOS', 1720, 'rojo', 120)]),
    # «Y sin hambre. Y que se note en dos semanas.»
    esc('es_ana_piensa', F('y', T('pincharse')), ANA_PIE('es_ana_piensa', 'es_ana_ceja'), zoom=1.2, cy=0.4,
        cambios=[ch(F('y', T('hambre', 1)), 'es_ana_ceja')],
        rotulos=[R(F('hambre', T('pincharse')), 'SiN HAMBRE', 1560, 'rojo', 120), R(F('note', T('pincharse')), 'EN 2 SEMANAS', 1720, 'rojo', 120)]),
    # «Al día siguiente me escribe una.»
    esc('es_ana', H('al'), ANA_PIE('es_ana'), zoom=1.3, cy=0.36),
    # «Ana, he visto en TikTok que la canela es el Ozempic natural.»
    esc('br_canela', H('ana'), {'PACIENTE': {'br_canela': 'br_canela_w', 'br_canela_b': 'br_canela_w'}}, zoom=1.05, cy=0.45, alterna=alt(['br_canela', 'br_canela_b'], 0.45)),
    # «Otra, que el vinagre de manzana antes de comer.»
    esc('br_vinagre', H('otra'), zoom=1.05, cy=0.45, cambios=[ch(H('comer'), 'br_vinagre_b')]),
    # «Y uno me trae un batido de una influencer que se llama el Ozempic de los pobres.»
    esc('br_batido', F('y', T('comer')), zoom=1.3, cy=0.55, cambios=[ch(H('batido'), 'br_batido_c'), ch(H('pobres'), 'br_batido_b')]),
    # «A los tres meses vuelve la de las croquetas.»
    esc('br_vuelve', F('a', T('pobres')), zoom=1.55, cx=0.32, cy=0.45, cambios=[ch(F('vuelve', T('meses')), 'br_vuelve_c')], rotulos=[R(F('tres', T('pobres')), '3 MESES DESPUÉS', 300, 'negro', 100)]),
    # «Con unos kilos y cara de haber suspendido.»
    esc('br_suspende', F('con', T('croquetas', 1)), zoom=1.0, cy=0.5, cambios=[ch(H('suspendido'), 'br_suspende_b')]),
    # «Y le digo que no ha suspendido nada, que su cuerpo ha hecho exactamente lo que se esperaba.»
    esc('br_final', F('y', T('suspendido')), {'ANA': {'br_final': 'br_final_w', 'br_final_b': 'br_final_w', 'br_final_c': 'br_final_w'}}, zoom=1.12, cy=0.45,
        cambios=[ch(H('nada'), 'br_final_c'), ch(H('esperaba'), 'br_final_b')]),
]
GOLPES = [(H('notaría'), 1.5, 0.45, 0.33), (H('seis'), 1.6, 0.5, 0.33), (H('hervir'), 1.5, 0.5, 0.3),
          (H('esperaba') + 0.7, 1.35, 0.32, 0.38)]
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
FIN = PAL[-1]['fin'] + 2.2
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
EF += [[T('ozempic') - 0.05, 'magia', -18], [T('dejarla') - 0.05, 'plof', -14], [T('hambre') - 0.05, 'tripas', -10],
       [T('camión') - 0.6, 'camion', -12, 3], [T('suena') - 0.05, 'tripas', -10], [T('croquetas') - 0.1, 'magia', -16],
       [T('huevo') - 0.3, 'tictac', -18, 0.8], [T('fuerza') - 0.02, 'golpe', -12], [T('escribe') - 0.05, 'notificacion', -12],
       [T('comer') - 0.05, 'trombon', -20, 1.0], [T('pobres') - 0.05, 'whistle' if os.path.exists('efectos/whistle.mp3') else 'pop', -18],
       [T('suspendido') - 0.1, 'trombon', -16, 1.6], [T('esperaba'), 'ding', -16]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/oz.json', 'audio': 'voz/oz.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for i, p in enumerate(P):
    fin_ = P[i + 1]['t0'] if i + 1 < len(P) else FIN
    print(round(p['t0'], 2), round(fin_ - p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'), 'GOLPE' if p.get('golpe') else '')
