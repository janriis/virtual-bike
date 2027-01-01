# Tværgade from Østerbrogade to Nørregade, the east side: Farvergaarden (4), Well-being by Betina (6), Royal Cut (8), John Ole Hansen (10), the Teilmann gate, Danmission's long wall, nos. 14-18, Borgerstiftelsen (24).
# Seen on Street View October 2025. (Østerbrogade 1, Matas, Danmission and Folketidende are in gadehuse.py and huse.py.)
# Guessed: all backs and yards, what lies behind the papered and boarded shop windows, the roof of no. 14, the crown of the hedge at Nørregade.
import tvaer as TV1, sys, types
globals().update({k: v for k, v in vars(TV1).items() if not k.startswith('__')})
JJ = sys.modules['jesjessen']; J2 = sys.modules['jesjessen2']; GL = sys.modules['groenland']
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(98)
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kl nord syd rh _P M hajer liste krat roere fladh skab kugle'); _om(J2, '_flade _ring'); _om(TV1, 'hm')
oe = lambda t: -7.1 + (t - 23) * .0602 if t < 57.8 else -5.0 + (t - 57.8) * .02
def ost(n, t0, t1, D, e, c, o=None): return (*hm(n, pt(t1, oe(t1) if o is None else o), pt(t0, oe(t0) if o is None else o), D, e, c), lambda t: (t1 - t) * math.dist(pt(t1, oe(t1) if o is None else o), pt(t0, oe(t0) if o is None else o)) / (t1 - t0))
pt = _retv
MS4, BG4 = B(.420, .145, .085), (.185, .215, .255)

# ================= no. 4, Farvergaarden: brick over a blue-grey ground floor, three dormers with small balconies, the gateway
h, q, L, F, X = ost('4, Farvergaarden', 24.4, 34.7, 9.0, 5.75, MS4); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.0, 5.75, 3.2, (.17, .115, .09), 's', MS4, .1); [bd(y, 0, 2.95, BG4, .02) for y in (f,)]; plint((f,), .3, (.05, .055, .065)); rende(f, 5.78)
vv(f, X, [(31.3, 32.85), (26.85, 28.1)], .7, 2.25, 2, 2, W); doer(f, X(29.9), .25, 2.25, 1.0, W, .05, None); f.rect(X(30.25), X(29.55), .5, 2.1, GLB, .075); trappe_(f, X(29.9), 1.3, .22, (.34, .34, .34), 1); f.rect(X(30.9), X(30.6), 1.35, 1.5, (.55, .56, .57), .04)
f.rect(X(25.95), X(24.55), 0, 2.5, (.012, .013, .015), .03); [f.rect(X(25.9) + .14 * i, X(25.9) + .14 * i + .03, .1, 2.05, (.05, .052, .055), .05) for i in range(10)]; f.rect(X(25.95), X(24.55), 2.02, 2.08, (.05, .052, .055), .055); f.label(X(25.0), 2.72, 1.15, .28, .05, 'Farvergaarden', '#171a1e', ''); f.label(X(25.95), 2.72, .2, .22, .05, '4', '#171a1e', ''); f.box(X(26.3), X(25.98), 1.25, 1.75, (.50, .51, .52), .2, 0)
cv(f, X, (32.05, 29.0, 26.3), 1.35, 3.95, 5.0, 1, 1, W, (.13, .07, .05)); [f.box(X(t) - .05, X(t) + .05, 3.05, 3.2, (.42, .42, .41), .2, 0) for t in (34.0, 32.2, 30.4, 28.6, 26.8, 25.1)]
for t in (32.0, 29.0, 26.3):
    x = X(t); f.rect(x - .75, x + .75, 5.3, 6.9, (.10, .11, .125), .06); f.window(x, 5.4, 6.75, 1.25, 2, 1, W, .07, .08); flad(h, f, x, 5.75, 1.5, 1.15, 1.6, (.10, .11, .125), 1.2, 5.85, 6.75, 2, .05, W, (.12, .13, .14)); f.poly([(x + .82 * math.cos(math.pi * i / 8), 6.88 + .24 * math.sin(math.pi * i / 8)) for i in range(9)], (.11, .12, .13), .1); [f.rect(x - .74 + .1 * i, x - .715 + .1 * i, 5.3, 6.1, (.03, .032, .035), .16) for i in range(15)]; [f.rect(x - .76, x + .76, z, z + .04, (.03, .032, .035), .165) for z in (5.28, 6.08)]
