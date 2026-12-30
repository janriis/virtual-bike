# Toemmergade from Faergestraede to Sundbystraede: the brick studio by the red villa, no. 4, the yellow workshop, the car yard, Danish Agro's hall and silo, the flats at Sundbystraede and the blue harbour fence.
# Reference only, no imagery included: Street View by Google, September 2025, and building outlines from OpenStreetMap (the flats moved 2.5 m east, as Street View shows).
# Guessed: all backs, the inner side of the flats, the west and north sides of the silo, and the shed at the back of the car yard.
import math
from shapely.geometry import Polygon, Point, LineString
import gadehuse as G
from gadehuse import B, GLASS, bar, railing
from strandgade import W, BL_, DG, CON, doer, roer, skorst
from vestensborg2 import vi, FELT
from vestensborg3 import HV, OTG, ring, bund, flat
from vestensborg5 import boks, lamel, bord, tavle

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
R1, R3, RH = B(.250, .100, .058), B(.200, .078, .048), B(.270, .095, .055)
SAND, ZINK, BRUN = (.36, .30, .20), (.30, .32, .34), (.115, .042, .028)

# ==== east side
# ---- the studio beside the red villa: battlements, a bay with a zinc roof, dark many-paned windows
h = ny('Tømmergade 2, atelieret'); q = Q((-182.6, 27.0), (-181.6, 17.05)); L = 10.0; f, r, b, l = mur(h, q, 0, L, 0, 9.6, 0, 4.72, R3); h.lid([g.a for g in (f, r, b, l)], 4.5, FELT, True)
for g, P in ((f, ((0, 1.5), (2.3, 3.0), (3.75, 4.45), (5.15, 5.85), (6.55, 7.2), (7.95, L))), (l, ((0, .6), (1.5, 2.2), (3.1, 3.8), (4.7, 5.4), (6.3, 7.0), (7.9, 9.6)))): [(g.box(a, c, 4.72, 5.05, R3, 0, -.3), g.box(a - .03, c + .03, 5.05, 5.1, (.11, .060, .040), .03, -.33)) for a, c in P]
f.rect(0, L, 0, .38, (.13, .115, .10), .04); doer(f, 1.1, .05, 2.1, .95, BRUN, .04); f.rect(.72, 1.48, 1.45, 1.9, GLASS, .09); f.window(1.1, 2.55, 3.35, .95, 3, 2, BL_, .06)
def smaa(g, x, z0, z1, w, n, m): g.box(x - w / 2 - .08, x + w / 2 + .08, z0 - .12, z0, (.11, .060, .040), .08, 0); g.window(x, z0, z1, w, n, m, BL_, .05); g.rect(x - w / 2 - .08, x + w / 2 + .08, z1, z1 + .2, (.13, .045, .03), .02)
smaa(f, 8.3, 1.2, 3.0, 1.8, 4, 4); P = [f.p(2.3, 0, 0)[:2], f.p(3.0, 0, 1.15)[:2], f.p(5.6, 0, 1.15)[:2], f.p(6.6, 0, 0)[:2]]; K = [h.face(P[i], P[i + 1]) for i in range(3)]; h.parts.append(Polygon(P))
[(g.rect(0, g.L, 0, 3.65, R3), g.rect(0, g.L, 0, .38, (.13, .115, .10), .03), smaa(g, g.L / 2, 1.1, 3.05, w, n, 4)) for g, w, n in zip(K, (.7, 1.9, .75), (2, 4, 2))]
T = [f.p(s, 3.62, o) for s, o in ((2.0, 0), (2.85, 1.42), (5.75, 1.42), (6.9, 0))]; tp = f.p(4.4, 4.55, 0); [h.slope([T[i], T[i + 1], tp, tp], ZINK) for i in range(3)]; [g.box(-.12, g.L + .12, 3.5, 3.64, (.10, .11, .12), .24, 0) for g in K]
[roer(f, x, 4.6) for x in (6.95,)]; f.box(L - .12, L, .1, 5.0, (.33, .34, .35), .12, 0); slut(h)
# ---- the low back building in the yard
h = ny('Tømmergade 2, baghus'); R, F = ring(h, [(-168.9, 18.8), (-165.1, 19.1), (-165.0, 16.6), (-160.5, 16.7), (-156.5, 19.1), (-156.4, 30.5), (-164.6, 30.5), (-168.3, 28.1)], 3.2, R1); h.lid(R, 3.2, FELT, True); [g.box(-.05, g.L + .05, 3.05, 3.3, DG, .08, -.1) for g in F]; slut(h)
# ---- no. 4: two storeys, seven white windows above and below, hipped roof of old tiles
h = ny('Tømmergade 4'); q = Q((-186.1, 40.7), (-183.8, 28.4)); L = 12.5; D = 11.6; f, r, b, l = mur(h, q, 0, L, 0, D, 0, 6.45, R1); valm(h, q, 0, L, 0, D, 6.45, 4.5, (.215, .085, .045), .45, 4.6)
for g in (f, r, b, l): g.rect(0, g.L, 0, .4, (.045, .045, .048), .04); g.box(-.05, g.L + .05, 6.0, 6.12, SAND, .06, 0); g.box(-.1, g.L + .1, 6.22, 6.45, SAND, .14, 0); g.rect(0, g.L, 3.32, 3.42, (.16, .06, .04), .025)
for x in (1.15, 3.2, 4.75, 6.3, 7.85, 9.75):
    for z, t in ((1.0, 2.62), (4.12, 5.65)): f.box(x - .58, x + .58, z - .1, z, (.16, .075, .05), .07, 0); f.window(x, z, t, 1.02, 2, 2, W, .09)
