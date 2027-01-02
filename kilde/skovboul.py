# Skovboulevarden, house by house: nos. 2K and the grey mansard house on the side arm, Kiropraktor-Huset, nos. 2L-18 on the east side, FysioDanmark's brick hall with its low wings on the west side, the park edge.
# Seen on Street View September/October 2025. Guessed: backs, gardens, the two houses nos. 12 and 14 that are blurred on Street View (kept plain: grey and yellow render), ground floor right half of no. 16, FysioDanmark's courtyard side.
# vp(s, o) = metres from Engboulevarden northwards along the centre line, o > 0 = WEST (the park).
import slotsport, moelle, tinghus, nbouley3, nbouley2, nbouley, toldbod, sys, types
globals().update({k: v for k, v in vars(nbouley3).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(171); N = 'Skovboulevarden '
V = [(519.5, 66.2), (528.6, 82.6), (535.8, 92.3), (548.4, 107.9), (588.0, 150.4), (659.5, 215.5)]; S_ = [0]
for a, b_ in zip(V, V[1:]): S_.append(S_[-1] + math.dist(a, b_))
VS = S_[1:-1]
def vp(s, o):
    i = max(0, min(len(V) - 2, next((i for i in range(len(V) - 1) if s <= S_[i + 1]), len(V) - 2))); a, b = V[i], V[i + 1]; L = S_[i + 1] - S_[i]; u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); d = s - S_[i]
    return (a[0] + u[0] * d - u[1] * o, a[1] + u[1] * d + u[0] * o)
def sv(p): return min(((math.dist(vp(s / 4, 0), p), s / 4) for s in range(0, 900)))[1]
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
JJ, NO = sys.modules['jesjessen'], sys.modules['noerre']; E3 = sys.modules['engboul3']
pt = vp; _om(JJ, 'pl mu stakit kv kl _P M skab'); _om(sys.modules['tvaer'], 'hm'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx busk plader'); _om(sys.modules['solvej'], '_bil'); _om(E3, 'ccw staak'); _om(sys.modules['tesdorpf'], 'liste brev'); _om(nbouley, 'led sok baand'); _om(moelle, 'plan_')
HVID = toldbod.HVID; HV5 = sys.modules['oesterbrogade5'].halvvalm; HV1 = sys.modules['gedservej'].halvvalm
TG = B(.300, .112, .062); TGM = B(.235, .085, .048); TGR = B(.262, .098, .056); RT = OTG; GRA = GRTG; ZN, BE, KB = (.40, .42, .43), (.44, .44, .43), (.25, .36, .32); SB2 = (.32, .33, .33); SLAB = (.47, .46, .43)
NE, SW = 0, 1
def vg(y, x, z0, z1, w, n=2, m=2, fr=HVID): y.box(x - w / 2 - .07, x + w / 2 + .07, z0 - .1, z0, SB2, .09, 0); y.window(x, z0, z1, w, n, m, fr, .08, .05)
def kae(y, X, n=3, z0=.45, z1=1.1): [vg(y, x, z0, z1, w, n, 1) for x, w in X]                                    # basement windows
def bag(b, e, k=2): [b.window(x * b.L, z, z + 1.45, 1.15, 2, 2, HVID, .07, .05) for x in (.22, .5, .78) for z in (2.3, 5.4)[:k] if z + 1.45 < e]
def gav(y, zs, X, w=.9): [y.window(x, z, z + 1.2, w, 2, 2, HVID, .07, .05) for x, z in zip(X, zs)]
def trappe(f, x, w=1.3, n=4, z=.9): [f.box(x - w / 2, x + w / 2, 0, z * (n - i) / n, BE, .35 + .28 * i, 0) for i in range(n)]

# ---- no. 2K: red mansard house facing the side arm
h, q, L, F = hm('2K', (574.5, 95.7), (583.2, 95.7), 8.3, 4.75, TGR); f, r, b, l = F; sok(F, .3, (.36, .35, .34)); mansard(h, q, 0, L, 0, 8.3, 4.75, .8, 2.3, 1.7, RT); rende(f, 4.75); f.box(-.05, L + .05, 4.5, 4.75, TGM, .14, 0)
[vg(f, x, 2.1, 3.75, 1.02, 2, 3) for x in (1.4, 3.05, 5.52, 7.25)]; kae(f, ((1.4, 1.0), (3.05, 1.0), (5.52, 1.0), (7.25, 1.0)), 2, .6, 1.25); [gkv(h, f, x, 4.95, 1.75, 1.55, .25, 2.0, ZN, GRA, 1.4, 5.1, 6.35, 3, 3, -.28, HVID, ZN, .1) for x in (2.2, 6.35)]; skorst(h, f, 6.0, 4.2, 7.6, 9.3, TGR, .6); bag(b, 4.7, 1); gav(r, (2.2, 2.2), (2.4, 5.6)); gav(l, (2.2, 2.2), (2.4, 5.6)); slut(h)
plk('2K, hegnet mod sidevejen', [(571.4, 94.8), (578.9, 94.8)], .95, (.34, .32, .28)); [busk('2K, det vilde buskads %d' % i, p, w, z, c, 17500 + i) for i, (p, w, z, c) in enumerate((((572.4, 95.7), 1.5, 1.3, (.115, .120, .050)), ((574.2, 95.2), .8, .9, (.150, .125, .060)), ((576.8, 95.2), .8, .8, (.110, .115, .050)), ((571.8, 98.5), 2.6, 2.6, (.070, .100, .036)), ((584.9, 96.2), 1.9, 3.1, (.105, .125, .040)), ((587.0, 95.6), 1.4, 1.3, (.085, .120, .035)), ((568.9, 101.4), 3.0, 3.2, (.075, .100, .034))))]
# ---- the red house with the grey mansard roof and brown bay windows
h, q, L, F = hm('2, det lave hus med gråt mansardtag', (589.2, 96.6), (600.8, 96.5), 7.9, 2.85, TGR); f, r, b, l = F; sok(F, .25, (.30, .30, .29)); mansard(h, q, 0, L, 0, 7.9, 2.85, .75, 2.4, 1.7, GRA); rende(f, 2.85); BRN = (.235, .105, .070)
for x, w in ((3.2, 2.3), (9.4, 2.3)): f.box(x - w / 2 - .2, x + w / 2 + .2, .35, 2.6, BRN, .32, 0); f.box(x - w / 2 - .35, x + w / 2 + .35, 2.6, 2.72, (.36, .34, .32), .42, 0); f.window(x, .5, 2.45, w, 4, 3, HVID, .08, .34)
doer(f, 5.75, .15, 2.45, .85, (.70, .70, .69), .05, True); [gkv(h, f, x, 3.3, 1.9, 1.5, .25, 1.9, HVID, GRA, 1.55, 3.45, 4.65, 3, 3, -.25, HVID, ZN, .1) for x in (2.65, 8.7)]; u = [f.p(x, z, -(z - 5.2) * 1.75 - .8) for x, z in ((4.9, 5.55), (5.8, 5.55), (5.8, 6.1), (4.9, 6.1))]; h.quad(u, (.05, .06, .075)); bag(b, 2.8, 0); [b.window(x, .8, 2.0, 1.2, 2, 2, HVID, .07, .05) for x in (2, 5, 8)]; gav(r, (.9,), (3.5,)); gav(l, (.9,), (4.4,)); slut(h)
hk(N + '2, hækken', (588.9, 94.6), (594.6, 94.4), .8, .95, (.110, .145, .035), 360); hk(N + '2, hækken ved døren', (595.9, 94.4), (601.6, 94.2), .8, .95, (.110, .145, .035), 361)
# ---- Kiropraktor-Huset: white with a steep red tile roof and a wide dormer
h, q, L, F = hm('Kiropraktor-Huset', (609.1, 101.7), (625.3, 101.3), 10.3, 3.35, (.74, .74, .73)); f, r, b, l = F; WH = (.74, .74, .73); sadel(h, q, 0, L, 0, 10.3, 3.35, 5.4, RT, 's', WH, .25); rende(f, 3.35); BL5 = (.10, .14, .30)
[(f.rect(x - w / 2 - .05, x + w / 2 + .05, 1.2, 2.75, BL5, .03), f.window(x, 1.25, 2.7, w, 2, 1, HVID, .07, .05)) for x, w in ((1.4, 1.1), (3.1, 1.1), (4.9, 1.1), (9.0, 1.1), (10.8, 1.1), (12.6, 1.1), (14.6, 1.1))]; f.rect(6.3, 7.5, .1, 2.35, BL5, .05); f.window(6.9, 1.2, 2.2, .8, 1, 1, HVID, .06, .07); f.label(7.2, 3.0, 5.4, .34, .05, 'KIROPRAKTOR-HUSET', '#2a3038', '#eeeeea'); f.box(4.2, 15.9, 0, .55, WH, 1.5, 1.3)
R = [f.p(x, 0, d)[:2] for x, d in ((5.0, -.9), (10.6, -.9), (10.6, -4.2), (5.0, -4.2))]; g = h.face(R[0], R[1]); h.block(R, 4.1, 5.95, (.30, .31, .32), GRA); [g.window(x, 4.6, 5.7, 1.1, 1, 1, HVID, .07, .02) for x in (1.1, 2.8, 4.5)]; [skorst(h, f, x, 5.1, 8.2, 9.5, WH, .6) for x in (4.2, 11.6)]
[l.window(x, z, z + 1.0, 1.0, 1, 1, BL5, .07, .05) for x, z in ((3.6, 4.5), (6.7, 4.5), (3.0, 1.3), (7.2, 1.3))]; bag(b, 3.3, 0); [b.window(x, 1.1, 2.5, 1.2, 2, 1, HVID, .07, .05) for x in (2.5, 6, 9.5, 13)]; slut(h, ('Kiropraktor-Huset', 'butik', 'laege', f.p(7, 0, 1.5)[:2]))

# ---- no. 2L: red mansard house behind the tall hedge
h, q, L, F = hm('2L', (572.7, 119.7), (566.0, 112.4), 9.3, 4.7, TG); f, r, b, l = F; sok(F, .35, (.085, .095, .10)); mansard(h, q, 0, L, 0, 9.3, 4.7, .9, 2.85, 2.9, RT); rende(f, 4.72); f.box(-.05, L + .05, 4.42, 4.7, TGM, .14, 0)
[vg(f, x, 2.2, 3.85, 1.08, 2, 3) for x in (1.0, 2.7, 6.4, 8.6)]; kae(f, ((5.25, 1.0), (7.0, .7)), 3, .4, .98); [gkv(h, f, x, 5.0, 2.15, 1.75, .28, 2.2, ZN, GRA, 1.75, 5.2, 6.7, 3, 2, -.3, HVID, ZN, .1) for x in (2.0, 6.2)]; skorst(h, f, 3.7, 4.6, 9.3, 11.2, TG, .7)
gav(l, (2.2, 5.0, 2.2), (2.5, 3.6, 6.4)); gav(r, (2.3, 5.0, 2.3), (2.8, 4.6, 6.6)); bag(b, 4.7); slut(h)
hk(N + '2L, den høje hæk mod gaden', (565.0, 111.0), (557.3, 102.4), 1.3, 2.3, (.062, .088, .028), 362); hk(N + '2L, den høje hæk mod sidevejen', (558.9, 97.2), (570.6, 96.0), 1.2, 2.2, (.062, .088, .028), 363); hk(N + '2L, hækken om hjørnet', (556.9, 101.6), (558.3, 97.6), 1.2, 2.3, (.062, .088, .028), 364)
[busk('2L, busk %d' % i, p, w, z, c, 17510 + i) for i, (p, w, z, c) in enumerate((((570.1, 118.1), 1.9, 1.9, (.070, .110, .036)), ((572.7, 121.3), 1.8, 2.3, (.085, .120, .040)), ((561.9, 104.6), 3.2, 4.2, (.185, .150, .030)), ((565.0, 107.2), 2.8, 3.8, (.150, .140, .034))))]
# ---- no. 4: the gable towards the street with a small hip, copper-roofed bay over two storeys
h, q, L, F = hm('4', (584.4, 131.1), (577.6, 123.9), 8.8, 5.1, TG); f, r, b, l = F; sok(F, .45, (.42, .42, .41)); HV1(h, F, 5.1, 8.25, 10.3, RT, TG, .16, TGM)
O4.karnap(h, f, [(1.05, 0), (1.6, .65), (3.85, .65), (4.35, 0)], 5.05, TG, KB, [(2.65, 4.5)], .5, 3, KB, HVID, 1.55); [vg(f, x, 5.55, 6.9, 1.6, 3, 2) for x in (2.75, 6.85)]; vg(f, 6.85, 2.6, 4.3, 1.55, 1, 2); kae(f, ((6.85, 1.55),)); y = h.face(f.p(1.6, 0, .65)[:2], f.p(3.85, 0, .65)[:2]); kae(y, ((1.12, 1.6),)); y.rect(0, y.L, 0, .45, (.42, .42, .41), .03)
gav(l, (2.3, 2.3), (3.0, 6.0)); gav(r, (2.3, 2.3), (3.0, 6.0)); bag(b, 9); skorst(h, f, 6.1, 5.0, 8.6, 10.9, TG, .6); slut(h)
plk('4, det lave stakit ved indkørslen', [(577.0, 117.6), (573.9, 120.4)], 1.0, (.23, .20, .12)); _R = [(594.1, 126.4), (596.0, 128.3), (590.2, 133.6), (588.4, 131.8)]
h, F = rhx('6, den sorte garage', ccw(_R), 0, 2.75, (.020, .021, .022)); [y.box(.18 * i, .18 * i + .03, 0, 2.75, (.010, .010, .011), .02, 0) for y in F for i in range(int(y.L / .18))]; plan_(h, [y.a for y in F], 2.78, FELT); slut(h)
# ---- no. 6: saddle roof with half hips, zinc dormer, glazed bay
def langs(n, A, Z, D, r, c=TG, roof=RT, e=4.85, s=.4, sc=(.16, .185, .215)): h, q, L, F = hm(n, A, Z, D, e, c); sok(F, s, sc); HV5(h, q, 0, L, D, e, r, 2.4, roof, c, (1, 1), .22); rende(F[0], e); rende(F[2], e); F[0].box(-.05, L + .05, e - .28, e, tuple(.8 * v for v in c[:3]) + tuple(c[3:]), .13, 0); bag(F[2], e, 1); return h, q, L, F
h, q, L, F = langs('6', (593.9, 141.5), (588.2, 135.5), 8.9, 5.9, s=.3, sc=(.10, .11, .12)); f, r, b, l = F
O4.karnap(h, f, [(.55, 0), (.95, .6), (2.9, .6), (3.3, 0)], 4.45, TG, KB, [(2.45, 4.2)], .35, 3, HVID, HVID, 1.75, 2.0); [vg(f, x, 2.45, 4.2, 1.02, 2, 2) for x in (4.1, 6.2)]; kae(f, ((2.0, 1.2), (4.1, 1.05), (6.2, 1.05)), 2, .55, 1.2)
gkv(h, f, 1.75, 5.1, 2.05, 1.75, .25, 2.4, ZN, GRA, 1.65, 5.3, 6.7, 4, 3, -.55, HVID, (.10, .105, .11), .12); skorst(h, f, 2.6, 4.4, 9.8, 11.5, TGM, .7); [l.window(x, 2.0, 2.6, .4, 1, 1, HVID, .05, .05) for x in (4.7, 5.5)]; doer(l, 6.6, .5, 2.5, .9, (.66, .66, .65), .05, True); l.box(6.0, 7.2, 0, .5, BE, 1.0, 0); gav(r, (2.3, 2.3), (3.0, 6.0)); slut(h)
[busk('6, buskene i forhaven %d' % i, vp(sv((593.0 - 1.25 * i, 140.6 - 1.32 * i)), -9.3), 1.25, 1.05 + .15 * (i % 3), (.060, .100, .032), 17520 + i) for i in range(5)]
h, F = rhx('6, den hvide garage', ccw([(598.9, 139.8), (600.6, 141.5), (609.0, 134.0), (606.6, 131.7)]), 0, 2.45, (.70, .70, .69)); y = min(F, key=lambda y: math.dist(y.p(y.L / 2, 0)[:2], (599.7, 140.6))); y.rect(.15, y.L - .15, .05, 2.1, (.60, .60, .595), .03); [y.rect(.15, y.L - .15, .5 * i, .5 * i + .02, (.42, .42, .42), .04) for i in range(1, 5)]; plan_(h, [y.a for y in F], 2.48, FELT); slut(h)
# ---- no. 8: square white bay and a balcony dormer over it
h, q, L, F = langs('8', (603.6, 150.9), (597.5, 145.1), 9.0, 5.8); f, r, b, l = F
f.box(.35, 3.25, 1.85, 2.4, TG, .55, 0); f.box(.35, 3.25, 2.4, 4.45, HVID, .55, 0); f.window(1.8, 2.5, 4.15, 2.6, 3, 2, HVID, .08, .57); [f.box(.2, 3.4, 4.45, 4.8, (.74, .74, .73), .72, 0)]; y = h.face(f.p(.35, 0, 0)[:2], f.p(.35, 0, .55)[:2]); y.window(.27, 2.5, 4.15, .42, 1, 2, HVID, .05, .02); h.parts.append(Polygon([f.p(a, 0, d)[:2] for a, d in ((.35, 0), (3.25, 0), (3.25, .55), (.35, .55))]))
[vg(f, x, 2.4, 4.1, 1.18, 2, 2) for x in (4.75, 6.85)]; kae(f, ((1.8, 1.8), (4.75, 1.15), (6.85, 1.15)), 2, .42, 1.15); gkv(h, f, 2.05, 4.9, 2.45, 1.95, .35, 2.9, (.70, .70, .69), (.70, .70, .69), 1.5, 5.0, 6.75, 2, 2, -.85, HVID, (.64, .65, .655), .12); a_, b2 = f.p(.95, 0, -.15)[:2], f.p(3.15, 0, -.15)[:2]; railing(h, a_, b2, 4.9, 5.85, (.66, .67, .67), .12); skorst(h, f, 4.1, 3.9, 9.6, 11.6, TGM, .7)
[l.window(x, z, z + .9, .6, 1, 1, HVID, .06, .05) for x, z in ((3.4, 2.9), (6.0, 2.9))]; r.window(3.0, 3.0, 3.9, .7, 1, 1, HVID, .06, .05); r.rect(6.4, 7.3, 1.5, 3.6, (.30, .30, .29), .05); gav(r, (5.6,), (4.5,)); slut(h)
busk('8, den gule busk', vp(sv((601.8, 149.3)), -9.5), 1.3, 1.1, (.230, .215, .030), 17530); busk('8, busk ved karnappen', vp(sv((603.9, 151.4)), -9.4), 1.3, 1.5, (.085, .095, .040), 17531)
# ---- no. 10: tall gabled cross wing with an oriel, the old front door with its sandstone ornament
h, q, L, F = hm('10', (610.7, 157.7), (605.3, 152.3), 9.9, 4.9, TG); f, r, b, l = F; sok(F, .35, (.12, .13, .14)); sadel(h, q, 0, L, 0, 9.9, 4.9, 5.7, RT, 's', TG, .18); rende(f, 4.9); f.box(-.05, 2.55, 4.6, 4.9, TGM, .13, 0)
gkv(h, f, 4.75, 4.9, 4.2, 2.3, 2.45, 4.6, TG, RT, 1.5, 5.5, 6.85, 3, 1, .02, HVID, TG, .16); f.box(3.95, 5.55, 5.38, 5.5, SB2, .1, 0); O4.rosen(f, 4.75, 8.3, .24)
O4.karnap(h, f, [(3.1, 0), (3.5, .6), (5.75, .6), (6.15, 0)], 4.4, HVID, KB, [(2.35, 4.15)], .3, 4, SB2, HVID, 2.0, 2.15); kae(f, ((4.7, 1.3),), 3, .45, 1.0)
f.rect(1.05, 2.0, .55, 2.45, (.105, .050, .030), .05); [f.rect(1.05 + .158 * i, 1.065 + .158 * i, .55, 2.45, (.055, .027, .018), .06) for i in range(1, 6)]; f.poly([(.85, 2.72), (2.2, 2.72), (2.05, 2.95), (1.52, 3.15), (1.0, 2.95)], (.44, .40, .33), .07); f.poly([(1.52 + .24 * math.cos(a), 3.72 + .33 * math.sin(a)) for a in [math.pi * i / 6 for i in range(12)]], HVID, .05); f.poly([(1.52 + .17 * math.cos(a), 3.72 + .26 * math.sin(a)) for a in [math.pi * i / 6 for i in range(12)]], GLASS, .06); trappe(f, 1.5, 1.4, 3, .55)
gav(l, (2.3, 2.3, 5.4), (3.0, 6.5, 4.9)); gav(r, (2.3, 2.3, 5.4), (3.0, 6.5, 4.9)); bag(b, 4.9, 1); skorst(h, f, 1.2, 5.0, 9.6, 11.4, TGM, .6); slut(h)
[busk('10, busk %d' % i, vp(sv(p), -9.3), w, z, c, 17540 + i) for i, (p, w, z, c) in enumerate((((608.4, 155.5), 1.6, 1.8, (.062, .100, .034)), ((606.2, 153.2), 1.5, 1.9, (.062, .100, .034)), ((605.0, 152.0), 1.1, .9, (.120, .140, .034))))]
# ---- nos. 12 and 14: blurred on Street View, so only the plain bodies in the colours that show
def sloer(n, A, Z, D, c, roof, r): h, q, L, F = hm(n, A, Z, D, 5.0, c); f, r_, b, l = F; sok(F, .35, (.24, .25, .26)); sadel(h, q, 0, L, 0, D, 5.0, r, roof, 's', c, .25); rende(f, 5.0); [vg(f, x * L, 2.3, 3.9, 1.3, 2, 2) for x in (.2, .5, .8)]; kae(f, ((.2 * L, 1.1), (.8 * L, 1.1)), 2); gkv(h, f, L / 2, 5.3, 2.0, 1.6, .25, 2.4, ZN, GRA, 1.5, 5.5, 6.75, 2, 2, -.5, HVID, ZN, .12); gav(l, (2.3, 5.5), (3.0, D / 2)); gav(r_, (2.3, 5.5), (3.0, D / 2)); bag(b, 5, 1); skorst(h, f, L * .7, D / 2, 5 + r - .8, 5 + r + .9, TGM, .6); slut(h)
sloer('12', (619.0, 165.8), (613.4, 160.1), 10.0, (.50, .51, .51), GRA, 5.2); sloer('14', (626.5, 172.8), (620.6, 167.3), 9.0, (.62, .47, .20), GRA, 5.0)
h, F = rhx('12, carporten', ccw([(611.2, 158.0), (613.2, 160.0), (617.2, 156.0), (615.2, 154.0)]), 2.35, 2.55, (.19, .14, .08)); h.parts = []; plan_(h, [y.a for y in F], 2.56, FELT); [h.block(ccw([(p[0] - .06, p[1] - .06), (p[0] + .06, p[1] - .06), (p[0] + .06, p[1] + .06), (p[0] - .06, p[1] + .06)]), 0, 2.35, (.14, .10, .06)) for p in ((611.5, 158.0), (613.0, 159.6), (615.3, 154.4), (616.8, 155.9))]; h.parts = [Point(611.5, 158.0).buffer(.1), Point(613.0, 159.6).buffer(.1)]; slut(h)
# ---- no. 16: orange render, rounded white bay, steps and door in the side
ORA = (.50, .165, .050)
h, q, L, F = hm('16', (637.0, 181.4), (629.6, 174.9), 8.9, 5.0, ORA); f, r, b, l = F; sok(F, .6, (.66, .655, .64)); HV1(h, F, 5.0, 8.9, 10.7, RT, ORA, .16, (.60, .60, .58)); O4.karnap(h, f, [(1.7, 0), (2.1, .55), (2.9, .75), (3.7, .75), (4.5, .55), (4.9, 0)], 4.25, HVID, (.50, .51, .51), [(2.15, 4.0)], .3, 2, HVID, HVID, .7, 1.95)
[vg(f, x, 2.25, 3.9, 1.35, 3, 3) for x in (6.0, 8.3)]; [vg(f, x, 5.35, 6.6, 1.6, 3, 2) for x in (2.9, 6.8)]; kae(f, ((6.4, 1.6), (2.9, 1.4)), 3, .3, .95)
for y in (min((r, l), key=lambda y: math.dist(y.p(y.L / 2, 0)[:2], (639.9, 178.0))),):
    X = (lambda d, y=y: d if math.dist(y.p(0, 0)[:2], (637.0, 181.4)) < 3 else y.L - d); y.rect(X(4.0) - .5, X(4.0) + .5, 1.35, 3.4, (.05, .055, .06), .05); y.box(X(4.0) - .8, X(4.0) + .8, 3.4, 3.65, (.66, .655, .64), .15, 0); y.box(X(4.0) - .7, X(4.0) + .7, 0, 1.3, (.10, .10, .10), 1.0, 0); [y.box(min(X(3.3 - .27 * i), X(3.03 - .27 * i)), max(X(3.3 - .27 * i), X(3.03 - .27 * i)), 0, 1.3 - .24 * i, (.12, .12, .12), 1.0, 0) for i in range(5)]; gav(y, (2.4, 2.4), (X(6.2), X(7.5)), .55); u = [y.p(x, z, -(z - 5.0) * .84 + .1) for x, z in ((X(3.2) - .4, 6.4), (X(3.2) + .4, 6.4), (X(3.2) + .4, 7.2), (X(3.2) - .4, 7.2))]; h.quad(u, (.05, .06, .075))
bag(b, 9); skorst(h, f, 3.6, 3.6, 8.9, 11.4, TGM, .7); slut(h)
p0, p1 = vp(sv((636.2, 180.8)), -9.0), vp(sv((634.9, 179.6)), -9.0); h = ny(N + '16, bænken'); d_ = ((p1[0] - p0[0]) / math.dist(p0, p1), (p1[1] - p0[1]) / math.dist(p0, p1)); _b = lambda a, c: (p0[0] + d_[0] * a + d_[1] * c, p0[1] + d_[1] * a - d_[0] * c); h.block(ccw([_b(0, 0), _b(1.6, 0), _b(1.6, .35), _b(0, .35)]), .40, .46, (.16, .11, .07)); [h.block(ccw([_b(a, .03), _b(a + .08, .03), _b(a + .08, .32), _b(a, .32)]), 0, .40, (.16, .11, .07)) for a in (.1, 1.4)]; h.parts = [Polygon([_b(0, 0), _b(1.6, 0), _b(1.6, .35), _b(0, .35)])]; slut(h)
# ---- no. 18: red brick with a tall gabled middle bay between steep tiled mansard slopes
h, q, L, F = hm('18', (647.9, 190.2), (640.9, 184.5), 8.8, 5.1, TG); f, r, b, l = F; sok(F, .45, (.70, .70, .69)); mansard(h, q, 0, L, 0, 8.8, 5.1, .75, 2.3, 3.3, RT); f.box(-.05, L + .05, 4.8, 5.1, TGM, .14, 0)
gkv(h, f, 4.45, 5.05, 5.0, 2.85, 2.9, 5.2, TG, RT, .01, 5.9, 5.91, 1, 1, .03, TG, TG, .14); [vg(f, x, 5.45, 6.85, 1.15, 2, 3) for x in (3.4, 5.5)]; O4.rosen(f, 4.45, 8.75, .26); [vg(f, x, 2.25, 3.95, 1.12, 2, 3) for x in (1.3, 3.4, 5.5, 7.6)]; kae(f, ((1.3, 1.05), (3.4, 1.05), (5.5, 1.05), (7.6, 1.05)), 2, .5, 1.05); [O4.ror(h, f.p(x, 0, .1)[:2], .045, 0, 5.0, (.30, .32, .33), 7) for x in (.06, L - .06)]
gav(l, (2.3, 2.3), (3.0, 6.0)); gav(r, (2.3, 2.3), (3.0, 6.0)); bag(b, 5, 1); slut(h)
plk('18, den hvide låge ved huset', [(640.3, 183.9), (638.9, 182.7)], 1.75, (.72, .72, .71)); HG = (.046, .072, .024)
E_ = sv((647.9, 190.2)); print('no. 18 at s', round(E_, 1), 'of', round(S_[-1], 1))
hk(N + '18, hækken 1', vp(E_ + .6, -9.0), vp(E_ + 4.2, -9.0), 1.0, 1.75, HG, 365); hk(N + '18, hækken 2', vp(E_ + 5.4, -9.0), vp(E_ + 9.2, -9.0), 1.0, 1.75, HG, 366); hk(N + '18, hækken 3', vp(E_ + 12.3, -9.0), vp(E_ + 19.5, -9.0), 1.0, 1.85, HG, 367); hk(N + '18, hækken om hjørnet', vp(E_ + 19.9, -9.4), vp(E_ + 19.9, -24), 1.0, 1.85, HG, 368); plk('18, den hvide port', [vp(E_ + 9.3, -9.2), vp(E_ + 12.2, -9.2)], 1.55, (.72, .72, .71))
h = ny(N + '18, den lille havelåge'); railing(h, vp(E_ + 4.3, -9.0), vp(E_ + 5.3, -9.0), 0, 1.2, (.022, .022, .024), .12); h.parts = [Polygon([vp(E_ + 4.3, -8.9), vp(E_ + 5.3, -8.9), vp(E_ + 5.3, -9.1), vp(E_ + 4.3, -9.1)])]; slut(h)

# ---- FysioDanmark: the tall hall with its long window band, the low wings round a small garden
FB = B(.300, .105, .055); FBM = B(.235, .080, .044); PAN, ALU_, TAG = (.60, .605, .60), (.66, .665, .66), (.15, .155, .165)
h, F = rhx('FysioDanmark, salen', [(535.9, 122.6), (542.4, 116.6), (555.4, 130.5), (548.9, 136.5)], 0, 6.9, FB); s_, e_, n_, w_ = F
for y, n in ((e_, 14), (w_, 14)):
    y.rect(0, y.L, 5.55, 6.72, PAN, .04); y.rect(0, y.L, 3.5, 5.55, ALU_, .05); [y.rect(y.L * i / n + .07, y.L * (i + 1) / n - .07, 3.62, 5.45, GLASS, .06) for i in range(n)]
e_.box(0, e_.L, 3.4, 3.5, (.30, .31, .31), .12, 0); [y.box(-.1, y.L + .1, 6.7, 7.0, TAG, .18, 0) for y in F]; plan_(h, [y.a for y in F], 7.0, FELT); [e_.box(x - .3, x + .3, 1.35, 1.55, (.62, .62, .61), .05, 0) for x in (3.2, 8.9, 13.8, 17.6)]
e_.label(1.15, 2.75, 1.25, .26, .05, '◄ Hovedindgang', '#22262a', '#f0f0ec'); n_.label(1.9, 5.75, 3.1, 1.15, .05, 'FYSIO', '#3a4a52', '#f2f2ee'); n_.label(1.9, 5.05, 3.1, .3, .05, 'D A N M A R K', '#3a4a52', '#f2f2ee'); slut(h, ('FysioDanmark Nykøbing', 'butik', 'laege', e_.p(12, 0, 2)[:2]))
LR = [(554.8, 131.1), (561.7, 138.5), (551.9, 147.5), (557.8, 153.9), (567.3, 145.2), (575.8, 154.3), (569.8, 159.7), (566.6, 156.3), (560.9, 161.6), (542.7, 142.1), (541.5, 143.2), (535.6, 136.9), (542.5, 130.5), (548.9, 136.5)]
LR = LR if Polygon(LR).exterior.is_ccw else LR[::-1]; h, F = rhx('FysioDanmark, de lave fløje', LR, 0, 3.0, FB); [y.box(-.05, y.L + .05, 2.95, 3.25, TAG, .2, 0) for y in F]; plan_(h, [y.a for y in F], 3.25, FELT); nr = lambda p: min(F, key=lambda y: math.dist(y.p(y.L / 2, 0)[:2], p))
y = nr((558.2, 134.8)); y.rect(.15, 1.55, .05, 2.85, (.62, .62, .61), .04); y.rect(1.62, 2.75, .05, 2.5, (.33, .36, .38), .04); y.rect(1.62, 2.75, 2.5, 2.9, (.62, .62, .61), .04); y.label(2.18, 1.75, .8, .2, .05, 'FYSIO', '#dfe6e6', '#4a5256'); y.box(3.0, 3.25, 2.2, 2.45, (.70, .70, .69), .15, 0)
y = nr((571.5, 149.7)); y.rect(.5, 1.95, 2.25, 2.85, (.70, .71, .70), .04); y.label(1.22, 2.65, 1.3, .32, .05, 'FYSIO', '#3a4a52', '#f2f2ee'); y.label(1.22, 1.98, 1.1, .2, .05, '◄ Hovedindgang', '#22262a', '#f0f0ec'); y.rect(6.6, 8.2, .9, 2.95, HVID, .04); y.rect(6.72, 8.08, 1.0, 1.7, (.05, .09, .10), .05); y.rect(6.72, 8.08, 1.8, 2.5, (.05, .09, .10), .05); y.label(7.4, 1.35, 1.0, .24, .06, 'FYSIO', '#a9c9b0', '#0d1718'); y.label(7.4, 2.15, 1.0, .24, .06, 'FYSIO', '#a9c9b0', '#0d1718')
for p in ((556.8, 143.0), (554.8, 150.7), (562.5, 149.5), (551.8, 151.9)):
    y = nr(p); y.rect(.3, y.L - .3, .9, 2.75, HVID, .03); n = max(2, int(y.L / 1.2)); [y.rect(.4 + (y.L - .8) * i / n, .3 + (y.L - .8) * (i + 1) / n, 1.0, 2.65, GLASS, .045) for i in range(n)]
slut(h)
hk(N + 'FysioDanmark, hækken om haven', (562.9, 140.2), (567.0, 144.6), 1.1, 1.85, HG, 369)
h = ny(N + 'FysioDanmark, havelågen'); railing(h, (561.9, 138.8), (562.6, 139.6), 0, 1.9, (.42, .44, .45), .1); h.parts = [LineString([(561.9, 138.8), (562.6, 139.6)]).buffer(.05)]; slut(h)
h, F = rhx('FysioDanmark, carporten', ccw([(576.1, 154.6), (578.9, 157.6), (573.4, 162.6), (570.3, 159.4)]), 2.45, 2.75, (.045, .045, .048)); plan_(h, [y.a for y in F], 2.76, FELT); PP = [y.a for y in F]; h.parts = []
[(O4.ror(h, p, .07, 0, 2.45, (.045, .045, .048), 6), h.parts.append(Point(p).buffer(.1))) for p in ((578.6, 157.5), (573.4, 162.2), (576.0, 159.9))]; slut(h)
hk(N + 'FysioDanmark, hækken mod parken', (580.0, 157.5), (566.0, 170.6), 1.3, 1.8, HG, 370)

# ---- pavements, park, street furniture
[staak(74 + i, p, d, 6.5, .45) for i, (p, d) in enumerate(((vp(sv((573.3, 122.4)), -8.25), (-.7, .7)), (vp(sv((594.9, 143.9)), -8.25), (-.7, .7)), (vp(sv((613.0, 160.6)), -8.25), (-.7, .7)), (vp(sv((637.6, 183.9)), -8.25), (-.7, .7))))]
def pforbud(i, p, v=45): h = ny(N + 'parkering forbudt %d' % i); O4.ror(h, p, .03, 0, 2.75, (.52, .53, .54), 7); a = math.radians(v); u = (math.cos(a), -math.sin(a)); [(y := h.face((p[0] - u[0] * .3 * s + u[1] * -.04 * s, p[1] - u[1] * .3 * s - u[0] * -.04 * s), (p[0] + u[0] * .3 * s + u[1] * -.04 * s, p[1] + u[1] * .3 * s - u[0] * -.04 * s)), y.poly([(.3 + .29 * math.cos(math.pi * k / 8), 2.45 + .29 * math.sin(math.pi * k / 8)) for k in range(16)], (.42, .03, .03), .02), y.poly([(.3 + .22 * math.cos(math.pi * k / 8), 2.45 + .22 * math.sin(math.pi * k / 8)) for k in range(16)], (.03, .10, .42), .03), y.poly([(.12, 2.57), (.18, 2.63), (.48, 2.33), (.42, 2.27)], (.42, .03, .03), .04)) for s in (1, -1)]; h.parts = [Point(p).buffer(.06)]; slut(h)
pforbud(0, vp(sv((567.9, 135.6)), 4.75))
# ---- the mouth at Engboulevarden: narrow traffic island with keep-right and dead-end signs, hatching behind it
def tavle2(n, p, v, tegn): h = ny(N + n); O4.ror(h, p, .035, 0, 3.0, (.50, .51, .52), 7); a = math.radians(v); u = (math.cos(a), -math.sin(a)); y = h.face((p[0] - u[0] * .4 - u[1] * -.05, p[1] - u[1] * .4 + u[0] * -.05), (p[0] + u[0] * .4 - u[1] * -.05, p[1] + u[1] * .4 + u[0] * -.05)); tegn(y); h.parts = [Point(p).buffer(.06)]; slut(h)
BLS = (.012, .085, .36)
def _tegn(y):
    y.rect(.06, .74, 2.05, 2.75, (.7, .7, .7), .02); y.rect(.09, .71, 2.08, 2.72, BLS, .03); y.rect(.36, .44, 2.14, 2.46, (.7, .7, .7), .04); y.rect(.22, .58, 2.46, 2.56, (.42, .03, .03), .045); y.rect(.06, .74, 1.72, 2.0, BLS, .03); y.label(.4, 1.86, .62, .2, .04, 'Lukket område', '#f4f4f0', '')
    y.poly([(.4 + .38 * math.cos(math.pi * i / 10), .85 + .38 * math.sin(math.pi * i / 10)) for i in range(20)], (.7, .7, .7), .02); y.poly([(.4 + .35 * math.cos(math.pi * i / 10), .85 + .35 * math.sin(math.pi * i / 10)) for i in range(20)], BLS, .03); y.poly([(.20, 1.02), (.25, 1.07), (.52, .80), (.47, .75)], (.7, .7, .7), .045); y.poly([(.60, .65), (.60, .92), (.33, .65)], (.7, .7, .7), .045)
tavle2('tavlerne på hellen', vp(2.9, .75), 30, _tegn)
pass
def rk(n, A, Z, z=.55): h = ny(N + n); L = math.dist(A, Z); k = max(1, round(L / 2)); c = (.20, .15, .09); u = ((Z[0] - A[0]) / L, (Z[1] - A[1]) / L); P = [(A[0] + u[0] * L * i / k, A[1] + u[1] * L * i / k) for i in range(k + 1)]; [h.block(ccw([(p[0] - .07, p[1] - .07), (p[0] + .07, p[1] - .07), (p[0] + .07, p[1] + .07), (p[0] - .07, p[1] + .07)]), 0, z + .08, c) for p in P]; m = (-u[1] * .05, u[0] * .05); h.block(ccw([(A[0] + m[0], A[1] + m[1]), (A[0] - m[0], A[1] - m[1]), (Z[0] - m[0], Z[1] - m[1]), (Z[0] + m[0], Z[1] + m[1])]), z - .1, z + .04, c); h.parts = [LineString([A, Z]).buffer(.06)]; slut(h)      # low timber rail at the closed end
LE = S_[-1]; rk('bommen mod øst', vp(LE + 1.0, -2.2), vp(LE + 1.0, -8.0)); rk('bommen mod vest', vp(LE + 1.0, 2.2), vp(LE + 1.0, 7.0))
A0, A1 = sv((557.5, 103.5)), LE - .5
NYTRAE = [(629.5, 211.5, 1.15), (645.0, 228.0, 1.0), (648.5, 232.5, .95), (561.5, 106.5, .7), (566.5, 105.0, .75), (559.0, 148.0, .55), (553.0, 165.5, 1.0), (549.5, 161.5, .95)]; ART = [(629.5, 211.5, 1, 0), (645.0, 228.0, 2, 0), (648.5, 232.5, 2, 0), (559.0, 148.0, 2, 0), (549.5, 161.5, 2, 0)]; TREES = {}; SKILTE = []
CARS = [_bil(500 + i, sv(p), o, 0, j) for i, (p, o, j) in enumerate((((573.8, 129.5), -3.45, 1), ((590.9, 146.9), -3.45, 1), ((604.9, 158.7), -3.45, 1), ((640.0, 190.9), -3.45, 1), ((589.9, 156.5), 3.45, 1), ((577.5, 145.0), 3.45, -1), ((648.5, 210.0), 3.45, -1)))] + [(*p, a, 8611 + 977 * k) for p, a, k in (((586.9, 133.9), .74 + math.pi / 2, 510), ((598.0, 141.0), .74 + math.pi / 2, 511), ((574.9, 159.2), .74 + math.pi / 2, 512), ((616.3, 105.9 - 7.4), 1.55, 513))]
KLASSE = {41498228: 18}
STRIBER = [(7, [vp(s, -6.35) for s in led(A0, A1)], 3.7), (3, [vp(s, -4.45) for s in led(A0, A1)], .15), (7, [vp(s, 5.95) for s in led(33.0, A1)], 2.9), (3, [vp(s, 4.45) for s in led(33.0, A1)], .15)]
STRIBER += [(7, [vp(s, 5.75) for s in led(9.0, 33.0)], 2.5), (3, [vp(s, 4.45) for s in led(9.0, 33.0)], .15), (7, [vp(s, -5.6) for s in led(5.0, 30.0)], 2.2), (3, [vp(s, -4.45) for s in led(5.0, 30.0)], .15)]      # the mouth, along the white villa and the office garden
STRIBER += [(7, [vp(1.5, .75), vp(3.8, .75)], 1.1)]
STRIBER += [(1, [vp(3.9, 1.5), vp(13.5, .8)], .12), (1, [vp(3.9, .1), vp(13.5, .6)], .12)] + [(1, [vp(4.6 + 1.5 * i, 1.4 - .11 * i), vp(5.5 + 1.5 * i, .25 + .07 * i)], .42) for i in range(5)]
OSM = (336107480, 615806645, 513026140, 513026141, 615806739, 615806631, 615806879, 615807906, 615808348, 615806364, 615806520, 615805917, 615804167, 553338630, 615807855); CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
LAWNS = [Polygon([vp(s, 7.4) for s in led(sv((580.5, 158.0)), LE)] + [(648.0, 236.0), (612.0, 214.0), (585.0, 186.0), (569.0, 170.5)]), Polygon([(561.3, 138.4), vp(sv((566.5, 134.0)), 7.5), vp(sv((577.5, 145.5)), 7.5), (575.9, 154.0), (567.3, 145.0)]), Polygon([(562.0, 139.0), (567.0, 144.9), (558.0, 153.6), (552.3, 147.4)])]
GRUS_ = (126, 121, 112); PAVED = [(Polygon([(542.6, 116.4), vp(sv((550.0, 110.0)), 7.3), vp(sv((566.5, 134.0)), 7.3), (561.4, 138.2)]), (134, 130, 122)), (Polygon([vp(s, -8.1) for s in led(sv((571.8, 121.2)), sv((647.9, 189.0)))] + [(647.9, 190.0), (637.0, 181.4), (626.5, 172.8), (610.7, 157.7), (593.9, 141.5), (577.6, 123.9), (573.0, 119.0)]).buffer(0), GRUS_), (Polygon([(584.6, 131.0), (588.0, 135.3), (594.0, 129.5), (590.0, 125.8)]), GRUS_), (Polygon([(594.2, 141.3), (597.3, 144.9), (600.6, 141.6), (598.4, 139.2)]), (150, 147, 140)), (Polygon([(573.0, 119.5), (577.4, 123.6), (582.0, 119.4), (577.0, 115.6)]), GRUS_), (Polygon([(576.0, 154.3), vp(sv((582.0, 153.0)), 7.3), vp(sv((585.0, 156.0)), 7.3), (579.2, 157.6), (573.5, 162.8), (570.2, 159.3)]), (120, 117, 111)), (Polygon([(602.0, 90.0), (602.0, 101.5), (626.5, 101.0), (630.0, 90.0), (612.0, 86.5)]), (104, 102, 99))]
EGNE = Polygon([vp(s, 13) for s in led(30, LE + 4)] + [vp(s, -14) for s in led(30, LE + 4)][::-1]).buffer(0)
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
# collision outlines are kept off the pavements, so they can be ridden
_ST = unary_union([Polygon([vp(s, a) for s in led(A0, A1)] + [vp(s, c) for s in led(A0, A1)][::-1]).buffer(0) for a, c in ((-4.3, -7.9), (4.9, 7.5))])
for h in HOUSES:
    P = []
    for g in h.parts or []:
        if g.area < .25 or not g.intersects(_ST): P.append(g); continue
        d = g.difference(_ST); P += [x for x in getattr(d, 'geoms', [d]) if x.geom_type == 'Polygon' and x.area > .01]
    h.parts = P or h.parts
