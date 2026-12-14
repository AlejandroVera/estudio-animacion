"""Plan del vídeo vertical «Comer deprisa» (Ana Cardo y el chico que come rápido). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/dp.json'))['palabras']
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
    # «Si te levantas de la mesa desabrochándote el pantalón,»
    esc('br_levanta', 0, zoom=1.12, cy=0.45, cambios=[ch(H('pantalón'), 'br_levanta_b')]),
    # «no es que hayas comido demasiado.»
    esc('es_ana_dedo', H('no'), ANA_PIE('es_ana_dedo'), zoom=1.3, cy=0.36),
    # «Cuando comes deprisa,»
    esc('br_deprisa', H('cuando'), zoom=1.3, cy=0.36, alterna=alt(['br_deprisa', 'br_deprisa_b'], 0.15)),
    # «con cada bocado te tragas también aire.»
    esc('br_aire', H('con'), zoom=1.0, cy=0.5, cambios=[ch(H('aire') - 0.05, 'br_aire_b')], rotulos=[R(H('aire'), 'AIRE', 1650, 'azul', 170)]),
    # «Ese aire se queda en el estómago y lo hincha como un globo.»
    esc('br_globo', H('ese'), zoom=1.12, cy=0.5, cambios=[ch(H('hincha'), 'br_globo_b')],
        rotulos=[R(H('ese') + 0.08, 'AIRE', 1650, 'azul', 170, H('queda'))]),
    # «Una parte la sueltas en un eructo,»
    esc('br_eructo_a', H('una'), zoom=1.25, cy=0.38, cambios=[ch(H('eructo'), 'br_eructo')]),
    # «y el resto sigue bajando hasta salir por donde ya sabes.»
    esc('br_pedo', F('y', T('eructo')), zoom=1.12, cy=0.5, cambios=[ch(H('salir'), 'br_pedo_b')]),
    # «Pero el gas es lo de menos.»
    esc('es_ana_si', H('pero'), ANA_PIE('es_ana_si'), zoom=1.2, cy=0.4),
    # «Lo importante es el freno.»
    esc('es_ana_piensa', F('lo', T('menos')), ANA_PIE('es_ana_piensa', 'es_ana_freno'), zoom=1.12, cy=0.42,
        cambios=[ch(H('freno'), 'es_ana_freno')], rotulos=[R(H('freno'), 'EL FRENO', 1660, 'rojo', 150)]),
    # «Cuando la comida llega al intestino, este manda una señal al cerebro para decirle que ya tienes suficiente.»
    esc('br_senal', F('cuando', T('freno')), zoom=1.15, cy=0.42, cambios=[ch(H('cerebro'), 'br_senal_b')],
        rotulos=[R(F('cuando', T('freno')) + 0.08, 'EL FRENO', 1660, 'rojo', 150, H('llega')), R(H('suficiente'), 'SUFICIENTE', 1600, 'verde', 130)]),
    # «El problema es que esa señal tarda en llegar unos veinte minutos.»
    esc('br_caracol', H('el', 0) if False else F('el', T('suficiente')), zoom=1.1, cy=0.45,
        alterna=alt(['br_caracol', 'br_caracol_b'], 0.5), rotulos=[R(H('veinte'), '20 MINUTOS', 1650, 'rojo', 140)]),
    # «Si comes despacio, te avisa cuando aún te queda medio plato.»
    esc('br_despacio', F('si', T('minutos')), zoom=1.3, cy=0.36, cambios=[ch(H('avisa'), 'br_despacio_b')],
        rotulos=[R(H('despacio'), 'DESPACIO', 1650, 'verde', 140)]),
    # «Si comes rápido, te avisa cuando ya no queda nada.»
    esc('br_rapido', F('si', T('plato')), zoom=1.3, cy=0.36, cambios=[ch(F('avisa', T('rápido')), 'br_rapido_b')],
        rotulos=[R(H('rápido'), 'RÁPIDO', 1650, 'rojo', 140)]),
    # «O sea que tu cuerpo sí te avisa,» «pero tú no le das tiempo.»
    esc('es_ana_frente', H('o'), ANA_PIE('es_ana_frente', 'es_ana_senala'), zoom=1.35, cy=0.36,
        cambios=[ch(H('tú'), 'es_ana_senala')]),
    # «Y esto no es una opinión mía.»
    esc('es_ana_ceja', F('y', T('tiempo')), ANA_PIE('es_ana_ceja'), zoom=1.2, cy=0.4),
    # «Una revisión de veintidós estudios»
    esc('es_ana_estudios', F('una', T('mía')), ANA_PIE('es_ana_estudios'), zoom=1.1, cy=0.45,
        rotulos=[R(H('veintidós'), '22 ESTUDIOS', 1650, 'negro', 140)]),
    # «vio que quien come deprisa come más,»
    esc('br_compara', H('vio'), zoom=1.0, cy=0.5, alterna=alt(['br_compara', 'br_compara_b'], 0.2),
        rotulos=[R(F('come', T('quien')), 'COME MÁS', 300, 'rojo', 130)]),
    # «y que comer despacio no te deja con más hambre después.»
    esc('br_sofa', F('y', T('más')), zoom=1.1, cy=0.45, rotulos=[R(H('hambre'), 'SIN HAMBRE', 300, 'verde', 130)]),
    # «Así que en tu próxima comida haz una prueba:»
    esc('es_ana_tenedor', H('así'), ANA_PIE('es_ana_tenedor'), zoom=1.2, cy=0.4),
    # «después de cada bocado deja el tenedor en la mesa,»
    esc('br_despacio', H('después', 1), zoom=1.2, cy=0.4, cambios=[ch(H('deja', 1), 'br_tenedor')]),
    # «y no lo cojas hasta haber tragado.»
    esc('br_tenedor_b', F('y', T('mesa', 1)), zoom=1.45, cy=0.36, cambios=[ch(H('tragado'), 'br_tenedor')]),
    # «Y cronométrate,»
    esc('br_crono', F('y', T('tragado')), zoom=1.25, cy=0.38, cambios=[ch(H('igual'), 'br_crono_b')]),
    # «porque igual no estás comiendo, estás aspirando.»
    esc('br_aspira', H('estás', 1), zoom=1.15, cy=0.42, alterna=alt(['br_aspira', 'br_aspira_b'], 0.15)),
]
GOLPES = [(H('demasiado'), 1.5, 0.5, 0.3), (H('como'), 1.45, 0.5, 0.5), (H('donde'), 1.7, 0.18, 0.62),
          (F('avisa', T('rápido')) + 0.05, 1.9, 0.8, 0.5), (H('aspirando') + 0.75, 1.35, 0.5, 0.4)]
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
EF += [[T('pantalón') + 0.05, 'pop', -12], [T('deprisa') - 0.1, 'cubiertos', -16, 1.2], [T('aire') - 0.05, 'trago', -12],
       [T('hincha'), 'magia', -16], [T('eructo') - 0.05, 'eructo', -12, 1.4], [T('salir') - 0.05, 'perro', -14],
       [T('sabes') - 0.1, 'whistle', -16], [T('freno') - 0.05, 'golpe', -14], [T('cerebro') - 0.05, 'ding', -14],
       [T('veinte') - 0.3, 'tictac', -14, 1.2], [T('avisa') - 0.05, 'campanilla', -14], [Tt('avisa', T('rápido')) - 0.05, 'trombon', -18, 1.5],
       [T('estudios') - 0.1, 'papel', -14], [T('deja', 1), 'plof', -14], [T('igual') - 0.05, 'clic', -12],
       [T('estás', 1) - 0.35, 'aspiradora', -16, FIN - T('estás', 1)]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/dp.json', 'audio': 'voz/dp.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for i, p in enumerate(P):
    fin_ = P[i + 1]['t0'] if i + 1 < len(P) else FIN
    print(round(p['t0'], 2), round(fin_ - p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'), 'GOLPE' if p.get('golpe') else '')
