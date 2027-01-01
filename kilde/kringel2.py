# Kringelborg Alle, the arm to the north: CELF (the vocational school), the roundabout, Svoemmecenter Falster, the tennis hall, the student flats and the car parks.
# Seen on Street View October 2025. East of CELF's arm the road has no pictures at all and is left as it was.
# Guessed: everything in CELF's courtyards and on its east and south sides, the backs of the swimming centre and the tennis hall, most of the flats (only the north row is seen).
import kringel as KR, sys, types
globals().update({k: v for k, v in vars(KR).items() if not k.startswith('__')})
JJ = sys.modules['jesjessen']; KR_ = sys.modules['kringel']; G7 = sys.modules['gedservej7']
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(92); N = 'Kringelborg Alle '
_W = [(1898.0, -956.3), (1899.3, -951.1), (1913.7, -893.9), (1934.0, -813.3), (1934.8, -810.0), (1941.5, -783.6), (1943.0, -777.4)]; _S = [0]
for _a, _b in zip(_W, _W[1:]): _S.append(_S[-1] + math.dist(_a, _b))
def pt(t, o):                                                                           # t = metres north from the main road, o = metres WEST of the arm (the school side is negative)
    i = max([j for j in range(len(_W) - 1) if t >= _S[j]] or [0]); a, b = _W[i], _W[i + 1]; l = math.dist(a, b); u = ((b[0] - a[0]) / l, (b[1] - a[1]) / l); s = t - _S[i]; return a[0] + u[0] * s - u[1] * o, a[1] + u[1] * s + u[0] * o
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu kl rh wn skilt_ned _bil win _P hae hae2 vejnavn malet krat stang'); _om(G7, 'tavle'); _om(KR_, 'hm pylon fuge porte'); _om(O2, 'streg langs'); _om(G8, 'skilt'); STRIBER = []; BUND[0] = (.42, .36, .26)
GUL, GULM, BET, BETM = B(.520, .395, .235), (.36, .27, .16), (.40, .395, .375), (.31, .305, .29); TAGK, SKAL = (.34, .37, .36), (.034, .038, .045)
SVB, ROD, LYT, MBT = (.012, .060, .300), (.50, .022, .028), (.400, .255, .140), (.115, .085, .065); ALU = (.50, .52, .50)
ccw = lambda P: list(P) if Polygon(P).exterior.is_ccw else list(P)[::-1]
def glasv(y, x0, x1, z0, z1, n, m, fr=ALU):                                              # glass wall with a grid of thin bars
    y.rect(x0, x1, z0, z1, GLB, .03); [y.rect(x0 + (x1 - x0) * i / n - .03, x0 + (x1 - x0) * i / n + .03, z0, z1, fr, .05) for i in range(n + 1)]; [y.rect(x0, x1, z0 + (z1 - z0) * i / m - .03, z0 + (z1 - z0) * i / m + .03, fr, .05) for i in range(m + 1)]
# ================= CELF's main building: two storeys of yellow brick under a thin roof with wide eaves, round its courtyards
R0 = G._way(614429434); R0 = [tuple(p) for p in (R0[:-1] if math.dist(R0[0], R0[-1]) < .1 else R0)]; near_ = lambda p, q_: math.dist(p, q_) < .6
R0 = [p for p in R0 if not any(near_(p, q_) for q_ in ((1962.9, -797.6), (1961.6, -787.7), (1983.6, -741.8), (1969.8, -743.4)))]; R0 = ccw([(1971.5, -732.6) if near_(p, (1968.1, -729.9)) else p for p in R0])
h = ny(N + '7, CELF'); HC = 7.0; F = []
graa = lambda y: 1969.5 < (y.a[0] + y.p(y.L, 0)[0]) / 2 < 1990 and -787 < (y.a[1] + y.p(y.L, 0)[1]) / 2 < -771
for a, b_ in zip(R0, R0[1:] + R0[:1]):
    y = h.face(a, b_); F.append(y); gr = graa(y); y.rect(0, y.L, 0, HC, BET if gr else GUL); m = ((a[0] + b_[0]) / 2, (a[1] + b_[1]) / 2); nar = m[0] < 2004 and m[1] > -905 or m[1] > -735; y.L > 1 and y.box(-.5, y.L + .5, HC - .12, HC + .14, TAGK, .75, 0)
    if not gr: [y.rect(0, y.L, z, z + .05, GULM, .01) for z in (.35, 2.75, 3.55, 4.35)]
    if y.L < 3.2: continue
    k = int((y.L - .8) / 3.1)
    for i in range(k):
        x = (y.L - k * 3.1) / 2 + 3.1 * i
        if nar:
            if (i + int(m[0])) % 7 == 3: y.rect(x + .7, x + 2.3, .05, 2.5, HVB, .03); y.rect(x + .8, x + 1.5, .15, 2.4, GLB, .05); y.rect(x + 1.6, x + 2.2, .15, 2.4, GLB, .05)
            else: win(y, x + .35, x + 2.75, .85, 2.15, 3, 1)
            (i + int(m[1])) % 3 and win(y, x + .35, x + 2.75, 4.7, 5.95, 3, 1)
        elif i % 2 == 0: y.rect(x + .3, x + 5.2 if i < k - 1 else x + 2.6, .9, 2.2, GLB, .03); y.rect(x + .3, x + 5.2 if i < k - 1 else x + 2.6, 4.7, 5.95, GLB, .03); y.rect(x + .2, x + .3, .8, 6.0, HVB, .03)
