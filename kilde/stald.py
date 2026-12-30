# Staldgaarden with the path up to Engvej, the houses at Soehusstraede and the two sides of Bruunshaab that can be seen from it, and small things in Brodt-way.
# Reference only, no imagery included: Street View by Google, September 2025 (taken at the two ends only), the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Seen: nos. 19 and 28, the board shed, the white house by the path, the walls and fences there, and the front of no. 1. Guessed: the fronts and colours in the middle of the street (nos. 3-9 and 18-26), all backs.
import math
from shapely.geometry import Polygon, Point, LineString
import gadehuse as G
from gadehuse import B, GLASS, SLATE, TILE, bar, haek
from strandgade import W, BL_, DG, CON, doer, roer, skorst, lys
from vestensborg2 import FELT

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
HV, GUL, ORA, ROS, CRE, SO = (.66, .65, .62), (.56, .43, .20), (.52, .27, .11), (.55, .36, .27), (.60, .53, .40), (.040, .040, .042)
TIM, BRT, ROT = (.090, .086, .086), (.200, .072, .042), (.40, .115, .048)
def tag(h, f, x, z, w=1.3, hh=1.35, back=2.6, c=HV, roof=BRT, o=-.45):
    """white dormer with a low pointed roof"""
    P = [(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + hh), (x, z + hh + .38), (x - w / 2, z + hh)]; f.poly(P, c, o); f.window(x, z + .2, z + hh - .08, w - .45, 2, 3, W, .06, o + .03)
    for s in (-1, 1):
        u = x + s * w / 2; R = [f.p(u, z, o), f.p(u, z + hh, o), f.p(u, z + hh, o - back), f.p(u, z, o - back)]; h.quad(R, c); h.quad(R[::-1], c); v = x + s * (w / 2 + .14); S = [f.p(v, z + hh - .08, o + .14), f.p(x, z + hh + .42, o + .14), f.p(x, z + hh + .42, o - back), f.p(v, z + hh - .08, o - back)]; h.slope(S if s > 0 else S[::-1], roof)
def tom(f, e, posts, rails, z0=.3, c=TIM):
    """timber posts and rails on a wall"""
    [f.rect(x - .08, x + .08, z0, e, c, .02) for x in posts]; [f.rect(0, f.L, z, z + .16, c, .025) for z in rails]
def gavl(f, L, e, r, posts, rails, c=TIM):
    """timber in a gable above the eaves"""
    m = L / 2; k = r / m; [f.rect(x - .08, x + .08, e, e + r - abs(x - m) * k - .05, c, .02) for x in posts]
    for z in rails: w = (e + r - z) / k - .05; f.rect(m - w, m + w, z, z + .15, c, .025)
def laenge(navn, a, b, D, e, r, c, wins=(), doors=(), roof=TILE, dorm=(), ruder=(), sk=(), tim=False, vz=(.85, 1.95), w=1.15, bag=(), dc=(.08, .15, .12), nr=None, side=None):
    """a low house along the street: a -> b left to right from outside"""
    h = ny(navn); q = Q(a, b); L = math.dist(a, b); f, r_, b_, l = F = mur(h, q, 0, L, 0, D, 0, e, c); sadel(h, q, 0, L, 0, D, e, r, roof, 's', side or c, .12, HV)
    for g in F: g.rect(0, g.L, 0, .3, (.085, .085, .09), .03)
    if side: [g.rect(0, g.L, .3, e, side, .01) for g in (r_, l)]
    f.box(-.05, L + .05, e - .16, e - .02, HV, .1, 0); vin(f, wins, *vz, w, 2, 3, W, .05); [doer(f, x, .1, 2.12, .95, dc if i % 2 == 0 else (.20, .05, .035)) for i, x in enumerate(doors)]
    if tim: n = round(L / 1.25); tom(f, e, [i * (L - .16) / n + .08 for i in range(n + 1)], (e - .34, .3)); [tom(g, e, [i * (D - .16) / 6 + .08 for i in range(7)], (e - .1, 1.2)) for g in (r_, l)]; [gavl(g, D, e, r, [D / 2 - 1.2, D / 2 + 1.2], [e + r * .5]) for g in (r_, l)]
    [tag(h, f, x, e + .55, roof=roof) for x in dorm]; [lys(h, f, x, e, r, D / 2, .45) for x in ruder]; [skorst(h, f, x, D / 2 + .3, e + r - .6, e + r + .75, HV if i % 2 == 0 else (.42, .27, .11), .55) for i, x in enumerate(sk)]
    vin(b_, [2 + i * 3.1 for i in range(int((L - 2) / 3.1))], *vz, 1.1, 2, 2, W, .05); [vin(g, (D * .35, D * .65), e + .55, e + 1.55, .8, 2, 2, W, .05) for g in (r_, l)]; [lys(h, b_, x, e, r, D / 2, .45) for x in bag]; roer(f, .12, e - .1)
    if nr: f.label((doors[0] if doors else 1) + .75, 1.75, .2, .2, .05, nr, '#26221c')
    slut(h); return h

