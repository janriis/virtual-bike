# Oesterbrogade from Ryesgade to no. 65: nos. 44-56 on the south side (past Groennegade), nos. 49-65 on the north side (past Pontoppidansgade).
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Seen: all fronts, the gables towards gaps, Groennegade and Pontoppidansgade. Guessed: all backs and rear wings, the halls behind nos. 63 and 65 (only their roofs show, from the air).
import math
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
import gadehuse as G
from gadehuse import B, GLASS, TILE, bar
from strandgade import W, BL_, DG, doer, roer, skorst, lys, buet, braedder, trappegavl
from stald import tag, stakit
from vendersgade import sokkel, kam
import oesterbrogade2 as O2

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
# s = metres along the road from the corner of Ryesgade, d = metres to the left (north) of the centre line
LN = LineString([(827.7, -716.9), (845.6, -723.6), (883.8, -734.4), (909.0, -741.4), (987.4, -763.8)])
def P(s, d):
    a, b = LN.interpolate(max(0, s - 1.5)), LN.interpolate(s + 1.5); p = LN.interpolate(s); L = math.dist((a.x, a.y), (b.x, b.y)); return (p.x - (b.y - a.y) / L * d, p.y + (b.x - a.x) / L * d)
FELT, MOS, RT, SK, BT = (.085, .088, .090), (.075, .078, .062), (.36, .125, .050), (.050, .052, .058), (.105, .080, .062); ZK = (.36, .39, .42); SK_ = (.40, .31, .18)
def fag(f, X, z0, z1, w, nx=2, nz=2, fr=W, s=(.20, .19, .18)): vin(f, X, z0, z1, w, nx, nz, fr, .08, s)
def hus(n, A, B_, D, e, c): h = ny(n); q = Q(A, B_); L = math.dist(A, B_); return h, q, L, mur(h, q, 0, L, 0, D, 0, e, c)
def bagside(b, z0=1.0, z1=2.3): vin(b, [1.6 + i * 2.8 for i in range(int((b.L - 1.2) / 2.8))], z0, z1, 1.0)
def bagv(h, q, x0, x1, d0, d1, e, r, c, roof): F = mur(h, q, x0, x1, d0, d1, 0, e, c); sadel(h, q, x0, x1, d0, d1, e, r, roof, 'd', c, .1); [vin(g, [1.6 + i * 3 for i in range(int((g.L - 1) / 3))], 1.0, 2.2, 1.0) for g in F[1:]]
def frontgavl(h, q, x0, x1, d0, D, e, r, c, roof, trim=None): F = mur(h, q, x0, x1, d0, D, 0, e, c); h.parts.pop(); sadel(h, q, x0, x1, d0, D, e, r, roof, 'd', c, .22, trim); return F
def stk(f, x0, x1, z, c, n=.3): f.box(x0, x1, z - .28, z, c, .09, 0); [f.box(x0 + .06 + i * n, x0 + .06 + n * .55 + i * n, z - .46, z - .28, c, .07, 0) for i in range(int((x1 - x0 - .1) / n))]      # cornice with teeth
def side2(h, q, L, D, x, c, r=False): return h.face(q(L, 0), q(L, D)) if r else h.face(q(0, D), q(0, 0))

# ================= north side
# ---- no. 49: white house, gable to the left
WH = (.60, .60, .585); h, q, L, F = hus('Østerbrogade 49', (835.5, -706.3), (844.1, -708.6), 9.0, 3.4, WH); f, r, b, l = F; sadel(h, q, 0, L, 0, 9, 3.4, 3.9, BT, 's', WH, .15)
t = frontgavl(h, q, .1, 5.0, -.25, 5, 5.8, 2.05, WH, BT, (.10, .10, .105))[0]; t.box(.1, 4.8, 3.05, 3.4, W, .06, 0); t.box(.1, 4.8, 3.6, 3.7, W, .07, 0); fag(t, (1.75, 3.4), 3.95, 5.45, .95, 2, 2, W, W); fag(t, (1.75, 3.4), 1.0, 2.55, .95, 2, 2, W, W); [t.box(x - .6, x + .6, z, z + .12, W, .1, 0) for x in (1.75, 3.4) for z in (2.75, 5.6)]; G._ring(t, 2.45, 6.65, .34, (.46, .46, .45), .03)
fag(f, [6.95], 1.0, 2.5, 1.75, 3, 2, W, W); stk(f, 5.1, L, 3.4, W); kvist(h, f, 7.0, 3.9, 1.35, 1.3, 2.4, (.20, .20, .205), (.10, .10, .105), -.6, 2, (.16, .165, .17)); roer(f, 5.2, 3.2); bagside(b); vin(r, (3, 6), 4.3, 5.4, .8); vin(l, (2.4, 5.6), 1.1, 2.4, 1.0); bagv(h, q, 1.5, 5.5, 9, 16, 2.8, 1.3, WH, BT); sokkel(F, .35, (.42, .42, .41)); skorst(h, f, 6.4, 4.5, 6.9, 8.0, SK_, .6); slut(h)
# ---- nos. 51-53: mirrored double house, one half white with a red roof, the other bare brick with a dark roof
RB = B(.30, .125, .075); GRT = (.30, .29, .275); h, q, L, F = hus('Østerbrogade 51-53', (846.4, -709.87), (861.4, -713.94), 9.4, 3.6, WH); f, r, b, l = F; m = 8.6; f.rect(m, L, 0, 3.6, RB, .03); r.rect(0, 9.4, 0, 3.6, RB, .03); b.rect(0, L - m, 0, 3.6, RB, .03)
sadel(h, q, 0, m, 0, 9.4, 3.6, 3.9, RT, 's', WH, .05); sadel(h, q, m, L, 0, 9.4, 3.6, 3.9, SK, 's', RB, .05); kam(h, f, (m,), 3.6, 3.9, 9.4, (.30, .13, .08), .24)
t = frontgavl(h, q, 0, 4.6, -.25, 5, 5.7, 2.15, WH, RT, W)[0]; t.box(0, 4.6, 3.1, 3.3, W, .07, 0); fag(t, (1.5, 3.1), 4.0, 5.4, .95, 2, 2, W, W); fag(t, (1.5, 3.1), 1.05, 2.55, .95, 2, 2, W, W); G._ring(t, 2.3, 6.55, .3, W, .03)
fag(f, [6.75], 1.1, 2.6, 1.75, 3, 2, W, W); f.box(4.7, m, 3.35, 3.6, W, .07, 0); kvist(h, f, 6.75, 4.0, 1.5, 1.35, 2.6, W, (.40, .42, .43), -.55, 2, (.46, .47, .48)); roer(f, 4.75, 3.4)
fag(f, [10.05], 1.1, 2.6, 1.55, 3, 2); kvist(h, f, 10.0, 4.0, 1.45, 1.35, 2.6, W, (.10, .105, .11), -.55, 2, (.15, .155, .16)); f.box(m, 11.2, 3.35, 3.6, B(.24, .10, .06), .07, 0)
t = frontgavl(h, q, 11.2, L, -.25, 5, 5.7, 2.15, RB, SK, (.10, .10, .105))[0]; x = t.L / 2; t.rect(.2, t.L - .2, 3.05, 3.5, GRT, .03); [t.rect(a, a + .28, .4, 5.6, GRT, .03) for a in (x - .14,)]; fag(t, (x - .8, x + .8), 4.0, 5.4, .95, 2, 2, W, GRT); fag(t, (x - .8, x + .8), 1.05, 2.6, .95, 2, 2, W, GRT); [t.box(c - .62, c + .62, z, z + .16, GRT, .06, 0) for c in (x - .8, x + .8) for z in (5.45, 2.65)]; G._ring(t, x, 6.55, .28, GRT, .03)
bagside(b); [skorst(h, f, x, 4.7, 7.0, 8.2, (.28, .11, .07), .6) for x in (7.6, 9.6)]; vin(l, (2.4, 6.2), 1.1, 2.4, 1.0); sokkel(F, .4, (.28, .28, .275)); bagv(h, q, 1, 4.6, 9.4, 17, 2.8, 1.3, WH, RT); bagv(h, q, 11.2, 14.4, 9.4, 17, 2.8, 1.2, RB, SK); slut(h)
# ---- no. 55: red brick with a white toothed band and a bay
R5 = B(.40, .155, .085); h, q, L, F = hus('Østerbrogade 55', (864.0, -714.2), (872.4, -716.55), 9.2, 3.8, R5); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.2, 3.8, 3.9, RT, 's', R5, .05); kam(h, f, (L - .12,), 3.8, 3.9, 9.2, (.34, .13, .07), .24)
t = frontgavl(h, q, .1, 4.4, -.2, 5, 5.9, 2.2, R5, RT)[0]; TX = t.L; fag(t, (1.4, 2.9), 4.35, 5.8, 1.0, 2, 2, W, W); [t.box(a - .62, a + .62, 5.85, 5.95, W, .06, 0) for a in (1.4, 2.9)]; G._ring(t, TX / 2, 7.0, .26, W, .03)
for s in (-1, 1):                                                                # white teeth up the edges of the gable
    for i in range(9): u = i / 9; xx = TX / 2 + s * (TX / 2 - .1) * (1 - u); zz = 5.82 + 2.1 * u; t.rect(xx - .09, xx + .09, zz - .28, zz - .1, W, .04)
