# Hoestsgade from Slotsgade to H.P. Jensens Gade, house by house: nos. 3, 5, 7 on the south side, 2-4 (flats), 6, Helgolandsgade 2 and 14 on the north side, car parks, park and hedges.
# Seen on Street View September 2025 from three places in the west half and from Engboulevarden. Guessed: backs, gardens, most side windows, the middle of the flats' front, the shed and garden at no. 3.
# vp(s, o) = metres from Slotsgade along the OSM line, o > 0 = NORTH (even numbers); kerbs at o 4.4 and -3.0, the centre line lies .7 m north (moved in by_osm.json).
import ingemann, sys
globals().update({k: v for k, v in vars(ingemann).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); k0 = len(S3); random.seed(140); N = 'Høstsgade '
V = [(-62.6, 534.5), (-185.6, 588.8)]; L_ = math.dist(*V); U_ = ((V[1][0] - V[0][0]) / L_, (V[1][1] - V[0][1]) / L_); VS = []; S_ = [0, L_]
def vp(s, o): return (V[0][0] + U_[0] * s + U_[1] * o, V[0][1] + U_[1] * s - U_[0] * o)
pt = vp
def led(s0, s1): return [s0, s1]
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kv kl _P M skab'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx busk plader silh'); _om(sys.modules['tvaer'], 'hm'); _om(E3, 'ccw staak sten'); _om(sys.modules['tesdorpf'], 'liste brev'); _om(nbouley, 'sok trin'); _om(moelle, 'plan_'); _om(sys.modules['ryesgade'], 'rende')
_om(thorsen, 'vg kae bag side bue_ tag fri'); _om(thorsen2, 'frontgavl tand ind hh hv_ kant_ pil_ kasse hegn flade sten_klods'); _om(brorson, 'stenmur'); _om(ingemann, 'S E')
TH = math.atan2(U_[0], U_[1])
def bil(k, s, o, a=0): return (*vp(s, o), TH + math.pi * a, 8611 + 977 * k)
def lam(i, s, o): a, c = vp(s, 0), vp(s, o); staak(i, c, ((a[0] - c[0]) / abs(o), (a[1] - c[1]) / abs(o)), 5.0, .5)
PNK, PND, HVT, SOK = (.56, .165, .165), (.38, .10, .10), (.68, .68, .66), (.055, .057, .064); GRB, GRL = (.205, .225, .265), (.50, .51, .52); BRG, HRB = (.12, .088, .062), B(.44, .235, .15); ETR = (.13, .125, .115); SRF = (.030, .031, .034)
def halv(h, f, L, D, e, kz, rz, run, roof, wall, ov=.25):                                               # steep roof along the depth with a half hip at both ends; the gables go up to kz
    k = (rz - e) / (L / 2); kx = (kz - e) / k; P = lambda x, z, d: f.p(x, z, -d); m = L / 2
    for s_ in (0, 1):
        X = (lambda x: L - x) if s_ else (lambda x: x)
        h.slope([P(X(-ov), e - k * ov, -ov), P(X(-ov), e - k * ov, D + ov), P(X(kx), kz, D + ov), P(X(kx), kz, -ov)], roof); h.slope([P(X(kx), kz, -ov), P(X(kx), kz, D + ov), P(X(m), rz, D - run), P(X(m), rz, run)], roof)
    for d, r_ in ((-ov, run), (D + ov, D - run)): h.slope([P(kx, kz, d), P(L - kx, kz, d), P(m, rz, r_), P(m, rz, r_)], roof)
    for y in (f, h.face(P(L, 0, D)[:2], P(0, 0, D)[:2])): y.poly([(0, e), (L, e), (L - kx, kz), (kx, kz)], wall); y.box(kx - .1, L - kx + .1, kz - .14, kz + .02, (.26, .27, .28), ov + .06, 0)
def profil(h, f, L, P, roof, wall, ov=.1):                                                              # roof with the same section all along the front: P = (depth, height) from the front eave to the back one
    for (d0, z0), (d1, z1) in zip(P, P[1:]): h.slope([f.p(-ov, z0, -d0), f.p(L + ov, z0, -d0), f.p(L + ov, z1, -d1), f.p(-ov, z1, -d1)], roof)
    for x in (0, L): R = [f.p(x, z, -d) for d, z in P]; [(h.quad([R[0], R[i], R[i + 1], R[i + 1]], wall), h.quad([R[0], R[i + 1], R[i], R[i]], wall)) for i in range(1, len(R) - 1)]
def led_(h, f, x, z, w, hh, back, c, roof, nx=2, nz=3, o=-.15): gkv(h, f, x, z, w, hh, .22, back, c, roof, w - .28, z + .14, z + hh - .08, nx, nz, o, HVID, c, .1)

