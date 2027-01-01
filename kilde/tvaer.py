# Tværgade from Østerbrogade to Nørregade, the west side: Telegrafgården, Hos Mansgaard, nos. 5-29 and the corner at Nørregade.
# Seen on Street View October 2025. (LOOP, Perronens Genbrugsbutik, Tid & Stil and the brown-brick house next to it are in gadehuse.py.)
# Guessed: all backs, side wings and yards, the roof of Telegrafgården as seen from above.
import aage2 as AA2, sys, types
globals().update({k: v for k, v in vars(AA2).items() if not k.startswith('__')})
JJ = sys.modules['jesjessen']; J2 = sys.modules['jesjessen2']; GL = sys.modules['groenland']; AG = sys.modules['aage']
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(97)
N = 'Tværgade '
_W = [(309.1, -295.4), (315.0, -287.8), (317.6, -284.5), (323.6, -277.9), (347.2, -252.0), (369.6, -211.6), (374.6, -202.4), (422.1, -115.3), (451.4, -62.3), (453.3, -58.9), (468.2, -30.9), (468.8, -29.7), (511.4, 51.3), (514.7, 57.4)]; _S = [0]
for _a, _b in zip(_W, _W[1:]): _S.append(_S[-1] + math.dist(_a, _b))
def _retv(t, o):                                                                        # t = metres north from Oesterbrogade, o = metres WEST of the map's middle line (east is negative)
    i = max([j for j in range(len(_W) - 1) if t >= _S[j]] or [0]); a, b = _W[i], _W[i + 1]; l = math.dist(a, b); u = ((b[0] - a[0]) / l, (b[1] - a[1]) / l); s = t - _S[i]; return a[0] + u[0] * s - u[1] * o, a[1] + u[1] * s + u[0] * o
def _geh(j):
    def n(k): a, b = _W[k], _W[k + 1]; l = math.dist(a, b); return -(b[1] - a[1]) / l, (b[0] - a[0]) / l
    if j in (0, len(_W) - 1): return n(0 if j == 0 else j - 1)
    a, b = n(j - 1), n(j); d = 1 + a[0] * b[0] + a[1] * b[1]; return (a[0] + b[0]) / d, (a[1] + b[1]) / d
_M = [_geh(j) for j in range(len(_W))]
def _blid(t, o):
    i = max([j for j in range(len(_W) - 1) if t >= _S[j]] or [0]); k = (t - _S[i]) / (_S[i + 1] - _S[i]); a, b = ((_W[j][0] + _M[j][0] * o, _W[j][1] + _M[j][1] * o) for j in (i, i + 1)); return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
pt = _blid
_st1 = lambda a, b_, X=(): sorted({a, b_, *[s for s in (*_S[1:-1], *X) if a + .3 < s < b_ - .3]})
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu port stakit kv kl nord syd rh wn kasse erker skilt_ned _bil win _P M fri skilt hae hae2 hajer vejnavn traad pullert malet gran liste brev krat bl stang kampe roere lygte fladh cport fgavl rund skab kugle'); _om(J2, '_flade _ring kugle'); _om(GL, 'flag'); _om(O2, 'streg langs'); _om(sys.modules['kringel'], 'hm fuge')
STRIBER = []; BUND[0] = (.42, .41, .39)
def vv(f, X, L_, z0, z1, nx=2, nz=2, fr=W, s=None):                                     # windows given by their two ends in street metres
    for a, b_ in L_: u, v = sorted((X(a), X(b_))); win(f, u, v, z0, z1, nx, nz, fr, s)
def cv(f, X, C, w, z0, z1, nx=2, nz=2, fr=W, s=None): vv(f, X, [(c - w / 2, c + w / 2) for c in C], z0, z1, nx, nz, fr, s)
def bd(f, z0, z1, c, o=.06, a=0, b=None): f.box(a, f.L if b is None else b, z0, z1, c, o, 0)
def rende(f, e, c=(.27, .28, .29)): f.box(-.02, f.L + .02, e - .1, e + .03, c, .24, .1); [f.box(x - .045, x + .045, .1, e - .08, c, .13, .03) for x in (.12,)]
def zk(h, f, x, z0, w, hh, c, k, nx=2, back=2.2, ro=-.35): flad(h, f, x, z0, w, hh, back, c, w - .3, z0 + .18, z0 + hh - .16, nx, ro, W, k)           # flat zinc dormer with a white window
BKT3, ORO, ORD = (.135, .068, .050), (.40, .125, .055), (.33, .095, .050); SOP, GRP = (.040, .041, .044), (.26, .26, .265); ZKG = (.33, .355, .37)

