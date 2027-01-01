# Søndergade from Skolegade to Nørregadepladsen: nos. 1-19 with their garages, the brick wall of the lawyers' house, the spruce in its box, hedges and signs at the car park.
# Seen on Street View October 2025. Guessed: all backs and yards. The island round the spruce is smaller than in reality, so that the traffic can pass.
import noerre, sys, types
globals().update({k: v for k, v in vars(noerre).items() if not k.startswith('__')})
JJ = sys.modules['jesjessen']; J2 = sys.modules['jesjessen2']; TV1 = sys.modules['tvaer']; TV3 = sys.modules['tvaer3']
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(102)
N = 'Søndergade '
# t = metres from Skolegade along the map's middle line (straight), o > 0 = NORTH; the carriageway lies from -2.7 to 3.7
pt = _retv = _blid = lambda t, o: (259.9 + .8192 * t + .5736 * o, -1.3 - .5736 * t + .8192 * o); _S = [0, 111.9]; _W = [pt(0, 0), pt(111.9, 0)]; _st1 = lambda a, b_, X=(): [a, b_]
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kv kl nord syd rh _bil _P M skilt hajer liste brev krat roere fladh skab kugle vejnavn lygte pullert'); _om(J2, '_flade _ring'); _om(O2, 'streg langs'); _om(TV1, 'hm'); _om(TV3, 'forbud'); _om(sys.modules['noerre'], 'no_ fl dk hus_ sten plk pskilt bolge rude')
STRIBER = []; FO = 5.35; GH_ = (.60, .60, .585)
def hus1(n, t0, t1, c, tag, door, dc, ww, wf=W, e=3.05, pc=SOP, sill=ZKG, pz=.24, lt=None, kv_=None, sk=None, gav=None, nz=2, glas=None):      # one small house: eaves moulding, arched windows, door with a step
    BUND[0] = sill; h, q, L, F, X = no_(n, t0, t1, FO, 7.7, e, c); f = F[0]; hus_(h, q, L, F, e, 3.9, 7.7, c, tag, pc, pz, gav); m = tuple(min(.8, 1.04 * v) for v in c[:3])
    f.box(0, L, e - .36, e - .27, m, .05, 0); f.box(0, L, e - .27, e - .05, m, .1, 0)
    f.rect(X(door) - .5, X(door) + .5, .1, 2.58, tuple(.8 * v for v in c[:3]), .006); doer(f, X(door), .24, 2.2, .78, dc, .03, glas); f.rect(X(door) - .39, X(door) + .39, 2.23, 2.5, dc, .03); [f.rect(X(door) + a, X(door) + a + .32, 2.28, 2.46, GLB, .045) for a in (-.34, .02)]; trappe_(f, X(door), 1.25, .22, (.30, .27, .24), 1)
    for a, b_, z0, z1, k in ww:
        if k == 2: buet(f, X((a + b_) / 2), z0, z1, b_ - a, 2, 1, wf, .07, 6, .05); [f.rect(X(a) + .03, X(b_) - .03, z0 + (z1 - z0) * u, z0 + (z1 - z0) * u + w_, wf, .1) for u, w_ in ((.66, .08), (.33, .03))[:nz - 1]]
        else: win(f, X(a), X(b_), z0, z1, k, 3, wf, wf)
        f.box(X(a) - .08, X(b_) + .08, z0 - .12, z0 - .02, sill, .1, 0)
    if lt: lys(h, f, X(lt), e, 3.9, 3.85, .5, .7, .8)
    if kv_: dk(h, f, X(kv_[0]), e + .72, kv_[1], 1.45, kv_[2], kv_[3], kv_[4], kv_[5], 2, kv_[3], W, .25)
    if sk: skorst(h, f, X(sk[0]), 3.9, e + 3.3, e + 4.4, sk[1], .55)
    f.label(X(door) + .02, 2.655, .19, .13, .08, n, '#e8e8e6', '#20263a'); return h, F, X, L
