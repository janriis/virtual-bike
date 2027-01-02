# Niels Hemmingsens Vej from Poul Martin Møllersvej to the roundabout, house by house: no. 6 (Fælleshuset) and its yard, no. 4 with the car parks and the red villa on the south side; the grass bank with the beech hedge, no. 3, the shed, hedge and cabinets at no. 1 on the north side.
# Seen on Street View September 2025 along the whole street. Guessed: backs, courtyards and far wings of nos. 4 and 6, lower floor of no. 3 (behind the hedge), south and east sides of the red villa.
# vp(s, o) = metres west from the junction along a straight line, o > 0 = NORTH. The centre line was moved .75 m north in by_osm.json. Kerbs at o 4.5 and -3.0 (really 4.2 and -2.7).
import nielsen, sys
globals().update({k: v for k, v in vars(nielsen).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); k0 = len(S3); random.seed(152); N = 'Niels Hemmingsens Vej '
V = [(542.3, 624.6), (379.0, 720.7)]; L_ = math.dist(*V); U_ = ((V[1][0] - V[0][0]) / L_, (V[1][1] - V[0][1]) / L_); VS = []; S_ = [0, L_]
def vp(s, o): return (V[0][0] + U_[0] * s + U_[1] * o, V[0][1] + U_[1] * s - U_[0] * o)
pt = vp
def led(s0, s1): return [s0, s1]
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kv kl _P M skab'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx busk plader silh grædepil'); _om(sys.modules['tvaer'], 'hm'); _om(E3, 'ccw staak sten'); _om(sys.modules['tesdorpf'], 'liste brev'); _om(nbouley, 'sok trin'); _om(moelle, 'plan_')
_om(thorsen, 'vg kae bag side bue_ tag fri'); _om(thorsen2, 'frontgavl tand ind hh hv_ kant_ pil_ kasse hegn flade sten_klods'); _om(ingemann, 'S E'); _om(nbouley3, 'ryk_ind')
_om(hpjens, 'lam R_ flad side_ gran vskilt skur'); _om(nielsen, 'slutp rk skabt')
TH = math.atan2(U_[0], U_[1])
def bil(k, s, o, a=0): return (*vp(s, o), TH + math.pi * a, 8611 + 977 * k)
GULF = B(.47, .375, .240); FAS = (.155, .030, .030); MET = (.085, .084, .088); MET2 = (.33, .33, .33); BLAA = (.015, .10, .42); GRPA = (.30, .31, .325); STAAL = (.120, .150, .132)
BGE = (.072, .060, .027); GRAN_ = (.058, .084, .036); TAKS = (.030, .046, .020)
def kant2(F, z, bands=()): [(y.box(-.1, y.L + .1, z - .18, z + .08, HVK, .12, -.15), y.box(0, y.L, z - .5, z - .18, FAS, .06, 0)) for y in F]
def hjul(y, x, z, r, c=HVT, o=.06):                                                                        # wheelchair symbol out of a few strokes
    Q_ = lambda a, b, w: (lambda d, L: y.poly([(a[0] - d[1] * w / L, a[1] + d[0] * w / L), (a[0] + d[1] * w / L, a[1] - d[0] * w / L), (b[0] + d[1] * w / L, b[1] - d[0] * w / L), (b[0] - d[1] * w / L, b[1] + d[0] * w / L)], c, o))((b[0] - a[0], b[1] - a[1]), math.dist(a, b))
    P = [(x + r * .55 * math.cos(v), z - r * .3 + r * .55 * math.sin(v)) for v in [math.pi * (.62 + 1.25 * i / 8) for i in range(9)]]; [Q_(a, b, r * .07) for a, b in zip(P, P[1:])]
    for a, b in (((-.1, .62), (.0, .0)), ((.0, .0), (.42, .0)), ((.42, .0), (.62, -.55)), ((.0, .32), (.38, .32))): Q_((x + r * a[0], z + r * a[1]), (x + r * b[0], z + r * b[1]), r * .08)
    y.poly([(x - r * .12 + r * .14 * math.cos(math.pi * k / 5), z + r * .82 + r * .14 * math.sin(math.pi * k / 5)) for k in range(10)], c, o)

# ================= south side
# ---- no. 6, Fælleshuset: yellow brick atrium house with a flat roof, and the dark metal-clad corner
M6 = ((68.0, -47.2), (68.0, -41.3), (69.5, -41.3), (69.5, -28.9), (66.5, -28.9), (66.5, -23.2), (61.0, -23.2), (61.0, -17.4), (48.6, -17.3), (48.6, -19.1), (45.4, -19.1), (45.4, -26.5), (44.3, -26.5), (44.4, -44.1), (47.5, -44.1), (47.5, -48.3), (62.4, -48.4), (62.4, -47.1))
h, F = flad('6, Fælleshuset', M6, 0, 3.05, GULF, FELT, None); kant2(F, 3.05); GD = [vp(*p) for p in ((49.3, -29.2), (60.2, -29.2), (60.2, -38.2), (49.3, -38.2))]; plan_(h, ccw(GD), 3.12, (.30, .28, .24))
y = side_(F, (61.0, -17.4), (48.6, -17.3)); y.rect(0, .0 + .02, 0, 1, GULF, .0); R6 = lambda s: 61.0 - s if y.p(0, 0, 0)[0] < y.p(y.L, 0, 0)[0] else s - 48.6
[y.window(R6(s), .9, 2.45, 1.05, 2, 1, HVID, .06, .03) for s in (51.8, 55.0)]; y.window(R6(58.4), 1.55, 2.45, 2.2, 3, 1, HVID, .06, .03); [y.rect(R6(s) - .16, R6(s) + .16, 2.02, 2.2, HVK, .1) for s in (53.5,)]
y = side_(F, (48.6, -19.1), (45.4, -19.1)); y.rect(.5, 2.6, 0, 2.4, HVID, .03); [y.rect(.6 + i, 1.5 + i, .1, 2.3, GLS, .05) for i in range(2)]
y = side_(F, (69.5, -28.9), (66.5, -28.9)); y.box(1.2, 1.5, 1.75, 2.05, HVK, .18, 0)
for a, c, st in (((69.5, -28.9), (69.5, -41.3), 1.9), ((44.4, -26.5), (44.4, -44.1), 2.4), ((47.5, -48.3), (62.4, -48.4), 2.4), ((45.4, -19.1), (45.4, -26.5), 2.4)):
    y = side_(F, a, c); m = int((y.L - .8) / st); [y.window(.4 + (y.L - .8) * (i + .5) / m, .7, 2.45, st - .35, 2, 1, HVID, .06, .03) for i in range(m)]