laenge('Staldgaarden 1', (-45.0, 260.4), (-34.1, 270.8), 8.2, 2.7, 4.3, HV, (1.9, 6.4, 8.8, 13.3), (4.0, 11.1), ROT, sk=(5.0, 11.6), bag=(3, 7, 11), dc=(.30, .38, .32), nr='1')
laenge('Staldgaarden 3', (-29.8, 274.9), (-24.0, 280.4), 8.1, 2.7, 4.2, GUL, (1.3, 5.2, 6.9), (3.2,), BRT, tim=True, sk=(6.2,), bag=(2, 5.5), nr='3')
laenge('Staldgaarden 7', (-23.3, 281.1), (-14.6, 289.45), 8.0, 2.8, 4.2, CRE, (1.4, 3.4, 7.4, 10.3), (5.4,), BRT, dorm=(3.2, 7.6), sk=(9.8,), nr='7')
laenge('Staldgaarden 9', (-14.6, 289.45), (-10.7, 293.2), 8.0, 2.8, 4.2, HV, (1.1, 4.4), (2.8,), BRT, ruder=(1.8, 3.8), nr='9')
h = ny('Staldgaarden 7, udhuset'); F = mur(h, Q((-27.5, 294.4), (-19.6, 294.4)), .3, 7.3, 0, 5.2, 0, 2.4, HV); fladt(h, F, 2.45, SO, FELT); slut(h)
laenge('Staldgaarden 22', (-2.9, 290.8), (-7.6, 286.15), 6.6, 2.7, 3.7, HV, (1.2, 5.3), (3.3,), BRT, dorm=(3.3,), sk=(5.7,), nr='22', dc=(.05, .09, .19))
laenge('Staldgaarden 20', (-7.6, 286.15), (-12.6, 281.25), 6.6, 2.8, 3.7, GUL, (1.2, 5.6), (3.4,), (.24, .08, .045), dorm=(2.0, 5.0), sk=(6.4,), tim=True, nr='20')
laenge('Staldgaarden 18', (-12.6, 281.25), (-17.9, 276.0), 6.6, 2.7, 3.7, ROS, (1.2, 5.0, 6.6), (3.2,), BRT, dorm=(2.4, 5.4), nr='18')
laenge('Staldgaarden 26', (8.7, 301.9), (1.4, 294.9), 8.0, 2.8, 4.2, GUL, (1.4, 3.3, 7.1, 8.8), (5.2,), BRT, dorm=(3.3, 7.0), sk=(5.4,), tim=True, nr='26')
laenge('Staldgaarden 11', (-3.3, 300.8), (-7.9, 310.5), 7.1, 2.8, 3.9, HV, (1.4, 3.4, 7.4, 9.4), (5.4,), ROT, ruder=(2.4, 5.0), sk=(7.9,), nr='11', dc=(.20, .05, .035))
laenge('Staldgaarden 13', (-9.1, 314.2), (-13.3, 323.4), 7.6, 2.8, 4.1, CRE, (1.4, 3.3, 7.0, 8.9), (5.1,), ROT, dorm=(2.8, 7.2), sk=(5.1,), nr='13')
h = ny('Staldgaarden 13, baghuset'); q = Q((-17.2, 313.3), (-19.3, 317.9)); F = mur(h, q, 0, 5.05, 0, 6.4, 0, 2.5, CRE); sadel(h, q, 0, 5.05, 0, 6.4, 2.5, 2.2, ROT, 'd', CRE, .1); vin(F[3], (1.6, 4.4), .85, 1.95, 1.0, 2, 2, W); vin(F[1], (1.6, 4.4), .85, 1.95, 1.0, 2, 2, W); slut(h)
laenge('Bruunshaab 11', (-37.6, 321.5), (-25.7, 326.9), 10.4, 3.0, 4.3, GUL, (1.4, 3.4, 7.9, 11.6), (5.6, 9.8), (.29, .105, .062), sk=(2.4,), bag=(2.5, 5, 8, 10.5), side=(.60, .50, .30))
laenge('Bruunshaab, østsiden', (-41.4, 310.9), (-41.7, 297.8), 8.0, 2.8, 4.2, HV, (1.5, 3.6, 8.3, 11.3), (6.0,), ROT, dorm=(3.2, 9.8), sk=(6.5,), bag=(3, 7, 10.5))
laenge('Søhusstræde, nordhuset', (8.5, 333.5), (12.9, 321.0), 9.6, 3.0, 4.0, HV, (1.5, 4.0, 9.0, 11.6), (6.6,), (.30, .095, .050), dorm=(4.4, 9.0), ruder=(11.8,), sk=(12.4,))
laenge('Søhusstræde 4', (10.1, 318.5), (14.8, 305.3), 7.4, 3.0, 3.2, ORA, (1.5, 3.7, 8.6, 11.8), (6.2,), (.25, .085, .050), sk=(3.0,), tim=True, nr='4')
laenge('Søhusstræde 2', (15.3, 304.0), (19.8, 290.6), 7.2, 2.8, 3.8, GUL, (1.5, 3.8, 8.4, 12.2), (6.1, 10.4), ROT, dorm=(5.0, 9.5), sk=(7,))
laenge('Vestensborg Alle, baghuset', (30.8, 269.6), (29.4, 288.3), 7.0, 2.7, 4.0, HV, (2, 5, 11.5, 15.5), (8.2,), (.42, .125, .05), ruder=(4, 9, 14), sk=(14.6, 7))