def gar(n, t0, t1, c, z, port, dor, pc, dc, kap=None, bol=False, pk=6, plig=None):                                                   # garage and yard door in a wall, tiled cap or a plain edge
    h, q, L, F, X = no_(n, t0, t1, FO + .03, 5.5, z, c); f = F[0]; fladt(h, F, z + .05, kap and c or tuple(.8 * v for v in c[:3]), FELT)
    if kap: h.slope([(*q(0, -.12), z), (*q(L, -.12), z), (*q(L, .3), z + .2), (*q(0, .3), z + .2)], kap); h.slope([(*q(L, .55), z + .05), (*q(0, .55), z + .05), (*q(0, .3), z + .2), (*q(L, .3), z + .2)], kap)
    if bol: bolge(f, 0, L, .05, z - .02, c, .012, .15)
    for (a, b_), k, pr in ((port, pc, pk), (dor, dc, 0)):
        f.rect(X(a) - .06, X(b_) + .06, 0, 2.02, tuple(.6 * v for v in k), .02); f.rect(X(a), X(b_), .06, 1.97, k, .035)
        if pr > 0: [f.rect(X(a), X(b_), .06 + 1.91 * i / pr, .072 + 1.91 * i / pr, tuple(.72 * v for v in k), .045) for i in range(1, pr)]
        elif pr < 0 or bol: [f.rect(X(a) + .15 * i, X(a) + .15 * i + .014, .06, 1.97, tuple(.72 * v for v in k), .045) for i in range(1, int((b_ - a) / .15) + 1)]
        else: [f.rect(X(a) + (b_ - a) * u, X(a) + (b_ - a) * (u + .34), z_, z_ + .34, tuple(.86 * v for v in k), .045) for u in (.12, .54) for z_ in (.2, .65, 1.1, 1.52)]
    plig and plint(F[:1], .24, plig); slut(h)
