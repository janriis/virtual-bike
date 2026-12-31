# Gedservej from Danmarksvej to Vendsysselvej: nos. 217, 225, 227, 229 and 231, the garages, the empty plot and the mast on the north side, Grønlandsvej 39 at the corner;
# the white corner house, no. 142, the two long brick rows, Netto with its glass tower and car park, and DK Biler (no. 160) on the south side.
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Guessed: all backs and gardens, side walls, the long sides of the two rows (seen at an angle), Netto's roof behind the ridge, DK Biler's rear hall, the height of the mast (about 34 m).
import math, types
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union
from pontop import *
import pontop as PO
import gedservej2 as G2
import gedservej3 as G3
import ryesgade as RY
import neckel as NK
import gadehuse as G
import oesterbrogade4 as O4
import vestensborg3 as V3
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3)
N = 'Gedservej '
_W = [(1097.7, -1114.7), (1147.9, -1132.5), (1172.1, -1146.8), (1238.2, -1190.1), (1286.0, -1221.4), (1348.1, -1255.2), (1420.3, -1292.8), (1468.2, -1320.6), (1481.1, -1329.6), (1527.2, -1359.1), (1705, -1472.3)]; _L = [0]
for _a, _b in zip(_W, _W[1:]): _L.append(_L[-1] + math.dist(_a, _b))
def pt(t, o):                                                                            # same frame as gedservej5.py: t = metres south-east from the bend at Enighedsvej, o = metres north-east of the centre line
    i = max([j for j in range(len(_W) - 1) if t >= _L[j]] or [0]); a, b = _W[i], _W[i + 1]; l = math.dist(a, b); u, v = (b[0] - a[0]) / l, (b[1] - a[1]) / l; s = t - _L[i]
    return a[0] + u * s - v * o, a[1] + v * s + u * o
