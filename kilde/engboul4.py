# Engboulevarden, north and east side from Kongensgade to Nybrogade: the plane trees and the Evigheden park, 365discount, Netto, the river with the pump house, the flats at Laur Larsensgade, nos. 11, 9, 7, 5 and 1 (Genbrugsbutik).
# Seen on Street View September and October 2025. Guessed: backs, the river side of Netto, the courtyard sides of the flats, single playground frames.
import engboul3, sys, types
globals().update({k: v for k, v in vars(engboul3).items() if not k.startswith('__')})
JJ = sys.modules['jesjessen']; TV1 = sys.modules['tvaer']; NO = sys.modules['noerre']; E3 = sys.modules['engboul3']
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(107); N = 'Engboulevarden '
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kv kl _P M skab lygte'); _om(TV1, 'hm'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx silh karnap busk plader sten_ bed'); _om(sys.modules['engboul2'], 'hoejre lister'); _om(sys.modules['solvej'], '_bil')
_om(E3, 'ccw rund rundvin pylon mod kube baenk sten paddehat staak lampe lw frit konsol')
STRIBER = []; BUND[0] = (.45, .40, .33)

# ---- the park side: log benches between the plane trees, boulders, wire fence with shrubs before the supermarket, play and fitness frames
TRAE = (.34, .24, .14); PLA = [vp(s, -8.6) for s in range(33, 142, 7)]
for i, s in enumerate(range(36, 138, 14)):
    a, b_ = vp(s + .4, -9.6), vp(s + 3.6, -9.6); h = ny(N + 'træstammebænken %d' % i); d = mod(a, b_); m = (-d[1] * .2, d[0] * .2); h.block(ccw([(a[0] - m[0], a[1] - m[1]), (b_[0] - m[0], b_[1] - m[1]), (b_[0] + m[0], b_[1] + m[1]), (a[0] + m[0], a[1] + m[1])]), .08, .46, TRAE, (.42, .32, .20)); h.parts = [LineString([a, b_]).buffer(.15)]; slut(h)
[sten('parkens kampesten %d' % i, (214.5 + 5.2 * i, 285.5 - 2.3 * i + (i % 2) * .8), 1.0 + (i % 3) * .2, .6, STC, 16260 + i) for i in range(6)]
def stativ(n, p, L_, z, c, k=0):                                                          # climbing or training frame
    h = ny(N + n); a, b_ = p, (p[0] + L_, p[1] + .3 * L_); [O4.ror(h, e, .05, 0, z, c, 6) for e in (a, b_)]; y = h.face(a, b_); y2 = h.face(b_, a)
    for w in (y, y2): w.rect(0, w.L, z - .08, z, c, .03); [w.rect(0, w.L, z * (i + 1) / (k + 1) - .05, z * (i + 1) / (k + 1), c, .03) for i in range(k)]
    h.parts = [Point(a).buffer(.1), Point(b_).buffer(.1)]; slut(h)
[stativ('træningsstativet %d' % i, p, 1.9, z, c, k) for i, (p, z, c, k) in enumerate((((225.5, 291.5), 2.4, SOR, 0), ((228.4, 294.5), 1.3, SOR, 0), ((240.0, 284.6), 2.2, SOR, 5), ((230.5, 306.0), 2.5, (.45, .20, .03), 0), ((191.5, 310.0), 2.4, (.45, .20, .03), 4), ((226.5, 322.0), 2.0, (.06, .22, .33), 3)))]
h = ny(N + 'parkens oversigtskort'); a, b_ = (287.0, 249.6), (288.6, 249.0); [O4.ror(h, p, .05, 0, 2.1, SOR, 6) for p in (a, b_)]
for y in (h.face(a, b_), h.face(b_, a)): y.rect(0, y.L, .8, 2.0, (.58, .60, .55), .05); y.label(y.L / 2, 1.8, 1.3, .2, .06, 'Evigheden', '#1d1d1d', ''); y.rect(.15, y.L - .15, .9, 1.62, (.16, .30, .13), .06); y.rect(.5, 1.1, 1.05, 1.4, (.20, .34, .42), .065)
h.parts = [LineString([a, b_]).buffer(.05)]; slut(h)
h = ny(N + 'trådhegnet ved parken'); C = [(147.6, 318.4), (152.0, 328.6), (156.6, 339.2)]
for a, b_ in zip(C, C[1:]):
    for y in (h.face(a, b_), h.face(b_, a)): [y.rect(0, y.L, z, z + .02, (.20, .22, .20), .01) for z in (.1, .5, .9, 1.3, 1.68)]; [y.rect(.3 * i, .3 * i + .012, 0, 1.7, (.20, .22, .20), .01) for i in range(int(y.L / .3))]
    [O4.ror(h, (a[0] + (b_[0] - a[0]) * k / 4, a[1] + (b_[1] - a[1]) * k / 4), .035, 0, 1.75, (.20, .22, .20), 6) for k in range(5)]
