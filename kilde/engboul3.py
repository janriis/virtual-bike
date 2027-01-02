# Engboulevarden, south and west side from Kongensgade to Gaabensevej: the library, the fences at Engvej, the OK station with its car wash, Slotsgade 57-67, no. 10, Café Nutiden, 8A, 6, 4 and the laundry SR Lagoon (2A-C).
# Seen on Street View September and October 2025. Guessed: backs and yards, the library's south side and courtyards, the flats behind no. 10, the far side of the car wash.
import engboul2, sys, types
globals().update({k: v for k, v in vars(engboul2).items() if not k.startswith('__')})
JJ = sys.modules['jesjessen']; TV1 = sys.modules['tvaer']; NO = sys.modules['noerre']
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(106); N = 'Engboulevarden '
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kv kl _P M skab lygte'); _om(TV1, 'hm'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx silh karnap busk plader sten_ bed'); _om(sys.modules['engboul2'], 'hoejre lister'); _om(sys.modules['solvej'], '_bil')
VEJ = [(290.7, 232.5), (280, 238.3), (275.5, 240.2), (204.2, 269.7), (159.8, 292.6), (139, 306.1), (119.1, 319.5), (94.6, 339.5), (68.1, 359.7), (41.5, 378.2), (18, 394.1), (2.5, 408.3), (-16.4, 432.7), (-25.8, 449.1), (-30.7, 457.5), (-42.8, 494.4), (-48.3, 522.1), (-49.7, 538.6), (-48.8, 562.5), (-42, 591.6), (-29.4, 627.3), (-23.2, 645.1)]; vp, VS = spor(VEJ)      # o > 0 = south / west
STRIBER = []; BUND[0] = (.60, .59, .56); HVB_ = (.66, .66, .645); SOR = (.045, .046, .05); BKR = (.13, .07, .04)
def ccw(R): return R if Polygon(R).exterior.is_ccw else R[::-1]
def rund(f, x, z, r, c, o): f.poly([(x + r * math.cos(math.pi * i / 8), z + r * math.sin(math.pi * i / 8)) for i in range(16)], c, o)
def rundvin(f, x, z, r, fr=W): rund(f, x, z, r, fr, .04); rund(f, x, z, r * .74, GLASS, .06); f.rect(x - .03, x + .03, z - r * .74, z + r * .74, fr, .07); f.rect(x - r * .74, x + r * .74, z - .03, z + .03, fr, .07)

# ---- the library: a low range of windows between concrete columns under a broad ribbed brown band, three blocks with a second floor on top
BET, BAN, BAM = (.470, .460, .430), (.285, .255, .215), (.175, .155, .130); A, Z = (199.7, 248.5), (171.6, 260.4); q = Q(A, Z)
R = ccw([(165.9, 193.7), (171.1, 205.7), (157.6, 211.5), (163.1, 224.2), (129.6, 238.5), (139.3, 261.0), (166.8, 249.3), (171.6, 260.4), (199.7, 248.5), (197.3, 243.0), (199.9, 241.9), (187.9, 214.2), (180.3, 217.5), (169.4, 192.2)]); h, F = rhx(N + 'biblioteket', R, 0, 3.85, BET)
def baand(h, y, z0, z1, o):                                                              # the ribbed band round the building
    y.box(-o, y.L + o, z0, z1, BAN, o, 0); k = max(1, int(y.L / .55)); [y.rect(y.L * i / k - .035, y.L * i / k + .035, z0 + .04, z1 - .04, BAM, o + .012) for i in range(1, k)]; y.box(-o - .03, y.L + o + .03, z1 - .07, z1 + .06, (.40, .385, .35), o + .03, 0)
for y in F:
    baand(h, y, 2.8, 3.85, .42)
    if y.L < 3: continue
    k = max(1, round(y.L / 3.9)); y.rect(0, y.L, .0, .55, (.36, .35, .33), .015)
    for i in range(k):
        a, b_ = y.L * i / k + .28, y.L * (i + 1) / k - .28; gl = i % 3 != 2; y.window((a + b_) / 2, .62, 2.78, b_ - a, 3, 1, (.16, .165, .17), .07, .02)
        if not gl: y.rect(a + .1, b_ - .1, .75, 2.68, (.56, .56, .54), .06); [y.rect(a + .1, b_ - .1, .75 + .24 * j, .765 + .24 * j, (.40, .40, .39), .07) for j in range(1, 8)]
    [y.box(y.L * i / k - .24, y.L * i / k + .24, 0, 2.85, BET, .2, 0) for i in range(k + 1)]
h.lid(R, 3.88, (.29, .29, .28), True)
for x0, x1, d0, d1 in ((5.5, 24, 5, 31), (24, 56, 16, 28), (9, 22, 31, 46)):
    Y = mur(h, q, x0, x1, d0, d1, 3.85, 8.0, BET); h.lid([y.a for y in Y], 8.02, (.60, .60, .585), True)
    for y in Y:
        baand(h, y, 6.72, 8.0, .36); k = max(1, round(y.L / 3.7))
        for i in range(k): a, b_ = y.L * i / k + .25, y.L * (i + 1) / k - .25; y.window((a + b_) / 2, 4.3, 6.68, b_ - a, 3, 2, (.16, .165, .17), .07, .02)
        [y.box(y.L * i / k - .22, y.L * i / k + .22, 3.85, 6.75, BET, .18, 0) for i in range(k + 1)]
[h.block([q(a, d), q(a + 2.2, d), q(a + 2.2, d + 1.6), q(a, d + 1.6)], 8.0, 8.9, (.42, .42, .41)) for a, d in ((11, 12), (17, 23), (36, 21))]
g = h.face(A, Z); g.window(2.6, .1, 2.75, 3.9, 4, 1, (.16, .165, .17), .07, .22); g.label(3.4, 3.32, 6.2, .42, .46, 'BIBLIOTEK & BORGERSERVICE', '#f3f3ef', ''); g.rect(5.0, 5.9, .9, 2.3, (.05, .16, .36), .24); g.label(5.45, 1.9, .7, .3, .26, 'Nyt', '#ffffff', ''); g.rect(5.05, 5.85, 1.0, 1.35, (.50, .04, .05), .25)
g = h.face((199.9, 241.9), (197.3, 243.0)); slut(h, ('Bibliotek & Borgerservice', 'kultur', 'library', q(2.6, -2.5)))
def pylon(n, p, d, w, z, c, L_, t=.16, z0=0):                                            # info stand facing direction d (a unit vector), lettered on both sides
    h = ny(N + n); m = (-d[1], d[0]); P = lambda a, b_: (p[0] + m[0] * a + d[0] * b_, p[1] + m[1] * a + d[1] * b_); R = [P(w / 2, -t / 2), P(-w / 2, -t / 2), P(-w / 2, t / 2), P(w / 2, t / 2)]; h.block(ccw(R), z0, z, c)
    for y in (h.face(P(-w / 2, t / 2), P(w / 2, t / 2)) if 0 else None, h.face(P(-w / 2, -t / 2), P(w / 2, -t / 2)), h.face(P(w / 2, t / 2), P(-w / 2, t / 2))):
        if y: [y.label(w / 2, zz, ww, hh, .02, tx, fg, bg) for zz, ww, hh, tx, fg, bg in L_]
    h.parts = [Polygon(R).buffer(.02)]; return h