def _om(M, names):
    for n in names.split(): f = getattr(M, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
_om(RY, 'pl mu bk port stakit carport'); _om(NK, 'kl nord syd rh wn iso hip'); _om(PO, 'erker kasse')
flad = G2.flad
def rab(n, R, z, c): h, F = rh(N + n, R, 0, z, c); return h, F
def skaev(n, A, Z, D, e, c): return O4.hus(N + n, pt(*A), pt(*Z), D, e, c)
def fri(n, *P, r=.1): h = ny(N + n); h.parts = [Point(pt(*p)).buffer(r) for p in P]; return h                     # small free-standing things
def sokkel(F, z, c): [y.rect(0, y.L, 0, z, c, .035) for y in F]
RO, RB = B(.40, .150, .078), B(.42, .175, .100); RN = B(.32, .115, .062); CR, WH_ = (.62, .575, .46), (.66, .655, .63)
TA, BT = TAG, (.050, .050, .052); SO5 = (.035, .035, .037); FT = (.27, .265, .255); GRUS = (.17, .165, .155); STEN = (.36, .35, .32); STAAL = (.36, .39, .40); RT5 = (.34, .088, .040); ASF = (.085, .085, .088)

# ================= north side
# ---- no. 217 at Danmarksvej: low blue-grey house, new orange tiles, white porch, low rail fence and lavender (was drawn as a flat grey house)
BG = (.33, .35, .42); OR6 = (.46, .170, .075)
h, q, L, F = nord(N + '217', 225.2, 235.2, 9.3, 7.6, 2.6, BG); f, r, b, l = F; sadel(h, q, 0, L, 0, 7.6, 2.6, 3.2, OR6, 's', BG, .3, WH_); f.box(-.1, L + .1, 2.42, 2.6, WH_, .12, 0)
[(f.window(x, .95, 2.15, 1.45, 4, 2, W, .07, .05), f.box(x - .85, x + .85, .83, .95, (.26, .10, .055), .1, 0)) for x in (2.2, 5.0)]; f.rect(8.0, 9.2, .05, 2.2, W, .03); doer(f, 8.6, .1, 2.1, .9, HVB, .05, True); nr(f, .5, 2.05, '217', .3)
[f.poly([(6.9 + a * math.cos(i * math.pi / 8), 1.55 + a * 1.15 * math.sin(i * math.pi / 8)) for i in range(16)], c, o) for a, c, o in ((.36, (.14, .115, .085), .06), (.2, BG, .075))]
h.slope([f.p(7.5, 2.35, 1.3), f.p(9.7, 2.35, 1.3), f.p(9.7, 2.62, .05), f.p(7.5, 2.62, .05)], WH_); f.box(7.5, 9.7, 2.24, 2.36, HVB, 1.32, 0); [f.box(x - .06, x + .06, 0, 2.3, HVB, 1.25, 1.13) for x in (7.65, 9.55)]; [h.quad([f.p(x - .05, 1.3, .05), f.p(x + .05, 1.3, .05), f.p(x + .05, 2.25, 1.15), f.p(x - .05, 2.25, 1.15)], HVB) for x in (7.65, 9.55)]
f.box(9.75, 10.1, 1.0, 1.4, SO5, .5, .2); wn(l, (2.2, 5.4), ((1.0, 2.15),), 1.0); r.window(3.8, 3.5, 4.4, .9, 2, 2, W, .07, .05); l.window(3.8, 3.5, 4.4, .9, 2, 2, W, .07, .05); bagside(b, .9, 2.1); slut(h)
h, F = rab('217, bagbygningen', rk(227.0, 235.2, 16.9, 25.8), 2.5, BG); fladt(h, F, 2.5, (.5, .5, .5), FELT); bagside(F[1], .9, 2.1); slut(h)
O4.rail(N + '217, det lave hegn', [pt(222.8, 7.6), pt(235.4, 7.6)], .75, (.16, .16, .165), 2, 2.4, .08); [bk('217, lavendlerne %d' % i, a, c_, 7.2, .7, .45, (.13, .15, .11), 1600 + i) for i, (a, c_) in enumerate(((223.0, 224.6), (226.2, 227.2), (228.6, 229.6), (231.8, 233.0), (234.0, 236.8), (239.2, 241.4)))]
bk('217, buskene mod Danmarksvej', 222.6, 224.4, 10.4, 2.2, 2.0, (.13, .085, .045), 1608); bk('217, busken ved hjørnet', 225.4, 226.6, 8.5, 1.0, 1.7, (.09, .11, .035), 1609); bk('217, busken midtfor', 228.8, 229.8, 8.6, 1.0, 1.5, (.065, .10, .03), 1610); bk('217, stauderne', 236.0, 242.4, 8.7, 1.6, .5, (.14, .12, .035), 1611); bk('217, blodhasselen', 236.4, 237.4, 12.6, 2.4, 3.6, (.085, .030, .035), 1612); bk('217, busken mod garagerne', 237.4, 238.6, 10.0, 1.8, 2.0, GRON2, 1613)
# ---- the garages at nos. 219-221: long white sheds under black corrugated lean-to roofs, gravel yard between them
HG = (.60, .61, .62); TB = (.055, .060, .068)
def skur6(n, R, z0, z1, c, gav=True):                                                     # R = front left, front right, back right, back left; low edge at the front
    h, F = rab(n, R, z0, c); P = [pt(*p) for p in R]; f, r, b, l = F
    k = (z1 - z0) / r.L; u = lambda p, o_, d: (p[0], p[1]); C = [(R[0][0] - .3, R[0][1] - .3), (R[1][0] + .3, R[1][1] - .3), (R[2][0] + .3, R[2][1] + .3), (R[3][0] - .3, R[3][1] + .3)]
    h.slope([(*pt(*C[0]), z0 + .03), (*pt(*C[1]), z0 + .03), (*pt(*C[2]), z1 + .03), (*pt(*C[3]), z1 + .03)], TB); r.poly([(0, z0), (r.L, z0), (r.L, z1)], c); l.poly([(0, z0), (l.L, z0), (0, z1)], c); b.rect(0, b.L, z0, z1, c)
    r.poly([(-.3, z0 - .22), (r.L + .3, z1 - .2), (r.L + .3, z1 + .06), (-.3, z0 + .04)], (.42, .43, .44), .3); f.box(-.3, f.L + .3, z0 - .2, z0 + .02, (.42, .43, .44), .3, 0); return h, F
h, F = skur6('219, garagen ved vejen', [(243.4, 9.9), (254.2, 9.9), (254.2, 17.5), (242.4, 17.5)], 2.1, 3.5, HG); F[1].box(3.2, 4.0, 1.2, 1.7, (.12, .12, .13), .25, 0); slut(h)
h, F = rab('219, den lave mellembygning', rk(238.8, 243.4, 11.0, 17.4), 2.0, HG); fladt(h, F, 2.0, (.5, .5, .5), FELT); slut(h)
h, F = skur6('219, garagen bagved', [(255.8, 26.2), (256.6, 37.2), (234.0, 38.6), (237.4, 27.6)][::1], 2.3, 2.9, HG); f = F[0]; f.rect(.8, 3.2, .05, 2.0, (.56, .55, .50), .04); slut(h)
h, F = rab('219, garagerne bagest', [(227.8, 45.3), (256.7, 42.9), (257.2, 49.2), (226.0, 51.8)], 2.4, HG); fladt(h, F, 2.4, (.4, .4, .4), FELT); slut(h)
h, F = rab('221, garagerækken', [(265.2, 11.2), (271.6, 11.4), (270.3, 48.7), (263.9, 48.3)], 1.6, HG); f, r, b, l = F; S = [(264.8, 10.8), (272.0, 11.0), (270.7, 49.1), (263.5, 48.7)]
h.slope([(*pt(*S[0]), 1.6), (*pt(*S[1]), 2.35), (*pt(*S[2]), 2.35), (*pt(*S[3]), 1.6)], TB); f.poly([(0, 1.6), (f.L, 1.6), (f.L, 2.3)], HG); r.rect(0, r.L, 1.6, 2.3, HG); b.poly([(0, 1.6), (b.L, 1.6), (0, 2.3)], HG); f.poly([(-.4, 1.42), (f.L + .4, 2.17), (f.L + .4, 2.38), (-.4, 1.63)], (.42, .43, .44), .4)
f.poly([(1.0, .3), (2.6, .1), (3.4, .6), (2.4, 1.1), (1.2, .9)], (.46, .45, .42), .02); [(l.rect(i * 2.65 + .2, i * 2.65 + 2.45, .05, 1.5, (.55, .56, .57), .03), [l.rect(i * 2.65 + .2, i * 2.65 + 2.45, z, z + .02, (.36, .37, .38), .04) for z in (.4, .75, 1.1)]) for i in range(14)]; slut(h)
h = ny(N + '221, lamperne'); RUST = (.17, .09, .055)
for o in (12.6, 17.0, 22.0, 28.0, 35.0): O4.ror(h, pt(264.2, o), .05, 0, 3.0, RUST, 6); h.quad([(*pt(264.2, o - .1), 3.0), (*pt(264.2, o + .1), 3.0), (*pt(262.6, o + .1), 3.35), (*pt(262.6, o - .1), 3.35)], (.55, .56, .57)); h.quad([(*pt(264.2, o - .1), 3.0), (*pt(264.2, o + .1), 3.0), (*pt(262.6, o + .1), 3.35), (*pt(262.6, o - .1), 3.35)][::-1], (.55, .56, .57))
h.parts = [Point(pt(264.2, o)).buffer(.08) for o in (12.6, 17.0, 22.0, 28.0, 35.0)]; slut(h)
h = ny(N + '221, afspærringen'); OR7 = (.62, .11, .04); T7 = [(262.9, 9.8), (263.0, 8.6), (268.6, 8.0)]
for p in T7: kl(h, p[0] - .3, p[0] + .3, p[1] - .15, p[1] + .15, 0, .1, SO5); kl(h, p[0] - .07, p[0] + .07, p[1] - .03, p[1] + .03, .1, 1.05, OR7); kl(h, p[0] - .075, p[0] + .075, p[1] - .035, p[1] + .035, .62, .8, HVB)
h.parts = [Point(pt(*p)).buffer(.08) for p in T7]; slut(h); h = fri('219, betonblokkene', (255.0, 12.6)); kl(h, 254.7, 255.5, 11.8, 14.0, 0, 1.0, (.24, .235, .225)); kl(h, 254.7, 255.1, 9.4, 10.4, 0, .7, (.27, .265, .25)); slut(h); h = fri('219, stenene', (252.6, 8.6), r=.05); V3.sten(h, [pt(249.8, 8.7), pt(255.6, 8.5)], 3, .26, (.40, .39, .36)); slut(h)
bk('219, ukrudtet', 246.4, 251.4, 8.9, .8, .45, (.14, .13, .05), 1615)
# ---- the cleared plot at no. 223: grass and gravel, one big spruce, boulders along the pavement, the old milestone
naal(N + '223, granen', pt(290.2, 11.2), 9.8, 4.4, (.022, .046, .026), 1620, .85, 12); h = fri('223, stenene', *((t, 8.4) for t in (294.6, 297.3, 300.0, 302.6, 305.2))); [V3.sten(h, [pt(t - .5, 8.4), pt(t + .5, 8.4)], i, .42, (.27, .25, .21)) for i, t in enumerate((294.6, 297.3, 300.0, 302.6, 305.2))]; slut(h)
h = fri('223, milestenen', (286.6, 8.5), r=.2); kl(h, 286.4, 286.85, 8.35, 8.65, 0, .55, STEN); kl(h, 286.46, 286.79, 8.39, 8.61, .55, .66, STEN); h.face(pt(286.4, 8.34), pt(286.85, 8.34)).label(.22, .4, .3, .2, .01, '21', '#3a3a38', '#9c9a92'); slut(h); h = fri('223, pælen', (290.0, 9.0)); O4.ror(h, pt(290.0, 9.0), .05, 0, .75, RUST, 6); slut(h)
bk('223, buskene bagest', 276.0, 300.0, 32.0, 3.0, 2.6, (.085, .105, .035), 1621); bk('223, jordbunken', 299.0, 304.0, 26.6, 3.4, .9, (.20, .19, .15), 1622)
# ---- no. 225: tall yellow plastered house, red tiles, bay window, blue-grey plinth, white ramp to the door in the gable
GU6 = (.60, .47, .265); BL6 = (.17, .20, .25)
h, q, L, F = nord(N + '225', 314.6, 323.2, 8.0, 9.4, 4.0, GU6); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.4, 4.0, 4.4, RT5, 's', GU6, .3, (.50, .50, .49)); sokkel(F, .95, BL6); f.box(-.15, L + .15, 3.72, 4.0, GU6, .2, 0); f.box(-.2, L + .2, 3.98, 4.1, (.46, .47, .47), .3, .1)
U = [f.p(a, 0, o)[:2] for a, o in ((1.0, 0), (1.6, .8), (4.0, .8), (4.6, 0))]; h.parts.append(Polygon(U)); O_ = [f.p(a, 0, o)[:2] for a, o in ((.7, 0), (1.45, 1.05), (4.15, 1.05), (4.9, 0))]; h.lid(O_, 3.5, (.36, .37, .37)); [y.box(-.06, y.L + .06, 3.36, 3.52, (.46, .47, .47), .22, 0) for y in [h.face(a, b_) for a, b_ in zip(U, U[1:])]]
h.slope([(*O_[1], 3.52), (*O_[2], 3.52), (*f.p(4.3, 0, .02)[:2], 3.85), (*f.p(1.3, 0, .02)[:2], 3.85)], (.10, .12, .10)); [h.slope([(*a, 3.52), (*b_, 3.52), (*c_, 3.85), (*[(p + s) / 2 for p, s in zip(a, c_)], 3.69)], (.10, .12, .10)) for a, b_, c_ in ((O_[0], O_[1], f.p(1.3, 0, .02)[:2]), (O_[3], O_[2], f.p(4.3, 0, .02)[:2]))]
for i, (a, b_) in enumerate(zip(U, U[1:])): y = h.face(a, b_); y.rect(0, y.L, 0, 3.5, GU6); y.rect(0, y.L, 0, .95, BL6, .03); y.window(y.L / 2, 1.7, 3.25, 1.05 if i == 1 else .6, 2 if i == 1 else 1, 3, W, .08, .05); y.box(y.L / 2 - .65 * (i == 1) - .38 * (i != 1), y.L / 2 + .65 * (i == 1) + .38 * (i != 1), 1.58, 1.7, (.12, .12, .125), .1, 0)
f.window(6.4, 1.7, 3.3, 1.45, 3, 3, W, .09, .06); f.box(5.55, 7.25, 1.56, 1.7, (.12, .12, .125), .11, 0); f.rect(6.0, 6.8, .2, .75, (.13, .12, .12), .05); roer(f, 1.0, 3.7, (.42, .43, .43)); f.label(.55, 2.65, .42, .18, .04, '225', '#6b6250', '#d8c48f'); lys(h, f, 4.6, 4.0, 4.4, 4.7, .42, .9, 1.2); skorst(h, f, 3.3, 5.4, 7.6, 9.1, SK_, .75)
[l.window(x, 4.9, 6.2, .85, 1, 1, (.115, .062, .044), .08, .05) for x in (4.2, 5.6)]; doer(l, 5.4, .75, 2.9, 1.0, (.13, .12, .115), .05); l.box(4.5, 6.3, 2.95, 3.05, (.15, .11, .08), .8, 0); [r.window(x, z0, z1, .95, 2, 1, W, .08, .05) for x, z0, z1 in ((2.6, 1.7, 3.1), (6.4, 1.7, 3.1), (4.7, 4.9, 6.1))]; bagside(b, 1.7, 3.0); slut(h)
h = ny(N + '225, rampen'); RA = [(312.9, 8.0), (314.2, 8.0), (314.2, 13.4), (312.9, 13.4)]; h.slope([(*pt(*RA[0]), .05), (*pt(*RA[1]), .05), (*pt(*RA[2]), .75), (*pt(*RA[3]), .75)], (.13, .13, .135)); g = h.face(pt(312.9, 13.4), pt(312.9, 8.0))
for s in (g, h.face(pt(312.9, 8.0), pt(312.9, 13.4))):
    e_ = (lambda x: .75 - .7 * x / 5.4) if s is g else (lambda x: .05 + .7 * x / 5.4)
    s.poly([(0, 0), (5.4, 0), (5.4, e_(5.4)), (0, e_(0))], (.17, .20, .22)); [s.poly([(0, e_(0) + z), (5.4, e_(5.4) + z), (5.4, e_(5.4) + z + .13), (0, e_(0) + z + .13)], HVB, .03) for z in (.32, .62, .9)]; [s.rect(x, x + .1, e_(x), e_(x) + 1.03, HVB, .04) for x in (0, 1.3, 2.6, 3.95, 5.3)]
