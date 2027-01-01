# Nørregade east of Tværgade: the brick wall by the flats, Guldborgsund Frivilligcenter, Dagmarhus (26-28), the brick house no. 30 behind its forecourt, Frimurerlogen Dagmar (34) with its fence, and Brovejens Grill.
# Seen on Street View October 2025. Guessed: backs and yards, the lodge's south and west sides, the roofs as seen from above.
import noerre, sys, types
globals().update({k: v for k, v in vars(noerre).items() if not k.startswith('__')})
JJ = sys.modules['jesjessen']; J2 = sys.modules['jesjessen2']; TV1 = sys.modules['tvaer']; TV3 = sys.modules['tvaer3']
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(103); N = 'Nørregade '
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kv kl nord syd rh _bil _P M skilt hajer liste brev krat roere fladh skab kugle vejnavn lygte pullert'); _om(J2, '_flade _ring'); _om(O2, 'streg langs'); _om(TV1, 'hm'); _om(TV3, 'forbud'); _om(sys.modules['noerre'], 'plk pskilt')
STRIBER = []; BUND[0] = (.52, .515, .49); pt = _retv; jern = lambda n, C, z, c=(.03, .03, .033): O4.fence(N + n, C, z, c, .13, .022, 2.4)

def rhx(n, R, z0, z1, c): h = ny(n); return h, mure(h, R, z0, z1, c)                     # free outline in map metres
# ---- the white gate and the low brick wall with tiles in front of the flats' garden
TGM = B(.400, .140, .070); stakit('haven ved boligblokken, den hvide port', [(226.4, 8.4), (228.7, 8.4)], 1.35, W, .13, .05)
h = ny(N + 'muren ved boligblokkens have'); q = Q(pt(228.8, 8.4), pt(250.0, 8.4)); L = 21.2
for a, b_ in (((228.8, 8.4), (250.0, 8.4)), ((250.0, 8.65), (228.8, 8.65))): y = h.face(pt(*a), pt(*b_)); y.rect(0, y.L, 0, .85, TGM); y.rect(0, y.L, 0, .1, GRP, .02)
h.slope([(*q(0, -.1), .84), (*q(L, -.1), .84), (*q(L, .13), .98), (*q(0, .13), .98)], ORD); h.slope([(*q(L, .36), .84), (*q(0, .36), .84), (*q(0, .13), .98), (*q(L, .13), .98)], ORD); h.parts = [_P((228.8, 8.4), (250, 8.4), (250, 8.65), (228.8, 8.65))]; slut(h)
skab('skabet ved muren', (233.1, 7.9, .7, .95)); hk(N + 'hækken bag muren', pt(243.8, 9.4), pt(249.6, 9.4), 1.0, 1.5, (.055, .090, .026), 15001); forbud(60, 248.5, 5.9)
# ---- Guldborgsund Frivilligcenter: low red-brown brick, a big dark hipped roof, the glazed corner under a white fascia
TF, TGD_, BRF = B(.330, .115, .065), (.095, .070, .055), (.060, .032, .020); R_ = [(508.5, -78.8), (525.5, -88.5), (530.6, -79.4), (513.5, -69.7)]; BUND[0] = BRF
h, F = rhx(N + 'Guldborgsund Frivilligcenter', R_, 0, 2.75, TF); q = Q(R_[0], R_[1]); L, D = F[0].L, F[1].L; valm(h, q, 0, L, 0, D, 2.72, 4.3, TGD_, .6); [y.box(-.5, y.L + .5, 2.55, 2.74, (.14, .045, .035), .5, 0) for y in F]; f, r, b, l = F
[win(f, x - .78, x + .78, 1.25, 2.45, 2, 1, BRF, BRF) for x in (2.2, 5.4, 8.6, 11.7)]; wn(b, (2.5, 5.5, 8.5, 11.5, 14.5), ((1.25, 2.3),), 1.3, 2, 1, BRF); wn(l, (3.0, 7.0), ((1.25, 2.3),), 1.3, 2, 1, BRF); HVF = (.66, .67, .65)
def glas(y, a, b_, n): y.rect(a, b_, .1, 2.3, BRF, .03); [y.rect(a + (b_ - a) * i / n + .05, a + (b_ - a) * (i + 1) / n - .05, .5, 2.22, (.045, .055, .058), .05) for i in range(n)]
def plakat(y, X, c): [y.rect(a, a + .32, z, z + .42, c[(i + int(z)) % len(c)], .06) for i, a in enumerate(X) for z in (.75, 1.3)]
glas(f, 13.5, L - .3, 4); plakat(f, [13.8 + .5 * i for i in range(11)], ((.60, .60, .57), (.12, .34, .36), (.58, .55, .42), (.50, .16, .12))); glas(r, .3, 4.2, 2); glas(r, 4.75, 5.75, 1); glas(r, 6.35, 9.9, 2); r.rect(7.0, 8.05, .8, 2.0, (.16, .42, .05), .06); [r.label(7.52, z, .8, .2, .07, s, '#20241c', '') for z, s in ((1.75, 'KOM'), (1.5, 'MED TIL'), (1.25, 'LÆDER-'), (1.0, 'MAND'))]; plakat(r, (2.5, 2.95, 3.4), ((.60, .60, .57), (.50, .16, .12)))
f.box(12.9, L + 1.5, 2.25, 2.66, HVF, 1.0, 0); r.box(-1.0, D - .2, 2.25, 2.66, HVF, 1.5, 0); f.label(16.6, 2.455, 4.6, .22, 1.02, 'GULDBORGSUND FRIVILLIGCENTER', '#1f3a34', ''); r.label(3.9, 2.455, 4.6, .24, 1.52, 'GULDBORGSUND FRIVILLIGCENTER', '#1f3a34', '')
[y.poly([(x0 + .12 * i, z0), (x0 + .12 * i + .1, z0 + .05), (x0 + .12 * i + .02, z0 + .17)], c, o) for y, x0, z0, o in ((f, 13.75, 2.36, 1.02), (r, 1.05, 2.36, 1.52)) for i, c in enumerate(((.62, .22, .03), (.35, .05, .04), (.08, .30, .16)))]
r.box(3.3, 9.7, 0, .16, (.33, .35, .36), 1.75, .05); [(r.box(a, a + .05, .16, 1.0, (.40, .42, .43), 1.7, 1.65)) for a in (3.4, 5.9, 7.8, 9.6)]; [r.box(3.4, 9.65, z, z + .06, (.10, .055, .04), 1.72, 1.66) for z in (.55, .92)]
[lys(h, f, x, 2.72, 4.3, D / 2, .5, .8, 1.1) for x in (7.8, 10.9)]; lys(h, r, 4.6, 2.72, 4.3, D / 2, .45, 1.0, .9); slut(h, ('Guldborgsund Frivilligcenter', 'kultur', 'community_centre', r.p(5.25, 0, 2.2)[:2]))
krat('busken ved Frivilligcentret', 257.6, 260.4, 7.0, 1.0, .6, (.070, .120, .035), 15002)

