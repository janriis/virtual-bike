# Brorsonsvej from the roundabout at Vestensborg Alle to its end, house by house: nos. 1, 3 and 5 to the south and west, 2, 4 and 6 to the north, and the yellow corner house by the roundabout.
# Seen on Street View September 2025. Guessed: backs, gardens, side windows, no. 5 (seen from a distance), the west wall of no. 6, the low wing of no. 4.
# Houses and gardens stand in map metres (vp is the plain map here); rv(s, o) = metres from the roundabout along the OLD OSM line, o > 0 = NORTH; the centre line lies 1.2 m further north (moved in by_osm.json).
import baagoe, sys
globals().update({k: v for k, v in vars(baagoe).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); k0 = len(S3); random.seed(184); N = 'Brorsonsvej '
V = [(330.2, 746.0), (321.7, 754.9), (313.8, 759.7), (301.7, 767.1), (287.8, 772.6), (271.8, 777.1), (253.5, 775.8)]; S_ = [0]
for a, b_ in zip(V, V[1:]): S_.append(S_[-1] + math.dist(a, b_))
VS = S_[1:-1]; L_ = S_[-1]
def _u(i): a, b_ = V[i], V[i + 1]; d = math.dist(a, b_); return ((b_[0] - a[0]) / d, (b_[1] - a[1]) / d)
def rv(s, o):                                                                                           # the road goes west, so north is to the right
    i = max(i for i in range(len(V) - 1) if s >= S_[i] - .01 or i == 0); u = _u(i); d = s - S_[i]; k = 1
    if i and abs(d) < .02: w = _u(i - 1); m = (u[0] + w[0], u[1] + w[1]); l = math.hypot(*m); m = (m[0] / l, m[1] / l); k = 1 / (m[0] * u[0] + m[1] * u[1]); return (V[i][0] + m[1] * o * k, V[i][1] - m[0] * o * k)
    return (V[i][0] + u[0] * d + u[1] * o, V[i][1] + u[1] * d - u[0] * o)
def led(s0, s1): return [s0] + [v for v in VS if s0 + .6 < v < s1 - .6] + [s1]
def baand(a, b_, o): return [rv(s, o) for s in led(a, b_)]
def vp(x, y): return (x, y)
pt = vp
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kv kl _P M skab'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx busk plader silh'); _om(sys.modules['tvaer'], 'hm'); _om(E3, 'ccw staak sten'); _om(sys.modules['tesdorpf'], 'liste brev'); _om(nbouley, 'sok trin'); _om(moelle, 'plan_'); _om(sys.modules['ryesgade'], 'rende')
_om(thorsen, 'vg kae bag side bue_ tag'); _om(thorsen2, 'frontgavl tand ind')
def trappe(h, f, x, w, z, c=SB2, gel=None): trin(h, f, x, w, z, c, None, gel)
def kasse(n, x, y, w, d, z, c, a=0, z0=0):                                                              # box turned by the angle a
    h = ny(N + n); u = (math.cos(a), math.sin(a)); R = [(x + u[0] * i - u[1] * j, y + u[1] * i + u[0] * j) for i, j in ((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2))]; h.block(R, z0, z, c, tuple(1.2 * v for v in c)); h.parts = [Polygon(R)]; slut(h); return h, R
STN = (.235, .215, .185)
def stenmur(n, P, z, s):                                                                                # wall of round boulders along a bent line
    h = ny(N + n); [O4.bar(h, a, c, .34, z * .8, (.11, .10, .085), (.10, .11, .05)) for a, c in zip(P, P[1:])]; h.parts = [LineString(P).buffer(.2)]; slut(h); R_ = random.Random(s); i = 0; l = LineString(P); d = .25
    while d < l.length: w = R_.uniform(.42, .68); p = l.interpolate(d); sten(n + ', sten %d' % i, (p.x, p.y), w * 1.15, z * R_.uniform(.9, 1.1), (lambda g, v_: (STN[0] * g * v_, STN[1] * g, STN[2] * g / v_))(R_.uniform(.72, 1.2), R_.uniform(.96, 1.06)), s + i); d += w * .92; i += 1
def hkl(n, P, w, z, c, s): [hk(N + n + ' %d' % i, a, b_, w, z, c, s + i) for i, (a, b_) in enumerate(zip(P, P[1:]))]
LRB, MRK, BTG = B(.44, .265, .195), (.030, .030, .033), (.115, .070, .045); OPV = (.50, .48, .43)

