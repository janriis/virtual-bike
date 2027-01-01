# Aage Sørensensgade, the south side: nos. 2-6, the corner at Hans Ditlevsensgade, nos. 8-12, the district heating plant, the new black terraces; and the street itself (pavements, lines, lamps).
# Seen on Street View October 2025. Guessed: all backs, the terraces' rear rows, the far wings of the blue-grey house, the yard of the heating plant.
import aage as AA, sys, types
globals().update({k: v for k, v in vars(AA).items() if not k.startswith('__')})
JJ = sys.modules['jesjessen']; J2 = sys.modules['jesjessen2']; GL = sys.modules['groenland']
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(94)
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu port stakit kv kl nord syd rh wn kasse erker skilt_ned _bil win _P M fri skilt hae hae2 hajer vejnavn traad pullert malet gran liste brev krat bl stang kampe roere lygte fladh cport fgavl rund skab'); _om(J2, '_flade _ring kugle'); _om(GL, 'flag'); _om(O2, 'streg langs'); _om(AA.KR0, 'hm fuge')
STRIBER = []; BUND[0] = None
RBA, RBA2 = B(.43, .150, .090), B(.34, .135, .085); KLB = (.36, .35, .33)
BK1, BKT, BFR = B(.062, .060, .062), (.060, .063, .068), (.20, .25, .285)

# ================= nos. 2 and 4: two full floors over a basement, pointed dormers with arched windows above the two doors
pt = _retv; T0, T1 = 9.2, 37.0; X = lambda t: T1 - t
h, q, L, F = syd(N + '2-4', T0, T1, -7.8, 10.0, 7.7, RBA); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.0, 7.7, 6.0, ORT, 's', RBA, .35, W); plint(F, .22, KANT); [f.box(-.1, L + .1, 7.5, 7.7, (.30, .31, .31), .42, .2)]; h.l = None
for t in (11.9, 14.2, 18.9, 21.4, 25.8, 28.0, 33.2, 35.4):
    x = X(t); [win(f, x - .72, x + .72, z0, z0 + 1.4, 2, 1, SRB) for z0 in (2.6, 5.6)]; win(f, x - .6, x + .6, .3, .9, 2, 1, SRB); [f.box(x - .8, x + .8, z0 - .1, z0, (.33, .13, .085), .08, 0) for z0 in (2.6, 5.6)]
for t, nr in ((16.1, '2'), (30.4, '4')):
    x = X(t); doer(f, x, .55, 2.75, 1.05, SRB, .05, True); f.rect(x - .3, x + .3, 1.3, 2.55, GLB, .075); trappe_(f, x, 1.9, .55, KLB, 3); f.box(x - .85, x + .85, 2.95, 3.07, (.20, .21, .21), .75, 0); f.label(x - 1.15, 2.2, .7, .55, .03, nr, '#f2f2ee', None); win(f, x - .65, x + .65, 4.5, 5.65, 2, 1, SRB)
    f.box(x + .75, x + 1.25, 1.2, 1.75, SRB, .16, 0); f.rect(x - 1.5, x - .9, 1.25, 1.7, HVT, .03)
    gkv(h, f, x, 7.55, 1.9, 1.15, .95, 2.4, RBA, ORT, 1.0, 7.75, 8.7, 2, 1, .03, W, RBA, .2); f.poly([(x - .5, 8.66)] + [(x + .5, 8.66)] + [(x + .5 * math.cos(k * math.pi / 8), 8.66 + .4 * math.sin(k * math.pi / 8)) for k in range(1, 8)], GLB, .1); [f.poly(p, W, .2) for p in ([(x - 1.18, 8.5), (x, 9.58), (x, 9.8), (x - 1.18, 8.72)], [(x, 9.58), (x + 1.18, 8.5), (x + 1.18, 8.72), (x, 9.8)])]