[(b.window(x, z, z + 1.55, 1.05, 2, 2, W, .09)) for x in (1.6, 4.4, 8.2, 10.8) for z in (1.0, 4.1)]; [l.window(x, 1.0, 2.0, .7, 1, 1, W, .07) for x in (3.4,)]; [roer(f, x, 6.3) for x in (2.2, 8.75)]; f.box(.75, 1.6, 2.85, 3.08, (.42, .24, .06), .05, 0)
skorst(h, f, 4.3, 5.8, 10.2, 11.9, R3, .75); [h.slope([(*q(a, d), z) for a, d, z in ((x, 2.1, 8.55), (x + .8, 2.1, 8.55), (x + .8, 3.2, 9.45), (x, 3.2, 9.45))], (.045, .055, .07)) for x in (6.6,)]; slut(h)
# ---- no. 6: yellow painted workshop with a blue sliding door and rooflights
GU, BLA = B(.385, .285, .105), (.105, .165, .245); h = ny('Tømmergade 6, værkstedet'); q = Q((-189.9, 60.5), (-186.6, 43.1)); L = 17.7; R, F = ring(h, [(-186.6, 43.1), (-164.6, 43.0), (-161.9, 60.4), (-189.9, 60.5)], 3.12, (.20, .185, .165)); f = h.face(q(0, 0), q(L, 0))
f.rect(0, L, 0, 3.12, GU, .012); f.rect(0, L, 0, .2, (.09, .09, .095), .03); h.lid(R, 3.1, FELT, True); [g.box(-.1, g.L + .1, 3.02, 3.24, (.30, .30, .29) if g.L > 19 else (.17, .165, .155), .16, -.1) for g in F]
bord(f, 6.75, 10.55, .15, 2.85, BLA, (.060, .100, .155), .21); f.rect(8.6, 8.68, .15, 2.85, BL_, .06); f.box(5.0, 12.6, 2.8, 2.88, (.09, .13, .19), .1, 0); f.box(9.35, 9.75, 1.55, 1.75, BL_, .08, 0); f.rect(8.95, 9.1, 1.4, 1.62, HV, .05)
[(f.rect(a, a + w, z0, z1, (.20, .155, .085), .02), f.rect(a + .1, a + w - .1, z0 + .08, z1 - .08, GU, .03)) for a, w, z0, z1 in ((13.8, 1.75, 2.2, 2.72),)]; f.rect(1.9, 4.4, 2.05, 2.62, (.27, .215, .125), .018)
for i in range(9):
    s, d = 1.0 + i * 1.85, 1.6; A = lambda u, v, z: (*q(s + u, d + v), z); h.slope([A(0, 0, 3.15), A(1.25, 0, 3.15), A(1.25, 1.4, 3.75), A(0, 1.4, 3.75)], (.045, .055, .075)); h.quad([A(1.25, 1.4, 3.1), A(0, 1.4, 3.1), A(0, 1.4, 3.75), A(1.25, 1.4, 3.75)], (.36, .36, .35))
    h.quad([A(0, 1.4, 3.1), A(0, 0, 3.1), A(0, 0, 3.16), A(0, 1.4, 3.75)], (.36, .36, .35)); h.quad([A(1.25, 0, 3.1), A(1.25, 1.4, 3.1), A(1.25, 1.4, 3.75), A(1.25, 0, 3.16)], (.36, .36, .35))
