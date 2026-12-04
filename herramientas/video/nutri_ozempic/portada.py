"""Portada de «Ozempic» (1080x1920): un único título, «AQUÍ NO HAY OZEMPIC», escrito a mano en el cartel pegado en el
escaparate de la consulta (crudo/portada_3.png, vista de frente) y encuadrado para que las letras queden en el centro."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shorts', 'ComingSoon.ttf')
im = Image.open('crudo/portada_3.png').convert('RGB'); a = np.asarray(im).astype(int)
m = (a.min(2) > 236) & (a.max(2) - a.min(2) < 14); m[:int(a.shape[0] * 0.3)] = False; m[int(a.shape[0] * 0.65):] = False
l, k = ndi.label(ndi.binary_opening(m, iterations=3)); i = int(np.argmax(ndi.sum(m, l, range(1, k + 1)))) + 1
ys, xs = np.nonzero(l == i)
x0, x1, y0, y1 = np.percentile(xs, 2), np.percentile(xs, 98), np.percentile(ys, 2), np.percentile(ys, 98)
d = ImageDraw.Draw(im)
LIN = [('AQUÍ', 0.2, (30, 30, 30)), ('NO HAY', 0.5, (30, 30, 30)), ('OZEMPiC', 0.8, (205, 30, 35))]
tam = 400
while True:
    f = ImageFont.truetype(F, tam)
    if max(d.textbbox((0, 0), t, font=f)[2] - d.textbbox((0, 0), t, font=f)[0] for t, _, _ in LIN) <= (x1 - x0) * 0.86 and \
       sum(d.textbbox((0, 0), t, font=f)[3] - d.textbbox((0, 0), t, font=f)[1] for t, _, _ in LIN) <= (y1 - y0) * 0.78:
        break
    tam -= 4
cajas = []
for txt, cy, col in LIN:
    bb = d.textbbox((0, 0), txt, font=f)
    x = (x0 + x1) / 2 - (bb[2] - bb[0]) / 2 - bb[0]; y = y0 + (y1 - y0) * cy - (bb[3] - bb[1]) / 2 - bb[1]
    g = max(3, tam // 13)
    for dx in range(g):
        for dy in range(g):
            d.text((x + dx - g / 2, y + dy - g / 2), txt, font=f, fill=col)
    cajas.append((x + bb[0], y + bb[1], x + bb[2], y + bb[3]))
cxl = (min(c[0] for c in cajas) + max(c[2] for c in cajas)) / 2; cyl = (cajas[0][1] + cajas[-1][3]) / 2
z = 1.12
while True:
    s = 1080 / im.width * z; top = cyl * s - 960; left = cxl * s - 540
    if top >= 0 and left >= 0 and left + 1080 <= im.width * s and top + 1920 <= im.height * s: break
    z += 0.01
big = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
big.crop((round(left), round(top), round(left) + 1080, round(top) + 1920)).save('entrega/Portada-Ozempic.jpg', quality=92)
print('cartel', int(x0), int(x1), int(y0), int(y1), 'zoom', round(z, 2))
