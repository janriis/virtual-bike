# Engboulevarden, north side from Brovejen to the pond: McDonald's with its drive-through, the white villa on the corner of Skovboulevarden behind its low brick wall, the brick office (Skovboulevarden 1), the new flats nos. 51 and 59 with their sheds, the traffic islands.
# Seen on Street View October 2025 (the back of McDonald's: September 2025). Guessed: the far ends and the courtyard sides of the flats, backs of the villa and the office.
import engboul, sys, types
globals().update({k: v for k, v in vars(engboul).items() if not k.startswith('__')})
JJ = sys.modules['jesjessen']; TV1 = sys.modules['tvaer']; NO = sys.modules['noerre']
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(105); N = 'Engboulevarden '
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kv kl _P M skab lygte'); _om(TV1, 'hm'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx silh karnap busk plader sten_ bed'); _om(sys.modules['solvej'], '_bil')
NORD = [(588, 27), (519.5, 66.2), (484.8, 86.3), (448.7, 109), (422.2, 128.5), (413.7, 131.9)]; np_, SN = spor(NORD)
STRIBER = []

# ---- McDonald's: dark walls with white panels, a deep green metal roof with brown slats and the yellow M
SRT, HVP, GRM, BRL = (.060, .062, .066), (.62, .62, .60), (.075, .135, .095), (.170, .095, .050); BUND[0] = (.3, .3, .3)
A, Z = (557.6, 57.5), (573.4, 48.0); h = ny(N + "McDonald's"); q = Q(A, Z); L = math.dist(A, Z); D = 23.2; F = mur(h, q, .5, L - .5, .5, D - .5, 0, 3.1, SRT); f, r, b, l = F
I0, I1 = .0, 1.9
for z, i0, z2, i1, c in ((3.1, I0, 4.95, I1, GRM),):
    O_ = [q(i0, i0), q(L - i0, i0), q(L - i0, D - i0), q(i0, D - i0)]; I_ = [q(i1, i1), q(L - i1, i1), q(L - i1, D - i1), q(i1, D - i1)]
    for i in range(4): h.slope([(*O_[i], z), (*O_[(i + 1) % 4], z), (*I_[(i + 1) % 4], z2), (*I_[i], z2)], c)
    h.lid(I_, z2 - .02, FELT, True); h.quad([(*p, z) for p in O_[::-1]], (.45, .45, .43))
    for i in range(4):                                                                   # standing seams
        y = h.face(O_[i], O_[(i + 1) % 4]); y.box(-.02, y.L + .02, z - .14, z + .06, (.050, .095, .068), .05, -.05); k = int(y.L / .55)
        for j in range(1, k): x = y.L * j / k; t_ = min(1, min(x, y.L - x) / i1); p0, p1 = y.p(x, z + .03, 0), y.p(x, z + (z2 - z) * t_ + .03, -i1 * t_); w0, w1 = y.p(x + .05, z + .09, 0), y.p(x + .05, z + (z2 - z) * t_ + .09, -i1 * t_); h.quad([p0, w0, w1, p1], (.055, .105, .075)); h.quad([p1, w1, w0, p0], (.055, .105, .075))
for y, a, b_ in ((h.face(A, Z), 4.2, 14.7), (h.face(q(0, D), q(0, 0)), 6.5, 17.0), (h.face(q(L, 0), q(L, D)), 6.5, 17.0)):
    k = (4.95 - 3.1) / 1.9; n_ = int((b_ - a) / .2)
    for j in range(n_): x = a + (b_ - a) * j / n_; w = .13; Q_ = [y.p(x, 3.2, .06), y.p(x + w, 3.2, .06), y.p(x + w, 5.2, -1.25), y.p(x, 5.2, -1.25)]; h.quad(Q_, BRL)
    Q_ = [y.p(a, 3.2, .0), y.p(b_, 3.2, .0), y.p(b_, 5.2, -1.33), y.p(a, 5.2, -1.33)]; h.quad(Q_, (.07, .04, .022)); m = (a + b_) / 2; y.label(m + .7, 3.95, 5.6, .8, -.1, "McDonald's", '#f4f4f0', '')
    for s_ in (-1, 1):                                                                    # the M: two arches
        for i in range(8):
            t0, t1 = math.pi * i / 8, math.pi * (i + 1) / 8; c = m - 3.3 + s_ * .34; P = lambda t, r_: (c + .34 * r_ * math.cos(t), 3.55 + 1.0 * r_ * math.sin(t)); y.poly([P(t0, 1.2), P(t1, 1.2), P(t1, .72), P(t0, .72)], (.72, .44, .01), .02)
