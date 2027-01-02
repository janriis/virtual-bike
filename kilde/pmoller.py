# Poul Martin Møllersvej from Nørre Boulevard to the junction with Niels Hemmingsens Vej: the family centre 1B Væksthuset and its garage, 1C Nøglehuset, hedges, fences and trees on the north-west side; the scouts' hut, the sports hall, the stadium's service road, the welcome sign and CM Arena's car park with its birches, boulders and grass strips on the south-east side.
# Seen on Street View September 2025 along the whole street. Guessed: backs, courtyards and far wings of 1B and 1C, the sports hall's south and east parts, the back of the scouts' hut, what stands behind the hedges.
# vp(s, o) = metres from Nørre Boulevard along the bent OSM line, o > 0 = SOUTH-EAST; J(x, y) lets a helper that wants (s, o) take map metres. The centre line was moved .9 m north-west in by_osm.json: kerbs at o -4.5 and 2.7.
import hemming, sys
globals().update({k: v for k, v in vars(hemming).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); k0 = len(S3); random.seed(153); N = 'Poul Martin Møllersvej '
V = [(343, 426), (360, 432), (401, 449), (419, 459), (436, 472), (450, 487), (459, 501), (475, 524), (485, 539), (542, 625), (562, 652), (584, 679), (597, 695)]; S_ = [0]
for a, b_ in zip(V, V[1:]): S_.append(S_[-1] + math.dist(a, b_))
VS = S_[1:-1]; L_ = S_[-1]; U_ = (1.0, 0.0)
def _u(i): a, b_ = V[i], V[i + 1]; d = math.dist(a, b_); return ((b_[0] - a[0]) / d, (b_[1] - a[1]) / d)
def vp(s, o):
    if s >= 1000: return (s - 1000, o)                                                                     # map metres, see J
    i = max(i for i in range(len(V) - 1) if s >= S_[i] - .01 or i == 0); u = _u(i); d = s - S_[i]; k = 1
    if i and abs(d) < .02: w = _u(i - 1); m = (u[0] + w[0], u[1] + w[1]); l = math.hypot(*m); m = (m[0] / l, m[1] / l); k = 1 / (m[0] * u[0] + m[1] * u[1]); return (V[i][0] + m[1] * o * k, V[i][1] - m[0] * o * k)
    return (V[i][0] + u[0] * d + u[1] * o, V[i][1] + u[1] * d - u[0] * o)
pt = vp
def J(x, y): return (x + 1000, y)
def so(p): L = LineString(V); s = L.project(Point(p)); i = max(i for i in range(len(V) - 1) if s >= S_[i] - .01 or i == 0); u = _u(i); return s, (p[0] - V[i][0]) * u[1] - (p[1] - V[i][1]) * u[0]
def led(s0, s1): return [s0] + [v for v in VS if s0 + .6 < v < s1 - .6] + [s1]
def baand(a, b_, o): return [vp(s, o) for s in led(a, b_)]
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kv kl _P M skab'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx busk plader silh grædepil'); _om(sys.modules['tvaer'], 'hm'); _om(E3, 'ccw staak sten'); _om(sys.modules['tesdorpf'], 'liste brev'); _om(nbouley, 'sok trin'); _om(moelle, 'plan_')
_om(thorsen, 'vg kae bag side bue_ tag fri'); _om(thorsen2, 'frontgavl tand ind hh hv_ kant_ pil_ kasse hegn flade sten_klods'); _om(ingemann, 'S E'); _om(nbouley3, 'ryk_ind')
_om(hpjens, 'R_ flad side_ gran vskilt skur'); _om(nielsen, 'slutp rk skabt'); _om(hemming, 'kant2 hjul spand hvp rund cyk mot')
def lam(i, p, z=7.0): s, o = so(p); q_ = vp(s, 0); d = math.dist(p, q_); staak(i, p, ((q_[0] - p[0]) / d, (q_[1] - p[1]) / d), z, 1.0)
def kar(y, a):                                                                                             # metres along wall y counted from the end at a
    f = math.dist(y.p(0, 0, 0)[:2], a) > 2; return lambda w: y.L - w if f else w
def vin(y, A, B, *r): a, b_ = sorted((A, B)); y.window((a + b_) / 2, r[0], r[1], b_ - a, r[2], 1, r[3], .07, .03)
PAN = (.40, .45, .475); RST = (.105, .026, .026); GRT = (.30, .29, .27); GRTM = (.215, .207, .19); SOKM = (.20, .19, .175); HYG = (.072, .098, .032); HYM = (.050, .074, .028); RBRUN = (.115, .060, .030)
SKO = [(.058, .084, .030), (.072, .098, .034), (.046, .068, .028), (.085, .100, .036)]

_busk = busk
def busk(n, p, w, z, c, s):                                                                                # big thickets: a dark, lumpy core under a coat of broad leaves turned every way (the plain bush looks like a cut stone at this size)
    if w < 2.15: return _busk(n, p, w, z, c, s)
    Q = random.Random(s); h = ny(N + n); m = 8; T = [(0, .60), (.2, .96), (.48, 1), (.74, .80), (.93, .42), (1, .05)]; K = []; o_ = Q.uniform(0, 1); J_ = [[Q.uniform(.78, 1.16) for _ in range(m)] for _ in T]; r_ = w * .54
    for e, (v, u) in enumerate(T): K.append([(p[0] + r_ * u * J_[e][j] * math.cos(2 * math.pi * j / m + o_), p[1] + r_ * u * J_[e][j] * math.sin(2 * math.pi * j / m + o_), z * v * (Q.uniform(.9, 1.1) if 0 < e < 5 else 1)) for j in range(m)])
    for e, (g, d) in enumerate(zip(K, K[1:])): [h.quad([g[j], g[(j + 1) % m], d[(j + 1) % m], d[j]], tuple((.42 + .09 * e) * v for v in c)) for j in range(m)]
    for _ in range(int(min(560, 60 * w * z))):
        e, j = Q.choices(range(5), (20, 28, 26, 18, 8))[0], Q.randrange(m); a, b_, q = Q.random(), Q.random(), K; P = [K[e][j], K[e][(j + 1) % m], K[e + 1][(j + 1) % m], K[e + 1][j]]; x = [sum(f * t[i] for f, t in zip(((1 - a) * (1 - b_), a * (1 - b_), a * b_, (1 - a) * b_), P)) for i in range(3)]
        u = math.atan2(x[1] - p[1], x[0] - p[0]); k = Q.uniform(.01, .17); x[0] += k * math.cos(u); x[1] += k * math.sin(u); x[2] = max(.12, x[2] + Q.uniform(-.05, .16)); t = Q.uniform(0, math.pi); l = Q.uniform(.09, .19); wd = l * Q.uniform(.45, .75); tl = Q.uniform(-.5, 1.0)
        A = (-math.sin(u), math.cos(u), 0); B_ = (-math.cos(u) * math.sin(tl), -math.sin(u) * math.sin(tl), math.cos(tl)); E1 = [math.cos(t) * A[i] + math.sin(t) * B_[i] for i in range(3)]; E2 = [-math.sin(t) * A[i] + math.cos(t) * B_[i] for i in range(3)]
        R = [tuple(x[i] + f * l * E1[i] + g * wd * E2[i] for i in range(3)) for f, g in ((-1, 0), (0, -1), (1, 0), (0, 1))]; f = Q.choice((.62, .85, 1.1, 1.35, 1.7)) * (.8 + .3 * x[2] / z); c_ = tuple(f * v for v in c); h.quad(R, c_); h.quad(R[::-1], c_)
    h.parts = [Point(p).buffer(w * .4)]; slut(h)
