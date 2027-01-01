# Nørre Boulevard, west side from Engboulevarden to Vestensborg Alle: the park with the skate ground, the toilet hut, the bridge over Tingsted Å, and nos. 3-37.
# Seen on Street View October 2025. Guessed: backs, back gardens, most side windows, nos. 9, 11 and 19 behind their hedges, the exact shapes of the skate ramps.
# vp(s, o): metres from the roundabout at Engboulevarden northwards along the OLD OSM line, o > 0 = WEST. The centre line itself was moved .65 m east in by_osm.json. The gardens really lie .5-1 m above the road; here the ground is flat and the plinths are taller.
import engboul4, sys, types
globals().update({k: v for k, v in vars(engboul4).items() if not k.startswith('__')})
JJ = sys.modules['jesjessen']; TV1 = sys.modules['tvaer']; NO = sys.modules['noerre']; E3 = sys.modules['engboul3']; TE = sys.modules['tesdorpf']
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(108); N = 'Nørre Boulevard '
V = [(290.7, 232.5), (299.5, 263), (304, 281), (309.7, 305.9), (318.1, 345.2), (324.5, 374.7), (332.8, 426.3), (336.6, 451.1), (343.7, 522.1), (349.2, 595.4), (349.9, 672.6), (350.1, 696), (346.3, 753.6), (344.6, 797.9), (335.9, 876.8), (331.1, 919.9), (312.3, 1094), (306, 1129.2)]
vp, VS = sys.modules['engboul'].spor(V); pt = vp
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kv kl _P M skab lygte'); _om(TV1, 'hm'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx silh karnap busk plader sten_ bed'); _om(sys.modules['engboul2'], 'hoejre lister'); _om(sys.modules['solvej'], '_bil')
_om(E3, 'ccw rund rundvin pylon mod kube baenk sten paddehat staak lampe lw frit konsol'); _om(TE, 'liste brev'); halvvalm = sys.modules['gedservej'].halvvalm
STRIBER = []; BUND[0] = (.42, .41, .38)
def led(s0, s1): return [s0] + [v for v in VS if s0 + .6 < v < s1 - .6] + [s1]
def hek(n, s0, s1, o, z, w=.9, c=(.050, .085, .024), seed=1):                            # hedge along the road, its face at o
    d = o + (w / 2 if o > 0 else -w / 2); P = led(s0, s1); [hk(N + n + (' %d' % i if i else ''), vp(a, d), vp(b_, d), w, z, c, seed + 7 * i) for i, (a, b_) in enumerate(zip(P, P[1:]))]
def tvhek(n, s, o0, o1, z, w=.8, c=(.050, .085, .024), seed=1): hk(N + n, vp(s, o0), vp(s, o1), w, z, c, seed)   # hedge square to the road
def kant(n, s0, s1, o, z, c, w=.35, top=None):                                            # low wall along the road, face at o
    h = ny(N + n); P = led(s0, s1); g = 1 if o > 0 else -1; h.parts = []
    for a, b_ in zip(P, P[1:]): R = [vp(a, o), vp(b_, o), vp(b_, o + g * w), vp(a, o + g * w)]; h.block(ccw(R), 0, z, c, top or c); h.parts.append(Polygon(ccw(R)))
    slut(h)
def pille(n, s, o, w, z, c, top, tz=.1):                                                  # brick or stone pier with a cap
    h = ny(N + n); kl(h, s - w / 2, s + w / 2, o - w / 2, o + w / 2, 0, z, c); kl(h, s - w / 2 - .06, s + w / 2 + .06, o - w / 2 - .06, o + w / 2 + .06, z, z + tz, top); h.parts = [Point(vp(s, o)).buffer(w / 2)]; slut(h)
def hv(n, s0, s1, o, D, e, c): return hm(n, vp(s0, o), vp(s1, o), D, e, c)                # house on the west side: x = s - s0
def vd(f, s0, X, fr=W):                                                                   # windows given in metres along the road
    for v in X: a, b_, z0, z1, nx, nz = v; win(f, a - s0, b_ - s0, z0, z1, nx, nz, fr)
def rundt(F, zs, fr=W, w=1.1, bag=True):                                                  # guessed windows on sides and back
    f, r, b, l = F
    for y in (r, l): [win(y, x - w / 2, x + w / 2, z, z + 1.3, 2, 2, fr) for x in (y.L * .3, y.L * .7) for z in zs]
    if bag: [win(b, x - .6, x + .6, z, z + 1.35, 2, 2, fr) for x in (b.L * .25, b.L * .72) for z in zs]
def sok(F, z, c=(.30, .295, .28)): [y.rect(0, y.L, 0, z, c, .03) for y in F]
def trin(h, f, x, w, z, c, n=None, gel=None, ud=0):                                       # steps up to a door
    n = n or max(2, round(z / .18)); [f.box(x - w / 2, x + w / 2, 0, z * (n - i) / n, c, .9 + .27 * i, 0) for i in range(n)]; d = .9 + .27 * (n - 1)
    if gel: [railing(h, f.p(x + s * w / 2, 0, .05)[:2], f.p(x + s * w / 2, 0, .9)[:2], z, z + .95, gel, .15) for s in (-1, 1)]
    h.parts.append(Polygon([f.p(x - w / 2, 0, 0)[:2], f.p(x + w / 2, 0, 0)[:2], f.p(x + w / 2, 0, d)[:2], f.p(x - w / 2, 0, d)[:2]]))
def kv_(f, X, z0=.6, z1=1.1, fr=W): [f.window((a + b_) / 2, z0, z1, b_ - a, 2, 1, fr, .06, .05) for a, b_ in X]      # cellar windows
def port(f, x, w, z, c, o=.05): f.rect(x - w / 2, x + w / 2, .05, z, c, o); [f.rect(x - w / 2, x + w / 2, z * i / 5, z * i / 5 + .02, tuple(.72 * v for v in c[:3]), o + .012) for i in range(1, 5)]      # garage door
RB, RBR, RB2, ROED = B(.270, .095, .055), B(.215, .085, .055), B(.310, .115, .065), (.300, .090, .045)
BRT, GRTG, CREME, GUL, GRA, SNE, STENC = (.190, .085, .055), (.110, .125, .145), (.66, .60, .46), (.64, .57, .36), (.34, .345, .34), (.70, .70, .68), (.270, .262, .245)
HK1, HK2, HK3 = (.050, .085, .024), (.040, .075, .022), (.085, .095, .028)

