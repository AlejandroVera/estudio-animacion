"""Carteles en inglés de los dibujos (MERRY CHRISTMAS, OCCUPIED) -> castellano: una edición que solo cambia el texto,
alineada con la base, y de ella se copia la zona del cartel a la base y a sus gestos.  python3 limpiar.py (tras preparar.py)"""
import numpy as np
from PIL import Image, ImageFilter
exec(open('preparar.py').read().split('for k, v in BASES.items()')[0])
CARTELES = [('br_langos', 'br_langos_es', (150, 280, 1536, 480), ['br_langos', 'br_langos_b']),
            ('br_cientifica', 'br_cientifica_es', (1000, 230, 1536, 600), ['br_cientifica', 'br_cientifica_b']),
            ('br_bano', 'br_bano_es', (100, 540, 330, 760), ['br_bano'])]
for base, ed, (x0, y0, x1, y1), dibs in CARTELES:
    A = carga(base)
    E = np.asarray(alineada(ed, A)).astype(float)
    m = np.zeros(E.shape[:2], 'uint8'); m[y0:y1, x0:x1] = 255
    al = np.asarray(Image.fromarray(m).filter(ImageFilter.GaussianBlur(6))).astype(float)[..., None] / 255
    for d in dibs:
        a = np.asarray(Image.open(f'img/{d}.jpg').convert('RGB')).astype(float)
        Image.fromarray((a * (1 - al) + E * al).astype('uint8')).save(f'img/{d}.jpg', quality=92)
    print(base, 'cartel en castellano')
# hoja del examen: ponía «EXAM» en inglés -> se borra y se escribe «EXAMEN» a mano, girado como la hoja
from PIL import ImageDraw, ImageFont
F = ImageFont.truetype('../../shorts/ComingSoon.ttf', 26)
for d in ['br_examen', 'br_examen_b']:
    im = Image.open(f'img/{d}.jpg').convert('RGB')
    papel = im.getpixel((860, 1700))
    ImageDraw.Draw(im).polygon([(880, 1622), (944, 1624), (910, 1734), (866, 1732)], fill=papel)
    t = Image.new('RGBA', (170, 60), (0, 0, 0, 0)); dt = ImageDraw.Draw(t)
    for dx in (0, 1):
        dt.text((4 + dx, 6), 'EXAMEN', font=F, fill=(30, 30, 30, 255))
    t = t.rotate(-74, expand=True, resample=Image.BICUBIC)
    im.paste(t, (868, 1612), t)
    im.save(f'img/{d}.jpg', quality=92)
print('examen en castellano')