def mod(a, b_): d = math.dist(a, b_); return ((b_[0] - a[0]) / d, (b_[1] - a[1]) / d)
h = pylon('bibliotekets informationsstander', (203.0, 257.6), (.39, .92), .9, 2.1, SOR, [(1.75, .75, .2, 'Bibliotek', '#ffffff', ''), (1.45, .8, .18, 'Borgerservice', '#ffffff', ''), (.85, .7, .7, 'Åbningstider', '#222222', '#e8e8e2')]); slut(h)
h = pylon('skiltet Hovedbibliotek ved Kongensgade', vp(17, 8.6), (.39, .92), 1.6, 1.7, HVB_, [(1.35, 1.4, .22, 'Hovedbibliotek', '#1d1d1d', ''), (.95, 1.3, .2, 'Borgerservice', '#1d1d1d', '')], .08, .6); [O4.ror(h, vp(17 + s, 8.6), .04, 0, .65, (.4, .4, .4), 6) for s in (-.6, .6)]; slut(h)
def kube(n, p, w, z, c, top=None): h = ny(N + n); h.block([(p[0] - w / 2, p[1] - w / 2), (p[0] + w / 2, p[1] - w / 2), (p[0] + w / 2, p[1] + w / 2), (p[0] - w / 2, p[1] + w / 2)], 0, z, c, top or c); h.parts = [Point(p).buffer(w * .45)]; slut(h)
for i, p in enumerate(((197.5, 256.6), (193.0, 258.6), (188.6, 260.4))): kube('bibliotekets plantekumme %d' % i, p, 1.1, .6, BET, (.06, .045, .03)); busk('planterne i kummen %d' % i, p, 1.0, 1.05, ((.07, .10, .035), (.20, .10, .05), (.09, .12, .04))[i], 16200 + i)
def baenk(n, p, d, w=1.9, c=(.30, .19, .10)):
    h = ny(N + n); m = (-d[1], d[0]); P = lambda a, b_: (p[0] + m[0] * a + d[0] * b_, p[1] + m[1] * a + d[1] * b_); K = lambda a0, a1, b0, b1, z0, z1, k: h.block(ccw([P(a0, b0), P(a1, b0), P(a1, b1), P(a0, b1)]), z0, z1, k); [K(-w / 2, w / 2, -.25 + .17 * i, -.11 + .17 * i, .42, .47, c) for i in range(3)]; [K(-w / 2, w / 2, -.34, -.30, z, z + .12, c) for z in (.6, .78)]; [K(a - .04, a + .04, -.34, .25, 0, .42, SOR) for a in (-w / 2 + .2, w / 2 - .2)]; [K(a - .04, a + .04, -.38, -.33, 0, .9, SOR) for a in (-w / 2 + .2, w / 2 - .2)]; h.parts = [Point(p).buffer(.3)]; slut(h)
[baenk('bibliotekets bænk %d' % i, p, (.39, .92)) for i, p in enumerate(((191.0, 256.2), (183.5, 259.4), (177.5, 261.8)))]; kube('skraldespanden ved biblioteket', (200.4, 254.4), .5, 1.0, SOR)
naal(N + 'den store gran foran biblioteket', (183.0, 263.6), 13.5, 6.4, (.028, .050, .030), 16205, .9, 15)
ELL = (.34, .35, .36); h = ny(N + 'cykelstativet ved biblioteket'); BY = [q(8 + .8 * i, -3.0) for i in range(9)]
for a in BY: b_ = (a[0] + .39 * .9, a[1] + .92 * .9); [O4.ror(h, p, .025, 0, .75, ELL, 5) for p in (a, b_)]; h.block(ccw([(a[0] - .03, a[1]), (a[0] + .03, a[1]), (b_[0] + .03, b_[1]), (b_[0] - .03, b_[1])]), .72, .77, ELL)
h.parts = [LineString([BY[0], BY[-1]]).buffer(.1)]; slut(h)
for i, (s0, s1, o, z) in enumerate(((26, 46, 9.4, 1.0), (46, 66, 9.4, 1.0), (72, 88, 9.4, .9), (100, 118, 9.6, 1.0), (118, 136, 9.6, 1.0), (140, 158, 9.2, 1.15), (158, 177, 8.8, 1.2))): hk(N + 'parkhækken %d' % i, vp(s0, o), vp(s1, o), .9, z, HAG, 16210 + i)
def sten(n, p, w, z, c, s):                                                              # boulder: a rough lump
    h = ny(N + n); R_ = random.Random(s); K = [(p[0] + w / 2 * math.cos(math.pi * i / 4) * R_.uniform(.75, 1.1), p[1] + w / 2 * math.sin(math.pi * i / 4) * R_.uniform(.6, 1.0)) for i in range(8)]; T = [(p[0] + (x - p[0]) * .55 + R_.uniform(-.06, .06), p[1] + (y - p[1]) * .55, z * R_.uniform(.85, 1.1)) for x, y in K]
    for i in range(8): j = (i + 1) % 8; k = tuple(v * R_.uniform(.8, 1.15) for v in c); h.slope([(*K[i], 0), (*K[j], 0), T[j], T[i]], k)
    top = (p[0], p[1], z * 1.12); [h.slope([T[i], T[(i + 1) % 8], top, top], c) for i in range(8)]; h.parts = [Point(p).buffer(w * .4)]; slut(h)
STC = (.25, .235, .215); [sten('kampestenen ved bassinet %d' % i, (128 + 2.9 * i + (i % 3) * .5, 276.6 - 1.28 * i + (i * 7 % 5) * .5), .9 + (i * 5 % 4) * .2, .5 + (i * 3 % 4) * .13, STC, 16220 + i) for i in range(8)]
[grædepil(N + 'hængepilen ved dammen %d' % i, p, z, w, 16230 + i) for i, (p, z, w) in enumerate((((103.0, 289.0), 9.5, 8.0), ((112.0, 300.5), 8.5, 7.0)))]
def paddehat(i, p, z=3.4): h = ny(N + 'parklampen %d' % i); O4.ror(h, p, .055, 0, z, (.10, .105, .11), 8); O4.ror(h, p, .1, z, z + .32, (.66, .65, .58), 8); O4.ror(h, p, .38, z + .32, z + .42, (.10, .105, .11), 12); h.parts = [Point(p).buffer(.1)]; slut(h)
[paddehat(i, p) for i, p in enumerate(((196.0, 261.5), (172.0, 266.4), (152.0, 278.4), (131.0, 288.0), (118.0, 286.6), (102.0, 279.0)))]
def staak(i, p, d, z=7.6, arm=1.5):                                                      # tall street lamp with one arm towards d
    h = ny(N + 'gadelampen %d' % i); c = (.36, .37, .375); O4.ror(h, p, .075, 0, z, c, 8); m = (-d[1] * .05, d[0] * .05); e = (p[0] + d[0] * arm, p[1] + d[1] * arm); R = [(p[0] + m[0], p[1] + m[1]), (p[0] - m[0], p[1] - m[1]), (e[0] - m[0], e[1] - m[1]), (e[0] + m[0], e[1] + m[1])]; h.block(ccw(R), z - .08, z, c); a = (p[0] + d[0] * (arm - .5), p[1] + d[1] * (arm - .5)); k = 2.6; h.block(ccw([(a[0] + m[0] * k, a[1] + m[1] * k), (a[0] - m[0] * k, a[1] - m[1] * k), (e[0] - m[0] * k, e[1] - m[1] * k), (e[0] + m[0] * k, e[1] + m[1] * k)]), z - .16, z - .02, (.22, .225, .23)); h.parts = [Point(p).buffer(.1)]; slut(h)
