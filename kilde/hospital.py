# The hospital (Sjaellands Universitetshospital, Nykoebing F.) and Fjordvej from Strandboulevarden to Gedservej's end, rebuilt building by building.
# Reference only, no imagery included: Street View September 2025 (all fronts towards Fjordvej, Hospitalsvej, Colbjoernsensvej, Ejegodvej, Strandboulevarden and the
# hospital's own road) and an aerial picture. Outlines: OpenStreetMap. The new ward building: aerial picture, press photos from August 2026 and the hospital's own illustrations.
# Guessed: all heights, the sides facing yards, flat ground (the hospital really stands on a slope down to the water).
import json, math, os, random
import shapely
from shapely.geometry import Polygon, MultiPolygon, Point, LineString
from shapely.ops import unary_union
import geo
from huse import GLASS
from gadehuse import Hus, B, P, WHITE, CREAM, LGREY, GREY, STONE, DARK, BLACK, SLATE, TILE, TILEB, haek, bar, railing

SENGEBYGNING_FAERDIG = False      # the new ward building: False = concrete shell with crane (as in August 2026), True = red brick as in the plans (expected 2029)

HRB, MRB, DRB, ORB, YB = B(.30, .115, .075), B(.35, .125, .08), B(.23, .085, .06), B(.42, .16, .09), B(.50, .39, .22)      # brick: hospital, flats, dark, orange, yellow
RT, OT, BT, FELT = (.36, .10, .055), (.45, .14, .065), (.17, .085, .06), (.13, .13, .135)                                       # tiles: red, orange, brown; roofing felt
PANEL, BEIGE, ZINC, HEDGE = (.72, .72, .69), (.50, .46, .39), (.27, .29, .31), (.045, .085, .025)
_dir = os.path.dirname(os.path.abspath(__file__)); _el = json.load(open(os.path.join(_dir, 'by_osm.json')))['elements']
def osm(i):
    e = next(e for e in _el if e['id'] == i and 'building' in e.get('tags', {}))
    if e['type'] == 'way': return Polygon([geo.xy(p) for p in e['geometry']]).buffer(0)
    r = lambda role: unary_union([g for g in shapely.polygonize([LineString([geo.xy(p) for p in m['geometry']]) for m in e['members'] if m.get('geometry') and m['role'] == role]).geoms])
    return r('outer').difference(r('inner')).buffer(0)
SKIP, HOUSES = set(), []

# ------------------------------------------------------------------ tools
def geoms(p, m=.5): return [g for g in getattr(p, 'geoms', [p]) if g.geom_type == 'Polygon' and g.area > m]
def rect(a, b, D):                                     # a -> b along the outer wall (outside to the right), D metres deep
    L = math.dist(a, b); t = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = (-t[1] * D, t[0] * D); return [a, b, (b[0] + n[0], b[1] + n[1]), (a[0] + n[0], a[1] + n[1])]
def grow(r, d0, d1):                                   # longer (or shorter) at the ends
    a, b, c, d = r; L = math.dist(a, b); t = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); m = lambda p, k: (p[0] + t[0] * k, p[1] + t[1] * k); return [m(a, -d0), m(b, d1), m(c, d1), m(d, -d0)]
