# Oesterbrogade from no. 111/114 to the crossing with Peter Freuchensvej and Groenlandsvej: the row of eight brick double houses nos. 111-141 on the north side, nos. 114-128 on the south side.
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Seen: all fronts and the gables towards gaps. Guessed: all backs, rear wings, sheds and the yards behind the houses. The planted narrowings of the carriageway are not modelled.
import math
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
import gadehuse as G
import oesterbrogade4 as O4
from oesterbrogade5 import *
from oesterbrogade5 import RO, GRB, GRM
K0 = len(O4.HOUSES)                 # the helpers put new houses in oesterbrogade4's list; ours are cut out at the end
LN = LineString([(1134.2, -805.3), (1142.5, -807.7), (1156.3, -811.7), (1218.4, -829.5), (1225.0, -831.5), (1296.8, -850.7), (1303.8, -851.7), (1390.6, -864.6), (1451.7, -873.7), (1482.9, -878.4)])
def P(s, d):
    a, b = LN.interpolate(max(0, s - 1.5)), LN.interpolate(s + 1.5); p = LN.interpolate(s); L = math.dist((a.x, a.y), (b.x, b.y)); return (p.x - (b.y - a.y) / L * d, p.y + (b.x - a.x) / L * d)
def X(x, d):                        # the point d metres north of the centre line at map x
    lo, hi = 0, LN.length
    for _ in range(40):
        m = (lo + hi) / 2; lo, hi = (m, hi) if LN.interpolate(m).x < x else (lo, m)
    return P(lo, d)
def naal(n, p, z, w, c, seed, spids=1.0, etager=9):                              # evergreen tree with ragged tiers; spids: 1 = cone, lower = broader and rounder
    import random; R_ = random.Random(seed); h = ny(n); m = 13; K = []
    for e in range(etager * 2):
        t = e / (etager * 2 - 1); r_ = w / 2 * (max(.03, 1 - t) ** spids) * (min(1, .72 + t * 3)) * (1.0 if e % 2 == 0 else .76); zz = .25 + (z - .25) * min(1, t + (.018 if e % 2 else 0)); K.append([(p[0] + r_ * k * math.cos(2 * math.pi * (j + .5 * (e % 4 > 1)) / m), p[1] + r_ * k * math.sin(2 * math.pi * (j + .5 * (e % 4 > 1)) / m), zz + R_.uniform(-.1, .1)) for j in range(m) for k in (R_.uniform(.82, 1.14),)])
    for e, (g, d) in enumerate(zip(K, K[1:])):
        for j in range(m): q_ = R_.uniform(.7, 1.3) * (.8 if e % 2 else 1.05); h.quad([g[j], g[(j + 1) % m], d[(j + 1) % m], d[j]], tuple(q_ * v for v in c))
    for _ in range(int(55 * w * z)):
        a, t = R_.uniform(0, 2 * math.pi), R_.random() ** 1.5; r_ = w / 2 * (max(.03, 1 - t) ** spids) * min(1, .72 + t * 3) * R_.uniform(.9, 1.12); x, y, zz = p[0] + r_ * math.cos(a), p[1] + r_ * math.sin(a), .25 + (z - .25) * t; d = R_.uniform(.10, .2); q_ = R_.choice((.5, .8, 1.25, 1.6)); u, v = math.sin(a), math.cos(a)
        Z_ = [(x - d * u, y + d * v, zz), (x + .06 * v, y + .06 * u, zz - d * 1.3), (x + d * u, y - d * v, zz), (x - .04 * v, y - .04 * u, zz + d * 1.3)]; col = tuple(q_ * k for k in c); h.quad(Z_, col); h.quad(Z_[::-1], col)
    ror(h, p, .16, 0, .6, (.10, .075, .055), 6); h.parts = [Point(p).buffer(min(.9, w * .3))]; slut(h)
def hx(n, x0, x1, d, *a, **k): hk(N + n, X(x0, d), X(x1, d), *a, **k)
SID, SLT = (.115, .115, .12), (.050, .040, .046)

