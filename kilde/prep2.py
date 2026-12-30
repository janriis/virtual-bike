# Adds realism data to scene.json: facade style + tint per building, shop frontage per wall, shop signs from OSM POIs, lamp posts
import json, math, hashlib
from geo import *
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
from shapely.prepared import prep
S=json.load(open('scene.json')); el=load()
def h(i,salt=''): return int(hashlib.md5(f'{i}{salt}'.encode()).hexdigest()[:8],16)/0xffffffff
# display type per shop, from the OpenStreetMap shop/amenity tag (index = row in the shop-window atlas)
DISP=['generic','toj','cafe','bank','apotek','genbrug','kultur','sko','smykker','optiker','frisor','mobil','gave','restaurant','bar','madvarer','slik','neutral','kokken']
DMAP={'clothes':'toj','sports':'toj','cafe':'cafe','bank':'bank','pharmacy':'apotek','chemist':'apotek','health_food':'apotek','perfumery':'apotek',
      'charity':'genbrug','second_hand':'genbrug','museum':'kultur','theatre':'kultur','shoes':'sko','bag':'sko','jewelry':'smykker','optician':'optiker',
      'hairdresser':'frisor','beauty':'frisor','tattoo':'frisor','mobile_phone':'mobil','books':'gave','gift':'gave','variety_store':'gave','interior_decoration':'gave','art':'gave',
      'fast_food':'restaurant','restaurant':'restaurant','deli':'restaurant','bar':'bar','alcohol':'madvarer','greengrocer':'madvarer','butcher':'madvarer',
      'confectionery':'slik','ice_cream':'slik','police':'neutral','social_facility':'neutral'}
DMAP.update({'houseware':'gave','furniture':'gave','toys':'gave','baby_goods':'gave','bed':'gave','electronics':'mobil','appliance':'mobil','computer':'mobil','bakery':'cafe','pub':'bar',
      'convenience':'madvarer','supermarket':'madvarer','seafood':'madvarer','watches':'smykker','cinema':'kultur','library':'kultur','kitchen':'kokken','it':'neutral','employment_agency':'neutral','newspaper':'neutral',
      'estate_agent':'neutral','insurance':'neutral','accountant':'neutral','company':'neutral','government':'neutral','dentist':'neutral'})