# ---- no. 2: light red brick on a high basement, black hipped roof, big dark windows
h, q, L, F = hm('2', (286.6, 783.1), (297.6, 776.4), 9.0, 3.8, LRB); f, r, b, l = F; valm(h, q, 0, L, 0, 9.0, 3.8, 4.0, SKS, .5, 4.4); rende(f, 3.8); f.box(-.1, L + .1, 3.5, 3.62, RBM, .06, 0); sok(F, .18, (.42, .41, .39))
for i, x in enumerate((2.98, 5.02, 7.12, 9.25, 11.4)): vg(f, x, 2.15 if i < 4 else 1.95, 3.4, 1.0 if i < 4 else 1.15, 1, 1, MRK, LRB); i and vg(f, x, .5, 1.05, 1.05, 1, 1, MRK, LRB)
O4.ror(h, f.p(10.3, 0, .1)[:2], .04, 0, 1.9, (.30, .10, .07), 6); vg(l, l.L - 5.0, 2.7, 3.3, .9, 1, 1, MRK, LRB); vg(l, l.L - 1.5, 2.0, 3.3, 1.5, 1, 1, MRK, LRB); doer(r, 2.6, 1.0, 3.1, .95, MRK, .05, True); trappe(h, r, 2.6, 1.3, 1.0, SB2, SOR); side(r, (6.0,), (2.1,), 1.1); bag(b); skorst(h, f, 8.4, 5.6, 6.6, 8.3, RBM, .5); slut(h)
h = ny(N + '2, terrassen'); a, c = l.L - 1.0, l.L - 7.5; R = [l.p(a, 0, .05)[:2], l.p(c, 0, .05)[:2], l.p(c, 0, 3.6)[:2], l.p(a, 0, 3.6)[:2]]; h.block(ccw(R), 1.15, 1.32, (.30, .24, .17), (.34, .29, .22)); [O4.ror(h, p, .06, 0, 1.2, SOR, 6) for p in R[2:]]
for A, Z in ((R[3], R[0]), (R[2], R[3]), (R[1], R[2])):
    for P, Q_ in ((A, Z), (Z, A)): y = h.face(P, Q_); y.rect(0, y.L, 1.15, 2.45, (.46, .42, .35), .02); [y.rect(i * .14, i * .14 + .015, 1.2, 2.42, (.22, .19, .15), .03) for i in range(1, int(y.L / .14))]; [y.box(y.L * i / 3 - .045, y.L * i / 3 + .045, 0, 2.52, SOR, .05, 0) for i in range(4)]