BG1, GN3, LB5, LY7, GU9_, HV11, OR13, RO15, HV17, GN19 = (.640, .530, .415), (.225, .255, .200), (.560, .585, .660), (.690, .640, .615), B(.690, .480, .160), B(.700, .700, .680), (.730, .490, .235), (.620, .550, .515), B(.690, .690, .670), B(.395, .435, .385)
SKF, MGR, BRV = (.30, .33, .36), (.055, .080, .032), (.075, .068, .055)
GRA = (.42, .46, .50); HVD = (.70, .70, .68)
# ---- nos. 1 to 19
h, F, X, L = hus1('1', 8.5, 15.05, BG1, ORO5, 14.0, GRA, [(10.0, 12.2, 1.04, 2.33, 4)], GH_, 3.05, GRP, (.20, .13, .10), .16, 11.9, None, (11.0, MUA)); wn(F[3], (2.9, 4.8), ((3.9, 4.9),), .8, 2, 2, W); F[0].rect(.25, .95, 2.42, 2.58, (.42, .43, .43), .04); F[0].label(.6, 2.5, .62, .13, .05, 'Søndergade', '#16181a', ''); roere(F[0], (.06,), 2.9); slut(h)
h, F, X, L = hus1('3', 15.05, 21.1, GN3, ORO5, 16.3, GH_, [(18.1, 19.75, 1.04, 2.25, 4)], GH_, 3.05, GRP, (.34, .12, .07), .2, 17.6, (19.4, 1.45, .55, (.17, .20, .205), (.13, .16, .165), 3), (19.0, MUA)); wn(F[1], (3.0, 4.8), ((3.8, 4.9),), .8, 2, 2, W); F[0].box(X(19.95), X(20.3), .3, .72, (.03, .05, .04), .14, .02); roere(F[0], (L - .05,), 2.9); slut(h)
gar('3, garagen', 21.1, 24.62, B(.255, .285, .225), 2.42, (22.2, 23.95), (21.15, 21.95), HVD, HVD, ORO5, pk=4); gar('5, garagen', 24.62, 28.4, LB5, 2.42, (24.85, 26.4), (26.95, 27.65), (.62, .63, .64), HVD, ORO5, pk=5, plig=SOP)
V5 = [(29.55, 30.45), (31.3, 32.2)]; h, F, X, L = hus1('5', 28.4, 34.55, LB5, ORO5, 33.5, HVD, [(a, b_, 1.1, 2.47, 2) for a, b_ in V5], W, lt=32.2, sk=(31.3, MUA)); wn(F[3], (2.9, 4.8), ((3.9, 5.0),), .8, 2, 2, W); roere(F[0], (.06,), 2.9); slut(h)
h, F, X, L = hus1('7', 34.55, 41.05, LY7, ORO5, 35.75, HVD, [(a, b_, 1.1, 2.47, 2) for a, b_ in ((37.3, 38.25), (39.1, 40.05))], W, sill=W, lt=37.6, kv_=(39.2, 1.6, .6, (.105, .125, .145), (.125, .135, .145), 3), sk=(36.2, TGD), nz=2); roere(F[0], (L - .06,), 2.9); F[0].box(X(38.5), X(38.95), 0, .6, (.07, .06, .05), .4, .05); F[0].box(X(38.95), X(39.45), 0, .72, (.085, .100, .070), .45, .05); slut(h)
gar('7, garagen', 41.05, 44.6, B(.690, .640, .615), 2.45, (42.1, 43.95), (41.15, 41.85), (.68, .66, .60), (.68, .66, .60), ORO5, pk=5, plig=SOP); gar('9, garagen', 44.6, 47.8, (.690, .480, .160), 2.45, (44.85, 46.75), (47.0, 47.6), HVD, HVD, None, pk=6)
h, F, X, L = hus1('9', 47.8, 54.2, GU9_, ORO5, 53.45, HVD, [(a, b_, 1.1, 2.47, 2) for a, b_ in ((48.95, 49.85), (50.95, 51.85))], W, sill=W, kv_=(49.6, 2.0, .12, (.56, .55, .55), (.30, .31, .31), 4), sk=(51.0, B(.42, .32, .15))); wn(F[3], (2.9, 4.8), ((3.9, 5.0),), .8, 2, 2, W); roere(F[0], (.06,), 2.9); slut(h)
h, F, X, L = hus1('11', 54.2, 60.8, HV11, ORO5, 55.3, (.40, .47, .56), [], SKF, 3.05, GRP, SKF, .2, 57.4, None, (54.7, B(.42, .34, .20))); f = F[0]; win(f, X(57.35), X(59.15), 1.06, 2.35, 1, 1, SKF, SKF); [f.rect(X(57.4) + .11 * i, X(57.4) + .11 * i + .012, 1.12, 2.3, (.40, .41, .41), .09) for i in range(1, 16)]; [f.rect(X(57.4), X(59.1), 1.1 + .17 * i, 1.11 + .17 * i, (.40, .41, .41), .09) for i in range(1, 7)]
f.box(X(57.25), X(59.25), .94, 1.04, SKF, .1, 0); wn(F[1], (3.0, 4.8), ((3.8, 4.9),), .9, 1, 1, SKF); f.box(X(59.3), X(60.0), .02, .78, MGR, .55, .05); roere(f, (L - .12,), 2.9, (.11, .05, .035)); slut(h)
gar('11, garagen', 60.8, 64.4, (.255, .320, .390), 2.5, (61.95, 64.15), (60.9, 61.7), (.44, .45, .49), (.44, .45, .49), None, True, -1); gar('13, garagen', 64.4, 68.4, OR13, 2.45, (65.2, 67.2), (67.65, 68.3), MGR, MGR, ORO5, pk=13, plig=GRP)
h, F, X, L = hus1('13', 68.4, 74.7, OR13, ORD, 73.45, MGR, [(a, b_, 1.1, 2.47, 2) for a, b_ in ((69.35, 70.25), (71.1, 72.0))], MGR, 3.05, GRP, SOP, .2, 72.1, glas=True); f = F[0]; [f.rect(X(70.5) + .11 * i, X(70.5) + .11 * i + .012, .25, 1.7, (.16, .16, .15), .05) for i in range(4)]; [f.rect(X(70.48), X(70.88), .4 + .32 * i, .412 + .32 * i, (.16, .16, .15), .05) for i in range(5)]
f.box(X(72.3), X(72.62), .95, 1.35, (.30, .33, .36), .13, 0); f.box(X(74.25), X(74.68), .03, .55, (.045, .046, .045), .4, .05); wn(F[3], (3.0, 4.8), ((3.9, 5.0),), .8, 2, 2, MGR); roere(f, (.06,), 2.9); slut(h)
h, F, X, L = hus1('15', 74.7, 81.0, RO15, ORO5, 75.75, HVD, [(a, b_, 1.1, 2.47, 2) for a, b_ in ((77.3, 78.2), (79.1, 80.0))], W, sill=W, lt=77.5, sk=(79.2, TGD), nz=3); f = F[0]; f.box(0, L, 2.78, 3.0, (.66, .66, .66), .12, 0); f.box(X(74.8), X(75.2), 1.1, 1.42, (.34, .31, .27), .2, 0); f.box(X(77.65), X(78.1), .02, .8, (.095, .110, .075), .45, .05); f.box(X(78.35), X(78.7), .02, .75, (.07, .065, .055), .4, .05); roere(f, (L - .1,), 2.9); slut(h)
gar('15, skuret', 81.0, 84.4, (.500, .440, .375), 2.4, (81.95, 84.0), (81.05, 81.8), (.480, .420, .355), (.480, .420, .355), None, True, -1); gar('17, garagen', 84.4, 87.85, (.040, .055, .030), 2.35, (84.75, 86.5), (86.8, 87.35), (.105, .150, .070), (.105, .150, .070), None, True, 4)
GUG = B(.300, .250, .150); h, F, X, L = hus1('17', 87.85, 94.75, HV17, ORO5, 93.9, (.080, .085, .050), [(a, b_, 1.1, 2.47, 2) for a, b_ in ((88.9, 89.95), (91.6, 92.65))], BRV, sill=(.27, .20, .15), lt=91.5, sk=(90.9, B(.40, .28, .16)), gav=GUG, nz=3, glas=True); F[3].rect(0, F[3].L, 0, 3.05, GUG, .01); wn(F[3], (2.9, 4.6), ((3.7, 4.9),), .95, 1, 1, BRV); roere(F[0], (.06,), 2.9); slut(h)
h, F, X, L = hus1('19', 94.75, 101.2, GN19, ORO5, 96.05, HVD, [(a, b_, 1.1, 2.47, 2) for a, b_ in ((97.55, 98.5), (99.3, 100.25))], W, sill=(.36, .39, .37), pc=GRP, lt=97.9, sk=(99.0, B(.42, .32, .17)), nz=2); f = F[0]; wn(F[1], (2.9, 4.8), ((3.8, 5.0),), .9, 2, 2, W); f.box(X(100.25), X(100.95), .02, .78, MGR, .55, .05); [f.rect(X(t), X(t) + .12, .5, .62, (.10, .10, .09), .03) for t in (98.0, 99.8)]; roere(f, (L - .05,), 2.9); slut(h)
# ---- the wooden garage on the corner of the car park, the hedge and the dark fence behind it
PLA = (.235, .240, .120); h, q, L, F, X = no_('19, trægaragen', 101.25, 105.4, FO + .03, 8.6, 2.2, PLA); f, r, b, l = F; h.slope([(*q(-.1, -.15), 2.62), (*q(L + .15, -.15), 2.3), (*q(L + .15, 8.7), 2.3), (*q(-.1, 8.7), 2.62)], (.33, .12, .065)); f.poly([(0, 2.15), (L, 2.15), (L, 2.26), (0, 2.58)], PLA, 0); b.poly([(0, 2.15), (L, 2.15), (L, 2.58), (0, 2.26)], PLA, 0); l.rect(0, l.L, 2.15, 2.6, PLA)
[[y.rect(0, y.L, .12 + .125 * i, .134 + .125 * i, (.105, .110, .055), .012) for i in range(17)] for y in F]; f.rect(X(102.5), X(104.75), .05, 2.0, (.285, .285, .155), .04); [f.rect(X(102.5) + .14 * i, X(102.5) + .14 * i + .012, .05, 2.0, (.12, .12, .065), .05) for i in range(1, 16)]; f.box(0, L, 2.05, 2.17, PLA, .07, 0); roere(r, (.25,), 2.2); slut(h)
hk(N + '19, den høje hæk mod parkeringspladsen', pt(104.7, 14.3), pt(104.7, 25.5), 1.2, 2.0, (.045, .075, .022), 14001); plk('19, det mørke plankeværk mod parkeringspladsen', [(105.0, 25.7), (104.9, 41.0), (104.8, 48.0)], 1.75, (.060, .050, .038)); [krat('19, træerne bag hækken %d' % i, t - 1.4, t + 1.4, o, 2.8, z, c, 14002 + i) for i, (t, o, z, c) in enumerate(((102.3, 17.0, 4.6, (.055, .085, .025)), (102.0, 21.5, 5.0, (.090, .100, .028)), (102.4, 27.0, 4.2, (.190, .140, .028))))]
# ---- back wings as on the map
[fl(*a) for a in (('1B', 8.8, 20.0, 18.0, 22.4, 2.7, 1.9, BG1, ORO5, 's'), ('5, baghuset', 28.6, 32.5, 13.15, 19.0, 2.6, 1.4, LB5, ORO5), ('9, baghuset', 38.2, 44.6, 14.0, 22.6, 2.8, 1.9, GU9_, ORO5), ('11, baghuset', 54.3, 59.2, 15.5, 23.2, 2.6, 1.6, HV11, ORO5), ('13, baghuset', 64.8, 70.8, 13.2, 23.1, 2.6, 1.7, OR13, ORD), ('15, baghuset', 77.3, 81.2, 13.15, 16.3, 2.4, 0, RO15, ORO5), ('19, baghuset', 91.5, 98.6, 13.15, 23.6, 2.7, 1.9, GN19, ORO5))]
# ---- south side: the panelled brick wall of the lawyers' house, its gate, the gable with their name
TGM = B(.440, .165, .080); TGL = B(.475, .190, .095)
def tegl(n, t0, t1, o, z, k):
    h = ny(N + n); q = Q(pt(t0, o), pt(t1, o)); L = t1 - t0
    for a, b_ in ((t0, t1), (t1, t0)):
        y = h.face(pt(a, o + (.19 if a > b_ else -.19)), pt(b_, o + (.19 if a > b_ else -.19))); y.rect(0, L, 0, z, TGM, 0); y.box(0, L, 0, .16, (.42, .40, .36), .07, 0); y.box(0, L, z - .16, z, TGL, .07, 0); [y.box(L * i / k - (.12 if i else 0), L * i / k + (.12 if i < k else 0), .16, z - .1, TGL, .07, 0) for i in range(k + 1)]
    for s in (1, -1): h.slope([(*pt(t0 if s > 0 else t1, o - s * .34), z - .03), (*pt(t1 if s > 0 else t0, o - s * .34), z - .03), (*pt(t1 if s > 0 else t0, o), z + .15), (*pt(t0 if s > 0 else t1, o), z + .15)], (.20, .085, .055))
    [h.face(pt(t, o + s * .19), pt(t, o - s * .19)).rect(0, .38, 0, z + .1, TGM) for t, s in ((t0, 1), (t1, -1))]; h.parts = [_P((t0, o - .2), (t1, o - .2), (t1, o + .2), (t0, o + .2))]; slut(h)
