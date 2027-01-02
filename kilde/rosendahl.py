# Rosendahlsgade from the roundabout at Østre Alle to the lights at Vesterskovvej, house by house: the corner flats Bispegade 39, nos. 1-27 on the west side, nos. 4-28 on the east side, the grass verges with young trees, the two chicanes, road paint, signs, fences and hedges.
# Seen on Street View October 2025 along the whole street. Guessed: backs, back gardens, most side windows, the ground floor of no. 28 and what hedges, trees and parked cars hide. The scaffold round the east corner flats (no. 43, oestrealle.py) is left out. The white corner house (tankstation.py) and the signals belong to the crossing.
# vp(s, o) = metres from the roundabout along the bent OSM line, o > 0 = EAST (even numbers); J(x, y) lets a helper take map metres. Kerbs at o -4.6 and 5.7.
import fejoe, sys
globals().update({k: v for k, v in vars(fejoe).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); k0 = len(S3); random.seed(241); N = 'Rosendahlsgade '
V = [(906.5, -389.9), (908.3, -382.7), (914.6, -352.4), (915.8, -341.5), (918.5, -316.7), (926.8, -240.3), (929.5, -216.1), (937.1, -150.2), (938.5, -140)]; S_ = [0]
for a, b_ in zip(V, V[1:]): S_.append(S_[-1] + math.dist(a, b_))
VS = S_[1:-1]; L_ = S_[-1]; U_ = (1.0, 0.0)
def _u(i): a, b_ = V[i], V[i + 1]; d = math.dist(a, b_); return ((b_[0] - a[0]) / d, (b_[1] - a[1]) / d)
def vp(s, o):
    if s >= 4000: return (s - 5000, o)                                                                     # map metres, see J
    i = max(i for i in range(len(V) - 1) if s >= S_[i] - .01 or i == 0); u = _u(i); d = s - S_[i]
    if i and abs(d) < .02: w = _u(i - 1); m = (u[0] + w[0], u[1] + w[1]); l = math.hypot(*m); m = (m[0] / l, m[1] / l); k = 1 / (m[0] * u[0] + m[1] * u[1]); return (V[i][0] + m[1] * o * k, V[i][1] - m[0] * o * k)
    return (V[i][0] + u[0] * d + u[1] * o, V[i][1] + u[1] * d - u[0] * o)
pt = vp
def J(x, y): return (x + 5000, y)
def so(p): L = LineString(V); s = L.project(Point(p)); i = max(i for i in range(len(V) - 1) if s >= S_[i] - .01 or i == 0); u = _u(i); return s, (p[0] - V[i][0]) * u[1] - (p[1] - V[i][1]) * u[0]
def led(s0, s1): return [s0] + [v for v in VS if s0 + .6 < v < s1 - .6] + [s1]
def baand(a, b_, o): return [vp(s, o) for s in led(a, b_)]
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kv kl _P M skab'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx plader silh grædepil'); _om(sys.modules['tvaer'], 'hm'); _om(E3, 'ccw staak sten'); _om(sys.modules['tesdorpf'], 'liste brev'); _om(nbouley, 'sok trin'); _om(moelle, 'plan_'); _om(sys.modules['ryesgade'], 'rende')
_om(thorsen, 'vg kae bag side bue_ tag fri'); _om(thorsen2, 'frontgavl tand ind hh hv_ kant_ pil_ kasse hegn flade sten_klods'); _om(nbouley3, 'ryk_ind')
_om(hpjens, 'R_ flad side_ gran vskilt skur'); _om(nielsen, 'slutp rk skabt'); _om(hemming, 'kant2 hjul spand hvp rund cyk mot')
_busk = types.FunctionType(sys.modules['engboul'].busk.__code__, globals(), '_busk', sys.modules['engboul'].busk.__defaults__); _om(pmoller, 'lam kar vin trekant str_ cykel'); _om(fejoe, 'busk port spids kugle straa fl'); busk = types.FunctionType(busk.__code__.replace(co_consts=tuple(1.35 if k == 2.15 else k for k in busk.__code__.co_consts)), globals(), 'busk', busk.__defaults__); _kugle = kugle      # leafy bushes from 1.35 m up
def kugle(*a): h = _kugle(*a); h.parts = h.parts or [Point(a[1]).buffer(.1)]; slut(h); return h
def S(n, s0, s1, o, D, e, c): return hm(n, vp(s0, -o), vp(s1, -o), D, e, c)                                # west side: x = s - s0
def E(n, s1, s0, o, D, e, c): return hm(n, vp(s1, o), vp(s0, o), D, e, c)                                  # east side: x = s1 - s
ORB, RBR, BRB, BRD = B(.40, .172, .095), B(.345, .135, .080), B(.300, .122, .076), B(.270, .108, .068); SAL, BRS = (.165, .072, .050), (.225, .092, .058)
TGO, TGR, TGB, TGS, TGM = (.44, .145, .058), (.36, .115, .052), (.235, .088, .050), (.050, .056, .068), (.215, .060, .046); BLYT = (.33, .36, .40); MRK = (.060, .036, .030); IR = (.045, .047, .050)
# ---- shared shapes
def tag_(h, q, L, D, P, roof, wall, zc=None, run=2.0, ov=.14, ao='d', x0=0, d0=0):                         # roof of any symmetric profile P = [(inset, z), ...] from the eave to the ridge; above zc the ends are hipped over `run` metres
    U, W_ = (L, D) if ao == 'd' else (D, L); pos = (lambda u, v: q(x0 + u, d0 + v)) if ao == 'd' else (lambda u, v: q(x0 + v, d0 + u)); top = P[-1][1]
    if zc is not None and not any(abs(z - zc) < .01 for _, z in P): i = next(i for i, (_, z) in enumerate(P) if z > zc); (a, za), (b_, zb) = P[i - 1], P[i]; P = P[:i] + [(a + (b_ - a) * (zc - za) / (zb - za), zc)] + P[i:]
    zc_ = top if zc is None else zc; vz = lambda z: -ov + (run + ov) * max(0, z - zc_) / max(.01, top - zc_)
    Q = [(P[0][0] - ov, P[0][1] - ov * (P[1][1] - P[0][1]) / (P[1][0] - P[0][0]) * .6)] + P[1:]
    for (a, za), (b_, zb) in zip(Q, Q[1:]):
        for X in (lambda k: k, lambda k: U - k): h.slope([(*pos(X(a), vz(za)), za), (*pos(X(a), W_ - vz(za)), za), (*pos(X(b_), W_ - vz(zb)), zb), (*pos(X(b_), vz(zb)), zb)], roof)
        if za >= zc_ - .01 and zc is not None:
            for v in (lambda z: vz(z), lambda z: W_ - vz(z)): h.slope([(*pos(a, v(za)), za), (*pos(U - a, v(za)), za), (*pos(U - b_, v(zb)), zb), (*pos(b_, v(zb)), zb)], roof)
    lo = [p for p in P if p[1] <= zc_ + .01]; G_ = lo + [(U - a, z) for a, z in lo[::-1]]
    if G_[len(lo) - 1] == G_[len(lo)] or abs(G_[len(lo) - 1][0] - G_[len(lo)][0]) < .01: G_.pop(len(lo))
    G_ = G_[::-1]
    for y in ([h.face(pos(0, 0), pos(U, 0)), h.face(pos(U, W_), pos(0, W_))] if ao == 'd' else [h.face(pos(U, 0), pos(0, 0)), h.face(pos(0, W_), pos(U, W_))]): y.poly(G_, wall)
def kl_(L, e, zm, k, top): return [(0, e), (.16, e + .5), (.36, e + 1.1), (k, zm), (L / 2, top)]           # the curved side of the big hipped houses: nearly upright tiles, then the flatter top
def fg(h, f, x0, x1, e, r, c, roof, back=4.5, o=.05): frontgavl(h, f, x0, x1, e, r, c, roof, back, o, .07, SAL)
def W3(f, x, z0, z1, w, m=2, fr=HVID, o=None): vg(f, x, z0, z1, w, 2 if w < 1.25 else 3 if w < 2.1 else 5, m, fr, SAL); f.rect(x - w / 2 - .06, x + w / 2 + .06, z1 + .05, z1 + .30, BRS, .012 if o is None else o)
def kar_(h, f, x0, x1, d, z0, z1, top, c, roof=BLYT, n=5, m=3, sk=.55, fr=HVID, rz=.3, kv_=.12, zk=0):       # bay window with slanting or square sides
    K = [(x0, 0), (x0 + sk, d), (x1 - sk, d), (x1, 0)]; R = [f.p(x, 0, o)[:2] for x, o in K]; Y = [h.face(a, b_) for a, b_ in zip(R, R[1:])]
    for i, y in enumerate(Y):
        y.rect(0, y.L, 0, top, c); w = y.L - (.14 if i == 1 else .2)
        if w > .3: y.box(.02, y.L - .02, z0 - .1, z0, SAL, .07, 0); y.window(y.L / 2, z0, z1, w, n if i == 1 else max(1, round(w / .5)), m, fr, .06, .04)
        y.box(-.06, y.L + .06, top - .14, top + .04, fr, kv_, 0); zk and y.window(y.L / 2, .25, zk, min(w, 1.3), 2, 1, fr, .05, .04) if i == 1 else None
    T = [(*f.p(x, 0, o * 1.12 + (.05 if o else 0))[:2], top + .03) for x, o in K]; U0, U1 = f.p(x0 + .3, top + rz, 0), f.p(x1 - .3, top + rz, 0); h.slope([T[0], T[1], U0, U0], roof); h.slope([T[1], T[2], U1, U0], roof); h.slope([T[2], T[3], U1, U1], roof); h.parts.append(Polygon(R).buffer(.02)); return Y
def rundt(f, x, z, w, hh_, o=.03, c=HVID, glas=GLASS):                                                     # round or oval window
    E_ = lambda k: [(x + k * w / 2 * math.cos(2 * math.pi * i / 16), z + k * hh_ / 2 * math.sin(2 * math.pi * i / 16)) for i in range(16)]; f.poly(E_(1.22), BRS, o); f.poly(E_(1), c, o + .01); f.poly(E_(.76), glas, o + .02); f.rect(x - .015, x + .015, z - .4 * hh_, z + .4 * hh_, c, o + .03); f.rect(x - .38 * w, x + .38 * w, z - .015, z + .015, c, o + .03)
def jtegn(f, x, z, o=.05): [f.box(x - .03, x + .03, z - .3 * i - .1, z - .3 * i, HVK, o + .06, o) for i in range(3)]   # the small white insulators under the gable
def tagv(h, f, x, t, e, k, w=.6, l=.8):                                                                    # skylight on the front slope: t = metres up the slope's foot, k = rise per metre
    P = lambda u, v: f.p(x + u, e + k * (t + v) + .09, -(t + v)); h.quad([P(-w / 2, 0), P(w / 2, 0), P(w / 2, l), P(-w / 2, l)], (.28, .30, .32)); P2 = lambda u, v: f.p(x + u, e + k * (t + v) + .12, -(t + v)); h.quad([P2(-w / 2 + .07, .07), P2(w / 2 - .07, .07), P2(w / 2 - .07, l - .07), P2(-w / 2 + .07, l - .07)], (.045, .06, .08))
def kvf(h, f, x, w, z, hv, d0, back, c=HVK, tagf=BLYT, n=3, pk=.22, side_c=BLYT, m=2):                     # flat dormer with a shallow pointed board on top
    a, b_ = x - w / 2, x + w / 2; f.poly([(a, z), (b_, z), (b_, z + hv), (x, z + hv + pk), (a, z + hv)], c, -d0); f.window(x, z + .16, z + hv - .08, w - .22, n, m, HVID, .06, -d0 + .03)
    for u in (a, b_): q = [f.p(u, z, -d0), f.p(u, z, -d0 - back), f.p(u, z + hv, -d0 - back), f.p(u, z + hv, -d0)]; h.quad(q, side_c); h.quad(q[::-1], side_c)
    for u, v in ((a - .1, x), (b_ + .1, x)): h.slope([f.p(u, z + hv - .02, -d0 + .14), f.p(v, z + hv + pk + .03, -d0 + .14), f.p(v, z + hv + pk + .03, -d0 - back - .3), f.p(u, z + hv - .02, -d0 - back)], tagf)
def garp(f, a, b_, z, c, k=.13): f.rect(a, b_, .05, z, c, .04); [f.rect(a + k * i, a + k * i + .015, .07, z, tuple(.55 * v for v in c), .05) for i in range(1, int((b_ - a) / k))]
def vipp(f, a, b_, z, c=HVK, n=4): f.rect(a, b_, .05, z, c, .04); [f.box(a, b_, .05 + z * i / n, .075 + z * i / n, tuple(.6 * v for v in c), .055, .03) for i in range(1, n)]
def gelt(h, f, x, w, z, d, c=IR): railing(h, f.p(x - w / 2, 0, .05)[:2], f.p(x - w / 2, 0, d)[:2], z, z + .9, c, .15); railing(h, f.p(x + w / 2, 0, .05)[:2], f.p(x + w / 2, 0, d)[:2], z, z + .9, c, .15)
PLH, PLL = (.33, .32, .30), (.44, .43, .40)

# ================= west side
# ---- Bispegade 39: the corner flats, orange-brown brick on two floors, hipped tile roof with zinc dormers
h, q, L, F = hm('Bispegade 39', vp(11.4, -8.9), vp(21.6, -9.2), 14.0, 6.85, ORB); f, r, b, l = F; valm(h, q, 0, L, 0, 14.0, 6.85, 4.0, TGO, .55); EK = (.27, .28, .29)
for y in F: y.rect(0, y.L, 0, .12, (.30, .29, .27), .03); y.box(-.5, y.L + .5, 6.66, 6.82, (.075, .068, .062), .52, 0); y.box(-.52, y.L + .52, 6.76, 6.90, EK, .62, .5); y.box(y.L * .46 - .05, y.L * .46 + .05, .1, 6.7, EK, .11, .03)
def br_(y, X, Z=((1.55, 2.95), (4.7, 6.1)), w=1.15): [vg(y, x, a, c, w, 2, 1, MRK, SAL) for x in X for a, c in Z]; [y.rect(x - w / 2, x + w / 2, c + .05, c + .28, tuple(.9 * v for v in ORB[:3]), .012) for x in X for a, c in Z]; [y.window(x, .12, .48, 1.05, 2, 1, MRK, .05, .03) for x in X]
br_(f, (2.25, 8.45)); br_(l, (1.8, 4.6, 9.4, 12.2)); br_(r, (2.0, 11.4)); br_(b, (2.0, 5.1, 8.3)); doer(l, 7.0, .1, 2.35, 1.05, MRK, .05, True); l.box(6.2, 7.8, 2.5, 2.62, EK, .8, 0)
for z in (1.5, 4.4, 7.3): r.box(4.2, 8.8, z - .18, z, (.40, .40, .39), 1.5, 0); railing(h, r.p(4.2, 0, 1.45)[:2], r.p(8.8, 0, 1.45)[:2], z, z + 1.0, (.50, .52, .53), .12); r.window(6.5, z + .05, z + 2.1, 3.2, 4, 1, MRK, .06, .04)
for y, x, w in ((f, 5.35, 6.2), (l, 7.0, 7.4), (b, 5.1, 5.0), (r, 6.5, 5.6)):                              # wide zinc dormer with a small gable at either end
    d0 = .55; z0 = 7.15; y.rect(x - w / 2, x + w / 2, z0, z0 + 1.45, (.42, .45, .48), -d0); [y.rect(x - w / 2 + .3 * i, x - w / 2 + .3 * i + .02, z0, z0 + 1.45, (.30, .32, .35), -d0 + .01) for i in range(1, int(w / .3))]
    for u in (x - w / 2 + .85, x + w / 2 - .85): y.poly([(u - .95, z0 + 1.45), (u + .95, z0 + 1.45), (u, z0 + 2.1)], (.46, .49, .52), -d0 + .05); y.window(u, z0 + .12, z0 + 1.45, 1.05, 2, 1, MRK, .06, -d0 + .03); [h.slope([y.p(u + s_ * 1.05, z0 + 1.40, -d0 + .18), y.p(u, z0 + 2.17, -d0 + .18), y.p(u, z0 + 2.17, -d0 - 3.2), y.p(u + s_ * 1.05, z0 + 1.40, -d0 - 2.2)], (.34, .37, .40)) for s_ in (-1, 1)]
    h.slope([y.p(x - w / 2, z0 + 1.48, -d0 + .1), y.p(x + w / 2, z0 + 1.48, -d0 + .1), y.p(x + w / 2, z0 + 1.56, -d0 - 2.2), y.p(x - w / 2, z0 + 1.56, -d0 - 2.2)], (.34, .37, .40))
    for u in (x - w / 2, x + w / 2): g = [y.p(u, z0, -d0), y.p(u, z0, -d0 - 2.2), y.p(u, z0 + 1.45, -d0 - 2.2), y.p(u, z0 + 1.45, -d0)]; h.quad(g, (.42, .45, .48)); h.quad(g[::-1], (.42, .45, .48))
