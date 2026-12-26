"""Plan del sketch vertical «Colaboradores» (fisioterapia) (Chico rosa + la entrevistadora de recursos humanos, sentados en la sala de
reuniones). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4. Todos los tiempos salen de la voz
(L[i] = inicio de la frase i; T = n-ésima aparición de una palabra; Tt = primera desde un instante)."""
import json, os
I = 'img/'
VOZ = json.load(open('voz/fi.json'))
L = [f['inicio'] for f in VOZ['frases']]
FN = [f['fin'] for f in VOZ['frases']]
PAL = VOZ['palabras']
lim = lambda x: x.strip('¿?¡!.,;:…«»"').lower()


def T(palabra, n=0):
    return [p['inicio'] for p in PAL if lim(p['texto']) == lim(palabra)][n]


def Tt(palabra, desde):
    return [p['inicio'] for p in PAL if lim(p['texto']) == lim(palabra) and p['inicio'] >= desde][0]


C = I + 'cv_'
VIVAS = {'ENTREVISTADORA': {'habla': [], 'escucha': [], 'parpadeo': C + 'e_parp.png'},
         'ROSA': {'habla': [], 'escucha': [], 'parpadeo': C + 'r_parp.png'}}


def G(t0, t1, quien, n):
    return {'t0': t0, 't1': t1, 'quien': quien, 'img': C + n + '.png'}


def charla(t0, gestos=(), **k):
    d = {'t0': t0, 'fondo': I + 'es_charla.jpg', 'zoom': 1.15, 'cx': 0.5, 'cy': 0.56,
         'hablan': {'ROSA': {I + 'es_charla.jpg': [C + 'rboca.png']}, 'ENTREVISTADORA': {I + 'es_charla.jpg': [C + 'eboca.png']}},
         'vivas': VIVAS, 'gestos': list(gestos)}
    d.update(k)
    return d


def esc(n, t0, hablan=None, **k):
    d = {'t0': t0, 'fondo': I + n + '.jpg', 'zoom': 1.02, 'cx': 0.5, 'cy': 0.5, 'bocas': {}, 'habla': bool(hablan)}
    if hablan:
        d['hablan'] = {q: {I + x + '.jpg': [I + cp + '_boca.png'] for x, cp in m.items()} for q, m in hablan.items()}
    d.update(k)
    return d


def ch(t, n): return {'t': t, 'fondo': I + n + '.jpg'}
def alt(a, b_, cada, hasta=999): return {'imgs': [I + a + '.jpg', I + b_ + '.jpg'], 'cada': cada, 'hasta': hasta}


c = 0.08
E, R = 'ENTREVISTADORA', 'ROSA'
def R_(t0, txt, y=300, color='negro', tam=150, t1=None):
    d = {'t0': t0 - 0.08, 'vel': 0.02, 'texto': txt, 'x': 540, 'y': y, 'color': color, 'tam': tam, 'centro': True, 'fijo': True, 'caja': True}
    if t1: d['t1'] = t1
    return d


