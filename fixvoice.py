import json,re,hashlib,subprocess,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import S
src=open('say.py').read(); exec(src[src.index('def spoken'):src.index('out=[]')]); SR=24000; V='am_michael'
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin'); A,_=sf.read('voice/voice.wav',dtype='float32'); T=json.load(open('voice/timing.json'))
for s in T:
    for c in s['caps']:
        if 'Ingersoll' in c['text']:
            ph=k.tokenizer.phonemize(spoken(c['text']),'en-us').replace('ɪndʒˈɜːsɑːl','ˈɪŋɡɚsˌɔːl'); assert 'ˈɪŋɡɚsˌɔːl' in ph
            a,_=k.create(ph,voice=V,speed=1.02,is_phonemes=True); a=trim(a).astype('f4'); n=int(round((c['b']-c['a'])*SR)); r=len(a)/n
            sf.write('/tmp/a.wav',a,SR); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/a.wav','-af',f'atempo={r:.5f}','/tmp/b.wav'],check=True); b,_=sf.read('/tmp/b.wav',dtype='float32')
            b=np.pad(b,(0,max(0,n-len(b))))[:n]; b*=.089/np.sqrt(np.mean(b[np.abs(b)>.01]**2)); i=int(round((s['start']+c['a'])*SR)); A[i:i+n]=np.clip(b,-.97,.97); print(s['id'],'stretch',round(r,3))
sf.write('voice/voice2.wav',A,SR); print(len(A)/SR)
