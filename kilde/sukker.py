# The west side of Gedservej from Oesterbrogade to Fromsgade: the sugar factory (brick halls, silos, low wall building, old brick barn) and the edge of Oestre Kirkegaard with hedge, gates and cedars.
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Guessed: everything not seen from Gedservej (west ends of the halls, the yard) and the heights of the silos (about 35-57 m, worked out from the pictures).
import math, random
from shapely.geometry import Polygon, LineString, Point
import gadehuse as G
import oesterbrogade4 as O4
from gedservej import *
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3)
N = 'Nordic Sugar, '
HB, HB2, HO, MU2 = B(.37, .140, .068), B(.33, .125, .062), B(.40, .158, .076), B(.31, .082, .044); MK = (.15, .062, .036); ZT = (.27, .295, .32); BET = (.36, .355, .33); TAG_ = (.10, .105, .112)

# ================= the four brick halls; s runs from south to north along the front
A, Z = (584.0, -701.3), (598.2, -603.2); q = Q(A, Z); LH = math.dist(A, Z)
def hal(n, s0, s1, D, e0, e1, pk, sp, c):
    h = ny(N + n); F = mur(h, q, s0, s1, 0, D, 0, min(e0, e1), c); f, r, b, l = F; w = s1 - s0; m = sp - s0; e = min(e0, e1); f.poly([(0, e), (w, e)] + ([(w, e1)] if e1 > e else []) + [(m, pk)] + ([(0, e0)] if e0 > e else []), c); b.poly([(0, e), (w, e), (w - m, pk)], c)
    for g, ee in ((l, e0), (r, e1)):
        if ee > e: g.rect(0, g.L, e, ee, c)
    P0, P1, PM = (f.p(-.1, e0, .3), f.p(-.1, e0, -D - .2)), (f.p(w + .1, e1, .3), f.p(w + .1, e1, -D - .2)), (f.p(m, pk + .05, .3), f.p(m, pk + .05, -D - .2)); h.slope([P0[0], PM[0], PM[1], P0[1]], TAG_); h.slope([P1[0], PM[0], PM[1], P1[1]], TAG_)
    for p in ([(-.12, e0 - .3), (m, pk - .28), (m, pk + .08), (-.12, e0 + .06)], [(m, pk - .28), (w + .12, e1 - .3), (w + .12, e1 + .06), (m, pk + .08)]): f.poly(p, ZT, .31)
    return h, f, r, b, l, w
def nische(f, x, z0, z1, w):                                                             # blind arched recess with a brick hood and a sill
    r = w / 2; Y = [(x + r * math.cos(math.pi * i / 8), z1 - r + r * math.sin(math.pi * i / 8)) for i in range(9)]; f.poly([(x - r, z0), (x + r, z0)] + Y, tuple(v * .62 for v in HB[:3]) + HB[3:], .03)
    f.rect(x - r + .16, x + r - .02, z0 + .05, z1 - r, HB2, .035); f.poly([(x + .06 + (r - .12) * math.cos(math.pi * i / 8), z1 - r + (r - .16) * math.sin(math.pi * i / 8)) for i in range(9)], HB2, .035)
    for i in range(8): a, b_ = math.pi * i / 8, math.pi * (i + 1) / 8; f.poly([(x + (r + .08) * math.cos(a), z1 - r + (r + .08) * math.sin(a)), (x + (r + .24) * math.cos(a), z1 - r + (r + .24) * math.sin(a)), (x + (r + .24) * math.cos(b_), z1 - r + (r + .24) * math.sin(b_)), (x + (r + .08) * math.cos(b_), z1 - r + (r + .08) * math.sin(b_))], MK, .05)
def oeje(f, x, z, r):                                                                    # round blind window
    P = lambda k: [(x + k * math.cos(math.pi * i / 10), z + k * math.sin(math.pi * i / 10)) for i in range(20)]; f.poly(P(r + .2), MK, .04); f.poly(P(r), tuple(v * .62 for v in HB[:3]) + HB[3:], .05); f.poly([(a + .05, b_ - .05) for a, b_ in P(r * .86)], HB2, .055)
def stiver(h, f, x, w, z, o, c):                                                         # sloping buttress
    a, b_ = f.p(x - w / 2, 0, o), f.p(x + w / 2, 0, o); u, v = f.p(x - w / 2, z, .05), f.p(x + w / 2, z, .05); h.quad([a, b_, v, u], c)
    for s, p, t in ((-1, a, u), (1, b_, v)): g0 = f.p(x + s * w / 2, 0, 0); g1 = f.p(x + s * w / 2, z, 0); Y = [g0, p, t, g1]; h.quad(Y if s < 0 else Y[::-1], c)
    h.parts.append(Polygon([f.p(x - w / 2, 0, 0)[:2], f.p(x + w / 2, 0, 0)[:2], f.p(x + w / 2, 0, o * .8)[:2], f.p(x - w / 2, 0, o * .8)[:2]]))
