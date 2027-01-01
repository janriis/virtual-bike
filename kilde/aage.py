# Aage Sørensensgade, the north side: the terraced houses 1-3 at Enighedsvej, the garage and gable at Hans Ditlevsensgade, nos. 5 and 7, the houses between the two side arms.
# Seen on Street View October 2025. Guessed: all backs, the insides of the gardens, the houses down the two side arms (no pictures there).
import kringel as KR0, sys, types
globals().update({k: v for k, v in vars(KR0).items() if not k.startswith('__')})
JJ = sys.modules['jesjessen']; J2 = sys.modules['jesjessen2']; GL = sys.modules['groenland']
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(93)
N = 'Aage Sørensensgade '
_W = [(1148.6, -706.6), (1155.1, -707.8), (1178.8, -712.3), (1203.4, -716.9), (1232.1, -722.3), (1278.6, -730.6), (1322.1, -738.4), (1346.6, -742.9), (1367.3, -744.9), (1388.0, -746.4), (1397.5, -746.8), (1405.6, -747.0), (1437.0, -747.8), (1485.9, -749.1)]; _S = [0]     # the OLD map line; the real middle of the road lies .65 m further north, and by_osm.json was moved there by hand
for _a, _b in zip(_W, _W[1:]): _S.append(_S[-1] + math.dist(_a, _b))
def _retv(t, o):                                                                        # t = metres east from Enighedsvej, o = metres NORTH of the old line (south is negative)
    i = max([j for j in range(len(_W) - 1) if t >= _S[j]] or [0]); a, b = _W[i], _W[i + 1]; l = math.dist(a, b); u = ((b[0] - a[0]) / l, (b[1] - a[1]) / l); s = t - _S[i]; return a[0] + u[0] * s - u[1] * o, a[1] + u[1] * s + u[0] * o
def _geh(j):
    def n(k): a, b = _W[k], _W[k + 1]; l = math.dist(a, b); return -(b[1] - a[1]) / l, (b[0] - a[0]) / l
    if j in (0, len(_W) - 1): return n(0 if j == 0 else j - 1)
    a, b = n(j - 1), n(j); d = 1 + a[0] * b[0] + a[1] * b[1]; return (a[0] + b[0]) / d, (a[1] + b[1]) / d
_M = [_geh(j) for j in range(len(_W))]
def _blid(t, o):
    i = max([j for j in range(len(_W) - 1) if t >= _S[j]] or [0]); k = (t - _S[i]) / (_S[i + 1] - _S[i]); a, b = ((_W[j][0] + _M[j][0] * o, _W[j][1] + _M[j][1] * o) for j in (i, i + 1)); return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
pt = _blid
_st1 = lambda a, b_, X=(): sorted({a, b_, *[s for s in (*_S[1:-1], *X) if a + .3 < s < b_ - .3]})
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu port stakit kv kl nord syd rh wn kasse erker skilt_ned _bil win _P M fri skilt hae hae2 hajer vejnavn traad pullert malet gran liste brev krat bl stang kampe roere lygte fladh cport fgavl rund skab kugle spande'); _om(J2, '_flade _ring kugle'); _om(GL, 'flag'); _om(O2, 'streg langs'); _om(KR0, 'hm fuge')
if 'spande' in vars(JJ): spande = JJ.spande
STRIBER = []; BUND[0] = None
YGB, YGB2, DRB, YEB = B(.47, .345, .190), B(.44, .330, .195), B(.36, .120, .085), B(.56, .430, .225)
ORT, RDT, GRB, MBR = (.50, .165, .070), (.36, .115, .065), (.235, .232, .225), (.115, .070, .045)
SRB, SBR, HGR, GRK = (.030, .032, .034), (.040, .042, .045), (.085, .088, .090), (.33, .32, .29)
GRS_, FLG, BRS = (.285, .272, .245), (.255, .243, .222), (.235, .165, .125)
HA1, HA2, HA3 = (.052, .090, .028), (.070, .112, .034), (.090, .125, .040)