boks(h, f.p(12.9, 0, .22)[:2], .07, .07, 1.9, 8.0, HV); slut(h)
# ---- the car yard: tall grey plank fence, grey cabinets on the corner, low shed at the back
PG, PK = (.128, .136, .150), (.066, .072, .082); h = ny('Tømmergade, plankeværk')
for a, c in (((-190.4, 60.9), (-194.1, 61.4)), ((-194.1, 61.4), (-200.3, 89.0)), ((-200.3, 89.0), (-161.0, 92.3))): bar(h, a, c, .09, 2.05, PG); [(k.rect(0, k.L, 0, 2.05, PG, .055), [k.rect(i * .15, i * .15 + .022, 0, 2.05, PK, .062) for i in range(int(k.L / .15))]) for k in (h.face(a, c), h.face(c, a))]
boks(h, (-201.1, 87.4), .4, 1.05, 0, 1.75, (.34, .35, .33)); boks(h, (-201.3, 88.8), .35, .5, 0, .75, (.17, .17, .16)); slut(h)
h = ny('Tømmergade, skur bag bilpladsen'); S = [(-151.3, 86.8), (-153.0, 60.9), (-167.7, 61.2), (-167.4, 65.9), (-161.3, 65.5), (-159.9, 87.3)]; R, F = ring(h, S, 2.55, (.13, .125, .115)); flat(h, R, 2.55, .3, .2, (.045, .045, .048))
[(g.rect(.3 + i * 3.0, 2.9 + i * 3.0, .1, 2.3, (.030, .030, .032), .03)) for g in F if g.n[0] < -.5 and g.L > 9 for i in range(int(g.L / 3))]; slut(h)

# ==== west side
# ---- Danish Agro's store: 61 m of pale roller doors, concrete and green sheets in the gable, corrugated roof
KO, GR, TAG = (.255, .235, .205), (.105, .160, .105), (.125, .118, .108); h = ny('Danish Agro, lagerhallen'); q = Q((-243.6, 57.9), (-218.5, 69.3)); L = 27.57; D = 61.2; E = 4.3; f, r, b, l = mur(h, q, 0, L, 0, D, 0, E, KO); e1, e2 = sadel(h, q, 0, L, 0, D, E, 9.0, TAG, 'd', GR, .45, HV)
for g in (e1, e2):
    for i in range(1, 46): x = i * L / 46; g.rect(x, x + .05, E, E + 9.0 * (1 - abs(x - L / 2) / (L / 2)) - .1, (.070, .115, .072), .02)
f.label(13.0, 7.3, 5.4, 2.0, .05, 'Danish', '#d8283a'); f.label(18.6, 7.7, 4.4, 2.0, .05, 'Agro', '#c9dc30')
RD = (.50, .50, .49)
for g in (r, l):
    for i in range(12): x = i * D / 12; g.rect(x + .28, x + D / 12 - .28, .05, 3.95, RD, .04); [g.rect(x + .28, x + D / 12 - .28, z, z + .02, (.34, .34, .33), .05) for z in (.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5)]; g.box(x - .1, x + .1, 0, 4.2, (.20, .20, .19), .12, 0)
    g.box(-.3, D + .3, 3.98, 4.14, (.23, .225, .215), .4, .28)
