# Stengade north of the silo, house by house: no. 12 and 14, the tall house at the corner of Gammel Toldbod, the gate to Kajen, the car park and the flats on the corner of Slotsporten.
# Seen on Street View September 2025 and from the air. Guessed: backs, courtyards, the north side of the brick shed.
# vp(s, o): metres from Sundbystrade northwards, o > 0 = WEST (the harbour), o < 0 = EAST.
import nybro, nbouley4, nbouley3, nbouley2, nbouley, sys, types
globals().update({k: v for k, v in vars(nbouley3).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(114); N = 'Stengade '
JJ = sys.modules['jesjessen']; TV1 = sys.modules['tvaer']; NO = sys.modules['noerre']; E3 = sys.modules['engboul3']; TE = sys.modules['tesdorpf']; OB4 = sys.modules['oesterbrogade4']
V = [(-219.8, 205.6), (-227.3, 312.6), (-228.0, 323.3), (-230.8, 353.2), (-232.4, 370.0), (-232.7, 373.3), (-233.0, 380)]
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
BUND[0] = (.42, .41, .38); HK3, LYSG = (.062, .092, .026), (.072, .098, .030); BRF, HVID, GRP, CRG, BAR = (.050, .036, .028), (.74, .735, .70), (.44, .425, .39), B(.50, .43, .32), (.15, .045, .030); RBL = B(.330, .135, .070)
def rum(h, q, x0, x1, d0, d1, z, c, foot=True): Y = mur(h, q, x0, x1, d0, d1, 0, z, c); h.parts.append(Polygon([q(x0, d0), q(x1, d0), q(x1, d1), q(x0, d1)])); return Y
TO = sys.modules['toldbod']; _om(TO, 'rude w33 frem'); HVID, KV33, TMB, SORT, GR33 = TO.HVID, TO.KV33, TO.TMB, TO.SORT, TO.GR33; FB = (.050, .085, .165); CG12 = (.60, .575, .50); LYST = (.52, .52, .50)
# ---- no. 12: low rendered building with a flat roof, round a yard
h, F = rhx('12', [(-220.4, 310.8), (-219.2, 295.1), (-193.6, 302.5), (-192.5, 303.4), (-194.4, 309.9), (-202.3, 307.6), (-202.8, 309.2), (-208.8, 307.5), (-208.3, 305.9), (-213.1, 304.5), (-215.1, 311.2)], 0, 3.2, CG12); f, sy = F[0], F[1]; h.lid([(-220.4, 310.8), (-219.2, 295.1), (-213.1, 296.9), (-213.1, 304.5), (-215.1, 311.2)], 3.21, LYST, True); h.lid([(-213.1, 296.9), (-193.6, 302.5), (-192.5, 303.4), (-194.4, 309.9), (-213.1, 304.5)], 3.21, LYST, True); h.lid([(-208.3, 305.9), (-202.3, 307.6), (-202.8, 309.2), (-208.8, 307.5)], 3.21, LYST, True)
for y in F: y.rect(0, y.L, 0, .22, SORT, .02); y.box(-.03, y.L + .03, 3.1, 3.24, (.30, .30, .29), .05, -.05)
X = lambda s: 105.2 - s; [rude(f, X(s), 1.0, 2.2, 1.0, 2, 1, HVID, CG12) for s in (91.05, 92.6, 97.6, 99.2, 102.4)]; doer(f, X(95.05), .1, 2.2, 1.45, HVID, .05, True); f.rect(X(101.2), X(100.2), .5, 1.6, (.13, .12, .11), .04); f.rect(X(101.1), X(100.3), .6, 1.5, (.24, .22, .18), .045); f.label(X(104.5), 1.8, .75, .2, .05, 'STENGADE 12', '#1c1d1f', '#e6e4dc')
[rude(sy, x, 1.0, 2.2, 1.1, 2, 1, HVID, CG12) for x in (3, 7, 11, 15, 19)]; doer(sy, 23, .1, 2.2, .95, HVID, .05); [y.window(y.L / 2, 1.0, 2.1, 1.1, 2, 1, HVID, .07, .05) for y in F[3:] if y.L > 2.5]; slut(h)
# ---- no. 14: low wing, annex with a glazed veranda, garden on the corner
NW = (-221.92, 330.25); h, F = rhx('14', [NW, (-220.6, 315.6), (-210.8, 316.5), (-212.1, 330.7)], 0, 3.1, GR33); f, sy, e_, n_ = F; h.lid([NW, (-220.6, 315.6), (-210.8, 316.5), (-212.1, 330.7)], 3.11, (.62, .62, .60), True); [y.box(-.03, y.L + .03, 3.0, 3.14, (.40, .395, .37), .05, -.05) for y in F]; f.rect(0, f.L, 0, .12, SORT, .02); X = lambda s: 125.1 - s
[w33(f, X(s), .95, 2.15, w) for s, w in ((113.4, 1.6), (117.85, 1.4), (122.05, 1.5))]; sy.rect(0, sy.L, 0, 3.0, (.05, .10, .065), .03); [sy.rect(.2 * i, .2 * i + .02, 0, 3.0, (.03, .06, .04), .035) for i in range(1, int(sy.L / .2))]; sy.window(3.0, 1.5, 2.2, .7, 1, 1, HVID, .07, .05); [e_.window(x, 1, 2.1, 1.1, 2, 1, HVID, .07, .05) for x in (3, 7, 11)]; slut(h)
R = [(-222.36, 335.1), NW, (-212.1, 331.0), (-213.6, 336.9), (-214.6, 337.5)]; h, F = rhx('14, tilbygningen', R, 0, 3.5, GR33); f, sy, e_ = F[:3]; GT = (.35, .32, .26)
for y in (f, sy, e_): y.rect(0, y.L, 3.5, 5.5, KV33); n_ = max(1, round(y.L / .9)); [y.window(y.L * (i + .5) / n_, 3.95, 5.2, y.L / n_ - .12, 1, 1, HVID, .07, .05) for i in range(n_)]; y.box(0, y.L, 3.45, 3.6, GT, .06, 0)
w33(f, 129.8 - 126.6, 1.1, 1.9, 1.3); w33(f, 129.8 - 128.7, 1.1, 1.9, .65, 1); [sy.window(x, 1, 2.1, 1.2, 2, 1, HVID, .07, .05) for x in (2.5, 6)]; h.slope([(-222.25, 330.0, 5.45), (-211.8, 330.8, 5.45), (-214.2, 337.8, 6.6), (-222.5, 335.9, 6.6)], FELT); f.poly([(0, 5.5), (f.L, 5.5), (0, 6.5)], KV33); slut(h)
plk('14, låge', [(137.3, -7.2), (138.3, -7.2)], 1.3, (.55, .54, .51)); hek('14, hækken', 138.5, 155.5, -7.2, 1.6, 1.1, HK1, 334); [busk('14, busk %d' % i, vp(s, o), w, z, c, 17200 + i) for i, (s, o, w, z, c) in enumerate(((142.0, -9.6, 3.2, 3.2, HK3), (145.6, -9.4, 3.4, 3.8, (.085, .050, .026)), (149.0, -9.5, 3.2, 3.4, (.095, .075, .026)), (152.4, -9.2, 3.0, 2.9, HK1), (155.6, -9.0, 2.6, 2.3, HK3)))]
hydrant('12, den røde brandhane', 89.3, -7.7); h = ny(N + 'porten til gården'); [railing(h, a, b_, .1, 1.7, (.40, .42, .43), .15) for a, b_ in ((vp(84.9, -19.5), vp(87.0, -19.8)),)]; h.parts = [LineString([vp(84.9, -19.5), vp(87.0, -19.8)]).buffer(.05)]; slut(h)

# ---- west side: round-ended brick shed, the blue fence carried on, gate 12 and the timber gateway to Kajen
R = [(-242.1, 293.0), (-241.1, 292.5), (-240.0, 292.7), (-239.0, 294.2), (-240.3, 309.4), (-241.8, 309.9), (-248.2, 306.0), (-248.6, 304.2)]; h, F = rhx('det runde murstensskur', R, 0, 2.8, RBR); h.lid(R, 2.81, FELT, True); [y.box(-.06, y.L + .06, 2.66, 2.86, (.30, .30, .29), .12, 0) for y in F]; f = F[3]
[(y.rect(0, y.L, .7, 2.2, KV33, .02), y.window(y.L / 2, .8, 2.1, y.L - .2, max(1, round(y.L / .6)), 1, HVID, .07, .05)) for y in F[1:3]]; [f.window(x, 1.4, 2.1, 1.1, 4, 1, (.45, .45, .44), .05, .05) for x in (5.0, 7.7, 10.2)]; doer(F[6], .9, .05, 2.1, .9, (.05, .14, .085), .05) if F[6].L > 1.5 else None; doer(F[5], 3.5, .05, 2.1, 1.5, (.05, .14, .085), .05); doer(F[7], 6.0, .05, 2.1, 1.5, (.05, .14, .085), .05)
skorst(h, f, 4.9, 2.0, 2.8, 4.4, RBR, 1.1); [O4.ror(h, f.p(11.3 + .9 * i, 0, -2.0)[:2], .2, 2.8, 3.7, (.45, .46, .47), 10) for i in range(2)]; slut(h)
def hegn_(n, a, b_, z=1.72, fag=2.4):
    m = max(1, round((b_ - a) / fag)); P = [vp(a + (b_ - a) * i / m, 5.6) for i in range(m + 1)]; h = ny(N + n); [railing(h, u, v, .12, z, FB, .16) for u, v in zip(P, P[1:])]; [h.block([(p[0] - .055, p[1] - .055), (p[0] + .055, p[1] - .055), (p[0] + .055, p[1] + .055), (p[0] - .055, p[1] + .055)], 0, z + .14, FB) for p in P]; h.parts = [LineString(P).buffer(.1)]; slut(h)
hegn_('havnehegnet', 78.7, 103.0); hegn_('havnehegnet, nord', 103.0, 127.4); hegn_('port 12', 127.5, 128.8, 1.6, 1.3)
TTR = (.20, .145, .095); h = ny(N + 'porten til Kajen'); g = h.face(vp(128.85, 5.55), vp(129.65, 5.55)); g.label(.4, 1.35, .7, .3, .06, 'Gate 12', '#e9e9e4', '#1c2f66')
for a, b_, o0, o1 in ((129.2, 130.2, 5.35, 6.6), (133.45, 134.6, 5.7, 7.0)):
    [kl(h, s, s + .14, o, o + .14, 0, 3.6, TTR) for s in (a, b_ - .14) for o in (o0, o1 - .14)]; [kl(h, a + .03, b_ - .03, o, o + .04, .35 + .36 * i, .57 + .36 * i, ((.25, .185, .125), (.17, .125, .085))[i % 2]) for o in (o0 + .02, o1 - .06) for i in range(9)]; [kl(h, s, s + .04, o0 + .05, o1 - .05, .35 + .36 * i, .57 + .36 * i, (.19, .14, .095)) for s in (a + .02, b_ - .06) for i in range(9)]
    h.parts.append(Polygon([vp(a, o0), vp(b_, o0), vp(b_, o1), vp(a, o1)]).buffer(-.35))
kl(h, 129.0, 134.8, 5.55, 5.75, 3.0, 3.6, (.24, .18, .12)); kl(h, 129.0, 134.8, 6.45, 6.6, 3.0, 3.6, (.20, .15, .10)); A, Z = vp(129.0, 5.55), vp(134.8, 5.55); g = h.face(A, Z); g.label(2.9, 3.3, 2.0, .5, .06, 'KAJEN', '#3a2a1c', '#4f8fe0'); BLB = (.03, .12, .42)
for x0, x1 in ((.15, 1.7), (4.1, 5.65)): [g.poly([(x0 + (x1 - x0) * i / 12, 3.12 + .17 * j + .035 * math.sin(i * 1.05)) for i in range(13)] + [(x0 + (x1 - x0) * i / 12, 3.2 + .17 * j + .035 * math.sin(i * 1.05)) for i in range(12, -1, -1)], BLB, .05) for j in range(2)]
g = h.face(vp(133.45, 5.68), vp(134.6, 5.68)); g.rect(.14, 1.0, .9, 2.5, (.02, .04, .13), .03); g.label(.57, 2.1, .7, .2, .04, 'KAJEN', '#06102a', '#dfe6f2'); slut(h)
h = ny(N + 'plankeværk ved parkeringspladsen'); A, Z = (-244.4, 376.5), (-260.0, 366.6)
for y in (h.face(A, Z), h.face(Z, A)): y.rect(0, y.L, .05, 1.95, (.20, .15, .10), 0); [y.box(.02 + .16 * i, .15 + .16 * i, .05, 2.0, (.50, .40, .26), .035, 0) for i in range(int(y.L / .16))]
h.parts = [LineString([A, Z]).buffer(.07)]; slut(h)
h = ny(N + 'affaldsspande ved plankeværket'); d_ = ((Z[0] - A[0]) / math.dist(A, Z), (Z[1] - A[1]) / math.dist(A, Z)); nn_ = (-d_[1], d_[0]); nn_ = nn_ if nn_[1] < 0 else (d_[1], -d_[0]); PB = lambda a, o: (A[0] + d_[0] * a + nn_[0] * o, A[1] + d_[1] * a + nn_[1] * o)
[(h.block(ccw([PB(a, .25), PB(a + .6, .25), PB(a + .6, .95), PB(a, .95)]), .05, 1.0, (.030, .031, .033)), h.block(ccw([PB(a - .02, .2), PB(a + .62, .2), PB(a + .62, 1.0), PB(a - .02, 1.0)]), 1.0, 1.08, c)) for a, c in [(2.0 + .75 * i, ((.03, .03, .032), (.05, .16, .07), (.03, .06, .20))[i % 3]) for i in range(8)]]; h.parts = [Polygon([PB(2, .2), PB(8, .2), PB(8, 1), PB(2, 1)])]; slut(h)
for i, C in enumerate(([(-246.0, 347.3), (-241.2, 346.9), (-238.2, 350.0), (-238.6, 362.0), (-240.5, 364.8), (-243.6, 361.0)], [(-239.3, 374.2), (-245.2, 371.7), (-247.6, 376.0), (-243.5, 378.2)])):
    C = C if Polygon(C).exterior.is_ccw else C[::-1]; h = ny(N + 'plantebed %d' % i); h.block(C, 0, .13, (.50, .495, .47), (.50, .495, .47)); I_ = list(Polygon(C).buffer(-.18).exterior.coords)[:-1]; h.lid(I_ if Polygon(I_).exterior.is_ccw else I_[::-1], .15, (.055, .060, .030), True); h.parts = [Polygon(C)]; slut(h); rg = random.Random(70 + i); b_ = Polygon(C).bounds; k = 0
    while k < (16, 8)[i]:
        p = (rg.uniform(b_[0], b_[2]), rg.uniform(b_[1], b_[3]))
        if Polygon(C).buffer(-.7).contains(Point(p)): busk('bed %d-%d' % (i, k), p, rg.uniform(.9, 1.5), rg.uniform(.5, .95), rg.choice((HK1, HK3, LYSG, (.16, .13, .06))), 17220 + 20 * i + k); k += 1
h = ny(N + 'P-skiltet'); p = (-237.3, 353.5); O4.ror(h, p, .04, 0, 2.9, (.50, .51, .52), 8)
for y in (h.face((p[0] - .3, p[1] - .06), (p[0] + .3, p[1] - .06)), h.face((p[0] + .3, p[1] + .06), (p[0] - .3, p[1] + .06))): y.rect(0, .6, 2.2, 2.85, (.02, .12, .50), 0); y.label(.3, 2.52, .42, .5, .008, 'P', '#10389c', '#f4f4f4')
h.parts = [Point(p).buffer(.05)]; slut(h)

# ---- the yellow flats on the corner of Slotsporten and Sjaellandsgade: three storeys over a cellar, rounded corner, bays with loggias
E16, ZS, EAV, BET, TG16 = 10.6, (2.1, 4.95, 7.8), (.60, .60, .58), (.33, .34, .35), (.11, .11, .115); GULV, BG = (.72, .655, .47), (.72, .585, .36)
R = [(-224.8, 383.4), (-188.2, 381.5), (-187.8, 391.5), (-217.5, 393.1), (-222.4, 407.2), (-232.9, 407.4), (-230.6, 399.1), (-227.6, 389.0), (-226.9, 386.0)]; h, F = rhx('Sjællandsgade, hjørnet af Slotsporten', R, 0, E16, GULV); f, e_, b1, b2, n_, w1, w2, c1, c2 = F
for y in F: y.rect(0, y.L, 0, .6, BET, .02)
OV = list(Polygon(R).buffer(.55, join_style=2).exterior.coords)[:-1]; OV = OV if Polygon(OV).exterior.is_ccw else OV[::-1]; h.lid(OV, E16 + .2, TG16, True); [h.face(a, b_).rect(0, math.dist(a, b_), E16, E16 + .2, EAV, 0) for a, b_ in zip(OV, OV[1:] + OV[:1])]; h.lid(OV[::-1], E16, EAV, True)
def vin(y, x, w=1.35, nx=2): [y.window(x, z, z + 1.35, w, nx, 1, HVID, .08, .05) for z in ZS]; y.window(x, .65, 1.25, min(w, 1.1), 2, 1, HVID, .06, .05)
xf = lambda x: (x + 224.8) * f.L / 36.6
for a, b_ in ((-220.4, -214.9), (-206.8, -201.3), (-193.4, -188.0)): frem(f, xf(a), xf(b_), 'a', 1.2)
[vin(f, xf(x), w) for x, w in ((-223.0, 1.2), (-211.4, 1.2), (-208.3, 1.0), (-198.0, 1.2), (-195.0, 1.0))]; [(doer(f, xf(x), .9, 3.0, 1.1, HVID, .05, True), f.window(xf(x), 4.0, 5.3, .95, 2, 1, HVID, .07, .05), f.window(xf(x), 6.9, 8.2, .95, 2, 1, HVID, .07, .05), f.box(xf(x) - .8, xf(x) + .8, 0, .9, STENC, 1.1, 0)) for x in (-213.6, -200.0)]
[vin(c, c.L / 2, min(1.3, c.L - .5)) for c in (c1, c2, ) if c.L > 1.4]; vin(w2, 1.6); vin(w2, 8.9); frem(w2, 3.2, 7.6, 'a', 1.1); vin(w1, 1.5); vin(w1, 6.6); vin(w1, 4.2); [vin(b1, x) for x in range(3, 28, 4)]; [vin(b2, x) for x in (3, 7, 11)]; [vin(e_, x) for x in (2.5, 7)]; [vin(n_, x) for x in (2.5, 7.5)]
slut(h)
h = ny(N + 'Slotsporten, trappegelænder'); [railing(h, f.p(xf(x) + s_, 0, .1)[:2], f.p(xf(x) + s_, 0, 1.1)[:2], .9, 1.8, (.40, .42, .43), .15) for x in (-213.6, -200.0) for s_ in (-.8, .8)]; h.parts = [Point(f.p(xf(-213.6), 0, .5)[:2]).buffer(.4)]; slut(h)
C = [(-221.0, 381.0), (-226.6, 381.4), (-229.0, 385.2), (-231.6, 394.0)]
[hk('hjørnet, hæk %d' % i, a, b_, .9, 1.15, HK1, 336 + 2 * i) for i, (a, b_) in enumerate(zip(C, C[1:]))]

# ---- Sundbystrade, south side: grass island with two maples and Lidl's sign, brown board fence grown over with ivy in front of the back yards of Vestergade
OE = [(-174.8, 205.2), (-171.6, 203.3), (-171.0, 199.5), (-173.5, 197.0), (-180.0, 195.2), (-203.0, 193.6), (-207.0, 196.0), (-207.0, 202.2)]; OE = OE if Polygon(OE).exterior.is_ccw else OE[::-1]; h = ny('Sundbystræde, græsøen'); KS = (.40, .395, .38)
for a, b_ in zip(OE, OE[1:] + OE[:1]): y = h.face(a, b_); y.box(-.02, y.L + .02, 0, .1, KS, .0, -.14); y2 = h.face(b_, a); y2.rect(0, y2.L, 0, .1, KS, -.14)
h.parts = [Point(-189, 199).buffer(.1)]; slut(h)
h = ny('Sundbystræde, Lidls skilt'); A, Z = (-175.25, 204.5), (-175.15, 203.4)
for y in (h.face(A, Z), h.face(Z, A)): y.rect(0, y.L, .7, 1.5, (.10, .11, .12), .03); y.label(.36, 1.27, .34, .3, .05, 'Lidl', '#1040a0', '#f6d21c'); y.label(.55, .9, .8, .26, .05, 'P  20 m', '#1c1e20', '#e8e8e4')
[O4.ror(h, p, .035, 0, 1.52, (.45, .46, .47), 8) for p in (A, Z)]; h.parts = [LineString([A, Z]).buffer(.05)]; slut(h)
for n_, C in (('a', [(-131.6, 189.0), (-145.0, 188.4), (-158.0, 187.7)]), ('b', [(-160.6, 181.0), (-161.6, 171.0), (-162.4, 161.5)])):
    h = ny('Sundbystræde, brunt plankeværk ' + n_); BRP = (.075, .052, .042)
    for a, b_ in zip(C, C[1:]):
        for y in (h.face(a, b_), h.face(b_, a)): y.rect(0, y.L, .04, 2.15, tuple(.5 * v for v in BRP), 0); [y.box(.01 + .16 * i, .135 + .16 * i, .05, 2.2, BRP, .035, 0) for i in range(int(y.L / .16))]
    h.parts = [LineString(C).buffer(.06)]; slut(h)
[busk('Sundbystræde, vedbend %d' % i, p, w, z, c, 17260 + i) for i, (p, w, z, c) in enumerate((((-134.5, 187.6), 3.4, 2.5, HK3), ((-139.0, 187.3), 3.0, 2.4, HK1), ((-143.5, 187.1), 3.2, 2.9, HK3), ((-147.6, 186.9), 3.0, 3.4, HK1), ((-154.5, 186.5), 2.6, 3.1, LYSG)))]

# ---- lamps, trees, cars, areas
h = ny(N + 'gadelamper'); LA = (.40, .42, .43)
for s in (84.0, 113.0, 138.0, 163.0):
    p, d = vp(s, -3.95), mod(vp(s, -3.95), vp(s, 0)); K = lambda u, w: (p[0] + d[0] * u - d[1] * w, p[1] + d[1] * u + d[0] * w); O4.ror(h, p, .07, 0, 7.6, LA, 8); [h.block(ccw([K(u, -.05), K(u + .24, -.05), K(u + .24, .05), K(u, .05)]), 7.5 + z, 7.6 + z, LA) for u, z in ((0, .1), (.2, .2), (.4, .26), (.6, .28))]; h.block(ccw([K(.7, -.16), K(1.45, -.16), K(1.45, .16), K(.7, .16)]), 7.68, 7.86, (.56, .57, .56)); h.parts.append(Point(p).buffer(.1))
slut(h)
TREES = {2321035712: 0}; NYTRAE = [(-243.0, 384.0, 1.05), (-178.2, 201.7, .85), (-192.5, 199.1, .68)]; ART = [(-221.5, 354.7, 0, 0), (-243.0, 384.0, 2, 0), (-178.2, 201.7, 0, 0), (-192.5, 199.1, 0, 0)] + [(x, y, 0, 0) for x, y in ((-217.5, 379.9), (-203.7, 379.2), (-190.6, 378.9), (-178.6, 378.3), (-165.7, 377.7), (-155.0, 376.7))]; CARS = []; SKILTE = []; KLASSE = {}; STRIBER = [(5, baand(-2, 168, 3.9), 1.75), (1, baand(-2, 130, 3.12), .2), (2, baand(130, 160, 3.12), .2), (1, baand(160, 168, 3.12), .2), (1, baand(-2, 130, 4.62), .2), (1, baand(160, 168, 4.62), .2)]; EGNE = Polygon([vp(s, 5) for s in (82, 130, 170)] + [vp(s, -9) for s in (170, 130, 82)]).buffer(0)
OSM = (615805762, 301195291, 615804614); CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]; LAWNS = [Polygon(OE), Polygon([(-231.0, 395.5), (-228.5, 385.0), (-225.5, 382.0), (-224.0, 383.0), (-229.5, 399.0)])]
PAVED = [(Polygon([(-171, 207), (-160, 208.5), (-138, 200), (-138, 189.5), (-158, 188.5), (-170, 189), (-170.5, 199)]), (122, 108, 96)), (flade(84.5, 156, -3.4, -7.3), FLI), (flade(84.5, 89.7, -7.2, -22), (118, 92, 78)), (flade(105.2, 110.4, -7.2, -22), (112, 110, 106)), (Polygon([(-213.1, 304.5), (-202, 308), (-194, 310), (-184, 312), (-207, 334), (-211, 316), (-215, 311)]), (112, 110, 106))]
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
ryk_ind([h for h in HOUSES if 'lamper' not in h.name], -7.0, -4.6, ((84, 156),), -1)
