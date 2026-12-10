"""Capas de animación limitada del plano fijo «la entrevista» (crudo/mf_1.png): cada edición crudo/cv_*.png
deja solo lo que cambia en el lado de su personaje (chico rosa a la izquierda, entrevistadora a la derecha). Cada edición se lleva antes al marco del plano (sale ~1 % ampliada), como RGBA
(img/cv_*.png). Bocas (cv_vboca, cv_rboca) y parpadeos: solo la mancha de cambio de la cara, en elipse.
  python3 capas.py"""
import glob, os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

BASE = 'crudo/mf_4.png'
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
# cara de la entrevistadora: centro de su pelo castaño (lado derecho)
pelo = (np.abs(r - 75) < 25) & (np.abs(g - 50) < 22) & (np.abs(b - 37) < 22)
pelo[:, :int(0.5 * W)] = False
lp, npl = ndi.label(ndi.binary_opening(pelo, iterations=2)); kp = int(np.argmax(ndi.sum(lp > 0, lp, range(1, npl + 1)))) + 1
pys, pxs = np.nonzero(lp == kp)
vx, vy = int(pxs.mean()), int(pys.min() + 0.55 * (pys.max() - pys.min()))
print('chico', rx, ry, int(rr), 'cara entrevistadora', vx, vy, 'pelo', pxs.min(), pxs.max(), pys.min(), pys.max())
vx, vy = 1185, 1285   # centro de su cara medido a mano (el pelo la descentraba)
cab_vet = ((xx - vx) / (0.105 * W)) ** 2 + ((yy - vy) / (0.068 * H)) ** 2 <= 1   # óvalo de su cara
bajo = yy > int(0.3 * H)
lado_chico = (xx < int(0.5 * W)) & bajo
lado_vet = (xx > int(0.38 * W)) & ~cab_chico & bajo
CABEZA = {'cv_r_camara', 'cv_r_asiente', 'cv_r_barbilla'}


def guardar(e, m, nom, blur=3):
    m = m.copy(); m[:40] = m[-40:] = False; m[:, :40] = m[:, -40:] = False   # los bordes, siempre del plano (la alineación deja rayas negras)
    al = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(blur)))
    out = np.dstack([e.astype('uint8'), al]); out[al == 0, :3] = 0
    Image.fromarray(out, 'RGBA').save(f'img/{nom}.png', optimize=True)
    print(nom, '%.1f%%' % (m.mean() * 100))


def capa(nom):
    quien = 'ROSA' if nom.startswith('cv_r_') else 'VET'
    if nom in CABEZA: quien = 'CAB'
    e = np.asarray(alineada(nom, A)).astype(int)
    d = np.abs(a - e).max(2) > 45
    lado = lado_vet if quien == 'VET' else lado_chico
    if nom in ('cv_e_arriba', 'cv_e_crece', 'cv_e_mas', 'cv_e_quita'):   # la mano alzada sube por encima de la línea de corte
        lado = lado | ((yy > int(0.2 * H)) & (xx > int(0.6 * W)))
    d &= lado
    if quien == 'VET':
        d &= ~cab_vet
    elif quien == 'ROSA':
        d &= ~cab_chico
    d = ndi.binary_opening(d, iterations=2)
    lab, n = ndi.label(ndi.binary_dilation(d, iterations=8))
    m = np.isin(lab, [i + 1 for i, t in enumerate(ndi.sum(d, lab, range(1, n + 1))) if t > 1500]) if n else d
    m = ndi.binary_fill_holes(m) & lado
    if nom == 'cv_e_palma':   # la IA le cambió la blusa a beige: solo el brazo
        bl = (a.min(2) > 215) & (np.abs(a - e).max(2) > 12) & (xx > int(0.74 * W))
        m &= ~ndi.binary_dilation(bl, iterations=6)
    if quien != 'CAB': m &= ~(cab_vet if quien == 'VET' else cab_chico)
    guardar(e, m, nom)


def cara(nom, zona, una=False):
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
        ex, ey = (xs.max() - xs.min()) / 2 + 10, (ys.max() - ys.min()) / 2 + 10
        m |= ((xx - mx) / ex) ** 2 + ((yy - my) / ey) ** 2 <= 1
    guardar(e, m, nom, blur=2)


for f in sorted(glob.glob('crudo/cv_*.png')):
    nom = os.path.basename(f)[:-4]
    if nom in ('cv_eboca', 'cv_rboca', 'cv_parp'):
        continue
    capa(nom)
cara('cv_eboca', cab_vet & (yy > 1315), una=True)
cara('cv_rboca', cab_chico & (yy > ry + 0.3 * rr), una=True)
import shutil
cara('cv_parp', cab_vet & (yy < 1315), una=True)
shutil.move('img/cv_parp.png', 'img/cv_e_parp.png')
cara('cv_parp', ((xx - rx) ** 2 + (yy - ry) ** 2 <= (rr * 1.4) ** 2) & (yy < ry + 0.3 * rr) & (xx < int(0.45 * W)), una=True)   # parpadeo del chico
shutil.move('img/cv_parp.png', 'img/cv_r_parp.png')
