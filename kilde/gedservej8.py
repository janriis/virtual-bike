# Gedservej from Lindevænget to Prinsholmvej: the hedges and garden sides of Godthåbsvej 60-72, the grey hall no. 235 with its yard, the green transformer hut and the wood round the dog park on the north side;
# the overgrown fence round Østerbroskolen with its entrance, pines and two nearest buildings, and the wood down to Prinsholmvej on the south side; zebra crossings, islands, parking lane, signs, lamps and bus stops.
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Guessed: all house fronts towards Godthåbsvej, everything behind the hedges, the school's walls and windows, every single tree in the woods. No. 235's yard was a building site in 2025 and is simplified.
import math, random
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union
from gedservej7 import *
import gedservej6 as G6
import gedservej7 as G7
G6._W[-1:] = [(1705, -1472.3), (1725.8, -1485.6), (1754.8, -1507.9), (1780.2, -1533.1), (1814.3, -1578.3), (1842.2, -1615.1), (1920, -1719.2)]          # the same frame carried on round the bend (gedservej7.py is already built, so it is not moved)
for _a, _b in zip(G6._W[len(G6._L) - 1:], G6._W[len(G6._L):]): G6._L.append(G6._L[-1] + math.dist(_a, _b))
K0 = len(O4.HOUSES); k0 = len(S3)
STÅL = (.42, .43, .44); VEJ = (.088, .088, .090); HVS = (.60, .60, .59); GRK = (.075, .118, .034); KST = (.205, .198, .182)

# ================= north side: hedges in front of the gardens of Godthåbsvej 60-72
RØD = (.082, .064, .030); hk(N + 'Godthåbsvej 60, hækken om hjørnet', pt(734.8, 37.0), pt(734.8, 13.0), 1.0, 1.35, RØD, 2001); hk(N + 'Godthåbsvej 60, hækken på skrå', pt(735.0, 12.6), pt(740.4, 9.4), 1.0, 1.35, RØD, 2003); hk(N + 'Godthåbsvej 60, den røde hæk', pt(740.8, 9.3), pt(771.6, 9.0), 1.0, 1.3, RØD, 2004)
hk(N + 'Godthåbsvej 60, den klippede hæk bagved', pt(743.6, 11.0), pt(766.6, 10.8), 1.1, 1.75, (.078, .105, .030), 2010)
hk(N + 'Godthåbsvej 64, hækken', pt(772.0, 8.8), pt(799.6, 8.8), 1.3, 2.3, (.036, .058, .024), 2014); hk(N + 'Godthåbsvej 66, hækken', pt(800.0, 8.9), pt(818.6, 9.0), 1.4, 2.55, (.048, .070, .026), 2018); hk(N + 'Godthåbsvej 68, den lyse hæk', pt(819.2, 9.1), pt(841.4, 9.6), 1.4, 2.7, (.058, .098, .028), 2021)
hk(N + 'Godthåbsvej 70, bøgehækken', pt(841.8, 9.7), pt(869.6, 9.8), 1.5, 3.0, (.040, .066, .024), 2025); mu('stenkanten ved Godthåbsvej 66-70', [(800.0, 8.05), (819.0, 8.15), (841.6, 8.7), (870.0, 8.8)], .28, KST, None, .22)
mu('Godthåbsvej 72, stenkanten', [(870.0, 9.0), (884.0, 8.5), (898.4, 7.6), (901.6, 10.0), (902.0, 20.0), (900.4, 27.0), (896.0, 30.6)], .42, KST, None, .3)
[bk(N + 'Godthåbsvej 72, de høje cypresser %d' % i, 870.0 + 4.0 * i, 874.6 + 4.0 * i, 10.6, 2.8, z, c, 2030 + i) for i, (z, c) in enumerate(((5.6, (.085, .115, .030)), (5.0, (.078, .108, .030)), (4.0, (.060, .080, .040)), (5.2, (.070, .098, .030)), (5.8, (.042, .062, .028))))]
[bk(N + 'Godthåbsvej 72, den lave enebær %d' % i, a, c_, o, 1.5, .8, (.085, .110, .034), 2036 + i) for i, (a, c_, o) in enumerate(((889.6, 893.6, 9.0), (893.4, 897.6, 8.9)))]
[bk(N + 'Godthåbsvej 72, buskene mod Godthåbsvej %d' % i, 897.0, 900.4, 11.4 + 3.4 * i, 3.2, 3.6 + .5 * (i % 3), ((.092, .100, .032), (.098, .092, .032), (.070, .092, .030))[i % 3], 2040 + i) for i in range(5)]
[naal(N + 'nåletræet ved Godthåbsvej 60-72, %d' % i, pt(*p), z, w, c, 2050 + i, s_, 11) for i, (p, z, w, c, s_) in enumerate((((808.0, 15.4), 8.6, 5.0, (.034, .058, .030), .7), ((826.6, 13.0), 7.6, 3.4, (.040, .064, .036), .9), ((881.6, 10.6), 6.4, 2.2, (.044, .068, .044), .95), ((885.4, 11.2), 6.0, 1.5, (.036, .058, .026), .5)))]

# ---- the houses behind: yellow brick, white walls, grey and black roofs
GUL = B(.46, .37, .21); ET, SRT = (.150, .142, .130), (.058, .060, .066); SK8 = B(.36, .20, .13); GRB = (.040, .056, .040)
def have8(n, A, Z, D, e, r, ax, c, tag, vind=(.32, .32, .32), pib=()):
    h, q, L, F = O4.hus('Godthåbsvej ' + n, pt(*A), pt(*Z), D, e, c); sadel(h, q, 0, L, 0, D, e, r, tag, ax, c, .4, (.42, .43, .43))
    for y in F: m = max(1, int(y.L / 4.2)); [y.window(y.L * (i + .5) / m, .95, 2.05, 1.5, 2, 1, vind, .08, .05) for i in range(m)]
    [skorst(h, F[0], x, d, e + r - .5, e + r + .85, SK8, .7) for x, d in pib]; return h, F
