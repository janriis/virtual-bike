# Gedservej from Oesterbrogade to Fromsgade, east side: nos. 5-25, 35-47 and 53-63 (nos. 27-33 are in monradsgade.py, nos. 49 and 51 in frederik7.py).
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Guessed: all backs and gardens, and the north front of no. 5. A lorry hides the middle of no. 5 on Street View.
import math
from shapely.geometry import Polygon, LineString, Point
import gadehuse as G
import oesterbrogade4 as O4
from frederik7 import *
CL_ = [(575.8, -914.6), (580.3, -858.1), (582.6, -828.2), (587.7, -762.7), (607.6, -622.2)]
def gx(y, o):                                                                           # beside the road's centre line
    for (x0, y0), (x1, y1) in zip(CL_, CL_[1:]):
        if y <= y1 or y1 > -623: return x0 + (x1 - x0) * (y - y0) / (y1 - y0) + o, y
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3)
N = 'Gedservej '
OT, BT_, DTG = (.42, .150, .062), (.20, .115, .075), (.075, .070, .066); R7, R9, R11, R21, R23 = B(.235, .098, .062), B(.29, .112, .058), B(.225, .100, .066), B(.262, .086, .048), B(.27, .092, .052); SB_ = (.23, .09, .05)
SHO = (.30, .115, .062)
def nr(f, x, z, t, w=.24): f.label(x, z, w, .18, .06, t, '#ffffff', '#1c2c66')
def V(f, X, z0, z1, w, nx=2, nz=3, fr=W, sb=SB_): [(f.window(x, z0, z1, w, nx, nz, fr, .07, .05), baenk(f, x, z0, w, sb)) for x in X]
def kaelder(f, X, z0=.12, z1=.5, w=.8, nx=2): [f.window(x, z0, z1, w, nx, 1, W, .06, .05) for x in X]
def halvvalm(h, F, e, zh, pk, roof, c, ov=.18, trim=None):                              # gable to the street with the top cut off by a small hip, front and back
    f, r, b, l = F; L, D = f.L, r.L; m = L / 2; k = (pk - e) / m; u = (zh - e) / k; hd = (pk - zh) * .95
    for g in (f, b): g.poly([(0, e), (L, e), (L - u, zh), (u, zh)], c)
    for s in (0, 1):
        X = (lambda x: x) if s == 0 else (lambda x: L - x); P = [f.p(X(-ov), e - k * ov + .04, ov), f.p(X(u), zh + .04, ov), f.p(m, pk + .04, -hd), f.p(m, pk + .04, hd - D), f.p(X(u), zh + .04, -D - ov), f.p(X(-ov), e - k * ov + .04, -D - ov)]
        h.slope([P[0], P[1], P[4], P[5]], roof); h.slope([P[1], P[2], P[3], P[4]], roof)
    for g in (f, b):
        a, c_, t = g.p(u - .05, zh, ov + .12), g.p(L - u + .05, zh, ov + .12), g.p(m, pk + .05, -hd); h.slope([a, c_, t, tuple((i + j) / 2 for i, j in zip(t, a))], roof); g.box(u - .1, L - u + .1, zh - .12, zh + .02, trim or SB_, ov + .13, 0)
        for s in (0, 1):
            X = (lambda x: x) if s == 0 else (lambda x: L - x); Z = [(X(-ov), e - k * ov - .16), (X(u), zh - .16), (X(u), zh + .05), (X(-ov), e - k * ov + .05)]; g.poly(Z if s == 0 else Z[::-1], trim or SB_, ov + .01)
            x0, x1 = (-.05, .55) if s == 0 else (L - .55, L + .05); [g.box(x0, x1, e - .42 + i * .14, e - .29 + i * .14, trim or c, .05 + i * .05, 0) for i in range(3)]         # brick returns at the eaves

# ---- no. 5: the lamp shop Lysstudiet, low with a grey metal front above the windows
H5 = (.62, .62, .605); MET = (.185, .20, .24); h, q, L, F = hus(N + '5', (612.8, -629.3), (610.4, -646.6), 13.6, 4.75, H5); f, r, b, l = F; fladt(h, F, 4.75, MET, FELT); sokkel(F, .5, (.030, .031, .034))
for g, x1 in ((f, L), (l, 13.6)):
    g.box(-.06 if g is f else 0, x1 + (.06 if g is f else .0), 2.35, 4.85, MET, .3, 0); [g.rect(0, x1, z, z + .035, (.17, .18, .21), .31) for z in (3.05, 3.55, 3.8, 4.05)]; g.box(0, x1, 4.8, 4.9, (.20, .21, .23), .34, .1)
f.rect(.35, 11.0, 2.05, 2.36, (.50, .505, .50), .06); [f.rect(.35 + i * .2, .36 + i * .2, 2.05, 2.36, (.30, .30, .30), .07) for i in range(53)]
for x0, x1 in ((.4, 3.0), (3.1, 5.7), (5.8, 8.2), (8.3, 10.9)):
    f.rect(x0, x1, .5, 2.05, (.42, .43, .44), .04); f.rect(x0 + .06, x1 - .06, .56, 2.0, (.075, .070, .060), .05); [f.rect(x0 + .1, x1 - .1, z, z + .03, (.30, .28, .24), .055) for z in (.95, 1.4)]
import random as _r; R5 = _r.Random(5)
for x0, x1 in ((.5, 2.9), (3.2, 5.6), (5.9, 8.1), (8.4, 10.8)):                          # lamps and boxes behind the glass
    for i in range(11):
        x = x0 + .15 + (x1 - x0 - .3) * i / 10; z = R5.choice((.6, .98, 1.43)); w, t = R5.uniform(.07, .13), R5.uniform(.16, .34); c = R5.choice(((.62, .62, .58), (.18, .34, .48), (.55, .56, .57), (.70, .52, .22), (.10, .10, .11), (.60, .58, .50))); f.rect(x - w, x + w, z, z + t, c, .06)
    for i in range(3): x = R5.uniform(x0 + .3, x1 - .3); f.poly([(x - .05, 1.72), (x + .05, 1.72), (x + .14, 1.55), (x - .14, 1.55)], (.95, .80, .48), .065); f.rect(x - .008, x + .008, 1.72, 2.0, (.4, .4, .4), .06)
