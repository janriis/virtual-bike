# Roads that lie in a cutting below the railway: the same idea as underfoering.py (the tracks stay at street level, the road is sunk),
# but with an ordinary bridge on two pairs of pillars over a cutting with grass banks. One Cut per place.
#   s = metres along the road, o = metres to the left of its middle. A cross-section, from right (-) to left (+):
#   bank top - foot of the bank - walkway - kerb, road, kerb - walkway - foot of the bank - bank top
# Read off Street View, October 2025. Guessed everywhere: the exact depths, the slope of the banks, and the places of the trees.
import json, math
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union, substring
from geo import *
import underfoering as UF
from underfoering import tab

_el = {e['id']: e for e in json.load(open('by_osm.json'))['elements'] if e['type'] == 'way'}
_line = lambda i: LineString([xy(p) for p in _el[i]['geometry']])
ASF, WHITE, PAVE = [.055, .055, .06], [.55, .55, .53], [.17, .165, .16]

def axis(ids):
    P = []
    for i in ids:
        g = list(_line(i).coords)
        if not P and len(ids) > 1:
            q = _line(ids[1]).boundary
            if Point(g[0]).distance(q) < .3 and Point(g[-1]).distance(q) > .3: g = g[::-1]      # the first way must end where the second begins
        if P and math.dist(P[-1], g[-1]) < math.dist(P[-1], g[0]): g = g[::-1]
        P += [q for q in g if not P or math.dist(P[-1], q) > .3]
    return LineString(P)