h.parts = [Polygon(R)]; slut(h)
# ---- no. 4: red brick gable with white boards at the top under orange tiles, glazed front with a flat white roof, low wing to the left
h, q, L, F = hm('4', (276.9, 800.4), (285.4, 802.6), 11.5, 3.6, RB); f, r, b, l = F; sadel(h, q, 0, L, 0, 11.5, 3.6, 3.9, OTG, 'd', RB, .45, HVK); f.poly([(2.75, 6.0), (6.05, 6.0), (4.39, 7.45)], (.56, .57, .58), .06); f.rect(2.6, 6.2, 4.85, 6.0, (.56, .57, .58), .05); f.window(4.4, 4.95, 5.95, 2.9, 3, 1, HVID, .09, .07); side(r, (4, 8), (1.5,)); side(l, (8.5,), (1.5,)); bag(b)
[h.quad([l.p(x, z, -(z - 3.6) * 1.126 + .1) for x, z in ((6.6, 5.2), (7.4, 5.2), (7.4, 6.2), (6.6, 6.2))], BLK)]; slut(h)
h, q, L, F = hm('4, den lave karnap', (277.6, 797.6), (285.7, 799.7), 2.9, 2.95, RB); f, r, b, l = F; fladt(h, F, 2.95, HVK, FELT); [y.box(-.5, y.L + .5, 2.75, 3.1, HVK, .5, 0) for y in (f, r, l)]; f.box(L, L + 3.0, 2.75, 3.1, HVK, .5, -2.6); [O4.ror(h, f.p(L + 2.8, 0, o)[:2], .06, 0, 2.8, HVK, 6) for o in (.35, -2.4)]
vg(f, 1.6, .95, 2.45, 2.7, 3, 1); vg(f, 5.6, .95, 2.45, 3.3, 4, 1); vg(l, l.L - 1.15, .95, 2.45, 1.8, 2, 1); slut(h)
h, q, L, F = hm('4, længen med hoveddøren', (272.0, 802.2), (276.9, 803.6), 10.5, 2.75, RB); f, r, b, l = F; fladt(h, F, 2.75, HVK, FELT); doer(f, 1.5, .15, 2.25, .95, (.30, .31, .24), .05, True); vg(f, 3.6, .95, 2.2, 1.1, 2, 1); f.box(-3.2, L, 2.55, 2.85, HVK, 3.4, 0); [O4.ror(h, f.p(x, 0, 3.2)[:2], .06, 0, 2.6, HVK, 6) for x in (-3.0, .2)]; side(l, (3, 7), (1.0,)); slut(h)
# ---- no. 6: red brick gable with a white verge behind the boulder wall
h, q, L, F = hm('6', (257.2, 790.6), (265.6, 793.9), 10.7, 3.5, RB); f, r, b, l = F; sok(F, .3, RBM); sadel(h, q, 0, L, 0, 10.7, 3.5, 3.9, (.185, .080, .050), 'd', RB, .5, HVK); vg(f, 5.1, 4.95, 5.85, 1.3, 2, 1, HVID, RBM); f.window(2.9, .35, .8, 1.3, 2, 1, HVID, .07, .05); f.rect(1.55, 1.9, .5, .65, (.55, .55, .54), .03); side(r, (3, 7.5), (1.3,), 1.2); side(l, (3, 7.5), (1.3,), 1.2); bag(b); skorst(h, f, 4.5, 6.5, 7.0, 8.2, RBM, .55); slut(h)
# ---- no. 1: yellow brick with a brown tiled roof, green door between two narrow windows, steps
h, q, L, F = hm('1', (292.6, 763.3), (283.3, 766.0), 9.4, 3.85, GUB); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.4, 3.85, 4.5, BTG, 's', GUB, .35, OPV); rende(f, 3.85, (.05,)); GRD = (.075, .080, .055)
doer(f, 4.55, 1.2, 3.3, .95, GRD, .05, False); f.window(4.55, 2.85, 3.2, .7, 1, 1, GRD, .05, .09); [vg(f, x, 2.3, 3.45, .5, 1, 1, GRD, (.30, .25, .16)) for x in (3.35, 5.8)]; trappe(h, f, 4.55, 1.5, 1.15, SB2, SOR); [f.window(x, .25, .6, .9, 1, 1, (.2, .19, .17), .07, .05) for x in (2.4, 7.4)]
for x, z in ((3.24, 5.5), (5.2, 5.5), (3.24, 7.0)): h.quad([f.p(x + dx, zz, -(zz - 3.85) * 1.044 + .1) for dx, zz in ((-.32, z), (.32, z), (.32, z + .75), (-.32, z + .75))], BLK)
skorst(h, f, 7.6, 5.4, 7.6, 9.0, GUB, .65); [y.window(x, z, z + 1.15, 1.2, 2, 1, HVID, .07, .05) for y in (l, r) for x, z in ((2.5, 2.0), (6.5, 2.0), (4.7, 5.0))]; bag(b); slut(h)
h, q, L, F = hm('1, garagen', (282.6, 763.5), (279.1, 764.5), 7.5, 2.6, GUB); f, r, b, l = F; fladt(h, F, 2.6, (.42, .40, .36), FELT); f.rect(.5, 3.1, .05, 2.15, (.20, .16, .11), .04); slut(h)
# ---- no. 3: yellow brick, brown tiled roof, grey door with steps, garage to the left
h, q, L, F = hm('3', (268.0, 768.5), (255.1, 770.0), 9.1, 3.55, GUB); f, r, b, l = F; sok(F, .35, (.30, .27, .21)); sadel(h, q, 0, L, 0, 9.1, 3.55, 4.1, BTG, 's', GUB, .35, OPV); rende(f, 3.55, (3.95,)); f.window(3.0, 1.0, 3.1, 1.35, 2, 1, (.38, .40, .41), .09, .05); trappe(h, f, 3.0, 1.5, .9, SB2, None); f.box(4.0, 4.15, 0, 1.9, GUB, 1.6, 0)
[vg(f, x, 1.85, 3.05, 1.35, 2, 1, HVID, (.36, .30, .19)) for x in (6.35, 10.5)]; [h.quad([f.p(x + dx, zz, -(zz - 3.55) * 1.11 + .1) for dx, zz in ((-.38, 5.2), (.38, 5.2), (.38, 6.1), (-.38, 6.1))], BLK) for x in (4.1, 6.9)]; [f.box(x, x + .2, 4.35, 4.6, BTG, -.75, -.95) for x in (1.2, 9.2)]
[y.window(x, z, z + 1.15, 1.15, 2, 1, HVID, .07, .05) for y in (l, r) for x, z in ((2.5, 1.7), (6.5, 1.7), (3.6, 4.5), (5.4, 4.5))]; skorst(h, f, 9.4, 5.6, 7.0, 8.4, GUB, .6); bag(b); slut(h)
h, q, L, F = hm('3, garagen', (272.1, 766.2), (268.8, 766.5), 12.1, 2.45, GUB); f, r, b, l = F; fladt(h, F, 2.45, (.33, .28, .18), FELT); f.rect(.3, 3.0, .05, 2.1, (.020, .018, .016), .03); f.box(0, L, 2.15, 2.5, (.33, .28, .18), .08, 0); slut(h)
# ---- no. 5 at the end of the road: long low red brick house, white door in the middle
h, q, L, F = hm('5', (241.5, 771.1), (236.6, 782.4), 9.4, 3.1, RB); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.4, 3.1, 3.7, (.095, .062, .048), 's', RB, .35); rende(f, 3.1); [vg(f, x, 1.5, 2.65, w, 2 if w > 1 else 1, 1) for x, w in ((2.2, .9), (3.9, .9), (8.3, 1.5))]; f.window(8.3, .25, .65, 1.2, 2, 1, HVID, .07, .05); doer(f, 6.0, .7, 2.75, .95, HVK, .05, True); trappe(h, f, 6.0, 1.3, .7, SB2, HVK); side(l, (3, 6.5), (1.5,)); side(r, (3, 6.5), (1.5,)); bag(b); skorst(h, f, 7.5, 4.9, 6.4, 7.6, RBM, .55); slut(h)
# ---- the yellow corner house by the roundabout, no. 43
h, q, L, F = hm('43, hjørnehuset', (309.8, 741.6), (309.1, 750.7), 10.6, 4.35, GUB); f, r, b, l = F; sok(F, .25, (.33, .28, .2)); sadel(h, q, 0, L, 0, 10.6, 4.35, 5.3, RT, 's', GUB, .3, (.16, .12, .08)); rende(f, 4.35)
vg(f, 2.6, 2.3, 3.55, 1.9, 3, 1); vg(f, 7.55, 2.3, 3.6, 2.5, 4, 1); [f.window(x, .55, 1.05, 1.4, 2, 1, HVID, .07, .05) for x in (2.6, 7.5)]; gkv(h, f, 4.9, 4.75, 2.1, 1.75, .25, 1.9, HVK, RT, 1.7, 5.0, 6.35, 2, 1, -.4, HVID, HVK, .1)
vg(r, 3.35, 5.15, 6.55, 1.5, 2, 1); vg(r, 5.9, 5.15, 6.55, 1.5, 2, 1); doer(r, 4.05, 1.2, 3.4, .95, HVK, .05, True); trappe(h, r, 4.05, 1.3, 1.2, SB2, None); vg(r, 6.5, 2.3, 3.5, 1.15, 2, 1); skorst(h, f, 5.6, 5.2, 9.0, 10.5, GUB, .65); side(l, (3, 7.5), (2.3, 5.3)); bag(b); slut(h)
h, F = rhx(N + '43, skuret', ccw([(305.7, 754.8), (303.8, 751.8), (299.3, 754.5), (301.1, 757.6)]), 0, 2.4, (.20, .13, .085)); plan_(h, [y.a for y in F], 2.42, FELT); slut(h)

