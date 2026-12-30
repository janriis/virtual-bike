# Soevej, Vinkelvej and Groennegaardsvej house by house.
# Street View by Google, October 2025, used only as reference (no imagery is included). Footprints from OpenStreetMap.
# Guessed: heights, the backs and yards, roofs that cannot be seen, and the exact place of some windows (read off the pictures, about half a metre).
# One OSM outline is often two houses on Soevej: the parts are listed from south to north (rising station along the road).
import math
import shapely
from shapely.geometry import Polygon, LineString, Point, box
import gadehuse as G
from gadehuse import house, B, TILE, TILEB, SLATE, GLASS, WHITE, LGREY, GREY, DARK, BLACK, STONE, CREAM, haek, bar, railing, shop, villa
from hospital import Bygning, osm, geoms
import geo

HOUSES, SKIP, YARDS, CLAIMED = [], set(), [], set()
P = dict
def way(i): return [geo.xy(p) for p in next(e for e in G._o if e['type'] == 'way' and e['id'] == i)['geometry']]
def road(parts):
    c = []
    for i, rev in parts:
        g = way(i)[::-1] if rev else way(i); c += g if not c else g[1:]
    return LineString(c)
SV = road([(157731559, False), (425177923, False), (46332998, True), (46333003, True), (156520577, True)])      # south end -> north end
VK = road([(156520584, True)])                                                                                  # west -> east

# colours
YEL, OCH, ORA, CRM, PNK, ROSE, WHI, LGY, GRY, DGY, BLU, PALE = (.66, .47, .17), (.62, .33, .055), (.70, .30, .04), (.72, .66, .50), (.60, .40, .34), (.55, .22, .16), (.74, .74, .71), (.55, .56, .55), (.36, .37, .37), (.13, .14, .15), (.30, .38, .48), (.58, .62, .65)
RED, DRED, YBR, BBR = B(.36, .12, .08), B(.27, .08, .055), B(.47, .35, .19), B(.40, .31, .19)
BLK, BRT, RTL = (.050, .040, .037), (.12, .060, .048), (.40, .105, .055)          # black, brown-red and red tiles
DOORB, DOORG, DOORBL, DOORR = (.10, .045, .025), (.035, .06, .05), (.03, .05, .12), (.16, .03, .02)

def frontline(i, L, side):
    """the wall of outline i that faces the road L: (start, end) from left to right seen from the road, and the depth"""
    p = osm(i)
    if p.geom_type != 'Polygon': p = max(geoms(p), key=lambda g: g.area)
    c = p.centroid; s = L.project(c); a, b = L.interpolate(max(0, s - 6)), L.interpolate(min(L.length, s + 6)); l = a.distance(b)
    t = ((b.x - a.x) / l, (b.y - a.y) / l); q = L.interpolate(s); n = (c.x - q.x, c.y - q.y)
    k = n[0] * -t[1] + n[1] * t[0]; n = (-t[1], t[0]) if k > 0 else (t[1], -t[0])               # n = away from the road
    uv = [((x - q.x) * t[0] + (y - q.y) * t[1], (x - q.x) * n[0] + (y - q.y) * n[1]) for x, y in p.exterior.coords]
    u0, u1, v0, v1 = min(u for u, v in uv), max(u for u, v in uv), min(v for u, v in uv), max(v for u, v in uv)
    at = lambda u, v: (q.x + t[0] * u + n[0] * v, q.y + t[1] * u + n[1] * v)
    A, B_ = at(u0, v0), at(u1, v0)
    if side == 'R': A, B_ = B_, A
    return p, A, B_, v1 - v0

def rear(h, p, A, B_, D, z, wall, top=(.085, .085, .09)):
    """what the outline holds behind the house itself: a low wing"""
    f = G.huse.Face(None, A, B_); strip = Polygon([f.p(-6, 0, 2)[:2], f.p(f.L + 6, 0, 2)[:2], f.p(f.L + 6, 0, -D - .1)[:2], f.p(-6, 0, -D - .1)[:2]])
    for g in geoms(p.difference(strip)):
        if g.area < 12: continue
        g = shapely.geometry.polygon.orient(g.simplify(.3)); cs = list(g.exterior.coords)
        for a, b in zip(cs, cs[1:]):
            if math.dist(a, b) > .3: w = h.face(a, b); w.rect(0, w.L, 0, z, wall)
        h.lid(cs[:-1], z, top, True); h.parts = h.parts + [g]

def mk(i, L, side, parts, name='', D=8.5):
    """parts = [(width share, spec)] south to north (or west to east). spec: e, r, wall, roof, kind and the facade keys of gadehuse.dress()"""
    SKIP.add(i); p, A, B_, deep = frontline(i, L, side); tot = sum(w for w, _ in parts); x = 0; order = parts if side == 'L' else parts[::-1]; out = []
    for n, (w, sp) in enumerate(order):
        sp = dict(sp); e, r, wall, roof, kind = sp.pop('e', 3.0), sp.pop('r', 3.1), sp.pop('wall', WHI), sp.pop('roof', RTL), sp.pop('kind', 'saddle'); d = min(sp.pop('D', D), max(deep, 5))
        a = (A[0] + (B_[0] - A[0]) * x / tot, A[1] + (B_[1] - A[1]) * x / tot); x += w; b = (A[0] + (B_[0] - A[0]) * x / tot, A[1] + (B_[1] - A[1]) * x / tot)
        if 'base' not in sp: sp['base'] = (.45, (.07, .07, .075))
        h = house(f'{name} {i} {n}', [a, b], [sp], D=d, e=e, r=r, wall=wall, roof=roof, kind=kind); h.pois = []; HOUSES.append(h); out.append(h)
    if deep > D + 2.5: rear(out[0], p, A, B_, min(D, deep), 2.7, (.36, .30, .22))
    return out