h.parts = [LineString(C).buffer(.05)]; slut(h)
[busk('buskadset ved 365discount %d' % i, p, 3.0, z, c, 16270 + i) for i, (p, z, c) in enumerate((((149.5, 321.2), 2.6, (.085, .115, .035)), ((152.0, 326.6), 3.1, (.060, .090, .030)), ((154.2, 331.6), 2.7, (.16, .13, .035)), ((156.4, 336.4), 2.5, (.075, .105, .035))))]

# ---- 365discount: red brick, a ring of orange tiled roofs with four gables to the south and four to the north
M365, TOR, GR365 = B(.345, .120, .070), (.400, .135, .055), (.035, .30, .10); KOK = (.055, .058, .062)
A, Z = (121.7, 362.8), (154.9, 347.6); h, q, L, F = hm('365discount', A, Z, 21.8, 3.5, M365); h.name = '365discount'; f, r, b, l = F; w = L / 4
for i in range(4): sadel(h, q, i * w, (i + 1) * w, 0, 7.0, 3.5, 3.85, TOR, 'd', M365, .28, KOK); sadel(h, q, i * w, (i + 1) * w, 14.8, 21.8, 3.5, 3.85, TOR, 'd', M365, .28, KOK)
for x0, x1 in ((0, 7.0), (L - 7.0, L)): sadel(h, q, x0, x1, 7.0, 14.8, 3.5, 2.9, TOR, 'd', M365, .28)
h.lid([q(7, 7), q(L - 7, 7), q(L - 7, 14.8), q(7, 14.8)], 3.6, FELT, True); [h.block([q(a, 9), q(a + 2, 9), q(a + 2, 11), q(a, 11)], 3.6, 4.6, (.40, .41, .42)) for a in (12, 20)]
for y in F: y.rect(0, y.L, 0, .3, (.26, .25, .24), .03)
def s365(y, x, z, r): rund(y, x, z, r, GR365, .06); y.label(x, z, r * 1.5, r * .8, .08, '365', '#ffffff', '')
s365(f, 4.56, 4.9, 1.0); f.label(4.56, 3.3, 4.2, .6, .05, '365discount', '#ffffff', '#1c7a35')
for a, b_ in ((1.7, 3.3), (20.4, 21.9)): f.rect(a, b_, .2, 2.6, GR365, .05); f.label((a + b_) / 2, 1.7, 1.2, .6, .07, '7-21', '#ffffff', ''); f.label((a + b_) / 2, 1.05, 1.2, .25, .07, 'Åbent alle dage', '#ffffff', '')
for a, b_, t in ((13.3, 15.9, 'Lave priser hver dag'), (22.7, 24.6, 'Friske varer')): f.rect(a, b_, .5, 2.5, (.60, .62, .55), .05); f.rect(a + .1, b_ - .1, .6, 1.5, (.20, .36, .10), .06); f.label((a + b_) / 2, 2.0, b_ - a - .3, .28, .07, t, '#17602b', '')
[win(f, a, b_, .9, 2.5, 3, 1, KOK) for a, b_ in ((29.3, 31.5), (32.3, 35.2))]; [f.box(x - .18, x + .18, 0, 3.5, M365, .12, 0) for x in (w, 2 * w, 3 * w)]
IX = l.L - 7.2; I_ = [l.p(IX, 0, 0)[:2], l.p(IX, 0, 1.4)[:2], l.p(IX + 5.6, 0, 1.4)[:2], l.p(IX + 5.6, 0, 0)[:2]]; h.block(ccw(I_), 2.8, 3.5, (.34, .35, .36), FELT); h.parts.append(Polygon(I_))
for a, b_ in ((I_[0], I_[1]), (I_[1], I_[2]), (I_[2], I_[3])): y = h.face(a, b_); y.rect(0, y.L, 0, 2.8, (.20, .21, .22), 0); y.window(y.L / 2, .08, 2.75, y.L - .1, max(1, int(y.L / 1.3)), 1, (.34, .35, .36), .07, .02)
y = h.face(I_[1], I_[2]); y.label(2.8, 3.15, 3.2, .45, .05, '365discount', '#ffffff', ''); s365(l, IX + 2.8, 4.6, .85); [win(l, a, a + 1.8, .9, 2.4, 2, 1, KOK) for a in (2.0, 5.5, 9.0)]
[r.rect(a, a + 1.6, .1, 2.4, (.20, .21, .22), .05) for a in (4, 12)]; [b.rect(a, a + 2.6, .1, 2.8, (.30, .31, .32), .05) for a in (6, 18)]; slut(h, ('365discount', 'butik', 'supermarket', l.p(IX + 2.8, 0, 3.4)[:2]))
h, q, L, F = hm('365discount, varegården', (152.3, 372.8), (155.2, 371.5), 3.2, 2.9, M365) if 0 else hm('365discount, varegården', (151.3, 378.8), (159.5, 374.8), 4.3, 2.9, M365); h.name = '365discount, varegården'; sadel(h, q, 0, L, 0, 4.3, 2.9, 1.9, TOR, 's', M365, .25); F[0].rect(3, 5.6, .1, 2.5, (.30, .31, .32), .05); slut(h)
def vogne(n, A, Z, D, c=(.42, .43, .44)):                                                # trolley shelter with two rows of trolleys
    h = ny(N + n); q = Q(A, Z); L = math.dist(A, Z); R = [q(0, 0), q(L, 0), q(L, D), q(0, D)]; h.block([q(-.1, -.1), q(L + .1, -.1), q(L + .1, D + .1), q(-.1, D + .1)], 2.25, 2.35, c, (.36, .38, .38)); [O4.ror(h, p, .04, 0, 2.25, c, 6) for p in R]
    for a, b_ in ((R[1], R[2]), (R[2], R[3]), (R[3], R[0])): [y.rect(.05, y.L - .05, .3, 1.9, (.21, .25, .26), 0) for y in (h.face(a, b_), h.face(b_, a))]
    for x in (L * .28, L * .72):
        for k in range(int((D - .7) / .42)):
            d = .35 + k * .42; K = [q(x - .27, d), q(x + .27, d), q(x + .27, d + .32), q(x - .27, d + .32)]; h.block(K, .42, .95, (.30, .31, .32), (.16, .165, .17)); h.block([q(x - .27, d), q(x + .27, d), q(x + .27, d + .05), q(x - .27, d + .05)], .97, 1.03, GR365 if c[0] > .4 else (.58, .42, .02))
    h.parts = [Polygon(R)]; slut(h)