# ---- Dagmarhus: pinkish-brown plaster, two floors over a high basement, bands, a cut corner with the name in script, orange-red hipped roof
DA, DAB, DAT = (.430, .255, .215), (.400, .345, .275), (.345, .105, .050); R_ = [(483.2, -87.6), (478.7, -96.0), (490.3, -102.6), (481.6, -118.1), (490.1, -122.9), (502.7, -100.5), (501.7, -97.9)]; BUND[0] = (.36, .22, .19)
h, F = rhx(N + '26, Dagmarhus', R_, 0, 7.6, DA); g5, f = F[5], F[6]
def dv(y, X, lo=True, ba=True):
    for x in X:
        for z0, z1 in ((2.05, 3.65), (5.2, 6.8))[0 if lo else 1:]: win(y, x - .55, x + .55, z0, z1, 2, 2, W); y.rect(x - .5, x + .5, z0 + 1.0, z0 + 1.07, W, .1)
        if ba: y.rect(x - .5, x + .5, .45, 1.1, (.56, .55, .50), .04); y.window(x, .5, 1.05, .9, 2, 1, W, .06, .05)
for y in F: bd(y, 0, 1.35, DAB, .03); [y.box(0, y.L, z, z + .07, (.33, .195, .165), .05, 0) for z in (1.9, 3.82, 5.1)]; y.box(0, y.L, 7.3, 7.58, (.38, .235, .20), .12, 0); rende(y, 7.62)
Xd = lambda t: 253.1 - t; dv(f, [Xd(t) for t in (235.9, 238.2, 240.6, 242.9, 245.3, 250.0, 252.1)]); dx = Xd(247.65); f.rect(dx - .85, dx + .85, .5, 3.95, (.50, .46, .37), .06); f.box(dx - .95, dx + .95, 3.95, 4.1, (.50, .46, .37), .14, 0); f.rect(dx - .62, dx + .62, .75, 2.85, (.17, .060, .030), .08); [f.rect(dx + a, dx + a + .36, 1.75, 2.65, (.05, .045, .04), .09) for a in (-.47, .11)]; [f.rect(dx + a + .17, dx + a + .2, 1.75, 2.65, (.17, .060, .030), .1) for a in (-.47, .11)]; f.rect(dx - .62, dx + .62, 2.95, 3.75, (.30, .28, .24), .08)
[f.poly([(dx + a + .2 * math.cos(k * math.pi / 4), 3.33 + .24 * math.sin(k * math.pi / 4)) for k in range(8)], (.40, .375, .32), .1) for a in (-.35, .02, .36)]; trappe_(f, dx, 2.0, .7, (.38, .37, .35), 4); win(f, dx - .55, dx + .55, 5.2, 6.8, 2, 2, W); roere(f, (Xd(246.3), Xd(249.0), Xd(233.6)), 7.4, (.27, .25, .24))
dv(g5, (g5.L / 2,), ba=False); g5.label(g5.L / 2, 4.5, 1.9, .42, .07, 'Dagmarhus', '#3c2018', ''); e_ = F[4]; XE = [2.0, 4.4, 6.8, 9.2, 14.4, 17.0, 19.4, 21.8, 24.1]; dv(e_, XE); e_.rect(11.1, 12.7, .4, 3.6, (.50, .46, .37), .06); e_.rect(11.35, 12.45, .6, 2.7, (.17, .060, .030), .08); trappe_(e_, 11.9, 1.8, .55, (.38, .37, .35), 3); win(e_, 11.35, 12.45, 5.2, 6.8, 2, 2, W); roere(e_, (10.5, 13.3), 7.4, (.27, .25, .24))
dv(F[0], (2.4, 7.0)); dv(F[1], (2.5, 5.5, 8.5, 11.2)); dv(F[2], (3, 6, 9, 12, 15)); dv(F[3], (2.5, 7.2))
h.lid([p for p in R_], 7.63, DAT, True); valm(h, Q(R_[6], R_[0]), 0, 21.2, 0, 9.5, 7.62, 3.7, DAT, .5); q2 = Q(R_[4], R_[5]); valm(h, q2, 0, 25.7, 0, 9.8, 7.62, 3.7, DAT, .5)
[skorst(h, f, Xd(t), 4.7, 10.5, 12.4, B(.40, .17, .10), .9) for t in (237.4, 246.2)]; [skorst(h, e_, x, 4.9, 10.5, 12.3, B(.40, .17, .10), .9) for x in (7.5, 17.5)]; [lys(h, f, Xd(t), 7.62, 3.7, 4.7, .35, .55, .4) for t in (235.5, 241.6, 247.6)]; [lys(h, e_, x, 7.62, 3.7, 4.9, .35, .55, .4) for x in (5, 12, 20)]; slut(h, ('Dagmarhus', 'hus', 'house', f.p(dx, 0, 1.5)[:2]))
HAG, KST = (.050, .085, .022), (.33, .315, .28); [hk(N + 'Dagmarhus, hækken %d' % i, a, b_, 1.15, 1.42, HAG, 15010 + i) for i, (a, b_) in enumerate(((pt(232.2, -7.75), pt(246.3, -7.75)), (pt(249.2, -7.75), pt(260.6, -7.75)), (pt(260.4, -8.3), (502.9, -106.6))))]
[mu('Dagmarhus, granitkanten %d' % i, [(a, -7.12), (b_, -7.12)], .28, KST, None, .2) for i, (a, b_) in enumerate(((232.0, 246.4), (249.1, 260.8)))]; h = ny(N + 'Dagmarhus, lågens granitstolper'); [kl(h, t - .22, t + .22, -7.6, -7.15, 0, 1.25, KST, (.30, .29, .26)) for t in (246.6, 248.95)]; h.parts = [_P((t - .22, -7.6), (t + .22, -7.6), (t + .22, -7.15), (t - .22, -7.15)) for t in (246.6, 248.95)]; slut(h)
jern('Dagmarhus, jernlågen', [pt(246.85, -7.4), pt(246.95, -8.5)], 1.05)
# ---- no. 30: red brick house behind the paved forecourt
T30, TT30 = B(.420, .150, .075), (.170, .075, .048); BUND[0] = T30; h, q, L, F = hm('30', (513.9, -116.7), (501.6, -109.8), 12.2, 5.9, T30); f, r, b, l = F; sadel(h, q, 0, L, 0, 12.2, 5.9, 3.5, TT30, 's', T30, .15); rende(f, 5.95)
win(f, .7, 1.5, 3.1, 5.4, 2, 5, W); [win(f, a, b_, 4.2, 5.45, n, 1, W) for a, b_, n in ((2.4, 3.45, 2), (4.05, 5.1, 2), (5.95, 7.0, 2), (7.9, 9.55, 3), (10.7, 13.0, 3))]; doer(f, 1.2, .1, 2.3, .95, W, .05, True); doer(f, 3.05, .1, 2.2, .9, (.05, .055, .06), .05, True); win(f, 4.05, 5.1, 1.1, 2.3, 3, 1, W); f.rect(6.1, 9.9, .05, 2.35, W, .04); [f.rect(6.1 + .63 * i, 6.12 + .63 * i, .05, 2.35, (.44, .44, .43), .05) for i in range(1, 6)]; [f.rect(7.3 + .5 * i, 7.55 + .5 * i, 1.55, 2.0, GLB, .05) for i in range(3)]; f.rect(6.0, 10.0, 2.35, 2.5, T30, .06)
flad(h, f, 7.2, 6.6, 3.3, 1.6, 3.0, (.085, .055, .045), .1, 6.7, 6.8, 1, -1.3, W, (.10, .065, .05)); [f.window(a, 6.85, 7.95, 1.0, 1, 1, W, .07, -1.28) for a in (6.3, 8.2)]; [lys(h, f, x, 5.9, 3.5, 6.1, .5, .7, .7) for x in (3.0, 4.4)]; lys(h, f, 11.7, 5.9, 3.5, 6.1, .5, 1.4, .8); [skorst(h, f, x, 6.1, 8.9, 10.1, T30, .7) for x in (.5, 3.3, 10.2, 13.4)]; wn(r, (3.0, 9.0), ((1.1, 2.3), (4.1, 5.3)), 1.2, 2, 1, W); wn(l, (3.0, 9.0), ((1.1, 2.3), (4.1, 5.3)), 1.2, 2, 1, W); bagside(b, 1.1, 2.3); slut(h)
BLK = (.17, .215, .27); hk(N + '30, hækken mod logen', (526.9, -101.6), (519.3, -115.0), 1.1, 1.3, HAG, 15020); h = ny(N + '30, de blå kanter'); bar(h, (526.1, -101.3), (518.6, -114.6), .18, .3, BLK, BLK); bar(h, (510.5, -98.8), (503.6, -107.2), .18, .3, BLK, BLK); h.parts = [LineString([(526.1, -101.3), (518.6, -114.6)]).buffer(.1)]; slut(h)
IS_ = [(516.5, -98.9), (517.4, -97.2), (521.7, -99.3), (521.4, -100.6), (518.9, -102.0), (517.0, -101.0)]; h = ny(N + '30, bedet med flagstangen'); h.block(IS_, 0, .22, BLK, (.045, .047, .052)); O4.ror(h, (518.8, -99.9), .065, .2, 8.0, W, 8); O4.ror(h, (520.6, -99.6), .06, .2, 5.2, (.02, .03, .028), 6); y = h.face((520.6, -99.66), (517.6, -98.3)); y.box(0, 2.6, 5.1, 5.18, (.02, .03, .028), .04, -.04); y.box(2.1, 2.6, 4.85, 5.1, (.30, .31, .31), .14, -.14); h.parts = [Polygon(IS_)]; slut(h)