# window rows
def W1(xs, w=1.05, z0=.95, z1=2.35, nx=2, nz=2, **o): return (xs, w, z0, z1, nx, nz, P(**o)) if o else (xs, w, z0, z1, nx, nz)
def W2(xs, w=1.05, **o): return W1(xs, w, 3.65, 5.15, **o)
def door(x, c=WHI, w=1.0, z0=.25, h=2.15): return (x, z0, w, h, c)
def dorm(x, w=1.7, hh=1.45, k='flat', c=WHI, **o): return ([x], w, hh, k, c, P(**o))
def cornice(c=(.66, .66, .64), z=2.75): return (z, .2, c)
def cheek(c=DGY): return P(cheek=c, cap=c)

# ================================================================ SOEVEJ, west side (L), south to north
def soevej_west():
    # the two villas behind their gardens
    mk(492829477, SV, 'L', [(1, P(e=3.3, r=2.6, wall=LGY, roof=BLK, frame=DGY, win=[W1([.16, .40], 1.15, 1.0, 2.6), W1([.78], 1.9, 1.0, 2.6, nx=3)],
        gable=[(.76, 4.2, 3.1, 'tri', None, P(win=[(1.5, .25, 1.55, 3, 2)], trim=DGY))]))], 'Soevej villa')
    mk(492829476, SV, 'L', [(1, P(e=3.6, r=2.7, wall=PALE, roof=BLK, win=[W1([.17, .40], 1.1, 1.0, 2.75, s='sur'), W1([.78], 1.8, 1.0, 2.75, s='sur')],
        gable=[(.76, 4.0, 3.6, 'tri', None, P(trim=WHI, win=[(1.3, .4, 1.9, 2, 2)], ring=.3, rz=2.6))], quoin=(.5, 3.5, WHI), band=[(3.45, .18, WHI)]))], 'Soevej pale villa')
    mk(492829475, SV, 'L', [(5, P(wall=CRM, roof=RTL, win=[W1([.20, .50], 1.0)], door=[door(.80)], dorm=[dorm(.45, 1.9, 1.5, c=BRT, cheek=BRT)])),
        (7, P(e=5.6, r=1.0, kind='flat', wall=(.44, .42, .37), win=[W1([.62], 1.9, nx=3), W2([.62], 1.6, nx=2)], door=[door(.16)]))], 'Soevej')
    mk(492829474, SV, 'L', [(1, P(wall=PNK, roof=RTL, win=[W1([.19, .53], 1.05)], door=[door(.84)])),
        (1, P(wall=YEL, roof=BLK, door=[door(.12, DOORB)], win=[W1([.45, .80], 1.0, f=DOORB)], dorm=[dorm(.62, 2.0, 1.35, c=BRT, cheek=BRT)]))], 'Soevej')
    mk(492829498, SV, 'L', [(1, P(wall=GRY, roof=BLK, win=[W1([.34], 1.6, nx=3)], door=[door(.82)], dorm=[dorm(.38, 1.4, 1.35, c=(.50, .45, .24))])),
        (1, P(wall=CRM, roof=BLK, door=[door(.25)], win=[W1([.66], 1.1)]))], 'Soevej')
    mk(492829499, SV, 'L', [(1, P(wall=WHI, roof=RTL, frame=DGY, win=[W1([.52, .82], 1.0, f=WHI, s='sur', c=DGY)], door=[door(.18, WHI)], dorm=[dorm(.55, 1.7, 1.45, c=DGY, cheek=DGY)], band=[cornice(DGY)]))], 'Soevej')
    mk(492829493, SV, 'L', [(1, P(wall=B(.34, .31, .25), roof=BRT, win=[W1([.22, .52], 1.0)], door=[door(.83)], dorm=[dorm(.45, 1.1, 1.4)])),
        (1, P(wall=CRM, roof=BLK, door=[door(.18, DOORG)], win=[W1([.52, .82], 1.0)]))], 'Soevej')
    # the long block with the pale yellow pair, Odin Holm's gate, the cream house and the crimson house
    pair, gate, cream, crim = 11.0, 4.4, 6.0, 6.0
    h = mk(492829500, SV, 'L', [(pair, P(wall=(.74, .68, .46), roof=BRT, win=[W1([.12, .28, .70, .87], 1.0)], door=[door(.43, DOORB, .9), door(.55, DOORB, .9)], dorm=[dorm(.20, 1.7, 1.45, c=ROSE, cheek=ROSE)])),
        (gate, P(e=3.3, r=2.2, wall=(.74, .68, .46), roof=RTL, port=[(.06, .94, 2.65)], portc=(.35, .20, .09), base=(0, DGY),
            text=[(.5, 3.12, 4.0, .46, .16, 'ODIN HOLM', '#f2efe6', '#2a2a2b'), (.5, 2.82, 3.6, .22, .17, 'VVS BLIKKENSLAGER KLOAK', '#f2efe6', '#2a2a2b')])),
        (cream, P(wall=CRM, roof=RTL, door=[door(.14, (.08, .12, .16))], win=[W1([.45, .80], 1.0)], dorm=[dorm(.55, 2.2, 1.45, c=LGY)])),
        (crim, P(e=5.8, r=2.4, wall=(.36, .045, .05), roof=BRT, band=[(2.85, .6, (.70, .68, .64), .06)], win=[W1([.25, .75], 1.5), W2([.25, .75], 1.5)]))], 'Soevej', D=8)
    mk(492829501, SV, 'L', [(1, P(wall=(.66, .66, .63), roof=RTL, e=3.4, r=3.4, win=[W1([.08, .21, .34, .49, .63, .84], 1.0, 1.0, 2.55)], band=[cornice(WHI, 3.15)],
        dorm=[dorm(.14, 1.5, 1.5, 'tri', (.22, .24, .25), cheek=(.22, .24, .25)), dorm(.50, 3.4, 1.7, 'tri', (.22, .24, .25), cheek=(.22, .24, .25), nx=4), dorm(.86, 1.5, 1.5, 'tri', (.22, .24, .25), cheek=(.22, .24, .25))]))], 'Soevej')
    # La Palma: a brick gable house with the pizzeria in the ground floor, then the brick house with a dark ground floor
    h = mk(492829502, SV, 'L', [(8.6, P(e=6.0, r=3.0, wall=RED, roof=BRT, gf=(3.1, (.28, .31, .34)), win=[W2([.18, .82], .7), W2([.50], 1.7, nx=3)],
            gable=[(.5, 8.2, 2.6, 'tri', None, P(ring=.28, rz=1.2, rc=DGY))],
            shop=[(.20, .66, *G.T('restaurant', 'La Palma', fr=(.45, .03, .02), base=.35, top=2.45, door=.1, fas=(.55, .03, .02), fg='#111111', tw=2.8, pane=1.4))])),
        (8.2, P(e=6.0, r=1.2, wall=RED, roof=BRT, gf=(3.2, (.085, .088, .095)), win=[W2([.18, .50, .82], 1.15), W1([.18, .52], 1.15)], door=[door(.82)]))], 'Soevej La Palma', D=9)
    hp = h[0]; hp.pois = [('La Palma', 'mad', 'restaurant', hp.parts[0].centroid.coords[0])]
    c_ = hp.parts[0].centroid; CLAIMED.add(('La Palma', round(c_.x), round(c_.y)))
    mk(492829503, SV, 'L', [(1, P(wall=PALE, roof=RTL, win=[W1([.22, .50, .78], 1.05)], band=[cornice()]))], 'Soevej')
    mk(492829504, SV, 'L', [(1, P(wall=WHI, roof=RTL, win=[W1([.17, .40], 1.0)], door=[door(.82)], dorm=[dorm(.34, 2.0, 1.45)])),
        (1, P(wall=(.66, .36, .34), roof=RTL, win=[W1([.14, .38, .62, .86], .95)]))], 'Soevej')
    mk(492829505, SV, 'L', [(1, P(e=3.6, r=3.4, wall=RED, roof=RTL, base=(.55, (.16, .15, .14)), win=[W1([.07, .19, .31, .43, .56, .69, .81, .93], 1.1, 1.35, 3.0, s='seg', c=DRED[:3])],
        band=[(1.15, .09, (.42, .07, .045)), (2.45, .09, (.42, .07, .045)), (3.35, .25, (.30, .09, .06))], dorm=[dorm(.38, 1.6, 1.6, 'tri', WHI, cheek=WHI), dorm(.62, 1.5, 1.6, 'tri', DGY)]))], 'Soevej brick house', D=9)
    mk(492829506, SV, 'L', [(1, P(wall=WHI, roof=BLK, win=[W1([.25, .72], 1.5, nx=3)])),
        (1, P(wall=(.085, .095, .11), roof=BLK, win=[W1([.20], 1.5, nx=3), W1([.55, .84], 1.05)], dorm=[dorm(.34, 1.6, 1.4, c=DGY, cheek=DGY)], base=(.95, (.50, .49, .46))))], 'Soevej')
    mk(492829507, SV, 'L', [(1, P(wall=(.72, .69, .56), roof=BLK, win=[W1([.20, .50], 1.0)], door=[door(.82, (.16, .17, .2))])),
        (1, P(wall=WHI, roof=BLK, door=[door(.16)], win=[W1([.48, .80], 1.0)]))], 'Soevej')
    mk(492829508, SV, 'L', [(1, P(wall=GRY, roof=RTL, win=[W1([.20, .48], 1.0)], door=[door(.82)])),
        (1, P(wall=OCH, roof=BLK, door=[door(.20)], win=[W1([.52, .82], 1.0)]))], 'Soevej')
    mk(492829509, SV, 'L', [(1, P(wall=DGY, roof=BLK, win=[W1([.20, .52], 1.0)], door=[door(.82)])),
        (1, P(wall=(.45, .44, .42), roof=RTL, win=[W1([.18, .45], 1.0)], door=[door(.80)], dorm=[dorm(.45, 1.8, 1.4, c=DGY, cheek=DGY)]))], 'Soevej')
    mk(492829510, SV, 'L', [(1, P(wall=(.50, .49, .45), roof=RTL, door=[door(.17, DOORB)], win=[W1([.52, .84], 1.05)], dorm=[dorm(.55, 1.6, 1.4, c=LGY)], band=[cornice((.60, .60, .57))])),
        (1, P(wall=B(.31, .075, .05), roof=RTL, win=[W1([.18, .50], 1.05)], door=[door(.80)], dorm=[dorm(.48, 1.6, 1.4, c=LGY)]))], 'Soevej')
    # the old brick workshop with arched windows and creeper, behind a clipped hedge
    for n, h in enumerate(mk(614428543, SV, 'L', [(1, P(e=4.6, r=1.3, wall=RED, roof=DGY, win=[W1([.12, .30, .50, .70, .88], 1.3, 1.6, 3.4, s='arch', c=DRED[:3])], area=[(.0, .16, .5, 3.9, (.045, .085, .025))]))], 'Soevej workshop', D=10)): pass
    # the houses at Frederiksgade: gables towards Soevej
    gable_house(614430867, SV, 'L', YBR, RTL, 3.2, 3.6, [(1.0, .25, 1.5, 2, 2)])
    gable_house(614430166, SV, 'L', (.50, .50, .47), BLK, 3.2, 3.6, [(1.0, .25, 1.5, 2, 2)])
    mk(614431340, SV, 'L', [(1, P(e=4.6, r=2.4, wall=(.70, .50, .14), roof=BLK, win=[W1([.22, .42], 1.0, 1.1, 2.5), W1([.72], 1.8, nx=3)], door=[door(.56, DOORB)],
        gable=[(.28, 5.6, 3.1, 'tri', None, P(trim=WHI, win=[(1.0, -1.4, .0, 2, 2)]))]))], 'Soevej yellow villa', D=9)
    # north of Vesterskovvej
    mk(614430128, SV, 'L', [(1, P(wall=RED, roof=BLK, win=[W1([.18, .45, .72], 1.05, s='sur')], door=[door(.90)]))], 'Soevej', D=9)
    mk(614430163, SV, 'L', [(1, P(wall=B(.34, .10, .07), roof=BLK, win=[W1([.22, .50, .78], 1.05, s='sur')]))], 'Soevej', D=9)
    gv = lambda wall, x: P(e=3.3, r=3.2, wall=wall, roof=RTL, door=[door(x, WHI)], gable=[(.5 + (.12 if x < .5 else -.12), 3.6, 3.0, 'tri', None, P(trim=WHI, win=[(1.3, .15, 1.55, 3, 2)]))], band=[cornice(WHI, 3.0)])
    mk(614428989, SV, 'L', [(1, dict(gv((.66, .68, .68), .15), win=[W1([.50, .80], 1.05, s='sur')])), (1, dict(gv(B(.36, .085, .06), .85), win=[W1([.20, .52], 1.05, s='sur')]))], 'Soevej gable pair', D=9)
    mk(614429216, SV, 'L', [(1, dict(gv(B(.38, .08, .055), .12), win=[W1([.50, .80], 1.05, s='sur')])), (1, dict(gv((.40, .41, .40), .88), win=[W1([.18, .48], 1.05, s='sur')]))], 'Soevej gable pair', D=9)
    mk(1184388163, SV, 'L', [(1, P(e=2.7, r=2.1, wall=B(.24, .215, .175), roof=BLK, frame=LGY, win=[W1([.27, .36, .50, .59, .78, .87], 1.0, 1.0, 1.75, nz=1), W1([.08], .5, 1.0, 1.75, nz=1)], door=[door(.17, WHI, .9, .05), door(.96, WHI, .9, .05)]))], 'Soevej new row', D=9)