m = L / 2; A = lambda s, d, z: (*q(s, d), z); [h.slope([A(m + v * 2.6, 0, 11.7), A(m + v * 2.6, D, 11.7), A(m + v * 2.0, D, 12.09), A(m + v * 2.0, 0, 12.09)][::v], (.30, .29, .27)) for v in (1, -1)]; [boks(h, q(m, 3 + i * 4.6), .5, .5, 13.1, 13.55, (.08, .08, .08)) for i in range(13)]; slut(h, ('Danish Agro, lager', 'butik', 'agrarian', f.p(L, 0, 3)[:2]))
# ---- the granary: arched hall, four-storey wing and white silo. Hall: white concrete frame, brick panels, ribbon windows
HD, TE, RU = (.62, .62, .60), B(.330, .125, .078), (.17, .185, .20); SW_, SE_, NE_, NW_ = (-257.9, 207.5), (-233.1, 213.9), (-237.2, 272.0), (-283.2, 262.3)
h = ny('Siloen, buehallen'); R, F = ring(h, [SW_, SE_, NE_, NW_], 4.15, TE); f, r, b, l = [next(g for g in F if math.dist(g.a, p) < .01) for p in (SW_, SE_, NE_, NW_)]; N = 14; arc = lambda t: 4.15 + 3.75 * math.sin(math.pi * t) ** .85
f.poly([(0, 4.1), (f.L, 4.1)] + [(f.L * (N - i) / N, arc((N - i) / N)) for i in range(1, N)], TE)
mix = lambda a, c, t: (a[0] + (c[0] - a[0]) * t, a[1] + (c[1] - a[1]) * t)
def ud(p, c, k): d = math.dist(p, c); return (p[0] + (p[0] - c[0]) / d * k, p[1] + (p[1] - c[1]) / d * k)
for i in range(N):
    a0, a1 = mix(SW_, SE_, i / N), mix(SW_, SE_, (i + 1) / N); c0, c1 = mix(NW_, NE_, i / N), mix(NW_, NE_, (i + 1) / N); a0, a1 = ud(a0, c0, .5), ud(a1, c1, .5)
    z0, z1 = arc(i / N), arc((i + 1) / N); h.slope([(*a0, z0), (*a1, z1), (*c1, z1), (*c0, z0)], (.52, .52, .51)); g = h.face(a0, a1); g.poly([(0, z0 - .32), (g.L, z1 - .32), (g.L, z1), (0, z0)], HD, .01)
def ribbe(g, x0, x1, z0, z1, n): g.rect(x0, x1, z0, z1, HD, .03); w = (x1 - x0 - .06 * (n + 1)) / n; [g.rect(x0 + .06 + i * (w + .06), x0 + .06 + i * (w + .06) + w, z0 + .06, z1 - .06, GLASS, .045) for i in range(n)]
PI = [0, 5.15, 10.4, 15.5, 20.75, 26.0, 31.0, 36.1, 41.2, 46.25, 51.4, 55.7, r.L]
[r.box(max(0, x - .2), min(r.L, x + .2), 0, 4.15, HD, .1, 0) for x in PI]; r.box(0, r.L, 3.95, 4.2, HD, .45, 0); r.rect(0, r.L, 0, .25, HD, .03)
for i, k in enumerate((1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0)):
    if k: ribbe(r, PI[i] + .22, PI[i + 1] - .22, 2.85, 3.9, 5)
W5 = f.L / 5; [f.box(max(0, i * W5 - .22), min(f.L, i * W5 + .22), 0, arc(i / 5) - .05, HD, .1, 0) for i in range(6)]; f.rect(0, f.L, 0, .25, HD, .03); [ribbe(f, i * W5 + .24, (i + 1) * W5 - .24, 2.75, 3.65, 5) for i in (0, 1, 3, 4)]
f.rect(2 * W5 + .3, 3 * W5 - .3, 0, 3.9, (.42, .42, .41), .05); [f.rect(2 * W5 + .3, 3 * W5 - .3, .2 * i, .2 * i + .02, (.30, .30, .29), .06) for i in range(1, 19)]; slut(h)
# four-storey wing
SI0, SI1 = (-290.0, 277.0), (-245.2, 285.5); h = ny('Siloen, firetagers fløj'); R, F = ring(h, [NW_, NE_, SI1, SI0], 14.9, HD); h.lid(R, 14.8, FELT, True); s4, ne, _, nv = [next(g for g in F if math.dist(g.a, p) < .01) for p in (NW_, NE_, SI1, SI0)]; [g.box(-.1, g.L + .1, 14.75, 15.1, HD, .2, -.2) for g in F]
n = 8; w = s4.L / n
for i in range(n): a, c = i * w + .25, (i + 1) * w - .25; [s4.rect(a, c, z0, z1, TE, .02) for z0, z1 in ((4.6, 6.75), (8.35, 10.45))]; [ribbe(s4, a, c, z0, z1, 5) for z0, z1 in ((6.75, 7.75), (10.45, 11.5), (12.95, 13.95))]
PN = [0, 5.9, 10.9, ne.L]
for i in range(3):
    a, c = PN[i] + .28, PN[i + 1] - .28; [ne.rect(a, c, z0, z1, TE, .02) for z0, z1 in ((4.6, 6.7), (8.35, 10.45), (11.95, 14.6))]; [ribbe(ne, a, c, z0, z1, 5) for z0, z1 in ((6.7, 7.75), (10.45, 11.5))]
    if i < 2: ne.rect(a, c, 0, 3.75, (.50, .50, .49), .04); [ne.rect(a, c, z, z + .025, (.35, .35, .34), .05) for z in (.6, 1.2, 2.4, 3.0)]; [ne.rect(a + .5 + j * 1.05, a + 1.35 + j * 1.05, 1.5, 1.95, GLASS, .06) for j in range(4 if i == 0 else 3)]
    else: ne.rect(a, c, 0, 3.85, TE, .02); ribbe(ne, a + .2, a + 1.7, 2.2, 3.4, 2); ne.rect(c - 1.5, c - .5, .05, 2.2, (.10, .12, .11), .04)
    if i: [ne.window(a + u * (c - a), 12.8, 13.7, .8, 1, 1, HV, .06) for u in ((.3,), (.4, .8))[i - 1]]
