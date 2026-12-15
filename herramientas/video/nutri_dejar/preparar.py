"""Prepara los dibujos del vídeo «Dejar el Ozempic» (Ana Cardo y la paciente de las croquetas, vertical): bases a img/, variantes
que copian solo lo que cambia (alineadas) y bocas como capa RGBA. Ana de pie y sus gestos vienen de nutri_fibra.
  python3 preparar.py"""
import os, shutil
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
BASES = {n: n for n in ['br_sala', 'br_mesa', 'br_panaderia', 'br_notaria', 'br_basura', 'br_nevera', 'br_camion', 'br_tres',
                         'br_bechamel', 'br_huevo', 'br_defiende', 'br_grafica', 'br_pulso', 'br_plan', 'br_canela', 'br_vinagre',
                         'br_batido', 'br_vuelve', 'br_suspende', 'br_final']}
VARIANTES = {k: k[:-2] for k in ['br_sala_b', 'br_mesa_b', 'br_camion_b', 'br_bechamel_b', 'br_pulso_b', 'br_vinagre_b',
                                  'br_batido_b', 'br_final_b', 'br_panaderia_b', 'br_notaria_b', 'br_basura_b', 'br_nevera_b',
                                  'br_tres_b', 'br_huevo_b', 'br_defiende_b', 'br_grafica_b', 'br_plan_b', 'br_canela_b',
                                  'br_vuelve_b', 'br_suspende_b']}
VARIANTES.update({'br_bechamel_c': 'br_bechamel', 'br_bechamel_d': 'br_bechamel_b', 'br_batido_c': 'br_batido', 'br_sala_c': 'br_sala', 'br_vuelve_c': 'br_vuelve', 'br_final_c': 'br_final'})
CRUDO = {}
ANA = {}
HASTA_Y = {}
DENTRO = {}
DESDE_Y = {}
DESDE_X = {}
BOCAS = {'br_canela_w': ('br_canela_w', (0.38, 0.56, 0.33, 0.40)), 'br_final_w': ('br_final_w', (0.6, 0.73, 0.42, 0.48)),
         'br_grafica_w': ('br_grafica_w', (0.65, 0.85, 0.435, 0.48))}


def carga(n, tam=None):
    im = Image.open(f'crudo/{globals().get("CRUDO", {}).get(n, n)}.png').convert('RGB')
    return im.resize(tam) if tam else im


def _pcc(a, b):
    a = a - a.mean(); b = b - b.mean()
    F = np.fft.fft2(a) * np.conj(np.fft.fft2(b)); F /= np.abs(F) + 1e-9
    c = np.fft.ifft2(F).real; y, x = np.unravel_index(np.argmax(c), c.shape)
    if y > a.shape[0] // 2: y -= a.shape[0]
    if x > a.shape[1] // 2: x -= a.shape[1]
    return y, x, c.max()


COEF = {}


def alineada(nom, base_img):
    """la edición de Higgsfield sale ampliada ~1 %: se mide la afín por parches y se devuelve la edición llevada
    al marco del dibujo base (si no, las capas «parten» al personaje)"""
    E = carga(nom, base_img.size)
    if nom in globals().get('EN_GESTO', {}) and EN_GESTO[nom] in COEF and globals().get('_SEGUNDO'):
        cx, cy = COEF[EN_GESTO[nom]]      # ya está en el marco de su gesto madre: misma afín que ella
        return _transforma(E, cx, cy)
    A = np.asarray(base_img.convert('L')).astype(float)
    B = np.asarray(E.convert('L')).astype(float)
    pts = []
    for y0 in range(100, A.shape[0] - 200, 180):
        for x0 in range(0, A.shape[1] - 192, 180):
            a, b = A[y0:y0 + 192, x0:x0 + 192], B[y0:y0 + 192, x0:x0 + 192]
            if a.std() < 12: continue
            dy, dx, q = _pcc(a, b)
            if q > 0.2 and abs(dy) < 60 and abs(dx) < 60: pts.append((x0 + 96, y0 + 96, -dx, -dy))
    P = np.array(pts, float)
    M = np.c_[P[:, 0], P[:, 1], np.ones(len(P))]
    for _ in range(3):
        cx = np.linalg.lstsq(M, P[:, 0] + P[:, 2], rcond=None)[0]; cy = np.linalg.lstsq(M, P[:, 1] + P[:, 3], rcond=None)[0]
        res = np.hypot(M @ cx - (P[:, 0] + P[:, 2]), M @ cy - (P[:, 1] + P[:, 3])); k = res <= np.percentile(res, 75)
        M, P = M[k], P[k]
    print('  ', nom, 'escala %.4f %.4f desplaz %.1f %.1f' % (cx[0], cy[1], cx[2], cy[2]))
    # salida en el marco base: pixel base (x,y) <- edición (cx·(x,y,1), cy·(x,y,1))
    COEF[nom] = (cx, cy)
    return _transforma(E, cx, cy)