def lampe(i, s, o): p = vp(s, o); staak(i, p, mod(p, vp(s, 0)))
[lampe(i, s, 7.9) for i, s in enumerate((40, 78, 116, 154, 192))]

# ---- between Vestensborg Alle and the Slotsbryggen entrance: fences behind the houses of Engvej
RBL = (.215, .040, .035); h = ny(N + 'det mørkerøde pladehegn'); C = [(25.0, 379.2), (19.6, 383.0), (14.0, 387.2)]
for a, b_ in zip(C, C[1:]):
    for y in (h.face(a, b_), h.face(b_, a)): y.rect(0, y.L, 0, 1.85, RBL, .03); [y.rect(i * .2, i * .2 + .05, 0, 1.85, (.14, .025, .022), .035) for i in range(1, int(y.L / .2))]; y.box(0, y.L, 1.83, 1.9, (.28, .06, .05), .05, 0)
h.parts = [LineString(C).buffer(.06)]; slut(h)
plk('det rustikke bræddehegn', [(13.8, 387.4), (11.6, 389.6), (9.2, 392.0)], 1.7, (.24, .18, .12)); plk('det grå bræddehegn ved haven', [(-4.6, 393.4), (-15.0, 400.0), (-24.4, 400.4)], 1.5, (.30, .29, .27))
h = ny(N + 'den rustne skulptur'); RU = (.25, .10, .04); p = (-33.5, 447.5); h.block([(p[0] + a * .28, p[1] + b_ * .28) for a, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .55, .62, RU)
for i in range(7): a = i * .5; u = (math.cos(a) * .22, math.sin(a) * .22); h.block(ccw([(p[0] + u[0], p[1] + u[1]), (p[0] - u[1], p[1] + u[0]), (p[0] - u[0], p[1] - u[1]), (p[0] + u[1], p[1] - u[0])]), .6 + i * .22, .82 + i * .22, tuple(v * (1 + .05 * (i % 3)) for v in RU))
h.parts = [Point(p).buffer(.3)]; slut(h); sten('stenen under skulpturen', p, 1.6, .58, STC, 16240); [sten('kampestenen ved parkeringspladsen %d' % i, (-30.5 + 0 * i, 404.0 + 4.4 * i), 1.0, .6, STC, 16241 + i) for i in range(5)]
grædepil(N + 'piletræet ved Slotsbryggen', (-38.5, 441.5), 8.0, 6.5, 16250)

# ---- the OK station: grey canopy with a red line on steel columns, two pump islands, price pylon, the corrugated car wash
GRF, OKR = (.44, .45, .455), (.55, .020, .030); A, Z = (-52.8, 467.5), (-49.2, 479.1); q = Q(A, Z); L = math.dist(A, Z); D = 13.1; h = ny(N + 'OK-tanken'); R = [q(0, 0), q(L, 0), q(L, D), q(0, D)]; h.block(R, 4.4, 5.2, GRF, (.33, .33, .33)); h.quad([(*p, 4.39) for p in R[::-1]], (.60, .60, .59))
for i in range(4):
    y = h.face(R[i], R[(i + 1) % 4]); y.rect(0, y.L, 4.5, 4.62, OKR, .03); y.label(y.L * (.22 if i in (0, 2) else .5), 4.92, 1.1, .5, .04, 'OK', '#ffffff', '#c8102e')
P0 = []
for x in (2.9, 9.2):
    for d in (3.2, 9.6): P0.append(q(x, d)); O4.ror(h, q(x, d), .13, .15, 4.4, (.50, .51, .52), 10)
    I_ = [q(x - .6, 1.9), q(x + .6, 1.9), q(x + .6, 11.0), q(x - .6, 11.0)]; h.block(I_, 0, .16, (.36, .355, .34)); h.parts.append(Polygon(I_))
    for d in (5.0, 8.0):
        U = [q(x - .28, d - .5), q(x + .28, d - .5), q(x + .28, d + .5), q(x - .28, d + .5)]; h.block(U, .16, 1.95, (.60, .60, .59), OKR)
        for i in (1, 3): y = h.face(U[i], U[(i + 1) % 4]); y.rect(.1, .9, 1.05, 1.8, (.06, .065, .07), .02); y.label(.5, 1.55, .6, .22, .03, '13.69', '#f4b21a', ''); [y.box(.16 + .2 * j, .28 + .2 * j, .55, 1.0, ((.05, .05, .055), (.06, .25, .10), (.05, .05, .055), (.55, .02, .03))[j], .12, 0) for j in range(4)]
slut(h, ('OK', 'tank', 'fuel', q(6, -3)))
h = ny(N + 'OK, prispylonen'); p = (-47.4, 471.2); u = (.305, .952); y0 = (p[0] - u[0] * .65, p[1] - u[1] * .65); y1 = (p[0] + u[0] * .65, p[1] + u[1] * .65); m = (.952 * .14, -.305 * .14); R = ccw([(y0[0] + m[0], y0[1] + m[1]), (y1[0] + m[0], y1[1] + m[1]), (y1[0] - m[0], y1[1] - m[1]), (y0[0] - m[0], y0[1] - m[1])]); h.block(R, 0, 5.7, (.50, .505, .51))
for i in range(4):
    y = h.face(R[i], R[(i + 1) % 4])
    if y.L > 1: y.rect(0, y.L, 4.5, 5.7, OKR, .02); y.label(y.L / 2, 5.1, 1.0, .75, .03, 'OK', '#ffffff', ''); [(y.rect(.08, y.L - .08, z - .28, z + .28, (.03, .03, .033), .02), y.label(y.L * .6, z, .8, .36, .03, t, '#f4f4ee', ''), y.label(y.L * .18, z, .3, .2, .03, k, '#f4f4ee', '')) for z, t, k in ((4.05, '13.69', '95'), (3.4, '13.09', 'D'), (2.75, '2.85', 'El'))]
h.parts = [Polygon(R)]; slut(h)
Ah, Zh = (-67.2, 463.8), (-61.3, 481.1); BLG = (.36, .37, .38); h, q, L, F = hm('OK, vaskehallen', Ah, Zh, 8.44, 3.9, BLG); f, r, b, l = F; fladt(h, F, 3.95, (.24, .245, .25), FELT)
for y in F: k = int(y.L / .3); [y.rect(y.L * i / k, y.L * i / k + .05, .2, 3.8, (.28, .29, .30), .02) for i in range(1, k)]
for y, c in ((l, 4.2), (r, 4.2)): y.rect(c - 2.0, c + 2.0, .05, 3.0, (.10, .11, .12), .05); [y.rect(c - 1.9, c + 1.9, .15 + .7 * i, .78 + .7 * i, (.20, .22, .235), .06) for i in range(4)]
f.rect(5.6, 9.2, 1.9, 3.5, (.055, .30, .12), .05); f.label(7.4, 2.75, 2.6, .8, .07, 'VASK', '#ffffff', ''); l.label(4.2, 3.4, 2.2, .55, .07, 'VASK', '#ffffff', '#1f7a3a'); slut(h)
h = ny(N + 'OK, flagene')
for i, p in enumerate(((-45.6, 476.4), (-44.6, 480.2), (-46.2, 475.4))):
    O4.ror(h, p, .04, 0, 5.6 if i < 2 else 3.6, HVB_, 6); z0, z1 = (3.5, 5.5) if i < 2 else (1.2, 3.5); a, b_ = p, (p[0] - .75, p[1] + .3)
    for y in (h.face(a, b_), h.face(b_, a)): y.rect(0, y.L, z0, z1, OKR, .005); y.label(y.L / 2, (z0 + z1) / 2 + .3, .6, .5, .015, 'OK', '#ffffff', '')
    h.parts.append(Point(p).buffer(.08))
slut(h)
h = ny(N + 'OK, reklametavlen'); a, b_ = (-48.7, 482.9), (-47.3, 478.6)
for y in (h.face(a, b_), h.face(b_, a)): y.rect(0, y.L, .5, 1.75, HVB_, .04); y.rect(.1, y.L - .1, .6, 1.0, OKR, .05); y.label(y.L / 2, 1.38, 3.2, .4, .05, 'Tank og vask her', '#b00d1e', '')
[O4.ror(h, p, .05, 0, 1.8, (.4, .4, .4), 6) for p in (a, b_)]; h.parts = [LineString([a, b_]).buffer(.05)]; slut(h)
skab('det grønne elskab ved tanken', (-55.6, 521.6, .9, 1.25)); h = ny(N + 'pullerterne på helleøen'); [O4.ror(h, p, .06, 0, .95, (.30, .31, .32), 8) for p in ((-57.3, 524.1), (-57.7, 526.2), (-58.1, 528.4))]; h.parts = [Point(p).buffer(.08) for p in ((-57.3, 524.1), (-57.7, 526.2), (-58.1, 528.4))]; slut(h)

# ---- Slotsgade 57-67
RMU, FLT, TEGL = B(.370, .120, .070), (.66, .64, .56), (.31, .10, .055); BUND[0] = HVB_
h, q, L, F = hm('57 på hjørnet, Slotsgade', (-85.1, 482.4), (-81.8, 492.4), 11.6, 8.5, RMU); h.name = 'Slotsgade 57'; f, r, b, l = F; valm(h, q, 0, L, 0, 11.6, 8.55, 3.0, (.075, .078, .085), .45, 4.0)
for y in F: y.rect(0, y.L, 0, 4.6, FLT, .02); y.box(-.04, y.L + .04, 4.55, 4.8, FLT, .1, 0); y.box(-.1, y.L + .1, 8.2, 8.55, FLT, .3, 0)
for a, b_ in ((1.75, 3.3), (3.9, 5.4), (7.4, 9.2)): win(f, a, b_, 5.2, 7.2, 2, 2, W, FLT); f.box(a - .15, b_ + .15, 7.25, 7.4, FLT, .12, 0); f.poly([(a - .2, 7.4), (b_ + .2, 7.4), ((a + b_) / 2, 7.9)], FLT, .1)
[win(f, a, b_, 1.3, 3.5, 2, 2, W) for a, b_ in ((1.6, 2.9), (7.4, 9.1))]; doer(f, 4.7, .3, 3.1, 1.1, (.12, .07, .045), .05, True); f.label(5.6, 2.4, .35, .3, .05, '57', '#222222', ''); [gkv(h, f, x, 8.6, 1.9, 1.4, .25, 2.0, W, (.075, .078, .085), 1.4, 8.8, 9.85, 2, 1, -.6) for x in (3.0, 7.6)]
for x in (2.6, 6.0, 9.2): bue(r, x, 1.2, 3.6, 1.35, FLT, .5, .05); win(r, x - .5, x + .5, 1.3, 3.1, 2, 2, W); bue(r, x, 5.0, 7.3, 1.35, FLT, .5, .05); win(r, x - .5, x + .5, 5.1, 6.8, 2, 2, W)
[win(l, x - .55, x + .55, z, z + 1.8, 2, 2, W) for x in (3, 8) for z in (1.3, 5.2)]; skorst(h, f, 5.3, 6.0, 10.8, 12.6, RMU, .8); slut(h)
GUS = B(.52, .37, .17); h, q, L, F = hm('59', (-80.7, 496.0), (-76.8, 507.6), 9.3, 3.65, GUS); h.name = 'Slotsgade 59'; f, r, b, l = F; sadel(h, q, 0, L, 0, 9.3, 3.65, 3.5, TEGL, 's', GUS, .3, HVB_); rende(f, 3.65); f.rect(0, 6.2, 0, 3.6, (.62, .58, .48), .02); l.rect(0, l.L, 0, 3.65, (.62, .58, .48), .02)
for a, b_ in ((1.9, 3.3), (4.2, 5.7)): win(f, a, b_, .25, 2.5, 2, 3, W)
doer(f, .6, .15, 2.3, .8, W); [win(f, a, b_, 1.0, 2.5, 2, 2, W) for a, b_ in ((7.0, 8.0), (9.0, 10.0), (11.0, 11.95))]; [gkv(h, f, x, 4.3, 1.5, 1.0, .5, 1.9, (.09, .085, .08), TEGL, 1.15, 4.45, 5.25, 2, 1, -.9, W) for x in (4.3, 8.6)]; skorst(h, f, 6.3, 4.6, 6.9, 8.1, RMU, .7); f.label(6.6, 2.0, .3, .25, .05, '59', '#222222', ''); slut(h)
lw = lambda A, Z: (lambda t, L_=math.dist(A, Z): (A[0] + (Z[0] - A[0]) * t / L_, A[1] + (Z[1] - A[1]) * t / L_))
S_ = lw((-76.0, 510.6), (-69.4, 530.8)); BRT = (.115, .070, .050)
LGR_ = (.50, .50, .48); h, q, L, F = hm('61', S_(.2), S_(6.7), 8.3, 2.95, LGR_); h.name = 'Slotsgade 61'; f, r, b, l = F; sadel(h, q, 0, L, 0, 8.3, 2.95, 3.3, BRT, 's', LGR_, .25); gkv(h, f, 4.0, 3.5, 1.7, 1.15, .45, 2.0, W, BRT, 1.35, 3.65, 4.6, 2, 1, -.7); [win(f, a, b_, .95, 2.25, 2, 2, W) for a, b_ in ((.8, 2.0), (4.7, 5.8))]; doer(f, 3.2, .15, 2.25, .9, (.20, .22, .22), .05, True); f.rect(0, L, 0, .35, (.18, .18, .18), .03); f.label(3.95, 1.9, .28, .22, .05, '61', '#222222', ''); slut(h)
OKK = (.50, .33, .12); h, q, L, F = hm('63', S_(6.72), S_(13.4), 8.3, 6.2, OKK); h.name = 'Slotsgade 63A'; f, r, b, l = F; sadel(h, q, 0, L, 0, 8.3, 6.2, 3.0, BRT, 's', OKK, .25); f.rect(0, L, 0, .4, (.16, .15, .14), .03); [win(f, 1.6, 3.4, z, z + 1.35, 3, 2, W) for z in (1.0, 3.9)]; win(f, 5.0, 5.7, 3.9, 5.25, 1, 2, W); doer(f, 5.35, .2, 2.35, .9, (.10, .13, .11), .05, True); f.label(4.5, 1.9, .4, .22, .05, '63A', '#222222', ''); rende(f, 6.2); skorst(h, f, 6.0, 4.1, 8.8, 10.0, RMU, .6); slut(h)
GCR = (.55, .53, .46); h, q, L, F = hm('65', S_(13.42), S_(21.25), 8.3, 3.6, GCR); h.name = 'Slotsgade 65-67'; f, r, b, l = F; sadel(h, q, 0, L, 0, 8.3, 3.6, 3.7, BRT, 's', GCR, .25); f.rect(0, L, 0, .5, (.27, .265, .25), .03); gkv(h, f, 4.7, 4.1, 2.6, 1.2, .35, 2.1, W, BRT, 2.3, 4.25, 5.2, 3, 1, -.7); [win(f, x - .5, x + .5, 1.1, 2.5, 2, 2, W) for x in (.9, 2.9, 4.8, 6.8)]
[win(r, x - .5, x + .5, z0, z1, 2, 2, W) for x, z0, z1 in ((2.4, 1.1, 2.5), (4.2, 4.3, 5.5))]; K_ = mur(h, lambda s, d: r.p(s, 0, -d)[:2], 5.2, 7.2, -1.3, 0, 0, 2.5, GCR); h.slope([r.p(5.0, 2.5, 1.5), r.p(7.4, 2.5, 1.5), r.p(7.4, 3.2, 0), r.p(5.0, 3.2, 0)], BRT); doer(K_[0], 1.0, .15, 2.2, .9, (.16, .09, .06), .05, True); slut(h)
h, F = rhx('Høstsgade, sidefløjen til nr. 67', ccw([(-79.4, 530.4), (-80.9, 525.6), (-92.1, 529.7), (-90.5, 534.4)]), 0, 2.9, GCR); fladt(h, F, 2.95, BRT, FELT); [win(y, 2, 3.2, 1, 2.2, 2, 2, W) for y in F if y.L > 8]; slut(h)

def konsol(h, P, c, z, d, k):                                                              # corbelled foot of a bay: three steps, each smaller than the one above
    for i, t in enumerate((.97, .72, .42)):
        R = [(c[0] + (p[0] - c[0]) * t, c[1] + (p[1] - c[1]) * t) for p in P]; a, b_ = z - d * (i + 1) / 3, z - d * i / 3; [h.face(u, v).rect(0, math.dist(u, v), a, b_ + .01, k, 0) for u, v in zip(R, R[1:])]; c2 = tuple(.62 * v for v in k[:3])
        for u, v in zip(R, R[1:]): h.quad([(*u, a), (*v, a), (c[0] + (v[0] - c[0]) * .1, c[1] + (v[1] - c[1]) * .1, a), (c[0] + (u[0] - c[0]) * .1, c[1] + (u[1] - c[1]) * .1, a)][::-1], c2)
# ---- no. 10 on the corner of Høstsgade: red brick with white bands and a white tower bay with a pointed roof
RTI, HVS, MOT = B(.345, .105, .060), (.64, .63, .60), (.070, .068, .072); BUND[0] = HVS
h, q, L, F = hm('10', (-68.4, 542.8), (-63.5, 557.0), 10.4, 7.6, RTI); f, r, b, l = F; valm(h, q, 0, L, 0, 10.4, 7.6, 3.0, MOT, .4, 3.6); [y.box(-.05, y.L + .05, 7.3, 7.62, HVS, .3, 0) for y in F]; [y.rect(0, y.L, z, z + .22, HVS, .025) for y in (f, l, r) for z in (.75, 3.35, 3.95, 6.35)]; [y.rect(0, y.L, 0, .55, (.25, .245, .235), .03) for y in F]
for a, b_ in ((2.4, 3.7), (4.4, 5.7), (10.5, 11.8), (12.5, 13.8)):
    for z0, z1 in ((1.3, 2.85), (4.6, 6.1)): f.box(a - .16, b_ + .16, z0 - .16, z1 + .2, HVS, .05, 0); win(f, a, b_, z0, z1, 2, 2, W)
bue(f, 8.1, .05, 3.25, 2.5, HVS, 1.25, .1, 12); bue(f, 8.1, .1, 3.0, 1.9, (.06, .05, .045), .95, .13, 12); doer(f, 8.1, .2, 2.4, 1.2, (.13, .065, .04), .15, True)
T_ = [(x, o) for x, o in ((6.6, 0), (7.1, .95), (9.1, .95), (9.6, 0))]; G4 = [h.face(f.p(a[0], 0, a[1])[:2], f.p(b_[0], 0, b_[1])[:2]) for a, b_ in zip(T_, T_[1:])]
for y in G4: y.rect(0, y.L, 3.7, 10.0, HVS, 0); y.box(-.08, y.L + .08, 9.75, 10.05, HVS, .12, 0); [win(y, .16 if y.L < 1.5 else .35, y.L - (.16 if y.L < 1.5 else .35), z, z + 1.6, 1 if y.L < 1.5 else 2, 2, W) for z in (4.5, 7.9)]; y.rect(0, y.L, 6.5, 6.7, (.48, .47, .44), .03)
K_ = [f.p(x, 0, o)[:2] for x, o in T_]; kk = f.p(8.1, 0, .1); konsol(h, K_, kk, 3.7, .75, HVS); BT = [f.p(6.6, 0, -1.9)[:2], f.p(9.6, 0, -1.9)[:2]]; O_ = [*K_, BT[1], BT[0]]; sp_ = (*f.p(8.1, 0, -.45)[:2], 13.0); [h.face(a, b_).rect(0, math.dist(a, b_), 7.6, 10.0, HVS, 0) for a, b_ in ((K_[3], BT[1]), (BT[1], BT[0]), (BT[0], K_[0]))]
[h.slope([(*O_[i], 10.05), (*O_[(i + 1) % 6], 10.05), sp_, sp_], MOT) for i in range(6)]; O4.ror(h, sp_[:2], .03, 12.9, 14.1, SOR, 6); y = h.face((sp_[0] - .1, sp_[1] - .35), (sp_[0] + .1, sp_[1] + .35)); y.rect(0, y.L, 13.6, 13.85, SOR, 0)
[gkv(h, f, x, 7.9, 1.7, 1.25, .8, 2.3, HVS, MOT, 1.15, 8.1, 9.1, 2, 2, -.55) for x in (4.1, 12.1)]
for x in (1.8, 4.6, 7.4): [win(l, x - .55, x + .55, z0, z1, 2, 2, W) for z0, z1 in ((1.3, 2.85), (4.6, 6.1))]
[win(r, x - .55, x + .55, z0, z1, 2, 2, W) for x in (2.5, 7.0) for z0, z1 in ((1.3, 2.85), (4.6, 6.1))]; skorst(h, f, 11.0, 6.5, 9.6, 11.6, RTI, .8); f.label(9.9, 2.2, .35, .3, .06, '10', '#222222', ''); slut(h)
h = ny(N + '10, pullerterne med kæder'); PP = [(-64.9, 542.6), (-63.6, 546.2), (-62.3, 549.9), (-61.0, 553.6)]; [O4.ror(h, p, .06, 0, .95, (.42, .43, .44), 8) for p in PP]
for a, b_ in zip(PP, PP[1:]): y = h.face(a, b_); y2 = h.face(b_, a); [u.poly([(0, .8), (u.L / 2, .52), (u.L, .8), (u.L / 2, .57)], (.30, .31, .32), 0) if 0 else [u.poly(t, (.30, .31, .32), 0) for t in ([(0, .8), (u.L / 2, .5), (u.L / 2, .55), (0, .85)], [(u.L / 2, .5), (u.L, .8), (u.L, .85), (u.L / 2, .55)])] for u in (y, y2)]
h.parts = [Point(p).buffer(.08) for p in PP]; slut(h)

# ---- Café Nutiden, the hairdresser, 8A and no. 6 in one low row
W_ = lw((-61.4, 561.5), (-50.6, 593.5)); ORO, MBR, SOK = (.47, .255, .085), (.16, .085, .045), (.05, .048, .046); BUND[0] = (.35, .19, .07)
h, q, L, F = hm('8, caféens lave fløj', W_(.0), W_(4.38), 9.2, 3.1, ORO); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.2, 3.1, 2.6, (.10, .095, .09), 's', ORO, .2); f.rect(0, L, 0, .5, SOK, .03); lys(h, f, 2.4, 3.1, 2.6, 4.6, .4, .8, 1.0); f.window(1.5, .8, 2.4, 1.6, 2, 1, MBR, .08, .05); f.window(3.4, .8, 2.4, 1.5, 2, 1, MBR, .08, .05); f.label(1.5, 2.05, 1.4, .24, .1, 'Café Nutiden', '#f1e6c6', ''); l.label(3.0, 2.4, 2.2, .4, .05, 'Nutiden', '#3a1e0c', '')
[win(l, x - .55, x + .55, .9, 2.2, 2, 1, MBR) for x in (2.2, 6.5)]; slut(h)
h, q, L, F = hm('8, Café Nutiden', W_(4.4), W_(11.3), 9.2, 5.6, ORO); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.2, 5.6, 2.2, (.10, .095, .09), 'd', ORO, .22, (.58, .54, .44)); f.rect(0, L, 0, .5, SOK, .03); rund(f, 3.45, 6.7, .34, (.55, .50, .40), .03); [f.rect(3.15, 3.75, 6.5 + .12 * i, 6.55 + .12 * i, (.18, .15, .12), .05) for i in range(4)]
[win(f, a, a + .85, 4.0, 5.3, 2, 2, MBR) for a in (1.05, 3.1, 5.15)]; f.window(1.35, .75, 2.45, 1.9, 2, 1, MBR, .08, .05); f.label(1.35, 2.1, 1.7, .28, .1, 'Café Nutiden', '#f1e6c6', ''); doer(f, 3.45, .15, 2.35, 1.0, (.055, .15, .085), .06, True); f.window(5.6, .75, 2.45, 1.6, 2, 1, MBR, .08, .05)
f.rect(.5, 3.1, 2.78, 3.3, (.25, .145, .07), .08); f.label(1.8, 3.04, 2.3, .4, .1, 'Nutiden', '#f3dfa4', ''); f.rect(4.15, 4.55, 1.1, 2.1, (.05, .20, .10), .06); f.label(4.35, 1.6, .34, .5, .07, 'Tuborg', '#f4e9b8', ''); [win(b, x - .55, x + .55, .9, 2.2, 2, 2, W) for x in (2, 5)]; slut(h, ('Café Nutiden', 'mad', 'bar', f.p(3.45, 0, 2)[:2]))
h, F = rhx(N + '8, caféens baghus', ccw([W_(.1), W_(.1)] and [Q(W_(0), W_(5))(0, 9.25), Q(W_(0), W_(5))(7.6, 9.25), Q(W_(0), W_(5))(7.6, 17.6), Q(W_(0), W_(5))(0, 17.6)]), 0, 2.9, ORO); fladt(h, F, 2.95, (.3, .29, .27), FELT); slut(h)
for i, t in enumerate((2.4, 9.6)): h = ny(N + 'caféens plantekasse %d' % i); g = h.face(W_(t - .9), W_(t + .9)); R = [g.p(0, 0, .95)[:2], g.p(1.8, 0, .95)[:2], g.p(1.8, 0, .35)[:2], g.p(0, 0, .35)[:2]]; h.block(R, 0, .55, (.30, .20, .11), (.06, .045, .03)); y = h.face(R[0], R[1]); y.rect(.3, 1.5, .55, 1.2, (.05, .20, .10), -.3); y.label(.9, .88, 1.0, .35, -.28, 'Tuborg', '#f4e9b8', ''); h.parts = [Polygon(R)]; slut(h)
h, q, L, F = hm('8, frisøren Nikolette', W_(11.32), W_(14.55), 9.2, 3.1, ORO); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.2, 3.1, 2.8, (.075, .078, .085), 's', ORO, .12); f.rect(0, L, 0, .5, SOK, .03); doer(f, .75, .15, 2.3, .9, (.09, .085, .08), .05, True); win(f, 1.5, 2.9, .85, 2.3, 1, 1, W); f.label(2.2, 1.75, 1.2, .3, .1, 'NIKOLETTE', '#1c1c1c', ''); f.label(1.9, 2.68, 1.9, .28, .04, 'Salon Nikolette', '#2c1508', ''); skorst(h, f, 2.6, 4.6, 5.0, 6.9, RMU, .6); lys(h, f, 1.3, 3.1, 2.8, 4.6, .45, .7, .9); slut(h, ('Salon Nikolette', 'butik', 'hairdresser', f.p(.75, 0, 1.6)[:2]))
GBE, GTG = (.56, .54, .48), (.085, .080, .080); BUND[0] = (.45, .44, .40)
h, q, L, F = hm('8A', W_(14.6), W_(19.3), 8.6, 6.0, GBE); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.6, 6.0, 2.0, GTG, 'd', GBE, .22, HVB_); f.rect(0, L, 0, .55, (.20, .20, .195), .03); rundvin(f, 2.35, 6.95, .33); [win(f, a, a + 1.1, 4.05, 5.5, 2, 2, W) for a in (.85, 2.75)]; doer(f, .95, .25, 2.4, .95, (.15, .18, .17), .05, True); win(f, 2.2, 4.2, .85, 2.55, 3, 2, W); f.label(1.65, 2.0, .35, .25, .05, '8A', '#222222', ''); slut(h)
h, q, L, F = hm('8A, den lave del', W_(19.32), W_(23.35), 8.6, 3.5, GBE); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.6, 3.5, 3.3, GTG, 's', GBE, .1); f.rect(0, L, 0, .55, (.20, .20, .195), .03); gkv(h, f, 1.9, 3.5, 1.8, 1.7, .9, 3.0, GBE, GTG, 1.1, 4.05, 5.2, 2, 2, .0, W); [win(f, a, b_, .85, 2.55, 2, 2, W) for a, b_ in ((.3, 1.7), (2.3, 3.6))]; slut(h)
TRK = (.42, .165, .085); BUND[0] = (.30, .12, .06); h, q, L, F = hm('6', W_(23.4), W_(33.75), 10.2, 5.3, TRK); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.2, 5.3, 3.6, RT, 's', TRK, .3, HVB_); rende(f, 5.3); f.rect(0, L, 0, .7, (.24, .22, .20), .03); doer(f, 1.6, .35, 2.5, 1.5, W, .05, True); [win(f, a, b_, 1.1, 2.5, 2, 2, W) for a, b_ in ((4.0, 5.2), (7.3, 8.5), (8.9, 10.1))]
[win(f, a, b_, 3.75, 5.0, 2, 2, W) for a, b_ in ((1.0, 2.2), (4.0, 5.8), (7.8, 9.7))]; [f.window(x, .15, .55, .9, 2, 1, W, .06, .05) for x in (4.6, 8.4)]; [win(r, x - .5, x + .5, z, z + 1.3, 2, 2, W) for x in (3, 7) for z in (1.1, 3.7)]; skorst(h, f, 5.6, 5.1, 8.4, 9.8, RMU, .7); f.label(2.8, 2.1, .25, .28, .05, '6', '#222222', ''); [win(b, x - .6, x + .6, z, z + 1.3, 2, 2, W) for x in (2.5, 7.5) for z in (1.1, 3.7)]; slut(h)
h = ny(N + '6, kælderskakternes gelændere'); [[railing(h, f.p(u[0], 0, u[1])[:2], f.p(v[0], 0, v[1])[:2], .1, .9, W, .14) for u, v in (((a, .03), (a, .55)), ((a, .55), (b_, .55)), ((b_, .55), (b_, .03)))] for a, b_ in ((3.9, 5.3), (7.5, 9.3))]; h.parts = [LineString([f.p(a, 0, .3)[:2], f.p(b_, 0, .3)[:2]]).buffer(.1) for a, b_ in ((3.9, 5.3), (7.5, 9.3))]; slut(h)

