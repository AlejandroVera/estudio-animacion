"""Montador VERTICAL (9:16) para shorts/reels: copia de herramientas/video/montar.py (que NO se toca).
Los fondos horizontales se encuadran en vertical: `zoom` 1 = alto completo del dibujo, `cx`/`cy` = centro del
recorte (en fracciones). Rótulos y objetos en coordenadas de pantalla 1080x1920.

Montador del MODO INVENTARIO: fondo dibujado + personaje del inventario (postura, ojos, boca, complementos)
+ boca que habla con la voz + rótulos a mano + objetos + dibujos alternos de los secundarios.

python3 herramientas/video/montar.py <proyecto>/plan.json <salida.mp4> [--frames t1,t2,...]
  --frames: solo saca JPG de esos instantes (junto a la salida) para revisar antes de renderizar.
Las rutas del plan son relativas a la carpeta del plan; «inv:capas/x.webp» = una pieza del inventario.
Formato del plan: ver .claude/skills/video-inventario/SKILL.md.
"""
import json, sys, os, math, random, re, subprocess, unicodedata
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
INV = os.path.normpath(os.path.join(AQUI, '..', '..', 'public', 'personajes', 'chico-magenta', 'inventario'))
M = json.load(open(INV + '/inventario.json'))
W, H, FPS = 1080, 1920, 25

plan = json.load(open(sys.argv[1]))
BASE = os.path.dirname(os.path.abspath(sys.argv[1]))
OUT = sys.argv[2]
SOLO = None
if '--frames' in sys.argv:
    SOLO = [float(x) for x in sys.argv[sys.argv.index('--frames') + 1].split(',')]

palabras = [w for w in json.load(open(os.path.join(BASE, plan['alineacion'])))['palabras'] if w['tipo'] == 'word']
DUR = plan.get('duracion') or palabras[-1]['fin'] + 0.4


def img(p):
    if p.startswith('inv:'):
        return _img(os.path.join(INV, p[4:]))
    return _img(p if p.startswith('/') else os.path.join(BASE, p))


@lru_cache(None)
def _img(p):
    return Image.open(p).convert('RGBA')


@lru_cache(None)
@lru_cache(None)
def pantalon_escena(nombre):
    """En los dibujos de escena con él dentro, pasa a gris el pantalón vaquero (solo por debajo de su cabeza)."""
    import numpy as np
    from scipy import ndimage as ndi
    im = img(nombre).convert('RGB')
    if PANTALON != 'gris':
        return im
    a = np.asarray(im).astype(np.float32)
    r_, g_, b_ = a[..., 0], a[..., 1], a[..., 2]
    mag = (r_ > 150) & (g_ < 120) & (b_ > 110) & (r_ - g_ > 80)
    lab, n = ndi.label(mag)
    if not n:
        return im
    tam = ndi.sum(mag, lab, range(1, n + 1))
    i = int(np.argmax(tam))
    if tam[i] < 2000:
        return im
    dt = ndi.distance_transform_edt(ndi.binary_fill_holes(lab == i + 1))
    y, x = np.unravel_index(int(np.argmax(dt)), dt.shape)
    r = float(dt[y, x])
    zona = np.zeros(mag.shape, bool)
    zona[int(y + r * 1.1):, max(0, int(x - 3 * r)):int(x + 3 * r)] = True
    azul = zona & (b_ > r_ + 25) & (b_ > g_ + 5) & (b_ < 215)
    lum = 0.3 * r_ + 0.59 * g_ + 0.11 * b_
    gris = np.clip(lum * 0.95 + 28, 0, 255)
    for k in range(3):
        a[..., k] = np.where(azul, gris + (k - 1) * 2, a[..., k])
    return Image.fromarray(a.astype('uint8'))


def fondo(nombre, zoom, cx, cy, encima=None):
    """Fondo a 1920x1080 con encuadre (zoom y centro en fracciones). `encima`: capa RGBA del mismo tamaño que
    el dibujo (la boca abierta dibujada de esa escena)."""
    # «sin_recolor»: dibujos con cosas azules que no son su pantalón (el edredón de la cama)
    recolor = os.path.basename(nombre).startswith(('es_', 'br_')) and not any(
        os.path.basename(nombre).startswith(p) for p in plan.get('sin_recolor', []))
    im = pantalon_escena(nombre) if recolor else img(nombre).convert('RGB')
    if encima:
        im = im.convert('RGBA')
        im.alpha_composite(img(encima).resize(im.size, Image.LANCZOS))
        im = im.convert('RGB')
    w, h = im.size
    ch = h / zoom
    cw = ch * W / H
    if cw > w:  # dibujo ya vertical o muy estrecho
        cw = w
        ch = cw * H / W
    x0 = min(max(cx * w - cw / 2, 0), w - cw)
    y0 = min(max(cy * h - ch / 2, 0), h - ch)
    from PIL import ImageFilter
    return im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS).filter(
        ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))