BRICK=[(0.50,0.17,0.11),(0.58,0.23,0.14),(0.44,0.15,0.11),(0.74,0.60,0.34),(0.70,0.52,0.30),(0.55,0.20,0.12)]
PLASTER=[(0.88,0.85,0.76),(0.82,0.66,0.36),(0.80,0.78,0.74),(0.90,0.88,0.84),(0.74,0.52,0.40),(0.62,0.66,0.66),(0.86,0.76,0.56),(0.70,0.72,0.62),(0.84,0.60,0.46)]
polys=[Polygon(b['ring']) for b in S['buildings']]
allb=unary_union(polys); pallb=prep(allb.buffer(-0.05))
ped=[LineString([xy(p) for p in e['geometry']]) for e in el if e['type']=='way' and e.get('tags',{}).get('highway')=='pedestrian' and e['tags'].get('area')!='yes']
sq=[Polygon(rings(e)[0]) for e in el if e['type']=='way' and (e.get('tags',{}).get('place')=='square' or (e.get('tags',{}).get('highway')=='pedestrian' and e['tags'].get('area')=='yes'))]
pedgeom=unary_union([l.buffer(11) for l in ped]+[q.buffer(4) for q in sq])
named=[(e['tags']['name'],LineString([xy(p) for p in e['geometry']])) for e in el if e['type']=='way' and 'highway' in e.get('tags',{}) and e['tags'].get('name') and e['tags']['highway'] not in('footway','path','service')]
# Overrides read off Wikimedia Commons photos taken 2022-2026 (see referencefotos/KILDER.md); keyed by a point inside the footprint
OV=[((7,36),   dict(style=0,tint=(0.80,0.55,0.12),floors=2,dark_roof=False,noshop=True,note='Torvet nordside: lang gul bygning, rødt tegltag')),
    ((14,74),  dict(style=3,tint=(0.62,0.63,0.62),floors=6,flat=True,noshop=True,note='E. Nobels fabrik: høj grå bygning, fladt tag')),
    ((9,-66),  dict(style=3,tint=(0.80,0.81,0.82),floors=4,flat=True,note='Torvets sydside (Bog & idé): hvid moderne bygning, fladt tag')),
    ((-18,-13),dict(style=0,tint=(0.66,0.20,0.18),floors=3,dark_roof=True,note='Sydvest på Torvet (Taske Huset): rød pudset, hvide detaljer, mansardtag – Street View sep. 2025')),
    ((-50,30), dict(style=1,tint=(0.50,0.19,0.13),floors=2,dark_roof=False,note='Hjørnet Slotsgade/Færgestræde: røde mursten med hvid stuk – Street View sep. 2025')),
    ((-30,67), dict(style=0,tint=(0.86,0.76,0.58),floors=3,dark_roof=True,note='Torvets nordvesthjørne (café): cremefarvet puds, mørkt mansardtag – Street View sep. 2025')),
    ((-90,-10),dict(style=0,tint=(0.85,0.68,0.36),floors=2,dark_roof=False,noshop=True,note='Færgestræde sydside: gul puds – Street View sep. 2025')),
    ((-176,22),dict(style=1,tint=(0.50,0.24,0.15),floors=2,dark_roof=False,noshop=True,note='Tømmergade bag den røde villa: røde mursten, to etager, tegltag – Street View sep. 2025')),
    ((54,52),  dict(style=0,tint=(0.66,0.65,0.62),floors=2,dark_roof=True,noshop=True,note='Kongensgade nordside: grå pudset længe – Street View okt. 2025')),
    ((112,62), dict(style=1,tint=(0.50,0.40,0.26),floors=3,dark_roof=False,noshop=True,note='Kongensgade: gulbrun murstensblok – Street View okt. 2025')),
    ((92,38),  dict(style=0,tint=(0.42,0.52,0.64),floors=2,dark_roof=False,noshop=True,note='Kongensgade: blågråt hus – Street View okt. 2025')),
    ((-43,-216),dict(style=0,tint=(0.85,0.68,0.36),floors=2,dark_roof=False,note='Langgades sydende, vestsiden: gult pudset hus med rød pubfacade – Street View sep. 2025'))]
# Per-wall zones inside one large footprint: (point in building, (x0,y0,x1,y1), style, tint)
ZN=[((-50,30),(-200,110,200,400),0,(0.86,0.85,0.82))]       # Slotsgade vest, nordlige del: hvid puds
import gader, gadehuse, huse
STLINE={st.name:LineString(list(st.line.coords)) for st in gader.make_streets(lambda wid: next(([xy(p) for p in e['geometry']] for e in el if e['type']=='way' and e['id']==wid),None))}
ovmap={}
for pt,o in OV:
    hit=min(range(len(polys)),key=lambda i:polys[i].distance(Point(pt))+(0 if polys[i].area>100 else 50)+(1000 if S['buildings'][i].get('fix') else 0))
    ovmap[hit]=o
ZNI={}
for z in ZN:
    hit=min(range(len(polys)),key=lambda i:polys[i].distance(Point(z[0]))+(0 if polys[i].area>100 else 50)); ZNI.setdefault(hit,[]).append(z)
