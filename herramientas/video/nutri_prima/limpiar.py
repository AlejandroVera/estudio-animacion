"""Textos que la IA escribe en inglés en los dibujos ya preparados (img/): se rellenan con el color de alrededor.
Se ejecuta después de preparar.py.  python3 limpiar.py"""
import numpy as np
from PIL import Image, ImageDraw


def tapa(n, poli, muestra):
    im = Image.open(f'img/{n}.jpg').convert('RGB'); a = np.asarray(im)
    if len(muestra) == 3:
        col = muestra                              # color fijo
    else:
        mx0, my0, mx1, my1 = muestra
        col = tuple(int(v) for v in np.median(a[my0:my1, mx0:mx1].reshape(-1, 3), 0))
    ImageDraw.Draw(im).polygon(poli, fill=col)
    im.save(f'img/{n}.jpg', quality=92)


caja = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
tapa('br_puerta_b', caja(1022, 415, 1285, 495), (1040, 380, 1270, 405))         # cartel «Diet Plan» de la pared
for n in ('br_tres', 'br_tres_b'):                                             # «SHAKE POWER» en la chaqueta
    tapa(n, caja(800, 680, 890, 778), (790, 782, 815, 800))
for n in ('br_puerta', 'br_puerta_b'):                                         # «Diet plan» en la hoja
    tapa(n, [(934, 1394), (1062, 1407), (1078, 1460), (931, 1441)], (250, 248, 244))
print('textos tapados')