# ---- hall D, the low southern one, with thin concrete props
h, f, r, b, l, w = hal('hal D', -4.3, 14.7, 38, 4.3, 4.6, 7.3, 5.4, HO); X = lambda s: s + 4.3
[f.box(X(a), X(c), 2.0, 2.14, MK, .1, 0) for a, c in ((-3.2, 3.6), (7.0, 14.2))]; f.box(X(3.6), X(7.0), 2.45, 2.6, MK, .12, 0); [stiver(h, f, X(x), .32, 2.75, .8, BET) for x in (.4, 5.3, 10.4)]; f.rect(0, w, 0, .18, BET, .03); f.rect(w - .22, w - .1, .3, 4.4, (.30, .32, .34), .12); slut(h)
# ---- hall C, the tall one, with rows of blind arches
h, f, r, b, l, w = hal('hal C', 14.7, 39.6, 40, 6.9, 6.2, 11.1, 27.0, HB); X = lambda s: s - 14.7
f.box(0, w, 3.15, 3.3, MK, .1, 0); [f.box(X(a), X(c), 4.42, 4.56, MK, .1, 0) for a, c in ((17.2, 21.6), (24.6, 29.6), (32.2, 36.6))]; [nische(f, X(x), 4.56, 6.2, 1.1) for x in (17.9, 20.9, 25.4, 27.1, 28.8, 33.0, 36.0)]; oeje(f, X(27.1), 9.0, .75); [oeje(f, X(x), 5.35, .32) for x in (23.2, 31.0)]
[stiver(h, f, X(x), 1.5, 6.2, 2.4, HB2) for x in (19.4, 34.5)]; f.rect(0, w, 0, .25, BET, .03); [f.rect(x, x + .13, .3, 6.2, (.30, .32, .34), .12) for x in (.1,)]; r.rect(1.5, 14, 4.9, 6.0, GLASS, .03)
for s in (1,): h.slope([f.p(X(19), 8.75, -6), f.p(X(24), 10.25, -6), f.p(X(24), 10.25, -34), f.p(X(19), 8.75, -34)], (.23, .30, .36))
slut(h)
# ---- hall B, with a round window and paired arches
h, f, r, b, l, w = hal('hal B', 39.6, 58.3, 40, 4.9, 4.7, 8.4, 49.6, HB); X = lambda s: s - 39.6
f.box(0, w, 2.55, 2.7, MK, .1, 0); [nische(f, X(x), 2.7, 4.1, .85) for x in (43.6, 44.9, 53.3, 54.6)]; oeje(f, X(49.4), 5.3, .62); [f.box(X(x) - .3, X(x) + .3, 0, 4.4, HB2, .16, 0) for x in (41.4, 47.0, 51.8, 57.0)]; f.rect(0, w, 0, .25, BET, .03); f.rect(.1, .22, .3, 4.6, (.30, .32, .34), .12); slut(h)
# ---- halls A and AA, newer, with a pattern of bricks standing out from the wall
def moenster(f, x0, x1, z0, e, pk, m, w):                                                # protruding bricks in the shape of the gable
    f.rect(x0 - .06, x0, z0, e - .3, MK, .03); f.rect(x1, x1 + .06, z0, e - .3, MK, .03); i = 0; z = z0
    while z < pk - .9:
        lo = max(x0, m - (pk - .9 - z) * (m / (pk - e))); hi = min(x1, m + (pk - .9 - z) * ((w - m) / (pk - e))); x = x0 + (.42 if i % 2 else 0)
        while x + .42 <= hi:
            if x >= lo: f.box(x, x + .42, z, z + .075, HB, .085, 0); f.rect(x, x + .46, z - .10, z, tuple(v * .5 for v in HB[:3]) + HB[3:], .03)
            x += .84
        z += .235; i += 1
for n, s0, s1, e0, e1, pk, sp in (('hal A', 58.3, 83.7, 4.4, 4.4, 8.0, 70.6), ('hal AA', 83.7, LH, 4.4, 4.6, 7.6, 93.4)):
    h, f, r, b, l, w = hal(n, s0, s1, 42, e0, e1, pk, sp, HO); moenster(f, 2.3, w - 2.3 if n == 'hal A' else w - 1.6, .5, 4.4, pk, sp - s0, w); f.rect(0, w, 0, .2, BET, .03); f.rect(.05, .17, .2, 4.3, (.10, .105, .11), .12); [b.rect(x, x + 3.6, .1, 3.6, (.30, .32, .34), .04) for x in (3, 9)]; slut(h)

