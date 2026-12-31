# Frederik VII's Gade from Gedservej to Fromsgade: nos. 5-11 and 6-10, and the corner houses Gedservej 49 and 51.
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Street View only sees the street from its two ends. Guessed: no. 11 behind its hedge, the front of no. 10, window spacing in nos. 5 and 9, all backs.
import math
from shapely.geometry import Polygon, LineString, Point
import gadehuse as G
import oesterbrogade4 as O4
from monradsgade import *
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3)
N = "Frederik VII's Gade "
RB, RB2, RB3 = B(.265, .092, .058), B(.25, .080, .048), B(.285, .092, .054); KO = (.60, .60, .57); BLT = (.052, .055, .060); RO5 = (.225, .178, .155); TG9 = (.30, .10, .052); GRU = (.27, .27, .26)
def om(f, x, z0, z1, w, nx, nz, b=.14): f.box(x - w / 2 - b, x + w / 2 + b, z0 - .14, z0, W, .1, 0); f.box(x - w / 2 - b - .05, x + w / 2 + b + .05, z1 + b, z1 + b + .1, W, .12, 0); f.rect(x - w / 2 - b, x + w / 2 + b, z0, z1 + b, W, .035); f.window(x, z0, z1, w, nx, nz, W, .07, .06)      # painted surround
def tand(f, x0, x1, z): f.rect(x0, x1, z, z + .28, W, .035); [f.box(x0 + .03 + i * .27, x0 + .13 + i * .27, z, z + .28, RB2, .08, 0) for i in range(int((x1 - x0 - .05) / .27) + 1)]; f.box(x0 - .04, x1 + .04, z + .28, z + .4, RB2, .12, 0)

# ================= the corner houses on Gedservej: two mirrored brick houses with a tall gable and a bay
def hjoerne(n, a, b_, D, sp, roof, drm):                                                 # sp: the tall gable stands to the left (north) end
    h, q, L, F = hus(n, a, b_, D, 3.7, RB); f, r, b, l = F; g0, g1 = (0, 4.55) if sp else (L - 4.55, L); m = (g0 + g1) / 2; w0, w1 = (g1, L) if sp else (0, g0)
    sadel(h, q, 0, L, 0, D, 3.7, 4.15, roof, 's', RB, .1); F2 = mur(h, q, g0, g1, 0, D / 2, 0, 5.95, RB); h.parts.pop(); sadel(h, q, g0, g1, 0, D / 2 + .2, 5.95, 2.15, roof, 'd', RB, .14); g = F2[0]; y = l if sp else r; barge(g, g1 - g0, 5.95, 2.15, RB2, ov=.08, o=.1); barge(y, D, 3.7, 4.15, RB2, ov=.08, o=.1)
    sokkel([f, r, b, l, g], .38, GRU); c = m - g0; [om(g, c + s * .72, 4.3, 5.85, .95, 2, 3) for s in (-1, 1)]; g.poly([(c + .36 * math.cos(t), 7.05 + .36 * math.sin(t)) for t in [i * math.pi / 8 for i in range(16)]], W, .04); g.poly([(c + .25 * math.cos(t), 7.05 + .25 * math.sin(t)) for t in [i * math.pi / 8 for i in range(16)]], GLASS, .06)
    BY = [f.p(m + u, 0, o)[:2] for u, o in ((-1.55, 0), (-1.0, .62), (1.0, .62), (1.55, 0))]; h.parts.append(Polygon(BY)); M = f.p(m, 0, .02)[:2]
    for i in range(3):
        e = h.face(BY[i], BY[i + 1]); e.rect(0, e.L, 0, 3.95, RB); e.rect(0, e.L, 0, .38, GRU, .02); (om(e, e.L / 2, 1.2, 3.05, 1.35, 2, 1 if not sp else 3) if i == 1 else om(e, e.L / 2, 1.2, 3.05, .36, 1, 1 if not sp else 3, .1)); tand(e, 0, e.L, 3.5); e.box(-.12, e.L + .12, 3.92, 4.02, (.58, .60, .62), .2, 0); h.slope([(*e.p(-.1, 0, .2)[:2], 4.02), (*e.p(e.L + .1, 0, .2)[:2], 4.02), (*M, 4.14), (*M, 4.14)], ZK)
    x = (w0 + w1) / 2; om(f, x, 1.3, 3.0, 1.6, 2, 3 if sp else 1); tand(f, w0 + .1, w1 - .1, 3.3); gkv(h, f, x, 4.1, 1.5, 1.45, .4, 2.6, drm, roof, 1.15, 4.25, 5.45, 3 if sp else 1, 3 if sp else 1, -.35, W); roer(f, g1 + .05 if sp else g0 - .05, 3.6); bagside(b)
    return h, q, L, f, r, b, l, y
