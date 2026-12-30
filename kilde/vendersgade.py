# Vendersgade from Voldgade to Brovejen, with the first houses of Benzonsgade.
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Seen: all fronts towards Vendersgade, the west gable of no. 15, the west side of Perronen, the front of Frikirken and Benzonsgade 4 and 6, the gable of no. 30.
# Guessed: all backs, the west half of the front of no. 15, the wing behind the fire museum, the houses in the yards, the back of Benzonsgade 1.
import math
from shapely.geometry import Polygon, Point, LineString
import gadehuse as G
from gadehuse import B, GLASS, SLATE, TILE, bar, haek, railing
from strandgade import W, BL_, DG, CON, doer, roer, skorst, lys, garage, bue, buet, rude
from stald import HV, SO, BRT, ROT, tag, stakit
from voldgade import vind, form, kurve, RT, RM

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
def linje(a, b): L = math.dist(a, b); return lambda s: (a[0] + (b[0] - a[0]) * s / L, a[1] + (b[1] - a[1]) * s / L)
def sokkel(F, z=.3, c=(.025, .025, .027)): [g.rect(0, g.L, 0, z, c, .03) for g in F]
def kam(h, f, xs, e, r, d, c, w=.3):                                             # raised brick edge along a gable, up the front slope and down the back
    for x in xs:
        for a0, z0, a1, z1 in ((-.1, e, d / 2, e + r), (d / 2, e + r, d + .1, e)):
            T = [f.p(x - w / 2, z0 + .14, -a0), f.p(x + w / 2, z0 + .14, -a0), f.p(x + w / 2, z1 + .14, -a1), f.p(x - w / 2, z1 + .14, -a1)]; h.quad(T, c); h.quad(T[::-1], c)
            for u in (x - w / 2, x + w / 2): S = [f.p(u, z0 - .15, -a0), f.p(u, z1 - .15, -a1), f.p(u, z1 + .14, -a1), f.p(u, z0 + .14, -a0)]; h.quad(S, c); h.quad(S[::-1], c)
MOS = (.30, .135, .065); BLYG = (.17, .185, .20)

# ================= Nykoebing F. Brandmuseum: brick panels in a concrete frame, red gates, blue steel windows
BRI = B(.47, .175, .085); BET = (.40, .39, .36); BLAA = (.045, .10, .26); ROD = (.50, .022, .022)
h = ny('Vendersgade, Brandmuseet'); q = Q((239.2, -468.4), (216.9, -476.9)); L, D, e = 23.86, 10.2, 10.2; F = mur(h, q, 0, L, 0, D, 0, e, BRI); f, r, b, l = F; sadel(h, q, 0, L, 0, D, e, .9, (.10, .10, .105), 's', BRI, .25, (.09, .09, .095)); K = (0.12, 1.42, 4.15, 7.15, 9.5, 12.75, 15.1, 18.45, 20.8, L - .12)
for g, X in ((f, K), (b, K), (r, (.12, 3.4, 6.8, D - .12)), (l, (.12, 3.4, 6.8, D - .12))): [g.rect(x - .14, x + .14, 0, e, BET, .02) for x in X]; [g.rect(0, g.L, z - .13, z + .13, BET, .025) for z in (4.1, 6.5, e - .13)]; g.rect(0, g.L, 0, .25, BET, .03)
def staal(g, x0, x1, z0, z1, nx, nz): g.rect(x0, x1, z0, z1, BLAA, .03); w, k = (x1 - x0 - .08) / nx, (z1 - z0 - .08) / nz; [g.rect(x0 + .04 + i * w + .03, x0 + .04 + (i + 1) * w - .03, z0 + .04 + j * k + .03, z0 + .04 + (j + 1) * k - .03, GLASS, .045) for i in range(nx) for j in range(nz)]
for x0, x1 in ((1.6, 3.98), (7.33, 9.33), (12.92, 14.93), (18.62, 20.63)): staal(f, x0, x1, 7.5, 9.65, 4, 4); staal(f, x0, x1, 5.25, 6.0, 4, 1)
for x0, x1, dr in ((1.6, 3.98, 0), (7.33, 9.33, 1), (12.92, 14.93, 0)):
    f.rect(x0, x1, .02, 3.95, ROD, .035); [f.rect(x0, x1, i * .66, i * .66 + .025, (.32, .015, .015), .045) for i in range(1, 6)]; n = 4; w = (x1 - x0) / n; [f.rect(x0 + i * w + .06, x0 + (i + 1) * w - .06, z, z + .52, GLASS, .05) for i in range(n) for z in (1.4, 2.02)]
    if dr: f.rect(x0 + .45, x0 + 1.45, .05, 2.2, (.42, .018, .018), .055); f.rect(x0 + .6, x0 + 1.3, 1.1, 2.05, GLASS, .065)
f.rect(18.62, 20.63, 2.6, 3.8, (.62, .62, .60), .03); f.label(8.65, 4.85, 6.2, .95, .09, 'BRANDMUSEUM', '#f4e6b4'); f.poly([(11.3, 2.9), (11.75, 2.9), (11.85, 3.4), (11.52, 3.6), (11.2, 3.4)], (.62, .60, .50), .05); [f.box(x, x + .1, 4.5, 4.85, BL_, .3, 0) for x in (5.6, 11.75)]
for x in (6.0, 12.2): P = [f.p(x, 1.55, .05), f.p(x + .07, 1.55, .05), f.p(x + .07, 5.0, 1.9), f.p(x, 5.0, 1.9)]; h.quad(P, W); h.quad(P[::-1], W)
[f.box(x - .5, x + .5, 0, .5, (.060, .064, .068), .85, .2) for x in (6.0, 11.4)]; f.box(-.6, 1.35, 0, .55, (.060, .064, .068), 3.2, 2.3); roer(f, .3, 10)
slut(h, ('Nykøbing F. Brandmuseum', 'kultur', 'museum', f.p(8.3, 0, 2)[:2]))
h = ny('Vendersgade, Brandmuseets sidefløj'); q = Q((234.8, -508.0), (233.1, -484.5)); F = mur(h, q, 0, 23.6, 0, 8.3, 0, 4.4, BRI); sadel(h, q, 0, 23.6, 0, 8.3, 4.4, 1.6, (.12, .12, .125), 's', BRI, .25); [vin(g, [2 + i * 3.2 for i in range(int((g.L - 2) / 3.2))], 1.1, 2.6, 1.5, 3, 2, W) for g in F]; slut(h)

# ================= Perronen and no. 10: two brick gables behind the fence
h = ny('Vendersgade 8, Perronen'); q = Q((260.35, -465.35), (250.7, -466.6)); L, D, e = 9.73, 18.0, 5.6; F = mur(h, q, 0, L, 0, D, 0, e, BRI); f, r, b, l = F; sadel(h, q, 0, L, 0, D, e, 1.55, (.14, .145, .15), 'd', BRI, .35, (.13, .14, .145)); X = lambda s: L - s
f.window(X(4.45), 4.0, 5.3, 1.45, 1, 1, (.62, .62, .60), .07, .05); f.label(X(7.0), 3.5, 2.1, .62, .06, 'PERRONEN', '#6c6f78', '#dfe4ea'); f.rect(X(8.05), X(5.95), 3.12, 3.24, (.30, .50, .05), .065); f.window(X(7.6), 1.0, 2.2, 1.3, 1, 1, W, .07, .05); f.window(X(2.0), 1.0, 2.2, 1.0, 1, 1, W, .07, .05)
[r.window(x, 3.85, 5.0, 1.25, 1, 1, W, .07, .05) for x in (2.3, 4.65, 11.7, 14.3)]; r.rect(6.4, 10.3, 2.95, 5.3, (.045, .045, .05), .03); r.box(6.4, 10.3, 2.85, 2.97, (.55, .55, .53), .25, 0); railing(h, r.p(6.4, 0, .2)[:2], r.p(10.3, 0, .2)[:2], 2.97, 3.95, (.45, .47, .48), .14); r.rect(1.65, 3.25, .1, 2.55, W, .04); [r.rect(1.75 + i * .75, 2.42 + i * .75, .9, 2.45, GLASS, .05) for i in (0, 1)]
[r.window(x, 1.3, 2.5, 1.25, 1, 1, W, .07, .05) for x in (4.75, 12.2, 15.0)]; r.rect(7.5, 9.6, .1, 2.3, GLASS, .04); roer(r, .12, 5.4); [l.window(x, z, z + 1.1, 1.3, 1, 1, W, .07, .05) for x in (2, 5.2, 8.4, 11.6, 14.8) for z in (1.2, 3.9)]; [skorst(h, r, x, 4.6, 6.8, 7.6, (.05, .05, .055), .3) for x in (6, 7.6, 9)]
slut(h, ('Perronen', 'mad', 'bar', f.p(L - 1, 0, 2)[:2]))
h = ny('Vendersgade 10'); q = Q((276.5, -466.0), (267.8, -467.2)); L, D, e = 8.78, 12.2, 6.3; F = mur(h, q, 0, L, 0, D, 0, e, BRI); f, r, b, l = F; sadel(h, q, 0, L, 0, D, e, 1.6, (.14, .145, .15), 'd', BRI, .4, (.13, .14, .145))
f.window(L - 4.55, 4.05, 5.7, 1.75, 2, 1, W, .07, .05); f.rect(L - 5.6, L - 3.7, .7, 2.5, W, .04); f.rect(L - 5.5, L - 4.7, .85, 2.4, GLASS, .05); f.rect(L - 4.55, L - 3.8, 1.3, 2.4, GLASS, .05); [g.window(x, z, z + 1.2, 1.4, 2, 1, W, .07, .05) for g in (r, l, b) for x in ((2, 5, 8, 10.6) if g.L > 9 else (2.5, 6)) for z in (1.2, 4.1)]; slut(h)
h = ny('Vendersgade, murstenslængen i gården'); q = Q((293.2, -494.5), (290.0, -472.4)); F = mur(h, q, 0, 22.3, 0, 6.7, 0, 2.7, BRI); sadel(h, q, 0, 22.3, 0, 6.7, 2.7, 2.4, MOS, 's', BRI, .2); [g.window(x, 1, 2.1, 1.2, 2, 2, W, .07, .05) for g in (F[0], F[2]) for x in (3, 7.5, 12, 16.5, 20)]; slut(h)

