"""Quita de voz/vi.mp3/json la frase «Ese «nos» era yo.» (pedido por Alejandro). Ejecutar después de voces_citas.py."""
import json, subprocess
d = json.load(open('voz/vi.json')); P = d['palabras']
i = [k for k, p in enumerate(P) if p['texto'] == 'Ese'][0]
j = [k for k, p in enumerate(P) if p['texto'].startswith('Total')][0]
a, b = P[i]['inicio'] - 0.03, P[j]['inicio'] - 0.03
dt = b - a
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'voz/vi.mp3', '-filter_complex',
                f'[0]atrim=0:{a + 0.01},asetpts=N/SR/TB[x];[0]atrim={b - 0.01},asetpts=N/SR/TB[y];[x][y]acrossfade=d=0.02',
                '-b:a', '192k', 'voz/vi_corte.mp3'], check=True)
nuevo = P[:i] + [dict(p, inicio=round(p['inicio'] - dt, 3), fin=round(p['fin'] - dt, 3)) for p in P[j:]]
d['palabras'] = nuevo
subprocess.run(['mv', 'voz/vi_corte.mp3', 'voz/vi.mp3'], check=True)
json.dump(d, open('voz/vi.json', 'w'), ensure_ascii=False)
print('quitados %.2f s:' % dt, ' '.join(p['texto'] for p in P[i:j]))