tegl('advokaternes mur 1', 26.2, 42.2, -5.35, 2.5, 6); tegl('advokaternes mur 2', 42.2, 45.0, -5.35, 1.95, 1); tegl('advokaternes mur 3', 47.8, 55.6, -5.35, 1.95, 3)
plk('advokaternes sorte låge', [(24.9, -5.35), (26.2, -5.35)], 2.3, (.030, .032, .035)); plk('advokaternes grå plankeværk', [(55.8, -5.5), (55.9, -14.0), (56.3, -30.0)], 1.8, (.060, .070, .085)); h = ny(N + 'advokaternes flagstang'); O4.ror(h, pt(36.5, -7.2), .06, 0, 7.6, W, 8); [y.poly([(.05, 7.4), (.05, 4.6), (.35, 4.9), (.42, 6.6)][::-1 if 0 else 1], (.24, .27, .40), .01) for y in (h.face(pt(36.5, -7.2), pt(37.5, -7.2)),)]; h.parts = [Point(pt(36.5, -7.2)).buffer(.1)]; slut(h)
BOH = (.165, .135, .030); HE_ = ((56.3, 59.6), (65.4, 74.7), (81.5, 92.2)); [hk(N + 'bøgehækken ved parkeringspladsen %d' % i, pt(a, -4.75), pt(b_, -4.75), 1.3, 1.05, BOH, 14010 + i) for i, (a, b_) in enumerate(HE_)]
def sp(n, t, o, txt='Parkering'):
    h = ny(N + n); O4.ror(h, pt(t, o), .035, 0, 1.5, (.35, .36, .37), 6)
    for a, b_ in ((t - .3, t + .3), (t + .3, t - .3)): y = h.face(pt(a, o), pt(b_, o)); y.rect(0, .6, 1.25, 2.1, (.016, .017, .019), .05); y.label(.3, 1.85, .34, .38, .06, 'P', '#f2f2f0', ''); y.label(.3, 1.5, .5, .13, .06, 'Privat', '#dcdcda', ''); [y.rect(.08, .52, z, z + .025, (.5, .5, .5), .06) for z in (1.3, 1.37)]
    h.parts = [Point(pt(t, o)).buffer(.05)]; slut(h)