vogne('365discount, indkøbsvognene', (112.9, 358.6), (115.4, 357.6), 4.3); h = pylon('365discount, pylonen', (95.2, 353.0), (-.55, -.83), 1.5, 5.2, GR365, [(4.2, 1.3, .7, '365', '#ffffff', ''), (3.5, 1.3, .3, 'discount', '#ffffff', ''), (2.2, 1.1, .5, '7-21', '#ffffff', '')], .3); slut(h)
h, q, L, F = hm('365discount, den røde container', (147.4, 346.2), (152.6, 343.9), 2.4, 2.4, (.36, .045, .030)); fladt(h, F, 2.45, (.30, .04, .03), (.28, .04, .03)); [[y.rect(.25 * i, .25 * i + .07, .1, 2.35, (.26, .035, .025), .02) for i in range(1, int(y.L / .25))] for y in F]; slut(h)
[paddehat(10 + i, p, 3.8) for i, p in enumerate(((109.0, 349.0), (127.0, 338.6), (141.5, 330.0)))]

# ---- Netto: two long parallel halls with orange tiles, whitewashed side with pilasters, red-brown gable with the yellow sign
HVK, TGN, MGN, GULN = (.64, .63, .59), (.45, .155, .060), B(.400, .175, .110), (.78, .54, .015)
A, Z = (5.8, 421.2), (41.7, 391.6); h, q, L, F = hm('Netto', A, Z, 17.2, 3.5, HVK); h.name = 'Netto'; f, r, b, l = F
G1 = sadel(h, q, 0, L, 0, 9.6, 3.5, 4.1, TGN, 's', MGN, .3, KOK); G2 = sadel(h, q, 0, L, 9.6, 17.2, 3.5, 3.9, TGN, 's', MGN, .3, KOK); rende(f, 3.5); f.rect(0, L, 0, .35, (.24, .235, .22), .03); [y.rect(0, y.L, 0, 3.5, MGN, .02) for y in (r, l)]
[f.box(L - t - .2, L - t + .2, 0, 3.4, HVK, .14, 0) for t in (.25, 4.3, 8.3, 12.3, 16.3, 20.3, 24.3, 28.3, 32.3, 38.0, 42.6, 46.2)]; X = lambda t: L - t
for t0, t1, c, t in ((1.1, 3.7, (.50, .09, .06), ("ALLE SKAL HA'", 'RÅD TIL ØKOLOGI')), (4.9, 7.4, (.10, .27, .06), ('GRØNNE', 'PLANTER'))): f.window(X((t0 + t1) / 2), .2, 2.8, t1 - t0, 1, 1, KOK, .07, .04); f.rect(X(t1) + .12, X(t0) - .12, .32, 2.68, c, .08); [f.label(X((t0 + t1) / 2), z, 2.1, .32, .1, k, '#ffffff', '') for z, k in zip((2.1, 1.65), t)]; f.rect(X(t1) + .4, X(t0) - .4, .45, 1.25, tuple(v * .55 for v in c), .09)
doer(f, X(35.5), .1, 2.3, 1.0, (.30, .31, .31)); win(f, X(44), X(41), 1.7, 2.4, 3, 1, KOK)
def hund(h, y, x, z, s, o):                                                               # yellow plate with the black dog and its basket
    y.rect(x - .5 * s, x + .5 * s, z - .4 * s, z + .4 * s, GULN, o); K = lambda a0, a1, b0, b1: y.rect(x + a0 * s, x + a1 * s, z + b0 * s, z + b1 * s, SOR, o + .02); K(-.30, .14, -.06, .12); K(.10, .30, .04, .28); K(.28, .40, .06, .16); [K(a, a + .07, -.30, -.04) for a in (-.29, -.16, -.02, .08)]; K(-.38, -.28, .08, .24); K(.28, .44, -.14, .02)