# ================= north-west side
# ---- the grey board fence on the corner, with what grows behind it
HC = [J(361.0, 441.0), J(376.5, 448.0), J(392.0, 455.0)]; h = ny(N + 'hjørnet, det grå hegn')
for a, c in zip(HC, HC[1:]):
    A, Z = vp(*a), vp(*c); m = round(math.dist(A, Z) / 1.9)
    for y in (h.face(A, Z), h.face(Z, A)): y.rect(0, y.L, .05, 1.72, (.10, .095, .088), 0); [y.box(0, y.L, .1 + .2 * k, .27 + .2 * k, tuple(v * (.9 + .05 * ((k * 3) % 5)) for v in GRT), .025, 0) for k in range(8)]; [y.box(y.L * i / m - .06, y.L * i / m + .06, 0, 1.82, (.33, .325, .31), .07, -.02) for i in range(m + 1)]
slutp(h, *HC, b=.08)
for i, (x, y_, w, z, c) in enumerate(((363, 444.6, 3.4, 3.2, 0), (367.5, 446.5, 3.0, 2.6, 1), (371, 449.2, 3.6, 3.6, 2), (380, 452.8, 3.8, 3.4, 0), (384.5, 454.6, 3.2, 2.9, 3), (389.5, 456.8, 3.4, 3.3, 1))): busk('hjørnet, busk %d' % i, (x, y_), w, z, SKO[c], 19070 + i)
gran(N + 'hjørnet, den store gran' if 0 else 'hjørnet, den store gran', (375.5, 455.0), 10.5, 6.0, (.046, .068, .030), 19078, .8, 16, .8)
# ---- wire fence on green posts, the lawn with its low gate, thickets with hawthorn
TG = [J(393.5, 455.8), J(404.5, 460.7)]; h = ny(N + 'trådhegnet'); rk(h, *TG, 1.3, (.060, .095, .055), 2.2, .05); slutp(h, *TG, b=.05)
[busk('hasselbusk %d' % i, p, w, z, SKO[i % 4], 19080 + i) for i, (p, w, z) in enumerate((((396.0, 459.3), 3.2, 3.6), ((400.0, 461.2), 3.6, 4.2), ((403.6, 462.8), 2.6, 3.0)))]
h = ny(N + 'den lave låge'); rk(h, (70.5, -12.2), (77.6, -12.8), .95, (.12, .125, .12), 1.8, .04); slutp(h, (70.5, -12.2), (77.6, -12.8), b=.05)
for i in range(13): s = 81 + 3.1 * i; busk('krattet %d' % i, vp(s, -11.4 - .5 * (i % 3)), 3.4 + .3 * (i % 2), 2.6 + .5 * ((i * 2) % 4), (RBRUN if i in (4, 8) else SKO[i % 4]), 19085 + i)
busk('rund busk 0', (427.6, 476.8), 1.5, 1.35, HYG, 19100); busk('rund busk 1', (438.6, 489.4), 1.6, 1.4, HYG, 19101)
[busk('krattet under fyrrene %d' % i, vp(118 + 3.2 * i, -11.6 - .4 * (i % 2)), 3.0, 1.9 + .35 * (i % 3), SKO[(i + 1) % 4], 19102 + i) for i in range(6)]
SK_ = [J(435.6, 509.2), J(437.3, 512.2), J(440.0, 510.6), J(438.3, 507.6)]; h, F = rhx(N + '1B, det grå skur', R_(*SK_), 0, 2.2, GRT); plan_(h, [y.a for y in F], 2.24, FELT); [[y.rect(x, x + .025, .05, 2.15, (.12, .115, .105), .012) for x in [.15 * i for i in range(1, int(y.L / .15))]] for y in F]; slut(h)

# ---- 1B Væksthuset and 1C Nøglehuset: low yellow-brick atrium houses, flat roofs with a white edge over a red band
def atrium(n, M, GD, a, c, FR, EX=()):
    h, F = flad(n, [J(*p) for p in M], 0, 3.55, GULF, FELT, None); kant2(F, 3.55); plan_(h, ccw(list(GD)), 3.62, (.27, .26, .21)); y = side_(F, J(*a), J(*c)); W = kar(y, a); y.rect(.3, y.L - .3, 1.45, 3.05, PAN, .03); y.box(.25, y.L - .25, 1.36, 1.46, LIS, .09, 0)
    for u, v in FR: vin(y, W(u), W(v), 1.5, 3.02, 3 if v - u > 2.1 else 2, HVID); [y.box(W(t) - .07, W(t) + .07, 1.45, 3.05, RST, .10, 0) for t in (u, v)]
    for g in F:
        if g is y: continue
        if g.L > 7: k = int((g.L - 1) / 3.6); g.rect(.5, g.L - .5, 1.3, 2.95, PAN, .02); [(vin(g, .5 + (g.L - 1) * (i + .22) / k, .5 + (g.L - 1) * (i + .78) / k, 1.35, 2.92, 2, HVID), g.box(.5 + (g.L - 1) * i / k - .06, .5 + (g.L - 1) * i / k + .06, 1.3, 2.95, RST, .08, 0)) for i in range(k)]
        elif g.L > 3.6: vin(g, g.L / 2 - .9, g.L / 2 + .9, 1.35, 2.92, 2, HVID)
    for x, w, n_ in EX: doer(y, W(x), 0, 2.3, w, HVID, .05, True)
    for u, v in zip(list(GD), list(GD)[1:] + list(GD)[:1]): g = h.face(v, u); g.rect(0, g.L, 3.6, 3.75, HVK, .02)
    return h, F, y, W
