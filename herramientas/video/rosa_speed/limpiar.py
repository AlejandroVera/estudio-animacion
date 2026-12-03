"""Textos en inglés de los dibujos: el «Back» de la cabecera del chat se borra (queda solo la flecha).
  python3 limpiar.py (tras preparar.py)"""
from PIL import Image, ImageDraw
im = Image.open('img/br_chat.jpg').convert('RGB')
fondo = im.getpixel((470, 300))
ImageDraw.Draw(im).rectangle((300, 305, 445, 372), fill=fondo)
im.save('img/br_chat.jpg', quality=92)
print('chat sin «Back»')
