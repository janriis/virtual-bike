# Oesterbrogade from Fromsgade to Ryesgade: nos. 18A-40 on the south side, nos. 35-47 and Ryesgade 2A on the north side.
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Seen: all fronts, the gables towards gaps and corners. Guessed: all backs and rear wings, the west front of the white corner house on Fromsgade, what the hedges hide on the north side.
import math
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
import gadehuse as G
from gadehuse import B, GLASS, TILE, haek, shop, bar
from strandgade import W, BL_, DG, doer, roer, skorst, lys, bue, buet, rude, braedder
from stald import tag
from vendersgade import sokkel, kam

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
# s = metres along the road from no. 20's garage (691.1, -637), d = metres to the left (north) of the centre line
LN = LineString([(691.1, -637.0), (710.0, -650.1), (739.9, -671.9), (749.1, -677.1), (772.1, -690.0), (789.3, -698.7), (810.3, -708.9), (827.7, -716.9), (845.6, -723.6), (883.8, -734.4)])
def P(s, d):
    a, b = LN.interpolate(max(0, s - 1.5)), LN.interpolate(s + 1.5); p = LN.interpolate(s); L = math.dist((a.x, a.y), (b.x, b.y)); return (p.x - (b.y - a.y) / L * d, p.y + (b.x - a.x) / L * d)
SO_, ZK, FELT, MOS = (.030, .031, .034), (.33, .36, .38), (.085, .088, .090), (.075, .078, .062); RT = (.36, .125, .050); GRS = (.045, .085, .025)
def fag(f, X, z0, z1, w, nx=2, nz=2, fr=W, s=(.20, .19, .18)): vin(f, X, z0, z1, w, nx, nz, fr, .08, s)
def hus(n, A, B_, D, e, c):                                                      # front from A to B, left to right as seen from the road
    h = ny(n); q = Q(A, B_); L = math.dist(A, B_); return h, q, L, mur(h, q, 0, L, 0, D, 0, e, c)
def bagv(h, q, x0, x1, d0, d1, e, r, c, roof): F = mur(h, q, x0, x1, d0, d1, 0, e, c); sadel(h, q, x0, x1, d0, d1, e, r, roof, 'd', c, .1); [vin(g, [1.6 + i * 3 for i in range(int((g.L - 1) / 3))], 1.0, 2.2, 1.0) for g in F[1:]]
def bagside(b, z0=1.0, z1=2.3): vin(b, [1.6 + i * 2.8 for i in range(int((b.L - 1.2) / 2.8))], z0, z1, 1.0)
def hegn(n, a, b, z, c, m, st=.16, vand=False, solid=True):                      # board fence seen from both sides
    h = ny(n)
    for u, v in ((a, b), (b, a)):
        g = h.face(u, v); g.rect(0, g.L, .05, z, m, .0)
        if vand: [g.box(0, g.L, .08 + i * st, .08 + i * st + st * .72, c, .03, 0) for i in range(int((z - .08) / st))]
        else: braedder(g, 0, g.L, .05, z, c, m, st)
    h.parts = [LineString([a, b]).buffer(.06)]; slut(h)
def hk(n, a, b, w=1.1, z=1.9, c=(.060, .080, .022), seed=1):
    h = ny(n); L = math.dist(a, b); k = max(1, round(L / 9)); t = lambda u: (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u); [haek(h, t(i / k), t((i + 1) / k), w, z + .06 * (i % 3), seed + i, c, 9) for i in range(k)]; slut(h)

# ================= south side, from the corner of Fromsgade
# ---- the white corner house with a balustrade
HV = (.60, .60, .59); h, q, L, F = hus('Fromsgade 1', (712.9, -666.2), (711.4, -678.7), 8.7, 3.2, HV); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.7, 3.2, 3.3, FELT, 's', HV, .15, (.10, .10, .10)); sokkel(F, .25)
fag(f, (1.8, 4.2, 9.0, 11.2), 1.0, 2.35, 1.1); doer(f, 6.6, .05, 2.15, .95, W, .05, True); b.window(5.0, 1.5, 2.4, 1.0, 2, 1, W); b.window(9.4, 1.5, 2.4, 1.0, 2, 1, W); roer(f, .15, 3.1); [skorst(h, f, x, 4.35, 6.2, 7.3, (.30, .11, .07), .55) for x in (3.4, 11.4)]
K = [(719.8, -665.0), (715.9, -662.2), (713.5, -663.3), (712.9, -666.2), (719.6, -667.0)]; h.parts.append(Polygon(K)); BA = (.36, .36, .34); S_ = [h.face(K[i], K[(i + 1) % 5]) for i in range(5)]; h.lid(K, 3.3, DG, True)
for i, g in enumerate(S_[:3] + S_[4:]):
    g.rect(0, g.L, 0, 3.35, HV); g.rect(0, g.L, 0, .3, (.035, .035, .037), .03); g.box(-.1, g.L + .1, 3.2, 3.42, BA, .2, 0); [g.box(.08 + j * .22, .18 + j * .22, 3.05, 3.2, (.15, .15, .15), .1, 0) for j in range(int(g.L / .22))]
    if i < 3: [g.box(.12 + j * .24, .24 + j * .24, 3.42, 3.95, BA, -.02, -.14) for j in range(int((g.L - .15) / .24))]; g.box(-.05, g.L + .05, 3.95, 4.1, BA, .05, -.2); [g.box(a, a + .3, 3.42, 4.12, BA, .04, -.22) for a in (0, g.L - .3)]