p0, p1 = f.p(X(9.0), 0, .15)[:2], f.p(X(9.0), 0, 1.25)[:2]; hx, hy = f.n; [hund(h, y, .55, 3.0, 1.0, .05) for y in (h.face(p0, p1), h.face(p1, p0))]
r.rect(2.6, 6.6, 3.6, 4.45, GULN, .05); r.label(4.1, 4.02, 2.3, .62, .07, 'Netto', '#111111', ''); hund(h, r, 6.0, 4.02, .95, .06); r.window(4.55, .3, 2.9, 2.7, 2, 1, KOK, .07, .05); r.rect(1.2, 2.6, .5, 2.6, (.03, .12, .30), .05); r.rect(1.3, 2.5, .6, 2.5, (.60, .60, .56), .07); r.label(1.9, 1.9, 1.0, .3, .08, 'Ugens tilbud', '#b00d1e', ''); r.window(13.0, .3, 2.8, 2.4, 2, 1, KOK, .07, .05); r.label(13.0, 1.9, 1.3, .55, .1, '6-24', '#f4c414', '')
[win(l, a, a + 1.2, 1.5, 2.4, 2, 1, KOK) for a in (3, 11)]; slut(h)
h, F = rhx('Netto, den flade bagbygning', ccw([q(6.2, 17.25), q(L, 17.25), (56.2, 409.7), (43.2, 419.6), (51.5, 430.1), (23.8, 433.3)]), 0, 3.6, MGN); h.name = 'Netto, bagbygningen'; fladt(h, F, 3.65, KOK, FELT); [[y.rect(a, a + 2.4, .1, 2.6, (.30, .31, .32), .05) for a in (3, 9) if a + 3 < y.L] for y in F if y.L > 12 and y.n[1] > -.3]; [h.block([(a, c), (a + 2, c), (a + 2, c + 2), (a, c + 2)], 3.6, 4.6, (.40, .41, .42)) for a, c in ((30, 424), (38, 423))]; slut(h)
h, q, L, F = hm('Netto, indgangen', (51.8, 397.1), (54.2, 400.0), 4.4, 3.2, MGN); h.name = 'Netto, indgangen'; f, r, b, l = F; valm(h, q, 0, L, 0, 4.4, 3.2, 1.5, TGN, .35)
for y in (f, r, l): y.rect(0, y.L, 2.55, 3.15, KOK, .04); y.window(y.L / 2, .08, 2.5, y.L - .5, 3, 1, KOK, .07, .05)
f.label(2.0, 2.85, 1.7, .42, .07, 'Netto', '#f4c414', ''); l.label(2.0, 2.85, 1.7, .42, .07, 'Netto', '#f4c414', ''); slut(h, ('Netto', 'butik', 'supermarket', f.p(L / 2, 0, 2.2)[:2]))
h = ny(N + 'Netto, pylonen'); p = (75.6, 370.6); d = (-.42, -.907); m = (.907 * .9, -.42 * .9); R = [(p[0] - m[0] - d[0] * .15, p[1] - m[1] - d[1] * .15), (p[0] + m[0] - d[0] * .15, p[1] + m[1] - d[1] * .15), (p[0] + m[0] + d[0] * .15, p[1] + m[1] + d[1] * .15), (p[0] - m[0] + d[0] * .15, p[1] - m[1] + d[1] * .15)]; R = ccw(R); h.block(R, 0, 5.6, SOR)
for i in range(4):
    y = h.face(R[i], R[(i + 1) % 4])
    if y.L > 1: y.rect(.05, y.L - .05, 3.4, 5.5, GULN, .02); hund(h, y, y.L / 2, 4.85, 1.25, .03); y.label(y.L / 2, 3.8, 1.5, .5, .04, 'Netto', '#111111', ''); y.label(y.L / 2, 2.7, 1.3, .55, .04, '6-24', '#f4c414', '')
h.parts = [Polygon(R)]; slut(h)
vogne('Netto, indkøbsvognene', (60.0, 407.6), (62.4, 406.4), 4.6, (.16, .165, .17)); h = ny(N + 'Netto, cykelstativet')
for i in range(6): a = (46.0 + .62 * i, 390.0 - .5 * i) if 0 else (51.3 + .5 * i, 392.4 + .6 * i); [O4.ror(h, e, .025, 0, .75, ELL, 5) for e in (a, (a[0] + .6, a[1] - .5))]; y = h.face(a, (a[0] + .6, a[1] - .5)); y.rect(0, y.L, .7, .76, ELL, .0); y = h.face((a[0] + .6, a[1] - .5), a); y.rect(0, y.L, .7, .76, ELL, .0)
h.parts = [LineString([(51.5, 392.3), (54.0, 395.4)]).buffer(.1)]; slut(h)
for i, s in enumerate(range(292, 340, 6)): busk('det lave røde buskads %d' % i, vp(s, -6.9), 1.5, .75, ((.24, .070, .040), (.20, .10, .045), (.13, .11, .035))[i % 3], 16280 + i)
[busk('buskadset nordvest for Netto %d' % i, p, 3.6, z, c, 16290 + i) for i, (p, z, c) in enumerate((((2.0, 427.0), 3.2, (.060, .090, .030)), ((-1.0, 432.0), 2.8, (.085, .11, .035)), ((5.0, 432.5), 3.6, (.050, .080, .028)), ((11.0, 436.4), 3.0, (.10, .12, .04))))]
[paddehat(14 + i, p, 3.8) for i, p in enumerate(((66.0, 384.0), (80.0, 392.0), (70.0, 412.0)))]

