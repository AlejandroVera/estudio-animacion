"""Plan del vídeo vertical «Nochebuena» (Ana Cardo y las fotos de la cena de sus pacientes). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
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
P = [
    # «En la última Nochebuena me siento a cenar y me vibra el móvil.»
    esc('es_cena', 0, ana('es_cena', 'es_cena_b', capa='es_cena'), zoom=1.45, cy=0.48, cambios=[ch(H('vibra'), 'es_cena_b')]),
    # «Una foto de una gamba. Sin hola ni feliz Navidad. La gamba y debajo: ¿Puedo?»
    esc('br_gamba', H('una'), zoom=1.05, cambios=[ch(H('puedo'), 'br_gamba_p')], rotulos=[R(H('sin'), 'SiN HOLA', 1700, 'rojo', 130)]),
    # «Resulta que ahora los nutricionistas autorizamos gambas.»
    esc('es_sello', H('resulta'), ana('es_sello', 'es_sello_b', capa='es_sello'), zoom=1.05, cambios=[ch(H('autorizamos'), 'es_sello_b')],
        rotulos=[R(H('gambas', 0) + 0.15, 'GAMBA AUTORiZADA', 300, 'verde', 92)]),
    # «Le digo que sí, que cene tranquila.»
    esc('es_contesta', H('le'), ana('es_contesta', 'es_contesta_b', capa='es_contesta'), zoom=1.05, cambios=[ch(H('tranquila'), 'es_contesta_b')]),
    # «Y me manda otra. ¿Y esta? Es la misma gamba, pero desde el otro lado.»
    esc('br_gamba_b', F('y', 13.0), zoom=1.05, cambios=[ch(H('esta'), 'br_gamba_b_p')], rotulos=[R(H('misma'), 'LA MiSMA', 300, 'negro', 140)]),
    # «A las nueve y media ya tengo a seis pacientes retransmitiéndome la cena.»
    esc('es_lluvia', F('a', 17.5), ana('es_lluvia', capa='es_lluvia'), zoom=1.05, cambios=[ch(H('retransmitiéndome'), 'es_lluvia_b')],
        rotulos=[R(H('nueve'), '21:30', 300, 'negro', 150), R(H('seis'), '6 PACiENTES', 1700, 'rojo', 120)]),
    # «Me llega el jamón de frente y de perfil, como los detenidos.»
    esc('br_jamon', F('me', 21.0), zoom=1.05, cambios=[ch(H('perfil'), 'br_jamon_b')],
        rotulos=[R(H('frente'), 'DE FRENTE', 1700, 'negro', 120, t1=H('perfil')), R(H('perfil'), 'DE PERFiL', 1700, 'negro', 120)]),
    # «Me llega un langostino con una moneda al lado, para que calcule el tamaño.»
    esc('br_langostino', F('me', 24.5), zoom=1.05, cambios=[ch(H('calcule'), 'br_langostino_b')]),
    # «Y una foto negra, movida, con un dedo.»
    esc('br_negra', F('y', 28.0), ana('br_negra', capa='br_negra'), zoom=1.05, cambios=[ch(H('dedo'), 'br_negra_b')]),
    # «¿Esto engorda?» (la señora)
    esc('br_senora', H('esto'), {'MANTEL': {'br_senora': 'br_senora'}}, zoom=1.05, cambios=[ch(H('engorda') + 0.35, 'br_senora_b')]),
    # «Señora, eso es su mantel.»
    esc('es_mantel', H('señora'), ana('es_mantel', 'es_mantel_b', capa='es_mantel'), zoom=1.05, cambios=[ch(H('mantel'), 'es_mantel_b')]),
    # «Y luego están los que confiesan.»
    esc('es_vale', F('y', 33.6), ana('es_vale', 'es_vale_b', capa='es_vale'), zoom=1.05),
    # «Ana, me he comido un polvorón.»
    esc('br_polvoron', F('ana', 35.0), {'POLVORON': {'br_polvoron': 'br_polvoron'}}, zoom=1.05),
    # «Vale.»
    esc('es_vale_b', H('vale'), ana('es_vale_b', capa='es_vale'), zoom=1.05),
    # «Bueno, dos.»
    esc('br_polvoron_b', H('bueno'), {'POLVORON': {'br_polvoron_b': 'br_polvoron'}}, zoom=1.3, cx=0.55, cy=0.42,
        rotulos=[R(H('dos'), 'DOS', 1700, 'rojo', 170)]),
    # «Vale.»
    esc('es_vale', H('vale', 1), ana('es_vale', capa='es_vale'), zoom=1.15, cy=0.45),
    # «El segundo fue sin querer.»
    esc('br_polvoron_c', F('el', 40.0), {'POLVORON': {'br_polvoron_c': 'br_polvoron_c'}}, zoom=1.05, rotulos=[R(H('querer'), 'SiN QUERER', 1700, 'negro', 120)]),
    # «Yo no he preguntado nada.»
    esc('es_nada', F('yo', 42.0), ana('es_nada', capa='es_nada'), zoom=1.05, cambios=[ch(H('nada'), 'es_nada_b')]),
    # «A las diez empiezan los chivatazos. Me escribe un número que no tengo guardado.»
    esc('es_chivato', F('a', 43.4), ana('es_chivato', 'es_chivato_b', capa='es_chivato'), zoom=1.05, cambios=[ch(H('número'), 'es_chivato_b')],
        rotulos=[R(H('diez'), '22:00', 300, 'negro', 150), R(H('chivatazos'), 'CHiVATAZOS', 1700, 'rojo', 120)]),
    # «Soy el cuñado de Maricarmen. Va por el tercer canapé.» (el cuñado)
    esc('br_cunado', H('soy'), {'CUNADO': {'br_cunado': 'br_cunado', 'br_cunado_b': 'br_cunado'}}, zoom=1.05, cambios=[ch(H('tercer'), 'br_cunado_b')],
        rotulos=[R(H('tercer'), '3er CANAPÉ', 1700, 'rojo', 130)]),
    # «Así que mando un mensaje a todos. Es Nochebuena. Comed lo que os apetezca y disfrutad.»
    esc('es_mensaje', H('así'), ana('es_mensaje', 'es_mensaje_b', capa='es_mensaje'), zoom=1.05, cambios=[ch(H('comed'), 'es_mensaje_b')],
        rotulos=[R(H('disfrutad'), 'DiSFRUTAD', 1700, 'verde', 140)]),
    # «Silencio.»
    esc('br_silencio', H('silencio'), zoom=1.05, alterna=alt(['br_silencio', 'br_silencio_b'], 0.25)),
    # «Apago el móvil. Por fin.»
    esc('es_apaga', H('apago'), ana('es_apaga', capa='es_apaga'), zoom=1.05, cambios=[ch(H('por'), 'es_apaga_b')]),
    # «Cojo un trozo de turrón, abro la boca y se calla la mesa.»
    esc('es_turron', H('cojo'), zoom=1.05),
    # «Mi madre, mi tía, mis primos, todos mirándome.»
    esc('es_mirada', F('mi', 61.0), zoom=1.55, cy=0.47, cambios=[ch(H('todos'), 'es_mirada_b')]),
    # «Y dice mi tía: ¿Pero tú eso lo puedes comer?»
    esc('es_tia', F('y', 64.0), {'TIA': {'es_tia': 'es_tia'}}, zoom=1.05),
    # remate: Ana con el turrón, mirando a cámara
    esc('es_final', PAL[-1]['fin'] + 0.25, zoom=1.05, cambios=[ch(PAL[-1]['fin'] + 1.2, 'es_final_b')]),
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
GOLPES = [(F('la', 6.0), 1.45, 0.5, 0.42), (H('misma'), 1.35, 0.5, 0.5), (H('comed'), 1.3, 0.5, 0.36), (H('calla'), 1.35, 0.5, 0.33), (H('pero'), 1.3, 0.45, 0.42)]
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
for i, p in enumerate(P):
    if p.get('golpe'):
        EF.append([p['t0'] - 0.08, 'whoosh' if i % 2 else 'whoosh2', -20])
EF += [[H('vibra'), 'buzz', -14], [H('una'), 'notificacion', -16], [H('puedo'), 'bip', -18],
       [H('autorizamos'), 'sello', -12], [H('tranquila'), 'tecleo_movil', -18], [H('otra'), 'notificacion', -16],
       [H('nueve'), 'notificacion', -16], [H('seis'), 'buzz', -16], [H('retransmitiéndome'), 'notificacion', -18],
       [H('frente'), 'flash', -14], [H('perfil'), 'flash', -14], [H('moneda'), 'monedas', -16], [H('calcule'), 'clic', -16],
       [H('dedo'), 'camara', -16], [H('mantel') + 0.2, 'trombon', -20, 1.0], [H('ana'), 'audio', -18],
       [H('dos'), 'mordisco', -14], [H('querer') + 0.2, 'silbido', -20, 1.2], [H('nada'), 'suspiro', -18],
       [H('escribe'), 'notificacion', -14], [H('tercer'), 'sorpresa', -18, 1.0], [H('mensaje'), 'tecleo_movil', -18],
       [H('disfrutad') + 0.3, 'campanilla', -18], [H('silencio'), 'grillos', -16, 0.9], [H('apago'), 'clic', -14],
       [H('cojo'), 'cubiertos', -20], [H('calla') + 0.1, 'murmullo', -22, 0.4], [PAL[-1]['fin'] + 0.3, 'tintineo', -22]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/de.json', 'audio': 'voz/de.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2, 'colores': {'GAMBA': [255, 170, 120], 'MANTEL': [200, 160, 255], 'POLVORON': [120, 220, 255], 'CUNADO': [255, 222, 90], 'TIA': [255, 130, 200]}, 'cambiar': {}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for i, p in enumerate(P):
    fin_ = P[i + 1]['t0'] if i + 1 < len(P) else FIN
    print(round(p['t0'], 2), round(fin_ - p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'), 'GOLPE' if p.get('golpe') else '')
