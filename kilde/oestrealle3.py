# Oestre Alle from the youth hostel southwards: the narrow lane through Vesterskov past the football club (123), MO.VE, the camp site (112) and the squash club, down to Kringelborg Alle.
# Reference only, no imagery included: Street View by Google, October 2025, aerial pictures, and building outlines from OpenStreetMap.
# Guessed: all sides that face away from the lane, the cabins of the camp site beyond the first ones, and where the single trees of the wood stand.
import math, types, random
from shapely.geometry import Polygon, Point, LineString
from oestrealle2 import *
import solvej as SV, solvej2 as S2, oestrealle as O1, oestrealle2 as O2, oesterbrogade4 as O4, gadehuse as G, ryesgade as RY, neckel as NK, pontop as PO, gedservej8 as G8
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3)
N = 'Østre Alle '
_W = [(1742.7, -160.4), (1745.9, -231.6), (1752.2, -377.4), (1752.7, -391.1), (1753.3, -407.1), (1757.4, -513.3), (1761.9, -594.4), (1761.0, -616.5), (1738.8, -708.7), (1727.9, -751.9), (1725.4, -762.7), (1693.5, -895.2), (1689.6, -911.3)]; _S = [0]
for _a, _b in zip(_W, _W[1:]): _S.append(_S[-1] + math.dist(_a, _b))
def pt(t, o):                                                                           # t = metres south from the bend at the hostel, o = metres EAST of the middle of the lane
    i = max([j for j in range(len(_W) - 1) if t >= _S[j]] or [0]); a, b = _W[i], _W[i + 1]; l = math.dist(a, b); u = ((b[0] - a[0]) / l, (b[1] - a[1]) / l); s = t - _S[i]; return a[0] + u[0] * s - u[1] * o, a[1] + u[1] * s + u[0] * o
def to(x, y):                                                                           # the way back: map metres to (t, o)
    B_ = None
    for i, (a, b) in enumerate(zip(_W, _W[1:])):
        l = math.dist(a, b); u = ((b[0] - a[0]) / l, (b[1] - a[1]) / l); s = (x - a[0]) * u[0] + (y - a[1]) * u[1]; o = -(x - a[0]) * u[1] + (y - a[1]) * u[0]; e = max(0, -s if i else 0, s - l if i < len(_W) - 2 else 0) + abs(o)
        if B_ is None or e < B_[0]: B_ = (e, _S[i] + s, o)
    return B_[1], B_[2]