f.box(4.5, L, 3.62, 3.8, W, .08, 0); [f.box(4.55 + i * .34, 4.73 + i * .34, 3.36, 3.62, W, .06, 0) for i in range(12)]; fag(f, [6.35], 1.1, 2.75, 1.9, 3, 2, W, W); kvist(h, f, 6.45, 4.3, 1.5, 1.4, 2.6, W, (.40, .43, .44), -.6, 2, (.42, .45, .46))
BY = [t.p(*a)[:2] for a in ((.0, 0, 0), (.75, 0, .85), (3.1, 0, .85), (3.85, 0, 0))]; h.parts.append(Polygon(BY))
for i in range(3):
    g = h.face(BY[i], BY[i + 1]); g.rect(0, g.L, 0, 3.75, R5); g.rect(0, g.L, 0, .5, (.42, .40, .37), .03); g.box(-.04, g.L + .04, 3.6, 3.78, W, .12, 0); [g.box(.04 + j * .34, .22 + j * .34, 3.32, 3.6, W, .06, 0) for j in range(int(g.L / .34))]; fag(g, [g.L / 2], 1.1, 2.75, 1.45 if i == 1 else .6, 2 if i == 1 else 1, 2, W, W)
    h.slope([(*g.p(-.06, 0, .14)[:2], 3.78), (*g.p(g.L + .06, 0, .14)[:2], 3.78), (*t.p(1.2 + 1.4 * min(1, i), 0, .02)[:2], 4.2), (*t.p(1.2 + 1.4 * max(0, i - 1), 0, .02)[:2], 4.2)], (.40, .43, .44))
