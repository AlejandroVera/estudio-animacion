"""Descarga por nombre: líneas «nombre HHMMSS» (hora de file_name de jobs_wait, día de hoy) -> usa jobs.txt para el id."""
import sys, subprocess
J = dict(l.split() for l in open('jobs.txt') if l.strip())
U = 'https://d8j0ntlcm91z4.cloudfront.net/user_3Lk5sYG3dk7BKN0IVCI3Z0PurFG/hf_20261219_'
L = [f'{n} {U}{h}_{J[n]}.png' for n, h in (l.split() for l in sys.stdin if l.strip())]
open('ids.txt', 'a').write('\n'.join(L) + '\n')
subprocess.run(['python3', 'dl.py'], input='\n'.join(L), text=True, check=True)