slut(h)
h, F = flad('6, den mørke tilbygning', ((69.5, -18.4), (69.5, -23.2), (61.0, -23.2), (61.0, -18.4)), 0, 3.3, MET, (.10, .10, .105), (.36, .36, .36))
for y in F: [y.rect(x - .012, x + .012, .05, 3.1, (.045, .045, .048), .01) for x in [1.2 * i for i in range(1, int(y.L / 1.2) + 1)]]
y = side_(F, (69.5, -18.4), (69.5, -23.2)); y.rect(0, y.L, 0, 3.08, MET2, .012); [y.rect(y.L * i / 4 - .01, y.L * i / 4 + .01, 0, 3.08, (.22, .22, .22), .02) for i in (1, 2, 3)]; y.rect(1.5, 4.0, .62, 2.25, HVID, .03); y.rect(1.6, 3.9, .72, 2.15, GLS, .05)
y = side_(F, (69.5, -18.4), (61.0, -18.4)); y.rect(y.L - 2.7 if y.p(0, 0, 0)[0] < y.p(y.L, 0, 0)[0] else 1.7, y.L - 1.7 if y.p(0, 0, 0)[0] < y.p(y.L, 0, 0)[0] else 2.7, .1, 2.2, GLS, .03); slut(h)
GD_ = [(38.9, -10.1), (47.7, -10.1), (47.7, -12.9), (38.9, -12.9), (38.9, -10.1)]; h = ny(N + '6, den lave gårdmur')
for a, c in zip(GD_, GD_[1:]): A, Z = vp(*a), vp(*c); O4.bar(h, A, Z, .24, 1.95, GULF, LIS); h.block(ccw(list(LineString([A, Z]).buffer(.16, cap_style=2).exterior.coords)[:4]), 1.95, 2.02, (.46, .45, .43), (.46, .45, .43))
slutp(h, *GD_, b=.12)
# the arched sign at the path, seen from both ends of the street
h = ny(N + '6, skiltet'); P = [vp(47.2, -5.95), vp(47.2, -7.25)]; [O4.ror(h, p, .04, 0, 1.25, HVT, 7) for p in P]
for y in (h.face(*P), h.face(*P[::-1])):
    m = y.L / 2; y.poly([(0, .35), (y.L, .35), (y.L, 1.15)] + [(m + m * math.cos(math.pi * i / 10), 1.15 + .5 * math.sin(math.pi * i / 10)) for i in range(1, 10)] + [(0, 1.15)], HVT, .05); y.label(m, 1.38, .3, .26, .07, '6', '#2f3a33', ''); y.label(m, 1.1, 1.05, .17, .07, 'FÆLLESHUSET', '#2f3a33', ''); y.rect(.12, y.L - .12, .9, .92, (.10, .25, .14), .065)
slutp(h, (47.2, -5.95), (47.2, -7.25), b=.05)
def spand(n, s, o, c=SRT): h, F = rhx(N + n, R_((s - .27, o - .27), (s + .27, o - .27), (s + .27, o + .27), (s - .27, o + .27)), 0, 1.15, c); plan_(h, [y.a for y in F], 1.16, c); [y.box(-.03, y.L + .03, 1.05, 1.18, c, .04, 0) for y in F]; slut(h)
spand('6, affaldsspanden', 50.1, -6.5); spand('affaldsspanden ved krydset', 9.9, -6.8)
busk('6, klippet busk', vp(39.9, -8.1), 2.0, 1.75, (.055, .080, .026), 18980); busk('6, klippet busk 2', vp(43.9, -7.6), 1.75, 1.95, (.046, .066, .026), 18981); busk('klippet busk ved hegnet', vp(30.2, -7.3), 1.05, 1.65, (.055, .080, .024), 18982); busk('klippet busk ved hegnet 2', vp(33.5, -9.0), 1.6, .8, (.065, .075, .028), 18983)
busk('krydset, bred busk', vp(11.2, -17.0), 3.0, 1.7, HG2, 18984); busk('krydset, klippet busk', vp(8.9, -12.8), 1.6, 1.6, HG2, 18985); busk('krydset, lav busk', vp(13.5, -8.6), 1.8, 1.5, HG2, 18986)
h = ny(N + 'trådhegnet ved boldbanen'); [rk(h, a, c, 1.0, (.13, .135, .125), 2.4, .05) for a, c in (((9.5, -11.0), (37.8, -10.6)), ((37.8, -10.6), (37.8, -18.0)))]; slutp(h, (9.5, -11.0), (37.8, -10.6), (37.8, -18.0), b=.05)
TK = (.046, .068, .030); busk('6, den store taks, kernen', vp(70.5, -9.2), 2.6, 4.4, tuple(.7 * v for v in TK), 18987); gran('6, den store taks', vp(70.5, -9.2), 6.2, 5.0, TK, 18988, .1, 20, .42, .05); gran('6, den store taks, indre', vp(70.6, -9.1), 5.6, 4.2, tuple(.85 * v for v in TK), 18989, .1, 16, .40, .10)
h = ny(N + '6, terrassens hegn'); rk(h, (71.6, -24.0), (71.6, -29.5), 1.1, (.10, .105, .10), 1.8, .05); rk(h, (71.6, -24.0), (69.7, -24.0), 1.1, (.10, .105, .10), 1.0, .05); slutp(h, (69.7, -24.0), (71.6, -24.0), (71.6, -29.5), b=.05); hh('6, hækken ved terrassen', 70.8, 73.2, -31.0, 1.5, 2.2, HG1, 492)
h = ny(N + '6, terrassens borde')
for s, o in ((68.4, -25.2), (68.6, -27.5)): h.block(R_((s - .4, o - .7), (s + .4, o - .7), (s + .4, o + .7), (s - .4, o + .7)), .7, .74, (.42, .40, .37), (.42, .40, .37)); O4.ror(h, vp(s, o), .05, 0, .7, ZN, 6); [h.block(R_((s + a - .2, o + b - .2), (s + a + .2, o + b - .2), (s + a + .2, o + b + .2), (s + a - .2, o + b + .2)), .05, .45, HVK, HVT) for a in (-.75, .75) for b in (-.35, .35)]
h.parts = [Point(vp(68.5, -26.3)).buffer(.4)]; slut(h)
# ---- the guest parking beside the drive
hh('gæsteparkeringens lave hæk', 81.0, 90.6, -7.4, 1.0, .85, (.085, .088, .028), 493)
h = ny(N + 'gæsteparkeringens skilt'); p = vp(79.9, -6.7); O4.ror(h, p, .035, 0, 1.85, ZN, 7); P = (vp(80.35, -6.7), vp(79.45, -6.7))
for y in (h.face(*P), h.face(*P[::-1])): m = y.L / 2; y.rect(m - .31, m + .31, 1.15, 1.8, HVT, .04); y.rect(m - .28, m + .28, 1.18, 1.77, BLAA, .05); y.label(m, 1.48, .34, .46, .06, 'P', '#ffffff', ''); y.rect(m - .42, m + .42, .74, 1.1, HVT, .04); y.rect(m - .40, m + .40, .76, 1.08, BLAA, .05); y.label(m, 1.0, .74, .12, .06, 'Guldborgsund Handicap', '#ffffff', ''); y.label(m, .85, .6, .12, .06, 'Gæsteparkering', '#ffffff', '')
h.parts = [Point(p).buffer(.06)]; slut(h)
for i, (s, o) in enumerate(((90.2, -3.05),)):                                                # the sign at the bays for the disabled
    h = ny(N + 'handicapskilt %d' % i); p = vp(s, o); O4.ror(h, p, .035, 0, 2.55, ZN, 7); P = (vp(s + .32, o), vp(s - .32, o))
    for y in (h.face(*P), h.face(*P[::-1])): y.rect(0, y.L, 2.0, 2.55, HVT, .04); y.rect(.03, y.L - .03, 2.03, 2.52, BLAA, .05); hjul(y, y.L / 2 - .03, 2.25, .2)
    h.parts = [Point(p).buffer(.05)]; slut(h)
