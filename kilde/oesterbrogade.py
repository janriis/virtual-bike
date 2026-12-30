# Oesterbrogade east of the railway: from the foot of the bridge to Fromsgade, nos. 5-33 on the north side and nos. 4-20 on the south side.
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Seen: all fronts, the west gable of no. 33, the side of the glass pavilion on the corner of Gedservej.
# Guessed: all backs and rear wings, the east side of no. 33 above the ground floor, the west side of no. 5, the rooms of the pavilion.
import math
from shapely.geometry import Polygon, Point, LineString
import gadehuse as G
from gadehuse import B, GLASS, SLATE, TILE, bar, haek, shop
from strandgade import W, BL_, DG, doer, roer, skorst, lys, bue, buet, rude, braedder, garage
from stald import tag
from vendersgade import sokkel, kam
from voldgade import kurve

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
# s = metres from the east end of the railway bridge, d = metres to the left (north) of the road's centre line
LN = LineString([(452.5, -455.1), (460.2, -463.5), (467.7, -471.1), (485.8, -486.7), (502.9, -499.7), (590.8, -562.8), (618.5, -582.4), (637.7, -596.7), (691.1, -637.0), (710.0, -650.1), (739.9, -671.9)])
def P(s, d):
    a, b = LN.interpolate(max(0, s - 1.5)), LN.interpolate(s + 1.5); p = LN.interpolate(s); L = math.dist((a.x, a.y), (b.x, b.y)); return (p.x - (b.y - a.y) / L * d, p.y + (b.x - a.x) / L * d)
ZB = lambda s: 6.6 * (lambda u: u * u * (3 - 2 * u))(max(0, min(1, (112 - s) / 108)))                 # height of the ramp, as prep_by.py makes it
def hus(n, s0, s1, d0, d1=None, D=8):                                             # a house on the north side (d > 0) or the south side (d < 0); returns house, frame, length and s -> metres along the front
    d1 = d0 if d1 is None else d1; h = ny('Østerbrogade ' + n); a, b = (P(s0, d0), P(s1, d1)) if d0 > 0 else (P(s1, d1), P(s0, d0)); L = math.dist(a, b); k = L / (s1 - s0)
    return h, Q(a, b), L, ((lambda s: (s - s0) * k) if d0 > 0 else (lambda s: (s1 - s) * k))
def strimmel(h, f, V, c, kant, tk=.35):                                          # shaped gable: left edge from foot to top, mirrored about its last point
    m = V[-1][0]; R = [(2 * m - x, z) for x, z in V]; g = h.face(f.p(f.L, 0, -tk)[:2], f.p(0, 0, -tk)[:2])
    for (x0, z0), (x1, z1), (u0, _), (u1, _) in zip(V, V[1:], R, R[1:]):
        if z1 - z0 < .01: continue
        h.quad([f.p(x0, z0, .02), f.p(u0, z0, .02), f.p(u1, z1, .02), f.p(x1, z1, .02)], c); h.quad([g.p(f.L - u0, z0), g.p(f.L - x0, z0), g.p(f.L - x1, z1), g.p(f.L - u1, z1)], c)
    for E in (V, R):
        for (x0, z0), (x1, z1) in zip(E, E[1:]):
            s = .13 if E is V else -.13
            for k in ([f.p(x0, z0 + .04, .1), f.p(x1, z1 + .04, .1), f.p(x1, z1 + .04, -tk - .04), f.p(x0, z0 + .04, -tk - .04)], [f.p(x0, z0 + .04, .1), f.p(x1, z1 + .04, .1), f.p(x1 + s, z1 - .1, .1), f.p(x0 + s, z0 - .04, .1)]): h.quad(k, kant); h.quad(k[::-1], kant)
def fag(f, X, z0, z1, w, nx=2, nz=2, fr=W, s=(.20, .19, .18)): vin(f, X, z0, z1, w, nx, nz, fr, .08, s)
def bagvaerk(h, s0, s1, d0, d1, e, c, r=1.6, roof=TILE):                           # plain rear wing
    q = Q(P(s0, d0), P(s1, d0)); L = math.dist(P(s0, d0), P(s1, d0)); F = mur(h, q, 0, L, 0, d1 - d0, 0, e, c); sadel(h, q, 0, L, 0, d1 - d0, e, r, roof, 'd' if d1 - d0 > L else 's', c, .1)
    for g in F[1:]: vin(g, [2 + i * 3.2 for i in range(int((g.L - 2) / 3.2) + 1) if 2 + i * 3.2 < g.L - .8], .9, 2.1, 1.0, 2, 2, W)

TG, TG2, HV, STUK = B(.265, .105, .060), B(.38, .16, .085), (.64, .60, .52), (.60, .55, .45); SKI = (.050, .052, .056); ZK = (.33, .36, .38)
# ================= nos. 5 and 7: brick with a white ground floor, shaped gables and a corner tower
S0, S1, SM = 75.6, 96.5, 86.9
h, q, L, X = hus('5-7', S0, S1, 7.7, 7.9); D = 10.2; F = f, r, b, l = mur(h, q, 0, L, 0, D, 0, 7.2, TG); sadel(h, q, 0, L, 0, D, 7.2, 5.0, SKI, 's', TG, .12, None)
for g, a, c, k in ((f, 0, X(SM), HV), (f, X(SM), L, (.66, .66, .64)), (l, 0, D, HV)): g.rect(a, c, 0, 3.55, k, .03); g.box(a, c, 3.45, 3.62, k, .1, 0); [g.rect(a, c, z, z + .025, tuple(v * .72 for v in k), .04) for z in (.7, 1.3, 1.9, 2.5, 3.05)]; g.rect(a, c, 0, .35, (.30, .29, .27), .05)
[g.box(-.05, g.L + .05, 6.45, 7.2, HV, .12, 0) or g.box(-.1, g.L + .1, 7.08, 7.25, HV, .26, 0) for g in (f, l)]; [f.box(X(SM) + .25 + i * .55, X(SM) + .4 + i * .55, 6.75, 7.05, (.42, .38, .32), .2, 0) for i in range(17)]
for s, w, n in ((79.65, 1.25, 2), (82.85, 1.75, 3), (85.25, 1.75, 3)): f.rect(X(s) - w / 2, X(s) + w / 2, 3.62, 4.2, STUK, .05); vin(f, [X(s)], 4.2, 5.95, w, n, 2, W, .08); fag(f, [X(s)], 1.2, 2.6, w * .85, n, 2)
[f.poly([(X(s) + .32 * math.cos(math.pi * i / 5) * 1.1 + a, 3.9 + .16 * math.sin(math.pi * i / 5)) for i in range(10)], (.50, .45, .36), .07) for s in (82.85, 85.25) for a in (-.45, .45)]
for s, w, n in ((89.2, 1.7, 3), (92.5, 1.1, 2), (94.75, 1.1, 2)): f.rect(X(s) - w / 2, X(s) + w / 2, 3.62, 4.2, (.55, .53, .48), .04); vin(f, [X(s)], 4.2, 5.9, w, n, 2, W, .08)
fag(f, [X(89.2)], 1.1, 2.6, 1.7, 3); fag(f, [X(92.9)], 1.1, 2.6, 1.5, 2); doer(f, X(95.6), .05, 2.5, .95, (.10, .11, .115), .06, True); f.label(X(94.5), 2.25, .22, .28, .05, '7', '#222222')
def gavl(g, x, w=3.5, z=7.2, top=10.5, c=TG): V = kurve(x - w / 2, z, x - w / 2 + .6, z + 1.6, True) + kurve(x - w / 2 + .6, z + 1.6, x, top, False)[1:]; strimmel(h, g, V, c, HV); buet(g, x, z + .1, z + 1.9, 1.3, 2, 3, W, .55, 8, .07); g.box(x - .75, x + .75, z - .02, z + .1, HV, .14, 0)
def bagtag(g, x, w, z, e, dyb):                                                   # the little roof behind a shaped gable
    a, c = [g.p(x + s * w / 2, z, -.3) for s in (-1, 1)]; t = g.p(x, e, -.3); u = [g.p(x + s * w / 2, z, -dyb * .35) for s in (-1, 1)]; v = g.p(x, e, -dyb); h.slope([a, t, v, u[0]], SKI); h.slope([c, u[1], v, t], SKI)