f.window(13.4, .75, 2.15, 2.5, 2, 1, W, .09, .05); f.rect(15.75, 17.05, .1, 2.35, W, .04); doer(f, 16.6, .1, 2.25, .95, W, .06); f.rect(16.3, 16.9, 1.25, 1.95, (.05, .055, .06), .1); f.label(16.6, 1.6, .32, .5, .11, '5', '#ffffff', '#20262c')
h.block([q(3.5, 2.6), q(6.4, 2.6), q(6.4, 6), q(3.5, 6)], 4.75, 6.0, (.33, .33, .325), (.2, .2, .2)); l.rect(1.0, 3.6, .55, 2.05, (.05, .055, .06), .05); vin(r, (4, 8, 11.5), 1.1, 2.1, 1.2); f.box(11.3, 11.65, 2.7, 2.85, W, .5, .3); slut(h, ('Lysstudiet', 'shop', 'lighting', f.p(5.6, 0, 2)[:2]))
h = ny(N + '5, baghuset'); q = Q((627.9, -632.2), (626.0, -648.4)); F = mur(h, q, 0, 16.3, 0, 13.5, 0, 3.6, (.40, .33, .27)); fladt(h, F, 3.65, (.3, .3, .3), FELT); vin(F[2], (2, 5, 8, 11, 14), 1.0, 2.2, 1.3); slut(h)

# ---- nos. 7, 9 and 11: three brick houses of the same kind, gable to the road with a cut-off top
def trio(n, a, b_, D, e, zh, pk, c, roof, gx_, tx, zg, zt, top2, sk, trim):
    h, q, L, F = hus(N + n, a, b_, D, e, c); f, r, b, l = F; halvvalm(h, F, e, zh, pk, roof, c, trim=trim); sokkel(F, .55, sk); V(f, gx_, zg, zg + 1.45, 1.35, 3, 2); V(f, tx, zt, zt + 1.3, 1.45 if len(tx) == 1 else 1.3, 3, 2); kaelder(f, gx_)
    for g in (r, l): vin(g, (2.0, 6.4), zg, zg + 1.3, 1.1); g.box(0, g.L, e - .22, e - .08, SHO, .12, 0); roer(g, .25, e - .1)
    bagside(b, 1.5, 2.8); return h, q, L, F
h, q, L, F = trio('7', (611.7, -649.9), (610.5, -658.9), 9.0, 4.3, 6.8, 7.95, R7, OT, (2.35, 5.5), (3.95,), 1.5, 4.3, True, (.23, .085, .055), SHO); f, r, b, l = F
m = L / 2; h.slope([f.p(m - .42, 7.10, -.04), f.p(m + .42, 7.10, -.04), f.p(m + .30, 7.62, -.56), f.p(m - .30, 7.62, -.56)], (.03, .035, .04)); doer(l, 5.0, .9, 3.0, 1.0, (.10, .055, .035), .06); [l.box(4.3, 5.7, 0, .9 - i * .22, (.36, .355, .34), .5 + i * .3, 0) for i in range(4)]; nr(f, .55, 2.6, '7'); slut(h)
h, q, L, F = trio('9', (610.1, -662.5), (608.9, -671.4), 9.0, 4.3, 6.85, 8.1, R9, OT, (2.2, 5.35), (3.8,), 1.55, 4.35, True, (.145, .155, .165), SHO); f, r, b, l = F
skorst(h, f, 6.6, 4.6, 5.6, 8.9, SK_, .7); doer(l, 5.0, .9, 3.0, 1.0, W, .06, True); [l.box(4.3, 5.7, 0, .9 - i * .22, (.36, .355, .34), .5 + i * .3, 0) for i in range(4)]; lys(h, l, 4.4, 4.3, 3.8, 4.45, .45, .8, .95); nr(f, .5, 2.6, '9'); slut(h)
h, q, L, F = trio('11', (608.5, -673.6), (607.3, -682.5), 9.0, 4.3, 6.6, 8.3, R11, BT_, (2.25, 5.15), (2.25, 5.15), 1.6, 4.35, False, (.12, .125, .13), SHO); f, r, b, l = F; skorst(h, f, 3.0, 4.8, 7.4, 9.1, SK_, .7); nr(f, .6, 2.7, '11'); doer(l, 5.0, .7, 2.8, 1.0, (.12, .06, .04), .06); slut(h)
hv = [(611.0, -650.2), (609.6, -660.6)]; O4.fence(N + '7, stakittet', hv, .85, W, .15, .09, 2.2); O4.rail(N + '9, trådhegnet', [(608.7, -663.0), (607.6, -671.8)], .95, (.16, .19, .16), 3, 2.0, .03); busk(N + '9, buskene', (609.0, -663.4), (608.1, -670.8), .8, .75, (.060, .092, .030), 201); hk(N + '11, hækken', (607.2, -673.9), (606.2, -682.4), .8, 1.35, (.050, .085, .026), 202)
h = ny(N + '7, garagen'); q = Q((619.9, -659.9), (619.2, -664.0)); F = mur(h, q, 0, 4.1, 0, 5.6, 0, 2.5, (.42, .42, .41)); fladt(h, F, 2.55, W, FELT); F[0].rect(.7, 3.4, .05, 2.15, W, .04); [F[0].rect(.75, 3.35, .25 + i * .24, .27 + i * .24, (.4, .4, .4), .05) for i in range(8)]; slut(h)

