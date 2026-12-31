# py -3.12 compose.py make OUT.mp4 | still t1 t2 ...   joins pictures, photos, words, labels and voice
import json,os,sys,subprocess,re,glob
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.abspath(__file__)); TM=json.load(open(H+'/timing.json')); K=json.load(open(H+'/track.json',encoding='utf8')); FPS=K['fps']; W,HH=1920,1080
FN=r'C:\Windows\Fonts\seguisb.ttf'; FR=r'C:\Windows\Fonts\segoeui.ttf'
TOTAL=TM[-1]['start']+TM[-1]['dur']; NF=int(TOTAL*FPS); FR_=H+'/'+os.environ.get('FRAMES','frames')
COL={'y':(255,196,60),'r':(240,78,66),'g':(74,200,110),'b':(92,170,255)}
def T(s,i,e=False): q=[x for x in TM if x['id']==s][0]; return q['start']+q['caps'][i]['b' if e else 'a']
ph=K['photo']
PH=[dict(a=ph[0][0],b=ph[0][1],im='shop.jpg',z=(1.0,1.06),L=[]),
 dict(a=ph[1][0],b=ph[1][1],im='parts.jpg',z=(1.0,1.07),L=[(T('s02',1)+.1,'Blue MaxLine tubing','y',(.25,.42),(-.09,-.20)),(T('s02',1)+1.7,'Yellow hose','y',(.36,.20),(.02,-.10)),(T('s02',1)+2.7,'Three THB filters','y',(.606,.60),(.12,.17)),(T('s02',1)+4.3,'Outlet blocks','y',(.381,.645),(-.03,.19)),(T('s02',2)+.3,'Lowe\u2019s bag: fittings','y',(.16,.66),(-.02,-.17))]),
 dict(a=ph[2][0],b=ph[2][1],im='feet.jpg',z=(1.0,1.06),L=[(ph[2][0]+.4,'Shipping pallet','y',(.68,.84),(.14,-.14))]),
 dict(a=ph[3][0],b=ph[3][1],im='ceil.jpg',z=(1.0,1.05),L=[(T('s11',2)+.2,'Wires','r',(.85,.75),(-.14,.04)),(T('s11',2)+1.6,'Tires','r',(.675,.48),(-.12,-.05))])]
fc={}
def font(p,s):
    if (p,s) not in fc: fc[(p,s)]=ImageFont.truetype(p,s)
    return fc[(p,s)]
def clean(t): return t.replace('P S I','psi').replace('W 80','W80').replace('F M 86','FM86').replace('L M 86','LM86')
CAP=[]
for s in TM:
    for c in s['caps']:
        t=clean(c['text']); parts=[]
        for x in re.findall(r'[^.!?]+[.!?]+',t):
            x=x.strip()
            if len(x)>64:
                w=re.split(r'(?<=,) ',x); cur=''
                for p in w:
                    if cur and len(cur)+len(p)>64: parts.append(cur); cur=p
                    else: cur=(cur+' '+p).strip()
                parts.append(cur)
            else: parts.append(x)
        # join very short ones
        J=[]
        for p in parts:
            if J and len(J[-1])+len(p)<44: J[-1]+=' '+p
            else: J.append(p)
        n=sum(len(p)+3 for p in J); a=s['start']+c['a']; d=c['b']-c['a']; k=0
        for p in J: f0=k/n; k+=len(p)+3; CAP.append((a+d*f0-.03,a+d*k/n+(.32 if p is J[-1] else -.03),p))
bc={}
def pill(t,size,col=None,maxw=1500,pad=(22,13),f=FN,bg=(14,18,22,218)):
    k=(t,size,col,f)
    if k in bc: return bc[k]
    ft=font(f,size); lines=[t]
    if ft.getlength(t)>maxw:
        w=t.split(); best=min(range(1,len(w)),key=lambda i:abs(ft.getlength(' '.join(w[:i]))-ft.getlength(' '.join(w[i:])))); lines=[' '.join(w[:best]),' '.join(w[best:])]
    lh=int(size*1.28); w_=int(max(ft.getlength(x) for x in lines))+2*pad[0]+(8 if col else 0); h_=lh*len(lines)+2*pad[1]-int(size*.12)
    im=Image.new('RGBA',(w_,h_),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w_-1,h_-1),10,fill=bg)
    if col: d.rounded_rectangle((0,0,9,h_-1),4,fill=COL[col]+(255,))
    for i,x in enumerate(lines):
        o=(8 if col else 0); xx=pad[0]+o if col else (w_-ft.getlength(x))/2; d.text((xx,pad[1]+i*lh-int(size*.14)),x,font=ft,fill=(255,255,255,255))
    bc[k]=im; return im
def fade(im,a):
    if a>=.995: return im
    im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*a))); return im