[busk('krattet ved p-pladsen %d' % i, vp(s, o), w, z, c, 18990 + i) for i, (s, o, w, z, c) in enumerate(((91.0, -9.3, 2.6, 3.4, (.095, .055, .026)), (90.6, -12.0, 2.8, 5.2, (.115, .050, .026)), (91.6, -14.6, 2.4, 3.9, (.070, .080, .026)), (90.2, -16.6, 2.6, 4.2, HG2), (88.3, -14.4, 2.4, 2.6, HG1), (91.8, -8.3, 1.6, 1.7, (.065, .075, .025))))]
# ---- no. 4: the block towards the car park, two storeys at the back, with the brick wall 4A and the long wing
h, F = flad('4B', ((88.5, -19.7), (96.1, -19.7), (96.1, -41.9), (88.6, -41.9)), 0, 5.5, GULF, FELT, None); kant2(F, 5.5)
y = side_(F, (88.5, -19.7), (88.6, -41.9)); flp = math.dist(y.p(0, 0, 0)[:2], vp(88.5, -19.7)) < 1; X_ = lambda a: a if flp else y.L - a
y.rect(*sorted((X_(2.2), X_(22.0))), 3.3, 5.0, GRPA, .02); [y.window(X_(2.9 + 2.45 * i), 3.4, 4.9, 1.25, 2, 1, HVID, .06, .03) for i in range(8)]; [y.rect(X_(4.1 + 2.45 * i) - .03, X_(4.1 + 2.45 * i) + .03, 3.3, 5.0, HVK, .035) for i in range(8)]; [y.window(X_(a), .9, 2.3, 1.2, 2, 1, HVID, .06, .03) for a in (4.2, 13.5, 16.5, 19.5)]
y.box(*sorted((X_(6.0), X_(11.8))), .9, 3.0, (.125, .060, .035), 1.3, 1.22); [y.box(X_(a) - .06, X_(a) + .06, 0, 3.05, (.10, .05, .03), 1.3, 1.18) for a in (6.0, 8.9, 11.8)]
y = side_(F, (96.1, -19.7), (96.1, -41.9)); [y.window(1.6 + 2.5 * i, z, z + 1.5, 1.7, 2, 1, HVID, .06, .03) for i in range(8) for z in (.9, 3.4)]; slut(h)
mu('4B, den lave mur ved gæstepladserne', [(80.6, -24.6), (88.3, -24.6)], 1.15, GULF, HVT, .24)
h, F = flad('4A, muren mod p-pladsen', ((96.1, -21.0), (107.9, -21.0), (107.9, -23.6), (96.1, -23.6)), 0, 2.75, GULF, FELT, (.46, .45, .43)); y = side_(F, (96.1, -21.0), (107.9, -21.0)); w4 = y.p(0, 0, 0)[0] < y.p(y.L, 0, 0)[0]; X4 = lambda s: 107.9 - s if w4 else s - 96.1
y.rect(X4(107.2) - .17, X4(107.2) + .17, 1.95, 2.3, HVT, .03); y.label(X4(107.2), 2.13, .26, .2, .04, '4A', '#2b2b2b', '')
y.rect(X4(101.4) - .4, X4(101.4) + .4, 2.35, 3.05, (.04, .042, .045), .05); y.label(X4(101.4), 2.84, .62, .11, .06, 'Kun for PPC', '#f0f0f0', ''); y.label(X4(101.4), 2.69, .5, .11, .06, 'personale', '#f0f0f0', ''); y.label(X4(101.4), 2.47, .55, .14, .06, '↔', '#f0f0f0', ''); slut(h)
M4 = ((116.3, -56.7), (117.3, -56.7), (117.3, -39.5), (120.9, -39.5), (120.8, -21.8), (112.6, -21.8), (112.6, -39.0), (98.2, -39.1), (98.2, -47.6), (103.1, -47.7), (103.2, -82.5), (116.3, -82.5))
h, F = flad('4, længen', M4, 0, 3.7, GULF, FELT, None); kant2(F, 3.7); y = side_(F, (120.8, -21.8), (112.6, -21.8)); y.box(0, y.L, 3.2, 3.52, GULF, .07, 0); [y.poly([(x + .16 * math.cos(math.pi * k / 7), 2.35 + .16 * math.sin(math.pi * k / 7)) for k in range(14)], HVK, .12) for x in (2.3, 6.2)]
for a, c in (((120.9, -39.5), (120.8, -21.8)), ((117.3, -56.7), (117.3, -39.5)), ((112.6, -21.8), (112.6, -39.0)), ((112.6, -39.0), (98.2, -39.1)), ((116.3, -82.5), (116.3, -56.7)), ((103.1, -47.7), (103.2, -82.5))):
    y = side_(F, a, c); m = int((y.L - 1.2) / 2.2); [y.window(.6 + (y.L - 1.2) * (i + .5) / m, .9, 2.75, 1.85, 2, 1, HVID, .06, .03) for i in range(m)]