def _transforma(E, cx, cy):
    s = np.asarray(E.transform(E.size, Image.AFFINE, tuple(cx) + tuple(cy), resample=Image.BICUBIC)).copy()
    v = s.max(2) > 14                     # la afín deja franjas negras en los bordes: se repite la última fila/columna buena
    f = np.nonzero(v.mean(1) > 0.5)[0]; c = np.nonzero(v.mean(0) > 0.5)[0]
    s[:f[0]] = s[f[0]]; s[f[-1] + 1:] = s[f[-1]]; s[:, :c[0]] = s[:, c[0]:c[0] + 1]; s[:, c[-1] + 1:] = s[:, c[-1]:c[-1] + 1]
    for y in range(s.shape[0] - 40, s.shape[0]):
        n = s[y].max(1) < 14; s[y][n] = s[y - 1][n]
    for x in range(s.shape[1] - 40, s.shape[1]):
        n = s[:, x].max(1) < 14; s[:, x][n] = s[:, x - 1][n]
    return Image.fromarray(s)


for k, v in BASES.items():
    if os.path.exists(f'crudo/{v}.png'):
        carga(v).save(f'img/{k}.jpg', quality=92)
for n in ['es_ana', 'es_ana_ceja', 'es_ana_si', 'es_ana_dedo', 'es_ana_frente', 'es_ana_piensa', 'es_ana_senala']:
    shutil.copy(f'../nutri_fibra/img/{n}.jpg', f'img/{n}.jpg')
shutil.copy('../nutri_fibra/crudo/es_ana.png', 'crudo/es_ana.png')
VARIANTES.update(ANA)
VARIANTES = {k: v for k, v in VARIANTES.items() if os.path.exists(f'crudo/{k}.png')}
# gestos hechos editando OTRO gesto (no la escena): primero se pegan sobre ese gesto en bruto, en su marco, y luego se
# tratan como un gesto más de la escena (alinear dos veces de golpe fallaba: la imagen salía emborronada)
EN_GESTO = {}
for nom, madre in EN_GESTO.items():
    A = carga(madre); a = np.asarray(A).astype(int)
    b = np.asarray(alineada(nom, A)).astype(int)
    d = ndi.binary_opening(np.abs(a - b).max(2) > 45, iterations=2)
    lab, n = ndi.label(ndi.binary_dilation(d, iterations=8))
    m = ndi.binary_fill_holes(np.isin(lab, [i + 1 for i, t in enumerate(ndi.sum(d, lab, range(1, n + 1))) if t > 1500]))
    al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype(float)[..., None] / 255
    Image.fromarray((a * (1 - al) + b * al).astype('uint8')).save(f'crudo/{nom}_en_gesto.png')
_carga_orig = carga
_SEGUNDO = True
def carga(n, tam=None):
    return _carga_orig(n + '_en_gesto' if n in EN_GESTO else n, tam)
for nom, base in VARIANTES.items():
    A = Image.open(f'img/{base}.jpg').convert('RGB'); a = np.asarray(A).astype(int)
    b = np.asarray(alineada(nom, A)).astype(int)
    d = ndi.binary_opening(np.abs(a - b).max(2) > 45, iterations=2)
    lab, n = ndi.label(ndi.binary_dilation(d, iterations=8))
    m = np.isin(lab, [i + 1 for i, t in enumerate(ndi.sum(d, lab, range(1, n + 1))) if t > 1500]) if n else d
    m = ndi.binary_fill_holes(m)
    m[:60] = False; m[-60:] = False; m[:, :60] = False; m[:, -60:] = False   # los bordes, siempre de la base (la afín deja rayas)
    if nom in DESDE_Y:
        m[:int(DESDE_Y[nom] * m.shape[0])] = False
    if nom in DESDE_X:
        m[:, int(DESDE_X[nom] * m.shape[1]):] = False
    if nom in DENTRO:
        x0, x1, y0, y1 = DENTRO[nom]; z = np.zeros_like(m); z[y0:y1, x0:x1] = True; m &= z
        m[1262:1572, 1056:1362] = False   # la ventanita de Ana en la esquina de la videollamada queda siempre encima
    if nom in HASTA_Y:
        m[int(HASTA_Y[nom] * m.shape[0]):] = False
    al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype(float)[..., None] / 255
    Image.fromarray((a * (1 - al) + b * al).astype('uint8')).save(f'img/{nom}.jpg', quality=92)
    print(nom, 'cambia %.1f%%' % (m.mean() * 100))
for capa, (fuente, (x0, x1, y0, y1)) in BOCAS.items():
    base = capa[:-2] if capa.endswith('_w') else capa
    A = Image.open(f'img/{base}.jpg').convert('RGB'); a = np.asarray(A).astype(int)
    b = np.asarray(alineada(fuente, A)).astype(int)
    d = ndi.binary_opening(np.abs(a - b).max(2) > 50, iterations=2)
    H, W = d.shape; z = np.zeros_like(d); z[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)] = True; d &= z
    lab, n = ndi.label(ndi.binary_dilation(d, iterations=6))
    k = int(np.argmax(ndi.sum(d, lab, range(1, n + 1)))) + 1
    ys, xs = np.nonzero((lab == k) & d)
    mx, my = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    rx, ry = (xs.max() - xs.min()) / 2 + 10, (ys.max() - ys.min()) / 2 + 10
    yy, xx = np.ogrid[:H, :W]
    m = ((xx - mx) / rx) ** 2 + ((yy - my) / ry) ** 2 <= 1
    al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)))
    out = np.dstack([b.astype('uint8'), al]); out[al == 0, :3] = 0
    Image.fromarray(out, 'RGBA').save(f'img/{capa}_boca.png', optimize=True)
    print(capa, 'boca en', int(mx), int(my))
shutil.copy('../nutri_fibra/img/es_ana_boca.png', 'img/es_ana_boca.png')
