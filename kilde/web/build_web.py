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
def wp(p): return 'data:image/webp;base64,'+base64.b64encode(open(p,'rb').read()).decode()
r2=lambda r:[[round(x,2),round(y,2)] for x,y in r]
scene=dict(size=S['size'],trees=[dict(xy=r2([t['xy']])[0],s=round(t['s'],2),**{k:t[k] for k in 'kr' if k in t}) for t in S['trees']],fountain=[r2(f) for f in S['fountain']],
  rings=[r2(b['ring']) for b in S['buildings']],signs=S['signs'],disp=S['disp'],walk=S['walk'],pois=S['pois'],lamps=S['lamps'],roads=[dict(pts=r2(r['pts']),name=r['name']) for r in S['roads'] if r['hw'] not in('footway','path')],
  squares=[dict(name=n,ring=r2(r)) for n,r in squares])
import glob
people=[dict(glb='data:model/gltf-binary;base64,'+base64.b64encode(open(f,'rb').read()).decode(),mask=wp(f[:-4]+'_m.webp')) for f in sorted(glob.glob(V+'people/*.glb'))]
rf=V+'rider.glb'
data=dict(rider=(dict(glb='data:model/gltf-binary;base64,'+base64.b64encode(open(rf,'rb').read()).decode(),mask=wp(V+'rider_m.webp')) if os.path.exists(rf) else None),people=people,anims=json.load(open(V+'xbot_anims.json')),geo=GEO,town=TOWN,net=json.load(open(V+'net.json')),adr=json.load(open(V+'adr.json')),sted=json.load(open(V+'sted.json')),mesh=mesh,scene=scene,tree=json.load(open(V+'materialer/trae.json')),cars=json.load(open(V+'materialer/biler.json')),mat=[[wp(f),wp(f.replace('_c.','_n.'))] for f in sorted(glob.glob(V+'materialer/[0-9]*_c.webp'))],
  tex=dict(land=du('tex_land.png'),bus='data:image/jpeg;base64,'+base64.b64encode(open(V+'bus/folie.jpg','rb').read()).decode(),mask=du('tex_ground_mask.png'),shop_atlas=wp(V+'tex_shop_atlas.webp'),**{n:wp(V+f'materialer/{n}.webp') for n in ['biler_farve','biler_slags','ground_shop_n','blade','trae_fjern','trae_fjern_n']+[f'{a}_{k}{q}' for a in ('upper','ground_res') for k in range(4) for q in ('','_n')]}))
mesh.pop('crown',None); mesh.pop('trunk',None)
subprocess.run(['npx','esbuild','main.js','--bundle','--minify','--format=iife','--outfile=bundle.js','--log-level=warning'],check=True)
js=open('bundle.js').read().replace('</script>','<\\/script>')
from pak import pak
import tempfile, zlib
P=pak(data)
with tempfile.TemporaryDirectory() as T:                 # the packed data must unpack to exactly the same
    for n,x in (('p',P),('d',data)): json.dump(x,open(f'{T}/{n}.json','w'),ensure_ascii=False,separators=(',',':'))
    subprocess.run(['node','pak_check.mjs',f'{T}/p.json',f'{T}/d.json'],check=True,env={**os.environ,'NODE_NO_WARNINGS':'1'})
html=open('template.html').read().replace('/*DATA*/',json.dumps(P,ensure_ascii=False,separators=(',',':'))).replace('/*BUNDLE*/',js)
lyd={n:base64.b64encode(open(f'lyd/{n}.mp3','rb').read()).decode() for n in ('by','fugle','regn','vind')}      # ambient sound, played by lyd.js
html=html.replace('/*LYD*/',json.dumps(lyd))
html=html.replace('/*MB*/',str(round(len(zlib.compress(html.encode(),6))/1e6)))          # what the browser fetches (GitHub Pages sends the page gzipped)
os.makedirs(V+'out',exist_ok=True); open(V+'out/Rundtur-Torvet.html','w').write(html); print(len(html)//1024,'KB')