bagside(b, 1.0, 2.2); bagside(b, 3.8, 5.0); slut(h)
stakit('4, den sorte foldelåge', [(21.4, -7.4), (24.3, -7.15)], 2.1, (.035, .037, .040), .03, .09)

# ================= no. 6, Well-being by Betina: pale beige, red-brown frames, a gable with a round hole
BE6, RF6 = (.60, .545, .490), (.300, .060, .040)
h, q, L, F, X = ost('6, Well-being by Betina', 34.7, 43.7, 9.0, 5.45, BE6); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.0, 5.45, 2.9, (.20, .16, .125), 's', BE6, .1); g = h.face(f.p(0, 0, .03)[:2], f.p(L, 0, .03)[:2]); sadel(h, Q(f.p(X(41.2), 0, .03)[:2], f.p(X(36.5), 0, .03)[:2]), 0, 4.7, 0, 4.4, 5.45, 1.85, (.20, .16, .125), 'd', BE6, .12, (.66, .62, .57))
f.poly([(X(38.85) + .2 * math.cos(i * math.pi / 8), 6.45 + .16 * math.sin(i * math.pi / 8)) for i in range(16)], (.16, .11, .08), .07); plint((f,), .35, SOP); bd(f, 3.22, 3.3, (.64, .59, .53), .03); [f.box(a, b_, 5.3, 5.47, (.20, .21, .22), .22, .05) for a, b_ in ((0, X(41.3)), (X(36.4), L))]
vv(f, X, [(41.65, 42.95)], 4.0, 5.1, 2, 2, RF6, (.70, .68, .65)); vv(f, X, [(38.05, 39.75), (35.55, 37.0)], 3.95, 5.1, 3, 2, RF6, (.70, .68, .65))
f.rect(X(43.1), X(41.75), 0, 2.65, (.26, .235, .215), .025); f.rect(X(42.95), X(42.0), .62, 2.55, (.075, .065, .058), .04); [f.box(X(43.1), X(41.75), 0, .6 - .2 * i, (.33, .33, .32), .12 + .22 * i, 0) for i in range(3)]; f.box(X(41.55), X(41.2), 2.05, 2.15, (.05, .06, .06), .2, 0); f.label(X(41.35), 1.7, .16, .26, .05, '6', '#5a3c1c', '')
for a, b_ in ((38.45, 41.0), (35.5, 38.0)):
    u, v = X(b_), X(a); f.rect(u, v, .65, 2.75, RF6, .05); f.rect(u + .09, v - .09, .74, 2.66, (.036, .046, .048), .065); f.box(u - .05, v + .05, .52, .65, (.33, .30, .27), .12, 0); m = (u + v) / 2
    [f.poly([(m + .72 * math.cos(k), 1.74 + .72 * math.sin(k)), (m + .745 * math.cos(k), 1.74 + .745 * math.sin(k)), (m + .745 * math.cos(k + .2), 1.74 + .745 * math.sin(k + .2)), (m + .72 * math.cos(k + .2), 1.74 + .72 * math.sin(k + .2))], W, .08) for k in [i * math.pi / 16 for i in range(32) if i not in (3, 4, 12, 13)]]; f.label(m, 1.98, 1.3, .24, .085, 'Well-being by', '#eef0f0', ''); f.label(m, 1.62, 1.0, .36, .085, 'Betina', '#eef0f0', ''); f.label(m, 1.3, 1.0, .09, .085, 'Din massage & wellness behandler', '#dfe3e3', '')
bagside(b, 1.0, 2.2); bagside(b, 3.8, 5.0); roere(f, (L - .08,), 5.3); slut(h)

