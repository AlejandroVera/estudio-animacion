"""Portada de «Speed dating» (1080x1920): un único título escrito con tiza en la pizarra del bar, en el centro exacto.
La pizarra de crudo/portada_3.png quedaba en el tercio de arriba: se le pone encima el techo alto de crudo/portada_4.png
(misma escena, mismo estilo) con un fundido, y así la pizarra baja al centro."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shorts', 'ComingSoon.ttf')
p3 = np.asarray(Image.open('crudo/portada_3.png').convert('RGB')).astype(float)
p4 = np.asarray(Image.open('crudo/portada_4.png').convert('RGB')).astype(float)
R4, R3, FUN = 780, 120, 140          # techo de la 4 hasta R4; desde R3 la 3; fundido de FUN filas
arriba = p4[:R4]
abajo = p3[R3:]
t = np.linspace(0, 1, FUN)[:, None, None]
abajo[:FUN] = p4[R4:R4 + FUN] * (1 - t) + abajo[:FUN] * t
im = Image.fromarray(np.concatenate([arriba, abajo]).astype('uint8'))
W = im.width; H = round(W * 16 / 9)
im = im.crop((0, 0, W, H))
# pizarra (en la 3: x 200-1360, y 360-1050) en el lienzo nuevo
x0, x1 = 230, 1330
y0, y1 = 360 - R3 + R4, 1050 - R3 + R4
d = ImageDraw.Draw(im)
cajas = []
for txt, cy, alto in [('SPEED', y0 + (y1 - y0) * 0.32, 0.36), ('DATiNG', y0 + (y1 - y0) * 0.7, 0.36)]:
    tam = int((y1 - y0) * alto)
    while True:
        f = ImageFont.truetype(F, tam); bb = d.textbbox((0, 0), txt, font=f)
        if bb[2] - bb[0] <= (x1 - x0) * 0.8: break
        tam -= 4
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    x, y = (x0 + x1) / 2 - w / 2 - bb[0], cy - h / 2 - bb[1]
    capa = Image.new('L', im.size, 0); dc = ImageDraw.Draw(capa)
    g = max(3, tam // 14)
    for dx in range(g):
        for dy in range(g):
            dc.text((x + dx - g / 2, y + dy - g / 2), txt, font=f, fill=255)
    # tiza: trazo con grano
    ruido = (np.random.default_rng(1).random(im.size[::-1]) > 0.18).astype('uint8') * 255
    capa = Image.fromarray((np.asarray(capa).astype(int) * ruido // 255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.8))
    col = (255, 120, 190) if txt == 'DATiNG' else (245, 245, 238)
    im.paste(Image.new('RGB', im.size, col), (0, 0), capa)
    cajas.append((x + bb[0], y + bb[1], x + bb[2], y + bb[3]))
cy = (cajas[0][1] + cajas[1][3]) / 2
s = 1080 / W
out = im.resize((1080, round(H * s)), Image.LANCZOS)
print('centro de las letras en', round(cy * s), 'de', out.height, '| x', round((min(c[0] for c in cajas) + max(c[2] for c in cajas)) / 2 * s))
out.crop((0, 0, 1080, 1920)).save('entrega/Portada-Speed-dating.jpg', quality=92)
