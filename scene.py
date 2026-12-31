# Shop air film. Units: feet. Built from photos of the shop and a written install sheet. Not measured.
# blender -b --factory-startup -P scene.py -- still OUT t1 t2 ... | anim OUT f0 f1 | track OUT.json
import bpy,bmesh,math,sys,os,json,time,random
from mathutils import Vector as V, Matrix, Quaternion
from bpy_extras.object_utils import world_to_camera_view
H=os.path.dirname(os.path.abspath(__file__)); args=sys.argv[sys.argv.index('--')+1:]
TM=json.load(open(H+'/timing.json')); ST={s['id']:s for s in TM}
def T(s,i=None,end=False):
    q=ST[s]
    if i is None: return q['start']+(q['dur'] if end else 0)
    return q['start']+q['caps'][i]['b' if end else 'a']
FPS=int(os.environ.get('FPS','30'))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
IN=1/12
# ---------- materials ----------
def mat(n,col,rough=.45,metal=0,emit=0,coat=0,alpha=1,bump=0,bs=8):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=(*col,1); b.inputs['Emission Strength'].default_value=emit
    if alpha<1: b.inputs['Alpha'].default_value=alpha; m.surface_render_method='BLENDED'
    if bump:
        t=nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=bs; t.inputs['Detail'].default_value=5; c=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(c.outputs['Object'],t.inputs['Vector'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.02; nt.links.new(t.outputs['Fac'],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    return m
def tmat(n,f,sx,sy,rough=.6,metal=0,bump=.25,tint=(1,1,1),gain=1.0):
    m=mat(n,(1,1,1),rough,metal); nt=m.node_tree; b=nt.nodes['Principled BSDF']; i=nt.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(H+'/tex/'+f,check_existing=True)
    uv=nt.nodes.new('ShaderNodeUVMap'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/sx,1/sy,1); nt.links.new(uv.outputs[0],mp.inputs[0]); nt.links.new(mp.outputs[0],i.inputs[0])
    x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[7].default_value=(tint[0]*gain,tint[1]*gain,tint[2]*gain,1); nt.links.new(i.outputs[0],x.inputs[6]); nt.links.new(x.outputs[2],b.inputs['Base Color'])
    if bump:
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.03; nt.links.new(i.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    return m
LUM=tmat('lum','lum.jpg',3.6,.46,.7,gain=1.1); PLY=tmat('ply','ply_b.jpg',3.3,2.5,.6,gain=1.05,bump=.06); FOIL=tmat('foil','foil_b.jpg',1.7,2.4,.36,.55,.35,gain=1.0); SID=tmat('sid','siding.jpg',2.7,3.9,.8,gain=1.05); CONC=tmat('conc','conc_b.jpg',9,6.2,.7,gain=.8,bump=.05); LEAF=tmat('leaf','leaf.jpg',9,6.4,.95,bump=.5,gain=1.9,tint=(1.08,1,.88))
CREAM=mat('cream',(.72,.66,.49),.28,coat=.4); BLK=mat('blk',(.014,.014,.016),.42,bump=.15,bs=30); BLKS=mat('blks',(.02,.02,.022),.3,coat=.3); GRAY=mat('gray',(.16,.17,.18),.5); DOOR=mat('door',(.20,.215,.22),.5); GALV=mat('galv',(.55,.58,.6),.38,.85,bump=.2,bs=14)
BRASS=mat('brass',(.80,.56,.22),.24,1); STEEL=mat('steel',(.62,.63,.64),.25,1); ALU=mat('alu',(.74,.75,.76),.34,1); ZINC=mat('zinc',(.58,.59,.60),.36,.9); IRON=mat('iron',(.035,.035,.04),.5,.6); KBLUE=mat('kblue',(.02,.10,.50),.35,.35,coat=.2); INOX=mat('inox',(.80,.81,.82),.16,1); COPPER=mat('cop',(.80,.38,.2),.25,1); RED=mat('red',(.55,.03,.03),.35,coat=.4); GREYBOX=mat('gbox',(.33,.36,.38),.4)
BLUE=mat('blue',(.015,.13,.62),.33,coat=.35); BLUEG=mat('blueg',(.03,.25,1),.3,emit=1.1); YEL=mat('yel',(.92,.66,.02),.42); RUB=mat('rub',(.02,.02,.02),.75,bump=.3,bs=20); WHITE=mat('white',(.82,.82,.80),.4); TAG=mat('tag',(.75,.9,.1),.5); GLASS=mat('glass',(.5,.75,.85),.08,alpha=.35); SLOT=mat('slot',(.01,.012,.015),.1,coat=1); CREAMW=mat('wire',(.78,.72,.55),.5)
PLAST=mat('plast',(.86,.9,.93),.2,alpha=.28); CARD=mat('card',(.48,.33,.19),.8); TIRE=RUB; GREEN=mat('green',(.05,.55,.15),.4); BARK=mat('bark',(.22,.17,.13),.95,bump=1,bs=6); BG=mat('bg',(.10,.13,.17),.9); BENCH=mat('bench',(.19,.23,.29),.55); ALUC=mat('aluc',(.85,.85,.86),.3,1); INNER=mat('inner',(.75,.78,.82),.4); WATER=mat('soap',(.85,.95,1),.05,alpha=.5); PINK=mat('pink',(.95,.45,.6),.5)
# ---------- geometry ----------
ALL={}
def link(n,me,m,g=None,smooth=False,bev=0):
    o=bpy.data.objects.new(n,me); sc.collection.objects.link(o)
    if m: o.data.materials.append(m)
    if smooth: 
        for p in me.polygons: p.use_smooth=True
        e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=.7
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2; b.limit_method='ANGLE'
    if g: ALL.setdefault(g,[]).append(o)
    return o
def box(n,lo,hi,m,g=None,bev=0,grain=None):
    lo=[min(a,b) for a,b in zip(lo,hi)],[max(a,b) for a,b in zip(lo,hi)]; lo,hi=lo
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); uv=bm.loops.layers.uv.new('UVMap'); d=[hi[i]-lo[i] for i in range(3)]
    if grain is None: grain=max(range(3),key=lambda i:d[i])
    for v in bm.verts: v.co=V([(lo[i]+hi[i])/2+v.co[i]*d[i] for i in range(3)])
    off=(lo[0]*3.7+lo[1]*2.3+lo[2]*1.9)%7 if m is LUM else 0
    for f in bm.faces:
        k=max(range(3),key=lambda i:abs(f.normal[i])); ax=[i for i in range(3) if i!=k]
        if grain in ax and ax[0]!=grain: ax=ax[::-1]
        for l in f.loops:
            if m is LUM: q=l.vert.co[ax[1]]-lo[ax[1]]; q=q/d[ax[1]]*.44+.01 if d[ax[1]]>.2 else q+.05+(off%.2); l[uv].uv=(l.vert.co[ax[0]]+off,q)
            else: l[uv].uv=(l.vert.co[ax[0]],l.vert.co[ax[1]])
    me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); return link(n,me,m,g,False,bev)
def rod(n,p0,p1,r0,m,g=None,r1=None,seg=28,bev=0):
    p0,p1=V(p0),V(p1); d=p1-p0; r1=r0 if r1 is None else r1; bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r0,radius2=r1,depth=d.length)
    me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); me.transform(Matrix.Translation((p0+p1)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    return link(n,me,m,g,seg>8,bev)
def ball(n,c,r,m,g=None,s=(1,1,1)):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=18,radius=r); me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); me.transform(Matrix.Translation(V(c))@Matrix.Diagonal((*s,1))); return link(n,me,m,g,True)
def lathe(n,prof,c,m,g=None,seg=72,axis='Z'):
    v=[];f=[];k=len(prof)
    for i in range(seg):
        a=2*math.pi*i/seg; v+=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof]
    for i in range(seg):
        j=(i+1)%seg
        for q in range(k-1): f.append((i*k+q,j*k+q,j*k+q+1,i*k+q+1))
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    R={'Z':Matrix(),'X':Matrix.Rotation(math.pi/2,4,'Y'),'Y':Matrix.Rotation(-math.pi/2,4,'X')}[axis]; me.transform(Matrix.Translation(V(c))@R); return link(n,me,m,g,True)
def torus(n,c,R,r,m,g=None,axis='Z',sx=1):
    pr=[(R+r*math.cos(a),r*sx*math.sin(a)) for a in [2*math.pi*i/14 for i in range(15)]]; return lathe(n,pr,c,m,g,48,axis)
def smooth(P,n=10):
    P=[V(p) for p in P]; Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for k in range(n):
            t=k/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-1]]
def fillet(P,r,n=12):     # straight runs with round bends
    P=[V(p) for p in P]; o=[P[0]]
    for i in range(1,len(P)-1):
        a=(P[i-1]-P[i]).normalized(); b=(P[i+1]-P[i]).normalized(); ang=a.angle(b)
        if ang>3.05: o.append(P[i]); continue
        L=r/math.tan(ang/2); s=P[i]+a*L; e=P[i]+b*L; c=P[i]+(a+b).normalized()*(r/math.sin(ang/2))
        for k in range(n+1):
            q=(s-c).lerp(e-c,k/n); 
            u=(s-c).normalized().slerp((e-c).normalized(),k/n); o.append(c+u*r)
    return o+[P[-1]]