g = h.face(pt(314.2, 8.0), pt(314.2, 9.6)); [(s.rect(0, 1.6, .75, .9, HVB, .02), s.rect(.0, .1, .1, .95, HVB, .03)) for s in (g, h.face(pt(314.2, 9.6), pt(314.2, 8.0)))]; h.parts = [Polygon([pt(*p) for p in RA])]; slut(h)
h = fri('225, stenene', (318.0, 7.6), r=.05); V3.sten(h, [pt(311.2, 7.8), pt(312.6, 7.7)], 5, .28, (.30, .28, .24)); V3.sten(h, [pt(315.0, 7.3), pt(324.8, 7.3)], 2, .28, (.31, .29, .26)); slut(h); bk('225, busken ved rampen', 311.0, 312.4, 11.4, 1.8, 1.9, (.09, .125, .035), 1625); bk('225, æbletræet', 319.0, 319.9, 7.6, .8, 2.1, (.10, .12, .035), 1626); bk('225, stauderne', 320.4, 323.6, 7.7, .6, 1.0, (.13, .08, .05), 1627); plankevaerk(N + '225, lågen', [pt(323.7, 11.2), pt(327.4, 11.2)], 1.5, (.085, .060, .045), .14)
# ---- no. 227: white plastered house under mossy grey corrugated roof, metal shutters, dormer wing at the left, garage with parapet and a black flue at the right
H7 = (.60, .595, .575); TG = (.135, .135, .125); JAL = (.055, .057, .062)
h, q, L, F = nord(N + '227', 332.6, 341.6, 9.3, 8.4, 2.75, H7); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.4, 2.75, 4.2, TG, 's', H7, .35, (.20, .205, .20)); sokkel(F, .3, (.07, .09, .15)); [(f.rect(a, a + 2.2, 1.05, 2.55, WH_, .03), f.rect(a + .06, a + 2.14, 1.1, 2.5, JAL, .045), [f.rect(a + .06, a + 2.14, 1.1 + i * .2, 1.12 + i * .2, (.13, .135, .14), .055) for i in range(1, 7)], f.box(a - .05, a + 2.25, .93, 1.05, (.33, .33, .32), .08, 0)) for a in (1.4, 5.0)]
roer(f, .1, 2.6, (.09, .11, .10)); roer(f, L - .15, 2.6, (.10, .20, .17)); lys(h, f, 4.8, 2.75, 4.2, 4.2, .55, .8, 1.0); bagside(b, .9, 2.1); slut(h)
h, q, L, F = nord(N + '227, sidefløjen', 328.2, 332.6, 10.6, 7.1, 2.75, H7); f, r, b, l = F; sadel(h, q, 0, L, 0, 7.1, 2.75, 4.1, TG, 's', H7, .3, WH_); f.window(1.6, .9, 2.3, .8, 1, 1, SO5, .08, .05); sokkel(F, .3, (.07, .09, .15)); flad(h, f, 2.4, 3.5, 2.9, 1.75, 2.4, (.12, .125, .13), 2.3, 3.75, 5.0, 4, -.7); f.box(.7, 4.1, 5.25, 5.4, (.10, .10, .105), -.4, -3.4); bagside(b); slut(h)
BD6 = (.36, .42, .52); h, F = rab('227, garagen', rk(341.7, 344.8, 11.0, 19.0), 3.7, H7); fladt(h, F, 3.75, (.33, .33, .31), FELT); f = F[0]; f.rect(0, f.L, 2.95, 3.7, (.36, .36, .33), .03); f.rect(.35, 2.65, .05, 2.3, BD6, .04); [f.rect(.35 + i * .19, .362 + i * .19, .05, 2.3, (.26, .30, .38), .05) for i in range(1, 12)]; slut(h)
h = fri('227, røgrøret', (342.0, 10.6)); O4.ror(h, pt(342.0, 10.6), .13, 1.6, 5.4, SO5, 8); kl(h, 341.6, 342.0, 10.5, 10.9, 1.6, 2.2, SO5); slut(h)
h, F = rab('227, den bageste garage', [(341.5, 20.8), (346.5, 20.6), (346.8, 25.2), (341.6, 25.2)], 2.6, H7); fladt(h, F, 2.6, (.30, .36, .36), FELT); f = F[0]; f.rect(1.2, 3.6, .05, 1.5, BD6, .04); f.rect(1.2, 3.6, 1.55, 2.2, (.13, .10, .08), .04); slut(h)
h = fri('227, stenrækken', (330.0, 7.8), (335.0, 7.8), (340.0, 7.8), r=.3); V3.sten(h, [pt(328.0, 7.8), pt(341.2, 7.8)], 1, .44, (.25, .235, .205)); slut(h); bk('227, den runde busk', 334.4, 336.4, 8.6, 1.4, 1.8, (.060, .090, .026), 1630); bk('227, syrenen', 329.0, 330.4, 8.9, 1.5, 2.5, (.060, .085, .030), 1631)
mu('229, muren', [(347.4, 9.6), (353.0, 9.6)], 1.75, (.33, .335, .34), HVB, .3); mu('229, stenmuren mod nr. 227', [(347.3, 9.8), (347.3, 24.0)], 1.0, (.46, .455, .43), None, .2); S3[-1].parts = [Polygon([pt(*p) for p in rk(348.2, 348.5, 11.0, 24.0)])]; slut(S3[-1]); mu('229, bedets kant', [(347.4, 8.0), (353.6, 7.7)], .18, STEN, None, .15); bk('229, bedet', 348.0, 353.0, 8.5, .6, .4, (.12, .13, .05), 1632)
# ---- no. 229: grey plaster, glossy black tiles, glazed white porch at the right
GR9 = (.30, .31, .315); T9 = (.055, .062, .075)
h, q, L, F = nord(N + '229', 353.6, 364.4, 8.6, 8.2, 2.8, GR9); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.2, 2.8, 4.1, T9, 's', GR9, .35, WH_); sokkel(F, .28, (.05, .052, .058)); f.box(-.1, L + .1, 2.6, 2.8, WH_, .22, 0); [(f.window(x, 1.15, 2.4, 1.2, 2, 3, W, .09, .06), f.box(x - .72, x + .72, 1.02, 1.15, (.12, .12, .125), .1, 0)) for x in (3.1, 5.7)]
f.box(7.6, 9.5, 0, 2.75, GR9, 1.1, 0); y = h.face(f.p(7.6, 0, 1.12)[:2], f.p(9.5, 0, 1.12)[:2]); y.rect(.15, 1.75, .15, 2.45, W, .02); y.rect(.32, 1.58, .75, 2.3, GLASS, .035); h.slope([f.p(7.4, 2.75, 1.35), f.p(9.7, 2.75, 1.35), f.p(9.7, 3.35, -.2), f.p(7.4, 3.35, -.2)], T9); f.box(7.4, 9.7, 2.6, 2.78, WH_, 1.32, 0)
[g.window(x, 4.4, 5.6, .5, 1, 2, W, .08, .05) for g in (l, r) for x in (3.6, 4.6)]; r.window(2.6, 1.3, 2.4, .5, 1, 2, W, .08, .05); l.window(5.2, 1.6, 2.1, 1.1, 2, 1, W, .08, .05); [lys(h, f, x, 2.8, 4.1, 4.1, .5, .8, 1.0) for x in (3.2, 7.2)]; skorst(h, f, 5.0, 4.4, 6.5, 7.6, (.33, .32, .28), .8); bagside(b, .9, 2.1); slut(h)
h, F = rab('229, garagen', [(356.8, 19.8), (363.4, 20.3), (363.3, 25.8), (356.8, 25.2)], 2.5, GR9); fladt(h, F, 2.5, (.5, .5, .5), FELT); slut(h); h, F = rab('229, drivhuset', rk(351.8, 356.4, 17.0, 20.0), 2.2, HVB); fladt(h, F, 2.25, HVB, HVB); [y.rect(.15, y.L - .15, .7, 2.05, GLASS, .03) for y in F]; slut(h)
spande(N + '229, spandene', [pt(364.9, 7.9), pt(365.6, 7.9), pt(366.2, 8.4)]); h = fri('229, postkassen', (362.4, 7.4)); kl(h, 362.35, 362.45, 7.35, 7.45, 0, .9, SO5); kl(h, 362.2, 362.6, 7.3, 7.5, .9, 1.25, SO5); slut(h)
# ---- no. 231: red brick, orange tiles, blue-edged car port, boulder edge and a full front garden
h, q, L, F = nord(N + '231', 368.2, 375.9, 9.8, 7.6, 2.8, RN); f, r, b, l = F; sadel(h, q, 0, L, 0, 7.6, 2.8, 3.5, OR6, 's', RN, .25, (.40, .41, .42)); [(f.window(x, 1.15, 2.35, 1.75, 2, 1, W, .1, .06), f.box(x - .95, x + .95, 1.02, 1.15, (.16, .16, .165), .1, 0)) for x in (2.2, 5.1)]; f.box(-.1, L + .1, 2.68, 2.82, (.30, .32, .34), .3, .15); roer(f, L - .1, 2.7, (.42, .44, .45)); lys(h, f, 4.0, 2.8, 3.5, 3.8, .5, .85, .9); wn(l, (2.4, 5.4), ((1.15, 2.3),), 1.0); r.window(4.2, 3.6, 4.8, 1.1, 2, 1, W, .08, .05); bagside(b, .9, 2.1); slut(h)
BLK6 = (.060, .095, .16); h, F = rab('231, bagbygningen', [(369.2, 17.5), (377.3, 17.5), (376.9, 25.8), (369.2, 25.1)], 2.5, (.40, .41, .42)); fladt(h, F, 2.55, BLK6, FELT); slut(h)
h = ny(N + '231, carporten'); kl(h, 376.4, 382.0, 13.6, 25.6, 2.35, 2.62, BLK6, FELT); kl(h, 381.7, 382.0, 14.0, 25.4, 0, 2.35, RN); kl(h, 377.6, 382.0, 25.2, 25.5, 0, 2.35, RN); [O4.ror(h, pt(377.7, o), .06, 0, 2.35, HVB, 6) for o in (13.9, 19.0)]; h.parts = [Polygon([pt(*p) for p in rk(381.7, 382.0, 14.0, 25.4)]), Polygon([pt(*p) for p in rk(377.6, 382.0, 25.2, 25.5)])]; slut(h)
h = fri('231, stenrækken', (369.4, 7.9), (373.0, 7.9), (376.6, 7.9), r=.3); V3.sten(h, [pt(367.4, 7.9), pt(377.8, 7.9)], 4, .42, (.27, .26, .245)); V3.sten(h, [pt(382.8, 8.6), pt(382.4, 14.0)], 6, .24, (.36, .30, .25)); slut(h)
[bk('231, forhaven %d' % i, a, c_, o, w, z, c, 1640 + i) for i, (a, c_, o, w, z, c) in enumerate(((367.6, 368.4, 9.0, 1.2, 2.0, (.15, .15, .045)), (368.6, 371.0, 8.8, 1.0, .8, (.09, .11, .04)), (372.2, 374.0, 9.0, 1.2, 1.35, (.050, .095, .026)), (374.8, 375.8, 9.2, 1.0, 1.4, (.035, .055, .028)), (376.4, 377.6, 9.6, 1.4, 1.5, (.13, .075, .04)), (374.0, 377.2, 8.6, .8, .6, (.22, .065, .04)), (376.2, 377.0, 12.0, 1.2, 2.0, GRON)))]
hk(N + '231, hækken mod krattet', pt(383.3, 9.0), pt(382.7, 24.0), .8, 1.35, (.045, .075, .022), 1650); h = fri('233, den gamle låge', (383.4, 8.2), (386.2, 8.0)); kl(h, 383.2, 383.6, 8.0, 8.4, 0, 1.55, STEN); kl(h, 386.1, 386.3, 7.9, 8.1, 0, 1.3, RUST); O4.bar(h, pt(383.7, 8.2), pt(386.1, 8.0), .04, .05, RUST, RUST, False); [kl(h, a, a + .03, 8.05, 8.1, .1, 1.35, RUST) for a in (384.0, 384.5, 385.0, 385.5)]; kl(h, 383.7, 386.1, 8.05, 8.1, 1.3, 1.36, RUST); kl(h, 383.7, 386.1, 8.05, 8.1, .3, .36, RUST); slut(h)
# ---- the overgrown corner at Grønlandsvej with the lattice mast
KR = ((.115, .125, .030), (.075, .100, .028), (.17, .145, .030), (.13, .085, .030), (.060, .085, .028))
for i, (a, c_, o, w, z) in enumerate(((387.4, 419.0, 9.4, 2.2, 2.3), (386.0, 418.6, 11.6, 2.8, 3.1), (384.8, 417.4, 14.4, 3.2, 3.7), (384.8, 415.6, 17.8, 3.6, 4.1), (384.6, 413.6, 21.6, 3.8, 4.2), (384.4, 411.0, 25.6, 3.8, 4.0), (384.4, 408.0, 29.6, 3.8, 3.9))):
    n_ = 4; [bk('233, krattet %d' % (i * 10 + j), a + (c_ - a) * j / n_, a + (c_ - a) * (j + 1) / n_, o + (.35 if j % 2 else -.25), w, z * (.9 + .16 * ((i + 2 * j) % 3)), KR[(i * 2 + j) % 5], 1660 + i * 10 + j) for j in range(n_)]
