"""Plan del vídeo vertical «Cena de Navidad» (Ana Cardo). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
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


def lor(*dibs, capa=None):
    return {'LORENA': {x: capa or dibs[0] for x in dibs}}


H = lambda pal, n=0: T(pal, n) - c       # corte justo antes de la palabra
RY = 1600
P = [
    # «Ayer mi paciente tenía la cena de Navidad de su empresa.» — Lorena en su oficina, mirando el cartel de la cena
    esc('br_oficina', 0, zoom=1.12, cx=0.45, cy=0.5, alterna=alt(['br_oficina', 'br_oficina_b'], 0.5),
        rotulos=[R(H('navidad'), 'CENA DE EMPRESA', RY, 'rojo', 95)]),
    # «Y me pidió permiso. Para ir.» — de rodillas, suplicando
    esc('es_rodillas', H('y'), zoom=1.15, cx=0.45, cy=0.55),
    # «Le dije que sí, que es una cena,» — Ana de pie, encogiéndose de hombros
    esc('es_ana_si', H('le'), ana('es_ana_si', 'es_ana', capa='es_ana'), zoom=1.25, cy=0.38,
        alterna=alt(['es_ana_si', 'es_ana'], 0.7, hasta=H('cena', 1)), cambios=[ch(H('cena', 1), 'es_ana_si')]),
    # «no un examen. Y me dice:» — la cena convertida en examen
    esc('br_examen', H('no'), zoom=1.1, cy=0.5, alterna=alt(['br_examen', 'br_examen_b'], 0.45),
        rotulos=[R(H('examen'), 'NO ES UN EXAMEN', RY, 'rojo', 92)]),
    # «vale, pero te mando foto de cada plato antes de comérmelo.» — primer plano de Lorena con el móvil
    esc('es_lorena_movil', H('vale'), zoom=1.05, cy=0.5, cambios=[ch(H('foto'), 'es_lorena_movil_b'), ch(T('foto') + 0.45, 'es_lorena_movil'),
        ch(H('plato'), 'es_lorena_movil_b'), ch(T('plato') + 0.45, 'es_lorena_movil')],
        rotulos=[R(H('cada'), 'FOTO DE CADA PLATO', RY, 'negro', 84)]),
    # «Por si acaso.» — Ana, una ceja arriba
    esc('es_ana_ceja', H('por'), ana('es_ana_ceja', capa='es_ana'), zoom=1.45, cy=0.33),
    # «Nueve menos trece. Foto. Un trozo de pan. ¿Me lo como?»
    esc('br_pan_b', H('nueve'), lor('br_pan', 'br_pan_b', capa='br_pan'), zoom=1.08, cy=0.5,
        cambios=[ch(H('foto', 1), 'br_pan'), ch(T('foto', 1) + 0.35, 'br_pan_b'), ch(H('pan'), 'br_pan'), ch(T('pan') + 0.3, 'br_pan_b')],
        rotulos=[R(H('nueve'), '20:47', 300, 'negro', 150)]),
    # «Es pan, Lorena.»
    esc('es_tel_audio', H('es', 1), ana('es_tel_audio', 'es_tel_audio_b'), zoom=1.15, cy=0.35),
    # «No es un cable rojo y uno azul.»
    esc('br_bomba', H('no', 1), alterna=alt(['br_bomba', 'br_bomba_b'], 0.35), zoom=1.1, cy=0.48),
    # «Nueve y cinco. Langostinos. Seis. Contados.»
    esc('br_langos', H('nueve', 1), alterna=alt(['br_langos', 'br_langos_b'], 0.45, hasta=H('seis')), zoom=1.42, cy=0.62,  # la pancarta (texto raro) queda fuera
        cambios=[ch(H('seis'), 'br_langos_b')],
        rotulos=[R(H('nueve', 1), '21:05', 1060, 'negro', 130, x=880), R(H('seis'), '6', 1500, 'rojo', 220)]),
    # «Y me pregunta si la cabeza cuenta.»
    esc('br_cabeza', Tt('y', T('contados')) - c, alterna=alt(['br_cabeza', 'br_cabeza_b'], 0.55), zoom=1.15, cy=0.4),
    # «Le digo que nadie se come la cabeza.»
    esc('es_tel_mira', H('le', 1), ana('es_tel_mira'), zoom=1.12, cy=0.36),
    # «Su jefe sí. Me manda foto del jefe.»
    esc('br_jefe_b', Tt('su', T('cabeza', 1)) - c, cambios=[ch(H('foto', 2), 'br_jefe'), ch(T('foto', 2) + 0.4, 'br_jefe_b'), ch(H('jefe', 1), 'br_jefe')],
        zoom=1.35, cy=0.38),
    # «Diez menos veinte. La merluza. Y ya no me manda foto, me manda un audio.»
    esc('br_merluza', H('diez'), zoom=1.05, cy=0.55, rotulos=[R(H('diez'), '21:40', 300, 'negro', 150)]),
    # «Bajito. Desde el baño. «Ana, que me están mirando raro».»
    esc('br_bano', H('bajito'), lor('br_bano'), zoom=1.12, cy=0.45),
    # «Normal.»
    esc('es_tel_audio_b', H('normal'), ana('es_tel_audio_b', capa='es_tel_audio'), zoom=1.35, cy=0.3),
    # «Llevas una hora fotografiando la cena con flash, como si fueras de la policía científica.»
    esc('br_cientifica_b', H('llevas'), alterna=alt(['br_cientifica_b', 'br_cientifica'], 0.6, hasta=H('flash')),
        cambios=[ch(H('flash'), 'br_cientifica')], zoom=1.08, cy=0.5),
    # «Diez y cuarto. El postre. Turrón de tres tipos. ¿Cuál puedo comer?»
    esc('br_turron', H('diez', 1), lor('br_turron', 'br_turron_b', capa='br_turron'), zoom=1.08, cy=0.5,
        alterna=alt(['br_turron', 'br_turron_b'], 0.7, hasta=H('cuál')), cambios=[ch(H('cuál'), 'br_turron')],
        rotulos=[R(H('diez', 1), '22:15', 300, 'negro', 115, x=900), R(H('tres'), 'x3', 1180, 'rojo', 150, x=900)]),
    # «Pues el que te guste.»
    esc('es_tel_audio', H('pues'), ana('es_tel_audio', 'es_tel_audio_b'), zoom=1.2, cy=0.36,
        alterna=alt(['es_tel_audio', 'es_tel_audio_b'], 0.55)),
    # «Y no contesta. Media hora. Pienso que se ha desmayado.»
    esc('es_salon', Tt('y', T('guste')) - c, ana('es_salon', 'es_salon_c', capa='es_salon'), zoom=1.12, cy=0.42,
        cambios=[ch(H('media'), 'es_salon_c'), ch(H('desmayado'), 'es_salon_b')], rotulos=[R(H('media'), '22:45', 300, 'negro', 130, x=830)]),
    # «Que la he matado yo con un turrón.»
    esc('br_desmayo', Tt('que', T('desmayado')) - c, alterna=alt(['br_desmayo', 'br_desmayo_b'], 0.4), zoom=1.08, cy=0.5),
    # «Once menos diez. Foto. Ella, en un karaoke, con el director comercial, un micrófono y una corona de papel.»
    esc('br_karaoke', H('once'), alterna=alt(['br_karaoke', 'br_karaoke_b'], 0.4), zoom=1.05, cy=0.55,
        rotulos=[R(H('once'), '22:50', 300, 'negro', 150)]),
    # «Y debajo: «Perdona, se me olvidó mandarte el gin-tonic».»
    esc('br_gintonic', Tt('y', T('papel')) - c, lor('br_gintonic'), zoom=1.35, cx=0.42, cy=0.48),
    # «El lunes tiene consulta. Me va a decir que lo hizo fatal.»
    esc('es_lunes', H('el', 1) if False else Tt('el', T('gin-tonic')) - c, ana('es_lunes', 'es_lunes_b'), zoom=1.12, cy=0.45,
        rotulos=[R(H('lunes'), 'LUNES', 300, 'negro', 150)]),
    # «Y yo le voy a decir lo mismo que siempre: que espero que se lo haya pasado bien.»
    esc('es_lunes_b', Tt('y', T('fatal')) - c, ana('es_lunes_b', 'es_lunes', capa='es_lunes'), zoom=1.5, cx=0.68, cy=0.44,
        alterna=alt(['es_lunes_b', 'es_lunes'], 0.9)),
]

# GOLPES de zoom en los remates (copian el plano y sus rótulos)
GOLPES = [(H('ir'), 1.5, 0.3, 0.5),                       # «Para ir»
          (H('contados'), 1.45, 0.5, 0.7), (H('científica'), 1.5, 0.35, 0.42), (H('gin-tonic'), 1.5, 0.42, 0.5),
          (H('foto', 3), 1.7, 0.84, 0.8),                    # merluza: «ya no me manda foto», hacia ella escapándose
          (H('director'), 1.5, 0.66, 0.42)]                  # karaoke: el director comercial
# (fuera, por no fluir: golpes de medio segundo justo antes de un corte o pegados a uno: acaso, azul, sí, audio, raro,
#  turrón, papel, fatal)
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
EF += [[T('trece'), 'cubiertos', -20, 3.0], [T('foto', 1) - 0.05, 'flash', -12], [T('cable') - 0.1, 'bomba', -14, 1.5],
       [T('contados') - 0.1, 'ding', -14], [T('sí', 1), 'sorber', -12], [T('jefe', 1), 'flash', -12], [T('audio'), 'audio', -12],
       [T('flash') - 0.05, 'flash', -12], [T('científica') - 0.1, 'flash', -13], [T('turrón') - 0.1, 'tic', -16],
       [Tt('turrón', T('matado')), 'desmayo', -11], [T('karaoke') - 0.2, 'karaoke', -18, 3.0], [T('gin-tonic') - 0.1, 'brindis', -12],
       [T('foto', 4) - 0.05, 'notificacion', -14], [T('lunes') - 0.1, 'ding', -16]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/np.json', 'audio': 'voz/np.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2,
                          'colores': {'LORENA': [255, 226, 40]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for p in P:
    print(round(p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'))
