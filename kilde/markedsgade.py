# Markedsgade from Frisegade to Fejoegade, both sides, with the corner of Loeyesgade.
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Seen: all fronts towards Markedsgade, the south gable of no. 7, the north side of no. 9, the north gables of nos. 14 and 15, the south gable of no. 22.
# The new brick building at the corner of Frisegade stood behind scaffolding in October 2025: the doors, the windows and the two brick storeys could be seen, the finished roof is from the aerial picture; the details are guessed.
# Guessed: all backs, the houses in the yards and the parts of Loeyesgade 50 that face away from the street.
import math
from shapely.geometry import Polygon, Point, LineString
import gadehuse as G
from gadehuse import B, GLASS, SLATE, TILE, bar, haek, railing
from strandgade import W, BL_, DG, CON, doer, roer, skorst, lys, garage, bue, buet, rude
from stald import HV, SO, BRT, ROT, stakit
from voldgade import form, RT, RM
from vendersgade import linje, sokkel, BLYG, MOS

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
def tagprofil(h, q, F, x0, x1, P, k, roof, gav, ov=.0):                          # roof from a list of (depth, height) points, front eave to back eave; k = index of the ridge; gables filled in
    for i, ((d0, z0), (d1, z1)) in enumerate(zip(P, P[1:])):
        S = [(*q(x0 - ov, d0), z0), (*q(x1 + ov, d0), z0), (*q(x1 + ov, d1), z1), (*q(x0 - ov, d1), z1)]; h.slope(S if i < k else [S[3], S[2], S[1], S[0]], roof)
    U = [(*q(x0, -.26), P[0][1] - .14), (*q(x1, -.26), P[0][1] - .14), (*q(x1, .02), P[0][1] - .14), (*q(x0, .02), P[0][1] - .14)]; h.quad(U, (.2, .2, .2)); h.quad(U[::-1], (.2, .2, .2))        # closes the gutter from below
    D = F[1].L; C = [(min(max(d, 0), D), z) for d, z in P]; e = min(z for _, z in C)
    if gav: F[1].poly([(0, e), (D, e)] + C[::-1], gav); F[3].poly([(D - D, e), (D, e)] + [(D - d, z) for d, z in C], gav)
def gavl(h, f, K, zb, c, tk=.4):                                                 # the face and back of a shaped gable in upright strips; K from left to right
    g = h.face(f.p(f.L, 0, -tk)[:2], f.p(0, 0, -tk)[:2])
    for (x0, z0), (x1, z1) in zip(K, K[1:]):
        if x1 - x0 > .005: f.poly([(x0, zb), (x1, zb), (x1, z1), (x0, z0)], c, .02); g.poly([(f.L - x1, zb), (f.L - x0, zb), (f.L - x0, z0), (f.L - x1, z1)], c, .0)
def under(h, f, z, o, c): U = [f.p(-.1, z, o), f.p(f.L + .1, z, o), f.p(f.L + .1, z, .0), f.p(-.1, z, .0)]; h.quad(U, c); h.quad(U[::-1], c)      # the underside of a cornice
def flise(f, x0, x1, z, c=(.13, .14, .15)): f.box(x0, x1, z - .13, z, c, .13, 0)
def trin(f, x, w, n, c=(.36, .35, .33), d=.3): [f.box(x - w / 2, x + w / 2, i * .17, (i + 1) * .17, c, d * (n - i), 0) for i in range(n)]

# ================= nos. 1 and 3: two low plastered houses under one dark roof
A = linje((175.2, -520.3), (171.1, -531.9)); GR1 = (.40, .415, .395); LB1 = (.33, .375, .40); MT = (.085, .085, .088)
def lav(n, s0, s1, c): h = ny(n); q = Q(A(s0), A(s1)); L = s1 - s0; F = mur(h, q, 0, L, 0, 8.35, 0, 3.45, c); tagprofil(h, q, F, 0, L, [(-.25, 3.35), (4.17, 7.7), (8.6, 3.35)], 1, MT, None); return h, q, L, F
h, q, L, (f, r, b, l) = lav('Markedsgade 1', -.4, 6.1, GR1); sokkel((f, l), .38); l.rect(0, 8.35, 0, 3.45, LB1, .01); l.poly([(0, 3.45), (8.35, 3.45), (4.17, 7.6)], LB1)
f.box(0, L, 3.2, 3.42, (.34, .355, .34), .12, 0); f.box(L - 1.85, L - .15, 0, .001, BL_, .01, 0)
for x in (1.55, 3.5): f.window(x, 1.0, 2.4, 1.0, 2, 3, W, .08, .05); flise(f, x - .62, x + .62, .92)
f.rect(4.75, 5.95, .2, 2.9, (.30, .315, .30), .02); f.rect(4.95, 5.75, .3, 2.6, W, .04); f.rect(5.1, 5.6, .95, 2.45, GLASS, .05); f.box(4.8, 5.9, 0, .28, CON, .45, 0); f.box(4.2, 4.6, 1.0, 1.35, (.36, .40, .37), .2, 0); f.label(5.35, 2.78, .2, .16, .04, '1', '#e8e8e4')
kvist(h, f, 2.1, 4.0, 1.45, 1.5, 2.6, (.42, .43, .41), MT, -.45, 2, (.13, .14, .16)); P = [f.p(1.2, 5.45, -.3), f.p(3.0, 5.45, -.3), f.p(2.1, 5.85, -.3)]; f.poly([(1.2, 5.5), (3.0, 5.5), (2.1, 5.9)], (.42, .43, .41), -.42)
for a, c in (((1.1, 5.42), (2.1, 5.95)), ((2.1, 5.95), (3.1, 5.42))): S = [f.p(a[0], a[1], -.2), f.p(c[0], c[1], -.2), f.p(c[0], c[1], -2.9), f.p(a[0], a[1], -2.9)]; h.quad(S, MT); h.quad(S[::-1], MT)
roer(f, .15, 3.3, (.62, .62, .60)); l.window(4.6, 4.2, 5.4, .8, 2, 3, W, .07, .05); l.window(3.9, 1.1, 2.2, .7, 2, 2, W, .07, .05); [l.poly(p, (.06, .03, .025), .1) for p in ([(-.2, 3.2), (4.17, 7.5), (4.17, 7.75), (-.2, 3.45)], [(4.17, 7.5), (8.55, 3.2), (8.55, 3.45), (4.17, 7.75)])]; vin(b, (1.5, 4.5), 1, 2.2, 1, 2, 2, W); slut(h)
GR3 = (.34, .35, .345); h, q, L, (f, r, b, l) = lav('Markedsgade 3', 6.1, 12.1, GR3); sokkel((f, r), .3); f.box(0, L, 3.2, 3.42, (.30, .31, .305), .12, 0); f.rect(4.7, 5.8, .9, 2.7, B(.42, .33, .28), .008)
f.rect(.25, 1.15, .3, 2.6, W, .04); f.rect(.4, 1.0, 1.0, 2.45, GLASS, .05); f.box(.1, 1.35, 0, .28, (.30, .24, .17), .7, 0); f.window(3.55, 1.05, 2.6, 1.9, 3, 2, W, .08, .05); flise(f, 2.5, 4.6, .98, GR3); f.box(.0, .25, 1.35, 1.75, (.42, .43, .42), .2, 0)
kvist(h, f, 2.6, 3.95, 1.5, 1.4, 2.7, (.05, .05, .052), MT, -.5, 2, (.05, .045, .043)); r.poly([(0, 3.45), (8.35, 3.45), (4.17, 7.6)], (.52, .52, .50)); r.rect(0, 8.35, 0, 3.45, (.50, .50, .485), .01); roer(f, 5.85, 3.3); vin(b, (1.5, 4.5), 1, 2.2, 1, 2, 2, W); slut(h)
h = ny('Markedsgade 1, baghuset'); q = Q((185.7, -530.7), (194.1, -529.6)); F = mur(h, q, 0, 8.5, 0, 4.8, 0, 2.5, GR1); sadel(h, q, 0, 8.5, 0, 4.8, 2.5, 1.2, (.24, .10, .07), 's', GR1, .2); vin(F[0], (2, 5.5), 1, 2, 1, 2, 1, W); slut(h)
h = ny('Markedsgade 3, lågen'); stakit(h, [A(12.35), (170.55, -533.9)], 1.05, W, .14, .085, 2.4); slut(h)

