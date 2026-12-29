# Builds the Torvet scene in Blender (bpy) from scene.json and saves torvet.blend
import bpy, bmesh, json, math, random, os, sys
from mathutils import Vector
HERE=os.path.dirname(os.path.abspath(__file__))
S=json.load(open(os.path.join(HERE,'scene.json')))
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
random.seed(7)

def img(name, colorspace='sRGB'):
    if not os.path.exists(os.path.join(HERE,name)): return bpy.data.images.new(name,8,8,alpha=True)   # the web page gets its textures from materialer/; only the geometry is exported
    i=bpy.data.images.load(os.path.join(HERE,name)); i.colorspace_settings.name=colorspace; i.pack(); return i

def new_mat(name):
    m=bpy.data.materials.new(name); m.use_nodes=True
    nt=m.node_tree; b=nt.nodes['Principled BSDF']
    return m,nt,b
def N(nt,t,**kw):
    n=nt.nodes.new(t)
    for k,v in kw.items(): setattr(n,k,v)
    return n
def math_(nt,op,a,b=None,clamp=False):
    n=N(nt,'ShaderNodeMath',operation=op,use_clamp=clamp)
    for i,v in enumerate((a,b)):
        if v is None: continue
        if isinstance(v,(int,float)): n.inputs[i].default_value=v
        else: nt.links.new(v,n.inputs[i])
    return n.outputs[0]
def mixc(nt,fac,a,b):
    n=N(nt,'ShaderNodeMix',data_type='RGBA')
    for sock,v in ((n.inputs['Factor'],fac),(n.inputs['A'],a),(n.inputs['B'],b)):
        if hasattr(v,'is_output'): nt.links.new(v,sock)
        elif isinstance(v,(int,float)): sock.default_value=v
        else: sock.default_value=(*v,1)
    return n.outputs['Result']
def mixf(nt,fac,a,b):
    n=N(nt,'ShaderNodeMix',data_type='FLOAT')
    for sock,v in ((n.inputs['Factor'],fac),(n.inputs['A'],a),(n.inputs['B'],b)):
        if hasattr(v,'is_output'): nt.links.new(v,sock)
        else: sock.default_value=v
    return n.outputs['Result']

# ------------------------------------------------------------------ ground (wet paving + puddles)
SIZE=S['size']
gm,nt,b=new_mat('VaadBelaegning')
tc=N(nt,'ShaderNodeTexCoord')
P=tc.outputs['Object']
# mask image uv
mp=N(nt,'ShaderNodeMapping'); mp.inputs['Location'].default_value=(0.5,0.5,0); mp.inputs['Scale'].default_value=(1/SIZE,1/SIZE,1)
nt.links.new(P,mp.inputs['Vector'])
mask=N(nt,'ShaderNodeTexImage',image=img('tex_ground_mask.png','Non-Color'),extension='EXTEND'); nt.links.new(mp.outputs[0],mask.inputs[0])
sep=N(nt,'ShaderNodeSeparateColor'); nt.links.new(mask.outputs['Color'],sep.inputs[0])
asph=sep.outputs[0]; sett=sep.outputs[1]
def brick(w,h,mortar,c1,c2,cm):
    n=N(nt,'ShaderNodeTexBrick'); nt.links.new(P,n.inputs['Vector'])
    n.inputs['Scale'].default_value=1; n.inputs['Brick Width'].default_value=w; n.inputs['Row Height'].default_value=h
    n.inputs['Mortar Size'].default_value=mortar; n.inputs['Mortar Smooth'].default_value=0.3
    n.inputs['Color1'].default_value=(*c1,1); n.inputs['Color2'].default_value=(*c2,1); n.inputs['Mortar'].default_value=(*cm,1)
    return n