# ---- no. 4: grey render on a tall white plinth with cellar windows
V4 = lw((-49.7, 595.2), (-47.0, 603.4)); GR4 = (.36, .365, .36); BUND[0] = HVB_
h, q, L, F = hm('4', V4(.0), V4(4.78), 9.4, 6.7, GR4); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.4, 6.7, 2.1, (.20, .085, .055), 'd', GR4, .25, HVB_); [y.rect(0, y.L, 0, 1.25, HVB_, .03) for y in F]; l.rect(0, l.L, 1.25, 6.7, RMU[:3], .02); rundvin(f, 2.4, 7.55, .3)
for a, b_ in ((.75, 2.05), (2.75, 4.05)): win(f, a, b_, 1.9, 3.75, 2, 2, W); win(f, a, b_, 4.9, 6.4, 2, 2, W); f.window((a + b_) / 2, .35, .95, .95, 2, 1, W, .06, .05)
slut(h); h, q, L, F = hm('4, den lave del', V4(4.8), V4(8.6), 9.4, 4.4, GR4); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.4, 4.4, 3.6, (.20, .085, .055), 's', GR4, .15); [y.rect(0, y.L, 0, 1.25, HVB_, .03) for y in F]; win(f, .7, 3.1, 1.9, 3.75, 3, 2, W); f.window(1.9, .35, .95, 1.1, 2, 1, W, .06, .05); gkv(h, f, 2.3, 4.5, 1.6, 1.3, .5, 2.2, GR4, (.20, .085, .055), 1.15, 4.75, 5.75, 2, 2, -.2); f.label(.35, 2.6, .25, .32, .05, '4', '#222222', ''); doer(r, 4.0, .3, 2.5, .95, W, .05, True); skorst(h, f, 1.6, 4.7, 7.2, 8.9, RMU, .6); slut(h)

