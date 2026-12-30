# The rest of Brogade (nos. 1C, 4, 6 and 14, and the car park), Bastebrostraede and the Toldbod Bar corner of Toldbodgade, house by house.
# Reference only, no imagery included: Street View by Google, September and October 2025, and building outlines from OpenStreetMap.
# Bastebrostraede is only pictured from its west end: colours and heights are read from there; windows and doors east of no. 15 are guessed, as are all backs, depths and yards.
import math, random
from shapely.geometry import Polygon, LineString, Point
import gadehuse as G, strandgade as St
from gadehuse import B, TILE, TILEB, SLATE, GLASS, bar, haek, railing, trappe, shop
from strandgade import W, BL_, DG, ZK, CON, SO, FB, FB2, BK, bue, buet, rude, doer, lys, skorst, roer, garage, braedder, fv

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
def tag(h, q, x0, x1, D, e, r, roof, gav, ov=.12): return sadel(h, q, x0, x1, 0, D, e, r, roof, 's', gav, ov)
def spids(h, f, x, z, w, hh, rr, back, c, roof, o=-.1, nx=2):          # dormer with a pointed gable
    kvist(h, f, x, z, w, hh, back, c, roof, o, nx); a, b, m = f.p(x - w / 2 - .12, z + hh, o + .1), f.p(x + w / 2 + .12, z + hh, o + .1), f.p(x, z + hh + rr, o + .1); f.poly([(x - w / 2 - .1, z + hh), (x + w / 2 + .1, z + hh), (x, z + hh + rr)], c, o + .09)
    A, B_, M = (f.p(x + u, zz, o - back - 1.2) for u, zz in ((-w / 2 - .12, z + hh), (w / 2 + .12, z + hh), (0, z + hh + rr))); [h.quad(v[::d], roof) for v in ([a, m, M, A], [m, b, B_, M]) for d in (1, -1)]
def kugle(h, x, y, z=2.9, r=1.15, seed=1, c=(.050, .085, .024)):       # clipped ball-shaped tree
    R_ = random.Random(seed); h.block([(x + .07 * math.cos(i * math.pi / 3), y + .07 * math.sin(i * math.pi / 3)) for i in range(6)], 0, z, (.10, .085, .065)); h.parts.append(Point(x, y).buffer(.15)); P = lambda a, b, k=1: (x + r * k * math.cos(a) * math.cos(b), y + r * k * math.sin(a) * math.cos(b), z + r * k * math.sin(b)); n, m = 10, 6
    [h.quad([P(2 * math.pi * i / n, -1.45 + 2.9 * j / m, .9), P(2 * math.pi * (i + 1) / n, -1.45 + 2.9 * j / m, .9), P(2 * math.pi * (i + 1) / n, -1.45 + 2.9 * (j + 1) / m, .9), P(2 * math.pi * i / n, -1.45 + 2.9 * (j + 1) / m, .9)], tuple(v * .6 for v in c)) for i in range(n) for j in range(m)]; [h.lid([P(2 * math.pi * i / n, b, .9)[:2] for i in range(n)], z + r * .9 * math.sin(b), tuple(v * .6 for v in c), True) for b in (1.45,)]
    for _ in range(420):
        a, b = R_.uniform(0, 6.283), math.asin(R_.uniform(-1, 1)); k, t, v = R_.uniform(.88, 1.08), R_.uniform(0, 3.1), R_.uniform(.09, .17); o = P(a, b, k); e1 = (-math.sin(a), math.cos(a), 0); e2 = (-math.cos(a) * math.sin(b), -math.sin(a) * math.sin(b), math.cos(b)); s = R_.choice((.6, .8, 1, 1.25, 1.5)); g = tuple(q * s for q in c)
        h.quad([tuple(o[i] + v * l * (math.cos(t + j * math.pi / 2) * e1[i] + math.sin(t + j * math.pi / 2) * e2[i]) for i in range(3)) for j, l in enumerate((1.2, .6, 1.2, .6))], g)
def thuja(h, c, hh, rr=.75):
    T_ = [(c[0] + rr * math.cos(i * math.pi / 4), c[1] + rr * math.sin(i * math.pi / 4)) for i in range(8)]; [h.slope([(*T_[i], .1), (*T_[(i + 1) % 8], .1), (*c, hh), (*c, hh)], (.030 + .008 * (i % 3), .062 + .012 * (i % 2), .022)) for i in range(8)]; h.parts.append(Point(c).buffer(.4))
def lygte(h, p, z=3.4): h.block([(p[0] + .05 * math.cos(i * math.pi / 3), p[1] + .05 * math.sin(i * math.pi / 3)) for i in range(6)], 0, z, BL_); [h.block([(p[0] + r * math.cos(i * math.pi / 4), p[1] + r * math.sin(i * math.pi / 4)) for i in range(8)], z + a, z + b, (.70, .70, .67)) for r, a, b in ((.14, 0, .07), (.21, .07, .3), (.14, .3, .37))]; h.parts.append(Point(p).buffer(.12))
def mursten(h, a, b, z, c, cop=TILEB): bar(h, a, b, .28, z, c); [g.box(-.05, g.L + .05, z, z + .1, cop, .24, -.24) for g in (h.face(a, b),)]
def sten(f, x, z0, z1, w, c, sill=CON, nx=2, nz=2, fr=W): f.box(x - w / 2 - .08, x + w / 2 + .08, z0 - .13, z0 - .01, sill, .11, 0); f.window(x, z0, z1, w, nx, nz, fr, .08)