for g, x in ((f, X(84.2)), (f, X(93.6)), (l, 4.6)): gavl(g, x); bagtag(g, x, 2.9, 8.3, 9.9, 3.0)
[vin(l, (x,), 4.2, 5.95, 1.5, 3, 2, W) or fag(l, [x], 1.2, 2.6, 1.3, 2) for x in (2.0, 4.6, 7.0)]; vin(b, [2 + i * 3.1 for i in range(6)], 4.3, 5.8, 1.1, 2, 2, W); vin(b, [2 + i * 3.1 for i in range(6)], 1.0, 2.4, 1.1, 2, 2, W)
lys(h, f, X(90.0), 7.2, 5.0, D / 2, .42, 1.3, 1.0); skorst(h, f, X(90.6), D / 2, 11.6, 13.3, (.24, .10, .06), .7); [roer(f, X(s), 6.5) for s in (81.4, 87.0, 96.3)]
kam(h, f, [L - .15], 7.2, 5.0, D, (.24, .10, .06), .3)
tx, ty = q(.7, .6); T = [(tx + 1.95 * math.cos(math.radians(22.5 - 45 * i)), ty + 1.95 * math.sin(math.radians(22.5 - 45 * i))) for i in range(8)]                 # the tower
for i in range(8):
    g = h.face(T[(i + 1) % 8], T[i]) if h.face(T[i], T[(i + 1) % 8]).n[0] * (T[i][0] - tx) + h.face(T[i], T[(i + 1) % 8]).n[1] * (T[i][1] - ty) < 0 else h.face(T[i], T[(i + 1) % 8]); m = g.L / 2
    g.rect(0, g.L, 3.5, 10.0, TG); g.rect(0, g.L, 0, 3.5, HV, .01); g.box(0, g.L, 3.45, 3.62, HV, .08, 0); g.rect(m - .42, m + .42, 3.62, 4.2, STUK, .03); g.window(m, 4.2, 5.95, .82, 1, 2, W, .08, .04); buet(g, m, 7.3, 9.1, .8, 1, 3, W, .3, 6, .05); g.window(m, 1.2, 2.6, .75, 1, 2, W, .08, .04); g.box(-.05, g.L + .05, 9.75, 10.05, (.17, .07, .045), .16, 0); [g.box(.1 + j * .37, .25 + j * .37, 9.5, 9.75, (.17, .07, .045), .1, 0) for j in range(4)]
    a, c = [(tx + (p[0] - tx) * 1.14, ty + (p[1] - ty) * 1.14) for p in (g.a, g.p(g.L, 0)[:2])]; a1, c1 = [(tx + (p[0] - tx) * .52, ty + (p[1] - ty) * .52) for p in (g.a, g.p(g.L, 0)[:2])]; h.slope([(*a, 9.98), (*c, 9.98), (*c1, 11.6), (*a1, 11.6)], (.13, .15, .155)); h.slope([(*a1, 11.6), (*c1, 11.6), (tx, ty, 15.2), (tx, ty, 15.2)], (.15, .17, .175))
h.block([(tx - .04, ty - .04), (tx - .04, ty + .04), (tx + .04, ty + .04), (tx + .04, ty - .04)], 15.1, 16.2, (.2, .21, .22), (.2, .21, .22)); h.parts.append(Polygon(T)); slut(h)

# ---- no. 9: yellow house with a recessed balcony
GU = (.50, .31, .055); h, q, L, X = hus('9', 96.6, 102.8, 7.95, 7.95); D = 8.6; F = f, r, b, l = mur(h, q, 0, L, 0, D, 0, 6.1, GU); fladt(h, F, 6.1, (.13, .12, .115), DG)
f.box(X(96.7), X(99.0), 3.75, 5.85, (.16, .10, .03), .02, 0); f.window(X(98.2), 4.0, 5.2, 1.3, 3, 1, (.50, .48, .42), .08, .05); f.box(X(96.6), X(102.8), 3.6, 3.78, (.30, .19, .035), .1, 0); f.rect(X(99.05), X(102.6), 4.35, 5.75, W, .05); [rude(f, X(99.1 + .87 * (i + .5)), 4.4, 5.7, .84, 2, 2, W, .06) for i in range(4)]
[f.window(X(s), 1.75, 2.3, .52, 1, 1, W, .08) for s in (97.75, 98.65)]; fag(f, [X(100.65)], 1.0, 2.45, 1.6, 4, 3); doer(f, X(102.2), .05, 2.1, .8, (.20, .13, .04), .05); sokkel(F, .3); vin(b, (1.6, 4.4), 1, 2.3, 1.2, 2, 2, W); vin(b, (1.6, 4.4), 3.9, 5.2, 1.2, 2, 2, W); skorst(h, f, 3.0, 4.4, 6.1, 7.0, (.24, .16, .06), .5); slut(h)

