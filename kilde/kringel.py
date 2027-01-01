# Kringelborg Alle from Gedser Landevej to the arm towards CELF: Falck (2), Applus Bilsyn (4), the two-storey terraces behind Holger Brodthagensvej, the wood on the north side.
# Seen on Street View October 2025 (the terraces also from Holger Brodthagensvej's corner).
# Guessed: the backs of Falck, its courtyard pavilions, the far part of the inspection hall, the terraces' east sides and gardens, single trees in the wood.
import jesjessen2 as J2, sys
globals().update({k: v for k, v in vars(J2).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(91)
N = 'Kringelborg Alle '; JJ = sys.modules["jesjessen"]; import types
_W = [(1642.4, -904.5), (1652.1, -905.9), (1660.4, -907.1), (1677.6, -909.8), (1689.6, -911.3), (1717.8, -916.2), (1755.8, -922.9), (1817.4, -936.2), (1824.3, -938.1), (1841.6, -941.9), (1898.0, -956.3), (1924.4, -963.6), (1993.2, -985.5), (2063.1, -1012.6), (2069.2, -1015.0), (2165.0, -1054.2), (2190.7, -1064.7), (2223.8, -1076.0), (2243.5, -1081.4), (2274.6, -1088.8), (2330.6, -1098.3), (2345.1, -1104.2), (2355.4, -1109.6), (2362.3, -1105.8), (2375.1, -1100.4), (2384.2, -1099.3), (2414.8, -1100.0), (2446.1, -1100.2), (2472.3, -1100.4), (2491.1, -1100.6)]; _S = [0]
for _a, _b in zip(_W, _W[1:]): _S.append(_S[-1] + math.dist(_a, _b))
def _retv(t, o):                                                                        # t = metres east from Gedser Landevej, o = metres NORTH of the map line (south is negative)
    i = max([j for j in range(len(_W) - 1) if t >= _S[j]] or [0]); a, b = _W[i], _W[i + 1]; l = math.dist(a, b); u = ((b[0] - a[0]) / l, (b[1] - a[1]) / l); s = t - _S[i]; return a[0] + u[0] * s - u[1] * o, a[1] + u[1] * s + u[0] * o
def _geh(j):
    def n(k): a, b = _W[k], _W[k + 1]; l = math.dist(a, b); return -(b[1] - a[1]) / l, (b[0] - a[0]) / l
    if j in (0, len(_W) - 1): return n(0 if j == 0 else j - 1)
    a, b = n(j - 1), n(j); d = 1 + a[0] * b[0] + a[1] * b[1]; return (a[0] + b[0]) / d, (a[1] + b[1]) / d
_M = [_geh(j) for j in range(len(_W))]
def _blid(t, o):
    i = max([j for j in range(len(_W) - 1) if t >= _S[j]] or [0]); k = (t - _S[i]) / (_S[i + 1] - _S[i]); a, b = ((_W[j][0] + _M[j][0] * o, _W[j][1] + _M[j][1] * o) for j in (i, i + 1)); return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
pt = _retv
_st1 = lambda a, b_: sorted({a, b_, *[s for s in _S[1:-1] if a + .5 < s < b_ - .5]})
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu port stakit kv kl nord syd rh wn kasse erker skilt_ned _bil win _P M fri skilt hae hae2 hajer vejnavn traad pullert malet gran liste brev krat bl stang kampe roere'); import gedservej7 as G7; _om(G7, 'tavle'); _om(O2, 'streg langs'); _om(G8, 'skilt')
import oestrealle3 as O3X
STRIBER = []; BUND[0] = (.30, .31, .31)
def hm(n, A, Z, D, e, c): return hus(N + n, A, Z, D, e, c)                               # front between two map points
FBT, FMU, BGB, GLB = (.47, .475, .455), (.055, .058, .062), (.28, .34, .38), (.055, .068, .074)
TEGL, TMU, TTA = B(.375, .135, .080), B(.34, .120, .075), (.060, .062, .066)
SOP, BGR, KOR, ORA = (.030, .032, .035), (.33, .345, .35), (.36, .37, .37), (.62, .20, .015)
FRD, BLA, GAS = (.50, .022, .028), (.030, .085, .28), (.075, .105, .030)
def fuge(f, x0, x1, z0, z1, c, dz=1.45, dx=3.0): [f.rect(x0, x1, z, z + .02, c, .012) for z in [z0 + dz * i for i in range(1, int((z1 - z0) / dz) + 1)] if z < z1 - .1]; [f.rect(x, x + .02, z0, z1, c, .012) for x in [x0 + dx * i for i in range(1, int((x1 - x0) / dx) + 1)] if x < x1 - .1]

# ================= no. 2, Falck: two storeys of pale concrete, its end towards the road
A, Z = (1738.3, -939.7), (1720.7, -936.6); FJ = tuple(v * .8 for v in FBT)
h, q, L, F = hm('2, Falck', A, Z, 15.5, 8.7, FBT); f, v, b, o_ = F; fladh(h, F, 8.75) if 0 else fladt(h, F, 8.72, (.30, .31, .31), FELT); [fuge(y, 0, y.L, 0, 8.6, FJ) for y in F]
win(f, 1.4, 2.5, 5.4, 7.4, 1, 1, FMU); f.rect(3.5, 4.5, 4.35, 6.55, FMU, .05); f.rect(3.6, 4.4, 4.5, 6.45, GLB, .07); [win(f, a, a + 1.1, 5.4, 7.4, 1, 1, FMU) for a in (7.4, 9.0, 10.7)]
f.rect(L - 2.6, L - 1.4, .05, 4.0, FMU, .05); f.rect(L - 2.5, L - 1.5, .1, 3.9, GLB, .07); f.rect(L - 2.5, L - 1.5, 2.15, 2.22, FMU, .09)
f.box(3.2, 5.0, 4.15, 4.3, (.22, .23, .24), 1.25, 0); [f.box(5.0 + .31 * i, 5.31 + .31 * i, 4.06 - .185 * i, 4.1 - .185 * i, (.24, .25, .26), 1.2, .15) for i in range(22)]          # steel stair down along the wall
for i in range(23): f.box(5.0 + .31 * i, 5.03 + .31 * i, 4.1 - .185 * i, 5.15 - .185 * i, (.26, .27, .28), 1.22, 1.19)
[f.box(5.0 + .31 * i, 5.32 + .31 * i, 5.08 - .185 * i, 5.16 - .185 * i, (.26, .27, .28), 1.24, 1.18) for i in range(22)]; [f.box(a, a + .03, 4.3, 5.35, (.26, .27, .28), 1.25, 1.22) for a in (3.2, 3.5, 3.8, 4.1, 4.4, 4.7, 5.0)]; f.box(3.2, 5.0, 5.3, 5.36, (.26, .27, .28), 1.26, 1.2); [f.box(a, a + .1, 0, 4.15, (.22, .23, .24), 1.2, 1.1) for a in (3.25, 4.9)]
[win(v, a, a + 1.9, 5.4, 7.5, 1, 1, FMU) for a in (1.4, 5.0, 8.6, 12.2)]; [(v.rect(a, a + .9, .3, 3.7, FMU, .05), v.rect(a + .08, a + .82, .38, 3.62, GLB, .07)) for a in (3.2, 7.4, 11.6)]
[win(o_, a, a + 2.0, 5.4, 7.5, 1, 1, FMU) for a in (1.6, 6.4, 11.2)]
def porte(y, X, w, z, c=(.36, .375, .385)): [(y.rect(a - .1, a + w + .1, 0, z + .12, FMU, .03), y.rect(a, a + w, 0, z, c, .05), [y.rect(a, a + w, k * z / 5, k * z / 5 + .025, tuple(v_ * .7 for v_ in c), .06) for k in range(1, 5)], [y.rect(a + .3 + k * (w - .5) / 3, a + .1 + (k + 1) * (w - .5) / 3, z * .62, z * .78, GLB, .065) for k in range(3)]) for a in X]
porte(o_, (1.2, 6.0, 10.8), 3.7, 3.9); h.pois = [('Falck', 'forretning', q(L - 2, -3), q(L - 2, -3))] if 0 else []; slut(h)
h = ny(N + '2, Falck, den bageste del'); F = mur(h, q, 7.6, L, 15.5, 33, 0, 8.7, FBT); fladt(h, F, 8.72, (.30, .31, .31), FELT); v = F[1]; [fuge(y, 0, y.L, 0, 8.6, FJ) for y in F]; [win(v, a, a + 1.9, 5.4, 7.5, 1, 1, FMU) for a in (1.0, 4.6, 8.2, 11.8)]; v.rect(14.6, 15.8, .05, 2.5, FMU, .05); v.rect(14.7, 15.7, .1, 2.4, GLB, .07); [win(F[3], a, a + 1.9, 5.4, 7.5, 1, 1, FMU) for a in (2.0, 6.0, 10.0)]
F = mur(h, q, 0, 7.6, 15.5, 22, 0, 4.6, FBT); h.lid([y.a for y in F], 4.6, FELT, True); porte(F[3], (1.0,), 3.7, 3.9); F2 = F[3]; [fuge(y, 0, y.L, 0, 4.5, FJ) for y in (F[3], F[2])]; [(y.box(0, y.L, 5.55, 5.6, (.30, .31, .32), .0, -.05), [y.box(i * .5, i * .5 + .03, 4.6, 5.55, (.30, .31, .32), .0, -.03) for i in range(int(y.L / .5) + 1)]) for y in (F[3], F[2])]; slut(h)
def gar(n, A_, Z_, D, e, vin_, dre):                                                     # the long row of blue-grey garage doors facing the road
    h, q, L_, F = hm(n, A_, Z_, D, e, FBT); fladt(h, F, e + .05, (.30, .31, .31), FELT); [fuge(y, 0, y.L, 0, e - .1, FJ) for y in F]; [win(F[0], a, a + 1.5, 1.6, 3.0, 2, 1, FMU) for a in vin_]
    for a in dre: F[0].rect(a - .12, a + 3.32, 0, 3.85, BGB, .03); porte(F[0], (a,), 3.2, 3.7, (.50, .51, .50))
    return h, q, L_, F
h, q2, L2, F = gar('2, Falck, garagerækken', (1765.4, -970.6), (1731.1, -965.5), 15.8, 4.8, (1.0, 3.4), [6.0 + 3.55 * i for i in range(8)]); slut(h)
h, q2, L2, F = hm('2, Falck, hallen bagved', (1751.8, -985.2), (1734.0, -982.6), 18.0, 4.6, FBT); sadel(h, q2, 0, L2, 0, 18, 4.6, 2.4, (.17, .175, .18), 'd', FBT, .2); [bagside(y, 1.6, 2.8) for y in F[1:]]; slut(h)
for i, (R_, e, c) in enumerate(((((1701.7, -940.3), (1692.9, -947.0), (1699.1, -955.5), (1708.1, -949.2)), 3.0, (.60, .60, .57)), (((1704.1, -952.3), (1698.9, -957.6), (1695.6, -978.4), (1709.8, -981.3), (1712.8, -960.0)), 3.1, (.15, .155, .155)), (((1728.6, -984.0), (1715.0, -981.4), (1711.3, -1001.0), (1724.5, -1003.6)), 3.1, FBT))):
    R_ = list(R_); h = ny(N + '2, Falck, pavillonen %d' % i); F = mure(h, R_, 0, e, c); m = (sum(p[0] for p in R_) / len(R_), sum(p[1] for p in R_) / len(R_)); ud = [(m[0] + (p[0] - m[0]) * 1.07, m[1] + (p[1] - m[1]) * 1.07) for p in R_]; ind = [(m[0] + (p[0] - m[0]) * .28, m[1] + (p[1] - m[1]) * .28) for p in R_]
    [h.slope([(*ud[j], e - .1), (*ud[(j + 1) % len(ud)], e - .1), (*ind[(j + 1) % len(ud)], e + 1.9), (*ind[j], e + 1.9)], (.13, .135, .14)) for j in range(len(ud))]; h.lid(ind, e + 1.9, (.13, .135, .14), True); [wn(y, [1.6 + 2.6 * k for k in range(int((y.L - 1.0) / 2.6))], ((.9, 2.2),), 1.5, 2, 1, FMU) for y in F if y.L > 4]; slut(h)
h = ny(N + '2, stjernehytten'); R_ = [(1701.3, -989.5), (1703.2, -988.7), (1705.1, -991.0), (1704.8, -993.1), (1702.8, -994.7), (1700.8, -993.4)][::-1]; F = mure(h, R_, 0, 2.2, (.30, .20, .12)); m = (1703.0, -991.6); [h.slope([(*y.p(-.1, 0, .4)[:2], 2.1), (*y.p(y.L + .1, 0, .4)[:2], 2.1), (*m, 3.9), (*m, 3.9)], (.10, .10, .10)) for y in F]; slut(h)
# ---- the ambulance shed, dark corrugated steel, open towards the west
h, q2, L2, F = hm('2, Falck, ambulanceskuret', (1786.5, -974.5), (1776.1, -972.4), 44, 4.0, SOP); fladt(h, F, 4.05, (.05, .052, .056), FELT); [[y.rect(x, x + .05, .1, 3.9, (.050, .053, .057), .012) for x in [.3 * i for i in range(1, int(y.L / .3))]] for y in (F[0], F[3])]; [(F[1].rect(a, a + 4.6, 0, 3.3, (.008, .009, .010), .02), F[1].rect(a - .15, a, 0, 3.4, (.16, .165, .17), .05)) for a in [.6 + 4.85 * i for i in range(9)]]; slut(h)
h = ny(N + '2, masten'); mx, my = 1762.0, -1037.0; [O4.ror(h, (mx + a * .5, my + b_ * .5), .07, 0, 46, (.40, .41, .42), 6) for a, b_ in ((1, 0), (-.5, .87), (-.5, -.87))]; [h.block([(mx + a * .5 - .03, my + b_ * .5 - .03), (mx + a * .5 + .03, my + b_ * .5 - .03), (mx + c_ * .5 + .03, my + d_ * .5 + .03), (mx + c_ * .5 - .03, my + d_ * .5 + .03)], z, z + .07, (.40, .41, .42), (.40, .41, .42)) for z in [1.2 * k for k in range(1, 38)] for a, b_, c_, d_ in ((1, 0, -.5, .87), (-.5, .87, -.5, -.87), (-.5, -.87, 1, 0))]; [h.block([(mx + x - .15, my + y_ - .15), (mx + x + .15, my + y_ - .15), (mx + x + .15, my + y_ + .15), (mx + x - .15, my + y_ + .15)], z, z + 2.0, HVB, HVB) for z in (38, 43) for x, y_ in ((.9, 0), (-.5, .8), (-.5, -.8))]; h.parts = [Point(mx, my).buffer(.8)]; slut(h)
# ---- flags, pylon, boards at the drive
def flag(n, t, o, z, c, kors=False):
    h = ny(N + n); O4.ror(h, pt(t, o), .055, 0, z, HVB, 8); p = pt(t, o); g = h.face((p[0] + .06, p[1]), (p[0] + 1.9, p[1] - .4)); g2 = h.face(g.p(g.L, 0, -.01)[:2], g.p(0, 0, -.01)[:2]); [y.rect(0, y.L, z - 1.5, z - .15, c, 0) for y in (g, g2)]; kors and [y.rect(y.L * .3, y.L * .7, z - 1.0, z - .65, HVB, .01) for y in (g, g2)]; h.parts = [Point(p).buffer(.1)]; slut(h)
flag('2, det røde Falck-flag', 79.0, -15.5, 8.0, FRD, True); flag('2, det blå flag', 102.8, -17.5, 7.0, BLA)
def pylon(n, t, o, w, z, FL, tx=()):                                                     # slab across the road, the same on both sides; FL = (z0, z1, colour), tx = (z, height, text, fg)
    h = ny(N + n); kl(h, t - .11, t + .11, o - w / 2, o + w / 2, 0, z, FL[0][2])
    for y in (h.face(pt(t - .12, o + w / 2), pt(t - .12, o - w / 2)), h.face(pt(t + .12, o - w / 2), pt(t + .12, o + w / 2))): [y.rect(0, y.L, a, b_, c, .01) for a, b_, c in FL]; [y.label(y.L / 2, a, y.L * .86, hh, .03, s, fg, '') for a, hh, s, fg in tx]
    h.parts = [Polygon([pt(t - .12, o - w / 2), pt(t + .12, o - w / 2), pt(t + .12, o + w / 2), pt(t - .12, o + w / 2)])]; slut(h)
pylon('2, Falck-pylonen', 107.0, -14.5, 1.3, 4.2, ((0, 4.2, (.62, .62, .60)), (2.75, 4.0, FRD)), ((2.25, .34, 'Falck', '#22262a'),))
for i, (A_, Z_) in enumerate((((118.2, -6.2), (121.4, -8.6)), ((108.9, -6.0), (111.2, -8.0)))):      # white planks with red letters on each side of the drive
    h = ny(N + '2, Falck-tavlen %d' % i); [kl(h, t - .07, t + .07, o - .07, o + .07, 0, 1.05, (.16, .17, .175)) for t, o in (A_, Z_)]; [(y.rect(0, y.L, .45, .95, HVB, .03), y.label(y.L / 2, .7, y.L * .8, .4, .05, 'FALCK', '#c01a22', '')) for y in (h.face(pt(*A_), pt(*Z_)), h.face(pt(*Z_), pt(*A_)))]; h.parts = [LineString([pt(*A_), pt(*Z_)]).buffer(.1)]; slut(h)
h = tavle('2, indkørsel forbudt', (110.2, -10.6), 2.2, 'o', '', '', (.295, .012, .015)); [y.rect(.15, .65, 2.13, 2.27, HVB, .065) for y in (h.face(pt(109.8, -10.6), pt(110.6, -10.6)), h.face(pt(110.6, -10.6), pt(109.8, -10.6)))]; slut(h)
def kegle(i, t, o, z=4.0): h = ny(N + 'parklampen %d' % i); O4.ror(h, pt(t, o), .05, 0, z, (.10, .12, .11), 8); [O4.ror(h, pt(t, o), r_, z + a, z + b_, (.12, .14, .13), 10) for r_, a, b_ in ((.34, .0, .06), (.24, .06, .16), (.12, .16, .3))]; h.parts = [Point(pt(t, o)).buffer(.1)]; slut(h)
[kegle(i, *p) for i, p in enumerate(((58.0, -18.0), (70.5, -12.4), (106.0, -24.0), (121.0, -22.0), (196.0, -12.0), (232.0, -9.0)))]
[krat('2, buskene ved gavlen %d' % i, a, c_, o, 1.3, z, (.060, .085, .026), 10740 + i) for i, (a, c_, o, z) in enumerate(((84.0, 88.0, -17.6, .9), (95.0, 99.0, -17.6, 1.0), (54.0, 56.0, -30.0, 1.6)))]

# ================= no. 4, Applus Bilsyn
h, q, L, F = hm('4, Applus, kontoret', (1804.8, -959.5), (1799.5, -958.5), 47.3, 3.5, SOP); fladt(h, F, 3.55, (.045, .047, .05), FELT); f, v, b, o_ = F; [fuge(y, 0, y.L, 0, 3.4, (.055, .058, .062), 1.15, 2.4) for y in F]; win(f, 1.0, 4.4, .9, 2.5, 2, 1, FMU); [win(o_, a, a + 2.2, .9, 2.4, 2, 1, FMU) for a in (3.0, 9.0, 15.0)]; o_.rect(19.6, 20.9, .05, 2.4, GLB, .05); f.label(L / 2, 3.0, 3.6, .45, .03, 'Applus+ Bilsyn', '#f07818', ''); o_.label(8.0, 3.0, 6.0, .55, .03, 'Applus+ Bilsyn', '#f07818', ''); slut(h)
E0 = F[3]; h = ny(N + '4, det høje trådhegn'); P0, P1 = E0.p(E0.L, 0, 1.6)[:2], E0.p(E0.L - 22, 0, 1.6)[:2]; g = h.face(P1, P0); g2 = h.face(P0, P1); [O4.ror(h, g.p(x, 0, 0)[:2], .05, 0, 4.0, SOP, 6) for x in [2.2 * i for i in range(11)]]; [y.rect(0, y.L, z, z + .018, SOP, .0) for y in (g, g2) for z in [.25 * i for i in range(1, 17)]]; [y.rect(x, x + .016, 0, 4.0, SOP, .0) for y in (g, g2) for x in [.37 * i for i in range(1, 60)]]; h.parts = [LineString([P0, P1]).buffer(.08)]; slut(h)
h, q, L, F = hm('4, Applus, synshallen', (1816.4, -986.2), (1800.5, -982.9), 24.0, 6.0, KOR); fladt(h, F, 6.05, (.24, .25, .25), FELT); f, v, b, o_ = F; [[y.rect(x, x + .04, .1, 5.9, (.30, .31, .31), .012) for x in [.35 * i for i in range(1, int(y.L / .35))]] for y in F]
for a, n_ in ((3.0, '2'), (9.0, '1')): f.rect(a - .12, a + 4.12, 0, 4.3, FMU, .03); f.rect(a, a + 4.0, 0, 4.2, GLB, .05); [f.rect(a + k, a + k + .06, 0, 4.2, (.44, .45, .45), .07) for k in (0, 1.31, 2.62, 3.94)]; [f.rect(a, a + 4.0, z, z + .07, (.44, .45, .45), .07) for z in (0, .84, 1.68, 2.52, 3.36, 4.13)]; f.rect(a + 1.5, a + 2.5, 4.6, 5.6, ORA, .04); f.label(a + 2.0, 5.1, .8, .8, .055, n_, '#ffffff', '')
bagside(v, 1.6, 2.8); bl(h, q, -3.2, -.05, 2.0, 9.0, 2.5, 2.65, (.20, .205, .21)); [O4.ror(h, q(-3.1, d), .05, 0, 2.5, (.20, .205, .21), 6) for d in (2.2, 8.8)]; o_.rect(o_.L - 8.0, o_.L - 6.6, .05, 2.3, GLB, .05); o_.rect(o_.L - 5.6, o_.L - 3.0, .8, 2.3, GLB, .05); slut(h)
h = ny(N + '4, glasskuret'); R_ = [q(-9.0, 1.0), q(-5.4, 1.0), q(-5.4, 2.6), q(-9.0, 2.6)]; [h.block([q(x, y_), q(x + .06, y_), q(x + .06, y_ + .06), q(x, y_ + .06)], 0, 2.3, FMU, FMU) for x in (-9.0, -7.2, -5.46) for y_ in (1.0, 2.54)]; g = h.face(q(-9.0, 2.57), q(-5.4, 2.57)); g3 = h.face(g.p(g.L, 0, -.02)[:2], g.p(0, 0, -.02)[:2]); [y.rect(.06, y.L - .06, .2, 2.2, GLB, 0) for y in (g, g3)]; h.block([q(-9.1, .9), q(-5.3, .9), q(-5.3, 2.7), q(-9.1, 2.7)], 2.3, 2.4, FMU, FMU); h.parts = [Polygon([q(-9, 2.5), q(-5.4, 2.5), q(-5.4, 2.64), q(-9, 2.64)])]; slut(h)
h, q, L, F = hm('4, skuret bagved', (1794.5, -1019.3), (1783.6, -1017.1), 4.2, 2.6, KOR); fladt(h, F, 2.65, (.24, .25, .25), FELT); slut(h)
pylon('4, Applus-pylonen', 169.5, -13.5, 1.4, 4.8, ((0, 1.5, ORA), (1.5, 4.8, ORA)), ((3.9, .30, 'Applus+', '#ffffff'), (3.5, .24, 'Bilsyn', '#ffffff'), (1.55, .16, 'Kringelborg Alle 4', '#ffffff'), (.8, .62, '4', '#ffffff')))
HG = (.056, .086, .026)
hae('4, hækken mod vejen', 157.7, 169.5, -7.8, 1.85, HG, 10748, 1.3); hae2('4, hækken mod Falck', (157.4, -8.2), (159.6, -45.0), 1.9, HG, 10749, 1.3)
h = ny(N + '4, klapskiltet'); g = h.face(pt(192.6, -9.5), pt(191.8, -9.5)); g2 = h.face(pt(191.8, -9.7), pt(192.6, -9.7)); [(y.rect(0, y.L, .1, 1.2, HVB, 0), y.rect(.05, y.L - .05, .7, 1.14, ORA, .01), y.label(y.L / 2, .92, .6, .2, .02, 'Bilsyn', '#ffffff', '')) for y in (g, g2)]; h.parts = [Point(pt(192.2, -9.6)).buffer(.25)]; slut(h)

# ================= the red terraces: two storeys, white bays and loggias towards the west, gables towards the road
def raekke(n, A_, Z_, D, e=5.5):
    h, q, L, F = hm(n, A_, Z_, D, e, TEGL); f, v, b, o_ = F; sadel(h, q, 0, L, 0, D, e, 1.85, TTA, 'd', TEGL, .35, (.34, .345, .34)); plint(F, .25, (.20, .20, .19))
    for y in (f, b): [win(y, a, a + 1.0, z, z + 1.35, 1, 1) for a in (L * .24 - 1.15, L * .24 + .15, L * .76 - 1.15, L * .76 + .15) for z in (.9, 3.55)]
    m = round(D / 7.1); w = D / m
    for i in range(m):
        a = v.L - (i + 1) * w if 0 else i * w; v.box(a + .5, a + 3.4, .0, 5.1, (.50, .505, .49), .75, 0); K_ = [v.p(a + .5, 0, .75)[:2], v.p(a + 3.4, 0, .75)[:2]]; g = h.face(*K_); [win(g, .15, 2.75, z, z + 1.45, 3, 1) for z in (.75, 3.35)]; g.rect(.1, 2.8, 2.35, 3.2, (.33, .345, .35), .02)
        v.rect(a + 3.8, a + 6.7, .05, 2.45, (.055, .050, .048), .02); v.rect(a + 4.0, a + 5.1, .1, 2.2, HVB, .03); v.rect(a + 4.1, a + 5.0, .2, 2.1, GLB, .05); win(v, a + 5.4, a + 6.5, .9, 2.2, 1, 1); v.box(a + 3.7, a + 6.8, 2.5, 2.65, (.42, .425, .42), 1.0, 0); [v.box(a + x, a + x + .06, 2.65, 3.55, (.42, .425, .42), 1.0, .95) for x in (3.7, 4.7, 5.7, 6.74)]; v.box(a + 3.7, a + 6.8, 3.5, 3.56, (.42, .425, .42), 1.02, .94); v.rect(a + 4.1, a + 6.3, 2.75, 4.95, HVB, .03); [v.rect(a + x, a + x + .95, 2.9, 4.85, GLB, .05) for x in (4.2, 5.25)]
        k = o_.L - a - w; doer(o_, k + 1.2, .15, 2.25, .95, (.10, .16, .20), .05, True); o_.box(k + .5, k + 1.9, 2.4, 2.52, (.10, .105, .11), .8, 0); win(o_, k + 2.6, k + 3.6, 1.0, 2.25, 2, 1); [win(o_, k + x, k + x + 1.1, 3.6, 4.9, 2, 1) for x in (.6, 2.9, 5.2)]; win(o_, k + 4.9, k + 6.3, 1.0, 2.25, 2, 1)
    [skorst(h, h.face(q(0, 0), q(1, 0)), L / 2 - .3, d_, e + 1.4, e + 2.6, (.20, .09, .06), .5) for d_ in [w * (i + 1) for i in range(0, m - 1, 2)]]; slut(h); return q
raekke('rækkehusene vest', (1860.1, -977.0), (1847.8, -975.7), 51.0); raekke('rækkehusene midt', (1886.7, -979.9), (1874.5, -978.5), 51.0); raekke('rækkehusene øst', (1913.4, -983.1), (1901.1, -981.7), 51.0)
def skur(n, A_, Z_, D):
    h, q, L, F = hm(n, A_, Z_, D, 2.6, (.44, .43, .40)); [[y.rect(0, y.L, z, z + .018, (.29, .28, .26), .012) for z in [.16 * i for i in range(1, 16)]] for y in F]; h.slope([(*q(-.25, -.25), 2.6), (*q(L + .25, -.25), 2.6), (*q(L + .25, D + .25), 3.05), (*q(-.25, D + .25), 3.05)], TTA); [h.quad([F[i].p(0, 2.6), F[i].p(F[i].L, 2.6), F[i].p(F[i].L, a), F[i].p(0, b_)], (.44, .43, .40)) for i, a, b_ in ((1, 3.0, 2.62), (2, 3.0, 3.0), (3, 2.62, 3.0))]; [F[2].rect(a, a + .9, .05, 2.05, (.30, .29, .27), .03) for a in (1.0, 3.6, 6.2, 8.8) if a < L - 1]; slut(h)
skur('skurene vest', (1874.3, -977.0), (1862.9, -975.7), 4.9); skur('skurene øst', (1901.0, -980.5), (1889.5, -979.3), 4.9); skur('skuret syd', (1869.0, -1025.2), (1857.5, -1023.9), 4.9)
[hae('rækkehusene, hækken %d' % i, a, c_, -5.3, 1.25, (.058, .088, .027), 10750 + i, 1.2) for i, (a, c_) in enumerate(((207.5, 226.5), (236.5, 285.0)))]
for i, t in enumerate((229.2, 231.5, 233.8)): h = ny(N + 'den rødhvide pæl %d' % i); [O4.ror(h, pt(t, -5.6), .06, a, b_, c, 8) for a, b_, c in ((0, .3, HVB), (.3, .55, FRD), (.55, .8, HVB), (.8, 1.0, FRD))]; h.parts = [Point(pt(t, -5.6)).buffer(.1)]; slut(h)
h = ny(N + 'pileskiltet syd'); g = h.face(pt(263.6, -4.45), pt(258.6, -4.45)); g.rect(0, g.L, .7, 1.3, HVB, 0); [g.poly([(a + .3, .74), (a + .65, .74), (a + .35, 1.0), (a + .65, 1.26), (a + .3, 1.26), (a, 1.0)], FRD, .01) for a in [.15 + .8 * k for k in range(6)]]; [kl(h, t - .04, t + .04, -4.57, -4.49, 0, 1.35, (.40, .41, .42)) for t in (259.2, 263.0)]; h.parts = [LineString([pt(258.6, -4.5), pt(263.6, -4.5)]).buffer(.1)]; slut(h)

# ================= the road: asphalt 8 m wide, dashed edge lines, slabs on the north side and only grass on the south side
ASK = (.100, .099, .103); FLS = (.225, .223, .216)
T0 = 50.0; KRYD = ((110.5, 119.5), (173.5, 182.5), (196.0, 209.5))
langs('asfalten nord', T0, 254.0, 3.2, 4.15, ASK, .03)
[langs('asfalten syd %d' % i, a, c_, -3.95, -3.2, ASK, .03) for i, (a, c_) in enumerate(((T0, 197.0), (208.5, 285.0)))]
langs('fortovet nord', T0, 254.0, 4.25, 5.95, FLS, .045); streg(3, T0, 254.0, 4.2)
for s in (1, -1):
    t = T0 + 1
    while t < 283: (s > 0 and t > 252) or (s < 0 and any(a < t < b_ for a, b_ in KRYD)) or streg(1, t, t + 1.5, 2.95 * s); t += 3.0
[streg(1, t, t + 2.0, 0) for a, b_ in ((184, 199), (217, 232), (238, 256), (266, 283)) for t in [a + 3.2 * i for i in range(int((b_ - a) / 3.2) + 1)]]
for k in range(9): a = -3.6 + .9 * k; pl('fodgængerfeltet %d' % k, rk(212.4, 215.6, a, a + .48), (.60, .60, .58), .05)
skilt('fodgængerskiltet syd', (211.4, -4.9), 'g'); skilt('fodgængerskiltet nord', (216.6, 6.4), 'g')
def haj(n, t, o, d): [malet('%s %d' % (n, i), *((t + .7 * i, t + .7 * i + .4, o, o + d))) for i in range(9)] if 0 else None
skilt_ned('Kringelborg Alle, vigepligten ved Holger Brodthagensvej', 207.8, -6.2, -1)
vejnavn('Holger Brodthagensvej', 191.0, -8.6, 'Holger Brodthagensvej', 1, .95, True, 2.4); vejnavn('Kringelborg Alle', 256.2, 7.6, 'Kringelborg Alle', 1, 2.5)
def lys_(i, t, o=7.5): h = ny(N + 'gadelygten %d' % i); O4.ror(h, pt(t, o), .08, 0, 7.6, (.40, .41, .42), 8); kl(h, t - .04, t + .04, o - 1.5, o, 7.55, 7.64, (.40, .41, .42)); kl(h, t - .14, t + .14, o - 2.1, o - 1.4, 7.5, 7.64, (.30, .31, .32)); h.parts = [Point(pt(t, o)).buffer(.12)]; slut(h)
[lys_(i, t) for i, t in enumerate((58.0, 92.0, 130.0, 166.0, 205.5, 241.0))]
h = ny(N + 'kabelskabet'); kl(h, 134.0, 134.9, 7.7, 8.1, 0, 1.1, (.34, .36, .34)); h.parts = [Point(pt(134.4, 7.9)).buffer(.4)]; slut(h)
h = ny(N + 'affaldskurven'); O4.ror(h, pt(136.4, 7.6), .04, 0, 1.2, (.30, .31, .32), 6); O4.ror(h, pt(136.4, 7.6), .2, .5, 1.1, (.07, .11, .08), 10); h.parts = [Point(pt(136.4, 7.6)).buffer(.2)]; slut(h)
tavle('Nykøbing F', (33.0, 7.4), 1.9, 'x', 'Nykøbing F', '#30343a', HVB) if 0 else None
def bytavle(n, t, o, z0, z1, w, c, tx, fg):
    h = ny(N + n); [O4.ror(h, pt(t, o + s * w * .42), .035, 0, z1, (.42, .43, .44), 6) for s in (-1, 1)]
    for y in (h.face(pt(t - .03, o + w / 2), pt(t - .03, o - w / 2)), h.face(pt(t + .03, o - w / 2), pt(t + .03, o + w / 2))): y.rect(0, y.L, z0, z1, (.06, .065, .07), 0); y.rect(.04, y.L - .04, z0 + .04, z1 - .04, c, .01); y.label(y.L / 2, (z0 + z1) / 2, y.L * .86, (z1 - z0) * .5, .03, tx, fg, '')
    h.parts = [Point(pt(t, o + s * w * .42)).buffer(.07) for s in (-1, 1)]; slut(h)
bytavle('skiltet til golfklubben', 33.5, -6.6, 1.1, 1.6, 2.2, BLA, 'Golfklubben Storstrømmen', '#ffffff')

# ================= the wood along the north side, with the brick path to the student flats
SKOVG = ((.052, .082, .022), (.066, .094, .026), (.082, .100, .028), (.045, .072, .022), (.095, .100, .034)); i = 0; t = 58.0
while t < 203:
    l = random.uniform(5.0, 7.0)
    if not (179.5 < t + l and t < 188.0): krat('skovbrynet nord %d' % i, t, t + l, 9.6 + random.uniform(-.3, .7), 3.0, random.uniform(1.5, 3.2), SKOVG[i % 5], 10760 + i); i += 1; krat('skovbunden nord %d' % i, t + 1, t + l + 1, 14.5 + random.uniform(-1, 1), 4.2, random.uniform(2.2, 4.0), SKOVG[(i + 2) % 5], 10800 + i) if t + l + 1 < 180 or t > 188 else None
    t += l + random.uniform(-.4, .5)
langs('stien til kollegierne', 183.2, 186.2, 5.9, 22.0, (.255, .130, .085), .045)
i = 0; t = 199.5                                                                         # low planting in front of the terraces' gables
[krat('rækkehusene, buskene %d' % i, a, c_, o, 1.8, z, SKOVG[i % 5], 10850 + i) for i, (a, c_, o, z) in enumerate(((211, 215, -9.0, 1.6), (238, 242, -11.0, 1.8), (250, 254, -12.5, 1.4), (266, 271, -10.5, 1.7), (276, 281, -12.0, 2.0)))]
gran(N + 'fyrren ved rækkehusene', pt(212.5, -12.0), 10.5, 7.4, (.022, .042, .020), 10860, 3.6, 8); gran(N + 'fyrren ved rækkehusene 1', pt(211.0, -24.0), 9.0, 6.6, (.024, .044, .020), 10861, 3.0, 8)

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = [554123488, 614426980, 614429336, 614429989, 614431518, 614431426, 614427620, 614427775, 614430429, 614430849, 614427666, 614429179]; OSM = tuple(i for i in OSM if i != 614426980)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
_g, _b = (104, 104, 104), (146, 138, 126)
PAVED = [(Polygon(P), _g) for P in (((1695.0, -933.0), (1713.0, -930.5), (1719.5, -935.5), (1714.5, -968.0), (1709.0, -957.0), (1706.0, -946.0), (1701.7, -939.4), (1694.0, -945.0)), ((1739.0, -938.5), (1751.0, -931.0), (1758.5, -932.0), (1755.0, -955.0), (1776.0, -960.0), (1775.0, -1020.0), (1766.0, -1030.0), (1753.0, -1022.0), (1765.4, -970.0), (1732.0, -964.5), (1735.5, -953.0)))]
PAVED += [(_P((158.5, -12.0) if 0 else (171.5, -7.0), (200.0, -7.5), (200.5, -47.8), (171.5, -47.8)), _g), (_P((187.5, -47.8), (200.5, -47.8), (199.5, -84.0), (172.0, -84.0), (172.0, -74.5), (188.5, -74.0)), _g)]
LAWNS = [_P(*rk(u, v, a[2], a[3])) for a in ((52, 74, -12.0, -4.0), (78, 110, -15, -4.0), (120, 157, -40, -4.0), (184, 198, -7.4, -4.0), (209, 226, -30, -4.0), (226, 260, -24, -4.0), (262, 285, -24, -4.0), (52, 182, 6.0, 20), (187, 254, 6.0, 22), (230, 243, -76, -33), (256, 270, -76, -33)) for T_ in (_st1(a[0], a[1]),) for u, v in zip(T_, T_[1:])]
TREES = {}
_T = [((91.0 + 0, 12.0), 1.1, 0)]; _T = []
for t in range(60, 204, 6):
    for o in (12.5, 18.5, 25.0):
        u, v_ = t + random.uniform(-1.8, 1.8), o + random.uniform(-1.6, 1.6)
        if not 180 < u < 189: _T.append(((u, v_), random.uniform(1.15, 1.75), random.randrange(2)))
_T += [((249.0, 9.0), 1.1, 0), ((138.0, -24.0), 1.0, 0), ((150.0, -30.0), 1.05, 0), ((62.0, -12.0), .85, 0), ((209.5, -8.5), 1.4, 1)] + [((t, o), z, 2) for t, o, z in ((216.5, -10.0, 1.3), (219.5, -12.5, 1.45), (222.5, -10.5, 1.35), (225.0, -14.0, 1.2), (249.0, -9.5, 1.4), (252.5, -12.5, 1.3), (255.5, -9.0, 1.5), (258.0, -11.0, 1.35), (243.0, -14.0, 1.1), (269.0, -12.0, 1.2), (276.0, -15.0, 1.25))]
import json                                                                              # the mapped trees along the road: maples, not birches
_el = json.load(open('by_osm.json')); _el = _el['elements'] if isinstance(_el, dict) else _el
KORT = [(e['id'], (e['lon'] - 11.86742) * 64222, (e['lat'] - 54.76776) * 110574) for e in _el if e['type'] == 'node' and e.get('tags', {}).get('natural') == 'tree']; del _el
KORT = [t for t in KORT if 1640 < t[1] < 2000 and -990 < t[2] < -700]; _lin = LineString(_W[:12])
for k, (i_, x, y_) in enumerate(KORT):
    if _lin.distance(Point(x, y_)) < 9: TREES[i_] = 0; d_ = _lin.distance(Point(x, y_)); nord_ = y_ > _lin.interpolate(_lin.project(Point(x, y_))).y; x, y_ = (x + .23 * (8.0 - d_), y_ + .97 * (8.0 - d_)) if nord_ and d_ < 8 else (x, y_); NYT = (x, y_, 1.25 + .12 * (k % 3), k % 2); _T.append((None, NYT[2], NYT[3], x, y_))
_T = [(a[3:] if a[0] is None else pt(*a[0]), a[1], a[2]) for a in _T]; NYTRAE = [(*p, s) for p, s, k in _T]; ART = [(*p, k, 0) for p, s, k in _T]
SKILTE = []; KLASSE = {1200815583: 16, 131538874: 16}
CARS = [_bil(i + 297, *c) for i, c in enumerate(((60.0, -21.5, 0, 1), (63.0, -21.5, 0, -1), (69.0, -22.0, 0, 1), (174.0, -16.0, 0, 1), (177.2, -16.0, 0, 1), (180.4, -16.0, 0, -1), (190.0, -42.0, 0, 1)))]
EGNE = unary_union([LineString([pt(u, 0), pt(v, 0)]).buffer(6.0) for u, v in zip([0] + [s for s in _S if 0 < s < 285], [s for s in _S if 0 < s < 285] + [285])])