MB = ((428.5, 525.6), (431.6, 530.9), (431.1, 531.2), (437.0, 541.2), (435.7, 542.0), (441.9, 552.5), (447.4, 549.3), (448.6, 551.2), (459.6, 544.8), (458.4, 542.9), (461.4, 541.1), (449.3, 520.6), (447.6, 521.6), (445.3, 517.6), (440.8, 520.2), (440.0, 518.8), (439.1, 519.3), (438.5, 518.3), (431.3, 522.5), (431.9, 523.6))
h, F, y, W = atrium('1B, Væksthuset', MB, ((441.7, 539.5), (448.4, 535.6), (442.3, 525.2), (435.6, 529.1)), (449.3, 520.6), (461.4, 541.1), ((1.1, 2.9), (4.6, 7.0), (8.9, 12.4), (14.8, 16.65), (18.6, 20.4), (22.2, 23.5)))
for w in (3.6, 10.6, 17.6): O4.ror(h, y.p(W(w), 0, .22)[:2], .055, 0, .75, (.03, .12, .34), 8)
slut(h)
MC = ((456.9, 567.1), (460.1, 572.5), (459.5, 572.8), (465.5, 582.8), (464.1, 583.6), (470.3, 594.1), (475.9, 590.9), (477.0, 592.8), (488.0, 586.4), (486.9, 584.4), (489.9, 582.7), (477.7, 562.2), (476.1, 563.1), (473.8, 559.2), (469.3, 561.8), (468.4, 560.4), (467.6, 560.9), (467.0, 559.8), (459.7, 564.0), (460.4, 565.1))
h, F, y, W = atrium('1C, Nøglehuset', MC, ((470.0, 581.1), (476.6, 577.3), (470.4, 566.7), (463.7, 570.6)), (477.7, 562.2), (489.9, 582.7), ((1.1, 2.9), (4.6, 7.0), (8.9, 12.4), (14.8, 16.65), (18.6, 20.4), (22.2, 23.5))); slut(h)
# brick wall with the house number, and the garage
def mur1(n, a, c, z): h = ny(N + n); O4.bar(h, a, c, .30, z, GULF, LIS); h.parts = [LineString([a, c]).buffer(.15)]; return h, h.face(a, c), h.face(c, a)
h, y, y2 = mur1('1B, muren ved indgangen', (459.9, 544.7), (463.2, 543.0), 2.05); y = max((y, y2), key=lambda y: y.p(1, 0, 1)[0] - y.p(1, 0, 0)[0]); y.rect(1.2, 1.95, 1.25, 1.75, HVT, .17); y.label(1.58, 1.5, .6, .36, .185, '1B', '#2f3a33', ''); y.box(2.5, 2.65, 1.5, 1.75, SRT, .26, .15); slut(h)
GA = ((463.0, 542.8), (467.9, 550.6), (470.3, 549.1), (469.1, 547.1), (475.2, 543.4), (472.5, 539.1)); GRH = (.50, .50, .485); h, F = rhx(N + '1B, garagen', R_(*[J(*p) for p in GA]), 0, 3.0, GRH); plan_(h, [y.a for y in F], 3.02, FELT)
for y in F: y.box(-.05, y.L + .05, 2.52, 3.08, HVT, .10, 0); [y.rect(x, x + .025, .05, 2.5, (.33, .33, .32), .01) for x in [.16 * i for i in range(1, int(y.L / .16))]]
y = side_(F, J(475.2, 543.4), J(472.5, 539.1)); y.rect(1.0, 3.9, 0, 2.3, (.62, .62, .61), .04); [y.rect(1.02, 3.88, z, z + .03, (.42, .42, .42), .05) for z in (.55, 1.1, 1.65)]; slut(h)
MT = [(493.8, 582.7), (491.3, 584.2), (494.7, 589.8), (491.4, 591.8), (492.7, 593.9), (498.5, 590.4)]; h, F = rhx(N + '1C, udhuset', R_(*[J(*p) for p in MT]), 0, 2.5, GULF); plan_(h, [y.a for y in F], 2.54, FELT); [y.box(-.05, y.L + .05, 2.28, 2.6, HVT, .08, 0) for y in F]; y = side_(F, J(493.8, 582.7), J(498.5, 590.4)); [doer(y, x, .05, 2.1, .95, GRPA, .04) for x in (2.6, 6.4)]; slut(h)
# the arched signs at the kerb
OLV = '#5d6130'
def bueskilt(n, A, Z, nr, L):
    h = ny(N + n); [O4.ror(h, p, .045, 0, 1.45, HVT, 7) for p in (A, Z)]
    for y in (h.face(A, Z), h.face(Z, A)):
        m = y.L / 2; y.poly([(0, .30), (y.L, .30), (y.L, 1.35)] + [(m + m * math.cos(math.pi * i / 10), 1.35 + .42 * math.sin(math.pi * i / 10)) for i in range(1, 10)] + [(0, 1.35)], HVT, .05); y.label(m, 1.56, .36, .28, .07, nr, OLV, ''); y.rect(.1, y.L - .1, .56, .58, (.11, .12, .045), .065)
        [y.label(m, 1.29 - .145 * i, y.L * .86, .115 if i else .15, .07, t, '#33382c', '') for i, t in enumerate(L)]; y.label(m, .43, y.L * .5, .15, .07, 'FFIB', OLV, '')
    h.parts = [LineString([A, Z]).buffer(.05)]; slut(h)
bueskilt('1B, skiltet', (472.7, 535.6), (473.25, 536.45), '1B', ('VÆKSTHUSET', 'FAMILIE/UNGEKONSULENTER', 'SUNDHEDSPLEJERSKER', 'PSYKOLOGER')); bueskilt('1C, skiltet', (484.75, 553.2), (485.3, 554.05), '1C', ('NØGLEHUSET',))
# planting along the two houses
TAX = (.036, .054, .024); busk('1B, den runde taks, kernen', (458.0, 521.0), 3.0, 3.4, tuple(.7 * v for v in TAX), 19110); gran('1B, den runde taks', (458.0, 521.0), 4.4, 4.6, TAX, 19111, .1, 20, .42, .05)
[hk(N + '1B, firkantet hæk %d' % i, vp(a, o), vp(c, o), 1.3, z, HYG if i % 2 else HYM, 517 + i) for i, (a, c, o, z) in enumerate(((157.5, 161.0, -11.0, 1.25), (162.6, 166.2, -10.8, 1.3), (168.0, 171.6, -10.6, 1.25)))]
hk(N + '1B, hækblokken', (467.2, 534.0), (470.6, 535.9), 2.6, 1.35, HYG, 521); [gran('1B, søjlecypres %d' % i, p, 4.2, 1.1, (.046, .068, .032), 19112 + i, .1, 16, .5, .08) for i, p in enumerate(((453.9, 551.6), (453.2, 554.4)))]
[hk(N + '1C, hækken %d' % i, vp(a, o), vp(c, o), 1.3, z, HYG if i % 2 else HYM, 522 + i) for i, (a, c, o, z) in enumerate(((200.5, 206.5, -9.3, 1.3), (208.0, 214.0, -9.3, 1.25), (215.5, 222.0, -9.6, 1.3)))]
busk('1C, den tætte busk', (481.6, 565.6), 2.2, 2.4, HYM, 19120)
[busk('klippet busk %d' % i, p, 1.7, 1.3, HYG, 19125 + i) for i, p in enumerate(((497.0, 577.0), (503.0, 583.4), (510.1, 594.8)))]
RH = [J(503.0, 587.8), J(511.0, 599.0), J(519.0, 610.5), J(526.0, 621.0)]; h = ny(N + 'trådhegnet med rønnene'); [rk(h, a, c, 1.1, (.11, .115, .11), 2.4, .05) for a, c in zip(RH, RH[1:])]; slutp(h, *RH, b=.05)
[hk(N + 'hækken bag trådhegnet %d' % i, a, c, 1.3, 1.7, HYM, 526 + i) for i, (a, c) in enumerate((((501.2, 589.5), (508.6, 600.2)), ((509.4, 601.3), (516.8, 612.0))))]