# ---- no. 11: narrow brick house with a shaped gable and a red arch
h, q, L, X = hus('11', 102.85, 107.75, 7.95, 7.95); D = 9.4; BLAA = (.045, .04, .085); F = f, r, b, l = mur(h, q, 0, L, 0, D, 0, 4.25, TG2); m = L / 2
[h.slope(R_, SKI) for R_ in ([(*q(-.1, -.1), 4.25), (*q(L + .1, -.1), 4.25), (*q(L + .1, 1.7), 7.6), (*q(-.1, 1.7), 7.6)], [(*q(-.1, 1.7), 7.6), (*q(L + .1, 1.7), 7.6), (*q(L + .1, D / 2), 10.2), (*q(-.1, D / 2), 10.2)], [(*q(L + .1, D + .1), 4.25), (*q(-.1, D + .1), 4.25), (*q(-.1, D / 2), 10.2), (*q(L + .1, D / 2), 10.2)])]
for g, s in ((r, 1), (l, -1)): V = [(0, 4.25), (D, 4.25), (D / 2, 10.2), (1.7, 7.6)] if s > 0 else [(0, 4.25), (D, 4.25), (D - 1.7, 7.6), (D / 2, 10.2)]; g.poly(V, (.30, .29, .27), .01)
strimmel(h, f, [(m - 2.0, 4.25), (m - 1.75, 4.5), (m - 1.45, 5.1), (m - 1.25, 5.9), (m - 1.15, 6.7), (m - 1.3, 6.75), (m, 9.3)], TG2, (.21, .085, .05)); rude(f, m, 4.6, 6.15, 1.45, 4, 3, BLAA, .05); f.rect(m - .8, m + .8, 4.45, 4.6, (.25, .1, .06), .08); [f.rect(m - .07 + a, m + .07 + a, 7.2, 8.1 - abs(a), (.05, .03, .025), .03) for a in (-.3, 0, .3)]
f.box(0, L, 4.05, 4.25, (.30, .29, .27), .14, 0); bue(f, m, .3, 3.5, 3.6, (.30, .115, .06), 1.0, .02, 12); bue(f, m, .3, 3.25, 3.15, (.36, .085, .06), .85, .035, 12); [rude(f, m + a, 1.05, 2.4, .85, 2, 3, BLAA, .06) for a in (-1.0, 1.0)]; f.rect(-.0, L, 0, .3, (.08, .05, .045), .03); f.box(m - .13, m + .13, 3.62, 3.92, BL_, .2, .02)
vin(b, (1.3, 3.5), 1, 2.4, 1.0, 2, 2, W); skorst(h, f, .5, D / 2, 9.6, 11.0, (.30, .29, .27), .5); slut(h)

# ---- no. 13: low white house
def lavt(n, s0, s1, d0, d1, D, e, r_, c, roof, X_, dk=(), sk=(), s=.3, gc=None, dc=(.60, .58, .53), wz=(1.05, 2.4), side=None):
    h, q, L, X = hus(n, s0, s1, d0, d1); F = f, r, b, l = mur(h, q, 0, L, 0, D, 0, e, c); sadel(h, q, 0, L, 0, D, e, r_, roof, 's', gc or c, .06 if s0 else .2); sokkel(F, s, (.035, .035, .037)); f.box(0, L, e - .1, e + .04, (.13, .135, .14), .22, .08)
    for k, x, w, *o in X_:
        if k == 'w': fag(f, [X(x)], *wz, w, *(o or (2, 3)))
        else: doer(f, X(x), .05, 2.15, w, o[0] if o else W, .05, True)
    for x, w, *o in dk: tag(h, f, X(x), e + .75, w, 1.35, 3.0, (o + [dc])[0], roof if not o else (.30, .31, .32), -.75)
    [skorst(h, f, X(x), D / 2, e + r_ - .3, e + r_ + .8, cc, .55) for x, cc in sk]; vin(b, [1.6 + i * 2.7 for i in range(int((L - 1.2) / 2.7))], 1.0, 2.2, 1.0, 2, 2, W); return h, f, F, X, L
MG = (.105, .105, .100); BO = (.045, .050, .060)
h, f, F, X, L = lavt('13', 109.5, 120.8, 8.0, 7.95, 7.6, 2.95, 4.2, (.62, .62, .60), MG, [('w', 112.0, 2.0, 4, 3), ('d', 114.5, .95), ('w', 115.95, 1.1), ('w', 117.6, 1.1), ('w', 119.35, 1.1)], [(113.1, 1.6)]); kvist(h, f, X(118.6), 3.75, 2.6, 1.15, 2.6, W, MG, -.8, 4, ZK); roer(f, X(120.6), 2.9); slut(h)
# ---- no. 17: brown rendered block of flats
BR_ = (.265, .205, .115); h, q, L, X = hus('17', 120.85, 134.5, 7.9, 7.65); D = 10.4; F = f, r, b, l = mur(h, q, 0, L, 0, D, 0, 10.2, BR_); sadel(h, q, 0, L, 0, D, 10.2, 4.4, (.33, .10, .045), 's', B(.42, .32, .17), .1); [g.rect(0, g.L, 0, 10.2, B(.42, .32, .17), .01) for g in (r, l)]; f.rect(0, L, 0, 3.35, (.50, .49, .47), .015); [f.poly([(a, 3.35), (a + 2.3, 3.35), (a + 1.5, 3.7), (a + .6, 3.6)], (.50, .49, .47), .015) for a in (.2, 3.4, 6.8)]
for z0, z1 in ((1.15, 2.55), (4.4, 5.8), (7.35, 8.75)):
    for s, w, n in ((124.2, 3.55, 3), (129.2, 1.8, 2)) + (((132.5, 1.8, 2),) if z0 > 3 else ()): fag(f, [X(s)], z0, z1, w, n, 1)