# ================= the low buildings along the road
def lav(n, a, b_, D, e, c, cap): h = ny(N + n); q_ = Q(a, b_); L = math.dist(a, b_); F = mur(h, q_, 0, L, 0, D, 0, e, c); fladt(h, F, e + .02, cap, FELT); return h, q_, L, F
# ---- the shed beside hall D, with a blue door and two black pipes
h, q_, L, F = lav('skuret', (587.0, -724.6), (588.6, -706.4), 5.6, 2.75, MU2, (.055, .06, .068)); f, r, b, l = F; [g.box(-.12, g.L + .12, z, z + .13, (.055 + i * .012, .062 + i * .012, .075 + i * .012), .12 + i * .06, 0) for g in F for i, z in enumerate((2.5, 2.64, 2.78))]; [g.rect(0, g.L, 0, .22, BET, .03) for g in F]
[r.rect(x, x + 1.0, .05, 2.2, (.055, .085, .15), .04) for x in (2.6, 3.65)]; [r.rect(2.65 + i * .2, 2.67 + i * .2, .05, 2.2, (.03, .045, .08), .05) for i in range(10)]; h.block([q_(8.5, 2.6), q_(10, 2.6), q_(10, 3.6), q_(8.5, 3.6)], 2.8, 3.6, (.5, .5, .48), (.4, .4, .4))
for x, y in ((582.0, -706.7), (581.0, -706.6)): R = [(x + .38 * math.cos(-math.pi * i / 5), y + .38 * math.sin(-math.pi * i / 5)) for i in range(10)]; h.block(R, 0, 3.7, (.018, .018, .02)); h.block([(x - .5, y - 1.5), (x + .5, y - 1.5), (x + .5, y + .4), (x - .5, y + .4)], 3.2, 4.0, (.018, .018, .02), (.02, .02, .022))
slut(h)
# ---- the long wall building: brick bays between concrete posts under a zinc band, entrance, glazed canteen at the south end
P0, P1 = (578.35, -778.4), (583.55, -726.0); h, q_, L, F = lav('murbygningen', P0, P1, 19.5, 3.4, MU2, ZT); f, r, b, l = F; fladt(h, F, 4.4, ZT, FELT)
for g in F: g.box(-.1 if g in (f, b) else 0, g.L + (.1 if g in (f, b) else 0), 3.35, 4.4, ZT, .25, 0); [g.rect(i * 1.05, i * 1.05 + .03, 3.37, 4.38, (.19, .21, .23), .26) for i in range(1, int(g.L / 1.05))]; g.box(-.12, g.L + .12, 4.38, 4.46, (.20, .22, .24), .28, .1); g.rect(0, g.L, 0, .22, BET, .03)
sy = lambda y: (y + 778.4) / 52.4 * L                                                    # metres along the front from the map's y
for y in (-751.4, -746.35, -741.3, -736.25, -731.2): x = sy(y); f.box(x - .14, x + .14, 0, 3.4, BET, .09, 0)
[f.box(x - .16, x + .16, 0, 3.4, BET, .12, 0) for x in (L - .16,)]; [f.rect(sy(y) + .16, sy(y) + .26, .1, 3.4, (.30, .33, .36), .13) for y in (-746.35, -736.25)]; f.box(L - 1.3, L - 1.12, 1.35, 1.75, (.42, .43, .44), .08, 0)
xa, xb, xc = sy(-766.0), sy(-759.3), sy(-754.4)
f.rect(0, xa, 1.75, 3.35, (.075, .095, .125), .02); [f.rect(.35 + i * 1.18, 1.42 + i * 1.18, 1.8, 2.5, W, .04) for i in range(int((xa - .5) / 1.18))]; [f.rect(.42 + i * 1.18, 1.35 + i * 1.18, 1.87, 2.43, GLASS, .06) for i in range(int((xa - .5) / 1.18))]; [f.box(x - .15, x + .15, 0, 3.4, BET, .12, 0) for x in (.15, 5.1, 10.1)]; [f.rect(i * .3, i * .3 + .02, 2.55, 3.35, (.04, .05, .07), .03) for i in range(int(xa / .3))]
f.box(xa, xb, 0, 2.75, MU2, 1.0, 0); f.rect(xa, xb, 0, .22, BET, 1.03); h.parts.append(Polygon([f.p(x, 0, o)[:2] for x, o in ((xa, 0), (xb, 0), (xb, 1.0), (xa, 1.0))])); f.box(xa - .3, xc + .1, 2.72, 3.4, (.30, .33, .37), 1.35, 0); [f.rect(xa + i * 1.15, xa + i * 1.15 + .025, 2.74, 3.38, (.20, .22, .25), 1.36) for i in range(int((xc - xa) / 1.15) + 1)]; h.quad([f.p(xa - .3, 2.72, 0), f.p(xc + .1, 2.72, 0), f.p(xc + .1, 2.72, 1.35), f.p(xa - .3, 2.72, 1.35)][::-1], (.18, .18, .18))
f.rect(xb, xc, .4, 2.75, (.20, .22, .25), .03); f.rect(xb + 1.2, xc - 1.6, .45, 2.6, (.11, .045, .022), .05); [f.rect(xb + 1.3 + i * .78, xb + 1.93 + i * .78, .8, 2.4, GLASS, .06) for i in range(3) if xb + 1.93 + i * .78 < xc - 1.6]; f.box(xc - .12, xc - .02, .0, 2.75, (.28, .30, .33), 1.25, 1.15); [f.box(xb, xc, 0, .45 - i * .15, (.35, .345, .33), 1.0 + i * .35, 0) for i in range(3)]
h.block([q_(sy(-748), 3), q_(sy(-748) + .7, 3), q_(sy(-748) + .7, 3.7), q_(sy(-748), 3.7)], 4.4, 4.8, (.12, .12, .13)); slut(h)
h = ny(N + 'lågen'); C = [(583.6, -725.9), (586.9, -724.8)]
for g in (h.face(*C), h.face(*C[::-1])): [g.rect(0, g.L, z, z + .06, (.06, .065, .07), .01) for z in (.1, 2.2)]; [g.rect(i * .16, i * .16 + .05, .1, 2.25, (.06, .065, .07), .02) for i in range(int(g.L / .16))]
h.parts = [LineString(C).buffer(.05)]; slut(h)
h = ny(N + 'terrassemuren'); C = [(578.3, -781.9), (579.7, -766.4)]
for u, v in (C, C[::-1]): g = h.face(u, v); g.rect(0, g.L, 0, 1.55, MU2, .12); g.box(-.02, g.L + .02, 1.55, 1.63, (.40, .40, .38), .17, -.17); [g.rect(i * .5, i * .5 + .03, 1.63, 2.1, (.4, .41, .42), .0) for i in range(int(g.L / .5) + 1)]; g.rect(0, g.L, 2.08, 2.12, (.4, .41, .42), .01)
h.parts = [LineString(C).buffer(.12)]; slut(h)
busk(N + 'terrassens buske', (579.1, -781.5), (580.4, -767.0), .75, .85, (.085, .10, .035), 211)
def bed(n, a, c): h = ny(n); g = [h.face(a, c), h.face(c, a)]; [k.rect(0, k.L, 0, .3, (.25, .23, .20), .06) for k in g]; h.parts = [LineString([a, c]).buffer(.05)]; slut(h)
bed(N + 'bedkanten', (582.2, -753.6), (584.4, -732.0)); plade(N + 'bedet', [(580.8, -754.2), (583.0, -731.6), (584.4, -731.8), (582.2, -753.8)], .2, (.10, .075, .05))
for i, (y, w, z) in enumerate(((-752.6, 1.0, 1.45), (-750.2, 1.0, 1.45), (-745.0, 1.2, 1.35), (-741.6, .95, .9), (-738.6, 1.35, 1.6), (-736.4, 1.1, 1.7), (-733.0, .55, .6))): x = 581.95 + (y + 754) * .099; h = ny(N + 'bedbusk %d' % i); O4.ror(h, (x, y), .05, 0, .3, (.10, .075, .055), 5); G.haek(h, (x, y - w / 2), (x, y + w / 2), w, z, 220 + i, (.050, .082, .028), 9); slut(h)

