# blender -b --factory-startup -P export3d.py -- OUT_FOLDER
# Takes the finished shop out of scene.py and writes shop.glb (every part named, for tapping) and shop.json (the path the air takes).
import sys,os,json,bpy,math
H=os.path.dirname(os.path.abspath(__file__)); OUT=sys.argv[sys.argv.index('--')+1]; sys.argv[sys.argv.index('--')+1:]=['still',OUT]
src=open(H+'/scene.py',encoding='utf8').read(); src=src[:src.index("if args[0]=='still':")]
__file__=H+'/scene.py'; exec(compile(src,'scene.py','exec'))
t=T('s17',3)+2.2; state(t,False,dict()); 
for g in ALL: setvis(g,g not in ('jb','woods','ground'))
for o in JB: WANT[o]=True
flush(); bpy.context.view_layer.update()
NAME={}
def put_(n,*xs):
    for x in xs:
        for o in allobjs(x): NAME[o]=n
put_('compressor',COMP,SKID,PADS,OILC); put_('tankvalve',[o for o in ALL['comp'] if o.name.split('.')[0] in ('tv','tvs','tvn','red','tvh')])
put_('nipple',nip); put_('regulator',REG); put_('gauge',GAU,ND2); put_('plug',PL4); put_('bushing',BU1); put_('hose6',HOSE,HE1,HE2); put_('coupling',BU2,CPL,M3)
put_('blueline',LINE,[g for g,s in CL]); put_('tooloutlet',TEE1,L1,BL1,CB); put_('block',BLOCK,PLG,M5,DV,CO,NPL)
put_('w80',Us[0]); put_('fm86',Us[1]); put_('lm86',Us[2],IN3); put_('mount',br,BRD,STO); put_('adapter',CO2)
put_('yellowhose',YF,YPL,COIL,PUL); put_('quickconnect',RBU,YPE); put_('reel',REEL,SHF); put_('hosedoor',FRM,CVR,RGD); put_('reelhose',YHO); put_('gun',GUN); put_('booth','booth')
for g,n in dict(floor='s_floor',gable='s_gable',far='s_far',w0='s_side',back='s_back',roof='s_roof',joist='s_roof',jmain='s_joist',part='s_studs',part2='s_studs',track='s_track',tires='s_roof',wires='s_roof',clut='s_clutter',chest='s_clutter',car='s_carport').items(): put_(n,g)
dg=bpy.context.evaluated_depsgraph_get(); B={}; left=set()
for o in list(bpy.data.objects):
    if o.type not in ('MESH','CURVE','FONT') or WANT.get(o,o.hide_render): continue
    n=NAME.get(o) or ('compressor' if o.name.startswith('lbl') else None)
    if not n: left.add(o.name.split('.')[0]); continue
    e=o.evaluated_get(dg); me=e.to_mesh(); M=e.matrix_world.copy(); me.calc_loop_triangles(); m=me.materials[0].original if me.materials else None; mp=[q for q in m.node_tree.nodes if q.type=='MAPPING'] if m else []
    k=(n,m.name); b=B.setdefault(k,dict(v=[],n=[],uv=[],f=[],m=m,tex=bool(mp),idx={}))
    s=mp[0].inputs['Scale'].default_value if mp else None; uv=me.uv_layers.active.data if mp and me.uv_layers.active else None; NM=M.to_3x3().inverted_safe().transposed(); flip=M.determinant()<0; cn=me.corner_normals
    for tr in me.loop_triangles:
        q=[]
        for li in tr.loops:
            c=M@me.vertices[me.loops[li].vertex_index].co; nn=(NM@V(cn[li].vector)).normalized(); u=(uv[li].uv[0]*s[0],uv[li].uv[1]*s[1]) if uv else (0,0)
            key=tuple(round(x,4) for x in c)+tuple(round(x,2) for x in nn)+((round(u[0],3),round(u[1],3)) if mp else ()); i=b['idx'].get(key)
            if i is None: i=b['idx'][key]=len(b['v']); b['v'].append(tuple(c)); b['n'].append(tuple(nn)); b['uv'].append(u)
            q.append(i)
        if len(set(q))==3: b['f'].append(tuple(q[::-1] if flip else q))
    e.to_mesh_clear()
print('LEFT OUT',sorted(left))
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
new={}; tot=0
for (n,mn),b in B.items():
    if mn not in new:
        p=b['m'].node_tree.nodes['Principled BSDF'].inputs; q=bpy.data.materials.new('x'); q.use_nodes=True; z=q.node_tree.nodes['Principled BSDF'].inputs
        for a in ('Base Color','Roughness','Metallic','Alpha','Coat Weight'): z[a].default_value=p[a].default_value
        b['m'].name='old_'+mn; q.name=mn; new[mn]=q
    me=bpy.data.meshes.new(n+'__'+mn); me.from_pydata(b['v'],[],b['f']); me.normals_split_custom_set_from_vertices(b['n']); tot+=len(b['f'])
    if b['tex']:
        l=me.uv_layers.new(name='UVMap').data
        for li,lp in enumerate(me.loops): l[li].uv=b['uv'][lp.vertex_index]
    me.materials.append(new[mn]); o=bpy.data.objects.new(n+'__'+mn,me); bpy.context.scene.collection.objects.link(o)
print('N meshes',len(B),'triangles',tot)
os.makedirs(OUT,exist_ok=True)
bpy.ops.export_scene.gltf(filepath=OUT+'/shop_raw.glb',export_format='GLB',export_yup=True,export_apply=False,export_animations=False,export_cameras=False,export_lights=False)
th=lambda p:[round(p[0],3),round(p[2],3),round(-p[1],3)]
RP=hoseP(1)
PATH=dict(tank=[th(p) for p in [(AX,ty+.3,AZ),(AX,YV,AZ),(AX,b1y-.05,AZ)]],hose=[th(p) for p in HP],line=[th(p) for p in TUBE],block=[th(p) for p in [(SX,YT,BZ+.33),(SX,YT,BZ),(SX,SI-.04,SZ)]],
 filters=[th(p) for y in (SI-.25,SI-.75,SI-1.25) for p in ((SX,y+.2,SZ),(SX,y+.10,SZ-.45),(SX,y-.10,SZ-.45),(SX,y-.2,SZ))],yellow=[th(p) for p in YL],reel=[th((RC.x,-1.2,RC.z)),th((RC.x,-.75,RC.z)),th((RC.x+.3,-.75,RC.z+.55))],out=[th(p) for p in RP])
json.dump(PATH,open(OUT+'/shop.json','w')); print('DONE',os.path.getsize(OUT+'/shop_raw.glb'))