for y, X in ((f, ((1.0, 4.4), (9.2, 12.4), (13.0, 16.6))), (l, ((1.0, 4.4), (5.2, 8.6), (9.4, 12.8), (15.0, 18.4))), (r, ((2.2, 4.6),))):
    for a, b_ in X: y.window((a + b_) / 2, .55, 2.65, b_ - a, 3, 1, (.04, .042, .045), .06, .05); y.rect(a + .1, b_ - .1, .62, .95, (.48, .30, .03), .09)
for y, X in ((f, ((.1, .8), (16.9, 17.4))), (l, ((13.3, 14.6), (19.0, 21.8))), (r, ((6.0, 9.5), (13.0, 16.5))), (b, ((2.0, 6.0), (9.0, 14.0)))):
    for a, b_ in X: y.rect(a, b_, .2, 2.95, HVP, .04)
P_ = [f.p(4.9, 0, 0)[:2], f.p(4.9, 0, 1.3)[:2], f.p(7.5, 0, 1.3)[:2], f.p(7.5, 0, 0)[:2]]; h.block(P_, 3.05, 3.3, SRT, FELT); g = h.face(P_[1], P_[2]); [h.block([g.p(x, 0, 0)[:2], g.p(x + .15, 0, 0)[:2], g.p(x + .15, 0, -.15)[:2], g.p(x, 0, -.15)[:2]], 0, 3.05, SRT) for x in (.02, 2.43)]; f.window(6.2, .1, 2.6, 2.2, 2, 1, (.04, .042, .045), .07, .05)
r.rect(10.2, 12.4, .9, 2.6, (.64, .64, .62), .06); r.label(11.3, 2.2, 1.9, .3, .07, 'Baristakaffe', '#3a2a1e', ''); r.window(18.5, 1.0, 2.3, 1.6, 2, 1, (.04, .042, .045), .06, .05); h.parts = [Polygon([q(.5, .5), q(L - .5, .5), q(L - .5, D - .5), q(.5, D - .5)])]; slut(h, ("McDonald's", 'mad', 'fast_food', f.p(6.2, 0, 2.0)[:2]))
h = ny(N + "McDonald's, flagstangen"); p = (556.2, 52.6); O4.ror(h, p, .07, 0, 8.5, W, 8); [y.rect(.08, 1.6, 6.9, 8.2, (.045, .13, .070), .0) or y.label(.84, 7.55, .9, .9, .02, 'M', '#f6c21c', '') for y in (h.face(p, (p[0] + 1.5, p[1] - .9)),)]; y = h.face((p[0] + 1.5, p[1] - .9), p); y.rect(.14, 1.66, 6.9, 8.2, (.045, .13, .070), 0); h.parts = [Point(p).buffer(.1)]; slut(h)
h = ny(N + "McDonald's, højdebommen"); a, b_ = (553.0, 67.0), (556.4, 65.1); [O4.ror(h, p, .06, 0, 3.0, GRM, 6) for p in (a, b_)]; y = h.face(a, b_); y.box(0, y.L, 2.55, 2.85, GRM, .06, -.06); h.face(b_, a).rect(0, y.L, 2.55, 2.85, GRM, .06); y.label(y.L / 2, 2.7, 1.6, .22, .07, 'Maks. 2,6 m', '#f2f2ee', ''); h.parts = [Point(a).buffer(.08), Point(b_).buffer(.08)]; slut(h)
for i, (a, b_) in enumerate((((582.0, 37.6), (573.0, 42.7)), ((570.8, 44.0), (559.6, 50.4)), ((556.4, 52.2), (547.4, 57.3)))): hk(N + "McDonald's, bøgehækken %d" % i, a, b_, .9, 1.15, (.088, .078, .026), 16100 + i)
h = ny(N + "McDonald's, menutavlerne")
for a, b_ in (((574.3, 74.3), (572.6, 75.3)), ((571.6, 75.9), (570.0, 76.8))):
    a, b_ = (a[0] + 2.4, a[1] + 4.0), (b_[0] + 2.4, b_[1] + 4.0); [O4.ror(h, p, .05, 0, 2.0, SRT, 6) for p in (a, b_)]
    for y in (h.face(a, b_), h.face(b_, a)): y.rect(-.05, y.L + .05, .7, 2.1, SRT, .06); y.rect(.1, y.L - .1, .85, 1.95, (.42, .28, .12), .07)
    h.parts.append(LineString([a, b_]).buffer(.08))