def pipe(n,P,r,m,g=None,res=5):
    c=bpy.data.curves.new(n,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.use_fill_caps=True; s=c.splines.new('POLY'); s.points.add(len(P)-1)
    for q,p in zip(s.points,P): q.co=(*p,1)
    s.use_smooth=True; c.materials.append(m); o=bpy.data.objects.new(n,c); sc.collection.objects.link(o)
    if g: ALL.setdefault(g,[]).append(o)
    return o
def text(n,s,size,M,m,g=None):
    c=bpy.data.curves.new(n,'FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.003; c.materials.append(m); o=bpy.data.objects.new(n,c); sc.collection.objects.link(o); o.matrix_world=M
    if g: ALL.setdefault(g,[]).append(o)
    return o
def grp(n,objs,origin=(0,0,0)):    # parent under an empty for moving
    e=bpy.data.objects.new(n,None); sc.collection.objects.link(e); e.location=origin; bpy.context.view_layer.update()
    for o in objs: o.parent=e; o.matrix_parent_inverse=Matrix.Translation(V(origin)).inverted()
    return e
PX=9.0; FX=20.0; YT=-10.108
# ---------- shop ----------
box('floor',(-.3,-30,-.3),(20.4,0,0),CONC,'floor',grain=0)
box('ground',(20.4,-60,-.45),(80,40,-.3),LEAF,'ground',grain=0); box('ground2',(-60,-60,-.46),(-.3,40,-.31),LEAF,'ground',grain=0); box('ground3',(-.3,.4,-.46),(20.4,40,-.31),LEAF,'ground',grain=0); box('ground4',(-.3,-60,-.46),(20.4,-30.3,-.31),LEAF,'ground',grain=0)
# door-end wall (y=0): foil in the compressor bay, grey door in the gym bay
box('gw1',(0,0,0),(PX+.6,.05,8.25),FOIL,'gable',grain=2); box('gw2',(PX+.6,.0,7.1),(19.0,.05,8.25),PLY,'gable'); Q0,Q1,Z0,Z1=19.34,19.84,6.75,7.25; QM,ZM=(Q0+Q1)/2,(Z0+Z1)/2      # hose door: door-end wall, between the door post and the corner
def gwall(y0,y1,m,x0,x1,zlo,zhi,gr):
    for a,b,c_,d in ((x0,Q0,zlo,zhi),(Q1,x1,zlo,zhi),(Q0,Q1,zlo,Z0),(Q0,Q1,Z1,zhi)): box('gw',(a,y0,c_),(b,y1,d),m,'gable',grain=gr)
gwall(0,.05,PLY,19.0,20,0,8.25,2); gwall(.33,.38,SID,-.3,20.4,-.2,8.6,0)
for x_ in (19.0,20.0): box('gst',(x_-.06,.05,0),(x_+.06,.33,8.2),LUM,'gable')
for x in (9.75,18.95): box('jamb',(x-.06,-.3,0),(x+.06,0,7.1),LUM,'gable')
for i in range(4): box('gd',(9.9,-.16,i*1.75+.02),(18.8,-.06,i*1.75+1.74),DOOR,'gable',.03)
for i in range(4): 
    for k in range(3): box('gr',(9.95,-.19,i*1.75+.35+k*.5),(18.75,-.16,i*1.75+.42+k*.5),DOOR,'gable',.01)
for x in (11.4,16.4): box('gwin',(x,-.2,4.0),(x+1.5,-.15,4.55),WHITE,'gable',.08)
for x in (9.62,19.12):
    for z in (6.98,7.16): box('trk',(x-.02,-8.4,z),(x+.10,-.2,z+.03),GALV,'track')
    box('trk',(x-.02,-8.4,6.98),(x+.01,-.2,7.19),GALV,'track'); box('trkh',(x,-8.3,7.19),(x+.1,-8.2,8.3),GALV,'track'); box('trkv',(x-.02,-.32,0),(x+.08,-.2,6.98),GALV,'track')
box('oprail',(14.36,-10.6,7.55),(14.46,-.3,7.66),BLKS,'track'); box('opn',(13.95,-11.7,7.25),(14.87,-10.5,7.8),mat('navy',(.02,.04,.12),.35),'track',.05); box('opn2',(13.98,-10.52,7.24),(14.84,-10.3,7.75),WHITE,'track',.06)
for x in (14.05,14.75): box('hang',(x,-11,7.8),(x+.06,-10.9,8.3),GALV,'track')
# side wall x=0, back wall
box('w0',(-.05,-30,0),(0,-9.6,8.25),FOIL,'w0',grain=2); box('w0b',(-.05,-6,0),(0,0,8.25),FOIL,'w0',grain=2); box('w0c',(-.05,-9.6,7),(0,-6,8.25),FOIL,'w0',grain=2); box('back',(0,-30.05,0),(20,-30,8.25),PLY,'back')
# far wall with the hose opening left in it; plug pieces fill it until the cut
def wall(x0,x1,m,zlo,zhi,g,gr): box('fw',(x0,-30,zlo),(x1,0,zhi),m,g,grain=gr)
wall(FX-.04,FX,PLY,3.3,8.0,'far',1); box('foilfar',(FX-.03,-30,0),(FX,0,3.3),FOIL,'far',grain=1); wall(FX+.33,FX+.38,SID,-.2,8.6,'far',1)
y=0
while y>=-30: box('fst',(FX,y-.0625,0),(FX+.33,y+.0625,8.0),LUM,'far'); y-=2
box('fpl',(FX,-30,8.0),(FX+.33,0,8.25),LUM,'far'); box('fpli',(FX-.02,-30,8.0),(FX,0,8.25),LUM,'far')
plug=[box('plg',(Q0,-.002,Z0),(Q1,.05,Z1),PLY,None,grain=2),box('plgo',(Q0,.33,Z0),(Q1,.382,Z1),SID,None,grain=0)]
# partition
for i in range(0,8): box('pst',(PX-.15,-2*i-.0625-.06,0),(PX+.15,-2*i+.0625-.06,8.0),LUM,'part')
box('ppl',(PX-.15,-14.3,8.0),(PX+.15,0,8.125),LUM,'part'); box('ppl2',(PX-.15,-14.3,8.13),(PX+.15,0,8.25),LUM,'part'); box('pply',(PX-.2,-7.6,2.5),(PX-.15,-.3,3.2),PLY,'part2')
# joists, rafters, roof foil
for i in range(1,15):
    y=-2*i; box('jst',(0,y-.0625,8.25),(FX+.33,y+.0625,8.71),LUM,'joist' if i!=5 else 'jmain')
    if i not in (5,): box('clip',(FX-.05,y+.07,7.95),(FX-.04,y+.2,8.45),GALV,'joist')
def slab(n,a,b,y0,y1,th,m,g):
    a,b=V(a),V(b); d=(b-a); nrm=V((-d.z,0,d.x)).normalized()*th; L=d.length; me=bpy.data.meshes.new(n); vs=[]
    for y in (y0,y1):
        for p in (a,b,b+nrm,a+nrm): vs.append((p.x,y,p.z))
    me.from_pydata(vs,[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]); uv=me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        for li in p.loop_indices:
            c=me.vertices[me.loops[li].vertex_index].co; s=(V((c.x,0,c.z))-V((a.x,0,a.z))).length; uv.data[li].uv=(s,c.y) if m is not FOIL else (c.y,s)
    return link(n,me,m,g)
for sgn in (0,1):
    e=(-1.2,8.05) if not sgn else (21.6,8.05); r=(10.17,13.2)
    a,b=((e[0],0,e[1]),(r[0],0,r[1])) if not sgn else ((r[0],0,r[1]),(e[0],0,e[1]))
    slab('roof',a,b,-30.5,.9,.10,FOIL,'roof'); slab('shing',V(a)+V((0,0,.13)),V(b)+V((0,0,.13)),-31,1.4,.06,GRAY,'roof')
    for i in range(0,16): slab('raf',V(a)-V((0,0,.44)),V(b)-V((0,0,.44)),-2*i-.06,-2*i+.06,.42,LUM,'roof')
for i in (2,4,6,8,10): slab('web',(5.5,0,8.6),(8.2,0,11.6),-2*i+.07,-2*i+.19,.28,LUM,'roof')
for i in (3,5,7): slab('web',(12.2,0,11.6),(15.2,0,8.6),-2*i+.07,-2*i+.19,.28,LUM,'roof')
me_=bpy.data.meshes.new('gt'); me_.from_pydata([(-.3,.03,8.25),(20.3,.03,8.25),(20.3,.03,8.6),(10.17,.03,12.9),(-.3,.03,8.6)],[],[(0,1,2,3,4)]); uv_=me_.uv_layers.new(name='UVMap')
for li,q in enumerate(((0,0),(20.6,0),(20.6,.4),(10.4,4.6),(0,.4))): uv_.data[li].uv=q
link('gt',me_,PLY,'roof')
box('fascia',(21.55,-31,7.85),(21.65,1.4,8.35),SID,'roof',grain=1); box('soffit',(FX+.38,-31,8.0),(21.55,1.4,8.04),WHITE,'roof')
# clutter
def tire(c,R,w,ax,g='tires'):
    R=R*1.25; pr=[(R*.60,-w*.8),(R*.78,-w*1.0),(R*.93,-w*.98),(R*.99,-w*.8)]
    for k in range(5): z=-w*.68+k*w*.3; pr+=[(R,z),(R,z+w*.2),(R*.965,z+w*.21),(R*.965,z+w*.29)]
    pr+=[(R*.99,w*.8),(R*.93,w*.98),(R*.78,w*1.0),(R*.60,w*.8)]; lathe('tire',pr,c,TIRE,g,64,ax)
    for sg in (-1,1): lathe('rim',[(R*.64,-w*.86*sg),(R*.60,-w*.9*sg),(R*.56,-w*.78*sg),(R*.54,-w*.3*sg),(R*.42,-w*.12*sg),(R*.30,-w*.30*sg),(R*.14,-w*.34*sg),(R*.13,-w*.2*sg),(0,-w*.2*sg)],c,ZINC,g,48,ax)
    A={'Y':(lambda a,q:(c[0]+q*math.cos(a),c[1],c[2]+q*math.sin(a)))}[ax]
    for k in range(8):
        a=2*math.pi*k/8; q=A(a,R*.36); rod('hole',(q[0],q[1]-w*.32,q[2]),(q[0],q[1]+w*.32,q[2]),R*.055,SLOT,g,None,16)
for c,R,w,ax in (((11.0,-3,9.25),.95,.36,'Y'),((12.6,-5,9.3),1.0,.38,'Y'),((11.2,-13,9.2),.9,.36,'Y'),((13.3,-15,9.2),.95,.36,'Y'),((7.1,-5,9.2),.95,.35,'Y'),((6.5,-13,9.2),.95,.35,'Y')): tire(c,R,w,ax)
for k,(z,x1) in enumerate(((8.75,19),(8.78,14.4),(8.76,8))): pipe('nm',smooth([(1,-3-k*1.7,z),(4,-3.6-k*1.6,z+.03),(7,-3.1-k*1.7,z),(9,-3.7-k*1.7,z+.05),(12,-3.3-k*2.1,z),(x1 if x1>12 else 12.5,-4.2-k*2,z)],6),.022,CREAMW,'wires')
def chest(x,y,z0,w,d,h,m,n,g):
    box('ch',(x,y-w,z0),(x+d,y,z0+h),BLKS,g,.03); 
    for i in range(n): box('dr',(x-.03,y-w+.06,z0+.08+i*(h-.12)/n),(x,y-.06,z0+.05+(i+1)*(h-.12)/n),m,g,.012); box('hd',(x-.07,y-w*.62,z0+.02+(i+.5)*(h-.12)/n),(x-.03,y-w*.38,z0+.09+(i+.5)*(h-.12)/n),STEEL,g,.01)
chest(7.3,-6.4,.35,2.1,1.4,2.1,RED,5,'chest'); chest(7.4,-6.5,2.45,1.95,1.2,1.0,RED,2,'chest'); chest(7.3,-8.9,.35,2.2,1.4,2.3,GREYBOX,5,'chest'); chest(7.4,-9.0,2.65,2.0,1.2,1.3,GREYBOX,4,'chest')
for a in (-6.5,-8.3,-9.0,-10.9): rod('cst',(7.6,a,.0),(7.6,a-.1,.35),.12,RUB,'chest')
CH=grp('CHEST',ALL['chest'])
box('fr1',(16.6,-23.5,0),(19.4,-21,5.6),WHITE,'clut',.06); box('fr2',(16.7,-26.3,0),(19.4,-23.7,5.5),WHITE,'clut',.06); box('mw',(17,-23.2,5.6),(18.7,-21.4,6.6),ALU,'clut',.04); box('wb',(16.9,-7.3,0),(19.3,-1.4,4.1),CARD,'clut',.02)
for i in range(6): box('pal',(16.86,-7.32,.1+i*.68),(16.9,-1.38,.6+i*.68),LUM,'clut')
sg=box('sign',(FX-.10,-17.6,4.6),(FX-.05,-15.6,7.4),WHITE,'clut',.02)
RX=Matrix(((0,0,-1,0),(-1,0,0,0),(0,1,0,0),(0,0,0,1)))   # text facing -x
text('sg1','ALASKA',.42,Matrix.Translation((FX-.105,-16.6,6.95))@RX,BLKS,'clut'); text('sg2','1',1.5,Matrix.Translation((FX-.105,-16.6,5.75))@RX,BLKS,'clut')
# ---------- compressor ----------
CX,CY=6.0,-3.3; c='comp'; SK=.33
lathe('tank',[(0,.5),(.35,.52),(.68,.62),(.9,.8),(.99,1.0),(1,1.12),(1,4.1),(.99,4.22),(.9,4.42),(.68,4.6),(.35,4.7),(0,4.72)],(CX,CY,0),CREAM,c,96)
for a in (45,165,285): 
    ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a)); r_=rod('leg',(CX+.80*ca,CY+.80*sa,.98),(CX+.93*ca,CY+.93*sa,.02),.19,CREAM,c,.14,4); rod('foot',(CX+.95*ca,CY+.95*sa,0),(CX+.95*ca,CY+.95*sa,.035),.2,CREAM,c)
    rod('blt',(CX+1.02*ca,CY+1.02*sa,.0),(CX+1.02*ca,CY+1.02*sa,.13),.035,STEEL,c); rod('nut',(CX+1.02*ca,CY+1.02*sa,.035),(CX+1.02*ca,CY+1.02*sa,.085),.062,STEEL,c,None,6)
