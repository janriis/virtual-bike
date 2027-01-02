# Fejøgade from Havnepladsen to the lights at Brovejen: the forecourt of no. 1, the harbour yard behind its clipped hedge, the cleared lot, no. 14 (A/Plan Arkitekter), Netto, the brick block Pakhus 12 with Kære Børn, no. 27 (Værkedsvillaen, Ungdomsskolen), the long brick hall behind it, the field and the steel hall at Sydhavnsgade, Uno-X with Ejning, all road paint, lamps, signs and greenery.
# Seen on Street View September and October 2025 along the whole street. The old warehouse "Fejøgade 8" still stands there, but the newest aerial picture on Google Maps (2027) and the map data show its lot cleared, so it is left out. Guessed: all backs, the inside of the harbour yard, the low buildings on Sydhavnsgade, what the fenced hollow at the corner of Sydhavnsgade is (shown as grass).
# vp(s, o) = metres from Havnepladsen along the bent OSM line, o > 0 = SOUTH-WEST (the harbour); J(x, y) lets a helper that wants (s, o) take map metres. Carriageway from o -6.65 to 4.85.
import pmoller, sys
globals().update({k: v for k, v in vars(pmoller).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); k0 = len(S3); random.seed(171); N = 'Fejøgade '
V = [(-62.7, -454.7), (-50.2, -473.8), (-36, -490.6), (-10.9, -514.6), (20.9, -545), (33.1, -557.1), (51.8, -575.8), (66.5, -590.4), (108.2, -625.3), (118.8, -636.2), (122.9, -648.3), (125.8, -664.6), (129.5, -680.1), (135.5, -697.8), (144.1, -717.2), (151.1, -728.6), (157.5, -735.4), (185.6, -758.8), (207, -776)]; S_ = [0]
for a, b_ in zip(V, V[1:]): S_.append(S_[-1] + math.dist(a, b_))
VS = S_[1:-1]; L_ = S_[-1]; U_ = (1.0, 0.0)
def _u(i): a, b_ = V[i], V[i + 1]; d = math.dist(a, b_); return ((b_[0] - a[0]) / d, (b_[1] - a[1]) / d)
def vp(s, o):
    if s >= 4000: return (s - 5000, o)                                                                     # map metres, see J
    i = max(i for i in range(len(V) - 1) if s >= S_[i] - .01 or i == 0); u = _u(i); d = s - S_[i]; k = 1
    if i and abs(d) < .02: w = _u(i - 1); m = (u[0] + w[0], u[1] + w[1]); l = math.hypot(*m); m = (m[0] / l, m[1] / l); k = 1 / (m[0] * u[0] + m[1] * u[1]); return (V[i][0] + m[1] * o * k, V[i][1] - m[0] * o * k)
    return (V[i][0] + u[0] * d + u[1] * o, V[i][1] + u[1] * d - u[0] * o)
pt = vp
def J(x, y): return (x + 5000, y)
def so(p): L = LineString(V); s = L.project(Point(p)); i = max(i for i in range(len(V) - 1) if s >= S_[i] - .01 or i == 0); u = _u(i); return s, (p[0] - V[i][0]) * u[1] - (p[1] - V[i][1]) * u[0]
def led(s0, s1): return [s0] + [v for v in VS if s0 + .6 < v < s1 - .6] + [s1]
def baand(a, b_, o): return [vp(s, o) for s in led(a, b_)]
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kv kl _P M skab'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx plader silh grædepil'); _om(sys.modules['tvaer'], 'hm'); _om(E3, 'ccw staak sten'); _om(sys.modules['tesdorpf'], 'liste brev'); _om(nbouley, 'sok trin'); _om(moelle, 'plan_')
_om(thorsen, 'vg kae bag side bue_ tag fri'); _om(thorsen2, 'frontgavl tand ind hh hv_ kant_ pil_ kasse hegn flade sten_klods'); _om(ingemann, 'S E'); _om(nbouley3, 'ryk_ind')
_om(hpjens, 'R_ flad side_ gran vskilt skur'); _om(nielsen, 'slutp rk skabt'); _om(hemming, 'kant2 hjul spand hvp rund cyk mot')
_busk = types.FunctionType(sys.modules['engboul'].busk.__code__, globals(), '_busk', sys.modules['engboul'].busk.__defaults__); _om(pmoller, 'busk lam kar vin trekant fl str_ cykel')
_bp = busk
def busk(n, p, w, z, c, s):                                                                                # bush of three lumps close together, large loose leaves over a dark core
    if w < 2.15: return _busk(n, p, w, z, c, s)
    Q = random.Random(s); h = ny(N + n); m = 9; T = [(0, .62), (.2, .96), (.48, 1), (.74, .80), (.93, .42), (1, .05)]; v0 = Q.uniform(0, 6.28)
    for b_ in range(3):
        u0 = v0 + b_ * 2.09; r0 = w * .235; pc = (p[0] + r0 * math.cos(u0), p[1] + r0 * math.sin(u0)); zz = z * (1, .84, .70)[b_]; r_ = w * .34; JJ_ = [[Q.uniform(.8, 1.15) for _ in range(m)] for _ in T]
        K = [[(pc[0] + r_ * u * JJ_[e][j] * math.cos(2 * math.pi * j / m), pc[1] + r_ * u * JJ_[e][j] * math.sin(2 * math.pi * j / m), zz * v) for j in range(m)] for e, (v, u) in enumerate(T)]
        for e, (g, d) in enumerate(zip(K, K[1:])): [h.quad([g[j], g[(j + 1) % m], d[(j + 1) % m], d[j]], tuple((.26 + .07 * e) * v for v in c)) for j in range(m)]
        for _ in range(int(min(460, 52 * w * zz))):
            e, j = Q.choices(range(5), (18, 27, 27, 20, 8))[0], Q.randrange(m); a, q = Q.random(), Q.random(); P = [K[e][j], K[e][(j + 1) % m], K[e + 1][(j + 1) % m], K[e + 1][j]]; x = [sum(f * t[i] for f, t in zip(((1 - a) * (1 - q), a * (1 - q), a * q, (1 - a) * q), P)) for i in range(3)]
            u = math.atan2(x[1] - pc[1], x[0] - pc[0]); k = Q.uniform(.02, .26); x[0] += k * math.cos(u); x[1] += k * math.sin(u); x[2] = max(.15, x[2] + Q.uniform(-.06, .24)); t = Q.uniform(0, 3.14); l = Q.uniform(.09, .20); wd = l * Q.uniform(.5, .8); tl = Q.uniform(-.5, 1.0)
            A = (-math.sin(u), math.cos(u), 0); B_ = (-math.cos(u) * math.sin(tl), -math.sin(u) * math.sin(tl), math.cos(tl)); R = [tuple(x[i] + f * l * (math.cos(t) * A[i] + math.sin(t) * B_[i]) + g * wd * (-math.sin(t) * A[i] + math.cos(t) * B_[i]) for i in range(3)) for f, g in ((-1, 0), (0, -1), (1, 0), (0, 1))]
            f = Q.choice((.6, .78, .95, 1.1, 1.3)) * (.72 + .32 * x[2] / z); c_ = tuple(f * v for v in c); h.quad(R, c_); h.quad(R[::-1], c_)
    h.parts = [Point(p).buffer(w * .4)]; slut(h)
HU = random.Random(77); SOM = SKO + [(.105, .125, .034), (.135, .120, .030), (.150, .105, .028)]
MUR, MURM, TGL_, TGD = (.150, .066, .045), (.235, .110, .072), (.40, .132, .058), (.135, .060, .042); GUL27, HJ = (.62, .385, .085), (.60, .59, .55); PLN = (.34, .33, .31)
def port(f, a, b_, z, c, r=0, o=.04):                                                                      # boarded double gate with an arched top
    m, w = (a + b_) / 2, (b_ - a) / 2; (bue_(f, m, 0, z, 2 * w, c, o) if r else f.rect(a, b_, 0, z, c, o)); k = round((b_ - a) / .22); [f.rect(a + (b_ - a) * i / k, a + (b_ - a) * i / k + .018, .05, z - (w if r else 0), tuple(.55 * v for v in c), o + .01) for i in range(1, k)]
def spids(h, f, x, w, z, hv, r, d0, c=(.47, .46, .43), roof=(.055, .05, .05), glas=True):                 # dormer with a small gable: z = sill height on the roof, d0 = metres behind the wall at the sill
    a, b_ = x - w / 2, x + w / 2; f.poly([(a, z), (b_, z), (b_, z + hv), (x, z + hv + r), (a, z + hv)], c, -d0)
    if glas: f.window(x, z + .18, z + hv - .05, w - .35, 2, 1, HVID, .06, -d0 + .03)
    for s_ in (-1, 1):
        e = x + s_ * w / 2; h.slope([f.p(x + s_ * (w / 2 + .18), z + hv - .12, -d0 + .18), f.p(x, z + hv + r + .04, -d0 + .18), f.p(x, z + hv + r + .04, -d0 - 3.4), f.p(x + s_ * (w / 2 + .18), z + hv - .12, -d0 - 3.4)], roof); q = [f.p(e, z, -d0), f.p(e, z, -d0 - 2.6), f.p(e, z + hv, -d0 - 2.6), f.p(e, z + hv, -d0)]; h.quad(q, c); h.quad(q[::-1], c)
def kugle(n, p, w, z0, z1, c, s, st=.07):                                                                  # clipped egg-shaped tree on a bare stem in a low white tub
    Q = random.Random(s); h = ny(N + n); O4.ror(h, p, st, 0, z0 + .4, (.13, .11, .09), 7); m = 10; T = [(0, .30), (.10, .72), (.32, 1), (.60, .94), (.84, .60), (1, .10)]; K = [[(p[0] + w / 2 * u * math.cos(2 * math.pi * j / m), p[1] + w / 2 * u * math.sin(2 * math.pi * j / m), z0 + (z1 - z0) * v) for j in range(m)] for v, u in T]
    for e, (g, d) in enumerate(zip(K, K[1:])): [h.quad([g[j], g[(j + 1) % m], d[(j + 1) % m], d[j]], tuple((.45 + .08 * e) * v for v in c)) for j in range(m)]
    for _ in range(int(95 * w * (z1 - z0))):
        e, j = Q.choices(range(5), (10, 26, 28, 24, 10))[0], Q.randrange(m); a, b_ = Q.random(), Q.random(); P = [K[e][j], K[e][(j + 1) % m], K[e + 1][(j + 1) % m], K[e + 1][j]]; x = [sum(k * t[i] for k, t in zip(((1 - a) * (1 - b_), a * (1 - b_), a * b_, (1 - a) * b_), P)) for i in range(3)]
        u = math.atan2(x[1] - p[1], x[0] - p[0]); k = Q.uniform(.01, .06); x[0] += k * math.cos(u); x[1] += k * math.sin(u); l = Q.uniform(.07, .13); t = Q.uniform(0, 3.14); A = (-math.sin(u), math.cos(u), 0); B_ = (0, 0, 1)
        R = [tuple(x[i] + l * (f * (math.cos(t) * A[i] + math.sin(t) * B_[i]) + .6 * g * (-math.sin(t) * A[i] + math.cos(t) * B_[i])) for i in range(3)) for f, g in ((-1, 0), (0, -1), (1, 0), (0, 1))]; f = Q.choice((.6, .85, 1.1, 1.4, 1.7)); c_ = tuple(f * v for v in c); h.quad(R, c_); h.quad(R[::-1], c_)
    h.parts = [Point(p).buffer(.3)]; return h