h = fri('233, stenen med tavlen', (420.6, 11.2), r=.4); h.block([pt(*p) for p in rk(420.2, 421.0, 10.4, 11.8)], 0, 1.35, (.46, .45, .42)); slut(h)
h = ny(N + '233, masten'); MA = (.20, .235, .27); ZT = 34.0; HW6 = lambda z: .78 - .58 * z / ZT; HJ = ((-1, -1), (1, -1), (1, 1), (-1, 1)); cx, cy = 409.6, 16.4
def stang(p, z0, p1, z1, w):                                                              # thin bar seen from all sides
    A_, B_ = pt(*p), pt(*p1); g = h.face(A_, B_) if math.dist(A_, B_) > .02 else None
    for d in ((w, 0), (0, w)): Q_ = [(*pt(p[0] - d[0], p[1] - d[1]), z0), (*pt(p[0] + d[0], p[1] + d[1]), z0), (*pt(p1[0] + d[0], p1[1] + d[1]), z1), (*pt(p1[0] - d[0], p1[1] - d[1]), z1)]; h.quad(Q_, MA); h.quad(Q_[::-1], MA)
M_ = lambda z, s: (cx + s[0] * HW6(z), cy + s[1] * HW6(z)); n6 = 24
for s in HJ: stang(M_(0, s), 0, M_(ZT, s), ZT, .045)
for k in range(n6):
    z0, z1 = ZT * k / n6, ZT * (k + 1) / n6
    for j in range(4): a, b_ = HJ[j], HJ[(j + 1) % 4]; stang(M_(z0, a if k % 2 else b_), z0, M_(z1, b_ if k % 2 else a), z1, .022); (k % 4 == 0) and [h.quad(R_, MA) for g in (h.face(pt(*M_(z1, a)), pt(*M_(z1, b_))),) for R_ in ([g.p(0, z1 - .04, .02), g.p(g.L, z1 - .04, .02), g.p(g.L, z1 + .04, .02), g.p(0, z1 + .04, .02)],)]
O4.ror(h, pt(cx, cy), .03, ZT, ZT + 2.2, MA, 6); h.parts = [Polygon([pt(cx + s[0] * .8, cy + s[1] * .8) for s in HJ])]; slut(h)
# ---- Grønlandsvej: planted triangle with posts, the 30 km sign, no. 39 behind a laurel hedge
h = fri('hjørnet ved Grønlandsvej, pælene', *(P7 := ((427.0, 7.4), (429.2, 7.2), (431.2, 7.2), (433.2, 7.4), (433.8, 9.4), (432.2, 10.6), (430.4, 11.8), (428.4, 12.0), (427.2, 9.8))))
for p in P7: O4.ror(h, pt(*p), .07, 0, .95, (.10, .105, .11), 6); O4.ror(h, pt(*p), .075, .72, .8, HVB, 6)
slut(h); bk('hjørnet, roserne', 428.0, 432.6, 8.4, 1.6, .5, (.10, .12, .035), 1740); bk('hjørnet, roserne bagved', 428.4, 431.6, 10.2, 1.6, .5, (.14, .10, .045), 1741)
h = fri('hjørnet, zoneskiltet', (427.7, 10.2)); [O4.ror(h, pt(t, 10.2), .035, 0, 1.75, (.42, .43, .43), 6) for t in (427.35, 428.05)]; y = h.face(pt(427.3, 10.15), pt(428.1, 10.15)); y.box(0, y.L, .75, 1.75, HVB, .03, 0); y.rect(.08, y.L - .08, .92, 1.67, (.035, .10, .36), .04); y.label(y.L / 2, 1.4, .4, .3, .055, '30', '#ffffff', '#1b4fa8'); y.label(y.L / 2, 1.07, .4, .16, .055, 'ZONE', '#ffffff', '#1b4fa8'); slut(h)
G9 = 'Grønlandsvej '; R9 = B(.27, .105, .062); T39 = (.062, .066, .072)
h, q, L, F = O4.hus(G9 + '39, vestfløjen', pt(437.1, 22.2), pt(442.6, 14.6), 13.6, 2.5, R9); f, r, b, l = F; sadel(h, q, 0, L, 0, 13.6, 2.5, 1.7, T39, 'd', R9, .5, T39); f.window(2.6, 1.0, 2.1, 1.4, 2, 1, SO5, .08, .05); r.window(3.0, .9, 2.1, 1.8, 2, 1, SO5, .08, .05); r.rect(4.4, 5.4, .1, 2.2, (.10, .22, .21), .05); r.window(6.4, .2, 2.2, .9, 1, 1, SO5, .08, .05); bagside(b); slut(h)
h, q, L, F = O4.hus(G9 + '39, sydfløjen', pt(450.3, 14.0), pt(456.7, 18.0), 8.4, 2.5, R9); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.4, 2.5, 1.7, T39, 'd', R9, .5, T39); l.window(4.2, 1.0, 2.1, 1.9, 2, 1, SO5, .08, .05); f.window(3.8, .9, 2.1, 1.8, 2, 1, SO5, .08, .05); bagside(b); slut(h)
h, F = rh(G9 + '39, garagen', [(446.4, 32.8), (448.6, 29.2), (456.8, 34.6), (454.6, 38.0)], 0, 2.4, R9); fladt(h, F, 2.4, SO5, FELT); slut(h)
LAU = (.040, .072, .022); hk(G9 + '39, hækken mod Gedservej', pt(435.0, 9.4), pt(470.0, 9.4), 1.3, 1.3, LAU, 1745); hk(G9 + '39, hækken mod Grønlandsvej', pt(434.4, 10.2), pt(429.8, 17.0), 1.2, 1.3, LAU, 1746); brede(G9 + '39, det mørke hegn', [pt(428.4, 19.4), pt(434.6, 23.6)], 1.7, (.085, .080, .080), (.045, .044, .046)); h = fri('hjørnet, elskabet', (439.4, 8.4), r=.3); kl(h, 438.8, 440.0, 8.2, 8.6, 0, 1.1, (.13, .16, .14)); slut(h)

