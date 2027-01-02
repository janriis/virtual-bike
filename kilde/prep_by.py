# Prepares the whole-town layer (everything outside the detailed centre around Torvet):
# town.json (buildings, roads, water, trees as compact integer arrays in decimetres) + tex_land.png (land-use colours).
import json, math, hashlib, random
from geo import *
from shapely.geometry import Polygon, LineString, Point, box, MultiPolygon, MultiLineString
from shapely.ops import unary_union, polygonize, linemerge, substring
from shapely.prepared import prep
from shapely.strtree import STRtree
import cairocffi as cairo
import huse
import cykel
import grave

random.seed(7)
el = json.load(open('by_osm.json'))['elements']
S = json.load(open('scene.json'))
RC = 238.0                                    # radius of the detailed centre model (its own ground mask and buildings rule inside)
X0, X1 = (11.828 - LON0) * MX, (11.920 - LON0) * MX
Y0, Y1 = (54.738 - LAT0) * MY, (54.800 - LAT0) * MY
RECT = box(X0, Y0, X1, Y1); DISC = Point(0, 0).buffer(RC, 64)
def h(i, salt=''): return int(hashlib.md5(f'{i}{salt}'.encode()).hexdigest()[:8], 16) / 0xffffffff
dm = lambda v: int(round(v * 10))
def enc(pts):                                  # delta-encoded decimetres: [n, x0, y0, dx, dy, ...]
    o = [len(pts)]; px = py = 0
    for x, y in pts:
        ax, ay = dm(x), dm(y); o += [ax - px, ay - py]; px, py = ax, ay
    return o
def polys_of(e):
    out = []
    for r in rings(e):
        if len(r) >= 4 and r[0] == r[-1]:
            p = Polygon(r)
            if not p.is_valid: p = p.buffer(0)
            if not p.is_empty: out.append(p)
    return out
def tagged(key, vals=None, types=('way', 'relation')):
    for e in el:
        t = e.get('tags', {})
        if e['type'] in types and key in t and (vals is None or t[key] in vals): yield e