[ribbe(nv, .6 + i * 4.8, 5.0 + i * 4.8, z, z + 1.0, 4) for i in range(3) for z in (6.75, 10.45, 12.95) if 5.0 + i * 4.8 < nv.L]; slut(h)
# the silo: ten round cells side by side under a brick attic, the taller stair tower, the lower white block to the north
SL = (.60, .59, .56); h = ny('Siloen'); q = Q(SI0, SI1); L = math.dist(SI0, SI1); f, r, b, l = mur(h, q, 0, 30, 0, 15, 0, 36.6, SL); h.lid([g.a for g in (f, r, b, l)], 36.6, FELT, True); u = 3.0
for g, ln in ((f, 30), (b, 30), (l, 15)):
    for k in range(int(ln / u)): c = (k + .5) * u; P = [g.p(c - u / 2 * math.cos(math.pi * i / 6), 0, .95 * math.sin(math.pi * i / 6))[:2] for i in range(7)]; [h.face(P[i], P[i + 1]).rect(0, math.dist(P[i], P[i + 1]), 14.0, 36.0, (.585, .57, .53) if k % 3 == 1 else SL) for i in range(6)]; h.quad([(*P[i], 36.0) for i in (6, 4, 2, 0)][::-1], SL)
M = mur(h, q, .4, 29.6, .5, 14.5, 36.6, 39.6, HD); [([g.rect(.4 + i * 2.9, 2.9 + i * 2.9, 36.9, 38.0, TE, .02) for i in range(int(g.L / 2.9))], [ribbe(g, .4 + i * 2.9, 2.9 + i * 2.9, 38.1, 39.0, 3) for i in range(int(g.L / 2.9))]) for g in M]; h.lid([g.a for g in M], 39.6, FELT, True)
GN = (.095, .135, .085); mk = mur(h, q, .6, 7.6, 2, 9, 39.6, 44.2, GN); h.lid([g.a for g in mk], 44.2, FELT, True); [linjer(g, 0, g.L, 39.6, 44.2, .5, (.065, .095, .058)) for g in mk]; mk = mur(h, q, -2.6, .02, 0, 8, 20.0, 27.0, GN)
t = mur(h, q, 30, 38, -.5, 9, 0, 44.8, SL); h.lid([g.a for g in t], 44.8, FELT, True); [g.box(-.1, g.L + .1, 44.4, 45.0, HD, .15, -.2) for g in t]; [t[0].window(x, z, z + 1.0, .7, 1, 1, W, .06) for x in (2.2, 5.8) for z in (27, 31, 35, 39)]; t[0].label(3.6, 42.6, 5.6, 1.5, .05, 'Danish Agro', '#c8202f')
f = h.face(q(0, 0), q(L, 0)); f.box(38.05, 39.1, 24.5, 46.2, (.105, .105, .105), .3, -.8); [boks(h, q(33, d), .08, .08, 44.8, z, (.20, .21, .21)) for d, z in ((2, 50.5), (4, 48.6))]
SB = [q(30, 0), SI1, (-258.5, 308.2), (-271.0, 300.8), q(30, 15)]; R, F = ring(h, SB, 23.6, SL); h.lid(R, 23.6, FELT, True); g = next(g for g in F if math.dist(g.a, SI1) < .01)
[g.window(x, z, z + .95, .75, 1, 1, W, .06) for x in (3.0, 6.2, 12.5, 18.0, 23.5) for z in (6.5, 10.0, 13.5, 17.0, 20.5)]; g.box(8.9, 9.8, 0, 24.5, (.11, .115, .115), .9, 0); g.rect(1.0, 7.5, 0, 4.4, (.055, .05, .048), .04); g.box(.6, 15, 4.5, 4.8, (.20, .20, .19), 1.6, 0); slut(h, ('Siloen, Danish Agro', 'butik', 'agrarian', (-233.0, 276.0)))