h, q, L, f, r, b, l, y = hjoerne('Gedservej 49', (592.2, -844.35), (591.5, -852.6), 8.7, False, BLT, (.07, .05, .045))
roer(y, 2.15, 5.9); y.window(4.1, 4.15, 5.6, .95, 1, 1, W, .08, .05); baenk(y, 4.1, 4.15, .95, RB2); doer(y, 6.0, .75, 2.75, .95, (.10, .055, .035), .06, True); [y.box(5.3 - i * .28, 6.75 + i * .1, 0, .75 - i * .25, (.40, .40, .39), .55 + i * .3, 0) for i in range(3)]; y.rect(2.6, 3.4, .1, .42, (.05, .05, .052), .06)
h.slope([y.p(4.75, 2.85, 1.35), y.p(7.3, 2.85, 1.35), y.p(7.3, 3.3, .02), y.p(4.75, 3.3, .02)], BLT); y.box(4.75, 7.3, 2.72, 2.85, (.13, .085, .055), 1.35, 1.25)
for x in (4.95, 7.1): y.box(x - .05, x + .05, .8, 2.75, (.13, .085, .055), .1, 0); a, c = y.p(x, 1.6, .1), y.p(x, 2.75, 1.25); u = [(a[0], a[1], a[2] - .06), (c[0], c[1], c[2] - .06), (c[0], c[1], c[2] + .06), (a[0], a[1], a[2] + .06)]; h.quad(u, (.13, .085, .055)); h.quad(u[::-1], (.13, .085, .055))
slut(h)
h, q, L, f, r, b, l, y = hjoerne('Gedservej 51', (590.1, -863.8), (589.4, -872.1), 9.1, True, BLT, (.46, .47, .48)); W_ = y.L; roer(y, W_ - 1.75, 5.9)
buet(y, W_ - 5.0, 4.6, 6.1, .85, 2, 3, W, .1, 6, .05); buet(y, W_ - 5.1, .45, 3.0, .95, 1, 1, W, .1, 6, .04); doer(y, W_ - 5.1, .45, 2.75, .88, W, .06); rude(y, W_ - 5.1, 1.75, 2.6, .6, 3, 2, W, .09); y.box(W_ - 5.8, W_ - 4.4, 0, .4, (.38, .37, .35), .45, 0); y.label(W_ - .75, 3.35, .75, .16, .05, 'Gedservej', '#ffffff', '#1a2440'); slut(h)
h = ny('Gedservej 51, stakittet'); C = [(590.0, -864.0), (587.4, -864.2), (587.05, -872.7)]
for u, v in list(zip(C, C[1:])) + [(c, a) for a, c in zip(C, C[1:])]:
    g = h.face(u, v); [g.rect(0, g.L, z, z + .08, W, .02) for z in (.28, .8)]; [g.rect(i * .13 + .02, i * .13 + .095, .1, 1.0, W, .035) for i in range(int(g.L / .13))]; [g.box(x - .07, x + .07, 0, 1.12, W, .06, -.06) for x in [i * g.L / max(1, round(g.L / 2)) for i in range(max(1, round(g.L / 2)) + 1)]]
