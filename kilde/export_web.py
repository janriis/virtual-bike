# Exports the Blender model (buildings incl. roofs, tree crown/trunk) as compact buffers for the web version
import bpy, json, os, base64, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE,'torvet.blend'))
def b64(a,dt): return base64.b64encode(np.asarray(a,dtype=dt).tobytes()).decode()
def mesh(me,uv=True,col=True):
    me.calc_loop_triangles()
    lt=me.loop_triangles; n=len(lt)
    li=np.zeros(n*3,np.int32); lt.foreach_get('loops',li)
    vi=np.zeros(n*3,np.int32); lt.foreach_get('vertices',vi)
    mi=np.zeros(n,np.int32); lt.foreach_get('material_index',mi)
    co=np.zeros(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)[vi]
    nr=np.zeros(len(me.loops)*3,np.float32); me.corner_normals.foreach_get('vector',nr); nr=nr.reshape(-1,3)[li]
    to3=lambda a: np.stack([a[:,0],a[:,2],-a[:,1]],1)       # Blender z-up -> three.js y-up
    out=dict(pos=to3(co),nor=to3(nr))
    if uv:
        u=np.zeros(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',u); out['uv']=u.reshape(-1,2)[li]
    if col:
        c=np.zeros(len(me.loops)*4,np.float32); me.color_attributes['tint'].data.foreach_get('color',c); out['col']=c.reshape(-1,4)[li]
    order=np.argsort(np.repeat(mi,3),kind='stable')
    res={k:b64(v[order],np.float32) for k,v in out.items()}
    cnt=np.bincount(mi,minlength=len(me.materials))*3
    res['groups']=[int(x) for x in cnt]; res['count']=int(n*3)
    return res
D=dict(buildings=mesh(bpy.data.meshes['Bygninger']))
crown=[m for m in bpy.data.meshes if any(mm and mm.name=='Loev' for mm in m.materials)][0]
trunk=[m for m in bpy.data.meshes if any(mm and mm.name=='Bark' for mm in m.materials)][0]
D['crown']=mesh(crown,False,False); D['trunk']=mesh(trunk,False,False)
json.dump(D,open(os.path.join(HERE,'web_mesh.json'),'w')); print({k:v['count'] for k,v in D.items()})