# ---- fence with brick piers and wire-mesh panels
h = ny('Vendersgade, hegnet'); A = linje((250.2, -462.95), (287.9, -458.75)); LF = math.dist((250.2, -462.95), (287.9, -458.75)); n = 18; P = [A(.3 + i * (LF - .6) / n) for i in range(n + 1)]; GAL = (.42, .45, .46)
def pille(p, z=2.45, k=.23, v=.111): c, s = math.cos(v), math.sin(v); R = lambda k: [(p[0] + a * c - d * s, p[1] + a * s + d * c) for a, d in ((-k, -k), (k, -k), (k, k), (-k, k))]; h.block(R(k), 0, z, RM, RM); h.block(R(k + .05), z, z + .1, BRI, BRI)
bar(h, P[0], P[-1], .3, .35, (.30, .29, .27)); [pille(p) for p in P]
def net(a, c):
    g = h.face(a, c); x0, x1 = .34, g.L - .34; [g.box(u, u + .05, .45, 2.25, GAL, .025, -.025) for u in (x0, x1 - .05)]; [g.box(x0, x1, u, u + .05, GAL, .025, -.025) for u in (.45, 2.2)]; [g.box(x0 + i * .15, x0 + i * .15 + .012, .5, 2.2, GAL, .008, -.008) for i in range(1, int((x1 - x0) / .15))]; [g.box(x0, x1, .5 + i * .15, .512 + i * .15, GAL, .008, -.008) for i in range(1, 12)]
[net(a, c) for a, c in zip(P, P[1:])]; R_ = [P[0], (248.9, -464.4), (248.4, -467.0)]; [pille(p) for p in R_[1:]]; [net(a, c) for a, c in zip(R_, R_[1:])]; S_ = [(242.1, -467.4), (241.0, -466.9), (239.6, -467.4)]; [pille(p, 2.0) for p in S_]; [net(a, c) for a, c in zip(S_, S_[1:]) if math.dist(a, c) > 1.3]
for x, y in ((247.2, -463.9), (241.7, -465.6)): C = lambda k, m=12: [(x + k * math.cos(2 * math.pi * i / m), y + k * math.sin(2 * math.pi * i / m)) for i in range(m)][::-1]; h.block(C(.75), 0, .5, ROD, (.08, .06, .04)); h.block(C(.09, 6), .5, 1.1, (.12, .08, .05), (.12, .08, .05)); h.block(C(.45, 8), 1.05, 1.4, (.20, .24, .03), (.26, .30, .04))
h.parts = [LineString([P[0], P[-1]]).buffer(.25)]; slut(h)

# ================= no. 14: closed shop, yellow plaster over brown tiles
GUL = (.52, .385, .15); FL = B(.40, .19, .085); BRF = (.10, .035, .022); FB = (.02, .06, .24)
h = ny('Vendersgade 14'); q = Q((298.9, -457.05), (288.25, -458.5)); L, D, e = 10.75, 9.0, 6.4; F = mur(h, q, 0, L, 0, D, 0, e, GUL); f, r, b, l = F; [g.rect(0, g.L, 0, e, B(.36, .33, .25), .012) for g in (r, l)]; sadel(h, q, 0, L, 0, D, e, 3.2, MOS, 's', B(.36, .33, .25), 0); kam(h, f, (.15, L - .15), e, 3.2, D, (.27, .26, .24)); X = lambda s: 10.9 - s
f.rect(0, L, 0, 3.78, FL, .02); [f.rect(0, L, .24 * i, .24 * i + .018, (.20, .10, .05), .026) for i in range(1, 16)]; f.box(0, L, 3.78, 3.92, GUL, .1, 0); f.box(0, L, 6.15, 6.4, (.40, .29, .11), .18, 0); [f.rect(.15 + i * .3, .26 + i * .3, 6.0, 6.15, (.40, .29, .11), .05) for i in range(35)]
for s in (9.47, 7.64, 5.83, 3.9, 1.95): f.rect(X(s) - .68, X(s) + .68, 3.95, 5.98, (.56, .43, .19), .012); f.window(X(s), 4.02, 5.8, 1.0, 2, 2, BRF, .09, .05)
for s0, s1, z0, z1 in ((7.9, 9.85, .5, 2.55), (4.5, 5.9, .5, 2.55)): f.rect(X(s1), X(s0), z0, z1, FB, .04); f.rect(X(s1) + .08, X(s0) - .08, z0 + .08, z1 - .08, (.30, .34, .33), .05)
f.rect(X(6.96), X(5.98), .2, 2.55, FB, .045); f.rect(X(6.8), X(6.14), .5, 2.4, (.30, .34, .33), .055); f.rect(X(3.6), X(.85), 0, 2.75, GUL, .03); f.rect(X(3.5), X(1.15), .05, 2.65, (.085, .030, .018), .04); [f.rect(X(3.4) + i * .56, X(3.4) + .45 + i * .56, z0, z1, (.055, .020, .013), .05) for i in range(4) for z0, z1 in ((.2, .8), (.95, 1.6), (1.75, 2.5))]
[f.rect(X(9.8), X(4.4), z, z + .05, (.10, .055, .03), .06) for z in (3.35, 3.05)]; f.label(X(1.9), 2.95, .4, .24, .04, '14', '#2c2a26'); [f.box(X(s) - .14, X(s) + .14, 3.55, 3.75, BL_, .4, .1) for s in (8.3, 6.4)]; [lys(h, f, X(s), e, 3.2, 4.5, t, w, .6) for s, t, w in ((8.9, .3, .9), (6.0, .45, .5), (4.4, .3, .5), (2.4, .45, .5))]; skorst(h, f, X(5.7), 4.5, 9.0, 10.3, (.30, .10, .055)); roer(f, .1, 6.2, (.30, .13, .06)); vin(b, (2, 5, 8), 1, 2.4, 1.2, 2, 2, W); vin(b, (2, 5, 8), 4, 5.5, 1.1, 2, 2, W); slut(h)