# ================= the silos
def silo(n, p, r, z, c, m=48, z0=0, sort=False, foot=True):
    h = ny(N + n); R = [(p[0] + r * math.cos(2 * math.pi * i / m), p[1] + r * math.sin(2 * math.pi * i / m)) for i in range(m)]
    for i in range(m): g = h.face(R[i], R[(i + 1) % m]); k = (1.0, .955, .985, .935)[i % 4]; g.rect(0, g.L, z0, z, tuple(k * v for v in c), 0)
    h.lid(R, z, (.30, .31, .32), True); h.parts = [Polygon(R)] if foot else []; return h, R
def ring(h, R, z, c, w=.28, o=.12):
    for a, b_ in zip(R, R[1:] + R[:1]): g = h.face(a, b_); g.rect(-.01, g.L + .01, z, z + w, c, o); h.quad([g.p(0, z + w, 0), g.p(0, z + w, o), g.p(g.L, z + w, o), g.p(g.L, z + w, 0)][::-1], c)
def lodret(h, p, r, dir_, z0, z1, c, w=.3, o=.2): a = math.radians(90 - dir_); g = G.Face(h, (p[0] + r * math.cos(a) + w * math.sin(a), p[1] + r * math.sin(a) - w * math.cos(a)), (p[0] + r * math.cos(a) - w * math.sin(a), p[1] + r * math.sin(a) + w * math.cos(a))); g.box(0, g.L, z0, z1, c, o, 0)
def maerke(h, p, r, dir_, z, k):                                                         # three green and three blue rays left of the name, dir_ = the compass direction where the mark sits
    for t0, t1, u0, u1, c in ((.15, 1.45, .62, 1.18, (.30, .55, .10)), (.05, 1.5, .22, .52, (.30, .55, .10)), (.1, 1.2, -.12, .02, (.30, .55, .10)), (-.45, .15, -.95, -.35, (.03, .10, .34)), (-.95, -.35, -1.15, -.55, (.03, .10, .34)), (-1.45, -.95, -1.3, -.8, (.03, .10, .34))):
        def P(s, v, o=.1): a = math.radians(90 - dir_) + s * k / r; return (p[0] + (r + o) * math.cos(a), p[1] + (r + o) * math.sin(a), z + v * k)
        L_ = math.hypot(t1 - t0, u1 - u0); nx_, nz_ = -(u1 - u0) / L_ * .15, (t1 - t0) / L_ * .15; h.quad([P(t0 - nx_ * .4, u0 - nz_ * .4), P(t1 - nx_, u1 - nz_), P(t1 + nx_, u1 + nz_), P(t0 + nx_ * .4, u0 + nz_ * .4)], c)
