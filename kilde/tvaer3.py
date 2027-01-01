# Tværgade from Nørregade to Engboulevarden, both sides, with its signs, bollards and parked cars.
# Seen on Street View October 2025, but only from its two ends: the order, height, colour and roofs of the houses are read from there. Guessed: single windows and doors in the middle of the street, the low houses on the east side between the flats and no. 42, all backs.
import tvaer as TV1, tvaer2 as TV2, sys, types
globals().update({k: v for k, v in vars(TV2).items() if not k.startswith('__')})
JJ = sys.modules['jesjessen']; J2 = sys.modules['jesjessen2']; GL = sys.modules['groenland']
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(99)
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kl nord syd rh _P M hajer liste krat roere fladh skab kugle _bil vejnavn lygte'); _om(J2, '_flade _ring'); _om(TV1, 'hm lavt'); _om(O2, 'streg langs')
STRIBER = []; pt = _retv

# ================= west side: the low coloured houses
def lille(n, t0, t1, o, D, e, rr, c, tag, vin_, dor, kv=(), sk=None, pl_=SOP, dc=W, fr=W, z=(1.0, 2.45)):
    h, q, L, F = nord(N + n, t0, t1, o, D, e, c); f, r, b, l = F; X = lambda t: t - t0; sadel(h, q, 0, L, 0, D, e, rr, tag, 's', c, .1); rende(f, e + .04); plint(F, .32, pl_); cv(f, X, vin_, .95, *z, 2, 3, fr)
    for d in dor: doer(f, X(d), .2, 2.35, .9, dc, .05, True); trappe_(f, X(d), 1.2, .2, GRP, 1)
    for t, w, k in kv: gkv(h, f, X(t), e + .45, w, 1.25, .3, 2.2, k, ZKG, w - .35, e + .62, e + 1.55, 2, 2, -.35, W, tuple(v * .8 for v in k))
    if sk: skorst(h, f, X(sk), D / 2, e + rr - .4, e + rr + .8, TGD, .6)
    bagside(b, 1.0, 2.1); return h, q, L, F, X