def rows(z, n, fh=3.3, wh=1.6): return [(z + i * fh, z + i * fh + wh) for i in range(n)]
class Bygning(Hus):
    def __init__(h, name): super().__init__(name); h.pois, h.solid = [], []; HOUSES.append(h)
    def krop(h, poly, e, wall, win=(), sp=3.0, w=1.5, nx=2, nz=2, z0=0, base=None, kant=0, skjul=(), frame=WHITE, kaelder=False, blind=None, fs=None, top=FELT, cap=None, sill=STONE, lid=True, minl=2.6, solid=True):
        """walls round an outline with rows of windows. skjul = [(polygon, height)] of neighbours that cover the wall; blind(m, n) = True for walls without windows; fs(face, m) may dress a wall itself"""
        for g in geoms(poly):
            g = shapely.geometry.polygon.orient(g.simplify(.12)); 
            if solid: h.solid.append(Polygon(g.exterior) if z0 < 3 else g.buffer(0)) if z0 < 3 else None
            for r in [g.exterior] + list(g.interiors):
                cs = list(r.coords)
                for a, b in zip(cs, cs[1:]):
                    if math.dist(a, b) < .02: continue
                    f = h.face(a, b); L = f.L; f.rect(0, L, z0, e, wall)
                    if base: f.rect(0, L, 0, *base, .03)
                    if cap: f.box(-.05, L + .05, e - .18, e + .14, cap, .07, -.22)
                    if fs and fs(f, f.p(L / 2, 0)[:2]): continue
                    if L < minl or blind and blind(f.p(L / 2, 0)[:2], f.n): continue
                    n = max(1, round((L - .6) / sp))
                    for i in range(n):
                        s = (i + .5) * L / n; q = Point(f.p(s, 0, .6)[:2]); cov = max([z for p_, z in skjul if p_.contains(q)], default=0)
                        for a_, b_ in win:
                            if a_ < cov + .2: continue
                            f.rect(s - w / 2 - .06, s + w / 2 + .06, a_ - .13, a_, sill, .07); f.window(s, a_, b_, w, nx, nz, frame, .08)
                        if kaelder and cov < .5: f.window(s, .35, .95, w * .75, nx, 1, frame, .06)
            if lid: h.flad(g, e - .06, top)
    def flad(h, g, z, c):
        for t in shapely.constrained_delaunay_triangles(g).geoms: q = list((t if t.exterior.is_ccw else shapely.reverse(t)).exterior.coords)[:3]; h.quad([(*p[:2], z) for p in q + q[-1:]], c, True)
    def tag(h, r4, e, r, c, hip=(1, 1), wall=None, ov=.4, vent=0, skor=()):
        """pitched roof on a rectangle a, b, c, d with the ridge along a -> b"""
        a, b, *_ = r4; f = h.face(a, b); L, D = f.L, math.dist(r4[1], r4[2]); g = lambda u, v, z: f.p(u, z, -v); k = r / (D / 2); z0 = e - k * ov; r0, r1 = (D / 2 if hip[0] else -ov * .6), (L - D / 2 if hip[1] else L + ov * .6)
        u0, u1 = -(ov if hip[0] else ov * .6), L + (ov if hip[1] else ov * .6)
        if r0 > r1: r0 = r1 = L / 2
        for v in (-ov, D + ov): h.slope([g(u0, v, z0), g(u1, v, z0), g(r1, D / 2, e + r), g(r0, D / 2, e + r)], c)
        for v, w_ in ((-ov, 0), (D + ov, D)): h.ned([g(u0, v, z0), g(u1, v, z0), g(u1, w_, e), g(u0, w_, e)])          # underside of the eaves and of the gable overhang
        for x, u, w_ in ((hip[0], u0, 0), (hip[1], u1, L)):
            for v in (-ov, D + ov): x or h.ned([g(u, v, z0), g(w_, v, z0), g(w_, D / 2, e + r - .02), g(u, D / 2, e + r - .02)])
        for x, u, w_, p, q in ((hip[0], u0, 0, D + ov, -ov), (hip[1], u1, L, -ov, D + ov)):                             # the same eaves and gutter at a hipped end
            if x: h.ned([g(u, -ov, z0), g(u, D + ov, z0), g(w_, D, e), g(w_, 0, e)]); F = h.face(g(u, p, 0)[:2], g(u, q, 0)[:2]); F.box(0, F.L, z0 - .1, z0 + .05, ZINC, .1, 0); h.ned([F.p(0, z0 - .1, 0), F.p(F.L, z0 - .1, 0), F.p(F.L, z0 - .1, .1), F.p(0, z0 - .1, .1)], ZINC)
        for x, u, rr, w in ((hip[0], u0, r0, h.face(r4[3], a)), (hip[1], u1, r1, h.face(b, r4[2]))):
            if x: h.slope([g(u, -ov, z0), g(u, D + ov, z0), g(rr, D / 2, e + r), g(rr, D / 2, e + r)], c)
            elif wall: w.poly([(0, e), (w.L, e), (w.L / 2, e + r)], wall)
        for v0 in (-ov, D + ov): F = h.face(g(u0, v0, 0)[:2], g(u1, v0, 0)[:2]) if v0 < 0 else h.face(g(u1, v0, 0)[:2], g(u0, v0, 0)[:2]); F.box(0, F.L, z0 - .1, z0 + .05, ZINC, .1, 0); h.ned([F.p(0, z0 - .1, 0), F.p(F.L, z0 - .1, 0), F.p(F.L, z0 - .1, .1), F.p(0, z0 - .1, .1)], ZINC); h.quad([F.p(F.L, z0 - .1, -.02), F.p(0, z0 - .1, -.02), F.p(0, z0 + .02, -.02), F.p(F.L, z0 + .02, -.02)], ZINC)
        for i in range(vent): u = L * (i + .5) / vent; p = g(u, D / 2 - 1.2, 0); h.kasse(p[:2], .35, .35, e + r - 1.4, e + r + .3, ZINC)
        for s in skor: p = g(s * L, D / 2, 0); h.kasse(p[:2], .9, .7, e + r - .6, e + r + 1.1, HRB); h.kasse(p[:2], 1.0, .8, e + r + 1.1, e + r + 1.22, GREY)
    def ned(h, q, c=(.42, .41, .39)):                  # a surface that faces down
        (ax, ay, _), (bx, by, _), (cx, cy, _) = q[:3]; h.quad(q[::-1] if (bx - ax) * (cy - ay) - (by - ay) * (cx - ax) > 0 else q, c)
    def kasse(h, p, w, d, z0, z1, c, t=(1, 0), solid=False):
        n = (-t[1], t[0]); q = [(p[0] + t[0] * x * w / 2 + n[0] * y * d / 2, p[1] + t[1] * x * w / 2 + n[1] * y * d / 2) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; h.block(q, z0, z1, c)
        if solid: h.solid.append(Polygon(q))
    def slut(h, *pois):
        u = unary_union([p.buffer(.02) for p in h.solid] + list(h.parts)); h.parts = [Polygon(g.exterior).simplify(.1) if not g.interiors else g for g in geoms(u, .02)]; h.parts = [q for g in h.parts for q in ([g] if not g.interiors else opdel(g))]
        h.foot = max(h.parts, key=lambda g: g.area); h.pois = list(pois); return h
def opdel(g):                                          # an outline with a yard inside becomes two without holes
    x0, y0, x1, y1 = g.bounds; c = g.interiors[0].centroid; out = []
    for q in (shapely.box(x0 - 1, y0 - 1, c.x, y1 + 1), shapely.box(c.x, y0 - 1, x1 + 1, y1 + 1)):
        for k in geoms(g.intersection(q)): out += [k] if not k.interiors else opdel(k)
    return out
def doer(h, f, x, w=1.9, z0=0, hh=2.35, c=DARK, tag=1.3, halv=WHITE, bue=False):      # entrance with glazed door and canopy
    f.rect(x - w / 2 - .1, x + w / 2 + .1, z0, z0 + hh + .1, halv, .06); f.window(x, z0 + .05, z0 + hh, w, 2, 1, halv, .1, .08); f.box(x - w / 2 - .4, x + w / 2 + .4, z0 + hh + .25, z0 + hh + .42, halv, tag, 0)
    if bue: f.poly([(x + (w / 2 + .4) * math.cos(t), z0 + hh + .42 + .2 * math.sin(t)) for t in [math.pi * i / 8 for i in range(9)]], halv, tag)
def pipe(f, x, z, c=(.33, .35, .36)): f.box(x - .06, x + .06, .1, z, c, .16)
def skilt(name, p, n, w, z0, z1, txt, bg='#0b6a72', fg='#ffffff', solid=True):          # free-standing sign seen from both sides
    h = Bygning(name); t = (-n[1], n[0]); a, b = (p[0] - t[0] * w / 2, p[1] - t[1] * w / 2), (p[0] + t[0] * w / 2, p[1] + t[1] * w / 2); q = [a, b, (b[0] - n[0] * .16, b[1] - n[1] * .16), (a[0] - n[0] * .16, a[1] - n[1] * .16)]
    h.block(q, z0, z1, (.02, .16, .18)); 
    if z0 > .2: [h.kasse((c[0] - n[0] * .08, c[1] - n[1] * .08), .1, .1, 0, z0, ZINC, t) for c in (a, b)]
    for f in (h.face(a, b), h.face(q[2], q[3])):
        k = len(txt)
        for i, s in enumerate(txt): f.label(w / 2, z1 - (i + .6) * (z1 - z0) / (k + .2), min(w - .15, .105 * len(s) + .25), min(.32, (z1 - z0) / (k + .6)), .03, s, fg, bg)
    if solid: h.solid.append(Polygon(q))
    else: h.solid.append(Point(p).buffer(.1))
    return h.slut()

# ------------------------------------------------------------------ the hospital
def hovedbygning():
    foot = osm(8520033); SKIP.add(8520033)
    R = dict(N=rect((-426, 1160), (-520.4, 1236.2), 17), S=rect((-551.0, 1193.6), (-478.2, 1134.6), 13.3), SE=rect((-478.6, 1129.8), (-459.6, 1114.4), 13), NV=rect((-570.4, 1203.5), (-546, 1183.8), 13.3), SV=rect((-558.3, 1159.7), (-533.7, 1189.8), 13.3), SA=rect((-495.1, 1108.9), (-474, 1134.5), 13.2))
    K = {k: Polygon(v) for k, v in R.items()}; eN, eS = 12.6, 16.6
    n = K['N'].buffer(.4).intersection(foot); hi = unary_union([K[k].buffer(.35) for k in ('S', 'SE', 'NV', 'SV', 'SA')]).intersection(foot); rest = foot.difference(unary_union([n, hi]).buffer(.05)).buffer(-.3).buffer(.3)
    ends = [Polygon([(-560.2, 1161.3), (-562.9, 1158), (-569.1, 1163.1), (-566.6, 1166.2)]), Polygon([(-497.2, 1110.5), (-499.9, 1107.2), (-506.2, 1112.2), (-503.5, 1115.5)]), Polygon([(-569.6, 1204.5), (-572, 1206.4), (-563.7, 1213.5), (-555, 1210), (-558, 1207)])]
    east = Polygon([(-437, 1147), (-431, 1143.6), (-422.8, 1136.8), (-429, 1130), (-419, 1121), (-407, 1124), (-390, 1149), (-422, 1166)]).intersection(foot).difference(n)
    bay = unary_union([q.buffer(.4) for q in ends]).intersection(foot).difference(hi); oval = Polygon([(-491.7, 1212.9), (-493.9, 1220.7), (-494, 1225.8), (-493, 1228.4), (-491.7, 1229.8), (-488.7, 1230.9), (-486.9, 1230.6), (-484.9, 1229.7), (-478.3, 1224.5), (-475.6, 1221.2), (-473.5, 1217.5), (-471.3, 1211.8), (-470.5, 1207.1), (-470.7, 1204.8), (-471.7, 1202.1), (-474.4, 1199.2)])
    rest = rest.difference(unary_union([bay, oval.buffer(.3), east]))
    a = Bygning('Sygehuset, hovedbygning'); cov = [(hi, eS), (rest, 7.4), (east, 4.6), (oval, 4.2)]
    a.krop(n, eN, HRB, rows(2.3, 3, 3.5, 1.9), sp=3.1, w=1.55, nx=2, nz=2, kaelder=True, skjul=cov, lid=False); a.tag(R['N'], eN, 5.6, BT, (1, 1), vent=9)
    b = Bygning('Sygehuset, sengefløj mod vandet'); cov = [(n, eN), (rest, 7.4), (bay, eS)]
    b.krop(hi, eS, HRB, rows(1.1, 5, 3.2, 1.45), sp=3.0, w=1.25, nx=2, nz=1, skjul=cov, lid=False)
    for k, hip in (('S', (0, 0)), ('SE', (0, 0)), ('NV', (1, 0)), ('SV', (1, 0)), ('SA', (1, 0))): b.tag(R[k], eS, 5.2, RT, hip, wall=HRB if k in ('S', 'SE') else None)
    b.krop(bay, eS - .3, PANEL, rows(.8, 5, 3.2, 2.2), sp=2.1, w=1.7, nx=2, nz=1, lid=True, cap=PANEL, minl=1.2, skjul=[(hi, 40)])
    c = Bygning('Sygehuset, mellembygninger'); c.krop(rest, 7.4, HRB, rows(1.1, 2, 3.2, 1.5), sp=3.2, w=1.4, skjul=[(n, 40), (hi, 40), (east, 4.6), (oval, 5)], cap=ZINC)
    d = Bygning('Sygehuset, akutmodtagelse'); d.krop(east, 4.6, HRB, rows(1.0, 1, 3, 2.1), sp=3.4, w=2.4, nx=2, nz=1, frame=DARK, cap=ZINC, skjul=[(n, 40), (rest, 40)]); q = Polygon([(-424, 1160), (-398, 1146.5), (-407, 1130), (-430, 1147)]).intersection(east.buffer(-1.5)); d.krop(q, 8.2, (.20, .21, .215), rows(5.6, 1, 3, 1.3), sp=3.4, w=2.2, nx=2, nz=1, z0=4.5, frame=DARK, cap=ZINC, top=(.10, .12, .055), solid=False)
    p = Bygning('Sygehuset, indgang'); g = shapely.geometry.polygon.orient(oval); cs = list(g.exterior.coords)      # oval glass pavilion under a wide dark disc
    for u, v in zip(cs, cs[1:]):
        f = p.face(u, v)
        if n.buffer(.5).contains(Point(f.p(f.L / 2, 0, .3)[:2])): continue
        m = max(1, round(f.L / 1.5)); f.rect(0, f.L, 0, 4.1, (.07, .10, .115)); f.rect(0, f.L, 0, .3, DARK, .04); [f.box(i * f.L / m - .04, i * f.L / m + .04, .1, 4.1, DARK, .08) for i in range(m + 1)]; f.box(0, f.L, 2.5, 2.58, DARK, .07)
    disc = oval.buffer(2.6).simplify(.1).difference(n); p.krop(disc, 4.75, (.10, .065, .05), z0=4.1, solid=False, top=(.15, .12, .10)); p.solid.append(oval); [p.quad([(*q_[:2], 4.1) for q_ in (list((t if not t.exterior.is_ccw else shapely.reverse(t)).exterior.coords)[:3])] + [(*list((t if not t.exterior.is_ccw else shapely.reverse(t)).exterior.coords)[2][:2], 4.1)], (.30, .28, .25)) for g_ in geoms(disc) for t in shapely.constrained_delaunay_triangles(g_).geoms]
    f = p.face(cs[0], cs[1]); q = Point(-486.9, 1230.6)
    k = p.face((-478.3, 1224.5), (-488.7, 1230.9)); k.label(k.L / 2, 4.43, 5.2, .5, 2.75, 'Hovedindgang', '#ffffff', '')
    a.slut(('Sjællands Universitetshospital, Nykøbing F.', 'kultur', 'hospital', (-477, 1227))); b.slut(); c.slut(); d.slut(('Akutmodtagelse', 'kultur', 'hospital', (-405, 1160))); p.slut()

def y_floej():                                         # the 2018 wing: red brick, three floors, flat roof with solar cells
    foot = osm(601082572); SKIP.add(601082572); h = Bygning('Sygehuset, fløj fra 2018'); r = random.Random(4)
    def fs(f, m):
        if f.L < 6: return False
        n = max(1, round(f.L / 4.2))
        for z in (.9, 4.7, 8.5):
            for i in range(n): s = (i + .5) * f.L / n + r.choice((-.5, 0, .5)); f.window(s, z, z + 2.1, 1.7, 1, 1, WHITE, .08); f.window(s + 1.35, z, z + 2.1, .55, 1, 1, WHITE, .07)
        return True
    h.krop(foot, 12.2, MRB, rows(.9, 3, 3.8, 2.1), sp=3, w=1.2, nx=1, nz=1, fs=fs, cap=ZINC)
    for q in geoms(foot.buffer(-4.2)): h.krop(q, 14.2, (.24, .25, .26), z0=12.1, solid=False)
    [h.flad(q, 12.4, (.028, .04, .07)) for q in geoms(foot.buffer(-1.3).difference(foot.buffer(-3.7)))]; h.slut(('Sygehuset, fløj fra 2018', 'kultur', 'hospital', (-412, 1083)))
def sol(h, poly, z):                                   # solar panels lying in rows
    for g in geoms(poly):
        x0, y0, x1, y1 = g.bounds
        for i in range(int((x1 - x0) / 2.2)):
            for j in range(int((y1 - y0) / 1.5)):
                q = shapely.box(x0 + i * 2.2, y0 + j * 1.5, x0 + i * 2.2 + 2, y0 + j * 1.5 + 1.1)
                if g.contains(q): a, b, c, d, _ = q.exterior.coords; h.quad([(*p, z + (.25 if p[1] > y0 + j * 1.5 + .5 else 0)) for p in sorted([a, b, c, d], key=lambda p: (p[1], p[0] if p[1] < y0 + j * 1.5 + .5 else -p[0]))], (.028, .04, .07), True)

def sengebygning():
    """the new ward building: three equal wings, six floors and a technical floor. Shown as it stood in August 2026: raw concrete, window holes covered with blue plastic, tower crane and fence"""
    done = SENGEBYGNING_FAERDIG; h = Bygning('Ny sengebygning (under opførelse)' if not done else 'Ny sengebygning'); FH, Z = 4.1, 25.4
    def arm(c, deg, L, W): t = (math.cos(math.radians(deg)), math.sin(math.radians(deg))); n = (-t[1], t[0]); return Polygon([(c[0] + t[0] * u + n[0] * v, c[1] + t[1] * u + n[1] * v) for u, v in ((-3, -W / 2), (L, -W / 2), (L, W / 2), (-3, W / 2))])
    A = [arm((-384, 1098), 53.5, 43, 17.5), arm((-376, 1093), -78.5, 46.5, 17.5), arm((-372, 1090), -9, 31, 17.5), arm((-376, 1093), 178, 14, 11)]; foot = unary_union(A[:3]).buffer(1.5, join_style=2).buffer(-1.5, join_style=2).simplify(.6); r = random.Random(9)
    CON, BLUE = (.40, .395, .375), (.05, .16, .36)
    def fs(f, m):
        gav = 17 < f.L < 18; n = 2 if gav else max(1, round(f.L / 3.5))
        if not done:
            for i in range(1, 6): f.rect(0, f.L, i * FH + .1, i * FH + .14, (.20, .20, .19), .02)
            for i in range(1, max(2, round(f.L / 7))): s = i * f.L / max(2, round(f.L / 7)); f.rect(s - .02, s + .02, 0, Z, (.22, .22, .21), .02)
        if f.L < 3: return True
        for k in range(6):
            for i in range(n):
                s = (i + .5) * f.L / n; z = k * FH + 1.0; w = 1.9
                if done:
                    if gav and i == 0: continue
                    f.window(s, z, z + 2.2, w, 2, 1, WHITE, .1); f.rect(s - w / 2, s + w / 2, z - .1, z, STONE, .06)
                else: f.rect(s - w / 2, s + w / 2, z, z + 2.2, (.02, .02, .022) if k == 0 or r.random() < .16 else tuple(v * r.uniform(.8, 1.15) for v in BLUE), .015)
        return True
    h.krop(foot, Z, MRB if done else CON, fs=fs, cap=ZINC if done else (.33, .33, .31), top=FELT if done else (.36, .355, .34))
    h.krop(foot.buffer(-3.2, join_style=2), Z + 4.2, ZINC if done else (.30, .31, .32), z0=Z - .1, solid=False, cap=ZINC); h.krop(A[3].difference(foot).difference(osm(601082572)), 12.2, (.10, .13, .15) if done else CON, z0=0, cap=ZINC)
    h.slut(('Ny sengebygning', 'kultur', 'hospital', (-345, 1096)))
    if done: return
    k = Bygning('Tårnkran'); YEL = (.62, .40, .03); m = (-355.5, 1105.5); zt = 47; j = math.radians(200); u, v = (math.cos(j), math.sin(j)), (-math.sin(j), math.cos(j))
    k.kasse(m, 5, 5, 0, .9, CON, solid=True)
    for dx in (-.9, .9):
        for dy in (-.9, .9): k.kasse((m[0] + dx, m[1] + dy), .2, .2, .9, zt, YEL)
    for i in range(23):                                # bracing on the four sides of the mast
        z = .9 + i * 2
        for a, b in (((-.9, -.9), (.9, -.9)), ((.9, -.9), (.9, .9)), ((.9, .9), (-.9, .9)), ((-.9, .9), (-.9, -.9))):
            f = k.face((m[0] + a[0], m[1] + a[1]), (m[0] + b[0], m[1] + b[1])); q = [f.p(0, z, .1), f.p(0, z + .16, .1), f.p(f.L, z + 2.16, .1), f.p(f.L, z + 2, .1)]; k.quad(q[::-1], YEL); k.quad(q, YEL)
    pt = lambda s: (m[0] + u[0] * s, m[1] + u[1] * s)
    k.kasse(pt(18), 50, .16, zt + .2, zt + .36, YEL, u); k.kasse((pt(18)[0] + v[0] * 1.1, pt(18)[1] + v[1] * 1.1), 50, .16, zt + .2, zt + .36, YEL, u); k.kasse((pt(18)[0] + v[0] * .55, pt(18)[1] + v[1] * .55), 50, .16, zt + 1.5, zt + 1.66, YEL, u); k.kasse(pt(-10), 14, 1.4, zt + .1, zt + .3, YEL, u); k.kasse(pt(-15.5), 2.6, 1.8, zt - 1.8, zt + .5, CON, u); k.kasse((pt(1.6)[0] - v[0] * 1.5, pt(1.6)[1] - v[1] * 1.5), 1.8, 1.4, zt - 1.6, zt + .6, WHITE, u)
    for i in range(24):
        for o_ in (0, 1.1):
            a, b = pt(-6 + i * 2), pt(-5 + i * 2); e_ = pt(-4 + i * 2); w_ = lambda p, o: (p[0] + v[0] * o, p[1] + v[1] * o)
            for p0, p1, z0, z1 in ((w_(a, o_), w_(b, .55), zt + .3, zt + 1.5), (w_(b, .55), w_(e_, o_), zt + 1.5, zt + .3)): q = [(*p0, z0), (*p1, z1), (*p1, z1 + .13), (*p0, z0 + .13)]; k.quad(q, YEL); k.quad(q[::-1], YEL)
    k.kasse(m, 1.2, 1.2, zt, zt + 6.5, YEL); k.kasse(pt(30), .06, .06, 33.5, zt + .2, BLACK); k.kasse(pt(30), .5, .5, 32.6, 33.5, YEL)
    k.slut()
    g = Bygning('Byggehegn'); F = [(-353.5, 1151), (-337.2, 1084), (-329.6, 1045)]; S = [(-336, 1040.8), (-394, 1032.4), (-455, 1023.8)]
    for l in (F, S):                                   # mesh fence in panels of 3.5 m on concrete feet
        ln = LineString(l); n = int(ln.length / 3.5)
        for i in range(n):
            a, b = [ln.interpolate((i + t) / n, normalized=True).coords[0] for t in (.01, .99)]
            for p_, q_ in ((a, b), (b, a)):
                f = g.face(p_, q_)
                for s in (.02, f.L - .06): f.rect(s, s + .045, .05, 2.0, LGREY, .012)
                for z in (.15, 1.95): f.rect(0, f.L, z, z + .04, LGREY, .012)
                for t in range(1, 14): f.rect(t * f.L / 14, t * f.L / 14 + .012, .15, 1.98, LGREY, .008)
            g.kasse(a, .7, .24, 0, .16, CON); g.solid.append(LineString([a, b]).buffer(.62, cap_style=2))
    g.slut()
    s = Bygning('Skurby'); t = (math.cos(math.radians(8.2)), math.sin(math.radians(8.2))); r = random.Random(3)      # site huts in two storeys along Colbjoernsensvej, containers and pallets
    for i in range(10):
        for z in (0, 2.85):
            if z and i in (3, 8): continue
            p = (-449 + t[0] * i * 6.15, 1031 + t[1] * i * 6.15); col = (.62, .63, .61) if (i // 3) % 2 == 0 else (.10, .20, .12); s.kasse(p, 6, 2.5, z, z + 2.75, col, t, solid=z == 0); n = (t[1], -t[0]); f = s.face((p[0] - t[0] * 3 + n[0] * 1.25, p[1] - t[1] * 3 + n[1] * 1.25), (p[0] + t[0] * 3 + n[0] * 1.25, p[1] + t[1] * 3 + n[1] * 1.25))
            f.window(1.5, z + .95, z + 2.05, 1.5, 2, 1, WHITE); f.window(4.4, z + .95, z + 2.05, 1.5, 2, 1, WHITE); z or f.rect(2.55, 3.4, .1, 2.15, GREY, .04)
    for x, y, a, c_ in ((-402, 1049, 12, (.05, .13, .30)), (-398, 1055.5, 10, (.08, .20, .11)), (-345.5, 1062, 80, (.08, .20, .11))): s.kasse((x, y), 6.1, 2.45, 0, 2.6, c_, (math.cos(math.radians(a)), math.sin(math.radians(a))), solid=True)
    for i in range(9): p = (-347 + r.uniform(-3, 3), 1117 + i * 3.1 - i * .2); p = (p[0] - (p[1] - 1117) * .24, p[1]); s.kasse(p, 1.2, .9, .12, r.choice((.9, 1.2, 1.5)), r.choice(((.34, .12, .08), (.34, .12, .08), (.62, .60, .52), (.45, .33, .18))), (.97, -.24), solid=True)
    s.slut()

def fysio():                                           # physiotherapy: one floor, five hipped roofs side by side
    foot = osm(98589002); SKIP.add(98589002); h = Bygning('Fysio- og ergoterapi'); h.krop(foot, 3.5, ORB, rows(.9, 1, 3, 1.7), sp=2.6, w=1.7, nx=2, nz=1, top=RT)
    a, b, c, d = (-532.4, 1093.2), (-508.4, 1123.1), (-551.1, 1158.2), (-575.8, 1127.6); L = lambda p, q, t: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    for i in range(5): p, q = L(a, d, i / 5), L(b, c, i / 5); h.tag(rect(p, q, math.dist(a, d) / 5), 3.5, 3.3, RT, (1, 1), ov=.15)
    h.slut(('Fysio- og ergoterapi', 'kultur', 'hospital', (-556, 1108)))
    haek(h_ := Bygning('Hæk ved Fysio- og ergoterapi'), (-538, 1062), (-583, 1119.5), .9, 1.0, 5, (.20, .07, .035), 9); h_.slut()

def fjordvejsfloej():                                  # the block along Fjordvej with the kitchen and the part towards Ejegodvej
    foot = osm(98589012); SKIP.update((98589012, 98589023)); h = Bygning('Sygehuset, fløjen langs Fjordvej'); A, N_ = rect((-371.1, 1187), (-368.3, 1290.5), 13.5), rect((-370.9, 1290.7), (-370, 1318.9), 14.4)
    PA, PN = [Polygon(q).buffer(.3).intersection(foot) for q in (A, N_)]; PN = PN.difference(PA); M, V = Polygon([(-443.6, 1296.4), (-425.9, 1296.4), (-425.9, 1312.9), (-411, 1313), (-411.5, 1323.5), (-444, 1321)]).intersection(foot), Polygon([(-452, 1319.8), (-472, 1319.8), (-476, 1284), (-476, 1263), (-448.5, 1263), (-448.5, 1287), (-450, 1296)]).intersection(foot); low = foot.difference(unary_union([PA, PN, M, V]).buffer(.05)).buffer(-.2).buffer(.2)
    cov = [(PA, 12), (PN, 7.2), (M, 8.5), (V, 7.2), (low, 4.4)]; oth = lambda p: [(q, z) for q, z in cov if q is not p]
    h.krop(PA, 12.0, HRB, rows(2.2, 3, 3.3, 1.65), sp=3.0, w=1.5, kaelder=True, skjul=oth(PA), lid=False); h.tag(A, 12.0, 5.0, RT, (1, 0), wall=HRB, vent=5)
    f = h.face((-371.1, 1187), (-368.3, 1290.5)); f.box(28.5, 33.0, 0, 15.6, HRB, 2.6, -1); h.kasse(f.p(30.75, 0, .8)[:2], 4.7, 3.8, 15.6, 15.8, ZINC, f.t); h.solid.append(Polygon([f.p(28.5, 0, 0)[:2], f.p(28.5, 0, 2.6)[:2], f.p(33, 0, 2.6)[:2], f.p(33, 0, 0)[:2]]))
    f.box(86.5, 90.5, 0, 2.7, HRB, 2.6); f.box(86.2, 90.8, 2.7, 2.95, ZINC, 2.9); f.rect(87.5, 89.5, .05, 2.2, GLASS, 2.65); h.solid.append(Polygon([f.p(86.5, 0, 0)[:2], f.p(86.5, 0, 2.6)[:2], f.p(90.5, 0, 2.6)[:2], f.p(90.5, 0, 0)[:2]])); [pipe(f, s, 11.9) for s in (.4, 21, 40, 62, 84, 103)]
    h.krop(PN, 7.2, HRB, rows(1.2, 2, 3.2, 1.5), sp=2.6, w=1.3, skjul=oth(PN), lid=False); h.tag(N_, 7.2, 4.6, RT, (0, 0), wall=HRB, skor=(.6,)); g = h.face((-370.9, 1290.7), (-370, 1318.9)); g.rect(0, 5.2, 3.6, 7.15, (.70, .69, .65), .06); g.window(2.6, 4.6, 6.1, 2.2, 3, 1, WHITE, .08, .09); h.slope([g.p(0, 3.2, 1.0), g.p(5.2, 3.2, 1.0), g.p(5.2, 3.9, 0), g.p(0, 3.9, 0)], RT)
    h.krop(M, 8.5, HRB, (), skjul=oth(M), cap=ZINC, fs=lambda f, m: f.L > 9 and f.n[1] > .5 and [f.window((i + .5) * f.L / 4, 1.0, 7.0, f.L / 4 - .7, 3, 4, WHITE, .12) for i in range(4)]); h.krop(V, 7.2, HRB, rows(1.1, 2, 3.2, 1.5), sp=3.1, w=1.5, skjul=oth(V), lid=False); h.tag(rect((-451.4, 1284.6), (-451.5, 1319.6), 19), 7.2, 4.8, RT, (0, 0), wall=HRB); h.tag(rect((-449, 1264), (-449.5, 1286), 25.6), 7.2, 4.8, RT, (1, 0), wall=HRB)
    h.krop(low, 4.4, HRB, rows(1.0, 1, 3, 2.0), sp=3.0, w=2.0, nx=2, nz=1, skjul=oth(low), cap=ZINC)
    R = lambda k, r, z: (-433.5 + r * math.cos(math.tau * k / 16), 1303.5 + r * math.sin(math.tau * k / 16), z)                       # the tall brick chimney
    for z0, r0, z1, r1, c in ((0, 1.75, 33, 1.25, MRB), (33, 1.4, 34.2, 1.4, DRB)): [h.quad([R(k, r0, z0), R(k + 1, r0, z0), R(k + 1, r1, z1), R(k, r1, z1)], c) for k in range(16)]
    h.flad(Polygon([R(k, 1.4, 0)[:2] for k in range(16)]), 34.2, BLACK); h.solid.append(Point(-433.5, 1303.5).buffer(1.75, 4))
    h.slut(('Sygehuset, Fjordvej', 'kultur', 'hospital', (-366, 1276)))
    k = Bygning('Sygehuset, lavt hus i gården'); q = osm(98589023); k.krop(q, 4.0, HRB, rows(1.0, 1, 3, 1.7), sp=3.0, w=1.8, nx=2, nz=1, cap=ZINC); i_ = q.buffer(-3.0); k.krop(i_, 7.0, PANEL, rows(4.8, 1, 3, 1.4), sp=3.0, w=1.9, nx=2, nz=1, z0=3.9, cap=ZINC, solid=False); sol(k, i_.buffer(-.8), 7.1); k.slut()

def regionshuset():
    for i, r, n in ((98589021, [rect((-487.6, 1290.5), (-488.8, 1311.2), 12), rect((-492.6, 1267.0), (-493.8, 1290.6), 12.6)], 'Ejegodvej 10, østre hus'), (98589008, [rect((-523.2, 1254.3), (-524.5, 1278.3), 12.5)], 'Ejegodvej 10, midterhuset'), (98589020, [rect((-554.7, 1241.5), (-556.2, 1265.1), 12.2)], 'Ejegodvej 10, vestre hus')):
        SKIP.add(i); h = Bygning(n); h.krop(osm(i), 10.4, HRB, rows(1.4, 3, 3.1, 1.5), sp=2.9, w=1.35, kaelder=False, lid=True, top=RT); [h.tag(q, 10.4, 4.8, RT, (1, 1) if len(r) == 1 else ((0, 1) if j == 0 else (1, 0)), wall=HRB, skor=(.4,)) for j, q in enumerate(r)]
        h.slut()

# ------------------------------------------------------------------ Fjordvej
def fjordvej_syd():                                    # the two blocks of flats between Strandboulevarden and Colbjoernsensvej
    SKIP.update((615804171, 615807216, 615808796)); h = Bygning('Fjordvej 1'); foot = osm(615804171); E_, N_ = rect((-373.6, 842.7), (-347.9, 942.4), 14.2), rect((-349.8, 944.5), (-437.4, 926.1), 11.2)
    gav = lambda f, m: f.L > 12 and f.n[1] < -.9 and m[1] < 850
    def fs(f, m):
        if gav(f, m):                                  # gable towards the water: pale and pinkish panels, white bays
            f.rect(0, f.L, 0, 11.2, (.40, .20, .15), .03)
            for z in (2.1, 5.2, 8.3): [f.box(x - 1.7, x + 1.7, z - 1.0, z + 1.75, PANEL, .5) or f.window(x, z, z + 1.45, 3.0, 4, 1, WHITE, .07, .53) for x in (f.L * .27, f.L * .73)]
            return True
        if f.L > 60 and f.n[0] > .8 and h_[0] == 0:    # street side: a stairwell with canopy for every sixth window
            h_[0] = 1; n = 5; w = f.L / n
            for i in range(n):
                c = (i + .5) * w; doer(h, f, c, 1.7, .1, 2.2)
                for z in (3.4, 6.5, 9.5): f.window(c, z, z + 1.2, 1.2, 2, 1, WHITE)
                for s_ in (-1, 1):
                    f.rect(0, 0, 0, 0, WHITE)
                    for z in (2.1, 5.2, 8.3):
                        f.window(c + s_ * 1.9, z + .5, z + 1.2, .6, 1, 1, WHITE, .06)
                        for x in (4.2, 7.6): f.window(c + s_ * x, z, z + 1.45, 1.55, 2, 1, WHITE); f.rect(c + s_ * x - .84, c + s_ * x + .84, z - .13, z, STONE, .07)
                    [f.window(c + s_ * x, .4, .95, 1.1, 2, 1, WHITE, .06) for x in (4.2, 7.6)]
                pipe(f, i * w + .1, 11.2)
            return True
        return False
    h_ = [0]; h.krop(foot, 11.4, DRB, rows(2.1, 3, 3.1, 1.45), sp=3.3, w=1.5, nx=2, nz=1, kaelder=True, fs=fs, lid=True, top=RT); h.tag(E_, 11.4, 4.6, RT, (1, 0), wall=DRB, vent=4); h.tag(N_, 11.4, 4.2, RT, (0, 1), wall=DRB, vent=3); h.slut(('Fjordvej 1', 'bolig', 'apartments', (-354, 893)))
    k = Bygning('Colbjørnsensvej/Fjordvej, etagehus'); foot = osm(615807216); NN, EE, SS = rect((-333, 1024.9), (-489.8, 1002.6), 10.3), rect((-343.7, 959.3), (-330.9, 1008), 10.2), rect((-446.3, 936.9), (-345.1, 958.1), 10)
    def fs2(f, m):
        big = f.L > 40 and (f.n[1] > .8 or f.n[0] > .8)
        if not big: return False
        n = max(2, round(f.L / 19)); w = f.L / n
        for i in range(n):
            c = (i + .5) * w; f.rect(c - 1.6, c + 1.6, 0, 11.2, DRB, .02); doer(k, f, c, 1.8, .1, 2.2, bue=True)
            for z in (3.6, 6.7, 9.6): f.window(c, z, z + 1.1, 2.0, 2, 1, WHITE)
            for s_ in (-1, 1):
                for x in (3.4, 6.3, 8.4) if w > 17.6 else (3.4, 6.3):
                    for z in (2.1, 5.2, 8.3): f.window(c + s_ * x, z, z + 1.45, 1.5 if x != 6.3 else 1.1, 2, 1, WHITE); f.rect(c + s_ * x - .8, c + s_ * x + .8, z - .13, z, STONE, .07)
                    f.window(c + s_ * x, .4, .95, .9, 1, 1, WHITE, .06)
        return True
    k.krop(foot, 11.4, MRB, rows(2.1, 3, 3.1, 1.45), sp=3.2, w=1.5, nx=2, nz=1, kaelder=True, fs=fs2, lid=True, top=SLATE, minl=1.6)
    for q, hp in ((NN, (0, 0)), (EE, (0, 0)), (SS, (0, 0))): k.tag(q, 11.4, 4.0, (.15, .15, .155), hp, wall=MRB, vent=4)
    k.slut(('Etagehus, Colbjørnsensvej', 'bolig', 'apartments', (-334, 985))); t = Bygning('Transformer'); t.krop(osm(615808796), 2.7, (.50, .49, .45), top=GREY); f = t.face((-349.2, 1039.6), (-348.8, 1036.8)); g = t.face((-348.8, 1036.8), (-342.1, 1037.7)); [g.rect(x, x + 1.5, .1, 2.2, (.06, .20, .11), .04) for x in (.8, 4.2)]; t.slut()

def hospitalsvej():                                    # four blocks of flats: horizontal bands of white and grey panels, pointed stairwells
    def blok(i, name, R, glas=False, poi=None):
        SKIP.add(i); h = Bygning(name); foot = osm(i); e = 10.6; OT = globals()['OT'] if glas else RT
        def fs(f, m):
            for z in (1.3, 4.3, 7.3): f.rect(0, f.L, z + .75, z + 2.45, PANEL, .02); f.rect(0, f.L, z - .1, z + .75, BEIGE, .02)
            if f.L < 5: return True
            if f.L < 14: return True                   # gables: bands only
            if glas and f.n[0] < -.8:                  # glazed balconies with white corrugated fronts towards Fjordvej
                n = max(2, round(f.L / 7.6))
                for j in range(n):
                    c = (j + .5) * f.L / n
                    for z in (1.4, 4.4, 7.4): f.box(c - 2.2, c + 2.2, z, z + 1.0, WHITE, 1.1); f.box(c - 2.2, c + 2.2, z + 1.0, z + 2.5, (.10, .13, .145), 1.05); [f.rect(c - 2.2 + q * 1.1 - .03, c - 2.17 + q * 1.1, z + 1.0, z + 2.5, WHITE, 1.08) for q in range(5)]; [f.rect(c + s * 3.0 - .5, c + s * 3.0 + .5, z + .9, z + 2.2, GLASS, .06) for s in (-1, 1)]
                return True
            n = max(1, round(f.L / 15.5)); w = f.L / n
            for j in range(n):
                c = (j + .5) * w; f.box(c - 1.5, c + 1.5, 0, 10.9, PANEL, .35); f.poly([(c - 1.5, 10.9), (c + 1.5, 10.9), (c, 12.3)], PANEL, .35); h.slope([f.p(c - 1.6, 10.9, .4), f.p(c, 12.35, .4), f.p(c, 12.35, -2), f.p(c - 1.6, 10.9, -2)], OT); h.slope([f.p(c, 12.35, .4), f.p(c + 1.6, 10.9, .4), f.p(c + 1.6, 10.9, -2), f.p(c, 12.35, -2)], OT)
                f.window(c, .15, 2.3, 1.5, 2, 1, WHITE, .1, .4); f.box(c - 1.5, c + 1.5, 2.55, 2.72, WHITE, 1.5, .35); [f.window(c, z, z + 1.2, 1.7, 2, 1, WHITE, .08, .4) for z in (3.7, 6.7, 9.2)]
                k = max(1, int((w / 2 - 2.0) / 2.6))
                for s_ in (-1, 1):
                    for q in range(k):
                        x = c + s_ * (1.5 + (q + .5) * (w / 2 - 1.5) / k)
                        for z in (2.1, 5.1, 8.1): f.window(x, z, z + 1.35, 1.9, 3, 1, WHITE)
                        f.window(x, .35, .95, 1.0, 2, 1, WHITE, .06)
            return True
        h.krop(foot, e, BEIGE, fs=fs, base=(1.15, (.52, .44, .27)), lid=True, top=OT)
        for q, hip in R: h.tag(q, e, 4.2, OT, hip, wall=BEIGE, ov=.5)
        h.slut(*([(poi[0], 'bolig', 'apartments', poi[1])] if poi else []))
    blok(615808745, 'Hospitalsvej/Fjordvej, vestligste blok', [(rect((-312.3, 1124.0), (-319.5, 1155.1), 10.4), (0, 0)), (rect((-300.7, 1093.5), (-308.0, 1125.0), 10.3), (0, 0))], True, ('Nærværstrin', (-309, 1110)))
    blok(615808317, 'Hospitalsvej, blok 2', [(rect((-246.9, 1125.6), (-253.6, 1153), 10.3), (0, 0)), (rect((-234.9, 1095.2), (-242.5, 1126.6), 10.3), (0, 0)), (rect((-257, 1160.3), (-296.5, 1159.9), 10.4), (0, 0))])
    blok(615807009, 'Hospitalsvej, blok 3', [(rect((-180.7, 1127.3), (-187.4, 1154), 10.3), (0, 0)), (rect((-168.7, 1096.9), (-176.4, 1128.3), 10.3), (0, 0)), (rect((-191, 1161.9), (-230.4, 1161.5), 10.4), (0, 0))])
    blok(615806657, 'Hospitalsvej, blok 4', [(rect((-109.3, 1112.9), (-119.3, 1154), 10.3), (0, 0)), (rect((-123, 1163.4), (-162.6, 1163.1), 10.4), (0, 0))])

def roede_blokke():                                    # red brick, three floors, stairwells with pointed gables and pale strips, orange-red gables: north and south of Ejegodvej
    def blok(i, name, R, poi=None, altan=False):
        SKIP.add(i); h = Bygning(name); foot = osm(i); e = 10.2; body = unary_union([Polygon(q) for q in R]).buffer(.15, join_style=2)
        def fs(f, m):
            if f.L < 5 or f.L < 13.5: return True
            n = max(1, round(f.L / 14.7)); w = f.L / n
            for j in range(n):
                c = (j + .5) * w
                if altan and f.n[0] < -.5 or altan and f.n[1] < -.9:
                    for z in (1.3, 4.3, 7.3): [f.box(c + s * 3.7 - 1.7, c + s * 3.7 + 1.7, z - .1, z + .95, WHITE, 1.3) or f.window(c + s * 3.7, z, z + 2.2, 2.2, 2, 1, WHITE) for s in (-1, 1)]
                    continue
                f.box(c - 1.55, c + 1.55, 0, 10.3, ORB, .4); f.poly([(c - 1.55, 10.3), (c + 1.55, 10.3), (c, 12.0)], ORB, .4); [f.rect(c + s - .12, c + s + .12, 2.8, 10.3, (.60, .50, .36), .43) for s in (-1.2, 1.2)]
                for s in (-1, 1): h.slope([f.p(c + s * 1.75, 10.15, .5), f.p(c, 12.1, .5), f.p(c, 12.1, -2.2), f.p(c + s * 1.75, 10.15, -2.2)], OT)
                f.window(c, .15, 2.25, 1.3, 2, 1, WHITE, .1, .45); f.box(c - 1.3, c + 1.3, 2.5, 2.66, WHITE, 1.4, .4); f.poly([(c + 1.3 * math.cos(t), 2.66 + .18 * math.sin(t)) for t in [math.pi * q / 8 for q in range(9)]], WHITE, 1.4); [f.window(c, z, z + 1.2, 1.2, 2, 2, WHITE, .08, .45) for z in (3.7, 6.7, 9.0)]
                for s in (-1, 1):
                    for x, ww in ((3.0, 1.0), (5.6, 1.7)):
                        if x + ww / 2 > w / 2: continue
                        for z in (1.8, 4.8, 7.8): f.window(c + s * x, z, z + 1.35, ww, 2, 1, WHITE); f.rect(c + s * x - ww / 2 - .05, c + s * x + ww / 2 + .05, z - .13, z, STONE, .07)
                        f.window(c + s * x, .35, .9, .9, 2, 1, WHITE, .06)
            return True
        h.krop(body, e, MRB, fs=fs, lid=True, top=OT)
        for q in R:
            h.tag(q, e, 4.4, OT, (0, 0), wall=ORB, ov=.45); f = h.face(*q[:2]); D = math.dist(q[1], q[2]); k = 4.4 / (D / 2)
            for g_ in (f, h.face(q[2], q[3])):         # roof windows
                for j in range(int(g_.L / 7.3)): x = (j + .5) * g_.L / int(g_.L / 7.3) + 1.8; z = lambda v: e + k * v + .07; h.slope([g_.p(x - .5, z(1.7), -1.7), g_.p(x + .5, z(1.7), -1.7), g_.p(x + .5, z(2.8), -2.8), g_.p(x - .5, z(2.8), -2.8)], (.06, .07, .08))
        h.slut(*([(poi[0], 'bolig', 'apartments', poi[1])] if poi else []))
    blok(615804390, 'Fjordvej, rød blok 1', [rect((-371.6, 1352.3), (-371.0, 1399), 10), rect((-379.2, 1407.3), (-425.2, 1412.4), 9.8)])
    blok(615804905, 'Fjordvej, rød blok 2', [rect((-370.7, 1419), (-370.1, 1465.6), 10), rect((-377.1, 1473.6), (-423.6, 1479.2), 9.8)])
    blok(615805353, 'Fjordvej, rød blok 3', [rect((-369.7, 1500), (-369.0, 1546.5), 9.8), rect((-376.1, 1554.6), (-422.5, 1560.1), 9.8)])
    blok(615807582, 'Fjordvej, rød blok 4', [rect((-368.8, 1565.6), (-368.0, 1612.2), 9.8), rect((-375.1, 1620.3), (-421.6, 1625.8), 9.8)])
    blok(615804070, 'Ejegodvej, rød blok 1', [rect((-237.4, 1258.6), (-252.7, 1316.1), 13.8), rect((-258.0, 1328.6), (-307.5, 1326.2), 13)], altan=True)
    blok(615807219, 'Ejegodvej, rød blok 2', [rect((-162.8, 1252.3), (-170.5, 1282), 11), rect((-174.9, 1280.9), (-184.4, 1317.4), 11), rect((-189, 1331.8), (-223.4, 1330.1), 11)], altan=True)
    blok(615807465, 'Ejegodvej, rød blok 3', [rect((-90.7, 1225.2), (-97.6, 1255.7), 11), rect((-102.1, 1254.7), (-109, 1285), 11), rect((-113.4, 1284), (-121.7, 1320.2), 11), rect((-126.3, 1334.9), (-160.8, 1333.1), 11)], altan=True)

def oest():                                            # low houses on the east side
    def lav(i, name, wall, roof, e=3.3, r=2.6, hip=(1, 1), sp=3.0, w=1.6, flat=False, base=None, R=None, poi=None, frame=WHITE, n=1, nx=2, **kw):
        SKIP.add(i); h = Bygning(name); foot = osm(i); z = (base[0] if base else 0) + .85; h.krop(foot, e, wall, rows(z, n, 2.8, 1.4), sp=sp, w=w, nx=nx, nz=1, base=base, top=roof if not flat else FELT, cap=ZINC if flat else None, frame=frame, **kw)
        if not flat:
            for q in R or [mrr(foot)]: h.tag(q, e, r, roof, hip, wall=wall, skor=(.4,) if e > 3 and foot.area > 70 else ())
        h.slut(*([poi] if poi else [])); return h
    def mrr(p):
        c = list(shapely.geometry.polygon.orient(p.minimum_rotated_rectangle).exterior.coords)[:4]; return c if math.dist(c[0], c[1]) >= math.dist(c[1], c[2]) else c[1:] + c[:1]
    lav(615806066, 'Psykiatrien', MRB, TILEB, 3.2, 2.0, poi=('Psykiatrien', 'kultur', 'clinic', (-347, 1246)))
    for i in (615804836, 615807321, 615808498, 615806944): lav(i, 'Lille teglhus ved parkeringspladsen', MRB, RT, 2.6, 1.4, w=.9)
    lav(615807088, 'Fjordvej, garage nord', ORB, FELT, 2.6, flat=True, sp=9); lav(615807587, 'Fjordvej, garage', ORB, FELT, 2.6, flat=True, sp=9)
    lav(615805525, 'Fjordvej, villa', MRB, RT, 3.3, 3.2, (0, 0))
    base = (1.0, (.42, .41, .38)); foot = osm(21426310); SKIP.add(21426310)
    h = Bygning('Guldborgsund Genoptræning'); h.krop(foot, 4.6, YB, rows(2.0, 1, 3, 1.6), sp=2.5, w=1.7, nx=2, nz=1, base=base, top=RT)
    for q, hp in ((rect((-338.4, 1389), (-261.6, 1389.4), 7.4), (1, 1)), (rect((-304.3, 1357), (-304.3, 1396.6), 17.9), (1, 1)), (rect((-270.6, 1356.5), (-270.6, 1396.5), 17.6), (1, 1)), (rect((-242, 1372.8), (-242, 1424.6), 20), (1, 1)), (rect((-320.1, 1389.2), (-320.1, 1425.7), 17.8), (1, 1)), (rect((-286.8, 1396.5), (-286.4, 1425.2), 17.8), (1, 1)), (rect((-325.5, 1452.4), (-325.5, 1477.4), 23), (1, 1)), (rect((-318, 1430.4), (-317.7, 1452.4), 23.6), (1, 1))): h.tag(q, 4.6, 3.6, RT, hp, ov=.2, skor=(.5,) if hp[0] and q[0][0] > -340 and math.dist(q[0], q[1]) > 28 else ())
    h.slut(('Guldborgsund Genoptræning', 'kultur', 'clinic', (-341, 1410)))
    lav(615804370, 'Fjordvej, gul fløj mod Ejegodvej', YB, FELT, 3.4, flat=True, base=(.4, (.42, .41, .38)))
    for i, name in ((896617793, 'Fjordvej, nyt lavt hus'), (615805378, 'Fjordvej 37'), (615804896, 'Fjordvej, nordlige lave hus')): lav(i, name, B(.58, .50, .34), FELT, 3.7, flat=True, frame=DARK, sp=3.4, w=1.8, base=None)

def groent():                                          # hedges and trees read off Street View, and the signs
    h = Bygning('Hække langs Fjordvej'); T = []; H_ = lambda a, b, w=.9, z=1.2, c=HEDGE: haek(h, a, b, w, z, len(h.parts) + 1, c, 9)
    H_((-341.5, 1180), (-347.5, 1212), 1.0, 1.5); H_((-347.8, 1216), (-350.3, 1231), 1.0, 1.5); H_((-351.4, 1262), (-351.6, 1271.5), 1.0, 1.4); H_((-351.7, 1280.5), (-351, 1316), 1.0, 1.4); T += [(-340.6 - i * 1.2, 1184 + i * 6.4, .55) for i in range(8)] + [(-346, 1283 + 8 * i, .6) for i in range(5)]
    H_((-338.8, 1167.2), (-326.5, 1167.6), .9, 1.0); H_((-340, 1165), (-323, 1092), .9, .9); T += [(-333, 1161, .8)]
    for y0, y1 in ((1353, 1398), (1420, 1465), (1501, 1545), (1567, 1611)): H_((-367, y1), (-367, y0), .8, 1.0)
    H_((-350.5, 1392), (-350, 1448), .9, 1.1); T += [(-349, y, .55) for y in range(1484, 1560, 9)] + [(-348, y, .6) for y in range(1572, 1720, 11)]
    T += [(-331, 945, .8), (-327, 958, 1.1), (-396, 1190 - 9, .5), (-416, 1168, .7), (-426, 1172, .6), (-438, 1181, .7), (-449, 1190, .7), (-433, 1194, .6), (-420, 1201, .6), (-407, 1180, .5), (-512, 1240, .6)]
    h.trees = T; h.slut()
    skilt('Skilt, hospitalet', (-368.5, 1164.5), (.97, .24), 1.6, .15, 2.7, ['Sjællands', 'Universitetshospital', 'Nykøbing F.', 'Hovedindgang']); skilt('Skilt, Strandboulevarden', (-546, 1062.7), (-.75, -.66), 1.6, .15, 2.4, ['Sjællands', 'Universitetshospital', 'Nykøbing F.'])

def spaerring():
    """Fjordvej is closed south of Hospitalsvej while the ward building is going up, and Colbjoernsensvej is closed east of Fjordvej (Street View September 2025, both confirmed by Jan 2026-12-30 for Fjordvej).
    Guessed: where the closed stretch ends towards the south"""
    if SENGEBYGNING_FAERDIG: return
    OR, CON, RED = (.62, .27, .02), (.42, .415, .39), (.50, .02, .02); h = Bygning('Fjordvej, spærring ved Hospitalsvej')
    def panel(g, a, b, c=LGREY, z=2.0, feet=True):
        for p_, q_ in ((a, b), (b, a)):
            f = g.face(p_, q_); w = .05 if c is LGREY else .07
            for s_ in (.01, f.L - w - .01): f.rect(s_, s_ + w, .05, z, c, .015)
            for y in (.12, z - w) + (() if c is LGREY else (z * .55,)): f.rect(0, f.L, y, y + w, c, .015)
            for t in range(1, int(f.L / .22)): f.rect(t * .22, t * .22 + .012, .15, z - .04, c, .008)
        if feet: g.kasse(a, .7, .24, 0, .16, CON)
        g.solid.append(LineString([a, b]).buffer(.62, cap_style=2))
    def hegn(g, l):
        ln = LineString(l); n = max(1, round(ln.length / 3.4)); [panel(g, *[ln.interpolate((i + t) / n, normalized=True).coords[0] for t in (.01, .99)]) for i in range(n)]
    hegn(h, [(-353.5, 1151), (-354.4, 1158.6), (-351.3, 1159.3)]); A, M, C = (-351.2, 1159.3), (-348.1, 1160.05), (-345, 1160.8)
    panel(h, A, M, OR, 1.95); panel(h, M, C, OR, 1.95); h.kasse(C, .7, .24, 0, .16, CON); hegn(h, [(-344.9, 1160.8), (-342, 1161.5), (-331.4, 1117.2)]); hegn(h, [(-331.4, 1117.2), (-342.6, 1114.5)])
    f = h.face((-347.7, 1160.35), (-348.5, 1160.15)); f.box(.2, .6, 1.0, 1.25, OR, .06)
    def bunke(p, r, z, c, seed):                       # a heap of gravel
        q = random.Random(seed); K = [(p[0] + r * (1 + q.uniform(-.12, .12)) * math.cos(t), p[1] + r * (1 + q.uniform(-.12, .12)) * math.sin(t)) for t in [math.tau * i / 14 for i in range(14)]]; m = [((x - p[0]) * .45 + p[0], (y - p[1]) * .45 + p[1]) for x, y in K]
        for i in range(14):
            a, b, a1, b1 = K[i], K[(i + 1) % 14], m[i], m[(i + 1) % 14]; k = q.uniform(.85, 1.1); col = tuple(v * k for v in c); h.quad([(*a, 0), (*b, 0), (*b1, z * .75), (*a1, z * .75)], col); h.quad([(*a1, z * .75), (*b1, z * .75), (*p, z), (*p, z)], col)
        h.solid.append(Polygon(K))
    bunke((-342.8, 1151.5), 3.3, 1.9, (.30, .28, .25), 1); bunke((-339.4, 1137.5), 3.6, 2.2, (.40, .32, .21), 2); bunke((-338, 1120.5), 2.6, 1.4, (.30, .28, .25), 3)
    h.kasse((-346.4, 1146), 2.45, 6.1, 0, 2.6, (.05, .13, .30), (.972, .235), solid=True)
    P_ = (-353.4, 1164.6); h.kasse(P_, .07, .07, .1, 2.9, LGREY); h.kasse(P_, .8, .45, 0, .14, CON); h.solid.append(Point(P_).buffer(.15))      # no motor vehicles, site traffic allowed
    f = h.face((P_[0] + .5, P_[1] + .06), (P_[0] - .5, P_[1] + .06)); O = lambda r, z: [(.5 + r * math.cos(t), z + r * math.sin(t)) for t in [math.tau * i / 20 for i in range(20)]]
    f.poly(O(.42, 2.5), RED, .02); f.poly(O(.33, 2.5), WHITE, .03); f.poly([(.32, 2.56), (.68, 2.56), (.64, 2.68), (.36, 2.68)], BLACK, .04); f.poly([(.4, 2.68), (.6, 2.68), (.56, 2.76), (.44, 2.76)], BLACK, .04); f.rect(.4, .62, 2.36, 2.42, BLACK, .04); [f.poly([(x_ + .065 * math.cos(t), 2.33 + .065 * math.sin(t)) for t in [math.tau * i / 10 for i in range(10)]], BLACK, .045) for x_ in (.38, .62)]; [f.rect(x_, x_ + .07, 2.52, 2.57, BLACK, .045) for x_ in (.34, .59)]; f.poly([(.25, 2.72), (.29, 2.76), (.75, 2.28), (.71, 2.24)][::-1], RED, .05)
    for z, t in ((1.9, 'Arbejdskørsel'), (1.73, 'tilladt')): f.label(.5, z, .74, .16, .04, t, '#111111', '#ffffff')
    b = h.face((P_[0] - .5, P_[1] - .05), (P_[0] + .5, P_[1] - .05)); b.poly([(1 - x, z) for x, z in O(.42, 2.5)][::-1], LGREY, .02); b.rect(.13, .87, 1.64, 1.99, LGREY, .02)
    h.slut()
    s = Bygning('Læskur ved Hospitalsvej'); a, c = (-359.2, 1165.4), (-355.4, 1163.3); g = s.face(c, a); L = g.L; q = [g.p(0, 0, 0)[:2], g.p(L, 0, 0)[:2], g.p(L, 0, -1.5)[:2], g.p(0, 0, -1.5)[:2]]     # bus shelter, open towards the road
    for x, y in ((0, 1), (1, 2), (2, 3), (3, 0)):
        if x == 0: continue
        for w in (s.face(q[x], q[y]), s.face(q[y], q[x])):
            w.rect(0, w.L, .12, .85, (.03, .12, .10), .02); n = max(1, round(w.L / 1.1)); [w.rect(i * w.L / n - .025, i * w.L / n + .025, 0, 2.2, LGREY, .03) for i in range(n + 1)]; [w.rect(0, w.L, z, z + .05, LGREY, .03) for z in (.1, .85, 2.15)]
        s.solid.append(LineString([q[x], q[y]]).buffer(.5))
    r = [g.p(u, 0, v)[:2] for u, v in ((-.15, .2), (L + .15, .2), (L + .15, -1.65), (-.15, -1.65))]; s.block(r, 2.2, 2.36, ZINC); s.ned([(*p, 2.2) for p in r]); e = g.p(L / 2, 0, -1.15)[:2]; s.kasse(e, 2.6, .35, .42, .5, (.10, .08, .06), g.t)
    e = (-354.4, 1166); s.kasse(e, .34, .34, 0, .7, (.08, .08, .085)); s.kasse(e, .36, .36, .7, 2.5, (.75, .45, .01)); s.solid.append(Point(e).buffer(.2)); s.slut()
    b = Bygning('Colbjørnsensvej, spærring'); X = -308.8                                                                         # concrete blocks with red and white boards
    for y in (1034.7, 1030.4): b.kasse((X, y), .8, 1.5, 0, .85, CON, solid=True); b.kasse((X, y - .7), .07, .07, .85, 1.5, LGREY); b.kasse((X, y + .7), .07, .07, .85, 1.5, LGREY)
    for y0, y1, z in ((1029.6, 1031.2, 1.3), (1030.8, 1034.3, 1.12), (1033.9, 1035.5, 1.3)):
        for f in (b.face((X - .06, y1), (X - .06, y0)), b.face((X + .06, y0), (X + .06, y1))):
            f.rect(0, f.L, z, z + .34, WHITE, .02); n = int(f.L / .4); [f.poly([(i * f.L / n, z), (i * f.L / n + .2, z), (i * f.L / n + (.2 if y1 - y0 > 2 else .34), z + .34), (i * f.L / n + (0 if y1 - y0 > 2 else .14), z + .34)], RED, .03) for i in range(n)]
    for y0, y1 in ((1027.2, 1030), (1035, 1038.2)): [b.kasse((X, (y0 + y1) / 2), .09, y1 - y0, z, z + .09, WHITE if z > .5 else (.45, .12, .08)) for z in (.28, .82)]
    b.solid.append(LineString([(X, 1027.2), (X, 1038.2)]).buffer(.62, cap_style=2)); b.slut()
# closed to all traffic: prep_net.py cuts the road network here, so that cars, routes and the self-riding bike keep away
CLOSED = [] if SENGEBYGNING_FAERDIG else [Polygon([(-357, 1157), (-341, 1161), (-328, 1112), (-346, 1109)]), Polygon([(-311, 1024), (-306.5, 1024), (-306.5, 1041), (-311, 1041)])]
# fences across a road: main.js opens every road for riding, so these lines are closed again afterwards
BARS = [] if SENGEBYGNING_FAERDIG else [(-354.4, 1158.6, -342, 1161.5), (-331.4, 1117.2, -342.6, 1114.5), (-308.8, 1027.2, -308.8, 1038.2)]

# ------------------------------------------------------------------ the shops at Hospitalsvej and Gaabensevej
SPARBR, GAB, POST = B(.46, .20, .135), (.72, .72, .70), (.70, .70, .68)
def reg(h, f, p, q, w=.24, c=GAB, o=.35):              # bargeboard along a sloping edge in the wall f, from (s, z) to (s, z)
    a = [f.p(p[0], p[1] - w, o), f.p(q[0], q[1] - w, o), f.p(q[0], q[1] + .05, o), f.p(p[0], p[1] + .05, o)]; h.quad(a if q[0] > p[0] else [a[1], a[0], a[3], a[2]], c)
def flade(h, l, c):                                    # any sloping surface given as four points
    h.slope(l, c)
def kant(h, r4, z0, z1, c, ov=.0):                     # flat-roofed box with a fascia all round
    for i in range(4): f = h.face(r4[i], r4[(i + 1) % 4]); f.box(-ov, f.L + ov, z0, z1, c, ov + .06, -.2); h.ned([f.p(-ov, z0, 0), f.p(f.L + ov, z0, 0), f.p(f.L + ov, z0, ov + .06), f.p(-ov, z0, ov + .06)]) if ov else None
def skraa(h, r4, z0, z1, c, wall, zb=0):               # lean-to: low along a -> b, high at the back
    a, b, c_, d = r4; f = h.face(a, b); n = f.n; o = .3; k = (z1 - z0) / math.dist(b, c_); h.slope([(a[0] + n[0] * o, a[1] + n[1] * o, z0 - k * o), (b[0] + n[0] * o, b[1] + n[1] * o, z0 - k * o), (*c_, z1), (*d, z1)], c)
    f.rect(0, f.L, zb, z0, wall); f.box(0, f.L, z0 - k * o - .1, z0 - k * o + .02, ZINC, o + .08, o); g = h.face(c_, d); g.rect(0, g.L, zb, z1, wall); g.box(0, g.L, z1 - .05, z1 + .06, ZINC, .06, -.15)
    e = h.face(b, c_); e.poly([(0, zb), (e.L, zb), (e.L, z1), (0, z0)], wall); e = h.face(d, a); e.poly([(0, zb), (e.L, zb), (e.L, z0), (0, z1)], wall); h.solid.append(Polygon(r4)); return f
def rude(f, x0, x1, z0, z1, nx, fr=WHITE, nz=1): f.window((x0 + x1) / 2, z0, z1, x1 - x0, nx, nz, fr, .08)
def frugt(f, x0, x1, z0, z1, seed):                    # white window with large pictures of fruit and vegetables: plain colour fields
    r = random.Random(seed); n = max(2, round((x1 - x0) / .75)); f.rect(x0 - .08, x1 + .08, z0 - .08, z1 + .08, WHITE, .04)
    for i in range(n):
        a, b = x0 + i * (x1 - x0) / n + .03, x0 + (i + 1) * (x1 - x0) / n - .03; f.rect(a, b, z0, z1, (.06, .14, .035), .055)
        for _ in range(16): x, z = r.uniform(a + .14, b - .14), r.uniform(z0 + .14, z1 - .14); w = r.uniform(.05, .13); f.poly([(x + w * math.cos(t), z + w * 1.15 * math.sin(t)) for t in [math.tau * k / 7 for k in range(7)]], r.choice(((.10, .26, .05), (.18, .34, .08), (.05, .10, .03), (.36, .40, .16), (.42, .10, .05))), .058 + _ * .0006)
def plakat(f, x0, x1, z0, z1, l, c=(.50, .012, .03)):   # red poster with plain lettering
    f.rect(x0, x1, z0, z1, c, .115)
    for t, z, hh in l: f.label((x0 + x1) / 2, z, min(x1 - x0 - .15, hh * .62 * len(t) + .1), hh, .13, t, '#ffffff', '#b8101f')
CLAIMED = {('Ejegodslagteren', -105, 1190), ('Ejegodbageren', -113, 1189), ('Solopizza og Kebaphause', -81, 1188), ('Cyklebørsen', -48, 1165), ('Bladkiosken', -14, 1156)}

def spar():                                            # Hospitalsvej 4-8: SPAR, Ejegod Slagteren and Ejegod Bageren under one roof
    i = 615804826; SKIP.add(i); h = Bygning('SPAR, Ejegod Slagteren og Ejegod Bageren'); a, b = (-140.9, 1188.0), (-90.3, 1188.2); R = rect(a, b, 25.9); f = h.face(a, b); X = lambda x: x - a[0]; E, r_ = 3.3, 6.8
    h.krop(Polygon(R), E, SPARBR, top=FELT); h.tag(R, E, r_, OT, (0, 0), wall=SPARBR, ov=.45); h.kasse((-99.5, 1196.2), 1.3, 1.0, 6, 11.7, MRB); h.kasse((-99.5, 1196.2), 1.42, 1.12, 11.7, 11.85, GREY)
    for g, m in ((h.face(R[1], R[2]), 0), (h.face(R[3], R[0]), 0)): reg(h, g, (-.45, E - .24), (g.L / 2, E + r_)); reg(h, g, (g.L / 2, E + r_), (g.L + .45, E - .24))
    # the two pointed gables towards the street
    s = h.face((-133.2, 1184.8), (-118.8, 1184.8)); G = lambda x: x + 133.2; P1, V, P2, Z0, Z1 = (G(-129.3), 8.2), (G(-126.45), 5.45), (G(-123.65), 8.2), (0, 4.4), (14.4, 3.8)
    s.poly([(0, 0), (V[0], 0), V, P1, Z0], SPARBR); s.poly([(V[0], 0), (14.4, 0), Z1, P2, V], SPARBR); s.rect(0, 14.4, 0, .55, GREY, .03); bk = 1198
    for p, q in ((Z0, P1), (P1, V), (V, P2), (P2, Z1)):
        reg(h, s, p, q); u = [s.p(p[0], p[1], .4), s.p(q[0], q[1], .4)]; h.slope([u[0], u[1], (u[1][0], bk, q[1]), (u[0][0], bk, p[1])], OT); h.ned([s.p(p[0], p[1] - .02, .4), s.p(q[0], q[1] - .02, .4), s.p(q[0], q[1] - .02, 0), s.p(p[0], p[1] - .02, 0)], GAB)
    for x0, x1, c_, t in ((G(-130.7), G(-127.85), P1[0], 0), (G(-125.1), G(-122.2), P2[0], 1)):   # tall glass up into the point
        s.poly([(x0 - .1, .85), (x1 + .1, .85), (x1 + .1, 6.25), (c_, 7.55), (x0 - .1, 6.25)], WHITE, .05); n = 5; w = (x1 - x0) / n; top = lambda x: 6.2 + 1.2 * (1 - abs(x - c_) / ((x1 - x0) / 2)) - .05
        for k in range(n):
            u, v = x0 + k * w + .035, x0 + (k + 1) * w - .035; s.rect(u, v, 4.0, 4.95, GLASS, .075); z0 = 5.05
            if u < c_ < v: s.poly([(u, z0), (v, z0), (v, top(v)), (c_, top(c_)), (u, top(u))], GLASS, .075)
            else: s.poly([(u, z0), (v, z0), (v, top(v)), (u, top(u))], GLASS, .075)
        if t: plakat(s, x0, x1, .95, 3.15, (('Åben alle dage', 2.6, .36), ('8-20', 1.75, .95))); s.rect(x0, x1, 3.2, 3.8, GLASS, .075)
        else: frugt(s, x0, x1, .95, 3.1, 4); s.rect(x0, x1, 3.2, 3.8, GLASS, .075)
    for x in (G(-132.2), G(-120.9)): s.box(x - .42, x + .42, 2.85, 3.85, (.72, .72, .70), .28, 0); s.rect(x - .42, x + .42, 2.85, 3.15, (.50, .012, .03), .29); s.label(x, 3.0, .74, .24, .3, 'SPAR', '#ffffff', '#b8101f'); s.poly([(x - .24, 3.3), (x + .24, 3.3), (x, 3.75)], (.02, .22, .07), .29)
    s.box(G(-126.45) - .45, G(-126.45) + .45, 3.3, 3.75, (.68, .36, .01), .25, 0); pipe(s, V[0], 5.2, GAB)
    e = h.face((-118.8, 1184.8), (-118.8, 1188)); w = h.face((-133.2, 1199), (-133.2, 1184.8)); e.rect(0, e.L, 0, 3.8, SPARBR); w.rect(0, w.L, 0, 4.4, SPARBR); h.solid.append(shapely.box(-133.2, 1184.8, -118.8, 1190))
    # low glass entrance at the west corner under a small gable
    q = [(-139.2, 1186.2), (-133.2, 1186.2), (-133.2, 1190.6), (-139.2, 1190.6)]; h.solid.append(Polygon(q)); g = h.face(q[0], q[1]); rude(g, .1, g.L, .1, 3.0, 5); plakat(g, .25, g.L - .2, .2, 1.35, (('Tak fordi du handler lokalt', .85, .3),)); g = h.face(q[3], q[0]); g.rect(0, g.L, 0, 3.1, WHITE, .02); rude(g, .1, g.L - .1, .1, 2.95, 4)
    g.poly([(-.1, 3.1), (g.L + .1, 3.1), (g.L / 2, 5.3)], WHITE, .02); g.poly([(.3, 3.2), (g.L - .3, 3.2), (g.L / 2, 5.0)], GLASS, .04); g.rect(g.L / 2 - .04, g.L / 2 + .04, 3.1, 5.1, WHITE, .06)
    h.tag(rect((-140.2, 1185.7), (-132.6, 1185.7), 5.4), 3.1, 2.5, (.10, .10, .10), (0, 0), ov=.3); g = h.face((-140.35, 1191.1), (-140.35, 1185.7)); reg(h, g, (-.3, 2.85), (2.7, 5.6), o=.05); reg(h, g, (2.7, 5.6), (5.7, 2.85), o=.05)
    w = h.face((-140.9, 1212), (-140.9, 1192)); plakat(w, 2, 12, .5, 1.9, (('SPAR', 1.2, .8),)); w.rect(14, 16.2, 0, 2.3, GREY, .04)
    # flat-fronted part with the two picture windows, white fascia and a dark screen on the roof
    q = [(-118.8, 1184.95), (-109.2, 1185.15), (-109.2, 1189), (-118.8, 1189)]; h.krop(Polygon(q), 3.75, SPARBR, top=FELT); g = h.face(q[0], q[1]); g.rect(0, g.L, 0, .45, GREY, .03); g.box(-.05, g.L + .3, 3.65, 4.2, GAB, .3, -.2); h.ned([g.p(0, 3.65, 0), g.p(g.L + .3, 3.65, 0), g.p(g.L + .3, 3.65, .3), g.p(0, 3.65, .3)], GAB); frugt(g, 1.6, 4.35, 1.05, 2.95, 5); frugt(g, 6.3, 8.95, 1.05, 2.95, 6); pipe(g, 5.35, 3.65)
    g = h.face(q[1], q[2]); g.box(-.3, g.L, 3.65, 4.2, GAB, .3, -.2); plakat(g, .6, 1.6, .5, 2.5, (('Danske', 2.1, .22), ('varer', 1.8, .22)))
    for g in (h.face((-114.2, 1186.4), (-109.8, 1186.4)), h.face((-109.8, 1186.7), (-114.2, 1186.7))): g.rect(0, g.L, 4.7, 7.0, (.055, .06, .065), 0); g.rect(.1, g.L - .1, 4.8, 6.9, (.03, .033, .036), .02)
    for x in (-113.6, -112, -110.4): h.kasse((x, 1186.9), .1, .1, 4.2, 6.6, BLACK)
    # the butcher: white fascia, two windows with a green edge, glazed door, white posts
    f.rect(X(-109.2), X(-90.3), 0, E, MRB, .02); f.box(X(-109.0), X(-101.5), 2.5, 2.97, GAB, .62, 0)
    for x0, x1, k in ((-107.9, -105.6, 0), (-103.75, -101.6, 1)): rude(f, X(x0), X(x1), 1.0, 2.48, 1); f.rect(X(x0) + .08, X(x1) - .08, 1.08, 1.3, (.06, .30, .05), .085); f.rect(X(x0) + .08, X(x1) - .08, 1.3, 1.36, (.40, .04, .03), .085); [f.rect(X(x0) + j * .12, X(x0) + j * .12 + .06, .3, .85, (.42, .43, .42), .05) for j in range(int((x1 - x0) / .12))]
    rude(f, X(-105.0), X(-103.95), .1, 2.6, 1, (.16, .09, .06))
    for x in (-106.9, -102.9): f.label(X(x), 2.74, 2.7, .38, .65, 'Ejegod Slagteren', '#8e1420', '#f2f2ee')
    for x in (-105.3, -109.0): h.kasse((x, 1187.35), .18, .18, 0, 2.7, POST)
    # the baker: open porch with a pointed gable on white posts
    f.rect(X(-101.4), X(-95.3), 0, E, MRB, .03); u = [(-101.4, 3.25), (-98.3, 5.7), (-95.2, 3.25)]; g = h.face((-101.4, 1185.4), (-95.2, 1185.4)); f.poly([(X(-101.4), 3.2), (X(-95.2), 3.2), (X(-98.3), 5.6)], MRB, .03)
    for (x0, z0), (x1, z1) in ((u[0], u[1]), (u[1], u[2])): h.slope([(x0, 1185.0, z0), (x1, 1185.0, z1), (x1, 1194.5, z1), (x0, 1194.5, z0)], OT); reg(h, g, (x0 + 101.4, z0), (x1 + 101.4, z1), o=.4); h.ned([(x0, 1185, z0 - .06), (x1, 1185, z1 - .06), (x1, 1188.1, z1 - .06), (x0, 1188.1, z0 - .06)], GAB)
    for x in (-101.1, -100.4, -95.9, -95.4): h.kasse((x, 1185.6), .17, .17, 0, 3.35, POST)
    f.box(X(-100.2), X(-95.6), 2.62, 2.8, BLACK, .9, .03); rude(f, X(-98.7), X(-95.9), .45, 2.55, 1); rude(f, X(-100.1), X(-98.9), .1, 2.55, 1); f.rect(X(-98.62), X(-95.98), .53, .85, (.03, .03, .032), .085); f.label(X(-97.3), .69, 1.9, .2, .09, 'Kvalitet & kærlighed', '#ffffff', '#1a1a1a')
    f.poly([(X(-98) + 1.05 * math.cos(t), 3.55 + .5 * math.sin(t)) for t in [math.tau * k / 20 for k in range(20)]], WHITE, .1); f.label(X(-98), 3.7, .95, .28, .12, 'Ejegod', '#6b4a2b'); f.label(X(-98), 3.4, 1.35, .32, .12, 'Bageren', '#33302c')
    for x in (-94.4, -92.9, -91.4): f.rect(X(x) - .5, X(x) + .5, 1.0, 1.1, STONE, .06); rude(f, X(x) - .45, X(x) + .45, 1.1, 2.3, 1)
    g = h.face(R[1], R[2]); [rude(g, y, y + 1.1, 1.1, 2.3, 2) for y in (3, 8, 13, 20)]; g.rect(5.2, 6.2, 0, 2.2, GREY, .04)
    h.kasse((-103.2, 1186.4), .55, .55, 0, 1.15, (.48, .12, .14), solid=True); h.kasse((-107.2, 1186.6), 3.0, .9, 0, .4, STONE, solid=True); r = random.Random(5); [h.kasse((-108.3 + k * .55, 1186.6), .4, .5, .4, .4 + r.uniform(.25, .6), HEDGE) for k in range(5)]
    h.slut(('SPAR', 'mad', 'supermarket', (-136.5, 1185)), ('Ejegod Slagteren', 'mad', 'butcher', (-104.5, 1186.6)), ('Ejegod Bageren', 'mad', 'bakery', (-99.4, 1184.8)))
    p = Bygning('SPAR, skilt og vogne'); c = (-148.6, 1184.3); t = (.35, .94); p.kasse(c, 1.6, .22, 0, 1.75, (.50, .012, .03), t); p.kasse(c, 1.6, .22, 1.75, 2.9, WHITE, t); p.solid.append(Point(c).buffer(.7))      # sign at the entrance to the car park
    for sg in (1, -1): d = (c[0] - t[0] * .8 * sg, c[1] - t[1] * .8 * sg); g = p.face(d, (d[0] + t[0] * 1.6 * sg, d[1] + t[1] * 1.6 * sg)); g.poly([(.45, 2.2), (1.15, 2.2), (.8, 2.8)], (.02, .22, .07), .125); g.label(.8, 1.97, 1.0, .3, .125, 'SPAR', '#b8101f', '#f2f2ee'); g.label(.8, 1.3, .9, .2, .125, 'Åben alle dage', '#ffffff', '#b8101f'); g.label(.8, .95, 1.1, .42, .125, '8-20', '#ffffff', '#b8101f')
    SKIP.add(615807959); q = list(osm(615807959).minimum_rotated_rectangle.exterior.coords)[:4]; q = q if Polygon(q).exterior.is_ccw else q[::-1]                       # shelter for the trolleys: red below, glass above
    for k in range(4): g = p.face(q[k], q[(k + 1) % 4]); g.rect(0, g.L, .1, .95, (.50, .012, .03)); n = max(1, round(g.L / 1.2)); g.window(g.L / 2, .95, 2.1, g.L, n, 1, LGREY, .06, .01)
    p.block(q, 2.1, 2.3, LGREY); p.solid.append(Polygon(q)); p.slut(); k = Bygning('Hæk ved SPARs parkeringsplads'); haek(k, (-167.5, 1182.3), (-150.4, 1182.8), 1.3, .85, 3, (.05, .10, .025), 9); k.trees = [(-155.5, 1184.6, .5), (-162.5, 1184.4, .55)]; k.slut()

def pizza():                                           # Solo Pizza & Kebab House: low white building with arched panes, and the wooden fence towards Gaabensevej
    SKIP.add(615807977); foot = osm(615807977); h = Bygning('Solo Pizza & Kebab House'); W_ = (.68, .68, .65); h.krop(foot, 3.2, W_, rows(1.2, 1, 3, 1.1), blind=lambda m, n: n[1] < -.5, top=FELT); a, b = (-85.45, 1185.6), (-75.4, 1185.85); f = h.face(a, b); L = f.L
    f.rect(0, L, 0, .3, (.05, .06, .075), .04); f.box(-.5, L + .3, 2.78, 3.4, W_, .55, -.2); h.ned([f.p(-.5, 2.78, 0), f.p(L + .3, 2.78, 0), f.p(L + .3, 2.78, .55), f.p(-.5, 2.78, .55)]); f.label(L / 2, 3.09, 7.2, .4, .58, 'SOLO PIZZA & KEBAB HOUSE', '#26282b', '#eeeeea')
    x0, n = 3.0, 7; w = (L - .15 - x0) / n; f.rect(x0, L - .1, 2.36, 2.78, (.42, .05, .035), .08)
    for i in range(n * 2): c_ = x0 + (i + .5) * w / 2; f.poly([(c_ + .19 * math.cos(t), 2.58 + .13 * math.sin(t)) for t in [math.tau * k / 10 for k in range(10)]], (.60, .36, .10) if i % 2 else (.66, .60, .50), .09)
    for i in range(n):
        u, v = x0 + i * w + .07, x0 + (i + 1) * w - .07; m = (u + v) / 2; r = (v - u) / 2; f.rect(u, v, 1.15, 2.33, WHITE, .05); f.poly([(u, 1.2), (v, 1.2)] + [(m + r * math.cos(t), 1.95 + .32 * math.sin(t)) for t in [math.pi * k / 8 for k in range(9)]], GLASS, .07); f.rect(v + .03, v + .06, .35, 1.1, LGREY, .05)
    f.rect(0, .45, 0, 2.78, B(.55, .54, .50), .12); f.rect(2.45, 2.9, 0, 2.78, B(.55, .54, .50), .12); rude(f, .55, 2.35, .3, 2.6, 2, WHITE); f.box(.45, 2.45, 0, .16, GREY, .7, 0); f.box(.45, 2.45, .16, .3, GREY, .4, 0)
    p, q = f.p(3.2, 0, -1.2)[:2], f.p(5.8, 0, -1.2)[:2]
    for g in (h.face(p, q), h.face(q, p)): g.rect(0, g.L, 3.55, 4.4, WHITE, .03); g.label(g.L / 2, 4.15, 1.9, .3, .05, 'SOLO PIZZA', '#b8101f', '#f2f2ee'); g.label(g.L / 2, 3.8, 2.1, .26, .05, '& KEBAB HOUSE', '#b8101f', '#f2f2ee')
    g = h.face((-85.2, 1196.6), (-85.5, 1185.6)); rude(g, g.L - 2.2, g.L - .6, .3, 2.6, 2); f.box(9.0, 9.7, .3, 1.0, GREY, .01, 0)
    h.slut(('Solo Pizza & Kebab House', 'mad', 'fast_food', f.p(1.4, 0, 1)[:2]))
    k = Bygning('Plankeværk ved Hospitalsvej'); WD = (.23, .17, .115); r = random.Random(8)
    for a, b in (((-75.0, 1184.9), (-53.2, 1184.6)), ((-53.2, 1184.6), (-53.2, 1187))):
        f = bar(k, a, b, .08, 1.85, WD); g = k.face(b, a); [q_.rect(i * .16, i * .16 + .145, .05, 1.85 + r.uniform(0, .06), tuple(v * r.uniform(.8, 1.2) for v in WD), .055) for q_ in (f, g) for i in range(int(f.L / .16))]
    k.trees = [(-71, 1191, .6), (-64.5, 1192, .45), (-58, 1194, .5)]; k.slut()
    SKIP.add(615806135); h = Bygning('Hospitalsvej 2'); foot = osm(615806135); e = 5.9; h.krop(foot, e, MRB, rows(1.1, 2, 2.75, 1.35), sp=3.1, w=1.3, nx=2, nz=1, blind=lambda m, n: n[1] < -.5, top=RT); h.tag(rect((-50.7, 1185.0), (-41.0, 1185.2), 8.1), e, 2.4, RT, ov=.45, skor=(.55,)); f = h.face((-50.5, 1184.85), (-41.5, 1185.15))
    f.box(0, f.L, 3.0, 5.6, (.40, .12, .07), .16, 0); [f.rect(0, f.L, 3.0 + i * .33, 3.03 + i * .33, (.24, .07, .04), .17) for i in range(1, 8)]; rude(f, 2.4, 3.3, 1.2, 2.2, 1); h.slut()

def cykelboersen():                                    # CykleBoersen: pale brick, large hipped tile roof, recessed entrance at the corner
    SKIP.add(615806931); h = Bygning('CykleBørsen'); LB, DK, BL = B(.62, .50, .34), (.045, .055, .07), (.02, .02, .022); E = 3.9; R = [(-51.6, 1149.2), (-39.3, 1149.2), (-39.3, 1163.2), (-51.6, 1163.2)]
    h.krop(Polygon(R), E, LB, base=(.3, DK), top=FELT); h.krop(Polygon([(-58, 1151.3), (-51.6, 1151.3), (-51.6, 1163.2), (-58, 1162.3)]), 3.3, LB, rows(1.6, 1, 3, .8), top=FELT, cap=ZINC); N_ = [(-67.4, 1162.1), (-42.2, 1163), (-42.2, 1170.35), (-67.5, 1169.8)]; h.krop(Polygon(N_), 3.3, LB, base=(.45, DK), top=FELT, cap=DK)
    h.tag([(-39.0, 1171.6), (-52.0, 1171.6), (-52.0, 1149.2), (-39.0, 1149.2)][3:] + [(-39.0, 1171.6), (-52.0, 1171.6), (-52.0, 1149.2)], E, 6.0, OT, ov=.6); LAB = lambda f, x, z, w, hh, o, bg='#141416': f.label(x, z, w, hh, o, 'CykleBørsen', '#d8252b', bg)
    f = h.face((-39.3, 1149.2), (-39.3, 1163.2)); f.box(-.5, f.L, 3.1, 3.5, DK, .4, 0); rude(f, 7.7, 10.6, .85, 2.4, 1); rude(f, 10.65, 11.6, .1, 2.4, 1); rude(f, 11.65, 13.6, .85, 2.4, 1); [f.rect(a, b, .3, .85, BL, .06) for a, b in ((7.7, 10.6), (11.65, 13.6))]; f.rect(7.7, 13.6, 2.45, 3.1, WHITE, .05); LAB(f, 9.15, 2.0, 1.9, .34, .09, ''); LAB(f, 12.6, 2.0, 1.5, .3, .09, '')
    k = h.kasse; k((-37.9, 1156.6), .7, .16, .1, 2.0, BL, (0, 1)); g = h.face((-37.8, 1156.2), (-37.8, 1157)); g.label(.4, 1.1, .34, 1.6, .03, 'CykleBørsen', '#d8252b', '#141416', 1)
    for g, a, b in ((h.face((-39.3, 1163.2), (-42.2, 1163.2)), 0, 0), (h.face((-42.2, 1163.2), (-42.2, 1170.3)), .3, 3.6)):   # the recess
        g.rect(0, g.L, 0, 3.2, (.10, .10, .105) if b else LB, .02)
        if b: rude(g, a, b, .75, 2.5, 2); LAB(g, (a + b) / 2, 1.05, 2.2, .4, .09); LAB(g, (a + b) / 2, 2.1, 1.8, .32, .09, ''); rude(g, 4.2, 5.7, .05, 2.5, 2)
    k((-38.75, 1163.5), .3, .5, 0, 3.0, DK, solid=True); k((-38.75, 1170.5), .55, .7, 0, 3.0, (.16, .16, .165), solid=True); q = [(-37.6, 1163), (-37.6, 1171.7), (-42.2, 1171.7), (-42.2, 1163)]; h.block(q[::-1], 2.7, 3.35, DK); h.ned([(*p, 2.7) for p in q], (.2, .2, .2)); g = h.face(q[0], q[1]); LAB(g, 4.6, 3.03, 3.2, .5, .03, '#0b0e12'); g = h.face(q[1], q[2]); LAB(g, 2.3, 3.03, 2.6, .42, .03, '#0b0e12')
    f = h.face((-42.2, 1170.35), (-67.5, 1169.8)); f.rect(0, 22, 2.75, 3.1, (.36, .35, .33), .04)                       # windows along Hospitalsvej, the name on every one
    for i in range(8): x = 1.0 + i * 2.6; rude(f, x, x + 2.45, .5, 2.7, 1); f.rect(x + .08, x + 2.37, .55, .92, BL, .085); LAB(f, x + 1.22, .74, 1.9, .3, .095); LAB(f, x + 1.22, 2.05, 1.9, .3, .09, '') if i % 2 == 0 else None; f.box(x - .16, x, .3, 3.1, (.62, .62, .60), .2, 0)
    f = h.face((-67.5, 1169.8), (-67.3, 1162.1)); rude(f, .7, 3.0, .9, 2.6, 1); r = random.Random(2)
    h.krop(Polygon([(-71.9, 1147.3), (-51.6, 1147.4), (-51.6, 1151.3), (-72.1, 1150.7)]), 2.5, B(.36, .35, .33), top=FELT, cap=ZINC); C = B(.33, .12, .08); Q = rect((-39.6, 1138.7), (-39.7, 1146.5), 8.5)      # the red house next door shares the outline
    h.krop(Polygon(Q), 5.9, C, rows(1.2, 2, 2.75, 1.55), sp=2.7, w=1.15, nx=2, nz=2, blind=lambda m, n: abs(n[1]) > .5, top=RT); h.tag(Q, 5.9, 4.4, OT, (0, 0), wall=C, skor=(.8,)); f = h.face(Q[0], Q[1])
    for x in (2.1, 5.7): f.box(x - .75, x + .75, 5.95, 7.75, (.60, .61, .61), -.25, -2.6); f.window(x, 6.2, 7.55, 1.2, 2, 2, WHITE, .08, -.2)
    for i in range(16): p = (-37.4 + r.uniform(-.7, .4), 1150 + i * .85); r.random() < .5 and k(p, r.uniform(.35, .8), r.uniform(.3, .6), 0, r.uniform(.15, .4), (.38, .37, .35))
    h.slut(('CykleBørsen', 'butik', 'bicycle', (-37.2, 1167.5)))

def bladkiosken():                                     # corner of Gaabensevej and Aarslewsgade. The scaffold of October 2025 is left out
    i = 615804789; SKIP.add(i); h = Bygning('Bladkiosken'); X = -17.3; a, m, c, d = (X, 1168.3), (X, 1160.2), (X + .1, 1150.8), (X + 1.6, 1143.3); YW = B(.50, .36, .20)
    A = [m, (X + 8, 1160.2), (X + 8, 1168.3), a]; M_ = [c, (X + 8.2, 1150.8), (X + 8.2, 1160.2), m]; S = [d, (X + 9.8, 1143.4), (X + 9.8, 1150.8), (X + 1.6, 1150.8)]; w_ = lambda P, i=0: h.face(P[3], P[0])
    h.krop(Polygon(A), 3.6, MRB, blind=lambda m_, n: True, top=RT); f = w_(A); h.tag([A[3], A[0], A[1], A[2]], 3.6, 3.5, BT, (0, 0), wall=MRB); f.box(1.0, 3.2, 1.35, 3.0, (.62, .58, .40), .12, 0); f.rect(4.4, 5.4, .1, 2.7, WHITE, .05); f.rect(4.5, 5.3, .15, 2.55, (.60, .60, .58), .06); f.rect(6.2, 7.9, .9, 2.8, (.46, .12, .08), .05)
    h.krop(Polygon(M_), 7.5, MRB, blind=lambda m_, n: n[0] < 0 and m_[0] < X + 1, win=rows(4.5, 1, 3, 1.4), top=FELT, cap=(.09, .11, .12)); f = w_(M_); f.box(-.05, f.L + .05, 6.6, 7.6, (.10, .125, .13), .12, 0); [rude(f, x - .85, x + .85, 4.5, 5.9, 2) for x in (1.9, 4.7, 7.4)]; GR = (.02, .11, .07)
    import gadehuse as G_; G_.shop(h, f, 1.9, 7.9, 'neutral', fr=GR, base=.5, top=2.95, door=.5); f.box(1.7, 8.1, 3.15, 3.85, (.035, .035, .04), .2, 0); f.label(5.0, 3.5, 3.2, .42, .23, 'BLADKIOSKEN', '#ffffff', '#101012'); f.label(2.4, 3.5, 1.1, .3, .23, 'Spil her', '#ffffff', '#101012')
    h.krop(Polygon(S), 3.2, YW, rows(1.0, 1, 3, 1.45), sp=3.2, w=1.3, nx=2, nz=1, top=BT, blind=lambda m_, n: n[1] > .5); h.tag([S[3], S[0], S[1], S[2]], 3.2, 3.6, BT, (0, 0), wall=YW); f = w_(S); f.box(2.6, 4.8, 3.5, 5.5, BLACK, -.3, -2.6); f.window(3.7, 3.8, 5.3, 1.8, 2, 1, DARK, .08, -.25)
    foot = osm(i); rest = foot.difference(unary_union([Polygon(q).buffer(.05) for q in (A, M_, S)])).buffer(-.2).buffer(.2)       # the wing along Aarslewsgade and the yard buildings (guessed)
    for g in geoms(rest, 6): h.krop(g, 3.0, MRB, rows(1.1, 1, 3, 1.2), sp=3.4, w=1.2, top=FELT, cap=ZINC)
    h.slut(('Bladkiosken', 'mad', 'convenience', (X - 1.2, 1155.3)))

def firkloeveren():                                    # the nursery: brown brick, long white window bands, low orange tile roofs, wooden shed, wire fence and big maples
    i = 615807512; SKIP.update((i, 615804567, 615805853)); h = Bygning('Børnehuset Firkløveren'); foot = osm(i); BR = B(.34, .27, .21); h.krop(foot, 3.0, BR, rows(.95, 1, 3, 1.45), sp=3.3, w=2.5, nx=3, nz=1, top=OT)
    for q, hp, r_ in ((rect((-270.4, 1197.8), (-231.2, 1198.7), 10.6), (1, 1), 2.5), (rect((-262.9, 1194.6), (-255.6, 1194.8), 8), (1, 1), 1.8), (rect((-246.3, 1195.6), (-239.2, 1195.8), 7), (1, 1), 1.7), (rect((-231.2, 1191.8), (-214.6, 1192.2), 21.2), (1, 1), 3.4), (rect((-215, 1198.7), (-181.6, 1199.6), 10.2), (1, 1), 2.4)):
        if q: h.tag(q, 3.0, r_, OT, hp, ov=.5)
    h.tag([(-200.4, 1229.4), (-199.9, 1205), (-196.2, 1205), (-196.7, 1229.7)], 3.0, 1.1, OT, (1, 0), wall=BR, ov=.3); f = h.face((-214.6, 1198.5), (-203.4, 1198.8)); f.box(2, 8, 2.7, 3.1, (.10, .10, .11), 1.4, 0)
    h.slut(('Børnehuset Firkløveren', 'kultur', 'kindergarten', (-207, 1197)))
    s = Bygning('Legepladsen, Firkløveren'); WD = (.15, .105, .065); foot = osm(615804567); s.krop(foot, 2.5, WD, rows(1.0, 1, 3, 1.0), sp=4, w=1.6, top=RT); s.tag(rect((-282.4, 1193.6), (-273.4, 1193.8), 5.4), 2.5, 1.5, RT, (1, 1)); c = (-279.7, 1204.9); K = [(c[0] + 3.7 * math.cos(math.tau * k / 6 + .52), c[1] + 3.7 * math.sin(math.tau * k / 6 + .52)) for k in range(6)]
    for k in range(6): a, b = K[k], K[(k + 1) % 6]; s.kasse(a, .16, .16, 0, 2.3, WD); s.slope([(*a, 2.3), (*b, 2.3), (*c, 3.9), (*c, 3.9)], RT); s.ned([(*a, 2.28), (*b, 2.28), (*c, 3.86), (*c, 3.86)], WD)
    s.solid.append(Polygon(K).buffer(-.6)); s.slut()
    g = Bygning('Hegn ved Firkløveren'); y = lambda x: 1183.6 + .012 * (x + 290)
    def traad(a, b, z=1.25):                           # wire fence: posts and rails, thin wires between
        for p, q in ((a, b), (b, a)):
            f = g.face(p, q); f.rect(0, f.L, z - .05, z, LGREY, .01); f.rect(0, f.L, .06, .1, LGREY, .01)
            for t in range(int(f.L / .3) + 1): f.rect(t * .3, t * .3 + .014, .06, z, (.32, .33, .33), .01)
            for t in range(int(f.L / 2.6) + 1): f.rect(t * 2.6, t * 2.6 + .06, 0, z + .05, LGREY, .015)
        g.solid.append(LineString([a, b]).buffer(.5, cap_style=2))
    for x0, x1 in ((-289, -213.4), (-211.6, -206.6), (-204.8, -178)): traad((x0, y(x0)), (x1, y(x1)))
    traad((-178, y(-178)), (-177.6, 1213)); traad((-289, 1212), (-289, y(-289)))
    for x in (-212.5, -205.7):                         # two gates
        for p, q in (((x - .8, y(x)), (x + .8, y(x))), ((x + .8, y(x)), (x - .8, y(x)))): f = g.face(p, q); [f.rect(a, b, .05, 1.75, WHITE, .02) for a, b in ((0, .08), (f.L - .08, f.L))]; [f.rect(0, f.L, z, z + .06, WHITE, .02) for z in (.08, 1.0, 1.69)]; [f.rect(t * .2, t * .2 + .02, .1, 1.7, LGREY, .015) for t in range(1, 8)]
        g.solid.append(LineString([(x - .8, y(x)), (x + .8, y(x))]).buffer(.5, cap_style=2))
    f = g.face((-210.6, y(-210)), (-208, y(-208))); f.rect(0, f.L, .45, 1.1, (.50, .02, .05), .05)
    haek(g, (-288, 1184.6), (-222, 1185.4), 1.0, 1.05, 11, (.06, .10, .025), 9); g.kasse((-250, 1181.3), 78, .35, 0, .22, STONE); g.trees = [(-272, 1186.5, 1.15), (-246.5, 1187, .6), (-223, 1187, .95), (-216, 1188, 1.0), (-200, 1188, .8), (-190, 1188.5, .75)]; g.slut()

def villaer():                                         # detached houses east of Fjordvej. Read off Street View: nos. 2, 4 and 10, the corner houses at Strandboulevarden and Colbjoernsensvej; those behind are guessed
    def hus(i, name, wall, roof, R, e=3.2, r=3.6, hip=(0, 0), n=1, base=None, sp=3.0, w=1.3, ov=.4, frame=WHITE, skor=(.4,), nx=2, nz=2, trim=None, blind=None):
        SKIP.add(i); h = Bygning(name); z = (base[0] if base else 0) + .85; h.krop(osm(i), e, wall, rows(z, n, 2.8, 1.35), sp=sp, w=w, nx=nx, nz=nz, base=base, top=roof, frame=frame, blind=blind)
        for k, q in enumerate(R):
            h.tag(q, e, r, roof, hip, wall=wall, ov=ov, skor=skor if k == 0 else ())
            if trim: D = math.dist(q[1], q[2]); [reg(h, h.face(a, b), p1, p2, .2, trim, ov * .6) for a, b in ((q[1], q[2]), (q[3], q[0])) for p1, p2 in (((-ov, e - r / (D / 2) * ov), (D / 2, e + r)), ((D / 2, e + r), (D + ov, e - r / (D / 2) * ov)))]
        return h
    RDP, HV, WP = (.40, .055, .035), (.70, .70, .67), (.72, .72, .70); BS = (2.05, (.40, .39, .36))
    # Fjordvej 10: tall red brick house with cellar, bay window, dormer and a pointed front gable; the white house with black roof behind it shares the outline
    i = 615804815; SKIP.add(i); h = Bygning('Fjordvej 10'); C = B(.33, .11, .075); a, b = (-334.8, 935.8), (-334.8, 925.5); R = rect(a, b, 9.4); e, r_ = 5.9, 4.3; h.krop(Polygon(R), e, C, rows(2.9, 1, 3, 1.35), sp=3, w=1.2, nx=2, base=BS, kaelder=True, blind=lambda m, n: n[0] < -.5 or n[1] > .5, top=RT); h.tag(R, e, r_, OT, (0, 0), wall=C, ov=.35, skor=(.45,))
    f = h.face(a, b); x0, x1 = 5.0, 10.3; m = (x0 + x1) / 2; f.poly([(x0, 0), (x1, 0), (x1, e), (m, e + r_), (x0, e)], C, .12); f.rect(x0, x1, 0, BS[0], BS[1], .14); f.poly([(x0, e), (x1, e), (m, e + r_)], C, .12)
    for u, v in (((x0, e), (m, e + r_)), ((m, e + r_), (x1, e))): p, q = f.p(u[0], u[1] + .05, .2), f.p(v[0], v[1] + .05, .2); h.slope([p, q, f.p(v[0], v[1] + .05, -4.7), f.p(u[0], u[1] + .05, -4.7)], OT); reg(h, f, u, v, .3, B(.28, .085, .06), .2)
    for x in (m - 1.0, m + 1.0): f.rect(x - .7, x + .7, 2.8, 2.9, STONE, .2); f.window(x, 2.9, 4.3, 1.25, 2, 1, WHITE, .08, .16); f.window(x, .65, 1.55, 1.1, 2, 1, WHITE, .08, .16)
    f.window(m, 6.1, 7.35, 1.6, 2, 1, WHITE, .08, .16); f.poly([(m + .24 * math.cos(t), 8.9 + .24 * math.sin(t)) for t in [math.tau * k / 12 for k in range(12)]], DARK, .16)
    Q = [f.p(u, 0, o)[:2] for u, o in ((1.0, 0), (1.7, .85), (3.5, .85), (4.2, 0))]                                   # bay window
    for u, v in zip(Q, Q[1:]): g = h.face(u, v); g.rect(0, g.L, 0, 5.3, C); g.rect(0, g.L, 0, BS[0], BS[1], .02); g.window(g.L / 2, 2.85, 4.75, g.L - .4, 1 if g.L < 1.3 else 2, 1, WHITE, .08); g.box(-.05, g.L + .05, 5.2, 5.4, WHITE, .1, 0); g.L > 1.3 and g.window(g.L / 2, .65, 1.55, 1.1, 2, 1, WHITE, .08)
    h.flad(Polygon(Q), 5.4, ZINC); h.solid.append(Polygon(Q)); f.box(1.7, 3.5, 5.9, 7.7, WHITE, -.35, -2.4); f.window(2.6, 6.2, 7.5, 1.4, 2, 1, WHITE, .08, -.3); f.poly([(1.5, 7.7), (3.7, 7.7), (2.6, 8.7)], WHITE, -.3); h.slope([f.p(1.45, 7.65, -.15), f.p(2.6, 8.75, -.15), f.p(2.6, 8.75, -3.6), f.p(1.45, 7.65, -2.2)], OT); h.slope([f.p(3.75, 7.65, -.15), f.p(2.6, 8.75, -.15), f.p(2.6, 8.75, -3.6), f.p(3.75, 7.65, -2.2)], OT)
    g = h.face(R[3], R[0]); g.box(3.9, 5.5, 0, 2.05, GREY, 1.3, 0); [g.box(5.5 + k * .3, 5.8 + k * .3, 0, 1.75 - k * .32, GREY, 1.3, 0) for k in range(5)]; g.rect(4.1, 5.3, 2.1, 4.5, WHITE, .06); g.rect(4.25, 5.15, 3.5, 4.3, GLASS, .08); g.window(g.L / 2, 6.1, 7.4, 1.1, 2, 2, WHITE); g.window(1.9, .65, 1.5, 1.0, 2, 1, WHITE)
    rest = osm(i).difference(Polygon(R).buffer(.3)); h.krop(rest, 3.0, WP, rows(.9, 1, 3, 1.3), sp=3.2, w=1.3, top=(.045, .045, .048)); h.tag(rect((-325, 935.4), (-307.2, 935.7), 5.2), 3.0, 3.2, (.045, .045, .048), (0, 0), wall=WP); h.slut()
    # Fjordvej 4 by Strandvej: red brick bungalow with cellar and hipped orange tiles, garages to the north
    i = 615806865; SKIP.add(i); h = Bygning('Fjordvej 4'); C = B(.40, .17, .11); foot = osm(i); S = rect((-352.7, 860.2), (-356.1, 846.4), 9.1); h.krop(Polygon(S), 3.95, C, rows(1.95, 1, 3, 1.35), sp=2.9, w=1.35, nx=2, nz=1, base=(.55, GREY), top=OT); h.tag(S, 3.95, 4.2, OT, (1, 1), ov=.5, skor=(.5,))
    h.krop(max(geoms(foot.difference(Polygon(S).buffer(.3)), 3), key=lambda g: g.area), 2.7, C, blind=lambda m, n: True, top=FELT, cap=ZINC); q = rect((-347.4, 844.0), (-342.6, 845.3), 8); h.krop(Polygon(q), 3.8, C, rows(1.9, 1, 3, 1.3), sp=2.6, w=1.6, nx=2, nz=1, base=(.55, GREY), top=OT); h.tag(rect((-349, 843.6), (-342.6, 845.3), 8), 3.8, 2.6, OT, (1, 1), ov=.45)
    f = h.face(S[0], S[1]); [f.window(x, .1, .5, .9, 2, 1, WHITE) for x in (5.5, 9.5)]; f.box(1.5, 2.9, 0, 1.0, GREY, 1.0, 0); [f.box(2.9 + k * .3, 3.2 + k * .3, 0, .85 - k * .2, GREY, 1.0, 0) for k in range(4)]; f.rect(1.7, 2.7, 1.0, 3.1, WHITE, .06); f = h.face((-350.1, 876.7), (-353.2, 864)); [f.rect(1 + k * 4, 3.8 + k * 4, 0, 2.2, (.16, .10, .06), .04) for k in range(3)]; h.slut()
    # Fjordvej 2: red brick with a dark tile roof, a gable and a glazed room towards the street
    i = 615805206; SKIP.add(i); h = Bygning('Fjordvej 2'); C = B(.40, .155, .10); foot = osm(i); h.krop(foot, 3.2, C, rows(.7, 1, 3, 1.7), sp=4, w=2, nx=2, nz=1, top=BT, frame=DARK, blind=lambda m, n: n[0] < -.5); A, G2 = rect((-358.5, 821.4), (-343.2, 821.4), 5.2), rect((-360.2, 816.2), (-344.4, 816.1), 5.4)
    for q, o in ((A, .35), (G2, .6)): h.tag(q, 3.2, 2.5, BT, (0, 0), wall=C, ov=o, skor=(.3,) if q is A else ()); g = h.face(q[3], q[0]); D = g.L; [reg(h, g, p1, p2, .2, LGREY, .3) for p1, p2 in (((-o, 3.2 - o * .9), (D / 2, 5.75)), ((D / 2, 5.75), (D + o, 3.2 - o * .9)))]
    g = h.face(A[3], A[0]); g.window(2.6, .5, 2.7, 2.6, 2, 1, DARK); g = h.face(G2[3], G2[0]); BRN = (.16, .09, .055); g.rect(.2, g.L - .2, .1, 3.2, BRN, .05); [g.rect(.35 + k * 1.2, 1.4 + k * 1.2, .3, 2.7, GLASS, .07) for k in range(4)]; g.poly([(.4, 3.0), (g.L - .4, 3.0), (g.L / 2, 5.2)], GLASS, .07); g.rect(g.L / 2 - .06, g.L / 2 + .06, 2.7, 5.3, BRN, .09); h.slut()
    i = 615806628; SKIP.add(i); h = Bygning('Strandboulevarden, lavt gult hus'); h.krop(osm(i), 3.4, B(.40, .33, .23), rows(.9, 1, 3, 1.7), sp=4.2, w=2.4, nx=2, nz=1, top=FELT, cap=(.10, .10, .105), frame=DARK); h.kasse((-355.5, 804.5), 1.6, 1.2, 3.3, 4.9, B(.40, .33, .23)); h.kasse((-358.5, 806), .6, .6, 3.3, 4.6, WHITE); h.slut()
    SKIP.add(615805840); h = Bygning('Strandboulevarden, hus bag det gule'); h.krop(osm(615805840), 3.2, B(.40, .16, .10), rows(.9, 1, 3, 1.5), sp=4, w=1.8, nx=2, nz=1, top=FELT, cap=ZINC); h.slut()
    # the row north of Colbjoernsensvej: plastered in red and white, orange tiles, wooden dormers
    def raekke(i, name, x0, x1, parts, y0=1041.8, D=9.4):
        SKIP.add(i); h = Bygning(name); foot = osm(i); h.krop(foot, 2.9, parts[-1][1], rows(.9, 1, 3, 1.3), sp=3, w=1.15, top=OT, blind=lambda m, n: n[1] < -.5); P_ = list(foot.exterior.coords); y0, y1 = (min(p[1] for p in P_ if abs(p[0] - x) < 1.5) - .12 for x in (x0, x1)); q = rect((x0 - .05, y0), (x1 + .05, y1), D); h.tag(q, 2.9, 4.6, OT, (0, 0), wall=parts[0][1], ov=.35, skor=(.33,) if x1 - x0 < 17 else (.3, .7)); f = h.face(q[0], q[1])
        for g, a in ((h.face(q[3], q[0]), 0), (h.face(q[1], q[2]), 1)): g.rect(0, g.L, 0, .4, (.30, .30, .29), .03); g.rect(0, g.L, .4, 2.9, parts[-a][1], .015); [(g.rect(g.L / 2 + s_ * 2.4 - .62, g.L / 2 + s_ * 2.4 + .62, .78, .88, DARK, .08), g.window(g.L / 2 + s_ * 2.4, .88, 2.2, 1.1, 2, 3, WHITE, .06, .05)) for s_ in (-1, 1)]; g.poly([(0, 2.9), (g.L, 2.9), (g.L / 2, 7.45)], parts[-a][1], .01); [g.window(g.L / 2 + s_ * 1.3, 3.9, 5.2, .95, 2, 3, WHITE, .06, .04) for s_ in (-1, 1)]; [reg(h, g, p1, p2, .3, WP, .22) for p1, p2 in (((-.35, 2.56), (g.L / 2, 7.5)), ((g.L / 2, 7.5), (g.L + .35, 2.56)))]
        L = f.L
        for k, (w, c, dc) in enumerate(parts):
            a = L * k / len(parts); b = L * (k + 1) / len(parts); f.rect(a, b, 0, 2.9, c, .02); f.rect(a, b, 0, .4, WP if c == RDP else (.30, .30, .29), .04); n = 3
            for j in range(n): x = a + (j + .5) * (b - a) / n; f.rect(x - .62, x + .62, .78, .88, DARK, .08); f.window(x, .88, 2.2, 1.1, 2, 3, WHITE, .06, .05)
            x = (a + b) / 2; f.box(x - .85, x + .85, 3.3, 5.1, dc, -.3, -3.0); f.window(x, 3.65, 4.85, 1.25, 4, 3, WHITE, .05, -.24); f.poly([(x - 1.05, 5.05), (x + 1.05, 5.05), (x, 5.8)], dc, -.22)
            for s_ in (-1, 1): h.slope([f.p(x + s_ * 1.15, 5.0, -.05), f.p(x, 5.85, -.05), f.p(x, 5.85, -3.4), f.p(x + s_ * 1.15, 5.0, -2.6)], OT if dc != ZINC else ZINC)
        h.slut()
    BRUN = (.10, .055, .035)
    raekke(615808228, 'Colbjørnsensvej, rødt og hvidt hus', -310, -294.6, ((1, RDP, BRUN), (1, HV, ZINC))); raekke(615804234, 'Colbjørnsensvej, hvidt dobbelthus', -290.9, -277.8, ((1, HV, BRUN), (1, HV, BRUN))); raekke(615806770, 'Colbjørnsensvej, rødt dobbelthus', -273.8, -260.8, ((1, RDP, BRUN), (1, RDP, BRUN))); raekke(615807023, 'Colbjørnsensvej, hvidt hus', -257.4, -244.5, ((1, HV, BRUN), (1, RDP, BRUN)))
    i = 615807304; SKIP.add(i); h = Bygning('Fjordvej, garager af røde sten'); h.krop(osm(i), 2.6, MRB, blind=lambda m, n: True, top=FELT, cap=ZINC); h.slut()
    # white houses with steep roofs on Strandmarken
    hus(615807868, 'Colbjørnsensvej, hvid villa', WP, RT, [rect((-312.3, 1008.3), (-304.3, 1008.4), 7.8)], 3.0, 4.6, trim=WP).slut()
    for i, y in ((615807244, 1022.6), (615805574, 1013.0), (615806044, 1003.5), (615808260, 992.5)):
        x0, y0, x1, y1 = osm(i).bounds; hus(i, 'Strandmarken, hvidt hus', WP, RT, [rect((x0 + 2.2, y0 + .2), (x1, y0 + .3), y1 - y0 - .4)], 2.9, 4.3, trim=WP).slut()
    hus(615805705, 'Strandvej, villa', B(.40, .16, .10), RT, [rect((-333.6, 849.8), (-321.4, 850.0), 9.3)], 3.4, 3.4, (1, 1)).slut(); hus(615807751, 'Strandvej, gul villa', YB, RT, [rect((-308.3, 858.9), (-294.8, 859.6), 7.4), rect((-304.8, 868), (-304.7, 846.9), 5.0)], 3.2, 3.0).slut()
    hus(615805807, 'Villa ved Strandvej', MRB, BT, [rect((-302, 873.2), (-284.4, 873.8), 8.2)], 3.2, 3.4).slut(); hus(615804459, 'Strandvej, hus mod syd', YB, BT, [rect(*(lambda b: ((b[0], b[1] + 2.5), (b[2], b[1] + 2.5)))(osm(615804459).bounds), 8)], 3.2, 3.2).slut(); hus(615804635, 'Strandvej, hus nr. 2 mod syd', B(.40, .16, .10), RT, [rect((-327.4, 827), (-327.2, 812.3), 8.2)], 3.3, 3.4).slut()
    g = Bygning('Haver langs Fjordvej'); H_ = lambda a, b, w=.9, z=1.2, c=HEDGE: haek(g, a, b, w, z, len(g.parts) + 1, c, 9); GR = (.075, .11, .02)
    bar(g, (-365.6, 812), (-364.0, 829.5), .3, .8, STONE); H_((-364.7, 812.3), (-363.2, 829), .9, 1.75); H_((-363, 829.8), (-347, 829.8), .9, 1.75)
    H_((-331.5, 960), (-317.6, 1016), 2.6, 2.5, GR); H_((-330, 956.8), (-323.5, 957), 2.2, 2.2, GR); H_((-314.6, 1022), (-314.4, 1028), 1.1, 1.9); H_((-313.5, 1028.3), (-283, 1029.4), 1.0, 1.7)
    for x, y in ((-337.9, 934), (-338.0, 931), (-338.1, 928.4)): H_((x, y - 1.2), (x, y + 1.0), 1.0, .85, (.09, .10, .03))
    g.trees = [(-312, 1021, .95), (-308.5, 1003, .8), (-324, 975, .7), (-322.5, 990, .75), (-340, 917, 1.0), (-341.5, 911, 1.0), (-331, 939.5, .35), (-317, 1000, .7)]; g.slut()

def nordende():                                        # Fjordvej north of Parkvej
    i = 615807958; SKIP.update((i, 615806168, 615807654)); h = Bygning('Fjordvej, lave boliger i to fløje'); C = B(.40, .20, .14); T_ = (.15, .125, .11); foot = osm(i); W_ = blind = lambda m, n: abs(n[0]) > .5 and (m[0] < -338 or m[0] > -275)
    h.krop(foot, 2.85, C, rows(.9, 1, 3, 1.25), sp=3.6, w=1.7, nx=2, nz=1, top=T_, blind=W_)
    for q, hp in (((-340.1, 1671.5, -316.2, 1679.9), (0, 1)), ((-339.6, 1704.6, -315.6, 1712.7), (0, 1)), ((-297.5, 1670.6, -273.1, 1679), (1, 0)), ((-296.6, 1703.6, -272.7, 1711.8), (1, 0))): a, b, c, d = q; h.tag(rect((a, b), (c, b), d - b), 2.85, 2.15, T_, hp, wall=C, ov=.45)
    for q in ((-335.7, 1675, -316, 1708.5), (-296.9, 1675, -277.5, 1708.5)): a, b, c, d = q; h.tag(rect((a, d), (a, b), c - a), 2.85, 3.2, T_, (1, 1), ov=.45, vent=5)
    f = h.face((-335.8, 1700), (-335.8, 1684)); f.rect(7, 9.4, .05, 2.75, WHITE, .05); f.window(8.2, .1, 2.6, 1.3, 2, 1, DARK, .1, .08); [h.face((-340.2, y), (-340.2, y - 1)).window(.5, 1.0, 1.7, .8, 1, 1, WHITE) for y in (1673.4, 1710.6)]; h.slut(); g = Bygning('Hække ved Fjordvej nord'); H_ = lambda a, b, w=.9, z=1.2, c=HEDGE: haek(g, a, b, w, z, len(g.parts) + 1, c, 9)
    for y in (1666.5, 1717.5): H_((-343.5, y), (-337, y), 1.2, 1.2)
    for y in (1688, 1695): H_((-342.2, y - 2), (-342.2, y + 1.4), 1.2, 1.1)
    for k in range(20): g.kasse((-347.2, 1662 + k * 3), .11, .11, 0, 1.15, (.24, .21, .17))
    for a, b in (((-347.2, 1662), (-347.2, 1719)), ((-347.2, 1719), (-347.2, 1662))): f = g.face(a, b); [f.rect(0, f.L, z, z + .02, LGREY, .06) for z in (.3, .6, .9)]; [f.rect(t * .6, t * .6 + .012, .1, 1.0, LGREY, .06) for t in range(int(f.L / .6))]
    g.solid.append(LineString([(-347.2, 1662), (-347.2, 1719)]).buffer(.5)); g.trees = [(-344, 1674, .85), (-344.5, 1685.5, .85), (-344, 1712, .95), (-344, 1722, .9)]
    # Kirstinebergparken: white and grey walls, orange lean-to roofs over the entrances
    for i, dx, dy, k in ((615808000, 0, 0, 0), (615807950, -34.2, -.7, 0), (615805585, 0, 0, 1), (615806148, -34.3, -.8, 1)):
        SKIP.add(i); h = Bygning('Kirstinebergparken'); foot = osm(i); GW = (.56, .56, .545); h.krop(foot, 2.6, (.68, .68, .655), rows(.9, 1, 3, 1.25), sp=3.4, w=1.4, top=FELT); m = lambda *l: [(x + dx, y + dy) for x, y in l]
        L_ = ((m((-399.7, 1713), (-377.4, 1713.3), (-377.4, 1718.3), (-399.7, 1717.8)), 1), (m((-369.6, 1704.7), (-369.6, 1718.3), (-377.3, 1718.3), (-377.3, 1704.6)), 1), (m((-399.4, 1699.7), (-390.5, 1699.8), (-390.5, 1704.7), (-399.4, 1704.6)), 1), (m((-382.7, 1694.7), (-382.7, 1704.7), (-390.4, 1704.7), (-390.4, 1694.6)), 1)) if k == 0 else \
             ((m((-385.6, 1675.2), (-368.8, 1675.3), (-368.8, 1680.3), (-385.6, 1680.2)), 1), (m((-368.6, 1657), (-368.6, 1667), (-376.3, 1667), (-376.2, 1657)), 1), (m((-398.6, 1661.6), (-384.8, 1661.7), (-384.8, 1666.8), (-398.6, 1666.7)), 1), (m((-376.4, 1662), (-371.8, 1662), (-371.8, 1675.3), (-376.4, 1675.3)), 1))
        for q, _ in L_: skraa(h, q, 2.65, 4.1, RT, GW, 2.4)
        h.slut()
    def bung(i, wall, roof, R, r=1.9, e=2.75, flat=False):
        SKIP.add(i); h = Bygning('Pandebjergvej'); h.krop(osm(i), e, wall, rows(.85, 1, 3, 1.35), sp=3.6, w=1.9, nx=2, nz=1, top=FELT, cap=ZINC if flat else None); [h.tag(q, e, r, roof, (0, 0), wall=wall, ov=.55) for q in R]; h.slut()
    LG, GF, SF = B(.52, .43, .27), (.12, .12, .125), (.075, .078, .085); b4 = lambda x0, y0, x1, y1: rect((x0, y0), (x1, y0), y1 - y0) if x1 - x0 >= y1 - y0 else rect((x0, y1), (x0, y0), x1 - x0)
    bung(615806412, LG, GF, [b4(-393.8, 1737.3, -376.6, 1747.7), b4(-382.4, 1732.6, -376.6, 1743)]); bung(615807368, WHITE, SF, [b4(-380.6, 1763, -365.2, 1772.2)]); bung(615804771, LG, FELT, [], flat=True); bung(615805866, LG, GF, [b4(-397.5, 1782.7, -381.2, 1791.9)]); bung(615806598, (.10, .10, .105), FELT, [], flat=True, e=2.4); bung(615804555, B(.42, .19, .12), SF, [b4(-398.2, 1806.1, -382.2, 1816)])
    bung(615804636, LG, (.24, .12, .085), [b4(-398.6, 1828, -382.4, 1840.5)], r=3.2); bung(615804101, (.10, .10, .105), FELT, [], flat=True, e=2.4); bung(615808414, WHITE, GF, [b4(-392.1, 1849.2, -378.7, 1858.8)])
    H_((-357.3, 1728), (-357.9, 1800), 1.0, 1.55, (.075, .105, .025)); H_((-358, 1800.2), (-358.4, 1868), 1.0, 1.75, (.075, .105, .025)); H_((-358.8, 1668), (-358.7, 1681.8), 1.2, 1.0, (.10, .09, .03)); H_((-358.6, 1690.5), (-358.4, 1722), 1.2, 1.0, (.10, .09, .03))
    for y in (1758, 1777, 1801, 1823): H_((-359, y), (-364.5, y), .8, 1.4)
    r = random.Random(12); g.trees += [(-362, 1712, .45), (-363, 1693, .4), (-364, 1787, .6), (-366, 1744, .6), (-363, 1845, .6)] + [(-312 + r.uniform(-9, 9), 1742 + k * 6.2, r.uniform(.75, 1.15)) for k in range(18)] + [(-292 + r.uniform(-7, 7), 1746 + k * 8.5, r.uniform(.8, 1.2)) for k in range(13)]
    f = [(-334, 1799), (-330, 1804)]; WL = (.15, .11, .08); c = (-332, 1801.5)                                      # the arch of willow on the lawn
    for k in range(10):
        t0, t1 = math.pi * k / 10, math.pi * (k + 1) / 10; p = lambda t: (c[0] + 2.6 * math.cos(t) * .6, c[1] - 2.6 * math.cos(t) * .8, .05 + 2.3 * math.sin(t)); a, b = p(t0), p(t1); q = [a, b, (b[0], b[1], b[2] + .14), (a[0], a[1], a[2] + .14)]; g.quad(q, WL); g.quad(q[::-1], WL)
    g.slut()

for fn in (hovedbygning, y_floej, sengebygning, spaerring, fysio, fjordvejsfloej, regionshuset, fjordvej_syd, hospitalsvej, roede_blokke, oest, groent, spar, pizza, cykelboersen, bladkiosken, firkloeveren, villaer, nordende): fn()
YARDS = [] if SENGEBYGNING_FAERDIG else [(Polygon([(-352, 1156), (-328, 1041), (-334, 1038), (-394, 1031), (-458, 1021), (-462, 1040), (-409, 1062), (-404, 1083), (-390, 1086), (-394, 1107), (-394, 1112), (-385, 1144), (-377, 1151)]), (146, 134, 114))]
LAWNS = [Polygon([(-339.5, 1163), (-331, 1120), (-322, 1092), (-172, 1092), (-172, 1166), (-318, 1167)])]
print('hospital and Fjordvej:', len(HOUSES), 'houses,', sum(len(h.wall) + len(h.roof) + len(h.brick) for h in HOUSES), 'quads')