# ===================================================== Brogade, north side
# ---- no. 6: red brick on a whitewashed cellar, round window over the door, two dormers with pointed gables
RB6, SA = B(.30, .080, .040), (.46, .40, .30); q0 = Q((-75.2, -261.6), (-58, -257.1)); q = lambda s, d: q0(s + 9.02, d); L = 8.7; D = 8.4
h = ny('Brogade 6'); F = mur(h, q, 0, L, 0, D, 0, 6.85, RB6); f, r, b, l = F; tag(h, q, 0, L, D, 6.85, 3.3, (.085, .085, .088), RB6, .12)
for g in F: g.rect(0, g.L, 0, 1.68, (.60, .59, .56), .03); g.box(0, g.L, 1.68, 1.82, SA, .07, 0)
f.box(0, L, 3.98, 4.12, B(.22, .06, .035), .06, 0); f.box(0, L, 4.3, 4.42, B(.22, .06, .035), .06, 0); f.box(0, L, 6.55, 6.72, B(.22, .06, .035), .09, 0); f.box(-.1, L + .1, 6.72, 6.9, (.14, .15, .16), .24, 0)
for x, w, n in ((2.0, 1.6, 3), (4.1, 1.0, 2), (5.8, .95, 2), (7.45, .9, 2)): sten(f, x, 4.5, 5.95, w, None, SA, n); f.box(x - w / 2 - .06, x + w / 2 + .06, 5.95, 6.15, B(.22, .06, .035), .03, 0)
for x, w, n in ((2.0, 1.6, 3), (4.1, 1.0, 2), (5.8, 1.0, 2)): sten(f, x, 1.95, 3.35, w, None, SA, n); f.box(x - w / 2 - .06, x + w / 2 + .06, 3.35, 3.55, B(.22, .06, .035), .03, 0)
[f.rect(x - w / 2, x + w / 2, .2, 1.0, W, .035) or f.rect(x - w / 2 + .07, x + w / 2 - .07, .27, .93, GLASS, .05) for x, w in ((1.35, .9), (2.7, .8), (5.0, 1.4))]
[f.poly([(7.5 + rr * math.cos(math.pi * i / 8), 3.05 + rr * math.sin(math.pi * i / 8)) for i in range(16)], c, o) for rr, c, o in ((.33, SA, .03), (.25, W, .045), (.2, GLASS, .06))]; f.rect(6.98, 8.02, .2, 2.12, SA, .04); f.rect(7.1, 7.9, .2, 2.0, W, .055); rude(f, 7.5, 1.0, 1.9, .6, 2, 3, W, .06); f.box(6.85, 8.15, 2.12, 2.28, SA, .3, 0); trappe(h, f, 7.5, 1.1, .2, 1, CON); f.label(8.2, 1.95, .2, .2, .05, '6', '#ffffff', '#20264d')
[spids(h, f, x, 7.2, 1.35, 1.25, .55, 1.6, (.33, .35, .37), (.085, .085, .088), -.25) for x in (2.45, 5.3)]; roer(f, .1, 6.7); skorst(h, f, 7.6, 4.2, 9.6, 10.9, B(.24, .07, .04)); [r.window(x, z, z + 1.2, .9, 2, 2, W) for x, z in ((3.0, 4.5), (5.6, 4.5), (4.2, 7.4))]; [b.window(x, z, z + 1.3, 1.0, 2, 2, W) for x in (1.8, 4.4, 7) for z in (1.9, 4.5)]
v = [q(L + .05, 1.0), (-55.2, -255.4)]; bar(h, v[0], v[1], .08, 1.9, (.62, .62, .60)); [linjer(h.face(a, b), 0, 9, .05, 1.9, .14, (.42, .42, .41), .05) for a, b in (v, v[::-1])] if 0 else [linjer(g, 0, g.L, .05, 1.88, .14, (.40, .40, .39), .055) for g in (h.face(*v), h.face(*v[::-1]))]; slut(h)

# ---- no. 4 A-B, the long wing of Fjordparken: yellow-brown brick west, redder brick east, three oriels in grey boards, tall gabled part, gateway
N_ = ((-55.1, -256.3), (-7.7, -244.5)); qn = Q(*N_); A0, A1, AM = 0, 33.2, 18.8; D = 8.8
h = ny('Fjordparken, Brogade 4 A-B'); F = mur(h, qn, A0, A1, 0, D, 0, 5.9, FB); f, r, b, l = F; tag(h, qn, A0, A1, D, 5.9, 3.3, TILE, FB, .1); f.rect(AM, A1, .7, 5.75, FB2, .008); [(g.rect(0, g.L, 0, .7, CON, .04), g.box(-.05, g.L + .05, 5.7, 5.94, (.17, .18, .19), .22, 0)) for g in (f, l)]
def karnap(f, x, z0, z1, cant):                                        # oriel canted on one side
    P_ = [(x - 1.3, 0), (x - .7, .85), (x + 1.3, .85), (x + 1.3, 0)] if cant < 0 else [(x - 1.3, 0), (x - 1.3, .85), (x + .7, .85), (x + 1.3, 0)]; h.block([f.p(u, 0, o)[:2] for u, o in P_], z0, z1, BK, DG); u = [f.p(u, z0, o) for u, o in P_]; [h.quad(u[::d], BK) for d in (1, -1)]
    for i in range(3): g = h.face(f.p(P_[i][0], 0, P_[i][1])[:2], f.p(P_[i + 1][0], 0, P_[i + 1][1])[:2]); [g.rect(0, g.L, z0 + j * .28, z0 + .02 + j * .28, (.20, .22, .235), .01) for j in range(1, int((z1 - z0) / .28))]; (i == 1 or g.L > .95) and g.window(g.L / 2, z0 + 1.1, z1 - .75, 1.5 if i == 1 else .65, 2 if i == 1 else 1, 2, W, .09, .02)
    roer(f, x + 1.55, 5.7)
