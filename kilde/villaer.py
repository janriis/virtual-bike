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

SKIP, HOUSES = set(), []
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
# Tunoevej
villa(614431146, YEL, BLK, 'hip', frame=DARK)                                                   # nr. 2: yellow brick, hipped black tiles
villa(614427792, YEL, BLK, 'hip', frame=DARK, chim=True)                                        # yellow bungalow with chimney
villa(614431626, YEL, DGR, 'gable', gav=WOOD)                                                   # brown cladding in the gable
villa(614431772, BRB, BLK, 'gable', r=2.3, gav=DWOOD, frame=DARK)
villa(614431647, YEL, BLK, 'hip', frame=DARK)                                                   # nr. 8: long front, carport
villa(614428270, YEL, BLK, 'gable', e=2.7, r=4.2, frame=DARK)                                   # nr. 12: steep tiled roof, one and a half storeys
villa(614431007, CREAMB, BRN, 'gable', gav=DWOOD, frame=DARK)
villa(614430047, YEL, DGR, 'gable', r=1.3)                                                      # nr. 13: long low house
villa(614430994, CREAMB, BRN, 'gable', r=2.2, gav=WOOD)                                         # pale brick, wooden gable
villa(614427879, BRB, DGR, 'flat', e=5.6, frame=DARK)                                           # nr. 14: two storeys, flat roof
villa(614430460, YEL, DGR, 'flat', e=2.9)
villa(614429833, PLW, BLK, 'gable', r=1.6, frame=DARK)
villa(614431536, (.10, .075, .05), DGR, 'flat', e=5.4, frame=DARK)                              # dark house with balcony up the slope
villa(614430503, PLW, DGR, 'gable', r=1.5)                                                      # G
villa(614430138, YEL, BLK, 'gable', r=2.1, frame=WHITE)                                         # Danmarksvej/Tunoevej, with the glass wing
# Jyllandsvej
villa(614430834, REDB, BLK, 'gable', r=2.6)
villa(614429894, BRB, BLK, 'hip', r=1.7, frame=DARK)                                            # nr. 12: brown-yellow brick, wide eaves
villa(614429224, PLW, DGR, 'gable', e=2.7, r=4.4, gav=DWOOD, frame=DARK)                        # nr. 10: tall dark gable
villa(614431528, REDB, BLK, 'gable', r=1.8)
villa(614431460, REDB, DGR, 'gable', r=2.0)
villa(614428587, YEL, BRN, 'gable', r=2.0, gav=DWOOD)
villa(614428949, BRB, BLK, 'hip', r=1.7, frame=DARK)
villa(614429070, REDB, BLK, 'gable', r=1.9)                                                     # red brick with white trim
villa(614430555, DWOOD, BLK, 'gable', r=2.8, gav=DWOOD)
villa(614429726, MIXB, BLK, 'hip', r=1.8, frame=DARK)
villa(614430915, YEL, BRN, 'gable', r=1.7)
villa(614429991, YEL, BLK, 'hip', r=1.8, frame=DARK)
villa(614428486, YEL, BLK, 'hip', r=1.7, frame=DARK)
villa(614429291, REDB, DGR, 'gable', r=1.8)
villa(614431226, YEL, BLK, 'gable', r=1.7, gav=DWOOD, frame=DARK)                               # nr. 12's neighbour: black gable boards
# Danmarksvej
villa(614428427, PLW, DGR, 'gable', r=2.2, frame=DARK)                                          # white render, gable to the street
villa(614430978, YEL, BLK, 'gable', r=2.0)
villa(614429827, YEL, BLK, 'gable', r=1.8)                                                      # long yellow house
villa(614427811, PLG, RED, 'gable', e=2.8, r=3.6)                                               # pale house with red tiles at Gedservej
villa(614429171, REDB, RED, 'gable', r=2.6)
villa(614431033, PLW, GRY, 'gable', e=2.9, r=3.4)                                               # white, one and a half storeys
villa(614431509, YEL, BRN, 'gable', r=1.9)
villa(614430304, PLW, GRY, 'gable', r=1.8)
villa(614429056, REDB, DGR, 'gable', r=2.2)
villa(614427717, REDB, DGR, 'gable', r=2.6)
villa(614428995, PLW, DGR, 'gable', r=1.4)
villa(614430853, PLW, BLK, 'gable', r=2.2)
villa(614428847, PLY, RED, 'gable', r=2.2)                                                      # yellow render at Finlandsvej
villa(614431540, PLW, GRY, 'gable', r=2.0)
villa(614427114, REDB, RED, 'gable', e=2.9, r=3.8, chim=True)                                   # red brick, steep red roof