# ================= nos. 16, 18 and 20: low houses with tile roofs
A = linje((298.75, -457.1), (316.8, -457.8)); GRA = (.33, .325, .315)
def lav(n, s1, s0, e, r, D, c, roof): h = ny(n); q = Q(A(s1), A(s0)); L = s1 - s0; F = mur(h, q, 0, L, 0, D, 0, e, c); sadel(h, q, 0, L, 0, D, e, r, roof, 's', c, 0); return h, q, L, F
h, q, L, (f, r, b, l) = lav('Vendersgade 16', 5.35, .15, 3.1, 3.7, 8.4, GRA, MOS); f.rect(0, L, 0, .22, (.24, .235, .225), .03); f.box(0, L, 2.98, 3.1, BLYG, .15, 0); kam(h, f, (.1,), 3.1, 3.7, 8.4, (.36, .15, .08)); f.rect(2.55, 4.35, 1.0, 2.5, BL_, .035); [f.rect(2.6 + i * .435, 2.99 + i * .435, z0, z1, GLASS, .05) for i in range(4) for z0, z1 in ((1.05, 1.9), (1.95, 2.45))]
f.rect(.75, 1.75, .15, 2.45, W, .04); f.rect(.9, 1.6, .3, 2.3, (.12, .07, .05), .05); f.poly([(1.25, 1.05), (1.5, 1.5), (1.25, 1.95), (1.0, 1.5)], W, .06); f.box(.6, 1.9, 0, .15, (.34, .33, .31), .35, 0); tag(h, f, 3.45, 3.45, 1.6, 1.55, 2.6, (.085, .095, .115), (.10, .11, .13), -.5); f.window(3.45, 3.62, 4.95, 1.1, 2, 2, BL_, .07, -.44); lys(h, f, 1.2, 3.1, 3.7, 4.2, .45, .6, .5); skorst(h, f, 2.0, 4.2, 6.3, 7.6, (.32, .11, .06)); vin(b, (1.3, 3.8), 1, 2.2, 1, 2, 2, W); slut(h)
h, q, L, (f, r, b, l) = lav('Vendersgade 18', 10.4, 5.35, 3.1, 3.7, 8.4, GRA, MOS); f.rect(0, L, 0, .22, (.24, .235, .225), .03); f.box(0, L, 2.85, 3.1, (.42, .28, .09), .13, 0); f.window(1.75, 1.05, 2.4, 1.45, 3, 2, W, .08, .05); f.box(.95, 2.55, .92, 1.03, (.24, .235, .225), .1, 0); f.rect(3.5, 4.5, .15, 2.45, (.22, .018, .025), .04); f.rect(3.68, 4.32, 1.75, 2.3, GLASS, .05); f.box(3.35, 4.65, 0, .15, (.34, .33, .31), .35, 0)
tag(h, f, 2.7, 3.45, 1.6, 1.5, 2.6, BLYG, (.20, .215, .225), -.5); f.window(2.7, 3.65, 4.9, 1.15, 3, 2, W, .07, -.44); skorst(h, f, 4.2, 4.2, 6.3, 7.5, (.42, .40, .36)); [roer(f, x, 3.0) for x in (.1, L - .1)]; vin(b, (1.3, 3.8), 1, 2.2, 1, 2, 2, W); slut(h)
HVI = (.60, .59, .54); h, q, L, F = lav('Vendersgade 20', 18.1, 10.4, 3.3, 3.8, 8.6, HVI, ROT); f, r, b, l = F; sokkel(F); f.box(0, L, 3.12, 3.3, (.62, .60, .53), .14, 0); [f.rect(.1 + i * .25, .2 + i * .25, 3.0, 3.12, (.62, .60, .53), .04) for i in range(30)]; kam(h, f, (L - .15,), 3.3, 3.8, 8.6, (.33, .31, .28))
for x in (1.2, 4.55, 6.3): buet(f, x, .95, 2.55, .98, 2, 3, W, .1); f.box(x - .6, x + .6, .82, .94, W, .1, 0)
f.label(.28, 2.3, .22, .2, .05, '20', '#ffffff', '#22305c'); roer(f, .08, 3.1); l.rect(4.9, 5.8, .15, 2.3, W, .04); l.rect(5.05, 5.65, 1.1, 2.15, GLASS, .05); [l.window(x, 3.7, 4.7, .75, 2, 2, W, .07, .05) for x in (3.4, 5.0)]; l.box(6.4, 6.8, 1.3, 1.65, W, .18, 0); skorst(h, f, 2.7, 4.3, 6.7, 7.9, (.36, .12, .07)); vin(b, (2, 5.5), 1, 2.3, 1, 2, 2, W); slut(h)
h = ny('Vendersgade, garagen i gården'); q = Q((324.3, -474.9), (316.0, -473.7)); F = mur(h, q, 0, 8.4, 0, 7.5, 0, 2.6, HVI); sadel(h, q, 0, 8.4, 0, 7.5, 2.6, 2.6, MOS, 's', HVI, .25); F[0].rect(1.0, 7.4, .02, 2.25, (.028, .026, .025), .04); [F[0].rect(x, x + .03, .02, 2.25, (.06, .055, .05), .05) for x in (2.6, 4.2, 5.8)]; slut(h)
h = ny('Vendersgade, pullerter og spande')
for x, y in ((318.9, -457.4), (321.4, -457.9)): h.block([(x - .06, y - .06), (x + .06, y - .06), (x + .06, y + .06), (x - .06, y + .06)], 0, 1.0, (.35, .30, .26), (.3, .26, .22))
for i in range(4): x, y = 317.75, -462.4 - i * .75; h.block([(x - .3, y - .3), (x + .3, y - .3), (x + .3, y + .3), (x - .3, y + .3)], 0, 1.05, (.028, .029, .031), (.04, .041, .043))
h.parts = [Point(317.75, -463.5).buffer(.5)]; slut(h)

# ================= nos. 22 and 24
A = linje((323.2, -458.6), (343.8, -463.9)); HV2 = (.68, .665, .61)
h = ny('Vendersgade 22'); q = Q(A(12.6), A(.6)); L, D, e = 12.0, 8.8, 4.05; X = lambda s: 12.6 - s; F = mur(h, q, 0, L, 0, D, 0, e, HV2); f, r, b, l = F; sokkel(F, .38); f.box(0, L, e - .22, e, (.30, .31, .32), .2, 0); [f.rect(.1 + i * .22, .2 + i * .22, e - .34, e - .22, (.62, .60, .53), .05) for i in range(54)]
zr, zk = 9.0, 6.65; prof = [(-.15, e), (.75, zk), (D / 2, zr), (D - .75, zk), (D + .15, e)]
for (d0, z0), (d1, z1) in zip(prof, prof[1:]): S = [(*q(0, d0), z0), (*q(L, d0), z0), (*q(L, d1), z1), (*q(0, d1), z1)]; h.slope(S if d0 < D / 2 - .01 else [S[3], S[2], S[1], S[0]], ROT)
r.poly([(d, z) for d, z in [(0, e), (D, e), (D - .75, zk), (D / 2, zr), (.75, zk)]], HV2); l.poly([(D - d, z) for d, z in [(D, e), (0, e), (.75, zk), (D / 2, zr), (D - .75, zk)]], HV2)
for s in (2.9, 5.65, 11.1): f.window(X(s), 1.25, 2.72, 1.05, 2, 3, W, .08, .05); f.box(X(s) - .62, X(s) + .62, 1.1, 1.22, (.13, .14, .15), .12, 0)
f.rect(X(9.0), X(7.9), .35, 2.75, W, .04); f.rect(X(8.85), X(8.05), .75, 2.6, GLASS, .05); [(kvist(h, f, X(s), 4.2, 1.5, 2.0, 1.6, BLYG, (.13, .14, .15), .02, 2), f.window(X(s), 4.4, 6.0, 1.1, 2, 3, W, .08, .06)) for s in (2.8, 5.65, 8.5, 11.2)]
f.label(X(.95), 2.6, .22, .2, .05, '22', '#ffffff', '#22305c'); roer(f, L - .08, 3.8); r.window(4.6, 1.2, 2.6, .8, 2, 3, W, .07, .05); r.window(6.0, 4.6, 5.3, .5, 1, 1, W, .07, .05); r.box(2.0, 3.1, .95, 1.9, W, .2, 0); skorst(h, f, X(6.8), 4.4, 8.6, 9.9, (.40, .15, .08)); lys(h, f, X(8.5), 7.2, 1.8, 3.0, .5, .7, .6); vin(b, (2, 5, 8, 10.5), 1.1, 2.6, 1.05, 2, 3, W); slut(h)
h = ny('Vendersgade 24'); q = Q(A(20.95), A(12.6)); L, D, e = 8.35, 7.6, 3.2; GB = (.215, .195, .18); F = mur(h, q, 0, L, 0, D, 0, e, GB); f, r, b, l = F; l.rect(0, D, 0, e, B(.40, .32, .18), .012); sokkel((f, b), .3); P4 = [q(-.1, -.3), q(L, -.3), q(L, D), q(-.1, D)]; h.block(P4, e, e + .14, (.09, .09, .095), (.13, .13, .135)); [f.rect(.1 + i * .3, .24 + i * .3, e - .16, e - .02, (.50, .48, .42), .06) for i in range(27)]
for x in (1.15, 2.85, 4.5, 6.0): f.window(x, .82, 2.25, 1.0, 2, 2, W, .08, .05); f.box(x - .6, x + .6, .68, .8, (.12, .13, .14), .12, 0)
f.rect(7.0, 7.95, .15, 2.45, W, .04); f.rect(7.15, 7.8, .6, 2.3, GLASS, .05); [f.box(x, x + .6, 0, 1.05, c, .7, .1) for x, c in ((3.35, (.03, .03, .032)), (2.55 + 2.2, (.03, .06, .065)))]; f.label(6.75, 1.9, .2, .2, .04, '24', '#d8d8d4'); roer(f, .1, 3.1); vin(b, (2, 5), 1, 2.2, 1.1, 2, 2, W); slut(h)
h = ny('Vendersgade, baghusene'); q = Q((351.6, -481.0), (344.4, -478.9)); F = mur(h, q, 0, 7.5, 0, 6.5, 0, 2.6, (.42, .41, .39)); fladt(h, F, 2.7, (.12, .12, .125), (.14, .14, .145)); slut(h)