YE33, BL35, MI37, PI39, GB41 = (.70, .440, .110), (.48, .555, .62), (.56, .63, .59), (.60, .325, .290), (.52, .475, .415)
h, q, L, F, X = lille('hjørnehuset Nørregade 33', 286.2, 298.3, 5.7, 8.55, 3.15, 4.3, YE33, ORO, (289.2, 292.9, 296.0), (), ((291.6, 1.7, YE33),), 297.6); y = F[3]; [win(y, a, a + 1.0, 1.0, 2.45, 2, 3, W) for a in (1.0, 2.9, 4.8, 6.6)]; [win(y, a, a + .95, 4.1, 5.35, 2, 2, W) for a in (2.9, 4.7)]; slut(h)
h, q, L, F, X = lille('det lyseblå hus', 298.3, 304.4, 5.5, 8.2, 3.0, 3.9, BL35, ORO, (299.5, 301.7), (303.5,), ((300.9, 1.6, (.36, .40, .43)),), None, (.62, .62, .60)); slut(h)
h, q, L, F, X = lille('det mintgrønne hus', 304.4, 311.4, 5.5, 8.2, 2.95, 3.5, MI37, ORO, (307.3, 308.9, 310.3), (305.4,), ((308.2, 1.5, (.44, .46, .46)),), 311.0); slut(h)
h, q, L, F, X = lille('det lyserøde hus', 311.4, 318.2, 5.4, 8.3, 2.9, 3.4, PI39, ORD, (312.5, 314.1, 315.7), (317.2,), ((314.4, 1.4, ZKG),), None); slut(h)
h, q, L, F, X = lille('det gråbeige hus', 318.2, 326.2, 5.4, 8.6, 2.95, 3.3, GB41, ORO, (320.9, 322.6, 325.0), (319.2,), ((322.0, 1.4, ZKG),), 325.8); slut(h)
CR43 = (.66, .585, .455); h, q, L, F = nord(N + 'det høje cremegule hus', 326.2, 338.8, 5.25, 8.3, 5.9, CR43); f, r, b, l = F; X = lambda t: t - 326.2; sadel(h, q, 0, L, 0, 8.3, 5.9, 4.3, ORO, 's', CR43, .1); rende(f, 5.94); plint(F, .35, GRP); cv(f, X, (327.5, 329.7, 334.6, 337.0), 1.0, 1.05, 2.5, 2, 2, W); cv(f, X, (327.5, 329.7, 332.2, 334.6, 337.0), 1.0, 3.75, 5.1, 2, 2, W); doer(f, X(332.2), .2, 2.4, .95, (.10, .12, .11), .05, True); trappe_(f, X(332.2), 1.3, .2, GRP, 1); skorst(h, f, 6.0, 4.15, 9.7, 11.0, TGD, .7); bagside(b, 1.0, 2.2); bagside(b, 3.7, 5.0); slut(h)
h, q, L, F, X = lille('det gråblå hus', 338.8, 343.0, 5.5, 8.0, 2.95, 2.6, (.235, .275, .345), ORD, (340.1,), (342.0,), ((340.9, 1.4, ZKG),), None); slut(h)
WH47 = (.71, .71, .69); h, q, L, F = nord(N + 'det hvide gavlhus', 343.0, 348.9, 5.5, 8.1, 4.6, WH47); f, r, b, l = F; X = lambda t: t - 343.0; sadel(h, q, 0, L, 0, 8.1, 4.6, 4.2, ORO, 's', WH47, .1); rende(f, 4.64); plint(F, .35, SOP); cv(f, X, (344.2, 347.6), 1.0, 1.0, 2.4, 2, 2, W); doer(f, X(345.9), .2, 2.3, .9, (.07, .10, .15), .05, True); cv(f, X, (344.2, 345.9, 347.6), .9, 3.1, 4.2, 2, 1, W); win(l, 3.3, 4.8, 5.3, 6.5, 2, 2, W); bagside(b, 1.0, 2.2); slut(h)

# ================= the long red-brick row: two floors on a high basement, a steep tiled attic, flat-topped bays up to the roof
RBR, RBD, SAN = B(.375, .145, .095), B(.290, .110, .075), (.56, .505, .40); BAYS = [(351.4, 352.6, 350.8, 353.4), (357.4, 358.8, 356.9, 359.5), (363.5, 365.1, 363.0, 365.9), (369.7, 371.2, 369.2, 372.0), (376.1, 377.5, 375.6, 378.0), (382.3, 383.7, 381.9, 384.8), (388.8, 390.0, 388.1, 390.8)]
h, q, L, F = nord(N + 'den lange murstensrække', 349.5, 394.3, 6.9, 9.0, 7.4, RBR); f, r, b, l = F; X = lambda t: t - 349.5; O4.mans(h, q, 0, L, 9.0, 7.4, 9.9, 1.3, 11.4, ORD, (.16, .10, .075), RBR, 0, .2); [bd(y, 0, 1.05, (.36, .35, .33), .04) for y in F]; bd(f, 4.1, 4.28, RBD, .05); bd(f, 7.15, 7.4, (.25, .25, .25), .25)
for i, (a, b_, u, v) in enumerate(BAYS):
    K = [(X(u), 0), (X(a), .85), (X(b_), .85), (X(v), 0)]; zt = 9.7 if i % 3 != 2 else 7.5; O4.karnap(h, f, K, zt, RBR, (.20, .20, .205), ((1.95, 3.5), (5.0, 6.55)) + (((7.9, 9.2),) if zt > 8 else ()), .12, 2, SAN, W, 1.05)
    BY = [f.p(x, 0, o + (.05 if o else 0))[:2] for x, o in K]
    for A, Z in zip(BY, BY[1:]): g = h.face(A, Z); g.rect(0, g.L, 0, 1.05, (.36, .35, .33), .03); g.box(-.02, g.L + .02, 4.1, 4.28, SAN, .07, 0)
    if zt < 8: P = [f.p(x, 0, o)[:2] for x, o in K]; [(g.rect(0, g.L, 7.55, 8.4, SAN, .05), [g.rect(x, x + .07, 7.7, 8.25, (.20, .19, .17), .06) for x in [.1 + .18 * j for j in range(int((g.L - .1) / .18))]]) for g in (h.face(A, Z) for A, Z in zip(P, P[1:]))]