slut(h)

# ---- Skovboulevarden 2, the white villa: cornice, black glazed tiles, a curved balcony at the back corner
HVV, SRO = (.610, .615, .600), (.040, .042, .048); BUND[0] = (.66, .66, .645)
h, q, L, F = hm('hjørnevillaen Skovboulevarden 2', (542.1, 82.9), (529.2, 69.9), 9.8, 8.6, HVV) if 0 else hm('hjørnevillaen Skovboulevarden 2', (529.4, 70.0), (538.2, 64.8), 17.2, 8.6, HVV); f, r, b, l = F
valm(h, q, 0, L, 0, 17.2, 8.65, 2.6, SRO, .55); [y.box(-.45, y.L + .45, 8.35, 8.68, HVV, .5, 0) for y in F]; [(y.rect(0, y.L, 0, 1.2, (.40, .405, .395), .03), y.box(-.03, y.L + .03, 1.18, 1.34, HVV, .08, 0), y.box(-.03, y.L + .03, 4.95, 5.1, HVV, .07, 0)) for y in F]
ETV = ((2.3, 4.3), (5.9, 7.9))
for y, X in ((l, (2.05, 6.65, 14.0)), (r, (2.4, 6.4, 10.4, 14.4)), (f, (2.3, 7.9)), (b, (2.3, 7.9))): [win(y, x - .85, x + .85, z0, z1, 3, 2, (.10, .105, .11)) for x in X for z0, z1 in ETV if x < y.L - 1]; [y.rect(x - .5, x + .5, .4, .95, GLASS, .05) for x in X if x < y.L - 1]
for z0, z1 in ((2.6, 3.9), (4.5, 5.9), (6.5, 7.9)): win(f, 4.75, 5.45, z0, z1, 1, 3, (.10, .105, .11))
bue(l, 10.6, .1, 3.3, 1.7, (.68, .68, .66), .8, .06); bue(l, 10.6, .1, 3.0, 1.2, (.045, .05, .055), .58, .09); win(l, 10.05, 11.15, 4.4, 5.1, 2, 1, (.10, .105, .11)); win(l, 10.05, 11.15, 6.6, 7.9, 2, 2, (.10, .105, .11)); l.label(12.3, 1.9, .7, .45, .05, 'Advokat', '#2a2a2a', '#d8d8d2'); skorst(h, f, 5.2, 8.0, 10.5, 12.0, HVV, .8)
K_ = [q(-.2 - 1.9 * math.sin(math.pi * i / 8), 16.2 - 3.2 + 3.2 * math.cos(math.pi * i / 8) * .9) for i in range(9)] if 0 else []; slut(h)
TM = B(.285, .092, .058); mu('den lave teglmur om villaen', [(531.9, 84.3), (525.4, 72.2), (526.0, 69.6), (540.9, 60.9), (547.9, 57.0)], 1.15, TM, None, .28); h = ny(N + 'teglafdækningen på muren'); C_ = [(531.9, 84.3), (525.4, 72.2), (526.0, 69.6), (540.9, 60.9), (547.9, 57.0)]
for a, b_ in zip(C_, C_[1:]): y = h.face(a, b_); [h.slope([y.p(-.1, 1.13, s_ * .26), y.p(y.L + .1, 1.13, s_ * .26), y.p(y.L + .1, 1.3, 0), y.p(-.1, 1.3, 0)], ORD) for s_ in (1, -1)]
h.parts = [LineString(C_).buffer(.1)]; slut(h); skab('skabet ved villaens mur', (534.0, 64.1, .9, 1.25))
h = ny(N + "det røde banner på muren"); y = h.face((541.3, 60.65), (544.4, 58.95)); y.rect(0, y.L, .15, 1.05, (.47, .035, .030), .2); y.label(y.L / 2, .6, 2.6, .4, .21, "McDonald's", '#f6c21c', ''); h.parts = [LineString([(541.3, 60.7), (544.4, 59.0)]).buffer(.05)]; slut(h)