# ================= the corner at Enighedsvej: board fence, black carport with firewood
liste('1, det gråsorte plankeværk', [(18.2, 7.9), (22.5, 7.9), (27.2, 7.9)], 1.96, HGR)
cport('1, den sorte carport', 27.4, 30.2, 8.0, 20.0, 2.45, SRB, FELT); h, F = fladh('1, skuret bag carporten', 26.5, 29.8, 14.5, 22.8, 2.35, SRB, SRB); slut(h)
h = ny(N + '1, brændestablen'); [(kl(h, 27.7, 29.3, 13.6, 14.4, .1 + i * .18, .26 + i * .18, ((.34, .25, .15), (.28, .20, .12), (.38, .29, .18))[i % 3])) for i in range(9)]; h.parts = [Polygon([pt(*p) for p in rk(27.7, 29.3, 13.6, 14.4)])]; slut(h)
krat('1, busken bag plankeværket', 19.5, 22.5, 9.6, 2.4, 2.9, HA1, 10960); krat('1, busken bag plankeværket 2', 23.2, 26.0, 9.8, 2.2, 2.5, HA3, 10961)

# ================= nos. 1-3: three low yellow-brown terraced homes, the middle one with a higher roof
pt = _retv
def taghus(n, t0, t1, o, D, e, r_, sk=None):
    h, q, L, F = nord(N + n, t0, t1, o, D, e, YGB); f, r, b, l = F; sadel(h, q, 0, L, 0, D, e, r_, ORT, 's', YGB, .22, None); plint(F, .22, (.30, .29, .27)); f.box(-.1, L + .1, e - .14, e, (.36, .36, .35), .3, .12); bagside(b, 1.2, 2.4)
    if sk: skorst(h, f, *sk)
    return h, q, L, F