box('plat',(CX-.75,CY-1.35,4.75),(CX+.85,CY+1.45,4.82),CREAM,c,.02); box('platl',(CX-.78,CY-1.35,4.45),(CX-.73,CY+1.45,4.82),CREAM,c,.02); box('platr',(CX+.8,CY-1.35,4.45),(CX+.85,CY+1.45,4.82),CREAM,c,.02)
# pump, near the -y end, facing the camera (-x)
bx,by=CX-.05,CY-.62
box('crk',(bx-.36,by-.36,4.82),(bx+.36,by+.36,5.62),BLK,c,.07); rod('crkc',(bx-.42,by,5.2),(bx-.36,by,5.2),.2,BLK,c); rod('crkp',(bx-.435,by,5.2),(bx-.42,by,5.2),.15,ALU,c); box('base',(bx-.44,by-.46,4.82),(bx+.44,by+.46,4.94),BLK,c,.03)
for i in range(7): box('fin',(bx-.27,by-.27,5.64+i*.07),(bx+.27,by+.27,5.675+i*.07),BLK,c,.01)
box('cylc',(bx-.2,by-.2,5.6),(bx+.2,by+.2,6.15),BLK,c)
box('head',(bx-.34,by-.34,6.12),(bx+.34,by+.34,6.38),BLK,c,.04)
for i in range(8): box('hf',(bx-.3+i*.08,by-.35,6.38),(bx-.27+i*.08,by+.35,6.44),BLK,c)
rod('flt0',(bx,by-.05,6.4),(bx,by-.05,6.58),.06,STEEL,c); rod('flt',(bx,by-.05,6.58),(bx,by-.05,6.86),.3,BLKS,c,None,48,.03)
pipe('corr',smooth([(bx-.3,by-.3,6.25),(bx-.42,by-.5,5.9),(bx-.4,by-.55,5.4),(bx-.3,by-.42,5.1)],8),.07,BLK,c); pipe('corr2',smooth([(bx-.3,by+.3,6.25),(bx-.45,by+.5,5.95),(bx-.42,by+.5,5.6),(bx-.3,by+.36,5.45)],8),.07,BLK,c)
pipe('disch',smooth([(bx+.2,by+.34,6.25),(bx+.2,by+.7,6.25),(bx+.1,by+.85,5.9),(bx-.0,by+.8,5.0),(bx-.1,by+.8,4.6)],8),.045,COPPER,c)
rod('motr',(bx-.35,CY+.95,5.25),(bx+.45,CY+.95,5.25),.33,BLKS,c,None,48,.03); box('mcap',(bx-.25,CY+.8,5.5),(bx+.35,CY+1.1,5.72),BLKS,c,.06); box('mft',(bx-.25,CY+.7,4.82),(bx+.35,CY+1.2,5.0),BLK,c)
FW=[lathe('fwr',[(.45,-.08),(.51,-.08),(.51,.08),(.45,.08),(.45,-.08)],(bx+.68,by,5.35),BLK,None,64,'X'),rod('hub',(bx+.6,by,5.35),(bx+.78,by,5.35),.12,BLK)]
for a in range(5): 
    q=2*math.pi*a/5; FW.append(rod('sp',(bx+.68,by,5.35),(bx+.68,by+.46*math.cos(q),5.35+.46*math.sin(q)),.055,BLK,None,.035,10))
FWE=grp('FW',FW,(bx+.68,by,5.35)); ALL[c]+=FW
for i in range(15): pipe('cg',[(bx+.9,CY-1.45+i*.2,4.7),(bx+.9,CY-1.45+i*.2,6.3)],.008,BLKS,c,2)
for i in range(9): pipe('cg',[(bx+.9,CY-1.45,4.7+i*.2),(bx+.9,CY+1.35,4.7+i*.2)],.008,BLKS,c,2)
for q in ((CY-1.45,),(CY+1.35,)):
    for i in range(9): pipe('cg',[(bx+.45,q[0],4.7+i*.2),(bx+.9,q[0],4.7+i*.2)],.008,BLKS,c,2)
# switch, lever, gauge on the tank shoulder
sx,sy=CX-.72,CY+.35
rod('sb',(sx+.05,sy,4.25),(sx,sy,4.62),.08,CREAM,c); rod('sn',(sx,sy,4.6),(sx,sy,4.78),.045,STEEL,c); box('psw',(sx-.2,sy-.17,4.78),(sx+.12,sy+.17,5.12),BLKS,c,.03); box('pswl',(sx-.205,sy-.1,4.96),(sx-.2,sy+.1,5.06),WHITE,c)
LEV=grp('LEV',[rod('lv',(sx-.05,sy-.17,5.0),(sx-.05,sy-.24,5.0),.03,STEEL,c),box('lva',(sx-.07,sy-.26,4.98),(sx-.03,sy-.235,5.3),RED,c,.01)],(sx-.05,sy-.2,5.0))
rod('gg0',(sx-.05,sy+.0,4.7),(sx-.24,sy,4.68),.025,BRASS,c); rod('gg',(sx-.24,sy,4.68),(sx-.31,sy,4.68),.14,STEEL,c,None,40); rod('ggf',(sx-.31,sy,4.68),(sx-.314,sy,4.68),.125,WHITE,c,None,40)
def needle(p,L,g=None):   # dial faces -x ; 0 deg = zero mark
    o=box('ndl',(p[0]-.012,p[1]-.007,p[2]-.02),(p[0]-.006,p[1]+.007,p[2]+L),RED,g); return grp('N',[o],p)
NT=needle((sx-.312,sy,4.68),.10); ALL[c].append(NT.children[0])
for k in range(9):
    a=math.radians(225-k*270/8); box('tk',(0,0,0),(.004,.01,.02),BLKS,c).matrix_world=Matrix.Translation((sx-.317,sy-.105*math.cos(a)*-1*-1,4.68+.105*math.sin(a)))
pipe('unl',smooth([(sx,sy-.17,4.9),(sx-.1,sy-.4,4.95),(sx-.05,sy-.6,4.8),(sx+.1,sy-.75,4.9)],8),.018,COPPER,c)
rod('dr0',(CX,CY,.5),(CX,CY,.3),.04,BRASS,c); rod('dr1',(CX,CY,.32),(CX-.32,CY-.1,.3),.035,BRASS,c); DRV=grp('DRV',[box('drh',(CX-.36,CY-.16,.33),(CX-.12,CY-.11,.36),RED,c,.01)],(CX-.24,CY-.1,.34))
box('lbl',(CX-.985,CY-.3,3.0),(CX-.975,CY-.0,3.5),WHITE,None); 
# outlet and tank valve, axis -y
AX,AZ=CX-.25,2.42; ty=CY-.97
rod('bung',(AX,ty+.02,AZ),(AX,ty-.07,AZ),.2,CREAM,c); rod('red',(AX,ty-.07,AZ),(AX,ty-.17,AZ),.14,STEEL,c,None,6); rod('tvn',(AX,ty-.17,AZ),(AX,ty-.24,AZ),.045,STEEL,c)
rod('tv',(AX,ty-.24,AZ),(AX,ty-.5,AZ),.062,BRASS,c,None,8); rod('tvs',(AX,ty-.36,AZ),(AX,ty-.36,AZ+.12),.03,BRASS,c)
TVH=grp('TVH',[box('tvh',(AX-.03,ty-.34,AZ+.12),(AX+.03,ty-.72,AZ+.14),YEL,c,.008)],(AX,ty-.36,AZ+.13)); YV=ty-.5
BAG=[box('bag',(bx-.5,CY+.02,4.85),(bx-.05,CY+.42,6.0),PLAST,None,.08),box('bagp',(bx-.4,CY+.08,4.9),(bx-.15,CY+.36,5.7),WHITE,None,.05)]
COMP=grp('COMP',[o for o in ALL[c] if o.parent is None]+[LEV,DRV,TVH,FWE,NT]+BAG)
SKID=[]
for y in (CY-1.15,CY+1.15): SKID.append(box('sk',(CX-1.4,y-.22,0.17),(CX+1.4,y+.22,.30),LUM,None))
for x in (CX-1.25,CX,CX+1.25): SKID.append(box('sk',(x-.12,CY-1.5,0),(x+.12,CY+1.5,.17),LUM,None))
for x in (CX-.9,CX+.75): SKID.append(box('sk',(x-.22,CY-1.4,.17),(x+.22,CY+1.4,.30),LUM,None))
PADS=[rod('pad',(CX+.95*math.cos(math.radians(a)),CY+.95*math.sin(math.radians(a)),0),(CX+.95*math.cos(math.radians(a)),CY+.95*math.sin(math.radians(a)),.008),.27,RUB) for a in (45,165,285)]
AZ+=.30; ZP=.30     # the tank stands on its pallet for the whole film
# ---------- tank-end parts, along -y ----------
def G(n,objs,o=(0,0,0)): return grp(n,objs,o)
def gauge(p,r,ax):   # face along ax
    p=V(p); a=V(ax).normalized(); return [rod('gs',p,p+a*.08,.022,BRASS),rod('gb',p+a*.08,p+a*.14,r,STEEL,None,None,40),rod('gf',p+a*.14,p+a*.143,r*.9,WHITE,None,None,40)],p+a*.144
