"""Plan del vídeo vertical «Tránsito» (Ana Cardo, la paciente y la anatomía). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/tr.json'))['palabras']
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
    d = {'t0': t0 - 0.1, 'vel': 0.007, 'texto': txt, 'x': x, 'y': y, 'color': col, 'tam': tam, 'centro': True, 'fijo': True, 'caja': True}
    if t1:
        d['t1'] = t1 - 0.1
    return d


def pac(*dibs, capa=None):
    return {'PACIENTE': {x: capa or dibs[0] for x in dibs}}


H = lambda pal, n=0: T(pal, n) - c
Hd = lambda pal, desde: Tt(pal, T(desde)) - c
A = lambda *d, capa=None: ana(*d, capa=capa or d[0])
P = [
    # «El otro día una paciente me contó en consulta que llevaba tres días sin ir al baño.»
    esc('es_susurro', 0, ana('es_susurro', 'es_susurro_b', capa='es_susurro'), zoom=1.1, cy=0.55, cambios=[ch(H('tres'), 'es_susurro_b')],
        rotulos=[R(H('tres'), '3 DÍAS', 300, 'rojo', 160)]),
    # «Me lo dijo en bajito, como si fuera un delito.»
    esc('br_delito', H('me', 1), zoom=1.08, cambios=[ch(H('delito'), 'br_delito_b')]),
    # «Así que te cuento lo que está pasando ahí dentro.»
    esc('es_tripa', H('así'), A('es_tripa', 'es_tripa_b'), zoom=1.05, cambios=[ch(H('ahí'), 'es_tripa_b')]),
    # «Cuanto más tiempo pasa la caca en el intestino, más agua le quita.»
    esc('anat_agua', H('cuanto'), zoom=1.15, cy=0.45, cambios=[ch(H('agua'), 'anat_agua_b')],
        rotulos=[R(H('agua'), 'LE QUiTA AGUA', 1720, 'azul', 110)]),
    # «Y cuanto más seca, más cuesta que salga.»
    esc('anat_seca', H('y'), zoom=1.15, cy=0.62, alterna=alt(['anat_seca', 'anat_seca_b'], 0.3, desde=H('cuesta')),
        rotulos=[R(H('seca'), 'SECA', 300, 'rojo', 170)]),
    # «Entra plastilina y acaba saliendo gravilla.»
    esc('br_plastilina', H('entra'), zoom=1.05, alterna=alt(['br_plastilina', 'br_plastilina_c'], 0.35, hasta=H('gravilla')),
        cambios=[ch(H('gravilla'), 'br_plastilina_b')],
        rotulos=[R(H('plastilina'), 'PLASTiLiNA', 300, 'negro', 120, t1=H('gravilla') - 0.02), R(H('gravilla'), 'GRAViLLA', 300, 'rojo', 130)]),
    # «Esto es lo que puedes comer para facilitar el tránsito:»
    esc('es_frutas', H('puedes'), A('es_frutas', 'es_frutas_b'), zoom=1.05),
    # «Guayaba. Con tres tienes casi un tercio de la fibra del día.»
    esc('es_guayaba', H('guayaba'), A('es_guayaba', 'es_guayaba_b'), zoom=1.05, cambios=[ch(H('tres', 1), 'es_guayaba_b')],
        rotulos=[R(H('guayaba'), 'GUAYABA', 1720, 'verde', 140, t1=H('tercio') - 0.02), R(H('tercio'), '1/3 DE FiBRA', 1720, 'negro', 120)]),
    # «La fibra da volumen, y el volumen empuja.»
    esc('anat_empuja', H('la', 2), zoom=1.15, cy=0.6, alterna=alt(['anat_empuja', 'anat_empuja_b'], 0.4, desde=H('empuja')),
        rotulos=[R(H('empuja'), 'EMPUJA', 300, 'verde', 160)]),
    # «Papaya. Fibra y agua en la misma fruta. Dos por uno, y este es de verdad.»
    esc('es_papaya', H('papaya') + 0.38, A('es_papaya', 'es_papaya_b'), zoom=1.05, cambios=[ch(H('dos'), 'es_papaya_b')],
        rotulos=[R(H('papaya'), 'PAPAYA', 1720, 'verde', 140, t1=H('dos') - 0.02), R(H('dos'), '2x1', 1720, 'rojo', 170)]),
    # «Higos. Más fibra y un efecto laxante suave. Suave si te comes tres.»
    esc('es_higos', H('higos'), A('es_higos', 'es_higos_b'), zoom=1.05, cambios=[ch((Tt('suave', T('suave') + 0.1) - c), 'es_higos_b')],
        rotulos=[R(H('higos'), 'HiGOS', 1720, 'verde', 140, t1=(Tt('suave', T('suave') + 0.1) - c) - 0.02), R((Tt('suave', T('suave') + 0.1) - c), 'SOLO 3', 1720, 'negro', 140)]),
    # «Si te comes la bolsa, cancela planes.»
    esc('br_higos', (Tt('si', T('comes') + 0.1) - c), zoom=1.1, cy=0.55, alterna=alt(['br_higos', 'br_higos_b'], 0.35)),
    esc('br_higos_v', H('cancela'), zoom=1.08, rotulos=[R(H('cancela'), 'CANCELA PLANES', 300, 'rojo', 110)]),
    # «Chía. En remojo suelta un gel que ablanda las heces.»
    esc('br_chia', H('chía') + 0.15, zoom=1.05, cambios=[ch(H('gel'), 'br_chia_b')],
        rotulos=[R(H('chía'), 'CHÍA', 1720, 'verde', 150, t1=H('remojo') - 0.02), R(H('remojo'), 'EN REMOJO', 1720, 'azul', 130)]),
    # «En remojo, repito, que un paciente se la tomó a cucharadas y vino a pedirme explicaciones.»
    esc('es_higos_b', Hd('en', 'heces'), A('es_higos_b', capa='es_higos'), zoom=1.05,
        rotulos=[R(Hd('remojo', 'heces'), 'EN REMOJO', 1720, 'azul', 130)]),
    esc('es_chia', Hd('que', 'repito'), ana('es_chia', 'es_chia_b', capa='es_chia'), zoom=1.1, cy=0.55, cambios=[ch(H('explicaciones'), 'es_chia_b')]),
    # «Kéfir. Lleva bacterias buenas que a algunas personas les ayudan a ir mejor.»
    esc('es_kefir', H('kéfir'), A('es_kefir', 'es_kefir_b'), zoom=1.05, rotulos=[R(H('kéfir'), 'KÉFiR', 1720, 'verde', 150, t1=H('lleva') + 0.09)]),
    esc('anat_kefir', H('lleva'), zoom=1.15, cy=0.5, alterna=alt(['anat_kefir', 'anat_kefir_b'], 0.45),
        rotulos=[R(H('bacterias'), 'BACTERiAS BUENAS', 1720, 'verde', 100)]),
    # «No hace milagros.»
    esc('es_kefir_b', H('mejor') + 0.3, A('es_kefir_b', capa='es_kefir'), zoom=1.05, rotulos=[R(H('no'), 'NO HACE MiLAGROS', 1720, 'negro', 95)]),
    # «Y agua. Lo más importante y lo que nadie hace.»
    esc('es_agua', Hd('agua', 'milagros'), A('es_agua', 'es_agua_b'), zoom=1.05, cambios=[ch(H('importante'), 'es_agua_b')],
        rotulos=[R(Hd('agua', 'milagros'), 'AGUA', 1720, 'azul', 170)]),
    # «Porque la fibra sin agua no empuja, atasca.»
    esc('anat_atasco', H('porque'), zoom=1.12, cy=0.5, alterna=alt(['anat_atasco', 'anat_atasco_b'], 0.3, desde=H('atasca')),
        rotulos=[R(H('sin'), 'SiN AGUA', 300, 'negro', 130, t1=H('atasca') - 0.02), R(H('atasca'), 'ATASCA', 300, 'rojo', 170)]),
    # «Es meter más coches en la eme treinta y esperar que así se arregle.»
    esc('br_m30', H('meter') + 0.1, zoom=1.05, cambios=[ch(Hd('más', 'meter'), 'br_m30_b')], rotulos=[R(H('eme'), 'M-30', 1720, 'rojo', 170)]),
    # «O sea: fibra poco a poco, agua todo el día»
    esc('es_frutas', H('o'), A('es_frutas', 'es_frutas_b'), zoom=1.05, cambios=[ch(Hd('agua', 'sea'), 'es_frutas_b')],
        rotulos=[R(Hd('fibra', 'sea'), 'FiBRA POCO A POCO', 300, 'verde', 95), R(Hd('agua', 'sea'), 'AGUA TODO EL DÍA', 410, 'azul', 95)]),
    # «y, cuando tengas ganas, vas.»
    esc('br_ganas', Hd('y', 'todo'), zoom=1.05, cambios=[ch(H('vas'), 'br_ganas_b')]),
    # «Mándaselo a quien lleva días sin ir.»
    esc('es_movil', H('mándaselo'), A('es_movil', 'es_movil_b'), zoom=1.05, cambios=[ch(Hd('días', 'mándaselo'), 'es_movil_b')]),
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
GOLPES = [(H('delito'), 1.45, 0.22, 0.45), (H('explicaciones') + 0.2, 1.4, 0.3, 0.42), (H('arregle'), 1.3, 0.5, 0.75)]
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
EF += [[H('baño'), 'cisterna', -20], [H('delito'), 'sello', -14], [H('ahí'), 'tripas', -18], [H('agua'), 'agua', -20],
       [H('cuesta'), 'tripas', -16], [H('plastilina'), 'plof', -16], [H('gravilla'), 'golpe', -16], [H('tránsito'), 'magia', -18],
       [H('guayaba'), 'pop', -16], [H('tres', 1), 'ding', -18], [H('empuja'), 'muelle', -18], [H('papaya'), 'cuchara', -18],
       [H('dos'), 'ding', -16], [H('higos'), 'pop', -16], [H('bolsa'), 'bolsa_papel', -16], [H('cancela'), 'trombon', -18, 1.2],
       [H('chía'), 'cuchara', -18], [H('gel'), 'plof', -16], [H('explicaciones'), 'golpe', -14], [H('kéfir'), 'pop', -16],
       [H('bacterias'), 'magia', -18], [Hd('agua', 'milagros'), 'sorbo', -16], [H('atasca'), 'error', -16], [H('coches'), 'bocina', -16],
       [H('vas'), 'puerta', -18], [H('mándaselo'), 'swipe', -18], [Hd('días', 'mándaselo'), 'notificacion', -16]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/tr.json', 'audio': 'voz/tr.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2, 'cambiar': {'EME TREiNTA': 'M-30', 'eme treinta': 'M-30'}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for i, p in enumerate(P):
    fin_ = P[i + 1]['t0'] if i + 1 < len(P) else FIN
    print(round(p['t0'], 2), round(fin_ - p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'), 'GOLPE' if p.get('golpe') else '')
