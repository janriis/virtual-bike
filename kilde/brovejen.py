# Brovejen along the railway, from Fejoegade to Hoejbrogade and on to the station: two narrow one-way carriageways with a grass strip and tall twin lamps between them,
# grass verges, grey cycle paths, the pale noise barrier and the hedge towards the tracks, and the crash barrier by the trees south of Loeyesgade.
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and lines from OpenStreetMap.
# Measured: widths, lamp spacing and height, the distance to the barrier.  Guessed: where the barrier begins and ends, and the exact gaps in the hedge.
import math
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union, linemerge
import gadehuse as G
from gadehuse import haek

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
W2 = 3.3                                                                          # half the width of a carriageway
def vej(*ids, vend=False):
    P = []
    for i in ids: L = list(G._way(i)); L = L[::-1] if vend else L; P += L if not P else L[1:]
    return LineString(P)
OST = vej(685540624, 220169364); VEST = LineString(list(vej(320401561, 685540625).coords)[::-1])       # both run from Fejoegade towards the station
STI_O, STI_V = LineString(G._way(39463989)), LineString(G._way(465426213))
KLASSE = {685540624: 14, 685540625: 14, 220169364: 14, 320401561: 14, 39463989: 15, 465426213: 15, 1224723034: 15, 465426211: 15, 497281923: 15}
ZONE = [box(150, -757, 520, -344), box(480, -316, 620, -246)]                     # clear of the junctions at Fejoegade, Hoejbrogade and the station
def dele(g, z): g = g.intersection(z); return [p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'LineString' and p.length > 2]
STRIBER = []                                                                      # (1 white line / 3 kerb, points, 0), drawn like the marks in cykel.py
for z in ZONE:
    for ln, ind in ((OST, 1), (VEST, -1)):
        for o in (W2 - .32, .32 - W2): STRIBER += [(1, list(p.simplify(.1).coords), 0) for p in dele(ln.offset_curve(o), z)]
        for o in (W2 + .06, -W2 - .06): STRIBER += [(3, list(p.simplify(.1).coords), 0) for p in dele(ln.offset_curve(o), z)]