# ================= nos. 26 and 28
A = linje((345.6, -464.6), (360.0, -468.4)); LILLA = (.25, .225, .23)
h = ny('Vendersgade 26'); q = Q(A(7.05), A(-.35)); L, D, e, k = 7.4, 7.6, 3.25, 3.3; X = lambda s: 7.05 - s; F = mur(h, q, 0, L, 0, D, 0, e, LILLA); f, r, b, l = F; sokkel(F, .28); sadel(h, q, 0, L, 0, D, e, k, ROT, 's', LILLA, 0); kam(h, f, (.15, L - .15), e, k, D, (.35, .33, .30), .26); f.box(0, L, e - .12, e, BLYG, .15, 0)
for s in (3.4, 5.75): f.window(X(s), 1.15, 2.65, 1.0, 2, 3, W, .08, .05); f.box(X(s) - .58, X(s) + .58, 1.02, 1.13, (.12, .12, .125), .1, 0)
f.rect(X(1.6), X(.6), .4, 2.65, W, .04); [f.rect(X(1.6) + .14 + i * .38, X(1.6) + .48 + i * .38, 1.45, 2.5, GLASS, .05) for i in (0, 1)]; [f.box(X(1.75), X(.45), s * .2, s * .2 + .2, (.38, .37, .35), .75 - s * .35, 0) for s in (0, 1)]; f.label(X(.15), 2.05, .42, .3, .05, '26', '#e6e6e6')
tag(h, f, X(4.35), 3.65, 1.75, 1.45, 2.6, (.64, .63, .60), ROT, -.45); roer(f, L - .08, 3.1); vin(b, (2, 5.4), 1, 2.3, 1, 2, 2, W); slut(h)
h = ny('Vendersgade, plankeværket ved nr. 26'); stakit(h, [A(7.8), A(7.08)], 2.1, (.17, .125, .085), .13, .12, 2.0); slut(h)
LB = (.42, .475, .56); h = ny('Vendersgade 28'); q = Q(A(15.9), A(7.8)); L, D, e, k = 8.1, 7.2, 4.1, 3.4; F = mur(h, q, 0, L, 0, D, 0, e, LB); f, r, b, l = F; sokkel(F, .45); sadel(h, q, 0, L, 0, D, e, k, ROT, 's', LB, .02); kam(h, f, (L - .13,), e, k, D, (.36, .34, .31), .26); f.box(0, L, e - .32, e - .02, (.52, .55, .55), .15, 0)
for s, w in ((9.2, .75), (10.9, 1.1), (12.7, 1.1), (14.4, 1.1)): x = 15.9 - s; f.window(x, 1.45, 2.8, w, 2, 3, W, .08, .05); f.box(x - w / 2 - .12, x + w / 2 + .12, 1.28, 1.43, (.36, .41, .50), .13, 0)
f.label(15.9 - 11.7, 3.15, .24, .2, .05, '28', '#ffffff', '#22305c'); [linjer(f, x - .25, x + .3, .4, 2.3, .22, (.05, .05, .055), .06, .02) or [f.rect(x - .03, x + .23, z, z + .02, (.05, .05, .055), .06) for z in (.6, 1.0, 1.4, 1.8, 2.2)] for x in (15.9 - 13.5, 15.9 - 10.0)]
roer(f, L - .06, 3.9); lys(h, f, 15.9 - 9.4, e, k, 3.6, .3, .9, .7); ee = h.face(q(0, D), q(0, 0)); [ee.window(x, 4.35, 5.65, 1.0, 2, 3, W, .07, .06) for x in (2.6, 4.6)]; ee.window(2.6, 1.45, 2.8, 1.35, 3, 3, W, .07, .06); ee.window(5.3, 1.45, 2.8, 1.2, 2, 3, W, .07, .06); [ee.box(x - .7, x + .7, 1.3, 1.43, (.36, .41, .50), .12, 0) for x in (2.6, 5.3)]; ee.rect(0, D, 2.98, 3.02, (.30, .35, .42), .02); vin(b, (2.2, 5.8), 1.2, 2.5, 1, 2, 3, W); slut(h)

# ================= Benzonsgade: Frikirken, nos. 4 and 6 and the blue house
A = linje((361.0, -468.7), (351.8, -499.8)); BG = (.27, .31, .345); BU = (.125, .145, .17)
h = ny('Benzonsgade 2, indgangen'); q = Q(A(9.75), A(7.25)); F = mur(h, q, 0, 2.5, .05, 6.5, 0, 3.8, LB); sadel(h, q, 0, 2.5, .05, 6.5, 3.8, 2.3, ROT, 's', LB, 0); f = F[0]; f.rect(0, 2.5, 0, .4, BL_, .03); f.box(0, 2.5, 3.55, 3.8, (.52, .55, .55), .12, 0); f.rect(.55, 1.5, .4, 2.75, W, .04); f.box(.35, 1.7, 0, .38, (.36, .35, .33), .6, 0); f.box(1.85, 2.15, 1.3, 1.65, BL_, .15, 0); slut(h)
h = ny('Benzonsgade 2A, Frikirken'); q = Q(A(30.0), A(9.75)); L, D, e = 20.25, 8.0, 7.0; X = lambda s: 30.0 - s; F = mur(h, q, 0, L, 0, D, 0, 5.4, BG); f, r, b, l = F; YB = B(.44, .36, .22); f.rect(0, L, 5.4, e, BG); f.rect(0, L, 0, .3, BU, .03)
for z, inv in ((l, 1), (r, 0)): z.rect(0, D, 0, 5.4, YB if inv else BG, .012); z.poly([(0, 5.4), (D, 5.4), (D, e)] if inv else [(0, 5.4), (D, 5.4), (0, e)], YB if inv else BG, .012)
R = [(*q(-.1, -.2), e + .08), (*q(L + .1, -.2), e + .08), (*q(L + .1, D + .1), 5.44), (*q(-.1, D + .1), 5.44)]; h.quad(R, (.13, .13, .135)); f.box(-.05, L + .05, e - .12, e + .1, (.52, .53, .53), .2, 0)
for s in (28.6, 24.7, 21.2, 17.9, 14.9, 11.9): f.window(X(s), 4.75, 5.98, 1.45, 3, 3, W, .06, .05); f.box(X(s) - .85, X(s) + .85, 4.6, 4.73, BU, .1, 0)
for s in (24.7, 21.2, 17.9, 14.9, 11.9): f.window(X(s), 1.62, 2.82, 1.45, 3, 3, W, .06, .05); f.box(X(s) - .85, X(s) + .85, 1.47, 1.6, BU, .1, 0)
f.rect(X(29.45), X(27.95), .45, 2.8, W, .04); [f.rect(X(29.45) + .15 + i * .7, X(29.45) + .65 + i * .7, 1.2, 2.65, GLASS, .05) for i in (0, 1)]; [f.box(X(29.7), X(27.4), s * .15, s * .15 + .15, (.36, .35, .33), 1.1 - s * .3, 0) for s in range(3)]; railing(h, f.p(X(27.3), 0, .15)[:2], f.p(X(27.3), 0, 1.2)[:2], .3, 1.3, BL_, .5)
f.label(X(21.6), 4.0, 5.4, .95, .07, 'FRIKIRKEN', '#e8eaec'); f.label(X(20.4), 3.55, 3.2, .24, .07, 'PENTECOSTAL CHURCH', '#e8eaec'); [roer(f, x, 6.8, (.42, .44, .46)) for x in (X(25.9), L - .1)]; vin(b, (2.5, 6, 10, 14, 18), 1.3, 2.7, 1.3, 2, 2, W); slut(h, ('Frikirken Nykøbing Falster', 'service', 'place_of_worship', f.p(X(28.7), 0, 2)[:2]))
A = linje((351.5, -501.1), (347.5, -515.8))
for n, s1, s0, c, wins, dor in (('Benzonsgade 2B', 6.75, -.85, (.52, .295, .068), ((.55, 1.0), (2.65, .95), (5.1, 1.55)), (1.95, 1.5)), ('Benzonsgade 4', 15.0, 6.75, (.34, .37, .41), ((8.4, 1.15), (10.6, 1.2), (12.9, 1.3)), (9.95, 1.7))):
    h = ny(n); q = Q(A(s1), A(s0)); L, D, e, k = s1 - s0, 8.2, 3.45, 3.6; F = mur(h, q, 0, L, 0, D, 0, e, c); f, r, b, l = F; sokkel(F, .25, (.10, .105, .115)); sadel(h, q, 0, L, 0, D, e, k, ROT, 's', c, .02); f.box(0, L, e - .2, e, tuple(v * .85 for v in c), .14, 0)
    if s0 < 0: r.rect(0, D, 0, e, YB, .012); kam(h, f, (.14,), e, k, D, ROT, .24)
    for s, w in wins: buet(f, s1 - s, 1.18, 2.9, w, 2 if w < 1.5 else 3, 3, W, .08); f.box(s1 - s - w / 2 - .12, s1 - s + w / 2 + .12, 1.02, 1.16, tuple(v * .6 for v in c), .12, 0)
    tag(h, f, s1 - dor[0] - 1.2 * (s0 < 0), 3.75, dor[1] + .2, 1.5, 2.6, (.15, .16, .17), (.12, .13, .14), -.4); f.window(s1 - dor[0] - 1.2 * (s0 < 0), 3.95, 5.15, dor[1] - .25, 2, 2, W, .07, -.34); roer(f, .1 if s0 > 0 else L - .1, 3.3); s0 > 0 and [l.window(x, 4.0, 5.2, .75, 2, 2, W, .08, .05) for x in (3.0, 5.6)]; vin(b, (2, 5.5), 1, 2.3, 1.1, 2, 2, W); slut(h)
h = ny('Benzonsgade, plankeværket'); stakit(h, [(346.5, -518.9), (347.3, -516.0)], 1.9, (.20, .17, .14), .13, .12, 1.6); slut(h)