slut(h)
# ---- no. 1: the low brick workshop that reaches through to Kreibergsgade; tall grey double gate with glass above
R = ccw([vp(*p) for p in ((33.4, -9.9), (42.1, -9.9), (35.6, -28.6), (42.7, -31.0), (40.2, -35.9), (33.9, -34.1), (27.2, -30.3))]); h, F = rhx(N + '1, værkstedet', R, 0, 4.1, RBR); plan_(h, R, 4.12, FELT); [y.box(-.06, y.L + .06, 3.98, 4.16, (.50, .49, .46), .09, -.2) for y in F]; f = side_(F, (33.4, -9.9), (42.1, -9.9)); g = side_(F, (42.1, -9.9), (35.6, -28.6)); GRP = (.36, .38, .41)
f.rect(2.25, 5.2, 0, 2.55, GRP, .04); [f.rect(a, a + .025, .05, 2.5, (.20, .21, .23), .05) for a in (3.7,)]; [f.rect(a, c, z0, z1, (.32, .34, .37), .05) for a, c in ((2.35, 3.6), (3.82, 5.1)) for z0, z1 in ((.15, 1.15), (1.3, 2.4))]; f.box(2.1, 5.35, 2.55, 2.72, (.40, .41, .42), .08, 0); f.window(3.72, 2.75, 3.65, 2.85, 4, 2, (.32, .34, .36), .06, .04); f.box(2.0, 5.4, 3.68, 3.95, (.30, .29, .27), .05, 0); [g.rect(.3 + 1.7 * i, 1.5 + 1.7 * i, .2 + .5 * (i % 3), .9 + .5 * (i % 3), (.42, .33, .27), .012) for i in range(10)]; slut(h)
# ---- nos. 3-5: long low double house, six tall windows, corners with grooved brick, half-hipped tile roof
h, q, L, F = S('3-5', 51.2, 68.6, 9.6, 8.1, 3.6, RBR); f, r, b, l = F; tag_(h, q, L, 8.1, [(0, 3.6), (4.05, 8.6)], TGO, RBR, 6.3, 1.9, .28, 's'); sok(F, .62, PLL); tand(f, 3.4, 0, L, SAL); rende(f, 3.6, (1.55, L - 1.1), (.13, .135, .14))
for x in (3.0, 5.4, 7.85, 10.25, 12.7, 15.2): vg(f, x, 1.38, 2.95, 1.12, 2, 3, HVID, (.27, .24, .21)); f.rect(x - .62, x + .62, 3.0, 3.25, BRS, .012); f.box(x - .035, x + .035, 1.4, 2.95, HVID, .10, .05); f.box(x - .56, x + .56, 2.42, 2.50, HVID, .10, .05)
for a, c in ((0, 1.45), (L - 1.45, L)): [f.box(a, c, .75 + .34 * i, .99 + .34 * i, tuple(1.04 * v for v in RBR[:3]), .035, 0) for i in range(8)]
for y in (l, r): [vg(y, x, 4.3, 5.5, .95, 2, 2, HVID, SAL) for x in (2.5, 5.0)]; [y.box(0, .5, .75 + .34 * i, .99 + .34 * i, tuple(1.04 * v for v in RBR[:3]), .035, 0) for i in range(8)]
doer(r, 5.2, .5, 2.6, .95, (.07, .05, .045), .05); doer(l, 2.2, .5, 2.6, .95, (.05, .06, .06), .05); vg(l, 5.4, 1.4, 2.9, 1.0, 2, 2)
for x in (6.9, 12.0): kvf(h, f, x, 2.0, 4.55, 1.2, .8, 1.6, (.50, .51, .50), BLYT, 3, .14, (.36, .39, .41))
skorst(h, f, 4.6, 4.05, 7.6, 9.4, RBM, .85); skorst(h, f, 15.0, 4.05, 7.6, 9.4, RBM, .85); bag(b); slut(h)
h, q, L, F = S('3-5, gårdfløjen', 55.8, 64.5, 17.75, 7.6, 2.9, RBR); tag_(h, q, L, 7.6, [(0, 2.9), (L / 2, 5.6)], TGR, RBR, None, 1, .2, 'd'); bag(F[2]); slut(h)
# ---- no. 7: red brick with dark blue glazed tiles, gable with a balcony on a bay, iron fence
h, q, L, F = S('7', 79.5, 88.1, 11.85, 9.1, 4.3, RBR); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.1, 4.3, 4.9, TGS, 's', RBR, .18); sok(F, .78, PLH); tand(f, 4.15, 0, 3.9, SAL); rende(f, 4.3, (.1,), ZN); fg(h, f, 3.85, L, 7.15, 2.55, RBR, TGS, 4.5)
vg(f, 2.2, 2.0, 3.35, 1.85, 2, 2, HVID, (.33, .31, .28)); f.box(1.25, 3.15, 1.86, 1.98, (.40, .38, .35), .10, 0); kvf(h, f, 2.2, 1.85, 4.75, 1.45, .6, 1.9, (.42, .44, .46), (.20, .22, .25), 2, .06, (.25, .27, .30), 2)
K = [(4.0, 0), (4.75, .75), (7.35, .75), (8.1, 0)]; R = [f.p(x, 0, o)[:2] for x, o in K]; Y = [h.face(a, c) for a, c in zip(R, R[1:])]; h.parts.append(Polygon(R).buffer(.02)); plan_(h, R, 4.42, BLYT)
for i, y in enumerate(Y): y.rect(0, y.L, 0, 4.4, RBR); y.rect(0, y.L, 0, .78, PLH, .02); y.box(-.05, y.L + .05, 4.22, 4.44, (.40, .165, .09), .10, 0); vg(y, y.L / 2, 1.95, 3.5, (.45, 1.05, .45)[i], (1, 2, 1)[i], 2, HVID, (.40, .38, .35)); y.window(y.L / 2, .2, .62, .7, 2, 1, HVID, .05, .03); railing(h, *([R[i], R[i + 1]]), 4.44, 5.4, IR, .12)
f.window(6.05, 4.5, 6.7, 1.9, 3, 2, HVID, .08, .09); f.rect(5.0, 7.1, 6.75, 7.0, BRS, .065); rundt(f, 5.98, 8.0, .75, .62, .06); [f.box(a, c, 7.05, 7.25, (.40, .165, .09), .14, .05) for a, c in ((3.8, 4.5), (7.9, L + .04))]; [vg(r, x, z, z + 1.1, .9, 2, 2) for x, z in ((3.0, 5.2), (6.0, 5.2), (4.5, 7.3))]; doer(r, 2.0, .7, 2.8, .95, HVK, .05, True); side(l, (3, 6), (2.0,)); vg(l, 4.5, 5.4, 6.6, .95, 2, 2); bag(b); skorst(h, f, 3.3, 4.55, 8.6, 10.2, RBM, .6); slut(h)
def carport(n, P, z, c=IR, top=(.085, .088, .092)):                                                        # open carport: four posts under a flat dark roof
    R = ccw([vp(*p) for p in P]); h = ny(N + n); h.block(R, z - .22, z, c, top); cx = sum(p[0] for p in R) / 4; cy = sum(p[1] for p in R) / 4
    for p in R: u = (p[0] + (cx - p[0]) * .08, p[1] + (cy - p[1]) * .08); O4.ror(h, u, .07, 0, z - .2, c, 4); h.parts.append(Point(u).buffer(.08))
    slut(h)
h = ny(N + '7, carporten'); R = ccw([vp(*p) for p in ((92.3, -11.6), (96.9, -11.6), (96.9, -20.6), (92.3, -20.6))]); m = vp(94.6, -16.1); h.block(R, 2.25, 2.45, IR, IR); [h.slope([(*a, 2.45), (*c, 2.45), (*m, 3.5), (*m, 3.5)], (.075, .080, .088)) for a, c in zip(R, R[1:] + R[:1])]
for p in ((92.6, -11.9), (96.6, -11.9), (92.6, -16.0), (96.6, -16.0), (92.6, -20.3), (96.6, -20.3)): O4.ror(h, vp(*p), .08, 0, 2.3, IR, 4); h.parts.append(Point(vp(*p)).buffer(.08))
slut(h)
# ---- nos. 9 and 11: a mirrored pair, curved tile sides, a tall gable in one half of the front and an oval window in the other
def par(n, s0, s1, o, D, sp, roof):
    h, q, L, F = S(n, s0, s1, o, D, 3.9, RBR); f, r, b, l = F; X = (lambda x: L - x) if sp else (lambda x: x); tag_(h, q, L, D, kl_(L, 3.9, 6.55, .62, 9.0), roof, RBR, 6.55, 3.4, .12, 'd'); sok(F, .55, (.10, .095, .09)); a, c = sorted((X(.28), X(5.45))); fg(h, f, a, c, 6.35, 3.35, RBR, roof, 3.6, .22)
    for x in (X(1.95), X(3.9)): W3(f, x, 1.65, 3.2, 1.0, 2, HVID, .235); f.window(x, 1.65, 3.2, 1.0, 2, 3, HVID, .07, .235)
    f.window(X(2.95), 4.65, 6.05, 1.5, 3, 2, HVID, .07, .235); f.box(X(2.95) - .8, X(2.95) + .8, 4.52, 4.64, SAL, .32, .2); rundt(f, X(2.9), 7.75, .5, .5, .24, HVK, (.14, .14, .13)); jtegn(f, X(2.9), 7.3, .24); rundt(f, X(6.6), 5.05, .5, .8, .03); [f.box(X(5.62) - .04, X(5.62) + .04, .3, 4.3, ZN, .32, .24)]
    return h, q, L, F, f, r, b, l, X
h, q, L, F, f, r, b, l, X = par('9', 100.7, 108.7, 9.6, 12.6, 0, TGB); doer(f, 6.3, .6, 3.0, .95, HVK, .05, True); trin(h, f, 6.3, 1.3, .6, SB2, 3); side(r, (3, 7), (1.6,)); side(l, (3, 7), (1.6,)); [r.window(x, 4.6, 5.5, .7, 2, 2, HVID, .07, .05) for x in (4.0,)]; bag(b); skorst(h, f, 5.0, 4.6, 7.6, 10.0, RBM, .7); slut(h)
h, F = rhx(N + '9, garagen', ccw([vp(*p) for p in ((109.9, -13.2), (116.5, -13.3), (116.4, -26.0), (113.4, -26.0), (113.5, -22.7), (109.7, -22.6))]), 0, 2.75, RBR); plan_(h, [y.a for y in F], 2.78, FELT); [y.box(-.04, y.L + .04, 2.62, 2.82, SAL, .07, -.2) for y in F]; f = side_(F, (109.9, -13.2), (116.5, -13.3)); garp(f, 1.3, 3.8, 2.2, (.13, .068, .042)); slut(h)
h, q, L, F, f, r, b, l, X = par('11', 117.9, 126.0, 9.7, 12.6, 1, TGR); doer(f, 1.5, .75, 2.9, .95, (.05, .05, .055), .05, True); trin(h, f, 1.5, 1.9, .75, (.28, .28, .28), 4); g = f.p
h.slope([f.p(-.35, 3.0, 1.75), f.p(2.75, 3.0, 1.75), f.p(2.75, 3.75, .02), f.p(-.35, 3.75, .02)], TGO); f.box(-.3, 2.7, 2.84, 3.0, (.11, .055, .035), 1.7, 1.55); [O4.ror(h, f.p(x, 0, 1.6)[:2], .07, 0, 2.9, (.11, .055, .035), 4) for x in (-.2, 2.6)]; h.parts += [Point(f.p(x, 0, 1.6)[:2]).buffer(.1) for x in (-.2, 2.6)]
side(l, (4, 8), (1.6,)); side(r, (3, 7), (1.6,)); bag(b); l.window(l.L - 1.6, 1.9, 2.7, .9, 2, 1, HVID, .07, .05); skorst(h, f, 3.3, 5.6, 7.8, 10.1, RBM, .75); slut(h)
# ---- nos. 13 and 15: broad steep gables with white windows, a box window to the left, the entrance in a low wing set back to the north
def bred(n, s0, s1, D, roof, c, sort):
    h, q, L, F = S(n, s0, s1, 12.8, D, 4.75, c); f, r, b, l = F; tag_(h, q, L, D, [(0, 4.75), (.55, 5.35), (L / 2, 10.15)], roof, c, None, 2, .14, 'd'); sok(F, .28, (.07, .068, .066)); k_ = (.085, .08, .078) if sort else (.50, .45, .38); [f.box(a, e_, 4.5, 4.76, k_, .09, -.05) for a, e_ in ((-.15, .75), (L - .75, L + .15))]
    kar_(h, f, 1.0, 3.7, .38, 1.95, 3.75, 4.0, c, (.07, .07, .075) if sort else HVK, 5, 3, .02, HVID, .22, .2); W3(f, 7.25, 1.95, 3.75, 1.1, 3); W3(f, 3.1, 5.15, 6.35, 1.15, 3); W3(f, 6.05, 5.15, 6.35, 1.15, 3); f.window(7.3, .35, .95, 1.0, 2, 1, HVID, .06, .04)
    side(l, (3, 6.5), (1.9,)); side(r, (6.5,), (1.9,)); bag(b); skorst(h, f, L * .68, 4.9, 7.6, 10.2, RBM, .75); return h, q, L, F