# ================= south side
# ---- no. 7: red-brown brick, steep red tiled roof with a half hip towards the street, small-paned white windows
h, q, L, F = S('7', 69.7, 79.0, 6.8, 9.6, 4.5, RBD); f, r, b, l = F; halv(h, f, L, 9.6, 4.5, 7.8, 11.6, 2.0, RTD, RBD); [y.rect(0, y.L, 0, .85, tuple(v * .85 for v in RBD[:3]) + tuple(RBD[3:]), .02) for y in F]
[vg(f, x, 2.05, 3.85, 1.85, 3, 3, HVID, RBM) for x in (2.2, 6.9)]; [vg(f, x, 5.65, 6.95, 1.3, 2, 3, HVID, RBM) for x in (3.15, 6.0)]; kae(f, ((2.2, 1.2), (6.7, 1.3)), .15, .68); [rende(y, 4.5, (.15,)) for y in (r, l)]
[vg(y, x, 2.05, 3.5, 1.3, 2, 3, HVID, RBM) for y in (r, l) for x in (2.6, 6.8)]; bag(b, 2); f.label(.75, 2.4, .3, .28, .05, '7', '#22201e', ''); doer(l, 4.7, 1.0, 3.0, .95, HVID, .05, True); trin(h, l, 4.7, 1.3, 1.0, SB2, 5); skorst(h, f, 4.65, 6.6, 10.6, 12.6, RBM, .7); slut(h)
h, q, L, F = S('7, bagbygningen', 73.0, 80.5, 16.4, 4.6, 2.8, RBD); fladt(h, F, 2.8, HVK, FELT); vg(F[2], 3.5, 1.0, 2.2, 1.6, 2, 2); slut(h)
# ---- no. 5: red brick with a half hip towards the street, white door and a square bay under a zinc roof
h, q, L, F = S('5', 55.2, 63.4, 7.6, 9.2, 4.3, RB); f, r, b, l = F; halv(h, f, L, 9.2, 4.3, 7.0, 9.7, 1.9, RTD, RB); [vg(f, x, 5.15, 6.45, 1.25, 2, 2, HVID, RBM) for x in (2.45, 4.95)]; [rende(y, 4.3, (.2, 8.9)) for y in (r, l)]
doer(f, 1.75, 1.5, 3.55, .95, HVID, .05, True); f.box(1.05, 2.5, 3.62, 3.74, RBM, .12, 0); f.box(1.0, 2.5, 0, 1.5, (.34, .33, .31), 1.0, 0); trin(h, f, 1.75, 1.3, 1.3, (.34, .33, .31), 5); [f.box(x, x + .04, 1.5, 2.45, ZN, 1.0, .96) for x in (1.02, 2.44)]
vg(r, 5.9, 2.15, 3.45, 1.5, 3, 2, HVID, RBM); kae(r, ((6.4, 1.5),), .25, .85); r.box(.6, 4.6, 2.55, 2.62, (.40, .34, .30), .06, 0); [vg(l, x, 2.15, 3.45, 1.3, 2, 2, HVID, RBM) for x in (2.6, 6.6)]; bag(b, 2); skorst(h, f, 4.1, 6.2, 8.6, 10.6, RBM, .6); slut(h)
h, q, L, F = S('5, karnappen', 59.1, 62.6, 7.0, .65, 4.0, RB); fladt(h, F, 4.02, (.30, .31, .32), (.30, .31, .32)); f = F[0]; f.rect(.15, L - .15, 2.15, 3.85, HVID, .03); [f.rect(.25 + i * .785, .25 + i * .785 + .68, a, c, G_, .06) for G_ in ((.025, .033, .042),) for i in range(4) for a, c in ((2.25, 3.2), (3.3, 3.75))]; [y.rect(.06, y.L - .06, 2.2, 3.8, HVID, .02) for y in (F[1], F[3])]; f.box(.05, L - .05, 2.03, 2.15, RBM, .09, 0); kae(f, ((1.75, .9),), .2, .9); slut(h)
h, q, L, F = S('5, bagbygningen', 58.8, 62.9, 16.8, 4.1, 3.9, RB); fladt(h, F, 3.95, RBM, FELT); vg(F[1], 2.0, 2.0, 3.1, 1.0, 2, 2); slut(h)
# ---- no. 3: two storeys of red brick under a low dark hipped roof, a front part towards the street
h, q, L, F = S('3', 43.4, 52.9, 7.5, 12.2, 7.35, RB); f, r, b, l = F; valm(h, q, 0, L, 0, 12.2, 7.35, .95, SRF, .5); [y.box(-.5, y.L + .5, 7.2, 7.36, (.40, .36, .32), .5, 0) for y in F]
[vg(f, 2.0, z, z + 1.35, 1.3, 2, 2, HVID, RBM) for z in (2.7, 5.55)]; [vg(l, x, 5.55, 6.9, w, n, 2, HVID, RBM) for x, w, n in ((4.9, 1.1, 2), (8.8, 1.8, 3))]; vg(l, 8.8, 2.7, 4.05, 1.8, 3, 2, HVID, RBM); [vg(r, x, 5.55, 6.9, 1.2, 2, 2, HVID, RBM) for x in (6.5, 9.6)]; [r.box(x, x + .1, .2, 7.2, (.40, .41, .42), .12, 0) for x in (.9,)]; bag(b, 2); slut(h)
h, q, L, F = S('3, forparten', 47.4, 52.9, 6.2, 1.6, 7.35, RB); f, r, b, l = F; h.lid([(*q(x, d),) for x, d in ((-.5, -.5), (L + .5, -.5), (L + .5, 1.6), (-.5, 1.6))], 7.38, SRF, True); [y.box(-.5 * (y is f), y.L + .5 * (y is f), 7.2, 7.36, (.40, .36, .32), .5, 0) for y in (f, r, l)]; h.lid([(*q(x, d),) for x, d in ((-.5, -.5), (L + .5, -.5), (L + .5, 0), (-.5, 0))], 7.37, (.40, .36, .32), True)
[vg(f, 2.0, z, z + 1.35, 2.1, 3, 2, HVID, RBM) for z in (2.7, 5.55)]; f.box(4.9, 5.0, .2, 7.2, (.40, .41, .42), .12, 0); slut(h)
doerh = ny(N + '3, trappen ved døren'); O4.bar(doerh, vp(53.6, -7.6), vp(53.6, -9.4), 1.2, 1.0, (.34, .33, .31), (.38, .37, .35)); doerh.parts = [LineString([vp(53.6, -7.6), vp(53.6, -9.4)]).buffer(.5)]; slut(doerh)
SRB, OLI = (.050, .030, .024), (.120, .125, .050)
h, q, L, F = S('3, det mørke skur', 34.0, 42.6, 5.6, 6.0, 2.6, SRB); [y.box(i * .2, i * .2 + .05, 0, 2.6, tuple(v * 1.5 for v in SRB), .03, 0) for y in F for i in range(1, int(y.L / .2))]; h.slope([q(-.2, -.3) + (3.0,), q(L + .2, -.3) + (3.0,), q(L + .2, 6.2) + (2.5,), q(-.2, 6.2) + (2.5,)], FELT); [y.poly(P_, SRB) for y, P_ in ((F[1], [(0, 2.5), (6.0, 2.5), (0, 3.0)]), (F[3], [(0, 2.5), (6.0, 2.5), (6.0, 3.0)]))]; F[0].rect(0, L, 2.6, 3.0, SRB); slut(h)

