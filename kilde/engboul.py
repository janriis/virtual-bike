# Engboulevarden, south side from Brovejen to Kongensgade: nos. 42, 38-40, 36, the walls and the garage at Tværgade, the brick office behind the lawn with the weeping willow, 30, 28, 24, 22, 20, the flats of Skolegade 35, 16-18, two garages and the long fence.
# Seen on Street View October 2025. Guessed: backs, side walls between the houses, the far sides of the office, which plants stand in the front gardens. No. 30 stood behind scaffolding; it is built without it.
import noerre2, sys, types
globals().update({k: v for k, v in vars(noerre2).items() if not k.startswith('__')})
JJ = sys.modules['jesjessen']; J2 = sys.modules['jesjessen2']; TV1 = sys.modules['tvaer']; NO = sys.modules['noerre']; NA = sys.modules['nansen']
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(104); N = 'Engboulevarden '
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
pt = _retv = _blid = lambda x, y: (x, y)                                                 # this street is written straight in map metres
_om(JJ, 'pl mu stakit kv kl _P M skab lygte'); _om(TV1, 'hm'); _om(NO, 'plk')
STRIBER = []; BUND[0] = (.52, .515, .49)
railing = G.railing; DARK = (.05, .05, .055)
def bue(f, x, z0, z1, w, c, r, o=.03, n=12): f.rect(x - w / 2, x + w / 2, z0, z1 - r, c, o); f.poly([(x + w / 2 * math.cos(math.pi * i / n), z1 - r + r * math.sin(math.pi * i / n)) for i in range(n + 1)], c, o)      # filled arch
def rhx(n, R, z0, z1, c): h = ny(n); return h, mure(h, R, z0, z1, c)
def spor(C):                                                                              # a place beside a bent line: metres along it, metres to the left
    S = [0]
    for a, b_ in zip(C, C[1:]): S.append(S[-1] + math.dist(a, b_))
    def p(s, o):
        i = max(0, min(len(C) - 2, next((i for i in range(len(C) - 1) if s <= S[i + 1]), len(C) - 2))); a, b_ = C[i], C[i + 1]; L = S[i + 1] - S[i]; u = ((b_[0] - a[0]) / L, (b_[1] - a[1]) / L); d = s - S[i]; return (a[0] + u[0] * d - u[1] * o, a[1] + u[1] * d + u[0] * o)
    return p, S
SYD = [(583.8, 16.5), (546.4, 38.6), (514.7, 57.4), (466.1, 88.2), (445, 103.6), (418.9, 124.4), (413.7, 131.9), (374.5, 165.9), (358.8, 180.5), (334.3, 201.5), (290.7, 232.5)]; sp, SS = spor(SYD)
def silh(h, f, P, c, kap, t=.34, o=.02):                                                  # shaped gable: P = left half of its outline, mirrored; with a coping
    L = f.L; g = h.face(f.p(L, 0, o - t)[:2], f.p(0, 0, o - t)[:2])
    for (x1, z1), (x2, z2) in zip(P, P[1:]):
        if z2 > z1 + .01: f.poly([(x1, z1), (L - x1, z1), (L - x2, z2), (x2, z2)], c, o); g.poly([(x1, z1), (L - x1, z1), (L - x2, z2), (x2, z2)], c, 0)
        for m in (0, 1):
            X = (lambda x: x) if m == 0 else (lambda x: L - x); q_ = [f.p(X(x1), z1 + .03, o + .07), f.p(X(x2), z2 + .03, o + .07), f.p(X(x2), z2 + .03, o - t - .05), f.p(X(x1), z1 + .03, o - t - .05)]; h.quad(q_, kap); h.quad(q_[::-1], kap)
            a, b_ = (X(x1), z1), (X(x2), z2); d = math.dist(a, b_) or 1; nx, nz = (b_[1] - a[1]) / d * .1, abs(b_[0] - a[0]) / d * .1; nx = abs(nx) * (1 if m == 0 else -1); R = [(a[0], a[1] + .03), (b_[0], b_[1] + .03), (b_[0] + nx, b_[1] - nz), (a[0] + nx, a[1] - nz)]; f.poly(R[::-1] if m == 0 else R, kap, o + .07)
    x, z = P[-1]; q_ = [f.p(x, z + .03, o + .07), f.p(L - x, z + .03, o + .07), f.p(L - x, z + .03, o - t - .05), f.p(x, z + .03, o - t - .05)]; h.quad(q_, kap); f.rect(x, L - x, z - .1, z + .03, kap, o + .07)
def karnap(h, f, x0, x1, d, e, c, roof, zs, nx=2, nz=2, pl_=None, pz=0, fr=W):            # three-sided bay with a low hipped roof
    K = [(x0, 0), (x0 + d * .75, d), (x1 - d * .75, d), (x1, 0)]; R = [f.p(x, 0, o)[:2] for x, o in K]; Y = [h.face(a, b_) for a, b_ in zip(R, R[1:])]
    for y in Y: y.rect(0, y.L, 0, e, c); pz and y.rect(0, y.L, 0, pz, pl_, .025); y.box(-.05, y.L + .05, e - .16, e + .02, fr, .12, 0); [y.window(y.L / 2, z0, z1, min(y.L - .28, 1.5), nx if y.L > 1.2 else 1, nz, fr, .07, .05) for z0, z1 in zs]
    T = [f.p(x0 + .5, e + .5, 0), f.p(x1 - .5, e + .5, 0)]; E_ = [(*f.p(x, 0, o * 1.12)[:2], e) for x, o in K]; h.slope([E_[0], E_[1], T[0], T[0]], roof); h.slope([E_[1], E_[2], T[1], T[0]], roof); h.slope([E_[2], E_[3], T[1], T[1]], roof); h.parts.append(Polygon(R).buffer(.02)); return Y
def busk(n, p, w, z, c, s): NA.O4.busk(N + n, (p[0] - w * .3, p[1]), (p[0] + w * .3, p[1]), w, z, c, s, 420)
def plader(n, C, z, c, pc=None, st=2.0):                                                  # concrete panels between posts
    h = ny(N + n); pc = pc or tuple(1.12 * v for v in c)
    for a, b_ in zip(C, C[1:]):
        for y in (h.face(a, b_), h.face(b_, a)):
            k = max(1, round(y.L / st)); y.rect(0, y.L, 0, z, c, .03); [y.rect(0, y.L, z * i / 4 - .012, z * i / 4 + .012, tuple(.55 * v for v in c), .035) for i in (1, 2, 3)]; [y.box(y.L * i / k - .07, y.L * i / k + .07, 0, z + .06, pc, .09, 0) for i in range(k + 1)]; y.box(0, y.L, z - .04, z + .03, pc, .06, -.03)
        h.parts.append(LineString([a, b_]).buffer(.08))
    slut(h)