# ================= Telegrafgården: two tall floors on a grey basement, brown-red brick, banded corners, small panes
TGB, TGD = B(.345, .160, .105), B(.275, .125, .085); pt = _retv
h, q, L, F = hm('3, Telegrafgården', pt(25.5, 6.95), pt(52.75, 4.95), 11.0, 7.25, TGB); f, r, b, l = F; X = lambda t: (t - 25.5) * L / 27.25
sadel(h, q, 0, L, 0, 11.0, 7.25, 4.3, ORO, 's', TGB, .3); [bd(y, 0, 1.3, (.33, .33, .32), .05) for y in F]; bd(f, 7.0, 7.25, (.25, .26, .26), .3)
for a, b_ in ((0, X(30.5)), (X(47.7), L)): f.rect(a, b_, 1.3, 7.0, TGD, .05); [f.rect(a, b_, 1.62 + .42 * i, 1.68 + .42 * i, (.055, .032, .026), .06) for i in range(13)]
[f.box(X(t) - .22, X(t) + .22, 1.3, 6.95, TGB, .12, 0) for t in [30.45 + 1.925 * i for i in range(10)]]
MID = [31.4 + 1.925 * i for i in range(9)]; HJ = (27.15, 29.15, 49.1, 51.2)
def smaa(f, x, w, z0, z1, nx, nz, o=.1): f.rect(x - w / 2 - .08, x + w / 2 + .08, z0 - .08, z1 + .08, (.05, .03, .026), o - .03); f.window(x, z0, z1, w, nx, nz, W, .05, o); f.box(x - w / 2 - .1, x + w / 2 + .1, z0 - .16, z0 - .06, (.23, .13, .10), o + .06, 0)
[smaa(f, X(c), w, 4.72, 6.2, 4, 5, o) for C, w, o in ((MID, 1.1, .04), (HJ, 1.4, .1)) for c in C]; [smaa(f, X(c), w, 2.15, 3.62, 4, 5, o) for C, w, o in (([m for i, m in enumerate(MID) if i != 4], 1.1, .04), (HJ, 1.4, .1)) for c in C]
[f.window(X(c), .5, 1.1, .8, 2, 1, W, .06, .07) for i, c in enumerate((*MID, *HJ)) if i != 4]
d = X(MID[4]); f.rect(d - .62, d + .62, .15, 3.6, (.05, .03, .026), .1); doer(f, d, .25, 2.35, 1.02, (.10, .115, .125), .13, True); f.window(d, 2.5, 3.5, 1.05, 4, 2, W, .05, .13); trappe_(f, d, 1.5, .25, (.33, .33, .32), 2)
[wn(y, (1.8, 4.0, 6.9, 9.1), ((2.15, 3.6), (4.72, 6.2)), 1.2, 3, 3, W) for y in (r, l)]; bagside(b, 2.15, 3.6); bagside(b, 4.72, 6.1); [lys(h, f, x, 7.25, 4.3, 5.5, .35 + .22 * (i % 2), .75, 1.1) for i, x in enumerate([2.2 + 2.3 * i for i in range(11)])]; skorst(h, f, 1.6, 5.5, 10.6, 12.7, TGD, .9); skorst(h, f, L - 2.0, 5.5, 10.6, 12.4, TGD, .9); roere(f, (X(30.45) - .3, X(47.7) + .32, L - .15), 7.0); slut(h)