karnap(f, 5.5, 3.0, 5.96, -1); karnap(f, 15.3, 3.0, 5.96, -1); karnap(f, 26.4, 3.0, 5.96, 1)
f.rect(1.5, 3.95, 0, 2.6, (.26, .26, .25), .045); f.rect(1.7, 3.8, 0, 2.5, (.035, .035, .036), .055); [f.rect(1.78 + i * .16, 1.81 + i * .16, .1, 2.0, (.22, .23, .24), .07) for i in range(13)]; f.rect(1.7, 3.8, 2.0, 2.06, (.22, .23, .24), .07); f.label(2.75, 2.24, 1.1, .3, .075, '4 A+B', '#f0f0ee'); f.label(4.35, 2.1, .5, .35, .05, 'Fjord-|parken', '#26313a', '#e8e8e4')
m = 8.25; P_ = [(6.95, 5.9), (9.9, 5.9), (9.9, 7.0), (8.42, 8.35), (6.95, 7.0)]; f.poly(P_, FB, .02); [h.quad([f.p(*u, .12), f.p(*v, .12), f.p(*v, -3.2), f.p(*u, -3.2)][::d], c) for u, v, c in ((P_[2], P_[3], TILE), (P_[3], P_[4], TILE), (P_[1], P_[2], FB), (P_[4], P_[0], FB)) for d in (1, -1)]; f.window(7.7, 5.75, 6.95, .8, 1, 2, W, .08, .05); f.window(9.0, 6.2, 6.95, .7, 1, 1, W, .08, .05)
[fv(f, x, 3.7, 4.85, w) for x, w in ((2.2, .8), (7.6, .75), (11.8, .8), (20.1, .9), (21.4, .85), (23.05, .8), (28.8, .75), (30.1, .75), (31.9, .75))]; [fv(f, x, 4.1, 4.8, .7) for x in (8.9, 10.5, 24.35)]
[fv(f, x, 1.4, 2.55, w) for x, w in ((4.75, .7) if 0 else (6.0, .7), (7.6, .75), (11.8, .8), (14.0, .8), (15.6, .8), (17.4, .8), (20.1, .9), (21.4, .85), (23.05, .8), (27.2, .75), (28.8, .75), (30.1, .75), (31.9, .75))]; [fv(f, x, 1.8, 2.5, .7) for x in (8.9, 10.5, 24.35, 25.9)]
[lys(h, f, x, 5.9, 3.3, D / 2, t) for x, t in [(3.2, .3), (12.0, .3), (14.6, .3)] + [(20 + i * 1.55, .28) for i in range(8)] + [(21 + i * 3.1, .62) for i in range(4)]]; [skorst(h, f, x, D / 2, 8.7, 9.7, FB) for x in (11, 23.5)]
[fv(b, x, z, z + 1.2) for x in [2 + i * 3.05 for i in range(10)] for z in (1.3, 3.75)]; [fv(l, x, z, z + 1.2, .8) for x in (2.6, 6.0) for z in (1.3, 3.75)]; slut(h)
# ---- the west end of Alexander den Store: white grooved plaster, door with a round window above it
CR, HV = (.62, .59, .51), (.76, .76, .74); h = ny('Brogade 2'); f, r, b, l = mur(h, qn, 33.2, 36.05, 0, 9.2, 0, 6.85, CR); sadel(h, qn, 33.2, 36.05, 0, 9.2, 6.85, 3.7, TILE, 's', CR, .0); f.rect(0, f.L, .4, 3.7, HV, .03); [f.rect(0, f.L, z, z + .022, (.42, .42, .41), .04) for z in [.75 + i * .38 for i in range(8)]]; f.rect(0, f.L, 0, .4, (.42, .41, .38), .07); [f.box(0, f.L, a, b_, HV, o, 0) for a, b_, o in ((3.72, 3.95, .2), (3.95, 4.05, .3), (6.35, 6.6, .16), (6.6, 6.85, .32))]
x = 1.2; f.rect(x - .66, x + .66, .1, 2.3, HV, .07); doer(f, x, .12, 2.2, 1.05, (.30, .31, .30), .08, 1); [f.poly([(x + rr * math.cos(math.pi * i / 10), 2.85 + rr * math.sin(math.pi * i / 10)) for i in range(20)], c, o) for rr, c, o in ((.42, HV, .08), (.3, GLASS, .095))]; f.box(x - .75, x + .75, 3.33, 3.45, HV, .18, 0); trappe(h, f, x, 1.4, .1, 1, CON); f.rect(x - .64, x + .64, 4.1, 6.05, HV, .06); f.window(x, 4.3, 5.9, .9, 2, 2, HV, .08, .075); roer(f, .08, 6.6, (.6, .61, .6)); slut(h)

# ===================================================== Brogade, south side
# ---- no. 1C: white ground floor, two storeys of dark brick with white pointed window heads, yellow-grey brick gable towards the car park
MB, GB = B(.155, .055, .042), B(.40, .365, .275); qs = Q((-6.2, -253.2), (-35.9, -260.9)); L = 10.45; D = 11.5; E1 = 9.7
h = ny('Brogade 1C'); q = lambda s, d: qs(s + 20.2, d); F = mur(h, q, 0, L, 0, D, 0, E1, MB); f, r, b, l = F; tag(h, q, 0, L, D, E1, 3.9, TILEB, GB, .1); r.rect(0, D, 0, E1, GB, .012); b.rect(0, L, 0, E1, GB, .012); l.rect(0, D, 0, E1, GB, .012); f.rect(0, L, 0, 3.9, W, .02); f.rect(0, L, 0, .35, (.36, .36, .35), .05); r.rect(0, D, 0, .35, CON, .04); f.box(0, L, 3.85, 4.02, W, .12, 0); f.box(0, L, 4.52, 4.66, W, .07, 0); f.box(0, L, 9.3, 9.5, W, .14, 0); f.box(-.1, L + .1, 9.5, 9.74, (.14, .15, .16), .3, 0)
def st(f, x, z0, z1, w, n, spids_=True):                               # stucco surround
    f.rect(x - w / 2 - .17, x + w / 2 + .17, z0 - .55, z1 + .12, W, .05); f.box(x - w / 2 - .25, x + w / 2 + .25, z0 - .12, z0, W, .16, 0); f.window(x, z0, z1, w, n, 2, W, .08, .07); f.box(x - w / 2 - .25, x + w / 2 + .25, z1 + .12, z1 + .24, W, .18, 0); [f.rect(x - w / 2 + (i + .5) * w / int(w / .13) - .02, x - w / 2 + (i + .5) * w / int(w / .13) + .02, z0 - .48, z0 - .16, (.42, .42, .41), .06) for i in range(int(w / .13))]
    if spids_: f.poly([(x - w / 2 - .22, z1 + .24), (x + w / 2 + .22, z1 + .24), (x, z1 + .62)], W, .12)