# ------------------------------------------------------------------ land / sea from the coastline ways
coast = [LineString([xy(p) for p in e['geometry']]) for e in tagged('natural', ('coastline',), ('way',)) if len(e['geometry']) > 1 and e['geometry'][0] != e['geometry'][-1]]
islands = [Polygon([xy(p) for p in e['geometry']]) for e in tagged('natural', ('coastline',), ('way',)) if len(e['geometry']) > 3 and e['geometry'][0] == e['geometry'][-1]]
BIG = box(X0 - 50, Y0 - 50, X1 + 50, Y1 + 50)
pieces = list(polygonize(unary_union(coast + [BIG.exterior])))
sea = []
for pc in pieces:
    if not BIG.contains(pc.representative_point()): continue
    votes = 0
    for ln in coast:                           # OSM coastlines have land on the left, water on the right
        c = list(ln.coords)
        for i in range(0, len(c) - 1, max(1, len(c) // 60)):
            (ax, ay), (bx, by) = c[i], c[i + 1]; L = math.hypot(bx - ax, by - ay)
            if L < 2: continue
            mx_, my_ = (ax + bx) / 2, (ay + by) / 2; nx, ny = -(by - ay) / L, (bx - ax) / L
            if pc.contains(Point(mx_ + nx * 1.5, my_ + ny * 1.5)): votes += 1
            elif pc.contains(Point(mx_ - nx * 1.5, my_ - ny * 1.5)): votes -= 1
    if votes < 0: sea.append(pc)
sea = unary_union(sea).difference(unary_union(islands)) if sea else Polygon()
inland = [p for e in tagged('natural', ('water',)) for p in polys_of(e)] + [p for e in tagged('landuse', ('basin',)) for p in polys_of(e)]
WW = {'river': 5, 'canal': 4, 'stream': 1.6}
inland += [LineString([xy(p) for p in e['geometry']]).buffer(WW[e['tags']['waterway']]) for e in tagged('waterway', tuple(WW), ('way',)) if e['tags'].get('tunnel') is None]
water = unary_union([sea] + inland).intersection(RECT).difference(DISC).simplify(0.8)
water = [g for g in (water.geoms if hasattr(water, 'geoms') else [water]) if g.geom_type == 'Polygon' and g.area > 25]
print('water polygons', len(water), 'sea area km2', round(sea.intersection(RECT).area / 1e6, 2))

# ------------------------------------------------------------------ land-use colour texture
TW, TH = 3072, int(round(3072 * (Y1 - Y0) / (X1 - X0)))
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, TW, TH); c = cairo.Context(surf)
c.scale(TW / (X1 - X0), -TH / (Y1 - Y0)); c.translate(-X0, -Y1)
def fill(p, col):
    c.set_source_rgb(*[v / 255 for v in col])
    for g in (p.geoms if hasattr(p, 'geoms') else [p]):
        if g.geom_type != 'Polygon': continue
        for r in [g.exterior] + list(g.interiors):
            cs = list(r.coords); c.move_to(*cs[0]); [c.line_to(*q) for q in cs[1:]]; c.close_path()
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.fill()
GARDEN = (92, 110, 68)
c.set_source_rgb(*[v / 255 for v in GARDEN]); c.paint()
LAND = [('landuse', ('farmland',), (124, 124, 84)), ('landuse', ('meadow', 'grass', 'greenfield'), (96, 124, 66)), ('natural', ('grassland', 'heath'), (104, 120, 70)),
        ('landuse', ('residential',), GARDEN), ('landuse', ('farmyard',), (118, 112, 98)), ('landuse', ('industrial', 'retail', 'commercial', 'construction', 'railway'), (120, 117, 111)),
        ('landuse', ('forest',), (60, 82, 46)), ('natural', ('wood',), (60, 82, 46)), ('natural', ('scrub',), (74, 96, 54)), ('natural', ('wetland',), (84, 104, 78)),
        ('leisure', ('park', 'garden', 'recreation_ground', 'playground', 'nature_reserve'), (88, 122, 62)), ('landuse', ('recreation_ground', 'cemetery', 'plant_nursery'), (84, 116, 62)),
        ('leisure', ('pitch', 'track', 'sports_centre'), (78, 128, 62)), ('natural', ('beach', 'sand'), (190, 172, 132)), ('leisure', ('marina',), (120, 117, 111)),
        ('amenity', ('parking',), (70, 70, 73)), ('leisure', ('swimming_pool',), (70, 130, 160))]
landpoly = {}
for key, vals, col in LAND:
    ps = [p for e in tagged(key, vals) for p in polys_of(e) if e.get('tags', {}).get('building') is None]
    for p in ps: fill(p, col)
    landpoly.setdefault(vals[0], []).extend(ps)
for e in tagged('highway', None, ('way',)):       # pedestrian squares and other highway areas
    if e['tags'].get('area') == 'yes':
        for p in polys_of(e): fill(p, (132, 129, 124))
for e in tagged('place', ('square',), ('way',)):
    for p in polys_of(e): fill(p, (132, 129, 124))
PARK = [p for e in tagged('amenity', ('parking',), ('way',)) if e['tags'].get('parking') != 'rooftop' for p in polys_of(e)]
import gadehuse
SHOPB = [e for e in tagged('building') if e['tags'].get('shop')]
for e in tagged('highway', None, ('way',)):         # paved from wall to wall: pedestrian streets everywhere, and the streets of the inner town
    if len(e['geometry']) < 2 or e['tags'].get('area') == 'yes': continue
    ln = LineString([xy(p) for p in e['geometry']]); hw_ = e['tags']['highway']
    if hw_ == 'pedestrian' or (hw_ in ('residential', 'tertiary', 'unclassified', 'living_street') and ln.interpolate(.5, normalized=True).distance(Point(0, 0)) < 480): fill(ln.buffer(9), (124, 119, 113))
for p_, w_, y_ in gadehuse.YARDS: fill(LineString(p_).buffer(w_), y_)      # yards behind the rebuilt houses
for p in gadehuse.LAWNS: fill(p, (88, 122, 62))
for p, y_ in gadehuse.PAVED: fill(p, y_)
import hospital
huse.CLAIMED.update(hospital.CLAIMED)
import tankstation
huse.CLAIMED.update(tankstation.CLAIMED)
import villaer
import soevej
huse.CLAIMED.update(soevej.CLAIMED)
for p in hospital.LAWNS: fill(p, (88, 122, 62))
for p, y_ in hospital.YARDS: fill(p, y_)
for p, y_ in villaer.YARDS: fill(p, y_)
for e in SHOPB:                                    # paved forecourt round the supermarkets, with the car park on top
    for p in polys_of(e): fill(p.buffer(17 if e['id'] == 159540344 else 9, join_style=2), (126, 118, 112))
BP = [p for e in tagged('building') for p in polys_of(e) if math.hypot(p.centroid.x, p.centroid.y) > RC - 30]; BPT = STRtree(BP); nf = set()
for e in json.load(open('by_butikker.json'))['elements']:      # a business has paving round its house, not lawn up to the door
    q = Point(xy(e)); nf |= {int(i) for i in BPT.query(q.buffer(3.5)) if BP[i].distance(q) < 3.5 and BP[i].area < 3000}
for i in nf: fill(BP[i].buffer(6, join_style=2), (126, 118, 112))
print('paved round', len(nf), 'houses with businesses')
for p in huse.FORECOURT: fill(p, (70, 70, 73))
for p, y_ in tankstation.YARDS: fill(p, y_)
for p in tankstation.LAWNS: fill(p, (88, 122, 62))
for p in PARK: fill(p, (70, 70, 73))
fill(gadehuse.stengade.LAWNS[0], (88, 122, 62))      # the grass island north of Lidl lies over the supermarket's paving
for p, y_ in gadehuse.benzonsgade.PAVED: fill(p, y_)      # the lay-by lies over the paving round the businesses
for p, y_ in gadehuse.brovejen.PAVED: fill(p, y_)
for p in gadehuse.brovejen.LAWNS: fill(p, (88, 122, 62))      # grass between and beside the carriageways of Brovejen
for p, y_ in gadehuse.voldgade.PAVED[:1]: fill(p, y_)      # Kulturforsyningen's red paving goes on top of its car park
for p, y_ in gadehuse.fejoe.PAVED: fill(p, y_)
for p in gadehuse.fejoe.LAWNS: fill(p, (88, 122, 62))      # the grass strips in front of Netto and Pakhus 12 lie over the paving round the shops
for p in gadehuse.bispegade.LAWNS: fill(p, (88, 122, 62))
for p, y_ in gadehuse.bispegade.PAVED: fill(p, y_)      # the schools' car parks and the square lie over the paving round the schools
RAILS = [LineString([xy(p) for p in e['geometry']]) for e in tagged('railway', ('rail',), ('way',)) if len(e['geometry']) > 1 and e['tags'].get('tunnel') != 'yes']
yard = unary_union([r.buffer(3.6) for r in RAILS] + [huse.YARD]).buffer(4).buffer(-4)       # gravel under and between the tracks, in the whole town
RD_ = unary_union([LineString([xy(p) for p in e['geometry']]).buffer(5.5 if e['tags']['highway'] in ('primary', 'secondary', 'tertiary') else 2.2) for e in tagged('highway', None, ('way',)) if len(e['geometry']) > 1 and e['tags'].get('bridge') is None and e['tags'].get('tunnel') is None])
yard = yard.difference(RD_); fill(yard, (122, 111, 97)); [fill(*q) for q in huse.STATION_SQ + huse.FOLKE_SQ + huse.ASIA_SQ + huse.HUAXIN_SQ]; print('railway gravel, ha', round(yard.area / 1e4, 1))
for g in water: fill(g, (48, 75, 85))
surf.write_to_png('tex_land_raw.png')
from PIL import Image
im = Image.open('tex_land_raw.png').convert('RGB'); im.save('tex_land.png'); print('land texture', im.size)

# ------------------------------------------------------------------ buildings outside the centre model
central = {b['id'].split('h')[0].split('r')[0] for b in S['buildings']}
industrial = prep(unary_union(landpoly.get('industrial', []) + landpoly.get('farmyard', []))) if landpoly.get('industrial') else None
PAL = [(0.80, 0.62, 0.30), (0.86, 0.83, 0.74), (0.55, 0.20, 0.13), (0.78, 0.74, 0.68), (0.62, 0.27, 0.17), (0.85, 0.72, 0.45), (0.70, 0.36, 0.25), (0.90, 0.88, 0.82), (0.60, 0.63, 0.62), (0.83, 0.55, 0.42),
       (0.74, 0.58, 0.32), (0.48, 0.18, 0.12), (0.82, 0.80, 0.76), (0.35, 0.33, 0.31), (0.66, 0.50, 0.36), (0.52, 0.50, 0.47)]
BRICK = [0, 2, 4, 5, 6, 9, 10, 11, 14]; PLASTER = [1, 3, 7, 8, 12]; SHEDC = [3, 8, 12, 13, 15, 7]
PLAIN_T = {'roof', 'carport', 'shed', 'garage', 'garages', 'hut', 'greenhouse', 'slurry_tank', 'silo', 'service', 'houseboat', 'ruins', 'construction', 'grandstand'}
BOX_T = {'industrial', 'warehouse', 'barn', 'farm_auxiliary', 'supermarket'}
SHOP_T = {'retail', 'commercial', 'office'}
BIG_T = {'apartments', 'dormitory', 'hospital', 'school', 'public', 'civic', 'university', 'college', 'kindergarten', 'hotel'}
HOME_T = {'detached', 'house', 'semidetached_house', 'terrace', 'bungalow', 'farm', 'residential'}
rings_o, attr, bpolys = [], [], []
parkU = unary_union(PARK); blank, pylons, EXTRA = [], [], []
# shops checked in Street View: brick tint, roof (2 = pitched along the long side), entrance porch at [corner, metres along the wall], sign pylon
SHOPV = {}                                            # Netto on Fejoegade now has its own model in fejoe.py
# houses described from Street View: floors, facade, trim. deco: win = window frames, band = string courses and corner strips, awn = awnings, gable = wall with a curved gable near this point
SITE = {615804561: dict(fl=3, style=0, tint=(0.90, 0.72, 0.33), roof=1, rc=0, fill=dict(W='cafe', S='toj', N=None, E=None), extra=[('My Apartment', 'clothes', 280.4, -160.5)],
                        deco=dict(win=[.06, .30, .24], band=[.86, .86, .83], awn=[.035, .035, .04], gable=(280, -161), sign='MIDTPUNKTET')),      # Midtpunktet, Jernbanegade/Skolegade - Street View Jul 2022 + Oct 2025
        781611828: dict(fl=3, style=3, tint=(0.90, 0.90, 0.88), roof=0, rc=2, fill=dict(S='toj')),                                                # white modern shop building next door - Jul 2022
        781611829: dict(fl=3, style=1, tint=(0.56, 0.44, 0.31), roof=0, rc=2),                                                                     # tandlaegen.dk by the car park: brown-yellow brick, three storeys, flat roof - Oct 2025
        615807016: dict(fl=2, style=1, tint=(0.46, 0.17, 0.11), roof=1, rc=1)}                                                                     # Skolegade 10, red brick with dormers - Oct 2025
import gadehuse
NAMED = [LineString([xy(p) for p in e['geometry']]) for e in tagged('highway', ('pedestrian', 'residential', 'tertiary', 'secondary', 'primary', 'unclassified', 'living_street', 'service'), ('way',)) if len(e['geometry']) > 1]
NT = STRtree(NAMED); have = {p['name'] for p in S['pois']}; POI = []
for e in json.load(open('by_butikker.json'))['elements']:
    t_ = e['tags']; k_ = t_.get('shop') or t_.get('amenity') or t_.get('office'); q_ = xy(e)
    if k_ in ('fuel', 'taxi') or gadehuse.taken(t_['name'], q_) or any(t_['name'] == n_ and math.dist(q_, (x_, y_)) < 5 for n_, x_, y_ in huse.CLAIMED) or t_['name'] in have and math.hypot(*q_) < 260: continue
    POI.append(dict(name=t_['name'], k=k_, p=q_, used=False))
NT_NAMED = [bool(e['tags'].get('name')) for e in tagged('highway', ('pedestrian', 'residential', 'tertiary', 'secondary', 'primary', 'unclassified', 'living_street', 'service'), ('way',)) if len(e['geometry']) > 1]; WALLS = STRtree([q for e in tagged('building') for q in polys_of(e)]); WRAPPED = []
def disp_of(k): return S['dmap'].get(k, 'generic')
def fronts(ring, own):
    out = []; n = len(ring)
    for i in range(n):
        a, b = ring[i], ring[(i + 1) % n]; L = math.dist(a, b)
        if L < 2.4: continue
        nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L; m = Point((a[0] + b[0]) / 2 + nx * 1.5, (a[1] + b[1]) / 2 + ny * 1.5)
        if own.contains(m): continue
        d = min((NAMED[j].distance(m) for j in NT.query(m.buffer(22))), default=99); out.append((i, L, a, b, nx, ny, d))
    return out
def shop_sections(ring, own, items, site):
    """give each shop its own stretch of the nearest street wall; returns the new ring, {edge: display}, signs"""
    fr = [f for f in fronts(ring, own) if f[6] < 20]; per = {}
    if not fr: return ring, {}, []
    for it in items:
        best = None
        for f in fr:
            i, L, a, b, nx, ny, d = f; s_ = max(0, min(L, ((it['p'][0] - a[0]) * (b[0] - a[0]) + (it['p'][1] - a[1]) * (b[1] - a[1])) / L)); q = (a[0] + (b[0] - a[0]) * s_ / L, a[1] + (b[1] - a[1]) * s_ / L)
            c = math.dist(q, it['p']) + d * .5 + (4 if L < 4 else 0)
            if best is None or c < best[0]: best = (c, f, s_)
        per.setdefault(best[1][0], []).append((best[2], it))
    new, kinds, sg = [], {}, []; n = len(ring)
    for i in range(n):
        new.append(ring[i]); f = next((f for f in fr if f[0] == i), None); base = None
        if f and site and f[6] < 12 and f[1] > 3: base = site.get('fill', {}).get(('W' if f[4] < 0 else 'E') if abs(f[4]) > abs(f[5]) else ('S' if f[5] < 0 else 'N'))
        if i not in per:
            if base: kinds[len(new) - 1] = DISP.index(base)
            continue
        _, L, a, b, nx, ny, _ = f; l = sorted(per[i], key=lambda z: z[0]); l = l[:max(1, int(L / 2.4))]; k = len(l); w = L / k; pos = [min(max(z[0], (j + .5) * w - w * .5 + 1.2), L - 1.2) for j, z in enumerate(l)]
        for j in range(1, k): pos[j] = max(pos[j], pos[j - 1] + min(w, 2.4))
        if pos[-1] > L - 1.2: pos = [(j + .5) * w for j in range(k)]
        cuts = [max(0, pos[0] - 4.5)] + [(pos[j] + pos[j + 1]) / 2 for j in range(k - 1)] + [min(L, pos[-1] + 4.5)]
        if base: cuts[0] = 0; cuts[-1] = L
        if cuts[0] < 1.8: cuts[0] = 0
        if L - cuts[-1] < 1.8: cuts[-1] = L
        at_ = lambda s_: (a[0] + (b[0] - a[0]) * s_ / L, a[1] + (b[1] - a[1]) * s_ / L)
        if cuts[0] > 0: new.append(at_(cuts[0]))
        for j, (_, it) in enumerate(l):
            kinds[len(new) - 1] = DISP.index(disp_of(it['k'])); c = at_((cuts[j] + cuts[j + 1]) / 2); wd = cuts[j + 1] - cuts[j]; it['used'] = True
            sg.append(dict(name=it['name'], kind='mad' if disp_of(it['k']) in ('cafe', 'restaurant', 'bar', 'madvarer', 'slik') else {'bank': 'bank', 'apotek': 'apotek', 'genbrug': 'genbrug', 'kultur': 'kultur'}.get(disp_of(it['k']), 'butik'), x=c[0], y=c[1], nx=nx, ny=ny, w=max(1.0, min(5.0, wd - .4, .29 * len(it['name']) + 1.0)), k=it['k']))
            if cuts[j + 1] < L: new.append(at_(cuts[j + 1]))
    return wrap_corners(new, kinds, sg, own, bool(site))
def wrap_corners(ring, kinds, sg, own, full):
    """a shop on a street corner has windows and a sign towards both streets: carry it round the corner (across a cut-off corner too) for about nine metres"""
    if not sg: return ring, kinds, sg
    sign_at = lambda i, k: min((g for g in sg if disp_of(g['k']) == DISP[k]), key=lambda g: LineString([ring[i], ring[(i + 1) % len(ring)]]).distance(Point(g['x'], g['y'])), default=None)
    for step in (1, -1):
        for i in sorted(kinds, reverse=True):
            n = len(ring); k = kinds.get(i); g = sign_at(i, k) if k is not None else None
            if g is None or LineString([ring[i], ring[(i + 1) % n]]).distance(Point(g['x'], g['y'])) > .3: continue
            cham = []; j = (i + step) % n
            while len(cham) < 2 and math.dist(ring[j], ring[(j + 1) % n]) < 5: cham.append(j); j = (j + step) % n
            if j == i or j in kinds or any(c in kinds for c in cham): continue
            a, b = ring[j], ring[(j + 1) % n]; L = math.dist(a, b); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); c, d = ring[i], ring[(i + 1) % n]; M = math.dist(c, d); v = ((d[0] - c[0]) / M, (d[1] - c[1]) / M)
            turn = (v[0] * u[1] - v[1] * u[0]) * step
            if L < 4 or turn < .5: continue                                      # not a convex corner
            nx, ny = u[1], -u[0]; w = L if L < 13 else 9.0; s0 = 0 if step > 0 else L - w; at_ = lambda s_: (a[0] + u[0] * s_, a[1] + u[1] * s_); m = at_(s0 + w / 2); q = Point(m[0] + nx * 1.5, m[1] + ny * 1.5)
            if own.contains(q) or min((NAMED[t].distance(q) for t in NT.query(q.buffer(22)) if NT_NAMED[t]), default=99) > 9 or WALLS.query(q.buffer(.4), predicate='intersects').size: continue
            for c_ in cham:
                if math.dist(ring[c_], ring[(c_ + 1) % n]) > 1.7: kinds[c_] = k
            sg.append({**g, 'x': m[0], 'y': m[1], 'nx': nx, 'ny': ny, 'w': min(g['w'], w - .6)}); kinds[j] = k; WRAPPED.append(g['name'])
            if w < L:
                kinds.pop(j); ring = ring[:j + 1] + [at_(s0 + w if step > 0 else s0)] + ring[j + 1:]; kinds = {(q_ + 1 if q_ > j else q_): v_ for q_, v_ in kinds.items()}; kinds[j if step > 0 else j + 1] = k
    return ring, kinds, sg