# ================= south-east side
# ---- hedge, low posts and thickets from the garages to the service road
hk(N + 'den klippede hæk', (378.4, 432.6), (386.6, 435.9), 1.3, 1.5, HYG, 530)
for i in range(5): h = ny(N + 'lav pæl %d' % i); p = vp(46 + 2.4 * i, 6.5); O4.ror(h, p, .07, 0, .65, (.17, .13, .09), 7); h.parts = [Point(p).buffer(.07)]; slut(h)
for i in range(20): s = 59 + 3.3 * i; busk('det tætte krat %d' % i, vp(s, 8.6 + .7 * (i % 3)), 3.3 + .4 * (i % 2), 2.7 + .55 * ((i * 3) % 4), (SKO[i % 4] if i % 6 != 2 else (.130, .150, .085)), 19130 + i)
[gran('granen i krattet %d' % i, p, z, 3.6, (.050, .074, .034), 19152 + i, .5, 14, .75) for i, (p, z) in enumerate(((vp(78, 13.5), 8.0), (vp(92, 13.8), 9.2), (vp(109, 13.0), 7.6)))]
h, q, L, F = hm('huset bag træerne', (427.2, 451.9), (439.8, 450.2), 17.6, 3.2, RBM) if 0 else hm('huset bag træerne', (439.8, 450.2), (427.2, 451.9), 17.9, 3.2, RBM); fladt(h, F, 3.2, MRK if 'MRK' in globals() else SRT, FELT); [vg(y, x, 1.0, 2.4, 1.6, 2, 1, HVID, RBD) for y in F for x in (3.0, y.L - 3.0)]; slut(h)
# ---- the mouth of the service road: give way sign, low red and white fence, hydrant
TRK = [(-.42, 2.55), (.42, 2.55), (0, 1.84)]
def trekant(n, p, v, z=0):                                                                                # give way sign; v = the direction (map radians) the face looks
    h = ny(N + n); O4.ror(h, p, .035, 0, 2.5, ZN, 7); a = (-math.sin(v), math.cos(v)); P = [(p[0] + k * .5 * a[0], p[1] + k * .5 * a[1]) for k in (-1, 1)]
    for i, y in enumerate((h.face(*P), h.face(*P[::-1]))):
        fr = y.p(.5, 2, 1)[0] * math.cos(v) + y.p(.5, 2, 1)[1] * math.sin(v) > p[0] * math.cos(v) + p[1] * math.sin(v); c = (.5, 2.31); T = lambda k: [(c[0] + k * x, c[1] + k * (z_ - 2.31)) for x, z_ in TRK]
        y.poly(T(1) if 1 else 0, (.34, .03, .03) if fr else ZN, .045); y.poly(T(.68), HVT, .055) if fr else None
    h.parts = [Point(p).buffer(.05)]; slut(h)
trekant('vigeskiltet ved spejderne', (457.6, 485.9), 2.2); trekant('vigeskiltet ved stadion', (469.6, 503.2), 2.9)
h = ny(N + 'det rød-hvide hegn'); A, Z = (460.6, 485.9), (463.5, 482.9)
for y in (h.face(A, Z), h.face(Z, A)): [y.rect(y.L * k / 8, y.L * (k + 1) / 8, .55, .85, (.36, .035, .03) if k % 2 else HVT, .03) for k in range(8)]; [y.box(x - .04, x + .04, 0, .95, ZN, .04, -.02) for x in (.05, y.L / 2, y.L - .05)]
h.parts = [LineString([A, Z]).buffer(.06)]; slut(h)
h = ny(N + 'brandhanen'); p = (461.6, 493.0); O4.ror(h, p, .11, 0, .75, (.32, .035, .03), 9); O4.ror(h, p, .15, .62, .72, (.32, .035, .03), 9); O4.ror(h, p, .08, .75, .88, (.32, .035, .03), 9); h.parts = [Point(p).buffer(.14)]; slut(h)
[busk('det tilgroede hegn %d' % i, vp(131.5 + 2.6 * i, 8.9), 2.6, 1.9 + .25 * (i % 3), SKO[(i * 3) % 4], 19156 + i) for i in range(5)]
# ---- the scouts' hut of green boards
GBR = (.085, .135, .070); h, q, L, F = hm('spejderhytten', (496.7, 468.1), (475.6, 472.2), 11.1, 2.45, GBR); f = side_(F, J(496.7, 468.1), J(475.6, 472.2)); sadel(h, q, 0, L, 0, 11.1, 2.45, 1.6, FELT, 's', (.125, .050, .032), .45, (.125, .050, .032))
for y in F: [y.rect(0, y.L, z, z + .022, (.040, .065, .034), .012) for z in [.1 + .15 * i for i in range(1, 16)]]; y.rect(0, y.L, 0, .12, GR, .02)
[y.window(x, .95, 2.05, 1.3, 2, 1, (.16, .035, .03), .06, .03) for y in F if y.L > 15 for x in (3.0, 7.2, 14.0, 18.2)]; doer(f, 10.6, .1, 2.15, 1.0, (.16, .035, .03), .05, True)
g = side_(F, J(475.6, 472.2), J(473.5, 461.3)); m = g.L / 2; g.rect(m - 1.5, m + 1.5, 2.95, 3.45, (.05, .16, .06), .05); g.label(m, 3.2, 2.5, .32, .065, 'Kudu-gruppen', '#f2f2ee', ''); g.rect(m - 1.5, m + 1.5, 2.5, 2.9, HVT, .05); g.label(m, 2.7, 2.4, .26, .065, 'KFUM spejderne', '#23406f', ''); doer(g, 2.2, .1, 2.1, .95, (.16, .035, .03), .04)
for w in (.3, 4.0, 8.0, 12.0, 16.0, 21.0): p = f.p(w, 0, 1.7)[:2]; O4.ror(h, p, .07, 0, 2.2, (.13, .055, .035), 6)
A, Z = f.p(0, 0, 0)[:2], f.p(f.L, 0, 0)[:2]; a, c = f.p(0, 0, 1.9)[:2], f.p(f.L, 0, 1.9)[:2]; Q = [(*A, 2.5), (*Z, 2.5), (*c, 2.2), (*a, 2.2)]; h.quad(Q, (.06, .058, .055)); h.quad(Q[::-1], (.06, .058, .055)); slut(h)
h = ny(N + 'spejderhytten, portalen'); BJ = (.055, .045, .038); P_ = [(469.5, 474.5), (469.5, 472.8)]
def bjaelke(h, a, b_, r, c):                                                                               # a slanting log between two 3D points
    d = [b_[i] - a[i] for i in range(3)]; l = math.sqrt(sum(v * v for v in d)); d = [v / l for v in d]; u = (-d[1], d[0], 0); n_ = math.hypot(u[0], u[1]) or 1; u = (u[0] / n_, u[1] / n_, 0) if math.hypot(d[0], d[1]) > .01 else (1, 0, 0); w = (d[1] * u[2] - d[2] * u[1], d[2] * u[0] - d[0] * u[2], d[0] * u[1] - d[1] * u[0])
    R = [[tuple(e[i] + r * (math.cos(t) * u[i] + math.sin(t) * w[i]) for i in range(3)) for t in [math.pi * k / 3 for k in range(6)]] for e in (a, b_)]
    for k in range(6): Q = [R[0][k], R[0][(k + 1) % 6], R[1][(k + 1) % 6], R[1][k]]; h.quad(Q, c); h.quad(Q[::-1], c)
