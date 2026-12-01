"""Portada de «El banco» (1080x1920): el plano de los dos en el banco frente a la obra, título arriba y remate en rojo
abajo, en carteles blancos centrados (sin girar, a petición de Alejandro)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shorts', 'portadas'))
import portadas as P
from PIL import Image, ImageDraw
im = Image.open('img/es_charla.jpg').convert('RGB')
c = Image.open('img/cv_s_tu.png'); im.paste(c, (0, 0), c)          # el señor le señala
im = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS)
y0 = (im.height - 1920) // 2
im = im.crop((0, y0, 1080, y0 + 1920)).convert('RGBA')


def cartel(caja):
    x0, y0, x1, y1 = caja
    capa = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    d.rounded_rectangle((x0 + 12, y0 + 14, x1 + 12, y1 + 14), radius=34, fill=(0, 0, 0, 110))
    d.rounded_rectangle(caja, radius=34, fill=(255, 255, 255, 255), outline=(25, 25, 25, 255), width=8)
    im.alpha_composite(capa)


cartel((60, 60, 1020, 320))
cartel((60, 1600, 1020, 1860))
def centrada(texto, y, tam, color, semilla):
    # P.linea deja el halo en la capa y las letras en P.PENDIENTES: se mide SOLO la tinta de las letras y se
    # desplazan halo y letras juntos al centro exacto
    capa = Image.new('RGBA', im.size, (0, 0, 0, 0))
    P.linea(capa, texto, y, tam, color, semilla)
    letras = P.PENDIENTES.pop()
    bb = letras.getbbox()
    dx = round(540 - (bb[0] + bb[2]) / 2)
    for src in (capa, letras):
        mov = Image.new('RGBA', im.size, (0, 0, 0, 0)); mov.paste(src, (dx, 0), src)
        if src is capa:
            im.alpha_composite(mov)
        else:
            P.PENDIENTES.append(mov)

centrada('120 PiSOS NUEVOS', 88, 82, 'negro', 3)
centrada('¿PARA QUiÉN?', 195, 100, 'negro', 5)
centrada('PARA ALQUiLÁRTELOS', 1630, 74, 'rojo', 7)
centrada('A Ti', 1735, 105, 'rojo', 9)
P.letras(im)
im.convert('RGB').save('entrega/Portada-El-banco.jpg', quality=92)
