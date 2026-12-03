"""Plan del vídeo vertical «Speed dating» (Chico rosa). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/sd.json'))['palabras']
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


def yo(*dibs, capa=None):
    return {'ROSA': {x: capa or dibs[0] for x in dibs}}


def con(quien, capa_ella, *dibs):
    """plano de cita: habla el chico (su capa) y ella (la suya), en los mismos dibujos"""
    return {'ROSA': {x: dibs[0] for x in dibs}, quien: {x: capa_ella for x in dibs}}


H = lambda pal, n=0: T(pal, n) - c
RY = 1600
P = [
    # «El sábado me apunté a un speed dating.»
    esc('es_movil', 0, yo('es_movil', 'es_movil_b'), zoom=1.1, cy=0.5, alterna=alt(['es_movil', 'es_movil_b'], 0.55),
        rotulos=[R(H('speed'), 'SPEED DATING', RY, 'rojo', 110)]),
    # «La mayoría de mis amigos ya no salen»
    esc('br_padres', H('la'), alterna=alt(['br_padres', 'br_padres_b'], 0.5), zoom=1.08, cy=0.5),
    # «y yo quiero conocer gente nueva.»
    esc('es_movil_b', H('y'), yo('es_movil_b', 'es_movil', capa='es_movil'), zoom=1.45, cx=0.55, cy=0.42,
        alterna=alt(['es_movil_b', 'es_movil'], 0.6)),
    # «Les pregunté si se venían y me contestaron con fotos de sus hijos.»
    esc('br_chat', H('les'), zoom=1.05, cy=0.5),
    # «Así que voy solo.»
    esc('es_calle', H('así'), yo('es_calle'), zoom=1.2, cy=0.52),
    # «Veinticinco euros, consumición incluida. La consumición es una caña o un café. Pido café, para estar despierto en el amor.»
    esc('es_barra', H('veinticinco'), yo('es_barra'), zoom=1.12, cy=0.5,
        cambios=[ch(T('café', 1) + 0.1, 'es_barra_b'), ch(H('para'), 'es_barra')],
        rotulos=[R(H('veinticinco'), '25 €', 1680, 'negro', 150, H('la', 1) if False else Tt('la', T('incluida')) - c), R(H('caña'), '¿CAÑA O CAFÉ?', 1680, 'negro', 100, H('pido'))]),
    # «Me ponen una pegatina en el pecho con mi número, el nueve, y una tarjetita con casillas para marcar sí o no.»
    esc('es_pegatina', H('me', 1) if False else Tt('me', T('amor')) - c, yo('es_pegatina', 'es_pegatina_b', capa='es_pegatina'), zoom=1.15, cy=0.45,
        cambios=[ch(H('tarjetita'), 'es_pegatina_b')], rotulos=[R(H('sí'), 'SÍ / NO', 1680, 'rojo', 130)]),
    # «Cinco minutos por cita y una campanita. Ellas se quedan sentadas y nosotros rotamos, como las ruedas de un coche.»
    esc('br_sala', H('cinco'), zoom=1.05, cy=0.5, alterna=alt(['br_sala', 'br_sala_b'], 0.5, desde=H('rotamos')),
        rotulos=[R(H('cinco'), '5 MIN', 300, 'negro', 140)]),
    # «Primera cita. ¿A qué te dedicas? Se lo cuento. Campanita.»
    esc('es_cita1', H('primera'), con('CITA1', 'es_cita1_w', 'es_cita1', 'es_cita1_b'), zoom=1.12, cy=0.45,
        alterna=alt(['es_cita1_b', 'es_cita1'], 0.45, desde=H('se'), hasta=H('campanita', 1)),
        rotulos=[R(H('primera'), '1ª CITA', 300, 'negro', 120)]),
    # «Segunda. ¿A qué te dedicas? Se lo cuento otra vez, pero más corto.»
    esc('es_cita2', H('segunda'), con('CITA2', 'es_cita2_w', 'es_cita2'), zoom=1.12, cy=0.45,
        rotulos=[R(H('segunda'), '2ª CITA', 300, 'negro', 120)]),
    # «A la sexta ya lo tenía en treinta segundos y me sobraban cuatro minutos y medio de mirarnos.»
    esc('es_mirar', Tt('a', T('corto')) - c, yo('es_mirar'), zoom=1.12, cy=0.45, cambios=[ch(H('mirarnos'), 'es_mirar_b')],
        rotulos=[R(H('sexta'), '6ª CITA', 300, 'negro', 120, H('cuatro')), R(H('cuatro'), '4:30', 300, 'rojo', 140)]),
    # «Una me pregunta mi signo. Le digo que no lo sé. Me marca que no, delante de mí.»
    esc('es_signo', Tt('una', T('mirarnos')) - c, yo('es_signo'), zoom=1.12, cy=0.45, cambios=[ch(H('marca'), 'es_signo_b')]),
    # «Otra me hace una entrevista de trabajo. ¿Dónde te ves dentro de cinco años? En el sofá, le digo. Y apunta algo...»
    esc('es_entrevista', Tt('otra', T('signo')) - c, con('ENTREV', 'es_entrevista_w', 'es_entrevista'), zoom=1.12, cy=0.45,
        cambios=[ch(H('apunta'), 'es_entrevista_b')]),
    # «Otra se pasa los cinco minutos hablando de su ex, que por lo visto también estaba allí. Dos mesas más allá.»
    esc('es_ex', Tt('otra', T('informe')) - c, yo('es_ex'), zoom=1.1, cy=0.45, cambios=[ch(H('dos'), 'es_ex_b')]),
    # «Y la última me pregunta: ¿Y tú por qué has venido? Le digo la verdad... Y ella: ¡Anda, los míos tampoco! Por fin algo en común. Campanita.»
    esc('es_ultima', Tt('y', T('allá')) - c, con('ULTIMA', 'es_ultima_w', 'es_ultima'), zoom=1.1, cy=0.42,
        cambios=[ch(H('anda'), 'es_ultima_b')]),
    # «El lunes me llega el correo con los resultados. Una coincidencia.»
    esc('es_correo', H('lunes') - 0.12, yo('es_correo'), zoom=1.1, cy=0.45, cambios=[ch(H('coincidencia'), 'es_correo_b')],
        rotulos=[R(H('coincidencia'), '1 COINCIDENCIA', 300, 'rojo', 100)]),
    # «El diez. El chaval que rotaba detrás de mí, que había marcado la casilla de amistad.»
    esc('br_diez', Tt('el', T('coincidencia')) - c, zoom=1.05, cy=0.5),
    # «Yo ni sabía que existía esa casilla.»
    esc('es_tarjeta', Tt('yo', T('amistad')) - c, yo('es_tarjeta'), zoom=1.0),
    # «Me escribe: Oye, que mis amigos tampoco salen, ¿quedamos el sábado?»
    esc('br_diez_c', Tt('me', T('casilla', 1)) - c, {'DIEZ': {'br_diez_c': 'br_diez_c_w', 'br_diez_d': 'br_diez_c_w'}},
        zoom=1.35, cx=0.62, cy=0.42, alterna=alt(['br_diez_c', 'br_diez_d'], 0.6, desde=H('oye'))),   # habla el 10: boca con su voz
    # «Venga. Por algo se empieza.»
    esc('es_final', H('venga'), yo('es_final'), zoom=1.08, cy=0.45, cambios=[ch(H('empieza') + 0.3, 'es_final_b')]),
]

GOLPES = [(H('fotos'), 1.5, 0.55, 0.72), (H('despierto'), 1.6, 0.3, 0.48), (H('nueve'), 1.55, 0.33, 0.55), (H('tarjetita'), 1.15, 0.5, 0.45),
          (H('sofá'), 1.6, 0.3, 0.5), (H('apunta'), 1.12, 0.5, 0.45),
          (H('verdad'), 1.45, 0.32, 0.42), (H('ella'), 1.1, 0.5, 0.42), (H('común'), 1.4, 0.5, 0.45)]   # los de zoom ~1,1 devuelven el plano
# (sin golpes de menos de 0,8 s antes de un corte: amor, coche, allá, amistad)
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
EF += [[T('hijos') - 0.6, 'bebe', -20, 2.0], [T('solo'), 'calle', -22, 2.5], [T('veinticinco') - 0.3, 'bar', -24, 3.0],
       [T('café', 1) + 0.2, 'sorbo', -14], [T('campanita') - 0.05, 'campanita', -12], [T('campanita', 1) - 0.05, 'campanita', -12],
       [T('campanita', 2) - 0.05, 'campanita', -12], [T('mirarnos') - 0.3, 'grillo', -16, 2.5], [T('marca') + 0.1, 'lapiz', -12],
       [T('apunta') + 0.1, 'lapiz', -12], [T('correo') - 0.1, 'notificacion', -14], [T('escribe') - 0.1, 'notificacion', -14],
       [T('empieza') - 0.4, 'brindis', -14]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/sd.json', 'audio': 'voz/sd.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2,
                          'colores': {'CITA1': [255, 226, 40], 'CITA2': [255, 226, 40], 'ENTREV': [255, 226, 40], 'ULTIMA': [255, 226, 40], 'DIEZ': [120, 230, 120]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for p in P:
    print(round(p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'))