f.rect(X(132.0), X(134.3), 0, 2.85, (.055, .053, .05), .03); [f.rect(X(132.1) + i * .16, X(132.1) + i * .16 + .03, 0, 2.75, (.20, .20, .20), .07) for i in range(14)]; f.box(0, L, 10.05, 10.25, (.12, .11, .10), .3, 0); [roer(f, X(s), 10.1) for s in (121.1, 134.3)]
for s, w in ((123.4, 2.4), (126.2, 2.1), (129.3, 2.0), (132.5, 2.1)): kvist(h, f, X(s), 10.65, w, 1.35, 1.9, W, (.10, .085, .08), -.35, 2, (.10, .055, .04))
[f.box(X(130.2) - .35, X(130.2) + .35, 9.4 + i * .28, 9.44 + i * .28, BL_, .3, .05) for i in range(4)]; skorst(h, f, X(128.4), D / 2, 14.2, 15.6, (.40, .30, .16), .8); [vin(b, (2, 5, 8.6, 11.6), z, z + 1.3, 1.4, 2, 1, W) for z in (1.2, 4.4, 7.35)]; bagvaerk(h, 121.8, 125.8, 18.3, 25.6, 3.0, TG2); slut(h)
# ---- nos. 19-29: a row of low houses
h, f, F, X, L = lavt('19-21', 134.5, 145.0, 7.65, 7.6, 7.8, 3.0, 4.3, (.44, .37, .335), BO, [('w', 136.15, 1.6, 2, 3), ('d', 140.25, .85), ('w', 141.7, 1.75, 3, 3)], [(137.0, 1.6), (142.4, 1.6)]); bagvaerk(h, 135.3, 145.6, 25.5, 31, 2.8, (.45, .43, .38)); slut(h)
h, f, F, X, L = lavt('23-25', 145.0, 156.0, 7.6, 7.5, 7.8, 3.0, 4.3, (.57, .40, .15), BO, [('w', 146.0, .95), ('w', 147.9, .95), ('d', 149.7, .95), ('w', 151.55, .95), ('w', 153.4, .95), ('d', 155.2, .95)], [(146.9, 1.55), (150.5, 1.55), (153.8, 1.55)]); [roer(f, X(s), 2.9) for s in (145.15, 155.9)]; slut(h)
OR_ = (.42, .125, .045); h, f, F, X, L = lavt('27', 156.0, 161.2, 7.5, 7.4, 7.8, 3.3, 4.0, (.52, .39, .17), OR_, [('d', 156.8, .8), ('w', 158.9, 1.9, 4, 3), ('d', 160.7, .75)]); kvist(h, f, X(158.6), 3.35, 4.2, 1.75, 2.8, (.60, .59, .55), (.35, .12, .05), -.12, 4, (.60, .57, .50)); [f.rect(x - .06, x + .06, 3.4, 5.05, (.055, .045, .04), -.06) for x in (X(156.65), X(157.25), X(160.0), X(160.6))]; slut(h)
h, f, F, X, L = lavt('29', 161.2, 166.8, 7.4, 7.3, 7.8, 3.15, 4.3, (.60, .43, .15), OR_, [('w', 161.95, .95), ('w', 163.25, .95), ('w', 164.55, .95), ('d', 166.0, .9)]); kvist(h, f, X(163.4), 3.95, 4.0, 1.5, 2.6, W, ZK, -.7, 3, (.25, .26, .265)); bagvaerk(h, 162.0, 165.3, 15.2, 24.5, 2.8, TG2); slut(h)
# ---- no. 31: lavender-grey house with a flat roof
LA = (.385, .39, .485); h, q, L, X = hus('31', 166.8, 179.0, 7.3, 7.05); F = f, r, b, l = mur(h, q, 0, L, 0, 8.2, 0, 6.3, LA); fladt(h, F, 6.3, (.16, .16, .17), DG); f.box(0, L, 3.45, 3.62, (.50, .50, .56), .05, 0); sokkel(F, .2, (.25, .25, .30))
fag(f, [X(s) for s in (169.1, 173.0, 176.7)], 4.1, 5.75, 1.75, 2, 1); fag(f, [X(169.0)], 1.05, 2.65, 2.6, 2, 1); fag(f, [X(173.2)], 1.05, 2.65, 1.3, 1, 1); fag(f, [X(175.9)], 1.05, 2.65, 1.3, 1, 1); doer(f, X(177.9), .05, 2.65, 1.35, W, .06, True); vin(b, (2, 5, 8.5), 1.1, 2.5, 1.2, 2, 1, W); vin(b, (2, 5, 8.5), 4.1, 5.5, 1.2, 2, 1, W); skorst(h, f, X(171.3), 4.0, 6.3, 7.7, (.23, .15, .10), .5); slut(h)
# ================= no. 33: red-brick block on the corner of Oestre Alle
RO = B(.42, .165, .080); SO = (.050, .045, .042); h = ny('Østerbrogade 33'); R33 = [P(179.0, 7.05), P(198.4, 6.35), P(200.5, 8.0), P(201.0, 16.8), P(179.0, 16.6)]; E = 12.9
F = [h.face(R33[i], R33[(i + 1) % 5]) for i in range(5)]; f, c_, e_, b, l = F; h.parts.append(Polygon(R33)); [g.rect(0, g.L, 0, E, RO) for g in F]; l.rect(0, l.L, 0, E, (.34, .335, .33), .01); m0, m1 = P(179.0, 11.8), P(195.5, 11.6)
h.slope([(*R33[0], E), (*R33[1], E), (*m1, 17.2), (*m0, 17.2)], TILE); h.slope([(*R33[1], E), (*R33[2], E), (*m1, 17.2), (*m1, 17.2)], TILE); h.slope([(*R33[2], E), (*R33[3], E), (*m1, 17.2), (*m1, 17.2)], TILE); h.slope([(*R33[3], E), (*R33[4], E), (*m0, 17.2), (*m1, 17.2)], TILE); l.poly([(0, E), (l.L, E), (l.L / 2, 17.2)], (.34, .335, .33), .01)
l.label(l.L / 2 - .4, 10.6, 6.0, 1.0, .03, 'oktantal', '#4a4b50'); l.label(l.L / 2 - .4, 9.3, 6.6, 1.0, .03, 'efter behov', '#4a4b50')
for g in (f, c_, e_): g.box(-.04, g.L + .04, E - .15, E + .08, (.10, .09, .085), .3, 0); g.rect(0, g.L, 3.55, 3.7, SO, .03); g.rect(0, g.L, 0, .3, (.13, .06, .045), .03)
X = lambda s: (s - 179.0) * f.L / 19.4
for z0, z1 in ((4.75, 6.25), (7.7, 9.2), (10.65, 12.15)):
    for s, w in ((182.0, 3.0), (186.4, 3.0), (193.3, 2.7), (196.6, 2.7)): f.rect(X(s) - w / 2 - .08, X(s) + w / 2 + .08, z0 - .1, z0, SO, .06); f.window(X(s), z0, z1, w, 4, 1, W, .1)
    c_.rect(c_.L / 2 - .85, c_.L / 2 + .85, z0 - .1, z1 + .1, SO, .02); c_.window(c_.L / 2, z0, z1, 1.5, 2, 1, W, .1); e_.window(1.5, z0, z1, 1.3, 2, 1, W, .1); vin(b, (2.5, 6.5, 11, 15.5, 19.5), z0, z1, 1.6, 2, 1, W)