# ---- no. 28: half-timbered gable towards the path, dark boarded lean-to, the car behind the white fence
h = ny('Staldgaarden 28'); q = Q((1.8, 329.8), (-6.6, 325.5)); D = 10.3; GX = (.55, .43, .22); f, r, b, l = F = mur(h, q, 2.4, 9.43, 0, D, 0, 2.95, GX); sadel(h, q, 2.4, 9.43, 0, D, 2.95, 3.85, BRT, 'd', GX, .12, TIM); L = f.L; m = L / 2; k = 3.85 / m
for g in F: g.rect(0, g.L, 0, .35, (.13, .13, .13), .03)
tom(f, 2.95, (.08, 1.35, 2.35, 3.5, 5.0, 6.0, L - .08), (2.8, 1.5)); gavl(f, L, 2.95, 3.85, (1.2, 2.2, m, 5.0, 6.0), (3.6, 4.85)); [f.poly([(m + s * .08, 4.95), (m + s * .24, 4.95), (m + s * .85, 5.85), (m + s * .7, 5.9)][::s], TIM, .03) for s in (1, -1)]
f.rect(m - 1.35, m + 1.35, 3.7, 4.95, TIM, .035); [f.window(m + s * .62, 3.78, 4.88, .95, 2, 2, (.16, .065, .035), .05) for s in (-1, 1)]; f.window(1.85, 1.25, 2.6, .85, 2, 3, (.05, .06, .06), .05); doer(f, 6.0, .1, 2.1, .9, (.05, .09, .08))
tom(r, 2.95, [i * (r.L - .16) / 8 + .08 for i in range(9)], (2.6, 1.0)); vin(r, (2.0, 4.6, 8.4), 1.05, 2.15, 1.05, 2, 3, W, .06); doer(r, 6.4, .1, 2.1, .95, (.05, .10, .08)); [tag(h, r, x, 3.4) for x in (3.2, 7.2)]; skorst(h, f, m + .1, 2.4, 6.0, 7.5, (.33, .28, .22), .55); vin(b, (2, 5), 1.0, 2.1, 1.1, 2, 2, W)
f, r, b, l = F = mur(h, q, 0, 2.4, .5, 8, 0, 2.7, GX); h.lid([(*q(-.1, .3), 2.75), (*q(2.45, .3), 4.0), (*q(2.45, 8.1), 4.0), (*q(-.1, 8.1), 2.75)], 0, BRT) if 0 else h.slope([(*q(-.12, 8.1), 2.65), (*q(-.12, .3), 2.65), (*q(2.45, .3), 4.1), (*q(2.45, 8.1), 4.1)], (.10, .07, .055)); f.poly([(0, 2.7), (2.4, 2.7), (2.4, 4.0)], (.11, .08, .06), .01); doer(f, 1.2, .1, 2.1, 1.1, (.12, .07, .04)); slut(h)
h = ny('Staldgaarden 28, skuret'); q = Q((-9.3, 337.6), (-7.2, 335.1)); f, r, b, l = F = mur(h, q, 0, 3.27, 0, 5.3, 0, 2.05, GUL); sadel(h, q, 0, 3.27, 0, 5.3, 2.05, .6, (.36, .34, .31), 'd', GUL, .15); f.rect(.9, 2.7, .05, 2.05, (.20, .105, .04), .03); [f.rect(.9 + i * .18, .92 + i * .18, .05, 2.05, (.10, .05, .02), .04) for i in range(1, 10)]; slut(h)
def stakit(h, P, z, c, gab=.13, br=.075, st=2.0, top=None, sc=None):
    for a, b_ in zip(P, P[1:]):
        f = h.face(a, b_); [f.box(i * gab, i * gab + br, .06, z, c, .015, -.015) for i in range(int(f.L / gab))]; n = max(1, round(f.L / st)); [f.box(0, f.L, u, u + .07, c, -.015, -.06) for u in (.3, z - .25)]
        [f.box(i * f.L / n - .07, i * f.L / n + .07, 0, z + .12, sc or c, .05, -.09) for i in range(n + 1)]
        if top: f.box(0, f.L, z, z + .1, top, .06, -.1)
        h.parts.append(Polygon([f.p(0, 0, .06)[:2], f.p(f.L, 0, .06)[:2], f.p(f.L, 0, -.1)[:2], f.p(0, 0, -.1)[:2]]))