flis=brick(0.30,0.15,0.007,(0.20,0.19,0.18),(0.26,0.24,0.22),(0.07,0.07,0.07))
bro=brick(0.13,0.11,0.012,(0.16,0.15,0.15),(0.24,0.21,0.19),(0.05,0.05,0.05))
grain=N(nt,'ShaderNodeTexNoise'); nt.links.new(P,grain.inputs['Vector']); grain.inputs['Scale'].default_value=60; grain.inputs['Detail'].default_value=2
pave_col=mixc(nt,sett,flis.outputs['Color'],bro.outputs['Color'])
pave_h=mixf(nt,sett,math_(nt,'SUBTRACT',1,flis.outputs['Fac']),math_(nt,'SUBTRACT',1,bro.outputs['Fac']))
asph_col=mixc(nt,grain.outputs['Fac'],(0.035,0.035,0.038),(0.075,0.075,0.08))
col=mixc(nt,asph,pave_col,asph_col)
height=mixf(nt,asph,pave_h,math_(nt,'MULTIPLY',grain.outputs['Fac'],0.35))
# puddles
pn=N(nt,'ShaderNodeTexNoise'); nt.links.new(P,pn.inputs['Vector']); pn.inputs['Scale'].default_value=0.11; pn.inputs['Detail'].default_value=3.5; pn.inputs['Roughness'].default_value=0.55
ramp=N(nt,'ShaderNodeValToRGB'); nt.links.new(pn.outputs['Fac'],ramp.inputs[0])
ramp.color_ramp.elements[0].position=0.552; ramp.color_ramp.elements[1].position=0.575
pud=ramp.outputs['Color']
damp=N(nt,'ShaderNodeTexNoise'); nt.links.new(P,damp.inputs['Vector']); damp.inputs['Scale'].default_value=0.6; damp.inputs['Detail'].default_value=4
dry_rough=math_(nt,'ADD',math_(nt,'MULTIPLY',damp.outputs['Fac'],0.30),0.16)   # wet stone 0.16–0.46
col=mixc(nt,pud,col,(0.012,0.013,0.015))
nt.links.new(col,b.inputs['Base Color'])
nt.links.new(mixf(nt,pud,dry_rough,0.004),b.inputs['Roughness'])
b.inputs['IOR'].default_value=1.40
bump=N(nt,'ShaderNodeBump'); bump.inputs['Strength'].default_value=0.9; bump.inputs['Distance'].default_value=0.006
nt.links.new(math_(nt,'MULTIPLY',height,math_(nt,'SUBTRACT',1,pud)),bump.inputs['Height']); nt.links.new(bump.outputs[0],b.inputs['Normal'])
me=bpy.data.meshes.new('Jord'); h=SIZE/2+400
me.from_pydata([(-h,-h,0),(h,-h,0),(h,h,0),(-h,h,0)],[],[(0,1,2,3)]); me.materials.append(gm)
bpy.context.collection.objects.link(bpy.data.objects.new('Jord',me))

