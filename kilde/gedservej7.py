# Gedservej from Vendsysselvej to Lindevænget: the charity shop café, the long hall with Mini-Konya and Kikko and the doctors' wing round the car park at Vendsysselvej,
# the three blocks of flats nos. 164-192 with their garages, parking and pollarded planes on the south side; hedges, fences and the backs of Godthåbsvej's houses on the north side.
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Guessed: the hall's east side beyond the first windows, the blocks' southern halves, the doctors' south side and yard, all of Godthåbsvej's houses behind the hedges (only roofs and gables are seen).
import math
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union
from gedservej6 import *
import gedservej6 as G6
K0 = len(O4.HOUSES); k0 = len(S3)
P_ = lambda R: [pt(*p) for p in R]
def lang(A, Z, u, d=0):                                                                    # point u metres from A towards Z, d metres to the right
    l = math.dist(A, Z); e = ((Z[0] - A[0]) / l, (Z[1] - A[1]) / l); return A[0] + e[0] * u + e[1] * d, A[1] + e[1] * u - e[0] * d
HVM, PLT = (.60, .60, .585), (.52, .525, .52); BRU, BLA, SOK7 = (.430, .280, .215), (.33, .40, .50), (.30, .31, .32); SORT = (.045, .047, .05); GRV = (.080, .082, .086)

# ================= south side: the shops round the car park at Vendsysselvej
CA0, CA1, CA2, CA3 = (487.9, -15.3), (473.2, -20.4), (479.9, -39.7), (494.3, -34.4)
h, F = rab('162, caféen', [CA3, CA0, CA1, CA2], 3.0, HVM); fladt(h, F, 3.8, PLT, FELT); o_, f, w, s_ = F; ZF, PK = .6, (.36, .37, .37)
for y in (f, w, o_): y.rect(0, y.L, 3.0, 3.85, PLT, .06); y.box(-.05, y.L + .05, 3.78, 3.88, PK, .1, 0); [y.rect(x, x + .02, 3.0, 3.8, (.34, .35, .35), .07) for x in [3.0 * i for i in range(1, int(y.L / 3) + 1)]]; y.rect(0, y.L, 0, .35, (.34, .345, .34), .02)
for x in (1.2, 2.7, 6.3, 7.8): f.window(x, 1.1, 1.75, .62, 1, 1, (.33, .27, .20), .06, .04)
f.label(13.2, 3.42, 3.0, .42, .09, 'Café & genbrugsbutik', '#2f3a55', '#c9cac8')
for a, b_, n_ in ((.2, 2.6, 2), (2.85, 4.85, 2), (5.1, 7.4, 2), (7.7, 9.8, 2), (10.1, 14.6, 4), (15.0, 19.6, 4)): w.window((a + b_) / 2, .75, 2.6, b_ - a, n_, 1, W, .09, .05)
w.label(4.0, 3.42, 3.4, .42, .09, 'Café & genbrugsbutik', '#28508c', '#c9cac8'); [w.rect(6.1 + i * .27, 6.35 + i * .27, z, z + .25, c, .1) for i, z, c in ((0, 3.2, (.10, .30, .08)), (1, 3.2, (.55, .30, .03)), (0, 3.47, (.50, .06, .03)), (1, 3.47, (.10, .28, .30)))]; w.label(16.6, 3.42, 3.6, .4, .09, 'Åbent 7 dage om ugen', '#28508c', '#c9cac8')
[kl(h, t, t + 1.5, o - 1.2, o, 3.8, 4.7, (.34, .35, .36)) for t, o in ((485.5, -28.0), (481.5, -33.0))]; slut(h)
def halvtag(n, A, Z, d, z=2.95, frem=0, skridt=3.2):                                       # flat canopy on dark posts along the wall A-Z (open side to the right)
    h = ny(N + n); l = math.dist(A, Z); R = [lang(A, Z, -frem), lang(A, Z, -frem, d), lang(A, Z, l, d), lang(A, Z, l)]; h.block(P_(R), z - .2, z, (.115, .12, .125), (.30, .31, .31)); h.lid(P_(R), z - .21, (.30, .30, .29))
    S = [lang(A, Z, -frem + .2 + (l + frem - .4) * i / max(1, round((l + frem) / skridt)), d - .15) for i in range(round((l + frem) / skridt) + 1)]; [O4.ror(h, pt(*p), .045, 0, z - .2, SO5, 6) for p in S]; h.parts = [Point(pt(*p)).buffer(.06) for p in S]; slut(h)
halvtag('162, halvtaget mod nord', lang(CA0, CA1, 4.6), CA1, 1.6); halvtag('162, halvtaget mod pladsen', CA1, lang(CA1, CA2, 21.0), 3.0, frem=1.6, skridt=3.6)
h = fri('162, cyklen', (479.8, -18.9)); [h.quad([(*pt(t + .33 * math.cos(j * math.pi / 5), -18.9), .35 + .33 * math.sin(j * math.pi / 5)), (*pt(t + .33 * math.cos((j + 1) * math.pi / 5), -18.9), .35 + .33 * math.sin((j + 1) * math.pi / 5)), (*pt(t + .28 * math.cos((j + 1) * math.pi / 5), -18.9), .35 + .28 * math.sin((j + 1) * math.pi / 5)), (*pt(t + .28 * math.cos(j * math.pi / 5), -18.9), .35 + .28 * math.sin(j * math.pi / 5))][::s], SO5) for t in (479.3, 480.4) for j in range(10) for s in (1, -1)]; kl(h, 479.4, 480.3, -18.93, -18.87, .5, .75, SO5); kl(h, 480.2, 480.6, -19.0, -18.8, .75, 1.05, SO5); slut(h)
# ---- the hall: slate-blue boards over a white ground floor, glazed bay in the gable, glass ridge
HB, HBM, HV = (.255, .285, .345), (.19, .21, .26), (.52, .53, .54); TH = (.150, .145, .135)
A7, B7, C7, D7 = (513.8, -27.2), (494.3, -33.9), (508.2, -77.7), (528.6, -70.6)
h, q, L, F = skaev('162, hallen', A7, B7, 45.6, 8.7, HB); f, r, b, l = F; sadel(h, q, 0, L, 0, 45.6, 8.7, 2.9, TH, 'd', HB, .45, SO5)
f.rect(0, L, 0, 2.9, HVM, .03); b.rect(0, b.L, 0, 2.9, HVM, .03); [y.rect(0, y.L, 0, 8.7, HV, .02) for y in (l,)]; r.rect(0, r.L, 0, 3.6, HVM, .03); r.rect(0, r.L, 3.6, 5.05, PLT, .08); r.box(-.05, r.L + .05, 5.0, 5.12, PK, .12, 0)
[y.rect(0, y.L, z, z + .025, HBM if y is not l else (.40, .41, .42), .035) for y, z0 in ((f, 3.0), (r, 5.3), (l, 3.2), (b, 3.0)) for z in [z0 + i * .42 for i in range(int((8.6 - z0) / .42) + 1)]]
fransk = lambda y, x: (y.window(x, 6.3, 8.35, 1.5, 2, 3, W, .09, .05), y.rect(x - .8, x + .8, 7.2, 7.26, SO5, .16), y.rect(x - .8, x + .8, 6.3, 6.35, SO5, .16), [y.rect(x - .8 + i * .16, x - .785 + i * .16, 6.3, 7.25, SO5, .155) for i in range(11)])
for k in range(4):
    for x in (1.7 + 12.95 * k, 11.7 + 12.95 * k): x < 44.5 and r.window(x, 7.1, 8.35, 1.05, 1, 2, W, .08, .05)
    for x in (5.5 + 12.95 * k, 8.0 + 12.95 * k): x < 44.5 and fransk(r, x)
