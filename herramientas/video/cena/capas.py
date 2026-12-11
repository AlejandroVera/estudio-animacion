"""Capas de animación limitada del plano fijo «la cena de empresa» (crudo/mf_1.png): cada edición crudo/cv_*.png
deja solo lo que cambia en el lado de su personaje (chico rosa a la izquierda, jefe de pie a la derecha, compañeros en el medio). Cada edición se lleva antes al marco del plano (sale ~1 % ampliada), como RGBA
(img/cv_*.png). Bocas (cv_jboca, cv_rboca) y parpadeos: solo la mancha de cambio de la cara, en elipse.
  python3 capas.py"""
import glob, os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

BASE = 'crudo/mf_1.png'
_p = open('preparar.py').read()
exec(_p[_p.index('def carga'):_p.index('for k, v in BASES.items():')])   # carga() y alineada()
A = Image.open(BASE).convert('RGB')
a = np.asarray(A).astype(int)
H, W = a.shape[:2]
A.save('img/es_charla.jpg', quality=92)
yy, xx = np.ogrid[:H, :W]
# cabeza magenta del chico
r, g, b = a[..., 0], a[..., 1], a[..., 2]
mag = (r > 150) & (g < 120) & (b > 110) & (r - g > 80)
lab, n = ndi.label(mag)
k = int(np.argmax(ndi.sum(mag, lab, range(1, n + 1)))) + 1
cab = ndi.binary_fill_holes(lab == k)
dt = ndi.distance_transform_edt(cab)
ry, rx = np.unravel_index(int(np.argmax(dt)), dt.shape)
rr = float(dt[ry, rx])
cab_chico = (xx - rx) ** 2 + (yy - ry) ** 2 <= (rr * 1.05) ** 2
# cara del jefe (medida a mano) y cabezas de los compañeros de mesa
vx, vy = 1300, 945
cab_vet = ((xx - vx) / 150) ** 2 + ((yy - vy) / 165) ** 2 <= 1   # óvalo de la cara del jefe
compas = np.zeros((H, W), bool)
for cx, cy, cr in ((540, 1040, 125), (740, 960, 125), (930, 960, 105)):
    compas |= (xx - cx) ** 2 + (yy - cy) ** 2 <= cr ** 2
lado_chico = (xx < int(0.45 * W)) & (yy > int(0.2 * H))
lado_vet = (xx > int(0.4 * W)) & ~cab_chico & (yy > int(0.08 * H)) & ~compas
zona_comp = (xx > int(0.2 * W)) & (xx < int(0.74 * W)) & (yy > int(0.3 * H)) & (yy < int(0.52 * H)) & ~cab_chico
CABEZA = {'cv_r_camara'}


def guardar(e, m, nom, blur=3):
    m = m.copy(); m[:40] = m[-40:] = False; m[:, :40] = m[:, -40:] = False   # los bordes, siempre del plano (la alineación deja rayas negras)
    al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(blur)))
    out = np.dstack([e.astype('uint8'), al]); out[al == 0, :3] = 0
    Image.fromarray(out, 'RGBA').save(f'img/{nom}.png', optimize=True)
    print(nom, '%.1f%%' % (m.mean() * 100))


def capa(nom):
    quien = 'ROSA' if nom.startswith('cv_r_') else 'COMP' if nom.startswith('cv_c_') else 'VET'
    if nom in CABEZA: quien = 'CAB'
    e = np.asarray(alineada(nom, A)).astype(int)
    d = np.abs(a - e).max(2) > (25 if quien == 'COMP' else 45)   # manos de piel sobre la pared amarilla: poco contraste
    lado = lado_vet if quien == 'VET' else zona_comp if quien == 'COMP' else lado_chico
    d &= lado
    if quien == 'VET':
        d &= ~cab_vet
    elif quien == 'ROSA':
        d &= ~cab_chico
    d = ndi.binary_opening(d, iterations=2)
    lab, n = ndi.label(ndi.binary_dilation(d, iterations=8))
    m = np.isin(lab, [i + 1 for i, t in enumerate(ndi.sum(d, lab, range(1, n + 1))) if t > (400 if quien == 'COMP' else 1500)]) if n else d
    m = ndi.binary_fill_holes(m) & lado
    if quien in ('VET', 'ROSA'): m &= ~(cab_vet if quien == 'VET' else cab_chico)
    guardar(e, m, nom)


def cara(nom, zona, una=False, margen=10):
    e = np.asarray(alineada(nom, A)).astype(int)
    d = (np.abs(a - e).max(2) > 50) & zona
    d = ndi.binary_opening(d, iterations=2)
    lab, n = ndi.label(ndi.binary_dilation(d, iterations=6))
    if not n:
        print(nom, 'SIN CAMBIO'); return
    tam = ndi.sum(d, lab, range(1, n + 1))
    m = np.zeros(d.shape, bool)
    grupos = [[i + 1 for i, t in enumerate(tam) if t > 0.05 * tam.max()]] if una else [[i + 1] for i, t in enumerate(tam) if t > 0.25 * tam.max()]
    for kk in grupos:
        ys, xs = np.nonzero(np.isin(lab, kk) & d)
        mx, my = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
        ex, ey = (xs.max() - xs.min()) / 2 + margen, (ys.max() - ys.min()) / 2 + margen
        m |= ((xx - mx) / ex) ** 2 + ((yy - my) / ey) ** 2 <= 1
    guardar(e, m, nom, blur=2)


for f in sorted(glob.glob('crudo/cv_*.png')):
    nom = os.path.basename(f)[:-4]
    if nom in ('cv_jboca', 'cv_rboca', 'cv_parp'):
        continue
    capa(nom)
cara('cv_jboca', cab_vet & (yy > 945), una=True)
cara('cv_rboca', ((xx - rx) ** 2 + (yy - ry) ** 2 <= (rr * 1.4) ** 2) & (yy > ry + 0.25 * rr) & (xx < int(0.45 * W)), una=True, margen=25)
import shutil
cara('cv_parp', cab_vet & (yy < 945), una=True)
shutil.move('img/cv_parp.png', 'img/cv_j_parp.png')
cara('cv_parp', ((xx - rx) ** 2 + (yy - ry) ** 2 <= (rr * 1.4) ** 2) & (yy < ry + 0.3 * rr) & (xx < int(0.45 * W)), una=True, margen=40)   # parpadeo del chico
shutil.move('img/cv_parp.png', 'img/cv_r_parp.png')
