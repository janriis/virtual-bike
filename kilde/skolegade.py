# Skolegade from Jernbanegade to Engboulevarden, with Nykoebing F. Realskole and its school yard, house by house.
# Reference only, no imagery included: Street View October 2025 (all fronts towards Skolegade), the aerial picture on Google Maps, and photos of the school yard
# from July 2021 on the school's Google Maps page. Guessed: all heights, backs and ends that cannot be seen, the west end of the school's main building,
# the sides of the main building away from the yard, and the exact places of fences, benches and games in the yard.
import math
from shapely.geometry import Polygon
from shapely.ops import unary_union
import gadehuse as G
from gadehuse import B, P, WHITE, CREAM, LGREY, GREY, STONE, DARK, BLACK, SLATE, TILE, TILEB, GLASS, bar, haek, railing

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
BRICK, DBRICK, LBRICK, OBRICK, BBRICK = B(.38, .12, .075), B(.27, .085, .06), B(.46, .19, .11), B(.55, .36, .18), B(.25, .12, .085)
YB = (.73, .52, .20)                                    # the school's yellow render
SLATE2, RTILE, FELT = (.055, .058, .068), (.36, .11, .06), (.11, .11, .115)
BROWN, DGREEN, WOOD = (.13, .07, .045), (.02, .06, .045), (.17, .09, .05)

def box(name, a, b, D, e, wall, side=None):
    """a house with the front a -> b (left to right seen from the street), D metres deep -> (house, q, width, [front, right, back, left])"""
    h = ny(name); q = Q(a, b); L = math.dist(a, b); F = mur(h, q, 0, L, 0, D, 0, e, wall)
    if side: [f.rect(0, f.L, 0, e, side, .005) for f in F[1:]]
    return h, q, L, F
