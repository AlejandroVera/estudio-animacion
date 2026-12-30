"""Prepara los dibujos del vídeo «Ocho cosas» (nutri, el paciente del pollo): bases a img/, variantes que copian solo
lo que cambia (alineadas) y bocas como capa RGBA.  python3 preparar.py"""
import os, shutil
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
BASES = {n: n for n in ['es_plato', 'br_batido', 'br_espera', 'es_foto', 'br_plato', 'br_enorme', 'pp_voy', 'pp_flex', 'es_contar', 'br_musculo',
    'br_vecino', 'br_cerebro', 'br_marzo', 'br_aceite', 'es_aceite', 'br_intestino', 'es_bano', 'br_huesos', 'br_sol', 'br_sangre',
    'es_lentejas', 'br_madre', 'br_colegio', 'es_master', 'es_cuatro0', 'es_papel', 'pp_lee', 'pp_pollo', 'es_consulta']}
CRUDO = {'pp_flex': 'pp_flex3', 'es_consulta': 'm_a', 'pp_pollo': 'pp_pollo2', 'br_espera': 'br_espera2', 'br_marzo': 'br_marzo2', 'es_master': 'es_master2', 'es_cuatro': 'es_cuatro2'}
VARIANTES = {n + '_b': n for n in ['es_plato', 'br_batido', 'es_foto', 'br_enorme', 'es_contar', 'br_musculo', 'br_vecino', 'br_cerebro',
    'br_aceite', 'br_intestino', 'es_bano', 'br_huesos', 'br_sol', 'br_sangre', 'br_madre', 'br_colegio', 'es_papel']}
VARIANTES.update({'es_palma': 'es_lentejas', 'es_cuatro': 'es_cuatro0'})
ANA = {}; HASTA_Y = {}; DENTRO = {}; DESDE_Y = {}; DESDE_X = {}
ENTERA = {'br_cerebro_b', 'br_musculo_b', 'br_intestino_b', 'br_huesos_b', 'br_sangre_b'}
CAJA_ANA = (0.40, 0.62, 0.40, 0.52)
BOCAS = {n: ('es_lentejas_k', CAJA_ANA) for n in ['es_plato', 'es_contar', 'es_lentejas', 'es_master', 'es_cuatro0']}
CAJA_ANA_LEJOS = (0.70, 0.95, 0.33, 0.45)
CAJA_ANA_LEJOS = (0.66, 0.97, 0.30, 0.47)
BOCAS.update({n: ('es_foto_k', CAJA_ANA_LEJOS) for n in ['es_foto', 'es_consulta']})
BOCAS.update({n: (n + '_k', CAJA_ANA_LEJOS) for n in ['es_aceite', 'es_bano', 'es_papel']})
BOCAS.update({'pp_voy': ('pp_voy_k', (0.25, 0.75, 0.25, 0.45)), 'pp_pollo': ('pp_pollo2_k', (0.35, 0.70, 0.44, 0.60))})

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
    if os.path.exists(f'crudo/{CRUDO.get(v, v)}.png'):
        carga(v).save(f'img/{k}.jpg', quality=92)
VARIANTES.update(ANA)
VARIANTES = {k: v for k, v in VARIANTES.items() if os.path.exists(f'crudo/{CRUDO.get(k, k)}.png')}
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
    rx, ry = (xs.max() - xs.min()) / 2 + 60, (ys.max() - ys.min()) / 2 + 12
    yy, xx = np.ogrid[:H, :W]
    m = ((xx - mx) / rx) ** 2 + ((yy - my) / ry) ** 2 <= 1
    al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)))
    out = np.dstack([b.astype('uint8'), al]); out[al == 0, :3] = 0
    osc = (out[..., :3].max(2) < 90) & (al > 0)          # restos sueltos (un punto de la sonrisa vieja): color de piel
    lb, nn = ndi.label(osc)
    if nn > 1:
        tam = ndi.sum(osc, lb, range(1, nn + 1)); piel = np.median(out[(al > 200) & ~osc & (out[..., :3].max(2) > 150), :3], axis=0)
        for k in range(nn):
            if tam[k] < 0.2 * tam.max(): out[lb == k + 1, :3] = piel
    Image.fromarray(out, 'RGBA').save(f'img/{capa}_boca.png', optimize=True)
    print(capa, 'boca en', int(mx), int(my))