for x, w, n in ((2.0, 1.15, 2), (5.3, 1.15, 2), (8.7, 1.7, 3)): st(f, x, 5.0, 6.55, w, n); st(f, x, 7.75, 8.95, w, n, False)
f.rect(.25, 1.75, 0, 2.55, (.035, .035, .036), .035); [f.rect(.3 + i * .16, .33 + i * .16, .05, 2.1, (.18, .18, .19), .06) for i in range(9)]; f.window(3.9, 1.5, 2.1, .5, 1, 1, W, .07, .03); sten(f, 5.3, .95, 2.75, 1.15, None, W); sten(f, 8.9, .95, 2.85, 1.7, None, W, 3); f.label(2.35, 2.0, .3, .2, .05, '1C', '#1c1c1c'); roer(f, L - .12, 9.4)
for z in (.45, 3.3, 6.2, 9.5):                                          # French windows with crossed bars, pairs of small windows, glazed balconies at the back
    if z < 9: r.rect(1.75, 3.25, z, z + 2.15, W, .035); [r.rect(a, a + .62, z + .1, z + 2.05, GLASS, .05) for a in (1.83, 2.55)]; railing(h, r.p(1.7, 0, .14)[:2], r.p(3.3, 0, .14)[:2], z + .05, z + 1.05, BL_, .13)
    else: r.window(4.4, z + .8, z + 2.0, 1.1, 2, 2, W); r.window(6.9, z + .8, z + 2.0, 1.1, 2, 2, W)
    if z < 9: [r.window(x, z + .95, z + 1.95, .6, 1, 1, W, .07, .02) for x in (5.0, 6.1)]
R = [r.p(8.1, 0, 1.5)[:2], r.p(11.2, 0, 1.5)[:2], r.p(11.2, 0, 0)[:2], r.p(8.1, 0, 0)[:2]]; R = R[::-1] if not Polygon(R).exterior.is_ccw else R; h.block(R, 0, 9.0, W, DG); h.parts.append(Polygon(R)); g = h.face(r.p(8.1, 0, 1.5)[:2], r.p(11.2, 0, 1.5)[:2])
for z in (.2, 3.1, 6.0): [g.rect(.1 + i * .74, .77 + i * .74, z + 1.0, z + 2.55, GLASS, .02) for i in range(4)]; g.rect(.1, 3.0, z + .1, z + .92, (.60, .52, .26), .02)
r.box(.35, .85, .6, 1.5, (.45, .46, .46), .2, 0); [b.window(x, z, z + 1.3, 1.1, 2, 2, W) for x in (2, 5, 8) for z in (1.0, 3.9, 6.8)]
fg = h.face(qs(0, 0), qs(20.2, 0)); fg.rect(18.2, 20.1, 0, 3.2, (.035, .035, .036), .06); [fg.rect(18.25 + i * .15, 18.28 + i * .15, .05, 2.0, (.16, .16, .17), .08) for i in range(13)]; fg.rect(18.2, 20.1, 1.95, 2.02, (.16, .16, .17), .08); slut(h)

# ---- the car park: grey pavers, clipped hedges along the pavement, four ball trees, low white walls with tile coping, globe lamps
h = ny('Parkeringspladsen, Brogade'); HC = (.055, .082, .022); K = lambda x, d=0: (x, -260.9 + (x + 35.9) * .2593 - d); WM = (.62, .61, .57)
haek(h, K(-57.2, .6), K(-52.2, .6), .9, 1.0, 61, HC); haek(h, K(-46.2, .6), K(-39.6, .6), .9, 1.0, 62, HC); mursten(h, (-58.0, -267.2), (-51.2, -283.0), 1.75, WM); mursten(h, (-51.2, -283.0), (-37.0, -279.3), 1.75, WM); haek(h, (-49.4, -281.4), (-38.0, -278.4), .8, 1.3, 63, HC)
g = h.face((-58.0, -267.2), (-51.2, -283.0)); g2 = h.face((-51.2, -283.0), (-58.0, -267.2)); haek(h, g2.p(3, 0, .3)[:2], g2.p(9, 0, .3)[:2], .22, 1.9, 64, (.040, .066, .022), 22)
[kugle(h, x, y, 2.9, 1.15, 70 + i) for i, (x, y) in enumerate(((-47.4, -278.7), (-43.8, -277.8), (-40.2, -276.9)))]; [kugle(h, *K(x, d), 3.2, 1.55, 80 + i) for i, (x, d) in enumerate(((-40.3, 1.7), (-45.9, 1.7), (-52.8, 1.7)))]; lygte(h, (-42.0, -277.6)); lygte(h, (-48.9, -279.4)); c = K(-46.3, .2); h.block([(c[0] + a, c[1] + b_) for a, b_ in ((-.03, -.03), (.03, -.03), (.03, .03), (-.03, .03))], 0, 2.4, (.4, .41, .42)); g = h.face((c[0] + .3, c[1] + .06), (c[0] - .3, c[1] + .06)); [g.poly([(.3 + rr * math.cos(math.pi * i / 8), 2.2 + rr * math.sin(math.pi * i / 8)) for i in range(16)], cc, o) for rr, cc, o in ((.28, (.42, .02, .02), .01), (.21, (.02, .06, .33), .02))]; g.poly([(.13, 2.36), (.17, 2.40), (.47, 2.04), (.43, 2.00)][::-1], (.42, .02, .02), .03)
[h.block([(-56.0 + i * .9 + a, -270.6 - i * 2.05 + b_) for a, b_ in ((-.3, -.35), (.3, -.35), (.3, .35), (-.3, .35))], 0, 1.05, (.035, .06, .035), (.05, .08, .05)) for i in (0, .36)]; [thuja(h, p, z) for p, z in (((-65.4, -267.4), 4.2), ((-64.5, -269.4), 3.8), ((-63.6, -271.5), 4.1))]
LV = [(-35.6, -261.3)]; h.parts = [p for p in h.parts]; slut(h); h.foot = Polygon([(-51.2, -283.0), (-51.0, -282.8), (-51.3, -282.7)]); h.clear = h.foot