segs=[]   # (bi, i, a, b, n, L, facing)
for bi,B in enumerate(S['buildings']):
    r=B['ring']; n=len(r)
    if B['kind']=='std':
        if B['name'] in('Czarens Hus','Ritmestergården'): B['style']=2; B['tint']=(0.72,0.50,0.22); B['kind']='std'
        elif h(B['id'],'s')<0.45: B['style']=1; B['tint']=BRICK[int(h(B['id'],'c')*len(BRICK))]
        else: B['style']=0; B['tint']=PLASTER[int(h(B['id'],'c')*len(PLASTER))]
    elif B['kind']=='timber': B['style']=2; B['tint']=(0.72,0.50,0.22); B['kind']='std'
    else: B['style']=1 if B['kind'] in('tower','church') else 0
    o=ovmap.get(bi); fx=B.get('fix')
    if fx: B['style']=fx['style']; B['tint']=fx['tint']; B['kind']='std'; B['flat']=fx['flat']; B['dark_roof']=fx['dark']
    if o:
        B['style']=o['style']; B['tint']=o['tint']; B['H']=3.4+2.9*(o['floors']-1)+0.5; B['kind']='std'; B['flat']=bool(o.get('flat'))
        if 'dark_roof' in o: B['dark_roof']=o['dark_roof']
        if B['flat']: B['dark_roof']=True
    if B.get('style')==2 and not fx: B['tint']=(0.50,0.20,0.13)       # bindingsværk med røde mursten i tavlene (jf. fotos fra Langgade)
    if B['kind']=='tower': B['tint']=(0.70,0.56,0.33)
    B['shop']=[False]*n; B['blank']=[False]*n
    B['seg']=[None]*n
    B['shopk']=[DISP.index('neutral')]*n; B['shopz']=[None]*n
    for i in range(n):
        a,b=r[i],r[(i+1)%n]; L=math.dist(a,b)
        if L<0.01: continue
        nx,ny=(b[1]-a[1])/L,-(b[0]-a[0])/L; m=((a[0]+b[0])/2,(a[1]+b[1])/2)
        facing=not pallb.contains(Point(m[0]+nx*1.0,m[1]+ny*1.0)) and not pallb.contains(Point(m[0]+nx*3.5,m[1]+ny*3.5))
        segs.append((bi,i,a,b,(nx,ny),L,facing))
        for zp,(zx0,zy0,zx1,zy1),zs,zt in ZNI.get(bi,[]):
            if zx0<=m[0]<=zx1 and zy0<=m[1]<=zy1: B['seg'][i]=[zs,list(zt)]
        if facing and L>3.5 and B['kind']=='std' and not fx and not (o and o.get('noshop')) and pedgeom.contains(Point(m[0]+nx,m[1]+ny)): B['shop'][i]=True
        if fx:
            front=facing and Point(m).distance(STLINE[fx['street']])<fx['front']
            if not facing: B['blank'][i]=True
            if (front or (facing and fx.get('shop_all'))) and fx.get('shop') and L>3.0: B['shop'][i]=True; B['shopk'][i]=DISP.index(fx['shop'])
KIND={'bank':'bank','pharmacy':'apotek','chemist':'apotek','health_food':'apotek','optician':'apotek',
      'fast_food':'mad','restaurant':'mad','cafe':'mad','bar':'mad','ice_cream':'mad','deli':'mad','butcher':'mad','confectionery':'mad','greengrocer':'mad','alcohol':'mad',
      'charity':'genbrug','second_hand':'genbrug','museum':'kultur','theatre':'kultur','police':'kultur','social_facility':'kultur'}
SKIP={'artwork','parking','bench','fountain','bicycle_parking','waste_basket','post_box','toilets','atm','vending_machine','information','clock','telephone','recycling','taxi','charging_station','drinking_water','parking_entrance','shelter'}
pois=[]
for e in el:
    t=e.get('tags',{})
    if e['type']!='node' or not t.get('name'): continue
    k=t.get('shop') or t.get('amenity') or t.get('tourism')
    if not k or k in SKIP: continue
    pois.append(dict(name=t['name'],k=k,kind=KIND.get(k,'butik'),disp=DISP.index(DMAP.get(k,'neutral')),p=xy(e),street=t.get('addr:street')))
