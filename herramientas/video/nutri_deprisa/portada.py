"""Portada de «Comer deprisa» (1080x1920): el título está DIBUJADO en la escena por la IA (letras que se traga la
aspiradora, crudo/portada_e3.png); aquí solo se recorta para dejarlo en el centro."""
from PIL import Image
im = Image.open('crudo/portada_e3.png').convert('RGB'); w, h = im.size
cy = int(h * 0.54); H = 2 * (h - cy); W = int(H * 9 / 16); x0 = (w - W) // 2
im.crop((x0, cy - H // 2, x0 + W, cy + H // 2)).resize((1080, 1920), Image.LANCZOS).save('entrega/Portada-Comer-deprisa.jpg', quality=92)
