# Lille Kirkestraede from Frisegade to Klosterstraede, both sides, with the two corner houses at Klosterstraede.
# Reference only, no imagery included: Street View by Google, SEPTEMBER 2019 (the only pictures taken inside the lane; Jan said yes to them on 2026-12-31), the corner gables October 2025,
# the aerial picture on Google Maps and building outlines from OpenStreetMap. Guessed: all backs, the rear wings, the west half of the blue house no. 1 and the inside of the yards.
import math
from shapely.geometry import Polygon, LineString, Point
import gadehuse as G
import oesterbrogade4 as O4
from gedservej3 import *
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3)
N = 'Lille Kirkestræde '; NF, SF = 2.15, -2.1
def pt(s, n): return 39.0 + s * .9859 - n * .1676, -282.6 + s * .1676 + n * .9859              # s metres along the lane from the blue house towards Klosterstraede, n metres north of its middle
def nord(n, s0, s1, D, e, c, o=NF): return hus(N + n, pt(s0, o), pt(s1, o), D, e, c)
def syd(n, s0, s1, D, e, c, o=SF): return hus(N + n, pt(s1, o), pt(s0, o), D, e, c)
def kl(h, s0, s1, n0, n1, z0, z1, c, top=None): h.block([pt(s0, n0), pt(s1, n0), pt(s1, n1), pt(s0, n1)], z0, z1, c, top or c)
def tagsten(h, q, L, D, e, top, roof, c, ov=.06): sadel(h, q, 0, L, 0, D, e, top - e, roof, 's', c, ov)
def rende(f, e, c=(.24, .25, .26)): f.box(0, f.L, e - .1, e + .02, c, .22, .1); roer(f, .12, e - .1, c)                       # gutter and downpipe
def rm(f, a, b, z0, z1, nx, nz, fr, sb=None): x = (a + b) / 2; f.window(x, z0, z1, b - a, nx, nz, fr, .07, .05); baenk(f, x, z0, b - a, sb or (.58, .57, .54))
def om(f, a, b, z0, z1, c, k=.14, fod=0): f.rect(a - k, b + k, z0 - (0 if fod else k), z1 + k, c, .025); [f.rect(x0, x1, z1 - .1, z1 + k + .03, c, .035) for x0, x1 in ((a - k - .07, a - k + .02), (b + k - .02, b + k + .07))]      # flat surround with ears
def trin1(f, a, b, z=.18, c=(.33, .32, .30)): f.box(a - .1, b + .1, 0, z, c, .42, 0)
def tkv(h, f, x, w, e, slope, hh, nx, c, d=.8, nz=2, k=.32): z = e + slope * d; gkv(h, f, x, z, w, hh, k, hh / slope + .5, c, (.10, .105, .11), w - .3, z + .12, z + hh - .06, nx, nz, -d, W, side=tuple(v * .8 for v in c))
TG, ZN, GRA_ = (.45, .145, .055), (.33, .36, .38), (.36, .355, .34)