S_[0].window(2.95, 1.35, 2.8, 1.05, 1, 1, W, .08); g = S_[1]; doer(g, g.L / 2, .2, 2.5, 1.0, W, .05); g.box(g.L / 2 - .7, g.L / 2 + .7, 0, .2, (.10, .10, .10), .45, 0); [g.box(a - .1, a + .1, 1.9, 2.15, (.35, .36, .38), .14, 0) for a in (g.L / 2 - .95, g.L / 2 + .95)]; S_[2].window(1.4, 1.35, 2.8, 1.0, 1, 1, W, .08); roer(S_[0], .7, 3.1); slut(h)
E1 = (723.6, -667.7); h = ny('Fromsgade 1, havemuren'); bar(h, (719.9, -665.1), E1, .22, 2.25, HV, (.10, .10, .10)); slut(h)
# ---- the house behind it on Fromsgade
h, q, L, F = hus('Fromsgade 3', (710.6, -685.1), (709.6, -693.3), 8.4, 3.0, (.58, .55, .48)); sadel(h, q, 0, L, 0, 8.4, 3.0, 3.4, RT, 's', (.58, .55, .48), .1); sokkel(F); fag(F[0], (1.2, 3.0, 7.0), 1.0, 2.3, 1.0); doer(F[0], 5.0, .05, 2.1, .95, W, .05, True); bagside(F[2]); slut(h)
# ---- no. 18A: new long house in pale long bricks
A18, B18 = (747.0, -684.1), (731.3, -674.5); GB = B(.42, .39, .32); SV = (.022, .023, .026); h, q, L, F = hus('Østerbrogade 18A', A18, B18, 8.1, 3.15, GB); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.1, 3.15, 3.5, SO_, 's', GB, .08, (.05, .052, .056)); f.box(-.1, L + .1, 3.02, 3.18, (.16, .17, .18), .24, .1); sokkel(F, .15, (.15, .15, .145))
for x, w, z0, z1, n in ((5.6, 2.75, 1.75, 2.85, 2), (9.65, 1.4, 1.35, 2.85, 1), (16.95, 1.6, 1.8, 2.85, 1)): f.rect(x - w / 2 - .07, x + w / 2 + .07, z0 - .1, z1 + .07, SV, .03); f.window(x, z0, z1, w, n, 1, SV, .06, .05); f.rect(x - w / 2 + .1, x + w / 2 - .1, z0 + .06, z0 + .42, (.42, .47, .45), .075)
[f.box(a, c, z0 - .1, z0 - .03, (.20, .20, .195), .05, 0) or f.rect(a, c, z0 - .03, 2.9, tuple(v * .86 for v in GB[:3]) + GB[3:], .008) for a, c, z0 in ((10.45, 11.3, 1.35), (14.7, 16.1, 1.8))]; [lys(h, f, x, 3.15, 3.5, 4.05, .5, w, .85) for x, w in ((5.8, .8), (6.7, .8), (13.1, 1.1))]; [roer(f, x, 3.0) for x in (3.1, L - .15)]
vin(b, (2.2, 9.0, 16.0), .9, 2.4, 1.4, 1, 1, SV); b.window(5.6, .05, 2.4, 2.6, 3, 1, SV); b.window(12.5, .05, 2.4, 2.6, 3, 1, SV); l.poly([(1.2, 3.15), (6.9, 3.15), (4.05, 5.6)], GLASS, .03); l.window(4.05, .1, 2.5, 3.6, 3, 1, SV); slut(h)
u = ((723.9 + 6.4 * .0) - 731.3, -669.9 + 674.5); k_ = math.hypot(*u); u = (u[0] / k_, u[1] / k_); T = lambda x: (B18[0] + u[0] * x, B18[1] + u[1] * x)                        # along the fences west of no. 18A
h = ny('Østerbrogade 18A, garagen'); q = Q(T(1.25), T(6.7)); F = mur(h, q, 0, 5.45, 0, 6.3, 0, 2.9, GB); fladt(h, F, 2.95, (.06, .068, .08), DG); g = F[0]; g.box(-.06, 5.5, 2.55, 3.05, (.06, .068, .08), .12, 0); g.rect(.3, 4.75, .05, 2.55, (.045, .052, .062), .02); [g.rect(.3, 4.75, .1 + i * .13, .115 + i * .13, (.02, .024, .03), .035) for i in range(19)]
g.label(5.1, 2.25, .62, .36, .04, '18A', '#20211f'); g.box(4.95, 5.3, 1.2, 1.6, (.05, .06, .07), .14, .02); slut(h); hegn('Østerbrogade 18A, lågen', T(.05), T(1.2), 1.75, (.17, .18, .19), (.17, .18, .19)); hegn('Østerbrogade 18A, plankeværket', T(6.75), E1, 1.95, (.19, .15, .10), (.10, .08, .055), .15)
hegn('Østerbrogade 18A, det mørke hegn', (750.9, -686.4), (747.1, -684.2), 1.8, (.055, .062, .072), (.03, .034, .04), .3, True); hegn('Østerbrogade 18A, det hvide hegn', (753.9, -688.9), (750.6, -687.2), 1.75, (.62, .63, .64), (.25, .26, .27), .2, True)

