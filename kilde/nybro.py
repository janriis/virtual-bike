# Nybrogade, house by house: the long block of flats nos. 5-15 (west), nos. 4, 6 and 8, the garages, nos. 12 and 20, the stonemason's yard and the red house at Bruunsvej (east).
# Seen on Street View: nos. 2-8 and the south end of the flats September 2025, everything north of no. 8 September 2019 (no newer pictures exist), roofs from the air. Nos. 31-35 on Vestensborg Alle and Engboulevarden 1 are in their own files.
# Guessed: backs, back gardens, the right-hand side of no. 4 behind its trees, most side windows, the rear buildings of the stonemason.
# vp(s, o): metres from Vestensborg Alle towards Gaabensevej, o > 0 = the flats (south-west), o < 0 = the villas.
import nbouley4, nbouley3, nbouley2, nbouley, sys, types
globals().update({k: v for k, v in vars(nbouley3).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(112); N = 'Nybrogade '
JJ = sys.modules['jesjessen']; TV1 = sys.modules['tvaer']; NO = sys.modules['noerre']; E3 = sys.modules['engboul3']; TE = sys.modules['tesdorpf']; OB4 = sys.modules['oesterbrogade4']
V = [(129.9, 449.1), (125.7, 454.6), (89.3, 502.6), (54.1, 547.4), (16.7, 594.8), (10.6, 602.6), (-10.9, 629.9), (-13.8, 633.6), (-23.2, 645.1)]
S_ = [0]
for a, b_ in zip(V, V[1:]): S_.append(S_[-1] + math.dist(a, b_))
def vp(s, o):
    i = max(0, min(len(V) - 2, next((i for i in range(len(V) - 1) if s <= S_[i + 1]), len(V) - 2))); a, b = V[i], V[i + 1]; L = S_[i + 1] - S_[i]; u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); d = s - S_[i]
    return (a[0] + u[0] * d - u[1] * o, a[1] + u[1] * d + u[0] * o)
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
pt = vp; _om(JJ, 'pl mu stakit kv kl _P M skab lygte'); _om(TV1, 'hm'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx silh karnap busk plader sten_ bed'); _om(sys.modules['engboul2'], 'hoejre lister'); _om(sys.modules['solvej'], '_bil')
_om(E3, 'ccw rund rundvin pylon mod kube baenk sten paddehat staak lampe lw frit konsol'); _om(TE, 'liste brev'); _om(nbouley, 'led hek tvhek kant pille rundt sok trin kv_ port flade baand hv'); _om(nbouley2, 'hydrant he vd'); _om(nbouley3, 'ryk_ind')
BUND[0] = (.42, .41, .38); HK3, LYSG = (.062, .092, .026), (.072, .098, .030); BRF, HVID, GRP, CRG, BAR = (.050, .036, .028), (.74, .735, .70), (.44, .425, .39), B(.50, .43, .32), (.15, .045, .030); RBL = B(.330, .135, .070)
NORD = True                                                                               # Jan approved the September 2019 pictures for the north half on 2027-01-02; False: only the September 2025 pictures (up to no. 8 and the flats)
def rum(h, q, x0, x1, d0, d1, z, c, foot=True): Y = mur(h, q, x0, x1, d0, d1, 0, z, c); h.parts.append(Polygon([q(x0, d0), q(x1, d0), q(x1, d1), q(x0, d1)])); return Y
def tromle(h, P, z0, z1, c, cap):                                                         # wall along a curved line (outside to the right), with a flat top fanned from the last corner
    for a, b in zip(P[:-2], P[1:-1]): y = h.face(a, b); y.rect(0, y.L, z0, z1, c); y.box(-.03, y.L + .03, z1, z1 + .09, cap, .07, 0)
    R = P if Polygon(P).exterior.is_ccw else P[::-1]; h.lid(R, z1 + .05, cap, True)

# ---- nos. 5-15: three storeys of red-brown brick, 97 m long, six stairs in shallow projections, tiled roof with skylights
p_, s0, L_ = 2.557, 86.2, 97.2; h, q, L, F = hv('5-15', s0, s0 + L_, 9.3, 10.8, 11.0, RBR); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.8, 11.0, 4.1, ROED, 's', RBR, .3); sok(F, .28, (.30, .295, .28)); IND = [p_ * (4 + 6 * i) for i in range(6)]; VK = [p_ * k for k in (1, 2, 3)] + [e + p_ * k for e in IND[:-1] for k in range(1, 6)] + [IND[-1] + p_ * k for k in (1, 2, 3)]; KA = (.13, .045, .028)
for y in (f, b):
    for x in VK:
        for z in (2.6, 5.55, 8.5): y.box(x - .72, x + .72, z - .12, z + 1.47, KA, .03, 0); y.window(x, z, z + 1.35, 1.18, 1, 1, (.55, .55, .54) if x < 40 else (.13, .135, .14), .09, .05)
    for x in VK + [v + p_ / 2 for v in VK]: y.window(x, .5, 1.1, .62, 1, 1, (.62, .62, .6), .05, .05)
    rende(y, 11.0)
for i, e in enumerate(IND):
    K_ = mur(h, q, e - 1.7, e + 1.7, -.55, 1, 0, 11.25, RBR); g = K_[0]; [y.box(-.15, y.L + .15, 11.25, 11.42, (.10, .085, .075), .25, 0) for y in K_[:2] + K_[3:]]; h.lid([q(e - 1.9, -.75), q(e + 1.9, -.75), q(e + 1.9, 1.3), q(e - 1.9, 1.3)], 11.43, FELT, True); g.rect(0, g.L, 0, .28, (.30, .295, .28), .03)
    [(g.box(.95, 2.45, z - .12, z + 1.47, KA, .03, 0), g.window(1.7, z, z + 1.35, 1.22, 1, 1, (.55, .55, .54) if i < 1 else (.13, .135, .14), .09, .05)) for z in (4.6, 7.55)]; doer(g, 1.9, .2, 2.4, 1.3, (.16, .045, .025), .05, True); g.box(.9, 2.9, 2.55, 2.66, (.50, .50, .48), .6, 0); g.label(.55, 2.0, .42, .42, .06, str(5 + 2 * i), '#2a2c30', '#c9c8c0'); trin(h, g, 1.9, 1.7, .18, STENC, 1); h.parts.pop()
for i in range(16): lys(h, f, 4 + 5.95 * i, 11.0, 4.1, 5.4, .3 + .25 * (i % 2)); lys(h, b, 4 + 5.95 * i, 11.0, 4.1, 5.4, .35)
[skorst(h, f, e + 5.2, 5.4, 14.4, 16.0, RBR, .9) for e in IND[:-1]]
for y in (l, r):
    for d in (2.4, 5.4, 8.2): [(y.box(d - .6, d + .6, z - .1, z + 1.4, KA, .03, 0), y.window(d, z, z + 1.3, .98, 1, 1, (.13, .135, .14), .09, .05)) for z in (2.6, 5.55, 8.5)]
    y.window(5.4, 11.7, 12.8, .95, 1, 1, (.13, .135, .14), .09, .05)
for e in IND:
    for x in (e - p_ * 2.5, e + p_ * 2.5):
        if 2 < x < L - 2 and (x < e or e == IND[-1]): [b.box(L - x - 1.6, L - x + 1.6, z, z + 1.0, (.60, .60, .585), 1.3, 1.2) for z in (5.4, 8.35)]; [b.box(L - x - 1.6, L - x + 1.6, z - .15, z, (.55, .55, .53), 1.3, 0) for z in (5.4, 8.35)]
slut(h)

# ---- no. 4: white functionalist villa with a tower window, a curved corner and an outside stair
h, q, L, F = he('4', 49.0, 63.7, 14.5, 9.6, 5.2, HVID); f, r, b, l = F; fladt(h, F, 5.28, BRF); sok(F, .22, (.05, .05, .055)); rundt(F, (2.3,), BRF)
Y = rum(h, q, 0, 3.4, -3.0, .5, 5.2, HVID); fladt(h, Y, 5.28, BRF); g = Y[0]; win(g, .35, 2.75, 2.35, 3.95, 4, 2, BRF); g.window(1.7, .35, .95, 1.5, 3, 1, BRF, .06, .05); g.rect(0, g.L, 0, .22, (.05, .05, .055), .03)
T = rum(h, q, 4.0, 9.3, -.4, 5.5, 6.9, HVID); fladt(h, T, 6.98, BRF); g = T[0]; win(g, 2.1, 4.0, 1.9, 5.5, 3, 4, BRF); g.window(3.0, .3, .95, 1.9, 4, 1, BRF, .06, .05); g.rect(0, g.L, 0, .22, (.05, .05, .055), .03)
bu = lambda rr, n=8: [q(3.4 + rr * math.sin(math.pi / 2 * i / n), -.4 - rr * math.cos(math.pi / 2 * i / n)) for i in range(n + 1)]
P3 = bu(1.5); tromle(h, P3 + [q(3.4, -.4)], 0, 4.85, HVID, BRF); y = h.face(P3[3], P3[5]); y.window(y.L / 2, 2.5, 4.1, .42, 1, 2, BRF, .12, .1)
P3 = bu(2.55); tromle(h, P3 + [q(3.4, -.4)], 0, 2.15, HVID, (.20, .14, .09)); tromle(h, bu(2.58) + [q(3.4, -.4)], 0, .22, (.05, .05, .055), (.05, .05, .055)); h.parts.append(Polygon(P3 + [q(3.4, -.4)]).buffer(0))
[h.block(ccw([q(9.9 + .32 * i, -1.5), q(9.9 + .32 * i + .33, -1.5), q(9.9 + .32 * i + .33, 0), q(9.9 + .32 * i, 0)]), 0, 2.1 - .19 * i, HVID, (.20, .20, .205)) for i in range(11)]; h.parts.append(Polygon([q(9.9, -1.5), q(13.4, -1.5), q(13.4, 0), q(9.9, 0)])); railing(h, q(9.9, -1.45), q(11.0, -1.45), 2.1, 3.0, BRF, .5); doer(f, 10.5, 2.1, 4.2, 1.0, (.10, .055, .035), .05, True); win(f, 11.9, 13.9, 2.5, 4.0, 3, 2, BRF); skorst(h, f, 1.0, 5, 5.2, 6.1, HVID, .5); slut(h)
# ---- no. 6: two red brick gables with brown barge boards, white balcony over a glazed bay
h, q, L, F = he('6', 72.7, 79.6, 12.1, 11.5, 5.3, RB2); f, r, b, l = F; sadel(h, q, 0, L, 0, 11.5, 5.3, 2.4, BRT, 'd', RB2, .4, BAR); sok(F, .5); rundt(F, (1.1, 4.0)); Y = rum(h, q, -2.4, 2.9, -2.3, 7, 4.15, RB2); sadel(h, q, -2.4, 2.9, -2.3, 7, 4.15, 2.3, BRT, 'd', RB2, .5, BAR); g = Y[0]; g.rect(0, g.L, 0, .5, (.30, .295, .28), .03)
win(g, 3.55, 4.45, 3.95, 4.85, 1, 1, W); win(g, 1.7, 4.5, 1.15, 2.55, 6, 1, W); [g.box(1.5, 4.7, 2.7 + .1 * i, 2.8 + .1 * i, (.40, .13, .065), .55 - .12 * i, 0) for i in range(4)]; win(f, 3.95, 5.35, 4.3, 5.2, 2, 1, W)
Y = rum(h, q, 2.9, 6.9, -1.5, .5, 2.55, RB2); g = Y[0]; win(g, .15, 3.85, .85, 2.4, 7, 1, (.16, .10, .07)); Y[1].window(1.0, .85, 2.4, 1.2, 2, 1, (.16, .10, .07), .06, .05); [y.box(-.05, y.L + .05, 2.45, 2.6, (.14, .09, .06), .1, 0) for y in Y[:2]]; [y.box(0, y.L, 2.6, 3.85, (.70, .70, .68), .08, 0) for y in Y[:2]]; fladt(h, Y, 2.62, (.30, .30, .30)); skorst(h, f, 3.0, 7, 7.2, 8.6, RB2, .6); slut(h)
h, q, L, F = he('6, carport', 69.9, 72.6, 17.9, 6, 2.0, (.20, .17, .15)); fladt(h, F, 2.2, (.25, .16, .11)); F[0].rect(.1, L - .1, 0, 1.95, (.045, .045, .047), .03); F[0].box(-.1, L + .1, 1.95, 2.35, (.36, .27, .20), .3, 0); slut(h)
# ---- no. 8: cream brick gable with shutters, red tiles, and a small glass house with two gables on the south side
h, q, L, F = he('8', 98.9, 111.6, 18.6, 10.3, 4.2, CRG); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.3, 4.2, 5.1, ROED, 'd', CRG, .4, W); sok(F, .75); rundt(F, (1.8,)); m = L / 2; win(f, 2.6, 5.0, 4.75, 5.95, 4, 1, W); [f.box(x, x + .55, 4.7, 6.0, (.58, .58, .56), .06, 0) for x in (1.95, 5.1)]; win(f, 2.5, 5.1, 1.75, 3.3, 4, 2, W); [f.box(2.3, 5.3, 3.45 + .09 * i, 3.55 + .09 * i, (.40, .13, .065), .45 - .11 * i, 0) for i in range(4)]; kv_(f, [(2.9, 4.6)], .2, .65); win(f, 8.0, 10.2, 1.75, 3.3, 4, 2, W); [f.rect(m - .1, m + .1, 7.7 + .25 * i, 7.85 + .25 * i, (.10, .09, .08), .03) for i in range(4)]; skorst(h, f, m + .1, 6.5, 8.9, 10.1, CRG, .6); slut(h)
h, q, L, F = he('8, udestue', 95.6, 98.9, 19.6, 6, 2.2, W)
for y in F[:2] + F[3:]: y.window(y.L / 2, .45, 2.1, y.L - .2, max(3, int(y.L / .8)), 1, W, .04, .03)
for x in (0, 1.65):
    K_ = mur(h, q, x, x + 1.65, 0, 6, 2.2, 2.25, W); h.parts.pop() if len(h.parts) > 1 else None; sadel(h, q, x, x + 1.65, 0, 6, 2.2, 1.0, (.17, .20, .22), 'd', (.20, .24, .26), .05, W)