SPD=mat('spd',(.022,.022,.026),.42,.25,coat=.25); SPL_=mat('spl_',(.70,.71,.72),.35,.8)
nip=G('nip',[rod('n1',(AX,YV+.045,AZ),(AX,YV-.125,AZ),.0345,BRASS)]+[torus('nt',(AX,YV-.004-.011*k,AZ),.0345,.004,BRASS,None,'Y') for k in range(8)])
r0=YV-.085; ry=r0-.12
rb=[box('rb',(AX-.10,r0-.215,AZ-.085),(AX+.10,r0-.025,AZ+.085),SPD,None,.018),rod('rbp',(AX,r0,AZ),(AX,r0-.24,AZ),.068,SPD,None,None,8,.006),rod('rbc',(AX,ry,AZ+.08),(AX,ry,AZ+.115),.072,SPD,None,None,24,.008),rod('rbn',(AX,ry,AZ-.08),(AX,ry,AZ-.115),.098,SPD,None,None,40,.008),rod('rbo',(AX,ry,AZ-.11),(AX,ry,AZ-.235),.080,SPD,None,None,40,.006),rod('rk',(AX,ry,AZ-.235),(AX,ry,AZ-.45),.090,SPD,None,.084,40,.012)]+[rod('rkr',(AX+.089*math.cos(k*math.pi/12),ry+.089*math.sin(k*math.pi/12),AZ-.25),(AX+.085*math.cos(k*math.pi/12),ry+.085*math.sin(k*math.pi/12),AZ-.43),.0065,SPD,None,None,8) for k in range(24)]+[box('rlb',(AX-.0835,ry-.045,AZ-.205),(AX-.076,ry+.045,AZ-.135),SPL_,None,.002)]
ar=box('arr',(AX-.1035,ry-.045,AZ-.062),(AX-.099,ry+.065,AZ-.046),WHITE); ar2=rod('arr2',(AX-.1015,ry-.04,AZ-.054),(AX-.1015,ry-.085,AZ-.054),.024,WHITE,None,0,4)
REG=G('REG',rb+[ar,ar2])
gd=V((-1,0,0)); go,gp=gauge(V((AX-.095,ry,AZ)),.104,(-1,0,0)); GAU=G('GAU',go+[rod('gh',(AX-.095,ry,AZ),(AX-.135,ry,AZ),.034,BRASS,None,None,6)]+[box('gtk',(-.0015,-.003,-.012),(.0015,.003,.012),BLKS) for _ in range(11)])
for k_,o_ in enumerate([o for o in go[0:0]]): pass
for k_,o_ in enumerate(GAU.children[-11:]):
    a_=math.radians(-135+k_*27); o_.matrix_world=Matrix.Translation(V(gp))@Matrix.Rotation(a_,4,'X')@Matrix.Translation((0,0,.078))
PL4=G('PL4',[rod('p4',(AX+.09,ry,AZ),(AX+.115,ry,AZ),.024,BRASS),rod('p4h',(AX+.112,ry,AZ),(AX+.150,ry,AZ),.034,BRASS,None,None,6)])
nd=box('nd2',(-.006,-.006,-.015),(.006,.006,.075),RED); ND2=nd
sd=V((-1,-.7,.05)).normalized(); s0=V((AX,ry,AZ+.03))+sd*.1
SV=G('SV',[rod('s1',s0,s0+sd*.1,.026,BRASS),rod('s2',s0+sd*.08,s0+sd*.13,.05,BRASS,None,None,6),rod('s3',s0+sd*.13,s0+sd*.26,.036,BRASS),rod('s4',s0+sd*.26,s0+sd*.3,.02,STEEL),torus('s5',s0+sd*.34,.045,.007,STEEL,None,'Y')])
b1y=r0-.24
BU1=G('BU1',[rod('b1',(AX,b1y+.03,AZ),(AX,b1y-.02,AZ),.036,BRASS),rod('b1h',(AX,b1y-.02,AZ),(AX,b1y-.08,AZ),.062,BRASS,None,None,6)])
def hend(p,d): p=V(p); d=V(d).normalized(); return [rod('he',p,p+d*.05,.03,BRASS),rod('he2',p+d*.05,p+d*.1,.045,BRASS,None,None,6),rod('he3',p+d*.1,p+d*.28,.045,BRASS)]
LX,LY,LZ=8.50,-7.40,4.30      # start of the blue line, on the open studs
SX,SZ=19.61,5.2; SI=YT-.30; SOY=SI-1.50      # filters, on the far wall
h1=V((AX,b1y-.06,AZ)); h2=V((LX,LY+.11,LZ))
HP=smooth([h1-V((0,.2,0)),h1-V((0,.55,.03)),(6.2,h1.y-.95,2.15),(7.2,-6.55,1.7),(8.0,-6.35,2.2),(8.4,-6.25,3.2),(8.5,-6.4,4.0),h2+V((0,.45,0)),h2+V((0,.2,0))],10)
HOSE=pipe('jh',HP,.034,RUB); HE1=G('HE1',hend(h1,(0,-1,0))); HE2=G('HE2',hend(h2,(0,1,0)))
H2P=smooth([h1-V((0,.2,0)),h1-V((0,.5,.05)),(5.9,h1.y-.95,1.7),(6.1,h1.y-1.15,.7),(6.5,-6.7,.07),(7.0,-6.4,.05),(7.15,-5.7,.05),(6.7,-5.2,.05),(6.2,-5.3,.05)],10); HOSE2=pipe('jh2',H2P,.034,RUB); HE3=G('HE3',hend((6.0,-5.36,.06),(1,.3,0)))
FLOW=[rod('fl',(SX-.2,SI,5.9),(SX-.2,SI-1.2,5.9),.022,GREEN),rod('fl2',(SX-.2,SI-1.2,5.9),(SX-.2,SI-1.45,5.9),.07,GREEN,None,0)]
MEAS=[rod('me',(CX-.2,-2.28,1.7),(CX-.2,-.06,1.7),.035,GREEN)]+[rod('me',(CX-.2,y,1.5),(CX-.2,y,1.9),.02,GREEN) for y in (-2.28,-.07)]
# ---------- filters ----------
BRD=[box('brd',(FX-.16,-13.7,4.85),(FX-.04,-9.5,5.55),LUM,None,grain=1)]
STO=[box('sto',(19.36,YT+.085,4.93),(FX-.16,YT+.21,5.47),LUM,None,grain=2)]
def unit(y,first=False,last=False):
    L=[box('ub',(SX-.13,y-.2,SZ-.13),(SX+.13,y+.2,SZ+.13),ZINC,None,.025),rod('uc',(SX,y,SZ+.1),(SX,y,SZ-.17),.175,ZINC,None,None,48,.015)]
    for k in range(20):
        a=2*math.pi*k/20; L.append(rod('kn',(SX+.176*math.cos(a),y+.176*math.sin(a),SZ-.16),(SX+.176*math.cos(a),y+.176*math.sin(a),SZ-.05),.012,ZINC,None,None,8))
    L.append(lathe('cup',[(.165,SZ-.17),(.165,SZ-.62),(.15,SZ-.72),(.1,SZ-.79),(.06,SZ-.81),(0,SZ-.81)],(SX,y,0),ZINC,None,48))
    for a in (150,210): L.append(rod('sl' if not last else 'slL',(SX+.152*math.cos(math.radians(a)),y+.152*math.sin(math.radians(a)),SZ-.28),(SX+.152*math.cos(math.radians(a)),y+.152*math.sin(math.radians(a)),SZ-.62),.024,SLOT,None,None,12))
    L.append(rod('dn',(SX,y,SZ-.8),(SX,y,SZ-.92),.045,BLKS if not last else STEEL,None,None,12 if not last else 6))
    if first: L+=[rod('k1',(SX,y,SZ+.1),(SX,y,SZ+.27),.12,ZINC,None,None,40,.01),rod('k2',(SX,y,SZ+.27),(SX,y,SZ+.46),.135,BLKS,None,.125,24,.015)]; L+=gauge((SX-.13,y,SZ),.105,(-1,0,0))[0]
    else: L.append(rod('k1',(SX,y,SZ+.1),(SX,y,SZ+.2),.15,ZINC,None,None,40,.02))
    L+=[box('ar',(SX-.135,y-.08-(0 if not first else .06),SZ+.085),(SX-.131,y+.06-(0 if not first else .06),SZ+.105),RED)]
    return L
BEAD=mat('bead',(.05,.2,.75),.4,coat=.5)
Us=[unit(SI-.25,True),unit(SI-.75),unit(SI-1.25,False,True)]
br=[]
for y in (SI-.5,SI-1.0): br+=[box('jb',(SX-.15,y-.05,SZ-.16),(SX+.15,y+.05,SZ+.16),ZINC,None,.015),box('jl',(SX-.02,y-.055,SZ-.45),(FX-.16,y+.055,SZ-.1),GRAY,None,.01)]
for y,d in ((SI-.03,1),(SI-1.47,-1)): br.append(rod('pf',(SX,y-.03*d,SZ),(SX,y+.03*d,SZ),.1,ZINC,None,None,6))
for o_ in Us[2]:
    if o_.name.startswith('slL'): o_.data.materials[0]=BEAD