# ---- Frimurerlogen Dagmar: pale grey temple house with a tower bay, a columned porch and a windowless-looking north wing
LO, LOS, SKI = (.520, .515, .485), (.585, .580, .545), (.062, .066, .074); LVD = (.30, .36, .32); BUND[0] = LOS
def kar(y, z, hh=.3, u=.28): y.box(-u, y.L + u, z, z + hh, LOS, u, 0); y.box(-u * .6, y.L + u * .6, z - .22, z, LOS, u * .55, 0)
def lv(y, x, z0, z1, w=1.2, nx=4, nz=6): y.rect(x - w / 2 - .16, x + w / 2 + .16, z0 - .1, z1 + .18, LOS, .04); y.window(x, z0, z1, w, nx, nz, W, .05, .06); y.box(x - w / 2 - .25, x + w / 2 + .25, z0 - .24, z0 - .1, LOS, .13, 0)
def lbu(y, x, z0, z1, w=1.0): y.box(x - w / 2 - .2, x + w / 2 + .2, z0 - .16, z0, LOS, .12, 0); K = 10; y.poly([(x - w / 2 - .16, z0)] + [(x + w / 2 + .16, z0)] + [(x + (w / 2 + .16) * math.cos(k * math.pi / K), z1 - w / 2 + (w / 2 + .16) * math.sin(k * math.pi / K)) for k in range(K + 1)], LOS, .05); y.poly([(x - w / 2, z0), (x + w / 2, z0)] + [(x + w / 2 * math.cos(k * math.pi / K), z1 - w / 2 + w / 2 * math.sin(k * math.pi / K)) for k in range(K + 1)], (.05, .06, .065), .07); [y.rect(x + a - .03, x + a + .03, z0, z1 - .15, W, .08) for a in (0,)]; y.rect(x - w / 2, x + w / 2, z1 - w / 2 - .05, z1 - w / 2 + .03, W, .085)
h, q, L, F = hm('34, Frimurerlogen Dagmar', (546.1, -156.4), (556.6, -136.3), 13.0, 13.4, LO); f, r, b, l = F
for y in F: kar(y, 13.0, .42, .5); kar(y, 9.55); kar(y, 3.55, .22, .16); [y.box(0, y.L, z, z + .03, (.44, .435, .41), .012, 0) for z in (.8, 1.35, 1.9, 2.45, 3.0)]; bd(y, 0, .6, (.43, .425, .40), .1)
def fag(y, x): [(lbu(y, x + a, 10.45, 12.55), lv(y, x + a, 1.55, 2.95, .8, 2, 4)) for a in (-1.45, 0, 1.45)]; [lv(y, x + a, 5.35, 7.9, 1.05, 3, 6) for a in (-1.45, 0, 1.45)]; [y.box(x + a - .62, x + a + .62, 4.72, 4.84, LOS, .3, 0) for a in (-1.45, 0, 1.45)]; [y.box(x + a - .58 + .19 * i, x + a - .5 + .19 * i, 4.84, 5.22, LOS, .24, .16) for a in (-1.45, 0, 1.45) for i in range(7)]; y.box(x - 2.3, x + 2.3, 5.22, 5.34, LOS, .3, 0); y.box(x - 2.4, x + 2.4, 8.15, 8.45, LOS, .25, 0); [y.box(x + a - .12, x + a + .12, 5.34, 8.1, LOS, .2, 0) for a in (-2.17, -.72, .72, 2.17)]
fag(f, 3.3); fag(f, L - 3.4); fag(r, 4.2); fag(r, 9.2) if r.L > 12 else None; fag(l, 6.5); valm(h, q, 0, L, 0, 13.0, 13.42, 3.4, SKI, .5); [skorst(h, f, x, 6.5, 16.0, 17.6, LO, 1.0) for x in (5.0,)]
# the tower bay
T_ = Q((551.45, -150.75), (555.25, -143.4)); TL = math.dist((551.45, -150.75), (555.25, -143.4)); E_ = mur(h, T_, 0, TL, 0, 6.5, 0, 14.9, LO); tf, tr, tb, tl = E_
for y in E_: kar(y, 14.5, .42, .5); kar(y, 9.55); kar(y, 13.3, .14, .1); bd(y, 0, .6, (.43, .425, .40), .1)
m = TL / 2; [lbu(tf, m + a, 10.5, 13.0, 1.35) for a in (-1.95, 0, 1.95)]; [lbu(y, y.L - .95 if y is tl else .95, 10.5, 12.9, .9) for y in (tr, tl)]; [lv(y, y.L - .95 if y is tl else .95, 3.9, 5.0, .6, 1, 2) for y in (tr, tl)]; [tf.box(m + a - .14, m + a + .14, 10.4, 12.1, LOS, .2, 0) for a in (-.97, .97, -2.9, 2.9)]
PR = [(-.5, 14.92), (.15, 15.9), (.9, 16.8), (1.8, 17.5), (2.6, 17.9)]; ring = lambda o: [T_(o, o), T_(TL - o, o), T_(TL - o, 6.5 - o), T_(o, 6.5 - o)]
for (o0, z0), (o1, z1) in zip(PR, PR[1:]): A_, B__ = ring(o0), ring(o1); [h.slope([(*A_[i], z0), (*A_[(i + 1) % 4], z0), (*B__[(i + 1) % 4], z1), (*B__[i], z1)], SKI) for i in range(4)]
h.lid(ring(2.6), 17.9, SKI, True); O4.ror(h, T_(m, 3.25), .05, 17.9, 19.3, (.30, .28, .14), 6); O4.ror(h, T_(m, 3.25), .22, 18.5, 18.9, (.34, .31, .15), 8)
# the porch: steps, four columns, gable
PO = Q(T_(m - 2.5, -2.9), T_(m + 2.5, -2.9)); h.block([PO(0, 0), PO(5.0, 0), PO(5.0, 2.95), PO(0, 2.95)], 0, 1.7, LO, (.42, .41, .39)); [h.block([PO(.55, -.36 * (6 - i)), PO(4.45, -.36 * (6 - i)), PO(4.45, 0), PO(.55, 0)], .24 * i, .24 * (i + 1), (.44, .43, .41), (.47, .46, .44)) for i in range(6)]
[(O4.ror(h, PO(x, d), .30, 1.7, 5.35, LOS, 14), O4.ror(h, PO(x, d), .40, 1.7, 1.95, LOS, 14), O4.ror(h, PO(x, d), .39, 5.2, 5.4, LOS, 14)) for x, d in ((.5, .5), (1.8, .5), (3.2, .5), (4.5, .5), (.5, 2.5), (4.5, 2.5))]
h.block([PO(-.05, -.05), PO(5.05, -.05), PO(5.05, 2.95), PO(-.05, 2.95)], 5.4, 6.2, LOS, LOS); y = h.face(PO(-.3, -.25), PO(5.3, -.25)); y.box(0, 5.6, 6.2, 6.36, LOS, .1, -3.1); y.poly([(0, 6.36), (5.6, 6.36), (2.8, 7.5)], LOS, .05); y.poly([(.7, 6.46), (4.9, 6.46), (2.8, 7.28)], (.47, .465, .44), .06); [h.slope([(*PO(a, -.4), za), (*PO(b_, -.4), zb), (*PO(b_, 2.95), zb), (*PO(a, 2.95), za)], (.40, .43, .45)) for a, za, b_, zb in ((-.4, 6.34, 2.5, 7.6), (2.5, 7.6, 5.4, 6.34))]
tf.rect(m - .95, m + .95, 1.7, 5.0, LOS, .05); tf.rect(m - .7, m + .7, 1.75, 4.7, (.150, .030, .020), .08); [tf.rect(m + a, m + a + .5, z, z + .75, (.10, .022, .016), .09) for a in (-.6, .1) for z in (1.95, 2.85, 3.75)]; h.parts.append(Polygon([PO(0, -2.2), PO(5, -2.2), PO(5, 2.9), PO(0, 2.9)])); slut(h, ('Frimurerlogen Dagmar', 'kultur', 'community_centre', PO(2.5, -3.0)))
# the north wing with its high bare walls
h, q, L, F = hm('34, logens nordfløj', (543.3, -135.25), (522.8, -124.8), 12.2, 11.4, LO); f, r, b, l = F; sadel(h, q, 0, L, 0, 12.2, 11.4, 2.2, SKI, 's', LO, .05, LO)
for y in (f, b): bd(y, 0, .6, (.43, .425, .40), .1); y.box(0, y.L, 10.95, 11.35, LOS, .25, 0); y.box(0, y.L, .6, 1.0, LO, .05, 0)
U = (13.5, 16.3, 19.1); [(lv(y, x if y is f else L - x, 4.9, 7.3, .95, 3, 7), lv(y, x if y is f else L - x, 9.5, 10.4, .8, 2, 2), lv(y, x if y is f else L - x, 2.0, 2.9, .8, 2, 2)) for y in (f, b) for x in U]; [lv(f, x, z0, z1, w, 2, 3) for x, z0, z1, w in ((6.0, 6.2, 8.1, .95), (6.0, 3.6, 4.4, .7), (2.3, 1.4, 2.5, .9))]; doer(f, 7.9, .2, 2.4, 1.0, (.12, .12, .115), .05, None); doer(f, 21.3, .2, 2.4, 1.0, (.05, .055, .06), .05, None)
f.poly([(6.0 + .36 * math.cos(k * math.pi / 8), 9.9 + .36 * math.sin(k * math.pi / 8)) for k in range(16)], LOS, .05); f.poly([(6.0 + .26 * math.cos(k * math.pi / 8), 9.9 + .26 * math.sin(k * math.pi / 8)) for k in range(16)], GLB, .06); roere(f, (.3, 9.9), 10.8)
r.poly([(6.1 + .95 * math.cos(k * math.pi / 12), 8.7 + .95 * math.sin(k * math.pi / 12)) for k in range(24)], (.33, .325, .305), .03); r.poly([(6.1 + .78 * math.cos(k * math.pi / 12), 8.7 + .78 * math.sin(k * math.pi / 12)) for k in range(24)], LO, .04); r.poly([(6.1 + .5 * math.cos(k * math.pi / 3 + .5), 8.7 + .5 * math.sin(k * math.pi / 3 + .5)) for k in range(6)], (.42, .415, .39), .05); mur(h, q, L - .5, L, 4.6, 7.6, 11.3, 14.2, LO); slut(h)
# the lower brick wing to the south
LB = B(.260, .080, .045); h, q, L, F = hm('34, logens sydfløj', (560.7, -177.3), (566.2, -166.7), 29.5, 5.4, LB); f, r, b, l = F; sadel(h, q, 0, L, 0, 29.5, 5.4, 4.0, SKI, 'd', LB, .25); wn(f, (2.6, 6.0, 9.4), ((1.2, 2.5), (3.9, 5.1)), 1.5, 1, 1, W)
[(y.window(x, 1.3, 2.7, 2.0, 2, 1, W, .07), y.window(x + 1.6, 3.9, 5.0, 1.5, 2, 1, W, .07)) for y in (r, l) for x in (2.6, 7.2, 11.8, 16.4)]; [lys(h, r, x, 5.4, 4.0, L / 2, .45, .8, .9) for x in (4.5, 10.5)]; skorst(h, r, 15.5, L / 2, 8.5, 11.0, LB, .9); slut(h)
h, q, L, F = hm('34, logens baghus', (539.0, -153.9), (523.9, -146.2), 12.0, 4.6, LO); fladt(h, F, 4.7, LOS, FELT); [wn(y, (3.0, 7.0, 11.0), ((1.2, 2.6),), 1.1, 2, 3, W) for y in F if y.L > 12.5]; slut(h)
# ---- the low cream wall with posts and black railings
CRM = (.600, .580, .510)
def logehegn(n, C, step=2.75):
    h = ny(N + n); P_ = []
    for a, b_ in zip(C, C[1:]):
        L = math.dist(a, b_); k = max(1, round(L / step)); u = ((b_[0] - a[0]) / L, (b_[1] - a[1]) / L); v = (-u[1], u[0]); at = lambda s, d=0: (a[0] + u[0] * s + v[0] * d, a[1] + u[1] * s + v[1] * d)
        h.block([at(0, .13), at(0, -.13), at(L, -.13), at(L, .13)], 0, .52, CRM, CRM); P_.append(LineString([a, b_]).buffer(.16))
        for i in range(k + 1): s = L * i / k; h.block([at(s - .2, .2), at(s - .2, -.2), at(s + .2, -.2), at(s + .2, .2)], 0, 1.28, CRM, CRM); h.block([at(s - .25, .25), at(s - .25, -.25), at(s + .25, -.25), at(s + .25, .25)], 1.28, 1.38, CRM, CRM)
        for i in range(k):
            s0, s1 = L * i / k + .2, L * (i + 1) / k - .2; y1, y2 = h.face(at(s0), at(s1)), h.face(at(s1), at(s0))
            for y in (y1, y2): [y.rect(0, y.L, z, z + .035, (.03, .03, .033), .012) for z in (.62, 1.08)]; [y.rect(y.L * (j + .5) / 13 - .011, y.L * (j + .5) / 13 + .011, .55, 1.2, (.03, .03, .033), .014) for j in range(13)]
    h.parts = P_; slut(h)
