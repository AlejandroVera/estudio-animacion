"""Portada de «La cena de empresa» (1080x1920): un único dibujo (crudo/portada_r1.png: el jefe enseña un cartel en blanco junto al chico, que le mira
escéptico; la sala se amplió alrededor para que el cartel quedase en el centro) y el título escrito a rotulador en el cartel, centrado en la imagen."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as ndi
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shorts', 'ComingSoon.ttf')
im = Image.open('crudo/portada_r1.png').convert('RGB'); a = np.asarray(im).astype(int)
m = (a.min(2) > 246) & (a.max(2) - a.min(2) < 8)   # blanco puro (la pared es rosada)
l, k = ndi.label(ndi.binary_opening(m, iterations=6)); i = int(np.argmax(ndi.sum(m, l, range(1, k + 1)))) + 1
ys, xs = np.nonzero(l == i)
x0, x1 = np.percentile(xs, 2), np.percentile(xs, 98); y0, y1 = np.percentile(ys, 2), np.percentile(ys, 98)
d = ImageDraw.Draw(im)
lineas = [('LA CENA', (25, 25, 30)), ('DE EMPRESA', (215, 30, 45))]
ancho = (x1 - x0) * 0.9   # entre las manos que sujetan el papel
tams = []
for t, _ in lineas:
    tam = 400
    while True:
        f = ImageFont.truetype(F, tam); bb = d.textbbox((0, 0), t, font=f)
        if bb[2] - bb[0] <= ancho: break
        tam -= 4
    tams.append(min(tam, 300))
tams = [min(tams)] * 2  # mismo tamaño las dos líneas
alto = sum(tams) * 1.05
cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
y = cy - alto / 2
cajas = []
for (t, col), tam in zip(lineas, tams):
    f = ImageFont.truetype(F, tam); bb = d.textbbox((0, 0), t, font=f)
    x = cx - (bb[2] - bb[0]) / 2 - bb[0]
    capa = Image.new('L', im.size, 0); dc = ImageDraw.Draw(capa)
    g = max(3, tam // 12)
    for dx in range(g):
        for dy in range(g):
            dc.text((x + dx - g / 2, y + dy - g / 2 - bb[1] + tam * 0.1), t, font=f, fill=255)
    im.paste(Image.new('RGB', im.size, col), (0, 0), capa.filter(ImageFilter.GaussianBlur(0.7)))
    cajas.append((x + bb[0], y, x + bb[2], y + tam))
    y += tam * 1.05
sub = Image.new('L', im.size, 0); ds = ImageDraw.Draw(sub)
c = cajas[-1]; yy = c[3] + tams[-1] * 0.08
ds.line((c[0] + 10, yy + 6, c[2] - 10, yy - 4), fill=255, width=max(8, tams[-1] // 11))
im.paste(Image.new('RGB', im.size, (215, 30, 45)), (0, 0), sub.filter(ImageFilter.GaussianBlur(1)))
cyl = (cajas[0][1] + yy) / 2
w = 2 * min(cx, im.width - cx) - 4   # lo más ancho posible con el cartel justo en el centro
h = w * 16 / 9
left, top = cx - w / 2, min(max(cyl - h / 2, 0), im.height - h)
s = 1080 / w; z = round(im.width / w, 2)
big = im.crop((round(left), round(top), round(left + w), round(top + h))).resize((1080, 1920), Image.LANCZOS)
os.makedirs('entrega', exist_ok=True)
big.save('entrega/Portada-La-cena-de-empresa.jpg', quality=92)
print('papel', int(x0), int(x1), int(y0), int(y1), 'tamaños', tams, 'zoom', round(z, 2))