slut(h)
# ---- no. 10: two rows of garages with white doors along an asphalt drive
for n, a, b_, c, inv in (('10, garagerne mod syd', 115.6, 120.7, (.60, .59, .56), 3), ('10, garagerne mod nord', 128.6, 134.2, (.36, .345, .31), 1)):
    h, q, L, F = he(n, a, b_, 9.7, 26.2, 2.2, c); fladt(h, F, 2.3, (.19, .10, .075)); y = F[inv]; [port(y, 1.35 + 2.6 * i, 2.35, 1.95, (.63, .63, .61)) for i in range(10)]; [y.rect(1.34 + 2.6 * i, 1.36 + 2.6 * i, .05, 1.95, (.3, .3, .3), .09) for i in range(10)]; y.box(0, y.L, 2.1, 2.32, (.24, .11, .075), .25, 0)
    g = F[0]; g.rect(0, g.L, 2.2, 2.62, c); g.box(-.1, g.L + .1, 2.6, 2.72, (.34, .11, .06), .16, -.2); slut(h)
# ---- no. 12: red brick villa, projecting gable over a flat-roofed bay, black wooden terrace
h, q, L, F = he('12', 137.1, 146.2, 13.9, 10.0, 4.5, RB2); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.0, 4.5, 4.9, ROED, 's', RB2, .15); sok(F, .5); rundt(F, (1.5,)); K_ = frontgavl(h, q, .8, 4.8, -.1, 5, 5.5, 2.8, RB2, ROED, None); win(K_[0], .75, 3.2, 4.45, 5.45, 4, 1, W)
Y = rum(h, q, 0, 4.9, -1.5, .5, 4.3, RB2); fladt(h, Y, 4.36, (.26, .10, .06)); g = Y[0]; g.rect(0, g.L, 0, .5, (.30, .295, .28), .03); win(g, .9, 3.9, 1.65, 3.0, 4, 1, W); g.window(2.4, .1, .45, 1.5, 3, 1, W, .06, .05); win(f, 5.3, 6.2, 1.65, 3.0, 1, 1, W); win(f, 6.7, 8.6, 1.4, 3.0, 3, 1, W); [win(r, x, x + .9, 4.9, 5.9, 1, 1, W) for x in (2.4, 4.7, 6.8)]; win(l, 4.0, 4.7, 4.9, 5.8, 1, 1, W); bue(l, 5.2, 0, 2.3, 1.1, (.06, .03, .02), .8, .05); skorst(h, f, 5.3, 5.0, 9.0, 10.2, RB2, .7)
SO_ = (.030, .030, .032); f.box(4.95, L + .3, .75, .9, SO_, 2.2, 0); [railing(h, q(*a), q(*b2), .9, 1.75, SO_, 1.1) for a, b2 in (((4.95, -2.2), (L + .3, -2.2)), ((L + .3, -2.2), (L + .3, 0)))]; [f.box(4.95, L + .3, z, z + .12, SO_, 2.22, 2.17) for z in (1.15, 1.45)]; h.parts.append(Polygon([q(4.95, -2.2), q(L + .3, -2.2), q(L + .3, 0), q(4.95, 0)])); slut(h)
# ---- no. 20: grey rendered functionalist house with a flat roof, blue door on the south side
h, q, L, F = he('20', 167.9, 176.7, 12.3, 11.2, 6.2, GRP); f, r, b, l = F; fladt(h, F, 6.3, (.10, .105, .105)); [y.box(-.15, y.L + .15, 6.15, 6.3, (.10, .105, .105), .18, 0) for y in F]; sok(F, .55, (.33, .32, .30)); K_ = rum(h, q, -3.5, 0, 2.8, 11.2, 6.2, GRP); fladt(h, K_, 6.3, (.10, .105, .105)); [win(b, x - .6, x + .6, z, z + 1.35, 2, 2, W) for x in (b.L * .25, b.L * .72) for z in (1.3, 4.0)]
[win(f, a, b2, z0, z1, 2, 2, W) for a, b2, z0, z1 in ((5.8, 7.5, 3.95, 5.35), (5.8, 7.5, 1.3, 2.65), (1.5, 3.7, 1.3, 2.65), (1.7, 3.4, 3.95, 5.35))]; [win(K_[0], 1.0, 2.5, z, z + 1.35, 2, 2, W) for z in (1.3, 3.95)]; doer(r, 3.3, .9, 3.0, 1.0, (.13, .22, .34), .05, True); r.window(4.9, 1.6, 5.3, .5, 1, 5, (.10, .10, .10), .06, .05); [win(r, 8.2, 9.3, z, z + 1.1, 2, 2, W) for z in (1.6, 4.2)]; win(r, 6.4, 7.0, 2.1, 2.7, 1, 1, W)
r.box(2.5, 5.6, 0, .85, (.42, .41, .39), 1.3, 0); trin(h, r, 1.6, 1.2, .8, (.24, .13, .09), 4); railing(h, r.p(2.5, 0, 1.25)[:2], r.p(5.6, 0, 1.25)[:2], .85, 1.7, W, .16); skorst(h, f, 3.6, 5.5, 6.2, 6.9, (.30, .30, .29), .8); slut(h)
h, q, L, F = he('20, udestue', 180.3, 183.6, 17.0, 5, 2.3, W); [y.window(y.L / 2, .4, 2.15, y.L - .2, int(y.L / .8), 1, W, .04, .03) for y in F]; sadel(h, q, 0, L, 0, 5, 2.3, 1.2, (.19, .22, .24), 'd', (.20, .24, .26), .05, W); slut(h)
# ---- the stonemason's yard: low brick office, sheds, rows of gravestones, white rail fence, sign at the gate
h, q, L, F = he('26, stenhuggerens kontor', 193.4, 206.8, 30.0, 7.0, 2.9, RB); fladt(h, F, 3.0, (.11, .10, .10)); win(F[0], 1.0, 3.4, 1.0, 2.2, 1, 1, W); win(F[0], 6.0, 7.6, 1.1, 2.2, 2, 1, W); doer(F[0], 10.2, .1, 2.2, 1.0, W, .05, True); win(F[0], 11.0, 12.6, .9, 2.2, 2, 1, W); slut(h)
h, q, L, F = he('26, skuret', 199.0, 208.6, 21.0, 4.2, 2.4, (.20, .195, .19)); fladt(h, F, 2.5, (.15, .15, .155)); slut(h); h, q, L, F = he('26, hvidt skur', 201.0, 204.6, 13.6, 5.2, 1.75, (.52, .51, .49)); fladt(h, F, 1.85, (.37, .30, .21)); slut(h)
h, q, L, F = he('20, garage mod gården', 180.6, 187.9, 33.1, 7.1, 2.6, (.42, .41, .39)); sadel(h, q, 0, L, 0, 7.1, 2.6, 2.3, MT, 'd', (.42, .41, .39), .2); port(F[0], 3.6, 2.6, 2.1, (.40, .41, .42)); slut(h)
STF = ((.095, .095, .10), (.30, .22, .20), (.33, .33, .32), (.19, .17, .165), (.26, .135, .115), (.44, .43, .41)); h = ny(N + 'stenhuggerens gravsten'); K = [(s, o) for s in (198.6, 200.0, 207.3, 208.6) for o in (-9.0, -10.4, -11.8)] + [(196.9, -9 - 1.5 * i) for i in range(11)] + [(189.9, -10 - 1.5 * i) for i in range(12)]; h.parts = []
for i, (s, o) in enumerate(K): w, z = .32 + .1 * (i * 7 % 3), .5 + .12 * (i * 5 % 4); R = ccw([vp(s - .09, o - w), vp(s + .09, o - w), vp(s + .09, o + w), vp(s - .09, o + w)]); h.block(R, 0, z, STF[i % 6]); R2_ = ccw([vp(s - .16, o - w - .08), vp(s + .16, o - w - .08), vp(s + .16, o + w + .08), vp(s - .16, o + w + .08)]); h.block(R2_, 0, .1, STF[(i + 2) % 6]); h.parts.append(Polygon(R))
slut(h)
h = ny(N + 'stenhuggerens skilt'); [O4.ror(h, vp(s, -6.9), .035, 0, 1.75, (.60, .60, .58), 6) for s in (193.0, 195.2)]; y = h.face(vp(195.2, -6.85), vp(193.0, -6.85)); y.rect(0, y.L, .95, 1.7, (.66, .66, .64), .03); y.label(y.L / 2, 1.4, 1.95, .3, .05, 'SCHIØLERS EFTF.', '#33383c', ''); y = h.face(vp(193.0, -6.95), vp(195.2, -6.95)); y.rect(0, y.L, .95, 1.7, (.66, .66, .64), .03); h.parts = [LineString([vp(193.0, -6.9), vp(195.2, -6.9)]).buffer(.05)]; slut(h)
HVH = (.50, .49, .46); O4.fence(N + '26, hvidt rørhegn', [vp(197.9, -6.7), vp(210.6, -7.6)], .65, HVH, .6, .05, 2.4); [pille('26, granitstolpe %d' % i, s, -6.7, .3, .95, STENC, STENC, .04) for i, s in enumerate((197.6, 205.4))]
# ---- the red house on the corner of Bruunsvej: steep gable to the street under slate-grey eternit, white barge boards
h, q, L, F = hm('x', vp(220.7, -6.9), vp(211.9, -9.6), 10.2, 2.7, RBL); h.name = 'Bruunsvej 2'; f, r, b, l = F; sadel(h, q, 0, L, 0, 10.2, 2.7, 3.9, MT, 'd', RBL, .55, (.58, .58, .56)); sok(F, .2); rundt(F, (.9,), BRF); win(f, 3.6, 5.0, 3.2, 4.4, 2, 1, BRF); f.box(3.45, 5.15, 3.02, 3.14, (.60, .60, .58), .12, 0); f.box(.3, 3.2, 1.85, 2.0, (.22, .07, .04), .07, 0)
for x, sgn in ((1.0, 1), (2.6, 1), (6.3, -1), (7.9, -1)): z = 2.7 + 3.9 * (1 - abs(x - L / 2) / (L / 2)) - .12; f.box(x - .05, x + .05, z - .75, z, (.58, .58, .56), .5, .42); f.box(x - .05, x + .05, z - .12, z, (.58, .58, .56), .5, 0)
for y in (l, r): kvist(h, y, 5.2, 2.95, 2.9, 1.7, 2.4, (.085, .050, .035), MT, -.4, 2)
skorst(h, f, L / 2 + .2, 7.4, 6.2, 7.4, (.40, .33, .20), .6); slut(h); O4.fence('Bruunsvej 2, lavt hegn', [vp(221.5, -6.9), vp(238.0, -6.9)], .6, HVH, .5, .05, 2.3); busk('Bruunsvej 2, træbusk', vp(224.0, -8.6), 3.0, 3.9, HK3, 16601); hek('Bruunsvej 2, hæk', 228.0, 238.0, -7.9, .85, .8, HK1, 306); [busk('Bruunsvej 2, bed %d' % i, vp(227.0 + 2.6 * i, -8.9), 1.5, .9 + .3 * (i % 2), (HK3, LYSG, HK1)[i % 3], 16602 + i) for i in range(4)]

