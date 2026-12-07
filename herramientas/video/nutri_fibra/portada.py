"""Portada de «Fibermaxxing» (1080x1920): un único título escrito con tiza en la pizarra de la cocina, en el centro.
La pizarra de crudo/portada_1.png quedaba en el tercio de arriba: se añade por encima un trozo de estanterías de
crudo/portada_2.png (la misma cocina, mismo estilo) con un fundido y se encuadra con las letras en el centro exacto."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shorts', 'ComingSoon.ttf')
p1 = np.asarray(Image.open('crudo/portada_1.png').convert('RGB')).astype(float)
p2 = np.asarray(Image.open('crudo/portada_2.png').convert('RGB')).astype(float)
ALTO, FUN = 480, 70                      # filas de estantería que se añaden arriba y fundido
arriba = p2[:ALTO + FUN].copy()
t = np.linspace(0, 1, FUN)[:, None, None]
abajo = p1.copy()
abajo[:FUN] = arriba[ALTO:] * (1 - t) + abajo[:FUN] * t
im = Image.fromarray(np.concatenate([arriba[:ALTO], abajo]).astype('uint8'))
# pizarra (en portada_1: x 171-1372, y 641-1094) en el lienzo nuevo
x0, x1, y0, y1 = 171, 1372, 641 + ALTO, 1094 + ALTO
d = ImageDraw.Draw(im)
txt = 'FIBERMAXXiNG'
tam = 400
while True:
    f = ImageFont.truetype(F, tam); bb = d.textbbox((0, 0), txt, font=f)
    if bb[2] - bb[0] <= (x1 - x0) * 0.9 and bb[3] - bb[1] <= (y1 - y0) * 0.6: break
    tam -= 4
cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
x, y = cx - (bb[2] - bb[0]) / 2 - bb[0], cy - (bb[3] - bb[1]) / 2 - bb[1]
capa = Image.new('L', im.size, 0); dc = ImageDraw.Draw(capa)
g = max(3, tam // 13)
for dx in range(g):
    for dy in range(g):
        dc.text((x + dx - g / 2, y + dy - g / 2), txt, font=f, fill=255)
ruido = (np.random.default_rng(1).random(im.size[::-1]) > 0.18).astype('uint8') * 255
capa = Image.fromarray((np.asarray(capa).astype(int) * ruido // 255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.8))
im.paste(Image.new('RGB', im.size, (250, 250, 242)), (0, 0), capa)
# subrayado de tiza verde debajo, como en las pizarras de cocina
sub = Image.new('L', im.size, 0); ds = ImageDraw.Draw(sub)
yy = y + bb[3] + 0.18 * (y1 - y0) * 0.5
ds.line((x + bb[0] + 20, yy, x + bb[2] - 20, yy + 8), fill=255, width=max(6, tam // 14))
im.paste(Image.new('RGB', im.size, (140, 220, 120)), (0, 0), sub.filter(ImageFilter.GaussianBlur(1)))
cyl = (y + bb[1] + yy) / 2
s = 1080 / im.width
top = cyl * s - 960
big = im.resize((1080, round(im.height * s)), Image.LANCZOS)
top = max(0, min(top, big.height - 1920))
big.crop((0, round(top), 1080, round(top) + 1920)).save('entrega/Portada-Fibermaxxing.jpg', quality=92)
print('centro del título en', round(cyl * s - top), 'de 1920')