class Cut:
    def __init__(c, name, ids, rail, s0, s1, half, depth, road, right, left, rise_r, rise_l, bank, reach, lo, foot, stair=(), signs=(), trees=(), lines=(), kind=0, rw=7.5, decks=None, zr=None, zl=None, edge=None, paths=(), over=(), tun=False, gates=(), sm=9, line=None):
        c.name, c.ids, c.s0, c.s1, c.right, c.left, c.rr, c.rl, c.bank, c.reach, c.road = name, ids, s0, s1, right, left, rise_r, rise_l, bank, reach, road
        c.zr, c.zl, c.edge, c.over = zr, zl, edge, set(over); c.ax = LineString(line) if line else axis(ids); c.tun, c.gates, c.sm = tun, [list(g) for g in gates], sm; r = _line(rail) if not tun else None; c.rds = []
        if tun:
            for i_ in rail:                              # a path tunnel: the direction of the road above just where it crosses
                r = _line(i_); q = r.project(c.ax.intersection(r).centroid); a, b = (r.interpolate(max(0, min(r.length, q + d))) for d in (-8, 8)); L = a.distance(b); c.rds.append(((b.x - a.x) / L, (b.y - a.y) / L))
            c.sb = sum(decks[0]) / 2
        else: c.sb = c.ax.project(c.ax.intersection(r)); a, b = r.coords[0], r.coords[-1]; L = math.dist(a, b); c.rd = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
        c.decks = decks or [(round(c.sb - half, 2), round(c.sb + half, 2))]; c.rail = c.decks[0]; c.zp = depth; ends = [v for d in c.decks for v in d]; c.ends = (min(ends), max(ends))
        ss = sorted({s0, s1, *ends, *[s0 + 2 * k for k in range(int((s1 - s0) / 2) + 1)]}); ss = [s for s in ss if s in ends or min(abs(s - d) for d in ends) > .3]
        c.rows = []
        for s in ss:                                         # a path tunnel has concrete walls: at its mouths there are two cross-sections, one with grass banks and one without
            i_ = [k for k, d in enumerate(c.decks) for v in d if tun and s == v]; first = i_ and s == c.decks[i_[0]][0]; inside = tun and any(a <= s <= b for a, b in c.decks)
            if first: c.rows.append(c.row(s))
            c.rows.append(c.row(s, inside))
            if i_ and not first: c.rows.append(c.row(s))
        at = lambda r, k: (r[1] + r[3] * r[k], r[2] + r[4] * r[k])
        poly = lambda i, j: Polygon([at(r, i) for r in c.rows] + [at(r, j) for r in c.rows[::-1]])
        c.CUT, c.FLOOR = poly(7, 12), poly(8, 11); assert c.CUT.is_valid and c.FLOOR.is_valid, name
        c.DECK = unary_union([Polygon([c.pt(a, -25), c.pt(b, -25), c.pt(b, 25), c.pt(a, 25)]) for a, b in c.decks])
        if tun: c.DECK = unary_union([Polygon([at(q, 7) for q in R] + [at(q, 12) for q in R[::-1]]) for a, b in c.decks for R in [[q for q in c.rows if a <= q[0] <= b and q[12] - q[7] < 4.6]]])
        c.lo, c.foot, c.stair, c.signs = lo, foot, [list(q) for q in stair], [list(q) for q in signs]
        c.trees = [(*c.pt(s, o), k) for s, o, k in trees]
        m = [s for a, b in c.decks for s in ([a + 1.3, b - 1.3] if b - a > 5 else [(a + b) / 2])]; e_ = edge or road; c.posts = [] if tun else [[s, o, .36] for s in m for o in (-tab(e_, s) - .3, tab(e_, s) + .3)]
        c.strips = UF._strip_in(ids, c.CUT, rw, kind, ASF)
        if line: g = substring(c.ax, s0, s1); c.strips = [dict(w=rw, k=kind, c=ASF, p=[[round(v, 2) for v in g.interpolate(min(g.length, k)).coords[0]] for k in range(int(math.ceil(g.length)) + 1)])]
        for i_ in paths: c.strips += UF._strip_in([i_], c.CUT, 2.6, 0, UF.PATH)
        for q in UF._strip_in(ids, c.CUT, .14, 6, WHITE):
            l = LineString(q['p'])
            for o in lines:
                g = l.offset_curve(o)
                if g.geom_type == 'LineString' and g.length > 4: c.strips.append(dict(q, p=[[round(v, 2) for v in g.interpolate(min(g.length, 2 * k)).coords[0]] for k in range(int(math.ceil(g.length / 2)) + 1)]))
    def depth(c, s): return sum(tab(c.zp, s + d) for d in range(-c.sm, c.sm + 1)) / (2 * c.sm + 1)
    def frame(c, s):
        p = c.ax.interpolate(s); a, b = c.ax.interpolate(max(0, s - 9)), c.ax.interpolate(min(c.ax.length, s + 9)); L = a.distance(b); n = (-(b.y - a.y) / L, (b.x - a.x) / L)
        if c.tun:
            j = min(range(len(c.decks)), key=lambda i: max(0, c.decks[i][0] - s, s - c.decks[i][1])); c.rd = c.rds[min(j, len(c.rds) - 1)] if c.rds else (0, 1); near = max(0, c.decks[j][0] - s, s - c.decks[j][1])
        if c.tun and not c.rds: a, b = c.ax.interpolate(max(0, s - 1.5)), c.ax.interpolate(min(c.ax.length, s + 1.5)); L = a.distance(b); return p.x, p.y, -(b.y - a.y) / L, (b.x - a.x) / L
        k = c.rd if c.rd[0] * n[0] + c.rd[1] * n[1] > 0 else (-c.rd[0], -c.rd[1]); d = near if c.tun else max(0, c.ends[0] - s, s - c.ends[1]); w = max(0, 1 - d / 26); w = w * w * (3 - 2 * w)      # by the bridge the cross-section turns to lie along the tracks
        n = (n[0] * (1 - w) + k[0] * w, n[1] * (1 - w) + k[1] * w); L = math.hypot(*n); return p.x, p.y, n[0] / L, n[1] / L
    def pt(c, s, o): x, y, nx, ny = c.frame(s); return x + nx * o, y + ny * o
    def row(c, s, inside=False):
        z = min(0, c.depth(s)); h = tab(c.road, s); a, b = tab(c.right, s), tab(c.left, s); zr, zl = min(0, z + min(tab(c.rr, s), -z * .75)), min(0, z + min(tab(c.rl, s), -z * .75)); R = c.reach(s)
        if c.zr: zr = max(z, tab(c.zr, s))
        if c.zl: zl = max(z, tab(c.zl, s))
        g = tab(c.edge, s) if c.edge else h
        so, no = -h - a, h + b; st, nt = max(so - .1 - c.bank * -zr, min(so - .1, -R[0])), min(no + .1 + c.bank * -zl, max(no + .1, R[1]))
        for g_, w, k, L in c.gates:                          # a side path comes down the bank here: the bank is drawn out to a gentle slope
            f = max(0, 1 - max(0, abs(s - g_) - w) / 4); f = f * f * (3 - 2 * f)
            if k < 0: st = st + (so - L - st) * f
            else: nt = nt + (no + L - nt) * f
        if inside: st, nt = so - .1, no + .1
        return [round(v, 4) for v in (s, *c.frame(s))] + [round(v, 3) for v in (z, zr, st, so, -h, h, no, nt, zl, -g, g)]
    def out(c): return dict(rows=c.rows, rail=c.rail, decks=c.decks, verge=int(bool(c.edge)), grass=int(c.name == 'Omfartsvejen'), stair=c.stair, open=1, lo=c.lo, foot=c.foot, posts=c.posts, signs=c.signs, **(dict(path=1, bare=int(c.name == 'Søgangen'), gates=[g[:3] for g in c.gates]) if c.tun else {}))