# ================= no. 1: what stands on the forecourt (the house itself is pakhus() in huse.py)
S0, SW = (-1.9, -502.2), (-39.4, -457.7); L1 = math.dist(S0, SW); u1 = ((SW[0] - S0[0]) / L1, (SW[1] - S0[1]) / L1); n1 = (-abs(u1[1]), -abs(u1[0]))
def fp(w, d): return (S0[0] + u1[0] * w + n1[0] * d, S0[1] + u1[1] * w + n1[1] * d)                        # metres along the front of no. 1 from its south end, metres out from it
for i, (w, z1, b_) in enumerate(((45.5, 3.5, 1.55), (41.4, 3.6, 1.6), (37.0, 3.9, 1.6), (32.4, 4.0, 1.3), (29.9, 4.3, 1.3), (23.6, 4.6, 1.4), (19.6, 4.6, 1.5), (13.6, 4.8, 2.1))):
    p = fp(w, 1.35); h = kugle('1, klippet avnbøg %d' % i, p, b_, 1.5, z1, (.040, .066, .024), 19210 + i); R = [fp(w - .4, .95), fp(w + .4, .95), fp(w + .4, 1.75), fp(w - .4, 1.75)]; h.block(ccw(R), 0, .62, (.58, .575, .55), (.10, .08, .06)); h.parts = [Polygon(R)]; slut(h)
h = ny(N + '1, flagstangen'); O4.ror(h, fp(21.6, 2.0), .07, 0, 11.0, HVID, 8); O4.ror(h, fp(21.6, 2.0), .11, 11.0, 11.2, (.5, .36, .08), 8); h.parts = [Point(fp(21.6, 2.0)).buffer(.1)]; slut(h)
def pskilt(n, p, t): h = ny(N + n); O4.ror(h, p, .03, 0, 1.35, ZN, 6); a = u1; P = [(p[0] + k * .2 * a[0], p[1] + k * .2 * a[1]) for k in (-1, 1)]; [(y.rect(0, .4, .85, 1.35, SRT, .03), y.label(.2, 1.1, .3, .34, .04, t, '#f2f2f2', '')) for y in (h.face(*P), h.face(*P[::-1]))]; h.parts = [Point(p).buffer(.05)]; slut(h)
for i, w in enumerate((30.6, 18.3, 5.2)): pskilt('1, p-skiltet %d' % i, fp(w, 3.35), 'P')

# ================= south-west side: the harbour yard, the cleared lot, no. 14
HKG = (.072, .088, .030); UH = [(-56.1, -513.9), (-59.0, -507.0), (-59.6, -500.6), (-57.2, -495.8), (-53.0, -492.9), (-47.2, -492.0), (-43.4, -495.0), (-38.3, -500.0), (-33.4, -504.7), (-29.9, -508.1)]
[hk(N + 'havnepladsens hæk %d' % i, a, c, 2.1, 1.25, tuple(v * (1 + .1 * (i % 3)) for v in HKG), 540 + i) for i, (a, c) in enumerate(zip(UH, UH[1:]))]
[busk('havnepladsens krat %d' % i, p, 2.5, 1.5 + .2 * (i % 3), SOM[i % 6], 19220 + i) for i, p in enumerate(((-36.5, -503.4), (-39.0, -504.9), (-34.0, -505.6), (-55.6, -508.5)))]
h, F = rhx(N + 'containeren på havnen', R_(J(-52.2, -514.0), J(-44.2, -514.9), J(-43.9, -517.3), J(-51.9, -516.4)), 0, 2.55, (.24, .035, .030)); plan_(h, [y.a for y in F], 2.56, (.22, .034, .030)); [[y.rect(x, x + .05, .1, 2.45, (.16, .024, .022), .015) for x in [.25 * k for k in range(1, int(y.L / .25))]] for y in F]; slut(h)
h, F = rhx(N + 'containeren på havnen, hvid', R_(J(-51.9, -516.9), J(-43.4, -517.9), J(-43.1, -520.3), J(-51.6, -519.3)), 0, 2.55, (.55, .55, .53)); plan_(h, [y.a for y in F], 2.56, (.60, .60, .58)); [[y.rect(x, x + .05, .1, 2.45, (.42, .42, .41), .015) for x in [.25 * k for k in range(1, int(y.L / .25))]] for y in F]; slut(h)
def pallestak(i, p, v, n=6):
    h = ny(N + 'paller %d' % i); c = (.20, .155, .105); a = (math.cos(v), math.sin(v)); b_ = (-a[1], a[0]); R = lambda k, x0=-.6, x1=.6, y0=-.4, y1=.4: ccw([(p[0] + x * a[0] + y * b_[0], p[1] + x * a[1] + y * b_[1]) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))])
    for k in range(n): h.block(R(k), .145 * k + .10, .145 * k + .145, c, c); [h.block(R(k, x - .05, x + .05), .145 * k, .145 * k + .10, tuple(.7 * v_ for v_ in c)) for x in (-.55, 0, .55)]
    h.parts = [Polygon(R(0))]; return h
for i, (p, v, n) in enumerate((((-62.5, -487.5), .5, 3), ((-30.6, -512.4), .9, 5), ((16.2, -561.0), .3, 6), ((17.9, -561.9), .3, 4), ((33.5, -588.5), 1.1, 7), ((35.0, -587.3), 1.1, 5))): slut(pallestak(i, p, v, n))
h = ny(N + 'plakatstanderen på pallen'); p = (-62.5, -487.5); a = (.8, .6); P = [(p[0] + k * .35 * a[0], p[1] + k * .35 * a[1]) for k in (-1, 1)]; [(y.rect(0, .7, .45, 1.75, SRT, .05), y.rect(.05, .65, .5, 1.7, HVT, .06), y.rect(.05, .65, .55, 1.05, (.30, .20, .12), .065)) for y in (h.face(*P), h.face(*P[::-1]))]; h.parts = [Point(p).buffer(.3)]; slut(h)
SAN = (.215, .180, .125)
def bunke(i, p, r, z, c=SAN):                                                                              # heap of sand or rubble
    Q = random.Random(900 + i); h = ny(N + 'sandbunken %d' % i); m = 14; E_ = [(1, 0), (.78, .34), (.45, .74), (.14, 1)]; K = [[(p[0] + r * f * Q.uniform(.86, 1.14) * math.cos(2 * math.pi * j / m), p[1] + r * f * Q.uniform(.86, 1.14) * math.sin(2 * math.pi * j / m), z * g * Q.uniform(.9, 1.1)) for j in range(m)] for f, g in E_]
    for g, d in zip(K, K[1:]): [h.quad([g[j], g[(j + 1) % m], d[(j + 1) % m], d[j]], tuple(round(v * (.97 + .02 * (j % 3)), 4) for v in c)) for j in range(m)]
    h.lid(K[-1] and [q[:2] for q in K[-1]], z * .97, c); h.parts = [Point(p).buffer(r * .8)]; slut(h)
for i, (x, y_, r, z) in enumerate(((22.5, -573.0, 3.2, 1.9), (14.0, -569.5, 2.6, 1.5), (21.0, -583.5, 2.9, 1.8), (28.0, -579.0, 2.2, 1.2), (6.0, -556.0, 3.6, 1.7), (-14.0, -549.0, 4.2, 2.3), (-30.0, -541.0, 3.0, 1.4))): bunke(i, (x, y_), r, z, SAN if i % 3 else (.185, .165, .130))
for i, s in enumerate((97.5, 106.5, 115.0, 124.5, 131.0, 143.5)): h = ny(N + 'tømmerstokken %d' % i); a, b_ = vp(s, 9.6 + .2 * (i % 2)), vp(s + 2.6, 9.7); O4.bar(h, a, b_, .3, .28, (.205, .165, .115), (.25, .21, .15)); h.parts = [LineString([a, b_]).buffer(.15)]; slut(h)
Q_ = random.Random(61); GRT_ = [(.11, .15, .045), (.15, .17, .055), (.20, .19, .080)]
def straa(n, P, k, z=.35):                                                                                 # tufts of rough grass
    h = ny(N + n)
    for p in P:
        for _ in range(k): x, y_ = p[0] + Q_.uniform(-.55, .55), p[1] + Q_.uniform(-.3, .3); v = Q_.uniform(0, 6.3); l = z * Q_.uniform(.5, 1.2); w = .013; a, b_ = (w * math.cos(v), w * math.sin(v)), (.16 * math.sin(v), .1 * math.cos(v)); q = [(x - a[0], y_ - a[1], 0), (x + a[0], y_ + a[1], 0), (x + b_[0] + .01, y_ + b_[1], l), (x + b_[0], y_ + b_[1], l)]; c = Q_.choice(GRT_); h.quad(q, c); h.quad(q[::-1], c)
    h.parts = [Point(P[0]).buffer(.03)]; slut(h)
straa('ukrudtet langs grunden 0', [vp(60 + .8 * i, 8.75) for i in range(64)], 20); straa('ukrudtet langs grunden 1', [vp(112 + .8 * i, 8.75) for i in range(48)], 20)
h, F = rhx(N + 'det grå skur ved nr. 14', R_(J(31.5, -565.6), J(33.7, -569.0), J(30.9, -570.7), J(29.2, -567.9)), 0, 2.55, (.225, .235, .215)); plan_(h, [y.a for y in F], 2.62, FELT); [(y.box(-.05, y.L + .05, 2.45, 2.65, (.19, .19, .18), .06, 0), [y.rect(x, x + .025, .05, 2.45, (.13, .135, .125), .012) for x in [.2 * k for k in range(1, int(y.L / .2))]]) for y in F]; slut(h)