# ==== north: the flats on the corner of Stengade and Sundbystraede, grey zinc with fields of weathered boards
ZN, ZK, TR, TK, AL = (.205, .214, .220), (.130, .137, .142), (.165, .128, .102), (.088, .070, .058), (.30, .31, .32); dx, dy = 2.5, .3; sw, se, nw = (-212.5, 214.8), (-170.1, 217.9), (-218.0, 289.9)
qs, qv = Q(sw, se), Q(nw, sw); LS, LV = math.dist(sw, se), math.dist(nw, sw); v = lambda t, d: qv(LV - t, d); ind = (-202.7 + dx, 226.5 + dy); ne3 = (-173.5 + dx, 228.6 + dy); nn = (-207.3 + dx, 290.6 + dy)
def zink(h, g, z0, z1): linjer(g, 0, g.L, z0, z1, .62, ZK, .02, .035); [g.rect(0, g.L, z, z + .03, ZK, .02) for z in (3.42, 6.22, 9.02) if z < z1 - .5]
def felt(g, a, c, n): z = .62 + 2.8 * n; g.rect(a, c, z, z + 2.8, TR, .025); linjer(g, a, c, z, z + 2.8, .17, TK, .03, .02)
def rude(g, x, n, w=1.2): g.window(x, 1.55 + 2.8 * n, 2.58 + 2.8 * n, w, 1, 1, BL_, .07)
def dor(h, g, x, n, w=2.1, bal=None):
    z = .66 + 2.8 * n; g.rect(x - w / 2, x + w / 2, z, z + 1.95, BL_, .035); [g.rect(x + a, x + c, z + .06, z + 1.88, GLASS, .05) for a, c in ((-w / 2 + .07, -.04), (.04, w / 2 - .07))]
    if n and bal: altan(h, g, bal[0], bal[1], z - .02, 1.55, AL)
    elif not n: railing(h, g.p(x + .1, 0, .12)[:2], g.p(x + w / 2, 0, .12)[:2], z, z + .95, AL, .14)
def krop(n, P, z, tag=None):
    h = ny(n); R, F = ring(h, P, z, ZN); h.lid(R, z - .05, FELT, True); [(g.rect(0, g.L, 0, .6, (.44, .43, .41), .04), zink(h, g, .6, z), g.box(-.03, g.L + .03, z - .08, z + .1, (.13, .135, .14), .06, -.25)) for g in F]; return h
