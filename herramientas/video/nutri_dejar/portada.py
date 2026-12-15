"""Portadas de «Dejar el Ozempic»: el título va dibujado dentro de la escena (vapor de la bechamel, croquetas, bocadillo)."""
from PIL import Image
for n, s in [('portada_1', 'Portada-Dejar-Ozempic.jpg'), ('portada_2', 'Portada-Dejar-Ozempic_croquetas.jpg'), ('portada_3', 'Portada-Dejar-Ozempic_cama.jpg')]:
    Image.open(f'crudo/{n}.png').convert('RGB').resize((1080, 1920), Image.LANCZOS).save(f'entrega/{s}', quality=93)
