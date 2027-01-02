# The villa quarter round Tunoevej, Danmarksvej and Jyllandsvej, rebuilt house by house.
# Reference only, no imagery included: Street View October 2025 (parts of Danmarksvej July 2021). Outlines: OpenStreetMap.
# Guessed: all heights, window placing, the sides facing gardens, flat ground (some plots on Tunoevej are raised), and every house
# that stands behind a hedge or out of sight - those get the look that is common in the quarter (they are marked G below).
import json, math, random
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union
from shapely import affinity
import geo
from huse import GLASS
from gadehuse import Hus, B, WHITE, LGREY, GREY, STONE, DARK, haek, bar
from hospital import Bygning, _el, osm, geoms, ZINC, FELT

import gadehuse as _GH
SKIP, HOUSES, YARDS = set(_GH.gedservej6.OSM + _GH.gedservej7.OSM + _GH.gedservej8.OSM + _GH.solvej.OSM + _GH.solvej2.OSM + _GH.oestrealle.OSM + _GH.oestrealle2.OSM + _GH.oestrealle3.OSM + _GH.oestrealle4.OSM + _GH.hansd.OSM + _GH.finsens.OSM + _GH.freuchen.OSM+_GH.groenland.OSM+_GH.norgesvej.OSM+_GH.finland.OSM+_GH.island.OSM+_GH.tesdorpf.OSM+_GH.roald.OSM+_GH.nansen.OSM+_GH.jesjessen.OSM+_GH.jesjessen2.OSM+_GH.jesjessen3.OSM+_GH.kringel.OSM+_GH.kringel2.OSM+_GH.aage.OSM+_GH.aage2.OSM+_GH.tvaer.OSM+_GH.tvaer2.OSM+_GH.tvaer3.OSM+_GH.noerre.OSM+_GH.noerre2.OSM+_GH.engboul.OSM+_GH.engboul2.OSM + _GH.engboul3.OSM + _GH.engboul4.OSM + _GH.nbouley.OSM + _GH.nbouley2.OSM + _GH.nbouley3.OSM + _GH.nbouley4.OSM + _GH.nybro.OSM + _GH.toldbod.OSM + _GH.stengade.OSM + _GH.slotsport.OSM + _GH.moelle.OSM + _GH.tinghus.OSM + _GH.skovboul.OSM + _GH.thorsen.OSM + _GH.thorsen2.OSM + _GH.baagoe.OSM+_GH.brorson.OSM+_GH.ingemann.OSM+_GH.hoest.OSM+_GH.hpjens.OSM+_GH.nielsen.OSM+_GH.hemming.OSM+_GH.pmoller.OSM+_GH.bispegade.OSM+_GH.groennegade.OSM+_GH.rosendahl.OSM+_GH.fejoe.OSM), [], []          # already built by hand in gedservej6.py
YEL, CREAMB, REDB, BRB, MIXB = B(.50, .39, .22), B(.60, .52, .36), B(.31, .11, .07), B(.38, .25, .14), B(.31, .24, .17)
PLW, PLG, PLY = (.74, .74, .71), (.55, .56, .56), (.72, .50, .16)
BLK, DGR, BRN, RED, GRY = (.042, .043, .048), (.085, .085, .09), (.15, .085, .06), (.45, .14, .065), (.20, .20, .21)
WOOD, DWOOD = (.13, .07, .035), (.045, .035, .03)

class Villa(Bygning):
    def __init__(h, name): Hus.__init__(h, name); h.pois, h.solid = [], []; HOUSES.append(h)

def rects(p):
    """the outline cut into at most three rectangles, largest first, lined up with its longest wall"""
    cs = list(p.minimum_rotated_rectangle.exterior.coords)
    a, b = max(zip(cs, cs[1:]), key=lambda s: math.dist(*s)); ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); o = p.centroid
    q = affinity.rotate(p, -ang, origin=o).simplify(.4); out = []; rest = q
    def lines(v):
        L = []
        for x in sorted(v):
            if not L or x - L[-1] > .9: L.append(x)
            else: L[-1] = (L[-1] + x) / 2
        return L
    xs, ys = lines([c[0] for c in q.exterior.coords]), lines([c[1] for c in q.exterior.coords])
    for _ in range(3):
        best = None
        for i, x0 in enumerate(xs):
            for x1 in xs[i + 1:]:
                for j, y0 in enumerate(ys):
                    for y1 in ys[j + 1:]:
                        r = box(x0, y0, x1, y1)
                        if min(x1 - x0, y1 - y0) > 2.6 and r.intersection(rest).area > .86 * r.area and (not best or r.area > best.area): best = r
        if not best or best.area < 14: break
        out.append(best); rest = rest.difference(best)
    if not out: out = [box(*q.bounds)]
    res = []
    for r in out:
        x0, y0, x1, y1 = r.bounds
        c = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)] if x1 - x0 >= y1 - y0 else [(x1, y0), (x1, y1), (x0, y1), (x0, y0)]
        res.append([affinity.rotate(Point(v), ang, origin=o).coords[0] for v in c])
    return res