# ================= no. 5: white house with a gabled bay; no. 7: grey brickwork under red tiles
A = linje((170.3, -534.5), (165.3, -548.9)); HV5 = (.66, .645, .59)
h = ny('Markedsgade 5'); q = Q(A(-.4), A(6.9)); L, D = 7.3, 8.6; F = mur(h, q, 0, L, 0, D, 0, 4.1, HV5); f, r, b, l = F; sokkel((f, l), .5); tagprofil(h, q, F, 0, L, [(-.1, 4.1), (.55, 6.1), (4.3, 7.7), (8.7, 4.0)], 2, ROT, HV5); m = 1.95
G5 = mur(h, q, 0, 3.9, -.0, 4.3, 4.1, 6.3, HV5); f.rect(0, 3.9, 4.1, 6.3, HV5, .02); f.poly([(0, 6.3), (3.9, 6.3), (m, 8.0)], HV5, .02); [h.slope([(*q(u, -.3), 6.15), (*q(u, 4.6), 6.15), (*q(m, 4.6), 8.1), (*q(m, -.3), 8.1)], ROT) for u in (-.3, 4.2)]
[f.box(a, c, 6.05, 6.3, HV5, .22, 0) for a, c in ((-.15, .75), (3.2, 4.05))]; [f.poly(p, (.70, .69, .64), .1) for p in ([(-.2, 6.12), (m, 7.85), (m, 8.02), (-.2, 6.3)], [(m, 7.85), (4.1, 6.12), (4.1, 6.3), (m, 8.02)])]; bue(f, m, 6.65, 7.15, .5, W, .25, .05); bue(f, m, 6.72, 7.08, .36, GLASS, .18, .06); f.rect(m - .02, m + .02, 6.7, 7.1, W, .07); f.rect(m - .2, m + .2, 6.88, 6.92, W, .07)
for x in (1.45, 3.75, 6.0): f.rect(x - .72, x + .72, 1.05, 2.78, (.70, .69, .65), .03); f.window(x, 1.2, 2.55, .92, 2, 2, W, .08, .06); f.box(x - .85, x + .85, .98, 1.12, (.70, .69, .65), .13, 0); f.box(x - .82, x + .82, 2.72, 2.82, (.70, .69, .65), .09, 0)
f.rect(m - .98, m + .98, 4.42, 6.02, (.70, .69, .65), .035); f.window(m, 4.55, 5.85, 1.6, 3, 2, W, .09, .06); f.box(m - 1.1, m + 1.1, 4.36, 4.5, (.60, .57, .50), .14, 0); f.box(3.9, L, 3.95, 4.15, (.62, .60, .55), .16, 0); kvist(h, f, 5.6, 4.35, 1.75, 1.5, 2.2, W, BLYG, -.1, 3, BLYG)
f.label(.45, 2.45, .22, .24, .04, '5', '#4a4a48'); [roer(f, x, 3.95, (.40, .43, .45)) for x in (.1, L - .08)]; skorst(h, f, 5.6, 4.3, 7.2, 8.7, RM); f.box(1.0, 1.4, 0, .95, (.21, .22, .21), .4, .1); vin(b, (1.8, 5.2), 1, 2.3, 1, 2, 2, W); slut(h)
GR7 = B(.36, .345, .325); h = ny('Markedsgade 7'); q = Q(A(6.9), A(15.05)); L, D = 8.15, 8.6; F = mur(h, q, 0, L, 0, D, 0, 3.55, GR7); f, r, b, l = F; tagprofil(h, q, F, 0, L, [(-.25, 3.45), (4.3, 7.2), (8.85, 3.45)], 1, (.32, .135, .085), GR7)
f.rect(0, L, 0, .45, (.33, .32, .305), .03); [f.window(x, 1.25, 2.85, w, n, 2, (.62, .61, .56), .08, .04) or flise(f, x - w / 2 - .15, x + w / 2 + .15, 1.15, (.30, .295, .28)) for x, w, n in ((1.2, .95, 2), (3.3, .95, 2), (5.75, 1.5, 3))]; kvist(h, f, 2.3, 3.95, 1.4, 1.55, 2.6, (.60, .60, .56), BLYG, -.5, 2, (.22, .235, .24))
r.window(3.1, 4.05, 5.6, .95, 2, 2, W, .07, .05); r.window(4.95, 4.05, 5.4, .75, 2, 2, W, .07, .05); [flise(r, x - .6, x + .6, 3.95, (.24, .235, .22)) for x in (3.1, 4.95)]; r.rect(4.05, 4.95, .5, 2.7, W, .05); r.rect(4.18, 4.82, 1.5, 2.55, GLASS, .06); trin(r, 4.5, 1.5, 3, (.30, .29, .27)); r.box(-.02, .35, 1.2, 1.7, (.62, .62, .60), .12, 0)
[r.poly(p, (.30, .29, .27), .06) for p in ([(0, 3.4), (4.3, 7.0), (4.3, 7.15), (0, 3.55)], [(4.3, 7.0), (D, 3.4), (D, 3.55), (4.3, 7.15)])]; [roer(f, x, 3.4, (.40, .43, .45)) for x in (.1, L - .15)]; vin(b, (2, 5.5), 1, 2.3, 1, 2, 2, W); slut(h)
h = ny('Løyesgade 50'); G50 = (.42, .415, .395); q = Q((181.3, -555.7), (190.6, -554.9)); F = mur(h, q, 0, 9.3, 0, 8.6, 0, 2.7, G50); sadel(h, q, 0, 9.3, 0, 8.6, 2.7, 1.3, (.11, .115, .115), 's', G50, .3); vin(F[0], (2.2, 6.6), 1.1, 2.2, 1.6, 3, 1, W); vin(F[2], (2.2, 6.6), 1.1, 2.2, 1.6, 3, 1, W); q = Q((175.5, -549.0), (181.4, -552.6)); F = mur(h, q, 0, 6.9, 0, 4.2, 0, 2.6, G50); fladt(h, F, 2.7, DG, (.12, .125, .125)); slut(h)
h = ny('Løyesgade, haven ved nr. 7'); GN = (.13, .30, .22); P = [(164.4, -549.7), (163.5, -554.2), (165.4, -556.4), (174.4, -556.6)]
for a, c in zip(P, P[1:]): railing(h, a, c, .05, .92, (.20, .25, .20), .12); g = h.face(a, c); n = max(1, round(g.L / 2.4)); [g.box(i * g.L / n - .03, i * g.L / n + .03, 0, 1.0, GN, .03, -.03) for i in range(n + 1)]; g.box(0, g.L, .93, .99, GN, .03, -.03)
YS = B(.52, .40, .24); K = [(174.9, -556.7), (178.0, -556.5), (181.2, -556.3), (184.6, -556.1), (188.2, -555.9)]
for i, (x, y) in enumerate(K): R = [(x - .24, y - .24), (x + .24, y - .24), (x + .24, y + .24), (x - .24, y + .24)]; h.block(R, 0, 2.0, YS if i == 0 else (.55, .55, .53), ROT); h.block([(x + 1.3 * (u - x), y + 1.3 * (v - y)) for u, v in R], 2.0, 2.1, ROT, ROT)
for (x0, y0), (x1, y1) in zip(K, K[1:]): stakit(h, [(x0 + .3, y0), (x1 - .3, y1)], 1.8, (.14, .125, .11), .2, .19, 3.0)
for x, y, z in ((169.5, -553.6, .7), (170.6, -553.2, .5), (171.6, -554.1, .8)): h.block([(x - .5, y - .35), (x + .5, y - .35), (x + .5, y + .35), (x - .5, y + .35)], 0, z, (.40, .37, .31), (.36, .37, .30))
h.parts = [LineString(P + K).buffer(.12)]; slut(h)