# Nordic Sugar: heights and colours judged from Street View Oct 2025. cyl = [x, y, radius, height, top radius, r, g, b]; box = [x, y, width, depth, turn, z0, z1, r, g, b]
FACT = {150356957: (13, (0.22, 0.24, 0.25)), 614429226: (40, (0.80, 0.80, 0.77)), 150476563: (10, (0.33, 0.20, 0.15)), 150356955: (12, (0.55, 0.56, 0.56)), 150356956: (15, (0.50, 0.21, 0.14)), 614430689: (14, (0.62, 0.62, 0.60)), 150356954: (6, (0.60, 0.62, 0.62))}
CONC = [0.62, 0.62, 0.59]; tq = math.radians(-38)
CYL = [[224.8 + dx * math.cos(tq) - dy * math.sin(tq), -937.3 + dx * math.sin(tq) + dy * math.cos(tq), 3.3, 31, 3.3] + CONC for dx in (-3.1, 3.1) for dy in (-3.1, 3.1)] + [[437, -695, 3.2, 63, 2.1, 0.36, 0.20, 0.15], [434, -673, 1.1, 52, 1.0, 0.45, 0.46, 0.47], [440, -677, 1.1, 52, 1.0, 0.45, 0.46, 0.47]]
BOX3 = [[224.8, -937.3, 22, 15, -38, 0, 5.2, 0.52, 0.56, 0.57], [224.8, -937.3, 6.5, 6.5, -38, 5.2, 44] + CONC]
LABEL = [[71, -793, 13.95, 30, 11.5, 'Nordic Sugar']]                          # lettering on the round tank: centre, radius, compass direction it faces, height
deco = {}
def shop_front(ring, target, w):
    """cut a stretch of w metres out of the wall that faces the customers; returns the new ring and the index of that stretch"""
    n = len(ring); best = None
    for i in range(n):
        a, b = ring[i], ring[(i + 1) % n]; L = math.dist(a, b)
        if L < 6: continue
        nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L; m = Point((a[0] + b[0]) / 2 + nx * 7, (a[1] + b[1]) / 2 + ny * 7)
        sc = L - (3 * m.distance(parkU) if not parkU.is_empty else 0)
        if target: sc = L - 6 * min(math.dist(a, target), math.dist(b, target))
        if best is None or sc > best[0]: best = (sc, i, a, b, L)
    if not best: return ring, None
    _, i, a, b, L = best; w = min(w, L); c = L / 2 if not target else (w / 2 + 1.5 if math.dist(a, target) < math.dist(b, target) else L - w / 2 - 1.5); c = max(w / 2, min(L - w / 2, c))
    at_ = lambda s: (a[0] + (b[0] - a[0]) * s / L, a[1] + (b[1] - a[1]) * s / L); ins = []; k = i
    if c - w / 2 > 0.3: ins.append(at_(c - w / 2)); k = i + 1
    if c + w / 2 < L - 0.3: ins.append(at_(c + w / 2))
    return ring[:i + 1] + ins + ring[i + 1:], k
