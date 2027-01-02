# Thorsensvej from Noerre Boulevard to Vestensborg Alle, house by house: nos. 68-48 on the south-west side, nos. 41-27 on the north-east side. The corner houses are in nbouley.py and vestensborg2.py.
# Seen on Street View September 2025. Guessed: backs, gardens, side windows, most house numbers (52 and 41 are on the pictures), the fronts of nos. 58 and 31 behind trees; the digger at no. 43 and the scaffold at no. 50 are left out.
# vp(s, o) = metres from Noerre Boulevard along the centre line, o > 0 = SOUTH-WEST. x on a front runs from left to right seen from the road.
import skovboul, slotsport, moelle, tinghus, nbouley3, nbouley2, nbouley, toldbod, sys, types
globals().update({k: v for k, v in vars(nbouley3).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(181); N = 'Thorsensvej '
V = [(324.6, 428.1), (307.3, 440.1), (265.9, 470.5), (186.7, 528.8)]; S_ = [0]
for a, b_ in zip(V, V[1:]): S_.append(S_[-1] + math.dist(a, b_))
VS = S_[1:-1]; A_, B_ = V[0], V[-1]; L_ = math.dist(A_, B_); U_ = ((B_[0] - A_[0]) / L_, (B_[1] - A_[1]) / L_)
def vp(s, o): return (A_[0] + U_[0] * s - U_[1] * o, A_[1] + U_[1] * s + U_[0] * o)
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
JJ, NO = sys.modules['jesjessen'], sys.modules['noerre']; E3 = sys.modules['engboul3']
pt = vp; _om(JJ, 'pl mu stakit kv kl _P M skab'); _om(sys.modules['tvaer'], 'hm'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx busk plader silh'); _om(sys.modules['solvej'], '_bil'); _om(E3, 'ccw staak'); _om(sys.modules['tesdorpf'], 'liste brev'); _om(nbouley, 'led sok baand'); _om(moelle, 'plan_'); _om(sys.modules['ryesgade'], 'rende')
HVID = toldbod.HVID; HV5 = sys.modules['oesterbrogade5'].halvvalm; HV1 = sys.modules['gedservej'].halvvalm
RB, RBM, RBD, BRB = B(.345, .130, .072), B(.270, .098, .056), B(.300, .115, .066), B(.290, .140, .075); RT, GRA = OTG, GRTG; RTD = (.205, .072, .040); BLK = (.040, .042, .048); HV, HVK, CRE = (.70, .70, .68), (.74, .74, .73), (.60, .57, .49); ZN = (.40, .42, .43); SB2 = (.36, .36, .35); ROED = (.235, .050, .036); GR = (.20, .215, .225); KOB = (.52, .56, .54)
def S(n, s0, s1, o, D, e, c): return hm(n, vp(s0, o), vp(s1, o), D, e, c)                               # south-west side
def E(n, s1, s0, o, D, e, c): return hm(n, vp(s1, -o), vp(s0, -o), D, e, c)                             # north-east side, left end first
def vg(y, x, z0, z1, w, n=2, m=2, fr=HVID, c=SB2): y.box(x - w / 2 - .07, x + w / 2 + .07, z0 - .1, z0, c, .09, 0); y.window(x, z0, z1, w, n, m, fr, .08, .05)
def kae(y, X, z0=.35, z1=.85): [y.window(x, z0, z1, w, max(2, int(w / .4)), 1, HVID, .06, .05) for x, w in X]
def bag(b, k=1): [b.window(x * b.L, z, z + 1.4, 1.1, 2, 2, HVID, .07, .05) for x in (.22, .5, .78) for z in (1.6, 4.9)[:k]]
def side(y, X, Z=(1.9,), w=.95): [y.window(x, z, z + 1.3, w, 2, 2, HVID, .07, .05) for x in X for z in Z]
def bue_(y, x, z0, z1, w, c, o=.05): r = w / 2; y.rect(x - r, x + r, z0, z1 - r, c, o); y.poly([(x + r * math.cos(math.pi * i / 8), z1 - r + r * math.sin(math.pi * i / 8)) for i in range(9)], c, o)
def tag(h, f, P, roof): [h.slope([f.p(x, z, -d) for x, d, z in Q_], roof) for Q_ in P]
def villa(n, s1, s0, o, D, wall, roof, e=4.2, k=6.35, pk=7.95):                                          # villa with the front wall carried up between curved white shoulders, steep tiled sides and a low hip on top
    h, q, L, F = E(n, s1, s0, o, D, e, wall); f, r, b, l = F; a = .85; SK = [(0, e), (.18, e + .75), (.5, e + 1.5), (a, k)]
    for y in (f, b):
        y.poly([(L - x, z) for x, z in SK[::-1]][::-1] + [(x, z) for x, z in SK[::-1]], wall, 0)
        for m in (lambda x: x, lambda x: L - x): [y.poly(([(m(x0) , z0), (m(x0 + .3), z0), (m(x1 + .3), z1), (m(x1), z1)])[::1 if m(0) == 0 else -1], HVK, .06) for (x0, z0), (x1, z1) in zip(SK, SK[1:])]
        y.box(a - .25, L - a + .25, k - .22, k + .02, HVK, .16, 0)
    for m in (lambda x: x, lambda x: L - x): tag(h, f, [[(m(x0 - (.22 if i == 0 else 0)), .05, z0 - (.1 if i == 0 else 0)), (m(x0 - (.22 if i == 0 else 0)), D - .05, z0 - (.1 if i == 0 else 0)), (m(x1), D - .05, z1), (m(x1), .05, z1)] for i, ((x0, z0), (x1, z1)) in enumerate(zip(SK, SK[1:]))], roof)
    valm(h, q, a, L - a, 0, D, k, pk - k, roof, .32); [rende(y, e) for y in (l, r)]; sok(F, 1.05, (.56, .56, .54)); side(l, (2.2, 6.2)); side(r, (2.2, 6.2)); bag(b); return h, q, L, F
def balu(f, x0, x1, z0, z1, ud=.55): f.box(x0, x1, z0 - .12, z0 + .06, HVK, ud, 0); f.box(x0, x1, z1 - .1, z1, HVK, ud, ud - .16); n = max(3, int((x1 - x0) / .22)); [f.box(x0 + (x1 - x0) * i / n - (.05 if i % 6 else .09), x0 + (x1 - x0) * i / n + (.05 if i % 6 else .09), z0, z1, HVK, ud - .02, ud - .14) for i in range(n + 1)]

# ================= south-west side
# ---- no. 68: white with a red half-hipped roof, red shoulders and plinth, low bay
h, q, L, F = S('68', 27.9, 36.8, 14.2, 11.4, 4.9, HV); f, r, b, l = F; sok(F, 1.1, ROED); HV1(h, F, 4.9, 8.2, 9.5, RT, HV, .25, ROED)
O4.karnap(h, f, [(5.0, 0), (5.55, .75), (7.85, .75), (8.4, 0)], 4.35, HV, RT, [(2.05, 3.8)], .5, 2, HVID, HVID, 1.15); [f.box(a, b_, 4.32, 4.46, ROED, .78, 0) for a, b_ in ((5.5, 7.9),)]; [vg(f, x, z0, z1, 1.02, 2, 3, HVID, ROED) for x in (3.2, 6.25) for z0, z1 in ((5.45, 6.85),)]; vg(f, 3.2, 2.0, 3.75, 1.05, 2, 3, HVID, ROED); kae(f, ((3.2, .8),)); y = h.face(f.p(5.55, 0, .75)[:2], f.p(7.85, 0, .75)[:2]); y.rect(0, y.L, 0, 1.1, ROED, .02); kae(y, ((.7, .9), (1.6, .9)))
f.box(.55, .8, 2.9, 3.6, (.20, .05, .035), .12, 0); side(l, (2.5, 6.5), (1.9, 5.3)); side(r, (2.5, 6.5), (1.9,)); bag(b); skorst(h, f, 5.6, 7.8, 8.2, 10.0, RBM, .6); slut(h)
# ---- no. 66: white, steep gable from 1900, brown tiles, broad bay at the left corner
h, q, L, F = S('66', 39.3, 46.2, 13.5, 9.1, 4.4, HV); f, r, b, l = F; sok(F, 1.25, GR); sadel(h, q, 0, L, 0, 9.1, 4.4, 4.75, RTD, 'd', HV, .22, HVK); O4.karnap(h, f, [(.03, 0), (.08, 1.3), (3.0, 1.3), (3.9, 0)], 4.4, HV, RTD, [(2.0, 3.8)], .35, 4, HVID, HVID, 2.15); y = h.face(f.p(.08, 0, 1.3)[:2], f.p(3.0, 0, 1.3)[:2]); y.rect(0, y.L, 0, 1.25, GR, .02); kae(y, ((1.5, 2.1),), .45, 1.05)
vg(f, 3.2, 5.2, 6.6, 1.55, 4, 3); vg(f, 5.35, 3.4, 4.15, .7, 2, 2); kae(f, ((5.3, .7),), .4, .95); f.poly([(3.45 + .24 * math.cos(math.pi * i / 8), 7.75 + .24 * math.sin(math.pi * i / 8)) for i in range(16)], HVK, .05); f.label(3.45, 7.75, .4, .13, .07, '1900', '#55585a', ''); doer(r, 6.0, .9, 2.9, .9, HVID, .05, True); r.box(5.2, 7.0, 0, .9, SB2, .95, 0); side(r, (2.2,), (2.3,), .6); side(l, (3, 6.5)); bag(b); u = [r.p(x, z, -(z - 4.4) * .74 + .07) for x, z in ((3.2, 5.9), (4.1, 5.9), (4.1, 7.0), (3.2, 7.0))]; h.quad(u, BLK); slut(h)
# ---- nos. 62-64: white double house with a red mansard roof and a stepped grey line over doors and windows
h, q, L, F = S('62-64', 48.35, 60.85, 13.4, 10.6, 4.45, HV); f, r, b, l = F; sok(F, .65, GR); mansard(h, q, 0, L, 0, 10.6, 4.45, .6, 1.85, 1.35, RT); rende(f, 4.45); f.box(-.05, L + .05, 4.18, 4.42, GR, .16, 0)
P = [(.3, 2.35), (.95, 3.5), (2.6, 2.75), (3.25, 3.5), (5.75, 2.75)]; ln = lambda x0, x1, z0, z1: f.rect(min(x0, x1), max(x0, x1), min(z0, z1), max(z0, z1), GR, .03)
for m in (lambda x: x, lambda x: L - x):
    for a, b_, z in ((.45, .95, 2.75), (.95, 2.55, 3.55), (2.55, 3.3, 2.75), (3.3, 5.75, 3.55), (5.75, 6.2, 2.75)): ln(m(a), m(b_), z, z + .09)
    for x in (.95, 2.55, 3.3, 5.75): ln(m(x) - .045, m(x) + .045, 2.75, 3.64)
    vg(f, m(4.5), 1.4, 3.15, 2.05, 4, 3, HVID, GR); doer(f, m(1.75), .35, 2.3, .95, (.62, .62, .60), .05, True); f.window(m(1.75), 2.6, 3.15, .95, 3, 2, HVID, .07, .05); f.box(m(1.75) - .7, m(1.75) + .7, 0, .35, SB2, .9, 0); gkv(h, f, m(4.5), 4.75, 1.7, 1.55, .12, 1.8, ZN, RT, 1.5, 4.95, 6.2, 4, 3, -.2, HVID, ZN, .08); f.box(m(.75) - .07, m(.75) + .07, 2.2, 2.45, BLK, .14, 0)
kae(f, ((6.9, 1.1), (9.0, 1.1)), .2, .55); [h.quad([f.p(x + dx, z, -(.6 + (z - 6.3) * 3.5) + .03) for dx, z in ((-.45, 6.55), (.45, 6.55), (.45, 6.85), (-.45, 6.85))], BLK) for x in (3.6, 8.2, 10.4)]; f.box(L / 2 - .1, L / 2 + .1, 4.4, 6.3, (.45, .46, .46), -.3, -.55); side(l, (2.5, 7.5), (1.5, 4.9)); side(r, (2.5, 7.5), (1.5,)); bag(b); slut(h)
# ---- no. 60: cream villa with black glazed tiles and a tower bay under its own pointed roof
h, q, L, F = S('60', 63.4, 72.4, 14.1, 8.9, 4.6, CRE); f, r, b, l = F; sok(F, .9, (.66, .65, .60)); mansard(h, q, 0, L, 0, 8.9, 4.6, .55, 2.05, 1.5, BLK); rende(f, 4.6, (.1,), (.62, .61, .58)); f.box(-.05, L + .05, 4.2, 4.55, HV, .2, 0)
O4.karnap(h, f, [(.45, 0), (.5, .95), (3.05, .95), (4.15, 0)], 7.0, CRE, BLK, [(1.7, 3.4), (4.95, 6.45)], .1, 2, HVID, HVID, .95); R = [f.p(x, 0, d)[:2] for x, d in ((.25, 1.2), (3.2, 1.2), (4.4, 0), (4.0, -2.0), (.25, -2.0))]; m = f.p(2.2, 0, -.5)[:2]; [h.slope([(*a, 7.0), (*b_, 7.0), (*m, 8.3), (*m, 8.3)], BLK) for a, b_ in zip(R, R[1:] + R[:1])]; [h.face(f.p(a[0], 0, a[1])[:2], f.p(b_[0], 0, b_[1])[:2]).rect(0, 2.0, 4.5, 7.0, CRE) for a, b_ in (((4.15, 0), (4.15, -2.0)), ((.45, -2.0), (.45, 0)))]
for z in (4.15, 4.6): y = h.face(f.p(.5, 0, .95)[:2], f.p(3.05, 0, .95)[:2]); y.box(-.05, y.L + .05, z, z + .14, HV, .12, 0)
vg(f, 6.6, 1.65, 3.3, 1.7, 4, 3, HVID, HV); gkv(h, f, 6.6, 4.85, 1.9, 1.4, .18, 1.6, HVID, BLK, 1.55, 5.0, 6.15, 4, 3, -.15, HVID, BLK, .1); O4.ror(h, f.p(4.5, 0, -4.4)[:2], .03, 8.0, 8.9, ZN, 6); side(l, (2.5, 6)); side(r, (2.5, 6)); bag(b); f.rect(.6, 4.0, .1, .8, (.70, .69, .66), .99); slut(h)
# ---- nos. 54-58: long white house, a round-topped gable to the left and a pointed gable to the right
h, q, L, F = S('54-58', 75.4, 92.9, 14.5, 9.6, 4.5, HV); f, r, b, l = F; sok(F, .5, (.30, .31, .32)); mansard(h, q, 0, L, 0, 9.6, 4.5, .6, 1.9, 1.7, RT); rende(f, 4.5); [skorst(h, f, x, 4.8, 7.6, 8.9, RBM, .7) for x in (8.2, 13.2)]
for x0, x1, rund in ((.8, 6.1, 1), (11.4, 16.2, 0)):
    m = (x0 + x1) / 2; A, Z = f.p(x0, 0, 1.0)[:2], f.p(x1, 0, 1.0)[:2]; g = h.face(A, Z); w = g.L; M_ = [h.face(f.p(x0, 0, -3.0)[:2], A), h.face(Z, f.p(x1, 0, -3.0)[:2])]; [y.rect(0, y.L, 0, 6.6, HV) for y in M_]; g.rect(0, w, 0, 6.6, HV); h.parts.append(Polygon([A, Z, f.p(x1, 0, 0)[:2], f.p(x0, 0, 0)[:2]]))
    T_ = [(0, 6.6), (.25, 6.75), (.9, 7.2), (1.4, 7.6), (1.55, 8.1), (1.75, 8.6), (2.2, 8.95)] if rund else [(0, 6.6), (w / 2 - .25, 8.3), (w / 2 - .25, 8.55)]
    for y, k in ((g, 1), (h.face(f.p(x1, 0, .75)[:2], f.p(x0, 0, .75)[:2]), 1)): y.poly([(x, z) for x, z in T_[::-1]] + [(w - x, z) for x, z in T_] if 0 else [(w - x, z) for x, z in T_] + [(x, z) for x, z in T_[::-1]], HV)
    [h.slope([(*f.p(a, 0, .95)[:2], 6.55), (*f.p(a, 0, -4.4)[:2], 6.55), (*f.p(m, 0, -4.4)[:2], 8.0), (*f.p(m, 0, .95)[:2], 8.0)], RTD) for a in (x0 - .2, x1 + .2)]; g.box(-.05, w + .05, 4.35, 4.5, HVK, .1, 0)
    vg(g, w / 2, 4.55, 6.2, 1.5, 3, 3); vg(g, w / 2, 1.35, 3.05, 1.5, 3, 3); [side(y, (1.4,), (4.7, 1.5), .6) for y in M_]
[vg(f, x, 1.35, 2.95, 1.0, 2, 3) for x in (7.0, 8.9, 10.5)]; [gkv(h, f, x, 4.75, 1.55, 1.45, .1, 1.7, HVID, RT, 1.35, 4.95, 6.1, 3, 3, -.2, HVID, RTD, .08) for x in (7.0, 9.9)]; side(l, (2.5, 7), (1.5,)); side(r, (2.5, 7), (1.5,)); bag(b); slut(h)
# ---- no. 54a: small white house, pointed cross gable with a round-arched porch
h, q, L, F = S('54', 96.0, 104.2, 13.7, 7.8, 3.75, HV); f, r, b, l = F; sok(F, .45, (.33, .34, .34)); sadel(h, q, 0, L, 0, 7.8, 3.75, 3.75, RTD, 's', HV, .25); rende(f, 3.75); A, Z = f.p(4.15, 0, .6)[:2], f.p(7.95, 0, .6)[:2]; g = h.face(A, Z); g.poly([(0, 0), (3.8, 0), (3.8, 3.3), (2.75, 4.1), (1.35, 7.35), (.15, 3.75), (0, 3.5)], HV); h.parts.append(Polygon([A, Z, f.p(7.95, 0, 0)[:2], f.p(4.15, 0, 0)[:2]])); [y.rect(0, y.L, 0, 3.4, HV) for y in (h.face(f.p(4.15, 0, 0)[:2], A), h.face(Z, f.p(7.95, 0, 0)[:2]))]
[h.slope([(*f.p(a, 0, .58)[:2], za), (*f.p(a, 0, -3.4)[:2], za), (*f.p(5.5, 0, -3.4)[:2], 7.3), (*f.p(5.5, 0, .58)[:2], 7.3)], RTD) for a, za in ((4.2, 3.7), (6.95, 3.9))]; h.slope([(*f.p(6.9, 0, .7)[:2], 4.0), (*f.p(8.1, 0, .7)[:2], 3.15), (*f.p(8.1, 0, -.1)[:2], 3.75), (*f.p(6.9, 0, -.1)[:2], 4.1)], RTD)
vg(f, 2.1, 1.25, 2.9, 1.75, 4, 3); vg(g, 1.3, 1.75, 2.85, 1.0, 3, 3); bue_(g, 1.35, 4.1, 4.95, .42, GLASS); bue_(g, 2.95, .25, 2.55, 1.0, (.17, .12, .085)); bue_(r, 1.2, .6, 2.4, 1.1, GLASS); gkv(h, f, 2.45, 4.35, 1.75, 1.5, .3, 2.4, HVID, RTD, 1.5, 4.55, 5.75, 4, 3, -.3, HVID, ZN, .1); side(r, (3.0, 5.0), (4.2,), .6); side(r, (5.3,), (1.4,)); side(l, (3, 5.5), (1.4,)); bag(b); slut(h)
# ---- no. 52: red brick, small brick gable to the right
h, q, L, F = S('52', 108.5, 116.6, 13.25, 9.4, 3.75, RB); f, r, b, l = F; sok(F, .4, (.33, .32, .31)); sadel(h, q, 0, L, 0, 9.4, 3.75, 3.6, RT, 's', RB, .22); rende(f, 3.75); f.box(-.02, L + .02, 3.45, 3.72, RBM, .12, 0); A, Z = f.p(4.35, 0, .12)[:2], f.p(8.0, 0, .12)[:2]; g = h.face(A, Z); g.poly([(0, 3.4), (3.65, 3.4), (3.65, 4.6), (2.9, 5.6), (2.3, 6.9), (2.3, 7.35), (1.35, 7.35), (1.35, 6.9), (.75, 5.6), (0, 4.6)], RB); g.box(1.3, 2.35, 7.25, 7.42, RBM, .1, -.1)
[h.slope([(*f.p(a, 0, .08)[:2], 4.55), (*f.p(a, 0, -3.5)[:2], 4.55), (*f.p(6.17, 0, -3.5)[:2], 7.2), (*f.p(6.17, 0, .08)[:2], 7.2)], RT) for a in (4.3, 8.05)]; [vg(f, x, 1.2, 2.9, w, n, 3) for x, w, n in ((1.45, 1.05, 2), (3.45, 1.05, 2), (6.2, 1.75, 3))]; vg(g, 1.83, 4.5, 5.95, 1.1, 2, 3); f.label(.45, 2.95, .34, .2, .05, '52', '#f2f2ee', ''); side(l, (3, 6.5), (1.4,)); side(r, (3, 6.5), (1.4,)); bag(b); u = [f.p(x, z, -(z - 3.75) * 1.3 + .07) for x, z in ((2.6, 4.9), (3.3, 4.9), (3.3, 5.5), (2.6, 5.5))]; h.quad(u, BLK); slut(h)
# ---- no. 50: brown brick villa under a tall pyramid roof, a tower bay in front
h, q, L, F = S('50', 118.1, 129.6, 13.4, 10.2, 4.1, BRB); f, r, b, l = F; sok(F, .9, (.40, .39, .37)); mansard(h, q, 0, L, 0, 10.2, 4.1, .75, 2.35, 3.0, RTD); rende(f, 4.1); f.box(-.05, L + .05, 3.8, 4.05, HVK, .18, 0); A, Z = f.p(.35, 0, .55)[:2], f.p(4.5, 0, .55)[:2]; g = h.face(A, Z); M_ = [h.face(f.p(.35, 0, -2.2)[:2], A), h.face(Z, f.p(4.5, 0, -2.2)[:2])]; [y.rect(0, y.L, 0, 6.45, BRB) for y in (g, *M_)]; h.parts.append(Polygon([A, Z, f.p(4.5, 0, 0)[:2], f.p(.35, 0, 0)[:2]])); q2 = lambda x, d: q(x + .35, d - .55); valm(h, q2, 0, 4.15, 0, 5.2, 6.45, 1.9, RTD, .25); [y.box(-.1, y.L + .1, 6.2, 6.45, HVK, .16, 0) for y in (g, *M_)]
vg(g, 2.15, 1.55, 3.2, 2.7, 5, 3); vg(g, 2.05, 4.65, 6.0, 1.7, 4, 3); vg(f, 6.9, 1.9, 3.2, 1.5, 4, 3); gkv(h, f, 6.9, 4.5, 2.0, 1.6, .4, 2.0, HVID, HVK, 1.6, 4.7, 5.95, 4, 3, -.35, HVID, RTD, .12); vg(f, 9.8, 1.7, 3.2, 1.0, 2, 3); skorst(h, f, 5.5, 5.3, 8.6, 10.2, RBM, .7); side(r, (2.5, 7), (1.7,)); gkv(h, r, 4.5, 4.5, 1.1, 1.2, .3, 1.6, HVID, RTD, .8, 4.65, 5.6, 2, 2, -.35, HVID, RTD, .1); side(l, (4, 8), (1.7,)); bag(b); slut(h)
# ---- no. 48: steep brick gable with blue-painted timber work
BLA = (.125, .165, .215)
h, q, L, F = S('48', 132.5, 141.3, 13.1, 10.8, 3.7, RB); f, r, b, l = F; sok(F, .7, RBM); sadel(h, q, 0, L, 0, 10.8, 3.7, 7.3, RT, 'd', RB, .32, BLA); hz = lambda z: (z - 3.7) / 7.3 * L / 2
for z in (6.95, 8.2): f.box(hz(z), L - hz(z), z, z + .17, BLA, .07, 0)
[f.box(x - .07, x + .07, 6.95, min(8.25 if abs(x - L / 2) > 1.0 else 9.5, 3.7 + 7.3 * (1 - abs(x - L / 2) / (L / 2)) - .2), BLA, .06, 0) for x in (2.75, 3.6, 4.4, 5.2, 6.05)]; [f.window(x, 8.35, 9.2, .5, 2, 3, HVID, .06, .07) for x in (4.0, 4.8)]; [vg(f, x, 4.95, 6.35, 1.12, 3, 3, HVID, RBM) for x in (3.35, 5.75)]
A, Z = f.p(1.75, 0, .55)[:2], f.p(5.05, 0, .55)[:2]; g = h.face(A, Z); K_ = [g, h.face(f.p(1.75, 0, 0)[:2], A), h.face(Z, f.p(5.05, 0, 0)[:2])]; [(y.rect(0, y.L, 0, 1.3, RB), y.rect(0, y.L, 1.3, 3.95, BLA), y.box(-.15, y.L + .15, 3.95, 4.15, BLA, .2, 0)) for y in K_]; h.parts.append(Polygon([A, Z, f.p(5.05, 0, 0)[:2], f.p(1.75, 0, 0)[:2]])); [g.window(.44 + .8 * i, 1.45, 3.75, .72, 2, 4, HVID, .05, .03) for i in range(4)]; h.slope([(*f.p(1.6, 0, .75)[:2], 4.14), (*f.p(5.2, 0, .75)[:2], 4.14), (*f.p(5.2, 0, 0)[:2], 4.45), (*f.p(1.6, 0, 0)[:2], 4.45)], BLA)
doer(f, 6.55, .8, 3.05, .95, BLA, .05, True); f.box(5.8, 7.3, 0, .8, SB2, .9, 0); f.poly([(5.85, 3.3), (7.25, 3.3), (7.05, 3.75), (6.55, 3.95), (6.05, 3.75)], (.52, .46, .37), .06); side(r, (3.0, 7.5), (1.5,)); gkv(h, l, 7.0, 4.5, 1.2, 1.2, .3, 1.6, HVID, RT, .9, 4.65, 5.6, 2, 2, -.35, HVID, RT, .1); side(l, (4, 8), (1.5,)); bag(b); skorst(h, f, 5.0, 6.5, 9.6, 11.8, RBM, .6); slut(h)
h, F = rhx('48, carporten', ccw([vp(142.4, 20.1), vp(150.3, 20.0), vp(148.3, 13.6), vp(142.4, 13.6)]), 2.2, 2.5, (.16, .14, .12)); plan_(h, [y.a for y in F], 2.52, FELT); h.parts = []; [(O4.ror(h, p, .06, 0, 2.2, (.16, .14, .12), 6), h.parts.append(Point(p).buffer(.08))) for p in (vp(142.6, 13.8), vp(148.1, 13.8), vp(142.6, 19.8), vp(150.0, 19.8))]; slut(h)

# ================= north-east side
# ---- no. 41: white, the gable towards the street with a red hip, low wing to the right
h, q, L, F = E('41', 54.6, 45.1, 13.8, 9.8, 4.2, HVK); f, r, b, l = F; HV1(h, F, 4.2, 7.55, 9.15, RT, HVK, .2, HVK); [vg(f, x, 4.9, 6.0, .68, 3, 4, (.16, .17, .18), HVK) for x in (2.15, 3.9, 5.75)]; f.box(.2, 4.9, 2.95, 3.15, HVK, 1.0, 0); f.rect(.9, 4.1, .2, 2.95, (.33, .34, .34), .02); [f.window(x, 1.2, 2.9, 1.5, 4, 4, HVID, .06, .05) for x in (2.1,)]; f.window(6.35, 1.2, 3.0, 2.15, 4, 4, (.16, .17, .18), .07, .05); f.rect(.15, .7, 2.6, 2.8, BLK, .04); side(l, (3, 6.5), (1.4,)); bag(b); slut(h)
h, q, L, F = E('41, den lave fløj', 45.1, 41.5, 14.4, 8.5, 3.0, HVK); sadel(h, q, 0, L, 0, 8.5, 3.0, 2.4, RT, 's', HVK, .2); F[0].window(1.8, 1.0, 2.3, 1.1, 2, 2, HVID, .07, .05); slut(h)
# ---- no. 43: tall brick house with a gabled stair tower, covered balconies on the right
h, q, L, F = E('43', 68.45, 60.0, 12.75, 9.8, 7.2, RB); f, r, b, l = F; GRN = (.38, .37, .35); sok(F, 1.25, GRN); sadel(h, q, 0, L, 0, 9.8, 7.2, 3.6, RT, 's', RB, .25); rende(f, 7.2); A, Z = f.p(0, 0, .35)[:2], f.p(3.9, 0, .35)[:2]; g = h.face(A, Z); M_ = [h.face(f.p(0, 0, -5.0)[:2], A), h.face(Z, f.p(3.9, 0, -5.0)[:2])]; [y.rect(0, y.L, 0, 10.2, RB) for y in (g, *M_)]; [y.rect(0, y.L, 0, 1.25, GRN, .02) for y in (g, *M_)]; h.parts.append(Polygon([A, Z, f.p(3.9, 0, 0)[:2], f.p(0, 0, 0)[:2]])); q2 = lambda x, d: q(x, d - .35); sadel(h, q2, 0, 3.9, 0, 5.4, 10.2, 2.75, RT, 'd', RB, .12)
for s_ in (1, -1): [g.box(1.95 + s_ * (1.9 - .24 * i) - .07, 1.95 + s_ * (1.9 - .24 * i) + .07, 9.95 + .338 * i, 10.25 + .338 * i, RBM, .14, 0) for i in range(8)]
[vg(g, x, a, b_, w, n, 3, HVID, RBM) for x, a, b_, w, n in ((1.75, 2.1, 3.8, 1.9, 3), (1.75, 5.15, 6.75, 1.45, 2), (1.75, 8.05, 9.65, .98, 2))]; kae(g, ((1.1, .9), (2.5, .9)), .5, 1.1); [vg(f, 5.6, a, b_, 1.45, 3, 3, HVID, RBM) for a, b_ in ((2.1, 3.8), (5.0, 6.55))]; kae(f, ((5.6, 1.3),), .5, 1.1); f.box(3.95, L, 4.35, 4.5, RBM, .08, 0); [g.box(1.0 + .25 * i, 1.12 + .25 * i, z, z + .22, RBM, .12, 0) for z in (4.75, 7.65) for i in range(7)]
skorst(h, f, 5.4, 6.5, 9.6, 12.0, RBM, .7); side(l, (7.5,), (2.0, 5.0)); doer(l, 5.2, 1.2, 3.3, 1.0, (.13, .10, .08), .05, True); l.box(4.4, 6.0, 0, 1.2, GRN, 1.2, 0); bag(b, 2); slut(h)
h, F = rhx('43, altanerne', ccw([vp(59.95, -15.3), vp(57.4, -15.3), vp(57.4, -22.4), vp(59.95, -22.4)]), 0, 4.55, RB); y_ = sorted(F, key=lambda y: math.dist(y.p(y.L / 2, 0)[:2], vp(58.0, -12)))[0]
for y in F: y.rect(.25, y.L - .25, 1.6, 3.7, HVID, .03); n = max(2, int(y.L / .9)); [y.rect(.32 + (y.L - .64) * i / n, .25 + (y.L - .64) * (i + 1) / n, 1.68, 3.62, GLASS, .05) for i in range(n)]; y.rect(0, y.L, 4.55, 5.5, RB); y.rect(0, y.L, 7.0, 7.4, (.50, .49, .47)); [y.rect(x, x + .35, 5.5, 7.0, RB) for x in (0, y.L - .35)]
plan_(h, [y.a for y in F], 7.4, FELT); plan_(h, [y.a for y in F], 4.6, (.4, .4, .39)); slut(h)
# ---- no. 45: brick gable with a broken outline, round copper-roofed bay, white plinth, brick garage
h, q, L, F = E('45', 85.1, 76.1, 13.2, 9.0, 4.95, RB); f, r, b, l = F; sok(F, 1.25, HV); G_ = [(0, 4.95), (.35, 5.9), (1.15, 7.45), (L / 2, 11.3)]
for y in (f, b): y.poly([(L - x, z) for x, z in G_] + [(x, z) for x, z in G_[::-1][1:]], RB); [y.poly([(m(x0) - .02, z0), (m(x0) + .02, z0 + .28), (m(x1) + .02, z1 + .1), (m(x1) - .02, z1 - .2)][::k], (.52, .44, .36), .07) for m, k in ((lambda x: x, 1), (lambda x: L - x, -1)) for (x0, z0), (x1, z1) in zip(G_, G_[1:])]
for m in (lambda x: x, lambda x: L - x): tag(h, f, [[(m(x0), -.15, z0), (m(x0), 9.15, z0), (m(x1), 9.15, z1), (m(x1), -.15, z1)] for (x0, z0), (x1, z1) in zip([(-.25, 4.75)] + G_[1:], G_[1:])], RT)
P = [(1.55 + 1.7 * (1 - math.cos(math.pi * i / 6)), 1.0 * math.sin(math.pi * i / 6)) for i in range(7)]; BY = [f.p(a, 0, o)[:2] for a, o in P]; h.parts.append(Polygon(BY)); m = f.p(3.25, 0, .02)[:2]
for i, (a, b_) in enumerate(zip(BY, BY[1:])): y = h.face(a, b_); y.rect(0, y.L, 0, 1.25, HV); y.rect(0, y.L, 1.25, 4.3, RB); y.box(0, y.L, 4.12, 4.32, HVID, .1, 0); (y.window(y.L / 2, 2.2, 3.9, y.L - .08, 1, 2, HVID, .05, .04), y.window(y.L / 2, .45, .95, .4, 1, 1, HVID, .05, .04) if i in (2, 4) else 0) if 0 < i < 5 else 0; h.slope([(*a, 4.32), (*b_, 4.32), (*m, 5.05), (*m, 5.05)], KOB)
vg(f, 6.95, 2.15, 3.75, 1.75, 3, 3, HVID, RBM); [vg(f, x, 5.2, 6.7, 1.75, 3, 2, HVID, RBM) for x in (3.1, 6.35)]; vg(f, 4.7, 8.1, 9.05, 1.75, 3, 1, HVID, RBM); kae(f, ((6.9, 1.15),)); rundt_ = f.poly([(5.15 + .36 * math.cos(math.pi * i / 8), 4.55 + .36 * math.sin(math.pi * i / 8)) for i in range(16)], (.50, .48, .44), .35); side(l, (2.5, 6.5), (2.0,)); side(r, (6.5,), (2.0,)); bag(b, 2); slut(h)
h, q, L, F = E('45, garagen', 76.1, 73.0, 13.3, 9.0, 3.3, RBM); plan_(h, [y.a for y in F], 3.32, FELT); y = F[0]; y.box(-.02, y.L + .02, 3.18, 3.34, (.20, .18, .16), .05, -.1); y.rect(.3, 2.75, .05, 2.15, (.185, .115, .075), .03); [y.rect(.3, 2.75, .28 * i, .28 * i + .025, (.11, .07, .045), .04) for i in range(1, 8)]; slut(h)
# ---- no. 37: white villa with black tiles and a pointed corner tower
h, q, L, F = E('37', 99.65, 87.7, 13.0, 9.2, 5.0, HVK); f, r, b, l = F; sok(F, 1.1, HV); mansard(h, q, 0, L, 0, 9.2, 5.0, .45, 1.95, 1.9, BLK); rende(f, 5.0, (3.8,)); O4.karnap(h, f, [(.1, 0), (.55, 1.1), (2.35, 1.1), (3.5, 0)], 7.35, HVK, BLK, [(2.05, 3.85), (5.3, 6.65)], .1, 3, HVID, HVID, 1.15); R = [f.p(x, 0, d)[:2] for x, d in ((-.15, 0), (.4, 1.35), (2.5, 1.35), (3.8, 0), (3.6, -2.2), (0, -2.2))]; m = f.p(1.7, 0, -.4)[:2]; [h.slope([(*a, 7.35), (*b_, 7.35), (*m, 9.75), (*m, 9.75)], BLK) for a, b_ in zip(R, R[1:] + R[:1])]; [h.face(f.p(x, 0, a)[:2], f.p(x, 0, b_)[:2]).rect(0, 2.2, 4.9, 7.35, HVK) for x, a, b_ in ((3.5, 0, -2.2), (.1, -2.2, 0))]
vg(f, 5.4, 2.0, 3.0, .9, 2, 2); vg(f, 8.0, 2.1, 3.75, 1.1, 3, 3); [gkv(h, f, x, 5.2, 1.9, 1.35, .08, 1.5, HVID, BLK, 1.7, 5.35, 6.4, 5, 3, -.1, HVID, BLK, .08) for x in (5.4, 8.7)]; h.block(ccw([f.p(x, 0, d)[:2] for x, d in ((3.9, -1.9), (5.9, -1.9), (5.9, -4.4), (3.9, -4.4))]), 7.0, 8.5, HVK, BLK); y = h.face(f.p(3.9, 0, -1.9)[:2], f.p(5.9, 0, -1.9)[:2]); y.window(1.0, 7.25, 8.3, 1.7, 5, 3, HVID, .06, .03); skorst(h, f, 2.0, 4.2, 8.0, 9.9, HVK, .7); side(l, (2.5, 6), (2.0, 5.2), .7); side(r, (3, 6.5), (2.0, 5.2)); bag(b, 2); kae(f, ((5.4, .9), (8.0, .9)), .4, .9); slut(h)
# ---- no. 35: white, orange half hip
h, q, L, F = E('35', 115.0, 105.15, 13.1, 11.2, 4.0, HVK); f, r, b, l = F; sok(F, .9, HV); HV1(h, F, 4.0, 6.65, 8.85, RT, HVK, .25, HVK); [vg(f, x, 4.85, 5.9, 1.08, 2, 2) for x in (4.2, 5.95)]; [vg(f, x, 2.0, 3.45, 1.12, 2, 3) for x in (2.85, 7.25)]; f.box(0, L, 3.92, 4.0, HV, .05, 0); kae(f, ((2.85, 1.0),), .45, .95); side(l, (3, 7), (1.9,)); side(r, (3, 7), (1.9,)); bag(b); skorst(h, f, 5.0, 8.3, 7.6, 9.4, RBM, .6); slut(h)
# ---- nos. 31, 29, 27: three sister villas in red brick, white balustrades, two-storey bays
for n, s1, s0, roof, art in (('31', 126.1, 117.75, GRA, 0), ('29', 137.5, 128.05, RT, 1), ('27', 149.9, 140.75, GRA, 2)):
    h, q, L, F = villa(n, s1, s0, 12.95, 8.8, RB, roof); f, r, b, l = F; sp = art == 1; X = (lambda x: x) if not sp else (lambda x: L - x)                                         # 29 has its bay on the left, the others on the right
    c = X(L * .73); O4.karnap(h, f, [(c - 1.15, 0), (c - .6, .6), (c + .6, .6), (c + 1.15, 0)], 6.1, RB, HVK, [(1.75, 3.35), (4.7, 5.95)], .12, 2, HVK, HVID, .85); y = h.face(f.p(c - .6, 0, .6)[:2], f.p(c + .6, 0, .6)[:2]); y.rect(0, y.L, 0, 1.05, (.56, .56, .54), .02); [y.rect(0, y.L, z, z + .1, HVK, .03) for z in (1.35, 3.6, 4.35)]; kae(y, ((.6, .75),))
    m = X(2.65); balu(f, m - 1.9, m + 1.9, 3.75, 4.5); [f.rect(x - .09, x + .09, 4.5, 6.0, HVK, .05) for x in (m - 1.45, m - .55, m + .55, m + 1.45)]; [f.window(m + dx, 4.65, 5.8, w, k, 2, HVID, .05, .05) for dx, w, k in ((-1.0, .6, 1), (0, .95, 2), (1.0, .6, 1))]; f.box(m - 1.5, m + 1.5, 6.0, 6.12, HVK, .1, 0)
    if art == 2: [(f.rect(x - .5, x + .5, 1.15, 2.6, BLK, .03), f.poly([(x + .5 * math.cos(math.pi * i / 8), 2.6 + .5 * math.sin(math.pi * i / 8)) for i in range(9)], BLK, .03), [f.box(x + s_ * .6 - .1, x + s_ * .6 + .1, 1.0, 2.65, HVK, .2, 0) for s_ in (1, -1)]) for x in (m - 1.2, m, m + 1.2)]; f.box(m - 1.9, m + 1.9, .9, 1.1, HVK, .3, 0); [f.box(m - 1.9, m + 1.9, 3.15, 3.63, HVK, .12, 0)]
    else: [f.window(m + dx, 1.5, 3.3, w, k, 2, HVID, .07, .05) for dx, w, k in ((-1.0, .75, 1), (0, .8, 2), (1.0, .75, 1))]
    if art == 0: [f.box(m - 1.4 + .28 * i, m + .2 + .28 * i, 0, 1.1 - .18 * i, HV, .75, 0) for i in range(6)]; balu(f, m - 1.6, m + .6, 1.15, 1.85, .85)
    skorst(h, f, X(L * .55), 4.4, 7.2, 8.9, RBM, .6); slut(h)

# ================= gardens, fences, street furniture
HG1, HG2, HG3, BOGG = (.046, .072, .024), (.060, .085, .028), (.090, .105, .028), (.095, .030, .026); STG = (.34, .325, .29)
def hh(n, s0, s1, o, w, z, c, s): hk(N + n, vp(s0, o), vp(s1, o), w, z, c, s)
def hv_(n, s, o0, o1, w, z, c, k): hk(N + n, vp(s, o0), vp(s, o1), w, z, c, k)
def kant_(n, s0, s1, o, z, c=STG, w=.3): h = ny(N + n); O4.bar(h, vp(s0, o), vp(s1, o), w, z, c, tuple(min(1, 1.15 * v) for v in c)); h.parts = [LineString([vp(s0, o), vp(s1, o)]).buffer(w / 2)]; slut(h)
def pil_(n, s, o, w, z, c, top): h = ny(N + n); R = [vp(s - w / 2, o - w / 2), vp(s + w / 2, o - w / 2), vp(s + w / 2, o + w / 2), vp(s - w / 2, o + w / 2)]; h.block(ccw(R), 0, z, c, top); h.parts = [Polygon(R)]; slut(h)
def kasse(n, s, o, w, d, z, c): h = ny(N + n); R = [vp(s - w / 2, o - d / 2), vp(s + w / 2, o - d / 2), vp(s + w / 2, o + d / 2), vp(s - w / 2, o + d / 2)]; h.block(ccw(R), 0, z, c, tuple(1.2 * v for v in c)); h.parts = [Polygon(R)]; slut(h)
def hegn(n, s0, s1, o, z, c, gab=.13, br=.03): O4.fence(N + n, [vp(s0, o), vp(s1, o)], z, c, gab, br, 2.2)
def lam(i, s, o): staak(i, vp(s, o), (((vp(s, 0)[0] - vp(s, o)[0]) / abs(o)), ((vp(s, 0)[1] - vp(s, o)[1]) / abs(o))), 7.0, 1.0)
def flade(s0, s1, o0, o1): return Polygon([vp(s0, o0), vp(s1, o0), vp(s1, o1), vp(s0, o1)])
TH = math.atan2(U_[0], U_[1]); SPAND = (.030, .034, .032)
def bil(k, s, o, a=0): return (*vp(s, o), TH + math.pi * a, 8611 + 977 * k)                            # a: 0 or 1 along the road, .5 or 1.5 across it
def sten_klods(n, p, w, z, c, s): E3.sten(n, p, w, z, c, s)                                             # boulder
E_S, E_N = 6.75, -6.55
# south-west side
hv_('68, busk ved trappen', 27.6, 8.6, 11.6, 1.1, 1.1, HG1, 380); [kasse('68, affaldsspand %d' % i, 26.2 + .68 * i, 9.5, .58, .7, 1.05, SPAND) for i in range(3)]; busk('68, runde buske', vp(37.3, 11.2), 2.3, 1.3, HG2, 17560)
brev('66, postkasse', 41.2, 7.6); [kasse('66, plantekrukke %d' % i, 44.6 + 2.0 * i, 12.6, .45, .45, .5, (.10, .10, .105)) for i in range(2)]
busk('62-64, den store busk', vp(50.0, 8.6), 2.6, 2.5, HG1, 17561); busk('62-64, busk ved huset', vp(53.6, 11.9), 1.7, 1.9, HG2, 17562); [kasse('62-64, affaldsspand %d' % i, 47.9, 9.0 + .75 * i, .6, .62, 1.05, SPAND) for i in range(2)]
kant_('60, lav betonmur', 61.9, 64.6, 7.2, .7, (.50, .49, .46), .28); brev('60, postkasse', 71.9, 7.4)
hv_('58, hækken mod nr. 60', 73.4, 7.5, 12.0, .9, 1.6, HG1, 381); hh('58, hæk', 75.2, 84.0, 7.35, 1.0, 1.55, HG1, 382); [busk('54-58, de høje buske %d' % i, vp(85.8 + 2.3 * i, 8.7), 3.0, 3.0 - .3 * (i % 2), (.075, .060, .028), 17563 + i) for i in range(3)]; hegn('54-58, sort hegn', 84.6, 91.8, 6.95, .95, SOR)
hh('54, hæk', 92.6, 97.6, 7.4, 1.0, 1.25, HG1, 383); busk('54, blodhassel', vp(95.3, 9.6), 2.2, 2.9, BOGG, 17566); [kasse('54, affaldsspand %d' % i, 97.9 + .68 * i, 10.2, .58, .7, 1.05, SPAND) for i in range(2)]
hh('52, hæk', 108.3, 116.2, 7.4, 1.0, 1.25, HG1, 384); [busk('52, busk ved huset %d' % i, vp(109.3 + 3.9 * i, 12.2), 1.3, 1.1, HG2, 17567 + i) for i in range(2)]
busk('50, det runde træ', vp(124.3, 9.9), 4.7, 3.9, (.040, .068, .020), 17570); [busk('50, rododendron %d' % i, vp(118.8 + 2.5 * i, 8.1), 2.3, 1.4, HG1, 17571 + i) for i in range(4)]; kasse('50, hvid postkasse', 128.9, 7.2, .5, .4, 1.25, HV)
[pil_('48, murpille %d' % i, s, 7.05, .42, 1.25, RB, (.50, .47, .42)) for i, s in enumerate((130.9, 133.1, 135.3, 137.5, 139.7, 141.9, 143.3, 146.9))]; hegn('48, smedejernshegn', 131.1, 139.5, 7.05, 1.0, SOR, .14, .025); hh('48, hæk', 131.0, 139.9, 7.75, .9, 1.7, HG2, 385); hh('48, hæk ved indkørslen', 143.5, 146.7, 7.75, .9, 1.7, HG2, 386); hegn('48, låge', 140.0, 141.7, 7.05, 1.1, SOR, .12, .025)
# north-east side
hh('41, den høje hæk', 44.8, 56.2, -7.25, 1.1, 1.95, HG3, 387); hh('41, hæk mod nr. 43', 57.9, 60.6, -7.25, 1.1, 1.9, HG3, 388); brev('41, postkasse', 57.1, -6.9); pil_('41, murpille', 44.2, -6.95, .45, 1.5, RB, (.50, .47, .42)); hv_('41, hækken i skellet', 58.6, -8.0, -13.0, .9, 1.9, HG3, 389)
pil_('43, murpille', 68.6, -6.95, .7, 1.2, RB, (.50, .47, .42)); liste('43, lavt træhegn', [(61.2, -12.2), (67.4, -12.2)], .9, (.17, .10, .06)); [kasse('43, affaldsspand %d' % i, 69.6, -7.6 - .72 * i, .7, .6, 1.05, SPAND) for i in range(4)]
kant_('45, granitkant', 74.6, 86.2, -6.6, .18); busk('45, bregner', vp(84.3, -12.2), 1.3, .8, HG3, 17575)
hegn('37, sort hegn', 87.0, 100.6, -6.85, .95, SOR, .16, .035); hh('37, hæk', 88.0, 99.6, -11.2, .8, 1.3, HG1, 390); hv_('37, hækken mod nr. 35', 101.2, -7.1, -12.6, 1.0, 1.5, HG2, 391); [kasse('37, affaldsspand %d' % i, 98.6 - .7 * i, -12.3, .58, .6, 1.05, (.03, .09, .04)) for i in range(2)]
[sten_klods('35, kampesten %d' % i, vp(104.4 + .62 * i, -6.75 - .1 * (i % 2)), .55, .36, STG, 17600 + i) for i in range(18)]; [busk('35, forhaven %d' % i, vp(s, o), w, z, c, 17620 + i) for i, (s, o, w, z, c) in enumerate(((106.2, -9.3, 2.5, 2.4, HG2), (108.9, -10.6, 2.0, 2.0, (.110, .075, .030)), (113.0, -8.9, 2.0, 1.6, HG3), (114.6, -8.0, 1.2, 1.7, (.13, .11, .05))))]
hh('31, hæk', 116.2, 125.2, -7.9, 1.0, 1.45, HG1, 392); mu('31, hvid havemur', [(116.2, -6.95), (125.4, -6.95)], .75, HV, (.55, .55, .54), .28)
busk('29, kugletuja', vp(128.1, -9.6), 2.0, 1.7, HG1, 17626); busk('29, blodhassel', vp(126.6, -9.4), 3.0, 2.9, BOGG, 17627); kant_('29, stenkant', 126.2, 131.6, -6.9, .4); [busk('29, bed %d' % i, vp(129.6 + 1.3 * i, -8.2), 1.1, .7, (.12, .115, .06), 17628 + i) for i in range(2)]
kant_('27, stenmur', 139.2, 151.0, -6.9, .45); busk('27, den røde løn', vp(146.9, -9.5), 4.6, 3.1, BOGG, 17631); busk('27, gul tuja', vp(141.2, -9.3), 1.5, 2.0, (.115, .130, .020), 17632); busk('27, rund busk', vp(139.9, -10.6), 1.3, .9, HG1, 17633); h = ny(N + '27, søjlecypres'); O4.ror(h, vp(141.4, -11.4), .5, .1, 3.9, (.045, .070, .020), 9); h.parts = [Point(vp(141.4, -11.4)).buffer(.4)]; slut(h); hv_('27, hækken mod nr. 25', 151.4, -7.4, -12.8, .9, 1.4, HG2, 393)
[lam(80 + i, s, o) for i, (s, o) in enumerate(((20.0, 7.0), (51.9, 7.0), (88.2, 6.95), (126.4, 7.0), (151.6, -6.9)))]
A0, A1 = 13.5, 153.0; NYTRAE = [(*vp(75.0, 9.8), .62), (*vp(91.2, -9.3), .72), (*vp(118.2, -10.0), .85)]; ART = [(*vp(75.0, 9.8), 1, 0), (*vp(91.2, -9.3), 2, 1), (*vp(118.2, -10.0), 2, 0)]; TREES = {}; SKILTE = []
CARS = [bil(520, 30.5, 2.75), bil(521, 65.5, -2.75, 1), bil(522, 72.5, -2.75, 1), bil(523, 90.0, 2.75), bil(524, 128.0, 2.75), bil(525, 120.5, -2.75, 1), bil(526, 57.3, 10.0, .5), bil(527, 66.2, 10.2, .5), bil(528, 69.7, 10.2, 1.5), bil(529, 100.6, 10.0, .5), bil(530, 104.9, 10.4, .5), bil(531, 103.0, -10.0, 1.5)]
KLASSE = {34941492: 1}
STRIBER = [(7, baand(A0, A1, 5.05), 3.3), (7, baand(A0, A1, -4.95), 3.1), (3, baand(A0, A1, 3.8), .15), (3, baand(A0, A1, -3.8), .15)]
OSM = (615805344, 615804991, 615806795, 615806139, 615804176, 615808217, 615805704, 615807078, 615804535, 615806992, 615807727, 615805446, 615806569, 615805211, 615806938, 615805496); CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
LAWNS = [flade(36.9, 39.1, 7.0, 13.5), flade(29.5, 36.9, 9.5, 14.0), flade(51.2, 53.9, 7.3, 13.2), flade(75.0, 92.5, 7.0, 14.3), flade(92.5, 97.3, 7.0, 13.5), flade(108, 116.8, 7.2, 13.1), flade(117.4, 129.6, 7.2, 13.3), flade(130.6, 139.8, 7.4, 13.0), flade(44.5, 60.5, -7.2, -13.6), flade(75.0, 86.6, -6.7, -13.0), flade(87.0, 101.0, -7.0, -12.8), flade(104.2, 115.6, -6.8, -12.9), flade(116.2, 126.0, -7.2, -12.8), flade(126.2, 132.5, -7.1, -12.8), flade(139.2, 151.0, -7.1, -12.8)]
GRS, FLI, ASF = (126, 121, 112), (134, 130, 122), (88, 87, 85)
PAVED = [(flade(23.0, 29.5, 6.5, 14.0), FLI), (flade(39.2, 47.0, 6.5, 13.4), FLI), (flade(47.0, 51.2, 6.5, 13.4), GRS), (flade(53.9, 61.2, 6.5, 13.4), FLI), (flade(61.2, 73.0, 6.5, 14.0), GRS), (flade(97.4, 107.8, 6.5, 13.6), FLI), (flade(140.0, 150.5, 6.5, 20.0), GRS), (flade(56.3, 57.8, -6.4, -13.6), FLI), (flade(61.0, 75.0, -6.4, -12.6), GRS), (flade(101.8, 104.2, -6.4, -13.0), GRS), (flade(132.6, 139.0, -6.4, -12.8), FLI)]
EGNE = Polygon([vp(s, 14) for s in led(10, 158)] + [vp(s, -14) for s in led(10, 158)][::-1]).buffer(0)
FORTOV = ((3.9, 6.5), (-3.9, -6.2))
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
# collision outlines are kept off the pavements, so they can be ridden
def fri(HOUSES, vp, A0, A1, FORTOV, led, e=.5):                                                          # the 1 m grid blocks up to a metre in front of an outline, so the strip is cut e wider than the pavement, and thin walls and fences are pushed back by the same amount
    from shapely.affinity import translate
    st = unary_union([Polygon([vp(s, a) for s in led(A0, A1)] + [vp(s, c + math.copysign(e, c)) for s in led(A0, A1)][::-1]).buffer(0) for a, c in FORTOV]); SP = [(s, vp(s, 0)) for s in range(int(A0), int(A1) + 1)]
    for h in HOUSES:
        P = []
        for g in h.parts or []:
            if g.area < .02 or not g.intersects(st): P.append(g); continue
            d = g.difference(st); q = [x for x in getattr(d, 'geoms', [d]) if x.geom_type == 'Polygon' and x.area > .01]
            if not q or sum(x.area for x in q) < .25 * g.area:
                c = g.centroid; s, p = min(SP, key=lambda v: math.dist(v[1], (c.x, c.y))); m = min((1, -1), key=lambda k: math.dist(vp(s, 6 * k), (c.x, c.y))); w = vp(s, m * (e + .1)); q = [translate(g, w[0] - p[0], w[1] - p[1])]
            P += q
        h.parts = P or h.parts
fri(HOUSES, vp, A0, A1, FORTOV, led)