# ---- no. 19: grey roughcast house with a bay
RP = (.36, .355, .335); h, q, L, F = hus(N + '19', (606.5, -686.4), (605.5, -694.2), 8.6, 3.45, RP); f, r, b, l = F; halvvalm(h, F, 3.45, 5.95, 7.1, OT, RP, trim=W); sokkel(F, .5, (.10, .105, .11)); V(f, (2.8, 4.2), 4.0, 5.35, 1.0, 2, 2, W, (.30, .30, .29)); V(f, (1.8,), 1.3, 2.75, 1.05, 2, 2, W, (.30, .30, .29)); kaelder(f, (1.8,))
karnap(h, f, [(3.4, 0), (3.95, .75), (5.75, .75), (6.3, 0)], 3.2, RP, (.30, .32, .34), [(1.3, 2.75)], .35, 3, (.44, .45, .46), W, 1.5); skorst(h, f, 5.6, 4.6, 5.6, 7.9, (.33, .33, .32), .6); doer(l, 5.2, .5, 2.6, .95, W, .06, True); vin(r, (2.2, 6.0), 1.3, 2.6, 1.1); vin(l, (2.0,), 1.3, 2.6, 1.0); bagside(b); nr(f, 2.75, 2.2, '19'); slut(h)
plankevaerk(N + '19, plankeværket', [(606.6, -686.2), (606.9, -683.4)], 1.7, (.23, .15, .09), .13); busk(N + '19, bedet', (605.2, -687.0), (604.6, -693.6), .7, .55, (.070, .095, .035), 203)

# ---- no. 21: tall brick house with a curved-off gable
h, q, L, F = hus(N + '21', (605.1, -699.1), (603.9, -708.5), 8.5, 4.5, R21); f, r, b, l = F; m = L / 2; e, zb, pk, u = 4.5, 6.5, 9.6, 1.25; PR = [(0, e), (L, e), (L - u, zb), (m, pk), (u, zb)]
for g in (f, b): g.poly(PR, R21)
for s in (0, 1):
    X = (lambda x: x) if s == 0 else (lambda x: L - x); o = .12
    for (xa, za), (xb, zb_) in (((-.28, 4.12), (u, zb)), ((u, zb), (m, pk))):
        h.slope([f.p(X(xa), za + .05, o), f.p(X(xb), zb_ + .05, o), f.p(X(xb), zb_ + .05, -8.5 - o), f.p(X(xa), za + .05, -8.5 - o)], OT)
        for g in (f, b): Z = [(X(xa), za - .24), (X(xb), zb_ - .24), (X(xb), zb_ + .05), (X(xa), za + .05)]; g.poly(Z if s == 0 else Z[::-1], (.15, .06, .038), .13)
sokkel(F, .5, SOK); V(f, (1.85, 6.05), 1.35, 2.85, 1.55, 3, 2); V(f, (1.95, 6.05), 4.4, 5.8, 1.5, 3, 2); kaelder(f, (1.85, 6.05)); f.poly([(m + .30 * math.cos(t), 7.6 + .45 * math.sin(t)) for t in [i * math.pi / 8 for i in range(16)]], W, .04); f.poly([(m + .21 * math.cos(t), 7.6 + .36 * math.sin(t)) for t in [i * math.pi / 8 for i in range(16)]], GLASS, .06)
doer(l, 4.6, .8, 2.95, 1.0, (.09, .06, .04), .06, True); l.box(3.7, 5.5, 3.1, 3.22, (.20, .21, .22), .95, 0); [l.box(3.9, 5.3, 0, .8 - i * .2, (.36, .355, .34), .5 + i * .3, 0) for i in range(4)]; vin(r, (2.2, 6.0), 1.35, 2.7, 1.1); bagside(b, 1.3, 2.6); vin(b, (2.4, 6.2), 4.4, 5.7, 1.1); skorst(h, f, m + 1.0, 4.4, 8.0, 10.2, SK_, .7); nr(f, 3.95, 2.3, '21'); slut(h)
hk(N + '21, hækken', (603.8, -699.4), (602.7, -708.3), .85, 1.15, (.045, .080, .024), 204)

# ---- no. 23: broad symmetrical house with a middle gable and two white dormers
h, q, L, F = hus(N + '23', (602.9, -710.8), (601.3, -722.4), 10.1, 4.25, R23); f, r, b, l = F; mans(h, q, 0, L, 10.1, 4.25, 6.2, 1.0, 8.3, OT, OT, R23, 1.6, .2); m = 5.1
F2 = mur(h, q, 3.1, 7.1, -.06, 5.0, 0, 6.3, R23); h.parts.pop(); sadel(h, q, 3.1, 7.1, -.06, 5.2, 6.3, 2.65, OT, 'd', R23, .14); g = F2[0]; barge(g, 4.0, 6.3, 2.65, (.50, .50, .48), ov=.1, o=.15); sokkel([f, r, b, l, g], .5, (.17, .175, .18))
V(g, (1.25, 2.75), 1.5, 3.05, .95, 2, 2); V(g, (1.25, 2.75), 4.35, 5.8, .95, 2, 2); A_ = [(2.0 + .55 * math.cos(math.pi * i / 10), 6.65 + .55 * math.sin(math.pi * i / 10)) for i in range(11)]; g.poly(A_, W, .04); g.poly([(2.0 + (x - 2.0) * .82, 6.71 + (z - 6.65) * .82) for x, z in A_], GLASS, .06); g.rect(1.97, 2.03, 6.68, 7.15, W, .07); V(f, (1.7, 8.5, 10.4), 1.5, 3.05, 1.0, 2, 2); kaelder(f, (1.7, 8.5, 10.4)); kaelder(g, (1.25, 2.75))
for x in (1.8, 8.55):                                                                    # dormers with a rounded top
    f.rect(x - .7, x + .7, 4.3, 5.75, W, -.35); f.poly([(x + .7 * math.cos(math.pi * i / 8), 5.75 + .28 * math.sin(math.pi * i / 8)) for i in range(9)], W, -.35); f.window(x, 4.5, 5.75, 1.0, 2, 2, W, .07, -.32); f.box(x - .8, x + .8, 5.98, 6.1, (.42, .43, .44), -.2, -1.7)
    for s in (-1, 1): u_ = [f.p(x + s * .7, 4.2, -.35), f.p(x + s * .7, 6.0, -.35), f.p(x + s * .7, 6.0, -1.6), f.p(x + s * .7, 5.1, -1.0)]; h.quad(u_, W); h.quad(u_[::-1], W)