[bjaelke(h, (469.5 + d, 475.3 - .12 * i, 0), (469.5 + d, 473.45 - .12 * i, 5.0), .10, BJ) or bjaelke(h, (469.5 - d, 472.1 + .12 * i, 0), (469.5 - d, 473.75 + .12 * i, 5.0), .10, BJ) for i, d in enumerate((.12, .34))]
for y in (h.face((469.5, 474.5), (469.5, 472.8)), h.face((469.5, 472.8), (469.5, 474.5))): y.rect(.1, 1.6, 2.75, 3.6, HVT, .5); y.label(.85, 3.38, 1.35, .17, .51, 'Alle er velkommen', '#2c5a34', ''); y.rect(.2, 1.5, 2.98, 3.24, (.10, .22, .07), .505); y.label(.85, 2.87, 1.3, .13, .51, 'www.kudu-spejder.dk', '#2b2b2b', '')
h.parts = [Point(469.5, 475.2).buffer(.1), Point(469.5, 472.1).buffer(.1)]; slut(h)
hk(N + 'spejderhytten, hækken mod vejen', (470.0, 477.6), (467.6, 483.6), 1.4, 1.7, HYM, 531); [busk('spejderhytten, krattet bag hækken %d' % i, p, w, z, SKO[i % 4], 19201 + i) for i, (p, w, z) in enumerate((((472.5, 478.5), 3.4, 3.4), ((471.0, 482.0), 3.6, 4.0), ((474.5, 482.5), 3.4, 3.2), ((470.0, 486.0), 3.4, 3.6)))]; hk(N + 'spejderhytten, den lave hæk 2', (470.0, 470.6), (469.0, 463.5), .9, .8, HYG, 532)
h, F = rhx(N + 'spejderhytten, den hvide container', R_(J(499.0, 464.0), J(501.4, 463.5), J(502.6, 469.5), J(500.2, 470.0)), .1, 2.5, HVP); plan_(h, [y.a for y in F], 2.52, HVK); [[y.rect(x, x + .04, .2, 2.4, (.42, .42, .41), .015) for x in [.3 * i for i in range(1, int(y.L / .3) + 1)]] for y in F]; slut(h)
h = ny(N + 'plantekummen med bænke'); p = (468.5, 451.0); O4.ror(h, p, 1.5, 0, .45, (.24, .165, .095), 8); O4.ror(h, p, 1.1, .45, .62, (.10, .08, .06), 8); h.parts = [Point(p).buffer(1.45)]; slut(h); busk('plantekummen med bænke, planterne', p, 1.7, 1.35, HYM, 19162)

# ---- the sports hall: grey corrugated hall, the fitness centre's glass front, the arena behind (guessed)
BLK, BLKM, RAM = (.165, .192, .215), (.120, .142, .162), (.30, .045, .035)
h, q, L, F = hm('10, idrætshallen', (507.8, 434.2), (466.9, 443.4), 38.8, 5.6, BLK); sadel(h, q, 0, L, 0, 38.8, 5.6, 3.1, (.165, .170, .172), 'd', BLK, .25, (.33, .34, .34))
for y in F: [y.rect(x, x + .05, .35, 5.5, BLKM, .012) for x in [.30 * i for i in range(1, int(y.L / .30))]]; y.rect(0, y.L, 0, .35, GR, .025)
w_ = side_(F, J(466.9, 443.4), J(458.6, 404.7)); W = kar(w_, (466.9, 443.4)); [w_.box(W(t) - .05, W(t) + .05, 0, 5.55, BLKM, .05, 0) for t in (19.9, 28.7)]
a, c = sorted((W(.6), W(2.7))); w_.rect(a, c, 0, 2.84, (.42, .43, .43), .05); [vin(w_, W(a), W(c), z, 2.88, n, RAM) for a, c, z, n in ((3.4, 4.9, 1.9, 2), (10.6, 12.1, 1.9, 2), (12.8, 14.2, 1.9, 2), (18.3, 19.6, 2.0, 2))]
a, c = sorted((W(15.7), W(18.1))); w_.rect(a, c, 0, 2.6, RAM, .04); [w_.rect(a + .1 + 1.15 * i, a + 1.1 + 1.15 * i, .15, 2.5, GLS, .06) for i in range(2)]
n_ = side_(F, J(507.8, 434.2), J(466.9, 443.4)); W = kar(n_, (466.9, 443.4)); [n_.box(W(t) - .12, W(t) + .12, 0, 5.5, SOK, .16, 0) for t in (7, 14, 21, 28, 35)]; [n_.rect(min(W(a), W(c)), max(W(a), W(c)), 0, 3.4, (.50, .50, .495), .05) for a, c in ((8.6, 12.4), (22.6, 26.4))]; slut(h)
FI = ((450.8, 406.5), (432.0, 386.1), (447.4, 338.4), (455.0, 336.5), (457.0, 330.2), (463.9, 329.1), (467.9, 333.7), (484.4, 330.3), (487.5, 333.7), (500.0, 396.2), (458.6, 404.7)); h, F = rhx(N + '10, fitnesscentret', R_(*[J(*p) for p in FI]), 0, 7.75, (.52, .52, .51)); plan_(h, [y.a for y in F], 7.78, FELT); [y.box(-.05, y.L + .05, 7.45, 7.85, HVK, .12, 0) for y in F]
y = side_(F, J(450.8, 406.5), J(432.0, 386.1)); W = kar(y, (450.8, 406.5)); y.rect(.4, y.L - .4, 1.4, 3.8, GLS, .05); [y.box(x - .05, x + .05, 1.4, 3.8, HVT, .09, 0) for x in [.4 + (y.L - .8) * i / 14 for i in range(15)]]; y.rect(.4, y.L - .4, 3.85, 4.35, RAM, .07); y.rect(.4, y.L - .4, 0, 1.4, BLK, .03)
for i in range(3): a = .6 + (y.L - 1.2) * i / 3; c = a + (y.L - 1.2) / 3 - .5; y.rect(a, c, 4.45, 7.25, (.075, .095, .11), .05); [y.box(u, u + .07, 4.45, 7.25, HVT, .09, 0) for u in (a, a + (c - a) / 3, a + 2 * (c - a) / 3, c)]
for i, t in enumerate(('FITNESS', 'KARATE', 'MOTION')): y.label(.6 + (y.L - 1.2) * (i + .5) / 3 - .25, 4.72, 7.6, 1.05, .13, t, '#f4f2ee', '')
for g in F:
    if g is not y and g.L > 9: k = int(g.L / 5); [vin(g, g.L * (i + .3) / k, g.L * (i + .7) / k, 1.2, 2.6, 2, HVID) for i in range(k)]