[sp('det sorte P-skilt %d' % i, t, -4.1) for i, t in enumerate((59.3, 65.7, 81.8, 92.0))]
def blaagran(n, p, z, w, c, seed, z0=1.7, E=30):                                          # broad blue spruce: many thin drooping branches with short side twigs
    R_ = random.Random(seed); h = ny(n)
    for e in range(E):
        t = e / E; r0 = w / 2 * (1 - t) ** .7 * (.72 + .28 * min(1, t * 7)); zz = z0 + (z - z0) * t; m = max(6, int(15 - 8 * t)); v0 = R_.uniform(0, 6)
        for j in range(m):
            v = v0 + 2 * math.pi * j / m + R_.uniform(-.2, .2); r_ = r0 * R_.uniform(.6, 1.2); hz = R_.uniform(-.2, .25); up = .35 * t; K = 8; col = tuple(R_.uniform(.6, 1.35) * k for k in c); P3 = lambda k, off, dz: (p[0] + k * math.cos(v) - off * math.sin(v), p[1] + k * math.sin(v) + off * math.cos(v), zz + hz + up * k - .05 * k * k / max(1, r_) + dz)
            for i in range(K):
                a, b_ = r_ * (i / K) ** .8, r_ * ((i + 1) / K) ** .8; wa, wb = [.10 + .34 * u * (1.15 - u) * min(1.6, r_ / 2) for u in (i / K, (i + 1) / K)]
                for s_ in (-1, 1): q_ = [P3(a, 0, .05), P3(a + .18, s_ * wa * 1.7, -.10), P3(a + .30, s_ * wa * 1.5, -.10), P3(b_, 0, .05)]; h.quad(q_, col); h.quad(q_[::-1], tuple(.8 * k for k in col))
    O4.ror(h, p, .2, 0, z0 + (z - z0) * .55, (.085, .066, .052), 8); h.parts = [Point(p).buffer(.3)]; slut(h)