bagside(b); skorst(h, f, 5.9, 4.6, 7.1, 8.3, (.30, .12, .07), .6); sokkel(F, .5, (.42, .40, .37)); roer(f, L - .1, 3.6); r.window(6.4, 1.1, 2.4, .9, 2, 2, W); bagv(h, q, .5, 4.2, 9.2, 16.5, 2.8, 1.3, R5, RT); slut(h)
# ---- no. 57: white house with a stepped gable, grey mouldings and a slate mansard
W7, G7 = (.58, .59, .585), (.17, .175, .18); A7, B7 = (875.1, -717.2), (883.6, -719.5); h = ny('Østerbrogade 57'); q = Q(A7, B7); L = math.dist(A7, B7); F = mur(h, q, 0, 3.6, 0, 9, 0, 3.8, W7); f, r, b, l = F
A, B_, C, D_ = q(-.15, -.2), q(3.6, -.2), q(3.6, 1.3), q(-.15, 1.3); h.slope([(*A, 3.8), (*B_, 3.8), (*C, 6.4), (*D_, 6.4)], SK); h.slope([(*D_, 6.4), (*C, 6.4), (*q(3.6, 4.8), 7.0), (*q(-.15, 4.8), 7.0)], SK); h.slope([(*q(3.6, 9.2), 3.7), (*q(-.15, 9.2), 3.7), (*q(-.15, 4.8), 7.0), (*q(3.6, 4.8), 7.0)], SK); l.poly([(0, 3.8), (9, 3.8), (7.7, 6.4), (4.2, 7.0)], W7)
stk(f, 0, 3.6, 3.8, G7, .26); fag(f, [2.1], 1.2, 2.9, 1.9, 3, 2, W, G7); [f.rect(a, a + .16, 1.1, 3.1, G7, .03) for a in (1.0, 3.04)]; f.rect(1.0, 3.2, 2.95, 3.12, G7, .035); kvist(h, f, 2.0, 4.25, 1.55, 1.4, 1.8, W, (.40, .43, .45), -.2, 2, (.45, .47, .48))
F0 = mur(h, q, -1.15, 0, 2.6, 6.5, 0, 5.5, W7); g = F0[0]; g.box(-.05, g.L + .05, 5.2, 5.5, G7, .08, 0); fladt(h, F0, 5.5, G7, DG); doer(g, .58, .3, 2.5, .8, (.45, .46, .46), .05, True); g.window(.58, 3.7, 4.9, .5, 1, 2, W); g.box(-.1, 1.2, 2.75, 2.9, (.10, .10, .11), .8, 0)
F2 = mur(h, q, 3.6, L, -.85, 12.4, 0, 6.3, W7); t = F2[0]; TX = t.L; sadel(h, q, 3.6, L, -.5, 12.4, 6.3, 2.3, SK, 'd', W7, .12); trappegavl(h, t, 0, TX, 6.3, .52, 5, W7)
for g in F2[:2] + F2[3:]: g.box(-.06, g.L + .06, 6.05, 6.3, G7, .12, 0) if g is not t else [g.box(a, c, 6.05, 6.3, G7, .14, 0) for a, c in ((-.12, .55), (TX - .55, TX + .12))]
[t.box(-.02, TX + .02, z, z + .16, G7, .07, 0) for z in (3.55, 3.95)]; t.rect(0, .3, .5, 3.5, (.46, .47, .465), .03); t.rect(TX - .3, TX, .5, 3.5, (.46, .47, .465), .03)
for z0, z1 in ((1.25, 2.95), (4.35, 5.85)): fag(t, [TX / 2 + .05], z0, z1, 1.95, 3, 2, W, G7); [t.rect(TX / 2 + .05 + s * 1.1 - .09, TX / 2 + .05 + s * 1.1 + .09, z0 - .1, z1 + .2, G7, .035) for s in (-1, 1)]; t.box(TX / 2 - 1.2, TX / 2 + 1.3, z1 + .08, z1 + .24, G7, .09, 0); F2[3].window(F2[3].L - .45, z0, z1 - .2, .42, 1, 2, W)
t.poly([(TX / 2 + .38 * math.cos(math.pi * i / 8), 7.3 + .46 * math.sin(math.pi * i / 8)) for i in range(16)], (.20, .21, .215), .06); t.poly([(TX / 2 + .22 * math.cos(math.pi * i / 8), 7.3 + .28 * math.sin(math.pi * i / 8)) for i in range(16)], GLASS, .075)
vin(F2[1], (2.4, 6.4, 10.4), 1.2, 2.6, .9, 2, 2, W); vin(F2[1], (3.4, 9.4), 4.4, 5.7, .8, 2, 2, W); bagside(F2[2]); skorst(h, f, 2.6, 5, 6.9, 7.7, (.20, .20, .20), .5); sokkel(F2, .5, (.33, .335, .335)); sokkel(F, .5, (.33, .335, .335)); slut(h)
# ---- no. 59: ochre house with a white portal
OK_ = (.56, .250, .080); h, q, L, F = hus('Østerbrogade 59', (886.9, -720.3), (898.4, -722.9), 9.0, 3.15, OK_); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.0, 3.15, 4.1, RT, 's', B(.33, .23, .13), .12); l.rect(0, 9, 0, 3.15, B(.33, .23, .13), .03); f.box(0, L, 2.98, 3.15, W, .1, 0); [f.box(.05 + i * .36, .25 + i * .36, 2.76, 2.98, W, .07, 0) for i in range(int(L / .36))]
fag(f, (1.55, 6.35, 9.05, 10.6), .95, 2.4, 1.0, 2, 3, W, W); f.box(2.65, 4.35, .1, 2.55, W, .1, 0); f.box(2.5, 4.5, 2.55, 2.8, W, .2, 0); doer(f, 3.5, .15, 2.4, 1.05, (.50, .50, .49), .13); BRU = (.13, .085, .060)
P0 = [(5.45, 3.95), (7.55, 3.95), (7.55, 5.35), (6.5, 5.95), (5.45, 5.35)]; f.poly(P0, BRU, -.6); f.window(6.5, 4.1, 5.25, 1.8, 3, 1, (.45, .43, .38), .07, -.56)
for s in (-1, 1): u = 6.5 + s * 1.05; v = 6.5 + s * 1.2; T = [f.p(u, 3.6, -.6), f.p(u, 5.35, -.6), f.p(u, 5.35, -3), f.p(u, 3.6, -3)]; h.quad(T, BRU); h.quad(T[::-1], BRU); T = [f.p(v, 5.3, -.45), f.p(6.5, 6.0, -.45), f.p(6.5, 6.0, -3.6), f.p(v, 5.3, -3.6)]; h.quad(T, (.07, .065, .06)); h.quad(T[::-1], (.07, .065, .06))
lys(h, f, 9.7, 3.15, 4.1, 4.5, .45, .85, .9); [skorst(h, f, x, 4.5, 6.8, 8.1, (.28, .20, .12), .6) for x in (5.0, 7.7)]; bagside(b); sokkel(F, .3, (.30, .16, .06)); bagv(h, q, 6.5, 10.5, 9, 14.5, 2.7, 1.2, OK_, RT); slut(h)
# ---- no. 61: corner house, red brick with white quoins
R6 = B(.36, .135, .080); QU = (.60, .60, .585); h, q, L, F = hus('Østerbrogade 61', (899.2, -724.6), (907.9, -726.6), 9.4, 4.0, R6); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.4, 4.0, 4.1, RT, 's', R6, .25, W)
def hjoerne(g, x, z1, w=1): [g.box(x if w > 0 else x - (.55 if i % 2 else .38), x + (.55 if i % 2 else .38) if w > 0 else x, .55 + i * .4, .55 + i * .4 + .36, QU, .05, 0) for i in range(int((z1 - .55) / .4))]
t = frontgavl(h, q, 4.5, L, -.85, 5, 6.0, 1.95, R6, RT, W); g3 = t[3]; t = t[0]; TX = t.L; [hjoerne(t, x, z, s) for x, s, z in ((0, 1, 6.0), (TX, -1, 6.0))]; hjoerne(f, 0, 3.7); hjoerne(r, 0, 3.7); fag(t, [TX / 2], 4.35, 5.75, 1.9, 3, 1, W, QU); [t.box(TX / 2 - 1.2, TX / 2 + 1.2, z, z + .18, QU, .08, 0) for z in (4.1, 5.85)]; [t.rect(TX / 2 + s * 1.1 - .12, TX / 2 + s * 1.1 + .12, 4.2, 5.95, QU, .04) for s in (-1, 1)]; G._ring(t, TX / 2, 6.85, .3, QU, .03)
fag(f, [2.35], 1.05, 2.75, 1.75, 3, 1, W, QU); [f.rect(2.35 + s * 1.05 - .15, 2.35 + s * 1.05 + .15, .9, 3.0, QU, .035) for s in (-1, 1)]; f.box(1.1, 3.6, 2.85, 3.08, QU, .08, 0); stk(f, .1, 4.5, 4.0, QU); kvist(h, f, 2.7, 4.6, 1.6, 1.4, 2.6, W, (.12, .125, .13), -.7, 2, (.30, .32, .34))
BY = [t.p(*a)[:2] for a in ((.15, 0, 0), (.95, 0, .9), (TX - .95, 0, .9), (TX - .15, 0, 0))]; h.parts.append(Polygon(BY)); h.parts.append(Polygon([q(4.5, .1), q(L, .1), q(L, -.85), q(4.5, -.85)]))
for i in range(3): g = h.face(BY[i], BY[i + 1]); g.rect(0, g.L, 0, 4.0, R6); g.box(-.06, g.L + .06, 3.3, 3.95, QU, .12, 0); g.box(-.14, g.L + .14, 3.95, 4.1, QU, .26, 0); g.rect(0, g.L, 0, .5, (.36, .33, .30), .04); ww = 1.0 if i == 1 else .7; g.rect(g.L / 2 - ww / 2 - .2, g.L / 2 + ww / 2 + .2, .95, 3.0, QU, .03); fag(g, [g.L / 2], 1.1, 2.85, ww, 1 if i != 1 else 2, 1, W, QU)
h.lid([BY[0], *[h.face(BY[i], BY[i + 1]).p(0 if i == 1 else 0, 0, .2)[:2] for i in (1,)], h.face(BY[1], BY[2]).p(h.face(BY[1], BY[2]).L, 0, .2)[:2], BY[3]], 4.1, DG, True)
for x, w in ((3.2, 1.7), (6.8, 1.7)): r.rect(x - w / 2 - .18, x + w / 2 + .18, .9, 2.95, QU, .03); fag(r, [x], 1.05, 2.75, w, 3, 2, W, QU)
for x in (3.9, 5.75): r.rect(x - .7, x + .7, 4.25, 5.95, QU, .03); fag(r, [x], 4.4, 5.75, 1.05, 2, 1, W, QU)
hjoerne(r, r.L, 3.7, -1); bagside(b); l.window(5.6, 4.6, 5.6, .7, 2, 2, W); sokkel(F, .5, (.36, .33, .30)); skorst(h, f, 1.4, 4.7, 7.2, 8.6, (.28, .11, .07), .6); bagv(h, q, 1.5, 5.5, 9.4, 16.5, 2.9, 1.3, R6, RT); slut(h)
# ---- no. 63: white house and workshop with a wide glazed door, on an asphalt forecourt
A3, B3 = (918.7, -729.1), (954.7, -736.8); L3 = math.dist(A3, B3); T3 = B(.42, .31, .19); W3 = (.60, .60, .58); h = ny('Østerbrogade 63'); q = Q(A3, B3); F = mur(h, q, 0, 14.0, 0, 9.3, 0, 3.15, W3); f, r, b, l = F; sadel(h, q, 0, 14, 0, 9.3, 3.15, 4.15, FELT, 's', T3, .1); l.rect(0, 9.3, 0, 3.15, T3, .03)
for x in (3.45, 6.55, 9.25, 12.0): buet(f, x, 1.0, 2.4, .9, 2, 3, W, .1, 8, .05); f.box(x - .55, x + .55, .85, .98, (.45, .45, .44), .1, 0)
D3 = mur(h, q, 3.9, 9.5, .25, 5, 3.2, 5.95, W3); D3[0].window(2.8, 4.05, 5.1, 2.9, 4, 1, W); D3[0].box(-.15, 5.75, 5.85, 6.0, (.10, .10, .105), .18, 0); h.slope([(*q(3.75, .1), 5.95), (*q(9.65, .1), 5.95), (*q(9.65, 4.65), 7.32), (*q(3.75, 4.65), 7.32)], FELT); [g.rect(0, g.L, 3.2, 6.6, (.10, .14, .20), .01) for g in (D3[1], D3[3])]
[l.window(x, 4.0, 5.1, .85, 2, 1, W) for x in (3.4, 5.9)]; [l.window(x, 1.0, 2.2, 1.0, 2, 1, W) for x in (2.4, 6.4)]; f.box(-.05, 14.05, 3.0, 3.15, (.45, .45, .44), .14, 0); roer(f, 9.95, 3.0); skorst(h, f, 8.9, 5.0, 6.9, 8.4, (.36, .27, .14), .8); bagside(b); sokkel(F, .3, (.45, .45, .435))
FG = mur(h, q, 14.0, 24.0, .3, 34, 0, 4.1, W3); fladt(h, FG, 4.1, (.55, .56, .56), DG); g = FG[0]; g.box(0, 10, 3.25, 4.15, (.62, .63, .63), .12, 0); [g.rect(.05 + i * .25, .07 + i * .25, 3.3, 4.1, (.45, .46, .46), .13) for i in range(40)]; doer(g, .75, .08, 2.6, .8, (.42, .43, .43), .05, True)
for a, c in ((1.35, 5.6), (5.7, 9.9)): g.rect(a, c, .05, 3.2, (.60, .60, .59), .03); [g.rect(a, c, z, z + .02, (.36, .36, .36), .05) for z in (.62, 1.2, 2.0, 2.75)]; [g.rect(a + .12 + i * (c - a - .1) / 4, a + (i + 1) * (c - a - .1) / 4, z, z + .62, GLASS, .05) for i in range(4) for z in (1.3, 2.06)]
g.rect(5.0, 5.5, 1.75, 2.1, W, .07)
FH = mur(h, q, 1.5, 14, 14, 34, 0, 4.4, (.40, .40, .39)); sadel(h, q, 1.5, 14, 14, 34, 4.4, 1.6, FELT, 'd', (.40, .40, .39), .1); slut(h)
# ---- no. 65: red brick with a tiled mansard and a gable in the middle
R7 = B(.40, .150, .080); h = ny('Østerbrogade 65'); q = Q(Q(A3, B3)(24.3, 0), Q(A3, B3)(L3, 0)); L = L3 - 24.3; F = mur(h, q, 0, L, 0, 9.6, 0, 4.0, R7); f, r, b, l = F; TR = (.34, .085, .040)
for d0, s in ((-.25, 1), (9.85, -1)):
    A = [(*q(-.1, d0), 3.95), (*q(L + .1, d0), 3.95), (*q(L + .1, d0 + s * 1.2), 6.35), (*q(-.1, d0 + s * 1.2), 6.35)]; C = [A[3], A[2], (*q(L + .1, 4.8), 7.7), (*q(-.1, 4.8), 7.7)]; [h.slope(S if s > 0 else [S[1], S[0], S[3], S[2]], TR) for S in (A, C)]