MEL = [(a + b_) / 2 for a, b_ in zip([349.5] + [v for *_, v in BAYS], [u for _, _, u, _ in BAYS] + [394.3])][1:]
for i, t in enumerate(MEL):
    x = X(t); [win(f, x - .5, x + .5, z0, z1, 2, 2, W, SAN) for z0, z1 in ((5.0, 6.55),)]; flad(h, f, x, 7.75, 1.5, 1.6, 1.6, (.62, .62, .60), 1.2, 7.95, 9.15, 2, -.25, W, (.50, .50, .49))
    if i % 2 == 0: f.rect(x - .72, x + .72, 1.05, 3.95, SAN, .04); doer(f, x, 1.05, 3.1, 1.0, (.13, .075, .050), .06, True); f.rect(x - .5, x + .5, 3.2, 3.75, GLB, .06); trappe_(f, x, 1.5, 1.05, (.33, .32, .31), 5)
    else: win(f, x - .5, x + .5, 1.95, 3.5, 2, 2, W, SAN)
[f.window(X((u + v) / 2), .35, .85, .8, 2, 1, W, .06, .9) for *_, u, v in BAYS]; [skorst(h, f, X(t), 4.5, 11.0, 12.6, RBD, .9) for t in (355.0, 367.6, 380.0, 392.0)]; bagside(b, 1.9, 3.4); bagside(b, 4.9, 6.4); [wn(y, (2.0, 6.5), ((1.95, 3.4), (4.9, 6.4)), 1.0, 2, 2, W) for y in (r, l)]; roere(f, (X(354.5), X(366.6), X(379.0), X(391.4)), 7.2); slut(h)
h, F = rh(N + 'murstensrækken, hjørnet ved Engboulevarden', [(394.3, 6.1), (401.1, 6.1), (403.2, 8.0), (404.6, 23.5), (397.8, 23.7), (397.7, 15.9), (394.3, 15.9)], 0, 8.0, RBR); [bd(y, 0, 1.05, (.36, .35, .33), .04) for y in F]; [y.box(-.05, y.L + .05, 7.75, 8.02, SAN, .16, 0) for y in F]; [bd(y, 4.1, 4.28, SAN, .05) for y in F[:3]]
[win(y, c - w / 2, c + w / 2, z0, z1, 2, 2, W, SAN) for y, C, w in ((F[0], (1.5, 4.0, 5.9), 1.1), (F[1], (1.4,), 1.3), (F[2], (1.6, 4.4, 7.4, 10.4, 13.6), 1.1)) for c in C for z0, z1 in ((1.95, 3.5), (5.1, 6.7))]
q = Q(pt(394.3, 6.1), pt(403.2, 6.1)); valm(h, Q(pt(394.3, 7.0), pt(403.0, 7.0)), 0, 8.7, -.6, 9.0, 8.0, 4.0, ORD, .25); q2 = Q(pt(404.0, 15.0), pt(404.6, 23.5)); valm(h, Q(F[2].p(7.0, 0)[:2], F[2].p(F[2].L, 0)[:2]), 0, F[2].L - 7.0, 0, 6.8, 8.0, 3.2, ORD, .25)
for y, x, w in ((F[2], 4.4, 3.6), (F[0], 2.6, 3.4)): y.poly([(x - w / 2, 8.0), (x + w / 2, 8.0), (x + w / 2, 8.9), (x, 11.0), (x - w / 2, 8.9)], RBR, .05); win(y, x - .55, x + .55, 8.4, 9.7, 2, 2, W, SAN); gkv(h, y, x, 8.0, w, .9, 2.1, 3.0, RBR, ORD, 1.1, 8.4, 9.7, 2, 2, -.05, W, RBR)
skorst(h, F[0], 3.6, 4.0, 11.0, 12.8, RBD, .9); slut(h)
pt = _blid; hk(N + 'den runde hæk foran murstensrækken', pt(392.0, 5.65), pt(395.2, 5.65), .8, 1.3, HA1, 11115)