# ================= north side, from Frisegade
# ---- old brick wall with a pair of blue doors and an open port
YB = B(.52, .47, .36); BLD = (.17, .27, .40); h, q, L, F = nord('1, porten', -14.6, -8.6, 4.1, 3.6, YB); f, r, b, l = F; fladt(h, F, 3.6, (.36, .13, .06), FELT)
doer(f, 1.75, .05, 2.3, .62, BLD, .05, True); doer(f, 2.38, .05, 2.3, .62, BLD, .05); f.rect(1.38, 2.8, 2.32, 2.62, GRA_, .04); f.rect(3.55, 5.65, .02, 2.38, (.018, .018, .02), .03); f.rect(3.6, 4.55, .02, 2.36, BLD, .045); [f.rect(3.6 + i * .19, 3.62 + i * .19, .02, 2.36, (.10, .16, .25), .055) for i in range(1, 5)]; f.rect(3.2, 5.85, 2.4, 2.6, GRA_, .04); slut(h)
# ---- no. 1: blue
BL1, HVG = (.215, .345, .50), (.56, .55, .53); D = 7.2; e = 3.0; h, q, L, F = nord('1', -8.6, 0, D, e, BL1); f, r, b, l = F; X = lambda s: s + 8.6; tagsten(h, q, L, D, e, 6.4, TG, BL1)
[rm(f, X(a), X(a) + .95, 1.15, 2.42, 2, 3, W, W) for a in (-7.9, -5.7, -3.6)]; doer(f, X(-.89), .1, 2.42, .9, (.40, .42, .46), .05, True); f.box(X(-.32), X(-.06), 1.95, 2.15, (.30, .11, .045), .16, 0); nr(f, X(-.88), 2.72, '1', .2); trin1(f, X(-1.34), X(-.44), .1); [f.box(.1 + i * .5, .35 + i * .5, 2.82, 2.9, (.16, .17, .16), .08, 0) for i in range(17)]; rende(f, e)
tkv(h, f, X(-5.8), 1.15, e, .94, 1.2, 2, (.62, .62, .61)); lys(h, f, X(-.9), e, 3.4, D / 2, .45, .7, .5); lys(h, f, X(-3.2), e, 3.4, D / 2, .45, .7, .5); sokkel(F, .25, (.12, .14, .17)); bagside(b); slut(h)
# ---- no. 3: pale grey brick
G3 = (.41, .38, .335); h, q, L, F = nord('3', 0, 6.1, D, e, G3); f, r, b, l = F; tagsten(h, q, L, D, e, 6.45, TG, G3); f.box(0, L, 2.76, 2.92, (.55, .53, .49), .1, 0)
[rm(f, a, b_, 1.15, 2.6, 2, 3, W, (.42, .44, .46)) for a, b_ in ((.48, 1.38), (1.96, 2.79), (3.41, 4.24))]; doer(f, 5.4, .15, 2.55, .82, (.63, .63, .62), .05); trin1(f, 4.95, 5.85); nr(f, 5.35, 2.7, '3', .15); f.box(4.55, 4.8, 2.05, 2.2, (.03, .03, .035), .16, 0); f.rect(0, L, 0, .42, (.055, .055, .06), .03); rende(f, e); roer(f, .1, 2.9, (.33, .35, .37))
tkv(h, f, 2.45, 1.5, e, .95, 1.25, 3, (.15, .155, .165)); skorst(h, f, 5.6, 3.7, 6.0, 7.45, (.36, .34, .29), .6); bagside(b); slut(h)
# ---- no. 5: whitewashed, everything of wood in strong blue
BLA_ = (.022, .095, .26); G5 = (.47, .445, .40); h, q, L, F = nord('5', 6.1, 12.7, D, 2.95, G5); f, r, b, l = F; X = lambda s: s - 6.1; tagsten(h, q, L, D, 2.95, 6.6, TG, G5)
[rm(f, X(a), X(b_), 1.05, 2.38, 2, 3, BLA_, (.55, .53, .48)) for a, b_ in ((6.35, 7.25), (7.78, 8.7), (9.24, 10.17))]; doer(f, X(11.43), .1, 2.38, .8, BLA_, .05, True); trin1(f, X(11.03), X(11.83), .1); nr(f, X(11.5), 2.55, '5', .15); f.label(X(10.63), 1.62, .3, .1, .05, 'Lille Kirkestræde', '#ffffff', '#20264d'); f.box(X(10.5), X(10.76), 1.72, 1.86, (.40, .41, .38), .14, 0); rende(f, 2.95); roer(f, L - .12, 2.85, (.30, .32, .33))
tkv(h, f, X(8.1), 1.55, 2.95, 1.0, 1.25, 2, ZN); lys(h, f, X(10.4), 2.95, 3.65, D / 2, .4, .55, .5); skorst(h, f, X(10.0), 3.7, 6.2, 7.4, (.34, .33, .27), .5); bagside(b); slut(h)
# ---- no. 7: white with a band of slanting bricks
H7 = (.56, .545, .51); h, q, L, F = nord('7', 12.7, 18.35, D, 3.1, H7); f, r, b, l = F; X = lambda s: s - 12.7; tagsten(h, q, L, D, 3.1, 6.75, TG, H7); f.box(0, L, 2.92, 3.08, H7, .1, 0); f.rect(0, L, 2.68, 2.92, (.42, .405, .37), .03); [f.box(i * .22, i * .22 + .13, 2.7, 2.9, H7, .08, 0) for i in range(int(L / .22))]
[rm(f, X(a), X(b_), 1.12, 2.45, 2, 4, (.60, .585, .55), (.13, .135, .14)) for a, b_ in ((12.95, 13.84), (14.4, 15.32), (15.88, 16.7))]; doer(f, X(17.48), .1, 2.25, .84, (.11, .11, .115), .05, True); trin1(f, X(17.0), X(17.95), .15, (.10, .10, .105)); f.label(X(17.5), 2.5, .2, .22, .05, '7', '#4a4a48'); f.box(X(18.05), X(18.28), 1.55, 1.7, (.45, .46, .46), .14, 0); rende(f, 3.1)
tkv(h, f, X(15.3), 1.05, 3.1, 1.0, 1.25, 2, (.30, .29, .29)); skorst(h, f, X(14.6), 3.7, 6.3, 7.55, (.45, .42, .37), .6); bagside(b); slut(h)
busk(N + '7, roserne', pt(12.9, 1.98), pt(13.3, 1.98), .5, .9, (.05, .085, .03), 71); busk(N + '7, rosen ved vinduet', pt(14.05, 2.0), pt(14.15, 2.0), .4, 1.25, (.06, .09, .035), 72)
# ---- nos. 9-11: Det Wichfeldske Enkehuus from 1828, yellow with white quoins and a sandstone tablet at the eaves
GU, DW, GRS = (.68, .53, .29), (.026, .040, .086), (.20, .21, .23); D9 = 8.25; e = 3.3; h, q, L, F = nord('9-11', 18.35, 42.7, D9, e, GU); f, r, b, l = F; X = lambda s: (s if s < 36 else 36 + (s - 36) * .903) - 18.35
sadel(h, q, 0, L, 0, D9, e, 4.1, TG, 's', GU, .1); g = r; sokkel(F, .38, GRS)
f.rect(0, L, 2.68, 3.0, W, .035); [f.rect(i * .16, i * .16 + .05, 2.84, 3.0, (.42, .42, .42), .045) for i in range(int(L / .16))]; f.box(0, L, 3.0, 3.12, W, .1, 0); f.box(0, L, 3.12, 3.22, W, .18, 0); rende(f, e); roer(f, X(25.9), 3.1); roer(f, X(35.6), 3.1)
def kvadre(f, a, b): f.rect(a, b, .38, 2.7, W, .035); [f.rect(a, b, .38 + i * .38, .395 + i * .38, (.40, .40, .40), .045) for i in range(1, 6)]
[kvadre(f, X(a), X(b_)) for a, b_ in ((18.36, 18.87), (23.45, 24.0), (25.4, 26.0), (36.05, 36.62), (37.8, 38.5), (42.85, 43.4))]
def doer9(a, b_): f.rect(X(a), X(b_), .1, 2.68, (.018, .018, .020), .03); doer(f, X((a + b_) / 2), .12, 2.28, X(b_) - X(a) - .16, DW, .045); trin1(f, X(a), X(b_), .16)
doer9(24.0, 25.4); doer9(36.62, 37.8); nr(f, X(25.68), 2.42, '9', .15); nr(f, X(38.2), 2.45, '11', .2)
for a, b_, n_ in ((19.62, 20.71, 3), (21.64, 22.75, 3), (26.75, 27.75, 4), (28.96, 30.07, 4), (31.64, 32.74, 4), (34.06, 35.08, 4), (39.05, 40.08, 4), (41.03, 42.1, 4)): rm(f, X(a), X(b_), 1.1, 2.64, 2 if n_ == 3 else 4, n_, DW, W); n_ == 4 and f.rect(X((a + b_) / 2) - .045, X((a + b_) / 2) + .045, 1.1, 2.64, DW, .11); n_ == 4 and f.rect(X(a), X(b_), 2.05, 2.13, DW, .11)
m = X(30.86); SS, SS2 = (.42, .27, .19), (.38, .27, .15); f.box(m - .95, m + .95, 3.2, 3.86, SS, .16, -.5); f.label(m, 3.70, 1.55, .15, .175, 'DET WICHFELDSKE ENKEHUUS', '#6e4a38', '#b08a74'); f.label(m, 3.50, .32, .13, .175, '1828', '#6e4a38', '#b08a74'); P_ = [(m - 1.05, 3.86), (m + 1.05, 3.86), (m + 1.05, 3.98), (m, 4.28), (m - 1.05, 3.98)]; f.poly(P_, SS2, .24); h.quad([f.p(m - 1.05, 3.98, .24), f.p(m, 4.28, .24), f.p(m, 4.28, -.9), f.p(m - 1.05, 3.98, -.6)], SS2); h.quad([f.p(m, 4.28, .24), f.p(m + 1.05, 3.98, .24), f.p(m + 1.05, 3.98, -.6), f.p(m, 4.28, -.9)], SS2)
[lys(h, f, X(s), e, 4.1, D9 / 2, t, .75, .6) for s, t in ((22.2, .42), (24.3, .42), (28.2, .42), (33.8, .4), (36.0, .4), (39.5, .45))]
for s in (33.0, 38.6, 24.8): skorst(h, f, X(s), 4.3, 7.0, 8.55, (.62, .61, .58), .62); skorst(h, f, X(s), 4.3, 6.9, 7.6, (.52, .51, .47), .82)
G_ = (.03, .032, .035); u = X(40.55); f.box(u - .03, u + .03, 1.75, 2.05, G_, .1, 0); f.box(u - .03, u + .03, 1.98, 2.04, G_, .38, 0); p = f.p(u, 0, .36)[:2]
def lanterne(h, p, z):                                                                  # six-sided street lantern
    R = lambda r: [(p[0] + r * math.cos(-i * math.pi / 3), p[1] + r * math.sin(-i * math.pi / 3)) for i in range(6)]
    for a, b_, z0, z1, c in ((.10, .10, 0, .06, G_), (.10, .17, .06, .42, (.62, .60, .52)), (.21, .06, .42, .62, G_), (.05, .02, .62, .80, G_)): A, C_ = R(a), R(b_); [h.quad([(*A[i], z + z0), (*A[(i + 1) % 6], z + z0), (*C_[(i + 1) % 6], z + z1), (*C_[i], z + z1)][::-1], c) for i in range(6)]
