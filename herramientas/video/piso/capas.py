"""Capas del plano fijo del sofá (crudo/loc_sofa.png): chico rosa a la izquierda, Marta a la derecha. Cada edición
crudo/cv_* deja solo lo que cambia en el lado de su personaje (img/cv_*.png); bocas y parpadeos, solo la mancha de la cara.
  python3 capas.py"""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
from preparar import alineada

A = Image.open('crudo/loc_sofa.png').convert('RGB')
a = np.asarray(A).astype(int)
H, W = a.shape[:2]
A.save('img/es_charla.jpg', quality=92)
yy, xx = np.ogrid[:H, :W]
r, g, b = a[..., 0], a[..., 1], a[..., 2]
mag = (r > 150) & (g < 120) & (b > 110) & (r - g > 80)
lab, n = ndi.label(mag)
k = int(np.argmax(ndi.sum(mag, lab, range(1, n + 1)))) + 1
dt = ndi.distance_transform_edt(ndi.binary_fill_holes(lab == k))
ry, rx = np.unravel_index(int(np.argmax(dt)), dt.shape); rr = float(dt[ry, rx])
cab_chico = (xx - rx) ** 2 + (yy - ry) ** 2 <= (rr * 1.05) ** 2
vx, vy = 1090, 1290                       # cara de Marta (medida a mano)
cab_m = ((xx - vx) / 150) ** 2 + ((yy - vy) / 190) ** 2 <= 1
print('chico', rx, ry, int(rr))
bajo = yy > int(0.3 * H)
lado_r = (xx < int(0.62 * W)) & bajo
lado_m = (xx > int(0.55 * W)) & ~cab_chico & bajo
CON_CARA = {'cv_r_encoge', 'cv_m_sorbe', 'cv_m_encoge'}   # el gesto cambia también la cara


def guardar(e, m, nom, blur=3):
    m = m.copy(); m[:40] = m[-40:] = False; m[:, :40] = m[:, -40:] = False
    al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(blur)))
    out = np.dstack([e.astype('uint8'), al]); out[al == 0, :3] = 0
    Image.fromarray(out, 'RGBA').save(f'img/{nom}.png', optimize=True)
    print(nom, '%.1f%%' % (m.mean() * 100))


def capa(nom):
    rosa = nom.startswith('cv_r_')
    e = np.asarray(alineada(nom, A)).astype(int)
    lado = lado_r if rosa else lado_m
    d = (np.abs(a - e).max(2) > 45) & lado
    cara = cab_chico if rosa else cab_m
    if nom not in CON_CARA: d &= ~cara
    d = ndi.binary_opening(d, iterations=2)
    lab, n = ndi.label(ndi.binary_dilation(d, iterations=8))
    m = np.isin(lab, [i + 1 for i, t in enumerate(ndi.sum(d, lab, range(1, n + 1))) if t > 1500]) if n else d
    m = ndi.binary_fill_holes(m) & lado
    if nom not in CON_CARA: m &= ~cara
    guardar(e, m, nom)


def cara(nom, zona, sale):
    e = np.asarray(alineada(nom, A)).astype(int)
    d = ndi.binary_opening((np.abs(a - e).max(2) > 50) & zona, iterations=2)
    lab, n = ndi.label(ndi.binary_dilation(d, iterations=6))
    tam = ndi.sum(d, lab, range(1, n + 1))
    kk = [i + 1 for i, t in enumerate(tam) if t > 0.05 * tam.max()]
    ys, xs = np.nonzero(np.isin(lab, kk) & d)
    mx, my = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    ex, ey = (xs.max() - xs.min()) / 2 + 10, (ys.max() - ys.min()) / 2 + 10
    guardar(e, ((xx - mx) / ex) ** 2 + ((yy - my) / ey) ** 2 <= 1, sale, blur=2)


for nom in ['cv_r_rodilla', 'cv_r_pecho', 'cv_r_encoge', 'cv_m_sorbe', 'cv_m_dedo', 'cv_m_encoge']:
    capa(nom)
cara('sofa_rboca', cab_chico & (yy > ry + 0.3 * rr), 'cv_rboca')
cara('sofa_mboca', cab_m & (yy > vy + 30), 'cv_mboca')
cara('cv_r_parpadeo', cab_chico & (yy < ry + 0.3 * rr), 'cv_r_parp')
cara('cv_m_parpadeo', cab_m & (yy < vy + 40), 'cv_m_parp')
