"""El título del PDF va DENTRO del documento: «PROPUESTA DE CONVIVENCIA» escrito en la barra gris de arriba del documento
(en vez de un rótulo flotante).  python3 limpiar.py (tras preparar.py)"""
from PIL import Image, ImageDraw, ImageFont
F = '../../shorts/ComingSoon.ttf'
im = Image.open('img/br_pdf.jpg').convert('RGB'); d = ImageDraw.Draw(im)
x0, x1, y0, y1 = 302, 1171, 387, 526
for txt, cy, frac in [('PROPUESTA DE', 0.32, 0.36), ('CONVIVENCIA', 0.72, 0.38)]:
    tam = 120
    while True:
        f = ImageFont.truetype(F, tam); bb = d.textbbox((0, 0), txt, font=f)
        if bb[2] - bb[0] <= (x1 - x0) * 0.86 and bb[3] - bb[1] <= (y1 - y0) * frac: break
        tam -= 2
    x = (x0 + x1) / 2 - (bb[2] - bb[0]) / 2 - bb[0]; y = y0 + (y1 - y0) * cy - (bb[3] - bb[1]) / 2 - bb[1]
    for dx in (0, 1, 2):
        d.text((x + dx, y), txt, font=f, fill=(35, 35, 40))
im.save('img/br_pdf.jpg', quality=92)
print('título dentro del PDF')