roere(f, (.1, X(23.3), L - .12), 7.5); [lys(h, f, X(t), 7.7, 6.0, 5.0, v, .75, 1.0) for t, v in ((12.2, .35), (19.8, .35), (26.6, .35), (34.0, .35))]; skorst(h, f, X(24.0), 5.0, 13.2, 14.7, SK_, .9); [O4.ror(h, f.p(X(t), 0, -3.6)[:2], .09, 11.6, 12.6, (.45, .46, .47), 7) for t in (15.2, 29.0)]
# the gable towards Enighedsvej: pairs of windows on three floors and in the basement
[win(r, x - .6, x + .6, z0, z0 + 1.35, 2, 1, SRB) for x in (2.3, 3.9, 6.1, 7.7) for z0 in (2.6, 5.6)]; [win(r, x - .55, x + .55, 8.7, 9.9, 2, 1, SRB) for x in (4.1, 5.9)]; [win(r, x - .5, x + .5, .3, .9, 2, 1, SRB) for x in (2.3, 3.9, 6.1, 7.7)]
bagside(b, 2.6, 3.95); [win(b, a, a + 1.3, 5.6, 6.95, 2, 1, SRB) for a in [1.2 + 2.9 * i for i in range(9)]]; slut(h)
h = ny(N + '2, den mørke terrasse'); [(kl(h, a, a + 3.6, -19.6, -17.9, z - .15, z, SBR), [kl(h, a + .12 * i, a + .12 * i + .04, -19.64, -19.58, z, z + 1.0, SBR) for i in range(31)], kl(h, a, a + 3.6, -19.66, -19.56, z + .98, z + 1.05, SBR), [kl(h, a_, a_ + .1, -19.6, -19.5, 0, z, SBR) for a_ in (a + .05, a + 3.45)]) for a in (11.0, 30.0) for z in (2.5, 5.5)]; h.parts = [Point(pt(a, -19.5)).buffer(.1) for a in (11.1, 14.5, 30.1, 33.5)]; slut(h)
# ---- no. 6: the browner end house, tall staircase window, flat dormers
T1 = 49.4; h, q, L, F = syd(N + '6', 37.0, T1, -7.8, 10.0, 7.4, RBA2); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.0, 7.4, 6.0, (.40, .145, .075), 's', RBA2, .3, W); plint(F, .2, KANT); f.box(-.1, L + .1, 7.22, 7.4, (.30, .31, .31), .4, .2)
for a, b_ in ((39.0, 41.3), (47.0, 48.5)): [win(f, X(b_), X(a), z0, z0 + 1.5, 3 if b_ - a > 2 else 2, 1, MBR) for z0 in (2.2, 5.3)]; win(f, X(b_) + .2, X(a) - .2, .3, .8, 2, 1, MBR)
win(f, X(44.15), X(43.35), 3.2, 6.7, 1, 4, MBR); doer(f, X(43.75), .2, 2.35, 1.0, MBR, .05, True); f.box(X(44.7), X(42.8), 2.55, 2.68, (.20, .21, .21), .8, 0); f.label(X(42.6), 2.0, .5, .4, .03, '6', '#f2f2ee', None)
[flad(h, f, X(t), 7.9, 2.3, 1.5, 2.2, (.30, .31, .32), 1.8, 8.1, 9.2, 3, -.5, W, (.30, .31, .32)) for t in (39.6, 47.4)]; skorst(h, f, X(43.6), 5.0, 12.9, 14.3, SK_, .9); roere(f, (.1,), 7.2); [win(l, x - .6, x + .6, z0, z0 + 1.35, 2, 1, MBR) for x in (2.6, 7.2) for z0 in (2.3, 5.3)]; bagside(b, 2.3, 3.7); slut(h)
pt = _blid
pl('2, skærvebedet', rk(6.4, 48.8, -7.7, -6.15), (.100, .106, .113), .06); mu('2, betonkanten', [(6.4, -7.9), (6.4, -6.1), (30.7, -6.1), (36.9, -6.1)], .16, KLB, None, .12); [pl('%s, trappestenen' % n, rk(t - .95, t + .95, -7.8, -5.0), FLG, .075) for n, t in (('2', 16.1), ('4', 30.4), ('6', 43.75))]
skab('2, skabene', (7.3, -6.9, .8, 1.15), (8.2, -6.9, .7, 1.0)); [brev(N_, t, -7.2, SRB) for N_, t in (('2, postkassen', 14.7), ('4, postkassen', 31.9))]
h = ny(N + '6, cykelstativet'); [(O4.ror(h, pt(t, -7.3), .025, 0, .75, (.42, .43, .44), 6), O4.ror(h, pt(t, -6.7), .025, 0, .75, (.42, .43, .44), 6), kl(h, t - .025, t + .025, -7.3, -6.7, .7, .75, (.42, .43, .44))) for t in [37.7 + .75 * i for i in range(4)]]; h.parts = [Polygon([pt(*p) for p in rk(37.6, 40.0, -7.3, -6.7)])]; slut(h)
vejnavn('ved Enighedsvej', 7.4, -5.9, 'Aage Sørensensgade', -1, 2.2, True, 1.5)
naal(N + 'den store tuja ved nr. 6', pt(51.1, -9.4), 9.2, 3.9, (.042, .070, .030), 11040, .7)
[hk(N + 'hækken ved nr. 6 %d' % i, pt(a, -7.2), pt(b_, -7.2), 1.2, 1.8, c, 11041 + i) for i, (a, b_, c) in enumerate(((52.2, 57.0, HA1), (57.0, 61.3, HA2)))]
# ---- the low row of firethorn with red berries along Hans Ditlevsensgade 1
for i in range(9): a = 52.0 + 2.9 * i; krat('ildtornen %d' % i, a, a + 2.8, -5.75, 1.0, (.85, .95, .8)[i % 3], ((.060, .090, .030), (.16, .070, .030), (.075, .100, .032))[i % 3], 11044 + i)
kampe('kampestenen på hjørnet', [(77.6, -5.5), (78.3, -5.5)]); h = ny(N + 'affaldskurven ved hjørnet'); kl(h, 79.0, 79.6, -6.2, -5.6, 0, 1.0, (.17, .155, .135), (.05, .05, .05)); h.parts = [Point(pt(79.3, -5.9)).buffer(.25)]; slut(h)
skab('det grå skab ved lygten', (70.9, -6.5, .8, 1.1))