# ================= east side: the red flats on a grey base, lattice balconies, a brown hipped roof
RFB, BTG, LAT = B(.400, .110, .070), (.330, .315, .285), (.36, .355, .33); pt = _retv; BRT = (.150, .095, .070)
def gitter(h, y, a, b_, z): y.box(a, b_, z - .22, z, LAT, .12, -1.4); y.rect(a, b_, z, z + 1.0, LAT, .02); [[y.poly([(x + .09 * math.cos(k * math.pi / 2), z + .17 + .22 * j + .085 * math.sin(k * math.pi / 2)) for k in range(4)], (.060, .060, .058), .03) for x in [a + .12 + .22 * i for i in range(int((b_ - a - .1) / .22))]] for j in range(4)]
def blok(h, q, x0, x1, D, balk, vin_):
    F = mur(h, q, x0, x1, 0, D, 0, 6.9, RFB); [bd(y, 0, 1.3, BTG, .03) for y in F]; valm(h, q, x0, x1, 0, D, 6.95, 3.4, BRT, .5); y = F[0]; [bd(z, 6.75, 6.98, (.20, .205, .21), .45) for z in F]
    for a, b_ in balk:
        for z in (1.45, 4.3): y.rect(a, b_, z, z + 2.45, (.085, .035, .026), .025); y.rect(a + .25, a + 1.15, z + .02, z + 2.15, W, .04); y.rect(a + .33, a + 1.07, z + .2, z + 2.05, GLB, .055); win(y, b_ - 1.2, b_ - .25, z + .85, z + 2.1, 1, 1, W); gitter(h, y, a, b_, z)
    for x in vin_: [win(y, x - .6, x + .6, z, z + 1.4, 1, 1, W, LAT) for z in (1.95, 4.8)]
    return F
h = ny(N + 'den røde boligblok'); A_, Z_ = pt(286.6, -34.8), pt(286.6, -7.1); q = Q(Z_, A_); q = Q(pt(286.6, -35.4), pt(286.6, -7.1)) if 0 else Q(pt(286.6, -7.1), pt(286.6, -35.4)); L = 28.3
F = blok(h, q, 0, L, 9.7, ((.2, 3.0), (9.6, 12.2), (17.9, 20.5), (25.2, 28.0)), (4.9, 7.7, 14.0, 16.3, 22.1, 24.0)) if Polygon([q(0, 0), q(1, 0), q(1, 1)]).is_valid else None
q = Q(pt(311.4, -3.95), pt(293.8, -3.95)); F = blok(h, q, 0, 17.6, 9.6, ((14.6, 17.4),), (1.6, 4.4, 7.2, 10.0, 12.8)); g = F[1]; [gitter(h, g, .15, 2.9, z) for z in (1.45, 4.3)]; [(g.rect(.15, 2.9, z, z + 2.45, (.085, .035, .026), .025), g.rect(.5, 1.5, z, z + 2.15, W, .04), g.rect(.6, 1.4, z + .2, z + 2.05, GLB, .055)) for z in (1.45, 4.3)]; slut(h)
# ---- the low houses behind the flats, seen only from a distance
def lilleo(n, t0, t1, D, e, rr, c, tag, vin_, dor, kv=()):
    h, q, L, F, X = ost(n, t0, t1, D, e, c, -4.45); f, r, b, l = F; sadel(h, q, 0, L, 0, D, e, rr, tag, 's', c, .1); rende(f, e + .04); plint(F, .32, SOP); cv(f, X, vin_, 1.0, 1.0, 2.45, 2, 2, W)
    for d in dor: doer(f, X(d), .2, 2.35, .9, (.13, .09, .06), .05, True); trappe_(f, X(d), 1.2, .2, GRP, 1)
    for t in kv: zk(h, f, X(t), e + .45, 1.5, 1.3, ZKG, ZKG)
    bagside(b, 1.0, 2.1); slut(h)