TT = lambda p, i: Tt(p, L[i]) - c
P = [
    charla(0, [G(0, L[1] - c, R, 'r_palmas'),                                      # «Venía por la oferta de fisioterapeuta.»
               G(L[1] - c, TT('colaboradores', 1), E, 'e_presenta'),               # «Aquí todos los fisios son…»
               G(TT('colaboradores', 1), L[2] - c, E, 'e_comillas')]),             # «…colaboradores»
    esc('es_pp_b', L[2] - c, {R: {'es_pp_b': 'es_pp'}}),                            # «¿Colaboradores?»
    charla(L[3] - c, [G(L[3] - c, TT('te', 3), E, 'e_dedo'),                        # «Autónomos.»
                      G(TT('te', 3), TT('a', 3), E, 'e_carpeta')]),                 # «Te das de alta…»
    esc('br_factura', TT('a', 3), cambios=[ch(TT('sesiones', 3), 'br_factura_b')]),  # «…y a final de mes nos facturas las sesiones»
    charla(L[4] - c, [G(L[4] - c, TT('y', 4), R, 'r_asiente'),                      # «Ah.»
                      G(TT('y', 4), L[5] - c, R, 'r_dedo')]),                       # «¿Y cuánto se paga la sesión?»
    esc('es_pp', L[5] - c, {R: {'es_pp': 'es_pp'}},                                 # «Doce euros.» él, sin pestañear
        rotulos=[R_(TT('doce', 5) + 0.1, '12 €', 1650, 'rojo', 190, L[6] - c)]),    # y «¿Y al paciente cuánto le cobráis?»
    esc('br_billete', L[7] - c, cambios=[ch(TT('camilla', 7), 'br_billete_b')],      # «Cincuenta.» → «Pero ahí van…»: le queda una tira
        rotulos=[R_(L[7], '50 €', 300, 'verde', 190, TT('camilla', 7))]),
    charla(L[8] - c, [G(L[8] - c, TT('y', 8), R, 'r_cruzado'),                      # «Ya.»
                      G(TT('y', 8), L[9] - c, R, 'r_dedo')]),                       # «¿Y el horario?»
    esc('br_reloj', L[9] - c, cambios=[ch(T('nueve', 1) - c, 'br_reloj_b')]),        # «De nueve a nueve»: de la mañana a la noche
    charla(L[10] - c, [G(L[10] - c, L[11] - c, R, 'r_barbilla'),                 # «¿Y si un paciente cancela?»
                          G(L[11] - c, TT('pero', 11), E, 'e_hombros')]),           # «Esa sesión no se factura.»
    esc('br_espera', TT('pero', 11), cambios=[ch(TT('alguno', 11), 'br_espera_b')]),  # «Pero te quedas, por si entra alguno.»
    charla(L[12] - c, [G(L[12] - c, L[13] - c, R, 'r_dedo'),                        # «¿Y la cuota de autónomos?»
                       G(L[13] - c, TT('aquí', 13), E, 'e_palma')]),                # «Eso ya lo gestionas tú.»
    esc('br_jefe', TT('aquí', 13), cambios=[ch(TT('jefe', 13) + 0.3, 'br_jefe_b')]),  # «Aquí cada uno es su propio jefe.»
    charla(FN[13] + 0.2, [G(FN[13] + 0.2, L[15] - c, R, 'r_barbilla'),              # (pausa) «¿Y puedo atender pacientes por mi cuenta?»
                          G(L[15] - c, TT('esos', 15), E, 'e_presenta'),            # «Claro que sí.»
                          G(TT('esos', 15), FN[15] + 2.6, E, 'e_juntas'),           # «Esos te llevarías quince euros.», tan contenta
                          G(FN[15] + 0.35, FN[15] + 2.6, R, 'r_camara')]),         # él mira a cámara
]
FIN = FN[-1] + 2.6
EF = [[L[2] - 0.12, 'whoosh', -18], [TT('a', 3) - 0.05, 'whoosh2', -18], [TT('a', 3) + 0.1, 'teclado', -14, 1.6],
      [L[5] - 0.12, 'whoosh', -18], [L[7] - 0.12, 'whoosh2', -18], [TT('camilla', 7) + 0.05, 'buzz', -18, 0.5],
      [L[9] - 0.12, 'whoosh', -18], [L[9], 'tictac', -14, 1.4], [L[10] - 0.12, 'whoosh2', -18],
      [TT('pero', 11) - 0.12, 'whoosh', -18], [TT('alguno', 11), 'tictac', -16, 1.2], [L[12] - 0.12, 'whoosh2', -18],
      [TT('aquí', 13) - 0.12, 'whoosh', -18], [TT('jefe', 13) + 0.3, 'suspiro', -20, 0.8], [FN[13] + 0.08, 'whoosh2', -18],
      [FN[15] + 0.35, 'sting', -16]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/fi.json', 'audio': 'voz/fi.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 250, 'tam': 88, 'max': 3, 'contorno': 14, 'mayusculas': True, 'cola': 0.15,
                          'colores': {'ROSA': [255, 100, 205], 'ENTREVISTADORA': [255, 226, 40]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for i, p in enumerate(P):
    fin = P[i + 1]['t0'] if i + 1 < len(P) else FIN
    print(round(p['t0'], 2), round(fin - p['t0'], 2), os.path.basename(p['fondo']))