for g in (l, r): g.poly([(0, 4.0), (9.6, 4.0), (8.65, 6.35), (4.8, 7.7), (.95, 6.35)], B(.30, .115, .07))
t = frontgavl(h, q, 4.4, 8.0, -.2, 5, 6.3, 2.2, R7, TR)[0]; buet(t, 1.8, 4.4, 5.85, 1.3, 2, 2, W, .1, 8, .05); t.rect(.4, 3.2, 3.5, 3.72, (.55, .54, .51), .04); [t.box(a, a + .3, 5.5, 6.3, R7, .08, 0) for a in (0, 3.3)]; buet(t, 1.8, 1.05, 2.6, 1.9, 3, 2, W, .15, 8, .05); G._ring(t, 1.8, 7.15, .2, (.28, .10, .06), .03)
for x in (1.35, 3.1, 9.1, 10.95): buet(f, x, 1.05, 2.6, .9, 2, 2, W, .12, 8, .05); f.box(x - .52, x + .52, .92, 1.05, (.27, .10, .055), .07, 0)
f.box(0, L, 3.75, 3.98, (.27, .10, .055), .12, 0); [kvist(h, f, x, 4.5, 1.7, 1.5, 1.9, W, W, -.1, 2, (.50, .50, .49)) for x in (2.4, 9.9)]; bagside(b); vin(b, (2.4, 6, 9.6), 4.5, 5.7, 1.0); h.block([f.p(6.2, 0, -4.8)[:2], f.p(6.26, 0, -4.8)[:2], f.p(6.26, 0, -4.86)[:2], f.p(6.2, 0, -4.86)[:2]][::-1], 7.4, 10.6, (.2, .2, .2), (.2, .2, .2)); [roer(f, x, 3.7) for x in (.1, L - .1)]; sokkel(F, .4, (.30, .27, .24))
F2 = mur(h, q, 1.0, 11.6, 17, 38, 0, 4.2, (.40, .40, .39)); fladt(h, F2, 4.2, (.42, .43, .43), DG); slut(h)