h, q, L, F = bred('13', 132.0, 141.3, 9.1, TGB, RBR, 1); f = F[0]; f.box(4.55, 4.8, 9.1, 9.35, (.05, .05, .05), .05, 0); slut(h)
h, q, L, F = S('13, indgangsfløjen', 141.3, 143.6, 16.4, 5.5, 4.6, RBR); f = F[0]; tag_(h, q, L, 5.5, [(0, 4.6), (2.75, 6.6)], TGB, RBR, None, 1, .15, 's'); sok(F, .28, (.07, .068, .066)); doer(f, 1.15, 1.25, 3.45, .95, HVK, .05, True); f.box(.5, 1.85, 3.6, 3.78, (.07, .065, .062), .3, 0); trin(h, f, 1.15, 1.3, 1.25, (.30, .295, .28), 7); gelt(h, f, 1.15, 1.3, 1.25, 1.1, HVK); side(F[1], (2.5,), (2.0,)); tagv(h, f, 1.2, 1.0, 4.6, .73); slut(h)
h, q, L, F = bred('15', 150.2, 159.5, 9.2, TGM, RBR, 0); jtegn(F[0], 4.65, 8.6, .02); slut(h)
h, q, L, F = S('15, indgangsfløjen', 159.5, 161.7, 14.7, 7.0, 4.3, RBR); f, r, b, l = F; tag_(h, q, L, 7.0, [(0, 4.3), (3.5, 6.9)], TGM, RBR, None, 1, .15, 's'); f.box(-.1, L + .3, 3.3, 3.5, HVK, 1.2, 0); O4.ror(h, f.p(L + .1, 0, 1.0)[:2], .12, 0, 3.3, RBR[:3], 6); doer(f, 1.1, 1.0, 3.2, .95, HVK, .05, True); trin(h, f, 1.1, 1.4, 1.0, (.30, .295, .28), 6); gelt(h, f, 1.1, 1.4, 1.0, 1.1, HVK); side(r, (3,), (2.0,)); vg(r, 3.5, 4.8, 5.6, .8, 2, 2); tagv(h, f, 1.1, 1.2, 4.3, .74); slut(h)
# ---- no. 17: tall brown brick house, broad white-edged eaves, two whole floors along the sides
h, q, L, F = S('17', 168.5, 178.3, 16.1, 14.6, 7.0, BRB); f, r, b, l = F; sadel(h, q, 0, L, 0, 14.6, 7.0, 3.35, TGO, 'd', BRB, .85, (.52, .52, .50)); sok(F, .2, (.26, .25, .24))
for x in (2.55, 7.25): W3(f, x, 4.75, 6.25, 1.1, 3)
W3(f, 2.55, 1.9, 3.4, 1.1, 3); W3(f, 4.9, 7.75, 8.75, 1.1, 2); doer(f, 7.2, .5, 3.4, 1.15, (.035, .026, .026), .05); f.box(6.5, 7.9, 0, .5, SB2, .8, 0); f.window(2.55, .3, .9, 1.0, 3, 1, HVID, .06, .04); jtegn(f, 5.1, 7.5, .02); f.box(6.2, 6.3, 2.3, 2.55, SRT, .1, 0)
for y in (l, r): [W3(y, x, z, z + 1.4, .95, 3) for x in (2.0, 4.6, 7.2, 9.8, 12.4) for z in (1.9, 4.75)]
bag(b, 2); skorst(h, f, 6.3, 9.5, 9.0, 11.4, RBM, .7); slut(h)
# ---- no. 19: dark red washed house with white windows, a broad dormer with a flat gable, balcony on the south gable
RDF = (.245, .040, .036); h, q, L, F = S('19', 184.5, 193.7, 9.8, 10.0, 4.55, RDF); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.0, 4.55, 5.5, TGR, 's', RDF, .2); [y.box(-.15, y.L + .15, 4.38, 4.62, HVK, .25, 0) for y in (f, b)]; X = (1.75, 3.6, 5.5, 7.4)
f.rect(2.05, 7.1, 4.3, 7.2, RDF, .06); f.poly([(1.75, 7.25), (7.4, 7.25), (4.575, 8.35)], RDF, .07); f.box(1.7, 7.45, 7.1, 7.28, (.20, .034, .030), .30, 0); [h.slope([f.p(4.575 + s_ * 2.95, 7.25, .32), f.p(4.575, 8.5, .32), f.p(4.575, 8.5, -4.6), f.p(4.575 + s_ * 2.95, 7.25, -3.2)], TGR) for s_ in (-1, 1)]; [f.poly([(4.575 + s_ * 2.95, 7.12), (4.575 + s_ * 2.95, 7.28), (4.575, 8.52), (4.575, 8.34)], (.30, .05, .042), .33) for s_ in (-1, 1)]
for u in (2.05, 7.1): g = [f.p(u, 4.3, .06), f.p(u, 4.3, -3.0), f.p(u, 7.2, -3.0), f.p(u, 7.2, .06)]; h.quad(g, RDF); h.quad(g[::-1], RDF)
def hvi(y, x, a, c, w, o=0): y.box(x - w / 2 - .1, x + w / 2 + .1, a - .14, a - .02, HVK, .14 + o, 0); y.window(x, a, c, w, 2, 3, HVID, .08, .05 + o); y.box(x - .05, x + .05, a, c, HVID, .11 + o, .04 + o)
[hvi(f, x, 2.1, 3.85, 1.05) for x in X]; [hvi(f, x, 5.2, 6.6, 1.0, .06) for x in X[1:3]]; [f.window(x, .5, .95, 1.05, 2, 1, HVID, .06, .04) for x in X]; f.label(8.55, 3.4, .5, .34, .05, '19', '#e9e6de', ''); [f.box(x - .05, x + .05, .1, 4.4, HVK, .12, .02) for x in (.1, L - .1)]
for y in (l, r): [hvi(y, x, 2.1, 3.6, 1.0) for x in (2.3, 7.6)]; [hvi(y, x, 5.3, 6.6, .95) for x in ((7.6,) if y is l else (3.3, 6.6))]; hvi(y, 5, 7.6, 8.4, .8)
l.box(1.9, 5.3, 4.75, 4.9, HVK, 1.2, 0); l.window(3.6, 4.9, 6.9, 1.5, 2, 2, HVID, .07, .05); [railing(h, a, c, 4.9, 5.85, HVK, .12) for a, c in ((l.p(1.9, 0, 1.15)[:2], l.p(5.3, 0, 1.15)[:2]), (l.p(1.9, 0, 0)[:2], l.p(1.9, 0, 1.15)[:2]), (l.p(5.3, 0, 1.15)[:2], l.p(5.3, 0, 0)[:2]))]
bag(b); skorst(h, f, 4.2, 5.0, 9.4, 11.2, RBM, .7); slut(h)
carport('19, carporten', ((180.3, -11.8), (184.3, -11.8), (184.3, -17.5), (180.3, -17.5)), 2.5); h, q, L, F = S('19, bagbygningen', 180.1, 184.4, 19.0, 3.7, 2.5, RDF); fladt(h, F, 2.5, HVK, FELT); slut(h)
# ---- no. 21: brown brick gable with a white door and a ramp; zinc dormer on the north slope
h, q, L, F = S('21', 198.5, 207.5, 10.6, 9.1, 4.15, RBR); f, r, b, l = F; tag_(h, q, L, 9.1, [(0, 4.15), (.4, 4.6), (L / 2, 9.15)], TGO, RBR, None, 1, .13); sok(F, .45, (.26, .25, .235)); [f.box(a, c, 3.9, 4.16, (.44, .40, .34), .09, -.05) for a, c in ((-.12, .6), (L - .6, L + .12))]
W3(f, 2.3, 2.0, 3.65, 1.65, 3); W3(f, 2.95, 5.05, 6.35, .85, 3); W3(f, 5.6, 5.05, 6.35, .85, 3); doer(f, 6.6, .75, 3.1, 1.0, HVK, .05, True); f.box(6.0, 7.2, 3.45, 3.58, (.40, .165, .09), .16, 0); [f.box(x - .05, x + .05, 2.9, 3.15, SRT, .14, 0) for x in (5.85, 7.4)]; f.box(5.8, 7.4, 0, .72, (.33, .32, .30), .9, 0)
for s_ in (5.85, 7.35): h.quad([f.p(s_, .0, .9), f.p(s_, .0, 2.2), f.p(s_, .25, 2.2), f.p(s_, 1.1, .9)], (.40, .25, .15)); h.quad([f.p(s_, .0, 2.2), f.p(s_, .0, .9), f.p(s_, 1.1, .9), f.p(s_, .25, 2.2)], (.40, .25, .15))
h.quad([f.p(5.85, .72, .9), f.p(5.85, .02, 2.2), f.p(7.35, .02, 2.2), f.p(7.35, .72, .9)], (.34, .33, .31)); h.quad([f.p(7.35, .72, .9), f.p(7.35, .02, 2.2), f.p(5.85, .02, 2.2), f.p(5.85, .72, .9)], (.34, .33, .31)); h.parts.append(Polygon([f.p(x, 0, d)[:2] for x, d in ((5.8, 0), (7.4, 0), (7.4, 1.6), (5.8, 1.6))]))
for i, x in enumerate((5.75, 7.45)): O4.ror(h, f.p(x, 0, 1.25)[:2], .17, .0, .0 + .32, (.55, .17, .025), 9)
ZK = (.36, .39, .42); y = r; y.rect(2.0, 6.4, 4.4, 6.6, ZK, -.35); [y.window(x, 5.0, 6.2, 1.1, 2, 1, HVID, .06, -.32) for x in (3.1, 5.2)]; h.slope([y.p(1.9, 6.62, -.2), y.p(6.5, 6.62, -.2), y.p(6.5, 7.1, -2.6), y.p(1.9, 7.1, -2.6)], ZK)
for u in (2.0, 6.4): g = [y.p(u, 4.4, -.35), y.p(u, 4.4, -2.4), y.p(u, 6.9, -2.4), y.p(u, 6.6, -.35)]; h.quad(g, ZK); h.quad(g[::-1], ZK)
vg(l, 7.0, 2.4, 3.1, 1.1, 2, 1, (.18, .19, .20), SAL); side(l, (3.5,), (2.0,)); side(r, (2.5, 6.5), (2.0,)); bag(b); skorst(h, f, 4.1, 6.4, 8.2, 9.9, RBM, .65); slut(h)
h, q, L, F = S('21, udhuset', 194.4, 197.9, 20.5, 7.5, 2.4, RBR); fladt(h, F, 2.4, SAL, FELT); slut(h)
# ---- no. 27: salmon-coloured house right at the pavement, grey plinth, dark glazed tiles, bay and a slate dormer above it
LAX, LGR = (.46, .20, .15), (.245, .235, .24); GES = (.345, .300, .225); h, q, L, F = S('27', 210.8, 218.8, 6.5, 8.6, 4.2, LAX); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.6, 4.2, 4.6, TGS, 's', LAX, .2); sok(F, .92, LGR)
K = [(.25, 0), (.95, .6), (3.35, .6), (4.05, 0)]; R = [f.p(x, 0, o)[:2] for x, o in K]; Y = [h.face(a, c) for a, c in zip(R, R[1:])]; h.parts.append(Polygon(R).buffer(.02)); VGR = (.50, .52, .51)
def g27(y, x, a, c, w, n=2): y.box(x - w / 2 - .1, x + w / 2 + .1, a - .16, a - .03, LGR, .1, 0); y.rect(x - w / 2 - .08, x + w / 2 + .08, a, c + .08, LGR, .02); y.window(x, a, c - .62, w, n, 1, VGR, .07, .05); y.window(x, c - .56, c, w, n * 2, 2, VGR, .07, .05)
for i, y in enumerate(Y): y.rect(0, y.L, 0, 4.2, LAX); y.rect(0, y.L, 0, .92, LGR, .02); y.box(-.1, y.L + .1, 3.92, 4.16, GES, .16, 0); g27(y, y.L / 2, 1.65, 3.5, 1.25 if i == 1 else .55, 2 if i == 1 else 1)
T = [(*f.p(x, 0, o * 1.3 + (.08 if o else 0))[:2], 4.18) for x, o in K]; U0, U1 = f.p(1.2, 4.75, -.3), f.p(3.1, 4.75, -.3); h.slope([T[0], T[1], U0, U0], TGS); h.slope([T[1], T[2], U1, U0], TGS); h.slope([T[2], T[3], U1, U1], TGS)
f.box(4.05, L + .15, 3.92, 4.16, GES, .16, 0); [g27(f, x, 1.65, 3.5, 1.05) for x in (5.15, 6.85)]; f.label(7.65, 2.75, .42, .28, .04, '27', '#e8e2d8', '')
spids(h, f, 2.15, 1.75, 4.75, 1.7, .5, .55, (.33, .37, .36), (.20, .22, .24)); f.window(2.15, 5.0, 6.35, 1.3, 3, 3, VGR, .09, -.5)
for y in (l, r): [y.poly(p, GES, .22) for p in ([(-.1, 4.0), (4.3, 8.62), (4.3, 8.92), (-.1, 4.3)], [(4.3, 8.62), (8.7, 4.0), (8.7, 4.3), (4.3, 8.92)])]
[vg(r, x, 4.9, 6.5, 1.0, 2, 3, VGR, LGR) for x in (3.1, 5.6)]; doer(r, 4.9, .7, 3.0, .95, (.48, .49, .48), .05, True); r.box(4.2, 5.6, 0, .7, LGR, 1.3, 0); gelt(h, r, 4.9, 1.4, .7, 1.3, (.38, .37, .36)); vg(r, 7.3, 1.6, 2.5, .55, 1, 1, VGR, LGR); [vg(l, x, 4.9, 6.3, 1.0, 2, 3, VGR, LGR) for x in (3.1, 5.6)]; bag(b); skorst(h, f, 1.6, 4.3, 8.0, 9.6, (.27, .25, .21), .7); slut(h)