logehegn('34, logens hegn mod Brovejen', [(563.0, -163.5), (563.2, -152.2)]); logehegn('34, logens hegn mod Brovejen 2', [(563.2, -149.2), (563.2, -129.0), (561.8, -126.0), (558.8, -123.9), (537.0, -112.6)]); jern('34, logens låge', [(537.0, -112.6), (535.0, -111.6)], 1.15); logehegn('34, logens hegn 3', [(535.0, -111.6), (531.9, -110.0)]); logehegn('34, logens hegn 4', [(526.0, -107.0), (525.1, -106.5)], .5) if 0 else None
# ---- Brovejens Grill: the white kiosk with its tables
KI = (.630, .635, .620); R_ = [(558.1, -120.0), (561.4, -113.7), (555.2, -110.6), (551.9, -116.8)]; h, F = rhx(N + 'Brovejens Grill', R_, 0, 2.55, KI); fladt(h, F, 2.62, (.25, .26, .26), FELT); f, r, b, l = F; RDT = '#b3202a'
for y in (f, l): y.box(-.1, y.L + .1, 2.3, 2.85, KI, .16, 0); y.label(y.L / 2, 2.58, y.L - .5, .34, .18, 'BROVEJENS GRILL  PIZZA OG SANDWICH', RDT, '')
f.rect(.4, 4.4, 1.15, 2.15, (.05, .06, .065), .04); [f.rect(.4 + 1.33 * i - .04, .4 + 1.33 * i + .04, 1.15, 2.15, W, .06) for i in range(4)]; doer(f, 5.1, .1, 2.15, .9, W, .05, True); f.rect(5.8, 6.9, 1.15, 2.15, (.05, .06, .065), .04); MAD = ((.46, .20, .06), (.50, .34, .08), (.30, .32, .10), (.44, .12, .06), (.52, .42, .22)); [(f.rect(.45 + .62 * i, .95 + .62 * i, .5, 1.0, (.60, .59, .55), .04), f.poly([(.7 + .62 * i + .18 * math.cos(k * math.pi / 5), .75 + .17 * math.sin(k * math.pi / 5)) for k in range(10)], MAD[i % 5], .05)) for i in range(7)]
l.rect(.4, 3.0, 1.15, 2.15, (.05, .06, .065), .04); [b.rect(a, a + 1.0, 1.9, 2.15, (.05, .055, .06), .04) for a in (2.3, 4.6)]; doer(b, 1.4, .1, 2.1, .9, W, .05, None); doer(r, 3.2, .1, 2.1, .9, W, .05, None); [[y.rect(.15 * i, .15 * i + .012, .05, 2.28, (.47, .475, .46), .012) for i in range(1, int(y.L / .15))] for y in (r, b)]; slut(h, ('Brovejens Grill', 'mad', 'fast_food', f.p(5.1, 0, .8)[:2]))
def bord(n, p, v):
    h = ny(N + n); c, s = math.cos(v), math.sin(v); R = lambda x, y_: (p[0] + c * x - s * y_, p[1] + s * x + c * y_); WD = (.20, .165, .115)
    h.block([R(-.9, -.37), R(.9, -.37), R(.9, .37), R(-.9, .37)], .70, .76, WD, WD); [h.block([R(-.9, a - .13), R(.9, a - .13), R(.9, a + .13), R(-.9, a + .13)], .42, .47, WD, WD) for a in (-.72, .72)]; [h.block([R(a - .04, -.75), R(a + .04, -.75), R(a + .04, .75), R(a - .04, .75)], .32, .40, WD, WD) for a in (-.65, .65)]; [h.block([R(a - .04, b_ - .05), R(a + .04, b_ - .05), R(a + .04, b_ + .05), R(a - .04, b_ + .05)], 0, .70, WD, WD) for a in (-.65, .65) for b_ in (-.35, .35)]
    h.parts = [Polygon([R(-.8, -.6), R(.8, -.6), R(.8, .6), R(-.8, .6)])]; slut(h)