BEL, SKF, GRT = (.205, .20, .19), (.062, .066, .074), (.40, .405, .40); TRR, ROD = (.235, .085, .050), (.215, .070, .040)

# ---- no. 42, Festhuset Jernbane Cafeen: cream render, stepped gable with the year 1906, white portal at the top of red steps
CR, CRD, CRK = (.640, .585, .440), (.545, .495, .370), (.700, .665, .560); BUND[0] = CRK
h = ny(N + '42, Festhuset Jernbane Cafeen'); q = Q((569.4, 16.3), (561.2, 21.0)); L = math.dist((569.4, 16.3), (561.2, 21.0)); F = mur(h, q, 0, L, 0, 8.6, 0, 4.85, CR); F2 = mur(h, q, 0, 8.55, 8.55, 26.6, 0, 4.85, CR); f, r, b, l = F
sadel(h, q, 0, L, .3, 8.6, 4.85, 3.5, TRR, 'd', CR, .05); sadel(h, q, 0, 8.55, 8.5, 26.6, 4.85, 3.1, TRR, 'd', CR, .12)
silh(h, f, [(-.05, 4.8), (-.05, 5.55), (.45, 5.55), (.75, 6.2), (1.35, 6.75), (1.7, 7.0), (1.7, 7.7), (2.45, 7.7), (2.75, 8.35), (3.35, 8.8), (3.35, 9.3)], CR, CRK)
for y in (f, l, F2[3], r): [y.rect(0, y.L, .46 * i + .02, .46 * i + .44, CRD if i % 2 else CR, .03) for i in range(3)]; y.box(-.03, y.L + .03, 1.38, 1.5, CRK, .09, 0); y.box(-.03, y.L + .03, 4.7, 4.9, CRK, .12, 0)
for a, b_ in ((.9, 2.7), (6.9, 8.7)): win(f, a, b_, 2.2, 4.1, 3, 1, (.20, .12, .07), CRK); f.box(a - .15, b_ + .15, 4.1, 4.28, CRK, .1, 0); f.rect(a + .2, b_ - .2, .45, 1.1, (.34, .37, .36), .04); [f.rect(a + .2 + .235 * i, a + .215 + .235 * i, .45, 1.1, CRD, .045) for i in range(1, 6)]
for c in (3.0, 4.72, 6.45): win(f, c - .55, c + .55, 5.6, 7.1, 2, 3, W, CRK)
f.label(4.72, 8.45, 1.5, .5, .05, '1906', '#8a7a52', ''); f.box(3.45, 6.15, 1.4, 3.9, HVB, .16, 0); bue(f, 4.8, 3.4, 5.0, 2.7, HVB, 1.25, .16, 12); bue(f, 4.8, 1.5, 4.55, 1.85, (.10, .075, .055), .9, .18, 12); doer(f, 4.8, 1.5, 3.65, 1.15, (.16, .05, .035), .2, True)
for i in range(8): y = .28 * (8 - i); h.block([f.p(3.7, 0, y)[:2], f.p(5.9, 0, y)[:2], f.p(5.9, 0, 0)[:2], f.p(3.7, 0, 0)[:2]][::-1], .18 * i, .18 * (i + 1), (.33, .075, .045), (.36, .085, .05))
h.parts.append(Polygon([f.p(3.7, 0, 2.3)[:2], f.p(5.9, 0, 2.3)[:2], f.p(5.9, 0, 0)[:2], f.p(3.7, 0, 0)[:2]])); [railing(h, f.p(x, 0, 2.2)[:2], f.p(x, 0, .1)[:2], 1.0, 2.0) for x in (3.7, 5.9)]
for x in (1.8, 7.8): f.rect(x - 1.2, x + 1.2, 1.55, 2.02, (.035, .035, .038), .07); f.label(x, 1.9, 2.0, .2, .08, 'FESTHUSET', '#f3e9c8', ''); f.label(x, 1.67, 2.2, .2, .08, 'JERNBANE CAFEEN', '#f3e9c8', '')
f.label(3.1, 3.1, .3, .3, .05, '42', '#2a2a2a', '#f2f2ee'); skilt(f, 9.1, 3.6, .33, (.030, .16, .075), (.60, .52, .25), .2) if 0 else f.poly([(9.1 + .34 * math.cos(i * math.pi / 8), 3.7 + .34 * math.sin(i * math.pi / 8)) for i in range(16)], (.030, .16, .075), .1)
for y, X in ((l, (1.6, 4.3, 7.0)), (F2[3], (2.2, 5.6, 9.0, 12.4, 15.8)), (F2[1], (3, 7, 11, 15))): [win(y, x - .55, x + .55, 2.1, 3.9, 2, 3, W, CRK) for x in X]
skorst(h, f, 4.7, 12.0, 7.5, 9.1, ROD if 0 else B(.34, .11, .07), .7); slut(h, ('Festhuset Jernbane Cafeen', 'mad', 'bar', f.p(4.8, 0, 2.9)[:2]))

# ---- nos. 38-40: the yellow double house, tall gable in the middle, a bay and a dormer on each side
GUL, GUK = B(.560, .400, .160), (.655, .645, .600); BUND[0] = GUK
h, q, L, F = hm('38-40', (557.8, 23.7), (543.75, 31.95), 8.9, 5.0, GUL); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.9, 5.0, 4.6, TRR, 's', GUL, .1); rende(f, 5.05); f.rect(0, L / 2, 0, 1.55, GRT, .03); f.rect(L / 2, L, 0, 1.55, (.085, .085, .09), .03); [y.rect(0, y.L, 0, 1.55, GRT, .03) for y in (r, l, b)]
G4 = frontgavl(h, q, 4.9, 11.6, -.3, 4.4, 7.7, 2.8, GUL, TRR, GUK); g = G4[0]; g.rect(0, g.L / 2, 0, 1.55, GRT, .03); g.rect(g.L / 2, g.L, 0, 1.55, (.085, .085, .09), .03); g.box(-.03, g.L + .03, 4.75, 4.95, GUK, .08, 0)
for a, b_ in ((.9, 2.6), (3.95, 5.7)):
    for z0, z1 in ((2.2, 4.1), (5.5, 7.3)): win(g, a, b_, z0, z1, 3, 2, W, GUK); g.box(a - .12, b_ + .12, z1 + .02, z1 + .2, GUK, .09, 0)
    g.rect(a + .25, b_ - .25, .55, 1.15, GLASS, .05)
