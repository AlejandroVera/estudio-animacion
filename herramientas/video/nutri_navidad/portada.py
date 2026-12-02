"""Portada de «Cena de Navidad» (1080x1920): un único título, integrado en el dibujo: escrito en el cartel en blanco de la
pared del restaurante (crudo/portada_5.png) y el cartel en el centro exacto de la imagen (se mide el cartel y se
encuadra con un pequeño zoom)."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shorts', 'ComingSoon.ttf')
im = Image.open('crudo/portada_5.png').convert('RGB')
a = np.asarray(im).astype(int)
blanco = a.min(2) > 232
blanco[:int(a.shape[0] * 0.25)] = False; blanco[int(a.shape[0] * 0.65):] = False
lab, n = ndi.label(blanco); k = int(np.argmax(ndi.sum(blanco, lab, range(1, n + 1)))) + 1
ys, xs = np.nonzero(lab == k); x0, x1, y0, y1 = np.percentile(xs, 1), np.percentile(xs, 99), np.percentile(ys, 1), np.percentile(ys, 99)
d = ImageDraw.Draw(im)


def linea(txt, cy, alto, col):
    tam = alto
    while True:
        f = ImageFont.truetype(F, tam)
        bb = d.textbbox((0, 0), txt, font=f)
        if bb[2] - bb[0] <= (x1 - x0) * 0.86: break
        tam -= 4
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    x, y = (x0 + x1) / 2 - w / 2 - bb[0], cy - h / 2 - bb[1]
    g = max(3, tam // 14)
    for dx in range(g):
        for dy in range(g):
            d.text((x + dx - g / 2, y + dy - g / 2), txt, font=f, fill=col)
    return (x + bb[0], y + bb[1], x + bb[2], y + bb[3])


h = y1 - y0
c1 = linea('FOTO DE', y0 + h * 0.3, int(h * 0.4), (30, 30, 30))
c2 = linea('CADA PLATO', y0 + h * 0.72, int(h * 0.4), (205, 35, 40))
# centro de las LETRAS (no del cartel) en el centro exacto del 1080x1920: zoom y recorte
cxl, cyl = (min(c1[0], c2[0]) + max(c1[2], c2[2])) / 2, (c1[1] + c2[3]) / 2
z = max(1080 / a.shape[1], 1920 / a.shape[0], 1.0) * 1.0
while True:
    s = 1080 / a.shape[1] * z
    top = cyl * s - 960; left = cxl * s - 540
    if top >= 0 and left >= 0 and left + 1080 <= a.shape[1] * s and top + 1920 <= a.shape[0] * s: break
    z += 0.01
big = im.resize((round(a.shape[1] * s), round(a.shape[0] * s)), Image.LANCZOS)
out = big.crop((round(left), round(top), round(left) + 1080, round(top) + 1920))
out.save('entrega/Portada-Cena-de-Navidad.jpg', quality=92)
print('zoom', round(z, 2), 'centro letras en', round(cxl * s - left), round(cyl * s - top))
