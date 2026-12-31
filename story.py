# When everything happens. All times come from the voice.
SHOTS=[]
def shot(t,p0,g0,p1=None,g1=None,lens=35,**k): SHOTS.append(dict(t=t,p0=p0,g0=g0,p1=p1 or p0,g1=g1 or g0,lens=lens,**k))
def mid(s,i,f): return T(s,i)+(T(s,i,True)-T(s,i))*f
def nx(s,i):   # start of the shot for sentence i: just before it is spoken
    return T(s,i)-.18 if i else T(s)
OVER=('roof','w0','back'); WIDE=OVER+('joist','tires','wires','woods','car','booth')
bgp=(sx-1.9,sy-1.35,5.75); bgg=(sx-.05,sy-.05,5.23)
PHOTO=[(0,T('s01',0,True)+.2),(nx('s02',0),nx('s02',3)),(nx('s05',0),nx('s05',1)),(nx('s11',2),nx('s11',3))]
# --- s01
shot(0,(-8,-30,18),(11,-8,3.2),lens=32,hide=WIDE)
shot(T('s01',0,True)+.2,(-5.5,-27,15),(11.5,-8,3.4),(-3.6,-25.5,13.6),(11.8,-8,3.7),33,hide=WIDE)
shot(nx('s01',1),(2.0,-11.2,5.4),(7.3,-5.8,3.5),(2.7,-10.8,5.6),(7.4,-6.1,3.8),27)
shot(nx('s01',2),(4.6,-22.5,4.4),(12.6,-9.2,6.0),(6.4,-22.0,4.4),(14.0,-9.2,6.1),23,hide=OVER+('chest',))
shot(nx('s01',3),(12.4,-17.0,5.7),(19.2,-11.2,5.4),(12.0,-13.2,5.9),(18.9,-4.2,6.5),23,hide=('joist','tires','wires'))
shot(nx('s01',4),(15.0,-6.6,6.6),(18.0,-.6,7.7),(15.3,-6.3,6.6),(18.1,-.6,7.7),25,hide=('joist','tires','wires'))
shot(mid('s01',4,.45),(26.4,11.6,6.2),(17.4,3.6,5.2),(25.8,12.0,6.1),(17.3,3.8,5.1),22,out=True)
# --- s02
shot(nx('s02',0),(2,-10,5),(7,-6,3.6))
shot(nx('s02',3),(AX-1.9,YV-1.05,AZ+.45),(AX,YV-.16,AZ-.08),(AX-1.7,YV-.98,AZ+.40),(AX,YV-.16,AZ-.08),42)
shot(mid('s02',3,.76),(15.0,-6.6,6.6),(18.0,-.6,7.7),(15.3,-6.3,6.6),(18.1,-.6,7.7),25,hide=('joist','tires','wires'))
shot(nx('s02',4),(17.0,-10.0,5.75),(19.55,-10.55,5.15),(17.3,-9.9,5.7),(19.55,-10.5,5.17),36)
shot(T('s02',4,True)-2.5,(17.3,-13.2,5.75),(19.55,-11.85,5.15),(17.5,-13.1,5.7),(19.55,-11.85,5.17),38)
shot(nx('s02',5),(16.0,-3.9,8.3),(17.25,-1.2,8.45),(16.2,-3.6,8.3),(17.25,-1.2,8.47),44,hide=('joist','tires','wires'))
# --- s03
shot(nx('s03',0),(2.1,-10.2,4.9),(7.3,-5.7,3.9),(2.6,-9.9,4.9),(7.4,-5.8,3.95),29)
shot(mid('s03',0,.48),(15.6,-13.4,5.7),(19.5,-10.9,5.0),(16.0,-13.0,5.6),(19.5,-10.9,5.0),36)
shot(nx('s03',1),bgp,bgg,(bgp[0]+.25,bgp[1]+.15,bgp[2]-.05),bgg,46)
shot(nx('s03',2),(1.9,-9.2,5.0),(6.1,-3.9,3.9),(2.4,-8.8,4.9),(6.1,-3.9,3.9),29)
shot(mid('s03',2,.30),(AX-2.3,YV-1.3,AZ+.8),(AX,YV-.25,AZ),(AX-2.1,YV-1.25,AZ+.75),(AX,YV-.27,AZ),40)
shot(mid('s03',2,.76),(sx-1.95,sy-.8,5.5),(sx-.12,sy-.1,5.2),(sx-1.8,sy-.75,5.48),(sx-.12,sy-.1,5.2),42)
shot(nx('s03',3),(AX-1.55,ry+.25,AZ+.32),(AX-.02,ry+.02,AZ+.03),(AX-1.4,ry+.24,AZ+.30),(AX-.02,ry+.02,AZ+.03),46)
shot(mid('s03',3,.46),(2.0,-11.2,5.4),(7.3,-5.8,3.5),(2.7,-10.8,5.6),(7.4,-6.1,3.8),27)
shot(nx('s03',4),(sx-1.95,sy-.8,5.5),(sx-.12,sy-.1,5.2),(sx-1.8,sy-.75,5.48),(sx-.12,sy-.1,5.2),42)
shot(mid('s03',4,.40),(AX-2.1,YV-1.1,AZ+.75),(AX,YV-.22,AZ),(AX-1.9,YV-1.0,AZ+.68),(AX,YV-.24,AZ),40)
# --- s04
shot(nx('s04',0),(bgp[0],bgp[1],bgp[2]),bgg,(bgp[0]+.3,bgp[1]+.1,bgp[2]-.05),bgg,42)
shot(nx('s04',1),(CX-3.1,CY-2.2,1.35),(CX-.15,CY,.75),(CX-2.8,CY-1.9,1.25),(CX-.15,CY,.75),36)
shot(mid('s04',1,.52),(sx-1.55,sy-.35,5.12),(sx-.3,sy,4.98),(sx-1.35,sy-.3,5.08),(sx-.3,sy,4.98),52)
# --- s05
shot(nx('s05',0),(1.8,-9.5,3.5),(6,-3.3,2.3))
shot(nx('s05',1),(1.5,-8.9,2.5),(6,-3.3,1.9),(2.0,-8.5,2.5),(6,-3.3,2.0),28)
shot(nx('s05',2),(1.0,-10.4,4.6),(6.1,-3.7,3.4),(1.4,-10.0,4.5),(6.1,-3.7,3.3),28)
shot(mid('s05',2,.52),(CX-1.6,CY-4.0,1.5),(CX+.0,CY-1.0,.55),(CX-1.3,CY-3.7,1.4),(CX+.05,CY-1.0,.5),36)
shot(nx('s05',3),(1.4,-7.6,3.0),(6,-2.6,1.9),(1.9,-7.2,2.9),(6,-2.5,1.8),30)
# --- s06
shot(nx('s06',0),tuple(P(5.6,-6,3.2)),tuple(P(1.2,0,0)),tuple(P(5.0,-5.8,3.0)),tuple(P(1.2,0,0)),50,bench=True)
shot(nx('s06',1),(AX-1.75,YV-1.0,AZ+.42),(AX,YV-.12,AZ-.08),(AX-1.55,YV-.92,AZ+.36),(AX,YV-.16,AZ-.09),42)
shot(mid('s06',1,.80),(AX+1.35,YV-1.0,AZ+.45),(AX,YV-.18,AZ-.06),(AX+1.2,YV-.95,AZ+.40),(AX,YV-.18,AZ-.06),42)
shot(nx('s06',2),(AX-2.3,b1y-1.5,AZ+.9),(AX+.1,b1y-.3,AZ-.1),(AX-2.1,b1y-1.5,AZ+.85),(AX+.15,b1y-.4,AZ-.12),38)
# --- s08: start of the blue line
shot(nx('s08',0),(1.5,-14,5.0),(8.1,-7.8,3.4),(1.9,-13.7,5.0),(8.1,-7.6,3.6),27)
shot(nx('s08',1),(6.2,-9.1,5.2),(8.45,-7.45,4.2),(6.5,-8.9,5.05),(8.45,-7.55,4.25),38)
# --- s09
shot(nx('s09',0),tuple(P(4.6,-8.4,4.2)),tuple(P(0,.6,.3)),tuple(P(3.8,-8.4,4.0)),tuple(P(0,.6,.3)),45,bench=True)
shot(nx('s09',1),tuple(P(5.0,-6.4,3.0)),tuple(P(.1,0,0)),tuple(P(4.6,-6.4,2.8)),tuple(P(.0,0,0)),45,bench=True)
shot(nx('s09',2),tuple(P(4.6,-7.2,3.2)),tuple(P(-1.0,0,0)),tuple(P(4.2,-7.2,3.0)),tuple(P(-1.2,0,0)),42,bench=True)
shot(nx('s09',3),tuple(P(3.6,-7.2,3.0)),tuple(P(-.4,0,0)),tuple(P(3.0,-7.2,2.8)),tuple(P(-.4,0,0)),42,bench=True)
shot(nx('s09',4),tuple(P(3.2,-7.8,3.6)),tuple(P(0,0,.5)),tuple(P(2.6,-7.8,3.4)),tuple(P(0,0,.6)),42,bench=True)
# --- s10
shot(nx('s10',0),(3.9,-12.9,5.5),(8.6,-9.3,5.7),(4.5,-12.6,5.5),(8.6,-9.4,5.9),27)
shot(nx('s10',1),(6.8,-11.7,6.7),(8.65,-9.9,6.75),(6.9,-11.6,7.1),(8.65,-9.9,7.2),40)
shot(nx('s10',2),(5.9,-12.9,7.2),(9.1,-9.9,8.15),(6.3,-12.8,7.4),(9.5,-9.9,8.2),32)
# --- s11
shot(nx('s11',0),(10.4,-18.5,4.6),(16.2,-7.6,7.6),(10.9,-18,4.6),(16.6,-7.8,7.7),25)
shot(nx('s11',1),(10.0,-14.6,5.4),(15.2,-8.8,8.3),(10.6,-14.8,5.4),(16.2,-9.0,8.2),25)
shot(nx('s11',2),(10.0,-14,6),(15,-9.5,8.4))
shot(nx('s11',3),(10.4,-13.2,7.0),(17.4,-9.9,8.2),(11,-13.2,7.0),(18,-9.9,8.2),31)
# --- s12
shot(nx('s12',0),(13.6,-14.8,5.9),(19.7,-9.9,6.7),(14.1,-14.5,5.8),(19.7,-9.9,6.5),29)
# --- s07: block three and the filters, on the far wall
shot(nx('s07',0),(12.6,-16.4,5.6),(19.6,-10.4,5.4),(13.2,-15.8,5.6),(19.6,-10.6,5.4),27)
shot(nx('s07',1),(4.6,-22.5,4.4),(12.6,-9.2,6.0),(5.6,-22.2,4.4),(13.4,-9.2,6.1),23,hide=OVER+('chest',))
shot(nx('s07',2),(15.9,-11.6,5.55),(18.1,-10.35,5.1),(16.1,-11.7,5.5),(18.1,-10.4,5.1),44)
shot(nx('s07',3),(15.2,-12.8,5.6),(18.1,-10.9,5.0),(15.4,-12.6,5.5),(18.1,-10.9,5.0),38)
shot(nx('s07',4),(14.4,-13.2,5.9),(19.2,-10.9,5.1),(15.0,-12.7,5.8),(19.4,-10.9,5.1),32)
shot(nx('s07',5),(16.6,-12.0,5.9),(19.6,-10.3,5.35),(16.9,-11.8,5.8),(19.6,-10.3,5.3),36)
shot(nx('s07',6),(16.7,-11.0,5.75),(19.6,-10.95,5.17),(16.8,-11.4,5.7),(19.6,-11.2,5.17),34)
shot(nx('s07',7),(15.8,-12.4,4.4),(19.5,-11.0,4.5),(16.1,-12.5,4.5),(19.5,-11.2,4.6),34)
shot(mid('s07',7,.42),(17.4,-13.5,5.8),(19.6,-11.75,5.15),(17.6,-13.3,5.7),(19.6,-11.8,5.15),42)
shot(nx('s07',8),(17.95,-12.95,5.35),(19.6,-11.62,4.45),(18.2,-12.7,5.35),(19.61,-11.64,4.38),40)
# --- s12b: the tool outlet
shot(nx('s12b',0),(3.6,-15.8,5.6),(9.0,-7.2,6.2),(4.2,-15.2,5.7),(9.0,-7.2,6.2),25)
shot(nx('s12b',1),(6.6,-11.9,7.4),(8.6,-9.95,6.98),(6.8,-11.7,7.3),(8.6,-9.95,6.98),40)
shot(nx('s12b',2),(4.4,-10.8,5.9),(8.7,-6.6,5.75),(5.2,-8.0,5.6),(8.7,-5.0,5.3),29)
shot(nx('s12b',3),(12.6,-16.0,5.6),(19.6,-10.4,5.4),(13.2,-15.4,5.6),(19.6,-10.4,5.4),29)
# --- s13
shot(nx('s13',0),(11.2,-10.6,5.9),(18.8,-1.2,6.0),(12.2,-9.4,5.9),(19.0,-.8,6.2),24)
shot(nx('s13',1),(17.8,-4.6,5.2),(19.4,0,6.5),(17.9,-4.4,5.2),(19.45,0,6.55),30)
shot(nx('s13',2),(18.15,-4.1,5.3),(19.5,-.1,6.75),(18.25,-3.9,5.35),(19.5,-.1,6.78),33)
shot(mid('s13',2,.60),(16.9,4.6,6.8),(19.35,.4,6.9),(17.2,4.3,6.7),(19.4,.4,6.9),40,out=True)
shot(nx('s13',3),(18.15,-4.1,5.3),(19.5,-.1,6.75),(18.25,-3.9,5.35),(19.5,-.1,6.78),35)
shot(nx('s13',4),(18.15,-4.1,5.3),(19.5,-.1,6.75),(18.25,-3.9,5.35),(19.5,-.1,6.78),35)
shot(mid('s13',4,.36),(16.7,4.9,6.6),(19.4,.4,6.9),(17.0,4.6,6.5),(19.4,.4,6.9),37,out=True)
# --- s14
RH_=('joist','tires','wires')
shot(nx('s14',0),(14.9,-10.4,5.5),(17.9,-.6,7.3),(15.1,-9.6,5.6),(17.9,-.6,7.5),26)
shot(nx('s14',1),(15.5,-7.4,7.98),(17.0,-.8,7.5),(15.6,-7.0,7.98),(17.0,-.8,7.55),24,hide=RH_)
shot(nx('s14',2),(15.0,-6.0,7.2),(17.4,-.8,7.95),(15.3,-5.6,7.2),(17.4,-.8,8.0),29,hide=RH_)
shot(nx('s14',3),(11.8,-17.4,5.8),(19.2,-11.4,5.4),(12.2,-15.0,5.9),(19.2,-6.6,6.2),25,hide=RH_)
shot(mid('s14',3,.45),(14.9,-11.4,6.1),(19.0,-4.4,6.7),(15.1,-7.6,6.7),(18.5,-1.2,7.5),24,hide=RH_)
shot(nx('s14',4),(15.5,-4.4,8.3),(17.3,-1.25,8.42),(15.7,-4.1,8.3),(17.3,-1.25,8.44),42,hide=RH_)
shot(nx('s14',5),(18.1,-3.4,5.6),(19.5,-.1,6.98),(18.2,-3.2,5.7),(19.5,-.1,7.0),40,hide=RH_)
shot(nx('s14',6),(26.4,11.6,6.2),(17.4,3.6,5.2),(25.8,12.0,6.1),(17.3,3.8,5.1),22,out=True)
shot(nx('s14',7),(15.0,-6.0,6.9),(18.0,-.6,7.7),(15.3,-5.7,6.9),(18.1,-.6,7.7),28,hide=RH_)
shot(mid('s14',7,.62),(16.4,5.4,6.6),(19.4,.4,6.8),(16.7,5.1,6.5),(19.4,.4,6.8),36,out=True)
# --- s15
shot(nx('s15',0),(bx-2.9,by-2.2,6.9),(bx-.25,by-.1,6.05),(bx-2.6,by-2.1,6.7),(bx-.3,by-.1,6.0),38)
shot(nx('s15',1),(1.9,-6.6,6.0),(5.9,-3.2,5.3),(2.1,-6.5,5.9),(5.9,-3.3,5.3),34)
shot(mid('s15',1,.36),(AX-2.6,ty-1.9,2.9),(AX-.05,ty-.1,1.95),(AX-2.5,ty-1.7,2.8),(AX-.05,ty+.0,1.85),30)
shot(nx('s15',2),(bgp[0],bgp[1],bgp[2]),bgg,(bgp[0]+.25,bgp[1]+.1,bgp[2]),bgg,42)
shot(nx('s15',3),(10.2,-6.9,6.8),(6.5,-3.8,5.6),(10.0,-6.5,6.7),(6.5,-3.8,5.6),36,hide=('part','part2','chest'))
shot(mid('s15',3,.52),(sx-1.45,sy-.35,5.15),(sx-.3,sy,4.98),(sx-1.3,sy-.3,5.12),(sx-.3,sy,4.98),52)
# --- s16
shot(nx('s16',0),(17.2,-11.5,6.2),(19.6,-10.7,5.4),(17.4,-11.3,6.1),(19.6,-10.65,5.42),38)
shot(mid('s16',0,.24),(AX-2.1,YV-1.0,AZ+.75),(AX,YV-.14,AZ),(AX-1.95,YV-.95,AZ+.70),(AX,YV-.16,AZ),40)
shot(nx('s16',1),(AX-1.5,b1y-.75,AZ+.6),(AX,b1y+.05,AZ+.05),(AX-1.35,b1y-.65,AZ+.55),(AX,b1y+.05,AZ+.05),40)
shot(nx('s16',2),(AX-1.9,ty-1.0,AZ+.7),(AX,ty-.35,AZ),(AX-1.75,ty-1.0,AZ+.65),(AX,ty-.4,AZ),40)
shot(nx('s16',3),(17.2,-11.5,6.1),(19.6,-10.7,5.35),(17.4,-11.3,6.0),(19.6,-10.65,5.4),38)
shot(nx('s16',4),(AX-1.7,ry-.15,AZ+.45),(AX-.02,ry+.05,AZ+.04),(AX-1.45,ry-.05,AZ+.38),(AX-.02,ry+.05,AZ+.04),44)
# --- s17
shot(nx('s17',0),(CX-2.9,CY-2.1,1.35),(CX-.15,CY,.75),(CX-2.6,CY-1.9,1.25),(CX-.15,CY,.75),38)
shot(mid('s17',0,.6),(17.3,-11.7,5.2),(19.6,-10.2,5.0),(17.5,-11.5,5.2),(19.6,-10.2,5.0),42)
shot(nx('s17',1),(sx-1.95,sy-.8,5.5),(sx-.12,sy-.1,5.2),(sx-1.8,sy-.75,5.48),(sx-.12,sy-.1,5.2),42)
shot(mid('s17',1,.38),(AX-2.1,YV-.9,AZ+.7),(AX,YV-.12,AZ),(AX-1.95,YV-.85,AZ+.65),(AX,YV-.14,AZ),40)
shot(nx('s17',2),(17.7,-12.5,5.2),(19.6,-11.55,4.85),(18.0,-12.3,5.1),(19.6,-11.57,4.85),44)
shot(nx('s17',3),(26.4,11.6,6.2),(17.4,3.6,5.2),(25.8,12.0,6.1),(17.3,3.8,5.1),22,out=True)
shot(nx('s17',4),(AX-2.1,ty-1.3,AZ+.75),(AX,ty-.3,AZ+.05),(AX-1.9,ty-1.2,AZ+.7),(AX,ty-.3,AZ+.05),40)
shot(nx('s17',5),(-3.6,-25.5,13.6),(11.8,-8,3.7),(-5.8,-27.4,15.2),(11.8,-8,3.4),33,hide=WIDE)
SHOTS.sort(key=lambda q:q['t'])