# ---- low double houses, nos. 20-26
def dobbelt(n, A, B_, D, e, r_, m, c0, c1, t0, t1, X0, X1):
    h, q, L, F = hus(n, A, B_, D, e, c0); f, r, b, l = F; f.rect(m, L, 0, e, c1, .03); r.rect(0, r.L, 0, e, c1, .03); b.rect(0, L - m, 0, e, c1, .03)
    for x0, x1, t, c, o in ((0, m, t0, c0, 1), (m, L, t1, c1, 0)):
        kk = r_ / (D / 2); a, z = q(x0 - .06 * o, -.2), q(x1 + .06 * (1 - o), -.2); a2, z2 = q(x0 - .06 * o, D / 2), q(x1 + .06 * (1 - o), D / 2); a3, z3 = q(x0 - .06 * o, D + .2), q(x1 + .06 * (1 - o), D + .2)
        h.slope([(*a, e - .2 * kk), (*z, e - .2 * kk), (*z2, e + r_), (*a2, e + r_)], t); h.slope([(*z3, e - .2 * kk), (*a3, e - .2 * kk), (*a2, e + r_), (*z2, e + r_)], t)
    l.poly([(0, e), (D, e), (D / 2, e + r_)], c0); r.poly([(0, e), (D, e), (D / 2, e + r_)], c1, .03); sokkel(F, .2, (.035, .035, .037)); f.box(-.03, L + .03, e - .3, e - .06, (.55, .54, .50), .07, 0); f.box(-.03, L + .03, e - .06, e + .06, (.42, .43, .43), .2, .08); kam(h, f, [m], e, r_, D, (.36, .36, .35), .22)
    for x, w, c in X0 + X1: doer(f, x, .1, 2.2, w, c, .05, c == W) if w < 0 or len((x, w, c)) == 0 else None
    return h, q, f, F, L
def doere(f, X):
    for x, w, c, gl in X: f.rect(x - w / 2 - .1, x + w / 2 + .1, .1, 2.45, W, .035); doer(f, x, .12, 2.35, w, c, .05, gl)
GUL, GRA = (.62, .385, .115), (.205, .210, .220); h, q, f, F, L = dobbelt('Østerbrogade 20-22', (769.4, -695.6), (758.2, -690.0), 8.2, 3.05, 3.8, 5.9, GUL, GRA, FELT, SO_, (), ())
fag(f, (1.15, 2.95), 1.1, 2.6, .95, 2, 3); fag(f, (8.65, 10.8), 1.1, 2.55, .9, 2, 3); doere(f, ((4.75, .95, W, True), (6.7, .95, W, None))); lys(h, f, 8.4, 3.05, 3.8, 4.1, .5, 1.0, .9); [roer(f, x, 2.9) for x in (.12, L - .12)]; [F[3].window(x, 4.0, 5.1, .6, 1, 1, W) for x in (3.3, 4.7)]
f.label(.3, 2.0, .22, .2, .03, '20', '#ffffff', '#20264d'); bagside(F[2]); bagv(h, q, 8.4, 12.4, 8.2, 13.2, 2.8, 1.2, GRA, FELT); bagv(h, q, .3, 3.6, 8.2, 13.5, 2.7, 1.1, GUL, FELT); slut(h)
GR6, GL4 = (.43, .42, .395), B(.52, .42, .22); MR = (.20, .045, .030); RB = (.27, .095, .042); h, q, f, F, L = dobbelt('Østerbrogade 24-26', (783.2, -702.8), (773.1, -697.5), 8.0, 3.1, 3.8, 5.25, GR6, GL4, RT, RB, (), ())
fag(f, (1.05, 2.6), 1.1, 2.5, .95, 2, 3); fag(f, (8.0, 9.95), 1.1, 2.6, 1.0, 2, 3, MR); doere(f, ((4.35, .95, W, True),)); doer(f, 6.15, .1, 2.6, 1.15, (.12, .075, .045), .05, True); [lys(h, f, x, 3.1, 3.8, 4.0, .45, .95, .9) for x in (1.6, 3.9)]; [roer(f, x, 2.95) for x in (.12, L - .12)]
[F[3].window(x, 4.0, 5.3, .8, 2, 2, W) for x in (3.0, 5.0)]; F[1].window(3.4, 4.2, 5.4, .65, 2, 3, (.10, .16, .26)); F[1].rect(5.0, 5.8, 4.2, 5.5, B(.44, .34, .17), .02); f.label(3.55, 2.3, .25, .2, .03, '26', '#222222'); f.label(7.05, 2.8, .25, .2, .03, '24', '#222222'); bagside(F[2]); bagv(h, q, 1.0, 4.9, 8.0, 17.5, 2.7, 1.2, GR6, FELT); slut(h)
hegn('Østerbrogade 26, hegnet', (784.0, -703.6), (781.3, -716.0), 1.7, (.115, .075, .055), (.06, .04, .03), .2, True)

