# Traffic network for cars, cyclists and pedestrians in the whole town + parked cars -> net.json
import json, math, random, collections
import numpy as np
from geo import *
import huse
from shapely.geometry import Polygon, LineString, Point, box
from shapely.strtree import STRtree
from shapely.affinity import rotate, translate
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
random.seed(11)
UPID = {216634945, 46188212, 46188214, 46181419, 46188215, 46188206, 39435146, 30610102, 46045264, 46046133, 37974099, 39435147}
el = json.load(open('by_osm.json'))['elements']; T = json.load(open('town.json')); S = json.load(open('scene.json')); RC = T['rc']; UPID |= set(T['upid'])
X0, Y0, X1, Y1 = T['rect']; RECT = box(X0 + 20, Y0 + 20, X1 - 20, Y1 - 20)
CLS = {'primary': 0, 'secondary': 0, 'primary_link': 0, 'trunk': 0, 'tertiary': 1, 'tertiary_link': 1, 'residential': 2, 'unclassified': 2, 'living_street': 2, 'service': 3, 'track': 4, 'cycleway': 5, 'footway': 6, 'path': 6, 'pedestrian': 7}
WID = [9, 7.5, 6, 3.4, 3, 2.6, 1.8, 6]
ways = [e for e in el if e['type'] == 'way' and e.get('tags', {}).get('highway') in CLS and e['tags'].get('area') != 'yes' and e['tags'].get('tunnel') != 'yes' and len(e['geometry']) > 1 and e['id'] not in huse.OFFGROUND]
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
nid = {}; E = []
def N(n): return nid.setdefault(n, len(nid))
for e in ways:
    t = e['tags']; c = CLS[t['highway']]; P = [xy(p) for p in e['geometry']]; nd = e['nodes']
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
                m = ln.interpolate(0.5, normalized=True); urban = len(near(m, 38)) >= 2
                E.append(dict(up=e['id'] in UPID, c=c, ow=ow, sp=sp, a=N(nd[st]), b=N(nd[k]), ln=ln, pts=list(ln.simplify(0.15).coords), urban=urban, rb=rb, L=ln.length))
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
car = scc(lambda e: e['c'] <= 2); bike = scc(lambda e: e['c'] in (0, 1, 2, 5))
km = lambda s: round(sum(E[i]['L'] for i in {i for i, _ in s}) / 1000, 1)
print('edges', len(E), 'nodes', len(nid), '| car km', km(car), '| bike km', km(bike))
# ---- parked cars
cars = []; cell = collections.defaultdict(list); CB = box(-0.95, -2.25, 0.95, 2.25)
drv = [e for e in E if e['c'] <= 3]; dt = STRtree([e['ln'] for e in drv]); LANE = lambda e: WID[e['c']] / 2
def put(x, y, th, own=None, clear=0.9):
    g = translate(rotate(CB, -math.degrees(th), origin=(0, 0)), x, y); k = (int(x // 8), int(y // 8))
    if not RECT.contains(g) or near(g, 0.35): return False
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
for x, y, th in huse.roof_cars() + huse.yard_cars(): cars.append((x, y, th, random.randrange(1 << 16)))      # the roof of Kvickly
print('parked: street', ns, 'lots', len(cars) - ns, 'in centre', sum(math.hypot(c[0], c[1]) < RC for c in cars))
dm = lambda v: int(round(v * 10)); out = []
for i, e in enumerate(E):
    f = e['ow'] | ((i, 0) in car) << 1 | ((i, 1) in car) << 2 | ((i, 0) in bike) << 3 | ((i, 1) in bike) << 4 | e['urban'] << 5 | e['rb'] << 6 | e['up'] << 7
    out += [e['c'], int(f), e['sp'], e['a'], e['b'], len(e['pts'])]; px = py = 0
    for x, y in e['pts']: out += [dm(x) - px, dm(y) - py]; px, py = dm(x), dm(y)
json.dump(dict(edges=out, nn=len(nid), parked=[v for x, y, th, r in cars for v in (dm(x), dm(y), int(round(th * 100)), r)]), open('net.json', 'w'), separators=(',', ':'))
import os; print(os.path.getsize('net.json') // 1024, 'KB')
