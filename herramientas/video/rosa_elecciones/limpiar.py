"""Textos que la IA escribe mal: el bocadillo «GOOD MORNING» del vecino se tapa con la pared del gesto sin bocadillo
(el «Buenos días» lo dice su voz).  python3 limpiar.py  (después de preparar.py)"""
from PIL import Image
a = Image.open('img/br_vecino.jpg').convert('RGB'); b = Image.open('img/br_vecino_b.jpg').convert('RGB')
caja = (760, 360, 1410, 840)
a.paste(b.crop(caja), caja[:2]); a.save('img/br_vecino.jpg', quality=92)
print('bocadillo quitado')