# ================= north side
# ---- nos. 2-4: flats of red brick, three storeys and a steep tiled attic storey with white dormers
h, q, L, F = E('2-4', 42.0, 23.2, 6.4, 9.2, 8.3, RB); f, r, b, l = F; profil(h, f, L, ((-.18, 8.2), (.55, 10.7), (4.6, 15.2), (8.65, 10.7), (9.38, 8.2)), RTD, RB); [y.box(-.05, y.L + .05, 8.1, 8.24, (.27, .28, .29), .25, 0) for y in (f, b)]
for z in (1.6, 4.1, 6.6): [vg(f, x, z, z + 1.35, 1.35, 2, 2, HVID, RBM) for x in (1.4, 7.5, 11.3, 17.4)]; [vg(b, x, z, z + 1.35, 1.3, 2, 2, HVID, RBM) for x in (1.8, 5.2, 9.4, 13.6, 17.0)]
for x in (4.45, 14.35): [vg(f, x, z, z + .9, .8, 1, 2, HVID, RBM) for z in (3.4, 5.9)]; doer(f, x, .3, 2.45, 1.0, (.16, .055, .035), .05, True); f.box(x - .8, x + .8, 2.6, 2.72, (.24, .085, .05), .8, 0); f.box(x - .75, x + .75, 0, .3, (.34, .33, .31), .9, 0)
[led_(h, f, x, 8.75, 1.35, 1.55, 1.6, HVT, RTD) for x in (1.9, 7.3, 11.5, 16.9)]; [led_(h, b, x, 8.75, 1.35, 1.55, 1.6, HVT, RTD) for x in (3, 9.4, 15.8)]; [f.box(x, x + .1, .2, 8.1, (.34, .35, .36), .13, 0) for x in (.25, 9.35, 18.45)]; [skorst(h, f, x, 4.6, 14.4, 16.3, RBM, .8) for x in (4.5, 14.3)]; f.label(5.6, 2.1, .3, .3, .05, '4', '#22201e', ''); f.label(15.5, 2.1, .3, .3, .05, '2', '#22201e', ''); slut(h)
# ---- no. 6: light red brick, steep tiled sides with two white dormers, a hipped top with a chimney
h, q, L, F = E('6', 56.4, 45.6, 7.5, 10.0, 5.05, HRB); f, r, b, l = F; mansard(h, q, 0, L, 0, 10.0, 5.05, .75, 2.6, 3.0, RT); [y.box(-.05, y.L + .05, 4.85, 5.06, (.30, .17, .11), .2, 0) for y in F]; f.rect(0, L, .0, .7, (.20, .12, .09), .02)
[vg(f, x, 2.1, 4.1, 1.5, 2, 5, HVID, RBM) for x in (4.1, 7.5)]; [led_(h, f, x, 5.35, 1.7, 1.75, 1.2, HVT, RT, 3, 4, -.05) for x in (4.1, 7.5)]; [led_(h, b, x, 5.35, 1.7, 1.75, 1.2, HVT, RT, 3, 4, -.05) for x in (3, 7.8)]; f.box(L - .25, L - .15, .2, 4.8, (.42, .30, .24), .13, 0)
side(r, (3, 7), (2.1,)); bag(b); skorst(h, f, 5.2, 5.0, 9.8, 11.5, RBM, .75); f.label(5.8, 2.9, .3, .3, .05, '6', '#22201e', ''); slut(h)
# ---- Helgolandsgade 2 on the corner: grey-blue plastered gable with white trim, two-storey glazed bay on the street side
h, q, L, F = E('Helgolandsgade 2', 63.0, 56.0, 7.4, 8.3, 4.0, GRB); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.3, 4.0, 4.5, BRG, 's', GRB, .3, HVT); f.rect(0, L, 0, 4.0, GRL, .02); [y.box(-.06, y.L + .06, 3.72, 4.0, HVT, .14, 0) for y in (f, b)]; l.box(l.L - .9, l.L + .15, 3.72, 4.0, HVT, .2, 0); l.box(-.15, .6, 3.72, 4.0, HVT, .2, 0)
doer(l, 4.6, .8, 3.0, .95, HVID, .06); [l.poly([(4.3, z + .35), (4.3, z + .2), (4.9, z - .2), (4.9, z - .05)], (.10, .11, .12), .085) for z in (2.45, 1.95)]; [vg(l, x, 4.55, 5.95, .62, 1, 1, HVID, HVT) for x in (3.15, 5.15)]; vg(l, 3.1, 2.5, 3.1, .6, 1, 1, HVID, HVT); l.poly([(4.15 + .28 * math.cos(math.pi * i / 6), 7.15 + .28 * math.sin(math.pi * i / 6)) for i in range(12)], HVT, .05); l.poly([(4.15 + .2 * math.cos(math.pi * i / 6), 7.15 + .2 * math.sin(math.pi * i / 6)) for i in range(12)], (.05, .07, .10), .07)
trin(h, l, 4.6, 1.5, .8, (.22, .20, .18), 4); l.box(3.15, 3.4, 1.25, 1.75, (.42, .43, .45), .2, 0); l.label(3.45, 2.15, .18, .5, .05, '2', '#2a2c30', ''); f.window(1.05, 1.1, 2.95, .55, 1, 1, HVID, .08, .05); skorst(h, f, 2.4, 4.15, 7.7, 9.9, RBM, .65); side(b, (2.2, 5.0), (1.4,)); slut(h)
h, q, L, F = E('Helgolandsgade 2, glaskarnappen', 60.7, 56.5, 6.1, 1.5, 6.0, HVT); f, r, b, l = F; G_ = (.06, .10, .17)
for y in (f, l, r):
    n = 4 if y is f else 1
    for i in range(n): a = .12 + i * (y.L - .24) / n; c = a + (y.L - .24) / n - .1; [y.rect(a, c, u, v, G_, .03) for u, v in ((.95, 1.9), (2.0, 2.9), (4.0, 4.75), (4.85, 5.8))]