# ================= Hos Mansgaard, foot clinic: lower red-brown brick, three large windows below and above, recessed brick panels
MNB, MNP = B(.470, .215, .130), B(.420, .185, .110)
h = ny(N + '3A, Hos Mansgaard'); R_ = [pt(52.8, 4.95), pt(57.75, 4.95), pt(72.65, 4.95), pt(72.65, 14.9), pt(53.2, 14.9)]; h.parts = [Polygon(R_)]; F = [h.face(R_[i], R_[(i + 1) % 5]) for i in range(5)]; [y.rect(0, y.L, 0, 6.6, MNB) for y in F]; A_, Z_ = pt(52.9, 4.95), pt(72.0, 4.95)
q = Q(pt(55.0, 4.95), pt(72.65, 4.95)); f = F[1]; X = lambda t: t - 57.8; L = 17.65; sadel(h, q, -2.0, L, 0, 9.95, 6.6, 3.5, ORD, 's', MNB, .28); bd(f, 6.35, 6.6, (.24, .25, .26), .3); bd(F[0], 6.35, 6.6, (.24, .25, .26), .3)
[y.rect(0, y.L, 6.02, 6.08, (.12, .05, .035), .012) for y in F[:2]]; [y.rect(0, y.L, .02, .25, (.15, .07, .05), .03) for y in F[:2]]
for i, (a, b_) in enumerate(((59.35, 62.3), (63.3, 66.2), (67.25, 70.15))):
    a, b_ = X(a), X(b_); f.rect(a - .08, b_ + .5, .3, 5.45, MNP, .012); f.rect(b_ + .42, b_ + .5, .3, 5.45, (.13, .055, .04), .02); win(f, a, b_, 3.95, 5.2, 4, 1, W, (.33, .13, .085)); f.rect((a + b_) / 2 - .09, (a + b_) / 2 + .09, 3.95, 5.2, W, .09)
    f.rect(a - .05, b_ + .05, .62, 2.3, (.55, .56, .56), .05); f.rect(a + .05, b_ - .05, .7, 2.22, (.040, .052, .055), .065); f.box(a - .05, b_ + .05, .5, .62, (.33, .13, .085), .12, 0); m = (a + b_) / 2
    f.label(m + .25, 1.35, 1.3, .24, .09, 'Hos Mansgaard', '#e8ecec', ''); f.label(m + .25, 1.12, .7, .12, .09, 'Tid til dig', '#d6dcdc', ''); f.poly([(m - .78 + .11 * math.cos(k * math.pi / 5), 1.28 + .2 * math.sin(k * math.pi / 5)) for k in range(10)], W, .08); f.poly([(m - .64 + .15 * math.cos(k * math.pi / 5), 1.56 + .15 * math.sin(k * math.pi / 5)) for k in range(10)], W, .08); [f.poly([(m - .86 + .1 * j + .045 * math.cos(k * math.pi / 3), 1.80 + .022 * j + .045 * math.sin(k * math.pi / 3)) for k in range(6)], W, .08) for j in range(5)]; [f.poly([(a + u + .13 * math.cos(k * math.pi / 4), .86 + .12 * math.sin(k * math.pi / 4)) for k in range(8)], (.09, .14, .05), .075) for u in (.35, 2.4)]
y = F[0]; y.rect(2.3, y.L, .3, 5.3, MNP, .012); y.rect(2.3, 2.36, .3, 5.3, (.13, .055, .04), .02); doer(y, 4.35, .08, 2.2, .85, W, .05, True); f.rect(0, .72, .3, 5.3, MNP, .012); f.rect(0, .7, .1, 2.2, W, .05); f.rect(.12, .6, .2, 2.1, GLB, .065)
[lys(h, h.face(pt(55, 4.95), pt(72, 4.95)), x, 6.6, 3.5, 5.0, .22, .85, 1.0) for x in (4.6, 6.7, 8.8, 10.9, 13.0, 15.1)]; skorst(h, h.face(pt(55, 4.95), pt(72, 4.95)), 3.0, 4.9, 9.4, 10.7, MNP, .7); roere(f, (13.9,), 6.4); bagside(F[3], 1.0, 2.3); bagside(F[3], 3.9, 5.1); slut(h)