# ---- no. 14: brown-red brick, red-brown hipped roof, a lower part with quoins at the south-east end
A, Z = (53.4, -587.4), (43.15, -576.45); h, q, L, F = hm('14', A, Z, 7.5, 3.3, MURM); f, r, b, l = F; valm(h, q, 3.1, L, 0, 7.5, 3.3, 4.3, TGD, .38); valm(h, q, 0, 6.2, .5, 6.4, 3.05, 2.9, TGD, .34)
for y in F: y.rect(0, y.L, 0, .42, (.22, .20, .18), .03); y.box(-.04, y.L + .04, 2.86, 2.98, (.17, .068, .045), .05, 0); y.box(-.04, y.L + .04, 3.1, 3.32, (.16, .065, .043), .10, 0); [y.rect(0, y.L, z, z + .018, (.15, .068, .046), .008) for z in [.5 + .3 * i for i in range(8)]]
for y, X in ((f, (.22, 3.18)), (l, (y_ for y_ in (l.L - .22,))), (r, (.22,))):
    for x in X: [y.box(x - .22, x + .22, .45 + .42 * i, .73 + .42 * i, (.24, .12, .082), .06, 0) for i in range(6)]
f.rect(1.0, 2.4, .75, 2.35, (.155, .066, .043), .012); f.box(.9, 2.5, .62, .75, (.24, .12, .082), .06, 0)
for a, b_, n in ((4.9, 6.9, 3), (8.0, 9.1, 2), (10.1, 12.1, 3)): vg(f, (a + b_) / 2, .72, 2.4, b_ - a, n, 2, HVID, (.24, .115, .078)); f.rect(a - .05, b_ + .05, 2.48, 2.72, (.24, .115, .078), .03); f.box(a - .08, a + .04, .72, 2.44, HVID, .07, 0); f.box(b_ - .04, b_ + .08, .72, 2.44, HVID, .07, 0)
g = side_(F, J(53.4, -587.4), J(48.3, -592.0)); g.rect(2.2, 4.6, 1.3, 2.2, (.42, .46, .44), .03); [g.rect(2.2 + .3 * i, 2.22 + .3 * i, 1.3, 2.2, (.25, .27, .26), .04) for i in range(9)]; [g.rect(2.2, 4.6, 1.3 + .3 * i, 1.32 + .3 * i, (.25, .27, .26), .04) for i in range(4)]
doer(b, 6.5, .1, 2.25, 1.0, (.20, .21, .215), .05, True); [vg(b, x, .8, 2.3, 1.6, 2, 2, HVID, (.24, .115, .078)) for x in (3.0, 10.0, 12.6)]; g = l; vg(g, g.L / 2, .8, 2.3, 1.4, 2, 2, HVID, (.24, .115, .078)); skorst(h, f, 12.4, 3.2, 5.6, 8.8, (.18, .08, .054), .75)
f.rect(.95, 2.45, 1.35, 1.85, (.155, .066, .043), .014); slut(h, ('A/Plan Arkitekter', 'butik', 'neutral', vp(169, 6.0)))

# ================= north-east side: Netto, Pakhus 12
A, Z = (44.7, -534.8), (53.9, -550.3); LN = math.dist(A, Z); NT, NTM = (.225, .088, .052), (.30, .125, .075); h, q, L, F = hm('Netto', A, Z, 54.0, 3.75, NT); f, r, b, l = F; BRT_ = (.045, .047, .050); R9 = 6.5; D9 = 54.0
sadel(h, q, 0, L, 0, D9, 3.75, R9, (.40, .125, .055), 'd', NT, 1.15, BRT_); k9 = R9 / (L / 2)
for y, o in ((f, 1.12), (b, .12)):                                                                         # grey boarded gable carried forward under the eaves on slanting struts
    y.poly([(.0, 3.75), (L, 3.75), (L / 2, 3.75 + R9)], BRT_, o); [y.rect(x, x + .03, 3.78, 3.75 + k9 * min(x, L - x) - .1, (.028, .029, .031), o + .01) for x in [.35 * i for i in range(2, int(L / .35) - 1)]]
    if y is f: y.box(0, L, 3.62, 3.80, BRT_, 1.16, 0); [y.poly(p, BRT_, .5) for x in (.3, 4.9, 8.2, 9.8, 13.1, L - .3) for p in ([(x - .07, 2.8), (x + .07, 2.8), (x + .07, 3.7), (x - .07, 3.7)],)]
for y in F: y.rect(0, y.L, 0, .35, (.17, .165, .155), .02); [y.rect(0, y.L, z, z + .09, NTM, .012) for z in (1.35, 3.0)]
for a, b_ in ((3.6, 4.7), (6.0, 7.6), (9.7, 12.5), (14.1, 16.6)):
    f.window((a + b_) / 2, 1.45, 3.35, b_ - a, max(1, round((b_ - a) / 1.2)), 1, BRT_, .07, .05); m = (a + b_) / 2; w = min(.95, (b_ - a) * .7); f.rect(m - w / 2, m + w / 2, 1.75, 3.1, (.66, .47, .035), .065); f.label(m, 2.6, w * .8, .3, .075, 'TILBUD', '#16171a', ''); f.rect(m - w / 2 + .1, m + w / 2 - .1, 1.85, 2.2, SRT, .07)
GULN = (.72, .52, .03)
def netto(y, x, z, w, o): y.label(x, z, w, w * .42, o, 'Netto', '#ffd21f', ''); y.rect(x + w * .48, x + w * .70, z - w * .11, z + w * .11, GULN, o)
netto(f, 5.7, 4.75, 2.4, 1.17); netto(f, 10.4, 4.75, 2.9, 1.17)
# the porch on the car park side
x0, x1 = 2.4, 6.6; PF_ = r; P = [r.p(x0, 0, 0)[:2], r.p(x0, 0, 2.6)[:2], r.p(x1, 0, 2.6)[:2], r.p(x1, 0, 0)[:2]]; w = (x1 - x0)
for y in (h.face(P[1], P[2]),): y.rect(0, y.L, 0, 2.55, (.05, .065, .075), 0); [y.box(y.L * i / 4 - .04, y.L * i / 4 + .04, 0, 2.55, BRT_, .05, 0) for i in range(5)]; y.box(0, y.L, 2.45, 2.75, BRT_, .06, 0); y.poly([(0, 2.7), (y.L, 2.7), (y.L / 2, 4.8)], BRT_, .03); netto(y, y.L / 2 - .2, 3.15, 1.5, .06); y.rect(y.L / 2 - .9, y.L / 2 + .9, .05, 2.4, (.09, .12, .135), .03)
for a, c in ((P[0], P[1]), (P[2], P[3])): y = h.face(a, c); y.rect(0, y.L, 0, 2.6, (.05, .065, .075), 0); y.box(0, .1, 0, 2.6, BRT_, .03, 0); y.box(0, y.L, 2.45, 2.7, BRT_, .03, 0)
for s_ in (-1, 1): m = (x0 + x1) / 2; h.slope([r.p(m + s_ * (w / 2 + .35), 2.45, 3.1), r.p(m, 4.95, 3.1), r.p(m, 4.95, -1.6), r.p(m + s_ * (w / 2 + .35), 2.45, -1.6)], (.40, .125, .055))
h.parts.append(Polygon(P).buffer(0)); r.rect(9.5, 15.0, 2.55, 3.45, BRT_, .06); netto(r, 11.9, 3.0, 2.4, .08); [r.window(x, .9, 3.0, 2.2, 2, 1, BRT_, .07, .04) for x in (9.0, 12.2, 15.4, 18.6)]; [r.rect(x - 1.5, x + 1.5, 0, 3.1, (.16, .165, .17), .04) for x in (40.0, 46.0)]
[l.window(x, 2.2, 3.1, 2.0, 2, 1, BRT_, .06, .04) for x in range(8, 52, 7)]; slut(h, ('Netto', 'butik', 'supermarket', vp(158, -17.0)))
h = ny(N + 'Nettos skiltepylon'); p = (55.2, -558.2); a = (.52, -.854); P = [(p[0] + k * .85 * a[0], p[1] + k * .85 * a[1]) for k in (-1, 1)]; d = (-a[1] * .16, a[0] * .16); h.block(ccw([(P[0][0] + d[0], P[0][1] + d[1]), (P[1][0] + d[0], P[1][1] + d[1]), (P[1][0] - d[0], P[1][1] - d[1]), (P[0][0] - d[0], P[0][1] - d[1])]), 0, 5.0, SRT, SRT)
for y in (h.face(*P), h.face(*P[::-1])):
    y.poly([(.85 + 1.05 * math.cos(math.pi * i / 12), 5.35 + 1.05 * math.sin(math.pi * i / 12)) for i in range(24)], SRT, .17); y.poly([(.85 + .80 * math.cos(math.pi * i / 12), 5.35 + .80 * math.sin(math.pi * i / 12)) for i in range(24)], GULN, .18); y.poly([(.55, 4.95), (.95, 4.9), (1.2, 5.3), (1.05, 5.75), (.75, 5.55)], SRT, .19)
    for z, w, t, c in ((3.75, 1.2, 'Netto', '#ffd21f'), (3.0, 1.15, '7-22', '#ffffff'), (2.5, 1.2, 'ALLE DAGE', '#ffffff')): y.label(.85, z, w, .42 if z > 2.6 else .24, .175, t, c, '')
h.parts = [LineString(P).buffer(.17)]; slut(h)
def plakat(n, p, v, c, t):                                                                                 # poster stand on two feet
    h = ny(N + n); a = (math.cos(v), math.sin(v)); P = [(p[0] + k * .5 * a[0], p[1] + k * .5 * a[1]) for k in (-1, 1)]; [(y.box(0, 1.0, .15, 1.95, SRT, .05, -.05), y.rect(.07, .93, .25, 1.85, c, .06), y.label(.5, 1.45, .75, .25, .07, t, '#16171a', ''), y.rect(.2, .8, .4, 1.1, tuple(.55 * k for k in c), .065)) for y in (h.face(*P), h.face(*P[::-1]))]; h.parts = [LineString(P).buffer(.08)]; slut(h)
plakat('Nettos plakat', vp(156.0, -11.2), .6, (.62, .56, .30), 'TILBUD'); plakat('plakaten ved p-pladsen', vp(172.8, -9.6), .6, (.60, .57, .36), 'TILBUD')
for i, s in enumerate((134.5, 137.0, 139.2, 141.9, 144.4, 146.8, 149.5, 151.9, 154.0)): Q = random.Random(4300 + i); sten(N + 'kampesten ved Netto %d' % i, vp(s, -17.7 - .5 * (i % 2)), Q.uniform(.4, .65), Q.uniform(.25, .4), (.25, .24, .225), 19230 + i)