# ================= nos. 8-12 behind the lawn
vejnavn('ved Hans Ditlevsensgade', 91.0, -7.3, 'Aage Sørensensgade', -1, .95, True, 1.9)
mu('stenkanten om plænen', [(93.0, -6.45), (107.0, -6.45), (123.4, -6.45)], .16, GRK, None, .22); krat('busken med røde bær', 92.0, 95.0, -11.0, 2.8, 3.4, (.105, .085, .030), 11055); krat('busken med røde bær 2', 89.9, 92.3, -20.5, 2.4, 3.0, (.110, .080, .032), 11054)
naal(N + 'den høje ædelgran', pt(95.9, -15.2), 14.0, 6.0, (.040, .066, .046), 11056, 1, 13); gran(N + 'rødgranen på plænen', pt(116.2, -17.2), 12.5, 5.6, (.026, .046, .026), 11057, 1.2, 10); flag('flagstangen på plænen', 112.8, -14.2, 9.0)
h = ny(N + 'jordbunken'); C9 = pt(121.6, -9.6); K9 = [[(C9[0] + r_ * (1.35 if j % 2 else 1.15) * math.cos(j * math.pi / 6), C9[1] + r_ * math.sin(j * math.pi / 6), z) for j in range(12)] for r_, z in ((2.2, 0), (1.7, .5), (.9, .95), (.1, 1.1))]; [h.slope([A_[j], A_[(j + 1) % 12], B_[(j + 1) % 12], B_[j]], ((.155, .115, .080), (.130, .098, .066))[j % 2]) for A_, B_ in zip(K9, K9[1:]) for j in range(12)]; h.parts = [Point(C9).buffer(1.9)]; slut(h)
# ---- the blue-grey house at the end of the gravel drive
pt = _retv; BGH = (.30, .345, .375); h, q, L, F = hm('8, det blågrå hus', pt(134.0, -30.7), pt(119.7, -31.8), 12.0, 6.1, BGH); f, r, b, l = F; sadel(h, q, 0, L, 0, 12.0, 6.1, 3.9, (.15, .15, .155), 'd', BGH, .4, W); plint(F, .25, (.26, .27, .28))
[win(f, a, a + w, z0, z1, n, 1, W) for a, w, z0, z1, n in ((1.4, 1.5, 4.3, 5.7, 2), (4.7, 1.5, 4.3, 5.7, 2), (9.6, 1.5, 4.3, 5.7, 2), (1.4, 1.5, 1.5, 2.95, 2), (9.6, 1.5, 1.5, 2.95, 2))]; f.rect(4.8, 7.0, .15, 2.75, W, .05); [f.rect(a, a + .8, .9, 2.55, GLB, .065) for a in (5.0, 6.0)]; [wn(y, (2.5, 6.0, 9.5), ((1.4, 2.8), (4.2, 5.5)), 1.3, 2, 1, W) for y in (l, r)]; bagside(b, 4.2, 5.5); skorst(h, f, 8.6, 6.0, 9.6, 11.0, SK_, .7); slut(h)
for n, R_, e, r_, ax in (('vestfløjen', rk(103.6, 120.4, -56.8, -43.6), 3.0, 2.6, 's'), ('den lange fløj', rk(122.0, 136.8, -75.8, -42.6), 4.0, 2.6, 'd')):
    h, q, L, F = hus(N + '8, ' + n, pt(R_[1][0], R_[2][1]), pt(R_[0][0], R_[2][1]), R_[2][1] - R_[0][1], e, BGH); sadel(h, q, 0, L, 0, R_[2][1] - R_[0][1], e, r_, (.15, .15, .155), ax, BGH, .35, W); [wn(y, [2.0 + 3.6 * k for k in range(int((y.L - 2) / 3.6))], ((1.1, 2.4),), 1.4, 2, 1, W) for y in F]; slut(h)