# ================= north side: double houses, two storeys in the middle under a flat gable, low wings with the doors
WH2, WSM, DRK = (W, 2, 1, 2, 2), (W, 4, 2, 4, 3), (SLT, 1, 1, 1, 2)
TGL = (.285, .098, .046)
def tvilling(nr, A, Z, c, typ, fr, dc, roof=TGL, D=9.1, kld=True):                 # typ 's': steep saddle roof with brick gables; 'm': tile-hung wings, gables; 'h': tile-hung wings, hipped roof
    h = ny(N + nr); q = Q(A, Z); L = math.dist(A, Z); m = L / 2 + .1; w2 = 3.8 if typ == 's' else 4.4; m0, m1 = m - w2, m + w2; S = .4; st = 1.72 if typ == 's' else 1.86; q2 = lambda s, d: q(s, d + S); D2 = D - S; e = 4.5 if typ == 's' else 4.75
    F = mur(h, q2, 0, L, 0, D2, 0, e, c); f, r, b, l = F; h.parts = [Polygon([q(0, .3), q(L, .3), q(L, D), q(0, D)])]
    if typ == 's': sadel(h, q2, 0, L, 0, D2, e, 4.4, roof, 's', c, .1); top = 8.9
    elif typ == 'm': mans(h, q2, 0, L, D2, e, 6.85, .5, 9.5, RT, roof, c, 0, .12); top = 9.5
    else:
        [g.rect(0, g.L, e, 6.75, c) for g in (r, b, l)]; top = 9.6
        for x0, x1 in ((-.1, m0), (m1, L + .1)): h.slope([(*q2(x0, -.12), e - .05), (*q2(x1, -.12), e - .05), (*q2(x1, .4), 6.8), (*q2(x0, .4), 6.8)], RT)
        for x, k in ((-.02, 1), (L + .02, -1)): g = h.face(q2(x, .9), q2(x, 0)) if k > 0 else h.face(q2(x, 0), q2(x, .9)); g.poly([(0, e), (.9, e), (.5, 6.8), (0, 6.8)] if k > 0 else [(0, e), (.9, e), (.9, 6.8), (.4, 6.8)], c)
        valm(h, q2, 0, L, .25, D2, 6.75, top - 6.75, roof, .2)
    t = frontgavl(h, q, m0, m1, 0, 5.0 if typ != 's' else 4.4, 6.75, 1.4, c, roof)[0]; w = 2 * w2; stk(t, 0, w, 6.78, DB, .26)
    for i in range(26): u = (i + .5) / 26; z = 6.75 + 1.4 * (1 - abs(1 - 2 * u)); t.box(w * u - .08, w * u + .07, z - .32, z - .13, DB, .1, 0)
    [t.poly(Z_, (.33, .34, .345), .24) for Z_ in ([(-.22, 6.62), (w2, 8.08), (w2, 8.2), (-.22, 6.76)], [(w2, 8.08), (w + .22, 6.62), (w + .22, 6.76), (w2, 8.2)])]
    for i in range(4):
        x = w2 + (i - 1.5) * st; k, a1, a2, b1, b2 = fr[i // 2]; t.window(x, 4.85, 5.95, 1.0, a1, a2, k, .08); t.window(x, 2.2, 3.7, 1.02, b1, b2, k, .08); [t.box(x - .58, x + .58, z - .13, z, SID, .1, 0) for z in (4.85, 2.2)]
        if kld: t.window(x, .4, .9, .9, 2, 1, W, .07)
    for x, k, s in ((1.3, fr[0], 0), (L - 1.3, fr[1], 1)):
        doer(f, x, .6, 2.65, .95, dc[s], .05, True); f.window(x, 3.0, 3.6, .9, 2 if k[1] > 1 else 1, 1, k[0], .07); f.box(x - .52, x + .52, 2.88, 3.0, SID, .08, 0); G.trappe(h, f, x, 1.5, .6, 3, (.34, .335, .32), .3); [f.box(a_, a_ + .3, e - .25, e - .02, DB, .1, 0) for a_ in ((0, m0 - .3) if s == 0 else (m1, L - .3))]
    for g, k in ((r, 1), (l, -1)): g.window(D2 * .5, 4.9, 6.0, .85, 2, 1, W); [g.window(x, 2.5, 3.2, .4, 1, 1, W, .06) for x in (D2 * .42, D2 * .52)]; g.window(D2 * .62, .35, .8, .7, 1, 1, W, .06)
    bagside(b, 2.1, 3.5); [b.window(x, 4.75 if typ == 's' else 4.9, 5.9, 1.0, 2, 1, W) for x in ((3.2, L - 3.2) if typ != 's' else ())]; sokkel(F + [t], .4, (.35, .345, .33)); [roer(f, x, e - .1, (.42, .43, .43)) for x in (.1, L - .1)]; [t.box(x, x + .08, 0, 6.6, (.42, .43, .43), .1, .02) for x in (.05, w - .13)]
    [skorst(h, f, x, D2 / 2, top - 1.2, top + .75, SK_, .62) for x in ((L * .22, L * .78) if typ != 'h' else (L * .8,))]
    return h, q, L, f, t
R4, R5, BRD = B(.40, .165, .090), B(.35, .130, .080), (.085, .050, .035)
h, q, L, f, t = tvilling('111-113', (1351.8, -846.0), (1365.1, -848.1), R2, 'h', (WH2, WH2), (W, W))
F3 = mur(h, q, -2.9, 0, 3.4, 8.2, 0, 3.45, R2); fladt(h, F3, 3.5, (.10, .09, .085), DG); F3[0].window(1.6, 2.2, 3.2, 1.0, 2, 1, W, .08); F3[0].window(1.5, .5, 1.0, 1.7, 2, 1, W, .07)
cp = [(1343.9, -838.2), (1349.4, -839.1), (1350.3, -833.1), (1344.8, -832.2)]; h.lid(cp, 2.35, DG, True); h.quad([(*p, 2.2) for p in cp[::-1]], (.20, .17, .14)); [h.face(u, v).box(0, math.dist(u, v), 2.12, 2.38, (.14, .12, .10), .05, -.05) for u, v in zip(cp, cp[1:] + cp[:1])]
for u, v in ((cp[2], cp[3]), (cp[3], cp[2]), (cp[3], cp[0]), (cp[0], cp[3])): h.face(u, v).rect(0, math.dist(u, v), 0, 2.15, (.13, .09, .065))
[ror(h, p, .07, 0, 2.2, (.16, .13, .10), 6) for p in (cp[0], cp[1], (1346.7, -838.6))]; h.parts += [LineString([cp[2], cp[3], cp[0]]).buffer(.12)]; slut(h)
for a in (('115-117', (1369.0, -849.0), (1380.9, -850.8), R4, 's', (DRK, DRK), (BRD, BRD)), ('119-121', (1384.4, -851.4), (1397.8, -853.4), R1, 'm', (WSM, WH2), (W, W), TGL), ('123-125', (1401.5, -854.1), (1413.3, -855.9), R4, 's', (WSM, DRK), (W, BRD)),
          ('127-129', (1417.1, -856.2), (1429.0, -858.1), R1, 's', (WSM, WSM), (W, W)), ('131-133', (1432.7, -858.6), (1444.6, -860.4), R5, 's', (WH2, WH2), (W, W), TGL, 9.1, False), ('135-137', (1448.4, -861.0), (1460.3, -862.7), R1, 's', (WH2, WSM), (W, W)), ('139-141', (1463.6, -863.3), (1475.2, -865.0), R5, 's', (WH2, WH2), (W, W))):
    h, q, L, f, t = tvilling(*a)
    if a[0] == '131-133':                                                      # big openings in the basement
        t.rect(.25, 3.35, .1, 1.95, (.36, .35, .33), .03); t.rect(.4, 2.3, .2, 1.8, GLASS, .05); t.rect(2.4, 3.2, .15, 1.8, (.20, .11, .05), .05); t.box(0, 7.6, 1.95, 2.1, (.36, .35, .33), .06, 0); [t.window(x, .65, 1.75, 1.25, 1, 1, W, .1) for x in (4.75, 6.5)]
        F3 = mur(h, q, 6.2, 11.2, 9.1, 15.0, 0, 2.7, R5); fladt(h, F3, 2.7, SID, DG); F4 = mur(h, q, 6.6, 11.4, 15.0, 22.8, 0, 2.4, (.42, .41, .38)); fladt(h, F4, 2.4, SID, DG)
    if a[0] == '139-141': f.rect(L - 2.05, L - .55, .65, 2.65, W, .06); f.rect(L - 1.95, L - 1.35, .8, 2.5, (.40, .43, .44), .08); f.rect(L - 1.25, L - .65, .8, 2.5, (.40, .43, .44), .08)
    slut(h)
h = ny(N + '115, garagen'); q = Q((1365.9, -835.0), (1372.6, -835.9)); q = Q((1365.4, -833.8), (1372.3, -835.0)); FB = mur(h, q, 0, 7.0, 0, 7.8, 0, 2.5, R4); fladt(h, FB, 2.55, (.09, .10, .12), DG); FB[0].rect(.4, 3.1, .05, 2.05, W, .04); FB[0].rect(3.7, 6.5, .05, 2.05, W, .04); slut(h)

# ================= south side (x runs from the east end of each front)
# ---- no. 114: low grey cottage right behind the pavement, dark corrugated roof
G4 = (.27, .275, .285); h, q, L, F = hus(N + '114', (1335.5, -863.5), (1326.7, -862.1), 9.0, 2.6, G4); f, r, b, l = F; CR = (.060, .066, .072); sadel(h, q, 0, L, 0, 9.0, 2.6, 3.6, CR, 's', G4, .12); f.box(-.1, L + .1, 2.5, 2.62, (.10, .10, .105), .16, .06)
[(f.rect(x - .82, x + .82, 1.0, 2.42, W, .03), f.window(x, 1.08, 2.32, 1.42, 4, 2, W, .09, .05)) for x in (1.85, 5.0)]; f.rect(6.55, 7.72, .15, 2.45, W, .03); doer(f, 7.13, .2, 2.35, .92, W, .06); [f.rect(7.13 + s * .13 - .11, 7.13 + s * .13 + .11, z, z + .32, GLASS, .1) for s in (-1, 1) for z in (1.35, 1.72)]
h.slope([f.p(x, 2.6 + .8 * d + .09, -d) for x, d in ((6.6, 1.7), (7.3, 1.7), (7.3, 2.5), (6.6, 2.5))], (.33, .35, .36)); f.label(7.95, 2.0, .3, .18, .03, '114', '#dcdcd6'); f.box(6.0, 6.3, 1.65, 1.8, W, .12, 0); r.window(3.7, 3.5, 4.7, .85, 2, 2, W); l.window(4.6, 3.5, 4.7, .85, 2, 2, W); bagside(b); roer(f, L - .1, 2.5, (.45, .46, .46)); bagv(h, q, .5, 4.6, 9, 15.5, 2.3, 1.1, G4, CR); slut(h)
h = ny(N + '114, bedet'); R = [X(1329.4, -6.35), X(1336.9, -6.35), X(1336.9, -7.5), X(1329.4, -7.5)]; [bar(h, a, c, .18, .38, (.25, .24, .21), (.31, .30, .27)) for a, c in zip(R, R[1:] + R[:1])]; h.lid(R, .3, (.055, .045, .035), True); h.parts = [Polygon(R)]; slut(h)
[busk(N + '114, busk %d' % i, X(x, -6.95), X(x + .4, -6.95), .8, z, c, 200 + i) for i, (x, z, c) in enumerate(((1335.7, 1.0, (.045, .080, .030)), (1334.1, 1.05, (.050, .085, .030)), (1332.6, 1.1, (.100, .050, .040)), (1331.2, 1.0, (.050, .090, .035)), (1329.9, .95, (.045, .080, .030))))]
# ---- no. 116: tall red house with tile-hung sides, a canted bay through both storeys, low entrance wing and a tiled carport
A, Z = part((1362.2, -873.4), (1349.0, -871.5), 4.3, 13.0); h, q, L, F = kasse(N + '116', A, Z, 9.4, R2, RT, BRT, 4.6, 6.85, 10.9); f, r, b, l = F; h.name = N + '116'
karnap(h, f, [(4.35, 0), (4.95, .7), (6.95, .7), (7.55, 0)], 6.8, R2, BRT, [(1.85, 3.5), (5.05, 6.6)], .12, 2, cw=1.15)
[(f.window(1.9, z, z + 1.5, 1.7, 3, 2, W, .08), f.box(1.0, 2.8, z - .13, z, SID, .1, 0)) for z in (1.9, 5.05)]; [f.window(x, .3, .8, 1.3, 2, 1, W, .07) for x in (1.9,)]; sokkel(F, .85, (.36, .355, .34)); bagside(b, 1.9, 3.3); [l.window(x, 1.9, 3.3, .95, 2, 2, W) for x in (3, 6.4)]
F3 = mur(h, q, -4.4, 0, .8, 7.4, 0, 3.6, R2); g = F3[0]; valm(h, q, -4.4, 1.0, .8, 7.4, 3.6, 1.7, BRT, .3, 2.6); g.window(1.1, 2.2, 2.95, 1.0, 2, 1, W, .08); g.rect(3.1, 4.2, 1.0, 3.3, (.10, .09, .085), .03); doer(g, 3.65, 1.0, 3.1, .85, (.47, .48, .47), .045); G.trappe(h, g, 3.65, 1.3, 1.0, 5, (.36, .355, .34), .28); g.rect(1.3, 2.3, .05, 1.35, W, .04); g.rect(1.42, 2.18, .2, 1.2, GLASS, .055)
skorst(h, f, 6.0, 5.2, 9.6, 11.5, SK_, .75); h.slope([f.p(x, 6.85 + (4.05 / 4.35) * (d + .32) + .08, -d) for x, d in ((4.9, 1.2), (5.5, 1.2), (5.5, 1.9), (4.9, 1.9))], (.12, .15, .19)) if 0 else None; slut(h)
h = ny(N + '116, carporten'); q = Q(X(1348.6, -13.6), X(1338.8, -13.6)); L = 9.9; valm(h, q, 0, L, 0, 6.6, 2.55, 1.35, RT, .3); f = h.face(q(0, 0), q(L, 0)); [h.face(q(*u), q(*v)).box(0, math.dist(q(*u), q(*v)), 2.35, 2.6, W, .12, -.05) for u, v in (((0, 0), (L, 0)), ((L, 0), (L, 6.6)))]
[ror(h, q(x, .1), .08, 0, 2.4, W, 6) for x in (1.9, 5.8, L - .1)]; k = (.24, .16, .11)
for u, v in (((0, 6.6), (L, 6.6)), ((L, 6.6), (0, 6.6)), ((L, 2.6), (L, 6.6)), ((L, 6.6), (L, 2.6))): g = h.face(q(*u), q(*v)); g.rect(0, g.L, 0, 2.4, k); [g.rect(i * .9, i * .9 + .08, 0, 2.4, (.45, .44, .41), .02) for i in range(int(g.L / .9) + 1)]
h.quad([(*q(*u), 2.5) for u in ((0, 0), (0, 6.6), (L, 6.6), (L, 0))], (.30, .26, .21)); h.parts = [LineString([q(0, 6.6), q(L, 6.6), q(L, 2.6)]).buffer(.12)]; slut(h)
# ---- no. 118: white house, tiled roof, green garage
HV = (.62, .63, .625); GN = (.022, .055, .040); h, q, L, F = hus(N + '118', *part((1378.8, -874.7), (1365.6, -873.0), 0, 11.4), 8.7, 4.15, HV); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.7, 4.15, 4.2, BRT, 's', HV, .35, (.05, .06, .055)); F2 = mur(h, q, 6.9, L, -.6, 0, 0, 3.75, HV); h.slope([(*q(6.7, -.95), 3.45), (*q(L + .35, -.95), 3.45), (*q(L + .35, .2), 4.42), (*q(6.7, .2), 4.42)], BRT); g = F2[0]
f.window(1.65, 2.3, 3.6, 1.0, 1, 1, (.09, .10, .095), .1); g.window(1.6, 2.3, 3.6, 1.45, 1, 1, (.09, .10, .095), .1); g.window(1.7, .5, 1.0, .9, 1, 1, SID, .08); doer(f, 4.1, 1.35, 3.65, 1.05, GN, .05); G.trappe(h, f, 4.1, 1.7, 1.35, 6, (.22, .22, .22), .3)
for x in (3.2, 5.0): [h.quad([f.p(x, 2.3, .1), f.p(x, 2.4, .1), f.p(x, 1.0, 2.0), f.p(x, .9, 2.0)][::k], (.30, .24, .17)) for k in (1, -1)]; f.box(x - .05, x + .05, 0, 1.0, (.30, .24, .17), 2.0, 1.9)
F3 = mur(h, q, L - 1.2, L + 2.1, -1.0, 5.5, 0, 2.75, HV); fladt(h, F3, 2.85, (.035, .060, .050), DG); F3[0].rect(.4, 2.95, .05, 2.2, GN, .04); [F3[0].rect(.4, 2.95, .4 + i * .42, .42 + i * .42, (.012, .03, .022), .05) for i in range(5)]
skorst(h, f, 7.7, 4.4, 7.6, 9.2, SK_, .65); h.slope([f.p(x, 4.15 + 4.2 / 4.35 * d + .08, -d) for x, d in ((5.0, 1.9), (5.7, 1.9), (5.7, 2.6), (5.0, 2.6))], (.12, .15, .19)); [(g_.window(x, z, z + 1.15, .95, 1, 1, (.09, .10, .095), .1)) for g_ in (r, l) for x, z in ((2.9, 5.0), (5.4, 5.0), (3.0, 2.2), (6.2, 2.2))]; bagside(b, 2.0, 3.3); sokkel(F, .5, (.50, .505, .50)); roer(f, 6.8, 3.8, (.45, .46, .46)); slut(h)
# ---- no. 120: steep red gable
h, q, L, F = hus(N + '120', (1395.6, -878.0), (1386.7, -876.7), 10.2, 3.95, R2); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.2, 3.95, 4.7, RT, 'd', R2, .35); barge(f, L, 3.95, 4.7, (.45, .46, .46), 0, .35, .36)
[(f.window(x, 4.85, 6.0, 1.15, 4, 2, W, .08), f.box(x - .64, x + .64, 4.72, 4.85, SID, .1, 0)) for x in (2.75, 5.9)]; f.window(5.9, 2.05, 3.4, 2.05, 4, 2, W, .08); f.box(4.8, 7.0, 1.92, 2.05, SID, .1, 0); f.rect(1.6, 3.1, 1.25, 3.45, W, .04); doer(f, 2.1, 1.3, 3.35, .85, W, .055); trin(f, 2.1, 2.75, .16); f.rect(2.65, 2.98, 1.4, 3.25, GLASS, .06); G.trappe(h, f, 2.3, 1.7, 1.25, 5, (.20, .10, .07), .28)
[f.box(x - .03, x + .03, 0, 2.0, (.10, .10, .10), 1.55, 1.49) for x in (1.45, 3.2)]; trin(f, 4.45, 7.2, .2); [g.window(x, 2.05, 3.2, 1.0, 2, 1, W) for g in (l, r) for x in (3, 7)]; [f.box(x, x + .14, 3.7, 3.95, W, .3, 0) for x in ()]; bagside(b, 1.9, 3.2); sokkel(F, .45, (.33, .32, .30)); skorst(h, f, 5.3, 6.5, 7.6, 9.3, SK_, .65); slut(h)
h = ny(N + '120, garagen'); q = Q((1398.4, -886.6), (1394.8, -886.1)); FB = mur(h, q, 0, 3.6, 0, 11.6, 0, 2.5, HV); fladt(h, FB, 2.55, (.5, .5, .49), DG); g = FB[0]; g.rect(.4, 3.2, .05, 2.05, W, .04); [g.rect(.4, 3.2, .4 + i * .4, .42 + i * .4, (.45, .45, .44), .05) for i in range(5)]; slut(h)
# ---- no. 122: ridge along the road, three roof windows
h, q, L, F = hus(N + '122', (1414.1, -880.4), (1404.0, -878.9), 10.4, 3.35, R2); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.4, 3.35, 4.7, BRT, 's', R2, .35, (.42, .43, .42)); [f.box(.3 + i * .93, .42 + i * .93, 3.02, 3.2, W, .32, 0) for i in range(11)]; k_ = 4.7 / 5.2
[(f.window(x, 1.55, 3.0, 1.35, 2, 1, W, .1), f.box(x - .72, x + .72, 1.42, 1.55, SID, .1, 0)) for x in (1.7, 7.85)]; doer(f, 5.1, 1.0, 3.0, 1.0, BK, .05); [f.rect(5.1 + s * .2 - .12, 5.1 + s * .2 + .12, z, z + .35, GLASS, .1) for s in (-1, 1) for z in (2.05, 2.5)]; G.trappe(h, f, 5.1, 1.5, 1.0, 5, (.20, .12, .09), .28); rail_ = [f.box(x - .02, x + .02, 0, 1.8, BK, 1.5, 1.46) for x in (4.3, 5.9)]
[h.slope([f.p(x + u, 3.35 + k_ * d + .09, -d) for u, d in ((-.35, 2.0), (.35, 2.0), (.35, 2.9), (-.35, 2.9))], (.20, .24, .28)) for x in (2.3, 5.1, 7.9)]; skorst(h, f, 4.6, 5.3, 7.4, 9.1, SK_, .85); l.window(4.3, 2.3, 5.6, 1.0, 1, 3, W, .1); l.window(6.9, 1.6, 2.8, 1.0, 2, 1, W); l.window(1.9, 1.6, 2.8, 1.0, 2, 1, W); [r.window(x, 4.5, 5.6, .95, 2, 1, W) for x in (4.2, 6.2)]; r.window(3, 1.6, 2.8, 1.0, 2, 1, W); bagside(b, 1.6, 2.9); sokkel(F, .35, (.33, .32, .30)); bagv(h, q, 3.0, 6.6, 10.4, 17.5, 2.4, 1.0, R2, FELT); slut(h)
# ---- no. 124: pink cottage, dark slate roof with a copper-clad dormer
PK = (.46, .235, .200); SF = (.075, .080, .078); h, q, L, F = hus(N + '124', (1430.6, -879.9), (1420.5, -878.4), 9.2, 2.75, PK); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.2, 2.75, 3.6, SF, 's', PK, .22, (.45, .44, .42)); f.box(-.1, L + .1, 2.6, 2.74, (.40, .40, .39), .2, .08); [(f.window(x, 1.0, 2.3, 1.05, 2, 2, W, .09), f.box(x - .58, x + .58, .88, 1.0, (.36, .19, .165), .08, 0)) for x in (.95, 2.95, 6.7, 8.9)]; doer(f, 4.8, .2, 2.25, .95, (.33, .15, .13), .05, True)
gkv(h, f, 4.0, 3.4, 1.7, 1.15, .4, 2.6, (.16, .075, .055), (.30, .33, .35), 1.15, 3.6, 4.5, 2, 1, -.8, (.17, .075, .055), (.07, .072, .075)); r.window(4.4, 3.4, 4.4, .95, 2, 1, W); r.window(2.7, 1.5, 1.95, 1.0, 2, 1, W); l.window(4.4, 3.4, 4.4, .95, 2, 1, W); bagside(b, .9, 2.0); roer(f, .1, 2.6, (.42, .30, .27)); sokkel(F, .25, (.28, .17, .15)); bagv(h, q, 1.8, 8.8, 9.2, 22.5, 2.3, 1.2, PK, FELT); slut(h)
# ---- no. 126: red brick, moss-brown tiles; garage and carport behind
h, q, L, F = hus(N + '126', (1450.5, -886.1), (1440.5, -884.6), 9.6, 4.0, R4); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.6, 4.0, 4.6, (.135, .085, .045), 's', R4, .25, (.09, .10, .10)); [(f.window(x, 2.2, 3.6, 1.35, 2, 1, W, .09), f.box(x - .72, x + .72, 2.07, 2.2, SID, .1, 0), f.window(x, .5, 1.05, 1.35, 2, 1, W, .07)) for x in (2.9, 6.95)]; k_ = 4.6 / 4.8
h.slope([f.p(4.95 + u, 4.0 + k_ * d + .09, -d) for u, d in ((-.4, 1.6), (.4, 1.6), (.4, 2.7), (-.4, 2.7))], (.33, .37, .41)); skorst(h, f, 5.0, 4.8, 7.8, 9.5, SK_, .75); [(g.window(x, 5.1, 6.2, w, 2, 1, W), g.window(x2, 2.1, 3.2, w, 2, 1, W)) for g in (l, r) for x, x2, w in ((3.6, 3.0, 1.0), (5.9, 6.8, 1.15))]; bagside(b, 2.0, 3.2); sokkel(F, .3, (.33, .32, .30)); roer(f, L - .1, 3.9, (.42, .43, .43)); slut(h)
h = ny(N + '126, garagen'); q = Q((1440.0, -887.9), (1435.3, -887.2)); FB = mur(h, q, 0, 4.7, 2.0, 7.5, 0, 2.4, (.20, .21, .215)); fladt(h, FB, 2.45, (.12, .125, .13), DG); FB[0].rect(.5, 4.2, .05, 2.05, (.36, .37, .37), .04); slut(h)
# ---- no. 128 on the corner of Groenlandsvej: small red gable house with a low wing and a dark carport
h, q, L, F = hus(N + '128', (1467.4, -896.8), (1459.4, -895.6), 8.9, 3.3, R1); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.9, 3.3, 4.3, RT, 'd', R1, .3); barge(f, L, 3.3, 4.3, (.45, .46, .46), 0, .3, .31); f.window(4.0, 4.45, 5.8, 1.05, 2, 2, W, .09); f.box(3.4, 4.6, 4.32, 4.45, SID, .1, 0); [(f.window(x, 1.6, 2.95, 1.1, 2, 2, W, .09), f.box(x - .62, x + .62, 1.47, 1.6, SID, .1, 0), f.window(x, .2, .55, .9, 2, 1, W, .06)) for x in (1.95, 5.6)]
F3 = mur(h, q, L, L + 3.0, 1.2, 5.6, 0, 3.2, R1); sadel(h, q, L - .4, L + 3.0, 1.2, 5.6, 3.2, 1.9, RT, 's', R1, .2); g = F3[0]; doer(g, .7, .7, 2.85, .9, W, .05, True); G.trappe(h, g, .7, 1.3, .7, 4, (.34, .33, .31), .28); FB = mur(h, q, L + 3.0, L + 7.6, 3.2, 9.0, 0, 2.3, (.045, .046, .048)); fladt(h, FB, 2.35, BK, DG)
[g_.window(x, 1.6, 2.8, 1.0, 2, 2, W) for g_ in (l, r) for x in (2.6, 6.2)]; r.window(4.4, 4.0, 4.9, .01, 1, 1, W) if 0 else None; bagside(b, 1.6, 2.8); sokkel(F, .3, (.50, .50, .48)); skorst(h, f, 4.5, 6.0, 7.0, 8.4, SK_, .6); slut(h)

