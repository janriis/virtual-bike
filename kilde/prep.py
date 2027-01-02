# Prepares scene.json (buildings, trees, stops, links) + ground mask + facade textures
import json, math, random, hashlib
from geo import *
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
import cairocffi as cairo
el=load()
R=235
def h(i,salt=''): return int(hashlib.md5(f'{i}{salt}'.encode()).hexdigest()[:8],16)/0xffffffff

TINTS=[(0.80,0.62,0.30),(0.86,0.83,0.74),(0.55,0.20,0.13),(0.78,0.74,0.68),(0.62,0.27,0.17),(0.85,0.72,0.45),(0.70,0.36,0.25),(0.90,0.88,0.82),(0.60,0.63,0.62),(0.83,0.55,0.42)]
bld=[]; polys=[]
import gader, gadehuse
_way=lambda wid: next(([xy(p) for p in e['geometry']] for e in el if e['type']=='way' and e['id']==wid),None)
STREETS=gader.make_streets(_way)
for e in el:
    t=e.get('tags',{})
    if 'building' not in t or e['type']=='node' or e['id'] in (284605085,615806503): continue          # the water tower and Torvet 7 are modelled in huse.py
    for k,r in enumerate(rings(e)):
        if len(r)<4 or r[0]!=r[-1]: continue
        p=Polygon(r)
        if not p.is_valid: p=p.buffer(0)
        if p.geom_type!='Polygon' or p.area<12: continue
        p=p.simplify(0.15)
        todo=[(p,f"{e['id']}_{k}",None)]
        if gadehuse.cut(p) is not None:            # streets rebuilt house by house (gadehuse.py) replace the block's own front; the rest can still have houses on a surveyed street (gader.py)
            todo=[(rr,f"{e['id']}_{k}r{j}",None) for j,rr in enumerate(gadehuse.cut(p))]
        for stt in STREETS:                       # cut the block's frontage on a surveyed street into its individual houses
            nxt=[]
            for q,qid,hs in todo:
                if hs is not None or q.distance(stt.line)>9 or q.area<400: nxt.append((q,qid,hs)); continue
                houses,rest=stt.split(q)
                if not houses: nxt.append((q,qid,hs)); continue
                nxt+=[(hh['poly'],f"{qid}h{j}",hh) for j,hh in enumerate(houses)]+[(rr,f"{qid}r{j}",None) for j,rr in enumerate(rest)]
            todo=nxt
        church=None
        if e['id']==264126025:
            import kirke; church=kirke.build(p); todo=[(Polygon(c['ring']),f"{e['id']}_{k}{c['sfx']}",None) for c in church]
        for ci,(p,bid,hs) in enumerate(todo):
            ring=list(p.exterior.coords)[:-1]
            if Polygon(ring).exterior.is_ccw is False: ring=ring[::-1]
            lv=t.get('building:levels')
            if lv: floors=int(float(lv))
            else:
                floors=2 if p.area<150 else (2 if h(bid,'f')<0.45 else 3)
                if p.area<45: floors=1
            H=3.4+2.9*(floors-1)+0.5
            kind='std'
            nm=t.get('name','')
            if t.get('height'): H=float(t['height']); kind='tower'
            if t['building']=='church': H=14; kind='church'
            if t['building'] in('supermarket',) or nm=='Lidl': H=7.0; kind='box'
            if nm=='Czarens Hus': H=3.4+2.9+0.3; kind='timber'
            inr=2*p.area/p.length
            B=dict(id=bid,name=nm,ring=ring,H=H,kind=kind,tint=TINTS[int(h(bid,'c')*len(TINTS))%len(TINTS)],
                            roof_t=min(3.2,0.75*inr),dark_roof=h(bid,'r')<0.2)
            if hs: B.update(H=hs['H'],fix=hs['fix'],roofparts=hs['roofparts'],gables=hs['gables'],dark_roof=hs['fix']['dark'])
            if church:
                c=church[ci]; B.update(H=c['H'],kind='church',dark_roof=False,name='Klosterkirken' if ci==0 else '')
                if c['roofparts']: B.update(roofparts=c['roofparts'],gables=[],faces=c['faces'])
                else: B['roof_t']=1.2
            bld.append(B)
            polys.append(p)