BR1 = (.050, .062, .048); SL3 = (.24, .13, .085)
h, q, L, F = taghus('1 og 3, den høje midte', 36.0, 48.9, 9.9, 8.1, 3.0, 3.6, (7.1, 3.6, 6.2, 7.7, YGB2, .8)); f = F[0]; X = lambda t: t - 36.0
[(win(f, X(a), X(b_), 1.3, 2.65, 2, 2, c), f.box(X(a) - .05, X(b_) + .05, 1.2, 1.3, SL3, .08, 0)) for a, b_, c in ((37.6, 38.7, BR1), (39.95, 41.05, BR1), (42.45, 43.55, W), (44.9, 46.0, W))]; lys(h, f, X(39.3), 3.0, 3.6, 4.05, .6, .85, 1.1); roere(f, (X(41.7), X(37.2), X(46.7)), 2.95); slut(h)
h, q, L, F = taghus('1', 31.5, 37.05, 9.4, 6.1, 3.0, 2.9); f = F[0]; X = lambda t: t - 31.5
[win(f, X(a), X(b_), 1.75, 2.5, 1, 1, BR1) for a, b_ in ((31.9, 32.65), (33.9, 34.35), (34.9, 35.35))]; doer(f, X(36.45), .1, 2.3, .9, BR1, .05, True); f.label(X(35.75), 2.45, .2, .16, .03, '1', '#e9e6dc', '#20242a'); wn(F[3], (2.0, 4.2), ((1.2, 2.4),), .9, 2, 1, BR1); skorst(h, f, 2.2, 1.9, 4.6, 5.0, (.28, .28, .28), .25); slut(h)
h, q, L, F = taghus('3', 46.85, 52.9, 9.3, 6.2, 3.0, 2.9); f = F[0]; X = lambda t: t - 46.85; doer(f, X(47.35), .1, 2.35, .9, W, .05, True); f.rect(X(47.1), X(47.6), 1.2, 2.2, GLB, .07); f.label(X(48.3), 2.45, .2, .16, .03, '3', '#e9e6dc', '#20242a'); [win(f, X(a), X(b_), 1.75, 2.5, 1, 1, W) for a, b_ in ((48.7, 49.2), (49.75, 50.2), (51.8, 52.4))]; wn(F[1], (2.0, 4.2), ((1.2, 2.4),), .9, 2, 1, W); slut(h)
for i, (a, b_) in enumerate(((31.3, 33.5), (42.2, 44.7), (47.6, 48.9))): h, q, L, F = nord(N + '1-3, udhuset %d' % i, a, b_, (15.6, 18.0, 15.5)[i], (8.0, 5.5, 2.4)[i], 2.4, YGB2); fladt(h, F, 2.5, (.30, .30, .29), FELT); slut(h)
pt = _blid
[hk(N + '1, den lave klippede hæk %d' % i, pt(*A), pt(*B_), 1.0, .8, HA2, 10962 + i) for i, (A, B_) in enumerate((((30.6, 7.8), (35.1, 7.8)), ((36.6, 7.8), (41.3, 7.8)), ((30.9, 8.3), (31.1, 9.3))))]; krat('1, den runde busk', 33.3, 35.0, 8.9, 1.3, 1.35, HA1, 10965)
h = ny(N + '1, affaldsspandene'); [(kl(h, t, t + .5, 7.4, 8.0, .05, 1.0, c), kl(h, t - .02, t + .52, 7.36, 8.04, 1.0, 1.08, c)) for t, c in ((41.7, (.07, .09, .08)), (42.3, (.06, .06, .062)), (42.9, (.07, .09, .08)))]; h.parts = [Polygon([pt(*p) for p in rk(41.7, 43.4, 7.5, 8.0)])]; slut(h)
for i, (a, b_) in enumerate(((43.6, 46.8), (48.5, 53.0))): mu('3, bedkanten %d' % i, [(a, 9.2), (a, 7.6), (b_, 7.6), (b_, 9.2)], .18, (.34, .335, .32), None, .12); pl('3, skiferbedet %d' % i, rk(a + .05, b_ - .05, 7.65, 9.8), (.085, .090, .098), .07)
[krat('3, planterne i bedet %d' % i, t - .45, t + .45, o, .8, z, c, 10966 + i) for i, (t, o, z, c) in enumerate(((44.2, 8.0, .8, HA3), (48.9, 8.9, 1.0, (.16, .17, .045)), (52.6, 8.2, .9, (.17, .18, .06))))]
brev('1, postkassen', 36.1, 7.5, (.24, .29, .33)); brev('3, postkassen', 50.6, 7.9, (.34, .36, .37))
# rusty tube railings where the path to the north starts
for i, t in enumerate((54.2, 56.8)):
    h = ny(N + 'rørbøjlen ved stien %d' % i); [O4.ror(h, pt(t, o), .035, 0, 1.0, (.20, .105, .065), 6) for o in (7.8, 9.3)]; [kl(h, t - .035, t + .035, 7.8, 9.3, z, z + .07, (.20, .105, .065)) for z in (.5, .95)]; h.parts = [LineString([pt(t, 7.8), pt(t, 9.3)]).buffer(.05)]; slut(h)