def encuadre(nombre, zoom, cx, cy):
    """Origen y escala del recorte de `fondo` (para pasar coordenadas del dibujo a la pantalla)."""
    w, h = img(nombre).size
    ch = h / zoom
    cw = ch * W / H
    if cw > w:
        cw = w
        ch = cw * H / W
    x0 = min(max(cx * w - cw / 2, 0), w - cw)
    y0 = min(max(cy * h - ch / 2, 0), h - ch)
    return x0, y0, W / cw


@lru_cache(None)
def cara_escena(nombre):
    """Cara del protagonista dentro de un dibujo de escena: su cabeza es la única mancha magenta grande.
    Devuelve (cx, cy, r, caja_boca, color) en píxeles del dibujo, o None si no se le ve la boca."""
    import numpy as np
    from scipy import ndimage as ndi
    a = np.asarray(img(nombre).convert('RGB')).astype(int)
    r_, g_, b_ = a[..., 0], a[..., 1], a[..., 2]
    mag = (r_ > 150) & (g_ < 120) & (b_ > 110) & (r_ - g_ > 80)
    lab, n = ndi.label(mag)
    if not n:
        return None
    tam = ndi.sum(mag, lab, range(1, n + 1))
    for i in np.argsort(tam)[::-1][:3]:
        if tam[i] < 2000:
            break
        m = ndi.binary_fill_holes(lab == i + 1)
        dt = ndi.distance_transform_edt(m)
        y, x = np.unravel_index(int(np.argmax(dt)), dt.shape)
        r = float(dt[y, x])
        y0, y1, x0, x1 = int(y + 0.3 * r), int(y + 0.85 * r), int(x - 0.55 * r), int(x + 0.55 * r)
        zona = a[y0:y1, x0:x1]
        dentro = m[y0:y1, x0:x1]
        osc = (zona.max(2) < 100) & ndi.binary_dilation(dentro, iterations=3)
        lb, k = ndi.label(osc)
        mejor = None
        for j in range(1, k + 1):
            yy, xx = np.nonzero(lb == j)
            alto, ancho = yy.max() - yy.min() + 1, xx.max() - xx.min() + 1
            if ancho < 0.15 * r or alto > 0.3 * r or ancho > 0.9 * r:
                continue
            if mejor is None or len(yy) > mejor[0]:
                mejor = (len(yy), [x0 + xx.min(), y0 + yy.min(), x0 + xx.max() + 1, y0 + yy.max() + 1])
        if mejor:
            col = tuple(int(v) for v in np.median(a[m & mag], 0))
            return x, y, r, mejor[1], col
    return None


def boca_en_escena(im, nombre, z, cx, cy, forma):
    """Pega la boca que habla en la cara de un dibujo de escena (borra antes su raya de boca)."""
    c = cara_escena(nombre)
    if not c:
        return
    hx, hy, r, bk, col = c
    x0, y0, k = encuadre(nombre, z, cx, cy)
    rr = r * k
    caja = [(bk[0] - x0) * k, (bk[1] - y0) * k, (bk[2] - x0) * k, (bk[3] - y0) * k]
    m = rr * 0.06
    ImageDraw.Draw(im).rounded_rectangle((caja[0] - m, caja[1] - m, caja[2] + m, caja[3] + m), radius=m * 1.5,
                                          fill=col + (255,))
    L = M['capas'][forma]
    bb = M['bocaBase']
    # la boca nueva, centrada donde estaba la raya, al tamaño de esa cabeza (un poco menor: la cabeza
    # de la escena se mide por dentro del contorno)
    ancho_raya = caja[2] - caja[0]
    esc = max(rr, ancho_raya / max(bb[2] - bb[0], 0.1)) * 0.95
    li = capa(forma).resize((max(1, round(L['w'] * esc)), max(1, round(L['h'] * esc))), Image.LANCZOS)
    bcx, bcy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
    mx, my = (caja[0] + caja[2]) / 2, (caja[1] + caja[3]) / 2
    im.alpha_composite(li, (round(mx + (L['x'] - bcx) * esc), round(my + (L['y'] - bcy) * esc)))


def capa(nombre):
    return img(f'{INV}/capas/{nombre}.webp')


PANTALON = plan.get('pantalon')


@lru_cache(None)
def cuerpo_img(cuerpo):
    base = img(f'{INV}/cuerpos/{cuerpo}.webp').copy()
    if PANTALON == 'gris':
        import numpy as np
        a = np.asarray(base).astype(np.float32)
        r, g, b = a[..., 0], a[..., 1], a[..., 2]
        azul = (b > r + 25) & (b > g + 5)
        lum = 0.3 * r + 0.59 * g + 0.11 * b
        gris = np.clip(lum * 0.95 + 28, 0, 255)
        for k in range(3):
            a[..., k] = np.where(azul, gris + (k - 1) * 2, a[..., k])
        base = Image.fromarray(a.astype('uint8'), 'RGBA')
    return base