lanterne(h, p, 2.04)
[g.window(x, .95, 2.45, 1.2, 4, 4, DW, .06, .05) for x in (1.75, 6.3)]; [g.window(x, 4.35, 5.65, 1.1, 4, 3, DW, .06, .05) for x in (2.9, 5.4)]; [baenk(g, x, .95, 1.2, W) for x in (1.75, 6.3)]
for x in (2.0, 4.1, 6.2): g.rect(x - .025, x + .025, 2.95, 3.4, G_, .05); [g.rect(x - .16, x + .16, z, z + .04, G_, .05) for z in (2.95, 3.36)]
bagside(b, 1.05, 2.4); slut(h)
# ---- rear wing of no. 5 and the shed behind no. 1 (guessed)
h = ny(N + '5, sidehuset'); q = Q(pt(8.2, 9.3), pt(12.4, 9.3)); F = mur(h, q, 0, 4.2, .05, 8.0, 0, 2.6, G5); sadel(h, q, 0, 4.2, .05, 8.0, 2.6, 1.9, TG, 'd', G5, .1); [vin(F[k], (2, 5.6), .95, 2.0, 1.0) for k in (1, 3)]; slut(h)

# ================= south side, from Frisegade
# ---- no. 2: narrow brick house behind a little front yard
R2 = B(.40, .20, .145); D2 = 7.5; h, q, L, F = syd('2', -5.6, .25, D2, 8.3, R2, -5.6); f, r, b, l = F; X = lambda s: .25 - s; PU = (.40, .39, .36); [z.rect(0, z.L, 0, 8.3, PU, .02) for z in (r, l)]; sadel(h, q, 0, L, 0, D2, 8.3, 1.0, FELT, 's', PU, .18)
def r3(a, b_, z0, z1, k=(.29, .42, .29)):                                                 # wide middle pane between two divided ones
    t = a; w = b_ - a
    for i, u in enumerate(k): f.window(t + u * w / 2, z0, z1 - (.42 if i != 1 else 0), u * w, 1, 1, W, .06, .05); i != 1 and f.window(t + u * w / 2, z1 - .42, z1, u * w, 1, 1, W, .06, .05); t += u * w
