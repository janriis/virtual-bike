# Oesterbrogade from Peter Freuchensvej / Groenlandsvej to the crossing with Vesterskovvej and Gedser Landevej: REMA 1000 with its car park, the OK station with shop and car wash, the cleared plot no. 143, and the houses on Godthaabsvej whose gardens face the road.
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap. Lettering only, no logos.
# Guessed: the north side of REMA 1000, all garden sides of the houses, sheds, and what stands behind the hedges. The car park lies about a metre above Vesterskovvej in reality; the model is flat here.
import math, random
from shapely.geometry import Polygon, LineString, Point
import gadehuse as G
import oesterbrogade4 as O4
import oesterbrogade6 as O6
from oesterbrogade6 import *
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3)
LN = LineString([(1451.7, -873.7), (1482.9, -878.4), (1520.5, -884.6), (1583.3, -895.4), (1596.2, -897.2), (1620.9, -901.1), (1642.4, -904.5)])
def P(s, d):
    a, b = LN.interpolate(max(0, s - 1.5)), LN.interpolate(s + 1.5); p = LN.interpolate(s); L = math.dist((a.x, a.y), (b.x, b.y)); return (p.x - (b.y - a.y) / L * d, p.y + (b.x - a.x) / L * d)
def X(x, d):
    lo, hi = 0, LN.length
    for _ in range(40):
        m = (lo + hi) / 2; lo, hi = (m, hi) if LN.interpolate(m).x < x else (lo, m)
    return P(lo, d)
def hx(n, x0, x1, d, *a, **k): hk(n, X(x0, d), X(x1, d), *a, **k)
def post(h, p, r, z0, z1, c, m=8): return ror(h, p, r, z0, z1, c, m)
RB1, PIL, FAS, FAD, PUD = B(.40, .135, .070), (.60, .59, .56), (.27, .275, .28), (.085, .088, .092), (.215, .21, .195)
ZN, NAV, OKR, WD = (.36, .375, .385), (.012, .028, .16), (.50, .020, .028), (.125, .072, .042); GRN = (.018, .075, .055)

# ================= REMA 1000: brick hall with white pilasters, and the tiled gable with the arcade towards the car park
h = ny('Rema 1000, Østerbrogade'); q = Q((1539.2, -843.4), (1574.0, -843.2)); D = 24.5; f, r, b, l = mur(h, q, 0, 34.8, 0, D, 0, 4.2, RB1)
for g in (f, b): g.rect(0, g.L, 4.1, 4.95, FAS, .06); g.box(-.1, g.L + .1, 4.88, 5.0, FAD, .12, -.1)
for g in (l, r): g.poly([(-.05, 4.1), (g.L + .05, 4.1), (g.L + .05, 4.95), (g.L / 2, 5.6), (-.05, 4.95)], FAS, .06)
[h.slope([(*q(a, u0), 4.96), (*q(a + 34.8, u0), 4.96), (*q(a + 34.8, D / 2), 5.62), (*q(a, D / 2), 5.62)], (.115, .12, .13)) for a, u0 in ((0, 0), (0, D))]
[l.rect(i * 1.02, i * 1.02 + .02, 4.15, 4.9 + .6 * (1 - abs(1 - 2 * i / 24)), (.20, .205, .21), .075) for i in range(1, 24)]
for i in range(6): x = D - (.18 + i * 4.83); l.box(x - .16, x + .16, 0, 4.12, PIL, .07, 0)
for i in range(4): x = D - (i * 4.83 + 7.7) + .15; l.rect(x - 2.0, x + 2.0, 2.3, 3.05, (.16, .16, .16), .02); l.rect(x - 1.95, x + 1.95, 2.36, 2.98, (.33, .37, .38), .035)
l.rect(D - 9.6, D - 8.5, .05, 2.3, (.43, .44, .44), .04); l.rect(D - 3.6, D - 2.2, .05, 2.4, (.43, .44, .44), .04)
for x in (.16, 4.95): f.box(x - .16, x + .16, 0, 4.12, PIL, .07, 0)
for x0, x1 in ((1.3, 4.3), (6.0, 8.9)): f.rect(x0, x1, 2.4, 3.05, (.16, .16, .16), .02); f.rect(x0 + .05, x1 - .05, 2.46, 2.98, (.33, .37, .38), .035)
f.rect(2.25, 3.25, .05, 2.4, (.055, .065, .075), .04); f.rect(3.05, 3.1, 1.0, 1.25, ZN, .06)
[b.box(x - .16, x + .16, 0, 4.12, PIL, .07, 0) for x in range(1, 34, 5)]; b.rect(12, 15, .05, 3.0, (.40, .41, .41), .04); [(g_.rect(x, x + .9, 5.0, 5.0, FAS)) for g_ in () for x in ()]
g = h.face(q(27, 6), q(29, 6)); h.block([q(26, 4), q(28.4, 4), q(28.4, 5.6), q(26, 5.6)], 4.9, 5.9, (.42, .43, .43), (.35, .36, .36)); slut(h)

h = ny('Rema 1000, Østerbrogade, indgang'); q = Q((1573.9, -843.45), (1588.4, -843.35)); D = 24.6; BW = 10.3; f, r, b, l = mur(h, q, 0, BW, 0, D, 0, 3.45, RB1); RTL = (.300, .095, .045); BRW = (.150, .085, .050)
E_ = sadel(h, q, -1.2, 15.2, 0, D, 3.35, 4.45, RTL, 's' if 0 else 'd', BRW, .3, (.30, .085, .04))
for g in E_: [g.rect(x, x + .025, 3.4, 3.35 + 4.45 * (1 - abs(1 - 2 * x / g.L)) - .3, (.085, .048, .030), .02) for x in [i * .33 for i in range(2, int(g.L / .33) - 1)]]
g = E_[0]; g.label(8.15, 4.4, 7.6, 1.72, .06, 'REMA 1000', '#2b3f94'); g.label(8.15, 4.4, 7.4, 1.58, .09, 'REMA 1000', '#e4e6f3')
h.quad([(*q(x, d), 3.33) for x, d in ((BW, 0), (BW, D), (15.0, D), (15.0, 0))], (.36, .35, .33)); s_ = h.face(q(14.55, 0), q(14.55, D)); s_.box(0, s_.L, 2.95, 3.4, PIL, .12, -.2); s2 = h.face(q(14.55, D), q(14.55, 0)); s2.rect(0, s2.L, 2.95, 3.4, PIL, .2)
f.box(BW, 14.7, 2.95, 3.4, PIL, .02, -.25)
for i in range(6): post(h, q(14.5, .25 + i * 4.8), .17, 0, 3.0, (.66, .65, .62), 10)
for x, t in ((2.65, 1), (7.4, 0)):                                                         # the two windows in the gable
    f.box(x - 1.55, x + 1.55, .78, .9, PIL, .08, 0); f.rect(x - 1.5, x + 1.5, .9, 2.95, (.06, .062, .065), .03); f.rect(x - 1.42, x + 1.42, 1.6, 2.87, GLASS, .05); f.rect(x - 1.42, x + 1.42, .98, 1.58, (.34, .42, .25), .05)
    f.rect(x - 1.42, x - .2, .98, 1.58, (.55, .56, .52), .06); f.label(x - .8, 1.28, 1.0, .3, .07, 'MERE FRISK', '#3c5a28'); [f.poly([(x + .3 + i * .33, 1.02), (x + .55 + i * .33, 1.02), (x + .5 + i * .33, 1.42), (x + .35 + i * .33, 1.42)], c, .07) for i, c in enumerate(((.42, .10, .03), (.46, .30, .04), (.14, .24, .05)))]
    if t: f.label(x + .05, 2.5, .9, .26, .07, 'ÅBEN', '#ffffff'); f.label(x + .05, 2.12, 1.0, .34, .07, '7-21', '#ffffff')