MIDT = Polygon(list(VEST.coords) + list(OST.coords)[::-1]).buffer(0).difference(unary_union([OST, VEST]).buffer(W2 + .1)).intersection(unary_union(ZONE))
def rabat(vejen, sti): return vejen.buffer(6.6).intersection(sti.buffer(6)).difference(vejen.buffer(W2 + .1)).difference(sti.buffer(1.1)).intersection(ZONE[0])
GRAES = [MIDT, rabat(OST, STI_O), rabat(VEST, STI_V).difference(box(320, -556, 352, -530))]
LAWNS = [p for g in GRAES for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' and p.area > 2]

# ---- the twin lamps on the grass strip, 33 m apart
S0 = OST.project(Point(365.4, -524.2)); ST = (.30, .315, .325); STD = (.17, .18, .185)
def lampe(n, x, y, tx, ty):
    h = ny('Brovejen, lampe %d' % n); m = 8; ring = lambda cx, cy, r: [(cx + r * math.cos(-2 * math.pi * i / m), cy + r * math.sin(-2 * math.pi * i / m)) for i in range(m)]
    h.block(ring(x, y, .10), 0, 1.2, ST, ST); h.block(ring(x, y, .06), 1.2, 9.25, ST, ST)
    for s in (-1, 1):
        cx, cy = x + s * ty * .78, y - s * tx * .78; a, b = (x, y), (cx, cy); f = h.face(a, b); f.box(0, f.L, 9.12, 9.19, ST, .035, -.035)
        for r0, r1, z0, z1 in ((.33, .30, 8.98, 9.08), (.30, .16, 9.08, 9.22)):
            A, B_ = ring(cx, cy, r0), ring(cx, cy, r1); [h.quad([(*A[(i + 1) % m], z0), (*A[i], z0), (*B_[i], z1), (*B_[(i + 1) % m], z1)], STD) for i in range(m)]
        T = ring(cx, cy, .16); h.quad([(*T[i], 9.22) for i in (6, 4, 2, 0)], STD); U = ring(cx, cy, .33); [h.quad([(cx, cy, 8.98), (*U[i], 8.98), (*U[(i + 1) % m], 8.98), (*U[(i + 2) % m], 8.98)], (.75, .74, .68)) for i in range(0, m, 2)]
    h.parts = [Point(x, y).buffer(.12)]; slut(h)
n = 0
for k in range(-12, 13):
    p = OST.interpolate(S0 + 33 * k); q = VEST.interpolate(VEST.project(p)); m = Point((p.x + q.x) / 2, (p.y + q.y) / 2)
    if not (0 < S0 + 33 * k < OST.length) or not MIDT.buffer(.1).contains(m): continue
    u = OST.interpolate(S0 + 33 * k + 1); L = math.dist((p.x, p.y), (u.x, u.y)); n += 1; lampe(n, m.x, m.y, (u.x - p.x) / L, (u.y - p.y) / L)

# ---- the noise barrier: pale ribbed steel, and the hedge in front of it
def stykker(ln, l):
    k = max(1, round(ln.length / l)); return [(ln.interpolate(i * ln.length / k).coords[0], ln.interpolate((i + 1) * ln.length / k).coords[0]) for i in range(k)]
BROEN = LineString([(415.2, -413.7), (452.5, -455.1)]).buffer(7.5)                   # Oesterbrogade's bridge: the collision grid has no height, so nothing solid on the ground below it
LYS, MRK = (.46, .49, .51), (.33, .36, .385)
AFST = ((0, 8.0), (40, 10.5), (80, 10.9), (440, 10.9), (475, 9.6), (500, 8.6), (540, 7.7), (600, 7.2))                # the tracks come closer at both ends
def skaerm(s):
    o = next(y0 + (y1 - y0) * (s - x0) / (x1 - x0) for (x0, y0), (x1, y1) in zip(AFST, AFST[1:]) if s <= x1); a, b = OST.interpolate(s), OST.interpolate(s + .5); L = math.dist((a.x, a.y), (b.x, b.y)); return (a.x + (b.y - a.y) / L * o, a.y - (b.x - a.x) / L * o)
for i, p in enumerate(dele(LineString([skaerm(s) for s in range(20, 598, 6)]), box(150, -735, 520, -352))):
    for j, (a, b) in enumerate(stykker(p, 24)):
        h = ny('Brovejen, støjskærmen %d' % (j + 1)); L = math.dist(a, b)
        for u, v in ((a, b), (b, a)):
            f = h.face(u, v); f.rect(0, L, 0, 2.15, LYS, .05); [f.box(0, L, z, z + .09, MRK, .085, .05) for z in (.35, .8, 1.25, 1.7)]; [f.box(s * L / 6 - .05, s * L / 6 + .05, 0, 2.2, MRK, .10, .05) for s in range(7)]
        f.box(0, L, 2.13, 2.2, LYS, .08, -.08)
        g = LineString([a, b]).difference(BROEN); g = max(getattr(g, 'geoms', [g]), key=lambda l: l.length); h.parts = [g.buffer(.1)]; slut(h)
HK = [(.062, .068, .022), (.085, .062, .026), (.050, .062, .020), (.095, .070, .030)]
for i, p in enumerate(dele(OST.offset_curve(-9.0), box(150, -640, 520, -455))):
    for j, (a, b) in enumerate(stykker(p, 9)):
        if j % 11 == 7 or STI_O.distance(LineString([a, b])) < 2.3: continue             # room for the path where it swings out
        h = ny('Brovejen, hækken %d' % (j + 1)); haek(h, a, b, 1.1 + .25 * math.sin(j * 2.1), .95 + .2 * math.sin(j * 1.3), 60 + j, HK[(j * 7) % 4], 6); slut(h)

# ---- crash barrier behind the path, in front of the scrub
for p in dele(STI_V.offset_curve(-1.75), box(150, -750, 520, -598)):
    for j, (a, b) in enumerate(stykker(p, 24)):
        h = ny('Brovejen, autoværnet %d' % (j + 1)); L = math.dist(a, b); f = h.face(a, b)
        for z0, z1, o in ((.48, .58, .05), (.58, .66, .01), (.66, .76, .05)): f.box(0, L, z0, z1, (.42, .44, .45), o + .03, o - .03)
        [f.box(k * 4 + .5, k * 4 + .58, 0, .72, (.33, .35, .36), 0, -.08) for k in range(int(L / 4))]; h.parts = [LineString([a, b]).buffer(.06)]; slut(h)

import random; R = random.Random(26); NYTRAE = []
for p in dele(STI_V.offset_curve(-4.6), box(150, -745, 520, -601)):               # trees and undergrowth behind it
    for j, (a, b) in enumerate(stykker(p, 6)):
        t = lambda o: (a[0] + (b[1] - a[1]) / 6 * o, a[1] - (b[0] - a[0]) / 6 * o); NYTRAE += [(*t(-R.uniform(-.3, 3.5)), R.uniform(.42, .8)), (*t(-R.uniform(3.5, 6.5)), R.uniform(.6, 1.0))]
        h = ny('Brovejen, krattet %d' % (j + 1)); haek(h, a, b, R.uniform(1.6, 2.6), R.uniform(1.0, 2.1), 200 + j, HK[j % 3], 5); slut(h)

# ---- Kvickly's long brick wall: brick skin, joints, doors, slit windows and the frame with an advert (its picture is not copied)
KA, KB, KC = (422.9, -407.1), (429.1, -397.8), (468.1, -339.1); KD = (465.5, -330.4); TGL = (.40, .235, .165, 1); GRD = (.115, .14, .155)
h = ny('Kvickly, muren mod Brovejen'); f0, f1 = h.face(KA, KB), h.face(KB, KC); KH = G.huse.KV_H - .02
for f in (f0, f1, h.face(KC, KD)): f.rect(0, f.L, 0, KH, TGL, .05)
for s_ in (2.5, 20.7, 38.9, 57.1): f1.box(s_ - .05, s_ + .05, 0, KH, (.05, .035, .03), .06, .02)
for s_, w in ((4.8, 2.3), (50.0, 1.3)): f1.box(s_ - w / 2, s_ + w / 2, 0, 2.3, GRD, .08, .04); f1.box(s_ - .02, s_ + .02, 0, 2.3, (.05, .06, .07), .09, .07)
f0.box(7.6, 8.8, 0, 2.3, GRD, .08, .04); [f0.box(x - .25, x + .25, .7, 2.6, (.05, .07, .085), .08, .04) for x in (4.7, 5.6, 6.5)]
f1.rect(11.7, 15.8, 2.4, 6.9, (.40, .09, .085), .16); f1.label(13.75, 4.9, 3.2, .8, .18, 'Vin fra hele verden', '#f4f0ea'); f1.label(13.75, 2.85, 1.4, .4, .18, 'Kvickly', '#f4f0ea')
for x in (11.6, 15.9): f1.box(x - .05, x + .05, 2.2, 7.4, (.5, .52, .53), .22, .06)
h.parts = [LineString([KA, KB, KC]).buffer(.06)]; slut(h)
MUR_ = LineString([KA, KB, KC]); KZ = MUR_.buffer(8, cap_style=2, single_sided=False).intersection(VEST.buffer(12)).difference(VEST.buffer(W2 + .1)).difference(G.Polygon([(429.1, -397.8), (468.1, -339.1), (400, -340)]))
PAVED = [(p, (74, 74, 76)) for g in [KZ] for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon']
LAWNS += [p for g in [MUR_.buffer(1.9, cap_style=2).intersection(KZ)] for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon']
OSM, CLEAR, YARDS, LANES = (), [], [], []