# ---- no. 28: yellow house with a mansard roof, and Rens & Vask
GU8 = (.52, .315, .070); h, q, L, F = hus('Østerbrogade 28', (806.2, -715.2), (795.4, -713.5), 9.8, 5.4, GU8); f, r, b, l = F; mansard(h, q, 0, L, 0, 9.8, 5.45, .4, 2.35, .8, SO_)
for g in F: g.rect(0, g.L, 0, .9, tuple(v * .93 for v in GU8), .04); g.box(-.06, g.L + .06, 4.85, 5.4, (.60, .60, .57), .07, 0); g.box(-.25, g.L + .25, 5.3, 5.48, (.62, .62, .60), .3, 0)
def v8(g, x, z0, z1, w): g.rect(x - w / 2 - .18, x + w / 2 + .18, z0 - .05, z1 + .22, W, .03); g.rect(x - w / 2 - .26, x + w / 2 + .26, z1 + .1, z1 + .26, W, .05); g.window(x, z0, z1, w, 1, 2, SV, .08, .05); g.box(x - w / 2 - .2, x + w / 2 + .2, z0 - .12, z0, (.10, .09, .08), .12, 0)
v8(f, 1.35, 2.0, 4.15, 1.15); v8(f, 4.1, 2.0, 4.15, 1.15); [f.window(x, .25, .75, .9, 2, 1, SV, .06, .05) for x in (1.35, 4.1)]
BY = [f.p(6.3, 0, 0)[:2], f.p(6.9, 0, .85)[:2], f.p(9.6, 0, .85)[:2], f.p(10.2, 0, 0)[:2]]; h.parts.append(Polygon(BY))
for i in range(3): g = h.face(BY[i], BY[i + 1]); g.rect(0, g.L, 0, 4.7, GU8); g.box(-.05, g.L + .05, 4.55, 4.75, (.20, .19, .17), .16, 0); v8(g, g.L / 2, 2.0, 4.1, 1.3 if i == 1 else .55); h.slope([(*g.p(-.1, 0, .16)[:2], 4.74), (*g.p(g.L + .1, 0, .16)[:2], 4.74), (*f.p(7.2 + 1.9 * min(1, i), 0, .02)[:2], 5.25), (*f.p(7.2 + 1.9 * max(0, i - 1), 0, .02)[:2], 5.25)], FELT)
[kvist(h, f, x, 5.95, 1.65, 1.6, 1.6, SV, (.06, .062, .066), .12, 1, (.06, .062, .066)) for x in (2.0, 5.3, 8.7)]; [g.window(x, 2.2, 3.8, 1.0, 2, 2, SV) for g in (r, l) for x in (3.0, 6.9)]; l.rect(0, l.L, 0, .9, (.42, .27, .07), .045); bagside(b, 2.0, 3.6); skorst(h, f, 5.4, 4.9, 7.9, 9.3, (.28, .10, .06), .8); [roer(f, x, 5.2) for x in (.15, L - .15)]
f.label(10.6, 2.6, .28, .24, .03, '28', '#222222'); slut(h)
h = ny('Rens & Vask'); q = Q((794.6, -712.1), (787.7, -711.0)); L = math.dist((794.6, -712.1), (787.7, -711.0)); LYS = (.56, .56, .55); F = mur(h, q, 0, L, 0, 9, 0, 3.55, LYS); fladt(h, F, 3.55, (.055, .058, .062), DG); f = F[0]; MO = (.050, .054, .060)
for g in (F[0], F[1]): g.box(-.08, g.L + .08, 2.75, 3.65, MO, .3 if g is f else .06, 0)
shop(h, f, .25, L - .25, 'neutral', None, W, .3, 2.7, .72); f.label(L / 2, 3.2, 3.6, .62, .33, 'Rens & Vask', '#f2f2f2'); f.box(L * .72 - .9, L * .72 + .9, 0, .15, (.30, .29, .27), .8, 0)
q2 = lambda x, d: q(x, d + 9); F2 = mur(h, q, -.3, 7.6, 9, 28.5, 0, 3.7, LYS); fladt(h, F2, 3.7, (.33, .34, .34), DG); vin(F2[1], (3, 7, 11, 15), 1.4, 2.5, 1.6, 2, 1, W); F2[1].rect(16.6, 18.8, .05, 2.6, (.30, .32, .33), .03); slut(h, ('Falster Textilservice', 'service', 'laundry', f.p(L / 2, 0, 2)[:2]))
# ---- no. 30: pale blue-white house
LB = (.52, .545, .60); h, q, L, F = hus('Østerbrogade 30', (812.0, -716.65), (806.3, -715.25), 8.4, 3.35, LB); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.4, 3.35, 3.9, MOS, 's', LB, .08); sokkel(F, .4, (.05, .055, .075)); f.box(-.03, L + .03, 3.1, 3.3, W, .06, 0); [f.box(.1 + i * .3, .2 + i * .3, 2.98, 3.1, W, .05, 0) for i in range(19)]
f.rect(.25, 1.35, .3, 2.95, W, .035); doer(f, .8, .3, 2.45, .95, W, .05, True); f.window(.8, 2.55, 2.9, .9, 1, 1, W, .05, .05); f.box(.1, 1.5, 0, .28, (.25, .25, .24), .7, 0); fag(f, [3.6], 1.35, 2.9, 3.5, 6, 2, W, W); tag(h, f, 2.6, 4.0, 1.7, 1.5, 2.8, W, (.50, .50, .48), -.6); lys(h, f, .95, 3.35, 3.9, 4.2, .45, .5, .5); bagside(b); roer(f, .12, 3.2); slut(h)

# ---- nos. 32-40: the low row
R0, R1 = (838.6, -730.5), (812.9, -721.4); RS = B(.37, .15, .085); VI, GG, G5 = (.60, .60, .585), (.58, .42, .14), (.40, .405, .40); D = 6.9
h, q, L, F = hus('Østerbrogade 32-40', R0, R1, D, 2.65, VI); f, r, b, l = F; BR = (.10, .065, .050)
for i, (x0, x1, c, t) in enumerate(((0, 9.4, VI, MOS), (9.4, 13.4, GG, MOS), (13.4, 17.7, RS, RT), (17.7, 22.5, G5, FELT), (22.5, L, RS, SO_))):
    f.rect(x0, x1, 0, 2.65, c, .03); b.rect(L - x1, L - x0, 0, 2.65, c, .03); o0, o1 = .06 * (i == 0), .06 * (i == 4); z = 2.65 - .2 * 2.9 / (D / 2)
    for d in (-.2, D + .2): M = [q(x0 - o0, d), q(x1 + o1, d), q(x1 + o1, D / 2), q(x0 - o0, D / 2)]; S = [(*M[0], z), (*M[1], z), (*M[2], 5.55), (*M[3], 5.55)]; h.slope(S if d < 0 else [S[1], S[0], S[3], S[2]], t)
