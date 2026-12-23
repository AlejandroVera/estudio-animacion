"""Prepara los dibujos del vídeo «La regla y el baño» (Ana Cardo, la paciente de la libreta y la anatomía, vertical): bases a img/, variantes
que copian solo lo que cambia (alineadas) y bocas como capa RGBA.
  python3 preparar.py"""
import os, shutil
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
BASES = {n: n for n in ['br_ida3', 'br_corre', 'br_plato', 'anat_base', 'es_libreta', 'br_rueda', 'br_banio', 'es_pp', 'br_calendario',
                         'es_lentejas', 'es_carrera', 'anat_colon', 'es_juez', 'br_carcel', 'es_dieta', 'es_ninguna', 'es_final']}
VARIANTES = {n + '_b': n for n in BASES if n not in ('br_ida3', 'anat_base', 'anat_colon', 'es_juez', 'br_rueda')}
VARIANTES.update({'anat_prisa2': 'anat_colon', 'anat_mal': 'anat_colon', 'anat_tiempo': 'anat_colon', 'anat_colon2': 'anat_colon', 'es_juez_pan_golpe': 'es_juez', 'es_juez_len_golpe': 'es_juez', 'br_ida3_c': 'br_ida3', 'br_ida3_b': 'br_ida3', 'br_corre_p': 'br_corre', 'br_corre_c': 'br_corre', 'br_rueda_1': 'br_rueda', 'br_rueda_2': 'br_rueda', 'br_rueda_3': 'br_rueda', 'es_juez_pan': 'es_juez',
                  'es_juez_len': 'es_juez', 'es_juez_golpe': 'es_juez', 'anat_aprieta': 'anat_base', 'anat_prosta': 'anat_base',
                  'anat_salpica': 'anat_base', 'anat_cae': 'anat_base', 'anat_intaprieta': 'anat_base', 'anat_prisa': 'anat_colon'})
CRUDO = {}
ANA = {}
HASTA_Y = {}
DENTRO = {}
DESDE_Y = {}
DESDE_X = {}
ENTERA = {'anat_prisa2', 'anat_mal', 'anat_tiempo', 'anat_colon2', 'br_ida3_c', 'anat_aprieta', 'anat_prosta', 'anat_salpica', 'anat_cae', 'anat_intaprieta', 'anat_prisa'}   # dibujos de anatomía: entera, alineada
# boca: capa -> (dibujo con la boca abierta, caja donde buscarla o None = el cambio más grande del dibujo)
BOCAS = {'es_pp': ('es_pp_k', None), 'es_juez': ('es_juez_boca', None), 'es_carrera': ('es_carrera_boca', None),
         'es_ninguna': ('es_ninguna_boca', None), 'es_libreta': ('es_libreta_boca', (0.6, 0.92, 0.33, 0.52)),
         'es_lentejas': ('es_lentejas_boca', (0.5, 0.95, 0.28, 0.48)), 'es_dieta': ('es_dieta_boca', None),
         'es_final': ('es_final_boca', None)}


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
    if nom in ENTERA:
        m[:] = True
    m[:60] = False; m[-60:] = False; m[:, :60] = False; m[:, -60:] = False   # los bordes, siempre de la base (la afín deja rayas)
    if nom in DESDE_Y:
        m[:int(DESDE_Y[nom] * m.shape[0])] = False
    if nom in DESDE_X:
        m[:, int(DESDE_X[nom] * m.shape[1]):] = False
    if nom in DENTRO:
        x0, x1, y0, y1 = DENTRO[nom]; z = np.zeros_like(m); z[y0:y1, x0:x1] = True; m &= z
    if nom in HASTA_Y:
        m[int(HASTA_Y[nom] * m.shape[0]):] = False
    al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype(float)[..., None] / 255
    Image.fromarray((a * (1 - al) + b * al).astype('uint8')).save(f'img/{nom}.jpg', quality=92)
    print(nom, 'cambia %.1f%%' % (m.mean() * 100))
for capa, (fuente, caja) in BOCAS.items():
    x0, x1, y0, y1 = caja or (0.03, 0.97, 0.03, 0.97)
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