import gader, gadehuse
STREETS = gader.make_streets(lambda wid: next(([xy(p) for p in e['geometry']] for e in el if e['type'] == 'way' and e['id'] == wid), None))
DISP = S['disp']; shops, tsigns, tpois = [], [], []; hand, hblock, htrees, deck, dwall = [], [], [], [], []
def pal_index(t):
    t = tuple(round(v, 3) for v in t)
    for i, q in enumerate(PAL):
        if all(abs(a - b) < 0.004 for a, b in zip(q, t)): return i
    PAL.append(t); return len(PAL) - 1
for e in tagged('building'):
    t = e['tags']; bt = t['building']
    if e['id'] in hospital.SKIP or e['id'] in villaer.SKIP or e['id'] in tankstation.SKIP or e['id'] in soevej.SKIP: continue      # hospital.py, villaer.py, tankstation.py
    for k, p00 in enumerate(polys_of(e)):
      if f"{e['id']}_{k}" in central: continue
      if e['id'] in huse.BUILD:                        # modelled by hand in huse.py: footprint for map and collisions, plus its own quads
          H_ = huse.BUILD[e['id']](p00); rg = list(H_.foot.exterior.coords)[:-1]; rg = rg if H_.foot.exterior.is_ccw else rg[::-1]
          rings_o += enc(rg); attr += [3, 1, 0, 0, 0, 0, 0, -1]; bpolys.append(H_.foot); hand.append(H_.out()); deck += getattr(H_, 'deck', []); dwall += getattr(H_, 'dwall', []); hblock += [enc(list(q.exterior.coords)[:-1]) for q in getattr(H_, 'extra', [])]; htrees += getattr(H_, 'trees', [])
          tpois += [dict(name=n_, kind=k_, type=t_, x=round((at_ or [H_.door])[0][0], 1), y=round((at_ or [H_.door])[0][1], 1)) for n_, k_, t_, *at_ in H_.pois]
          for q in POI:
              if H_.foot.distance(Point(q['p'])) < 3.5 and not q['used']: q['used'] = True; tpois.append(dict(name=q['name'], kind='mad' if disp_of(q['k']) in ('cafe', 'restaurant', 'bar', 'madvarer', 'slik') else 'butik', type=q['k'], x=round(H_.door[0], 1), y=round(H_.door[1], 1)))
          continue
      todo = [(Polygon(p00.exterior), f"{e['id']}_{k}", None)]
      if gadehuse.cut(todo[0][0]) is not None: todo = [(rr, f"{e['id']}_{k}r{j}", None) for j, rr in enumerate(gadehuse.cut(todo[0][0]))]      # streets rebuilt house by house (gadehuse.py)
      for stt in STREETS:                              # houses read off Street View replace the block's frontage on that street
          nxt = []
          for q, qid, hs in todo:
              if hs is not None or q.distance(stt.line) > 9: nxt.append((q, qid, hs)); continue
              houses, rest = stt.split(q)
              if not houses: nxt.append((q, qid, hs)); continue
              nxt += [(hh['poly'], f"{qid}h{j}", (hh, stt)) for j, hh in enumerate(houses)] + [(rr, f"{qid}r{j}", None) for j, rr in enumerate(rest)]
          todo = nxt
      for p0, bid, hs in todo:
        p = Polygon(p0.exterior).simplify(0.2)
        if p.geom_type != 'Polygon' or p.area < 8 or not RECT.contains(p): continue
        ring = list(p.exterior.coords)[:-1]
        if not p.exterior.is_ccw: ring = ring[::-1]
        if len(ring) < 3: continue
        A = p.area; cx, cy = p.centroid.x, p.centroid.y; dc = math.hypot(cx, cy)
        obb = p.minimum_rotated_rectangle; fillr = A / max(obb.area, 1e-6)
        oc = list(obb.exterior.coords); e1, e2 = math.dist(oc[0], oc[1]), math.dist(oc[1], oc[2]); short = min(e1, e2)
        lv = None
        try: lv = int(float(t.get('building:levels'))) if t.get('building:levels') else None
        except ValueError: lv = None
        r1, r2, r3 = h(bid, 'a'), h(bid, 'b'), h(bid, 'c')
        ind = industrial is not None and industrial.contains(p.centroid)
        # kind: 0 = facade with windows, 1 = plain walls; roof: 0 flat, 1 hipped (inset), 2 gabled
        if bt in PLAIN_T or A < 38:
            kind, fl, Hm, style, tint, roof = 1, 1, {'silo': 9, 'slurry_tank': 3, 'grandstand': 6}.get(bt, 2.5), 0, SHEDC[int(r1 * len(SHEDC))], (0 if bt in ('roof', 'carport', 'slurry_tank', 'silo') or A < 14 else 1)
        elif bt in ('church', 'chapel', 'cathedral'):
            kind, fl, Hm, style, tint, roof = 1, 1, 10.5, 1, 2, 2
        elif bt == 'water_tower':
            kind, fl, Hm, style, tint, roof = 1, 1, 30, 0, 8, 0
        elif bt in BOX_T or (bt == 'yes' and (A > 1400 or (ind and A > 150))):
            kind, fl, Hm, style, tint, roof = 1, 1, 5.5 + 3.5 * r1, 3, SHEDC[int(r2 * len(SHEDC))], 0
        elif bt in SHOP_T:
            fl = lv or (1 if A > 600 else 2); kind, Hm, style, tint, roof = 0, 0, 3, PLASTER[int(r1 * len(PLASTER))], 0
        elif bt in BIG_T or (bt == 'yes' and A > 420):
            fl = lv or ({'hospital': 4, 'apartments': 3, 'dormitory': 3}.get(bt, 2) + (1 if r1 < 0.35 and bt in ('apartments', 'yes') else 0))
            kind, Hm, style = 0, 0, (1 if r2 < 0.7 else (3 if r2 < 0.85 else 0))
            tint = (BRICK if style == 1 else PLASTER)[int(r3 * 99) % (len(BRICK) if style == 1 else len(PLASTER))]; roof = 0 if (A > 900 or style == 3) else 1
        else:                                     # ordinary houses
            near = dc < 650
            fl = lv or (2 if (near and A > 110 and r1 < 0.75) else (2 if r1 < 0.12 else 1))
            if near and A > 220 and r1 < 0.3: fl = 3
            kind, Hm = 0, 0
            style = 1 if r2 < 0.62 else (0 if r2 < 0.95 else 2 if (near and r2 < 0.97) else 3)
            tint = (BRICK if style == 1 else PLASTER)[int(r3 * 99) % (len(BRICK) if style == 1 else len(PLASTER))]
            roof = 2 if (fillr > 0.84 and short < 13.5 and len(ring) <= 6) else 1
            if bt == 'yes' and A < 62: kind, Hm, roof, tint = 1, 2.7, (2 if fillr > 0.84 else 1), SHEDC[int(r1 * len(SHEDC))]
        if kind == 0: Hm = (3.0 if fl == 1 else 3.4) + 2.9 * (fl - 1)
        rc_ = 2 if (kind == 1 and roof == 0) else (0 if r2 > 0.3 else 1 if r1 > 0.4 else 3)       # roof colour: 0 red tile, 1 black, 2 grey felt, 3 grey fibre cement
        if style == 3 and kind == 0: rc_ = 2
        axis = -1
        if bt in ('roof', 'carport') and not hs: kind, Hm, roof = 2, (4.6 if A > 60 else 2.4), (2 if A < 60 and fillr > .84 and A > 8 else 0)     # open canopy on posts
        site = SITE.get(e['id']); mine = [] if (hs or t.get('shop') or kind == 2) else [q for q in POI if not q['used'] and abs(q['p'][0] - cx) < 90 and abs(q['p'][1] - cy) < 90 and p.distance(Point(q['p'])) < 3.5]
        if site: kind, fl, style, tint, roof, rc_ = 0, site['fl'], site['style'], pal_index(site['tint']), site['roof'], site['rc']; Hm = 3.4 + 2.9 * (fl - 1); mine += [dict(name=x_[0], k=x_[1], p=(x_[2], x_[3]), used=False) for x_ in site.get('extra', [])]
        if mine and not site and kind == 1: kind, fl, style, tint = 0, (1 if A < 120 else 2), 0, PLASTER[int(r1 * len(PLASTER))]; Hm = 3.0 if fl == 1 else 6.3
        if mine or (site and site.get('fill')):
            ring, kn, sg_ = shop_sections(ring, p, mine, site); awn = bool(site and site.get('deco', {}).get('awn'))
            for i_, kk in kn.items(): shops += [len(bpolys), kk, 1, i_]
            for g_ in sg_:
                o_ = 1.5 if awn else 0
                tpois.append(dict(name=g_['name'], kind=g_['kind'], type=g_.pop('k'), x=round(g_['x'] + g_['nx'] * 2, 1), y=round(g_['y'] + g_['ny'] * 2, 1))); tsigns.append({**g_, 'x': round(g_['x'] + g_['nx'] * o_, 2), 'y': round(g_['y'] + g_['ny'] * o_, 2), 'nx': round(g_['nx'], 4), 'ny': round(g_['ny'], 4), 'w': round(g_['w'], 2)})
        if site and site.get('deco'):
            d_ = dict(site['deco'])
            if 'gable' in d_: d_['gable'] = min(range(len(ring)), key=lambda i: math.dist(((ring[i][0] + ring[(i + 1) % len(ring)][0]) / 2, (ring[i][1] + ring[(i + 1) % len(ring)][1]) / 2), d_['gable']) + (50 if math.dist(ring[i], ring[(i + 1) % len(ring)]) < 4 else 0))
            deco[len(bpolys)] = d_; blank.append(len(bpolys))
        if t.get('man_made') == 'storage_tank' and A > 90: kind, fl, Hm, tint, roof, rc_ = 1, 1, 17.0, pal_index((0.86, 0.87, 0.85)), 0, 3
        if e['id'] in FACT: kind, fl, tint, roof, rc_ = 1, 1, pal_index(FACT[e['id']][1]), 0, 3; Hm = FACT[e['id']][0]
        if t.get('shop') and not hs and A > 120:       # supermarkets and big shops: one storey, a glass front towards the car park, and their name
            v = SHOPV.get(e['id'], {}); food = t['shop'] in ('supermarket', 'convenience'); kd = DISP.index('madvarer' if food else 'generic'); nm = t.get('name') or t.get('brand') or 'Butik'
            kind, fl, Hm, style, tint, roof, rc_ = 0, 1, v.get('H', 4.6), v.get('style', 3), pal_index(v['tint']) if v else PLASTER[int(r1 * len(PLASTER))], v.get('roof', 0), v.get('rc', 2)
            ring, k_ = shop_front(ring, v.get('at'), 7 if v else 14); blank.append(len(bpolys))
            if k_ is not None:
                a, b = ring[k_], ring[(k_ + 1) % len(ring)]; L = math.dist(a, b); nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L; m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); d = 0
                if v.get('porch'): d = 3.2
                else: shops += [len(bpolys), kd, 1, k_]
                tsigns.append(dict(name=nm, kind='mad' if food else 'butik', x=round(m[0] + nx * d, 2), y=round(m[1] + ny * d, 2), nx=round(nx, 4), ny=round(ny, 4), w=round(min(5.0, L - 1.2, 0.29 * len(nm) + 1.8), 2)))
                tpois.append(dict(name=nm, kind='mad' if food else 'butik', type=t['shop'], x=round(m[0] + nx * 3, 1), y=round(m[1] + ny * 3, 1)))
                if d:                                    # gabled entrance porch in front of the wall
                    ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; q = lambda s, o: (m[0] + ux * s + nx * o, m[1] + uy * s + ny * o)
                    pr = [q(-2.6, -0.2), q(-2.6, d), q(2.6, d), q(2.6, -0.2)]
                    if not Polygon(pr).exterior.is_ccw: pr = pr[::-1]
                    extra = (pr, [0, 1, dm(3.0), style, tint, 3, 1, int(round(math.degrees(math.atan2(ny, nx)))) % 180], kd)
                    fr_ = [i for i in range(4) if (pr[i][0] + pr[(i + 1) % 4][0]) / 2 * nx + (pr[i][1] + pr[(i + 1) % 4][1]) / 2 * ny > m[0] * nx + m[1] * ny + d / 2 - .3]
                    EXTRA.append((extra, fr_))
            if v.get('pylon'): pylons.append(list(v['pylon']))
        if hs:
            hh, stt = hs; fx = hh['fix']; kind, fl, style, tint = 0, fx['floors'], fx['style'], pal_index(fx['tint']); Hm = 3.4 + 2.9 * (fl - 1)
            sm = stt.pad + (fx['s'][0] + fx['s'][1]) / 2; a0, a1 = stt.line.interpolate(sm - 1), stt.line.interpolate(sm + 1)
            axis = int(round(math.degrees(math.atan2(a1.y - a0.y, a1.x - a0.x)))) % 180
            roof, rc_ = (0, 2) if fx['flat'] else (3, 1 if fx['dark'] else 0)
            if fx.get('shop'):
                edges = []; n = len(ring)
                for i in range(n):
                    a, b = ring[i], ring[(i + 1) % n]; L = math.dist(a, b)
                    if L < 3: continue
                    nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L; m = Point((a[0] + b[0]) / 2 + nx * 1.2, (a[1] + b[1]) / 2 + ny * 1.2)
                    if p00.contains(m): continue                                  # party wall or back wall inside the block
                    front = m.distance(stt.line) < fx['front'] - 1.0
                    if front or fx.get('shop_all'): edges.append((i, L, a, b, nx, ny, front))
                if edges:
                    shops += [len(bpolys), DISP.index(fx['shop']), len(edges)] + [e_[0] for e_ in edges]
                    if fx.get('name'):
                        food = fx['shop'] in ('restaurant', 'cafe', 'bar')
                        for (i, L, a, b, nx, ny, front) in edges:
                            if L < 4.5 and not front: continue
                            tsigns.append(dict(name=fx['name'], kind='mad' if food else 'butik', x=round((a[0] + b[0]) / 2, 2), y=round((a[1] + b[1]) / 2, 2), nx=round(nx, 4), ny=round(ny, 4), w=round(min(4.0, L - 0.8, 0.29 * len(fx['name']) + 1.6), 2)))
                        c0 = p.centroid; tpois.append(dict(name=fx['name'], kind='mad' if food else 'butik', type=fx['shop'], x=round(c0.x, 1), y=round(c0.y, 1)))
        rings_o += enc(ring); attr += [kind, fl, dm(Hm), style, tint, roof, rc_, axis]; bpolys.append(p)