@lru_cache(None)
def cadera(cuerpo):
    """Fila donde se apoya en el asiento (arriba del pantalón o de la manta), desde los pies."""
    import numpy as np
    a = np.asarray(img(f'{INV}/cuerpos/{cuerpo}.webp')).astype(int)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    m = (al > 200) & (((b > r + 25) & (b > g + 5)) | ((r > 150) & (g < 90) & (b < 90)))
    filas = np.nonzero(m.sum(1) > a.shape[1] * 0.12)[0]
    return int(filas.min()) if len(filas) else int(a.shape[0] * 0.55)


@lru_cache(None)
def apoyo(cuerpo):
    """Fila más baja donde el cuerpo es ancho (para tumbados: lo que descansa en el cojín, no una mano que cuelga)."""
    import numpy as np
    a = np.asarray(img(f'{INV}/cuerpos/{cuerpo}.webp'))[..., 3] > 128
    filas = np.nonzero(a.sum(1) > a.shape[1] * 0.6)[0]
    return int(filas.max()) if len(filas) else a.shape[0]


def personaje(cuerpo, capas, alto, espejo):
    return _personaje(cuerpo, capas, int(round(alto)), espejo)


@lru_cache(None)
def _personaje(cuerpo, capas, alto, espejo):
    """Cuerpo del inventario con sus capas, escalado a `alto` px. Devuelve imagen y punto de los pies."""
    c = M['cuerpos'][cuerpo]
    base = cuerpo_img(cuerpo)
    cx, cy, r = c['cabeza']
    pad = int(r * 1.6)
    lienzo = Image.new('RGBA', (base.width + 2 * pad, base.height + 2 * pad), (0, 0, 0, 0))
    lienzo.paste(base, (pad, pad))
    hay_boca = any(k and M['capas'][k]['tipo'] == 'boca' for k in capas)
    bk = c.get('boca')
    if hay_boca and not bk:
        capas = tuple(k for k in capas if not k or M['capas'][k]['tipo'] != 'boca')  # boca tapada
        hay_boca = False
    dx = dy = 0.0
    if hay_boca:
        # se borra la raya de la boca dibujada (con un poco de margen) antes de pegar la nueva
        m = r * 0.05
        col = tuple(c.get('colorCabeza') or (221, 60, 190)) + (255,)
        ImageDraw.Draw(lienzo).rounded_rectangle(
            (pad + bk[0] - m, pad + bk[1] - m, pad + bk[2] + m, pad + bk[3] + m), radius=m * 1.5, fill=col)
        bb = M['bocaBase']
        dx = (bk[0] + bk[2]) / 2 - (cx + (bb[0] + bb[2]) / 2 * r)
        dy = (bk[1] + bk[3]) / 2 - (cy + (bb[1] + bb[3]) / 2 * r)
    for k in capas:
        if not k:
            continue
        L = M['capas'][k]
        if c['sinCara'] and L['tipo'] != 'boca':
            continue
        ox, oy = (dx, dy) if L['tipo'] == 'boca' else (0, 0)
        li = capa(k).resize((max(1, round(L['w'] * r)), max(1, round(L['h'] * r))), Image.LANCZOS)
        lienzo.alpha_composite(li, (round(pad + cx + L['x'] * r + ox), round(pad + cy + L['y'] * r + oy)))
    s = alto / c['h']
    im = lienzo.resize((max(1, round(lienzo.width * s)), max(1, round(lienzo.height * s))), Image.LANCZOS)
    if espejo:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    pie_x = (pad + c['w'] / 2) * s
    if espejo:
        pie_x = im.width - pie_x
    return im, pie_x, (pad + c['h']) * s


def vocales(texto):
    t = unicodedata.normalize('NFD', texto.lower())
    return [ch for ch in t if ch in 'aeiou']


def _envolvente():
    """Energía de la voz por fotograma (la boca sigue al SONIDO real, no a un reparto de las palabras)."""
    import numpy as np
    sr = 16000
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', os.path.join(BASE, plan['audio']), '-f', 's16le', '-ac', '1',
                          '-ar', str(sr), '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32)
    hop = sr // FPS
    n = len(x) // hop
    # energía de la banda de la voz (quita graves y siseos), en ventanas de un fotograma
    rms = np.array([np.sqrt((x[i * hop:(i + 1) * hop] ** 2).mean() + 1e-9) for i in range(n)])
    db = 20 * np.log10(rms + 1e-9)
    ref = np.percentile(db[db > db.max() - 60], 95)
    v = np.clip((db - (ref - 30)) / 30, 0, 1)  # 0 silencio, 1 voz fuerte
    v = np.convolve(v, [0.25, 0.5, 0.25], mode='same')
    # boca abierta en el NÚCLEO de cada sílaba: donde la energía está cerca de su máximo local (±3 fotogramas)
    # y hay voz; así se abre y cierra al ritmo de las sílabas (~4-6 por segundo) en vez de quedarse abierta
    loc = np.array([v[max(0, i - 3):i + 4].max() for i in range(n)])
    abierta = (v > 0.38) & (v >= 0.72 * loc)
    # solo dentro de las palabras (las respiraciones entre frases no mueven la boca)
    dentro = np.zeros(n, bool)
    for w in palabras:
        dentro[max(0, int((w['inicio'] - 0.03) * FPS)):int((w['fin'] + 0.03) * FPS) + 1] = True
    abierta &= dentro[:n] if len(dentro) >= n else np.pad(dentro, (0, n - len(dentro)))
    # tramos abiertos largos (más de «boca_max» fotogramas, 5 por defecto): se cierran en el valle más hondo
    MAXA = plan.get('boca_max', 5)
    i = 0
    while i < n:
        if abierta[i]:
            j = i
            while j < n and abierta[j]:
                j += 1
            if j - i > max(MAXA, 4):        # se cierra en el valle más hondo y se vuelve a mirar el primer trozo
                k = i + 2 + int(np.argmin(v[i + 2:j - 2]))
                abierta[k] = False
                if 'boca_max' in plan:
                    continue
            i = j
        else:
            i += 1
    for i in range(1, n - 1):
        if abierta[i] and not abierta[i - 1] and not abierta[i + 1] and v[i] < 0.6:
            abierta[i] = False
    return abierta