def gable_house(i, L, side, wall, roof, e, r, gwin, D=None):
    """a house that turns its gable to the road"""
    SKIP.add(i); p, A, B_, deep = frontline(i, L, side)
    h = villa(f'gavlhus {i}', A, B_, min(D or deep, deep), e=e, r=r, wall=wall, roof=roof, axis='t', hip=(0, 0)); h.pois = []; HOUSES.append(h)
    f = h.face(A, B_)
    for x in (.33, .67):
        f.window(f.L * x, e + .15, e + 1.45, 1.0, 2, 2, WHITE)
    for x in (.25, .72): f.window(f.L * x, .95, 2.35, 1.0, 2, 2, WHITE)
    return h

# ================================================================ SOEVEJ, east side (R), south to north
def soevej_east():
    gable_house(614431373, SV, 'R', B(.30, .22, .14), BLK, 3.6, 3.4, [], D=9)
    mk(614431199, SV, 'R', [(1, P(wall=OCH, roof=BLK, door=[door(.14)], win=[W1([.45, .82], 1.0, s='sur', c=WHI)])),                       # north half: orange (seen to the right)
        (1, P(wall=(.62, .50, .42), roof=BLK, win=[W1([.22, .56], 1.05, s='sur', c=WHI)], door=[door(.85)]))][::-1], 'Soevej nr 8', D=7)
    mk(492829478, SV, 'R', [(1, P(e=5.0, r=1.6, wall=(.62, .37, .08), roof=RTL, door=[door(.47, WHI)], win=[(([.56]), 1.0, 3.3, 4.6, 2, 2)]))], 'Soevej yellow', D=7)
    mk(492829481, SV, 'R', [(1, P(wall=LGY, roof=RTL, door=[door(.16, DOORBL)], win=[W1([.45, .72], 1.0)]))], 'Soevej grey', D=7)
    mk(492829482, SV, 'R', [(1, P(wall=WHI, roof=BLK, door=[door(.10)], win=[W1([.34, .72], 1.05)], dorm=[dorm(.45, 1.5, 1.45, c=LGY)])),
        (1, P(wall=WHI, roof=BLK, win=[W1([.25, .60], 1.05)], door=[door(.90)], dorm=[dorm(.45, 2.6, 1.45, c=BRT, cheek=BRT, nx=2)]))], 'Soevej white pair', D=9)
    mk(492829484, SV, 'R', [(1, P(e=3.4, r=3.0, wall=B(.55, .36, .14), roof=RTL, base=(.45, DGY), win=[W1([.06, .17, .31, .42, .58, .70, .84, .95], 1.0, 1.1, 2.75, s='seg', c=(.62, .46, .22))],
        band=[(3.05, .3, (.62, .52, .36))], dorm=[dorm(.24, 1.7, 1.6, c=LGY), dorm(.76, 1.7, 1.6, c=LGY)]))], 'Soevej nr 24', D=9)
    mk(492829483, SV, 'R', [(1, P(wall=(.66, .60, .52), roof=RTL, win=[W1([.62], 1.05, s='sur', c=WHI)], door=[door(.25)], dorm=[dorm(.55, 1.5, 1.5, c=LGY)]))], 'Soevej nr 26', D=8)
    # the brick flats with basement windows and the brick garage with a plank gate
    mk(492829497, SV, 'R', [(4.5, P(e=2.8, r=.2, kind='flat', wall=RED, door=[(.5, .05, 2.4, 2.25, (.20, .11, .04))], base=(.1, DGY))),
        (13.5, P(e=6.3, r=3.3, wall=RED, roof=BRT, base=(.0, DGY), win=[W1([.16, .38, .62], 1.35, 1.45, 3.0), W1([.16, .38, .62, .90], 1.35, 4.1, 5.65), W1([.38, .62], 1.1, .15, .65, nz=1)], door=[door(.90, WHI, 1.1, .55)],
            band=[(5.95, .28, (.30, .10, .065))], dorm=[dorm(.3, 1.8, 1.5, c=LGY), dorm(.7, 1.8, 1.5, c=LGY)]))], 'Soevej brick flats', D=9)
    mansard = dict(e=3.6, r=3.3, kind='mansard', wall=RED, roof=(.30, .085, .045))
    mk(492829496, SV, 'R', [(1, P(e=6.2, r=3.0, wall=RED, roof=BRT, base=(.8, GREY), win=[W1([.25, .75], 1.3, 1.3, 2.9), W1([.25, .75], 1.3, 4.0, 5.5)], band=[(5.85, .25, (.30, .10, .065))]))], 'Soevej nr 32', D=9)
    mk(492829495, SV, 'R', [(1, P(e=4.2, r=3.0, wall=BLU, roof=BRT, base=(1.1, WHI), win=[W1([.30, .76], 1.15, 2.05, 3.35), W1([.76], 1.1, .25, .75, nz=1)]))], 'Soevej blue house', D=8)
    mk(492829494, SV, 'R', [(1, P(**mansard, win=[W1([.30, .58], 1.0, 1.15, 2.75)], door=[door(.83, DOORR, 1.0, .35)], dorm=[dorm(.45, 1.3, 1.6, c=LGY, t=.3)]))], 'Soevej nr 37', D=9)
    for i, z in ((614430163, 0),): pass
    mk(492829485, SV, 'R', [(7.0, P(wall=WHI, roof=BLK, frame=DGY, win=[W1([.25, .55], 1.0, f=DGY)], door=[door(.82, BLACK)], band=[cornice(DGY)])),      # south part (seen to the right)
        (12.0, P(e=3.3, r=2.9, wall=(.33, .36, .37), roof=BLK, win=[W1([.07, .24, .42, .62, .85], 1.0, 1.05, 2.6)], gable=[(.42, 4.6, 3.4, 'tri', None, P(trim=WHI, win=[(1.7, .25, 1.75, 3, 2)]))], band=[cornice(WHI, 2.95)]))], 'Soevej nr 40', D=9)
    mk(492829486, SV, 'R', [(1, P(wall=WHI, roof=BLK, win=[W1([.15, .38, .62, .85], 1.0)])),
        (1, P(wall=(.70, .70, .66), roof=RTL, win=[W1([.18, .42], 1.0)], door=[door(.75, (.10, .16, .22))], dorm=[dorm(.30, 1.1, 1.35, c=DGY, cheek=DGY), dorm(.66, 1.1, 1.35, c=DGY, cheek=DGY)]))], 'Soevej nr 44', D=8)
    mk(492829487, SV, 'R', [(8.4, P(wall=(.74, .66, .42), roof=RTL, win=[W1([.14, .37, .63, .86], 1.0, 1.05, 2.55, s='seg', c=DGY)], dorm=[dorm(.5, 2.4, 1.6, c=LGY)], band=[cornice(DGY, 2.8)])),      # south
        (8.0, P(e=3.6, r=2.6, wall=(.68, .67, .62), roof=BLK, frame=DGY, win=[W1([.16, .40, .64, .86], 1.0, f=WHI, s='sur', c=DGY)], gable=[(.50, 5.2, 3.3, 'tri', None, P(trim=DGY, win=[(1.0, .25, 1.85, 2, 2)]))], area=[(.22, .78, 2.75, 3.15, DGY)]))], 'Soevej nr 59', D=8)
    mk(492829488, SV, 'R', [(1, P(wall=(.62, .62, .64), roof=BLK, win=[W1([.10, .30, .50, .70, .90], 1.0, 1.05, 2.55, s='seg', c=WHI)]))], 'Soevej nr 52', D=8)
    mk(492829489, SV, 'R', [(1, P(wall=(.66, .34, .30), roof=RTL, door=[door(.18)], win=[W1([.52, .82], 1.05)], band=[cornice()])),                        # south: pink
        (1, P(wall=GRY, roof=RTL, win=[W1([.22, .52], 1.05)], door=[door(.82)], dorm=[dorm(.42, 1.4, 1.4, c=DGY, cheek=DGY)], band=[cornice()]))], 'Soevej nr 54', D=8)
    mk(492829490, SV, 'R', [(1, P(wall=OCH, roof=BLK, win=[W1([.62], 2.2, nx=4)], door=[door(.20)])),
        (1, P(wall=OCH, roof=BLK, win=[W1([.17, .45], 1.05)], door=[door(.78)]))], 'Soevej nr 58', D=8)
    mk(492829491, SV, 'R', [(5.5, P(wall=(.60, .61, .59), roof=RTL, door=[door(.20, DOORG)], win=[W1([.55, .85], 1.1)], dorm=[dorm(.45, 1.7, 1.5, c=DGY, cheek=DGY)], band=[cornice((.60, .60, .58))])),
        (7.8, P(e=6.0, r=2.8, wall=(.66, .36, .04), roof=RTL, door=[door(.82)], win=[W1([.22, .50], 1.15, 1.05, 2.55), W2([.22, .50, .80], 1.1)], band=[(3.05, .22, WHI), (5.7, .22, WHI)]))], 'Soevej nr 64', D=8)
    mk(492829492, SV, 'R', [(1, P(e=3.3, wall=(.52, .57, .62), roof=RTL, base=(.55, (.22, .17, .13)), win=[W1([.12, .36], 1.05, 1.15, 2.7), W1([.84], 1.05, 1.15, 2.7)], door=[door(.62, WHI, 1.05, .45)],
        dorm=[dorm(.35, 1.9, 1.5, c=LGY), dorm(.80, 1.6, 1.5, c=LGY)], band=[cornice(WHI, 3.05)]))], 'Soevej nr 68', D=9)
    yq = P(e=3.4, r=3.1, wall=(.72, .52, .18), roof=BLK, win=[W1([.09, .25, .41, .58, .74, .91], 1.0, 1.15, 2.85, s='sur', c=WHI)], band=[cornice(WHI, 3.1)], dorm=[dorm(.30, 1.6, 1.55, c=BRT, cheek=BRT), dorm(.70, 1.8, 1.55, c=WHI)])
    mk(492829470, SV, 'R', [(1, yq)], 'Soevej nr 72', D=9)
    mk(492829472, SV, 'R', [(1, P(wall=WHI, roof=RTL, door=[door(.24, DOORBL)], win=[W1([.68], 1.8, nx=3, f=WHI, s='sur', c=BLACK)], dorm=[dorm(.55, 1.8, 1.5, c=DGY, cheek=DGY)]))], 'Soevej nr 76', D=8)
    mk(492829469, SV, 'R', [(1, P(wall=B(.62, .44, .16), roof=RTL, win=[W1([.34], 1.8, nx=4)], door=[door(.79)], dorm=[dorm(.45, 2.2, 1.55, c=DGY, cheek=DGY, nx=3)], band=[cornice((.56, .40, .16))]))], 'Soevej nr 78', D=8)
    mk(492829471, SV, 'R', [(9.5, P(e=5.6, r=2.0, wall=(.085, .10, .13), roof=DGY, win=[W2([.09, .30, .55, .77, .94], 1.1, nx=1), W1([.22], 1.2, nx=2)])),                  # south: blue-grey
        (15.5, P(e=5.9, r=2.8, wall=YBR, roof=RTL, base=(.5, DGY), win=[W1([.10, .24, .52, .66, .88], 1.05, 1.1, 2.75, s='seg', c=DRED[:3]), W2([.10, .24, .38, .52, .66, .88], 1.05, s='seg', c=DRED[:3])], door=[door(.38, WHI, 1.2)],
            band=[(3.15, .14, (.34, .10, .06)), (3.42, .09, (.34, .10, .06)), (5.55, .3, (.30, .09, .055))]))], 'Soevej nr 84', D=9)
    mk(614429783, SV, 'R', [(1, P(e=5.7, r=2.9, wall=B(.66, .45, .13), roof=RTL, win=[W1([.22, .50], 1.05, s='sur'), W2([.22, .50, .80], 1.05)], door=[door(.82)], band=[(3.2, .25, (.60, .44, .18))]))], 'Soevej nr 92', D=9)
    mk(614427930, SV, 'R', [(1, P(wall=B(.66, .45, .13), roof=BLK, win=[W1([.20, .48], 1.05)], door=[door(.80)], dorm=[dorm(.45, 1.9, 1.5, c=(.20, .13, .07), cheek=(.20, .13, .07))]))], 'Soevej nr 94', D=8)
    # the two-storey yellow brick flats set back behind grass, gables to the road
    for i in (338938646, 338938648, 338938651, 338938652):
        flats(i)