HVS = (.80, .815, .82); GRB = (.68, .695, .695); KA = (.045, .06, .10)
for n, p, r, z, d in (('silo 1', (548.5, -722.5), 10.3, 35.0, 101), ('silo 2', (544.9, -744.6), 10.2, 34.6, 99)): h, R = silo(n, p, r, z, HVS); ring(h, R, z - .35, KA, .4, .14); lodret(h, p, r, d + 8, 0, z, (.44, .455, .46), .1, .14); maerke(h, p, r, d + 26, z - 2.6, 1.0); slut(h)
h, R = silo('silo 3', (535.3, -774.0), 16.4, 34.0, HVS, 60); [ring(h, R, z, (.44, .455, .46), .35, .22) for z in (11.0, 22.5)]; ring(h, R, 33.8, (.30, .31, .32), .25, .15); lodret(h, (535.3, -774.0), 16.4, 62, 0, 34, (.40, .41, .42), .35, .5)
for i in range(0, 60, 2): a, b_ = R[i], R[(i + 2) % 60]; g = h.face(a, b_); [g.rect(0, g.L, z, z + .06, (.45, .46, .47), -.2) for z in (34.55, 35.05)]; g.rect(0, .07, 34, 35.1, (.45, .46, .47), -.2)
slut(h)
h, R = silo('den store silo', (510.5, -725.7), 23.6, 42.0, (.50, .515, .52), 60); [ring(h, R, z, (.42, .43, .44), .35, .2) for z in (14, 28)]; T = (510.5, -725.7, 46.0); [h.slope([(*R[i], 42.02), (*R[(i + 1) % 60], 42.02), T, T], TAG_) for i in range(60)]; h.block([(507.5, -728.7), (513.5, -728.7), (513.5, -722.7), (507.5, -722.7)], 45.2, 47.4, (.45, .46, .47), TAG_); slut(h)
for i, x in enumerate((575.0, 565.2, 555.4, 545.6)):                                       # four tall concrete cells in a row towards the road
    p = (x, -711.8 + (575.0 - x) * .153); h, R = silo('celle %d' % (i + 1), p, 5.0, 38.5, GRB, 32); ring(h, R, 38.3, (.40, .41, .42), .3, .1); lodret(h, p, 5.0, 148, 0, 38.5, (.42, .43, .44), .12, .16)
    [lodret(h, p, 5.0, d, 6 + j * 9, 6 + j * 9 + 7, (.44, .455, .455), .22, .03) for j, d in enumerate((40, 95, 70, 20))]; slut(h)
h = ny(N + 'tårnet'); h.block([(525.0, -710.8), (531.0, -710.0), (530.2, -704.2), (524.2, -705.0)], 0, 57, (.55, .565, .565)); h.lid([(525.0, -710.8), (531.0, -710.0), (530.2, -704.2), (524.2, -705.0)], 57, FELT, True); h.parts = [Polygon([(525.0, -710.8), (531.0, -710.0), (530.2, -704.2), (524.2, -705.0)])]; slut(h)
h = ny(N + 'båndgangen')
for (a, z0), (c, z1) in zip([((539.5, -768.0), 34.2), ((545.0, -744.6), 34.2), ((549.6, -722.5), 34.6), ((551.6, -709.0), 35.0)], [((545.0, -744.6), 34.2), ((549.6, -722.5), 34.6), ((551.6, -709.0), 35.0)]):
    for g in (h.face(a, c), h.face(c, a)): g.rect(-.1, g.L + .1, z0 - 1.2, z0 + 2.3, (.47, .485, .49), 1.25); g.rect(-.1, g.L + .1, z0 + 2.1, z0 + 2.35, KA, 1.28)
    g = h.face(a, c); h.slope([g.p(0, z0 + 2.3, 1.3), g.p(g.L, z0 + 2.3, 1.3), g.p(g.L, z0 + 2.3, -1.3), g.p(0, z0 + 2.3, -1.3)], TAG_); [k.rect(-1.25, 1.25, z0 - 1.2, z0 + 2.3, (.47, .485, .49), .1) for k in (G.Face(h, a, (a[0] + (c[1] - a[1]) / g.L, a[1] - (c[0] - a[0]) / g.L)),)] if a[1] < -760 else 0