try:
    ABIERTA = _envolvente()
except Exception as e:  # sin audio legible: reparto por palabras
    print('aviso: boca sin audio', e)
    ABIERTA = None


def vocal_en(t):
    """Vocal que suena en t según la alineación (solo para elegir la FORMA de la boca)."""
    for w in palabras:
        if w['inicio'] - 0.04 <= t < w['fin'] + 0.04:
            vs = vocales(w['texto']) or ['a']
            d = max(w['fin'] - w['inicio'], 0.01) / len(vs)
            i = min(max(int((t - w['inicio']) / d), 0), len(vs) - 1)
            return vs[i]
    return 'a'


def boca_en(t):
    """Forma de boca al hablar en el instante t (None = cerrada)."""
    if ABIERTA is not None:
        i = int(round(t * FPS))
        if i >= len(ABIERTA) or not ABIERTA[i]:
            return None
        return {'a': 'b_habla_e', 'e': 'b_habla_a', 'i': 'b_habla_a', 'o': 'b_o', 'u': 'b_o'}[vocal_en(t)]
    for w in palabras:
        if w['inicio'] - 0.02 <= t < w['fin']:
            return {'a': 'b_habla_e', 'e': 'b_habla_a', 'i': 'b_habla_a', 'o': 'b_o', 'u': 'b_o'}[vocal_en(t)]
    return None


def quien_en(t):
    """Personaje que habla en t (diálogos: cada palabra lleva «quien»); None si no hay nadie."""
    mejor, dmin = None, 0.35
    for w in palabras:
        if w['inicio'] - 0.05 <= t <= w['fin'] + 0.05:
            return w.get('quien')
        d = min(abs(t - w['inicio']), abs(t - w['fin']))
        if d < dmin:
            mejor, dmin = w.get('quien'), d
    return mejor


random.seed(3)
PARPADEOS = []
t = 1.2
while t < DUR:
    PARPADEOS.append(t)
    t += random.uniform(2.8, 4.6)


def parpadea(t):
    return any(p <= t < p + 0.12 for p in PARPADEOS)


FUENTE = os.path.join(AQUI, 'ComingSoon.ttf')
COLORES = {'blanco': (245, 245, 245), 'negro': (25, 25, 25), 'rojo': (214, 40, 40), 'azul': (40, 90, 200), 'verde': (30, 140, 60)}


OCUPADO = []
SITIOS = {}


def choca(a, b, m=30):
    return not (a[2] + m <= b[0] or b[2] + m <= a[0] or a[3] + m <= b[1] or b[3] + m <= a[1])


def sitio_rotulo(r, w, h):
    """Donde pone el rótulo sin tapar al personaje: el sitio pedido si está libre; si no, al lado de la
    cabeza (el lado con más hueco), arriba en las esquinas o abajo. Se decide una vez por rótulo."""
    k = id(r)
    if r.get('fijo'):
        return (r['x'] - (w / 2 if r.get('centro') else 0), r['y'])
    if k in SITIOS:
        return SITIOS[k]
    x = r['x'] - (w / 2 if r.get('centro') else 0)
    cands = [(x, r['y'])]
    for o in OCUPADO:
        cy = o[1] + (o[3] - o[1]) * 0.15
        hueco_izq, hueco_der = o[0], W - o[2]
        lados = [(o[2] + 50, cy), (o[0] - 50 - w, cy)]
        if hueco_izq > hueco_der:
            lados.reverse()
        cands += lados + [(o[2] + 50, cy + h * 1.3), (o[0] - 50 - w, cy + h * 1.3)]
    cands += [(60, 60), (W - 60 - w, 60), (W / 2 - w / 2, 50), (60, H - 60 - h), (W - 60 - w, H - 60 - h)]
    elegido = cands[0]
    for cx, cy in cands:
        rect = (cx, cy, cx + w, cy + h)
        if cx < 30 or cy < 20 or cx + w > W - 30 or cy + h > H - 20:
            continue
        if any(choca(rect, o) for o in OCUPADO):
            continue
        elegido = (cx, cy)
        break
    SITIOS[k] = elegido
    return elegido


