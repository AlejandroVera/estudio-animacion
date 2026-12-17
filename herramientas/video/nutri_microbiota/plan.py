"""Plan del vídeo vertical «Microbiota» (Ana Cardo y la paciente del polvo verde). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4.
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
    # «Hoy en consulta una paciente me saca del bolso un bote.»
    esc('es_bolso', 0, ana('es_bolso'), zoom=1.05, cambios=[ch(H('bote'), 'es_bolso_b')]),
    # «Polvo verde. Setenta y cinco ingredientes, ochenta y nueve euros al mes.»
    esc('br_bote', H('polvo'), zoom=1.05, alterna=alt(['br_bote', 'br_bote_b'], 0.4),
        rotulos=[R(H('setenta'), '75 iNGREDiENTES', 300, 'negro', 110), R(H('ochenta'), '89 €/MES', 1660, 'rojo', 170)]),
    # «Para la microbiota, me dice.»
    esc('es_pp_paciente', H('para'), pac('es_pp_paciente'), zoom=1.05, cambios=[ch(F('me', T('microbiota')), 'es_pp_paciente_b')]),
    # «Lo abro y huele a césped de campo de golf.»
    esc('es_huele', F('lo', 8.8), zoom=1.05, cambios=[ch(H('césped'), 'es_huele_b')]),
    # «Que igual es eso.»
    esc('br_golf', H('golf'), zoom=1.05, cambios=[ch(H('igual'), 'br_golf_b')]),
    # «Le cuento cosas… sin gastarse pasta en productos raros.»
    esc('es_explica', F('le', 12.5), ana('es_explica', 'es_explica_b', capa='es_explica'), zoom=1.05,
        cambios=[ch(H('raros'), 'es_explica_b')], rotulos=[R(H('gastarse'), 'SiN GASTAR PASTA', 1680, 'rojo', 110)]),
    # «Uno. Comer legumbres.»
    esc('es_uno', H('uno'), ana('es_uno', 'es_uno_b', capa='es_uno'), zoom=1.05, cambios=[ch(H('legumbres'), 'es_uno_b')],
        rotulos=[R(H('legumbres'), '1. LEGUMBRES', 1700, 'verde', 120)]),
    # «Un bote de garbanzos cocidos, ochenta céntimos.»
    esc('br_garbanzos', F('un', 19.5), zoom=1.05, cambios=[ch(H('garbanzos'), 'br_garbanzos_b')],
        rotulos=[R(H('ochenta', 1), '0,80 €', 300, 'rojo', 180)]),
    # «La fibra no la digieres tú, se la comen tus bacterias.»
    esc('br_bacterias', F('la', 22.4), zoom=1.05, alterna=alt(['br_bacterias', 'br_bacterias_b'], 0.35)),
    # «Tú abres la tapa y ellas hacen el resto.»
    esc('br_tapa', F('tú', 25.5), zoom=1.05, cambios=[ch(H('ellas'), 'br_tapa_b')]),
    # «Dos. Muchas verduras distintas.»
    esc('es_dos', H('dos'), ana('es_dos', 'es_dos_b', capa='es_dos'), zoom=1.05, cambios=[ch(H('distintas'), 'es_dos_b')],
        rotulos=[R(H('verduras'), '2. VERDURAS DiSTiNTAS', 1700, 'verde', 74)]),
    # «Los que comen más tipos de vegetales… bacterias más variadas.»
    esc('br_bacterias_var', F('los', 30.0), zoom=1.05, alterna=alt(['br_bacterias_var', 'br_bacterias_var_b'], 0.3),
        rotulos=[R(H('variadas'), 'MÁS VARiEDAD', 300, 'verde', 112)]),
    # «Tres. Yogur natural o kéfir.»
    esc('es_tres', H('tres'), ana('es_tres', 'es_tres_b', capa='es_tres'), zoom=1.05, cambios=[ch(H('kéfir'), 'es_tres_b')],
        rotulos=[R(H('yogur'), '3. YOGUR O KÉFiR', 1700, 'verde', 115)]),
    # «En Stanford tuvieron a gente diez semanas comiendo fermentados y les subió la variedad de bacterias.»
    esc('br_stanford', F('en', 36.4), zoom=1.05, cambios=[ch(H('subió'), 'br_stanford_b')],
        rotulos=[R(H('stanford'), 'STANFORD', 300, 'negro', 130), R(H('diez'), '10 SEMANAS', 450, 'rojo', 110)]),
    # «Sin polvos. Sin dibujito de vaca.»
    esc('es_vaca', F('sin', 41.5), ana('es_vaca', 'es_vaca_b', capa='es_vaca'), zoom=1.05, cambios=[ch(H('dibujito'), 'es_vaca_b')],
        rotulos=[R(H('polvos'), 'SiN POLVOS', 1600, 'rojo', 120), R(H('dibujito'), 'SiN VACA', 1740, 'rojo', 120)]),
    # «Cuatro. Pan y arroz integral en vez de blanco.»
    esc('es_cuatro', H('cuatro'), ana('es_cuatro', 'es_cuatro_b', capa='es_cuatro'), zoom=1.05, cambios=[ch(H('blanco'), 'es_cuatro_b')],
        rotulos=[R(H('integral'), '4. iNTEGRAL', 300, 'verde', 130)]),
    # «El efecto es modesto. Pero cuesta lo mismo.»
    esc('es_modesto', F('el', 46.5), ana('es_modesto', 'es_modesto_b', capa='es_modesto'), zoom=1.05, cambios=[ch(H('pero'), 'es_modesto_b')],
        rotulos=[R(H('mismo'), 'MiSMO PRECiO', 1700, 'verde', 120)]),
    # «Cinco. Moverse. Así de fácil.»
    esc('es_cinco', H('cinco', 1), ana('es_cinco', 'es_cinco_b', capa='es_cinco'), zoom=1.05, alterna=alt(['es_cinco', 'es_cinco_b'], 0.3),
        rotulos=[R(H('moverse'), '5. MOVERSE', 300, 'verde', 130)]),
    # «Se fue convencida.»
    esc('es_sale', F('se', 51.6), zoom=1.05, cambios=[ch(H('convencida') + 0.2, 'es_sale_b')]),
    # «A la semana me escribe.»
    esc('es_movil', F('a', 52.8), ana('es_movil'), zoom=1.05, cambios=[ch(H('escribe'), 'es_movil_b')]),
    # «Ha encontrado un kéfir premium con colágeno y cúrcuma.»
    esc('br_super', H('ha'), zoom=1.05, cambios=[ch(H('colágeno'), 'br_super_b')],
        rotulos=[R(H('premium'), 'PREMiUM', 300, 'negro', 150), R(H('colágeno'), '+COLÁGENO +CÚRCUMA', 1700, 'rojo', 72)]),
    # «Catorce euros el litro. El normal vale uno cincuenta.»
    esc('br_precios', H('catorce'), zoom=1.05,
        rotulos=[R(H('catorce'), '14 €/L', 1500, 'rojo', 150, x=310), R(F('uno', 59.0), '1,50 €', 1500, 'verde', 150, x=780)]),
    # «Bueno. Por lo menos ya es kéfir.»
    esc('es_final', H('bueno'), ana('es_final', 'es_final_b', capa='es_final'), zoom=1.05, cambios=[ch(H('kéfir', 2), 'es_final_b')]),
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
GOLPES = [(H('pasta'), 1.35, 0.62, 0.3), (H('cuesta'), 1.3, 0.5, 0.3), (H('premium') + 0.3, 1.3, 0.45, 0.3), (H('kéfir', 2) + 0.4, 1.3, 0.5, 0.33)]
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
# v4 («los efectos de sonido me resultan repetitivos»): nada de golpe de aire en cada corte ni pop en cada rótulo.
# Aire solo en los golpes de zoom; pop solo en las tres cifras grandes; cada sonido, una vez y con lo que se ve.
vistos = set()
for i, p in enumerate(P):
    if p.get('golpe'):
        EF.append([p['t0'] - 0.08, 'whoosh' if i % 2 else 'whoosh2', -20])
    for r in p.get('rotulos', []):
        if not p.get('golpe') and r['texto'] in ('89 €/MES', '0,80 €', '14 €/L') and r['texto'] not in vistos:
            vistos.add(r['texto']); EF.append([r['t0'], 'pop', -15])
EF += [[H('bote'), 'pop', -18], [H('polvo'), 'brillo', -18], [H('ochenta') + 0.1, 'monedas', -16],
       [H('abro'), 'papel', -18], [H('césped') + 0.1, 'olfato', -16], [H('golf'), 'golf', -14], [H('igual'), 'golf', -16],
       [H('raros') + 0.1, 'deslizar', -18], [H('garbanzos'), 'tarro', -16], [H('bacterias') - 0.6, 'mordisco', -18],
       [H('tapa'), 'tapa', -14], [H('ellas') + 0.3, 'vitores', -22], [H('distintas'), 'pop', -18], [H('variadas') - 0.8, 'fiesta', -20],
       [H('kéfir'), 'brindis', -18], [H('subió'), 'ding', -16], [H('dibujito') + 0.3, 'mu', -16], [H('blanco'), 'whoosh2', -16],
       [H('pero') + 0.1, 'clic', -18], [H('moverse'), 'pasos', -19], [H('convencida'), 'puerta', -18], [H('escribe'), 'notificacion', -14],
       [H('colágeno'), 'magia', -16], [H('catorce'), 'caja', -14], [H('kéfir', 2) + 0.4, 'trombon', -18, 1.2]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/de.json', 'audio': 'voz/de.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 230, 'tam': 80, 'max': 4, 'contorno': 14, 'mayusculas': True, 'cola': 0.2, 'colores': {'PACIENTE': [200, 160, 255]}, 'cambiar': {}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for i, p in enumerate(P):
    fin_ = P[i + 1]['t0'] if i + 1 < len(P) else FIN
    print(round(p['t0'], 2), round(fin_ - p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'), 'GOLPE' if p.get('golpe') else '')