def alpha(t,a,b,f=.22): return max(0,min(1,(t-a)/f,(b-t)/f))
pc={}
def photo(p,t):
    if p['im'] not in pc: pc[p['im']]=Image.open(H+'/photos/'+p['im']).convert('RGB')
    im=pc[p['im']]; k=(t-p['a'])/(p['b']-p['a']); z=p['z'][0]+(p['z'][1]-p['z'][0])*k; w,h=im.size; cw,ch=w/z,h/z; x,y=(w-cw)/2,(h-ch)/2
    return im.transform((W,HH),Image.AFFINE,(cw/W,0,x,0,ch/HH,y),Image.BICUBIC),z
def label(fr,t,a,b,text,col,pt,off):
    al=alpha(t,a,b)
    if al<=0: return
    x,y=pt[0]*W,pt[1]*HH; bx=pill(text,33,col,maxw=560); cx=x+off[0]*W; cy=y+off[1]*HH; cx=max(bx.width/2+24,min(W-bx.width/2-24,cx)); cy=max(150,min(HH-215,cy))
    L=Image.new('RGBA',(W,HH),(0,0,0,0)); d=ImageDraw.Draw(L); c=COL[col]
    if -40<x<W+40 and -40<y<HH+40: d.line((cx,cy,x,y),fill=(10,12,14,170),width=8); d.line((cx,cy,x,y),fill=c+(255,),width=4); d.ellipse((x-9,y-9,x+9,y+9),fill=c+(255,),outline=(10,12,14,255),width=2)
    L.alpha_composite(bx,(int(cx-bx.width/2),int(cy-bx.height/2))); L=fade(L,al); fr.paste(L,(0,0),L)
def frame(f):
    t=f/FPS; p=[q for q in PH if q['a']<=t<q['b']]
    if p:
        p=p[0]; fr,z=photo(p,t)
        for a,tx,c,pt,off in p['L']: label(fr,t,a,p['b'],tx,c,((pt[0]-.5)*z+.5,(pt[1]-.5)*z+.5),off)
        tag,tc='Real photo','b'
    else:
        g=f
        while not os.path.exists(f'{FR_}/{g:05d}.jpg') and g>0: g-=1
        fr=Image.open(f'{FR_}/{g:05d}.jpg').convert('RGB')
        if fr.size!=(W,HH): fr=fr.resize((W,HH))
        for L in K['labels']:
            i=f-L['f0']
            if 0<=i<len(L['xy']) and L['xy'][i][2]>0: label(fr,t,L['a'],L['b'],L['text'],L['col'],L['xy'][i][:2],L['off'])
        tag,tc='3D illustration',None
    for a,b,x,c in K['titles']:
        al=alpha(t,a+.05,b-.02,.18)
        if al>0: im=fade(pill(x,46,c,pad=(24,14)),al); fr.paste(im,(56,48),im)
    im=pill(tag,24,tc,pad=(16,9)); fr.paste(im,(W-im.width-48,52),im)
    for a,b,x in CAP:
        if a<=t<b: im=fade(pill(x,41,maxw=1420),alpha(t,a,b,.10)); fr.paste(im,((W-im.width)//2,HH-64-im.height),im)
    if t<.5: fr=Image.blend(Image.new('RGB',(W,HH)),fr,t/.5)
    if t>TOTAL-.7: fr=Image.blend(Image.new('RGB',(W,HH)),fr,max(0,(TOTAL-t)/.7))
    return fr
def seg(a):
    i,f0,f1,out=a; tmp=out+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{HH}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-video_track_timescale','90000',tmp],stdin=subprocess.PIPE)
    for f in range(f0,f1): p.stdin.write(frame(f).tobytes())
    p.stdin.close()
    if p.wait()==0: os.replace(tmp,out)
    return i
if __name__=='__main__':
    if sys.argv[1]=='still':
        os.makedirs(H+'/look',exist_ok=True)
        for x in glob.glob(H+'/look/*.jpg'): os.remove(x)
        for a in sys.argv[2:]: frame(int(float(a)*FPS)).save(f'{H}/look/t{float(a):07.2f}.jpg',quality=90)
    else:
        os.makedirs(H+'/seg',exist_ok=True); cut=[int(s['start']*FPS) for s in TM]+[NF]; J=[(i,cut[i],cut[i+1],f'{H}/seg/{TM[i]["id"]}.mp4') for i in range(len(TM))]
        only=sys.argv[3:]; J2=[j for j in J if not only or TM[j[0]]['id'] in only]
        with ProcessPoolExecutor(7) as ex: 
            for i in ex.map(seg,J2): print('seg',i,flush=True)
        open(H+'/seg/list.txt','w').write(''.join(f"file '{TM[i]['id']}.mp4'\n" for i in range(len(TM))))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',H+'/seg/list.txt','-i',H+'/voice.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True); print('MADE',sys.argv[2],NF/FPS)