# ---- the park between Engboulevarden and the river: toilet hut, boulders, skate ground with ramps, grass mound
TRB = (.090, .082, .074); h, q, L, F = hv('1, toiletbygningen i parken', 48.6, 53.5, 8.9, 3.1, 2.45, TRB); h.name = 'Toiletbygningen ved Nørre Boulevard'; f, r, b, l = F; sadel(h, q, 0, L, 0, 3.1, 2.45, .75, (.33, .345, .355), 's', TRB, .25)
for y in F: [y.rect(i * .16, i * .16 + .02, 0, 2.45, (.045, .042, .04), .012) for i in range(1, int(y.L / .16) + 1)]
doer(f, 1.2, .05, 2.1, .95, (.16, .165, .16), .04); doer(f, 3.4, .05, 2.1, .95, (.16, .165, .16), .04); f.label(2.3, 1.75, .5, .35, .05, 'WC', '#ffffff', '#20406a'); slut(h, ('Toilet', 'service', 'toilets', vp(51, 7.6)))
[sten('parkens kampesten ved vejen %d' % i, vp(s, 9.2 + .25 * (i % 3)), 1.0 + .22 * (i % 3), .62 + .08 * (i % 2), STC, 16310 + i) for i, s in enumerate([20, 23.4, 27, 30.4, 34, 37.6, 41, 44.6] + [71, 74.5, 78, 82, 85.5, 89, 93, 97])]
SC = vp(75, 24.5); CNT = (.36, .355, .34); h = ny('Skaterpladsen ved Nørre Boulevard'); K_ = [(SC[0] + 10 * math.cos(math.pi * i / 16), SC[1] + 10 * math.sin(math.pi * i / 16)) for i in range(32)]; h.lid(K_, .05, CNT, True); h.parts = [Point(SC).buffer(.05)]; slut(h)
def rampe(i, s, o, w, l, z, top, ns=True):                                                # wedge up, flat top, wedge down
    h = ny('Skaterpladsens rampe %d' % i); P = (lambda u, v: vp(s + u, o + v)) if ns else (lambda u, v: vp(s + v, o + u)); G = (.40, .395, .38); M_ = l / 2; t = top / 2; h.parts = []
    for s_ in (-1, 1): R = [(*P(s_ * M_, -w / 2), .06), (*P(s_ * M_, w / 2), .06), (*P(s_ * t, w / 2), z), (*P(s_ * t, -w / 2), z)]; h.quad(R, G); h.quad(R[::-1], G)
    R = [(*P(-t, -w / 2), z), (*P(t, -w / 2), z), (*P(t, w / 2), z), (*P(-t, w / 2), z)]; h.quad(R, G); h.quad(R[::-1], G)
    for v in (-w / 2, w / 2): R = [(*P(-M_, v), .05), (*P(M_, v), .05), (*P(t, v), z), (*P(-t, v), z)]; h.quad(R, (.28, .275, .265)); h.quad(R[::-1], (.28, .275, .265))
    h.parts = [Polygon([P(-t - .5, -w / 2), P(t + .5, -w / 2), P(t + .5, w / 2), P(-t - .5, w / 2)]).buffer(0)]; slut(h)
rampe(1, 75, 24.5, 2.6, 5.4, .75, 1.6); rampe(2, 69.5, 27.5, 3.2, 3.6, 1.0, .9, False); rampe(3, 80.5, 21.0, 2.4, 3.4, .45, 1.8, False)
h = ny('Græshøjen ved skaterpladsen'); GC_ = (.085, .125, .040); hc = vp(97.5, 23.5); R0 = [[(hc[0] + a * math.cos(math.pi * i / 10), hc[1] + b_ * math.sin(math.pi * i / 10)) for i in range(20)] for a, b_ in ((11.5, 7.0), (8.6, 5.0), (5.4, 3.0), (2.0, 1.1))]
for (A_, za), (B2, zb) in zip([(R0[0], .03), (R0[1], .75), (R0[2], 1.35)], [(R0[1], .75), (R0[2], 1.35), (R0[3], 1.6)]): [h.slope([(*A_[i], za), (*A_[(i + 1) % 20], za), (*B2[(i + 1) % 20], zb), (*B2[i], zb)], GC_) for i in range(20)]
h.lid(R0[3], 1.6, GC_, True); h.parts = [Polygon(R0[1])]; slut(h)

# ---- the bridge over Tingsted Å: granite piers with tube railings
GRN_, ROR = (.345, .335, .32), (.42, .43, .435)
for k, o in enumerate((8.1, -8.9)):
    for j, s in enumerate((103.9, 112.6)):
        h = ny('Broen over Tingsted Å, granitpille %d' % (2 * k + j + 1)); kl(h, s - .48, s + .48, o - .48, o + .48, 0, 1.95, GRN_); kl(h, s - .53, s + .53, o - .53, o + .53, 1.95, 2.1, tuple(.9 * v for v in GRN_)); [[kl(h, s - .49, s + .49, o - .49, o + .49, z, z + .025, (.20, .195, .185))] for z in (.55, 1.0, 1.45)]; h.parts = [Point(vp(s, o)).buffer(.42)]; slut(h)
    h = ny('Broen over Tingsted Å, rækværk %d' % (k + 1)); h.parts = []
    for s0, s1, z in ((104.4, 112.1, 1.23), (113.1, 117.5, 1.0)) + (((97.5, 103.4, 1.0),) if k == 0 else ()):
        a, b_ = vp(s0, o), vp(s1, o); h.parts.append(LineString([a, b_]).buffer(.05)); m = max(2, round((s1 - s0) / 1.9)); [O4.ror(h, vp(s0 + (s1 - s0) * i / m, o), .035, 0, z, ROR, 6) for i in range(m + 1)]
        for zz in (z, z * .68, z * .36): d = mod(a, b_); n_ = (-d[1] * .028, d[0] * .028); h.block(ccw([(a[0] + n_[0], a[1] + n_[1]), (b_[0] + n_[0], b_[1] + n_[1]), (b_[0] - n_[0], b_[1] - n_[1]), (a[0] - n_[0], a[1] - n_[1])]), zz - .055, zz, ROR)
    slut(h)