l.poly([(0, 2.65), (D, 2.65), (D / 2, 5.55)], VI); r.rect(0, D, 0, 2.65, GG, .03); r.poly([(0, 2.65), (D, 2.65), (D / 2, 5.55)], GG, .03); sokkel(F, .18, (.04, .04, .042)); f.box(-.03, L + .03, 2.55, 2.7, (.30, .31, .32), .2, .08)
[f.window(x, 1.05, 2.15, 1.0, 1, 1, (.07, .075, .07), .06) for x in (1.7, 3.0, 4.25)]; doer(f, 5.8, .1, 2.2, .95, (.085, .095, .060), .05, True); fag(f, [7.9], 1.0, 2.3, 1.7, 3, 1, BR); fag(f, [10.8], 1.1, 2.25, 1.5, 3, 2, BR); doer(f, 12.95, .1, 2.2, .8, BR, .05, True)
doer(f, 13.95, .1, 2.15, .85, W, .05); fag(f, (15.5, 16.95), 1.05, 2.25, .85); fag(f, [19.1], 1.05, 2.3, 1.7); doer(f, 21.5, .1, 2.15, .95, W, .05, True); doer(f, 23.3, .1, 2.15, .95, (.42, .45, .47), .05, True); fag(f, [25.2], 1.1, 2.3, 1.7, 3, 2, (.33, .36, .38))
lys(h, f, 5.2, 2.65, 2.9, D / 2, .5, .6, .6); tag(h, f, 15.7, 3.25, 1.7, 1.25, 2.3, W, (.45, .45, .43), -.75); kam(h, f, (13.4, 17.7, 22.5), 2.65, 2.9, D, (.33, .32, .30), .18); r.window(3.6, 3.4, 4.3, .7, 1, 1, W); bagside(b)
slut(h)
h = ny('Østerbrogade 34, stakittet'); ST = (.21, .175, .125)
for a, c in ((q(13.2, -2.9), q(21.9, -2.9)),):
    for u, v in ((c, a), (a, c)): g = h.face(u, v); [g.rect(.04 + i * .17, .14 + i * .17, .08, .95 + .04 * (i % 2), ST, .03) for i in range(int(g.L / .17))]; [g.rect(0, g.L, z, z + .08, tuple(k * .7 for k in ST), .015) for z in (.25, .72)]
    h.parts = [LineString([a, c]).buffer(.05)]
slut(h)