pt = _blid; hk(N + '8, hækken langs indkørslen', pt(138.6, -7.4), pt(139.0, -29.5), 1.5, 1.9, HA1, 11060); h = ny(N + 'affaldskurven ved indkørslen'); O4.ror(h, pt(135.9, -6.3), .2, .35, 1.0, (.07, .11, .08), 10); O4.ror(h, pt(135.9, -6.3), .04, 0, 1.1, (.30, .31, .32), 6); h.parts = [Point(pt(135.9, -6.3)).buffer(.2)]; slut(h)
# ---- nos. 10-12: orange-red bungalow with a glazed blue-black hipped roof and two white garage doors
pt = _retv; OB = B(.47, .175, .095); GBT = (.045, .052, .066); T1 = 169.0; h, q, L, F = syd(N + '10-12', 143.2, T1, -14.6, 10.6, 2.75, OB); f, r, b, l = F; valm(h, q, 0, L, 0, 10.6, 2.75, 3.1, GBT, .55); plint(F, .22, KANT); f.box(-.5, L + .5, 2.58, 2.8, W, .55, .4); [y.box(-.5, y.L + .5, 2.58, 2.8, W, .55, .4) for y in (r, l)]
[garagedoer(f, X(t) - 1.25, X(t) + 1.25, 2.2, W) for t in (166.9, 163.9)]; [win(f, X(b_), X(a), 1.25, 2.4, n, 1, W) for a, b_, n in ((158.0, 160.4, 3), (153.6, 155.9, 3), (149.6, 151.4, 2), (145.0, 146.6, 2))]; doer(f, X(157.0), .1, 2.15, 1.0, W, .05, True)
for t in (161.6, 152.5, 148.0): x = X(t); [f.poly([(x + k * math.cos(i * math.pi / 10), 1.85 + k * math.sin(i * math.pi / 10)) for i in range(20)], c, o) for k, c, o in ((.36, SRB, .03), (.31, OB[:3] if isinstance(OB, tuple) else OB, .035))]; [f.rect(x - a, x + a, 1.85 + z - .02, 1.85 + z + .02, SRB, .045) for a, z in ((.33, 0), (.27, .18), (.27, -.18))]; f.rect(x - .02, x + .02, 1.52, 2.18, SRB, .045)
wn(r, (3.0, 7.0), ((1.2, 2.4),), 1.4, 2, 1, W); wn(l, (7.0,), ((1.2, 2.4),), 1.4, 2, 1, W); bagside(b, 1.2, 2.3); skorst(h, f, 13.5, 5.3, 5.3, 6.5, SK_, .8); slut(h)
h, q, L, F = syd(N + '10-12, havefløjen', 154.8, 162.0, -25.2, 5.5, 2.75, OB); valm(h, q, 0, L, -3.0, 5.5, 2.75, 2.0, GBT, .5); wn(F[2], (2.0, 5.0), ((1.1, 2.3),), 1.5, 2, 1, W); slut(h)
pt = _blid; [krat('10-12, den vilde hæk %d' % i, a, a + 3.3, -7.5, 2.2, z, c, 11062 + i) for i, (a, z, c) in enumerate(((141.0, 1.3, HA1), (144.0, 1.6, (.105, .120, .036)), (147.0, 1.1, HA3), (150.0, 1.45, HA2), (153.0, 1.2, (.14, .13, .045)), (156.0, 1.5, HA1)))]; krat('10-12, den gulgrønne busk', 159.0, 161.2, -9.3, 2.0, 1.7, (.25, .27, .045), 11070)
for i, t in enumerate((160.6, 167.6)): h = ny(N + '10-12, havelygten %d' % i); O4.ror(h, pt(t, -8.6), .04, 0, 1.5, SRB, 6); O4.ror(h, pt(t, -8.6), .13, 1.5, 1.85, (.55, .54, .48), 6); O4.ror(h, pt(t, -8.6), .17, 1.85, 1.95, SRB, 6); h.parts = [Point(pt(t, -8.6)).buffer(.1)]; slut(h)
h = ny(N + '10-12, den hvide trailer'); kl(h, 144.8, 147.6, -12.9, -11.3, .5, 1.1, W, (.35, .35, .35)); [kl(h, 145.9, 146.5, a, a + .18, .0, .6, SRB) for a in (-13.05, -11.35)]; kl(h, 147.6, 149.0, -12.15, -12.05, .5, .6, (.4, .41, .42)); h.parts = [Polygon([pt(*p) for p in rk(144.8, 147.6, -12.9, -11.3)])]; slut(h)
[naal(N + '12, nålehækken %d' % i, pt(170.2 + 1.25 * i, -8.6 - .35 * (i % 2)), 5.0 + .5 * ((i * 3) % 4), 2.1, ((.036, .060, .030), (.044, .068, .032))[i % 2], 11071 + i, .55, 7) for i in range(6)]