rude(g, g.L / 2, 8.35, 9.25, .8, 2, 2); [karnap(h, f, a, b_, .85, 5.0, GUL, (.21, .225, .235), ((2.3, 4.2),), 2, 2, c, 1.55) for a, b_, c in ((1.0, 3.9, GRT), (12.5, 15.4, (.085, .085, .09)))]
[gkv(h, f, x, 5.35, 1.8, 1.45, .75, 2.6, W, TRR, 1.35, 5.5, 6.75, 2, 2, -.35, W) for x in (2.3, 13.6)]; [skorst(h, f, x, 4.45, 9.2, 10.7, B(.34, .11, .07), .7) for x in (3.9, 12.6)]; bagside(b, 2.2, 3.7); wn(l, (2.2, 6.4), ((2.2, 3.8), (5.6, 6.9)), 1.1, 2, 2, W); wn(r, (2.2, 6.4), ((2.2, 3.8), (5.6, 6.9)), 1.1, 2, 2, W)
for i in range(8): h.block([l.p(3.3, 0, 1.2 + 0)[:2], l.p(3.3, 0, 0)[:2], l.p(5.4 - .0 + .28 * (8 - i) - 1.2, 0, 0)[:2], l.p(5.4 + .28 * (8 - i) - 1.2, 0, 1.2)[:2]], .19 * i, .19 * (i + 1), BEL, GRT)
doer(l, 4.0, 1.55, 3.7, 1.0, (.10, .14, .11), .05, True); f.label(4.5, 2.9, .3, .26, .05, '40', '#222222', '#f2f2ee'); slut(h)
bagv_ = hm('38-40, baghuset', (547.9, 15.5), (541.9, 18.9), 4.6, 3.2, GUL); sadel(bagv_[0], bagv_[1], 0, bagv_[2], 0, 4.6, 3.2, 2.0, TRR, 's', GUL, .1); slut(bagv_[0])

# ---- no. 36: red brick, white bargeboards, a round window in the gable, a lower wing with a dormer
R36, R36D = B(.400, .125, .070), (.60, .60, .575); BUND[0] = R36D
h, q, L, F = hm('36', (543.2, 32.9), (536.2, 36.8), 9.0, 3.4, R36); f, r, b, l = F; G4 = mur(h, q, 0, 4.35, -.04, 9.0, 0, 5.8, R36); h.parts.pop(); sadel(h, q, 0, 4.35, -.04, 9.0, 5.8, 3.0, TRR, 'd', R36, .28, W); sadel(h, q, 4.3, L, 0, 9.0, 3.4, 3.3, TRR, 's', B(.52, .37, .17), .15); g = G4[0]; rende(f, 3.45)
for y in (g, f, r, l): y.rect(0, y.L, 0, .55, (.17, .165, .16), .03)
for c in (1.1, 2.9):
    for z0, z1 in ((1.0, 2.5), (4.0, 5.5)): win(g, c - .55, c + .55, z0, z1, 2, 2, W, R36D)
g.rect(.7, 3.3, 3.08, 3.5, R36D, .04); g.poly([(2.17 + .42 * math.cos(i * math.pi / 8), 7.25 + .42 * math.sin(i * math.pi / 8)) for i in range(16)], W, .05); g.poly([(2.17 + .32 * math.cos(i * math.pi / 8), 7.25 + .32 * math.sin(i * math.pi / 8)) for i in range(16)], GLASS, .07)
win(f, 5.1, 7.1, 1.0, 2.5, 3, 2, W, R36D); gkv(h, f, 5.9, 3.75, 1.7, 1.55, .7, 2.6, W, TRR, 1.3, 4.0, 5.2, 2, 2, -.3, W); O4.ror(h, q(2.2, 4.0), .03, 8.6, 11.0, (.35, .36, .37), 5); y = h.face(q(1.6, 4.0), q(2.8, 4.0)); [y.box(.1, 1.1, z, z + .03, (.35, .36, .37), .02, -.02) for z in (10.3, 10.6, 10.9)]; wn(r, (2.4, 6.2), ((1.1, 2.4),), 1.0, 2, 2, W); bagside(b, 1.0, 2.3); slut(h)
h, q, L, F = hm('36, bagfløjen', (536.3, 26.2), (532.1, 18.8), 2.8, 3.0, R36); sadel(h, q, 0, L, 0, 2.8, 3.0, 1.5, TRR, 's', R36, .1); wn(F[0], (1.8, 5.0), ((1.0, 2.1),), 1.0, 2, 2, W); slut(h)
h, q, L, F = hm('36, skuret', (531.7, 38.0), (528.5, 32.7), 2.9, 2.4, (.30, .30, .29)); fladt(h, F, 2.45, ZKG, FELT); slut(h)
plader('det lysegrå betonhegn', [(534.6, 37.5), (524.9, 43.0)], 1.9, (.45, .455, .45)); plk('trælågen ved hjørnehuset', [(524.8, 43.1), (523.5, 43.9)], 1.85, (.30, .20, .11))

# ---- west of Tværgade: the faded Nykøbing Pilsner wall, the red gate, the plastered wall with concrete posts and the garage
f = None; h = ny(N + 'den gamle Nykøbing Pilsner-reklame'); y = h.face((491.66, 64.33), (488.13, 57.97)); y.rect(.2, 6.4, 2.6, 7.6, (.335, .085, .060), .05); y.label(3.3, 6.5, 5.0, .95, .07, 'Nykøbing', '#d9c3a4', ''); y.label(3.3, 5.35, 4.6, .9, .07, 'Pilsner', '#d9c3a4', ''); y.rect(2.3, 4.3, 2.85, 4.75, (.58, .565, .52), .06); y.poly([(3.3 + .85 * math.cos(i * math.pi / 10), 3.8 + .62 * math.sin(i * math.pi / 10)) for i in range(20)], (.055, .16, .080), .07); y.poly([(3.3 + .6 * math.cos(i * math.pi / 10), 3.8 + .4 * math.sin(i * math.pi / 10)) for i in range(20)], (.50, .47, .36), .075); h.parts = [LineString([(491.5, 64.0), (488.4, 58.3)]).buffer(.05)]; slut(h)
plk('den røde port', [(491.4, 64.5), (488.9, 66.1)], 1.95, (.27, .050, .035)); plader('den pudsede mur ved garagen', [(488.8, 66.2), (482.6, 70.2)], 1.9, (.47, .455, .42), (.36, .355, .34), 1.9)
GAG = B(.390, .150, .085); h, F = rhx(N + 'garagen', [(477.1, 73.8), (470.2, 60.9), (473.0, 59.4), (474.2, 61.6), (477.9, 61.8), (482.5, 70.3)], 0, 2.8, GAG); fladt(h, F, 2.85, (.20, .20, .205), FELT); f = F[5]; g = F[0]
for a, b_ in ((.4, 2.75), (3.3, 5.65)): f.rect(a - .06, b_ + .06, .05, 2.42, (.28, .28, .27), .03); [f.rect(a + i * (b_ - a) / 2 + .02, a + (i + 1) * (b_ - a) / 2 - .02, .05, 2.36, (.030, .032, .035), .05) for i in (0, 1)]; [f.rect(a + .29 * i, a + .29 * i + .012, .05, 2.36, (.075, .078, .08), .055) for i in range(1, 8)]
g.rect(0, g.L, 0, 2.7, B(.56, .40, .17), .03); slut(h)