# ================= the black wooden garage and the fence of Hans Ditlevsensgade 9
pt = _retv
h, F = fladh('den sorte garage', 57.5, 61.8, 8.2, 14.0, 2.6, SRB, SRB); f = F[0]; [f.rect(.16 * i, .16 * i + .02, .05, 2.5, (.012, .013, .014), .015) for i in range(1, 27)]; garagedoer(f, .75, 3.55, 2.15, W); slut(h)
pt = _blid
stakit('Hans Ditlevsensgade 9, det sorte plankeværk', [(61.9, 8.15), (66.5, 8.15)], 2.35, SRB, .12, .015); stakit('Hans Ditlevsensgade 9, det sorte stakit', [(66.5, 8.15), (69.6, 8.15)], 1.95, SRB, .09, .03)
h = ny(N + 'Hans Ditlevsensgade 9, gavlvinduerne'); y = h.face(pt(70.6, 8.12), pt(76.2, 8.12)); [win(y, a - 70.6, b_ - 70.6, 1.6, 2.55, 1, 1, W) for a, b_ in ((71.4, 72.3), (73.9, 74.9))]; h.parts = [LineString([pt(70.8, 8.9), pt(76.0, 8.9)]).buffer(.05)]; slut(h)
pl('Hans Ditlevsensgade 9, ærtestenene', rk(69.8, 78.6, 7.2, 8.2), (.30, .285, .255), .06); kampe('Hans Ditlevsensgade 9, kampestenene', [(69.9, 7.55), (74.0, 7.6), (78.4, 7.7)])

# ================= no. 5: dark red gable with a balcony, behind a long hedge
[hk(N + '5, hækken %d' % i, pt(a, 8.15), pt(b_, 8.15), 1.25, 2.1, c, 10970 + i) for i, (a, b_, c) in enumerate(((94.2, 106.5, HA1), (106.5, 118.6, HA2), (118.6, 130.6, HA1)))]
pt = _retv; h, q, L, F = nord(N + '5', 110.3, 120.3, 11.1, 11.2, 3.1, DRB); f, r, b, l = F; sadel(h, q, 0, L, 0, 11.2, 3.1, 4.4, ORT, 'd', DRB, .4, W); plint(F, .25, (.33, .32, .30))
f.rect(5.55, 6.95, 3.45, 5.35, W, .03); win(f, 5.65, 6.25, 3.5, 5.3, 1, 1, W); win(f, 6.3, 6.9, 3.5, 5.3, 1, 1, W); f.box(4.9, 7.6, 3.25, 3.4, W, 1.15, 0); [f.box(4.9 + i * .135, 4.95 + i * .135, 3.4, 4.35, W, 1.15, 1.1) for i in range(21)]; f.box(4.9, 7.6, 4.35, 4.43, W, 1.17, 1.07); [(f.box(a, a + .05, 4.35, 4.43, W, 1.15, 0), [f.box(a, a + .05, 3.4, 4.35, W, d, d - .05) for d in (.25, .5, .75, 1.0)]) for a in (4.9, 7.55)]; [f.box(a, a + .1, 0, 3.25, W, 1.12, 1.0) for a in (5.0, 7.4)]
win(f, 3.4, 5.6, 1.5, 2.95, 3, 1, W); win(f, 7.3, 8.9, 1.5, 2.95, 2, 1, W); r.rect(0, r.L, .25, 3.1, (.38, .375, .36), .012); wn(r, (2.0, 5.2, 8.6), ((1.2, 2.4),), 1.4, 2, 1, W); doer(r, 6.9, .1, 2.1, .95, W, .05, True); wn(l, (2.4, 8.0), ((1.2, 2.4),), 1.4, 2, 1, W); [lys(h, y, x, 3.1, 4.4, 5.0, v, .75, 1.0) for y in (r, l) for x in (3.0, 4.1, 8.2) for v in (.45,)]; bagside(b, 1.2, 2.4); skorst(h, r, 6.0, 4.6, 6.9, 8.5, SK_, .7); slut(h)
cport('5, den hvide carport', 124.0, 133.4, 12.6, 20.0, 2.75, W, FELT); h, F = fladh('5, det blå skur', 134.9, 139.4, 20.8, 23.5, 2.3, (.075, .115, .165), HGR); doer(F[0], 1.6, .05, 2.0, .9, (.06, .095, .14), .05, None); slut(h)
pt = _blid; krat('5, det høje buskads', 95.6, 99.4, 10.8, 3.0, 3.4, (.115, .120, .035), 10975); krat('5, busken ved gavlen', 104.2, 108.0, 10.4, 2.6, 2.6, HA3, 10976); krat('5, busken øst for gavlen', 121.6, 124.0, 10.6, 2.2, 2.2, HA2, 10977)
h = ny(N + 'brandhanen ved nr. 5'); O4.ror(h, pt(93.3, 8.2), .1, 0, .75, (.36, .035, .030), 8); O4.ror(h, pt(93.3, 8.2), .15, .5, .6, (.36, .035, .030), 8); h.parts = [Point(pt(93.3, 8.2)).buffer(.1)]; slut(h)