def flats(i):
    SKIP.add(i); p, A, B_, deep = frontline(i, SV, 'R')
    h = villa(f'flats {i}', A, B_, deep, e=5.5, r=1.9, wall=B(.56, .40, .17), roof=(.06, .06, .065), axis='t', hip=(0, 0), ov=.6); h.pois = []; HOUSES.append(h)
    f = h.face(A, B_)
    for z in (1.1, 3.9): f.window(f.L * .68, z, z + .75, 1.7, 3, 1, WHITE)
    q = h.face(B_, h.foot.exterior.coords[2]); r = h.face(h.foot.exterior.coords[3], A)
    for w in (q, r):
        for k in range(int(w.L // 3.2)):
            s = (k + .5) * w.L / int(w.L // 3.2)
            for z in (1.0, 3.8): w.window(s, z, z + 1.3, 1.3, 2, 1, WHITE)
    for w in (q, r):                                   # steel balconies on the long sides
        a = w.L * .3; w.box(a, a + 3.2, 2.72, 2.86, (.45, .46, .47), 1.3, 0); railing(h, w.p(a, 0, 1.3)[:2], w.p(a + 3.2, 0, 1.3)[:2], 2.86, 3.85, (.30, .31, .32), .14)

# ================================================================ VINKELVEJ
def vinkelvej():
    # no 5: white semi-detached house with a red tiled mansard, picket fence, carport to the west, black shed to the east
    h = mk(614430500, VK, 'L', [(1, P(e=2.7, r=3.2, kind='mansard', wall=(.72, .72, .69), roof=(.36, .09, .045), base=(.35, GREY),
        win=[W1([.29, .66], 1.3, .9, 2.3, nx=3)], door=[door(.11, WHI, .85, .2, 1.9), door(.89, WHI, .85, .2, 1.9)],
        dorm=[dorm(.30, 1.55, 1.7, c=LGY, t=.3), dorm(.67, 1.55, 1.7, c=LGY, t=.3)]))], 'Vinkelvej 5', D=9)[0]
    picket(h, VK, 614430500, 3.0)
    # no 11: yellow brick house with a dark roof and a flat annex, the monkey puzzle tree
    h = mk(614429928, VK, 'L', [(7.5, P(e=2.5, r=.15, kind='flat', wall=(.055, .060, .050), door=[door(.72, DOORBL, 1.1, .1, 2.1)], win=[W1([.88], .8, 1.3, 1.9, nz=1)], base=(0, DGY))),
        (10.5, P(e=3.1, r=3.0, wall=B(.42, .34, .17), roof=BLK, frame=(.20, .27, .24), win=[W1([.20, .58, .83], 1.25, 1.0, 2.55, s='sur', c=(.20, .27, .24))]))], 'Vinkelvej 11', D=8)
    araucaria(h[0], VK, 614429928)
    # no 13: red brick with a gabled centre
    mk(614429581, VK, 'L', [(1, P(e=3.6, r=2.7, wall=RED, roof=BLK, base=(.85, (.45, .44, .40)), win=[W1([.22, .50, .80], .95, 1.45, 3.05, s='sur', c=WHI), W1([.45, .75], .7, .25, .65, nz=1)],
        gable=[(.48, 4.0, 3.0, 'tri', None, P(trim=WHI, win=[(1.5, .2, 1.65, 3, 2)]))]))], 'Vinkelvej 13', D=9)
    # nos 15 and 17: semi-detached, the west half blue-grey, the east half cream
    h = mk(614429871, VK, 'L', [(1, P(wall=(.070, .095, .115), roof=BLK, win=[W1([.22, .52], 1.0, 1.0, 2.55)], door=[door(.83)], dorm=[dorm(.45, 1.8, 1.45, c=DGY, cheek=DGY)])),
        (1, P(wall=(.72, .62, .34), roof=BLK, door=[door(.14)], win=[W1([.62], 1.9, nx=3)], dorm=[dorm(.55, 1.6, 1.45, c=DGY, cheek=DGY)]))], 'Vinkelvej 15-17', D=8)
    picket(h[0], VK, 614429871, 2.2, (.22, .24, .25))
    # no 1: the old two-storey brick house set back, with a white annex and a sign board
    mk(614430653, VK, 'L', [(2.2, P(e=5.4, r=1.6, wall=B(.31, .22, .12), roof=DGY, win=[W2([.45, .80], 1.0), W1([.22, .50, .78], .9, 1.0, 2.3, s='arch', c=DGY)], area=[(.03, .27, 3.9, 4.9, (.70, .70, .68))])),
        (1, P(e=2.8, r=.15, kind='flat', wall=WHI, door=[(.45, .05, 2.2, 2.2, (.08, .085, .09))]))], 'Vinkelvej 1', D=10)
    # the kindergarten: one storey in yellow brick under dark roofs, black wooden shed, playground behind a fence
    from villaer import villa as vv
    n = len(G.huse.__dict__) * 0
    vv(338938624, B(.56, .42, .20), (.06, .062, .068), 'hip', e=3.0, r=1.5, sp=4.0)
    SKIP.add(338938624)
    for i in (614429571, 338938640):
        SKIP.add(i); h = Bygning(f'skur {i}'); h.krop(osm(i), 2.5, (.040, .045, .060), (), top=(.07, .07, .075), cap=(.05, .05, .055)); h.slut(); HOUSES.append(h)
    h = HOUSES[-1]
    fence(h, VK, 20, 46, -1); fence(h, VK, 68, 97, -1)

def picket(h, L, i, d, c=WHITE):
    p, A, B_, _ = frontline(i, L, 'L'); f = h.face(A, B_)
    for a, b in ((.0, .40), (.56, 1.0)):
        railing(h, f.p(f.L * a, 0, d)[:2], f.p(f.L * b, 0, d)[:2], 0, .9, c, .17)

def fence(h, L, s0, s1, side):
    """wire fence with a low beech hedge along the road, side -1 = right of the line"""
    def at(s):
        a, b = L.interpolate(s - 1), L.interpolate(s + 1); l = a.distance(b); q = L.interpolate(s); return (q.x - (b.y - a.y) / l * 5.6 * side, q.y + (b.x - a.x) / l * 5.6 * side)
    n = max(1, int((s1 - s0) / 7))
    for k in range(n):
        a, b = at(s0 + (s1 - s0) * k / n), at(s0 + (s1 - s0) * (k + 1) / n)
        haek(h, a, b, .5, .8, 40 + k, (.16, .10, .02), 9); railing(h, a, b, 0, 1.35, (.10, .11, .12), 1.9)

def araucaria(h, L, i):
    p, A, B_, _ = frontline(i, L, 'L'); f = h.face(A, B_); x, y, _ = f.p(f.L * .30, 0, 2.6)
    h.block([(x - .14, y - .14), (x + .14, y - .14), (x + .14, y + .14), (x - .14, y + .14)], 0, 4.6, (.08, .05, .03))
    for k in range(9):
        z = 1.3 + k * .62; r = 2.0 * (1 - k / 10.5)
        for j in range(9):
            a = j * 2 * math.pi / 9 + k * .35; q = (x + r * math.cos(a), y + r * math.sin(a)); s = (x + .2 * math.cos(a + 1.5), y + .2 * math.sin(a + 1.5)); t = (x + .2 * math.cos(a - 1.5), y + .2 * math.sin(a - 1.5))
            for quad in ([(*s, z), (*t, z), (*q, z + .25), (*q, z + .25)], [(*t, z), (*s, z), (*q, z + .25), (*q, z + .25)]): h.quad(quad, (.030, .075, .025))

# ================================================================ GROENNEGAARDSVEJ (the southern end with the filling stations and REMA 1000 is in tankstation.py)
def groennegaard():
    def hall(i, wall, e, roof, r=1.4, rib=None, name='hal'):
        SKIP.add(i); h = Bygning(f'{name} {i}'); p = osm(i)
        if p.geom_type != 'Polygon': p = max(geoms(p), key=lambda g: g.area)
        h.krop(p, e, wall, (), top=roof, cap=(.12, .125, .13))
        if rib:
            cs = list(shapely.geometry.polygon.orient(p.simplify(.3)).exterior.coords)
            for a, b in zip(cs, cs[1:]):
                f = h.face(a, b); s = .4
                while s < f.L - .1: f.rect(s, s + .07, .25, e - .2, rib, .02); s += .55
        h.slut(); HOUSES.append(h); return h
    hall(966375644, (.33, .35, .36), 6.2, (.20, .21, .22), rib=(.24, .26, .27))          # the grey corrugated hall east of Vinkelvej
    hall(614430633, (.20, .22, .23), 6.0, (.07, .07, .075), rib=(.15, .17, .18))
    hall(614428031, (.24, .33, .25), 6.4, (.09, .12, .10), rib=(.17, .25, .19))          # the long green halls by Industrivej
    hall(1446007011 if False else 614428448, (.45, .45, .43), 4.0, (.10, .10, .11))
    # the low brick house with a hipped roof and a band of windows
    from villaer import villa as vv
    vv(614428998 if False else 338938638, B(.36, .25, .12), (.10, .055, .045), 'hip', e=2.7, r=1.9, sp=2.0)
    SKIP.add(338938638)
    # the new flats under construction east of the old halls (October 2025): bare concrete, open window holes, building fence
    h = Bygning('byggeri'); HOUSES.append(h)
    CON, HOLE = (.45, .45, .43), (.035, .033, .030)
    R = [(1128, 72), (1146, 66), (1140, 50), (1122, 56)]
    for k in range(4):
        f = h.face(R[k], R[(k + 1) % 4]); f.rect(0, f.L, 0, 9.6, CON)
        for z in (.4, 3.6, 6.8):
            for s in range(int(f.L // 3.2)): x = (s + .5) * f.L / int(f.L // 3.2); f.rect(x - .7, x + .7, z, z + 2.0, HOLE, .03)
        for z in (3.1, 6.3, 9.4): f.box(0, f.L, z, z + .2, (.55, .55, .52), .12, 0)
        if k % 2: f.poly([(0, 9.6), (f.L, 9.6), (f.L / 2, 12.2)], CON)
    h.parts = [Polygon(R)]; h.foot = h.clear = h.parts[0]
    site = [(1112, 88), (1126, 93), (1148, 86), (1168, 78), (1186, 71)]
    for a, b in zip(site, site[1:]): railing(h, a, b, .1, 2.0, (.45, .47, .50), .25)

soevej_west(); soevej_east(); vinkelvej(); groennegaard()