# ================= gardens and street furniture, north side
RØD, TH, THY = (.095, .060, .026), (.055, .075, .024), (.110, .110, .028)
hk(N + '111, hækken', X(1341.7, 7.6), (1340.4, -841.5), 1.2, 1.25, RØD, 210); [busk(N + '111, bed %d' % i, X(x, d), X(x + w_, d), w, z, c, 211 + i) for i, (x, w_, d, w, z, c) in enumerate(((1351.3, .3, 8.3, 1.1, .8, (.115, .125, .095)), (1354.0, 1.0, 8.0, .9, .7, (.110, .120, .090)), (1351.8, .2, 11.2, 1.0, 1.4, (.060, .090, .026)), (1356.6, .2, 10.2, 1.5, 1.6, (.065, .095, .026)), (1358.0, 2.2, 8.8, 2.1, 2.1, (.060, .090, .026))))]
brede(N + '115, hegnet', [X(1369.0, 11.0), X(1368.7, 7.1), X(1376.6, 7.1)], 1.15, (.105, .058, .040), (.030, .018, .013)); [busk(N + '115, busk %d' % i, X(x, d), X(x + w_, d), w, z, c, 220 + i) for i, (x, w_, d, w, z, c) in enumerate(((1370.8, .6, 9.6, 1.0, .9, (.095, .105, .032)), (1373.6, 2.6, 9.0, 1.8, 2.0, (.075, .105, .026)), (1372.8, .4, 8.2, .9, 1.4, (.130, .055, .035))))]
hx('113, bedet', 1361.6, 1363.4, 9.8, 1.5, 1.3, (.050, .080, .024), 223)
rail(N + '117, hegnet', [X(1381.4, 7.2), X(1381.7, 14.5)], .95, (.22, .15, .10), 2, 2.4, .05); busk(N + '119, hækken', X(1390.9, 7.8), X(1391.2, 12.4), 1.5, 2.1, (.085, .110, .026), 224); busk(N + '121, hængeplanten', X(1392.6, 8.2), X(1393.2, 8.2), 1.9, 1.7, (.125, .135, .040), 225); hx('121, hækken', 1392.6, 1396.4, 11.2, 1.0, 1.4, TH, 226)
[busk(N + '121, bed %d' % i, X(x, 7.7), X(x + .9, 7.7), 1.1, z, c, 227 + i) for i, (x, z, c) in enumerate(((1394.2, .75, (.130, .060, .035)), (1395.6, .7, (.110, .125, .035)), (1397.2, .55, (.080, .110, .030))))]
h = ny(N + '121, stenene'); import random; R_ = random.Random(121)
for i in range(11): p = X(1392.4 + i * .5 + R_.uniform(-.08, .08), 6.95); r_ = R_.uniform(.18, .28); c = tuple(R_.uniform(.85, 1.2) * a for a in (.37, .35, .31)); ror(h, p, r_, 0, r_ * .8, c, 7); ror(h, p, r_ * .65, r_ * .8, r_ * 1.25, c, 7)
h.parts = [LineString([X(1392.4, 7), X(1397.4, 7)]).buffer(.2)]; slut(h); fence(N + '125, stakittet', [X(1409.4, 11.6), X(1409.5, 8.6)], .9, HW, .17, .11)
[busk(N + '125, busk %d' % i, X(x, d), X(x + w_, d), w, z, c, 231 + i) for i, (x, w_, d, w, z, c) in enumerate(((1406.9, 1.0, 8.0, 1.6, 1.3, (.105, .105, .035)), (1409.4, 4.6, 8.4, 1.7, 1.9, (.080, .100, .028)), (1413.4, .5, 9.8, 1.6, 1.8, (.070, .100, .026))))]
rail(N + '125, hegnet', [X(1407.3, 6.95), X(1414.2, 6.95)], .85, (.17, .28, .23), 3, 2.3, .03); h = ny(N + '125, kanten'); bar(h, X(1407.3, 7.1), X(1414.2, 7.1), .2, .3, (.36, .35, .32), (.40, .39, .36)); slut(h)
hx('127, hækken', 1418.0, 1424.4, 7.4, 1.0, 1.45, THY, 235); S3 = O4.O3_s; k0 = len(S3)
[naal(N + '129, thuja %d' % i, X(x, d), z, w, (.050, .080, .026), 300 + i, .62) for i, (x, d, z, w) in enumerate(((1422.4, 9.6, 5.0, 2.2), (1424.9, 9.6, 8.6, 3.3), (1427.4, 9.7, 8.2, 3.1)))]
def skab(n, L_, d=6.7): h = ny(N + n); [h.block([Q(X(x, d), X(x + w, d))(*u) for u in ((0, 0), (0, .45), (w, .45), (w, 0))], 0, z, c, tuple(1.25 * v for v in c)) for x, w, z, c in L_]; h.parts = [LineString([X(L_[0][0] + .2, d + .2), X(L_[-1][0] + .4, d + .2)]).buffer(.2)]; slut(h)
skab('113, skabene', ((1359.6, .8, 1.1, (.12, .125, .115)), (1360.6, 1.1, 1.0, (.20, .18, .155)))); skab('129, skabene', ((1424.7, .7, 1.05, (.12, .125, .12)), (1425.5, .6, 1.05, (.12, .125, .12)))); skab('139, skabene', ((1465.9, .65, 1.25, (.10, .12, .10)), (1466.8, .9, 1.1, (.21, .17, .13))))
brede(N + '131, hegnet', [X(1429.9, 11.6), X(1429.5, 7.6), X(1432.2, 7.4)], 1.2, (.30, .28, .25), (.13, .12, .11)); hk(N + '137, hækken', X(1467.0, 11.0), X(1463.2, 9.6), .01, .01, TH, 236) if 0 else None
fence(N + '137, stakittet', [X(1452.4, 11.6), X(1452.7, 7.1), X(1459.6, 7.1)], .85, HW, .17, .11); fence(N + '139, stakittet', [X(1463.0, 11.8), X(1463.2, 7.1), X(1476.0, 7.2), (1477.9, -862.0)], .95, HW, .17, .11)
[busk(N + '139, busk %d' % i, X(x, d), X(x + w_, d), w, z, c, 237 + i) for i, (x, w_, d, w, z, c) in enumerate(((1465.6, 1.2, 9.6, 1.3, 1.1, (.120, .060, .050)), (1467.6, 1.6, 9.2, 1.5, 1.5, (.070, .105, .028)), (1470.8, 3.6, 8.4, 1.7, 1.8, (.065, .100, .026)), (1475.2, .4, 9.6, 1.9, 1.9, (.130, .055, .035))))]
h = ny(N + '139, brandhanen'); p = X(1470.4, 6.5); ror(h, p, .11, 0, .75, RO); ror(h, p, .16, .75, .95, RO); ror(h, p, .08, .95, 1.08, RO); h.parts = [Point(p).buffer(.15)]; slut(h)
# south side
GH = (.036, .062, .022); HX = (.60, .605, .60); C = [(1369.4, -884.0), X(1362.6, -7.3), X(1349.9, -7.3)]; C[0] = X(1366.2, -13.5); h = ny(N + '116, krydshegnet')
for a, c in zip(C[1:], C[2:]):
    for u, v in ((a, c), (c, a)):
        g = h.face(u, v); n = round(g.L / 1.55); st = g.L / n; g.box(0, g.L, .98, 1.1, HX, .05, -.04); g.box(0, g.L, .12, .22, HX, .04, -.03)
        for i in range(n): x0, x1 = i * st, (i + 1) * st; g.poly([(x0, .22), (x0 + .1, .22), (x1, .98), (x1 - .1, .98)], HX, .03); g.poly([(x1 - .1, .22), (x1, .22), (x0 + .1, .98), (x0, .98)], HX, .035)
        [g.box(i * st - .06, i * st + .06, 0, 1.16, HX, .06, -.05) for i in range(n + 1)]