allb=unary_union(polys)
trees=[dict(xy=xy(e),s=gadehuse.TREES.get(e['id'],0.8+0.5*h(e['id']))) for e in el if e['type']=='node' and e.get('tags',{}).get('natural')=='tree' and gadehuse.TREES.get(e['id'],1)]+[dict(xy=(x,y),s=s) for x,y,s in gadehuse.vestensborg.NYTRAE + gadehuse.vestensborg4.NYTRAE + gadehuse.vestensborg5.NYTRAE + gadehuse.rosen.NYTRAE + gadehuse.stald.NYTRAE + gadehuse.engvej.NYTRAE + gadehuse.voldgade.NYTRAE + gadehuse.vendersgade.NYTRAE + gadehuse.markedsgade.NYTRAE + gadehuse.loeyesgade.NYTRAE + gadehuse.hoejbrogade.NYTRAE + gadehuse.benzonsgade.NYTRAE + gadehuse.brovejen.NYTRAE + gadehuse.oesterbrogade.NYTRAE + gadehuse.oesterbrogade2.NYTRAE + gadehuse.oesterbrogade3.NYTRAE + gadehuse.oesterbrogade4.NYTRAE + gadehuse.oesterbrogade5.NYTRAE + gadehuse.oesterbrogade6.NYTRAE + gadehuse.oesterbrogade7.NYTRAE + gadehuse.fromsgade.NYTRAE + gadehuse.frederik7.NYTRAE + gadehuse.gedservej.NYTRAE + gadehuse.sukker.NYTRAE + gadehuse.gedservej2.NYTRAE + gadehuse.gedservej3.NYTRAE + gadehuse.rosen2.NYTRAE + gadehuse.lillekirke.NYTRAE + gadehuse.ryesgade.NYTRAE+gadehuse.neckel.NYTRAE+gadehuse.pontop.NYTRAE+gadehuse.gedservej4.NYTRAE+gadehuse.gedservej5.NYTRAE+gadehuse.gedservej6.NYTRAE + gadehuse.gedservej7.NYTRAE + gadehuse.gedservej8.NYTRAE + gadehuse.solvej.NYTRAE + gadehuse.solvej2.NYTRAE + gadehuse.oestrealle.NYTRAE + gadehuse.oestrealle2.NYTRAE + gadehuse.oestrealle3.NYTRAE + gadehuse.oestrealle4.NYTRAE + gadehuse.hansd.NYTRAE + gadehuse.finsens.NYTRAE + gadehuse.freuchen.NYTRAE+gadehuse.groenland.NYTRAE+gadehuse.norgesvej.NYTRAE+gadehuse.finland.NYTRAE+gadehuse.island.NYTRAE+gadehuse.tesdorpf.NYTRAE+gadehuse.roald.NYTRAE+gadehuse.nansen.NYTRAE+gadehuse.jesjessen.NYTRAE+gadehuse.jesjessen2.NYTRAE+gadehuse.jesjessen3.NYTRAE+gadehuse.kringel.NYTRAE+gadehuse.kringel2.NYTRAE+gadehuse.aage2.NYTRAE+gadehuse.tvaer3.NYTRAE+gadehuse.noerre.NYTRAE+gadehuse.noerre2.NYTRAE+gadehuse.soender.NYTRAE + gadehuse.engboul.NYTRAE + gadehuse.engboul2.NYTRAE+gadehuse.engboul3.NYTRAE+gadehuse.engboul4.NYTRAE+gadehuse.nbouley.NYTRAE+gadehuse.nbouley2.NYTRAE+gadehuse.nbouley3.NYTRAE+gadehuse.nbouley4.NYTRAE+gadehuse.nybro.NYTRAE+gadehuse.toldbod.NYTRAE+gadehuse.stengade.NYTRAE+gadehuse.slotsport.NYTRAE + gadehuse.moelle.NYTRAE + gadehuse.tinghus.NYTRAE + gadehuse.skovboul.NYTRAE + gadehuse.thorsen.NYTRAE + gadehuse.thorsen2.NYTRAE + gadehuse.baagoe.NYTRAE+gadehuse.brorson.NYTRAE+gadehuse.ingemann.NYTRAE+gadehuse.hoest.NYTRAE+gadehuse.hpjens.NYTRAE+gadehuse.nielsen.NYTRAE+gadehuse.hemming.NYTRAE+gadehuse.pmoller.NYTRAE+gadehuse.bispegade.NYTRAE+gadehuse.groennegade.NYTRAE+gadehuse.rosendahl.NYTRAE+gadehuse.fejoe.NYTRAE]
[t.update(k=k, r=r) for x, y, k, r in gadehuse.tesdorpf.ART+gadehuse.roald.ART+gadehuse.nansen.ART+gadehuse.jesjessen.ART+gadehuse.jesjessen2.ART+gadehuse.jesjessen3.ART+gadehuse.kringel.ART+gadehuse.kringel2.ART+gadehuse.aage2.ART+gadehuse.tvaer3.ART+gadehuse.noerre.ART+gadehuse.noerre2.ART+gadehuse.soender.ART+gadehuse.engboul.ART+gadehuse.engboul2.ART+gadehuse.engboul3.ART+gadehuse.nbouley.ART+gadehuse.nbouley2.ART+gadehuse.nbouley3.ART+gadehuse.nbouley4.ART+gadehuse.nybro.ART+gadehuse.toldbod.ART+gadehuse.stengade.ART+gadehuse.slotsport.ART + gadehuse.moelle.ART + gadehuse.tinghus.ART + gadehuse.skovboul.ART + gadehuse.thorsen.ART + gadehuse.thorsen2.ART + gadehuse.baagoe.ART+gadehuse.brorson.ART+gadehuse.ingemann.ART+gadehuse.hoest.ART+gadehuse.hpjens.ART+gadehuse.nielsen.ART+gadehuse.hemming.ART+gadehuse.pmoller.ART+gadehuse.bispegade.ART+gadehuse.groennegade.ART+gadehuse.rosendahl.ART+gadehuse.fejoe.ART for t in trees if abs(t['xy'][0] - x) + abs(t['xy'][1] - y) < .3]      # trees of a known kind or with red leaves
fountain=[rings(e)[0] for e in el if e.get('tags',{}).get('amenity')=='fountain' and e['type']=='way']