def villa(i, wall=YEL, roof=BLK, kind='gable', e=2.75, r=1.9, gav=None, frame=WHITE, chim=False, solar=False, sp=3.6):
    """kind: 'hip', 'gable', 'flat'. gav = colour of the gable ends when they are not the wall's own"""
    SKIP.add(i); p = osm(i)
    if p.geom_type != 'Polygon': p = max(geoms(p), key=lambda g: g.area)
    h = Villa(f'villa {i}'); R = rects(p); flat = kind == 'flat'
    h.krop(p, e, wall, [(.95, 2.15)] if e < 4 else [(.95, 2.15), (3.55, 4.75)], sp=sp, w=1.35, nx=2, nz=1, lid=flat, top=roof if flat else FELT,
           frame=frame, cap=DWOOD if flat else None, minl=2.4)
    if not flat:
        for k, q in enumerate(R):
            D = math.dist(q[1], q[2]); rr = r * min(1.0, max(.55, D / math.dist(R[0][1], R[0][2])))
            h.tag(q, e + .02 * k, rr, roof, (1, 1) if kind == 'hip' else (0, 0), wall=gav or wall, ov=.45)
        a, b = R[0][0], R[0][1]; f = h.face(a, b); D = math.dist(R[0][1], R[0][2])
        if chim: x, y, _ = f.p(f.L * .7, 0, -D / 2 + .7); h.kasse((x, y), .55, .55, e + r * .4, e + r + .55, wall[:3])
        if solar:                                        # panels on both slopes
            k = r / (D / 2)
            for v0, v1 in ((D * .12, D * .40), (D * .88, D * .60)):
                s = 2.5
                while s + 4.2 < f.L - 2:
                    z = lambda v: e + k * min(v, D - v) + .06
                    h.slope([f.p(s, z(v0), -v0), f.p(s + 4.2, z(v0), -v0), f.p(s + 4.2, z(v1), -v1), f.p(s, z(v1), -v1)], (.022, .03, .055)); s += 5.4
    h.slut(); return h

def shed(i, wall=PLG, roof=FELT, e=2.3):
    SKIP.add(i); h = Villa(f'skur {i}'); h.krop(osm(i), e, wall, (), top=roof, cap=DWOOD); h.slut()

# ------------------------------------------------------------------ the houses, street by street
# Tunoevej has its own file
ROADS = {i: LineString([geo.xy(p) for p in next(e for e in _el if e['id'] == i and e['type'] == 'way')['geometry']]) for i in (30081905, 30082204, 30082045, 25507605)}
import sys, tunoevej
tunoevej.build(sys.modules[__name__])
import sydkvarter
sydkvarter.build(sys.modules[__name__])
# the houses behind, seen only between the others
villa(614429224, PLW, DGR, 'gable', e=2.7, r=4.4, gav=DWOOD, frame=DARK)                        # nr. 10: tall dark gable
villa(614429070, REDB, BLK, 'gable', r=1.9)                                                     # red brick with white trim
villa(614429726, MIXB, BLK, 'hip', r=1.8, frame=DARK)
villa(614429291, REDB, DGR, 'gable', r=1.8)
villa(614431226, YEL, BLK, 'gable', r=1.7, gav=DWOOD, frame=DARK)                               # nr. 12's neighbour: black gable boards
villa(614428995, PLW, DGR, 'gable', r=1.4)

# the long single-storey rows north-east of Jyllandsvej: red brick, red tiles, solar panels
B_ = {e['id']: e for e in _el if e.get('tags', {}).get('building') and e['type'] == 'way'}
for i in (1507402288, 1507402289, 9164150):
    if i in B_ and osm(i).area > 300: villa(i, REDB, RED, 'gable', e=2.6, r=2.1, solar=True, sp=3.0)

# everything else along the three streets (G): out of sight behind hedges, so the common look of the quarter
LOOKS = [(YEL, BLK, 'hip'), (YEL, BLK, 'gable'), (REDB, DGR, 'gable'), (YEL, BRN, 'gable'), (BRB, BLK, 'hip'), (REDB, BLK, 'gable')]
for i, e in sorted(B_.items()):
    if i in SKIP or e['tags']['building'] not in ('detached', 'house', 'yes'): continue
    p = osm(i)
    if not 60 <= p.area <= 340 or min(p.distance(l) for l in ROADS.values()) > 28: continue
    villa(i, *LOOKS[i % len(LOOKS)])

# the chestnuts and young trees on the green (hedges and walls are with each plot)
HOUSES[-1].trees = list(getattr(HOUSES[-1], 'trees', None) or []) + [(1296, -1027, 1.35), (1289, -1036, 1.25), (1297, -1046, 1.1),
    (1289, -1052, .75), (1293, -1062, .7), (1320, -1047, .8), (1317, -1066, .9), (1323, -1060, .7)]