# ---- the south side: gardens, boulders and hedges
stenmur('43, kampesten', [(312.9, 756.0)] + baand(20.9, 36.5, -3.95), .32, 17800); hkl('43, hækken', [(312.2, 754.9)] + baand(20.9, 36.5, -4.75), 1.15, 1.5, HG1, 416); hk(N + '43, hækken ved indkørslen', (311.9, 754.4), (307.6, 756.6), 1.0, 1.45, HG1, 422) if 0 else None
[kasse('43, portstolpe %d' % i, x, y, .42, .42, 1.1, (.27, .25, .21)) for i, (x, y) in enumerate(((313.3, 749.0), (313.4, 747.6)))]; stenmur('43, sten ved bedet', [(313.4, 747.3), (313.7, 742.0)], .3, 17880); [busk('43, forhaven %d' % i, p, w, z, c, 17777 + i) for i, (p, w, z, c) in enumerate((((312.1, 746.4), 1.6, 1.2, HG1), ((312.2, 743.8), 1.8, 1.4, HG2), ((312.5, 741.5), 1.5, 1.1, (.085, .10, .035))))]
busk('43, den store busk over hækken', (298.6, 763.2), 4.6, 3.9, HG2, 17781); [kasse('1, affaldsspand %d' % i, 294.9 + .62 * i, 766.2 - .22 * i, .55, .6, 1.05, SPAND, -.38) for i in range(2)]
for n, a, c, s in (('1, kampesten mod øst', (294.9, 767.1), (290.9, 768.55), 17900), ('1, kampesten mod vest', (289.3, 769.05), (286.3, 769.95), 17920)): stenmur(n, [a, c], .48, s)
[busk('1, forhaven %d' % i, p, w, z, c, 17782 + i) for i, (p, w, z, c) in enumerate((((293.7, 765.9), 2.5, 2.1, HG1), ((292.5, 766.9), 1.2, 1.1, (.085, .135, .025)), ((291.1, 767.2), 1.3, 1.2, HG1), ((292.0, 765.4), 1.4, 1.2, HG2), ((288.5, 767.9), 1.6, 1.35, HG1), ((286.9, 768.6), 1.7, .9, (.19, .18, .035)), ((294.1, 767.0), 1.2, .6, (.045, .07, .05))))]; brev('1, postkasse', 290.9, 768.2)
stenmur('1, kampesten ved hegnet', [(280.4, 771.1), (274.9, 772.1)], .3, 17940); O4.fence(N + '1, det mørkebrune hegn', [(280.5, 770.7), (274.9, 771.7)], .95, (.075, .055, .035), .32, .2, 1.8); [busk('1, den tætte havebusk %d' % i, p, w, z, c, 17790 + i) for i, (p, w, z, c) in enumerate((((279.7, 769.1), 3.0, 2.6, HG2), ((277.3, 769.4), 3.0, 2.9, HG1), ((275.0, 769.9), 2.8, 3.1, (.075, .11, .03)), ((275.6, 767.4), 3.0, 3.2, HG2)))]; [kasse('3, affaldsspand %d' % i, 273.9 - .62 * i, 771.4 + .08 * i, .55, .55, 1.0, SPAND) for i in range(2)]
hkl('3, hækken', [(265.0, 772.9), (258.5, 773.3), (250.2, 773.3)], 1.1, 1.15, HG1, 424); [kasse('3, brun affaldsspand %d' % i, 264.4 - .65 * i, 770.6, .6, .6, 1.05, SPAND) for i in range(2)]; kasse('skabet ved lygtepælen', 264.05, 773.75, .35, .25, 1.45, (.16, .17, .18), 0, 1.0)
# ---- the north side
hg = (.150, .056, .032); P = [(332.5, 763.7), (318.9, 764.1)] + baand(22.4, 33.5, 6.75); mu('47, muren af brosten', [(331.9, 763.25), (318.6, 763.65)] + baand(22.6, 33.5, 6.35), .45, (.33, .29, .235), (.27, .25, .17), .3); liste('47, rødbrunt hegn', P[:2] + [rv(25.0, 6.75)], 2.2, hg); liste('47, mørkt hegn', [rv(25.0, 6.75)] + baand(25.0, 33.5, 6.75)[1:], 2.2, (.105, .070, .055)); [busk('47, blomster ved muren %d' % i, rv(s, 6.55), 1.3, z, c, 17795 + i) for i, (s, z, c) in enumerate(((24.0, .85, (.16, .12, .05)), (25.6, .7, (.13, .15, .05)), (28.4, .65, HG3), (31.2, .6, HG3)))]
h, R = kasse('2, autocamperen', 305.6, 777.1, 6.6, 2.25, 2.75, (.60, .60, .59), math.pi / 2 + .12, .5)
for A, Z in ((R[1], R[2]), (R[3], R[0]), (R[0], R[1]), (R[2], R[3])):
    y = h.face(A, Z); y.rect(.3, y.L - .3, .9, 1.0, (.18, .19, .2), .02)
    if y.L > 3: y.rect(.6, y.L - 1.6, 1.5, 2.15, (.26, .27, .28), .02); [y.rect(x, x + w, 1.55, 2.1, GLASS, .03) for x, w in ((.9, .9), (2.9, .5), (4.0, 1.4))]; [y.poly([(x + .36 * math.cos(math.pi * i / 8), .36 + .36 * math.sin(math.pi * i / 8)) for i in range(16)], (.02, .02, .02), .03) for x in (1.4, y.L - 1.3)]
    else: y.rect(.3, y.L - .3, 1.5, 2.3, GLASS, .03)