TAG_ = Polygon(R0).buffer(.72, join_style=2); TAG_ = TAG_ if TAG_.geom_type == 'Polygon' else max(TAG_.geoms, key=lambda g_: g_.area)
for r_ in shapely_tri(TAG_) if 0 else [0]: h.lid(list(TAG_.exterior.coords)[:-1], HC + .13, (.175, .18, .18), True) if not TAG_.interiors else None
if TAG_.interiors: h.lid(R0, HC + .13, (.175, .18, .18), True)
h.parts.append(Polygon(R0).buffer(0)); slut(h)
# ---- the entrance: blue wall, steel canopy, glass front
A, Z = (1970.7, -786.5), (1968.2, -797.1); h = ny(N + '7, CELF, hovedindgangen'); y = h.face(A, Z); glasv(y, .3, y.L - .3, .05, 5.6, 7, 4, (.20, .21, .22)); y.rect(4.0, 6.6, .05, 2.5, HVB, .07); [y.rect(a, a + 1.1, .15, 2.4, GLB, .09) for a in (4.15, 5.35)]
D_ = lambda s, o_: y.p(s, 0, o_)[:2]; bw = h.face(D_(-.2, 9.0), D_(-.2, .1)); bw2 = h.face(D_(.15, .1), D_(.15, 9.0)); [(g.rect(0, g.L, 0, 5.4, SVB, 0), [g.rect(.7 + 1.4 * i, 1.5 + 1.4 * i, 3.4, 4.3, tuple(v * .55 for v in SVB), .02) for i in range(6)]) for g in (bw, bw2)]; g = h.face(D_(-.2, 9.0), D_(.15, 9.0)) if 0 else h.face(D_(-.2, 9.0), D_(.15, 9.0)); g.rect(0, g.L, 0, 5.4, SVB); h.lid(ccw([D_(-.2, 9), D_(.15, 9), D_(.15, .1), D_(-.2, .1)]), 5.4, SVB, True)
h.block(ccw([D_(-.6, 9.6), D_(10.6, 9.6), D_(10.6, .1), D_(-.6, .1)]), 6.05, 6.25, (.23, .25, .25), (.20, .215, .215)); h.lid(ccw([D_(-.6, 9.6), D_(10.6, 9.6), D_(10.6, .1), D_(-.6, .1)])[::1], 6.27, (.20, .215, .215), True); h.quad([(*p_, 6.04) for p_ in ccw([D_(-.6, 9.6), D_(10.6, 9.6), D_(10.6, .1), D_(-.6, .1)])[::-1]], (.16, .175, .175)); [h.block(ccw([D_(-.6 + 1.6 * i, 9.6), D_(-.5 + 1.6 * i, 9.6), D_(-.5 + 1.6 * i, .1), D_(-.6 + 1.6 * i, .1)]), 5.75, 6.05, (.18, .195, .195), (.18, .195, .195)) for i in range(8)]; [O4.ror(h, D_(a, 9.1), .09, 0, 6.0, (.25, .27, .27), 8) for a in (4.9, 10.3)]
h.parts = [LineString([D_(0, .3), D_(0, 9.0)]).buffer(.2)] + [Point(D_(a, 9.1)).buffer(.12) for a in (4.9, 10.3)]; slut(h)
# ---- the glass corner and the glass stair tower at the south end
def glastaarn(n, R_, z, ny_):
    h = ny(N + n); F = [h.face(a, b_) for a, b_ in zip(R_, R_[1:] + R_[:1])]; [(y.rect(0, y.L, 0, z, GLB), glasv(y, 0, y.L, .05, z, max(1, round(y.L / 1.5)), ny_, (.52, .56, .53))) for y in F]; h.lid(R_, z + .02, (.22, .23, .23), True); [y.box(-.1, y.L + .1, z, z + .18, TAGK, .15, 0) for y in F]; h.parts = [Polygon(R_)]; slut(h)