# ================= no. 7: yellow brick, low red corrugated roof, a white glazed garden room towards the road
pt = _retv; RCT = (.30, .085, .055)
h, q, L, F = nord(N + '7', 150.2, 165.6, 14.7, 9.4, 2.6, YEB); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.4, 2.6, 1.8, RCT, 's', YEB, .45, W); plint(F, .25, (.31, .30, .28)); win(f, 11.6, 13.0, 1.1, 2.2, 2, 1, W); win(f, 9.2, 10.4, 1.1, 2.2, 2, 1, W); wn(r, (3.0, 6.6), ((1.1, 2.2),), 1.3, 2, 1, W); bagside(b, 1.1, 2.2); skorst(h, f, 5.0, 5.2, 4.1, 5.2, SK_, .6); slut(h)
h, q, L, F = nord(N + '7, vestfløjen', 141.0, 150.2, 18.2, 7.2, 2.5, YEB); f, r, b, l = F; sadel(h, q, 0, L, 0, 7.2, 2.5, 1.5, RCT, 's', YEB, .45, W); [win(f, a, a + 1.4, 1.0, 2.1, 2, 1, W) for a in (1.0, 5.6)]; doer(f, 4.0, .1, 2.1, .95, W, .05, True); wn(l, (3.5,), ((1.0, 2.1),), 1.3, 2, 1, W); bagside(b, 1.0, 2.1); slut(h)
h, q, L, F = nord(N + '7, havestuen', 152.0, 158.7, 11.3, 3.5, 2.35, W); fladt(h, F, 2.4, W, (.55, .55, .54)); [[(y.rect(y.L * i / n + .07, y.L * (i + 1) / n - .07, .55, 2.1, GLB, .03), y.rect(y.L * i / n + .07, y.L * (i + 1) / n - .07, .1, .45, (.50, .50, .49), .03)) for i in range(n)] for y, n in ((F[0], 7), (F[1], 3), (F[3], 3))]; slut(h)
pt = _blid; flag('7, flagstangen', 149.6, 12.2, 8.4); mu('7, kantstenene', [(134.2, 7.35), (155.0, 7.35), (171.6, 7.35)], .22, GRK, None, .2)
[krat('7, haven %d' % i, t - w / 2, t + w / 2, o, w, z, c, 10980 + i) for i, (t, o, w, z, c) in enumerate(((135.6, 8.5, 2.0, 1.3, HA3), (138.0, 8.7, 2.4, 1.9, (.100, .115, .060)), (140.6, 8.6, 2.0, 1.1, (.20, .145, .045)), (143.2, 8.8, 2.2, 1.5, HA2), (146.2, 8.6, 1.8, .9, (.13, .15, .05)), (151.0, 8.6, 2.0, 1.0, (.17, .075, .050)), (154.6, 8.7, 2.2, 1.2, HA2), (158.4, 8.6, 1.9, .8, HA3), (161.8, 8.9, 2.4, 1.8, HA1), (165.2, 8.8, 2.4, 2.2, (.085, .105, .045)), (168.4, 8.9, 2.2, 1.5, HA3)))]
stakit('7, det hvide stakit', [(127.0, 9.6), (127.0, 11.8)], .95, W)