[(r.rect(a, b_, .2, 2.75, (.30, .31, .31), .04), [r.rect(a + .08 + i * (b_ - a - .08) / n_, a + (i + 1) * (b_ - a - .08) / n_, .35, 2.65, GLASS, .05) for i in range(n_)]) for a, b_, n_ in ((1.0, 5.6, 4), (6.4, 11.2, 4), (12.4, 17.0, 4), (18.2, 23.4, 4), (24.4, 27.6, 2), (28.2, 32.6, 3), (34.2, 36.2, 2))]
r.label(8.3, 4.33, 3.4, .62, .11, 'Mini-Konya Pizza og grillbar', '#23407e', '#dfe2e4'); r.label(36.0, 4.45, 2.6, .62, .11, 'kikko', '#26282b', '#cfd1d0'); r.label(36.0, 3.95, 2.6, .24, .11, 'SELSKABSLOKALER', '#26282b', '#cfd1d0'); r.label(42.8, 4.4, 2.0, .5, .11, 'kikko', '#26282b', '#cfd1d0')
# gable to Gedservej: x runs from the east corner towards the café
f.rect(9.0, 12.8, 6.25, 11.0, STAAL, .3); f.poly([(9.0, 11.0), (12.8, 11.0), (10.9, 12.6)], STAAL, .3); [f.rect(9.1 + i * .93, 9.95 + i * .93, z, z + .95, (.40, .50, .54) if (i + j) % 2 else (.46, .55, .58), .33) for i in range(4) for j, z in enumerate((6.3, 7.35, 8.4, 9.45, 10.4)) if z < 10.4 or i in (1, 2)]
[f.box(x - .05, x + .05, 6.2, 11.0, STAAL, .36, 0) for x in (9.0, 12.8)]; h.slope([f.p(8.9, 11.0, .4), f.p(10.9, 12.75, .4), f.p(10.9, 12.75, -3), f.p(8.9, 11.0, -3)], STAAL); h.slope([f.p(12.9, 11.0, .4), f.p(10.9, 12.75, .4), f.p(10.9, 12.75, -3), f.p(12.9, 11.0, -3)], STAAL)
f.rect(10.4, 11.3, 6.25, 8.3, (.55, .56, .56), .35); f.rect(10.5, 11.2, 6.4, 8.2, GLASS, .37)
f.box(8.9, 13.1, 6.1, 6.2, (.16, .17, .19), 1.6, 0); [f.box(x - .06, x + .06, 0, 6.1, (.16, .17, .19), 1.55, 1.43) for x in (9.6, 12.9)]
def loeb(a, za, b_, zb, o0=.5, o1=1.5):                                                    # steel flight along the gable with handrails
    [h.quad(Q[::s_], (.16, .17, .19)) for o in (o0, o1) for s_ in (1, -1) for Q in ([f.p(a, za - .15, o), f.p(b_, zb - .15, o), f.p(b_, zb + .1, o), f.p(a, za + .1, o)], [f.p(a, za + .95, o), f.p(b_, zb + .95, o), f.p(b_, zb + 1.0, o), f.p(a, za + 1.0, o)], [f.p(a, za + .5, o), f.p(b_, zb + .5, o), f.p(b_, zb + .53, o), f.p(a, za + .53, o)])]
    n = max(2, int(abs(za - zb) / .19)); [f.box(min(x, x + (b_ - a) / n), max(x, x + (b_ - a) / n), z, z + .03, (.20, .21, .23), o1, o0) for i in range(n) for x, z in ((a + (b_ - a) * i / n, za + (zb - za) * i / n),)]
    [f.box(x - .02, x + .02, z, z + 1.0, (.16, .17, .19), o1 + .02, o1 - .02) for i in range(6) for x, z in ((a + (b_ - a) * i / 5, za + (zb - za) * i / 5),)]
loeb(8.9, 6.2, 13.1, 6.2, .1, 1.6); loeb(13.1, 6.2, 17.4, 3.1); f.box(17.4, 20.4, 3.0, 3.1, (.16, .17, .19), 1.55, .4); loeb(17.4, 3.1, 20.4, 3.1); [f.box(x - .05, x + .05, 0, 3.0, (.16, .17, .19), 1.5, 1.4) for x in (17.5, 20.3)]
O4.ror(h, f.p(2.0, 0, .3)[:2], .17, 3.6, 10.9, (.42, .44, .46), 8); O4.ror(h, f.p(2.0, 0, .3)[:2], .26, 10.9, 11.3, (.42, .44, .46), 8); f.box(1.7, 2.4, 3.2, 3.7, (.28, .29, .30), .5, 0)
[(f.rect(a, a + 2.4, 2.1, 2.78, (.20, .14, .10), .05), [f.rect(a + .08 + i * .78, a + .78 + i * .78, 2.18, 2.7, GLASS, .06) for i in range(3)]) for a in (3.6, 6.3, 16.6)]; f.label(13.6, 2.35, 1.0, .8, .06, 'DOG CAFÉ', '#d8d8d6', '#3a2522')
# the pale side towards the flats: small windows upstairs, struts at the corner, a wooden deck
Ls = lambda u: l.L - u
[l.window(Ls(u), 6.2, 7.9, .95, 2, 3, SO5, .07, .05) for u in (5.0, 6.8, 13.0, 19.0, 21.0, 27.0, 33.0, 35.0, 41.0)]; [l.window(Ls(u), 1.2, 2.3, 1.2, 2, 1, SO5, .07, .05) for u in (12.0, 17.0, 24.0, 31.0, 38.0)]; doer(l, Ls(9.0), .8, 2.8, 1.0, (.13, .09, .07), .05); O4.ror(h, l.p(Ls(4.0), 0, .3)[:2], .12, 3.4, 7.2, (.42, .44, .46), 8); [l.rect(Ls(u) - .06, Ls(u) + .06, 0, 8.7, SO5, .04) for u in (3.6, 14.0, 24.0, 34.0)]
for y0 in (10.0, 28.0): kl_ = [q(L / 2 - 1.0, y0), q(L / 2 + 1.0, y0), q(L / 2 + 1.0, y0 + 2.0), q(L / 2 - 1.0, y0 + 2.0)]; h.block([p[:2] for p in kl_][::-1], 10.6, 12.6, (.13, .14, .16), (.30, .31, .32))
[h.slope([(*q(L / 2 + a, .4)[:2], za), (*q(L / 2 + b_, .4)[:2], zb), (*q(L / 2 + b_, 45.2)[:2], zb), (*q(L / 2 + a, 45.2)[:2], za)], (.40, .50, .54)) for a, za, b_, zb in ((-.9, 11.42, 0, 12.1), (.9, 11.42, 0, 12.1))]
h.lid([pt(*p) for p in ((513.7, -26.6), (516.7, -25.7), (517.9, -28.9), (514.8, -30.0))], 2.9, (.30, .31, .32), True); slut(h)
h, F = rab('162, betonmuren', [(513.9, -27.0), (514.9, -23.8), (518.0, -24.8), (517.0, -28.0)], 2.9, (.20, .205, .215)); [y.rect(0, y.L, 2.78, 2.9, SO5, .03) for y in F]; F[0].rect(.5, .9, 1.7, 1.8, (.60, .06, .04), .02); fladt(h, F, 2.9, SO5, FELT); slut(h)
h, F = rab('162, trædækket', [(517.6, -28.6), (520.4, -29.5), (522.4, -35.6), (519.6, -34.6)], 1.0, (.15, .10, .065)); h.lid(P_([(517.6, -28.6), (520.4, -29.5), (522.4, -35.6), (519.6, -34.6)][::-1]), 1.01, (.20, .14, .09), True); [y.rect(0, y.L, z, z + .08, (.17, .115, .075), .02) for y in F for z in (1.3, 1.6, 1.9)]; [y.rect(x, x + .08, 1.0, 1.98, (.17, .115, .075), .03) for y in F for x in [i * 1.5 for i in range(int(y.L / 1.5) + 1)]]; slut(h)
# low white enclosures in front: the roofed bin yard, the walls beside the café
WB = B(.60, .60, .585); h, F = rab('162, den lave gård', [(501.2, -18.7), (508.9, -16.0), (507.1, -10.9), (499.5, -13.6)], 1.75, (.56, .56, .545)); [(y.rect(0, y.L, 0, .55, (.26, .25, .235), .015), y.box(-.1, y.L + .1, 1.75, 2.05, (.075, .06, .052), .1, 0), [y.rect(0, y.L, z, z + .012, (.44, .44, .43), .012) for z in (.75, .95, 1.15, 1.35, 1.55)]) for y in F]; h.lid(P_([(501.2, -18.7), (508.9, -16.0), (507.1, -10.9), (499.5, -13.6)]), 2.03, (.17, .115, .10), True); slut(h)
mu('162, den hvide mur mod caféen', [(499.6, -14.4), (494.6, -16.2), (488.3, -18.2)], 1.65, (.56, .56, .545), (.10, .085, .075), .25); mu('162, den hvide mur ved hallen', [(501.4, -18.6), (500.0, -29.6)], 1.65, (.56, .56, .545), (.10, .085, .075), .25)
O4.rail(N + '162, hegnet på taget', [pt(494.0, -35.0), pt(490.0, -36.3)], .1, (.20, .23, .27), 1, 2.0, .05)
halvtag('162, halvtaget ved hallen', lang(B7, (509.0, -77.0), 1.0), lang(B7, (509.0, -77.0), 40.5), 2.6, z=3.35)
# ---- the doctors' and hairdresser's wing: white brick under two bands of white panels
R7 = [(472.1, -110.9), (491.5, -104.1), (488.3, -94.8), (492.6, -93.3), (493.6, -96.3), (491.5, -97.1), (492.8, -100.9), (499.6, -98.4), (500.3, -100.6), (512.1, -96.5), (505.8, -78.2), (507.9, -77.5), (506.3, -72.1), (482.7, -80.4), (484.2, -84.8), (465.4, -91.4)]
h, F = rab('162, lægernes fløj', R7, 3.0, (.55, .54, .515)); h.lid(P_(R7), 4.35, FELT, True)
for i, y in enumerate(F):
    y.rect(0, y.L, 3.0, 4.4, PLT, .05); y.rect(0, y.L, 3.68, 3.71, (.33, .34, .34), .06); y.box(-.04, y.L + .04, 4.33, 4.43, PK, .08, 0); [y.rect(x, x + .02, 3.0, 4.33, (.34, .35, .35), .06) for x in [2.0 * j for j in range(1, int(y.L / 2) + 1)]]; y.rect(0, y.L, 0, .4, (.34, .345, .34), .02)
    if y.L > 9 and i not in (12, 14, 15): bagside(y, 1.1, 2.6)