glastaarn('7, CELF, glashjørnet', ccw([(1952.6, -827.0), (1960.4, -828.9), (1962.9, -819.0), (1955.1, -817.1)]), 6.3, 4); glastaarn('7, CELF, trappetårnet', ccw([(1945.5, -888.8), (1944.5, -892.4), (1940.4, -891.4), (1941.2, -888.0)]), 6.4, 4)
# ---- Transport: a block of raw concrete with tall windows at the north-west corner
h = ny(N + '7, CELF Transport'); R_ = ccw([(1968.1, -729.9), (1969.8, -743.4), (1983.6, -741.8), (1982.0, -728.3)]); F = mure(h, R_, 0, 9.0, BET); h.lid(R_, 9.0, FELT, True); [y.box(-.05, y.L + .05, 8.9, 9.1, BETM, .06, -.1) for y in F]
for y in F:
    n_ = round(y.L / 3.4); w = y.L / n_; [y.rect(i * w - .35 if i else 0, min(y.L, i * w + .35), 0, 7.9, (.43, .425, .405), .04) for i in range(n_ + 1)]
    for i in range(n_): a, b_ = i * w + .5, (i + 1) * w - .5; y.rect(a - .1, b_ + .1, .15, 7.75, HVB, .03); [(y.rect(a + (b_ - a) * j / 2 + .04, a + (b_ - a) * (j + 1) / 2 - .04, z0, z1, GLB, .05)) for j in (0, 1) for z0, z1 in ((.25, 1.2), (1.28, 2.5), (2.58, 3.8), (4.35, 5.3), (5.38, 6.5), (6.58, 7.65))]
slut(h)
h = ny(N + '7, CELF Transport, indgangen'); y = h.face((1974.8, -716.8), (1971.6, -729.4)); glasv(y, y.L - 4.2, y.L - .2, .05, 2.4, 3, 1, HVB); y.rect(y.L - 4.3, y.L - .1, 2.5, 3.7, (.028, .030, .034), .06); y.label(y.L - 2.2, 3.22, 3.6, .7, .08, 'Transport', '#ffffff', ''); y.label(y.L - 1.0, 2.72, 1.1, .3, .08, 'CELF', '#ffffff', ''); glasv(y, y.L - 4.2, y.L - .2, 4.5, 5.9, 3, 1, HVB); y.rect(.3, y.L - 4.4, 0, 6.8, GUL, .055); [y.rect(.3, y.L - 4.4, z, z + .05, GULM, .065) for z in (1.0, 2.2, 3.4, 4.6)]; [win(y, a, a + .7, z, z + .7, 1, 1, (.06, .065, .07)) if 0 else (y.rect(a, a + .7, z, z + .7, (.06, .065, .07), .07), y.rect(a + .08, a + .62, z + .08, z + .62, GLB, .08)) for a, z in ((y.L - 5.5, 1.3), (y.L - 5.5, 4.9))]; h.parts = [Point(1976, -722).buffer(.1)]; slut(h)
# ---- lower houses behind: yellow brick and pale tile roofs to the north, dark roofs to the south and east
def lavt(n, i, e, r, c, tag, v=2.2, dor=5):                                              # long house over an OSM outline, ridge along it
    R_ = list(Polygon(G._way(i)).minimum_rotated_rectangle.exterior.coords)[:-1]; R_ = ccw(R_); k = 0 if math.dist(R_[0], R_[1]) > math.dist(R_[1], R_[2]) else 1; A_, B_, C_ = R_[k], R_[k + 1], R_[(k + 2) % 4]
    h, q, L, F = hm(n, A_, B_, math.dist(B_, C_), e, c); sadel(h, q, 0, L, 0, math.dist(B_, C_), e, r, tag, 's', c, .45)
    for j, y in enumerate((F[0], F[2])):
        m = int((y.L - .8) / 2.4)
        for g in range(m):
            x = (y.L - m * 2.4) / 2 + 2.4 * g
            if g % dor == 2: y.rect(x + .6, x + 1.55, .05, 2.1, (.045, .060, .070), .04)
            elif v: y.rect(x + .5, x + 1.9, .95, v, (.10, .075, .055), .03); y.rect(x + .6, x + 1.8, 1.03, v - .08, GLB, .05)
    slut(h); return h
for j, i in enumerate((614431561, 614431102, 614430137, 614429810, 614429104, 614430025, 614428285, 614429301)): lavt('CELF, det lave hus %d' % j, i, 2.6, 1.7, GUL, LYT, 2.05)
lavt('CELF, længen mod syd', 614427131, 2.7, 1.5, (.33, .325, .31), MBT); lavt('CELF, længen mod vejen', 614431665, 2.7, 1.5, (.33, .325, .31), MBT); lavt('CELF, længen mod øst', 614428623, 2.7, 1.5, (.33, .325, .31), MBT)
h, F = rh(N + 'CELF, værkstedet', [], 0, 1, GUL) if 0 else (None, None); R_ = ccw([tuple(p) for p in G._way(614429613)][:-1]); h = ny(N + 'CELF, værkstedet'); F = mure(h, R_, 0, 3.4, GUL); h.lid(R_, 3.42, FELT, True); [y.box(-.1, y.L + .1, 3.3, 3.5, TAGK, .2, 0) for y in F]; [wn(y, [1.8 + 3.0 * j for j in range(int((y.L - 1.6) / 3.0))], ((.95, 2.2),), 1.9, 2, 1) for y in F if y.L > 4]; slut(h)