[O4.ror(h, vp(s, o), .22, 3.7, 4.2, (.42, .43, .44), 9) for s, o in ((115.0, -26.0), (118.0, -30.0), (110.0, -43.0), (113.0, -52.0))]; slut(h)
h, F = rhx(N + '4, mellembygningen', R_((96.1, -38.9), (98.2, -38.9), (98.2, -46.0), (96.1, -41.9)), 0, 3.0, GULF); plan_(h, [y.a for y in F], 3.02, FELT); [y.box(0, y.L, 2.85, 3.08, HVK, .08, -.1) for y in F]; slut(h)
h = ny(N + '4, det grå bræddehegn'); A, Z = vp(110.2, -20.4), vp(117.4, -20.4)
for y in (h.face(A, Z), h.face(Z, A)): y.rect(0, y.L, 0, 1.9, (.115, .110, .100), 0); [y.rect(x, x + .125, .03, 1.95 + .05 * ((i * 7) % 3) / 2, tuple((.88 + .07 * ((i * 5) % 4)) * v for v in (.225, .215, .195)), .02) for i in range(int(y.L / .145)) for x in (.145 * i,)]
slutp(h, (110.2, -20.4), (117.4, -20.4), b=.07); hh('4, hækken på plænen', 117.9, 136.0, -20.5, 1.3, 1.85, HG1, 494)
# ---- the car parks: white posts with red reflectors, the board barrier, the lamp and the signs
def hvp(k, s, o, z=.72): h = ny(N + 'hvid pæl %d' % k); p = vp(s, o); O4.ror(h, p, .065, 0, z, HVT, 7); [h.face(vp(s + a, o + c), vp(s - a, o + c)).rect(0, .1, z - .2, z - .06, (.34, .035, .03), .02) for a, c in ((.05, .07), (-.05, -.07))]; h.parts = [Point(p).buffer(.07)]; slut(h)
[hvp(i, 111.0 + 2.95 * i, -13.9) for i in range(10)]; [hvp(20 + i, s, o) for i, (s, o) in enumerate(((110.8, -10.6), (110.8, -17.0), (92.9, -6.6), (104.4, -6.4)))]
h = ny(N + 'den hvide bom'); A, Z = vp(110.7, -7.3), vp(113.3, -7.1); [O4.bar(h, vp(s - .06, o), vp(s + .06, o), .12, .85, HVT, HVT) for s, o in ((110.8, -7.3), (113.2, -7.1))]; [y.box(-.15, y.L + .15, .45, .68, HVT, .1, .04) for y in (h.face(A, Z), h.face(Z, A))]; slutp(h, (110.7, -7.3), (113.3, -7.1), b=.08)
h = ny(N + 'blomsterkummen'); O4.ror(h, vp(114.1, -6.7), .27, 0, .42, LIS, 10); O4.ror(h, vp(114.1, -6.7), .34, .42, .55, LIS, 10); slutp(h, (114.1, -6.7), b=.3); busk('blomsterkummen, planten', vp(114.1, -6.7), .5, .75, HG2, 18996)
h = ny(N + 'p-pladsens lampe'); p = vp(112.0, -7.9); O4.ror(h, p, .05, 0, 3.55, ZN, 8); h.block(R_((111.72, -8.18), (112.28, -8.18), (112.28, -7.62), (111.72, -7.62)), 3.5, 3.85, (.60, .60, .57), (.20, .21, .21)); h.parts = [Point(p).buffer(.07)]; slut(h)
h = ny(N + 'ppc-skiltet'); p = vp(123.9, -14.3); O4.ror(h, p, .035, 0, 2.6, ZN, 7); P = (vp(124.35, -14.3), vp(123.45, -14.3))
for y in (h.face(*P), h.face(*P[::-1])): y.rect(0, y.L, 1.95, 2.65, (.035, .037, .042), .04); y.label(y.L / 2, 2.5, .68, .13, .055, 'Kun for PPC', '#f0f0f0', ''); y.label(y.L / 2, 2.34, .56, .13, .055, 'personale', '#f0f0f0', ''); y.label(y.L / 2, 2.1, .6, .15, .055, '↔', '#f0f0f0', '')
h.parts = [Point(p).buffer(.05)]; slut(h)
grædepil(N + 'hængepilen på plænen', vp(133.5, -22.5), 12.5, 12.0, 18997)
# ---- the thicket and the spruce hedge in front of the red villa
[busk('krattet ved p-strimlen %d' % i, vp(s, o), w, z, c, 19000 + i) for i, (s, o, w, z, c) in enumerate(((139.8, -9.5, 3.2, 1.7, (.095, .080, .045)), (141.5, -7.8, 2.8, 1.3, (.100, .085, .050)), (143.0, -10.5, 3.6, 4.2, HG1), (146.0, -9.0, 3.6, 5.0, HG2), (149.0, -9.6, 3.6, 4.4, HG1), (144.5, -13.5, 4.0, 6.0, HG2), (149.5, -13.5, 4.0, 5.6, HG1)))]
[gran('granhækken %d' % i, vp(s, o), z, w, tuple(k * v for v in GRAN_), 19010 + i, .15, 10, .6) for i, (s, o, z, w, k) in enumerate(((151.8, -8.2, 3.6, 3.0, 1), (154.0, -8.0, 3.9, 3.0, .9), (156.0, -9.3, 9.2, 4.2, 1.1), (157.6, -7.9, 3.4, 2.9, 1), (159.6, -8.9, 7.0, 3.2, 1.15), (161.0, -7.8, 3.3, 2.8, .95), (163.2, -7.9, 3.0, 2.9, 1.05), (165.3, -8.1, 2.9, 2.8, 1), (140.3, -24.5, 12.5, 6.0, .95), (152.5, -17.0, 10.5, 4.4, 1)))]
hh('den røde villa, hækken', 152.0, 167.0, -9.4, 1.2, 2.5, (.040, .056, .026), 495); hk(N + 'den røde villa, hækken mod stikvejen', vp(167.3, -9.6), vp(169.3, -19.0), 1.1, 2.2, (.045, .062, .026), 496); mu('den røde villa, stenmuren ved hjørnet', [(167.9, -8.7), (169.4, -14.5)], 1.1, (.20, .19, .175), None, .3)
h, q, L, F = S('den røde villa', 155.1, 165.0, 13.5, 9.6, 6.1, RBM); f, r, b, l = F; valm(h, q, 0, L, 0, 9.6, 6.1, 3.9, RTD, .35, 3.6); [(y.box(-.05, y.L + .05, 5.95, 6.1, HVT, .28, 0), y.rect(0, y.L, 0, .6, GR, .025), y.box(0, y.L, 2.95, 3.08, RBD, .05, 0)) for y in F]; [vg(f, x, z, z + 1.5, 1.2, 2, 2, HVID, RBD) for x in (1.7, 4.6) for z in (1.3, 4.1)]; [vg(y, x, z, z + 1.5, 1.2, 2, 2, HVID, RBD) for y in (r, l) for x in (2.2, 5.0, 7.8) for z in (1.3, 4.1)]; bag(b); skorst(h, f, 4.6, 3.4, 8.2, 10.5, RBM, .65); slut(h)
h, q, L, F = S('den røde villa, gavlen', 161.9, 165.6, 12.3, 5.2, 7.9, RBM); f, r, b, l = F; sadel(h, q, 0, L, 0, 5.2, 7.9, 2.3, RTD, 'd', RBM, .08, RBD); [vg(f, L / 2, z, z + 1.7, 1.5, 3, 2, HVID, RBD) for z in (1.3, 3.9, 6.1)]; [f.box(a, a + .5, 7.75, 8.0, RBD, .1, 0) for a in (-.08, L - .42)]; [f.box(0, L, z, z + .12, RBD, .05, 0) for z in (3.2, 5.85)]; vg(r, 2.4, 4.2, 5.7, 1.2, 2, 2, HVID, RBD); slut(h)
h = ny(N + 'skiltet ved stikvejen'); p = vp(167.5, -6.2); O4.ror(h, p, .035, 0, 2.5, ZN, 7); [y.rect(0, y.L, 1.95, 2.5, (.24, .26, .28), .04) for y in (h.face(vp(167.5, -6.35), vp(167.5, -6.05)), h.face(vp(167.5, -6.05), vp(167.5, -6.35)))]; h.parts = [Point(p).buffer(.05)]; slut(h)
skabt('kassen ved rundkørslen', 180.2, -8.3, 1.4, .95, (.085, .080, .075), .45)