# ---- gardens from south to north
HE = -6.75; WP = (.58, .575, .55); TR = (.27, .175, .095); BOGH = (.135, .085, .035)
h = ny(N + '2-4, rød havemur'); kl(h, 39.3, 42.4, -7.4, -7.15, 0, 1.6, RB); kl(h, 39.25, 42.45, -7.46, -7.09, 1.6, 1.72, (.34, .11, .06)); kl(h, 37.2, 39.2, -8.2, -8.12, 0, 1.85, (.07, .045, .035)); h.parts = [LineString([vp(39.3, -7.3), vp(42.4, -7.3)]).buffer(.13)]; slut(h)
h = ny(N + '4, hvidt pillehegn'); h.parts = []
for a, b_ in ((43.0, 51.8), (55.5, 69.3)):
    n_ = round((b_ - a) / 2.2); st = (b_ - a) / n_; kl(h, a, b_, -6.85, -6.65, 0, .3, WP); [kl(h, a + st * i - .14, a + st * i + .14, -6.9, -6.6, 0, .92, WP) for i in range(n_ + 1)]; [kl(h, a, b_, -6.78, -6.72, z, z + .11, TR) for z in (.45, .72)]; h.parts.append(LineString([vp(a, -6.75), vp(b_, -6.75)]).buffer(.14))