# ---- Pakhus 12: four floors of red-brown brick, hipped tile roof with pointed dormers, Kære Børn on the ground floor
A, Z = (80.2, -584.6), (107.0, -606.4); E9 = 11.9; h, q, L, F = hm('Pakhus 12', A, Z, 13.3, E9, MUR); f, r, b, l = F; valm(h, q, 0, L, 0, 13.3, E9, 5.6, TGL_, .75); FAL = (.235, .108, .070); PUB = (.52, .50, .46); MB_ = [2.6, 5.6, 8.5, 11.4, 14.35, 17.3, 20.6, 24.2, 27.3, 30.3, 33.2]; MB_ = [min(x, L - 1.5) for x in MB_]
for y in F:
    y.rect(0, y.L, 0, .55, (.13, .12, .115), .04); y.box(-.05, y.L + .05, 4.15, 4.30, FAL, .07, 0); y.box(-.05, y.L + .05, 10.95, 11.10, FAL, .08, 0); y.box(-.3, y.L + .3, 11.66, 11.92, BRT_, .62, 0); [y.box(x, x + .14, 11.30, 11.66, BRT_, .50, 0) for x in [.45 + 1.0 * i for i in range(int(y.L))]]
    [y.rect(0, y.L, z, z + .016, tuple(.86 * v for v in MUR), .008) for z in [.8 + .45 * i for i in range(23) if abs(.8 + .45 * i - 4.2) > .2]]
for i, x in enumerate(MB_):
    if i == 4:                                                                                             # the column of loading doors with French balconies
        for z in (4.75, 7.05, 9.35): f.window(x, z, z + 1.75, 1.15, 2, 2, HVID, .07, .04); f.box(x - .75, x + .75, z - .14, z - .02, PLN, .12, 0); [f.box(x - .7, x + .7, z + k, z + k + .03, SRT, .16, .12) for k in (.25, .55, .85)]
    else: [vg(f, x, a, c, 1.05, 2, 2 if c - a < 1.3 else 3, HVID, FAL) for a, c in ((9.6, 10.7), (7.4, 8.5), (4.85, 6.4))]
    if i in (2, 4, 7, 9): f.box(x - .85, x + .85, .62, 3.15, (.07, .085, .095), .05, 0); f.window(x, 1.7, 3.0, 1.45, 2, 1, (.16, .20, .22), .07, .08); f.rect(x - .7, x + .7, .75, 1.55, (.10, .15, .165), .07); f.rect(x - .95, x + .95, 3.15, 3.4, FAL, .03)
    else: vg(f, x, 2.25, 3.25, 1.05, 2, 2, HVID, FAL); (f.rect(x - .5, x + .5, .75, 1.2, PUB, .05) if i % 2 else None)
for x in (4.15, 32.0): f.box(x - .06, x + .06, .2, 11.6, (.19, .20, .205), .12, 0)
for a, b_ in ((6.3, 7.6), (18.3, 20.0)): f.box(a, b_, .45, .55, (.13, .06, .04), .55, .1); f.box(a, b_, .7, 1.0, (.13, .06, .04), .14, .08); [f.box(x, x + .08, 0, .5, SRT, .5, .1) for x in (a + .15, b_ - .2)]
for y in (r, l, b): n = round(y.L / 3.1); [vg(y, y.L * (i + .5) / n, a, c, 1.05, 2, 2, HVID, FAL) for i in range(n) for a, c in ((9.6, 10.7), (7.4, 8.5), (4.85, 6.4), (2.2, 3.3)) if not (y is l and a < 3)]
for x in (7.0, 12.9, 23.4, 29.2): spids(h, f, x, 1.5, E9 + 1.15, 1.0, .95, .75, (.48, .47, .44), (.06, .055, .055))
spids(h, f, 18.1, 3.1, E9 + .55, 2.1, 1.9, .2, (.16, .068, .045), (.06, .055, .055)); f.box(17.2, 19.0, E9 + .5, E9 + .62, BRT_, .7, -.2); [spids(h, b, x, 1.5, E9 + 1.15, 1.0, .95, .75, (.48, .47, .44), (.06, .055, .055)) for x in (6.0, 12.0, 22.0, 28.0)]
for a in (4.9, 10.0, 15.8, 20.6, 26.3): z = E9 + 2.9; h.quad([f.p(a - .4, z, -2.45), f.p(a + .4, z, -2.45), f.p(a + .4, z + .95, -3.55), f.p(a - .4, z + .95, -3.55)], (.05, .06, .07)); skorst(h, f, 24.9, 6.6, E9 + 4.6, E9 + 6.9, MUR, .8) if a == 4.9 else None
# Kære Børn: glass annex along the north-west end
P = [l.p(.2, 0, 0)[:2], l.p(.2, 0, 3.4)[:2], l.p(l.L - .6, 0, 3.4)[:2], l.p(l.L - .6, 0, 0)[:2]]; W3 = [h.face(a, c) for a, c in zip(P, P[1:])]; KBF = [('K', '#e2572f'), ('Æ', '#f1b52c'), ('R', '#4aa35a'), ('E', '#2f86c6'), (' ', '#ffffff'), ('B', '#d9447d'), ('Ø', '#f1b52c'), ('R', '#4aa35a'), ('N', '#2f86c6')]
for y in W3: y.rect(0, y.L, 0, 3.0, (.055, .070, .080), 0); n = max(2, round(y.L / 1.5)); [y.box(y.L * i / n - .04, y.L * i / n + .04, 0, 3.0, SRT, .05, 0) for i in range(n + 1)]; y.rect(0, y.L, 0, .3, SRT, .04); y.box(-.05, y.L + .05, 2.95, 3.55, SRT, .10, 0)
g = W3[1]; [g.label(1.2 + .62 * i, 3.25, .5, .44, .12, t, c, '') for i, (t, c) in enumerate(KBF) if t != ' ']; [g.rect(x, x + .9, .5, 2.1, c, .03) for x, c in ((.5, (.40, .13, .18)), (3.4, (.10, .28, .30)), (6.3, (.44, .32, .08)), (9.1, (.18, .26, .42)))]; h.lid(ccw(P), 3.5, FELT, True); h.parts.append(Polygon(P).buffer(0)); slut(h, ('Kære Børn', 'butik', 'toj', vp(193, -16)))
h = ny(N + 'Kære Børns banner'); p = vp(193.6, -14.1); O4.ror(h, p, .04, 0, 3.4, ZN, 6); P = [(p[0] + k * .36 * .77, p[1] - k * .36 * .63) for k in (-1, 1)]; [(y.rect(0, .72, .55, 3.35, HVT, .05), y.label(.36, 1.95, .5, 2.5, .06, 'KÆRE BØRN', '#d9447d', '', 1)) for y in (h.face(*P), h.face(*P[::-1]))]; h.parts = [Point(p).buffer(.2)]; slut(h)
h = ny(N + 'flagstangen ved Kære Børn'); p = (78.6, -574.2); O4.ror(h, p, .06, 0, 9.0, HVID, 8); O4.ror(h, p, .1, 9.0, 9.2, (.5, .36, .08), 8); h.parts = [Point(p).buffer(.08)]; slut(h)
vskilt('p-skiltet ved Kære Børn', *J(75.9, -577.0), 'P', BLAA, '#ffffff', .7, .7, 2.1, .7); skabt('skiltet Pakhus 12', *J(108.6, -608.9), 1.1, .75, HVT, .12)

# ================= the south end of the south-west side: no. 27, the long hall, Sydhavnsgade
A, Z = (89.6, -630.4), (86.6, -618.5); h, q, L, F = hm('27', A, Z, 11.6, 3.9, GUL27); f, r, b, l = F; valm(h, q, 0, L, 0, 11.6, 3.9, 6.4, (.33, .100, .048), .55); G27 = (.44, .265, .055)
for y in F:
    y.rect(0, y.L, 0, .5, (.23, .225, .215), .03); y.box(-.4, y.L + .4, 3.72, 3.95, HJ, .42, 0); y.rect(0, y.L, 3.35, 3.72, HJ, .03); n = 7
    for x0 in (0, y.L - .62): [y.box(x0 + (.12 if (i % 2) and x0 else 0), x0 + .62 - (.12 if (i % 2) and not x0 else 0), .5 + .41 * i, .5 + .41 * i + .36, HJ, .05, 0) for i in range(n)]
for a, b_ in ((1.9, 4.3), (8.2, 10.6)): vg(f, (a + b_) / 2, 1.0, 2.75, b_ - a, 4, 2, HVID, HJ); f.rect(a - .15, a - .02, 1.0, 2.8, HJ, .04); f.rect(b_ + .02, b_ + .15, 1.0, 2.8, HJ, .04)
bue_(f, 6.1, .2, 3.15, 1.75, HJ, .05); bue_(f, 6.1, .2, 3.0, 1.45, HVID, .07); [f.rect(x, x + .46, 1.25, 2.25, GLASS, .09) for x in (5.52, 6.22)]; f.rect(6.09, 6.11, .2, 2.95, (.3, .3, .29), .09); f.poly([(5.55, 2.4), (6.65, 2.4), (6.45, 2.75), (6.1, 2.9), (5.75, 2.75)], GLASS, .09); f.box(5.1, 7.1, 0, .18, PLN, .9, 0)
spids(h, f, 6.1, 2.3, 4.75, 1.15, .75, .45, HVID, (.33, .100, .048)); [skorst(h, f, x, 5.8, 8.6, 11.3, (.20, .078, .05), .7) for x in (4.4, 7.7)]
[vg(r, x, 1.0, 2.75, w, n, 2, HVID, HJ) for x, w, n in ((3.9, 1.9, 3), (7.1, 1.4, 2), (9.6, 1.0, 2))]; [r.box(x, x + .75, .3, 1.25, (.47, .48, .475), .28, 0) for x in (1.0, 1.85)]; [vg(y, x, 1.0, 2.75, 1.4, 2, 2, HVID, HJ) for y in (b, l) for x in (2.4, 5.8, 9.0)]; f.rect(7.2, 7.75, 1.5, 1.9, BLAA, .05); slut(h)
# the long brick hall with blind arches and a stepped gable
A, Z = (70.9, -634.5), (63.9, -606.5); HA = (.190, .076, .048); HAM = (.235, .105, .070); BLG = (.135, .060, .040); GRO = (.060, .110, .075); D8 = 54.3; h, q, L, F = hm('hallen bag nr. 27', A, Z, D8, 3.1, HA); f, r, b, l = F; m = L / 2
sadel(h, q, 0, L, 0, D8, 3.1, 4.1, (.095, .088, .082), 'd', HA, .12); k8 = 4.1 / m
for y in (f, b):
    for s_ in (-1, 1): X = lambda x: m + s_ * (m - x); P = [(X(0), 3.0), (X(m - 1.8), 3.1 + k8 * (m - 1.8)), (X(m - 1.8), 3.1 + k8 * (m - 1.8) + .55), (X(0), 3.65)]; y.poly(P if s_ < 0 else P[::-1], HAM, .07); y.poly(P[::-1] if s_ < 0 else P, HAM, .07)
    y.box(m - 1.8, m + 1.8, 0, 8.5, HA, .22, -.3); y.box(m - 1.95, m + 1.95, 8.5, 8.75, HAM, .3, -.38); y.poly([(m + .55 * math.cos(math.pi * i / 10), 7.4 + .55 * math.sin(math.pi * i / 10)) for i in range(20)], BLG, .24); y.poly([(m + .42 * math.cos(math.pi * i / 10), 7.4 + .42 * math.sin(math.pi * i / 10)) for i in range(20)], (.34, .33, .30), .25)
    for x in (2.6, 5.6, 8.6, m + 5.9, m + 8.9, m + 11.9): bue_(y, x, .9, 2.6 + .30 * min(x, L - x), 1.7, BLG, .02); bue_(y, x, 1.1, 2.4 + .22 * min(x, L - x), 1.15, (.155, .066, .044), .03)
    bue_(y, m, 0, 3.1, 2.3, BLG, .24); port(y, m - .95, m + .95, 2.9, GRO, 1, .26); [y.box(x - .25, x + .25, 0, 3.1, HAM, .10, 0) for x in (.25, L - .25)]; y.rect(0, L, 0, .35, (.16, .15, .14), .03)