# ---- the spruce in its wooden box on the little island at Skolegade
h = ny(N + 'plantekassen med gran'); R_ = [pt(7.2 + 1.2 * math.cos(math.pi / 3 * k + .25), -4.35 + 1.0 * math.sin(math.pi / 3 * k + .25)) for k in range(6)]; h.block(R_, 0, .78, (.235, .205, .145), (.10, .055, .035)); E_ = [h.face(a, b_) for a, b_ in zip(R_, R_[1:] + R_[:1])]; [[y.box(-.06, y.L + .06, z, z + .15, (.285, .255, .185), .045, 0) for z in (.02, .21, .40, .59)] for y in E_]; h.parts = [Polygon(R_)]; slut(h)
blaagran('Søndergade 1, blågranen', pt(7.2, -4.35), 8.4, 7.6, (.090, .130, .118), 14030)
pl('øen med chaussesten', [(4.9, -5.3), (12.6, -5.3), (13.6, -4.4), (12.4, -3.35), (6.0, -3.2), (4.9, -4.1)], (.215, .185, .160), .085)
# ---- small things on the pavement
def pul(n, t, o): h = ny(N + n); O4.ror(h, pt(t, o), .11, 0, .78, (.28, .285, .29), 10); O4.ror(h, pt(t, o), .114, .48, .62, (.48, .035, .03), 10); O4.ror(h, pt(t, o), .114, .3, .42, (.70, .36, .02), 10); h.parts = [Point(pt(t, 5.6)).buffer(.03)]; slut(h)
pul('pullert 1', 18.9, 3.7); pul('pullert 2', 29.5, 3.7)
h = ny(N + 'færdselsspejlet'); O4.ror(h, pt(44.55, 5.1), .045, 0, 2.5, (.38, .40, .41), 8); y = h.face(pt(45.0, 5.0), pt(44.1, 5.0)); y.poly([(.45 + .44 * math.cos(k * math.pi / 10), 2.62 + .32 * math.sin(k * math.pi / 10)) for k in range(20)], (.05, .05, .05), .02); y.poly([(.45 + .39 * math.cos(k * math.pi / 10), 2.62 + .27 * math.sin(k * math.pi / 10)) for k in range(20)], (.42, .46, .50), .03); h.parts = [Point(pt(44.55, 5.6)).buffer(.03)]; slut(h)
[forbud(40 + i, t, 5.1) for i, t in enumerate((24.72, 84.3))]; [lygte(1370 + i, t, 5.05) for i, t in enumerate((35.0, 65.0))]
CARS = [_bil(345 + i, t, -1.85, 1, 0) for i, t in enumerate((50.5,))]; CARS = []
EGNE = _P(*rk(6, 104, -3.4, 5.2))

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
_ST = unary_union([_P(*rk(6.0, 109.0, 3.0, FO)), _P(*rk(15, 56, -5.15, -3.0))])
for h in HOUSES:                                                                         # keep the collision grid off the pavements
    P = []
    for g in h.parts:
        if g.area < .25 or not g.intersects(_ST.buffer(.5)): P.append(g); continue
        d = g.difference(_ST.buffer(.55)); P += [x for x in getattr(d, 'geoms', [d]) if x.geom_type == 'Polygon' and x.area > .01]
    h.parts = P or h.parts
OSM = (); CLEAR = []
PAVED = [(_P(*rk(*a)), c) for a, c in (((7.5, 106.0, 3.0, 5.6), (132, 127, 117)), ((14, 56, -5.6, -3.0), (132, 127, 117)), ((105.4, 107.2, 5.4, 48), (150, 142, 130)))]
LAWNS = [_P(*rk(*a)) for a in ((9, 27, 13.5, 17.6), (34, 52, 24, 30), (66, 90, 24, 36), (45, 54, 13.5, 22))]
TREES = {2321034418: 0}; NYTRAE = [(*pt(84.3, -5.2), .5), (*pt(40, 27), .8), (*pt(74, 30), .9), (*pt(88, 28), .7), (*pt(47.5, -9.0), .6)]; ART = [(*pt(84.3, -5.2), 0, 2)]; SKILTE = []; KLASSE = {}