# ================= south side
# ---- nos. 42-44: low double house, white to the east and brown brick to the west
WS, BB = (.58, .58, .57), B(.150, .075, .055); h, q, L, F = hus('Østerbrogade 42-44', (854.6, -732.3), (843.3, -729.3), 8.0, 2.5, WS); f, r, b, l = F; m = 5.55; f.rect(m, L, 0, 2.5, BB, .03); b.rect(0, L - m, 0, 2.5, BB, .03); r.rect(0, 8, 0, 2.5, BB, .03)
for x0, x1, t in ((-.12, m, FELT), (m, L + .12, MOS)): h.slope([(*q(x0, -.25), 2.3), (*q(x1, -.25), 2.3), (*q(x1, 4), 6.0), (*q(x0, 4), 6.0)], t); h.slope([(*q(x1, 8.25), 2.3), (*q(x0, 8.25), 2.3), (*q(x0, 4), 6.0), (*q(x1, 4), 6.0)], t)
l.poly([(0, 2.5), (8, 2.5), (4, 6.0)], WS); r.poly([(0, 2.5), (8, 2.5), (4, 6.0)], (.45, .45, .43)); f.box(-.05, L + .05, 2.3, 2.52, (.20, .21, .215), .22, .05); fag(f, (1.65, 3.85), .8, 2.1, 1.35, 3, 2); tag(h, f, 3.05, 3.2, 1.65, 1.2, 2.6, W, (.12, .125, .13), -.6); RBR = (.115, .045, .030)
f.rect(5.7, 6.75, .05, 2.3, (.10, .05, .035), .05); doer(f, 6.25, .1, 2.2, .85, RBR, .06, True); fag(f, [8.95], .75, 2.1, 3.0, 3, 1, RBR, (.10, .05, .035)); lys(h, f, 6.4, 2.5, 3.5, 4, .55, .55, .5); tag(h, f, 8.8, 3.2, 1.7, 1.25, 2.6, W, (.45, .46, .45), -.6); f.rect(8.8 - .55, 8.8 + .55, 3.4, 4.35, GLASS, -.55); [f.rect(8.8 + a, 8.8 + a + .08, 3.38, 4.38, RBR, -.54) for a in (-.6, -.04, .52)]
kam(h, f, (m,), 2.5, 3.5, 8.0, (.10, .10, .10), .16); [roer(f, x, 2.4) for x in (.12, L - .12)]; bagside(b); sokkel(F, .18, (.04, .04, .042)); f.box(.35, .75, 1.0, 1.35, (.40, .43, .47), .15, 0); bagv(h, q, 7.5, 11.2, 8, 17, 2.4, 1.1, WS, FELT); slut(h)
# ---- the orange outbuilding with worn plaster
OR = (.50, .225, .090); h, q, L, F = hus('Østerbrogade 44, udhuset', (864.4, -735.3), (858.0, -733.6), 6.1, 2.05, OR); f, r, b, l = F; sadel(h, q, 0, L, 0, 6.1, 2.05, 1.95, FELT, 's', (.045, .045, .043), .12); f.box(-.05, L + .05, 1.95, 2.08, (.16, .165, .17), .18, .06); roer(f, L - .15, 1.95)
for Z in ([(.9, 1.0), (1.4, .75), (2.6, 1.0), (3.6, 1.05), (4.3, 1.3), (4.4, 1.7), (3.3, 1.75), (1.6, 1.55), (.8, 1.4)], [(4.9, .15), (5.9, .2), (5.7, .45), (5.0, .4)]): f.poly(Z, (.40, .36, .31), .03)
F2 = mur(h, q, L, L + 2.7, 0, 5.5, 0, 1.4, OR); g = F2[0]; h.slope([(*q(L - .1, -.3), 1.38), (*q(L + 2.9, -.3), 1.38), (*q(L + 2.9, 5.5), 2.0), (*q(L - .1, 5.5), 2.0)], FELT); g.box(-.05, 2.8, 1.3, 1.42, (.16, .165, .17), .32, .2); roer(g, 1.35, 1.35); g.rect(1.6, 2.65, .05, 1.3, OR, .02); bagside(b, .8, 1.6); sokkel(F, .15, (.10, .08, .07)); slut(h)
# ---- no. 46B: red brick gable on the corner of Groennegade, with a carport and a white picket fence
R46 = B(.36, .130, .075); HV = (.62, .62, .61); A6, B6 = (875.2, -741.6), (867.1, -739.5); h, q, L, F = hus('Østerbrogade 46', A6, B6, 9.1, 3.0, R46); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.1, 3.0, 4.2, SK, 'd', R46, .22, W); fag(f, [1.8], .65, 2.2, 1.0, 2, 2, W, (.30, .29, .27)); doer(f, 4.7, .1, 2.35, 1.2, W, .05, True); f.window(L / 2, 3.85, 5.2, .95, 2, 2, W); f.box(L / 2 - .55, L / 2 + .55, 3.72, 3.85, (.30, .29, .27), .08, 0); [f.box(a, a + .8, 2.75, 3.0, R46, .1, 0) for a in (0, L - .8)]
for i in range(18): u = i / 9; f.rect(.12 + i * (L - .4) / 18, .26 + i * (L - .4) / 18, 2.75 + 4.2 * (1 - abs(1 - (i + .5) / 9)), 2.92 + 4.2 * (1 - abs(1 - (i + .5) / 9)), (.24, .085, .05), .05)
qe = Q((873.0, -750.4), A6); E = mur(h, qe, 4.4, 9.05, -.06, 4.2, 0, 5.4, R46); h.parts.pop(); g = E[0]; sadel(h, qe, 4.4, 9.05, -.06, 4.6, 5.4, 1.75, SK, 'd', R46, .2, W); [E[i].window(2.0, 3.8, 5.0, .8, 2, 2, W) for i in (3,)]; g.window(2.4, 3.65, 5.15, 1.7, 3, 2, W); g.box(1.45, 3.35, 3.5, 3.63, (.30, .29, .27), .08, 0)
for x, w in ((1.4, 1.05), (3.35, 1.15)): buet(g, x, .8, 2.45, w, 2, 2, W, .12, 8, .05); g.box(x - w / 2 - .1, x + w / 2 + .1, .66, .79, (.10, .10, .10), .1, 0)
for x in (1.4, 3.1): buet(l, x, 1.0, 2.35, .85, 2, 2, W, .1, 8, .05); l.box(x - .5, x + .5, .86, .98, (.10, .10, .10), .1, 0)
l.box(0, 4.4, 2.75, 3.0, (.24, .085, .05), .1, 0); kvist(h, l, 2.6, 3.4, 1.7, 1.55, 2.4, W, (.40, .41, .41), -.45, 3, W); bagside(b); vin(r, (6.4,), 1, 2.2, 1.0); skorst(h, f, 5.2, 3.2, 6.0, 7.5, (.16, .07, .05), .6); sokkel(F, .25, (.20, .09, .06)); roer(l, l.L - .1, 2.9); slut(h)
h = ny('Østerbrogade 46, carporten'); c0 = HV; q = Q(P(44.6, -7.6), P(40.5, -7.6)); w = 4.0
for x, d in ((.15, .4), (w - .15, .4), (.15, 5.2), (w - .15, 5.2)): p = q(x, d); h.block([(p[0] - .06, p[1] - .06), (p[0] - .06, p[1] + .06), (p[0] + .06, p[1] + .06), (p[0] + .06, p[1] - .06)], 0, 2.25, c0, c0)
h.block([q(-.2, -.3), q(-.2, 5.6), q(w + .2, 5.6), q(w + .2, -.3)], 2.25, 2.55, c0, (.42, .43, .43)); g = h.face(q(0, 5.5), q(w, 5.5)); braedder(g, 0, w, 0, 2.2, (.25, .25, .24), (.13, .13, .13), .2); h.parts = [LineString([q(0, 5.5), q(w, 5.5)]).buffer(.06)]; slut(h)
FE = [(874.9, -751.0), P(54.0, -7.0), P(45.4, -7.0)]
h = ny('Østerbrogade 46, stakittet')
for pts in (FE, FE[::-1]): stakit(h, pts, .95, (.60, .60, .585), .16, .085, 2.2)
h.parts = [LineString(FE).buffer(.05)]; slut(h)
# ---- no. 48: grey-washed corner house with blue sills and plinth
G8, BLA, RB8 = (.40, .405, .41), (.018, .035, .17), (.24, .085, .050); A8, B8 = (899.3, -744.7), (887.0, -741.8); h = ny('Østerbrogade 48'); q = Q(A8, B8); L = math.dist(A8, B8); m = 7.8; F = mur(h, q, 0, m, 0, 6.3, 0, 2.75, G8); f, r, b, l = F
h.slope([(*q(-.2, -.25), 2.55), (*q(m, -.25), 2.55), (*q(m, 5.2), 7.3), (*q(-.2, 5.2), 7.3)], RB8); h.slope([(*q(m, 6.6), 5.6), (*q(-.2, 6.6), 5.6), (*q(-.2, 5.2), 7.3), (*q(m, 5.2), 7.3)], RB8); l.poly([(0, 2.75), (0, 5.85), (1.1, 7.2), (6.3, 2.75)], (.42, .41, .39)); b.rect(0, m, 2.7, 5.7, (.42, .41, .39))
l.poly([(1.2, 7.05), (6.45, 2.45), (6.45, 2.7), (1.2, 7.3)], W, .08); f.box(0, m, 2.55, 2.75, (.44, .43, .41), .08, 0); f.box(-.1, m, 2.68, 2.8, (.33, .35, .36), .3, .16)
def v48(g, x, z0, z1, w=1.15, nx=2): vin(g, (x,), z0, z1, w, nx, 2, W, .09); g.box(x - w / 2 - .12, x + w / 2 + .12, z0 - .16, z0 - .02, BLA, .1, 0)
[v48(f, x, .85, 2.4) for x in (.85, 3.7, 6.75)]; [tag(h, f, x, 3.25, 1.7, 1.45, 3.0, (.085, .065, .055), RB8, -.55) for x in (3.6, 6.35)]; lys(h, f, 1.7, 2.75, 4.55, 5.2, .5, .6, .6); roer(f, 5.4, 2.6)
FX = mur(h, q, 2.3, m, 6.2, 8.3, 0, 5.62, G8); h.lid([g.a for g in FX], 5.62, DG, True)      # the block between the low part and the rear house
F2 = mur(h, q, m, L, -.03, 8.2, 0, 5.4, G8); t, r2, b2, l2 = F2; sadel(h, q, m, L, -.03, 10, 5.4, 2.5, RB8, 'd', G8, .2, (.45, .45, .44)); v48(t, 2.3, .85, 2.45); v48(t, 2.3, 3.85, 5.3)
F3 = mur(h, q, L - 10.3, L, 8.2, 20.2, 0, 5.5, G8); valm(h, q, L - 10.3, L, 8.2, 20.2, 5.5, 3.6, RB8, .2); w3 = F3[1]
[v48(r2, x, .9, 2.4) for x in (1.9, 4.4, 6.9)]; [v48(r2, x, 3.8, 5.2) for x in (1.9, 4.4, 7.0)]; [v48(w3, x, .9, 2.4, w) for x, w in ((.55, .95), (2.1, 1.0), (4.9, 1.05), (7.6, 1.05), (10.3, 1.05))]; [v48(w3, x, 3.8, 5.1, w, n) for x, w, n in ((1.3, 1.9, 3), (4.9, 1.05, 2), (7.6, 1.05, 2), (10.3, 1.05, 2))]
[v48(F3[3], x, z, z + 1.35, 1.0) for x in (2, 5, 8) for z in (1.0, 3.85)]; [v48(F3[2], x, z, z + 1.35, 1.0) for x in (2, 5, 8) for z in (1.0, 3.85)]
for g in (f, t, r2, w3, l, F3[2], F3[3]): g.rect(0, g.L, 0, .35, BLA, .04)
roer(w3, .1, 5.3); l.rect(.7, 1.6, .1, 2.2, (.10, .10, .10), .03); l.label(4.7, 2.65, 1.2, .5, .06, '48a', '#f2f2f0'); slut(h)
MO = (.030, .040, .042); h = ny('Østerbrogade 48, muren'); a0, a1 = P(77.0, -6.7), P(84.3, -6.7); FP = [(a0[0] + (a1[0] - a0[0]) * u, a0[1] + (a1[1] - a0[1]) * u) for u in (0, .19, .38, .58, .70)]
for a, c in zip(FP, FP[1:]):
    for u, v in ((a, c), (c, a)): g = h.face(u, v); braedder(g, 0, g.L, .1, 1.75, MO, (.015, .02, .021), .16)