# ---- the weeping willow on the lawn
def grædepil(n, p, z, w, seed):
    R_ = random.Random(seed); h = ny(n); BK = (.120, .095, .070); O4.ror(h, p, .42, 0, 2.2, BK, 9); O4.ror(h, p, .33, 2.2, z * .62, BK, 8); r0 = w / 2
    for j in range(9):
        v = j * .7 + R_.uniform(-.2, .2); a, b_ = (p[0], p[1], z * .36 + .2 * (j % 3)), (p[0] + r0 * .62 * math.cos(v), p[1] + r0 * .62 * math.sin(v), z * .84); m = (-math.sin(v) * .11, math.cos(v) * .11)
        for s_ in ((m[0], m[1], 0), (0, 0, .11)): Q_ = [tuple(a[i] - s_[i] for i in range(3)), tuple(b_[i] - s_[i] * .5 for i in range(3)), tuple(b_[i] + s_[i] * .5 for i in range(3)), tuple(a[i] + s_[i] for i in range(3))]; h.quad(Q_, BK); h.quad(Q_[::-1], BK)
    for k in range(1000):
        v = R_.uniform(0, 2 * math.pi); u = math.sqrt(R_.uniform(.02, 1)); r_ = r0 * u * (.9 + .12 * math.sin(3 * v + seed)); top = z * (1 - .34 * u ** 2.4) * R_.uniform(.94, 1.03); bot = R_.uniform(.7, 2.6) if u > .72 else R_.uniform(.42, .7) * z; q0 = R_.choice((.65, .8, 1, 1.15, 1.35)); col = tuple(q0 * c for c in (.150, .170, .035)); wd = R_.uniform(.045, .11); tv = v + math.pi / 2 + R_.uniform(-.7, .7); K = 4; x, y = p[0] + r_ * math.cos(v), p[1] + r_ * math.sin(v)
        P = [(x + .28 * math.cos(v) * math.sin(math.pi * .5 * i / K) + R_.uniform(-.06, .06), y + .28 * math.sin(v) * math.sin(math.pi * .5 * i / K) + R_.uniform(-.06, .06), top + (bot - top) * i / K) for i in range(K + 1)]; W_ = (.8, 1, 1, .8, .2)
        for i in range(K): a, b_ = P[i], P[i + 1]; c, s_ = math.cos(tv), math.sin(tv); Q_ = [(b_[0] - c * wd * W_[i + 1], b_[1] - s_ * wd * W_[i + 1], b_[2]), (b_[0] + c * wd * W_[i + 1], b_[1] + s_ * wd * W_[i + 1], b_[2]), (a[0] + c * wd * W_[i], a[1] + s_ * wd * W_[i], a[2]), (a[0] - c * wd * W_[i], a[1] - s_ * wd * W_[i], a[2])]; h.quad(Q_, col); h.quad(Q_[::-1], tuple(.82 * c_ for c_ in col))
    h.parts = [Point(p).buffer(.45)]; slut(h)
grædepil(N + 'grædepilen', (459.5, 78.5), 9.5, 10.5, 16001)

# ---- the brick office behind the lawn
KO, KOS = B(.400, .150, .080), (.52, .50, .45); BUND[0] = KOS
h, q, L, F = hm('kontorbygningen bag plænen', (455.5, 58.8), (443.3, 66.7), 8.6, 7.6, KO); valm(h, q, 0, L, 0, 8.6, 7.6, 3.9, TRR, .4); K2 = mur(h, Q((434.5, 29.0), (449.8, 52.3)), 0, 27.9, 0, 12.2, 0, 7.6, KO); valm(h, Q((434.5, 29.0), (449.8, 52.3)), 0, 30.5, 0, 12.2, 7.6, 5.0, TRR, .4)
for y in (*F, *K2): y.rect(0, y.L, 0, .9, (.27, .265, .25), .03); y.box(-.05, y.L + .05, 7.35, 7.62, KOS, .22, 0); k = max(1, int((y.L - .8) / 2.9)); [win(y, c - .62, c + .62, z0, z1, 2, 2, W, KOS) for c in [y.L * (i + .5) / k for i in range(k)] for z0, z1 in ((1.5, 3.1), (4.7, 6.3))]; [y.window(c, .25, .75, .9, 2, 1, W, .06, .05) for c in [y.L * (i + .5) / k for i in range(k)]]
[gkv(h, K2[0], x, 7.75, 1.9, 1.2, .8, 2.4, W, TRR, 1.4, 7.95, 8.9, 2, 1, -.4, W) for x in (5, 11.5, 18)]; slut(h)

# ---- no. 30: brick villa with a curved Dutch gable
H30, H30S = B(.370, .130, .075), (.50, .47, .40); BUND[0] = H30S
h, q, L, F = hm('30', (446.0, 87.3), (438.0, 92.7), 11.2, 7.3, H30); f, r, b, l = F; sadel(h, q, 0, L, .2, 11.2, 7.3, 3.8, TRR, 'd', H30, .12)
silh(h, f, [(-.05, 7.2), (-.05, 7.9), (.6, 7.95), (1.05, 8.5), (1.5, 9.0), (2.35, 9.3), (2.4, 9.9), (2.6, 10.6), (3.0, 11.2), (3.6, 11.6), (4.25, 11.8), (4.3, 12.5)], H30, H30S)
for a, b_, c, d in ((1.7, 4.0, 2.5, 4.3), (6.2, 8.5, 5.5, 7.2)): win(f, a, b_, 2.4, 4.1, 4, 2, W, H30S); win(f, c, d, 5.7, 7.35, 3, 2, W, H30S); f.rect(a + .5, b_ - .5, .5, 1.0, GLASS, .05)
[y.rect(0, y.L, 0, 1.3, (.27, .265, .25), .03) for y in F]; f.box(-.03, f.L + .03, 4.75, 4.95, H30S, .07, 0); f.poly([(4.8 + .5 * math.cos(i * math.pi / 10), 10.0 + .68 * math.sin(i * math.pi / 10)) for i in range(20)], H30S, .05); f.poly([(4.8 + .36 * math.cos(i * math.pi / 10), 10.0 + .54 * math.sin(i * math.pi / 10)) for i in range(20)], GLASS, .07)
for y in (l, r): wn(y, (2.2, 5.4, 8.8), ((2.4, 4.0), (5.5, 6.9)), 1.15, 2, 2, W)
doer(r, 7.1, 1.3, 3.4, 1.0, (.14, .09, .055), .05, True) if 0 else None; bagside(b, 2.4, 3.9); skorst(h, f, 6.6, 7.0, 9.0, 12.2, H30, .7); slut(h)
h, q, L, F = hm('30, baghuset', (439.0, 77.4), (433.0, 78.1), 3.4, 3.0, H30) if 0 else (None,) * 4
plk('30, det mørke plankeværk', [(448.6, 88.5), (446.4, 85.0), (439.0, 74.0)], 1.7, (.050, .045, .042)); [NA.O4.busk(N + '30, kampestensbuskene %d' % i, (x, y), (x + .6, y - .4), 1.1, .7, (.10, .125, .05), 16010 + i, 300) for i, (x, y) in enumerate(((443.2, 91.4), (441.0, 93.0)))]
def sten_(n, P_): 
    h = ny(N + n)
    for i, (x, y, r_) in enumerate(P_):
        c = ((.30, .27, .25), (.34, .285, .25), (.25, .25, .25), (.36, .33, .30))[i % 4]; K = [[(x + r_ * k * (1 + .14 * math.sin(j * 2.3 + i)) * math.cos(i * 1.3 + math.pi * j / 4), y + r_ * k * math.sin(i * 1.3 + math.pi * j / 4), r_ * z) for j in range(8)] for k, z in ((1.05, 0), (1.3, .55), (1.0, 1.15), (.45, 1.45))]
        for A_, B_ in zip(K, K[1:]): [h.slope([A_[j], A_[(j + 1) % 8], B_[(j + 1) % 8], B_[j]], c) for j in range(8)]
        h.slope([K[3][j] for j in (0, 2, 4, 6)], c)
    h.parts = [Point(x, y).buffer(.15) for x, y, _ in P_]; slut(h)