# ================= no. 5: yellow brick, two floors, flat; the grey gate
YB5, YB7, WB9 = B(.560, .440, .240), B(.600, .440, .190), B(.64, .625, .59)
h, q, L, F = nord(N + '5', 154.15, 159.5, 5.35, 10.3, 5.2, YB5); f, r, b, l = F; X = lambda t: t - 154.15; fladt(h, F, 5.3, (.115, .095, .085), FELT); f.box(-.02, L + .1, 4.98, 5.32, (.125, .100, .088), .28, 0); bd(f, 2.72, 2.95, (.44, .43, .40), .04); plint(F, .25, (.33, .32, .30)); roere(f, (.12,), 5.0)
[vv(f, X, [(154.8, 157.15)], z0, z1, 3, 1, W) for z0, z1 in ((1.1, 2.35), (3.5, 4.7))]; vv(f, X, [(157.9, 159.0)], 3.5, 4.7, 1, 1, W); doer(f, X(158.3), .12, 2.3, .88, W, .05, True); f.rect(X(158.8), X(159.25), .12, 2.3, W, .05); f.rect(X(158.87), X(159.18), .5, 2.2, GLB, .065); trappe_(f, X(158.5), 1.5, .13, (.34, .33, .32), 1); bagside(b, 1.0, 2.2); slut(h)
stakit('5, den grå trælåge', [(159.55, 5.5), (160.85, 5.5)], 1.95, (.215, .215, .205), .12, .01)
h = ny(N + '5, affaldsspandene'); [(kl(h, t, t + .55, 6.2, 6.8, .05, 1.02, (.05, .052, .055)), kl(h, t - .02, t + .57, 6.15, 6.84, 1.02, 1.1, (.07, .072, .075))) for t in (159.7, 160.3)]; h.parts = [Polygon([pt(*p) for p in rk(159.7, 160.8, 6.2, 6.8)])]; slut(h)

# ================= nos. 7 and 9: two halves of one low brick house, one yellow, one painted white
def lavt(n, t0, t1, D, e, rr, c, tag, gav=None, ov=.12): h, q, L, F = nord(N + n, t0, t1, 5.35, D, e, c); sadel(h, q, 0, L, 0, D, e, rr, tag, 's', gav or c, ov); rende(F[0], e + .04); bagside(F[2], 1.0, 2.1); return h, q, L, F
for n, t0, t1, c, tg in (('7', 160.9, 166.8, YB7, ORO), ('9', 166.8, 172.75, WB9, ORD)):
    h, q, L, F = lavt(n, t0, t1, 8.6, 3.7, 3.0, c, tg); f = F[0]; X = (lambda t0: lambda t: t - t0)(t0); plint(F, .32, SOP); [f.box(.25 * i, .25 * i + .13, 3.36, 3.56, c, .06, 0) for i in range(int(L / .25))]
    if n == '7':
        vv(f, X, [(161.85, 162.85), (163.8, 164.75)], .95, 2.5, 2, 2, W); doer(f, X(166.15), .2, 2.35, .92, W, .05, True); trappe_(f, X(166.15), 1.2, .2, GRP, 1); gkv(h, f, X(164.0), 4.0, 1.9, 1.35, .5, 2.2, W, ORO, 1.45, 4.2, 5.25, 2, 1, -.35, W, (.60, .60, .58)); lys(h, f, X(161.9), 3.7, 3.0, 4.3, .5, .6, .9); f.label(X(165.3), 1.9, .2, .2, .05, '7', '#22252a', '#e9e6dc')
    else:
        doer(f, X(167.85), .2, 2.35, .9, (.045, .100, .070), .05, None); trappe_(f, X(167.85), 1.2, .2, GRP, 1); vv(f, X, [(169.2, 170.2), (171.0, 172.0)], .95, 2.5, 2, 2, W); gkv(h, f, X(169.85), 4.0, 1.75, 1.35, .5, 2.2, (.135, .085, .060), ORD, 1.3, 4.2, 5.25, 2, 1, -.35, W, (.115, .072, .050)); f.label(X(168.6), 1.9, .2, .2, .05, '9', '#22252a', '#e9e6dc'); wn(F[1], (3.5, 6.0), ((1.1, 2.2),), .9, 2, 1, W); skorst(h, f, .3, 4.3, 6.3, 7.3, TGD, .6)
    slut(h)

h, F = fladh('9-11, det lave skur i gården', 172.9, 176.2, 15.6, 19.2, 2.3, (.30, .30, .28), ZKG); slut(h); stakit('9-11, den grønne låge', [(172.85, 13.4), (176.25, 13.4)], 1.7, (.060, .120, .085), .12, .01)