f.box(0, L, 4.05, 4.25, W, .16, 0); [skorst(h, f, x, 5.0, 7.4, 9.5, SK_, .75) for x in (3.2, 8.4)]; vin(r, (2.5, 7.0), 1.5, 3.0, 1.0); vin(l, (2.5, 7.0), 1.5, 3.0, 1.0); [vin(k, (5.0,), 4.4, 5.6, 1.0) for k in (r, l)]; bagside(b, 1.4, 2.8); [roer(f, x, 4.0) for x in (.1, L - .1)]; nr(f, 2.75, 2.5, '23'); slut(h)
O4.rail(N + '23, hegnet', [(601.7, -711.0), (600.2, -722.6)], .9, (.16, .19, .16), 3, 2.0, .03); busk(N + '23, buskene', (602.1, -711.3), (600.7, -722.0), .7, .7, (.055, .09, .03), 205)

# ---- no. 25: rendered grey, a tall gable beside a low wing
P25 = (.40, .40, .385); h, q, L, F = hus(N + '25', (600.8, -728.3), (600.1, -738.7), 9.6, 2.95, P25); f, r, b, l = F; sadel(h, q, 3.0, L, 0, 9.6, 2.95, 2.0, DTG, 's', P25, .15); F2 = mur(h, q, 0, 4.0, -.05, 9.6, 0, 5.0, P25); h.parts.pop(); sadel(h, q, 0, 4.0, -.05, 9.6, 5.0, 1.95, DTG, 'd', P25, .15, W); g = F2[0]
V(g, (1.35, 2.9), 3.6, 4.9, .9, 2, 1, W, (.30, .30, .29)); V(g, (2.1,), 1.1, 2.3, 1.4, 2, 1, W, (.30, .30, .29)); G._ring(g, 2.0, 5.9, .2, (.2, .2, .2), .03); V(f, (4.65, 7.1), 1.05, 2.35, 1.2, 2, 1, W, (.30, .30, .29)); lys(h, f, 7.3, 2.95, 2.0, 4.8, .5, .8, .9); sokkel([f, r, b, l, g], .25, (.18, .18, .18)); doer(f, 9.1, .2, 2.3, .95, W, .05, True); f.box(4.0, L + .1, 2.8, 2.94, W, .2, .1); vin(l, (2, 5), 1.1, 2.3, 1.1); vin(l, (5,), 3.6, 4.8, 1.0); bagside(b); skorst(h, f, 5.2, 4.8, 4.6, 5.9, (.2, .2, .2), .5); nr(f, 8.35, 2.0, '25'); slut(h)
h = ny(N + '25, kantstenen'); C = [(599.4, -728.0), (598.5, -743.6)]
for u, v in (C, C[::-1]): g = h.face(u, v); g.box(0, g.L, 0, .4, (.36, .355, .34), .1, -.1)
h.parts = [LineString(C).buffer(.1)]; slut(h); hk(N + '25, hækken', (600.0, -728.6), (599.4, -738.4), .7, 1.15, (.048, .080, .026), 206); hk(N + '25, den store hæk', (599.4, -738.9), (598.7, -744.2), 1.5, 2.3, (.042, .072, .022), 207)