# ================= Svoemmecenter Falster: dark slate-like cladding, two roofs like sails, a blue and a white cylinder, a concrete entrance
R_ = ccw([tuple(p) for p in G._way(218781548)][:-1]); R_ = [p for p in R_ if not any(math.dist(p, q_) < .6 for q_ in ((1826.2, -723.4), (1831.2, -724.3)))]; h = ny(N + '3, Svømmecenter Falster'); F = mure(h, R_, 0, 4.2, SKAL)
for y in F:
    [y.rect(0, y.L, z, z + .025, (.075, .080, .090), .012) for z in (.5, 1.0, 2.9, 3.4, 3.9)]; y.L > 4 and (y.rect(.3, y.L - .3, 1.45, 2.15, HVB, .03), [y.rect(x + .07, min(x + 2.2, y.L - .37), 1.53, 2.07, GLB, .05) for x in [.3 + 2.3 * i for i in range(int((y.L - .9) / 2.3) + 1)]]); y.box(-.1, y.L + .1, 2.7, 2.8, (.030, .033, .038), .55, 0) if y.L > 10 else None
h.lid(R_, 4.22, (.055, .058, .064), True); SU, SN = (.973, -.232), (.232, .973); O0 = (1828.1, -704.1); sq = lambda s, d: (O0[0] + SU[0] * s + SN[0] * d, O0[1] + SU[1] * s + SN[1] * d); DB = 25.0; fr_ = h.face(sq(-42, 0), sq(18, 0)); bg = h.face(sq(18, DB), sq(-42, DB))
PR = [(-42, 4.2), (-41.5, 5.4), (-30.7, 9.5), (-30.7, 7.0), (-23.5, 7.2), (0, 9.6), (0, 12.2), (17.4, 6.4), (18, 4.2)]; [(fr_.poly([(s0 + 42, 4.2), (s1 + 42, 4.2), (s1 + 42, max(z1, 4.21)), (s0 + 42, max(z0, 4.21))], SKAL), bg.poly([(18 - s1, 4.2), (18 - s0, 4.2), (18 - s0, max(z0, 4.21)), (18 - s1, max(z1, 4.21))], SKAL)) for (s0, z0), (s1, z1) in zip(PR, PR[1:]) if s1 - s0 > .2]
[h.slope([(*sq(s0, -.3), z0), (*sq(s1, -.3), z1), (*sq(s1, DB + .3), z1), (*sq(s0, DB + .3), z0)], (.060, .064, .072)) for (s0, z0), (s1, z1) in zip(PR, PR[1:]) if s0 != s1]
for s_, z0, z1, d_ in ((-30.7, 7.0, 9.5, 1), (0, 9.6, 12.2, -1)): y = h.face(sq(s_, 0), sq(s_, DB)) if d_ > 0 else h.face(sq(s_, DB), sq(s_, 0)); y.rect(0, y.L, z0, z1, SKAL); glasv(y, 1.0, y.L - 1.0, z0 + .35, z1 - .7, 9, 1, (.45, .47, .47))
[fr_.rect(42 - 20 + 0, 42, z, z + .03, (.075, .080, .090), .012) for z in (5.2, 6.2)]; fr_.poly([(43.4, 7.4), (47.6, 7.4), (47.6, 9.9), (43.4, 11.2)], HVB, .03); fr_.poly([(43.55, 7.55), (47.45, 7.55), (47.45, 9.75), (43.55, 11.0)], GLB, .05); [fr_.rect(43.5, 47.5, z, z + .06, HVB, .07) for z in (8.5, 9.6)]; fr_.rect(45.4, 45.48, 7.5, 10.4, HVB, .07)
h.slope([(*sq(-41, -12.0), 4.3), (*sq(8, -12.0), 4.3), (*sq(8, 0), 5.6), (*sq(-41, 0), 5.6)], (.050, .053, .060)); slut(h)
def skraa(n, c, r, z0, z1, k, vis):                                                      # a cylinder with a slanting top, highest in direction vis
    h = ny(N + n); m = 18; P = [(c[0] + r * math.cos(2 * math.pi * i / m), c[1] + r * math.sin(2 * math.pi * i / m)) for i in range(m)]; zt = lambda p: z0 + (z1 - z0) * (1 + ((p[0] - c[0]) * vis[0] + (p[1] - c[1]) * vis[1]) / r) / 2
    [h.quad([(*a, 0), (*b_, 0), (*b_, zt(b_)), (*a, zt(a))], k) for a, b_ in zip(P, P[1:] + P[:1])]; [h.slope([(*a, zt(a)), (*b_, zt(b_)), (*c, (z0 + z1) / 2), (*c, (z0 + z1) / 2)], tuple(v * .8 for v in k)) for a, b_ in zip(P, P[1:] + P[:1])]; h.parts = [Point(c).buffer(r)]; slut(h)