# ---- no. 3: red-brown brick gable with a white bay
h, q, L, F = hv('3', 126.3, 135.1, 14.6, 10, 5.2, RBR); f, r, b, l = F; sadel(h, q, 0, L, 0, 10, 5.2, 5.15, BRT, 'd', RBR, .25, HVB_); sok(F, 1.3); rundt(F, (2.5,))
karnap(h, f, 1.1, 3.75, .75, 4.85, W, (.12, .125, .13), [(2.6, 4.3)], 3, 2, RBR, 2.45); vd(f, 126.3, [(128.8, 129.8, 5.7, 7.1, 2, 2), (131.4, 132.5, 5.7, 7.1, 2, 2), (130.2, 131.1, 8.05, 8.9, 2, 1), (131.4, 132.5, 2.6, 4.25, 2, 2)]); [f.box(-.02, .34 if i % 2 else .22, i * .42, i * .42 + .38, (.42, .40, .36), .05, 0) for i in range(12)]; kv_(f, [(5.2, 6.2)])
gkv(h, l, 5.0, 5.3, 2.0, 1.6, .9, 3.0, RBR, BRT, 1.2, 5.6, 6.7, 2, 2, -.3); skorst(h, f, 5.0, 6.0, 9.2, 11.0, RBR, .65); slut(h)
# ---- no. 5: red mansard with white dormers, garage in the plinth
h, q, L, F = hv('5', 138.5, 148.5, 14.4, 9, 5.15, RB); f, r, b, l = F; mansard(h, q, 0, L, 0, 9, 5.15, .65, 2.25, 2.7, ROED); sok(F, .5); rundt(F, (2.5,)); rende(f, 5.15)
[kvist(h, f, x, 5.35, 1.5, 1.95, 1.3, W, ROED, -.05) for x in (2.5, 6.8)]; vd(f, 138.5, [(140, 142.1, 2.44, 4.15, 4, 3), (144.5, 146.1, 2.44, 4.03, 3, 3)]); f.rect(1.3, 3.7, 0, 1.25, W, .05); [f.rect(1.3, 3.7, z, z + .02, (.45, .45, .44), .06) for z in (.3, .6, .9)]; kv_(f, [(6.2, 7.3)]); skorst(h, f, 5.2, 4.5, 9.2, 10.9, RB, .7); slut(h)
# ---- no. 7: brick with black half-timber in the gable
h, q, L, F = hv('7', 151.0, 159.3, 14.4, 11, 4.7, RBR); f, r, b, l = F; SOT = (.030, .029, .028); sadel(h, q, 0, L, 0, 11, 4.7, 6.4, BRT, 'd', RBR, .3, SOT); sok(F, 1.15); rundt(F, (2.3,)); hw = lambda z: (11.1 - z) / 6.4 * L / 2; c0 = L / 2
f.poly([(c0 - hw(7.5), 7.5), (c0 + hw(7.5), 7.5), (c0, 11.05)], (.56, .52, .44), .02); [f.rect(c0 - hw(z), c0 + hw(z), z - .09, z + .09, SOT, .04) for z in (7.5, 9.35)]; [f.rect(c0 + u - .07, c0 + u + .07, 7.5, min(9.35, 11.1 - abs(u) * 6.4 / c0 - .15), SOT, .045) for u in (-1.7, -.95, 0, .95, 1.7)]
doer(f, 2.4, 1.4, 3.5, 1.0, W, .05, True); trin(h, f, 2.4, 1.5, 1.35, GRA, 7, SOT); vd(f, 151, [(155.3, 157.4, 2.13, 3.93, 4, 3), (155.5, 156.5, 5.4, 6.55, 2, 2), (152.8, 153.8, 5.4, 6.55, 2, 2), (154.6, 155.3, 8.3, 9.0, 2, 1)]); kv_(f, [(4.3, 6.3)]); skorst(h, f, 5.6, 6.5, 9.0, 11.6, RBR, .7); slut(h)
# ---- no. 9: low brick bungalow behind its hedge
h, q, L, F = hv('9', 165.7, 176.3, 16.5, 10, 2.65, RB); f, r, b, l = F; sadel(h, q, 0, L, 0, 10, 2.65, 2.9, RT, 's', RB, .45); rende(f, 2.65); rundt(F, (1.0,)); vd(f, 165.7, [(168, 169.1, 1.25, 2.2, 2, 1), (171.6, 174.5, 1.05, 2.2, 3, 1)]); doer(f, 4.7, .15, 2.25, 1.0, (.22, .11, .05), .05, True); skorst(h, f, 6.8, 5, 5.0, 6.3, RB, .6); slut(h)
# ---- no. 11: tall brick villa with a dark glazed pyramid roof, askew on the corner of Thorsensvej
h, q, L, F = hm('11', vp(183.7, 27.2), vp(193.7, 23.4), 13, 6.5, RB); f, r, b, l = F; valm(h, q, 0, L, 0, 13, 6.5, 6.5, GRTG, .4); sok(F, 1.0); rundt(F, (2.1, 4.9)); rende(f, 6.5)
K_ = frontgavl(h, q, 7.2, 10.1, -.12, 4, 6.9, 1.9, RB, GRTG, HVB_); g = K_[0]; rundvin(g, 1.45, 6.3, .5); win(g, .7, 2.2, 2.2, 3.9, 3, 2, W); [win(f, a, a + 1.3, z, z + 1.6, 2, 2, W) for a in (1.2, 4.4) for z in (2.2, 4.7)]; doer(r, 3.0, 1.0, 3.2, 1.1, (.20, .10, .05), .06, True); skorst(h, f, 5.4, 6.5, 12.0, 14.2, RB, .9); slut(h)
# ---- no. 15: brick villa with red mansard and two big chimneys on the other corner
h, q, L, F = hm('15', vp(232.1, 18.6), vp(241.7, 23.7), 9.5, 4.7, RB); f, r, b, l = F; mansard(h, q, 0, L, 0, 9.5, 4.7, .7, 2.2, 4.1, ROED); sok(F, .9); rundt(F, (2.4,)); rende(f, 4.7)
[kvist(h, f, x, 4.9, 1.5, 1.85, 1.3, W, ROED, -.05) for x in (4.9, 8.6)]; [win(f, a, b_, 2.4, 4.15, 3, 2, W) for a, b_ in ((4.0, 5.8), (7.8, 9.5))]; [kvist(h, r, x, 4.9, 1.5, 1.85, 1.3, W, ROED, -.05) for x in (3.0, 6.6)]
k_ = mur(h, q, .4, 3.0, -1.3, .1, 0, 5.3, RB); h.parts.append(Polygon([q(.4, -1.3), q(3.0, -1.3), q(3.0, .1), q(.4, .1)])); fladt(h, k_, 5.4, W); win(k_[0], .5, 2.1, 2.4, 4.15, 3, 2, W); f.box(6.35, 7.25, 0, 8.6, RB, .42, -1.5); f.box(6.28, 7.32, 8.6, 8.75, (.40, .38, .34), .48, -1.56)
skorst(h, f, 3.6, 5.5, 9.5, 12.2, RB, .9); O4.ror(h, f.p(5.6, 0, -4.75)[:2], .03, 10.9, 12.3, SOT, 6); slut(h)
h, q, L, F = hv('15, carport', 240.8, 244.9, 10.4, 5.4, 2.25, W); h.parts.clear(); [y.rect(.25, y.L - .25, .0, 2.1, (.16, .15, .14), .02) for y in F[:1]]; sadel(h, q, 0, L, 0, 5.4, 2.25, 1.35, RT, 'd', W, .3, W); h.parts = [Polygon([q(0, .3), q(L, .3), q(L, 5.4), q(0, 5.4)])]; slut(h)
# ---- no. 17: cream with a white-framed gablet
h, q, L, F = hm('17', vp(246.9, 15.4), vp(258, 14.6), 9, 4.75, CREME); f, r, b, l = F; sadel(h, q, 0, L, 0, 9, 4.75, 5.05, RT, 's', CREME, .3, HVB_); rende(f, 4.75); sok(F, .85, (.20, .20, .195)); rundt(F, (2.5,)); K_ = frontgavl(h, q, .8, 4.9, -.1, 4.6, 5.9, 2.9, CREME, RT, W); g = K_[0]
g.rect(0, g.L, 0, .85, (.20, .20, .195), .03); [y.rect(0, y.L, 4.5, 4.65, W, .04) for y in (f, g)]; win(g, 1.5, 2.8, 2.5, 3.94, 2, 2, W); win(g, 1.5, 2.7, 5.2, 6.2, 2, 2, W); vd(f, 246.9, [(253, 255, 2.5, 3.94, 3, 2)]); kv_(f, [(6.8, 8.5)], .84, 1.4); kvist(h, f, 7.5, 5.55, 1.9, 1.85, 2.6, W, RT, -.35, 3)
doer(f, 9.9, 1.2, 3.3, .95, (.10, .16, .12), .05, True); trin(h, f, 9.9, 1.4, 1.15, GRA); skorst(h, f, 6.1, 4.5, 9.2, 10.9, RB, .7); slut(h)
# ---- nos. 19 and 21: two half-hipped gables, pale yellow and white, with low link buildings behind
for n, s0, s1, o, e, zh, pk, c, D in (('19', 261.9, 271.4, 14.2, 3.8, 7.15, 11.0, GUL, 9.0), ('21', 279.0, 288.6, 13.6, 4.3, 7.85, 11.5, SNE, 9.4)):
    h, q, L, F = hv(n, s0, s1, o, D, e, c); f, r, b, l = F; halvvalm(h, F, e, zh, pk, RT, c, .25, W); rundt(F, (2.4,))
    if n == '19': sok(F, .7); vd(f, s0, [(264.4, 266.1, 5.0, 6.25, 3, 2), (267.4, 269.1, 5.0, 6.25, 3, 2), (264.0, 266.0, 2.0, 3.4, 3, 2), (267.4, 269.4, 2.0, 3.4, 3, 2)]); skorst(h, f, 4.7, 5, 10.2, 11.7, RB, .65)
    else: sok(F, .9, (.045, .045, .047)); vd(f, s0, [(282.1, 283.8, 5.8, 7.06, 3, 2), (284.6, 286.4, 5.8, 7.06, 3, 2), (281.1, 283.3, 2.74, 4.12, 4, 2), (285.3, 287.5, 2.74, 4.12, 4, 2)]); kv_(f, [(2.3, 4.0), (6.4, 8.1)], 1.03, 1.54); skorst(h, f, 6.5, 4, 10.0, 12.0, RB, .65)
    slut(h)