# ---- nos. 35 and 37/39: two pairs of low town houses with a toothed cornice
def op(f, x, z0, z1, w, nx, fr, sb=(.05, .05, .052)): f.window(x, z0, z1, w, nx, 2, fr, .07, .05); baenk(f, x, z0, w, sb)
def ind(f, x, c, w=.8, z0=.35, z1=2.5, trin=1): doer(f, x, z0, z1, w, c, .06, True); f.box(x - w / 2 - .2, x + w / 2 + .2, 0, z0, (.36, .355, .34), .42, 0)
YB, G35 = B(.62, .43, .13), (.43, .435, .43); h, q, L, F = hus(N + '35', (593.3, -789.7), (592.2, -801.3), 8.5, 4.95, G35); f, r, b, l = F; m = 5.8; sadel(h, q, 0, L, 0, 8.5, 4.95, 2.3, OT, 's', G35, .15); f.rect(0, m, 0, 4.95, YB, .02); l.rect(0, 8.5, 0, 4.95, YB, .02); l.poly([(0, 4.95), (8.5, 4.95), (4.25, 7.25)], YB, .02)
dent(f, 0, m, 4.62, (.58, .42, .16), .13, .26); dent(f, m, L, 4.62, (.46, .465, .46), .13, .26); f.box(0, L, 4.72, 4.95, (.50, .50, .47), .13, 0); f.rect(0, m, 2.42, 2.62, W, .035); f.rect(m, L, 2.42, 2.62, (.50, .505, .50), .035); sokkel(F, .3, SO)
op(f, 2.85, .85, 2.0, 1.45, 3, W); op(f, 2.75, 3.05, 4.25, .95, 2, W); op(f, 4.85, 3.05, 4.25, .85, 2, W); ind(f, 5.2, W, .8, .25, 2.3); ind(f, 6.55, (.09, .10, .12), .8, .25, 2.3); op(f, 8.8, .85, 2.0, 1.6, 3, W); op(f, 6.75, 3.05, 4.25, .85, 2, W); op(f, 8.8, 3.05, 4.25, 1.15, 2, W); skorst(h, f, m, 4.25, 6.6, 8.0, SK_, .8); [roer(f, x, 4.6) for x in (.1, m, L - .1)]; [vin(b, (2, 5, 8.5), z, z + 1.2, 1.0) for z in (.9, 3.1)]; vin(l, (4.2,), 5.1, 6.0, .7); slut(h)
G37, B39 = (.40, .405, .40), B(.40, .235, .12); RR = (.30, .035, .025); h, q, L, F = hus(N + '37-39', (591.9, -803.7), (591.0, -815.7), 8.8, 5.1, B39); f, r, b, l = F; m = 5.4; sadel(h, q, 0, L, 0, 8.8, 5.1, 2.4, BT_, 's', B39, .15); f.rect(0, m, 0, 5.1, G37, .02); l.rect(0, 8.8, 0, 5.1, G37, .02); l.poly([(0, 5.1), (8.8, 5.1), (4.4, 7.5)], G37, .02); sokkel(F, .45, SO)
dent(f, 0, m, 4.75, (.43, .435, .43), .13, .26); dent(f, m, L, 4.75, (.34, .20, .11), .13, .26); f.box(0, L, 4.85, 5.1, (.33, .23, .15), .13, 0); ind(f, 1.3, W, .8, .45, 2.5); f.window(2.0, 1.4, 2.45, .4, 1, 1, W, .06, .05); op(f, 3.05, 1.1, 2.4, .85, 2, W); op(f, 4.65, 1.1, 2.4, .85, 2, W); op(f, 1.5, 3.2, 4.45, .85, 2, W); op(f, 3.8, 3.2, 4.45, 1.35, 3, W); gk = 3.9
f.box(3.0, 4.8, 5.2, 6.35, W, -.35, -2.6); f.window(gk, 5.35, 6.2, 1.5, 3, 1, W, .07, -.32); h.slope([f.p(2.85, 6.35, -.15), f.p(4.95, 6.35, -.15), f.p(4.95, 6.6, -3.0), f.p(2.85, 6.6, -3.0)], FELT)
op(f, 6.3, 1.1, 2.4, .85, 2, RR); op(f, 8.05, 1.1, 2.4, .95, 2, RR); ind(f, 9.5, RR, .9, .45, 2.5); op(f, 7.15, 3.2, 4.45, 1.4, 3, RR); op(f, 9.55, 3.2, 4.45, .9, 2, RR); [f.rect(x - .18, x + .18, .12, .3, (.03, .03, .03), .04) for x in (3.05, 4.65, 6.3, 8.05)]; skorst(h, f, m, 4.4, 6.9, 8.3, SK_, .8); [roer(f, x, 4.7) for x in (.1, m, L - .1)]; [vin(b, (2, 5, 8.5), z, z + 1.2, 1.0) for z in (1.1, 3.2)]; nr(f, .55, 2.1, '37'); nr(f, 10.3, 2.1, '39'); slut(h)
plade(N + '35, brostenene', [(592.2, -801.2), (591.9, -803.8), (603.0, -804.8), (603.2, -802.3)], .05, (.23, .22, .21))

# ---- nos. 41/43 and 45/47: double houses, one shared gable with a low entrance wing at each end
def dobbelt(n, a, b_, D, e, wl, wr, pk, C1, C2, roof, wroof, skif, B41):
    """front a-b_: wing 0..wl, gable wl..L-wr shared by both homes, wing L-wr..L; the left home is painted C1, the right C2"""
    h, q, L, F = hus(N + n, a, b_, D, 2.7, C2); f, r, b, l = F; g0, g1 = wl, L - wr; mm = (g0 + g1) / 2 if B41 is None else B41
    sadel(h, q, 0, g0 + .1, 0, D, 2.7, 2.3, wroof, 's', C1, .1); sadel(h, q, g1 - .1, L, 0, D, 2.7, 2.3, wroof, 's', C2, .1); f.rect(0, mm, 0, 2.7, C1, .02); l.rect(0, D, 0, 2.7, C1, .02); l.poly([(0, 2.7), (D, 2.7), (D / 2, 5.0)], C1, .02)
    F2 = mur(h, q, g0, g1, -.05, D, 0, e, C2); h.parts.pop(); g = F2[0]; w = g1 - g0; r_ = pk - e; sadel(h, q, g0, g1, -.05, D, e, r_, roof, 'd', C2, .18); u = mm - g0; g.rect(0, u, 0, e, C1, .02); zt = e + r_ * min(1, u / (w / 2)); g.poly([(0, e), (u, e), (u, zt)] if u <= w / 2 else [(0, e), (u, e), (u, e + r_ * (w - u) / (w / 2)), (w / 2, pk)], C1, .02)
    for s, c in ((F2[3], skif), (F2[1], skif)): s.rect(0, s.L, 2.75, e, c, .03); [s.rect(0, s.L, 2.95 + i * .3, 2.965 + i * .3, tuple(v * .7 for v in c), .04) for i in range(int((e - 2.9) / .3))]
    barge(g, w, e, r_, (.20, .19, .18), ov=.16, o=.19); sokkel([f, r, b, l, g], .35, SO); return h, q, L, F, g, g0, g1