slut(h)
AR = ((500.0, 396.2), (487.5, 333.7), (509.7, 313.2), (542.2, 347.8), (542.2, 350.8), (546.3, 355.0), (550.6, 358.3), (554.4, 359.8), (558.5, 360.1), (585.0, 354.4), (597.3, 409.3), (588.0, 411.2), (591.3, 429.7), (582.5, 431.3), (583.3, 435.4), (563.9, 439.2), (563.2, 435.2), (542.3, 439.0), (531.9, 389.6), (529.8, 382.8), (526.8, 378.5), (522.8, 376.1), (515.0, 373.9), (508.0, 372.2))
h, F = rhx(N + '10, arenaen', R_(*[J(*p) for p in AR]), 0, 9.2, (.47, .475, .47)); plan_(h, [y.a for y in F], 9.24, FELT); [(y.box(-.05, y.L + .05, 8.9, 9.35, BLK, .12, 0), y.rect(0, y.L, 6.9, 8.9, RAM, .04), [y.rect(x, x + .35, 6.9, 8.9, (.50, .50, .49), .05) for x in [1.4 * i + .5 for i in range(int((y.L - .8) / 1.4))]], y.rect(0, y.L, 0, .5, GR, .03)) for y in F]
for g in F:
    if g.L > 9: k = int(g.L / 6); [vin(g, g.L * (i + .25) / k, g.L * (i + .75) / k, .9, 3.0, 3, MRK) for i in range(k)]
slut(h)
rund('skiltet ved hallen, cykling forbudt', *J(453.55, 426.4), math.pi, (.34, .03, .03), HVT, lambda y: (y.rect(.2, .4, 2.4, 2.44, SRT, .06), [y.poly([(.3 + a + .07 * math.cos(math.pi * k / 7), 2.4 + .07 * math.sin(math.pi * k / 7)) for k in range(14)], SRT, .06) for a in (-.1, .1)]))
# ---- the welcome sign at the stadium's service road
h = ny(N + 'velkomstskiltet'); A, Z = (469.62, 505.55), (469.95, 504.4); h.block(ccw(list(LineString([A, Z]).buffer(.10, cap_style=2).exterior.coords)[:4]), 0, 2.6, HVT, HVT); NFC = '#1f3f86'
for y in (h.face(A, Z), h.face(Z, A)):
    m = y.L / 2; [y.label(m, z, w, hh_, .115, t, c, '') for z, w, hh_, t, c in ((2.45, .7, .11, 'Velkommen til', '#26282c'), (2.28, 1.0, .15, 'Lollands Bank Park', NFC), (1.28, 1.0, .11, 'Poul Martin Møllers Vej 10', '#26282c'), (.98, .9, .11, 'VIP Parkering ▸', '#26282c'), (.70, .95, .13, 'Lollands Bank', '#14523f'), (.42, .9, .12, 'MSE LOUNGEN', '#26282c'))]
    y.poly([(m - .24, 2.1), (m - .24, 1.75), (m, 1.48), (m + .24, 1.75), (m + .24, 2.1)], (.03, .09, .30), .115); y.label(m, 1.88, .36, .16, .125, 'NFC', '#ffffff', ''); y.rect(.08, y.L - .08, 1.14, 1.155, (.03, .09, .30), .112)
h.parts = [LineString([A, Z]).buffer(.1)]; slut(h)
skabt('teknikskab ved velkomstskiltet', *J(470.3, 507.6), .8, 1.15, (.060, .095, .055)); rund('stop forbudt ved stadion', *J(471.9, 502.1), -1.57, (.34, .03, .03), BLAA, lambda y: None); rund('stop forbudt ved fyrrene', *J(443.0, 491.9), -.53, (.34, .03, .03), BLAA, lambda y: None)
vskilt('ensrettet', *J(450.8, 502.5), 'Ensrettet', BLAA, '#ffffff', .85, .32, 2.1, .6); vskilt('ensrettet, cykel undtaget', *J(450.85, 502.6), 'Undtaget cykler', BLAA, '#ffffff', .6, .3, 1.7, .6)
# ---- CM Arena's car park: boulders under the birches, four curved grass strips with kerbs
BI = [(474.8, 510.9), (477.9, 515.5), (482.4, 521.8), (487.3, 528.9), (490.3, 533.5), (492.7, 537.9), (495.7, 542.1), (498.5, 546.6), (501.4, 551.1), (504.6, 555.5), (507.7, 560.0), (516.1, 573.3), (519.6, 578.2), (522.3, 582.4), (525.1, 586.7), (528.2, 590.8), (534.4, 598.8)]
ST = [(479.0, 516.9), (480.7, 519.5), (483.7, 524.2), (485.1, 526.0), (486.3, 527.7), (489.0, 531.6), (491.4, 535.3), (494.4, 540.0), (497.0, 544.3), (500.0, 548.8), (503.0, 553.2), (506.1, 557.8), (516.8, 574.6), (518.0, 576.2), (520.9, 580.3), (523.3, 584.1), (526.5, 588.7), (529.6, 592.4), (535.2, 600.9), (473.9, 509.5)]
for i, p in enumerate(ST): Q = random.Random(4000 + i); sten(N + 'kampesten %d' % i, p, Q.uniform(.7, 1.2), Q.uniform(.42, .62), tuple(v * Q.uniform(.85, 1.15) for v in (.23, .215, .195)), 19170 + i)
OE = [[(521.4, 574.0), (534.0, 568.8), (547.7, 563.5)], [(510.8, 562.4), (527.7, 554.0), (543.5, 545.6)], [(500.3, 543.4), (519.3, 534.0), (537.8, 526.6)], [(489.7, 527.6), (512.9, 517.1), (535.1, 507.6)]]; BAAS = []
for i, C_ in enumerate(OE):
    L = LineString(C_); P = Polygon(L.buffer(.85, join_style=1).exterior.coords).simplify(.06); h = ny(N + 'græsstriben på p-pladsen %d' % i); R = list(P.exterior.coords)[:-1]; R = R if P.exterior.is_ccw else R[::-1]; plan_(h, R, .13, (.085, .130, .038))
    [O4.bar(h, a, c, .14, .15, (.31, .305, .29), (.34, .335, .32)) for a, c in zip(R, R[1:] + R[:1])]; h.parts = [L.buffer(.3)]; slut(h)
    for d in (1, -1):
        K = L.offset_curve(d * .95); U = L.offset_curve(d * 5.9); m = int((L.length - 2) / 2.5); BAAS += [(1, [K.interpolate((1 + (L.length - 2) * j / m) / L.length, normalized=True).coords[0], U.interpolate((1 + (L.length - 2) * j / m) / L.length, normalized=True).coords[0]], 0) for j in range(m + 1)]