skraa('3, den blå cylinder', (1809.0, -717.6), 1.75, 4.0, 6.0, (.010, .085, .360), (.9, .1)); skraa('3, den hvide cylinder', (1816.6, -719.3), 1.75, 2.6, 4.9, (.56, .555, .53), (-.97, .23))
h = ny(N + '3, svømmehallens indgang'); R_ = ccw([(1826.0, -724.1), (1831.3, -725.3), (1832.9, -717.0), (1827.6, -716.0)]); F = mure(h, R_, 0, 4.5, BET); h.lid(R_, 4.45, FELT, True); [y.box(-.05, y.L + .05, 4.2, 4.55, (.25, .245, .23), .06, -.1) for y in F]; y = min(F, key=lambda y: y.n[1]); glasv(y, .4, 2.9, .1, 2.7, 1, 3, HVB); glasv(y, 2.9, y.L - .35, .1, 2.7, 2, 2, HVB); y.rect(.3, y.L - .3, 2.72, 2.95, (.45, .445, .425), .03); y.label(2.4, 3.95, 2.7, .62, .04, 'SVØM &', '#1b5fb5', ''); y.label(2.4, 3.38, 2.7, .55, .04, 'VELVÆRE', '#1b5fb5', ''); y.label(4.5, 3.6, 1.4, .18, .04, 'Svømmecenter Falster', '#2f7d5c', ''); slut(h)
h = ny(N + '3, fløjen mod øst'); y = h.face((1833.0, -720.9), (1848.2, -723.2)); y.rect(0, y.L, 0, 3.9, (.37, .36, .34), .06); y.rect(4.6, 5.1, 0, 4.4, BET, .1); glasv(y, 6.0, 14.0, .9, 2.6, 5, 2, HVB); y.box(3.6, y.L + .2, 0, 1.35, SKAL, 1.3, 0); y.box(3.5, y.L + .3, 1.35, 1.43, (.44, .45, .45), 1.35, 0); h.parts = [LineString([y.p(3.6, 0, 1.2)[:2], y.p(y.L, 0, 1.2)[:2]]).buffer(.1)]; slut(h)
HK_ = (.120, .115, .040)
[hk(N + '3, hækken ved svømmehallen %d' % i, a, b_, 1.5, z, HK_, 10900 + i) for i, (a, b_, z) in enumerate((((1783.0, -713.2), (1806.5, -718.9), .8), ((1811.5, -720.0), (1815.0, -720.8), .8), ((1818.6, -721.7), (1824.0, -723.0), .8), ((1834.0, -727.0), (1849.0, -727.4), .7), ((1832.4, -731.4), (1838.0, -733.0), .7), ((1850.5, -724.5), (1868.0, -728.6), .75), ((1781.5, -733.2), (1766.0, -730.0), 1.0)))]
def mast(n, p, z, flag=None):
    h = ny(N + n); O4.ror(h, p, .06, 0, z, HVB, 8); O4.ror(h, p, .09, z, z + .1, (.35, .34, .3), 8); g = h.face((p[0] + .07, p[1]), (p[0] + 1.3, p[1] - .5)); g2 = h.face(g.p(g.L, 0, -.01)[:2], g.p(0, 0, -.01)[:2]); flag and [(y.poly([(0, z - 1.5), (y.L, z - 1.9), (y.L, z - .9), (0, z - .15)] if y is g else [(0, z - 1.9), (y.L, z - 1.5), (y.L, z - .15), (0, z - .9)], flag, 0)) for y in (g, g2)]; h.parts = [Point(p).buffer(.1)]; slut(h)
mast('3, flagstangen 0', (1834.9, -734.4), 9.6, (.50, .56, .54)); mast('3, flagstangen 1', (1835.6, -723.9), 9.4, (.20, .30, .45)); mast('3, flagstangen 2', (1842.6, -730.7), 9.5, (.20, .30, .45)); mast('7, flagstangen 0', (1970.0, -751.0), 9.5); mast('7, flagstangen 1', (1974.0, -753.5), 9.5); mast('7, flagstangen 2', (1961.0, -776.5), 9.5)
for i, x in enumerate((1797.0, 1804.5, 1812.0, 1819.5)):                                 # bicycle stands in front of the swimming centre
    h = ny(N + '3, cykelstativet %d' % i); o = -717.6 - .24 * (x - 1797.0) - 1.9; h.block(ccw([(x, o), (x + 5, o - 1.2), (x + 5, o - 1.14), (x, o + .06)]), .5, .56, (.42, .43, .44), (.42, .43, .44)); [O4.ror(h, (x + .6 * j, o - .144 * j), .03, 0, .55, (.42, .43, .44), 6) for j in range(9)]; h.parts = [LineString([(x, o), (x + 5, o - 1.2)]).buffer(.1)]; slut(h)
for i, x in enumerate((1809.5, 1815.0, 1820.5)): h = ny(N + '3, handicapskiltet %d' % i); p = (x, -728.3 - .237 * (x - 1808)); O4.ror(h, p, .035, 0, 1.0, (.42, .43, .44), 6); [(y.rect(0, y.L, .55, 1.15, (.035, .16, .50), .05), y.label(y.L / 2, .85, .4, .45, .06, '♿', '#ffffff', '')) for y in (h.face((p[0] - .3, p[1] + .07), (p[0] + .3, p[1] - .07)), h.face((p[0] + .3, p[1] - .07), (p[0] - .3, p[1] + .07)))]; h.parts = [Point(p).buffer(.1)]; slut(h)

