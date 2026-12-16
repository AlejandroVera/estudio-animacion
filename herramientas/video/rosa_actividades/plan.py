"""Plan del vídeo vertical «Actividades» (Chico rosa). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/ac.json'))['palabras']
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


I_ = ''


def con(quien, capa_ella, *dibs):
    """plano de cita: habla el chico (su capa) y ella (la suya), en los mismos dibujos"""
    return {'ROSA': {x: dibs[0] for x in dibs}, quien: {x: capa_ella for x in dibs}}


H = lambda pal, n=0: T(pal, n) - c
Hd = lambda pal, desde: Tt(pal, desde) - c
PSI = ['es_psico', 'es_psico_b', 'es_psico_c', 'es_psico_d', 'es_psico_e', 'es_psico_f']
BAC = ['es_bachata', 'es_bachata_b', 'es_bachata_c', 'es_bachata_d']
CER = ['es_ceramica', 'es_ceramica_b', 'es_ceramica_c', 'es_ceramica_d', 'es_ceramica_e']
P = [
    # «Mi psicólogo me ha dicho que si quiero conocer gente nueva, tengo que apuntarme a actividades. Que la gente se conoce haciendo cosas.»
    esc('es_psico', 0, yo(*PSI, capa='es_psico'), zoom=1.05, cy=0.45, alterna=alt(['es_psico', 'es_psico_e'], 0.55, hasta=Hd('que', T('actividades'))),
        cambios=[ch(Hd('que', T('actividades')), 'es_psico_d'), ch(H('yo'), 'es_psico_c')],
        rotulos=[R(H('actividades'), 'ACTiViDADES', 1720, 'rojo', 120, H('yo'))]),
    # «Trabajo, ceno y me acuesto.»
    esc('br_trabajo', H('trabajo'), zoom=1.05, cy=0.45),
    esc('br_ceno', H('ceno'), zoom=1.05, cy=0.45),
    esc('br_cama', Hd('me', T('ceno')), zoom=1.0, cy=0.45),
    # «Pero dice que eso no cuenta.»
    esc('es_psico_f', H('pero'), yo(*PSI, capa='es_psico'), zoom=1.05, cy=0.45, cambios=[ch(H('no'), 'es_psico_b')], rotulos=[R(H('cuenta'), 'NO CUENTA', 1720, 'rojo', 120, H('así') + 0.9)]),
    # bachata
    esc('es_bachata', H('así'), {'ROSA': {x: 'es_bachata' for x in BAC}, 'PROFESOR': {'es_bachata': 'es_bachata_w', 'es_bachata_d': 'es_bachata_w'}}, zoom=1.03, cy=0.45,
        alterna=alt(['es_bachata', 'es_bachata_d'], 0.45, hasta=Hd('no', T('cadera'))),
        cambios=[ch(Hd('no', T('cadera')), 'es_bachata_b'), ch(H('nunca'), 'es_bachata_c')],
        rotulos=[R(H('impares'), 'iMPARES', 1720, 'rojo', 130, Hd('me', T('impares')))]),
    # «Al terminar, todo el mundo se va de cañas.»
    esc('br_canas', H('al'), zoom=1.03, cy=0.45, cambios=[ch(H('todo'), 'br_canas_c')]),
    esc('br_canas_b', Hd('se', T('mundo')), zoom=1.03, cy=0.45),
    # «Me entero por las historias de Instagram.»
    esc('br_insta', Hd('me', T('cañas')), yo('br_insta', 'br_insta_c', capa='br_insta'), alterna=alt(['br_insta', 'br_insta_c'], 0.5, hasta=H('instagram')), zoom=1.05, cy=0.45, cambios=[ch(H('instagram'), 'br_insta_b')]),
    # pádel
    esc('es_padel', H('así', 1), yo('es_padel', 'es_padel_c', capa='es_padel'), alterna=alt(['es_padel', 'es_padel_c'], 0.5, hasta=Hd('que', T('derecha'))), zoom=1.0, cy=0.5, cambios=[ch(Hd('que', T('derecha')), 'es_padel_b')],
        rotulos=[R(H('cuatro'), '4 EN UNA PiSTA', 1740, 'negro', 100, Hd('y', T('fuera'))), R(H('natural'), 'SU LADO NATURAL', 1740, 'rojo', 100, H('decido') + 0.9)]),
    # cerámica
    esc('es_ceramica', H('decido'), {'ROSA': {x: 'es_ceramica' for x in CER}, 'VECINA': {'es_ceramica_c': 'es_ceramica_w'}}, zoom=1.0, cy=0.5,
        cambios=[ch(H('semanas'), 'es_ceramica_e'), ch(H('cenicero'), 'es_ceramica_b'), ch(Hd('la', T('fumo')), 'es_ceramica_c'), ch(H('primera', 1), 'es_ceramica_d')],
        rotulos=[R(H('ocho'), '8 SEMANAS', 1740, 'negro', 110, H('sale')), R(H('fumo'), 'NO FUMO', 1740, 'rojo', 120, Hd('la', T('fumo')))]),
    # «Club de lectura de un libro de 800 páginas que no he leído.»
    esc('br_club', H('club'), yo('br_club', 'br_club_b', 'br_club_c', capa='br_club'), zoom=1.0, cy=0.5, alterna=alt(['br_club', 'br_club_c'], 0.6, hasta=H('leído')), cambios=[ch(H('leído'), 'br_club_b')],
        rotulos=[R(H('800'), '800 PÁGiNAS', 300, 'rojo', 110)]),
    # «Running los domingos a las siete. Voy el último…»
    esc('br_running', H('running'), zoom=1.03, cy=0.5, alterna=alt(['br_running', 'br_running_b'], 0.18),
        rotulos=[R(H('domingos'), 'DOMiNGO 7:00', 1740, 'negro', 110, H('voy')), R(H('último'), 'EL ÚLTiMO', 1740, 'rojo', 120)]),
    # «Y yoga de la risa. Cuarenta euros por reírme de nada con desconocidos.»
    esc('br_yoga', Hd('y', T('espaldas')), zoom=1.0, cy=0.5, alterna=alt(['br_yoga', 'br_yoga_b'], 0.4, desde=H('cuarenta')),
        rotulos=[R(H('cuarenta'), '40 €', 1740, 'rojo', 150)]),
    # «Eso en el metro lo hago gratis.»
    esc('br_metro', H('eso', 1), zoom=1.03, cy=0.45, cambios=[ch(H('gratis'), 'br_metro_b')],
        rotulos=[R(H('gratis'), 'GRATiS', 1740, 'verde', 150)]),
    # «Y en todas está el mismo señor.»
    esc('br_yoga', Hd('y', T('gratis')), zoom=1.9, cx=0.64, cy=0.22),
    # «Paco.»
    esc('br_paco', H('paco'), zoom=1.0, cy=0.5, alterna=alt(['br_paco', 'br_paco_b'], 0.15), rotulos=[R(H('paco'), 'PACO', 1740, 'rojo', 170)]),
    # «En la bachata, en el pádel, en la cerámica.»
    esc('es_bachata', Hd('en', T('paco')), zoom=2.0, cx=0.88, cy=0.33),
    esc('es_padel', Hd('en', T('bachata', 1)), zoom=2.0, cx=0.61, cy=0.28),
    esc('es_ceramica', Hd('en', T('pádel', 1)), zoom=1.9, cx=0.52, cy=0.34),
    # «Paco también hace ceniceros.»
    esc('br_ceniceros', H('paco', 1), zoom=1.0, cy=0.5, cambios=[ch(H('ceniceros'), 'br_ceniceros_b')]),
    # «Un día le pregunto por qué se ha apuntado a tanto. Y me dice que se lo ha mandado su psicólogo.»
    esc('es_banco', Hd('un', T('ceniceros')), yo('es_banco', 'es_banco_c', capa='es_banco'), zoom=1.0, cy=0.5,
        cambios=[ch(Hd('dice', T('tanto')), 'es_banco_c'), ch(H('mandado'), 'es_banco_b')]),
]

# rótulos que no se llegan a leer (≥ 0,9 s enteros): se alarga su t1 y, si el corte llega antes, siguen en el plano siguiente
VEL = 0.025
for i, p in enumerate(P):
    fin = P[i + 1]['t0'] if i + 1 < len(P) else 999
    for r in list(p.get('rotulos', [])):
        listo = r['t0'] + len(r['texto']) * VEL + 0.25
        if 't1' in r:
            r['t1'] = max(r['t1'], listo + 0.95)
        if listo + 0.95 > fin and i + 1 < len(P):
            q = P[i + 1]
            otros = [x['t0'] for x in q.get('rotulos', []) if not x.get('arrastre')]
            t1 = min([listo + 1.2] + otros)
            if t1 - q['t0'] > 0.3:   # si el plano siguiente estrena rótulo enseguida, no se arrastra (se pisaban)
                q.setdefault('rotulos', []).append(dict(r, t1=t1, arrastre=True))
            else:                    # se pasa arriba del todo, lejos del rótulo nuevo de abajo
                q.setdefault('rotulos', []).append(dict(r, t1=listo + 1.2, y=330, arrastre=True))

GOLPES = [(H('actividades'), 1.4, 0.22, 0.38), (Hd('que', T('actividades')), 1.0, 0.5, 0.45), (H('impares'), 1.45, 0.3, 0.33), (Hd('me', T('impares')), 1.0, 0.5, 0.45), (H('cogida'), 1.6, 0.27, 0.29), (H('nunca'), 1.0, 0.5, 0.45),
          (H('fuera'), 1.45, 0.25, 0.43), (H('pero', 1), 1.0, 0.5, 0.5), (H('manolo'), 1.45, 0.47, 0.45), (H('derecha'), 1.0, 0.5, 0.5),
          (H('qué'), 1.4, 0.78, 0.42), (H('primera', 1), 1.0, 0.5, 0.5), (H('vengo'), 1.6, 0.22, 0.38), (H('psicólogo', 1), 1.45, 0.4, 0.4)]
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
        if not p.get('golpe') and not r.get('arrastre'):
            EF.append([r['t0'], 'pop', -14])
    prev = p['fondo']
EF += [[H('suelta'), 'zapato', -16], [H('cogida'), 'golpe', -14], [H('cañas'), 'notificacion', -16], [H('instagram'), 'plof', -16],
       [H('fuera') + 0.1, 'clic', -14], [H('derecha'), 'whoosh2', -16], [H('cenicero') + 0.1, 'trombon', -16, 1.4], [H('mono'), 'brillo', -14],
       [H('vengo'), 'magia', -14], [H('800'), 'golpe', -14], [H('último'), 'trombon', -18, 1.2], [H('cuarenta'), 'monedas', -14],
       [H('paco'), 'sting', -16], [H('ceniceros'), 'brillo', -14], [H('psicólogo', 1) + 0.5, 'sting', -14]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/ac.json', 'audio': 'voz/ac.mp3', 'vel_letra': VEL, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2,
                          'colores': {'PROFESOR': [255, 226, 40], 'VECINA': [120, 200, 255]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for p in P:
    print(round(p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'))