B43 = B(.37, .225, .115); LB = (.37, .455, .52)
h, q, L, F, g, g0, g1 = dobbelt('41-43', (591.0, -817.4), (589.9, -829.4), 8.6, 5.0, 2.45, 2.35, 6.75, LB, B43, BT_, SRT, (.085, .09, .095), 6.05); f, r, b, l = F; X = lambda x: x - g0
[op(g, X(x), 3.35, 4.65, .8, 2, W) for x in (3.6, 5.2, 7.1, 8.8)]; [op(g, X(x), .95, 2.45, .92, 2, W) for x in (3.55, 5.3, 7.15, 8.75)]; ind(f, 1.35, W, .85, .3, 2.35); ind(f, 10.75, W, .9, .3, 2.35); skorst(h, f, 6.05, 4.4, 6.0, 8.0, SK_, .7); nr(f, .55, 1.9, '41'); nr(f, 11.6, 1.9, '43'); roer(f, g1 + .08, 2.6); roer(f, g0 - .08, 2.6); bagside(b); vin(b, (4, 8), 3.4, 4.6, 1.0); slut(h)
B45, G47 = B(.29, .155, .085), (.42, .455, .49)
h, q, L, F, g, g0, g1 = dobbelt('45-47', (589.7, -831.2), (588.7, -843.0), 8.6, 5.0, 1.75, 1.75, 6.7, B45, G47, BT_, SRT, (.33, .335, .34), 5.95); f, r, b, l = F; X = lambda x: x - g0
[op(g, X(x), 3.35, 4.65, .8, 2, W) for x in (2.45, 4.1, 7.2, 8.8)]; [op(g, X(x), .95, 2.4, .85, 2, W) for x in (2.45, 4.1)]; op(g, X(8.1), .95, 2.4, 1.85, 3, W); [(doer(f, x, .3, 2.35, .9, W, .06), f.box(x - .65, x + .65, 0, .3, (.36, .355, .34), .42, 0)) for x in (.85, L - .85)]
f.poly([(.85, 1.45), (1.05, 1.7), (.85, 1.95), (.65, 1.7)], GLASS, .1); f.poly([(L - .85 + .3 * math.cos(math.pi * i / 8), 1.75 + .3 * math.sin(math.pi * i / 8)) for i in range(9)], GLASS, .1); eternit(h, q, g1 + .1, L - .1, 8.6, 2.7, 2.3); g.label(X(6.35), 2.95, .7, .45, .06, '47', '#22262a'); nr(f, .25, 2.0, '45', .2); f.box(L - 1.65, L - 1.4, 1.0, 1.4, (.05, .05, .052), .15, 0); skorst(h, f, 5.95, 4.4, 6.0, 7.9, SK_, .7); bagside(b); vin(b, (4, 8), 3.4, 4.6, 1.0); [roer(f, x, 2.6) for x in (g0 - .08, g1 + .08)]; slut(h)
spande(N + '43, spandene', [(591.4, -830.3), (592.1, -830.35), (592.8, -830.4)]); [plade(N + n + ', bagtrappen', P, .05, (.24, .235, .225)) for n, P in (('43', [(589.9, -829.3), (589.7, -831.3), (598.2, -832.2), (598.3, -830.2)]), ('39', [(591.0, -815.6), (590.9, -817.5), (599.5, -818.3), (599.7, -816.5)]))]

# ---- nos. 53 and 55: two low houses, one pink, one brick
P53 = (.52, .335, .285); h, q, L, F = hus(N + '53', (589.3, -875.1), (588.6, -883.3), 8.3, 3.35, P53); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.3, 3.35, 2.0, BT_, 's', P53, .15); dent(f, 0, L, 3.0, SHO, .13, .26); f.box(0, L, 3.1, 3.35, SHO, .13, 0); [barge(g, 8.3, 3.35, 2.0, SHO, ov=.1, o=.08) for g in (r, l)]; sokkel(F, .3, (.10, .10, .10))
V(f, (1.25, 2.85, 5.35), 1.0, 2.15, .9, 2, 2, BL_, (.10, .10, .10)); f.window(5.35, 1.0, 2.15, 1.5, 3, 2, BL_, .07, .06); gkv(h, f, 5.4, 3.6, 1.6, 1.4, .8, 2.6, (.05, .05, .052), BT_, 1.15, 3.8, 4.9, 2, 2, -.3, W, None, .2); skorst(h, f, 2.6, 4.1, 4.9, 6.3, SK_, .6); vin(l, (4.2,), 1.0, 2.2, 1.0); doer(r, 3.0, .2, 2.3, .95, BL_, .05, True); bagside(b); roer(f, .1, 3.1); nr(f, 4.05, 1.9, '53'); slut(h)
h, q, L, F = hus(N + '55', (588.6, -885.1), (587.8, -893.2), 8.3, 3.15, RB2); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.3, 3.15, 2.1, (.055, .068, .062), 's', RB2, .15); dent(f, 0, L, 2.8, RB2, .13, .26); f.box(0, L, 2.9, 3.12, W, .16, 0); sokkel(F, .3, SOK); V(f, (1.2, 2.8), .85, 2.4, .85, 2, 3); V(f, (5.4,), .85, 2.4, 1.6, 3, 3); [lys(h, f, x, 3.15, 2.1, 4.15, .5, .7, .9) for x in (2.6, 5.9)]
skorst(h, f, 4.5, 4.1, 4.9, 6.3, SK_, .65); vin(r, (3.0,), .9, 2.2, 1.0); doer(l, 3.0, .2, 2.3, .95, W, .05, True); bagside(b); nr(f, 3.95, 1.9, '55'); slut(h)
h = ny(N + '53, jernhegnet'); C = [(586.6, -873.9), (585.9, -883.6)]; g = h.face(*C)
for g in (h.face(*C), h.face(*C[::-1])): [g.rect(0, g.L, z, z + .035, BL_, .01) for z in (.2, .85)]; [g.rect(i * .14, i * .14 + .025, .1, 1.05, BL_, .015) for i in range(int(g.L / .14))]
h.parts = [LineString(C).buffer(.05)]; slut(h); O4.fence(N + '55, stakittet', [(585.8, -884.6), (585.1, -893.4)], .95, W, .15, .09, 2.2); busk(N + '53, busken', (587.4, -882.6), (587.5, -884.0), 1.5, 2.6, (.05, .085, .03), 208); spande(N + '55, spandene', [(586.9, -884.7), (587.6, -884.75)])
busk(N + '55, det runde træ', (586.9, -889.0), (586.9, -889.0), 1.5, 2.3, (.055, .10, .03), 209)