sten_('30, kampestenene', [(447.6 - 1.15 * i, 89.9 + .78 * i, .24 + .06 * (i % 3)) for i in range(8)])

# ---- no. 28: brown-red flats, two bays rising through the roof, brick balconies, a drive-through at the west end
H28, H28S = B(.300, .105, .065), (.46, .44, .40); BUND[0] = (.30, .12, .08)
h, q, L, F = hm('28', (436.9, 93.2), (421.2, 103.5), 9.6, 7.65, H28); f, r, b, l = F; mansg(h, q, L, 9.6, 7.65, .9, 2.45, 2.1, ROD, H28); rende(f, 7.7)
for a, b_ in ((4.5, 8.2), (9.6, 13.3)): G4 = frontgavl(h, q, a, b_, -.35, 4.6, 10.1, 1.0, H28, ROD, W); g = G4[0]; [win(g, .55, g.L - .55, z0, z1, 4, 2, W) for z0, z1 in ((2.2, 3.6), (5.1, 6.8), (8.2, 9.8))]; g.rect(.9, g.L - .9, .5, 1.0, GLASS, .05)
for a, b_ in ((.5, 1.8), (2.6, 3.8), (14.3, 15.5), (16.5, 17.8)):
    for z0, z1 in ((2.2, 3.6), (5.1, 6.8)):
        if not (a > 16 and z0 < 3): win(f, a, b_, z0, z1, 2, 2, W)
    gkv(h, f, (a + b_) / 2, 7.9, 1.5, 1.7, .5, 1.8, W, ROD, 1.15, 8.1, 9.5, 2, 2, -.35, W)
for a, b_ in ((1.5, 4.4), (13.4, 16.1)):
    for z in (.9, 3.85, 6.95): f.box(a, b_, z, z + 1.15, H28, 1.15, 0); f.box(a - .05, b_ + .05, z + 1.15, z + 1.25, H28S, 1.2, 0); R_ = [f.p(a, z, 0), f.p(a, z, 1.15), f.p(b_, z, 1.15), f.p(b_, z, 0)]; h.quad(R_, H28S); h.quad(R_[::-1], H28S)
f.rect(8.25, 9.55, .1, 2.6, W, .05); doer(f, 8.9, .15, 2.45, 1.0, (.06, .10, .075), .07, True); [win(f, 8.45, 9.35, z0, z1, 2, 2, W) for z0, z1 in ((2.9, 3.6), (5.1, 6.5))]; f.rect(16.1, 18.75, 0, 2.9, (.030, .028, .027), .04); f.box(16.0, 18.79, 2.9, 3.1, H28S, .06, 0); b.rect(.05, 2.7, 0, 2.9, (.030, .028, .027), .04)
[y.rect(0, y.L, 0, 1.0, (.23, .225, .215), .02) for y in (l, r)]; bagside(b, 2.2, 3.6); bagside(b, 5.1, 6.6); skorst(h, f, 9.0, 4.8, 11.5, 13.3, H28, .9); slut(h)
O4.fence(N + '28, det hvide stakit', [(437.9, 94.8), (432.0, 98.9), (427.5, 102.2)], .85, (.56, .58, .54), .14, .07, 1.9); hk(N + '28, hækken', (436.4, 94.9), (430.6, 98.8), .9, 1.2, HAG, 16020); naal(N + '28, cypressen', (428.6, 100.9), 4.4, 1.3, (.035, .060, .030), 16021, .6)

# ---- no. 24: the brick villa of Danske Muslimer på Lolland Falster, with a steep gable
H24, TL = B(.360, .130, .075), (.115, .050, .045); BUND[0] = (.45, .42, .37)
h, q, L, F = hm('24, Danske Muslimer på Lolland Falster', (419.0, 104.9), (407.2, 111.9), 9.4, 5.7, H24); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.4, 5.7, 4.7, TL, 's', H24, .15); rende(f, 5.75); G4 = frontgavl(h, q, 2.9, 9.0, -.35, 4.7, 5.9, 5.6, H24, TL, (.30, .28, .25)); g = G4[0]; [y.rect(0, y.L, 0, 1.25, (.25, .245, .235), .03) for y in (*F, g)]
buet(f, 1.5, 2.6, 4.2, 1.5, 3, 2, W, .6); win(g, 1.5, 4.3, 2.2, 4.3, 5, 2, W); win(g, 1.85, 3.95, 6.0, 7.6, 4, 2, W); g.window(3.05, 9.0, 9.7, .6, 2, 1, W, .06, .05); win(f, 10.1, 11.6, 2.3, 4.2, 3, 2, W); [y.rect(a, a + .9, .4, .95, GLASS, .05) for y, a in ((f, 1.0), (g, 1.2), (g, 3.9), (f, 10.4))]
gkv(h, f, 9.95, 6.2, 1.7, 1.3, .7, 2.4, TL, TL, 1.3, 6.4, 7.4, 3, 1, -.7, W); wn(l, (2.2, 6.6), ((2.3, 4.0), (6.0, 7.3)), 1.2, 2, 2, W); wn(r, (2.2, 6.6), ((2.3, 4.0), (6.0, 7.3)), 1.2, 2, 2, W); doer(l, 4.5, 1.25, 3.4, 1.0, (.10, .07, .05), .05, True); bagside(b, 2.3, 3.8); skorst(h, f, 11.3, 4.7, 9.6, 11.9, H24, .8); slut(h, ('Danske Muslimer på Lolland Falster', 'kirke', 'place_of_worship', g.p(3, 0, 4)[:2]))
mu('24, teglmuren langs indkørslen', [(419.6, 106.3), (421.6, 109.2)], 1.3, B(.38, .14, .08), (.30, .12, .08)); sten_('24, kampestenene', [(418.3 - 1.9 * i, 110.5 + 1.25 * i, .22 + .07 * (i % 3)) for i in range(6)])
h = ny(N + '24, skiltet på plænen'); a, b_ = (415.2, 111.0), (413.7, 112.0); [O4.ror(h, p, .04, 0, 1.75, (.35, .36, .37), 6) for p in (a, b_)]
for y in (h.face(a, b_), h.face(b_, a)): y.rect(-.05, y.L + .05, .75, 1.7, HVB, .06); y.label(y.L / 2, 1.42, 1.6, .24, .07, 'Danske Muslimer', '#1d5a3a', ''); y.label(y.L / 2, 1.1, 1.6, .2, .07, 'på Lolland Falster', '#1d5a3a', '')
h.parts = [LineString([a, b_]).buffer(.05)]; slut(h)