# Overgade (Street View, October 2025): a narrow road in a deep green cutting, a pavement on the west side only, a concrete bridge from 1964 with the sign "3,9 m",
# and on the east side a concrete wall with a raised path under the bridge and stairs up at both ends.
OVERGADE = Cut('Overgade', [25510474], 46045266, 46, 316, 4.2, depth=[(56, 0), (130, -3.2), (206, -4.65), (232, -4.65), (308, 0)],
    road=[(46, 3.75), (316, 3.75)], right=[(200, .5), (206, 2.2), (240, 2.2), (247, .5)], left=[(46, 1.9), (316, 1.9)], rise_r=[(200, .1), (206, 1.15), (240, 1.15), (247, .1)], rise_l=[(46, .12), (316, .12)],
    bank=1.45, reach=lambda s: (12.9, 12.9), lo=-.72, foot=.0, stair=[(208.2, 1.0, -1), (236.5, 1.0, -1)], signs=[(1, 1.4, '3,9 m'), (-1, -1.4, '3,9 m')], kind=1, rw=7.2,
    trees=[(s, o, k) for s, o, k in ((66, 8.8, .9), (78, -8.6, .8), (90, 10.2, 1.1), (101, -9.6, 1.0), (112, 10.8, 1.2), (124, -10.4, .9), (135, 10.6, 1.15), (147, -8.4, 1.0), (158, 11.4, 1.2), (169, -11.2, 1.1), (180, 11.2, 1.0), (191, -11.4, 1.0),
                                      (252, -10.6, 1.1), (259, 11.4, 1.1), (266, -8.8, 1.0), (273, 10.4, 1.15), (281, -9.4, .9), (289, 9.0, 1.0), (298, -7.8, .9), (306, 8.2, .8))])
# Enighedsvej (Street View, October 2025): white edge lines, raised pavements with railings behind low concrete walls on both sides, a slim concrete bridge.
ENIGHEDSVEJ = Cut('Enighedsvej', [25334551, 666321991, 666321989], 46045269, 558, 764, 4.6, depth=[(565, 0), (670, -4.6), (682, -4.6), (757, 0)],
    road=[(558, 3.9), (585, 4.3), (735, 4.3), (764, 3.9)], right=[(558, 1.8), (640, 1.8), (660, 2.8), (692, 2.8), (712, 1.8), (764, 1.8)], left=[(558, 1.8), (640, 1.8), (660, 2.8), (692, 2.8), (712, 1.8), (764, 1.8)], rise_r=[(572, .12), (630, 1.1), (712, 1.1), (752, .12)], rise_l=[(572, .12), (630, 1.1), (712, 1.1), (752, .12)],
    bank=1.25, reach=lambda s: (tab([(614, 6.2), (640, 12.6), (725, 12.6), (745, 8)], s),) * 2, lo=-.62, foot=.45, stair=[(655, 1.0, 1), (715, 1.0, 1)], signs=[(-1, 1.2, '4,1 m'), (1, -1.2, '4,1 m')], lines=(2.95, -2.95), rw=8.5,
    trees=[(s, o, k) for s, o, k in ((636, 11.4, .7), (646, -11.6, .9), (696, -11.4, .8), (704, 11.6, .9), (724, 10.8, .7))])