[f.rect(0, BW, z, z + .02, (.20, .07, .04), .012) for z in (.55, 3.05)]
def glas(g, x0, x1, z1, n): g.rect(x0, x1, .05, z1, (.055, .057, .06), .03); w = (x1 - x0) / n; [g.rect(x0 + i * w + .05, x0 + (i + 1) * w - .05, .15, z1 - .08, GLASS, .05) for i in range(n)]
glas(r, .5, 5.2, 2.9, 4); r.rect(.5, 5.2, 2.3, 2.9, (.030, .032, .036), .06); r.label(2.4, 2.6, 2.2, .34, .08, 'INDGANG', '#e8e8e8'); r.label(4.5, 1.9, .8, .22, .08, 'ÅBEN', '#ffffff'); r.label(4.5, 1.62, .85, .26, .08, '7-21', '#ffffff'); glas(r, 6.0, 9.0, 2.7, 2); glas(r, 11.2, 14.0, 2.7, 2)
[r.rect(x0, x1, .12, .85, (.36, .42, .28), .06) for x0, x1 in ((6.05, 8.95), (11.25, 13.95))]
for i, (u, c) in enumerate(((1.1, (.42, .16, .03)), (2.1, (.10, .22, .04)), (3.1, (.44, .30, .04)), (9.6, (.55, .55, .54)), (10.4, (.55, .55, .54)))):       # fruit crates and sacks under the arcade
    R = [q(BW + a_, u + e_) for a_, e_ in ((.12, -.42), (.95, -.42), (.95, .42), (.12, .42))]; h.block(R, 0, .72, (.075, .12, .055) if u < 5 else c, tuple(c)); [ror(h, q(BW + .3 + .22 * (j % 3), u - .28 + .28 * (j // 3)), .09, .72, .86, c, 6) for j in range(9)] if u < 5 else None
g = h.face(q(14.35, 17.2), q(14.35, 22.6)); [(g_.rect(0, g_.L, .25, 1.9, (.035, .10, .055), .03), g_.label(g_.L / 2, 1.35, 4.6, .42, .05, 'FRUGT & GRØNT', '#f2efe0'), g_.label(g_.L / 2, .75, 3.6, .34, .05, 'ÅRETS AFDELING', '#f2efe0')) for g_ in (h.face(q(14.4, 17.2), q(14.4, 22.6)),)]
[ror(h, q(14.4, d), .03, 0, 2.0, ZN, 6) for d in (17.2, 19.9, 22.6)]
h.parts = h.parts[:1] + [Point(q(14.5, .25 + i * 4.8)).buffer(.25) for i in range(6)] + [LineString([q(14.4, 17.2), q(14.4, 22.6)]).buffer(.1)]; slut(h, ('Rema 1000, Østerbrogade', 'mad', 'supermarket', q(16, 3)))

# ================= OK: shop, car wash, canopy and pumps
h = ny('OK, butik og bilvask, Østerbrogade'); q = Q((1548.4, -858.9), (1574.1, -858.8)); L = 25.7; D = 15.5; f, r, b, l = mur(h, q, 0, L, 0, D, 0, 3.0, PUD)
h.lid([q(0, 0), q(L, 0), q(L, D), q(0, D)], 3.3, (.13, .135, .14), True)
for g in (f, r, l): g.box(-.12, g.L + .12, 2.72, 3.4, FAD, .14, -.12); g.box(-.14, g.L + .14, 3.36, 3.44, ZN, .17, -.12); [g.rect(x, x + .02, 2.75, 3.35, (.045, .047, .05), .15) for x in [i * 1.5 for i in range(1, int(g.L / 1.5) + 1)]]
l.rect(0, l.L, 0, 2.72, RB1, .012); [l.box(x - .15, x + .15, 0, 2.72, PIL, .06, 0) for x in (.17, 4.9, 9.9, D - .17)]; l.rect(5.3, 6.4, .05, 2.45, (.47, .48, .48), .04)      # l runs from the back (x = 0 at D) to the road
l.rect(12.5, 14.7, .3, 2.6, (.45, .05, .06), .05); l.rect(12.6, 14.6, .4, 2.5, NAV, .065); l.label(13.6, 1.45, 1.35, 1.75, .08, 'R', '#e9ecf6')
f.rect(2.7, 3.65, .05, 2.2, (.45, .46, .45), .04); [f.rect(x0, x1, .85, 2.1, (.30, .30, .30), .03) or f.rect(x0 + .06, x1 - .06, .91, 2.04, c, .045) for x0, x1, c in ((1.35, 2.35, (.50, .28, .17)), (3.95, 4.7, (.62, .57, .52)), (5.1, 5.75, (.62, .52, .50)))]
[ror(h, f.p(x, 0, .3)[:2], .001, 0, .01, FAD) for x in ()]; f.rect(1.55, 1.8, 1.1, 1.75, (.58, .56, .52), .06); f.rect(1.92, 2.17, 1.1, 1.75, (.20, .085, .05), .06)
glas(f, 6.4, 9.8, 2.65, 3); f.rect(9.8, 15.4, 0, 2.7, (.045, .042, .040), .02); glas(f, 10.0, 15.2, 2.45, 5); f.rect(12.4, 13.6, .1, 2.35, (.30, .32, .33), .05) if 0 else None
f.box(9.75, 15.5, 2.45, 3.62, (.055, .032, .020), .2, 0); [f.rect(9.8 + i * .19, 9.92 + i * .19, 2.45, 3.6, tuple(v * k for v in WD), .24) for i in range(30) for k in ((.85, 1.1, .95, 1.2)[i % 4],)]; f.label(12.6, 3.03, 1.5, .78, .28, 'OK', '#a01720')
f.poly([(14.9 + .36 * math.cos(a_ * .5236), 3.0 + .36 * math.sin(a_ * .5236)) for a_ in range(12)], (.075, .028, .022), .3); f.label(14.9, 3.0, .5, .2, .32, 'KAFFE', '#d9b98c')
[f.rect(x, x + .55, .75, 1.5, c, .065) for x, c in ((10.3, (.50, .12, .10)), (11.3, (.55, .50, .20)), (14.4, (.12, .20, .32)))]
glas(f, 15.8, 19.4, 2.6, 3); f.box(15.8, 19.4, 0, .5, (.12, .075, .045), .05, 0); [f.box(x, x + .5, 0, .45, (.16, .085, .04), .75, .3) for x in (6.6, 8.6, 16.2, 17.6, 18.6)]                      # window seats, benches of logs
f.rect(20.0, 20.6, .3, 2.0, (.44, .45, .45), .03); f.box(19.95, 20.65, .1, 1.95, (.42, .43, .43), .5, .1); f.rect(20.02, 20.58, .9, 1.75, (.42, .05, .05), .52)
f.rect(21.2, 24.7, 0, 2.6, (.38, .385, .38), .02); f.rect(21.35, 24.5, 0, 2.45, (.040, .042, .045), .035); f.rect(21.5, 24.35, 2.05, 2.2, (.75, .70, .55), .05); [f.rect(x, x + .1, 0, 2.05, (.13, .135, .14), .05) for x in (21.7, 24.1)]
f.box(20.9, 24.6, 2.95, 3.75, (.075, .078, .082), .3, -.1); f.label(23.3, 3.35, 2.1, .66, .33, 'VASK', '#f1f1ef'); [f.poly(Z_, (.80, .80, .79), .33) for Z_ in ([(21.15, 3.1), (22.0, 3.1), (22.0, 3.32), (21.8, 3.34), (21.68, 3.56), (21.4, 3.56), (21.3, 3.34), (21.15, 3.3)],)]; [f.poly([(x + .09 * math.cos(a_ * .7854), 3.1 + .09 * math.sin(a_ * .7854)) for a_ in range(8)], FAD, .34) for x in (21.36, 21.8)]
[f.rect(24.9, 25.4, z, z + .5, c, .04) for z, c in ((1.9, (.12, .30, .22)), (1.3, (.55, .56, .55)))]
[(r.rect(x, x + 1.35, .5, 2.2, (.10, .105, .11), .03), r.rect(x + .08, x + 1.27, .58, 2.12, c, .045)) for x, c in ((.9, (.50, .16, .22)), (2.7, (.52, .50, .50)), (4.6, (.11, .15, .17)), (6.6, (.11, .15, .17)), (9.2, (.11, .15, .17)), (11.6, (.11, .15, .17)))]
r.box(6.2, 9.2, 3.05, 3.85, (.075, .078, .082), .3, -.1); r.label(7.9, 3.45, 1.9, .62, .33, 'VASK', '#f1f1ef'); h.block([q(8, 7), q(9.4, 7), q(9.4, 8.2), q(8, 8.2)], 3.3, 4.1, (.40, .41, .41), (.36, .37, .37)); [ror(h, q(x, d), .14, 3.3, 4.2, ZN) for x, d in ((14, 6), (16.5, 9))]; slut(h, ('OK Plus, Østerbrogade', 'service', 'fuel', q(12.6, -3)))

h = ny('OK, pumpetaget, Østerbrogade'); q = Q((1557.2, -874.8), (1567.1, -874.6)); W2, WX = (.66, .665, .66), (.70, .705, .70); O_ = [q(-.75, -.75), q(10.6, -.75), q(10.6, 15.6), q(-.75, 15.6)]; I_ = [q(0, 0), q(9.9, 0), q(9.9, 15.0), q(0, 15.0)]
h.lid(O_, 4.98, (.30, .305, .31), True); h.quad([(*p, 4.22) for p in I_[::-1]], (.42, .43, .43))
for i in range(4):
    a, c, a2, c2 = I_[i], I_[(i + 1) % 4], O_[i], O_[(i + 1) % 4]; g = h.face(a, c); g.rect(0, g.L, 4.22, 4.55, W2); h.quad([(*a, 4.55), (*c, 4.55), (*c2, 4.72), (*a2, 4.72)], (.33, .335, .34)); g = h.face(a2, c2); g.rect(0, g.L, 4.72, 5.0, (.17, .175, .18)); g.rect(0, g.L, 4.70, 4.77, OKR, .015)
for x, d in ((1.6, .9), (7.4, 8.3)):
    R = [q(x + a_, d + e_) for a_, e_ in ((-.78, -.7), (.78, -.7), (.78, .7), (-.78, .7))]; h.block(R, 0, 4.25, WX, WX); h.block(R, 4.98, 6.1, WX, WX)
    for i in range(4):
        g = h.face(R[i], R[(i + 1) % 4]); g.label(g.L / 2, 5.52, 1.15, .72, .03, 'OK', '#bb1c26'); [g.rect(0, g.L, z, z + .015, (.45, .455, .45), .012) for z in (1.1, 2.2, 3.3)]; g.rect(.2, g.L - .2, 1.15, 2.55, (.12, .12, .125), .02); g.rect(.28, g.L - .28, 1.23, 2.47, OKR, .035); g.label(g.L / 2, 2.15, .8, .24, .05, 'Betal med', '#ffffff'); g.label(g.L / 2, 1.85, .8, .26, .05, 'OK-appen', '#ffffff')
[post(h, q(*u), .09, 0, 4.25, ZN) for u in ((1.6, 9.4), (7.6, 1.3), (7.6, 13.4))]
for x in (1.6, 7.5):
    h.block([q(x + a_, d_) for a_, d_ in ((-.65, -.1), (.65, -.1), (.65, 12.2), (-.65, 12.2))], 0, .13, (.40, .39, .37), (.40, .39, .37))
    for d in (4.4, 11.4) if x < 3 else (3.0, 5.6, 11.2):
        R = [q(x + a_, d + e_) for a_, e_ in ((-.26, -.62), (.26, -.62), (.26, .62), (-.26, .62))]; h.block(R, .13, 1.5, (.17, .175, .18), (.17, .175, .18)); h.block(R, 1.5, 2.0, WX, WX)
        for i in (1, 3): g = h.face(R[i], R[(i + 1) % 4]); g.rect(.12, g.L - .12, 1.55, 1.93, (.02, .022, .026), .02); g.rect(.3, g.L - .3, 1.62, 1.86, (.42, .05, .05), .03); [g.box(.12 + j * .28, .2 + j * .28, .7, 1.25, BK, .1, 0) for j in range(4)]; [g.box(.14 + j * .28, .18 + j * .28, .2, 1.1, (.03, .03, .032), .14, .1) for j in range(4)]
R = [q(3.7 + a_, .0 + e_) for a_, e_ in ((0, 0), (.3, 0), (.3, .35), (0, .35))]; h.block(R, 0, 1.7, WX, WX) if 0 else None
h.parts = [Polygon([q(x + a_, d_) for a_, d_ in ((-.6, 0), (.6, 0), (.6, 12), (-.6, 12))]) for x in (1.6, 7.5)]; slut(h)

h = ny('OK, prisskiltet, Østerbrogade'); c0 = (1567.2, -882.0); u = (.16, .987); R = [(c0[0] + a_ * u[1] + b_ * u[0], c0[1] - a_ * u[0] + b_ * u[1]) for a_, b_ in ((-.2, -.9), (.2, -.9), (.2, .9), (-.2, .9))]; h.block(R, 0, 6.6, WX, WX)
for i in (1, 3):
    g = h.face(R[i], R[(i + 1) % 4]); m = g.L / 2; g.rect(.08, g.L - .08, 5.55, 6.5, (.55, .56, .57), .02); g.label(m, 6.02, 1.4, .8, .035, 'OK', '#c01b25'); g.rect(.08, g.L - .08, 4.65, 5.48, (.30, .31, .32), .02); g.label(m, 5.06, 1.35, .62, .035, 'Plus', '#d23038'); g.rect(.08, g.L - .08, 3.95, 4.58, (.45, .52, .60), .02); g.label(m, 4.26, 1.2, .42, .035, 'VASK', '#1f4d8c')
    g.rect(.08, g.L - .08, 2.35, 3.88, (.012, .012, .014), .02); g.label(m + .1, 3.5, 1.25, .5, .035, '13.79', '#f4f4f4'); g.label(m + .1, 2.86, 1.25, .5, .035, '12.89', '#f4f4f4'); g.rect(.08, g.L - .08, 1.05, 2.33, (.33, .018, .024), .02); g.label(m, 2.1, 1.3, .24, .035, 'Betal nemt', '#ffffff'); g.label(m, 1.83, 1.45, .24, .035, 'med OK-appen', '#ffffff'); g.rect(m - .25, m + .15, 1.12, 1.65, (.62, .62, .63), .035)
post(h, (1568.0, -880.4), .11, 0, 7.4, (.38, .44, .48)); h.parts = [Polygon(R), Point((1568.0, -880.4)).buffer(.2)]; slut(h)
def banner(n, a, c, z0, z1, col, T, stolper=ZN):
    h = ny(n); [post(h, p, .045, 0, z1 + .15, stolper, 6) for p in (a, c)]
    for g in (h.face(a, c), h.face(c, a)): g.rect(.12, g.L - .12, z0, z1, col); [g.label(x * g.L, z, w * g.L, hh, .02, t, fg) for x, z, w, hh, t, fg in T]
    h.parts = [LineString([a, c]).buffer(.08)]; slut(h)
banner('OK, banneret om bilvask', (1567.0, -878.6), (1571.8, -879.4), .55, 2.6, (.50, .13, .20), [(.5, 2.22, .85, .34, 'EKSTRA BILLIG VASK', '#f6e6ea'), (.5, 1.85, .85, .22, 'MANDAG, TIRSDAG OG ONSDAG', '#f6e6ea'), (.5, 1.15, .4, .8, '59,-', '#f6e6ea')])
banner('OK, banneret mod vest', (1544.6, -877.6), (1549.0, -878.4), .5, 2.5, (.55, .33, .30), [(.42, 2.15, .7, .28, 'Morgenmad, når', '#b01c28'), (.42, 1.85, .7, .28, 'du er på farten', '#b01c28'), (.55, 1.2, .25, .5, '45,-', '#b01c28')])
h = ny('OK, lygter og stativer'); PP = []
for p in ((1556.2, -879.2), (1564.6, -879.4)):                                               # mushroom lamps
    post(h, p, .07, 0, 2.6, ZN); post(h, p, .16, 2.6, 2.95, (.60, .60, .56), 10); post(h, p, .42, 2.95, 3.02, ZN, 12); post(h, p, .2, 3.02, 3.1, ZN, 10); PP.append(Point(p).buffer(.12))
for a, c, z, T in (((1549.6, -879.6), (1551.6, -879.9), 2.3, 'Kaffe til turen'), ((1574.4, -883.9), (1575.8, -884.1), 1.55, '')):      # poster stands
    for g in (h.face(a, c), h.face(c, a)): g.box(0, g.L, .45, z, ZN, .04, -.04); g.rect(.1, g.L - .1, .55, z - .1, (.24, .22, .22) if T else (.45, .47, .47), .05); g.label(g.L / 2, 1.8, g.L * .7, .24, .06, T, '#f0ece4') if T else None
    [post(h, p, .05, 0, z, ZN, 6) for p in (a, c)]; PP.append(LineString([a, c]).buffer(.12))
for p in ((1543.0, -877.9), (1541.9, -877.6), (1553.6, -879.9)): post(h, p, .06, 0, 1.0, BK, 6); PP.append(Point(p).buffer(.08))
h.parts = PP; slut(h)

# ================= car park: signs, lamps, trolley shelter, bays
def R_skilt(n, p, u, w, z0, z1):                                                              # blue sign on a grey pillar, u = direction of the board
    h = ny(n); f_ = lambda a_, b_: (p[0] + u[0] * a_ - u[1] * b_, p[1] + u[1] * a_ + u[0] * b_); h.block([f_(-.42, -.14), f_(.42, -.14), f_(.42, .14), f_(-.42, .14)], 0, z1 + .15, (.13, .15, .16), (.13, .15, .16)); z = z0 + .62
    for a_, b_, c in ((z0, z0 + .52, NAV), (z, z1, NAV)): h.block([f_(-w / 2, -.2), f_(w / 2, -.2), f_(w / 2, .2), f_(-w / 2, .2)], a_, b_, c, (.20, .21, .22))
    for g in (h.face(f_(-w / 2, -.2), f_(w / 2, -.2)), h.face(f_(w / 2, .2), f_(-w / 2, .2))): g.label(w / 2, z0 + .26, w * .86, .4, .02, 'ÅBEN 7-21', '#eef0f8'); H_ = z1 - z; g.label(w / 2, z + H_ / 2, H_ * .72, H_ * .86, .02, 'R', '#b3303c'); g.label(w / 2, z + H_ / 2, H_ * .66, H_ * .78, .035, 'R', '#eef0f8')
    h.parts = [Polygon([f_(-.42, -.14), f_(.42, -.14), f_(.42, .14), f_(-.42, .14)])]; slut(h)
R_skilt('Rema 1000, skiltet ved Østerbrogade', (1518.0, -874.1), (.08, .997), 2.25, 2.7, 6.0); R_skilt('Rema 1000, skiltet ved Vesterskovvej', (1614.4, -860.2), (.80, -.60), 2.25, 2.7, 6.0)
for i, (p, z, t) in enumerate((((1498.5, -872.6), 8.0, (0, -1)), ((1535.6, -878.8), 7.6, (0, -1)), ((1573.6, -884.6), 7.6, (0, -1)), ((1610.6, -889.5), 8.0, (0, -1)), ((1527.6, -851.0), 5.6, (1, 0)), ((1524.5, -830.0), 5.6, (1, 0)), ((1514.5, -812.6), 5.6, (0, -1)), ((1581.5, -864.0), 5.8, (1, 0)), ((1595.4, -839.0), 5.8, (1, 0)), ((1607.4, -826.0), 5.8, (-1, 0)), ((1607.6, -848.0), 5.8, (-1, 0)), ((1607.8, -870.0), 5.8, (-1, 0)))):
    h = ny('Østerbrogade ved Rema 1000, lampe %d' % (i + 1)); c = (.35, .37, .38); post(h, p, .08, 0, 1.2, c); post(h, p, .055, 1.2, z, c); e = (p[0] + t[0] * .75, p[1] + t[1] * .75); g = h.face(p, e) if t[0] >= 0 and t[1] == 0 else h.face(p, e); g.box(0, g.L, z - .07, z + .03, (.17, .18, .185), .13, -.13); h.lid([g.p(.15, 0, .1)[:2], g.p(.15, 0, -.1)[:2], g.p(.7, 0, -.1)[:2], g.p(.7, 0, .1)[:2]][::-1], z - .08, (.75, .74, .68), True); h.parts = [Point(p).buffer(.12)]; slut(h)
h = ny('Rema 1000, vognskuret'); q = Q((1593.9, -865.0), (1596.3, -865.0)); GS = (.52, .53, .53); R = [q(0, 0), q(2.4, 0), q(2.4, 4.6), q(0, 4.6)]; [post(h, p, .06, 0, 2.3, GS, 6) for p in R]; h.block([q(-.15, -.15), q(2.55, -.15), q(2.55, 4.75), q(-.15, 4.75)], 2.3, 2.42, GS, (.45, .46, .46)); h.quad([(*p, 2.29) for p in R[::-1]], (.40, .41, .41))
for i in (1, 2, 3): g, g2 = h.face(R[i], R[(i + 1) % 4]), h.face(R[(i + 1) % 4], R[i]); [k.rect(0, k.L, .1, 1.15, (.43, .45, .46)) for k in (g, g2)]; [k.box(0, k.L, 1.1, 1.18, GS, .03, 0) for k in (g, g2)]
[h.block([q(.5 + j * .75, d), q(.95 + j * .75, d), q(.95 + j * .75, d + .55), q(.5 + j * .75, d + .55)], .5, .98, (.06, .08, .20), (.30, .31, .32)) for j in range(2) for d in (.8, 1.6, 2.4, 3.2)]; h.parts = [LineString([R[1], R[2], R[3], R[0]]).buffer(.1)]; slut(h)
h = ny('Rema 1000, parasoller og pullerter'); PP = []
for p in ((1583.8, -845.6), (1586.6, -845.9)): post(h, p, .045, 0, 3.3, (.05, .06, .09), 6); post(h, p, .17, 1.35, 2.2, (.020, .030, .085), 7); post(h, p, .13, 2.2, 2.9, (.022, .033, .092), 7); post(h, p, .06, 2.9, 3.35, (.022, .033, .092), 6); post(h, p, .3, 0, .1, (.30, .30, .29)); PP.append(Point(p).buffer(.2))
for i in range(3): p = (1585.6 + i * 2.2, -851.4); post(h, p, .07, 0, .95, ZN); PP.append(Point(p).buffer(.08))
h.parts = PP; slut(h); fliser_ = ny('Rema 1000, fliserne ved indgangen'); fliser_.lid([(1584.4, -852.0), (1592.0, -852.0), (1592.0, -849), (1588.9, -849), (1588.9, -819), (1584.4, -819)], .045, (.23, .125, .095), True); fliser_.parts = [Point((1586, -850)).buffer(.02)]; slut(fliser_); fliser_.parts = []
CARS = []; RB = random.Random(147); HV_ = (.60, .60, .59)
def baase(navn, a, b, n, d, side, fyldt=.7):                                        # n bays along a -> b, d metres deep to the given side
    h = ny(navn); L = math.dist(a, b); t = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); k = (-t[1] * side, t[0] * side); s = L / n
    CARS.extend((a[0] + t[0] * (i + .5) * s + k[0] * (d / 2 + RB.uniform(-.15, .2)), a[1] + t[1] * (i + .5) * s + k[1] * d / 2, math.atan2(*k) + (math.pi if RB.random() < .6 else 0), RB.randrange(1 << 16)) for i in range(n) if RB.random() < fyldt)
    for i in range(n + 1):
        p = (a[0] + t[0] * i * s, a[1] + t[1] * i * s); e = (p[0] + k[0] * d, p[1] + k[1] * d); w = .05; q4 = [(p[0] - t[0] * w, p[1] - t[1] * w, .035), (p[0] + t[0] * w, p[1] + t[1] * w, .035), (e[0] + t[0] * w, e[1] + t[1] * w, .035), (e[0] - t[0] * w, e[1] - t[1] * w, .035)]
        h.slope(q4 if Polygon([v[:2] for v in q4]).exterior.is_ccw else q4[::-1], HV_)
    h.parts = [Point(a).buffer(.02)]; slut(h); h.parts = []
for navn, *v in (('ved indgangen', (1589.3, -821.0), (1589.3, -848.5), 11, 4.7, 1, .8), ('i midten, nord', (1575.8, -865.6), (1593.3, -865.6), 7, 4.6, 1, .8), ('i midten, syd', (1575.8, -865.6), (1593.3, -865.6), 7, 4.6, -1, .75), ('mod Vesterskovvej', (1606.4, -816.5), (1606.4, -876.5), 24, 4.7, -1, .45), ('mod Østerbrogade', (1587.6, -884.6), (1602.6, -884.9), 6, 4.6, 1, .4),
    ('bag hallen', (1538.3, -823.0), (1538.3, -845.5), 9, 4.6, -1, .35), ('ved bilvasken', (1547.5, -846.0), (1547.5, -856.0), 4, 4.6, -1, .7)): baase('Rema 1000, p-båse ' + navn, *v)
EGNE = Polygon([(1530, -808), (1618, -808), (1618, -889), (1586, -889), (1530, -874)])        # only the cars above are parked here
hegn = (.34, .29, .22)
def plankevaerk(n, C, z, c, br=.14):
    h = ny(n)
    for a, e in zip(C, C[1:]):
        for g in (h.face(a, e), h.face(e, a)): g.rect(0, g.L, .05, z, tuple(v * .55 for v in c)); [g.rect(i * br, (i + 1) * br - .02, .05, z + .03 * (i % 2), tuple(v * (.88, 1.05, .96, 1.12)[i * 7 % 4] for v in c), .02) for i in range(int(g.L / br))]
    h.parts = [LineString(C).buffer(.08)]; slut(h)
plankevaerk('Rema 1000, plankeværket mod nord', [(1513.0, -810.8), (1561.0, -811.2), (1608.0, -811.8)], 2.3, hegn, .32)
h = ny('Østerbrogade, stenen ved Rema 1000'); p = X(1588.4, 8.6); RS = random.Random(5); KR = [[(p[0] + r_ * (1 + .14 * math.sin(2.1 * j + 1)) * math.cos(j * math.pi / 7), p[1] + .72 * r_ * (1 + .14 * math.sin(2.1 * j + 1)) * math.sin(j * math.pi / 7), z) for j in range(14)] for r_, z in ((.60, 0), (.68, .18), (.62, .38), (.45, .55), (.20, .64), (.01, .66))]
for i, (g, d) in enumerate(zip(KR, KR[1:])):                                                    # a boulder with yellow-green lichen
    for j in range(14): k = RS.uniform(.85, 1.15); c = (.22, .21, .185) if RS.random() < (.85, .6, .35, .25, .2)[i] else (.17, .22, .075); h.quad([g[j], g[(j + 1) % 14], d[(j + 1) % 14], d[j]], tuple(v * k for v in c))
h.parts = [Point(p).buffer(.55)]; slut(h)
def skilt(n, p, u, w, z0, z1, c, T, kant=None):                                               # plate on a post; u = direction of the plate
    h = ny(n); post(h, p, .035, 0, z1, ZN, 6); a, e = (p[0] - u[0] * w / 2, p[1] - u[1] * w / 2), (p[0] + u[0] * w / 2, p[1] + u[1] * w / 2)
    for g in (h.face(a, e), h.face(e, a)): g.rect(-.04, g.L + .04, z0 - .04, z1 + .04, kant or c, .045); g.rect(0, g.L, z0, z1, c, .055); [g.label(g.L / 2, z, wt, hh, .07, t, fg) for z, wt, hh, t, fg in T]
    h.parts = [Point(p).buffer(.08)]; slut(h); return h
h = skilt('Bytavle, Nykøbing F', X(1599.2, 8.2), (.985, -.17), 1.6, 1.9, 2.75, (.58, .59, .58), [(2.32, 1.3, .3, 'Nykøbing F', '#202124')], (.30, .31, .32)); g = h.face(X(1598.4, 8.2), X(1600.0, 8.2)); g.poly([(.05, 1.95), (.17, 1.92), (g.L - .05, 2.68), (g.L - .17, 2.72)], (.50, .03, .03), .08)
for x, s_ in ((1534.0, 1), (1576.6, 1)): skilt('30-zone ved %d' % x, X(x, 8.9), (.985, -.17), .62, 1.15, 1.85, (.62, .63, .62), [(1.55, .42, .36, '30', '#3a3c3e'), (1.25, .4, .14, 'Zone', '#3a3c3e')], (.35, .36, .37))
h = ny('Østerbrogade nr. 143, standsning forbudt'); PP = []
for x in (1507.5, 1571.6):
    p = X(x, 7.4); post(h, p, .035, 0, 2.6, ZN, 6); e = X(x + .4, 7.4); PP.append(Point(p).buffer(.08))
    for g in (h.face((2 * p[0] - e[0], 2 * p[1] - e[1]), e), h.face(e, (2 * p[0] - e[0], 2 * p[1] - e[1]))): m = g.L / 2; K = lambda r_: [(m + r_ * math.cos(j * math.pi / 8), 2.4 + r_ * math.sin(j * math.pi / 8)) for j in range(16)]; g.poly(K(.3), (.46, .03, .03), .045); g.poly(K(.23), (.03, .09, .34), .055); g.poly([(m - .19, 2.56), (m - .14, 2.6), (m + .19, 2.24), (m + .14, 2.2)], (.46, .03, .03), .065)
h.parts = PP; slut(h)
def gittermast(n, p, d, z=9.6):                                                              # tall green lattice mast with a lamp arm
    h = ny(n); s = .24; c = [(p[0] - s, p[1] - s), (p[0] + s, p[1] - s), (p[0] + s, p[1] + s), (p[0] - s, p[1] + s)]; [post(h, v, .04, 0, z, GRN, 5) for v in c]; m = int(z / .55)
    for i in range(4):
        for g in (h.face(c[i], c[(i + 1) % 4]), h.face(c[(i + 1) % 4], c[i])):
            for j in range(m): a_, e_ = (0, g.L) if j % 2 else (g.L, 0); z0 = .1 + j * .55; g.poly([(a_, z0), (e_, z0 + .55), (e_, z0 + .62), (a_, z0 + .07)][::1 if a_ < e_ else -1], GRN, .02)
    e = (p[0] + d[0] * 4.2, p[1] + d[1] * 4.2)
    for g in (h.face(p, e), h.face(e, p)): r_ = g.a == p; g.poly([(0, z - .1), (g.L, z + .75), (g.L, z + .83), (0, z)] if g.p(0, 0)[:2] == tuple(p) or math.dist(g.p(0, 0)[:2], p) < .1 else [(0, z + .75), (g.L, z - .1), (g.L, z), (0, z + .83)], GRN)
    for v in (e, (p[0] - d[0] * .5, p[1] - d[1] * .5)): g = h.face((v[0] - d[0] * .4, v[1] - d[1] * .4), (v[0] + d[0] * .4, v[1] + d[1] * .4)); g.box(0, g.L, z + (.75 if v is e else .1), z + (.95 if v is e else .3), (.40, .43, .42), .16, -.16)
    h.parts = [Point(p).buffer(.4)]; slut(h)
gittermast('Gedser Landevej, gittermast syd', (1634.0, -914.2), (.98, .2)); gittermast('Vesterskovvej, gittermast nord', (1627.4, -888.6), (.95, -.3))

# ================= south side: the houses on Godthaabsvej, seen across their gardens
GH, LG, TH = (.036, .062, .022), (.065, .105, .026), (.055, .075, .024); SL, SRT_ = (.080, .092, .098), (.022, .020, .019); HB = (.42, .43, .43)
CR = (.52, .47, .385); h, q, L, F = hus('Godthåbsvej 1', (1513.6, -895.4), (1499.4, -893.0), 10.0, 2.75, CR); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.0, 2.75, 3.0, SL, 's', CR, .5, (.55, .55, .54)); f.box(-.4, L + .4, 2.42, 2.6, (.55, .55, .54), .5, .42)
f.window(2.2, 1.75, 2.35, 1.1, 1, 1, W, .07); f.rect(4.9, 7.8, .05, 2.4, (.11, .10, .095), .02); f.rect(5.2, 6.2, .1, 2.25, W, .05); f.rect(5.35, 6.05, 1.1, 2.1, GLASS, .07); f.rect(6.5, 7.6, .8, 2.2, W, .05); f.rect(6.6, 7.5, .9, 2.1, GLASS, .07); [f.window(x, 1.0, 2.2, 1.6, 2, 1, W, .08) for x in (10.2, 12.6)]
l.window(3.4, 3.4, 4.0, 1.7, 2, 1, (.12, .11, .10), .07); [l.window(x, 1.0, 2.2, w, 2, 1, W, .08) for x, w in ((2.6, 1.4), (7.4, 1.8))]; [b.window(x, .9, 2.2, 1.8, 2, 1, W, .08) for x in (2.5, 6.5, 11)]; r.window(5, 1.0, 2.2, 1.5, 2, 1, W); ror(h, q(8.6, 4.6), .16, 5.2, 6.1, SRT_); sokkel(F, .2, (.30, .30, .29)); slut(h)
h = ny('Godthåbsvej 1, carporten'); q = Q((1522.4, -894.3), (1513.9, -892.9)); GB = (.21, .25, .275); h.block([q(-.2, -.3), q(8.7, -.3), q(8.7, 7.2), q(-.2, 7.2)], 2.3, 2.5, (.10, .105, .11), (.10, .105, .11)); [post(h, q(x, 0), .07, 0, 2.3, (.12, .19, .27), 6) for x in (.1, 3.0, 5.7, 8.4)]; FB = mur(h, q, 3.2, 8.4, 3.8, 7.0, 0, 2.3, GB); [linjer(g, 0, g.L, .05, 2.25, .18, (.12, .145, .16), .015, .025) for g in FB]; g = h.face(q(0, 3.8), q(3.2, 3.8)); g.rect(0, g.L, 0, 2.3, GB) or linjer(g, 0, g.L, .05, 2.25, .18, (.12, .145, .16), .015, .025)
h.parts = h.parts + [LineString([q(0, 3.8), q(3.2, 3.8)]).buffer(.1)]; slut(h); h = ny('Godthåbsvej 1, spanden'); R = [X(1520.8, -9.6), X(1521.5, -9.6), X(1521.5, -10.3), X(1520.8, -10.3)]; h.block(R[::-1], .05, 1.1, (.050, .032, .028), (.06, .04, .035)); h.parts = [Polygon(R)]; slut(h)
def fladtgavl(n, A, Z, D, e, rs, vaeg, gavl, tag, kant, ov=.45, axis='d'):
    h, q, L, F = hus(n, A, Z, D, e, vaeg); E = sadel(h, q, 0, L, 0, D, e, rs, tag, axis, gavl, ov, kant)
    for g in E: [g.rect(x, x + .03, e + .02, e + rs * (1 - abs(1 - 2 * x / g.L)) - .22, tuple(v * .5 for v in gavl), .02) for x in [i * .2 for i in range(2, int(g.L / .2) - 1)] if rs * (1 - abs(1 - 2 * x / g.L)) > .3]
    return h, q, L, F, E
YB, BRB, HVI = B(.40, .285, .125), (.060, .036, .026), (.60, .60, .585)
h, q, L, F, E = fladtgavl('Godthåbsvej 3, vest', (1545.6, -903.9), (1535.6, -902.3), 14.8, 2.35, 1.95, HVI, BRB, (.060, .056, .054), (.050, .042, .038)); f, r, b, l = F; f.window(2.6, 1.0, 2.15, 1.5, 2, 1, (.10, .06, .045), .08); f.rect(5.6, 7.2, .1, 2.2, (.10, .06, .045), .03); f.rect(5.75, 7.05, .2, 2.1, GLASS, .05); f.window(8.6, .9, 2.15, 1.1, 1, 1, (.10, .06, .045), .08); [g.window(x, .9, 2.1, 1.5, 2, 1, W) for g in (l, r) for x in (3, 8, 12)]; bagside(b, .9, 2.1); slut(h)
h = ny('Godthåbsvej 3, mellembygningen'); q = Q((1552.4, -905.6), (1545.6, -904.4)); F = mur(h, q, 0, 6.9, .5, 9.0, 0, 2.3, HVI); fladt(h, F, 2.35, (.10, .10, .105), DG); F[0].rect(1.0, 1.95, .05, 2.1, W, .03); F[0].rect(4.6, 5.5, .05, 2.1, (.50, .51, .50), .03); slut(h)
h, q, L, F = hus('Godthåbsvej 3, øst', (1568.5, -907.5), (1552.4, -905.1), 9.6, 2.35, YB); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.6, 2.35, 2.25, (.115, .085, .055), 's', YB, .45, (.36, .30, .19)); f.rect(1.0, L - 1.0, 1.55, 2.25, (.30, .29, .26), .02); [f.window(x, 1.6, 2.2, 1.35, 2, 1, W, .06) for x in (1.9, 3.7, 7.4, 9.4, 11.6, 13.8)]; f.rect(5.2, 6.1, .05, 2.15, W, .04); [g.window(x, .9, 2.1, 1.4, 2, 1, W) for g in (l, r) for x in (2.6, 6.6)]; bagside(b, .9, 2.1); slut(h)
h = ny('Godthåbsvej 3, drivhuset'); q = Q((1555.6, -902.4), (1551.2, -901.8)); GG = (.42, .47, .47); F = mur(h, q, 0, 4.4, 0, 2.2, 0, 1.5, GG); sadel(h, q, 0, 4.4, 0, 2.2, 1.5, .8, (.46, .51, .51), 's', GG, .03); [linjer(g, 0, g.L, 0, 1.5, .6, (.62, .63, .62), .02, .05) for g in F]; slut(h)
h, q, L, F, E = fladtgavl('Godthåbsvej 5', (1590.5, -910.5), (1581.3, -909.0), 15.6, 2.9, 4.95, B(.42, .150, .075), SRT_, (.062, .066, .062), (.50, .51, .52), .55); f, r, b, l = F
for x in (3.25, 5.65): E[0].rect(x - .62, x + .62, 4.05, 5.35, (.10, .10, .10), .035); E[0].rect(x - .54, x + .54, 4.13, 5.27, (.34, .37, .41), .05)
[f.window(x, 1.0, 2.2, 1.5, 2, 1, (.05, .05, .052), .08) for x in (2.2, 6.8)]; [g.window(x, 1.4, 2.4, 1.6, 2, 1, (.05, .05, .052), .08) for g in (l, r) for x in (2.8, 6.4, 11.5)]; bagside(b, 1.0, 2.2); f.box(0, L, 2.78, 2.92, SRT_, .06, 0); k_ = 4.95 / 4.65
for d in (5.2, 9.8): h.slope([(*q(1.6 - .0, d), 2.9 + k_ * 1.6 + .1), (*q(2.7, d), 2.9 + k_ * 2.7 + .1), (*q(2.7, d + .8), 2.9 + k_ * 2.7 + .1), (*q(1.6, d + .8), 2.9 + k_ * 1.6 + .1)][::-1], (.36, .39, .42))
slut(h)
h = ny('Godthåbsvej 5-7, garagerne'); q = Q((1600.8, -913.4), (1591.8, -911.9)); BR7 = B(.40, .140, .070); F = mur(h, q, 0, 9.1, .6, 7.0, 0, 2.35, BR7); fladt(h, F, 2.42, (.36, .37, .37), DG); F[0].rect(.6, 3.2, .05, 2.05, (.080, .095, .10), .03); [F[0].rect(.6, 3.2, .4 + i * .42, .42 + i * .42, (.05, .06, .065), .04) for i in range(4)]; F[0].rect(6.6, 7.6, .05, 2.1, (.12, .075, .05), .03); slut(h)
GV = (.155, .175, .150); h, q, L, F, E = fladtgavl('Godthåbsvej 7', (1616.2, -915.6), (1601.0, -913.4), 10.6, 3.0, 4.6, BR7, GV, (.070, .066, .062), (.24, .235, .22), .45, 's'); f, r, b, l = F
[f.window(x, 1.45, 2.6, 1.25, 2, 1, (.07, .065, .06), .08) for x in (3.0, 6.9, 11.4)]; ror(h, q(6.0, 4.9), .13, 7.1, 8.9, SRT_); bagside(b, 1.0, 2.2); g = next(g for g in E if g.n[0] < 0); g.window(g.L / 2 + 1.4, 3.9, 5.0, 1.1, 1, 1, W, .07)
g = l; BT = (.17, .060, .035); g.poly([(1.2, 3.05), (9.4, 3.05), (6.1, 6.35), (4.5, 6.35)], (.045, .035, .030), .04); g.window(5.3, 3.3, 5.2, 2.2, 3, 1, (.16, .07, .05), .08, .06); [g.box(1.0, 9.6, z, z + .17, BT, 1.05, .98) for z in (3.05, 3.3, 3.55, 3.8)]; g.box(.9, 9.7, 2.85, 3.02, (.12, .05, .035), 1.05, 0); [g.box(x - .07, x + .07, 0, 4.05, BT, 1.0, .86) for x in (1.05, 5.3, 9.55)]
[g.rect(x - w / 2, x + w / 2, .1, 2.35, (.42, .43, .42), .03) or g.rect(x - w / 2 + .09, x + w / 2 - .09, .2, 2.26, GLASS, .05) for x, w in ((1.8, 1.5), (6.6, 1.6), (8.6, 1.4))]; h.slope([(*q(-.5, -.45), 3.05 - .9 * .45), (*q(-1.6, -.45), 3.05 - .9 * .45), (*q(-1.6, 5.3), 7.63), (*q(-.5, 5.3), 7.63)][::-1], (.070, .066, .062)); h.slope([(*q(-.5, 11.05), 3.05 - .9 * .45), (*q(-1.6, 11.05), 3.05 - .9 * .45), (*q(-1.6, 5.3), 7.63), (*q(-.5, 5.3), 7.63)], (.070, .066, .062))
g = h.face(q(-1.6, 10.6), q(-1.6, 0)); [g.poly(Z_, (.24, .235, .22), .03) for Z_ in ([(-.45, 2.4), (5.3, 7.35), (5.3, 7.68), (-.45, 2.7)], [(5.3, 7.35), (11.05, 2.4), (11.05, 2.7), (5.3, 7.68)])]; slut(h)

# hedges, fences and trees along the south side
hx('Godthåbsvej 1, hækken', 1488.6, 1506.2, -10.4, 1.2, 1.95, GH, 401); hk('Godthåbsvej 1, hjørnehækken', X(1488.4, -10.7), (1487.2, -899.0), 1.2, 1.9, GH, 402); hk('Grønlandsvej, hækken ved Godthåbsvej 1', (1487.2, -899.4), (1487.2, -911.0), 1.4, 2.1, GH, 403)
fence('Godthåbsvej 1, stakittet', [X(1507.9, -12.0), X(1508.0, -10.6), X(1515.7, -10.1)], .85, HVI, .16, .09); naal('Godthåbsvej 1, grantræet', X(1503.6, -13.4), 9.6, 3.6, (.026, .046, .026), 404, .85); busk('Godthåbsvej 1, kuglebusken', X(1509.6, -12.6), X(1510.0, -12.6), 2.1, 1.9, GH, 405); [busk('Godthåbsvej 1, bed %d' % i, X(x, -11.5), X(x + 1.0, -11.5), 1.0, .85, c, 406 + i) for i, (x, c) in enumerate(((1511.6, (.12, .055, .045)), (1513.4, (.075, .10, .03))))]
h = ny('Godthåbsvej 1, postkassen'); p = X(1511.6, -8.4); post(h, p, .03, 0, .95, BK, 6); R = [(p[0] - .24, p[1] - .15), (p[0] + .24, p[1] - .15), (p[0] + .24, p[1] + .15), (p[0] - .24, p[1] + .15)]; h.block(R, .85, 1.25, (.42, .43, .42), (.5, .5, .49)); h.parts = [Point(p).buffer(.15)]; slut(h)
busk('Godthåbsvej 3, den store busk', X(1523.3, -9.7), X(1525.4, -9.7), 2.4, 3.0, (.060, .100, .028), 410); FG = (.115, .130, .075)
brede('Godthåbsvej 3, det grønne hegn', [X(1526.0, -9.5), X(1539.6, -9.0)], 1.65, FG, (.060, .068, .042)); h = ny('Godthåbsvej 3, skuret'); q = Q(X(1529.6, -12.6), X(1526.6, -12.6)); F = mur(h, q, 0, 3.0, 0, 3.4, 0, 1.9, (.055, .058, .062)); sadel(h, q, 0, 3.0, 0, 3.4, 1.9, 1.1, SL, 'd', (.055, .058, .062), .2); slut(h)
rail('Godthåbsvej 3, espalieret', [X(1539.8, -8.2), X(1546.0, -8.2)], .95, (.20, .20, .13), 4, 2.05, .035); [busk('Godthåbsvej 3, tuja %d' % i, X(1540.2 + i * .72, -9.2), X(1540.35 + i * .72, -9.2), .72, 1.55, TH, 411 + i) for i in range(8)]; busk('Godthåbsvej 3, buksbommen', X(1546.8, -9.6), X(1547.2, -9.6), 1.3, 1.25, GH, 420)
h = ny('Godthåbsvej 3, spandene'); [h.block([X(x, -9.0), X(x, -9.65), X(x + .6, -9.65), X(x + .6, -9.0)], .05, 1.05, (.028, .030, .031), (.04, .042, .044)) for x in (1544.4, 1545.2)]; h.parts = [LineString([X(1544.7, -9.3), X(1545.5, -9.3)]).buffer(.3)]; slut(h)
plankevaerk('Godthåbsvej 3, plankeværket', [X(1548.2, -11.6), X(1548.2, -9.8), X(1561.0, -9.2), X(1574.4, -8.4), X(1574.6, -14.0)], 1.8, (.30, .285, .245)); busk('Godthåbsvej 5, den store busk', X(1574.8, -9.3), X(1578.6, -9.3), 3.0, 3.6, (.055, .080, .032), 421); busk('Godthåbsvej 5, busken ved gavlen', X(1577.4, -12.5), X(1578.4, -12.5), 3.0, 3.2, (.060, .085, .034), 422)
STN = (.24, .21, .185)
def stenkant(n, x0, x1, d): h = ny(n); m = max(1, round((x1 - x0) / 8)); [bar(h, X(x0 + (x1 - x0) * i / m, d), X(x0 + (x1 - x0) * (i + 1) / m, d), .25, .32, STN, (.28, .25, .22)) for i in range(m)]; h.parts = [LineString([X(x0, d), X(x1, d)]).buffer(.13)]; slut(h)
hx('Godthåbsvej 5, hækken', 1576.6, 1592.0, -8.9, 1.2, 1.45, LG, 423); stenkant('Godthåbsvej 5, stenkanten', 1576.6, 1592.0, -8.1); hx('Godthåbsvej 5, lille hæk', 1593.3, 1596.8, -8.9, 1.2, 1.4, LG, 424); stenkant('Godthåbsvej 5, lille stenkant', 1593.3, 1596.8, -8.1)
h = ny('Godthåbsvej 7, murpillerne'); [h.block([X(x, -8.0), X(x, -8.5), X(x + .5, -8.5), X(x + .5, -8.0)], 0, 1.15, BR7, (.30, .29, .27)) for x in (1596.9, 1599.8)]; h.parts = [Point(X(x + .25, -8.25)).buffer(.3) for x in (1596.9, 1599.8)]; slut(h)
hx('Godthåbsvej 7, hækken', 1600.8, 1622.6, -10.0, 1.3, 1.75, GH, 425); stenkant('Godthåbsvej 7, stenkanten', 1600.6, 1622.4, -9.1); hk('Godthåbsvej 7, hjørnehækken', X(1622.9, -10.2), (1629.6, -917.2), 1.3, 1.75, GH, 426); hk('Gedser Landevej, hækken ved Godthåbsvej 7', (1629.9, -917.6), (1637.0, -948.0), 1.3, 1.65, GH, 427)
naal('Godthåbsvej 7, thujaen', X(1604.6, -12.9), 10.8, 4.6, (.032, .054, .024), 428, .62); busk('Godthåbsvej 7, blodbusken', (1620.0, -921.6), (1621.6, -921.9), 2.8, 2.5, (.075, .020, .028), 429); busk('Godthåbsvej 7, rund busk', X(1618.6, -13.4), X(1619.0, -13.4), 1.9, 1.7, GH, 430)
[busk('Godthåbsvej 7, busk %d' % i, (x, y), (x + 1.4, y - .2), 2.4, z, c, 431 + i) for i, (x, y, z, c) in enumerate(((1622.0, -932.0, 2.2, LG), (1629.0, -938.0, 2.8, GH), (1626.0, -926.0, 1.6, (.09, .10, .03))))]
# plot no. 143 and the bushes along Peter Freuchensvej
[busk('Peter Freuchensvej, krat %d' % i, a, c, w, z, col, 440 + i) for i, (a, c, w, z, col) in enumerate((((1490.8, -822.6), (1491.0, -826.0), 3.0, 2.6, (.105, .105, .030)), ((1491.2, -826.0), (1491.4, -833.0), 2.8, 1.5, (.100, .110, .034)), ((1491.6, -834.0), (1491.8, -840.5), 2.4, .9, (.115, .110, .040)), ((1514.0, -838.0), (1518.0, -838.4), 3.2, .6, (.095, .095, .038))))]
O4.HOUSES += S3[k0:]; del S3[k0:]

# thin slabs where the coarse ground picture would draw the wrong thing
KAN, GRS, ASF = (.30, .29, .275), (.085, .125, .040), (.145, .147, .150)
def plade(n, Z_, z, c): h = ny(n); h.lid(Z_, z, c, True); h.parts = [Point(Z_[0]).buffer(.02)]; slut(h); h.parts = []
plade('Godthåbsvej 1, indkørslen', [X(1515.8, -14), X(1522.0, -14), X(1522.0, -5.3), X(1515.8, -5.3)], .035, (.20, .20, .195)); plade('Godthåbsvej 1, havegangen', [X(1509.4, -12.6), X(1510.8, -12.6), X(1510.8, -5.3), X(1509.4, -5.3)], .04, (.33, .32, .30)); plade('Godthåbsvej 7, indkørslen', [X(1597.4, -16), X(1599.8, -16), X(1599.8, -5.3), X(1597.4, -5.3)], .035, (.20, .20, .195))
plade('Godthåbsvej 5-7, fortovskanten', [X(1576.6, -8.2), X(1589, -8.2), X(1600, -9.0), X(1611, -9.2), X(1622.6, -9.4), X(1622.6, -5.2), X(1611, -5.2), X(1600, -5.2), X(1589, -5.2), X(1576.6, -5.2)], .03, KAN)

HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (338938647, 614426980, 614426983, 614428020, 614427940, 614428344, 614428029, 614427646, 614430609, 614428340)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
ASP = (62, 62, 65); JORD = (104, 96, 68)
PAVED = [(Polygon([(1520, -876.5), (1523, -873.5), (1530, -862), (1530, -846), (1525, -834), (1520, -826), (1520, -816), (1545, -815), (1545, -812.5), (1606.5, -813.2), (1606.6, -880), (1604, -885.2), (1587, -885.2), (1586, -889), (1577, -888), (1574, -881.6), (1566, -878.6), (1541, -876.2), (1536, -878.4), (1533, -881), (1520, -879)]), ASP),
         (Polygon([(1487.6, -846), (1499.5, -846), (1516, -871.5), (1514, -873.0), (1487.6, -868.6)]), JORD), (Polygon([(1507, -831), (1517, -827.5), (1524, -838), (1527.5, -850), (1527.5, -861), (1523.5, -867.5), (1508, -843)]), JORD)]
LAWNS = [Polygon([X(1505, -9.8), X(1575, -8.2), X(1575, -6.6), X(1505, -6.6)]), Polygon([X(1524, -12), X(1575, -12), X(1575, -9), X(1524, -9)]), Polygon([(1607.6, -814), (1612, -814), (1619, -860), (1622, -886), (1608, -884)])]
NYTRAE = [(1497.6, -897.0, 1.25), (1493.4, -823.0, 1.0), (1613.6, -911.8, .75), (1620.6, -931.0, .9), (1634.0, -953.0, 1.0), (1602, -804, 1.1), (1590, -803, 1.0), (1576, -805, .9), (1546, -806, .8), (1533, -805, .85)]
