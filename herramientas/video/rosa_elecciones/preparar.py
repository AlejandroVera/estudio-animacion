"""Prepara los dibujos del vídeo «Elecciones (Chico rosa)» (Ana Cardo, vertical): bases a img/, variantes que
copian solo lo que cambia (alineadas: las ediciones de Higgsfield salen ~1 % ampliadas) y bocas como capa RGBA.
  python3 preparar.py"""
import os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

BASES = {n: n for n in ['es_despierta', 'es_arriba', 'es_ventana', 'br_vecino', 'es_emocion', 'br_perro', 'br_panaderia',
                         'es_oficina', 'es_sueldo', 'br_contrasena', 'es_teclea', 'es_noche', 'es_cocina']}
VARIANTES = {'es_despierta_b': 'es_despierta', 'es_arriba_b': 'es_arriba', 'es_arriba_c': 'es_arriba', 'es_ventana_b': 'es_ventana',
             'es_ventana_c': 'es_ventana', 'br_vecino_b': 'br_vecino', 'es_emocion_b': 'es_emocion', 'br_perro_b': 'br_perro',
             'br_panaderia_b': 'br_panaderia', 'br_panaderia_c': 'br_panaderia', 'es_oficina_b': 'es_oficina',
             'es_sueldo_b': 'es_sueldo', 'br_contrasena_b': 'br_contrasena', 'es_teclea_b': 'es_teclea', 'es_noche_b': 'es_noche', 'es_cocina_b': 'es_cocina'}
HASTA_Y = {}
EROSION = {}   # boca pegada al contorno: casi sin recortar (si no, se corta)
DESDE_Y = {}   # solo la mano: la IA cambió también el color de los ojos
DESDE_X = {}   # a la derecha de esto, la base (la IA cambió el color de la silla de Ana)
# capa de boca: base -> (edición con la boca abierta en crudo/, caja x0 x1 y0 y1 donde buscarla)
BOCAS = {'es_despierta': ('es_despierta_bk', (0.25, 0.5, 0.35, 0.5)), 'es_arriba': ('es_arriba_bk', (0.25, 0.7, 0.15, 0.4)),
         'es_ventana': ('es_ventana_bk', (0.3, 0.7, 0.2, 0.42)), 'es_ventana_b': ('es_ventana_b_bk', (0.3, 0.7, 0.2, 0.42)),
         'es_ventana_c': ('es_ventana_c_bk', (0.3, 0.7, 0.2, 0.42)), 'es_emocion': ('es_emocion_bk', (0.2, 0.8, 0.2, 0.55)),
         'es_oficina': ('es_oficina_bk', (0.3, 0.75, 0.55, 0.8)), 'es_sueldo': ('es_sueldo_bk', (0.45, 0.8, 0.5, 0.75)),
         'es_teclea': ('es_teclea_bk', (0.3, 0.75, 0.5, 0.75)), 'es_noche': ('es_noche_bk', (0.3, 0.65, 0.45, 0.65)), 'es_cocina': ('es_cocina_bk', (0.25, 0.75, 0.15, 0.45)), 'es_noche_b': ('es_noche_b_bk', (0.2, 0.6, 0.45, 0.65)),
         'br_vecino': ('br_vecino_bk', (0.05, 0.45, 0.3, 0.5)), 'br_perro': ('br_perro_bk', (0.3, 0.7, 0.35, 0.55)),
         'br_panaderia': ('br_panaderia_bk', (0.0, 0.4, 0.45, 0.62)), 'br_contrasena': ('br_contrasena_bk', (0.35, 0.75, 0.55, 0.75))}


def carga(n, tam=None):
    im = Image.open(f'crudo/{n}.png').convert('RGB')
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
    carga(v).save(f'img/{k}.jpg', quality=92)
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
    if nom in HASTA_Y:
        m[int(HASTA_Y[nom] * m.shape[0]):] = False
    al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype(float)[..., None] / 255
    Image.fromarray((a * (1 - al) + b * al).astype('uint8')).save(f'img/{nom}.jpg', quality=92)
    print(nom, 'cambia %.1f%%' % (m.mean() * 100))
for base, (fuente, (x0, x1, y0, y1)) in BOCAS.items():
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
    # la capa nunca sale del interior de la cabeza magenta (si no, pisa el contorno, la almohada o la ventana)
    mag = lambda q: (q[..., 0] > 150) & (q[..., 2] > 110) & (q[..., 1] < 120)
    cab = ndi.binary_fill_holes(ndi.binary_closing(mag(a) | mag(b), iterations=4))
    lab2, _ = ndi.label(cab)
    k2 = lab2[int(my), int(mx)]
    if k2:
        m &= ndi.binary_erosion(lab2 == k2, iterations=EROSION.get(base, 10))
    al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)))
    out = np.dstack([b.astype('uint8'), al]); out[al == 0, :3] = 0
    Image.fromarray(out, 'RGBA').save(f'img/{base}_boca.png', optimize=True)
    print(base, 'boca en', int(mx), int(my))# los gestos alineados dos veces pueden dejar una franja mala abajo: esas filas, del gesto madre (mismo decorado)
for nom, madre in EN_GESTO.items():
    if not os.path.exists(f'img/{madre}.jpg'):
        continue                                 # madre que es la propia base (ya en su marco)
    a = np.asarray(Image.open(f'img/{nom}.jpg')).copy(); m = np.asarray(Image.open(f'img/{madre}.jpg'))
    a[-100:] = m[-100:]
    Image.fromarray(a).save(f'img/{nom}.jpg', quality=92)