# ---- no. 22: the grey villa with a zinc-topped middle bay
H22, H22S, ZT = (.455, .460, .445), (.60, .60, .575), (.27, .30, .31); BUND[0] = H22S
h, q, L, F = hm('22', (403.8, 115.7), (392.3, 123.3), 10.4, 4.9, H22); f, r, b, l = F; mansard(h, q, 0, L, 0, 10.4, 4.9, 1.0, 3.1, 1.6, TRR); rende(f, 4.95); G4 = mur(h, q, 4.0, 9.9, -.55, 4.5, 0, 9.0, H22); h.parts.pop(); h.parts.append(Polygon([q(4, -.55), q(9.9, -.55), q(9.9, .2), q(4, .2)])); g = G4[0]; K = 12
A_ = [(g.L * i / K, 9.0 + 1.9 * math.sin(math.pi * i / K) ** .8) for i in range(K + 1)]; g.poly([(0, 9.0), (g.L, 9.0)] + A_[1:-1][::-1], H22)
for (x1, z1), (x2, z2) in zip(A_, A_[1:]): h.slope([g.p(x1, z1 + .03, .28), g.p(x2, z2 + .03, .28), g.p(x2, z2 + .03, -5.6), g.p(x1, z1 + .03, -5.6)], ZT); g.poly([(x1, z1 - .16), (x2, z2 - .16), (x2, z2 + .03), (x1, z1 + .03)], H22S, .28)
[y.rect(0, y.L, 0, 1.5, (.30, .305, .30), .03) for y in (*F, g)]; [y.box(-.04, y.L + .04, z, z + .18, H22S, .1, 0) for y, z in ((g, 4.85), (g, 8.85), (f, 1.5))]
for a, b_ in ((.6, 1.8), (2.5, 3.7), (10.0, 11.2), (12.0, 13.1)): win(f, a, b_, 2.5, 4.4, 2, 2, W)
for a, b_ in ((.65, 1.45), (2.05, 2.95), (3.45, 4.25)): win(g, a, b_, 6.1, 7.5, 2, 2, W)
win(g, 1.95, 3.3, 9.35, 10.05, 3, 1, W); win(g, .5, 1.3, 2.5, 4.1, 2, 2, W); win(g, 4.7, 5.4, 2.5, 4.1, 2, 2, W); g.box(1.85, 4.15, 1.4, 4.45, H22S, .14, 0); bue(g, 3.0, 1.5, 4.2, 1.6, (.055, .06, .06), .75, .16); doer(g, 3.0, 1.5, 3.6, 1.15, (.16, .10, .06), .18, True)
for i in range(7): y = .3 * (7 - i); R_ = [g.p(2.0, 0, y)[:2], g.p(4.0, 0, y)[:2], g.p(4.0, 0, 0)[:2], g.p(2.0, 0, 0)[:2]]; h.block(R_[::-1], .21 * i, .21 * (i + 1), GRT, (.44, .445, .435))
h.parts.append(Polygon([g.p(2.0, 0, 2.1)[:2], g.p(4.0, 0, 2.1)[:2], g.p(4.0, 0, 0)[:2], g.p(2.0, 0, 0)[:2]])); [gkv(h, f, x, 5.4, 1.7, 1.6, .6, 2.0, W, TRR, 1.25, 5.65, 6.9, 2, 2, -.3, W) for x in (2.2, 11.7)]
wn(l, (2.2, 5.2, 8.2), ((2.5, 4.3),), 1.1, 2, 2, W); wn(r, (2.2, 5.2, 8.2), ((2.5, 4.3),), 1.1, 2, 2, W); bagside(b, 2.5, 4.0); [skorst(h, f, x, 6.5, 8.6, 11.3, B(.34, .11, .07), .7) for x in (3.2, 10.8)]; slut(h)
hk(N + '22, hækken øst', (405.6, 119.0), (399.9, 122.9), 1.0, 1.35, HAG, 16030); hk(N + '22, hækken vest', (397.4, 124.6), (392.8, 127.8), 1.0, 1.35, HAG, 16031)

# ---- no. 20: four floors of red-brown brick with two brick balconies, round the corner into Skolegade
H20, H20S = B(.330, .110, .070), (.44, .42, .38); BUND[0] = (.31, .12, .08)
h, q, L, F = hm('20', (385.2, 134.9), (366.7, 147.4), 9.3, 11.8, H20); f, r, b, l = F; E5 = mur(h, q, L - 1.0, L + 2.4, 1.3, 9.9, 0, 11.8, H20); w_ = E5[1]; valm(h, q, 0, L + 2.1, 0, 9.7, 11.8, 2.6, TRR, .4); AX = [1.25 + 2.83 * i for i in range(8)]; ET = ((2.6, 4.2), (5.9, 7.5), (9.1, 10.7))
[y.rect(0, y.L, 0, 1.5, (.24, .235, .225), .03) for y in (*F, E5[0], w_)]; [y.box(-.1, y.L + .1, 11.55, 11.85, H20S, .3, 0) for y in (f, w_, l, b)]
for i, x in enumerate(AX):
    if i == 5: f.rect(x - .8, x + .8, .5, 3.3, H20S, .04); doer(f, x, .7, 3.1, 1.15, (.07, .10, .085), .06, True); [win(f, x - .5, x + .5, z0, z1, 2, 2, W) for z0, z1 in ((4.3, 5.8), (7.5, 9.0))]; continue
    [win(f, x - .62, x + .62, z0, z1, 2, 2, W) for z0, z1 in ET]; f.rect(x - .5, x + .5, .5, 1.15, GLASS, .05)