# ================= no. 11: grey-blue painted brick, two floors, five axes
BL11, TQ = B(.40, .465, .500), (.20, .33, .34)
h, q, L, F = nord(N + '11', 176.3, 185.65, 5.35, 8.4, 5.65, BL11); f, r, b, l = F; X = lambda t: t - 176.3; sadel(h, q, 0, L, 0, 8.4, 5.65, 1.9, (.24, .24, .245), 's', BL11, .12); plint(F, .35, (.11, .12, .13)); rende(f, 5.68); f.box(0, L, 5.3, 5.56, BL11, .1, 0)
C11 = (177.45, 179.25, 181.0, 182.75, 184.4); cv(f, X, C11, 1.05, 3.7, 5.05, 2, 2, W, TQ); cv(f, X, C11[:1] + C11[2:], 1.05, .95, 2.45, 2, 2, W, TQ); doer(f, X(179.25), .15, 2.45, .95, (.055, .115, .150), .05, True); trappe_(f, X(179.25), 1.2, .15, GRP, 1); wn(l, (3.0, 5.8), ((1.0, 2.3), (3.7, 4.9)), .95, 2, 2, W); bagside(b, 1.0, 2.3); bagside(b, 3.7, 4.9); slut(h)

# ================= no. 13: yellow, low, tiles, a zinc dormer; its side wing and the drive
YE13 = (.66, .480, .170)
h, q, L, F = lavt('13', 185.65, 194.3, 8.4, 3.4, 3.2, YE13, ORO); f, r, b, l = F; X = lambda t: t - 185.65; plint(F, .35, SOP); cv(f, X, (187.1, 189.0, 190.9, 192.8), 1.0, 1.2, 2.85, 2, 3, W); zk(h, f, X(189.75), 4.05, 1.5, 1.5, ZKG, ZKG); f.label(X(193.75), 1.9, .35, .2, .05, '13A', '#22252a', '#e9e6dc'); wn(r, (2.4, 5.6), ((1.2, 2.5),), .95, 2, 2, W); win(r, 3.4, 4.5, 4.0, 5.2, 2, 2, W); skorst(h, f, .5, 4.2, 6.0, 7.1, TGD, .6); roere(f, (L - .12,), 3.3); slut(h)
h, F = rh(N + '13, sidefløjen', [(190.4, 13.75), (194.2, 13.75), (194.2, 22.6), (190.4, 22.6)], 0, 2.9, YE13); q = Q(pt(190.4, 13.75), pt(194.2, 13.75)); sadel(h, q, 0, 3.8, 0, 8.85, 2.9, 1.7, ORO, 'd', YE13, .12); plint(F, .3, SOP); wn(F[1], (1.6, 4.0, 7.2), ((1.1, 2.2),), 1.0, 2, 2, W); doer(F[1], 5.6, .1, 2.1, .9, (.06, .11, .09), .05, True); slut(h)
pt = _blid; liste('13, plankeværket', [(196.3, 5.6), (199.0, 5.6)], 1.6, (.190, .135, .088)); liste('13, plankeværket langs indkørslen', [(196.3, 5.6), (196.3, 21.0)], 1.6, (.175, .125, .082))
hk(N + 'hækken ved parkeringspladsen', pt(199.3, 6.1), pt(207.9, 6.1), 1.2, 1.5, HA2, 11100); hk(N + 'hækken langs vejen til parkeringspladsen', pt(208.0, 6.8), pt(208.0, 18.0), 1.2, 1.5, HA1, 11101); krat('13, buskene bag hækken', 200.0, 206.5, 9.2, 3.4, 2.7, HA3, 11102)
h = ny(N + 'det blå P-skilt'); O4.ror(h, pt(207.0, 5.2), .035, 0, 2.9, (.42, .44, .45), 6)
for a, b_ in ((206.7, 207.3), (207.3, 206.7)): y = h.face(pt(a, 5.2), pt(b_, 5.2)); y.rect(0, .6, 2.25, 2.85, (.030, .090, .300), .05); y.label(.3, 2.55, .4, .45, .07, 'P', '#ffffff', '')
h.parts = [Point(pt(207.0, 5.2)).buffer(.05)]; slut(h)