def _om(M, names):
    for n in names.split(): f = getattr(M, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(RY, 'pl mu bk port stakit carport bagh kv'); _om(NK, 'kl rh wn'); _om(SV, 'lygte _bil'); _om(O1, 'win pille garage'); _om(G8, 'skilt stop'); _om(O2, '_P sten Hv tavle langs')
def fri(n, p, r=.06): h = ny(N + n); h.parts = [Point(pt(*p)).buffer(r)]; return h
def M(*R): return [to(*p) for p in R]                                                   # map points to (t, o)
def plm(n, R, c, z=.045): plade(N + n, R, z, c)
plade = lambda n, R, z, c: (lambda h: (h.lid(R, z, c, True), setattr(h, 'parts', [Point(R[0]).buffer(.02)]), slut(h), setattr(h, 'parts', [])))(ny(n))
SOT, SOTR, TRP = (.0225, .0235, .025), (.044, .046, .049), (.30, .215, .150)
ROD, ROT, HVK = (.265, .042, .034), (.082, .078, .074), (.60, .60, .58)

# ================= MO.VE, no. 123B: four rows of black timber houses with ribbed metal roofs, gables towards the lane
def sort(n, x0, x1, y0, y1, r=4.0, e=3.0, gav=(1, 1), tag=SOTR):                        # ridge east-west; first face = the west gable, x from its north corner
    h, q, L, F = hus(n, (x0, y1), (x0, y0), x1 - x0, e, SOT); sadel(h, q, 0, L, 0, x1 - x0, e, r, tag, 'd', SOT, .12, SOT); f, r_, b, l = F
    for y in F: [y.box(x, x + .05, 0, e, (.036, .037, .039), .04, 0) for x in [i * .62 for i in range(1, int(y.L / .62))]]
    [f.box(x, x + .05, e, e + r * (1 - abs(2 * x / L - 1)) - .15, (.036, .037, .039), .04, 0) for x in [i * .62 for i in range(1, int(L / .62))]]
    for s in (0, 1): [h.slope([(*q(L * s + (-.1 if s == 0 else .1), d), e + .06), (*q(L * s + (-.1 if s == 0 else .1), d + .05), e + .06), (*q(L / 2, d + .05), e + r + .05), (*q(L / 2, d), e + r + .05)], (.075, .078, .082)) for d in [i * .9 for i in range(1, int((x1 - x0) / .9))]]
    return h, q, L, F
h, q, L, F = sort('MO.VE, nordhuset', 1769.0, 1787.0, -397.5, -387.8); f, r, b, l = F
[f.box(1.0 + i * .2, 1.18 + i * .2, .1, 2.7, (TRP, (.26, .185, .13), (.33, .24, .17))[i * 7 % 3], .06, 0) for i in range(32)]; f.label(2.9, 3.45, 3.6, 1.0, .06, 'MO.VE', '#f2f2ee', ''); [f.box(a, a + .1, .05, 2.6, (.42, .27, .13), .12, .06) for a in (7.7, 8.45)]; [f.box(7.7, 8.55, z, z + .1, (.42, .27, .13), .12, .06) for z in (.05, .85, 1.65, 2.5)]; f.label(8.95, 1.9, .5, .5, .06, '123B', '#d8d8d4', ''); slut(h)
h, q, L, F = sort('MO.VE, den store sal', 1793.0, 1828.0, -405.7, -396.2); [wn(F[3], (6, 14, 22, 30), ((.4, 2.4),), 2.2, 2, 1, SOT)]; slut(h)
h, q, L, F = sort('MO.VE, midterhuset', 1767.6, 1790.0, -416.2, -407.2); f, r, b, l = F; win(f, 4.3, 6.4, .45, 2.35, 1, 1, SOT); wn(l, (17.6, 13.8), ((.2, 2.3),), 1.8, 1, 1, SOT); O4.ror(h, (1772.6, -410.6), .4, 5.4, 7.2, (.06, .06, .062), 8); slut(h)
h, q, L, F = sort('MO.VE, drivhuset', 1790.0, 1816.0, -416.2, -407.2, tag=(.36, .39, .39)); slut(h)
h, q, L, F = sort('MO.VE, det tredje hus', 1777.0, 1823.0, -425.5, -416.2); wn(F[0], (2.6,), ((.2, 2.3),), 1.6, 1, 1, SOT); slut(h)
h, q, L, F = sort('MO.VE, sydhuset', 1774.5, 1790.0, -435.5, -426.0); f, r, b, l = F; win(f, 3.4, 4.8, .1, 2.2, 2, 1, SOT); win(f, 5.8, 6.9, 3.3, 4.5, 1, 1, SOT); wn(F[1], (5, 10), ((.4, 2.3),), 1.8, 1, 1, SOT); slut(h)
h = ny('MO.VE, passagen'); q = lambda s, d: (1777.3 + d, -397.5 - s)                      # open porch under a see-through ridge roof, glass doors at its far end
for s0, s1, z0, z1 in ((-.2, 4.85, 3.0, 7.1), (9.9, 4.85, 3.0, 7.1)): R_ = [(*q(s0, 0), z0), (*q(s1, 0), z1), (*q(s1, 15.8), z1), (*q(s0, 15.8), z0)]; h.slope(R_ if s0 > 0 else R_[::-1], (.36, .41, .40)); [h.slope([(*q(s0, d), z0 + .02), (*q(s0, d + .14), z0 + .02), (*q(s1, d + .14), z1 + .02), (*q(s1, d), z1 + .02)], SOT) for d in (0, 5.2, 10.4, 15.6)]
y = h.face(q(0, 9.0), q(9.7, 9.0)); y.rect(0, 9.7, 0, 3.0, SOT); y.poly([(0, 3.0), (9.7, 3.0), (4.85, 7.0)], (.075, .080, .086), .01); y.rect(2.6, 7.1, .1, 2.6, GLASS, .04); [y.box(x, x + .08, .05, 2.65, SOT, .08, 0) for x in (2.55, 4.05, 5.55, 7.05)]; h.parts = [Polygon([q(0, 9), q(9.7, 9), q(9.7, 15.8), q(0, 15.8)])]; slut(h)
plm('MO.VE, dækket', [(1764.6, -406.6), (1793, -406.8), (1793, -397.8), (1764.6, -398.4)], (.33, .325, .31), .06); h = ny('MO.VE, trærampen'); TRG = (.34, .31, .27); h.slope([(1764.0, -402.6, .05), (1768.0, -402.6, .5), (1768.0, -399.4, .5), (1764.0, -399.4, .05)], TRG); h.lid([(1768.0, -402.6), (1775.0, -402.6), (1775.0, -399.4), (1768.0, -399.4)], .5, TRG, True); [h.face(a, b_).rect(0, math.dist(a, b_), 0, .5, (.20, .18, .155)) for a, b_ in (((1768, -402.6), (1775, -402.6)), ((1775, -399.4), (1768, -399.4)))]; [h.lid([(x, -402.6), (x + .03, -402.6), (x + .03, -399.4), (x, -399.4)], .51, (.16, .145, .12), True) for x in [1768.2 + .3 * i for i in range(22)]]; h.parts = [Polygon([(1768, -402.6), (1775, -402.6), (1775, -399.4), (1768, -399.4)])]; slut(h)
GRV = (.34, .295, .235); plm('MO.VE, gruspladsen', [(1755.3, -384.6), (1762.4, -384.0), (1770.0, -386.6), (1768.6, -398.0), (1764.8, -406.8), (1762.2, -407.0), (1770.6, -418.4), (1774.2, -430.0), (1771.4, -430.6), (1766.6, -419.8), (1758.4, -408.4), (1756.0, -404.0)], GRV); plm('MO.VE, stien mod nord', [(1754.6, -377.4), (1768.0, -380.6), (1787.0, -383.4), (1808.0, -386.8), (1828.0, -390.4), (1836.6, -391.6), (1836.6, -395.4), (1827.6, -394.4), (1808, -391.0), (1787.0, -387.0), (1768.0, -384.4), (1754.8, -382.0)], GRV, .04)
plm('stien ved bålhytten', [(1750.4, -388.6), (1750.6, -393.4), (1737.6, -400.2), (1724.0, -396.4), (1724.4, -393.2), (1737.4, -396.6)], (.235, .225, .21), .04)
BRM = (.145, .070, .050)
def brunmast(i, x, y, z=6.0, sp=False):
    h = ny('MO.VE, den brune mast %d' % i); O4.ror(h, (x, y), .09, 0, z, BRM, 8); O4.ror(h, (x, y), .2, z - .3, z, (.10, .06, .05), 8)
    if sp: [h.block([(x + a - .17, y - .15), (x + a + .17, y - .15), (x + a + .17, y + .15), (x + a - .17, y + .15)], zz, zz + .3, SOT, SOT) for a, zz in ((-.35, z - .5), (.35, z - .3), (.1, z - 1.6))]; h.block([(x - .25, y - .05), (x + .25, y - .05), (x + .25, y + .2), (x - .25, y + .2)], 1.1, 1.6, SOT, SOT)
    h.parts = [Point(x, y).buffer(.1)]; slut(h)
brunmast(0, 1758.6, -396.6, 6.6, True); [brunmast(i + 1, x, y, 4.2) for i, (x, y) in enumerate(((1741.8, -386.0), (1735.6, -391.8), (1742.4, -406.6), (1764.6, -424.8)))]
for i, (x, y) in enumerate(((1756.6, -391.4), (1749.0, -397.6))): h = ny('MO.VE, infostanderen %d' % i); h.block([(x - .12, y - .2), (x + .12, y - .2), (x + .12, y + .2), (x - .12, y + .2)], 0, 2.0, (.055, .055, .056), SOT); h.block([(x - .13, y - .21), (x + .13, y - .21), (x + .13, y + .21), (x - .13, y + .21)], 2.0, 2.45, (.62, .27, .02), (.62, .27, .02)); h.parts = [Point(x, y).buffer(.1)]; slut(h)
def kampe(n, P):                                                                        # single large boulders
    h = ny(N + n)
    for i, (x, y, r_) in enumerate(P):
        c = ((.24, .22, .20), (.21, .20, .19), (.27, .24, .21))[i % 3]; a0 = i * 1.7; K = [[(x + r_ * k * (1 + .13 * math.sin(j * 2.1 + i)) * math.cos(a0 + math.pi * j / 4), y + r_ * k * .75 * math.sin(a0 + math.pi * j / 4), r_ * z) for j in range(8)] for k, z in ((1.0, 0), (1.15, .35), (.85, .75), (.35, .95))]
        for A_, B_ in zip(K, K[1:]): [h.slope([A_[j], A_[(j + 1) % 8], B_[(j + 1) % 8], B_[j]], c) for j in range(8)]
        h.slope([K[3][j] for j in (0, 2, 4, 6)], c)
    h.parts = [Point(x, y).buffer(.3) for x, y, _ in P]; slut(h)
kampe('stenene ved MO.VE', [(1746.0, -384.4, 1.0), (1744.4, -387.4, .7), (1746.6, -388.6, .45), (1740.0, -391.6, .8), (1737.0, -389.6, .5), (1744.8, -400.4, .8), (1741.6, -404.4, .7), (1746.6, -403.0, .5), (1747.2, -409.0, .8), (1765.6, -383.6, .5), (1771.4, -384.4, .45), (1762.6, -379.4, .5)])
def opbinding(i, x, y):                                                                 # stakes round a young tree
    h = ny('MO.VE, træstøtten %d' % i); [O4.ror(h, (x + .55 * math.cos(a), y + .55 * math.sin(a)), .045, 0, 1.7, (.55, .52, .46), 6) for a in (.4, 2.5, 4.6)]; h.parts = [Point(x, y).buffer(.3)]; slut(h)
UNGE = ((1764.6, -388.6), (1764.0, -393.2), (1762.0, -385.8), (1763.6, -421.0), (1758.4, -428.0)); [opbinding(i, *p) for i, p in enumerate(UNGE)]

# ================= the football club, no. 123: a long low house under a pale concrete edge
KLB, KLK, KLG = B(.44, .40, .31), (.47, .47, .45), (.042, .105, .070); C_ = G._way(488332118); C_ = C_[:-1] if C_[0] == C_[-1] else C_; C_ = C_ if Polygon(C_).exterior.is_ccw else C_[::-1]
h = ny(N + '123, klubhuset'); F = mure(h, C_, 0, 3.05, KLB); fladt(h, F, 3.55, KLK, (.33, .33, .325)); [y.box(-.5, y.L + .5, 3.0, 3.5, KLK, .5, 0) for y in F]
for y in F:
    if y.L > 8: m = int(y.L / 3.6); [(y.rect(i * y.L / m + .25, (i + 1) * y.L / m - .25, .5, 2.4, HVK, .03) if (i * 5 + int(y.L)) % 3 else y.rect(i * y.L / m + .25, (i + 1) * y.L / m - .25, .5, 2.4, GLASS, .03), y.rect(i * y.L / m + .1, (i + 1) * y.L / m - .1, 2.4, 2.95, KLG, .035), y.box(i * y.L / m - .1, i * y.L / m + .1, 0, 3.0, KLG, .08, 0)) for i in range(m)]
h.block([(1769.4, -212.6), (1770.8, -212.6), (1770.8, -211.2), (1769.4, -211.2)], 3.5, 5.3, KLB, KLK); O4.ror(h, (1770.1, -211.9), .03, 5.3, 8.0, (.3, .3, .3), 5); slut(h)
def container(n, x0, x1, y0, y1, z, c):
    R = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; h = ny(N + n); F = mure(h, R, 0, z, c); h.lid(R, z, tuple(v * .8 for v in c), True); [[y.box(x, x + .13, .14, z - .14, tuple(v * 1.25 for v in c), .03, 0) for x in [.1 + .28 * i for i in range(int((y.L - .1) / .28))]] for y in F]; [y.box(0, y.L, a, b_, tuple(v * .75 for v in c), .05, 0) for y in F for a, b_ in ((0, .14), (z - .14, z))]; h.parts = [Polygon(R)]; slut(h)
container('123, den rustrøde container', 1749.0, 1751.4, -213.0, -206.9, 2.6, (.205, .060, .042)); container('123, traileren', 1752.4, 1754.4, -209.6, -206.6, 2.3, (.56, .56, .55)); container('123, den grønne container', 1754.8, 1757.0, -212.4, -206.6, 2.6, (.050, .175, .095)); h = fri('123, den rødhvide pæl', to(1748.6, -209.8)); [kl(h, to(1748.6, -209.8)[0] - .06, to(1748.6, -209.8)[0] + .06, to(1748.6, -209.8)[1] - .06, to(1748.6, -209.8)[1] + .06, a, b_, c) for a, b_, c in ((0, .7, HVK), (.7, .82, (.55, .04, .03)), (.82, .95, HVK), (.95, 1.05, (.62, .33, .02)), (1.05, 1.2, HVK))]; slut(h)
hk(N + '123, hækken mod vejen', (1748.4, -164.8), (1749.6, -192.0), 1.8, 1.15, (.060, .105, .032), 5001); hk(N + '123, hækken mod p-pladsen', (1749.4, -164.6), (1753.0, -164.2), 1.6, 1.15, (.060, .105, .032), 5002); hk(N + '123, hækken ved klubhuset', (1750.8, -191.6), (1756.0, -191.4), 1.4, 1.2, (.055, .098, .030), 5003); plm('123, pladsen ved containerne', [(1747.2, -194.0), (1757.6, -193.4), (1757.9, -206.4), (1747.4, -206.8)], (.205, .195, .18))
def rund(n, x, y, w, txt, c, z0=.7, z1=1.35):                                            # sign between two bent steel legs, text towards the north-west
    h = ny(N + n); a = math.radians(-122); u = (math.cos(a), math.sin(a)); A_, Z_ = (x - u[0] * w / 2, y - u[1] * w / 2), (x + u[0] * w / 2, y + u[1] * w / 2); g = h.face(A_, Z_); g.rect(0, w, z0, z1, c); g.label(w / 2, (z0 + z1) / 2, w * .85, .34, .02, txt, '#ffffff' if c[2] > .2 else '#223a7a', ''); [g.box(s, s + .06, 0, z1 + .1, STH, .03, -.03) for s in (-.06, w)]; g.box(-.06, w + .06, z1 + .04, z1 + .1, STH, .03, -.03); k = h.face(Z_, A_); k.rect(0, w, z0, z1, STH, .02); h.parts = [Point(x, y).buffer(.2)]; slut(h)
rund('skiltet til Folkedanserhuset', 1748.6, -153.6, 2.3, 'Folkedanserhuset', (.045, .15, .46)); rund('cykelruteskiltet', 1751.4, -154.6, .5, '', (.035, .10, .36), .6, 1.7)

# ---- rails round the pitches, grey wood
GTR = (.27, .265, .25); [rail(N + 'banehegnet %d' % i, [pt(a, o), pt(b_, o)], 1.0, GTR, 2, 3.0, .06) for i, (a, b_, o) in enumerate(((78, 92, 11.6), (99, 112, 11.6), (119, 128, 11.6), (134, 158, 11.6), (164, 200, 11.4), (276, 330, 9.4), (333, 372, 9.4), (375, 398, 9.4)))]
def boldmaal(i, x, y, w=5.0, d=1):
    h = ny('Banerne ved Østre Alle, målet %d' % i); T_ = (x, y); [h.block([(x + a - .06, y - .06), (x + a + .06, y - .06), (x + a + .06, y + .06), (x + a - .06, y + .06)], 0, 2.1, HVB, HVB) for a in (0, w)]; h.block([(x, y - .06), (x + w, y - .06), (x + w, y + .06), (x, y + .06)], 2.0, 2.12, HVB, HVB); [h.slope([(x + a, y, 2.1), (x + a + .06, y, 2.1), (x + a + .06, y + 1.8 * d, .05), (x + a, y + 1.8 * d, .05)], HVB) for a in (0, w - .06)]; [h.slope([(x + a, y, 2.1), (x + a + .02, y, 2.1), (x + a + .02, y + 1.8 * d, .03), (x + a, y + 1.8 * d, .03)], (.55, .55, .54)) for a in [.4 * j for j in range(1, int(w / .4))]]; h.parts = [LineString([(x, y), (x + w, y)]).buffer(.2)]; slut(h)
[boldmaal(i, *p) for i, p in enumerate(((1796.0, -242.6, 5.0, 1), (1786.0, -355.4, 5.0, -1), (1786.0, -462.0, 5.0, 1), (1812.0, -478.0, 5.0, 1), (1800.0, -520.0, 5.0, -1)))]

# ================= the camp site, no. 112: red boarded cabins under dark felt roofs with white barge boards
def hytte(i, w=None, c=ROD, tag=ROT, e=2.3, r=1.5, dor=0, n=None):                       # gabled cabin on a four-cornered outline; the ridge follows the long side
    R = G._way(i); R = R[:-1] if R[0] == R[-1] else R; R = R if Polygon(R).exterior.is_ccw else R[::-1]; a = 0 if math.dist(R[0], R[1]) < math.dist(R[1], R[2]) else 1; R = R[a:] + R[:a]; D = math.dist(R[1], R[2])
    h, q, L, F = hus('Campingpladsen, ' + (n or 'hytten %d' % (i % 1000)), R[0], R[1], D, e, c); sadel(h, q, 0, L, 0, D, e, r, tag, 'd', c, .35, HVB); [y.box(0, y.L, z, z + .03, tuple(v * .7 for v in c), .015, 0) for y in F for z in [.3 + .3 * k for k in range(int(e / .3))]]; [y.box(s, s + .12, 0, e, HVB, .03, 0) for y in F for s in (0, y.L - .12)]
    k = dor * 2; doer(F[k], L * .3, .05, 2.0, .85, HVB, .05, True); wn(F[k], (L * .7,), ((.95, 1.8),), min(1.0, L * .3), 1, 1, HVB, HVB); [wn(y, [1.6 + 3.2 * j for j in range(int((y.L - 1.2) / 3.2))] or [y.L / 2], ((.95, 1.8),), 1.0, 2, 1, HVB, HVB) for y in (F[1], F[3])]; slut(h)
[hytte(i) for i in (237324222, 237324223, 237324224, 237324225, 237324226, 237324227, 237324229, 237324230, 237324231, 237324232, 237324234, 237324235, 237324236, 237324237, 237324238, 237324239, 237324240, 237324255, 614430142)]
hytte(95641341, e=2.9, r=2.4, n='servicehuset'); hytte(614428766, e=2.5, r=1.5, n='det lange hus'); hytte(614429065, e=2.4, r=1.3, n='skuret ved vejen'); hytte(614429324, e=2.2, r=.8, c=(.09, .13, .085), n='det grønne skur'); hytte(237324228, e=2.4, r=1.1, n='det lille hus')
h, q, L, F = hus(N + '112, hovedhuset', (1749.9, -596.0), (1750.6, -584.6), 12.3, 2.7, ROD); f, r, b, l = F; sadel(h, q, 0, L, 0, 12.3, 2.7, 2.1, ROT, 'd', ROD, .45, HVB); [y.box(0, y.L, z, z + .03, (.185, .030, .024), .015, 0) for y in F for z in [.3 + .3 * k for k in range(8)]]; wn(l, (2.5, 5.5, 8.5), ((.8, 2.1),), 1.7, 3, 1, HVB, HVB); wn(r, (3, 7), ((.9, 2.0),), 1.4, 2, 1, HVB, HVB); wn(f, (3.0, 8.0), ((1.1, 2.0),), 1.1, 2, 1, HVB, HVB); slut(h)
h, q, L, F = hus(N + '112, udbygningen', (1752.4, -601.5), (1752.8, -596.4), 7.0, 2.6, ROD); f, r, b, l = F; sadel(h, q, 0, L, 0, 7.0, 2.6, 1.0, ROT, 'd', ROD, .4, HVB); [y.box(0, y.L, z, z + .03, (.185, .030, .024), .015, 0) for y in F for z in [.3 + .3 * k for k in range(8)]]; wn(l, (1.6, 4.4), ((.7, 2.0),), 2.0, 3, 1, HVB, HVB); f.window(2.4, 1.2, 2.0, 1.1, 1, 1, HVB, .08, .05); slut(h)
for i, c, z in ((237324241, ROD, 2.5), (237324242, ROD, 2.5), (237324221, (.12, .075, .05), 2.0)): R_ = G._way(i); R_ = R_[:-1] if R_[0] == R_[-1] else R_; R_ = R_ if Polygon(R_).exterior.is_ccw else R_[::-1]; h = ny('Campingpladsen, skuret %d' % (i % 1000)); F = mure(h, R_, 0, z, c); fladt(h, F, z + .12, HVB, ROT); slut(h)
R_ = G._way(237324233)[:4]; h = ny('Campingpladsen, halvtaget'); h.lid(R_ if Polygon(R_).exterior.is_ccw else R_[::-1], 2.4, (.50, .28, .33), True); [O4.ror(h, p, .06, 0, 2.4, HVB, 6) for p in R_]; h.parts = [Point(R_[0]).buffer(.1)]; slut(h)
plankevaerk(N + '112, det rå plankeværk', [(1754.4, -575.6), (1755.0, -598.8)], 1.85, (.215, .205, .150), .15); plankevaerk(N + '112, det lave plankeværk', [(1755.0, -599.0), (1755.2, -601.6)], 1.25, (.215, .205, .150), .15); hk(N + '112, hækken', (1756.4, -602.0), (1755.6, -608.4), 1.2, 1.05, (.085, .100, .030), 5010); hk(N + '112, hækken ved indkørslen', (1754.6, -609.4), (1737.8, -608.6), 1.1, 1.05, (.080, .100, .030), 5011); hk(N + '112, hækken bag pladsen', (1736.4, -606.0), (1737.0, -598.0), 1.0, 1.2, (.070, .095, .030), 5012); hk('Campingpladsen, hækken ved bommen', (1728.0, -609.0), (1727.4, -622.0), 1.2, 1.3, (.060, .092, .030), 5013); hk('Campingpladsen, hækken syd for indkørslen', (1727.0, -624.6), (1741.0, -626.6), 1.2, 1.2, (.060, .092, .030), 5014)
def bk(n, t0, t1, o, w, z, c, s): O4.busk(N + n, pt(t0, o), pt(t1, o), w, z, c, s, 60 if z > 3.9 else 230)      # capped number of loose leaves: big thickets made the page heavy
stakit('112, det lave stakit', M((1736.4, -603.6), (1749.0, -603.8)), .8, (.24, .22, .17)); bk('112, det klippede træ', *(lambda a: (a[0] - .8, a[0] + .8, a[1]))(to(1749.6, -606.0)), 1.6, 1.9, (.075, .095, .032), 5015); spande(N + '112, spandene', [(1754.4, -611.0), (1753.4, -611.2)])
plm('112, indkørslen', [(1760.0, -607.6), (1760.4, -622.6), (1748.0, -620.6), (1734.0, -620.4), (1729.6, -611.0), (1754.6, -610.8)], (.160, .155, .155))
def dannebrog(i, x, y, z):                                                               # Danish flag on a white pole
    h = ny('Campingpladsen, Dannebrog %d' % i); O4.ror(h, (x, y), .05, 0, z, HVB, 7); g = h.face((x + .06, y), (x + 1.5, y + .35)); k = h.face(g.p(g.L, 0, -.01)[:2], g.p(0, 0, -.01)[:2]); w = g.L
    for y_, m in ((g, 0), (k, 1)): y_.rect(0, w, z - 1.25, z - .1, (.58, .025, .035)); a = w * .30 if not m else w * .58; y_.rect(a, a + .17, z - 1.25, z - .1, HVB, .012); y_.rect(0, w, z - .76, z - .59, HVB, .012)
    h.parts = [Point(x, y).buffer(.1)]; slut(h)
[dannebrog(i, *p) for i, p in enumerate(((1753.2, -605.2, 6.0), (1741.4, -613.2 + 1.8, 6.4), (1735.4, -619.6, 5.6)))]
h = ny('Campingpladsen, bommen'); [h.block([(1736.4, y0), (1736.55, y0), (1736.55, y1), (1736.4, y1)], .95, 1.08, c, c) for y0, y1, c in [(-613.0 + .5 * k, -612.5 + .5 * k, (HVB, (.55, .04, .03))[k % 2]) for k in range(6)]]; h.block([(1736.35, -610.4), (1736.65, -610.4), (1736.65, -610.0), (1736.35, -610.0)], 0, 1.15, HVB, HVB); h.parts = [Point(1736.5, -610.2).buffer(.1)]; slut(h)
def krukke(i, x, y, bl):                                                                 # white oval flower tub
    h = ny('Campingpladsen, blomsterkummen %d' % i); R = [(x + 1.2 * math.cos(math.pi * k / 6), y + .55 * math.sin(math.pi * k / 6)) for k in range(12)]; h.block(R, 0, .55, HVK, (.10, .085, .06)); random.seed(i); [O4.ror(h, (x + random.uniform(-.8, .8), y + random.uniform(-.3, .3)), .12, .5, .75 + random.random() * .25, bl if k % 2 else (.07, .12, .035), 5) for k in range(14)]; h.parts = [Point(x, y).buffer(.6)]; slut(h)
krukke(0, 1754.6, -622.6, (.30, .08, .09)); krukke(1, 1750.8, -621.6, (.42, .10, .12)); krukke(2, 1746.0, -620.0, (.10, .16, .04)); skilt('parkeringsskiltet ved campingpladsen', to(1757.4, -622.8), 's')

# ================= the squash club, no. 1: a dark brown wooden box on a gravel yard
SQ = (.080, .042, .032); C_ = G._way(614430223)[:4]; C_ = C_ if Polygon(C_).exterior.is_ccw else C_[::-1]; h = ny('Nykøbing F. Squash Center'); F = mure(h, C_, 0, 3.75, SQ); fladt(h, F, 3.9, (.07, .04, .03), FELT); [y.box(0, y.L, z, z + .03, (.070, .038, .029), .015, 0) for y in F for z in [.25 * k for k in range(1, 15)]]
for y in F:
    m_ = y.p(y.L / 2, 0, 0)
    if y.L < 8 and m_[0] < 1790: win(y, .9, 2.1, 2.05, 3.15, 2, 2, (.10, .16, .11)); y.rect(3.0, 6.3, .1, 2.9, (.125, .066, .050), .03); y.box(6.5, 6.6, 0, 3.7, (.48, .48, .46), .06, 0)
    elif y.L > 8 and m_[1] < -610: doer(y, 2.2, .3, 2.4, .95, HVB, .05, True)
slut(h); plm('squashklubben, gruspladsen', [(1763.2, -607.4), (1770.4, -606.6), (1787.0, -604.4), (1787.4, -618.6), (1778.0, -618.4), (1771.0, -613.0), (1763.0, -613.4)], (.33, .325, .315)); kampe('stenene ved squashklubben', [(1768.6, -606.4, .5), (1769.0, -614.0, .55), (1766.4, -599.4, .35)]); spande(N + '1, spandene ved squashklubben', [(1770.4, -613.6)]); h = ny('Squashklubben, flagstangen'); O4.ror(h, (1772.6, -601.4), .06, 0, 10.4, HVB, 7); h.parts = [Point(1772.6, -601.4).buffer(.1)]; slut(h)
for i, (x, y) in enumerate(((1771.6, -604.0), (1776.6, -603.4), (1781.0, -602.6), (1783.8, -602.0))): t_, o_ = to(x, y); bk('squashklubbens buske %d' % i, t_ - 1.1, t_ + 1.1, o_, 2.2, 1.35, ((.075, .080, .034), (.10, .070, .035))[i % 2], 5020 + i)

# ================= the wood: a dense green edge along the lane, tall trees behind it
random.seed(77); GRN = ((.075, .115, .032), (.060, .098, .029), (.105, .125, .034), (.150, .130, .034), (.066, .105, .030)); SKOV = []
T_ = lambda y: _S[-1] * 0 + to(*min(((_W[i][0] + (_W[i + 1][0] - _W[i][0]) * k / 20, _W[i][1] + (_W[i + 1][1] - _W[i][1]) * k / 20) for i in range(len(_W) - 1) for k in range(21)), key=lambda p: abs(p[1] - y)))[0]
def kant(n, y0, y1, side, d=3.6, w=3.4, z=(2.0, 3.6), raekker=3, spring=()):               # one side of the lane from y0 to y1 (map metres), leaving out the gaps in spring
    t, t1, i = T_(y0), T_(y1), 0
    while t < t1:
        l = random.uniform(5.0, 7.4); m = pt(t + l / 2, side * (d + w / 2))
        if not any(a > m[1] > b_ for a, b_ in spring): bk('%s %d' % (n, i), t, t + l, side * (d + w / 2 + random.uniform(0, .7)), w, random.uniform(*z), GRN[random.randrange(5)], 5100 + i)
        if raekker > 1:                                                                  # a taller, darker thicket behind, so the wood closes
            m = pt(t + l / 2, side * (d + w + 5.2))
            if not any(a + 2 > m[1] > b_ - 2 for a, b_ in spring): bk('%s, bagest %d' % (n, i), t - .6, t + l + .6, side * (d + w + 5.2 + random.uniform(0, 1.5)), 4.6, random.uniform(4.0, 6.2), GRN[(0, 1, 4)[random.randrange(3)]], 5400 + i)
        for k in range(raekker):
            if random.random() < .88: p = pt(t + random.uniform(0, l), side * (d + 1.6 + k * 5.5 + random.uniform(0, 3.0))); any(a > p[1] > b_ for a, b_ in spring) or SKOV.append((*p, random.uniform(1.25, 1.8)))
        t += l * 1.02; i += 1
kant('skovbrynet vest', -230.0, -362.0, -1); kant('skovkanten ved vandrerhjemmet', -170.0, -204.0, -1, 3.4, 2.4, (1.8, 2.8), 1); kant('skovkanten bag vandrerhjemmet', -206.0, -230.0, -1, 3.4, 3.0, (2, 3), 2); kant('skovbrynet ved banerne', -418.0, -530.0, -1); kant('hækken ved campingpladsen', -531.0, -573.0, -1, 2.9, 2.2, (1.9, 2.8), 0)
kant('skoven mod vest', -628.0, -884.0, -1, 4.0, 3.2, (1.0, 2.6), 3, ((-745, -760),)); kant('skoven mod øst', -624.0, -884.0, 1, 3.6, 3.2, (1.0, 2.8), 2, ((-704, -716), (-756, -770), (-872, -900)))
SKOV += [(x, y, s) for x, y, s in ((1745.6, -372.0, 1.5), (1742.6, -379.6, 1.45), (1735.0, -385.4, 1.4), (1728.4, -376.0, 1.3), (1722.0, -386.0, 1.45), (1744.6, -398.2, 1.6), (1741.0, -411.0, 1.35), (1733.6, -404.6, 1.45), (1724.4, -403.0, 1.3), (1717.0, -394.0, 1.4), (1728.0, -414.0, 1.3), (1716.0, -409.6, 1.35), (1709.0, -380.4, 1.3), (1751.4, -603.6, 1.35), (1749.6, -627.4, 1.45), (1745.0, -632.6, 1.3), (1758.8, -628.0 + 1.4, .9))]
SKOV += [(x, y, .34) for x, y in UNGE] + [(1766.8, -578.0, .75)] + [(1775 + random.uniform(0, 26), y, random.uniform(.9, 1.25)) for y in range(-590, -538, 4)] + [(x, y, s) for x, y, s in ((1757.0, -172.6, 1.0), (1761.6, -172.0, .9), (1766.0, -172.8, .95), (1770.6, -172.2, 1.0), (1775.4, -172.6, .95), (1783.4, -173.0, 1.0), (1788.0, -172.4, 1.05), (1752.6, -170.0, 1.0), (1753.4, -187.0, 1.05), (1754.6, -227.0, 1.1), (1756.0, -238.0, 1.0), (1758.4, -352.0, 1.4), (1759.4, -343.0, 1.35))]
SKOV += [(x, y, random.uniform(.9, 1.3)) for x, y in [(1746.5 + i * 7.5, -146.0 + (i % 2) * 5 - max(0, i - 3) * 1.4) for i in range(10)]] + [(1772.0 + 5.5 * i, -625.0 - 2.4 * (i % 2), 1.0) for i in range(3)]
for i in range(11): t_, o_ = to(1776.0 + (i % 3) * 8.5 + random.uniform(-1, 1), -541.0 - (i // 3) * 12.5 + random.uniform(-2, 2)); bk('krattet ved squashklubben %d' % i, t_ - 5.4, t_ + 5.4, o_, 9.0, random.uniform(4.4, 6.6), GRN[(0, 2, 3, 1)[i % 4]], 5700 + i)
def motorforbud(i, x, y, d):                                                             # no motor vehicles: red ring, white inside; d = the way the front faces (1 = north)
    h = ny(N + 'motorforbuddet %d' % i); O4.ror(h, (x, y), .035, 0, 2.9, STH, 7); a, b = ((x + .36, y + .05), (x - .36, y + .05)) if d > 0 else ((x - .36, y - .05), (x + .36, y - .05)); g = h.face(a, b); k = h.face(g.p(g.L, 0, -.02)[:2], g.p(0, 0, -.02)[:2])
    [y_.poly([(.36 + r_ * math.cos(math.pi * j / 10), 2.5 + r_ * math.sin(math.pi * j / 10)) for j in range(20)], c, o_) for y_, r_, c, o_ in ((g, .36, (.52, .03, .03), 0), (g, .27, (.62, .62, .60), .01), (k, .36, STH, 0))]; g.rect(.2, .52, 2.42, 2.5, SOT, .02); g.rect(.27, .45, 2.5, 2.58, SOT, .02); g.rect(.04, .68, 1.62, 2.06, (.62, .62, .60)); [g.rect(.12, .6, z, z + .03, (.12, .12, .13), .01) for z in (1.72, 1.8, 1.88, 1.96)]; k.rect(.04, .68, 1.62, 2.06, STH); h.parts = [Point(x, y).buffer(.1)]; slut(h)
motorforbud(0, 1739.9, -168.4, 1); motorforbud(1, 1764.4, -600.2, -1)
kampe('stenene ved Kringelborg Alle', [(1688.6, -893.0, .6), (1689.8, -889.8, .45), (1691.0, -887.4, .4), (1692.2, -885.2, .4), (1704.6, -889.4, .5), (1705.0, -891.6, .6), (1706.4, -894.6, .9)]); skilt('parkeringsskiltet ved Kringelborg Alle', to(1700.4, -884.6), 's')
[lygte(i, T_(y), 3.4) for i, y in enumerate((-183, -214, -245, -297, -327, -357, -392, -440, -475, -505, -535, -566, -632, -665, -697, -727, -776, -806, -836, -866))]

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (1051768910, 488332118, 614430652, 95641339, 95641341, 237324241, 237324228, 237324233, 237324221, 237324242, 614428766, 614429065, 614429324, 614430223, 237324222, 237324223, 237324224, 237324225, 237324226, 237324227, 237324229, 237324230, 237324231, 237324232, 237324234, 237324235, 237324236, 237324237, 237324238, 237324239, 237324240, 237324255, 614430142)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
PAVED = [(Polygon(R), c) for R, c in (([(1755, -384), (1770, -385), (1769, -398), (1765, -407), (1774, -430), (1770, -431), (1757, -408)], (152, 140, 122)), ([(1755, -377), (1836, -391), (1836, -396), (1755, -382)], (152, 140, 122)), ([(1829, -391), (1846, -392), (1846, -432), (1829, -430)], (152, 140, 122)), ([(1747, -194), (1757.6, -193.4), (1758, -206.4), (1747.4, -207)], (124, 118, 108)), ([(1760, -607.6), (1760, -622), (1734, -620.4), (1730, -611)], (100, 98, 98)), ([(1763.2, -607), (1787, -604.4), (1787.4, -618.6), (1771, -613), (1763, -613.4)], (146, 144, 140)))]
LAWNS = []
TREES = {}
KLASSE = {37974146: 17, 103427052: 16, 1169131112: 4}                                                   # 17 = narrow lane of worn asphalt with no pavement
NYTRAE = SKOV
CARS = [(1744.0, -623.4, 1.5, 3)] if 0 else []
CYKELVEJ = (37974146,)                                                                    # closed to motor traffic: only bikes and people on foot
EGNE = LineString(_W).buffer(5)