# ------------------------------------------------------------------ building materials
def make_facade(st):
    wm,nt,b=new_mat(['FacadePudset','FacadeMursten','FacadeBindingsvaerk','FacadeModerne'][st])
    uv=N(nt,'ShaderNodeUVMap',uv_map='UVMap'); su=N(nt,'ShaderNodeSeparateXYZ'); nt.links.new(uv.outputs[0],su.inputs[0])
    u,v=su.outputs[0],su.outputs[1]
    isg=math_(nt,'LESS_THAN',v,1.0)
    cu=N(nt,'ShaderNodeCombineXYZ'); nt.links.new(u,cu.inputs[0]); nt.links.new(math_(nt,'SUBTRACT',v,1.0),cu.inputs[1])
    cg=N(nt,'ShaderNodeCombineXYZ'); nt.links.new(math_(nt,'MULTIPLY',u,0.25),cg.inputs[0]); nt.links.new(v,cg.inputs[1])
    def tex(name,vec,cs='sRGB'):
        n=N(nt,'ShaderNodeTexImage',image=IM(name,cs)); nt.links.new(vec,n.inputs[0]); return n
    tu=tex(f'tex_upper_{st}.png',cu.outputs[0]); tug=tex('tex_upper_glass_3.png' if st==3 else 'tex_upper_glass.png',cu.outputs[0],'Non-Color')
    tr=tex(f'tex_ground_res_{st}.png',cg.outputs[0]); trg=tex('tex_ground_res_glass_3.png' if st==3 else 'tex_ground_res_glass.png',cg.outputs[0],'Non-Color')
    ts=tex('tex_ground_shop.png',cg.outputs[0]); tsg=tex('tex_ground_shop_glass.png',cg.outputs[0],'Non-Color')
    tint=N(nt,'ShaderNodeVertexColor',layer_name='tint'); shop=math_(nt,'GREATER_THAN',tint.outputs['Alpha'],0.05)
    gcol=mixc(nt,shop,tr.outputs['Color'],ts.outputs['Color']); galpha=mixf(nt,shop,tr.outputs['Alpha'],ts.outputs['Alpha'])
    gglass=mixf(nt,shop,trg.outputs['Color'],tsg.outputs['Color'])
    dcol=mixc(nt,isg,tu.outputs['Color'],gcol); dalpha=mixf(nt,isg,tu.outputs['Alpha'],galpha)
    glass=mixf(nt,isg,tug.outputs['Color'],gglass)
    nt.links.new(mixc(nt,dalpha,tint.outputs['Color'],dcol),b.inputs['Base Color'])
    nt.links.new(mixf(nt,glass,0.6,0.03),b.inputs['Roughness'])
    emit=math_(nt,'MULTIPLY',math_(nt,'MULTIPLY',tsg.outputs['Color'],isg),shop)
    nt.links.new(ts.outputs['Color'],b.inputs['Emission Color']); nt.links.new(math_(nt,'MULTIPLY',emit,2.0),b.inputs['Emission Strength'])
    return wm
_imc={}
def IM(name,cs):
    if name not in _imc: _imc[name]=img(name,cs)
    return _imc[name]
FAC=[make_facade(k) for k in range(4)]