# ================= no. 19: grey, low, by the car-park road
pt = _retv; GR19 = (.45, .455, .45)
h, q, L, F = lavt('19', 221.1, 228.35, 9.4, 3.3, 2.5, GR19, ORD); f, r, b, l = F; X = lambda t: t - 221.1; plint(F, .35, SOP); vv(f, X, [(222.3, 223.3), (224.3, 225.3), (226.2, 227.2)], 1.1, 2.65, 2, 3, W); [lys(h, f, X(t), 3.3, 2.5, 4.7, v, w, .9) for t, v, w in ((222.85, .45, .6), (225.35, .4, .95))]; skorst(h, f, X(223.15), 4.9, 5.4, 6.6, TGD, .6); slut(h)
h, F = rh(N + '19, sidehuset', [(225.3, 14.75), (228.9, 14.75), (228.9, 35.9), (225.1, 35.9)], 0, 2.6, GR19); q = Q(pt(225.1, 14.75), pt(228.9, 14.75)); sadel(h, q, 0, 3.8, 0, 21.1, 2.6, 1.4, ORD, 'd', GR19, .1); [wn(y, (3, 7, 12, 17), ((1.0, 2.0),), 1.0, 2, 1, W) for y in (F[1], F[3])]; slut(h)
pt = _blid; h = ny(N + '19, pullerterne på hjørnet'); [O4.ror(h, pt(*p), .07, 0, .95, (.05, .052, .055), 8) for p in ((219.9, 5.9), (219.9, 7.9))]; h.parts = [Point(pt(219.9, 5.9)).buffer(.07), Point(pt(219.9, 7.9)).buffer(.07)]; slut(h); pt = _retv

# ================= no. 21: yellow brick; no. 23: dark red with a tiled mansard
h, q, L, F = lavt('21', 228.35, 236.05, 8.5, 2.95, 2.9, YB5, ORO); f, r, b, l = F; X = lambda t: t - 228.35; f.rect(0, X(230.0), 0, 2.85, (.43, .43, .42), .03); plint(F, .3, (.20, .20, .20)); doer(f, X(230.7), .15, 2.1, .8, (.34, .35, .36), .05, None); f.window(X(230.7), 2.2, 2.55, .8, 2, 1, W, .05, .05); vv(f, X, [(232.0, 232.9), (233.7, 234.6)], 1.05, 2.5, 2, 2, W); zk(h, f, X(232.0), 3.5, 1.35, 1.3, ZKG, ZKG); slut(h)
RD23, GRB3 = B(.285, .085, .060), (.135, .130, .085)
h, q, L, F = nord(N + '23', 236.05, 242.05, 5.35, 8.5, 3.2, RD23); f, r, b, l = F; X = lambda t: t - 236.05; plint(F, .5, (.30, .29, .27)); O4.mans(h, q, 0, L, 8.5, 3.2, 5.45, 1.15, 7.4, ORD, (.165, .110, .080), RD23, 0, .2); rende(f, 3.22); vv(f, X, [(236.9, 238.25), (239.7, 241.15)], 1.1, 2.5, 3, 2, GRB3)
for t in (237.6, 240.4): zk(h, f, X(t), 3.7, 1.35, 1.4, (.16, .16, .15), (.14, .14, .13), 2, 1.2, -.2); zk(h, f, X(t), 5.7, 1.15, 1.0, (.16, .16, .15), (.14, .14, .13), 2, 2.0, -1.45)
wn(r, (2.6, 6.0), ((1.1, 2.4), (3.8, 5.0)), .9, 2, 2, GRB3); bagside(b, 1.0, 2.2); skorst(h, f, .5, 4.2, 7.0, 8.2, TGD, .6); slut(h)
h = ny(N + '23, spandene i smøgen'); [(kl(h, t, t + .55, 8.0, 8.6, .05, 1.02, c), kl(h, t - .02, t + .57, 7.95, 8.64, 1.02, 1.1, c)) for t, c in ((242.4, (.06, .09, .07)), (243.1, (.05, .052, .055)))]; h.parts = [Polygon([pt(*p) for p in rk(242.4, 243.7, 8.0, 8.6)])]; slut(h)