CUP3=[o for o in Us[2] if o.name.split('.')[0] in ('cup','slL','dn')]
IN3=[rod('ct',(SX,SI-1.25,SZ-.74),(SX,SI-1.25,SZ-.10),.028,GRAY,None,None,20),rod('bdk',(SX,SI-1.25,SZ-.62),(SX,SI-1.25,SZ-.205),.150,BEAD,None,None,40)]
CUP3+=IN3
STK=G('STK',sum(Us,[])+br+IN3)
random.seed(7); PEB=[]
for _ in range(46): a_=random.uniform(0,6.283); r_=random.uniform(.045,.115); PEB.append(ball('peb',(SX+r_*math.cos(a_),SI-1.25+r_*math.sin(a_),0),.013,BEAD))
BU2=G('BU2',[rod('b2',(LX,LY+.11,LZ),(LX,LY+.03,LZ),.062,BRASS,None,None,6),rod('b2t',(LX,LY+.04,LZ),(LX,LY-.04,LZ),.036,BRASS)])
oy=SOY
BUT=G('BUT',[rod('b4n',(SX,SI-.04,SZ),(SX,SI+.10,SZ),.030,INOX),rod('b4',(SX,SI+.065,SZ),(SX,SI+.13,SZ),.058,BRASS,None,None,6),rod('b4t',(SX,SI+.13,SZ),(SX,SI+.19,SZ),.036,BRASS)])   # nipple and bushing, shown on their own
CPL=G('CPL',[rod('cp',(LX,LY+.02,LZ),(LX,LY-.17,LZ),.074,IRON,None,None,8,.006)])
CO2=G('CO2',[rod('c0',(SX,oy+.02,SZ),(SX,oy-.06,SZ),.054,BRASS,None,None,6)])
def fit(p,d,big=True,ts=.046):   # MaxLine fitting: threads at p, tube leaves at p+d*.3
    p=V(p); d=V(d).normalized(); return [rod('ft',p-d*.05,p+d*.03,ts,STEEL),rod('fh',p+d*.02,p+d*.08,.075,STEEL,None,None,6),rod('fb',p+d*.08,p+d*.13,.058,STEEL),rod('fn',p+d*.12,p+d*.25,.078,STEEL,None,None,6,.006),rod('fr',p+d*.25,p+d*.27,.06,STEEL)]
m3=V((LX,LY-.18,LZ)); M3=G('M3',fit(m3,(0,-1,0)))
# ---------- blue line ----------
TR=.041; RX_=8.62; BZ=SZ
TUBE=fillet([m3+V((0,-.2,0)),(LX,YT,LZ),(RX_,YT,6.2),(RX_,YT,8.50),(SX,YT,8.375),(SX,YT,BZ+.33)],.68,16)
def plen(P): 
    s=[0]
    for a,b in zip(P,P[1:]): s.append(s[-1]+(b-a).length)
    return s
PL=plen(TUBE); 
def at(s): 
    for i in range(1,len(PL)):
        if PL[i]>=s: k=(s-PL[i-1])/max(1e-9,PL[i]-PL[i-1]); return TUBE[i-1].lerp(TUBE[i],k)
    return TUBE[-1]
def s_of(p): p=V(p); return min((( (q-p).length),PL[i]) for i,q in enumerate(TUBE))[1]
# denser points so growth is even
def dense(P,st=.12):
    o=[P[0]]
    for a,b in zip(P,P[1:]):
        n=max(1,int((b-a).length/st)); o+=[a.lerp(b,(k+1)/n) for k in range(n)]
    return o
LINE=pipe('line',dense(TUBE),TR,BLUE,None,8); LINE.data.bevel_factor_mapping_start='SPLINE'; LINE.data.bevel_factor_mapping_end='SPLINE'
GLOW=pipe('glow',dense(TUBE),TR*1.7,BLUEG,None,6); GLOW.data.bevel_factor_mapping_end='SPLINE'; GLOW.data.bevel_factor_mapping_start='SPLINE'
sR=s_of((RX_,YT,7.8)); sTop=s_of((9.35,YT,8.49)); sFar=s_of((19.2,YT,8.38)); sEnd=PL[-1]
def clipv(p,back):  # back = direction to the wood
    p=V(p); b=V(back); L=[torus('cl',p,.052,.012,BLKS,None,'Z')]; q=p+b*.05; L.append(rod('cs',q,p+b,.03,BLKS,None,None,8)); return L
CL=[(G('cl',[torus('cl',(LX,-8.1,LZ),.052,.012,BLKS,None,'Y'),rod('cs',(LX+.05,-8.1,LZ),(PX-.15,-8.1,LZ),.03,BLKS,None,None,8)]),.6)]
for z in (6.35,7.7): CL.append((G('cl',clipv((RX_,YT-0,z),(PX-.15-RX_,0,0))),s_of((RX_,YT,z))))
def cliph(p):
    p=V(p); return [torus('cl',p,.052,.012,BLKS,None,'X'),box('cs',(p.x-.03,p.y,p.z-.02),(p.x+.03,-10.055,p.z+.075),BLKS)]
for x in (10.2,14.4,18.6): 
    z=8.5-(x-RX_)/(19.885-RX_)*.125; CL.append((G('clh',cliph((x,YT,z))),s_of((x,YT,z))))
for z in (7.35,6.1): CL.append((G('cl',clipv((SX,YT,z),(.35,0,0))),s_of((SX,YT,z))))
# ---------- outlet block ----------
BLOCK=G('BLOCK',[box('bf',(SX-.17,YT+.05,BZ-.17),(SX+.17,YT+.083,BZ+.17),ALU,None,.012),box('bb',(SX-.085,YT-.17,BZ-.12),(SX+.085,YT+.055,BZ+.14),ALU,None,.015)]+[rod('sc',(SX+a,YT+.05,BZ+b),(SX+a,YT+.038,BZ+b),.018,STEEL,None,None,12) for a in (-.13,.13) for b in (-.13,.13)])
PLG=G('PLG',[rod('pg',(SX,YT+.07,BZ),(SX,YT+.12,BZ),.05,STEEL,None,None,6),rod('pg2',(SX,YT+.03,BZ),(SX,YT+.08,BZ),.036,STEEL,None,None,20)])
M5=G('M5',fit((SX,YT,BZ+.14),(0,0,1),True,.036))
DV=G('DV',[rod('d1',(SX,YT,BZ-.1),(SX,YT,BZ-.2),.03,BRASS),rod('d2',(SX,YT,BZ-.18),(SX,YT,BZ-.3),.042,BRASS,None,None,6),box('d3',(SX-.07,YT-.07,BZ-.26),(SX-.055,YT+.07,BZ-.22),BRASS,None,.005),rod('d4',(SX-.04,YT,BZ-.24),(SX-.07,YT,BZ-.24),.012,BRASS)])
CO=G('CO',[rod('hn',(SX,YT-.12,BZ),(SX,YT-.18,BZ),.036,BRASS),rod('hnh',(SX,YT-.17,BZ),(SX,YT-.235,BZ),.058,BRASS,None,None,6)])
NPL=G('NPL',[rod('np',(SX,YT-.18,BZ),(SX,SI-.04,BZ),.030,INOX)])
def blk(xf,y,z,n):
    tx=xf-.075
    b=[box('bf',(xf-.035,y-.17,z-.17),(xf-.002,y+.17,z+.17),ALU,None,.012),box('bb',(xf-.21,y-.085,z-.12),(xf-.03,y+.085,z+.14),ALU,None,.015)]+[rod('sc',(xf-.036,y+a,z+c_),(xf-.048,y+a,z+c_),.018,STEEL,None,None,12) for a in (-.13,.13) for c_ in (-.13,.13)]
    b+=fit((tx,y,z+.14),(0,0,1),True,.036)
    b+=[rod('d1',(xf-.12,y,z-.1),(xf-.12,y,z-.2),.03,BRASS),rod('d2',(xf-.12,y,z-.18),(xf-.12,y,z-.3),.042,BRASS,None,None,6),box('d3',(xf-.19,y-.07,z-.26),(xf-.175,y+.07,z-.22),BRASS,None,.005)]
    x0=xf-.19; b+=[rod('c0',(x0,y,z),(x0-.08,y,z),.06,BRASS,None,None,6),rod('c1',(x0-.08,y,z),(x0-.17,y,z),.045,STEEL,None,None,6),rod('c2',(x0-.17,y,z),(x0-.33,y,z),.052,STEEL,None,None,28,.006)]
    return G(n,b)
def tee(p,n):
    x,y,z=p; L=[rod('t0',(x,y,z-.12),(x,y,z+.12),.062,STEEL),rod('t1',(x,y,z),(x,y+.12,z),.062,STEEL)]
    for d in (-1,1): L+=[rod('tn',(x,y,z+d*.1),(x,y,z+d*.24),.08,STEEL,None,None,6,.006),rod('tr',(x,y,z+d*.24),(x,y,z+d*.26),.06,STEEL)]
    return G(n,L+[rod('tn',(x,y+.1,z),(x,y+.24,z),.08,STEEL,None,None,6,.006)])
T1=(8.62,YT,7.0); B1Y=-4.06; B1Z=4.75; TEE1=tee(T1,'TEE1'); BL1=blk(PX-.15,B1Y,B1Z,'BL1'); P1_=dense(fillet([(8.62,YT+.2,7.0),(8.70,B1Y,7.0),(PX-.225,B1Y,B1Z+.33)],.6,14)); L1=pipe('l1',P1_,TR,BLUE,None,8)
T2=(19.885,YT,6.3); B2Y=-8.0; B2Z=BZ; TEE2=tee(T2,'TEE2'); BL2=blk(FX-.04,B2Y,B2Z,'BL2'); P2_=dense(fillet([(19.885,YT+.2,6.3),(19.885,B2Y,6.3),(19.885,B2Y,B2Z+.33)],.6,14)); L2=pipe('l2',P2_,TR,BLUE,None,8)
for q_ in (L1,L2): q_.data.bevel_factor_mapping_end='SPLINE'; q_.data.bevel_factor_mapping_start='SPLINE'
CB=G('cb1',[torus('cl',(8.655,-7.0,7.0),.052,.012,BLKS,None,'Y')]+[torus('cl',(PX-.225,B1Y,5.7),.052,.012,BLKS,None,'Z')])
# ---------- hose door ----------
FRM=[box('fm',(Q0-.1,-.045,Z0-.1),(Q0,-.002,Z1+.1),LUM),box('fm',(Q1,-.045,Z0-.1),(Q1+.1,-.002,Z1+.1),LUM),box('fm',(Q0,-.045,Z0-.1),(Q1,-.002,Z0),LUM),box('fm',(Q0,-.045,Z1),(Q1,-.002,Z1+.1),LUM)]
FRM+=[box('ln',(Q0,-.002,Z0),(Q0+.05,.4,Z1),LUM),box('ln',(Q1-.05,-.002,Z0),(Q1,.4,Z1),LUM),box('ln',(Q0,-.002,Z0),(Q1,.4,Z0+.05),LUM),box('ln',(Q0,-.002,Z1-.05),(Q1,.4,Z1),LUM)]
for a,b,cc,d in ((Q0-.14,Q0,Z0-.14,Z1+.14),(Q1,Q1+.14,Z0-.14,Z1+.14),(Q0,Q1,Z0-.14,Z0),(Q0,Q1,Z1,Z1+.14)): FRM.append(box('tr',(a,.385,cc),(b,.44,d),WHITE,None,.008))
CVR=G('CVR',[box('cv',(Q0-.1,.45,Z0-.12),(Q1+.1,.49,Z1+.12),WHITE,None,.01),rod('cvh',(Q0-.1,.46,Z1+.13),(Q1+.1,.46,Z1+.13),.022,STEEL),box('cvk',(QM-.08,.49,Z0-.05),(QM+.08,.53,Z0-.02),STEEL,None,.006)],(QM,.46,Z1+.13))
PIL=[rod('pil',(QM,-.006,ZM),(QM,-.003,ZM),.022,SLOT),rod('pilo',(QM,.383,ZM),(QM,.386,ZM),.022,SLOT)]
CUTL=pipe('cutl',[V((a,-.008,b)) for a,b in ((Q0,Z0),(Q1,Z0),(Q1,Z1),(Q0,Z1),(Q0,Z0))],.012,RED)
STUDL=[box('sl',(a,-.012,.4),(b,-.004,8.2),mat('ghost'+str(a),(1,.75,.1),.5,emit=.6,alpha=.35),None) for a,b in ((19.02,19.12),(19.88,19.98))]
def drill(tip):
    t=V(tip); D=lambda x,y,z:t+V((x,y,z)); L=[rod('bit',t,D(0,-.32,0),.012,STEEL,None,None,12),rod('chk',D(0,-.32,0),D(0,-.5,0),.055,BLKS,None,.07,24),rod('dbd',D(0,-.5,0),D(0,-1.05,0),.11,YEL,None,None,32,.02),box('dgr',D(-.06,-1.0,-.62),D(.06,-.82,-.05),BLKS,None,.03),box('dbt',D(-.13,-1.12,-.85),D(.13,-.7,-.6),BLKS,None,.03)]
    return G('DRILL',L,tip)