for p in FP: h.block([(p[0] - .16, p[1] - .16), (p[0] - .16, p[1] + .16), (p[0] + .16, p[1] + .16), (p[0] + .16, p[1] - .16)], 0, 1.9, (.42, .41, .39), (.05, .05, .055))
h.parts = [LineString([FP[0], FP[-1]]).buffer(.1)]; slut(h)
# ---- no. 50: double house, lilac plaster to the east and old-rose brick to the west
LI, RO = (.355, .365, .43), B(.36, .185, .150); h, q, L, F = hus('Østerbrogade 50', (922.7, -751.1), (907.4, -747.0), 8.0, 2.65, LI); f, r, b, l = F; m = 7.72; f.rect(m, L, 0, 2.65, RO, .03); b.rect(0, L - m, 0, 2.65, RO, .03); r.rect(0, 8, 0, 2.65, RO, .03)
for x0, x1, t in ((-.12, m, RT), (m, L + .12, FELT)): h.slope([(*q(x0, -.25), 2.43), (*q(x1, -.25), 2.43), (*q(x1, 4), 6.1), (*q(x0, 4), 6.1)], t); h.slope([(*q(x1, 8.25), 2.43), (*q(x0, 8.25), 2.43), (*q(x0, 4), 6.1), (*q(x1, 4), 6.1)], t)
l.poly([(0, 2.65), (8, 2.65), (4, 6.1)], (.40, .40, .40)); r.poly([(0, 2.65), (8, 2.65), (4, 6.1)], RO); kam(h, f, (m - .05,), 2.65, 3.45, 8, RT, .24); f.box(-.05, L + .05, 2.48, 2.64, (.17, .175, .18), .24, .08); sokkel(F, .2, (.025, .028, .032))
fag(f, (1.55, 4.4), .85, 2.15, 1.9, 4, 1, W, (.06, .06, .065)); f.rect(6.4, 7.55, .12, 2.2, W, .035); doer(f, 6.85, .12, 2.15, .8, W, .05, True); f.rect(7.3, 7.5, 1.0, 2.05, GLASS, .05); f.label(6.95, 2.38, .4, .22, .03, '50', '#2a2a2e'); doer(f, 8.45, .15, 2.2, 1.0, W, .05, True)
fag(f, (10.15, 11.6, 13.05, 14.5), .8, 2.1, .85, 2, 2, W, (.17, .10, .085)); tag(h, f, 4.7, 3.3, 1.45, 1.25, 2.6, (.17, .185, .20), RT, -.55); kvist(h, f, 10.9, 3.3, 1.65, 1.35, 2.6, (.24, .26, .285), (.20, .215, .235), -.55, 3, (.22, .24, .27)); f.window(10.9, 3.45, 4.45, 1.35, 3, 2, W, .07, -.5); lys(h, f, 2.0, 2.65, 3.45, 4, .5, .8, .8)
[roer(f, x, 2.5) for x in (.12, L - .12)]; bagside(b); l.window(4, 3.8, 4.8, .8, 2, 2, W); bagv(h, q, .5, 4.5, 8, 17.5, 2.6, 1.2, LI, FELT); bagv(h, q, 9.5, 13.5, 8, 17, 2.6, 1.2, RO, FELT); f.box(9.2, 9.65, .95, 1.4, BL_, .16, .02); slut(h)
# ---- nos. 52-54: yellow brick
Y4, Y2 = B(.58, .39, .19), B(.50, .36, .23); h, q, L, F = hus('Østerbrogade 52-54', (936.4, -754.7), (925.4, -751.8), 8.2, 2.85, Y4); f, r, b, l = F; m = 5.75; f.rect(m, L, 0, 2.85, Y2, .03); b.rect(0, L - m, 0, 2.85, Y2, .03); r.rect(0, 8.2, 0, 2.85, (.30, .285, .255), .03); l.rect(0, 8.2, 0, 2.85, (.56, .43, .20), .03)
sadel(h, q, 0, L, 0, 8.2, 2.85, 3.55, BT, 's', (.30, .285, .255), .1); l.poly([(0, 2.85), (8.2, 2.85), (4.1, 6.4)], (.56, .43, .20), .02); kam(h, f, (m - .05,), 2.85, 3.55, 8.2, (.38, .29, .17), .22); f.box(-.05, L + .05, 2.62, 2.84, (.33, .26, .14), .1, 0); sokkel(F, .22, (.035, .035, .037)); f.rect(m, L, 0, .22, (.42, .42, .40), .05)
fag(f, (1.25, 3.15), .85, 2.3, 1.0, 2, 3, W, (.045, .045, .05)); doer(f, 4.95, .15, 2.35, .9, W, .05, True); doer(f, 6.45, .2, 2.35, .9, W, .05, True); fag(f, (8.3, 10.15), .95, 2.3, .95, 2, 2, W, (.38, .30, .18)); f.box(6.0, 6.95, 0, .18, (.33, .32, .30), .5, 0); f.label(4.95, 2.55, .35, .2, .1, '54', '#2a2a2a'); [lys(h, f, x, 2.85, 3.55, 4.1, .5, .85, .9) for x in (4.3, 7.0)]
f.box(3.85, 4.3, 1.2, 1.7, BL_, .16, 0); [l.window(x, 3.7, 4.7, .45, 1, 1, (.13, .085, .06)) for x in (3.4, 4.8)]; [r.window(x, 3.7, 4.7, .75, 2, 2, W) for x in (2.9, 5.0)]; skorst(h, f, 2.4, 4.3, 6.0, 7.3, (.30, .12, .07), .6); [roer(f, x, 2.7) for x in (.12, L - .12)]; bagside(b); bagv(h, q, .5, 4.5, 8.2, 16, 2.6, 1.2, Y4, BT); slut(h)
# ---- no. 56: orange-red brick with arched windows and a flight of steps
R56 = B(.42, .165, .080); h, q, L, F = hus('Østerbrogade 56', (948.9, -758.2), (942.1, -756.4), 9.0, 3.5, R56); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.0, 3.5, 3.6, SK, 's', R56, .1); f.box(0, L, 3.25, 3.48, B(.30, .11, .055), .12, 0); [f.box(.05 + i * .3, .2 + i * .3, 3.0, 3.25, B(.30, .11, .055), .08, 0) for i in range(int(L / .3))]; sokkel(F, .85, (.15, .155, .165))
for x in (1.1, 2.95): buet(f, x, 1.45, 2.75, 1.0, 1, 1, (.50, .51, .52), .14, 8, .05); f.box(x - .65, x + .65, 1.3, 1.44, (.14, .06, .04), .1, 0)
f.rect(4.2, 5.6, .55, 2.75, (.45, .46, .47), .04); doer(f, 4.98, .55, 2.6, 1.0, (.48, .49, .50), .055, True); G.trappe(h, f, 5.0, 2.0, .55, 3, (.24, .235, .22), .32); f.box(5.85, 6.25, 1.25, 1.65, (.16, .17, .18), .15, 0); f.box(-.05, L + .05, 3.42, 3.54, (.38, .40, .41), .2, .08); roer(f, L - .1, 3.4)
[buet(r, x, 4.0, 5.3, .75, 1, 1, (.50, .51, .52), .1, 8, .05) for x in (3.6, 5.1)]; bagside(b); skorst(h, f, 4.6, 4.9, 6.6, 8.2, (.30, .11, .06), .7); bagv(h, q, 2.5, 6.5, 9, 14.5, 2.7, .9, (.20, .035, .03), FELT); slut(h)
h = ny('Østerbrogade 56, gårdmuren'); q = Q((942.0, -756.9), (935.9, -755.2)); F = mur(h, q, 0, 4.1, 0, .3, 0, 2.2, R56); h.lid([g.a for g in F], 2.24, (.34, .36, .38), True); f = F[0]; f.box(-.03, 4.13, 2.12, 2.26, (.34, .36, .38), .06, -.3); f.rect(0, 4.1, 0, .35, (.15, .155, .165), .03); braedder(f, .75, 1.65, .15, 2.1, (.38, .39, .40), (.24, .25, .26), .16); g = h.face(q(4.1, .1), q(6.15, .1)); g.rect(0, g.L, .05, 2.2, (.16, .145, .11)); linjer(g, 0, g.L, .05, 2.2, .16, (.08, .07, .055)); g = h.face(q(6.15, .15), q(4.1, .15)); g.rect(0, g.L, .05, 2.2, (.16, .145, .11)); h.parts = [LineString([q(0, .15), q(6.15, .15)]).buffer(.15)]; slut(h)