r3(.6, 2.6, .85, 2.65); r3(.6, 2.6, 4.1, 5.95); f.window(4.25, 4.1, 5.95, .95, 2, 3, W, .07, .05); [baenk(f, x, z, w, (.17, .15, .13)) for x, z, w in ((1.6, .85, 2.05), (1.6, 4.1, 2.05), (4.25, 4.1, 1.0), (2.8, 7.25, 2.05))]
[f.window(1.8 + .5 + i * .5, 7.25, 7.7, .5, 1, 1, W, .06, .05) for i in range(4) if i < 4]; f.rect(0, L, 6.35, 7.0, (.27, .265, .245), .03); f.box(0, L, 6.3, 6.4, (.16, .15, .14), .07, 0); f.box(0, L, 8.0, 8.12, (.45, .42, .37), .1, 0); f.box(-.1, L + .1, 8.2, 8.36, (.05, .05, .055), .25, 0)
[f.box(a, b_, z, z + .22, B(.36, .13, .08), .04, 0) for a, b_, z in ((.5, 2.7, 2.65), (.5, 2.7, 5.95), (3.7, 4.8, 5.95), (3.7, 4.8, 2.65))]; doer(f, 4.25, .2, 2.6, .85, W, .05, True); trin1(f, 3.8, 4.7, .2, (.20, .20, .20)); [f.box(x - .13, x + .13, 1.75, 2.0, (.45, .36, .17), .1, 0) for x in (.25, 3.35)]; nr(f, 3.55, 2.62, '2', .15); roer(f, L - .15, 8.2); roer(f, L - .5, 6.3)
vin(b, (1.6, 4.2), 1.0, 2.5, 1.2); vin(b, (1.6, 4.2), 4.2, 5.8, 1.2); slut(h)
plade(N + '2, forhaven', [pt(-5.2, -5.6), pt(.1, -5.6), pt(.1, -2.05), pt(-4.0, -2.05)], .04, (.27, .255, .225)); O4.fence(N + '2, stakittet', [pt(-3.75, -2.2), pt(.1, -2.2)], .95, W, .15, .075, 1.9)
RM = B(.34, .165, .12)
def muren(n, C, z):
    h = ny(N + n)
    for a, b_ in zip(C, C[1:]): G.bar(h, pt(*a), pt(*b_), .3, z, RM, (.27, .25, .215))
    slut(h)