# ---- no. 14: white house with a black mansard roof, steps to a double door; low white wing with a glazed vault on the corner of Havnepladsen
q = Q((-108.4, -279.4), (-124.1, -283.7)); L1, LT = 10.6, 16.28; GC = (.42, .43, .43); MS = (.045, .044, .046); DB = (.30, .34, .39); WK = tuple(v * .82 for v in W)
h = ny('Brogade 14'); F = mur(h, q, 0, L1, 0, 10.2, 0, 5.3, W); f, r, b, l = F; mansard(h, q, 0, L1, 0, 10.2, 5.35, .75, 2.2, .75, MS)
for g in F: g.rect(0, g.L, 0, .3, CON, .04); g.box(-.05, g.L + .05, 4.95, 5.12, W, .14, 0); g.box(-.1, g.L + .1, 5.12, 5.4, W, .3, 0)
for x in (.95, 2.9, 4.85, 6.75): buet(f, x, 2.55, 4.4, 1.2, 2, 3); f.box(x - .7, x + .7, 2.4, 2.53, WK, .12, 0); x > 2 and (f.rect(x - .55, x + .55, .32, 1.45, W, .03), f.rect(x - .47, x + .47, .4, 1.37, GLASS, .045))
[kvist(h, f, x, 5.75, 1.3, 1.4, 1.2, DB, MS, .1) for x in (1.2, 3.6, 5.9, 8.9)]; [kvist(h, l, x, 5.75, 1.3, 1.4, 1.2, DB, MS, .1) for x in (2.6, 6.8)]
x = 9.15; bue(f, x, .55, 4.45, 1.75, W, .2, .03, 8); [(f.rect(x + s - .36, x + s + .36, .6, 3.15, (.70, .70, .68), .05), f.rect(x + s - .25, x + s + .25, 1.75, 3.0, GLASS, .065), f.rect(x + s - .25, x + s + .25, .75, 1.55, (.56, .56, .55), .065)) for s in (-.4, .4)]; f.rect(x - .76, x + .76, 3.3, 4.2, GLASS, .05); [f.poly([(x - .76 + i * .3, 3.3), (x - .72 + i * .3, 3.3), (x - .42 + i * .3, 4.2), (x - .46 + i * .3, 4.2)], W, .06) for i in range(5)]; [f.poly([(x - .46 + i * .3, 3.3), (x - .42 + i * .3, 3.3), (x - .72 + i * .3, 4.2), (x - .76 + i * .3, 4.2)], W, .062) for i in range(5)]
trappe(h, f, x, 2.0, .55, 3, CON); f.label(10.35, 2.3, .2, .24, .05, '14', '#1c1c1c'); [l.window(x, z, z + 1.7, 1.1, 2, 3, W) for x in (2.6, 6.8) for z in (2.5,)]; [b.window(x, 2.5, 4.1, 1.1, 2, 3, W) for x in (2.2, 5.3, 8.4)]; skorst(h, f, 5.3, 5.1, 7.8, 9.3, (.23, .10, .06)); slut(h)
h = ny('Brogade 14, den lave fløj'); f, r, b, l = V = mur(h, q, L1, LT, 0, 11.5, 0, 4.3, W); fladt(h, V, 4.4, GC)
for g in V[:3]: g.box(0, g.L, 3.55, 3.75, GC, .14, 0); g.rect(0, g.L, 0, .35, GC, .03)
u = lambda x: x - L1; doer(f, u(11.7), .12, 2.45, .95, W, .05, 1); trappe(h, f, u(11.7), 1.2, .12, 1, CON); f.label(u(12.45), 2.3, .22, .22, .05, '4', '#ffffff', '#20264d'); vin(f, (u(13.65), u(15.35)), .85, 2.75, 1.0, 2, 2, W, .08, GC); vin(r, (.95, 3.1, 5.6, 8.0), .85, 2.45, 1.35, 2, 2, W, .08, GC); GV = (.40, .47, .50); RR = 2.2; c0 = 13.35
p = lambda k, d, z: (*q(d, k), z)                                       # the vaulted glass roof, along Havnepladsen
for i in range(8):
    a, a2 = math.pi * i / 8, math.pi * (i + 1) / 8; m0, m1 = [(c0 + RR * math.cos(t), 4.4 + 1.9 * math.sin(t)) for t in (a, a2)]; [h.quad([(*q(m0[0], 1.2), m0[1]), (*q(m0[0], 6.0), m0[1]), (*q(m1[0], 6.0), m1[1]), (*q(m1[0], 1.2), m1[1])][::k], GV, True) for k in (1, -1)]
for A_, B_ in ((q(c0 - RR, 1.2), q(c0 + RR, 1.2)), (q(c0 + RR, 6.0), q(c0 - RR, 6.0))): g = h.face(A_, B_); g.poly([(RR + RR * math.cos(math.pi * i / 10), 4.4 + 1.9 * math.sin(math.pi * i / 10)) for i in range(11)], GV); [g.rect(RR + y - .04, RR + y + .04, 4.4, 4.4 + 1.9 * math.sqrt(max(0, 1 - (y / RR) ** 2)), W, .03) for y in (-1.4, -.5, .5, 1.4)]
railing(h, q(L1 + .3, .15), q(LT - .15, .15), 4.5, 5.35, (.40, .42, .43), .5); railing(h, q(LT - .15, .15), q(LT - .15, 11.2), 4.5, 5.35, (.40, .42, .43), .5); slut(h)
h = ny('Brogade 14, bagbygning'); f, r, b, l = V = mur(h, q, 0, L1, 10.2, 11.5, 0, 3.4, W); fladt(h, V, 3.45, GC); slut(h)