# ================= east side
# ---- no. 4: hipped roof, rounded shoulders, white small-paned windows, a narrow white attic turret over the front
h, q, L, F = E('4', 34.9, 26.9, 10.6, 10.0, 3.9, BRB); f, r, b, l = F; tag_(h, q, L, 10.0, kl_(L, 3.9, 6.35, .5, 9.3), TGR, BRB, 6.35, 3.3, .14); sok(F, .2, (.25, .24, .23)); f.box(-.02 + .5, L - .48, 6.2, 6.38, SAL, .12, 0)
W3(f, 2.1, 1.55, 3.1, 1.6, 3); W3(f, 2.1, 4.35, 5.5, 1.5, 3); W3(f, 5.4, 4.35, 5.5, 1.5, 3); kar_(h, f, 4.05, 6.9, .5, 1.5, 3.1, 3.32, BRB, BLYT, 6, 3, .5); y = f; kvf(h, f, 3.95, .95, 7.0, 1.25, .75, 1.1, HVK, BLYT, 3, .22, HVK, 3); [vg(l, x, 1.6, 2.9, 1.1, 2, 3) for x in (4, 7.5)]; doer(r, 2.0, .3, 2.5, .95, (.11, .05, .035), .05); side(r, (5.5,), (1.6,)); bag(b); skorst(h, f, 4.0, 6.0, 8.6, 10.2, RBM, .75); slut(h)
h, q, L, F = E('4-6, garagerne', 38.9, 34.9, 11.9, 8.0, 2.95, BRB); f = F[0]; fladt(h, F, 2.95, SAL, FELT); f.box(0, L, 2.52, 2.66, SAL, .05, 0); [vipp(f, a, a + 1.55, 2.15) for a in (.25, 2.15)]; slut(h)
# ---- no. 6: steep tiled gable, big white windows, light plinth
h, q, L, F = E('6', 48.2, 38.9, 10.5, 9.4, 4.1, BRB); f, r, b, l = F; tag_(h, q, L, 9.4, [(0, 4.1), (.3, 4.45), (L / 2, 9.5)], TGR, BRB, None, 1, .13); sok(F, .78, PLL); [f.box(a, c, 3.85, 4.12, SAL, .1, -.05) for a, c in ((-.14, .55), (L - .55, L + .14))]
for x in (2.55, 6.3): W3(f, x, 1.5, 3.1, 1.5, 2); f.box(x - .75, x + .75, 2.55, 2.63, HVID, .1, .05)
for x in (3.6, 5.7): W3(f, x, 4.6, 5.65, .95, 2)
rundt(f, 4.65, 7.35, .55, .55, .03); f.window(6.1, .2, .6, .9, 2, 1, HVID, .06, .04); [vg(l, x, 1.5, 2.9, 1.2, 2, 2) for x in (2.5, 6)]; side(r, (6,), (1.5,)); bag(b); skorst(h, f, 2.9, 6.5, 7.3, 9.5, RBM, .7); [tagv(h, r, x, 1.4, 4.45, 1.16) for x in (3.0, 5.4)]; slut(h)
# ---- no. 8: entrance under a white tooth frieze to the left, gable with a white bay to the right
def toft(h, f, a, c, z): f.box(a, c, z - .1, z + .1, HVK, .22, 0); f.box(a, c, z - .34, z - .1, HVK, .1, 0); n = int((c - a) / .22); [f.box(a + .22 * i + .05, a + .22 * i + .16, z - .24, z - .1, HVK, .16, 0) for i in range(n)]
def bolig(n, s1, s0, o, D, xd, dz, dc, x0, x1, c=BRB, rf=TGR, r_=5.0):
    h, q, L, F = E(n, s1, s0, o, D, 4.0, c); f, r, b, l = F; sadel(h, q, 0, L, 0, D, 4.0, r_, rf, 's', c, .14); sok(F, .35, (.26, .25, .235)); toft(h, f, 0, x0 - .05, 4.0); toft(h, f, x1 + .05, L, 4.0); fg(h, f, x0, x1, 6.1, 2.3, c, rf, 4.0); m = (x0 + x1) / 2
    W3(f, m, 4.45, 5.6, 1.6, 3, HVID, .06); f.window(m, 4.45, 5.6, 1.6, 3, 3, HVID, .06, .07); kar_(h, f, m - 1.5, m + 1.5, .55, 1.6, 3.3, 3.55, c, BLYT, 6, 3, .5); doer(f, xd, dz, dz + 2.2, 1.0, dc, .05, True); f.box(xd - .85, xd + .85, dz + 2.45, dz + 2.62, SAL, .22, 0); f.box(xd - .7, xd + .7, dz + 2.25, dz + 2.45, SAL, .1, 0); [f.box(xd + s_ * .75 - .06, xd + s_ * .75 + .06, dz + 1.5, dz + 1.75, SRT, .2, 0) for s_ in (-1, 1)]; return h, q, L, F
h, q, L, F = bolig('8', 62.6, 54.6, 10.9, 9.4, 1.75, 1.0, (.030, .038, .045), 3.15, 6.95, BRB, TGB); f, r, b, l = F; trin(h, f, 1.75, 1.5, 1.0, (.36, .33, .29), 5); gelt(h, f, 1.75, 1.5, 1.0, 1.0); [tagv(h, f, x, t, 4.0, 1.064) for x, t in ((2.0, 1.1), (1.1, 2.7))]; [vg(l, x, z, z + 1.0, w, 2, 2) for x, z, w in ((3.2, 1.9, .9), (4.3, 4.8, 1.0), (7.3, 4.7, .8))]; side(r, (3, 6.5), (1.7,)); bag(b); skorst(h, f, 2.6, 4.7, 8.2, 9.9, RBM, .8); slut(h)
h, q, L, F = E('8, garagen', 66.4, 62.6, 16.0, 6.2, 2.6, BRB); f = F[0]; fladt(h, F, 2.6, SAL, FELT); garp(f, .5, 3.1, 2.15, (.050, .050, .055), .22); slut(h)
# ---- no. 10: hipped house with a tiled bay, ivy on the corner, flat-roofed wing with a roof terrace
h, q, L, F = E('10', 78.6, 70.5, 13.1, 9.1, 3.9, BRB); f, r, b, l = F; tag_(h, q, L, 9.1, kl_(L, 3.9, 6.45, .55, 9.3), TGB, BRB, 6.45, 3.4, .2); sok(F, .2, (.25, .24, .23)); f.box(.5, L - .5, 6.3, 6.5, SAL, .16, 0); [W3(f, x, 4.5, 5.65, 1.45, 2) for x in (2.15, 6.0)]; W3(f, 6.0, 1.6, 3.1, 1.55, 2); f.window(6.0, .25, .6, 1.4, 4, 1, HVID, .05, .03)
Y = kar_(h, f, .8, 3.75, .6, 1.6, 3.1, 3.55, BRB, TGR, 2, 2, .7, HVID, .45, .12); [y.box(-.05, y.L + .05, 3.38, 3.6, SAL, .14, 0) for y in Y]; [y.rect(0, .32, 1.45, 3.35, BRB, .09) for y in Y[1:2]]; [y.rect(y.L - .32, y.L, 1.45, 3.35, BRB, .09) for y in Y[1:2]]; f.window(1.6, .25, .6, 1.0, 3, 1, HVID, .05, .03); jtegn(f, 7.0, 6.0, .02); side(l, (3, 6.5), (1.7,)); side(r, (6.5,), (1.7,)); bag(b); skorst(h, f, 4.0, 4.5, 8.8, 10.1, RBM, .6); slut(h)
h, q, L, F = E('10, sidefløjen', 70.5, 66.5, 16.1, 6.1, 4.1, BRB); f = F[0]; fladt(h, F, 4.1, SAL, FELT); W3(f, 1.6, 1.7, 3.2, 1.2, 3); SIV = (.24, .20, .11)
for a, c in ((f.p(0, 0, -.1)[:2], f.p(L, 0, -.1)[:2]), (f.p(L, 0, -.1)[:2], f.p(L, 0, -4)[:2])):
    for y in (h.face(a, c), h.face(c, a)): y.rect(0, y.L, 4.2, 5.0, SIV, .02); [y.rect(.16 * i, .16 * i + .03, 4.2, 5.0 + .05 * (i % 3), (.13, .11, .06), .03) for i in range(int(y.L / .16))]
slut(h)
def vedbend(n, h_, f, x0, x1, z0, z1, k, c, sd, d=.18):                                                    # climbing plant: loose leaves over a dark layer on a wall
    Q = random.Random(sd); h = ny(N + n); [f2.rect(x0 + .1, x1 - .1, z0, z1 - .25, tuple(.35 * v for v in c), .04) for f2 in (h.face(f.p(0, 0)[:2], f.p(f.L, 0)[:2]),)]
    for _ in range(k): x, z = Q.uniform(x0, x1), z0 + (z1 - z0) * Q.random() ** .9; w, l = Q.uniform(.07, .15), Q.uniform(.07, .15); o = Q.uniform(.06, d); t = Q.uniform(-.08, .08); c_ = tuple(v * Q.choice((.6, .85, 1.1, 1.35)) for v in c); h.quad([f.p(x - w, z, o), f.p(x, z - l, o + t), f.p(x + w, z, o), f.p(x, z + l, o - t)], c_)
    h.parts = [Point(f.p((x0 + x1) / 2, 0, .05)[:2]).buffer(.05)]; slut(h)
