"""Plan del vídeo vertical «Ocho cosas» (nutri y el paciente del pollo). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/oc.json'))['palabras']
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
ARR, ABA = 330, 1700
P = [
    # «Tu cuerpo necesita ocho cosas cada día y tú solo cuentas una.»
    esc('es_plato', 0, A('es_plato', 'es_plato_b'), zoom=1.05, cambios=[ch(H('una'), 'es_plato_b')],
        rotulos=[R(H('ocho'), '8 COSAS', ABA, 'verde', 150, t1=H('una') - 0.02), R(H('una'), 'SOLO 1', ABA, 'rojo', 150)]),
    # «La proteína.»
    esc('br_batido', H('la'), zoom=1.08, cy=0.45, alterna=alt(['br_batido', 'br_batido_b'], 0.4), rotulos=[R(H('proteína'), 'PROTEÍNA', ARR, 'rojo', 140)]),
    # «Lo sé porque soy nutricionista»
    esc('es_cuatro0', H('lo'), {'ANA': {'es_cuatro0': 'es_cuatro0', 'es_contar': 'es_contar'}}, zoom=1.05, cambios=[ch(H('nutricionista'), 'es_contar')]),
    # «y nadie me pregunta por las otras siete.»
    esc('br_espera', H('y', 1), zoom=1.05, cy=0.55, rotulos=[R(H('otras'), 'LAS OTRAS 7', ABA, 'negro', 120)]),
    # «Ayer un paciente me enseña una foto de su comida.»
    esc('es_consulta', H('ayer'), {'ANA': {'es_consulta': 'es_consulta', 'es_foto': 'es_foto'}}, zoom=1.12, cy=0.55, cambios=[ch(H('enseña'), 'es_foto')]),
    # «Pechuga de pollo. Sola.»
    esc('br_plato', H('pechuga'), zoom=1.0, rotulos=[R(H('pechuga'), 'PECHUGA', ABA, 'negro', 140, t1=H('sola') - 0.02), R(H('sola'), 'SOLA', ABA, 'rojo', 170)]),
    # «En un plato enorme.»
    esc('br_enorme', H('en'), zoom=1.05, cy=0.55, cambios=[ch(H('enorme'), 'br_enorme_b')]),
    # «Y me dice: ¿voy bien?»
    esc('pp_voy', H('y', 2), pac('pp_voy', 'pp_flex', capa='pp_voy'), zoom=1.0, cambios=[ch(H('bien'), 'pp_flex')]),
    # «Pues vamos a contar.»
    esc('es_contar', H('pues'), A('es_contar', 'es_contar_b'), zoom=1.05, cambios=[ch(H('contar'), 'es_contar_b')]),
    # «Proteína, para reparar el músculo.»
    esc('br_musculo', H('proteína', 1), zoom=1.02, alterna=alt(['br_musculo', 'br_musculo_b'], 0.35),
        rotulos=[R(H('proteína', 1), '1. PROTEÍNA', ARR, 'verde', 120)]),
    # «Esa la tienes.»
    esc('pp_flex', H('esa'), pac('pp_flex', capa='pp_voy'), zoom=1.0, rotulos=[R(H('tienes'), 'SÍ', ABA, 'verde', 190)]),
    # «Esa la tienes para ti y para el vecino.»
    esc('br_vecino', H('esa', 1), zoom=1.05, cambios=[ch(H('vecino'), 'br_vecino_b')]),
    # «Carbohidratos, que es con lo que funciona el cerebro. No hay.»
    esc('br_cerebro', H('carbohidratos'), zoom=1.05, cambios=[ch(H('no'), 'br_cerebro_b')],
        rotulos=[R(H('carbohidratos'), '2. CARBOHiDRATOS', ARR, 'negro', 90, t1=H('no') - 0.02), R(H('no'), 'NO', ARR, 'rojo', 190)]),
    # «Los quitó en marzo.»
    esc('br_marzo', H('los'), zoom=1.05),
    # «Grasa, para las hormonas. Tampoco.»
    esc('br_aceite', H('grasa'), zoom=1.08, cy=0.55,
        rotulos=[R(H('grasa'), '3. GRASA', ARR, 'negro', 130, t1=H('tampoco') - 0.02), dict(R(H('tampoco'), 'NO', ARR, 'rojo', 190), sigue=True)]),
    # «Un chorrito de aceite, le digo,»
    esc('es_aceite', H('un', 2), A('es_aceite'), zoom=1.12, cy=0.55),
    # «que es aceite, no veneno.»
    esc('br_aceite_b', Hd('que', 'digo'), zoom=1.08, cy=0.55, rotulos=[dict(R(Hd('aceite', 'digo'), 'ACEiTE, NO VENENO', ARR, 'rojo', 85), sigue=True)]),
    # «Fibra, para el intestino.»
    esc('br_intestino', H('fibra'), zoom=1.05, alterna=alt(['br_intestino', 'br_intestino_b'], 0.35), rotulos=[R(H('fibra'), '4. FiBRA', ARR, 'negro', 140)]),
    # «Le pregunto qué tal va al baño y me cambia de tema.»
    esc('es_consulta', H('le', 1), {'ANA': {'es_consulta': 'es_consulta', 'es_bano': 'es_bano'}}, zoom=1.12, cy=0.55, cambios=[ch(H('cambia'), 'es_bano')], rotulos=[dict(R(H('cambia'), 'NO', ARR, 'rojo', 190), sigue=True)]),
    # «Calcio, para los huesos. Y vitamina D, para que el calcio sirva de algo.»
    esc('br_huesos', H('calcio'), zoom=1.05, cambios=[ch(H('vitamina'), 'br_huesos_b')],
        rotulos=[R(H('calcio'), '5. CALCiO', ARR, 'negro', 130, t1=H('vitamina') - 0.02), R(H('vitamina'), '6. ViTAMiNA D', ARR, 'negro', 110)]),
    # «Esa te la da el sol, gratis, y ni así.»
    esc('br_sol', Hd('esa', 'algo'), zoom=1.05, cambios=[ch(H('ni'), 'br_sol_b')], rotulos=[R(H('gratis'), 'GRATiS', ABA, 'verde', 150, t1=H('ni') - 0.02), dict(R(H('ni'), 'NO', ABA, 'rojo', 190), sigue=True)]),
    # «Hierro, para llevar el oxígeno en la sangre. Y vitamina C, para absorber el hierro.»
    esc('br_sangre', H('hierro'), zoom=1.05, cambios=[ch(H('vitamina', 1), 'br_sangre_b')],
        rotulos=[R(H('hierro'), '7. HiERRO', ARR, 'negro', 130, t1=H('vitamina', 1) - 0.02), R(H('vitamina', 1), '8. ViTAMiNA C', ARR, 'negro', 110)]),
    # «O sea, unas lentejas y una naranja.»
    esc('es_lentejas', H('o'), A('es_lentejas'), zoom=1.05),
    # «Lo que te ponía tu madre y tú protestabas.»
    esc('br_madre', H('lo', 2), zoom=1.05, cambios=[ch(H('protestabas'), 'br_madre_b')]),
    # «Total, una de ocho.»
    esc('es_plato_b', H('total'), A('es_plato_b', capa='es_plato'), zoom=1.05, rotulos=[R(H('una', 3), '1 DE 8', ABA, 'rojo', 170)]),
    # «En el colegio con eso repetías.»
    esc('br_colegio', Tt('en', T('ocho', 1)) - c, zoom=1.05, cambios=[ch(H('repetías'), 'br_colegio_b')], rotulos=[dict(R(H('colegio'), 'REPiTES', ARR, 'rojo', 150), sigue=True)]),
    # «Y no hace falta un máster.»
    esc('es_master', Hd('y', 'repetías'), A('es_master'), zoom=1.05),
    # «Cereal, legumbre, verdura y un yogur.»
    esc('es_cuatro0', H('cereal'), A('es_cuatro0', 'es_cuatro_1', 'es_cuatro_2', 'es_cuatro_3', 'es_cuatro', capa='es_cuatro0'), zoom=1.05,
        cambios=[ch(H('cereal') + 0.05, 'es_cuatro_1'), ch(H('legumbre'), 'es_cuatro_2'), ch(H('verdura'), 'es_cuatro_3'), ch(H('yogur'), 'es_cuatro')]),
    # «Se lo apunto en un papel,»
    esc('es_papel', H('se'), {'ANA': {'es_papel': 'es_papel', 'es_papel_b': 'es_papel'}}, zoom=1.12, cy=0.55, cambios=[ch(H('papel'), 'es_papel_b')]),
    # «lo lee despacio y me pregunta:»
    esc('pp_lee', Hd('lo', 'papel'), zoom=1.0),
    # «vale, ¿y el pollo dónde va?»
    esc('pp_pollo', H('vale'), pac('pp_pollo'), zoom=1.0),
    # remate: Ana se lleva la mano a la cara
    esc('es_palma', PAL[-1]['fin'] + 0.35, zoom=1.05),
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
            if any(abs(o['y'] - r['y']) < 150 and o['t0'] < n['t1'] for o in sig.get('rotulos', [])):
                n['y'] = r['y'] + (180 if r['y'] < 960 else -200)
            sig.setdefault('rotulos', []).append(n)
GOLPES = [(H('otras'), 1.5, 0.5, 0.62), (H('sola'), 1.7, 0.5, 0.42), (H('gratis'), 1.6, 0.78, 0.2), (T('pregunta', 1) - c, 1.35, 0.5, 0.38)]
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
FIN = PAL[-1]['fin'] + 2.3
EF = []
vistos = set()
for i, p in enumerate(P):
    if p.get('golpe'):
        EF.append([p['t0'] - 0.08, 'whoosh' if i % 2 else 'whoosh2', -20])
EF += [[H('ocho'), 'magia', -18], [H('una'), 'plof', -16], [H('proteína'), 'brillo', -18], [H('nadie'), 'grillos', -16],
       [H('enseña'), 'notificacion', -16], [H('enorme'), 'plato', -16], [H('bien'), 'muelle', -18], [H('contar'), 'lapiz', -16],
       [H('reparar'), 'obra', -20], [H('vecino'), 'sorpresa', -18], [H('no'), 'desmayo', -18], [H('quitó'), 'basura', -16],
       [H('grasa'), 'tapa', -18], [H('veneno'), 'alarma', -20], [H('fibra'), 'cepillo', -18], [H('baño'), 'cisterna', -20],
       [H('cambia'), 'error', -18], [H('huesos'), 'sorber', -16], [H('vitamina'), 'campanita', -18], [H('ni'), 'puerta', -16],
       [H('hierro'), 'bocina', -18], [H('vitamina', 1), 'ding', -18], [H('lentejas'), 'cuchara', -16], [H('protestabas'), 'cubiertos', -18],
       [H('total'), 'error', -18], [H('repetías'), 'trombon', -18, 1.2], [H('máster'), 'whoosh', -16], [H('cereal') + 0.05, 'pop', -18],
       [H('legumbre'), 'tap', -16], [H('verdura'), 'clic', -16], [H('yogur'), 'campanilla', -18], [H('apunto'), 'boli', -16],
       [H('lee'), 'papel', -18], [PAL[-1]['fin'] + 0.4, 'golpe', -18]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/oc.json', 'audio': 'voz/oc.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'boca_max': 3, 'subtitulos': {'colores': {'PACIENTE': [255, 170, 60]}, 'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for i, p in enumerate(P):
    fin_ = P[i + 1]['t0'] if i + 1 < len(P) else FIN
    print(round(p['t0'], 2), round(fin_ - p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'), 'GOLPE' if p.get('golpe') else '')
