# Slotsgade's west side from no. 33 to the gate house: the yellow house with the bay, no. 35 (behind scaffolding in the picture, which is left out), the old courthouse from 1878 with its stepped gables and its cobbled forecourt.
# Seen on Street View September 2025 and from the air. Guessed: backs, the courthouse's rear wings, the ground-floor windows of no. 35 (boarded up in the picture), the gable towards no. 33.
# Everything is in map metres; x on a front runs from south to north.
import nybro, nbouley4, nbouley3, nbouley2, nbouley, toldbod, stengade, slotsport, moelle, sys, types
globals().update({k: v for k, v in vars(nbouley3).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(118); N = 'Slotsgade '
JJ = sys.modules['jesjessen']; TV1 = sys.modules['tvaer']; NO = sys.modules['noerre']; E3 = sys.modules['engboul3']; TE = sys.modules['tesdorpf']; OB4 = sys.modules['oesterbrogade4']
V = [(-92.6, 271.8), (-90.8, 320.0), (-88.0, 360.0)]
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
BUND[0] = (.42, .41, .38); HK3, LYSG = (.062, .092, .026), (.072, .098, .030); HVID, SORT, GR33, KV33 = toldbod.HVID, toldbod.SORT, toldbod.GR33, toldbod.KV33; _om(toldbod, 'rude w33')
TILE = OTG
_om(moelle, 'plan_ cc fladen terning'); GRAN = moelle.GRAN
# ---- no. 33: yellow rendered house with a steep hipped tile roof and a bay window
GU, RDT, HVG = (.70, .50, .235), (.36, .035, .032), (.70, .69, .65)
h, q, L, F = hm('Slotsgade 33', (-99.95, 286.1), (-100.0, 294.9), 9.0, 3.3, GU); f, r, b, l = F; valm(h, q, 0, L, 0, 9.0, 3.3, 4.9, TILE, .35); [y.rect(0, y.L, 0, .42, HVG, .02) for y in F]; f.box(-.2, L + .2, 3.1, 3.28, HVG, .2, 0); rende(f, 3.25)
P = [f.p(x, 0, d)[:2] for x, d in ((1.35, 0), (1.75, .75), (3.75, .75), (4.15, 0))]
for a, b_ in zip(P, P[1:]): y = h.face(a, b_); y.rect(0, y.L, 0, .55, HVG, .02); y.rect(0, y.L, .55, 1.35, GU); y.rect(0, y.L, 1.35, 3.0, HVID); n = 3 if y.L > 1.5 else 1; [y.window((i + .5) * y.L / n, 1.45, 2.9, y.L / n - .1, 2, 3, HVID, .04, .03) for i in range(n)]; y.box(0, y.L, 1.27, 1.37, HVID, .06, 0); y.box(0, y.L, 2.98, 3.12, HVID, .08, 0)
h.slope([(*P[0], 3.3), (*P[1], 3.12), (*P[2], 3.12), (*P[3], 3.3)], (.40, .42, .43)); doer(f, 6.0, .35, 2.4, .9, RDT, .05); [f.rect(5.68 + .36 * i, 5.96 + .36 * i, .55 + .6 * j, 1.0 + .6 * j, (.26, .025, .024), .075) for i in (0, 1) for j in (0, 1, 2)]; f.box(5.1, 6.95, 2.72, 2.88, HVG, .45, 0); [f.box(x, x + .14, 2.35, 2.72, HVG, .3, 0) for x in (5.2, 6.7)]; f.label(6.03, 2.56, .3, .12, .03, '33', '#f4f4f4', '#3a5a8c'); [f.box(5.3, 6.7, 0, .33 - .16 * i, (.36, .17, .11), .4 + .3 * i, 0) for i in (0, 1)]
gkv(h, f, 3.9, 3.85, 1.6, 1.15, .55, 2.6, GU, TILE, 1.1, 4.1, 4.85, 4, 2, -.75, HVID, GU, .2); u = [f.p(x, z, -(z - 3.3) * .92 + .06) for x, z in ((5.15, 4.15), (5.7, 4.15), (5.7, 4.75), (5.15, 4.75))]; h.quad(u, (.05, .06, .075)); skorst(h, f, 3.4, 3.9, 7.2, 8.9, (.56, .42, .22), .75)
[(y.window(x, 1.2, 2.5, 1.0, 2, 3, HVID, .07, .05)) for y in (r, l, b) for x in (2.2, 6.4)]; slut(h)
stk = lambda a, b_: [O4.ror(ST_, (a[0] + (b_[0] - a[0]) * k / n_, a[1] + (b_[1] - a[1]) * k / n_), .03, .03, .55, (.74, .74, .73), 4) for n_ in (max(2, int(math.dist(a, b_) / .13)),) for k in range(n_ + 1)]; ST_ = ny(N + '33, det hvide stakit')
for a, b_ in (((-99.05, 286.1), (-99.05, 288.9)), ((-99.05, 290.3), (-99.05, 291.9)), ((-99.05, 293.2), (-99.05, 295.1))): stk(a, b_); y = ST_.face(a, b_); y.box(0, y.L, .18, .24, (.72, .72, .71), .03, 0); y.box(0, y.L, .42, .48, (.72, .72, .71), .03, 0)
ST_.parts = [Point(-99.4, 288).buffer(.05)]; slut(ST_)
[busk('33, busk %d' % i, p, w, z, c, 17380 + i) for i, (p, w, z, c) in enumerate((((-99.5, 287.0), 1.1, 1.0, (.055, .095, .045)), ((-99.5, 291.2), .8, .95, (.11, .125, .04)), ((-99.5, 294.1), 1.2, 1.0, (.09, .125, .05))))]
h, F = rhx('33, portpillen', [(-99.6, 295.1), (-99.5, 297.0), (-100.2, 297.0), (-100.3, 295.1)], 0, 2.2, GU); [y.rect(0, y.L, 0, .25, HVG, .02) for y in F]; F[0].rect(.75, 1.4, .1, 1.95, (.33, .215, .10), .03); h.slope([(-99.2, 295.0, 2.2), (-99.1, 297.15, 2.2), (-99.95, 297.15, 2.7), (-100.05, 295.0, 2.7)], TILE); h.slope([(-100.7, 297.15, 2.2), (-100.8, 295.0, 2.2), (-100.05, 295.0, 2.7), (-99.95, 297.15, 2.7)], TILE); slut(h)
plk('35, porten', [(-100.3, 297.0), (-100.3, 299.3)], 1.9, (.30, .20, .10))

# ---- no. 35: two storeys in grey-brown render over a bossed ground floor
SAN, SANL = (.42, .345, .255), (.47, .395, .29)
h, q, L, F = hm('Slotsgade 35', (-99.3, 299.3), (-98.65, 317.7), 10.4, 6.15, SAN); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.4, 6.15, 4.0, TILE, 's', SAN, .3); f.rect(0, L, 0, 2.5, SANL, .03); [f.rect(0, L, z, z + .03, (.32, .265, .19), .035) for z in (.35, .78, 1.21, 1.64, 2.07)]; f.box(0, L, 2.45, 2.66, SANL, .1, 0); f.box(-.1, L + .1, 5.85, 6.12, (.50, .44, .35), .28, 0); [y.rect(0, y.L, 0, .3, (.20, .19, .175), .045) for y in F]
for x in (2.2, 4.1, 6.05, 8.15, 10.2, 12.3, 14.4, 16.55): f.rect(x - .82, x + .82, 2.72, 5.2, HVG, .035); f.window(x, 2.95, 4.95, 1.15, 2, 4, HVID, .1, .05); f.box(x - .85, x + .85, 2.7, 2.84, HVG, .1, 0)
for x in (8.1, 10.25, 14.5, 16.7): f.poly([(x - .6, .5), (x + .6, .5), (x + .6, 1.72), (x + .3, 1.88), (x - .3, 1.88), (x - .6, 1.72)], (.27, .165, .10), .045); f.window(x, .58, 1.7, 1.0, 2, 3, (.60, .59, .56), .07, .06)
f.poly([(11.75, .1), (12.95, .1), (12.95, 1.95), (12.65, 2.14), (12.05, 2.14), (11.75, 1.95)], (.09, .055, .045), .05); [f.rect(11.85 + .53 * i, 12.3 + .53 * i, .3, 1.75, (.13, .08, .062), .06) for i in (0, 1)]
[f.rect(a, b_, .1, 2.42, HVG, .05) for a, b_ in ((.5, 1.2), (2.6, 3.15), (6.3, 6.6))]; f.rect(3.2, 4.3, .1, 2.35, (.58, .59, .59), .05); f.rect(3.3, 4.2, .25, 2.2, GLASS, .06); f.rect(4.4, 6.25, .4, 2.35, (.44, .55, .50), .06); f.rect(1.25, 2.55, .5, 2.3, GLASS, .055)
for x, w, zz in ((2.8, 1.1, ((.5, 2.0), (3.2, 5.1))), (6.9, .95, ((.6, 2.0), (3.3, 5.1)))): [(r.window(x, a, b_, w, 2, 3, HVID, .08, .05), r.box(x - w / 2 - .05, x + w / 2 + .05, a - .1, a, (.33, .28, .21), .07, 0)) for a, b_ in zz]
[(r.rect(x - .6, x + .6, 6.35, 7.95, (.085, .065, .05), .04), [r.rect(x - .55, x + .55, 6.5 + .22 * i, 6.56 + .22 * i, (.16, .125, .095), .05) for i in range(7)]) for x in (4.0, 6.3)]; [b.window(x, z, z + 1.4, 1.0, 2, 3, HVID, .08, .05) for x in (2, 5, 8, 11, 14, 16.5) for z in (.8, 3.4)]
for x in (5.1, 9.2, 13.3): gkv(h, f, x, 6.9, 1.3, .95, .14, 2.2, (.60, .60, .58), (.42, .43, .43), 1.0, 7.05, 7.7, 3, 2, -1.3, HVID, None, .1)
skorst(h, f, 6.9, 5.2, 9.3, 11.0, B(.30, .125, .08), .7); [O4.ror(h, f.p(x, 0, .12)[:2], .05, 0, 5.9, (.42, .42, .41), 7) for x in (.2, L - .2)]; slut(h)

# ---- the old courthouse, 1878: red brick, dark tile roof, stepped gables with small copper caps, a tall portal bay in the middle
RT, RTM, KOB, TGD, SOK = B(.330, .125, .078), B(.245, .090, .058), (.20, .25, .225), (.115, .105, .098), (.24, .23, .215); HT = 9.3
h, q, L, F = hm('det gamle tinghus', (-106.9, 322.0), (-106.5, 345.3), 10.4, HT, RT); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.4, HT, 5.4, TGD, 's', RT, .0); [(y.rect(0, y.L, 0, .75, SOK, .05), y.box(0, y.L, .75, .9, RTM, .05, 0), y.box(0, y.L, 8.75, 8.95, RTM, .08, 0), y.box(0, y.L, 8.95, HT + .08, RTM, .18, 0), [y.box(.1 + .32 * i, .24 + .32 * i, 8.5, 8.75, RTM, .08, 0) for i in range(int(y.L / .32))]) for y in F]
f.rect(0, L, 4.65, 5.5, RTM, .03); f.box(0, L, 5.45, 5.62, RTM, .1, 0); f.box(0, L, 4.55, 4.68, RTM, .1, 0); [f.rect(.15 + .3 * i, .3 + .3 * i, 4.75, 5.38, B(.33, .125, .08), .05) for i in range(int(L / .3))]
def tinde(p, z0, z1, w=.5, c=RT): h.block([(p[0] - w / 2, p[1] - w / 2), (p[0] + w / 2, p[1] - w / 2), (p[0] + w / 2, p[1] + w / 2), (p[0] - w / 2, p[1] + w / 2)], z0, z1, c, RTM); k = [(p[0] + s * w * .42, p[1] + t * w * .42) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; [h.slope([(*a, z1), (*b_, z1), (*p, z1 + .6), (*p, z1 + .6)], KOB) for a, b_ in zip(k, k[1:] + k[:1])]
def trappegavl(x0, x1, W_, e, rise, n=4, qq=None):                                                               # stepped gable: brick slabs climbing to the ridge, a capped pinnacle on every step
    qq = qq or q; c = W_ / 2
    for i in range(n):
        d0, d1 = c * i / n, W_ - c * i / n; h.block(cc([qq(x0, d0), qq(x1, d0), qq(x1, d1), qq(x0, d1)]), e - .1 if i == 0 else e + rise * i / n - .1, e + rise * (i + 1) / n + .35, RT, RTM)
        for d in ((d0 + .28, d1 - .28)): tinde(qq((x0 + x1) / 2, d), e + rise * (i + 1) / n + .3, e + rise * (i + 1) / n + 1.1, .48)
trappegavl(-.05, .5, 10.4, HT, 5.4); trappegavl(L - .5, L + .05, 10.4, HT, 5.4)
def bue(y, x, z0, z1, w, c, o, n=8): r_ = w / 2; y.poly([(x - r_, z0), (x + r_, z0)] + [(x + r_ * math.cos(math.pi * i / n), z1 - r_ + r_ * math.sin(math.pi * i / n)) for i in range(n + 1)], c, o)
def buevin(y, x, z0, z1, w, o=.0): bue(y, x, z0 - .08, z1 + .2, w + .4, RTM, .03 + o); bue(y, x, z0, z1, w, HVID, .05 + o); bue(y, x, z0 + .08, z1 - .08, w - .16, GLASS, .065 + o); [y.rect(x - w / 2 + .05, x + w / 2 - .05, z0 + (z1 - z0) * k, z0 + (z1 - z0) * k + .05, HVID, .075 + o) for k in (.25, .5, .74)]; y.rect(x - .035, x + .035, z0, z1 - .05, HVID, .075 + o); y.box(x - w / 2 - .12, x + w / 2 + .12, z0 - .16, z0 - .04, SOK, .1 + o, 0)
[buevin(f, x, 5.85, 8.2, 1.25) for x in (1.9, 4.05, 6.2, 17.1, 19.2, 21.3)]
for x in (2.9, 6.4, 17.0, 20.9): bue(f, x, 1.6, 3.75, 1.35, RTM, .03); f.window(x, 1.75, 3.45, 1.0, 2, 3, HVID, .08, .05); f.box(x - .62, x + .62, 1.58, 1.72, SOK, .1, 0)
[f.window(x, .2, .62, .7, 1, 1, (.3, .3, .29), .04, .06) for x in (2.9, 6.4, 17.0, 20.9)]
# the portal bay
X0, X1, PC = 8.55, 15.1, 11.83; y = h.face(f.p(X0, 0, .75)[:2], f.p(X1, 0, .75)[:2]); W_ = X1 - X0; qp = lambda x, d: q(X0 + x, -.75 + d); h.block(cc([qp(0, 0), qp(W_, 0), qp(W_, 3.2), qp(0, 3.2)]), 0, 12.2, RT, RTM); y.rect(0, W_, 0, .75, SOK, .03); [y.box(0, W_, z, z + .16, RTM, .08, 0) for z in (4.6, 11.95)]
h.parts.append(Polygon(cc([qp(0, 0), qp(W_, 0), qp(W_, 1), qp(0, 1)]))); CX = W_ / 2
for a, z1 in ((.28, 12.9), (1.25, 13.2), (1.95, 14.6), (2.55, 15.1)):
    if a > .5: h.block(cc([qp(a - .3, 0), qp(W_ - a + .3, 0), qp(W_ - a + .3, .55), qp(a - .3, .55)]), 12.1, z1 - .35 - (.4 if a > 2 else 0) if a < 2.5 else 15.0, RT, RTM)
    [tinde(qp(s, .28), 11.9, z1 + .25, .46) for s in (a, W_ - a)]
[y.box(x - .22, x + .22, .75, 12.2, RT, .14, 0) for x in (.28, W_ - .28)]
bue(y, CX, 5.6, 11.5, 3.7, RTM, .03); bue(y, CX, 5.6, 11.15, 3.1, B(.20, .072, .045), .045); bue(y, CX, 8.75, 11.05, 2.85, (.37, .36, .33), .06); y.rect(CX - 1.5, CX + 1.5, 8.6, 8.78, RTM, .08); rund(y, CX, 9.75, .62, (.45, .44, .40), .075); rund(y, CX, 9.75, .4, (.30, .295, .27), .085)
[buevin(y, CX + s * .72, 6.05, 8.3, 1.1, .03) for s in (1, -1)]; y.label(CX, 12.45, 1.1, .36, .07, '1878', '#d8c9b4', '#6a2a1c')
# the porch with its pointed little gable, lanterns and steps
V0, V1 = CX - 2.1, CX + 2.1; yp = h.face(qp(V0, -1.35), qp(V1, -1.35)); WP = V1 - V0
[h.block(cc([qp(a, -1.35), qp(b_, -1.35), qp(b_, 0), qp(a, 0)]), 0, 4.4, RT, RTM) for a, b_ in ((V0, V0 + .85), (V1 - .85, V1))]; h.block(cc([qp(V0, -1.35), qp(V1, -1.35), qp(V1, 0), qp(V0, 0)]), 4.35, 5.55, RT, RTM); [h.parts.append(Polygon(cc([qp(a, -1.3), qp(b_, -1.3), qp(b_, 0), qp(a, 0)]))) for a, b_ in ((V0, V0 + .8), (V1 - .8, V1))]
yp.poly([(.85, 4.4), (.85, 3.3)] + [(WP / 2 - 1.25 * math.cos(math.pi * i / 10), 3.3 + 1.05 * math.sin(math.pi * i / 10)) for i in range(11)] + [(WP - .85, 3.3), (WP - .85, 4.4)], RT, 0); [yp.box(x, x + .2, 4.5, 5.5, RTM, .07, 0) for x in [.15 + .42 * i for i in range(10)]]; yp.box(-.05, WP + .05, 5.5, 5.68, RTM, .14, 0); [yp.box(x - .3, x + .3, 4.3, 4.5, RTM, .1, 0) for x in (.42, WP - .42)]
[tinde(qp(s, -1.1), 5.5, 6.1, .42) for s in (V0 + .22, V1 - .22)]; bue(y, CX, .55, 4.0, 2.3, HVID, .05); [(y.rect(CX + s * .52 - .44, CX + s * .52 + .44, .65, 1.6, (.56, .55, .52), .065), y.rect(CX + s * .52 - .4, CX + s * .52 + .4, 1.7, 3.1, GLASS, .065), y.rect(CX + s * .52 - .03, CX + s * .52 + .03, 1.7, 3.1, HVID, .075)) for s in (1, -1)]; bue(y, CX, 3.2, 3.85, 1.9, GLASS, .066)
[h.block(cc([qp(CX - 1.2 - .25 * i, -1.5 - .32 * i), qp(CX + 1.2 + .25 * i, -1.5 - .32 * i), qp(CX + 1.2 + .25 * i, 0), qp(CX - 1.2 - .25 * i, 0)]), 0, .54 - .18 * i, (.44, .43, .40)) for i in range(3)]; [(h.block([(p[0] - .13, p[1] - .13), (p[0] + .13, p[1] - .13), (p[0] + .13, p[1] + .13), (p[0] - .13, p[1] + .13)], 3.5, 3.95, (.62, .60, .48), (.05, .06, .055))) for p in (qp(V0 + .2, -1.6), qp(V1 - .2, -1.6))]
[gkv(h, f, x, 10.5, 1.0, .9, .35, 1.5, HVID, TGD, .7, 10.65, 11.3, 2, 2, -1.7, HVID, None, .12) for x in (5.3, 18.4)]; skorst(h, f, 19.6, 5.2, 13.6, 16.0, RT, .95); [b.window(x, z, z + 1.9, 1.1, 2, 3, HVID, .08, .05) for x in (2.5, 6, 10, 14, 18, 21) for z in (1.7, 5.9)]; [r.window(x, 1.75, 3.45, 1.0, 2, 3, HVID, .08, .05) for x in (3, 7)]; slut(h)
# rear wings (guessed): the tall north wing with stepped gables, the old jail
h, q, L, F = hm('tinghuset, nordfløjen', (-110.2, 338.0), (-110.1, 349.9), 12.2, 9.0, RT); f, r, b, l = F; sadel(h, q, 0, L, 0, 12.2, 9.0, 6.0, TGD, 's', RT, 0); trappegavl(L - .5, L + .05, 12.2, 9.0, 6.0, 5); [y.rect(0, y.L, 0, .7, SOK, .04) for y in F]; [y.box(0, y.L, 8.75, 9.05, RTM, .15, 0) for y in (f, b)]
[buevin(r, x, z, z + 2.2, 1.15) for x in (1.6, 4.6, 7.6, 10.6) for z in (1.6, 5.3)]; [buevin(f, x, z, z + 2.2, 1.15) for x in (9.3,) for z in (1.6, 5.3)]; [buevin(b, x, z, z + 2.2, 1.15) for x in (2, 6, 10) for z in (1.6, 5.3)]; bue(r, 6.1, 10.0, 12.4, 1.2, GLASS, .05); slut(h)
h, q, L, F = hm('tinghuset, den gamle arrest', (-124.8, 326.2), (-124.8, 340.6), 37.0, 6.8, RT); sadel(h, q, 0, L, 0, 37.0, 6.8, 4.2, TGD, 'd', RT, .2); [y.box(0, y.L, 6.5, 6.8, RTM, .12, 0) for y in F]; [(y.window(x, z, z + .8, 1.0, 3, 1, (.45, .45, .43), .06, .05), y.box(x - .6, x + .6, z - .12, z, SOK, .08, 0)) for y in (F[1], F[3]) for x in [2.4 + 2.9 * i for i in range(12)] for z in (1.9, 4.8)]; slut(h)
h, F = rhx('tinghuset, mellembygningen', [(-124.8, 330.0), (-117.3, 330.0), (-117.3, 337.9), (-124.8, 337.9)], 0, 5.2, RT); plan_(h, [y.a for y in F], 5.25, FELT); slut(h)
h, q, L, F = hm('Slotsgade 35, baghuset', (-109.2, 312.9), (-109.3, 317.7), 13.8, 3.6, SAN); sadel(h, q, 0, L, 0, 13.8, 3.6, 2.2, TILE, 'd', SAN, .2); [F[1].window(x, 1.2, 2.5, 1.1, 2, 3, HVID, .07, .05) for x in (2, 5, 8, 11)]; slut(h)
plk('porten til gården', [(-109.4, 318.6), (-109.0, 322.0)], 2.6, (.24, .05, .035))

# ---- the forecourt: cobbles between granite posts, two big maples, the garden bed and the gravel drive in the north
N = 'tinghuset, '; FP = [(-106.0, 322.3), (-108.8, 322.0), (-108.9, 318.7), (-99.0, 318.2), (-96.9, 319.5), (-96.4, 344.0), (-99.2, 345.0), (-105.7, 345.0), (-105.6, 338.0), (-104.9, 337.3), (-104.9, 330.4), (-105.9, 330.2)]; fladen('forpladsens brosten', FP, .06, (.375, .35, .305), 88, .24, (.20, .185, .16), .3)
fladen('klinkestien til porten', [(-97.0, 332.8), (-96.9, 334.9), (-103.0, 334.8), (-103.0, 332.7)], .068, (.33, .17, .12), 88, .16, (.20, .11, .08))
[terning('granitpælen %d' % i, p, .22, .72) for i, p in enumerate(((-101.3, 325.4), (-100.7, 327.6), (-98.4, 327.5), (-98.5, 325.3), (-100.0, 338.9), (-97.9, 339.0), (-97.8, 341.3), (-100.0, 341.4)))]
HKT = (.055, .085, .030); [busk('bedet mod nord, busk %d' % i, p, w, z, HKT if i % 2 else (.085, .115, .042), 17390 + i) for i, (p, w, z) in enumerate((((-98.6, 345.9), 1.6, 1.5), ((-100.3, 346.2), 2.0, 2.3), ((-102.2, 346.4), 1.9, 1.7), ((-104.4, 346.3), 1.8, 1.4)))]
plk('det sorte stakit', [(-98.3, 347.5), (-104.6, 347.9)], 1.15, (.032, .030, .030)); plk('lågen mod gården', [(-107.1, 350.0), (-107.0, 354.5)], 1.9, (.20, .155, .115))
h = ny(N + 'elskabet'); [h.block([(x - .3, y_ - .45), (x + .05, y_ - .45), (x + .05, y_ + .45), (x - .3, y_ + .45)], 0, z, (.27, .28, .23)) for x, y_, z in ((-97.5, 346.1, 1.0),)]; h.parts = [Point(-97.6, 346.1).buffer(.3)]; slut(h)
N = 'Slotsgade vest '; [staak(70 + i, p, d, 7.8, 1.6) for i, (p, d) in enumerate((((-98.2, 295.2), (1, 0)), ((-97.4, 319.0), (1, 0)), ((-97.4, 347.6), (1, 0))))]
def skiltskab(p, t): h = ny(N + t); [h.block([(p[0] - .03, p[1] + e - .03), (p[0] + .03, p[1] + e - .03), (p[0] + .03, p[1] + e + .03), (p[0] - .03, p[1] + e + .03)], 0, .85, (.3, .3, .3)) for e in (-.3, .3)]; y = h.face((p[0] + .05, p[1] - .4), (p[0] + .05, p[1] + .4)); y.rect(0, .8, .45, .95, (.72, .72, .70), 0); y.rect(.05, .75, .5, .58, (.10, .22, .45), .01); h.parts = [Point(p).buffer(.05)]; slut(h)
skiltskab((-104.3, 327.5), 'det lille skilt 0'); skiltskab((-104.3, 340.3), 'det lille skilt 1')

def bil(i, x, y, v): return (x, y, math.radians(v), 8611 + i * 977)
CARS = [bil(490, -103.0, 324.7, 78), bil(491, -102.2, 342.2, 84)]; TREES = {}; NYTRAE = [(-99.7, 326.4, 1.0), (-98.9, 340.2, 1.12), (-97.3, 348.7, .8)]; ART = [(x, y, 0, 0) for x, y, _ in NYTRAE]; SKILTE = []; STRIBER = []; KLASSE = {}
OSM = (615807166, 615807600); CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]; LAWNS = [Polygon([(-98.2, 345.2), (-105.5, 345.5), (-105.5, 347.8), (-98.2, 347.4)]), Polygon([(-101.5, 286.0), (-109.5, 286.0), (-109.5, 298.5), (-101.5, 298.5)])]
PAVED = [(Polygon([(-109, 318), (-96.5, 318), (-96.5, 345.2), (-109, 345.2)]), (122, 115, 103)), (Polygon([(-96.8, 348.2), (-106.9, 348.4), (-107, 354.8), (-96.8, 355.0)]), (150, 147, 140))]
EGNE = Polygon([(-110, 284), (-96.0, 284), (-96.0, 355), (-110, 355)])
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