# ================= the district heating plant: low yellow-brick front, tall hall behind, a steel-blue chimney
pt = _retv; BRP, BDR = B(.225, .105, .075), (.085, .055, .042)
h, F = rh(N + 'varmecentralen, forbygningen', [(178.0, -19.3), (198.9, -17.6), (198.3, -11.4), (177.5, -13.3)], 0, 3.3, YGB); [y.rect(0, y.L, 3.3, 4.8, BRP, 0) for y in F]; [y.box(-.06, y.L + .06, 3.26, 3.46, KLB, .07, 0) for y in F]; fladt(h, F, 4.8, (.28, .29, .29), FELT); f = F[2]; XH = lambda t: (198.3 - t) * 1.0
[win(f, .15 + 2.7 * i, .15 + 2.7 * i + 2.55, 1.9, 3.25, 3, 3, BDR) for i in range(4)]; [f.rect(XH(t) - .5, XH(t) + .5, .7, 2.9, BDR, .05) for t in (186.0, 184.3, 182.5, 181.0)]; f.rect(XH(187.0), XH(180.0), 0, .7, KLB, .03); f.box(XH(187.0), XH(180.0), .52, .68, KLB, 1.2, 0); [f.box(XH(187.0), XH(180.0), .68 - .17 * (i + 1), .68 - .17 * i, KLB, 1.2 + .3 * i, 0) for i in range(4)]; [f.rect(XH(t) - .2, XH(t) + .2, 1.9, 2.3, c, .06) for t, c in ((185.15, (.55, .45, .03)), (183.4, W), (181.75, (.55, .45, .03)))]; win(F[1], 1.6, 4.2, 1.9, 3.25, 3, 3, BDR); slut(h)
h, F = rh(N + 'varmecentralen, hallen', [(186.4, -50.6), (201.2, -49.2), (201.3, -17.5), (186.4, -18.6)], 0, 6.5, YGB); [y.rect(0, y.L, 6.5, 8.0, BRP, 0) for y in F]; [y.box(-.06, y.L + .06, 6.46, 6.66, KLB, .07, 0) for y in F]; fladt(h, F, 8.0, (.28, .29, .29), FELT); y = F[1]
y.rect(y.L - 6.5, y.L - .2, .1, 6.4, (.060, .058, .060), .04); [y.rect(y.L - 12.5, y.L - 7.0, 3.2 + .22 * i, 3.34 + .22 * i, (.30, .31, .31), .05) for i in range(14)]; [win(y, a, a + 2.6, 4.4, 5.9, 3, 2, BDR) for a in (3.0, 8.0, 13.0)]; y.rect(9.0, 12.6, .05, 3.9, BDR, .05); [win(F[3], a, a + 2.6, 4.4, 5.9, 3, 2, BDR) for a in (4.0, 20.0, 25.0)]; slut(h)
h, F = rh(N + 'varmecentralen, vestrummet', [(178.6, -25.4), (186.4, -24.7), (186.4, -18.6), (178.0, -19.3)], 0, 4.6, YGB); fladt(h, F, 4.7, BRP, FELT); slut(h)
h = ny(N + 'varmecentralen, skorstenen'); SKO, SKB = pt(181.8, -29.6), (.145, .215, .285); O4.ror(h, SKO, 1.9, 0, 1.2, KLB, 20); O4.ror(h, SKO, 1.62, 1.2, 48.0, SKB, 24); [O4.ror(h, SKO, 1.8, z, z + .5, (.19, .26, .32), 20) for z in (31.0, 46.6)]; h.block([(SKO[0] + a, SKO[1] + b_) for a, b_ in ((1.5, -.6), (2.1, -.6), (2.1, .6), (1.5, .6))], 38.5, 40.6, (.17, .24, .30), (.17, .24, .30)); O4.ror(h, SKO, 1.2, 48.0, 49.2, (.42, .43, .44), 16); h.parts = [Point(SKO).buffer(1.9)]; slut(h)
h = ny(N + 'varmecentralen, den store tank'); TNK = pt(208.0, -50.0); O4.ror(h, TNK, 5.0, 0, 10.0, (.47, .53, .49), 32); [O4.ror(h, TNK, 5.05, z, z + .07, (.40, .46, .42), 32) for z in (2.5, 5.0, 7.5, 9.85)]; h.parts = [Point(TNK).buffer(5.0)]; slut(h)
for n, t0, t1, a, b_ in (('boksen', 180.2, 185.4, -40.8, -38.2), ('boksen bagved', 168.0, 176.0, -53.1, -50.8)): h, F = fladh('varmecentralen, ' + n, t0, t1, a, b_, 2.6, (.34, .36, .36), FELT); slut(h)
# the gate between two brick posts, the juniper bed with its stone wall, the paved drive
h = ny(N + 'varmecentralen, porten'); [(kl(h, t - .3, t + .3, -20.3, -19.7, 0, 2.0, YGB[:3]), kl(h, t - .36, t + .36, -20.36, -19.64, 2.0, 2.12, KLB)) for t in (203.2, 212.4)]; [kl(h, a, a + .05, -20.03, -19.97, .1, 1.8, (.10, .11, .11)) for a in [203.6 + .17 * i for i in range(51)]]; [kl(h, 203.5, 212.1, -20.04, -19.96, z, z + .07, (.10, .11, .11)) for z in (.15, 1.7)]; h.parts = [LineString([pt(203.0, -20), pt(212.6, -20)]).buffer(.2)]; slut(h)
pt = _blid; mu('varmecentralen, stenmuren om enebærbedet', [(187.2, -10.0), (187.2, -6.7), (201.3, -6.7), (202.6, -6.8), (202.6, -16.0)], .4, (.30, .28, .25), None, .3)
[krat('varmecentralen, enebærrene %d' % i, a, a + 3.4, o, 2.8, z, c, 11080 + i) for i, (a, o, z, c) in enumerate(((187.8, -8.6, .9, (.060, .095, .060)), (190.8, -8.7, 1.15, (.050, .080, .046)), (193.8, -8.6, .85, (.075, .105, .050)), (196.8, -8.7, 1.2, (.050, .082, .048)), (199.4, -8.8, 1.3, (.065, .100, .050)), (199.6, -12.0, 1.4, (.055, .085, .045)), (199.6, -15.0, 1.2, (.060, .092, .046))))]
[krat('buskene øst for varmecentralens port %d' % i, t - 1.3, t + 1.3, o, 2.4, z, c, 11088 + i) for i, (t, o, z, c) in enumerate(((215.0, -8.6, 1.5, HA3), (215.2, -11.4, 2.2, HA1), (215.0, -14.6, 2.0, HA2)))]; kampe('stenene øst for varmecentralens port', [(213.4, -7.1), (216.8, -7.1)]); skab('det lille skab', (214.7, -6.5, .5, .9))