# ================= no. 8: dark yellow-brown brick, a three-storey middle, travertine over the old shop fronts; Royal Cut No. 1
GB8, GBD, TRA, GRM = B(.240, .185, .098), B(.170, .130, .075), (.57, .525, .475), (.040, .062, .056)
h, q, L, F, X = ost('8, Royal Cut No. 1 og de tomme butikker', 43.7, 58.1, 10.0, 6.3, GB8); f, r, b, l = F; x0, x1 = X(55.1), X(47.4)
for a, b_ in ((0, x0), (x1, L)): sadel(h, q, a, b_, 0, 10.0, 6.3, 3.0, (.105, .10, .10), 's', GB8, .08); f.box(a, b_, 6.14, 6.33, (.12, .115, .11), .28, 0)
E_ = mur(h, q, x0, x1, 0, 10.0, 6.3, 9.0, GB8); fladt(h, E_, 9.1, (.13, .125, .12), FELT); E_[0].box(-.15, E_[0].L + .15, 8.85, 9.12, (.125, .12, .11), .38, 0)
for x in (0, x0 - .25, x1 - .25, L - .5): zt = 8.9 if 0 < x < L - 1 else 6.2; f.rect(x, x + .5, 3.75, min(zt, 6.3), GBD, .05); [f.box(x, x + .5, 3.8 + .36 * i, 4.06 + .36 * i, GBD, .11, 0) for i in range(int((zt - 3.8) / .36))]
vin3 = lambda c, w, z0, z1: (f.rect(X(c) - w / 2 - .1, X(c) + w / 2 + .1, z1 + .02, z1 + .22, GBD, .03), win(f, X(c) - w / 2, X(c) + w / 2, z0, z1, 2, 2, W, (.11, .09, .07)))
[vin3(c, w, 4.2, 5.75) for c, w in ((56.55, 1.5), (53.7, 1.3), (51.3, 1.3), (49.0, 1.3), (45.55, 1.6))]; [(E_[0].window(X(c) - x0, 6.75, 8.15, 1.3, 2, 2, W, .08, .05), E_[0].box(X(c) - x0 - .75, X(c) - x0 + .75, 6.6, 6.73, (.11, .09, .07), .1, 0)) for c in (53.7, 51.3, 49.0)]
[flad(h, f, X(c), 6.6, 1.3, 1.3, 2.2, (.14, .14, .135), 1.0, 6.8, 7.75, 2, -.35, W, (.13, .13, .13)) for c in (56.5, 45.6)]
bd(f, 2.85, 3.75, TRA, .06); [f.rect(0, L, z, z + .012, (.33, .30, .27), .067) for z in (3.15, 3.45)]; [f.rect(.75 * i + .37 * (k % 2), .75 * i + .37 * (k % 2) + .012, 2.85 + .3 * k, 3.15 + .3 * k, (.33, .30, .27), .067) for k in range(3) for i in range(1, int(L / .75))]; f.box(0, L, 2.72, 2.85, (.11, .115, .12), .13, 0); f.rect(0, L, 0, 2.72, (.055, .040, .032), .012)
def under(a, b_): f.rect(X(b_), X(a), .0, .42, GRM, .07); f.rect(X(b_), X(a), .42, .66, TRA, .07)
# Royal Cut: glass front with a red and blue frame, the barber pole, the door
under(44.25, 47.05); u, v = X(47.05), X(44.25); f.rect(u, v, .62, 2.66, (.42, .43, .43), .08); f.rect(u + .07, v - .07, .7, 2.58, (.032, .040, .042), .095); f.rect(u, v, .6, .7, (.52, .035, .030), .1); [f.rect(a, a + .09, z0, z1, c, .1) for a in (u, v - .09) for z0, z1, c in ((.7, 1.45, (.52, .035, .030)), (1.45, 2.3, (.030, .200, .520)))]
m = (u + v) / 2; f.label(m, 1.72, 2.1, .32, .115, 'ROYAL CUT NO.1', '#e9edee', ''); [f.rect(m - w, m + w, z, z + .025, W, .11) for w, z in ((.62, 1.5), (.35, 1.42), (.62, 1.95), (.3, 2.05))]; f.label(X(46.85), 2.42, .12, .16, .115, '8', '#f2f2f0', ''); [f.poly([(v - .55 + d_ + .17 * math.cos(k * math.pi / 4), .92 + .2 * math.sin(k * math.pi / 4)) for k in range(8)], (.05, .10, .035), .105) for d_ in (0, -.4)]
f.rect(X(48.3), X(47.3), .05, 2.6, (.030, .165, .330), .03); f.rect(X(48.2), X(47.45), .05, 2.5, (.020, .022, .024), .045); O4.ror(h, f.p(X(44.0), 0, .32)[:2], .1, 1.95, 2.7, (.66, .66, .65), 12); O4.ror(h, f.p(X(44.0), 0, .32)[:2], .135, 1.86, 1.95, (.44, .45, .46), 12); O4.ror(h, f.p(X(44.0), 0, .32)[:2], .135, 2.7, 2.8, (.44, .45, .46), 12); [O4.ror(h, f.p(X(44.0), 0, .32)[:2], .104, 2.0 + .16 * i, 2.07 + .16 * i, ((.55, .04, .035), (.04, .10, .42))[i % 2], 12) for i in range(4)]; f.box(X(44.0) - .03, X(44.0) + .03, 2.74, 2.8, (.4, .41, .42), .32, 0)
# the empty shop behind green paper, its brown doors, the boarded window to the north
f.rect(X(49.25), X(48.5), .05, 2.6, (.085, .048, .032), .035); f.rect(X(49.1), X(48.65), .35, 1.95, (.24, .215, .175), .045); under(49.4, 53.3); u, v = X(53.3), X(49.4); f.rect(u, v, .62, 2.66, (.100, .052, .036), .08); f.rect(u + .08, v - .08, .72, 2.1, (.27, .285, .175), .095); f.rect(u + .08, v - .08, 1.92, 2.12, (.045, .052, .050), .1); f.rect(u + .05, v - .05, 2.2, 2.6, (.60, .60, .59), .1); R8 = random.Random(8); [f.poly([(a, .75), (a + .05, .75), (a + d_ + .05, 1.9), (a + d_, 1.9)], (.235, .25, .15), .1) for a, d_ in [(u + .3 + .45 * i, R8.uniform(-.25, .25)) for i in range(8)]]
f.rect(X(54.1), X(53.4), .05, 2.6, (.085, .048, .032), .035); f.rect(X(54.9), X(54.2), .05, 2.35, (.50, .46, .40), .04); f.rect(X(54.8), X(54.3), 1.0, 2.1, (.040, .045, .046), .055); f.rect(X(54.8), X(54.3), .4, .75, (.035, .16, .42), .055); f.rect(X(55.6), X(55.0), .55, 2.5, (.19, .20, .19), .04)
OSB = (.43, .30, .165); f.rect(X(57.95), X(55.75), .05, 2.7, OSB, .1); [f.rect(a, a + w, z, z + .03, c, .108) for a, w, z, c in [(X(57.9) + R8.uniform(0, 1.9), R8.uniform(.06, .2), R8.uniform(.1, 2.6), ((.50, .37, .21), (.36, .24, .12), (.47, .33, .18))[i % 3]) for i in range(110)]]; f.rect(X(56.86), X(56.84), .05, 2.7, (.2, .13, .07), .11)
bagside(b, 1.0, 2.2); bagside(b, 3.9, 5.2); roere(f, (L - .1,), 6.1); slut(h)