_old={e['id'] for e in el}; _have={p['name'] for p in pois}
for e in json.load(open('by_butikker.json'))['elements']:      # shops beyond the first map extract that sit in one of the centre's blocks
    t=e['tags']; k=t.get('shop') or t.get('amenity') or t.get('office'); p=xy(e)
    if e['id'] in _old or k in SKIP or k=='fuel' or t['name'] in _have or allb.distance(Point(p))>2.5: continue
    pois.append(dict(name=t['name'],k=k,kind=KIND.get(k,'mad' if DMAP.get(k) in('cafe','restaurant','bar','madvarer') else 'butik'),disp=DISP.index(DMAP.get(k,'generic')),p=p,street=t.get('addr:street')))
for B in S['buildings']:                      # shops named in the street survey get a sign like the OpenStreetMap ones
    fx=B.get('fix')
    if fx and fx.get('name'):
        c=Polygon(B['ring']).centroid; ln=STLINE[fx['street']]; q=ln.interpolate(ln.project(c)); kd=fx['shop']
        pois.append(dict(name=fx['name'],k=kd,kind='mad' if kd in('restaurant','cafe','bar') else 'butik',disp=DISP.index(kd),p=(c.x+(q.x-c.x)*0.7,c.y+(q.y-c.y)*0.7),street=fx['street']))
pois=[P for P in pois if not gadehuse.taken(P['name'],P['p']) and not any(P['name']==n_ and math.dist(P['p'],(x_,y_))<5 for n_,x_,y_ in huse.CLAIMED)]       # shops that have their own house in gadehuse.py
def segdist(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; L2=dx*dx+dy*dy; t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L2)); return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy),t
per={}
for P in pois:
    best=None; pp=Point(P['p'])
    for (bi,i,a,b,n,L,facing) in segs:
        if not facing or L<2.2 or S['buildings'][bi]['kind'] not in('std',): continue
        d,t=segdist(P['p'],a,b)
        if d>24: continue
        c=d+(0 if polys[bi].distance(pp)<2.5 else 7)
        if P['street']:
            m=Point((a[0]+b[0])/2+n[0]*3,(a[1]+b[1])/2+n[1]*3); nm=min(named,key=lambda z:z[1].distance(m))
            if nm[0]!=P['street'] and nm[1].distance(m)<15: c+=9
        if best is None or c<best[0]: best=(c,bi,i,t)
    if best and best[0]<24: per.setdefault((best[1],best[2]),[]).append((best[3],P))
signs=[]; placed=0
segmap={(s[0],s[1]):s for s in segs}
for key,lst in per.items():
    bi,i,a,b,n,L,_=segmap[key]; S['buildings'][bi]['shop'][i]=True
    S['buildings'][bi]['shopk'][i]=lst[0][1]['disp']
    lst.sort(key=lambda z:z[0]); k=len(lst)
    wmax=min(6.0,(L-0.3)/k-0.25)
    if wmax<1.1: lst=lst[:max(1,int((L-0.3)/1.4))]; k=len(lst); wmax=min(6.0,(L-0.3)/k-0.25)
    if wmax<0.9: continue
    ws=[min(wmax,max(2.0,0.29*len(P['name'])+0.9)) for _,P in lst]
    # positions along the wall: start from projections, then push apart left->right and clamp
    pos=[t*L for t,_ in lst]; lo=0.15
    for j in range(k): pos[j]=max(pos[j],lo+ws[j]/2); lo=pos[j]+ws[j]/2+0.25
    hi=L-0.15
    for j in range(k-1,-1,-1): pos[j]=min(pos[j],hi-ws[j]/2); hi=pos[j]-ws[j]/2-0.25
    for (t,P),w,s in zip(lst,ws,pos):
        x=a[0]+(b[0]-a[0])*s/L; y=a[1]+(b[1]-a[1])*s/L
        S['buildings'][bi]['shopz'][i]=(S['buildings'][bi]['shopz'][i] or [])+[[round(s,2),P['disp'],P['name']]]
        signs.append(dict(name=P['name'],kind=P['kind'],x=round(x,2),y=round(y,2),nx=round(n[0],4),ny=round(n[1],4),w=round(w,2))); placed+=1