# ================= no. 9: grey corner house with a flat roof and a gate, and the tall block behind the gate
A = linje((159.9, -568.7), (150.0, -597.3)); GR9 = B(.40, .415, .42); ZK = (.075, .085, .105); nd = lambda s, d: (A(s)[0] + .945 * d, A(s)[1] - .327 * d)
h = ny('Markedsgade 9'); R = [(159.9, -568.7), A(10.95), nd(10.95, 8.8), (171.3, -572.6), (171.3, -566.5), (161.7, -567.1)]; h.parts.append(Polygon(R)); F = [h.face(R[i], R[(i + 1) % 6]) for i in range(6)]; [g.rect(0, g.L, 0, 4.2, GR9) for g in F]; h.lid(R, 4.35, (.13, .135, .14), True); f, r, b1, b2, n, ch = F
for g in (f, n, ch): g.rect(0, g.L, 0, .22, BL_, .03); g.box(-.05, g.L + .05, 4.1, 4.44, ZK, .16, 0); g.box(-.1, g.L + .1, 4.38, 4.65, ZK, .24, -.2); g.box(0, g.L, 3.72, 3.82, (.36, .375, .38), .06, 0)
[g.box(0, g.L, 4.1, 4.6, ZK, .02, -.2) for g in (r, b1, b2)]
f.rect(1.95, 2.95, .2, 2.75, W, .05); [f.rect(2.08 + i * .39, 2.43 + i * .39, z, z + .52, (.20, .235, .26), .06) for i in (0, 1) for z in (1.35, 1.95)]; f.box(1.85, 3.1, 0, .2, CON, .5, 0); f.label(2.45, 2.62, .16, .2, .07, '9', '#2a2c30'); [buet(f, x, .95, 2.8, 1.15, 2, 2, W, .1) or f.box(x - .72, x + .72, .82, .95, (.66, .66, .64), .14, 0) for x in (4.35, 6.05)]
[f.box(a, c, .22, 3.72, GR9, .05, 0) for a, c in ((-.02, .35), (7.05, 7.4), (10.45, 10.95))]; GP = (.045, .058, .070); f.rect(7.5, 10.35, .02, 2.85, (.03, .036, .042), .02); [f.rect(7.55 + i * 1.4, 8.9 + i * 1.4, .05, 2.8, GP, .035) or [f.rect(7.65 + i * 1.4, 8.8 + i * 1.4, z0, z1, (.055, .070, .084), .045) for z0, z1 in ((.15, 1.35), (1.5, 2.7))] or linjer(f, 7.65 + i * 1.4, 8.8 + i * 1.4, .15, 2.7, .16, (.03, .038, .046), .05) for i in (0, 1)]
f.label(7.95, 2.05, .35, .5, .06, '9', '#b9c0c6'); f.box(7.6, 8.05, 1.35, 1.65, (.62, .62, .60), .16, 0); ch.window(ch.L / 2, 1.2, 2.85, 1.15, 2, 2, W, .08, .05); ch.box(ch.L / 2 - .75, ch.L / 2 + .75, 1.05, 1.18, (.66, .66, .64), .13, 0); X = lambda s: 9.62 - s; buet(n, X(4.25), 1.0, 2.8, 1.0, 2, 2, W, .1); n.box(X(4.85), X(3.65), .86, .98, (.66, .66, .64), .13, 0); [n.box(X(s) - .17, X(s) + .17, .22, 3.72, GR9, .05, 0) for s in (.3, 5.2, 9.4)]
f.box(3.35, 3.55, 0, .75, (.10, .085, .075), .5, .3); slut(h)
h = ny('Markedsgade 9, den høje blok'); q = Q(nd(5.6, .28), nd(10.95, .28)); F = mur(h, q, 0, 5.35, 0, 8.5, 4.3, 6.3, GR9); h.parts.append(Polygon([q(0, 0), q(5.35, 0), q(5.35, 8.5), q(0, 8.5)])); f, r, b, l = F; f.rect(0, 5.35, 4.3, 7.6, GR9, .01); f.box(0, 5.35, 7.25, 7.6, (.34, .35, .355), .08, 0); [f.rect(i * .2 + .03, i * .2 + .1, 7.1, 7.25, (.34, .35, .355), .06) for i in range(26)]; f.box(-.05, 5.4, 7.6, 7.68, ZK, .14, -.2)
[f.rect(*p, (.33, .345, .35), .03) for p in ((.9, 4.4, 6.6, 6.68), (.9, 4.4, 5.3, 5.36), (.9, .98, 5.3, 6.68), (4.32, 4.4, 5.3, 6.68))]; LP = (.50, .52, .50); l.rect(0, 8.5, 4.3, 6.3, LP, .01); l.poly([(0, 6.3), (8.5, 6.3), (8.5, 7.55)], LP, .01); r.poly([(0, 6.3), (8.5, 6.3), (0, 7.55)], GR9); h.slope([(*q(-.15, -.0), 7.56), (*q(-.15, 8.7), 6.3), (*q(5.4, 8.7), 6.3), (*q(5.4, 0), 7.56)], (.10, .115, .135)); slut(h)
BP = (.40, .455, .50); h = ny('Løyesgade, porten ved nr. 9'); q = Q((174.2, -566.3), (171.35, -566.5)); F = mur(h, q, 0, 2.85, 0, 5.0, 0, 3.0, BP); [linjer(g, 0, g.L, 0, 3.0, .16, (.30, .35, .39)) for g in (F[0], F[1], F[3])]; h.lid([g.a for g in F], 3.0, DG, True); F[0].rect(.1, 2.75, 1.98, 2.04, (.24, .28, .31), .03); F[0].rect(1.4, 1.44, .05, 2.0, (.24, .28, .31), .03); g = bar(h, (183.6, -565.6), (174.3, -566.25), .08, 1.75, BP, solid=False); linjer(g, 0, g.L, 0, 1.75, .16, (.30, .35, .39), .055); slut(h)