# ================= between the two side arms: the level board fence and the house behind it, the yellow stone house with the black roof
liste('det vandrette bræddehegn', [(185.0, 8.0), (201.3, 8.0), (212.0, 8.0), (219.6, 8.0)], 1.88, (.155, .120, .088)); mu('stenrækken under hegnet', [(185.0, 7.55), (201.3, 7.55), (219.6, 7.55)], .18, GRK, None, .25)
pt = _retv; RTR = (.155, .035, .028)
h, q, L, F = nord('Aage Sørensensgade, huset bag bræddehegnet', 183.0, 203.4, 16.9, 8.4, 2.7, RTR); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.4, 2.7, 1.9, GRB, 's', RTR, .5, W); [f.rect(.18 * i, .18 * i + .02, .1, 2.6, (.095, .022, .018), .012) for i in range(1, 113)]; [win(f, a, a + 1.5, 1.0, 2.15, 2, 1, W) for a in (2.0, 7.0, 12.0, 16.4)]; wn(r, (3.0,), ((1.0, 2.2),), 1.3, 2, 1, W); wn(l, (3.0, 6.0), ((1.0, 2.2),), 1.3, 2, 1, W); bagside(b, 1.0, 2.2); skorst(h, f, 10.0, 4.4, 4.2, 5.3, SK_, .6); slut(h)
h, q, L, F = nord('Aage Sørensensgade, huset bag bræddehegnet, den gule fløj', 203.4, 214.1, 23.8, 5.9, 2.6, YEB); f, r, b, l = F; sadel(h, q, 0, L, 0, 5.9, 2.6, 1.3, GRB, 's', YEB, .45, W); [win(f, a, a + 1.4, 1.0, 2.1, 2, 1, W) for a in (1.6, 6.4)]; doer(f, 4.6, .1, 2.1, .95, W, .05, True); bagside(b, 1.0, 2.1); slut(h)
h = ny(N + 'brandhanen øst for bræddehegnet'); O4.ror(h, pt(220.9, 8.1), .1, 0, .75, (.36, .035, .030), 8); O4.ror(h, pt(220.9, 8.1), .15, .5, .6, (.36, .035, .030), 8); h.parts = [Point(pt(220.9, 8.1)).buffer(.1)]; slut(h)
YST, YSM = B(.52, .410, .235), (.34, .265, .150); SBT = (.050, .052, .055)
h, q, L, F = nord('Aage Sørensensgade, det gule stenhus', 233.5, 251.5, 13.7, 8.9, 2.5, YST); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.9, 2.5, 2.1, SBT, 's', MBR, .55, SRB); R9 = random.Random(5)
for y in (f, r, l): [y.rect(x, x + w, z, z + .17, tuple(v * R9.uniform(.75, 1.2) for v in (.46, .36, .205)), .012) for z in [.05 + .2 * i for i in range(12)] for x, w in [(.1 + .62 * k + R9.uniform(0, .2), R9.uniform(.3, .55)) for k in range(int((y.L - .9) / .62))]]
[win(f, a, b_, z0, z1, n, 1, SRB) for a, b_, z0, z1, n in ((3.4, 6.3, 1.2, 2.25, 3), (8.3, 10.5, 1.3, 2.3, 2), (11.2, 12.3, 1.3, 2.3, 1), (13.3, 14.2, 1.3, 2.3, 1))]; f.rect(15.3, 17.5, .1, 2.2, (.055, .045, .038), .05); win(f, 15.6, 17.2, .4, 2.1, 2, 1, SRB); wn(r, (2.5, 6.0), ((1.1, 2.2),), 1.3, 2, 1, SRB); bagside(b, 1.0, 2.2); skorst(h, f, 9.0, 4.9, 4.2, 5.4, SK_, .7); slut(h)
h, F = fladh('det gule stenhus, vestfløjen', 226.9, 233.5, 21.4, 25.3, 2.4, YST, SRB); slut(h)
pt = _blid; BL_A = [(222.0, 7.5), (232.0, 7.45), (242.9, 7.4), (252.4, 7.4)]; kampe('kampestenene foran det gule stenhus', BL_A)
[krat('haven foran det gule stenhus %d' % i, t - w / 2, t + w / 2, o, w, z, c, 10995 + i) for i, (t, o, w, z, c) in enumerate(((223.4, 8.9, 2.4, 2.0, HA1), (226.2, 9.0, 2.6, 2.6, HA2), (229.0, 9.0, 2.4, 1.7, (.115, .125, .045)), (232.2, 8.8, 2.0, 1.1, (.19, .09, .05)), (235.4, 8.8, 2.0, 1.3, HA3), (239.0, 8.7, 1.9, .9, HA2), (243.0, 8.8, 2.2, 1.4, (.12, .10, .05)), (246.6, 8.9, 2.2, 1.7, HA1), (250.2, 8.9, 2.4, 2.1, HA3)))]
naal(N + 'cypressen ved det gule stenhus', pt(231.3, 11.6), 5.6, 1.7, (.040, .068, .034), 11005, .6); naal(N + 'cypressen ved det gule stenhus 2', pt(253.0, 10.4), 4.4, 1.5, (.048, .075, .036), 11006, .6)
h = ny(N + 'det grå skab ved sidevejen'); kl(h, 255.9, 256.7, 9.5, 9.9, 0, 1.1, (.40, .42, .42)); h.parts = [Point(pt(256.3, 9.8)).buffer(.3)]; slut(h)