slut(h); kasse('2, sort affaldsskab', rv(39.3, 6.9)[0], rv(39.3, 6.9)[1], .7, .6, 1.15, SOR, -.4)
GRP = ((.19, .19, .17), (.15, .10, .05), (.20, .075, .04), (.115, .125, .05), (.22, .23, .22), (.13, .15, .05)); [busk('2, bedet %d' % i, rv(40.6 + .82 * i, 7.2 + .55 * (i * 7 % 3)), .95, .5 + .16 * (i * 5 % 4), GRP[i % 6], 17800 + i) for i in range(14)]; busk('2, lille træ i bedet', rv(50.0, 9.3), 1.5, 2.4, (.11, .125, .035), 17815); busk('2, rødt træ i bedet', rv(47.0, 8.9), 1.2, 1.8, (.20, .075, .05), 17816)
hkl('2, lav bunddækkehæk', [rv(52.4, 7.1), rv(56.0, 7.2), (283.0, 782.6), (281.6, 787.2)], 1.5, .85, (.085, .125, .030), 428); hkl('2, hækken', [(283.0, 786.5), (281.4, 788.6), (280.9, 796.0)], .9, 1.35, HG1, 432); busk('2, rødt kugletræ', (284.6, 787.6), 1.5, 2.2, (.13, .045, .04), 17817)
[kasse('2, rød kantsten %d' % i, (a[0] + c[0]) / 2, (a[1] + c[1]) / 2, math.dist(a, c), .14, .1, (.25, .09, .055), math.atan2(c[1] - a[1], c[0] - a[0])) for i, (a, c) in enumerate(zip(baand(39.7, 56.0, 6.3), baand(39.7, 56.0, 6.3)[1:]))]
MV = [(247.8, 781.5), (254.5, 782.2), (260.0, 783.4), (263.9, 785.6), (266.3, 788.4), (267.9, 791.6), (268.6, 793.2)]; stenmur('6, kampestensmuren', MV, .62, 18000); stenmur('6, kampestensmuren ved lågen', [(269.2, 794.9), (270.4, 798.0), (270.9, 800.6)], .58, 18080)
ind6 = [(248.0, 782.6), (254.3, 783.2), (259.5, 784.4)]; hkl('6, hækken', ind6, 1.1, 1.35, HG1, 436); hkl('6, hækken ved lågen', [(265.9, 789.9), (267.5, 793.3)], 1.1, 1.3, HG1, 440); hkl('4, hækken', [(268.1, 795.4), (269.6, 800.4)], 1.1, 1.3, HG1, 442)
h = ny(N + '6, laurbærtræets stammer'); c0 = (263.2, 787.9); [h.block(ccw([(c0[0] + .25 * i * math.cos(i * 1.3) - .05, c0[1] + .25 * math.sin(i * 1.3) - .05), (c0[0] + .25 * i * math.cos(i * 1.3) + .05, c0[1] + .25 * math.sin(i * 1.3) - .05), (c0[0] + .25 * i * math.cos(i * 1.3) + .05, c0[1] + .25 * math.sin(i * 1.3) + .05), (c0[0] + .25 * i * math.cos(i * 1.3) - .05, c0[1] + .25 * math.sin(i * 1.3) + .05)]), 0, 1.4, (.16, .125, .085), (.16, .125, .085)) for i in range(6)]; h.parts = [Point(c0).buffer(.5)]; slut(h)
busk('6, laurbærtræet', c0, 4.0, 3.5, HG1, 17818); brev('6, postkasse', 268.1, 793.9)
h = ny(N + 'basketkurven'); p = (265.4, 782.5); O4.ror(h, p, .06, 0, 3.1, SOR, 7); h.block(ccw([(265.1, 782.3), (266.5, 781.4), (266.9, 782.1), (265.5, 783.0)]), 0, .16, SOR, SOR); A, Z = (265.9, 783.0), (265.9 + .55, 781.5 + .1)
for a, c in ((A, Z), (Z, A)): y = h.face(a, c); y.rect(0, y.L, 2.75, 3.75, (.42, .46, .50), .03); [y.rect(*t, SOR, .04) for t in ((0, y.L, 2.75, 2.82), (0, y.L, 3.68, 3.75), (0, .07, 2.75, 3.75), (y.L - .07, y.L, 2.75, 3.75), (y.L / 2 - .3, y.L / 2 + .3, 2.95, 3.0), (y.L / 2 - .3, y.L / 2 + .3, 3.35, 3.4))]
m = ((A[0] + Z[0]) / 2 + .35, (A[1] + Z[1]) / 2 + .1); [O4.bar(h, (m[0] + .22 * math.cos(math.pi * i / 5), m[1] + .22 * math.sin(math.pi * i / 5)), (m[0] + .22 * math.cos(math.pi * (i + 1) / 5), m[1] + .22 * math.sin(math.pi * (i + 1) / 5)), .03, .0, (.30, .08, .03), (.30, .08, .03)) for i in range(0)]; O4.ror(h, m, .23, 2.97, 3.0, (.33, .09, .03), 10); h.parts = [Point(p).buffer(.3)]; slut(h)
# ---- the blue sign on the grass by the roundabout
SKB = '#1f4fa0'; h = ny(N + 'skiltet Atelier & Galleri'); A, Z = (318.2, 747.6), (316.2, 747.9)
for a, c in ((A, Z), (Z, A)): y = h.face(a, c); y.rect(0, y.L, .62, .98, (.045, .13, .36), .02); y.rect(.04, y.L - .04, .66, .94, HV, .03); y.label(y.L / 2 - .05, .8, 1.5, .2, .04, 'Atelier & Galleri', SKB, '')
[O4.ror(h, p, .03, 0, 1.0, ZN, 7) for p in (A, Z)]; h.parts = [LineString([A, Z]).buffer(.05)]; slut(h)
staak(97, (264.4, 773.2), (.25, .97), 7.0, 1.0); staak(98, rv(21.0, 6.0), (-.5, -.86), 7.0, 1.0) if 0 else None
A0, A1 = 13.0, 66.0; NYTRAE = [(261.5, 806.5, .85), (270.6, 808.0, .9) if 0 else (266.0, 803.5, .9), (255.0, 808.0, .8)]; ART = [(261.5, 806.5, 0, 0), (266.0, 803.5, 2, 0), (255.0, 808.0, 2, 0)]; TREES = {}; SKILTE = []
def bil(k, x, y, hd): return (x, y, math.radians(hd), 8611 + 977 * k)                                   # heading in degrees
CARS = [bil(554, 281.4, 767.0, 15), bil(555, 268.1, 771.0, 12), bil(556, 270.4, 769.4, 5) if 0 else bil(556, 274.6, 797.6, 15), bil(557, 258.4, 775.8, 275), bil(558, 252.1, 775.9, 275)]
KLASSE = {34941575: 2, 34941576000: 17, 229937118: 17}
# the asphalt of the turning place: strips side by side along the curved kerb (type 9: asphalt without worn edges), stopping where the road itself begins
VKANT = LineString([(248.0, 780.3), (254.9, 780.95), (260.8, 782.0), (265.2, 784.4), (267.9, 787.6), (269.6, 791.0), (274.6, 804.8)])
VPL = Polygon([(248.3, 774.6), (264.0, 774.65), (272.9, 774.0), (281.9, 776.0), (281.7, 781.6), (280.1, 786.5), (279.4, 796.5), (271.7, 796.8), (269.6, 791.0), (267.9, 787.6), (265.2, 784.4), (260.8, 782.0), (254.9, 780.95), (248.0, 780.3)]).buffer(.05).difference(LineString([rv(s, 1.2) for s in led(20, 66)]).buffer(2.5))
ASFB = [list(g.coords) for k in range(13) for d in [VKANT.offset_curve(-(.82 + 1.5 * k), join_style=2, mitre_limit=2).intersection(VPL)] for g in getattr(d, 'geoms', [d]) if g.geom_type == 'LineString' and g.length > 1.2]
STRIBER = [*[(9, b_, 1.7) for b_ in ASFB],
           (7, [(272.9, 773.35), (264.0, 774.0), (248.5, 773.9)], 1.2), (7, [(248.0, 782.0), (254.6, 782.55), (259.5, 783.5), (263.2, 785.3), (266.0, 788.0), (268.6, 792.0), (270.6, 797.5)], 1.7) if 0 else (7, [(248.0, 780.95), (254.7, 781.6), (260.4, 782.6), (264.6, 784.9), (267.2, 787.9), (268.9, 791.3), (271.0, 797.0)], 1.25), (7, [(282.4, 781.9), (280.8, 786.6), (280.1, 796.5)], 1.3),
           (3, [(272.9, 774.0), (264.0, 774.65), (248.5, 774.55)], .15), (3, [(248.0, 780.3), (254.9, 780.95), (260.8, 782.0), (265.2, 784.4), (267.9, 787.6), (269.6, 791.0), (271.7, 796.8)], .15), (3, [(281.7, 781.6), (280.1, 786.5), (279.4, 796.5)], .15)]
