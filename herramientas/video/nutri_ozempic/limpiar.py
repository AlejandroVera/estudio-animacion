"""Textos en inglés de los dibujos -> castellano o fuera.  python3 limpiar.py (tras preparar.py)
  - diploma de la cola («CERTIFIED NUTRITIONIST»): se borra y quedan rayas como en los demás diplomas de Ana;
  - calendario antiguo («DATE»): se borra;
  - móvil de la prima («BEFORE / AFTER»): «ANTES» / «DESPUÉS» con la letra de los rótulos."""
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype('../../shorts/ComingSoon.ttf', 70)
im = Image.open('img/br_ahora.jpg').convert('RGB'); d = ImageDraw.Draw(im)
papel = im.getpixel((300, 640))
d.rectangle((285, 515, 615, 618), fill=papel)
for y, x0, x1 in [(540, 330, 560), (590, 300, 600)]:
    d.line((x0, y, x1, y), fill=(60, 50, 45), width=4)
im.save('img/br_ahora.jpg', quality=92)
im = Image.open('img/br_antes.jpg').convert('RGB'); d = ImageDraw.Draw(im)
d.rectangle((800, 720, 920, 760), fill=im.getpixel((790, 740)))
im.save('img/br_antes.jpg', quality=92)
im = Image.open('img/br_prima.jpg').convert('RGB'); d = ImageDraw.Draw(im)
blanco = im.getpixel((700, 720))
d.rectangle((480, 750, 735, 830), fill=blanco); d.rectangle((860, 750, 1080, 830), fill=blanco)
for txt, cx in [('ANTES', 610), ('DESPUÉS', 965)]:
    w = d.textlength(txt, font=F)
    for dx in (0, 2):
        d.text((cx - w / 2 + dx, 745), txt, font=F, fill=(30, 30, 30))
im.save('img/br_prima.jpg', quality=92)
print('textos en castellano')
# el cartel de la fachada (en blanco en el dibujo): «AQUÍ NO HAY OZEMPIC» escrito a mano, en tres líneas
for n in ['es_fachada', 'br_cola']:
    im = Image.open(f'img/{n}.jpg').convert('RGB'); d = ImageDraw.Draw(im)
    x0, x1, y0, y1 = 1112, 1372, 930, 1430
    LIN = [('AQUÍ', 0.22, (30, 30, 30)), ('NO HAY', 0.5, (30, 30, 30)), ('OZEMPiC', 0.78, (200, 30, 35))]
    tam = 130      # el mismo tamaño para las tres líneas: el que cabe en la más larga
    while max(d.textbbox((0, 0), t, font=ImageFont.truetype('../../shorts/ComingSoon.ttf', tam))[2] for t, _, _ in LIN) > (x1 - x0) * 0.92:
        tam -= 4
    f = ImageFont.truetype('../../shorts/ComingSoon.ttf', tam)
    for txt, cy, col in LIN:
        bb = d.textbbox((0, 0), txt, font=f)
        x = (x0 + x1) / 2 - (bb[2] - bb[0]) / 2 - bb[0]; y = y0 + (y1 - y0) * cy - (bb[3] - bb[1]) / 2 - bb[1]
        g = max(3, tam // 14)
        for dx in range(g):
            for dy in range(g):
                d.text((x + dx, y + dy), txt, font=f, fill=col)
    im.save(f'img/{n}.jpg', quality=92)
print('cartel escrito')
# la hoja del plan ponía «Meal Plan» y etiquetas en inglés en su columna izquierda: se borra la columna
im = Image.open('img/es_senora_plan.jpg').convert('RGB'); d = ImageDraw.Draw(im)
d.polygon([(760, 1428), (812, 1428), (806, 1584), (736, 1584)], fill=(250, 250, 247))
im.save('img/es_senora_plan.jpg', quality=92)
print('hoja del plan sin inglés')