# ===================================================== the corner of Toldbodgade and Bastebrostraede
T_ = ((-105.0, -177.6), (-105.0, -196.7)); qt = Q(*T_); YG = B(.42, .365, .245)
h = ny('Toldbodgade 29'); f, r, b, l = F = mur(h, qt, 0, 7.2, 0, 11.4, 0, 3.4, YG); E_ = sadel(h, qt, 0, 7.2, 0, 11.4, 3.4, 4.0, TILE, 'd', YG, .12, W); g = E_[0]; f.rect(0, 7.2, 0, .3, CON, .04); [sten(f, x, .9, 2.25, w, None, CON) for x, w in ((1.15, 1.1), (2.6, 1.0), (4.15, 1.0))]; [f.box(x - .6, x + .6, 2.25, 2.42, B(.32, .27, .17), .02, 0) for x in (1.15, 2.6, 4.15)]
f.rect(5.4, 6.55, 0, 2.6, (.10, .095, .085), .02); doer(f, 5.98, .25, 2.4, .95, (.16, .13, .10), .04, 1); trappe(h, f, 5.98, 1.15, .25, 1, CON); f.label(6.85, 2.1, .3, .22, .05, '29', '#ffffff', '#20264d'); bue(g, 3.6, 4.15, 4.95, 1.5, W, .75, .03); bue(g, 3.6, 4.22, 4.88, 1.34, GLASS, .66, .045); [g.rect(x - .02, x + .02, 4.2, 4.9, W, .06) for x in (3.2, 3.6, 4.0)]; [l.window(x, 1.0, 2.2, 1.0, 2, 2, W) for x in (3, 7)]; slut(h)
h = ny('Toldbodgade 29, plankeværk'); pv = [(-105.0, -174.2), (-105.0, -177.5)]; bar(h, pv[0], pv[1], .1, 2.0, (.060, .045, .035)); [linjer(g, 0, g.L, .03, 1.98, .15, (.03, .022, .018), .06) for g in (h.face(*pv), h.face(*pv[::-1]))]; slut(h)
h = ny('Toldbodgade 29, baghuse'); q = Q((-93.6, -184.4), (-87.0, -183.9)); V = mur(h, lambda s, d: (-93.6 + s, -184.3 + .09 * s + d), 0, 6.6, 0, 6.6, 0, 3.0, YG); sadel(h, lambda s, d: (-93.6 + s, -184.3 + .09 * s + d), 0, 6.6, 0, 6.6, 3.0, 2.0, TILE, 's', YG, .1); slut(h)
h = ny('Toldbod Bar'); GB_ = (.215, .270, .335); RAA = (.275, .265, .245); X0, XE = 9.7, 19.1; DB_ = 12.2; e, r_ = 6.0, 4.4; CUT = 1.15
V = mur(h, qt, 7.25, X0, .35, 7, 0, 3.05, W); fladt(h, V, 3.1, W); a = V[0]; braedder(a, 0, a.L, 0, 3.0, W, (.50, .50, .49)); [(a.rect(x - .52, x + .52, .35, 2.15, (.50, .50, .49), .04), a.rect(x - .45, x + .45, .42, 2.08, GLASS, .05)) for x in (.68, 1.8)]
R = [qt(X0, 0), qt(XE - CUT, 0), qt(XE, CUT), (-92.8, -195.6), qt(X0, DB_)]; h.parts.append(Polygon(R)); F = [h.face(R[i], R[(i + 1) % 5]) for i in range(5)]; [g.rect(0, g.L, 0, e, c) for g, c in zip(F, (GB_, RAA, RAA, RAA, GB_))]; f, k, s, b, l = F
C4 = [qt(X0, 0), qt(XE, 0), (-92.8, -195.6), qt(X0, DB_)]; mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); m1, m2 = mid(C4[1], C4[2]), mid(C4[3], C4[0]); [h.slope([(*g.p(-.15, 0, .25)[:2], e - .18), (*g.p(g.L + .15, 0, .25)[:2], e - .18), (*x, e + r_), (*y, e + r_)], TILE) for g, x, y in ((h.face(C4[0], C4[1]), m1, m2), (h.face(C4[2], C4[3]), m2, m1))]
S_ = h.face(C4[1], C4[2]); N2 = h.face(C4[3], C4[0]); [g.poly([(0, e), (g.L, e), (g.L / 2, e + r_)], c) for g, c in ((S_, RAA), (N2, GB_))]; h.lid([R[1], C4[1], R[2]][::-1], e, RAA, True); u = [(*p, e) for p in (R[1], C4[1], R[2])]; [h.quad((u + [u[0]])[::d], RAA) for d in (1, -1)]
f.rect(0, f.L, 0, .25, SO, .04); f.box(-.05, f.L + .1, 5.8, 6.02, W, .2, 0); X = lambda s: s - X0
for x in (11.1, 12.95, 14.75, 16.6): sten(f, X(x), 3.7, 5.2, .95, None, GB_)
for a_, b_ in ((10.35, 12.75), (15.15, 17.55)): shop(h, f, X(a_), X(b_), 'bar', None, W, .4, 2.25, None)
x = X(13.95); f.rect(x - .72, x + .72, 0, 2.55, W, .05); doer(f, x, .15, 2.35, 1.05, (.055, .05, .047), .07, 1); f.box(x - .95, x + .95, 2.62, 3.12, BL_, .12, 0); f.label(x, 2.87, 1.75, .36, .14, 'TOLDBOD BAR', '#f1efe6'); trappe(h, f, x, 1.3, .15, 1, CON); f.box(x - .05, x + .05, 3.3, 3.36, BL_, .5, 0); f.box(x - .1, x + .1, 3.12, 3.3, (.75, .70, .55), .52, .36); [railing(h, f.p(x + d_, 0, .1)[:2], f.p(x + d_, 0, .95)[:2], 0, 1.0, BL_, .3) for d_ in (-.95, .95)]
[spids(h, f, X(x), 6.35, 1.05, 1.15, .5, 1.5, (.33, .35, .37), TILE, -.35) for x in (12.1, 15.8)]; k.box(k.L / 2 - .04, k.L / 2 + .04, 3.7, 3.76, BL_, .45, 0); k.box(k.L / 2 - .11, k.L / 2 + .11, 3.25, 3.7, (.72, .68, .52), .52, .3); [roer(f, x, 5.8) for x in (.12,)]
s0 = S_.L - s.L; sx = lambda x: x - s0                                  # the gable towards Bastebrostraede in raw plaster
for x in (2.35, 4.6, 8.6): sten(s, sx(x), 3.55, 4.9, 1.05, None, RAA)
for x in (2.35, 8.6): sten(s, sx(x), .95, 2.25, 1.05, None, RAA)
[S_.window(x, 6.6, 7.7, .85, 2, 2, W, .08, .02) for x in (4.4, 7.4)]; doer(s, sx(6.3), .12, 2.2, .95, W, .05); trappe(h, s, sx(6.3), 1.1, .12, 1, CON); [s.box(sx(5.2) + i * .3, sx(5.2) + .25 + i * .3, 1.1, 1.5, BL_, .14, 0) for i in range(2)]; s.label(sx(1.9), 3.0, .85, .19, .05, 'Bastebrostræde', '#ffffff', '#20264d'); f.label(X(17.4), 3.05, .8, .18, .05, 'Toldbodgade', '#ffffff', '#20264d'); s.label(sx(7.1), 2.05, .22, .18, .05, '22', '#ffffff', '#20264d'); slut(h, ('Toldbod Bar', 'mad', 'bar', f.p(x, 0, 1.6)[:2]))