# ---- nos. 57 and 59: mirrored brick houses, a gable and a low wing each
def spejl(n, a, b_, D, ve, ew, eg, pk, zg, wins, base):
    h, q, L, F = hus(N + n, a, b_, D, ew, RB3); f, r, b, l = F; w = 1.75; g0, g1 = (w, L) if ve else (0, L - w); sadel(h, q, 0, L, 0, D, ew, 2.3, BT_, 's', RB3, .12); F2 = mur(h, q, g0, g1, -.05, D / 2 + 1, 0, eg, RB3); h.parts.pop(); sadel(h, q, g0, g1, -.05, D / 2 + 1.2, eg, pk - eg, BT_, 'd', RB3, .15); g = F2[0]; m = g.L / 2
    barge(g, g.L, eg, pk - eg, SB_, ov=.12, o=.16); sokkel([f, r, b, l, g], .5, base); [om(g, m + dx, z0, z1, ww, nx, 2, .12) for dx, ww, nx in wins for z0, z1 in zg]; g.rect(0, g.L, 2.95, 3.15, W, .035); g.poly([(m + .28 * math.cos(t), eg + .55 + .28 * math.sin(t)) for t in [i * math.pi / 8 for i in range(16)]], W, .04); g.poly([(m + .19 * math.cos(t), eg + .55 + .19 * math.sin(t)) for t in [i * math.pi / 8 for i in range(16)]], GLASS, .06)
    om(f, w / 2 + .05 if ve else L - w / 2 - .05, 1.2, 2.45, .8, 2, 2, .12); bagside(b); return h, q, L, F, g
h, q, L, F, g = spejl('57', (587.8, -894.4), (587.1, -900.8), 8.0, True, 3.2, 5.45, 7.35, ((1.05, 2.55), (3.6, 5.0)), ((-.78, .85, 2), (.78, .85, 2)), SOK); doer(F[3], 4.0, .4, 2.5, .95, W, .06, True); F[3].box(3.3, 4.7, 0, .4, (.36, .355, .34), .8, 0); vin(F[1], (3.0,), 1.2, 2.5, .9); nr(F[0], .22, 2.5, '57', .2); slut(h)
h, q, L, F, g = spejl('59', (587.1, -901.8), (586.5, -908.0), 8.0, True, 3.4, 5.75, 7.55, ((1.2, 2.65), (3.75, 5.15)), ((0, 1.7, 3),), (.52, .52, .50)); r = F[1]; r.rect(0, r.L, 0, 3.4, B(.46, .31, .15), .02); doer(r, 4.0, .4, 2.5, .95, W, .06, True); r.box(3.3, 4.7, 0, .4, (.36, .355, .34), .8, 0); kaelder(g, (g.L / 2,), .1, .42, 1.1); nr(F[0], .22, 2.6, '59', .2); slut(h)
O4.fence(N + '57, stakittet', [(585.1, -894.2), (584.6, -901.2)], .95, (.085, .055, .035), .13, .08, 2.2)
h = ny(N + '59, hegnet'); C = [(584.5, -902.0), (584.0, -908.8)]
for u, v in (C, C[::-1]):
    g = h.face(u, v); [g.rect(0, g.L, z, z + .05, W, .02) for z in (.12, .82)]; n = int(g.L / .35); [g.poly(p, W, .015) for i in range(n) for p in ([(i * .35, .15), (i * .35 + .035, .15), (i * .35 + .385, .84), (i * .35 + .35, .84)], [(i * .35 + .35, .15), (i * .35 + .385, .15), (i * .35 + .035, .84), (i * .35, .84)])]; [g.box(x - .04, x + .04, 0, .95, W, .05, -.05) for x in [i * g.L / 3 for i in range(4)]]
h.parts = [LineString(C).buffer(.05)]; slut(h)