# ---- the brick office: three floors, steep red roof with dormers, a sandstone tower bay in the middle
KON, SAND = B(.380, .125, .070), (.520, .475, .375); BUND[0] = SAND
h, q, L, F = hm('kontorhuset, Skovboulevarden 1', (504.3, 107.2), (529.6, 105.4), 13.3, 10.4, KON); f, r, b, l = F; mansard(h, q, 0, L, 0, 13.3, 10.4, 1.7, 2.9, 1.7, TRR); rende(f, 10.45); ETK = ((3.7, 5.7), (7.0, 9.0))
for y in F: y.rect(0, y.L, 0, 2.4, SAND, .03); y.box(-.05, y.L + .05, 2.4, 2.6, SAND, .1, 0); y.box(-.05, y.L + .05, 10.05, 10.42, SAND, .3, 0)
T0, T1 = 9.6, 15.8; G4 = mur(h, q, T0, T1, -.7, 4.0, 0, 13.4, SAND); h.parts.pop(); g = G4[0]; h.parts.append(Polygon([q(T0, -.7), q(T1, -.7), q(T1, .2), q(T0, .2)])); valm(h, q, T0, T1, -.7, 4.0, 13.4, 1.3, (.19, .24, .215), .3); [y.box(-.3, y.L + .3, 13.15, 13.45, SAND, .3, 0) for y in G4]; [g.box(x, x + .4, 2.6, 13.1, (.56, .515, .41), .09, 0) for x in (0, 1.95, 3.85, g.L - .4)]
[win(g, a, a + 1.1, z0, z1, 2, 2, W) for a in (.65, 2.55, 4.45) for z0, z1 in (*ETK, (10.5, 12.2))]; bue(g, 3.1, .1, 3.3, 2.0, (.44, .40, .31), .8, .1); doer(g, 3.1, .15, 2.9, 1.5, (.12, .07, .04), .13, True)
for x in (1.5, 3.3, 6.0, 7.8, 17.5, 19.3, 22.0, 23.8): [win(f, x - .6, x + .6, z0, z1, 2, 2, W) for z0, z1 in ETK]; f.window(x, .7, 2.05, 1.15, 2, 1, W, .07, .06)
for y, X in ((l, (2, 5, 8, 11)), (r, (2, 5, 8, 11)), (b, (2, 4.6, 7.2, 9.8, 15.5, 18.1, 20.7, 23.3))): [win(y, x - .6, x + .6, z0, z1, 2, 2, W) for x in X for z0, z1 in ETK]; [y.window(x, .7, 2.05, 1.15, 2, 1, W, .07, .06) for x in X]
for y, X in ((f, (2.4, 6.9, 18.4, 22.9)), (b, (3.3, 8.5, 16.8, 22.0)), (l, (4, 9.3)), (r, (4, 9.3))): [gkv(h, y, x, 10.5, 1.9, 1.5, .7, 1.9, W, TRR, 1.45, 10.7, 11.9, 2, 2, -.45, W) for x in X]
[skorst(h, f, x, 6.5, 14.0, 16.3, KON, .9) for x in (4.5, 20.8)]; slut(h)
STM = (.34, .325, .30); HK = [(501.5, 89.6), (506.3, 86.4), (516.9, 80.4), (521.6, 79.8), (526.0, 85.6), (531.6, 93.4)]; HKA = [(501.5, 89.6), (504.2, 87.7), (508.9, 84.9), (516.9, 80.4), (521.6, 79.8), (526.0, 85.6), (531.6, 93.4)]
for i, (a, b_) in enumerate(zip(HKA, HKA[1:])):
    if i == 1: continue
    hk(N + 'hækken om kontorhuset %d' % i, a, b_, .9, 1.3, HAG, 16110 + i)
    d = math.dist(a, b_); u = ((b_[1] - a[1]) / d * .62, -(b_[0] - a[0]) / d * .62); mu('stenkanten om kontorhuset %d' % i, [(a[0] + u[0], a[1] + u[1]), (b_[0] + u[0], b_[1] + u[1])], .42, STM, None, .3)
