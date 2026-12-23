"""Plan del vídeo vertical «La regla y el baño» (Ana Cardo, la paciente de la libreta y la anatomía). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/re.json'))['palabras']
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
D = T('esta') - 4.89   # los «desde» se escribieron con la voz antes de rehacer el gancho
F = lambda pal, desde: Tt(pal, desde + D) - c
P = [
    # «Si con la regla vas mucho más al baño,»
    esc('br_ida3', 0, zoom=1.05, cambios=[ch(H('regla'), 'br_ida3_c'), ch(H('mucho'), 'br_ida3'), ch(H('baño'), 'br_ida3_b')]),
    # «no es por lo que has comido.»
    esc('br_plato', H('no'), zoom=1.05, alterna=alt(['br_plato', 'br_plato_b'], 0.35)),
    # «Es tu útero.»
    esc('anat_base', H('es', 1), zoom=1.05, alterna=alt(['anat_base', 'anat_aprieta'], 0.3, desde=H('útero')),
        rotulos=[R(H('útero'), 'ÚTERO', 1700, 'rojo', 170, t1=H('mañana') - 0.02)]),
    # «Esta mañana me viene una paciente con una libreta.»
    esc('es_libreta', H('mañana'), ana('es_libreta'), zoom=1.05, cambios=[ch(H('libreta'), 'es_libreta_b')]),
    # «Tres meses apuntando sospechosos.»
    esc('br_rueda', H('tres'), zoom=1.05, rotulos=[R(H('sospechosos'), 'SOSPECHOSOS', 1700, 'negro', 120)]),
    # «En octubre quitó la leche. En noviembre, el pan. En diciembre, las lentejas.»
    esc('br_rueda', H('en'), zoom=1.05, seguido=True,
        cambios=[ch(H('leche'), 'br_rueda_1'), ch(H('pan'), 'br_rueda_2'), ch(H('lentejas'), 'br_rueda_3')],
        rotulos=[R(H('octubre'), 'OCTUBRE', 1700, 'rojo', 130, t1=H('noviembre')), R(H('noviembre'), 'NOViEMBRE', 1700, 'rojo', 130, t1=H('diciembre')),
                 R(H('diciembre'), 'DiCiEMBRE', 1700, 'rojo', 130)]),
    # «Y cada mes, dos días sin salir del baño.»
    esc('br_banio', H('y'), zoom=1.05, cambios=[ch(H('salir'), 'br_banio_b')], rotulos=[R(H('dos'), '2 DÍAS AL MES', 300, 'negro', 110)]),
    # «Me dice: Ana, ya solo me queda el arroz.»
    esc('es_pp', H('me', 1), pac('es_pp'), zoom=1.05, cambios=[ch(H('arroz') + 0.45, 'es_pp_b')]),
    # «Le pido las fechas. Cada veintiocho días.»
    esc('br_calendario', H('le'), zoom=1.05, cambios=[ch(H('veintiocho'), 'br_calendario_b')],
        rotulos=[R(H('veintiocho'), 'CADA 28 DÍAS', 1700, 'rojo', 130)]),
    # «Le digo que las lentejas no tienen calendario.»
    esc('es_lentejas', F('le', 22.5), ana('es_lentejas', 'es_lentejas_b', capa='es_lentejas'), zoom=1.05, cambios=[ch(H('calendario'), 'es_lentejas_b')]),
    # «Y le explico.»
    esc('es_ninguna_b', F('y', 25.0), ana('es_ninguna_b', capa='es_ninguna'), zoom=1.05),
    # «Para echar la regla, el útero tiene que apretar.»
    esc('anat_base', H('para'), zoom=1.05, alterna=alt(['anat_base', 'anat_aprieta'], 0.3, desde=H('apretar')),
        rotulos=[R(H('apretar'), 'APRiETA', 1700, 'rojo', 150)]),
    # «Y para apretar fabrica unas cosas que se llaman prostaglandinas.»
    esc('anat_aprieta', F('y', 28.4), zoom=1.05, cambios=[ch(H('fabrica'), 'anat_prosta')],
        rotulos=[R(H('prostaglandinas'), 'PROSTAGLANDiNAS', 1700, 'negro', 82)]),
    # «Que me costó una carrera aprender a decirlo.»
    esc('es_carrera', F('que', 31.9), ana('es_carrera'), zoom=1.05, cambios=[ch(H('decirlo') + 0.25, 'es_carrera_b')]),
    # «El problema es que fabrica de más y salpica.»
    esc('anat_prosta', F('el', 34.1), zoom=1.05, cambios=[ch(H('salpica'), 'anat_salpica')], rotulos=[R(H('más', 1), 'DE MÁS', 300, 'rojo', 150)]),
    # «Y justo detrás está el intestino, que no ha pedido nada.»
    esc('anat_salpica', F('y', 36.4), zoom=1.35, cx=0.68, cy=0.5, rotulos=[R(H('intestino'), 'iNTESTiNO', 1700, 'negro', 120)]),
    # «Le cae encima y también aprieta.»
    esc('anat_cae', F('le', 39.4), zoom=1.05, alterna=alt(['anat_cae', 'anat_intaprieta'], 0.28, desde=H('aprieta'))),
    # «Y el intestino, con prisa, trabaja como todos. Mal.»: el contenido baja a toda prisa (dos dibujos alternando)
    esc('anat_prisa', F('y', 41.4), zoom=1.05, alterna=alt(['anat_prisa', 'anat_prisa2'], 0.2), rotulos=[R(H('prisa'), 'CON PRiSA', 300, 'negro', 120, t1=H('trabaja') - 0.02)]),
    # «trabaja como todos. Mal.»: el intestino, agobiado y sudando
    esc('anat_mal', H('trabaja'), zoom=1.6, cx=0.52, cy=0.24, seguido=True,
        rotulos=[R(H('mal'), 'MAL', 1700, 'rojo', 200)]),
    # «Lo suyo es ir sacando el agua poco a poco.»: las gotitas salen por la pared (dos dibujos alternando despacio)
    esc('anat_colon', H('lo', 1), zoom=1.05, alterna=alt(['anat_colon', 'anat_colon2'], 0.45), rotulos=[R(H('poco'), 'POCO A POCO', 1700, 'verde', 120)]),
    # «Pero no le da tiempo.»: suena el despertador, el agua se queda dentro
    esc('anat_tiempo', H('pero'), zoom=1.05,
        rotulos=[R(H('tiempo'), 'NO LE DA TiEMPO', 300, 'rojo', 100)]),
    # «Así que sale antes y sale blando.»
    esc('br_ida3', H('así'), zoom=1.05, cambios=[ch(H('antes'), 'br_ida3_c'), ch(H('blando'), 'br_ida3_b')]),
    # «Se queda callada.»
    # «Me dice: ¿Entonces la leche?»
    esc('es_pp', F('se', 50.5), pac('es_pp'), zoom=1.12),
    # «Inocente. ¿Y el pan? Inocente. ¿Y las lentejas?»
    esc('es_juez', H('inocente'), ana('es_juez', 'es_juez_pan', 'es_juez_len', 'es_juez_golpe', 'es_juez_pan_golpe', 'es_juez_len_golpe', capa='es_juez'), zoom=1.05,
        cambios=[ch(H('inocente') + 0.12, 'es_juez_golpe'), ch(F('y', 54.4), 'es_juez_pan'), ch(H('inocente', 1) + 0.12, 'es_juez_pan_golpe'),
                 ch(F('y', 56.4), 'es_juez_len'), ch(H('lentejas', 2) + 0.45, 'es_juez_len_golpe')],
        rotulos=[R(H('inocente'), 'iNOCENTE', 1560, 'verde', 120, t1=F('y', 54.4), x=330), R(H('inocente', 1), 'iNOCENTE', 1560, 'verde', 120, t1=F('y', 56.4), x=330)]),
    # «Tres meses de condena, las pobres.»
    esc('br_carcel', H('tres', 1), zoom=1.05, cambios=[ch(H('pobres'), 'br_carcel_b')], rotulos=[R(H('condena'), '3 MESES', 1700, 'rojo', 140)]),
    # «Me pregunta qué dieta le mando.»
    esc('es_dieta', F('me', 60.0), ana('es_dieta'), zoom=1.05, cambios=[ch(H('mando') + 0.15, 'es_dieta_b')]),
    # «Ninguna.»
    esc('es_ninguna', H('ninguna'), ana('es_ninguna'), zoom=1.05),
    # «Que vuelva a comer de todo.»
    esc('br_plato_b', F('que', 62.3), zoom=1.05, alterna=alt(['br_plato_b', 'br_plato'], 0.35), rotulos=[R(H('todo'), 'DE TODO', 1700, 'verde', 150)]),
    # «Me mira como si le hubiera cobrado por nada.»
    esc('es_final', F('me', 63.7), ana('es_final'), zoom=1.05, cambios=[ch(H('nada', 1) + 0.3, 'es_final_b')]),
]

# rótulos que no llegan a leerse 0,9 s enteros: siguen en el plano siguiente
for i, q in enumerate(P[:-1]):
    sig = P[i + 1]
    for r in q.get('rotulos', []):
        if r.get('t1', 1e9) < sig['t0'] or r.get('sigue'):
            continue
        falta = 0.9 - (sig['t0'] - (r['t0'] + len(r['texto']) * r['vel'] + 0.25))
        if falta > 0:
            n = dict(r, t0=sig['t0'], t1=sig['t0'] + falta + 0.25, vel=0.0005, sigue=True)
            sig.setdefault('rotulos', []).append(n)
GOLPES = [(H('calendario'), 1.35, 0.62, 0.36), (H('cobrado'), 1.22, 0.42, 0.46)]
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
vistos = set()
for i, p in enumerate(P):
    if p.get('golpe'):
        EF.append([p['t0'] - 0.08, 'whoosh' if i % 2 else 'whoosh2', -20])
EF += [[0.05, 'pasos', -18], [H('baño'), 'portazo', -18], [H('útero'), 'tripas', -16], [H('libreta'), 'papel', -18],
       [H('tres'), 'flash', -16], [H('leche'), 'pop', -16], [H('pan'), 'whoosh2', -18], [H('lentejas'), 'tarro', -16],
       [H('baño', 1) - 0.1, 'cisterna', -18], [H('veintiocho'), 'lapiz', -16],
       [H('apretar'), 'muelle', -18], [H('prostaglandinas'), 'magia', -18],
       [H('salpica'), 'plof', -14], [H('aprieta'), 'tripas', -18], [H('prisa'), 'zoom', -18], [H('mal'), 'error', -16],
       [H('agua'), 'agua', -20], [H('blando'), 'portazo', -16], [H('callada'), 'grillos', -20], [H('inocente') + 0.12, 'mazo', -12], [H('inocente', 1) + 0.12, 'mazo', -12], [H('lentejas', 2) + 0.45, 'mazo', -12], [H('tiempo'), 'alarma', -20],
       [H('condena'), 'cadenas', -16], [H('mando') + 0.15, 'boli', -16], [H('nada', 1) + 0.3, 'trombon', -18, 1.2]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/re.json', 'audio': 'voz/re.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2, 'colores': {'PACIENTE': [200, 160, 255]}, 'cambiar': {}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for i, p in enumerate(P):
    fin_ = P[i + 1]['t0'] if i + 1 < len(P) else FIN
    print(round(p['t0'], 2), round(fin_ - p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'), 'GOLPE' if p.get('golpe') else '')