# ================= south side; x runs from the east end of each front towards Danmarksvej
# ---- Danmarksvej's corner house: off-white plaster, black tiles, gable with a hooded picture window, clipped hedge (was drawn grey with orange tiles)
HV7 = (.66, .655, .62); h, q, L, F = syd(N + 'hjørnehuset ved Danmarksvej', 229.6, 238.6, -11.7, 21.0, 2.8, HV7); f, r, b, l = F; sadel(h, q, 0, L, 0, 21.0, 2.8, 4.0, BT, 'd', HV7, .55, SO5); f.window(3.9, .95, 2.55, 3.5, 5, 3, W, .1, .06); f.box(1.9, 5.9, 2.65, 2.8, SO5, .55, 0); h.slope([f.p(1.8, 2.75, .6), f.p(6.0, 2.75, .6), f.p(6.0, 3.2, .03), f.p(1.8, 3.2, .03)], BT)
wn(r, (3.0, 7.0, 13.0, 17.0), ((1.0, 2.2),), 1.2); wn(l, (4.0, 9.0, 14.0), ((1.0, 2.2),), 1.2); bagside(b); slut(h)
GR7 = (.070, .115, .032); [pl('græsset, %d' % i, R, GR7, .05) for i, R in enumerate((rk(317.6, 346.6, -11.3, -6.7), rk(376.0, 391.0, -10.4, -6.3), rk(281.0, 283.2, -66, -9.4), rk(292.8, 298.8, -66, -9.8)))]; pl('Danmarksvejs fortov', [(222.2, -4.4), (227.2, -4.4), (227.4, -30.0), (225.6, -30.0)], FT, .05)
HK7 = (.050, .080, .026); hk(N + 'hjørnehuset, hækken', pt(227.6, -7.7), pt(241.0, -7.7), 1.1, 1.45, HK7, 1750); hk(N + 'hjørnehuset, hækken mod Danmarksvej', pt(227.4, -8.4), pt(227.4, -30.0), 1.1, 1.4, HK7, 1751)
h = fri('brandhanen', (241.7, -7.3), r=.15); RH = (.42, .025, .020); O4.ror(h, pt(241.7, -7.3), .11, 0, .75, RH, 8); O4.ror(h, pt(241.7, -7.3), .15, .5, .66, RH, 8); O4.ror(h, pt(241.7, -7.3), .07, .75, .9, RH, 8); kl(h, 240.2, 241.3, -8.0, -7.6, 0, .9, (.040, .055, .045)); slut(h)
# ---- no. 142: two storeys of red brick, gable to the road, lower cross wing, overgrown front garden behind a low stone edge
h, q, L, F = syd(N + '142', 247.2, 255.9, -11.2, 12.8, 6.3, RB); f, r, b, l = F; sadel(h, q, 0, L, 0, 12.8, 6.3, 2.9, (.095, .100, .100), 'd', RB, .25, (.30, .31, .31)); [(f.window(x, z0, z1, w, 2, 1, fr, .1, .06), f.box(x - w / 2 - .1, x + w / 2 + .1, z0 - .13, z0, (.32, .32, .30), .1, 0)) for x in (2.5, 6.3) for z0, z1, w, fr in ((4.75, 6.05, 2.1, W), (1.85, 3.2, 2.1, (.115, .12, .115)))]
f.rect(2.6, 4.2, .2, .6, (.03, .03, .03), .03); f.rect(4.25, 4.45, 7.4, 7.9, (.12, .10, .09), .04); wn(l, (3.0, 7.4, 10.6), ((1.85, 3.1), (4.75, 5.95)), 1.2); wn(r, (2.6, 5.2), ((1.85, 3.1), (4.75, 5.95)), 1.2); [roer(y, x, 6.2, (.40, .41, .42)) for y, x in ((l, L * 0 + 12.6), (r, .15))]; bagside(b, 1.8, 3.1); slut(h)
h, q, L, F = skaev('142, tværfløjen', (244.2, -18.0), (244.2, -23.9), 4.0, 5.9, RB); f, r, b, l = F; sadel(h, q, 0, L, 0, 4.0, 5.9, 1.7, (.095, .100, .100), 'd', RB, .2, (.30, .31, .31)); wn(f, (3.0,), ((1.7, 2.9), (4.3, 5.4)), 1.5, 2); l.rect(1.6, 2.5, 2.4, 5.4, W, .05); l.rect(1.68, 2.42, 2.48, 5.32, GLASS, .06); doer(l, 2.0, .1, 2.2, .95, (.05, .035, .03), .05); slut(h)
mu('142, stenkanten', [(243.0, -7.2), (258.0, -7.2)], .35, (.20, .19, .165), None, .3); [bk('142, forhaven %d' % i, a, c_, o, w, z, c, 1755 + i) for i, (a, c_, o, w, z, c) in enumerate(((247.4, 252.0, -8.8, 1.8, .8, (.12, .125, .04)), (252.4, 257.4, -8.6, 1.8, .95, (.15, .13, .045)), (249.0, 256.0, -10.2, 1.0, 1.0, (.09, .10, .035)), (243.8, 245.6, -9.4, 2.0, 2.6, (.17, .16, .045)), (258.0, 259.0, -9.0, 1.4, 1.8, (.055, .085, .03))))]
pl('142, græsset ved siden af', rk(258.6, 260.4, -24.0, -7.2), (.075, .12, .032), .03)
hk(N + '144, den klippede hæk', pt(261.0, -7.4), pt(261.0, -20.0), 1.1, 1.6, (.062, .095, .030), 1762); h, F = rab('144, den sorte garage', rk(262.0, 266.7, -17.0, -10.2), 2.35, (.028, .028, .030)); fladt(h, F, 2.45, SO5, FELT); f = F[2]; f.rect(.5, 3.0, .05, 1.95, HVB, .04); [f.rect(.5, 3.0, z, z + .02, (.45, .45, .44), .05) for z in (.5, .98, 1.46)]; [y.rect(0, y.L, .15 + i * .17, .162 + i * .17, (.055, .055, .058), .02) for y in (F[1], F[3]) for i in range(13)]; slut(h)
brede(N + '144, brædehegnet', [pt(266.9, -13.2), pt(271.0, -13.2)], 1.8, (.30, .19, .095), (.14, .09, .05))
# ---- nos. 144-158: two long low rows of red brick houses standing end-on to the road, doors towards the lane between them
def raek6(n, A, Z, D, nrs, gavl, trap):                                                    # front along the lane; gavl = index of the gable that faces Gedservej
    h, q, L, F = skaev(n, A, Z, D, 3.1, RO); f, r, b, l = F; sadel(h, q, 0, L, 0, D, 3.1, 3.55, RT5, 's', RO, .12, (.33, .30, .26)); sokkel(F, .55, (.40, .40, .385)); m = 8; w = L / m
    for i in range(m):
        s = 1 if i % 2 == 0 else -1; X = lambda x: i * w + (x if s > 0 else w - x)
        f.window(X(1.7), 1.45, 2.65, 1.5, 3, 1, W, .09, .06); f.window(X(3.6), 1.75, 2.6, .8, 1, 1, W, .09, .06); f.rect(X(6.2) - .5, X(6.2) + .5, .9, 2.95, HVB, .03); doer(f, X(6.2), .95, 2.9, .85, HVB, .05, True); trappe_(f, X(6.2), 1.2, .9, (.38, .375, .36), 5); [f.box(X(6.2) + d - .02, X(6.2) + d + .02, .2, 1.8, (.30, .31, .31), 1.3, 1.26) for d in (-.6, .6)]; f.window(X(3.6), .15, .5, .7, 1, 1, W, .06, .05)
        b.window(b.L - X(2.2), 1.4, 2.6, 1.8, 2, 1, W, .09, .06); b.window(b.L - X(5.2), 1.4, 2.6, 1.2, 2, 1, W, .09, .06)
        if i % 2 == 0: skorst(h, f, (i + 1) * w, D / 2, 6.2, 7.7, SK_, .85); f.box((i + 1) * w - .06, (i + 1) * w + .06, 0, 3.0, (.42, .43, .43), .1, 0)
    g = F[gavl]; [g.rect(g.L / 2 - .05, g.L / 2 + .07, z, z + .1, (.55, .54, .50), .03) for z in (5.2, 5.55, 5.9, 6.25)]; [lys(h, b, L * t, 3.1, 3.55, D / 2, .5, .5, .6) for t in (.1, .4, .7)]; slut(h)
