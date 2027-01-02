# Slotsporten and Sjaellandsgade, house by house: the gate house Slotsgade 37-39 with its passage, Nielsen & Roenne's red hall and workshops, the brown flats no. 7 (north side), the yellow garden walls;
# the fish shop Anne's Fisk, the white flats by the water, the harbour huts and the angled parking. Seen on Street View September 2025 and from the air.
# Guessed: backs, courtyards, the west half of the white flats, the inside of the workshops, the huts behind the fish shop.
# Slotsporten is written in map metres; vp(s, o) belongs to Sjaellandsgade: metres from Slotsporten northwards, o > 0 = WEST (the water).
import nybro, nbouley4, nbouley3, nbouley2, nbouley, toldbod, stengade, sys, types
globals().update({k: v for k, v in vars(nbouley3).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(115); N = 'Slotsporten '
JJ = sys.modules['jesjessen']; TV1 = sys.modules['tvaer']; NO = sys.modules['noerre']; E3 = sys.modules['engboul3']; TE = sys.modules['tesdorpf']; OB4 = sys.modules['oesterbrogade4']
V = [(-232.7, 373.3), (-239.8, 399.8), (-246.7, 423.1), (-254.7, 448.0)]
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
def plan_(h, R, z, c): R = R if Polygon(R).exterior.is_ccw else R[::-1]; h.lid(R, z, c, True)
def loft(h, R, z, c): R = R if Polygon(R).exterior.is_ccw else R[::-1]; h.lid(R[::-1], z, c, True)                   # seen from below
def riller(y, x0, x1, z0, z1, c, st=.22): y.rect(x0, x1, z0, z1, c, .02); [y.box(x0 + st * i, x0 + st * i + st * .45, z0, z1, tuple(.86 * v for v in c), .045, .02) for i in range(int((x1 - x0) / st))]      # corrugated sheet

# ---- the gate house: Slotsgade 37 in red brick over the passage, no. 39 in grey render. q(x, d): x northwards along Slotsgade, d westwards
RG = B(.212, .088, .056); RGM = B(.165, .070, .046); STB = (.50, .485, .45); BLG = (.50, .54, .60); LGR = (.60, .61, .63); G0, G1, LL = 11.3, 19.3, 27.8
h, q, L, F = hm('porthuset, Slotsgade 37', (-96.9, 355.3), (-95.95, 374.58), 10.0, .05, RG); h.parts = []; f = F[0]; L = f.L; EV = 7.9
S = mur(h, q, 0, G0, 0, 10, 0, EV, RG); h.parts = [Polygon([q(0, 0), q(G0, 0), q(G0, 10), q(0, 10)])]; O_ = mur(h, q, G0, L, 0, 10, 4.0, EV, RG); g, r_ = O_[0], O_[2]
loft(h, [q(G0, 0), q(L, 0), q(L, 10), q(G0, 10)], 4.0, (.40, .385, .35)); [y.box(0, y.L, 3.82, 4.28, STB, .05, -.3) for y in (g, r_)]
for d in (.35, 3.45, 6.55, 9.65):
    [(h.block(ccw([q(x - .3, d - .3), q(x + .3, d - .3), q(x + .3, d + .3), q(x - .3, d + .3)]), .75, 3.7, RG), h.block(ccw([q(x - .36, d - .36), q(x + .36, d - .36), q(x + .36, d + .36), q(x - .36, d + .36)]), 0, .75, STB), h.block(ccw([q(x - .42, d - .42), q(x + .42, d - .42), q(x + .42, d + .42), q(x - .42, d + .42)]), 3.7, 3.86, STB), h.parts.append(Polygon([q(x - .1, d - .1), q(x + .1, d - .1), q(x + .1, d + .1), q(x - .1, d + .1)]))) for x in (12.9, 17.7)]
    h.block(ccw([q(G0, d - .18), q(L, d - .18), q(L, d + .18), q(G0, d + .18)]), 3.72, 4.0, (.44, .425, .39))
S[1].rect(0, S[1].L, 0, .8, STB, .03)
VG = lambda y, x, z0, z1, w, nx=2, nz=3: (y.window(x, z0, z1, w, nx, nz, HVID, .08, .05), y.box(x - w / 2 - .1, x + w / 2 + .1, z0 - .12, z0, (.17, .07, .045), .06, 0), y.rect(x - w / 2 - .1, x + w / 2 + .1, z1, z1 + .24, RGM, .012))
[VG(f, x, 5.15, 6.8, 1.1) for x in (1.8, 4.2, 8.7, 10.9, 13.3, 15.9, 18.2)]; [VG(f, x, 2.05, 3.7, 1.1) for x in (1.8, 4.1, 8.7)]
f.rect(0, 9.9, 0, 1.25, (.27, .255, .23), .05); [f.rect(.1 + .47 * (i % 20) + .1 * ((i // 20) % 2), .46 + .47 * (i % 20) + .1 * ((i // 20) % 2), .05 + .4 * (i // 20), .4 + .4 * (i // 20), random.Random(i).choice(((.33, .31, .28), (.24, .225, .21), (.30, .26, .22))), .065) for i in range(60)]
doer(f, 6.4, 1.2, 3.45, 1.15, (.09, .20, .36), .05, True); [f.box(5.6 - .0, 7.2, 0, 1.2 - .2 * i, STENC, .5 + .28 * i, 0) for i in range(6)]; [railing(h, f.p(x, 0, .5)[:2], f.p(x, 0, 1.9)[:2], .9, 1.9, (.05, .05, .052), .16) for x in (5.6, 7.2)]
[f.box(a, a + .16, 7.45, 7.66, RG, .1, 0) for a in [.1 + .36 * i for i in range(53)]]; f.box(-.05, L, 7.66, 7.9, (.34, .17, .11), .16, 0)
sadel(h, q, 0, L, 0, 10, EV, 4.1, TILE, 's', RG, .25); rende(f, EV); rende(r_, EV)
def smaa(y, x, z, w=1.15, hh=1.15, back=2.2, o=-1.2, c=(.33, .35, .36)): gkv(h, y, x, z, w, hh, .22, back, c, GRTG, w - .3, z + .15, z + hh - .08, 2, 2, o, HVID, c, .1)
smaa(f, 14.5, 9.0); [smaa(r_, r_.L - x, 9.0) for x in (2.4, 5.0, 7.3)]                                         # r_ runs from the north end southwards, seen from Slotsporten
RW = lambda y: 374.6 - y                                                                                      # place on the back wall of the passage storey from map y
VG(r_, RW(374.05), 5.1, 6.5, .85); r_.window(RW(373.1), 5.5, 5.95, .35, 2, 2, HVID, .05, .05); VG(r_, RW(371.4), 4.95, 6.55, 1.35, 2, 2); VG(r_, RW(368.5), 4.98, 6.5, .95, 2, 3)
r_.label(RW(371.3), 4.05, .4, .16, .07, '37', '#2c3036', '#c9c6bc')
# the balcony in the corner towards no. 39: black boards on a concrete slab
r_.box(-.55, 1.75, 3.98, 4.2, (.42, .41, .39), 1.5, 0); u = [r_.p(-.55, 3.98, 0), r_.p(1.75, 3.98, 0), r_.p(1.75, 3.98, 1.5), r_.p(-.55, 3.98, 1.5)]; h.quad(u, (.36, .35, .33)); h.quad(u[::-1], (.36, .35, .33))
P = [r_.p(x, 0, d)[:2] for x, d in ((-.55, 0), (-.55, 1.5), (1.75, 1.5), (1.75, 0))]
for a, b_ in zip(P, P[1:]):
    for y in (h.face(a, b_), h.face(b_, a)): y.rect(0, y.L, 4.2, 5.2, (.022, .023, .025), .02); [y.rect(.12 * i, .12 * i + .015, 4.2, 5.2, (.008, .008, .009), .03) for i in range(1, int(y.L / .12))]
slut(h)
# wing of no. 37 along Slotsporten, turned west, hipped roof
h, q, L, F = hm('porthuset, sidefløjen', (-106.1, 365.35), (-112.2, 365.6), 11.2, EV, RG); n_, w_, s_, e_ = F; sok(F, .55, (.33, .23, .18)); valm(h, q, -2.5, L, 0, 11.2, EV, 4.0, TILE, .3); [y.box(0, y.L, 7.68, 7.9, (.34, .17, .11), .14, 0) for y in F]
W3 = ((.45, .5), (1.55, .8), (3.05, 1.15), (4.7, 1.0))                                                       # windows, measured from the corner at the passage
for y in (n_,):
    for x, w in W3: X = y.L - x if y.p(0, 0, 0)[0] > y.p(y.L, 0, 0)[0] else x; VG(y, X, 1.65, 3.35, w); VG(y, X, 5.0, 6.7, w); y.window(X, .25, .8, max(.5, w - .15), 2, 1, (.05, .07, .06), .05, .05); y.rect(X - w / 2 - .08, X + w / 2 + .08, .8, 1.05, RGM, .035)
[(VG(w_, x, 5.0, 6.6, 1.0), VG(w_, x, 1.7, 3.3, 1.0)) for x in (1.8, 4.6, 7.2, 9.6)]; [VG(s_, x, 5.0, 6.6, 1.0) for x in (1.6, 4.4)]
smaa(w_, 4.0, 8.9, 1.9, 1.3, 2.4, -1.0, HVID); skorst(h, w_, 3.4, 5.2, 11.0, 12.9, RG, .7); slut(h)
h, F = rhx('porthuset, den lave havestue', [(-118.4, 359.2), (-118.4, 356.7), (-116.8, 354.6), (-112.3, 354.5), (-112.3, 361.0), (-116.5, 361.0)], 0, 2.9, KV33); R = [y.a for y in F]
[(y.window(y.L / 2, .8, 2.3, max(.5, y.L - .7), max(1, round(y.L / .9)), 1, HVID, .07, .05), y.box(0, y.L, 2.75, 2.95, (.30, .31, .32), .2, 0)) for y in F if y.L > 1.2]
t_ = (-115.2, 357.8); [h.slope([(*a, 2.92), (*b_, 2.92), (*t_, 4.1), (*t_, 4.1)], (.20, .205, .21)) for a, b_ in zip(R, R[1:] + R[:1])]; slut(h)
# no. 39: grey render, its own roof, mansard towards the yard, the low entrance with the striped door
h, q, L, F = hm('porthuset, Slotsgade 39', (-95.95, 374.6), (-95.6, 383.05), 10.0, 8.05, LGR); f, r, b, l = F; b.rect(0, b.L, 0, 8.05, BLG, .01); f.rect(0, L, 0, .75, (.10, .105, .11), .03); f.box(-.03, L + .03, 7.75, 8.08, (.68, .68, .67), .22, 0); f.box(0, L, 4.25, 4.45, (.68, .68, .67), .07, 0); f.box(0, L, 4.85, 4.95, (.68, .68, .67), .05, 0)
FV = lambda y, x, z0, z1, w, nx=2, nz=3: (y.window(x, z0, z1, w, nx, nz, HVID, .08, .05), y.box(x - w / 2 - .12, x + w / 2 + .12, z0 - .14, z0, (.66, .66, .65), .07, 0))
for x in (.95, 3.35, 5.5, 7.5): FV(f, x, 2.05, 3.85, 1.15); FV(f, x, 5.2, 7.05, 1.15); f.window(x, .2, .65, .8, 2, 1, HVID, .05, .05)
sadel(h, q, 0, L, 0, 10, 8.05, 3.95, TILE, 's', LGR, .2); smaa(f, 6.5, 9.0, 1.45, 1.35, 2.2, -1.1, HVID); smaa(f, 1.9, 9.0, 1.45, 1.35, 2.2, -1.1, HVID); rende(f, 8.0); rende(b, 8.0); skorst(h, f, 8.0, 5, 11.6, 13.2, RG, .6)
BY = lambda y: 383.05 - y                                                                                    # back wall runs from north to south
[FV(b, BY(y), 5.1, 6.6, w) for y, w in ((376.3, .95), (378.4, .95), (380.9, .95))]; FV(b, BY(380.0), 1.9, 2.9, 1.0, 2, 1)
K_ = mur(h, q, .3, L - .3, 8.9, 9.6, 8.1, 9.75, KV33); h.lid([q(.2, 6.3), q(L - .2, 6.3), q(L - .2, 9.75), q(.2, 9.75)][::1] if Polygon([q(.2, 6.3), q(L - .2, 6.3), q(L - .2, 9.75), q(.2, 9.75)]).exterior.is_ccw else [q(.2, 6.3), q(L - .2, 6.3), q(L - .2, 9.75), q(.2, 9.75)][::-1], 9.8, FELT, True)
[K_[2].window(x, 8.45, 9.6, 1.5, 2, 2, HVID, .08, .05) for x in (1.3, 3.9, 6.5)]; slut(h)
h, F = rhx('porthuset, den lave indgang', [(-107.2, 375.35), (-106.0, 375.3), (-106.0, 383.0), (-107.9, 383.0), (-107.9, 377.15)], 0, 3.05, BLG); f = F[0]; d_ = F[4]; plan_(h, [y.a for y in F], 4.05, (.46, .48, .50))
for y in F: y.rect(0, y.L, 3.05, 4.05, (.54, .58, .63)); [y.box(.25 * i, .25 * i + .03, 3.05, 4.05, (.44, .48, .53), .03, 0) for i in range(1, int(y.L / .25))]; y.rect(0, y.L, 0, .25, (.06, .065, .07), .03); y.box(0, y.L, 4.0, 4.1, (.40, .42, .44), .06, 0)
x = d_.L / 2; d_.rect(x - .62, x + .62, .45, 2.95, (.16, .17, .18), .03); d_.rect(x - .5, x + .5, .45, 2.5, HVID, .06); [d_.rect(x - .4 + .19 * i, x - .31 + .19 * i, .75, 2.3, (.05, .055, .06), .07) for i in range(5)]; d_.window(x, 2.55, 2.9, 1.0, 1, 1, (.20, .21, .22), .05, .06); [d_.box(x - .95, x + .95, 0, .42 - .2 * i, (.055, .058, .062), .45 + .35 * i, 0) for i in range(2)]; slut(h)
# grey concrete-panel fence round the small yard, standing north to the container
def panel(n, C, z=2.35, c=(.50, .53, .58)):
    h = ny(N + n)
    for a, b_ in zip(C, C[1:]):
        m = max(1, round(math.dist(a, b_) / 2.1))
        for y in (h.face(a, b_), h.face(b_, a)): y.rect(0, y.L, 0, z, c, .03); [y.box(0, y.L, .39 * i - .015, .39 * i + .015, tuple(.62 * v for v in c), .035, .02) for i in range(1, 6)]; [y.box(y.L * i / m - .07, y.L * i / m + .07, 0, z + .06, tuple(1.08 * v for v in c), .07, 0) for i in range(m + 1)]; y.rect(0, y.L, 0, .12, (.08, .085, .09), .04)
    h.parts = [LineString(C).buffer(.09)]; slut(h)
panel('betonhegnet', [(-107.95, 377.2), (-111.2, 378.3), (-111.0, 398.2)])
h, q, L, F = hm('containeren', (-111.3, 399.1), (-105.2, 399.3), 2.45, 2.6, (.34, .33, .32)); plan_(h, [y.a for y in F], 2.61, (.30, .29, .28)); [riller(y, 0, y.L, .12, 2.5, ((.36, .345, .33), (.31, .135, .095), (.36, .345, .33), (.20, .24, .28))[i], .3) for i, y in enumerate(F)]; slut(h)
h = ny(N + 'affaldsspande ved containeren')
[(h.block(ccw([(x, 397.9), (x + .58, 397.9), (x + .58, 398.6), (x, 398.6)]), .05, 1.02, (.030, .050, .036)), h.block(ccw([(x - .02, 397.85), (x + .6, 397.85), (x + .6, 398.65), (x - .02, 398.65)]), 1.02, 1.1, (.028, .045, .033))) for x in [-110.3 + .74 * i for i in range(6)]]; h.parts = [Polygon([(-110.3, 397.9), (-105.9, 397.9), (-105.9, 398.6), (-110.3, 398.6)])]; slut(h)

# ---- Nielsen & Roenne: the red hall on the street with the workshop doors in its east gable, the low blue-white front, grey halls behind, the white office with a tiled roof
HV, RK, GRS, FIB = (.70, .70, .70), (.36, .125, .104), (.095, .10, .11), (.33, .32, .295); BLB = (.20, .28, .43); BLP = (.44, .53, .68)
h, q, L, F = hm('Nielsen & Rønne, den røde hal', (-173.0, 379.75), (-150.7, 378.75), 16.3, 5.65, HV); f, r, b, l = F; f.rect(0, L, 0, .62, GRS, .03); riller(f, 0, L, 2.2, 4.25, RK, .25); [f.box(a, b_, z, z + .03, (.58, .58, .58), .025, .02) for z in (1.0, 1.4, 1.8) for a, b_ in ((0, L),)]
M4 = L / 4
for i in range(4): [f.window(M4 * i + .55 + .675 * k, 4.38, 5.42, .64, 1, 1, (.60, .60, .60), .05, .05) for k in range(8)]
f.box(-.05, L + .05, 5.45, 5.85, (.76, .755, .735), .35, 0); riller(r, 0, 2.0, 2.2, 4.25, RK, .25) if False else None
sadel(h, q, 0, L, 0, 16.3, 5.75, .55, (.085, .09, .10), 's', BLB, .3); [h.block(ccw([q(a, d), q(a + 2.6, d), q(a + 2.6, d + 1.5), q(a, d + 1.5)]), 5.9, 6.42, (.74, .75, .76), (.78, .80, .82)) for a in (2.0, 7.4, 12.9, 18.0) for d in (3.3, 11.3)]
r.rect(0, r.L, 0, 5.75, BLP, .02); r.rect(0, r.L, 4.5, 5.75, BLB, .03); r.rect(3.0, 4.9, 4.9, 5.7, (.22, .085, .05), .035)
for a, b_ in ((.5, 3.6), (4.0, 10.4), (10.9, 14.1)):
    r.rect(a, b_, .05, 4.4, (.40, .41, .41), .04); n_z, n_x = 9, max(3, round((b_ - a) / .75))
    for i in range(1, 7): [r.rect(a + (b_ - a) * k / n_x + .07, a + (b_ - a) * (k + 1) / n_x - .07, .05 + .49 * (i + 1) + .05, .05 + .49 * (i + 2) - .07, (.10, .115, .13), .06) for k in range(n_x)]
    [r.box(a, b_, .05 + .49 * i - .012, .05 + .49 * i + .012, (.27, .28, .28), .05, .03) for i in range(1, 9)]
r.rect(14.55, 15.75, .05, 2.75, HV, .04); doer(r, 15.1, .05, 2.15, .9, (.50, .51, .52), .06); r.label(15.1, 2.45, 1.05, .32, .06, 'KONTOR', '#2a3a66', '#e9eaea'); r.label(.25, 2.5, .36, .3, .05, 'P', '#f2f2f2', '#123a8c')
o_ = f.p(L, 0, .15)[:2]; e_ = f.p(L, 0, 1.5)[:2]
for y in (h.face(o_, e_), h.face(e_, o_)): y.rect(0, y.L, 4.35, 5.2, (.018, .018, .02), .05); y.label(y.L / 2, 4.77, 1.15, .7, .06, 'N•R', '#f2f2ee', '#101012')
slut(h)
h, q, L, F = hm('Nielsen & Rønne, det lave forhus', (-186.3, 380.3), (-173.05, 379.75), 15.0, 2.7, (.55, .60, .67)); f, r, b, l = F; f.rect(0, L, 0, .38, GRS, .03); [(f.box(x - .68, x + .68, 1.42, 1.5, (.11, .045, .03), .07, 0), f.window(x, 1.5, 2.45, 1.2, 1, 1, (.14, .055, .035), .09, .05)) for x in (2.0, 4.9, 8.9, 11.3)]
Q = lambda x, d, z: (*q(x, d), z); h.slope([Q(-.1, -.25, 2.62), Q(L, -.25, 2.62), Q(L, 3.6, 3.75), Q(-.1, 3.6, 3.75)], FIB); [h.slope([Q(a, .4, 2.84), Q(a + 1.3, .4, 2.84), Q(a + 1.3, 1.4, 3.13), Q(a, 1.4, 3.13)], (.56, .57, .56)) for a in (4.2, 7.6)]; f.box(-.1, L, 2.55, 2.68, (.10, .055, .04), .3, 0)
K_ = mur(h, q, 0, L, 3.6, 15, 0, 4.9, (.20, .125, .10)); riller(K_[0], 0, L, 3.6, 4.85, (.205, .130, .105), .2); plan_(h, [q(-.1, 3.4), q(L, 3.4), q(L, 15.1), q(-.1, 15.1)], 4.95, FIB); K_[0].box(-.1, L, 4.85, 5.0, FIB, .2, 0); l.poly([(l.L - 3.6, 0), (l.L, 0), (l.L, 2.7), (l.L - 3.6, 3.75)], (.55, .60, .67), .01)
[O4.ror(h, q(x, 2.0), .16, 3.1, 3.85, (.56, .56, .54), 9) for x in (11.9, 12.5)]; [O4.ror(h, q(x, 2.0), .24, 3.8, 3.95, (.50, .50, .48), 9) for x in (11.9, 12.5)]; slut(h)
h, F = rhx('Nielsen & Rønne, den grå hal', [(-171.0, 395.3), (-150.2, 394.9), (-150.2, 402.1), (-136.95, 402.1), (-136.6, 414.5), (-170.5, 416.0)], 0, 4.7, (.52, .525, .52)); [riller(y, 0, y.L, .15, 4.6, (.53, .535, .53), .33) for y in F[2:]]; plan_(h, [y.a for y in F], 4.72, (.27, .265, .26)); [y.box(-.04, y.L + .04, 4.5, 4.78, (.60, .60, .59), .06, 0) for y in F]; slut(h)
h, F = rhx('Nielsen & Rønne, den lave garagebygning', [(-187.5, 395.0), (-171.05, 395.0), (-171.0, 404.9), (-187.4, 405.5)], 0, 2.75, (.115, .085, .065)); y = F[2]; plan_(h, [(-188.0, 394.8), (-170.9, 394.8), (-170.9, 405.6), (-188.0, 406.1)], 2.85, (.25, .225, .19)); [v.box(0, v.L, 2.65, 2.85, (.07, .055, .045), .3, 0) for v in F]
[y.rect(a, a + 2.7, .05, 2.3, c, .04) for a, c in ((.6, (.055, .085, .06)), (3.8, (.055, .085, .06)), (7.0, (.13, .07, .06)), (10.2, (.12, .10, .085)), (13.3, (.12, .10, .085)))]; slut(h)
h, q, L, F = hm('Nielsen & Rønne, kontoret', (-150.1, 394.35), (-137.45, 393.85), 8.2, 3.45, HV); f, r, b, l = F; f.rect(0, L, 0, .2, (.20, .20, .20), .02); [f.window(x, 1.15, 2.65, .95, 2, 1, HVID, .08, .05) or f.window(x, 1.2, 2.6, .8, 2, 1, (.10, .10, .10), .05, .07) for x in (1.5, 3.4, 5.5, 7.5)]; sadel(h, q, 0, L, 0, 8.2, 3.45, 3.3, OTG, 's', HV, .25)
K_ = mur(h, q, 8.7, L, -1.9, .1, 0, 3.15, HV); plan_(h, [q(8.6, -2.0), q(L + .1, -2.0), q(L + .1, .1), q(8.6, .1)], 3.2, (.30, .30, .30)); doer(K_[1], 1.0, .05, 2.1, .9, (.16, .17, .18), .05); r.window(5.0, 1.1, 2.4, 1.0, 2, 1, HVID, .08, .05); rende(f, 3.4); slut(h)

# ---- the yard: a row of concrete blocks along the pavement, two posts with white boards, the two refuse spots
def klods(h, a, b_, z=.42): d = ((b_[0] - a[0]) / math.dist(a, b_), (b_[1] - a[1]) / math.dist(a, b_)); n = (-d[1] * .2, d[0] * .2); c = random.Random(a[0]).choice(((.42, .395, .34), (.37, .345, .29), (.46, .435, .38))); h.block(ccw([(a[0] + n[0], a[1] + n[1]), (a[0] - n[0], a[1] - n[1]), (b_[0] - n[0], b_[1] - n[1]), (b_[0] + n[0], b_[1] + n[1])]), .1, z, c); [h.block(ccw([(p[0] + s * d[0] * .28 + n[0] * k, p[1] + s * d[1] * .28 + n[1] * k) for s, k in ((0, 1.1), (0, -1.1), (1, -1.1), (1, 1.1))]), 0, .14, c) for p in (a, (b_[0] - d[0] * .28, b_[1] - d[1] * .28))]
h = ny(N + 'betonklodserne ved gårdspladsen'); x = -137.4
while x < -113.5: klods(h, (x, 379.2 - .03 * (x + 137)), (x + 1.72, 379.15 - .03 * (x + 137))); x += 1.85
[klods(h, (x, 379.5), (x + 1.7, 379.45)) for x in (-150.2, -148.4)]; h.parts = [LineString([(-137.4, 379.2), (-112.0, 378.5)]).buffer(.15), LineString([(-150.2, 379.5), (-146.7, 379.45)]).buffer(.15)]
for x in (-137.0, -147.1):
    O4.ror(h, (x, 379.9), .06, 0, 1.15, (.26, .085, .045), 8)
    for y in (h.face((x - .45, 379.85), (x + .45, 379.85)), h.face((x + .45, 379.95), (x - .45, 379.95))): y.rect(0, .9, .95, 1.25, HV, .02)
slut(h)

# ---- south side: the two yellow garden walls with peeling paint, green gates, ivy, the overgrown garden fence, mushroom lamps
GUL, GUP = (.60, .46, .22), ((.66, .61, .48), (.63, .56, .40), (.56, .41, .18), (.68, .65, .55)); GRN = (.085, .170, .105)
def afskal(y, n, z0, z1, sd):                                                                                # flakes of paint: irregular many-sided patches
    rg = random.Random(sd)
    for k in range(n):
        x, z = rg.uniform(.6, y.L - .6), rg.uniform(z0, z1); rx, rz = rg.uniform(.12, .55), rg.uniform(.05, .22); P = [(x + rx * rg.uniform(.55, 1) * math.cos(math.pi * i / 6), z + rz * rg.uniform(.5, 1) * math.sin(math.pi * i / 6)) for i in range(12)]; y.poly(P, rg.choice(GUP), .012 + .0006 * (k % 9))
h, F = rhx('den gule mur med porten', [(-168.95, 361.5), (-147.9, 361.0), (-147.7, 366.9), (-168.95, 367.75)], 0, 4.25, GUL); s_, e_, f, w_ = F; h.slope([(*F[0].a, 4.3), (*F[1].a, 4.3), (-147.5, 367.1, 4.75), (-168.95, 367.95, 4.75)], FIB); f.rect(0, f.L, 4.25, 4.66, GUL); [f.box(.02 + .42 * i, .24 + .42 * i, 4.58, 4.76, (.30, .24, .19), .14, 0) for i in range(int(f.L / .42))]
e_.rect(0, e_.L, 0, 4.2, (.66, .645, .60), .01); e_.poly([(0, 4.2), (e_.L, 4.2), (e_.L, 4.7)], (.66, .645, .60), .01); afskal(f, 90, .6, 4.3, 31); f.rect(0, f.L, 0, .28, (.28, .27, .25), .025)
X = lambda x: -147.7 - x
f.box(X(-162.0), X(-167.35), 2.42, 2.55, (.10, .12, .085), .05, 0)
for a, b_ in ((X(-162.1), X(-164.65)), (X(-164.75), X(-167.3))): f.rect(a, b_, .05, 2.42, GRN, .03); [f.box(a + .08 + (b_ - a - .1) * i / 4, a + .0 + (b_ - a - .1) * (i + 1) / 4, z0, z1, tuple(1.12 * v for v in GRN), .05, .03) for i in range(4) for z0, z1 in ((.15, .8), (.9, 1.55), (1.65, 2.3))]
slut(h)
h, F = rhx('den gule mur med vedbenden', [(-145.0, 360.9), (-134.5, 360.3), (-134.1, 366.2), (-145.0, 366.6)], 0, 4.9, GUL); s_, e_, f, w_ = F; h.slope([(-145.2, 360.7, 4.0), (-134.3, 360.1, 4.0), (-133.9, 366.4, 4.95), (-145.2, 366.8, 4.95)], (.20, .12, .09)); afskal(f, 55, .6, 4.7, 32); afskal(w_, 12, .6, 4.0, 33); f.rect(0, f.L, 0, .3, (.28, .27, .25), .025)
[f.box(.02 + .4 * i, .22 + .4 * i, 4.84, 5.0, (.30, .15, .09), .14, 0) for i in range(int(f.L / .4))]; slut(h)
h = ny(N + 'plantekasserne ved muren'); rg = random.Random(41)
for i, x in enumerate((-137.6, -139.0, -140.4, -141.8, -143.2)): h.block([(x - .5, 366.75), (x + .5, 366.75), (x + .5, 367.05), (x - .5, 367.05)], 0, .32, (.50, .48, .43), (.07, .05, .035))
O4.ror(h, (-138.4, 367.25), .07, 0, 1.0, (.62, .10, .03), 8); O4.ror(h, (-138.4, 367.25), .074, .55, .72, (.75, .75, .74), 8); h.parts = [Polygon([(-143.7, 366.7), (-137.1, 366.7), (-137.1, 366.95), (-143.7, 366.95)])]; slut(h)
[busk('blomsterne i kassen %d' % i, (x, 366.9), .85, rg.uniform(.6, .85), c, 17300 + i) for i, (x, c) in enumerate(((-137.6, (.16, .08, .05)), (-139.0, HK3), (-140.4, (.30, .07, .08)), (-141.8, LYSG), (-143.2, (.28, .16, .05))))]
VED = (.060, .100, .028)
[busk('vedbenden %d' % i, p, w, z, c, 17310 + i) for i, (p, w, z, c) in enumerate((((-132.6, 364.9), 3.6, 5.6, VED), ((-134.6, 365.2), 3.8, 7.0, (.055, .092, .026)), ((-137.0, 365.4), 3.4, 6.9, VED), ((-139.0, 365.9), 2.2, 6.0, (.050, .085, .025)), ((-131.2, 365.0), 2.6, 3.2, LYSG)))]
h = ny(N + 'havehegnet'); A, Z = (-130.6, 365.9), (-113.2, 365.9); TR = (.33, .29, .17)
for y in (h.face(A, Z), h.face(Z, A)): [y.rect(0, y.L, .12 + .2 * i, .27 + .2 * i, tuple((.9 + .05 * (i % 4)) * v for v in TR), 0) for i in range(9)]; [y.box(1.9 * i - .04, 1.9 * i + .04, 0, 1.95, TR, .04, 0) for i in range(10)]
h.parts = [LineString([A, Z]).buffer(.06)]; slut(h)
[busk('havens buskads %d' % i, p, w, z, c, 17320 + i) for i, (p, w, z, c) in enumerate((((-128.6, 364.9), 3.0, 2.9, LYSG), ((-125.4, 364.2), 3.2, 3.7, (.085, .115, .036)), ((-122.0, 364.7), 3.2, 3.0, HK1), ((-118.8, 364.9), 3.4, 2.8, HK3), ((-115.4, 365.0), 3.2, 3.0, LYSG), ((-113.3, 365.3), 2.0, 2.4, HK1), ((-127.0, 361.0), 3.6, 3.6, HK3), ((-122.5, 359.5), 3.8, 4.2, LYSG)))]
def svamp(i, p, z=3.1): h = ny(N + 'gadelampen %d' % i); c = (.36, .375, .39); O4.ror(h, p, .085, 0, .9, c, 8); O4.ror(h, p, .055, .9, z, c, 8); O4.ror(h, p, .15, z, z + .36, (.64, .63, .56), 10); O4.ror(h, p, .4, z + .36, z + .42, (.30, .29, .26), 14); O4.ror(h, p, .2, z + .42, z + .48, (.30, .29, .26), 10); h.parts = [Point(p).buffer(.08)]; slut(h)
[svamp(i, p) for i, p in enumerate(((-135.2, 368.35), (-157.5, 369.1), (-181.0, 369.95), (-113.0, 367.0)))]
h = ny(N + 'parkering forbudt'); 
for p in ((-146.2, 367.1), (-113.9, 367.1)):
    O4.ror(h, p, .035, 0, 2.95, (.50, .51, .52), 8)
    for s in (1, -1):
        y = h.face((p[0] + .06 * s, p[1] + .32 * s), (p[0] + .06 * s, p[1] - .32 * s)) if s < 0 else h.face((p[0] + .06, p[1] - .32), (p[0] + .06, p[1] + .32)); ring = lambda rr: [(.32 + rr * math.cos(math.pi * i / 10), 2.6 + rr * math.sin(math.pi * i / 10)) for i in range(20)]
        if s < 0: y.poly(ring(.32), (.42, .43, .44), .0)
        else: y.poly(ring(.32), (.50, .03, .03), .0); y.poly(ring(.24), (.02, .10, .46), .006); y.poly([(.12, 2.76), (.165, 2.80), (.52, 2.44), (.475, 2.40)][::-1], (.50, .03, .03), .012); y.rect(.02, .62, 2.06, 2.22, (.62, .62, .6), .0)
h.parts = [Point(p).buffer(.05) for p in ((-146.2, 367.1), (-113.9, 367.1))]; slut(h)
h = ny(N + 'pullerterne i gennemgangen')
for x, y in ((-95.2, 369.4), (-95.1, 371.7), (-106.9, 369.45), (-106.9, 371.75)): h.block([(x - .13, y - .13), (x + .13, y - .13), (x + .13, y + .13), (x - .13, y + .13)], 0, .95, (.44, .43, .41))
h.parts = [Point(p).buffer(.05) for p in ((-95.2, 368.8), (-95.1, 372.3), (-106.9, 369.45), (-106.9, 371.75))]; slut(h)

# ---- Sjaellandsgade: the fish shop on the corner of Sophieholmen
N = 'Sjællandsgade '; GULS = B(.52, .385, .185); BLS = (.022, .045, .26); BLT = (.44, .32, .16)
h, q, L, F = hm('Annes Fisk', (-254.7, 405.4), (-256.9, 413.0), 12.5, 2.95, GULS); f, r, b, l = F; plan_(h, [y.a for y in F], 2.97, (.10, .105, .11)); [y.box(-.12, y.L + .12, 2.55, 2.98, BLS, .14, 0) for y in (f, r, l)]; f.rect(0, L, 0, .15, (.25, .24, .22), .02)
f.label(4.3, 2.76, 2.6, .34, .155, "ANNE'S FISK", '#f4f4f4', '#101f86'); f.label(.45, 2.76, .6, .3, .155, 'FISK', '#f4f4f4', '#101f86'); r.label(2.2, 2.76, 1.3, .3, .155, 'FISK', '#f4f4f4', '#101f86')
def fisk(y, x, z, w, hh, c, o): P = [(-.5, .05), (-.36, -.22), (-.05, -.42), (.22, -.28), (.36, -.07), (.5, -.38), (.47, .05), (.5, .42), (.36, .12), (.2, .33), (-.02, .46), (-.3, .3)]; y.poly([(x + a * w, z + b_ * hh) for a, b_ in P], c, o)
[fisk(y, x, 2.77, .8, .2, (.62, .66, .74), .157) for y, x in ((f, 1.55), (f, 7.1), (r, .8), (r, 3.9))]
f.rect(.75, 3.72, .55, 2.25, BLT, .05); f.window(2.2, .68, 2.14, 2.75, 1, 1, BLT, .06, .06); f.label(2.2, 1.95, 2.4, .32, .08, "ANNE'S FISK", '#dfe8dc', '#23302c'); [f.box(.85 + .5 * i, 1.2 + .5 * i, .7, .86, c, .09, .065) for i, c in enumerate(((.55, .20, .12), (.60, .58, .52), (.10, .22, .12), (.58, .30, .10), (.50, .50, .48)))]
f.rect(3.72, 4.5, .05, 2.25, BLT, .05); f.window(4.11, .25, 2.12, .58, 1, 1, BLT, .06, .06); f.label(4.85, 1.45, .42, .6, .05, 'ÅBENT', '#1d3c8c', '#f1f1ec'); f.rect(5.25, 6.3, 1.45, 2.12, BLT, .05); f.window(5.77, 1.53, 2.04, .9, 1, 1, BLT, .05, .06); f.label(.38, 1.5, .44, .62, .05, 'FISK', '#1d3c8c', '#f1f1ec')
[r.rect(x, x + .95, .7, 1.35, (.52, .53, .53), .3) or r.box(x, x + .95, .7, 1.35, (.50, .51, .51), .3, 0) for x in (5.0, 6.6)]; r.window(3.0, 1.3, 2.0, .9, 2, 1, BLT, .06, .05); doer(r, 9.0, .05, 2.1, .9, (.25, .26, .27), .05)
a_, b_ = q(3.15, .9), q(5.35, .9); y1, y2 = h.face(a_, b_), h.face(b_, a_); [fisk(y, 1.1, 3.75, 2.3, .85, c, .02) for y, c in ((y1, (.045, .11, .30)),)]; y2.poly([(2.2 - x, z) for x, z in ((.02, 3.79), (.3, 3.56), (1.0, 3.39), (1.6, 3.51), (1.93, 3.69), (2.25, 3.43), (2.2, 3.79), (2.25, 4.1), (1.93, 3.85), (1.56, 4.03), (1.05, 4.14), (.4, 4.0))][::-1], (.045, .11, .30), .02); y1.poly([(.15, 3.66), (.8, 3.47), (1.4, 3.53), (1.0, 3.62)], (.50, .55, .62), .03)
[O4.ror(h, q(x, .9), .025, 2.95, 3.6, (.3, .31, .32), 6) for x in (3.9, 4.6)]; h.block(ccw([q(1.0, 8), q(1.9, 8), q(1.9, 8.9), q(1.0, 8.9)]), 2.95, 4.4, (.20, .11, .07)); slut(h, ("Anne's Fisk", 'butik', 'fiskehandler', q(4.0, -1.6)))
NF = (q(0, -1)[0] - q(0, 0)[0], q(0, -1)[1] - q(0, 0)[1]); UF = ((q(1, 0)[0] - q(0, 0)[0]), (q(1, 0)[1] - q(0, 0)[1])); fq = q
h = ny(N + 'bordene foran Annes Fisk'); TRB = (.27, .175, .095)
for x, d in ((1.3, -1.9), (3.6, -1.75), (6.5, -1.6)):
    K = lambda a0, a1, e0, e1: ccw([fq(x + a, d + e) for a, e in ((a0, e0), (a1, e0), (a1, e1), (a0, e1))]); h.block(K(-.85, .85, -.36, .36), .7, .76, TRB); [h.block(K(-.85, .85, e - .13, e + .13), .42, .47, TRB) for e in (-.72, .72)]; [h.block(K(s * .6 - .04, s * .6 + .04, -.75, .75), .34, .42, TRB) for s in (-1, 1)]; [h.block(K(s * .6 - .04, s * .6 + .04, e - .05, e + .05), 0, .7, TRB) for s in (-1, 1) for e in (-.45, .45)]; h.parts.append(Point(fq(x, d)).buffer(.3))
slut(h)
plk('hegnet ved Annes Fisk', [fq(-.1, .6), fq(-2.6, .9), fq(-3.0, 7.5)], 1.9, (.16, .12, .085)); busk('hækken ved Annes Fisk', fq(-1.5, 2.2), 2.4, 2.3, HK3, 17340)
# harbour huts behind: the red one, the small dark one, the long black hall
h, q, L, F = hm('det røde skur', (-265.9, 399.3), (-268.4, 403.5), 9.6, 2.3, (.23, .030, .026)); sadel(h, q, 0, L, 0, 9.6, 2.3, 1.1, FELT, 'd', (.23, .030, .026), .25); F[0].window(1.5, 1.0, 1.9, .9, 2, 1, HVID, .08, .05); doer(F[0], 3.6, .05, 2.0, .9, HVID, .05); [F[1].window(x, 1.0, 1.9, .9, 2, 1, HVID, .08, .05) for x in (2, 5, 8)]; slut(h)
h, F = rhx('det lille mørke skur', [(-276.4, 385.2), (-272.3, 379.0), (-268.9, 381.2), (-273.0, 387.2)], 0, 2.5, (.060, .055, .050)); plan_(h, [y.a for y in F], 2.55, FELT); doer(F[1], 2.0, .05, 2.0, .9, (.16, .05, .04), .05); slut(h)
h, q, L, F = hm('den lange sorte bygning', (-280.7, 383.4), (-290.2, 400.7), 7.6, 3.0, (.030, .032, .034)); sadel(h, q, 0, L, 0, 7.6, 3.0, 1.3, (.10, .095, .09), 's', (.030, .032, .034), .3); [F[0].window(x, 1.0, 2.1, 1.1, 2, 1, HVID, .08, .05) for x in (2.5, 6, 13, 17)]; doer(F[0], 9.6, .05, 2.1, 1.1, HVID, .05); h.slope([(*q(8, 2.4), 4.02), (*q(11.5, 2.4), 4.02), (*q(11.5, 3.5), 4.36), (*q(8, 3.5), 4.36)], (.45, .48, .50)); slut(h)

# ---- the white flats at the water, Sophieholmen: brick base, five white storeys with grey panels, glass balconies
HVS, PAG, BRS, ALU = (.74, .74, .735), (.43, .445, .46), B(.27, .255, .235), (.055, .06, .065); ZS5 = [3.25 + 3.4 * i for i in range(5)]; HS = 19.75
P = [(-276.2, 421.7), (-263.6, 425.5), (-268.9, 446.9), (-271.8, 447.9), (-285.3, 455.1), (-292.5, 441.7), (-281.6, 435.9)]
h = ny(N + 'de hvide lejligheder ved vandet'); TO_ = [(-277.2, 424.6), (-264.3, 428.4), *P[2:]]; F = [h.face(a, b_) for a, b_ in zip(P, P[1:] + P[:1])]; E = [h.face(a, b_) for a, b_ in zip(TO_, TO_[1:] + TO_[:1])]; h.parts = [Polygon(P)]
for y in F: y.rect(0, y.L, 0, 2.55, BRS, -.06); y.rect(0, y.L, 2.55, 16.1, HVS); y.box(0, y.L, 2.5, 2.62, HVS, .0, -.08)
plan_(h, P, 16.1, (.30, .30, .29)); [y.rect(0, y.L, 16.1, HS, HVS) for y in E]; plan_(h, TO_, HS, (.20, .20, .205)); railing(h, F[0].p(.2, 0, -.15)[:2], F[0].p(F[0].L - .2, 0, -.15)[:2], 16.1, 17.1, ALU, .9)
def vinA(y, x0, x1, z, hh=2.62): y.window((x0 + x1) / 2, z, z + hh, x1 - x0, 1, 2, ALU, .07, .04); y.box(x0 - .03, x1 + .03, z - .07, z, ALU, .06, 0)
def felt(y, x0, x1, z, hh=2.62): y.rect(x0, x1, z, z + hh, PAG, .02); y.box(x0, x1, z - .07, z, ALU, .06, 0)
def glasalt(y, x0, x1, z, d=1.5):                                                                            # balcony with a glass front
    h_ = h; y.box(x0, x1, z - .22, z - .02, (.55, .56, .56), d, 0); P_ = [y.p(x, 0, e)[:2] for x, e in ((x0, 0), (x0, d), (x1, d), (x1, 0))]; u = [y.p(x0, z - .22, 0), y.p(x1, z - .22, 0), y.p(x1, z - .22, d), y.p(x0, z - .22, d)]; h_.quad(u, (.50, .51, .51)); h_.quad(u[::-1], (.50, .51, .51))
    for a, b_ in zip(P_, P_[1:]):
        for g in (h_.face(a, b_), h_.face(b_, a)): g.rect(0, g.L, z + .05, z + .95, (.30, .40, .42), .0); g.box(0, g.L, z + .98, z + 1.04, (.60, .61, .62), .02, -.03)
e = F[1]; k = e.L / 24.2; X = lambda t: (t + 1.5) * k
for i, z in enumerate(ZS5):
    y = e if i < 4 else E[1]; dx = 0 if i < 4 else -(e.L - E[1].L); S = lambda t: X(t) + dx
    for t0, t1, kd in (((-.4, .6, 'v'), (.6, 2.7, 'p'), (4.3, 5.2, 'v'), (5.2, 7.5, 'p'), (7.5, 8.4, 'v'), (8.4, 10.9, 'p'), (13.5, 14.3, 'v'), (14.3, 16.0, 'p'), (16.0, 16.8, 'v'), (18.7, 19.8, 'v'), (21.0, 21.8, 'v')) if i % 2 == 0 else ((-.4, .6, 'v'), (.6, 2.7, 'p'), (4.3, 5.2, 'v'), (5.2, 7.5, 'p'), (7.5, 8.4, 'v'), (9.9, 10.8, 'v'), (10.8, 12.7, 'p'), (14.2, 15.0, 'v'), (15.0, 16.8, 'p'), (16.8, 17.7, 'v'), (18.7, 19.8, 'v'), (21.0, 21.8, 'v'))):
        if S(t0) < .1: continue
        (vinA if kd == 'v' else felt)(y, S(t0), S(t1), z)
[glasalt(e, .05, X(3.3), z - .1) for z in ZS5[2:4]]; [glasalt(y, y.L - 4.6, y.L - .3, z - .1) for y, z in ((e, ZS5[3]), (E[1], ZS5[4]))]; glasalt(e, X(3.4), X(8.6), ZS5[3] - .1) if False else None
e.rect(X(14.7), X(16.6), .05, 2.45, ALU, .0); e.window(X(15.65), .15, 2.35, 1.5, 2, 1, ALU, .07, .02); e.label(X(.3), 2.35, 1.1, .2, .03, 'Sophieholmen', '#f4f4f4', '#1d3f9a'); [e.box(x - .14, x + .14, 1.2, 1.38, (.05, .05, .055), .08, 0) for x in (3, 7, 11, 20)]
s_ = F[0]
for i, z in enumerate(ZS5[:4]): vinA(s_, 1.0, 3.4, z); vinA(s_, 4.3, 4.9, z); (vinA(s_, 6.0, 8.2, z), vinA(s_, 9.2, 10.0, z)) if i % 2 else (vinA(s_, 6.4, 7.1, z), felt(s_, 7.1, 8.4, z), vinA(s_, 9.0, 11.2, z))
[vinA(E[0], a, b_, ZS5[4]) for a, b_ in ((1.2, 4.2), (5.4, 8.4), (9.6, 12.0))]; [glasalt(s_, a, b_, z - .1) for a, b_, z in ((.1, 4.0, ZS5[2]), (.1, 4.0, ZS5[3]), (5.5, 8.9, ZS5[3]), (7.9, 11.9, ZS5[1]), (7.9, 11.9, ZS5[2]), (7.9, 11.9, ZS5[0]))]; s_.rect(9.6, 12.2, .05, 2.3, (.06, .065, .07), -.04); [s_.rect(2.2 + .3 * i, 2.4 + .3 * i, .5, 1.9, (.42, .41, .39), -.04) for i in range(5)]
for j in (3, 4, 5, 6):
    y = F[j]; n = max(1, int(y.L / 3.3)); w = y.L / n
    for i, z in enumerate(ZS5): g = y if i < 4 else E[j]; [(vinA(g, w * m + .5, w * m + 1.5, z), (vinA if (m + i) % 2 else felt)(g, w * m + 1.5, w * m + 2.7, z)) for m in range(n)]
    [glasalt(y, w * m + .4, w * m + 2.9, z - .1) for m in range(0, n, 2) for z in ZS5[1:4]] if j in (3, 6) else None
slut(h)
W_ = [(-292.5, 441.7), (-302.5, 447.0), (-328.0, 460.8), (-320.8, 474.9), (-304.8, 467.1), (-285.3, 455.1)]; W_ = W_ if Polygon(W_).exterior.is_ccw else W_[::-1]; h = ny(N + 'de hvide lejligheder, vestfløjen'); F = [h.face(a, b_) for a, b_ in zip(W_, W_[1:] + W_[:1])]; h.parts = [Polygon(W_)]
I_ = list(Polygon(W_).buffer(-2.2, join_style=2).exterior.coords)[:-1]; I_ = I_ if Polygon(I_).exterior.is_ccw else I_[::-1]; plan_(h, W_, 12.8, (.30, .30, .29)); E = [h.face(a, b_) for a, b_ in zip(I_, I_[1:] + I_[:1])]; plan_(h, I_, 16.0, (.20, .20, .205))
for y in E: y.rect(0, y.L, 12.8, 16.0, PAG); n = max(1, int(y.L / 2.6)); [vinA(y, y.L * m / n + .3, y.L * (m + 1) / n - .3, 13.0, 2.4) for m in range(n)]
for y in F:
    y.rect(0, y.L, 0, 2.55, BRS, -.06); y.rect(0, y.L, 2.55, 12.8, HVS); n = max(1, int(y.L / 3.5)); w = y.L / n
    for z in ZS5[:3]: [(vinA(y, w * m + .3, w * m + 2.0, z), (vinA if m % 2 else felt)(y, w * m + 2.0, w * m + 3.0, z)) for m in range(n)]; [glasalt(y, w * m + .2, w * m + 3.1, z - .1) for m in range(0, n, 2)] if y.L > 9 else None
slut(h)

# ---- the street: angled bays with wheel stops, wire fence round the lawn, signs, lamps
h = ny(N + 'hjulstop ved p-båsene')
for s in [11.2 + 2.55 * i for i in range(8)]: h.block(ccw([vp(s + .35, 8.0), vp(s + 2.15, 8.0), vp(s + 2.15, 8.16), vp(s + .35, 8.16)]), 0, .11, (.055, .055, .058)); [h.block(ccw([vp(s + a, 7.985), vp(s + a + .2, 7.985), vp(s + a + .2, 8.17), vp(s + a, 8.17)]), .0, .115, (.62, .61, .56)) for a in (.6, 1.2, 1.75)]
h.parts = [Point(vp(20, 12.1)).buffer(.05)]; slut(h)
h = ny(N + 'trådhegnet om plænen'); C = [vp(7.0, 10.9), vp(14, 10.9), vp(21, 10.9), vp(29.5, 10.9)]
for a, b_ in zip(C, C[1:]): railing(h, a, b_, .1, 1.05, (.40, .41, .41), .5)
h.parts = [LineString([vp(s, 12.0) for s in (7, 14, 21, 29.5)]).buffer(.05)]; slut(h)
def pskilt(i, p, til): 
    h = ny(N + 'P-skiltet %d' % i); O4.ror(h, p, .035, 0, 2.85, (.50, .51, .52), 8); a, b_ = mod(p, til), None; m = (-a[1] * .3, a[0] * .3)
    for s in (1, -1): y = h.face((p[0] - m[0] * s + a[0] * .05 * s, p[1] - m[1] * s + a[1] * .05 * s), (p[0] + m[0] * s + a[0] * .05 * s, p[1] + m[1] * s + a[1] * .05 * s)); y.rect(0, y.L, 2.15, 2.8, (.02, .12, .50), 0); y.label(y.L / 2, 2.48, .42, .5, .012, 'P', '#f4f4f4', '#10389c')
    h.parts = [Point((p[0] - a[0] * 1.4, p[1] - a[1] * 1.4)).buffer(.05)]; slut(h)
pskilt(0, vp(30.6, 10.55), vp(30.6, 0)); pskilt(1, vp(9.0, 10.55), vp(9.0, 0))
def hvidlampe(i, p, d): h = ny(N + 'gadelampen %d' % i); c = (.60, .61, .62); O4.ror(h, p, .07, 0, 5.9, c, 8); K = lambda u, w: (p[0] + d[0] * u - d[1] * w, p[1] + d[1] * u + d[0] * w); [h.block(ccw([K(u, -.04), K(u + .2, -.04), K(u + .2, .04), K(u, .04)]), 5.85 + z, 5.93 + z, c) for u, z in ((0, .05), (.18, .14), (.36, .18), (.54, .16))]; h.block(ccw([K(.55, -.2), K(1.1, -.2), K(1.1, .2), K(.55, .2)]), 5.82, 5.98, (.66, .67, .67)); h.parts = [Point(p).buffer(.08)]; slut(h)
[hvidlampe(i, vp(s, o), mod(vp(s, o), vp(s, 0))) for i, (s, o) in enumerate(((49.0, -4.7), (17.0, -5.9), (62.0, 12.5)))]
h = ny(N + 'vejskiltet ved Slotsbryggen'); A, Z = vp(47.3, -8.2), vp(46.9, -9.5); O4.ror(h, A, .03, 0, 2.5, (.5, .51, .52), 7); O4.ror(h, Z, .03, 0, 2.5, (.5, .51, .52), 7)
for y in (h.face(A, Z), h.face(Z, A)): y.rect(0, y.L, 2.18, 2.48, (.02, .07, .34), .04); y.label(y.L / 2, 2.33, 1.15, .2, .05, 'Slotsbryggen', '#f4f4f4', '#123a8c')
h.parts = [Point(A).buffer(.05), Point(Z).buffer(.05)]; slut(h)
# the board fence and the pay machine on the car park behind the yellow flats
plk('plankeværket bag lejlighederne', [(-222.0, 407.9), (-205.0, 407.0), (-188.4, 406.3)], 1.75, (.20, .165, .125)); h = ny(N + 'betalingsautomaten'); p = (-204.0, 424.6); h.block([(p[0] - .2, p[1] - .15), (p[0] + .2, p[1] - .15), (p[0] + .2, p[1] + .15), (p[0] - .2, p[1] + .15)], 0, 1.8, (.50, .045, .03)); y = h.face((p[0] - .2, p[1] - .15), (p[0] + .2, p[1] - .15)); y.rect(.08, .32, 1.1, 1.5, (.05, .05, .055), .01)
O4.ror(h, (-203.3, 423.4), .06, 0, 5.3, (.42, .43, .44), 8); [h.block(ccw([(-203.3 + s * .1, 423.3), (-203.3 + s * .85, 423.3), (-203.3 + s * .85, 423.5), (-203.3 + s * .1, 423.5)]), 5.3, 5.42, (.45, .46, .47)) for s in (-1, 1)]; h.parts = [Point(p).buffer(.2), Point((-203.3, 423.4)).buffer(.06)]; slut(h)

# ---- cars, trees, areas
def bil(i, x, y, v): return (x, y, v, 8611 + i * 977)
VSP = math.atan2(-35.3, 2.5)                                                                                 # along Slotsporten
CARS = [bil(460 + i, x, y, VSP) for i, (x, y) in enumerate(((-122.0, 375.2), (-151.5, 376.3), (-171.5, 376.9), (-184.3, 377.3), (-141.5, 370.3), (-169.5, 371.3), (-175.8, 371.5), (-187.0, 371.8)))] + [_bil(470 + i, s, 5.6, 1, 0) for i, s in enumerate((12.5, 15.1, 20.2, 27.8))] + [_bil(476, 15.5, -2.35, 0, 1), _bil(477, 21.5, -2.35, 0, 1), bil(478, -114.2, 389.5, .05)]
TREES = {2321035679: .55, 2321035682: .6, 2321035686: .55, 2321035689: .62, 2321035692: .6, 2321035699: .6, 2321035706: .6, 2321035998: 0}
NYTRAE = [(-261.4, 394.0, 1.25), (-271.5, 411.5, 1.15), (-259.0, 391.5, .9)]; ART = [(-261.4, 394.0, 2, 0), (-271.5, 411.5, 2, 0), (-259.0, 391.5, 2, 0), (-116.7, 375.0, 0, 0)]
KLASSE = {159827481: 1}; SKILTE = []
OSM = (615805687, 301195290, 615808122, 553474347, 553474346, 615808079, 492843366, 553474349, 615807642); CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
LAWNS = [Polygon([(-132.5, 365.6), (-113, 365.6), (-113, 362), (-119, 361.5), (-119, 353), (-132.5, 353)]), Polygon([vp(s, 11.0) for s in (6, 14, 22, 30)] + [(-262.5, 400.5), (-266.0, 394.0), (-264.0, 384.0), (-258.0, 372.0)])]
PAVED = [(Polygon([(-150.0, 379.0), (-111.0, 377.9), (-111.0, 399.0), (-104.0, 399.3), (-104.0, 420), (-136.5, 420), (-136.5, 394), (-150.0, 394.5)]), (124, 120, 112)), (Polygon([(-187.5, 394), (-170, 394), (-170, 418), (-232, 420), (-232, 408), (-188, 406.2)]), (82, 81, 80)), (Polygon([vp(s, 2.5) for s in (8, 20, 27, 40, 51)] + [vp(s, 8.3) for s in (51, 40, 27, 20, 8)]), (74, 73, 73)), (Polygon([vp(30.5, 10.6), vp(48, 10.6), (-276, 416.5), (-284, 410), (-279, 396), (-266, 396), (-262.5, 401)]), (126, 120, 108)), (Polygon([(-262.5, 425), (-246.5, 430), (-253, 452), (-268, 450)]), (74, 73, 73))]
EGNE = unary_union([Polygon([(-232, 368), (-106, 365), (-106, 382), (-232, 384)]), Polygon([vp(s, -6) for s in (-2, 20, 45)] + [vp(s, 9) for s in (45, 20, -2)])]).buffer(0)
STRIBER = [(5, baand(8.5, 48.5, 3.95), 1.75), (5, baand(8.5, 48.5, 5.55), 1.75), (5, baand(8.5, 48.5, 7.15), 1.75), (3, baand(8.5, 48.5, 8.3), .15), (7, baand(4, 48.5, 9.55), 2.3), (8, baand(37.0, 52.5, -6.75), 2.6)] + [(1, [vp(s, 3.3), vp(s + .9, 7.9)], .1) for s in [10.3 + 2.55 * i for i in range(9)]] + [(1, [vp(45.6, 3.3), vp(46.5, 7.9)], .1), (1, [vp(39.0, 3.3), vp(39.9, 7.9)], .1)]
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
# collision outlines are kept off the narrow pavements, so they can be ridden
_KM = [(-214.0, 375.2), (-187.0, 374.4), (-170.0, 373.9), (-148.0, 373.3)]
_ST = unary_union([Polygon([(x, y + 3.4) for x, y in _KM] + [(x, y + 7.05) for x, y in _KM[::-1]]), Polygon([vp(s, -3.2) for s in (2, 12, 24, 36)] + [vp(s, -7.0) for s in (36, 24, 12, 2)])])
for h in HOUSES + sys.modules['stengade'].HOUSES:
    P = []
    for g in h.parts or []:
        if g.area < .25 or not g.intersects(_ST): P.append(g); continue
        d = g.difference(_ST); P += [x for x in getattr(d, 'geoms', [d]) if x.geom_type == 'Polygon' and x.area > .01]
    h.parts = P or h.parts