# ================= nos. 11 and 13, 16 and 18: twin brick houses with round gables, stone window frames and a shared stair in between
def tvilling(h, q, c, om, base, gl, mir, fr=W, rod=MOS, D=8.6, dorm=True, kld=(1.3,), nx=3, nyt=None):   # mir: False = gable to the left
    L = 8.25; F = mur(h, q, 0, L, 0, D, 0, 8.1, c); f, r, b, l = F; X = (lambda x: L - x) if mir else (lambda x: x)
    def rk(x0, x1, z0, z1, k, o): f.rect(min(X(x0), X(x1)), max(X(x0), X(x1)), z0, z1, k, o)
    def bx(x0, x1, z0, z1, k, o): f.box(min(X(x0), X(x1)), max(X(x0), X(x1)), z0, z1, k, o, 0)
    [g.rect(0, g.L, 0, 1.95, base, .03) for g in F]; f.box(-.05, L + .05, 1.92, 2.1, om, .14, 0); tagprofil(h, q, F, 0, L, [(-.12, 8.26), (1.0, 10.3), (4.3, 11.4), (8.8, 8.0)], 2, rod, c)
    for x, w in ((2.15, 1.75), (6.1, 1.6)):
        for z in (2.45, 5.25):
            f.rect(X(x) - w / 2 - .2, X(x) + w / 2 + .2, z - .15, z + 1.85, om, .03); f.window(X(x), z, z + 1.65, w, nx, 2 if nx == 3 else 1, fr, .09, .06); f.rect(X(x) - w / 2 - .12, X(x) + w / 2 + .12, z + 1.95, z + 2.2, tuple(v * .62 for v in c[1]) if isinstance(c, tuple) and len(c) == 2 and not isinstance(c[0], float) else (.15, .07, .045), .02)
            [f.rect(X(x) + u * w - .1, X(x) + u * w + .1, z + 1.9, z + 2.22, om, .035) for u in (-.5, -.17, .17, .5)]; f.box(X(x) - w / 2 - .28, X(x) + w / 2 + .28, z + 2.22, z + 2.34, om, .14, 0); f.box(X(x) - w / 2 - .28, X(x) + w / 2 + .28, z - .22, z - .1, om, .12, 0)
    m = 2.2; K = [(.05, 8.0), (.05, 8.35), (.35, 8.45)] + [(.35 + .6 * math.sin(t), 8.45 + .95 * (1 - math.cos(t))) for t in (.5, .9, 1.25)] + [(m - 1.3 * math.cos(t), 9.55 + 1.75 * math.sin(t)) for t in [math.pi / 2 * i / 7 for i in range(8)]]; K = K + [(2 * m - x, z) for x, z in K[::-1][1:]]
    KK = [(X(x), z) for x, z in (K[::-1] if mir else K)]; form(h, f, KK, c, .4, gl); gavl(h, f, KK, 7.8, c); bx(4.35, L + .05, 7.85, 8.15, om, .28); bx(4.35, L, 7.55, 7.85, c, .1); bx(-.05, .55, 7.95, 8.2, om, .22)
    P = [(X(m) + 1.12 * math.cos(math.pi * i / 12), 9.15 + 1.12 * math.sin(math.pi * i / 12)) for i in range(13)]; f.rect(X(m) - 1.12, X(m) + 1.12, 8.45, 9.15, om, .05); f.poly(P, om, .05); f.box(X(m) - 1.25, X(m) + 1.25, 8.35, 8.47, om, .14, 0)
    for u, z1 in ((-.68, 9.55), (0, 9.95), (.68, 9.55)): bue(f, X(m) + u, 8.6, z1, .52, fr, .26, .07, 8); bue(f, X(m) + u, 8.68, z1 - .08, .38, GLASS, .19, .08, 8)
    kvist(h, f, X(6.2), 8.35, 1.45, 1.55, 2.6, (.42, .43, .42) if fr is W else fr, BLYG, -.35, 2, (.19, .20, .21)); f.poly([(X(6.2) - .9, 9.95), (X(6.2) + .9, 9.95), (X(6.2), 10.4)], (.36, .37, .36), -.3); [roer(f, x, 7.9, (.42, .44, .46)) for x in (.12, L - .12)]
    [f.rect(X(x) - .5, X(x) + .5, .45, 1.2, BL_, .035) or f.rect(X(x) - .4, X(x) + .4, .55, 1.1, GLASS, .045) for x in kld]; [vin(b, (1.7, 4.2, 6.6), z, z + 1.5, 1.1, 2, 2, W) for z in (2.6, 5.4)]; skorst(h, f, X(6.6), 4.3, 11.0, 12.3, RM, .7); return F
def trappe(n, q, w, c, ds, om, nt=7):                                            # the recess with the shared stair and front doors
    h = ny(n); D0 = 3.6; F = mur(h, q, 0, w, D0, 8.2, 0, 7.6, c); f = F[0]; h.lid([q(-.1, D0 - .2), q(w + .1, D0 - .2), q(w + .1, 8.4), q(-.1, 8.4)], 7.7, SLATE, True); f.box(0, w, 7.4, 7.6, SLATE, .1, 0)
    for i in range(nt): d0 = .25 + i * .34; R = [q(.02, d0), q(w - .02, d0), q(w - .02, D0), q(.02, D0)]; h.block(R, i * .2, (i + 1) * .2, (.36, .35, .33), (.40, .39, .37))
    for i, x in enumerate((w * .28, w * .74)):
        z = nt * .2; f.rect(x - .42, x + .42, z, z + 2.2, ds[i], .04); f.rect(x - .28, x + .28, z + 1.1, z + 2.05, GLASS, .05); [f.window(x, u, u + 1.25, .62, 1, 1, W if ds[i] is W else (.12, .06, .04), .06, .05) or f.box(x - .4, x + .4, u - .1, u, (.20, .09, .06), .08, 0) for u in (4.0, 6.0)]
    slut(h); return h
TB = B(.325, .130, .070); OM1 = (.46, .41, .32); OM2 = (.60, .60, .59); KJ = (.45, .44, .42); BRV = (.13, .065, .04)
h = ny('Markedsgade 11'); q = Q(A(11.2), A(19.45)); f = tvilling(h, q, TB, OM1, KJ, (.27, .12, .07), True, BRV, kld=(1.6,), nx=2)[0]; f.rect(1.55, 2.75, 0, 1.75, (.20, .19, .18), .035); f.rect(1.75, 2.6, 0, 1.6, (.05, .032, .026), .045); f.label(7.65, 4.0, .22, .2, .05, '11', '#ffffff', '#22305c'); [f.box(x, x + .04, .2, .95, (.16, .07, .04), .7, .66) for x in (1.45, 2.85)]; slut(h)
trappe('Markedsgade 11-13, trappen', Q(A(19.45), A(22.0)), 2.55, TB, (BRV, W), OM1)
h = ny('Markedsgade 13'); q = Q(A(22.0), A(30.25)); F = tvilling(h, q, TB, OM2, (.31, .315, .315), (.27, .12, .07), False, W, kld=(2.6, 6.4)); r = F[1]; r.rect(0, 8.6, 0, 8.1, (.44, .43, .41), .035); r.poly([(0, 8.1), (8.6, 8.1), (4.3, 11.2), (1.0, 10.1)], (.44, .43, .41), .035); r.rect(0, 8.6, 0, 3.4, (.33, .33, .32), .04); slut(h)

# ================= no. 15: low brick house with a tiled mansard; no. 17: blue corner house
A = linje((148.4, -601.7), (141.6, -621.0)); OR = B(.35, .150, .075); SV = (.040, .042, .046)
h = ny('Markedsgade 15'); q = Q(A(.1), A(9.05)); L, D = 8.95, 9.1; F = mur(h, q, 0, L, 0, D, 0, 5.2, OR); f, r, b, l = F; [g.rect(0, g.L, 0, 1.3, SV, .03) for g in (f, l)]; tagprofil(h, q, F, 0, L, [(-.12, 5.36), (.85, 7.6), (4.55, 9.1), (9.3, 5.0)], 2, MOS, OR)
[f.box(0, L, z, z + .13, OR, o, 0) for z, o in ((4.35, .06), (4.72, .08), (4.88, .13), (5.02, .19))]; f.box(-.05, L + .05, 5.14, 5.27, (.24, .25, .26), .32, 0)
for x in (2.45, 6.65): f.window(x, 2.15, 4.0, 1.55, 3, 2, SV, .09, .04); f.box(x - .95, x + .95, 2.0, 2.13, (.32, .27, .22), .12, 0); f.rect(x - .9, x + .9, 4.02, 4.28, (.23, .085, .045), .02); f.rect(x - .5, x + .5, .4, 1.1, (.02, .02, .022), .04); [f.rect(x - .42 + i * .22, x - .24 + i * .22, .45, 1.05, (.36, .37, .36), .045) for i in range(4)]
for x in (2.45, 6.65):
    kvist(h, f, x, 5.45, 1.75, 1.75, 2.2, SV, SV, -.05, 3, (.10, .105, .11)); P = [(x + 1.05 * math.cos(math.pi * i / 10), 7.15 + .42 * math.sin(math.pi * i / 10)) for i in range(11)]; f.poly(P, SV, .08); [h.quad([f.p(*u, .1), f.p(*v, .1), f.p(*v, -2.2), f.p(*u, -2.2)][::k], SV) for u, v in zip(P, P[1:]) for k in (1, -1)]
K = [(-.1, 5.35), (.95, 7.85), (4.55, 9.3)]
for (d0, z0), (d1, z1) in zip(K, K[1:]):
    S = [(*q(L - .15, d0), z0), (*q(L + .12, d0), z0), (*q(L + .12, d1), z1), (*q(L - .15, d1), z1)]; h.quad(S, ROT); h.quad(S[::-1], ROT)
    for u in (L - .15, L + .12): S = [(*q(u, d0), z0 - .35), (*q(u, d1), z1 - .35), (*q(u, d1), z1), (*q(u, d0), z0)]; h.quad(S, OR); h.quad(S[::-1], OR)