vedbend('10, efeu på hjørnet', h, F[0], 0, .95, 0, 3.9, 420, (.060, .090, .030), 19300); vedbend('10, slyngplante', h, F[0], 3.0, 3.7, 0, 2.9, 190, (.10, .15, .035), 19301)
# ---- the brick garage and the board gate between nos. 10 and 12
h, q, L, F = E('12, garagen', 84.3, 81.1, 11.0, 6.9, 2.9, BRB); f = F[0]; fladt(h, F, 2.9, (.40, .165, .09), FELT); garp(f, .35, 2.95, 2.1, (.125, .125, .070), .14); f.box(.2, 3.1, 2.1, 2.25, (.25, .26, .26), .06, 0); slut(h)
# ---- no. 12: gable with a bay, a dormer with a white pediment to the left
h, q, L, F = E('12', 100.9, 90.5, 13.2, 10.1, 3.9, BRB); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.1, 3.9, 5.5, TGO, 's', BRB, .14); sok(F, .1, SRT); tand(f, 3.72, 0, 4.9, SAL); rende(f, 3.9, (.1,), HV); fg(h, f, 4.9, 9.55, 6.15, 2.8, BRB, TGB, 4.8); W3(f, 2.75, 1.6, 3.1, 1.5, 2); m = 7.2
W3(f, m, 4.5, 5.4, 1.5, 1, HVID, .06); f.window(m, 4.5, 5.4, 1.5, 3, 1, HVID, .06, .07); rundt(f, m, 7.15, .55, .55, .06); kar_(h, f, 5.85, 8.55, .55, 1.6, 3.35, 3.6, BRB, BLYT, 5, 2, .5); kvf(h, f, 3.0, 1.5, 4.5, 1.0, .55, 1.3, HVK, BLYT, 3, .35, BLYT, 2); [f.rect(x - .65, x + .65, .2, .62, (.03, .03, .03), .03) for x in (2.75, 7.2)]
doer(l, 3.0, .6, 2.7, .95, (.07, .05, .04), .05); trin(h, l, 3.0, 1.3, .6, SB2, 3); [vg(l, x, 4.4, 5.5, .8, 2, 2) for x in (3.6, 6.5)]; vg(l, 7.0, 1.6, 2.9, 1.0, 2, 2); side(r, (3, 7), (1.7,)); [vg(r, x, 4.3, 5.3, .8, 2, 2) for x in (4, 6.5)]; bag(b); skorst(h, f, 2.7, 5.05, 8.8, 10.3, RBM, .75); slut(h)
h, q, L, F = E('12, sidefløjen', 90.5, 88.4, 16.6, 5.0, 3.4, BRB); fladt(h, F, 3.4, SAL, FELT); vg(F[0], 1.0, 1.6, 2.9, 1.0, 2, 2); slut(h)
# ---- no. 14: one great gable, bay to the right, the door on the south side
h, q, L, F = E('14', 116.2, 106.4, 13.3, 9.3, 3.85, BRB); f, r, b, l = F; tag_(h, q, L, 9.3, [(0, 3.85), (.35, 4.35), (L / 2, 9.55)], TGR, BRB, None, 1, .13); sok(F, .2, (.25, .24, .23)); W3(f, 2.95, 1.6, 3.1, 1.45, 2); W3(f, 3.1, 4.4, 5.6, 1.4, 2); W3(f, 6.55, 4.4, 5.6, 1.4, 2); rundt(f, 4.9, 7.3, .55, .55, .03); kar_(h, f, 5.45, 8.25, .55, 1.6, 3.3, 3.5, BRB, BLYT, 5, 2, .5)
doer(l, 4.5, .6, 2.7, .95, (.06, .045, .04), .05); trin(h, l, 4.5, 1.3, .6, SB2, 3); side(l, (7.5,), (1.6,)); [tagv(h, l, x, 1.6, 4.35, 1.14) for x in (3.0, 4.6)]; side(r, (3, 7), (1.6,)); bag(b); skorst(h, f, 3.4, 5.5, 7.4, 9.7, RBM, .7); slut(h)
# ---- no. 16: like no. 8, blue door, steps with white strings
h, q, L, F = bolig('16', 129.6, 121.5, 13.1, 9.0, 1.9, 1.2, (.018, .030, .085), 3.1, 7.0, BRB, TGO); f, r, b, l = F; trin(h, f, 1.9, 1.3, 1.2, (.40, .385, .35), 6); [f.box(a, a + .2, 0, 1.55, (.52, .51, .48), 1.1, .0) for a in (1.0, 2.6)]; [f.box(a, a + .2, 0, .9, (.52, .51, .48), 2.0, 1.1) for a in (1.0, 2.6)]; tagv(h, f, 1.9, 1.3, 4.0, 1.11, .55, .6); side(l, (3, 6.5), (1.7,)); side(r, (3, 6.5), (1.7,)); bag(b); skorst(h, f, 3.0, 4.5, 8.2, 9.9, RBM, .55); slut(h)
# ---- no. 18: gable with four windows, dark door at the top of the steps, a willow on the lawn
h, q, L, F = E('18', 144.3, 135.2, 12.7, 8.4, 3.85, BRB); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.4, 3.85, 4.9, TGO, 's', BRB, .14); sok(F, .2, (.25, .24, .23)); tand(f, 3.68, 0, 2.0, SAL); rende(f, 3.85, (1.95,), ZN); fg(h, f, 2.1, 6.35, 6.0, 2.7, BRB, TGO, 4.0)
for x in (3.1, 5.15): W3(f, x, 1.7, 3.2, .95, 2, HVID, .06); f.window(x, 1.7, 3.2, .95, 2, 2, HVID, .06, .07); W3(f, x, 4.45, 5.95, .95, 2, HVID, .06); f.window(x, 4.45, 5.95, .95, 2, 2, HVID, .06, .07); f.window(x, .25, .7, .95, 2, 1, HVID, .07, .07)
W3(f, 7.5, 1.7, 3.2, .95, 2); f.window(7.5, .25, .7, .95, 2, 1, HVID, .06, .04); doer(f, .95, 1.1, 3.2, 1.2, (.030, .028, .030), .05, True); trin(h, f, .95, 1.5, 1.1, (.24, .22, .20), 6); gelt(h, f, .95, 1.5, 1.1, 1.1); f.box(4.05, 4.4, 7.5, 7.6, SRT, .1, 0); side(l, (3, 6), (1.7,)); side(r, (3, 6), (1.7, 4.6)); bag(b); skorst(h, f, 2.6, 4.2, 7.9, 9.5, RBM, .6); slut(h)
h, q, L, F = E('18, bagbygningen', 132.4, 129.2, 21.4, 5.1, 2.5, BRB); fladt(h, F, 2.5, SAL, FELT); slut(h)
# ---- no. 20: broad half-hipped gable, bay with a zinc roof, low garage wing with a strip of tiles
h, q, L, F = E('20', 157.0, 149.3, 12.9, 9.2, 4.0, BRB); f, r, b, l = F; tag_(h, q, L, 9.2, [(0, 4.0), (.3, 4.5), (1.75, 6.45), (L / 2, 8.75)], TGO, BRB, 6.45, 1.9, .16); sok(F, .2, (.25, .24, .23)); f.box(1.7, L - 1.7, 6.3, 6.48, SAL, .12, 0); W3(f, 1.95, 1.8, 3.35, 1.0, 3); W3(f, 3.95, 4.7, 5.85, 1.5, 3); kar_(h, f, 3.3, 6.2, .5, 1.75, 3.45, 3.72, BRB, BLYT, 5, 3, .45); [f.window(x, .3, .8, w, 3, 1, HVID, .06, .04) for x, w in ((1.95, .95), (4.7, 1.1))]; tagv(h, l, 2.0, 1.0, 4.5, 1.3); tagv(h, l, 6.2, 2.2, 4.5, 1.2)
g = l; g.rect(1.0, 3.6, .9, 3.0, (.05, .035, .030), .02); [bue_(g, x, .9, 3.05, .95, (.045, .035, .032), .03) for x in (1.7, 3.3)]; trin(h, g, 2.5, 1.5, .9, (.20, .17, .15), 5); side(g, (6.5,), (1.8,)); side(r, (6.5,), (1.8, 4.7)); bag(b); skorst(h, f, 2.9, 5.6, 7.2, 9.6, RBM, .55); slut(h)
h, q, L, F = E('20, garagen', 149.3, 146.8, 13.4, 8.6, 3.4, BRB); f, r, b, l = F; fladt(h, F, 3.4, SAL, FELT); vipp(f, .35, 2.15, 2.0); h.slope([f.p(-.05, 2.3, .35), f.p(L + .05, 2.3, .35), f.p(L + .05, 2.6, 0), f.p(-.05, 2.6, 0)], TGO); f.window(1.35, 2.75, 3.15, .45, 1, 1, HVID, .06, .04); vg(r, 2.5, 1.5, 2.3, .8, 2, 2); slut(h)
# ---- no. 22: hipped house, bay under a green copper roof
h, q, L, F = E('22', 174.0, 165.2, 12.9, 8.9, 3.9, RBR); f, r, b, l = F; tag_(h, q, L, 8.9, kl_(L, 3.9, 6.5, .55, 9.4), TGO, RBR, 6.5, 3.4, .18); sok(F, .45, (.27, .26, .245)); f.box(.5, L - .5, 6.35, 6.53, SAL, .14, 0); [W3(f, x, 4.6, 5.75, 1.5, 2) for x in (2.3, 6.15)]; W3(f, 6.15, 1.7, 3.2, 1.55, 2); IRG = (.215, .40, .30)
Y = kar_(h, f, 1.05, 4.15, .65, 1.7, 3.25, 3.7, RBR, IRG, 2, 2, .75, HVID, .5, .12); [y.rect(a, a + .3, 1.5, 3.5, RBR, .09) for y in Y[1:2] for a in (0, y.L - .3)]; [f.window(x, .15, .55, 1.0, 2, 1, HVID, .05, .04) for x in (6.1,)]; [Y[1].window(.95, .2, .6, .9, 3, 1, HVID, .05, .03)]; side(l, (3, 6.5), (1.7,)); side(r, (3, 6.5), (1.7,)); tagv(h, r, 4.0, 1.2, 6.5, .75); bag(b); skorst(h, f, 4.2, 5.2, 8.9, 10.1, RBM, .6); slut(h)
h, q, L, F = E('22, garagen', 164.3, 161.3, 20.0, 5.8, 2.5, (.20, .205, .21)); fladt(h, F, 2.5, (.10, .105, .11), FELT); vipp(F[0], .3, 2.7, 2.1, (.14, .15, .16)); slut(h)
# ---- no. 24: gable with dark brown windows in two tall rows, brown door
h, q, L, F = E('24', 186.1, 178.8, 11.8, 8.9, 3.8, RBR); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.9, 3.8, 5.0, TGO, 's', RBR, .14); sok(F, .3, PLH); fg(h, f, 0, 4.8, 6.0, 2.75, RBR, TGO, 4.2); [(vg(f, 2.45, a, c, 1.85, 4, 2, MRK, SAL), f.window(2.45, a, c, 1.85, 4, 2, MRK, .06, .07), f.rect(1.45, 3.45, c + .05, c + .32, BRS, .065)) for a, c in ((1.35, 2.75), (4.1, 5.4))]; rundt(f, 2.4, 7.35, .4, .4, .06, (.16, .07, .05), SRT); jtegn(f, 2.4, 6.95, .06)
doer(f, 5.55, .8, 2.9, .95, (.055, .030, .022), .05); trin(h, f, 5.55, 1.5, .8, (.33, .32, .30), 5); gelt(h, f, 5.55, 1.5, .8, 1.0, ZN); rende(f, 3.8, (4.95,), SRT); tagv(h, f, 6.1, 1.3, 3.8, 1.12); side(l, (3, 6), (1.5,)); [vg(r, x, 1.5, 2.8, .9, 2, 2, MRK) for x in (3, 6)]; bag(b); skorst(h, f, 4.3, 5.6, 7.9, 9.6, RBM, .8); slut(h)
h, q, L, F = E('24, garagen', 193.4, 186.1, 15.0, 5.3, 2.75, RBR); f = F[0]; fladt(h, F, 2.75, SAL, FELT); garp(f, 5.1, 7.1, 2.1, (.050, .030, .026), 9); [f.box(5.1, 7.1, .12 * i, .12 * i + .015, (.025, .016, .014), .055, .04) for i in range(1, 17)]; vipp(f, .5, 2.4, 2.1); f.rect(2.6, 4.3, .05, 1.9, HVK, .03); slut(h)
# ---- no. 26: gable on a canted bay, oval window over the green door
h, q, L, F = E('26', 201.4, 193.5, 11.6, 9.4, 4.2, RBR); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.4, 4.2, 5.0, TGO, 's', RBR, .14); sok(F, .2, (.25, .24, .23)); tand(f, 4.02, 0, 3.2, SAL); rende(f, 4.2, (3.1,), SRT); fg(h, f, 3.25, 7.75, 6.1, 2.8, RBR, TGO, 4.4); K = [(3.6, 0), (4.0, .75), (6.1, .75), (7.15, 0)]; R = [f.p(x, 0, o)[:2] for x, o in K]; h.parts.append(Polygon(R).buffer(.02)); plan_(h, R, 4.6, BLYT)
for i, (a, c) in enumerate(zip(R, R[1:])): y = h.face(a, c); y.rect(0, y.L, 0, 4.58, RBR); y.box(-.08, y.L + .08, 4.5, 4.64, (.46, .46, .44), .14, 0); (vg(y, y.L / 2, 1.8, 3.4, (0, 1.8, .85)[i], (1, 3, 1)[i], 2, HVID, SAL) if i else None)
W3(f, 5.5, 4.75, 5.7, 1.65, 1, HVID, .06); f.window(5.5, 4.75, 5.7, 1.65, 4, 1, HVID, .06, .07); rundt(f, 5.5, 7.35, .5, .5, .06, (.25, .26, .25)); jtegn(f, 5.5, 6.95, .06); rundt(f, 1.9, 3.35, .5, .58, .03, (.40, .41, .40)); doer(f, 1.9, .25, 2.3, 1.0, (.028, .045, .036), .05, True); f.box(1.1, 2.7, 2.55, 2.72, SAL, .22, 0); f.box(2.95, 3.03, 2.1, 2.4, SRT, .12, 0); [vg(l, x, z, z + 1.1, .8, 2, 2) for x in (3, 6) for z in (1.3, 4.7)]
r.window(3.5, 4.4, 6.3, .95, 2, 2, HVID, .07, .05); r.box(2.7, 4.3, 4.2, 4.35, HVK, .9, 0); [railing(h, a, c, 4.35, 5.25, HVK, .12) for a, c in ((r.p(2.7, 0, .88)[:2], r.p(4.3, 0, .88)[:2]), (r.p(2.7, 0, 0)[:2], r.p(2.7, 0, .88)[:2]), (r.p(4.3, 0, .88)[:2], r.p(4.3, 0, 0)[:2]))]; side(r, (6.5,), (1.5,)); bag(b); skorst(h, f, 1.6, 5.2, 8.3, 10.0, RBM, .7); slut(h)
# ---- no. 28: low yellow brick house under a broad dark roof, white recessed balcony in the gable
GUB2 = B(.46, .33, .17); h, q, L, F = E('28', 214.2, 205.8, 18.2, 16.3, 2.45, GUB2); f, r, b, l = F; sadel(h, q, 0, L, 0, 16.3, 2.45, 3.75, (.060, .064, .070), 'd', (.045, .046, .050), .75, (.035, .036, .040)); m = L / 2
f.poly([(m - 1.25, 4.85), (m + 1.25, 4.85), (m, 6.05)], HVK, .05); f.rect(m - .75, m + .75, 2.75, 4.7, (.10, .11, .12), .03); f.window(m, 2.75, 4.65, 1.4, 2, 1, HVK, .06, .04); f.rect(.1, L - .1, 2.4, 2.72, HVK, .5); f.box(.05, L - .05, 2.3, 2.42, HVK, .55, 0); [f.box(m - 2.3, m + 2.3, 2.85 + .19 * i, 2.97 + .19 * i, HVK, .50, .44) for i in range(5)]; [f.box(m + x - .04, m + x + .04, 2.7, 3.75, HVK, .5, .4) for x in (-2.3, 0, 2.3)]
f.window(6.0, .15, 2.15, 2.4, 2, 1, HVK, .07, .05); vg(f, 2.4, .9, 2.1, 1.6, 2, 1, HVK, SAL); [vg(l, x, .9, 2.1, 1.6, 2, 1, HVK, SAL) for x in (3, 7, 12)]; doer(r, 5, .1, 2.2, .95, HVK, .05); [vg(r, x, .9, 2.1, 1.4, 2, 1, HVK, SAL) for x in (9, 13)]; slut(h)

# ================= fences, hedges and gardens, west side
HGR, HGM, HGB, HGT, HGX = (.050, .078, .026), (.072, .094, .032), (.125, .130, .040), (.040, .066, .024), (.090, .070, .030); TRF, TRG_ = (.20, .165, .115), (.27, .255, .215); SVS = (.055, .057, .062)
hh('39, hækken', 22.6, 31.0, -10.0, 1.3, 2.3, (.080, .092, .034), 550); hegn('1, brædder', 31.2, 33.3, -10.0, 1.9, TRF, .155, .125)
[busk('1, krattet bag brædderne %d' % i, vp(s, o), w, z, c, 19302 + i) for i, (s, o, w, z, c) in enumerate(((31.5, -12.6, 3.6, 5.0, HGM), (28.0, -13.0, 3.8, 5.6, (.080, .088, .030)), (24.5, -14.2, 3.2, 4.6, HGR), (32.9, -10.9, 1.9, 2.6, HGR)))]
[spand('1, spand %d' % i, 40.4 + .65 * i, -9.35) for i in range(2)]; hh('1, hækken i gården', 42.6, 50.4, -21.6, 1.2, 1.7, HGR, 551); busk('1, rød vin', vp(43.6, -20.8), 2.2, 3.8, (.15, .045, .030), 19306); busk('1, grøn busk i gården', vp(47.5, -23.0), 3.0, 3.0, (.10, .125, .035), 19307)
GRS = (.20, .205, .215); pl('3-5, skærver', [(51.3, -9.58), (68.6, -9.58), (68.6, -8.85), (51.3, -8.85)], GRS, .07); kant_('3-5, kantsten', 51.3, 68.6, -8.78, .12, (.36, .355, .345), .1)
h = ny(N + '3-5, brandhanen'); p = vp(61.6, -9.2); O4.ror(h, p, .11, 0, .75, (.17, .035, .028), 8); O4.ror(h, p, .15, .62, .74, (.17, .035, .028), 8); O4.ror(h, p, .08, .75, .95, (.17, .035, .028), 8); h.parts = [Point(p).buffer(.1)]; slut(h)
kasse('3-5, grå kasse', *vp(66.7, -9.0), .75, .4, .8, (.17, .175, .16)); busk('3-5, rosenbusken', vp(69.4, -9.9), 1.6, 1.5, (.13, .12, .045), 19308); brev('3-5, postkasser', 70.6, -10.9, (.60, .60, .58))
h = ny(N + '7, den sorte port'); A, Z = vp(69.0, -15.2), vp(75.4, -15.2); O4.bar(h, A, Z, .1, 1.9, SVS, SVS); [[y.rect(.15 * i, .15 * i + .02, .05, 1.88, (.025, .026, .028), .06) for i in range(int(y.L / .15))] for y in (h.face(A, Z), h.face(Z, A))]; h.parts = [LineString([A, Z]).buffer(.08)]; slut(h)
[spand('7, spand %d' % i, 74.9, -11.0 - .65 * i) for i in range(3)]; hv_('7, hækken ved indkørslen', 76.0, -9.9, -15.0, 1.0, 1.75, (.072, .098, .034), 552)
def jern(n, s0, s1, o, z=1.2, st=2.3, c=IR):                                                               # black iron fence: thin bars between square posts
    hegn(n, s0, s1, o, z - .08, c, .12, .02); k = max(1, round((s1 - s0) / st)); [pil_(n + ', stolpe %d' % i, s0 + (s1 - s0) * i / k, o, .14, z + .12, c, c) for i in range(k + 1)]
