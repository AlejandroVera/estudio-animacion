"""Plan del vídeo vertical «Visibilidad» (Chico rosa). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/vi.json'))['palabras']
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
J, R_ = 'JEFA', 'ROSA'
def jefa(*dibs, capa='es_ppjefa_w'):
    return {'JEFA': {x: capa for x in dibs}}
C = I + 'cv_'
VIVAS = {'ENTREVISTADORA': {'habla': [], 'escucha': [], 'parpadeo': C + 'e_parp.png'},
         'ROSA': {'habla': [], 'escucha': [], 'parpadeo': C + 'r_parp.png'}}
def G(t0, t1, quien, n): return {'t0': t0, 't1': t1, 'quien': quien, 'img': C + n + '.png'}
def charla(t0, gestos=(), **k):
    d = {'t0': t0, 'fondo': I + 'es_charla.jpg', 'zoom': 1.15, 'cx': 0.5, 'cy': 0.56,
         'hablan': {'ROSA': {I + 'es_charla.jpg': [C + 'rboca.png']}, 'JEFA': {I + 'es_charla.jpg': [C + 'eboca.png']}},
         'vivas': VIVAS, 'gestos': list(gestos)}
    d.update(k); return d
E_, Ro = 'ENTREVISTADORA', 'ROSA'
SUELTA = H('suelta')
P = [
    # «Mi jefa me ha convocado a una reunión a solas.»
    esc('br_mesa', 0, yo('br_mesa'), rotulos=[dict(R(H('convocado'), 'A SOLAS', 1720, 'rojo', 120), solo=True)]),
    # «Quince minutos, sin asunto y con una carita sonriente.»
    esc('br_invite', H('quince'), cambios=[ch(H('carita'), 'br_invite_b')], sin_subtitulos=False,
        rotulos=[R(H('quince'), '15 MiN', 1700, 'negro', 130, H('sin')), R(H('sin'), 'SiN ASUNTO', 1700, 'negro', 120, H('carita'))]),
    # «Con carita nunca es bueno.»
    esc('br_mesa_b', H('con', 1), yo('br_mesa_b'), rotulos=[R(H('nunca'), 'NUNCA ES BUENO', 1720, 'rojo', 110)]),
    # «Resulta que se fue Lucía, la de la mesa del pasillo.»
    esc('br_lucia', H('resulta'), cambios=[ch(H('pasillo'), 'br_lucia_b')], rotulos=[R(H('lucía'), 'LUCÍA', 1720, 'verde', 130)]),
    # «Le hicimos una tarta, firmamos una tarjeta…»
    esc('br_tarta_b', H('le'), yo('br_tarta'), cambios=[ch(H('firmamos'), 'br_tarta')]),
    # «…y pregunté quién venía en su lugar. Y me dijeron que de momento íbamos a ver cómo nos apañábamos.»
    esc('br_pregunta', Hd('y', T('tarjeta')), yo('br_pregunta')),
    # «Ese «nos» era yo.»
    esc('br_nos', H('ese'), alterna=alt(['br_nos', 'br_nos_b'], 0.2), rotulos=[dict(R(H('nos', 1), 'NOS = YO', 1720, 'rojo', 130), solo=True)]),
    # «Total, que entro a la reunión, cierra la puerta y me pregunta qué tal estoy.»
    esc('br_puerta', H('total'), yo('br_puerta', 'br_puerta_b', capa='br_puerta'), cambios=[ch(H('pregunta'), 'br_puerta_b')]),
    # «En seis años es la primera vez que le importa saberlo.»
    charla(Hd('en', T('estoy')), [G(Hd('en', T('estoy')), H('ahí'), Ro, 'r_barbilla'), G(Hd('en', T('estoy')), H('ahí'), E_, 'e_juntas')],
           rotulos=[R(H('primera'), '1ª VEZ EN 6 AÑOS', 1700, 'rojo', 100)]),
    # «Ahí ya me asusté.»
    esc('es_asusta', H('ahí'), yo('es_asusta')),
    # «Y me suelta: Hemos pensado en ti para asumir nuevas responsabilidades.»
    esc('es_ppjefa', Hd('y', T('asusté')), jefa('es_ppjefa', 'es_ppjefa_b'), cambios=[ch(H('nuevas'), 'es_ppjefa_b')]),
    # «¿Con subida?»
    esc('es_pprosa', Hd('con', T('responsabilidades')), yo('es_pprosa'), cambios=[ch(Hd('con', T('responsabilidades')) + 0.9, 'es_pprosa_c')]),
    # «Con visibilidad.»
    esc('es_ppjefa_b', Hd('con', T('subida')), jefa('es_ppjefa_b'), rotulos=[R(H('visibilidad'), 'ViSiBiLiDAD', 1720, 'rojo', 120)]),
    # «Que me van a ver más, dice.»
    esc('br_foco', Hd('que', T('visibilidad')), cambios=[ch(Hd('ver', T('visibilidad')), 'br_foco_b')]),
    # «Yo llevo seis años intentando justo lo contrario.»
    esc('br_esconde', H('yo', 1), cambios=[ch(H('contrario'), 'br_esconde_b')], rotulos=[R(H('seis', 1), '6 AÑOS', 1720, 'negro', 130)]),
    # «Y nuevas, lo que se dice nuevas, no son. Son las de Lucía. Están usadas.»
    esc('br_usadas', Hd('y', T('contrario')), yo('br_usadas'), cambios=[ch(H('usadas'), 'br_usadas_b')],
        rotulos=[R(H('nuevas', 1), '¿NUEVAS?', 300, 'negro', 120, H('son', 1)), dict(R(H('están'), 'USADAS', 300, 'rojo', 130), solo=True)]),
    # «Me las pasa en un Excel con 43 filas y una pestaña que se llama «Urgente 2019».»
    esc('br_excel', Hd('me', T('usadas')), cambios=[ch(H('urgente'), 'br_excel_b')],
        rotulos=[R(H('cuarenta'), '43 FiLAS', 300, 'negro', 130, H('urgente')), R(H('urgente'), 'URGENTE 2019', 300, 'rojo', 120)]),
    # «Le digo que no me da la vida y me contesta que lo vea como una oportunidad.»
    charla(Hd('le', T('diecinueve')), [G(Hd('le', T('diecinueve')), Hd('y', T('vida')), Ro, 'r_palmas'),
                                       G(Hd('y', T('vida')), H('oportunidad') , E_, 'e_presenta'),
                                       G(H('oportunidad'), Hd('la', T('oportunidad')), E_, 'e_abre')],
           rotulos=[R(H('oportunidad'), 'OPORTUNiDAD', 1700, 'verde', 110)]),
    # «La misma oportunidad que vio Lucía.»
    esc('br_lucia_b', Hd('la', T('oportunidad'))),
    # «Y se fue corriendo.»
    esc('br_corre', Hd('y', T('lucía', 2)), alterna=alt(['br_corre', 'br_corre_b'], 0.15)),
    # «Así que me armo de valor y pido un aumento. Por escrito, con datos, dos folios.»
    esc('br_folios', H('así'), yo('br_folios', 'br_folios_b', capa='br_folios'), cambios=[ch(H('aumento'), 'br_folios_b'), ch(H('por'), 'br_folios')],
        rotulos=[R(H('aumento'), 'AUMENTO', 1720, 'verde', 130, H('por')), dict(R(H('datos'), '2 FOLiOS', 1720, 'negro', 130), solo=True)]),
    # «A los cinco minutos, otra reunión. Con carita.»
    esc('br_invite', Hd('a', T('folios')), cambios=[ch(Hd('carita', T('reunión', 1)), 'br_invite_b')],
        rotulos=[R(H('cinco'), '5 MiN DESPUÉS', 1700, 'negro', 110)]),
    # «Que no hay presupuesto,»
    charla(Hd('que', T('carita', 2)), [G(Hd('que', T('carita', 2)), H('pero'), E_, 'e_hombros'), G(Hd('que', T('carita', 2)), H('pero'), Ro, 'r_cruzado')],
           rotulos=[R(H('presupuesto'), 'PRESUPUESTO: 0 €', 1700, 'rojo', 100)]),
    # «pero que le ha encantado lo bien que lo he explicado.»
    esc('es_aplaude', H('pero'), cambios=[ch(H('explicado'), 'es_aplaude_b')]),
    # «Y que ha pensado en mí para llevar las peticiones de aumento de todo el departamento.»
    esc('br_final', Hd('y', T('explicado')), alterna=alt(['br_final', 'br_final_b'], 0.5, desde=H('peticiones')),
        rotulos=[R(H('peticiones'), 'PETiCiONES', 330, 'rojo', 120)]),
]

# rótulos que no se llegan a leer (≥ 0,9 s enteros): se alarga su t1 y, si el corte llega antes, siguen en el plano siguiente
VEL = 0.025
for i, p in enumerate(P):
    fin = P[i + 1]['t0'] if i + 1 < len(P) else 999
    for r in list(p.get('rotulos', [])):
        if r.get('solo'):
            continue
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

GOLPES = [(H('nunca'), 1.45, 0.22, 0.45), (H('dijeron'), 1.35, 0.62, 0.42), (H('son', 1), 1.4, 0.6, 0.45), (Hd('resulta', 0), 1.0, 0.5, 0.5), (H('visibilidad'), 1.4, 0.52, 0.42), (H('que', 0) if False else Hd('que', T('visibilidad')), 1.0, 0.5, 0.5),
          (H('contrario'), 1.5, 0.37, 0.6), (H('urgente'), 1.6, 0.3, 0.82), (H('departamento'), 1.0, 0.5, 0.5)]
GOLPES = [g for g in GOLPES if g[1] > 1.0]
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
EF += [[H('jefa'), 'notificacion', -16], [H('carita'), 'ding', -16], [H('nunca'), 'sting', -16], [H('tarta'), 'aplauso', -20, 1.4],
       [H('firmamos'), 'boli', -16], [H('ese'), 'tecleo', -16, 1.4], [H('cierra'), 'puerta', -14], [H('asusté'), 'golpe', -16],
       [H('visibilidad'), 'brillo', -14], [Hd('ver', T('visibilidad')), 'flash', -14], [H('contrario'), 'zoom', -18],
       [H('usadas'), 'telarana', -16], [H('excel'), 'clic', -16], [H('urgente'), 'alarma', -18, 1.0], [Hd('y', T('lucía', 2)), 'pasos', -14, 1.2],
       [H('escrito'), 'impresora', -18, 1.2], [Hd('carita', T('reunión', 1)), 'ding', -16], [H('presupuesto'), 'error', -16],
       [H('encantado'), 'aplauso', -20, 1.0], [H('peticiones'), 'papel', -14], [H('departamento') + 0.4, 'trombon', -16, 1.4]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/vi.json', 'audio': 'voz/vi.mp3', 'vel_letra': VEL, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2,
                          'colores': {'JEFA': [255, 226, 40]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for p in P:
    print(round(p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'))
