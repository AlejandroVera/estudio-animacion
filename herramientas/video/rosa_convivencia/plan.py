"""Plan del vídeo vertical «Propuesta de convivencia» (Chico rosa). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/cv.json'))['palabras']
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
    # «Mi novio me ha pedido que me vaya a vivir con él. Y me lo ha pedido en un PDF.»
    esc('es_portatil', 0, yo('es_portatil', 'es_portatil_b', 'es_portatil_d', 'es_portatil_e', capa='es_portatil'), zoom=1.1, cy=0.5,
        cambios=[ch(H('que'), 'es_portatil_e'), ch(H('y'), 'es_portatil_d'), ch(H('en'), 'es_portatil_c'), ch(T('pdf') + 0.35, 'es_portatil_b')]),
    # «Se titula «Propuesta de convivencia». Tres páginas.»
    esc('br_pdf', H('se'), zoom=1.05, cy=0.45, rotulos=[R(H('propuesta'), 'PROPUESTA DE CONVIVENCIA', 330, 'negro', 72), R(H('tres'), '3 PÁGINAS', 1650, 'rojo', 110)]),
    # «En la primera viene lo bonito: despertarnos juntos, el gato, los domingos sin prisa.»
    esc('br_bonito', Tt('en', T('páginas')) - c, zoom=1.05, cy=0.5, alterna=alt(['br_bonito', 'br_bonito_b'], 0.9), rotulos=[R(H('primera'), 'PÁGINA 1', 300, 'negro', 110)]),
    # «En la segunda, la mitad de su hipoteca. La mitad de la comunidad. Y los suministros a partes iguales, en una tabla de colores.»
    esc('br_tabla', Tt('en', T('prisa')) - c, zoom=1.05, cy=0.48, rotulos=[R(H('segunda'), 'PÁGINA 2', 300, 'negro', 110, H('mitad')),
        R(H('mitad'), '½ HIPOTECA', 300, 'rojo', 110, H('mitad', 1)), R(H('mitad', 1), '½ COMUNIDAD', 300, 'rojo', 110, H('suministros')),
        R(H('suministros'), '½ LUZ, AGUA, GAS', 300, 'rojo', 90)]),
    # «Que vale, la luz la enciendo yo también.»
    esc('es_luz', Tt('que', T('colores')) - c, yo('es_luz', 'es_luz_b', capa='es_luz'), zoom=1.12, cy=0.42, cambios=[ch(H('enciendo'), 'es_luz_b')]),
    # «Pero la hipoteca es de un piso que firmó él solo hace cuatro años.»
    esc('br_firma', H('pero'), zoom=1.05, cy=0.48, rotulos=[R(H('cuatro'), 'HACE 4 AÑOS', 300, 'negro', 110)]),
    # «Así que pido opiniones. Le pregunto a mi madre y me dice que debería comprarme yo mi propia casa. ¿Me ayudarías con la entrada? Mejor acepta la propuesta de tu novio.»
    esc('es_madre', H('así'), {'ROSA': {'es_madre': 'es_madre', 'es_madre_b': 'es_madre'}, 'MADRE': {'es_madre': 'es_madre_w', 'es_madre_b': 'es_madre_w'}},
        zoom=1.08, cy=0.5, cambios=[ch(H('me', 4) if False else Tt('me', T('casa')) - c, 'es_madre_b'), ch(H('mejor'), 'es_madre')]),
    # «Mi compañera de curro deja de teclear, se quita las gafas y me dice: Ese chico... Y se vuelve a poner las gafas, como en las películas.»
    esc('es_curro', Tt('mi', T('novio', 1)) - c, {'ROSA': {'es_curro': 'es_curro'}, 'COMPI': {'es_curro': 'es_curro_w'}}, zoom=1.08, cy=0.48,
        cambios=[ch(Tt('y', T('baño')) - c, 'es_curro_b')]),
    # «...que no le pida turno para el baño.» (gag)
    esc('br_turno', H('turno'), zoom=1.05, cy=0.5, alterna=alt(['br_turno', 'br_turno_b'], 0.5), hasta=None) if False else
    esc('br_turno', H('turno'), zoom=1.05, cy=0.5, alterna=alt(['br_turno', 'br_turno_b'], 0.5)),
    esc('es_curro_b', Tt('y', T('baño')) - c, zoom=1.15, cy=0.45),
    # «Mi peluquera... dice que gastos sí, hipoteca no. Y que si quiere ayuda con la hipoteca, que me ponga en las escrituras.»
    esc('es_peluca', H('peluquera') - 0.25, zoom=1.08, cy=0.48, rotulos=[R(H('gastos'), 'GASTOS: SÍ', 1550, 'verde', 110, H('escrituras')),
        R(H('hipoteca', 2), 'HIPOTECA: NO', 1700, 'rojo', 110, H('escrituras')), R(H('escrituras'), 'O EN LAS ESCRITURAS', 1620, 'negro', 85)]),
    # «Y mi primo, que trabaja en un banco, me hace las cuentas en una servilleta:»
    esc('es_primo', H('primo') - 0.25, yo('es_primo', 'es_primo_b', capa='es_primo'), zoom=1.08, cy=0.48),
    # «en veinte años le habré pagado medio piso y tendré cero pisos.»
    esc('br_servilleta', H('veinte'), zoom=1.05, cy=0.5, rotulos=[R(H('medio'), '½ PISO (PARA ÉL)', 300, 'negro', 90, H('cero')),
        R(H('cero'), '0 PISOS (PARA MÍ)', 300, 'rojo', 90)]),
    # «No sé qué hacer ni qué es lo correcto. ¿Tú qué piensas? Ayúdame a decidirme en comentarios.»
    esc('es_duda', H('no', 4) if False else Tt('no', T('pisos')) - c, yo('es_duda', 'es_duda_b', 'es_duda_c', capa='es_duda'), zoom=1.1, cy=0.42,
        cambios=[ch(H('qué', 2) if False else Tt('es', T('hacer')) - c, 'es_duda_c'), ch(H('tú'), 'es_duda'), ch(H('ayúdame'), 'es_duda_b')]),
    # «Mientras tanto, sigo en mi piso de alquiler pagándole la hipoteca a mi casero.»
    esc('br_casero', H('mientras'), yo('br_casero', 'br_casero_b', capa='br_casero'), zoom=1.08, cy=0.5, cambios=[ch(H('pagándole'), 'br_casero_b')]),
]

GOLPES = [(H('pedido', 1), 1.45, 0.5, 0.33), (H('comunidad'), 1.3, 0.5, 0.45), (H('solo'), 1.4, 0.35, 0.4), (H('escrituras'), 1.4, 0.5, 0.4),
          (H('casero'), 1.25, 0.52, 0.42)]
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
EF += [[T('pdf') - 0.1, 'notificacion', -14], [T('tabla') - 0.1, 'teclado', -16, 1.5], [T('luz') - 0.05, 'ding', -14],
       [T('firmó') - 0.05, 'boli', -12], [T('entrada') + 0.4, 'trombon', -16, 1.5], [T('teclear') - 0.3, 'teclado', -16, 1.5],
       [T('baño') - 0.05, 'sting', -14], [T('servilleta') - 0.1, 'boli', -12], [T('cero') - 0.05, 'trombon', -16, 1.5],
       [T('casero') - 0.2, 'monedas', -12]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/cv.json', 'audio': 'voz/cv.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2,
                          'colores': {'MADRE': [255, 226, 40], 'COMPI': [120, 200, 255]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for p in P:
    print(round(p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'))
