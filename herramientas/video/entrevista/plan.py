"""Plan del sketch vertical «La entrevista» (Chico rosa + la entrevistadora de recursos humanos, sentados en la sala de
reuniones). Montar con herramientas/shorts/montar_vertical.py plan.json salida.mp4. Todos los tiempos salen de la voz
(L[i] = inicio de la frase i; T = n-ésima aparición de una palabra; Tt = primera desde un instante)."""
import json, os
I = 'img/'
VOZ = json.load(open('voz/en.json'))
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
SON = Tt('son', L[4])                  # «Son ambiciosos…»
GENTE = Tt('gente', L[6])
YA2 = Tt('y', L[7])                    # «¿Y el horario cuál es?»
P = [
    charla(0, [G(0, T('te') - c, E, 'e_pecho'),                                   # «tu perfil nos encaja muy bien»
               G(T('te') - c, T('salario') - c, E, 'e_presenta'),                 # «te cuento la oferta»
               G(T('salario') - c, T('más') - c, E, 'e_carpeta'),                 # lee: «el salario es el de convenio, mil cien euros»
               G(T('más') - c, L[1] - c, E, 'e_mas'),                             # «¡más incentivos!»
               G(L[1] - c, L[2] - c, R, 'r_dedo'),                                # «¿y los incentivos en qué consisten?»
               G(L[2] - c, Tt('si', L[2]) - c, E, 'e_arriba'),                    # «son por objetivos»
               G(Tt('si', L[2]) - c, L[3] - c, E, 'e_palma'),                     # «si los cumples, cobras un variable»
               G(L[3] - c, L[4] - c, R, 'r_palmas')]),                           # «¿y qué objetivos son?»
    esc('br_dardos', L[4] - c, cambios=[ch(T('trimestre') - c, 'br_dardos_b')]),  # «los marca dirección cada trimestre»
    esc('br_grafico', SON - c, alterna=alt('br_grafico', 'br_grafico_b', 0.4)),   # «son ambiciosos, pero con esfuerzo se llega»
    charla(L[5] - c, [G(L[5] - c, L[6] - c, R, 'r_dedo'),                        # «¿y en horario normal se llega?»
                      G(L[6] - c, GENTE - c, E, 'e_hombros')]),                  # «hombre…»
    esc('br_noche', GENTE - c, alterna=alt('br_noche', 'br_noche_b', 0.6)),      # «la gente que llega es la que se implica…»
    esc('es_pprosa', L[7] - c, {R: {'es_pprosa': 'es_pprosa'}}),                  # «Ya. ¿Y el horario cuál es?»
    charla(L[8] - c, [G(L[8] - c, L[9] - c, E, 'e_comillas'),                    # «"oficialmente" de nueve a seis»
                      G(L[8] - c, L[9] - c, R, 'r_cruzado'),
                      G(L[9] - c, Tt('eso', L[10]) - c, R, 'r_cruzado'),         # «¿y las vacaciones?» (sigue cruzado)
                      G(L[10] - c, Tt('eso', L[10]) - c, E, 'e_quita'),          # «flexibles»
                      G(Tt('eso', L[10]) - c, T('cierre') - c, E, 'e_juntas'),   # «eso sí…»
                      G(Tt('eso', L[10]) - c, T('cierre') - c, R, 'r_barbilla')]),   # él, escéptico
    esc('br_calendario', T('cierre') - c, cambios=[ch(T('cogerlas') - c, 'br_calendario_b')]),  # «en cierre de trimestre…»
    esc('es_pprosa', FN[10] + 0.05, alterna=alt('es_pprosa', 'es_pprosa_b', 0.5)),   # (asiente despacio)
    charla(L[11] - c, [G(L[11] - c, T('ambiente') - c, E, 'e_crece'),     # «somos una empresa en crecimiento»
                       G(T('ambiente') - c, T('lunes') - c, E, 'e_abre'),               # «el ambiente es muy bueno…»
                       G(T('lunes') - c, L[12] - c, E, 'e_dedo')]),              # «…y los lunes hay fruta»
    esc('es_pprosa_c', L[12] - c),                                               # «¿Fruta?»
    esc('br_fruta', L[13] - c, alterna=alt('br_fruta', 'br_fruta_b', 0.35)),   # «Sí, plátanos normalmente» (con esta voz el «Sí» dura 0,4 s: un plano tan corto parpadeaba)
    charla(FN[13] + 0.35, [G(FN[13] + 0.35, 99, R, 'r_camara')]),                # él mira a cámara, serio
]
FIN = FN[-1] + 2.6
EF = [[L[4] - 0.12, 'whoosh', -14], [T('trimestre') - 0.05, 'tap', -8], [T('trimestre') + 0.1, 'aplauso', -16, 1.4],
      [SON - 0.12, 'whoosh2', -14], [L[5] - 0.12, 'whoosh', -16], [GENTE - 0.12, 'whoosh2', -14], [GENTE + 0.2, 'ronquido', -14, 2.2],
      [L[7] - 0.12, 'whoosh', -16], [L[8] - 0.12, 'whoosh2', -16], [T('cierre') - 0.12, 'whoosh', -14], [T('cogerlas') - 0.05, 'boli', -10, 1.2],
      [L[11] - 0.12, 'whoosh2', -16], [L[12] - 0.12, 'whoosh', -16], [L[13] - 0.12, 'whoosh2', -16],
      [T('plátanos') - 0.12, 'whoosh', -14], [T('plátanos') + 0.1, 'buzz', -16, 1.6], [FN[13] + 0.3, 'whoosh2', -16],
      [FN[13] + 0.6, 'sting', -14]]
json.dump({'nivel': -24, 'efectos': [[round(e[0], 2)] + e[1:] for e in sorted(EF)]}, open('efectos/efectos.json', 'w'))
json.dump({'alineacion': 'voz/en.json', 'audio': 'voz/en.mp3', 'vel_letra': 0.03, 'sin_recolor': ['es_', 'br_'],
           'subtitulos': {'y': 250, 'tam': 88, 'max': 3, 'contorno': 14, 'mayusculas': True, 'cola': 0.15,
                          'colores': {'ROSA': [255, 100, 205], 'ENTREVISTADORA': [255, 226, 40]}},
           'duracion': round(FIN, 2), 'planos': P}, open('plan.json', 'w'), indent=1, ensure_ascii=False)
for p in P:
    print(round(p['t0'], 2), os.path.basename(p['fondo']), p.get('zoom'))