h = ny(N + 'kontorhusets flagstang'); O4.ror(h, (513.2, 97.0), .07, 0, 9.5, W, 8); h.parts = [Point(513.2, 97.0).buffer(.1)]; slut(h)

# ---- nos. 51 and 59: new two-storey flats of grey-brown brick with a low tiled roof, a tower at the far end
NYT, NYS, ALU = B(.400, .320, .245), (.33, .31, .28), (.070, .075, .080); BUND[0] = NYS
def raekke(n, A, Z, D, nr):                                                               # A = south-west corner, Z = north-west corner seen from the west: the west side is the front
    h, q, L, F = hm(n, A, Z, D, 6.8, NYT); f, r, b, l = F; T = 11.5; sadel(h, q, T if nr == 0 else 0, L, 0, D, 6.8, 1.3, TRR, 's', NYT, .25) if 0 else None
    return h, q, L, F
for n, S0, S1, N1, nr in (('51', (441.0, 129.1), (450.8, 125.1), (468.6, 197.2), '51'), ('59', (479.0, 105.8), (488.5, 101.9), (506.7, 173.7), '59')):
    h, q, L, F = hm(n + ', de nye boliger', N1, S0, math.dist(S0, S1), 6.8, NYT); f, r, b, l = F; D = math.dist(S0, S1); TT = 11.0; sadel(h, q, TT - .1, L, 0, D, 6.8, 1.9, TRR, 's', NYT, .3); [y.rect(0, y.L, 0, .35, (.20, .195, .185), .02) for y in F]; [y.box(0, y.L, 6.68, 6.85, ALU, .3, .1) for y in (f, b)]
    T4 = mur(h, q, 0, TT, 0, D, 6.7, 12.2, NYT); h.parts = h.parts[:1]; valm(h, q, 0, TT, 0, D, 12.2, 1.7, TRR, .3)
    K = int((L - TT - 1.0) / 5.55)
    for y, rev in ((f, 0), (b, 1)):
        for i in range(K):
            x = (TT + .8 + 5.55 * i) if not rev else (.9 + 5.55 * i); sp_ = i % 2
            for z0, z1 in ((.9, 2.85), (3.85, 5.6)): y.window(x + 1.25 + (1.7 if sp_ else 0), z0, z1, 2.4, 3, 1, ALU, .07, .05); y.window(x + (.75 if sp_ else 3.9), z0 + (0 if z0 > 2 else -.75), z1, .95, 1, 1, ALU, .07, .05)
            if not sp_: y.box(x + 2.75, x + 5.1, 3.55, 3.72, (.42, .42, .40), 1.25, 0); [railing(h, a, c, 3.72, 4.75, (.10, .105, .11), .13) for a, c in ((y.p(x + 2.75, 0, 1.2)[:2], y.p(x + 5.1, 0, 1.2)[:2]), (y.p(x + 2.75, 0, 0)[:2], y.p(x + 2.75, 0, 1.2)[:2]), (y.p(x + 5.1, 0, 1.2)[:2], y.p(x + 5.1, 0, 0)[:2]))]
    for y in T4: [y.window(x, z0, z1, 1.7, 2, 1, ALU, .07, .05) for x in ((2.6, y.L - 2.6)) for z0, z1 in ((7.2, 9.0), (9.8, 11.4))]
    for z0, z1 in ((.9, 2.85), (3.85, 5.6)): [l.window(x, z0, z1, 1.7, 2, 1, ALU, .07, .05) for x in (2.6, D - 2.6)]; r.window(2.4, z0, z1, 1.0, 1, 1, ALU, .07, .05); r.window(D - 3.2, z0, z1, 2.4, 3, 1, ALU, .07, .05); [f.window(x, z0, z1, 1.7, 2, 1, ALU, .07, .05) for x in (2.6, 8.0)]; [b.window(b.L - x, z0, z1, 1.7, 2, 1, ALU, .07, .05) for x in (2.6, 8.0)]
    f.label(L - 1.5, 3.3, 1.7, 1.5, .06, nr, '#23262a', ''); [lys(h, f, TT + 4 + 11 * i, 6.8, 1.9, D / 2, .5) for i in range(5)]; slut(h)