h.parts = [Point(545, -744.6).buffer(.3)]; slut(h)
SKILTE = [[548.5, -722.5, 10.3, 101 - 6, 32.2, 'Nordic Sugar', '#1f3f86', 8], [544.9, -744.6, 10.2, 99 - 6, 31.8, 'Nordic Sugar', '#1f3f86', 8], [535.3, -774.0, 16.4, 178, 30.5, 'Nordic Sugar', '#1f3f86', 9]]

# ================= the old brick barn and the shed behind the fence
LB_ = B(.30, .120, .066); h = ny('Den gamle murstenslade'); q = Q((572.7, -800.6), (574.6, -789.2)); L = 11.56; D = 25.7; F = mur(h, q, 0, L, 0, D, 0, 4.1, LB_); f, r, b, l = F; sadel(h, q, 0, L, 0, D, 4.1, 2.5, (.075, .080, .088), 'd', LB_, .45); barge(f, L, 4.1, 2.5, (.06, .065, .07), ov=.4, o=.46); dent(f, 0, L, 2.2, MK, .13, .26); f.box(0, L, 2.3, 2.42, LB_, .1, 0)
[f.box(a, c, 0, 2.2, LB_, .1, 0) for a, c in ((0, .5), (L - .5, L), (3.3, 3.75), (L - 3.75, L - 3.3))]; [f.box(a, c, 2.42, zt, LB_, .1, 0) for a, c, zt in ((0, .5, 4.1), (L - .5, L, 4.1), (3.3, 3.75, 5.35), (L - 3.75, L - 3.3, 5.35))]; m = L / 2; P = lambda k: [(m + k * math.cos(math.pi * i / 10), 4.95 + k * math.sin(math.pi * i / 10)) for i in range(20)]; f.poly(P(.52), MK, .04); f.poly(P(.36), GLASS, .06); [f.rect(m + a, m + c, z0, z1, MK, .07) for a, c, z0, z1 in ((-.02, .02, 4.6, 5.3), (-.35, .35, 4.93, 4.97))]
Y = [(m + 1.75 * math.cos(math.pi * i / 8), .95 + .6 * math.sin(math.pi * i / 8)) for i in range(9)]; f.poly([(m - 1.75, 0), (m + 1.75, 0)] + Y, MK, .03); f.poly([(m - 1.6, 0), (m + 1.6, 0)] + [(m + (x - m) * .915, z - .1) for x, z in Y], LB_, .05)
for g in (r, l): [(g.window(x, 2.95, 3.6, .8, 3, 2, W, .05, .05), baenk(g, x, 2.95, .8, LB_)) for x in (2.6, 7.4, 12.2, 17.0, 21.8)]; [g.window(x, 1.0, 1.9, .85, 2, 1, W, .07, .05) for x in ((4.8, 9.6, 14.4, 19.4) if g is r else (9.6, 14.4, 19.4))]; g.box(0, g.L, 2.3, 2.42, LB_, .1, 0); roer(g, .4, 4.0)
l.rect(19.6, 23.2, .05, 2.75, (.20, .24, .235), .05); [l.rect(19.6, 23.2, z, z + .03, (.12, .15, .15), .06) for z in (.7, 1.4, 2.1)]; slut(h)
h = ny(N + 'halvtaget'); q = Q((531.5, -801.3), (565.0, -813.6)); F = mur(h, Q((562.7, -820.0), (565.0, -813.6)), 0, 6.8, 0, 35.0, 0, 2.5, (.10, .105, .11)); fladt(h, F, 2.55, (.14, .145, .15), FELT); slut(h)
# ---- grey bar fence with gates along the pavement
o_ = lambda y, o: (580.3 + (y + 858.1) * (.0796 if y < -858.1 else .0772) + o, y)                       # beside the road's centre line
STL = (.33, .335, .33)
def tremme(n, C, z=1.45, gab=.15, st=3.0):
    h = ny(n)
    for u, v in list(zip(C, C[1:])) + [(c, a) for a, c in zip(C, C[1:])]: g = h.face(u, v); [g.rect(0, g.L, k, k + .05, STL, .01) for k in (.12, z - .12)]; [g.rect(i * gab, i * gab + .035, .1, z, STL, .02) for i in range(int(g.L / gab) + 1)]; k = max(1, round(g.L / st)); [g.box(i * g.L / k - .06, i * g.L / k + .06, 0, z + .12, (.27, .275, .27), .06, -.06) for i in range(k + 1)]
    h.parts = [LineString(C).buffer(.05)]; slut(h)