h, F = have8('60', (743.4, 30.2), (760.1, 30.0), 8.7, 2.45, 1.7, 's', GUL, ET, SO5, ((4.6, 4.4),)); slut(h)
h, F = rh('Godthåbsvej 60, den hvide overdækning', rk(743.0, 754.8, 26.0, 30.0), 0, 2.3, HVS); fladt(h, F, 2.4, HVS, HVS); [y.rect(.2 + i * 1.3, 1.35 + i * 1.3, .6, 2.1, GLASS, .03) for y in F for i in range(int((y.L - .3) / 1.3))]; slut(h)
h, F = have8('62', (763.6, 38.0), (763.0, 14.2), 7.9, 2.45, 1.65, 's', GUL, ET, SO5, ((9.0, 3.9), (19.6, 3.9))); y = F[1]; y.poly([(-.1, 2.45), (y.L + .1, 2.45), (y.L / 2, 4.05)], GRB, .06); [y.rect(.3 + .32 * i, .32 + .32 * i, 2.47, 2.47 + 1.6 * (1 - abs(.3 + .32 * i - y.L / 2) / (y.L / 2 + .1)) - .05, (.026, .038, .026), .07) for i in range(1, int(y.L / .32) - 1)]; slut(h)
h, F = have8('64', (774.8, 28.2), (791.2, 28.4), 8.6, 2.5, 2.2, 's', B(.40, .150, .078), SRT); slut(h); udhus('64, gangen', rk(773.4, 776.6, 17.4, 28.0), 2.3, B(.40, .150, .078)); udhus('64, udestuen', rk(777.2, 784.2, 25.0, 28.2), 2.2, HVS)
h, F = have8('66', (801.4, 35.4), (801.8, 19.6), 7.4, 2.6, 2.9, 's', HVS, SRT); slut(h); udhus('66, carporten', rk(810.9, 817.4, 28.0, 34.2), 2.4, (.40, .40, .39), (.46, .46, .45))
h, F = have8('68', (820.0, 23.8), (838.4, 24.4), 9.7, 2.5, 2.3, 's', HVS, ET); slut(h); h, F = have8('68, tilbygningen', (836.4, 16.4), (841.6, 16.4), 9.6, 2.5, 1.5, 'd', HVS, ET); slut(h); udhus('68, overdækningen', rk(829.8, 835.8, 19.8, 24.0), 2.4, HVS, HVS)
h, F = have8('70', (845.6, 20.2), (864.4, 21.0), 11.0, 2.5, 1.8, 's', B(.42, .33, .20), ET); slut(h)
h, F = have8('72', (872.5, 27.6), (872.7, 12.2), 10.1, 2.7, 4.7, 's', HVS, SRT); y = F[1]; m = y.L / 2; y.poly([(.5, 2.7), (y.L - .5, 2.7), (m, 6.9)], (.045, .046, .05), .05)
[y.poly(R, HVS, .32) for R in ([(-.4, 2.5), (.35, 2.5), (m, 6.75), (m, 7.45)], [(y.L + .4, 2.5), (m, 7.45), (m, 6.75), (y.L - .35, 2.5)])]; [y.rect(m - w_, m + w_, z, z + .16, SRT, .12) for z, w_ in ((4.9, 1.7), (5.5, 1.1), (4.3, 2.3))]; slut(h)
h, F = rh('Godthåbsvej 72, sidebygningen', [(864.4, 12.0), (872.0, 12.6), (871.8, 27.0), (864.2, 26.2)], 0, 2.5, HVS); fladt(h, F, 2.6, (.12, .12, .13), FELT); bagside(F[0], .9, 2.0); slut(h)

# ================= no. 235: grey steel hall with black gates, skylights and a yard; fence full of brambles; the transformer hut
GRÅ, GRÅ2 = (.50, .515, .53), (.40, .41, .425); HA, HB8, HC8, HD8 = (929.4, 28.4), (934.7, 16.1), (957.0, 25.8), (951.7, 38.1)
h, q, L, F = O4.hus(N + '235, hallen', pt(*HB8), pt(*HC8), math.dist(HA, HB8), 3.35, GRÅ); f, r, b, l = F; D8 = math.dist(HA, HB8); sadel(h, q, 0, L, 0, D8, 3.35, 2.8, (.075, .078, .084), 's', GRÅ, .25, (.10, .10, .11))
for y in F: [y.rect(0, y.L, z, z + .025, GRÅ2, .012) for z in [.25 * i for i in range(1, 14)]]; y.rect(0, y.L, 0, .12, (.25, .25, .25), .02)
for y in (r, l): [y.rect(k * .3 + max(0, (z - 3.35) * D8 / 5.6), y.L - max(0, (z - 3.35) * D8 / 5.6) - k * .3, z, z + .025, GRÅ2, .012) for k, z in enumerate([3.4 + .25 * i for i in range(10)]) if k < 10]
[f.rect(x, x + .1, 0, 3.35, (.56, .575, .59), .03) for x in (0, 4.9, 9.8, 14.6, 19.4, L - .1)]; f.box(5.6, 6.3, .9, 1.5, (.46, .46, .44), .35, 0); roer(f, 5.0, 3.3, STÅL)
SRT8 = (.048, .048, .053); l.rect(3.9, 7.3, 0, 3.45, SRT8, .03); [l.rect(x, x + .05, 0, 3.45, (.10, .10, .11), .04) for x in (5.55,)]; l.rect(9.7, 12.0, .9, 3.0, SRT8, .03); l.rect(l.L - .9, l.L - .75, 0, 3.8, (.56, .575, .59), .03); [l.box(x, x + .3, 2.3, 2.55, SO5, .15, 0) for x in (3.2, 8.4)]; r.rect(4.6, 8.4, 0, 3.4, SRT8, .03)
k = 2.8 / (D8 / 2)
for y in (f, b): [y.quad and h.slope([y.p(x, 3.35 + a * k + .07, -a), y.p(x + 1.5, 3.35 + a * k + .07, -a), y.p(x + 1.5, 3.35 + c_ * k + .07, -c_), y.p(x, 3.35 + c_ * k + .07, -c_)], (.56, .60, .62)) for x in [1.6 + 3.7 * i for i in range(6)] for a, c_ in ((3.4, 4.5),)] if hasattr(y, 'quad') else [h.slope([y.p(x, 3.35 + 3.4 * k + .07, -3.4), y.p(x + 1.5, 3.35 + 3.4 * k + .07, -3.4), y.p(x + 1.5, 3.35 + 4.5 * k + .07, -4.5), y.p(x, 3.35 + 4.5 * k + .07, -4.5)], (.56, .60, .62)) for x in [1.6 + 3.7 * i for i in range(6)]]
slut(h)
for i, (t, o, w_, z) in enumerate(((921.6, 25.0, 3.0, 1.5), (924.8, 22.4, 2.2, 1.0), (919.0, 29.0, 2.2, 1.1))):                    # heaps of sand
    h = fri('235, sandbunken %d' % i, (t, o), r=w_ * .6); R_ = random.Random(2100 + i); m = 14; ring = lambda f_, z_: [(*pt(t + w_ * f_ * R_.uniform(.9, 1.1) * math.cos(2 * math.pi * j / m), o + w_ * f_ * R_.uniform(.9, 1.1) * math.sin(2 * math.pi * j / m)), z_) for j in range(m)]; K = [ring(1, 0), ring(.68, z * .5), ring(.34, z * .9), ring(.06, z)]
    [h.quad([a[j], a[(j + 1) % m], c_[(j + 1) % m], c_[j]], tuple(R_.uniform(.93, 1.07) * v for v in (.42, .34, .22))) for a, c_ in zip(K, K[1:]) for j in range(m)]; slut(h)