slut(h); brev('4, rød postkasse', 54.9, -7.3, (.42, .02, .02)); [busk('4, have %d' % i, vp(s, o), w, z, c, 16606 + i) for i, (s, o, w, z, c) in enumerate(((64.9, -9.2, 2.4, 2.5, HK1), (66.7, -8.4, 2.2, 2.1, HK2), (62.7, -8.6, 1.4, 1.6, (.20, .08, .05)), (55.8, -10.6, 1.4, .9, HK1), (44.2, -8.4, 2.3, 2.4, LYSG)))]
tvhek('4-6, hækken', 69.7, -7.0, -17.5, 1.5, .8, HK1, 308); hek('6, hæk', 73.4, 82.3, HE, 1.0, 1.0, HK1, 310); [busk('6, bed %d' % i, vp(s, -8.5), 1.3, z, c, 16612 + i) for i, (s, z, c) in enumerate(((75.0, 1.1, HK3), (77.4, 1.0, (.27, .14, .04)), (79.5, 1.1, (.26, .11, .035)), (81.7, 1.4, (.16, .11, .05))))]; brev('6, postkasse', 82.9, -6.9, (.25, .26, .27))
hek('8, brun bøgehæk', 84.2, 106.9, HE, 1.05, .9, BOGH, 312); [busk('8, krat %d' % i, vp(85.8 + 2.15 * i, -9.3 - .8 * (i % 2)), 3.3, 3.4 + .55 * (i % 3), (HK2, HK1, HK3, LYSG)[i % 4], 16616 + i) for i in range(8)]; busk('8, rund busk', vp(106.0, -13.5), 1.7, 1.9, HK1, 16625); skab('8, grønt elskab', (107.8, -6.9, 1.3, 1.0)); hek('8, brun hæk nord', 111.2, 113.6, HE, 1.05, .9, BOGH, 314); brev('8, postkasse', 110.7, -6.9, (.10, .10, .10)); tvhek('8-10, hækken', 113.9, -8.0, -28.0, 2.2, 1.0, HK1, 316)
[busk('10, vedbend %d' % i, vp(s, o), w, z, HK1, 16626 + i) for i, (s, o, w, z) in enumerate(((114.8, -8.2, 2.3, 2.2), (116.9, -8.3, 2.5, 2.7), (118.9, -8.2, 2.3, 2.3), (129.7, -8.2, 2.2, 1.4), (131.6, -8.3, 2.3, 1.5), (133.4, -8.2, 2.3, 1.8)))]
hek('12, hæk', 137.5, 142.5, HE, 1.0, .9, HK1, 318); hydrant('12, den røde brandhane', 140.9, -6.2); h = ny(N + '12, sort port'); kl(h, 134.4, 137.0, -15.3, -15.2, 0, 1.9, SO_); h.parts = [LineString([vp(134.4, -15.25), vp(137.0, -15.25)]).buffer(.07)]; slut(h); hek('12, hæk nord', 145.2, 149.2, HE, 1.7, 1.0, HK1, 320); tvhek('12-20, hækken', 149.0, -7.6, -13.5, 1.7, .9, HK1, 322)
liste('20, hvidt lamelhegn', [(150.9, -6.8), (159.3, -6.8), (161.0, -16.0)], 1.65, (.47, .46, .42)); hek('20, hæk', 168.0, 189.2, HE, 1.6, 1.1, HK1, 324); tvhek('20, hækken ved gården', 189.2, -7.4, -24.0, 1.7, 1.0, HK1, 326); busk('20, laurbær', vp(171.3, -10.6), 2.1, 1.8, HK3, 16632); gran(N + '20, det store grantræ', vp(187.0, -10.0), 10.5, 4.6, (.045, .075, .040), 16633); naal(N + '26, tuja', vp(201.3, -8.4), 4.2, 2.3, (.045, .075, .035), 16634, .7); busk('26, lille busk', vp(203.3, -7.7), 1.5, 1.0, HK1, 16635); skab('26, grønt elskab', (204.2, -6.3, .5, .9)); hek('26, hæk', 205.0, 210.2, -12.2, 1.4, 1.0, HK1, 328)
h = ny(N + '5-15, gelænder ved nordgavlen'); railing(h, vp(185.6, 9.5), vp(185.6, 19.0), 0, .95, (.06, .13, .10), 1.6); h.parts = [LineString([vp(185.6, 9.5), vp(185.6, 19.0)]).buffer(.05)]; slut(h); hek('Engboulevarden 1, hækken mod Nybrogade', 189.0, 211.5, 9.0, 1.15, 1.0, HK1, 330); [busk('Engboulevarden 1, krat %d' % i, vp(188.6 + 2.5 * i, 11.2 + (i % 2)), 3.0, 3.6 - .25 * i, (HK2, HK1, HK3)[i % 3], 16636 + i) for i in range(7)]