# ================= Nykoebing F. Tenniscenter: a black vaulted hall
R_ = [(1894.0, -701.2), (1930.9, -710.2), (1940.2, -673.6), (1903.0, -664.5)]; h = ny(N + '5, tennishallen'); A, Z = R_[0], R_[1]; L = math.dist(A, Z); q = Q(A, Z); D = 37.7; HT, M_ = 8.6, 14; kv_ = [(D / 2 * (1 - math.cos(math.pi * i / M_)), HT * math.sin(math.pi * i / M_) ** .8) for i in range(M_ + 1)]
[h.slope([(*q(0, d0), z0), (*q(L, d0), z0), (*q(L, d1), z1), (*q(0, d1), z1)], (.030, .032, .036)) for (d0, z0), (d1, z1) in zip(kv_, kv_[1:])]; [h.slope([(*q(x, d0), z0 + .03), (*q(x + .08, d0), z0 + .03), (*q(x + .08, d1), z1 + .03), (*q(x, d1), z1 + .03)], (.060, .063, .068)) for x in [2.9 * i for i in range(1, 13)] for (d0, z0), (d1, z1) in zip(kv_[:9], kv_[1:9])]
y = h.face(q(L, 0), q(L, D)); y.poly([(d, z) for d, z in kv_] if 0 else [(0, 0), (D, 0)] + [(d, z) for d, z in kv_[::-1][1:-1]], (.47, .475, .47)); y2 = h.face(q(0, D), q(0, 0)); y2.poly([(0, 0), (D, 0)] + [(D - d, z) for d, z in kv_[1:-1]], (.47, .475, .47)); y = h.face(q(0, 0), q(L, 0)); y.label(L / 2, 3.0, 13.0, .75, -.55, 'NYKØBING F. TENNISCENTER', '#c8cac8', ''); h.parts = [Polygon(R_)]; slut(h)

# ================= the student flats: low yellow houses with dark tile roofs, round small yards
KOL = (614428941, 614427839, 614431766, 614429450, 614430285, 614427091, 614429027, 614430525, 614428897, 614427078, 614429408, 614428833, 614430312, 614431720, 614429599, 614430730)
for j, i in enumerate(KOL): lavt('kollegierne, hus %d' % (j + 1), i, 2.5, 2.3, B(.500, .350, .180), (.100, .075, .058), 2.0, 3)
def kampesten(n, P, r0=.42):
    h = ny(N + n); R1 = random.Random(len(P)); [VB3.sten(h, [p], k, r0 * R1.uniform(.7, 1.3), random.choice(((.25, .235, .21), (.20, .19, .175), (.29, .26, .23)))) if 0 else BR.kugle(h, p[0], p[1], .12, r0 * R1.uniform(.7, 1.3), 300 + k, random.choice(((.25, .235, .21), (.20, .19, .175), (.29, .26, .23)))) for k, p in enumerate(P)]; h.parts = [Point(p).buffer(.3) for p in P]; slut(h)
kampesten('kampestenene ved p-pladsen', [(1778.0 + 2.05 * i + random.uniform(-.4, .4), -763.2 - .237 * 2.05 * i + random.uniform(-.25, .25)) for i in range(25)]); kampesten('den store kampesten', [(1780.5, -742.5)], .8)

def skov(n, P, s0):                                                                     # the edge of the wood towards the sports field
    for k, (a, b_) in enumerate(zip(P, P[1:])): O4.busk(N + '%s %d' % (n, k), a, b_, 3.6, random.uniform(2.4, 3.8), SKOVG[k % 5], s0 + k, 60)