l.rect(D - 3.2, D - 2.3, 1.35, 3.6, (.03, .03, .032), .04); X = lambda d: D - d; l.window(X(4.6), 4.5, 5.9, .6, 1, 2, SV, .07, .05); RT15 = (.27, .055, .05)
for i in range(7): l.box(X(2.6) - .5 + i * .28 - .28, X(2.6) + .5 , i * .18, (i + 1) * .18, (.33, .32, .30), 1.0, 0)
l.box(X(4.1), X(1.4), 0, 1.2, RT15, 1.12, 1.0); f.box(.0, .02, 0, .02, SV, .03, 0); [l.box(X(.95) - u, X(.95) - u + .42, 1.35, 1.8, (.40, .46, .48), .55, .2) for u in (0, .48)]; roer(f, .08, 5.1, (.40, .42, .43)); f.label(.55, 3.55, .22, .2, .05, '15', '#ffffff', '#22305c'); vin(b, (2, 5, 7.5), 2.0, 3.6, 1.1, 2, 2, W); skorst(h, f, 5.0, 4.6, 8.6, 10.0, RM, .7); slut(h)
BL17 = (.255, .315, .42); HK = (.62, .62, .60); h = ny('Markedsgade 17'); q = Q(A(9.05), A(20.55)); L, D, e = 11.5, 10.6, 4.95; F = mur(h, q, 0, L, 0, D, 0, e, BL17); f, r, b, l = F; sokkel((f, r), .27)
[g.box(-.04, g.L + .04, e - .58, e - .2, HK, .07, 0) or g.box(-.1, g.L + .1, e - .2, e, HK, .2, 0) for g in (f, r)]; [g.rect(a, a + .32, .27, e - .5, HK, .03) for g, a in ((f, 0), (f, L - .32), (r, 0), (r, D - .32))]
O = [q(-.0, -.25), q(L + .25, -.25), q(L + .25, D + .1), q(0, D + .1)]; I = [q(0, .75), q(L - .75, .75), q(L - .75, D - .8), q(0, D - .8)]; [h.slope([(*O[i], e), (*O[i + 1], e), (*I[i + 1], 7.0), (*I[i], 7.0)], ROT) for i in range(3)]; T = [q(0, 5.3), q(L - 5.2, 5.3)]; h.slope([(*I[0], 7.0), (*I[1], 7.0), (*T[1], 8.3), (*T[0], 8.3)], ROT); h.slope([(*I[2], 7.0), (*I[3], 7.0), (*T[0], 8.3), (*T[1], 8.3)], ROT); h.slope([(*I[1], 7.0), (*I[2], 7.0), (*T[1], 8.3), (*T[1], 8.3)], ROT); l.poly([(0, e), (D, e), (D - .75, 7.0), (D - 5.3, 8.3), (.8, 7.0)], BL17)
for x, w, n in ((2.3, 1.9, 4), (5.5, 1.1, 2), (8.75, 1.95, 4)): f.window(x, 1.2, 3.1, w, n, 2, W, .08, .03); f.box(x - w / 2 - .2, x + w / 2 + .2, 1.02, 1.17, (.10, .10, .11), .15, 0)
def ovl(g, x, w=.8):                                                             # roof window in the steep part of the mansard
    p = lambda u, t, o: g.p(x + u, e + .15 + t * 2.05, .25 - .15 * 0 - t * 1.0 + o); h.quad([p(-w / 2 - .08, .12, .1), p(w / 2 + .08, .12, .1), p(w / 2 + .08, .85, .1), p(-w / 2 - .08, .85, .1)], DG); h.quad([p(-w / 2, .16, .13), p(w / 2, .16, .13), p(w / 2, .8, .13), p(-w / 2, .8, .13)], GLASS)
[ovl(f, x) for x in (2.0, 4.75, 8.3)]; [ovl(r, x) for x in (2.8, 7.4)]; [r.window(x, 1.2, 3.1, w, n, 2, W, .08, .03) for x, w, n in ((2.0, 1.1, 2), (4.6, 1.1, 2), (8.0, 1.9, 4))]; [bue(f, x, 3.0, 3.16, .16, (.10, .11, .13), .08) for x in (4.0, 6.7, 10.4)]; f.box(4.7, 5.25, 0, .9, (.030, .055, .045), .55, .1); roer(f, L - .55, 4.5, (.40, .43, .46)); vin(b, (2.5, 6, 9), 1.2, 2.6, 1.2, 2, 2, W); slut(h)
h = ny('Markedsgade 17, hegn og hæk'); TR = (.40, .325, .22); stakit(h, [(141.45, -621.5), (139.9, -626.1)], 1.75, TR, .135, .115, 2.4); haek(h, (139.9, -626.8), (161.5, -631.6), 1.1, 1.75, 17); slut(h)
for n, a, c, D, e, k, dor in (('Markedsgade 17A', (163.0, -623.4), (153.6, -620.2), 6.8, 3.3, (.45, .45, .44), 0), ('Markedsgade 17A, skuret', (168.0, -629.6), (160.2, -628.0), 5.4, 2.7, (.40, .40, .39), 0), ('Markedsgade 15, garagerne', (164.6, -602.5), (163.4, -614.6), 5.8, 2.7, (.42, .42, .41), 1), ('Markedsgade 9, skuret', (173.5, -575.3), (179.0, -574.9), 5.8, 2.7, (.42, .42, .41), 0)):
    h = ny(n); q = Q(a, c); L = math.dist(a, c); F = mur(h, q, 0, L, 0, D, 0, e, k); fladt(h, F, e + .1, DG, (.13, .135, .14))
    if dor: garage(F[0], 2.2, 2.5, 2.1); F[0].rect(5.0, 9.0, .1, 2.1, (.09, .075, .065), .03)
    slut(h)

# ================= nos. 20 and 22: yellow plaster with an oriel over two arched windows
S_ = linje((130.9, -618.5), (146.4, -571.9)); GU = (.60, .485, .305); LG = (.44, .47, .50); GU2 = (.50, .385, .20)
def karnap(h, f, x, c, kl, zt=10.6, vz=((5.25, 7.0), (8.6, 10.2)), rk=BLYG):        # three-sided oriel on a console, two storeys
    w, d = 1.35, .95; R = [f.p(x - w, 0, 0)[:2], f.p(x - .1 * 0 - .55, 0, d)[:2], f.p(x + .55, 0, d)[:2], f.p(x + w, 0, 0)[:2]]; Z = [h.face(R[i], R[i + 1]) for i in range(3)]; [g.rect(0, g.L, 4.55, zt, c) for g in Z]; V = lambda k, z: [(*f.p(x - w * k, 0, 0)[:2], z), (*f.p(x - .55 * k, 0, d * k)[:2], z), (*f.p(x + .55 * k, 0, d * k)[:2], z), (*f.p(x + w * k, 0, 0)[:2], z)]
    for a, u, m, v in ((1.08, 4.75, .85, 4.45), (.85, 4.45, .3, 4.0)): P, N = V(a, u), V(m, v); [h.quad([N[i], N[i + 1], P[i + 1], P[i]], kl) for i in range(3)]
    for g in Z: g.box(-.03, g.L + .03, 4.7, 4.88, kl, .08, 0); g.box(-.03, g.L + .03, 7.75, 7.95, kl, .1, 0); g.box(-.06, g.L + .06, zt - .15, zt + .08, rk, .16, 0)
    [g.window(g.L / 2, a, b_, .72 if g.L < 1.3 else .8, 1, 2, W, .08, .03) or g.box(g.L / 2 - .48, g.L / 2 + .48, a - .13, a - .02, kl, .08, 0) for g in Z for a, b_ in vz]; T = V(1.1, zt + .08); h.quad(T, rk); C = [(*f.p(x - w, 0, -1.6)[:2], zt + .08), (*f.p(x + w, 0, -1.6)[:2], zt + .08)]; h.quad([T[0], T[3], C[1], C[0]], rk)
    side = [(f.p(x - w, 0, -1.6)[:2], f.p(x - w, 0, 0)[:2]), (f.p(x + w, 0, 0)[:2], f.p(x + w, 0, -1.6)[:2])]; [h.face(a, b_).rect(0, 1.6, 8.3, zt, rk) for a, b_ in side]