h = fri('235, de røde afspærringer', (925.0, 18.8), (929.2, 17.6), r=.5)
for t, o in ((923.6, 19.0), (925.4, 18.4), (927.2, 18.0), (929.0, 17.5)): [kl(h, t, t + 1.6, o, o + .06, z, z + .16, (.50, .10, .05) if j % 2 else (.55, .54, .52)) for j, z in enumerate((.3, .6, .9))]; [kl(h, t + a, t + a + .06, o - .2, o + .26, 0, 1.1, (.50, .10, .05)) for a in (.1, 1.4)]
slut(h)
O4.rail(N + '235, trådhegnet mod Gedservej', P_([(917.6, 8.2), (940.0, 8.3), (963.6, 8.4)]), 1.25, (.10, .115, .10), 3, 2.6, .03); O4.rail(N + '235, trådhegnet efter transformeren', P_([(971.0, 8.2), (984.6, 8.4)]), 1.25, (.10, .115, .10), 3, 2.6, .03)
KRAT = ((.082, .106, .030), (.100, .104, .036), (.066, .092, .028), (.098, .104, .034))
[bk(N + '235, brombærkrattet %d' % i, 917.4 + 3.4 * i, 921.4 + 3.4 * i, 9.2 + .3 * (i % 2), 1.5, .85 + .16 * ((i * 3) % 4), KRAT[i % 4], 2110 + i) for i in range(13)]; [bk(N + '235, brombærkrattet øst for transformeren %d' % i, 971.0 + 3.2 * i, 974.8 + 3.2 * i, 9.4, 1.8, 1.2 + .3 * i, KRAT[(i + 1) % 4], 2125 + i) for i in range(4)]
[bk(N + '235, hegnet mod Godthåbsvej %d' % i, *sorted((a, a + 2.4)), o, 3.6, 1.5 + .3 * (i % 3), KRAT[(i + 2) % 4], 2130 + i) for i, (a, o) in enumerate(((912.8, 12.2), (911.9, 15.6), (911.0, 19.0), (910.0, 22.4), (908.9, 25.8), (907.8, 29.2), (906.6, 32.6)))]
GRØ, GRØ2 = (.135, .150, .060), (.100, .112, .044); h, F = rh(N + 'transformerhuset', rk(964.8, 970.0, 8.9, 12.6), 0, 2.55, GRØ); s_, e_, n_, w_ = F; fladt(h, F, 2.65, GRØ2, (.075, .078, .080))
for y in F: [y.rect(x, x + .06, 0, 2.55, GRØ2, .03) for x in (0, y.L / 3, y.L * 2 / 3, y.L - .06)]; y.rect(0, y.L, 2.4, 2.55, GRØ2, .04)
s_.box(.35, 1.35, 0, 1.95, GRØ2, .45, 0); s_.box(.25, 1.45, 1.95, 2.15, (.50, .51, .51), .6, 0); s_.box(2.1, 3.1, 1.0, 1.7, (.55, .55, .53), .4, 0); s_.rect(2.2, 2.75, 1.08, 1.62, (.30, .30, .29), .42)
[e_.poly([(x + a * sx, .75 + b_ * .85) for a, b_ in R], c, .035) for x, sx, c, R in ((.5, .5, (.42, .20, .10), ((0, 0), (1, .1), (.9, .95), (.1, .8))), (1.15, .4, (.46, .24, .12), ((0, .1), (1, 0), (.8, .9), (.2, 1))), (1.75, .7, (.28, .46, .50), ((0, .2), (.6, 0), (1, .5), (.7, 1), (.1, .8))))]; slut(h)
h, F = rh(N + 'læskuret i hundeparken', [(992.2, 43.0), (995.0, 43.8), (993.3, 48.5), (990.6, 47.6)], 0, 2.2, (.20, .15, .10)); fladt(h, F, 2.3, (.50, .50, .49), (.52, .52, .51)); slut(h)
[bk(N + 'krattet mod hundeparken %d' % i, 984.6 + 3.8 * i, 989.0 + 3.8 * i, o, 3.4, z, KRAT[(i * 3) % 4], 2140 + i) for i, (o, z) in enumerate(((10.4, 3.2), (9.6, 3.8), (9.6, 2.4), (9.4, 1.8), (9.4, 1.6), (9.8, 2.0), (10.0, 2.4), (10.6, 2.8), (12.0, 3.0), (14.0, 3.0)))]