skov('skovbrynet mod sportspladsen', [(1850.5 + 2.0 * math.sin(k * 1.7), -919 + 6.2 * k) for k in range(20)], 10930)
# ================= the arm itself: rows of maples (already on the map), path, bollards, lamps, signs
ASK, FLS, GRU = (.100, .099, .103), (.225, .223, .216), (.235, .215, .180)
langs('stien langs sportspladsen', 12.0, 168.0, 8.3, 10.0, (.215, .213, .206), .045); [streg(3, 4.5, t1, o) for t1, o in ((38.0, -3.35),)]; streg(3, 48.0, 142.0, -3.35)
h = ny(N + 'pullerterne'); PU = [pt(t, 7.2) for t in [108 + 3.25 * i for i in range(13)]] + [(1917.0 - 3.3 * i, -842.3 + .225 * 3.3 * i) for i in range(2, 12)]
for p in PU: [O4.ror(h, p, .11, a, b_, c, 8) for a, b_, c in ((0, .55, (.030, .032, .034)), (.55, .62, HVB), (.62, .69, (.030, .032, .034)), (.69, .76, HVB), (.76, .84, (.030, .032, .034)))]
h.parts = [Point(p).buffer(.13) for p in PU]; slut(h)
for i, (t, o) in enumerate(((32.0, -5.3), (73.0, -5.3), (122.0, -5.3), (163.0, -6.4), (172.0, 5.8))): h = ny(N + 'lampen ved CELF %d' % i); p = pt(t, o); s_ = 1 if o < 0 else -1; O4.ror(h, p, .075, 0, 5.6, (.36, .38, .39), 8); p2 = pt(t, o + .35 * s_); O4.ror(h, p2, .3, 5.55, 5.72, (.24, .26, .27), 10); O4.ror(h, p2, .2, 5.46, 5.56, (.62, .61, .55), 10); h.parts = [Point(p).buffer(.12)]; slut(h)
pylon('7, CELF-pylonen', 70.2, -7.2, 1.3, 1.75, ((0, 1.75, (.022, .024, .026)),), ((1.45, .30, 'CELF', '#ffffff'),))
h = ny(N + 'legehytten'); TRE = (.28, .175, .095); q = Q((1921.0, -943.0), (1923.2, -943.5)); [bl(h, q, x, x + .12, y_, y_ + .12, 0, 2.3, TRE) for x in (0, 2.1) for y_ in (0, 2.0)]; bl(h, q, 0, 2.2, 0, 2.1, .35, .45, TRE); [h.slope([(*q(a, -.2), 2.3), (*q(a, 2.3), 2.3), (*q(1.1, 2.3), 3.1), (*q(1.1, -.2), 3.1)][::1 if a > 1 else -1], (.20, .12, .07)) for a in (-.2, 2.4)]; h.parts = [Polygon([q(0, 0), q(2.2, 0), q(2.2, 2.1), q(0, 2.1)])]; slut(h)
def kasse_(n, p, w=2.4): h = ny(N + n); q = Q(p, (p[0] + .96 * w, p[1] - .24 * w)); [bl(h, q, 0, w, 0, 1.2, a, a + .17, (.30, .24, .175)) for a in (0, .2, .4)]; h.parts = [Polygon([q(0, 0), q(w, 0), q(w, 1.2), q(0, 1.2)])]; slut(h)
[kasse_('7, plantekassen %d' % i, p) for i, p in enumerate(((1940.0, -841.0), (1947.5, -818.5), (1933.5, -866.0), (1937.0, -866.6), (1945.0, -806.0)))]
def flise(n, A_, Z_, w, c=FLS, z=.045): l = math.dist(A_, Z_); u = ((Z_[0] - A_[0]) / l, (Z_[1] - A_[1]) / l); plade(N + n, [(A_[0] + u[1] * w / 2, A_[1] - u[0] * w / 2), (Z_[0] + u[1] * w / 2, Z_[1] - u[0] * w / 2), (Z_[0] - u[1] * w / 2, Z_[1] + u[0] * w / 2), (A_[0] - u[1] * w / 2, A_[1] + u[0] * w / 2)], z, c)
flise('7, gangstien syd', (1920.9, -879.4), (1939.2, -873.6), 2.0); flise('7, gangstien til glashjørnet', (1938.4, -820.6), (1953.6, -824.4), 1.8); flise('7, gangstien til Transport', (1957.6, -729.0), (1971.2, -726.4), 2.2); flise('7, pladsen foran indgangen', (1957.0, -788.6), (1969.0, -791.6), 9.0, (.215, .212, .205)); flise('3, pladsen foran svømmehallen', (1828.6, -736.8), (1828.9, -724.6), 5.5, (.235, .225, .212))
hk(N + '7, hækken ved indgangen', (1956.3, -776.6), (1958.6, -785.0), 1.6, 1.45, (.085, .100, .032), 10920)
flise('7, grusøen ved rundkørslen', pt(143.0, -6.6), pt(167.0, -6.6), 3.6, GRU); [STRIBER.append((3, [pt(143.0, o), pt(167.0, o)], 0)) for o in (-4.75, -8.45)]
for i in range(7): a = -3.1 + .95 * i; pl('zebraen ved rundkørslen %d' % i, rk(169.6, 172.6, a, a + .5), (.58, .58, .56), .05)
C0 = (1944.5, -770.0)                                                                    # the small roundabout with its sign
h = ny(N + 'rundkørslen'); O4.ror(h, C0, 3.9, 0, .09, (.215, .205, .195), 28); O4.ror(h, C0, 2.9, .09, .2, (.075, .120, .030), 24); h.parts = [Point(C0).buffer(2.9)]; slut(h)
h = ny(N + 'skiltet i rundkørslen'); [(y.rect(0, y.L, .55, 2.6, HVB, 0), y.rect(.12, y.L - .12, 1.3, 2.1, (.23, .52, .06), .01), y.label(y.L / 2, 2.35, .7, .2, .02, 'CELF', '#30343a', ''), y.label(y.L / 2, .95, .9, .2, .02, 'Kringelborg Alle', '#30343a', '')) for y in (h.face((C0[0] - .6, C0[1] + .1), (C0[0] + .6, C0[1] - .15)), h.face((C0[0] + .6, C0[1] - .09), (C0[0] - .6, C0[1] + .16)))]; [O4.ror(h, (C0[0] + s_ * .55, C0[1] - s_ * .12), .04, 0, 2.6, (.42, .43, .44), 6) for s_ in (-1, 1)]; h.parts = [Point(C0).buffer(.3)]; slut(h)
for i, a in enumerate((255, 345, 75, 165)): p = (C0[0] + 2.6 * math.cos(math.radians(a)), C0[1] + 2.6 * math.sin(math.radians(a))); h = ny(N + 'påbudsskiltet %d' % i); O4.ror(h, p, .035, .1, 1.0, (.42, .43, .44), 6); u = (-math.sin(math.radians(a)), math.cos(math.radians(a))); [y.poly([(.3 + .3 * math.cos(k * math.pi / 8), .95 + .3 * math.sin(k * math.pi / 8)) for k in range(16)], (.030, .15, .50), .05) for y in (h.face((p[0] - u[0] * .3, p[1] - u[1] * .3), (p[0] + u[0] * .3, p[1] + u[1] * .3)), h.face((p[0] + u[0] * .3, p[1] + u[1] * .3), (p[0] - u[0] * .3, p[1] - u[1] * .3)))]; h.parts = [Point(p).buffer(.08)]; slut(h)
for i in range(5):                                                                       # grey bicycle stands between the path and the car park
    p0, p1 = pt(146.5 + 4.2 * i, 11.2), pt(150.1 + 4.2 * i, 11.2); h = ny(N + 'cykelstativet ved CELF %d' % i); h.block(ccw([p0, p1, (p1[0] - .06, p1[1] + .02), (p0[0] - .06, p0[1] + .02)]), .95, 1.0, (.40, .41, .42), (.40, .41, .42)); [O4.ror(h, (p0[0] + (p1[0] - p0[0]) * j / 6, p0[1] + (p1[1] - p0[1]) * j / 6), .028, 0, .97, (.40, .41, .42), 6) for j in range(7)]; h.parts = [LineString([p0, p1]).buffer(.1)]; slut(h)

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = [614429434, 218781548, 614430462, 614431561, 614431102, 614430137, 614429810, 614429104, 614430025, 614428285, 614429301, 614427131, 614431665, 614428623, 614429613, *KOL]; OSM = tuple(OSM)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
_g, _b, _gr = (104, 104, 104), (146, 138, 126), (150, 142, 128)
PAVED = [(Polygon([(1877.5, -833.0), (1917.0, -842.0), (1924.2, -813.6), (1885.0, -804.2)]), _gr), (Polygon([(1785.8, -722.4), (1822.5, -731.0), (1821.0, -737.6), (1784.3, -728.6)]), _b)]
LAWNS = [_P(*rk(*a)) for a in ((6, 168, 4.2, 8.0), (6, 38, -30, -3.9), (52, 140, -18, -3.9))] + [Polygon([(1848, -790), (1905, -953), (1900, -953), (1911.5, -842.5), (1876.5, -834.5), (1884, -806)]) if 0 else Polygon([(1846.5, -895.0), (1852.5, -796.0), (1883.0, -803.5), (1876.5, -834.8), (1914.5, -843.5), (1893.0, -933.0), (1842.0, -921.0)]), Polygon([(1781.0, -745.5), (1838.0, -758.5), (1833.0, -772.0), (1776.0, -760.5)])]
TREES = {}; _arm = LineString(_W); _T = [((1852.0, -733.0), 1.0, 0), ((1858.5, -734.0), .95, 0), ((1846.0, -729.5), .7, 0)]
for k, (i_, x, y_) in enumerate(KORT):
    if _arm.distance(Point(x, y_)) < 12 and y_ > -950: TREES[i_] = 0; _T.append(((x, y_), 1.15 + .12 * (k % 3), k % 2))