# ---------- labels: a,b,text, 3D point, offset on screen ----------
LABELS=[]
def lab(a,b,text,p,off=(.09,-.10),col='y'): LABELS.append(dict(a=a+.15,b=b-.1,text=text,p=tuple(p),off=off,col=col))
lab(nx('s01',1),nx('s01',2),'Tank',(CX-.7,CY-.7,3.6),(-.13,-.12)); lab(T('s01',1)+1.8,nx('s01',2),'Short hose',(7.3,-6.5,1.75),(-.02,.14))
lab(T('s01',2)+.4,nx('s01',3),'Up the studs',(RX_,YT,7),(-.12,-.13)); lab(T('s01',2)+1.6,nx('s01',3),'Across one joist',(14,YT,8.5),(.0,-.19)); lab(T('s01',2)+2.9,nx('s01',3),'Down the far wall',(19.88,YT,6.5),(.07,.12))
lab(T('s01',3)+.3,T('s01',3)+3.4,'Three filters',(SX-.1,SI-.75,5.3),(-.03,-.17)); lab(T('s01',3)+3.4,nx('s01',4),'Yellow hose, along the wall',(hx,-7.0,HZ),(-.06,.17)); lab(T('s01',4),mid('s01',4,.45),'Hose reel, above the door',(RC.x,-1.1,RC.z-.2),(-.12,.14)); lab(mid('s01',4,.5),nx('s02',0),'Out the side',(QM,.4,ZM),(.09,.10),'g')
lab(T('s02',3)+1.3,mid('s02',3,.76),'Air regulator',(AX-.05,ry,AZ-.33),(-.12,.10),'g'); lab(T('s02',3)+2.6,mid('s02',3,.76),'Gauge',gp,(-.14,-.10)); lab(mid('s02',3,.78),nx('s02',4),'To buy: hose reel',(RC.x,-1.1,RC.z-.2),(-.06,.17),'g')
lab(T('s02',4)+.6,T('s02',4,True)-2.5,'Filter port: 3/8',(SX,SI-.02,SZ),(.07,.20),'g'); lab(T('s02',4)+4.0,T('s02',4,True)-2.5,'Stainless nipple',(SX,SI+.03,SZ),(-.13,-.15)); lab(T('s02',4)+5.6,T('s02',4,True)-2.5,'Brass bushing',(SX,SI+.10,SZ),(-.16,.13)); lab(T('s02',4,True)-1.6,nx('s02',5),'Small adapter: 3/8 to 1/4',(SX,oy-.03,SZ),(-.02,.19))
lab(T('s02',5)+2.6,nx('s03',0),'Reel inlet: ask for 1/4 inch',(RC.x,-1.16,RC.z),(-.13,.15),'g')
lab(T('s03',0)+.8,mid('s03',0,.48),'Tank: 175 psi',(CX-.75,CY-.6,3.7),(-.12,-.13),'r'); lab(mid('s03',0,.52),nx('s03',1),'First filter: 145 psi',(SX-.13,SI-.25,4.7),(-.10,.15),'y')
lab(T('s03',1)+3.0,nx('s03',2),'Pressure switch: leave it alone',(sx-.2,sy,5.28),(-.02,.20),'r')
lab(mid('s03',2,.34),mid('s03',2,.76),'Speedaire regulator',(AX-.06,ry,AZ-.33),(-.11,.10),'g'); lab(mid('s03',2,.34),mid('s03',2,.76),'Tank valve',(AX,ty-.36,AZ+.02),(-.08,-.17)); lab(mid('s03',2,.80),nx('s03',3),'Tank: 175 psi',(sx-.31,sy,4.98),(-.12,.15))
lab(T('s03',3)+.7,mid('s03',3,.46),'120 psi out',gp,(-.12,.20),'g'); lab(mid('s03',3,.52),nx('s03',4),'120 from here on',(7.3,-6.5,1.75),(-.02,.14),'g'); lab(T('s03',4)+.6,mid('s03',4,.40),'Lever: AUTO',(sx-.06,sy-.25,5.4),(.05,-.17),'g'); lab(mid('s03',4,.44),nx('s04',0),'Valve open',(AX,ty-.5,AZ+.13),(-.08,-.18),'g'); lab(mid('s03',4,.64),nx('s04',0),'Rated for 300 psi',(AX-.06,ry,AZ-.33),(-.12,.10),'g')
lab(T('s04',0)+.5,nx('s04',1),'Lever: OFF',(sx-.06,sy-.25,5.45),(.05,-.14),'r'); lab(T('s04',1)+.2,mid('s04',1,.52),'Tank drain',(CX-.3,CY-.1,.62),(-.05,.17)); lab(mid('s04',1,.55),nx('s05',0),'0 psi',(sx-.31,sy,4.98),(-.14,.13),'g')
lab(T('s05',1)+1.2,nx('s05',2),'Shipping pallet',(CX-1.3,CY-1.3,.2),(-.05,.12),'r'); lab(T('s05',2)+1.4,mid('s05',2,.52),'Push: it must not rock',(CX-.8,CY-.6,3.9),(-.13,-.12),'r'); lab(mid('s05',2,.6),nx('s05',3),'Every foot tight',(CX+1.02*math.cos(math.radians(285)),CY+1.02*math.sin(math.radians(285)),.4),(.10,.10),'g'); lab(T('s05',3)+.6,nx('s06',0),'15 inches or more',(CX-.2,-1.2,1.7),(-.10,-.16),'g')
lab(T('s06',0)+1.2,nx('s06',1),'Two wraps, then sealant',P(1.5,0,.6),(.05,-.17))
lab(T('s06',1)+.7,mid('s06',1,.22),'Brass nipple',(AX,YV-.045,AZ),(-.12,.17)); lab(mid('s06',1,.33),mid('s06',1,.63),'Arrow: away from the tank',(AX-.105,ry-.03,AZ-.054),(-.16,-.13),'g'); lab(mid('s06',1,.50),mid('s06',1,.80),'Knob hangs down',(AX-.06,ry,AZ-.36),(-.12,.09),'g'); lab(mid('s06',1,.69),mid('s06',1,.80),'Gauge',gp,(-.14,-.12)); lab(mid('s06',1,.86),nx('s06',2),'Brass plug',(AX+.150,ry,AZ),(.12,-.13))
lab(T('s06',2)+1.4,T('s06',2)+4.4,'Brass bushing',(AX,b1y-.05,AZ),(-.12,.17)); lab(T('s06',2)+4.6,nx('s08',0),'6 ft hose, with slack',h1-V((0,.45,.02)),(-.02,.20))
lab(T('s08',0)+2.6,nx('s08',1),'The line starts here',(LX,LY-.1,LZ),(-.10,-.16),'g')
lab(T('s08',1)+.9,nx('s09',0),'Second bushing',(LX,LY+.07,LZ),(-.15,.13)); lab(T('s08',1)+2.9,nx('s09',0),'Black iron coupling',(LX,LY-.08,LZ),(-.10,-.19)); lab(T('s08',1)+4.4,nx('s09',0),'MaxLine fitting',(LX,LY-.36,LZ),(.05,.18))
lab(T('s09',1)+.7,nx('s09',2),'Three full turns',P(.9,0,.55),(.05,-.17)); lab(T('s09',2)+.5,nx('s09',3),'Nut',P(-3.0,0,.86),(-.05,-.17)); lab(T('s09',2)+1.6,nx('s09',3),'Split ring',P(-1.55,0,.62),(.03,-.20))
lab(T('s09',3)+2.6,nx('s09',4),'All the way to the shoulder',P(.0,-.3,.56),(-.02,-.22)); lab(T('s09',4)+3.2,nx('s10',0),'At least 3/4 turn more',P(.75,-.78,0),(.10,.16),'g')
lab(T('s10',0)+2.2,nx('s10',1),'Wide, slow bend',(LX+.03,-9.75,4.55),(.05,.17)); lab(T('s10',1)+.3,nx('s10',2),'A clip at least every 5 feet',(RX_,YT,7.6),(.06,-.17)); lab(T('s10',2)+1.4,nx('s11',0),'Side of the joist',(9.9,YT,8.48),(.04,-.13))
lab(T('s11',0)+1.6,nx('s11',1),'End of the door track',(19.15,-8.4,7.1),(-.12,.17)); lab(T('s11',0)+.6,nx('s11',1),'This joist',(12.2,-10.0,8.3),(-.06,-.15),'g'); lab(T('s11',1)+1.4,nx('s11',2),'Door opener below',(14.4,-11,7.4),(-.04,.17))
lab(T('s11',3)+.3,nx('s12',0),'Falls 1 to 2 inches this way',(13.6,YT,8.46),(-.08,.16),'g')
lab(T('s12',0)+1.8,nx('s07',0),'About 5 feet up',(SX,YT,BZ+.33),(-.13,.05))
lab(T('s07',0)+1.4,nx('s07',1),'Filters go here',(19.8,SI-.75,5.2),(.10,-.14),'g')
lab(T('s07',1)+.4,nx('s07',2),'Hot, wet air',(AX,YV,AZ),(-.08,-.16),'r'); lab(T('s07',1)+4.0,nx('s07',2),'20 feet or more',(14,YT,8.45),(.0,-.18),'g'); lab(T('s07',1)+7.2,nx('s07',2),'Cool here: water drops out',(SX,YT,BZ+.4),(-.10,.16),'g')
AO=V((-1.5,-.2,-.05))
lab(T('s07',2)+2.0,nx('s07',3),'Plug: back',V((SX,YT+.10,BZ))+AO,(-.10,-.16)); lab(T('s07',2)+3.6,nx('s07',3),'Drain valve: bottom',V((SX,YT,BZ-.25))+AO,(-.09,.12)); lab(T('s07',2)+6.6,nx('s07',3),'Brass bushing: front',V((SX,YT-.2,BZ))+AO,(.10,-.15))
lab(T('s07',3)+1.0,T('s07',3)+5.6,'Stainless nipple',V((SX,YT-.25,BZ))+AO,(-.10,-.17)); lab(T('s07',3)+6.2,nx('s07',4),'One piece',V((SX,YT-.2,BZ))+AO,(-.06,-.17),'g')
lab(T('s07',4)+.8,nx('s07',5),'Board across the studs',(FX-.16,-13.1,5.2),(-.02,.17)); lab(T('s07',4)+6.6,nx('s07',5),'Scrap 2 by 4 holds the block',(19.45,YT+.15,5.3),(-.12,-.16))
lab(T('s07',5)+.5,nx('s07',6),'Tube: top',(SX,YT,BZ+.32),(-.10,-.10)); lab(T('s07',5)+3.0,nx('s07',6),'Water drain',(SX,YT,BZ-.25),(-.10,.12))
lab(T('s07',6)+.2,nx('s07',7),'Air flows this way',(SX-.2,SI-1.35,5.9),(.04,-.10),'g'); lab(T('s07',6)+1.5,nx('s07',7),'1  W80',(SX-.13,SI-.25,5.02),(-.10,.27)); lab(T('s07',6)+4.6,nx('s07',7),'2  FM86',(SX-.13,SI-.75,5.02),(-.02,.30)); lab(T('s07',6)+7.4,nx('s07',7),'3  LM86 dryer',(SX-.13,SI-1.25,5.02),(.05,.27))
lab(T('s07',7)+.3,mid('s07',7,.42),'Room to take the cups off',(SX,SI-.95,4.15),(.06,.14)); lab(mid('s07',7,.42)+.6,nx('s07',8),'Adapter: 3/8 to 1/4',(SX,oy-.03,SZ),(.02,.17),'g')
lab(T('s07',8)+.4,T('s07',8)+3.6,'Dryer cup',(SX-.15,SI-1.25,SZ-1.35),(-.13,.05)); lab(T('s07',8)+4.2,T('s07',8,True)-1.6,'1/2 inch from the top',(SX-.14,SI-1.25,SZ-.98),(-.14,-.05),'g'); lab(T('s07',8)+7.0,T('s07',8,True)-1.6,'No beads in this tube',(SX,SI-1.25,SZ-.88),(.10,-.12),'r')
lab(T('s12b',1)+1.6,nx('s12b',2),'MaxLine tee, from the kit',(8.62,YT,7.0),(-.10,-.17)); lab(T('s12b',2)+.8,nx('s12b',3),'Block 1',(PX-.3,B1Y,B1Z),(-.03,.15),'g'); lab(T('s12b',2)+4.6,nx('s12b',3),'Tools only: not filtered',(PX-.42,B1Y,B1Z),(-.12,-.13),'r')
lab(T('s13',0)+1.6,nx('s13',1),'Hose door goes here',(QM,0,ZM),(-.12,-.12),'g'); lab(T('s13',0)+3.0,nx('s13',1),'Garage door',(14.5,-.1,4.6),(-.05,.14))
lab(T('s13',1)+.6,nx('s13',2),'Door post',(19.07,0,6.1),(-.12,.10)); lab(T('s13',1)+.9,nx('s13',2),'Corner post',(19.93,0,5.9),(.09,.10)); lab(mid('s13',2,.62),nx('s13',3),'Look outside first',(QM,.385,ZM),(-.10,-.17)); lab(T('s13',3)+1.8,nx('s13',4),'About 6 by 6 inches',(QM,0,Z1),(-.10,-.17)); lab(mid('s13',4,.5),nx('s14',0),'Flap hangs from the top',(QM,.46,Z1+.13),(-.08,-.16))
lab(T('s14',0)+1.6,nx('s14',1),'The reel goes here',(17.2,-.8,8.2),(-.12,-.02),'g')
lab(T('s14',1)+1.6,nx('s14',2),'Door, all the way open',(15.6,-3.4,7.16),(-.10,.14),'r'); lab(T('s14',1)+4.6,nx('s14',2),'Reel stays above it',(16.9,-1.5,8.6),(-.13,-.06),'g'); lab(T('s14',1)+6.4,nx('s14',2),'Opener rail',(14.41,-2.2,7.66),(.02,-.17))
lab(T('s14',2)+.8,nx('s14',3),'Shelf, hung from the joist',(15.86,-2.15,7.75),(-.12,.13)); lab(T('s14',2)+3.0,nx('s14',3),'Hose reel',(RC.x,-1.1,RC.z+.3),(.12,-.06))
lab(T('s14',3)+.6,mid('s14',3,.45),'Screws in here',(SX,oy-.10,SZ),(-.10,.17)); lab(mid('s14',3,.50),nx('s14',4),'Wood pegs on the studs',(hx,-4.0,HZ),(-.06,.17)); lab(mid('s14',3,.66),nx('s14',4),'Up to the reel',(18.5,-1.39,8.0),(-.10,-.13),'g')
lab(T('s14',4)+.7,mid('s14',4,.80),'Plug, on the reel',(RC.x,-1.21,RC.z),(.10,-.16)); lab(T('s14',4)+2.5,mid('s14',4,.80),'Coupler, on the hose',(RC.x,-1.78,RC.z),(-.15,.13)); lab(mid('s14',4,.90),nx('s14',5),'Snapped together',(RC.x,-1.38,RC.z),(-.12,.17),'g'); lab(T('s14',5)+.8,nx('s14',6),'Round, smooth wood',(QM-.2,-.05,ZM-.25),(-.10,.16))
lab(T('s14',6)+.6,nx('s14',7),'Cover lifts',(QM,.9,Z1+.1),(-.12,-.10)); lab(T('s14',6)+2.4,nx('s14',7),'Paint booth, under the carport',(14.5,9,2.9),(-.10,-.20)); lab(T('s14',7)+.6,mid('s14',7,.62),'It winds back in',(RC.x,-1.1,RC.z),(-.12,.13),'g')
lab(T('s15',0)+3.4,nx('s15',1),'Oil: 40 ounces',(bx-.5,by-.35,5.72),(-.10,.16)); lab(mid('s15',1,.40),nx('s15',2),'Tank valve: closed',(AX,ty-.36,AZ+.13),(.05,-.17),'r'); lab(mid('s15',1,.70),nx('s15',2),'Drain: closed',(CX-.25,CY-.1,.63),(.10,.06),'r'); lab(T('s15',2)+1.0,nx('s15',3),'Lever: AUTO',(sx-.06,sy-.25,5.4),(.05,-.17),'g'); lab(T('s15',3)+.2,mid('s15',3,.52),'Same way as the arrow',(bx+1.0,by-.6,6.2),(.07,-.10),'g'); lab(mid('s15',3,.72),nx('s16',0),'Stops near 175',(sx-.31,sy,4.98),(-.14,.15),'g')
lab(T('s16',0)+.4,mid('s16',0,.24),'W80 knob: all the way back',(SX,SI-.25,5.62),(.06,-.12)); lab(mid('s16',0,.27),mid('s16',0,.74),'Regulator knob: backed off',(AX-.06,ry,AZ-.36),(-.12,.09)); lab(mid('s16',0,.42),nx('s16',1),'Open slowly',(AX,ty-.5,AZ+.13),(-.08,-.20)); lab(mid('s16',0,.78),nx('s16',1),'Set it to 120',gp,(-.15,-.10),'g'); lab(T('s16',1)+2.0,nx('s16',2),'Bubbles: a leak',(AX-.05,b1y-.05,AZ+.05),(.07,-.18),'r'); lab(T('s16',2)+.3,nx('s16',3),'Valve closed, pressure out',(AX,ty-.36,AZ+.13),(.04,-.17),'r'); lab(T('s16',3)+.6,nx('s16',4),'W80 knob: gun pressure',(SX,SI-.25,5.62),(.06,-.12),'g'); lab(T('s16',4)+1.6,nx('s17',0),'Must hold at 120',gp,(-.13,.20),'r')
lab(T('s17',0)+1.0,mid('s17',0,.6),'Drain the tank',(CX-.3,CY-.1,.6),(-.06,.17)); lab(mid('s17',0,.62),nx('s17',1),'Drain block 3',(SX,YT,BZ-.28),(-.08,.12))
lab(T('s17',1)+.4,mid('s17',1,.36),'Lever: AUTO',(sx-.06,sy-.25,5.4),(.05,-.17),'g'); lab(mid('s17',1,.40),nx('s17',2),'Open',(AX,ty-.5,AZ+.13),(-.06,-.18),'g'); lab(mid('s17',1,.70),nx('s17',2),'120 psi',gp,(-.03,.21),'g')
lab(T('s17',2)+.8,nx('s17',3),'Dryer beads',(SX-.15,SI-1.30,4.75),(-.12,.12)); lab(T('s17',4)+1.0,nx('s17',5),'Valve closed',(AX,ty-.36,AZ+.13),(.04,-.17),'g')