raek6('144-150', (278.7, -68.2), (279.6, -8.8), 8.0, (), 1, 0); raek6('152-158', (298.9, -9.8), (296.9, -68.0), 8.0, (), 3, 0)
G66 = (.060, .080, .030); [bk('144, hjørnehaven %d' % i, a, c_, o, w, z, c, 1770 + i) for i, (a, c_, o, w, z, c) in enumerate(((272.0, 273.6, -7.9, 1.3, 1.5, G66), (273.8, 278.6, -7.9, 1.2, 1.25, (.10, .10, .035)), (278.8, 283.0, -7.9, 1.3, 1.4, (.13, .125, .04)), (274.4, 275.6, -8.2, 1.0, 2.7, (.10, .055, .035)), (281.4, 282.2, -9.2, 1.2, 2.3, (.055, .085, .028))))]
mu('144, stenkanten', [(271.8, -7.2), (284.0, -7.2)], .22, (.24, .23, .20), None, .25); hk(N + '144, hækken langs stikvejen', pt(283.6, -9.0), pt(283.0, -66.0), .8, 1.1, G66, 1776); hk(N + '152, hækken langs stikvejen', pt(292.4, -20.0), pt(291.8, -66.0), .8, 1.2, G66, 1777)
LAM = (.33, .235, .125); brede(N + '152, lamelhegnet', [pt(292.4, -19.0), pt(292.6, -7.4), pt(311.6, -7.4)], .95, LAM, (.15, .11, .07)); bk('152, frugttræet', 297.2, 298.2, -8.7, 1.4, 1.7, (.09, .11, .035), 1778); bk('152, buskene ved hegnet', 301.4, 309.4, -8.5, 1.3, 1.5, (.115, .085, .035), 1779); bk('152, busken ved hjørnet', 293.6, 295.2, -9.2, 1.5, 2.0, (.075, .11, .035), 1780)
h, F = rab('152, træskuret', rk(310.0, 313.2, -14.8, -10.4), 2.25, (.20, .155, .115)); fladt(h, F, 2.3, (.33, .31, .28), FELT); [y.rect(i * .18, i * .18 + .015, .05, 2.2, (.11, .085, .065), .02) for y in F for i in range(1, int(y.L / .18))]; [F[2].box(x - .14, x + .14, 1.15, 1.4, SO5, .16, 0) for x in (1.0, 2.1)]; slut(h); hk(N + '152, den klippede busk', pt(314.6, -8.8), pt(316.2, -8.8), 1.6, 2.0, (.035, .058, .022), 1781); bk('152, busken ved skuret', 313.6, 314.4, -9.6, 1.4, 2.1, (.10, .125, .035), 1782)
hk(N + 'hækken mellem Netto og nr. 152', pt(316.4, -12.0), pt(316.0, -40.0), .9, 1.5, HK7, 1783)
# ---- Netto: low red brick hall under a big brown hipped tile roof, square glass tower at the entrance
NB = B(.36, .125, .068); TN6 = (.120, .062, .043); GUL6 = '#f7c400'; FAS = (.50, .50, .485)
Rn = [(318.2, -32.6), (359.5, -32.6), (359.5, -11.3), (318.2, -11.3)]; h, F = rab('Netto', Rn, 3.0, NB); f = F[2]                      # f looks at Gedservej, x runs from the tower to the west
ud = [(317.6, -33.2), (360.1, -33.2), (360.1, -10.7), (317.6, -10.7)]; ind = [(327.4, -24.4), (352.2, -24.4), (352.2, -19.0), (327.4, -19.0)]
for i in range(4): j = (i + 1) % 4; h.slope([(*pt(*ud[i]), 3.0), (*pt(*ud[j]), 3.0), (*pt(*ind[j]), 7.0), (*pt(*ind[i]), 7.0)], TN6)
h.lid([pt(*p) for p in ind], 6.99, FELT, True); h.lid([pt(*p) for p in ud], 2.92, FAS); [y.box(-.05, y.L + .05, 2.82, 3.04, FAS, .1, 0) for y in [h.face(pt(*a), pt(*b_)) for a, b_ in zip(ud, ud[1:] + ud[:1])]]; x_ = lambda t: 359.5 - t
def netto(y, x, z, w): hh = w * .26; y.box(x - w / 2, x + w / 2, z - hh / 2, z + hh / 2, (.030, .030, .032), .12, 0); y.label(x - w * .13, z, w * .62, hh * .62, .135, 'Netto', GUL6, '#161617'); y.poly([(x + w * .335 + hh * .36 * math.cos(i * math.pi / 8), z + hh * .36 * math.sin(i * math.pi / 8)) for i in range(16)], (.80, .50, .012), .135); y.poly([(x + w * .335 + hh * a, z + hh * c) for a, c in ((-.14, -.24), (.16, -.24), (.17, -.02), (.02, .2), (-.12, .05), (-.05, -.03))], (.030, .030, .032), .145)
netto(f, x_(354.0), 2.25, 2.7); netto(f, x_(328.8), 2.25, 2.5); f.rect(.3, 2.3, .25, 2.5, (.10, .105, .11), .04); [f.rect(a, a + .9, .32, 2.43, GLASS, .05) for a in (.36, 1.32)]; roer(f, x_(339.2), 2.9, (.48, .47, .46)); roer(f, x_(320.0), 2.9, (.48, .47, .46)); roer(f, .15, 2.9, (.48, .47, .46))
[f.box(x_(345.5), x_(341.6), z, z + .06, SO5, .06, 0) for z in (.95, 2.1)]; doer(f, x_(325.0), .15, 2.2, .95, (.36, .37, .37), .05); f.box(x_(323.4) - .2, x_(323.4) + .2, 1.2, 1.7, (.28, .29, .30), .15, 0)
for t, c, tx in ((336.6, (.16, .035, .12), ('SPAR', '99,-')), (334.5, (.035, .10, .05), ('UGENS', 'TILBUD'))): f.box(x_(t) - .62, x_(t) + .62, .65, 2.6, (.20, .205, .21), .08, 0); f.rect(x_(t) - .55, x_(t) + .55, .72, 2.53, c, .09); f.label(x_(t), 2.0, .85, .3, .1, tx[0], '#ffffff', '#5a1c3c' if c[0] > .1 else '#1f5a36'); f.label(x_(t), 1.2, .8, .4, .1, tx[1], '#ffe000', '#5a1c3c' if c[0] > .1 else '#1f5a36')
bagside(F[0], 1.0, 2.2); [kl(h, t, t + .5, -16.0, -15.5, 5.2, 5.9, (.12, .12, .125)) for t in (329.0, 356.0)]; kl(h, 340.0, 348.0, -23.6, -20.0, 7.0, 7.9, (.34, .35, .36)); slut(h)
h, F = rab('Netto, varegården', [(318.2, -41.7), (328.9, -41.6), (340.5, -39.8), (340.5, -32.8), (318.2, -32.8)], 3.2, NB); fladt(h, F, 3.2, FAS, FELT); slut(h)
h = ny(N + 'Netto, glastårnet'); T0, T1, O0, O1 = 359.9, 365.3, -19.0, -13.6; R6 = [pt(*p) for p in rk(T0, T1, O0, O1)]; ZG = 7.4
for i in range(4):
    y = h.face(R6[i], R6[(i + 1) % 4]); L = y.L; y.rect(0, L, 0, ZG, STAAL)
    for z0, z1 in ((3.55, 4.75), (4.85, 6.05), (6.15, ZG - .15)): [y.rect(a * L + .1, c_ * L - .06, z0, z1, (.36, .45, .49) if (i + k) % 2 else (.42, .51, .54), .02) for k, (a, c_) in enumerate(((.02, .24), (.24, .76), (.76, .99)))]
    y.rect(.1, L - .1, 2.75, 3.45, (.20, .215, .22), .02); [y.rect(a * L + .08, c_ * L - .05, .15, 2.65, GLASS, .02) for a, c_ in ((.02, .24), (.24, .5), (.5, .76), (.76, .99))]
    [y.box(x - .1, x + .1, 0, ZG, STAAL, .1, 0) for x in (.1, L - .1)]; [y.box(.1, L - .1, z, z + .1, STAAL, .06, 0) for z in (2.65, 3.45, 4.75, 6.05, ZG - .15)]; y.box(0, L, 1.05, 1.12, STAAL, .05, 0)
    if i == 1: y.label(L * .4, 3.08, 2.0, .62, .12, 'Netto', GUL6, '#2a2d30'); y.poly([(L * .4 + 1.62 + .4 * math.cos(j * math.pi / 8), 3.08 + .4 * math.sin(j * math.pi / 8)) for j in range(16)], (.80, .50, .012), .12)
    [y.poly([(x + .28 * math.cos(j * math.pi / 8), .75 + .28 * math.sin(j * math.pi / 8)) for j in range(16)], (.70, .46, .015), .06) for x in (L * .37, L * .63)]
UD = [pt(*p) for p in rk(T0 - .9, T1 + .9, O0 - .9, O1 + .9)]; h.lid(UD, ZG, (.07, .075, .08)); [h.face(UD[i], UD[(i + 1) % 4]).rect(0, 7.2, ZG, ZG + .14, STAAL) for i in range(4)]; top = pt((T0 + T1) / 2, (O0 + O1) / 2)
[h.slope([(*UD[i], ZG + .14), (*UD[(i + 1) % 4], ZG + .14), (top[0] + .02 * (i in (0, 1)), top[1] + .02 * (i in (1, 2)), ZG + 1.0), (top[0] - .02, top[1] - .01 * i, ZG + 1.0)], (.15, .165, .17)) for i in range(4)]; h.parts = [Polygon(R6)]; slut(h)
h = fri('Netto, tøjcontaineren', (347.0, -10.1), r=.6); DB6 = (.018, .035, .10); kl(h, 346.3, 347.7, -10.7, -9.5, 0, 1.65, DB6); kl(h, 346.4, 347.6, -10.6, -9.6, 1.65, 1.8, DB6); y = h.face(pt(347.7, -9.49), pt(346.3, -9.49)); y.rect(.35, 1.05, .95, 1.5, HVB, .01); y.rect(.62, .78, 1.03, 1.42, (.60, .02, .02), .02); y.rect(.5, .9, 1.15, 1.3, (.60, .02, .02), .021); slut(h)
h = fri('Netto, skiltestanderen', (356.6, -9.2), r=.35); GP = (.72, .50, .05); kl(h, 356.0, 357.2, -9.25, -9.1, .3, 2.1, GP); kl(h, 355.8, 357.4, -9.5, -8.9, 0, .2, (.30, .31, .32)); [(y.label(.6, 1.65, .8, .35, .02, '12,-', '#1a1a1a', '#e9b820'), y.label(.6, 1.0, .8, .35, .02, '35,-', '#c01818', '#e9b820')) for y in (h.face(pt(357.2, -9.1), pt(356.0, -9.1)), h.face(pt(356.0, -9.25), pt(357.2, -9.25)))]; slut(h)
h = fri('Netto, pullerterne', (348.0, -6.9), (351.4, -6.9)); [(O4.ror(h, pt(t, -6.9), .1, 0, .95, (.13, .135, .14), 8), O4.ror(h, pt(t, -6.9), .105, .55, .7, (.60, .32, .02), 8), O4.ror(h, pt(t, -6.9), .105, .78, .88, (.50, .03, .02), 8)) for t in (348.0, 351.4)]; slut(h)
h = ny(N + 'Netto, cyklerne'); CY = []                                                       # bicycles in the stands under the sign
for i, (t, c) in enumerate(((349.4, (.55, .55, .54)), (350.6, (.05, .05, .055)), (351.7, (.10, .13, .30)), (352.6, (.06, .06, .06)), (353.8, (.30, .05, .04)), (355.0, (.05, .05, .055)))):
    o = -10.35; A_ = pt(t, o - .55); B_ = pt(t + .1, o + .55); y = h.face(A_, B_); CY.append((t, o))
    for s in (1, -1):
        for x in (0, y.L): [h.quad([y.p(x + .33 * math.cos(j * math.pi / 5), .34 + .33 * math.sin(j * math.pi / 5), s * .02), y.p(x + .33 * math.cos((j + 1) * math.pi / 5), .34 + .33 * math.sin((j + 1) * math.pi / 5), s * .02), y.p(x + .29 * math.cos((j + 1) * math.pi / 5), .34 + .29 * math.sin((j + 1) * math.pi / 5), s * .02), y.p(x + .29 * math.cos(j * math.pi / 5), .34 + .29 * math.sin(j * math.pi / 5), s * .02)][::s], SO5) for j in range(10)]
        for (x0, z0), (x1, z1) in (((0, .34), (.38, .8)), ((.38, .8), (.9, .85)), ((.45, .32), (.9, .85)), ((.45, .32), (.34, .9)), ((0, .34), (.45, .32)), ((.9, .95), (y.L, .34))): h.quad([y.p(x0, z0 - .025, s * .02), y.p(x1, z1 - .025, s * .02), y.p(x1, z1 + .025, s * .02), y.p(x0, z0 + .025, s * .02)][::s], c)
    kl(h, t + .02 - .06, t + .02 + .06, o - .3, o - .05, .9, .96, SO5); kl(h, t - .26, t + .32, o + .35, o + .4, .98, 1.02, SO5); kl(h, t - .4, t - .36, o - .6, o + .2, 0, .5, (.45, .46, .47))
h.parts = [Point(pt(*p)).buffer(.3) for p in CY]; slut(h)
h = ny(N + 'Netto, pylonen'); kl(h, 376.5, 376.85, -8.2, -7.1, 0, 5.0, (.022, .022, .024)); [kl(h, t, t + .03, -8.22, -7.08, .3, 5.02, (.70, .45, .02)) for t in (376.49, 376.83)]
for y in (h.face(pt(376.47, -7.1), pt(376.47, -8.2)), h.face(pt(376.88, -8.2), pt(376.88, -7.1))):
    y.rect(.06, 1.04, .1, 4.95, (.022, .022, .024), .008); y.poly([(.55 + .42 * math.cos(i * math.pi / 8), 4.35 + .42 * math.sin(i * math.pi / 8)) for i in range(16)], (.80, .50, .012), .02); y.poly([(.55 + a, 4.35 + c) for a, c in ((-.18, -.28), (.2, -.28), (.2, 0), (.03, .24), (-.14, .06), (-.06, -.04))], (.022, .022, .024), .03); y.label(.55, 3.5, .95, .32, .02, 'Netto', GUL6, '#161617'); y.label(.55, 2.6, .85, .3, .02, '7-22', GUL6, '#161617'); y.label(.55, 2.25, .8, .16, .02, 'ALLE DAGE', GUL6, '#161617'); y.label(.55, 1.45, .7, .28, .02, '← P', '#ffffff', '#161617')