for z in (4.85, 7.95): f.box(AX[2] - 1.0, AX[3] + 1.0, z, z + 1.2, H20, 1.2, 0); f.box(AX[2] - 1.05, AX[3] + 1.05, z + 1.2, z + 1.3, H20S, 1.25, 0); R_ = [f.p(AX[2] - 1, z, 0), f.p(AX[2] - 1, z, 1.2), f.p(AX[3] + 1, z, 1.2), f.p(AX[3] + 1, z, 0)]; h.quad(R_, H20S); h.quad(R_[::-1], H20S)
[win(w_, x - .55, x + .55, z0, z1, 2, 2, W) for x in (1.5, 4.3, 7.1) for z0, z1 in ET]; wn(l, (2.6, 6.6), ET, 1.1, 2, 2, W); bagside(b, 2.6, 4.1); bagside(b, 5.9, 7.4); bagside(b, 9.1, 10.6); [skorst(h, f, x, 4.8, 13.4, 15.2, H20, .9) for x in (5.0, 16.5)]; f.label(AX[5], 3.5, .4, .3, .06, '20', '#222222', '#f2f2ee'); slut(h)
hk(N + '20, hækken ved gavlen', (390.9, 132.0), (386.6, 134.9), .9, 1.5, HAG, 16040); jern_ = O4.fence(N + '20, lågen', [(392.6, 125.9), (386.0, 130.6)], 1.3, (.04, .045, .045), .13, .022, 2.4)

# ---- Skolegade 35: the bent north end of the flats, with a passage through the ground floor
H35, H35S = B(.340, .110, .070), (.28, .12, .09); BUND[0] = H35S
h, F = rhx(N + 'Skolegade 35, den bøjede ende', [(347.4, 157.6), (349.6, 153.0), (358.2, 153.05), (358.4, 155.6), (355.7, 165.5), (346.0, 162.6)], 0, 11.6, H35); fladt(h, F, 11.65, DARK, FELT); f = F[3]; g = F[4]
[y.rect(0, y.L, 0, .7, (.30, .28, .27), .02) for y in (f, g)]; f.rect(6.6, 9.6, 0, 2.9, (.030, .028, .027), .04); [win(f, a, b_, z0, z1, n, 1, W) for a, b_, n in ((1.0, 2.9, 3), (4.3, 5.5, 2), (7.2, 9.1, 3)) for z0, z1 in ((1.2, 2.6), (3.9, 5.4), (6.7, 8.2), (9.5, 11.0)) if not (a > 7 and z0 < 2)]
g.poly([(0, 11.6), (g.L, 11.6), (g.L * .5, 13.3)], H35) if 0 else None; wn(F[5], (1.6,), ((1.2, 2.6), (3.9, 5.4), (6.7, 8.2)), 1.2, 2, 1, W); slut(h)

# ---- nos. 16-18: low white double house with a parapet wall through the roof
HV16, SO16 = (.640, .640, .610), (.045, .047, .05); BUND[0] = (.48, .48, .46)
h, q, L, F = hm('16-18', (355.5, 166.0), (346.7, 180.0), 9.6, 3.7, HV16); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.6, 3.7, 3.9, TRR, 's', HV16, .2); rende(f, 3.75); [y.rect(0, y.L, 0, .5, SO16, .03) for y in F]
y = h.face(q(9.9, 0), q(9.9, 9.6)); [(y_.poly([(-.15 if k else 0, 3.5), (9.6, 3.5), (4.8, 8.0)], HV16, .13)) for k, y_ in ((0, y), (0, h.face(q(9.9, 9.6), q(9.9, 0))))]; h.slope([(*q(9.77, -.1), 3.72), (*q(10.03, -.1), 3.72), (*q(10.03, 4.8), 8.02), (*q(9.77, 4.8), 8.02)], ZT); h.slope([(*q(9.77, 9.7), 3.72), (*q(10.03, 9.7), 3.72), (*q(10.03, 4.8), 8.02), (*q(9.77, 4.8), 8.02)], ZT)
f.rect(.65, 2.35, .05, 2.25, (.16, .165, .17), .05); [f.rect(.65 + .17 * i, .662 + .17 * i, .05, 2.25, (.08, .082, .085), .055) for i in range(1, 10)]; [win(f, a, b_, 1.0, 2.65, 2, 3, W) for a, b_ in ((3.7, 4.75), (5.95, 7.0), (12.4, 13.5), (14.4, 15.5))]; doer(f, 8.5, .15, 2.35, .95, W, .05, True); doer(f, 10.75, .15, 2.35, .9, (.035, .085, .060), .05, True)
[gkv(h, f, x, 4.0, 1.75, 1.35, .6, 2.6, W, TRR, 1.35, 4.2, 5.3, 2, 2, -.35, W) for x in (5.1, 13.9)]; [lys(h, f, x, 3.7, 3.9, 4.8, .45) for x in (2.6, 7.8, 11.6)]; [skorst(h, f, x, 4.8, 7.0, 8.5, B(.34, .11, .07), .65) for x in (7.2, 12.4)]; bagside(b, 1.0, 2.3); wn(r, (2.6, 6.8), ((1.0, 2.4), (4.3, 5.4)), 1.0, 2, 2, W); slut(h)
[busk('18, busken %d' % i, f.p(x, 0, .75)[:2], 1.0, z, c, 16050 + i) for i, (x, z, c) in enumerate(((3.1, 1.3, (.060, .085, .030)), (7.5, .9, (.12, .10, .045)), (11.9, 1.1, (.060, .085, .030))))]
GR6 = (.33, .345, .35); h, q, L, F = hm('garagen med grå brædder', (346.1, 180.3), (342.5, 183.1), 6.5, 2.75, GR6); fladt(h, F, 2.8, (.50, .50, .48), FELT); [[y.rect(0, y.L, .2 * i, .2 * i + .02, (.20, .21, .215), .012) for i in range(1, 14)] for y in F]; f = F[0]; f.rect(1.2, 3.7, .05, 2.15, HVB, .05); [f.rect(1.2, 3.7, .05 + .42 * i, .07 + .42 * i, (.45, .45, .44), .055) for i in range(1, 5)]; slut(h)
GU6 = (.560, .430, .220); h, q, L, F = hm('den gule garage', (342.3, 183.3), (339.0, 186.2), 7.0, 2.7, GU6); sadel(h, q, 0, L, 0, 7.0, 2.7, 1.5, TRR, 'd', GU6, .2); f = F[0]; f.rect(.8, 3.5, .05, 2.2, (.09, .095, .10), .05); [f.rect(.8, 3.5, .05 + .18 * i, .065 + .18 * i, (.045, .047, .05), .055) for i in range(1, 12)]; slut(h)
plk('børnehavens plankeværk', [(338.8, 186.5), (334.5, 190.2), (317.9, 204.3), (309.5, 210.6), (302.8, 215.3)], 1.9, (.165, .190, .135))