for H_ in gadehuse.HOUSES + hospital.HOUSES + villaer.HOUSES + tankstation.HOUSES + soevej.HOUSES:
    hand.append(H_.out(DISP))
    for q in H_.parts: rg = list(q.exterior.coords)[:-1]; rings_o += enc(rg if q.exterior.is_ccw else rg[::-1]); attr += [3, 1, 0, 0, 0, 0, 0, -1]; bpolys.append(q)
    htrees += getattr(H_, 'trees', []); tpois += [dict(name=n_, kind=k_, type=t_, x=round(at_[0], 1), y=round(at_[1], 1)) for n_, k_, t_, at_ in H_.pois]
for (pr, at8, kd), fr_ in EXTRA:
    shops += [len(bpolys), kd, len(fr_)] + fr_; rings_o += enc(pr); attr += at8; bpolys.append(Polygon(pr))
tpois.append(dict(name='Sukkerfabrikken (Nordic Sugar)', kind='kultur', type='factory', x=204, y=-935)); tpois.append(dict(name='Nordic Sugar', kind='kultur', type='factory', x=128, y=-765))
for b_ in BOX3[:1]: bpolys.append(Polygon([(b_[0] + a_ * b_[2] / 2 * math.cos(tq) - c_ * b_[3] / 2 * math.sin(tq), b_[1] + a_ * b_[2] / 2 * math.sin(tq) + c_ * b_[3] / 2 * math.cos(tq)) for a_, c_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))])); EXTRA_RING = bpolys.pop()
print('corner shops with fronts on both streets:', WRAPPED)
print('buildings', len(bpolys), 'signs', len(tsigns), 'unplaced', [q['name'] for q in POI if not q['used'] and math.hypot(*q['p']) > 250][:40])