# ---- Tingsted Å: fence, pump house with graffiti, the sluice frame, the gantry over the crossing
GEL = (.30, .31, .32)
for n, C in (('gelænderet ved åen, øst', [(-16.9, 447.0), (-11.6, 441.8), (-3.0, 440.2)]), ('gelænderet ved åen, nord', [(-21.0, 455.4), (-14.5, 454.0), (-6.0, 455.6)])):
    h = ny(N + n); [railing(h, a, b_, .1, 1.05, GEL, .18) for a, b_ in zip(C, C[1:])]; h.parts = [LineString(C).buffer(.05)]; slut(h)
PUR = B(.330, .115, .065); h, q, L, F = hm('pumpehuset ved Tingsted Å', (-11.3, 464.0), (-15.8, 459.9), 3.6, 2.6, PUR) if 0 else hm('pumpehuset ved Tingsted Å', (-15.8, 459.9), (-13.4, 457.2), 6.1, 2.6, PUR); f, r, b, l = F; sadel(h, q, 0, L, 0, 6.1, 2.6, 1.3, TEGL, 'd', PUR, .25)
R_ = random.Random(7)
for y in F:                                                                              # graffiti in soft blobs
    for i in range(int(y.L * 2.2)): x, z, rr = R_.uniform(.5, y.L - .5), R_.uniform(.5, 1.7), R_.uniform(.2, .42); rund(y, x, z, rr, ((.10, .28, .45), (.55, .55, .53), (.50, .10, .22), (.08, .08, .09), (.15, .38, .20), (.60, .42, .05))[R_.randrange(6)], .02 + .002 * i)
doer(f, 1.8, .05, 2.1, .9, (.16, .20, .19), .09); slut(h)
h = ny(N + 'slusens stålramme'); a, b_ = (-8.4, 441.8), (-8.9, 451.2); [O4.ror(h, p, .1, 0, 2.6, GEL, 8) for p in (a, b_)]; [y.rect(0, y.L, 2.3, 2.6, GEL, .08) for y in (h.face(a, b_), h.face(b_, a))]; h.parts = [Point(p).buffer(.1) for p in (a, b_)]; slut(h)
h = ny(N + 'portalen over fodgængerfeltet'); a, b_ = vp(405, 7.8), vp(405, -7.8); [O4.ror(h, p, .1, 0, 5.9, ELL, 8) for p in (a, b_)]
for y in (h.face(a, b_), h.face(b_, a)): y.rect(0, y.L, 5.6, 5.8, ELL, .06); c = y.L / 2; y.rect(c - .5, c + .5, 5.0, 6.0, (.03, .12, .42), .1); y.poly([(c - .36, 5.1), (c + .36, 5.1), (c, 5.85)], HVB_, .11); y.rect(c - .05, c + .05, 5.25, 5.6, SOR, .12); [y.rect(c + s * 2.6 - .5, c + s * 2.6 + .5, 5.42, 5.6, (.20, .21, .215), .1) for s in (-1, 1)]
h.parts = [Point(p).buffer(.1) for p in (a, b_)]; slut(h)
[busk('krattet ved åen %d' % i, p, 2.6, z, (.070, .100, .032), 16300 + i) for i, (p, z) in enumerate((((-8.5, 457.0), 2.2), ((-5.5, 462.5), 2.8), ((-16.6, 466.0), 2.0)))]

# ---- the flats at Laur Larsensgade: three floors over a low cellar, hipped orange tiles, white balcony fronts in recesses
MLL, TLL = B(.365, .125, .070), (.400, .140, .060); BUND[0] = (.60, .58, .53)
def etage(h, y, V, K, w=1.3):                                                            # V = window middles, K = balconies (from, to)
    y.rect(0, y.L, 0, .62, (.33, .31, .29), .03)
    for zt in (2.85, 5.5, 7.95): [win(y, x - w / 2, x + w / 2, zt - 1.2, zt, 2, 1, W) for x in V]
    [y.rect(x - .45, x + .45, .2, .5, GLASS, .05) for x in V]
    for a, b_ in K:
        for i, z in enumerate((.62, 3.25, 5.8)): y.rect(a, b_, z, z + 2.3, (.085, .060, .050), .02); c = (a + b_) / 2; y.window(c, z + .15, z + 2.2, min(b_ - a - .3, 2.6), 3, 1, W, .07, .04); y.box(a - .05, b_ + .05, z - .1, z + 1.05, (.62, .62, .60), .55, 0); y.rect(a, b_, z + .5, z + .52, (.48, .48, .47), .56)
    y.box(-.1, y.L + .1, 8.4, 8.62, (.58, .56, .50), .4, 0)