lilleo('det rosa hus på østsiden', 311.7, 323.0, 8.9, 3.0, 3.6, (.60, .36, .31), ORO, (313.2, 315.3, 319.4, 321.5), (317.3,), (314.6, 320.3))
lilleo('det hvide hus på østsiden', 323.0, 335.0, 9.0, 3.0, 3.5, (.68, .675, .65), ORD, (324.5, 326.6, 331.0, 333.2), (328.8,), (326.0, 331.8))
lilleo('det orangegule hus på østsiden', 335.0, 347.7, 9.0, 3.1, 3.9, (.66, .385, .130), ORD, (336.5, 338.6, 343.0, 345.8), (340.8,), (338.4, 344.2))
# ---- the tall pale house with its square bay
PAL = (.60, .605, .61); h, q, L, F, X = ost('det lysegrå hus med karnap', 348.7, 356.2, 9.1, 6.3, PAL, -5.8); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.1, 6.3, 3.4, G.SLATE, 's', PAL, .15); plint(F, .5, GRP); E_ = mur(h, q, X(352.4), X(350.0), -1.25, 3.0, 0, 7.0, PAL); y = E_[0]; sadel(h, q, X(352.4), X(350.0), -1.25, 4.0, 7.0, 1.5, G.SLATE, 'd', PAL, .15, W); [win(z, z.L / 2 - w / 2 if z is y else a, (z.L / 2 + w / 2) if z is y else a + w, z0, z1, 2, 2, W) for z, a, w in ((y, 0, 1.4), (E_[1], .2, .8), (E_[3], 3.25, .8)) for z0, z1 in ((1.2, 2.8), (4.2, 5.7))]
cv(f, X, (354.6,), 1.1, 4.2, 5.7, 2, 2, W); doer(f, X(354.6), .5, 2.7, 1.0, (.09, .11, .13), .05, True); trappe_(f, X(354.6), 1.4, .5, GRP, 3); wn(r, (2.5, 6.0), ((1.2, 2.7), (4.2, 5.6)), 1.0, 2, 2, W); wn(l, (2.5, 6.0), ((1.2, 2.7), (4.2, 5.6)), 1.0, 2, 2, W); bagside(b, 1.2, 2.6); bagside(b, 4.2, 5.5); slut(h)
# ---- cream gabled house, brick house, the corner house at Engboulevarden
CRG = (.60, .50, .36); h, q, L, F, X = ost('det cremefarvede gavlhus', 358.6, 372.6, 9.2, 5.9, CRG, -5.75); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.2, 5.9, 4.2, (.230, .070, .045), 's', CRG, .15); plint(F, .6, GRP); rende(f, 5.94); cv(f, X, (360.2, 362.6, 368.2, 370.9), 1.05, 1.2, 2.7, 2, 2, W); cv(f, X, (360.2, 362.6, 365.4, 368.2, 370.9), 1.05, 3.9, 5.3, 2, 2, W); doer(f, X(365.4), .5, 2.7, 1.0, (.12, .08, .06), .05, True); trappe_(f, X(365.4), 1.5, .5, GRP, 3); [win(l, a, a + 1.0, z0, z1, 2, 2, W) for a in (2.6, 5.4) for z0, z1 in ((1.2, 2.6), (3.9, 5.2), (6.5, 7.7))]; bagside(b, 1.2, 2.6); bagside(b, 3.9, 5.2); skorst(h, f, 6.9, 4.6, 9.8, 11.2, TGD, .7); slut(h)
h, q, L, F, X = ost('murstenshuset med den hvide gavl', 374.9, 384.95, 9.2, 6.0, RBR, -5.1); f, r, b, l = F; O4.mans(h, q, 0, L, 9.2, 6.0, 8.4, 1.1, 9.8, (.165, .060, .045), (.13, .10, .09), (.62, .62, .60), 0, .2); plint(F, .9, GRP); cv(f, X, (376.4, 378.5, 380.6, 383.2), 1.1, 1.6, 3.2, 2, 2, W); cv(f, X, (376.4, 378.5, 380.6, 383.2), 1.1, 4.2, 5.6, 2, 2, W); zk(h, f, X(379.9), 6.4, 1.9, 1.6, W, ZKG, 2, 1.4, -.25); [f.window(X(c), .25, .7, .8, 2, 1, W, .06, .05) for c in (376.4, 378.5, 380.6, 383.2)]; bagside(b, 1.6, 3.0); bagside(b, 4.2, 5.5); wn(r, (2.6, 6.4), ((1.6, 3.1), (4.2, 5.5)), 1.0, 2, 2, W); slut(h)
RED, GRY9, SLM = B(.405, .155, .085), (.40, .405, .415), (.105, .115, .100); R_ = [(385.1, -14.1), (402.0, -14.1), (402.0, -7.0), (400.2, -5.1), (385.1, -5.1)]
h, F = rh(N + 'det røde hjørnehus ved Engboulevarden', R_, 0, 4.75, RED); [bd(y, 0, 1.35, GRY9, .05) for y in F]; [y.box(-.03, y.L + .03, 4.5, 4.8, W, .26, 0) for y in F]; [y.box(a, a + .5, 1.35, 4.5, W, .07, 0) for y in F[1:4] for a in (0, y.L - .5)]
def hvram(y, c, w=1.15): y.rect(c - w / 2 - .2, c + w / 2 + .2, 1.75, 4.05, W, .04); y.box(c - w / 2 - .28, c + w / 2 + .28, 1.66, 1.8, W, .12, 0); y.box(c - w / 2 - .25, c + w / 2 + .25, 4.0, 4.14, W, .13, 0); win(y, c - w / 2, c + w / 2, 1.95, 3.85, 2, 2, W)
f = F[3]; [hvram(f, c) for c in (1.9, 4.7, 6.9, 9.1, 11.3, 13.5, 15.5)]; [f.rect(c - .55, c + .55, .35, .95, (.33, .335, .345), .055) for c in (1.8, 4.6, 8.7, 13.3)]; hvram(F[2], F[2].L / 2, 1.3); y = F[1]; hvram(y, 5.4); doer(y, 2.2, 1.35, 3.6, 1.0, W, .05, True); [y.box(1.45, 2.95, 0, 1.33 - .22 * i, (.28, .19, .12), .9 + .28 * i, 0) for i in range(5)]
q = Q(pt(401.9, -5.1), pt(385.1, -5.1)); O4.mans(h, q, .1, 16.7, 9.0, 4.78, 7.4, 1.1, 8.3, SLM, (.10, .105, .10), RED, 0, .15)
for c, w in ((6.0, 2.4), (11.0, 1.5)): gkv(h, f, c, 4.9, w, 2.1, .9, 2.2, W, SLM, w - .5, 5.15, 6.75, 3 if w > 2 else 2, 2, -.1, W, (.55, .55, .54))
skorst(h, f, 8.5, 4.5, 8.0, 9.4, RBD, .8); bagside(F[0], 1.9, 3.5); slut(h)
h, F = fladh('hjørnehuset ved Engboulevarden, skuret', 394.2, 400.9, -26.8, -23.8, 2.5, (.30, .30, .29), FELT); slut(h)
h, F = rh(N + 'huset i gården på østsiden', [(372.8, -30.0), (375.9, -29.3), (375.8, -17.5), (372.8, -17.5)], 0, 2.6, RBD); fladt(h, F, 2.7, ZKG, FELT); slut(h)
# ---- behind the west side
h, F = rh(N + 'det lille hus i gården på vestsiden', [(341.6, 25.5), (351.0, 24.6), (351.6, 30.6), (342.2, 31.5)], 0, 2.9, RBD); q = Q(pt(341.6, 25.5), pt(351.0, 24.6)); sadel(h, q, 0, 9.44, 0, 6.0, 2.9, 2.2, ORD, 's', RBD, .2); [wn(y, (y.L / 2,), ((1.0, 2.1),), 1.0, 2, 1, W) for y in F]; slut(h)