nn, vv, xx = F[14], F[15], F[12]
[nn.window(x, .75, 2.7, 1.5, 2, 2, W, .09, .05) for x in (17.6, 14.6, 5.4, 2.4)]; doer(nn, 10.0, .05, 2.4, 1.1, W, .05, True); [xx.window(x, .5, 2.7, 3.2, 4, 1, W, .09, .05) for x in (3.0, 8.0, 18.6)]; doer(xx, 13.2, .05, 2.4, 1.6, W, .05, True)
[(vv.window(x, 1.15, 2.9, 4.0, 2, 2, W, .1, .06), vv.box(x - 2.2, x + 2.2, 2.92, 3.02, (.25, .25, .26), .3, 0)) for x in (4.2, 10.6, 16.6)]; nn.label(9.6, 4.0, 4.6, .5, .09, 'Frisørerne Lindholm', '#4a5a78', '#d5d7d6'); xx.label(6.0, 4.0, 3.6, .42, .09, "Østerbro's Fodpleje", '#4a5a78', '#d5d7d6'); slut(h)
halvtag('162, halvtaget ved frisøren', (484.2, -84.8), (465.4, -91.4), 2.4, z=3.15); halvtag('162, halvtaget ved lægerne', (504.6, -72.7), (483.9, -80.0), 2.4, z=3.15)
hk(N + '162, hækken ved lægerne', pt(462.6, -92.4), pt(468.6, -110.0), 2.4, 1.55, (.075, .085, .028), 1801); mu('162, stenkanten ved lægerne', [(461.0, -92.0), (467.0, -110.6)], .4, (.36, .355, .33), None, .3)
# ---- the yellow four-storey tower with its wide pyramid roof behind the hall
GUL7 = B(.50, .375, .200); h, F = rab('Vendsysselvej, det gule hus', [(518.1, -97.5), (533.9, -94.5), (531.0, -78.8), (515.3, -81.8)], 12.4, GUL7); hip(h, [(518.1, -97.5), (533.9, -94.5), (531.0, -78.8), (515.3, -81.8)], [(524.4, -88.2), (524.8, -88.0)], 12.4, 3.4, (.155, .150, .145), 1.6)
for y in F: [y.window(x, 1.0 + 3 * k, 2.4 + 3 * k, 1.5, 2, 1, W, .08, .05) for k in range(4) for x in (2.6, 6.2, 9.8, 13.2)]; [y.box(5.0, 7.6, 3 * k - .1, 3 * k + .9, (.20, .29, .40), 1.3, 0) for k in (1, 2, 3)]
slut(h)
# ---- the forecourt: maples stay from the map; gravel bed, boulders, benches, flagpoles, lamps, planting and the pay-point
h = fri('162, stenene', *(ST7 := ((482.6, -11.2), (478.3, -14.4), (470.6, -13.0), (492.0, -11.9), (488.4, -9.4), (464.4, -11.2))), r=.5)
for i, p in enumerate(ST7): V3.sten(h, [pt(p[0] - .6, p[1]), pt(p[0] + .6, p[1])], 20 + i, .62, ((.27, .20, .17), (.24, .225, .20), (.36, .33, .28))[i % 3])
slut(h); FP = [(464.2, -14.8), (461.6, -16.4), (459.8, -13.6), (457.6, -15.4), (456.6, -12.4)]; h = fri('162, flagstængerne', *FP); [(O4.ror(h, pt(*p), .06, 0, 8.6, HVB, 6), O4.ror(h, pt(*p), .09, 8.6, 8.75, HVB, 6)) for p in FP]; slut(h)
BO = [(467.2, -16.2), (463.2, -19.0)]; h = fri('162, bænkene', *BO, r=.6)
for t, o in BO: kl(h, t - .9, t + .9, o - .4, o + .4, .72, .78, (.27, .25, .22)); [kl(h, t - .9, t + .9, o + d - .14, o + d + .14, .42, .47, (.27, .25, .22)) for d in (-.75, .75)]; [kl(h, t + d - .03, t + d + .03, o - .8, o + .8, .36, .42, (.42, .43, .44)) for d in (-.6, .6)]; [O4.ror(h, pt(t + d, o + e), .03, 0, .72, (.42, .43, .44), 5) for d in (-.6, .6) for e in (-.3, .3)]
slut(h)
LP7 = [(459.2, -40.5), (459.6, -62.0), (478.0, -65.4), (480.5, -52.0), (474.0, -23.6), (493.0, -58.0)]; h = fri('162, lygterne', *LP7)
for p in LP7: O4.ror(h, pt(*p), .055, 0, 3.0, (.20, .22, .24), 6); O4.ror(h, pt(*p), .14, 3.0, 3.45, (.50, .52, .53), 8); O4.ror(h, pt(*p), .4, 3.45, 3.53, (.30, .32, .33), 10)
slut(h); h = fri('162, tavlen', (456.9, -34.2), r=.3); kl(h, 456.6, 457.2, -34.5, -33.9, 0, 2.5, (.10, .125, .15)); kl(h, 456.55, 457.25, -34.55, -33.85, 2.0, 2.7, (.55, .33, .02)); [y.rect(.1, .5, 1.1, 1.8, HVB, .02) for y in (h.face(pt(456.6, -33.9), pt(456.6, -34.5)), h.face(pt(457.2, -34.5), pt(457.2, -33.9)))]; slut(h)
h = fri('162, skabene ved vejen', (458.2, -47.0), (458.3, -49.2), r=.3); kl(h, 457.9, 458.4, -47.6, -46.4, 0, 1.15, (.16, .20, .23)); kl(h, 458.1, 458.5, -49.4, -49.0, 0, .95, (.40, .41, .41)); slut(h)
def tavle(n, p, z, form, tx, fg, bg, vend=False):                                           # road sign on a grey post, readable from both sides
    h = fri(n, p, r=.06); O4.ror(h, pt(*p), .035, 0, z + .35, (.42, .43, .44), 6); A, Z = ((p[0], p[1] - .4), (p[0], p[1] + .4)) if vend else ((p[0] - .4, p[1]), (p[0] + .4, p[1]))
    for y in (h.face(pt(*A), pt(*Z)), h.face(pt(*Z), pt(*A))):
        if form == 'o': [y.poly([(.4 + r_ * math.cos(i * math.pi / 8), z + r_ * math.sin(i * math.pi / 8)) for i in range(16)], c, o) for r_, c, o in ((.33, bg, .045), (.25, HVB if bg[0] > .3 else bg, .055))]; tx and y.label(.4, z, .36, .26, .065, tx, fg, '#f2f2f0' if bg[0] > .3 else '#1b4fa8')
        elif form == 'v': y.poly([(-.02, z - .32), (.82, z - .32), (.4, z + .42)], (.50, .03, .03), .045); y.poly([(.13, z - .23), (.67, z - .23), (.4, z + .24)], HVB, .055); y.rect(.36, .44, z - .15, z + .08, SO5, .065)
        else: y.rect(.02, .78, z - .45, z + .45, bg, .045); y.label(.4, z, .6, .5, .055, tx, fg, '#1b4fa8')
    return h