# Stubbekøbingvej (Street View, October 2025): a wide cutting with cycle paths half-way up the banks; three tracks on one bridge and the cycle bridge beside it.
STUB = Cut('Stubbekøbingvej', [39465649], 980953914, 14, 229, 6, depth=[(20, 0), (112, -5.0), (146, -5.0), (224, 0)], decks=[(130.6, 145.0), (119.6, 124.6)], over=[46333245],
    road=[(14, 9.2), (60, 9.6), (229, 9.4)], edge=[(14, 5), (229, 5)], right=[(14, 4.8), (229, 4.6)], left=[(14, 3.2), (229, 3.6)], rise_r=[(0, 0)], rise_l=[(0, 0)],
    zr=[(20, 0), (62, 0), (114, -3.35), (146, -3.35), (205, 0)], zl=[(20, 0), (62, 0), (114, -3.35), (146, -3.35), (205, 0)], bank=1.5, reach=lambda s: (20, 20), lo=-.8, foot=.0, lines=(3.9, -3.9), kind=1, rw=9, paths=[39465646, 465429222, 465429221, 314900925], signs=[])
# The bypass (E55, Street View, October 2025): a deep grass cutting under two railway bridges and the cycle bridge.
OMFART = Cut('Omfartsvejen', [315043484, 666325087, 666325088], 756621683, 778, 1004, 6, depth=[(786, 0), (882, -5.2), (900, -5.2), (929, -4.9), (999, 0)], decks=[(885.2, 897.8), (924.2, 929.2)], over=[296419572],
    road=[(778, 5.6), (1004, 5.6)], right=[(778, .6), (1004, .6)], left=[(778, .6), (1004, .6)], rise_r=[(0, .02)], rise_l=[(0, .02)], bank=1.7, reach=lambda s: (17, 17), lo=-.8, foot=.0, lines=(3.9, -3.9), kind=1, rw=9)
# Prinsholmvej (Street View, October 2025): the road dips under the railway, the cycle path to the north goes higher up through its own opening.
PRINS = Cut('Prinsholmvej', [465426207], 46045125, 442, 652, 4.2, depth=[(450, 0), (534, -4.8), (552, -4.8), (645, 0)],
    road=[(442, 9.0), (652, 9.0)], edge=[(442, 4.1), (652, 4.1)], right=[(442, .1), (652, .1)], left=[(442, 3.2), (652, 3.2)], zr=[(450, 0), (490, -1.0), (534, -3.3), (552, -3.3), (610, -1.0), (645, 0)], zl=[(450, 0), (490, 0), (534, -3.3), (552, -3.3), (606, 0)], rise_r=[(0, .02)], rise_l=[(0, .02)], bank=1.5, reach=lambda s: (13.5, 17), lo=-.75, foot=.0, kind=1, rw=7.5, paths=[191800528, 1085989618, 1085989619])

# Tunnels for cyclists and walkers. Street View (September and October 2025) shows them from the road above: a path between grass slopes, a light concrete edge with a railing over the mouth, and
# in the distance the low square opening. Depth, slope and inside are guessed.
def tunnel(name, ids, over, decks, z, limit=lambda s: (6.5, 6.5), roads=None, half=1.5, side=.5, rw=2.8, **kw):
    return Cut(name, ids, over[:1] if roads is None else roads, z[0][0] - 2, z[-1][0] + 2, 0, depth=z, road=[(0, half)], right=[(0, side)], left=[(0, side)], rise_r=[(0, .02)], rise_l=[(0, .02)], bank=1.6, reach=limit, lo=-.42, foot=.0, rw=rw, decks=decks, over=over, tun=True, sm=3, **kw)
