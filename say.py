import json,re,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import S
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
V='am_michael'; SR=24000
def spoken(t):
    t=t.replace('P S I','P S I').replace('175','one seventy five').replace('145','one forty five').replace('140','one forty').replace('125','one twenty five').replace('100','one hundred').replace('W 80','W eighty').replace('F M 86','F M eighty six').replace('L M 86','L M eighty six').replace('MaxLine','Max Line').replace('15 inches','fifteen inches').replace('20 feet','twenty feet').replace('23 inches','twenty three inches').replace('55 pounds','fifty five pounds').replace('21 inches','twenty one inches').replace('30 pounds','thirty pounds').replace('300','three hundred').replace('Speedaire','Speed air')
    return t
def trim(a):
    i=np.where(np.abs(a)>.006)[0]; return a[max(0,i[0]-480):i[-1]+1500]
out=[];t=0;track=[]
only=None
for sid,title,L in S:
    st=t; lead=.55; t+=lead; track.append(np.zeros(int(lead*SR),'f4')); caps=[]
    for j,x in enumerate(L):
        import hashlib,os
        fn='voice/c_'+hashlib.md5((V+spoken(x)).encode()).hexdigest()[:12]+'.npy'
        if os.path.exists(fn): a=np.load(fn)
        else: a,sr=k.create(spoken(x),voice=V,speed=1.02,lang='en-us'); a=trim(a).astype('f4'); np.save(fn,a)
        a*= .089/max(1e-6,np.sqrt(np.mean(a[np.abs(a)>.01]**2)))
        d=len(a)/SR; caps.append(dict(a=t-st,b=t-st+d,text=x)); track.append(a); t+=d
        g=.42 if j<len(L)-1 else .75; n=int(g*SR); track.append(np.zeros(n,'f4')); t+=n/SR
    out.append(dict(id=sid,title=title,start=st,dur=t-st,caps=caps)); print(sid,round(t-st,2),flush=True)
A=np.concatenate(track); A=np.clip(A,-.97,.97); sf.write('voice/voice.wav',A,SR)
# snap to frames
json.dump(out,open('voice/timing.json','w'),indent=1); print('total',t,'words',sum(len(x.split()) for s in S for x in s[2]))