h = ny('Markedsgade 20-22'); q = Q(S_(0), S_(22.0)); L, D, e = 22.0, 8.8, 8.55; F = mur(h, q, 0, L, 0, D, 0, e, GU); f, r, b, l = F; f.rect(0, L, 0, 1.75, LG, .03); l.rect(0, D, 0, 1.75, GU2, .02); tagprofil(h, q, F, 0, L, [(-.12, 8.86), (.75, 10.75), (4.4, 12.3), (9.0, 8.4)], 2, TILE, GU)
f.box(-.05, L + .05, 8.1, 8.45, LG, .14, 0); f.box(-.1, L + .1, 8.45, 8.75, LG, .3, 0); under(h, f, 8.455, .3, LG); f.box(-.05, L + .05, 1.72, 1.82, LG, .07, 0); [l.poly(p, LG, .05) for p in ([(0, 8.4), (4.4, 12.1), (4.4, 12.35), (0, 8.7)], [(4.4, 12.1), (D - .75, 10.55), (D, 8.6), (D, 8.9), (D - .75, 10.85), (4.4, 12.35)])]
def gv(f, x, z0, z1, w, n, kl, nz=2, fr=W): f.window(x, z0, z1, w, n, nz, fr, .08, .04); f.box(x - w / 2 - .12, x + w / 2 + .12, z0 - .14, z0 - .02, kl, .12, 0)
def indgang(f, x, kl, nr, fronton=True):
    f.rect(x - .85, x + .85, 0, 3.25, kl, .06); f.rect(x - .5, x + .5, .25, 2.4, W, .075); [f.rect(x - .36 + i * .37, x + i * .37 - .01, 1.45 + j * .42, 1.82 + j * .42, GLASS, .085) for i in (0, 1) for j in (0, 1)]; f.rect(x - .5, x + .5, 2.5, 3.0, GLASS, .075); f.box(x - .95, x + .95, 3.25, 3.4, kl, .22, 0); f.box(x - .6, x + .6, 0, .24, CON, .35, 0)
    if fronton: f.poly([(x - 1.0, 3.4), (x + 1.0, 3.4), (x, 3.9)], kl, .2); f.poly([(x - .7, 3.46), (x + .7, 3.46), (x, 3.78)], tuple(v * .85 for v in kl), .21)
    f.label(x, 3.12, .22, .18, .09, nr, '#ffffff', '#22305c')
for x, nr in ((2.45, '22'), (16.3, '20')): indgang(f, x, LG, nr); [gv(f, x + u, z, z + 1.05, .42, 1, LG, 1) for u in (-.32, .32) for z in (4.35, 6.35)]
for x in (5.8, 19.4): [gv(f, x, z, z + 1.75, 1.6, 4, LG) for z in (2.3, 5.25)]
for x in (12.55, 14.0): [gv(f, x, z, z + 1.7, .95, 2, LG) for z in (2.3, 5.25)]
[buet(f, x, 2.3, 4.0, .92, 2, 3, W, .22) or f.box(x - .6, x + .6, 2.16, 2.28, LG, .12, 0) for x in (8.6, 10.4)]; karnap(h, f, 9.5, GU, LG); [kvist(h, f, x, 8.95, 1.8, 1.45, 2.2, BLYG, BLYG, -.1, 4, BLYG) or f.window(x, 9.1, 10.2, 1.55, 4, 2, W, .07, -.05) for x in (5.8, 13.3, 19.4)]
[f.rect(x - .38, x + .38, .5, 1.25, (.03, .03, .032), .04) for x in (4.6, 6.8, 8.6, 10.4, 12.55, 14.0, 18.6, 20.3)]; [roer(f, x, 8.3, LG) for x in (.3, 15.05, L - .08)]; [l.window(x, 9.1, 10.2, .5, 1, 1, W, .07, .05) for x in (4.0, 4.9)]; l.window(4.0, 5.6, 6.6, .5, 1, 1, W, .07, .05); lys(h, f, 15.6, 8.75, 2.0, 1.0, .2, .6, .5)
[vin(b, (2, 5, 8, 11, 14, 17, 20), z, z + 1.6, 1.1, 2, 2, W) for z in (2.3, 5.3)]; [skorst(h, f, x, 4.6, 11.8, 13.1, RM, .75) for x in (7.5, 17.5)]; slut(h)

h = ny('Markedsgade 18'); q = Q(S_(22.05), S_(30.3)); f = tvilling(h, q, TB, OM2, (.36, .385, .41), (.20, .19, .175), True, W, (.10, .095, .095), 8.4, kld=(3.2,))[0]; f.rect(1.4, 2.5, 0, 1.5, (.14, .15, .165), .04); f.rect(1.6, 2.4, 0, 1.4, (.25, .27, .29), .05); slut(h)
trappe('Markedsgade 16-18, trappen', Q(S_(30.3), S_(32.95)), 2.65, TB, ((.05, .055, .06), (.05, .055, .06)), OM2)
h = ny('Markedsgade 16'); q = Q(S_(32.95), S_(41.2)); f = tvilling(h, q, TB, OM2, (.36, .385, .41), (.20, .19, .175), False, W, ROT, 8.4, kld=(5.2,))[0]; f.rect(6.5, 7.5, 0, 1.6, (.20, .21, .22), .04); [f.box(x, x + .04, .2, 1.0, (.62, .62, .60), .75, .7) for x in (6.35, 7.6)]; slut(h)
h = ny('Markedsgade, skraldespande')
for s in (29.6, 28.9, 28.2, 27.5, 26.8, 35.0, 35.7, 36.4): x, y = S_(s); x += .75; y -= .25; h.block([(x - .3, y - .3), (x + .3, y - .3), (x + .3, y + .3), (x - .3, y + .3)], 0, 1.05, (.028, .029, .031), (.04, .041, .043))
A2 = linje((159.9, -568.7), (150.0, -597.3))
for s in (25.6, 26.4, 27.2, 29.0): x, y = A2(s); x -= .6; h.block([(x - .3, y - .3), (x + .3, y - .3), (x + .3, y + .3), (x - .3, y + .3)], 0, 1.05, (.028, .029, .031), (.04, .041, .043))
h.parts = [Point(S_(28.2)).buffer(.3)]; slut(h)