ZT = -2.75
# Søgangen: from Søvej down under the tracks and Brovejen, then up along the west side of Brovejen between concrete walls. On the map the last piece is steps; here it is a ramp one can ride on.
def _soeg():
    P = list(axis([25340814, 224838194, 390578613]).coords); (x, y), (u, v) = P[-1], list(_line(390578614).coords)[1]; L = math.dist((x, y), (u, v)); d = ((u - x) / L, (v - y) / L); w = (d[1], -d[0])
    if w[0] > 0: w = (-w[0], -w[1])                         # half a metre further from the road than on the map, so that the wall stands at the kerb
    a = P[-2]; m = math.dist(a, (x, y)); e = ((x - a[0]) / m, (y - a[1]) / m); den = e[0] * d[1] - e[1] * d[0]; q = (x + w[0] * .5, y + w[1] * .5); t = ((q[0] - a[0]) * d[1] - (q[1] - a[1]) * d[0]) / den; K = (a[0] + e[0] * t, a[1] + e[1] * t)
    r = 3.6; b, c = (K[0] - e[0] * r, K[1] - e[1] * r), (K[0] + d[0] * r, K[1] + d[1] * r)      # the corner is rounded
    arc = [((1 - k / 10) ** 2 * b[0] + 2 * k / 10 * (1 - k / 10) * K[0] + (k / 10) ** 2 * c[0], (1 - k / 10) ** 2 * b[1] + 2 * k / 10 * (1 - k / 10) * K[1] + (k / 10) ** 2 * c[1]) for k in range(11)]
    P = P[:-1] + arc; n = LineString(P).length; return P + [(K[0] + d[0] * 27, K[1] + d[1] * 27)], n
_SL, _SN = _soeg()
SOEG = tunnel('Søgangen', [25340814, 224838194, 390578613], [220169364, 320401561, 465426211], [(33, round(_SN, 2))], [(2, 0), (31, ZT), (_SN + 1, ZT), (_SN + 19, 0)], limit=lambda s: (1.8, 1.8), roads=[], half=1.35, side=.35, rw=2.6, line=_SL)
# beside that ramp Brovejen has no pavement and a narrower lane: this piece of the road is drawn with the cuttings
_b = _line(320401561); _m = [_b.project(Point(SOEG.pt(s, 0))) for s in (_SN, SOEG.s1)]; SLIM = {320401561: (max(0, min(_m)), max(_m) + 1)}
SOEG.strips.append(dict(w=7.4, k=1, c=ASF, p=[[round(v, 2) for v in _b.interpolate(d).coords[0]] for d in (SLIM[320401561][0] - .0 + (SLIM[320401561][1] - SLIM[320401561][0]) * k / 10 for k in range(11))]))
TUNNELS = [SOEG,
    tunnel('Prinsholmvej sti', [191800531, 229809562, 229809557, 229809586], [156619887], [(775, 795)], [(737, 0), (772, ZT), (798, ZT), (836, 0)]),
    tunnel('Holger Brodthagensvej og Gedser Landevej sti', [229814141, 229814142, 229814146, 229814143, 229814148], [23645712, 393877076, 46332996, 37974100], [(528, 547.4), (621.5, 643.4)], [(489, 0), (525, ZT), (646, ZT), (690, 0)], limit=lambda s: (tab([(643, 6.5), (646, 4.2), (658, 4.2), (664, 6)], s),) * 2, roads=[23645712, 393877076], stair=[(561, 1.0, -1)]),
    tunnel('Gaabensevej syd sti', [46610700, 45400841, 45400840], [45975506], [(609.7, 627.8)], [(571, 0), (607, ZT), (631, ZT), (672, 0)]),
    tunnel('Gaabensevej nord sti', [45400626, 45400625, 285732688], [1456481061, 42342222], [(35.5, 55.8)], [(2, 0), (33, ZT), (57, ZT), (75.5, 0)]),
    tunnel('Stubbekøbingvej sti', [57038897, 229851575, 229851577], [57040192, 313677218, 295211645], [(368.6, 387.9)], [(330, 0), (366, ZT), (391, ZT), (430, 0)], limit=lambda s: (4.6, 4.6), gates=[(359.6, 4, -1, 12), (396.4, 4, -1, 12)], paths=[57039049]),
    tunnel('Grønsundsvej vest sti', [31109532, 31109541, 31109542], [159084582], [(756.7, 776.4)], [(720, 0), (754, ZT), (779, ZT), (815, 0)]),
    tunnel('Grønsundsvej øst sti', [131538894, 131538891, 131538893], [666313309], [(122, 140.7)], [(84, 0), (119, ZT), (143, ZT), (181, 0)])]