# ================= Benzonsgade 1 on the corner (yellow, once no. 30) and the low house next to it
GU = (.52, .295, .068); h = ny('Vendersgade 30'); q = Q((378.5, -473.4), (370.0, -471.1)); L, D, e, k = 8.8, 8.7, 3.85, 3.85; F = mur(h, q, 0, L, 0, D, 0, e, GU); f, r, b, l = F; sokkel(F, .75); sadel(h, q, 0, L, 0, D, e, k, ROT, 's', GU, .03); f.box(0, L, e - .25, e, (.50, .30, .07), .16, 0); roer(f, L - .06, 3.7, (.42, .44, .46))
for x in (1.2, 3.1, 7.6): buet(f, x, 1.5, 3.1, .95, 2, 3, W, .1); f.box(x - .58, x + .58, 1.36, 1.48, BL_, .12, 0)
doer(f, 5.5, .75, 3.0, 1.0, W, .05, 1); [f.box(4.6, 6.6, s * .19, s * .19 + .19, (.36, .35, .33), 1.5 - s * .33, 0) for s in range(4)]; railing(h, f.p(4.6, 0, .2)[:2], f.p(4.6, 0, 1.4)[:2], .7, 1.65, BL_, .2)
gv = r; [buet(gv, x, 4.55, 5.75, .95, 2, 3, W, .1) for x in (3.2, 5.2)]; [gv.box(x - .55, x + .55, 4.42, 4.53, (.13, .13, .135), .1, 0) for x in (3.2, 5.2)]; skorst(h, f, 4.6, 4.35, 7.3, 8.4, (.26, .24, .22)); lys(h, f, 6.6, e, k, 4.35, .4, .6, .7); vin(l, (2.5, 6), 1.5, 3.0, 1, 2, 3, W); vin(b, (2.5, 6), 1.5, 3.0, 1, 2, 3, W); slut(h)
h = ny('Benzonsgade 1'); A1 = linje((366.5, -484.0), (362.9, -497.0)); q = Q(A1(0), A1(10.3)); L, D, e, k = 10.3, 5.6, 3.1, 3.6; G1 = (.43, .25, .058); F = mur(h, q, 0, L, 0, D, 0, e, G1); f, r, b, l = F; sokkel(F, .7); sadel(h, q, 0, L, 0, D, e, k, ROT, 'd', G1, .06)
for x, w in ((1.83, 1.4), (5.55, 1.5)): f.window(x, 1.17, 2.4, w, 3, 1, W, .09, .05); f.box(x - w / 2 - .12, x + w / 2 + .12, 1.04, 1.16, BL_, .1, 0)
f.window(5.13, 3.97, 4.9, 1.2, 2, 1, W, .09, .05); f.box(4.4, 5.86, 3.86, 3.96, BL_, .1, 0); f.rect(3.2, 4.12, .42, 2.4, W, .05); [f.rect(3.33 + i * .23, 3.5 + i * .23, 1.25, 2.28, GLASS, .065) for i in range(3)]; f.rect(3.33, 3.99, .52, 1.1, (.60, .60, .59), .062); f.box(2.5, 4.35, 0, .2, (.36, .35, .33), .75, 0); f.box(3.05, 4.25, .2, .4, (.36, .35, .33), .4, 0)
f.rect(7.2, 9.6, .02, 2.42, W, .045); [f.rect(a, c, 1.92, 2.34, GLASS, .06) for a, c in ((7.27, 8.4), (8.47, 9.53))]; [f.rect(7.25 + i * .195, 7.265 + i * .195, .05, 1.86, (.40, .40, .39), .06) for i in range(1, 12)]; f.rect(8.39, 8.42, .05, 1.86, (.2, .2, .2), .062)
vin(r, (2, 5), 1.2, 2.4, 1.2, 2, 2, W); vin(b, (2.2, 7.5), 1.2, 2.4, 1.2, 2, 2, W); lys(h, l, 4.6, .1, .1, 1, .01, .01, .01) if 0 else None; slut(h)
h = ny('Benzonsgade 1, garagen'); q = Q(A1(10.3), A1(13.3)); TR = (.52, .33, .12); F = mur(h, q, 0, 3.0, .12, 4.2, 0, 2.35, TR); f, r, b, l = F; fladt(h, F, 2.4, (.26, .09, .06), (.55, .56, .57)); [g.rect(i * .17, i * .17 + .016, 0, 2.3, (.30, .18, .06), .012) for g in (f, r, l) for i in range(1, int(g.L / .17))]; f.rect(.25, 2.72, .02, 2.05, W, .04); [f.rect(.25 + i * .165, .265 + i * .165, .05, 2.0, (.42, .42, .41), .055) for i in range(1, 15)]; slut(h)
h = ny('Benzonsgade 1, lågen'); stakit(h, [(367.6, -479.9), (366.45, -484.0)], 1.7, W, .13, .12, 1.7); slut(h)
kugle = lambda h, x, y, z, a, c, m=10: [h.quad([(x + a * math.cos(v1) * math.cos(u1), y + a * math.cos(v1) * math.sin(u1), z + a * .85 * math.sin(v1)), (x + a * math.cos(v1) * math.cos(u2), y + a * math.cos(v1) * math.sin(u2), z + a * .85 * math.sin(v1)), (x + a * math.cos(v2) * math.cos(u2), y + a * math.cos(v2) * math.sin(u2), z + a * .85 * math.sin(v2)), (x + a * math.cos(v2) * math.cos(u1), y + a * math.cos(v2) * math.sin(u1), z + a * .85 * math.sin(v2))], c) for i in range(m) for j in range(6) for u1, u2, v1, v2 in ((2 * math.pi * i / m, 2 * math.pi * (i + 1) / m, -math.pi / 2 + math.pi * j / 6, -math.pi / 2 + math.pi * (j + 1) / 6),)]
h = ny('Vendersgade 30, de klippede buske'); kugle(h, 374.6, -468.7, 1.35, .95, (.035, .075, .025)); kugle(h, 372.4, -470.0, .55, .5, (.05, .10, .03)); h.block([(374.5, -468.8), (374.7, -468.8), (374.7, -468.6), (374.5, -468.6)], 0, .7, (.10, .07, .05), (.1, .07, .05)); h.parts = [Point(374.6, -468.7).buffer(.4)]; slut(h)

# ================= no. 15: long block clad in grey slate with a strip of red brick at the west corner
SK, SK2, MB = (.135, .143, .168), (.085, .09, .108), (.05, .054, .062); MUR = B(.47, .20, .10); N1 = linje((248.0, -450.0), (283.3, -445.0))
h = ny('Vendersgade 15'); q = Q(N1(0), N1(35.65)); L, D, e = 35.65, 11.3, 10.6; F = mur(h, q, 0, L, 0, D, 0, e, SK); f, r, b, l = F; sadel(h, q, 0, L, 0, D, e, 1.3, (.16, .165, .17), 's', SK, .3, (.12, .125, .13))
def plader(g, x0, x1, z0, z1):                                                   # slate slabs laid in courses of different height
    z, i = z0, 0
    while z < z1 - .1: k = (.62, .42, .52)[i % 3]; g.rect(x0, x1, z, z + .018, SK2, .012); [g.rect(x, x + .018, z, min(z + k, z1), SK2, .012) for x in [x0 + (.4 + .37 * (i % 4)) + j * 1.55 for j in range(int((x1 - x0) / 1.55))] if x < x1]; z += k; i += 1
f.rect(0, 2.8, 0, e, MUR, .02); plader(f, 2.8, L, 1.3, e); plader(l, 0, D, 2.3, e); plader(r, 0, D, 1.3, e); f.rect(2.8, L, 0, 1.3, SK2, .01); f.rect(0, L, 0, .45, BL_, .03); f.box(0, L, e - .12, e + .02, MB, .25, 0); f.label(1.4, 1.6, .5, .6, .05, '', '#22252a', '#c9d2d6')
def glasbaand(g, x0, x1, z0, z1, n, lukket=True):
    g.rect(x0 - .08, x1 + .08, z0 - .08, z1 + .08, MB, .02)
    if not lukket: g.rect(x0, x1, z0, z1, (.10, .105, .12), .03); g.rect(x0 + .1, x1 - .1, z0, z0 + .62, GLASS, .04); g.rect(x0, x1, z0 + .62, z0 + .7, W, .05); return
    g.rect(x0, x1, z0, z1, W, .035); w = (x1 - x0 - .06) / n; [g.rect(x0 + .03 + i * w + .035, x0 + .03 + (i + 1) * w - .035, z0 + .07, z1 - .07, GLASS, .05) for i in range(n)]
for dx, sg in ((0, 1), (35.9, -1)):                                               # the west half is taken as the mirror image of the east half
    X = lambda x: dx + sg * x
    def bd(x0, x1): a_, c_ = X(x0), X(x1); return min(a_, c_), max(a_, c_)
    for i, z in enumerate((2.62, 5.5, 8.4)):
        glasbaand(f, *bd(20.35, 23.9), z, z + 1.45, 4, i != 1 or sg < 0); 
        if sg > 0: glasbaand(f, *bd(16.4, 19.95), z, z + 1.45, 4)
        f.window(X(25.05), z, z + 1.25, 1.05, 2, 1, W, .07, .05); f.window(X(31.7), z + .05, z + 1.2, .85, 1, 1, W, .07, .05)
        if sg > 0: glasbaand(f, *bd(33.0, 35.3), z, z + 1.35, 4)
    [f.window(X(28.4), z, z + 1.1, 1.9, 3, 1, W, .07, .05) for z in (4.2, 7.15)]
    x0, x1 = bd(27.3, 29.7); f.rect(x0, x1, .3, 2.5, W, .045); w = (x1 - x0) / 3; [f.rect(x0 + i * w + .08, x0 + (i + 1) * w - .08, .4, 2.4, GLASS, .055) for i in range(3)]; f.box(x0 - .3, x1 + .3, 0, .28, (.36, .35, .33), .9, 0); f.label(X(26.8), 2.1, .55, .55, .04, '15' if sg > 0 else '13', '#17181a')