# ================= signs, bollards, lamps, parked cars
pt = _blid; h = ny(N + 'pullerterne ved Engboulevarden'); PUL = [(402.6, o) for o in (-3.2, -1.25, 1.25, 3.2)]; [(O4.ror(h, pt(*p), .075, 0, .78, (.055, .057, .060), 10), O4.ror(h, pt(*p), .078, .78, .88, (.46, .04, .035), 10), O4.ror(h, pt(*p), .078, .88, 1.0, (.70, .70, .68), 10)) for p in PUL]; h.parts = [Point(pt(*p)).buffer(.06) for p in PUL]; slut(h)
h = ny(N + 'skiltet blind vej'); O4.ror(h, pt(284.6, -3.6), .035, 0, 2.9, (.42, .44, .45), 6); a, b_ = pt(284.6, -3.95), pt(284.6, -3.25); y = h.face(b_, a) if 1 else None
for y in (h.face(a, b_), h.face(b_, a)): y.rect(0, .7, 2.1, 2.9, (.030, .100, .330), .05); y.rect(.3, .4, 2.2, 2.55, W, .06); y.rect(.22, .48, 2.53, 2.64, (.52, .04, .035), .065)
h.parts = [Point(pt(284.6, -3.6)).buffer(.05)]; slut(h)
def forbud(i, t, o):                                                                    # no-parking sign
    h = ny(N + 'parkeringsforbudt %d' % i); O4.ror(h, pt(t, o), .035, 0, 3.0, (.42, .44, .45), 6)
    for a, b_ in ((t - .3, t + .3), (t + .3, t - .3)): y = h.face(pt(a, o), pt(b_, o)); c = y.L / 2; [y.poly([(c + k * math.cos(j * math.pi / 8), 2.7 + k * math.sin(j * math.pi / 8)) for j in range(16)], cc_, oo) for k, cc_, oo in ((.3, (.48, .04, .035), .045), (.23, (.030, .075, .290), .055))]; y.poly([(c - .19, 2.84), (c - .14, 2.89), (c + .19, 2.56), (c + .14, 2.51)][::-1], (.48, .04, .035), .065)
    h.parts = [Point(pt(t, o)).buffer(.05)]; slut(h)