OSM = (615804039, 615805580, 615805583, 615806851, 615806900, 615807196, 615807242, 615807898, 615806605); CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
def PL(*P): return Polygon(P).buffer(0)
LAWNS = [PL((257, 784), (263, 787), (267.4, 793.5), (270.5, 801), (268.0, 812), (250, 812), (246, 784)), PL(rv(39.5, 6.4), rv(48, 6.4), rv(56, 6.4), (281.3, 788), (280.6, 799), (286, 799), (297, 792), (302, 777)), PL((313, 756), *baand(20.9, 36.5, -3.8), (296, 760), (300, 742), (313.5, 741)), PL((295, 767), (286.3, 769.8), (286, 766), (294, 763.5)), PL((280.5, 770.9), (275, 771.8), (274, 757), (279, 757)), PL((265.2, 773.3), (249, 773.5), (246, 760), (254, 760)), PL((332, 764.2), (319, 764.4), rv(33.5, 7.0), (309, 776), (317, 784), (331, 784)), PL((287, 790), (302, 782), (308, 795), (290, 800))]
GUS = (118, 104, 88)
PAVED = [(PL((262, 778), (272, 774.6), (281.5, 777.5), (281.2, 781.5), (279.6, 787), (279.0, 797), (272, 797), (269.2, 791), (267.4, 787.4), (264.5, 784.2)), ASF), (PL((270.9, 796.4), (280.3, 796.2), (279.5, 798.0), (276.9, 800.5), (275.5, 803.5), (269.5, 802)), GUS), (PL((286.2, 769.6), (281.0, 770.9), (279.1, 764.5), (283.4, 763.5)), GRS), (PL((291.0, 768.3), (289.3, 768.8), (288.3, 764.6), (289.8, 764.2)), FLI), (PL((274.7, 772.4), (265.3, 773.4), (264.6, 768.9), (268.8, 766.5), (272.2, 766.2)), GRS), (PL(rv(33.8, 6.0), rv(39.6, 6.0), (299.0, 778.5), (303, 785), (308.5, 784), (308.2, 774)), KIE), (PL((315, 753.2), (313.2, 748.8), (309.2, 749.8), (298, 750.5), (300, 754), (305, 752), (308, 756)), GRS), (PL((248.8, 774.8), (248.4, 781.0), (239.0, 781.0), (241.0, 772.0)), ASF)]
EGNE = Polygon([rv(s, 9) for s in led(12, 86)] + [rv(s, -9) for s in led(12, 86)][::-1]).buffer(0).union(Polygon([(268, 776), (284, 776), (283, 800), (269, 800)]))
FORTOV = ((4.3, 6.1), (-1.9, -3.7))
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
fri(HOUSES, rv, A0, 58.0, ((4.3, 6.1),), led, .4); [fri(HOUSES, rv, A0, A1, ((-1.9, -3.7),), led, .8) for _ in (0, 1)]        # twice: no. 1's boulder wall stands right at the edge
