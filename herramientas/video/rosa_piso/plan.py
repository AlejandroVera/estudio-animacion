"""Plan del vídeo vertical «Compartir piso» (Chico rosa). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/pi.json'))['palabras']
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
ENT = ['es_entrevista_b', 'es_entrevista_c']
P = [
    # «Tengo 31 años y comparto piso con cuatro desconocidos. Bueno, desconocidos ya no.»
    esc('es_pasillo', 0, yo('es_pasillo', 'es_pasillo_b'), zoom=1.05, cy=0.5,
        cambios=[ch(H('bueno'), 'es_pasillo_b'), ch(H('ya'), 'es_pasillo')],
        rotulos=[R(H('31'), '31 AÑOS', 1650, 'negro', 120, H('cuatro')), R(H('cuatro'), '4 DESCONOCIDOS', 1650, 'rojo', 100, H('bueno'))]),
    # «Ahora sé lo que cena cada uno, porque lo cena a mi lado.»
    esc('es_cena', H('ahora'), yo('es_cena', 'es_cena_b'), zoom=1.1, cy=0.45, alterna=alt(['es_cena', 'es_cena_b'], 0.45)),
    # «El anuncio decía: habitación exterior, luminosa, ambiente tranquilo.»
    esc('br_anuncio', H('anuncio') - 0.15, yo('br_anuncio', capa='br_anuncio'), zoom=1.05, cy=0.48, cambios=[ch(H('exterior'), 'br_anuncio_b')],
        rotulos=[R(H('exterior'), 'EXTERIOR', 1450, 'verde', 105), R(H('luminosa'), 'LUMINOSA', 1580, 'verde', 105),
                 R(H('tranquilo'), 'TRANQUILO', 1710, 'verde', 105)]),
    # «Exterior es que la ventana da a un patio.»
    esc('br_patio', H('exterior', 1), yo('br_patio', capa='br_patio'), zoom=1.08, cy=0.45, cambios=[ch(H('patio'), 'br_patio_b')],
        rotulos=[R(H('patio'), 'EXTERIOR = PATIO', 1680, 'rojo', 95)]),
    # «Luminosa, porque el vecino de enfrente deja la luz encendida.»
    esc('br_vecino', H('luminosa', 1), yo('br_vecino', 'br_vecino_b', capa='br_vecino'), zoom=1.05, cy=0.48, cambios=[ch(H('luz'), 'br_vecino_b')]),
    # «Y tranquilo, porque los otros cuatro tienen 22 años y duermen hasta la una.»
    esc('br_dormidos', H('tranquilo', 1) - 0.1, yo('br_dormidos', 'br_dormidos_b', capa='br_dormidos'), zoom=1.03, cy=0.5,
        cambios=[ch(H('duermen'), 'br_dormidos_b')],
        rotulos=[R(H('22'), '22 AÑOS', 1560, 'negro', 115, H('duermen')), R(Hd('una', T('hasta')), '13:00', 1700, 'rojo', 130)]),
    # «Antes de entrar me hicieron una entrevista. Ellos cuatro en el sofá y yo en una silla de plástico.» + las preguntas
    esc('es_entrevista_b', H('antes'), {'ROSA': {I_ + x: 'es_entrevista_b' for x in ENT}, 'COMPI1': {I_ + x: 'es_entrevista_b_w1' for x in ENT},
                                        'COMPI2': {I_ + x: 'es_entrevista_b_w2' for x in ENT}, 'COMPI3': {I_ + x: 'es_entrevista_b_w3' for x in ENT}},
        zoom=1.0, cy=0.5, cambios=[ch(H('silla'), 'es_entrevista_c'), ch(H('qué') - 0.1, 'es_entrevista_b')],
        rotulos=[R(H('entrevista'), 'ENTREVISTA', 300, 'negro', 120, H('ellos'))]),
    # «Me cogieron porque pago a tiempo. Como un banco, pero sin intereses.»
    esc('br_banco', Hd('me', T('eres')), yo('br_banco', 'br_banco_b', capa='br_banco'), zoom=1.03, cy=0.5, cambios=[ch(H('banco'), 'br_banco_b')],
        rotulos=[R(H('pago'), 'PAGO A TIEMPO', 1560, 'verde', 105, H('banco')), R(H('sin'), 'SiN INTERESES', 1700, 'rojo', 105)]),
    # «780 euros por once metros cuadrados.»
    esc('br_cuarto', H('780'), yo('br_cuarto', 'br_cuarto_b', capa='br_cuarto'), zoom=1.0, cy=0.5, cambios=[ch(H('metros'), 'br_cuarto_b')],
        rotulos=[R(H('780'), '780 €', 1550, 'rojo', 140), R(H('once'), '11 m²', 1720, 'negro', 140)]),
    # «Con armario. El armario cuenta como metro.»
    esc('br_armario', Hd('con', T('cuadrados')), yo('br_armario', capa='br_armario'), zoom=1.03, cy=0.48, cambios=[ch(H('cuenta'), 'br_armario_b')],
        rotulos=[R(H('metro'), '+1 m²', 1700, 'verde', 150)]),
    # «En la nevera cada uno tiene su balda. La mía es la de abajo, la más cerca del suelo. Por respeto a la edad.»
    esc('es_nevera', Hd('en', T('metro')), yo('es_nevera', capa='es_nevera'), zoom=1.03, cy=0.5, cambios=[ch(H('suelo'), 'es_nevera_b')],
        rotulos=[R(H('abajo'), 'LA DE ABAJO', 300, 'negro', 115, H('respeto'))]),
    # «Le pongo mi nombre a todo. A los yogures, a los huevos, al jamón.»
    esc('br_yogur', Hd('le', T('edad')), yo('br_yogur', capa='br_yogur'), zoom=1.05, cy=0.45, cambios=[ch(H('huevos'), 'br_yogur_b')]),
    # «Y aun así desaparecen. Los nombres no, los nombres se quedan.»
    esc('br_vacia', Hd('y', T('jamón')), zoom=1.03, cy=0.5, cambios=[ch(H('nombres'), 'br_vacia_b')]),
    # «Luego está el grupo del piso, «Casa Mandanga», que no lo elegí yo,»
    esc('br_grupo', H('luego'), yo('br_grupo', capa='br_grupo'), zoom=1.03, cy=0.5, cambios=[ch(H('elegí'), 'br_grupo_b')],
        rotulos=[R(H('casa'), 'CASA MANDANGA', 1700, 'rojo', 110)]),
    # «con un cuadrante de limpieza en Excel. Seis colores. Cuatro personas. Un baño.»
    esc('br_excel', Hd('con', T('elegí')), zoom=1.0, cy=0.5, sin_subtitulos=False,
        rotulos=[R(H('seis'), '6 COLORES', 1440, 'negro', 110), R(Hd('cuatro', T('seis')), '4 PERSONAS', 1580, 'negro', 110),
                 R(Hd('un', T('seis')), '1 BAÑO', 1720, 'rojo', 120)]),
    # «Me toca el baño los lunes.»
    esc('br_bano', Hd('me', T('seis')), yo('br_bano', 'br_bano_b', capa='br_bano'), zoom=1.03, cy=0.5, alterna=alt(['br_bano', 'br_bano_b'], 0.3),
        rotulos=[R(H('lunes'), 'LUNES', 1700, 'rojo', 140)]),
    # «Y luego está la novia de Dani. Que no vive aquí. Pero tiene cepillo de dientes, zapatillas y balda propia.»
    esc('br_novia', Hd('y', T('lunes')), zoom=1.03, cy=0.5, cambios=[ch(H('vive'), 'br_novia_b')],
        rotulos=[R(H('vive'), 'NO ViVE AQUÍ', 1700, 'rojo', 110, H('cepillo'))]),
    # «No paga, pero sale en el cuadrante. En verde.»
    esc('br_excel_b', Hd('no', T('propia')), zoom=1.0, cy=0.5,
        rotulos=[R(Hd('no', T('propia')), 'NO PAGA', 1500, 'rojo', 120), R(H('verde'), 'EN VERDE', 1680, 'verde', 130)]),
    # «Le toca regar una planta de plástico.»
    esc('br_planta', Hd('le', T('verde')), zoom=1.03, cy=0.5, cambios=[ch(H('regar'), 'br_planta_b')],
        rotulos=[R(Hd('plástico', T('planta')) - 0.05, 'DE PLÁSTICO', 1720, 'rojo', 115)]),
    # «El otro día me llamó mi madre.»
    esc('es_llamada', Hd('el', T('planta')), yo('es_llamada', capa='es_llamada'), zoom=1.05, cy=0.45),
    # «Hijo, ¿y cuándo te vas a independizar?»
    esc('es_madre', H('hijo'), {'MADRE': {'es_madre': 'es_madre_w', 'es_madre_b': 'es_madre_w'}}, zoom=1.05, cy=0.45,
        cambios=[ch(H('cuándo'), 'es_madre_b')]),
    # «Mamá, ya me he independizado.»
    esc('es_llamada_b', H('mamá'), yo('es_llamada_b', capa='es_llamada'), zoom=1.05, cy=0.45),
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

GOLPES = [(H('desconocidos', 1), 1.35, 0.5, 0.42), (H('te'), 1.0, 0.5, 0.5), (Hd('de', T('evitar')), 1.0, 0.5, 0.5), (H('dormir'), 1.7, 0.17, 0.46), (H('evitar'), 1.7, 0.17, 0.46), (H('signo') , 1.6, 0.84, 0.45),
          (H('respeto'), 1.5, 0.65, 0.62), (H('nombres', 1), 1.35, 0.6, 0.3),
          (H('independizado'), 1.55, 0.53, 0.40)]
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
EF += [[T('cena') - 0.05, 'sorber', -16], [H('anuncio'), 'notificacion', -14], [H('patio') + 0.3, 'plof', -14], [H('luz'), 'clic', -12],
       [H('duermen'), 'ronquido', -14, 1.6], [H('silla'), 'zapato', -16], [H('dormir') + 0.1, 'grillo', -18, 1.0], [H('banco'), 'sello', -12],
       [H('intereses'), 'monedas', -14], [H('metros') + 0.1, 'golpe', -14], [H('cuenta') + 0.1, 'tubo', -14], [H('suelo'), 'roto', -16],
       [H('pongo'), 'boli', -12], [H('desaparecen'), 'magia', -14], [H('nombres', 1) + 0.1, 'trombon', -16, 1.5], [H('mandanga'), 'notificacion', -14],
       [H('elegí') + 0.2, 'notificacion', -16], [H('excel'), 'clic', -12], [H('lunes') - 0.4, 'cepillo', -14, 1.2], [H('cepillo'), 'cepillo', -16, 0.8],
       [H('verde'), 'brillo', -14], [H('regar'), 'agua', -16, 1.4], [H('llamó'), 'telefono', -16, 1.2], [H('independizado') + 0.6, 'sting', -14]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/pi.json', 'audio': 'voz/pi.mp3', 'vel_letra': VEL, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2,
                          'colores': {'MADRE': [255, 226, 40], 'COMPI1': [120, 200, 255], 'COMPI2': [140, 230, 140], 'COMPI3': [255, 170, 90]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for p in P:
    print(round(p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'))