h, q, L, F = hv('19-21, mellembygningen', 268.0, 281.0, 23.6, 9, 3.0, SNE); f = F[0]; fladt(h, F, 3.1, W); doer(f, 4.0, .1, 2.3, 1.0, GRA, .05, True); [win(f, a, a + 1.6, 1.0, 2.3, 2, 2, W) for a in (1.2, 5.8, 8.4)]; slut(h)
# ---- no. 23: wide white bungalow under blue-grey slate, green door up a white stair
h, q, L, F = hv('23', 314.0, 328.5, 13.0, 11, 4.5, SNE); f, r, b, l = F; valm(h, q, 0, L, 0, 11, 4.5, 2.7, (.130, .150, .175), .5); sok(F, 1.5, (.44, .44, .43)); rundt(F, (2.6,)); rende(f, 4.5)
vd(f, 314, [(314.8, 315.9, 2.7, 3.93, 2, 1), (317.2, 319.4, 2.7, 3.93, 3, 1), (321.1, 322.7, 2.7, 3.93, 2, 1), (325.9, 327.9, 2.7, 3.93, 3, 1)]); doer(f, 10.45, 1.9, 3.93, .95, (.060, .150, .090), .05, True); f.box(9.6, 12.6, 1.72, 1.9, W, 1.35, 0); [railing(h, f.p(a, 0, u)[:2], f.p(b_, 0, v)[:2], 1.9, 2.8, W, .14) for a, u, b_, v in ((10.9, 1.3, 12.6, 1.3), (12.6, 1.3, 12.6, .05), (9.6, .05, 9.6, 1.3))]
[f.box(9.7, 10.85, 0, 1.72 * (8 - i) / 8, W, 1.35 + .28 * (i + 1), 1.3) for i in range(8)]; f.box(9.5, 11.5, 4.05, 4.17, (.20, .21, .22), 1.3, 0); f.rect(11.8, 13.9, .15, 1.5, W, .05); [f.rect(11.8, 13.9, z, z + .02, (.45, .45, .44), .06) for z in (.5, .85, 1.18)]; kv_(f, [(3.4, 4.9), (7.2, 8.5)], .7, 1.2); h.parts.append(Polygon([f.p(9.6, 0, 0)[:2], f.p(12.6, 0, 0)[:2], f.p(12.6, 0, 1.35)[:2], f.p(9.6, 0, 1.35)[:2]]))
skorst(h, f, 6.2, 5.0, 6.4, 8.1, SNE, .7); lys(h, f, 3.6, 4.5, 2.7, 5.5, .4); slut(h)
# ---- no. 25: brick with a pedimented front between mansard sides
h, q, L, F = hv('25', 334.2, 343.8, 14.0, 10, 4.9, RB); f, r, b, l = F; mansard(h, q, 0, L, 0, 10, 4.9, .7, 2.15, 3.9, BRT); sok(F, .9); rundt(F, (2.3,)); rende(f, 4.9); K_ = frontgavl(h, q, 3.2, 8.0, -.35, 4.5, 7.35, 2.35, RB, BRT, W); g = K_[0]
g.rect(0, g.L, 0, .9, (.30, .295, .28), .03); g.box(-.1, g.L + .1, 7.2, 7.4, W, .15, 0); rundvin(g, 2.4, 8.3, .36); [win(g, a, a + 1.1, z0, z1, 2, 2, W) for a in (.7, 3.0) for z0, z1 in ((5.35, 6.6), (2.14, 3.8))]; vd(f, 334.2, [(335.9, 336.9, 2.14, 3.8, 2, 2), (342.6, 343.5, 2.14, 3.8, 2, 2)])
doer(l, 7.0, .9, 3.0, 1.0, (.18, .09, .05), .05, True); trin(h, l, 7.0, 1.5, .85, GRA); skorst(h, f, 5.5, 6.0, 10.2, 11.9, RB, .7); slut(h)
# ---- no. 27: brick bungalow with a wooden door, white arched dormer; black shed and garage between it and no. 29
h, q, L, F = hv('27', 351.5, 361.0, 13.9, 7.5, 4.36, RB2); f, r, b, l = F; valm(h, q, 0, L, 0, 7.5, 4.36, 4.35, ROED, .3, 1.6); sok(F, .9); rundt(F, (2.3,)); rende(f, 4.36); vd(f, 351.5, [(353.0, 354.5, 2.26, 3.84, 3, 2), (359.1, 360.5, 2.26, 3.84, 3, 2)])
doer(f, 5.3, 1.47, 3.93, 1.1, (.24, .115, .045), .05, True); [f.box(5.3 + s * .88 - .22, 5.3 + s * .88 + .22, 1.3 + i * .36, 1.52 + i * .36, RBR, .06, 0) for s in (-1, 1) for i in range(8)]; trin(h, f, 5.3, 2.2, 1.4, GRA, 7); gkv(h, f, 5.5, 4.6, 1.7, 1.75, .35, 2.4, W, ROED, 1.15, 5.07, 6.3, 2, 2, -.25); kv_(f, [(1.4, 2.8), (7.7, 8.9)], .6, 1.05); skorst(h, f, 6.0, 4.6, 7.6, 9.6, RB2, .65); slut(h)
h, q, L, F = hv('27, sort bræddehus', 361.1, 363.6, 18.0, 5, 3.9, SOT); fladt(h, F, 3.95, SOT); doer(F[0], 1.2, .2, 2.3, .95, GRA, .05); [F[0].rect(i * .18, i * .18 + .02, 0, 3.8, (.055, .054, .052), .012) for i in range(1, 14)]; slut(h); h, q, L, F = hv('27, garage', 363.7, 368.8, 22.0, 6, 2.9, RB2); fladt(h, F, 2.95, W); port(F[0], 3.5, 2.6, 2.2, W); slut(h)
# ---- no. 29: half-hipped brick gable with a white bay
h, q, L, F = hv('29', 372.8, 380.9, 14.7, 9, 4.87, RB); f, r, b, l = F; halvvalm(h, F, 4.87, 7.3, 10.0, RT, RB, .25, W); sok(F, 1.0); rundt(F, (2.4,)); karnap(h, f, 3.7, 6.8, .7, 4.55, W, (.30, .31, .32), [(2.5, 4.1)], 3, 2, RB, 2.35); vd(f, 372.8, [(374.05, 375.35, 2.5, 4.24, 2, 2), (375.9, 377.5, 5.5, 6.7, 3, 2)]); kv_(f, [(1.3, 2.5)], .6, 1.2)
l.box(5.8, 7.6, 0, 3.6, RB, .9, 0); bue(l, 6.7, .3, 3.1, 1.1, (.05, .045, .042), .55, .93); skorst(h, f, 4.3, 5.2, 9.0, 11.0, RB, .7); slut(h)
# ---- no. 31: two-storey brick box, tiled skirts at the sides, tall pyramid roof
h, q, L, F = sys.modules['oesterbrogade4'].kasse(N + '31', vp(382.6, 14.0), vp(392.4, 14.0), 10, RB, ROED, BRT, 5.1, 7.5, 12.9, .95, W); f, r, b, l = F; sok(F, 1.5, CREME); rundt(F, (2.4,)); vd(f, 382.6, [(385.3, 387.0, 2.21, 3.95, 3, 2), (388.7, 390.4, 2.21, 3.95, 3, 2), (385.3, 387.0, 5.31, 6.66, 3, 2), (388.7, 390.4, 5.31, 6.66, 3, 2)]); kv_(f, [(2.9, 4.1), (6.3, 7.5)], .6, 1.1)
doer(r, 4.5, 1.3, 3.4, 1.0, (.13, .06, .03), .05, True); trin(h, r, 4.5, 1.5, 1.25, GRA); skorst(h, f, 5.5, 5.0, 11.8, 14.0, RB, .8); slut(h)
# ---- no. 33: white gable, dark green bargeboards, orange tiles with solar panels to the south, two low white wings
MGR = (.045, .075, .060); h, q, L, F = hv('33', 397.6, 405.8, 14.0, 9, 4.7, SNE); f, r, b, l = F; sadel(h, q, 0, L, 0, 9, 4.7, 5.66, OTG, 'd', SNE, .45, MGR); sok(F, .9, (.20, .20, .2)); rundt(F, (2.4,), MGR); vd(f, 397.6, [(400.85, 402.45, 5.47, 6.57, 3, 1), (403.0, 404.0, 3.14, 4.06, 2, 1)], MGR); rundvin(f, L / 2, 8.3, .28, MGR)
karnap(h, f, 1.8, 4.1, .6, 4.1, MGR, (.24, .36, .31), [(2.3, 3.95)], 3, 2, SNE, 2.15, MGR); kx = 5.66 / (L / 2)
for i in range(5):
    for j in range(2): P = lambda u, v: l.p(u, 4.7 + kx * v + .09, -v); a, b_, c, d = .7 + i * 1.5, 2.1 + i * 1.5, .5 + j * 1.25, 1.68 + j * 1.25; h.quad([P(a, c), P(b_, c), P(b_, d), P(a, d)], (.022, .030, .060)); h.quad([P(a + .68, c), P(a + .71, c), P(a + .71, d), P(a + .68, d)], (.16, .17, .2))