h = ny('Staldgaarden 28, hegnet'); stakit(h, [(-6.6, 337.3), (-9.5, 334.5), (-8.0, 331.0)], .85, HV); stakit(h, [(-7.2, 329.2), (-6.8, 326.4)], .85, HV); stakit(h, [(-12.0, 341.6), (-9.6, 338.0)], 1.75, (.40, .40, .39), .15, .14); haek(h, (-13.4, 344.6), (-12.1, 342.0), .8, 2.0, 7, (.060, .100, .020)); slut(h)

# ---- no. 19: yellow half-timbered house with its gable on the path
h = ny('Staldgaarden 19'); q = Q((-14.9, 338.6), (-21.7, 343.6)); L = 8.44; D = 6.9; GX = (.62, .49, .235); e, R = 3.0, 4.4; f, r, b, l = F = mur(h, q, 0, L, 0, D, 0, e, GX); sadel(h, q, 0, L, 0, D, e, R, BRT, 'd', GX, .15, HV); m = L / 2
for g in F: g.box(0, g.L, 0, .38, (.24, .21, .18), .06, 0)
P = [.08, 1.15, 2.2, 3.3, 4.35, 5.5, 6.9, L - .08]
for g in (f, b):
    tom(g, e, P, (e - .05, 1.15), .38); gavl(g, L, e, R, (2.2, 3.3, 5.1, 6.1), (4.5, 5.75))
    for s in (1, -1): g.poly([(m + s * (m - .25), 1.2), (m + s * (m - .45), 1.2), (m + s * (m - 1.25), 2.95), (m + s * (m - 1.05), 2.95)][::-s], TIM, .03)
    g.poly([(6.1, 3.05), (6.3, 3.05), (6.75, 4.3), (6.6, 4.45)], TIM, .03); [(g.rect(x - .42, x + .42, 4.35, 5.55, HV, .035), g.window(x, 4.42, 5.48, .66, 2, 4, W, .05)) for x in (3.0, 5.0)]