# ===================================================== Bastebrostraede
def linje(P): return lambda x: next((x, a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0])) for a, b in zip(P, P[1:]) if a[0] <= x <= b[0])
NP = linje([(-92.8, -195.6), (-77.5, -193.4), (-72.4, -192.8), (-50.2, -189.9), (-43.5, -188.9), (-18.1, -185.3)]); SP = linje([(-104.6, -203.1), (-64, -195.9), (-16.9, -189.5)])
def hus(navn, x0, x1, side, D, e, r, c, roof, op, ned, dore, nr, gav=None, tagv=(), kv=(), skor=(), base=SO, fr=W, zt=None, zg=None, dc=W, w=.95, frem=0, trin=.12, slip=True):
    """small town house: op/ned = window centres up and down, dore = door centres, all metres from the left as seen from the street"""
    a, b = (NP(x0), NP(x1)) if side == 'N' else (SP(x1), SP(x0)); h = ny(navn); q_ = Q(a, b); q = (lambda s, d: q_(s, d - frem)); L = math.dist(a, b); F = mur(h, q, 0, L, 0, D, 0, e, c); f = F[0]; tag(h, q, 0, L, D, e, r, roof, gav or c, .1)
    f.rect(0, L, 0, .3, base, .04); f.box(-.03, L + .03, e - .22, e - .04, tuple(v * .92 for v in c), .1, 0); f.box(-.03, L + .03, e - .04, e + .06, (.15, .16, .17), .2, 0); zg = zg or (.95, 2.2); zt = zt or (3.4, 4.65)
    [sten(f, x, *zt, w, None, tuple(v * .85 for v in c), 2, 2, fr) for x in op]; [sten(f, x, *zg, w, None, tuple(v * .85 for v in c), 2, 2, fr) for x in ned]
    for x in dore: f.rect(x - .58, x + .58, .1, trin + 2.35, fr, .035); doer(f, x, trin, trin + 2.02, .92, dc, .05, 1); f.rect(x - .46, x + .46, trin + 2.08, trin + 2.28, GLASS, .05); trappe(h, f, x, 1.15, trin, max(1, round(trin / .18)), CON); f.label(x + .78, 1.95, .22, .2, .05, nr, '#ffffff', '#20264d')
    [lys(h, f, x, e, r, D / 2, .35) for x in tagv]; [skorst(h, f, x, D / 2, e + r - .4, e + r + .8, (.24, .09, .055)) for x in skor]; roer(f, .1, e - .1); [F[2].window(x, 1.0, 2.2, .95, 2, 2, W) for x in [1.4 + i * 2.6 for i in range(int((L - 1) / 2.6))]]
    return h, q, L, f, F