[forbud(i, t, o) for i, (t, o) in enumerate(((36.6, 5.2), (201.0, 5.6), (210.6, -5.2), (301.9, 5.3), (396.6, 5.9)))]
h = ny(N + 'brandhanen'); O4.ror(h, pt(76.3, 4.8), .1, 0, .7, (.46, .035, .030), 8); O4.ror(h, pt(76.3, 4.8), .15, .45, .56, (.46, .035, .030), 8); h.parts = [Point(pt(76.3, 4.8)).buffer(.1)]; slut(h)
vejnavn('ved Nørregades sydside', 272.0, -4.9, 'Tværgade', 1, 2.3, False, 1.0); vejnavn('ved Nørregades nordside', 285.2, -9.0, 'Nørregade', 1, .95, False, 1.5)
[streg(1, t, t + 3.0, 2.0 * 0 - .1) for t in (286.0,)]

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
# the pavements are under two metres wide: the houses' collision outline starts a little behind the wall, so they can be ridden
_ST = unary_union([_P(*R_) for R_ in ([(24.5, 3.0), (52.8, 3.0), (52.8, 5.55), (24.5, 7.6)], [(22.0, -3.0), (57.8, -3.0), (57.8, -5.6), (22.0, -7.7)], *[rk(u, v, 3.0, 5.95) for u, v in ((52.8, 57.8), (57.8, 110), (110, 220), (220, 300), (300, 402))], *[rk(u, v, -5.65, -2.9) for u, v in ((57.8, 110), (110, 180.8), (208.5, 220), (220, 300), (300, 402))])])
for h in TV2.HOUSES + HOUSES:                                                                 # cabinets and name plates at the house walls: their collision point goes into the wall, so the pavement can be ridden
    if 'skabe' in h.name or 'vejskiltet ved N' in h.name:
        q = unary_union(h.parts).centroid; m = LineString([pt(0, 0), *[pt(t, 0) for t in range(10, 401, 10)]]); c = m.interpolate(m.project(q)); k = 5.9 / max(.1, c.distance(q)); h.parts = [Point(c.x + (q.x - c.x) * k, c.y + (q.y - c.y) * k).buffer(.1)]