# ================= north side
# ---- the grass bank with tall, dry grass, and the beech hedge on top of it
def hoj(s): return max(0, min(1, (s - 9) / 38)) * max(0, min(1, (153.5 - s) / 12))                          # how much of its full height the bank has here
PRO = ((6.95, .03), (8.0, .72), (9.4, 1.25), (10.9, 1.5), (12.6, 1.5), (16.5, .03)); GRT = ((.100, .098, .040), (.097, .098, .038), (.103, .098, .042), (.095, .097, .037))
h = ny(N + 'græsskråningen'); R9 = random.Random(1901); ST = [9 + 2.9 * i for i in range(50)]
W9 = {(i, j): z * hoj(s) * (R9.uniform(.85, 1.12) if 0 < j < 5 else 1) + .02 for i, s in enumerate(ST) for j, (o, z) in enumerate(PRO)}
for i in range(len(ST) - 1):
    for j in range(len(PRO) - 1):
        Q_ = [(*vp(ST[i + a], PRO[j + c][0]), W9[i + a, j + c]) for a, c in ((0, 0), (0, 1), (1, 1), (1, 0))]; c_ = R9.choice(GRT); [h.quad(q_, tuple(R9.uniform(.9, 1.08) * v for v in c_)) for q_ in (Q_, Q_[::-1])]
def bz(s, o): j = next((j for j in range(len(PRO) - 1) if o <= PRO[j + 1][0]), len(PRO) - 2); (a, za), (c, zc) = PRO[j], PRO[j + 1]; return hoj(s) * (za + (zc - za) * (o - a) / (c - a))
for _ in range(6500):                                                                                        # tufts: three thin blades each, leaning
    s, o = R9.uniform(10, 150), 6.95 + 3.9 * R9.random(); z0 = bz(s, o) - .05; p = vp(s, o); m = R9.uniform(.85, 1.2); c_ = tuple(m * v for v in R9.choice(GRT + ((.140, .124, .068), (.120, .118, .050)))); g_ = R9.uniform(.7, 1.25)
    for _k in range(3):
        v = R9.uniform(0, 6.28); w, H_ = R9.uniform(.03, .075), g_ * R9.uniform(.25, .55); a = (U_[0] * w, U_[1] * w) if R9.random() < .6 else (math.cos(v) * w, math.sin(v) * w); b = (p[0] + .16 * math.cos(v), p[1] + .16 * math.sin(v)); d = (-.10 * U_[1] + R9.uniform(-.16, .16) * U_[0], .10 * U_[0] + R9.uniform(-.16, .16) * U_[1])
        Q_ = [(b[0] - a[0], b[1] - a[1], z0), (b[0] + a[0], b[1] + a[1], z0), (b[0] + d[0] + a[0] * .2, b[1] + d[1] + a[1] * .2, z0 + H_), (b[0] + d[0] - a[0] * .2, b[1] + d[1] - a[1] * .2, z0 + H_)]; h.quad(Q_, c_); h.quad(Q_[::-1], c_)