# ================= north side: villas behind hedges
GS = B(.47, .395, .27); LG = (.62, .50, .28); h, q, L, F = hus('Østerbrogade 35-37', (738.4, -655.3), (753.7, -661.9), 8.6, 3.5, LG); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.6, 3.5, 3.6, TILE, 's', LG, .25, W); f.rect(8.9, L, 0, 3.5, GS, .03); r.rect(0, 8.6, 0, 3.5, GS, .03); r.poly([(0, 3.5), (8.6, 3.5), (4.3, 7.1)], GS, .03)
t = mur(h, q, 5.2, 8.9, -.35, 4, 0, 4.4, LG)[0]; h.parts.pop(); sadel(h, q, 5.2, 8.9, -.35, 4.2, 4.4, 2.4, TILE, 'd', LG, .25, W); t.window(1.85, 4.3, 5.5, 1.1, 2, 2, W); t.window(1.85, 1.0, 2.5, 1.6, 3, 2, W); fag(f, (1.4, 3.7), 1.0, 2.5, 1.2); doer(f, 9.9, .2, 2.35, 1.0, W, .05, True); fag(f, (11.6, 13.6, 15.3), 1.15, 2.5, .95)
[kvist(h, f, x, 4.1, 1.35, 1.35, 2.4, W, TILE, -.6, 2, (.27, .29, .31)) for x in (3.4, 13.9)]; bagside(b); [skorst(h, f, x, 4.3, 6.8, 8.1, (.40, .31, .18), .6) for x in (7.0, 12.4)]; bagv(h, q, 5.5, 8.7, 8.6, 17.5, 2.8, 1.3, LG, TILE); sokkel(F, .3, (.25, .24, .22)); slut(h)
h, q, L, F = hus('Østerbrogade 39', (756.9, -663.9), (763.7, -666.7), 8.2, 3.4, GS); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.2, 3.4, 3.5, TILE, 's', (.42, .36, .24), .2); f.box(0, L, 3.1, 3.4, B(.38, .31, .20), .06, 0); fag(f, (1.6, 5.4), 1.1, 2.5, 1.1); doer(f, 3.5, .15, 2.35, .95, W, .05, True); kvist(h, f, 4.7, 4.0, 1.35, 1.35, 2.4, W, TILE, -.6, 2, (.27, .29, .31)); lys(h, f, 2.0, 3.4, 3.5, 4.1, .5, .6, .7)
[r.window(x, 4.2, 5.2, .7, 2, 2, W) for x in (4.1,)]; bagside(b); skorst(h, f, 2.6, 4.1, 6.7, 7.8, (.40, .31, .18), .6); bagv(h, q, 2, 5.8, 8.2, 13, 2.7, 1.2, GS, TILE); sokkel(F, .25, (.25, .24, .22)); slut(h)
RD = B(.38, .155, .085); h, q, L, F = hus('Østerbrogade 41', (766.6, -667.7), (775.0, -671.1), 8.6, 3.55, RD); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.6, 3.55, 3.5, TILE, 's', RD, .02); kam(h, f, (.12, L - .12), 3.55, 3.5, 8.6, (.34, .13, .07), .24); f.box(0, L, 3.2, 3.5, (.27, .10, .055), .07, 0)
for x, w, n in ((2.0, 1.9, 3), (5.2, 1.15, 2), (7.1, 1.15, 2)): buet(f, x, 1.0, 2.75, w + .3, 1, 1, W, .22, 8, .03); buet(f, x, 1.12, 2.6, w, n, 2, (.24, .055, .035), .2, 8, .06)
[lys(h, f, x, 3.55, 3.5, 4.3, .4, .75, .9) for x in (2.6, 5.2)]; F2 = mur(h, q, L, L + 2.6, .4, 8, 0, 3.1, RD); fladt(h, F2, 3.1, (.30, .12, .07), DG); F2[0].window(1.3, 1.1, 2.5, 1.3, 2, 2, W); bagside(b); sokkel(F, .3, (.22, .20, .18)); bagv(h, q, 3, 7.5, 8.6, 15, 2.8, 1.2, RD, TILE); slut(h)
h, q, L, F = hus('Østerbrogade 43', (780.1, -675.8), (788.3, -679.2), 8.6, 3.5, GS); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.6, 3.5, 3.5, TILE, 's', GS, .2); [g.rect(0, g.L, 0, 3.5, (.27, .26, .245), .03) or g.poly([(0, 3.5), (8.6, 3.5), (4.3, 7.0)], (.27, .26, .245), .03) for g in (l,)]
f.box(0, L, 3.05, 3.4, B(.35, .28, .17), .07, 0); [f.box(.1 + i * .36, .28 + i * .36, 2.9, 3.05, B(.35, .28, .17), .06, 0) for i in range(int(L / .36))]; fag(f, (1.7, 6.9), 1.2, 2.6, 1.0, 2, 3, W, (.28, .10, .055)); [f.box(x + a - .09, x + a + .09, 1.1, 2.75, B(.33, .13, .08), .04, 0) for x in (1.7, 6.9) for a in (-.62, .62)]; doer(f, 4.3, .2, 2.4, 1.0, W, .05, True)
[kvist(h, f, x, 4.0, 1.3, 1.35, 2.4, W, TILE, -.6, 2, (.35, .37, .39)) for x in (2.4, 6.5)]; [l.window(x, 4.3, 5.4, .8, 2, 2, W) for x in (3.4, 5.2)]; bagside(b); skorst(h, f, 5.0, 4.3, 6.8, 7.9, (.40, .31, .18), .6); sokkel(F, .3, (.25, .24, .22)); slut(h)
MB = B(.25, .095, .065); h, q, L, F = hus('Østerbrogade 45', (790.7, -681.3), (799.4, -684.4), 9.2, 4.1, W); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.2, 4.1, 3.7, TILE, 's', MB, .05); l.rect(0, 9.2, 0, 4.1, MB, .03); r.poly([(0, 4.1), (9.2, 4.1), (4.6, 7.8)], (.58, .58, .57), .03); kam(h, f, (.1, L - .1), 4.1, 3.7, 9.2, (.24, .09, .06), .2)
f.box(0, L, 3.75, 4.1, W, .09, 0); [f.box(.08 + i * .34, .26 + i * .34, 3.4, 3.75, (.52, .52, .51), .07, 0) for i in range(int(L / .34))]; fag(f, (1.35, 3.4, 5.5, 7.6), 1.6, 2.95, 1.0, 2, 2, W, (.35, .35, .34)); sokkel(F, .45, (.24, .24, .235)); kvist(h, f, 4.4, 4.7, 1.6, 1.6, 2.6, W, ZK, -.6, 2, (.36, .38, .40)); [lys(h, f, x, 4.1, 3.7, 4.6, .42, .7, .8) for x in (1.9, 7.1)]
r.window(4.6, 4.7, 5.9, .9, 2, 2, W); bagside(b, 1.5, 2.8); skorst(h, f, 5.0, 4.6, 7.4, 8.8, (.30, .11, .06), .7); bagv(h, q, 5.0, 8.4, 9.2, 16.5, 2.9, 1.3, MB, TILE); slut(h)
h = ny('Østerbrogade 45, carporten'); q = Q((800.0, -685.9), (802.7, -686.8)); c0 = (.55, .55, .54)
for x, d in ((.1, .1), (2.7, .1), (.1, 5), (2.7, 5)): p = q(x, d); h.block([(p[0] - .05, p[1] - .05), (p[0] - .05, p[1] + .05), (p[0] + .05, p[1] + .05), (p[0] + .05, p[1] - .05)], 0, 2.35, c0, c0)
h.block([q(-.1, -.3), q(-.1, 5.4), q(2.9, 5.4), q(2.9, -.3)], 2.35, 2.55, c0, (.40, .41, .41)); h.parts = [Polygon([q(2.6, 0), q(2.6, 5), q(2.8, 5), q(2.8, 0)])]; slut(h)
GB7 = B(.45, .37, .215); h, q, L, F = hus('Østerbrogade 47', (802.5, -687.6), (810.8, -690.2), 8.8, 3.9, GB7); f, r, b, l = F; sadel(h, q, 4.7, L, 0, 8.8, 3.9, 3.0, TILE, 's', GB7, .2); F2 = mur(h, q, 0, 4.8, -.25, 9.0, 0, 5.9, GB7); g = F2[0]; sadel(h, q, 0, 4.8, -.25, 9.0, 5.9, 1.75, TILE, 'd', GB7, .15, (.36, .29, .17))
QN = B(.36, .29, .165); [g.box(a, a + (.42 if i % 2 else .3), .3 + i * .42, .3 + i * .42 + .34, QN, .05, 0) or g.box(4.8 - a - (.42 if i % 2 else .3), 4.8 - a, .3 + i * .42, .3 + i * .42 + .34, QN, .05, 0) for i in range(13) for a in (0,)]; AN = (.075, .085, .095); G._ring(g, 2.4, 6.75, .24, QN, .03); g.box(0, 4.8, 3.65, 3.85, QN, .05, 0)
g.window(2.4, 4.3, 5.5, 1.5, 2, 1, AN); g.window(2.4, 1.1, 2.75, 2.0, 3, 1, AN); f.window(6.7, 1.1, 2.6, 1.8, 3, 1, AN); [F2[1].window(x, 4.3, 5.4, .9, 1, 1, AN) for x in (7.6,)]; vin(F2[3], (2.2, 5.6), 1.1, 2.6, 1.1, 1, 1, AN); vin(F2[3], (2.2, 5.6), 4.2, 5.4, 1.1, 1, 1, AN); vin(r, (2.4, 6.2), 1.1, 2.5, 1.2, 2, 1, AN); doer(r, 4.3, .1, 2.25, .95, AN, .05, True); bagside(b); bagv(h, q, 1.2, 5.6, 8.8, 14.8, 2.8, 1.3, GB7, TILE); slut(h)
# ---- Ryesgade 2A: pale blue house with a balcony in the gable
LL = (.55, .585, .66); TG_ = (.070, .074, .078); h, q, L, F = hus('Ryesgade 2A', (818.8, -697.9), (830.5, -701.4), 8.6, 3.7, LL); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.6, 3.7, 3.7, TG_, 's', LL, .3, (.55, .56, .58)); sadel(h, q, 2.9, 8.9, -.5, 4.3, 3.7, 3.65, TG_, 'd', (.40, .42, .47), .35, W); sokkel(F, .35, (.33, .34, .37))
for g in F: g.box(0, g.L, 3.3, 3.6, W, .07, 0); [g.box(.08 + i * .3, .2 + i * .3, 3.12, 3.3, W, .06, 0) for i in range(int(g.L / .3))]
t = h.face(q(2.9, -.5), q(8.9, -.5)); t.rect(1.5, 4.5, 4.4, 5.9, (.16, .17, .19), .02); t.window(3.0, 4.45, 5.75, 1.5, 2, 1, W, .07, .04); t.box(.7, 5.3, 4.95, 5.05, W, .42, .34); [t.rect(.7 + i * .19, .82 + i * .19, 4.0, 5.0, W, .38) for i in range(24)]; t.box(.4, 5.6, 3.7, 3.95, W, .45, 0); h.lid([t.p(.4, 0, .45)[:2], t.p(5.6, 0, .45)[:2], t.p(5.6, 0, 0)[:2], t.p(.4, 0, 0)[:2]], 3.95, DG, True)
fag(f, (1.4, 3.6, 5.9, 8.2, 10.6), 1.35, 2.85, 1.05, 2, 3, W, W); doer(l, 3.4, .4, 2.6, 1.05, W, .05, True); l.box(2.7, 4.1, 0, .4, (.36, .37, .38), .9, 0); [l.window(x, 4.5, 5.6, .75, 2, 2, W) for x in (3.7, 5.0)]; l.window(6.3, 1.9, 2.6, 1.1, 2, 1, W); r.window(4.3, 4.5, 5.6, .9, 2, 2, W); bagside(b); skorst(h, f, 5.0, 5.2, 6.9, 8.2, (.05, .05, .052), .35); [roer(f, x, 3.5) for x in (.12, L - .12)]
bagv(h, q, 6.2, 11, 8.6, 17.5, 3.0, 1.4, LL, TG_); slut(h)