[f.window(3.9 + i * .0, z, z + 1.25, 1.05, 2, 1, W, .07, .05) for i, z in enumerate((2.62, 5.5, 8.4))]
for x0, x1 in ((3.1, 6.6), (9.0, 15.4), (15.8, 26.6), (30.2, 35.4)): n = max(2, round((x1 - x0) / 1.8)); f.rect(x0, x1, .55, 1.2, W, .04); w = (x1 - x0) / n; [f.rect(x0 + i * w + .05, x0 + (i + 1) * w - .05, .62, 1.13, GLASS, .05) for i in range(n)]
for d, w, n in ((3.05, 2.1, 3), (7.8, 1.9, 3)): [l.window(D - d, z, z + 1.1, w, n, 1, W, .07, .05) for z in (2.75, 5.45, 8.0)]
l.rect(.6, D - .7, 0, 2.0, (.13, .135, .15), .02); [garage(l, 1.95 + i * 2.8, 2.55, 1.95, (.20, .21, .235), .03) for i in range(4)]; l.box(0, D, 2.0, 2.22, SK2, .7, 0); roer(l, 6.0, 10.4, (.17, .18, .2)); roer(f, 2.75, 10.4, (.17, .18, .2)); [vin(b, [1.8 + i * 3.4 for i in range(10)], z, z + 1.3, 1.7, 2, 1, W) for z in (2.7, 5.5, 8.3)]; slut(h)
h = ny('Vendersgade 15, betonmurene'); bar(h, (247.3, -450.6), (239.7, -451.4), .22, .95, (.33, .325, .31)); bar(h, (246.0, -439.4), (238.8, -440.6), .22, .85, (.33, .325, .31)); h.parts = [LineString([(247.3, -450.6), (239.7, -451.4)]).buffer(.15)]; slut(h)
h = ny('Vendersgade, hækken på hjørnet'); haek(h, (225.6, -449.3), (236.2, -452.2), .9, 1.15, 21); slut(h)

# ================= no. 17: flats with two bays and shaped gables, blue glazed roof tiles
RB = B(.235, .085, .055); GP = (.33, .345, .355); HB = (.66, .65, .61); BT = (.035, .045, .085); A = linje((283.3, -445.0), (313.4, -444.2))
h = ny('Vendersgade 17'); q = Q(A(0), A(18.65)); L, D, e = 18.65, 10.6, 11.4; F = mur(h, q, 0, L, 0, D, 0, e, RB); f, r, b, l = F; [g.rect(0, g.L, 0, e, B(.40, .33, .20), .012) for g in (r, l)]; sadel(h, q, 0, L, 0, D, e, 4.6, BT, 's', B(.40, .33, .20), 0); kam(h, f, (.14, L - .14), e, 4.6, D, (.30, .27, .22), .26)
f.rect(0, L, 0, 4.15, GP, .02); [f.rect(0, L, z, z + .035, (.20, .21, .22), .03) for z in (.6, 1.15, 1.7, 2.25, 2.8, 3.35, 3.9)]; f.box(0, L, 4.15, 4.9, HB, .08, 0); f.box(0, L, 4.9, 5.0, HB, .16, 0); f.box(0, L, 4.15, 4.25, HB, .12, 0); f.box(0, L, e - .3, e, (.13, .15, .14), .28, 0)
def husvind(g, x, z0, z1, w, nx=2, b=True): g.rect(x - w / 2, x + w / 2, z0, z1, W, .05); n = nx; pw = (w - .08) / n; zt = z1 - .42; [g.rect(x - w / 2 + .04 + i * pw + .035, x - w / 2 + .04 + (i + 1) * pw - .035, z0 + .07, zt - .04, GLASS, .065) for i in range(n)]; [g.rect(x - w / 2 + .07 + i * (w - .14) / (2 * n) + .015, x - w / 2 + .07 + (i + 1) * (w - .14) / (2 * n) - .015, zt + .03, z1 - .06, GLASS, .065) for i in range(2 * n)]; g.box(x - w / 2 - .1, x + w / 2 + .1, z0 - .12, z0, (.15, .10, .08), .08, 0); b and g.poly([(x - w / 2 - .15, z1 + .08), (x + w / 2 + .15, z1 + .08), (x + w / 2 + .1, z1 + .28), (x + .15, z1 + .42), (x - .15, z1 + .42), (x - w / 2 - .1, z1 + .28)], (.21, .075, .045), .03)
for x, w in ((2.4, 1.75), (8.45, 1.15), (10.85, 1.15), (16.5, 1.75)): [husvind(f, x, z, z + 1.65, w, 3 if w > 1.5 else 2) for z in (5.3, 8.4)]
for c in (5.5, 14.0):                                                             # the bays, resting on a white base
    R = [f.p(c - 1.65, 0, 0)[:2], f.p(c - 1.2, 0, .95)[:2], f.p(c + 1.2, 0, .95)[:2], f.p(c + 1.65, 0, 0)[:2]]; R2 = [f.p(c - 1.85, 0, 0)[:2], f.p(c - 1.35, 0, 1.1)[:2], f.p(c + 1.35, 0, 1.1)[:2], f.p(c + 1.85, 0, 0)[:2]]
    G3 = [h.face(R[i], R[i + 1]) for i in range(3)]; [g.rect(0, g.L, 5.0, 11.4, RB) for g in G3]; B3 = [h.face(R2[i], R2[i + 1]) for i in range(3)]; [(g.rect(0, g.L, 4.1, 5.0, HB), g.box(0, g.L, 4.88, 5.02, HB, .06, 0)) for g in B3]; h.quad([(*p, 4.1) for p in R2][::-1], (.45, .44, .42)); h.quad([(*p, 5.0) for p in R2], HB)
    g = G3[1]; m = g.L / 2; [husvind(g, m, z, z + 1.65, 1.35, 2, False) for z in (5.45, 8.5)]; bue(g, m, 10.3, 10.95, 1.5, (.21, .075, .045), .25, .02); [z.window(z.L / 2, a, a + 1.55, .55, 1, 2, W, .07, .04) for z in (G3[0], G3[2]) for a in (5.5, 8.5)]
    K = [(-.35, 11.4), (-.35, 11.65)] + kurve(-.35, 11.65, m - .85, 13.1, True)[1:] + [(m - .85, 13.35)] + [(m - .75 * math.cos(math.pi * i / 10), 13.4 + .75 * math.sin(math.pi * i / 10)) for i in range(11)]; K = K + [(2 * m - x, z) for x, z in K[:-11][::-1]]; form(h, g, K, RB, .4, (.14, .12, .10))
    [bue(g, m + s * .32, 11.75, 12.75, .5, W, None, .05) for s in (-1, 1)]; [bue(g, m + s * .32, 11.82, 12.68, .38, GLASS, None, .06) for s in (-1, 1)]; g.box(m - 1.0, m + 1.0, 11.4, 11.52, (.2, .09, .06), .08, 0)
    P_ = lambda u, d: f.p(c + u, 0, .55 - d)[:2]; [h.quad(S[::k], BT) for S in ([(*P_(-1.55, 0), 11.4), (*P_(0, 0), 13.6), (*P_(0, 5.2), 13.6), (*P_(-1.55, 3.0), 11.4)], [(*P_(1.55, 0), 11.4), (*P_(0, 0), 13.6), (*P_(0, 5.2), 13.6), (*P_(1.55, 3.0), 11.4)]) for k in (1, -1)]
    [z.box(0, z.L, 11.28, 11.42, (.13, .15, .14), .1, 0) for z in (G3[0], G3[2])]
for x in (2.4, 9.7, 16.6): kvist(h, f, x, 11.9, 1.7, .95, 2.0, W, BL_, -.55, 4); f.poly([(x + 1.0 * math.cos(math.pi * i / 8), 12.8 + .38 * math.sin(math.pi * i / 8)) for i in range(9)], (.60, .59, .56), -.5)
f.rect(1.5, 3.55, 0, 3.5, (.030, .030, .032), .035); f.rect(1.5, 3.55, 2.95, 3.5, W, .045); [f.rect(1.56 + i * .25, 1.76 + i * .25, 3.0, 3.44, GLASS, .055) for i in range(8)]; [f.box(1.55 + i * .13, 1.57 + i * .13, .1, 1.8, BL_, .1, .06) for i in range(15)]
for x, w in ((5.8, 2.0), (13.3, 2.0), (16.45, 1.85)): f.rect(x - w / 2 - .25, x + w / 2 + .25, .6, 3.5, (.30, .315, .325), .035); f.window(x, 1.5, 3.15, w, 3, 1, W, .09, .05); f.box(x - w / 2 - .15, x + w / 2 + .15, 1.34, 1.48, (.06, .065, .075), .1, 0)
bue(f, 9.65, 0, 3.85, 2.0, (.37, .385, .395), None, .035); bue(f, 9.65, .55, 3.5, 1.45, (.050, .035, .028), None, .045); [f.rect(9.65 + s * .57 - .1, 9.65 + s * .57 + .1, .6, 2.6, W, .055) for s in (-1, 1)]; [f.box(8.65 + s * .12, 10.65 - s * .12, s * .18, s * .18 + .18, (.38, .37, .34), 1.0 - s * .32, 0) for s in range(3)]; f.label(9.65, 3.95, .22, .2, .05, '17', '#ffffff', '#22305c')
[roer(f, x, 11.2, (.24, .27, .30)) for x in (7.45, .1, L - .08)]; [vin(b, [1.8 + i * 3.0 for i in range(6)], z, z + 1.6, 1.3, 2, 2, W) for z in (1.5, 5.3, 8.4)]; [skorst(h, f, x, 5.3, 15.2, 16.8, RB, .9) for x in (3.0, 15.6)]; slut(h)