slutp(h, (12.0, 9.6), (150.0, 9.6), b=.3)
[hh('bøgehækken %d' % i, a, c, 11.7, 1.25, 1.55 + 1.5 * hoj((a + c) / 2), BGE, 497 + i) for i, (a, c) in enumerate([(11.0 + 8.3 * k, 11.0 + 8.3 * (k + 1)) for k in range(15)])]
[busk('opvækst på skråningen %d' % i, vp(s, o), w, z, (.070, .100, .030), 19030 + i) for i, (s, o, w, z) in enumerate(((66.0, 9.5, 1.3, 1.6), (88.0, 9.0, 1.1, 1.3), (97.5, 9.6, 1.4, 1.8), (108.5, 10.2, 1.2, 1.9), (119.0, 9.9, 1.6, 2.1)))]
# ---- no. 3: pink brick, two storeys on top of the bank, with the low wing towards the school
h, q, L, F = hm('3', (443.2, 710.6), (458.0, 711.4), 7.5, 7.6, B(.37, .205, .165)); f, r, b, l = F; sadel(h, q, 0, L, 0, 7.5, 7.6, 2.1, RTD, 's', B(.37, .205, .165), .3, HVK); [vg(f, x, 5.85, 7.05, w, n, 1, HVID, GR) for x, w, n in ((2.4, 1.4, 2), (6.9, 1.0, 1), (11.6, 1.4, 2))]; [vg(f, x, 2.9, 4.2, 1.4, 2, 1, HVID, GR) for x in (2.4, 11.6)]; doer(f, 6.9, 1.6, 3.9, 1.0, HVID, .05, True)
[vg(y, 3.7, z, z + 1.2, 1.2, 2, 1, HVID, GR) for y in (r, l) for z in (2.9, 5.85)]; [vg(b, x, z, z + 1.2, 1.3, 2, 1, HVID, GR) for x in (2.5, 7.4, 12.2) for z in (2.9, 5.85)]; [y.rect(0, y.L, 0, 1.6, GR, .02) for y in F]; skorst(h, f, 5.2, 3.7, 9.0, 10.3, RBM, .35); skorst(h, f, 6.0, 3.7, 9.0, 10.3, RBM, .35); slut(h)
h, q, L, F = hm('3, den lave fløj', (458.05, 708.7), (462.5, 708.9), 12.8, 4.5, B(.37, .205, .165)); f, r, b, l = F; sadel(h, q, 0, L, 0, 12.8, 4.5, 1.5, RTD, 'd', B(.37, .205, .165), .25, HVK); vg(f, L / 2, 2.9, 4.1, 1.4, 2, 1, HVID, GR); [vg(y, x, 2.9, 4.1, 1.3, 2, 1, HVID, GR) for y in (r, l) for x in (3.0, 9.5)]; slut(h)
gran('3, abetræet', (456.3, 702.0), 12.6, 6.0, (.082, .098, .034), 19040, 3.0, 12, .7, -.02); [gran('3, gran mod vest %d' % i, p, z, w, (.045, .066, .040), 19041 + i, 1.0, 12, .8) for i, (p, z, w) in enumerate((((427.5, 721.5), 10.0, 6.0), ((432.5, 725.0), 8.8, 4.2)))]
# ---- the wild trees west of no. 3, the metal shed, the wire fence and the hedge at no. 1
[busk('krattet ved skuret %d' % i, vp(s, o), w, z, c, 19050 + i) for i, (s, o, w, z, c) in enumerate(((137.5, 12.6, 3.6, 3.6, HG1), (141.0, 13.2, 3.8, 4.4, HG2), (144.3, 12.0, 3.4, 4.0, (.085, .100, .030)), (147.0, 13.4, 3.4, 4.6, HG1), (145.0, 16.5, 4.0, 5.4, HG2), (150.0, 15.0, 2.6, 4.0, HG1)))]
h, F = rhx(N + '1, det grønne metalskur', R_((152.8, 8.95), (156.35, 8.95), (156.35, 10.95), (152.8, 10.95)), 0, 2.15, STAAL); plan_(h, [y.a for y in F], 2.2, (.17, .18, .17))
for y in F: [y.rect(x, x + .05, .06, 2.05, tuple(.7 * v for v in STAAL), .012) for x in [.18 + .22 * i for i in range(int((y.L - .1) / .22))]]; y.box(-.06, y.L + .06, 2.05, 2.25, (.17, .205, .185), .08, 0)
slut(h)
h = ny(N + '1, trafostationens dør og vinduer'); y = h.face(vp(160.05, 10.9), vp(154.25, 11.05)); m = y.L / 2; y.rect(m - .62, m + .62, .15, 2.25, (.10, .16, .10), .03); y.rect(m - .55, m + .55, .15, 2.18, (.060, .125, .058), .05); [(y.rect(x - .2, x + .2, 1.25, 2.3, HVID, .03), y.rect(x - .15, x + .15, 1.3, 2.25, GLS, .05)) for x in (.75, 1.5, y.L - 1.5, y.L - .75)]; [y.box(.1 + 1.15 * i, .25 + 1.15 * i, 2.45, 2.62, SRT, .3, 0) for i in range(5)]; h.parts = [LineString([vp(160, 11.05), vp(154.3, 11.15)]).buffer(.04)]; slut(h)
h = ny(N + '1, trådhegnet'); rk(h, (161.8, 9.0), (156.5, 9.3), 1.0, (.075, .125, .065), .35, .025); slutp(h, (161.8, 9.0), (156.5, 9.3), b=.05)
hh('1, den høje hæk', 162.0, 172.5, 8.75, 1.1, 2.75, (.066, .098, .026), 515); hk(N + '1, hækken mod rundkørslen', vp(173.3, 8.8), vp(179.3, 16.9), 1.2, 2.6, (.066, .096, .026), 516); [busk('1, busk over hækken %d' % i, vp(s, 9.9), 1.3, 3.7, (.085, .078, .030), 19060 + i) for i, s in enumerate((166.3, 168.6))]; busk('1, lille busk ved fortovet', vp(168.6, 7.6), 1.0, .95, (.070, .115, .030), 19062)
skabt('1, teknikskab', 170.0, 7.6, .55, .85, (.26, .262, .255)); skabt('1, teknikskab 2', 170.6, 7.6, .55, .85, (.26, .262, .255))
h = ny(N + 'skiltet ved nr. 1'); p = vp(167.2, 7.5); O4.ror(h, p, .035, 0, 3.3, ZN, 7); [(y.rect(0, y.L, 2.35, 3.3, (.30, .31, .32), .04), y.rect(.03, y.L - .03, 2.38, 3.27, (.06, .085, .12), .05)) for y in (h.face(vp(167.2, 7.28), vp(167.2, 7.72)), h.face(vp(167.2, 7.72), vp(167.2, 7.28)))]; h.parts = [Point(p).buffer(.05)]; slut(h)
# ---- lamps, signs and lines
h = ny(N + 'kørestolssymbolerne')
for s0_, o0_ in ((83.0, -1.75), (90.3, -1.75)):
    def st_(a, b, w=.05): (ax, ay), (bx, by) = a, b; L = math.dist(a, b); nx, ny_ = (by - ay) / L * w, -(bx - ax) / L * w; Q_ = [(*vp(s0_ + x, o0_ + y), .09) for x, y in ((ax + nx, ay + ny_), (bx + nx, by + ny_), (bx - nx, by - ny_), (ax - nx, ay - ny_))]; h.quad(Q_, HVK); h.quad(Q_[::-1], HVK)
    P = [(-.15 + .36 * math.cos(v), -.1 + .36 * math.sin(v)) for v in [math.pi * (.75 + 1.25 * i / 9) for i in range(10)]]; [st_(a, b) for a, b in zip(P, P[1:])]; [st_(a, b) for a, b in (((-.12, .5), (-.05, .02)), ((-.05, .02), (.32, .02)), ((.32, .02), (.5, -.42)), ((-.09, .28), (.24, .28)))]; st_((-.14, .58), (-.14, .76), .09)