for y in (r, l):
    n = 15; [y.box(y.L * i / n - .2, y.L * i / n + .2, 0, 3.0, HAM, .10, 0) for i in range(n + 1)]; y.box(0, y.L, 2.85, 3.1, HAM, .14, 0); y.rect(0, y.L, 0, .35, (.16, .15, .14), .03)
    for i in range(n): x = y.L * (i + .5) / n; (port(y, x - 1.1, x + 1.1, 2.55, GRO if i % 2 else (.10, .105, .10)) if i in (2, 5, 9, 12) else (bue_(y, x, .5, 2.55, 1.9, BLG, .02)))
GFT = ((.30, .30, .33), (.10, .22, .32), (.34, .12, .10), (.40, .36, .12))
for i, x in enumerate((9.2, 16.5, 20.2, 27.0, 31.4)): r.poly([(x - 1.1, .75), (x + .9, .7), (x + 1.2, 1.5), (x + .3, 1.8), (x - .9, 1.55)], GFT[i % 4], .035); r.poly([(x - .8, .9), (x + .5, .85), (x + .7, 1.35), (x - .5, 1.45)], GFT[(i + 1) % 4], .045)
for i in range(7):
    for s_ in (-1, 1): d = 5 + 7.2 * i; u0, u1_ = m + s_ * 7.5, m + s_ * 5.9; z = lambda u: 3.1 + k8 * (m - abs(u - m)) + .05; Q = [(*q(u0, d), z(u0)), (*q(u0, d + 1.2), z(u0)), (*q(u1_, d + 1.2), z(u1_)), (*q(u1_, d), z(u1_))]; h.quad(Q, (.33, .34, .33)); h.quad(Q[::-1], (.33, .34, .33))
    if i % 2: O4.ror(h, q(m, 6 + 7.2 * i), .32, 7.0, 8.0, (.20, .205, .20), 9); O4.ror(h, q(m, 6 + 7.2 * i), .48, 8.0, 8.15, (.16, .165, .16), 9)
slut(h)
# low brick buildings on Sydhavnsgade, part of them pale plaster
SY = [(74.7, -654.7), (81.6, -684.9), (71.0, -687.3), (67.3, -670.8), (61.1, -672.2), (57.9, -658.4)]; h, F = rhx(N + 'Sydhavnsgade 1', R_(*[J(*p) for p in SY]), 0, 3.3, (.25, .125, .085))
for y in F: y.rect(0, y.L, 0, .4, GR, .03); y.box(-.05, y.L + .05, 3.1, 3.4, (.19, .08, .055), .1, 0); [(y.rect(y.L * (i + .5) / max(1, int(y.L / 4)) - .6, y.L * (i + .5) / max(1, int(y.L / 4)) + .6, 1.2, 2.3, (.10, .11, .115), .03) if i % 3 != 1 else port(y, y.L * (i + .5) / max(1, int(y.L / 4)) - 1.1, y.L * (i + .5) / max(1, int(y.L / 4)) + 1.1, 2.5, (.15, .10, .07))) for i in range(int(y.L / 4))]
W_ = lambda a, b_, c: ((a[0] + (b_[0] - a[0]) * c, a[1] + (b_[1] - a[1]) * c))
A, B9, C9, D_ = (74.7, -654.7), (81.6, -684.9), (71.0, -687.3), (64.1, -657.1); M0, M1 = W_(A, D_, .5), W_(B9, C9, .5); OF = lambda p, z: (*p, z); h.slope([OF(A, 3.3), OF(B9, 3.3), OF(M1, 5.7), OF(M0, 5.7)], (.26, .088, .050)); h.slope([OF(C9, 3.3), OF(D_, 3.3), OF(M0, 5.7), OF(M1, 5.7)], (.26, .088, .050))
for P in ((B9, C9, M1), (D_, A, M0)): y = h.face(P[0], P[1]); y.poly([(0, 3.3), (y.L, 3.3), (y.L / 2, 5.7)], (.25, .125, .085), .02)
plan_(h, [D_, (57.9, -658.4), (61.1, -672.2), (67.3, -670.8)], 3.42, FELT); g = side_(F, J(*A), J(*B9)); g.rect(0, 9.5, .4, 3.1, (.50, .47, .41), .035); [vg(g, x, 1.1, 2.4, 1.3, 2, 2, (.20, .21, .21), PLN) for x in (2.4, 6.4)]; slut(h)
h = ny(N + 'den gamle murrest'); [O4.bar(h, a, b_, .36, z, (.24, .115, .078), (.28, .15, .11)) for a, b_, z in (((84.0, -652.5), (87.2, -651.8), 2.2), ((87.2, -651.8), (90.0, -651.2), 1.5))]; h.parts = [LineString([(84.0, -652.5), (90.0, -651.2)]).buffer(.18)]; slut(h)
# the brown steel hall
A, Z = (59.1, -718.7), (50.0, -666.0); BST, BSD = (.135, .083, .060), (.10, .060, .043); h, F = rhx(N + 'stålhallen på Sydhavnsgade', R_(J(-21.3, -678.3), J(50.0, -666.0), J(59.1, -718.7), J(-12.5, -730.3)), 0, 7.2, BST); plan_(h, [y.a for y in F], 7.1, FELT)
for y in F: [y.rect(x, x + .09, .3, 6.9, BSD, .012) for x in [.45 * i for i in range(1, int(y.L / .45))]]; y.box(-.05, y.L + .05, 6.9, 7.3, (.085, .055, .042), .08, 0); y.rect(0, y.L, 0, .3, (.28, .275, .26), .03)
g = side_(F, J(*A), J(*Z))
for a, b_ in ((8.3, 13.3), (37.9, 42.5)): x0, x1 = (a, b_); g.rect(x0, x1, 0, 3.8, (.34, .355, .36), .04); [g.rect(x0, x1, .45 * i, .45 * i + .03, (.24, .25, .255), .05) for i in range(1, 9)]
slut(h)

# ---- iron fence with banners along the pavement, gates, brick piers, bicycles
GFN = (.042, .060, .048)
def jern(n, P, z=1.25, c=GFN):                                                                             # upright iron bars between posts
    h = ny(N + n)
    for a, b_ in zip(P, P[1:]):
        for y in (h.face(a, b_), h.face(b_, a)): k = max(1, round(y.L / .14)); [y.rect(y.L * i / k - .01, y.L * i / k + .01, .1, z, c, .012) for i in range(1, k)]; [y.box(0, y.L, v, v + .04, c, .02, -.01) for v in (.2, z - .15)]; j = max(1, round(y.L / 2.2)); [y.box(y.L * i / j - .035, y.L * i / j + .035, 0, z + .12, c, .035, -.02) for i in range(j + 1)]
    h.parts = [LineString(P).buffer(.07)]; slut(h)
jern('jerngitteret ved nr. 27', [(66.6, -603.6), (72.5, -607.6), (78.6, -612.2)]); jern('jerngitteret ved nr. 27, nord', [(56.4, -594.8), (61.4, -598.9)]); jern('jerngitteret mod hallen', [(81.0, -614.6), (84.6, -618.0)])
def banner(n, a, b_, c, T):
    h = ny(N + n)
    for y in (h.face(a, b_), h.face(b_, a)): y.rect(0, y.L, .22, 1.2, c, .05); [y.label(y.L * x, z, w, hh_, .06, t, k, '') for x, z, w, hh_, t, k in T]
    h.parts = [LineString([a, b_]).buffer(.08)]; slut(h)
banner('Ungdomsskolens banner', (73.3, -608.2), (76.0, -610.2), (.62, .61, .58), ((.5, .88, 2.2, .3, 'UNGDOMS', '#b9362c'), (.5, .5, 2.0, .3, 'SKOLEN', '#b9362c')))
banner('Værkedsvillaens banner', (82.0, -615.5), (84.2, -617.6), (.10, .21, .33), ((.5, .7, 2.4, .32, 'VÆRKEDSVILLAEN', '#ffffff'),))
for i, p in enumerate(((56.2, -594.5), (61.7, -599.2), (66.4, -603.3), (78.9, -612.6), (80.8, -614.3))): h, F = rhx(N + 'murpillen %d' % i, R_(J(p[0] - .25, p[1] - .25), J(p[0] + .25, p[1] - .25), J(p[0] + .25, p[1] + .25), J(p[0] - .25, p[1] + .25)), 0, 1.4, MURM); h.lid([y.a for y in F], 1.42, (.30, .29, .27)); slut(h)
for i, p in enumerate(((58.9, -600.0), (68.0, -606.4), (53.2, -595.2), (70.0, -609.6))): h = pallestak(10 + i, p, -.7, 1); a = (math.cos(-.7), math.sin(-.7)); h.block(ccw([(p[0] + x * a[0] - y * a[1], p[1] + x * a[1] + y * a[0]) for x, y in ((-.5, -.32), (.5, -.32), (.5, .32), (-.5, .32))]), .145, .62, (.22, .10, .068), (.09, .075, .05)); slut(h); _busk(N + 'plantekassens busk %d' % i if 0 else 'plantekassens busk %d' % i, p, .9, 1.25, SOM[i], 19240 + i)
hjs = [(77.3 + .62 * i, -619.5 + .15 * i) for i in range(4)]
for i, (x, y_) in enumerate(hjs): h = ny(N + 'cyklen ved nr. 27, %d' % i); c = ((.05, .09, .2), SRT, (.25, .04, .04), (.35, .35, .36), (.06, .14, .09))[i]; a, b_ = (x, y_), (x + .25, y_ + 1.65); [[y.poly([(.34 + k * 1.0 + .33 * math.cos(math.pi * j / 7), .34 + .33 * math.sin(math.pi * j / 7)) for j in range(14)], SRT, .01), y.poly([(.34 + k * 1.0 + .28 * math.cos(math.pi * j / 7), .34 + .28 * math.sin(math.pi * j / 7)) for j in range(14)], (.20, .205, .20), .02)] for y in (h.face(a, b_), h.face(b_, a)) for k in (0, 1)]; O4.bar(h, W_(a, b_, .3), W_(a, b_, .75), .05, .78, c, c) if 0 else [y.box(.5, 1.25, .62, .68, c, .02, -.02) for y in (h.face(a, b_),)]; h.parts = [LineString([a, b_]).buffer(.05)]; slut(h)

