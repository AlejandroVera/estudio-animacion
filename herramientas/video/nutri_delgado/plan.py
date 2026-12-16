"""Plan del vídeo vertical «Come mal» (Ana Cardo y el paciente delgado). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/de.json'))['palabras']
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
CON = ['es_consulta', 'es_consulta_pierna']
CONC = CON + ['es_consulta_c']
P = [
    # «Me viene un paciente a consulta.»
    esc('es_consulta', 0, ana(*CONC, capa='es_consulta'), zoom=1.05, cy=0.5, cambios=[ch(H('consulta'), 'es_consulta_c')]),
    # «Quiere subir de peso. Sesenta kilos.»
    esc('br_bascula', H('quiere'), zoom=1.05, cy=0.5, cambios=[ch(H('sesenta'), 'br_bascula_c')], rotulos=[R(H('sesenta'), '60 KG', 300, 'rojo', 190)]),
    # «Y me dice que no lo entiende, que él come muchísimo.»
    esc('es_hombro', H('y'), zoom=1.05, cy=0.45, cambios=[ch(H('entiende'), 'es_hombro_c'), ch(H('come'), 'es_hombro_b')]),
    # «Le pregunto qué es muchísimo.»
    esc('es_ana_ceja', H('le'), ANA_PIE('es_ana_ceja'), zoom=1.3, cy=0.36),
    # «El viernes, dos hamburguesas a medianoche.»
    esc('br_hamburguesas', H('el'), zoom=1.05, cy=0.5, alterna=alt(['br_hamburguesas', 'br_hamburguesas_b'], 0.4, desde=H('hamburguesas')),
        rotulos=[R(H('viernes'), 'ViERNES', 1720, 'negro', 140)]),
    # «El martes, una pizza familiar. Él solo. Con orgullo.»
    esc('br_pizza', F('el', T('medianoche')), zoom=1.05, cy=0.5, alterna=alt(['br_pizza_c', 'br_pizza'], 0.5, desde=H('pizza'), hasta=H('orgullo')), cambios=[ch(H('orgullo'), 'br_pizza_b')],
        rotulos=[R(H('martes'), 'MARTES', 300, 'negro', 140, F('él', T('familiar'))), R(F('él', T('familiar')), 'ÉL SOLO', 300, 'rojo', 140)]),
    # «Vale. ¿Y el resto de la semana?»
    esc('es_lado', H('vale'), ana('es_lado', 'es_lado_b'), zoom=1.05, cy=0.5, cambios=[ch(H('resto'), 'es_lado_b')]),
    # «Silencio.»
    esc('es_escucha_b', H('silencio'), zoom=1.0, cy=0.5),
    # «Así que le pido que lo apunte todo. Siete días.»
    esc('es_libreta', H('así'), ana('es_libreta', 'es_libreta_b'), zoom=1.05, cy=0.5, cambios=[ch(H('siete'), 'es_libreta_b')], rotulos=[R(H('siete'), '7 DÍAS', 1720, 'rojo', 150)]),
    # «Viernes, las hamburguesas.»
    esc('br_hamburguesas', H('viernes', 1), zoom=1.15, cy=0.42, alterna=alt(['br_hamburguesas', 'br_hamburguesas_b'], 0.35),
        rotulos=[R(H('viernes', 1), 'ViERNES', 1720, 'negro', 140)]),
    # «Sábado se levanta a las tres. Sin desayuno. Sin comida.»
    esc('br_cama', H('sábado'), zoom=1.05, cy=0.5, cambios=[ch(H('tres'), 'br_cama_b')],
        rotulos=[R(H('sábado'), 'SÁBADO 15:00', 300, 'negro', 120), R(H('sin'), 'SiN DESAYUNO', 1580, 'rojo', 110),
                 R(H('sin', 1), 'SiN COMiDA', 1730, 'rojo', 110)]),
    # «Domingo, medio sándwich.»
    esc('br_sandwich', H('domingo'), zoom=1.05, cy=0.5, cambios=[ch(H('sándwich') + 0.3, 'br_sandwich_b')], rotulos=[R(H('domingo'), 'DOMiNGO', 300, 'negro', 140), R(H('medio'), '½ SÁNDWiCH', 1720, 'rojo', 120)]),
    # «Lunes, unas patatas de bolsa porque no le dio tiempo.»
    esc('br_patatas', H('lunes'), zoom=1.05, cy=0.5, alterna=alt(['br_patatas', 'br_patatas_b'], 0.2),
        rotulos=[R(H('lunes'), 'LUNES', 300, 'negro', 140)]),
    # «Y no para quieto.»
    esc('es_consulta', F('y', T('tiempo')), ana(*CON, capa='es_consulta'), zoom=1.05, cy=0.5, alterna=alt(CON, 0.15)),
    # «Habla por teléfono dando vueltas al salón,»
    esc('br_telefono', H('habla'), zoom=1.05, cy=0.5, alterna=alt(['br_telefono', 'br_telefono_b'], 0.4)),
    # «mueve la pierna en la consulta, ahora mismo, mientras le explico.»
    esc('es_consulta', H('mueve'), ana(*CON, capa='es_consulta'), zoom=1.7, cx=0.27, cy=0.68, alterna=alt(CON, 0.15)),
    # «Va andando a todas partes. Cientos de calorías al día sin pisar un gimnasio.»
    esc('br_andando', H('va'), zoom=1.05, cy=0.5, alterna=alt(['br_andando', 'br_andando_b'], 0.3),
        rotulos=[R(H('cientos'), 'CiENTOS DE KCAL', 300, 'rojo', 110), R(H('sin', 2), 'SiN GiMNASiO', 1730, 'negro', 110)]),
    # «En nutrición eso tiene nombre, NEAT.»
    esc('es_ana_dedo', F('en', T('gimnasio')), ANA_PIE('es_ana_dedo'), zoom=1.3, cy=0.36,
        rotulos=[R(H('neat'), 'NEAT', 1700, 'rojo', 220)]),
    # «Él lo llama "tener buen metabolismo".»
    esc('es_escucha', F('él', T('neat')), {'PACIENTE': {'es_escucha': 'es_escucha_w', 'es_escucha_c': 'es_escucha_w'}}, zoom=1.0, cy=0.5, cambios=[ch(H('tener'), 'es_escucha_c')]),
    # «No es que coma mucho. Es que come mal.»
    esc('es_ana_frente', F('no', T('metabolismo')), ANA_PIE('es_ana_frente', 'es_ana_senala'), zoom=1.3, cy=0.36,
        cambios=[ch(F('es', T('mucho')), 'es_ana_senala')], rotulos=[R(H('mal'), 'COME MAL', 1700, 'rojo', 160)]),
    # «Así que le pongo un plan. Cinco comidas al día, todos los días.»
    esc('es_plan', F('así', T('mal')), ana('es_plan', 'es_plan_b'), zoom=1.05, cy=0.5, cambios=[ch(H('cinco'), 'es_plan_b')], rotulos=[R(H('cinco'), '5 COMiDAS AL DÍA', 1730, 'rojo', 110)]),
    # «Y pesas tres días a la semana.»
    esc('br_gimnasio', F('y', T('cinco')), zoom=1.05, cy=0.5, alterna=alt(['br_gimnasio', 'br_gimnasio_b'], 0.45),
        rotulos=[R(H('pesas'), 'PESAS 3 DÍAS', 300, 'negro', 130)]),
    # «Ni genética ni milagros. Constancia.»
    esc('es_ana_si', H('ni'), ANA_PIE('es_ana_si'), zoom=1.3, cy=0.36, rotulos=[R(H('constancia'), 'CONSTANCiA', 1700, 'verde', 150)]),
    # «Primer mes, la báscula se mueve por fin. Dos kilos.»
    esc('br_bascula', H('primer'), zoom=1.05, cy=0.5, cambios=[ch(H('dos', 1), 'br_bascula_b')],
        rotulos=[R(H('primer'), '1er MES', 300, 'negro', 140, H('dos', 1)), R(H('dos', 1), '+2 KG', 300, 'verde', 190)]),
    # «Me mandó una foto de la báscula.»
    esc('br_movil', H('mandó') - 0.1, ana('br_movil'), zoom=1.05, cy=0.5),
    # «Tercer mes, las camisetas le aprietan en los brazos.»
    esc('br_camiseta', H('tercer'), zoom=1.05, cy=0.5, cambios=[ch(H('brazos'), 'br_camiseta_b')],
        rotulos=[R(H('tercer'), '3er MES', 1660, 'negro', 140)]),
    # «Está subiendo de peso. De músculo, que es lo que realmente importa.»
    esc('es_final', H('está'), {'ANA': {'es_final': 'es_final', 'es_final_b': 'es_final'}}, zoom=1.05, cy=0.5,
        cambios=[ch(H('músculo'), 'es_final_b')], rotulos=[R(H('músculo'), 'DE MÚSCULO', 1720, 'verde', 140)]),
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
GOLPES = [(H('ahora'), 1.0, 0.5, 0.5), (H('orgullo') - 0.2, 1.4, 0.45, 0.33),
          (H('metabolismo'), 1.3, 0.45, 0.38), (H('constancia'), 1.45, 0.5, 0.35), (H('importa') + 0.5, 1.25, 0.5, 0.45)]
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
# v4 («los efectos de sonido me resultan repetitivos»): nada de golpe de aire en cada corte ni pop en cada rótulo.
# Aire solo en los golpes de zoom; pop solo en las tres cifras grandes; cada sonido, una vez y con lo que se ve.
vistos = set()
for i, p in enumerate(P):
    if p.get('golpe'):
        EF.append([p['t0'] - 0.08, 'whoosh' if i % 2 else 'whoosh2', -20])
    for r in p.get('rotulos', []):
        if not p.get('golpe') and r['texto'] in ('60 KG', 'NEAT', '+2 KG') and r['texto'] not in vistos:
            vistos.add(r['texto']); EF.append([r['t0'], 'pop', -15])
EF += [[T('kilos') - 0.05, 'pitido', -18], [T('hamburguesas') - 0.05, 'mordisco', -14], [T('pizza') + 0.4, 'mordisco', -17],
       [T('orgullo') - 0.05, 'ding', -16], [T('silencio') - 0.05, 'silbido', -20], [T('apunte') - 0.05, 'boli', -14],
       [T('tres') - 0.1, 'alarma', -20], [T('domingo') + 0.1, 'bostezo', -16], [T('patatas') - 0.05, 'patatas', -15],
       [T('teléfono') - 0.05, 'telefono', -20, 0.8], [T('pierna') - 0.05, 'muelle', -19], [T('andando') - 0.05, 'pasos', -19],
       [T('neat') - 0.05, 'magia', -16], [T('mal') - 0.05, 'trombon', -18, 1.2], [T('cinco') - 0.05, 'platos', -15],
       [T('pesas') - 0.05, 'pesas', -14], [T('dos', 1) - 0.05, 'pitido', -18], [T('foto') - 0.05, 'clic', -12],
       [T('brazos') - 0.05, 'rasgon', -11], [T('importa'), 'aplauso', -20]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/de.json', 'audio': 'voz/de.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2, 'colores': {'PACIENTE': [120, 200, 255]}, 'cambiar': {'net': 'NEAT'}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for i, p in enumerate(P):
    fin_ = P[i + 1]['t0'] if i + 1 < len(P) else FIN
    print(round(p['t0'], 2), round(fin_ - p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'), 'GOLPE' if p.get('golpe') else '')
