"""Prepara los dibujos del vídeo «Actividades» (Chico rosa, vertical): bases a img/, variantes que
copian solo lo que cambia (alineadas: las ediciones de Higgsfield salen ~1 % ampliadas) y bocas como capa RGBA.
  python3 preparar.py"""
import os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

BASES = {n: n for n in ['es_psico', 'br_trabajo', 'br_ceno', 'br_cama', 'es_bachata', 'br_canas', 'br_insta', 'es_padel', 'es_ceramica',
                         'br_club', 'br_running', 'br_yoga', 'br_metro', 'br_paco', 'br_ceniceros', 'es_banco']}
VARIANTES = {n + '_b': n for n in ['es_psico', 'es_bachata', 'br_canas', 'br_insta', 'es_padel', 'es_ceramica', 'br_club', 'br_running',
                                   'br_yoga', 'br_metro', 'br_ceniceros', 'es_banco']}
VARIANTES.pop('br_canas_b'); BASES['br_canas_b'] = 'br_canas_b'   # otro encuadre (el bar enfrente): plano propio
VARIANTES.update({'es_psico_d': 'es_psico', 'es_psico_e': 'es_psico', 'es_psico_f': 'es_psico', 'es_bachata_d': 'es_bachata',
                  'br_canas_c': 'br_canas', 'br_insta_c': 'br_insta', 'es_padel_c': 'es_padel', 'es_ceramica_e': 'es_ceramica',
                  'br_club_c': 'br_club', 'br_paco_b': 'br_paco', 'es_banco_c': 'es_banco'})
BASES.update({'br_insta2': 'br_insta2', 'br_running2': 'br_running2'})   # v3: móvil mirando a su cara; corre en la misma dirección que el grupo
VARIANTES.update({'br_insta2_b': 'br_insta2', 'br_running2_b': 'br_running2'})
VARIANTES.update({'es_psico_c': 'es_psico', 'es_bachata_c': 'es_bachata', 'es_ceramica_c': 'es_ceramica', 'es_ceramica_d': 'es_ceramica'})
HASTA_Y = {}
UMBRAL = {'br_insta_b': 22}
EROSION = {}
DESDE_Y = {}
DESDE_X = {}
SOLO_DERECHA = {'es_banco_c': 0.45}   # de ese dibujo solo cuenta Paco (se colaba la boca abierta del chico)
CHICO = ['es_psico', 'es_bachata', 'br_insta', 'es_padel', 'es_ceramica', 'br_club', 'es_banco']
BOCAS = {n: (n, n + '_bk', None) for n in CHICO}
BASES['es_banco'] = 'es_banco_cerrada'   # la boca de la IA salía abierta: cerrada por código
BOCAS['es_banco'] = ('es_banco', 'es_banco_abierta', None)
BOCAS['es_bachata_w'] = ('es_bachata', 'es_bachata_wk', 'auto')
BOCAS['es_ceramica_w'] = ('es_ceramica_c', 'es_ceramica_c_wk', 'auto')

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
    d = ndi.binary_opening(np.abs(a - b).max(2) > UMBRAL.get(nom, 45), iterations=2)
    lab, n = ndi.label(ndi.binary_dilation(d, iterations=8))
    m = np.isin(lab, [i + 1 for i, t in enumerate(ndi.sum(d, lab, range(1, n + 1))) if t > 1500]) if n else d
    m = ndi.binary_fill_holes(m)
    m[:60] = False; m[-60:] = False; m[:, :60] = False; m[:, -60:] = False   # los bordes, siempre de la base (la afín deja rayas)
    if nom in DESDE_Y:
        m[:int(DESDE_Y[nom] * m.shape[0])] = False
    if nom in DESDE_X:
        m[:, int(DESDE_X[nom] * m.shape[1]):] = False
    if nom in SOLO_DERECHA:
        m[:, :int(SOLO_DERECHA[nom] * m.shape[1])] = False
    if nom in HASTA_Y:
        m[int(HASTA_Y[nom] * m.shape[0]):] = False
    al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype(float)[..., None] / 255
    Image.fromarray((a * (1 - al) + b * al).astype('uint8')).save(f'img/{nom}.jpg', quality=92)
    print(nom, 'cambia %.1f%%' % (m.mean() * 100))
