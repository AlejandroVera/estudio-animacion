"""Portadas de «Actividades»: el título va dibujado dentro de la escena (mural del polideportivo, letras de barro, espejo de baile).
  python3 portada.py"""
from PIL import Image
for n, sal in [('muro', 'Portada-Actividades'), ('barro', 'Portada-Actividades_barro'), ('espejo', 'Portada-Actividades_espejo')]:
    im = Image.open(f'crudo/portada_{n}.png').convert('RGB')
    w, h = im.size; hh = int(w * 16 / 9)
    if hh <= h: im = im.crop((0, (h - hh) // 2, w, (h - hh) // 2 + hh))
    im.resize((1080, 1920), Image.LANCZOS).save(f'entrega/{sal}.jpg', quality=93)
