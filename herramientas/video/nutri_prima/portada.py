"""Portada de Instagram del vídeo de La prima (1080x1920; texto dentro de la franja 3:4 central).
El fondo (salón) es cargado: el texto va sobre carteles blancos con borde para que se lea."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shorts', 'portadas'))
import portadas as P
from PIL import Image, ImageDraw, ImageFilter
im = Image.open('img/br_comida_b.jpg').convert('RGB')
# reencuadre 9:16 que deja a la abuela bajo el título y a las dos primas por encima del cartel de abajo
im = im.crop((100, 120, 1436, 2472)).resize((1080, 1920), Image.LANCZOS).convert('RGBA')

def cartel(caja, ang):
    x0, y0, x1, y1 = caja
    c = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((x0 + 12, y0 + 14, x1 + 12, y1 + 14), radius=34, fill=(0, 0, 0, 110))  # sombra
    d.rounded_rectangle(caja, radius=34, fill=(255, 255, 255, 255), outline=(25, 25, 25, 255), width=8)
    c = c.rotate(ang, center=((x0 + x1) / 2, (y0 + y1) / 2), resample=Image.BICUBIC)
    im.alpha_composite(c)

cartel((50, 50, 1030, 300), -1.5)
cartel((40, 1580, 1040, 1860), 1.5)
P.linea(im, '8 KiLOS EN 1 MES', 72, 100, 'negro', 3)
P.linea(im, 'POR SU PRiMA', 180, 105, 'negro', 5)
P.linea(im, '«UY, ESTÁS MÁS', 1600, 95, 'rojo', 7)
P.linea(im, 'RELLENiTA, ¿NO?»', 1725, 95, 'rojo', 9)
P.letras(im)
im.convert('RGB').save('entrega/Portada-La-prima.jpg', quality=92)