def rotulo(d, r, t):
    """Texto a mano escribiéndose letra a letra, cada letra algo torcida."""
    texto = r['texto']
    n = min(len(texto), int((t - r['t0']) / r.get('vel', plan.get('vel_letra', 0.045))) + 1)
    tam = r.get('tam', 110)
    f = ImageFont.truetype(FUENTE, tam)
    col = COLORES.get(r.get('color', 'negro'))
    rnd = random.Random(hash(texto) & 0xffff)
    anchos = [f.getlength(ch) for ch in texto]
    if r.get('en_dibujo') and GEOM:
        r = dict(r, x=r['x'] * GEOM['esc'] + GEOM['ox'], y=r['y'] * GEOM['esc'] + GEOM['oy'], fijo=True)
        tam = int(tam * GEOM['esc'])
        f = ImageFont.truetype(FUENTE, tam)
        anchos = [f.getlength(ch) for ch in texto]
    x, y = sitio_rotulo(r, sum(anchos) * 1.04, tam * 1.25)
    OCUPADO.append((x, y, x + sum(anchos) * 1.04, y + tam * 1.25))
    if r.get('caja'):
        # cartelito blanco detrás (para que se lea sobre fondos cargados), crece con lo escrito
        ancho = sum(anchos[:n]) * 1.04
        m = tam * 0.25
        caja = Image.new('RGBA', d.size, (0, 0, 0, 0))
        ImageDraw.Draw(caja).rounded_rectangle((x - m, y - m * 0.6, x + ancho + m, y + tam * 1.3 + m * 0.3),
                                               radius=m, fill=(255, 255, 255, 235), outline=(30, 30, 30, 255), width=3)
        d.alpha_composite(caja)
    for i, ch in enumerate(texto[:n]):
        dy = rnd.uniform(-6, 6)
        ang = rnd.uniform(-7, 7)
        g = Image.new('RGBA', (int(tam * 1.6), int(tam * 1.6)), (0, 0, 0, 0))
        gd = ImageDraw.Draw(g)
        gd.text((tam * 0.3, tam * 0.1), ch, font=f, fill=col + (255,), stroke_width=max(2, tam // 22), stroke_fill=col + (255,))
        g = g.rotate(ang, resample=Image.BICUBIC)
        d.alpha_composite(g, (int(x - tam * 0.3), int(y + dy - tam * 0.1)))
        x += anchos[i] * 1.04


def estado(plano, t):
    """Postura, ojos y extras vigentes en t dentro del plano."""
    ev = {'cuerpo': None, 'ojos': '', 'boca': '', 'extras': []}
    for e in plano.get('eventos', []):
        if e['t'] <= t:
            for k in ('cuerpo', 'ojos', 'boca', 'extras', 'x', 'alto', 'espejo'):
                if k in e:
                    ev[k] = e[k]
    return ev


GEOM = {}


@lru_cache(None)
def centro_cabeza(nombre):
    """Centro de su cabeza magenta (fracciones del dibujo) para encuadrar en vertical; None si no sale."""
    import numpy as np
    from scipy import ndimage as ndi
    a = np.asarray(img(nombre).convert('RGB').resize((480, 268))).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (r > 150) & (g < 120) & (b > 110) & (r - g > 80)
    lab, n = ndi.label(m)
    if not n:
        return None
    tam = ndi.sum(m, lab, range(1, n + 1))
    k = int(np.argmax(tam)) + 1
    if tam[k - 1] < 300:
        return None
    ys, xs = np.nonzero(lab == k)
    return xs.mean() / 480, ys.mean() / 268


def encuadrar(nombre, plano, encima=None):
    """Recorte vertical (`zoom`, `cx`, `cy`; cx/cy 'auto' = centrado en su cabeza) o, con `marco`: el dibujo a lo
    ancho (`marco` = escala sobre el ancho de pantalla, p. ej. 1.3) centrado en `my`, y detrás el mismo dibujo
    difuminado. Guarda en GEOM cómo pasar coordenadas del dibujo (base 1920x1080) a la pantalla."""
    from PIL import ImageFilter, ImageEnhance
    full = fondo_completo(nombre, encima)
    w, h = full.size
    s = plano.get('marco')
    cab = centro_cabeza(nombre)
    if s and plano.get('lleno'):
        # dibujo ampliado por arriba y abajo (Magnific expand): pantalla completa, sin franjas difuminadas
        lien = img(plano['lleno']).convert('RGB')
        lien = lien.resize((w, round(lien.height * w / lien.width)), Image.LANCZOS)
        dy = plano['dy']
        y1, y2 = plano.get('pegar_y', (0, h))  # solo esas filas del dibujo (p. ej. sin su marco blanco)
        lien.paste(full.crop((0, y1, w, y2)), (0, dy + y1))
        cx = plano.get('cx', 'auto' if cab else 0.5)
        if cx == 'auto':
            cx = cab[0] if cab else 0.5
        cw = w / s
        ch = cw * H / W
        x0 = min(max(cx * w - cw / 2, 0), w - cw)
        yc = dy + h / 2 + plano.get('ly', 0) * h
        y0 = min(max(yc - ch / 2, 0), lien.height - ch)
        e = W / cw
        GEOM.update(esc=e * w / 1920, ox=-x0 * e, oy=(dy - y0) * e)
        return lien.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)
    cx = plano.get('cx', 'auto' if cab else 0.5)
    if cx == 'auto':
        cx = cab[0] if cab else 0.5
    if s:
        fw = int(W * s)
        fh = int(fw * h / w)
        fg = full.resize((fw, fh), Image.LANCZOS)
        x0 = min(max(cx * fw - W / 2, 0), fw - W)
        yc = plano.get('my', 0.5) * H
        y0 = yc - fh / 2
        k = max(W / w, H / h)
        bg = full.resize((int(w * k), int(h * k)), Image.LANCZOS)
        bx, by = (bg.width - W) // 2, (bg.height - H) // 2
        bg = bg.crop((bx, by, bx + W, by + H)).filter(ImageFilter.GaussianBlur(28))
        bg = ImageEnhance.Brightness(bg).enhance(0.75)
        bg.paste(fg.crop((int(x0), 0, int(x0) + W, fh)), (0, int(y0)))
        GEOM.update(esc=fw / 1920, ox=-x0, oy=y0)
        return bg
    z = plano.get('zoom', 1)
    cy = plano.get('cy', 'auto' if cab else 0.5)
    ch = h / z
    cw = ch * W / H
    if cy == 'auto':
        cy = ((cab[1] * h - 0.33 * ch) + ch / 2) / h if cab else 0.5
    x0 = min(max(cx * w - cw / 2, 0), w - cw)
    y0 = min(max(cy * h - ch / 2, 0), h - ch)
    GEOM.update(esc=(W / cw) * (w / 1920), ox=-x0 * W / cw, oy=-y0 * W / cw)
    return full.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS).filter(
        ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))