# ================= the new black terraces
pt = _retv
def sortraekke(n, t0, t1, o, D, hjem, bag=False):                                         # black brick under a dark tiled roof, pairs of mirrored homes
    h, q, L, F = syd(n, t0, t1, o, D, 3.05, BK1); f, r, b, l = F; sadel(h, q, 0, L, 0, D, 3.05, 2.8, BKT, 's', BK1, .25, SBR); f.box(-.2, L + .2, 2.9, 3.05, SBR, .3, .1); X = lambda t: t1 - t; BUND[0] = (.10, .10, .105)
    for m in hjem:                                                                        # m = the mirror axis of two homes
        for s in (1, -1):
            g = lambda a, b_: sorted((X(m + s * a), X(m + s * b_)))
            [win(f, *g(a, b_), z0, z1, k, 1, BFR) for a, b_, z0, z1, k in ((1.5, 3.1, 1.25, 2.4, 2), (9.6, 11.3, 1.25, 2.4, 2), (6.0, 7.0, .35, 2.4, 1))]; u, v = g(4.15, 5.7); d = X(m + s * 4.65); doer(f, d, .08, 2.35, 1.0, BFR, .05, None); w_ = X(m + s * 5.45); win(f, w_ - .25, w_ + .25, .3, 2.35, 1, 1, BFR); f.box(d - .1, d + .1, 2.5, 2.72, (.30, .31, .32), .14, 0)
    [wn(y, (D * .5,), ((1.0, 2.4),), 1.4, 1, 1, BFR) for y in (r, l)]; [(b.rect(a, a + 2.4, .1, 2.3, BFR, .04), b.rect(a + .1, a + 1.15, .2, 2.2, GLB, .055), b.rect(a + 1.25, a + 2.3, .2, 2.2, GLB, .055)) for a in [1.6 + 5.9 * i for i in range(int((L - 2) / 5.9) + 1)] if a + 2.4 < L]; [lys(h, f, x, 3.05, 2.8, D / 2, .5, .75, 1.0) for x in (L * .25, L * .75)]; BUND[0] = None; slut(h)
ANS = 'Aage Sørensensgade, de sorte rækkehuse '
sortraekke(ANS + '1', 218.8, 242.7, -11.6, 6.9, (230.8,)); sortraekke(ANS + '2', 262.3, 286.9, -9.7, 7.4, (274.6,)); sortraekke(ANS + '3', 220.0, 242.9, -26.7, 7.3, (231.4,)); sortraekke(ANS + '4', 221.0, 242.9, -43.5, 7.0, (231.9,)); sortraekke(ANS + '5', 262.3, 286.7, -41.9, 7.7, (274.5,))
h, q, L, F = syd(ANS + '6', 274.0, 286.8, -25.0, 7.5, 3.05, BK1); f = F[0]; sadel(h, q, 0, L, 0, 7.5, 3.05, 2.8, BKT, 's', BK1, .25, SBR); [win(f, a, b_, 1.25, 2.4, 2, 1, BFR) for a, b_ in ((1.4, 3.0), (9.6, 11.3))]; doer(f, 5.0, .08, 2.35, 1.0, BFR, .05, None); win(f, 7.0, 8.0, .35, 2.4, 1, 1, BFR); bagside(F[2], 1.0, 2.4); slut(h)
for n, t0, t1, a, b_, z in (('det sorte skur med postkasserne', 244.0, 249.6, -21.0, -10.9, 3.1), ('det sorte skur i gården', 244.9, 250.3, -32.5, -22.4, 2.7), ('det sorte skur bagest', 245.2, 250.6, -52.7, -42.6, 2.7)):
    h, F = fladh(n, t0, t1, a, b_, z, SRB, BKT); [[y.rect(.15 * i, .15 * i + .02, .05, z, (.011, .012, .013), .012) for i in range(1, int(y.L / .15))] for y in (F[1], F[2])]; f = F[2]
    if 'post' in n: [f.rect(1.6 + .42 * i, 1.98 + .42 * i, 1.0 + .42 * k, 1.38 + .42 * k, (.19, .20, .21), .05) for i in range(6) for k in range(2)]
    slut(h)