# ---- nos. 2C, 2B and the laundry on the corner
U_ = lw((-46.3, 606.2), (-36.3, 635.7)); BND = (.56, .50, .40)
h, q, L, F = hm('2C', U_(.6), U_(9.45), 9.0, 3.4, RTI); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.0, 3.4, 3.8, MOT, 's', RTI, .25); K_ = frontgavl(h, q, 2.9, 6.5, -.12, 5, 5.5, 2.1, RTI, MOT, HVB_); g = K_[0]
for y in (f, l): y.rect(0, y.L, 0, .9, (.30, .30, .29), .03); [y.rect(0, y.L, z, z + .12, BND, .025) for z in (1.35, 2.6)]
g.rect(0, g.L, 0, .9, (.30, .30, .29), .03); [g.rect(0, g.L, z, z + .12, BND, .025) for z in (1.35, 2.6, 3.9, 5.3)]; rundvin(g, 1.8, 6.35, .32); win(g, 1.0, 2.6, 4.05, 5.25, 3, 2, W); win(g, .9, 2.3, 1.4, 2.55, 2, 2, W); win(f, 1.4, 2.7, 1.4, 2.55, 2, 2, W); win(f, 6.8, 8.1, 1.35, 2.7, 2, 2, W); lys(h, f, 7.6, 3.4, 3.8, 4.5, .45, .7, 1.0); f.label(6.66, 2.95, .3, .22, .05, '2C', '#222222', ''); doer(l, 3.0, .3, 2.5, .95, W, .05, True); win(l, 5.5, 6.7, 1.2, 2.5, 2, 2, W); slut(h)
h, q, L, F = hm('2B', U_(9.5), U_(20.15), 7.0, 3.3, RTI); f, r, b, l = F; sadel(h, q, 0, L, 0, 7.0, 3.3, 3.8, TEGL, 's', RTI, .25); K_ = frontgavl(h, q, 2.0, 5.4, -.12, 4, 5.6, 2.2, RTI, TEGL, HVB_); g = K_[0]
f.rect(0, L, 0, .7, (.30, .30, .29), .03); g.rect(0, g.L, 0, .7, (.30, .30, .29), .03); win(f, .6, 1.85, 1.4, 2.55, 2, 2, W); win(g, .45, 1.2, 4.1, 5.35, 1, 2, W); win(g, 1.95, 2.85, 4.1, 5.35, 2, 2, W); win(g, .9, 2.5, 1.4, 2.55, 3, 2, W); win(f, 5.6, 6.7, 1.4, 2.55, 2, 2, W); doer(f, 8.8, .2, 2.8, 1.7, W, .05, True); gkv(h, f, 8.3, 3.9, 1.3, 1.1, .4, 1.9, SOR, TEGL, .95, 4.05, 4.9, 2, 1, -.6); skorst(h, f, 1.5, 3.5, 6.6, 8.2, RMU, .65); rund(f, 7.3, 3.0, .3, (.52, .52, .51), .3); f.label(7.6, 2.0, .3, .24, .05, '2B', '#222222', ''); slut(h)
BRM, GRT, BRS = B(.165, .095, .060), (.10, .22, .15), (.085, .050, .035); h, F = rhx(N + '2A, vaskeriet SR Lagoon', ccw([U_(20.2), (-36.3, 635.7), (-37.8, 637.9), (-52.1, 638.2), (-55.1, 629.4), (-48.9, 627.4)]), 0, 5.2, BRM); h.lid([y.a for y in F], 5.3, FELT, True)
for y in F:                                                                              # sloping band of green metal round the top
    y.box(-.02, y.L + .02, 5.1, 5.25, GRT, .22, 0); Q_ = [y.p(-.14, 5.22, .24), y.p(y.L + .14, 5.22, .24), y.p(y.L - .08, 6.05, -.1), y.p(.08, 6.05, -.1)]; h.quad(Q_, GRT); k = max(1, int(y.L / .5)); [h.quad([y.p(y.L * i / k, 5.25, .25), y.p(y.L * i / k + .05, 5.25, .25), y.p(y.L * i / k + .05, 6.05, -.08), y.p(y.L * i / k, 6.05, -.08)], (.07, .165, .11)) for i in range(1, k)]; g = h.face(y.p(y.L, 0, -.1)[:2], y.p(0, 0, -.1)[:2]); g.rect(0, g.L, 5.2, 6.05, (.08, .17, .12), 0)