# ================= south side: chain-link fence hidden in shrubs along the school, pines at the entrance, open wood to Prinsholmvej
BUSK = ((.052, .076, .026), (.070, .090, .028), (.104, .104, .030), (.060, .070, .030), (.064, .080, .030)); R_ = random.Random(77)
def krat(n, t0, t1, o0, o1, w, z0, z1, seed, skr=4.6):                                      # a belt of shrubs along the fence, front edge from o0 to o1
    m = max(1, round((t1 - t0) / skr)); [bk(N + n + ' %d' % i, t0 + (t1 - t0) * i / m - .4, t0 + (t1 - t0) * (i + 1) / m + .4, o0 + (o1 - o0) * (i + .5) / m - w / 2, w, R_.uniform(z0, z1), BUSK[R_.randrange(5)], seed + i) for i in range(m)]
krat('buskadset ved Lindevænget', 746.0, 772.0, -7.9, -8.6, 2.6, 2.6, 3.4, 2200); krat('buskadset ved skolen', 772.0, 814.0, -8.6, -9.2, 2.8, 2.4, 3.4, 2210); krat('buskadset ved parkeringsbanen', 814.0, 858.6, -9.4, -9.6, 2.8, 2.4, 3.2, 2225); krat('buskadset bagved', 748.0, 856.0, -13.2, -14.0, 4.0, 3.4, 5.0, 2240, 6.6)
krat('buskadset ved fyrretræerne', 872.0, 888.0, -11.0, -10.4, 2.0, 1.6, 2.0, 2262); krat('buskadset efter fyrretræerne', 888.0, 930.0, -9.4, -8.6, 2.8, 2.4, 3.6, 2268); krat('buskadset bagved mod øst', 890.0, 928.0, -13.4, -13.0, 4.0, 3.2, 4.6, 2280, 6.6); krat('underskoven', 932.0, 1006.0, -10.6, -10.8, 2.6, 1.2, 2.6, 2290, 5.4)
[bk(N + 'krattet langs Lindevænget %d' % i, t, t + 4.2, o, 5.4, 2.8 + .4 * (i % 3), BUSK[(i * 2) % 5], 2310 + i) for i, (t, o) in enumerate(((739.6, -13.0), (738.4, -18.0), (737.4, -23.0), (736.4, -28.0), (735.4, -33.0), (734.4, -38.0), (733.6, -43.0)))]
TR8 = (.17, .20, .18); [O4.rail(N + 'trådhegnet ved skolen %d' % i, P_(C), 1.5, TR8, 4, 3.0, .025) for i, C in enumerate(([(742.6, -8.6), (750.0, -7.5), (767.5, -8.0), (803.3, -8.7), (814.0, -8.8), (859.9, -9.1)], [(872.4, -10.2), (890.0, -9.2), (929.0, -8.3)]))]
h = ny(N + 'fårehegnet med træpæle'); C = [(930.0, -8.5), (960.0, -8.6), (1008.0, -9.4)]
for a, b_ in zip(C, C[1:]):
    l_ = math.dist(a, b_); m = round(l_ / 3.6); [O4.ror(h, pt(*lang(a, b_, l_ * i / m)), .06, 0, 1.5, (.27, .24, .19), 7) for i in range(m)]
    for A, Z in ((a, b_), (b_, a)): y = h.face(pt(*A), pt(*Z)); [y.rect(0, y.L, z, z + .012, (.36, .37, .36), .01) for z in (.15, .35, .55, .8, 1.05, 1.3)]; [y.rect(x, x + .01, .15, 1.31, (.36, .37, .36), .01) for x in [.4 * i for i in range(int(y.L / .4))]]
h.parts = [LineString(P_(C)).buffer(.05)]; slut(h)
def fyr(i, t, o, z, w):                                                                    # tall pine: bare reddish trunk, dark uneven crown from about a third of the height
    h = fri('fyrretræet %d' % i, (t, o), r=.3); q = pt(t, o); r_ = random.Random(2400 + i); lx, ly = r_.uniform(-.5, .5), r_.uniform(-.5, .5); O4.ror(h, q, .24, 0, z * .45, (.17, .105, .070), 9); O4.ror(h, q, .17, z * .45, z * .85, (.20, .115, .068), 8)
    for j in range(24):
        u = j / 23; zc = z * (.36 + .58 * u); ra = w / 2 * (1 - .75 * u) * r_.uniform(.45, .95); an = j * 2.4; cx, cy = q[0] + ra * math.cos(an) + lx * u, q[1] + ra * math.sin(an) + ly * u; R0, RZ = w * r_.uniform(.15, .23) * (1.1 - .45 * u), r_.uniform(.9, 1.6); K = []
        for z_, f_ in ((-.5, .35), (-.2, .95), (.15, 1.0), (.55, .62), (.85, .12)): K.append([(cx + R0 * f_ * r_.uniform(.78, 1.2) * math.cos(2 * math.pi * m / 10), cy + R0 * f_ * r_.uniform(.78, 1.2) * math.sin(2 * math.pi * m / 10), zc + RZ * z_ + r_.uniform(-.14, .14)) for m in range(10)])
        [h.quad([a[m], a[(m + 1) % 10], c_[(m + 1) % 10], c_[m]], tuple(v * g_ for v in (.044, .066, .030))) for a, c_ in zip(K, K[1:]) for m in range(10) for g_ in (r_.uniform(.65, 1.4),)]
        for _ in range(42):                                                                # tufts of needles that break up the outline
            a_, v_ = r_.uniform(0, 2 * math.pi), r_.uniform(-.45, 1.45); f_ = math.cos(v_) * 1.02; X = (cx + R0 * f_ * math.cos(a_), cy + R0 * f_ * math.sin(a_), zc + RZ * (.1 + .75 * math.sin(v_))); d_ = r_.uniform(.22, .5); w_ = r_.uniform(.10, .2); ux, uy = math.cos(a_), math.sin(a_); up = r_.uniform(-.1, .5); g_ = r_.choice((.45, .7, 1.2, 1.7, 2.1))
            Q = [X, (X[0] + ux * d_ * .5 - uy * w_, X[1] + uy * d_ * .5 + ux * w_, X[2] + up * d_ * .5 + .05), (X[0] + ux * d_, X[1] + uy * d_, X[2] + up * d_), (X[0] + ux * d_ * .5 + uy * w_, X[1] + uy * d_ * .5 - ux * w_, X[2] + up * d_ * .5 - .05)]; [h.quad(q_, tuple(v * g_ for v in (.044, .066, .030))) for q_ in (Q, Q[::-1])]
    slut(h)
