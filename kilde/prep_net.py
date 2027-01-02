# Traffic network for cars, cyclists and pedestrians in the whole town + parked cars -> net.json
import json, math, random, collections
import numpy as np
from geo import *
import huse, hospital, cykel, grave, gadehuse
from shapely.geometry import Polygon, LineString, Point, box
from shapely.strtree import STRtree
from shapely.ops import unary_union
from shapely.affinity import rotate, translate
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
random.seed(11)
UPID = {216634945, 46188212, 46188214, 46181419, 46188215, 46188206, 39435146, 30610102, 46045264, 46046133, 37974099, 39435147}
el = json.load(open('by_osm.json'))['elements']; T = json.load(open('town.json')); S = json.load(open('scene.json')); RC = T['rc']; UPID |= set(T['upid'])
X0, Y0, X1, Y1 = T['rect']; RECT = box(X0 + 20, Y0 + 20, X1 - 20, Y1 - 20)
CLS = {'primary': 0, 'secondary': 0, 'primary_link': 0, 'trunk': 0, 'tertiary': 1, 'tertiary_link': 1, 'residential': 2, 'unclassified': 2, 'living_street': 2, 'service': 3, 'track': 4, 'cycleway': 5, 'footway': 6, 'path': 6, 'pedestrian': 7}
WID = [9, 7.5, 6, 3.4, 3, 2.6, 1.8, 6]
ways = [e for e in el if e['type'] == 'way' and e.get('tags', {}).get('highway') in CLS and e['tags'].get('area') != 'yes' and (e['tags'].get('tunnel') != 'yes' or e['id'] in grave.OPENED) and len(e['geometry']) > 1 and e['id'] not in huse.OFFGROUND]
use = collections.Counter()
for e in ways:
    for n in set(e['nodes']): use[n] += 1
    use[e['nodes'][0]] += 1; use[e['nodes'][-1]] += 1
# buildings (town + centre)
polys = []; a = T['rings']; i = 0
while i < len(a):
    n = a[i]; i += 1; x = y = 0; r = []
    for _ in range(n): x += a[i]; y += a[i + 1]; i += 2; r.append((x / 10, y / 10))
    polys.append(Polygon(r).buffer(0))
polys += [Polygon(b['ring']).buffer(0) for b in S['buildings']]
tree = STRtree(polys)
near = lambda g, d: [polys[k] for k in tree.query(g.buffer(d)) if polys[k].distance(g) < d]
nid = {}; E = []; CLOSED = unary_union(hospital.CLOSED)
def N(n): return nid.setdefault(n, len(nid))
for e in ways:
    t = e['tags']; c = 5 if e['id'] in gadehuse.oestrealle3.CYKELVEJ else CLS[t['highway']]; P = [xy(p) for p in e['geometry']]; nd = e['nodes']
    if t.get('access') in ('private', 'no') and c >= 3: continue
    ow = t.get('oneway'); rb = t.get('junction') in ('roundabout', 'circular')
    if ow == '-1': P, nd, ow = P[::-1], nd[::-1], 'yes'
    ow = ow == 'yes' or rb
    try: sp = int(t.get('maxspeed', 0))
    except ValueError: sp = 0
    sp = sp or [50, 50, 40, 20, 20, 0, 0, 15][c]
    st = 0
    for k in range(1, len(nd)):
        if use[nd[k]] > 1 or k == len(nd) - 1:
            pts = P[st:k + 1]; ln = LineString(pts)
            if ln.length > 0.6 and all(RECT.contains(Point(p)) for p in pts):
                m = ln.interpolate(0.5, normalized=True); urban = len(near(m, 38)) >= 2 and not (c <= 2 and e['id'] != grave.SOVEJ and ln.intersection(grave.CUT).length > 5)      # people on foot take the paths through the underpass, not the lanes
                left = [g for g in getattr(ln.difference(CLOSED), 'geoms', [ln.difference(CLOSED)]) if g.length > 2] if ln.intersects(CLOSED) else [ln]      # a road closed for building works ends blind on both sides
                for j, g in enumerate(left):
                    end = lambda q, n, m: N(n) if math.dist(q, pts[m]) < .01 else N((e['id'], k, j, m))
                    E.append(dict(sunk=e['id'] in grave.LANES and g.intersection(grave.CUT).length > 5, name=t.get('name', ''), up=e['id'] in UPID or e['id'] in grave.UPEDGE, c=c, ow=ow, sp=sp, a=end(g.coords[0], nd[st], 0), b=end(g.coords[-1], nd[k], -1), ln=g, pts=list(g.simplify(0.15).coords), urban=urban, rb=rb, L=g.length))
            st = k