for s, w in ((180.9, 2.0), (183.9, 2.0), (187.0, 2.0), (192.2, 1.9), (194.6, 1.9), (197.0, 2.1)): f.rect(X(s) - w / 2 - .14, X(s) + w / 2 + .14, 1.0, 2.75, SO, .02); f.window(X(s), 1.15, 2.6, w, 3, 1, W, .1)
c_.rect(c_.L / 2 - .9, c_.L / 2 + .9, 1.0, 2.75, SO, .02); c_.window(c_.L / 2, 1.15, 2.6, 1.55, 2, 1, W, .1); x = X(189.9); f.rect(x - .75, x + .75, 3.2, 12.5, W, .05); [f.rect(x - .68 + i * .47, x - .68 + i * .47 + .42, 3.3 + j * 1.53, 3.3 + j * 1.53 + 1.46, GLASS, .07) for i in range(3) for j in range(6)]; f.box(x - 1.0, x + 1.0, 2.9, 3.05, BL_, .6, 0); doer(f, x, .1, 2.75, 1.05, (.15, .075, .045), .06, True); roer(f, f.L - .25, 12.6)
for s, w in ((182.0, 3.2), (186.8, 3.6), (193.0, 3.4), (196.4, 2.2)): kvist(h, f, X(s), 13.35, w, 1.45, 2.4, (.55, .58, .58), ZK, -.4, 4, ZK)
t = [e_.p(5.4, 0, 0)[:2], e_.p(5.4, 0, .95)[:2], e_.p(8.6, 0, .95)[:2], e_.p(8.6, 0, 0)[:2]]; g = h.face(t[1], t[2]); [k.rect(0, k.L, 3.3, 12.6, RO) for k in (g, h.face(t[0], t[1]), h.face(t[2], t[3]))]; h.lid(t[::-1], 12.6, DG, True); [g.window(1.6, z, z + 1.45, 2.7, 4, 1, W, .1) for z in (4.75, 7.7, 10.65)]; e_.rect(5.8, 8.2, .05, 2.4, (.26, .15, .08), .05); [e_.rect(a, a + .95, .3, 2.25, GLASS, .07) for a in (5.95, 7.1)]
f.label(X(198.0) - .35, 3.15, .9, .19, .05, 'Østerbrogade', '#ffffff', '#20264d'); e_.label(.75, 3.15, .8, .19, .05, 'Østre Alle', '#ffffff', '#20264d'); slut(h)

# ================= south side: no. 4, the old brick house by the sugar factory
T4 = B(.27, .11, .065); K4 = (.115, .055, .038); h, q, L, X = hus('4', 173.7, 190.7, -7.2, -7.4); D = 10.4; F = f, r, b, l = mur(h, q, 0, L, 0, D, 0, 7.5, T4); valm(h, q, 0, L, 0, D, 7.5, 3.2, (.30, .10, .05), .35, 4.6)
for g in F: g.box(-.03, g.L + .03, 7.0, 7.5, K4, .12, 0); [g.box(.1 + i * .42, .3 + i * .42, 6.75, 7.0, K4, .08, 0) for i in range(int(g.L / .42))]; g.rect(0, g.L, 0, .35, (.17, .16, .15), .05)
def v4(g, x, z0, z1, w): g.box(x - w / 2 - .12, x + w / 2 + .12, z0 - .22, z0 - .06, K4, .08, 0); bue(g, x, z0, z1 + .3, w + .3, K4, .32, .02, 8); buet(g, x, z0, z1, w, 2, 2, W, .14, 8, .05)
for s, w in ((188.1, 1.55), (184.35, 1.0), (182.2, .98), (176.65, .95), (174.75, .95)): v4(f, X(s), 4.55, 6.2, w); v4(f, X(s), 1.2, 2.95, w)
x = X(179.35); t = mur(h, q, x - 1.6, x + 1.6, -.22, 3, 0, 7.6, T4)[0]; m = 1.6; t.poly([(0, 7.6), (3.2, 7.6), (1.6, 9.5)], T4); [h.slope(R_, (.30, .10, .05)) for R_ in ([(*q(x - 1.85, -.4), 7.35), (*q(x, -.4), 9.6), (*q(x, 4.2), 9.6), (*q(x - 1.85, .3), 7.35)], [(*q(x, -.4), 9.6), (*q(x + 1.85, -.4), 7.35), (*q(x + 1.85, .3), 7.35), (*q(x, 4.2), 9.6)])]
v4(t, m, 4.65, 6.3, .95); t.poly([(m + .22 * math.cos(math.pi * i / 5), 8.25 + .22 * math.sin(math.pi * i / 5)) for i in range(10)], GLASS, .04); bue(t, m, .3, 3.35, 1.75, K4, .32, .02, 8); doer(t, m, .35, 2.65, 1.35, (.52, .50, .46), .06); t.window(m, 2.7, 3.1, 1.35, 4, 2, (.45, .44, .42), .05, .06); t.box(m - .85, m + .85, 0, .3, (.33, .32, .30), .5, 0); [roer(t, a, 7.3, (.09, .09, .09)) for a in (.1, 3.1)]
[v4(g, a, z, z + 1.7, 1.0) for g in (l, r) for a in (2.3, 5.2, 8.1) for z in (1.2, 4.55)]; vin(b, (2.2, 5.2, 8.5, 11.6, 14.6), 1.2, 2.9, 1.0, 2, 2, W); vin(b, (2.2, 5.2, 8.5, 11.6, 14.6), 4.55, 6.2, 1.0, 2, 2, W); skorst(h, f, X(183.4), 5.2, 10.2, 11.8, (.20, .085, .05), .8)
q2 = Q(P(173.7, -8.0), P(168.4, -8.0)); F2 = mur(h, q2, 0, 5.3, 0, 7, 0, 3.7, T4); fladt(h, F2, 3.8, (.30, .30, .29), DG); G._ring(F2[0], 1.8, 1.9, .42, K4, .03); F2[0].poly([(1.8 + .3 * math.cos(math.pi * i / 6), 1.9 + .3 * math.sin(math.pi * i / 6)) for i in range(12)], GLASS, .05); F2[0].rect(3.6, 5.3, 1.2, 3.6, (.07, .10, .035), .06); slut(h)

# ---- the glass pavilion on the corner of Gedservej (Medina Foodhouse)
h = ny('Medina Foodhouse'); M_ = [P(243.3, -13.6), P(232.6, -9.7), P(225.9, -26.8), P(235.1, -30.3), P(241.0, -26.0), P(243.3, -21)]; h.parts.append(Polygon(M_)); GF = (.40, .40, .385); GN = (.045, .11, .07); FA = [h.face(M_[i], M_[(i + 1) % 6]) for i in range(6)]
for i, g in enumerate(FA):
    g.rect(0, g.L, 0, 3.4, (.09, .09, .09)); g.box(-.05, g.L + .05, 2.75, 3.4, GF, .28, 0)
    if i in (0, 1):
        n = max(3, round(g.L / 2.1)); w = g.L / n; g.rect(0, g.L, 0, 2.75, (.52, .53, .52), .03); [h.glass([g.p(j * w + .07, .6, .06), g.p((j + 1) * w - .07, .6, .06), g.p((j + 1) * w - .07, 2.65, .06), g.p(j * w + .07, 2.65, .06)], 'restaurant', (.1 + .2 * (j % 4), .08, .3 + .2 * (j % 4), .74)) for j in range(n)]; g.rect(.05, g.L - .05, .12, .5, GN, .06); [g.rect(j * w + .25, (j + 1) * w - .25, .75, 2.4, GN, .075) for j in ((3, 5) if i else ())]