DR=drill((QM,-.02,ZM))
# ---------- pull system ----------
hx=19.40; HZ=6.55; RC=V((17.2,-.75,8.52)); RR=.86
RBL=mat('rbl',(.01,.06,.30),.35,coat=.5)
SHZ=7.44
SHF=[box('sh1',(15.66,-2.06,SHZ),(18.62,-.12,SHZ+.12),LUM,None,grain=0),box('shl',(15.66,-.13,SHZ-.02),(18.62,-.0,SHZ+.30),LUM,None,grain=0)]+[box('shh',(x-.06,-2.19,SHZ-.04),(x+.24,-2.06,8.70),LUM,None,grain=2) for x in (15.74,18.36)]
_z=SHZ+.12
RST=[box('rf',(RC.x-.42,-1.05,_z),(RC.x+.42,-.32,_z+.04),BLKS,None,.01),box('ru',(RC.x-.22,-.40,_z),(RC.x+.22,-.35,RC.z+.05),BLKS,None,.01),rod('rh',(RC.x,-.40,RC.z),(RC.x,-.35,RC.z),.32,BLKS,None,None,48,.01)]
_a=V((RC.x+.98,-.375,RC.z-.27)); _d=(_a-V((RC.x,-.375,RC.z))).normalized(); _n=V((-_d.z,0,_d.x))
me_=bpy.data.meshes.new('arm'); _q=[V((RC.x,0,RC.z))+_n*.2,V((RC.x,0,RC.z))-_n*.2,V((_a.x,0,_a.z))-_n*.14,V((_a.x,0,_a.z))+_n*.14]; me_.from_pydata([(p.x,-.40,p.z) for p in _q]+[(p.x,-.35,p.z) for p in _q],[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]); RST.append(link('arm',me_,BLKS,None))
RST+=[box('ax',(_a.x-.05,-.95,_a.z-.16),(_a.x+.0,-.35,_a.z+.16),BLKS,None,.01),torus('axr',(_a.x+.03,RC.y,_a.z),.065,.035,BLKS,None,'X')]
for k in range(3): RST.append(rod('rb',(RC.x-.3+.3*k,-.98,_z+.03),(RC.x-.3+.3*k,-.98,_z+.075),.035,STEEL,None,None,6))
RST+=[rod('sw',(RC.x,-1.0,RC.z),(RC.x,-1.14,RC.z),.055,BRASS,None,None,20),rod('sw2',(RC.x,-1.12,RC.z),(RC.x,-1.18,RC.z),.07,STEEL,None,None,6)]
RDK=[]
for y in (-.47,-1.03):
    RDK.append(lathe('rd',[(.30,-.012),(.33,-.03),(.52,-.03),(.55,-.012),(RR-.04,-.012),(RR,-.028),(RR+.012,0),(RR,.028),(RR-.04,.012),(.55,.012),(.30,.012),(.30,-.012)],(RC.x,y,RC.z),RBL,None,72,'Y'))
    RDK.append(rod('rdi',(RC.x,y-.012,RC.z),(RC.x,y+.012,RC.z),.31,RBL,None,None,48))
    for k in range(6):
        a=2*math.pi*k/6; RDK.append(rod('rs',(RC.x+.62*math.cos(a),y,RC.z+.62*math.sin(a)),(RC.x+.74*math.cos(a),y,RC.z+.74*math.sin(a)),.022,SLOT,None,None,12))
RDK.append(rod('rdr',(RC.x,-1.03,RC.z),(RC.x,-.47,RC.z),.33,BLKS,None,None,48))
for k in range(7): RDK.append(torus('rc',(RC.x,-.96+.07*k,RC.z),.645,.040,YEL,None,'Y'))
for k in range(6): RDK.append(torus('rc',(RC.x,-.925+.07*k,RC.z),.58,.040,YEL,None,'Y'))
DISC=G('DISC',RDK,tuple(RC)); REEL=G('REEL',RST); DISC.parent=REEL; DISC.matrix_parent_inverse=Matrix()
# yellow hose: dryer -> coil -> hooks along the far wall -> corner -> up to the reel
YL=smooth([(SX,oy-.30,SZ),(SX,oy-.55,SZ-.05),(19.60,-12.65,4.75),(19.6,-13.0,4.72),(19.6,-13.38,4.95),(19.6,-13.52,5.35),(19.6,-13.35,5.8),(19.56,-12.9,6.2),(19.44,-12.4,6.5),(hx,-12.0,HZ+.03)]+[(hx,y,HZ+(.04 if k%2 else -.07)) for k,y in enumerate((-10.0,-8.0,-7.0,-6.0,-5.0,-4.0,-3.0,-2.2))]+[(hx,-1.6,HZ+.14),(19.38,-1.36,7.12),(19.25,-1.33,7.56),(18.8,-1.38,7.86),(18.2,-1.66,8.12),(17.6,-1.92,8.40),(17.32,-1.98,8.50),(RC.x,-1.90,RC.z),(RC.x,-1.74,RC.z)],8)
YF=pipe('yf',YL,.033,YEL,None,5); YF.data.bevel_factor_mapping_end='SPLINE'
YPL=G('YPL',hend((SX,oy-.05,SZ),(0,-1,0))); YPE=G('YPE',hend((RC.x,-1.49,RC.z),(0,-1,0))+[rod('rc1',(RC.x,-1.31,RC.z),(RC.x,-1.345,RC.z),.050,BRASS,None,None,32,.006),rod('rc2',(RC.x,-1.345,RC.z),(RC.x,-1.42,RC.z),.060,BRASS,None,None,32,.008),rod('rc3',(RC.x,-1.42,RC.z),(RC.x,-1.50,RC.z),.054,BRASS,None,None,6)])
RBU=G('RBU',[rod('rp1',(RC.x,-1.17,RC.z),(RC.x,-1.245,RC.z),.050,BRASS,None,None,6),rod('rp2',(RC.x,-1.24,RC.z),(RC.x,-1.36,RC.z),.026,BRASS),rod('rp3',(RC.x,-1.285,RC.z),(RC.x,-1.305,RC.z),.034,BRASS)])
COIL=[torus('co',(19.52+.055*k,-12.95,5.28),.55-.012*(k%2),.033,YEL,None,'X') for k in range(5)]+[rod('coh',(FX-.16,-12.95,5.79),(19.44,-12.95,5.79),.045,LUM,None,None,12)]
PUL=[]
for y in (-12.0,-8.0,-6.0,-4.0,-2.0):       # wood pegs on the studs of the far wall
    PUL+=[rod('hkp',(FX-.04,y,HZ-.075),(hx-.12,y,HZ-.04),.04,LUM,None,None,14),rod('hku',(hx-.09,y,HZ-.05),(hx-.09,y,HZ+.10),.03,LUM,None,None,12)]
RGD=G('RGD',[rod('rg',(QM-.27,-.05,ZM+d),(QM+.27,-.05,ZM+d),.05,WOODR:=mat('woodr',(.62,.42,.22),.35,coat=.3),None,None,24) for d in (-.25,.25)]+[rod('rg',(QM+d,-.05,ZM-.27),(QM+d,-.05,ZM+.27),.05,WOODR,None,None,24) for d in (-.25,.25)])   # rounded, sanded edge
def hoseP(out):
    P=[(RC.x+.3,RC.y,RC.z+.55),(RC.x+.62,RC.y,RC.z+.24),(_a.x-.12,RC.y,_a.z+.05),(_a.x+.03,RC.y,_a.z),(_a.x+.25,-.70,_a.z-.10),(18.75,-.55,7.86),(19.15,-.36,7.45),(19.42,-.22,7.14),(QM-.02,-.12,ZM+.01),(QM,.02,ZM-.02)]
    A=[V((QM,.10+.03*k,ZM-.03)) for k in range(8)]; B=[V(p) for p in ((QM,1.0,6.6),(19.5,2.0,5.0),(19.2,3.2,2.5),(18.7,4.6,.5),(18.0,6.0,-.12),(17.4,7.2,.7),(17.05,8.0,2.3),(16.95,8.35,3.05))]
    return [V(p) for p in P]+[a.lerp(b,out) for a,b in zip(A,B)]
YH=bpy.data.curves.new('yh','CURVE'); YH.dimensions='3D'; YH.bevel_depth=.040; YH.bevel_resolution=5; YH.use_fill_caps=True; _p=hoseP(0); _s=YH.splines.new('NURBS'); _s.points.add(len(_p)-1); _s.order_u=4; _s.use_endpoint_u=True; _s.resolution_u=6; YH.materials.append(YEL); YHO=bpy.data.objects.new('yh',YH); sc.collection.objects.link(YHO)
def set_hose(out):
    P=hoseP(out)
    for q,p in zip(YH.splines[0].points,P): q.co=(*p,1)
    GUN.location=P[-1]-GUN0
