"""Plan del sketch vertical «El hijo del casero» (Chico rosa + Marta en el sofá del piso compartido; entra el hijo del
casero a cobrar). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4. Todos los tiempos salen de la
voz (L[i] = inicio de la frase i; T = n-ésima aparición de una palabra; Tt = primera desde un instante)."""
import json, os
I = 'img/'
VOZ = json.load(open('voz/pi.json'))
L = [f['inicio'] for f in VOZ['frases']]
FN = [f['fin'] for f in VOZ['frases']]
PAL = VOZ['palabras']
lim = lambda x: x.strip('¿?¡!.,;:…«»"').lower()


def T(palabra, n=0):
    return [p['inicio'] for p in PAL if lim(p['texto']) == lim(palabra)][n]


def Tt(palabra, desde):
    return [p['inicio'] for p in PAL if lim(p['texto']) == lim(palabra) and p['inicio'] >= desde][0]


C = I + 'cv_'
VIVAS = {'MARTA': {'habla': [], 'escucha': [], 'parpadeo': C + 'm_parp.png'},
         'ROSA': {'habla': [], 'escucha': [], 'parpadeo': C + 'r_parp.png'}}


def G(t0, t1, quien, n):
    return {'t0': t0, 't1': t1, 'quien': quien, 'img': C + n + '.png'}


def charla(t0, gestos=(), **k):
    d = {'t0': t0, 'fondo': I + 'es_charla.jpg', 'zoom': 1.25, 'cx': 0.5, 'cy': 0.58,
         'hablan': {'ROSA': {I + 'es_charla.jpg': [C + 'rboca.png']}, 'MARTA': {I + 'es_charla.jpg': [C + 'mboca.png']}},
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


c = 0.08
R, M, CH = 'ROSA', 'MARTA', 'CHAVAL'
TT = lambda p, i: Tt(p, L[i]) - c
P = [
    charla(0, [G(L[1] - c, TT('estoy', 1), M, 'm_dedo')]),                          # «¿Tú de qué trabajas?» «Investigo.»
    esc('br_lab', TT('estoy', 1), {M: {'br_lab': 'br_lab'}}),     # «Estoy haciendo un doctorado.»
    charla(TT('y', 1), [G(TT('y', 1), L[2] - c, M, 'm_encoge'),                       # «¿Y tú?»
                        G(L[2] - c, TT('ingeniero', 2), R, 'r_pecho')]),             # «Soy…»
    esc('br_puente', TT('ingeniero', 2), {R: {'br_puente': 'br_puente'}},             # «…ingeniero de caminos.»
        cambios=[ch(FN[2] - 0.15, 'br_puente_b')]),
    charla(L[3] - c, [G(L[3] - c, L[4] - c, M, 'm_dedo'),                             # «¿Y cuánto llevas compartiendo piso?»
                      G(L[4] - c, TT('este', 4), R, 'r_encoge')]),                   # «Quince años.»
    esc('br_llaves', TT('este', 4), {R: {'br_llaves': 'br_llaves'}}),                 # «Este es mi octavo piso.»
    charla(TT('y', 4), [G(TT('doce', 5), FN[5] + 0.05, M, 'm_encoge'),                 # «¿Y tú?» «Doce. Desde la carrera.»
                        G(FN[5] + 0.05, FN[5] + 0.45, M, 'm_sorbe')]),                # y da un sorbo al té
    esc('br_ancho', FN[5] + 0.45, zoom=1.18, cy=0.48, cambios=[ch(FN[5] + 1.05, 'br_ancho_b')],                  # se abre la puerta del fondo: el hijo del casero
        hablan={CH: {'br_ancho_b': 'br_ancho_b_c'}}),                                    # «Chicos,»
    esc('pp_chaval', TT('que', 6), {CH: {'pp_chaval': 'pp_chaval'}}),                 # «…que es día uno. El Bizum.»
    esc('pp_rosa', L[7] - c, {R: {'pp_rosa': 'pp_rosa'}}),                            # (en voz baja) «¿Y este quién es?»
    esc('pp_marta', L[8] - c, {M: {'pp_marta': 'pp_marta'}}),                         # «El hijo del casero.»
    esc('br_ancho_b', TT('diecinueve', 8), {M: {'br_ancho_b': 'br_ancho_b_m'}}, zoom=1.18, cy=0.48),       # «Diecinueve años.» (se le ve)
    esc('pp_rosa', L[9] - c, {R: {'pp_rosa': 'pp_rosa'}}),                            # «¿Y a qué se dedica?»
    esc('pp_marta', L[10] - c, {M: {'pp_marta': 'pp_marta'}}),                        # «A cobrarnos.»
    esc('pp_chaval_b', FN[10] + 0.35, zoom=1.02),                                     # el Bizum cobrado, él tan contento
]
FIN = FN[-1] + 2.6
EF = [[TT('estoy', 1) - 0.12, 'whoosh', -18], [TT('estoy', 1), 'tictac', -16, 1.6],
      [TT('ingeniero', 2) - 0.12, 'whoosh2', -18], [TT('ingeniero', 2), 'obra', -20, 1.5],
      [TT('este', 4) - 0.12, 'whoosh', -18], [TT('este', 4) + 0.05, 'llaves', -14, 1.2],
      [FN[5] + 0.1, 'sorbo', -16, 0.6], [FN[5] + 0.37, 'whoosh2', -20], [FN[5] + 0.95, 'puerta', -14, 0.8], [FN[5] + 1.1, 'pasos', -16, 0.5],
      [TT('que', 6) - 0.12, 'whoosh', -20], [L[10] + 0.05, 'sting', -18], [FN[10] + 0.35, 'monedas', -14, 1.2],
      [FN[10] + 0.4, 'notificacion', -16]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/pi.json', 'audio': 'voz/pi.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_', 'pp_'],
           'boca_max': 3,
           'subtitulos': {'y': 250, 'tam': 88, 'max': 3, 'contorno': 14, 'mayusculas': True, 'cola': 0.15,
                          'colores': {'ROSA': [255, 100, 205], 'MARTA': [120, 220, 255], 'CHAVAL': [255, 226, 40]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for i, p in enumerate(P):
    fin = P[i + 1]['t0'] if i + 1 < len(P) else FIN
    print(round(p['t0'], 2), round(fin - p['t0'], 2), os.path.basename(p['fondo']))