S['signs']=signs; S['dmap']=DMAP
# final window zones per wall: each shop gets its own stretch, cut on a 2-bay grid (between a window and the door)
import csv
ownzone={}
for (bi,i),lst in per.items():
    _,_,a_,b_,n_,L,_=segmap[(bi,i)]; B=S['buildings'][bi]; z=sorted(B['shopz'][i] or [])
    nb=max(1,round(L/2.6)) if L>=1.7 else 0
    if not z or nb==0: continue
    cuts=[0]
    for (sa,ka,na),(sb,kb,nb_) in zip(z,z[1:]): cuts.append(min(max(2*round(((sa+sb)/2/L*nb)/2),cuts[-1]),nb))
    cuts.append(nb)
    zones=[]
    for j,(s_,k_,nm) in enumerate(z):
        ok=cuts[j+1]>cuts[j]; ownzone[nm]=ok
        if ok: zones.append([cuts[j]/nb,cuts[j+1]/nb,k_])
    if zones: zones[0][0]=0.0; zones[-1][1]=1.0
    B['zones']=B.get('zones') or [None]*len(B['ring']); B['zones'][i]=zones
# a shop on a street corner has windows and a sign towards both streets: carry it round the corner (across a cut-off corner too) for about nine metres
wrapped=[]
for bi,B in enumerate(S['buildings']):
    if not B.get('zones'): continue
    for step in (1,-1):
        for i in [i for i,z in enumerate(B['zones']) if z][::-1]:
            R_=B['ring']; n=len(R_)
            if not B['shopz'][i]: continue
            z=B['zones'][i][-1 if step>0 else 0]; s_,k_,nm=sorted(B['shopz'][i])[-1 if step>0 else 0]; cham=[]; j=(i+step)%n
            while len(cham)<2 and math.dist(R_[j],R_[(j+1)%n])<5: cham.append(j); j=(j+step)%n
            a,b=R_[j],R_[(j+1)%n]; L=math.dist(a,b); c,d=R_[i],R_[(i+1)%n]; M=math.dist(c,d)
            if j==i or L<4 or B['shopz'][j] or any(B['shopz'][q] for q in cham) or B['blank'][j] or (M-s_ if step>0 else s_)>16: continue
            u=((b[0]-a[0])/L,(b[1]-a[1])/L); v=((d[0]-c[0])/M,(d[1]-c[1])/M)
            if (v[0]*u[1]-v[1]*u[0])*step<.5: continue
            w=L if L<13 else 9.0; s0=0 if step>0 else L-w; nx,ny=u[1],-u[0]; m=(a[0]+u[0]*(s0+w/2),a[1]+u[1]*(s0+w/2)); q=Point(m[0]+nx*1.5,m[1]+ny*1.5)
            if pallb.contains(q) or pallb.contains(Point(m[0]+nx*3.5,m[1]+ny*3.5)) or min(z_[1].distance(q) for z_ in named)>9: continue
            for q_ in cham:
                if math.dist(R_[q_],R_[(q_+1)%n])>1.7: B['shop'][q_]=True; B['shopk'][q_]=k_
            old=next(g for g in signs if g['name']==nm); signs.append({**old,'x':round(m[0],2),'y':round(m[1],2),'nx':round(nx,4),'ny':round(ny,4),'w':round(min(old['w'],w-.6),2)}); wrapped.append(nm); t=j
            if w<L:
                p_=(a[0]+u[0]*(w if step>0 else s0),a[1]+u[1]*(w if step>0 else s0)); R_.insert(j+1,p_)
                for key in ('shop','blank','seg','shopk','shopz','zones'): B[key].insert(j+1,B[key][j])
                t=j if step>0 else j+1
            B['shop'][t]=True; B['shopk'][t]=k_; B['zones'][t]=[[0.0,1.0,k_]]; B['shopz'][t]=[[round(w/2,2),k_,nm]]