for k in range(26): _T.append(((1845.0 + random.uniform(-1, 7) + (k % 2) * 4, -918 + 4.5 * k + random.uniform(-1.5, 1.5)), random.uniform(1.3, 1.9), k % 2))
NYTRAE = [(*p, s) for p, s, k in _T]; ART = [(*p, k, 0) for p, s, k in _T]; SKILTE = []; KLASSE = {131538881: 16}
CARS = []
for ln in (((1864.5, -753), (1856, -787)), ((1882, -757), (1873.5, -791)), ((1898.7, -761), (1889.6, -796))):
    l = math.dist(*ln); u = ((ln[1][0] - ln[0][0]) / l, (ln[1][1] - ln[0][1]) / l)
    for k in range(int((l - 4) / 2.6)):
        for s_ in (1, -1):
            if random.random() < .62: s = 3 + 2.6 * k; CARS.append((ln[0][0] + u[0] * s - u[1] * 5.4 * s_, ln[0][1] + u[1] * s + u[0] * 5.4 * s_, math.atan2(u[0] * s_, -u[1] * s_) + (math.pi if random.random() < .5 else 0), 40000 + len(CARS) * 977))
EGNE = unary_union([LineString([pt(u, 0), pt(v, 0)]).buffer(6.0) for u, v in zip(_S, _S[1:])] + [Polygon([(1848, -748), (1906, -762), (1896, -803), (1842, -790)])])