# ================= no. 19: flats in lighter brick on a granite base, small oriel
LB2 = B(.30, .135, .072); GR = (.27, .25, .22); h = ny('Vendersgade 19'); q = Q(A(18.65), A(30.1)); L, D, e = 11.45, 10.4, 11.3; F = mur(h, q, 0, L, 0, D, 0, e, LB2); f, r, b, l = F; [g.rect(0, g.L, 0, e, B(.40, .33, .20), .012) for g in (r, l)]; sadel(h, q, 0, L, 0, D, e, 4.2, (.12, .12, .125), 's', B(.40, .33, .20), 0); kam(h, f, (L - .14,), e, 4.2, D, (.30, .27, .22), .26); X = lambda s: s - 18.65
f.rect(0, L, 0, 1.35, GR, .03); f.box(0, L, 1.35, 1.5, GR, .1, 0); f.box(0, L, e - .25, e, (.24, .11, .06), .3, 0); [f.box(.1 + i * .36, .28 + i * .36, e - .6, e - .25, LB2, .18, 0) for i in range(31)]; f.box(0, L, e - .72, e - .62, LB2, .1, 0)
for s, w in ((21.2, 1.9), (26.1, 1.35), (28.5, 1.35)):
    x = X(s); lys_ = (.52, .50, .46)
    if s < 28: bue(f, x, 1.6, 4.0, w + .2, lys_, .55, .03); f.window(x, 1.65, 3.5, w, 3 if w > 1.5 else 2, 2, W, .09, .05); f.box(x - w / 2 - .2, x + w / 2 + .2, 1.5, 1.62, GR, .14, 0)
    bue(f, x, 4.85, 7.1, w + .2, lys_, .55, .03); f.window(x, 4.9, 6.65, w, 3 if w > 1.5 else 2, 2, W, .09, .05); f.window(x, 8.1, 9.8, w, 3 if w > 1.5 else 2, 2, W, .09, .05); [f.box(x - w / 2 - .2, x + w / 2 + .2, z - .14, z, (.15, .10, .08), .12, 0) for z in (4.85, 8.1)]
x = X(23.75); bue(f, x, 1.6, 3.7, 1.25, lys_, .3, .03); f.window(x, 1.65, 3.4, 1.1, 2, 2, W, .09, .05); R = [f.p(x - .85, 0, 0)[:2], f.p(x - .5, 0, .6)[:2], f.p(x + .5, 0, .6)[:2], f.p(x + .85, 0, 0)[:2]]; G3 = [h.face(R[i], R[i + 1]) for i in range(3)]; [g.rect(0, g.L, 4.7, 10.5, LB2) for g in G3]; [buet(G3[1], .5, z, z + 1.65, .72, 1, 2, W, .15) for z in (4.95, 8.15)]
h.quad([(*p, 10.5) for p in R], GR); bund = (*f.p(x, 0, .05)[:2], 3.75); [h.quad([(*R[i], 4.7), (*R[i + 1], 4.7), (*f.p(x - .15 + .1 * (i + 1), 0, .05 + .06 * (i < 2))[:2], 3.75), (*f.p(x - .15 + .1 * i, 0, .05 + .06 * (i > 0))[:2], 3.75)][::k], GR) for i in range(3) for k in (1, -1)]; [g.box(0, g.L, 4.6, 4.75, GR, .08, 0) for g in G3]
bue(f, X(29.15), .1, 3.2, 1.5, (.30, .13, .07), None, .035); bue(f, X(29.15), .5, 3.0, 1.1, W, None, .05); bue(f, X(29.15), 2.45, 2.9, .85, GLASS, None, .06); [f.rect(X(29.15) - .4 + i * .28, X(29.15) - .16 + i * .28, 1.3 + j * .36, 1.6 + j * .36, GLASS, .06) for i in range(3) for j in range(3)]; f.box(X(28.4), X(29.9), 0, .45, GR, .7, 0); G._ring(f, X(28.2), 3.75, .24, lys_, .04)
for s in (21.2, 23.9, 26.6): kvist(h, f, X(s), 11.6, 1.7, 1.15, 2.2, W, (.10, .10, .105), -.35, 4, (.10, .105, .115))
for s in (20.6, 24.6, 27.0): f.rect(X(s) - .55, X(s) + .55, .15, .7, (.025, .024, .024), .04)
f.rect(.25, 1.0, .05, 1.0, (.055, .06, .035), .15); roer(f, X(22.6), 11, (.45, .46, .47)); [vin(b, (2, 5, 8.6), z, z + 1.6, 1.3, 2, 2, W) for z in (1.6, 4.9, 8.1)]; skorst(h, f, 8.5, 5.2, 14.8, 16.3, LB2, .8); slut(h)

# ================= no. 21: two storeys, red brick with cream surrounds
A = linje((313.4, -444.2), (332.5, -446.3)); PB_ = (.56, .52, .42); RB1 = B(.33, .115, .062); h = ny('Vendersgade 21'); q = Q(A(0), A(10.45)); L, D, e = 10.45, 9.8, 7.8; F = mur(h, q, 0, L, 0, D, 0, e, RB1); f, r, b, l = F; sadel(h, q, 0, L, 0, D, e, 3.5, (.115, .12, .125), 's', B(.40, .33, .20), 0); kam(h, f, (L - .14,), e, 3.5, D, (.30, .28, .25), .26)
f.rect(0, L, 0, .7, (.29, .26, .22), .03); f.box(0, L, 4.05, 4.3, PB_, .1, 0); f.box(0, L, e - .35, e - .1, PB_, .14, 0); f.box(0, L, e - .1, e + .02, (.10, .105, .11), .24, 0)
f.rect(.35, 2.15, .1, 3.65, PB_, .03); f.rect(.65, 1.95, .1, 3.35, (.20, .205, .21), .04); f.rect(1.05, 1.85, .4, 2.6, W, .05); f.rect(1.15, 1.75, 1.0, 2.45, GLASS, .06); f.box(.65, 1.95, 0, .35, (.34, .33, .30), .4, 0)
for x, w, nx in ((4.05, 1.8, 3), (6.9, 1.05, 2), (9.0, 1.05, 2)): f.rect(x - w / 2 - .32, x + w / 2 + .32, 1.05, 3.55, PB_, .025); f.window(x, 1.4, 3.02, w, nx, 2, W, .09, .05); f.box(x - w / 2 - .4, x + w / 2 + .4, 1.0, 1.15, PB_, .14, 0); f.box(x - w / 2 - .4, x + w / 2 + .4, 3.5, 3.65, PB_, .14, 0)
for x in (1.55, 3.9, 6.9, 9.0): f.rect(x - .8, x + .8, 4.4, 6.75, PB_, .025); f.window(x, 4.75, 6.3, .98, 2, 2, W, .09, .05); f.box(x - .88, x + .88, 6.7, 6.85, PB_, .14, 0)
def gavlkvist(h, f, x, z, w, hh, back=2.8, c=(.13, .14, .15), o=-.3):            # dormer with a pointed roof and carved barge boards
    P = [(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + hh), (x, z + hh + .75), (x - w / 2, z + hh)]; f.poly(P, c, o); f.window(x, z + .15, z + hh, w - .3, 2, 2, W, .07, o + .04)
    for s in (-1, 1):
        u, v = x + s * w / 2, x + s * (w / 2 + .28); T = [f.p(u, z, o), f.p(u, z + hh, o), f.p(u, z + hh, o - back), f.p(u, z, o - back)]; h.quad(T, c); h.quad(T[::-1], c); S = [f.p(v, z + hh - .25, o + .3), f.p(x, z + hh + .85, o + .3), f.p(x, z + hh + .85, o - back), f.p(v, z + hh - .25, o - back)]; h.quad(S, (.11, .115, .12)); h.quad(S[::-1], (.11, .115, .12))
        f.poly([(v, z + hh - .42), (x, z + hh + .68), (x, z + hh + .86), (v, z + hh - .24)][::s], (.52, .52, .50), o + .31)
gavlkvist(h, f, 3.6, 8.0, 1.15, 1.35); kvist(h, f, 7.7, 8.15, 2.7, 1.5, 2.9, (.55, .55, .54), (.12, .125, .13), -.5, 2, (.13, .14, .15)); [f.rect(x - .4, x + .4, .1, .4, BL_, .04) for x in (6.9, 9.2)]; [roer(f, x, 7.6, (.40, .43, .45)) for x in (.08, L - .06)]; [vin(b, (2, 5, 8), z, z + 1.5, 1.1, 2, 2, W) for z in (1.3, 4.7)]; skorst(h, f, 9.6, 5.0, 10.8, 12.2, RB1, .7); slut(h)

# ================= no. 23 on the corner of Hoejbrogade
GH = (.56, .565, .575); h = ny('Vendersgade 23'); R = [A(10.45), (332.5, -446.3), (335.3, -444.2), (335.1, -434.6), (324.3, -434.9)]; n = len(R); F = [h.face(R[i], R[(i + 1) % n]) for i in range(n)]; h.parts.append(Polygon(R)); e = 8.0; f, k, g, b, l = F; HV3 = (.68, .68, .67)
for z in F: z.rect(0, z.L, 4.4, e, RB1); z.rect(0, z.L, 0, 4.4, GH); z.rect(0, z.L, 0, .5, BL_, .03)
for z in (f, k, g):
    [z.rect(0, z.L, u, u + .035, (.33, .335, .345), .02) for u in (1.0, 1.5, 2.0, 2.5, 3.0, 3.5)]; z.box(0, z.L, 3.95, 4.05, HV3, .08, 0); z.box(0, z.L, 4.4, 4.6, HV3, .14, 0); z.box(0, z.L, 7.35, 7.7, HV3, .08, 0); z.box(0, z.L, 7.7, 8.0, HV3, .32, 0); [z.box(.1 + i * .24, .22 + i * .24, 7.52, 7.7, HV3, .2, 0) for i in range(int(z.L / .24))]