tremme(N + 'hegnet', [o_(-821.2, -7.5), o_(-806, -7.5), o_(-790, -7.5), (578.5, -782.0)])
h = ny(N + 'skiltene på hegnet'); g = h.face(o_(-821.2, -7.35), o_(-806, -7.35)); [g.rect(x, x + w, .75, .75 + z, W, .03) for x, w, z in ((3.0, .5, .4), (4.1, .35, .4), (7.4, .8, .5))]; h.parts = [Point(o_(-812, -7.4)).buffer(.03)]; slut(h)

# ================= the edge of the cemetery: hedge, two gates with brick pillars, cedars
def pille(h, x, y, zp=2.15, s=.42):
    R = [(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)]; C_ = B(.36, .155, .085); h.block(R, 0, zp, C_, C_); h.parts.append(Polygon(R)); t = s + .16; [h.slope([(x + k * t, y - t, zp - .05), (x + k * t, y + t, zp - .05), (x, y + t, zp + .55), (x, y - t, zp + .55)], (.40, .155, .070)) for k in (-1, 1)]
    for v in (-1, 1): Y = [(x - s, y + v * s, zp), (x + s, y + v * s, zp), (x, y + v * s, zp + .48)]; Y = Y if v < 0 else Y[::-1]; h.quad([*Y, tuple((i + j) / 2 for i, j in zip(Y[2], Y[0]))], C_)
    for k in (-1, 1): [h.slope([(x + k * t, y - t + i * .3, zp + .0), (x + k * t, y - t + i * .3 + .08, zp + .0), (x, y - t + i * .3 + .08, zp + .61), (x, y - t + i * .3, zp + .61)], (.27, .10, .048)) for i in range(int(2 * t / .3) + 1)]
KH = (.048, .082, .024); h = ny('Østre Kirkegård, nordlågen'); [pille(h, *o_(y, -7.5)) for y in (-826.9, -831.7, -833.6)]; slut(h)
tremme('Østre Kirkegård, nordlågen fløje', [o_(-831.2, -7.5), o_(-827.4, -7.5)], 1.55, .15, 1.9); tremme('Østre Kirkegård, gangporten', [o_(-833.1, -7.5), o_(-832.2, -7.5)], 1.55, .15, 1.0)
h = ny('Østre Kirkegård, opslaget'); g = G.Face(h, o_(-827.2, -7.05), o_(-826.6, -7.05)); g.rect(.05, .55, 1.0, 1.65, W, .03); h.parts = [Point(o_(-826.9, -7.5)).buffer(.05)]; slut(h)
hk('Østre Kirkegård, hækken nord', o_(-826.3, -7.6), o_(-821.4, -7.6), 1.1, 1.5, KH, 231); Yh = [-834.2, -850, -866, -882, -898, -913, -926.9]
for i, (a, c) in enumerate(zip(Yh, Yh[1:])): hk('Østre Kirkegård, hækken %d' % (i + 1), o_(a, -7.7), o_(c, -7.7), 1.15, 1.3, KH, 232 + i)
h = ny('Østre Kirkegård, kapelporten'); xk = 569.2; [pille(h, xk, y, z) for y, z in ((-927.7, 1.95), (-929.9, 2.3), (-934.2, 2.3))]; slut(h); tremme('Østre Kirkegård, kapelportens gangport', [(xk, -929.4), (xk, -928.2)], 1.5, .13, 1.2); tremme('Østre Kirkegård, kapelportens fløj', [(xk, -933.7), (xk - 2.0, -933.6)], 1.55, .14, 2.0)
h = ny('Østre Kirkegård, kapelportens skilte'); g = G.Face(h, (xk + .43, -934.5), (xk + .43, -933.9)); g.poly([(.3 + .27 * math.cos(t), 1.65 + .27 * math.sin(t)) for t in [i * math.pi / 10 for i in range(20)]], (.60, .03, .03), .02); g.poly([(.3 + .2 * math.cos(t), 1.65 + .2 * math.sin(t)) for t in [i * math.pi / 10 for i in range(20)]], W, .03); g.label(.3, 1.65, .28, .2, .05, '20', '#111111'); g = G.Face(h, (xk + .43, -930.2), (xk + .43, -929.6)); g.rect(.02, .58, 1.3, 1.85, (.10, .42, .33), .03); h.parts = [Point(xk, -929.9).buffer(.05)]; slut(h)
def ceder(n, p, z, w, seed, c=(.095, .140, .078)):                                        # cedar: flat, drooping tiers of boughs round a straight trunk
    R_ = random.Random(seed); h = ny(n); O4.ror(h, p, .42, 0, z * .32, (.115, .085, .062), 8); O4.ror(h, p, .26, z * .32, z * .72, (.115, .085, .062), 7); lag = 15
    for e in range(lag):
        t = e / (lag - 1); zz = z * (.15 + .83 * t); rad = w / 2 * (1 - t) ** .72 * R_.uniform(.84, 1.1) + .35; k = 9 if t < .75 else 6; a0 = R_.uniform(0, 6.3)
        for i in range(k):
            a = a0 + 2 * math.pi * i / k + R_.uniform(-.2, .2); r_ = rad * R_.uniform(.72, 1.1); u = (math.cos(a), math.sin(a)); v = (-u[1], u[0]); pr = [(0, .10), (.35, .30), (.7, .27), (1.0, .06)]; dz = (.10, .05, -.10, -.38 - .35 * (1 - t)); K = [[(p[0] + u[0] * r_ * s + v[0] * m_ * r_ * b_ * R_.uniform(.85, 1.15), p[1] + u[1] * r_ * s + v[1] * m_ * r_ * b_ * R_.uniform(.85, 1.15), zz + d - abs(m_) * .22 * s) for m_ in (-1, 0, 1)] for (s, b_), d in zip(pr, dz)]
            q_ = R_.uniform(.75, 1.3)
            for x_, y_ in zip(K, K[1:]):
                for j in (0, 1): Y = [x_[j], x_[j + 1], y_[j + 1], y_[j]]; h.quad(Y, tuple(q_ * o * .72 for o in c)); h.quad(Y[::-1], tuple(q_ * o * 1.15 for o in c))
            for _ in range(11):
                s = R_.uniform(.3, 1.0); m_ = R_.uniform(-.28, .28); x, y = p[0] + u[0] * r_ * s + v[0] * m_ * r_, p[1] + u[1] * r_ * s + v[1] * m_ * r_; zt = zz - .3 * s * s; d = R_.uniform(.14, .30); g_ = R_.uniform(.6, 1.45); b2 = R_.uniform(0, 6.3); cu, su = math.cos(b2) * d, math.sin(b2) * d; Y = [(x - cu, y - su, zt + .06), (x, y, zt - d * .9), (x + cu, y + su, zt + .06), (x, y, zt + d * .5)]; h.quad(Y, tuple(g_ * o for o in c)); h.quad(Y[::-1], tuple(g_ * o for o in c))
    h.parts = [Point(p).buffer(.4)]; slut(h)