# ---- no. 63: the corner house at Fromsgade
R63 = B(.275, .092, .055); h = ny(N + '63'); A, Z = (586.4, -911.3), (584.7, -919.1); q = Q(A, Z); L = math.dist(A, Z); D = 8.6; F = mur(h, q, 0, L, 0, D, 0, 3.4, R63); f, r, b, l = F; sadel(h, q, 0, L, 0, D, 3.4, 3.0, OT, 's', R63, .15); F2 = mur(h, q, 0, 4.2, -.05, D / 2 + 1, 0, 6.0, R63); h.parts.pop(); sadel(h, q, 0, 4.2, -.05, D / 2 + 1.2, 6.0, 2.1, OT, 'd', R63, .15); g = F2[0]; SV = (.045, .045, .047)
def oms(f, x, z0, z1, w, nx, nz=2): f.rect(x - w / 2 - .12, x + w / 2 + .12, z0 - .14, z1 + .14, SV, .03); f.window(x, z0, z1, w, nx, nz, W, .07, .05)
barge(g, 4.2, 6.0, 2.1, SB_, ov=.12, o=.16); sokkel([f, r, b, l, g], .5, SO); [oms(g, x, z0, z1, .9, 2) for x in (1.3, 2.9) for z0, z1 in ((1.15, 2.6), (3.75, 5.15))]; g.rect(0, 4.2, 3.05, 3.2, SV, .035); g.poly([(2.1 + .36 * math.cos(t), 6.6 + .36 * math.sin(t)) for t in [i * math.pi / 8 for i in range(16)]], SV, .035); g.poly([(2.1 + .25 * math.cos(t), 6.6 + .25 * math.sin(t)) for t in [i * math.pi / 8 for i in range(16)]], GLASS, .06)
oms(f, 6.1, 1.15, 2.5, 1.5, 3); [oms(r, x, 1.15, 2.5, 1.0, 2) for x in (1.8, 4.2, 6.7)]; [oms(r, x, 3.75, 4.9, .9, 2) for x in (3.4, 5.2)]; doer(l, 4.4, .45, 2.55, .95, W, .06, True); l.box(3.7, 5.1, 0, .45, (.36, .355, .34), .8, 0); skorst(h, f, 5.2, 4.3, 6.0, 7.5, SK_, .65); bagside(b); nr(f, 4.6, 2.4, '63'); roer(f, L - .1, 3.2); r.label(.9, 2.95, .75, .16, .05, 'Gedservej', '#ffffff', '#1a2440'); slut(h)
C = [(584.2, -909.6), (582.6, -919.0), (584.0, -922.4), (593.5, -924.0)]; h = ny(N + '63, hegnet')
for a, c in list(zip(C[:2], C[1:3])) + [(C[1], C[0]), (C[2], C[1])]:
    g = h.face(a, c); n = max(1, round(g.L / 1.6)); s = g.L / n; [g.rect(0, g.L, z, z + .07, W, .02) for z in (.12, .85)]; [g.box(i * s - .05, i * s + .05, 0, 1.02, W, .05, -.05) for i in range(n + 1)]; [g.poly(p, W, .015) for i in range(n) for p in ([(i * s + .05, .18), (i * s + .13, .18), (i * s + s - .05, .85), (i * s + s - .13, .85)], [(i * s + s - .13, .18), (i * s + s - .05, .18), (i * s + .13, .85), (i * s + .05, .85)])]
h.parts = [LineString(C[:3]).buffer(.05)]; slut(h); hk(N + '63, hækken', (584.3, -921.6), (593.4, -923.4), .9, 1.4, (.045, .078, .024), 210)
h = ny(N + '63, carporten'); q = Q((594.0, -911.4), (593.4, -916.6)); [h.block([q(x, y), q(x + .12, y), q(x + .12, y + .12), q(x, y + .12)], 0, 2.3, (.12, .10, .08)) for x in (0, 5.1) for y in (0, 5.5)]; h.block([q(-.2, -.2), q(5.4, -.2), q(5.4, 5.8), q(-.2, 5.8)], 2.3, 2.5, (.12, .12, .12), FELT); h.parts = [Polygon([q(x, y), q(x + .12, y), q(x + .12, y + .12), q(x, y + .12)]) for x in (0, 5.1) for y in (0, 5.5)]; slut(h)

# ---- what lies between the pavement and the houses
P_ = lambda n, pts, c=FLI, z=.05: plade(N + n, pts, z, c); GRS = (.20, .195, .185)
P_('5, fliserne', [(612.4, -628.2), (612.8, -629.4), (610.3, -647.0), (607.0, -646.6), (609.2, -629.6)]); P_('7, indkørslen', [(610.4, -646.8), (606.9, -646.8), (606.6, -649.8), (611.6, -649.8), (620.6, -651.0), (620.9, -648.2)], GRS); P_('9, indkørslen', [(610.5, -659.0), (605.4, -659.0), (605.0, -662.4), (610.0, -662.4), (619.3, -663.6), (619.5, -660.1)], GRS)
P_('21, indkørslen', [(605.5, -694.4), (600.6, -694.4), (600.0, -699.0), (605.0, -699.0), (618, -700.4), (618.4, -696.0)], (.27, .255, .23)); P_('25, indkørslen', [(601.2, -722.6), (597.0, -722.6), (596.2, -728.0), (600.7, -728.2), (610.0, -729.0), (610.8, -724.0)], GRS)
P_('35, fliserne', [(593.4, -787.4), (592.0, -801.4), (589.4, -801.2), (590.6, -787.2)]); P_('37, fliserne', [(592.1, -801.4), (589.5, -831.3), (586.9, -831.2), (589.3, -801.2)]); P_('45, fliserne', [(589.8, -831.2), (588.6, -844.4), (585.8, -844.2), (587.0, -831.2)])
P_('7-19, fliserne', [gx(-649.9, 4.6), gx(-658.9, 4.6), gx(-694, 4.6), (605.9, -686.0), (606.9, -682.4), (608.4, -663.0), (609.7, -658.9), (611.0, -649.9)]); P_('21-23, fliserne', [gx(-699, 4.6), gx(-722.6, 4.6), (600.2, -722.6), (601.6, -711.0), (603.3, -699.2)]); P_('25, fliserne', [gx(-728, 4.6), gx(-744, 4.6), (598.5, -743.6), (599.4, -728.0)])
P_('53, fliserne', [gx(-873, 4.6), gx(-909, 4.6), (584.2, -909.4), (585.3, -893.4), (586.0, -884.0), (586.7, -873.0)]); P_('63, fliserne', [gx(-909, 4.6), gx(-918, 4.6), (582.6, -919.0), (584.2, -909.4)])
P_('57, forhaven', [(587.8, -894.3), (586.4, -908.2), (584.0, -908.2), (585.2, -894.3)], (.24, .235, .22)); P_('63, indkørslen', [(586.4, -908.2), (586.3, -911.2), (594.6, -912.2), (594.6, -909.0)], GRS)
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (614430879, 614430102, 614428059, 614429968, 614428367, 614428616, 614427263, 614428124, 614430067, 614427948, 614431372, 614430165, 614427217)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM if i != 614430067]
PAVED = [(Polygon([(620.5, -646), (628, -647), (627, -632), (642, -634), (643, -626), (627, -628)]), ASP)]; LAWNS = []; NYTRAE = [(584.0, -914.2, .75)]
