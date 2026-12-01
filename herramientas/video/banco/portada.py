"""Portada de «El banco» (1080x1920): un único título, integrado en el dibujo: escrito en la valla de la promotora
(crudo/portada_4.png, edición del plano fijo con la valla en blanco) y la valla en el centro de la imagen."""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shorts', 'ComingSoon.ttf')
im = Image.open('crudo/portada_4.png').convert('RGB')
a = np.asarray(im).astype(int)
# panel blanco de la valla: la mancha blanca más grande de la mitad de arriba
blanco = a.min(2) > 235; blanco[a.shape[0] // 2:] = False
lab, n = ndi.label(blanco); k = int(np.argmax(ndi.sum(blanco, lab, range(1, n + 1)))) + 1
ys, xs = np.nonzero(lab == k); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
d = ImageDraw.Draw(im)


def linea(txt, cy, alto, col):
    tam = alto
    while True:
        f = ImageFont.truetype(F, tam)
        bb = d.textbbox((0, 0), txt, font=f)
        if bb[2] - bb[0] <= (x1 - x0) * 0.9: break
        tam -= 4
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    x, y = (x0 + x1) / 2 - w / 2 - bb[0], cy - h / 2 - bb[1]
    g = max(3, tam // 16)
    for dx in range(g):
        for dy in range(g):
            d.text((x + dx, y + dy), txt, font=f, fill=col)


h = y1 - y0
linea('120 PiSOS', y0 + h * 0.3, int(h * 0.38), (25, 70, 150))
linea('¿PARA QUiÉN?', y0 + h * 0.72, int(h * 0.34), (205, 40, 40))
# a 1080 de ancho, bajando el dibujo para que la valla quede en el centro; arriba, el cielo
im = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS)
s = 1080 / a.shape[1]
cy = (y0 + y1) / 2 * s
B = int(960 - cy)
cielo = tuple(int(v) for v in np.median(np.asarray(im)[5:40, 200:880].reshape(-1, 3), 0))
out = Image.new('RGB', (1080, 1920), cielo)
out.paste(im.crop((0, 0, 1080, 1920 - B)), (0, B))
# transición suave del cielo de relleno al dibujo
o = np.asarray(out).astype(float); t = np.linspace(0, 1, 60)[:, None, None]
o[B:B + 60] = o[B:B + 60] * t + np.array(cielo) * (1 - t)
fin = Image.fromarray(o.astype('uint8'))
# unas nubes en el cielo de relleno, copiadas de las del propio dibujo (sin ellas el cielo quedaba liso)
nubes = fin.crop((0, B + 40, 1080, B + 160))
_q = np.asarray(nubes).astype(int)
_mk = ndi.binary_opening((_q.min(2) > 240) & (_q.max(2) - _q.min(2) < 12), iterations=4)
_lb, _n = ndi.label(_mk); _mk = np.isin(_lb, [i + 1 for i, t in enumerate(ndi.sum(_mk, _lb, range(1, _n + 1))) if t > 800])
_mk = ndi.binary_dilation(ndi.binary_fill_holes(_mk), iterations=3)
m = Image.fromarray(_mk.astype('uint8') * 255).filter(__import__('PIL.ImageFilter', fromlist=['x']).GaussianBlur(2))
for (x, y, esp) in [(120, int(B * 0.25), True), (-260, int(B * 0.6), False)]:
    n = nubes.transpose(Image.FLIP_LEFT_RIGHT) if esp else nubes; mm = m.transpose(Image.FLIP_LEFT_RIGHT) if esp else m
    fin.paste(n, (x, y), mm)
fin.save('entrega/Portada-El-banco.jpg', quality=92)
print('valla', x0, x1, y0, y1, 'baja', B)