# ---- roads
W={'pedestrian':7,'residential':6.5,'tertiary':8,'unclassified':6.5,'service':3.6,'footway':2.2,'path':2,'primary':9}
roads=[]
for e in el:
    t=e.get('tags',{})
    if e['type']!='way' or 'highway' not in t: continue
    pts=[xy(p) for p in e['geometry']]
    roads.append(dict(pts=pts,hw=t['highway'],name=t.get('name'),surface=t.get('surface'),area=t.get('area')=='yes'))
squares=[(e['tags']['name'],rings(e)[0]) for e in el if e.get('tags',{}).get('place')=='square' and e['type']=='way']

# ---- ground mask image: R = asphalt, G = sett/cobble, R+G = grass (else paving stones)
N=2048; SIZE=560.0
surf=cairo.ImageSurface(cairo.FORMAT_RGB24,N,N); c=cairo.Context(surf)
c.scale(N/SIZE,-N/SIZE); c.translate(SIZE/2,-SIZE/2)
c.set_source_rgb(0,0,0); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
def path(pts):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
c.set_source_rgb(1,0,0)                          # car parks are asphalt
for e in el:
    t=e.get('tags',{})
    if t.get('amenity')=='parking' and e['type']=='way' and t.get('parking') not in('underground','multi-storey','rooftop') and t.get('surface') in(None,'asphalt'): path(rings(e)[0]); c.fill()
