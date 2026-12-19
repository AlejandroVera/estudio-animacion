"""Escribe en la pantalla del móvil los mensajes de la paciente de la gamba («¿Puedo?», «¿Y esta?»): img/br_gamba_p.jpg y img/br_gamba_b_p.jpg.
  python3 mensajes.py"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 68)


def escribe(src, dst, txt, caja):
    im = Image.open(f'img/{src}.jpg').convert('RGB')
    x0, y0, x1, y1 = caja
    a = np.asarray(im)[y0:y1, x0:x1].reshape(-1, 3).astype(int)
    fondo = tuple(np.median(a, 0).astype(int))           # color de la burbuja
    d = ImageDraw.Draw(im)
    w = d.textlength(txt, font=F)
    d.text((x0 + 42, (y0 + y1) / 2), txt, font=F, fill=(40, 40, 40), anchor='lm')
    im.save(f'img/{dst}.jpg', quality=95)
    print(dst, fondo, w)


escribe('br_gamba', 'br_gamba_p', '¿Puedo?', (330, 1705, 730, 1815))
escribe('br_gamba_b', 'br_gamba_b_p', '¿Y esta?', (330, 1975, 730, 2060))

# A br_polvoron_c le faltaba la pupila del ojo derecho (la IA solo dibujó una): se pinta igual que la otra, pegada al
# lado izquierdo del ojo. Ejecutar DESPUÉS de preparar.py (que rehace img/).
im = Image.open('img/br_polvoron_c.jpg').convert('RGB')
ImageDraw.Draw(im).ellipse((810, 793, 836, 823), fill=(4, 3, 1))
im.save('img/br_polvoron_c.jpg', quality=95)