# ================= hedges, fences and walls along the north side (d 7.2 is the edge of the pavement)
h = ny('Østerbrogade, trådhegnet ved den grønne plet'); ST_ = (.33, .36, .37)
for a in range(16, 52, 3):
    p0, p1 = P(a, 7.6), P(min(a + 3, 52), 7.6); h.block([(p0[0] - .03, p0[1] - .03), (p0[0] - .03, p0[1] + .03), (p0[0] + .03, p0[1] + .03), (p0[0] + .03, p0[1] - .03)], 0, 1.2, ST_, ST_)
    for u, v in ((p0, p1), (p1, p0)): g = h.face(u, v); g.rect(0, g.L, 1.14, 1.18, ST_, .01); [h.quad([g.p(i * .4, .1, .01), g.p(min(i * .4 + .8, g.L), 1.12, .01), g.p(min(i * .4 + .82, g.L), 1.12, .01), g.p(i * .4 + .02, .1, .01)], ST_) for i in range(int(g.L / .4))]
h.parts = [LineString([P(a, 7.6) for a in range(16, 53, 4)]).buffer(.05)]; slut(h); hk('Østerbrogade, hækken ved den grønne plet', P(16, 8.6), P(52, 8.6), 1.2, 1.6, (.085, .080, .024), 40)
GE, GEM = (.225, .265, .150), (.13, .155, .09); hegn('Østerbrogade 35, porten', P(52.2, 7.5), P(54.4, 7.5), 1.75, GE, GEM, .14); hegn('Østerbrogade 35, plankeværket', P(54.5, 7.4), P(63.0, 7.4), 1.2, GE, GEM, .14); hk('Østerbrogade 35, efeuen', P(54.6, 8.0), P(63.0, 8.0), .9, 2.05, (.045, .090, .022), 50)
hk('Østerbrogade 37, hækken', P(66.3, 8.6), P(70.2, 8.2), 1.0, 1.55, (.035, .060, .022), 60); hk('Østerbrogade 39, hækken', P(73.0, 7.9), P(81.5, 7.9), 1.1, 1.75, (.035, .062, .022), 64)
RH = (.30, .080, .060); h = ny('Østerbrogade 41, det røde trådhegn'); C = [P(82, 7.4), P(94.0, 7.4)]
for a, c in ((C[0], C[1]), (P(99.6, 8.0), P(98.0, 15.5))):
    L = math.dist(a, c); n = max(1, round(L / 2.6))
    for u, v in ((a, c), (c, a)): g = h.face(u, v); [g.rect(0, g.L, z, z + .06, RH, .02) for z in (.1, .92)]; [g.rect(i * .16, i * .16 + .015, .15, .92, (.42, .42, .40), .0) for i in range(int(g.L / .16))]; [g.box(i * L / n - .04, i * L / n + .04, 0, 1.05, RH, .04, -.04) for i in range(n + 1)]