bord('Brovejens Grill, bord 1', (561.6, -118.6), 1.08); bord('Brovejens Grill, bord 2', (562.0, -115.8), 1.08) if 0 else None
# ---- lamps
pt = _blid; [lygte(1390 + i, t, o) for i, (t, o) in enumerate(((223.6, -6.4), (250.3, -6.6)))]; pt = _retv
CARS = [_bil(360 + i, *a) for i, a in enumerate(())]
EGNE = unary_union([Polygon([(499, -104), (512, -97), (523, -103), (515, -117)])])
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (615808342, 554323465, 554323464, 553474307, 615806013)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
PAVED = [(Polygon(P_), c) for P_, c in (([(504.0, -106.3), (513.0, -96.5), (527.0, -101.0), (519.0, -115.8), (514.2, -116.6), (502.0, -109.7)], (140, 132, 120)), ([(521.8, -87.5), (526.4, -92.3), (534.0, -80.2), (530.6, -79.0), (525.6, -88.6)], (132, 127, 117)), ([(532.0, -110.2), (558.0, -124.0), (556.0, -135.8), (545.2, -130.0), (542.5, -134.6), (523.0, -124.6), (514.6, -119.6), (520.0, -116.0), (526.6, -103.0)], (126, 122, 114)), ([(551.0, -117.2), (555.2, -109.8), (563.6, -113.4), (562.4, -122.5), (558.6, -121.8)], (132, 127, 117)))] + [(_P(*rk(246.9, 248.7, -11.4, -7.0)), (140, 132, 120))]
LAWNS = [_P(*rk(229, 250, 5.45, 8.3)), Polygon([pt(250.2, 5.45), pt(261, 5.45), pt(261, 7.9), pt(250.2, 8.1)]), _P(*rk(232.2, 246.7, -11.3, -8.2)), _P(*rk(249, 259.8, -11.3, -8.2)), Polygon([(557.0, -125.5), (561.6, -128.2), (562.8, -131), (562.8, -163), (552, -158), (556.3, -142.5), (557.2, -136.4), (556.2, -130)]), Polygon([(478, -97), (489.5, -103.5), (481, -118), (470, -112)])]
TREES = {2321033589: 0}; NYTRAE = [(*pt(242.0, 11.5), .8)]; ART = [(*pt(242.0, 11.5), 0, 2)]; SKILTE = []; KLASSE = {}