# ------------------------------------------------------------------ roads, paths and railway (clipped to outside the centre model)
CLS = {'primary': 0, 'secondary': 0, 'primary_link': 0, 'trunk': 0, 'tertiary': 1, 'tertiary_link': 1, 'residential': 2, 'unclassified': 2, 'living_street': 2, 'service': 3, 'track': 4,
       'cycleway': 5, 'footway': 6, 'path': 6, 'steps': 6, 'pedestrian': 7}
names, nidx, roads, nroads = [''], {'': 0}, [], 0
keep = RECT.difference(Point(0, 0).buffer(RC - 14, 64))      # roads overlap the centre's own ground a little so the two blend
# road bridges over a railway or another road: (bridge id, half width, class (+100 = pavements), deck height, length of the climb at each end). The approaches are found by following the road.
BRIDGES = [(34943994, 4, 1, 5.8, 100), (285732683, 1.3, 5, 5.8, 100), (45895389, 1.3, 5, 5.8, 95), (315043485, 4.5, 0, 5.8, 110), (425177924, 5, 101, huse.HOEJBRO_Z, 112), (23147366, 3.75, 1, 6, 85), (314900937, 4, 0, 6, 110), (314900929, 1.3, 5, 6, 110), (314900934, 1.3, 5, 6, 110), (387175318, 1.3, 5, 6, 110)]
HW_AT = {}
for e in tagged('highway', None, ('way',)):
    for n_ in (e['nodes'][0], e['nodes'][-1]): HW_AT.setdefault(n_, []).append(e)
def follow(b, end, dist):                       # points and way ids along the same kind of road, straight on, from one end of the bridge
    n_ = b['nodes'][end]; P = [xy(b['geometry'][0 if end else -1]), xy(b['geometry'][end])]; ids = []; tot = 0
    while tot < dist:
        d = (P[-1][0] - P[-2][0], P[-1][1] - P[-2][1]); best = None
        for e in HW_AT.get(n_, []):
            if e['id'] in [b['id']] + ids or e['tags']['highway'] != b['tags']['highway']: continue
            g = [xy(p) for p in e['geometry']]; f = e['nodes'][0] == n_; g = g if f else g[::-1]; v = (g[1][0] - g[0][0], g[1][1] - g[0][1]); cs_ = (d[0] * v[0] + d[1] * v[1]) / (math.hypot(*d) * math.hypot(*v) or 1)
            if cs_ > .6 and (best is None or cs_ > best[0]): best = (cs_, e, g, e['nodes'][-1 if f else 0])
        if not best: break
        _, e, g, n_ = best; ids.append(e['id']); tot += LineString(g).length; P += g[1:]
    return P[1:], ids
# raised roads: (way ids in travel order, half width, class). They climb an embankment, cross on a bridge (OSM bridge=yes) and come down again.
UPWAYS = [([216634945, 46188212, 46188214], 4.5, 0), ([46181419, 46188215, 46188206], 4.5, 0), ([39435146, 30610102, 46045264], 1.3, 5), ([46046133, 37974099, 39435147], 1.3, 5), ([156619141, 156619146, 156619145], 2.2, 8)]
UPID = {i for w, _, _ in UPWAYS for i in w}; ZT = 4.7; elev = []; byid = {e['id']: e for e in el if e['type'] == 'way'}
for ids, hw_, c_ in UPWAYS:
    pts, br = [], []
    for i_ in ids:
        for p_ in [xy(q) for q in byid[i_]['geometry']]:
            if not pts or math.dist(pts[-1], p_) > .5: pts.append(p_)
    ln = LineString(pts); b_ = [ln.project(Point(xy(byid[ids[1]]['geometry'][k]))) for k in (0, -1)]; s0, s1 = min(b_), max(b_); st_ = sorted({round(v, 2) for v in [*[ln.length * k / max(1, round(ln.length / 3)) for k in range(max(1, round(ln.length / 3)) + 1)], s0, s1]})
    ss = lambda t: (lambda u: u * u * (3 - 2 * u))(max(0, min(1, t))); row = []
    for q in st_:
        p_ = ln.interpolate(q); z_ = ZT if s0 - 4 <= q <= s1 + 4 else ZT * ss(q / max(1, s0 - 4)) if q < s0 else ZT * ss((ln.length - q) / max(1, ln.length - s1 - 4)); row += [dm(p_.x), dm(p_.y), int(round(z_ * 100)), 1 if s0 <= q < s1 - .01 else 0]
    elev.append([hw_, c_] + row)