# the long single-storey rows between Jyllandsvej and Danmarksvej: red brick, red tiles, solar panels
B_ = {e['id']: e for e in _el if e.get('tags', {}).get('building') and e['type'] == 'way'}
for i in (319753898, 319753899, 1507402285, 1507402288, 1507402289, 9164150):
    if i in B_ and osm(i).area > 300: villa(i, REDB, RED, 'gable', e=2.6, r=2.1, solar=True, sp=3.0)

# everything else along the three streets (G): out of sight behind hedges, so the common look of the quarter
ROADS = {i: LineString([geo.xy(p) for p in next(e for e in _el if e['id'] == i and e['type'] == 'way')['geometry']]) for i in (30081905, 30082204, 30082045, 25507605)}
LOOKS = [(YEL, BLK, 'hip'), (YEL, BLK, 'gable'), (REDB, DGR, 'gable'), (YEL, BRN, 'gable'), (BRB, BLK, 'hip'), (REDB, BLK, 'gable')]
for i, e in sorted(B_.items()):
    if i in SKIP or e['tags']['building'] not in ('detached', 'house', 'yes'): continue
    p = osm(i)
    if not 60 <= p.area <= 340 or min(p.distance(l) for l in ROADS.values()) > 28: continue
    villa(i, *LOOKS[i % len(LOOKS)])

# ------------------------------------------------------------------ hedges, low walls, trees
def greens():
    h = Villa('Hække, Jyllandsvej-kvarteret'); houses = unary_union([p for x in HOUSES[:-1] for p in x.solid]).buffer(1.0)
    others = [LineString([geo.xy(p) for p in e['geometry']]) for e in _el if e['type'] == 'way' and e.get('tags', {}).get('highway') and len(e.get('geometry', [])) > 1]
    cross = unary_union([l.buffer(4.6, cap_style=2) for l in others if l.intersects(box(900, -1700, 1420, -900))])
    GRN, BEECH, WALL = (.045, .085, .025), (.07, .075, .025), (.33, .31, .28)
    south = lambda i: LineString(list(ROADS[i].coords)[::-1])
    L_ = {'J': ROADS[30081905], 'T': ROADS[30082204], 'Ds': ROADS[30082045], 'Dn': south(25507605)}
    # (street, from, to along it, side +1 = left of travel, height, colour)
    H = [('J', 4, 35, 1, 1.8, GRN), ('J', 4, 35, -1, 1.7, GRN), ('J', 38, 70, 1, 1.1, BEECH), ('J', 38, 70, -1, 1.2, GRN), ('J', 72, 104, -1, .9, WHITE),
         ('J', 106, 140, 1, 1.6, GRN), ('J', 106, 140, -1, 1.4, GRN), ('J', 140, 178, 1, 1.8, GRN), ('J', 140, 178, -1, 1.7, GRN), ('J', 180, 452, 1, .85, BEECH),
         ('J', 182, 280, -1, 1.2, GRN), ('J', 282, 318, -1, 1.8, GRN), ('J', 320, 450, -1, .75, GRN),
         ('T', 4, 33, 1, 1.0, GRN), ('T', 4, 33, -1, 1.1, GRN), ('T', 68, 100, -1, 1.4, GRN), ('T', 102, 140, 1, .55, WALL), ('T', 102, 140, -1, .7, WALL), ('T', 170, 228, -1, .65, WALL),
         ('Ds', 30, 100, 1, 1.2, GRN), ('Ds', 30, 100, -1, .9, GRN), ('Ds', 102, 262, -1, .7, GRN),
         ('Dn', 108, 275, 1, 1.5, GRN), ('Dn', 108, 275, -1, 1.5, GRN)]
    n = 0
    for st, s0, s1, side, z, col in H:
        ln = L_[st]; s1 = min(s1, ln.length - 2)
        def at(s):
            a, b = ln.interpolate(max(0, s - 1)), ln.interpolate(min(ln.length, s + 1)); p = ln.interpolate(s); d = math.hypot(b.x - a.x, b.y - a.y)
            return (p.x - (b.y - a.y) / d * 5.7 * side, p.y + (b.x - a.x) / d * 5.7 * side)
        s = s0
        while s < s1 - 1.5:
            t = min(s1, s + 5.0); n += 1
            if n % 5 == 0: s = s + 3.4; continue          # a driveway
            a, b = at(s), at(t); seg = LineString([a, b])
            if not seg.intersects(houses) and not seg.intersects(cross):
                if col in (WHITE, WALL): bar(h, a, b, .25, z, col)
                else: haek(h, a, b, .7, z, n, col, 6)
            s = t
    h.trees = [(1150.5, -1324, 1.6), (1296, -1027, 1.35), (1289, -1036, 1.25), (1297, -1046, 1.1)]     # the red beech at nr. 8, the chestnuts on the green
    h.slut()
greens()