# ================= no. 10, John Ole Hansen: grey plaster, light band, six shop windows with house papers, a gabled door, the gateway
GR10, GR1O, LB10 = (.235, .245, .262), (.44, .450, .470), (.655, .650, .635)
h, q, L, F, X = ost('10, John Ole Hansen', 58.1, 73.0, 10.0, 6.5, GR1O); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.0, 6.5, 3.3, (.085, .09, .10), 's', GR1O, .1); bd(f, 0, 3.4, GR10, .03); plint((f,), .5, (.115, .12, .135)); bd(f, 3.4, 3.52, LB10, .12); bd(f, 3.52, 4.0, LB10, .05); bd(f, 4.0, 4.1, LB10, .1); bd(f, 6.1, 6.5, LB10, .2); rende(f, 6.62)
C10 = (71.6, 69.45, 67.3, 65.2, 63.1); R9 = random.Random(10)
for c in C10:
    x = X(c); f.window(x, .95, 2.75, 1.1, 1, 1, W, .07, .05); f.rect(x - .5, x + .5, 2.2, 2.27, W, .08); f.rect(x - .03, x + .03, 2.27, 2.7, W, .08); f.box(x - .68, x + .68, .82, .95, (.17, .18, .20), .12, 0)
    [f.rect(x - .44 + .32 * i, x - .2 + .32 * i, 1.08 + .36 * k, 1.36 + .36 * k, (.62, .63, .64), .08) for i in range(3) for k in range(3)]; [f.rect(x - .42 + .32 * i, x - .22 + .32 * i, 1.2 + .36 * k, 1.34 + .36 * k, R9.choice(((.16, .30, .48), (.13, .27, .10), (.42, .22, .14), (.30, .36, .40))), .088) for i in range(3) for k in range(3)]