CUTS = [OVERGADE, ENIGHEDSVEJ, STUB, OMFART, PRINS] + TUNNELS
OPENED = {1085989619, 224838194, 390578613, 229809557, 229814142, 229814143, 45400841, 45400625, 229851575, 31109541, 131538891}                                     # tunnels of the map that are now open to ride through
CUT = unary_union([UF.CUT] + [c.CUT for c in CUTS]); FLOOR = unary_union([UF.FLOOR] + [c.FLOOR for c in CUTS]); DECKS = unary_union([UF.DECKS] + [c.DECK for c in CUTS])
TREES = UF.TREES + [t for c in CUTS for t in c.trees]; LID = unary_union([c.DECK for c in TUNNELS]); DRY = CUT.difference(LID.intersection(unary_union([c.CUT for c in TUNNELS]))); SOVEJ = UF.SOVEJ; LANES = UF.LANES | {39465649, 465426207}; UPEDGE = UF.UPEDGE | {i for c in CUTS for i in c.over}

def split(ln, i):
    """(piece, sunk?) of a way: the sunk pieces are drawn with the cutting; Søvej passes above"""
    if i in SLIM: a, b = SLIM[i]; return [(q, False) for q in (substring(ln, 0, a), substring(ln, b, ln.length)) if q.length > .3]
    if i in UPEDGE or not ln.intersects(CUT): return [(ln, False)]
    f = lambda g: [p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'LineString' and p.length > .3]
    return [(p, False) for p in f(ln.difference(CUT))] + [(p, True) for p in f(ln.intersection(CUT))]

def dry(p):
    """cycle lanes and kerbs drawn at street level: only the parts outside the cuttings"""
    l = LineString(p)
    if not l.intersects(DRY): return [p]
    g = l.difference(DRY); return [list(q.coords) for q in getattr(g, 'geoms', [g]) if q.length > .5]
def clear(walls):
    """points along the walkways that must be free to ride and walk on, although gardens and hedges come close; never inside a house"""
    out = []
    for rows in [UF.ROWS] + [c.rows for c in CUTS]:
        for r in rows:
            for a, b in ((8, 9), (10, 11)):
                n = max(1, int((r[b] - r[a]) / .5))
                for k in range(n + 1):
                    o = r[a] + (r[b] - r[a]) * k / n; x, y = r[1] + r[3] * o, r[2] + r[4] * o
                    for d in (0, 1):
                        p = (x + r[4] * d, y - r[3] * d)
                        if not any(w.distance(Point(p)) < .45 for w in walls(Point(p))): out += [round(p[0], 1), round(p[1], 1)]
    return out
def out(walls): return dict(sites=[UF.out()] + [c.out() for c in CUTS], strips=UF.STRIPS + [q for c in CUTS for q in c.strips], ground=UF.ground(CUT), clear=clear(walls))
if __name__ == '__main__':
    for c in CUTS:
        print(c.name, 'bridge at', round(c.sb, 1), 'steepest', round(max(abs(b[5] - a[5]) / (b[0] - a[0]) for a, b in zip(c.rows, c.rows[1:])), 3), 'm2', round(c.CUT.area), 'lowest', min(r[5] for r in c.rows))
        for i, e in _el.items():
            t = e.get('tags', {})
            if len(e['geometry']) > 1 and ('highway' in t or 'building' in t):
                l = _line(i)
                if l.intersects(c.CUT): print('  ', i, {k: v for k, v in t.items() if k in ('highway', 'building', 'name')}, round(l.intersection(c.CUT).length, 1), 's', round(c.ax.project(l.intersection(c.CUT).centroid)))