h.parts = [Point(vp(90.2, -3.25)).buffer(.05)]; slut(h)
[lam(124 + i, s, o) for i, (s, o) in enumerate(((14.0, 9.6), (38.0, 9.4), (71.0, 9.3), (104.1, 9.3), (137.5, 9.2), (173.8, 8.5), (185.6, -13.5)))]
def rund(n, s, o, v, c1, c2, draw):
    h = ny(N + n); p = vp(s, o); O4.ror(h, p, .035, 0, 2.75, ZN, 7); a = (math.cos(v), math.sin(v)); P = [(p[0] + k * .3 * a[0], p[1] + k * .3 * a[1]) for k in (-1, 1)]
    for i, y in enumerate((h.face(*P), h.face(*P[::-1]))): [y.poly([(.3 + r * math.cos(math.pi * k / 12), 2.45 + r * math.sin(math.pi * k / 12)) for k in range(24)], c, e) for r, c, e in (((.3, ZN, .035),) if i else ((.3, c1, .04), (.25, c2, .05)))]; None if i else draw(y)
    h.parts = [Point(p).buffer(.05)]; slut(h)
def cyk(y): [y.poly([(.3 + a + r * math.cos(math.pi * k / 7), 2.39 + r * math.sin(math.pi * k / 7)) for k in range(14)], c, e) for a in (-.1, .1) for r, c, e in ((.075, HVT, .06), (.05, BLAA, .07))]; y.poly([(.2, 2.38), (.26, 2.5), (.38, 2.5), (.4, 2.39), (.37, 2.39), (.35, 2.47), (.27, 2.47), (.23, 2.38)], HVT, .08)
def mot(y): y.rect(.2, .4, 2.32, 2.42, SRT, .06); y.rect(.24, .36, 2.42, 2.52, SRT, .06); y.poly([(.16, 2.55), (.19, 2.58), (.44, 2.35), (.41, 2.32)], (.34, .03, .03), .07)
rund('cykelstiskiltet', 7.1, -15.6, 2.2, HVT, BLAA, cyk); rund('skiltet mod motorkørsel', 7.2, -11.1, 2.2, (.34, .03, .03), HVT, mot)
A0, A1 = 9.0, 168.0
NYTRAE = [(*vp(s, o), k) for s, o, k in ((17.6, -8.9, .58), (20.2, -8.8, .5), (22.7, -8.9, .55), (25.2, -8.7, .5), (27.7, -8.6, .55), (14.6, -10.2, .6), (11.9, -12.2, .6), (76.5, -44.0, 1.1), (79.5, -36.5, 1.0), (82.0, -47.0, .95), (74.0, -55.0, 1.2), (129.5, -31.0, 1.1), (138.0, -32.0, 1.2), (145.5, -18.5, 1.05), (149.0, -24.0, 1.1), (161.9, -9.9, .75), (168.9, -10.6, .62), (143.0, 18.5, 1.05), (148.2, 18.0, 1.1), (139.0, 17.0, .9), (151.5, 20.5, .9))] + [(445.6, 705.0, .62), (471.5, 708.5, .9)]
ART = [(*vp(s, o), 0, 2) for s, o in ((17.6, -8.9), (20.2, -8.8), (22.7, -8.9), (25.2, -8.7), (27.7, -8.6), (14.6, -10.2), (11.9, -12.2))] + [(445.6, 705.0, 0, 1)]
TREES = {2321036586: 0, 2321036509: 0, 2321036611: .8, 2321036554: .75, 2321036561: .75, 2321036536: 0, 2321036466: 0, 2321036658: 1.0}; SKILTE = []; NYSKILT = []
CARS = [bil(610 + i, s, o, a) for i, (s, o, a) in enumerate(((95.3, -8.6, 0), (95.1, -11.3, 0), (95.2, -13.9, 1), (94.9, -16.7, 0), (105.0, -8.9, 1), (105.1, -11.5, 1), (105.9, -14.1, 0), (105.9, -18.2, 1), (85.6, -10.2, 0), (85.2, -20.9, 0)))]
KLASSE = {34941554: 1, 1446669193: 10, 1446669194: 10}
def hst_(s, o): P = [(s + .55 * math.cos(v), o - .1 + .42 * math.sin(v)) for v in [math.pi * (.1 + 1.3 * i / 7) for i in range(8)]]; return [(1, [vp(*p) for p in P], 0), (1, [vp(s + .1, o + .1), vp(s - .75, o + .1)], 0), (1, [vp(s - .2, o + .1), vp(s - .5, o - .45)], 0)]
from shapely.ops import substring
MID = LineString(G._way(34941554)); MID = MID if MID.coords[0][0] > MID.coords[-1][0] else LineString(list(MID.coords)[::-1])
def vejk(s0, s1, d, n=24): c = substring(MID, MID.project(Point(vp(s0, .9))), MID.project(Point(vp(s1, .9)))).offset_curve(-d, join_style=1); c = c if c.coords[0][0] > c.coords[-1][0] else LineString(list(c.coords)[::-1]); return [c.interpolate(c.length * i / n).coords[0] for i in range(n + 1)]      # beside the centre line
STRIBER = ([(7, [vp(7.5, 5.5), vp(60.0, 5.5), vp(120.0, 5.5), vp(171.5, 5.5)], 2.6), (7, [vp(8.5, -4.15), vp(60.0, -4.15), vp(120.0, -4.15), vp(169.5, -4.15)], 2.9), (3, vejk(7.5, 171.5, 3.78), .15), (3, vejk(8.5, 169.5, -3.78), .15), (7, [vp(49.0, -5.5), vp(49.0, -11.0), vp(48.9, -17.1)], 1.9), (7, [vp(50.0, -15.6), vp(60.0, -16.3), vp(74.8, -16.3)], 1.5), (7, [vp(43.0, -18.0), vp(42.9, -32.0), vp(42.9, -50.0)], 1.8), (8, [vp(109.4, -5.7), vp(109.3, -14.0), vp(108.9, -24.0), vp(110.3, -38.5)], 1.7), (8, [vp(101.0, -5.7), vp(101.0, -12.0), vp(101.0, -20.7)], 16.0), (8, [vp(109.2, -9.6), vp(125.0, -9.6), vp(140.5, -9.6)], 8.0), (7, [vp(168.0, -5.4), vp(170.6, -8.5), vp(171.8, -13.0)], 2.4), (7, [vp(151.3, 6.9), vp(151.3, 11.0), vp(151.8, 17.0)], 1.7)]
           + [(1, [vp(a, -.75), vp(c, -.75)], 0) for a, c in ((79.3, 93.8),)] + [(1, [vp(s, -2.9), vp(s, -.75)], 0) for s in (79.3, 86.6, 93.8)]
           + [(1, [vp(s, 1.0), vp(s + 5.0, 1.0)], 0) for s in (13.0, 23.0, 33.0)])