muren('2, havemuren', [(-5.75, -5.6), (-3.95, -2.25)], 1.35); muren('2, muren', [(-3.95, -2.25), (-10.6, -2.55)], 1.55); h = ny(N + '2, postkassen'); kl(h, -4.4, -4.0, -2.12, -2.0, .95, 1.35, (.24, .25, .26)); h.parts = [Point(pt(-4.2, -2.3)).buffer(.05)]; slut(h)
busk(N + '2, hortensiaen', pt(-4.3, -4.2), pt(-3.4, -2.9), 1.2, 1.15, (.17, .06, .085), 21); busk(N + '2, klatreplanten', pt(-5.0, -5.0), pt(-4.9, -5.1), 1.2, 2.0, (.055, .10, .035), 22); busk(N + '2, bregnen', pt(-.5, -5.1), pt(-1.2, -5.2), .7, .6, (.06, .09, .04), 23)
# ---- no. 4-6: low orange-red house with zinc dormers
OR, KV = (.60, .185, .06), (.50, .48, .44); D = 7.5; h, q, L, F = syd('4-6', .15, 9.65, D, 3.05, OR); f, r, b, l = F; X = lambda s: 9.65 - s; tagsten(h, q, L, D, 3.05, 6.8, (.50, .16, .07), OR); f.box(0, L, 2.83, 2.98, KV, .1, 0); rende(f, 3.05); roer(f, L - .1, 2.9); roer(f, X(4.05), 2.9)
[(f.window(X((a + b_) / 2), 1.2, 2.58, b_ - a, 2, 3, W, .08, .05), f.box(X(b_) - .12, X(a) + .12, .98, 1.18, (.52, .49, .43), .16, 0)) for a, b_ in ((8.05, 8.97), (6.5, 7.36), (3.52, 4.38), (1.9, 2.8), (.9, 1.75))]; f.rect(X(5.72), X(4.84), .25, 2.72, W, .03); doer(f, X(5.28), .25, 2.42, .76, (.66, .66, .65), .045); f.rect(X(5.64), X(4.92), 2.48, 2.66, GLASS, .05); trin1(f, X(5.75), X(4.8), .25); nr(f, X(4.62), 2.68, '4', .14); f.rect(0, L, 0, .28, (.30, .33, .38), .03)
tkv(h, f, X(7.9), 1.5, 3.05, 1.0, 1.3, 3, ZN); tkv(h, f, X(2.3), 1.4, 3.05, 1.0, 1.3, 3, ZN); lys(h, f, X(5.4), 3.05, 3.75, D / 2, .5, .7, .6); skorst(h, f, X(3.0), 3.7, 6.2, 7.8, B(.45, .17, .09), .6); bagside(b); slut(h)
h = ny(N + '6, sidehuset'); q = Q(pt(12.25, -4.65), pt(9.65, -4.65)); F = mur(h, q, 0, 2.6, 0, 6.5, 0, 2.75, OR); f = F[0]; f.box(0, 2.6, 2.6, 2.75, KV, .1, 0); h.slope([q_ for q_ in (f.p(-.15, 2.72, .18), f.p(2.6, 2.72, .18), f.p(2.6, 4.0, -2.4), f.p(-.15, 4.0, -2.4))], (.50, .16, .07)); h.slope([f.p(2.6, 2.72, -6.5), f.p(-.15, 2.72, -6.5), f.p(-.15, 4.0, -2.4), f.p(2.6, 4.0, -2.4)], (.50, .16, .07)); f.rect(0, 2.6, 0, .2, (.30, .33, .38), .03); roer(f, .12, 2.6); slut(h)
plade(N + '6, pladsen ved pumpen', [pt(9.65, -4.65), pt(13.2, -4.65), pt(13.2, -2.0), pt(9.65, -2.0)], .04, (.20, .19, .165)); h = ny(N + '6, skuret'); kl(h, 9.7, 10.25, -4.0, -2.75, 0, 1.3, (.16, .12, .09), (.10, .13, .12)); h.parts = [Polygon([pt(9.7, -4), pt(10.25, -4), pt(10.25, -2.75), pt(9.7, -2.75)])]; slut(h)
h = ny(N + '6, lågen'); f = h.face(pt(13.2, -4.62), pt(12.25, -4.62)); f.poly([(0, .05), (.95, .05), (.95, 1.75), (.7, 2.0), (.475, 2.07), (.25, 2.0), (0, 1.75)], (.42, .42, .41), .02); [f.rect(i * .14, i * .14 + .015, .05, 1.75, (.22, .22, .21), .03) for i in range(1, 7)]; h.parts = [LineString([pt(12.25, -4.65), pt(13.2, -4.65)]).buffer(.08)]; slut(h)
h = ny(N + '6, gadelygten'); p = pt(10.45, -2.35); [O4.ror(h, p, r_, a, b_, G_, 8) for r_, a, b_ in ((.11, 0, .35), (.06, .35, 1.9), (.09, 1.05, 1.15), (.08, 1.85, 1.95))]; lanterne(h, p, 1.95); h.parts = [Point(p).buffer(.1)]; slut(h)
h = ny(N + '6, pumpen'); p = pt(11.35, -2.75); [O4.ror(h, p, r_, a, b_, G_, 8) for r_, a, b_ in ((.13, 0, .12), (.075, .12, 1.45), (.10, .75, .82), (.10, 1.4, 1.5), (.03, 1.5, 1.68))]; t = pt(11.72, -2.6); [O4.ror(h, t, r_, a, b_, G_, 8) for r_, a, b_ in ((.10, 0, .5), (.18, .5, .6), (.27, .6, .78))]
[h.block([pt(s0, -2.75 - .02), pt(s1, -2.75 - .02), pt(s1, -2.75 + .02), pt(s0, -2.75 + .02)], z0, z1, G_, G_) for s0, s1, z0, z1 in ((11.35, 11.7, 1.08, 1.14), (11.66, 11.71, .98, 1.1), (11.02, 11.35, 1.6, 1.65), (11.0, 11.05, .75, 1.63))]; h.parts = [Point(p).buffer(.15), Point(t).buffer(.27)]; slut(h)
# ---- no. 8: cream front, rough white gable, old corrugated roof with moss
CR, LB, MOS = (.74, .63, .43), (.42, .53, .53), (.085, .078, .065); h, q, L, F = syd('8', 13.2, 21.8, D, 3.05, CR); f, r, b, l = F; X = lambda s: 21.8 - s; HG = (.62, .62, .61); r.rect(0, r.L, 0, 3.05, HG, .015); tagsten(h, q, L, D, 3.05, 6.85, MOS, HG); f.box(0, L, 2.75, 2.95, CR, .1, 0); f.rect(0, L, 2.6, 2.75, tuple(v * .75 for v in CR), .03); [f.box(i * .22, i * .22 + .13, 2.6, 2.75, CR, .07, 0) for i in range(39)]; rende(f, 3.05, (.10, .10, .10)); roer(f, L - .12, 2.95, (.55, .52, .42))
for a, b_, z0 in ((19.96, 20.9, .95), (18.14, 19.1, .95)): om(f, X(b_), X(a), z0, 2.34, LB); rm(f, X(b_), X(a), z0, 2.32, 2, 2, W, LB)
om(f, X(17.27), X(16.5), .1, 2.35, LB, fod=1); doer(f, X(16.88), .1, 2.34, .74, (.045, .115, .10), .05, True); trin1(f, X(17.3), X(16.45), .12); nr(f, X(16.7), 2.58, '8', .12); rm(f, X(15.6), X(14.1), 1.0, 2.36, 2, 2, W, LB); f.box(.0, L, 0, .12, (.20, .19, .17), .05, 0); r.rect(0, r.L, 0, .3, (.045, .045, .05), .03); r.window(4.2, 3.75, 4.75, 1.0, 2, 2, W, .07, .05)
lys(h, f, X(19.5), 3.05, 3.8, D / 2, .5, .7, .75); O4.ror(h, f.p(X(17.3), 0, -3.7)[:2], .03, 6.7, 8.0, (.18, .09, .06), 5); bagside(b); slut(h)
# ---- no. 10: dark grey brick with white windows
G10 = B(.215, .20, .185); h, q, L, F = syd('10', 21.8, 27.06, D, 3.05, G10); f, r, b, l = F; X = lambda s: 27.06 - s; tagsten(h, q, L, D, 3.05, 6.8, (.33, .115, .065), G10); f.rect(0, L, 2.78, 2.95, (.09, .085, .08), .03); [f.box(i * .26, i * .26 + .13, 2.8, 2.93, G10, .08, 0) for i in range(20)]; rende(f, 3.05)
[rm(f, X(b_), X(a), 1.1, 2.4, 2, 3, W, (.21, .20, .19)) for a, b_ in ((25.95, 26.86), (24.55, 25.45), (23.2, 24.1))]; f.rect(X(22.7), X(21.84), .1, 2.42, W, .03); doer(f, X(22.27), .1, 2.35, .76, (.66, .66, .65), .045, True); trin1(f, X(22.7), X(21.84), .12); f.label(X(22.25), 2.58, .28, .17, .05, '10', '#1c1a18', '#4a4642'); [lys(h, f, X(s), 3.05, 3.75, D / 2, .5, .75, .7) for s in (25.9, 24.2)]; skorst(h, f, X(23.8), 3.7, 6.3, 7.75, (.30, .28, .24), .6); bagside(b); slut(h)
# ---- no. 12: pale blue with black surrounds, orange tiles
LBL, SRT = (.56, .65, .80), (.022, .022, .026); h, q, L, F = syd('12', 27.06, 32.83, D, 3.05, LBL); f, r, b, l = F; X = lambda s: 32.83 - s; tagsten(h, q, L, D, 3.05, 6.85, TG, LBL); f.box(0, L, 2.82, 2.98, LBL, .1, 0); rende(f, 3.05); roer(f, .1, 2.95, (.33, .35, .37)); kam(h, f, (.12,), 3.05, 3.8, D, (.22, .24, .26), .26)
for a, b_ in ((31.08, 32.02), (29.43, 30.36)): om(f, X(b_), X(a), 1.0, 2.36, SRT); rm(f, X(b_), X(a), 1.0, 2.34, 2, 2, (.66, .65, .60), SRT)
om(f, X(28.45), X(27.62), .1, 2.38, SRT, fod=1); doer(f, X(28.03), .1, 2.34, .78, (.035, .048, .086), .05, True); trin1(f, X(28.45), X(27.6), .12); f.label(X(28.98), 2.12, .15, .12, .05, '12', '#26262a', '#c9c4b0'); f.box(X(29.08), X(28.6), .82, 1.42, W, .16, 0); [lys(h, f, X(s), 3.05, 3.8, D / 2, .5, .75, .7) for s in (30.9, 28.9)]; skorst(h, f, X(29.2), 3.7, 6.3, 8.1, (.31, .28, .24), .55); f.rect(0, L, 0, .25, (.16, .17, .20), .03); bagside(b); slut(h)
# ---- no. 14: yellow with dark brown woodwork, brown plate roof
G14, BR = (.70, .53, .25), (.075, .045, .032); h, q, L, F = syd('14', 32.83, 38.2, D, 2.9, G14); f, r, b, l = F; X = lambda s: 38.2 - s; tagsten(h, q, L, D, 2.9, 6.8, (.105, .068, .052), G14); f.box(0, L, 2.72, 2.86, BR, .1, 0); rende(f, 2.9, (.40, .41, .41)); roer(f, .1, 2.8, (.45, .46, .46))
[(f.rect(X(b_) - .1, X(a) + .1, .98, 2.48, BR, .025), f.window(X((a + b_) / 2), 1.05, 2.38, b_ - a, 1, 1, BR, .09, .05), f.box(X(b_) - .15, X(a) + .15, .88, .98, (.40, .20, .12), .12, 0)) for a, b_ in ((35.92, 36.9), (34.58, 35.56))]; f.rect(X(33.98), X(33.0), .08, 2.5, BR, .025); doer(f, X(33.48), .1, 2.42, .8, (.10, .05, .036), .05, True); trin1(f, X(33.98), X(33.0), .12); nr(f, X(33.5), 2.6, '14', .16); [lys(h, f, X(s), 2.9, 3.9, D / 2, .5, .8, .85) for s in (37.0, 35.0)]; f.rect(0, L, 0, .25, (.20, .18, .15), .03); bagside(b); slut(h)
# ---- no. 16 on the corner: grey roughcast with white surrounds, black bargeboards on the gable towards Klosterstraede
GG, BRW, SO_ = (.47, .475, .48), (.19, .055, .03), (.025, .025, .027); D = 7.7; h, q, L, F = syd('16', 38.2, 43.35, D, 3.05, GG); f, r, b, l = F; X = lambda s: 43.35 - s; tagsten(h, q, L, D, 3.05, 7.0, (.205, .165, .135), GG, .1); f.box(0, L, 2.78, 2.98, SO_, .12, 0); rende(f, 3.05); roer(f, X(39.62), 2.95)
for a, b_ in ((41.4, 42.38), (40.0, 40.96)): om(f, X(b_), X(a), .92, 2.4, W, .2); f.window(X((a + b_) / 2), .95, 2.36, b_ - a, 2, 2, BRW, .09, .05)
f.rect(X(39.58), X(38.34), .05, 2.62, W, .025); doer(f, X(38.95), .1, 2.32, .8, (.060, .038, .030), .05, True); trin1(f, X(39.4), X(38.5), .12); nr(f, X(38.98), 2.48, '16', .17); f.rect(0, L, 0, .3, SO_, .03); f.label(X(42.98), 2.6, .62, .11, .05, 'Lille Kirkestræde', '#ffffff', '#1d3f8e'); [lys(h, f, X(s), 3.05, 3.95, D / 2, .5, .8, .6) for s in (42.0, 40.3)]; bagside(b)
g = l; m = g.L / 2
for x, z0, z1, w in ((4.3, 1.15, 2.6, 1.0), (4.1, 4.5, 5.6, 1.15)): g.rect(x - w / 2 - .18, x + w / 2 + .18, z0 - .18, z1 + .18, W, .035); g.window(x, z0, z1, w, 3 if w > 1.1 else 2, 3, BRW, .08, .05)
g.rect(0, g.L, 0, .35, SO_, .03); barge(g, g.L, 3.05, 3.95, SO_, ov=.12, o=.13); g.label(6.8, 2.85, 1.2, .2, .05, 'Klosterstræde', '#ffffff', '#1d3f8e'); slut(h)
c_ = l.p(0, 0, 0)[:2]; PL = (.12, .065, .035); plankevaerk(N + '16, plankeværket', [c_, (87.0, -291.4)], 1.9, PL, .17)
# ---- low rear wings (guessed)
for n, s0, s1, c, roof in (('8, sidehuset', 13.6, 16.9, HG, MOS), ('10, sidehuset', 21.9, 24.4, G10, (.33, .115, .065)), ('14, sidehuset', 33.4, 36.0, G14, (.105, .068, .052))):
    h = ny(N + n); q = Q(pt(s1, -9.7), pt(s0, -9.7)); w = s1 - s0; F = mur(h, q, 0, w, 0, 5.6, 0, 2.5, c); sadel(h, q, 0, w, 0, 5.6, 2.5, w * .42, roof, 'd', c, .1); [vin(F[k], (1.5, 4.0), .95, 2.0, .9) for k in (1, 3)]; slut(h)

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
_P = lambda *R: Polygon([pt(*p) for p in R])
CLEAR = [_P((-13.4, .9), (43.2, .9), (43.2, 10.6), (-1, 10.6), (-1, 9.5), (-13.4, 9.5)), _P((-10.4, -1.9), (43.4, -1.9), (43.4, -10.2), (38, -16.2), (-5.9, -16.2), (-5.9, -5.6), (-10.4, -2.6))]
SAET = (112, 105, 98)
PAVED = [(LineString([pt(-24, 0), pt(47, -.2)]).buffer(2.4, cap_style=2), SAET)]
LAWNS = [_P((-5.5, -13.2), (38, -9.8), (38, -16), (-5.5, -16)), _P((0, 9.4), (42, 10.4), (42, 13), (0, 13))]
KLASSE = {25340043: 12}                                                               # cobbles with a row of flagstones
NYTRAE = [(*pt(12.6, -13.0), .45)]