h.lid(M_, 3.38, DG, True); FA[1].label(5.0, 3.08, 4.2, .4, .31, 'Medina Foodhouse', '#f4f4f0'); FA[0].label(FA[0].L / 2, 3.08, 3.6, .36, .31, 'Medina Foodhouse', '#f4f4f0'); d_ = FA[0]; d_.rect(4.6, 6.4, .05, 2.6, (.08, .09, .09), .08); [d_.rect(a, a + .78, .3, 2.45, GLASS, .1) for a in (4.68, 5.54)]
c0 = P(236.5, -19); h.block([(c0[0] - .5, c0[1] - .5), (c0[0] - .5, c0[1] + .5), (c0[0] + .5, c0[1] + .5), (c0[0] + .5, c0[1] - .5)], 3.4, 4.2, ZK, ZK); slut(h, ('Medina', 'mad', 'restaurant', d_.p(5.5, 0, 2)[:2]))

# ---- nos. 6-10: brick row with round bays, brown plaster bands and Genbrugsboersen
R6 = B(.33, .145, .080); BU = (.105, .060, .055); h, q, L, X = hus('6-10', 243.5, 280.6, -8.0, -7.6); D = 9.4; F = f, r, b, l = mur(h, q, 0, L, 0, D, 0, 8.8, R6); sadel(h, q, 0, L, 0, D, 8.8, 4.6, TILE, 's', R6, .12)
GH, GU6 = (.50, .50, .515), B(.62, .55, .42); [g.rect(0, g.L, 0, 8.8, c, .012) or g.poly([(0, 8.8), (g.L, 8.8), (g.L / 2, 13.4)], c, .012) for g, c in ((r, GH), (l, GU6))]
f.box(-.05, L + .05, 8.35, 8.8, (.13, .10, .085), .3, 0); f.box(0, L, 8.0, 8.2, (.17, .075, .05), .06, 0); f.rect(0, L, 0, .55, (.25, .23, .21), .05); [f.rect(.3 + (i * .61) % L, .3 + (i * .61) % L + .4, .08 + .22 * (i % 2), .27 + .22 * (i % 2), c, .06) for i, c in enumerate([(.33, .28, .25), (.18, .18, .19), (.29, .22, .19)] * 19) if .3 + (i * .61) % L + .4 < L and i < 58]
for s0, s1 in ((261.9, 270.0), (274.9, 280.6)): f.rect(X(s1), X(s0), .55, 4.0, BU, .03); [f.rect(X(b_), X(a), .55, 3.35, R6, .045) for a, b_ in (((262.6, 264.7), (265.0, 266.1), (266.6, 269.3)) if s0 < 270 else ((275.6, 280.0),))]; f.box(X(s1), X(s0), 4.0, 4.22, (.10, .085, .075), .34, 0)
for s, w, n in ((263.6, 1.75, 3), (268.0, 1.75, 3), (276.4, 1.25, 2), (278.7, 1.75, 3)): fag(f, [X(s)], 1.35, 3.0, w, n, 2, W, (.20, .09, .055))
for s, u in ((260.45, 0), (271.1, 0), (273.6, 1)): bue(f, X(s), .1, 3.5, 1.55, (.20, .175, .15), .6, .05, 8); bue(f, X(s), .1, 3.2, 1.15, (.14, .10, .085), .45, .07, 8); doer(f, X(s), .15, 2.55, 1.0, W, .09, True); [f.box(X(s) + a - .16, X(s) + a + .16, 2.2, 2.75, (.24, .21, .18), .22, 0) for a in (-.75, .75)]; u and buet(f, X(s), 2.6, 3.15, 1.0, 4, 1, W, .3, 8, .09)
f.rect(X(259.4), X(243.55), 0, 4.0, (.66, .66, .65), .05); f.box(X(259.4), X(243.55), 3.95, 4.2, (.10, .085, .075), .36, 0); shop(h, f, X(254.6), X(243.9), 'genbrug', None, BL_, .3, 2.8, .72); f.rect(X(258.6), X(255.0), .05, 2.85, BL_, .07); [f.rect(X(a), X(a - 1.6), .3, 2.7, (.10, .11, .11), .09) for a in (258.45, 256.7)]
f.label(X(248.6), 3.42, 7.0, .72, .09, 'Genbrugsbørsen', '#1f5a44'); f.poly([(X(253.3) + .85 * math.cos(math.pi * i / 8), 3.42 + .38 * math.sin(math.pi * i / 8)) for i in range(16)], (.17, .50, .09), .09)
for s in (256.9, 267.3, 275.6):                                                  # round bays with a gablet above
    x = X(s); V = [(x + 1.35 * math.cos(math.pi * i / 6), .95 * math.sin(math.pi * i / 6)) for i in range(7)][::-1]
    for k, z0, z1, c in ((.72, 4.2, 4.5, K4), (.88, 4.5, 4.8, K4), (1, 4.8, 8.75, R6), (1.08, 8.6, 8.95, K4)):
        for (a, o), (a1, o1) in zip(V, V[1:]):
            g = h.face(f.p(x + (a - x) * k, 0, o * k + .02)[:2], f.p(x + (a1 - x) * k, 0, o1 * k + .02)[:2]); g.rect(0, g.L, z0, z1, c)
            if k == 1: g.window(g.L / 2, 5.45, 7.45, g.L * .93, 1, 3, W, .07, .03)
        h.lid([f.p(x + (a - x) * k, 0, o * k + .02)[:2] for a, o in V][::-1], z1, K4, True); U = [f.p(x + (a - x) * k, z0, o * k + .02) for a, o in V]; [h.quad([U[0], U[i + 1], U[i], U[i]], K4) for i in range(1, 6)]
    tk = h.face(f.p(x - 1.55, 0, -.05)[:2], f.p(x + 1.55, 0, -.05)[:2]); tk.poly([(0, 8.8), (3.1, 8.8), (3.1, 10.3), (1.55, 11.9), (0, 10.3)], R6); buet(tk, 1.55, 9.2, 10.6, 1.3, 2, 2, W, .3, 8, .05)
    for u in (-1, 1): k_ = h.face(f.p(x + u * 1.55, 0, -.05)[:2], f.p(x + u * 1.55, 0, -3)[:2]) if u > 0 else h.face(f.p(x + u * 1.55, 0, -3)[:2], f.p(x + u * 1.55, 0, -.05)[:2]); k_.rect(0, k_.L, 8.8, 10.3, R6); S_ = [f.p(x + u * 1.75, 10.1, .12), f.p(x, 11.98, .12), f.p(x, 11.98, -3.6), f.p(x + u * 1.75, 10.1, -2.2)]; h.slope(S_ if u < 0 else S_[::-1], TILE)