def fondo_completo(nombre, encima=None):
    recolor = os.path.basename(nombre).startswith(('es_', 'br_')) and not any(
        os.path.basename(nombre).startswith(p) for p in plan.get('sin_recolor', []))
    im = pantalon_escena(nombre) if recolor else img(nombre).convert('RGB')
    if encima:
        im = im.convert('RGBA')
        for e in (encima if isinstance(encima, (list, tuple)) else [encima]):
            im.alpha_composite(img(e).resize(im.size, Image.LANCZOS))
        im = im.convert('RGB')
    return im


def capas_vivas(plano, t):
    """ANIMACIÓN LIMITADA de diálogo (`vivas`): cada personaje tiene capas de gesto (RGBA del tamaño del dibujo,
    solo lo que cambia) que se pegan sobre el plano fijo. El que habla cambia de gesto cada `cada_habla` s, el que
    escucha cada `cada_escucha` s (None = postura base), los dos parpadean, y `gestos` [{t0, t1, quien, img, boca}]
    fuerzan un gesto concreto en su palabra. Devuelve (capas, boca del gesto activo del que habla) o None."""
    V = plano.get('vivas')
    if not V:
        return None
    habla = quien_en(t)
    capas, boca_g = [], None
    for k, (quien, c) in enumerate(V.items()):
        g = next((g for g in plano.get('gestos', []) if g['quien'] == quien and g['t0'] <= t < g.get('t1', 99)), None)
        if g:
            capas.append(g['img'])
            if quien == habla and g.get('boca'):
                boca_g = g['boca']
            continue
        lista, cada = (c.get('habla', []), c.get('cada_habla', 0.7)) if quien == habla else \
                      (c.get('escucha', [None]), c.get('cada_escucha', 1.8))
        if lista:
            n = int((t - plano['t0']) / cada)
            rnd = random.Random(n * 7919 + k * 104729 + int(plano['t0'] * 10))
            sel = lista[rnd.randrange(len(lista))]
            if sel:
                capas.append(sel)
        if c.get('parpadeo') and parpadea(t + 1.7 * k):
            capas.append(c['parpadeo'])
    return capas, boca_g