# ---- the corner of Sydhavnsgade: direction board, blue bicycle sign, cabinet; belt of bushes along the field
h = ny(N + 'vejviserportalen'); A, Z = (103.3, -643.9), (105.9, -646.0); [O4.ror(h, p, .08, 0, 4.6, ZN, 8) for p in (A, Z)]
for y, t in ((h.face(A, Z), 1), (h.face(Z, A), 0)):
    y.rect(-.3, y.L + .3, 2.2, 4.5, (.50, .51, .50), .09); w = y.L
    if t: y.rect(-.2, w + .2, 2.3, 4.4, HVT, .10); [(y.label(w / 2, z, w * .85, .34, .115, s_, '#9d1c1c', '')) for z, s_ in ((3.95, 'Centrum'), (3.35, 'Havnen'), (2.75, 'Gedser'))]
h.parts = [Point(A).buffer(.1), Point(Z).buffer(.1)]; slut(h)
rund('cykelskiltet ved Sydhavnsgade', *J(101.8, -640.6), .8, BLAA, BLAA, cyk); skabt('teknikskabet ved Sydhavnsgade', *J(100.0, -645.4), 1.3, 1.35, (.16, .165, .155), .5); skabt('teknikskab 2 ved Sydhavnsgade', *J(98.0, -645.0), .8, 1.1, (.060, .095, .055))
[busk('krattet langs marken %d' % i, p, 2.8 + .5 * (i % 2), 1.9 + .6 * ((i * 2) % 3), SOM[(i * 2) % 7], 19250 + i) for i, p in enumerate(((120.5, -707.0), (118.0, -710.5), (121.5, -712.5), (117.0, -715.5), (120.5, -718.0), (116.5, -721.0), (113.5, -708.5), (110.0, -710.5), (106.5, -711.0), (102.5, -712.0), (98.0, -713.0), (66.5, -700.5), (65.0, -692.0), (67.0, -706.0)))]
straa('det høje græs ved marken', [vp(262 + .9 * i, 9.6 + .3 * (i % 3)) for i in range(46)], 22, .45)

# ================= Uno-X and Ejning
ORA = (.47, .098, .022); h = ny(N + 'Uno-X, taget'); CA = ccw([(137.0, -670.5), (151.7, -664.6), (157.3, -680.4), (141.6, -688.2)]); h.block(CA, 5.25, 6.1, ORA, (.30, .29, .27)); h.quad([(*p, 5.24) for p in CA[::-1]], (.95, .85, .58)); CI = [W_(p, (146.9, -676.0), .08) for p in CA]
for a, c in zip(CA, CA[1:] + CA[:1]): y = h.face(a, c); y.rect(0, y.L, 5.25, 5.36, (.58, .57, .54), .01); y.rect(0, y.L, 5.95, 6.1, (.54, .125, .03), .01)
KO = ((143.3, -674.8), (146.8, -685.0), (150.7, -678.7), (147.6, -669.6)); [(O4.ror(h, p, .17, 0, 5.25, HVID, 10), O4.ror(h, p, .2, 0, .5, (.20, .20, .20), 10)) for p in KO]; [h.quad([(p[0] + x, p[1] + y, 5.2) for x, y in ((-.5, -.25), (-.5, .25), (.5, .25), (.5, -.25))], (.95, .93, .80)) for p in ((144.0, -672.0), (149.0, -673.5), (146.2, -680.5), (151.5, -678.0))]; h.parts = [Point(p).buffer(.2) for p in KO]; slut(h)
def pumpe(i, p, v):
    h = ny(N + 'Uno-X, standeren %d' % i); a = (math.cos(v), math.sin(v)); R = ccw([(p[0] + x * a[0] - y * a[1], p[1] + x * a[1] + y * a[0]) for x, y in ((-.55, -.3), (.55, -.3), (.55, .3), (-.55, .3))]); h.block(ccw([(p[0] + x * a[0] - y * a[1], p[1] + x * a[1] + y * a[0]) for x, y in ((-1.1, -.55), (1.1, -.55), (1.1, .55), (-1.1, .55))]), 0, .14, PLN, PLN); h.block(R, .14, 1.95, (.50, .33, .03), (.50, .33, .03))
    for c, d in zip(R, R[1:] + R[:1]): y = h.face(c, d); (y.rect(.08, y.L - .08, .3, 1.05, ORA, .02), y.rect(.12, y.L - .12, 1.2, 1.75, SRT, .02), y.rect(.2, y.L - .2, 1.35, 1.62, (.30, .36, .33), .03)) if y.L > .9 else y.rect(.1, y.L - .1, .5, 1.3, SRT, .03)
    h.parts = [Polygon(R).buffer(.2)]; slut(h)
[pumpe(i, p, -1.22) for i, p in enumerate(((144.0, -677.0), (146.0, -682.5), (148.6, -672.6), (150.0, -676.4)))]
h = ny(N + 'Uno-X, prissøjlen'); p = vp(290.6, -10.6); a = (.28, -.96); w = 1.5; P = [(p[0] + k * w / 2 * a[0], p[1] + k * w / 2 * a[1]) for k in (-1, 1)]; d = (-a[1] * .22, a[0] * .22); h.block(ccw([(P[0][0] + d[0], P[0][1] + d[1]), (P[1][0] + d[0], P[1][1] + d[1]), (P[1][0] - d[0], P[1][1] - d[1]), (P[0][0] - d[0], P[0][1] - d[1])]), 0, 7.2, ORA, ORA)
for y in (h.face(*P), h.face(*P[::-1])):
    y.label(w / 2, 6.65, 1.2, .42, .23, 'Uno X', '#ffffff', ''); y.label(w / 2, 6.15, 1.1, .22, .23, 'Automat', '#ffffff', ''); y.rect(.12, w - .12, 3.9, 5.75, (.018, .018, .02), .23); [y.label(w / 2, z, 1.15, .36, .25, t + '  ' + v.replace('.', ','), '#ffb14a', '') for z, t, v in ((5.4, '95', '13.79'), (4.82, 'D', '12.69'), (4.25, '95+', '14.59'))]; y.rect(0, w, 0, .25, GR, .23)
h.parts = [LineString(P).buffer(.22)]; slut(h)
PNL, PNM = (.40, .41, .40), (.29, .30, .295); UB = [(150.3, -673.6), (153.84, -683.49), (165.3, -679.4), (163.8, -680.3)]
a, c = (150.3, -673.6), (157.7, -694.3); K1 = W_(a, c, 10.5 / 22.0); R = R_(J(*a), J(*K1), J(K1[0] + 13.0, K1[1] + 4.7), J(161.8, -674.7), J(156.0, -676.8), J(154.4, -672.2)); h, F = rhx(N + 'Uno-X, butikken', R, 0, 4.1, PNL); plan_(h, [y.a for y in F], 4.12, FELT); f = side_(F, J(*a), J(*K1)); w = kar(f, a)
for y in F: [y.rect(x, x + .04, .2, 3.7, PNM, .012) for x in [1.2 * i for i in range(1, int(y.L / 1.2) + 1)]]; y.box(-.05, y.L + .05, 3.7, 4.2, (.47, .475, .465), .12, 0); y.rect(0, y.L, 0, .25, GR, .03)
[vin(f, w(x), w(x + 1.75), 1.0, 2.9, 1, (.20, .21, .215)) for x in (.5, 2.4, 4.3)]; f.rect(min(w(6.4), w(8.3)), max(w(6.4), w(8.3)), .05, 2.9, (.06, .08, .09), .04); f.box(w(7.35) - .04, w(7.35) + .04, .05, 2.9, (.45, .46, .46), .06, 0); vin(f, w(8.6), w(10.0), 1.0, 2.9, 1, (.20, .21, .215)); slut(h)
R = R_(J(*K1), J(*c), J(167.6, -690.8), J(164.6, -682.7)) if 0 else R_(J(*K1), J(*c), J(167.6, -690.8), J(K1[0] + 10.0, K1[1] + 3.6)); h, F = rhx(N + 'Ejning', R, 0, 5.3, PNL); plan_(h, [y.a for y in F], 5.32, FELT); f = side_(F, J(*K1), J(*c)); w = kar(f, K1)
for y in F: [y.rect(x, x + .04, .2, 4.9, PNM, .012) for x in [1.2 * i for i in range(1, int(y.L / 1.2) + 1)]]; y.box(-.05, y.L + .05, 4.95, 5.4, (.47, .475, .465), .10, 0); y.rect(0, y.L, 0, .25, GR, .03)
f.rect(min(w(1.0), w(4.3)), max(w(1.0), w(4.3)), 3.55, 4.35, HVT, .05); f.label(w(2.65), 3.95, 2.7, .55, .06, 'EJNING', '#1d2b4a', ''); vin(f, w(1.0), w(4.2), 1.1, 2.8, 3, (.20, .21, .215)); a_, b_ = sorted((w(5.7), w(9.9))); f.rect(a_, b_, 0, 4.1, (.50, .51, .50), .04); [[f.rect(a_ + .1 + (b_ - a_ - .1) * i / 4, a_ + (b_ - a_ - .1) * (i + 1) / 4, .15 + .8 * j, .85 + .8 * j, (.07, .09, .10) if j > 0 else (.40, .41, .41), .05) for i in range(4)] for j in range(5)]; slut(h, ('Ejning', 'butik', 'car', vp(313, -20)))
rund('parkering forbudt ved Uno-X', *J(140.2, -689.6), 1.25, (.34, .03, .03), BLAA, lambda y: None); [vskilt('p-tavlen ved Uno-X %d' % i, *J(*p), 'P', SRT, '#ffffff', .55, .7, 1.7, 1.25) for i, p in enumerate(((134.9, -666.2), (138.6, -682.0)))]
h = ny(N + 'den grå p-skive'); p = vp(325.2, -10.6); O4.ror(h, p, .04, 0, 2.6, ZN, 7); P = [(p[0] + k * .45 * .9, p[1] + k * .45 * .43) for k in (-1, 1)]; [(y.poly([(.45 + .45 * math.cos(math.pi * i / 12), 2.5 + .45 * math.sin(math.pi * i / 12)) for i in range(24)], (.10, .125, .115), .04), y.label(.45, 2.5, .5, .5, .05, 'P', '#ffffff', '')) for y in (h.face(*P), h.face(*P[::-1]))]; h.parts = [Point(p).buffer(.05)]; slut(h)
[busk('den store busk ved sporet %d' % i, p, w, z, SOM[c], 19270 + i) for i, (p, w, z, c) in enumerate((((156.0, -708.6), 4.6, 4.2, 4), ((160.0, -708.4), 4.4, 4.6, 0), ((163.6, -707.2), 4.0, 3.6, 5), ((167.6, -705.0), 3.6, 3.0, 1)))]
def autov(n, P, z=.72):                                                                                    # crash barrier: folded steel rail on posts
    h = ny(N + n); c = (.33, .345, .35)
    for a, b_ in zip(P, P[1:]):
        for y in (h.face(a, b_), h.face(b_, a)): y.box(0, y.L, z - .30, z - .19, c, .05, -.02); y.box(0, y.L, z - .11, z, c, .05, -.02); y.rect(0, y.L, z - .19, z - .11, (.22, .23, .235), .02); j = max(1, round(y.L / 2)); [y.box(y.L * i / j - .05, y.L * i / j + .05, 0, z, (.26, .27, .275), .02, -.03) for i in range(j)]
    h.parts = [LineString(P).buffer(.1)]; slut(h)