spand('affaldsspanden på p-pladsen', *J(485.8, 530.4)); [hk(N + 'hækken øst for p-pladsen %d' % i, a, c, 1.4, 2.2, HYM, 533 + i) for i, (a, c) in enumerate((((558.3, 584.6), (556.4, 569.0)), ((556.2, 567.8), (554.1, 552.9)), ((553.8, 551.5), (549.0, 528.0)), ((548.7, 526.5), (542.5, 496.0))))]
for i, p in enumerate(((467.7, 478.3), (469.3, 506.9), (486.6, 530.6), (502.4, 554.4), (518.4, 578.7), (534.5, 602.7), (404.9, 443.6), (375.9, 432.3), (453.9, 425.9))): lam(131 + i, p)
lam(140, (526.9, 554.4)); rund('skiltet ved p-pladsen nord', *J(542.3, 612.3), 2.4, ZN, ZN, lambda y: None); rund('skiltet ved p-pladsen nord 2', *J(537.6, 605.6), 2.4, ZN, ZN, lambda y: None)
h = ny(N + 'advarselstavlen, modkørende'); p = (544.9, 616.3); O4.ror(h, p, .035, 0, 2.7, ZN, 7); a = (-.84, .54)
for k, y in enumerate((h.face((p[0] + .5 * a[0], p[1] + .5 * a[1]), (p[0] - .5 * a[0], p[1] - .5 * a[1])), h.face((p[0] - .5 * a[0], p[1] - .5 * a[1]), (p[0] + .5 * a[0], p[1] + .5 * a[1])))):
    y.poly([(.05, 1.95), (.95, 1.95), (.5, 2.72)], (.36, .03, .03), .045); y.poly([(.20, 2.04), (.80, 2.04), (.5, 2.56)], HVT, .055); [(y.rect(x - .02, x + .02, 2.1, 2.3, SRT, .065), y.poly([(x - .06, z), (x + .06, z), (x, z + d)][::1 if d > 0 else -1], SRT, .065)) for x, z, d in ((.42, 2.24, .1), (.58, 2.16, -.08))]
h.parts = [Point(p).buffer(.05)]; slut(h)
for i, s in enumerate((289.5, 292.0, 294.6, 297.3, 300.0, 302.6)): Q = random.Random(4100 + i); sten(N + 'kampesten nord %d' % i, vp(s, 6.9), Q.uniform(.7, 1.1), Q.uniform(.4, .58), (.22, .205, .185), 19195 + i)

# ---- road paint: cyclists in the two lanes, walker and cyclist on the shared path, blue fields, give-way teeth, hatching
MAL = (.50, .50, .48); MBL = (.19, .32, .43); h = ny(N + 'vejmalingen'); ZP = .09
def fl(P, c, z=ZP): Q = [(*p, z) for p in P]; h.quad(Q if Polygon(P).exterior.is_ccw else Q[::-1], c)
def str_(f, a, b_, w, c): d = math.dist(a, b_); n_ = (-(b_[1] - a[1]) / d * w / 2, (b_[0] - a[0]) / d * w / 2); fl([f(a[0] + n_[0], a[1] + n_[1]), f(b_[0] + n_[0], b_[1] + n_[1]), f(b_[0] - n_[0], b_[1] - n_[1]), f(a[0] - n_[0], a[1] - n_[1])], c)
def cykel(s, o, v=1, k=1.0, c=MAL):                                                                        # bicycle symbol lying across the lane, upright for one who rides in direction v
    f = lambda x, z: vp(s + v * k * z * 1.5, o + v * k * x)
    for m in (-.42, .42): R = [(m + .27 * math.cos(math.pi * i / 6), .27 + .27 * math.sin(math.pi * i / 6)) for i in range(12)]; [str_(f, a, b_, .07, c) for a, b_ in zip(R, R[1:] + R[:1])]
    [str_(f, a, b_, .07, c) for a, b_ in (((-.42, .27), (-.18, .78)), ((-.18, .78), (.30, .78)), ((.42, .27), (.27, .95)), ((.27, .95), (.45, .98)), ((-.42, .27), (.02, .27)), ((.02, .27), (.30, .78)), ((.02, .27), (-.2, .9)), ((-.3, .92), (-.08, .92)))]
def gaaende(s, o, v=1, c=MAL):
    f = lambda x, z: vp(s + v * z * 1.3, o + v * x); [str_(f, a, b_, .09, c) for a, b_ in (((0, 1.0), (0, .55)), ((0, .55), (-.2, 0)), ((0, .55), (.2, 0)), ((0, .95), (-.24, .62)), ((0, .95), (.24, .66)))]; fl([f(.11 * math.cos(math.pi * i / 2), 1.2 + .11 * math.sin(math.pi * i / 2)) for i in range(4)], c)
[cykel(s, -3.5, -1) for s in (38, 75, 110, 147, 190, 246)]; [cykel(s, 1.95, 1) for s in (38, 75, 110, 175, 215, 260)]; [(cykel(s, 4.45, 1, .75), gaaende(s, 3.35)) for s in (142, 208, 275)]
def felt(s0, s1, o0, o1, c): [fl([vp(a, o0), vp(b_, o0), vp(b_, o1), vp(a, o1)], c, .075) for a, b_ in zip(led(s0, s1), led(s0, s1)[1:])]
felt(122.0, 131.5, 1.35, 2.55, MBL); felt(134.0, 141.5, 1.35, 2.55, MBL); cykel(126.5, 1.95); cykel(137.5, 1.95)
[fl([vp(141.6 + .85 * i, 5.35), vp(142.15 + .85 * i, 5.35), vp(141.87 + .85 * i, 6.0)], MAL) if 0 else h.quad([(*vp(141.6 + .85 * i, 5.35), ZP), (*vp(142.15 + .85 * i, 5.35), ZP), (*vp(141.9 + .85 * i, 6.0), ZP), (*vp(141.85 + .85 * i, 6.0), ZP)][::-1], MAL) for i in range(10)]
[h.quad([(*vp(269.8 + 1.35 * i, 5.6), ZP), (*vp(270.4 + 1.35 * i, 5.6), ZP), (*vp(272.0 + 1.35 * i, 10.6), ZP), (*vp(271.4 + 1.35 * i, 10.6), ZP)][::-1], MAL) for i in range(5)]
for s in (60, 160, 225):                                                                                   # direction arrows of the one-way lane
    f = lambda x, z: vp(s + z, -.75 + x); str_(f, (0, 0), (0, 1.7), .16, MAL); h.quad([(*f(-.32, 1.6), ZP), (*f(.32, 1.6), ZP), (*f(.02, 2.6), ZP), (*f(-.02, 2.6), ZP)], MAL); h.quad([(*f(-.32, 1.6), ZP), (*f(.32, 1.6), ZP), (*f(.02, 2.6), ZP), (*f(-.02, 2.6), ZP)][::-1], MAL)