GRG=mat('ghg',(.15,.9,.3),.5,emit=.35,alpha=.30); GRR=mat('ghr',(1,.30,.08),.5,emit=.15,alpha=.75)
GDO=[box('gdo',(9.9,-7.4,6.99),(18.8,-.45,7.16),GRR,None)]; GZN=[box('gzn',(16.3,-1.6,7.44),(18.2,-.05,9.33),GRG,None)]
GUN0=V(hoseP(0)[-1])
def gunat(g):     # points along -x
    X=lambda x,y,z:(g.x-x,g.y+y,g.z+z)
    return [rod('g0',X(0,0,0),X(.12,0,.03),.042,BRASS,None,None,6),box('g1',X(.1,-.05,-.05),X(.24,.05,.55),ALU,None,.03),box('g2',X(.08,-.06,.5),X(.75,.06,.68),ALU,None,.03),rod('g3',X(.75,0,.59),X(.88,0,.59),.09,BRASS,None,.07),rod('g4',X(.5,0,.68),X(.5,0,.8),.05,ALU),rod('g5',X(.5,0,.8),X(.5,0,1.25),.17,WHITE,None,.19,40,.01),box('g6',X(.3,-.02,.1),X(.34,.02,.5),STEEL)]
GUN=G('GUN',gunat(GUN0))
# ---------- carport and booth, outside the garage door ----------
for x in (3.0,23.5): rod('cp',(x,15.0,-.35),(x,15.0,8.0),.17,LUM,'car',None,4)
rod('cp',(13.2,15.0,-.35),(13.2,15.0,8.0),.17,LUM,'car',None,4)
box('cb',(2.6,14.85,7.85),(24,15.1,8.3),LUM,'car'); box('cb2',(2.6,.44,8.5),(24,.6,8.95),LUM,'car')
for x in (3.0,6.4,9.8,13.2,16.6,20.0,23.4):
    d_=V((x,15.2,8.35))-V((x,.5,9.0)); rod('cr',(x,.5,9.0),(x,15.2,8.35),.17,LUM,'car',None,4)
o_=box('croof',(2.3,.3,0),(24.3,15.8,.06),mat('croofm',(.10,.115,.13),.45,.6,bump=.1),'car',grain=1); o_.matrix_world=Matrix.Translation((0,0,9.18))@Matrix.Rotation(math.radians(-2.45),4,'X')
box('dsh',(9.5,.42,.0),(18.9,.44,7.3),PLAST,'car'); 
for x in (9.45,18.95): box('dst',(x-.1,.40,0),(x+.1,.46,7.4),WHITE,'car')
BX0,BX1,BY0,BY1=11.5,19.0,5.0,13.6
for x in (BX0,BX1):
    for y in (BY0,BY1): box('bp',(x-.06,y-.06,-.3),(x+.06,y+.06,7.3),WHITE,'booth')
for z in (7.3,):
    for a,b in (((BX0,BY0),(BX1,BY0)),((BX0,BY1),(BX1,BY1)),((BX0,BY0),(BX0,BY1)),((BX1,BY0),(BX1,BY1))): box('bt',(a[0]-.06,a[1]-.06,z-.06),(b[0]+.06,b[1]+.06,z+.06),WHITE,'booth')
box('bs1',(BX0-.01,BY0,-.3),(BX0+.01,BY1,7.3),PLAST,'booth'); box('bs2',(BX0,BY1-.01,-.3),(BX1,BY1+.01,7.3),PLAST,'booth'); box('bfl',(BX0,BY0,-.3),(BX1,BY1,-.27),GRAY,'booth',grain=0)
for y in (7.4,10.6): 
    for d in (-.45,.45): rod('sh',(15.4+d,y,-.28),(15.4,y,2.6),.05,LUM,'booth',None,4)
box('sht',(15.25,6.8,2.6),(15.55,11.2,2.75),LUM,'booth'); box('pnl',(14.3,7.3,2.76),(17.1,10.6,2.86),mat('prt',(.25,.28,.3),.4,coat=.3),'booth',.02)
WD=bpy.data.materials.new('woods'); WD.use_nodes=True; n_=WD.node_tree.nodes; l_=WD.node_tree.links; ti=n_.new('ShaderNodeTexImage'); ti.image=bpy.data.images.load(H+'/tex/woods2.jpg'); em=n_.new('ShaderNodeEmission'); em.inputs[1].default_value=1.15; uvn=n_.new('ShaderNodeUVMap'); l_.new(uvn.outputs[0],ti.inputs[0]); l_.new(ti.outputs[0],em.inputs[0]); l_.new(em.outputs[0],n_['Material Output'].inputs['Surface'])
def drop(a,b,z0,z1,rep):
    me=bpy.data.meshes.new('wd'); me.from_pydata([(*a,z0),(*b,z0),(*b,z1),(*a,z1)],[],[(0,1,2,3)]); uv=me.uv_layers.new(name='UVMap')
    for li,c_ in enumerate(((0,0),(rep,0),(rep,1),(0,1))): uv.data[li].uv=c_
    return link('wd',me,WD,'woods')
drop((62,-95),(62,48),-1.5,38,1); drop((62,48),(-50,48),-1.5,38,.8); drop((-50,-95),(62,-95),-1.5,38,.8); drop((-50,48),(-50,-95),-1.5,38,1)
box('ground5',(-60,40,-.46),(80,60,-.31),LEAF,'ground',grain=0)
# ---------- joint bench (far away) ----------
O=V((0,60,0)); 
def P(x,y,z): return O+V((x,y,z))
box('jb0',P(-60,-12,-1.2),P(60,16,-1.0),BENCH,'jb'); box('jb1',P(-60,15.9,-1.2),P(60,16,40),BG,'jb')
# one unit = one tube diameter-ish: tube radius .5
def ring(n,x0,x1,ro,ri,m,seg=64,nseg=None): return lathe(n,[(ri,x0),(ro,x0),(ro,x1),(ri,x1),(ri,x0)],tuple(O),m,None,nseg or seg,'X')
JT=[ring('t1',-9,0,.5,.47,BLUE),ring('t2',-8.99,.004,.47,.455,ALUC),ring('t3',-8.98,.002,.455,.40,INNER)]; JTUBE=G('JTUBE',JT)
JCUT=[ring('c1',.03,2.6,.5,.47,BLUE),ring('c2',.02,2.59,.47,.455,ALUC),ring('c3',.025,2.58,.455,.40,INNER)]; JOFF=G('JOFF',JCUT)
CT=[box('ct1',P(-.35,-.35,.62),P(.45,.35,.95),RED,None,.08),box('ct2',P(-.02,-.3,.0),P(.03,.3,.65),STEEL),box('ct3',P(-.35,-.3,-.95),P(.45,.3,-.6),RED,None,.08),box('ct4',P(-.3,.52,-.9),P(.4,.8,.9),RED,None,.1),box('cth',P(-.25,.6,.7),P(.35,4.2,1.15),RED,None,.15),box('cth2',P(-.25,.6,-1.0),P(.35,3.9,-.62),RED,None,.12)]; CUT=G('CUT',CT)
BVE=G('BVE',[rod('bv',P(0,0,0),P(-.9,0,0),.385,ALU,None,.33,40),rod('bv2',P(0,0,0),P(.35,0,0),.62,ALU,None,None,48,.03),rod('bv3',P(.35,0,0),P(1.9,0,0),.5,BLKS,None,None,10,.05),box('bv4',P(1.0,-.08,.45),P(1.7,.08,.56),YEL)],tuple(O))
JNUT=G('JNUT',[lathe('jn',[(.53,-.55),(.86,-.55),(.86,.55),(.62,.55),(.62,-.1),(.53,-.25),(.53,-.55)],tuple(O),STEEL,None,6,'X')],tuple(O))
SPL=G('SPL',[lathe('sr',[(.505,-.14),(.6,-.14),(.6,.14),(.505,.14),(.505,-.14)],tuple(O),BRASS,None,64,'X'),box('srs',P(-.15,-.045,.49),P(.15,.045,.612),BG)],tuple(O))
JF=G('JF',[lathe('jf',[(.30,-1.1),(.375,-1.1),(.392,-1.0),(.392,-.85),(.37,-.84),(.37,-.76),(.392,-.75),(.392,-.6),(.37,-.59),(.37,-.51),(.392,-.5),(.392,0),(.6,0),(.6,.55),(.52,.56),(.52,.62)],tuple(O),STEEL,None,64,'X'),lathe('jf2',[(.52,.6),(.88,.6),(.88,1.05),(.55,1.05)],tuple(O),STEEL,None,6,'X'),lathe('jf3',[(.55,1.05),(.56,2.2),(.3,2.2),(.3,1.0)],tuple(O),STEEL,None,64,'X')]+[torus('or',P(x,0,0),.375,.028,BLKS,None,'X') for x in (-.8,-.55)]+[torus('th',P(1.2+.12*k,0,0),.555,.035,STEEL,None,'X') for k in range(8)],tuple(O))
MRK=G('MRK',[box('mk',P(-.35,-.765,-.05),P(.55,-.745,.05),RED)],tuple(O)); MRK2=G('MRK2',[box('mk2',P(.60,-.785,-.05),P(1.05,-.762,.05),RED)],tuple(O))
WR=G('WR',[box('w1',P(-.18,-.95,-.78),P(.18,-.75,.95),STEEL,None,.06),box('w2',P(-.18,.75,-.78),P(.18,.95,.95),STEEL,None,.06),box('w3',P(-.18,-.95,.76),P(.18,.95,1.35),STEEL,None,.12),box('w4',P(-.15,-.3,1.2),P(.15,.3,6),STEEL,None,.08)],tuple(O))
DROPS=[ball('dp',P(-.9+.17*k,-.41*math.cos(k),.41*math.sin(k*1.7)),.045,WATER) for k in range(6)]
JB=ALL['jb']+[o for e in (JTUBE,JOFF,CUT,BVE,JNUT,SPL,JF,MRK,MRK2,WR) for o in e.children]+DROPS
# tape on a pipe thread (s06 first sentence) uses the same bench
TAPE=[pipe('tp2',[P(1.15+.0045*k,.575*math.cos(2*math.pi*k/40),.575*math.sin(2*math.pi*k/40)) for k in range(200)],.05,WHITE,None,2)]
TAPE[0].data.bevel_factor_mapping_end='SPLINE'
# leak bubbles, water drops, soap brush
BUB=[]
for i,(q) in enumerate([(AX-.05,b1y-.05,AZ+.05),(AX-.07,r0+.01,AZ+.04),(LX-.06,LY-.1,LZ+.05)]):
    for k in range(6): BUB.append((ball('bb',(q[0]-.02*k%0.05,q[1]+.022*(k-2.5),q[2]+.015*math.sin(k*2)),.016+.006*(k%3),WATER),k))