def frame(t):
    OCUPADO.clear()
    plano = [p for p in plan['planos'] if p['t0'] <= t][-1]
    z = plano.get('zoom', 1)
    nombre = plano['fondo']
    for cmb in plano.get('cambios', []):
        if cmb['t'] <= t:
            nombre = cmb['fondo']
    alt = plano.get('alterna')
    if alt and t >= alt.get('desde', 0) and t < alt.get('hasta', 999):
        # dibujos alternos a golpes (animación limitada), con un ritmo algo irregular
        k = int((t - plano['t0']) / alt['cada'])
        rnd = random.Random(k * 7919 + int(plano['t0'] * 100))
        seq = alt['imgs']
        nombre = seq[k % len(seq)] if not alt.get('azar') else seq[rnd.randrange(len(seq))]
    if plano.get('parpadeo') and parpadea(t + plano['t0'] * 0.37):
        nombre = plano['parpadeo']
    encima = None
    forma = boca_en(t) if plano.get('habla', True) else None
    if plano.get('boca') and forma and nombre in plano.get('boca_en', [nombre]):
        # boca abierta dibujada de la escena (vale para sus dibujos alternos: misma cabeza); «o/u» con su
        # propia boca redonda si la hay
        encima = plano.get('boca_o') if forma == 'b_o' and plano.get('boca_o') else plano['boca']
    if forma and plano.get('hablan'):
        # diálogo: solo se abre la boca del que habla, y solo en los dibujos donde tiene boca preparada
        b = plano['hablan'].get(quien_en(t) or '', {}).get(nombre)
        encima = (b[1] if forma == 'b_o' and len(b) > 1 else b[0]) if b else None
    if forma and nombre in plano.get('bocas', {}):
        # dibujo con la cabeza en otro sitio (se ha movido entero): su propia boca [a/e/i, o/u]
        b = plano['bocas'][nombre]
        encima = b[1] if forma == 'b_o' and len(b) > 1 else b[0]
    vivas = capas_vivas(plano, t)
    if vivas is not None:
        capas, boca_g = vivas
        if forma and boca_g:
            encima = boca_g
        encima = tuple(capas + ([encima] if encima else []))
    im = encuadrar(nombre, plano, encima).convert('RGBA')
    for o in plano.get('objetos', []):
        if o['t0'] <= t < o.get('t1', 99) and o.get('detras'):
            pegar_objeto(im, o, t)
    ev = estado(plano, t)
    if not ev['cuerpo'] and plano.get('boca_codigo'):
        forma = boca_en(t)
        if forma:
            boca_en_escena(im, nombre, z, plano.get('cx', 0.5), plano.get('cy', 0.5), forma)
    if ev['cuerpo']:
        capas = []
        ojos = ev['ojos']
        if parpadea(t) and ojos in ('', 'o_frente', 'o_mira_lado', 'o_mira_abajo', 'o_mira_arriba'):
            ojos = 'o_cerrados'
        capas.append(ojos)
        b = boca_en(t) if plano.get('habla', True) else None
        capas.append(b or ev['boca'])
        capas += ev['extras']
        c = M['cuerpos'][ev['cuerpo']]
        pie = plano.get('pie', 1000)
        if c['tipo'] == 'tumbado' and 'asiento' in plano:
            # tumbado en el sofá: apoyado en el cojín, con el largo pedido
            alto = plano.get('largo', 1000) * c['h'] / c['w']
            pie = plano['asiento'] + 15 + (c['h'] - apoyo(ev['cuerpo'])) * alto / c['h']
        elif c['tipo'] == 'sentado' and 'asiento' in plano:
            # la cadera en el asiento y los pies en el suelo: de ahí sale el tamaño
            alto = (pie - plano['asiento']) * c['h'] / (c['h'] - cadera(ev['cuerpo']))
        else:
            alto = ev.get('alto', plano.get('alto', 800))
        x0 = min(max(plano.get('cx', 0.5) * W - W / (2 * z), 0), W - W / z)
        y0 = min(max(plano.get('cy', 0.5) * H - H / (2 * z), 0), H - H / z)
        alto *= z
        p, px, py = personaje(ev['cuerpo'], tuple(capas), alto, bool(ev.get('espejo')))
        x = (ev.get('x', plano.get('x', 0.5)) * W - x0) * z
        y = (pie - y0) * z
        if plano.get('sombra', True) and c['tipo'] != 'tumbado':
            sw = int(alto * 0.42)
            sh = Image.new('RGBA', (sw, int(sw * 0.16)), (0, 0, 0, 0))
            ImageDraw.Draw(sh).ellipse((0, 0, sw - 1, sh.height - 1), fill=(0, 0, 0, 55))
            from PIL import ImageFilter
            sh = sh.filter(ImageFilter.GaussianBlur(sw * 0.03))
            im.alpha_composite(sh, (int(x - sw / 2), int(y - sh.height * 0.55)))
        im.alpha_composite(p, (int(x - px), int(y - py)))
        bb = p.getchannel('A').getbbox()
        if bb:
            OCUPADO.append((int(x - px) + bb[0], int(y - py) + bb[1], int(x - px) + bb[2], int(y - py) + bb[3]))
    for o in plano.get('objetos', []):
        if o['t0'] <= t < o.get('t1', 99) and not o.get('detras'):
            pegar_objeto(im, o, t)
    grande = False
    for r in plano.get('rotulos', []):
        if r['t0'] <= t < r.get('t1', 99):
            rotulo(im, r, t)
            grande = True

    # no empezar un subtítulo que un rótulo grande (de este plano o del siguiente) va a pisar enseguida
    grande |= any(0 < t0 - t < 0.35 for t0 in INICIOS_ROTULOS)
    if SUBS and not grande and not plano.get('sin_subtitulos'):
        subtitulo(im, t, plano.get('sub_y', plan['subtitulos'].get('y', 250)))
    return im.convert('RGB')


