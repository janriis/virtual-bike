# The harbour behind Toemmergade: Femoegade and Tankgade with the yellow harbour building, the red and the grey hall, the oil tanks and the gravel yard.
# Reference only, no imagery included: Street View by Google, September 2025 (seen from Toemmergade, there is none inside the harbour), the aerial picture on Google Maps, and building outlines from OpenStreetMap.
# Guessed: everything that faces the water, the back halls, the height of the tank nearest the quay, and the small sheds between the tanks.
import math, random
from shapely.geometry import Polygon, Point, LineString
import gadehuse as G
from gadehuse import B, GLASS, bar, railing
from strandgade import W, BL_, DG, CON, doer, roer
from vestensborg2 import FELT
from vestensborg3 import HV, ring, flat
from vestensborg5 import boks, lamel, tavle

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
OK_, ROD, ETE, GRM, BET, STA = (.365, .250, .108), B(.300, .105, .058), (.068, .066, .056), (.235, .245, .250), (.33, .32, .30), (.42, .44, .45)
def port(g, a, c, z0, z1, k=(.50, .51, .51)): g.rect(a, c, z0, z1, k, .05); [g.rect(a, c, z0 + .55 * i, z0 + .55 * i + .025, tuple(v * .68 for v in k), .06) for i in range(1, int((z1 - z0) / .55) + 1)]

# ---- the yellow harbour building: a two-storey box, a long hall under a hipped roof with a glass lantern
h = ny('Havnebygningen, Femøgade'); q = Q((-238.2, -5.1), (-251.0, 24.0)); L = 31.8; D = 28.5; f, r, b, l = mur(h, q, 0, L, 0, D, 0, 5.4, OK_); valm(h, q, 0, L, 0, D, 5.4, 3.3, ETE, .4)
K = mur(h, q, -.05, 10.5, -.12, 9.0, 0, 8.05, OK_); h.lid([g.a for g in K], 8.0, FELT, True); [g.box(-.1, g.L + .1, 7.85, 8.25, (.11, .115, .12), .14, -.2) for g in K]; k = K[0]
for g in (f, r, b, l, *K): g.rect(0, g.L, 0, .85, (.135, .140, .145), .03)
for g, x0, x1 in ((f, 10.6, L + .3), (r, -.3, D + .3), (b, -.3, L + .3), (l, -.3, D - 9.2)): g.box(x0, x1, 5.2, 5.44, (.16, .16, .155), .38, .25)
VI = (.17, .20, .23)
k.window(7.65, 6.25, 7.55, 1.75, 2, 1, VI, .07); k.window(7.65, 2.35, 3.55, 1.65, 2, 1, VI, .07); doer(k, 5.9, 1.1, 3.35, 1.05, (.50, .51, .50), .05); k.box(5.2, 6.7, .95, 1.1, CON, 1.3, 0); [k.box(5.2 - .3 * (i + 1), 5.2 - .3 * i, 0, .92 - .18 * i, CON, 1.3, .1) for i in range(5)]
railing(h, k.p(5.2, 0, 1.3)[:2], k.p(6.7, 0, 1.3)[:2], 1.1, 2.05, STA, .5); k.rect(.15, 1.6, 2.6, 3.0, HV, .03); k.rect(.15, .9, 1.4, 2.5, (.42, .52, .60), .03)
h.block([q(a, d) for a, d in ((5.0, 3.0), (6.0, 3.0), (6.0, 3.8), (5.0, 3.8))], 8.0, 9.35, (.10, .10, .11)); boks(h, q(6.4, 3.2), .06, .06, 8, 10.0, STA)
for x in (11.35, 14.2, 16.1, 19.0, 20.9, 24.0, 25.8): f.window(x, 1.35, 3.6, .92, 1, 2, VI, .08); f.box(x - .52, x + .52, 1.22, 1.33, (.17, .12, .05), .07, 0)
f.rect(10.6, 28, 2.5, 2.54, (.24, .15, .05), .02); [roer(f, x, 5.2, (.24, .17, .07)) for x in (10.75, 22.5)]; port(f, 28.0, 30.5, 1.1, 3.8); f.rect(28.15, 30.35, 2.5, 2.85, GLASS, .07); f.box(28.9, 29.4, 4.35, 4.55, DG, .3, 0); f.box(17.2, 18.0, 4.35, 4.75, BL_, .3, 0)
A = lambda s, d, z: (*q(s, d), z)
h.slope([A(30.6, 0, 1.1), A(27.9, 0, 1.1), A(27.9, -8.6, .02), A(30.6, -8.6, .02)], (.36, .355, .34)); h.slope([A(27.9, 0, 1.1), A(30.6, 0, 1.1), A(30.6, -8.6, .02), A(27.9, -8.6, .02)], (.30, .30, .29))
for s in (27.95, 30.55):
    for u, v in ((0, 1), (1, 0)): g = h.face(q(s, -8.6 * u), q(s, -8.6 * v)); g.poly([(0, 0), (g.L, 0), (g.L, 1.1 if not v else .03), (0, 1.1 if v and not u else .03)] if u else [(0, 0), (g.L, 0), (g.L, .03), (0, 1.1)], (.40, .40, .38)); [g.poly([(0, z + (1.1 if not u else 0)), (g.L, z + (1.1 if u else 0)), (g.L, z + .05 + (1.1 if u else 0)), (0, z + .05 + (1.1 if not u else 0))], STA, .02) for z in (.5, .95)]
    [boks(h, q(s, -8.6 * i / 5), .05, .05, 0, 1.1 * (1 - i / 5) + .98, STA) for i in range(6)]