h.parts = [Point(450.8, 502.5).buffer(.04)]; slut(h)

A0, A1 = 16.0, 274.0
BA = [(475.5, 501.6), (481.3, 500.4), (488.0, 499.0), (495.0, 497.5), (502.5, 495.9), (510.0, 494.3), (517.5, 492.7), (525.0, 491.1)]
NYTRAE = [(x, y, .92 + .09 * (i % 3)) for i, (x, y) in enumerate(BI)] + [(x, y, .88) for x, y in BA] + [(388.5, 437.0, .75), (392.0, 438.4, .8), (394.6, 436.6, .7), (397.8, 440.0, .95), (463.9, 495.0, .7)] \
       + [(364.5, 448.0, .95), (370.5, 452.0, 1.0), (382.0, 457.5, 1.05), (388.0, 460.5, .95), (434.0, 496.0, 1.15), (440.0, 501.0, 1.2), (430.5, 490.5, 1.1), (445.5, 506.0, 1.05), (416.0, 472.5, 1.0), (424.5, 479.5, 1.05)] \
       + [(*vp(s, 14.5 + 2 * (i % 2)), 1.0 + .08 * (i % 3)) for i, s in enumerate((56, 64, 72, 82, 90, 99, 108, 117))] + [(505.4, 594.8, .5), (510.5, 599.9, .5), (516.0, 614.9, .55), (513.6, 604.6, .5), (482.0, 563.9, .5), (484.9, 569.2, .48), (490.0, 575.8, .5), (476.5, 486.5, .7), (473.0, 480.0, .75)] + [(*vp(62 + 8.2 * i, 9.9), .52 + .06 * (i % 3)) for i in range(7)] + [(*vp(86 + 9 * i, -12.6), .5 + .06 * (i % 2)) for i in range(4)]
ART = [(x, y, 2, 0) for x, y in BI + BA] + [(388.5, 437.0, 2, 0), (392.0, 438.4, 2, 0), (394.6, 436.6, 2, 0), (463.9, 495.0, 2, 0), (364.5, 448.0, 2, 0)] + [(505.4, 594.8, 0, 2), (510.5, 599.9, 0, 2), (516.0, 614.9, 0, 2), (513.6, 604.6, 0, 2), (482.0, 563.9, 0, 2), (484.9, 569.2, 0, 2), (490.0, 575.8, 0, 2)]
TREES = {2321036144: .8, 2321036151: 0, 2321036225: 0, 2321036232: 0, 2321036249: 0, 2321036354: .6, 2321036402: .6, 2321036446: .6, 2321036459: .55}; SKILTE = []; NYSKILT = []
def _b(k, x, y, v): return (x, y, v, 8811 + 977 * k)
CARS = [_b(620 + i, x, y, v) for i, (x, y, v) in enumerate(((449.0, 508.3, 2.6), (451.8, 511.3, 2.6), (475.1, 547.2, .59), (477.8, 552.0, .59), (523.9, 559.9, .46), (506.5, 544.1, .46), (516.0, 511.3, 3.56), (531.0, 524.9, .38)))]
KLASSE = {781491706: 1, 845968084: 1, 448370000: 2 if 0 else 17, 338938686: 3, 1586972750: 10, 1477862449: 10, 1584555870: 10, 1584555871: 10, 1446669195: 10, 1446669196: 10, 1446669197: 10}
STRIBER = [(9, list(LineString(G._way(781491706)).simplify(.02).coords)[1:], 3.3), (9, [vp(273.2, 5.0), vp(273.2, 9.0), vp(273.2, 13.5)], 8.4), (9, [(456.8, 425.0), (458.7, 434.0), (460.6, 443.0)], 12.0), (9, baand(183.0, 198.0, -12.5), 9.6), (8, baand(138.8, 148.4, -13.8), 12.2), (7, baand(15.5, 273.5, -6.1), 3.2), (9, baand(15.5, 303.0, 4.0), 2.6), (3, baand(15.5, 273.5, -4.62), .15), (3, baand(15.5, 124.5, 2.82), .15), (3, baand(151.0, 275.5, 2.82), .15), (3, baand(283.0, 303.0, 2.82), .15),
           (7, [(457.2, 511.1), (451.5, 515.0), (446.4, 518.6)], 1.6), (7, [(491.5, 578.5), (490.0, 582.0), (489.0, 585.0)], 1.6)] + BAAS
OSM = (338938629, 338938632, 615804313, 615808085); _rel = lambda *P: Polygon(P).buffer(.1)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM] + [_rel(*MB), _rel(*MC), unary_union([_rel(*FI), _rel(*AR), _rel((466.9, 443.4), (507.8, 434.2), (500.0, 396.2), (458.6, 404.7)), _rel((500.0, 396.2), (508.0, 372.2), (531.9, 389.6), (542.3, 439.0), (507.8, 434.2))])]
def fl2(a, c, o0, o1): return Polygon(baand(a, c, o0) + baand(a, c, o1)[::-1]).buffer(0)
MBP, MCP = Polygon(MB), Polygon(MC); ASF = (96, 95, 94); GRP_ = [(fl2(138.5, 148.5, -7.7, -20.0), GRU), (fl2(183.0, 198.0, -7.7, -17.5), ASF)]
HAL = [(Polygon([(449, 438), (456, 441), (463, 449), (468, 446), (466.5, 443.2), (462.6, 424.5), (456.6, 425.5), (451.5, 428.5)]), ASF), (fl2(269.0, 277.4, 5.3, 13.0), ASF), (Polygon([(468, 446), (508, 437), (511, 452), (497, 456), (473, 460), (466.5, 462), (463, 449)]), ASF)]; PAVED = GRP_ + HAL
STR6 = unary_union([LineString(c).buffer(1.0) for c in OE])
LAWNS = [g for a in (fl2(17, 138.5, -7.7, -40), fl2(148.5, 183.0, -7.7, -45), fl2(198.0, 272.0, -7.7, -42), fl2(17, 124.0, 5.3, 20.0), fl2(151.0, 269.0, 5.3, 8.4), fl2(277.4, 283.0, 5.3, 8.4), fl2(283.0, 303.0, 5.3, 8.0), Polygon([(440, 424), (458, 424), (456, 409), (450, 407), (432, 388), (424, 400), (436, 412)]), Polygon([(473, 503.6), (531, 491.0), (530.4, 488.6), (472, 501.4)])) for g in [a.difference(unary_union([MBP, MCP, Polygon(GA)]))] for g in getattr(g, 'geoms', [g])]
EGNE = unary_union([fl2(12, 300, -9, 9), fl2(17, 272, -45, 0), fl2(17, 125, 0, 22), Polygon(G._way(448369999)).buffer(3), Polygon([(450, 430), (520, 430), (520, 480), (455, 490)]), Polygon(FI), Polygon(AR), Polygon([(472, 506), (540, 490), (540, 480), (470, 495)])])
FORTOV = ((-4.6, -7.4), (2.8, 5.3))
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
fri(HOUSES, vp, A0, A1, FORTOV, led, .55)