h.parts = [LineString(C).buffer(.05)]; slut(h)
[busk('Gedservej 51, busken %d' % i, a, c, w, z, k, 90 + i) for i, (a, c, w, z, k) in enumerate((((589.0, -865.2), (588.9, -866.0), 1.2, 2.3, (.06, .10, .03)), ((588.6, -868.2), (588.4, -870.6), 1.3, 1.5, (.05, .10, .035)), ((592.0, -863.55), (596.0, -863.9), .6, 1.1, (.08, .09, .03)), ((599.6, -864.5), (601.2, -864.7), 1.2, 2.6, (.05, .09, .028)), ((596.8, -863.9), (598.6, -864.1), .7, 1.9, (.09, .085, .03))))]
def ensrettet(n, a, c):                                                                  # one-way sign on a low frame; the arrow points from c towards a when seen from outside
    h = ny(n)
    for p in (a, c): post(h, p, .035, 0, 1.0, ZN, 6)
    g = h.face(a, c); L = g.L; g.rect(-.05, L + .05, .55, .98, W, .05); g.rect(-.02, L + .02, .58, .95, (.02, .10, .42), .06); return h, g
for n, a, c, s in (("Gedservej 51, ensrettet", (587.3, -863.2), (587.2, -864.6), 1), ("Gedservej 49, ensrettet", (588.9, -852.6), (588.8, -854.0), -1)):
    h, g = ensrettet(n, a, c); L = g.L; X = (lambda x: x) if s > 0 else (lambda x: L - x); P_ = lambda Z: g.poly(Z if s > 0 else Z[::-1], W, .07); P_([(X(.05), .765), (X(.24), .62), (X(.24), .91)]); P_([(X(.24), .72), (X(L - .04), .72), (X(L - .04), .81), (X(.24), .81)]); g.label(L / 2 + s * .12, .765, .85, .15, .08, 'Ensrettet', '#ffffff', '#0b2f8a'); x = L / 2; g.rect(x - .19, x + .19, .14, .5, (.02, .10, .42), .05); [G._ring(g, x + o, .27, .075, W, .06) for o in (-.09, .09)]; h.parts = [LineString([a, c]).buffer(.05)]; slut(h)
h = ny('Gedservej 51, brandhanen'); O4.ror(h, (587.0, -863.4), .11, 0, .72, (.42, .03, .025)); O4.ror(h, (587.0, -863.4), .15, .5, .62, (.42, .03, .025)); h.parts = [Point(587.0, -863.4).buffer(.1)]; slut(h)
h = ny('Gedservej 49, stolperne'); PO = [(589.3, -845.2), (589.2, -847.3), (589.1, -849.4), (589.0, -851.4), (589.7, -854.0), (591.2, -854.2)]; [O4.ror(h, p, .07, 0, 1.0, (.17, .145, .105)) for p in PO]; h.parts = [Point(p).buffer(.07) for p in PO]; slut(h); plade('Gedservej 49, gruset', [(589.0, -844.4), (588.6, -853.9), (591.6, -854.2), (592.4, -844.4)], .05, (.20, .20, .20)); busk('Gedservej 49, busken', (590.2, -846.2), (590.1, -847.6), 1.2, 1.7, (.07, .085, .03), 97); busk('Gedservej 49, den lille busk', (590.0, -852.0), (590.0, -852.0), .7, 1.1, (.05, .11, .03), 98)

# ================= north side (fronts from west to east)
SPD = (.045, .13, .06)
def spande(n, P_):
    h = ny(n); h.parts = []
    for p in P_: u = [(p[0] + a, p[1] + c) for a, c in ((-.28, -.3), (.28, -.3), (.28, .3), (-.28, .3))]; h.block(u, .05, 1.0, SRT, (.045, .05, .05)); h.parts.append(Polygon(u))
    slut(h)
