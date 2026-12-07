"""Portada de «Fibermaxxing» (1080x1920): un único título escrito con tiza en la pizarra de la cocina. Un solo dibujo
(crudo/portada_4.png), sin empalmes (la versión anterior unía dos dibujos y se veían las estanterías repetidas).
Las letras se colocan en el centro exacto de la imagen con un ligero zoom."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as ndi
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shorts', 'ComingSoon.ttf')
im = Image.open('crudo/portada_4.png').convert('RGB'); a = np.asarray(im).astype(int)
m = a.max(2) < 80
l, k = ndi.label(ndi.binary_opening(m, iterations=4)); i = int(np.argmax(ndi.sum(m, l, range(1, k + 1)))) + 1
ys, xs = np.nonzero(l == i); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
d = ImageDraw.Draw(im)
txt = 'FIBERMAXXiNG'
tam = 400
while True:
    f = ImageFont.truetype(F, tam); bb = d.textbbox((0, 0), txt, font=f)
    if bb[2] - bb[0] <= (x1 - x0) * 0.88 and bb[3] - bb[1] <= (y1 - y0) * 0.45: break
    tam -= 4
x = (x0 + x1) / 2 - (bb[2] - bb[0]) / 2 - bb[0]; y = (y0 + y1) / 2 - (bb[3] - bb[1]) / 2 - bb[1] - (y1 - y0) * 0.05
capa = Image.new('L', im.size, 0); dc = ImageDraw.Draw(capa)
g = max(3, tam // 13)
for dx in range(g):
    for dy in range(g):
        dc.text((x + dx - g / 2, y + dy - g / 2), txt, font=f, fill=255)
ruido = (np.random.default_rng(1).random(im.size[::-1]) > 0.18).astype('uint8') * 255
capa = Image.fromarray((np.asarray(capa).astype(int) * ruido // 255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.8))
im.paste(Image.new('RGB', im.size, (250, 250, 242)), (0, 0), capa)
sub = Image.new('L', im.size, 0); ds = ImageDraw.Draw(sub)
yy = y + bb[3] + (y1 - y0) * 0.1
ds.line((x + bb[0] + 20, yy, x + bb[2] - 20, yy + 8), fill=255, width=max(6, tam // 14))
im.paste(Image.new('RGB', im.size, (140, 220, 120)), (0, 0), sub.filter(ImageFilter.GaussianBlur(1)))
cxl, cyl = (x + bb[0] + x + bb[2]) / 2, (y + bb[1] + yy) / 2
z = 1.0
while True:
    s = 1080 / im.width * z; top = cyl * s - 960; left = cxl * s - 540
    if top >= 0 and left >= 0 and left + 1080 <= im.width * s and top + 1920 <= im.height * s: break
    z += 0.01
big = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
big.crop((round(left), round(top), round(left) + 1080, round(top) + 1920)).save('entrega/Portada-Fibermaxxing.jpg', quality=92)
print('pizarra', x0, x1, y0, y1, 'zoom', round(z, 2))