h.slope([q(-.15, -.25) + (6.0,), q(L / 2, -.25) + (6.5,), q(L / 2, 3.2) + (6.5,), q(-.15, 3.2) + (6.0,)], SRF); h.slope([q(L + .15, -.25) + (6.0,), q(L / 2, -.25) + (6.5,), q(L / 2, 3.2) + (6.5,), q(L + .15, 3.2) + (6.0,)], SRF); f.poly([(0, 6.0), (L, 6.0), (L / 2, 6.45)], HVT, .02); [f.poly(P_, HVT, .27) for P_ in ([(-.15, 5.84), (L / 2, 6.34), (L / 2, 6.52), (-.15, 6.02)], [(L / 2, 6.34), (L + .15, 5.84), (L + .15, 6.02), (L / 2, 6.52)])]; [h.quad(R, GRL) for R in ([l.p(0, 6, 0), l.p(l.L, 6, 0), q(0, 3.2) + (6.0,), q(0, 3.2) + (6.0,)],)]; slut(h)
h, q, L, F = E('Helgolandsgade 2, udbygningen', 62.9, 57.2, 15.7, 2.3, 3.7, GRB); fladt(h, F, 3.72, HVT, FELT); F[3].window(1.2, .2, .9, .8, 2, 1, HVID, .06, .05); slut(h)
# ---- no. 14: salmon-pink plastered house with white surrounds and quoins, a gable in the front and a canted bay on the corner
h, q, L, F = E('14', 106.4, 88.9, 5.6, 9.2, 4.1, PNK); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.2, 4.1, 4.5, ETR, 's', PNK, .28, HVT); frontgavl(h, f, 4.9, 11.3, 6.3, 1.9, PNK, ETR, 4.6, .12, .2, HVT); f.box(4.75, 5.35, 6.0, 6.3, HVT, .3, 0); f.box(10.85, 11.45, 6.0, 6.3, HVT, .3, 0)
for y in F: y.rect(0, y.L, 0, 1.25, SOK, .03); 
f.rect(4.9, 11.3, 0, 1.25, SOK, .15); [f.box(a, c, 3.78, 4.1, HVT, .2, 0) for a, c in ((0, 4.7), (11.5, L))]
for i in range(9): [f.rect(a, c, 1.35 + i * .55, 1.62 + i * .55, PND, .135) for a, c in ((10.95, 11.25),)]
def hvind(y, x, z0, z1, w, n, o): y.rect(x - w / 2 - .22, x + w / 2 + .22, z0 - .1, z1 + .28, HVT, o + .03); y.box(x - w / 2 - .3, x + w / 2 + .3, z1 + .28, z1 + .42, HVT, o + .14, 0); y.box(x - w / 2 - .26, x + w / 2 + .26, z0 - .24, z0 - .1, HVT, o + .12, 0); y.window(x, z0, z1, w, n, 1, HVID, .09, o + .05); y.rect(x - w / 2, x + w / 2, z0 + (z1 - z0) * .66, z0 + (z1 - z0) * .66 + .07, HVID, o + .09)
hvind(f, 3.3, 1.85, 3.65, 1.7, 2, 0); hvind(f, 13.2, 1.85, 3.65, 1.7, 2, 0); [hvind(f, x, 1.85, 3.65, 1.7, 2, .12) for x in (6.65, 9.5)]; hvind(f, 6.65, 4.65, 6.1, 1.6, 2, .12); [hvind(f, x, 4.65, 6.1, .62, 1, .12) for x in (9.05, 9.95)]
[f.window(x, .62, 1.08, .8, 1, 1, HVID, .06, o) for x, o in ((3.3, .06), (6.65, .18), (9.5, .18), (13.2, .06))]; [f.box(x, x + .1, .2, 3.8, c, .17, 0) for x, c in ((4.72, PND), (17.2, PND))]; [hvind(r, x, 1.85, 3.5, 1.1, 2, 0) for x in (3.0, 6.4)]; bag(b); skorst(h, f, 3.2, 4.7, 7.9, 9.4, RBM, .6); skorst(h, f, 11.6, 4.6, 7.9, 10.2, HVT, .8); hvind(l, 6.3, 5.0, 6.3, .9, 2, 0); f.label(7.95, 2.9, .5, .3, .2, '14', '#2a2422', ''); slut(h)
h = ny(N + '14, hjørnekarnappen'); O4.karnap(h, f, ((.02, 0), (-.95, .75), (-.2, 1.25), (1.0, .55), (1.45, 0)), 3.95, PNK, (.33, .34, .35), ((1.75, 3.45),), .7, 1, HVT, HVID, .75); BY = [f.p(a, 0, o)[:2] for a, o in ((.02, 0), (-.95, .75), (-.2, 1.25), (1.0, .55), (1.45, 0))]; [h.face(BY[i], BY[i + 1]).rect(0, h.face(BY[i], BY[i + 1]).L, 0, 1.25, SOK, .03) for i in range(4)]; slut(h)
h, q, L, F = E('14, indgangen', 108.9, 106.45, 8.2, 5.4, 3.3, PNK); fladt(h, F, 3.35, HVT, FELT); doer(F[0], 1.25, 1.0, 3.0, .9, HVID, .05, True); F[0].box(.7, 1.9, 0, 1.0, (.40, .13, .13), 1.0, 0); trin(h, F[0], 1.3, 1.0, 1.0, (.40, .13, .13), 5); slut(h)