def hjk(z, x, z0=4.6, z1=7.35): [z.box(x - w, x + w, u, u + .3, HV3, .05, 0) for i in range(int((z1 - z0) / .33)) for u, w in ((z0 + i * .33, .34 if i % 2 else .22),)]
[hjk(z, x) for z, x in ((f, .3), (f, f.L - .3), (k, .3), (k, k.L - .3), (g, .3), (g, g.L - .3))]
def nv(z, x, w=1.15): z.window(x, 1.5, 3.3, w, 2, 2, W, .1, .05); z.box(x - w / 2 - .15, x + w / 2 + .15, 1.33, 1.47, W, .14, 0); z.rect(x - w / 2 - .2, x + w / 2 + .2, 4.6, 6.95, HV3, .03); z.window(x, 4.85, 6.5, w - .05, 2, 2, W, .1, .06); z.box(x - w / 2 - .28, x + w / 2 + .28, 6.85, 7.05, HV3, .16, 0)
[nv(f, s - 10.45, w) for s, w in ((12.4, 1.45), (14.5, 1.1), (16.35, 1.15), (18.2, 1.2))]; nv(k, k.L / 2, 1.55); [nv(g, x, w) for x, w in ((1.45, 1.1), (3.35, 1.1), (5.3, 1.15), (7.9, 1.4))]
def ind(R, k):
    out = []
    for i in range(len(R)):
        (ax, ay), (bx, by), (cx, cy) = R[i - 1], R[i], R[(i + 1) % len(R)]; l1, l2 = math.dist((ax, ay), (bx, by)), math.dist((bx, by), (cx, cy)); n1, n2 = (-(by - ay) / l1, (bx - ax) / l1), (-(cy - by) / l2, (cx - bx) / l2); dd = 1 + n1[0] * n2[0] + n1[1] * n2[1]; out.append((bx + k * (n1[0] + n2[0]) / dd, by + k * (n1[1] + n2[1]) / dd))
    return out
TK = (.115, .12, .13); A0, C0 = ind(R, -.15), ind(R, 3.6); m0 = [(*C0[i], 11.6) for i in range(5)]; cen = (sum(p[0] for p in C0) / 5, sum(p[1] for p in C0) / 5, 12.2)
for i in range(5):
    j = (i + 1) % 5
    if i in (0, 1, 2): h.slope([(*A0[i], e), (*A0[j], e), m0[j], m0[i]], TK)
    else: h.quad([(*R[i], e), (*R[j], e), m0[j], m0[i]], RB1)
    h.slope([m0[i], m0[j], cen, cen], TK)
t = k; T = [k.p(.05, 0, .0)[:2], k.p(k.L - .05, 0, .0)[:2], k.p(k.L - .05, 0, -3.4)[:2], k.p(.05, 0, -3.4)[:2]]; TF = [h.face(T[i], T[(i + 1) % 4]) for i in range(4)]; [z.rect(0, z.L, 8.0, 10.9, RB1 if i == 0 else BLYG) for i, z in enumerate(TF)]; tk = TF[0]; tk.rect(.7, tk.L - .7, 8.35, 10.75, HV3, .03); tk.window(tk.L / 2, 8.75, 10.35, 1.5, 3, 2, W, .1, .06); [hjk(tk, x, 8.0, 10.7) for x in (.3, tk.L - .3)]; [z.box(0, z.L, 10.7, 11.0, HV3, .22, 0) for z in TF]
TO = ind(T, -.35); mid = ((T[0][0] + T[2][0]) / 2, (T[0][1] + T[2][1]) / 2, 13.2); [h.slope([(*TO[i], 11.0), (*TO[(i + 1) % 4], 11.0), mid, mid], TK) for i in range(4)]
[gavlkvist(h, f, s - 10.45, 8.25, 1.2, 1.45) for s in (12.9, 15.9)]; [gavlkvist(h, g, x, 8.25, 1.2, 1.45) for x in (4.3, 7.0)]; [b.window(x, 8.4, 9.5, .8, 2, 2, W, .07, .03) for x in (4.2, 5.4, 6.6)]
HR = (.62, .62, .61); [railing(h, f.p(a_, 0, .9)[:2], f.p(c_, 0, .9)[:2], .05, .95, HR, .6) for a_, c_ in ((.4, 2.6), (3.0, 4.9), (5.3, 8.2))]; [f.rect(x - .55, x + .55, .05, .85, W, .035) or f.rect(x - .47, x + .47, .1, .78, GLASS, .045) for x in (1.8, 4.0, 6.6)]
k.label(.5, 4.15, 1.2, .22, .06, 'Vendersgade', '#ffffff', '#22305c'); g.box(5.9, 6.5, 0, 1.2, (.05, .06, .06), .5, .1); [roer(z, x, 7.7, (.40, .43, .45)) for z, x in ((f, .08), (g, g.L - .08))]; skorst(h, f, 2.0, 5.5, 11.6, 13.0, RB1, .7); [vin(l, (3, 7), z, z + 1.5, 1.1, 2, 2, W) for z in (1.4, 4.8)]; slut(h, ('Ibsens Hotel', 'service', 'hotel', g.p(4.4, 0, 2)[:2]))
h = ny('Højbrogade, muren ved nr. 23'); PK = (.50, .50, .495); bar(h, (335.0, -434.5), (334.95, -432.9), .3, 2.6, PK); bar(h, (334.95, -432.0), (334.9, -429.9), .3, 2.6, PK); bar(h, (335.0, -434.5), (334.9, -429.9), .5, .0, PK) if False else None; w = h.face((334.78, -432.9), (334.78, -432.0)); g = h.face((335.12, -432.95), (335.12, -431.95)); g.box(0, 1.0, 2.2, 2.6, PK, 0, -.3); g.rect(.05, .95, .05, 2.2, (.36, .37, .38), -.12); [h.quad([(334.7, -434.6, 2.6), (335.25, -434.6, 2.6), (335.25, -429.9, 2.6), (334.7, -429.9, 2.6)][::k_], ROT) for k_ in (1, -1)]; slut(h)

OSM = (387206738, 615806427, 615805775, 1414379076, 615806372, 615805531)
BLOK = [(309.9, -468.7), (320.8, -468.5), (323.2, -458.6), (343.8, -463.9), (342.0, -470.8), (343.9, -471.3), (345.6, -464.6), (360.0, -468.4), (352.0, -498.9), (336.4, -494.8), (337.8, -489.7), (331.0, -487.5), (325.2, -488.7), (316.1, -486.4), (311.2, -480.4), (301.9, -481.3), (291.5, -479.6), (278.0, -478.2), (269.5, -479.4), (262.7, -483.3), (253.1, -484.5), (250.7, -466.6), (267.5, -464.3), (288.6, -461.8), (288.2, -458.5), (298.7, -457.1), (316.8, -457.8), (316.4, -466.3)]
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM] + [Polygon(BLOK).buffer(.2)]
ASF, FLI, SF = (72, 72, 75), (122, 119, 114), (112, 106, 98)
PAVED = [(LineString([(366.5, -466), (358.0, -500.0)]).buffer(6.6, cap_style=2), FLI), (Polygon([(212, -462), (224, -454), (230, -456), (250, -461), (250, -466), (240, -469), (214, -479)]), ASF), (LineString([(236, -457.5), (244, -458.0), (290.8, -451.8), (310, -451.2), (324, -452.6), (339.4, -456.2), (368, -464.6)]).buffer(7.4, cap_style=2), FLI), (Polygon([(214.8, -478.0), (212.0, -468.0), (222.0, -460.0), (243.0, -463.0), (249.8, -462.6), (253.6, -485.0), (262.0, -485.0), (281.5, -482.0), (285.0, -496.0), (262.0, -512.0), (236.0, -513.0), (234.0, -481.5), (243.5, -478.5), (239.8, -467.6), (217.0, -476.0)]), ASF),
         (Polygon([(316.9, -457.8), (323.2, -458.6), (322.0, -474.6), (316.5, -474.0)]), SF), (Polygon([(239.5, -440.5), (248.0, -440.0), (248.2, -450.0), (239.0, -452.0)]), SF), (Polygon([(328, -449), (340, -452), (339, -430), (334.5, -430)]), FLI), (Polygon([(377.5, -466.0), (376.5, -472.8), (369.8, -471.0), (371.5, -464.5)]), FLI)]
LAWNS = [Polygon([(261.0, -464.5), (287.8, -461.6), (288.4, -470.0), (277.0, -470.0), (276.6, -465.6), (267.7, -466.8), (268.0, -478.0), (262.0, -478.0)])]
ASFALT, YARDS, LANES = [], [], []
NYTRAE = [(284.6, -463.2, 1.0), (281.0, -463.6, .7), (347.0, -453.0, 1.1), (357.0, -455.0, 1.15), (366.5, -457.6, 1.0)]
KLASSE = {465426210: 11}                                                          # the east end is still paved with setts