# Lollandsbanen runs on an embankment and crosses Brovejen on a long viaduct and Engmosevej on a small bridge (Street View, September and October 2025). Guessed: how far out the climb begins.
RAILCUT = []; RAILUP = [([1168919036, 45895357, 45895356, 45895387, 45895386], [45895357, 45895387], 5.6, 140)]
for ids, brs, zt, run in RAILUP:
    ln = grave.axis(ids); spans = [sorted(ln.project(Point(xy(byid[b_]['geometry'][k]))) for k in (0, -1)) for b_ in brs]; a_, b_ = spans[0][0] - run, spans[-1][1] + run
    ss = lambda t: (lambda u: u * u * (3 - 2 * u))(max(0, min(1, t))); row = []
    for q in sorted({round(v, 2) for v in [*[a_ + (b_ - a_) * k / round((b_ - a_) / 3) for k in range(round((b_ - a_) / 3) + 1)], *[v for s_ in spans for v in s_]]}):
        p_ = ln.interpolate(q); z_ = zt * min(ss((q - a_) / (run - 5)), ss((b_ - q) / (run - 5))); row += [dm(p_.x), dm(p_.y), int(round(z_ * 100)), int(any(s_[0] <= q < s_[1] - .01 for s_ in spans))]
    elev.append([2.2, 8] + row); RAILCUT.append((set(ids), substring(ln, a_, b_).buffer(.5)))
    for s_ in spans:      # pairs of pillars along the edges of the carriageways, never in a lane or on a path
        uw = [(LineString([xy(p) for p in e['geometry']]), {'primary': 5.0}.get(e['tags']['highway'], 2.2)) for e in tagged('highway', None, ('way',)) if len(e['geometry']) > 1 and e['id'] not in UPID]; last = s_[0] - 3; uw = [(l, w) for l, w in uw if l.distance(substring(ln, *s_)) < 6]
        for k in range(int(s_[0] * 5) + 20, int(s_[1] * 5) - 20):
            q = k / 5; p_, t_ = ln.interpolate(q), ln.interpolate(q + .5); d_ = ((t_.x - p_.x) * 2, (t_.y - p_.y) * 2); f_ = huse.frame((p_.x, p_.y), d_); free = lambda C: not any(l.distance(Point(c_)) < w + .5 for l, w in uw for c_ in C); c2 = (-1.5, 1.5) if free([f_(0, -1.5), f_(0, 1.5)]) else (0,)      # a single pillar where there is only room for one
            if q - last < 8 or not free([f_(0, y_) for y_ in c2]): continue
            last = q
            for y_ in c2: r_ = [f_(-.45, y_ - .45), f_(.45, y_ - .45), f_(.45, y_ + .45), f_(-.45, y_ + .45)]; h_ = huse.House(0, 'bropille'); h_.foot = Polygon(r_); h_.block(r_, 0, zt - .8, (.36, .355, .34)); hand.append(h_.out()); dwall.append(dict(p=r_, z=[0] * 8))
            print('rail pier', round(q - s_[0], 1))
tails = []
for bid, hw_, c_, zt, run in BRIDGES:
    b = byid[bid]; A_, ia = follow(b, 0, run); B_, ib = follow(b, -1, run); mid = [xy(p) for p in b['geometry']]; la, lb = LineString(A_), LineString(B_); ra, rb_ = min(run, la.length), min(run, lb.length); lm = LineString(mid)
    cut = lambda l, a, z: [tuple(q) for q in substring(l, a, z).coords]; pts = cut(la, 0, ra)[::-1] + mid[1:-1] + cut(lb, 0, rb_); ln = LineString(pts); s0, s1 = ra, ra + lm.length
    for l, r in ((la, ra), (lb, rb_)):
        if l.length - r > 2: tails.append((substring(l, r, l.length), c_ % 100, b['tags'].get('name', '')))
    UPID |= {bid, *ia, *ib}; n_ = max(1, round(ln.length / 3)); ss = lambda t: (lambda u: u * u * (3 - 2 * u))(max(0, min(1, t))); row = []
    for q in sorted({round(v, 2) for v in [*[ln.length * k / n_ for k in range(n_ + 1)], s0, s1]}):
        p_ = ln.interpolate(q); z_ = zt if s0 - 4 <= q <= s1 + 4 else zt * ss(q / (s0 - 4)) if q < s0 else zt * ss((ln.length - q) / (ln.length - s1 - 4)); row += [dm(p_.x), dm(p_.y), int(round(z_ * 100)), 1 if s0 <= q < s1 - .01 else 0]
    elev.append([hw_, c_] + row)
    under = [(LineString([xy(p) for p in e['geometry']]), 1.9 if 'railway' in e['tags'] else {'primary': 4.6, 'secondary': 4.6}.get(e['tags']['highway'], 1.6)) for e in el if e['type'] == 'way' and e['id'] != bid and len(e.get('geometry', ())) > 1 and ('highway' in e['tags'] or e['tags'].get('railway') == 'rail') and e['tags'].get('layer', '0') != b['tags'].get('layer') and e['id'] not in UPID]
    under = [(l, w) for l, w in under if l.distance(lm) < 6]; last = 0; ang = [((l.interpolate(q_ + 2).x - l.interpolate(q_ - 2).x) / 4, (l.interpolate(q_ + 2).y - l.interpolate(q_ - 2).y) / 4) for l, w in under for q_ in [l.project(lm.interpolate(.5, normalized=True))]]; d_ = ((mid[-1][0] - mid[0][0]) / lm.length, (mid[-1][1] - mid[0][1]) / lm.length); np_ = 0
    if ang: a0 = ang[0]; ux_ = sum(a * (1 if a * a0[0] + b_ * a0[1] > 0 else -1) for a, b_ in ang); uy_ = sum(b_ * (1 if a * a0[0] + b_ * a0[1] > 0 else -1) for a, b_ in ang); L_ = math.hypot(ux_, uy_); d_ = (uy_ / L_, -ux_ / L_)      # piers stand in line with what passes below
    for k in range(20, int(lm.length * 5) - 20):        # piers where nothing passes underneath
        s_ = k / 5; p_ = lm.interpolate(s_); f_ = huse.frame((p_.x, p_.y), d_); w_ = hw_ - .4; axis = LineString([f_(0, -w_), f_(0, w_)])
        if s_ - last < 11 or lm.length - s_ < 6 or any(l.distance(axis) < w + .35 for l, w in under): continue
        last = s_; np_ += 1; r_ = [f_(-.35, -w_), f_(.35, -w_), f_(.35, w_), f_(-.35, w_)]; h_ = huse.House(0, 'bropille'); h_.foot = Polygon(r_); h_.block(r_, 0, zt - .8, (.36, .355, .34)); hand.append(h_.out()); dwall.append(dict(p=r_, z=[0] * 8))
    print('bridge', b['tags'].get('name', bid), 'climb', round(ra), round(rb_), 'piers', np_)
for h_ in huse.railway(lambda i: [xy(p) for p in byid[i]['geometry']], unary_union([LineString([xy(p) for p in byid[425177924]['geometry']]).buffer(13), LineString([xy(p) for p in byid[389721877]['geometry']])])): hand.append(h_.out()); dwall += h_.dwall
def add_line(ln, cls, name):
    global nroads
    g = ln.intersection(keep)
    for part in (g.geoms if hasattr(g, 'geoms') else [g]):
        if part.geom_type != 'LineString' or part.length < (.4 if cls % 20 == 18 else 1.5): continue
        pts = list(part.simplify(0.25).coords)
        if cls % 20 == 18: pts = [(a[0] + (a[0] - b[0]) * .35 / math.dist(a, b), a[1] + (a[1] - b[1]) * .35 / math.dist(a, b)) for a, b in ((pts[0], pts[1]),)] + pts[1:-1] + [(a[0] + (a[0] - b[0]) * .35 / math.dist(a, b), a[1] + (a[1] - b[1]) * .35 / math.dist(a, b)) for a, b in ((pts[-1], pts[-2]),)]      # short overlaps, or a hairline of grass shows at the joints
        if name not in nidx: nidx[name] = len(names); names.append(name)
        roads.extend([cls, nidx[name]] + enc(pts)); nroads += 1