for h in TV1.HOUSES + TV2.HOUSES + HOUSES + [h for h in G.HOUSES if h.name in ('Matas', 'Danmission', 'Perronens Genbrugsbutik', 'Tid & Stil', 'Tværgade, teglejendom') and h.foot.distance(Point(pt(118, 0))) < 50]:
    P = []
    for g in h.parts or []:
        if g.area < .25 or not g.intersects(_ST): P.append(g); continue
        d = g.difference(_ST); P += [x for x in getattr(d, 'geoms', [d]) if x.geom_type == 'Polygon' and x.area > .01]
    h.parts = P or h.parts
OSM = (615804504, 615805320, 615807973, 615806381, 615807731, 615807561, 615807426, 615805125, 615808321, 615808180, 615807168, 615806007, 615807847, 615805509)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
PAVED = [(_P(*rk(284.5, 300.0, 2.6, 6.2)), (128, 124, 116)), (_P(*rk(300.0, 348.0, 2.6, 6.2)), (128, 124, 116)), (_P(*rk(348.0, 402.0, 2.6, 7.3)), (122, 118, 110)), (_P(*rk(294.0, 348.5, -5.2, -2.6)), (128, 124, 116)), (_P(*rk(348.5, 373.5, -6.3, -2.6)), (122, 118, 110)), (_P(*rk(373.5, 402.0, -5.7, -2.6)), (128, 124, 116)), (_P(*rk(402.0, 405.5, -4.5, 5.5)), (128, 124, 116))]
LAWNS = [_P(*a) for a in (rk(283.6, 286.5, -35.0, -5.2), rk(286.5, 293.7, -7.0, -4.9))]
TREES = {}; NYTRAE = []; ART = []; SKILTE = []; KLASSE = {}
pt = _retv; CARS = [_bil(312 + i, t, o, 1, 0) for i, (t, o) in enumerate(((301.5, 3.0), (338.0, 3.0), (345.5, 3.0), (352.0, 3.0), (359.5, 3.0), (366.5, 3.0), (374.0, 3.0), (381.5, 3.0), (389.5, 3.0)))] + [_bil(321, 383.0, -2.7, -1, 0), _bil(322, 374.5, -2.7, -1, 0)]
EGNE = unary_union([LineString([pt(u, 0), pt(v, 0)]).buffer(5.0) for u, v in ((287.0, 311.0), (311.0, 401.0))])