# ================= gardens on the north side (d 7.2 is the edge of the pavement)
hegn = lambda n, a, b, z, c, m, st=.16, vand=False: _hegn(n, a, b, z, c, m, st, vand)
# the road's centre line east of Pontoppidansgade is moved 1 m north by hand in by_osm.json: with the map's line the raised cycle track ran into nos. 52-56
def _hegn(n, a, b, z, c, m, st, vand):
    h = ny(n)
    for u, v in ((a, b), (b, a)): g = h.face(u, v); g.rect(0, g.L, .05, z, m, .0); [g.box(0, g.L, .08 + i * st, .08 + i * st + st * .72, c, .03, 0) for i in range(int((z - .08) / st))] if vand else braedder(g, 0, g.L, .05, z, c, m, st)
    h.parts = [LineString([a, b]).buffer(.06)]; slut(h)
def hk(n, a, b, w=1.1, z=1.9, c=(.060, .080, .022), seed=1): h = ny(n); G.haek(h, a, b, w, z, seed, c, 9); slut(h)
def smede(n, C, z=1.1, base=.3):                                                 # black iron fence on a low stone kerb
    h = ny(n)
    for a, c in zip(C, C[1:]):
        if base: bar(h, a, c, .25, base, (.27, .26, .24), (.33, .32, .30), False)
        for u, v in ((a, c), (c, a)): g = h.face(u, v); [g.rect(0, g.L, u_, u_ + .035, BL_, .02) for u_ in (base + .1, z)]; [g.rect(i * .13, i * .13 + .02, base, z + .12, BL_, .015) for i in range(int(g.L / .13))]; k = max(1, round(g.L / 2.4)); [g.box(i * g.L / k - .03, i * g.L / k + .03, 0, z + .25, BL_, .03, -.03) for i in range(k + 1)]
    h.parts = [LineString(C).buffer(.06)]; slut(h)
hk('Østerbrogade 51, hækken', P(15.0, 14.5), P(15.0, 9.4), 1.6, 2.2, (.040, .070, .028), 1); hk('Østerbrogade 51, thujaen', P(17.0, 9.6), P(17.0, 8.6), 1.0, 2.4, (.050, .085, .028), 2); hk('Østerbrogade 53, laurbærrene', P(22.0, 9.6), P(28.8, 9.6), 1.9, 1.7, (.055, .095, .026), 4)
def cypres(n, p, z, w):                                                        # slim dark column, narrower towards the top
    import random; R_ = random.Random(int(p[0] * 10)); h = ny(n); m = 9; T = [(0, .7), (.12, 1), (.45, .95), (.75, .66), (.92, .34), (1, .05)]
    K = [[(p[0] + w * k * math.cos(2 * math.pi * j / m), p[1] + w * k * math.sin(2 * math.pi * j / m), z * u) for j in range(m)] for u, k in T]
    for a, c in zip(K, K[1:]):
        for j in range(m): v = R_.uniform(.75, 1.25); h.quad([a[j], a[(j + 1) % m], c[(j + 1) % m], c[j]], (.030 * v, .052 * v, .022 * v))
    h.parts = [Point(p).buffer(w)]; slut(h)