T = [A(L / 2 + a * 3.1, D / 2 + c * 3.1, 8.2) for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; top = A(L / 2, D / 2, 10.2)
for i in range(4): g = h.face(T[i][:2], T[(i + 1) % 4][:2]); g.rect(0, g.L, 8.1, 8.6, HV); h.slope([(*T[i][:2], 8.6), (*T[(i + 1) % 4][:2], 8.6), top, top], (.30, .34, .36))
[(b.window(x, 1.35, 3.6, .92, 1, 2, VI, .08), l.window(x, 1.35, 3.6, .92, 1, 2, VI, .08)) for x in (12.5, 15.0, 17.5, 20.0, 22.5, 25.0)]; h.parts.append(Polygon([q(27.9, 0), q(30.6, 0), q(30.6, -8.6), q(27.9, -8.6)])); slut(h, ('Guldborgsund Havne', 'kontor', 'office', f.p(6, 0, 3)[:2]))
# ---- the red brick front with its grey doors and the low hall behind it
h = ny('Femøgade, den røde hal'); a, c = (-253.6, 23.9), (-261.3, 39.6); q = Q(a, c); L = math.dist(a, c); D = 33.5; f, r, b, l = mur(h, q, 0, L, 3.6, D, 0, 4.3, (.26, .255, .245)); sadel(h, q, 0, L, 3.6, D, 4.3, 1.9, (.175, .180, .175), 's', (.26, .255, .245), .25)
E = mur(h, q, 3.6, L, 0, 3.7, 0, 5.0, ROD); h.lid([g.a for g in E], 4.95, FELT, True); [g.box(-.05, g.L + .05, 4.88, 5.12, (.13, .11, .10), .1, -.15) for g in E]; g = E[0]; port(g, 5.0, 9.1, .1, 3.85); g.rect(5.1, 9.0, 1.4, 1.75, GLASS, .07); g.rect(4.75, 9.35, 3.85, 4.1, (.30, .30, .29), .04)
g = h.face(q(0, .2), q(3.6, .2)); g.rect(0, 3.6, 0, 3.0, (.33, .335, .335)); [g.rect(x, x + .04, 0, 3.0, (.20, .20, .20), .02) for x in (.05, 1.2, 2.4, 3.5)]; g.box(0, 3.6, 3.0, 3.25, ROD, .1, -.2); h.lid([q(0, 0), q(3.6, 0), q(3.6, 3.7), q(0, 3.7)], 3.2, FELT, True)
h.slope([(*q(s, d), z) for s, d, z in ((L / 2 - 1.5, 6, 5.98), (L / 2 - 1.5, 27, 5.98), (L / 2 - .2, 27, 6.25), (L / 2 - .2, 6, 6.25))][::-1], (.055, .062, .07))
for s in (4.4, 6.0, 7.6): [boks(h, q(s, d), .06, .06, 0, 3.0, (.45, .33, .06)) for d in (-.6, -1.6)]
for z, c_ in ((1.1, (.50, .035, .03)), (1.75, (.50, .035, .03)), (2.75, (.16, .42, .05))): h.block([q(s, d) for s, d in ((4.0, -1.1), (4.8, -1.4), (7.3, -1.4), (8.1, -1.1), (7.3, -.8), (4.8, -.8))], z, z + .32, c_, tuple(v * 1.1 for v in c_))
h.parts.append(Polygon([q(4.0, 0), q(8.0, 0), q(8.0, -1.7), q(4.0, -1.7)])); slut(h)
h = ny('Femøgade, containere'); [(h.block([(p[0] + a * .9 * u - b_ * .65 * v, p[1] + b_ * .9 * u + a * .65 * v) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .15, 1.35, (.045, .13, .05), (.075, .17, .06)), h.parts.append(Point(p).buffer(.9))) for p, a, b_ in (((-245.6, 24.6), -.40, .92), ((-246.6, 27.2), -.30, .95))]; slut(h)
# ---- the grey hall: stained white south wall, corrugated metal to the front, small rooflights and two cowls
h = ny('Askøgade, den grå hal'); R, F = ring(h, [(-254.5, 42.6), (-261.6, 58.8), (-265.8, 60.6), (-306.7, 42.7), (-299.8, 26.8)], 7.45, GRM); h.lid(R, 7.4, (.26, .245, .22), True)
for g in F:
    g.box(-.04, g.L + .04, 7.3, 7.6, (.33, .34, .35), .07, -.2)
    if g.n[0] > .5 and g.n[1] > -.2 or abs(g.n[1]) > .8 and g.n[1] > 0: linjer(g, 0, g.L, .1, 7.3, .3, (.165, .175, .180), .02, .05)
    if g.n[1] < -.7: g.rect(0, g.L, 0, 7.35, (.47, .465, .44), .015); [g.rect(x, x + w, 5.6 - d, 7.3, (.385, .365, .325), .02) for x, w, d in ((3, 2.4, .5), (9.5, 4, 1.3), (17, 2, .2), (24, 5, .9), (36, 3, 1.7))]
f = next(g for g in F if math.dist(g.a, (-254.5, 42.6)) < .1); port(f, 10.6, 14.9, .1, 3.8, (.34, .35, .355)); [h.block([(p[0] + r_ * math.cos(i * math.pi / 5), p[1] + r_ * math.sin(i * math.pi / 5)) for i in range(10)], z0, z1, STA) for p in ((-258.6, 45.2), (-261.0, 50.2)) for r_, z0, z1 in ((.32, 7.4, 8.8), (.5, 8.8, 9.2), (.38, 9.2, 9.6))]
u, v = (-.914, -.405), (-.402, .916)
for i in range(7):
    for j in range(4): p = (-259.6 + u[0] * (3 + i * 5.3) + v[0] * (2 + j * 4) + .8, 42.4 + u[1] * (3 + i * 5.3) + v[1] * (2 + j * 4)); h.block([(p[0] + u[0] * a + v[0] * c, p[1] + u[1] * a + v[1] * c) for a, c in ((-.8, -.5), (.8, -.5), (.8, .5), (-.8, .5))][::-1], 7.4, 7.75, (.40, .40, .39), (.48, .50, .50))
[doer(g, 6, .05, 2.1, 1.0, DG, .05) for g in F if g.n[0] < -.6]; slut(h)
# ---- the brick shed north of Danish Agro's store, a green container, the brick wall and boat cradles
h = ny('Tankgade, murstensskur'); R, F = ring(h, [(-265.6, 129.3), (-261.2, 119.8), (-269.7, 115.8), (-274.2, 125.3)], 3.3, B(.215, .080, .055)); flat(h, R, 3.3, .25, .25, (.07, .06, .055)); g = max(F, key=lambda g: g.n[1] + g.n[0]); g.rect(1.0, 5.6, .1, 2.5, (.44, .45, .45), .04); [g.rect(x, x + .03, .1, 2.5, (.28, .29, .29), .05) for x in (2.1, 3.3, 4.5)]; boks(h, (-267.6, 122.6), .5, .5, 3.4, 4.6, (.05, .05, .05)); slut(h)
h = ny('Tankgade, både og skur'); a, c = (-251.0, 128.6), (-258.6, 125.2); bar(h, a, c, .25, 2.0, B(.250, .090, .055)); P = [(-246.6, 130.4), (-249.4, 129.2), (-248.6, 127.4), (-245.8, 128.6)]; R, F = ring(h, P, 2.6, (.115, .150, .115)); h.lid(R, 2.6, (.13, .16, .13), True); [linjer(g, 0, g.L, .1, 2.5, .2, (.080, .108, .080), .02, .05) for g in F]
R_ = random.Random(11)
for i in range(13):
    p = (-256.5 - (i % 5) * 2.7 + R_.uniform(-.5, .5), 131.2 + (i // 5) * 3.0 + R_.uniform(-.4, .4)); t = R_.uniform(-.3, .5); X = lambda a, c: (p[0] + a * math.cos(t) - c * math.sin(t), p[1] + a * math.sin(t) + c * math.cos(t)); c_ = R_.choice(((.11, .12, .13), (.09, .12, .17), (.16, .13, .11)))
    for a in (-.9, .9): g = bar(h, X(a, -.9), X(a, .9), .09, .32, c_, solid=False); [boks(h, X(a, c), .08, .08, .3, R_.uniform(1.3, 2.0), c_) for c in (-.85, .85)]
    bar(h, X(-.9, 0), X(.9, 0), .09, .3, c_, solid=False); h.parts.append(Point(p).buffer(1.0))
slut(h)
# ---- the oil tanks behind their concrete wall
def tank(n, c, r, z, skilt=None, k=(.70, .705, .70), plet=1):
    h = ny(n); N = 24; P = [(c[0] + r * math.cos(math.tau * i / N), c[1] + r * math.sin(math.tau * i / N)) for i in range(N)]; h.parts.append(Polygon(P)); R1 = random.Random(int(abs(c[0]) * 10)); BA = int(z / 2.4)
    for i in range(N):
        g = h.face(P[i], P[(i + 1) % N]); g.rect(0, g.L, 0, z, k)
        [g.rect(0, g.L, j * z / BA, j * z / BA + .03, tuple(v * .80 for v in k), .012) for j in range(1, BA)]; g.box(0, g.L, z - .12, z, tuple(v * .75 for v in k), .06, 0)
        if plet and R1.random() < .75: x = R1.uniform(0, g.L * .6); d = R1.uniform(.12, .6) * z; g.rect(x, x + R1.uniform(.1, .35), z - d, z - .1, (.40, .375, .32) if R1.random() < .7 else (.47, .46, .43), .014)
        if plet and R1.random() < .5: g.rect(0, g.L, .05, R1.uniform(.4, 1.6), (.44, .42, .37), .013)
        g.rect(0, g.L, z + .45, z + .5, STA, .02); g.rect(0, g.L, z + .95, z + 1.0, STA, .02); g.rect(0, .06, z, z + 1.0, STA, .02)
        w = h.face(P[(i + 1) % N], P[i]); [w.rect(0, w.L, z + q_, z + q_ + .05, STA, .02) for q_ in (.45, .95)]
        h.slope([(*P[i], z), (*P[(i + 1) % N], z), (*c, z + .55), (*c, z + .55)], (.50, .50, .48))
    a = math.radians(80); d = (math.cos(a), math.sin(a)); e = (-d[1], d[0]); [boks(h, (c[0] + d[0] * (r + .35) + e[0] * s, c[1] + d[1] * (r + .35) + e[1] * s), .06, .06, 0, z + 1, STA) for s in (-.25, .25)]
    g = h.face((c[0] + d[0] * (r + .35) - e[0] * .25, c[1] + d[1] * (r + .35) - e[1] * .25), (c[0] + d[0] * (r + .35) + e[0] * .25, c[1] + d[1] * (r + .35) + e[1] * .25)); [g.rect(0, g.L, .4 * i, .4 * i + .03, STA) for i in range(1, int(z / .4))]
    if skilt: a = math.radians(skilt); d = (math.cos(a), math.sin(a)); e = (-d[1], d[0]); m = (c[0] + d[0] * (r + .12), c[1] + d[1] * (r + .12)); g = h.face((m[0] - e[0] * 1.6, m[1] - e[1] * 1.6), (m[0] + e[0] * 1.6, m[1] + e[1] * 1.6)); g.rect(0, 3.2, z - 1.9, z - 1.1, (.045, .10, .22), 0); g.label(1.75, z - 1.5, 2.4, .55, .02, 'STATOIL', '#e8ecee')
    slut(h)
tank('Tankgade, tank 1', (-297.9, 117.4), 5.0, 12.4, 40); tank('Tankgade, tank 2', (-302.3, 129.0), 4.2, 13.0); tank('Tankgade, tank 3', (-307.0, 139.7), 4.0, 8.8, 25); tank('Tankgade, tank 4', (-322.6, 121.2), 4.0, 11.0); tank('Tankgade, tank 5', (-325.6, 153.1), 4.0, 12.4)
tank('Tankgade, den store tank', (-341.5, 183.0), 7.2, 21.0, None, (.64, .63, .60)); tank('Tankgade, tank 7', (-356.5, 197.5), 5.2, 18.3); tank('Tankgade, orange tank', (-357.4, 185.6), 3.6, 13.5, None, (.46, .13, .035), 0); tank('Tankgade, tank 9', (-366.4, 191.6), 3.7, 13.5)
h = ny('Tankgade, gangbro mellem tankene'); a, c = (-300.9, 122.2), (-300.6, 124.6); f = h.face(a, c); f.box(-.6, f.L + .6, 12.7, 12.8, STA, .45, -.45); [railing(h, f.p(-.6, 0, o)[:2], f.p(f.L + .6, 0, o)[:2], 12.8, 13.8, STA, .6) for o in (.45, -.45)]; h.parts.append(LineString([a, c]).buffer(.1)); slut(h)
VO = [(-346.9, 160.4), (-315.4, 167.9), (-309.5, 163.0), (-286.7, 113.6), (-322.4, 98.0)]
h = ny('Tankgade, betonvolden'); [bar(h, a, c, .5, 1.45, BET, (.40, .39, .37)) for a, c in zip(VO, VO[1:] + VO[:1])]
for a, c in ((VO[1], VO[2]), (VO[2], VO[3])): g = h.face(c, a); [g.box(x, x + .18, 0, 1.45, (.27, .265, .25), .34, .24) for x in [i * 2.6 for i in range(int(g.L / 2.6))]]
slut(h)
# ---- the long shed by the tanks, the gravel yard with concrete bays, small sheds
h = ny('Askøgade, tankskuret'); R, F = ring(h, [(-320.7, 94.2), (-284.5, 110.4), (-286.5, 114.7), (-322.6, 98.6)], 3.1, (.24, .235, .22)); h.lid(R, 3.1, (.20, .20, .19), True); [g.box(-.05, g.L + .05, 2.95, 3.2, DG, .1, -.1) for g in F]; [(port(g, 2 + i * 4.8, 5.4 + i * 4.8, .05, 2.6, (.26, .29, .29))) for g in F if g.n[1] < -.7 for i in range(7)]; slut(h)
n_ = (.405, -.914); w0, w1 = (-320.0, 92.6), (-285.4, 108.0); o = lambda p, k: (p[0] + n_[0] * k, p[1] + n_[1] * k); mx = lambda a, c, t: (a[0] + (c[0] - a[0]) * t, a[1] + (c[1] - a[1]) * t)
h = ny('Askøgade, grusgården'); SAN = ((.40, .335, .235), (.36, .335, .295), (.44, .385, .285)); R2_ = random.Random(6)
for k, t1 in ((8.6, 1), (17.2, 1), (25.6, .72)): bar(h, o(w0, k), mx(o(w0, k), o(w1, k), t1), .4, 2.0, BET, (.40, .39, .37))
def bunke(c, ra, rb, hh, k):                                               # a loose heap: rings of uneven points up to a rounded top
    ax = math.atan2(w1[1] - w0[1], w1[0] - w0[0]); rg = lambda s, z: [(c[0] + (ra * math.cos(t) * math.cos(ax) - rb * math.sin(t) * math.sin(ax)) * s * R2_.uniform(.9, 1.08), c[1] + (ra * math.cos(t) * math.sin(ax) + rb * math.sin(t) * math.cos(ax)) * s * R2_.uniform(.9, 1.08), z * R2_.uniform(.9, 1.1)) for t in [math.tau * i / 14 for i in range(14)]]
    S = [rg(1, 0), rg(.72, hh * .45), rg(.40, hh * .8), rg(.12, hh)]
    for a, b_ in zip(S, S[1:]): [h.slope([a[i], a[(i + 1) % 14], b_[(i + 1) % 14], b_[i]], tuple(v * m for v in k)) for i in range(14) for m in (R2_.uniform(.85, 1.12),)]
    h.slope([S[-1][0], S[-1][4], S[-1][7], S[-1][11]], k); h.parts.append(Polygon([p[:2] for p in S[1]]).buffer(.4))
for i, (k, t) in enumerate(((4.4, .2), (4.4, .5), (4.4, .8), (13, .18), (13, .5), (13, .82), (21.6, .2), (21.6, .55))): bunke(o(mx(w0, w1, t), k), 5.0, 3.1, 2.3 + (i % 3) * .3, SAN[i % 3])
slut(h)
h = ny('Askøgade, skuret'); R, F = ring(h, [(-267.5, 70.5), (-271.0, 78.2), (-279.2, 74.4), (-281.7, 75.7), (-284.1, 71.1), (-276.2, 66.5)], 3.0, B(.240, .088, .055)); flat(h, R, 3.0, .2, .2, (.08, .075, .07)); g = max(F, key=lambda g: g.n[0]); port(g, 2, 5.5, .05, 2.5, (.36, .37, .37)); slut(h)
for n, P, z, c_ in (('Kalvøgade, lageret', [(-339.4, 208.2), (-340.5, 215.0), (-333.2, 218.2), (-328.2, 205.6), (-335.9, 201.9)], 3.3, B(.210, .080, .052)), ('Kalvøgade, pumpehuset', [(-352.0, 206.6), (-346.4, 209.0), (-343.6, 202.6), (-349.2, 200.2)], 5.4, (.42, .43, .43)), ('Tankgade, skur ved kajen', [(-353.4, 148.8), (-348.2, 151.1), (-344.3, 142.0), (-349.5, 139.8)], 2.8, B(.300, .080, .045))):
    h = ny(n); R, F = ring(h, P, z, c_); flat(h, R, z, .2, .2, (.09, .088, .085)); [g.window(g.L / 2, 1.1, 2.1, 1.1, 2, 1, HV, .06) for g in F if g.L > 5]; slut(h)
h = ny('Havnen, lysmaster')
for p in ((-222.0, 1.8), (-262.0, 92.0), (-285.0, 150.0), (-245.0, 160.0)): boks(h, p, .2, .2, 0, 13.0, STA); boks(h, p, 1.2, .3, 12.9, 13.1, STA); h.parts.append(Point(p).buffer(.18)); boks(h, p, .5, .5, 0, .9, (.62, .17, .03))
slut(h)

# ---- the marina's outer deck west of Sophieholmen: the map has it as a building, but it is a paved deck with a small white hut and four piers
h = ny('Lystbådehavnen, molen'); M = lambda x, y: (-457.9 + (x - 784) * .19, 374.8 + (326 - y) * .19); TR = (.235, .205, .165); R, F = ring(h, [M(*p) for p in ((743, 278), (800, 376), (822, 408), (850, 366), (852, 325), (797, 280))][::1], .25, (.25, .25, .24), -2.0); h.lid(R, .25, (.27, .27, .265), True)
for a, c, w in (((812, 392), (912, 640), 3.2), ((746, 282), (648, 48), 2.8), ((796, 284), (1046, 34), 3.0), ((848, 326), (1000, 388), 1.6)):
    a, c = M(*a), M(*c); l_ = math.dist(a, c); u = ((c[0] - a[0]) / l_ * w / 2, (c[1] - a[1]) / l_ * w / 2); h.block([(a[0] + u[1], a[1] - u[0]), (c[0] + u[1], c[1] - u[0]), (c[0] - u[1], c[1] + u[0]), (a[0] - u[1], a[1] + u[0])], -.5, .2, TR)
    for i in range(int(l_ / 6) + 1):
        for k in (-1, 1): boks(h, (a[0] + (c[0] - a[0]) * i * 6 / l_ + k * u[1], a[1] + (c[1] - a[1]) * i * 6 / l_ - k * u[0]), .25, .25, -2, .9, (.10, .085, .07))
R, F = ring(h, [M(*p) for p in ((802, 376), (822, 402), (848, 368), (828, 342))], 2.9, HV); flat(h, R, 2.9, .25, .15, (.45, .46, .46)); [g.window(g.L / 2, 1.0, 2.0, 1.4, 2, 1, HV, .06) for g in F]; slut(h)

OSM = (615807810, 615807982, 615807164, 615806535, 615804339, 615805893, 615804701, 615807332, 615804387, 615808239, 615808751, 615807258, 615807685)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM] + [Polygon(VO).buffer(.3), Point(-341.5, 183).buffer(7.5), Point(-359, 192).buffer(9)]
YARDS, LANES, LAWNS, NYTRAE = [], [], [Polygon([(-321.0, 134.0), (-316.5, 146.0), (-311.5, 137.0), (-310.0, 124.5), (-315.0, 126.0)])], []
KAJ = Polygon([(-206.0, .4), (-212.0, 1.0), (-245.0, 44.0), (-257.0, 69.0), (-300.0, 172.0), (-296.0, 236.0), (-338.0, 226.0), (-375.0, 193.0), (-320.5, 65.0), (-310.5, 38.0), (-283.5, -21.5), (-205.0, -7.0)])
PAVED = [(KAJ, (96, 95, 93)), (Polygon([o(w0, 0), o(w1, 0), o(w1, 25.6), o(w0, 25.6)]), (150, 136, 112)), (Polygon(VO).buffer(-.3), (118, 112, 100))]; ASFALT = [KAJ]
