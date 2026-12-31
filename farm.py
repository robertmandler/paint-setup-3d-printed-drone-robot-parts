# py farm.py   Renders every picture still missing. NVIDIA from the start, Intel chip from the end. Starts and stops only its own Blenders.
import subprocess,os,sys,json,time
H=os.path.dirname(os.path.abspath(__file__)); B=r'C:\Program Files\Blender Foundation\Blender 5.0\blender.exe'; FPS=24; N=3000; OUT=H.replace('\\','/')+'/frames'
os.makedirs(OUT,exist_ok=True); os.makedirs(H+'/logs',exist_ok=True); TM=json.load(open(H+'/timing.json')); NF=int((TM[-1]['start']+TM[-1]['dur'])*FPS); ph=json.load(open(H+'/track.json'))['photo']
need=lambda f:not (os.path.exists(f'{OUT}/{f:05d}.jpg') and os.path.getsize(f'{OUT}/{f:05d}.jpg')>20000) and not any(a<=f/FPS<b for a,b in ph)
def todo(): return [a for a in range(0,NF,N) if any(need(f) for f in range(a,min(a+N,NF)))]
def run(a,intel):
    e=dict(os.environ,FPS=str(FPS),PCT='100',SAMP='10'); x=[]
    if intel: e['VK_LOADER_DRIVERS_SELECT']='*igvk*'; x=['--gpu-backend','vulkan']
    return subprocess.Popen([B,'-b','--factory-startup',*x,'-P',H+r'\scene.py','--','anim',OUT,str(a),str(min(a+N,NF))],cwd=H,env=e,stdout=open(f'{H}/logs/{a:05d}{"i" if intel else "n"}.txt','w'),stderr=subprocess.STDOUT,creationflags=0x4000|0x08000000)
W={False:None,True:None}; tries={}; t0=time.time(); n0=sum(1 for f in range(NF) if not need(f)); last=0; useintel=False
while True:
    for k in W:
        if W[k] and W[k][0].poll() is not None: W[k]=None
    busy=[w[1] for w in W.values() if w]; T=[b for b in todo() if b not in busy]
    if not T and not busy: break
    for k in ((False,True) if useintel else (False,)):
        if W[k] is None and T:
            b=T[-1] if k else T[0]; T.remove(b); tries[b]=tries.get(b,0)+1
            if tries[b]>4: print('GAVE UP',b,flush=True); sys.exit(1)
            W[k]=(run(b,k),b)
    if time.time()-last>60:
        last=time.time(); d=sum(1 for f in range(NF) if not need(f)); r=(d-n0)/max(1,last-t0); print(time.strftime('%H:%M:%S'),'done',d,'of',NF,'| pictures a second',round(r,2),'| minutes left',round((NF-d)/max(r,.01)/60),flush=True)
    time.sleep(3)
print('ALL DONE',time.strftime('%H:%M:%S'),flush=True)