jern('7, jernhegnet', 76.3, 89.6, -9.1); jern('7, jernhegnet nord', 94.2, 98.2, -9.1); h = ny(N + '7, porten'); A, Z = vp(89.6, -9.1), vp(94.2, -9.1)
for y in (h.face(A, Z), h.face(Z, A)): [y.rect(.12 * i, .12 * i + .022, .08, 1.05 + .3 * math.sin(math.pi * min(1, .12 * i / y.L)), IR, .01) for i in range(int(y.L / .12))]; [y.rect(0, y.L, z, z + .04, IR, .015) for z in (.12, .95)]
h.parts = [LineString([A, Z]).buffer(.05)]; slut(h)
def _sidst(): return G.H[-1] if hasattr(G, 'H') else O4.HOUSES[-1]
for i, (s, w, z) in enumerate(((80.3, 1.2, 1.9), (77.6, .9, 1.4))): kugle('7, opstammet %d' % i, vp(s, -10.1), w, z - 1.0, z, (.095, .125, .034), 19310 + i, .035)
[busk('7, busk %d' % i, vp(s, o), w, z, c, 19312 + i) for i, (s, o, w, z, c) in enumerate(((83.2, -10.3, .9, 1.1, HGB), (85.4, -10.3, .9, 1.2, (.16, .145, .05)), (88.0, -10.4, 1.7, 1.4, (.085, .13, .034)), (90.0, -11.6, 1.5, 1.2, HGM), (96.0, -10.6, 1.8, 1.5, (.17, .14, .045)), (98.3, -10.4, 1.6, 1.5, HGM)))]; hv_('7, hækken mod nr. 9', 99.3, -10.0, -19.0, 1.0, 1.4, HGR, 553)
[busk('9, busk %d' % i, vp(s, o), w, z, c, 19318 + i) for i, (s, o, w, z, c) in enumerate(((103.6, -8.95, 1.8, 1.35, HGX), (105.3, -9.0, 1.2, .9, HGB), (109.3, -9.9, 2.6, 2.7, (.045, .062, .024)), (101.4, -9.0, 1.2, .8, HGM), (110.9, -10.3, 1.7, 1.9, (.06, .07, .03))))]; hh('9, hækken', 110.6, 112.9, -9.35, .9, 1.1, HGR, 554)
carport('9, det mørke halvtag', ((114.4, -12.0), (117.3, -12.0), (117.3, -13.1), (114.4, -13.1)), 2.3)
Q = random.Random(66); s = 119.9
while s < 128.0: w = Q.uniform(.42, .66); g = Q.uniform(.8, 1.15); sten('11, kampesten %d' % int(s * 10), vp(s, -9.0), w, Q.uniform(.3, .42), tuple(v * g for v in (.285, .262, .225)), 19330 + int(s * 10) % 60); s += w * .95
[busk('11, busk %d' % i, vp(s, o), w, z, c, 19323 + i) for i, (s, o, w, z, c) in enumerate(((121.2, -9.35, 1.4, 1.5, (.12, .11, .045)), (123.0, -9.3, 1.7, 1.9, (.075, .125, .034)), (124.7, -9.3, 1.2, 1.5, HGM), (126.6, -10.2, 1.5, 1.7, (.13, .08, .035)), (128.0, -10.4, 1.7, 1.4, HGM)))]; spand('11, spand', 118.0, -9.3)
hh('13, den røde bærhæk', 128.9, 139.0, -9.75, 1.5, 1.45, (.105, .075, .030), 555); h = ny(N + '13, bær på hækken'); Q = random.Random(5)
for _ in range(430): p = vp(Q.uniform(129, 139), -8.93 - .02 * Q.random()); z = Q.uniform(.3, 1.4); r_ = .035; c = Q.choice(((.34, .050, .022), (.27, .035, .02), (.38, .09, .025))); h.quad([(p[0], p[1] - r_, z), (p[0], p[1] + r_, z), (p[0] + .01, p[1] + r_, z + 2 * r_), (p[0] + .01, p[1] - r_, z + 2 * r_)], c)
h.parts = [Point(vp(134, -9.6)).buffer(.1)]; slut(h); brev('13, postkasse', 139.7, -9.2, (.33, .345, .35)); busk('13, busken ved gavlen', vp(141.0, -12.0), 1.9, 1.5, (.11, .105, .038), 19340); h = ny(N + '13, espalier'); y = h.face(vp(137.4, -12.68), vp(138.6, -12.68)); [y.poly([(.6 + k * .05, .2), (.6 + k * .05 + .04, .2), (.6 + k * .22 + .04, 1.7), (.6 + k * .22, 1.7)], (.42, .36, .27), .03) for k in (-2, -1, 0, 1, 2)]; [y.rect(.6 - .1 * a - .15, .6 + .1 * a + .15, .5 * a, .5 * a + .04, (.42, .36, .27), .04) for a in (1, 2, 3)]; h.parts = [Point(vp(138, -12.7)).buffer(.05)]; slut(h)
hv_('15, den høje hæk', 147.8, -9.0, -12.5, 1.5, 2.1, (.060, .088, .028), 556); busk('15, lys busk bag hækken', vp(147.6, -14.0), 2.2, 2.4, (.10, .12, .034), 19341)
def hvidt(n, s0, s1, o, z=.95, st=2.7, k_=1): hegn(n, s0, s1, o, z - .08, HVID, .115, .075); k = max(1, round((s1 - s0) / st)); [pil_(n + ', stolpe %d' % i, s0 + (s1 - s0) * i / k, o, .13, z + .1, HVID, HVID) for i in range(k + 1)] if k_ else None
hvidt('15, hvidt stakit', 148.9, 163.3, -9.1); busk('15, ahornen', vp(151.9, -11.2), 2.2, 2.2, (.085, .14, .040), 19342); [busk('15, busk %d' % i, vp(s, o), w, z, c, 19343 + i) for i, (s, o, w, z, c) in enumerate(((155.3, -11.4, 1.6, 1.0, HGX), (157.4, -11.2, 1.7, .9, (.13, .085, .04)), (153.6, -10.4, 1.3, .8, (.12, .07, .035)), (159.0, -11.3, 1.3, 1.0, HGM)))]
hh('17, hækken', 164.0, 174.3, -9.3, 1.0, 1.3, (.058, .100, .026), 557); brev('17, postkasse', 174.9, -9.1, SVS); [spand('17, spand %d' % i, 174.4, -11.2 - .7 * i) for i in range(2)]; busk('17, lille træ i haven', vp(176.3, -14.4), 2.0, 2.5, (.085, .085, .040), 19348); hh('17, hækken mod nr. 19', 179.7, 183.0, -10.6, 1.1, 1.3, HGM, 558)
pl('17, lys kant i indkørslen', [(174.9, -9.0), (175.4, -9.0), (179.0, -16.0), (178.5, -16.0)], (.44, .44, .42), .07)
def traad(n, s0, s1, o, z=1.05, st=1.95):                                                                  # white steel frames with rounded corners and a wire mesh
    h = ny(N + n); k = round((s1 - s0) / st); w = (s1 - s0) / k
    for i in range(k):
        A, Z = vp(s0 + w * i + .05, o), vp(s0 + w * (i + 1) - .05, o)
        for y in (h.face(A, Z), h.face(Z, A)):
            l = y.L; [y.rect(a, c, z0, z1, HVK, .02) for a, c, z0, z1 in ((.1, l - .1, .12, .17), (.1, l - .1, z - .05, z), (0, .05, .22, z - .1), (l - .05, l, .22, z - .1))]; [y.poly(p, HVK, .02) for p in ([(0, .22), (.05, .22), (.12, .17), (.10, .12)], [(l - .05, .22), (l, .22), (l - .10, .12), (l - .12, .17)], [(0, z - .1), (.10, z), (.12, z - .05), (.05, z - .1)], [(l - .05, z - .1), (l - .12, z - .05), (l - .10, z), (l, z - .1)])]
            [y.rect(a, a + .008, .17, z - .05, (.50, .51, .50), .01) for a in [.05 + .11 * j for j in range(1, int((l - .1) / .11) + 1)]]; [y.rect(.05, l - .05, b_, b_ + .008, (.50, .51, .50), .01) for b_ in [.17 + .11 * j for j in range(1, 7)]]
        O4.ror(h, vp(s0 + w * i, o), .035, 0, z + .06, HVK, 6)
    O4.ror(h, vp(s1, o), .035, 0, z + .06, HVK, 6); h.parts = [LineString([vp(s0, o), vp(s1, o)]).buffer(.06)]; slut(h)
traad('19, trådhegnet', 180.3, 197.9, -9.05); kasse('19, rød kasse', *vp(194.3, -8.75), .4, .35, .7, (.16, .03, .028)); kugle('19, opstammet busk', vp(195.0, -10.4), 1.1, 1.3, 2.1, (.095, .10, .04), 19349, .04)
hvidt('21, hvidt stakit', 198.3, 209.4, -9.05, 1.15, 2.2); h = ny(N + '21, den hvide låge'); A, Z = vp(207.7, -13.2), vp(210.6, -13.0); O4.bar(h, A, Z, .08, 1.75, HVK, HVK); [[y.rect(.14 * i, .14 * i + .015, .05, 1.72, (.45, .45, .44), .05) for i in range(1, int(y.L / .14))] for y in (h.face(A, Z), h.face(Z, A))]; h.parts = [LineString([A, Z]).buffer(.07)]; slut(h); kugle('21, kegletræ', vp(200.2, -9.9), .95, .1, 2.0, (.045, .075, .030), 19350, .04); kasse('21, grå kasse', *vp(200.5, -8.7), .6, .35, .8, (.17, .175, .16))
pl('27, bed mod nr. 21', [(209.7, -10.6), (210.7, -10.6), (210.7, -6.3), (209.7, -6.3)], (.10, .075, .052), .07); kugle('27, søjletræ', vp(210.1, -9.3), 1.15, .2, 3.1, (.040, .062, .026), 19351, .05); [busk('27, busk %d' % i, vp(s, -6.05 if i < 3 else -7.6), 1.25, z, c, 19352 + i) for i, (s, z, c) in enumerate(((215.9, .9, HGM), (217.1, .8, (.12, .12, .045)), (218.2, 1.0, (.11, .13, .04)), (210.1, .6, (.07, .12, .035))))]; spand('27, sort postkasse', 219.6, -6.9); mu('27, muren ved indkørslen', [(219.2, -15.2), (222.0, -15.2)], 1.5, LAX, TGS, .25); [(pil_('27, krukke %d' % i, 222.0, -7.3 - 1.0 * i, .45, .5, SVS, SVS), busk('27, plante i krukke %d' % i, vp(222.0, -7.3 - 1.0 * i), .7, 1.1, HGX, 19356 + i)) for i in range(2)]

# ================= fences, hedges and gardens, east side
[busk('43, krattet mod nr. 4 %d' % i, vp(s, o), w, z, c, 19360 + i) for i, (s, o, w, z, c) in enumerate(((24.9, 11.6, 2.9, 3.2, (.060, .100, .030)), (24.0, 14.5, 3.0, 2.8, HGM), (25.0, 17.5, 2.6, 3.4, HGR)))]; [spand('43, spand %d' % i, s, o) for i, (s, o) in enumerate(((22.3, 10.3), (21.5, 10.3), (20.7, 10.3), (23.1, 10.4)))]
hh('4, hækken', 29.6, 35.1, 9.95, .55, .75, HGR, 559); hh('4, hækken syd', 26.6, 28.4, 9.95, .6, 1.0, HGR, 560); [kugle('4, lille cypres %d' % i, vp(s, 10.3), .42, .05, 1.35, (.030, .050, .024), 19363 + i, .03) for i, s in enumerate((34.2, 33.5))]; busk('4, magnolia', vp(30.6, 10.25), .9, 1.3, (.11, .14, .035), 19365)
pl('6, skærver', [(39.0, 10.48), (48.2, 10.48), (48.2, 9.8), (39.0, 9.8)], GRS, .07); [busk('6, bambus %d' % i, vp(s, 10.1), 1.9, 1.35, (.065, .125, .035), 19366 + i) for i, s in enumerate((41.7, 45.9))]; hegn('6, brædder', 48.5, 53.9, 16.0, 1.6, (.19, .165, .135), .15, .135); pil_('6, sort postkasse', 51.3, 10.0, .3, 1.15, SVS, SVS)
[busk('8, bed %d' % i, vp(s, 10.4), w, z, c, 19370 + i) for i, (s, w, z, c) in enumerate(((54.9, 1.0, .9, (.12, .10, .045)), (53.6, 1.2, .8, (.13, .075, .035))))]; [spand('8, spand %d' % i, s, o) for i, (s, o) in enumerate(((62.9, 10.3), (62.3, 9.95)))]
BED = (.34, .225, .18); pl('10, lyserødt bed', [(71.3, 10.1), (78.9, 10.1), (78.9, 12.9), (71.3, 12.9)], BED, .07); kant_('10, kantsten', 71.3, 79.0, 10.05, .14, (.36, .35, .34), .12)
[busk('10, plante %d' % i, vp(s, o), w, z, c, 19372 + i) for i, (s, o, w, z, c) in enumerate(((78.0, 10.7, .8, .6, HGB), (77.1, 10.6, .7, .55, HGB), (75.0, 10.6, .8, .7, (.13, .15, .04)), (74.2, 10.8, .7, .6, HGB), (72.4, 10.8, .9, .7, HGB), (76.9, 11.9, 1.5, 2.0, (.10, .12, .036)), (78.6, 12.0, 1.1, 1.3, HGM), (75.4, 12.3, 1.4, .8, (.075, .12, .035)), (73.9, 12.2, 1.4, .9, (.16, .15, .09)), (72.8, 12.4, 1.2, .7, HGM)))]
def graes(n, p, z, w, sd, c=(.15, .19, .075), k=300):                                                      # tall ornamental grass: arching blades from one root
    Q = random.Random(sd); h = ny(N + n)
    for _ in range(k):
        v = Q.uniform(0, 6.283); r_ = w / 2 * Q.uniform(.3, 1.0); t = z * Q.uniform(.75, 1.05); d = (math.cos(v), math.sin(v)); m = (-d[1] * .014, d[0] * .014); K = [(p[0] + d[0] * r_ * u, p[1] + d[1] * r_ * u, t * f_) for u, f_ in ((.08, 0), (.3, .7), (.65, 1), (1, .72))]; c_ = tuple(j * Q.choice((.7, .95, 1.2, 1.5)) for j in c)
        for a, e_ in zip(K, K[1:]): g = [(a[0] - m[0], a[1] - m[1], a[2]), (a[0] + m[0], a[1] + m[1], a[2]), (e_[0] + m[0], e_[1] + m[1], e_[2]), (e_[0] - m[0], e_[1] - m[1], e_[2])]; h.quad(g, c_); h.quad(g[::-1], c_)
    h.parts = [Point(p).buffer(.3)]; slut(h)
graes('10, det høje pampasgræs', vp(71.6, 12.2), 2.6, 2.3, 19383); brev('10, postkasse', 79.6, 10.3, (.33, .345, .35)); hegn('10, lavt træhegn', 80.0, 81.3, 10.3, .8, TRF, .6, .1)
h = ny(N + '12, den grønne port'); A, Z = vp(84.4, 11.0), vp(87.3, 11.0); O4.bar(h, A, Z, .08, 1.75, (.120, .125, .075), (.15, .15, .10)); [[y.rect(.14 * i, .14 * i + .015, .05, 1.72, (.055, .058, .035), .05) for i in range(1, int(y.L / .14))] for y in (h.face(A, Z), h.face(Z, A))]; y = h.face(Z, A); y.rect(1.0, 1.25, 1.25, 1.55, HVT, .06); y.poly([(1.125 + .1 * math.cos(math.pi * i / 6), 1.4 + .1 * math.sin(math.pi * i / 6)) for i in range(12)], (.02, .06, .30), .07); h.parts = [LineString([A, Z]).buffer(.07)]; slut(h)
hh('12, hækken', 88.0, 99.6, 10.35, 1.0, 1.05, (.055, .075, .030), 562); [busk('12, busk %d' % i, vp(s, o), w, z, c, 19384 + i) for i, (s, o, w, z, c) in enumerate(((89.4, 11.9, 2.3, 2.7, (.060, .092, .030)), (91.3, 12.0, 2.0, 3.6, (.085, .085, .032)), (87.9, 11.4, 1.1, .9, (.11, .05, .04)), (97.9, 12.0, 1.6, 1.0, HGM)))]; hv_('12, hækken ved indkørslen', 102.9, 10.3, 16.5, .9, 1.25, (.050, .085, .028), 563); brev('12, postkasse', 101.9, 10.3, (.33, .345, .35))
hh('14, bøgehækken', 107.3, 117.4, 10.55, 1.2, 1.75, (.110, .105, .034), 564); hh('14, bøgehækken nord', 119.0, 120.4, 10.55, 1.2, 1.7, (.110, .105, .034), 565); pil_('14, postkasse', 109.5, 9.95, .32, 1.3, (.13, .135, .125), (.13, .135, .125)); kasse('14, skjuler til spande', *vp(108.3, 9.95), 1.5, .5, .95, (.10, .105, .10)); kugle('14, søjlecypres', vp(117.6, 13.6), .6, .1, 2.2, (.050, .085, .030), 19388, .04); kugle('14, søjlecypres 2', vp(119.6, 13.6), .6, .1, 2.3, (.050, .085, .030), 19389, .04)
hh('16, hækken', 120.6, 127.5, 10.75, 1.1, 1.45, (.045, .082, .026), 566); Q = random.Random(67); s = 120.3
while s < 127.9: w = Q.uniform(.4, .62); g = Q.uniform(.85, 1.15); sten('16, kampesten %d' % int(s * 10), vp(s, 10.0), w, Q.uniform(.24, .34), tuple(v * g for v in (.265, .235, .195)), 19390 + int(s * 10) % 60); s += w * .95
hv_('16, hækken mod nr. 18', 132.9, 10.3, 19.0, 1.1, 1.55, (.045, .080, .026), 567); spand('16, spand', 129.2, 10.6); brev('16, postkasse', 130.6, 10.2, (.33, .345, .35))
hh('18, hækken', 133.4, 136.0, 10.5, 1.1, 1.6, (.045, .080, .026), 568); grædepil(N + '18, pilen', vp(137.6, 11.0), 5.1, 5.0, 19396); _p = _sidst(); _p.parts = [Point(vp(137.6, 11.0)).buffer(.35)]
hv_('20, hækken i indkørslen', 147.0, 10.5, 15.5, .8, 1.5, (.065, .105, .030), 569); hvidt('20, hvidt stakit', 150.9, 160.5, 10.1, 1.1, 2.4); h = ny(N + '20, stakittet langs indkørslen'); [O4.fence(N + '20, stakit %d' % i, [vp(s, 10.2), vp(s, 17.0)], 1.05, HVID, .115, .075, 2.2) for i, s in enumerate((150.8, 160.6))]; h.parts = [Point(vp(150.8, 12)).buffer(.05)]; slut(h); brev('20, postkasse', 158.3, 10.0, SVS)
hvidt('22, hvidt stakit', 165.0, 175.2, 10.1, .95, 2.4); pil_('22, grå postkasse', 173.4, 9.95, .45, 1.15, (.070, .090, .13), (.070, .090, .13)); [(busk('22, klippet kuppel %d' % i, vp(s, 11.1), 1.75, 1.45, (.060, .088, .030), 19397 + i)) for i, s in enumerate((166.6, 171.5))]; busk('22, mørk busk ved gavlen', vp(165.2, 12.0), 1.1, 1.3, HGR, 19399)
hv_('22, hækken mod nr. 24', 175.9, 11.5, 20.0, 1.2, 1.5, (.055, .080, .030), 570)
h = ny(N + '24, den flade fyr'); Q = random.Random(41); p0 = vp(177.5, 12.0); O4.ror(h, p0, .12, 0, 1.8, (.09, .07, .055), 7)
for lag, (z, r_) in enumerate(((1.2, 1.5), (1.65, 1.75), (2.1, 1.5), (2.5, 1.0))):
    for _ in range(190): v = Q.uniform(0, 6.283); u = r_ * math.sqrt(Q.random()); x, y_ = p0[0] + u * math.cos(v), p0[1] + u * math.sin(v); zz = z + Q.uniform(-.1, .12) - .12 * u / r_; l = Q.uniform(.12, .24); t = Q.uniform(0, 3.14); a = (l * math.cos(t), l * math.sin(t)); c_ = tuple(k * Q.choice((.6, .85, 1.1, 1.4)) for k in (.040, .066, .026)); g = [(x - a[0], y_ - a[1], zz), (x + a[1] * .5, y_ - a[0] * .5, zz + .08), (x + a[0], y_ + a[1], zz + Q.uniform(-.04, .1)), (x - a[1] * .5, y_ + a[0] * .5, zz + .05)]; h.quad(g, c_); h.quad(g[::-1], tuple(.6 * k for k in c_))
