"""Locución de Amaia (modelo expresivo v3): quita de la alineación las palabras de las indicaciones de interpretación
([amused], [laughs softly]…: no se oyen) y sube el ritmo un 10 % sin cambiar el tono (lo elegido en la prueba C).
  python3 ritmo_v3.py  (voz/fb_v3_crudo -> voz/fb_v3)"""
import json, subprocess
TEMPO = 1.1
pal = json.load(open('voz/fb_v3_crudo.json'))['palabras']
out, dentro = [], False
for p in pal:
    t = p['texto']
    if p['tipo'] == 'word' and (dentro or t.startswith('[')):
        dentro = not t.rstrip('.,').endswith(']')
        continue
    out.append(dict(p, inicio=round(p['inicio'] / TEMPO, 3), fin=round(p['fin'] / TEMPO, 3)))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'voz/fb_v3_crudo.mp3', '-af', f'atempo={TEMPO}', 'voz/fb_v3.mp3'], check=True)
json.dump({'palabras': out}, open('voz/fb_v3.json', 'w'), ensure_ascii=False)
w = [p['texto'] for p in out if p['tipo'] == 'word']
print(len(w), 'palabras;', [x for x in w if '[' in x or ']' in x])