# ================= gardens, fences and hedges
RB_ = random.Random(77); HG3 = (.060, .085, .028)
def stkt(n, P): O4.fence(N + n, [vp(*p) for p in P], .95, HVT, .17, .09, 2.2)
stkt('7, hvidt stakit', [(69.4, -5.1), (78.4, -5.1)]); stkt('7, hvidt stakit i haven', [(81.8, -5.1), (92.2, -5.1)]); stkt('7, hvidt stakit ved indkørslen', [(81.8, -5.1), (80.8, -12.0)]); brev('7, postkasse', 69.0, -5.5); liste('7, mørk port', [(63.9, -12.6), (69.5, -12.6)], 1.55, (.055, .048, .045))
[busk('7, havebusk %d' % i, vp(s, o), w, z, c, 18550 + i) for i, (s, o, w, z, c) in enumerate(((88.6, -7.6, 3.4, 2.3, HG2), (91.0, -8.6, 2.6, 2.0, HG1), (84.0, -6.2, 1.2, .8, (.12, .15, .04)), (86.5, -12.5, 3.0, 2.4, HG3), (82.3, -14.5, 2.6, 2.2, HG2)))]
pl('5, mørk jord foran huset', [(56.4, -7.55), (63.4, -7.55), (63.4, -5.1), (56.4, -5.1)], (.050, .042, .038), .06); kant_('5, kantsten', 56.4, 63.4, -5.05, .16, (.24, .235, .225), .12)
for i, s in enumerate((57.9, 60.2, 62.4)): h = ny(N + '5, lille stamme %d' % i); O4.ror(h, vp(s, -5.95), .05, 0, 1.0, (.17, .12, .08), 7); h.parts = [Point(vp(s, -5.95)).buffer(.1)]; slut(h); busk('5, lille kuglekrone %d' % i, vp(s, -5.95), 1.15, 1.75, HG1, 18556 + i)
h = ny(N + '5, lav træpæl'); O4.ror(h, vp(63.6, -5.0), .12, 0, .75, (.30, .26, .21), 8); h.parts = [Point(vp(63.6, -5.0)).buffer(.12)]; slut(h)
liste('3, plankeværk mod nr. 5', [(53.7, -5.3), (54.9, -5.3)], 1.3, (.16, .12, .08)); brev('3, postkasse', 54.3, -5.15); O4.fence(N + '3, sort jernhegn', [vp(43.0, -5.2), vp(53.2, -5.2)], .95, (.028, .029, .031), .14, .02, 2.2); kant_('3, lav sokkel under hegnet', 43.0, 53.2, -5.2, .18, (.33, .32, .30), .2); [busk('3, staude %d' % i, vp(44.0 + 1.5 * i, -6.2), .9, .6 + .2 * (i % 2), (HG2, (.15, .15, .05))[i % 2], 18560 + i) for i in range(3)]
plk('1, grønligt plankeværk', [(13.6, -5.1), (33.9, -5.1)], 1.9, OLI, .2); plk('1, mørkt plankeværk', [(8.6, -5.1), (13.0, -5.1)], 1.85, (.060, .066, .058), .2); pil_('1, muret pille', 13.3, -5.1, .6, 1.5, (.42, .40, .37), (.36, .345, .32))
kant_('2-4, kantsten', 23.2, 41.8, 5.05, .12); [busk('2-4, forhavebusk %d' % i, vp(s, o), w, z, c, 18565 + i) for i, (s, o, w, z, c) in enumerate(((40.6, 5.8, 1.5, 1.9, HG2), (39.0, 5.7, 1.5, 1.6, (.10, .12, .035)), (35.6, 5.7, 1.5, 1.7, HG1), (33.8, 5.8, 1.4, 1.3, HG2), (31.5, 5.7, 1.5, 1.5, (.12, .13, .04)), (29.3, 5.8, 1.4, 1.2, HG2), (26.0, 5.7, 1.4, 1.3, HG1)))]
mu('6, hvid havemur', [(43.0, 5.15), (52.0, 5.15)], .62, HVT, None, .16); stkt('6, hvidt stakit', [(52.2, 5.15), (56.0, 5.15)]); [pil_('6, grå stolpe %d' % i, s, 5.15, .32, .95, (.34, .35, .36), (.34, .35, .36)) for i, s in enumerate((43.0, 52.1))]; [busk('6, forhavebusk %d' % i, vp(s, 6.35), w, z, c, 18573 + i) for i, (s, w, z, c) in enumerate(((54.3, 1.9, 1.5, HG2), (50.5, 1.4, 1.0, (.16, .15, .05)), (47.0, 1.3, .9, (.13, .14, .05))))]
LAV = ((.14, .15, .075), (.16, .165, .05), (.11, .13, .05)); [busk('Helgolandsgade 2, bed %d' % i, vp(s, o), w, z, LAV[i % 3], 18577 + i) for i, (s, o, w, z) in enumerate(((55.9, 5.6, 1.5, 1.0), (57.5, 5.4, 1.4, .9), (59.1, 5.4, 1.4, 1.0), (60.8, 5.5, 1.4, 1.2), (62.3, 5.8, 1.4, .9), (63.6, 7.3, 1.3, .8), (63.9, 8.7, 1.1, .8)))]; busk('Helgolandsgade 2, rosenbusk', vp(61.6, 6.6), 1.0, 2.1, HG2, 18585); busk('Helgolandsgade 2, rosenbusk ved døren', vp(63.8, 10.0), .9, 1.2, (.14, .13, .05), 18586)
[kasse('Helgolandsgade 2, affaldsspand %d' % i, 63.5, 12.85 + .7 * i, .6, .6, 1.05, SPAND) for i in range(2)]; liste('Helgolandsgade 2, flettet hegn', [(63.6, 18.2), (63.6, 23.2)], 1.75, (.20, .145, .095)); plk('Helgolandsgade 2, mørkt skur', [(63.9, 23.3), (63.9, 27.0)], 2.1, (.035, .038, .042), .16); O4.fence(N + 'Helgolandsgade 2, rækværk', [vp(64.0, 15.9), vp(64.0, 18.0)], .95, ZN, 1.0, .04, 1.05)
hv_('Helgolandsgade, hæk øst', 64.2, 29.6, 46.0, 1.3, 1.9, HG2, 458)
RST = (.16, .062, .036); O4.fence(N + 'rustent trådhegn', [vp(74.3, 5.9), vp(88.4, 5.9)], 1.0, RST, .55, .02, 2.2); O4.fence(N + 'rustent trådhegn ved Helgolandsgade', [vp(74.3, 5.9), vp(74.3, 16.0)], 1.0, RST, .55, .02, 2.2); BØG = ((.085, .125, .025), (.10, .135, .028), (.07, .105, .025))
[busk('bøgekrat %d' % i, vp(s, o), w, z, BØG[i % 3], 18588 + i) for i, (s, o, w, z) in enumerate([(75.9 + 2.1 * i, 7.3 + .3 * (i % 2), 2.7, 2.7 + .5 * (i % 3)) for i in range(6)] + [(75.9, 9.6 + 2.2 * i, 2.6, 2.9 + .4 * (i % 2)) for i in range(4)])]; hv_('Helgolandsgade, hæk vest', 74.6, 18.0, 46.0, 1.3, 2.0, HG1, 459)
hh('14, hækken mod Høstsgade', 109.6, 130.2, 5.95, 1.3, 2.35, HG1, 460); hk(N + '14, hækken om hjørnet', vp(130.4, 6.3), vp(131.6, 15.5), 1.3, 2.35, HG1, 461); hegn('14, grøn havelåge', 107.9, 109.1, 6.3, 1.0, (.30, .40, .33), .12, .04)
h = ny(N + '14, flagstangen'); O4.ror(h, vp(118.2, 13.5), .06, 0, 10.0, HVT, 8); y = h.face(vp(118.2, 13.5), vp(120.9, 13.1)); y2 = h.face(vp(120.9, 13.1), vp(118.2, 13.5))
for g, fl in ((y, 1), (y2, 0)): X_ = (lambda v: v) if fl else (lambda v, g=g: g.L - v); [g.poly(P_ if fl else P_[::-1], c, .01 + .005 * k) for k, (P_, c) in enumerate((([(X_(.05), 9.25), (X_(2.7), 8.55), (X_(2.7), 8.6), (X_(.05), 9.75)], (.42, .018, .022)), ([(X_(.05), 9.44), (X_(2.7), 8.56), (X_(2.7), 8.59), (X_(.05), 9.56)], HVT)))]
h.parts = [Point(vp(118.2, 13.5)).buffer(.1)]; slut(h)
# ---- south-west: hedges round the car park and the little park, granite walls round the large car park
hv_('p-pladsen, hækken ved nr. 7', 92.6, -5.4, -33.0, 1.0, 1.15, HG1, 462); hh('p-pladsen, hækken mod Høstsgade', 103.2, 121.6, -5.5, 1.1, 1.3, HG1, 463); hv_('parken, hækken mod p-pladsen', 108.4, -14.5, -30.0, .9, 1.1, HG1, 464); hv_('parken, hækken mod vest', 121.5, -6.0, -24.0, 1.0, 1.25, HG1, 465)
[sten('p-pladsen, kampesten %d' % i, vp(s, o), w, z, (.24, .225, .20), 18600 + i) for i, (s, o, w, z) in enumerate(((93.0, -5.0, 1.0, .6), (102.5, -5.5, 1.3, .95), (115.5, -15.0, 1.4, .8), (117.6, -19.0, 1.0, .6), (112.0, -20.0, 1.2, .7)))]
def skiltP(n, s, o, v, T): h = ny(N + n); p = vp(s, o); O4.ror(h, p, .035, 0, 2.7, ZN, 7); a = (U_[0] * math.cos(v) - U_[1] * math.sin(v), U_[1] * math.cos(v) + U_[0] * math.sin(v)); P_ = [(p[0] + k * .32 * a[0], p[1] + k * .32 * a[1]) for k in (-1, 1)]; [(y.rect(0, .64, 2.0, 2.65, (.075, .045, .040), .05), y.label(.32, 2.33, .5, .5, .06, 'P', '#f2f0ec', ''), y.rect(0, .64, 1.45, 1.95, (.075, .045, .040), .05), y.label(.32, 1.7, .56, .16, .06, T, '#f2f0ec', '')) for y in (h.face(*P_), h.face(*P_[::-1]))]; h.parts = [Point(p).buffer(.06)]; slut(h)
skiltP('p-skiltet ved parken', 102.6, -6.6, 0, 'PRIVAT'); skiltP('p-skiltet ved muren', 127.3, -12.3, 0, 'PRIVAT')
GRA = (.235, .195, .165)
def gmur(n, C, z=.95): h = ny(N + n); [(O4.bar(h, vp(*a), vp(*c), .42, z, GRA, (.30, .265, .235)), [y.rect(j * .31 + .155 * (i % 2) + .02, min(y.L, j * .31 + .155 * (i % 2) + .28), .03 + i * .155, .165 + i * .155, tuple(v * RB_.uniform(.78, 1.2) for v in (.25, .205, .175)), .23) for y in (h.face(vp(*a), vp(*c)), h.face(vp(*c), vp(*a))) for i in range(int(z / .155)) for j in range(int(y.L / .31))]) for a, c in zip(C, C[1:])]; h.parts = [LineString([vp(*p) for p in C]).buffer(.2)]; slut(h)
gmur('granitmuren om p-pladsen', [(127.2, -11.8), (126.9, -7.0), (128.6, -5.35), (146.0, -5.35)]); gmur('granitmuren om p-pladsen vest', [(147.0, -7.0), (160.5, -20.5)], .6)
def vejnavn(n, s, o, T, v=0): h = ny(N + n); a = (U_[0] * math.cos(v) - U_[1] * math.sin(v), U_[1] * math.cos(v) + U_[0] * math.sin(v)); p = vp(s, o); P_ = [p, (p[0] + .95 * a[0], p[1] + .95 * a[1])]; [O4.ror(h, u, .03, 0, 2.15, ZN, 7) for u in (P_[0],)]; [(y.rect(0, y.L, 1.85, 2.12, HVT, .035), y.rect(.02, y.L - .02, 1.87, 2.10, (.028, .065, .22), .045), y.label(y.L / 2, 1.985, .8, .17, .055, T, '#ffffff', '')) for y in (h.face(*P_), h.face(*P_[::-1]))]; h.parts = [Point(p).buffer(.06)]; slut(h)
h = ny(N + 'skiltet forbudt for motorkøretøjer'); p = vp(60.9, -3.75); O4.ror(h, p, .032, 0, 2.75, ZN, 7)
for a, c in ((vp(60.95, -4.07), vp(60.95, -3.43)), (vp(60.85, -3.43), vp(60.85, -4.07))): y = h.face(a, c); [y.poly([(.32 + R_ * math.cos(math.pi * i / 9), 2.4 + R_ * math.sin(math.pi * i / 9)) for i in range(18)], k_, o_) for R_, k_, o_ in ((.32, (.42, .02, .022), .0), (.245, HVT, .01))]; y.rect(.19, .45, 2.44, 2.50, (.02, .02, .022), .02); y.rect(.25, .40, 2.50, 2.56, (.02, .02, .022), .02); y.rect(.22, .42, 2.27, 2.32, (.02, .02, .022), .02); y.poly([(.13, 2.53), (.47, 2.19), (.51, 2.23), (.17, 2.57)], (.42, .02, .022), .03)
h.parts = [Point(p).buffer(.06)]; slut(h)
[lam(104 + i, s, o) for i, (s, o) in enumerate(((96.9, 5.25), (62.0, 5.1), (21.5, 5.0), (130.9, 5.0)))]

