"""Textos en inglés de los dibujos: el sello «PAID» de los contratos pasa a «VENDIDO».  python3 limpiar.py (tras preparar.py)"""
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype('../../shorts/ComingSoon.ttf', 36)
PAPEL = (246, 244, 238); ROJO = (196, 44, 40)
for n, caja, extra in [('br_fondo', (797, 1702, 945, 1748), [(722, 1688, 795, 1722)]), ('br_fondo_b', (800, 1702, 948, 1752), [])]:
    im = Image.open(f'img/{n}.jpg').convert('RGB'); d = ImageDraw.Draw(im)
    for e in [caja] + extra:
        d.rectangle(e, fill=PAPEL)
    x0, y0, x1, y1 = caja
    d.rounded_rectangle((x0 - 4, y0 - 2, x1 + 8, y1 + 4), radius=6, outline=ROJO, width=5)
    w = d.textlength('VENDIDO', font=F)
    for dx in (0, 1, 2):
        d.text(((x0 + x1) / 2 - w / 2 + 2 + dx, y0 - 4), 'VENDIDO', font=F, fill=ROJO)
    im.save(f'img/{n}.jpg', quality=92)
print('sellos en castellano')
