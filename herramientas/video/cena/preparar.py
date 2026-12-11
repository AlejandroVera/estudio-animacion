"""Prepara los planos sueltos del sketch «La cena de empresa» (gags, primer plano, final): bases a img/, variantes que copian
solo lo que cambia y bocas como capa RGBA (mancha de cambio dentro de una caja).
  python3 preparar.py"""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

BASES = {n: n for n in ['es_pprosa', 'es_ppjefe', 'br_cinturon', 'br_roca', 'br_yate', 'br_practicas', 'br_silencio', 'br_postre']}
VARIANTES = {'es_pprosa_b': 'es_pprosa', 'es_ppjefe_b': 'es_ppjefe', 'br_cinturon_b': 'br_cinturon', 'br_roca_b': 'br_roca', 'br_yate_b': 'br_yate', 'br_practicas_b': 'br_practicas', 'br_silencio_b': 'br_silencio', 'br_postre_b': 'br_postre'}
BOCAS = {'es_pprosa': ('es_pprosa_bk', (0.45, 0.85, 0.52, 0.7)), 'es_ppjefe': ('es_ppjefe_bk', (0.3, 0.75, 0.3, 0.5))}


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


def alineada(nom, base_img):
    """la edición de Higgsfield sale ampliada ~1 %: se mide la afín por parches y se devuelve la edición llevada
    al marco del dibujo base (si no, las capas «parten» al personaje)"""
    A = np.asarray(base_img.convert('L')).astype(float)
    E = carga(nom, base_img.size)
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
    return E.transform(E.size, Image.AFFINE, tuple(cx) + tuple(cy), resample=Image.BICUBIC)


for k, v in BASES.items():
    try:
        carga(v).save(f'img/{k}.jpg', quality=92)
    except FileNotFoundError:
        print('falta', v)
for nom, base in VARIANTES.items():
    A = Image.open(f'img/{base}.jpg').convert('RGB'); a = np.asarray(A).astype(int)
    b = np.asarray(alineada(nom, A)).astype(int)
    d = ndi.binary_opening(np.abs(a - b).max(2) > 45, iterations=2)
    lab, n = ndi.label(ndi.binary_dilation(d, iterations=8))
    m = np.isin(lab, [i + 1 for i, t in enumerate(ndi.sum(d, lab, range(1, n + 1))) if t > 1500]) if n else d
    m = ndi.binary_fill_holes(m)
    m[:60] = m[-60:] = False; m[:, :60] = m[:, -60:] = False   # los bordes, siempre de la base (la alineación deja rayas negras)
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
    al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)))
    out = np.dstack([b.astype('uint8'), al]); out[al == 0, :3] = 0
    Image.fromarray(out, 'RGBA').save(f'img/{base}_boca.png', optimize=True)
    print(base, 'boca en', int(mx), int(my))