PINK, RO, HV2, GBL, OG, HG, LGU = (.52, .26, .23), (.42, .115, .06), (.60, .63, .66), (.24, .30, .37), (.66, .36, .10), (.52, .52, .49), (.66, .56, .33)
H_ = hus('Bastebrostræde 20', -92.75, -84.8, 'N', 7.4, 5.0, 4.3, PINK, TILE, (2.2, 5.5), (2.5, 4.3), (6.6,), '20', skor=(4.0,)); slut(H_[0])
H_ = hus('Bastebrostræde 18', -84.8, -80.9, 'N', 6.6, 4.2, 2.7, RO, TILE, (1.9,), (1.1,), (2.75,), '18', zt=(2.85, 3.75), zg=(.9, 2.05)); slut(H_[0])
H_ = hus('Bastebrostræde 14', -80.9, -76.5, 'N', 6.6, 4.2, 2.7, HV2, TILE, (1.2, 3.1), (3.1,), (1.3,), '14', zt=(2.85, 3.75), zg=(.9, 2.05), dc=(.10, .17, .26)); slut(H_[0])
h, q, L, f, F = hus('Bastebrostræde 12', -76.5, -70.3, 'N', 6.6, 3.4, 3.3, GBL, TILE, (), (1.2, 4.9), (3.1,), '12', skor=(5.2,), zg=(.95, 2.15)); spids(h, f, 3.1, 3.75, 1.7, 1.25, .75, 2.0, W, TILE, .0); slut(h)
H_ = hus('Bastebrostræde 10', -70.3, -62.8, 'N', 7.2, 5.4, 3.0, OG, TILE, (1.4, 3.7, 6.0), (1.4, 6.0), (3.7,), '10', skor=(1.0,), dc=(.05, .11, .07)); slut(H_[0])
H_ = hus('Bastebrostræde 8', -62.8, -56.3, 'N', 7.0, 3.0, 3.1, HG, (.085, .085, .088), (), (1.2, 5.0), (3.1,), '8', tagv=(1.8, 4.5), zg=(.95, 2.15), dc=(.20, .05, .04)); slut(H_[0])
H_ = hus('Bastebrostræde 6', -56.3, -49.8, 'N', 6.6, 3.0, 3.1, HV2, (.085, .085, .088), (), (1.3, 5.2), (3.3,), '6', tagv=(2.0, 4.6), zg=(.95, 2.15)); slut(H_[0])
H_ = hus('Bastebrostræde 4', -49.8, -43.5, 'N', 6.4, 5.5, 2.7, LGU, TILE, (1.2, 3.2, 5.2), (1.2, 5.2), (3.2,), '4', skor=(5.6,), dc=(.06, .13, .10)); slut(H_[0])
YV, SN = B(.40, .345, .235), (.42, .36, .28); h, q, L, f, F = hus('Bastebrostræde 2A', -43.5, -29.05, 'N', 6.6, 7.5, 3.0, YV, SLATE, (), (), (), '2A', gav=(.40, .39, .37)); F[3].rect(0, 6.6, 0, 7.5, (.40, .39, .37), .012); f.rect(0, L, .3, 3.95, (.40, .405, .42), .02); f.box(0, L, 3.95, 4.15, SN, .16, 0); f.box(0, L, 7.0, 7.25, SN, .24, 0)
[(f.rect(x - .72, x + .72, 4.35, 6.3, SN, .03), f.window(x, 4.45, 6.2, 1.15, 2, 3, W, .08, .05)) for x in (1.6, 4.45, 7.3, 10.15, 13.0)]; [f.window(x, 1.0, 2.9, 1.3, 2, 2, (.22, .235, .26), .08, .03) for x in (1.6, 4.45, 10.15, 13.0)]; doer(f, 7.3, .15, 2.4, 1.0, (.22, .235, .26), .05, 1); f.label(8.1, 2.1, .3, .2, .05, '2A', '#ffffff', '#20264d'); [kvist(h, f, x, 7.7, 1.2, 1.3, 1.6, W, SLATE, -.3) for x in (3.0, 7.3, 11.6)]; slut(h)
# ---- south side
CY = (.63, .485, .255); h, q, L, f, F = hus('Bastebrostræde, sidefløj til Strandgade 1', -94.3, -86.7, 'S', 9.0, 6.2, 3.4, CY, TILEB, (1.3, 3.9, 6.3), (3.9, 6.3), (1.3,), '17', fr=(.041, .056, .048), dc=(.041, .056, .048), zt=(4.2, 5.5), zg=(1.2, 2.6)); slut(h)
BLH, MBL = (.58, .63, .67), (.030, .055, .105); h, q, L, f, F = hus('Bastebrostræde 15', -86.6, -73.4, 'S', 8.0, 3.3, 3.4, BLH, (.26, .27, .28), (), (1.4, 3.6, 8.2, 10.8), (6.0,), '15', base=MBL, tagv=(3.0, 9.0), skor=(6.4,), dc=(.045, .042, .042), frem=.45, trin=.36, zg=(1.1, 2.35)); railing(h, f.p(5.35, 0, .1)[:2], f.p(5.35, 0, .7)[:2], .36, 1.25, BL_, .2); slut(h)
H_ = hus('Bastebrostræde 13', -73.4, -67.8, 'S', 7.0, 3.6, 3.0, (.47, .55, .62), TILE, (), (1.1, 4.5), (2.8,), '13', tagv=(1.5, 4.2)); slut(H_[0])
KB = (.27, .36, .45); h, q, L, f, F = hus('Bastebrostræde 9-11', -67.8, -56.5, 'S', 7.6, 6.0, 3.3, KB, (.10, .10, .105), (1.4, 3.6, 5.7, 7.8, 10.0), (1.4, 5.7, 10.0), (3.6, 7.8), '9', zt=(3.75, 5.1), skor=(5.6,)); KG = (.045, .165, .40); g = F[1]; braedder(g, 0, g.L, 3.0, 6.0, KG, (.03, .11, .28)); E_ = h.face(q(L, 0), q(L, 7.6)); m = 3.8; E_.poly([(0, 6.0), (7.6, 6.0), (m, 9.3)], KG, .03); [E_.poly([(m - s_, 7.2), (m, 7.2 - s_), (m + s_, 7.2), (m, 7.2 + s_)], c, o) for s_, c, o in ((.68, W, .05), (.48, GLASS, .065))]; slut(h)
for nr, x0, x1, c, e, ro, kvi, dc in (('7', -56.5, -49.3, (.53, .56, .58), 5.6, TILE, (3.6,), (.05, .10, .16)), ('5', -49.3, -41.8, (.40, .41, .41), 5.6, (.10, .10, .105), (), W), ('3', -41.8, -34.2, (.55, .60, .64), 5.4, TILE, (), (.09, .05, .04)), ('1A-B', -34.2, -26.9, (.66, .47, .17), 6.2, TILE, (2.0, 5.3), (.05, .10, .07))):
    h, q, L, f, F = hus('Bastebrostræde ' + nr, x0, x1, 'S', 7.2, e, 3.1, c, ro, (1.2, 3.6, 6.0), (1.2, 6.0), (3.6,), nr, tagv=() if kvi else (2.2, 5.0), skor=(6.4,), zt=(3.5, 4.8), dc=dc); [spids(h, f, x, e + .3, 1.2, 1.1, .5, 1.6, W, ro, -.35) for x in kvi]; slut(h)

# ===================================================== what the generic blocks give up, and the ground
CLEAR = [Polygon([(-105.5, -174), (-79, -174), (-79, -188), (-92, -188), (-92, -197), (-105.5, -197.2)]), Polygon([(-93, -178), (-50, -178), (-50, -196), (-93, -196.5)]), Polygon([(-52, -177.5), (-29, -180.5), (-29, -188), (-44, -190.5), (-52, -191)]), Polygon([(-95, -202.5), (-64, -196.6), (-26.8, -190.5), (-33, -212), (-33, -222), (-95, -222)]), Polygon([(-59, -240), (-30, -238.4), (-22, -238.4), (-19.8, -248.2), (-55.5, -257.2)]), Polygon([(-20, -256), (-37, -260.5), (-34.5, -272), (-22, -268.5)]), Polygon([(-108.8, -279), (-125, -283.5), (-120, -295.5), (-103.5, -289.5)]), Polygon([(-109, -279.3), (-100.5, -277), (-97, -286), (-98, -300), (-106, -300)])]
LANES = []
PG = (126, 127, 126)
YARDS = [([(-50.6, -262.8), (-47.6, -262.0)], 1.7, (118, 106, 98)), ([(-61, -263.5), (-51.5, -285)], 1.9, (112, 107, 100))]
PAVED = [(Polygon([(-58.4, -265.8), (-36.0, -260.4), (-34.0, -270), (-31.8, -277.9), (-37, -279.4), (-51.2, -283)]), PG)]
KLASSE = {1382652845: 7, 114874379: 7}                                  # the drive and the lane: paved, not asphalt
INGENTRAE = {2321033080, 2321033092, 2321033107, 2321033111}            # the car park's ball trees are built above