cport('de sorte rækkehuse, den sorte carport', 255.0, 262.0, -28.0, -21.8, 2.6, SRB, BKT); h, F = fladh('den sorte kasse ved vejen', 258.3, 259.5, -10.9, -10.1, 1.4, SRB, BKT); slut(h)
pt = _blid; skab('skabene ved de sorte rækkehuse', (258.9, -6.9, .8, 1.1), (227.1, -6.9, .9, 1.2)); flag('de sorte rækkehuse, flagstangen', 256.3, -12.6, 8.0)
mu('de sorte rækkehuse, den lave palisade', [(264.9, -9.0), (264.9, -6.55), (292.0, -6.55)], .36, (.22, .22, .22), None, .14); pl('de sorte rækkehuse, skærverne', rk(218.6, 242.9, -11.5, -10.7), (.155, .157, .160), .06); pl('de sorte rækkehuse, skærverne øst', rk(262.3, 286.9, -9.6, -8.9), (.155, .157, .160), .06)
hk(N + 'hækken langs grusvejen', pt(288.9, -7.8), pt(288.9, -40.0), 1.2, 1.85, HA1, 11095); hk(N + 'hækken langs grusvejen øst', pt(298.4, -8.0), pt(298.4, -30.0), 1.3, 1.9, HA2, 11096)

# ================= the street: worn asphalt pavements, white lines, give-way teeth, lamps
FO = (.150, .148, .146); KS = 3.42; NK_, SK9 = .65 + KS, .65 - KS
_no = lambda t: 6.9 if t < 30 else 7.45
NORD_, SYD_ = ((7.0, 79.0), (92.0, 170.5), (182.5, 253.5), (267.5, 332.5)), ((6.4, 78.6), (92.0, 124.6), (136.2, 160.2), (167.8, 177.6), (187.0, 202.6), (213.4, 249.0), (254.0, 290.2), (296.8, 331.5))
def _so(t): return (lambda P: next((u + (v - u) * (max(t, a) - a) / max(.01, b_ - a) for (a, u), (b_, v) in zip(P, P[1:]) if t <= b_), P[-1][1]))(((0, -6.0), (49, -6.0), (52, -5.1), (79, -5.1), (92, -6.1), (165, -6.1), (186, -6.45), (345, -6.45)))
for i, (a, b_) in enumerate(NORD_): _flade('fortovet nord %d' % i, a, b_, lambda t: NK_, _no, FO, (30.0, 30.1))
for i, (a, b_) in enumerate(SYD_): _flade('fortovet syd %d' % i, a, b_, _so, lambda t: SK9, FO, (49, 52))
OVK = (('grusindkørslen', 124.7, 136.1, -30.6, SK9, (.30, .285, .255)), ('10-12, indkørslen', 160.3, 167.7, -14.6, SK9, (.25, .245, .235)), ('varmecentralens forplads', 177.7, 186.9, -13.0, SK9, (.245, .235, .225)), ('varmecentralens port', 202.9, 213.0, -45.0, SK9, (.245, .235, .225)), ('de sorte rækkehuse, vejen', 250.8, 254.6, -53.0, SK9, (.21, .212, .215)), ('de sorte rækkehuse, gangstien', 218.6, 242.9, -10.7, -9.4, (.27, .268, .26)), ('grusvejen', 290.3, 296.7, -40.0, SK9, (.28, .265, .235)),
       ('den sorte garage, chaussestenene', 57.3, 62.0, NK_, 8.2, (.185, .180, .170)), ('carportens indkørsel', 27.2, 31.1, 6.9, 20.0, GRS_), ('1, gangen', 35.3, 36.5, 7.45, 9.5, (.20, .125, .10)), ('3, gangen', 46.9, 48.4, 7.45, 9.3, FLG), ('stien mod nord', 54.5, 56.5, 7.45, 30.0, FO), ('5, indkørslen', 127.1, 133.6, NK_, 20.0, GRS_), ('7, gangen', 148.0, 149.2, 7.45, 18.0, FLG))
[_flade(n + ', belægningen', a, b_, (lambda v: lambda t: v)(y0), (lambda v: lambda t: v)(y1), c, (), .072) for n, a, b_, y0, y1, c in OVK]
[streg(1, t, t + 3.0, .65) for t in (10.0, 16.0, 22.0, 66.0, 72.0, 93.0, 99.0)]
hajer('hajtænderne ved Enighedsvej', [(5.6, -.2 - i * .8, -.7, 0) for i in range(4)]); hajer('hajtænderne ved Hans Ditlevsensgade vest', [(80.6, 0.2 - i * .8, .7, 0) for i in range(4)]); hajer('hajtænderne ved Hans Ditlevsensgade øst', [(90.4, 1.2 + i * .8, -.7, 0) for i in range(4)])
hajer('hajtænderne ved første sidevej', [(177.2 + i * .8, 5.2, 0, -.7) for i in range(4)]); hajer('hajtænderne ved anden sidevej', [(261.2 + i * .8, 5.2, 0, -.7) for i in range(4)])
[lygte(1341 + i, t, o) for i, (t, o) in enumerate(((24.0, -6.3), (69.8, -6.35), (107.0, -6.9), (137.2, -6.7), (213.6, -6.9), (259.9, -6.9), (297.4, -6.9)))]; lygte(1349, 80.2, 9.7)
vejnavn('ved første sidevej', 183.2, 9.4, 'Aage Sørensensgade', 1, 2.1, True, 1.5); vejnavn('ved anden sidevej', 267.0, 10.4, 'Aage Sørensensgade', 1, 2.1, True, 1.5)

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
from shapely.affinity import translate
_S9 = unary_union([_P(*rk(u, v, a, b_)) for t0, t1, a, b_ in ((7, 79, -5.95, -2.7), (92, 126, -6.35, -2.7), (136, 161, -6.35, -2.7), (168, 332, -6.35, -2.7), (7, 332, 4.0, 7.2)) for u, v in zip(_st1(t0, t1), _st1(t0, t1)[1:])])
for h in HOUSES + AA.HOUSES:                                                              # low hedges, edges and boxes right at the pavement: their collision outline starts behind the edge, so the pavement can be ridden
    P = []
    for g in h.parts or []:
        if g.area < .25 or not g.intersects(_S9): P.append(g); continue
        d = g.difference(_S9); P += [x for x in getattr(d, 'geoms', [d]) if x.geom_type == 'Polygon' and x.area > .01]
    h.parts = P or h.parts