h, q, L, F = hm('Laur Larsensgade 15-19', (-40.0, 517.7), (-30.7, 481.4), 11.5, 8.6, MLL); h.name = 'Laur Larsensgade 15-19'; f, r, b, l = F; valm(h, q, 0, L, 0, 11.5, 8.6, 3.5, TLL, .45); etage(h, f, (4.3, 14.0, 23.1, 25.8, 32.6, 34.4), ((.4, 2.9), (6.4, 9.2), (9.5, 12.3), (15.4, 18.2), (18.5, 21.3), (27.0, 29.8))); etage(h, l, (2.6, 8.6), ((4.2, 7.2),)); etage(h, b, (2, 5, 11, 14, 20, 23, 29, 35), ((6.5, 9.5), (15.5, 18.5), (24.5, 27.5), (30.6, 33.6))); [doer(b, x, .2, 2.5, 1.2, (.12, .20, .16), .08, True) for x in (3.5, 12.5, 21.5)]; f.label(5.5, 3.0, .9, .25, .05, '15-19', '#222222', ''); [skorst(h, f, x, 5.7, 11.2, 12.9, MLL, .8) for x in (9.3, 25)]; slut(h)
h, q, L, F = hm('Laur Larsensgade, sydfløjen', (-29.1, 481.8), (-25.9, 469.2), 11.7, 8.6, MLL); h.name = 'Laur Larsensgade 15-19, sydfløjen'; f, r, b, l = F; valm(h, q, 0, L, 0, 11.7, 8.6, 3.5, TLL, .45); etage(h, f, (4.3, 11.4), ((.3, 2.9), (6.4, 9.4))); etage(h, r, (2.2, 9.5), ((4.4, 7.4),)); etage(h, b, (2.2, 11), ((4.4, 7.4),)); slut(h)
h, q, L, F = hm('Laur Larsensgade 12', (-41.0, 563.4), (-41.5, 539.2), 11.4, 8.6, MLL); h.name = 'Laur Larsensgade 12'; f, r, b, l = F; valm(h, q, 0, L, 0, 11.4, 8.6, 3.5, TLL, .45); etage(h, f, (1.1, 3.4, 8.5, 14.3, 16.4, 22.2), ((4.5, 7.3), (10.0, 13.2), (17.8, 20.8))); etage(h, b, (2, 8, 14, 20), ((3.5, 6.5), (16, 19))); skorst(h, f, 12, 5.7, 11.2, 12.9, MLL, .8); slut(h)
h, q, L, F = hm('Laur Larsensgade 14', (-39.8, 539.15), (-40.0, 526.1), 11.5, 8.6, MLL); h.name = 'Laur Larsensgade 14'; f, r, b, l = F; valm(h, q, 0, L, 0, 11.5, 8.6, 3.5, TLL, .45); etage(h, f, (1.7, 8.2, 11.2), ((3.5, 6.5),)); etage(h, r, (2.2, 9.4), ((4.2, 7.2),)); etage(h, b, (2, 11), ((4.5, 7.5),)); slut(h)