SKB = (.085, .100, .115)
for i, (R, z) in enumerate((([(468.6, 120.3), (467.3, 117.1), (477.4, 113.1), (478.7, 116.3)], 3.1), ([(466.1, 117.7), (472.6, 134.0), (470.3, 134.9), (463.8, 118.6)], 2.6), ([(473.2, 135.7), (479.3, 150.5), (477.0, 151.4), (470.9, 136.6)], 2.6), ([(479.8, 152.1), (485.9, 166.9), (483.6, 167.8), (477.6, 153.0)], 2.6), ([(486.6, 168.6), (493.8, 186.2), (491.5, 187.1), (484.3, 169.5)], 2.6), ([(494.3, 187.6), (497.4, 195.3), (495.2, 196.2), (492.0, 188.5)], 2.6))):
    R = R if Polygon(R).exterior.is_ccw else R[::-1]; h, F = rhx(N + 'boligernes skur %d' % i, R, 0, z, SKB); fladt(h, F, z + .05, (.06, .065, .07), (.11, .125, .09)); [[y.rect(.16 * j, .16 * j + .02, .05, z - .1, tuple(.5 * v for v in SKB), .012) for j in range(1, int(y.L / .16))] for y in F]; [y.rect(a, a + .95, .05, 2.1, tuple(1.5 * v for v in SKB), .03) for y in F if y.L > 6 for a in [1.0 + 2.7 * j for j in range(int((y.L - 1.5) / 2.7))]]; slut(h)
def lister(n, C, z, c):                                                                   # horizontal slats between posts
    h = ny(N + n)
    for a, b_ in zip(C, C[1:]): y = h.face(a, b_); [y.box(0, y.L, .08 + .145 * i, .18 + .145 * i, c, .02, -.02) for i in range(int(z / .145))]; [h.face(b_, a).rect(0, y.L, .08 + .145 * i, .18 + .145 * i, c, .02) for i in range(int(z / .145))]; k = max(1, round(y.L / 1.9)); [y.box(y.L * i / k - .05, y.L * i / k + .05, 0, z + .04, tuple(.7 * v for v in c), .03, -.06) for i in range(k + 1)]; h.parts.append(LineString([a, b_]).buffer(.05))
    slut(h)