for s, w, n in ((248.2, 1.75, 3), (253.0, 1.75, 3), (263.4, 1.75, 3), (279.1, 1.7, 3)): fag(f, [X(s)], 5.45, 7.35, w, n, 2, W, (.17, .075, .05))
buet(f, X(260.45), 5.6, 7.2, .75, 1, 2, W, .1, 6, .05); fag(f, [X(271.2)], 4.75, 6.3, 1.15, 2, 2, W, (.17, .075, .05)); fag(f, [X(271.2)], 7.2, 7.8, 1.15, 2, 1, W, (.17, .075, .05)); [roer(f, X(s), 8.3) for s in (244.0, 251.0, 262.0, 270.1, 272.4, 280.3)]
[kvist(h, f, X(s), 9.4, 1.7, 1.45, 2.2, W, ZK, -.5, 3, ZK) for s in (246.2, 250.6, 263.2, 279.0)]; [skorst(h, f, X(s), D / 2, 13.0, 14.3, (.25, .10, .06), .8) for s in (261.2, 271.6)]; [vin(b, [2 + i * 3.4 for i in range(11)], z, z + 1.6, 1.2, 2, 2, W) for z in (1.2, 5.5)]
slut(h, ('Genbrugsbørsen', 'genbrug', 'second_hand', f.p(X(248), 0, 2)[:2]))

# ---- nos. 12-20: low houses down to Fromsgade
GG = B(.27, .265, .25); h, f, F, X, L = lavt('12', 284.4, 290.0, -6.3, -6.3, 7.4, 3.3, 3.9, GG, (.31, .085, .055), [('d', 289.0, 1.0), ('w', 287.0, .95, 2, 3), ('w', 285.4, .95, 2, 3)]); lys(h, f, X(289.2), 3.3, 3.9, 3.7, .55, .8, .9); F[1].rect(0, F[1].L, 0, 3.3, (.56, .57, .57), .01); slut(h)
h = ny('Østerbrogade 12, lågen'); g = h.face(P(291.5, -6.4), P(290.05, -6.4)); braedder(g, 0, g.L, 0, 1.9, (.20, .155, .11), (.12, .09, .065), .19); g2 = h.face(P(290.05, -6.44), P(291.5, -6.44)); g2.rect(0, g2.L, 0, 1.9, (.20, .155, .11)); h.parts = [LineString([P(291.5, -6.4), P(290.05, -6.4)]).buffer(.06)]; slut(h)
h, f, F, X, L = lavt('14', 291.5, 297.8, -6.2, -6.2, 8.4, 3.35, 4.1, (.60, .42, .13), (.045, .060, .085), [('d', 297.0, 1.0), ('w', 294.8, .95, 2, 3), ('w', 292.8, .95, 2, 3)], [(293.3, 1.45, (.05, .052, .056))]); [f.rect(X(s) - .55, X(s) + .55, .95, 1.03, (.30, .10, .06), .08) for s in (294.8, 292.8)]; slut(h)
h, f, F, X, L = lavt('16', 297.8, 304.4, -6.2, -6.2, 8.4, 3.35, 4.1, GG, (.075, .080, .060), [('w', 303.0, .95, 1, 1), ('w', 301.1, .95, 1, 1), ('w', 299.2, .95, 1, 1)], (), [(298.4, (.25, .21, .16))]); [lys(h, f, X(s), 3.35, 4.1, 4.2, .5, .9, .8) for s in (301.6, 299.6)]; kam(h, f, [L], 3.35, 4.1, 8.4, (.27, .12, .07), .3); slut(h)
h = ny('Østerbrogade 16, garagen'); q = Q(P(307.6, -6.4), P(304.45, -6.4)); L = 3.15; GR = (.43, .43, .42); F = mur(h, q, 0, L, 0, 6, 0, 2.95, GR); fladt(h, F, 2.95, (.36, .36, .35), DG); braedder(F[0], .5, 2.8, .05, 2.2, (.47, .47, .46), (.33, .33, .32), .3); F[0].rect(1.64, 1.67, .05, 2.2, (.2, .2, .2), .04); t = mur(h, q, .1, 3.05, 2.4, 8, 2.9, 3.3, (.21, .14, .09)); sadel(h, q, .1, 3.05, 2.4, 8, 3.3, 2.1, (.07, .075, .06), 'd', (.21, .14, .09), .12); t[0].window(1.6, 3.3, 4.3, .7, 1, 1, W); slut(h)
h, f, F, X, L = lavt('18', 307.65, 314.1, -6.0, -6.2, 8.2, 3.35, 4.0, (.62, .62, .61), (.075, .080, .055), [('d', 313.1, 1.0), ('w', 311.0, .95, 1, 1), ('w', 308.95, .95, 1, 1)]); slut(h)
h = ny('Østerbrogade 20'); GL = (.39, .37, .365); R2 = [P(320.3, -6.2), P(314.1, -6.2), P(314.1, -14.6), P(321.8, -14.6), P(322.3, -7.9)]; h.parts.append(Polygon(R2)); F = [h.face(R2[i], R2[(i + 1) % 5]) for i in range(5)]; c2 = P(318.0, -10.4); MT = (.29, .095, .045)
for i, g in enumerate(F):
    g.rect(0, g.L, 0, 4.5, GL); g.box(-.05, g.L + .05, 4.2, 4.5, (.33, .31, .30), .2, 0); g.rect(0, g.L, 0, .35, (.22, .215, .21), .03); a, c = g.a, g.p(g.L, 0)[:2]; A1, C1 = [(c2[0] + (p[0] - c2[0]) * .84, c2[1] + (p[1] - c2[1]) * .84) for p in (a, c)]; h.slope([(*a, 4.45), (*c, 4.45), (*C1, 7.0), (*A1, 7.0)], MT); h.slope([(*A1, 7.0), (*C1, 7.0), (*c2, 7.8), (*c2, 7.8)], (.10, .10, .10))
f = F[0]; fag(f, [1.8], 1.35, 2.95, 1.7, 4, 1); fag(f, [4.7], 1.35, 2.95, 1.6, 4, 1); F[4].window(F[4].L / 2, 1.35, 2.95, 1.0, 2, 1, W); kvist(h, f, 3.4, 4.75, 1.6, 1.75, 1.6, W, (.24, .23, .22), -.15, 2, (.30, .28, .27)); F[1].rect(0, F[1].L, 3.3, 4.5, (.30, .30, .30), .01); vin(F[3], (1.8, 4.6), 1.35, 2.95, 1.2, 2, 1, W); skorst(h, f, 3.6, 4.4, 7.2, 8.9, (.27, .11, .065), .7); slut(h)