# ---- lamps, trees, cars, areas
[lampe(60 + i, s, -6.15) for i, s in enumerate((24.4, 53.6, 83.9, 112.4, 151.4, 176.6, 210.9))]
GAMLE = (2321036221, 2321036253, 2321036278, 2321036301, 2321036312, 2321036347, 2321036426, 2321036473); RB_ = (96.2, 111.3, 126.5, 141.6, 157.3, 172.4, 199.1, 221.8); TREES = {i: 0 for i in GAMLE}
NYTRAE = [(*vp(s, 4.95), .5) for s in RB_] + [(*vp(s, o), k) for s, o, k in ((48.2, -9.4, 1.15), (68.3, -9.2, 1.0), (53.0, -9.6, .62), (137.0, -7.9, .42), (143.7, -7.6, .55), (178.6, -9.3, .75), (173.9, -8.9, .55), (118.0, -45, .9))]
ART = [(*vp(s, 4.95), 0, 2) for s in RB_] + [(*vp(48.2, -9.4), 2, 0), (*vp(68.3, -9.2), 2, 0), (*vp(53.0, -9.6), 0, 0), (*vp(143.7, -7.6), 0, 1), (*vp(173.9, -8.9), 0, 2), (*vp(178.6, -9.3), 0, 0)]
CARS = [_bil(420 + i, s, o, 0, 1) for i, (s, o) in enumerate(((47.5, -4.5), (62.0, -4.5), (79.5, -4.5), (102.5, -4.5), (117.5, -4.5), (183.5, -4.5), (207.0, -4.5)))] + [_bil(427, 135.8, -11.0, 1, 0), _bil(428, 105.0, -36.0, 0, 1)]
EGNE = Polygon([vp(s, 8) for s in range(8, 240, 8)] + [vp(s, -40) for s in range(236, 4, -8)]).buffer(0); STRIBER = [(8, baand(a, b_, -4.95), 2.9) for a, b_ in ((42.8, 69.9), (73.2, 107.0), (111.2, 120.6), (128.8, 159.4), (168.0, 211.0)) if NORD or b_ < 112]; SKILTE = []; KLASSE = {}
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (492843353, 615806492, 615805871, 615806608, 615804353, 615805052, 615804559, 615806740, 615807283, 615804785, 615805809); CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
LAWNS = [flade(a, b_, -6.5, -36) for a, b_ in ((42.6, 115), (134.2, 161), (167.8, 189.5), (210.5, 246))] + [flade(43, 62, 3, 9), flade(184, 213, 9, 22)]
PAVED = [(flade(8, 42.5, -4.8, -7.1), (96, 96, 100)), (flade(42.5, 211, -4.8, -6.6), GRUS), (flade(211, 238, -4.8, -6.8), GRUS), (flade(74, 184.5, 4.6, 9.4), FLI), (flade(184.4, 238, 4.6, 8.5), FLI), (flade(8, 38, 4.6, 9.2), ASF), (flade(51.9, 55.4, -5, -13.5), FLI), (flade(70.3, 73.0, -5, -18), ASF), (flade(107.2, 111.0, -5, -30), FLI), (flade(120.7, 128.6, -4, -40), ASF), (flade(134.3, 137.3, -5, -15), FLI), (flade(159.6, 167.8, -4, -40), ASF), (flade(189.6, 211.0, -5, -32), GRUS)]
if not NORD:
    _n = Polygon([vp(s, -4.9) for s in range(114, 249, 6)] + [vp(s, -48) for s in range(248, 112, -6)]).buffer(0); _in = lambda p: _n.contains(Point(p[0], p[1]))
    HOUSES = [h for h in HOUSES if not (h.parts and _n.contains(h.parts[0].centroid))]; OSM = tuple(i for i in OSM if not _n.contains(Polygon(G._way(i)).centroid)); CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
    NYTRAE = [t for t in NYTRAE if not _in(t)]; ART = [t for t in ART if not _in(t)]; CARS = [c for c in CARS if not _in(c)]; PAVED = [(p.difference(_n), c) for p, c in PAVED if p.difference(_n).area > 1]; LAWNS = [p.difference(_n) for p in LAWNS if p.difference(_n).area > 1]
ryk_ind(HOUSES, -5.9, -4.9, ((44, 236),), -1)