[ceder('Østre Kirkegård, cedertræ %d' % (i + 1), p, z, w, 300 + i) for i, (p, z, w) in enumerate((((566.0, -823.6), 13.5, 12.0), ((567.9, -858.4), 15.0, 13.0), ((567.6, -885.0), 14.5, 13.0), ((566.6, -899.8), 15.5, 13.0)))]
[naal('Østre Kirkegård, takstræ %d' % (i + 1), p, z, w, (.040, .070, .028), 320 + i, .45, 6) for i, (p, z, w) in enumerate((((564.5, -848.0), 2.4, 1.2), ((563.0, -871.5), 2.6, 1.4), ((561.5, -878.5), 2.4, 1.0), ((562.5, -893.0), 2.6, 1.2)))]
plade(N + 'indkørslen', [o_(-806, -7.5), o_(-821, -7.5), (562.5, -821), (562.5, -806)], .045, (.20, .195, .185)); plade('Østre Kirkegård, stien', [o_(-827.4, -7.5), o_(-831.2, -7.5), (561.0, -834.4), (561.4, -830.6)], .045, (.30, .23, .15))
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (614428293, 150356952, 150356951, 614430610, 614427441)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM] + [Polygon([(581, -706), (589, -705), (585, -782), (558, -784), (560, -720)])]
GRUS = (112, 110, 105)
PAVED = [(Polygon([(583, -707), (584.3, -701), (598.4, -603), (606.4, -604), (603.5, -622), (594.5, -684), (591.5, -706)]), GRUS), (Polygon([(558, -784), (585, -783), (583, -806), (577, -823), (520, -823), (520, -784)]), ASP), (Polygon([(577.5, -782), (586.5, -782), (593, -706), (584, -706)]), (92, 91, 88))]
LAWNS = []; NYTRAE = [(x, y, s) for x, y, s in ((560, -826.0, 1.5), (552, -823.8, 1.6), (544.5, -821.0, 1.55), (537, -818.4, 1.7), (529.5, -815.2, 1.6), (522, -812.2, 1.5), (514.5, -809.0, 1.6), (571.6, -906.5, .8), (562.0, -842.0, .9), (556.0, -866.0, 1.0))]
# ---- cars standing at right angles on the gravel between the road and the halls
_R = random.Random(4100); CARS = []
for i in range(27):
    y = -700.5 + i * 2.75
    if i in (3, 7, 12, 17, 18, 23, 26): continue
    x = 587.7 + (y + 762.7) * .1416 - 8.5; CARS.append((round(x + _R.uniform(-.3, .3), 2), y, math.atan2(-1, .14) + (math.pi if _R.random() < .55 else 0) + _R.uniform(-.03, .03), _R.randrange(1 << 16)))
EGNE = Polygon([(594, -622), (607, -622), (595.6, -706), (584, -706)])
TREES = {i: 0 for i in (2321031239, 2321031258, 2321031278, 2321031339, 2321031361, 2321031378, 2321031178, 2321030987, 2321031028, 2321030902)}