# ================= the ramp: guard rails, railing towards the lower street, wire fence, lamps
ST = (.36, .385, .40)
def skinne(h, s0, s1, d, bars, posts, zp, c=ST, step=3.0, solid=False, z=ZB):      # rails that follow the slope; bars = (z0, z1), posts every step metres
    n = max(1, round((s1 - s0) / step)); V = [s0 + (s1 - s0) * i / n for i in range(n + 1)]
    for a, b_ in zip(V, V[1:]):
        p0, p1 = P(a, d), P(b_, d)
        for u, v in bars: k = [(*p0, z(a) + u), (*p1, z(b_) + u), (*p1, z(b_) + v), (*p0, z(a) + v)]; h.quad(k, c); h.quad(k[::-1], c)
    for a in V[::max(1, posts)]: p = P(a, d); w = .05; h.block([(p[0] - w, p[1] - w), (p[0] - w, p[1] + w), (p[0] + w, p[1] + w), (p[0] + w, p[1] - w)], max(0, z(a) - .3), z(a) + zp, c, c)
    if solid: h.parts += [LineString([P(a, d + math.copysign(.7, d)) for a in V]).buffer(.05)]                   # collisions work in cells of 1 m: a little behind the rail, so that the cycle track stays free
def tremmer(h, s0, s1, d, z0, z1, gab=.17, c=ST):
    for i in range(int((s1 - s0) / gab)): a = s0 + i * gab; p, p1 = P(a, d), P(a + .035, d); z = ZB(a); k = [(*p, z + z0), (*p1, z + z0), (*p1, z + z1), (*p, z + z1)]; h.quad(k, c); h.quad(k[::-1], c)
h = ny('Østerbrogade, rækværket på rampen'); skinne(h, 66, 132, 6.15, ((.12, .17), (1.0, 1.06)), 1, 1.08, ST, 2.75, True); tremmer(h, 66, 132, 6.15, .15, 1.02); skinne(h, 14, 62, 6.2, ((.10, .14), (1.0, 1.05)), 1, 1.08, ST, 2.8); h.foot = None; slut(h)
h = ny('Østerbrogade, autoværnet'); [skinne(h, s0, s1, d, ((.42, .52), (.52, .62), (.62, .74)), 1, .7, (.42, .44, .45), 3.0) for s0, s1, d in ((68, 136, 4.0), (6, 52, -6.2))]; h.parts = [Point(P(100, 6.15)).buffer(.06)]; slut(h)
def traad(n, s0, s1, d, zt, c, step, seg=1, kant=False):                         # wire fence: posts, top rail and a coarse mesh
    h = ny(n); skinne(h, s0, s1, d, ((zt - .05, zt),) + (((.1, .15),) if kant else ()), 1, zt + .03, c, step, True)
    m = int((s1 - s0) / .42)
    for i in range(m):
        a = s0 + i * .42
        for u, v in ((a, a + .84), (a + .84, a)):
            if max(u, v) > s1: continue
            p, p1 = P(u, d), P(v, d); k = [(*p, ZB(u) + .1), (*p1, ZB(v) + zt - .05), (*p1, ZB(v) + zt - .035), (*p, ZB(u) + .115)]; h.quad(k, c); h.quad(k[::-1], c)
    slut(h)
traad('Østerbrogade, trådhegnet', 53, 164, -6.6, 1.15, (.33, .36, .37), 2.9)
def paneler(n, s0, s1, d): h = ny(n); skinne(h, s0, s1, d, ((.12, .18), (1.4, 1.46)), 1, 1.55, BL_, 2.4, True, lambda s: 0); tremmer(h, s0, s1, d, .12, 1.42, .34, BL_); slut(h)
paneler('Østerbrogade 4, hegnet', 191.0, 203.0, -7.4); paneler('Østerbrogade 4, hegnet mod parken', 164.2, 168.3, -8.0)
def lampe(n, s, d, hh=8.0):
    h = ny('Østerbrogade, lampe %d' % n); x, y = P(s, d); z = ZB(s) if d < 6 else 0; c = (.35, .37, .38); m = 8; ring = lambda a, b_, r: [(a + r * math.cos(-2 * math.pi * i / m), b_ + r * math.sin(-2 * math.pi * i / m)) for i in range(m)]
    h.block(ring(x, y, .09), max(0, z - .3), z + 1.3, c, c); h.block(ring(x, y, .055), z + 1.3, z + hh, c, c); t = P(s, d - math.copysign(1.1, d)); f = h.face((x, y), t); f.box(0, f.L, z + hh - .06, z + hh + .02, c, .04, -.04); h.block(ring(*t, .27), z + hh - .22, z + hh - .02, (.20, .21, .22), c); h.lid(ring(*t, .24), z + hh - .23, (.75, .74, .68), True); h.parts = [Point(P(s, d + math.copysign(1 if abs(d) < 6 else 0, d))).buffer(.1)]; slut(h)
for i, (s, d) in enumerate(((22, 5.8), (62, 5.8), (90, 5.8), (117, 5.8), (159, 5.9), (197, 5.6), (36, -5.8), (70, -6.8), (104, -6.8), (140, -6.8), (206, -7.6), (217, 7.4), (246, 6.9), (283, 6.9), (312, 6.9))): lampe(i + 1, s, d)

# ---- hedge and wire fence round the park on the corner of Oestre Alle
h = ny('Østerbrogade, hækken ved parken'); [haek(h, P(a, 8.6), P(min(a + 14, 309), 8.6), 1.3, 1.65 + .12 * (i % 3), 300 + i, ((.075, .080, .022), (.090, .078, .024))[i % 2], 9) for i, a in enumerate(range(222, 309, 14))]; slut(h)
traad('Østerbrogade, hegnet ved parken', 222, 309, 7.75, 1.2, (.33, .36, .37), 2.9)
OSM = (614429160, 614431386, 454207185, 614429642, 614428677, 614428202, 614430405, 614427183)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
SLID = (84, 82, 78); FLI = (118, 113, 105)
LAWNS = [Polygon([P(228.5, -8.6), P(217.5, -8.4), P(216.5, -11), P(221.5, -23)]), Polygon([P(s, 7.4) for s in range(222, 312, 6)] + [P(s, 20) for s in range(310, 220, -6)])]
PAVED = [(Polygon([P(s, 5.9) for s in range(64, 136, 4)] + [P(s, 8.6) for s in range(134, 60, -4)]), SLID), (Polygon([P(229.0, -8.4), P(243.5, -7.8), P(243.5, -14), P(232.3, -9.6), P(225.6, -27), P(222.0, -24)]), SLID)]
NYTRAE = [(*P(s, d), k) for s, d, k in ((226, 14, 1.1), (236, 13, .8), (246, 14.5, 1.2), (257, 13, 1.0), (268, 15, 1.25), (281, 13.5, .9), (293, 14, 1.2), (304, 14, 1.0), (98, -17, .7), (107, -16, .75), (116, -18, .7), (125, -20, 1.1), (143, -16, 1.0), (156, -15, .9), (197, -13, 1.05))]