f.label(8.12, 1.75, .3, .24, .07, '19', '#ffffff', '#20232a')
tom(r, e, (.08, 1.3, 2.95, 4.5, 5.85, D - .08), (2.75, 2.3, .95), .38); [r.poly([(x, .5), (x + .18, .5), (x + .95, 2.3), (x + .77, 2.3)], TIM, .03) for x in (.15,)]; vin(r, (2.1, 3.75), 1.05, 2.25, 1.1, 2, 4, W, .06, HV); doer(r, 5.2, .1, 2.2, .9, W); [tag(h, r, x, 3.55, 1.35, 1.35) for x in (1.9, 4.7)]
vin(l, (1.6, 4.9), 1.05, 2.25, 1.1, 2, 4, W, .06, HV); skorst(h, f, m, 2.4, 7.0, 8.7, (.42, .36, .27), .7); roer(r, .12, 2.9); slut(h)
h = ny('Staldgaarden 19, hegnet'); P = [(-22.25, 344.25), (-24.5, 347.6), (-26.45, 350.55)]; stakit(h, P, 1.5, SO, .125, .11, 1.9, HV, HV)
c0 = (-27.6, 342.2); R6 = [(c0[0] + 1.35 * math.cos(math.pi * i / 4), c0[1] + 1.35 * math.sin(math.pi * i / 4)) for i in range(8)]                                       # glazed garden pavilion
for i in range(8):
    g = h.face(R6[i], R6[(i + 1) % 8]); g.rect(0, g.L, 0, 2.2, HV); [g.rect(.08 + j * (g.L / 2 - .02), g.L / 2 - .04 + j * (g.L / 2 - .02), .45 + n * .56, .95 + n * .56, GLASS, .02) for j in (0, 1) for n in range(3)]; S = [(*[c0[n] + (R6[i][n] - c0[n]) * 1.15 for n in (0, 1)], 2.15), (*[c0[n] + (R6[(i + 1) % 8][n] - c0[n]) * 1.15 for n in (0, 1)], 2.15), (*c0, 3.05), (*c0, 3.05)]; h.slope(S, (.20, .21, .21))
h.parts.append(Polygon(R6)); slut(h)
h = ny('Staldgaarden, bræddeskuret'); q = Q((-26.5, 350.8), (-28.9, 353.2)); BO = (.60, .46, .21); L = 3.39; D = 6.4; f, r, b, l = F = mur(h, q, 0, L, 0, D, 0, 2.3, BO); sadel(h, q, 0, L, 0, D, 2.3, 2.2, BRT, 'd', BO, .12, HV); [g.rect(i * .2, i * .2 + .02, .05, 2.3, (.36, .26, .11), .012) for g in F for i in range(1, int(g.L / .2))]
[f.rect(i * .2, i * .2 + .02, 2.3, 2.3 + 2.2 * (1 - abs(i * .2 - L / 2) / (L / 2)) - .05, (.36, .26, .11), .012) for i in range(1, 17)]; f.rect(0, L, 2.28, 2.36, (.36, .26, .11), .02); vin(l, (1.6, 4.4), 1.0, 1.9, 1.0, 3, 2, W); slut(h)
h = ny('Engvej 6, havemuren'); TE = (.47, .225, .115)
for a, b_ in (((-31.2, 357.9), (-33.1, 360.35)), ((-33.1, 360.35), (-36.9, 360.6))):
    bar(h, a, b_, .3, 2.35, TE); [(g.rect(0, g.L, 0, .28, SO, .17), None) for g in (h.face(a, b_), h.face(b_, a))]; g = h.face(a, b_); [h.slope([g.p(-.06, 2.32, o * .3), g.p(g.L + .06, 2.32, o * .3), g.p(g.L + .06, 2.6, 0), g.p(-.06, 2.6, 0)][::o], ROT) for o in (1, -1)]
