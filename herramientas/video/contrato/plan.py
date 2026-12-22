"""Plan del sketch vertical «Media jornada» (Chico rosa + la entrevistadora de recursos humanos, sentados en la sala de
reuniones). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4. Todos los tiempos salen de la voz
(L[i] = inicio de la frase i; T = n-ésima aparición de una palabra; Tt = primera desde un instante)."""
import json, os
I = 'img/'
VOZ = json.load(open('voz/co.json'))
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
P = [
    charla(0, [G(0, L[1] - c, R, 'r_palmas'),                                       # «¿Y el contrato cómo sería?»
               G(L[1] - c, T('veinte') - c, E, 'e_carpeta'),                        # lee: «a media jornada»
               G(T('veinte') - c, L[2] - c, E, 'e_palma'),                          # «veinte horas semanales», tranquilizadora
               G(L[2] - c, Tt('y', L[2]) - c, R, 'r_asiente'),                      # «Ah, vale.»
               G(Tt('y', L[2]) - c, L[3] - c, R, 'r_dedo')]),                       # «¿Y el horario?»
    esc('br_reloj', L[3] - c, cambios=[ch(T('seis') - c, 'br_reloj_b')]),          # «De nueve a seis»: el reloj gira
    esc('es_cuentas', FN[3] + 0.15, cambios=[ch(L[4] - c, 'es_cuentas_b2')], alterna=alt('es_cuentas', 'es_cuentas_t', 0.13, L[4] - c),          # (echa cuentas) y levanta la vista
        hablan={R: {'es_cuentas_b2': 'es_cuentas_b2'}}),                               # «Eso son cuarenta.»
    charla(L[5] - c, [G(L[5] - c, Tt('en', L[5]) - c, E, 'e_palma'),               # «Sí, pero…»
                      G(Tt('en', L[5]) - c, Tt('es', L[5]) - c, E, 'e_carpeta'),    # «en el contrato pone veinte»
                      G(Tt('es', L[5]) - c, L[6] - c, E, 'e_abre'),                 # «es más flexible para todos»
                      G(Tt('flexible', L[5]) - c, L[6] - c, R, 'r_cruzado')]),       # él se cruza de brazos
    esc('es_pprosa', L[6] - c, {R: {'es_pprosa': 'es_pprosa'}}),                    # «¿Y cobro cuarenta?»
    charla(L[7] - c, [G(L[7] - c, Tt('el', L[7]) - c, E, 'e_dedo')]),              # «Veinte en nómina.»
    esc('br_sobre', Tt('el', L[7]) - c, cambios=[ch(Tt('final', L[7]) - c, 'br_sobre_b')]),   # «el resto, en mano…»
    charla(L[8] - c, [G(L[8] - c, L[9] - c, R, 'r_barbilla'),                      # «¿Y cotizo por cuarenta?»
                      G(L[9] - c, L[10] - c, E, 'e_juntas'),                        # «Por lo que pone el contrato.»
                      G(L[9] - c, L[10] - c, R, 'r_barbilla'),
                      G(L[10] - c, L[11] - c, R, 'r_dedo'),                         # «¿Y si viene una inspección?»
                      G(L[11] - c, Tt('trabajas', L[11]) - c, E, 'e_hombros'),   # «Ese día…»
                      G(Tt('trabajas', L[11]) - c, FN[11] + 0.6, E, 'e_presenta')]),   # «…trabajas veinte», tan tranquila
    esc('br_inspeccion', FN[11] + 0.6, cambios=[ch(FN[11] + 2.3, 'br_inspeccion_b')]),   # él se va saludando; luego el inspector marca el visto bueno
    charla(FN[11] + 3.6, [G(FN[11] + 3.6, 99, R, 'r_camara')]),                     # vuelta a la sala: él mira a cámara, serio
]
FIN = FN[-1] + 6.8
EF = [[L[3] - 0.12, 'whoosh', -16], [L[3], 'tictac', -14, 1.0],
      [FN[3] + 0.15, 'teclado', -12, 1.15],
      [L[5] - 0.12, 'whoosh2', -18], [L[6] - 0.12, 'whoosh', -18], [L[7] - 0.12, 'whoosh2', -18],
      [Tt('el', L[7]) - 0.12, 'whoosh', -16], [Tt('final', L[7]) - 0.05, 'suspiro', -20, 0.8],
      [L[8] - 0.12, 'whoosh2', -18],
      [FN[11] + 0.48, 'whoosh', -16], [FN[11] + 2.3, 'boli', -12, 1.0],
      [FN[11] + 3.48, 'whoosh2', -18], [FN[11] + 4.0, 'sting', -14]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/co.json', 'audio': 'voz/co.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 250, 'tam': 88, 'max': 3, 'contorno': 14, 'mayusculas': True, 'cola': 0.15,
                          'colores': {'ROSA': [255, 100, 205], 'ENTREVISTADORA': [255, 226, 40]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for i, p in enumerate(P):
    fin = P[i + 1]['t0'] if i + 1 < len(P) else FIN
    print(round(p['t0'], 2), round(fin - p['t0'], 2), os.path.basename(p['fondo']))