f.label(X(66.0), 3.08, 3.5, .34, .08, 'JOHN OLE HANSEN', '#1f8a4c', ''); f.box(X(67.6), X(64.3), 3.34, 3.4, (.36, .37, .38), .32, .2)
[win(f, X(c) - .55, X(c) + .55, 4.3, 5.8, 2, 2, W, LB10) for c in (*C10, 61.0, 59.2)]; [flad(h, f, X(c), 6.9, 1.5, 1.35, 2.6, (.23, .24, .25), 1.2, 7.1, 8.1, 2, -.5, W, (.19, .20, .21)) for c in (71.2, 68.4, 65.5, 62.6, 59.9)]
d = X(61.3); f.rect(d - .62, d + .62, 0, 2.6, (.34, .35, .37), .07); doer(f, d, .3, 2.35, .88, (.17, .20, .21), .09, True); f.poly([(d - .75, 2.6), (d + .75, 2.6), (d, 3.15)], W, .12); f.poly([(d - .5, 2.66), (d + .5, 2.66), (d, 3.03)], GR10, .13); trappe_(f, d, 1.4, .3, (.34, .34, .34), 2)
f.rect(X(60.25), X(58.35), 0, 2.75, (.10, .105, .115), .035); f.rect(X(60.25), X(58.35), 0, 1.0, (.055, .058, .065), .04); f.rect(X(59.85), X(58.75), 0, 2.2, (.022, .024, .027), .045)
bagside(b, 1.0, 2.4); bagside(b, 4.2, 5.6); slut(h)
skab('10, skabene', (72.35, -4.6, .5, 1.1), (71.7, -4.6, .75, .95))

# ================= the Teilmann gateway beside Matas: banded blue-grey plaster, an arched gate of black iron
TEI, TEL = (.395, .435, .495), (.50, .515, .555)
h, q, L, F, X = ost('12, Teilmanns port', 73.0, 76.2, 9.6, 6.9, TEI, -4.45); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.6, 6.9, 3.4, G.TILE, 's', TEI, .05); bd(f, 6.55, 6.9, (.56, .58, .60), .18); rende(f, 6.95); [f.rect(0, L, .5 + .36 * i, .525 + .36 * i, (.27, .30, .35), .015) for i in range(17)]; plint((f,), .4, (.20, .215, .245)); win(f, X(74.9), X(73.9), 4.2, 5.85, 2, 2, W, TEL)
a, b_ = X(75.4), X(73.55); f.rect(a - .35, b_ + .3, 0, 2.9, TEL, .05); [f.rect(a - .35, b_ + .3, .4 + .36 * i, .42 + .36 * i, (.33, .35, .39), .056) for i in range(7)]; f.rect(a - .1, b_ + .1, 2.9, 3.5, (.60, .605, .61), .08); f.label((a + b_) / 2, 3.18, 1.75, .36, .1, 'TEILMANN', '#5b5048', '')
f.poly([(a, .02), (b_, .02), (b_, 2.45), ((a + b_) / 2 + .5, 2.72), ((a + b_) / 2 - .5, 2.72), (a, 2.45)], (.020, .021, .023), .07); f.rect(a, b_, 2.3, 2.38, (.42, .42, .41), .085); [f.rect(a + .05 + .125 * i, a + .085 + .125 * i, .08, 1.85 + .12 * (i % 2), (.055, .057, .060), .085) for i in range(15)]; [f.rect(a, b_, z, z + .05, (.055, .057, .060), .09) for z in (.18, .95, 1.62)]; slut(h)

# ================= the long white wall beside Danmission
WHD = (.69, .69, .67)
h, q, L, F, X = ost('Danmission, den hvide længe', 123.65, 134.2, 9.2, 5.3, WHD, -4.5); f, r, b, l = F; fladt(h, F, 5.35, (.20, .21, .22), FELT); plint(F, .45, SOP); win(f, X(133.0), X(132.3), 1.9, 2.6, 1, 1, W); bagside(b, 1.0, 2.2); roere(f, (L - .2,), 5.2); slut(h)
pt = _blid; skab('Danmission, skabene ved muren', (126.6, -4.35, 1.0, 1.25), (128.2, -4.35, .8, 1.0), (131.0, -4.35, .6, 1.3)); pt = _retv