h.parts = [Polygon([pt(*p) for p in rk(376.5, 376.85, -8.2, -7.1)])]; slut(h)
h = ny(N + 'Netto, lygterne'); LP = [(365.0, -10.4), (389.8, -10.6), (388.0, -26.0), (374.6, -26.0), (388.0, -39.0)]
for p in LP: O4.ror(h, pt(*p), .055, 0, 3.0, (.20, .22, .24), 6); O4.ror(h, pt(*p), .14, 3.0, 3.45, (.50, .52, .53), 8); O4.ror(h, pt(*p), .36, 3.45, 3.53, (.16, .19, .21), 10)
h.parts = [Point(pt(*p)).buffer(.1) for p in LP]; slut(h); h = fri('Netto, elskabet', (383.6, -7.5), r=.3); kl(h, 383.2, 384.0, -7.8, -7.3, 0, 1.1, (.075, .085, .095)); slut(h)
O4.rail(N + 'Netto, træhegnet', [pt(341.0, -42.4), pt(392.6, -42.4)], 1.15, (.22, .17, .115), 4, 2.4, .05); bk('Netto, krattet bag hegnet', 344.0, 392.0, -45.0, 3.2, 3.8, (.075, .085, .030), 1790)
h = ny(N + 'Netto, tagstenene'); [kl(h, 391.7 + (o_ + 11) * -.075, 392.5 + (o_ + 11) * -.075, o_ - 1.95, o_, 0, .5 + .06 * (i % 2), (.115, .085, .070)) for i, o_ in enumerate([-11.0 - i * 2.0 for i in range(14)])]; h.parts = [LineString([pt(392.1, -11.0), pt(394.2, -39.0)]).buffer(.35)]; slut(h)
h = fri('Netto, blomsterstativet', (367.6, -20.6), (367.6, -23.6)); [(kl(h, 367.0, 368.2, o - .6, o + .6, z, z + .06, (.35, .36, .37)), [kl(h, 367.05 + j * .28, 367.25 + j * .28, o - .5 + k * .36, o - .25 + k * .36, z + .06, z + .32, [(.45, .06, .10), (.10, .16, .04), (.55, .30, .04), (.35, .08, .30)][(j + k + int(z * 3)) % 4]) for j in range(4) for k in range(3)]) for o in (-20.6, -23.6) for z in (.3, .85, 1.4)]; [O4.ror(h, pt(t, o + e_), .025, 0, 1.75, (.35, .36, .37), 5) for t in (367.05, 368.15) for o in (-20.6, -23.6) for e_ in (-.55, .55)]; slut(h)
# ---- no. 160, DK Biler: white workshop with a dark flat fascia, roller doors to the east, office with a red-framed window, hall behind
DKH, DKF = (.50, .51, .52), (.105, .110, .115); PB = (.030, .055, .115)
h, F = rab('160, DK Biler', [(401.4, -28.8), (417.6, -28.8), (417.6, -13.2), (401.0, -13.6)], 3.9, DKH); fladt(h, F, 4.0, DKF, FELT); b, r, f, l = F
[y.box(-.35, y.L + .35, 3.65, 4.12, DKF, .4, 0) for y in F]; h.lid([pt(*p) for p in rk(400.7, 418.0, -29.1, -12.8)], 3.64, (.30, .31, .31))
for a, c_ in ((1.6, 4.7), (5.9, 8.8), (10.6, 13.9)): f.rect(a, c_, 1.55, 2.75, (.40, .41, .42), .04); f.rect(a + .05, c_ - .05, 1.6, 2.7, PB, .05); m = (a + c_) / 2; f.label(a + (c_ - a) * .3, 2.35, (c_ - a) * .5, .3, .06, 'GRATIS LÅNEBIL', '#ffffff', '#33477a'); f.label(a + (c_ - a) * .3, 1.85, (c_ - a) * .45, .22, .06, 'DK BILER', '#ffffff', '#33477a'); f.poly([(m + .2, 1.8), (c_ - .2, 1.8), (c_ - .2, 2.1), (c_ - .5, 2.2), (c_ - .7, 2.45), (m + .7, 2.45), (m + .5, 2.15), (m + .2, 2.05)], (.42, .43, .45), .06)
roer(f, .35, 3.7, (.42, .43, .44)); l.box(.4, 3.4, 0, 1.2, DKH, .8, 0); l.rect(1.0, 2.2, 1.6, 3.1, PB, .04)
def rulle6(y, a, c_, z):                                                                  # white panel door with rows of panes
    y.rect(a, c_, .05, z, (.58, .585, .59), .05); n = max(3, int((c_ - a) / .75)); w = (c_ - a) / n
    for k in (1, 2, 3): [y.rect(a + i * w + .06, a + (i + 1) * w - .06, k * z / 5 + .08, (k + 1) * z / 5 - .04, (.30, .33, .34) if k < 3 else (.40, .43, .44), .06) for i in range(n)]
    [y.rect(a, c_, k * z / 5, k * z / 5 + .03, (.40, .41, .42), .065) for k in range(1, 5)]
r.rect(r.L - 9.0, r.L, 0, 3.6, (.60, .605, .61), .02); rulle6(r, r.L - 4.3, r.L - 1.0, 3.2); rulle6(r, r.L - 8.6, r.L - 5.4, 3.2); [r.box(x - .12, x + .12, 2.0, 2.9, SO5, .7, .12) for x in (r.L - 4.85,)]
h.block([f.p(6.4, 0, -4.0)[:2], f.p(6.9, 0, -4.0)[:2], f.p(6.9, 0, -4.5)[:2], f.p(6.4, 0, -4.5)[:2]], 4, 5.4, (.36, .37, .38)); slut(h)
h, F = rab('160, kontoret', [(417.6, -30.0), (420.1, -30.0), (420.0, -24.6), (418.1, -22.6), (417.6, -22.6)], 2.6, DKH); [y.box(-.4, y.L + .4, 2.35, 3.05, DKF, .45, 0) for y in F[:4]]; h.lid([pt(*p) for p in ((417.2, -30.2), (420.6, -30.2), (420.5, -24.3), (418.2, -22.0), (417.2, -22.0))], 3.05, FELT, True); h.lid([pt(*p) for p in ((417.2, -30.2), (420.6, -30.2), (420.5, -24.3), (418.2, -22.0), (417.2, -22.0))], 2.34, (.30, .31, .31))
RF = (.24, .055, .035)
for y, a, c_, n in ((F[1], .8, 4.4, 3), (F[2], .4, 2.3, 1)): y.rect(a, c_, .95, 2.3, RF, .03); w = (c_ - a) / n; [y.rect(a + i * w + .08, a + (i + 1) * w - .08, 1.03, 2.22, GLASS, .04) for i in range(n)]
F[1].label(3.6, 2.7, 1.8, .42, .47, 'DK BILER', '#ffffff', '#3b3c3e'); slut(h)
h, F = rab('160, hallen', rk(401.8, 417.7, -40.4, -28.8), 4.2, DKH); fladt(h, F, 4.3, DKF, FELT); [y.box(-.3, y.L + .3, 3.9, 4.42, DKF, .35, 0) for y in F]; r = F[1]; [rulle6(r, a, a + 3.0, 3.1) for a in (1.4, 6.0)]; [kl(h, t, t + 2.2, o, o + 1.0, 4.35, 4.6, (.55, .57, .58)) for t in (404.0, 409.0, 414.0) for o in (-32.4, -36.8)]; slut(h)
h, F = rab('160, containerne', rk(396.6, 400.6, -26.0, -23.4), 2.3, (.20, .055, .045)); fladt(h, F, 2.35, (.18, .05, .04), (.30, .12, .09)); slut(h); plankevaerk(N + '160, plankeværket', [pt(395.4, -27.6), pt(401.0, -27.6)], 1.8, (.18, .165, .145), .14); h = fri('160, containeren', (395.6, -22.0), r=.6); kl(h, 394.9, 396.2, -22.6, -21.4, .1, 1.2, (.03, .13, .055)); slut(h)
h = ny(N + '160, pylonen'); SV6 = (.018, .021, .030); kl(h, 428.4, 429.6, -8.6, -8.35, 0, 4.3, SV6)
for y in (h.face(pt(429.6, -8.35), pt(428.4, -8.35)), h.face(pt(428.4, -8.6), pt(429.6, -8.6))):
    CA = [(.12, 3.62), (.25, 3.78), (.45, 3.85), (.62, 3.99), (.85, 3.98), (1.0, 3.85), (1.06, 3.64)]
    [h.quad([y.p(a[0], a[1] - .012, .015), y.p(b_[0], b_[1] - .012, .015), y.p(b_[0], b_[1] + .018, .015), y.p(a[0], a[1] + .018, .015)], (.60, .61, .62)) for a, b_ in zip(CA, CA[1:])]
    y.label(.6, 3.45, .75, .15, .015, 'DK BILER', '#e0342c', '#171a20'); y.label(.6, 3.3, .55, .1, .015, '54 85 41 04', '#e0342c', '#171a20')
    for i, tx in enumerate(('Aircondition', 'Diagnose', 'Hjuludmåling', 'Service', 'Udstødning', 'Kobling', 'Støddæmper', 'Klargøring til syn')): y.label(.6, 2.95 - i * .2, min(.95, .075 * len(tx)), .14, .015, tx, '#e8e8e8', '#171a20')
    y.rect(0, 1.2, 1.28, 1.3, (.10, .11, .12), .012); [y.label(.6, z, w, .12, .015, tx, '#e8e8e8', '#171a20') for tx, z, w in (('Mandag-Torsdag', 1.12, .9), ('7.30-16.30', .97, .6), ('Fredag', .8, .4), ('7.30-14.00', .65, .6))]
h.parts = [Polygon([pt(*p) for p in rk(428.4, 429.6, -8.6, -8.35)])]; slut(h); mu('160, kantstenene', [(419.0, -7.6), (429.6, -9.2), (438.0, -27.0)], .1, (.33, .325, .31), None, .15)