def roofmat(name,c):
    m,nt,b=new_mat(name)
    w=N(nt,'ShaderNodeTexWave'); w.inputs['Scale'].default_value=4.0; w.inputs['Distortion'].default_value=0.4
    tcn=N(nt,'ShaderNodeTexCoord'); nt.links.new(tcn.outputs['Object'],w.inputs['Vector'])
    nt.links.new(mixc(nt,w.outputs['Fac'],tuple(x*0.7 for x in c),c),b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=0.42
    return m
rm=roofmat('TagTegl',(0.36,0.075,0.04)); rd=roofmat('TagSkifer',(0.07,0.075,0.085))
plain,nt,b=new_mat('Sten'); b.inputs['Base Color'].default_value=(0.42,0.40,0.37,1); b.inputs['Roughness'].default_value=0.35

# ------------------------------------------------------------------ buildings
from shapely.geometry import Polygon as _Pg, Point as _Pt
from shapely.ops import unary_union as _uu
from shapely.prepared import prep as _prep
_allb=_prep(_uu([_Pg(B['ring']).buffer(0) for B in S['buildings']]).buffer(-0.05))
def _inside(p): return _allb.contains(_Pt(p.x,p.y))
_flips=[0,0]
bm=bmesh.new(); uvl=bm.loops.layers.uv.new('UVMap'); cl=bm.loops.layers.color.new('tint')
BAY=2.6; G=3.4; F=2.9
for B in S['buildings']:
    ring=B['ring']; H=B['H']; n=len(ring); t=(*B['tint'],1); sty=B.get('style',0); shopf=B.get('shop',[False]*n); shopk=B.get('shopk',[1]*n)
    _own=_Pg(ring).buffer(0)
    plainwall=B['kind'] in('tower','church','box')
    if B['kind']=='tower': t=(*B['tint'],1)
    if B['kind']=='church': t=(0.55,0.21,0.13,1)
    off=random.randint(0,3)
    levels=[0,min(G,H)]+([H] if H>G else [])
    vv=lambda z: z/G if z<=G else 1+(z-G)/F
    rings_v=[[bm.verts.new((x,y,z)) for x,y in ring] for z in levels]
    for i in range(n):
        j=(i+1)%n; L=math.dist(ring[i],ring[j])
        nb=0 if (L<1.7 or plainwall or (B.get('blank') or [False]*n)[i]) else max(1,round(L/BAY))
        u0,u1=(0.03,0.03) if nb==0 else (off,off+nb)
        sg=(B.get('seg') or [None]*n)[i]; si,ti=(sg[0],(*sg[1],1)) if sg else (sty,t)
        zones=[(0.0,1.0,shopk[i])]
        zl=(B.get('zones') or [None]*n)[i]
        if shopf[i] and nb>0:
            u0,u1=0,nb                                   # align the 4-bay shop-front tile with the start of the wall
            if zl: zones=[tuple(z) for z in zl]
        for k in range(len(levels)-1):
            z0,z1=levels[k],levels[k+1]
            va,vb=vv(z0),vv(z1)
            if plainwall and (k==1 or B['kind']=='church'): va=vb=1.05
            if k==0: vb=min(vb,0.999)
            parts=zones if k==0 else [(0.0,1.0,shopk[i])]
            for (f0,f1,kk) in parts:
                P0=(ring[i][0]+(ring[j][0]-ring[i][0])*f0, ring[i][1]+(ring[j][1]-ring[i][1])*f0); P1=(ring[i][0]+(ring[j][0]-ring[i][0])*f1, ring[i][1]+(ring[j][1]-ring[i][1])*f1)
                if len(parts)==1: vs=(rings_v[k][i],rings_v[k][j],rings_v[k+1][j],rings_v[k+1][i])
                else: vs=(bm.verts.new((*P0,z0)),bm.verts.new((*P1,z0)),bm.verts.new((*P1,z1)),bm.verts.new((*P0,z1)))
                try: f=bm.faces.new(vs)
                except ValueError: continue
                ua,ub=u0+(u1-u0)*f0,u0+(u1-u0)*f1
                for lp,(uu,w) in zip(f.loops,((ua,va),(ub,va),(ub,vb),(ua,vb))): lp[uvl].uv=(uu,w); lp[cl]=(ti[0],ti[1],ti[2],(kk+1)/32 if shopf[i] else 0.0)
                f.material_index=si
                f.normal_update(); _c=f.calc_center_median()+f.normal*0.3
                if _own.contains(_Pt(_c.x,_c.y)): f.normal_flip(); _flips[0]+=1
    if B.get('roofparts'):                       # surveyed house: saddle roof with the ridge along the street, plus gable walls
        mi=5 if B['dark_roof'] else 4; cxy=_own.centroid
        for part in B['roofparts']:
            try: f=bm.faces.new([bm.verts.new(q) for q in part])
            except ValueError: continue
            f.material_index=mi; f.normal_update()
            if f.normal.z<0: f.normal_flip()
        for gq in B['gables']:
            pts=[q for k,q in enumerate(gq) if k<2 or q[2]>gq[k-2 if k==2 else 0][2]+0.02 or True]
            pts=[gq[0],gq[1]]+([gq[2]] if gq[2][2]>gq[1][2]+0.02 else [])+([gq[3]] if gq[3][2]>gq[0][2]+0.02 else [])
            if len(pts)<3: continue
            try: f=bm.faces.new([bm.verts.new(q) for q in pts])
            except ValueError: continue
            f.material_index=sty; f.normal_update()
            for lp in f.loops: lp[uvl].uv=(0.03,1.05); lp[cl]=(t[0],t[1],t[2],0.0)
            c=f.calc_center_median()
            if (c.x-cxy.x)*f.normal.x+(c.y-cxy.y)*f.normal.y<0: f.normal_flip()
        for fc in (B.get('faces') or []):            # hand-built details: gables, tower, spire, windows, doors
            try: f=bm.faces.new([bm.verts.new(q) for q in fc['p']])
            except ValueError: continue
            f.material_index={'wall':sty,'glass':5,'dark':5,'roof':4}[fc['m']]; f.normal_update(); col=fc.get('col') or (t[0],t[1],t[2])
            for lp in f.loops: lp[uvl].uv=(0.03,1.05); lp[cl]=(col[0],col[1],col[2],0.0)
            o=fc['out']
            if f.normal.x*o[0]+f.normal.y*o[1]+f.normal.z*o[2]<0: f.normal_flip()
        continue
    try: cap=bm.faces.new(rings_v[-1])
    except ValueError: continue
    tt=max(0.4,B['roof_t']); rise=tt*(1.6 if B['kind'] in('tower','church') else 0.95)
    if B['kind']=='box' or B.get('flat'): rise=0.35; tt=0.5
    mi=5 if (B['dark_roof'] or B['kind'] in('box',)) else 4
    r=bmesh.ops.inset_region(bm,faces=[cap],thickness=tt,depth=0,use_even_offset=False,use_boundary=True)
    for vtx in cap.verts: vtx.co.z+=rise
    for f in r['faces']+[cap]: f.material_index=mi
    for f in r['faces']+[cap]:
        f.normal_update()
        if f.normal.z<-1e-4: f.normal_flip(); _flips[1]+=1
# wall quads follow the counter-clockwise footprint, so their normals already point outwards (recalculating flips the separate per-shop quads)
print('flipped walls/roofs:',_flips)
bm.normal_update()
_bad=sum(1 for f in bm.faces if abs(f.normal.z)<0.3 and f.calc_area()>0.5 and _inside(f.calc_center_median()+f.normal*0.4))
print('wall faces facing inwards:',_bad,'of',sum(1 for f in bm.faces if abs(f.normal.z)<0.3))
me=bpy.data.meshes.new('Bygninger'); bm.to_mesh(me); bm.free()
for m in (*FAC,rm,rd): me.materials.append(m)
bob=bpy.data.objects.new('Bygninger',me); bpy.context.collection.objects.link(bob)
print('roof z max',max(v.co.z for v in me.vertices))

# ------------------------------------------------------------------ fountain (Bjørnebrønden) – simple stand-in
for ring in S['fountain']:
    cx=sum(p[0] for p in ring)/len(ring); cy=sum(p[1] for p in ring)/len(ring); rad=max(math.dist(p,(cx,cy)) for p in ring)
    bpy.ops.mesh.primitive_cylinder_add(radius=rad,depth=0.7,location=(cx,cy,0.35),vertices=24); bpy.context.object.data.materials.append(plain)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.45,depth=3.2,location=(cx,cy,1.6),vertices=12); bpy.context.object.data.materials.append(plain)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.7,location=(cx,cy,3.5)); bpy.context.object.data.materials.append(plain)
    wat,nt,b=new_mat('Vand'); b.inputs['Base Color'].default_value=(0.02,0.03,0.035,1); b.inputs['Roughness'].default_value=0.01
    bpy.ops.mesh.primitive_circle_add(radius=rad-0.25,fill_type='NGON',location=(cx,cy,0.62),vertices=24); bpy.context.object.data.materials.append(wat)