# ---- the kindergarten's playground behind the fence
naal(N + 'børnehavens gran', (322.5, 194.0), 9.0, 4.6, (.030, .052, .028), 16060, .8, 12)
h = ny(N + 'børnehavens legehus'); q = Q((331.5, 187.5), (329.4, 189.3)); F = mur(h, q, 0, 2.77, 0, 2.2, 0, 1.6, (.30, .065, .045)); sadel(h, q, 0, 2.77, 0, 2.2, 1.6, .9, (.05, .05, .055), 's', (.30, .065, .045), .2); F[2].rect(.9, 1.8, .05, 1.35, (.05, .05, .05), .03); slut(h)
h = ny(N + 'børnehavens rutsjebane'); O4.ror(h, (315.0, 192.0), .06, 0, 2.2, (.35, .25, .14), 6); O4.ror(h, (316.3, 192.0), .06, 0, 2.2, (.35, .25, .14), 6); h.block([(315.0, 191.4), (316.3, 191.4), (316.3, 192.6), (315.0, 192.6)], 1.3, 1.4, (.35, .25, .14)); S_ = [(315.3, 191.4, 1.4), (316.0, 191.4, 1.4), (316.0, 188.6, .25), (315.3, 188.6, .25)]; h.quad(S_, (.50, .05, .04)); h.quad(S_[::-1], (.50, .05, .04)); h.parts = [Polygon([(315, 188.6), (316.3, 188.6), (316.3, 192.6), (315, 192.6)])]; slut(h)

# ---- planted beds between the road and the pavement, lamps, cabinet
def bed(n, s0, s1, o0, o1, seed):
    R_ = random.Random(seed); h = ny(N + n); R = [sp(s0, o0), sp(s1, o0), sp(s1, o1), sp(s0, o1)]; h.block(R, 0, .09, (.36, .355, .335), (.085, .070, .050)); k = int((s1 - s0) / .34)
    for i in range(k):
        for o in (o0 + .32, (o0 + o1) / 2, o1 - .32):
            x, y = sp(s0 + .3 + (s1 - s0 - .6) * (i + R_.uniform(0, 1)) / k, o + R_.uniform(-.15, .15)); g_ = R_.random(); hh, c = (R_.uniform(.5, .85), (.33, .29, .12)) if g_ < .35 else ((R_.uniform(.25, .4), (.20, .075, .13)) if g_ < .6 else (R_.uniform(.25, .45), (.075, .105, .035)))
            for j in range(9):                                                            # single blades leaning outwards
                v = R_.uniform(0, 2 * math.pi); d_ = R_.uniform(.02, .12); w_ = .018 if g_ < .35 else .035; l_ = hh * R_.uniform(.25, .5); c2 = tuple(R_.uniform(.7, 1.35) * u for u in c); m = (-math.sin(v) * w_, math.cos(v) * w_); u = (math.cos(v), math.sin(v)); P0 = (x + u[0] * d_, y + u[1] * d_); P1 = (P0[0] + u[0] * l_, P0[1] + u[1] * l_); z1 = hh * R_.uniform(.75, 1.05)
                Q_ = [(P0[0] - m[0], P0[1] - m[1], .08), (P0[0] + m[0], P0[1] + m[1], .08), (P1[0] + m[0] * .3, P1[1] + m[1] * .3, z1), (P1[0] - m[0] * .3, P1[1] - m[1] * .3, z1)]; h.quad(Q_, c2); h.quad(Q_[::-1], c2)
    h.parts = [Polygon(R)]; slut(h)
def so(p):                                                                                # metres along the south line for a map point
    G_ = LineString(SYD); return G_.project(Point(p))
BEDE = [(so(a), so(b_)) for a, b_ in (((443, 97), (436, 103)), ((432, 106), (424.5, 112)), ((408, 121), (402, 127)), ((398, 130), (391, 136)), ((386, 141), (378, 148)))]; [bed('bedet %d' % i, a, b_, 4.0, 5.3, 16070 + i) for i, (a, b_) in enumerate(BEDE)]
skab('skabet ved den hvide lygte', (456.9, 86.6, .7, 1.1))

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (615805748, 615806430, 615804094, 615805509, 615804164, 553338660, 615807875, 615806649, 615805194, 615805605, 553338667, 553338666, 615804463)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
GRA_ = (132, 127, 117); PAVED = [(Polygon([(571.5, 18.5), (569.4, 16.3), (561.2, 21.0), (557.8, 23.7), (543.5, 32.4), (536.2, 36.8), (523.7, 44.2), (526, 48.4), (546, 36.6)]), GRA_), (Polygon([(504.7, 56.0), (491.7, 64.5), (482.5, 70.4), (477.1, 73.9), (479.5, 78.5), (508, 60.2)]), GRA_), (Polygon([(447.6, 87.0), (438.6, 93.2), (441.2, 99.4), (450.3, 92.8)]), (140, 132, 120)), (Polygon([(421.9, 102.2), (417.2, 95.5), (414.6, 97.5), (419.8, 104.9), (421.6, 109.2), (424.8, 111.6), (427.0, 109.6)]), (120, 117, 111)), (Polygon([(386.6, 135.6), (366.0, 149.0), (369.0, 153.8), (389.0, 139.4)]), GRA_), (Polygon([(358.6, 155.6), (355.7, 166.0), (346.7, 180.2), (338.8, 186.6), (341.5, 189.5), (361.2, 171.5)]), GRA_), (Polygon([(534.6, 37.5), (536.2, 36.8), (530.0, 24.0), (528.0, 25.0)]), (126, 122, 114))]
LAWNS = []; TREES = {}; NYTRAE = [(440.5, 70.0, .9), (326.0, 181.0, .8), (311.0, 198.0, .9), (334.0, 176.0, .7), (467.0, 79.5, .8)]; ART = [(467.0, 79.5, 0, 1)]; SKILTE = []; KLASSE = {}
_ST = Polygon([sp(s, 3.2) for s in range(0, 375, 3)] + [sp(s, 7.6) for s in range(372, -1, -3)]).buffer(0)
for h in HOUSES:                                                                         # keep the collision grid off the pavement
    P = []
    for g in h.parts:
        if g.area < .25 or not g.intersects(_ST.buffer(.5)) or 'bedet' in h.name: P.append(g); continue
        d = g.difference(_ST.buffer(.55)); P += [x for x in getattr(d, 'geoms', [d]) if x.geom_type == 'Polygon' and x.area > .01]
    h.parts = P or h.parts