# ================= no. 25: white with the clinic's tall sign; no. 27: yellow with a dark door
WH25 = (.70, .69, .66)
h, q, L, F = lavt('25', 244.4, 251.0, 9.1, 3.2, 2.3, WH25, ORO); f, r, b, l = F; X = lambda t: t - 244.4; plint(F, .35, (.27, .275, .28)); vv(f, X, [(245.35, 246.25), (247.2, 248.1), (249.0, 249.9)], 1.15, 2.65, 2, 3, W); zk(h, f, X(248.45), 3.75, 1.15, 1.2, ZKG, ZKG); f.rect(X(244.5), X(245.1), .9, 2.25, (.44, .60, .68), .06); f.label(X(244.8), 1.95, .5, .2, .08, 'Klinik', '#ffffff', ''); wn(l, (3.0,), ((1.1, 2.3),), .9, 2, 2, W); slut(h)
h, q, L, F = lavt('27', 251.0, 258.35, 9.4, 3.05, 2.9, (.64, .46, .19), ORD); f, r, b, l = F; X = lambda t: t - 251.0; plint(F, .35, SOP); vv(f, X, [(251.8, 252.7), (253.55, 254.45), (255.2, 256.1)], 1.1, 2.5, 2, 2, W); doer(f, X(257.25), .3, 2.35, .9, (.065, .050, .042), .05, True); trappe_(f, X(257.25), 1.2, .3, GRP, 2); zk(h, f, X(253.05), 3.6, 1.45, 1.3, ZKG, ZKG); wn(r, (3.0, 6.5), ((1.1, 2.3),), .9, 2, 2, W); skorst(h, f, .4, 4.7, 5.7, 6.9, TGD, .6); slut(h)
stakit('27, lågen', [(258.45, 5.6), (260.6, 5.6)], 1.6, (.15, .12, .09), .12, .01); naal(N + '27, tujaen bag lågen', pt(259.5, 8.4), 3.6, 1.6, (.045, .080, .036), 11103, .1)
h, F = rh(N + '27, baghuset', [(255.3, 14.9), (259.1, 14.9), (258.9, 24.4), (255.2, 23.0)], 0, 2.5, (.62, .46, .20)); fladt(h, F, 2.6, ZKG, FELT); slut(h)

# ================= the corner at Nørregade: yellow, three dormers, a cut corner
YE29 = (.67, .500, .215); R_ = [(260.7, 5.35), (273.3, 5.35), (274.75, 6.9), (274.75, 14.9), (260.7, 14.9)]
h = ny(N + '29'); P_ = [pt(*p) for p in R_]; h.parts = [Polygon(P_)]; F = [h.face(P_[i], P_[(i + 1) % 5]) for i in range(5)]; [y.rect(0, y.L, 0, 3.05, YE29) for y in F]; [y.rect(0, y.L, 0, .4, SOP, .035) for y in F]; f = F[0]; X = lambda t: t - 260.7; L = 14.05
q = Q(pt(260.7, 5.35), pt(274.75, 5.35)); sadel(h, q, 0, L, 0, 9.55, 3.05, 3.1, ORO, 's', YE29, .12); [y.box(0, y.L, 2.9, 3.08, (.27, .28, .29), .2, .05) for y in F[:2]]
vv(f, X, [(261.7, 262.6), (263.45, 264.4), (267.0, 267.95), (268.65, 269.55), (272.0, 272.85)], 1.1, 2.55, 2, 2, W); win(F[1], .55, 1.55, 1.1, 2.55, 2, 2, W); doer(f, X(270.8), .35, 2.45, .88, W, .05, True); [O4.ror(h, f.p(X(270.8), 0, .12)[:2], rr_, 0, z, (.33, .33, .32), 14) for rr_, z in ((1.0, .17), (.65, .34))]
[zk(h, f, X(c), 3.6, w, 1.3, W if w > 1.1 else ZKG, ZKG) for c, w in ((263.95, 1.1), (269.45, 1.45), (272.45, 1.45))]; lys(h, f, X(266.2), 3.05, 3.1, 4.8, .45, .6, .9); skorst(h, f, X(267.35), 4.8, 5.8, 7.1, TGD, .7)
y = F[2]; [win(y, a, a + .95, 1.1, 2.55, 2, 2, W) for a in (.7, 4.6, 6.4)]; doer(y, 2.9, .5, 2.55, .95, W, .05, True); trappe_(y, 2.9, 1.5, .5, (.30, .12, .08), 3); win(y, 2.6, 3.7, 3.7, 4.9, 2, 2, W); y.label(3.75, 1.75, .35, .18, .06, '24 B', '#22252a', '#e9e6dc'); y.box(1.85, 2.2, 1.3, 1.65, (.30, .31, .32), .2, 0); bagside(F[3], 1.0, 2.2); slut(h)
pt = _blid

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (615804404, 615808386, 615805162, 615805581, 615804041, 615805949, 615807363, 615805543, 615808416, 615804358, 615807506, 615806722, 615805027)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM] + [_P(*rk(25.0, 57.8, 4.0, 18.5)), _P(*rk(57.8, 72.0, 4.0, 15.0)), _P(*rk(154.1, 159.6, 4.8, 17.0))]
PAVED = []; LAWNS = []; TREES = {}; NYTRAE = []; ART = []; SKILTE = []; KLASSE = {}; CARS = []