h.parts = [LineString(C).buffer(.05)]; slut(h)
hk('Østerbrogade 43, hækken', P(101.8, 8.0), P(112.5, 8.0), 1.2, 1.85, (.045, .072, .024), 70); GR_ = (.045, .11, .075); hegn('Østerbrogade 47, lågen', P(118.6, 7.8), P(120.3, 7.8), 1.25, GR_, (.03, .06, .045), .17); hk('Østerbrogade 47, hækken', P(120.5, 7.9), P(134.0, 7.9), 1.3, 1.95, (.090, .088, .022), 80)
SV_ = [P(145.5, 11.0), P(147.2, 7.6), P(163.0, 7.6)]; h = ny('Ryesgade 2A, havemuren'); [bar(h, a, c, .3, .45, (.20, .195, .18), (.27, .265, .25)) for a, c in zip(SV_, SV_[1:])]; slut(h); hk('Ryesgade 2A, buskene', P(149.5, 9.4), P(161.0, 9.4), 1.6, 1.5, (.100, .092, .026), 90)
hk('Østerbrogade 28, buskene', (798.0, -712.4), (804.6, -713.7), .8, 1.5, (.030, .060, .020), 95)
for i, (s, d) in enumerate(((36, 6.9), (69, 6.9), (104, 6.9), (141, 6.9))):                          # lamps
    h = ny('Østerbrogade øst, lampe %d' % (i + 1)); x, y = P(s, d); c = (.35, .37, .38); m = 8; ring = lambda a, b_, r: [(a + r * math.cos(-2 * math.pi * j / m), b_ + r * math.sin(-2 * math.pi * j / m)) for j in range(m)]
    h.block(ring(x, y, .09), 0, 1.3, c, c); h.block(ring(x, y, .055), 1.3, 8, c, c); t = P(s, d - 1.1); f = h.face((x, y), t); f.box(0, f.L, 7.94, 8.02, c, .04, -.04); h.block(ring(*t, .27), 7.78, 7.98, (.20, .21, .22), c); h.lid(ring(*t, .24), 7.77, (.75, .74, .68), True); h.parts = [Polygon(ring(x, y, .1))]; slut(h)

OSM = (614430409, 1020772220, 1020772221, 614430334, 614429990, 614428016, 614431024, 614430505, 614429966, 614429285, 614431727, 614431188, 614428757, 614427857, 614430936, 614428622, 614431774)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
SLID, GRUS, AS_ = (84, 82, 78), (112, 108, 100), (70, 70, 71)
S_ = lambda p: LN.project(Point(p)); K_ = lambda a, b_: [P(S_(b_), -5.9), P(S_(a), -5.9), a, b_]                 # from the pavement's edge in to two points
PAVED = [(Polygon(K_((785.5, -710.5), (795.3, -712.6))), AS_), (Polygon([(781.5, -716), (783.9, -704), (787.7, -711), (781.0, -738)]), AS_), (Polygon(K_((753.6, -688.6), (757.9, -690.4))), SLID), (Polygon([(753.6, -688.6), (757.9, -690.4), (753.6, -699.0), (749.5, -697.0)]), SLID),
    (Polygon(K_((769.5, -695.8), (772.9, -697.6))), SLID), (Polygon([(772.9, -697.6), (769.0, -705), (765.9, -702.9), (769.5, -695.8)]), SLID), (Polygon(K_((806.5, -715.3), (813.0, -716.9))), SLID), (Polygon([P(63.2, 7), P(66.0, 7), P(67.0, 15.5), P(63.0, 15)]), SLID), (Polygon([P(112.6, 7), P(118.4, 7), (802.6, -687), (800, -685.6)]), GRUS)]
_L = [Polygon([P(s, 7.4) for s in range(16, 146, 5)] + [P(s, 13.5) for s in range(141, 15, -5)]), Polygon([P(146, 9), P(147.5, 7.7), P(163, 7.7), P(163, 13), P(146, 13)])]
PAVED = [(p.buffer(1.3, join_style=2), c) for p, c in PAVED]      # the ground picture has 2 m cells out here: narrow paving drowns in the lawn otherwise
_U = unary_union([p for p, c in PAVED]); LAWNS = [g for p in _L for g in getattr(p.buffer(0).difference(_U), 'geoms', [p.buffer(0).difference(_U)]) if g.area > 1]
NYTRAE = [(*P(s, d), k) for s, d, k in ((22, 13, 1.1), (29, 15, 1.2), (36, 13, 1.05), (43, 15.5, 1.25), (50, 13.5, 1.0), (31, 24, 1.2), (44, 25, 1.15), (85, 13, .5), (107, 12.5, .45), (136, 12.5, .45), (31, -6.2, .55))]
