"""Planos sueltos del sketch «El hijo del casero» (piso compartido): bases a img/, variantes que copian solo lo que
cambia y bocas como capa RGBA (la mancha de cambio más grande de la edición de boca, en elipse).
  python3 preparar.py"""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

BASES = {'br_lab': 'gag_lab', 'br_puente': 'gag_puente', 'br_llaves': 'gag_llaves', 'br_foto': 'gag_foto',
         'br_entra': 'ch_base3', 'br_puerta': 'puerta_c', 'br_ancho': 'ancho_a', 'pp_rosa': 'pp_rosa', 'pp_marta': 'pp_marta', 'pp_chaval': 'pp_chaval'}
VARIANTES = {'br_lab_b': ('br_lab', 'gag_lab_b'), 'br_puente_b': ('br_puente', 'gag_puente_b'),
             'pp_chaval_b': ('pp_chaval', 'pp_chaval_b'), 'br_puerta_b': ('br_puerta', 'puerta_d'), 'br_ancho_b': ('br_ancho', 'ancho_b_r')}
BOCAS = {'br_puente': 'gag_puente_w', 'br_llaves': 'gag_llaves_w', 'pp_rosa': 'pp_rosa_w', 'pp_marta': 'pp_marta_w',
         'pp_chaval': 'pp_chaval_w', 'br_lab': 'gag_lab_w'}
BOCAS2 = {'br_ancho_b_m': ('br_ancho_b', 'ancho_b_m'), 'br_ancho_b_c': ('br_ancho_b', 'ancho_b_c')}
REF = {'br_ancho_b_m': 'ancho_b', 'br_ancho_b_c': 'ancho_b'}   # la boca se busca contra el dibujo del que se editó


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
    """la edición sale algo desplazada o ampliada: afín medida por parches, devuelta en el marco del dibujo base"""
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
    return E.transform(E.size, Image.AFFINE, tuple(cx) + tuple(cy), resample=Image.BICUBIC)


if __name__ == '__main__':
    for k, v in BASES.items():
        carga(v).save(f'img/{k}.jpg', quality=92)
    for nom, (base, fuente) in VARIANTES.items():
        A = Image.open(f'img/{base}.jpg').convert('RGB'); a = np.asarray(A).astype(int)
        b = np.asarray(alineada(fuente, A)).astype(int)
        d = ndi.binary_opening(np.abs(a - b).max(2) > 45, iterations=2)
        lab, n = ndi.label(ndi.binary_dilation(d, iterations=8))
        m = np.isin(lab, [i + 1 for i, t in enumerate(ndi.sum(d, lab, range(1, n + 1))) if t > 1500]) if n else d
        m = ndi.binary_fill_holes(m)
        m[:60] = m[-60:] = False; m[:, :60] = m[:, -60:] = False
        al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype(float)[..., None] / 255
        Image.fromarray((a * (1 - al) + b * al).astype('uint8')).save(f'img/{nom}.jpg', quality=92)
        print(nom, 'cambia %.1f%%' % (m.mean() * 100))
    for sal, (base, fuente) in list({b: (b, f) for b, f in BOCAS.items()}.items()) + list(BOCAS2.items()):
        A = Image.open(f'img/{base}.jpg').convert('RGB'); a = np.asarray(A).astype(int)
        b = np.asarray(alineada(fuente, A)).astype(int)
        r0 = np.asarray(alineada(REF[sal], A)).astype(int) if sal in REF else a
        d = ndi.binary_opening(np.abs(r0 - b).max(2) > 50, iterations=2)
        H, W = d.shape; d[:80] = d[-80:] = False; d[:, :80] = d[:, -80:] = False
        lab, n = ndi.label(ndi.binary_dilation(d, iterations=6))
        k = int(np.argmax(ndi.sum(d, lab, range(1, n + 1)))) + 1
        ys, xs = np.nonzero((lab == k) & d)
        mx, my = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
        rx, ry = (xs.max() - xs.min()) / 2 + 12, (ys.max() - ys.min()) / 2 + 12
        yy, xx = np.ogrid[:H, :W]
        m = ((xx - mx) / rx) ** 2 + ((yy - my) / ry) ** 2 <= 1
        al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)))
        out = np.dstack([b.astype('uint8'), al]); out[al == 0, :3] = 0
        Image.fromarray(out, 'RGBA').save(f'img/{sal}_boca.png', optimize=True)
        print(sal, 'boca en', int(mx), int(my), 'radios', int(rx), int(ry))