[fyr(i, *p) for i, p in enumerate(((873.4, -13.4, 13.0, 7.6), (876.6, -16.4, 14.0, 7.6), (880.2, -13.0, 12.6, 7.0), (871.8, -18.4, 13.4, 7.4), (884.6, -15.8, 13.2, 7.0), (879.0, -20.8, 14.2, 7.6), (888.6, -13.6, 11.8, 6.2), (875.0, -22.8, 13.0, 7.0), (894.0, -17.4, 12.0, 6.4)))]
# ---- the entrance: tube gate with the school's sign, slab path, bicycle shed
h = fri('skolens skilt', (871.4, -10.4), (867.4, -10.9), r=.12); A, Z = (871.4, -10.4), (867.4, -10.9); [O4.ror(h, pt(*p), .045, 0, z, STÅL, 7) for p, z in ((A, 1.25), (Z, .75), (lang(A, Z, 2.9), .75))]
for a, b_, vend in ((A, Z, False), (Z, A, True)):
    y = h.face(pt(*a), pt(*b_)); y.rect(.05, y.L - .05, .55, 1.22, (.36, .42, .50), .02); y.rect(.12, y.L - .12, .6, 1.17, HVS, .035); y.label(y.L * .58, .90, 2.5, .34, .05, 'ØSTERBROSKOLEN', '#b3202c', '#e4e6e8'); y.poly([(y.L * .13, 1.08), (y.L * .19, 1.08), (y.L * .19, .95), (y.L * .16, .86), (y.L * .13, .95)], (.45, .05, .05), .05)
slut(h); h = fri('skolens port', (865.2, -11.2), (867.2, -10.9), r=.1); [O4.ror(h, pt(*p), .05, 0, 1.05, STÅL, 7) for p in ((867.0, -10.95), (865.2, -11.2))]
for a_, b_ in (((867.0, -10.95), (865.2, -11.2)), ((865.2, -11.2), (867.0, -10.95))): y = h.face(pt(*a_), pt(*b_)); [y.box(0, y.L, z, z + .05, STÅL, .025, 0) for z in (.42, .98)]
h.parts = [LineString([pt(867.0, -10.95), pt(865.2, -11.2)]).buffer(.05)]; slut(h)
h = fri('låsebommen vest for stien', (860.4, -9.2), r=.1); [O4.ror(h, pt(*p), .05, 0, 1.6, STÅL, 7) for p in ((860.4, -9.2), (859.2, -9.1))]; slut(h)
MUR8, FAS = B(.36, .32, .27), (.115, .118, .125); VH = (.58, .585, .59)
def skole(n, R, z, sp, lyskas=()):                                                         # flat-roofed school building; sp = distance between the windows
    h, F = rh('Østerbroskolen, ' + n, R, 0, z - .55, MUR8); fladt(h, F, z, FAS, (.105, .105, .110))
    for y in F: y.rect(0, y.L, z - .6, z, FAS, .05); m = max(1, int(y.L / sp)); [y.window(y.L * (i + .5) / m, .85, 2.6, sp * .72, 3, 1, VH, .08, .05) for i in range(m)] if sp else None
    [kl(h, t, t + 1.3, o, o + 1.3, z, z + .45, (.55, .56, .56)) for t, o in lyskas]; slut(h)
skole('bygningen vest for stien', [(836.5, -90.2), (872.0, -80.3), (863.1, -47.9), (827.6, -57.9)], 3.9, 4.2, ((838, -62), (846, -58), (854, -56), (840, -74), (848, -72), (856, -68), (862, -76)))
skole('bygningen øst for stien', [(884.5, -72.8), (923.6, -62.0), (912.8, -23.4), (874.0, -34.2)], 3.9, 4.2, ((884, -40), (890, -44), (896, -50), (902, -46), (906, -52), (894, -58), (900, -60)))
h, F = rh('Østerbroskolen, cykelskuret', [(858.4, -43.5), (869.1, -40.5), (867.8, -35.7), (857.1, -38.6)], 0, 2.5, (.19, .195, .20)); fladt(h, F, 2.75, (.10, .105, .11), (.095, .095, .10)); [y.rect(0, y.L, z, z + .02, (.12, .125, .13), .02) for y in F for z in [.2 * i for i in range(1, 12)]]; slut(h)
h, F = rh('Østerbroskolen, skuret mellem bygningerne', [(870.1, -65.2), (875.2, -63.8), (873.4, -57.1), (868.3, -58.5)], 0, 2.6, (.36, .33, .30)); fladt(h, F, 2.7, FAS, FELT); slut(h)

