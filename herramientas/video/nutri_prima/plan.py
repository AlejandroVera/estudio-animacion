"""Plan del vídeo vertical «La prima» (Ana Cardo). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/np.json'))['palabras']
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


P = [
    # «Hoy en consulta una paciente me dice que quiere adelgazar. Ocho kilos. En un mes.»
    esc('es_pide_b2', 0, ana('es_pide_b2', 'es_pide2', capa='es_pide'), zoom=1.15, cx=0.55, cy=0.36,
        cambios=[ch(T('ocho') - c, 'es_pide2')],
        rotulos=[R(T('ocho') - b, '8 KG', 1480, 'rojo', 170), R(Tt('en', T('ocho')) - b, 'EN 1 MES', 1680, 'rojo', 140)]),
    # «Que no es por ella, es por su prima.»
    esc('es_pide2_b', T('que') - c, ana('es_pide2_b', 'es_pide2', capa='es_pide'), zoom=1.35, cx=0.5, cy=0.33,
        alterna=alt(['es_pide2_b', 'es_pide2'], 0.45)),
    # «Que en cada comida familiar su prima le suelta: «Uy, estás más rellenita, ¿no?»»
    esc('br_comida', Tt('que', T('prima')) - c, {'PRIMA': {'br_comida': 'br_comida', 'br_comida_b': 'br_comida'}},
        alterna=alt(['br_comida', 'br_comida_c'], 0.5, hasta=T('uy') - c), cambios=[ch(T('rellenita') - c, 'br_comida_b')]),
    # «La prima se casa en enero.»
    esc('br_novia', Tt('la', T('no', 1)) - c, alterna=alt(['br_novia', 'br_novia_b', 'br_novia_c'], 0.45),
        rotulos=[R(T('casa') - b, 'ENERO', 1650, 'rojo', 160)]),
    # «O sea, que no quiere adelgazar ella. Quiere adelgazarle la boca a su prima.»
    esc('es_cerca', T('o') - c, ana('es_cerca', 'es_cerca_b', capa='es_cerca'), zoom=1.45, cy=0.3,
        alterna=alt(['es_cerca', 'es_cerca_b'], 0.7)),
    esc('es_ironica_b', T('quiere', 1) - c, ana('es_ironica_b', capa='es_ironica'), zoom=1.1, cy=0.42),
    # «Le explico que ocho kilos en un mes no es una dieta, es una abducción.»
    esc('es_explica', T('le', 1) - c, ana('es_explica', 'es_ironica_c', capa='es_ironica'), zoom=1.15, cy=0.42,
        alterna=alt(['es_explica', 'es_ironica_c'], 0.7)),
    esc('br_ovni', T('abducción') - 0.35, alterna=alt(['br_ovni', 'br_ovni_b'], 0.45)),
    # «Que lo sano es medio kilo a la semana, un kilo como mucho.»
    esc('es_ironica_c', Tt('que', T('abducción')) - c, ana('es_ironica_c', 'es_explica', capa='es_ironica'), zoom=1.2, cy=0.4,
        alterna=alt(['es_ironica_c', 'es_explica'], 0.6),
        rotulos=[R(T('sano') - b, '½ KG / SEMANA', 1560, 'verde', 120, Tt('un', T('semana')) - 0.02),
                 R(Tt('un', T('semana')) - b, 'MÁX. 1 KG', 1560, 'verde', 130)]),
    # «Y me mira como yo miro…»
    esc('es_mirada', Tt('y', T('mucho')) - c, alterna=alt(['es_mirada', 'es_mirada_b'], 0.35), zoom=1.08, cy=0.42),
    # «…al banco cuando me cobra la comisión de mantenimiento.»
    esc('br_banco', T('banco') - c, ana('br_banco', 'br_banco_b', capa='br_banco'), zoom=1.15, cy=0.4,
        cambios=[ch(T('comisión') - c, 'br_banco_b')],
        rotulos=[R(T('comisión') - b, '-15 €', 1600, 'rojo', 170)]),
    # «Me dice que una amiga suya perdió diez en tres semanas con unos batidos.»
    esc('es_pide2_b', Tt('me', T('mantenimiento')) - c, ana('es_pide2_b', capa='es_pide'), zoom=1.2, cx=0.5, cy=0.38),
    esc('br_amiga', T('perdió') - c, alterna=alt(['br_amiga', 'br_amiga_b', 'br_amiga_c'], 0.45), rotulos=[R(T('diez') - b, '-10 KG', 1480, 'rojo', 150),
                                             R(T('tres') - b, 'EN 3 SEMANAS', 1650, 'rojo', 120)]),
    # «Con descuento si traes a tres amigas más.»
    esc('br_tres', Tt('con', T('batidos')) - c, alterna=alt(['br_tres', 'br_tres_b'], 0.4),
        rotulos=[R(T('descuento') - b, '-20 %', 300, 'rojo', 130, x=250)]),
    # «Eso no es una dieta, es una estafa piramidal con pajita.»
    esc('es_cerca_b', T('eso') - c, ana('es_cerca_b', capa='es_cerca'), zoom=1.5, cy=0.3),
    esc('br_piramide', T('estafa') - c, alterna=alt(['br_piramide', 'br_piramide_c'], 0.4, hasta=T('pajita') - c),
        cambios=[ch(T('pajita') - c, 'br_piramide_b')]),
    # «Al final la peso. Y me dice que espere.»
    esc('es_bascula', Tt('al', T('pajita')) - c, zoom=1.1, cy=0.55, cambios=[ch(T('espere') - c, 'es_bascula_b')]),
    # «Se quita los pendientes. El reloj. Las gafas. Se suena la nariz.»
    esc('es_bascula_p', T('pendientes') - c, zoom=1.35, cx=0.36, cy=0.4,
        cambios=[ch(T('reloj') - c, 'es_bascula_r'), ch(T('gafas') - c, 'es_bascula_g'), ch(T('suena') - c, 'es_bascula_n')]),
    # «Para quitarse cien gramos me ha hecho un striptease de bisutería.»
    esc('es_bisuteria', T('para') - c, ana('es_bisuteria', 'es_bisuteria_b', capa='es_bisuteria'),
        cambios=[ch(T('bisutería') - c, 'es_bisuteria_b')],
        rotulos=[R(T('cien') - b, '-100 G', 1620, 'rojo', 160)]),
    # «Se va con la pauta, los pendientes en la mano y cita para dentro de un mes.»
    esc('br_puerta', Tt('se', T('bisutería')) - c, alterna=alt(['br_puerta', 'br_puerta_b'], 0.4)),
    # «A la semana me manda un audio. Siete minutos. Que empieza: «Bueno, que no me quiero enrollar».»
    esc('es_audio', T('a', -3) if False else Tt('a', T('mes', 2)) - c, ana('es_audio', 'es_audio_b', capa='es_audio'),
        cambios=[ch(T('siete') - c, 'es_audio_c'), ch(T('minutos') + 0.3, 'es_audio_b')], zoom=1.1, cy=0.42,
        rotulos=[R(T('siete') - b, '7:00', 1600, 'negro', 170)]),
    # «Ha bajado un kilo. Bien hecho, como le dije.»
    esc('es_kilo', T('ha', 1) - c, ana('es_kilo', 'es_kilo_b', capa='es_kilo'), cambios=[ch(T('bien') - c, 'es_kilo_b')],
        rotulos=[R(T('kilo', 2) - b, '-1 KG', 1620, 'verde', 160)]),
    # «Ocho kilos en un mes no los baja nadie.»
    esc('es_ironica_c', T('ocho', 2) - c, ana('es_ironica_c', 'es_ironica', capa='es_ironica'), zoom=1.2, cy=0.38,
        alterna=alt(['es_ironica_c', 'es_ironica'], 0.6)),
    # «Y la boca de la prima no la adelgaza ni la amiga de los batidos.»
    esc('br_boda', Tt('y', T('nadie')) - c, alterna=alt(['br_boda', 'br_boda_b', 'br_boda_c'], 0.3)),
]
P[1]['t0'] = Tt('que', T('mes')) - c

# GOLPES de zoom en los remates (copian el plano y sus rótulos)
GOLPES = [(T('adelgazar') - c, 1.5, 0.32, 0.33), (T('prima') - c, 1.6, 0.3, 0.44), (T('rellenita') - c, 1.5, 0.62, 0.42), (T('boca') - c, 1.3, 0.5, 0.36),
          (T('abducción') + 0.4, 1.4, 0.5, 0.5), (T('mantenimiento') - c, 1.45, 0.5, 0.32), (T('pajita') - c, 1.5, 0.5, 0.25),
          (T('espere') - c, 1.7, 0.33, 0.42), (T('nariz') - c, 1.6, 0.33, 0.4), (T('enrollar') - c, 1.3, 0.5, 0.4),
          (T('batidos', 1) - c, 1.5, 0.62, 0.22)]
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
EF += [[T('abducción') - 0.35, 'ovni', -12, 1.8], [T('comisión'), 'caja', -12], [T('pajita'), 'sorber', -11],
       [T('estafa'), 'monedas', -15, 1.2], [T('pendientes') + 0.1, 'tintineo', -14], [T('suena'), 'sonarse', -11],
       [T('audio'), 'audio', -12], [T('siete') + 0.2, 'ronquido', -16], [T('peso') - 0.1, 'bascula', -12],
       [T('enero') - 0.1, 'boda', -14], [Tt('y', T('mucho')) - 0.05, 'trueno', -16], [T('kilo', 2), 'ding', -13],
       [T('bisutería'), 'tintineo', -12]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/np.json', 'audio': 'voz/np.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2,
                          'colores': {'PRIMA': [255, 120, 140], 'PACIENTE': [255, 226, 40]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for p in P:
    print(round(p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'))