slut(tavle('162, indkørsel forbudt', (458.9, -56.4), 2.0, 'o', '', '', (.50, .03, .03), True)); slut(tavle('162, indkørselsskiltet', (461.4, -75.4), 1.5, 'o', '', '', (.03, .10, .36), True)); slut(tavle('162, parkeringsskiltet', (461.6, -76.6), 2.7, 'f', 'P', '#ffffff', (.035, .10, .36), True))
KU = (.135, .130, .035); [bk('162, de runde buske %d' % i, t - .45, t + .45, o, .9, 1.0, KU, 1810 + i) for i, (t, o) in enumerate(((457.8, -36.2), (457.9, -38.6), (458.0, -44.0), (458.4, -46.2), (460.0, -62.6), (460.4, -64.4), (460.8, -67.2), (461.2, -70.6), (462.4, -64.6), (468.6, -62.8)))]
[naal(N + '162, søjlecypressen %d' % i, pt(*p), z, 1.15, (.040, .075, .022), 1825 + i, .5, 14) for i, (p, z) in enumerate((((463.5, -66.0), 6.2), ((464.6, -65.7), 5.6), ((477.0, -62.4), 4.4)))]
# pollarded planes: a mottled trunk with short knotted arms
BARK, BARK2 = (.245, .220, .160), (.150, .125, .090)
def stynet(i, t, o, z=4.6):
    h = fri('den stynede platan %d' % i, (t, o), r=.16); p = pt(t, o); [O4.ror(h, p, r_, a, b_, c, 8) for r_, a, b_, c in ((.19, 0, 1.2, BARK2), (.165, 1.2, 2.5, BARK), (.15, 2.5, z - .9, BARK), (.12, z - .9, z, BARK), (.17, z, z + .2, BARK2))]
    for j in range(5):
        a = 1.3 * i + j * 1.26; z0 = z - 1.5 + .28 * ((i + 2 * j) % 4); l_ = .55 + .13 * ((i + j) % 4); D = (math.cos(a), math.sin(a)); E = (p[0] + D[0] * l_, p[1] + D[1] * l_)
        for w_ in ((-D[1] * .1, D[0] * .1, 0), (0, 0, .1)): Q = [(p[0] - w_[0], p[1] - w_[1], z0 - w_[2]), (E[0] - w_[0], E[1] - w_[1], z0 + .42 - w_[2]), (E[0] + w_[0], E[1] + w_[1], z0 + .42 + w_[2]), (p[0] + w_[0], p[1] + w_[1], z0 + w_[2])]; h.quad(Q, BARK); h.quad(Q[::-1], BARK)
        O4.ror(h, E, .13, z0 + .3, z0 + .58, BARK2, 6)
    slut(h)
PLAT = [506.1, 517.2, 527.5, 541.8, 555.5, 560.9, 577.1, 592.3, 608.2, 613.8, 635.2, 646.4, 658.3, 664.3, 685.1, 705.4, 720.4]; [stynet(i, t, -7.9) for i, t in enumerate(PLAT)]; stynet(20, 477.5, -75.2)
LB = (.075, .105, .028); BED = [(502.0, 505.2), (515.4, 519.0), (539.9, 543.8), (554.2, 557.6), (559.6, 562.6), (575.4, 579.0), (590.4, 594.2), (606.6, 609.6), (612.4, 615.0), (633.0, 636.6), (645.2, 648.2), (656.8, 660.0), (662.6, 665.6), (683.4, 687.2), (703.6, 707.4), (718.4, 721.6)]
for i, (a, c_) in enumerate(BED): bk('bedet under platanen %d' % i, a, c_, -8.7, 1.1, .6 + .1 * (i % 3), LB, 1840 + i)
[mu('træsvellerne %d' % i, [(a, -7.45), (c_, -7.45)], .28, (.125, .105, .085), None, .2) for i, (a, c_) in enumerate(((506.6, 519.2), (527.2, 557.8), (561.4, 609.8), (613.2, 636.8), (645.0, 661.6), (664.8, 721.6)))]