# ------------------------------------------------------------------ trees
bark,nt,b=new_mat('Bark'); b.inputs['Base Color'].default_value=(0.06,0.045,0.035,1); b.inputs['Roughness'].default_value=0.6
leaf,nt,b=new_mat('Loev'); b.inputs['Roughness'].default_value=0.45
ln=N(nt,'ShaderNodeTexNoise'); ln.inputs['Scale'].default_value=3; nt.links.new(mixc(nt,ln.outputs['Fac'],(0.015,0.05,0.012),(0.06,0.12,0.03)),b.inputs['Base Color'])
bpy.ops.mesh.primitive_cylinder_add(radius=0.16,depth=5,location=(0,0,2.5),vertices=8); trunk=bpy.context.object.data; trunk.materials.append(bark); bpy.data.objects.remove(bpy.context.object)
bpy.ops.mesh.primitive_ico_sphere_add(radius=2.3,subdivisions=4,location=(0,0,0)); co=bpy.context.object
dt=bpy.data.textures.new('d','CLOUDS'); dt.noise_scale=0.8
md=co.modifiers.new('d','DISPLACE'); md.texture=dt; md.strength=1.8
dg=bpy.context.evaluated_depsgraph_get(); crown=bpy.data.meshes.new_from_object(co.evaluated_get(dg)); crown.materials.append(leaf); bpy.data.objects.remove(co)
for p in crown.polygons: p.use_smooth=True
for i,T in enumerate(S['trees']):
    s=T['s']; x,y=T['xy']
    o=bpy.data.objects.new(f'Stamme{i}',trunk); o.location=(x,y,0); o.scale=(s,s,s); bpy.context.collection.objects.link(o)
    o=bpy.data.objects.new(f'Krone{i}',crown); o.location=(x,y,5.7*s); o.scale=(s,s,s*1.15); o.rotation_euler=(0,0,random.uniform(0,6.28)); bpy.context.collection.objects.link(o)

