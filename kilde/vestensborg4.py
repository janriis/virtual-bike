# Vestensborg Alle from the green at Noerre Boulevard to Merkurs Plads, both sides.
# Reference only, no imagery included: Street View by Google and building outlines from OpenStreetMap. The villas between the green and Ingemannsgade were
# only photographed in September 2019 (Jan accepted that on 2026-12-30); the corner by the service road, no. 67 and everything further out is September 2025.
# Guessed: all backs and yards, the whole house on the corner of Kingosgade (blurred on Street View), and what the hedges hide of nos. 67 and 71.
import math
from shapely.geometry import Polygon
import gadehuse as G
from gadehuse import B, TILE, GLASS, bar, haek, railing, trappe
from strandgade import W, BL_, DG, CON, doer, lys, roer, skorst, garage
from brogade import spids, kugle
import vestensborg3 as V3
from vestensborg2 import vi, halvvalm, FELT, side
from vestensborg3 import RED, ORA, YEL, HV, OTG, BTG, MRK, GRON

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
_g = [(k, getattr(V3, k)) for k in ('ring', 'bund', 'flat', 'tip', 'fals', 'bagtrin', 'sten', 'stakit')]
globals().update(_g)
V = lambda t, o: (399.4 + .699 * t - .715 * o, 749.1 + .715 * t + .699 * o)          # t metres along the road from the green, o to the left (west)
STEN, LYSG, GRA = (.36, .34, .31), (.47, .50, .51), (.085, .090, .098)
GR1, GR2, GR3 = (.045, .085, .022), (.055, .090, .026), (.034, .070, .020)
def H(h, t0, t1, o, z, seed, c=GR1, w=1.0): haek(h, V(t0, o), V(t1, o), w, z, seed, c)
def K(h, t, o, z, r, seed, c=GR2): kugle(h, *V(t, o), z, r, seed, c)
def stolpe(h, t, o, z=1.3, w=.5, c=STEN): h.block([V(t + a * w / 2, o + b * w / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], 0, z, c, c)
def skoert(h, q, x0, x1, d1, zt, zb, roof, dybt=.5):                      # tiles drawn down over the upper part of both side walls
    A = lambda s, d, z: (*q(s, d), z)
    h.slope([A(x0 - dybt, d1, zb), A(x0 - dybt, .15, zb), A(x0 - .05, .15, zt), A(x0 - .05, d1, zt)], roof); h.slope([A(x1 + dybt, .15, zb), A(x1 + dybt, d1, zb), A(x1 + .05, d1, zt), A(x1 + .05, .15, zt)], roof)
def karnap(h, f, P, z, c, tag, win):                                      # bay window on an outline [(x, out)], windows as (side, middle, bottom, top, width, panes)
    R = [f.p(x, 0, o)[:2] for x, o in P]; h.block(R, 0, z, c, FELT); h.parts.append(Polygon(R).buffer(.02)); g = [h.face(a, b) for a, b in zip(R, R[1:])]
    top = [f.p(x + (.15 if i == len(P) - 1 else -.15 if i == 0 else 0), 0, o + .15 * (o > .1))[:2] for i, (x, o) in enumerate(P)]; h.block(top, z, z + .16, tag, tag); [vi(g[i], x, z0, z1, w, n) for i, x, z0, z1, w, n in win]

# ==== east side
# ---- the corner of Noerre Boulevard: dark red brick, hipped main roof, a gable with a cut tip to the north, dark window frames
BLG = (.060, .068, .072); h = ny('Hjørnehuset ved Nørre Boulevard'); RB = B(.285, .098, .054); HT = (.27, .082, .036); q = Q((398.0, 730.4), (399.0, 719.9)); L = 10.55; F = mur(h, q, 0, L, 0, 9.4, 0, 6.8, RB); f, r, b, l = F; valm(h, q, 0, L, 0, 9.4, 6.8, 4.0, HT, .35)
nq = Q((407.1, 732.9), (401.0, 732.3)); N = mur(h, nq, 0, 6.1, 0, 5.0, 0, 6.8, RB); halvvalm(h, nq, 6.1, 5.0, 6.8, 3.2, 8.7, HT, RB); n = N[0]; [vi(n, 4.3, z, z + 1.15, .9, 2, BLG) for z in (4.6, 1.9)]; n.window(4.1, 7.2, 8.0, .55, 1, 2, BLG, .06)
karnap(h, f, [(.1, 0), (.25, .5), (2.55, .5), (2.7, 0)], 3.65, RB, (.10, .11, .12), []); g = h.face(f.p(.25, 0, .5)[:2], f.p(2.55, 0, .5)[:2]); g.window(1.15, 1.9, 3.35, 2.1, 3, 1, BLG, .08)
[vi(f, x, z, z + 1.25, w, 3, BLG) for x, z, w in ((1.4, 4.7, 2.0), (4.7, 4.7, 1.9), (4.7, 1.95, 1.9), (8.4, 4.7, 1.9), (8.4, 1.95, 1.9))]; kvist(h, f, 2.6, 7.3, 2.2, 1.35, 1.8, BLG, DG, -.7, 3); skorst(h, f, 3.0, 4.7, 9.8, 11.5, (.30, .10, .055), .7); roer(f, .1, 6.7)
h.slope([(*q(L + .5, .05), 4.25), (*q(L + .5, 9.4), 4.25), (*q(L + .06, 9.4), 6.85), (*q(L + .06, .05), 6.85)], HT); r.box(-.05, 9.4, 4.12, 4.28, RB, .42, 0); r.rect(0, 9.4, .0, 4.15, RB, .02); kvist(h, r, 6.4, 7.5, 1.5, 1.25, 1.8, BLG, DG, -1.3, 3)      # towards Niels Hemmingsens Vej: tiles drawn down over the upper storey, a flat dormer in the roof
P_ = [nq(3.4, -1.6), nq(6.9, -1.6), nq(6.9, 0), nq(3.4, 0)]; A = lambda s, d, z: (*nq(s, d), z); h.slope([A(3.2, -1.8, 3.1), A(7.1, -1.8, 3.1), A(6.6, 0, 4.4), A(3.7, 0, 4.4)], BTG); h.slope([A(7.1, -1.8, 3.1), A(7.1, 0, 3.1), A(6.6, 0, 4.4), A(6.6, 0, 4.4)], BTG); h.slope([A(3.2, 0, 3.1), A(3.2, -1.8, 3.1), A(3.7, 0, 4.4), A(3.7, 0, 4.4)], BTG); bund(h, P_, 3.1, (.30, .28, .26))
[h.block([nq(x - .08, -1.55), nq(x + .08, -1.55), nq(x + .08, -1.39), nq(x - .08, -1.39)], 0, 3.1, HV, HV) for x in (3.5, 6.8)]; n.box(3.4, 5.0, 0, .9, RB, 1.5, 0); n.window(4.2, 1.2, 2.8, 1.4, 2, 2, BLG, .07); doer(n, 5.6, .5, 2.7, .9, (.16, .05, .025), .05, True)
[vi(t, x, z, z + 1.2, 1.2, 2, BLG) for t in (r, b) for x in (2.6, 6.6) for z in (1.9, 4.7)]; H(h, -10.6, -14.6, -9.6, 1.0, 500, GR2); [kugle(h, *f.p(x, 0, 1.2)[:2], .4, .55, 501 + i, GR2) for i, x in enumerate((.6, 2.0, 3.6, 5.4, 7.4, 9.4))]; slut(h)
h = ny('Hjørnehuset, hegn'); a, b_, c_ = V(2.4, -8.7), V(-10.2, -8.7), V(-13.6, -8.7)
for p, s_, z in ((a, b_, 1.85), (b_, c_, 1.0)):
    bar(h, p, s_, .05, z, (.040, .042, .045)); f = h.face(s_, p); g = h.face(p, s_); [t.rect(0, t.L, .08 + i * .165, .2 + i * .165, GRA, .035) for t in (f, g) for i in range(int(z / .165))]
slut(h)
h = ny('Pavillon ved Nørre Boulevard'); q = Q((410.0, 715.2), (412.7, 720.1)); F = mur(h, q, 0, 5.6, -5.7, 0, 0, 2.6, RB); valm(h, q, 0, 5.6, -5.7, 0, 2.6, 2.6, OTG, .5); slut(h)
# ---- the pair of small board gables with black garage doors, and the carport beside them
h = ny('Dobbeltgarage med gavle'); q = Q((411.6, 748.7), (404.9, 741.9)); L = 9.55
for x0 in (0, 3.05): F = mur(h, q, x0, x0 + 3.05, 0, 5.8, 0, 2.35, LYSG); sadel(h, q, x0, x0 + 3.05, 0, 5.8, 2.35, 1.75, OTG, 'd', LYSG, .1, (.050, .052, .058)); f = F[0]; garage(f, 1.52, 2.7, 2.1, (.042, .042, .045)); [f.rect(0, 3.05, .15 * i, .15 * i + .015, (.36, .39, .40), .012) for i in range(1, 16)]; [f.rect(.15 + i * .13, 2.9 - i * .13, 2.45 + .15 * i, 2.465 + .15 * i, (.36, .39, .40), .012) for i in range(10)]
K_ = [q(6.1, .3), q(9.4, .3), q(9.4, 5.8), q(6.1, 5.8)]; h.block(K_, 2.1, 2.3, GRA, FELT); bund(h, K_, 2.1, (.2, .2, .2)); [h.block([q(a, d), q(a + .1, d), q(a + .1, d + .1), q(a, d + .1)], 0, 2.1, GRA, GRA) for a in (9.25,) for d in (.4, 5.6)]; slut(h)
# ---- the white plastered villa: long roof with the eaves to the street, white pointed dormer, black boards
h = ny('Hvid villa med tagkvist'); q = Q((423.4, 756.1), (416.6, 749.2)); L = 9.69; F = mur(h, q, 0, L, 0, 10, 0, 3.8, (.50, .50, .48)); f, r, b, l = F; sadel(h, q, 0, L, 0, 10, 3.8, 5.0, BTG, 's', (.53, .50, .43), .5, (.042, .044, .052))
spids(h, f, 5.2, 4.8, 1.5, .95, .75, 2.0, W, BTG, -.75, 2); doer(f, 2.7, 1.15, 3.1, 1.0, (.055, .040, .035), .05, True); vi(f, 6.6, 2.0, 3.15, 2.0, 4); f.window(7.3, .15, .6, .8, 2, 1, W, .06); bagtrin(h, f, 2.7, 1.6, 1.15, 6, CON); railing(h, f.p(3.6, 0, .1)[:2], f.p(3.6, 0, 1.9)[:2], .9, 1.8, BL_, .2)
[vi(t, x, z, z + 1.15, 1.2, 2) for t in (r, l) for x, z in ((3.6, 4.9), (6.2, 4.9), (3.0, 1.9), (7.2, 1.9))]; skorst(h, f, 7.0, 5.0, 8.4, 9.6, (.33, .12, .065), .8); roer(f, 9.5, 3.7); [stolpe(h, t, -8.8) for t in (19.4, 18.1, 12.3, 9.4)]; H(h, 23.7, 19.9, -8.8, 1.05, 510); H(h, 17.8, 12.6, -8.8, 1.05, 511)
H(h, 9.1, 8.5, -8.8, 1.1, 512); stakit(h, V(12.0, -8.8), V(9.7, -8.8), .95, (.42, .44, .45), .12); haek(h, V(23.8, -8.8), V(23.8, -14.5), .9, 1.1, 513, GR1); slut(h)
# ---- red brick gable to the street with a round vent, garage on the south side
h = ny('Rød gavl med garage'); q = Q((432.6, 764.6), (427.7, 759.5)); L = 7.07; F = mur(h, q, 0, L, 0, 9.6, 0, 4.1, ORA); f, r, b, l = F; fals(h, q, L, 9.6, 4.1, 4.4, BTG, ORA, (.16, .055, .03), .12); vi(f, 3.2, 4.65, 5.85, 1.5, 3); f.poly([(3.53 + .2 * math.cos(i * math.pi / 5), 6.95 + .2 * math.sin(i * math.pi / 5)) for i in range(10)], (.30, .27, .24), .03)
doer(f, 1.05, .55, 2.05, .85, W, .05, True); f.window(1.05, 2.5, 2.98, .9, 2, 1, W, .07); [vi(f, x, 1.85, 3.0, 1.0, 2) for x in (3.0, 5.1)]; f.window(3.0, .1, .6, 1.05, 2, 1, W, .06); trappe(h, f, 1.05, 1.3, .55, 3, CON); g_ = mur(h, q, L, L + 2.9, 1.7, 7.4, 0, 2.95, ORA); fladt(h, g_, 3.0, (.20, .075, .045)); garage(g_[0], 1.45, 2.4, 2.25, W)
[lys(h, l, x, 4.1, 4.4, L / 2, t) for x, t in ((6.6, .3), (4.6, .5))]; [vi(t, x, 1.85, 3.0, 1.1, 2) for t in (l, r) for x in (3.0, 7.8)]; skorst(h, f, L / 2 - .5, 6.4, 7.7, 9.3, (.30, .10, .055), .65)
for i, (t, o, r_, c) in enumerate(((34.2, 10.2, 1.0, (.075, .095, .022)), (32.4, 10.6, .8, GR3), (31.0, 10.0, .95, GR3), (28.9, 9.4, .45, GR2), (28.4, 10.6, .7, GR1), (28.6, 9.4, .45, GR1), (33.2, 9.4, .55, GR1))): K(h, t, -o, .3 + r_ * .5, r_, 520 + i, c)
slut(h)
# ---- two hipped villas in red brick, tiles drawn down over the sides, bay windows; the first has its bay to the south
h = ny('Valmet villa med karnap 1'); q = Q((444.0, 775.2), (437.6, 768.7)); L = 9.12; F = mur(h, q, 0, L, 0, 9.1, 0, 6.6, RED); f, r, b, l = F; valm(h, q, 0, L, 0, 9.1, 6.6, 4.4, OTG, .35); skoert(h, q, 0, L, 9.1, 6.6, 4.7, OTG); [vi(f, x, 4.8, 5.95, 1.95, 4) for x in (1.95, 6.1)]; vi(f, 1.95, 1.85, 3.2, 1.95, 4)
karnap(h, f, [(3.3, 0), (4.9, .75), (9.15, .75), (9.15, 0)], 4.35, RED, (.12, .11, .105), [(0, .9, 1.85, 3.2, 1.2, 2), (1, 2.9, 1.85, 3.2, 1.9, 4)]); vi(r, 1.6, 1.9, 3.1, 1.2, 2); [vi(t, x, 1.9, 3.1, 1.2, 2) for t in (l, r) for x in (4.5, 7.4)]; skorst(h, f, 5.6, 5.4, 9.9, 11.5, (.20, .10, .07), .75); roer(f, 9.0, 6.5)
H(h, 50.0, 39.2, -8.8, 1.25, 530); H(h, 44.5, 37.0, -10.0, 1.75, 531, GR3); [K(h, t, -10.4, .5, .55, 532 + i, c) for i, (t, c) in enumerate(((49.2, (.030, .055, .020)), (46.8, GR2)))]; slut(h)
h = ny('Valmet villa med karnap 2'); q = Q((454.1, 786.4), (447.9, 780.1)); L = 8.84; F = mur(h, q, 0, L, 0, 9.0, 0, 6.8, RED); f, r, b, l = F; valm(h, q, 0, L, 0, 9.0, 6.8, 4.3, OTG, .35); skoert(h, q, 0, L, 9.0, 6.8, 4.9, OTG); [vi(f, x, 4.8, 6.0, 1.6, 3) for x in (2.5, 5.95)]; vi(f, 6.1, 1.9, 3.2, 1.7, 3)
karnap(h, f, [(.5, 0), (1.35, .85), (3.45, .85), (4.3, 0)], 3.75, RED, W, [(0, .6, 1.85, 3.25, .7, 1), (1, 1.05, 1.85, 3.25, 1.75, 3), (2, .6, 1.85, 3.25, .7, 1)]); T = [f.p(x, 3.9, o) for x, o in ((.3, 0), (1.25, 1.05), (3.55, 1.05), (4.5, 0))]; t0, t1 = f.p(1.5, 4.5, 0), f.p(3.3, 4.5, 0); [h.slope(s_, (.050, .050, .055)) for s_ in ([T[1], T[2], t1, t0], [T[0], T[1], t0, t0], [T[2], T[3], t1, t1])]
[f.rect(.35 + .001 * i, .47, 5.2 + i * .28, 5.33 + i * .28, (.10, .045, .03), .03) for i in range(4)]; [vi(t, x, 1.9, 3.1, 1.2, 2) for t in (l, r) for x in (3.0, 6.8)]; kvist(h, r, 3.2, 5.1, 1.1, 1.2, .8, W, OTG, .35, 1); skorst(h, f, 4.0, 5.2, 10.0, 11.7, (.18, .10, .07), .75); roer(f, .1, 6.7)
H(h, 65.6, 56.7, -8.9, 1.55, 540); H(h, 69.0, 67.1, -8.9, 1.55, 541); [K(h, t, -10.0, 2.1, .72, 542 + i, GR2) for i, t in enumerate((61.0, 57.6))]; h.block([V(a, o) for a, o in ((68.0, -9.4), (68.0, -8.5), (64.9, -8.5), (64.9, -9.4))][::-1], 2.05, 2.6, GR1, GR2)
[h.block([V(a, o) for a, o in ((t, -9.4), (t, -8.5), (t - .9, -8.5), (t - .9, -9.4))][::-1], 0, 2.1, GR1, GR2) for t in (68.0, 65.8)]; haek(h, V(53.6, -8.8), V(53.6, -14.8), .9, 1.5, 544, GR2); slut(h)
# ---- red brick with a tall front gable, a lower wing with the door on the north side and a garage on the south side
h = ny('Rød villa med frontgavl'); q = Q((463.9, 796.6), (458.2, 790.9)); L = 8.06; F = mur(h, q, 2.1, L, 0, 9.6, 0, 6.7, RED); f = F[0]; sadel(h, q, 2.1, L, 0, 9.6, 6.7, 2.75, BTG, 'd', RED, .2); w_ = mur(h, q, -.7, 2.1, 1.1, 8.6, 0, 4.1, RED); sadel(h, q, -.7, 4.4, 1.1, 8.6, 4.1, 5.0, BTG, 's', RED, .2); m = 2.98
vi(f, m - .25, 4.75, 6.0, 2.05, 4); f.poly([(m + .2 * math.cos(i * math.pi / 5), 7.75 + .2 * math.sin(i * math.pi / 5)) for i in range(10)], (.26, .22, .19), .03); karnap(h, f, [(1.05, 0), (1.35, .65), (4.15, .65), (4.45, 0)], 3.95, RED, (.40, .40, .38), [(1, 1.0, 1.85, 3.4, 1.65, 3), (1, 2.4, 1.85, 3.4, .55, 1)])
doer(w_[0], 1.5, 1.2, 3.3, 1.0, (.13, .06, .035), .05, True); bagtrin(h, w_[0], 1.5, 1.5, 1.2, 6, CON); [railing(h, w_[0].p(x, 0, .1)[:2], w_[0].p(x, 0, 1.9)[:2], .8, 1.75, BL_, .2) for x in (.75, 2.25)]; lys(h, w_[0], 1.7, 4.1, 5.0, 3.75, .35); [vi(w_[3], x, z, z + 1.15, .9, 2) for x, z in ((3.2, 5.0), (5.0, 1.9))]; [vi(F[1], x, z, z + 1.15, 1.0, 2) for x in (2.2, 6.5) for z in (1.9, 4.8)]
g_ = mur(h, q, L, L + 2.8, .8, 6.6, 0, 2.9, RED); fladt(h, g_, 2.95, (.20, .075, .045)); garage(g_[0], 1.45, 2.35, 2.2, (.55, .56, .55)); H(h, 76.3, 71.4, -8.9, 1.0, 550); H(h, 82.8, 77.4, -8.9, 1.0, 551); [K(h, t, -10.6, .5, .6, 552 + i, c) for i, (t, c) in enumerate(((75.5, (.070, .085, .040)), (74.0, GR2), (79.6, GR3), (81.5, GR2)))]; slut(h)
# ---- the last villa: white with a pyramid roof and a grey dormer, an old garage, a high hedge on a low base
h = ny('Hvid villa med pyramidetag'); q = Q((480.9, 814.7), (475.9, 809.5)); L = 7.21; HD = (.60, .60, .58); F = mur(h, q, 0, L, 0, 10.0, 0, 4.4, HD); f, r, b, l = F; w_ = mur(h, q, -2.7, 0, 2.9, 10.0, 0, 4.4, HD); valm(h, q, 0, L, 0, 10.0, 4.4, 4.9, BTG, .5); valm(h, q, -2.7, 4.6, 2.9, 10.0, 4.4, 4.4, BTG, .5)
vi(f, 3.6, 2.3, 3.6, 2.8, 5); kvist(h, f, 3.8, 5.25, 2.5, 1.35, 2.2, (.40, .43, .45), DG, -.75, 3); [vi(w_[3], x, 2.2, 3.5, w, n_) for x, w, n_ in ((1.6, 1.7, 3), (5.2, .8, 1))]; vi(w_[0], 1.35, 2.2, 3.5, 1.2, 2); [vi(r, x, 2.2, 3.5, 1.4, 2) for x in (2.5, 7.0)]; lys(h, w_[3], 3.6, 4.4, 4.9, 5.0, .45, .8, 1.0); skorst(h, f, 1.0, 5.4, 8.6, 10.0, (.42, .32, .20), .7)
[t.rect(0, t.L, 0, .3, (.16, .16, .16), .02) for t in (f, l, r)]; [bar(h, V(a, -8.6), V(b_, -8.6), 1.0, .3, (.30, .30, .30)) for a, b_ in ((108.0, 103.9), (102.9, 87.4))]; H(h, 108.0, 103.9, -8.6, 2.0, 560, GR3, .95); H(h, 102.9, 87.4, -8.6, 2.0, 561, GR3, .95); haek(h, V(108.0, -8.6), V(108.6, -19.0), .9, 1.3, 562, GR1); K(h, 105.0, -12.6, 1.5, 1.35, 563, GR3)
h.block([V(110.0, -9.0), V(110.0, -8.86), V(109.4, -8.86), V(109.4, -9.0)][::-1], 0, 2.1, HV, HV); slut(h)
h = ny('Gammel garage'); q = Q((467.5, 804.2), (464.6, 801.4)); L = 4.03; F = mur(h, q, 0, L, 0, 5.4, 0, 2.5, HD); f = F[0]; sadel(h, q, 0, L, 0, 5.4, 2.5, .55, (.30, .30, .29), 'd', (.32, .36, .42), .15, (.45, .45, .44)); garage(f, 2.0, 2.6, 2.1, (.36, .40, .45)); f.rect(1.99, 2.01, 0, 2.1, BL_, .08); slut(h)
# ---- the gravel lay-by after the service road: boulders, a low rail, and the long hedge with big trees behind it
h = ny('Rasteplads ved Vestensborg Alle'); sten(h, [V(t, -5.0) for t in (117.0, 136.0)], 3, .34, (.36, .33, .29)); [h.block([V(t + a, -7.3 + b_) for a, b_ in ((-.1, -.1), (.1, -.1), (.1, .1), (-.1, .1))][::-1], 0, .55, (.26, .22, .16), (.30, .26, .19)) for t in range(117, 133, 3)]; h.block([V(116.6, -7.4), V(116.6, -7.2), V(132.6, -7.2), V(132.6, -7.4)][::-1], .55, .72, (.30, .26, .19), (.33, .29, .22))
[H(h, t, t + 19.4, -8.6, 2.0, 570 + i, GR3, 1.3) for i, t in enumerate((116.5, 135.9, 155.3, 174.7, 194.1, 213.5))]; slut(h)

# ==== west side
# ---- the corner of Kingosgade: blurred on Street View, so only the place and the size are right
h = ny('Hjørnet af Kingosgade'); q = Q((409.1, 804.2), (417.4, 796.6)); F = mur(h, q, -4.0, 11.25, -8.5, 0, 0, 3.6, RED); valm(h, q, -4.0, 11.25, -8.5, 0, 3.6, 4.4, OTG, .4); [vi(t, x, 1.7, 3.0, 1.6, 3) for t in F for x in (2.2, 6.2)]; H(h, 40.5, 58.6, 9.6, 1.7, 580, GR3); haek(h, V(40.5, 9.6), V(39.8, 24), 1.0, 1.7, 581, GR3); slut(h)
# ---- yellow brick gable with white verges, a terrace by the door, brick garage; and a white garage without a door
h = ny('Gul gavl'); q = Q((426.6, 797.9), (433.0, 804.3)); L = 9.05; F = mur(h, q, 0, L, 0, 9.4, 0, 3.8, YEL); f, r, b, l = F; m = L / 2; fals(h, q, L, 9.4, 3.8, 5.3, OTG, YEL, W, .4); f.window(m, 7.25, 7.85, .5, 1, 1, W, .06); [vi(f, x, 4.65, 5.8, 1.0, 2) for x in (2.9, m, 6.1)]; [vi(f, x, 1.9, 3.2, 1.05, 2) for x in (2.3, 4.4)]; doer(f, 6.6, 1.75, 3.25, .85, W, .05, True)
f.box(5.4, L, 0, 1.65, YEL, 1.7, 0); f.box(5.4, L, 1.65, 1.75, (.33, .30, .25), 1.75, 0); bagtrin(h, f, 4.75, 1.2, 1.6, 6, CON, .1, .2); f.window(2.2, .1, .6, .9, 2, 1, W, .06); [vi(t, x, 1.9, 3.1, 1.2, 2) for t in (l, r) for x in (3.0, 6.8)]; [lys(h, r, x, 3.8, 5.3, m, .25) for x in (6.4,)]; skorst(h, f, m + .6, 6.6, 8.2, 9.9, (.30, .22, .12), .75)
g_ = mur(h, q, L, L + 3.0, 4.0, 9.8, 0, 2.7, YEL); fladt(h, g_, 2.75, (.20, .17, .13)); garage(g_[0], 1.5, 2.6, 2.2, W); [stolpe(h, t, 9.4, 1.35, .5, YEL) for t in (59.3, 61.0)]; stakit(h, V(59.6, 9.4), V(60.7, 9.4), 1.0, W, .14); H(h, 61.4, 64.6, 9.4, 1.05, 590); H(h, 66.2, 68.0, 9.4, 1.8, 591); haek(h, V(68.0, 9.4), V(68.0, 15.0), .9, 1.8, 592, GR1); slut(h)
h = ny('Hvid garage uden port'); q = Q((434.2, 809.0), (436.8, 811.7)); L = 3.75; F = mur(h, q, 0, L, 0, 8.3, 0, 2.55, HV); f = F[0]; fladt(h, F, 2.6, HV); f.rect(.45, 3.3, 0, 2.05, (.030, .030, .032), .02); [f.box(.1 + i * .42, .38 + i * .42, 2.6, 2.75, HV, .1, -.1) for i in range(9)]; slut(h)
# ---- red brick gable with black timbers in the tip, white bay window and solar panels on the south slope
h = ny('Rød gavl med solceller'); q = Q((440.5, 812.1), (446.9, 818.7)); L = 9.19; D = 9.2; F = mur(h, q, 0, L, 0, D, 0, 3.9, ORA); f, r, b, l = F; m = L / 2; fals(h, q, L, D, 3.9, 5.2, OTG, ORA, W, .45); tip(f, L, 3.9, 5.2, 6.75, (-.45, .45), (.050, .040, .036)); f.window(m, 7.0, 7.7, .5, 1, 1, W, .07); vi(f, m, 4.7, 5.75, 2.0, 5)
f.box(2.3, 5.0, 1.7, 1.85, (.42, .42, .40), .45, 0); f.box(2.3, 5.0, 3.3, 3.45, (.42, .42, .40), .45, 0); g = h.face(f.p(2.5, 0, .4)[:2], f.p(4.8, 0, .4)[:2]); g.rect(0, g.L, 1.85, 3.3, W); g.window(1.15, 1.9, 3.25, 2.1, 5, 2, W, .02); [h.quad([f.p(a, z, o)for a, z, o in P], W) for P in (((2.3, 1.85, 0), (2.5, 1.85, .4), (2.5, 3.3, .4), (2.3, 3.3, 0)), ((4.8, 1.85, .4), (5.0, 1.85, 0), (5.0, 3.3, 0), (4.8, 3.3, .4)))]
vi(f, 7.3, 1.85, 3.1, 1.1, 2); f.window(6.4, .15, .6, .7, 1, 1, W, .06); A = lambda s, d, z: (*q(s, d), z); k = 5.2 / m
for i in range(5):
    for u0, u1 in ((.6, 2.1), (2.2, 3.7)): d0 = 1.0 + i * 1.12; h.quad([A(u0, d0 + 1.05, 3.9 + k * u0 + .1), A(u0, d0, 3.9 + k * u0 + .1), A(u1, d0, 3.9 + k * u1 + .1), A(u1, d0 + 1.05, 3.9 + k * u1 + .1)], (.020, .024, .034))
[vi(t, x, 1.85, 3.1, 1.2, 2) for t in (l, r) for x in (3.0, 6.6)]; H(h, 71.3, 82.4, 9.4, 1.55, 600); [stolpe(h, 82.9, 9.4, 1.1, .5, B(.27, .10, .055))]; H(h, 84.6, 88.2, 9.4, 1.5, 601); haek(h, V(88.2, 9.4), V(88.2, 14.6), .9, 1.5, 602, GR1); slut(h)
# ---- red brick box in two storeys with a wide flat roof, white garage on its south side
h = ny('Rød kasse med fladt tag'); q = Q((451.2, 822.7), (458.6, 830.4)); L = 10.68; F = mur(h, q, 1.0, L, 0, 8.2, 0, 6.2, ORA); f, r, b, l = F; flat(h, [q(1.0, 0), q(L, 0), q(L, 8.2), q(1.0, 8.2)], 6.2, .45, .22, (.40, .39, .36)); [vi(f, x, z, z + 1.25, 2.0, 2) for x in (2.3, 8.0) for z in (1.85, 4.5)]; [f.window(x, .1, .55, 1.0, 2, 1, W, .06) for x in (2.0, 7.8)]
[vi(r, x, z, z + 1.25, 1.7, 2) for x in (1.8, 5.8) for z in (1.85, 4.5)]; doer(r, 7.4, .5, 2.6, .95, W, .05, True); g_ = mur(h, q, -2.1, 1.0, .8, 6.8, 0, 2.6, HV); fladt(h, g_, 2.65, HV); garage(g_[0], 1.55, 2.4, 2.1, W); H(h, 93.0, 104.6, 9.4, 1.2, 610, GR2); haek(h, V(104.6, 9.4), V(105.6, 21.0), .9, 1.3, 611, GR2); slut(h)
# ---- no. 67: white, low, wide flat roof, on a terrace behind a clipped hedge
h = ny('Vestensborg Alle 67'); R, F = ring(h, [(476.0, 849.2), (466.7, 855.2), (465.7, 850.8), (460.8, 853.9), (465.0, 860.2), (468.2, 858.1), (470.7, 861.9), (471.5, 861.3), (474.3, 865.8), (484.5, 859.1), (481.6, 854.7), (480.2, 855.6)], 4.5, HD); flat(h, R, 4.5, .55, .24, (.115, .085, .070)); s_ = h.face((466.7, 855.2), (476.0, 849.2)); e_ = h.face((476.0, 849.2), (480.2, 855.6)); n = h.face((481.6, 854.7), (484.5, 859.1))
[vi(s_, x, 2.5, 3.9, w, n_) for x, w, n_ in ((2.2, 2.1, 3), (6.2, 1.3, 2), (9.2, 2.1, 3))]; vi(e_, 2.4, 2.5, 3.9, 2.6, 3); doer(e_, 6.0, 1.7, 3.8, .95, (.50, .55, .58), .05, True); vi(n, 2.6, 2.5, 3.9, 2.0, 3); C1, C2, C3 = V(147.2, 10.4), V(120.0, 10.4), (451.0, 856.0); [bar(h, a, b_, 1.35, .55, (.33, .31, .28)) for a, b_ in ((C1, C2), (C2, C3))]; [haek(h, a, b_, 1.2, 2.35, 620 + i, GR3) for i, (a, b_) in enumerate(((C1, C2), (C2, C3)))]; slut(h)
# ---- no. 69: cream walls, two joined gable roofs, wide red chimney, curved carport sail in front
CR, BG = (.52, .46, .29), (.30, .34, .38); h = ny('Vestensborg Alle 69'); q = Q((495.6, 871.7), (500.5, 876.5)); L = 6.86; F = mur(h, q, 0, L, 0, 11.3, 0, 3.9, CR); f, r, b, l = F; m = L / 2; fals(h, q, L, 11.3, 3.9, 3.0, OTG, CR, BG, .4); [vi(f, x, 2.75, 4.1, 1.15, 1, BG) for x in (2.0, 4.85)]; [vi(t, x, 2.5, 3.7, 1.1, 2, BG) for t in (r, l) for x in (2.8, 5.4)]
q2 = Q((475.1, 881.0), (482.4, 873.6)); M = mur(h, q2, 0, 15.0, -6.0, 0, 0, 3.4, CR); sadel(h, q2, 0, 15.0, -6.0, 0, 3.4, 1.6, OTG, 's', CR, .35, W); [vi(t, 3.0, 1.6, 3.1, 1.4, 2, W) for t in (M[1], M[3])]; skorst(h, f, 1.3, 7.6, 4.6, 7.9, (.36, .12, .065), 1.25)
CB = [(147.8, 0), (149.3, .32), (150.8, .42), (152.3, .32), (153.8, 0)]
for (t0, z0), (t1, z1) in zip(CB, CB[1:]): S_ = [(*V(t0, 10.0), 2.35 + z0), (*V(t1, 10.0), 2.35 + z1), (*V(t1, 15.5), 2.35 + z1), (*V(t0, 15.5), 2.35 + z0)]; h.quad(S_, (.24, .24, .20)); h.quad(S_[::-1], (.34, .34, .29))
[h.block([V(t + a, o + b_) for a, b_ in ((-.06, -.06), (.06, -.06), (.06, .06), (-.06, .06))], 0, 2.4, (.30, .30, .28), BL_) for t in (147.9, 153.7) for o in (10.1, 15.4)]; [bar(h, V(t, 10.0), V(t, 15.6), .2, .95, HV) for t in (147.9, 153.7)]; H(h, 154.2, 163.6, 10.2, .85, 630, GR3); [K(h, t, 11.9, 1.0, r_, 631 + i, c) for i, (t, r_, c) in enumerate(((155.6, 1.15, GR1), (157.6, 1.15, (.085, .050, .040)), (159.8, 1.0, (.095, .080, .030)), (161.8, 1.0, GR2)))]
haek(h, V(164.8, 10.2), V(164.8, 18.0), 1.1, 2.1, 636, GR3); slut(h)
# ---- no. 71: dark zinc box over a double carport, a wide band of windows to the street
ZN, ZD = (.075, .080, .086), (.050, .053, .057); h = ny('Vestensborg Alle 71'); q = Q((506.6, 880.5), (514.5, 888.3)); L = 11.1; D = 22.8; F = mur(h, q, 0, L, 5.5, D, 0, 6.0, ZN); q0 = [q(0, 0), q(L, 0), q(L, 5.5), q(0, 5.5)]; h.parts.append(Polygon(q0)); f = h.face(q(0, 0), q(L, 0)); r = h.face(q(L, 0), q(L, D)); l = h.face(q(0, 5.5), q(0, 0)); h.lid([q(0, 0), q(L, 0), q(L, D), q(0, D)], 6.0, FELT, True)
f.rect(0, L, 2.1, 6.0, ZN); l.rect(0, 5.5, 2.1, 6.0, ZN); r.rect(0, 5.5, 2.1, 6.0, ZN); bund(h, q0, 2.1, (.16, .16, .16)); f.box(-.05, L + .05, 5.95, 6.1, ZD, .08, -.1); [f.rect(i * .55, i * .55 + .035, 4.85, 5.95, ZD, .03) for i in range(1, 20)]; [t.rect(i * .55, i * .55 + .035, 2.15, 5.95, ZD, .02) for t in (r, F[3]) for i in range(1, int(t.L / .55))]
f.rect(.6, 10.55, 2.7, 4.8, (.045, .047, .050), .03); [f.rect(.7 + i * 1.23, .7 + i * 1.23 + 1.14, 2.8 + (.75 if i % 3 == 0 else 0), 4.7, GLASS, .06) for i in range(8)]; [f.rect(.7 + i * 1.23, 1.84 + i * 1.23, 2.8, 3.48, GLASS, .06) for i in (0, 3, 6)]; [f.rect(2.3 + i * 1.25, 3.0 + i * 1.25, 2.82, 4.68, (.30, .28, .25), .065) for i in range(2)]; [f.rect(a, a + .35, 2.82, 4.68, (.34, .22, .07), .065) for a in (5.0, 9.6)]
[h.block([q(a, d), q(a + .3, d), q(a + .3, d + .3), q(a, d + .3)], 0, 2.1, ZN, ZN) for a in (0, L - .3) for d in (.05,)]; F[0].rect(0, L, 0, 2.1, (.050, .050, .052), .02); h.block([q(L, .3), q(L + 1.2, .3), q(L + 1.2, 9.0), q(L, 9.0)], 5.75, 6.0, ZN, FELT); bund(h, [q(L, .3), q(L + 1.2, .3), q(L + 1.2, 9.0), q(L, 9.0)], 5.75, (.26, .11, .05)); [h.block([q(L + .1, 1.0 + i * .32), q(L + 1.2, 1.0 + i * .32), q(L + 1.2, 1.32 + i * .32), q(L + .1, 1.32 + i * .32)], .22 * i, .22 * (i + 1), (.22, .22, .22), (.26, .26, .26)) for i in range(10)]
[r.rect(a, a + 1.0, 2.8, 5.0, GLASS, .05) for a in (7.0, 13.0, 16.0)]; [stolpe(h, t, 11.2, 1.1, .7, (.045, .046, .050)) for t in (179.4, 180.2, 183.4)]; bar(h, V(186.0, 10.6), V(186.0, 15.0), .1, 1.8, (.10, .10, .10)); K(h, 184.2, 12.6, 1.7, .75, 640, (.060, .110, .024)); slut(h)
# ---- the low red-brick house with grey roofs behind wild shrubs, boulders along the pavement
h = ny('Lavt hus bag krat'); q = Q((519.7, 894.9), (528.6, 904.1)); L = 12.8; RG, RR = (.21, .20, .185), (.30, .035, .028); BRR = B(.330, .105, .055); F = mur(h, q, 0, L, 0, 9.1, 0, 3.2, BRR); sadel(h, q, 0, L, 0, 9.1, 3.2, 1.9, RG, 's', BRR, .5, RR); f = F[0]; f.box(-.5, L + .5, 2.86, 3.06, RR, .52, .48); [vi(f, x, 1.2, 2.6, 2.2, 3, (.13, .06, .035)) for x in (3.0, 9.4)]; f.rect(5.2, 7.2, 0, 2.7, (.09, .045, .03), .02)
q2 = Q((526.2, 906.4), (532.7, 913.1)); M = mur(h, q2, 0, 9.3, 0, 8.3, 0, 3.0, BRR); sadel(h, q2, 0, 9.3, 0, 8.3, 3.0, 1.5, RG, 's', BRR, .4, RR); [vi(M[0], x, 1.2, 2.5, 1.8, 2, (.13, .06, .035)) for x in (2.6, 6.8)]; sten(h, [V(t, 9.1) for t in (187.0, 204.0)], 7, .22, (.27, .26, .245))
import random; R_ = random.Random(5); [K(h, 187.5 + i * 1.75, 10.6 + R_.uniform(-.3, 1.6), .5 + R_.uniform(0, .7), R_.uniform(.75, 1.4), 650 + i, ((.045, .076, .022), (.056, .078, .024), (.036, .064, .020), (.074, .072, .028))[R_.randrange(4)]) for i in range(26)]; H(h, 205.5, 232.0, 9.9, 1.35, 680, (.052, .064, .022), 1.4); slut(h)
# ---- the first white row houses of Vestensborgparken: board gables, brown tiles, red brick below
def raekke(n, a, b_, D):
    h = ny('Vestensborgparken %d' % n); q = Q(a, b_); L = math.dist(a, b_); PL = (.60, .61, .62); BRT = (.155, .075, .050); F = mur(h, q, 0, L, 0, D, 0, 2.5, RED); sadel(h, q, 0, L, 0, D, 2.5, 3.0, BRT, 's', PL, .3, W); [t.rect(0, t.L, 1.0, 2.5, PL, .02) for t in (F[1], F[3])]; [t.rect(.2 + i * .18 * 1.0, D - .2 - i * .18, 2.6 + i * .19, 2.62 + i * .19, (.46, .47, .48), .015) for t in (F[1], F[3]) for i in range(14)]
    [vi(t, x, 1.0, 2.2, 1.3, 2) for t in (F[0], F[2]) for x in (2.5, 6.5, 11.0, 15.0) if x < L - .8]; [vi(t, D / 2, 1.0, 2.2, 1.2, 2) for t in (F[1], F[3])]; slut(h)
raekke(1, (529.2, 931.1), (546.2, 919.8), 6.6); raekke(2, (521.8, 954.9), (539.6, 943.1), 6.8)

OSM = (615806063, 615805459, 615804883, 615807516, 615806647, 615808449, 615807481, 615805385, 615804762, 615806401, 615808385, 615807406, 615806808, 615806118, 615804503, 615808352, 615807584, 615808169, 615804870, 615806568)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
FLI, SF, KL = (126, 121, 114), (104, 101, 97), (128, 116, 108)
def ind(t, w, d, c, sg): return ([V(t, sg * 8.0), V(t, sg * d)], w, c)       # a drive straight in from the pavement
YARDS = [ind(18.7, 1.0, 13, FLI, -1), ind(10.8, 2.4, 13, SF, -1), ind(5.4, 6.0, 9.4, FLI, -1), ind(26.1, 3.2, 15.5, FLI, -1), ind(52.0, 2.6, 22, FLI, -1), ind(66.5, 1.2, 14, FLI, -1), ind(70.2, 2.0, 15, SF, -1), ind(76.9, 1.0, 14, FLI, -1), ind(85.6, 3.4, 10.4, SF, -1), ind(103.4, .9, 13, FLI, -1),
         ind(60.1, 1.2, 14, FLI, 1), ind(65.4, 1.6, 20, FLI, 1), ind(69.6, 2.8, 16.4, KL, 1), ind(83.7, 1.4, 14, FLI, 1), ind(90.4, 4.0, 15.4, FLI, 1), ind(150.8, 5.4, 18, SF, 1), ind(173.6, 9.0, 21, SF, 1), ind(182.2, 2.4, 20, FLI, 1)]
LANES = []
bn = lambda t0, t1, a, b: Polygon([V(t0, a), V(t1, a), V(t1, b), V(t0, b)]); GR_ = (138, 134, 127)
PAVED = [(bn(-8, 111, -6.9, -8.2), GR_), (bn(42, 113, 7.4, 8.9), GR_), (bn(119, 236, 8.0, 9.4), GR_), (bn(115.5, 137, -4.3, -7.9), (150, 144, 132))]
LAWNS = [bn(a, b, -4.3, -6.9) for a, b in ((-6, 3.0), (12.6, 26.0), (29.6, 50.4), (53.6, 68.8), (71.6, 83.6), (87.6, 110))] + [bn(137, 236, -6.0, -8.0)] + [bn(a, b, 4.4, 7.4) for a, b in ((44, 59), (61, 67.8), (71.4, 87.8), (92.8, 112))] + [bn(a, b, 4.4, 8.0) for a, b in ((121, 147.6), (154, 168.6), (178.4, 236))]
LAWNS += [bn(a, b, -9.2, -d) for a, b, d in ((12.6, 25.4, 12.6), (37, 50, 13), (54, 66, 13.4), (71.8, 84, 13), (87.8, 107.6, 22))] + [bn(a, b, 9.8, d) for a, b, d in ((41, 58.8, 22), (61.4, 68, 12.4), (71.4, 88, 13), (93.2, 104, 12.6), (154.2, 164.4, 22), (120.6, 147.4, 13))]
R_ = random.Random(8); NYTRAE = [(*(round(v, 1) for v in V(120 + i * 8.2 + R_.uniform(-1.5, 1.5), -13.2 - R_.uniform(0, 2.5))), round(1.35 + R_.uniform(0, .45), 2)) for i in range(15)] + [(*(round(v, 1) for v in V(t, o)), s_) for t, o, s_ in ((211, 13.5, 1.1), (71.8, 11.6, .62), (85.4, 11.4, .62))]