cypres('Østerbrogade 61, cypressen', P(71.9, 10.8), 5.9, .6); cypres('Østerbrogade 61, cypressen 2', P(73.0, 11.1), 5.7, .55); cypres('Østerbrogade 59, cypressen', P(69.0, 12.6), 3.4, .45)
[cypres('Østerbrogade 59, busk %d' % i, P(s_, 8.9), 1.6, .38) for i, s_ in enumerate((62.6, 65.0, 67.3, 69.3))]
h = ny('Østerbrogade, el-skabene'); SKB = (.15, .15, .125)
for s, w, z in ((23.3, .7, 1.05), (24.3, .95, 1.3), (25.3, .7, 1.05), (26.0, .3, 1.4)): q = Q(P(s, 7.6), P(s + w, 7.6)); h.block([q(0, 0), q(0, .4), q(w, .4), q(w, 0)], 0, z, SKB, (.19, .19, .16))
h.parts = [LineString([P(23.3, 7.8), P(26.3, 7.8)]).buffer(.2)]; slut(h)
h = ny('Østerbrogade 55, bedet'); BD = [P(33.6, 8.0), P(41.2, 8.0), P(43.0, 12.4)]; [bar(h, a, c, .25, .35, (.30, .29, .265), (.36, .35, .33)) for a, c in zip(BD, BD[1:])]; slut(h); hk('Østerbrogade 55, buskene', P(36, 9.2), P(40.6, 9.4), 1.3, .85, (.080, .095, .035), 6)
FL, FM = (.045, .047, .050), (.020, .021, .023); hegn('Østerbrogade 57, flethegnet', P(48.0, 8.0), P(56.4, 8.0), 1.35, FL, FM, .09, True); hegn('Østerbrogade 57, sidehegnet', P(48.0, 8.0), P(46.9, 12.4), 1.35, FL, FM, .09, True); hk('Østerbrogade 57, buskene', P(50.4, 10.6), P(55.6, 10.8), 1.6, 1.5, (.060, .085, .026), 7); smede('Østerbrogade 57, jernhegnet', [P(56.5, 8.0), P(56.5, 13.2)], 1.3, 0)
smede('Østerbrogade 59, jernhegnet', [P(60.8, 13.0), P(60.8, 8.1), P(70.0, 8.1), P(70.0, 12.2)]); hk('Østerbrogade 65, hækken', P(116.4, 9.7), P(118.2, 9.7), 1.1, 1.55, (.055, .050, .024), 8); hk('Østerbrogade 65, bøgen', P(118.7, 9.7), P(121.0, 9.7), 1.2, 1.6, (.060, .070, .022), 9); hk('Østerbrogade 65, den gule busk', P(122.6, 9.8), P(124.8, 9.8), 1.5, 1.4, (.17, .18, .040), 10); hk('Østerbrogade 65, enebærrene', P(125.2, 9.8), P(128.0, 9.8), 1.7, 1.15, (.050, .080, .030), 11)
h = ny('Østerbrogade 65, stenmuren'); [bar(h, a, c, .3, .4, (.28, .25, .215), (.33, .30, .26)) for a, c in ((P(115.9, 8.6), P(125.0, 8.7)), (P(115.9, 8.6), P(115.9, 11.5)))]; slut(h)
for i, (s, d) in enumerate(((22.7, 6.9), (61.4, 6.9), (93.9, 7.7), (128.4, 8.2))):                  # lamps
    h = ny('Østerbrogade ved Grønnegade, lampe %d' % (i + 1)); x, y = P(s, d); c = (.35, .37, .38); m = 8; ring = lambda a, b_, r: [(a + r * math.cos(-2 * math.pi * j / m), b_ + r * math.sin(-2 * math.pi * j / m)) for j in range(m)]
    h.block(ring(x, y, .09), 0, 1.3, c, c); h.block(ring(x, y, .055), 1.3, 8, c, c); t = P(s, d - 1.1); f = h.face((x, y), t); f.box(0, f.L, 7.94, 8.02, c, .04, -.04); h.block(ring(*t, .27), 7.78, 7.98, (.20, .21, .22), c); h.lid(ring(*t, .24), 7.77, (.75, .74, .68), True); h.parts = [Polygon(ring(x, y, .1))]; slut(h)

# the houses on the south side stand close to the cycle track, and the collision grid has 1 m cells: their solid part starts .7 m behind the front
from shapely.affinity import translate
for h in HOUSES:
    if h.name in ('Østerbrogade 42-44', 'Østerbrogade 44, udhuset', 'Østerbrogade 48', 'Østerbrogade 50', 'Østerbrogade 52-54', 'Østerbrogade 56'): h.parts = [translate(g, -.19, -.67) for g in h.parts]

OSM = (614429514, 614430167, 614431236, 614431596, 614430066, 614429240, 614431650, 614431684, 614427378, 614430403, 614431103)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM] + [Polygon([(937.8, -710.1), (937.7, -710.4), (925.0, -707.6), (926.3, -701.3), (939.9, -704.3), (939.6, -705.5), (948.0, -707.3), (952.8, -685.4), (958.9, -686.7), (959.4, -684.4), (960.4, -684.6), (961.6, -679.0), (971.0, -681.0), (968.6, -693.8), (958.0, -691.5), (955.2, -704.6), (960.6, -705.8), (957.7, -721.9), (956.0, -727.1), (956.8, -727.2), (954.7, -736.8), (918.7, -729.1), (920.7, -720.0), (928.7, -721.7), (930.3, -714.4), (945.7, -717.7), (947.0, -712.1)]).buffer(.1)]
SLID, GRUS, AS_, BRO = (84, 82, 78), (112, 108, 100), (70, 70, 71), (92, 86, 78)
_b = lambda s0, s1, d0, d1: Polygon([P(s0, d0), P(s1, d0), P(s1, d1), P(s0, d1)])
PAVED = [(_b(5.0, 13.6, 5.5, 15.8), SLID), (_b(17.8, 20.6, 5.5, 15.8), SLID), (_b(30.4, 33.4, 5.5, 16), SLID), (_b(34, 43, 12.6, 16), SLID), (_b(43.2, 46.4, 5.5, 26), BRO), (_b(57.4, 60.0, 5.5, 24), GRUS), (_b(60.6, 70, 9, 14), GRUS), (_b(70, 71.4, 7, 14), GRUS), (_b(87.6, 114.6, 5.5, 16.8), AS_), (_b(128.6, 131.8, 6.8, 26), SLID),
    (Polygon([P(40.2, -6), P(54.2, -6), P(54.2, -11), P(40.2, -16)]), AS_), (Polygon([P(76.8, -6), P(84.8, -6), P(84.8, -18), P(76.8, -18)]), SLID)]
PAVED = [(p.buffer(1.3, join_style=2), c) for p, c in PAVED]      # 2 m cells in the ground picture
_L = [_b(14.4, 33.6, 7.4, 16), _b(34, 42.4, 8, 12.6), _b(48, 56.4, 8, 14), _b(71.4, 80.4, 7.4, 13.4), _b(116, 128.6, 8, 15.6)]
_U = unary_union([p for p, c in PAVED]); LAWNS = [g for p in _L for g in getattr(p.difference(_U), 'geoms', [p.difference(_U)]) if g.area > 1]
NYTRAE = [(*P(s, d), k) for s, d, k in ((23.4, 10.6, .85), (27.2, 10.4, .7), (77.6, 10.4, .4), (52, 10.8, .55), (46.0, -20, .9), (81.0, -22, .8), (110, 45, 1.0))]