autov('autoværnet ved sporet', [vp(340.5, -16.0), vp(343.5, -13.0), vp(348, -12.0), vp(354, -12.6)]); autov('autoværnet mod tankene', [vp(356, 17.5), vp(364, 15.8), vp(378, 16.0), vp(392, 16.6), vp(405, 17.6)])
[busk('krattet foran tankene %d' % i, vp(355 + 3.1 * i, 19.6 + .8 * (i % 3)), 3.4 + .4 * (i % 2), 3.2 + .7 * ((i * 2) % 4), SOM[(i * 3) % 7], 19280 + i) for i in range(16)]

# ================= Markedsgade's mouth: kerbed island with three red and white posts and the one-way sign; kerbed nose at the lights
def oe(n, P, z=.14, c=(.28, .275, .26)): h = ny(N + n); R = ccw(P); h.block(R, 0, z, (.36, .355, .335), c); h.parts = [Polygon(R)]; slut(h)
oe('helleanlægget ved Markedsgade', [(129.7, -632.3), (133.3, -632.3), (132.9, -634.5), (130.9, -642.1), (129.5, -642.1)], .14, (.11, .13, .05)); oe('hellen ved krydset', [(139.5, -711.2), (142.6, -715.3), (146.3, -723.2), (140.0, -714.8)], .14, (.25, .20, .17))
for i, p in enumerate(((130.3, -633.2), (132.6, -633.4), (130.5, -640.6))): h = ny(N + 'den rød-hvide pæl %d' % i); [O4.ror(h, p, .10, .30 * k + .14, .30 * k + .44, (.42, .04, .03) if k % 2 == 0 else HVT, 9) for k in range(5)]; h.parts = [Point(p).buffer(.1)]; slut(h)
vskilt('ensrettet, Markedsgade', *J(131.4, -634.6), 'Ensrettet', BLAA, '#ffffff', 1.1, .42, 1.35, 2.18); vskilt('ensrettet, Markedsgade 2', *J(131.45, -634.7), 'Undtaget cykler', BLAA, '#ffffff', 1.0, .36, .92, 2.18)
h = ny(N + 'det grå skilt på hellen'); p = (141.2, -714.5); O4.ror(h, p, .04, .1, 1.5, ZN, 7); P = [(p[0] + k * .3 * .8, p[1] + k * .3 * .6) for k in (-1, 1)]; [y.poly([(.3 + .3 * math.cos(math.pi * i / 12), 1.35 + .3 * math.sin(math.pi * i / 12)) for i in range(24)], (.25, .28, .32), .04) for y in (h.face(*P), h.face(*P[::-1]))]; h.parts = [Point(p).buffer(.05)]; slut(h)
trekant('vigeskiltet ved Strandgade', vp(108.6, -9.2), 1.1)
h = ny(N + 'advarselstavlen ved Strandgade'); p = vp(110.4, -12.4); O4.ror(h, p, .035, 0, 2.7, ZN, 7); P = [(p[0] + k * .5 * .65, p[1] - k * .5 * .76) for k in (-1, 1)]
for y in (h.face(*P), h.face(*P[::-1])): y.poly([(.05, 1.95), (.95, 1.95), (.5, 2.72)], (.36, .03, .03), .045); y.poly([(.20, 2.04), (.80, 2.04), (.5, 2.56)], (.60, .42, .05), .055); y.rect(.47, .53, 2.16, 2.4, SRT, .065)
h.parts = [Point(p).buffer(.05)]; slut(h)
for i, (p, z) in enumerate([(vp(s, 8.9), 8.0) for s in (52, 92.5, 133.5, 176.5)] + [(vp(238.5, 10.4), 8.0), (vp(281.0, 8.7), 8.0), (vp(305.0, 9.4), 8.0), (vp(147.5, -15.0), 4.6), (vp(157.3, -15.2), 4.6), (vp(221.0, -9.3), 8.0), (vp(256.5, -11.2), 8.0), (vp(366.0, 14.6), 8.0), (vp(395.0, 14.9), 8.0)]): lam(141 + i, p, z)
h = ny(N + 'den dobbelte lampe på havnen'); p = vp(23.5, 15.5); O4.ror(h, p, .09, 0, 9.0, (.20, .22, .23), 8); [h.block(ccw([(p[0] + k * .1 + x, p[1] + y) for x, y in ((0, -.14), (k * 1.3, -.14), (k * 1.3, .14), (0, .14))]), 8.9, 9.05, (.20, .22, .23), (.20, .22, .23)) for k in (-1, 1)]; h.parts = [Point(p).buffer(.12)]; slut(h)

# ================= road paint
MAL = (.50, .50, .48); ZP = .09; h = ny(N + 'vejmalingen')
def fl(P, c, z=ZP): Q = [(*p, z) for p in (P if Polygon(P).exterior.is_ccw else P[::-1])]; h.quad(Q + Q[-1:] if len(Q) == 3 else Q, c)            # a triangle repeats its last corner: the page reads four per face
def tand_(f0, f1, o, ud, k=.5): n = max(1, int(abs(f1 - f0) / (2 * k))); [fl([vp(f0 + (f1 - f0) * (i + .1) / n, o), vp(f0 + (f1 - f0) * (i + .7) / n, o), vp(f0 + (f1 - f0) * (i + .4) / n, o + ud)], MAL) for i in range(n)]       # give-way teeth
def pil(s, o, v=1, sving=0):                                                                               # lane arrow; v = direction of travel, sving = +1 bends towards larger o
    f = lambda x, z: vp(s + v * z, o + x); str_(f, (0, 0), (0, 2.4), .16, MAL)
    if sving: str_(f, (0, 2.3), (sving * .55, 3.0), .16, MAL); fl([f(sving * .3, 3.3), f(sving * .75, 2.65), f(sving * 1.25, 3.4)], MAL)
    else: fl([f(-.35, 2.3), f(.35, 2.3), f(0, 3.6)], MAL)
[cykel(s, o, v) for s, o, v in ((22, -5.0, -1), (47, -5.0, -1), (74, -5.0, -1), (104, -5.3, -1), (140, -5.4, -1), (182, -5.4, -1), (226, -5.4, -1), (30, 4.1, 1), (66, 4.1, 1), (102, 4.1, 1), (150, 4.1, 1), (212, 4.15, 1), (282, 4.15, 1), (272, -5.4, -1))]
[pil(s, .85, 1, -1) for s in (82, 100)]; [pil(s, 8.3, 1, 1) for s in (322,)]; [pil(s, 4.6, 1) for s in (322,)]
tand_(158.5, 170.5, -6.9, -.8); tand_(114, 130, -7.0, -.8); tand_(225.5, 241.5, 5.4, .8)
HW = Polygon([(99.6, -610.1), (104.9, -613.9), (117.0, -622.4), (122.8, -628.5), (126.4, -626.5), (125.5, -623.3)]).buffer(0)
def skrav(P, v, d=1.7, w=.55):                                                                             # diagonal hatching clipped to an outline
    c = P.centroid; a, n_ = (math.cos(v), math.sin(v)), (-math.sin(v), math.cos(v)); R = P.exterior
    for i in range(-14, 15):
        q = (c.x + n_[0] * d * i, c.y + n_[1] * d * i); S = Polygon([(q[0] + x * a[0] + y * n_[0], q[1] + x * a[1] + y * n_[1]) for x, y in ((-30, -w / 2), (30, -w / 2), (30, w / 2), (-30, w / 2))]).intersection(P)
        for g in getattr(S, 'geoms', [S]):
            if g.area > .05: T = list(g.convex_hull.exterior.coords)[:-1]; [fl([T[0], T[j], T[j + 1]], MAL) for j in range(1, len(T) - 1)]
def ramme(P, w=.18): R = list(P.exterior.coords); [str_(lambda x, y: (x, y), a, b_, w, MAL) for a, b_ in zip(R, R[1:]) if math.dist(a, b_) > .05]
skrav(HW, .35); MH = Polygon([vp(315, 1.2), vp(320, .1), vp(327, 0), vp(336, 0), vp(336, 2.7), vp(327, 2.6), vp(320, 2.0)]).buffer(0); skrav(MH, .1); ramme(MH); MH2 = Polygon([(125.6, -640.6), (129.2, -642.8), (130.8, -642.6), (128.6, -646.4)]).buffer(0); skrav(MH2, .9, 1.3, .4)
h.parts = [Point(vp(4, 7.4)).buffer(.03)]; slut(h)
L2 = lambda a, c, o: (2, baand(a, c, o), 0); L1_ = lambda a, c, o: (1, baand(a, c, o), 0)
LIN = [L2(8, 100, -4.3), L1_(100, 113, -4.3), L2(113, 131, -4.3), L1_(131, 157.5, -4.3), L2(157.5, 171.5, -4.3), L1_(171.5, 232, -4.3), L2(232, 262, -4.3), L1_(262, 334, -4.3), L2(8, 76, -.5), L1_(76, 114, -.75), L1_(78, 114, 2.45), L2(114, 200, -.5), L1_(200, 224, -.62), L1_(200, 224, -.32), L2(224, 246, -.5), L1_(246, 316, -.45), L2(20, 205, 3.35), L1_(205, 223, 3.35), L2(223, 245, 3.35), L1_(245, 300, 3.35), L2(316, 338, 6.8)]
BAY = [(1, [vp(s, -8.9), vp(s, -13.9)], 0) for s in [18 + 2.55 * i for i in range(22)]] + [(1, [vp(s, -8.3), vp(s, -13.3)], 0) for s in [82 + 2.5 * i for i in range(7)]]