def even(n, L, m=0): return [m + (i + .5) * (L - 2 * m) / n for i in range(n)]
def backs(F, rows, w=1.1):                              # plain windows on the sides that are not seen from the street
    for f in F[1:]:
        if f.L > 3: [vin(f, even(max(1, int(f.L // 3.2)), f.L), z0, z1, w) for z0, z1 in rows]
def arched(f, x, z0, z1, w, frame=WHITE, rise=None, nx=4, nz=3, trim=None):
    """window with a curved head: z1 is where the curve starts"""
    rise = w * .3 if rise is None else rise; A = [math.pi * i / 12 for i in range(13)]; arc = lambda rw, rh, z: [(x + rw * math.cos(t), z + rh * math.sin(t)) for t in A]
    if trim: f.poly(arc(w / 2 + .18, rise + .18, z1), trim, .03); f.rect(x - w / 2 - .18, x + w / 2 + .18, z0 - .05, z1, trim, .03)
    f.poly(arc(w / 2, rise, z1), frame, .06); f.window(x, z0, z1 + .05, w, nx, nz, frame, .08, .06); f.poly(arc(w / 2 - .1, rise - .1, z1 + .04), GLASS, .09)
    for i in range(1, nx): s = x - w / 2 + i * w / nx; f.rect(s - .03, s + .03, z1, z1 + (rise - .1) * math.sqrt(max(0, 1 - ((s - x) / (w / 2)) ** 2)), frame, .1)
    f.box(x - w / 2 - .12, x + w / 2 + .12, z0 - .12, z0, STONE, .1)
def door(f, x, w, z0, z1, c, frame=WHITE, glass=True, steps=0):
    f.rect(x - w / 2 - .12, x + w / 2 + .12, z0, z1 + .12, frame, .05); f.rect(x - w / 2, x + w / 2, z0, z1, c, .07)
    if glass: f.rect(x - w / 2 + .15, x - .08, z0 + 1.1, z1 - .2, GLASS, .085); f.rect(x + .08, x + w / 2 - .15, z0 + 1.1, z1 - .2, GLASS, .085)
    for i in range(steps): f.box(x - w / 2 - .3, x + w / 2 + .3, 0, z0 * (steps - i) / steps, (.40, .39, .37), .3 * (i + 1), .3 * i)
def circle(f, x, z, r, c, o=.06): f.poly([(x + r * math.cos(a), z + r * math.sin(a)) for a in [math.pi * i / 8 for i in range(16)]], c, o)
def gable(h, q, x0, x1, e, rise, wall, roof, back=4.5, coping=None, kind='tri'):
    """gable standing up from the front wall, with its own little roof running back"""
    f = h.face(q(0, 0), q(x1 + 1, 0)); m, w = (x0 + x1) / 2, x1 - x0; pts = [(m + px, e + pz) for px, pz in G.outline(kind, w, rise)]
    G.strips(f, m, e, G.outline(kind, w, rise), wall, .02); g = h.face(q(x1 + 1, .05), q(0, .05)); G.strips(g, g.L - m, e, G.outline(kind, w, rise), wall[:3], 0)
    for (ax, az), (bx, bz) in zip(pts, pts[1:]):
        if abs(ax - bx) < .02: continue
        h.slope([(*q(ax, -.12), az + .06), (*q(bx, -.12), bz + .06), (*q(bx, back), bz + .06), (*q(ax, back), az + .06)], roof)
        if coping: f.poly([(min(ax, bx), (az if ax < bx else bz) - .06), (max(ax, bx), (bz if ax < bx else az) - .06), (max(ax, bx), (bz if ax < bx else az) + .14), (min(ax, bx), (az if ax < bx else bz) + .14)], coping, .1)
    return f
def post(h, a, z, c, r=.18):
    h.block([(a[0] - r, a[1] - r), (a[0] + r, a[1] - r), (a[0] + r, a[1] + r), (a[0] - r, a[1] + r)], 0, z, c)
def along(a, b, s): L = math.dist(a, b); return (a[0] + (b[0] - a[0]) * s / L, a[1] + (b[1] - a[1]) * s / L)
def picket(h, a, b, z=1.15, c=WHITE, step=.17):         # white picket fence
    for p, q_ in ((a, b), (b, a)):
        f = h.face(p, q_); [f.rect(0, f.L, zz, zz + .08, c, .02) for zz in (.3, z - .25)]
        for i in range(int(f.L / step) + 1): s = i * step; f.poly([(s, .08), (s + .09, .08), (s + .09, z), (s + .045, z + .08), (s, z)], c, .03)
def planks(h, a, b, z, c):
    for p, q_ in ((a, b), (b, a)):
        f = h.face(p, q_); f.rect(0, f.L, .06, z, c, .03); linjer(f, 0, f.L, .06, z, .16, tuple(v * .7 for v in c), .035, .02); f.box(0, f.L, z, z + .08, tuple(v * .8 for v in c), .06, 0)
def lille(h, *poi):                                     # fences and yard things: no footprint of their own
    x_, y_ = h.wall[0][0][0][:2]; h.parts = [Polygon([(x_, y_), (x_ + .1, y_), (x_, y_ + .1)])]
    h.foot = h.parts[0]; h.clear = h.foot; h.pois = list(poi); return h

# ================================================================== the east side, from the south
# ---- no. 6 and south of it: yellow three-storey house with green windows, pale shop fronts and a gateway with an iron gate
h, q, L, F = box('Skolegade 6', (275.7, -133.9), (279.9, -155.4), 9.0, 9.3, (.70, .50, .20)); f = F[0]; GR = (.07, .17, .11)
f.rect(3.6, L, 0, 3.3, (.55, .52, .47), .02); f.box(0, L, 3.35, 3.55, (.62, .58, .50), .14); f.box(-.05, L + .05, 9.1, 9.35, (.55, .50, .40), .3)
vin(f, even(9, L, .3), 4.3, 6.1, 1.15, 2, 3, GR, .09, STONE); vin(f, even(9, L, .3), 7.0, 8.6, 1.15, 2, 2, GR, .09, STONE)
f.rect(.5, 3.1, 0, 2.9, BLACK, .03); [f.rect(1.75 + i * .14, 1.79 + i * .14, .05, 2.2, (.10, .10, .11), .06) for i in range(10)]; f.rect(1.75, 3.1, 2.1, 2.18, (.10, .10, .11), .065)
[(f.window(x, .5, 2.75, 2.3, 2, 1, (.20, .20, .20), .08), door(f, x + 1.8, .9, .05, 2.5, (.20, .20, .20))) for x in (6.6, 11.6, 16.8)]
sadel(h, q, 0, L, 0, 9.0, 9.3, 2.8, RTILE, 'w', (.70, .50, .20)); backs(F, [(1.0, 2.4), (4.3, 6.0)]); slut(h)

# ---- nos. 8 and 10: red brick house with banded ground floor, Bettygarn's two windows and door, and the carved wooden gateway
h, q, L, F = box('Skolegade 8-10', (271.5, -111.4), (275.3, -131.4), 8.0, 10.0, B(.36, .14, .085)); f = F[0]; FR = (.10, .06, .04)
[f.rect(0, L - 2.7, z, z + .07, (.15, .07, .05), .02) for z in (.45, .9, 1.35, 1.8, 2.25, 2.7, 3.15)]
f.box(0, L, 3.75, 3.95, DBRICK[:3], .16); f.box(-.05, L + .05, 9.55, 10.05, DBRICK[:3], .25); [f.box(x, x + .18, 9.25, 9.55, DBRICK[:3], .2) for x in [i * .42 for i in range(int(L / .42))]]
f.rect(.2, L - .2, 4.3, 6.9, (.52, .38, .18), .01); f.box(0, L, 7.0, 7.18, DBRICK[:3], .12)
for x in (1.8, 4.9, 8.0, 11.1, 14.2):
    f.rect(x - .75, x + .75, 6.5, 6.78, (.40, .14, .08), .03); vin(f, [x], 4.45, 6.5, 1.15, 2, 3, FR, .09, STONE); vin(f, [x], 7.6, 9.0, 1.15, 2, 2, FR, .09, STONE)
vin(f, [18.0], 4.45, 6.5, 1.15, 2, 3, FR, .09, STONE); vin(f, [18.0], 7.6, 9.0, 1.15, 2, 2, FR, .09, STONE)
door(f, 1.1, 1.1, .35, 2.9, WOOD, DBRICK[:3], False, 2); vin(f, [3.4, 5.5], .95, 2.9, 1.1, 2, 2, WHITE, .09, STONE)
for x in (8.3, 11.4, 14.4):                             # Bettygarn: shop windows with the round logo, yarn in wire baskets below
    f.rect(x - .95, x + .95, .55, 3.15, FR, .04); f.rect(x - .85, x + .85, .65, 3.05, GLASS, .06); circle(f, x, 2.4, .48, (.80, .80, .78), .07); circle(f, x, 2.4, .43, (.05, .055, .065), .075)
    f.label(x, 2.52, .80, .20, .09, 'Bettygarn', '#ffffff'); f.label(x, 2.22, .75, .10, .09, 'Garnglæde', '#e8e8e8')
door(f, 16.1, 1.2, .35, 3.0, (.16, .09, .055), FR, True, 2); f.label(16.1, 3.3, .7, .28, .1, 'No 8', '#e8e0d0', '#2a1a10')
for x, c_ in ((13.0, (.10, .22, .50)), (13.8, (.75, .75, .72)), (14.6, (.55, .08, .08))):
    f.box(x - .35, x + .35, 0, .75, (.50, .52, .54), .75, .35); [circle(f, x - .2 + .2 * i, .82 + .05 * (i % 2), .11, c_ if i != 1 else (.15, .35, .25), .72) for i in range(3)]
f.rect(17.7, 19.8, 0, 3.0, (.05, .045, .045), .04); f.box(17.5, 17.7, 0, 4.3, BROWN, .14); f.box(19.8, 20.0, 0, 4.3, BROWN, .14); f.box(17.5, 20.0, 3.0, 4.3, (.19, .11, .075), .1)
f.poly([(17.4, 4.3), (20.1, 4.3), (18.75, 5.0)], BROWN, .16); [f.poly([(18.75 + 1.05 * math.cos(a), 2.2 + .8 * math.sin(a)) for a in (t, t + .26)] + [(18.75 + 1.05 * math.cos(t + .26), 3.01), (18.75 + 1.05 * math.cos(t), 3.01)], (.19, .11, .075), .11) for t in [i * math.pi / 12 for i in range(12)]]
F[3].rect(0, F[3].L, 0, 10.0, (.42, .41, .39), .01)
fladt(h, F, 10.0, DBRICK[:3], FELT); backs(F[:3], [(1.0, 2.4), (4.4, 6.2), (7.5, 8.9)]); slut(h, ('Bettygarn', 'butik', 'wool', (273.9, -124.0)))

# ---- Maskens Hus: red brick with yellow bands, the gable towards the street and pointed windows along the lawn
h, q, L, F = box('Maskens Hus', (264.5, -75.4), (266.2, -84.8), 22.5, 6.6, B(.34, .12, .075)); f = F[0]; YS = (.52, .38, .19)
[f.rect(0, L, z, z + .1, YS, .015) for z in (.9, 1.6, 2.9, 3.55, 4.6, 5.9)]
[f.box(x - .14, x + .14, 0, 6.6, YS, .08) for x in (.2, 2.9, 6.5, L - .2)]
g = gable(h, q, 0, L, 6.6, 3.2, B(.34, .12, .075), SLATE2, 22.5, DBRICK[:3]); circle(g, L / 2, 8.6, .35, WHITE); circle(g, L / 2, 8.6, .25, GLASS, .08)
door(f, L / 2, 1.5, .1, 2.75, DGREEN, DBRICK[:3], True, 1); arched(f, L / 2, 2.4, 2.75, 1.5, DGREEN, .3, 2, 1, DBRICK[:3])
f.rect(L / 2 - 1.55, L / 2 + 1.55, 3.55, 4.15, (.80, .79, .74), .09); f.label(L / 2, 3.86, 2.9, .5, .11, 'Maskens Hus', '#111111', '#cfccc0')
vin(f, [1.55, L - 1.55], .95, 2.8, 1.3, 2, 3, WHITE, .09, STONE); vin(f, [L / 2], 4.6, 6.4, 2.4, 4, 2, WHITE, .09, STONE); vin(f, [1.55, L - 1.55], 4.55, 6.1, 1.0, 2, 3, WHITE, .09, STONE)
s = F[1]; s.rect(0, s.L, 0, 6.6, B(.50, .38, .20), .012)          # the south side, towards the lawn: yellow brick, pointed windows
for x in even(5, s.L, 1.0):
    arched(s, x, 1.6, 3.5, 1.3, (.10, .09, .08), 1.0, 2, 3, B(.34, .12, .075)[:3])
if True:
    h.slope([(*q(-.3, 0), 6.5), (*q(-.3, 22.7), 6.5), (*q(L / 2, 22.7), 9.8), (*q(L / 2, 0), 9.8)], SLATE2); h.slope([(*q(L + .3, 0), 6.5), (*q(L + .3, 22.7), 6.5), (*q(L / 2, 22.7), 9.8), (*q(L / 2, 0), 9.8)], SLATE2)
F[2].poly([(0, 6.6), (F[2].L, 6.6), (F[2].L / 2, 9.8)], B(.34, .12, .075)[:3]); slut(h, ('Maskens Hus', 'kultur', 'theatre', (264.6, -80.1)))
# the lawn south of it: a low wooden rail, a path and two boulders
h = ny('Maskens Hus, haven'); WD = (.20, .15, .09)
for a, b in (((265.6, -86.0), (268.4, -99.0)), ((269.2, -103.5), (270.6, -109.6))):
    f = bar(h, a, b, .12, .62, WD, solid=False); [post(h, along(a, b, s_), .75, WD, .09) for s_ in [i * 2.2 for i in range(int(math.dist(a, b) / 2.2) + 1)]]
for x_, y_, r_ in ((269.6, -102.2, .55), (268.6, -98.8, .35)): h.block([(x_ - r_, y_ - r_ * .7), (x_ + r_, y_ - r_ * .5), (x_ + r_ * .7, y_ + r_ * .8), (x_ - r_ * .8, y_ + r_ * .5)], 0, r_ * 1.1, (.22, .21, .20))
lille(h)

# ---- nos. 22A-C: long salmon-red house with white bands on a fieldstone plinth
SAL = (.50, .15, .10)
h, q, L, F = box('Skolegade 22', (258.2, -43.2), (261.7, -60.7), 11.0, 7.4, SAL); f = F[0]
f.rect(0, L, 0, .75, (.20, .18, .16), .03); [circle(f, .3 + i * .55, .2 + .28 * (i % 2), .24, ((.24, .22, .20), (.16, .14, .13), (.28, .22, .18))[i % 3], .04) for i in range(int(L / .55))]
[f.box(0, L, z, z + .08, (.68, .62, .58), .07) for z in (.95, 1.2, 1.45)]; f.box(0, L, 4.25, 4.42, (.70, .66, .60), .14); f.box(-.05, L + .05, 7.2, 7.45, (.70, .66, .60), .28)
X = [1.1, 3.3, 5.5, 12.0, 14.2, 16.4]; vin(f, X, 1.9, 3.8, 1.15, 2, 3, WHITE, .09, STONE); vin(f, X + [7.7, 9.9], 4.95, 6.7, 1.15, 2, 2, WHITE, .09, STONE)
door(f, 8.8, 1.3, .3, 3.0, (.62, .58, .52), WHITE, True, 1)
for k, z in enumerate((3.25, 3.55, 3.85)): f.box(7.5 - k * .1, 10.1 + k * .1, z, z + .14, (.66, .50, .44), .2 - k * .04)
[f.box(x, x + .22, .3, 3.2, (.66, .50, .44), .14) for x in (7.7, 9.7)]
F[3].rect(0, F[3].L, 0, 7.4, SAL, .012); valm(h, q, 0, L, 0, 11.0, 7.4, 1.4, FELT); backs(F, [(1.9, 3.6), (4.9, 6.6)]); slut(h)
# ---- the one-storey brick wing between no. 22 and no. 24, with a tall white window strip
h, q, L, F = box('Skolegade 22, fløj', (256.0, -29.8), (258.2, -43.2), 8.0, 4.4, LBRICK); f = F[0]
f.rect(L - 2.3, L - .1, .3, 5.0, WHITE, .05); [f.rect(L - 2.2 + i * .55, L - 1.75 + i * .55, .5, 4.8, GLASS, .07) for i in range(4)]; [f.rect(L - 2.3, L - .1, z, z + .08, WHITE, .09) for z in (1.9, 3.5)]
f.box(0, L, 0, .35, (.30, .28, .26), .06); fladt(h, F, 4.4, (.45, .46, .48), FELT); slut(h)

# ---- no. 24: WTC advokaterne, red brick with cream stone round the windows
h, q, L, F = box('Skolegade 24, WTC advokaterne', (257.0, -17.3), (255.1, -28.0), 19.3, 8.4, BRICK); f = F[0]; CS = (.64, .58, .45)
def wtc(f, lo, up):
    for xs, z0, z1 in ((lo, 1.6, 3.6), (up, 5.2, 7.05)):
        for x in xs: f.rect(x - .84, x + .84, z0 - .24, z1 + .24, CS, .03); f.box(x - .98, x + .98, z1 + .24, z1 + .42, CS, .13) if z0 < 3 else None; f.box(x - .92, x + .92, z0 - .36, z0 - .2, CS, .12); f.window(x, z0, z1, 1.12, 2, 2, WHITE, .09)
    f.rect(0, f.L, 0, .72, (.19, .20, .21), .035); f.box(0, f.L, 4.5, 4.72, CS, .12); f.box(-.1, f.L + .1, 8.05, 8.42, CS, .28)
    [f.rect(0 if s_ < 0 else f.L - w, w if s_ < 0 else f.L, .72 + i * .4, .72 + i * .4 + .4, CS, .045) for s_ in (-1, 1) for i in range(18) for w in ((.62, .42)[i % 2],)]
def wtcnavn(f, x, w=4.6): [(f.rect(x - w / 2 + i * .5, x - w / 2 + i * .5 + .44, 4.06, 4.44, (.74, .74, .73), .07), f.label(x - w / 2 + i * .5 + .22, 4.25, .3, .3, .08, c_, '#2a2c30', '')) for i, c_ in enumerate('WTC')]; f.label(x - w / 2 + 1.7 + (w - 1.8) / 2, 4.25, w - 1.8, .42, .07, 'advokaterne', '#f0ede6', '')
wtc(f, [2.1, 8.7], [2.1, 5.4, 8.7]); door(f, 5.4, 1.3, .35, 3.1, (.03, .07, .055), CS, True, 2); f.box(4.4, 6.4, 3.42, 3.66, CS, .2); wtcnavn(f, 5.5)
[(f.rect(x, x + .6, 1.5, 2.5, (.02, .022, .025), .06), f.label(x + .3, 2.3, .5, .15, .08, 'WTC', '#ffffff')) for x in (3.6, 6.7)]; f.label(5.4, 3.28, .26, .18, .12, '24', '#ffffff', '#20263a')
n_ = F[3]; NV = [1.9, 5.0, 8.1, 11.1, 14.1, 17.1]; wtc(n_, NV[1:], NV); wtcnavn(n_, 8.0, 5.2); [n_.window(x, .2, .6, 1.0, 2, 1, WHITE, .07) for x in NV[1:4]]; [n_.box(x - .05, x + .05, 0, 8.0, (.27, .29, .30), .16, .06) for x in (3.4, 15.6)]
g_ = F[2]; wtc(g_, [2.3, 8.7], [2.3, 5.5, 8.7]); wtcnavn(g_, 5.0); g_.rect(4.75, 6.25, .2, 3.4, CS, .03); g_.rect(5.0, 6.0, .3, 3.1, (.05, .07, .07), .05); wtc(F[1], [3, 9, 15], [3, 6, 9, 12, 15])
for y_ in (f, g_):                                                                          # the two gables with their stone edge and attic window
    M_ = y_.L / 2; y_.poly([(0, 8.35), (y_.L, 8.35), (M_, 12.6)], BRICK, 0); y_.rect(M_ - .8, M_ + .8, 9.15, 11.0, CS, .03); y_.window(M_, 9.4, 10.8, 1.05, 2, 2, WHITE, .09)
    [y_.poly([(0, 8.3), (M_, 12.45), (M_, 12.85), (-.35, 8.45)] if s_ < 0 else [(M_, 12.45), (y_.L, 8.3), (y_.L + .35, 8.45), (M_, 12.85)], CS, .2) for s_ in (-1, 1)]; [y_.rect(a_, a_ + 1.5, 8.05, 8.42, CS, .2) for a_ in (0, y_.L - 1.5)]
WTAG = (.115, .070, .048); [h.slope([(*q(M_ + s_ * (L / 2 + .35), -.25), 8.28), (*q(M_ + s_ * (L / 2 + .35), 19.55), 8.28), (*q(M_, 19.55), 12.85), (*q(M_, -.25), 12.85)], WTAG) for s_ in (-1, 1)]
for d_, x_ in ((4.5, .2), (9.5, -.2), (13.5, .2)): h.block([q(M_ + x_ + a_, d_ + b_) for a_, b_ in ((-.35, -.35), (.35, -.35), (.35, .35), (-.35, .35))], 11.8, 13.9, BRICK, BRICK)
[h.slope([(*q(1.1 + .0, d_), 9.75), (*q(1.1, d_ + .8), 9.75), (*q(1.9, d_ + .8), 10.45), (*q(1.9, d_), 10.45)], (.07, .08, .09)) for d_ in (4.6, 6.6, 9.5, 11.5, 14.5)]; slut(h, ('WTC Advokaterne', 'butik', 'lawyer', (254.5, -22.7)))

# ---- the garage with a white roll door south of no. 26 (the low cream house beside it is Søndergade 1, in soender.py)
CR = (.68, .62, .47)
h, q, L, F = box('Skolegade, garage', (276.6, 15.2), (273.7, 3.8), 3.2, 3.1, CR); f = F[0]
f.rect(1.6, 8.0, .02, 2.65, (.76, .76, .73), .04); [f.rect(1.6, 8.0, z, z + .025, (.55, .55, .53), .05) for z in [.25 + i * .24 for i in range(10)]]; f.box(0, L, 2.9, 3.15, (.35, .37, .39), .18)
door(f, 9.6, 1.1, .05, 2.3, CR, WHITE, True); fladt(h, F, 3.1, (.35, .37, .39), FELT); slut(h)

# ---- no. 26: low red brick house with yellow bands, red tile roof and two tall dormers
h, q, L, F = box('Skolegade 26', (284.2, 26.2), (276.8, 15.5), 8.0, 3.35, B(.42, .15, .085)); f = F[0]
[f.rect(0, L, z, z + .09, (.56, .42, .24), .012) for z in (1.15, 2.35)]; f.box(0, L, 3.05, 3.3, DBRICK[:3], .14); f.rect(0, L, 0, .35, (.16, .15, .15), .02)
for x in even(5, L, .5): f.rect(x - .66, x + .66, 2.55, 2.75, (.30, .09, .06), .02); vin(f, [x], .85, 2.55, 1.05, 2, 2, WHITE, .09, STONE)
circle(f, 3.3, 1.9, .2, WHITE, .05); f.label(3.3, 1.9, .3, .2, .06, '26', '#111111')
sadel(h, q, 0, L, 0, 8.0, 3.35, 3.0, RTILE, 'w', B(.42, .15, .085))
for x in (3.6, 9.6): kvist(h, f, x, 3.55, 1.9, 1.55, 2.6, WHITE, (.45, .46, .47), -.5, 3); gable(h, q, x - 1.05, x + 1.05, 5.1, .6, WHITE, (.45, .46, .47), 2.6)
backs(F, [(.9, 2.3)]); slut(h)
h = ny('plankeværk ved nr. 26'); planks(h, (286.0, 29.0), (284.3, 26.4), 2.2, (.33, .32, .29)); lille(h)

# ---- no. 28: grey house set back behind a tall white-washed wooden fence
h = ny('plankeværk ved nr. 28'); WF = (.62, .62, .58)
pts = [(286.1, 29.2), (288.3, 32.6), (290.6, 36.0), (293.2, 39.9), (295.6, 43.4)]
for (a, b), z in zip(zip(pts, pts[1:]), (1.95, 2.35, 2.15, 1.85)): planks(h, b, a, z, WF); post(h, a, z + .1, WF, .09)
lille(h)
# (the house on the corner of Nørregade, no. 2 there, is in noerre.py)

# ---- the cream villa from 1902 on the corner of the side street: black plinth, rounded corner bay, gable and slate roof
h, q, L, F = box('Skolegade, villaen fra 1902', (306.6, 58.8), (301.1, 50.8), 11.0, 6.2, (.72, .62, .45)); f = F[0]; CV = (.78, .76, .70)
def villa_wall(f, X):
    f.rect(0, f.L, 0, 1.45, (.025, .025, .028), .03); f.box(0, f.L, 2.0, 2.18, CV, .12); f.box(-.1, f.L + .1, 6.0, 6.3, CV, .35)
    for x in X:
        vin(f, [x], .4, 1.3, 1.1, 2, 1, WHITE, .09); f.rect(x - .8, x + .8, 2.6, 4.95, CV, .03); f.poly([(x - .9, 4.95), (x + .9, 4.95), (x, 5.55)], CV, .05); vin(f, [x], 2.75, 4.75, 1.1, 2, 3, WHITE, .09, CV)
villa_wall(f, [2.4, 7.4]); villa_wall(F[1], [2.2, 5.5]); door(F[1], 8.8, 1.3, 1.0, 3.6, WOOD, CV, True, 3); arched(F[1], 8.8, 3.6, 3.75, 1.3, WHITE, .55, 2, 1, CV)
g = gable(h, q, .6, L - .6, 6.2, 3.4, (.72, .62, .45), SLATE2, 6.0, CV); vin(g, [2.9, 6.9], 6.5, 8.1, 1.0, 2, 2, WHITE, .08, CV)
circle(f, L / 2, 3.85, .55, CV); circle(f, L / 2, 3.85, .38, (.72, .62, .45), .07); f.label(L / 2, 3.85, .7, .26, .09, '1902', '#8a7c5c')
G.runding(h, F[3], F[3].L - 1.2, 2.3, 1.1, 6.6, (.72, .62, .45), win=(2.75, 4.75), base=(1.45, (.025, .025, .028)), lid=SLATE2)
mansard(h, q, 0, L, 0, 11.0, 6.2, 1.3, 2.0, 1.4, SLATE2); [kvist(h, F[1], x, 6.6, 1.3, 1.3, 1.8, CV, SLATE2, -.3) for x in (3.0, 8.0)]; backs(F[2:3], [(2.7, 4.6)]); slut(h)
# the garage wall and green fence north of the villa
h = ny('mur ved villaen'); f = bar(h, (313.9, 71.6), (310.9, 67.2), .3, 2.9, LBRICK, solid=False); f.rect(1.2, 4.2, 0, 2.2, (.09, .12, .09), .17); [f.rect(1.2, 4.2, z, z + .03, (.05, .07, .05), .18) for z in (.5, 1.0, 1.5)]
planks(h, (310.9, 67.2), (306.9, 59.4), 1.75, (.26, .25, .13)); lille(h)

# ---- nos. 30A-C: red brick flats with brown windows, white panels over the doors and corrugated balconies
RB = B(.40, .13, .075)
h, q, L, F = box('Skolegade 30', (339.4, 110.0), (314.8, 73.2), 10.5, 9.3, RB); f = F[0]; BF = (.11, .065, .045); PANEL = (.66, .67, .66)
f.rect(0, L, 0, .3, (.35, .33, .31), .02)
for i, x in enumerate((7.4, 22.2, 37.0)):                # three stairways
    door(f, x, 1.15, .3, 2.55, BF, BF, True, 1); f.rect(x - .75, x + .75, 2.75, 3.95, PANEL, .04); f.rect(x - .75, x + .75, 5.85, 6.95, PANEL, .04)
    vin(f, [x], 4.0, 5.8, 1.4, 1, 1, BF, .1); vin(f, [x], 7.0, 8.8, 1.4, 1, 1, BF, .1); f.label(x, 2.9, .45, .22, .06, '30' + 'CBA'[i], '#111111')
for x in (2.6, 12.2, 17.4, 27.0, 32.2, 41.8):
    for z0, z1 in ((1.2, 2.7), (4.3, 5.8), (7.3, 8.8)): vin(f, [x], z0, z1, 2.0 if x in (2.6, 17.4, 32.2) else 1.3, 2, 1, BF, .1, (.30, .12, .08))
    vin(f, [x], .25, .85, 1.6, 2, 1, BF, .08)
for x in (2.8, 14.8, 29.6, 42.0):
    for z in (3.35, 6.4):
        f.box(x - 1.7, x + 1.7, z, z + 1.15, (.68, .69, .69), 1.0, .02); linjer(f, x - 1.7, x + 1.7, z + .05, z + 1.1, .14, (.45, .46, .47), 1.005, .035)
        h.quad([f.p(x - 1.7, z, .02), f.p(x - 1.7, z, 1.0), f.p(x + 1.7, z, 1.0), f.p(x + 1.7, z, .02)], (.25, .26, .27))
[f.box(x, x + .1, .3, 9.3, (.40, .42, .43), .12) for x in (9.8, 34.6)]
f.box(-.05, L + .05, 9.2, 9.45, (.13, .13, .14), .35); valm(h, q, 0, L, 0, 10.5, 9.4, 1.5, FELT); backs(F, [(1.2, 2.6), (4.3, 5.7), (7.3, 8.7)]); slut(h)

# ---- no. 36: cream house with a red tile roof and a dormer
h, q, L, F = box('Skolegade 36', (346.9, 119.8), (341.4, 111.5), 10.0, 5.3, (.76, .73, .65)); f = F[0]
f.rect(0, L, 0, .7, (.20, .19, .18), .03); door(f, 2.0, 1.1, .7, 3.0, (.035, .035, .04), WHITE, True, 3); vin(f, [4.7, 7.1, 8.9], 1.5, 3.1, 1.15, 2, 2, WHITE, .08, STONE); vin(f, [2.0, 4.7, 7.1], 3.75, 5.0, 1.0, 2, 1)
f.box(-.05, L + .05, 5.15, 5.35, WHITE, .2); sadel(h, q, 0, L, 0, 10.0, 5.3, 3.2, RTILE, 'w', (.76, .73, .65)); kvist(h, f, 5.0, 5.75, 2.4, 1.3, 2.4, WHITE, RTILE, -.6, 3); backs(F, [(1.5, 3.0)]); slut(h)

# ---- nos. 38-42: brown-grey rendered house with carved portals, a white house and the red brick corner at Engboulevarden
def portal(f, x, c, dc):
    door(f, x, 1.3, .9, 3.0, dc, c, True, 3); arched(f, x, 3.0, 3.25, 1.3, WHITE, .7, 2, 1, c)
    [f.box(x + s_ * 1.05 - .16, x + s_ * 1.05 + .16, 0, 3.5, c, .16) for s_ in (-1, 1)]; circle(f, x, 4.5, .55, c, .08); circle(f, x, 4.5, .3, GLASS, .1)
def klassisk(name, a, b, wall, plinth, trim, e, portals, n, dc=(.07, .10, .16)):
    h, q, L, F = box(name, a, b, 10.5, e, wall); f = F[0]
    f.rect(0, L, 0, 1.45, plinth, .03); f.box(0, L, 1.45, 1.65, trim, .14); f.box(-.05, L + .05, e - .25, e + .05, trim, .3)
    for x in even(n, L, .4):
        if all(abs(x - p_) > 1.5 for p_ in portals):
            vin(f, [x], .45, 1.25, 1.0, 2, 1); vin(f, [x], 2.4, 4.2, 1.15, 2, 2, WHITE, .09, trim)
        for z0, z1 in ((5.25, 7.0), (7.9, e - .5)): f.rect(x - .72, x + .72, z1, z1 + .18, trim, .05); vin(f, [x], z0, z1, 1.15, 2, 2, WHITE, .09, trim)
    for p_ in portals: portal(f, p_, trim, dc)
    mansard(h, q, 0, L, 0, 10.5, e, 1.4, 2.0, 1.2, SLATE2); [kvist(h, f, x, e + .3, 1.3, 1.35, 2.0, trim[:3], SLATE2, -.35) for x in even(max(2, n // 2), L, 1.0)]
    backs(F, [(2.4, 4.0), (5.3, 6.9), (7.9, 9.3)]); slut(h)
klassisk('Skolegade 38', (355.7, 134.3), (347.5, 122.1), (.27, .22, .15), (.14, .13, .11), (.33, .29, .21), 9.9, [1.8, 12.9], 5)
klassisk('Skolegade 40', (359.5, 140.1), (355.7, 134.3), (.72, .71, .67), (.30, .30, .29), (.60, .59, .55), 9.6, [5.5], 3, (.22, .14, .09))
h, q, L, F = box('Skolegade 42', (364.3, 147.2), (359.5, 140.1), 11.0, 10.3, BRICK); f = F[0]
f.rect(0, L, 0, 1.2, (.30, .28, .27), .02)
for x in (2.1, 5.4, 7.4):
    vin(f, [x], .35, 1.05, 1.0, 2, 1)
    for z0, z1 in ((2.0, 3.7), (4.9, 6.6), (7.8, 9.5)): vin(f, [x], z0, z1, 1.1, 2, 2, WHITE, .09, STONE)
for s_ in (F[1],):
    for x in even(3, s_.L, .5):
        for z0, z1 in ((2.0, 3.7), (4.9, 6.6), (7.8, 9.5)): vin(s_, [x], z0, z1, 1.1, 2, 2, WHITE, .09, STONE)
valm(h, q, 0, L, 0, 11.0, 10.3, 2.2, FELT); backs(F[2:], [(2.0, 3.6), (4.9, 6.5)]); slut(h)

# ================================================================== the west side, from the south
# ---- no. 1: the brick block from the 1970s with a drive-through
h, q, L, F = box('Skolegade 1', (267.3, -148.0), (261.2, -109.0), 11.0, 10.2, B(.34, .115, .075)); f = F[0]; PB = (.19, .10, .105)
f.rect(0, 26.0, 3.9, 9.6, (.16, .12, .125), .015)
for x in even(8, 26.0):
    for z0, z1 in ((4.5, 6.1), (7.6, 9.2)): vin(f, [x], z0, z1, 1.5, 2, 1, (.30, .30, .31), .08)
[f.box(x, x + .38, 0, 9.9, PB, .2) for x in (0, 6.3, 12.6, 18.9, 25.6)]; f.box(0, 26.0, 3.45, 3.8, PB, .25)
for a_, b_ in ((.6, 6.1), (6.9, 12.4), (19.5, 25.4)):
    f.rect(a_, b_, .5, 3.3, (.30, .30, .30), .04); f.rect(a_ + .08, b_ - .08, .6, 2.75, (.50, .47, .36), .05); linjer(f, a_, b_, 2.75, 3.25, .1, (.12, .12, .12), .06, .04); [f.rect(a_ + .08, b_ - .08, z, z + .02, (.30, .29, .22), .06) for z in [.7 + i * .12 for i in range(17)]]
f.rect(13.6, 18.2, 0, 3.35, (.025, .02, .02), .05); f.box(13.4, 18.4, 3.35, 3.5, PB, .3)
for x in (28.3, 30.9, 33.5, 36.1):
    for z0, z1 in ((1.1, 2.7), (4.5, 6.1), (7.6, 9.2)): vin(f, [x], z0, z1, 1.2, 2, 1, (.30, .30, .31), .08, STONE)
f.box(39.0, 39.2, 0, 10.2, (.12, .10, .10), .1); fladt(h, F, 10.2, PB, FELT); backs(F, [(1.0, 2.5), (4.5, 6.0), (7.6, 9.0)]); slut(h)

# ---- nos. 3A-B: the old school in yellow brick with stone frames and round medallions
h, q, L, F = box('Skolegade 3', (259.9, -102.0), (253.1, -70.2), 13.0, 8.9, B(.44, .33, .16)); f = F[0]; TR = (.40, .33, .20); PL = (.23, .15, .09)
f.rect(0, L, 0, 1.1, PL, .03); f.box(0, L, 1.1, 1.25, TR, .12); f.box(0, L, 4.6, 4.8, TR, .14); f.box(-.1, L + .1, 8.55, 8.95, TR, .35); [f.box(x, x + .14, 8.25, 8.55, TR, .2) for x in [i * .5 for i in range(int(L * 2))]]
for k, x in enumerate(even(7, L, .5)):
    f.rect(x - 1.3, x + 1.3, 1.55, 4.15, TR, .025); vin(f, [x], 1.75, 3.95, 2.1, 4, 2, WHITE, .09, TR)
    if k in (1, 5): arched(f, x, 5.4, 6.9, 1.1, (.44, .33, .16), .55, 1, 1, TR)
    else: f.rect(x - 1.05, x + 1.05, 5.25, 7.85, TR, .025); vin(f, [x], 5.45, 7.65, 1.7, 3, 3, WHITE, .09, TR)
    circle(f, x, 8.1, .3, TR, .05); circle(f, x, 8.1, .2, PL, .07)
[f.box(x - .2, x + .2, 1.2, 8.55, B(.44, .33, .16)[:3], .1) for x in [i * L / 7 * .96 + .35 for i in range(8)]]
valm(h, q, 0, L, 0, 13.0, 8.95, 2.8, SLATE2); backs(F, [(1.7, 3.8), (5.4, 7.5)], 1.5); slut(h)

# ---- no. 5: grey rendered school building with arched windows on a granite plinth
GS = (.34, .32, .28)
h, q, L, F = box('Skolegade 5', (253.0, -62.3), (248.4, -41.6), 13.0, 9.0, GS); f = F[0]; TR = (.45, .43, .37)
f.rect(0, L, 0, 1.6, (.20, .15, .12), .04); [f.rect(0, L, z, z + .03, (.10, .08, .07), .05) for z in (.55, 1.1)]; [f.rect(i * 1.1 + (.5 if z else 0), i * 1.1 + (.5 if z else 0) + .03, z, z + .55, (.10, .08, .07), .05) for i in range(int(L / 1.1)) for z in (0, .55, 1.1)]
f.box(0, L, 1.6, 1.8, TR, .18); f.box(-.1, L + .1, 8.7, 9.05, TR, .35)
for x in even(5, L, .5):
    arched(f, x, 2.35, 3.75, 1.9, WHITE, .6, 4, 2, TR); f.rect(x - 1.1, x + 1.1, 4.85, 5.35, TR, .03); arched(f, x, 5.8, 7.5, 1.5, WHITE, .65, 3, 3, TR)
[f.box(x - .22, x + .22, 1.8, 8.7, TR, .1) for x in [i * L / 5 * .95 + .5 for i in range(6)]]
valm(h, q, 0, L, 0, 13.0, 9.05, 2.6, SLATE2); backs(F, [(2.4, 3.8), (5.8, 7.6)], 1.4); slut(h)
# the covered bridge across to the next building
h = ny('gangbroen ved nr. 5'); a_, b_ = (247.2, -41.4), (246.0, -36.2)
for p_, q__ in ((a_, b_), (b_, a_)):
    f = h.face(p_, q__); f.rect(0, f.L, 3.5, 6.2, LBRICK, 0); f.box(0, f.L, 3.4, 3.6, STONE, .1); [f.window(x, 4.4, 5.8, 1.1, 2, 2, WHITE, .08, .02) for x in even(4, f.L)]; f.box(0, f.L, 6.1, 6.35, SLATE2, .2)
h.lid([(247.2, -41.4), (246.0, -36.2), (242.0, -37.0), (243.2, -42.2)], 6.3, FELT, True); lille(h)

# ---- the big red brick building with the rounded corner and the balcony portal
h = ny('Skolegade, den røde hjørnebygning'); HB = B(.37, .115, .07); TR = (.30, .27, .22)
R = [(247.3, -35.7), (244.4, -20.2), (243.3, -17.2), (241.4, -15.1), (238.6, -13.9), (227.2, -12.1), (224.6, -26.6), (227.0, -39.2), (239.2, -37.2)]
h.parts = [Polygon(R)]
for i, (a, b) in enumerate(zip(R, R[1:] + R[:1])):
    f = h.face(a, b); L = f.L; f.rect(0, L, 0, 11.4, HB); f.rect(0, L, 0, 1.3, (.17, .14, .12), .035); f.box(0, L, 1.3, 1.45, STONE, .12)
    if i in (1, 2, 3):                                  # the curved corner
        vin(f, [L / 2], 2.4, 4.3, 1.1, 2, 3, WHITE, .09, STONE); [vin(f, [L / 2], z0, z1, 1.1, 2, 3, WHITE, .09, STONE) for z0, z1 in ((5.6, 7.6), (8.6, 10.3))]
    elif i != 6 and i != 7:
        for x in even(max(1, round(L / 2.6)), L, .2):
            vin(f, [x], .35, 1.1, 1.0, 2, 1, WHITE, .08); vin(f, [x], 2.3, 4.3, 1.25, 2, 3, WHITE, .09, STONE)
            vin(f, [x], 5.6, 7.6, 1.2, 2, 3, WHITE, .09, STONE); f.poly([(x - .85, 7.75), (x + .85, 7.75), (x, 8.15)], TR, .05); vin(f, [x], 8.6, 10.3, 1.2, 2, 2, WHITE, .09, STONE)
    [f.rect(0, L, z, z + .09, (.20, .07, .05), .012) for z in (1.9, 2.55, 3.2, 3.85, 4.5)]; f.box(-.05, L + .05, 4.75, 4.95, TR, .16); f.box(-.1, L + .1, 10.7, 11.45, (.10, .09, .085), .4)
f = h.face(R[2], R[3]); door(f, f.L / 2, 1.3, .6, 3.3, WOOD, STONE, True, 3); arched(f, f.L / 2, 3.3, 3.45, 1.3, WHITE, .5, 2, 1, STONE)
[post(h, f.p(f.L / 2 + s_ * 1.1, 0, .7)[:2], 4.3, STONE, .2) for s_ in (-1, 1)]; f.box(f.L / 2 - 1.5, f.L / 2 + 1.5, 4.3, 4.65, STONE, 1.05, 0); G.baluster(h, f, f.L / 2 - 1.5, f.L / 2 + 1.5, 4.65, .8, STONE, 1.05)
h.lid(R, 11.3, FELT, True); slut(h)

# ---- the red painted house with its gable to the street
RP = (.37, .075, .07)
h, q, L, F = box('Skolegade 15', (273.4, 29.5), (276.8, 34.5), 15.0, 5.3, RP); f = F[0]
g = gable(h, q, 0, L, 5.3, 2.3, RP, SLATE2, 15.0, (.04, .035, .035)); f.rect(0, L, 0, .35, (.10, .09, .09), .02)
vin(f, [1.5, 4.0], 1.15, 2.95, 1.1, 2, 3, WHITE, .09, (.05, .04, .04)); vin(f, [1.5, 4.0], 4.1, 5.7, 1.0, 2, 3, WHITE, .09, (.05, .04, .04)); f.rect(.9, 4.9, 3.35, 3.7, (.76, .76, .73), .05)
door(f, L - .75, .9, .2, 2.6, (.76, .76, .73), WHITE, True, 1); sadel(h, q, 0, L, 0, 15.0, 5.25, 2.3, SLATE2, 'd', RP, .2); backs(F, [(1.1, 2.6)]); slut(h)
# ---- the yellow wall with three white gates, and the yellow house behind
h = ny('portene ved nr. 17'); YG = (.66, .47, .18); f = bar(h, (277.0, 34.7), (280.2, 39.3), .25, 2.75, YG)
for x, w_ in ((.95, 1.3), (2.45, 1.3), (4.35, 2.0)): f.rect(x - w_ / 2, x + w_ / 2, 0, 2.3, (.74, .74, .71), .15); f.rect(x - .02, x + .02, 0, 2.3, (.45, .45, .43), .16)
f.box(0, f.L, 2.75, 2.95, RTILE, .25, -.25); slut(h)
# the tall yellow wing behind it, with its gable to Rosenvaenget, is in rosen2.py
# ---- no. 17: low yellow house with a diamond window and a dormer
h, q, L, F = box('Skolegade 17', (280.3, 39.4), (285.0, 46.1), 6.5, 3.2, (.70, .47, .15)); f = F[0]
f.rect(0, L, 0, .4, (.12, .11, .10), .02); vin(f, [1.5, 4.2], 1.1, 2.5, 1.6, 3, 2, WHITE, .09, STONE)
f.poly([(6.3, 1.95), (6.85, 1.4), (7.4, 1.95), (6.85, 2.5)], WHITE, .04); f.poly([(6.45, 1.95), (6.85, 1.55), (7.25, 1.95), (6.85, 2.35)], GLASS, .06); f.rect(6.83, 6.87, 1.55, 2.35, WHITE, .07); f.rect(6.45, 7.25, 1.93, 1.97, WHITE, .07)
sadel(h, q, 0, L, 0, 6.5, 3.2, 3.0, RTILE, 'w', (.70, .47, .15)); kvist(h, f, 4.6, 3.5, 2.2, 1.35, 2.4, WHITE, (.30, .31, .32), -.5, 3); backs(F, [(1.1, 2.4)]); slut(h)

# ---- the grey house on the other corner of Rosenvaenget, and the low grey wing with a dormer
GH = (.34, .33, .29)
h, q, L, F = box('Skolegade 23, det grå hus', (292.2, 55.7), (296.5, 62.0), 9.0, 5.2, GH); f = F[0]
g = gable(h, q, 0, L, 5.2, 2.4, GH, RTILE, 9.0, (.45, .44, .40)); f.rect(0, L, 0, .5, (.06, .06, .06), .02)
vin(f, [2.2, 5.4], 1.3, 3.0, 1.1, 2, 3, WHITE, .09, STONE); vin(f, [2.2, 5.4], 4.1, 5.7, 1.1, 2, 3, WHITE, .09, STONE)
door(F[3], 2.0, 1.0, .2, 2.5, (.76, .76, .73)); vin(F[3], [6.0], 4.1, 5.5, 1.3, 2, 2); sadel(h, q, 0, L, 0, 9.0, 5.15, 2.4, RTILE, 'd', GH, .2); backs(F[1:3], [(1.3, 2.9)]); slut(h)
h, q, L, F = box('Skolegade 23, lav fløj', (296.7, 62.4), (298.4, 65.2), 8.0, 3.4, GH); f = F[0]
vin(f, [.9, 2.4], 1.3, 3.0, 1.05, 2, 3, WHITE, .09, STONE); f.rect(0, L, 0, .5, (.06, .06, .06), .02); sadel(h, q, 0, L, 0, 8.0, 3.4, 2.8, RTILE, 'w', GH, 0); kvist(h, f, L / 2, 3.75, 2.0, 1.3, 2.4, (.25, .26, .27), (.25, .26, .27), -.5, 3); slut(h)
# ---- no. 23: the yellow house with a tall gabled middle
YH = (.70, .50, .17)
h, q, L, F = box('Skolegade 23', (298.5, 65.4), (301.0, 70.7), 9.0, 5.6, YH); f = F[0]
g = gable(h, q, 0, L, 5.6, 1.5, YH, RTILE, 5.0, WHITE); f.rect(0, L, 0, .5, (.03, .03, .032), .02)
vin(f, [2.2], 1.3, 3.0, 2.9, 3, 1, WHITE, .09, STONE); door(f, L - .8, .95, .35, 2.75, (.76, .76, .73), WHITE, True, 2); vin(f, [L / 2 - .3], 4.0, 5.45, 1.7, 3, 2, WHITE, .09, STONE); f.label(L - 1.7, 2.6, .3, .2, .05, '23', '#111111')
f.box(-.05, L + .05, 3.55, 3.7, WHITE, .12); sadel(h, q, 0, L, 0, 9.0, 3.6, 3.0, RTILE, 'w', YH, 0); backs(F[1:], [(1.3, 2.9)]); slut(h)

# ---- the red brick house with a shaped gable, its garage, and the small red house
h, q, L, F = box('Skolegade, garage ved nr. 25', (301.2, 71.3), (303.2, 74.2), 6.0, 3.0, DBRICK); f = F[0]
f.rect(.25, L - .25, 0, 2.55, (.76, .76, .73), .04); [f.rect(.25, L - .25, z, z + .02, (.55, .55, .53), .05) for z in (.6, 1.2, 1.8)]; fladt(h, F, 3.0, SLATE2, FELT); slut(h)
h, q, L, F = box('Skolegade 25, rødstenshuset', (303.3, 74.4), (306.9, 79.6), 11.0, 5.9, DBRICK); f = F[0]
g = gable(h, q, 0, L, 5.9, 3.3, DBRICK, TILEB, 8.0, (.50, .46, .40), 'karn'); circle(g, L / 2, 8.1, .32, WHITE, .06); circle(g, L / 2, 8.1, .22, GLASS, .08)
f.rect(0, L, 0, .9, (.36, .34, .31), .03); arched(f, 4.3, 1.7, 3.0, 1.7, WHITE, .75, 3, 2, (.50, .46, .40)); door(f, 1.4, 1.0, 1.0, 3.1, (.76, .76, .73), WHITE, True, 3); vin(f, [1.9, 4.4], 4.1, 5.7, 1.0, 2, 3, WHITE, .09, STONE)
f.box(-.05, L + .05, 3.75, 3.95, (.50, .46, .40), .1); sadel(h, q, 0, L, 0, 11.0, 5.85, 2.9, TILEB, 'd', DBRICK, .15); backs(F, [(1.4, 3.0)]); slut(h)
h = ny('porten ved nr. 27'); planks(h, (307.2, 80.0), (308.7, 82.1), 2.4, (.14, .08, .05)); lille(h)
h, q, L, F = box('Skolegade 27, det lille røde hus', (308.9, 82.3), (313.6, 90.3), 8.0, 4.1, BRICK); f = F[0]
f.rect(0, L, 0, .45, (.025, .025, .028), .03); f.box(0, L, 1.0, 1.15, WHITE, .1); f.box(0, L, 3.75, 3.95, WHITE, .18)
arched(f, 2.2, 1.6, 2.8, 1.8, WHITE, .5, 3, 2); vin(f, [5.2, 7.0], 1.55, 3.1, .95, 2, 2, WHITE, .09, STONE)
sadel(h, q, 0, L, 0, 8.0, 4.1, 2.6, RTILE, 'w', BRICK, 0)
h.block([q(4.4, -.04), q(L, -.04), q(L, 2.6), q(4.4, 2.6)], 4.0, 6.0, BRICK); g = h.face(q(4.4, -.04), q(L, -.04)); vin(g, [g.L / 2], 4.3, 5.7, 1.4, 2, 3); sadel(h, q, 4.4, L, -.04, 2.6, 6.0, .8, RTILE, 'w', BRICK, .2); backs(F, [(1.5, 3.0)]); slut(h)

# ---- Nykoebing F. Realskole: the yellow house on Skolegade with its entrance in the end towards Holchsgade
h, q, L, F = box('Nykøbing F. Realskole, Skolegade 29', (313.6, 90.3), (326.6, 107.6), 13.0, 8.7, YB); f, nb, bk, sb = F; TR = (.76, .73, .64); PL = (.025, .025, .028)
def skole_wall(f, bays, joints=True):
    f.rect(0, f.L, 0, 1.25, PL, .03); f.box(0, f.L, 1.25, 1.45, TR, .14); f.box(0, f.L, 4.75, 4.98, TR, .2); f.box(-.15, f.L + .15, 8.35, 8.75, TR, .4)
    if joints: [f.rect(0, f.L, z, z + .045, (.52, .36, .13), .012) for z in (1.9, 2.4, 2.9, 3.4, 3.9, 4.4)]
    for x, big in bays:
        w_ = 2.3 if big else 1.2; vin(f, [x], .25, 1.1, w_, 4 if big else 2, 2, WHITE, .07)
        if big:
            [f.poly([(x + 1.33 * math.cos(t), 3.55 + .85 * math.sin(t)), (x + 1.75 * math.cos(t), 3.55 + 1.2 * math.sin(t)), (x + 1.75 * math.cos(t + .03), 3.55 + 1.2 * math.sin(t + .03)), (x + 1.33 * math.cos(t + .03), 3.55 + .85 * math.sin(t + .03))], (.52, .36, .13), .02) for t in [i * math.pi / 8 for i in range(1, 8)]]
            arched(f, x, 2.05, 3.55, 2.3, WHITE, .7, 5, 3)
        else: vin(f, [x], 2.05, 4.25, 1.2, 2, 4, WHITE, .08, TR)
        f.rect(x - w_ / 2 - .14, x + w_ / 2 + .14, 5.55, 7.85, TR, .03); vin(f, [x], 5.7, 7.7, w_, 6 if big else 2, 4, WHITE, .07, TR)
    [f.box(x, x + .1, .2, 8.4, (.45, .46, .47), .14) for x in (.45, f.L - .55)]
skole_wall(f, [(3.0, 1), (7.4, 1), (10.9, 0), (13.4, 0), (18.4, 1)])
nb_c = 9.6; skole_wall(nb, [], True)                 # the gable end on Holchsgade: entrance, lettering and round window
nb.box(nb_c - 1.7, nb_c + 1.7, 0, 5.0, YB, .35); [nb.box(nb_c + s_ * 1.35 - .18, nb_c + s_ * 1.35 + .18, 1.0, 4.45, TR, .48) for s_ in (-1, 1)]; nb.box(nb_c - 1.75, nb_c + 1.75, 4.45, 4.75, TR, .55)
h.slope([nb.p(nb_c - 2.0, 4.75, .95), nb.p(nb_c + 2.0, 4.75, .95), nb.p(nb_c + 1.2, 5.45, .05), nb.p(nb_c - 1.2, 5.45, .05)], SLATE2); [h.slope([nb.p(nb_c + s_ * 2.0, 4.75, .95), nb.p(nb_c + s_ * 2.0, 4.75, 0), nb.p(nb_c + s_ * 1.2, 5.45, .05), nb.p(nb_c + s_ * 1.2, 5.45, .05)], SLATE2) for s_ in (-1, 1)]
nb.rect(nb_c - .75, nb_c + .75, .65, 3.9, WHITE, .37); nb.rect(nb_c - .62, nb_c - .04, .75, 2.95, (.55, .55, .52), .39); nb.rect(nb_c + .04, nb_c + .62, .75, 2.95, (.55, .55, .52), .39); [nb.rect(nb_c + s_ * .5 - .08, nb_c + s_ * .16 + .08, z, z + .45, GLASS, .4) for s_ in (-.66, 1) for z in (1.8, 2.35)]; nb.rect(nb_c - .62, nb_c + .62, 3.1, 3.8, GLASS, .39)
[nb.box(nb_c - 1.2, nb_c + 1.2, 0, .65 - i * .21, (.40, .39, .37), .65 + i * .3, .35) for i in range(3)]
arched(nb, nb_c, 5.75, 6.2, 1.8, WHITE, .55, 5, 1, TR); circle(nb, nb_c, 7.65, .52, TR, .05); circle(nb, nb_c, 7.65, .38, GLASS, .07); nb.rect(nb_c - .38, nb_c + .38, 7.63, 7.67, WHITE, .09); nb.rect(nb_c - .02, nb_c + .02, 7.27, 8.03, WHITE, .09)
nb.label(4.6, 3.65, 5.6, .62, .06, 'Nykøbing F. Realskole', '#f4f0e0'); nb.rect(5.0, 6.0, 1.5, 2.9, (.12, .25, .20), .05); vin(nb, [2.6, 5.5], .25, 1.1, 1.0, 2, 1)
skole_wall(sb, [(3.5, 0), (9.0, 0)], True); skole_wall(bk, [(3.0, 1), (7.4, 0), (11.0, 0), (15.0, 1), (19.0, 0)], False)
mansard(h, q, 0, L, 0, 13.0, 8.75, 1.5, 2.3, 1.5, SLATE2)
for x in (3.6, 8.4, 13.2, 18.0):
    for w_ in (f, bk): kvist(h, w_, x, 9.05, 1.5, 1.5, 2.2, TR, SLATE2, -.4)
[h.block([q(x - .4, 5.9), q(x + .4, 5.9), q(x + .4, 6.7), q(x - .4, 6.7)], 11.5, 13.6, (.62, .60, .55), (.2, .2, .2)) for x in (6.0, 15.5)]
slut(h, ('Nykøbing F. Realskole', 'kultur', 'school', (321.0, 100.5)))

# ---- the main building towards the school yard: two floors, a middle bay with a balcony and a clock, black tiled hipped roof
h, q, L, F = box('Nykøbing F. Realskole, hovedbygningen', (303.6, 108.0), (278.0, 125.5), 12.5, 8.0, YB); f, nb, bk, sb = F
def hoved(f, X):
    f.rect(0, f.L, 0, .55, PL, .03); f.box(0, f.L, 4.1, 4.3, TR, .16); f.box(-.15, f.L + .15, 7.7, 8.05, TR, .4)
    [f.rect(0, f.L, z, z + .045, (.52, .36, .13), .012) for z in (1.1, 1.6, 2.1, 2.6, 3.1, 3.6)]
    for x in X: arched(f, x, 1.2, 2.9, 1.7, WHITE, .45, 4, 3); f.rect(x - .82, x + .82, 4.7, 7.1, TR, .03); vin(f, [x], 4.85, 6.95, 1.35, 3, 3, WHITE, .08, TR)
M = L / 2; hoved(f, [2.4, 6.2, L - 6.2, L - 2.4])
f.box(M - 4.6, M + 4.6, 0, 8.0, YB, .3)
for x in (M - 2.9, M + 2.9):
    vin(f, [x], 1.3, 3.2, 1.0, 2, 3, WHITE, .08, TR); vin(f, [x], 4.85, 6.95, 1.35, 3, 3, WHITE, .08, TR)
door(f, M, 1.8, .2, 3.3, (.76, .76, .73), TR, True, 1); f.rect(M - 1.6, M + 1.6, .2, 3.6, TR, .31); f.rect(M - .9, M + .9, .2, 3.25, WHITE, .33); [f.rect(M + s_ * .45 - .28, M + s_ * .45 + .28, 1.2, 2.9, GLASS, .35) for s_ in (-1, 1)]
f.box(M - 2.0, M + 2.0, 3.9, 4.2, TR, 1.0, .3); G.baluster(h, f, M - 2.0, M + 2.0, 4.2, .75, TR, 1.0)
[vin(f, [M + s_ * .8], 4.85, 6.95, 1.0, 2, 3, WHITE, .08, TR) for s_ in (-1.45, 1.45)]; circle(f, M, 6.3, .62, WHITE, .34); circle(f, M, 6.3, .5, (.05, .09, .18), .36); f.rect(M - .025, M + .025, 6.3, 6.7, (.75, .65, .30), .38); f.rect(M, M + .3, 6.28, 6.32, (.75, .65, .30), .38)
hoved(nb, even(3, nb.L, .8)); hoved(sb, even(3, sb.L, .8)); hoved(bk, even(7, bk.L, 1.0))
valm(h, q, 0, L, 0, 12.5, 8.05, 3.6, (.022, .024, .032), .5)
[h.block([q(x - .4, 5.8), q(x + .4, 5.8), q(x + .4, 6.6), q(x - .4, 6.6)], 10.5, 12.6, (.30, .10, .06), (.2, .2, .2)) for x in (6.0, L - 6.0)]
slut(h)
# ---- the school yard: the white fence with its posts towards Holchsgade, the hedge, the flagpole, benches and games painted on the asphalt
h = ny('Realskolen, hegnet'); POST = (.62, .36, .30)
for a, b in (((314.3, 116.2), (310.6, 121.6)), ((310.6, 121.6), (307.4, 125.6))):
    picket(h, a, b)
for p_ in ((314.3, 116.2), (310.6, 121.6), (307.4, 125.6)): post(h, p_, 1.55, POST); h.block([(p_[0] - .23, p_[1] - .23), (p_[0] + .23, p_[1] - .23), (p_[0] + .23, p_[1] + .23), (p_[0] - .23, p_[1] + .23)], 1.55, 1.72, (.62, .60, .52))
h.parts = [Polygon([(314.3, 116.0), (314.6, 116.4), (307.7, 125.8), (307.4, 125.4)])]; h.foot = h.parts[0]; h.clear = h.foot; h.pois = []
h.trees = [(270.0, 139.5, .7)]
h = ny('Realskolen, gården')
u = (-.825, .565); n_ = (.565, .825); at = lambda s, d: (303.6 + u[0] * s + n_[0] * d, 108.0 + u[1] * s + n_[1] * d)          # s along the main building, d out into the yard
for s0, s1 in ((1.0, 11.0), (20.5, 30.0)): haek(h, at(s0, 2.6), at(s1, 2.6), .8, .9, seed=int(s0) + 3)
for s_ in (4.0, 9.0, 23.0, 28.0): bar(h, at(s_ - .9, 3.6), at(s_ + .9, 3.6), .4, .45, WOOD, solid=False); bar(h, at(s_ - .9, 3.4), at(s_ + .9, 3.4), .08, .85, WOOD, solid=False)
p_ = at(17.5, 6.5); post(h, p_, 8.5, WHITE, .06); g = h.face(p_, (p_[0] + u[0] * 1.3, p_[1] + u[1] * 1.3))
for y in (g, h.face((p_[0] + u[0] * 1.3, p_[1] + u[1] * 1.3), p_)): y.rect(0, 1.3, 7.5, 8.4, (.03, .28, .09), .01); circle(y, .65, 7.95, .22, WHITE, .02)
def mal(pts, c): h.slope([(*at(s, d), .09) for s, d in pts], c)
for i in range(4):                                       # hopscotch
    for j in range(2): s, d = 3.0 + i * .75, 7.2 + j * .75; mal([(s, d), (s + .68, d), (s + .68, d + .68), (s, d + .68)], ((.75, .55, .05), (.05, .20, .55), (.55, .08, .07), (.06, .35, .12))[(i + j) % 4])
for s0, d0, w_, l_ in ((10.5, 6.8, 5.5, 4.0), (21.0, 6.5, 6.0, 4.5)):        # court lines
    for a_, b_, c_, d_ in ((s0, d0, s0 + w_, d0 + .08), (s0, d0 + l_, s0 + w_, d0 + l_ + .08), (s0, d0, s0 + .08, d0 + l_), (s0 + w_, d0, s0 + w_ + .08, d0 + l_), (s0 + w_ / 2, d0, s0 + w_ / 2 + .08, d0 + l_)): mal([(a_, b_), (c_, b_), (c_, d_), (a_, d_)], (.72, .72, .66) if s0 < 15 else (.05, .35, .30))
lille(h)

# ---- nos. 31-33: red brick with a curved gable and a white bay at the corner of Holchsgade
h, q, L, F = box('Skolegade 31-33', (335.2, 118.7), (346.9, 136.1), 9.5, 9.6, BRICK); f, nb, bk, sb = F
f.rect(0, L, 0, 1.1, (.27, .24, .22), .03); f.box(-.05, L + .05, 9.3, 9.65, DBRICK[:3], .3)
for x in (8.6, 11.6, 15.4, 18.8):
    vin(f, [x], .3, 1.0, 1.0, 2, 1)
    for z0, z1 in ((2.1, 3.8), (4.8, 6.5), (7.4, 8.9)): f.rect(x - .7, x + .7, z1, z1 + .2, (.28, .08, .05), .03); vin(f, [x], z0, z1, 1.15, 2, 2, WHITE, .09, STONE)
door(f, 13.5, 1.1, .7, 3.0, WOOD, DBRICK[:3], True, 3)
g = gable(h, q, 0, 6.6, 9.6, 3.6, BRICK, TILEB, 5.0, (.62, .60, .55), 'karn'); circle(g, 3.3, 12.2, .35, WHITE, .06); circle(g, 3.3, 12.2, .25, GLASS, .08)
for x in (1.0, 5.6):
    for z0, z1 in ((2.1, 3.8), (4.8, 6.5), (7.4, 8.9)): vin(f, [x], z0, z1, .8, 1, 2, WHITE, .09, STONE)
B_ = [f.p(2.0, 0, 0)[:2], f.p(2.5, 0, .75)[:2], f.p(4.1, 0, .75)[:2], f.p(4.6, 0, 0)[:2]]
for a, b in zip(B_, B_[1:]):
    w_ = h.face(a, b); w_.rect(0, w_.L, 3.9, 10.0, (.74, .74, .71))
    for z0, z1 in ((4.6, 6.4), (7.4, 9.2)): w_.window(w_.L / 2, z0, z1, w_.L - .18, 2 if w_.L > 1.2 else 1, 3, WHITE, .07, .03)
    w_.box(0, w_.L, 3.7, 3.95, DBRICK[:3], .12); w_.box(0, w_.L, 10.0, 10.2, (.45, .46, .47), .14)
h.lid(B_, 10.2, (.45, .46, .47), True)
for w_ in (nb, bk, sb):
    for x in even(max(1, int(w_.L // 3)), w_.L, .3):
        for z0, z1 in ((2.1, 3.8), (4.8, 6.5), (7.4, 8.9)): vin(w_, [x], z0, z1, 1.1, 2, 2, WHITE, .09, STONE)
sadel(h, q, 0, L, 0, 9.5, 9.6, 3.2, TILEB, 'w', BRICK, .15); [kvist(h, f, x, 10.05, 1.5, 1.4, 2.2, WHITE, TILEB, -.5) for x in (9.2, 13.8, 18.4)]; slut(h)
# the wing along Holchsgade
h, q, L, F = box('Skolegade 31, fløjen mod Holchsgade', (308.0, 133.0), (327.4, 120.0), 9.0, 9.0, BRICK); f = F[0]
f.rect(0, L, 0, 1.1, (.27, .24, .22), .03); f.box(-.05, L + .05, 8.7, 9.05, DBRICK[:3], .25)
for x in even(7, L, .5):
    for z0, z1 in ((2.0, 3.6), (4.6, 6.2), (7.0, 8.4)): vin(f, [x], z0, z1, 1.1, 2, 2, WHITE, .09, STONE)
sadel(h, q, 0, L, 0, 9.0, 9.0, 2.8, TILEB, 'w', BRICK, 0); backs(F, [(2.0, 3.6), (4.6, 6.2)]); slut(h)

# ---- no. 35: red brick flats on the corner of Engboulevarden, with Curting's driving school
h, q, L, F = box('Skolegade 35', (349.5, 140.1), (358.1, 153.0), 11.5, 11.6, B(.34, .11, .07)); f = F[0]
f.rect(0, L, 0, .7, (.30, .28, .27), .02); f.box(-.05, L + .05, 11.4, 11.65, DARK, .3)
for x, w_ in ((2.2, 2.2), (6.2, 1.2), (10.0, 2.2), (13.8, 1.2)):
    for k, (z0, z1) in enumerate(((1.2, 2.6), (3.9, 5.4), (6.7, 8.2), (9.5, 11.0))):
        if k == 0 and x > 9: continue
        vin(f, [x], z0, z1, w_, 3 if w_ > 2 else 2, 1, WHITE, .09, (.28, .12, .09))
        if k and w_ > 2:
            [f.box(x + .25 + i * .14, x + .28 + i * .14, z0 - .1, z0 + .95, BLACK, .14, .11) for i in range(6)]; f.box(x + .22, x + 1.1, z0 + .95, z0 + 1.0, BLACK, .16, .1)
door(f, 6.2, 1.05, .3, 2.7, (.10, .14, .11), WHITE, True, 1)
f.rect(8.9, 12.7, .8, 2.75, WHITE, .05); f.rect(9.05, 12.55, .95, 2.6, GLASS, .07); f.label(10.8, 2.3, 3.0, .32, .09, 'Curting', '#ffffff', '#111111'); f.label(10.8, 1.25, 3.0, .28, .09, 'Køreskolen Curting', '#111111', '#eeeeee')
f.label(13.2, 3.2, 2.6, .5, .1, 'Curting', '#ffffff')
for x in even(3, F[1].L, .5):
    for z0, z1 in ((1.2, 2.6), (3.9, 5.4), (6.7, 8.2), (9.5, 11.0)): vin(F[1], [x], z0, z1, 1.3, 2, 1, WHITE, .09)
fladt(h, F, 11.6, DARK, FELT); backs(F[2:], [(1.2, 2.6), (3.9, 5.4), (6.7, 8.2)]); slut(h, ('Køreskolen Curting', 'butik', 'driving_school', (354.0, 146.6)))

# ------------------------------------------------------------------ ground, and the map outlines that are replaced
_ids = (615807016, 615805553, 615804890, 615805778, 615806782, 615804085, 553338669, 553338668, 553338667, 553338639, 553338640, 615805875, 553434684,
        553314667, 553318811, 553314670, 553316462, 553314671, 553314674, 553314676, 553316459, 553338665, 553338666)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in _ids]
GARDEN = Polygon([(266.2, -85.2), (287.0, -80.5), (292.0, -104.0), (281.5, -108.6), (270.8, -110.4)])
GRAVEL = Polygon([(268.6, -99.6), (290.5, -103.2), (290.0, -106.8), (269.6, -103.4)])
YARD = Polygon([(314.6, 116.2), (307.5, 125.8), (303.5, 130.6), (300.0, 137.0), (292.0, 145.0), (283.0, 149.0), (276.0, 149.5), (268.0, 146.0), (262.0, 137.0), (270.0, 129.0), (277.8, 126.0), (304.4, 107.8), (299.3, 100.4), (305.2, 101.1)])
CLEAR += [GARDEN, YARD]
YARDS = [(YARD, (126, 122, 118))]
LAWNS = list(getattr(GARDEN.difference(GRAVEL), 'geoms', [GARDEN.difference(GRAVEL)]))
YARDS += [(GRAVEL, (140, 132, 118))]