TRE = (.245, .195, .140); lister('det brune lamelhegn ved nr. 59', [(479.3, 105.0), (477.6, 101.0), (486.0, 97.5), (488.0, 101.3)], 1.55, TRE); lister('det brune lamelhegn ved nr. 51', [(441.2, 128.3), (439.6, 124.4), (448.3, 120.9), (450.3, 124.6)], 1.55, TRE)
[busk('enebærbedet ved nr. 59 %d' % i, (475.9 + 1.55 * i, 99.7 - .8 * i), 1.6, .5, (.055, .085, .050), 16130 + i) for i in range(7)]; [busk('enebærbedet ved nr. 51 %d' % i, (438.2 + 1.6 * i, 123.0 - .75 * i), 1.6, .5, (.055, .085, .050), 16140 + i) for i in range(7)]
h = ny(N + 'den grønne transformerkasse'); kl(h, 496.1, 498.0, 88.0, 89.4, 0, 1.5, (.050, .105, .070), (.06, .12, .08)); h.parts = [_P((496.1, 88.0), (498.0, 88.0), (498.0, 89.4), (496.1, 89.4))]; slut(h)
h = ny(N + 'affaldsspandene ved nr. 59'); [kl(h, 491.4 + .75 * i, 492.0 + .75 * i, 93.0 - .4 * i, 93.6 - .4 * i, 0, 1.1, (.045, .047, .05)) for i in range(3)]; h.parts = [_P((491.4, 92.2), (493.5, 92.2), (493.5, 93.6), (491.4, 93.6))]; slut(h)
hk(N + 'hækken mod søen', (437.6, 132.0), (462.0, 192.0), 1.0, 1.4, HAG, 16150)

# ---- the grass strips between the two carriageways
def mid(s0, s1, d=.0):                                                                    # the strip between the two carriageways
    a = [s0 + (s1 - s0) * i / 12 for i in range(13)]; M_ = LineString(SYD); R_ = []; T_ = []
    for s in a: p = np_(s, 0); c = M_.interpolate(M_.project(Point(p))); g_ = math.dist(p, (c.x, c.y)); m = ((p[0] + c.x) / 2, (p[1] + c.y) / 2); v = ((p[0] - c.x) / g_, (p[1] - c.y) / g_); w = max(.25, g_ / 2 - 3.15 - d); R_.append((m[0] + v[0] * w, m[1] + v[1] * w)); T_.append((m[0] - v[0] * w, m[1] - v[1] * w))
    return Polygon(R_ + T_[::-1])
for i, (a, b_) in enumerate(((34, 72), (90, 112))):
    R_ = list(mid(a, b_).exterior.coords)[:-1]; R_ = R_ if Polygon(R_).exterior.is_ccw else R_[::-1]; h = ny(N + 'midterrabatten %d' % i); [h.face(u, v).rect(0, math.dist(u, v), 0, .13, (.36, .355, .335)) for u, v in zip(R_, R_[1:] + R_[:1])]; h.lid(R_, .13, (.36, .355, .335), True); g_ = Polygon(R_).buffer(-.18); h.lid(list(g_.exterior.coords)[:-1], .15, (.070, .115, .030), True)
    h.parts = [Polygon(R_)]; slut(h)
# ---- traffic islands with keep-right signs, lamps
def hoejre(n, p):
    h = ny(N + n); O4.ror(h, p, .04, 0, 1.45, (.42, .44, .45), 6)
    for u in ((.85, -.53), (-.85, .53)):
        y = h.face((p[0] - u[1] * .3, p[1] + u[0] * .3), (p[0] + u[1] * .3, p[1] - u[0] * .3)); c = y.L / 2; y.poly([(c + .3 * math.cos(j * math.pi / 8), 1.15 + .3 * math.sin(j * math.pi / 8)) for j in range(16)], (.025, .085, .320), .05); y.poly([(c - .12, 1.33), (c + .06, 1.07), (c + .12, 1.13), (c - .06, 1.39)][::-1], HVB, .06); y.poly([(c + .16, .93), (c + .16, 1.17), (c - .06, .95)], HVB, .06)
    h.parts = [Point(p).buffer(.08)]; slut(h)