# ================= no. 14: grey banded ground floor, brick above with grey surrounds, the white gate
GP, GPD, MS14 = (.43, .435, .43), (.34, .345, .34), B(.385, .150, .095)
def ramm(f, a, b_, z0, z1, n, nz=2, c=GP, u=.16): f.rect(a - u, b_ + u, z0 - .1, z1 + u, c, .035); win(f, a, b_, z0, z1, n, nz, W, c)
h, q, L, F, X = ost('14', 134.3, 157.35, 9.2, 6.3, MS14, -5.0); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.2, 6.3, 2.6, (.115, .105, .10), 's', MS14, .12); bd(f, 0, 3.6, GP, .03); [f.rect(0, L, .5 + .4 * i, .525 + .4 * i, GPD, .037) for i in range(8)]; bd(f, 3.6, 3.85, GPD, .11); plint((f,), .5, (.25, .255, .25)); rende(f, 6.34); bd(f, 6.02, 6.2, GP, .1)
for t, w in ((155.4, 1.2), (153.0, 1.2), (150.7, 1.2), (148.3, 1.2), (145.9, 1.2), (143.3, 1.2), (140.7, 1.2), (137.8, 1.1), (135.9, 1.1)): ramm(f, X(t) - w / 2, X(t) + w / 2, 4.25, 5.75, 2)
f.rect(X(156.75), X(154.75), 0, 2.95, GPD, .05); [f.rect(a, a + .96, .08, 2.85, W, .06) for a in (X(156.72), X(155.73))]; [f.rect(X(156.72) + .12 * i, X(156.72) + .12 * i + .015, .1, 2.83, (.50, .50, .49), .068) for i in range(1, 16)]
for a, b_, n in ((151.4, 153.4, 3), (148.0, 149.95, 3), (142.7, 143.95, 2), (140.05, 141.25, 2), (136.5, 138.5, 3)): ramm(f, X(b_), X(a), .95, 2.65, n)
doer(f, X(146.0), .15, 2.35, .95, (.20, .21, .21), .05, True); f.rect(X(146.45), X(145.55), 2.45, 2.85, GLB, .05); trappe_(f, X(146.0), 1.4, .16, GRP, 1); [skorst(h, f, x, 4.6, 8.2, 9.5, MS14, .7) for x in (4.0, 15.0)]; wn(l, (2.5, 6.0), ((1.1, 2.3), (4.2, 5.5)), 1.1, 2, 2, W); bagside(b, 1.0, 2.3); bagside(b, 4.1, 5.4); slut(h)

# ================= nos. 16 and 18: mirror images about the arched gateway with its round gable
MS16 = B(.400, .165, .100)
h, q, L, F, X = ost('16-18', 157.35, 180.75, 9.3, 6.35, MS16, -5.0); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.3, 6.35, 3.5, ORD, 's', MS16, .12); bd(f, 0, 3.1, GP, .03); bd(f, 3.1, 3.45, GP, .1); bd(f, 3.2, 3.26, GPD, .11); plint((f,), .5, (.25, .255, .25)); bd(f, 6.0, 6.32, GP, .2); rende(f, 6.42); m = X(169.05)
for s in (-1, 1):
    for u in (10.45, 8.05, 5.65, 3.35): ramm(f, m + s * u - .6, m + s * u + .6, 4.1, 5.65, 2)
    for u in (10.45, 8.05, 5.65): ramm(f, m + s * u - .6, m + s * u + .6, .8, 2.6, 2)
    d = m + s * 3.35; f.rect(d - .7, d + .7, 0, 2.75, GPD, .045); doer(f, d, .2, 2.25, .95, (.075, .060, .050), .06, True); f.rect(d - .47, d + .47, 2.32, 2.66, GLB, .06); trappe_(f, d, 1.5, .2, GRP, 1)
    for u in (9.25, 5.2): gkv(h, f, m + s * u, 6.7, 1.45, 1.25, .5, 2.4, W, ORD, 1.1, 6.9, 7.85, 2, 1, -.4, W, (.58, .58, .56))