OSM = (614427698, 614431723, 614431057, 614430130, 614428086, 614429455, 1288982797, 1288982798, 1288982799, 1288982800, 934524925, 934524926, 934524927, 1576071326, 1576071327)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
_g, _b = (104, 104, 104), (150, 144, 132)
PAVED = [(p, _g) for a, b_ in NORD_ for p in _ring(a, b_, lambda t: NK_, _no)] + [(p, _g) for a, b_ in SYD_ for p in _ring(a, b_, _so, lambda t: SK9)] + [(p, _b) for n, a, b_, y0, y1, c in OVK for p in _ring(a, b_, lambda t: y0, lambda t: y1)]
LAWNS = [p for a in ((31.3, 40.4, 7.9, 9.5), (62.0, 65.0, 8.4, 20.0), (93.5, 110.0, 8.6, 22.0), (110.0, 126.8, 8.6, 11.0), (134.0, 171.8, 7.6, 14.0), (182.6, 220.0, 8.2, 16.4), (221.0, 253.0, 7.7, 21.0), (268.6, 311.5, 7.8, 26.0), (51.0, 61.2, -14.0, -5.2), (62.0, 78.0, -7.4, -5.2), (93.0, 124.5, -29.5, -6.2), (136.3, 160.0, -14.4, -6.2), (143.0, 169.0, -42.0, -31.0), (168.0, 177.0, -40.0, -6.3), (213.2, 218.5, -52.0, -6.6), (218.5, 243.0, -9.4, -6.5), (218.5, 243.0, -26.0, -18.9), (218.5, 243.0, -43.0, -34.3), (255.0, 262.0, -20.0, -6.5), (262.3, 288.0, -8.8, -6.6), (262.3, 288.0, -24.8, -17.4), (262.3, 288.0, -41.5, -33.0)) for p in _ring(a[0], a[1], lambda t: a[2], lambda t: a[3])]
TREES = {i: 0 for i in (2321031435, 2321031434, 2321031417, 2321031398, 2321031396, 2321031388, 2321031399, 2321031380, 2321031381, 2321031409, 2321031386, 2321031372, 2321031452, 2321031395, 2321031370)}
_T = (((98.3, 12.2), 1.0, 0, 2), ((183.0, 10.6), 1.35, 0, 0), ((186.6, 11.0), 1.2, 2, 0), ((268.6, 11.6), 1.15, 0, 0), ((272.4, 12.6), 1.0, 1, 0), ((302.4, 13.4), .95, 0, 0), ((245.5, -8.2), .32, 2, 0), ((221.5, -8.4), .32, 2, 0), ((231.0, -8.4), .34, 2, 0), ((240.0, -8.4), .32, 2, 0), ((257.2, -9.0), .34, 2, 0), ((104.0, 27.0), .8, 0, 0), ((172.5, -24.0), .9, 0, 0), ((150.0, -36.0), .8, 0, 0), ((216.0, 20.0), .8, 0, 0))
pt = _retv; NYTRAE = [(*pt(*p), s) for p, s, k, r in _T]; ART = [(*pt(*p), k, r) for p, s, k, r in _T]; SKILTE = []; KLASSE = {614426990: 4}
CARS = [_bil(304 + i, t, o, k, j) for i, (t, o, k, j) in enumerate(((129.0, -24.0, 0, 1), (132.0, -23.0, 0, -1), (164.0, -11.2, 0, 1), (184.0, -10.4, 1, 0), (208.0, -14.5, 0, 1), (256.9, -24.9, 0, 1), (260.1, -24.9, 0, -1), (130.4, 15.6, 0, 1)))]
EGNE = unary_union([LineString([pt(u, .6), pt(v, .6)]).buffer(5.6) for u, v in zip(_S, _S[1:])] + [_P(*rk(124, 137, -30, -5)), _P(*rk(160, 168, -14, -5)), _P(*rk(177, 187, -13, -5)), _P(*rk(203, 213, -46, -5)), _P(*rk(244, 262, -54, -5)), _P(*rk(124, 134, 5, 20))])