slut(h)
# ---- the white house by the path (Engvej 14) with its low wing, hedges and the old lantern
h = ny('Engvej 14'); q = Q((-21.3, 365.3), (-21.7, 357.1)); L = 8.21; D = 17.5; PU = (.62, .52, .42); f, r, b, l = F = mur(h, q, 0, L, 0, D, 0, 2.7, HV); sadel(h, q, 0, L, 0, D, 2.7, 3.7, ROT, 'd', HV, .12); f.rect(0, L, 0, 2.7, PU, .012); f.poly([(0, 2.7), (L, 2.7), (L / 2, 6.38)], PU, .012)
vin(f, (2.85, 4.5), 3.15, 4.4, 1.0, 2, 2, W, .05, HV); f.window(4.9, 1.4, 1.85, .6, 1, 1, W, .05); [g.rect(0, g.L, 0, .28, (.10, .10, .10), .03) for g in F]; vin(r, (.95, 2.4), .85, 1.95, 1.0, 2, 3, W); vin(r, (9.5, 12, 15), .85, 1.95, 1.1, 2, 3, W); vin(l, (2, 4.4, 8.6, 12, 15), .95, 2.05, 1.1, 2, 3, W); doer(l, 6.5, .1, 2.15, 1.0, (.05, .10, .13)); [lys(h, r, x, 2.7, 3.7, L / 2, .5) for x in (5.6, 7.1, 9.6)]; tag(h, r, 13.2, 3.3, roof=ROT); [tag(h, l, x, 3.3, roof=ROT) for x in (4, 12)]; skorst(h, f, L / 2, 4.4, 5.9, 7.2, HV, .7); skorst(h, f, L / 2, 13, 5.9, 7.1, (.36, .16, .10), .6); slut(h)
h = ny('Engvej 14, sidefløjen'); q = Q((-18.75, 357.0), (-19.0, 346.0)); L = 11.0; PG = (.64, .55, .33); f, r, b, l = F = mur(h, q, 0, L, 0, 3.3, 0, 2.05, PU); [g.rect(0, g.L, 0, 2.05, PG, .01) for g in (r,)]; sadel(h, q, 0, L, 0, 3.3, 2.05, 1.35, (.27, .095, .058), 's', PG, .1, HV); doer(f, 1.0, .1, 1.95, .9, W); vin(f, (2.6, 4.6, 8.0), .95, 1.85, .95, 2, 2, W); slut(h)
h = ny('Engvej 14, haven'); IV = (.060, .100, .022); haek(h, (-20.5, 347.5), (-21.35, 350.6), 1.0, 1.6, 14, IV, 26); bar(h, (-21.5, 351.0), (-23.4, 353.7), .08, 1.5, SO); g = h.face((-21.5, 351.0), (-23.4, 353.7)); [k_.rect(i * .16, i * .16 + .02, .05, 1.5, (.015, .015, .015), .055) for k_ in (g, h.face((-23.4, 353.7), (-21.5, 351.0))) for i in range(1, 20)]
haek(h, (-23.5, 353.9), (-25.2, 356.8), .9, 1.9, 15, (.085, .115, .022), 26); haek(h, (-25.3, 357.0), (-29.4, 364.0), .9, .85, 16, (.050, .085, .022), 24)
p = (-20.05, 347.75); K = lambda r_, n=8: [(p[0] + r_ * math.cos(2 * math.pi * i / n), p[1] + r_ * math.sin(2 * math.pi * i / n)) for i in range(n)]
h.block(K(.10), 0, .8, SO, SO); h.block(K(.05), .8, 2.75, SO, SO); h.block(K(.16), 2.6, 2.7, SO, SO); f = h.face((p[0] - .32, p[1]), (p[0] + .32, p[1])); f.box(0, .64, 2.42, 2.47, SO, .025, -.025)
for a_, b_, c_, u, v in ((.12, .21, (.62, .56, .40), 2.8, 3.3), (.27, .10, SO, 3.3, 3.5), (.10, .03, SO, 3.5, 3.75)):
    A, B_ = K(a_, 6), K(b_, 6); [h.quad([(*A[i], u), (*A[(i + 1) % 6], u), (*B_[(i + 1) % 6], v), (*B_[i], v)], c_) for i in range(6)]