def kv_(s): X = ((0, 4.85), (134, 4.85), (142, 4.6), (200, 4.6), (210, 4.85), (295, 4.85), (300, 4.9), (306, 5.6), (314, 7.7), (321, 9.0), (331, 10.3), (341, 12.2)); i = max(0, sum(s >= x for x, _ in X) - 1); i = min(i, len(X) - 2); (a, p), (b_, q) = X[i], X[i + 1]; return p + (q - p) * min(1, (s - a) / (b_ - a))
def vk(a, c, d, st=6): S = sorted(set(led(a, c) + [a + st * i for i in range(1, int((c - a) / st)) if all(abs(a + st * i - v) > 1.5 for v in VS)])); return [vp(s, kv_(s) + d) for s in S]
def fl2(a, c, o0, o1): return Polygon(baand(a, c, o0) + baand(a, c, o1)[::-1]).buffer(0)
A0, A1 = 30.0, 333.0
NYTRAE = [(-50.5, -494.2, .62), (-43.4, -496.2, .68), (-35.4, -503.4, .66), (*vp(104.5, 10.6), .5)] + [(139.5 + 3.4 * i, -655.0 + 1.4 * (i % 3) + .9 * i, .78 + .07 * (i % 3)) for i in range(7)] + [(112.6, -610.0, .8), (115.6, -612.0, .72)] + [(*vp(357 + 5.4 * i, 22.5 + 1.3 * (i % 2)), .95 + .1 * (i % 3)) for i in range(9)] + [(119.0, -720.0, .8), (108.0, -712.0, .7), (161.0, -713.5, .6)]
ART = [(x, y, 2, 0) for x, y, _ in NYTRAE[4:11]] + [(x, y, 0, 2) for x, y, _ in NYTRAE[13:22:3]] + [(x, y, 0, 0) for x, y, _ in NYTRAE[:4]]
TREES = {}; SKILTE = [(115.44, -639.72, 'Fejøgade', 2), (109.47, -620.68, 'Fejøgade', 2), (101.0, -625.71, 'Sydhavnsgade', 2), (125.25, -638.6, 'Markedsgade', 2), (19.17, -549.52, 'Fejøgade', 2), (16.37, -546.78, 'Fejøgade', 2), (20.75, -538.11, 'Strandgade', 2), (-65.28, -458.83, 'Fejøgade', 2), (153.8, -724.62, 'Fejøgade', 2), (155.66, -727.04, 'Fejøgade', 2)]
NYSKILT = [(*vp(112.0, -11.0), 2.3, 'Strandgade'), (*vp(112.6, -9.0), -.85, 'Fejøgade'), (133.2, -637.0, .9, 'Markedsgade'), (*vp(243.5, 9.0), .5, 'Sydhavnsgade'), (*vp(8.0, 9.5), 2.35, 'Fejøgade'), (*vp(262.5, -10.3), 1.9, 'Fejøgade')]
def _b(k, s, o, v=1):                                                                                      # parked car standing across the street, nose towards the house
    a, b_ = vp(s, o), vp(s, o - 1); return (*a, math.atan2(b_[0] - a[0], b_[1] - a[1]) + (0 if v else math.pi), 8811 + 977 * k)
CARS = [_b(630 + i, s, -11.4, i % 3) for i, s in enumerate((19.3, 37.1, 52.4, 55.0, 62.6, 67.7, 70.3))] + [_b(640 + i, s, -10.8, i % 2) for i, s in enumerate((83.2, 90.8, 95.8))] + [_b(645 + i, s, o, i % 2) for i, (s, o) in enumerate(((13.5, 18.5), (17.0, 18.8), (33.0, 17.2)))]
KLASSE = {}
SYD = [(99.0, -637.0), (103.5, -631.0), vp(236, 3.0)]
STRIBER = [(9, baand(44.8, 342.0, -.9), 11.5), (9, baand(0.5, 44.8, -.9), 11.5), (9, baand(0.5, 101.0, -10.2), 7.4), (9, [vp(s, (kv_(s) - 3.7)) for s in (298, 302.7, 306, 310, 314, 318, 321.4, 326, 331, 336, 341)], 7.5),
           (9, [vp(122.5, -5.5), (26.8, -540.8), (36.5, -534.4)], 9.0), (9, [vp(164.3, -5.5), vp(164.5, -14.5)], 12.5), (9, [vp(252, -5.0), (129.0, -627.5), (135.0, -620.0)], 8.0), (9, SYD, 9.5), (9, baand(1, 40, 11.8), 14.0), (9, [(-56.2, -506.8), (-46.0, -499.8)], 8.5), (9, [(143.6, -664.6), (147.0, -680.0), (151.2, -697.0)], 15.5),
           (9, [(43.5, -590.5), (36.5, -582.5)], 8.0), (9, [(66.5, -603.0), (58.0, -595.5), (49.5, -592.5)], 6.0),
           (7, vk(40.5, 223.5, 1.7), 3.3), (7, vk(246.0, 333.0, 1.7), 3.3), (7, baand(133.0, 157.5, -15.0), 2.6), (7, baand(171.0, 243.0, -14.9 + 2.4), 2.0), (7, baand(271.0, 333.0, -8.3), 3.2), (9, [(98.6, -612.1), (111.5, -618.8), (124.5, -625.4)], 5.0), (9, [(127.4, -647.5), (129.4, -639.0), (134.5, -630.0)], 5.6), (9, [(113.5, -623.5), (120.5, -628.0), (126.5, -631.0)], 5.0), (9, [(124.6, -641.5), (126.3, -636.5), (128.5, -631.0)], 5.0),
           (3, vk(40.5, 223.5, .08), .16), (3, vk(246.0, 333.0, .08), .16), (3, baand(133.0, 157.5, -6.72), .16), (3, baand(171.5, 225.5, -6.72) + [(99.5, -609.8), (125.7, -623.0)], .16), (3, baand(271.0, 333.0, -6.72), .16), (8, baand(133.5, 155.0, -17.8), 2.2), (8, [(103.5, -706.2), (113.0, -707.6), (124.0, -705.0)], 3.4), (8, [(145.4, -706.4), (165.0, -697.1), (190.0, -685.2)], 2.8)] + LIN + BAY
OSM = (159540344, 454207219, 454207214, 454207215, 454207210, 302297155, 454207204, 1425221161)
_G = lambda i: Polygon(G._way(i)).buffer(.1)
CLEAR = [_G(i) for i in OSM]
SAND, MARK, ASF = (128, 114, 90), (88, 72, 54), (96, 95, 94)
GRUND = Polygon(baand(56.0, 189.0, 8.4) + [(55.5, -593.0), (51, -596), (-39, -627), (-51.5, -566), (-57.5, -532), (-56.5, -517.5), (-43, -520.5), (-28.5, -509.0)]).buffer(0)
GAARD = Polygon([(55.5, -593.0)] + baand(190.0, 222.0, 8.4) + [(88.5, -632.0), (71.2, -634.6), (64.0, -606.3), (11.0, -619.5), (13.0, -610.0), (51, -596)]).buffer(0)
AGER = Polygon([(97.0, -650.0), (114.0, -651.5), (118.5, -668.0), (124.5, -690.0), (124.0, -701.5), (78.0, -701.5), (70.0, -696.0), (84.0, -686.0), (76.0, -654.0), (92.0, -649.5)]).buffer(0)
PAVED = [(Polygon([(84.0, -616.0), (90.0, -613.5), (100.0, -622.5), (104.5, -629.0), (99.0, -635.5), (93.0, -640.0), (78.0, -636.5), (77.0, -633.0)]), ASF), (GRUND, SAND), (GAARD, ASF), (AGER, MARK), (Polygon(baand(0.5, 101.0, -6.5) + baand(0.5, 101.0, -17.5)[::-1]).buffer(0), ASF), (Polygon([(-68.5, -460.0), (-70.5, -482.0), (-60.5, -499.5), (-52.5, -492.2), (-44.0, -492.0)] + baand(0.5, 44.0, 5.0)[::-1]).convex_hull, ASF), (Polygon([(136.5, -667.0), (150.5, -661.5), (158.0, -694.0), (143.0, -699.5)]), ASF)]
LAWNS = [fl2(132.5, 157.0, -6.7, -13.8), fl2(171.5, 243.0, -6.7, -11.4).difference(Polygon([(99.4, -609.9), (125.8, -623.0), (128, -632), (112, -625)]).buffer(.3)), Polygon([(9.9, -525.7), (15.5, -521.2), (28.3, -535.2), (21.6, -535.2)]), fl2(262.0, 290.0, -9.9, -30.0), fl2(246.0, 333.0, 8.3, 11.5), Polygon([(96.5, -643.0), (108.0, -633.5), (113.5, -640.0), (117.5, -652.0), (97.0, -650.0)]), Polygon([(97.0, -702.0), (126.0, -702.0), (131.0, -716.0), (122.0, -727.0), (96.0, -716.0)]), fl2(355.0, 406.0, 15.0, 27.0), Polygon([(-27.5, -509.0), (-38.0, -500.0), (-47.0, -494.0), (-56.0, -496.0), (-58.5, -506.0), (-55.0, -515.0), (-40.0, -513.0)]), Polygon([(150.0, -699.5), (170.0, -708.0), (160.0, -718.0), (148.5, -706.0)])]
EGNE = unary_union([fl2(2, 335, -19, 9), GRUND, GAARD, AGER, Polygon([(-70, -462), (-70, -500), (-56, -520), (-25, -512), (-40, -485), (-60, -458)]), Polygon([(131, -661), (152, -658), (170, -690), (150, -705), (135, -700)])] + [_G(i) for i in OSM])
FORTOV = ((5.1, 8.0),)
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
fri(HOUSES, vp, 42.0, 222.0, FORTOV, led, .5)
