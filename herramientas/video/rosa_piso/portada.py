"""Portadas de «Compartir piso»: el título va dibujado dentro de la escena (vapor de la cena, imanes de la nevera, pintada).
  python3 portada.py"""
from PIL import Image
for n, sal in [('vapor', 'Portada-Compartir-piso'), ('nevera', 'Portada-Compartir-piso_nevera'), ('pared', 'Portada-Compartir-piso_pared')]:
    im = Image.open(f'crudo/portada_{n}.png').convert('RGB')
    w, h = im.size; hh = int(w * 16 / 9)
    if hh <= h: im = im.crop((0, (h - hh) // 2, w, (h - hh) // 2 + hh))
    im.resize((1080, 1920), Image.LANCZOS).save(f'entrega/{sal}.jpg', quality=93)