print('corner shops with fronts on both streets:',wrapped)
DA={'generic':'tegnet','toj':'tøj','cafe':'café/bageri','bank':'bank','apotek':'apotek/materialist','genbrug':'genbrug','kultur':'museum/teater','sko':'sko og tasker','smykker':'smykker og ure','optiker':'optiker','frisor':'frisør/skønhed','mobil':'mobil/elektronik','gave':'bøger, gaver, brugskunst','restaurant':'restaurant/takeaway','bar':'bar/værtshus','madvarer':'vin, frugt, delikatesse','slik':'slik og is','neutral':'kontor (neutral)'}
with open('out/butikker.csv','w',newline='',encoding='utf-8-sig') as fh:
    w=csv.writer(fh,delimiter=';'); w.writerow(['Butik','Type i OpenStreetMap','Udstilling i rundturen','Eget vinduesfelt'])
    for P in sorted(pois,key=lambda P:P['name'].lower()): w.writerow([P['name'],P['k'],DA[DISP[P['disp']]],'ja' if ownzone.get(P['name']) else 'nej'])
print('own zone',sum(ownzone.values()),'of',len(pois),'| none:',[n for n in (P['name'] for P in pois) if not ownzone.get(n)])
S['disp']=DISP
S['pois']=[dict(name=P['name'],kind=P['kind'],type=P['k'],x=round(P['p'][0],1),y=round(P['p'][1],1)) for P in pois]
# lamp posts: along named streets every ~26 m, alternating sides, where there is room
lamps=[]; clear=prep(unary_union([allb.buffer(0.8),Polygon([(30,111.5),(38,111.5),(38,120.5),(30,120.5)])]+[a.buffer(.35) for a in gadehuse.vestensborg.ASFALT+gadehuse.toemmergade.VEJ]))
seen=set()
for nm,l in named:
    d=8.0; side=1
    while d<l.length:
        p=l.interpolate(d); q=l.interpolate(min(l.length,d+0.5)); dx,dy=q.x-p.x,q.y-p.y; L=math.hypot(dx,dy) or 1
        for off in (3.0,2.2,-3.0,-2.2)+((5.0,-5.0,6.4,-6.4) if nm.startswith('Vestensborg') else ()):
            x,y=p.x-dy/L*off*side,p.y+dx/L*off*side
            if not clear.contains(Point(x,y)) and math.hypot(x,y)<215 and all(math.dist((x,y),o)>14 for o in lamps): lamps.append((round(x,2),round(y,2))); break
        d+=26; side=-side
S['lamps']=lamps
# walkable network for pedestrians
WT={'pedestrian':'p','footway':'f','residential':'r','tertiary':'r','unclassified':'r','living_street':'p'}
walk=[]
for e in el:
    t=e.get('tags',{})
    if e['type']!='way' or t.get('highway') not in WT or t.get('area')=='yes': continue
    pts=[xy(p) for p in e['geometry']]
    pts=[p for p in pts if math.hypot(*p)<214]
    if len(pts)>=2 and LineString(pts).length>12: walk.append(dict(pts=[[round(x,1),round(y,1)] for x,y in pts],t=WT[t['highway']],w=W.get(t['highway'],4) if False else {'p':7,'f':2.2,'r':7}[WT[t['highway']]]))
S['walk']=walk
sqp=[Polygon(r) for r in [rings(e)[0] for e in el if e['type']=='way' and e.get('tags',{}).get('place')=='square']]
for t in S['trees']:
    if any(g.buffer(2).contains(Point(t['xy'])) for g in sqp): t['s']=round(t['s']*0.62,2)   # unge træer på Torvet (fotos 2023)
S['fountain']=[]   # Bjørnebrønden står ikke længere på Torvet (oplyst af Jan, dec. 2026) – OSM har den stadig
json.dump(S,open('scene.json','w'))
print(len(pois),'pois',placed,'signs',len(lamps),'lamps','shop walls',sum(sum(b['shop']) for b in S['buildings']),'styles',[sum(1 for b in S['buildings'] if b.get('style')==k) for k in (0,1,2)])
print([s['name'] for s in signs][:60])