skorst(h, f, 5.1, 4.6, 8.9, 10.7, RB, .7); slut(h); h, q, L, F = hv('33, det lave anneks mod syd', 394.7, 397.55, 15.0, 6, 3.3, SNE); fladt(h, F, 3.4, W); win(F[0], .5, 2.3, .95, 2.6, 3, 1, MGR); slut(h)
h, q, L, F = hv('33, udestuen', 405.9, 409.2, 15.2, 5, 2.9, SNE); fladt(h, F, 3.0, W); F[0].window(1.6, .15, 2.6, 2.9, 3, 1, W, .08, .04); slut(h)
# ---- nos. 35 and 37: double house with two gables and white bays
h, q, L, F = hv('35-37', 412.6, 431.7, 14.1, 8.7, 4.65, RB); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.7, 4.65, 4.0, OTG, 's', RB, .2); sok(F, .9); rundt(F, (2.3,)); rende(f, 4.65); [win(y, 3.7, 5.0, 5.4, 6.5, 2, 2, W) for y in (r, l)]
for a, b_, n in ((1.0, 7.8, '35'), (10.4, 17.1, '37')):
    K_ = frontgavl(h, q, a, b_, -.15, 4.3, 4.65, 5.0, RB, OTG, W); g = K_[0]; c = g.L / 2; g.rect(0, g.L, 0, .9, (.30, .295, .28), .03); win(g, c - .8, c + .8, 5.46, 6.5, 3, 2, W); karnap(h, g, c - 1.2, c + 1.2, .6, 4.0, W, OTG, [(2.27, 3.75)], 3, 2, RB, 2.12); [g.rect(c - .1 + u, c + .1 + u, z, z + .2, (.05, .03, .025), .03) for u, z in ((0, 7.5), (0, 7.85), (-.3, 7.5), (.3, 7.5))]; kv_(g, [(c - .6, c + .6)], .3, .75)
