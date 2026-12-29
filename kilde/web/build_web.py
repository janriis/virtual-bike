import json, base64, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
V=os.path.dirname(os.getcwd())+'/'
S=json.load(open(V+'scene.json')); mesh=json.load(open(V+'web_mesh.json'))
from geo_sq import squares
import sys; sys.path.insert(0,V)
from geo import LAT0,LON0,MX,MY
GEO=dict(lat0=LAT0,lon0=LON0,mx=MX,my=MY)
TOWN=json.load(open(V+'town.json')); S['signs']=S['signs']+TOWN.pop('signs'); S['pois']=S['pois']+TOWN.pop('pois')
def du(p): return 'data:image/png;base64,'+base64.b64encode(open(V+p,'rb').read()).decode()
r2=lambda r:[[round(x,2),round(y,2)] for x,y in r]
scene=dict(size=S['size'],trees=[dict(xy=r2([t['xy']])[0],s=round(t['s'],2)) for t in S['trees']],fountain=[r2(f) for f in S['fountain']],
  rings=[r2(b['ring']) for b in S['buildings']],signs=S['signs'],disp=S['disp'],walk=S['walk'],pois=S['pois'],lamps=S['lamps'],roads=[dict(pts=r2(r['pts']),name=r['name']) for r in S['roads'] if r['hw'] not in('footway','path')],
  squares=[dict(name=n,ring=r2(r)) for n,r in squares])
import glob
people=[dict(glb='data:model/gltf-binary;base64,'+base64.b64encode(open(f,'rb').read()).decode()) for f in sorted(glob.glob(V+'people/*.glb'))]
rf=V+'rider.glb'
data=dict(rider=(dict(glb='data:model/gltf-binary;base64,'+base64.b64encode(open(rf,'rb').read()).decode()) if os.path.exists(rf) else None),people=people,anims=json.load(open(V+'xbot_anims.json')),geo=GEO,town=TOWN,net=json.load(open(V+'net.json')),mesh=mesh,scene=scene,tex=dict(land=du('tex_land.png'),bus='data:image/jpeg;base64,'+base64.b64encode(open(V+'bus/folie.jpg','rb').read()).decode(),mask=du('tex_ground_mask.png'),upper_glass=du('tex_upper_glass.png'),ground_res_glass=du('tex_ground_res_glass.png'),upper_glass_3=du('tex_upper_glass_3.png'),ground_res_glass_3=du('tex_ground_res_glass_3.png'),shop_atlas='data:image/jpeg;base64,'+base64.b64encode(open(V+'tex_shop_atlas.jpg','rb').read()).decode(),ground_shop_glass=du('tex_ground_shop_glass.png'),**{f'upper_{k}':du(f'tex_upper_{k}.png') for k in range(4)},**{f'ground_res_{k}':du(f'tex_ground_res_{k}.png') for k in range(4)}))
subprocess.run(['npx','esbuild','main.js','--bundle','--minify','--format=iife','--outfile=bundle.js','--log-level=warning'],check=True)
js=open('bundle.js').read().replace('</script>','<\\/script>')
html=open('template.html').read().replace('/*DATA*/',json.dumps(data,ensure_ascii=False,separators=(',',':'))).replace('/*BUNDLE*/',js)
os.makedirs(V+'out',exist_ok=True); open(V+'out/Rundtur-Torvet.html','w').write(html); print(len(html)//1024,'KB')