# ---- nos. 11, 9, 7 and 5
E_ = lw((-28.4, 602.9), (-41.0, 563.6)); RTT = (.330, .105, .055); BUND[0] = HVB_
R5 = B(.360, .115, .062); h, q, L, F = hm('5', E_(.0), E_(7.38), 12.5, 7.2, R5); f, r, b, l = F; sadel(h, q, 0, L, 0, 12.5, 7.2, 4.4, RTT, 's', R5, .25, HVB_); rende(f, 7.2); f.rect(0, L, 0, .6, (.30, .29, .28), .03); f.box(0, L, 3.85, 4.05, HVB_, .06, 0); doer(f, .85, .3, 2.9, 1.0, (.10, .16, .12), .05, True)
for x in (2.4, 4.2, 6.1): [(f.box(x - .78, x + .78, z0 - .15, z1 + .25, HVB_, .05, 0), win(f, x - .55, x + .55, z0, z1, 2, 2, W)) for z0, z1 in ((1.1, 3.0), (4.6, 6.4))]
win(f, .35, 1.35, 4.6, 6.4, 2, 2, W); [gkv(h, f, x, 7.5, 1.7, 1.4, .6, 2.2, W, RTT, 1.3, 7.7, 8.8, 2, 2, -.5) for x in (2.2, 5.3)]; skorst(h, f, 3.8, 6.2, 11.0, 12.6, R5, .8); [win(y, x - .55, x + .55, z, z + 1.7, 2, 2, W) for y in (b, l) for x in (2.2, 5.2) for z in (1.1, 4.6)]; f.label(1.7, 2.2, .25, .3, .05, '5', '#222222', ''); slut(h)
SKI = (.165, .185, .205); h, q, L, F = hm('7', E_(7.4), E_(15.2), 12.0, 7.3, SKI); f, r, b, l = F; sadel(h, q, 0, L, 0, 12.0, 7.3, 4.3, (.085, .075, .072), 's', SKI, .2, HVB_); rende(f, 7.3); f.box(0, L, 3.95, 4.15, HVB_, .07, 0); f.rect(0, L, 0, .5, (.09, .095, .10), .03)
for x in (1.0, 2.75, 4.5, 6.6): [(f.box(x - .68, x + .68, z0 - .12, z1 + .2, HVB_, .05, 0), win(f, x - .48, x + .48, z0, z1, 2, 2, W)) for z0, z1 in ((.9, 3.05), (4.5, 6.5)) if not (x > 6 and z0 < 2)]
doer(f, 6.8, .25, 2.9, 1.05, W, .05, True); [gkv(h, f, x, 7.6, 1.7, 1.4, .6, 2.2, W, (.085, .075, .072), 1.3, 7.8, 8.9, 2, 2, -.5) for x in (2.2, 5.6)]; f.label(5.95, 2.2, .25, .3, .05, '7', '#f2f2ee', ''); slut(h)
ORP_ = (.48, .235, .100); h, q, L, F = hm('9', E_(15.22), E_(27.6), 10.5, 6.9, ORP_); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.5, 6.9, 4.0, (.135, .130, .125), 's', ORP_, .2, HVB_); rende(f, 6.9); f.rect(0, L, 0, .55, (.24, .19, .15), .03); [f.rect(a, b_, z0, z1, (.40, .21, .10), .012) for a, b_, z0, z1 in ((3, 4.6, 3.2, 3.9), (7, 9.5, .55, .9), (9.8, 11.5, 3.0, 3.6), (1.0, 2.4, 6.1, 6.6))]; BUND[0] = (.38, .19, .085)
[win(f, x - .55, x + .55, 4.3, 5.95, 2, 2, W) for x in (1.3, 3.7, 6.0, 8.4, 10.8)]; doer(f, 1.1, .15, 2.6, 1.5, (.07, .055, .05), .05); [win(f, a, b_, .85, 2.5, 2, 2, W) for a, b_ in ((4.5, 6.0), (8.5, 10.1))]; win(f, 2.5, 3.5, .85, 2.5, 2, 2, W); [gkv(h, f, x, 7.2, 1.7, 1.4, .75, 2.2, W, (.135, .130, .125), 1.2, 7.4, 8.5, 2, 2, -.5) for x in (2.4, 6.2, 10.0)]; O4.ror(h, q(6.3, 5.2), .025, 10.8, 13.0, ELL, 5); f.label(2.15, 2.1, .25, .3, .05, '9', '#222222', ''); skorst(h, f, 8.0, 5.3, 10.5, 12.1, R5, .8); slut(h)
HV11, GRV = (.66, .655, .63), (.38, .37, .35); BUND[0] = HV11; h, q, L, F = hm('11', E_(27.62), E_(39.4), 10.0, 12.7, HV11); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.0, 12.7, 3.3, RTT, 's', GRV, .25, HVB_); [y.rect(0, y.L, 0, 12.7, GRV, .012) for y in (r, l, b)]; f.box(0, L, 12.4, 12.7, HV11, .35, 0); f.rect(0, L, 0, .8, (.33, .33, .32), .03); [f.box(0, L, z, z + .15, HV11, .07, 0) for z in (3.85, 7.85)]
[win(f, 8.4, 9.9, z0, z1, 2, 3, W) for z0, z1 in ((1.2, 3.3), (5.1, 7.2), (8.7, 11.0))]; [win(f, 1.4, 2.1, z0, z1, 1, 2, W) for z0, z1 in ((3.0, 3.7), (5.1, 7.0), (8.7, 10.8))]; win(f, 4.4, 6.1, 1.2, 3.3, 3, 2, W); doer(f, 1.8, .2, 2.7, 1.15, (.11, .07, .05), .05, True); [win(f, 10.6, 11.3, z0, z1, 1, 2, W) for z0, z1 in ((5.1, 7.0), (8.7, 10.8))]
BA = [(4.55 + 1.6 * math.cos(math.pi * (1 - i / 8)), 1.05 * math.sin(math.pi * i / 8)) for i in range(9)]; G4 = [h.face(f.p(a[0], 0, a[1])[:2], f.p(c[0], 0, c[1])[:2]) for a, c in zip(BA, BA[1:])]
for i, y in enumerate(G4): y.rect(0, y.L, 4.0, 11.3, HV11, 0); [y.box(-.01, y.L + .01, z, z + .14, HV11, .06, 0) for z in (4.0, 7.85, 11.18)]; [y.window(y.L / 2, z0, z1, y.L - .07, 1, 2, W, .06, .03) for z0, z1 in ((5.0, 7.1), (8.7, 10.8)) if 0 < i < 7]
BP = [f.p(x, 0, o)[:2] for x, o in BA]; h.lid(BP[::-1] if Polygon(BP[::-1]).exterior.is_ccw else BP, 11.3, (.42, .42, .41)); cc = f.p(4.55, 0, .1); konsol(h, BP, cc, 4.0, .5, HV11); [railing(h, a, c, 11.3, 12.25, SOR, .14) for a, c in zip(BP, BP[1:])]
gkv(h, f, 4.55, 11.4, 3.2, 2.6, 1.5, 3.4, HV11, RTT, 1.7, 11.5, 13.6, 2, 2, .05, W); [gkv(h, f, 9.2, 12.8, 1.5, 1.3, .6, 2.1, W, RTT, 1.1, 13.0, 13.95, 2, 1, -.5)]; skorst(h, f, 7.3, 5.0, 15.6, 17.3, R5, .9); [win(b, x - .6, x + .6, z, z + 1.7, 2, 2, W) for x in (2, 5.8, 9.6) for z in (1.2, 5.1, 8.7)]; f.label(2.75, 2.1, .4, .3, .05, '11', '#222222', ''); slut(h)