doer(f, 8.2, .95, 3.0, .85, (.13, .05, .03), .05, True); doer(f, 9.95, .95, 3.0, .75, (.13, .05, .03), .05, True); trin(h, f, 9.05, 3.0, .9, GRA); [f.window(x, 2.2, 3.1, .5, 1, 1, W, .06, .05) for x in (7.95 - .5, 9.1)]; skorst(h, f, 9.1, 4.35, 8.2, 9.9, RB, .75); [lys(h, f, x, 4.65, 4.0, 4.35, .25) for x in (9.1, 18.3)]; gkv(h, l, 4.4, 5.0, 2.0, 1.5, .8, 2.6, RB, OTG, 1.3, 5.3, 6.4, 2, 2, -.4); slut(h)
h = ny(N + '37, garager'); q = Q((321.7, 656.2), (316.9, 651.1)); L = 7.0; F = mur(h, q, 0, L, 0, 5.4, 0, 2.9, RB); f = F[0]; fladt(h, F, 2.95, (.34, .13, .065)); port(f, 1.85, 2.4, 2.1, (.060, .032, .024)); port(f, 5.1, 2.4, 2.1, (.60, .63, .66)); f.rect(5.09, 5.11, .05, 2.1, (.3, .3, .3), .08); slut(h)

# ---- fences, walls, hedges and drives from south to north
GRH, HVP = (.30, .31, .315), (.62, .62, .60)
liste('3, hvidt plankehegn', [(125.2, 8.15), (137.0, 8.15)], 1.15, HVP); O4.fence(N + '5, trådhegn', [vp(138.0, 8.15), vp(144.2, 8.15)], .95, GRH, .1, .012, 2.2); O4.fence(N + '5, låge', [vp(144.4, 8.15), vp(147.7, 8.15)], .95, SOR, .13, .02, 1.6); busk('5, havens buske', vp(143, 10.6), 2.6, 1.5, HK1, 16330)
[kant('7, stensætning %d' % i, a, b_, 8.0, .65, STENC, .4) for i, (a, b_) in enumerate(((150.0, 152.9), (155.0, 158.2)))]; [busk('7, rosmarin %d' % i, vp(s, 9.0), 1.3, 1.0, (.09, .11, .06), 16332 + i) for i, s in enumerate((150.9, 152.1, 156, 157.3))]
[pille('9, pille %d' % i, s, 8.35, .5, 1.05, RB, CREME) for i, s in enumerate((160.6, 165.2))]; O4.fence(N + '9, sølvrækværk', [vp(165.6, 8.3), vp(177.0, 8.3)], .95, (.42, .43, .44), .12, .018, 2.3); [busk('9, have %d' % i, vp(167.5 + 2.9 * i, 10.3 + (i % 2)), 2.3, 1.5 + .2 * (i % 2), (HK1, HK3, HK2)[i % 3], 16338 + i) for i in range(4)]
BOG = (.095, .070, .030); hek('11, bøgehækken', 178.0, 187.2, 8.05, 1.75, 1.0, BOG, 41); hk(N + '11, bøgehækken om hjørnet', vp(188.8, 8.7), vp(194.6, 12.6), 1.0, 1.75, BOG, 43); hk(N + '11, bøgehækken mod Thorsensvej', vp(194.6, 12.6), vp(200.5, 24.0), 1.0, 1.75, BOG, 44); O4.fence(N + '11, sort låge', [vp(187.4, 8.4), vp(188.6, 8.5)], 1.3, SOR, .12, .02, 1.3)
h = ny(N + '11, flagstang'); O4.ror(h, vp(186.0, 13.5), .05, 0, 8.5, W, 8); O4.ror(h, vp(186.0, 13.5), .09, 8.5, 8.66, (.5, .4, .1), 8); h.parts = [Point(vp(186.0, 13.5)).buffer(.1)]; slut(h)
[sten('Thorsensvejs hjørnebed, sten %d' % i, vp(s, o), .8, .5, STC, 16345 + i) for i, (s, o) in enumerate(((222.5, 9.6), (224.2, 8.9), (226.4, 8.7), (228, 9.4)))]; [busk('Thorsensvejs hjørnebed, græsser %d' % i, vp(s, o), 1.0, 1.1, (.17, .15, .065), 16350 + i) for i, (s, o) in enumerate(((223.4, 10.6), (225.2, 10.3), (227.2, 10.5)))]
hek('15, hæk', 228.8, 230.4, 8.1, 1.4, .9, HK1, 46); [pille('15, pille %d' % i, s, 8.45, .5, 1.5, RB, CREME) for i, s in enumerate((230.8, 236.3))]; stakit('15, hvid låge', [(236.7, 8.4), (238.0, 8.4)], 1.05, W); hek('15, hæk mod nord', 238.3, 240.2, 8.1, 1.4, .9, HK1, 47)
hek('17, hæk', 246.5, 261.8, 8.1, 1.5, .9, HK1, 48); hek('19, hæk', 262.3, 268.6, 8.1, 1.3, .9, HK2, 50); gran(N + '19, rødgran', vp(269.0, 11.2), 13.5, 4.6, (.034, .060, .030), 16354); O4.fence(N + '19, sort låge', [vp(270.0, 8.3), vp(273.0, 8.3)], .8, SOR, .13, .02, 1.5)
h = ny(N + '21, den røde brandhane'); p = vp(274.4, 8.4); O4.ror(h, p, .1, 0, .75, (.36, .035, .030), 8); O4.ror(h, p, .15, .5, .6, (.36, .035, .030), 8); h.parts = [Point(p).buffer(.1)]; slut(h)
tvhek('21, hækken ved sidevejen', 289.7, 8.6, 30.0, 1.5, .9, HK1, 52); tvhek('23, hækken ved sidevejen', 300.3, 9.2, 30.0, 1.6, .9, HK2, 53); hek('23, hæk', 300.3, 309.0, 8.1, 1.5, .9, HK2, 54)
kant('23, bedkant', 313.2, 321.0, 8.1, .3, (.36, .35, .33), .25); [busk('23, bed %d' % i, vp(314 + 1.55 * i, 9.2), 1.1, .65 + .15 * (i % 3), (HK1, (.16, .05, .06), HK3)[i % 3], 16356 + i) for i in range(5)]; brev('23, postkasse', 312.4, 8.4)
KST = [kant('25, stenkant', 330.0, 355.8, 8.05, .35, STENC, .35)]; hek('25, hæk', 330.0, 355.8, 8.3, 1.2, .9, HK1, 56); hek('27, hæk', 357.9, 361.0, 8.1, 1.3, .9, HK2, 58); tvhek('29, hækken mod nr. 27', 372.0, 9.0, 21.0, 1.4, .8, HK2, 59)
plk('29, hvidt stakit', [(372.5, 8.15), (381.4, 8.15)], 1.1, HVP); [busk('29, have %d' % i, vp(374.5 + 2.6 * i, 10.4), 1.9, 1.5, HK1, 16362 + i) for i in range(3)]
kant('31, stengærde', 381.6, 391.2, 8.05, .55, STENC, .45); hek('31, hæk', 381.6, 391.2, 8.15, 1.5, .9, HK1, 60); h = ny(N + '31, brandhanen'); p = vp(391.7, 8.5); O4.ror(h, p, .1, 0, .75, (.36, .035, .030), 8); O4.ror(h, p, .15, .5, .6, (.36, .035, .030), 8); h.parts = [Point(p).buffer(.1)]; slut(h)
kant('33, stengærde', 394.8, 405.7, 8.05, .5, STENC, .45); hek('33, hæk', 394.8, 405.7, 8.15, 1.6, .9, HK2, 62); kant('33, hvid mur', 408.0, 410.6, 8.1, 1.45, SNE, .28, OTG); kant('35, stengærde', 410.8, 418.5, 8.05, .6, STENC, .45); hek('35, hæk', 410.8, 418.5, 8.15, 1.6, .9, HK3, 64); O4.fence(N + '35, låge', [vp(418.7, 8.3), vp(419.8, 8.3)], 1.0, GRH, .12, .02, 1.2)
kant('37, stengærde', 420.0, 437.6, 8.05, .6, STENC, .45); hek('37, den høje hæk', 420.0, 437.6, 8.15, 2.6, 1.1, HK1, 66); [hk(N + '37, hækken mod Vestensborg Alle %d' % i, a, b_, 1.3, 1.8, HK1, 68 + i) for i, (a, b_) in enumerate(((vp(438.0, 9.2), (332.6, 668.0)), ((332.6, 668.0), (322.4, 658.2))))]
[tvhek('haveskellet ved s %d' % s, s, 9.2, 24.0, 1.5, .7, (HK1, HK2)[i % 2], 70 + i) for i, s in enumerate((137.4, 149.3, 164.7, 177.4, 345.6, 381.3, 393.4, 411.4))]
# ---- the road itself: kerbs, slab pavements behind the grass verges, and the clipped round trees in the verges
def baand(a, b_, o): return [vp(s, o) for s in led(a, b_)]
VEST, OEST = ((16, 196), (226, 290.3), (299.8, 441)), ((16, 143.2), (149.0, 191), (228.5, 447))
STRIBER = [(7, baand(a, b_, 6.65), 2.3) for a, b_ in VEST] + [(7, baand(a, b_, -7.85), 2.3) for a, b_ in OEST] + [(7, baand(103, 114, 4.7), 1.9), (7, baand(103, 114, -6.0), 1.6)] + [(3, baand(a, b_, 3.72), 0) for a, b_ in VEST] + [(3, baand(a, b_, -5.12), 0) for a, b_ in OEST]
RT_W = (55.7, 67.8, 79.7, 90.8, 126.1, 149.8, 174.8, 187.6, 205.9, 213.7, 231.0, 254.7, 289.0, 300.8, 312.3, 324.5, 336.3, 359.0, 372.5, 384.4, 398.3, 419.9, 430.9, 440.5); RT_E = (28.2, 38.7, 42.9, 55.0, 62.0, 91.1, 123.8, 136.8, 154.1, 164.3, 173.9, 186.4, 206.0, 213.6, 230.2, 241.0, 252.9, 276.3, 289.5, 300.2, 312.3, 324.1, 336.2, 347.8, 355.2, 361.5, 371.4, 383.0, 394.8, 406.7, 420.1, 430.8, 440.2)
GAMLE = (2321035292, 2321035350, 2321035364, 2321035386, 2321035468, 2321035502, 2321035537, 2321035575, 2321035588, 2321035591, 2321035592, 2321035632, 2321035666, 2321035672, 2321035676, 2321035696, 2321035709, 2321035715, 2321035719, 2321035952, 2321035962, 2321035963, 2321036013, 2321036035, 2321036042, 2321036048, 2321036062, 2321036069, 2321036091, 2321036109, 2321036116, 2321036171, 2321036210, 2321036239, 2321036242, 2321036266, 2321036270, 2321036288, 2321036292, 2321036304, 2321036305, 2321036326, 2321036343, 2321036358, 2321036362, 2321036410, 2321036417, 2321036439, 2321036443, 2321036476, 2321036486, 2321036519, 2321036564, 2321036571, 2321036608, 2321036610, 2321036623, 2321036630)
RUNDE = [(*vp(s, 4.65), .56) for s in RT_W] + [(*vp(s, -5.95), .56) for s in RT_E]
# ---- lamps, trees, cars, areas
[lampe(1 + i, s, 8.6) for i, s in enumerate((60.5,))]
CARS = [_bil(378 + i, s, o, 1, 0) for i, (s, o) in enumerate(((161.8, 11.6), (234.0, 12.5), (278.0, 11.6), (281.5, 10.9), (311.0, 11.5), (363.4, 12.2), (369.6, 14.0), (393.0, 12.6), (406.9, 11.3)))]
EGNE = Polygon([vp(s, 30) for s in range(40, 455, 10)] + [vp(s, -6.5) for s in range(450, 35, -10)]).buffer(0)
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (1346863645, 615807386, 615804809, 615805432, 615805937, 615807029, 615806400, 615808605, 615807299, 615806741, 615806604, 615804748, 615807558, 615804727, 615806880, 615807034, 615804332, 615806166, 615807818, 615805611, 615807682, 615805274)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
def flade(s0, s1, o0, o1): P = led(s0, s1); return Polygon([vp(s, o0) for s in P] + [vp(s, o1) for s in P[::-1]])
FLI, GRUS, ASF = (132, 128, 120), (128, 120, 106), (92, 92, 92)
LAWNS = [flade(a, b_, 0, 8) for a, b_ in ((16, 103), (114, 196), (226, 290.3), (299.8, 441))] + [flade(a, b_, 0, -9.1) for a, b_ in ((16, 103), (114, 143.2), (149, 191), (228.5, 447))] + [flade(20, 103, 7.9, 42), flade(118.5, 198, 7.9, 40), flade(222, 290.2, 7.9, 40), flade(299.6, 439, 7.9, 40)]
PAVED = [(flade(a, b_, 1, 7.9), FLI) for a, b_ in ((55, 64), (75, 79), (158.4, 163.8), (230.9, 236.2), (240.5, 246.1), (273.5, 289.0), (309.3, 312.9), (322.2, 327.2), (361.3, 371.6), (391.5, 394.4), (405.9, 408.0))] + [(flade(a, b_, 7.7, o), c) for a, b_, o, c in ((55, 64, 13.5, ASF), (47.8, 54.5, 9, FLI), (158.4, 163.8, 17, GRUS), (152.9, 154.8, 14, FLI), (187.3, 188.7, 24, FLI), (230.9, 236.2, 19, FLI), (236.8, 238.1, 20, FLI), (240.5, 246.1, 16, FLI), (273.5, 289.0, 23, FLI), (309.3, 312.9, 18, FLI), (322.2, 327.2, 13, FLI), (355.9, 357.8, 13.9, FLI), (361.3, 371.6, 22, GRUS), (391.5, 394.4, 22, FLI), (405.9, 408.0, 15, FLI), (418.6, 419.9, 14, FLI))]
TREES = {i: 0 for i in GAMLE}; NYTRAE = RUNDE + [(*vp(s, o), k) for s, o, k in ((189.8, 13.0, .8), (229, 14, .6), (305, 12.5, .7), (348.5, 11.5, .55), (440.5, 11.5, .75))]; ART = [(x, y, 0, 0) for x, y, _ in RUNDE] + [(*vp(189.8, 13.0), 2, 0), (*vp(440.5, 11.5), 0, 0)]; SKILTE = []; KLASSE = {i: 18 for i in (655265107, 379395672, 666325089, 655265104, 465429237, 379395671, 34941376, 465429230)}
frit(Polygon([vp(s, 5.9) for s in range(18, 445, 3)] + [vp(s, 7.5) for s in range(444, 17, -3)]).buffer(0), HOUSES)