for p in gadehuse.ASFALT: path(list(p.exterior.coords)); c.fill()
for pass_ in ('asphalt','sett'):
    for r in roads:
        asph = r['surface']=='asphalt' or (r['surface'] is None and r['hw'] in('residential','tertiary','unclassified','service','primary'))
        sett = r['surface']=='sett'
        if pass_=='asphalt' and asph: c.set_source_rgb(1,0,0)
        elif pass_=='sett' and sett: c.set_source_rgb(0,1,0)
        else: continue
        path(r['pts'])
        if r['area']: c.fill()
        else: c.set_line_width(W.get(r['hw'],3)); c.stroke()
# squares & pedestrian streets = paving stones (black) drawn last on top
c.set_source_rgb(0,0,1)
for n,s in squares: path(s); c.fill()
c.set_source_rgb(0,0,0)
for r in roads:
    if r['hw']=='pedestrian' and r['surface']!='sett':
        path(r['pts'])
        if r['area']: c.fill()
        else: c.set_line_width(17 if r['name']=='Jernbanegade' else 7); c.stroke()
c.set_source_rgb(1,1,0)                          # red + green = grass
for p in gadehuse.LAWNS: path(list(p.exterior.coords)); c.fill()
surf.write_to_png('tex_ground_mask.png')

# ---- stops, snapped to named streets
want=[('Torvet – ved Bjørnebrønden',(6,2),None),
      ('Torvet – nordsiden',(-5,27),None),
      ('Slotsgade',(-46,88),'Slotsgade'),
      ('Hjørnet ved Færgestræde',(-33,10),None),
      ('Færgestræde',(-82,4),'Færgestræde'),
      ('Langgade',(-27,-62),'Langgade'),
      ('Nobelstræde',(-16,75),'Nobelstræde'),
      ('Torvet – østsiden',(34,18),None),
      ('Mod øst A',(88,18),'?'),
      ('Mod øst B',(95,46),'?'),
      ('Østergågade',(50,-42),'?'),
      ('Østergågade ved Hollands Gaard',(70,-78),'?')]
named=[(r['name'],LineString(r['pts'])) for r in roads if r['name'] and not r['area'] and r['hw'] not in('footway','service','path')]
stops=[]
for title,p,nm in want:
    P=Point(p)
    if nm:
        cands=[(l.distance(P),n,l) for n,l in named if nm=='?' or n==nm]
        d,n,l=min(cands,key=lambda z:z[0])
        q=l.interpolate(l.project(P)); p=(q.x,q.y)
        if nm=='?': title=n
        print(title,'snap',round(d,1),n)
    assert not allb.buffer(1.5).contains(Point(p)), title
    stops.append(dict(id=len(stops),title=title,x=round(p[0],2),y=round(p[1],2)))
obst=allb.buffer(-1.5)
for a in stops:
    a['links']=[]
    for b in stops:
        if a is b: continue
        d=math.dist((a['x'],a['y']),(b['x'],b['y']))
        if d<85 and not LineString([(a['x'],a['y']),(b['x'],b['y'])]).intersects(obst): a['links'].append(b['id'])
    print(a['id'],a['title'],(a['x'],a['y']),a['links'])
for a in stops:
    if not a['links']:
        b=min((b for b in stops if b is not a),key=lambda b:math.dist((a['x'],a['y']),(b['x'],b['y'])))
        a['links'].append(b['id']); b['links'].append(a['id']); print('forced',a['title'],'->',b['title'])
for a in stops: print(a['id'],a['title'],a['links'])
json.dump(dict(buildings=bld,trees=trees,fountain=fountain,stops=stops,size=SIZE,
               roads=[dict(pts=r['pts'],name=r['name'],hw=r['hw']) for r in roads if r['name']]),open('scene.json','w'))
allb=unary_union(polys)
print(len(bld),'buildings',len(trees),'trees')