# ---------- titles, top left: one per sentence ----------
TT={'s01':['Your shop','Tank, short hose, blue line','Up, across, down','Filters, then the yellow hose','*Out the side, to the booth'],'s02':['Your parts','What you have','From your Lowe\u2019s list','*Only the reel left to buy','Your filter fittings: 3/8','Check the reel inlet'],
's03':['The first filter: 145 psi','!This switch is not adjustable','*Control it at the tank valve','*Only 120 gets through','*Leave it on auto'],'s04':['!Power off first','Drain it to zero'],'s05':['On its pallet','!Ingersoll Rand says: not on the pallet','!Check it before every start','Off the walls, to cool'],
's06':['Pipe threads: tape and sealant','Nipple, regulator, gauge, plug','Bushing, then the hose'],'s08':['Clear the studs','Bushing, coupling, fitting'],'s07':['Filters go at the end','!At least 20 feet from the compressor','Block 3 first','Nipple into the first filter','Hang it on the wall','Tube on top, drain below','Follow the arrows','*Clean, dry air','!Fill the dryer'],'s09':['Cut it square','Bevel it','Nut, then split ring','Push it on','Hand tight, mark, then wrench','!No tape on this nut'],
's10':['Up the stud','Clip it','Over the wall'],'s11':['Pick the joist','Above door and opener','!Clear of wires and tires','Let it fall a little'],'s12':['Down the far wall'],'s12b':['The tool outlet','Cut in a tee','!For tools, not for paint','Save these for later'],'s13':['Side of the building, by the corner','!Check for wires','One small hole first','Cut between two studs','Frame, seal, cover'],
's14':['The hose reel','!Measure with the door open','Shelf, then reel','Yellow hose feeds the reel','Plug, coupler, snap together','Round the edges','Lift the cover and pull','*Walk it back in'],'s15':['!Oil first','Bag off, valves closed','Breaker on, lever to auto','*It stops by itself'],'s16':['Air on, slowly','Soap every joint','!Pressure out before you tighten','*Set the gun pressure','!Test the regulator'],'s17':['Drain the water','Auto on, valve open, check 120','Check the dryer beads','!Fumes stay outside','Shut it down','*Tank to booth']}
TITLES=[]
for sid,L in TT.items():
    assert len(L)==len(ST[sid]['caps']),sid
    for i,x in enumerate(L):
        a=nx(sid,i); b=nx(sid,i+1) if i+1<len(L) else T(sid,end=True); c={'!':'r','*':'g'}.get(x[0],'y'); TITLES.append((a,b,x.lstrip('!*'),c))

