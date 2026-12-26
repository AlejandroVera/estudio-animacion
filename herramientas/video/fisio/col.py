import json,subprocess,shutil,sys,numpy as np
from scipy.signal import find_peaks
SR=16000
def info(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
    P=json.load(open(f+'.json'))['palabras']; p=[q for q in P if q['texto'].lower().startswith('colabor')][0]
    W=160; seg=x[int(p['inicio']*SR):int(p['fin']*SR)]
    env=np.array([np.sqrt((seg[k:k+W]**2).mean()) for k in range(0,len(seg)-W,W)])
    env=np.convolve(env,np.ones(3)/3,'same'); pk,_=find_peaks(env,prominence=env.max()*0.12,distance=6)
    dur=[round(q['fin']-q['inicio'],2) for q in P]
    txt=subprocess.run(['python3','../voz.py','comprobar',f+'.mp3'],capture_output=True,text=True).stdout.strip().split('\n')[-1]
    ton=subprocess.run(['python3','../tono.py',f+'.mp3'],capture_output=True,text=True).stdout.strip().split('\n')[-1]
    return round(p['fin']-p['inicio'],2),len(pk),dur,txt,ton
print('actual',info('voz/tomas/01_actual'))
for k in range(int(sys.argv[1])):
    subprocess.run(['python3','../dialogo.py','guion.txt','voz/fi_v1','--hueco','0.06','--pausa','13=0.8','--cola','0.25','--previo','--rehacer','1'],capture_output=True)
    f='voz/tomas/01_c%d'%k
    for e in ('mp3','json'): shutil.copy('voz/fi_v1_frases/01.'+e,f+'.'+e)
    print(k,info(f),flush=True)