h.parts = [LineString(C[1:]).buffer(.06)]; slut(h)
hk(N + '118, hækken', X(1365.0, -7.4), X(1364.4, -14.5), 1.2, 1.75, GH, 241); hx('120, hækken', 1383.6, 1396.3, -7.4, 1.0, 1.4, GH, 242); busk(N + '118, blodtræet', X(1381.6, -8.6), X(1382.4, -8.6), 3.6, 4.0, (.055, .020, .026), 243); busk(N + '118, busk', X(1378.4, -11.2), X(1380.0, -11.2), 1.9, 1.8, GH, 244); [busk(N + '118, trappebusk %d' % i, X(x, -11.4), X(x + .5, -11.4), 1.3, 1.2, (.050, .080, .030), 245 + i) for i, x in enumerate((1372.6, 1376.6))]
busk(N + '120, trappebusken', X(1391.4, -10.6), X(1391.7, -10.6), 1.5, 1.7, (.050, .090, .024), 247); h = ny(N + '122, spandene'); [h.block([Q(X(x, -8.0), X(x - .6, -8.0))(*u) for u in ((0, 0), (0, .7), (.6, .7), (.6, 0))], .05, 1.05, (.028, .030, .031), (.04, .042, .044)) for x in (1400.8, 1401.5)]; h.parts = [LineString([X(1400.4, -8.3), X(1401.3, -8.3)]).buffer(.3)]; slut(h)
hx('122, hækken', 1402.2, 1416.0, -7.6, 1.2, 1.35, TH, 248); hk(N + '122, sidehækken', X(1401.9, -8.2), X(1400.8, -17.0), 1.2, 1.6, TH, 249); hv = (.34, .31, .22); brede(N + '124, plankeværket', [X(1419.4, -7.4), X(1418.2, -17.5)], 1.8, hv, (.18, .16, .11))
naal(N + '124, grantræet', X(1421.2, -9.9), 9.8, 5.0, (.034, .058, .030), 305, .72); [busk(N + '124, busk %d' % i, X(x, d), X(x + w_, d), w, z, c, 250 + i) for i, (x, w_, d, w, z, c) in enumerate(((1428.6, 4.4, -8.4, 1.9, 1.7, (.050, .085, .026)), (1422.6, 1.0, -8.2, 1.6, 1.4, (.070, .080, .028)), (1424.8, 1.6, -8.2, 1.9, 1.8, (.040, .060, .022))))]
O4.HOUSES += S3[k0:]; del S3[k0:]
hk(N + '124, sidehækken', X(1434.6, -7.8), X(1435.4, -16.0), 1.0, 1.3, GH, 253); hx('126, hækken', 1441.8, 1455.4, -7.4, 1.1, 1.4, GH, 254); busk(N + '126, hængetræet', X(1452.2, -10.2), X(1453.6, -10.2), 3.0, 3.5, (.050, .080, .024), 255); [busk(N + '126, busk %d' % i, X(x, -11.3), X(x + .4, -11.3), .9, .7, GH, 256 + i) for i, x in enumerate((1443.6, 1447.6))]
hx('128, hækken', 1458.4, 1472.6, -7.4, 1.1, 1.35, GH, 258); hk(N + '128, hjørnehækken', X(1472.9, -7.6), (1477.2, -889.0), 1.1, 1.35, GH, 259); hk('Grønlandsvej, hækken ved nr. 128', (1477.2, -889.3), (1476.9, -906.0), 1.1, 1.35, GH, 260); busk(N + '128, frugttræet', X(1470.0, -12.8), X(1470.8, -12.8), 2.6, 2.3, (.075, .085, .040), 261)
brede(N + '128, hegnet', [X(1457.6, -8.6), X(1455.2, -13.0)], .95, (.30, .28, .25), (.13, .12, .11)); naal(N + '128, cypres 1', X(1455.6, -16.5), 4.6, 1.7, (.036, .062, .028), 306, .4); naal(N + '128, cypres 2', X(1453.8, -16.0), 4.8, 1.8, (.036, .062, .028), 307, .4); O4.HOUSES += S3[k0:]; del S3[k0:]
for i, (x, d) in enumerate(((1391.4, 6.4), (1426.5, 6.5), (1467.7, 6.4), (1357.0, 6.4))):                 # lamps
    h = ny('Østerbrogade ved nr. 111-141, lampe %d' % (i + 1)); p = X(x, d); c = (.35, .37, .38); ror(h, p, .09, 0, 1.3, c); ror(h, p, .055, 1.3, 8, c); t = X(x, d - 1.1); f = h.face(p, t); f.box(0, f.L, 7.94, 8.02, c, .04, -.04); R = ror(h, t, .27, 7.78, 7.98, (.20, .21, .22)); h.lid(R, 7.77, (.75, .74, .68), True); h.parts = [Point(p).buffer(.1)]; slut(h)

