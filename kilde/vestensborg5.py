# Vestensborg Alle from Merkurs Plads to the ring road, both sides, with the first rows of Vestensborgparken.
# Reference only, no imagery included: Street View by Google, September 2025, and building outlines from OpenStreetMap.
# Guessed: all backs, what the hedge hides of Vestensborgparken, the inner parts of the school and of SOSU, and the ends of the blocks of flats that face away from the road.
import math, random
from shapely.geometry import Polygon, Point
import gadehuse as G
from gadehuse import B, GLASS, bar, haek, railing
from strandgade import W, BL_, DG, CON, doer, roer, skorst
from brogade import kugle, thuja
import vestensborg3 as V3
from vestensborg2 import vi, FELT
from vestensborg3 import RED, YEL, HV, OTG, ring, bund, flat, sten

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
V = lambda t, o: (577.3 + .701 * t - .713 * o, 931.3 + .713 * t + .701 * o)          # t metres along the road from Merkurs Plads, o to the left (west)
GR1, GR2, GR3, BLOD = (.045, .085, .022), (.055, .090, .026), (.034, .070, .020), (.085, .026, .028)
GRA, GUL, BRT, TRAE, PL = (.085, .090, .098), B(.360, .255, .125), (.155, .080, .052), (.200, .165, .115), (.60, .61, .62)
def H(h, a, b, z, seed, c=GR1, w=1.0): haek(h, a, b, w, z, seed, c)
def K(h, p, z, r, seed, c=GR2): kugle(h, *p, z, r, seed, c)
def boks(h, p, w, d, z0, z1, c, top=None): h.block([(p[0] + a * w / 2, p[1] + b * d / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], z0, z1, c, top or c)
def lamel(f, x0, x1, z0, z1, c, k, step=.16): f.rect(x0, x1, z0, z1, c, .02); [f.rect(x0, x1, z0 + i * step, z0 + i * step + .03, k, .03) for i in range(1, int((z1 - z0) / step) + 1)]
def bord(f, x0, x1, z0, z1, c, k, step=.22): f.rect(x0, x1, z0, z1, c, .02); [f.rect(x0 + i * step, x0 + i * step + .025, z0, z1, k, .03) for i in range(1, int((x1 - x0) / step))]
def tavle(h, a, b, z0, z1, c, t=.14):                                     # a free-standing board; returns its two faces
    f = h.face(a, b); R = [f.p(0, 0, t / 2)[:2], f.p(f.L, 0, t / 2)[:2], f.p(f.L, 0, -t / 2)[:2], f.p(0, 0, -t / 2)[:2]]; h.block(R, z0, z1, c, c); h.parts.append(Polygon(R).buffer(.01)); return h.face(R[0], R[1]), h.face(R[2], R[3])

# ==== east side
# ---- the school garages by the car park: dark metal cladding, five white doors on the north side
MT, MK = (.082, .088, .096), (.052, .056, .062); h = ny('Skolens garager'); q = Q((645.9, 963.3), (633.6, 976.3)); L = 17.9; D = 6.1; F = mur(h, q, 0, L, 0, D, 0, 3.15, MT); f, r, b, l = F; h.lid([g.a for g in F], 3.12, FELT, True); [g.box(-.04, g.L + .04, 3.05, 3.22, MK, .06, -.1) for g in F]
[g.rect(0, g.L, .62 * i, .62 * i + .03, MK, .02) for g in (r, b, l) for i in range(1, 5)]; [(f.rect(x - 1.42, x + 1.42, 0, 2.6, (.46, .47, .48), .04), [f.rect(x - 1.42, x + 1.42, .43 * i, .43 * i + .025, (.33, .34, .35), .05) for i in range(1, 6)]) for x in (1.95, 5.4, 8.9, 12.4, 15.9)]; slut(h)
# ---- the school: low wings in sand-coloured brick with brown roofs, grey board boxes, a grey upper storey in the middle
SKO = [(654.0, 961.5), (658.0, 965.2), (656.7, 966.6), (660.9, 970.6), (662.3, 969.2), (672.0, 978.3), (678.3, 971.7), (687.0, 979.9), (680.6, 986.6), (684.6, 990.3), (683.3, 991.7), (687.5, 995.6), (688.8, 994.2), (692.7, 997.9), (699.5, 990.8), (696.4, 987.9), (697.4, 986.8), (698.4, 987.7), (705.6, 980.2), (707.7, 982.3), (714.5, 975.2), (710.4, 971.3), (711.6, 970.1), (707.5, 966.2), (706.2, 967.5), (693.0, 955.0), (702.5, 945.1), (707.8, 950.1), (705.9, 952.0), (725.0, 969.9), (732.6, 961.9), (734.0, 960.4), (689.7, 918.7), (682.5, 926.4), (696.7, 939.9), (687.4, 949.7), (683.8, 946.3), (684.9, 945.1), (680.8, 941.2), (679.6, 942.5), (675.6, 938.8), (668.9, 945.8), (672.0, 948.7), (670.9, 949.8), (669.9, 948.9), (663.9, 955.2), (664.9, 956.1), (663.7, 957.4), (660.7, 954.5)]
SND, GB, GBK, BT = B(.340, .250, .165), (.215, .225, .225), (.150, .158, .160), (.140, .118, .095); h = ny('Skolen ved Vestensborg Alle'); R, F = ring(h, SKO, 3.2, SND); h.lid(R, 3.2, FELT, True); [g.box(-.05, g.L + .05, 3.05, 3.3, (.10, .10, .10), .12, -.1) for g in F]
for g in F:
    if 5.0 < g.L < 6.2: lamel(g, 0, g.L, 0, 3.05, GB, GBK, .2); g.window(g.L / 2, 1.0, 2.2, g.L - .5, 4, 1, BL_, .06)            # grey board boxes with a band of windows
    elif g.L > 8: n = int(g.L / 3.2); [g.window((i + .5) * g.L / n, .9, 2.5, 2.4, 3, 1, BL_, .06) for i in range(n)]
for a, b_, D in (((692.0, 997.2), (681.4, 987.2), 15.5), ((671.4, 977.7), (654.8, 962.2), 13.5)):
    q = Q(a, b_); L = math.dist(a, b_); m = D * .62; A = lambda s, d, z: (*q(s, d), z); h.slope([A(-.4, -.6, 3.2), A(L + .4, -.6, 3.2), A(L + .4, m, 5.5), A(-.4, m, 5.5)], BT); h.slope([A(L + .4, D, 3.4), A(-.4, D, 3.4), A(-.4, m, 5.5), A(L + .4, m, 5.5)], BT)
    [h.face(q(*u), q(*v)).poly(P, HV) for u, v, P in (((L, 0), (L, D), [(0, 3.2), (D, 3.3), (m, 5.4)]), ((0, D), (0, 0), [(0, 3.3), (D, 3.2), (D - m, 5.4)]))]; [h.block([q(s + u, m + v) for u, v in ((-.35, -.35), (.35, -.35), (.35, .35), (-.35, .35))], 4.8, 6.3, BL_, BL_) for s in (L * .3, L * .72)]
q = Q((691.6, 980.0), (680.4, 969.4)); L = math.dist((691.6, 980.0), (680.4, 969.4)); M = mur(h, q, 0, L, 1.2, 15, 3.2, 6.9, GRA); h.lid([g.a for g in M], 6.88, FELT, True); [M[0].window(1.6 + i * 2.05, 4.0, 6.2, 1.85, 2, 2, BL_, .06) for i in range(7)]; [g.box(-.05, g.L + .05, 6.7, 6.95, (.055, .06, .065), .1, -.1) for g in M]; bort = h.face((687.0, 979.9), (678.3, 971.7))
bort.rect(.5, 11.4, 0, 2.9, GLASS, .06); [bort.rect(.5 + i * 1.09, .58 + i * 1.09, 0, 2.9, BL_, .08) for i in range(11)]; [h.block([(p[0] - .06, p[1] - .06), (p[0] + .06, p[1] - .06), (p[0] + .06, p[1] + .06), (p[0] - .06, p[1] + .06)], 0, 3.0, HV, HV) for p in ((683.9, 983.2), (675.2, 975.0))]; slut(h)
# ---- lawn and path in front of the school: white rails, handball goals, the dark sign by the bus stop, concrete bin and pillar
HVR = (.56, .57, .57); h = ny('Skolens plæne')
for o, t0, t1 in ((89.6, 11.8, 32), (82.9, 12.1, 36)):
    for i in range(int((t1 - t0) / 2) + 1): boks(h, V(o, -t0 - 2 * i), .07, .07, 0, 1.0, HVR)
    for z in (.55, .95): f = h.face(V(o, -t0), V(o, -t1)); f.box(0, f.L, z, z + .05, HVR, .025, -.025)
for t, o in ((95, -21), (131, -25)):
    a, b_ = V(t - 1.5, o), V(t + 1.5, o)
    for p in (a, b_): [boks(h, p, .08, .08, i * .34, (i + 1) * .34, (.50, .05, .04) if i % 2 else HVR) for i in range(6)]
    f = h.face(a, b_); f.box(0, f.L, 2.0, 2.08, HVR, .04, -.04)
f, g = tavle(h, V(121.6, -7.6), V(123.6, -8.6), .15, 2.0, (.040, .038, .038), .16); [k.label(k.L / 2, z, 1.7, .3, .04, s_, '#e8e8e6') for k in (f, g) for z, s_ in ((1.55, 'Teknisk Gymnasium'), (.95, 'SOSU'), (.45, 'CELF'))]
boks(h, V(94.2, -8.7), .75, .75, 0, 1.9, (.44, .43, .40)); h.block([(V(96.2, -8.4)[0] + .55 * math.cos(i * math.pi / 5), V(96.2, -8.4)[1] + .55 * math.sin(i * math.pi / 5)) for i in range(10)], 0, 1.05, (.25, .24, .22), (.10, .10, .10))
for t, o in ((114.5, -4.7), (120.3, 4.75)): p = V(t, o); boks(h, p, .08, .08, 0, 2.5, HVR); f = h.face(V(t - .32, o), V(t + .32, o)); [k.box(-.02, k.L + .02, 2.3, 2.55, (.62, .40, .02), .06, 0) for k in (f, h.face(V(t + .32, o), V(t - .32, o)))]; f.box(.12, .5, 1.3, 1.75, (.45, .45, .42), .07, -.07)
slut(h)
# ---- the car park at Merkurs Plads: hedge towards the road and a dark pylon
h = ny('Parkeringspladsen ved Merkurs Plads'); H(h, V(14, -8.8), V(39, -8.8), 1.05, 700, GR2, .9); H(h, V(39, -8.8), V(62, -8.8), 1.05, 701, GR2, .9); slut(h)
# ---- no. 74: the gravel car park with boulders, board shed with tiles behind a clipped hedge, plank fences, white sign
h = ny('Vestensborg Alle 74, skure'); q = Q((697.0, 1037.1), (693.3, 1033.3)); L = 5.3; D = 12.2; F = mur(h, q, 0, L, 0, D, 0, 2.35, TRAE); [lamel(g, 0, g.L, 0, 2.35, TRAE, (.12, .095, .065)) for g in F]; E = sadel(h, q, 0, L, 0, D, 2.35, 1.25, (.200, .150, .095), 'd', TRAE, .45, W); slut(h)
h = ny('Vestensborg Alle 74, cykelskur'); q = Q((708.4, 1037.2), (705.5, 1034.3)); F = mur(h, q, 0, 4.1, 0, 4.4, 0, 2.2, TRAE); sadel(h, q, 0, 4.1, 0, 4.4, 2.2, .9, (.200, .150, .095), 'd', TRAE, .35, W); [lamel(g, 0, g.L, 0, 2.2, TRAE, (.12, .095, .065)) for g in F]; slut(h)
h = ny('Vestensborg Alle 74'); H(h, (697.3, 1039.2), (690.4, 1032.6), 1.35, 710, GR2); H(h, (690.4, 1032.6), (697.6, 1025.0), 1.35, 711, GR2)
for a, b_ in (((708.2, 1038.6), (703.2, 1043.6)), ((703.2, 1043.6), (699.4, 1040.0)), ((699.4, 1040.0), (703.6, 1035.8))): f = bar(h, a, b_, .08, 1.75, TRAE); [lamel(k, 0, k.L, 0, 1.75, TRAE, (.12, .095, .065)) for k in (h.face(a, b_), h.face(b_, a))]
f, g = tavle(h, V(161.6, -7.0), V(162.4, -8.0), 0, 3.0, (.66, .66, .64), .12); [k.label(k.L / 2, 2.75, .55, .3, .04, '74', '#55585a') for k in (f, g)]
[sten(h, [V(t, -4.7), V(t + 1.9, -4.7)], 3 + i, .5, c) for i, (t, c) in enumerate(((137.5, (.30, .24, .20)), (142.0, (.36, .31, .26)), (146.6, (.38, .35, .31)), (150.0, (.36, .33, .29)), (153.6, (.37, .32, .26)), (164.6, (.34, .25, .20))))]; sten(h, [V(152.4, -7.2), V(152.0, -11.5)], 2, .35, (.40, .39, .36)); slut(h)
# ---- the yellow and white wing with the glazed gable
BV = (.055, .095, .150); h = ny('Vestensborg Alle 74, hvid gavl'); q = Q((715.2, 1033.0), (712.6, 1018.6)); L = 14.6; D = 42; F = mur(h, q, 0, L, 1.2, D, 0, 5.5, YEL); f, r, b, l = F; E = sadel(h, q, 0, L, 1.2, D, 5.5, 2.8, (.150, .115, .085), 'd', HV, .5, W); f.rect(0, L, 0, 5.5, HV, .015)
f.rect(8.2, 11.0, 0, 5.3, GLASS, .05); [f.rect(8.2 + i * .93, 8.27 + i * .93, 0, 5.3, HV, .07) for i in range(4)]; [f.rect(8.2, 11.0, z, z + .08, HV, .07) for z in (1.8, 3.6)]; [f.window(x, z, z + 1.5, .55, 1, 2, W, .06) for x in (3.0, 4.6) for z in (1.0, 3.6)]; f.box(7.8, 11.4, 5.3, 5.5, HV, .5, 0)
[(g.rect(0, g.L, 4.0, 5.5, HV, .015), [g.window(2.2 + i * 3.35, z, z + 1.35, 1.9, 2, 1, BV, .08) for i in range(12) for z in (.95, 3.85)]) for g in (r, l)]; slut(h)
# ---- SOSU: long wing in yellow brick with a blank gable to the road, and the white three-storey cube with tall windows on a glazed ground floor
h = ny('SOSU, den gule fløj'); q = Q((774.8, 1055.0), (730.5, 1063.3)); L = 45.1; D = 16.6; GT = (.075, .078, .082); F = mur(h, q, 0, L, 0, D, 0, 6.6, GUL); f, r, b, l = F; sadel(h, q, 0, L, 0, D, 6.6, 2.9, GT, 's', GUL, .55, (.12, .11, .10))
for g in (f, b): [(g.window(x, 1.0, 2.55, 2.4, 3, 1, BL_, .07), g.window(x, 4.15, 5.6, 2.4, 3, 1, BL_, .07)) for x in [2.4 + 3.66 * i for i in range(12)]]; g.rect(0, L, 3.25, 3.35, (.20, .14, .07), .02); g.box(-.4, L + .4, 6.25, 6.6, (.16, .13, .10), .5, 0)
[roer(f, x, 6.5) for x in (.4, 22.0, 44.7)]; slut(h)
h = ny('SOSU, den østlige fløj'); q = Q((831.2, 1044.7), (787.1, 1053.0)); F = mur(h, q, 0, 44.9, 0, 17.0, 0, 6.6, GUL); sadel(h, q, 0, 44.9, 0, 17.0, 6.6, 2.9, GT, 's', GUL, .55, (.12, .11, .10)); [g.window(2.4 + 3.66 * i, z, z + 1.45, 2.4, 3, 1, BL_, .07) for g in (F[0], F[2]) for i in range(12) for z in (1.0, 4.15)]; slut(h)
h = ny('SOSU, den hvide bygning'); HD = (.66, .66, .65); C = [(768.0, 1069.1), (771.4, 1086.5), (801.5, 1080.8), (798.2, 1063.5)]; R, F = ring(h, C, 12.5, HD, 3.3); [g.box(-.02, g.L + .02, 12.3, 12.6, (.50, .50, .50), .05, -.2) for g in F]; h.lid(R, 12.4, FELT, True); bund(h, R, 3.3, (.40, .40, .40)); w_ = next(g for g in F if g.n[0] < -.9); n_ = next(g for g in F if g.n[1] > .9)
I = list(Polygon(C).buffer(-1.0, join_style=2).exterior.coords)[:-1]; R2, F2 = ring(h, I, 3.3, (.26, .27, .27)); nn, ww = next(g for g in F2 if g.n[1] > .9), next(g for g in F2 if g.n[0] < -.9)
[(g.rect(a, b_, .1, 3.0, GLASS, .04), [g.rect(a + i * 1.2, a + i * 1.2 + .06, .1, 3.0, BL_, .06) for i in range(int((b_ - a) / 1.2) + 1)]) for g, a, b_ in ((ww, .4, 7.0), (ww, 12.5, 15.0), (nn, 1.0, 26.0))]
def hoej(g, x, w, z0, z1): g.rect(x - w / 2 - .06, x + w / 2 + .06, z0 - .06, z1 + .06, (.14, .15, .16), .03); g.rect(x - w / 2, x + w / 2, z0, z1, GLASS, .05); [g.rect(x - w / 2, x + w / 2, z, z + .07, (.20, .21, .22), .07) for z in (z0 + (z1 - z0) * .36, z0 + (z1 - z0) * .66)]; [g.rect(x + u - .03, x + u + .03, z0, z1, (.20, .21, .22), .065) for u in ([-w / 6, w / 6] if w > 2 else [])]
[hoej(w_, x, w, 4.6, 10.9) for x, w in ((3.6, 3.9), (6.9, .95), (11.4, .95), (13.4, 1.1), (15.9, .9))]; w_.label(9.15, 10.1, 3.2, 1.5, .06, 'SOSU', '#4b4d50'); [hoej(n_, x, w, 4.6 if i % 3 else 6.6, 10.9) for i, (x, w) in enumerate(((2.4, 1.2), (6.0, 2.6), (10.2, 1.0), (14.0, 2.6), (18.6, 1.0), (22.6, 2.6), (27.0, 1.2)))]
z = 6.2; R3, F3 = ring(h, [(774.9, 1055.0), (777.1, 1067.3), (789.3, 1065.0), (787.0, 1053.0), (783.4, 1037.8), (772.0, 1040.2)], z, (.30, .31, .31)); h.lid(R3, z, FELT, True); [g.window((i + .5) * g.L / max(1, int(g.L / 2.4)), k, k + 1.9, 1.9, 2, 1, BL_, .06) for g in F3 for i in range(max(1, int(g.L / 2.4))) for k in (.7, 3.6)]
slut(h)
for i, T in enumerate(([(751.8, 1063.7), (752.2, 1066.1), (744.0, 1067.6), (743.6, 1065.1)], [(736.7, 1066.4), (737.2, 1069.0), (732.8, 1069.7), (732.3, 1067.1)])):
    h = ny('SOSU, cykelhalvtag %d' % (i + 1)); h.block(T, 2.35, 2.5, HV, HV); bund(h, T, 2.35, (.40, .40, .39)); h.parts.append(Polygon(T)); [boks(h, p, .12, .12, 0, 2.35, HV) for p in T]; slut(h)
h = ny('SOSU, forpladsen'); f, g = tavle(h, (739.0, 1095.6), (740.6, 1094.7), 0, 3.1, HD, .22); f, g = (f, g) if f.n[1] < 0 else (g, f); [k.label(k.L / 2, 1.7, .75, 2.3, .03, 'SOSU', '#4b4d50', '', 1) for k in (f, g)]
p = (732.7, 1078.5); boks(h, p, .12, .12, 0, 8.5, HV); f = h.face(p, (p[0] + .9, p[1] - .5)); [f.rect(.06, 1.0, 6.3, 8.2, HD, o) for o in (.01,)]; h.face((p[0] + .9, p[1] - .5), p).rect(0, .95, 6.3, 8.2, HD, .01)
for i in range(3): a = (734.6 - i * 1.2, 1080.7 - i * 2.6); [boks(h, (a[0] + u * .4, a[1] - u * .75), .06, .06, 0, 1.0, (.42, .43, .43)) for u in (0, 1)]; f = h.face(a, (a[0] + .4, a[1] - .75)); f.box(0, f.L, .94, 1.0, (.42, .43, .43), .03, -.03)
H(h, (747.6, 1099.7), (766.5, 1096.2), 1.6, 720, (.062, .062, .028), 1.3); H(h, (766.5, 1096.2), (806.0, 1088.8), 1.6, 721, (.055, .066, .028), 1.3); H(h, (720.9, 1067.4), (713.6, 1058.6), 2.1, 722, GR2, 1.3); H(h, (711.7, 1056.5), (708.4, 1052.4), 2.1, 723, GR2, 1.3); slut(h)
h = ny('SOSU, skur ved Vestensborg Alle'); q = Q((724.0, 1063.5), (718.1, 1057.4)); F = mur(h, q, 0, 8.4, 0, 2.8, 0, 2.4, (.10, .10, .105)); fladt(h, F, 2.45, HV, HV); slut(h)
# ---- Hotel Falster's sign: white board under a small tiled roof
h = ny('Hotel Falsters skilt'); a, b_ = (764.9, 1144.4), (765.5, 1149.6); f, g = tavle(h, a, b_, 1.15, 2.25, HD, .16); [k.label(k.L / 2, 1.7, 4.6, .55, .04, 'HOTEL  //  FALSTER', '#3a3c3e') for k in (f, g)]; [boks(h, f.p(x, 0, -.08)[:2], .16, .16, 0, 2.4, (.16, .12, .08)) for x in (.7, f.L - .7)]
q = Q(a, b_); L = f.L; A = lambda s, d, z: (*q(s, d), z); [h.slope(P, (.200, .125, .075)) for P in ([A(-.3, -.6, 2.35), A(L + .3, -.6, 2.35), A(L + .3, .08, 2.8), A(-.3, .08, 2.8)], [A(L + .3, .76, 2.35), A(-.3, .76, 2.35), A(-.3, .08, 2.8), A(L + .3, .08, 2.8)])]
[K(h, p, .5, r, 730 + i, c) for i, (p, r, c) in enumerate((((760.6, 1143.4), 1.0, (.095, .050, .025)), ((761.5, 1141.4), 1.1, (.085, .055, .028)), ((762.8, 1139.7), .95, GR2), ((765.6, 1137.6), .9, GR3), ((759.7, 1127.0), .85, (.062, .072, .040))))]; slut(h)
h = ny('Hotel Falster, udhus'); q = Q((775.0, 1152.5), (773.7, 1145.1)); F = mur(h, q, 0, 7.5, 0, 9.3, 0, 2.7, (.070, .066, .062)); fladt(h, F, 2.75, (.05, .05, .05)); slut(h)
# ---- the bend and the junction with the ring road: a tall thuja hedge
TH = (.060, .105, .026); h = ny('Thujahæk ved ringvejen'); H(h, (734.0, 1227.4), (727.8, 1214.4), 3.1, 740, TH, 1.8); H(h, (728.1, 1215.3), (723.4, 1199.6), 3.1, 741, (.044, .085, .024), 1.8); slut(h)

# ==== west side
# ---- garages, sheds and carports of Vestensborgparken: light boards and brown tiles
LB, LK = (.40, .36, .28), (.27, .24, .18)
def skur(n, P, e=2.2, r=.8, c=LB, k=LK, axis=None, port=0):
    h = ny(n); P = P if Polygon(P).exterior.is_ccw else P[::-1]; i = 0 if math.dist(P[0], P[1]) >= math.dist(P[1], P[2]) else 1; q = Q(P[i], P[i + 1]); L, D = math.dist(P[i], P[i + 1]), math.dist(P[i + 1], P[(i + 2) % 4]); F = mur(h, q, 0, L, 0, D, 0, e, c); [bord(g, 0, g.L, 0, e, c, k) for g in F]; sadel(h, q, 0, L, 0, D, e, r, BRT, 's', HV, .25, W); [g.rect(0, g.L, 0, e, HV, .035) for g in (F[1], F[3])]
    [f_.rect(x - 1.2, x + 1.2, 0, 2.05, (.33, .27, .19), .05) for f_ in (F[0], F[2]) for x in [L * (j + .5) / port for j in range(port)]]; slut(h)
skur('Vestensborgparken, garager 1', [(573.6, 958.1), (581.4, 950.5), (577.7, 946.7), (569.9, 954.3)], 2.3, 1.1, port=3); skur('Vestensborgparken, garager 2', [(597.9, 972.0), (601.8, 968.2), (590.5, 956.7), (586.6, 960.5)], 2.3, 1.1, port=5)
for i, P in enumerate(([(575.4, 975.8), (573.1, 978.1), (577.4, 982.6), (579.8, 980.3)], [(623.7, 994.2), (620.6, 990.8), (618.2, 993.0), (621.4, 996.4)], [(639.7, 1010.6), (636.5, 1007.2), (634.2, 1009.4), (637.3, 1012.8)], [(655.7, 1026.9), (652.5, 1023.5), (650.2, 1025.7), (653.3, 1029.1)], [(632.4, 1042.8), (630.1, 1045.0), (634.4, 1049.5), (636.8, 1047.3)], [(588.8, 1021.5), (586.4, 1023.8), (590.8, 1028.3), (593.1, 1026.0)], [(604.9, 1037.8), (602.5, 1040.1), (606.9, 1044.6), (609.2, 1042.3)], [(648.1, 1103.4), (650.4, 1105.6), (653.7, 1102.4), (651.5, 1100.1)], [(689.6, 1061.5), (687.2, 1063.8), (691.0, 1067.6), (693.3, 1065.4)])): skur('Vestensborgparken, skur %d' % (i + 1), P, 2.0, .75)
h = ny('Vestensborgparken, carporte'); q = Q((668.1, 1082.3), (683.7, 1067.5)); L = 21.5; D = 5.2; W5 = L / 5; q_ = lambda s, d: q(s, d - D); q = q_ if Polygon([(683.7, 1067.5), (668.1, 1082.3), (671.8, 1086.1), (687.4, 1071.3)]).contains(Point(q_(5, 1))) else q
[sadel(h, q, i * W5, (i + 1) * W5, 0, D, 2.15, .95, BRT, 'd', HV, .08, W) for i in range(5)]; [h.block([q(a, d), q(a + .12, d), q(a + .12, d + .12), q(a, d + .12)], 0, 2.15, LB, LB) for i in range(6) for a in (min(i * W5, L - .12),) for d in (.05, D - .17)]; [bord(k, 0, k.L, 0, 2.15, LB, LK) for a, b_ in ((q(L, 0), q(L, D)), (q(0, D), q(0, 0)), (q(L, D), q(0, D)), (q(0, D), q(L, D))) for k in (h.face(a, b_),)]; h.parts.append(Polygon([q(0, 0), q(L, 0), q(L, D), q(0, D)])); slut(h)
# ---- the row houses: yellow brick, brown tiled roofs, small white windows
def raekke(n, a, b_, D, e=2.55, r=3.3):
    h = ny('Vestensborgparken, række %d' % n); q = Q(a, b_); L = math.dist(a, b_); F = mur(h, q, 0, L, 0, D, 0, e, YEL); E = sadel(h, q, 0, L, 0, D, e, r, (.110, .068, .050), 's', YEL, .35, (.30, .27, .22)); k = max(1, round(L / 6.4)); u = L / k
    for g in (F[0], F[2]):
        for i in range(k): x = i * u; doer(g, x + 1.2, 0, 2.1, .95, W, .04, True); [g.window(x + v, 1.1, 2.1, w, n_, 1, W, .08) for v, w, n_ in ((2.75, .9, 1), (4.7, 1.5, 2))]; g.box(x + .3, x + 5.9, 2.3, 2.42, (.35, .33, .28), .06, 0)
    [(g.window(D / 2, 3.2, 4.2, 1.1, 2, 1, W, .08), g.window(D * .3, 1.0, 2.1, 1.1, 2, 1, W, .08)) for g in (F[1], F[3])]; slut(h)
raekke(1, (624.6, 997.0), (593.1, 1027.7), 9.0); raekke(2, (640.7, 1013.5), (609.2, 1044.2), 9.0); raekke(3, (656.4, 1029.3), (636.5, 1048.8), 9.4); raekke(4, (677.5, 1049.1), (656.6, 1069.5), 8.1); raekke(5, (594.2, 990.8), (586.3, 998.5), 10.0)
raekke(6, (629.2, 1074.9), (609.4, 1074.7), 8.4); raekke(7, (653.8, 1099.8), (629.2, 1074.9), 9.6); raekke(8, (609.4, 1074.7), (589.9, 1055.0), 9.4); raekke(9, (565.4, 1030.4), (566.0, 995.9), 8.8); raekke(10, (566.0, 995.9), (579.9, 982.4), 9.2); raekke(11, (583.7, 1048.9), (565.4, 1030.4), 9.4)
# ---- the high mixed hedge with red-leaved shrubs along Vestensborgparken, the transformer box, benches and signs
h = ny('Vestensborgparken, hæk'); HH = (.036, .062, .020); [H(h, V(t, 6.3), V(min(t + 16.6, 160.2), 6.3), 2.7, 750 + i, HH, 1.9) for i, t in enumerate([77.4 + 16.6 * i for i in range(5)])]; R_ = random.Random(4); [K(h, V(t + R_.uniform(-1, 1), 7.6 + R_.uniform(-.4, .7)), 2.7 + R_.uniform(-.2, .5), R_.uniform(1.0, 1.5), 760 + i, (BLOD, GR2, BLOD, (.075, .078, .026), (.060, .024, .030))[R_.randrange(5)]) for i, t in enumerate(range(80, 159, 5))]; slut(h)
h = ny('Vestensborgparken, buske'); [K(h, V(t, 7.2), 1.6, 1.7, 780 + i, c) for i, (t, c) in enumerate(((70.2, GR2), (72.6, (.050, .046, .026))))]; [K(h, V(56.8 + i * 1.7, 7.0 + (i % 3) * .4), .55, .75, 784 + i, (GR2, (.070, .080, .026), GR1)[i % 3]) for i in range(7)]; H(h, V(50.0, 7.2), V(26, 7.2), 1.1, 792, (.052, .076, .026), 1.3); [K(h, V(t, 8.3), .6, .85, 793 + i, GR3) for i, t in enumerate((160.6, 163.9))]; H(h, V(173.2, 7.6), V(181.0, 7.8), 2.4, 796, (.050, .080, .026), 2.0); slut(h)
h = ny('Transformerskab'); a, b_ = V(74.0, 6.0), V(77.0, 6.0); P = [a, b_, V(77.0, 7.9), V(74.0, 7.9)]; R, F = ring(h, P, 1.75, (.060, .062, .050)); [bord(g, 0, g.L, .2, 1.75, (.062, .064, .052), (.030, .031, .026), .17) for g in F]; flat(h, R, 1.75, .08, .12, (.10, .055, .040)); slut(h)
h = ny('Vestensborgparken, indkørsel')
for t0, o in ((161.4, 6.0), (56.0, 6.0)):
    f = h.face(V(t0, o), V(t0 + 1.8, o)); f.box(0, 1.8, .42, .48, (.20, .15, .10), .2, -.2); [k.box(0, 1.8, z, z + .12, (.20, .15, .10), .22, .18) for k in (h.face(V(t0 + 1.8, o), V(t0, o)),) for z in (.62, .82)]; [f.box(x, x + .08, 0, .45, BL_, .2, -.2) for x in (.15, 1.55)]
f, g = tavle(h, V(164.0, 6.4), V(165.4, 6.4), .75, 1.35, (.045, .075, .150), .06); [k.label(k.L / 2, 1.05, 1.35, .22, .04, 'Vestensborgparken', '#f0f0ee') for k in (f, g)]; [boks(h, V(t, 6.4), .06, .06, 0, 1.4, (.42, .43, .43)) for t in (164.0, 165.4)]; tavle(h, V(172.6, 5.6), V(173.5, 5.6), .5, 1.4, HV, .06)
p = V(143.5, 4.6); boks(h, p, .07, .07, 0, 2.3, HVR); slut(h)
# ---- the red bin sheds and the low hedge in front of no. 215's car park
BR_, BRK = (.200, .035, .026), (.130, .022, .018); h = ny('Vestensborg Alle 215, affaldsskur'); P = [(719.0, 1099.7), (717.9, 1096.7), (712.4, 1098.7), (713.5, 1101.7)]; R, F = ring(h, P, 2.15, BR_); [bord(g, 0, g.L, 0, 2.15, BR_, BRK) for g in F]; flat(h, R, 2.15, .15, .2, HV); slut(h)
h = ny('Vestensborg Alle 215, cykelskur'); q = Q((720.5, 1102.0), (722.0, 1106.0)); F = mur(h, q, 0, 4.2, 0, 6.0, 0, 2.05, BR_); [bord(g, 0, g.L, 0, 2.05, BR_, BRK) for g in F]; sadel(h, q, 0, 4.2, 0, 6.0, 2.05, .95, (.190, .080, .045), 'd', BR_, .3, W); F[0].rect(1.2, 3.0, 0, 1.95, BRK, .05); slut(h)
h = ny('Vestensborg Alle 215, hæk'); H(h, (701.6, 1065.6), (719.2, 1088.4), 1.3, 800, (.050, .066, .028), 1.2); [K(h, p, .9 + .2 * (i % 2), 1.2 + .15 * (i % 3), 801 + i, (GR2, GR3, (.060, .072, .026))[i % 3]) for i, p in enumerate(((695.6, 1060.2), (697.0, 1062.4), (698.2, 1064.4), (699.6, 1066.2), (700.8, 1068.2)))]; f = h.face((697.0, 1060.6), (698.0, 1061.8)); f.box(0, 1.5, 0, 1.15, (.085, .100, .085), .25, -.25); slut(h)
# ---- no. 215: the long two-storey house, tan plaster with a pair of small windows and a tall one per room, red-brick ends, open stair at the south end
TAN, RM = (.330, .270, .185), (.15, .045, .030); h = ny('Vestensborg Alle 215'); q = Q((725.3, 1107.7), (741.7, 1153.7)); L = 48.84; D = 15.2; E_ = 5.35; X0 = 4.7
F = [h.face(q(X0, 0), q(L, 0)), h.face(q(L, 0), q(L, D)), h.face(q(L, D), q(0, D)), h.face(q(0, D), q(0, 4.5)), h.face(q(0, 4.5), q(X0, 4.5)), h.face(q(X0, 4.5), q(X0, 0))]; f, n, b, s_, i1, i2 = F; [g.rect(0, g.L, 0, E_, c) for g, c in zip(F, (TAN, RED, TAN, RED, RED, RED))]; h.parts.append(Polygon([q(0, 0), q(L, 0), q(L, D), q(0, D)])); f = h.face(q(0, 0), q(L, 0))
bk = h.face(q(L, D), q(0, D)); f.box(X0, L, 0, .25, (.20, .18, .15), .03, 0); f.box(-.3, L + .3, E_ - .2, E_, (.38, .38, .37), .5, .4)
for k in range(9):
    for g, x0 in ((f, 8.55 + 4.77 * k), (bk, 4.0 + 4.77 * k)):
        for z in (0, 2.95):
            g.window(x0, .4 + z, 1.98 + z, .98, 1, 2, RM, .08); [g.window(x0 - u, 1.15 + z, 1.83 + z, .62, 1, 1, (.38, .38, .36), .07) for u in (1.35, 2.7) if x0 - u > .5]
[roer(f, x, E_ - .1, (.40, .41, .42)) for x in (X0 + .1, 24.1, 43.5)]; n.rect(6.5, 8.4, .1, 2.3, (.10, .035, .028), .04); [n.rect(6.6 + i * .3, 6.64 + i * .3, .1, 2.3, BL_, .07) for i in range(6)]
[h.block([q(a, d), q(a + .9, d), q(a + .9, d + .9), q(a, d + .9)], 0, E_, RED, RED) for a, d in ((0, 0),)]; G_ = [q(0, 0), q(X0, 0), q(X0, 4.5), q(0, 4.5)]; h.block(G_, 2.7, 2.95, (.36, .35, .33), (.30, .29, .27)); bund(h, G_, 2.7, (.34, .33, .31)); bund(h, G_, E_ - .02, (.30, .16, .10)); [railing(h, q(*a), q(*b_), 2.95, 3.95, (.30, .31, .32), .16) for a, b_ in (((.9, .1), (X0, .1)), ((.1, 4.4), (.1, .9)))]
[i1.rect(x - .5, x + .5, z, z + 2.1, HV, .04) for x in (1.2, 3.4) for z in (.1, 2.95)]; [h.block([q(3.4, -1.9 + i * .28 + 1.6), q(4.6, -1.9 + i * .28 + 1.6), q(4.6, -1.62 + i * .28 + 1.6), q(3.4, -1.62 + i * .28 + 1.6)], .19 * i, .19 * (i + 1), (.33, .32, .30), (.38, .37, .35)) for i in range(14)]
valm(h, q, 0, L, 0, D, E_, 2.9, (.300, .092, .040), .5); [h.block([(c[0] + .28 * math.cos(i * math.pi / 4), c[1] + .28 * math.sin(i * math.pi / 4)) for i in range(8)], 6.4, 8.05, (.40, .41, .42), (.48, .49, .50)) for c in [q(x, 6.6 + u) for x in (13, 27, 40) for u in (0, 1.0)]]
c = q(L - .3, D - .6); boks(h, c, .08, .08, E_, E_ + 1.0, BL_); boks(h, c, .75, .12, E_ + .5, E_ + 1.25, (.05, .05, .055))
[H(h, h_a, h_b, z, 810 + i, c_, 1.7) for i, (h_a, h_b, z, c_) in enumerate(((q(9.5, -4.4), q(20, -4.4), 1.15, (.052, .070, .028)), (q(20, -4.4), q(33, -4.4), 1.3, (.056, .066, .030)), (q(33, -4.4), q(47.8, -4.4), 1.25, (.044, .074, .024)), (q(L + .6, -3.4), q(L + 3.3, .8), 1.1, GR3), (q(L + 3.3, .8), q(L + 3.6, 11.5), 1.2, GR2)))]
[K(h, q(s, -4.2 + (i % 2) * .7), .45, .75, 816 + i, (GR2, (.075, .072, .030), GR3)[i % 3]) for i, s in enumerate((5.9, 7.2, 8.6, 14, 18.5, 23, 28, 35, 41))]; slut(h)
# ---- the three blocks of flats: pale brown brick, four storeys, each in two shifted halves with a black stairwell between them, low board sheds in front
BB, VR = B(.330, .252, .155), (.045, .045, .048)
def blok(nr, R8):
    h = ny('Vestensborg Alle %d' % nr); R8 = R8 if Polygon(R8).exterior.is_ccw else R8[::-1]; i0 = max(range(8), key=lambda i: math.dist(R8[i], R8[(i + 1) % 8]) if h.face(R8[i], R8[(i + 1) % 8]).n[0] > .8 else 0); R = R8[i0:] + R8[:i0]; F = [h.face(R[i], R[(i + 1) % 8]) for i in range(8)]; h.parts.append(Polygon(R))
    return h, R, F
def felter(g, hi, cols):                                                   # window columns: (place along the wall as a share, width)
    [g.window(g.L * u, z, z + 1.75, w, 2 if w > 1.2 else 1, 1, VR, .08) for u, w in cols for z in ((1.35, 4.35, 7.15, 9.95) if hi else (1.35, 4.35, 7.15, 9.75))]
for nr, R8 in ((219, [(667.0, 1145.1), (662.0, 1129.5), (647.2, 1134.1), (648.5, 1138.2), (636.7, 1142.0), (641.6, 1157.5), (658.4, 1152.2), (657.1, 1148.2)]), (221, [(661.1, 1194.9), (676.8, 1189.9), (672.1, 1175.3), (667.9, 1176.6), (664.1, 1164.8), (648.6, 1169.8), (653.9, 1186.4), (657.9, 1185.2)]), (223, [(674.8, 1233.9), (690.6, 1228.9), (685.8, 1214.3), (681.7, 1215.6), (677.9, 1203.8), (662.3, 1208.8), (667.7, 1225.4), (671.7, 1224.2)])):
    h, R, F = blok(nr, R8); po = Polygon(R)
    X_ = [R[i] for i in range(8)]; conc = [i for i in range(8) if (lambda a, p, b_: (p[0] - a[0]) * (b_[1] - p[1]) - (p[1] - a[1]) * (b_[0] - p[0]) < 0)(X_[i - 1], X_[i], X_[(i + 1) % 8])]; c0, c1 = conc[0], conc[1]            # the two inner corners split the block in halves
    A_, B_ = [X_[(c0 + k) % 8] for k in range(5)], [X_[(c1 + k) % 8] for k in range(5)]
    halves = sorted((A_, B_), key=lambda P: -max(p[1] for p in P))
    for P, z in ((halves[0], 13.2), (halves[1], 12.4)): S_, FF = ring(h, P, z, BB); h.lid(S_, z - .05, FELT, True); [g.box(-.03, g.L + .03, z - .14, z + .06, (.10, .10, .10), .06, -.2) for g in FF]
    for g in F:
        up = g.p(g.L / 2, 0, -1); hi = Polygon(halves[0]).buffer(.05).contains(Point(up[:2]))
        if g.L > 13: felter(g, hi, ((.16, 1.6), (.36, 1.6), (.56, 1.6), (.80, 2.5)) if abs(g.n[0]) > .8 else ((.14, 1.0), (.40, 1.5), (.66, 1.5), (.88, 1.0)))
        elif g.L > 10: felter(g, hi, ((.34, 1.6), (.72, .95)))
        else: g.rect(.1, g.L - .1, 0, 12.0, (.036, .036, .038), .03); [g.window(g.L / 2, z, z + 2.0, g.L * .55, 2, 1, VR, .07) for z in (.2, 3.7, 6.5, 9.3)]
    slut(h)
GT_, GK_ = (.215, .205, .185), (.130, .124, .112)
for i, P in enumerate(([(669.1, 1149.2), (682.7, 1164.9), (685.6, 1162.4), (672.1, 1146.7)], [(682.6, 1186.6), (677.4, 1170.8), (680.9, 1169.7), (686.1, 1185.5)], [(685.2, 1207.3), (681.1, 1195.3), (684.7, 1194.1), (688.8, 1206.1)])):
    h = ny('Depotrum %d ved blokkene' % (i + 1)); R, F = ring(h, P, 3.1, GT_); [bord(g, 0, g.L, 0, 3.1, GT_, GK_, .15) for g in F]; h.lid(R, 3.1, FELT, True); g = max((g for g in F if g.n[0] > .5), key=lambda g: g.L); k = int(g.L / 2.4); [g.rect((j + .5) * g.L / k - .45, (j + .5) * g.L / k + .45, .05, 2.15, (.050, .050, .052), .05) for j in range(k)]; slut(h)
h = ny('Affaldscontainere ved blokkene'); f = h.face((687.6, 1169.2), (691.6, 1182.2))
for i in range(7): P = [f.p(i * 1.9 + a, 0, o)[:2] for a, o in ((0, .7), (1.7, .7), (1.7, -.7), (0, -.7))]; h.block(P, 0, 1.45, (.060, .050, .044), (.075, .062, .054)); h.parts.append(Polygon(P).buffer(.12))
slut(h)
h = ny('Boligblokkene, skilt og roser'); f, g = tavle(h, (698.6, 1188.4), (700.0, 1187.9), .1, 1.9, (.190, .195, .165), .14); [k.label(k.L / 2, 1.55, .7, .28, .03, '219-223', '#f0f0ee') for k in (f, g)]
[H(h, a, b_, 1.8, 830 + i, (.070, .066, .030), 2.2) for i, (a, b_) in enumerate((((712.4, 1218.0), (715.8, 1227.2)), ((715.6, 1226.6), (718.8, 1235.2))))]; slut(h)

OSM = (391532175, 615804393, 615808508, 615808361, 615806142, 615804766, 615806708, 615806167, 615807957, 615806905, 391532173, 391532183, 391532186, 391532187, 391532189, 391532172, 391532177, 391532170, 615806087, 615807573, 387170459, 1169131115, 1169131116, 1169131117, 1591852447, 1591852448, 1591852449,
       553474311, 953048640, 615806079, 615807385, 387170460, 387170458, 615804345, 615804400, 615807346, 615808328)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
FLI, SF, KL, GRUS, ASF_ = (126, 121, 114), (104, 101, 97), (128, 116, 108), (134, 126, 114), (74, 74, 77)
YARDS = [([V(86.2, -7.0), V(86.2, -36)], 6.2, KL), ([V(78.4, -8.6), V(78.4, -26)], 7.8, ASF_), ([V(164.4, -7.0), (709.4, 1034.6)], 1.8, FLI)]
LANES = []
bn = lambda t0, t1, a, b: Polygon([V(t0, a), V(t1, a), V(t1, b), V(t0, b)]); GR_ = (138, 134, 127)
PAVED = [(bn(16, 214, -5.3, -7.0), GR_), (bn(129, 152.2, -4.3, -21), GRUS), (bn(118.6, 122.0, 3.9, 5.2), GR_), (Polygon([(720.6, 1089.6), (724.6, 1096.8), (729.8, 1106.4), (721.8, 1109.0), (719.6, 1101.8), (712.4, 1096.4), (702.0, 1080.4), (695.5, 1070.5), (700.4, 1066.8)]), (112, 109, 105)),
         (Polygon([(684.6, 1165.0), (688.6, 1172.5), (699.0, 1201.0), (704.5, 1216.0), (707.0, 1230.0), (692.5, 1234.0), (690.0, 1212.0), (684.8, 1192.0), (687.5, 1184.0), (682.6, 1168.8)]), (112, 108, 106))]
LAWNS = [bn(a, b, -3.9, -5.3) for a, b in ((16, 129), (152.2, 214))] + [bn(a, b, -7.0, -d) for a, b, d in ((63, 74, 8.4), (90, 128.6, 16), (152.4, 163.2, 9), (165.8, 178, 9.6))] + [bn(a, b, 3.9, 8.6) for a, b in ((8, 48.5), (57.5, 118.4), (122.2, 159.6), (171.6, 205))]
LAWNS += [Polygon([(733.5, 1100.0), (729.8, 1106.8), (746.0, 1153.0), (749.5, 1151.6), (749.0, 1140.0), (736.5, 1108.0)])]
R_ = random.Random(9); NYTRAE = [(*(round(v, 1) for v in V(t, o)), s) for t, o, s in ((94.0, -11.0, .95), (110.9, -14.6, .62), (102.4, -15.4, .85), (100.3, -13.6, .8), (127.0, -14.4, .95), (112, -16.5, .9), (143, -31, .8), (138, -26, .85), (8.0, 11.5, .8))]
NYTRAE += [(x, y, s) for x, y, s in ((745.6, 1095.4, .72), (738.3, 1083.8, .72), (730.9, 1074.6, .72), (706.6, 1044.6, .6), (713.0, 1003.4, .85), (707.5, 1000.6, .9), (718.5, 1005.6, .8), (760.2, 1134.9, .95), (765.6, 1130.0, 1.0), (758.6, 1131.0, .8), (755.6, 1123.0, 1.0), (760.0, 1118.6, 1.05), (766.4, 1122.4, 1.0), (764.4, 1112.0, .95), (771.6, 1127.0, 1.0), (772.6, 1117.0, .95),
           (734.6, 1157.4, .62), (725.5, 1164.6, .8), (719.6, 1166.8, .75), (722.6, 1184.0, 1.05), (727.8, 1182.0, 1.15), (733.6, 1180.0, 1.1), (739.2, 1177.4, 1.15), (745.0, 1175.2, 1.05), (757.6, 1171.6, 1.0), (721.6, 1190.6, .95), (727.0, 1192.6, 1.1), (735.0, 1188.0, 1.15), (743.0, 1186.0, 1.1), (730.0, 1206.0, 1.05), (742.0, 1196.0, 1.1), (736.5, 1220.0, 1.0))]
