"""Plan del vídeo vertical «Elecciones» (Chico rosa). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
Todos los tiempos salen de la voz (T = n-ésima aparición, Tt = primera desde un instante). Escribe efectos/efectos.json."""
import copy, json, os
I = 'img/'
PAL = json.load(open('voz/re.json'))['palabras']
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


def rosa(*dibs, capa=None):
    return {'ROSA': {x: capa or dibs[0] for x in dibs}}


def ch(t, n): return {'t': t, 'fondo': I + n + '.jpg'}


def alt(imgs, cada, desde=0, hasta=999):
    return {'imgs': [I + x + '.jpg' for x in imgs], 'cada': cada, 'desde': desde, 'hasta': hasta}


def R(t0, txt, y, col='negro', tam=120, t1=None, x=540):
    d = {'t0': t0, 'texto': txt, 'x': x, 'y': y, 'color': col, 'tam': tam, 'centro': True, 'fijo': True, 'caja': True}
    if t1:
        d['t1'] = t1
    return d


P = [
    # «Hoy ha sonado el despertador y, por primera vez en cuarenta y dos años, no he pedido cinco minutos más.»
    esc('es_despierta', 0, rosa('es_despierta', 'es_despierta_b'), alterna=alt(['es_despierta', 'es_despierta_b'], 0.25)),
    esc('es_despierta', T('primera') - c, rosa('es_despierta', 'es_despierta_b'), zoom=1.45, cx=0.42, cy=0.42,
        alterna=alt(['es_despierta', 'es_despierta_b'], 0.4), rotulos=[R(T('cuarenta') - b, '42 AÑOS', 1640, 'rojo', 150)]),
    # «Me he levantado de un salto y he dicho: «¡Arriba, que hay que levantar España!»»
    esc('es_arriba', T('me') - c, rosa('es_arriba', 'es_arriba_b', 'es_arriba_c', capa='es_arriba'),
        cambios=[ch(T('arriba') - c, 'es_arriba_b'), ch(T('levantar') - c, 'es_arriba_c')]),
    # «Han sido las elecciones y ya se nota el cambio. Lo noto en el aire.»: en la cocina, olfateando como un sabueso
    esc('es_cocina', T('han') - c, {'ROSA': {'es_cocina': 'es_cocina', 'es_cocina_b': 'es_cocina'}}, zoom=1.3, cy=0.36,
        cambios=[ch(T('elecciones') - c, 'es_cocina_b'), ch(T('noto') - c, 'es_cocina')],
        rotulos=[R(T('cambio') - b, 'EL CAMBIO', 1600, 'azul', 140)]),
    # «Abro la ventana y el aire huele igual, pero con otro espíritu.»: un cambio en cada golpe de la frase
    esc('es_ventana', T('abro') - c, {'ROSA': {'es_ventana': 'es_ventana', 'es_ventana_b': 'es_ventana_b', 'es_ventana_c': 'es_ventana_c'}},
        zoom=1.1, cy=0.42, cambios=[ch(T('igual') - c, 'es_ventana_b'), ch(T('espíritu') - c, 'es_ventana_c')]),
    # «Bajo a la calle y me cruzo con el vecino del quinto. Me dice: «Buenos días».»
    esc('br_vecino', T('bajo') - c, rosa('br_vecino'), cambios=[ch(T('buenos') - c, 'br_vecino_b')],
        rotulos=[R(T('quinto') - b, '5.º', 300, 'negro', 150, T('buenos') - 0.05)]),
    # «A mí. En cuatro años no me había saludado nunca. Esto es un país nuevo.»
    esc('es_emocion', T('a', 3) if False else Tt('a', T('días')) - c, rosa('es_emocion', 'es_emocion_b', capa='es_emocion'),
        zoom=1.1, cy=0.4, alterna=alt(['es_emocion', 'es_emocion_b'], 0.7),
        rotulos=[R(T('país') - b, 'UN PAÍS NUEVO', 1680, 'verde', 120)]),
    # «Luego me entero de que se lo dijo al del perro, que iba detrás.»
    esc('br_perro', T('luego') - c, rosa('br_perro'), cambios=[ch(T('perro') - c, 'br_perro_b')]),
    # «En la panadería, la barra a un euro con diez. Igual que ayer.»
    esc('br_panaderia', T('panadería') - 0.3, rosa('br_panaderia', 'br_panaderia_c', capa='br_panaderia'),
        cambios=[ch(T('precio') - c, 'br_panaderia_b'), ch(T('medidas') - 0.5, 'br_panaderia_c')],
        rotulos=[R(T('euro') - b, '1,10 €', 300, 'rojo', 170, T('precio') - 0.05)]),
    # «En la oficina, me convocan a una reunión.»
    esc('es_oficina', T('oficina') - c, rosa('es_oficina', 'es_oficina_b', capa='es_oficina'),
        cambios=[ch(T('convocan') - c, 'es_oficina_b')]),
    # «Y yo pienso: ya está, me van a subir el sueldo. Que ahora todo es posible.»
    esc('es_sueldo', Tt('y', T('reunión')) - c, rosa('es_sueldo', 'es_sueldo_b', capa='es_sueldo'),
        alterna=alt(['es_sueldo', 'es_sueldo_b'], 0.55)),
    # «Era para cambiar la contraseña del ordenador. Cada noventa días, como siempre.»
    esc('br_contrasena', T('era') - c, rosa('br_contrasena'), cambios=[ch(T('siempre') - c, 'br_contrasena_b')],
        rotulos=[R(T('noventa') - b, 'CADA 90 DÍAS', 1650, 'negro', 120)]),
    # «Pero ahora la cambio con otra actitud. Mayúscula, número y esperanza.»
    esc('es_teclea', Tt('pero', T('siempre')) - c, rosa('es_teclea', 'es_teclea_b', capa='es_teclea'),
        alterna=alt(['es_teclea', 'es_teclea_b'], 0.3),
        rotulos=[R(T('mayúscula') - b, 'MAYÚSCULA', 1450, 'negro', 110), R(T('número') - b, 'NÚMERO', 1580, 'negro', 110),
                 R(T('esperanza') - b, 'Y ESPERANZA', 1710, 'rojo', 120)]),
    # «Así que esta noche me acuesto tranquilo. Ha cambiado todo para que yo siga exactamente igual. Pero con ilusión.»
    esc('es_noche', T('así') - c, {'ROSA': {'es_noche': 'es_noche', 'es_noche_b': 'es_noche_b'}}, cambios=[ch(T('ilusión') - c, 'es_noche_b')]),
    esc('es_noche', T('exactamente') - c, {'ROSA': {'es_noche': 'es_noche', 'es_noche_b': 'es_noche_b'}}, zoom=1.4, cy=0.42,
        cambios=[ch(T('ilusión') - c, 'es_noche_b')]),
]
GOLPES = [(T('más') - c, 1.6, 0.4, 0.45), (T('españa') - c, 1.4, 0.5, 0.3), (T('nunca') - c, 1.35, 0.5, 0.35),
          (T('detrás') - c, 1.5, 0.45, 0.45), (T('posible') - c, 1.3, 0.5, 0.4), (T('ordenador') - c, 1.5, 0.5, 0.64)]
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
EF += [[0.0, 'despertador', -12, 2.0], [T('arriba') - 0.1, 'heroico', -12], [T('abro') - 0.1, 'ventana', -14],
       [T('espíritu') - 0.1, 'magia', -12], [T('perro'), 'perro', -12], [T('detrás') + 0.1, 'suspiro', -12],
       [T('congelado') - 0.05, 'hielo', -11], [T('medidas') - 0.4, 'metro', -11], [T('sueldo'), 'monedas', -14, 1.2],
       [T('siempre') + 0.1, 'grillos', -16, 1.0], [Tt('pero', T('siempre')), 'teclado', -14, 3.0], [T('ilusión'), 'campanilla', -12]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/re.json', 'audio': 'voz/re.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2,
                          'colores': {'ROSA': [255, 100, 205], 'VECINO': [150, 240, 150]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for p in P:
    print(round(p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'))