[hoejre('påbudt kørsel til højre %d' % i, p) for i, p in enumerate(((560.0, 36.6), (493.5, 76.3)))]
[lygte(1400 + i, *p) for i, p in enumerate(((551.5, 31.2), (527.0, 46.0), (480.8, 75.6), (452.6, 94.8), (428.2, 112.9), (404.2, 132.6), (377.6, 156.6)))]
CARS = [_bil(370 + i, x, y, *u) for i, (x, y, u) in enumerate((((590.4, 50.2), 0, 0),) if 0 else ())]
CARS = [_bil(370 + i, x, y, k, j) for i, (x, y, k, j) in enumerate(((508.5, 103.2, .05, 1), (522.8, 101.6, .05, 1), (485.2, 191.8, 1, -.4), (480.7, 181.0, 1, -.4), (473.1, 162.2, 1, -.4), (466.0, 144.6, 1, -.4)))]
EGNE = unary_union([Polygon([(498, 84), (530, 78), (534, 106), (500, 108)]), Polygon([(464, 121), (495, 199), (481, 205), (452, 128)]), Polygon([(524, 69), (547, 56), (558, 78), (534, 86)])])

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (336106569, 336107151, 615806883, 553338633, 1288982803, 1288982802, 1466684379, 1466684380, 1466684381, 1466684382, 1466684383, 1466684384)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
LY = (150, 146, 136); PAVED = [(Polygon([(557.6, 57.5), (573.4, 48.0), (574.6, 49.0), (572.0, 44.6), (556.0, 53.8)]), LY), (Polygon([(524.6, 69.6), (540.0, 60.8), (543.6, 66.8), (547.6, 80.2), (541.9, 83.6), (532.4, 84.0)]), (128, 124, 114)), (Polygon([(504.3, 107.2), (529.6, 105.4), (529.2, 98.6), (525.9, 97.0), (512, 99), (508, 84), (505, 86), (502, 100)]), (112, 111, 108)), (Polygon([(464.3, 121.2), (460.0, 122.9), (487.2, 191.2), (477.5, 195.0), (481.3, 204.6), (495.3, 199.1)]), (112, 111, 108)), (Polygon([(451.8, 125.0), (456.5, 123.0), (484.0, 191.0), (479.2, 193.0)]), LY), (Polygon([(476.5, 101.6), (486.0, 97.5), (488.5, 101.9), (479.0, 105.8)]), LY), (Polygon([(438.6, 124.8), (448.3, 120.9), (450.8, 125.1), (441.0, 129.1)]), LY)]
LAWNS = []; NYTRAE = [(478.5, 99.3, .5), (488.5, 94.4, .5), (440.6, 122.2, .5), (449.6, 117.6, .5), (522.5, 88.0, .8), (549.5, 66.0, .7)]; TREES = {}; ART = [(478.5, 99.3, 0, 2), (440.6, 122.2, 0, 2)]; SKILTE = []; KLASSE = {}
_ST = Polygon([np_(s, -3.2) for s in range(160, 187, 3)] + [np_(s, -4.4) for s in range(184, 159, -3)]).buffer(0)
for h in HOUSES:                                                                         # the narrow pavement at no. 51's corner
    if 'bedet' in h.name: continue
    P = []
    for g in h.parts:
        if g.area < .25 or not g.intersects(_ST.buffer(.5)): P.append(g); continue
        d = g.difference(_ST.buffer(.5)); P += [x for x in getattr(d, 'geoms', [d]) if x.geom_type == 'Polygon' and x.area > .01]
    h.parts = P or h.parts