# ================= east of the second arm: the mixed hedge on a low stone wall, the yellow house with the red roof
mu('det lave stengærde øst', [(268.4, 7.6), (291.9, 7.6), (311.8, 7.6)], .4, (.255, .240, .215), None, .3)
[krat('den blandede hæk øst %d' % i, 268.6 + 3.3 * i, 272.1 + 3.3 * i, 8.5, 1.7, (2.35, 2.5, 2.2, 2.6)[i % 4], (HA1, (.095, .110, .038), HA2, (.125, .115, .050))[(i * 3) % 4], 11010 + i) for i in range(13)]
pt = _retv; h, q, L, F = nord('Aage Sørensensgade, det gule hus bag hækken', 280.2, 287.7, 15.3, 24.5, 2.9, YEB); f, r, b, l = F; sadel(h, q, 0, L, 0, 24.5, 2.9, 2.3, RDT, 'd', YEB, .45, W); win(f, 1.2, 3.0, 1.1, 2.3, 2, 1, W); win(f, 4.6, 6.2, 1.1, 2.3, 2, 1, W); win(f, 3.2, 4.3, 3.3, 4.2, 2, 1, W); wn(r, (4, 9, 14, 20), ((1.1, 2.3),), 1.4, 2, 1, W); wn(l, (4, 8), ((1.1, 2.3),), 1.4, 2, 1, W); bagside(b, 1.1, 2.3); skorst(h, r, 10.0, 3.7, 4.7, 5.9, SK_, .7); slut(h)
h, q, L, F = nord('Aage Sørensensgade, det gule hus bag hækken, vestfløjen', 270.3, 280.2, 26.7, 7.2, 2.8, YEB); f, r, b, l = F; sadel(h, q, 0, L, 0, 7.2, 2.8, 2.0, RDT, 's', YEB, .4, W); [win(f, a, a + 1.4, 1.1, 2.3, 2, 1, W) for a in (1.4, 6.6)]; doer(f, 4.9, .1, 2.1, .95, W, .05, True); bagside(b, 1.1, 2.3); slut(h)
pt = _blid; flag('flagstangen ved det gule hus', 276.5, 17.0, 8.0); gran(N + 'granen mod Peter Freuchensvej', pt(321.5, 13.6), 15.5, 6.6, (.026, .048, .026), 11030, 1.6, 11)

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (614429756, 614431320, 614430815, 614430648, 614429529, 614428777, 614429168, 614429953, 614429846)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