[bk(N + 'skovbrynet syd for Prinsholmvej %d' % i, 1048.0, 1054.0, -56.0 + 6.0 * i, 6.4, R_.uniform(1.6, 3.4), BUSK[R_.randrange(5)], 2340 + i) for i in range(20)]; [bk(N + 'krattet på hjørnet ved Prinsholmvej %d' % i, t, t + 4.4, o, 4.0, 2.2 + .5 * (i % 3), KRAT[i % 4], 2362 + i) for i, (t, o) in enumerate(((1018.6, 13.0), (1021.6, 17.0), (1022.6, 21.6), (1022.8, 26.4), (1022.8, 31.0)))]

# ================= signs, lamps, bus stops, islands
def skilt(n, p, form, z=2.1):                                                              # 'g' pedestrian crossing, 't' warning triangle, 's' no stopping
    h = fri(n, p, r=.06); O4.ror(h, pt(*p), .035, 0, z + .42, STÅL, 6)
    for a in (1, -1):
        y = h.face(pt(p[0], p[1] - .4 * a), pt(p[0], p[1] + .4 * a)); c8 = lambda r_, c, o: y.poly([(.4 + r_ * math.cos(i * math.pi / 8), z + r_ * math.sin(i * math.pi / 8)) for i in range(16)], c, o)
        if form == 'g': y.rect(.05, .75, z - .35, z + .35, (.035, .10, .36), .045); y.poly([(.15, z - .25), (.65, z - .25), (.4, z + .27)], HVS, .055); y.rect(.36, .44, z - .14, z + .08, SO5, .065); y.poly([(.28, z - .22), (.36, z - .22), (.43, z - .06), (.38, z - .06)], SO5, .065); y.poly([(.46, z - .22), (.54, z - .22), (.44, z - .06), (.38, z - .06)], SO5, .065)
        elif form == 't' and a > 0: y.poly([(-.03, z - .34), (.83, z - .34), (.4, z + .41)], (.50, .03, .03), .045); y.poly([(.13, z - .24), (.67, z - .24), (.4, z + .22)], HVS, .055); [y.rect(x, x + .04, z - .2, z + .02, SO5, .065) for x in (.33, .43)]
        elif form == 'y' and a > 0: y.poly([(.4, z - .41), (.83, z + .34), (-.03, z + .34)], (.50, .03, .03), .045); y.poly([(.4, z - .24), (.69, z + .25), (.11, z + .25)], HVS, .055)
        elif form == 'y': y.poly([(.4, z - .41), (.83, z + .34), (-.03, z + .34)], (.36, .37, .37), .045)
        elif form == 't': y.poly([(-.03, z - .34), (.83, z - .34), (.4, z + .41)], (.36, .37, .37), .045)
        else: c8(.34, (.50, .03, .03), .045); c8(.26, (.035, .10, .40), .055); [y.poly([(.4 + s_ * -.2 - .04, z - .2), (.4 + s_ * -.2 + .04, z - .2), (.4 + s_ * .2 + .04, z + .2), (.4 + s_ * .2 - .04, z + .2)][::1 if s_ > 0 else 1], (.50, .03, .03), .065) for s_ in (1, -1)]; y.rect(.25, .55, z - .75, z - .42, HVS, .045)
    slut(h)
skilt('fodgængerskiltet nord', (747.0, 8.0), 'g'); skilt('fodgængerskiltet syd', (747.0, -7.0), 'g'); skilt('advarselstrekanten', (785.3, 7.4), 't'); skilt('stopforbuddet nord', (812.7, 7.4), 's'); skilt('stopforbuddet syd', (811.6, -8.2), 's'); skilt('stopforbuddet ved fyrretræerne', (886.9, -8.8), 's')
skilt('vigepligten ved Prinsholmvej', (1023.0, -5.2), 'y')
def mast(i, t, o, s_=1):                                                                    # tall grey street lamp with a short arm over the road
    h = fri('gadelampen %d' % i, (t, o), r=.12); q = pt(t, o); [O4.ror(h, q, r_, a, b_, (.40, .41, .42), 8) for r_, a, b_ in ((.10, 0, 1.4), (.075, 1.4, 5.0), (.055, 5.0, 8.4))]; o1 = o + 1.5 * s_
    kl(h, t - .04, t + .04, min(o, o1), max(o, o1), 8.3, 8.38, (.40, .41, .42)); kl(h, t - .14, t + .14, *sorted((o1 - .1 * s_, o1 + .6 * s_)), 8.26, 8.42, (.34, .35, .36)); slut(h)
[mast(i, t, -8.5 if t < 900 else -6.6) for i, t in enumerate((741.4, 768.0, 798.0, 834.0, 893.0, 927.0, 957.0, 987.6))]; mast(8, 862.0 - 2.4, -8.4); mast(9, 1018.6, -8.6); mast(10, 736.8, 14.6, -1)
def stop(i, t, o):
    h = fri('busstoppestedet %d' % i, (t, o), r=.06); O4.ror(h, pt(t, o), .05, 0, 2.6, (.24, .26, .28), 8); kl(h, t - .4, t + .4, o - .06, o + .06, 2.6, 3.1, (.10, .11, .12)); y = h.face(pt(t + .4, o + .08), pt(t - .4, o + .08)); y.rect(.08, .72, 2.7, 3.05, (.62, .33, .02), .01); y.rect(.03, .77, 1.1, 1.85, (.62, .33, .02), 0); y.rect(.1, .7, 1.15, 1.8, HVS, .02); slut(h)
stop(0, 787.0, -8.0); stop(1, 989.8, -6.9)
h = fri('helleafmærkningen', (743.4, -4.0), r=.2); kl(h, 743.3, 743.5, -4.3, -3.75, 0, 1.15, HVS); [kl(h, 743.28, 743.52, -4.31, -3.74, z, z + .19, (.50, .04, .03)) for z in (.1, .48, .86)]; slut(h)