M_ = mur(h, q, m - 2.2, m + 2.2, -.35, 5.0, 0, 6.35, MS16); g = M_[0]; h.parts[-1] = h.parts[-1]; g.rect(0, 4.4, 0, 3.1, GP, .03); g.box(-.05, 4.45, 3.1, 3.45, GP, .1, 0)
[g.box(a, a + (.5 if i % 2 else .36) if a < 1 else a + .5, 3.5 + .36 * i, 3.8 + .36 * i, GP, .06, 0) if a < 1 else g.box(a - (.5 if i % 2 else .36), a, 3.5 + .36 * i, 3.8 + .36 * i, GP, .06, 0) for a in (0, 4.4) for i in range(8)]
g.poly([(1.05, .02), (3.35, .02), (3.35, 2.5), (2.95, 2.88), (2.2, 3.02), (1.45, 2.88), (1.05, 2.5)], (.022, .024, .026), .05); g.rect(1.05, 1.2, .02, 2.5, GPD, .06); g.rect(3.2, 3.35, .02, 2.5, GPD, .06); ramm(g, .9, 3.5, 4.1, 5.65, 4); sadel(h, Q(g.p(0, 0)[:2], g.p(4.4, 0)[:2]), 0, 4.4, 0, 5.0, 6.35, 1.9, ORD, 'd', MS16, .1); P_ = [(-.1, 6.35), (4.5, 6.35), (4.4, 7.2), (3.9, 7.95), (3.1, 8.5), (2.2, 8.7), (1.3, 8.5), (.5, 7.95), (0, 7.2)]; g.poly(P_, GP, .06); g.poly([(2.2 + (x - 2.2) * .9, 6.35 + (z - 6.35) * .9) for x, z in P_], MS16, .075); ramm(g, 1.6, 2.8, 6.7, 7.75, 2); g.box(-.1, 4.5, 6.2, 6.42, GP, .2, 0)
[g.label(x, 2.0, .62, .2, .07, 'Privat parkering', '#22252a', '#e9e6dc') for x in (.52, 3.88)]; [skorst(h, f, m + s * 7.3, 4.7, 9.2, 10.4, MS16, .8) for s in (-1, 1)]; bagside(b, 1.0, 2.3); bagside(b, 4.0, 5.3); slut(h)

# ================= Borgerstiftelsen 1876: yellow-brown brick on fieldstone, two end pavilions, two gabled bays
BSB, BSD, BSR, STEN = B(.420, .315, .170), B(.340, .250, .135), (.115, .118, .125), (.27, .255, .235)
h, q, L, F, X = ost('24, Borgerstiftelsen', 221.2, 264.8, 8.4, 6.5, BSB, -5.0); f, r, b, l = F; m = X(243.0); R7 = random.Random(76)
sadel(h, q, 10.2, L - 10.2, 0, 8.4, 6.5, 3.2, BSR, 's', BSB, 0); h_ = h
def stenfod(y, a, b_): y.rect(a, b_, 0, .92, STEN, .05); [y.rect(x, x + w, z, z + .2, tuple(v * k for v in STEN), .06) for x, w, z, k in [(a + .04 + .52 * i + R7.uniform(0, .1), R7.uniform(.28, .44), .05 + .3 * j, R7.uniform(.65, 1.45)) for i in range(int((b_ - a - .1) / .52)) for j in range(3)]]; y.box(a, b_, .92, 1.02, BSD, .09, 0)
def bvin(y, x, z0, z1, w): y.rect(x - w / 2 - .12, x + w / 2 + .12, z1 - .2, z1 + .2, BSD, .03); buet(y, x, z0, z1, w, 2, 3, W, .16, 8, .05); y.box(x - w / 2 - .1, x + w / 2 + .1, z0 - .14, z0, BSD, .1, 0)
stenfod(f, 11.3, L - 11.3); [f.box(0, f.L, z0, z1, BSD, o, 0) for z0, z1, o in ((3.05, 3.15, .05), (3.95, 4.2, .09))]; stk(f, 10.5, L - 10.5, 6.5, BSD)
for s in (-1, 1):
    a, b_ = sorted((m + s * 21.8, m + s * 11.0)); E_ = mur(h, q, a, b_, -.45, 8.6, 0, 6.9, BSB); y = E_[0]
    for z in E_: stenfod(z, 0, z.L); z.box(-.05, z.L + .05, 3.95, 4.2, BSD, .09, 0); stk(z, 0, z.L, 6.9, BSD)
    valm(h, q, a, b_, -.45, 8.6, 6.95, 3.6, BSR, .35); [bvin(y, y.L / 2 + 2.05 * i, z0, z1, 1.1) for i in (-2, -1, 0, 1, 2) for z0, z1 in ((1.15, 2.85), (4.35, 6.0))]; [y.rect(y.L / 2 + 2.05 * i - .25, y.L / 2 + 2.05 * i + .25, .4, .68, (.03, .032, .035), .075) for i in (-1, 1)]; flad(h, y, y.L / 2, 7.25, 2.7, 1.45, 2.6, (.145, .15, .155), 2.3, 7.45, 8.5, 3, -.6, W, (.12, .125, .13)); skorst(h, y, y.L / 2 + 2.6 * s, 5.6, 9.6, 11.3, BSB, .85); [bvin(z, x, z0, z1, 1.1) for z in (E_[1], E_[3]) for x in (2.4, 6.2) for z0, z1 in ((1.15, 2.85), (4.35, 6.0))]; bagside(E_[2], 1.15, 2.5); bagside(E_[2], 4.35, 5.7)
    x = m + s * 9.1; [bvin(f, x, z0, z1, 1.05) for z0, z1 in ((1.15, 2.85), (4.4, 5.9))]
    c = m + s * 5.65; E_ = mur(h, q, c - 1.25, c + 1.25, -.25, 5.0, 0, 7.1, BSB); y = E_[0]; stenfod(y, 0, 2.5); y.box(-.05, 2.55, 3.0, 3.12, BSD, .08, 0); y.box(-.05, 2.55, 3.98, 4.2, BSD, .09, 0); sadel(h, q, c - 1.25, c + 1.25, -.25, 5.0, 7.1, 1.75, BSR, 'd', BSB, .2, BSD); [bvin(y, 1.25, z0, z1, 1.15) for z0, z1 in ((1.2, 2.8), (4.45, 6.1))]
    y.poly([(1.25 + .3 * math.cos(k * math.pi / 8), 7.55 + .3 * math.sin(k * math.pi / 8)) for k in range(16)], BSD, .05); s > 0 and y.label(1.25, 3.6, .95, .3, .07, '1876.', '#2c2519', '#b39a66')