# ---------- what is where at time t ----------
def slide(e,d,k):  # k 0 = away, 1 = home
    put(e,'delta_location',tuple(V(d)*(1-k)))
def state(t,bench,s):
    full=t<T('s04'); exp=nx('s02',3)<=t<nx('s02',4); on=lambda a: full or t>=a
    # compressor, skid
    lift=ZP; putc(COMP,'location','z',lift); setvis(SKID,not bench); setvis(PADS,False)
    setvis(BAG,(not full) and t<T('s15',1)+1.6 and not bench); 
    for o in BAG: put(o,'location',tuple(V((-1.6,.4,1.0))*ss(t,T('s15',1)+.3,T('s15',1)+1.6)))
    # lever: down = auto, up = off.  Rule: motor on = tank valve closed
    off=0; psi=175; run=False; vo=1; rp=120
    if T('s03')<=t<T('s04'): 
        a=nx('s03',2); b=mid('s03',2,.97)
        if a<=t: psi=120+55*ss(t,a,b)
        run=a<t<b
    elif not full:
        k=mid('s15',3,.94); c4=T('s17',4)
        off=ss(t,T('s04',0)+1.2,T('s04',0)+1.7)-ss(t,T('s15',2)+1.5,T('s15',2)+2.0)+(1 if t>=T('s17',0)-.18 else 0)-ss(t,T('s17',1)+.3,T('s17',1)+.8)+ss(t,c4+2.2,c4+2.7)
        psi=35*(1-ss(t,mid('s04',1,.55),mid('s04',1,.9))) if t<T('s15',2) else 175*ss(t,T('s15',3)+.2,k-.1)
        run=T('s15',3)-.1<t<k+.05
        o1,o2=mid('s16',0,.42),mid('s16',0,.62); p1,p2=mid('s16',0,.76),mid('s16',0,.97)
        vo=ss(t,o1,o2)-ss(t,T('s16',2)-.1,T('s16',2)+.7)+ss(t,T('s16',3)-.5,T('s16',3)-.1)-ss(t,T('s17',0)-.3,T('s17',0)-.1)+ss(t,mid('s17',1,.42),mid('s17',1,.62))-ss(t,c4+.8,c4+1.6)
        rp=120*(ss(t,p1,p2)-ss(t,T('s16',2)+.8,T('s16',2)+2.0)+ss(t,T('s16',3)-.3,T('s16',3)-.1)-ss(t,T('s17',0)-.3,T('s17',0)-.1)+ss(t,mid('s17',1,.55),mid('s17',1,.78)))
    put(LEV,'rotation_euler',tuple((0,math.radians(35-70*off),0)))
    put(NT,'rotation_euler',tuple((math.radians(-135+psi/200*270),0,0)))
    put(FWE,'rotation_euler',tuple((t*9 if run else 0,0,0)))
    put(TVH,'rotation_euler',tuple((0,0,math.radians(-90*(1-vo)))))
    dro=0
    if not full: dro=ss(t,T('s04',1)+.2,T('s04',1)+.7)-ss(t,mid('s15',1,.62),mid('s15',1,.72))+ss(t,T('s17',0)+.5,T('s17',0)+.9)-ss(t,mid('s17',0,.6),mid('s17',0,.62))
    put(DRV,'rotation_euler',tuple((0,0,math.radians(80*dro))))
    # tank end
    v=not bench; exp=False; setvis(SV,False)
    for g,a,d in ((nip,T('s06',1)+.3,(0,-.8,0)),(REG,mid('s06',1,.22),(0,-.9,0)),(GAU,mid('s06',1,.62),(-.8,0,0)),(PL4,mid('s06',1,.80),(.7,0,0))): setvis(g,on(a) and v); slide(g,d,1 if full else ss(t,a,a+1.0))
    q_=V((-1,0,0)).rotation_difference(gd.normalized()); putm(ND2,Matrix.Translation(V(gp)+GAU.delta_location)@q_.to_matrix().to_4x4()@Matrix.Rotation(math.radians(-135+min(rp,200)/200*270),4,'X')); setvis(ND2,on(mid('s06',1,.62)) and v)
    a=T('s06',2)+.5; setvis(BU1,on(a) and v); slide(BU1,(0,-.8,0),1 if full else ss(t,a,a+1.0))
    a=T('s06',2)+3.0; b=nx('s08',1); loose=(not full) and a<=t<b
    setvis(HOSE2,loose and v); put(HOSE2.data,'bevel_factor_end',max(.01,ss(t,a,a+1.8))); setvis(HE3,loose and t>a+1.8 and v)
    h=1 if full else (0 if t<b else .90+.10*ss(t,T('s08',1)+.0,T('s08',1)+.9)); setvis(FLOW,nx('s07',6)<t<nx('s07',7) and v); setvis(MEAS,T('s05',3)+.4<t<nx('s06',0) and v)
    setvis(HOSE,h>.01 and v and not exp); put(HOSE.data,'bevel_factor_end',max(.01,h)); setvis(HE1,(h>.01 or loose) and v and not exp); setvis(HE2,h>.98 and v and not exp)
    # filters
    ch=0 if t<T('s08') else ss(t,T('s08',0)+.0,T('s08',0)+1.6); ch=1 if full else ch; putc(CH,'location','y',-7.6*ch)
    tst=nx('s02',4)<=t<nx('s02',5)      # hand test: only the filters and one bushing
    a=T('s07',4)+.2; setvis(BRD,on(a) and v)
    for o in BRD: putc(o,'location','x',-1.2*(0 if full else 1-ss(t,a,a+.9)))
    k=1 if full else ss(t,T('s07',4)+1.6,T('s07',4)+3.4); off_=V((-1.5,-.2,-.05))*(1-k)
    for g,a,d in ((BLOCK,T('s07',2)-.1,(-.6,0,0)),(PLG,T('s07',2)+1.6,(0,.6,0)),(DV,T('s07',2)+3.2,(0,0,-.6)),(CO,T('s07',2)+6.0,(0,-.7,0)),(NPL,T('s07',3)+.2,(0,-.7,0)),(STK,T('s07',3)+3.0,(0,-1.5,0))):
        setvis(g,on(a) and v and not (tst and g is not STK)); put(g,'delta_location',tuple(off_+V(d)*(1-(1 if full else ss(t,a,a+1.0)))))
    a=T('s07',4)+5.6; setvis(STO,on(a) and v and not tst)
    for o in STO: putc(o,'location','x',-1.2*(0 if full else 1-ss(t,a,a+.9)))
    setvis(BUT,tst and v); slide(BUT,(0,.55,0),ss(t,T('s02',4)+2.6,T('s02',4)+4.0)); put(BUT,'rotation_euler',tuple((0,0,0)))
    a=T('s08',1)+.5; setvis(BU2,on(a) and v); slide(BU2,(0,-.8,0),1 if full else ss(t,a,a+.8))
    for g,a in ((CPL,T('s08',1)+2.4),(M3,T('s08',1)+3.9)): setvis(g,on(a) and v); slide(g,(0,-.9,0),1 if full else ss(t,a,a+1.0))
    a=mid('s07',7,.48); setvis(CO2,on(a) and v); slide(CO2,(0,-.7,0),(ss(t,T('s02',4,True)-2.3,T('s02',4,True)-1.2) if tst else 1) if full else ss(t,a,a+1.0))
    e8=T('s07',8,True); dn=0 if full else ss(t,T('s07',8)+1.0,T('s07',8)+2.4)-ss(t,e8-1.5,e8-.4); fl=1 if full or t>=e8-1.5 else ss(t,T('s07',8)+3.2,e8-2.6)
    for o in CUP3: putc(o,'location','z',-.80*dn)
    setvis(IN3,dn>.01 and v); s_=max(.02,fl); put(IN3[1],'scale',(1,1,s_)); putc(IN3[1],'location','z',-.80*dn+(SZ-.62)*(1-s_))
    pr=T('s07',8)+3.0<t<e8-2.6 and v
    for i,o in enumerate(PEB): WANT[o]=not pr; u=(t*1.7+i/46)%1; putc(o,'location','z',SZ-.30-(1.12-.415*fl)*u)
    # blue line
    if full: L=PL[-1]
    else:
        L=0
        for a,b,x0,x1 in ((T('s10',0)+.4,T('s10',0)+4.6,0,sR),(T('s10',2)+.2,T('s10',2)+3.0,sR,sTop),(T('s11',1)+.0,T('s11',1)+3.0,sTop,sFar),(T('s12',0)+.2,T('s12',0)+2.6,sFar,sEnd)):
            if t>=a: L=x0+(x1-x0)*ss(t,a,b)
    setvis(LINE,L>.02 and v and not tst); put(LINE.data,'bevel_factor_end',max(.002,L/PL[-1]))
    gl=0
    if nx('s01',2)-.1<t<nx('s01',3): gl=ss(t,T('s01',2)-.1,T('s01',2,True)-.3)
    if t>nx('s17',5): gl=ss(t,T('s17',5)+.2,T('s17',5,True)-.3)
    setvis(GLOW,gl>.003 and v); put(GLOW.data,'bevel_factor_end',max(.002,gl))
    for g,sv in CL: setvis(g,L>sv+.25 and v)
    a=T('s07',5)+.0; setvis(M5,on(a) and v and not tst); slide(M5,(0,0,.5),1 if full else ss(t,a,a+.8))
    a=T('s12b',1)+.9; setvis(TEE1,on(a) and v); slide(TEE1,(-.8,-.5,0),1 if full else ss(t,a,a+1.1))
    a=T('s12b',2)-1.2; k=1 if full else ss(t,a,a+1.6); setvis(L1,k>.01 and v); put(L1.data,'bevel_factor_end',max(.01,k)); setvis(BL1,on(a+1.2) and v); slide(BL1,(-1.0,0,0),1 if full else ss(t,a+1.2,a+2.1))
    setvis([TEE2,L2,BL2],False); setvis(CB,on(T('s12b',2)+1.0) and v)
    # door
    setvis(STUDL,T('s13',1)+.4<t<nx('s13',2) and v)
    setvis(DR,T('s13',2)-.1<t<mid('s13',2,.60) and v); putc(DR,'location','y',-.02-.7*(1-ss(t,T('s13',2)-.1,T('s13',2)+.6))+.42*ss(t,T('s13',2)+.6,mid('s13',2,.56)))
    setvis(PIL,(T('s13',2)+.8<t<T('s13',3)+2.4) and v)
    cu=full or t>T('s13',3)+2.4; setvis(plug,not cu and v); c1=ss(t,T('s13',3)+.3,T('s13',3)+2.3); setvis(CUTL,(not full) and .01<c1 and t<T('s13',3)+2.6 and v); put(CUTL.data,'bevel_factor_end',max(.01,c1))
    a=T('s13',4)+.1; setvis(FRM,on(a) and v)
    for i,o in enumerate(FRM): putc(o,'location','y',(0 if full else (-.9 if i<8 else .9)*(1-ss(t,a+.06*min(i,7),a+.06*min(i,7)+.8))))
    out=0; op=0
    if t>T('s14',6): op=ss(t,T('s14',6)+.1,T('s14',6)+.8); out=ss(t,T('s14',6)+.9,T('s14',6,True)-.4)
    if t>T('s14',7): out=1-ss(t,T('s14',7)+.5,mid('s14',7,.78)); op=1-ss(t,mid('s14',7,.80),mid('s14',7,.95))
    if nx('s17',3)<=t<nx('s17',4) or nx('s01',4)<=t<T('s02'): out=op=1
    if t>=nx('s17',4): out=op=0
    a=mid('s13',4,.42); setvis(CVR,on(a) and v); slide(CVR,(0,.9,.2),1 if full else ss(t,a,a+1.0))
    put(CVR,'rotation_euler',tuple((math.radians(82*op),0,0)))
    a=T('s14',2)+.2; setvis(SHF,on(a) and v)
    for i,o in enumerate(SHF): putc(o,'location','y',-1.0*(0 if full else 1-ss(t,a+.2*i,a+.2*i+.8)))
    a=T('s14',2)+2.6; setvis(REEL,on(a) and v); slide(REEL,(-1.2,-1.6,.0),1 if full else ss(t,a,a+1.4)); putc(DISC,'rotation_euler','y',out*2*math.pi*1.7)
    g_on=nx('s14',1)<=t<nx('s14',2) and v; setvis(GDO,g_on and t>T('s14',1)+1.2); setvis(GZN,g_on and t>T('s14',1)+4.2)
    a=T('s14',3)+.2; b=T('s14',3,True); setvis(PUL,on(a) and v); setvis([YPL]+COIL,on(a) and v); k=1 if full or t>=nx('s14',4) else .94*ss(t,a,b-.5); sn_=1 if full else ss(t,mid('s14',4,.78),mid('s14',4,.90)); slide(YF,(0,-.30,0),sn_ if nx('s14',4)<=t<nx('s14',5) else 1); slide(YPE,(0,-.30,0),sn_); setvis(YF,k>.003 and v); put(YF.data,'bevel_factor_end',max(.003,k)); setvis(YPE,k>.985 and v); a_=T('s14',4)+.1; hs=nx('s14',4)<=t; setvis(RBU,on(a_) and v); slide(RBU,(-.0,-.6,0),1 if full else ss(t,a_,a_+.9)); (setvis([YF,YPE,RBU],False) if nx('s02',5)<=t<T('s03') else None); (setvis([YF,YPE,YPL]+COIL,False) if tst else None)
    a=T('s14',5)+.2; setvis(RGD,on(a) and v); slide(RGD,(-.3,-.6,0),1 if full else ss(t,a,a+1.0))
    ho=on(T('s14',5)+2.0) and v; setvis(YHO,ho); (set_hose(out) if Memo.d.get('hose')!=out else None); Memo.d['hose']=out
    g17=nx('s17',3)<=t<nx('s17',4) or nx('s01',4)<=t<T('s02'); setvis(GUN,ho and out>.97); slide(GUN,(-.7,0,.35),1 if g17 else ss(t,T('s14',6,True)-.6,T('s14',6,True)+.0))
    # start up
    oi=T('s15',0)+3.0<t<nx('s15',1); setvis(OILB,oi and v); setvis(OILS,oi and T('s15',0)+4.0<t<T('s15',0,True)-.2 and v); setvis(OILC,v); setvis(ARR,run and v and t<mid('s15',3,.52)); 
    setvis(BRU,nx('s16',1)<t<T('s16',1)+2.2 and v); put(BRU,'location',tuple((0,.05*math.sin(t*7),.02*math.cos(t*9))))
    for o,k in BUB: 
        vis=T('s16',1)+1.7<t<nx('s16',2) and v; WANT[o]=not vis
    dw=(T('s04',1)+.6<t<mid('s04',1,.52) or T('s17',0)+.8<t<mid('s17',0,.6)) and v
    for i,o in enumerate(DROP): WANT[o]=not dw; u=(t*1.9+i/5)%1; putc(o,'location','z',-.3*u*u+lift)
    dw=mid('s17',0,.62)<t<nx('s17',1) and v
    for i,o in enumerate(DROP2): WANT[o]=not dw; u=(t*1.6+i/4)%1; putc(o,'location','z',-1.2*u*u)
    kb=ss(t,T('s17',2)+1.6,T('s17',2)+3.4); put(BEAD.node_tree.nodes['Principled BSDF'].inputs['Base Color'],'default_value',(.05+.85*kb,.2+.12*kb,.75-.3*kb,1))
    # bench
    if bench:
        s6=t<T('s08'); j=lambda i,e_=False:T('s09',i,e_)
        setvis(JTUBE,not s6); setvis(TAPE,s6); setvis(JF,s6 or t>j(3)-.2); 
        if s6: put(JF,'location',tuple(O)); put(TAPE[0].data,'bevel_factor_end',max(.01,ss(t,T('s06',0)+1.6,T('s06',0)+3.6))); [setvis(x,False) for x in (JOFF,CUT,BVE,JNUT,SPL,MRK,MRK2,WR)]; setvis(DROPS,False); return
        setvis(CUT,t<nx('s09',1)); c=ss(t,j(0)+2.0,j(0)+3.6); put(CUT,'location',tuple((0,0,.95-.62*c))); put(CUT,'rotation_euler',tuple((0,0,0)))
        setvis(JOFF,t<nx('s09',1)); put(JOFF,'location',tuple((.0+.9*ss(t,j(0)+3.6,j(0)+4.3),0,-.0-.35*ss(t,j(0)+3.7,j(0)+4.4))))
        setvis(BVE,nx('s09',1)<=t<nx('s09',2)); put(BVE,'location',tuple(O+V((1.7*(1-ss(t,j(1)-.1,j(1)+.9)),0,0)))); put(BVE,'rotation_euler',tuple((2*math.pi*3*ss(t,j(1)+1.0,j(1,)+3.4),0,0)))
        n=t>=nx('s09',2); setvis(JNUT,n); setvis(SPL,n)
        nxp=3.4-6.4*ss(t,j(2)+.1,j(2)+1.2); spx=3.0-4.55*ss(t,j(2)+1.3,j(2)+2.3)
        jx=3.6-3.6*ss(t,j(3)+1.5,j(3)+3.2); setvis(DROPS,j(3)+.5<t<j(3)+2.3)
        for d_ in DROPS: put(d_,'location',tuple((jx,0,0)))
        put(JF,'location',tuple(O+V((jx,0,0))))
        cl=ss(t,j(4)-.1,j(4)+.9); nxp+=2.95*cl; spx+=1.25*cl; rot=2*math.pi*1.5*cl
        w3=3*max(0,min(.9999,(t-j(4)-3.0)/max(.1,j(4,True)+.2-j(4)-3.0))); k3=int(w3); f3=w3-k3; fw=ss(f3,0,.68); bk=ss(f3,.72,1.0) if k3<2 else 0
        turn=math.radians(90)*(k3+fw); rot+=turn; nxp+=.02*(k3+fw)
        put(JNUT,'location',tuple(O+V((nxp,0,0)))); put(JNUT,'rotation_euler',tuple((rot,0,0))); put(SPL,'location',tuple(O+V((spx,0,0))))
        mk=t>j(4)+1.7; setvis([MRK,MRK2],mk); put(MRK,'location',tuple(O+V((nxp,0,0)))); put(MRK,'rotation_euler',tuple((turn,0,0)))
        setvis(WR,j(4)+2.6<t<nx('s09',5)); put(WR,'location',tuple(O+V((nxp-.1,0,0)))); put(WR,'rotation_euler',tuple((math.radians([-60,-30,0][k3]+90*fw-60*bk),0,0)))
    else:
        setvis(TAPE,False); setvis(DROPS,False)