fs = sorted(F, key=lambda y: -y.n[0])[:3]; f = next(y for y in F if math.dist(y.a, U_(20.2)) < .1); ch = F[(F.index(f) + 1) % len(F)]; no_ = F[(F.index(f) + 2) % len(F)]; HVL = '#f1efe8'
def butik(y, a, b_, txt, hh=.5):
    y.window((a + b_) / 2, .35, 2.5, b_ - a, max(1, round((b_ - a) / 1.3)), 1, (.10, .10, .105), .07, .04); y.window((a + b_) / 2, 4.15, 5.0, b_ - a, max(1, round((b_ - a) / .9)), 1, (.10, .10, .105), .06, .04); y.label((a + b_) / 2, 3.45, min(b_ - a - .2, 3.2), hh, .05, txt, HVL, '')
butik(f, .25, 3.3, 'MØNTVASK'); butik(f, 3.8, 7.3, 'SR Lagoon', .62); butik(f, 7.8, f.L - .2, 'VASK OG RENS'); [f.box(x - .2, x + .2, 0, 5.1, BRS, .14, 0) for x in (.0, 3.55, 7.55, f.L)]
ch.window(ch.L / 2, .1, 2.5, 1.5, 2, 1, (.10, .10, .105), .07, .05); ch.label(ch.L / 2, 3.45, 2.3, .4, .05, 'MØNTVASK', HVL, ''); ch.window(ch.L / 2, 4.15, 5.0, 1.8, 2, 1, (.10, .10, .105), .06, .04); VIN = (.088, .030, .038); ve_ = F[(F.index(f) + 3) % len(F)]; [y.rect(0, y.L, 0, .42, (.070, .028, .030), .03) for y in (no_, ve_)]      # the side towards H.P. Jensens Gade: wine-red boards over a recessed gate
no_.rect(9.8, 13.25, 0, 2.6, (.022, .020, .020), .035); no_.rect(10.7, 12.75, .05, 2.45, (.050, .018, .022), .045); [no_.rect(10.95 + .62 * i, 11.03 + .62 * i, .4, 2.3, (.16, .17, .18), .05) for i in range(3)]; no_.box(9.75, 13.3, 2.55, 4.12, VIN, .07, 0); [no_.rect(9.75 + .2 * i, 9.77 + .2 * i, 2.57, 4.1, tuple(v * .6 for v in VIN), .08) for i in range(1, 18)]; no_.window(11.5, 4.15, 5.02, 3.5, 3, 2, VIN, .07, .05)
no_.window(4.95, 4.2, 4.85, .85, 1, 1, VIN, .06, .03); doer(no_, 4.9, .3, 2.5, .95, W, .05, True); ve_.window(2.6, 4.15, 5.02, 4.9, 5, 2, HVB_, .07, .05); ve_.rect(5.4, 6.4, .2, 2.4, VIN, .05); ve_.rect(7.0, 9.1, .42, 5.0, VIN, .04); slut(h, ('SR Lagoon', 'butik', 'laundry', ch.p(ch.L / 2, 0, 1.8)[:2]))