def _trozos_subtitulos():
    """Subtítulos: grupos de hasta 5 palabras, cortados en la puntuación o en las pausas."""
    out, cur = [], []
    for k, w in enumerate(palabras):
        cur.append(w)
        sig = palabras[k + 1] if k + 1 < len(palabras) else None
        fin_frase = w['texto'][-1:] in '.,?!:;…»'
        otro = sig is not None and sig.get('quien') != w.get('quien')
        if len(cur) >= plan['subtitulos'].get('max', 5) or fin_frase or otro or sig is None or sig['inicio'] - w['fin'] > 0.35:
            out.append(cur); cur = []
    trozos = []
    for i, g in enumerate(out):
        ini = g[0]['inicio']
        fin = g[-1]['fin'] + plan['subtitulos'].get('cola', 0.45)
        if i + 1 < len(out):
            fin = min(fin, out[i + 1][0]['inicio'])
        cambiar = plan['subtitulos'].get('cambiar', {})  # palabras escritas para la voz («zum») -> bien escritas («zoom»)
        texto = ' '.join(w['texto'] for w in g).replace('«', '').replace('»', '')
        for a, b in cambiar.items():
            texto = re.sub(r'\b%s\b' % re.escape(a), b, texto)
        if plan['subtitulos'].get('mayusculas'):
            texto = texto.upper().replace('I', 'i').replace('Í', 'í')  # la «I» de esta letra parece un palo
        trozos.append((ini, fin, texto, g[0].get('quien')))
    return trozos


SUBS = _trozos_subtitulos() if plan.get('subtitulos') else []
INICIOS_ROTULOS = [r['t0'] for p in plan['planos'] for r in p.get('rotulos', []) if not r.get('en_dibujo')]


def subtitulo(im, t, y):
    for ini, fin, texto, quien in SUBS:
        if ini <= t < fin:
            break
    else:
        return
    tam = plan['subtitulos'].get('tam', 64)
    f = ImageFont.truetype(FUENTE, tam)
    d = ImageDraw.Draw(im)
    palabras_t, lineas, linea = texto.split(), [], ''
    for p in palabras_t:
        prueba = (linea + ' ' + p).strip()
        if f.getlength(prueba) > 940 and linea:
            lineas.append(linea); linea = p
        else:
            linea = prueba
    lineas.append(linea)
    for i, l in enumerate(lineas):
        w = f.getlength(l)
        pos = ((W - w) / 2, y + i * tam * 1.2)
        # contorno negro grueso y letra blanca engordada (la Coming Soon es fina)
        gr = plan['subtitulos'].get('contorno', max(8, tam // 6))
        d.text(pos, l, font=f, fill=(20, 20, 20, 255), stroke_width=gr, stroke_fill=(20, 20, 20, 255))
        col = tuple(plan['subtitulos'].get('colores', {}).get(quien or '', (255, 255, 255))) + (255,)
        d.text(pos, l, font=f, fill=col, stroke_width=max(2, tam // 28), stroke_fill=col)


def pegar_objeto(im, o, t):
    ob = img(o['img'])
    w = o['w']
    k = min(1, (t - o['t0']) / 0.12)
    s = (0.6 + 0.4 * k) if o.get('pop', True) else 1
    ob = ob.resize((max(1, int(w * s)), max(1, int(ob.height * w / ob.width * s))), Image.LANCZOS)
    y = o['y']
    if 'cae' in o:  # cae desde y0 hasta y en `cae` s, con un rebote pequeño al llegar
        q = min(1, (t - o['t0']) / o['cae'])
        y = o.get('y0', -300) + (o['y'] - o.get('y0', -300)) * q * q
        if q >= 1:
            r = (t - o['t0'] - o['cae']) / 0.18
            y = o['y'] - (18 * math.sin(math.pi * r) if r < 1 else 0)
    im.alpha_composite(ob, (int(o['x'] - ob.width / 2), int(y - ob.height / 2)))


if SOLO:
    for t in SOLO:
        frame(t).save(os.path.join(os.path.dirname(OUT) or '.', 'f_%05.2f.jpg' % t), quality=88)
    sys.exit()

n = int(DUR * FPS)
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
       '-i', '-', '-i', os.path.join(BASE, plan['audio']), '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
       '-pix_fmt', 'yuv420p', '-af', 'apad', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT]  # apad: silencio al final si el plan dura más que la voz
pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for i in range(n):
    try:
        pr.stdin.write(frame(i / FPS).tobytes())
    except BrokenPipeError:
        break
    if i % 100 == 0:
        print(i, '/', n, flush=True)
try:
    pr.stdin.close()
except BrokenPipeError:
    pass
pr.wait()
print('listo', OUT)