# ================= the three blocks of flats, nos. 164-172, 174-182 and 184-192: four storeys of brown and white panels with blue bands
BASE = {'a': [(559.7, -65.5), (570.8, -61.2), (559.5, -24.7), (548.2, -28.3)], 'b': [(578.5, -119.8), (590.3, -116.1), (573.1, -60.4), (561.5, -64.9)]}
SIL = (.36, .375, .39); LGR = (.30, .315, .34); BRM = (.215, .150, .125)
def blok(nr, dt, do_):
    for del_, taarne, nord_ in (('a', (28.1, 10.1), True), ('b', (48.1, 29.1, 10.2), False)):
        R = [(t + dt, o + do_) for t, o in BASE[del_]]; h, F = rab('%s%s' % (nr, '' if nord_ else ', den sydlige del'), R, 12.6, HVB); s_, e_, n_, w_ = F; X = lambda u: e_.L - u
        inde = lambda a, b_, f_: tuple(R[a][i] + (R[b_][i] - R[a][i]) * f_ for i in (0, 1)); mid = lambda f_: tuple((inde(0, 3, f_)[i] + inde(1, 2, f_)[i]) / 2 for i in (0, 1))
        hip(h, R, [mid(.03 if nord_ else .10), mid(.86 if nord_ else .97)], 12.6, 1.7, (.105, .11, .115), .35, (.30, .31, .31))
        for y in (s_, n_, e_): y.rect(0, y.L, 0, .75, SOK7, .03)
        for y, sp in ((n_, 1), (s_, -1)):
            y.rect(0, y.L, .75, 8.9, BRU, .02); y.rect(*((0, 5.0) if sp > 0 else (y.L - 5.0, y.L)), 9.3, 10.6, BRU, .02); [y.rect(0, y.L, z, z + .4, BLA, .035) for z in (3.1, 6.0, 8.9)]; [y.rect(0, y.L, z, z + .015, (.22, .15, .12), .025) for z in (1.95, 4.8, 7.7)]; [y.rect(x, x + .015, 9.3, 12.5, (.40, .41, .41), .03) for x in (2.4, 4.8, 7.2, 9.6)]
            [y.window(2.7 if sp > 0 else y.L - 2.7, 1.9 + 2.9 * k, 3.05 + 2.9 * k, 1.4, 2, 1, W, .1, .05) for k in range(4)]
        n_.label(.9, 4.4, .5, .75, .05, 'Afd. 9', '#7a2a22', '#d9dad8')
        # entrance side: stair towers with pointed gables, small windows
        gr = [0] + sorted(taarne) + [e_.L]
        for i, (a, c_) in enumerate(zip(gr, gr[1:])):
            a_, c2 = a + (2.05 if i else 0), c_ - (2.05 if i < len(gr) - 2 else 0); ende = i in (0, len(gr) - 2); br = lambda u0, u1, z0, z1, c: e_.rect(X(u1), X(u0), z0, z1, c, .02 if c is BRU else .035)
            br(a_, c2, .75, 8.9 if ende else 6.0, BRU); [br(a_, c2, z, z + .4, BLA) for z in ((3.1, 6.0, 8.9) if ende else (3.1, 6.0))]
            if ende: br(a_ if i == 0 else c2 - 3.9, a_ + 3.9 if i == 0 else c2, 9.3, 10.6, BRU)
            else: br(c2 - 2.4 if i % 2 else a_, c2 if i % 2 else a_ + 2.4, 6.4, 7.7, BRU)
            U = ([4.5, 7.1] if i == 0 else [e_.L - 4.5, e_.L - 7.1]) if ende else [a_ + (c2 - a_) * f_ for f_ in (.055, .235, .42, .58, .765, .945)]
            [(e_.window(X(u), 1.9 + 2.9 * k, 3.05 + 2.9 * k, 1.25 if ende and j == 0 else .95, 2 if ende and j == 0 else 1, 1, W, .09, .05)) for j, u in enumerate(U) for k in range(4)]; [e_.rect(X(u) - .4, X(u) + .4, .25, .65, (.05, .055, .06), .04) for u in U[::2]]
        slut(h); NE, SE = R[2], R[1]
        for i, u in enumerate(sorted(taarne)):                                               # x runs from south to north on each tower
            A, Z = lang(SE, NE, e_.L - u - 2.05, 1.0), lang(SE, NE, e_.L - u + 2.05, 1.0); h, q, L, F = O4.hus(N + '%s, trappetårn %s%d' % (nr, del_, i), pt(*A), pt(*Z), 3.2, 12.7, HVB); f = F[0]; sadel(h, q, 0, L, 0, 3.2, 12.7, 1.45, (.105, .11, .115), 'd', HVB, .06, (.36, .37, .37))
            [f.window(L / 2, z, z + 1.35, 1.15, 1, 1, W, .1, .06) for z in (3.6, 6.5, 9.4)]; roer(f, L - .1, 12.4, (.42, .43, .44)); f.rect(L / 2 - .75, L / 2 + .75, .15, 2.5, (.10, .105, .11), .04)
            g0, g1 = L / 2 - 1.0, L / 2 + 1.0; h.slope([f.p(g0 - .15, 2.65, 1.6), f.p(g1 + .15, 2.65, 1.6), f.p(g1 + .15, 3.15, .02), f.p(g0 - .15, 3.15, .02)], (.12, .125, .13)); [f.box(x - .04, x + .04, 0, 2.65, SO5, 1.5, 1.42) for x in (g0, g1)]
            for x in (g0, g1): [h.quad([f.p(x - .012, .1, d), f.p(x + .012, .1, d), f.p(x + .012, 2.6, d), f.p(x - .012, 2.6, d)], SO5) for d in (.3, .6, .9, 1.2)]; [h.quad(Q[::k_], SO5) for k_ in (1, -1) for z in (.3, 1.3, 2.55) for Q in ([f.p(x, z, 0), f.p(x, z, 1.5), f.p(x, z + .05, 1.5), f.p(x, z + .05, 0)],)]; [h.quad(Q[::k_], SO5) for k_ in (1, -1) for d in [.15 * j for j in range(1, 10)] for Q in ([f.p(x, .1, d), f.p(x, .1, d + .02), f.p(x, 2.6, d + .02), f.p(x, 2.6, d)],)]
            slut(h)
        # balcony side: closed glazing between pale posts, brown and grey fronts in an irregular pattern
        h = ny(N + '%s, altansiden %s' % (nr, del_)); y = h.face(pt(*R[3]), pt(*R[0])); L = y.L; m = round(L / 19.2); BR = [4.0, 2.4, 1.6, 1.6, 2.4, 3.6, 3.6] * m; k_ = L / sum(BR); x = 0; y.rect(0, L, 0, 12.6, SIL, .05)
        MO = ('gbgbbbg', 'bggbgbb', 'bgbgbgb', 'ggggbbg')
        for i, b_ in enumerate(BR):
            b2 = b_ * k_
            for k in range(4): z = 2.9 * k; c = {'g': LGR, 'b': BRM}[MO[k][(i + i // 7 * 3) % 7]]; y.rect(x + .1, x + b2 - .1, z + .45 if k else .3, z + 1.7, c, .07); y.window(x + b2 / 2, z + 1.75, z + 3.1, b2 - .3, max(2, round(b2 / .75)), 1, (.52, .53, .53), .06, .09); y.rect(x + .1, x + b2 - .1, z + 3.12, z + 3.3, SIL, .1)
            y.box(x - .07, x + .07, 0, 12.6, (.50, .515, .53), .16, 0); x += b2
        y.box(L - .14, L, 0, 12.6, (.50, .515, .53), .16, 0); [h.block(P_([lang(R[3], R[0], u, -1.4), lang(R[3], R[0], u, -.9), lang(R[3], R[0], u + .5, -.9), lang(R[3], R[0], u + .5, -1.4)]), 12.6, 13.9, (.25, .26, .27)) for u in [6.0 + 9.6 * j for j in range(int(L / 9.6))]]
        h.parts = [Polygon(P_([R[3], lang(R[3], R[0], 0, .1), lang(R[3], R[0], L, .1), R[0]])).buffer(.02)]; slut(h)
blok('164-172', 0, 0); blok('174-182', 52.2, 1.0); blok('184-192', 102.7, 2.1)

# ---- garages: low white sheds with grey doors towards the parking lanes, rusty-brown corrugated roofs, green lamps
RUS, GRD, HG7 = (.255, .160, .115), (.40, .415, .43), (.56, .57, .565)
def garage(n, R, doere, x0=.1, x1=None, z=2.3, lamper=True, hvid=False):                      # R: back left, back right, front right, front left (seen from the back); face 2 looks at Gedservej
    h, F = rab(n, R, z, HG7); h.slope([(*pt(*p), zz) for p, zz in zip([(R[0][0] - .15, R[0][1] - .2), (R[1][0] + .15, R[1][1] - .2), (R[2][0] + .15, R[2][1] + .25), (R[3][0] - .15, R[3][1] + .25)], (z + .02, z + .02, z + .16, z + .16))], RUS); f = F[2]; x1 = x1 or f.L - .1; w = (x1 - x0) / doere
    [y.box(-.05, y.L + .05, z - .12, z + .12, HVB, .12, 0) for y in F]; [y.rect(.2 * i, .2 * i + .02, .1, z - .1, (.44, .45, .45), .015) for y in F for i in range(1, int(y.L / .2))]
    for i in range(doere):
        a, b_ = x0 + i * w + .06, x0 + (i + 1) * w - .06; f.rect(a, b_, .05, z - .22, HG7 if hvid else GRD, .04); f.box(a - .1, a - .02, 0, z - .15, (.36, .40, .45) if not hvid else (.46, .47, .47), .1, 0)
        if hvid: f.rect((a + b_) / 2 - .01, (a + b_) / 2 + .01, .05, z - .22, (.33, .34, .34), .05); f.label(a + .45, 1.75, .14, .16, .05, str(doere - i), '#333333'); f.rect(b_ - .3, b_ - .2, 1.0, 1.15, SO5, .05)
        else: [f.rect(a, b_, q_, q_ + .015, (.30, .31, .33), .05) for q_ in (.45, .85, 1.25, 1.65)]; [f.rect(a + d, a + d + .1, .95, 1.1, SO5, .055) for d in (.25, .42)]
    if lamper: [f.box(x - .22, x + .22, z - .06, z + .12, (.030, .055, .040), .35, .1) for x in (f.L * .25, f.L * .75)]
    slut(h)
garage('162-164, garagerne', [(522.3, -28.1), (539.6, -26.3), (539.1, -21.6), (521.8, -23.4)], 6, x0=.1, x1=17.2)
garage('164-172, skurene', [(567.9, -25.1), (576.6, -25.1), (576.6, -22.5), (567.9, -22.4)], 6, hvid=True, lamper=False); garage('174-182, garagerne', [(576.8, -25.1), (594.3, -25.1), (594.3, -20.4), (576.8, -20.4)], 6)
garage('174-182, garagerne ved nr. 182', [(622.8, -24.9), (640.1, -24.8), (640.1, -20.1), (622.8, -20.1)], 6); garage('184-192, skurene', [(640.3, -24.8), (647.7, -24.8), (647.7, -22.3), (640.3, -22.3)], 5, hvid=True, lamper=False); garage('184-192, garagerne', [(682.6, -24.7), (712.0, -24.8), (712.0, -19.4), (682.6, -19.3)], 18, hvid=True)
# ---- half-sunk waste containers with rounded dark lids
KAS = [(546.6 + 2.15 * i, -9.4) for i in range(4)] + [(603.0, -9.4), (605.2, -9.4), (608.0, -9.9)] + [(651.6, -9.4), (653.8, -9.4), (656.0, -9.4)]
def molok(i, t, o):
    h = fri('affaldsbeholderen %d' % i, (t, o), r=.8); G_ = [(-.62, 0), (-.62, .8), (-.5, 1.12), (-.2, 1.32), (.2, 1.32), (.5, 1.12), (.62, .8), (.62, 0)]; C_ = ((.085, .10, .105), (.05, .055, .058), (.12, .135, .14))
    for a, b_ in zip(G_, G_[1:]): Q = [(*pt(t - 1.0, o + a[0]), a[1]), (*pt(t + 1.0, o + a[0]), a[1]), (*pt(t + 1.0, o + b_[0]), b_[1]), (*pt(t - 1.0, o + b_[0]), b_[1])]; h.quad(Q, C_[i % 2]); h.quad(Q[::-1], C_[i % 2])
    [h.face(pt(t + s_, o + a), pt(t + s_, o - a)).poly([(.62 + (p[0] if s_ * a < 0 else -p[0]), p[1]) for p in (G_ if s_ * a > 0 else G_[::-1])], (.10, .11, .115), .01) for s_, a in ((1, -.62), (-1, .62))]; y = h.face(pt(t + .5, o + .63), pt(t - .5, o + .63)); y.rect(0, 1.0, .35, .8, (.50, .51, .51), .02); slut(h)
[molok(i, *p) for i, p in enumerate(KAS)]
slut(tavle('skolebørn', (671.0, -6.7), 2.6, 'v', '', '', None)); slut(tavle('30-zonen', (701.0, -6.7), 2.5, 'f', '30', '#ffffff', (.035, .10, .36))); slut(tavle('20 km', (646.4, -6.9), 2.3, 'o', '20', '#1a1a1a', (.50, .03, .03)))
h = fri('busstoppet', (565.4, -6.8)); O4.ror(h, pt(565.4, -6.8), .05, 0, 2.6, (.24, .26, .28), 8); kl(h, 565.0, 565.8, -6.86, -6.74, 2.6, 3.15, (.10, .11, .12)); y = h.face(pt(565.8, -6.72), pt(565.0, -6.72)); y.rect(.08, .72, 2.72, 3.1, (.62, .33, .02), .01); y.rect(-.05, .85, 1.0, 1.95, (.62, .33, .02), .0); y.rect(.03, .77, 1.08, 1.45, HVB, .02); y.rect(.03, .77, 1.5, 1.87, HVB, .02); slut(h)
PUL = [(690.0, -13.6), (691.4, -13.8), (692.6, -14.0), (697.6, -11.0)]; h = fri('de røde pæle', *PUL); [(O4.ror(h, pt(*p), .06, 0, 1.0, (.55, .06, .03), 6), O4.ror(h, pt(*p), .065, .6, .75, HVB, 6)) for p in PUL]; slut(h)
LS = [(557.0, -24.0, .5), (610.8, -23.6, .45), (661.0, -21.6, .5)]; h = fri('stenene ved gavlene', *((t, o) for t, o, r_ in LS), r=.4); [V3.sten(h, [pt(t - .5, o), pt(t + .5, o)], 40 + i, r_, (.33, .29, .24)) for i, (t, o, r_) in enumerate(LS)]; slut(h)

# ================= north side: hedges, fences and garden trees; the houses of Godthåbsvej turn their backs to Gedservej
hk(N + 'Godthåbsvej, hækken vest for hjørnet', pt(470.4, 9.5), pt(485.6, 9.5), 1.1, 1.65, (.040, .066, .024), 1870); hk(N + 'Godthåbsvej, hækken om hjørnet', pt(486.4, 10.2), pt(486.8, 40.0), 1.1, 1.6, (.040, .066, .024), 1871)
HN = (.036, .052, .022); hk(N + 'Godthåbsvej 34, hækken', pt(504.4, 10.0), pt(521.4, 9.7), 1.3, 2.1, HN, 1872); hk(N + 'Godthåbsvej 34, hækken mod Godthåbsvej', pt(501.4, 12.4), pt(500.8, 38.0), 1.2, 1.9, HN, 1873)
O4.fence(N + 'Godthåbsvej 36, plankeværket', P_([(521.8, 9.3), (545.2, 8.9)]), 1.5, (.150, .058, .040), .13, .10, 2.3); hk(N + 'Godthåbsvej 38, den lave hæk', pt(546.0, 8.9), pt(563.4, 8.9), 1.0, 1.0, (.042, .070, .024), 1874); O4.rail(N + 'Godthåbsvej 38, hegnet bag hækken', P_([(546.0, 10.2), (563.4, 10.2)]), 1.4, (.30, .25, .18), 2, 2.0, .06)
hk(N + 'Godthåbsvej 40, laurbærhækken', pt(564.0, 9.3), pt(584.0, 9.3), 1.4, 2.0, (.066, .100, .026), 1875); hk(N + 'Godthåbsvej 42, hækken', pt(584.4, 9.4), pt(600.0, 9.4), 1.3, 1.7, (.080, .098, .030), 1876)
[bk(N + 'Godthåbsvej 46, det vilde hegn %d' % i, 600.2 + 5.2 * i, 605.6 + 5.2 * i, 9.6 + .3 * (i % 2), 1.8, 1.9 + .25 * ((i * 2) % 3), ((.075, .095, .028), (.095, .110, .036), (.060, .085, .026))[i % 3], 1880 + i) for i in range(5)]
hk(N + 'Godthåbsvej 50, hækken', pt(626.6, 9.4), pt(668.0, 9.4), 1.4, 2.15, (.062, .078, .026), 1886); hk(N + 'Godthåbsvej 54, hækken', pt(668.4, 9.4), pt(690.0, 9.4), 1.5, 2.4, (.068, .082, .028), 1887)
[bk(N + 'Godthåbsvej 58, det vilde hegn %d' % i, 690.0 + 4.6 * i, 695.0 + 4.6 * i, 9.7 + .4 * (i % 2), 2.6, 2.6 + .4 * ((i * 2) % 3), ((.060, .085, .026), (.095, .098, .034), (.048, .075, .024))[i % 3], 1890 + i) for i in range(6)]; [bk(N + 'Godthåbsvej 58, hegnet mod Godthåbsvej %d' % i, *((718.6, 723.4)), 13.4 + 3.4 * i, 3.2, 2.9 - .2 * i, ((.075, .090, .030), (.055, .080, .026))[i % 2], 1897 + i) for i in range(3)]
TT, SH, SO7 = (.255, .080, .036), (.56, .555, .54), (.030, .036, .060)                        # red tiles, white walls, solar panels
def have(n, A, Z, D, e, r, ax, c, tag, sol=False, lysn=0):
    h, q, L, F = O4.hus('Godthåbsvej ' + n, pt(*A), pt(*Z), D, e, c); f, ri, b, l = F; sadel(h, q, 0, L, 0, D, e, r, tag, ax, c, .4, (.42, .43, .43)); X_ = [L * k for k in ((.2, .5, .8) if L > 10 else (.27, .73))]
    [f.window(x, .9, 2.15, 1.5, 2, 1, W, .08, .05) for x in X_]; bagside(b, .9, 2.1); [y.window(y.L / 2, .9, 2.1, 1.3, 2, 1, W, .08, .05) for y in (ri, l)]
    if ax == 'd' and r > 3: [y.window(y.L / 2, e + .3, e + 1.6, 1.3, 2, 1, W, .08, .05) for y in (f, b)]
    if sol: k = r / (D / 2); [h.slope([f.p(x, e + .7 * k + .06, -.7), f.p(x + 1.0, e + .7 * k + .06, -.7), f.p(x + 1.0, e + (D / 2 - .4) * k + .06, -D / 2 + .4), f.p(x, e + (D / 2 - .4) * k + .06, -D / 2 + .4)], SO7) for x in [1.0 + 1.06 * i for i in range(int((L - 2) / 1.06))]]
    [lys(h, f, L * (i + 1) / (lysn + 1), e, r, D / 2, .5, .8, 1.0) for i in range(lysn)]; skorst(h, f, L * .6 if ax == 's' else L / 2, D / 2 if ax == 's' else D * .4, e + r - .4, e + r + .9, SK_, .6); slut(h)
def udhus(n, R, z, c, top=FELT): h, F = rh('Godthåbsvej ' + n, R, 0, z, c); fladt(h, F, z + .05, (.40, .41, .41), top); slut(h)
MT, GT = (.070, .072, .078), (.125, .125, .125)
have('32', (479.2, 26.5), (486.0, 27.6), 15.2, 2.6, 1.7, 'd', RO, MT); udhus('32, vestfløjen', [(472.5, 30.6), (478.6, 31.7), (476.8, 45.0), (470.0, 43.9)], 2.5, RO)
have('34', (506.8, 20.9), (522.5, 20.9), 8.8, 2.4, 1.9, 's', SH, MT, True); udhus('34, karnappen', rk(514.5, 519.4, 17.3, 20.8), 2.3, SH); udhus('34, garagen', rk(517.6, 523.6, 31.7, 39.0), 2.4, SH); udhus('36, garagen', rk(524.5, 528.3, 24.9, 36.1), 2.4, (.42, .41, .40), HVB)
have('36', (529.5, 30.7), (542.1, 30.7), 8.8, 2.5, 2.1, 's', SH, GT); have('38', (547.7, 29.8), (559.5, 29.8), 9.5, 2.5, 2.1, 's', RO, MT, True); have('42', (567.6, 29.4), (582.0, 29.4), 10.2, 2.5, 2.0, 's', RO, MT, True); have('44', (587.1, 30.5), (602.0, 30.5), 9.0, 2.5, 2.3, 's', RO, GT, False, 4)
h, F = rh('Godthåbsvej 36, udestuen', rk(530.0, 544.2, 26.7, 30.5), 0, 2.2, HVB); fladt(h, F, 2.3, HVB, HVB); [y.rect(.15 + i * 1.2, 1.25 + i * 1.2, .6, 2.05, GLASS, .03) for y in F for i in range(int((y.L - .2) / 1.2))]; slut(h); udhus('42, skuret', rk(564.1, 567.0, 24.5, 30.0), 2.3, (.20, .155, .115))
have('48', (608.6, 26.1), (620.2, 26.1), 13.1, 2.6, 2.3, 'd', RO, GT); udhus('48, skuret', rk(620.8, 623.9, 20.5, 26.5), 2.2, (.22, .20, .17)); have('50', (626.2, 31.1), (640.6, 31.1), 8.4, 2.7, 3.6, 's', B(.42, .165, .085), (.300, .135, .070), False, 2); udhus('50, carporten', rk(643.7, 647.0, 23.0, 38.8), 2.4, (.40, .40, .39), (.42, .43, .43))
have('52', (648.0, 31.0), (658.8, 28.3), 8.7, 2.9, 3.6, 'd', SH, TT); have('54', (668.4, 31.0), (679.4, 28.2), 8.8, 2.9, 3.6, 'd', SH, TT); have('56', (688.0, 31.0), (699.0, 28.2), 8.8, 2.9, 3.6, 'd', SH, TT); have('58', (708.0, 31.1), (719.0, 28.3), 8.8, 2.9, 3.6, 'd', SH, TT)
for n_, A, Z in (('54', (673.6, 23.0), (680.1, 21.3)), ('56', (695.0, 24.9), (700.7, 23.4)), ('58', (713.6, 24.5), (721.1, 22.7))): have(n_ + ', tilbygningen', A, Z, 6.0, 2.6, 2.0, 'd', SH, TT)
[udhus(n_, R, 2.3, (.44, .44, .43), (.36, .37, .37)) for n_, R in (('52, garagen', rk(663.9, 667.3, 26.7, 38.4)), ('54, garagen', rk(683.9, 687.1, 23.1, 38.1)), ('56, garagen', rk(703.9, 706.9, 28.7, 39.3)), ('50, havehuset', rk(638.4, 641.4, 13.2, 16.2)), ('52, havehuset', rk(659.4, 662.0, 11.8, 14.2)))]; udhus('38, det røde skur', rk(560.6, 563.2, 11.4, 14.0), 2.1, (.26, .09, .06), (.24, .10, .07))
[naal(N + 'nåletræet %d' % i, pt(*p), z, w, c, 1910 + i, .85, 11) for i, (p, z, w, c) in enumerate((((535.6, 14.0), 6.0, 2.8, (.036, .062, .032)), ((606.4, 18.4), 11.0, 4.6, (.030, .050, .022)), ((588.0, 24.0), 8.5, 3.4, (.024, .046, .024)), ((651.4, 13.8), 8.4, 4.6, (.034, .054, .026)), ((636.0, 20.0), 6.6, 2.6, (.028, .050, .028))))]
bk('38, blodblommen', 557.4, 559.2, 17.0, 2.2, 3.6, (.085, .028, .032), 1920); bk('38, æbletræet', 548.0, 550.4, 16.0, 2.4, 3.4, (.070, .100, .030), 1921)

# ---- ground: pavement slabs, forecourt, car parks, drives, grass verge
[pl('fortovet syd 162-192, %d' % i, rk(a, c_, -7.3, -4.3), FT, .045) for i, (a, c_) in enumerate(((452.6, 519.4), (526.6, 560.0), (560.0, 610.0), (610.0, 637.0), (644.6, 722.0)))]; [pl('indkørslen %d' % i, rk(a, c_, -9.0, -3.8), ASF, .07) for i, (a, c_) in enumerate(((519.4, 526.6), (637.0, 644.6)))]
pl('162, forpladsen', [(453.0, -7.3), (474.4, -7.3), (470.6, -12.0), (469.6, -19.6), (478.0, -42.0), (474.6, -42.0), (468.4, -24.0), (457.0, -24.0)], (.235, .225, .205), .055); pl('162, stenbedet', [(474.4, -7.3), (506.0, -7.3), (507.6, -10.8), (499.4, -13.6), (488.4, -15.3), (472.6, -20.0), (470.6, -12.0)], GRV, .06); pl('162, flisegangen', [(481.8, -7.2), (483.6, -7.2), (488.6, -15.2), (486.6, -16.0)], FT, .075); pl('162, stenbedet bag muren', [(488.0, -15.0), (499.6, -14.2), (501.4, -18.4), (500.0, -30.0), (494.4, -34.0)], (.20, .195, .18), .05)
pl('162, parkeringspladsen', [(456.6, -24.0), (468.4, -24.0), (474.8, -42.0), (481.0, -43.4), (491.6, -40.0), (493.4, -34.4), (506.2, -71.8), (482.6, -79.8), (484.0, -84.6), (465.0, -91.2), (461.8, -91.0), (458.6, -52.0)], (.115, .115, .117), .055); [pl('162, stenbedet ved Vendsysselvej %d' % i, R, GRV, .075) for i, R in enumerate(([(456.4, -34.0), (458.8, -34.0), (459.6, -53.4), (457.2, -53.8)], [(459.2, -61.6), (463.0, -61.4), (464.0, -74.0), (461.4, -76.0)]))]; [pl('162, bedet midt på pladsen %d' % i, R, GRV, .075) for i, R in enumerate((rk(462.8, 465.4, -67.0, -62.4), rk(475.6, 478.4, -64.0, -61.2)))]
[pl('162, striben %d' % i, [lang((461.0 + a, -28.0 + 2.6 * i * -1.0 + b_), (466.0 + a, -28.0 - 2.6 * i + b_), u, d) for u, d in ((0, 0), (5.0, 0), (5.0, .1), (0, .1))], (.55, .55, .54), .08) for i in range(9) for a, b_ in ((0, 0),)]
pl('164-192, parkeringen', [(507.4, -9.0), (520.0, -7.2), (722.0, -7.2), (720.4, -19.3), (712.0, -19.3), (682.6, -19.2), (661.0, -22.4), (648.0, -22.2), (640.2, -20.0), (622.8, -20.0), (611.6, -23.6), (600.4, -27.2), (594.4, -20.2), (576.8, -20.2), (567.9, -22.3), (559.5, -24.6), (548.2, -28.2), (539.2, -21.4), (521.8, -23.2), (514.8, -23.6), (508.8, -16.0)], (.110, .110, .112), .055)
[pl('p-striben %d' % i, rk(t, t + .1, -12.2, -7.8), (.55, .55, .54), .08) for i, t in enumerate([510.0, 512.6, 528.4, 531.0, 533.6, 536.2, 538.8] + [563.4 + 2.55 * j for j in range(6)] + [580.0 + 2.55 * j for j in range(5)] + [594.6 + 2.6 * j for j in range(3)] + [615.6 + 2.6 * j for j in range(7)] + [667.0 + 2.6 * j for j in range(7)] + [688.0 + 2.6 * j for j in range(6)] + [708.0 + 2.6 * j for j in range(4)])]
[pl('gangstien ved blokken %d' % i, R, FT, .07) for i, R in enumerate(([(558.0, -7.0), (560.6, -7.0), (563.4, -16.0), (561.4, -16.4)], [(610.2, -7.0), (612.6, -7.0), (615.6, -15.4), (613.6, -15.8)], [(660.8, -7.0), (663.0, -7.0), (666.2, -14.6), (664.2, -15.0)]))]; [pl('gangstien langs blokken %d' % i, [(560.9 + a, -24.6 + b_), (562.9 + a, -24.0 + b_), (574.4 + a, -60.0 + b_), (572.4 + a, -60.8 + b_)], FT, .06) for i, (a, b_) in enumerate(((0, 0), (52.2, 1.0), (102.7, 2.1)))]
GRK = (.075, .118, .034); [pl('græsrabatten nord %d' % i, rk(a, c_, 6.1, 9.0), GRK, .05) for i, (a, c_) in enumerate(((506.0, 564.0), (564.0, 640.0), (640.0, 716.0)))]; [pl('rabatten, hjulspor %d' % i, rk(a, c_, 6.1, 6.9), (.115, .105, .075), .06) for i, (a, c_) in enumerate(((566.0, 580.0), (596.0, 612.0), (626.0, 646.0), (700.0, 714.0)))]; [pl('kørebanen nord %d' % i, rk(a, c_, 2.4, 6.1), (.088, .088, .090), .11) for i, (a, c_) in enumerate(((503.6, 560.0), (560.0, 640.0), (640.0, 717.0)))]; pl('162, fortovet ved Vendsysselvej', [(452.8, -24.0), (456.8, -24.0), (457.3, -53.0), (461.6, -76.0), (461.9, -91.4), (467.4, -111.0), (464.4, -112.0), (459.2, -91.0), (457.2, -73.0), (453.8, -51.0)][::-1], FT, .06)
pl('fortovet nord 470-489', rk(470.0, 487.4, 4.3, 9.0), FT, .045)

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
[G6._fri(h) for h in HOUSES if h.parts and ('hæk' in h.name or 'hegn' in h.name or 'plankeværk' in h.name)]
OSM = (614431648, 614429170, 614431207, 614430570, 614427720, 614427581, 614430270, 614429884, 614428096, 614430675, 614428816, 614430388, 614428453, 614429142, 614431352, 614431468, 614431097, 319753896, 319753901, 319753906, 614429385, 492843398, 614430621, 492843399, 614431360, 492843400, 614431639)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
_P = lambda *R: Polygon([pt(*p) for p in R])
PAVED = [(_P((453, -7), (474, -7), (470, -12), (470, -20), (478, -42), (468, -24), (457, -24)), (134, 130, 122)), (_P((474.4, -7), (506, -7), (508, -11), (499, -14), (494, -34), (488, -15.3), (472.6, -20), (470.6, -12)), (84, 84, 86)), (_P((456.6, -24), (468.4, -24), (479, -43), (493.4, -34.4), (506.2, -71.8), (482.6, -79.8), (484, -84.6), (465, -91.2), (461.8, -91), (458.6, -52)), (96, 96, 97)), (_P((507.4, -7), (722, -7), (720.4, -19.3), (682.6, -19.2), (661, -22.4), (640.2, -20), (622.8, -20), (600.4, -27.2), (594.4, -20.2), (567.9, -22.3), (548.2, -28.2), (521.8, -23.2), (508.8, -16)), (94, 94, 95))]
LAWNS = [_P(*rk(504, 716, 4.6, 9.2)), _P(*rk(504, 544, 10.6, 20)), _P(*rk(546, 606, 10.8, 26)), _P(*rk(606, 716, 11.4, 23)), _P((521, -29), (546, -28), (558, -66), (576, -120), (540, -120), (529, -70)), _P((564, -27), (599, -28), (612, -66), (628, -119), (593, -119), (576, -62)), _P((616, -27), (650, -27), (662, -64), (678, -118), (645, -118), (627, -61)), _P((667, -25), (712, -26), (714, -118), (696, -117), (678, -60))]
TREES = {**dict.fromkeys((2321029585, 2321029577, 2321029568, 2321029559, 2321029549, 2321029543, 2321029532, 2321029520, 2321029509, 2321029503, 2321029487, 2321029479, 2321029472, 2321029462, 2321029398, 2321029326, 2321029242, 2321029528, 2321029612, 2321029597, 2321029590, 2321029578, 2321029555, 2321029545), 0), 2321029564: .8}
NYTRAE = [(*pt(*p), s) for p, s in (((589.0, 14.6), 1.35), ((602.0, 15.4), 1.6), ((612.6, 12.6), 1.5), ((685.6, 13.6), 1.3), ((709.0, 14.0), 1.2), ((540.4, 11.2), .5), ((552.4, 21.0), .7), ((578.0, 20.0), .8), ((625.0, 16.0), .8), ((670.0, 18.0), .7), ((723.4, 17.0), 1.0), ((511.0, 14.4), .5), ((697.0, 17.0), .9))]
def _bil(i, t, o, k, j):                                                                 # parked car: square to the road or along it, whichever is nearer to what k and j ask for (the angle counts from north; before 2027 it was mirrored on slanting roads)
    e, a, b_ = pt(t, o), pt(t + 1, o), pt(t, o + 1); v = math.atan2((b_[1] - e[1]) * j + (a[1] - e[1]) * k, (b_[0] - e[0]) * j + (a[0] - e[0]) * k); C_ = [math.atan2(s * (p[0] - e[0]), s * (p[1] - e[1])) for p in (a, b_) for s in (1, -1)]; return (*e, min(C_, key=lambda c: abs(math.atan2(math.sin(c - v), math.cos(c - v)))), 8301 + i * 977)
CARS = [_bil(i, *c) for i, c in enumerate([(t, -10.1, 0, 1 if i % 4 else -1) for i, t in enumerate((511.2, 529.6, 532.2, 534.8, 537.4, 545.0 - 100, 564.7, 567.3, 569.8, 572.4, 581.3, 583.9, 586.4, 595.9, 598.5, 616.9, 619.5, 622.1, 624.7, 629.9, 668.3, 670.9, 676.1, 678.7, 681.3, 698.4, 710.0)) if t > 500] + [(550.6, -21.4, .3, 1), (598.0, -22.6, .3, 1), (618.0, -22.2, .3, 1), (650.4, -20.6, .3, 1), (672.6, -20.8, .2, 1)]
        + [(463.4, -29.4, 1, .1), (463.4, -34.6, 1, .1), (463.4, -37.2, 1, .1), (463.4, -42.4, 1, .1), (463.4, -45.0, 1, .1), (463.4, -50.2, 1, .1), (467.4, -66.2, .2, 1), (470.2, -65.2, .2, 1), (473.0, -64.4, .2, 1), (482.6, -61.6, .2, 1), (485.0, -60.8, .2, 1), (487.4, -60.0, .2, 1), (468.0, -83.4, .3, 1), (470.8, -82.4, .3, 1), (475.6, -81.0, .3, 1), (481.0, -74.6, .3, 1), (483.8, -73.4, .3, 1), (489.0, -71.6, .3, 1), (491.6, -70.6, .3, 1), (494.4, -69.6, .3, 1), (485.8, -45.4, .3, 1), (488.6, -44.4, .3, 1)]
        + [(507.6, 3.2, 1, 0), (569.0, 5.0, -1, 0), (576.0, 5.0, 1, 0), (598.4, 5.0, 1, 0), (609.0, 5.0, 1, 0), (629.0, 5.0, -1, 0), (643.6, 5.0, 1, 0), (704.0, 5.0, -1, 0)])]
EGNE = unary_union([_P(*rk(500, 723, -26, -4)), _P(*rk(500, 716, .5, 9)), _P((455, -20), (490, -20), (508, -72), (484, -92), (459, -92))])