# ------------------------------------------------------------------ world: low sun after rain, broken clouds
w=bpy.data.worlds.new('Himmel'); w.use_nodes=True; scene.world=w; nt=w.node_tree
bg=nt.nodes['Background']
sky=N(nt,'ShaderNodeTexSky',sky_type='MULTIPLE_SCATTERING')
sky.sun_elevation=math.radians(21); sky.sun_rotation=math.radians(215)
try: sky.sun_size=math.radians(2.5)
except Exception: pass
geo=N(nt,'ShaderNodeNewGeometry'); sx=N(nt,'ShaderNodeSeparateXYZ'); nt.links.new(geo.outputs['Incoming'],sx.inputs[0])
tcw=N(nt,'ShaderNodeTexCoord'); sx2=N(nt,'ShaderNodeSeparateXYZ'); nt.links.new(tcw.outputs['Generated'],sx2.inputs[0])
den=math_(nt,'ADD',math_(nt,'MAXIMUM',sx2.outputs[2],0.0),0.10)
cv=N(nt,'ShaderNodeCombineXYZ'); nt.links.new(math_(nt,'DIVIDE',sx2.outputs[0],den),cv.inputs[0]); nt.links.new(math_(nt,'DIVIDE',sx2.outputs[1],den),cv.inputs[1])
cn=N(nt,'ShaderNodeTexNoise'); nt.links.new(cv.outputs[0],cn.inputs['Vector']); cn.inputs['Scale'].default_value=0.9; cn.inputs['Detail'].default_value=6; cn.inputs['Roughness'].default_value=0.6
cr=N(nt,'ShaderNodeValToRGB'); nt.links.new(cn.outputs['Fac'],cr.inputs[0]); cr.color_ramp.elements[0].position=0.47; cr.color_ramp.elements[1].position=0.68
cloudcol=mixc(nt,cn.outputs['Fac'],(1.6,1.45,1.3),(0.35,0.37,0.42))
nt.links.new(mixc(nt,math_(nt,'MULTIPLY',cr.outputs['Color'],0.9),sky.outputs[0],cloudcol),bg.inputs['Color'])
bg.inputs['Strength'].default_value=0.26
print('sky props',[p.identifier for p in sky.bl_rna.properties if 'sun' in p.identifier or 'alt' in p.identifier or 'air' in p.identifier or 'aero' in p.identifier or 'ozone' in p.identifier])

# ------------------------------------------------------------------ camera + render settings
cam=bpy.data.cameras.new('Pano'); cam.type='PANO'; cam.panorama_type='EQUIRECTANGULAR'; cam.clip_start=0.05
co=bpy.data.objects.new('Pano',cam); co.rotation_euler=(math.pi/2,0,0); co.location=(S['stops'][0]['x'],S['stops'][0]['y'],1.7)
bpy.context.collection.objects.link(co); scene.camera=co
scene.render.engine='CYCLES'; c=scene.cycles
c.device='CPU'; c.samples=48; c.use_adaptive_sampling=True; c.adaptive_threshold=0.05
c.use_denoising=True; c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=4; c.caustics_reflective=False; c.caustics_refractive=False
c.sample_clamp_indirect=6
scene.render.resolution_x=3072; scene.render.resolution_y=1536; scene.render.resolution_percentage=100
scene.render.image_settings.file_format='JPEG'; scene.render.image_settings.quality=90
try: scene.view_settings.view_transform='AgX'; scene.view_settings.look='AgX - Medium High Contrast'
except Exception as e: print('view',e)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE,'torvet.blend'))
print('saved')