A0, A1 = 22.0, 131.0; NYTRAE = [(*vp(s, o), k) for s, o, k in ((79.0, 9.5, 1.15), (85.0, 10.5, 1.05), (77.5, 15.5, .95), (85.2, -9.6, .85), (89.5, -12.0, .7), (20.0, -8.4, .7), (125.5, -26.0, 1.7), (110.0, -12.6, .5), (76.0, -27.0, .8), (82.0, -29.0, .75), (88.0, -26.0, .8), (124.5, 12.0, .6), (113.5, 11.0, .65))]; ART = []; TREES = {}; SKILTE = []
CARS = [bil(567, 69.8, -1.9), bil(568, 105.0, 3.3, 1), bil(569, 90.7, 3.3, 1), bil(570, 85.2, 3.3, 1), bil(571, 41.0, 3.3, 1), bil(572, 35.6, 3.3, 1), bil(573, 45.6, -1.9), bil(574, 39.5, -1.9), bil(575, 33.4, -1.9), bil(576, 95.3, -8.6), bil(577, 96.2, -14.3, 1), bil(578, 95.9, -17.2), bil(579, 105.4, -10.0), bil(580, 105.4, -13.0, 1), bil(581, 66.8, 24.0, .5)]
KLASSE = {34942094: 1, 504003586: 1}
STRIBER = [(6, [vp(s, 5.35) for s in (24.0, 45.0, 64.0)], 1.7), (6, [vp(s, 5.35) for s in (74.0, 100.0, 130.0)], 1.7), (6, [vp(s, -3.95) for s in (8.0, 50.0, 92.0)], 1.7), (6, [vp(s, -3.95) for s in (102.6, 121.0)], 1.7), (6, [vp(s, -4.1) for s in (127.0, 146.0)], 1.7)] + [(1, [vp(*a), vp(*c)], 0) for a, c in (((108.6, 2.3), (114.6, 2.3)), ((108.6, 2.3), (108.6, 4.3)), ((114.6, 2.3), (114.6, 4.3)))] + [(1, [vp(93.4, -7.3 - 2.85 * i), vp(98.3, -7.3 - 2.85 * i)], 0) for i in range(8)] + [(1, [vp(103.3, -8.5 - 2.85 * i), vp(107.8, -8.5 - 2.85 * i)], 0) for i in range(6)] + [(1, [vp(129.5 + 2.6 * i, -5.9), vp(129.5 + 2.6 * i, -10.6)], 0) for i in range(7)]
OSM = (615807559, 615807379, 615807297, 615805958, 615808025, 615806995, 615804466, 615808319); CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
LAWNS = [flade(81.9, 92.0, -5.3, -16), flade(103.5, 121.0, -6.0, -8.0), flade(109.0, 121.0, -8.0, -28.0), flade(74.6, 88.5, 6.1, 20.0), flade(110.0, 130.0, 6.5, 22.0), flade(43.5, 53.0, -5.3, -7.4), flade(14.0, 33.6, -5.4, -10.5), flade(56.2, 63.9, 5.05, 7.3), flade(43.2, 56.0, 5.3, 7.4), flade(23.4, 41.8, 5.1, 6.4)]
GRS, FLI, ASF, KIE, BEL = (126, 121, 112), (134, 130, 122), (88, 87, 85), (116, 115, 112), (118, 116, 112)
PAVED = [(flade(92.6, 103.0, -4.0, -44.0), ASF), (flade(103.0, 108.0, -8.6, -30.0), ASF), (flade(121.9, 126.5, -3.5, -30.0), ASF), (flade(126.9, 146.0, -5.6, -24.0), ASF), (flade(69.5, 79.2, -4.6, -6.8), BEL), (flade(78.6, 81.6, -4.6, -16.0), BEL), (flade(63.6, 69.6, -4.6, -16.0), BEL), (flade(53.2, 55.2, -4.6, -12.0), FLI), (flade(63.0, 65.2, 7.5, 30.0), FLI), (flade(106.5, 109.3, 5.9, 9.0), FLI), (Polygon([vp(110, -17), vp(114, -14), vp(120.5, -18), vp(120, -21), vp(114, -18.5), vp(110.5, -22)]), (150, 138, 116))]
EGNE = Polygon([vp(22, 20), vp(131, 20), vp(131, -22), vp(22, -18)])
FORTOV = ((4.5, 5.9), (-3.1, -4.7))
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
fri(HOUSES, vp, A0, A1, FORTOV, led, .55)
import nbouley3
from shapely.affinity import translate
_om(nbouley3, 'ryk_ind')
ryk_ind(HOUSES, 4.65, 6.0, ((22, 64), (72, 131)), 1); ryk_ind(HOUSES, -4.8, -3.3, ((8, 92), (102, 122)), -1)
for h in HOUSES:                                                                                       # the corner bay and the sign stand in the pavement: leave room to ride past
    if 'hjørnekarnappen' in h.name: h.parts = [p.difference(Polygon([vp(100, 4), vp(112, 4), vp(112, 6.9), vp(100, 6.9)])) for p in h.parts]; h.parts = [q for p in h.parts for q in getattr(p, 'geoms', [p]) if not q.is_empty]
    if 'forbudt for motor' in h.name: h.parts = [Point(vp(60.9, -5.6)).buffer(.06)]
    if '2-4, kantsten' in h.name or '2-4, forhavebusk' in h.name or 'Helgolandsgade 2, bed' in h.name: h.parts = [translate(p, 1.4 * U_[1], -1.4 * U_[0]) for p in h.parts]
for h in HOUSES:                                                                                       # lamp at the wall of no. 14 and the post at no. 6: real width of the pavement
    if 'gadelampen 104' in h.name or '6, grå stolpe 1' in h.name: h.parts = [translate(p, 1.2 * U_[1], -1.2 * U_[0]) for p in h.parts]
for h in HOUSES:                                                                                         # the bay and its bed: free the 1 m cells of the pavement in front (outline only)
    if 'Helgolandsgade 2' in h.name: h.parts = [translate(g, U_[1] * .9, -U_[0] * .9) if (lambda c: 54 < (c.x - V[0][0]) * U_[0] + (c.y - V[0][1]) * U_[1] < 63 and (c.x - V[0][0]) * U_[1] - (c.y - V[0][1]) * U_[0] < 7.6)(g.centroid) else g for g in h.parts]