h.parts = [Point(p0).buffer(.5)]; slut(h)
[busk('24, busk %d' % i, vp(s, o), w, z, c, 19400 + i) for i, (s, o, w, z, c) in enumerate(((176.0, 10.7, 1.6, 1.0, HGM), (178.4, 10.7, 1.7, 1.1, (.085, .10, .040)), (179.9, 11.2, 1.4, 1.5, (.065, .11, .034)), (182.3, 11.0, 1.0, 1.2, (.12, .15, .034))))]; [sten('24, kampesten %d' % i, vp(s, 10.15), w, z, (.31, .285, .245), 19405 + i) for i, (s, w, z) in enumerate(((176.3, .7, .45), (177.4, .95, .6), (178.6, .8, .5), (179.6, .6, .4), (180.5, .55, .35), (183.0, .5, .3)))]; brev('24, postkasse', 181.3, 10.3, SVS); pil_('24, grå kasse', 175.4, 9.9, .4, .65, (.17, .175, .16), (.17, .175, .16))
hv_('24, hækken mellem indkørslerne', 189.0, 10.1, 15.0, 1.2, 1.3, (.050, .088, .026), 571); hh('26, hækken', 193.9, 196.7, 10.45, 1.0, 1.25, (.050, .088, .026), 572); hh('26, hækken nord', 199.6, 204.0, 10.45, 1.0, 1.3, (.050, .085, .026), 573)
for i, (s, w, z) in enumerate(((197.0, 1.35, 2.5), (199.3, 1.35, 2.4))): busk('26, bue af liguster %d' % i, vp(s, 10.5), w * 1.6, z, (.055, .098, .028), 19412 + i)
h = ny(N + '26, buen over lågen'); Q = random.Random(9)
for _ in range(620): s, o, z = Q.uniform(196.7, 199.7), 10.5 + Q.uniform(-.75, .75), 2.05 + .8 * Q.random(); p = vp(s, o); l = Q.uniform(.09, .17); t = Q.uniform(0, 3.14); u = Q.uniform(-1, 1); c_ = tuple(k * Q.choice((.5, .8, 1.1, 1.4)) for k in (.055, .098, .028)); a, b_ = (l * math.cos(t), l * math.sin(t), l * u * .6), (-l * math.sin(t) * .5, l * math.cos(t) * .5, l * .7); g = [tuple(c + k * e_[j] for j, c in enumerate((*p, z))) for e_, k in ((a, -1), (b_, -1), (a, 1), (b_, 1))]; h.quad(g, c_); h.quad(g[::-1], c_)
h.parts = [Point(vp(196.6, 10.5)).buffer(.1)]; slut(h)
def thuja(n, s0, s1, o, z, w, sd, c=(.040, .070, .026)):                                                   # row of untrimmed conifers that have grown into a hedge, pointed tops of uneven height
    Q = random.Random(sd); h = ny(N + n); k = round((s1 - s0) / .85)
    for i in range(k):
        p = vp(s0 + (s1 - s0) * (i + .5) / k, o + Q.uniform(-.08, .08)); zz = z * Q.uniform(.88, 1.14); m = 9; T = [(0, .85), (.12, 1), (.45, .92), (.75, .55), (.92, .2), (1, .02)]; rr = w / 2; K = [[(p[0] + rr * u * Q.uniform(.85, 1.1) * math.cos(2 * math.pi * j / m), p[1] + rr * u * Q.uniform(.85, 1.1) * math.sin(2 * math.pi * j / m), zz * v) for j in range(m)] for v, u in T]
        for e_, (g, d) in enumerate(zip(K, K[1:])): [h.quad([g[j], g[(j + 1) % m], d[(j + 1) % m], d[j]], tuple((.38 + .07 * e_) * v for v in c)) for j in range(m)]
        for _ in range(int(62 * zz)):
            v = Q.random() ** .9 * .95; u = next(u0 + (u1 - u0) * (v - v0) / (v1 - v0) for (v0, u0), (v1, u1) in zip(T, T[1:]) if v0 <= v <= v1); t = Q.uniform(0, 6.283); r_ = rr * u + Q.uniform(-.03, .09); x = (p[0] + r_ * math.cos(t), p[1] + r_ * math.sin(t), zz * v); l = Q.uniform(.12, .26); b_ = Q.uniform(.03, .065); tl = Q.uniform(-.25, .25); A_ = (-math.sin(t), math.cos(t)); c_ = tuple(f_ * Q.choice((.6, .85, 1.1, 1.4, 1.7)) for f_ in c); g = [(x[0], x[1], x[2] - .04), (x[0] + A_[0] * (b_ + tl * l * .5) + .03 * math.cos(t), x[1] + A_[1] * (b_ + tl * l * .5) + .03 * math.sin(t), x[2] + l * .5), (x[0] + A_[0] * tl * l, x[1] + A_[1] * tl * l, x[2] + l), (x[0] - A_[0] * (b_ - tl * l * .5) + .03 * math.cos(t), x[1] - A_[1] * (b_ - tl * l * .5) + .03 * math.sin(t), x[2] + l * .5)]; h.quad(g, c_); h.quad(g[::-1], c_)
    A, Z = vp(s0, o), vp(s1, o); h.parts = [LineString([A, Z]).buffer(w * .4)]; slut(h)
thuja('28, thujahækken', 205.0, 219.4, 10.55, 1.9, 1.15, 77); thuja('30, thujahækken', 226.6, 239.6, 11.0, 2.35, 1.35, 78)
h = ny(N + '28, det sorte brædehegn'); P_ = [vp(220.0, 10.4), vp(220.3, 24.0)]
for y in (h.face(*P_), h.face(*P_[::-1])): [y.box(0, y.L, .12 + .17 * i, .26 + .17 * i, (.040, .041, .044), .03, 0) for i in range(9)]; [y.box(2.25 * i, 2.25 * i + .09, 0, 1.68, (.030, .031, .034), .05, 0) for i in range(7)]; y.rect(.5, 1.3, 1.0, 1.35, HVK, .05)
h.parts = [LineString(P_).buffer(.07)]; slut(h)
h = ny(N + '30, rørgelænderet'); P_ = [vp(226.8, 9.75), vp(231.0, 9.75), vp(235.3, 9.75), vp(239.4, 10.1)]; [O4.ror(h, p, .03, 0, 1.0, ZN, 7) for p in P_]
for a, c in zip(P_, P_[1:]): [y.box(0, y.L, .95, 1.01, ZN, .03, 0) for y in (h.face(a, c), h.face(c, a))]
h.parts = [LineString(P_).buffer(.05)]; slut(h)

# ================= the street: drives, trees, lamps, signs, chicanes, paint
FL_, BRO, GRU = (.285, .275, .255), (.265, .215, .180), (.255, .25, .24)
for n, s0, s1, o0, o1, c in (('1, gårdens brosten', 42.2, 51.1, -8.9, -21.0, FL_), ('1, foran porten', 35.4, 39.0, -8.9, -9.9, GRU), ('7, indkørslen', 69.0, 75.6, -8.9, -15.1, FL_), ('7, carportens gulv', 89.7, 97.0, -9.2, -20.5, FL_), ('9, indkørslen', 113.2, 117.5, -8.9, -13.1, FL_), ('11, trappens plads', 117.6, 120.4, -8.8, -9.7, GRU), ('13, indkørslen', 141.0, 146.6, -8.9, -21.5, (.29, .235, .20)), ('15, gangen', 160.4, 163.2, -9.2, -14.6, FL_), ('17, grus', 174.5, 179.5, -8.9, -16.0, (.185, .19, .20)), ('19, indkørslen', 180.3, 184.2, -9.2, -18.9, GRU), ('21, gangen', 207.6, 209.5, -8.9, -13.0, FL_), ('27, pladsen', 218.9, 222.1, -5.9, -15.0, (.30, .28, .245)),
                             ('4, indkørslen', 35.2, 38.8, 9.6, 11.8, GRU), ('6, gangen', 48.8, 50.7, 9.7, 15.9, BRO), ('8, indkørslen', 59.4, 66.4, 9.7, 15.9, (.25, .195, .160)), ('10, indkørslen', 66.6, 71.0, 9.7, 16.0, GRU), ('12, hjulspor a', 84.9, 85.5, 9.7, 10.9, (.50, .48, .44)), ('12, hjulspor b', 86.2, 86.8, 9.7, 10.9, (.50, .48, .44)), ('12, gangen', 100.2, 101.4, 9.7, 13.1, GRU), ('14, indkørslen', 103.4, 106.3, 9.7, 24.0, (.34, .315, .275)), ('14, gangen', 117.6, 118.8, 9.7, 16.0, GRU), ('16, trappens plads', 127.7, 129.6, 9.7, 13.0, (.36, .35, .32)), ('16, indkørslen', 129.7, 132.3, 9.7, 21.0, (.31, .30, .285)), ('18, indkørslen', 142.4, 146.4, 9.7, 19.0, FL_), ('20, indkørslen', 147.5, 150.5, 9.7, 13.3, FL_), ('22, indkørslen a', 161.0, 163.0, 9.7, 20.0, (.30, .195, .165)), ('22, indkørslen b', 163.1, 164.6, 9.7, 20.0, (.36, .33, .275)), ('24, gangen', 180.0, 181.0, 9.7, 11.0, GRU), ('24, indkørslen', 184.2, 188.2, 9.7, 14.9, GRU), ('26, indkørslen', 189.8, 193.2, 9.7, 14.9, GRU), ('28, parkeringen', 220.3, 226.0, 9.5, 23.0, (.27, .265, .255))): pl(n, [(s0, o0), (s1, o0), (s1, o1), (s0, o1)][::1 if o1 > 0 else -1], c, .055)
TV = (14.8, 20.5, 45.2, 56.0, 67.0, 82.3, 92.6, 102.9, 120.4, 130.6, 151.6, 167.0, 175.8, 187.3, 195.0, 203.6); TO = (14.6, 20.6, 27.4, 33.9, 47.6, 54.4, 78.8, 93.8, 109.5, 125.9, 136.4, 140.9, 153.2, 159.5, 170.4, 178.0, 191.0, 200.7); NYP = (56.0, 167.0, 175.8, 151.6, 102.9); NYO = (78.8, 93.8, 109.5, 125.9, 153.2)
def stoette(n, s, o):                                                                                      # two round stakes with a strap round a young tree
    h = ny(N + n); [O4.ror(h, vp(s + k * .42, o), .045, 0, 1.15, (.29, .25, .17), 7) for k in (-1, 1)]; y = h.face(vp(s - .42, o), vp(s + .42, o)); [y_.rect(0, .84, 1.0, 1.06, (.05, .05, .05), 0) for y_ in (y, h.face(vp(s + .42, o), vp(s - .42, o)))]; h.parts = [Point(vp(s, o)).buffer(.2)]; slut(h)
[stoette('støtte vest %d' % i, s, -5.5) for i, s in enumerate(NYP)]; [stoette('støtte øst %d' % i, s, 6.55) for i, s in enumerate(NYO)]
[lam(160 + i, vp(s, o), 7.2) for i, (s, o) in enumerate(((35.2, -6.2), (69.0, -6.2), (99.8, -6.2), (133.4, -6.2), (164.6, -6.2), (198.2, -6.2)))]; lam(166, vp(226.1, -5.75), 7.2)
def ss(s): return math.atan2(vp(s + 1, 0)[1] - vp(s, 0)[1], vp(s + 1, 0)[0] - vp(s, 0)[0])                # direction north along the street, radians
RDS = (.34, .03, .03)
def advars(n, s, o, nord):                                                                                 # triangle with the narrowing road; nord = it faces traffic going north
    h = ny(N + n); p = vp(s, o); O4.ror(h, p, .035, 0, 2.75, ZN, 7); O4.ror(h, p, .04, .45, .75, (.30, .05, .04), 7); v = ss(s) + (math.pi if nord else 0); a = (-math.sin(v), math.cos(v)); P = [(p[0] + k * .5 * a[0], p[1] + k * .5 * a[1]) for k in (-1, 1)]
    for y in (h.face(*P), h.face(*P[::-1])):
        m = y.p(.5, 2, 1); fr = (m[0] - p[0]) * math.cos(v) + (m[1] - p[1]) * math.sin(v) > 0; T = lambda k: [(.5 - .46 * k, 2.42 - .27 * k), (.5 + .46 * k, 2.42 - .27 * k), (.5, 2.42 + .53 * k)]; y.poly(T(1), RDS if fr else ZN, .045)
        if fr: y.poly(T(.68), HVT, .055); [y.poly([(.5 + s_ * .13, 2.27), (.5 + s_ * .10, 2.27), (.5 + s_ * .10, 2.40), (.5 + s_ * .04, 2.50), (.5 + s_ * .04, 2.60), (.5 + s_ * .07, 2.60), (.5 + s_ * .07, 2.52), (.5 + s_ * .13, 2.42)][:: s_], SRT, .065) for s_ in (-1, 1)]
    h.parts = [Point(p).buffer(.05)]; slut(h)