# ---- strips between pavement and gardens, drives and paths
[pl('fortovet nord 217-233, %d' % i, rk(a, c_, 4.3, d), FT, .045) for i, (a, c_, d) in enumerate(((222.6, 243.0, 6.9), (243.0, 273.4, 7.7), (273.4, 312.0, 7.6), (312.0, 347.4, 7.1), (347.4, 366.6, 7.6), (366.6, 384.0, 7.3), (384.0, 420.0, 7.7), (426.6, 470.0, 7.0)))]
[pl('fortovet syd 142-160, %d' % i, rk(a, c_, -d, -4.3), FT, .045) for i, (a, c_, d) in enumerate(((227.0, 258.4, 6.9), (258.4, 284.2, 6.9), (292.2, 318.0, 6.9), (318.0, 367.4, 6.6), (367.4, 400.0, 6.3), (400.0, 430.0, 6.8)))]
pl('fortovet over garagevejen', rk(255.6, 263.8, 3.6, 7.7), FT, .07); pl('garagegården', rk(254.4, 264.8, 7.7, 26.0), GRUS, .065); pl('garagegården bagest', rk(257.4, 263.8, 26.0, 48.0), GRUS, .065); pl('219, jorden langs garagen', rk(243.0, 254.6, 7.7, 9.9), (.135, .125, .085), .04); pl('221, jorden', rk(264.8, 272.6, 7.7, 11.3), (.18, .15, .085), .04); pl('217, stenene', rk(224.8, 235.2, 7.5, 9.4), (.36, .345, .32), .04)
pl('223, asfaltkanten', rk(291.4, 312.6, 7.6, 10.2), (.125, .125, .12), .05); pl('223, pladsen', [(303.0, 10.2), (312.6, 10.2), (313.8, 26.0), (306.0, 26.0)], (.155, .15, .13), .045); pl('223, jorden ved granen', rk(283.0, 293.0, 8.0, 12.6), (.15, .085, .055), .035)
pl('225, indkørslen', rk(323.6, 328.0, 7.1, 17.0), (.12, .118, .11), .05); pl('227, indkørslen', rk(341.6, 347.2, 7.1, 20.8), (.165, .16, .145), .05); pl('229, gruset', rk(353.2, 365.0, 7.6, 8.7), (.105, .11, .115), .05); pl('229, indkørslen', rk(364.4, 367.4, 7.3, 17.0), (.105, .11, .115), .05); pl('231, indkørslen', rk(377.9, 382.3, 7.3, 14.0), (.30, .29, .275), .05); pl('231, fliserne', rk(377.7, 379.1, 7.3, 14.0), FT, .06); pl('231, under carporten', rk(377.6, 381.8, 14.0, 25.0), (.24, .235, .22), .05)
pl('hjørnet ved Grønlandsvej', [(426.4, 6.8), (434.6, 6.8), (434.8, 9.4), (427.0, 13.4)], (.165, .165, .165), .065); pl('hjørnet, bedet', [(427.4, 7.6), (432.8, 7.6), (433.2, 9.4), (428.0, 11.8)], (.24, .20, .15), .08)
pl('144, indkørslen', rk(266.9, 271.2, -13.2, -6.8), (.215, .20, .175), .055); pl('144, indkørslen foran garagen', rk(261.9, 267.0, -10.2, -6.8), (.215, .20, .175), .055)
FL6 = (.245, .232, .212); pl('Netto, forpladsen', rk(346.8, 367.4, -11.3, -6.3), FL6, .055); pl('Netto, indgangen', rk(359.5, 370.0, -21.0, -11.2), FL6, .055); pl('Netto, parkeringspladsen', [(367.4, -10.3), (391.4, -10.3), (393.6, -41.6), (359.6, -41.6), (359.6, -21.0), (367.4, -21.0)], (.215, .205, .190), .065); pl('Netto, indkørslen', rk(366.8, 375.6, -10.6, -6.2), (.215, .205, .190), .07); pl('fortovet over Nettos indkørsel', rk(366.0, 375.8, -6.4, -3.7), FT, .072); pl('Netto, bag butikken', rk(340.6, 360.0, -41.6, -32.7), (.215, .205, .190), .06)
pl('160, pladsen', [(392.6, -6.8), (420.0, -6.8), (429.0, -9.8), (437.6, -27.4), (440.0, -44.0), (417.7, -44.0), (417.7, -13.2), (401.0, -13.6), (395.4, -27.6), (394.0, -27.6)], ASF, .065); pl('160, gruset under bilerne', [(421.4, -8.4), (429.0, -9.4), (437.2, -26.6), (433.0, -28.0), (426.6, -22.0), (422.4, -13.6)], (.24, .245, .25), .08); pl('hjørnet ved Vendsysselvej', [(420.0, -4.2), (437.6, -4.2), (442.6, -27.0), (443.8, -44.0), (439.6, -44.0), (437.4, -27.0), (429.4, -9.2), (419.6, -6.8)], (.13, .13, .133), .07)

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
_C = LineString(_W)
def _fri(h):                                                                            # low hedges and fences by the pavement: the solid line stands .7 m behind the visible edge
    from shapely.affinity import translate
    O_ = [_C.distance(Point(x, y)) for g in h.parts for x, y in g.exterior.coords]; lo, hi = min(O_), max(O_)
    if lo < 8.6 and hi - lo < 2.6:
        g = unary_union(h.parts).centroid; p = _C.interpolate(_C.project(g)); d = p.distance(g); k = (.7 * (g.x - p.x) / d, .7 * (g.y - p.y) / d); h.parts = [translate(g, *k) for g in h.parts]; slut(h)
[_fri(h) for h in HOUSES if h.parts]
OSM = tuple(int(i) for i in '614428179 614427811 614427119 1051556223 1051556224 614431787 614429003 614431792 614428084 614430007 614431001 614427921 614431250 614431289 614428152 614428066 319753908 319753905 614429311 319753894 614427941'.split())
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
_P = lambda *R: Polygon([pt(*p) for p in R])
PAVED = [(_P(*rk(254.4, 264, 7, 48)), (120, 118, 112)), (_P(*rk(291.4, 312.6, 7, 10.2)), (104, 104, 102)), (_P((303, 10), (312.6, 10), (313.8, 26), (306, 26)), (112, 110, 104)), (_P(*rk(323.6, 328, 7, 17)), (100, 100, 96)), (_P(*rk(341.6, 347.2, 7, 20.8)), (116, 114, 108)), (_P(*rk(364.4, 367.4, 7, 17)), (92, 94, 96)), (_P(*rk(377.6, 382.3, 7, 25)), (150, 147, 142)), (_P(*rk(261.9, 271.2, -13.2, -6.4)), (132, 128, 120)), (_P(*rk(346.8, 367.4, -11.3, -6)), (138, 134, 128)), (_P((359.5, -11.2), (367, -6), (375.6, -6), (377, -10.3), (391.4, -10.3), (393.6, -41.6), (340.6, -41.6), (340.6, -32.7), (359.5, -32.7)), (132, 128, 122)), (_P((392.6, -6.2), (420, -6.2), (431.8, -4.6), (440.6, -24), (442, -44), (394, -44)), (84, 84, 87)), (_P((426.4, 6.4), (434.6, 6.4), (434.8, 9.4), (427, 13.4)), (112, 112, 112))]
LAWNS = [_P(*rk(236, 243, 8, 11)), _P(*rk(272.8, 291, 8, 30)), _P(*rk(291, 303, 10.4, 30)), _P(*rk(347.8, 354, 10, 40)), _P(*rk(324, 340, 19, 40)), _P(*rk(436, 470, 10.4, 13.6)), _P(*rk(231, 241, -11.4, -8)), _P(*rk(243, 258, -11, -7.4)), _P(*rk(267, 271.4, -40, -14)), _P(*rk(280, 283, -66, -9)), _P(*rk(293, 311, -9.6, -7.6)), _P(*rk(307.4, 315.6, -66, -15)), _P(*rk(317.4, 346.6, -11.2, -6.8)), _P(*rk(375.8, 391.2, -10.2, -6.4))]
NYTRAE = [(*pt(*p), s) for p, s in (((284.0, 34.0), .9), ((296.0, 34.4), 1.0), ((306.0, 33.0), .8), ((330.0, 27.0), .7), ((352.0, 30.0), .9), ((366.0, 30.0), .8), ((388.6, 12.6), .7), ((398.0, 20.0), .9), ((404.0, 27.0), .85), ((390.0, 25.0), .8), ((416.4, 12.6), .6), ((300.6, -9.0), .6), ((350.0, -46.0), .9), ((362.0, -47.0), 1.0), ((372.0, -46.0), .8), ((384.0, -47.0), .95), ((270.0, -30.0), .6), ((310.6, -34.0), .7), ((460.0, 22.0), 1.1))]
CARS = [(*pt(t, o), math.atan2((pt(t, o + 1)[1] - pt(t, o)[1]) * j + (pt(t + 1, o)[1] - pt(t, o)[1]) * k, (pt(t, o + 1)[0] - pt(t, o)[0]) * j + (pt(t + 1, o)[0] - pt(t, o)[0]) * k), 7211 + i * 977) for i, (t, o, k, j) in enumerate(((379.8, 18.6, 0, 1), (381.6, -13.2, .1, 1), (384.4, -13.2, .1, 1), (377.0, -24.6, .1, 1), (382.6, -24.8, .1, -1), (388.0, -23.6, .1, 1), (379.4, -38.0, 0, 1), (385.4, -38.2, 0, 1), (372.6, -38.0, 0, -1), (404.2, -10.4, 1, .2), (408.6, -10.6, .4, 1), (412.2, -10.4, .4, 1), (424.6, -11.6, 1, .5), (427.0, -14.8, 1, .4), (429.0, -18.2, 1, .4), (431.4, -21.8, 1, .4), (424.0, -36.0, 0, 1), (427.2, -36.4, 0, 1), (281.6, -30.0, 0, 1)))]
EGNE = unary_union([_P(*rk(366, 393, -42, -6)), _P(*rk(393, 441, -44, -6)), _P(*rk(346, 368, -12, -5)), _P(*rk(377, 383, 7, 26)), _P(*rk(254, 264, 7, 48))])