# ---- no. 1: Genbrugsbutik, red brick with two gables, grey slates, a dark red glazed link to no. 5
SKF, R1 = (.170, .175, .185), B(.350, .110, .060); BUND[0] = HVB_; A, Z = (-21.6, 622.1), (-27.1, 606.7)
h, q, L, F = hm('1', A, Z, 8.5, 3.5, R1); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.5, 3.5, 4.6, SKF, 's', R1, .25, HVB_); rende(f, 3.5); [y.rect(0, y.L, 0, .5, (.30, .29, .28), .03) for y in F]
for x0, x1 in ((1.75, 5.55), (9.45, 13.25)): K_ = frontgavl(h, q, x0, x1, -.1, 4.6, 6.6, 2.6, R1, SKF, HVB_); g = K_[0]; c = g.L / 2; rundvin(g, c, 7.75, .34); [win(g, c + s * .62 - .5, c + s * .62 + .5, 4.6, 6.2, 2, 2, W, HVB_) for s in (-1, 1)]; g.rect(0, g.L, 0, .5, (.30, .29, .28), .03)
for a, b_ in ((1.6, 4.5), (8.3, 11.0), (11.6, 14.3)): f.window((a + b_) / 2, .6, 2.8, b_ - a, 2, 1, W, .09, .16); f.rect(a + .15, b_ - .15, .7, 1.15, ((.30, .16, .10), (.12, .22, .30), (.36, .30, .16))[int(a) % 3], .21)
doer(f, 6.6, .1, 2.6, .95, (.15, .20, .17), .05, True); f.rect(1.6, 4.5, 3.02, 3.5, HVB_, .17); f.label(3.05, 3.26, 2.6, .38, .19, 'Genbrugsbutik', '#1e1e1e', ''); [f.rect(a, b_, 3.02, 3.5, HVB_, .17) for a, b_ in ((8.3, 11.0), (11.6, 14.3))]
[win(l, x - .5, x + .5, 4.0, 5.4, 2, 2, W) for x in (3.1, 5.4)]; l.window(5.2, .6, 2.8, 2.6, 2, 1, W, .09, .05); doer(l, 2.3, .1, 2.6, .95, (.15, .20, .17), .05, True); [win(b, x - .6, x + .6, 1.0, 2.5, 2, 2, W) for x in (2.5, 6, 10, 14)]; [skorst(h, f, x, 4.3, 7.4, 9.4, R1, .75) for x in (7.5, 15.2)]; slut(h, ('Genbrugsbutik', 'butik', 'charity', f.p(6.6, 0, 1.8)[:2]))
MRG = (.165, .030, .028); h, q, L, F = hm('3, glasgangen', (-27.15, 606.5), (-28.35, 603.1), 7.0, 3.4, MRG); f, r, b, l = F; fladt(h, F, 3.45, MRG, FELT); f.window(L / 2, .15, 2.9, L - .3, 3, 2, MRG, .09, .04); slut(h)

# ---- lamps, cabinet, cars, areas
[lampe(20 + i, s, -8.2) for i, s in enumerate((60, 98, 136, 176, 214, 255, 293, 331))]; [staak(30 + i, p, d) for i, (p, d) in enumerate((((-36.2, 500.0), (-.97, -.25)), ((-41.3, 534.0), (-1, 0)), ((-37.9, 578.0), (-.95, .31))))]; skab('elskabet ved 365discount', (138.8, 318.6, .9, 1.2))
CARS = []; EGNE = Polygon([(-45, 520), (-22, 470), (-18, 470), (-28, 525), (-28, 600), (-40, 600)])
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (102717709, 615804577, 338938618, 615806917, 492843350, 492843349, 492843347, 492843348)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
PAVED = [(Polygon([(154.4, 346.9), (150.6, 338.6), (118.4, 352.8), (112.0, 356.6), (114.6, 362.8), (120.9, 362.4)]), (128, 124, 116)), (Polygon([(41.9, 391.8), (47.0, 388.2), (60.6, 403.2), (56.4, 409.6), (48.6, 399.8)]), (128, 124, 116)), (Polygon([vp(s, -6.2) for s in range(508, 582, 6)] + [vp(s, -10.5) for s in range(580, 507, -6)]), (150, 146, 136)), (Polygon([vp(s, -6.2) for s in range(262, 288, 4)] + [(47.0, 388.0), (71.7, 370.8), (76.5, 367.5)]), (104, 103, 101))]
LAWNS = [Polygon([vp(s, -6.2) for s in range(286, 346, 6)] + [vp(s, -8.0) for s in range(340, 285, -6)])]
TREES = {}; NYTRAE = [(x, y, .62) for x, y in PLA] + [(1.0, 430.0, .8), (9.5, 434.6, .8), (-10.5, 466.0, .7)]; ART = []; SKILTE = []; KLASSE = {}
frit(Polygon([vp(s, -5.4) for s in range(24, int(VS[-1]), 3)] + [vp(s, -7.0) for s in range(int(VS[-1]), 23, -3)]).buffer(0), HOUSES)