def scc(ok):                                  # directed edges that can go on for ever without a U-turn or a dead end
    D = [(i, d) for i, e in enumerate(E) if ok(e) for d in ((0,) if e['ow'] else (0, 1))]
    ix = {v: k for k, v in enumerate(D)}; out = collections.defaultdict(list)
    for (i, d) in D: out[E[i]['b'] if d else E[i]['a']].append((i, d))
    r, c = [], []
    for (i, d) in D:
        for v in out[E[i]['a'] if d else E[i]['b']]:
            if v[0] != i: r.append(ix[(i, d)]); c.append(ix[v])
    n, lab = connected_components(coo_matrix((np.ones(len(r)), (r, c)), shape=(len(D), len(D))), directed=True, connection='strong')
    big = collections.Counter(lab).most_common(1)[0][0]
    return {v for v, l in zip(D, lab) if l == big}
car = scc(lambda e: e['c'] <= 2); bike = scc(lambda e: e['c'] in (0, 1, 2, 5) and not e['sunk'])      # cyclists have their own paths through the underpass
km = lambda s: round(sum(E[i]['L'] for i in {i for i, _ in s}) / 1000, 1)
print('edges', len(E), 'nodes', len(nid), '| car km', km(car), '| bike km', km(bike))
# ---- parked cars
cars = []; cell = collections.defaultdict(list); CB = box(-0.95, -2.25, 0.95, 2.25)
drv = [e for e in E if e['c'] <= 3]; dt = STRtree([e['ln'] for e in drv]); LANE = lambda e: WID[e['c']] / 2
def put(x, y, th, own=None, clear=0.9):
    g = translate(rotate(CB, -math.degrees(th), origin=(0, 0)), x, y); k = (int(x // 8), int(y // 8))
    if not RECT.contains(g) or near(g, 0.35): return False
    if huse.NOSTOP.contains(Point(x, y)) or cykel.NOSTOP.contains(Point(x, y)) or grave.CUT.contains(Point(x, y)): random.randrange(1 << 16); return False
    for i in range(-1, 2):
        for j in range(-1, 2):
            if any(g.distance(q) < 0.45 for q in cell[(k[0] + i, k[1] + j)]): return False
    for q in dt.query(g.buffer(8)):
        o = drv[q]
        if o is own: continue
        if o['ln'].distance(g) < LANE(o) * clear: return False
    cell[k].append(g); cars.append((x, y, th, random.randrange(1 << 16))); return True
for e in E:
    if e['c'] != 2 or not e['urban'] or e['rb'] or e['L'] < 34: continue
    ln = e['ln']; mid = ln.interpolate(.5, normalized=True); cen = math.hypot(mid.x, mid.y) < RC + 8
    if cen and not e['ow']: continue
    side = 1 if random.random() < .5 or e['ow'] else -1; s = 12 + random.random() * 6; dens = 0.62 if cen else random.choice([.12, .25, .4, .5])
    while s < e['L'] - 12:
        if random.random() < dens:
            p, q = ln.interpolate(s - 1), ln.interpolate(s + 1); th = math.atan2(q.x - p.x, q.y - p.y); o = (2.8 if cen else 2.95) * side
            c0 = ln.interpolate(s); x, y = c0.x + math.cos(th) * o, c0.y - math.sin(th) * o
            if not cen or not near(Point(c0.x + math.cos(th) * 3.6 * side, c0.y - math.sin(th) * 3.6 * side), 1.0): put(x, y, th + (0 if side > 0 else math.pi), own=e)
        s += 6.1 + random.random() * .8
ns = len(cars)
for e in el:
    if e.get('tags', {}).get('amenity') != 'parking' or e['type'] != 'way' or len(e['geometry']) < 4 or e['tags'].get('parking') in ('underground', 'multi-storey'): continue
    p = Polygon([xy(q) for q in e['geometry']]).buffer(0)
    if p.is_empty or p.geom_type != 'Polygon' or p.area < 60: continue
    c = list(p.exterior.coords); k = max(range(len(c) - 1), key=lambda i: math.dist(c[i], c[i + 1])); an = math.atan2(c[k + 1][1] - c[k][1], c[k + 1][0] - c[k][0])
    R = rotate(p, -math.degrees(an), origin=(0, 0)); x0, y0, x1, y1 = R.bounds; fill = random.uniform(.35, .7)
    rows = []; y = y0 + 2.8; k = 0
    while y < y1 - 2.2: rows.append(y); y += 5.2 if k % 2 else 11.4; k += 1
    ca, sa = math.cos(an), math.sin(an)
    for r, y in enumerate(rows):
        x = x0 + 1.6
        while x < x1 - 1.4:
            if random.random() < fill and not huse.NOPARK.contains(Point(x * ca - y * sa, x * sa + y * ca)) and R.contains(box(x - 1, y - 2.1, x + 1, y + 2.1)): put(x * ca - y * sa, x * sa + y * ca, math.atan2(-sa, ca) + (math.pi if random.random() < .5 else 0), clear=.75)
            x += 2.65
for x, y, s_ in huse.CARS:                          # marked bays read off Street View
    if random.random() < .7: put(x, y, huse.CAR_DIR, clear=.75)
KIA_ = [(-73 + .924 * u - .383 * v, -413.5 + .383 * u + .924 * v, math.atan2(-.383, .924) + (0 if v > 0 else math.pi)) for v in (2.6, -2.9) for u in [2 + i * 2.9 for i in range(8)] if (i_ := int(u * 7 + v * 5)) % 6]      # cars for sale in the yard of the Kia dealer, Havnepladsen 2
for x, y, th in huse.roof_cars() + huse.yard_cars() + KIA_: cars.append((x, y, th, random.randrange(1 << 16)))      # the roof of Kvickly
cars = [c for c in cars if not (gadehuse.oestrealle2.EGNE.contains(Point(c[0], c[1])) or gadehuse.oestrealle3.EGNE.contains(Point(c[0], c[1])) or gadehuse.oestrealle4.EGNE.contains(Point(c[0], c[1])) or gadehuse.hansd.EGNE.contains(Point(c[0], c[1])) or gadehuse.finsens.EGNE.contains(Point(c[0], c[1])) or gadehuse.freuchen.EGNE.contains(Point(c[0], c[1])) or gadehuse.groenland.EGNE.contains(Point(c[0], c[1])) or gadehuse.norgesvej.EGNE.contains(Point(c[0], c[1])) or gadehuse.finland.EGNE.contains(Point(c[0], c[1])) or gadehuse.island.EGNE.contains(Point(c[0], c[1])) or gadehuse.tesdorpf.EGNE.contains(Point(c[0], c[1])) or gadehuse.roald.EGNE.contains(Point(c[0], c[1])) or gadehuse.nansen.EGNE.contains(Point(c[0], c[1])) or gadehuse.jesjessen.EGNE.contains(Point(c[0], c[1])) or gadehuse.jesjessen2.EGNE.contains(Point(c[0], c[1])) or gadehuse.jesjessen3.EGNE.contains(Point(c[0], c[1])) or gadehuse.kringel.EGNE.contains(Point(c[0], c[1])) or gadehuse.kringel2.EGNE.contains(Point(c[0], c[1])) or gadehuse.aage2.EGNE.contains(Point(c[0], c[1])) or gadehuse.tvaer3.EGNE.contains(Point(c[0], c[1])) or gadehuse.noerre.EGNE.contains(Point(c[0], c[1])) or gadehuse.noerre2.EGNE.contains(Point(c[0], c[1])) or gadehuse.soender.EGNE.contains(Point(c[0], c[1])) or gadehuse.engboul2.EGNE.contains(Point(c[0], c[1])) or gadehuse.engboul3.EGNE.contains(Point(c[0], c[1])) or gadehuse.engboul4.EGNE.contains(Point(c[0], c[1])) or gadehuse.nbouley.EGNE.contains(Point(c[0], c[1])) or gadehuse.nbouley2.EGNE.contains(Point(c[0], c[1])) or gadehuse.nbouley3.EGNE.contains(Point(c[0], c[1])) or gadehuse.nbouley4.EGNE.contains(Point(c[0], c[1])) or gadehuse.nybro.EGNE.contains(Point(c[0], c[1])) or gadehuse.toldbod.EGNE.contains(Point(c[0], c[1])) or gadehuse.stengade.EGNE.contains(Point(c[0], c[1])) or gadehuse.slotsport.EGNE.contains(Point(c[0], c[1])) or gadehuse.moelle.EGNE.contains(Point(c[0], c[1])) or gadehuse.tinghus.EGNE.contains(Point(c[0], c[1])) or gadehuse.skovboul.EGNE.contains(Point(c[0], c[1])) or gadehuse.thorsen.EGNE.contains(Point(c[0], c[1])) or gadehuse.thorsen2.EGNE.contains(Point(c[0], c[1])) or gadehuse.baagoe.EGNE.contains(Point(c[0], c[1])) or gadehuse.brorson.EGNE.contains(Point(c[0], c[1])) or gadehuse.ingemann.EGNE.contains(Point(c[0], c[1])) or gadehuse.hoest.EGNE.contains(Point(c[0], c[1])) or gadehuse.hpjens.EGNE.contains(Point(c[0], c[1])) or gadehuse.nielsen.EGNE.contains(Point(c[0], c[1])) or gadehuse.hemming.EGNE.contains(Point(c[0], c[1])) or gadehuse.pmoller.EGNE.contains(Point(c[0], c[1])) or gadehuse.fejoe.EGNE.contains(Point(c[0], c[1])) or gadehuse.bispegade.EGNE.contains(Point(c[0], c[1])) or gadehuse.groennegade.EGNE.contains(Point(c[0], c[1])) or gadehuse.rosendahl.EGNE.contains(Point(c[0], c[1])) or gadehuse.raadhusgaarden.EGNE.contains(Point(c[0], c[1])) or gadehuse.oesterbrogade7.EGNE.contains(Point(c[0], c[1])) or gadehuse.fromsgade.EGNE.contains(Point(c[0], c[1])) or gadehuse.sukker.EGNE.contains(Point(c[0], c[1])) or gadehuse.gedservej2.EGNE.contains(Point(c[0], c[1])) or gadehuse.gedservej3.EGNE.contains(Point(c[0], c[1])) or gadehuse.gedservej4.EGNE.contains(Point(c[0], c[1])) or gadehuse.gedservej5.EGNE.contains(Point(c[0], c[1])) or gadehuse.gedservej6.EGNE.contains(Point(c[0], c[1])) or gadehuse.gedservej7.EGNE.contains(Point(c[0], c[1])) or gadehuse.gedservej8.EGNE.contains(Point(c[0], c[1])))] + gadehuse.raadhusgaarden.CARS + gadehuse.oesterbrogade7.CARS + gadehuse.fromsgade.CARS + gadehuse.sukker.CARS + gadehuse.gedservej2.CARS + gadehuse.gedservej3.CARS + gadehuse.gedservej4.CARS + gadehuse.gedservej5.CARS + gadehuse.gedservej6.CARS + gadehuse.gedservej7.CARS + gadehuse.gedservej8.CARS + gadehuse.solvej.CARS + gadehuse.solvej2.CARS + gadehuse.oestrealle.CARS + gadehuse.oestrealle2.CARS + gadehuse.oestrealle3.CARS + gadehuse.oestrealle4.CARS + gadehuse.hansd.CARS + gadehuse.finsens.CARS + gadehuse.freuchen.CARS+gadehuse.groenland.CARS+gadehuse.norgesvej.CARS+gadehuse.finland.CARS+gadehuse.island.CARS+gadehuse.tesdorpf.CARS+gadehuse.roald.CARS+gadehuse.nansen.CARS+gadehuse.jesjessen.CARS+gadehuse.jesjessen2.CARS+gadehuse.jesjessen3.CARS+gadehuse.kringel.CARS+gadehuse.kringel2.CARS+gadehuse.aage2.CARS+gadehuse.tvaer3.CARS+gadehuse.noerre.CARS+gadehuse.engboul2.CARS + gadehuse.nbouley.CARS+gadehuse.nbouley2.CARS+gadehuse.nbouley3.CARS+gadehuse.nbouley4.CARS+gadehuse.nybro.CARS+gadehuse.toldbod.CARS+gadehuse.slotsport.CARS + gadehuse.moelle.CARS + gadehuse.tinghus.CARS + gadehuse.skovboul.CARS + gadehuse.thorsen.CARS + gadehuse.thorsen2.CARS + gadehuse.baagoe.CARS+gadehuse.brorson.CARS+gadehuse.ingemann.CARS+gadehuse.hoest.CARS+gadehuse.hpjens.CARS+gadehuse.nielsen.CARS+gadehuse.hemming.CARS+gadehuse.pmoller.CARS+gadehuse.bispegade.CARS+gadehuse.groennegade.CARS+gadehuse.rosendahl.CARS+gadehuse.fejoe.CARS+gadehuse.engboul3.CARS        # the marked bays behind Dronningensgade
dm_ = lambda v: int(round(v * 10)); dm2 = lambda v: round(v, 2)
# ---- signal-controlled junctions (signaler_osm.json: every node in OpenStreetMap with traffic lights). Centre, radius of the core where the streams cross, and phase offset in seconds
SIGJ = [('Brovejen/Vesterskovvej/Engboulevarden', 598, 17, 17, 0), ('Brovejen/Nørregade/Banegårdspladsen', 578, -100, 17, 0), ('Østerbrogade/Nygade/Tværgade/Voldgade', 309, -295, 6, 5), ('Brovejen/Højbrogade', 490, -330, 11, 20),
        ('Brovejen/Fejøgade', 202, -772, 12, 9), ('Fejøgade/Prinsholmvej', 151, -729, 5, 9), ('Engboulevarden/Vestensborg Alle', 82, 349, 5, 14), ('Gaabensevej/Nybrogade', -23, 645, 5, 26), ('Gaabensevej/Stubbekøbingvej', -20, 687, 5, 26),
        ('Gaabensevej/Hammerlodden/Ejegodvej', -30, 1353, 5, 3), ('Gaabensevej/Nordre Ringvej/Parkvej', -8, 1684, 5, 17), ('Skovalleen/Merkurs Plads', 838, 800, 5, 8), ('Vesterskovvej/Grønnegårdsvej/Rosendahlsgade', 938, -140, 5, 11), ('Vesterskovvej/Østre Alle', 1280, -217, 13, 22),
        ('Østerbrogade/Enighedsvej', 1134, -806, 5, 2), ('Enighedsvej/Gedservej', 1090, -1112, 5, 29), ('Østerbrogade/Gedser Landevej/Kringelborg Alle', 1643, -905, 5, 13), ('Brovejen/Guldborgsundcentret', -1054, -1085, 34, 6), ('Brovejen/Eggertsvej/Engmosevej', -1288, -1070, 13, 6), ('Brovejen/Sakskøbingvej/Linde Alle', -2110, -1094, 17, 0)]
NOZEB = {'Brovejen/Højbrogade', 'Brovejen/Fejøgade', 'Brovejen/Guldborgsundcentret'}      # no zebra crossing over Brovejen itself (Street View, autumn 2025)
GREENP = {'Brovejen/Vesterskovvej/Engboulevarden', 'Brovejen/Nørregade/Banegårdspladsen', 'Brovejen/Fejøgade', 'Vesterskovvej/Østre Alle'}   # dark green posts there, galvanised ones elsewhere
SN = [(n['kind'], xy(n)) for n in json.load(open('signaler_osm.json'))['nodes'] if n['kind'] in ('signal', 'crossing')]
nxy = {}
for e in E: nxy[e['a']], nxy[e['b']] = e['ln'].coords[0], e['ln'].coords[-1]
CE = [i for i, e in enumerate(E) if e['c'] <= 2]; TRIMC = [8, 7, 6.5]; POFF = [5.55, 4.85, 4.4]; sig = []
adist = lambda a, b: abs(math.atan2(math.sin(a - b), math.cos(a - b)))
def lane_free(x, y, m): return all(E[i]['ln'].distance(Point(x, y)) > WID[E[i]['c']] / 2 + m for i in near_e)
for name, cx, cy, R, off in SIGJ:
    core = {n for i in CE for n in (E[i]['a'], E[i]['b']) if math.dist(nxy[n], (cx, cy)) <= R}; assert core, name
    ap = []                                                   # (edge, comes in, goes out, line from the core outwards)
    for i in CE:
        e = E[i]; ia, ib = e['a'] in core, e['b'] in core
        if ia != ib: c = list(e['ln'].coords); ap.append((i, ib or not e['ow'], ia or not e['ow'], LineString(c if ia else c[::-1])))
    near_e = [i for i in CE if E[i]['ln'].distance(Point(cx, cy)) < 70]
    brg = lambda l: (lambda p, q: math.atan2(q.y - p.y, q.x - p.x))(l.interpolate(min(6, l.length * .3)), l.interpolate(min(22, l.length)))
    arms = []
    for a in ap:
        b = brg(a[3]); m = [r for r in arms if adist(r['b'], b) < .6 and Point(r['ap'][0][3].coords[0]).distance(Point(a[3].coords[0])) < 26]
        if m: r = m[0]; r['ap'].append(a); r['b'] = math.atan2(sum(math.sin(brg(q[3])) for q in r['ap']), sum(math.cos(brg(q[3])) for q in r['ap']))
        else: arms.append(dict(b=b, ap=[a]))
    best = None                                               # two phases: arms that lie opposite each other run together
    for mask in range(1, 2 ** (len(arms) - 1)):
        g = [mask >> k & 1 for k in range(len(arms))]; cost = 0
        for v in (0, 1):
            q = [r['b'] for r, w in zip(arms, g) if w == v]; cost += .9 * (len(q) == 1) + 3 * max(0, len(q) - 2) + sum((math.pi - adist(q[i], q[j])) for i in range(len(q)) for j in range(i))
        if best is None or cost < best[0]: best = (cost, g)
    for r, g in zip(arms, best[1]): r['g'] = g
    if min(E[a[0]]['c'] for r in arms if r['g'] == 0 for a in r['ap']) > min(E[a[0]]['c'] for r in arms if r['g'] == 1 for a in r['ap']) or (sum(E[a[0]]['c'] for r in arms if r['g'] == 0 for a in r['ap']) / sum(len(r['ap']) for r in arms if r['g'] == 0) > sum(E[a[0]]['c'] for r in arms if r['g'] == 1 for a in r['ap']) / sum(len(r['ap']) for r in arms if r['g'] == 1)):
        for r in arms: r['g'] = 1 - r['g']                    # phase 0 is the main road
    J = dict(name=name, p=[cx, cy], off=off, green=int(name in GREENP), st=[], heads=[], poles=[], bars=[], lines=[]); rep = []
    for r in arms:
        u = (math.cos(r['b']), math.sin(r['b'])); v = (-u[1], u[0]); pr = lambda p: (p[0] - cx) * u[0] + (p[1] - cy) * u[1]; la = lambda p: (p[0] - cx) * v[0] + (p[1] - cy) * v[1]
        at_ = lambda l, S_: next((l.interpolate(k / 4) for k in range(int(l.length * 4) + 1) if pr(l.interpolate(k / 4).coords[0]) >= S_), l.interpolate(1, normalized=True))
        S_ = None; ins = [a for a in r['ap'] if a[1]]; r['ins'] = ins
        need = max(pr(a[3].interpolate(min(TRIMC[E[a[0]]['c']] + .3, a[3].length * .6)).coords[0]) for a in r['ap'])      # beyond the curve of the turning cars
        for kind, add in (('signal', 0), ('crossing', 3.2)):
            c = [pr(p) + add for k_, p in SN if k_ == kind for a in ins if a[3].distance(Point(p)) < 2.5 and 1.5 < a[3].project(Point(p)) < 40]
            if c and S_ is None: S_ = min(c); src = kind
        if S_ is None: S_ = need + 4; src = 'guess'
        S_ = max(S_, need + (0 if src != 'guess' else 0)); r['S'] = S_; rep.append((round(math.degrees(r['b'])), r['g'], src, round(S_, 1), [E[a[0]]['c'] for a in ins], len(r['ap'])))
        iv = sorted((la(at_(a[3], S_).coords[0]) - WID[E[a[0]]['c']] / 2, la(at_(a[3], S_).coords[0]) + WID[E[a[0]]['c']] / 2, a[1]) for a in r['ap']); un = []
        for x0, x1, inn in iv:
            if un and x0 < un[-1][1] + .6: un[-1][1] = max(un[-1][1], x1); un[-1][2] |= inn
            else: un.append([x0, x1, inn])
        P = lambda s, l: (cx + u[0] * s + v[0] * l, cy + u[1] * s + v[1] * l); th = math.atan2(u[0], u[1])
        zeb = not (name in NOZEB and min(E[a[0]]['c'] for a in r['ap']) == 0); tall = int(min(E[a[0]]['c'] for a in r['ap']) == 0 or name == 'Vesterskovvej/Østre Alle' and r['g'] == 0)
        for x0, x1, _ in un if zeb else ():                                  # zebra crossing between the stop line and the junction
            k = math.ceil(x0 + .4)
            while k < x1 - .4: J['bars'] += [*P(S_ - 2.4, k), th]; k += 1
        for a in ins:
            i = a[0]; w = WID[E[i]['c']] / 2; q = at_(a[3], S_); s = a[3].project(q); L_ = E[i]['L']; d = 0 if E[i]['b'] in core else 1; J['st'] += [i, d, dm_(L_ - s), r['g'], 3]
            l0 = la(q.coords[0]); lo, hi = (l0 - w + .3, l0 + w - .3) if E[i]['ow'] else (l0 + .15, l0 + w - .3); J['lines'] += [*P(S_, (lo + hi) / 2), th, hi - lo]
        def pole(l, side, car, ped):
            if not (car or ped): return True
            for out_, k in [(o_, k) for o_ in (0, 1.0, 1.6, 2.2) for k in range(0, 56)]:                         # behind a raised cycle track, never on it
                x, y = P(S_ - .3 + (k // 2) * .3 * (1 if k % 2 else -1), l + side * (.45 + out_ + (k % 5) * .12))
                if lane_free(x, y, .35) and not near(Point(x, y), .2) and not cykel.TRACKBED.contains(Point(x, y)): break
            else: return False
            J['poles'] += [x, y, tall if car else 0]
            if car: J['heads'] += [x, y, th, 2 if tall else 0, r['g']]
            if ped: J['heads'] += [x, y, th + (math.pi / 2 if side > 0 else -math.pi / 2) , 1, 1 - r['g']]      # looks across the street
            return True
        ok_ = [pole(un[-1][1], 1, bool(ins), zeb), pole(un[0][0], -1, bool(ins) and len(un) == 1, zeb)]
        for (a0, a1, _), (b0, b1, inn) in zip(un, un[1:]):
            if ins and b0 - a1 > 1.0: x, y = P(S_ - .3, (a1 + b0) / 2); J['poles'] += [x, y, tall]; J['heads'] += [x, y, th, 2 if tall else 0, r['g']]
        if not all(ok_): print('  no room for a pole', name, rep[-1])
        # pedestrians along the street: they wait where the pavement meets another arm
        oth = [E[a[0]] for q in arms if q is not r for a in q['ap']]
        for a in r['ap']:
            i = a[0]; l = a[3]; d = 0 if E[i]['b'] in core else 1; o = POFF[E[i]['c']]
            for sd in (1, -1):                                # right (+) and left (-) of the walking direction, which is inwards
                s = min(l.length, 30)
                while s > .5:
                    p, q = l.interpolate(max(0, s - .5)), l.interpolate(s + .5); L_ = math.dist(p.coords[0], q.coords[0]) or 1; tx, ty = (p.x - q.x) / L_, (p.y - q.y) / L_; m = l.interpolate(s); X = Point(m.x + ty * o * sd, m.y - tx * o * sd)
                    if any(f['ln'].distance(X) < WID[f['c']] / 2 + .5 for f in oth): break
                    s -= .25
                J['st'] += [i, d, dm_(E[i]['L'] - s - .3), r['g'], 4 if sd > 0 else 8]
    # paths and cycle tracks that cross one of the arms
    for i, e in enumerate(E):
        if e['c'] not in (5, 6, 7) or e['ln'].distance(Point(cx, cy)) > max(r['S'] for r in arms) + 10: continue
        for d in ((0,) if e['ow'] else (0, 1)):
            l = e['ln'] if d == 0 else LineString(list(e['ln'].coords)[::-1]); was = True; s = 0
            while s < l.length:
                p = l.interpolate(s); hit_ = [r for r in arms for a in r['ap'] if a[3].distance(p) < WID[E[a[0]]['c']] / 2 + .3 and a[3].project(p) < r['S'] + 10]
                if hit_ and not was:
                    f = l.interpolate(min(l.length, s + 1.5)); r = hit_[0]; al = abs((f.x - p.x) * math.cos(r['b']) + (f.y - p.y) * math.sin(r['b'])) / (p.distance(f) or 1)
                    if al < .75: J['st'] += [i, d, dm_(s - .4), 1 - r['g'], 14]
                was = bool(hit_); s += .25
    J['poles'] = [dm2(v) for v in J['poles']]; J['bars'] = [dm2(v) for v in J['bars']]; J['lines'] = [dm2(v) for v in J['lines']]; J['heads'] = [dm2(v) for v in J['heads']]; sig.append(J)
    print('signals', name, 'arms (bearing, phase, stop line from, distance, lanes in, parts)', rep, 'poles', len(J['poles']) // 3)
    n0 = len(cars); ns -= sum(1 for c in cars[:ns] if math.dist(c[:2], (cx, cy)) < 40 and any(a[3].distance(Point(c[:2])) < 4.5 and a[3].project(Point(c[:2])) < 24 for r in arms for a in r['ap']))
    cars[:] = [c for k, c in enumerate(cars) if not (math.dist(c[:2], (cx, cy)) < 40 and any(a[3].distance(Point(c[:2])) < 4.5 and a[3].project(Point(c[:2])) < 24 for r in arms for a in r['ap']))]
print('parked: street', ns, 'lots', len(cars) - ns, 'in centre', sum(math.hypot(c[0], c[1]) < RC for c in cars))
# ---- street name signs: at every junction where two named streets meet, one plate per arm of each street (post on the corner, or on the wall where the houses stand right at the road)
ROADN = {e['name'] for e in E if e['name'] and e['c'] not in (5, 6)}      # a cycle track or footway that shares its road's name gets no sign of its own
sarm = collections.defaultdict(list); npos = {}
for i, e in enumerate(E):
    if not e['name'] or e['c'] in (5, 6) and e['name'] in ROADN: continue
    for n, ln_ in ((e['a'], e['ln']), (e['b'], LineString(list(e['ln'].coords)[::-1]))):
        p, q = ln_.coords[0], ln_.interpolate(min(9, ln_.length)).coords[0]; npos[n] = p
        sarm[n].append((e['name'], math.atan2(q[0] - p[0], q[1] - p[1]), e['c'], e['b'] if n == e['a'] else e['a'], e['L']))
clus = []
for n in sorted(n for n in sarm if len({a[0] for a in sarm[n]}) > 1):
    c = next((c for c in clus if math.dist(npos[c[0]], npos[n]) < 20), None)
    if c: c.append(n)
    else: clus.append([n])
road_ix = [i for i, e in enumerate(E) if e['c'] <= 4]; rt = STRtree([E[i]['ln'] for i in road_ix])
poles_ = [(J['poles'][k], J['poles'][k + 1]) for J in sig for k in range(0, len(J['poles']), 3)]
def onroad(x, y, m): p = Point(x, y); return any(E[road_ix[k]]['ln'].distance(p) < WID[E[road_ix[k]]['c']] / 2 + m for k in rt.query(p.buffer(8)))
signs = []; nwall = nskip = 0
def taken(x, y): return any(math.dist((x, y), (a[0], a[1])) < 1.6 for a in signs) or any(math.dist((x, y), q) < .9 for q in poles_)
def hang(c, only=None):
    global nwall, nskip
    byname = collections.defaultdict(list)
    for n in c:
        for name, th, cl, other, L in sarm[n]:
            if not (other in c and L < 22): byname[name].append((th, cl, npos[n]))
    for name, arms in sorted(byname.items()):
        if only and name != only: continue
        picked = []
        for a in sorted(arms, key=lambda a: a[1]):                  # the widest first
            if all(adist(a[0], b[0]) > 1.2 for b in picked) and len(picked) < 2: picked.append(a)
        half = (.16 * len(name) + .2) / 2
        for th, cl, (jx, jy) in picked:
            ux, uy = math.sin(th), math.cos(th); w = WID[cl] / 2
            off = (2.7, 2.3, 1.9) if cl == 7 else (w + .65, w + 1.1, w + .4) + (w + 2.6, w + 3.0, w + 2.3)      # the last three: behind a raised cycle track
            def free(x, y):
                if -97 < x < -89 and 262 < y < 280: return False             # the road mouth at Vandmoellestraede's square
                if onroad(x, y, .3) and cl != 7 or taken(x, y) or near(Point(x, y), .2) or cykel.TRACKBED.contains(Point(x, y)): return False
                return all(not near(Point(x + ux * k, y + uy * k), .08) and (cl == 7 or not onroad(x + ux * k, y + uy * k, .05)) for k in (-half, half))
            spot = next(((x, y) for s in [2 + .5 * k for k in range(29)] for o in off for sd in (1, -1) for x, y in [(jx + ux * s + uy * o * sd, jy + uy * s - ux * o * sd)] if free(x, y)), None)
            if spot: signs.append((spot[0], spot[1], th, name, 0)); continue
            best = None                                              # no room for a post: flat on the nearest house wall
            for sd in (1, -1):
                P_ = Point(jx + ux * 7 + uy * (w + .5) * sd, jy + uy * 7 - ux * (w + .5) * sd)
                for g in near(P_, 4):
                    b = g.exterior; d = b.project(P_); q = b.interpolate(d); a_, b_ = b.interpolate(max(0, d - .4)), b.interpolate(min(b.length, d + .4))
                    tx, ty = b_.x - a_.x, b_.y - a_.y; l = math.hypot(tx, ty) or 1; nx, ny = ty / l, -tx / l
                    if g.contains(Point(q.x + nx * .2, q.y + ny * .2)): nx, ny = -nx, -ny
                    x, y = q.x + nx * .09, q.y + ny * .09
                    if not taken(x, y) and not onroad(x, y, -.2) and (best is None or P_.distance(q) < best[0]): best = (P_.distance(q), x, y, math.atan2(tx, ty))
            if best: signs.append((best[1], best[2], best[3], name, 1)); nwall += 1
            else: nskip += 1
for c in clus: hang(c)
meet = collections.Counter(n for e in E for n in (e['a'], e['b']))
for name in sorted({a[0] for l in sarm.values() for a in l} - {a[3] for a in signs}):      # streets that only meet unnamed roads (or none at all): a sign where one comes in
    ns_ = sorted((n for n in sarm if any(a[0] == name for a in sarm[n])), key=lambda n: (meet[n] < 2, meet[n] < 3))
    for n in ns_:
        hang([n], name)
        if any(a[3] == name for a in signs): break
signs = [a for a in signs if not any(a[3] == n and math.dist(a[:2], (x, y)) < r for x, y, n, r in gadehuse.finland.SKILTE + gadehuse.tesdorpf.SKILTE + gadehuse.hpjens.SKILTE+gadehuse.nielsen.SKILTE+gadehuse.hemming.SKILTE+gadehuse.pmoller.SKILTE+gadehuse.bispegade.SKILTE+gadehuse.groennegade.SKILTE+gadehuse.rosendahl.SKILTE+gadehuse.fejoe.SKILTE)] + [(*a, 0) for a in gadehuse.hpjens.NYSKILT + gadehuse.nielsen.NYSKILT+gadehuse.hemming.NYSKILT+gadehuse.pmoller.NYSKILT+gadehuse.bispegade.NYSKILT+gadehuse.groennegade.NYSKILT+gadehuse.rosendahl.NYSKILT+gadehuse.fejoe.NYSKILT]
print('name signs', len(signs), 'on walls', nwall, 'no room', nskip, 'junctions', len(clus), 'streets signed', len({a[3] for a in signs}), 'of', len({e['name'] for e in E if e['name']}))
dm = lambda v: int(round(v * 10)); out = []
for i, e in enumerate(E):
    f = e['ow'] | ((i, 0) in car) << 1 | ((i, 1) in car) << 2 | ((i, 0) in bike) << 3 | ((i, 1) in bike) << 4 | e['urban'] << 5 | e['rb'] << 6 | e['up'] << 7
    out += [e['c'], int(f), e['sp'], e['a'], e['b'], len(e['pts'])]; px = py = 0
    for x, y in e['pts']: out += [dm(x) - px, dm(y) - py]; px, py = dm(x), dm(y)
NAMES = sorted({e['name'] for e in E}); NI = {n: i for i, n in enumerate(NAMES)}
json.dump(dict(signs=[v for x, y, th, name, wall in signs for v in (dm2(x), dm2(y), dm2(th), NI[name], wall)], names=NAMES, en=[NI[e['name']] for e in E], sig=sig, edges=out, nn=len(nid), parked=[v for x, y, th, r in cars for v in (dm(x), dm(y), int(round(th * 100)), r)]), open('net.json', 'w'), separators=(',', ':'))
import os; print(os.path.getsize('net.json') // 1024, 'KB')