# ================= no. 14: the same house in grey, with a flat door frame
PU = (.33, .32, .295); PU2 = (.29, .285, .265); h = ny('Markedsgade 14'); q = Q(S_(41.2), S_(49.1)); L, D = 7.9, 10.4; F = mur(h, q, 0, L, 0, D, 0, 8.55, PU); f, r, b, l = F; f.box(-.03, L + .03, 1.72, 1.85, PU2, .08, 0); tagprofil(h, q, F, 0, L, [(-.12, 8.86), (.75, 10.75), (5.2, 12.3), (10.6, 8.4)], 2, TILE, PU)
f.box(-.05, L + .05, 8.05, 8.4, PU2, .14, 0); f.box(-.1, L + .15, 8.4, 8.75, PU2, .32, 0); under(h, f, 8.405, .32, PU2); [gv(f, 1.75, z, z + 1.8, 1.65, 3, PU2) for z in (2.35, 5.4)]; [buet(f, x, 2.35, 4.15, .85, 1, 2, W, .25) or f.box(x - .55, x + .55, 2.2, 2.33, PU2, .12, 0) for x in (3.95, 5.15)]; karnap(h, f, 4.55, PU, PU2, 10.9, ((5.35, 7.1), (8.8, 10.45)), PU2)
x = 6.95; f.rect(x - .8, x + .8, 0, 3.55, PU2, .05); f.rect(x - .42, x + .42, .25, 2.45, (.36, .39, .42), .065); f.rect(x - .28, x + .28, 1.1, 2.3, GLASS, .075); [f.rect(x - .62 + i * .43, x - .3 + i * .43, 2.75, 3.3, GLASS, .065) for i in range(3)]; f.box(x - .9, x + .9, 3.55, 3.7, PU2, .28, 0); [gv(f, x + u, z, z + 1.05, .45, 1, PU2, 1, (.20, .20, .20)) for u in (-.33, .33) for z in (4.55, 6.75)]
kvist(h, f, 1.75, 8.95, 1.9, 1.45, 2.2, (.24, .25, .25), BLYG, -.1, 3, (.24, .25, .25)); [f.rect(u - .38, u + .38, .55, 1.3, (.03, .03, .032), .04) or f.rect(u - .3, u + .3, .62, 1.22, GLASS, .05) for u in (1.0, 2.6, 4.0, 5.2)]; [roer(f, u, 8.3, (.33, .33, .32)) for u in (.12, L - .1)]
r.rect(0, D, 0, 1.75, (.44, .46, .49), .03); [r.window(u, z, z + 1.2, .5, 1, 1, W, .07, .05) for u in (3.6, 4.7) for z in (2.7, 5.5, 8.2)]; [r.poly(p, PU2, .06) for p in ([(0, 8.5), (.75, 10.5), (5.2, 12.05), (5.2, 12.3), (.7, 10.8), (0, 8.8)], [(5.2, 12.05), (D, 8.5), (D, 8.75), (5.2, 12.3)])]; [vin(b, (1.8, 4.2, 6.4), z, z + 1.6, 1.1, 2, 2, W) for z in (2.4, 5.4)]; skorst(h, f, 5.6, 5.4, 11.7, 13.1, RM, .75); slut(h)

# ================= no. 12: dark-blue villa with a round white gable, set forward from the entrance wing
MB = (.052, .068, .088); MB2 = (.040, .050, .064); HK = (.66, .66, .65)
q = Q((148.5, -566.2), (150.1, -561.2)); h = ny('Markedsgade 12'); L, D = 5.25, 9.2; e = 9.3; F = mur(h, q, 0, L, 0, D, 0, e, MB); f, r, b, l = F; [g.rect(0, g.L, 0, 2.05, MB2, .03) for g in F]; m = L / 2
BU = [(0, e), (.0, 9.75), (.35, 9.85)] + [(m - (m - .35) * math.cos(t), 9.85 + 2.2 * math.sin(t)) for t in [math.pi / 2 * i / 8 for i in range(1, 9)]]; BU = BU + [(L - x, z) for x, z in BU[::-1][1:]]; gavl(h, f, BU, e - .1, MB, .3); gavl(h, b, BU, e - .1, MB, .3)
for (x0, z0), (x1, z1) in zip(BU[1:], BU[2:-1]):
    if x1 <= x0: continue
    h.slope([(*q(x0, .2), z0), (*q(x0, D), z0), (*q(x1, D), z1), (*q(x1, .2), z1)][::1 if x0 >= m - .01 else -1], ROT); K = [f.p(x0, z0 + .12, .16), f.p(x1, z1 + .12, .16), f.p(x1, z1 + .12, -.25), f.p(x0, z0 + .12, -.25)]; h.quad(K, HK); h.quad(K[::-1], HK); K = [f.p(x0, z0 - .3, .16), f.p(x1, z1 - .3, .16), f.p(x1, z1 + .12, .16), f.p(x0, z0 + .12, .16)]; h.quad(K, HK); h.quad([f.p(x0, z0 - .3, .16), f.p(x1, z1 - .3, .16), f.p(x1, z1 - .3, 0), f.p(x0, z0 - .3, 0)][::-1], HK)
[f.box(a, c, 9.45, 9.85, HK, .24, 0) for a, c in ((-.15, .55), (L - .55, L + .15))]; f.box(m - .22, m + .22, 11.85, 12.5, HK, .24, -.2); f.poly([(m + .5 * math.cos(math.pi * i / 10), 10.35 + .5 * math.sin(math.pi * i / 10)) for i in range(11)], HK, .03); f.poly([(m + .4 * math.cos(math.pi * i / 10), 10.42 + .38 * math.sin(math.pi * i / 10)) for i in range(11)], GLASS, .045); [f.rect(m + u - .02, m + u + .02, 10.4, 10.75, HK, .055) for u in (-.18, 0, .18)]
[g.box(-.05, g.L + .05, 9.1, 9.35, HK, .22, 0) for g in (r, l)]
for z, zz in ((2.95, 4.95), (6.85, 8.85)): [f.window(m + u, z, zz, w, 1, 1, W, .1, .04) for u, w in ((-1.02, .55), (0, 1.05), (1.02, .55))]; f.box(m - 1.5, m + 1.5, z - .16, z - .02, MB2, .14, 0); f.rect(m - 1.45, m + 1.45, zz + .05, zz + .13, MB2, .02)
f.window(m, .6, 1.55, 1.1, 2, 1, W, .1, .04); f.box(-.0, .45, 1.95, 2.45, HK, .2, 0); [l.window(x, z, zz, .5, 1, 1, W, .08, .04) for x in (D - 1.3,) for z, zz in ((3.1, 4.8), (6.9, 8.6))]; [vin(b, (1.4, 3.8), z, z + 1.7, 1.1, 2, 2, W) for z in (3.0, 6.9)]; h.clear = None; slut(h)
h = ny('Markedsgade 12, nordfløjen'); q = Q((148.75, -561.0), (150.1, -556.75)); L, D = 4.45, 7.6; F = mur(h, q, 0, L, 0, D, 0, 6.6, MB); f, r, b, l = F; f.rect(0, L, 0, 2.05, MB2, .03); f.box(0, L + .1, 6.1, 6.75, HK, .2, 0); f.box(0, L + .15, 6.6, 6.78, HK, .32, 0); tagprofil(h, q, F, 0, L, [(-.12, 6.88), (.6, 9.0), (3.8, 10.4), (7.8, 6.6)], 2, ROT, MB)
f.window(.75, 2.95, 4.85, .6, 1, 1, W, .1, .04); f.window(2.75, 2.95, 4.85, 1.15, 1, 1, W, .1, .04); [f.box(a, c, 2.8, 2.93, MB2, .13, 0) for a, c in ((.35, 1.15), (2.05, 3.45))]; f.rect(.4, 1.1, .7, 1.5, GLASS, .04); kvist(h, f, 1.75, 6.95, 1.95, 1.75, 2.2, W, BLYG, -.1, 2, BLYG); vin(b, (1.4, 3.1), 3, 4.6, 1.1, 2, 2, W); slut(h)
h = ny('Markedsgade 12, indgangen'); q = Q((144.3, -566.8), (144.9, -565.0)); L, D = 1.9, 5.8; F = mur(h, q, 0, 4.2, 0, D, 0, 6.3, MB); f, r, b, l = F; f.rect(0, 4.2, 0, 1.5, MB2, .03); f.box(-.1, 2.6, 6.0, 6.4, HK, .2, 0); tagprofil(h, q, F, 0, 4.2, [(-.1, 6.5), (.45, 8.3), (2.9, 8.9), (6.0, 6.3)], 2, ROT, MB); l.box(-.1, D + .1, 6.0, 6.4, HK, .2, 0)
bue(f, 1.05, 1.7, 4.55, 1.15, HK, .4, .04); bue(f, 1.05, 1.7, 3.95, .85, W, .05, .055); f.rect(.8, 1.3, 2.9, 3.8, GLASS, .065); [h.block([q(.3, -.1 - 2.6 + i * .28), q(1.8, -.1 - 2.6 + i * .28), q(1.8, 0), q(.3, 0)], i * .185, (i + 1) * .185, (.27, .27, .265), (.31, .31, .30)) for i in range(9)]; HR = (.36, .37, .38)
P0, P1 = q(.32, -2.5), q(.32, -.1); [h.quad([(*P0, .9 + u), (*P1, 2.55 + u), (*P1, 2.62 + u), (*P0, .97 + u)][::k], HR) for u in (0, -.45) for k in (1, -1)]; vin(b, (1.5,), 3, 4.5, 1, 2, 2, W); slut(h)