def pile2(y, x, z, r, o, c1, c2):                                                                          # two opposite arrows
    for s_, c in ((-1, c1), (1, c2)): d = -s_ * 1 if s_ < 0 else -1; e = 1 if s_ < 0 else -1; m = x + s_ * r * .34; y.rect(m - .035, m + .035, z - .5 * r, z + .5 * r, c, o); y.poly([(m - .11, z + e * .2 * r), (m + .11, z + e * .2 * r), (m, z + e * .62 * r)][::e], c, o)
def moede(n, s, o, nord, frem):                                                                            # meeting signs at a narrowing: the blue square (go first) or the red ring (give way)
    h = ny(N + n); p = vp(s, o); O4.ror(h, p, .035, 0, 2.75, ZN, 7); O4.ror(h, p, .04, .45, .75, (.30, .05, .04), 7); v = ss(s) + (math.pi if nord else 0); a = (-math.sin(v), math.cos(v)); P = [(p[0] + k * .32 * a[0], p[1] + k * .32 * a[1]) for k in (-1, 1)]
    for y in (h.face(*P), h.face(*P[::-1])):
        m = y.p(.3, 2, 1); fr = (m[0] - p[0]) * math.cos(v) + (m[1] - p[1]) * math.sin(v) > 0; cirk = lambda k: [(.32 + k * .32 * math.cos(math.pi * i / 12), 2.35 + k * .32 * math.sin(math.pi * i / 12)) for i in range(24)]
        if frem: y.rect(0, .64, 2.03, 2.67, HVT if fr else ZN, .045); fr and (y.rect(.03, .61, 2.06, 2.64, (.015, .10, .42), .055), pile2(y, .32, 2.35, .34, .065, (.45, .03, .03), HVT))
        else: y.poly(cirk(1), RDS if fr else ZN, .045); fr and (y.poly(cirk(.76), HVT, .055), pile2(y, .32, 2.35, .30, .065, SRT, (.42, .03, .03)))
    h.parts = [Point(p).buffer(.05)]; slut(h)
advars('vejen snævrer ind, syd', 32.0, 6.5, 1); moede('mødeskilt ved nr. 6', 45.6, 6.5, 1, 0); moede('mødeskilt ved nr. 20', 150.9, 6.5, 1, 0); moede('mødeskilt ved nr. 17', 178.6, -5.9, 0, 1); advars('vejen snævrer ind, nord', 199.9, -5.6, 0)
# the four islands: black rubber pads with white ends, red and white posts and a striped marker board
GUM = (.030, .030, .032); RHV = ((.46, .035, .028), HVT)
def helle(i, s0, s1, o0, o1, tavle):
    A, Z = vp(s0, o0), vp(s1, o1); h = ny(N + 'indsnævring %d' % i); d = math.dist(A, Z); u = ((Z[0] - A[0]) / d, (Z[1] - A[1]) / d); n_ = (-u[1], u[0]); P = lambda t, w: (A[0] + u[0] * t + n_[0] * w, A[1] + u[1] * t + n_[1] * w)
    h.block(ccw([P(.25, -.36), P(d - .25, -.36), P(d - .25, .36), P(.25, .36)]), 0, .13, GUM, GUM); [h.block(ccw([P(t0, -.34), P(t1, -.2), P(t1, .2), P(t0, .34)]), 0, .10, (.46, .46, .43), (.50, .50, .47)) for t0, t1 in ((.25, 0), (d - .25, d))]; [h.block(ccw([P(t, -.36), P(t + .03, -.36), P(t + .03, .36), P(t, .36)]), .13, .15, (.06, .06, .062), (.06, .06, .062)) for t in [.35 + .25 * k for k in range(int((d - .6) / .25))]]
    for t in (.55, d / 2, d - .55):
        for k in range(5): O4.ror(h, P(t, 0), .075, .13 + .17 * k, .30 + .17 * k, RHV[k % 2], 10)
        O4.ror(h, P(t, 0), .08, .98, 1.02, RHV[0], 10)
    t = .95 if tavle > 0 else d - .95; c = P(t, 0); v = ss(s0) + (math.pi if tavle > 0 else 0); a = (-math.sin(v), math.cos(v)); R = [(c[0] + k * .16 * a[0], c[1] + k * .16 * a[1]) for k in (-1, 1)]
    for y in (h.face(*R), h.face(*R[::-1])): y.box(0, .32, .13, 1.02, SRT, .05, -.05); y.rect(.02, .30, .18, .98, HVT, .055); [y.poly([(.02, .2 + .27 * k), (.30, .36 + .27 * k), (.30, .49 + .27 * k), (.02, .33 + .27 * k)], RHV[0], .06) for k in range(3) if .49 + .27 * k < 1.0]
    h.parts = [LineString([P(.3, 0), P(d - .3, 0)]).buffer(.25)]; slut(h)
helle(0, 57.6, 60.6, 4.45, 3.75, 1); helle(1, 60.0, 63.2, -2.75, -3.3, -1); helle(2, 160.6, 163.8, 4.45, 3.8, 1); helle(3, 167.6, 171.2, -2.65, -3.3, -1)
h = ny(N + 'vejstriberne')
[cykel(s, o, v) for s, o, v in ((48.6, 5.15, 1), (70.6, -4.1, -1), (153.4, 5.15, 1), (176.0, -4.1, -1), (238.6, 5.5, 1))]
fl([vp(236.9, .1), vp(237.35, .1), vp(237.35, 4.3), vp(236.9, 4.3)], MAL)
[fl([vp(2.6, o), vp(2.6, o + .55), vp(1.8, o + .28)], MAL) for o in (-3.9, -2.9, -1.9, -.9)]
h.parts = [Point(vp(69.0, -4.0)).buffer(.03)]; slut(h)
L2 = lambda a, c, o: (2, baand(a, c, o), 0); L1_ = lambda a, c, o: (1, baand(a, c, o), 0); L3_ = lambda a, oa, c, oc: (1, [vp(a, oa), vp(c, oc)], 0)
LIN = [L1_(47.0, 59.5, 4.62), L1_(46.0, 71.5, -3.55), L1_(152.4, 166.5, 4.62), L1_(163.5, 177.4, -3.55), L2(141.5, 157.5, -2.95), L1_(209.5, 217.7, -3.25), L2(218, 225.5, -3.3), L1_(225.8, 236.0, -3.55), L2(236.3, 244.0, -4.0), L3_(213.4, .55, 217.2, .55), L3_(213.4, .95, 217.2, .95), L3_(232.6, .0, 237.0, .0), L3_(233.4, .4, 236.8, .4)]

def kv_(s): X = ((0, -4.9), (5, -4.6), (200, -4.6), (208, -4.3), (224, -4.4), (233, -4.8), (239, -5.4), (243.5, -6.5)); i = min(max(0, sum(s >= x for x, _ in X) - 1), len(X) - 2); (a, p), (b_, q) = X[i], X[i + 1]; return p + (q - p) * min(1, (s - a) / (b_ - a))
def ko_(s): X = ((0, 6.0), (6, 5.7), (205, 5.7), (217, 6.3), (232, 6.5), (238, 6.9), (243.5, 7.8)); i = min(max(0, sum(s >= x for x, _ in X) - 1), len(X) - 2); (a, p), (b_, q) = X[i], X[i + 1]; return p + (q - p) * min(1, (s - a) / (b_ - a))
def vk(k, a, c, d, st=5): S = sorted(set(led(a, c) + [a + st * i for i in range(1, int((c - a) / st)) if all(abs(a + st * i - v) > 1.5 for v in VS)])); return [vp(s, k(s) + d) for s in S]
def fl2(a, c, o0, o1): return Polygon(baand(a, c, o0) + baand(a, c, o1)[::-1]).buffer(0)
A0, A1 = 6.0, 243.0
NYTRAE = [(*vp(s, -5.5), .52 + .05 * ((i * 7) % 4) - (.16 if s in NYP else 0)) for i, s in enumerate(TV)] + [(*vp(s, 6.55), .52 + .05 * ((i * 5) % 4) - (.16 if s in NYO else 0) + (.2 if s > 200 else 0)) for i, s in enumerate(TO)] + [(*vp(29.5, -17.0), .95), (*vp(24.0, -19.5), .8), (*vp(36.0, 27.5), .5), (*vp(226.0, -12.5), .6)]
ART = []
TREES = {i: 0 for i in (2321032856, 2321032865, 2321032887, 2321032907, 2321032944, 2321032962, 2321033021, 2321032875, 2321032885, 2321032899, 2321032920, 2321032946, 2321032977, 2321033051, 2321033103, 2321033137, 2321033151, 2321033176, 2321033212, 2321033226, 2321033227, 2321033271, 2321033278, 2321033320, 2321033342, 2321033363, 2321033377, 2321033394, 2321033401)}      # the large mapped trees: the verges have small, newer ones
SKILTE = []; NYSKILT = [(*vp(10.8, -6.2), 0, 'Rosendahlsgade')]
def _l(k, s, o, v=1): a, b_ = vp(s, o), vp(s + 1, o); return (*a, math.atan2(b_[0] - a[0], b_[1] - a[1]) + (0 if v else math.pi), 8911 + 977 * k)
def _t(k, s, o, v=1): a, b_ = vp(s, o), vp(s, o + (1 if v else -1)); return (*a, math.atan2(b_[0] - a[0], b_[1] - a[1]), 8911 + 977 * k)
CARS = [_l(660 + i, s, -3.62, 0) for i, s in enumerate((25.2, 30.4, 85.0, 104.8, 123.6, 133.6, 203.6))] + [_l(670 + i, s, 4.78, 1) for i, s in enumerate((31.0, 186.2, 192.0, 208.0))] + [_t(675 + i, s, o, v) for i, (s, o, v) in enumerate(((49.0, -16.2, 0), (65.0, 13.0, 1), (94.5, -15.5, 1), (104.9, 20.0, 0), (144.9, 13.0, 1), (176.9, -12.6, 1), (182.4, -14.8, 0), (161.9, 17.0, 0), (186.4, 12.3, 1), (191.5, 12.3, 0), (220.5, -9.9, 0), (223.4, 15.5, 0)))]
KLASSE = {i: 18 for i in (30220537, 1200815580, 1200815582, 1200815579, 1200815581)}
GV = ((7.4, 34.8), (38.4, 42.0), (52.0, 69.6), (76.4, 89.8), (94.2, 98.0), (99.2, 112.4), (117.6, 141.0), (146.4, 157.5), (163.6, 174.6), (179.8, 196.5), (198.5, 203.8)); GO_ = ((8.0, 25.5), (27.0, 34.8), (39.0, 48.8), (50.7, 59.4), (71.0, 84.4), (87.3, 103.2), (106.4, 127.6), (132.4, 142.2), (150.7, 160.8), (164.8, 180.0), (181.0, 184.0), (188.4, 189.6), (193.4, 219.8))
def mellem(I, a, c): X = [a] + [v for p in I for v in p] + [c]; return [(X[i], X[i + 1]) for i in range(0, len(X), 2) if X[i + 1] - X[i] > .3]
KRY = [(7, [vp((a + c) / 2, -4.4), vp((a + c) / 2, -6.6)], c - a) for a, c in mellem(GV, 12, 203.8)] + [(7, [vp((a + c) / 2, 5.6), vp((a + c) / 2, 7.6)], c - a) for a, c in mellem(GO_, 12, 219.8)]
STRIBER = [(9, baand(1.0, 206.0, .55), 10.3), (9, [vp(204.5, .65), vp(217, 1.0), vp(232, .9), vp(243.5, .7)], 10.9), (9, [vp(231.0, 5.5), vp(238, 5.8), vp(244, 6.3)], 2.2),
           (7, baand(6.0, 205.0, -7.65), 2.5), (7, vk(kv_, 203.5, 243.0, -.95), 1.9), (7, baand(8.0, 212.0, 8.6), 2.4), (7, vk(ko_, 211.0, 243.0, 1.75), 2.6)] + KRY + [(3, baand(6.0, 203.5, -4.66), .16), (3, vk(kv_, 203.5, 243.0, -.06), .16), (3, baand(7.0, 205.0, 5.76), .16), (3, vk(ko_, 205.0, 243.0, .06), .16), (3, [vp(231.5, 4.55), vp(244.0, 4.7)], .2),
           (6, [vp(3.2, -6.9), vp(7.2, -6.6)], 1.9), (6, [vp(3.6, 8.9), vp(7.6, 8.4)], 1.9)] + LIN
OSM = (504239660, 614427236, 614429120, 614431093, 614431374, 614431353, 614431649, 614427012, 614428329, 614429211, 614430183, 614431230, 614427019, 614428017, 614428820, 614428954, 614429147, 614429280, 614430008, 614430024, 614427748, 614428751, 614429327, 614429818, 614430062, 614430239, 614431514, 614431604, 614427141, 614431590, 614431447)
_G = lambda i: Polygon(G._way(i)).buffer(.1)
CLEAR = [_G(i) for i in OSM]
PAVED = []
LAWNS = [fl2(7.0, 224.0, -9.9, 10.6), fl2(10, 51, -10, -14), fl2(75.5, 101.0, -9.0, -24.0), fl2(108.5, 165.0, -9.0, -26.0), fl2(163.5, 175.0, -9.0, -17.0), fl2(184, 210, -9.0, -24.0), fl2(26, 220, 10.0, 24.0), fl2(226.0, 243.0, 9.3, 15.5)]
EGNE = unary_union([fl2(4, 243, -13, 14), fl2(40, 52, -24, -5), fl2(68, 80, -24, -5), fl2(88, 99, -22, -5), fl2(108, 118, -27, -5), fl2(140, 147, -24, -5), fl2(172, 186, -26, -5), fl2(217, 224, -18, -4), fl2(218, 228, 5, 26), fl2(60, 72, 5, 24), fl2(100, 107, 5, 28), fl2(128, 134, 5, 28), fl2(141, 166, 5, 26), fl2(183, 195, 5, 24)] + [_G(i) for i in OSM])
FORTOV = ((7.5, 9.5), (-6.6, -8.6))
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
fri(HOUSES, vp, 9.0, 202.0, FORTOV, led, .5)
from shapely.affinity import translate
from shapely.geometry import box
VEJS = [h for h in HOUSES if any(k in h.name for k in ('gadelampen', 'støtte', 'skilt ved', 'snævrer ind', 'vejstriberne'))]; HAVE = [h for h in HOUSES if h not in VEJS]      # things on the verge are moved towards the road, everything else into the gardens
ryk_ind(HAVE, 7.4, 9.5, ((9, 200),), 1); ryk_ind(HAVE, -8.6, -6.7, ((9, 200),), -1); ryk_ind(VEJS, 7.6, 9.5, ((9, 200),), -1); ryk_ind(VEJS, -8.6, -6.6, ((9, 200),), 1)
_i = [h for h in HOUSES if 'indsnævring' in h.name]; ryk_ind(_i, -2.3, -.3, ((58, 66), (165, 174)), -1); ryk_ind(_i, .3, 3.4, ((55, 63), (158, 166)), 1)
_i = [h for h in HOUSES if h.name.startswith(N + '27')]; ryk_ind([h for h in _i if 'busk' not in h.name], -5.95, -4.4, ((203, 236),), -1)
for h in _i:
    if 'busk' in h.name: h.parts = [Point(vp(216 + 1.5 * (len(h.name) % 2), -7.2)).buffer(.1)]
