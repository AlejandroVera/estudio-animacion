"""Plan del vídeo vertical «La creatina» (Ana Cardo y el paciente). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/cr.json'))['palabras']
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


H = lambda pal, n=0: T(pal, n) - c
RY = 1600
CON = ana('es_consulta', 'es_consulta_b', 'es_consulta_dedo', 'es_consulta_asiente', 'es_consulta_hombros', capa='es_consulta')
ANA_PIE = lambda *d: ana(*d, capa='es_ana')
P = [
    # «Hoy un paciente me pregunta si deja la creatina,»
    esc('es_lado', 0, ana('es_lado', 'es_lado_b', capa='es_lado'), zoom=1.12, cy=0.45, cambios=[ch(H('creatina'), 'es_lado_b')]),
    # «que se le está cayendo el pelo.»
    esc('br_peine', H('que'), zoom=1.05, cy=0.42),
    # «Tiene cuarenta y cinco años y entradas desde la mili.»
    esc('br_mili', H('tiene'), zoom=1.05, cy=0.45, rotulos=[R(H('cuarenta'), '45 AÑOS', RY, 'rojo', 130)]),
    # «Pero lo ha leído en un comentario,»
    esc('br_movil', H('pero'), zoom=1.05, cy=0.45),
    # «así que se lo explico.»
    esc('es_ana_si', H('así'), ANA_PIE('es_ana_si', 'es_ana'), zoom=1.3, cy=0.36, cambios=[ch(H('explico'), 'es_ana')]),
    # «La creatina se suele tomar en dosis de cinco gramos.»
    esc('es_ana_bote', Tt('la', T('explico')) - c, ANA_PIE('es_ana_bote'), zoom=1.2, cy=0.38),
    esc('br_cuchara', H('dosis'), zoom=1.05, cy=0.5, rotulos=[R(H('cinco', 1), '5 G', 300, 'rojo', 170)]),
    # «Viajan por la sangre hasta el músculo,»
    esc('br_sangre', H('viajan'), zoom=1.05, cy=0.5),
    # «y el músculo los guarda como una batería para los primeros segundos de esfuerzo.»
    esc('br_bateria', Tt('y', T('músculo')) - c, zoom=1.05, cy=0.48, cambios=[ch(H('esfuerzo'), 'br_bateria_b')]),
    # «Para el resto de la serie estás tú solo.»
    esc('br_banca', H('para', 1) if False else Tt('para', T('esfuerzo')) - c, zoom=1.05, cy=0.45),
    # «Las primeras semanas la báscula sube y él, asustado, que ha engordado.»
    esc('br_bascula', H('las'), zoom=1.05, cy=0.45, rotulos=[R(H('sube'), '+1,5 KG', 300, 'rojo', 140)]),
    # «No es grasa.»
    esc('es_ana_frente', Tt('no', T('engordado')) - c, ANA_PIE('es_ana_frente'), zoom=1.3, cy=0.36),
    # «Es agua que el músculo mete para dentro.»
    esc('br_esponja', Tt('es', T('grasa')) - c, zoom=1.05, cy=0.48),
    # «A la cuarta semana el músculo está lleno, ya no cabe más.»
    esc('br_esponja_b', H('a'), zoom=1.05, cy=0.48, rotulos=[R(H('cuarta'), 'SEMANA 4', 300, 'azul', 130)]),
    # «Y ojo, que la creatina sola no te da músculo.»
    esc('es_ana_dedo', H('ojo') - 0.2, ANA_PIE('es_ana_dedo', 'es_ana_ceja'), zoom=1.3, cy=0.36, cambios=[ch(H('sola'), 'es_ana_ceja')]),
    # «Te deja hacer alguna repetición más, y esas repeticiones, mes a mes, son el músculo.»
    esc('br_gym_b', H('te', 1) if False else Tt('te', T('sola')) - c, zoom=1.05, cy=0.45,
        alterna=alt(['br_gym_b', 'br_gym'], 0.45), rotulos=[R(H('alguna'), '+1 REPETICIÓN', 300, 'verde', 110, H('mes')),
                                                         R(H('mes'), 'MES A MES', 300, 'verde', 120)]),
    # «O sea, que hay que ir al gimnasio.»
    esc('es_ana_senala', H('o'), ANA_PIE('es_ana_senala'), zoom=1.3, cy=0.36),
    # «Y lo del pelo.»
    esc('es_ana_piensa', Tt('y', T('gimnasio')) - c, ANA_PIE('es_ana_piensa'), zoom=1.3, cy=0.36),
    # «Dicen que la creatina sube la DHT, que es la hormona que hace que se caiga el pelo.»
    esc('br_movil', H('dicen'), zoom=1.6, cy=0.12, rotulos=[R(H('dht') - 0.06, 'DHT', RY, 'rojo', 170)]),
    esc('br_peine', Tt('que', T('dht')) - c, zoom=1.15, cy=0.4),
    # «En 2025 por fin lo comprobaron. A treinta y ocho chicos que entrenaban les dieron creatina o un placebo durante tres meses.»
    esc('br_estudio', H('en', 1) if False else Tt('en', T('pelo', 2)) - c, zoom=1.05, cy=0.5,
        rotulos=[R(H('2025'), '2025', 300, 'negro', 150, H('treinta')), R(H('treinta'), '38 CHICOS', 300, 'negro', 130, H('tres'))],
        cambios=[ch(H('dieron'), 'br_estudio_b')]),
    # (los rótulos de arriba se van en «tres»: el de 3 MESES va solo)
    # «Antes y después, un dermatólogo les fotografió la coronilla con una cámara de aumento.»
    esc('br_dermato', H('antes'), zoom=1.05, cy=0.45, cambios=[ch(H('fotografió'), 'br_dermato_b')]),
    # «La hormona no subió y el pelo seguía igual.»
    esc('br_igual', Tt('la', T('aumento')) - c, zoom=1.0, cy=0.5, rotulos=[R(H('subió'), 'DHT: IGUAL', 875, 'verde', 90),
                                                                           R(H('pelo', 3), 'PELO: IGUAL', 990, 'verde', 90)]),
    # «Se lo cuento todo. Me escucha. Asiente.»
    esc('es_hombro', Tt('se', T('igual')) - c, ana('es_hombro', 'es_hombro_b', capa='es_hombro'), zoom=1.05, cy=0.45,
        cambios=[ch(H('todo'), 'es_hombro_b')]),
    esc('es_escucha', H('escucha'), zoom=1.05, cy=0.42, cambios=[ch(H('asiente'), 'es_escucha_asiente')]),
    # «Y al final me dice: vale, pero mi cuñado dice que sí.»
    esc('es_pero', Tt('y', T('asiente')) - c, pac('es_pero', capa='es_pero_w'), zoom=1.05, cy=0.42),
    esc('br_cunado', H('cuñado'), zoom=1.05, cy=0.42),
    # «Y contra un cuñado no hay estudio que valga.»
    esc('es_ana_resignada', Tt('y', T('sí', 0) if False else T('cuñado')) - c, ANA_PIE('es_ana_resignada'), zoom=1.25, cy=0.38),
]
# 3 MESES encima del estudio, cuando se dice
P[[i for i, p in enumerate(P) if p['fondo'].endswith('br_estudio.jpg')][0]]['rotulos'].append(R(H('tres'), '3 MESES', 300, 'negro', 140))

GOLPES = [(H('entradas'), 1.5, 0.5, 0.33), (H('estás'), 1.4, 0.55, 0.3), (H('engordado'), 1.45, 0.5, 0.25),
          (H('gimnasio'), 1.45, 0.5, 0.33), (H('valga'), 1.4, 0.5, 0.35)]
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
EF += [[T('pelo') - 0.1, 'trombon', -18, 1.5], [T('mili') - 0.1, 'ding', -16], [T('comentario') - 0.2, 'notificacion', -14],
       [T('sangre') - 0.1, 'agua', -18, 1.5], [T('batería') - 0.1, 'magia', -16], [T('solo') - 0.1, 'sting', -16],
       [T('sube') - 0.05, 'ding', -14], [T('dentro') - 0.4, 'agua', -16, 1.5], [T('gimnasio') - 0.1, 'sting', -18],
       [T('fotografió') + 0.1, 'camara', -14], [T('igual') - 0.1, 'ding', -14], [T('valga') + 0.3, 'trombon', -16, 1.5]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/cr.json', 'audio': 'voz/cr.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2,
                          'colores': {'PACIENTE': [255, 226, 40]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for i, p in enumerate(P):
    fin_ = P[i + 1]['t0'] if i + 1 < len(P) else FIN
    print(round(p['t0'], 2), round(fin_ - p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'), 'GOLPE' if p.get('golpe') else '')