[bvin(f, m + u, z0, z1, 1.1) for u in (-3.05, -1.0, 1.0, 3.05) for z0, z1 in ((1.25, 2.85), (4.4, 5.95))]; f.rect(m - 3.7, m + 3.7, 3.35, 3.9, (.50, .41, .255), .05); f.label(m, 3.62, 6.6, .36, .07, 'BORGERSTIFTELSEN.', '#2c2519', ''); f.label(m + 4.15, 2.1, .3, .24, .06, '24', '#22252a', '#e9e6dc'); [skorst(h, f, m + s * 2.6, 4.2, 9.2, 10.6, BSB, .8) for s in (-1, 1)]; bagside(b, 1.15, 2.6); bagside(b, 4.35, 5.7); slut(h)

# ================= hedges: by the car park north of Folketidende, and the clipped one at Nørregade
pt = _blid; hk(N + 'bøgehækken ved Folketidendes parkeringsplads', pt(216.9, -5.9), pt(220.7, -5.9), 1.1, 1.5, (.105, .120, .040), 11104)
[hk(N + 'den klippede hæk ved Nørregade %d' % i, pt(*A), pt(*Z), 1.3, 1.45, c, 11105 + i) for i, (A, Z, c) in enumerate((((265.4, -5.9), (272.6, -5.9), HA2), ((272.6, -6.0), (272.6, -15.5), HA1)))]; mu('kantstenen under hækken', [(265.2, -5.1), (273.4, -5.1), (273.4, -15.5)], .16, GRK, None, .15)
[krat('det tætte buskads ved Nørregade %d' % i, t - w / 2, t + w / 2, o, w, z, c, 11108 + i) for i, (t, o, w, z, c) in enumerate(((267.4, -8.4, 3.0, 3.4, HA1), (270.6, -8.8, 2.8, 2.8, HA3), (268.6, -12.0, 3.4, 3.8, HA2)))]

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (553474298, 615804552, 615808044)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM] + [_P(*rk(22.8, 57.8, -16.8, -4.6)), _P(*rk(57.8, 73.0, -15.0, -4.0)), _P(*rk(73.0, 86.0, -14.5, -4.0)), _P(*rk(123.5, 181.0, -15.5, -3.8))]
PAVED = [(_P(*rk(168.0, 170.2, -30.0, -5.0)), (128, 124, 116))]; LAWNS = []; TREES = {}; NYTRAE = []; ART = []; SKILTE = []; KLASSE = {}; CARS = []