# ================= ground
KNÆK = [700.0] + [l for l in G6._L if l > 710] + [1100.0]; _pl = pl
def pl(n, R, c, z=.05):                                                                    # the road bends: cut each piece where the centre line turns, or it leaves the kerb
    q = Polygon(R).buffer(0)
    if q.area < 2: return _pl(n, R, c, z)                                                   # small marks lie on one side of a bend
    for j, (a, b_) in enumerate(zip(KNÆK, KNÆK[1:])):
        d = q.intersection(Polygon([(a, -99), (b_, -99), (b_, 99), (a, 99)]))
        for g in (d.geoms if hasattr(d, 'geoms') else [d]):
            g = g.simplify(.001)
            if g.geom_type == 'Polygon' and not g.buffer(-.03).is_empty: C = list(g.exterior.coords)[:-1]; _pl('%s, stykke %d' % (n, j), C if g.exterior.is_ccw else C[::-1], c, z)
[pl('kørebanen nord 8-%d' % i, R, VEJ, .11) for i, R in enumerate(([(733.6, 2.4), (758.0, 2.4), (758.0, 6.2), (755.0, 7.2), (737.6, 7.2), (733.6, 9.8)], rk(758.0, 804.0, 2.4, 4.0), rk(804.0, 860.0, 2.4, 3.6), rk(860.0, 899.0, 2.4, 4.4), rk(917.0, 1006.0, 2.4, 3.9)))]
[pl('kørebanen syd 8-%d' % i, R, VEJ, .11) for i, R in enumerate((rk(740.0, 804.0, -4.2, -2.4), [(804.0, -4.2), (813.6, -4.2), (816.0, -5.7), (860.0, -5.7), (860.0, -2.4), (804.0, -2.4)], [(860.0, -5.7), (895.0, -5.7), (898.0, -3.4), (906.0, -3.4), (906.0, -2.4), (860.0, -2.4)], rk(906.0, 1012.0, -3.3, -2.4)))]
[pl('Godthåbsvejs udkørsel %d' % i, R, VEJ, .10) for i, R in enumerate(([(898.6, 2.4), (918.0, 2.4), (913.4, 6.4), (911.4, 11.0), (903.4, 11.0), (902.6, 7.0)], [(903.4, 11.0), (911.4, 11.0), (909.4, 21.6), (903.4, 21.6)], [(903.4, 21.6), (909.4, 21.6), (906.4, 31.0), (901.4, 29.0)], [(901.4, 29.0), (906.4, 31.0), (902.6, 38.2), (895.0, 38.2), (895.0, 31.6)]))]
[pl('fortovet syd 8-%d' % i, R, FT, .125) for i, R in enumerate((rk(745.6, 804.0, -8.0, -4.2), [(804.0, -8.6), (816.0, -8.8), (816.0, -5.7), (813.6, -4.2), (804.0, -4.2)], rk(816.0, 860.0, -9.0, -5.7), rk(860.0, 895.0, -9.2, -5.7), [(895.0, -9.0), (906.0, -7.4), (906.0, -3.4), (898.0, -3.4), (895.0, -5.7)], rk(906.0, 1012.0, -6.9, -3.3)))]; pl('fortovet om hjørnet ved Lindevænget', [(731.6, -26.0), (735.0, -26.0), (736.4, -13.0), (741.4, -8.4), (745.6, -8.0), (745.6, -4.6), (740.0, -5.0), (735.0, -6.6), (731.6, -11.0)], FT, .12)
pl('fortovet om hjørnet ved Godthåbsvej', [(733.8, 26.0), (731.8, 26.0), (733.6, 9.8), (737.6, 7.2), (755.0, 7.2), (753.0, 8.4), (740.6, 8.6), (734.4, 12.4)][::-1], (.150, .148, .145), .12)
[pl('græsrabatten nord 8-%d' % i, R, GRK, .12) for i, R in enumerate((  [(758.0, 6.2), (758.0, 4.0), (804.0, 4.0), (804.0, 8.4), (753.0, 8.4), (755.0, 7.2)][::-1], rk(804.0, 860.0, 3.6, 8.7), rk(860.0, 884.0, 4.4, 8.8), [(884.0, 4.4), (898.6, 4.4), (901.6, 7.6), (898.4, 7.4), (884.0, 8.4)], rk(917.6, 960.0, 3.9, 8.6), rk(960.0, 1006.0, 3.9, 8.4)))]
[pl('kantstenen 8-%d' % i, R, (.30, .295, .285), .135) for i, R in enumerate((rk(758.0, 804.0, 3.9, 4.05), rk(804.0, 860.0, 3.5, 3.65), rk(860.0, 898.6, 4.3, 4.45), rk(917.6, 960.0, 3.8, 3.95), rk(960.0, 1006.0, 3.8, 3.95), rk(745.6, 804.0, -4.3, -4.15), rk(816.0, 860.0, -5.8, -5.65), rk(860.0, 895.0, -5.8, -5.65), rk(906.0, 960.0, -3.4, -3.25), rk(960.0, 1012.0, -3.4, -3.25)))]
[pl('jorden under træerne %d' % i, R, (.110, .090, .055), .115) for i, R in enumerate((rk(906.0, 960.0, -10.6, -6.9), rk(960.0, 1012.0, -11.0, -6.9)))]
HV8 = (.55, .55, .54); [pl('fodgængerfeltet %d' % i, rk(741.4, 745.4, o, o + .5), HV8, .125) for i, o in enumerate([-4.0 + 1.0 * j for j in range(10)])]; [pl('fodgængerfeltet på Lindevænget %d' % i, rk(t, t + .5, -13.4, -10.6), HV8, .125) for i, t in enumerate([724.2 + 1.0 * j for j in range(7)])]
pl('parkeringsstriben 1', rk(816.0, 860.0, -3.5, -3.35), HV8, .125); pl('parkeringsstriben 2', rk(860.0, 895.0, -3.5, -3.35), HV8, .125); [pl('midterlinjen %d' % i, rk(a, c_, o, o + .12), HV8, .125) for i, (a, c_, o) in enumerate([(806.0, 860.0, .2), (806.0, 860.0, .45), (860.0, 896.0, .2), (860.0, 896.0, .45), (1012.0, 1026.0, .2), (1012.0, 1026.0, .45)] + [(t, t + 2.4, .3) for t in [762.0 + 7.2 * j for j in range(6)] + [900.0 + 7.2 * j for j in range(15)]])]
[pl('vigelinjen ved Godthåbsvej %d' % i, [(t, 6.6), (t + .5, 6.6), (t + .25, 7.2)], HV8, .125) for i, t in enumerate([904.6 + .9 * j for j in range(8)])]; [pl('vigelinjen ved Prinsholmvej %d' % i, [(1031.0, o), (1031.0, o + .5), (1030.4, o + .25)], HV8, .13) for i, o in enumerate([-3.4 + .9 * j for j in range(8)])]
[pl('skolens flisesti %d' % i, R, FT, .11) for i, R in enumerate(([(861.0, -9.2), (864.9, -9.2), (867.2, -20.0), (864.0, -20.0)], [(864.0, -20.0), (867.2, -20.0), (872.6, -33.0), (869.6, -33.0)], [(869.6, -33.0), (873.4, -33.0), (875.6, -46.0), (869.4, -46.0)]))]; pl('skolens gård', [(866.0, -50.0), (869.4, -46.0), (875.6, -46.0), (882.8, -73.0), (873.0, -78.0)][::-1], (.235, .230, .220), .06)