road_lines = []
for e in tagged('highway', None, ('way',)):
    t = e['tags']
    if t['highway'] not in CLS or t.get('area') == 'yes' or len(e['geometry']) < 2 or t.get('tunnel') == 'yes' and e['id'] not in grave.OPENED or e['id'] in huse.OFFGROUND or e['id'] in (698045410, 830219522, 1076528798, 1076528797, 874891188): continue
    ln = LineString([xy(p) for p in e['geometry']])
    for ln_, sunk_ in grave.split(ln, e['id']): add_line(ln_, (9 if t.get('name') == 'Jernbanegade' and t['highway'] == 'pedestrian' else 3 if e['id'] in gadehuse.ASFSTI else 2 if e['id'] in cykel.NARROW else gadehuse.KLASSE[e['id']] if e['id'] in gadehuse.KLASSE else CLS[t['highway']]) + (20 if e['id'] in UPID or sunk_ else 0), t.get('name', ''))
    road_lines.append(ln)
for ln_, c_, n_ in tails: add_line(ln_, c_, n_)
for p_, w_ in gadehuse.LANES: add_line(LineString(p_), 10, '')
for e in tagged('railway', ('rail',), ('way',)):
    if len(e['geometry']) > 1 and e['tags'].get('tunnel') != 'yes': [add_line(g_, 8 + (20 if e['id'] in UPID else 0), '') for l_ in [LineString([xy(p) for p in e['geometry']])] for g_ in [next((l_.difference(z_) for i_, z_ in RAILCUT if e['id'] in i_), l_)] if not g_.is_empty]
print('road pieces', nroads, 'names', len(names))

# ------------------------------------------------------------------ trees: mapped ones, tree rows, and scattered trees in woods and parks
ct = [tuple(t['xy']) for t in S['trees']]
trees = []
for e in el:
    if e['type'] == 'node' and e.get('tags', {}).get('natural') == 'tree':
        x, y = xy(e)
        if not RECT.contains(Point(x, y)) or any(abs(x - a) < 1 and abs(y - b) < 1 for a, b in ct): continue
        if math.hypot(x, y) < RC or e['id'] in gadehuse.INGENTRAE: continue
        trees.append((x, y, gadehuse.TREES.get(e['id'], 0.75 + 0.55 * h(e['id']))))
for e in tagged('natural', ('tree_row',), ('way',)):
    ln = LineString([xy(p) for p in e['geometry']]); d = 0
    while d < ln.length: q = ln.interpolate(d); trees.append((q.x, q.y, 0.8 + 0.3 * random.random())); d += 9
btree = STRtree(bpolys); rtree = STRtree(road_lines)
def free(x, y, rb=2.5, rr=4.0):
    pt = Point(x, y)
    if not RECT.contains(pt) or math.hypot(x, y) < RC + 3: return False
    if any(bpolys[i].distance(pt) < rb for i in btree.query(pt.buffer(rb))): return False
    return not any(road_lines[i].distance(pt) < rr for i in rtree.query(pt.buffer(rr)))
def scatter(polys, per_m2, smin, smax, cap):
    n0 = len(trees)
    for p in polys:
        p = p.intersection(RECT)
        if p.is_empty or p.area < 60: continue
        pp = prep(p); bx0, by0, bx1, by1 = p.bounds
        for _ in range(int(p.area * per_m2 * (bx1 - bx0) * (by1 - by0) / max(p.area, 1))):
            if len(trees) - n0 >= cap: return
            x, y = random.uniform(bx0, bx1), random.uniform(by0, by1)
            if pp.contains(Point(x, y)) and free(x, y): trees.append((x, y, random.uniform(smin, smax)))
scatter(landpoly.get('forest', []) + landpoly.get('wood', []), 1 / 150, 0.9, 1.6, 6500)
scatter(landpoly.get('park', []) + landpoly.get('recreation_ground', []), 1 / 900, 0.8, 1.4, 900)
scatter(landpoly.get('scrub', []), 1 / 260, 0.45, 0.8, 1500)
wat = prep(unary_union(water)) if water else None
trees = [t for t in trees if not (wat and wat.contains(Point(t[0], t[1])))]
ELN = [(LineString([(r[i] / 10, r[i + 1] / 10) for i in range(2, len(r), 4)]), r[0] + 1.4) for r in elev]; DKP = [Polygon(d['p']) for d in deck]; YDP = prep(yard)
trees = [t for t in trees + htrees if not any(l.distance(Point(t[0], t[1])) < w for l, w in ELN) and not any(d.distance(Point(t[0], t[1])) < .8 for d in DKP) and not YDP.contains(Point(t[0], t[1]))]; print('trees', len(trees))

pz = lambda l: [dict(p=[[round(a, 2), round(b, 2)] for a, b in d['p']], z=[round(v, 4) for v in d['z']], **({'tall': 1} if d.get('tall') else {})) for d in l]      # cycling surfaces above the ground and walls that only count at their own height
trees = [t for t in trees if t[2]]; n_ = len(trees); trees = [t for t in trees if not grave.FLOOR.buffer(.8).contains(Point(t[0], t[1])) and not grave.DECKS.contains(Point(t[0], t[1]))] + grave.TREES; trees = [t for t in trees if not cykel.TRACKBED.contains(Point(t[0], t[1]))]; print('trees taken off the cycle tracks', n_ - len(trees))
from shapely.strtree import STRtree as ST_; BT_ = [b for b in bpolys]; BTREE_ = ST_(BT_)
out = dict(rect=[round(X0, 1), round(Y0, 1), round(X1, 1), round(Y1, 1)], rc=RC, pal=PAL, names=names,
           rings=rings_o, attr=attr, elev=elev, cyl=[[round(v, 2) for v in c_] for c_ in CYL], box3=BOX3, label=LABEL + gadehuse.sukker.SKILTE, shops=shops, blank=blank, deco=deco, pylons=pylons, hand=hand, hblock=hblock, bars=[v for b_ in hospital.BARS for v in b_], deck=pz(deck), dwall=pz(dwall), upid=sorted(UPID), under=grave.out(lambda p: [BT_[k] for k in BTREE_.query(p.buffer(1.2))]), signs=tsigns, pois=tpois, roads=roads, lanes=[v for t_, p_, w_ in cykel.lanes() + gadehuse.brovejen.STRIBER + gadehuse.oestrealle2.STRIBER + gadehuse.kringel.STRIBER + gadehuse.kringel2.STRIBER + gadehuse.aage2.STRIBER + gadehuse.tvaer3.STRIBER + gadehuse.noerre.STRIBER + gadehuse.soender.STRIBER + gadehuse.nbouley.STRIBER + gadehuse.nbouley3.STRIBER + gadehuse.nybro.STRIBER + gadehuse.toldbod.STRIBER + gadehuse.stengade.STRIBER + gadehuse.slotsport.STRIBER + gadehuse.moelle.STRIBER + gadehuse.tinghus.STRIBER + gadehuse.skovboul.STRIBER + gadehuse.thorsen.STRIBER + gadehuse.thorsen2.STRIBER + gadehuse.baagoe.STRIBER+gadehuse.brorson.STRIBER+gadehuse.ingemann.STRIBER+gadehuse.hoest.STRIBER+gadehuse.hpjens.STRIBER+gadehuse.nielsen.STRIBER+gadehuse.hemming.STRIBER+gadehuse.pmoller.STRIBER+gadehuse.bispegade.STRIBER+gadehuse.groennegade.STRIBER+gadehuse.rosendahl.STRIBER+gadehuse.fejoe.STRIBER for q_ in grave.dry(p_) for v in [t_, int(w_ * 10)] + enc(q_)],
           water=[[enc(list(g.exterior.coords)[:-1])] + [enc(list(r.coords)[:-1]) for r in g.interiors if Polygon(r).area > 20] for g in water],
           trees=[v for t in trees for v in (dm(t[0]), dm(t[1]), int(round(t[2] * 100)))])
json.dump(out, open('town.json', 'w'), separators=(',', ':'))
import os; print('town.json', os.path.getsize('town.json') // 1024, 'KB', 'tex_land.png', os.path.getsize('tex_land.png') // 1024, 'KB')