BRU=G('BRU',[rod('bh',(AX-.12,b1y-.05,AZ+.12),(AX-.25,b1y-1.1,AZ+.62),.03,YEL,None,None,16),rod('bf',(AX-.12,b1y-.05,AZ+.12),(AX-.05,b1y-.02,AZ+.05),.045,WHITE,None,.05,16)])
by_=by; OILB=G('OILB',[rod('ob',(bx-.75,by-.35,6.45),(bx-.95,by-.35,7.05),.17,BLKS,None,None,32,.03),rod('on',(bx-.75,by-.35,6.45),(bx-.66,by-.35,6.25),.06,BLKS,None,.03)])
OILS=rod('os',(bx-.645,by-.35,6.25),(bx-.645,by-.35,5.8),.012,mat('oil',(.75,.45,.05),.1,coat=1)); OILC=rod('oc',(bx-.6,by-.35,5.72),(bx-.36,by-.3,5.7),.05,BLKS)
ARR=[pipe('rot',[V((bx+1.02,by+.68*math.cos(a),5.65+.68*math.sin(a))) for a in [math.radians(20+3.6*k) for k in range(36)]],.028,GREEN),rod('roth',(bx+1.02,by+.68*math.cos(math.radians(145)),5.65+.68*math.sin(math.radians(145))),(bx+1.02,by+.68*math.cos(math.radians(163))-.01,5.65+.68*math.sin(math.radians(163))),.075,GREEN,None,0)]; 
DROP=[ball('dd',(CX-.33,CY-.1,.24),.018,mat('wat',(.6,.8,1),.05),None,(1,1,1.6)) for _ in range(5)]; DROP2=[ball('dd2',(SX,YT,BZ-.33),.014,bpy.data.materials['wat'],None,(1,1,1.6)) for _ in range(4)]
# ---------- lights, camera, render ----------
def area(n,loc,look,size,power,col=(1,1,1)):
    l=bpy.data.lights.new(n,'AREA'); l.size=size; l.energy=power; l.color=col; o=bpy.data.objects.new(n,l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(V(look)-V(loc)).to_track_quat('-Z','Y').to_euler(); return o
Li=[area('l1',(3,-9,8.0),(6.5,-5,2),4,620,(1,.95,.88)),area('l2',(14.5,-15,7.6),(17,-9,4),5,560,(1,.95,.88)),area('l3',(1.0,-4,6),(7,-5,3),3,260,(.88,.94,1)),area('l4',(13,-4,6.8),(19,-11,6),3,240,(1,.96,.9)),area('l5',(12,-9,5.5),(13,-9,12),6,420,(1,.93,.84)),area('l6',(4,-9,5.5),(5,-9,12),5,260,(1,.93,.84))]
for l in Li[2:]: l.data.use_shadow=False
for l in Li[:2]: l.data.shadow_maximum_resolution=.02
JL=[area('j1',P(-4,-7,8),P(0,0,0),5,1300,(1,.96,.9)),area('j2',P(6,-4,5),P(0,0,0),3,480,(.8,.9,1)),area('j3',P(0,8,7),P(0,0,.5),4,700,(.9,.95,1))]
su=bpy.data.lights.new('sun','SUN'); su.energy=3.2; su.angle=.03; su.shadow_maximum_resolution=.02; su.color=(1,.93,.82); so=bpy.data.objects.new('sun',su); sc.collection.objects.link(so); so.rotation_euler=(math.radians(48),0,math.radians(118))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; WB=w.node_tree.nodes['Background']; nt=w.node_tree; N=nt.nodes; LK=nt.links
WB.inputs[1].default_value=.42; g_=N.new('ShaderNodeTexGradient'); tc=N.new('ShaderNodeTexCoord'); sp_=N.new('ShaderNodeSeparateXYZ'); rp_=N.new('ShaderNodeValToRGB'); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; mr.inputs[2].default_value=1
LK.new(tc.outputs['Generated'],sp_.inputs[0]); LK.new(sp_.outputs[2],mr.inputs[0]); LK.new(mr.outputs[0],rp_.inputs[0]); cr=rp_.color_ramp; cr.elements[0].position=.0; cr.elements[0].color=(.10,.085,.07,1); cr.elements[1].position=1; cr.elements[1].color=(.55,.47,.36,1)
for p_,c_ in ((.44,(.16,.13,.10,1)),(.52,(.75,.70,.62,1)),(.60,(.30,.25,.19,1)),(.74,(.24,.20,.15,1)),(.80,(1.5,1.4,1.25,1)),(.88,(1.4,1.3,1.15,1)),(.92,(.4,.34,.26,1))): e_=cr.elements.new(p_); e_.color=c_
LP=N.new('ShaderNodeLightPath'); B2=N.new('ShaderNodeBackground'); B2.inputs[0].default_value=(.50,.66,.90,1); B2.inputs[1].default_value=1.0; MX=N.new('ShaderNodeMixShader'); LK.new(rp_.outputs[0],WB.inputs[0]); LK.new(LP.outputs['Is Camera Ray'],MX.inputs[0]); LK.new(WB.outputs[0],MX.inputs[1]); LK.new(B2.outputs[0],MX.inputs[2]); LK.new(MX.outputs[0],N['World Output'].inputs['Surface'])
cam=bpy.data.cameras.new('cam'); co=bpy.data.objects.new('cam',cam); sc.collection.objects.link(co); sc.camera=co; cam.clip_start=.05; cam.clip_end=300
r=sc.render; r.engine='BLENDER_EEVEE' if 'BLENDER_EEVEE' in [e.identifier for e in type(r).bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'
r.resolution_x=1920; r.resolution_y=1080; r.fps=FPS; r.resolution_percentage=int(os.environ.get('PCT','100')); sc.eevee.taa_render_samples=int(os.environ.get('SAMP','16')); sc.eevee.use_raytracing=os.environ.get('RT','0')=='1'; sc.eevee.shadow_pool_size=os.environ.get('POOL','256')
try: sc.eevee.use_fast_gi=True
except Exception: pass
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.2; r.image_settings.file_format='JPEG'; r.image_settings.quality=94
# ---------- story ----------
def ss(t,a,b): 
    x=max(0,min(1,(t-a)/max(1e-6,b-a))); return x*x*(3-2*x)
exec(open(H+'/story.py').read())
def allobjs(x):
    if isinstance(x,(list,tuple)): return [o for y in x for o in allobjs(y)]
    if isinstance(x,str): return ALL[x]
    if x.type=='EMPTY': return [x]+[o for c_ in x.children for o in allobjs(c_)]
    return [x]
def setvis(x,on):
    on=bool(on)
    for o in allobjs(x): WANT[o]=not on
WANT={}; HAVE={}
def flush():
    for o,h in WANT.items():
        if HAVE.get(o)!=h: o.hide_render=h; HAVE[o]=h
_AO={}
def allobjs_c(k): 
    if k not in _AO: _AO[k]=allobjs(k)
    return _AO[k]
class Memo:      # remembers the last value written
    d={}
def put(o,attr,v,idx=None):
    k=(o.as_pointer(),attr)
    if Memo.d.get(k)!=v: setattr(o,attr,v); Memo.d[k]=v
def putc(o,attr,ax,v):
    k=(o.as_pointer(),attr,ax)
    if Memo.d.get(k)!=v: setattr(getattr(o,attr),ax,v); Memo.d[k]=v
def putm(o,M):
    k=(o.as_pointer(),'m'); v=tuple(round(x,6) for r_ in M for x in r_)
    if Memo.d.get(k)!=v: o.matrix_world=M; Memo.d[k]=v
def apply(t,camonly=False):
    s=[q for q in SHOTS if q['t']<=t+1e-6][-1]; i=SHOTS.index(s); t1=SHOTS[i+1]['t'] if i+1<len(SHOTS) else T('s17',end=True)
    k=(t-s['t'])/max(.01,t1-s['t']); k=k*.55+.45*(k*k*(3-2*k)); p=V(s['p0']).lerp(V(s['p1']),k); g=V(s['g0']).lerp(V(s['g1']),k)
    co.location=p; co.rotation_euler=(g-p).to_track_quat('-Z','Y').to_euler(); cam.lens=s['lens']
    if camonly: co.matrix_world=Matrix.Translation(p)@(g-p).to_track_quat('-Z','Y').to_matrix().to_4x4(); return
    bench=s.get('bench',False); hid=set(s.get('hide',()))
    for g_ in ALL: 
        if g_!='jb': setvis(g_,not bench and g_ not in hid)
    for o in JB: WANT[o]=not bench
    for l in Li: WANT[l]=bench
    for l in JL: WANT[l]=not bench
    WANT[so]=bench; put(WB.inputs[1],'default_value',1.0 if s.get('out') else .42)
    state(t,bench,s); flush()
    if args[0]!='anim': bpy.context.view_layer.update()
if args[0]=='still':
    for a in args[2:]:
        t=float(a); apply(t); r.filepath=f'{args[1]}/t{t:07.2f}.jpg'; q=time.time(); bpy.ops.render.render(write_still=True); print('TIME',a,round(time.time()-q,2),flush=True)
elif args[0]=='anim':     # one pass, frames named by number, finished ones are skipped
    a,b=int(args[2]),int(args[3]); os.makedirs(args[1],exist_ok=True)
    def need(f): 
        p=f'{args[1]}/{f:05d}.jpg'; return not (os.path.exists(p) and os.path.getsize(p)>20000) and not any(x<=f/FPS<y for x,y in PHOTO)
    q0=time.time(); n=[0]; tp=[0]
    def pre(sc_,*k): 
        z0=time.time(); apply(sc_.frame_current/FPS); n[0]+=1; tp[0]+=time.time()-z0
        if n[0]%60==0: print('N',n[0],round((time.time()-q0)/n[0],3),'py',round(tp[0]/n[0],3),flush=True)
    bpy.app.handlers.frame_change_pre.append(pre); f=a; r.filepath=args[1]+'/#####'
    while f<b:
        while f<b and not need(f): f+=1
        g=f
        while g<b and need(g): g+=1
        if g>f: sc.frame_start=f; sc.frame_end=g-1; bpy.ops.render.render(animation=True); f=g
    print('SPEED',round((time.time()-q0)/max(1,n[0]),3))
elif args[0]=='track':
    D=[]
    for L in LABELS:
        rows=[]; f=int(L['a']*FPS)
        while f<L['b']*FPS: apply(f/FPS,True); c_=world_to_camera_view(sc,co,V(L['p'])); rows.append([round(c_.x,4),round(1-c_.y,4),round(c_.z,2)]); f+=1
        D.append(dict(a=L['a'],b=L['b'],text=L['text'],off=L.get('off',(.08,-.08)),col=L.get('col','y'),f0=int(L['a']*FPS),xy=rows))
    json.dump(dict(labels=D,photo=PHOTO,fps=FPS,titles=TITLES),open(args[1],'w'))
print('DONE',flush=True)