h.parts.append(Point(p).buffer(.12)); slut(h)
h = ny('Engvej 16, bagsiden'); q = Q((-1.7, 355.4), (10.2, 354.9)); f, r, b, l = F = mur(h, q, 0, 11.9, 0, 8.5, 0, 2.8, HV); sadel(h, q, 0, 11.9, 0, 8.5, 2.8, 3.8, ROT, 's', HV, .12); vin(f, (2, 10.4), .9, 2.0, 1.1, 2, 3, W); vin(b, (1.6, 4, 8, 10.4), .9, 2.0, 1.1, 2, 3, W); doer(b, 6, .1, 2.15, 1.0, (.18, .05, .035)); [tag(h, g, x, 3.4, roof=ROT) for g in (f, b) for x in (3.4, 8.6)]; [vin(g, (3.2, 5.3), 3.4, 4.5, .8, 2, 2, W) for g in (r, l)]
q = Q((3.9, 343.2), (6.9, 343.0)); f, r, b, l = F = mur(h, q, 0, 3.0, 0, 12.2, 0, 2.2, HV); sadel(h, q, 0, 3.0, 0, 12.2, 2.2, 1.4, ROT, 'd', HV, .1); vin(l, (2, 5, 8), .9, 1.8, .9, 2, 2, W); vin(r, (2, 5, 8), .9, 1.8, .9, 2, 2, W); slut(h)

# ---- Brodt-way: the white side of the theatre has a plinth and a cooling unit
h = ny('Brodt-way'); f = h.face((45.8, -69.0), (51.9, -64.4)); f.rect(0, f.L - 2.0, 0, .32, (.10, .10, .105), .03); f.box(3.0, 3.85, 3.3, 3.95, (.50, .50, .48), .42, .06); f.rect(3.08, 3.6, 3.36, 3.89, (.13, .13, .13), .43); f.box(3.4, 3.44, 2.5, 3.3, (.55, .55, .54), .1, .04); h.parts = [Point(47, -68.05).buffer(.05)]; slut(h)

OSM = (615804930, 615804743, 615808432, 615808516, 615806563, 615804476, 615805551, 615807892, 615806160, 615806928, 615808808, 615805237, 615804304, 615804185, 615806453, 615807872, 615807139, 615805002, 615804723)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
_v = lambda i: LineString([(round(x, 2), round(y, 2)) for x, y in G._way(i)])
KLASSE = {41498370: 11, 41888490: 12, 688554924: 12, 688554918: 12}                                       # cobbled street and cobbled path
BRO = (112, 105, 98)
PAVED = [(LineString([(-48.0, 249.1), (-46.1, 253.8), (-29.8, 270.2), (1.4, 300.8), (-12.4, 329.9)]).buffer(4.6), BRO), (LineString([(-12.4, 329.9), (-12.1, 335.2), (-13.5, 339.5), (-21.4, 345.7), (-28.7, 356.5), (-33.5, 367)]).buffer(2.2), BRO), (LineString([(1.4, 300.8), (13.2, 305.5), (8.0, 319.5), (3.0, 333.0)]).buffer(1.8), BRO), (Polygon([(-9.5, 334.5), (-6.6, 337.3), (0, 331), (-6.8, 326.4)]), BRO), (Polygon([(-28.9, 353.2), (-31.2, 357.9), (-36.5, 360), (-38, 356), (-33, 350)]), BRO)]
LANES, YARDS, LAWNS, ASFALT = [], [], [], []
NYTRAE = [(-28.8, 338.0, .55), (-31.5, 341.0, .75), (-22.8, 360.2, .34), (-6.3, 334.0, .27), (-7.6, 332.6, .27), (5.5, 312.0, .6), (-19.5, 303.5, .6)]