h = krop('Sundbystræde, hjørnet', [sw, qs(27.3, 0), qs(27.3, 11.1), ind, v(39, 13.2), v(39, 0)], 12.4); g = h.face(sw, qs(27.3, 0)); k = h.face(v(39, 0), sw)
felt(g, 0, 7.4, 1); felt(g, 0, 7.0, 3); felt(g, 11.5, 14.7, 2); felt(g, 19.2, 22.0, 1); felt(g, 18.9, 21.8, 3)
for n in range(4): [rude(g, x, n, w) for x, w in ((3.3, 1.25), (5.5, .8), (12.4, 1.25), (20.9, 1.3))]; [dor(h, g, x, n, 2.1, bl) for x, bl in ((9.3, (7.0, 11.2)), (16.4, (14.4, 18.9)), (24.2, (21.9, 27.1)))]
felt(k, 27.6, 39, 3); felt(k, 24.0, 30.0, 2); felt(k, 10.5, 14.5, 1)                                              # k: metres from the north
for n in range(4): [rude(k, x, n, 1.4) for x in (9.3, 12.6, 20.6, 23.6, 34.0, 36.6)]; [dor(h, k, x, n, 2.1, (x - 2.0, x + 2.0)) for x in (3.0, 6.9)] + [dor(h, k, x, n, 2.6, (x - 2.9, x + 2.9)) for x in (16.6, 28.6)]
i_ = h.face(qs(27.3, 11.1), ind), h.face(ind, v(39, 13.2)); [rude(z, x, n, 1.3) for z in i_ for n in range(4) for x in [2.0 + 3.1 * j for j in range(int((z.L - 1) / 3.1))]]; slut(h)
h = krop('Sundbystræde, østfløjen', [qs(27.32, 0), se, ne3, qs(27.32, 11.1)], 9.6); g = h.face(qs(27.32, 0), se); felt(g, 6.6, 9.4, 1)
for n in range(3): [rude(g, x, n) for x in (5.2, 8.4)]; [dor(h, g, x, n, 2.1, (x - 2.0, x + 2.0)) for x in (2.2, 12.4)]
z = h.face(ne3, qs(27.32, 11.1)); [rude(z, x, n, 1.3) for n in range(3) for x in (2.4, 5.6, 9.0, 12.0)]; slut(h)
for nm, t0, t1, e, n_ in (('Stengade, midterfløjen', 39.02, 54, 9.6, 3), ('Stengade, nordfløjen', 54.02, LV, 6.8, 2)):
    P = [v(t0, 0), v(t0, 13.2), v(t1, 13.2) if n_ == 3 else nn, v(t1, 0)]; h = krop(nm, P, e); g = h.face(v(t1, 0), v(t0, 0)); z = h.face(P[1], P[2]); m = int(g.L / 7.2)
    for n in range(n_): [(dor(h, g, 2.6 + 7.2 * j, n, 2.1, (.7 + 7.2 * j, 4.6 + 7.2 * j)), rude(g, 6.0 + 7.2 * j, n)) for j in range(m)]; [rude(z, 2 + 3.1 * j, n, 1.3) for j in range(int((z.L - 1) / 3.1))]
    a, c = g.p(.15, 0, -.15)[:2], g.p(g.L - .15, 0, -.15)[:2]; railing(h, a, c, e, e + 1.05, AL, .3); slut(h)

# ==== the blue steel fence along the harbour, the gate at Femoegade (left open here), the entrance to Kajen
FB = (.050, .085, .165); K1 = LineString([(-198.0, 1.6), (-201.2, 16.6), (-208.7, 57.9), (-213.4, 88.2), (-218.9, 129.0), (-222.5, 169.3), (-224.2, 204.2)]); K2 = LineString([(-224.4, 207.4), (-226.2, 218.0), (-227.9, 240.4), (-230.5, 271.0), (-231.6, 284.0)])
def hegn(K, nm, fag=24):
    N_ = round(K.length / 2.4); P = [K.interpolate(K.length * i / N_).coords[0] for i in range(N_ + 1)]
    for j in range(0, N_, fag):
        h = ny(nm); S_ = P[j:j + fag + 1]; [railing(h, a, c, .12, 1.72, FB, .16) for a, c in zip(S_, S_[1:])]; [boks(h, p, .11, .11, 0, 1.86, FB) for p in S_]; h.parts.append(LineString(S_).buffer(.1)); slut(h)
hegn(K1, 'Havnehegnet'); hegn(K2, 'Havnehegnet, nord')
h = ny('Porten ved Femøgade'); a, c = (-198.9, 1.9), (-204.9, 3.3); railing(h, a, c, .15, 1.75, FB, .16); [boks(h, p, .2, .2, 0, 1.95, FB) for p in ((-198.0, 1.6), (-196.3, -7.0), (-195.7, -10.2))]; railing(h, (-196.3, -7.0), (-195.7, -10.2), .12, 1.72, FB, .16); h.parts.append(LineString([a, c]).buffer(.1)); h.parts.append(LineString([(-196.3, -7.0), (-195.7, -10.2)]).buffer(.1))
g = h.face((-195.7, -10.2), (-196.3, -7.0)); g = g if g.n[0] > 0 else h.face((-196.3, -7.0), (-195.7, -10.2)); g.label(1.6, 1.3, 1.5, .55, .07, 'ADGANG FORBUDT', '#1a1a1a', '#e8e8e4'); slut(h)
h = ny('Kajen, indgangen'); TT = (.150, .110, .080); c = (-224.9, 205.7)
for a in (-.6, .6):
    for d in (-.5, .5): boks(h, (c[0] + d, c[1] + a), .13, .13, 0, 4.1, TT)