spande('Gedservej 49, spandene', [(601.6 + i * .68, -852.9 - i * .05) for i in range(4)]); plankevaerk(N + '5, plankeværket', [(604.6, -853.4), (618.4, -854.3)], 1.75, (.25, .215, .17), .13)
h = ny(N + '5, skuret'); q = Q((612.2, -848.0), (616.0, -848.3)); F = mur(h, q, 0, 3.8, 0, 3, 0, 2.1, (.33, .31, .27)); fladt(h, F, 2.15, W, FELT); slut(h)
# ---- no. 5: rendered block of two floors with a low roof
h, q, L, F = hus(N + '5', (618.5, -853.25), (630.3, -854.0), 9.0, 5.95, RO5); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.0, 5.95, 1.35, (.10, .105, .11), 's', RO5, .15); [g.rect(0, g.L, 0, .3, (.20, .18, .165), .025) for g in F]; f.box(-.1, L + .1, 5.8, 5.95, (.045, .045, .047), .2, 0)
SB = (.40, .37, .33); [(f.window(x, z0, z1, 1.4, 2, 1, W, .09, .05), baenk(f, x, z0, 1.4, SB)) for x in (2.3, 9.4) for z0, z1 in ((1.25, 2.6), (4.05, 5.4))]; f.window(5.75, 3.5, 4.9, .8, 1, 1, W, .09, .05); baenk(f, 5.75, 3.5, .8, SB); doer(f, 5.75, .3, 2.4, .95, (.10, .055, .035), .06, True); [f.window(x, 1.4, 2.2, .45, 1, 1, W, .07, .05) for x in (4.85, 6.65)]; f.box(4.5, 7.0, 2.5, 2.6, (.10, .10, .10), .75, 0); f.box(5.0, 6.5, 0, .28, (.36, .36, .35), .8, 0); f.window(10.9, .1, .65, .7, 1, 1, W, .06, .05); f.box(3.3, 3.65, 1.3, 1.65, (.30, .31, .32), .14, 0)
f.label(5.75, 2.75, .2, .24, .04, '5', '#ffffff', '#1c2c66'); f.rect(6.95, 7.05, .1, 5.85, (.05, .05, .052), .1); vin(b, (2.0, 5.5, 9.4), 1.1, 2.4, 1.3); vin(b, (2.0, 5.5, 9.4), 4.0, 5.3, 1.3); slut(h)
# ---- no. 9: red brick house with a front gable flush with the wall
h, q, L, F = hus(N + '9', (634.7, -854.6), (641.3, -855.1), 8.0, 3.3, RB2); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.0, 3.3, 4.3, TG9, 's', RB2, .14); F2 = mur(h, q, 1.5, 4.9, 0, 3.9, 0, 5.75, RB2); h.parts.pop(); sadel(h, q, 1.5, 4.9, 0, 4.1, 5.75, 1.45, TG9, 'd', RB2, .2); g = F2[0]; [barge(e, 8.0, 3.3, 4.3, TGL, ov=.1, o=.1) for e in (r, l)]
sokkel([f, r, b, l, g], .35, SOK); g.window(1.7, 4.2, 5.5, 1.1, 2, 3, W, .08, .05); baenk(g, 1.7, 4.2, 1.1, (.24, .09, .05)); [(f.window(x, 1.25, 2.6, 1.2, 2, 3, W, .08, .05), baenk(f, x, 1.25, 1.2, (.24, .09, .05))) for x in (1.15, 5.45)]; doer(f, 3.2, .35, 2.55, .95, (.09, .13, .10), .05, True); f.box(2.5, 3.9, 0, .33, SO, .7, 0); f.label(4.1, 2.2, .2, .2, .04, '9', '#ffffff', '#1c2c66')
vin(r, (2.0, 5.2), 1.3, 2.6, 1.0); vin(r, (4.0,), 4.3, 5.5, 1.0); vin(l, (4.0,), 4.3, 5.5, 1.0); skorst(h, f, 5.4, 4.0, 7.0, 8.4, SK_, .55); roer(f, .08, 3.2); bagside(b); slut(h)
# ---- no. 11: low house behind its hedge
h, q, L, F = hus(N + '11', (644.7, -852.9), (652.4, -853.5), 7.6, 2.7, RB3); f, r, b, l = F; valm(h, q, 0, L, 0, 7.6, 2.7, 1.5, (.46, .17, .075), .3); [vin(f, (1.4, 6.2), 1.1, 2.3, 1.1), vin(l, (2.0, 5.4), 1.1, 2.3, 1.0), vin(r, (3.8,), 1.1, 2.3, 1.2)]; doer(f, 3.8, .15, 2.25, .95, W, .05, True); slut(h)
HK9 = (.060, .092, .030); busk(N + '9, buskene', (632.2, -855.7), (635.8, -856.0), 1.4, 2.3, HK9, 100); hk(N + '11, hækken', (643.2, -857.0), (654.9, -857.8), 1.0, 2.5, (.045, .078, .022), 101); hk(N + '11, hækken øst', (656.7, -857.6), (662.6, -856.7), 1.0, 2.1, (.045, .078, .022), 102)
h = ny(N + '11, lågen')
for u, v in (((655.0, -857.9), (656.5, -857.95)), ((656.5, -857.95), (655.0, -857.9))): g = h.face(u, v); m = g.L / 2; [g.rect(i * .15, (i + 1) * .15 - .015, .05, 1.65 + .28 * math.cos((i * .15 + .075 - m) * 1.9), (.60, .60, .57), .02) for i in range(int(g.L / .15))]; g.rect(0, g.L, .06, 1.6, (.30, .30, .29), .0)
h.parts = [LineString([(655.0, -857.9), (656.5, -857.95)]).buffer(.05)]; slut(h)
plade('Gedservej 49, fortovet', [(591.5, -852.7), (591.4, -855.2), (617.9, -857.0), (618.3, -854.4), (604.6, -853.5), (600.2, -853.3)], .04, (.26, .255, .245)); plade(N + '5, forarealet', [(618.3, -853.1), (617.9, -856.1), (631.9, -857.1), (632.1, -854.0)], .04, STR); plade(N + '9, forarealet', [(637.4, -854.7), (637.2, -857.4), (642.6, -857.9), (642.9, -855.0)], .04, (.20, .195, .185))