OSM = (615804488, 553474319, 553474320, 615804860, 615806065); CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM] + [Polygon([vp(*p) for p in ((70.2, -47.2), (70.3, -18.4), (48.6, -17.3), (44.3, -19.1), (44.4, -48.3))]).buffer(0)]
LAWNS = [flade(9.0, 48.0, -5.7, -10.0), flade(9.0, 37.5, -10.0, -42.0), flade(50.1, 75.0, -5.7, -15.4), flade(72.5, 88.0, -25.0, -60.0), flade(80.4, 92.5, -5.7, -7.8), flade(86.0, 93.0, -7.8, -18.0), flade(109.9, 141.0, -14.0, -20.2), flade(122.0, 155.0, -20.2, -45.0), flade(141.0, 167.5, -5.7, -12.0), flade(9.0, 150.0, 6.9, 18.0), flade(152.5, 175.0, 6.9, 10.6), flade(69.5, 72.5, -24.0, -50.0), flade(96.4, 112.4, -23.8, -38.8), flade(124.0, 150.5, 18.0, 30.0)]
GRU, ASF4, FLI4 = (126, 124, 119), (98, 97, 96), (150, 145, 136)
PAVED = [(flade(92.9, 109.0, -5.6, -20.9), GRU), (flade(109.0, 140.5, -5.6, -13.6), GRU), (Polygon([vp(*p) for p in ((75.2, -5.6), (80.3, -5.6), (80.3, -8.0), (88.2, -8.0), (88.2, -24.4), (80.0, -24.4), (76.0, -16.0))]), ASF4), (flade(66.6, 71.5, -23.3, -28.8), FLI4)]
EGNE = unary_union([flade(5.0, 175.0, -24.5, 10.0), flade(38.0, 123.0, -5.0, -84.0), flade(150.0, 178.0, -6.0, -26.0), flade(108.0, 134.0, 6.0, 46.0), flade(9.0, 180.0, 6.0, 17.0)])
FORTOV = ((4.6, 6.6), (-3.1, -5.5))
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
fri(HOUSES, vp, A0, A1, FORTOV, led, .55)
ryk_ind(HOUSES, 4.4, 6.6, ((9, 170),), 1); ryk_ind(HOUSES, -5.4, -2.9, ((9, 168),), -1)
for h in HOUSES:                                                                                              # the sign stands at the kerb itself: ryk_ind had pushed its outline into the middle of the pavement
    if 'handicapskilt' in h.name or 'kørestolssymbolerne' in h.name: h.parts = [Point(vp(90.2, -2.95)).buffer(.04)]