# ================= the new brick building from the corner of Frisegade to no. 12: two storeys and a tiled roof
NB = B(.42, .165, .085); RA = (.17, .175, .18); O_ = [(151.6, -557.0), (167.9, -506.4), (153.2, -492.7), (143.4, -492.7)]; I_ = [(142.2, -554.0), (156.4, -510.1), (145.9, -500.5), (143.3, -500.6)]; e, zr = 6.0, 10.6
h = ny('Frisegade 50, Markedsgade 10'); R = O_ + I_[::-1]; h.parts.append(Polygon(R)); F = [h.face(R[i], R[(i + 1) % 8]) for i in range(8)]; [g.rect(0, g.L, 0, e, NB) for g in F]; f, sk, nf, ve, i1, i2, i3, sg = F; BETON = (.46, .455, .435); sg.rect(0, sg.L, 0, e, BETON, .02); [sg.rect(0, sg.L, z, z + .025, (.30, .30, .29), .03) for z in (1.6, 3.2, 4.8)]
M = [((o[0] + i[0]) / 2, (o[1] + i[1]) / 2) for o, i in zip(O_, I_)]
def ud(P, k):                                                                    # move the corners of an open line k metres to its right (outwards, walking north along the front)
    out = []
    for i, p in enumerate(P):
        N = []
        for a, c in ((P[i - 1], p) if i else (P[0], P[1]), (p, P[i + 1]) if i < len(P) - 1 else (P[-2], P[-1])): d = math.dist(a, c); N.append(((c[1] - a[1]) / d, -(c[0] - a[0]) / d))
        dd = 1 + N[0][0] * N[1][0] + N[0][1] * N[1][1]; out.append((p[0] + k * (N[0][0] + N[1][0]) / dd, p[1] + k * (N[0][1] + N[1][1]) / dd))
    return out
OO, II = ud(O_, .35), ud(I_, -.35); [h.slope([(*OO[i], e - .05), (*OO[i + 1], e - .05), (*M[i + 1], zr), (*M[i], zr)], ROT) or h.slope([(*II[i + 1], e - .05), (*II[i], e - .05), (*M[i], zr), (*M[i + 1], zr)], ROT) for i in range(3)]
for g, z in ((sg, BETON), (ve, NB)): g.poly([(0, e - .05), (g.L, e - .05), (g.L / 2, zr - .08)], z, .02 if g is sg else 0)
[g.box(-.1, g.L + .1, e - .18, e - .02, RA, .42, .25) for g in (f, sk, nf, i1, i2, i3)]; [g.rect(0, g.L, 0, .3, (.30, .30, .29), .02) for g in F]; [g.rect(0, g.L, 3.12, 3.2, (.29, .10, .05), .015) for g in F if g is not sg]
def ndoer(g, x): g.rect(x - .55, x + .55, .25, 2.7, RA, .04); g.rect(x - .42, x + .42, .45, 2.58, GLASS, .05); g.box(x - .8, x + .8, 0, .22, (.42, .42, .40), .7, 0)
def nvin(g, x, z0, z1, w=1.3): g.rect(x - w / 2, x + w / 2, z0, z1, RA, .035); g.rect(x - w / 2 + .08, x + .15, z0 + .08, z1 - .08, GLASS, .05); g.rect(x + .23, x + w / 2 - .08, z0 + .08, z1 - .08, GLASS, .05)
DO, VI = (2.6, 13.0, 17.5, 27.7, 31.0, 41.0, 45.0, 50.4), (5.5, 10.1, 20.4, 24.9, 33.8, 38.3, 47.8); [ndoer(f, x) for x in DO]; [nvin(f, x, 1.25, 2.7) for x in VI]; [nvin(f, x, 3.75, 5.2) for x in DO + VI]
for g, D1, V1 in ((sk, (5.0, 15.0), (2.2, 8.3, 11.7, 18.0)), (nf, (4.9,), (1.8, 8.0))): [ndoer(g, x) for x in D1]; [nvin(g, x, 1.25, 2.7) for x in V1]; [nvin(g, x, 3.75, 5.2) for x in D1 + V1]
nvin(ve, 2.4, 1.25, 2.7); nvin(ve, 5.4, 1.25, 2.7); [nvin(ve, x, 3.75, 5.2) for x in (2.4, 5.4)]; n = 12; w = i3.L / n; [ndoer(i3, (i + .3) * w) or nvin(i3, (i + .72) * w, .9, 2.7) or nvin(i3, (i + .5) * w, 3.75, 5.2, 1.6) for i in range(n)]; [nvin(i2, x, z, z + 1.5) for x in (2.8, 7.0, 11.2) for z in (1.2, 3.75)]
i3.box(0, i3.L, 3.0, 3.15, (.55, .55, .53), 1.5, 0); [kvist(h, i3, x, 6.5, 2.6, 1.9, 3.0, (.12, .125, .13), (.13, .135, .14), -.6, 2, (.12, .125, .13)) for x in (5.0, 18.0, 31.0, 43.0)]; [roer(f, x, 5.8, RA) for x in (.15, 15.2, 29.3, 43.0, f.L - .1)]; slut(h)

# ================= the wooden fence towards Fejoegade
h = ny('Markedsgade 22, hegnet mod Fejøgade'); PL = (.32, .295, .265); P = [(113.4, -610.6), (121.8, -615.4), (130.2, -619.6)]
for a, c in zip(P, P[1:]): g = bar(h, a, c, .1, 2.0, PL, solid=False); w = h.face(c, a); [z.rect(0, z.L, .25 * i, .25 * i + .02, (.17, .155, .14), .06) for z in (g, w) for i in range(1, 8)]
h.parts = [LineString(P).buffer(.1)]; haek(h, (131.0, -620.6), (133.4, -621.6), 1.9, 2.5, 23, (.060, .085, .028)); slut(h)

OSM = (615808010, 615805294, 454207189, 454207192, 454207193, 1507401718)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM] + [Polygon([(162.0, -567.0), (174.4, -566.2), (178.8, -569.0), (179.1, -575.0), (173.9, -575.6), (174.0, -579.6), (171.8, -579.8), (172.5, -585.3), (164.6, -582.7), (158.4, -600.4), (149.8, -597.4), (159.7, -568.6)])]
ASF, FLI, SF = (72, 72, 75), (122, 119, 114), (112, 106, 98)
PAVED = [(LineString([(170.5, -518), (163.0, -543), (158.0, -558), (149.5, -583), (143.5, -603), (136.8, -622)]).buffer(6.9, cap_style=2), FLI), (LineString([(158, -563.5), (170, -561.3), (190, -560)]).buffer(6.6, cap_style=2), FLI), (Polygon([(168.0, -506.5), (172.5, -507), (180.5, -484), (180.0, -476), (165, -484), (150.0, -486), (143.4, -492.6), (153.2, -492.6)]), FLI),
         (Polygon([(150.0, -597.2), (158.4, -600.2), (164.6, -602.3), (163.4, -614.6), (157.0, -604.7), (148.4, -601.8)]), SF), (Polygon([(148.4, -566.3), (146.4, -571.8), (134.5, -568.2), (138.0, -564.6), (144.4, -566.8)]), SF), (Polygon([(142.1, -554.2), (156.2, -510.2), (145.9, -500.5), (136.0, -497.0), (134.0, -508.0), (126.0, -545.0)]), (148, 138, 122))]
LAWNS = [Polygon([(165.2, -549.2), (173.5, -551.8), (176, -549.4), (181.4, -552.6), (181.2, -556.0), (165.6, -556.2), (163.8, -554.2)]), Polygon([(141.8, -622.0), (152.0, -624.6), (161.0, -628.4), (160.5, -631.0), (140.4, -627.0)])]
ASFALT, YARDS, LANES = [], [], []
NYTRAE = [(119.6, -607.6, .85), (124.8, -609.8, .9), (127.6, -613.6, .55), (147.5, -627.6, .55)]
KLASSE = {}
