"""Hoja de revisión: cada capa img/cv_*.png pegada sobre el plano fijo (recorte de la zona de los dos)."""
import glob, os, sys
from PIL import Image, ImageDraw
B = Image.open('img/es_charla.jpg').convert('RGBA'); W, H = B.size
caja = (0, int(0.3 * H), W, int(0.88 * H))
fs = sorted(glob.glob('img/cv_*.png'))
t = 480; th = int(t * (caja[3] - caja[1]) / W)
o = Image.new('RGB', (4 * t, ((len(fs) + 3) // 4) * (th + 24)), 'white'); d = ImageDraw.Draw(o)
for i, f in enumerate(fs):
    im = B.copy(); im.alpha_composite(Image.open(f).convert('RGBA'))
    x, y = (i % 4) * t, (i // 4) * (th + 24)
    o.paste(im.crop(caja).convert('RGB').resize((t, th)), (x, y + 24)); d.text((x + 4, y + 4), os.path.basename(f), fill='black')
o.save(sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/-home-user-estudio-animacion/f37787d9-675c-5b49-acc7-71cab63b990b/scratchpad/capas.jpg', quality=85)