# ================= paving as thin slabs: the ground picture has cells of about 3 m here, too coarse for drives and the strip between pavement and fences
KAN, FLS, GRV, SRT = (.30, .29, .275), (.27, .26, .245), (.34, .33, .31), (.13, .13, .135)
def fliser(n, L_):                                                              # (x0, x1, d0, d1, z, colour) along the road
    for i, (x0, x1, d0, d1, z, c) in enumerate(L_):
        h = ny('%s %d' % (n, i + 1)); m = max(1, round((x1 - x0) / 12)); V = [x0 + (x1 - x0) * j / m for j in range(m + 1)]
        for a, c_ in zip(V, V[1:]): h.lid([X(a, d0), X(c_, d0), X(c_, d1), X(a, d1)], z, c, True)
        h.parts = [Point(X((x0 + x1) / 2, (d0 + d1) / 2)).buffer(.02)]; slut(h); h.parts = []
fliser('Østerbrogade, fortovskanten', [(1221.6, 1338, 5.2, 7.1, .05, KAN), (1338, 1476, 5.2, 7.2, .05, KAN), (1176, 1338, -7.2, -5.2, .05, KAN), (1338, 1473, -7.4, -5.2, .05, KAN), (1147, 1213, 5.2, 7.0, .05, KAN)])
fliser('Østerbrogade, indkørslerne', [(1342.6, 1351.2, 7.0, 19.0, .04, FLS), (1351.2, 1357.6, 7.0, 12.0, .035, GRV), (1361.8, 1368.4, 7.0, 25.0, .04, FLS), (1376.8, 1381.2, 7.0, 12.0, .035, GRV), (1382.0, 1390.0, 7.0, 13.0, .04, FLS), (1397.6, 1400.2, 7.0, 20.0, .035, SRT), (1400.4, 1407.0, 7.0, 13.0, .04, FLS), (1414.6, 1417.4, 7.0, 24.0, .04, FLS),
    (1424.8, 1429.3, 7.0, 13.0, .04, FLS), (1445.6, 1452.2, 7.0, 16.0, .035, GRV), (1459.8, 1462.8, 7.0, 24.0, .04, FLS), (1337.2, 1349.6, -20.0, -7.2, .035, GRV), (1349.6, 1362.0, -12.5, -7.4, .035, GRV), (1366.0, 1379.6, -13.0, -7.2, .04, FLS), (1397.0, 1400.6, -21.0, -7.2, .04, FLS), (1416.6, 1419.0, -22.0, -7.2, .04, FLS), (1436.0, 1441.0, -24.0, -7.2, .04, FLS), (1455.8, 1457.8, -21.0, -7.2, .04, FLS)])
h = ny('Grønlandsvej, fortovshjørnet'); h.lid([X(1473, -5.45), (1479.2, -882.9), (1479.2, -906), (1477.7, -906), (1477.9, -888.8), X(1473, -7.4)], .05, KAN, True); h.parts = [Point((1478.4, -895)).buffer(.02)]; slut(h); h.parts = []

HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
OSM = (614427745, 614427320, 614430195, 614429959, 614431088, 614428169, 614431441, 614431308, 614431438, 614428762, 614429172, 614429148, 614429762, 614428386, 614429068, 614431244, 614431428)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
PAVED = []; _b = lambda x0, x1, d0, d1: Polygon([X(x0, d0), X(x1, d0), X(x1, d1), X(x0, d1)])
LAWNS = [_b(1352, 1476, 8.5, 12), _b(1383, 1398, -12, -9), _b(1402, 1416, -14, -9), _b(1442, 1456, -14, -9), _b(1459, 1476, -27, -9)]
NYTRAE = [(*X(x, d), k) for x, d, k in ((1456.4, 9.0, .45), (1460.0, 9.2, .45), (1438.4, -11.0, .55), (1390, 34, .7), (1440, 38, .8), (1404, -34, .8), (1372, -32, .7))]
