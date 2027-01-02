# Ingemannsgade from Vestensborg Alle to Noerre Boulevard, house by house: nos. 3-13 on the south side, 4-8, 12, 12B and 14-16 on the north side.
# Seen on Street View September 2025 from both ends; the middle has no pictures of its own. Guessed: backs, gardens, most side windows, the fronts of nos. 3, 5 and 7 and what the trees hide of nos. 4, 6 and 8.
# vp(s, o) = metres from Vestensborg Alle along the OSM line, o > 0 = NORTH-EAST (even numbers); the kerbs stand at o 3.5 and -2.5 and the centre line lies .5 m north (moved in by_osm.json).
import brorson, sys
globals().update({k: v for k, v in vars(brorson).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); k0 = len(S3); random.seed(185); N = 'Ingemannsgade '
V = [(477.1, 828.9), (395.6, 883.0)]; L_ = math.dist(*V); U_ = ((V[1][0] - V[0][0]) / L_, (V[1][1] - V[0][1]) / L_); VS = []; S_ = [0, L_]
def vp(s, o): return (V[0][0] + U_[0] * s + U_[1] * o, V[0][1] + U_[1] * s - U_[0] * o)
pt = vp
def led(s0, s1): return [s0, s1]
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(JJ, 'pl mu stakit kv kl _P M skab'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx busk plader silh'); _om(sys.modules['tvaer'], 'hm'); _om(E3, 'ccw staak sten'); _om(sys.modules['tesdorpf'], 'liste brev'); _om(nbouley, 'sok trin'); _om(moelle, 'plan_'); _om(sys.modules['ryesgade'], 'rende')
_om(thorsen, 'vg kae bag side bue_ tag fri'); _om(thorsen2, 'frontgavl tand ind hh hv_ kant_ pil_ kasse hegn flade sten_klods'); _om(brorson, 'stenmur'); blaagran = sys.modules['soender'].blaagran
def S(n, s0, s1, o, D, e, c): return hm(n, vp(s0, -o), vp(s1, -o), D, e, c)                             # south side: x = s - s0
def E(n, s1, s0, o, D, e, c): return hm(n, vp(s1, o), vp(s0, o), D, e, c)                               # north side: x = s1 - s
def lam(i, s, o): a, c = vp(s, 0), vp(s, o); staak(i, c, ((a[0] - c[0]) / abs(o), (a[1] - c[1]) / abs(o)), 7.0, 1.0)
TH = math.atan2(U_[0], U_[1])
def bil(k, s, o, a=0): return (*vp(s, o), TH + math.pi * a, 8611 + 977 * k)
LRB, GUB, BRU2 = B(.42, .215, .145), B(.50, .37, .20), (.040, .024, .018); MBL, HVP, SVK = (.066, .078, .110), (.70, .70, .69), (.045, .048, .055); CRM = (.62, .58, .49); GRT = (.045, .075, .055); SKF = (.070, .072, .078)

# ================= south side
# ---- no. 3: red-brown brick house on two floors under a low dark hipped roof, a lower part towards no. 5
h, q, L, F = S('3', 39.7, 49.7, 10.5, 10.4, 5.5, RBD); f, r, b, l = F; sok(F, .6, (.33, .32, .31)); valm(h, q, 0, L, 0, 10.4, 5.5, 1.5, SKF, .6); rende(f, 5.5, (.1,))
for x in (2.3, 7.6): vg(f, x, 1.6, 2.95, 2.0, 3, 1, HVID, RBM); vg(f, x, 4.0, 5.2, 2.0, 3, 1, HVID, RBM)
doer(f, 5.0, .6, 2.7, .95, HVID, .05, True); f.box(4.2, 5.8, 2.85, 2.97, HVK, .9, 0); trin(h, f, 5.0, 1.5, .6, SB2, 3); vg(f, 5.0, 4.1, 5.1, .9, 1, 1, HVID, RBM); kae(f, ((2.3, 1.2), (7.6, 1.2)), .12, .5); side(r, (3, 7), (1.6, 4.0)); side(l, (3, 7), (1.6, 4.0)); bag(b, 2); skorst(h, f, 5.4, 5.6, 6.6, 7.8, RBM, .6); slut(h)
h, q, L, F = S('3, sidebygningen', 49.7, 51.8, 15.8, 4.9, 2.6, RBD); fladt(h, F, 2.6, HVK, FELT); doer(F[0], 1.05, .1, 2.1, .9, BRU2, .04); slut(h)
h, q, L, F = S('3, udbygningen', 37.0, 39.7, 15.3, 7.2, 2.7, RBD); fladt(h, F, 2.7, HVK, FELT); vg(F[0], 1.4, 1.0, 2.1, 1.3, 2, 1); slut(h)
# ---- no. 5: red brick bungalow, hipped roof of red tiles with a gable towards the road, white windows
h, q, L, F = S('5', 52.9, 62.7, 9.6, 12.7, 3.9, RB); f, r, b, l = F; sok(F, .8, (.40, .39, .37)); valm(h, q, 0, L, 0, 12.7, 3.9, 3.1, RTD, .45); rende(f, 3.9, (L - .1,)); frontgavl(h, f, .9, 5.3, 3.9, 2.2, RB, RTD, 4.5, .05, .18, RBM)
vg(f, 3.1, 1.7, 3.1, 2.3, 3, 2, HVID, RBM); vg(f, 3.1, 4.1, 4.9, .8, 2, 2, HVID, RBM); vg(f, 8.3, 1.8, 3.05, 1.5, 2, 2, HVID, RBM); doer(f, 6.4, .8, 2.85, .95, HVID, .05, True); trin(h, f, 6.4, 1.4, .8, SB2, 4, BLK); kae(f, ((3.1, 1.4), (8.3, 1.1)), .2, .6); [vg(r, x, 1.8, 3.1, w, 2, 2, HVID, RBM) for x, w in ((1.9, .9), (4.4, 1.3), (9.0, 1.1))]; side(l, (3, 8), (1.8,)); bag(b); skorst(h, f, 5.6, 6.8, 6.2, 8.0, RBM, .6); slut(h)
# ---- no. 7: yellow brick box on two floors, flat roof with a broad dark overhang; narrow white windows
h, q, L, F = S('7', 68.3, 77.7, 7.75, 9.65, 6.35, GUB); f, r, b, l = F; sok(F, .55, (.33, .32, .30)); fladt(h, F, 6.35, (.10, .10, .105), FELT); [y.box(-.5, y.L + .5, 6.28, 6.52, (.085, .085, .09), .5, 0) for y in F]; [y.box(-.52, y.L + .52, 6.45, 6.56, (.50, .51, .51), .54, .44) for y in F]
[vg(f, x, z, z + 1.25, .78, 1, 1, HVID, (.40, .30, .17)) for x in (5.65, 7.45) for z in (1.75, 4.7)]; vg(f, 2.0, 4.6, 5.9, 2.0, 3, 1, HVID, (.40, .30, .17)); vg(f, 2.0, 1.65, 3.0, 2.0, 3, 1, HVID, (.40, .30, .17)); doer(f, 4.3, .55, 2.65, .95, BRU2, .05, True); trin(h, f, 4.3, 1.4, .55, SB2, 3); r.box(r.L - 1.5, r.L - 1.4, .3, 6.2, ZN, .12, .02); side(l, (3, 6.5), (1.7, 4.7)); bag(b, 2); O4.ror(h, f.p(6.5, 0, .09)[:2], .04, .2, 6.2, ZN, 6); slut(h)
h, q, L, F = S('7, sidebygningen', 66.4, 68.3, 11.4, 3.8, 2.7, GUB); fladt(h, F, 2.7, (.10, .10, .105), FELT); slut(h)
# ---- no. 9: yellow brick bungalow under a heavy brown-red hipped roof, two narrow windows towards the road and one towards no. 11, all in dark brown frames
h, q, L, F = S('9', 80.8, 90.2, 9.4, 11.3, 3.95, GUB); f, r, b, l = F; sok(F, .55, (.36, .34, .30)); valm(h, q, 0, L, 0, 11.3, 3.95, 2.35, RTD, .55); rende(f, 3.95, ())
h.face(vp(84.7, -9.4), vp(84.7, -7.8)).rect(0, 1.6, 0, 3.95, GUB); g = h.face(vp(84.7, -7.8), vp(90.2, -7.8)); g.rect(0, g.L, 0, 3.95, GUB); k_ = h.face(vp(90.2, -7.8), vp(90.2, -9.4)); k_.rect(0, k_.L, 0, 3.95, GUB); h.parts.append(Polygon([vp(84.7, -7.8), vp(90.2, -7.8), vp(90.2, -9.4), vp(84.7, -9.4)])); rende(g, 3.95, (g.L - .05,), ZN)
m_ = vp(87.45, -12.2); R = [vp(84.15, -7.25), vp(90.75, -7.25), vp(90.75, -12.6), vp(84.15, -12.6)]; hg_ = vp(87.45, -10.4); h.slope([(*R[0], 3.9), (*R[1], 3.9), (*hg_, 5.75), (*hg_, 5.75)], RTD); h.slope([(*R[1], 3.9), (*R[2], 3.9), (*m_, 5.75), (*hg_, 5.75)], RTD); h.slope([(*R[3], 3.9), (*R[0], 3.9), (*hg_, 5.75), (*m_, 5.75)], RTD)
[vg(g, x, 1.75, 3.45, .55, 1, 1, BRU2, (.40, .30, .17)) for x in (1.45, 3.7)]; [g.box(x - .09, x + .09, 3.3, 3.5, (.10, .075, .05), .1, 0) for x in (4.6,)]; vg(r, 1.0, 1.95, 3.45, 1.35, 2, 1, BRU2, (.15, .10, .065)); r.box(-.55, -.3, 3.1, 3.45, (.05, .05, .05), .05, 0); doer(f, 2.6, .55, 2.65, .95, BRU2, .05, True); f.box(1.7, 3.5, 0, .5, SB2, 1.0, 0); vg(r, 5.8, 1.9, 3.3, 1.5, 2, 1, BRU2, (.15, .10, .065)); side(l, (3, 8), (1.9,)); bag(b); skorst(h, f, 5.0, 5.8, 5.8, 7.2, (.30, .28, .26), .6); slut(h)
h, q, L, F = S('9, sidebygningen', 78.6, 80.8, 13.5, 5.1, 2.5, GUB); fladt(h, F, 2.5, (.10, .10, .105), FELT); slut(h)
# ---- no. 11: white house on two floors with a dark blue field round the left windows, broad dark eaves, bed of black gravel behind boulders
h, q, L, F = S('11', 92.5, 105.6, 7.75, 9.35, 6.7, HVP); f, r, b, l = F; sok(F, .42, MBL); f.rect(2.0, 6.08, .3, 4.85, MBL, .025); valm(h, q, 0, L, 0, 9.35, 6.75, .9, SVK, .95); [y.box(-.9, y.L + .9, 6.62, 6.78, SVK, .9, 0) for y in F]; [y.box(-.95, y.L + .95, 6.72, 6.86, (.16, .165, .175), 1.02, .9) for y in F]
for x in (3.16, 10.1): vg(f, x, 4.95, 6.2, 2.25, 1, 1, HVID, MBL); vg(f, x, 2.12, 3.45, 2.25, 1, 1, HVID, MBL); [f.box(x + d - .035, x + d + .035, z, z + 1.3, HVID, .10, .05) for d in (-.58, .58) for z in (4.95, 2.13)]; kae(f, ((x + (1.45 if x < 5 else -1.45), 1.15),), .42, .88)
vg(f, 6.65, 3.62, 4.85, 1.1, 2, 1, HVID, MBL); doer(f, 6.7, .52, 2.5, .92, HVK, .05); f.rect(6.3, 7.1, 2.1, 2.4, GLASS, .075); f.box(6.1, 6.2, .5, 2.55, (.10, .05, .04), .07, 0); f.box(6.02, 7.3, 2.5, 2.6, (.10, .05, .04), .07, 0); O4.ror(h, f.p(7.42, 0, .07)[:2], .03, .5, 6.6, HV, 6)
f.box(6.0, 7.35, 0, .5, SB2, .75, 0); f.box(5.9, 7.45, 0, .25, SB2, 1.1, 0); side(r, (2.5, 6.5), (2.1, 5.0)); side(l, (2.5, 6.5), (2.1, 5.0)); bag(b, 2); f.box(7.25, 7.55, .5, 1.05, (.030, .030, .033), .55, .1); slut(h)
# ---- no. 13: low white house with a brown-red saddle roof, dark windows, dark entrance under a thin canopy, green steps
h, q, L, F = S('13', 109.0, 122.5, 8.3, 8.6, 4.5, HVP); f, r, b, l = F; sok(F, .28, (.055, .058, .066)); sadel(h, q, 0, L, 0, 8.6, 4.5, 2.95, RTD, 's', HVP, .12); rende(f, 4.5, (.12,), ZN)
for x, z0, z1, w, n in ((1.97, 2.25, 3.55, 2.1, 2), (4.55, 2.05, 3.55, .72, 1), (10.88, 1.8, 3.6, .92, 1)): vg(f, x, z0, z1, w, n, 2 if x > 10 else 1, BLK, (.07, .07, .075))
vg(f, 1.97, .42, 1.02, 2.1, 2, 1, BLK, (.07, .07, .075)); f.rect(6.38, 8.5, 1.25, 3.75, (.050, .053, .060), .03); [f.box(6.38, 8.5, z, z + .03, (.45, .45, .45), .045, .02) for z in (2.05, 2.95)]; doer(f, 7.55, 1.25, 3.5, 1.0, BLK, .05, True); f.box(6.0, 8.7, 3.8, 3.9, (.16, .165, .17), 1.15, 0); f.label(6.72, 3.2, .3, .24, .045, '13', '#e9e9e6', '')
TRG = (.060, .085, .070); f.box(6.3, 8.55, 0, 1.22, TRG, 1.15, 0); [f.box(6.2 - .06 * i, 8.0, 0, 1.22 - .2 * i, TRG, 1.15 + .26 * i, 0) for i in range(1, 6)]; railing(h, f.p(6.3, 0, .1)[:2], f.p(6.3, 0, 1.15)[:2], 1.22, 2.2, BLK, .5); railing(h, f.p(8.5, 0, .1)[:2], f.p(8.5, 0, 1.15)[:2], 1.22, 2.2, BLK, .5); h.parts.append(Polygon([f.p(x, 0, d)[:2] for x, d in ((6.0, 0), (8.55, 0), (8.55, 1.6), (6.0, 1.6))]))
vg(l, l.L - 2.6, 1.9, 3.1, .5, 1, 1, BLK, (.07, .07, .075)); [l.window(l.L - x, .35, .95, 1.0, 2, 1, BLK, .07, .05) for x in (1.9, 4.2)]; side(r, (3, 6), (1.9,)); bag(b); skorst(h, f, 9.3, 6.0, 6.4, 7.9, HVP, .55); slut(h)
h, q, L, F = S('13, bagbygningen', 107.9, 113.5, 16.9, 3.0, 2.8, HVP); fladt(h, F, 2.8, SVK, FELT); slut(h)

# ================= north side
# ---- no. 4: long low yellow brick house with flat roofs, cream parts, a low garage forward to the road
h, q, L, F = rhx(N + '4', [vp(53.0, 13.3), vp(40.8, 13.4), vp(40.7, 19.1), vp(38.5, 19.1), vp(38.5, 26.4), vp(53.0, 26.4)], 0, 3.7, GUB) if 0 else (None,) * 4
h, q, L, F = E('4', 53.0, 40.7, 13.35, 13.05, 3.7, GUB); f, r, b, l = F; sok(F, .35, (.36, .34, .30)); fladt(h, F, 3.72, (.46, .47, .48), FELT); [y.box(-.45, y.L + .45, 3.55, 3.7, (.52, .52, .50), .45, 0) for y in (f, r, l)]
f.rect(.05, 7.0, .35, 3.55, CRM, .02); r.rect(0, 5.6, .35, 3.55, CRM, .02); vg(f, 2.6, 1.2, 2.75, 2.6, 3, 1); vg(f, 9.4, 1.0, 2.8, 2.6, 3, 1); doer(f, 5.7, .35, 2.5, .95, HVK, .05, True); doer(r, 1.5, .35, 2.5, .9, HVK, .05, True); vg(r, 3.6, 1.5, 2.8, 1.4, 2, 1); side(l, (3, 8), (1.4,)); bag(b); skorst(h, f, 8.6, 6.0, 3.7, 5.0, (.20, .195, .19), .8); slut(h)
h, q, L, F = E('4, gavlfløjen', 40.75, 38.5, 19.1, 7.3, 3.65, GUB); f, r, b, l = F; fladt(h, F, 3.68, (.46, .47, .48), FELT); vg(r, 3.3, 1.4, 2.75, 2.6, 3, 1); slut(h)
h, q, L, F = E('4, garagen', 55.3, 48.6, 7.9, 5.4, 2.55, GUB); f, r, b, l = F; fladt(h, F, 2.55, (.30, .25, .20), FELT); [y.box(-.5, y.L + .5, 2.42, 2.66, (.33, .28, .22), .5, 0) for y in (f, r, l)]; f.rect(.5, 3.1, .05, 2.15, (.50, .49, .45), .03); [f.box(.5, 3.1, .05 + .42 * i, .08 + .42 * i, (.30, .29, .27), .045, .02) for i in range(1, 5)]; f.rect(3.6, 6.1, .05, 2.15, (.50, .49, .45), .03); [f.box(3.6, 6.1, .05 + .42 * i, .08 + .42 * i, (.30, .29, .27), .045, .02) for i in range(1, 5)]; slut(h)
# ---- no. 6: cream house under a hipped roof of light red tiles
h, q, L, F = E('6', 67.3, 57.7, 12.9, 14.0, 4.2, CRM); f, r, b, l = F; sok(F, .9, (.44, .42, .37)); valm(h, q, 0, L, 0, 14.0, 4.2, 2.6, RT, .6); rende(f, 4.2, (.1,), HV); vg(f, 2.4, 1.8, 3.3, 2.2, 3, 1); vg(f, 7.4, 1.8, 3.3, 2.2, 3, 1); doer(f, 4.9, .9, 3.0, .95, HVK, .05, True); trin(h, f, 4.9, 1.5, .9, SB2, 5, BLK); [r.rect(1.4 + .32 * i, 1.62 + .32 * i, 2.5 + .32 * j, 2.72 + .32 * j, (.16, .15, .13), .02) for i in range(4) for j in range(3)]; side(r, (5.5, 9.5), (1.8,)); side(l, (3.5, 9), (1.8,)); bag(b); slut(h)
h, q, L, F = E('6, sidefløjen', 68.7, 67.3, 17.1, 5.2, 2.8, CRM); fladt(h, F, 2.8, HVK, FELT); slut(h)
# ---- no. 8: low white house with white boarded gables and solar panels over the whole roof slope towards the road
h, q, L, F = E('8', 86.2, 72.7, 11.0, 11.6, 2.9, HVP); f, r, b, l = F; sok(F, .25, (.20, .20, .205)); sadel(h, q, 0, L, 0, 11.6, 2.9, 2.0, SVK, 's', HVP, .5, (.075, .078, .085)); rende(f, 2.9, (.1,))
for y in (r, l): [y.rect(.24 * i, .24 * i + .02, 2.6, 2.9 + 2.0 * (1 - abs(.24 * i / 5.8 - 1)) - .15, (.48, .48, .47), .012) for i in range(1, int(y.L / .24))]
sp = lambda x, t: f.p(x, 2.9 + 2.0 * t + .11, -5.8 * t)
for i in range(7):
    for j in range(3): x0, x1, t0, t1 = .55 + 1.78 * i, 2.27 + 1.78 * i, .04 + .31 * j, .335 + .31 * j; h.quad([sp(x0, t0), sp(x1, t0), sp(x1, t1), sp(x0, t1)], (.018, .030, .075)); [h.quad([sp(x0 + a, t0), sp(x0 + a + .02, t0), sp(x0 + a + .02, t1), sp(x0 + a, t1)], (.16, .18, .22)) for a in (.0, .58, 1.14, 1.7)]
vg(f, 3.0, .9, 2.3, 2.4, 3, 1); vg(f, 8.0, .9, 2.3, 2.4, 3, 1); doer(f, 11.2, .2, 2.3, .95, BLK, .05, True); side(l, (3, 8), (1.0,)); side(r, (3, 8), (1.0,)); bag(b); slut(h)
h, q, L, F = E('8, carporten', 79.5, 73.7, 9.6, 1.35, 2.3, HVP); fladt(h, F, 2.35, (.075, .078, .085), FELT); vg(F[0], 2.9, .9, 1.9, 2.4, 3, 1); slut(h)
# ---- no. 12: light red brick house with a portal: tall recess under a small gable, broad steps; a winter garden over the garage to the left
h, q, L, F = E('12', 120.9, 108.8, 10.5, 9.1, 4.5, LRB); f, r, b, l = F; X = lambda s_: s_ - 3.9; sok(F, .5, (.45, .43, .40)); sadel(h, q, 0, L, 0, 9.1, 4.5, 2.9, RTD, 's', LRB, .18); rende(f, 4.5, (X(8.0), X(11.35)), HV)
for x in (4.99, 13.85): vg(f, X(x), 2.55, 3.9, 1.1, 1, 1, HVID, (.50, .48, .44)); kae(f, ((X(x) + .05, .9),), .85, 1.5)
frontgavl(h, f, X(8.05), X(11.3), 4.5, 1.25, LRB, RTD, 3.2, .28, .16, (.50, .40, .33)); [f.rect(a, c, 0, 4.5, LRB, .28) for a, c in ((X(8.05), X(8.5)), (X(10.65), X(11.3)))]; f.rect(X(8.5), X(10.65), 1.8, 4.45, (.60, .56, .49), .33); f.rect(X(8.55), X(9.3), 1.85, 4.0, (.33, .30, .26), .35); [f.rect(X(8.62) + .17 * i, X(8.73) + .17 * i, 2.0, 3.85, GLASS, .36) for i in range(4)]; f.rect(X(9.32), X(10.6), 3.95, 4.42, (.48, .44, .38), .35); f.poly([(X(8.5), 4.5), (X(10.65), 4.5), (X(9.67), 5.2)], (.55, .44, .36), .31)
[f.box(X(8.55) - .05 * i, X(10.6) + .05 * i, 0, 1.8 - .225 * i, (.45, .42, .37), .6 + .28 * i, 0) for i in range(8)]; [railing(h, f.p(X(a), 0, .35)[:2], f.p(X(a), 0, .9)[:2], 1.8, 2.75, BLK, .2) for a in (8.5, 10.65)]
for a in (8.35, 10.8):                                                                                  # handrail down the steps
    for z in (.85,): A, Z = f.p(X(a), 1.8 + z, .8), f.p(X(a), .1 + z, 2.6); [h.quad(c, BLK) for c in ([A, Z, (Z[0], Z[1], Z[2] + .05), (A[0], A[1], A[2] + .05)], [Z, A, (A[0], A[1], A[2] + .05), (Z[0], Z[1], Z[2] + .05)])]
    [O4.ror(h, f.p(X(a), 0, d)[:2], .025, 0, z, BLK, 5) for d, z in ((.8, 2.68), (2.6, .98))]
h.parts.append(Polygon([f.p(X(x), 0, d)[:2] for x, d in ((8.3, 0), (10.9, 0), (10.9, 2.6), (8.3, 2.6))])); [vg(r, x, 2.65, 4.0, 1.6, 2, 1, HVID, (.50, .48, .44)) for x in (2.45, 6.5)]; kae(r, ((4.5, 1.1), (6.9, .9)), .75, 1.65); side(l, (6,), (2.6,)); bag(b); skorst(h, f, 2.5, 5.4, 6.6, 7.9, LRB, .55); slut(h)
h, q, L, F = E('12, vinterhaven over garagen', 124.7, 120.9, 10.5, 6.8, 4.15, LRB); f, r, b, l = F; fladt(h, F, 4.1, HVK, FELT); [y.box(-.15, y.L + .15, 3.95, 4.32, HVK, .18, 0) for y in (f, l)]; f.rect(.2, 3.6, 2.45, 3.9, HVK, .03); [f.window(x, 2.6, 3.75, .85, 1, 1, HVID, .07, .06) for x in (.75, 1.9, 3.05)]; f.rect(.25, 3.7, 1.55, 1.75, (.45, .43, .40), .12); f.rect(1.1, 3.55, .05, 1.55, (.66, .66, .64), .04); [f.box(1.1, 3.55, .05 + .3 * i, .07 + .3 * i, (.42, .42, .41), .055, .03) for i in range(1, 5)]; vg(l, l.L - 1.6, 2.6, 3.75, 1.9, 2, 1); slut(h)
h, q, L, F = E('12B, blåt skur', 111.5, 107.9, 22.4, 3.6, 2.4, (.17, .20, .24)); fladt(h, F, 2.4, (.12, .13, .15), FELT); [y.box(.3 * i, .3 * i + .03, 0, 2.3, (.11, .13, .16), .03, 0) for y in F for i in range(1, int(y.L / .3))]; slut(h)
# ---- nos. 14-16: double house of light red brick, steep tiled front, tall gable with a white window band under it
h, q, L, F = E('14-16', 149.9, 133.5, 10.6, 8.8, 4.85, LRB); f, r, b, l = F; sok(F, .9, (.45, .43, .40)); EK, KN, KR = 4.85, 7.15, .7
for y, m in ((r, 0), (l, 1)): P_ = [(0, EK), (y.L, EK), (y.L - KR, KN), (KR, KN)]; y.poly(P_, LRB)
for y in (0, 1): D_ = (0, 8.8)[y]; i_ = (KR, 8.8 - KR)[y]; A_1 = [q(-.15, D_ + (-.2, .2)[y]), q(L + .15, D_ + (-.2, .2)[y]), q(L + .15, i_), q(-.15, i_)]; h.slope([(*A_1[0], EK - .1), (*A_1[1], EK - .1), (*A_1[2], KN), (*A_1[3], KN)], RT)
valm(h, q, 0, L, KR, 8.8 - KR, KN, 2.1, RT, .18); [tand(f, 4.75, a, c, RBM) for a, c in ((0, 5.0), (9.6, L))]; rende(f, EK, (L - .1, .1))
frontgavl(h, f, 5.05, 9.55, 7.0, 2.75, LRB, RT, 4.6, .5, .15, RBM); [h.face(f.p(a, 0, c)[:2], f.p(a, 0, d)[:2]).rect(0, .5, 0, 7.0, LRB) for a, c, d in ((5.05, 0, .5), (9.55, .5, 0))]; h.parts.append(Polygon([f.p(x, 0, d)[:2] for x, d in ((5.05, 0), (9.55, 0), (9.55, .5), (5.05, .5))])); g = h.face(f.p(5.05, 0, .5)[:2], f.p(9.55, 0, .5)[:2]); [vg(g, x, 5.4, 6.75, 1.75, 4, 3, HVID, LRB) for x in (1.2, 3.3)]; O4.karnap(h, g, [(.35, 0), (.9, .6), (3.6, .6), (4.15, 0)], 4.3, LRB, HVK, [(2.75, 4.05)], .15, 2, HVID, HVID, .85)
for x in (2.0, 12.2): gkv(h, f, x, 5.2, 2.5, 1.7, .1, 1.7, HVID, RT, 2.1, 5.4, 6.7, 4, 3, -.1, HVID, RT, .12); vg(f, x, 2.65, 4.05, 2.2, 4, 3, HVID, LRB); kae(f, ((x, 1.1),), .25, .75)
vg(f, 15.3, 3.4, 4.05, .95, 2, 2, HVID, LRB); doer(f, 15.0, .9, 2.9, .95, GRT, .05, True); trin(h, f, 15.0, 1.3, .9, SB2, 5, BLK)
[vg(r, x, 5.4, 6.55, .95, 1, 1, HVID, LRB) for x in (3.7,)]; [vg(r, x, 5.75, 6.6, .5, 1, 1, HVID, LRB) for x in (5.15, 6.25)]; [vg(r, x, 2.7, 3.95, w, 1, 1, HVID, LRB) for x, w in ((3.7, .95), (5.15, .5), (6.25, .5))]; side(l, (3, 6), (2.3, 5.4)); bag(b); [skorst(h, f, x, 4.4, 8.4, 10.2, LRB, .7) for x in (3.6, 11.5)]; slut(h)

# ================= gardens, south side
SPAND = (.030, .034, .032); BJÆ = (.20, .145, .075); MUS = (.42, .40, .36); STG9 = (.150, .138, .112)
hh('hækken ved nr. 1', 27.5, 36.4, -6.7, 1.1, 1.5, HG2, 450)
hh('3, hækken', 40.6, 43.6, -6.8, 1.2, 1.85, HG1, 451); hh('3, hækken mod nr. 5', 45.9, 51.0, -6.8, 1.2, 1.85, HG1, 452); brev('3, postkasse', 44.0, -6.5)
hegn('5, grønt stakit', 56.9, 62.9, -6.5, 1.1, (.045, .085, .060), .12, .08); [busk('5, staude %d' % i, vp(57.6 + 1.5 * i, -7.5), 1.4, .9 + .25 * (i % 3), (HG2, (.15, .15, .035), HG1)[i % 3], 18300 + i) for i in range(4)]; kant_('5, kantsten', 53.0, 56.0, -6.3, .2)
[kasse('7, trætrin %d' % i, 76.9, -6.75 - .32 * i, 1.5, .3, .22 + .2 * i, BJÆ) for i in range(4)]; [busk('7, busk %d' % i, vp(s, -6.95), w, z, c, 18310 + i) for i, (s, w, z, c) in enumerate(((69.6, 1.5, 1.1, HG2), (71.0, 1.3, .9, (.12, .13, .04)), (74.6, 1.6, 1.5, HG1), (75.6, 1.1, .8, (.14, .09, .035))))]; brev('7, postkasse', 78.6, -6.45)
kant_('9, lav mur', 79.0, 89.4, -6.3, .42, (.20, .175, .15), .3); [busk('9, busk %d' % i, vp(s, o), w, z, c, 18320 + i) for i, (s, o, w, z, c) in enumerate(((80.3, -7.4, 1.5, .9, (.07, .085, .04)), (81.9, -7.3, 1.7, 1.1, HG2), (84.3, -7.3, 1.5, 1.4, HG1)))]; busk('9, den store runde busk', vp(83.1, -8.5), 2.3, 2.5, HG1, 18324); busk('9, lysegrøn cypres', vp(81.0, -8.5), 1.0, 2.0, (.10, .16, .030), 18325)
hh('9, hækken', 85.6, 91.3, -7.05, 1.0, 1.4, HG1, 453); [kasse('9, affaldsspand %d' % i, 88.9 + .66 * i, -6.1, .58, .62, 1.05, SPAND) for i in range(3)]
SRT = (.024, .026, .032)
for i, (a, c) in enumerate(((92.7, 98.65), (99.95, 105.2))):
    pl('11, sort skærvebed %d' % i, [(a, -7.72), (c, -7.72), (c, -5.95), (a, -5.95)], SRT, .07); R_ = random.Random(91 + i); s = a + .3
    while s < c: w = R_.uniform(.45, .8); g = R_.uniform(.8, 1.15); sten('11, kampesten %d' % int(s * 10), vp(s, -6.0), w * 1.1, R_.uniform(.26, .36), tuple(v * g for v in STG9), 18340 + int(s * 10) % 90); s += w * .95
[sten('11, sten ved trinnet %d' % i, vp(s, o), .5, .32, STG9, 18430 + i) for i, (s, o) in enumerate(((98.6, -6.5), (98.6, -7.0), (100.0, -6.5), (100.0, -7.0)))]
for i, (s, o) in enumerate(((94.7, -7.1), (95.4, -6.9))): h = ny(N + '11, krukke %d' % i); O4.ror(h, vp(s, o), .24, 0, .4, (.16, .17, .19), 9); h.parts = [Point(vp(s, o)).buffer(.2)]; slut(h); busk('11, blomster %d' % i, vp(s, o), .6, .75, (.20, .12, .03), 18440 + i)
busk('11, lille nåletræ', vp(101.3, -7.0), .5, 1.25, (.045, .075, .035), 18442); kasse('11, stablede fliser', 104.4, -6.75, 1.25, 1.0, 1.45, (.33, .345, .36)); [kasse('11, flisestak lag %d' % i, 104.4, -6.75, 1.29, 1.04, .12 + .22 * i, (.25, .262, .275)) for i in range(6)] if 0 else None
[kasse('13, affaldsspand ved gavlen %d' % i, 108.35, -9.6 - .72 * i, .6, .6, 1.05, SPAND) for i in range(4)]
pl('13, lyst grus', [(109.1, -8.28), (114.9, -8.28), (114.9, -6.25), (109.1, -6.25)], (.40, .405, .41), .06); pl('13, lyst grus 2', [(117.7, -8.28), (122.4, -8.28), (122.4, -6.25), (117.7, -6.25)], (.40, .405, .41), .06); kant_('13, kantsten', 109.0, 115.0, -6.2, .12, (.30, .30, .295), .12); kant_('13, kantsten 2', 117.7, 122.5, -6.2, .12, (.30, .30, .295), .12)
kasse('13, sort spand', 114.2, -6.9, .6, .6, 1.05, SPAND); h = ny(N + '13, blå krukke'); O4.ror(h, vp(119.0, -7.3), .25, 0, .55, (.035, .05, .16), 10); h.parts = [Point(vp(119.0, -7.3)).buffer(.2)]; slut(h); busk('13, plante i krukken', vp(119.0, -7.3), .55, .95, HG2, 18443)
kasse('13, sort skur', 127.6, -14.0, 2.4, 1.6, 1.5, (.05, .052, .058))
mu('hjørnet, lav mur under hækken', [(147.0, -6.15), (154.8, -6.15)], .35, (.33, .31, .27), (.30, .28, .24), .25); hh('hjørnet, bøgehækken', 136.5, 154.8, -6.75, 1.1, 1.6, HG1, 454)

# ---- the white garage behind Nørre Boulevard 56: brown door towards the street, a low parapet with a tile edge
R = [vp(*p) for p in ((135.3, -10.4), (130.7, -8.7), (127.1, -16.6), (131.2, -17.4), (132.8, -14.9))]
if Polygon(R).exterior.is_ccw is False: R = R[1::-1] + R[:1:-1]                                            # the door front stays the first side
h, F = rhx(N + 'hjørnets hvide garage', R, 0, 3.4, (.60, .59, .56)); fladt(h, F, 3.4, MUS, FELT); [y.rect(0, y.L, 3.36, 3.46, (.24, .085, .05), .05) for y in F]; [y.rect(0, y.L, 0, .25, (.13, .11, .10), .03) for y in F]; F[0].rect(1.3, 4.1, .1, 2.35, (.17, .105, .065), .04); [F[0].rect(1.3, 4.1, .1 + .28 * i, .13 + .28 * i, (.09, .055, .035), .055) for i in range(1, 8)]; slut(h)

# ================= gardens, north side
mu('4, hvid mur', [(37.3, 7.15), (47.9, 7.05)], .75, HV, (.56, .56, .54), .22); hegn('4, sort jernhegn', 37.3, 47.9, 7.1, 1.45, BLK, .13, .02); [busk('4, vinranker %d' % i, vp(38.3 + 1.75 * i, 8.1), 1.9, 1.55 + .2 * (i % 2), ((.14, .17, .035), (.09, .13, .03))[i % 2], 18450 + i) for i in range(6)]; busk('4, rund busk', vp(44.6, 10.6), 3.0, 2.9, HG1, 18457)
kasse('4, affaldsspand', 48.2, 6.95, .6, .6, 1.05, SPAND); pil_('4, hvid stolpe', 37.0, 7.15, .45, 1.45, HV, HV)
mu('6, hvid mur', [(56.0, 7.3), (69.5, 7.3)], .7, (.60, .595, .57), (.45, .44, .42), .22); [busk('6, buske ved muren %d' % i, vp(56.9 + 2.0 * i, 8.6 + .3 * (i % 2)), 2.3, z, c, 18460 + i) for i, (z, c) in enumerate(((1.9, HG1), (1.5, HG2), (2.1, (.17, .16, .035)), (2.3, (.085, .10, .035)), (1.6, (.19, .17, .04)), (2.7, (.13, .035, .035)), (2.3, (.16, .05, .03))))]
VED = ((.075, .11, .028), (.10, .125, .032), (.085, .10, .03), (.13, .135, .04))
[busk('8, tilgroet skrænt %d' % i, vp(71.5 + 2.15 * i, 8.5 + .35 * (i % 3)), 3.0, 1.9 + .35 * ((i * 5) % 3) - (.5 if i > 8 else 0), VED[i % 4], 18470 + i) for i in range(11)]; [busk('8, lavt kratt mod fortovet %d' % i, vp(72.5 + 2.3 * i, 7.6), 2.4, .95 + .2 * (i % 2), VED[(i + 1) % 4], 18485 + i) for i in range(9)]
busk('8, det store hjørnekrat', vp(90.2, 11.6), 4.6, 4.4, (.10, .15, .030), 18495); busk('8, rødligt krat', vp(88.4, 15.0), 3.0, 4.6, (.10, .075, .035), 18496); [busk('8, krat ved Kaj Munksvej %d' % i, vp(92.6, 11.5 + 2.6 * i), 2.9, 1.5 + .2 * (i % 2), VED[i % 4], 18497 + i) for i in range(5)]
def vejvis(n, s, o, v):                                                                                 # low blue sign with two boards: the quarter and the street
    h = ny(N + n); a = math.radians(v); A, Z = [(vp(s, o)[0] + k * .75 * math.cos(a), vp(s, o)[1] + k * .75 * math.sin(a)) for k in (-1, 1)]
    for P, Q_ in ((A, Z), (Z, A)): y = h.face(P, Q_); y.rect(0, y.L, .55, 1.18, (.045, .13, .36), .02); y.rect(.03, y.L - .03, .87, 1.15, HV, .03); y.label(y.L / 2, 1.01, 1.1, .2, .04, 'Sømarken', '#1f4fa0', ''); y.label(y.L / 2, .71, 1.1, .17, .04, 'Kaj Munksvej', '#ffffff', '')
    [O4.ror(h, p, .03, 0, 1.2, ZN, 7) for p in (A, Z)]; h.parts = [LineString([A, Z]).buffer(.05)]; slut(h)
TD = math.degrees(math.atan2(U_[1], U_[0])); vejvis('skiltet Sømarken vest', 103.6, 7.9, TD + 12); vejvis('skiltet Sømarken øst', 93.0, 8.0, TD - 14)
kant_('12, kanten om bedet', 109.3, 113.2, 7.3, .28, MUS, .25); kant_('12, kanten om bedet vest', 117.0, 120.6, 7.3, .28, MUS, .25); O4.fence(N + '12, mur mod indkørslen', [vp(108.9, 7.4), vp(108.9, 10.3)], .3, MUS, .01, .2, 9) if 0 else mu('12, mur mod indkørslen', [(109.1, 7.4), (109.1, 10.3)], .3, MUS, None, .25)
LYG = ((.20, .115, .050), (.17, .12, .055), (.15, .13, .045), (.20, .09, .045)); [busk('12, lyng %d' % i, vp(s, o), 1.5, z, LYG[i % 4], 18510 + i) for i, (s, o, z) in enumerate(((109.9, 8.3, .8), (111.1, 8.6, 1.0), (112.3, 8.2, .9), (110.5, 9.5, .9), (112.0, 9.6, 1.2), (117.9, 8.3, .9), (119.1, 8.2, 1.0), (120.1, 8.4, .8), (118.6, 9.4, 1.3), (120.0, 9.7, 1.0)))]; busk('12, kristtorn', vp(112.9, 9.5), 1.0, 1.5, (.10, .13, .035), 18521)
[kasse('12, skab %d' % i, s, 6.95, w, .35, z, c) for i, (s, w, z, c) in enumerate(((110.4, .55, .85, (.16, .165, .15)), (109.6, .7, .7, (.20, .205, .21))))]; brev('12, postkasse', 117.1, 7.2); [kasse('12, affaldsspand ved gavlen %d' % i, 108.1, 13.2 + .72 * i, .6, .6, 1.05, SPAND) for i in range(2)]
mu('12, støttemur ved garagen', [(120.7, 7.3), (120.7, 10.4)], .9, MUS, (.38, .36, .33), .22); mu('12, støttemur ved garagen vest', [(124.1, 7.3), (124.1, 10.4)], .95, MUS, (.38, .36, .33), .3); mu('12, lav støttemur vest', [(124.1, 7.3), (129.0, 7.3)], .45, MUS, (.38, .36, .33), .22)
[busk('12, den grønne skrænt %d' % i, vp(s, o), 2.7, z, VED[i % 4], 18530 + i) for i, (s, o, z) in enumerate(((125.7, 8.7, 1.6), (127.5, 8.6, 1.5), (129.3, 8.6, 1.3), (126.3, 10.8, 2.1), (128.6, 10.9, 2.0)))]
hv_('14, hækken mod nr. 12', 131.7, 7.6, 17.5, 1.2, 2.0, HG2, 455); mu('14-16, lav mur', [(132.9, 7.3), (134.3, 7.3)], .5, MUS, (.38, .36, .33), .22); mu('14-16, lav mur vest', [(136.2, 7.3), (147.2, 7.3)], .5, MUS, (.38, .36, .33), .22); [busk('14-16, forhavebusk %d' % i, vp(136.9 + 1.9 * i, 8.5), 1.7, z, c, 18540 + i) for i, (z, c) in enumerate(((1.2, HG2), (1.5, (.15, .12, .04)), (1.1, HG1), (1.6, HG2), (1.0, (.17, .13, .05)), (1.3, HG1)))]
MSP = B(.40, .175, .11)
for i, s in enumerate((149.0, 151.9, 155.0)): pil_('16, murpille %d' % i, s, 6.95, .6, 1.15, MSP, (.25, .085, .048)); m = vp(s, 6.95); h = ny(N + '16, pillens tag %d' % i); R = [vp(s - .4, 6.55), vp(s + .4, 6.55), vp(s + .4, 7.35), vp(s - .4, 7.35)]; [h.slope([(*a, 1.12), (*c, 1.12), (*m, 1.42), (*m, 1.42)], RT) for a, c in zip(R[::-1], R[::-1][1:] + R[::-1][:1])]; h.parts = [Polygon(R).buffer(-.05)]; slut(h)
liste('16, mørk havelåge', [(152.25, 6.95), (154.7, 6.95)], 1.05, (.075, .060, .035)); mu('16, mur mellem pillerne', [(149.3, 6.95), (151.6, 6.95)], .55, MSP, (.25, .085, .048), .25); hv_('16, broget hæk', 150.9, 8.0, 16.0, 1.3, 1.5, (.20, .22, .11), 456)
mu('hjørnet, lav brostensmur', [(155.4, 6.75), (165.8, 6.75)], .35, (.36, .345, .31), (.30, .29, .26), .3); hh('hjørnet, den vilde hæk', 155.5, 165.6, 7.5, 1.0, 1.35, (.065, .095, .030), 457)
[lam(99 + i, s, 6.65) for i, s in enumerate((12.0, 50.8, 86.9, 129.4))]; staak(103, vp(102.2, 9.6), (U_[0], U_[1]), 4.2, .4)
h = ny(N + 'zoneskiltet'); p = vp(15.2, -5.7); O4.ror(h, p, .035, 0, 2.95, ZN, 7)
for a, c in ((vp(15.3, -6.0), vp(15.3, -5.4)), (vp(15.1, -5.4), vp(15.1, -6.0))): y = h.face(a, c); y.rect(0, .6, 2.1, 2.85, (.50, .51, .51), .0); y.label(.3, 2.66, .36, .12, .02, 'ZONE', '#3a3c3e', ''); y.label(.3, 2.38, .36, .3, .02, '30', '#5a5c5e', ''); y.poly([(.08, 2.18), (.13, 2.15), (.52, 2.72), (.47, 2.75)], (.10, .10, .105), .03)
h.parts = [Point(p).buffer(.06)]; slut(h)

A0, A1 = 24.0, 155.0; NYTRAE = [(*vp(12.5, 12.0), 1.5)]; ART = []; TREES = {}; SKILTE = []
CARS = [bil(559, 89.0, -1.55), bil(560, 66.4, -1.5), bil(561, 51.9, 2.55, 1), bil(562, 45.4, 2.55, 1), bil(563, 65.3, -10.2, .5), bil(564, 53.6 - 2.0, -11.5, .5), bil(565, 125.7, -11.0, 1.5), bil(566, 112.6, -1.55)]
KLASSE = {34941559: 2}
STRIBER = [(9, [vp(s, 5.2) for s in (24.0, 60.0, 94.6)], 3.3), (9, [vp(s, 5.2) for s in (101.0, 130.0, 166.5)], 3.3), (9, [vp(s, -4.25) for s in (24.0, 90.0, 163.5)], 3.4)] + [(3, [vp(s, o) for s in S_L], .15) for S_L, o in (((14.0, 60.0, 94.0), 3.55), ((101.6, 130.0, 158.0), 3.55), ((15.0, 90.0, 157.0), -2.55))]
OSM = (615808514, 615806825, 615806725, 615807233, 615805400, 615808711, 615806668, 615807259, 615806610, 615806452, 615807400, 615806521); CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
LAWNS = [flade(27.0, 36.6, -6.1, -20), flade(40.3, 51.5, -6.1, -10.4), flade(53.0, 62.8, -6.1, -9.5), flade(68.0, 91.8, -6.1, -9.4), flade(105.3, 106.9, -6.0, -12), flade(37.2, 48.2, 7.2, 13.2), flade(55.6, 70.5, 7.2, 13.0), flade(70.5, 94.4, 7.0, 24.0), flade(101.6, 105.2, 7.1, 24.0), flade(109.1, 120.6, 7.1, 10.4), flade(124.2, 131.5, 7.1, 19), flade(132.3, 152.0, 7.2, 10.5), flade(155.2, 166.0, 6.9, 12), flade(136.5, 155.0, -6.2, -8.2)]
GRS, FLI, ASF, KIE = (126, 121, 112), (134, 130, 122), (88, 87, 85), (116, 115, 112)
PAVED = [(flade(24.0, 94.4, 3.0, 6.95), ASF), (flade(101.2, 166.5, 3.0, 6.7), ASF), (flade(24.0, 163.5, -2.2, -6.05), ASF), (flade(36.8, 40.2, -6.0, -15.2), GRS), (flade(43.9, 45.6, -6.0, -10.4), FLI), (flade(51.3, 53.0, -6.0, -15.7), GRS), (flade(58.6, 60.0, -6.0, -9.5), FLI), (flade(63.0, 67.9, -6.0, -16.0), ASF), (flade(72.0, 73.3, -6.0, -7.7), FLI), (flade(78.0, 80.4, -6.0, -13.4), GRS), (flade(82.6, 84.2, -6.4, -9.3), FLI), (flade(98.7, 99.9, -6.0, -7.7), FLI), (flade(106.8, 109.0, -6.0, -24), GRS), (flade(122.5, 136.0, -6.0, -13.5), FLI), (flade(122.5, 129.3, -13.0, -20.0), FLI),
         (flade(48.4, 55.5, 6.8, 7.9), GRS), (flade(61.7, 63.1, 7.3, 12.9), FLI), (flade(105.0, 108.9, 6.8, 21.5), ASF), (flade(113.4, 116.9, 6.8, 9.0), FLI), (flade(120.8, 124.0, 6.8, 10.5), ASF), (flade(134.3, 136.1, 6.8, 10.5), FLI), (flade(152.1, 154.8, 6.8, 20), GRS)]
EGNE = Polygon([vp(22, 20), vp(158, 20), vp(158, -14), vp(22, -14)])
FORTOV = ((4.1, 6.5), (-3.0, -5.6))
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
fri(HOUSES, vp, A0, A1, FORTOV, led, .55)