O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
[G6._fri(h) for h in HOUSES if h.parts and any(k in h.name for k in ('hæk', 'hegn', 'krat', 'buskads', 'busken', 'stenkanten')) and 'rådhegnet' not in h.name and 'fårehegn' not in h.name]
OSM = (614427820, 614427993, 614430974, 614428550, 614427094, 614429526, 614430808, 614430101, 524263366, 614428082, 492843380, 492843386, 1594810072, 1594810073)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
_P = lambda *R: Polygon([pt(*p) for p in R])
_langs = lambda t0, t1, o0, o1: _P(*[(t, o0) for t in range(t0, t1, 5)], (t1, o0), (t1, o1), *[(t, o1) for t in range(t1 - 5, t0 - 1, -5)])     # a strip that follows the bends
PAVED = [(_P((912, 12), (905, 38), (920, 50), (950, 50), (962, 36), (962, 14), (950, 11)), (168, 150, 118)), (_P((990, 13), (1010, 13), (1010, 17), (998, 22), (988, 20)), (150, 134, 104)), (_P((863, -48), (870, -46), (876, -46), (883, -73), (872, -80)), (134, 131, 125))]
LAWNS = [_langs(735, 800, 10.2, 27), _langs(800, 860, 10.2, 22), _P(*rk(870, 898, 10, 12)), _P((884, 12), (900, 12), (899, 32), (884, 30)), _langs(745, 858, -34, -11), _langs(872, 912, -22, -10), _P(*rk(930, 1014, -34, -7))]
TREES = {}
_T = random.Random(2026); NYTRAE = [(*pt(*p), s) for p, s in (((736.4, -10.4), .55), ((744.0, -4.6), .32), ((772.4, 13.0), 1.0), ((779.6, 13.2), 1.1), ((790.4, 14.2), 1.2), ((797.0, 17.0), 1.1), ((815.0, 14.0), .9), ((822.0, 17.0), .7), ((850.6, 14.0), .7), ((858.0, 15.6), .8), ((866.4, 11.6), .55), ((899.6, 16.0), 1.0), ((898.0, 25.0), .9), ((1000.0, 38.0), 1.4), ((1008.0, 30.0), 1.5), ((1016.0, 24.0), 1.5), ((1004.0, 26.6), 1.3), ((1022.0, 16.0), 1.4), ((1026.0, 28.0), 1.3), ((986.0, 22.0), 1.2), ((984.6, 32.0), 1.1), ((988.6, 14.4), 1.3), ((994.6, 12.4), 1.0), ((1012.6, 13.0), 1.2), ((1018.4, 11.6), 1.0))]
NYTRAE += [(*pt(t + _T.uniform(-1.4, 1.4), -12.6 - _T.uniform(0, 3.4)), _T.uniform(.75, 1.15)) for t in range(752, 856, 9)] + [(*pt(t + _T.uniform(-2, 2), -18.0 - _T.uniform(0, 5)), _T.uniform(.8, 1.25)) for t in range(754, 850, 13)] + [(*pt(t + _T.uniform(-1.2, 1.2), -13.0 - _T.uniform(0, 3)), _T.uniform(.9, 1.2)) for t in range(900, 930, 7)]
NYTRAE += [(*pt(t + _T.uniform(-1.6, 1.6), -10.4 - _T.uniform(0, 2.4)), _T.uniform(1.1, 1.5)) for t in range(934, 1010, 7)] + [(*pt(t + _T.uniform(-2, 2), -17.0 - _T.uniform(0, 6)), _T.uniform(1.0, 1.5)) for t in range(932, 1012, 8)] + [(*pt(*p), 1.2) for p in ((1016.0, -12.4), (1012.0, -20.0), (1020.0, -26.0))]
NYTRAE += [(*pt(t + _T.uniform(-1.5, 1.5), o + _T.uniform(-2, 2)), _T.uniform(1.1, 1.6)) for o in range(-56, 62, 9) for t in (1050, 1059, 1069)]
CARS = [G7._bil(i, *c) for i, c in enumerate([(826.0, -4.5, 1, 0), (845.6, -4.5, 1, 0), (1000.0, 16.0, 1, .2), (946.0, 13.6, 1, .3)])]
EGNE = unary_union([_langs(733, 1030, -10, 9), _P((898, 2), (918, 2), (910, 24), (902, 38), (895, 38))])