# ---- small things, lamps, cars, areas
[lampe(5 + i, s, 7.4) for i, s in enumerate((236, 274, 312, 350, 392))]; [staak(10 + i, p, d) for i, (p, d) in enumerate((((-54.9, 515.0), (1, .1)), ((-57.9, 559.2), (1, 0)), ((-44.4, 608.8), (.95, -.32))))]
h = ny(N + 'taxaskiltet'); p = vp(296, 7.0); O4.ror(h, p, .04, 0, 2.9, (.4, .4, .4), 6); d = mod(vp(290, 7.0), vp(296, 7.0)); m = (-d[1], d[0]); a, b_ = (p[0] - m[0] * .35, p[1] - m[1] * .35), (p[0] + m[0] * .35, p[1] + m[1] * .35)
for y in (h.face(a, b_), h.face(b_, a)): y.rect(0, y.L, 2.1, 2.8, (.03, .10, .42), .05); y.label(.35, 2.5, .4, .45, .06, 'P', '#ffffff', ''); y.rect(0, y.L, 1.75, 2.06, HVB_, .05); y.label(.35, 1.9, .6, .2, .06, 'Centrum', '#222222', '')
h.parts = [Point(p).buffer(.06)]; slut(h)
CARS = [(-73.0, 501.6, .266, 375948), (-70.3, 510.2, .266 + math.pi, 376925)]
EGNE = unary_union([Polygon([(-85, 480), (-74, 478), (-58, 530), (-68, 534)]), Polygon([(-67, 541), (-58, 538), (-46, 575), (-56, 578)])])
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (102717710, 379395667, 379395668, 615806768, 615807085, 615807214, 615806681, 615807297, 615806737, 615807900, 615804105)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
SLB, CHA = (150, 146, 136), (122, 117, 109); PAVED = [(Polygon([(197.5, 252.5), (209.0, 247.5), (213.5, 259.0), (206.5, 262.5), (196.0, 262.4), (172.5, 265.5), (171.6, 260.6), (199.7, 248.7)]), CHA), (Polygon([(-53.5, 466.0), (-47.5, 480.0), (-52.6, 500.0), (-66.5, 505.0), (-76.5, 466.0), (-66, 462)]), (118, 117, 114)), (Polygon([(-68.2, 543.0), (-61.0, 540.5), (-56.0, 556.0), (-63.4, 557.0)]), SLB), (Polygon([vp(s, 6.2) for s in range(492, 584, 6)] + [vp(s, 13.2 if s < 530 else 10.8) for s in range(582, 491, -6)]), SLB), (Polygon([(-76.5, 510.0), (-74.4, 509.3), (-67.8, 529.6), (-69.6, 530.6)]), SLB)]
LAWNS = [Polygon([(-52.4, 466.6), (-43.0, 462.0), (-42.6, 470.0), (-46.0, 482.0), (-48.4, 479.0)])]
TREES = {2321035514: 0, 2321035580: 0, 2321035586: 0}; NYTRAE = [(206.5, 250.6, .5), (211.0, 249.2, .5), (192.6, 264.6, .7), (146.5, 284.6, .7), (-31.0, 413.0, .7), (-31.6, 424.0, .7), (-12.0, 391.0, .7)]; ART = [(192.6, 264.6, 0, 2), (146.5, 284.6, 2, 0), (168.7, 262.4, 2, 0), (171.9, 263.9, 2, 0), (169.7, 265.6, 2, 0)]; SKILTE = []; KLASSE = {}
def frit(st, H_):                                                                        # keep the collision grid off the pavement
    for h in H_:
        P = []
        for g in h.parts:
            if g.area < .25 or not g.intersects(st.buffer(.5)): P.append(g); continue
            d = g.difference(st.buffer(.55)); P += [x for x in getattr(d, 'geoms', [d]) if x.geom_type == 'Polygon' and x.area > .01]
        h.parts = P or h.parts
frit(Polygon([vp(s, 5.6) for s in range(24, int(VS[-1]), 3)] + [vp(s, 7.4) for s in range(int(VS[-1]), 23, -3)]).buffer(0), HOUSES)