# ================= south side (fronts from east to west)
# ---- the garden of no. 6 at the corner: small summer house, brick wall and white gate
h = ny(N + '6, lysthuset'); q = Q((606.6, -864.95), (601.9, -864.55)); L = 4.72; F = mur(h, q, 0, L, 0, 2.2, 0, 2.05, W); f = F[0]; valm(h, q, .3, L - .3, -.1, 2.3, 2.1, 1.35, BLT, .2); [g.rect(i * .16, i * .16 + .012, .1, 2.0, (.36, .36, .35), .03) for g in (F[0], F[3]) for i in range(1, int(g.L / .16) + 1)]; f.rect(2.55, 2.57, .1, 2.0, (.10, .10, .10), .04); slut(h)
MU = B(.33, .18, .12); C = [(614.2, -865.75), (606.6, -864.95)]; h = ny(N + '6, havemuren')
for u, v in (C, C[::-1]): g = h.face(u, v); g.rect(0, g.L, 0, 1.75, MU, .12); g.box(0, g.L, 1.75, 1.85, (.30, .12, .07), .17, -.17)
h.parts = [LineString(C).buffer(.12)]; slut(h); h = ny(N + '6, havelågen')
for u, v in (((615.9, -865.95), (614.2, -865.75)), ((614.2, -865.75), (615.9, -865.95))): g = h.face(u, v); m = g.L / 2; [g.rect(i * .17, (i + 1) * .17 - .015, .05, 1.6 + .5 * math.sqrt(max(0, 1 - ((i * .17 + .085 - m) / m) ** 2)), W, .03) for i in range(int(g.L / .17))]
h.parts = [LineString([(615.9, -865.95), (614.2, -865.75)]).buffer(.08)]; slut(h)
busk(N + '6, buskene ved muren', (607.4, -864.55), (613.4, -865.15), .55, .5, (.055, .11, .03), 103); busk(N + '6, buskene mod vejen', (617.0, -866.4), (622.8, -866.9), .95, 1.25, (.065, .10, .035), 104)
# ---- no. 6: red brick house with a steep roof and a broad red dormer
h, q, L, F = hus(N + '6', (624.3, -868.3), (615.6, -867.6), 9.2, 4.15, RB3); f, r, b, l = F; e6, r6 = 4.15, 5.2; sadel(h, q, 0, L, 0, 9.2, e6, r6, (.27, .10, .060), 's', RB3, .14); [barge(g, 9.2, e6, r6, (.24, .10, .06), ov=.1, o=.08) for g in (r, l)]; dent(f, 0, L, 3.85, RB2, .12, .27); sokkel(F, .3, GRU)
[(f.window(x, 2.0, 3.45, .95, 2, 1, W, .08, .05), baenk(f, x, 2.0, .95, (.24, .09, .05))) for x in (1.35, 4.05, 6.25)]; a, c = 3.3, 7.0; Zt = 6.45; f.rect(a, c, 4.75, Zt, (.30, .075, .05), -.55); [f.window(x, 4.95, 6.2, .85, 1, 1, W, .08, -.5) for x in (a + .6, c - .6)]
for x, s in ((a, 1), (c, -1)): u = [f.p(x, 4.7, -.55), f.p(x, Zt, -.55), f.p(x, Zt, -2.2)]; h.quad(u + [tuple((i + j) / 2 for i, j in zip(u[0], u[2]))], (.30, .075, .05)); h.quad((u + [tuple((i + j) / 2 for i, j in zip(u[0], u[2]))])[::-1], (.30, .075, .05))
h.slope([f.p(a - .15, Zt, -.35), f.p(c + .15, Zt, -.35), f.p(c + .15, Zt + .35, -2.5), f.p(a - .15, Zt + .35, -2.5)], (.20, .205, .21)); f.box(a - .15, c + .15, Zt - .08, Zt + .03, (.55, .56, .57), -.33, -.5)
skorst(h, f, 6.4, 4.2, 8.6, 10.2, SK_, .75); bagside(b); bagv(h, q, 2.6, 6.8, 9.2, 12.2, 2.7, 1.2, RB3, TGL); roer(f, L - .08, 3.8); slut(h)
h = ny(N + '6, udhuset'); q = Q((615.5, -869.9), (612.4, -869.7)); F = mur(h, q, 0, 3.1, 0, 4.6, 0, 2.35, RB3); fladt(h, F, 2.4, (.10, .10, .10), FELT); q = Q((615.0, -877.1), (611.5, -876.9)); F = mur(h, q, 0, 3.5, 0, 7.8, 0, 2.4, (.26, .22, .17)); sadel(h, q, 0, 3.5, 0, 7.8, 2.4, 1.3, BOL, 'd', (.26, .22, .17), .1); slut(h)
# ---- no. 8: white house with a steep black roof
h, q, L, F = hus(N + '8', (640.7, -867.4), (631.4, -866.7), 9.6, 4.15, HV); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.6, 4.15, 5.9, BLT, 's', HV, .1); [barge(g, 9.6, 4.15, 5.9, (.07, .072, .078), ov=.08, o=.08) for g in (r, l)]; sokkel(F, .3, SO); BR8 = (.17, .10, .06); f.box(0, L, 3.95, 4.12, W, .1, 0)
[(rude(f, x, 1.85, 3.5, .95, 2, 5, W, .05), f.window(x, .32, .9, .75, 2, 1, W, .07, .05)) for x in (2.2, 5.6, 7.7)]; doer(f, 3.9, .8, 3.0, .95, (.05, .08, .07), .05, True); f.box(3.2, 4.6, 0, .75, (.36, .36, .35), .7, 0); f.box(3.2, 4.6, 0, .38, (.36, .36, .35), 1.0, 0); f.label(4.75, 2.6, .2, .2, .04, '8', '#ffffff', '#1c2c66')
f.rect(4.9, 6.1, 4.65, 6.2, ZK, -.45); f.window(5.5, 4.85, 6.0, .85, 2, 2, W, .08, -.4)
for x in (4.9, 6.1): u = [f.p(x, 4.6, -.45), f.p(x, 6.2, -.45), f.p(x, 6.2, -1.75)]; h.quad(u + [tuple((i + j) / 2 for i, j in zip(u[0], u[2]))], ZK); h.quad((u + [tuple((i + j) / 2 for i, j in zip(u[0], u[2]))])[::-1], ZK)
h.slope([f.p(4.78, 6.2, -.25), f.p(6.22, 6.2, -.25), f.p(6.22, 6.45, -2.0), f.p(4.78, 6.45, -2.0)], ZK)
# the west gable is the house's right side seen from the road
[rude(r, x, 1.35, 3.6, .95, 2, 5, BR8, .05) for x in (2.9, 4.8)]; [r.rect(x - .55, x + .55, 1.3, 3.68, W, .03) for x in (2.9, 4.8)]; [(rude(r, x, 5.0, 6.2, 1.0, 2, 2, BR8, .05), baenk(r, x, 5.0, 1.0, (.33, .33, .33))) for x in (2.9, 4.8, 6.7)]; rude(r, 4.8, 7.6, 8.45, 1.0, 2, 2, BR8, .05); baenk(r, 4.8, 7.6, 1.0, (.33, .33, .33)); r.box(3.75, 3.95, 3.0, 3.3, BL_, .16, 0)
vin(l, (3, 6), 1.8, 3.2, 1.0); vin(l, (3, 6), 5.0, 6.2, 1.0); bagside(b); bagv(h, q, 6.0, 9.8, 9.6, 19.6, 2.8, 1.4, HV, BOL); [roer(f, x, 4.0) for x in (6.65, .08)]; slut(h)
mur_(N + '8, muren', [(631.0, -867.0), (625.6, -866.7)], 1.25, .22); spande(N + '8, spandene', [(642.0 + i * .75, -867.5) for i in range(3)])
# ---- no. 10: long grey building with a flat roof
G10 = (.215, .225, .235); h, q, L, F = hus(N + '10', (653.1, -868.4), (648.4, -868.0), 20.6, 5.9, G10); f, r, b, l = F; fladt(h, F, 6.0, W, (.42, .43, .44)); [g.box(-.12, g.L + .12, 5.72, 6.05, W, .18, 0) for g in F]; sokkel(F, .25, SO)
f.window(2.35, 3.7, 4.95, 1.9, 3, 1, W, .08, .05); f.rect(.95, 3.75, .05, 2.35, (.40, .41, .41), .04); [f.rect(1.0, 3.7, .3 + i * .3, .315 + i * .3, (.22, .22, .22), .05) for i in range(7)]; r.window(.95, 1.15, 2.3, .95, 1, 1, W, .1, .05); doer(r, 2.6, .1, 2.2, .95, W, .05, True); vin(r, (5.2, 8.4, 11.6), 1.1, 2.3, 1.3); vin(r, (1.6, 5.2, 8.4, 11.6, 16), 3.8, 5.0, 1.3); vin(l, (4, 8, 12, 16), 1.1, 2.3, 1.3); vin(l, (4, 8, 12, 16), 3.8, 5.0, 1.3); f.label(4.2, 2.6, .26, .2, .04, '10', '#ffffff', '#1c2c66'); f.box(4.3, 4.45, 2.9, 3.1, (.5, .5, .48), .16, 0); vin(b, (2.3,), 3.8, 5.0, 1.5)
slut(h); h = ny(N + '10, baghuset'); q = Q((647.2, -881.8), (643.3, -881.5)); F = mur(h, q, 0, 3.9, 0, 6.7, 0, 2.8, G10); fladt(h, F, 2.85, W, FELT); F[0].rect(.6, 3.2, .05, 2.2, W, .04); slut(h)

gx = lambda y, o: (580.3 + (y + 858.1) * (.0796 if y < -858.1 else .0772) + o, y)                                 # beside Gedservej's centre line
plade('Gedservej 49, fliserne', [gx(-844.4, 4.7), gx(-855.6, 4.7), (591.5, -856.4), (591.6, -854.2), (588.6, -853.9), (589.0, -844.4)], .045, FLI); plade('Gedservej 51, fliserne', [gx(-863.2, 4.7), gx(-873.0, 4.7), (587.1, -873.0), (587.4, -864.2), (590.0, -864.0), (590.0, -863.0)], .045, FLI)
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (614429767, 614429932, 614428644, 614431038, 614427953, 614430727, 614428132, 614429290, 614429481, 614431669)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
PAVED = [(Polygon([(641.2, -867.2), (648.3, -867.8), (647.2, -882.0), (640.0, -882.0)]), ASP), (Polygon([(653.2, -868.2), (658.4, -868.6), (657.4, -884.0), (652.0, -884.0)]), ASP)]; LAWNS = []; NYTRAE = [(658.6, -853.6, 1.05), (664.6, -852.4, 1.25), (671.6, -853.2, 1.0)]