mag = lambda q: (q[..., 0] > 150) & (q[..., 2] > 110) & (q[..., 1] < 120)
for capa, (base, fuente, caja) in BOCAS.items():
    if caja is None:      # la cabeza magenta más grande
        _a = np.asarray(Image.open(f'img/{base}.jpg').convert('RGB')).astype(int)
        _l, _n = ndi.label(ndi.binary_opening(mag(_a), iterations=3)); _k = int(np.argmax(ndi.sum(_l > 0, _l, range(1, _n + 1)))) + 1
        _ys, _xs = np.nonzero(_l == _k); _H, _W = _l.shape
        caja = (_xs.min() / _W, _xs.max() / _W, _ys.min() / _H, _ys.max() / _H)
    if caja == 'auto':    # lo que cambia fuera de la cabeza magenta (la boca de la otra persona)
        _a = np.asarray(Image.open(f'img/{base}.jpg').convert('RGB')).astype(int)
        _b = np.asarray(alineada(fuente, Image.open(f'img/{base}.jpg').convert('RGB'))).astype(int)
        _d = ndi.binary_opening(np.abs(_a - _b).max(2) > 50, iterations=2) & ~ndi.binary_dilation(mag(_a), iterations=15)
        _d[:80] = _d[-80:] = False; _d[:, :80] = _d[:, -80:] = False
        _l, _n = ndi.label(ndi.binary_dilation(_d, iterations=6)); _k = int(np.argmax(ndi.sum(_d, _l, range(1, _n + 1)))) + 1
        _ys, _xs = np.nonzero(_l == _k); _H, _W = _l.shape
        caja = (_xs.min() / _W - 0.01, _xs.max() / _W + 0.01, _ys.min() / _H - 0.01, _ys.max() / _H + 0.01)
    x0, x1, y0, y1 = caja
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
    cab = ndi.binary_fill_holes(ndi.binary_closing(mag(a) | mag(b), iterations=4))
    lab2, _ = ndi.label(cab)
    k2 = lab2[int(my), int(mx)]
    if k2 and not capa.endswith('_w'):   # solo la boca del chico se ciñe a su cabeza (los labios rosados de las demás se leían como «magenta»)
        m &= ndi.binary_erosion(lab2 == k2, iterations=EROSION.get(base, 10))
    al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)))
    out = np.dstack([b.astype('uint8'), al]); out[al == 0, :3] = 0
    Image.fromarray(out, 'RGBA').save(f'img/{capa}_boca.png', optimize=True)
    print(capa, 'boca en', int(mx), int(my))# los gestos alineados dos veces pueden dejar una franja mala abajo: esas filas, del gesto madre (mismo decorado)
for nom, madre in EN_GESTO.items():
    if not os.path.exists(f'img/{madre}.jpg'):
        continue                                 # madre que es la propia base (ya en su marco)
    a = np.asarray(Image.open(f'img/{nom}.jpg')).copy(); m = np.asarray(Image.open(f'img/{madre}.jpg'))
    a[-100:] = m[-100:]
    Image.fromarray(a).save(f'img/{nom}.jpg', quality=92)

# --- parches a mano: en el yoga la IA dibujó dos pupilas en cada ojo (se borra la de la izquierda con el blanco del ojo)
from PIL import ImageDraw
PARCHES = {n: [(643, 1485, 15), (830, 1452, 15), (640, 1500, 18), (820, 1461, 12)] for n in ['br_yoga', 'br_yoga_b']}
for n, ps in PARCHES.items():
    im = Image.open(f'img/{n}.jpg').convert('RGB'); a = np.asarray(im); dr = ImageDraw.Draw(im)
    for x, y, r in ps:
        z = a[y - 30:y + 30, x - 30:x + 30].reshape(-1, 3); z = z[z.sum(1) > 600]
        dr.ellipse((x - r, y - r, x + r, y + r), fill=tuple(int(v) for v in np.median(z, 0)))
    im.save(f'img/{n}.jpg', quality=92)
