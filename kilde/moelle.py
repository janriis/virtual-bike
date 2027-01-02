# Vandmoellestraede and its square, house by house: the white corner house Slotsgade 29-31A, the yellow half-timbered houses, Designa Koekken's tall brick house and glass pavilion;
# the square itself: granite setts, light bands, concrete benches, planting beds, floodlight masts and granite cubes. Seen on Street View September 2025 and from the air.
# Guessed: backs and yards, the bands on the north side of the square, the north side of the tall brick house.
# Everything is in map metres; vp(s, o) follows Vandmoellestraede from Slotsgade westwards.
import nybro, nbouley4, nbouley3, nbouley2, nbouley, toldbod, stengade, slotsport, sys, types
globals().update({k: v for k, v in vars(nbouley3).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(117); N = 'Vandmøllestræde '
JJ = sys.modules['jesjessen']; TV1 = sys.modules['tvaer']; NO = sys.modules['noerre']; E3 = sys.modules['engboul3']; TE = sys.modules['tesdorpf']; OB4 = sys.modules['oesterbrogade4']
V = [(-92.6, 271.8), (-106.0, 262.3), (-124.4, 256.0)]
S_ = [0]
for a, b_ in zip(V, V[1:]): S_.append(S_[-1] + math.dist(a, b_))
VS = S_[1:-1]
def vp(s, o):
    i = max(0, min(len(V) - 2, next((i for i in range(len(V) - 1) if s <= S_[i + 1]), len(V) - 2))); a, b = V[i], V[i + 1]; L = S_[i + 1] - S_[i]; u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); d = s - S_[i]
    return (a[0] + u[0] * d - u[1] * o, a[1] + u[1] * d + u[0] * o)
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
pt = vp; _om(JJ, 'pl mu stakit kv kl _P M skab lygte'); _om(TV1, 'hm'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx silh karnap busk plader sten_ bed'); _om(sys.modules['engboul2'], 'hoejre lister'); _om(sys.modules['solvej'], '_bil')
_om(E3, 'ccw rund rundvin pylon mod kube baenk sten paddehat staak lampe lw frit konsol'); _om(TE, 'liste brev'); _om(nbouley, 'led hek tvhek kant pille rundt sok trin kv_ port flade baand hv'); _om(nbouley2, 'hydrant he vd'); _om(nbouley3, 'ryk_ind')
BUND[0] = (.42, .41, .38); HK3, LYSG = (.062, .092, .026), (.072, .098, .030); HVID, SORT, GR33, KV33 = toldbod.HVID, toldbod.SORT, toldbod.GR33, toldbod.KV33; _om(toldbod, 'rude w33')
TILE = OTG
_om(toldbod, 'tom'); DL = lambda p, d: (p[0] + d[0], p[1] + d[1])
def plan_(h, R, z, c): R = R if Polygon(R).exterior.is_ccw else R[::-1]; h.lid(R, z, c, True)
def cc(R): return R if Polygon(R).exterior.is_ccw else R[::-1]

# ---- Slotsgade 29-31A: white two-storey corner house with a low grey roof
HV29, GTAG, SKYG = (.80, .80, .785), (.14, .135, .12), (.52, .52, .50); R = [(-104.3, 269.25), (-98.6, 271.6), (-98.7, 284.2), (-104.8, 284.2)]
h, F = rhx('Slotsgade 29-31A', R, 0, 5.1, HV29); s_, e, n_, w = F; [y.rect(0, y.L, 0, .28, (.60, .61, .62), .012) for y in F]
K1, K2 = (-101.5, 274.0), (-101.7, 284.45); o_ = .32; A, B_, C_, D_ = (-104.7, 268.75), (-98.2, 271.4), (-98.35, 284.45), (-105.1, 284.45)
h.slope([(*B_, 5.15), (*C_, 5.15), (*K2, 6.75), (*K1, 6.75)], GTAG); h.slope([(*A, 5.15), (*B_, 5.15), (*K1, 6.75), (*K1, 6.75)], GTAG); h.slope([(*D_, 5.15), (*A, 5.15), (*K1, 6.75), (*K2, 6.75)], GTAG); n_.poly([(0, 5.1), (n_.L, 5.1), (3.0, 6.7)], HV29, 0)
[(y.box(-.3, y.L + .3, 4.93, 5.13, (.62, .62, .61), .3, 0), y.box(-.34, y.L + .34, 5.08, 5.2, (.46, .47, .47), .42, .3)) for y in (s_, e)]
def v29(y, x, z0, z1, w, n=3): y.box(x - w / 2 - .08, x + w / 2 + .08, z0 - .09, z0, (.44, .45, .45), .09, 0); y.rect(x - w / 2 - .06, x + w / 2 + .06, z0 - .02, z1 + .06, (.36, .37, .38), .03); y.window(x, z0, z1, w, n, 1, HVID, .12, .05)
[v29(s_, x, z, z + 1.12, 1.55) for x in (2.6, 4.9) for z in (1.0, 3.4)]; [v29(e, x, z, z + 1.2, 1.65) for x in (2.75, 6.5) for z in (.95, 3.5)]; v29(e, 10.05, 3.5, 4.7, 1.7); [v29(e, x, 1.72, 2.2, .7, 1) for x in (9.6, 10.45)]
e.rect(11.35, 12.35, .05, 2.28, HVID, .05); e.rect(11.48, 12.22, .2, 2.16, (.60, .61, .61), .065); e.window(11.85, 1.05, 2.1, .62, 2, 3, HVID, .04, .07); e.box(11.2, 12.5, 0, .1, (.34, .33, .31), .5, 0); e.box(10.5, 11.1, .78, 1.2, (.74, .74, .73), .12, .0); e.label(10.8, 1.0, .5, .24, .13, '31A', '#23272a', '#f1f1ee')
[O4.ror(h, y.p(x, 0, .1)[:2], .045, 0, 5.0, (.62, .63, .63), 7) for y, x in ((s_, .15), (e, 8.85))]; s_.label(5.72, 2.28, .75, .12, .03, 'Vandmøllestræde', '#e9e9e4', '#2c2f33'); skorst(h, e, 2.6, 3.1, 6.2, 7.1, (.10, .10, .10), .55); e.box(.05, .2, 4.5, 4.66, (.08, .08, .085), .2, 0); slut(h)
plk('porten ved 31A', [(-99.0, 284.35), (-99.1, 285.3)], 1.95, (.16, .125, .10)); plk('den røde port', [(-99.15, 285.3), (-99.6, 286.05)], 2.0, (.30, .05, .045))

# ---- the yellow half-timbered houses on the north side of the square
GUL, GULB, BJ, PLG, ORD = (.72, .59, .29), (.76, .68, .44), (.045, .038, .032), (.60, .60, .57), (.42, .165, .070)
h, q, L, F = hm('de gule bindingsværkshuse', (-115.5, 264.55), (-104.3, 269.3), 7.3, 2.35, GUL); f, r, b, l = F; M = 5.75; f.rect(0, M, 0, 2.35, GULB, .006); sadel(h, q, 0, L, 0, 7.3, 2.35, 3.75, OTG, 's', GUL, .25); [y.rect(0, y.L, 0, .32, PLG, .02) for y in F]; rende(f, 2.3)
g = h.face(q(0, 7.3), q(0, 0)); tom(g, (.1, 1.9, 3.65, 5.4, 7.2), (1.15, 2.3), BJ, w=.15); [g.box(x - .07, x + .07, 2.3, 2.3 + (3.65 - abs(x - 3.65)) * .98, BJ, .03, 0) for x in (1.9, 3.65, 5.4)]; g.window(3.0, 2.75, 3.6, .8, 2, 2, HVID, .06, .05)
tom(f, (M + .08, 7.35, 8.55, 9.3, 10.2, 11.0, L - .08), (.36, 2.28), BJ, M, L, .13); f.box(M, L, 1.02, 1.12, BJ, .03, 0)
def vg(x, z0, z1, w, fr, n=2): f.box(x - w / 2 - .07, x + w / 2 + .07, z0 - .08, z0, (.40, .41, .41), .08, 0); f.window(x, z0, z1, w, n, 3, fr, .07, .05)
[vg(x, .88, 1.95, .78, HVID) for x in (1.45, 2.85)]; VGR = (.40, .42, .42); [vg(x, .75, 1.95, .82, VGR) for x in (6.7, 7.95, 9.75)]
f.rect(4.25, 5.1, .1, 2.12, HVID, .05); f.rect(4.34, 5.01, .2, 2.0, (.62, .63, .62), .06); f.window(4.67, 1.1, 1.9, .5, 2, 2, HVID, .04, .07); f.box(4.1, 5.25, 0, .12, (.30, .29, .27), .5, 0)
f.rect(10.25, 11.0, .1, 2.15, BJ, .045); f.rect(10.3, 10.95, .14, 2.05, ORD, .055); [f.rect(10.38 + .28 * i, 10.60 + .28 * i, .28 + .62 * j, .76 + .62 * j, tuple(.72 * v for v in ORD), .065) for i in (0, 1) for j in (0, 1)]; f.window(10.62, 1.5, 1.95, .5, 2, 1, BJ, .04, .065); f.box(10.1, 11.15, 0, .12, (.30, .29, .27), .5, 0)
gkv(h, f, 2.3, 3.0, 1.15, 1.25, .18, 1.9, HVID, (.50, .51, .50), .85, 3.15, 4.15, 2, 3, -.7, HVID, None, .08)                              # the little white dormer
u = [f.p(x, z, -(z - 2.35) * .96 + .05) for x, z in ((4.0, 3.2), (4.7, 3.2), (4.7, 3.95), (4.0, 3.95))]; h.quad(u, (.06, .075, .09))
# the wide timbered dormer with a shed roof
d0 = -.55; X0, X1, Z0, Z1 = 6.35, 9.35, 2.85, 4.55; p = lambda x, d: f.p(x, 0, d)[:2]; y = h.face(p(X0, d0), p(X1, d0)); y.rect(0, 3, Z0, Z1, GULB); [y.box(x - .06, x + .06, Z0, Z1, BJ, .03, 0) for x in (.06, .95, 2.05, 2.94)]; [y.box(0, 3, z - .06, z + .06, BJ, .03, 0) for z in (Z0 + .06, 3.5, Z1 - .06)]; y.window(1.5, 3.55, 4.4, 1.0, 2, 2, VGR, .06, .05)
for a, b_, xs in ((p(X0, -3.6), p(X0, d0), 0), (p(X1, d0), p(X1, -3.6), 1)): s = h.face(a, b_); s.poly([(0, 2.9), (s.L, 2.9), (s.L, Z1), (0, Z1 + .7)] if not xs else [(0, 2.9), (s.L, 2.9), (s.L, Z1 + .7), (0, Z1)], (.24, .17, .085), 0)
h.slope([(*p(X0 - .15, d0 + .25), Z1 - .02), (*p(X1 + .15, d0 + .25), Z1 - .02), (*p(X1 + .15, -3.65), Z1 + .92), (*p(X0 - .15, -3.65), Z1 + .92)], OTG)
gkv(h, f, 10.35, 3.0, .95, 1.1, .12, 1.8, (.40, .42, .43), (.30, .31, .32), .62, 3.2, 3.95, 2, 2, -.7, HVID, None, .08); skorst(h, f, 3.95, 3.65, 5.9, 6.95, B(.30, .125, .08), .6); skorst(h, f, 9.55, 3.65, 5.9, 7.15, (.66, .66, .64), .6)
slut(h); [kube('blomsterkasse %d' % i, q(x, -.45), .55, .34, (.40, .39, .36), (.10, .08, .05)) for i, x in enumerate((5.55, 9.5))]
plk('lågen mellem det røde og det gule hus', [(-117.2, 263.85), (-115.6, 264.5)], 1.85, (.19, .20, .13))

# ---- Designa Koekken: the tall brick house with its ornamental gable, and the black glass pavilion. x runs from the north end southwards
RB = B(.245, .088, .052); HVB, SKIF = (.74, .735, .715), (.155, .160, .165)
h, q, L, F = hm('Designa Køkken, det høje hus', (-86.0, 279.7), (-86.4, 264.6), 10.8, 7.1, RB); f, r, b, l = F; f.rect(0, L, 0, 3.72, HVB, .03); f.rect(0, L, 0, .16, (.10, .10, .105), .05); r.rect(2.3, r.L, 0, 7.1, (.80, .80, .79), .02); l.rect(0, l.L, 0, 3.3, (.44, .43, .41), .015)
sadel(h, q, 0, L, 0, 10.8, 7.1, 4.6, SKIF, 's', (.80, .80, .79), .12); [[y.rect(a, b_, .62 + .42 * i, .645 + .42 * i, (.50, .495, .48), .035) for i in range(7)] for y, a, b_ in ((f, 0, 1.95), (f, 13.5, L))]
[y.box(a, b_, z, z + .18, HVB, .05, 0) for z in (4.75, 6.1) for y, a, b_ in ((f, 0, L), (r, 0, 2.3))]; [y.box(a, b_, 6.72, 6.95, HVB, .12, 0) or y.box(a, b_, 6.95, 7.12, HVB, .24, 0) or [y.box(a + .1 + .3 * i, a + .24 + .3 * i, 6.55, 6.72, HVB, .12, 0) for i in range(int((b_ - a) / .3))] for y, a, b_ in ((f, 0, 6.75), (f, 11.75, L), (r, 0, 2.3))]
f.box(-.05, L + .05, 3.55, 3.78, HVB, .16, 0); f.box(5.15, 13.75, 2.62, 2.84, (.16, .135, .07), .42, 0)
def rud(x0, x1, z0, z1): f.rect(x0 - .07, x1 + .07, z0 - .07, z1 + .07, (.50, .51, .51), .05); f.rect(x0, x1, z0, z1, GLASS, .07)
rud(2.15, 3.85, .22, 3.05); [f.box(a, b_, .16, 2.62, HVB, .12, 0) for a, b_ in ((4.3, 5.25), (7.45, 7.95), (10.4, 10.9))]; rud(5.45, 7.25, .3, 2.45); rud(11.0, 13.25, .3, 2.45); rud(8.1, 8.5, .15, 2.45); rud(10.0, 10.3, .15, 2.45)
f.rect(8.6, 9.9, .1, 2.45, (.62, .63, .63), .06); [f.rect(a, a + .5, .25, 2.05, (.20, .24, .26), .075) for a in (8.7, 9.3)]; f.label(8.95, 1.62, .42, .12, .09, 'DESIGNA', '#e9e9e6', '#30383c'); rund(f, 10.15, .95, .15, (.55, .66, .62), .085)
for x, w, z1 in ((2.9, 1.6, 5.85), (6.45, 1.65, 6.05), (9.4, 1.7, 6.05), (12.4, 1.75, 6.05)): f.rect(x - w / 2 - .17, x + w / 2 + .17, 3.78, z1 + .2, HVB, .045); f.window(x, 3.92, z1, w, 3, 1, HVID, .09, .06); f.box(x - w / 2, x + w / 2, 5.28, 5.38, HVID, .1, .05)
# the ornamental gable over the third window
GX, g0, g1, TZ = 9.25, 6.75, 11.75, 10.7; y = f; y.poly([(g0, 7.1), (g1, 7.1), (GX, TZ)], RB, .06); [y.poly([(x0, z0), (x1, z1_), (x1, z1_ + .34), (x0, z0 + .34)], HVB, .12) for x0, z0, x1, z1_ in ((g0 - .2, 6.95, GX, TZ), (GX, TZ, g1 + .2, 6.95))]; [y.rect(GX - w, GX + w, z, z + .13, HVB, .075) for z, w in ((7.35, 2.15), (8.75, 1.15), (9.6, .6))]
for s in (1, -1): x0 = g0 - .2 if s > 0 else g1 + .2; h.slope([f.p(*(v)) for v in (((x0, 7.1, .12), (GX, TZ + .33, .12), (GX, TZ + .33, -4.2), (x0, 7.1, -.1)) if s < 0 else ((GX, TZ + .33, .12), (x0, 7.1, .12), (x0, 7.1, -.1), (GX, TZ + .33, -4.2)))], SKIF)
[(y.rect(GX + a - .36, GX + a + .36, 7.0, 7.95, HVB, .085), rund(y, GX + a, 7.95, .36, HVB, .085), y.rect(GX + a - .2, GX + a + .2, 7.15, 7.95, GLASS, .1), rund(y, GX + a, 7.95, .2, GLASS, .1)) for a in (-.36, .36)]; rund(y, GX, 9.2, .3, HVB, .09); rund(y, GX, 9.2, .19, RB, .1); O4.ror(h, f.p(GX, 0, .05)[:2], .025, TZ, TZ + 1.5, (.12, .12, .125), 6)
# the small dormer with a green copper spire
P = [f.p(x, 0, d)[:2] for x, d in ((5.4, -.35), (6.3, -.35), (6.3, -1.9), (5.4, -1.9))]; yy = h.face(P[0], P[1]); yy.rect(0, .9, 7.1, 8.05, HVB); yy.window(.45, 7.35, 7.95, .6, 2, 2, HVID, .05, .03); [h.face(a, b_).rect(0, math.dist(a, b_), 7.1, 8.05, (.56, .57, .56)) for a, b_ in ((P[3], P[0]), (P[1], P[2]))]
T = f.p(5.85, 0, -1.0)[:2]; [h.slope([(*a, 8.02), (*b_, 8.02), (*T, 9.5), (*T, 9.5)], (.20, .42, .33)) for a, b_ in zip(Z_, Z_[1:] + Z_[:1])] if (Z_ := cc([f.p(x, 0, d)[:2] for x, d in ((5.2, -.15), (6.5, -.15), (6.5, -2.0), (5.2, -2.0))])) else None
# the return on the south side: one window with a pediment
r.rect(.55, 1.75, 3.85, 5.9, HVB, .05); r.window(1.15, 4.0, 5.7, .75, 2, 2, HVID, .07, .06); r.poly([(.35, 5.95), (1.95, 5.95), (1.15, 6.45)], HVB, .1); [r.box(a, a + .8, 3.45, 4.1, (.62, .63, .63), .5, 0) for a in (.5, 1.5)]
[O4.ror(h, f.p(x, 0, .12)[:2], .05, 0, 6.7, (.50, .52, .53), 7) for x in (.3, 4.15, L - .25)]; [b.window(x, z, z + 1.5, 1.1, 2, 2, HVID, .08, .05) for x in (2, 5, 8, 11, 13.5) for z in (1.1, 4.3)]; slut(h)
h, q, L, F = hm('Designa Køkken, pavillonen', (-86.4, 264.55), (-86.5, 245.6), 9.4, 3.4, (.040, .042, .046)); f, r, b, l = F; LAM, BLK = (.050, .052, .056), (.022, .026, .034); plan_(h, [y.a for y in F], 3.05, (.66, .66, .65))
def front(y, x0, x1): y.box(x0, x1, 2.84, 3.45, BLK, .12, -.15); y.rect(x0, x1, 2.2, 2.84, LAM, .06); [y.rect(x0, x1, 2.24 + .1 * i, 2.265 + .1 * i, (.012, .012, .014), .07) for i in range(6)]
front(f, 0, L); front(r, 0, 4.85); BX = [.72, 2.6, 4.5, 6.45, 8.4, 10.35, 12.3, 14.2, 16.15, 18.1, L - .06]; f.rect(0, L, 0, .1, (.10, .10, .105), .04)
f.rect(.02, .7, .1, 2.2, (.66, .67, .67), .05); f.rect(.1, .62, .25, 2.08, (.14, .07, .075), .06); f.rect(.1, .62, .95, 1.03, (.62, .63, .63), .065)
[(f.rect(a + .05, c - .05, .12, 2.18, GLASS, .05), f.box(a - .05, a + .05, .05, 2.2, BLK, .1, 0)) for a, c in zip(BX, BX[1:])]; [(f.rect(a + .3, a + 1.3, .14, .95, (.16, .165, .17), .055)) for a in (BX[1], BX[8])]; f.box(L - .14, L, 0, 2.3, (.50, .51, .52), .12, 0)
[f.label(x, 3.15, 4.5, .46, .135, 'DESIGNA® KØKKEN', '#f4f4f2', '#161a22') for x in (4.1, 13.75)]; r.label(2.6, 3.15, 4.2, .42, .135, 'DESIGNA® KØKKEN', '#f4f4f2', '#161a22')
[(r.rect(a + .05, a + 1.45, .12, 2.18, GLASS, .05), r.box(a - .05, a + .05, .05, 2.2, BLK, .1, 0)) for a in (.2, 1.75, 3.3)]; BRT = (.115, .118, .120); r.rect(4.85, r.L, 0, 3.25, BRT, .03); [r.rect(4.85, r.L, .2 * i, .2 * i + .02, (.05, .05, .052), .04) for i in range(1, 16)]; r.rect(5.15, 5.95, .95, 1.5, (.05, .07, .10), .07); r.label(5.55, 1.25, .5, .42, .08, 'P', '#f4f4f4', '#2d7fc4'); b.rect(0, b.L, 0, 3.25, BRT, .03); slut(h)

# ---- the square: setts in rows, light granite bands
def fladen(n, R, z, c, rk=None, st=.3, ud=(.30, .29, .275), lod=0):                                           # a paved field with joints at right angles to rk
    h = ny(N + n); G_ = Polygon(R); plan_(h, R, z, c)
    if rk:
        a = math.radians(rk); u = (math.sin(a), math.cos(a)); w = (u[1], -u[0]); x0, y0, x1, y1 = G_.bounds; m = ((x0 + x1) / 2, (y0 + y1) / 2); D = 40; RR = random.Random(len(n))
        for i in range(int(-D / st), int(D / st)):
            A = (m[0] + u[0] * i * st, m[1] + u[1] * i * st); k = G_.intersection(LineString([(A[0] - w[0] * D, A[1] - w[1] * D), (A[0] + w[0] * D, A[1] + w[1] * D)]))
            for g in getattr(k, 'geoms', [k]):
                if g.geom_type != 'LineString' or g.length < .3: continue
                (ax, ay), (bx, by) = g.coords[0], g.coords[-1]; h.quad([(ax - u[0] * .016, ay - u[1] * .016, z + .006), (ax + u[0] * .016, ay + u[1] * .016, z + .006), (bx + u[0] * .016, by + u[1] * .016, z + .006), (bx - u[0] * .016, by - u[1] * .016, z + .006)][::-1], ud)
                if lod:
                    t = RR.uniform(0, lod)
                    while t < g.length - .1:
                        px, py = ax + (bx - ax) * t / g.length, ay + (by - ay) * t / g.length; e_ = .016; h.quad([(px - w[0] * e_, py - w[1] * e_, z + .006), (px + w[0] * e_, py + w[1] * e_, z + .006), (px + w[0] * e_ + u[0] * st, py + w[1] * e_ + u[1] * st, z + .006), (px - w[0] * e_ + u[0] * st, py - w[1] * e_ + u[1] * st, z + .006)], ud); t += lod * RR.uniform(.75, 1.25)
    h.parts = [Point(-104.2, 247.7).buffer(.02)]; slut(h); h.parts = []
PLADS = [(-100.0, 239.1), (-102.1, 238.9), (-104.5, 239.3), (-105.8, 240.7), (-107.4, 241.6), (-109.0, 243.6), (-110.4, 247.0), (-110.2, 251.0), (-108.4, 253.6), (-105.6, 255.8), (-102.0, 256.8), (-98.3, 257.3), (-98.1, 253.3), (-98.0, 249.4), (-98.8, 244.1)]
STOR = [(-100.0, 239.1), (-98.8, 244.1), (-98.0, 249.4), (-98.1, 253.3), (-98.3, 257.3), (-91.3, 257.6), (-91.2, 251.0), (-91.5, 246.6), (-93.6, 242.3), (-96.6, 239.8)]
LYS, BAAND = (.385, .37, .34), (.56, .545, .505)
fladen('pladsens lyse belægning', PLADS, .068, LYS, 8, .24, (.30, .288, .265)); fladen('de store brosten', STOR, .07, (.31, .305, .295), 8, .21, (.215, .21, .20), .26)
def baandet(n, a, b_, w=.34, z=.066, c=BAAND): d = mod(a, b_); m = (-d[1] * w / 2, d[0] * w / 2); fladen(n, [(a[0] + m[0], a[1] + m[1]), (a[0] - m[0], a[1] - m[1]), (b_[0] - m[0], b_[1] - m[1]), (b_[0] + m[0], b_[1] + m[1])], z, c)
SB = [((-89.7, 244.0), (-87.2, 225.6)), ((-91.1, 243.6), (-90.6, 226.5)), ((-92.5, 242.9), (-94.7, 225.3)), ((-93.5, 242.4), (-100.4, 227.5)), ((-95.0, 241.0), (-106.0, 225.4)), ((-96.6, 239.8), (-106.3, 231.3)), ((-98.6, 239.2), (-112.2, 235.4)), ((-98.3, 257.4), (-96.0, 268.0)), ((-102.0, 256.9), (-102.6, 265.9)), ((-105.6, 255.9), (-109.0, 263.3)), ((-108.5, 253.7), (-115.6, 260.0)), ((-91.3, 257.8), (-89.4, 263.3))]
[baandet('granitbånd %d' % i, a, b_) for i, (a, b_) in enumerate(SB)]
NORDF = [(-117.0, 262.2), (-115.4, 264.4), (-104.3, 269.1), (-98.55, 271.5), (-98.4, 276.0), (-96.9, 276.0), (-97.2, 269.6), (-103.5, 266.9)]; fladen('fortovet langs husene', NORDF, .085, (.53, .505, .44), 62, .22, (.38, .36, .31))
OSTF = [(-86.55, 245.6), (-86.35, 264.6), (-86.05, 279.6), (-88.6, 279.6), (-89.0, 264.6), (-88.9, 245.0), (-87.0, 242.0), (-79.0, 241.0), (-78.5, 243.3), (-84.8, 244.2)]; fladen('fortovet langs Designa', OSTF, .085, (.47, .465, .45), 0, .24, (.31, .305, .29))
BET, BETT = (.45, .435, .40), (.50, .485, .45)
def baenken(i, a, b_, z, w=.62, lag=0, tr=False):                                                                 # a bench of pale concrete slabs, some with slats on top
    h = ny(N + 'betonbænken %d' % i); d = mod(a, b_); m = (-d[1] * w / 2, d[0] * w / 2); K = lambda e, x=0: cc([(a[0] + m[0] * e - d[0] * x, a[1] + m[1] * e - d[1] * x), (a[0] - m[0] * e - d[0] * x, a[1] - m[1] * e - d[1] * x), (b_[0] - m[0] * e + d[0] * x, b_[1] - m[1] * e + d[1] * x), (b_[0] + m[0] * e + d[0] * x, b_[1] + m[1] * e + d[1] * x)])
    h.block(K(1), 0, z, BET, BETT); [[y.rect(0, y.L, zz, zz + .02, (.30, .29, .27), .008) for zz in [.25 * k for k in range(1, int(z / .25) + 1)]] for R_ in (K(1),) for y in [h.face(p, r_) for p, r_ in zip(R_, R_[1:] + R_[:1])]]
    if tr: n = int(math.dist(a, b_) / .085); [h.block(cc([(a[0] + d[0] * (.085 * k + e) + m[0] * s, a[1] + d[1] * (.085 * k + e) + m[1] * s) for e, s in ((.01, 1), (.065, 1), (.065, -1), (.01, -1))]), z, z + .05, (.155, .135, .115)) for k in range(n)]
    h.parts = [LineString([a, b_]).buffer(.1)]; slut(h)
BK = [((-99.9, 239.3), (-101.4, 239.5), .78, 1.0, False), ((-101.9, 239.1), (-104.2, 239.5), .6, .7, False), ((-104.6, 240.0), (-105.4, 240.9), .5, .65, False), ((-106.2, 241.7), (-107.5, 241.8), .5, .65, False), ((-107.9, 242.6), (-108.8, 243.9), .45, .65, False), ((-111.9, 246.6), (-108.6, 245.6), .32, .8, False), ((-112.4, 249.0), (-108.8, 248.5), .45, .9, False), ((-111.9, 251.4), (-109.3, 250.7), .32, .8, False),
      ((-98.9, 256.8), (-101.2, 256.2), .42, .7, False), ((-101.5, 256.0), (-103.1, 255.7), .62, .8, False), ((-103.5, 255.0), (-105.9, 254.6), .45, .65, False), ((-106.3, 254.2), (-107.4, 252.5), .45, .65, False), ((-90.9, 251.2), (-90.6, 249.3), .44, .75, True), ((-91.2, 248.8), (-91.1, 246.9), .46, .7, True), ((-90.7, 246.6), (-90.4, 244.0), .22, 1.3, False), ((-90.0, 252.5), (-89.9, 249.8), .2, .8, False), ((-91.0, 254.6), (-90.9, 252.0), .3, .7, False)]
[baenken(i, *a) for i, a in enumerate(BK)]
GRAN = (.46, .445, .41)
def terning(n, p, w, z, fri=False): h = ny(N + n); h.block([(p[0] - w / 2, p[1] - w / 2), (p[0] + w / 2, p[1] - w / 2), (p[0] + w / 2, p[1] + w / 2), (p[0] - w / 2, p[1] + w / 2)], 0, z, GRAN, (.56, .545, .51)); y = h.face((p[0] - w / 2, p[1] - w / 2), (p[0] + w / 2, p[1] - w / 2)); y.rect(w * .3, w * .7, z - .22, z - .14, (.50, .28, .05), .01) if z > .8 else None; h.parts = [Point(p).buffer(.05)]; slut(h); h.parts = [] if fri else h.parts
TR = [(-99.8, 237.4, .4, .95, 0), (-102.1, 235.8, .4, .9, 0), (-88.9, 239.8, .38, .95, 0), (-88.6, 242.9, .48, .9, 0), (-86.4, 239.4, .42, .5, 0), (-86.5, 241.5, .42, .55, 0), (-96.2, 262.3, .36, 1.0, 0), (-96.3, 265.6, .36, .6, 1), (-98.6, 263.7, .36, .45, 0), (-98.5, 266.7, .36, .5, 1), (-96.0, 267.7, .4, .6, 1), (-91.1, 260.8, .3, .95, 0), (-89.5, 262.3, .34, .5, 0), (-90.3, 263.3, .4, .6, 0), (-90.6, 268.2, .3, 1.1, 0), (-106.5, 267.1, .4, .45, 0), (-119.5, 245.7, .4, .5, 0), (-119.9, 257.0, .32, .95, 0), (-119.6, 260.0, .32, .5, 0), (-118.3, 258.2, .32, .6, 0)]
[terning('granitterningen %d' % i, (x, y), w, z, bool(fr)) for i, (x, y, w, z, fr) in enumerate(TR)]
def mast(i, p, v):                                                                                               # grey mast with four floodlights
    h = ny(N + 'lysmasten %d' % i); c = (.46, .48, .50); O4.ror(h, p, .085, 0, 4.5, c, 10); O4.ror(h, p, .06, 4.5, 9.2, c, 8)
    for k, (z, a) in enumerate(((8.7, v), (8.2, v + 100), (7.6, v + 40), (6.9, v + 190))):
        a = math.radians(a); d = (math.sin(a), math.cos(a)); s = (d[1], -d[0]); K = lambda e, o: (p[0] + d[0] * e + s[0] * o, p[1] + d[1] * e + s[1] * o); h.block(cc([K(0, -.03), K(.28, -.03), K(.28, .03), K(0, .03)]), z + .1, z + .16, c); h.block(cc([K(.2, -.14), K(.58, -.17), K(.58, .17), K(.2, .14)]), z - .17, z + .14, (.30, .315, .33), (.36, .375, .39)); h.face(K(.58, .15), K(.58, -.15)).rect(.03, .27, z - .13, z + .1, (.72, .72, .68), .01)
    h.parts = [Point(p).buffer(.06)]; slut(h)
[mast(i, p, v) for i, (p, v) in enumerate((((-104.6, 235.4), 20), ((-88.0, 241.0), 250), ((-114.2, 250.2), 90), ((-97.4, 263.9), 200), ((-110.1, 222.9), 30)))]
h = ny(N + 'affaldsspanden'); p = (-97.5, 265.2); O4.ror(h, p, .27, 0, .95, (.50, .52, .53), 14); [O4.ror(h, p, .285, z, z + .05, (.36, .38, .39), 14) for z in (.06, .78)]; h.lid(cc([(p[0] + .24 * math.cos(i * .785), p[1] + .24 * math.sin(i * .785)) for i in range(8)]), .955, (.05, .05, .052), True); h.parts = [Point(-97.4, 264.2).buffer(.05)]; slut(h)
h = ny(N + 'infotavlen'); A, Z = (-102.4, 259.5), (-101.2, 258.9); RBR = (.24, .075, .045); [O4.ror(h, k, .05, 0, 2.0, RBR, 8) for k in (A, Z)]
for y in (h.face(A, Z), h.face(Z, A)): y.rect(0, y.L, .75, 1.98, RBR, .04); y.rect(.1, y.L - .1, .85, 1.88, (.50, .53, .50), .05); y.rect(.2, y.L - .2, 1.25, 1.75, (.33, .42, .36), .055); y.label(y.L / 2, 1.05, .9, .14, .06, 'Nykøbing Falster', '#f2f2ee', '#7c8480')
h.parts = [LineString([A, Z]).buffer(.05)]; slut(h)
def ensr(i, A, Z, zone):
    h = ny(N + 'ensrettet-skiltet %d' % i); [O4.ror(h, k, .032, 0, zz, (.52, .53, .54), 7) for k, zz in ((A, 2.6), (Z, 1.25 if not zone else 2.9))]
    for y in (h.face(A, Z), h.face(Z, A)): y.rect(-.03, y.L + .03, .62, 1.22, (.015, .11, .42), .04); y.label(y.L / 2, 1.06, y.L - .1, .24, .05, 'Ensrettet', '#1c2430', '#f2f2f0'); y.label(y.L / 2, .76, y.L * .75, .16, .05, 'undtaget', '#f2f2f0', '#0f4fa8')
    d = mod(A, Z)
    for s in (1, -1): a, b_ = [(A[0] + d[0] * .26 * e * s - d[1] * .045 * -s, A[1] + d[1] * .26 * e * s + d[0] * .045 * -s) for e in (-1, 1)]; y = h.face(a, b_); y.rect(0, y.L, 2.0, 2.58, (.66, .67, .67), 0); y.poly([(.04, 2.06), (.1, 2.03), (y.L - .04, 2.52), (y.L - .1, 2.55)], (.20, .21, .22), .01); y.label(y.L / 2, 2.08, .32, .1, .012, 'Zone', '#4a4c4e', '#b9bbbb')
    if zone:
        for s in (1, -1): a, b_ = [(Z[0] + d[0] * .24 * e * s - d[1] * .045 * -s, Z[1] + d[1] * .24 * e * s + d[0] * .045 * -s) for e in (-1, 1)]; y = h.face(a, b_); y.rect(0, y.L, 2.1, 2.88, (.70, .71, .71), 0); y.label(y.L / 2, 2.62, .38, .42, .012, 'P', '#f4f4f4', '#10489c'); y.label(y.L / 2, 2.24, .34, .14, .012, 'Zone', '#1e2a38', '#e6e7e6')
    h.parts = [Point(k).buffer(.04) for k in (A, Z)]; slut(h)
ensr(0, (-95.9, 272.4), (-96.9, 272.1), False); ensr(1, (-89.9, 273.2), (-89.3, 272.5), True)
# ---- the planting beds: a round one with a thin tree, tall grasses along the edges
h = ny(N + 'det runde bed'); C = (-104.1, 247.6); CR = [(C[0] + 2.35 * math.cos(i * math.pi / 12), C[1] + 2.1 * math.sin(i * math.pi / 12)) for i in range(24)]; h.block(CR, 0, .17, (.23, .10, .055), (.09, .065, .04)); h.parts = [Point(C).buffer(1.6)]; slut(h)
GR1, GR2, GR3, STR = (.105, .125, .045), (.150, .150, .060), (.075, .095, .040), (.42, .34, .19)
def graes(n, p, r, z, c, s, k=60):                                                                            # a tuft of tall grass: thin blades leaning outwards
    h = ny(N + n); Q_ = random.Random(s)
    for i in range(k): a = Q_.uniform(0, 6.283); e = r * .45 * Q_.random() ** .5; b0 = (p[0] + e * math.cos(a), p[1] + e * math.sin(a)); zz = z * Q_.uniform(.65, 1.1); t = r * Q_.uniform(.1, .5); T_ = (b0[0] + t * math.cos(a), b0[1] + t * math.sin(a)); w = .016; v = Q_.uniform(0, 3.14); m = (w * math.cos(v), w * math.sin(v)); cc_ = tuple(x * Q_.uniform(.75, 1.25) for x in c); u = [(b0[0] - m[0], b0[1] - m[1], .1), (b0[0] + m[0], b0[1] + m[1], .1), (T_[0] + m[0] * .25, T_[1] + m[1] * .25, zz), (T_[0] - m[0] * .25, T_[1] - m[1] * .25, zz)]; h.quad(u, cc_); h.quad(u[::-1], cc_)
    h.parts = [Point(p).buffer(.3)]; slut(h)
[busk('det runde bed, busk %d' % i, (C[0] + r * math.cos(a), C[1] + r * .9 * math.sin(a)), w, z, c, 17350 + i) for i, (r, a, w, z, c) in enumerate(((1.35, .2, 1.3, .75, GR1), (1.3, 1.25, 1.2, .85, GR2), (1.35, 2.3, 1.3, .7, GR3), (1.3, 3.3, 1.2, .8, GR2), (1.35, 4.4, 1.3, .7, GR1), (1.3, 5.4, 1.2, .75, GR3)))]; [graes('det runde bed, græs %d' % i, (C[0] + 1.2 * math.cos(a), C[1] + 1.1 * math.sin(a)), .9, 1.05, STR, 300 + i, 90) for i, a in enumerate((.7, 2.8, 4.9))]
BED = [('nordbedet', (-103.4, 257.9), 1.9, 1.15, GR2), ('nordbedet', (-101.5, 258.0), 1.4, .8, GR1), ('nordbedet', (-99.6, 258.0), 1.5, .85, (.14, .10, .05)), ('nordbedet', (-105.3, 257.5), 1.6, .9, GR2), ('nordvest', (-107.6, 256.8), 1.6, .8, GR3), ('nordvest', (-109.6, 255.6), 1.5, .7, GR1), ('nordvest', (-111.3, 254.6), 1.6, .95, GR3), ('vestbedet', (-112.3, 244.9), 1.5, .9, GR2), ('vestbedet', (-110.9, 243.8), 1.4, .7, GR1), ('sydbedet', (-107.3, 239.8), 1.5, .95, GR2), ('sydbedet', (-105.9, 238.6), 1.4, .8, (.12, .11, .06))]
[busk('%s, busk %d' % (n, i), p, w, z, c, 17360 + i) for i, (n, p, w, z, c) in enumerate(BED)]; [graes('strågræs %d' % i, p, 1.0, z, STR, 320 + i, 170) for i, (p, z) in enumerate((((-98.5, 257.9), 1.6), ((-102.5, 258.4), 1.3), ((-106.4, 257.4), 1.2), ((-111.6, 245.6), 1.3), ((-109.9, 243.0), 1.1), ((-106.6, 239.2), 1.5), ((-104.6, 238.3), 1.2)))]
def jord(n, R): h = ny(N + n); h.block(cc(R), 0, .12, (.23, .10, .055), (.095, .07, .045)); h.parts = [Point(Polygon(R).representative_point()).buffer(.02)]; slut(h)
jord('nordbedet, jord', [(-98.0, 257.3), (-98.0, 258.8), (-103.5, 259.0), (-106.2, 258.6), (-112.3, 255.4), (-111.4, 253.8), (-108.5, 254.3), (-105.6, 256.1), (-102.0, 257.1)]); jord('vestbedet, jord', [(-113.2, 245.5), (-112.4, 244.0), (-110.2, 242.8), (-109.4, 244.0), (-110.9, 246.0), (-112.6, 246.1)]); jord('sydbedet, jord', [(-103.8, 238.6), (-104.0, 237.7), (-106.4, 237.9), (-108.3, 239.6), (-107.7, 240.9), (-106.2, 240.3), (-105.0, 238.9)])

# ---- cars, trees, areas
def bil(i, x, y, v): return (x, y, math.radians(v), 8611 + i * 977)
CARS = [bil(480, -110.8, 264.3, 66), bil(481, -89.9, 276.6, 0), bil(482, -82.4, 243.2, 82)]
TREES = {}; NYTRAE = [(-104.1, 247.6, .5), (-109.9, 255.0, .95)]; ART = [(-104.1, 247.6, 0, 0), (-109.9, 255.0, 0, 0)]; SKILTE = []; STRIBER = []; KLASSE = {34941952: 17, 112506056: 17, 159074947: 17, 666318177: 17}
OSM = (615805403,); CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]; LAWNS = []
PAVED = [(Polygon([(-114.5, 217.2), (-121.5, 243.6), (-126.5, 256.0), (-116.8, 264.0), (-98.0, 272.5), (-86.0, 272.5), (-86.0, 245.3), (-75.0, 244.0), (-75.0, 231.5), (-81.9, 225.1)]), (84, 83, 82)), (Polygon([(-113.0, 285.0), (-105.0, 285.0), (-105.0, 274.0), (-113.0, 272.5)]), (120, 116, 108))]
EGNE = Polygon([(-120, 232), (-84, 232), (-84, 280), (-98, 280), (-118, 266)])
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
