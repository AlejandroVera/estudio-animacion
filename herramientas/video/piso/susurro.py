"""Después de dialogo.py: «¿Y este quién es?» (frase 7) en voz baja, a -6 dB."""
import json, subprocess
J = json.load(open('voz/pi.json')); f = J['frases'][7]
a, b = f['inicio'] - 0.03, f['fin'] + 0.08
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'voz/pi.mp3', '-af', f"volume=enable='between(t,{a},{b})':volume=0.5", 'voz/pi_b.mp3'], check=True)
subprocess.run(['mv', 'voz/pi_b.mp3', 'voz/pi.mp3'])