[boks(h, (c[0] + d, c[1]), .05, 1.25, .5 + i * .32, .68 + i * .32, ((.19, .14, .10), TT)[i % 2]) for d in (-.55, .55) for i in range(12)]; [boks(h, (c[0], c[1] + a), 1.1, .05, .5 + i * .32, .68 + i * .32, (TT, (.12, .09, .065))[i % 2]) for a in (-.65, .65) for i in range(12)]
for a, e in (((c[0] - .5, c[1] - .7), (c[0] + .5, c[1] - .7)), ((c[0] + .6, c[1] - .5), (c[0] + .6, c[1] + .5))): g = h.face(a, e); g.rect(-.02, g.L + .02, 1.75, 2.95, HV, .02); g.label(g.L / 2, 2.55, .85, .3, .04, 'KAJEN', '#1c1c1c')
g = h.face((-224.25, 207.6), (-225.45, 214.4)); g.rect(0, g.L, .35, 1.62, (.030, .045, .105), .09); g.label(g.L / 2, 1.18, 5.6, .62, .11, 'Wine & Coffee Bar', '#d8dce4'); g.label(g.L / 2 + .6, .62, 3.2, .3, .11, 'Liquid Happiness', '#d8dce4'); h.parts.append(Polygon([(c[0] + u, c[1] + w_) for u, w_ in ((-.7, -.7), (.7, -.7), (.7, .7), (-.7, .7))])); slut(h, ('Kajen', 'mad', 'cafe', (-223.0, 205.5)))

h = ny('Tømmergade, gadelamper'); LA = (.40, .42, .43)                    # steel masts with a bent arm on the east kerb
for p, d in (((-187.9, 27.0), (-.97, -.25)), ((-196.0, 60.6), (-.97, -.24)), ((-204.0, 99.4), (-.98, -.15)), ((-209.6, 146.0), (-1, -.05)), ((-211.6, 178.0), (-1, -.05))):
    boks(h, p, .13, .13, 0, 7.6, LA); [boks(h, (p[0] + d[0] * u, p[1] + d[1] * u), .22, .1, 7.5 + z, 7.6 + z, LA) for u, z in ((.12, .1), (.32, .2), (.52, .26), (.72, .28))]; boks(h, (p[0] + d[0] * 1.1, p[1] + d[1] * 1.1), .75, .32, 7.68, 7.86, (.56, .57, .56))
    h.parts.append(Point(p).buffer(.1))
slut(h)

OSM = (615808276, 615807143, 615804675, 615807806, 659063650, 934525249)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM] + [Polygon([sw, se, ne3, ind, nn, nw]).buffer(.1)]
AS, FL = (112, 110, 107), (134, 130, 123)
YARDS, LANES, LAWNS = [], [], [Polygon([(-200.5, 89.0), (-190.0, 90.0), (-190.2, 92.8), (-194.0, 95.0), (-201.2, 95.6), (-201.9, 92.0)])]
HAVN = Polygon([*K1.coords, *K2.coords, (-236.0, 330.0), (-290.0, 330.0), (-297.0, 290.0), (-292.0, 235.0), (-300.0, 172.0), (-257.0, 69.0), (-245.0, 44.0), (-212.0, 1.0), (-206.0, .4)])
PAVED = [(HAVN, (96, 95, 93))]
ASFALT = [HAVN, Polygon([*K1.coords, (-219.8, 205.6), (-217.4, 176.6), (-215.3, 146.2), (-210.4, 99.0), (-202.5, 45.7), (-195.9, 18.3), (-189.5, -.5)]),
          Polygon([(-194.0, 62.0), (-200.1, 88.8), (-161.0, 92.1), (-160.2, 87.0), (-161.6, 66.0), (-167.6, 66.0), (-168.0, 60.8)]),
          Polygon([(-189.0, -.5), (-182.3, 4.0), (-184.4, 6.0), (-186.7, 20.5), (-191.4, 40.2), (-196.7, 59.5), (-202.6, 89.7), (-205.5, 98.5), (-210.0, 98.5), (-202.5, 45.7), (-195.9, 18.3)])]   # the harbour area, the car yard, the parking lane on the east side
VEJ = [ASFALT[1], ASFALT[3]]                                       # no street lamps from the general rule here

