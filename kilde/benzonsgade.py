# Benzonsgade nos. 6-12, the low garage and the flower bed at no. 1, and the asphalt lay-by in front of the houses. Nos. 1-4 are in vendersgade.py.
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Seen: all fronts towards Brovejen, the south gable of no. 12, the north gable of no. 10.  Guessed: the backs, the outhouse behind no. 6.
import math
from shapely.geometry import Polygon, Point, LineString
import gadehuse as G
from gadehuse import B, GLASS, haek
from strandgade import W, BL_, DG, doer, roer, skorst, lys
from stald import ROT, tag, stakit
from vendersgade import kam, sokkel, YB, ASF, FLI

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
P = lambda s, o=0: (343.3 + .266 * s + .964 * o, -531.0 + .964 * s - .266 * o)       # s metres north along the fronts from the south corner of no. 8, o metres out into the street
ZINK, BR = (.40, .43, .45), (.10, .065, .045)
def hus(navn, s0, s1, D, e, k, c, roof, wins, door, z, dorm, sk=(.03, .03, .032), w=.95):
    """low house with its ridge along the street; positions are metres from its south corner"""
    h = ny(navn); q = Q(P(s0), P(s1)); L = s1 - s0; F = mur(h, q, 0, L, 0, D, 0, e, c); f, r, b, l = F; sokkel(F, .28, sk); sadel(h, q, 0, L, 0, D, e, k, roof, 's', c, .04); f.box(0, L, e - .16, e, tuple(v * .82 for v in c), .12, 0)
    for x in wins: f.window(x, *z, w, 2, 3, W, .09, .05); f.box(x - w / 2 - .1, x + w / 2 + .1, z[0] - .13, z[0], tuple(v * .75 for v in c), .1, 0)
    vin(b, (1.5, L - 1.5), 1.0, 2.2, 1.1, 2, 2, W); x, dw, hh, wn, cc, rr = dorm; zz = e + .5 * k / (D / 2); tag(h, f, x, zz, dw, hh, 2.4, cc, rr, -.5)
    if wn: f.rect(x - wn / 2, x + wn / 2, zz + .15, zz + hh - .05, W, -.44); f.rect(x - wn / 2 + .1, x + wn / 2 - .1, zz + .25, zz + hh - .15, GLASS, -.42)
    if door: f.box(door - .65, door + .65, 0, .16, (.33, .32, .30), .4, 0)
    return h, f, r, b, l
LYS, GRA, CRE, BLA = (.56, .54, .48), (.125, .135, .145), (.66, .59, .36), (.165, .235, .40)

h, f, r, b, l = hus('Benzonsgade 12', -13.75, -7.35, 9.0, 2.75, 4.1, LYS, ROT, (1.15, 2.95, 4.7), None, (.8, 2.2), (3.95, 1.55, 1.35, 0, (.62, .62, .59), ZINK), (.44, .43, .39))
[l.window(x, 4.3, 5.5, .85, 2, 3, W, .07, .05) for x in (3.65, 5.5)]; l.window(6.3, 1.3, 2.6, 1.15, 3, 3, W, .07, .05); l.box(.35, .75, 1.1, 1.55, (.42, .44, .46), .18, 0); roer(f, .1, 2.6, (.44, .46, .47)); kam(h, f, (6.4,), 2.75, 4.1, 9.0, (.30, .13, .08), .26)
f.label(.5, 2.35, .3, .2, .05, '12', '#ffffff', '#22305c'); [f.rect(x - .12, x + .12, .28, .42, (.05, .05, .05), .035) for x in (2.0, 4.0)]; slut(h)

h, f, r, b, l = hus('Benzonsgade 10', -7.35, -1.25, 9.0, 2.72, 3.95, GRA, (.045, .046, .05), (2.35, 3.95), .7, (.8, 2.15), (3.7, 1.55, 1.3, 1.05, BR, BR), (.10, .105, .115))
f.rect(.24, 1.16, .16, 2.2, W, .05); [f.rect(.36 + i * .36, .66 + i * .36, 1.05 + j * .37, 1.36 + j * .37, GLASS, .065) for i in (0, 1) for j in range(3)]; f.box(1.4, 1.75, 1.15, 1.55, (.42, .44, .46), .14, 0); lys(h, f, 1.25, 2.72, 3.95, 4.5, .45, .7, .8); r.rect(0, 9.0, 0, 2.72, YB, .012); r.poly([(0, 2.72), (9.0, 2.72), (4.5, 6.65)], YB, .05)
m = f.p(4.55, 0, -4.5)[:2]; sl = lambda x, y, a, z0, z1: h.block([(x - a, y - a), (x - a, y + a), (x + a, y + a), (x + a, y - a)], z0, z1, (.20, .21, .22), (.20, .21, .22)); sl(*m, .03, 6.6, 10.6)
for z, n in ((8.7, .55), (9.6, .8), (10.3, .35)): g = h.face((m[0] - n * .7, m[1] - n * .7), (m[0] + n * .7, m[1] + n * .7)); g.box(0, g.L, z, z + .035, (.20, .21, .22), .02, -.02)
slut(h)
h = ny('Benzonsgade 10, lågen'); stakit(h, [P(-1.2, -.12), P(0, -.12)], 1.75, (.62, .62, .60), .12, .112, 1.2); slut(h)

h, f, r, b, l = hus('Benzonsgade 8', 0, 5.9, 8.0, 2.9, 3.95, CRE, ROT, (3.05, 4.85), 1.4, (1.0, 2.3), (3.55, 1.45, 1.25, 0, CRE, (.12, .07, .05)), w=.92)
f.rect(.95, 1.85, .16, 2.3, W, .05); [f.rect(1.08 + i * .23, 1.26 + i * .23, a, a + .3, GLASS, .065) for i in range(3) for a in (1.4, 1.78)]; f.rect(1.05, 1.75, .3, 1.2, (.60, .60, .58), .062); f.box(2.0, 2.35, 1.05, 1.4, (.42, .44, .46), .14, 0); kam(h, f, (5.9,), 2.9, 3.95, 8.0, (.30, .13, .08), .26); skorst(h, f, 5.9, 4.0, 6.3, 7.35, (.26, .12, .08), .45); f.label(1.4, 2.55, .22, .17, .03, '8', '#ffffff', '#22305c'); slut(h)
h, f, r, b, l = hus('Benzonsgade 6', 5.9, 11.75, 8.0, 2.9, 3.9, BLA, ROT, (), 4.95, (0, 0), (2.0, 1.75, 1.3, 1.35, BR, ZINK))
for x in (1.35, 3.2): f.rect(x - .66, x + .66, .82, 2.68, W, .035); f.window(x, .98, 2.5, 1.0, 2, 3, W, .09, .06)
f.rect(4.3, 5.6, .16, 2.68, W, .04); [f.rect(x, x + .16, .75, 2.4, GLASS, .06) for x in (4.5, 4.75, 5.0, 5.25)]; r.window(5.2, 3.9, 5.0, .9, 2, 2, W, .08, .05); r.box(-.03, 8.03, 2.85, 2.95, (.03, .03, .035), .05, 0); slut(h)
h = ny('Benzonsgade 6, udhuset'); q = Q((330.0, -517.4), (337.0, -515.4)); L = 7.28; F = mur(h, q, 0, L, 0, 4.4, 0, 2.4, YB); sadel(h, q, 0, L, 0, 4.4, 2.4, 1.4, ROT, 's', YB, .15); doer(F[0], 5.8, .05, 2.05, .9, (.10, .17, .12)); vin(F[0], (1.5, 3.6), 1.1, 1.95, .9, 2, 1, W); slut(h)
h = ny('Benzonsgade, pælene'); n = 6
for s, o in ((.1, 1.9), (.4, 3.4)):
    x, y = P(s, o); h.block([(x + .09 * math.cos(-2 * math.pi * i / n), y + .09 * math.sin(-2 * math.pi * i / n)) for i in range(n)], 0, .8, (.22, .18, .13), (.25, .21, .15))
x, y = P(5.95, .35); f = h.face(P(5.6, .3), P(6.4, .3)); f.box(0, f.L, 0, .75, (.03, .06, .045), .25, 0); h.parts.append(Point(x, y).buffer(.1)); slut(h)

# ---- the raised bed behind the low garage of no. 1
h = ny('Benzonsgade 1, bedet'); BE = [(362.9, -497.3), (362.1, -500.5), (366.3, -501.0), (367.5, -498.5)]
for a, c in zip(BE, BE[1:]): f = h.face(a, c); f.box(-.1, f.L + .1, 0, .42, (.27, .25, .22), .0, -.22)
haek(h, (363.4, -499.4), (366.2, -499.7), 1.7, .72, 5, (.10, .075, .022), 22); h.parts.append(Polygon(BE)); slut(h)

OSM = ()
CLEAR = [Polygon(BE).buffer(.2)]
LAWNS = [Polygon(BE)]
_BRO = lambda x: -517.6 + (x - 357.5) * (52.6 / 34.2)                             # the path along Brovejen
PAVED = [(Polygon([P(.4, 1.9), P(34, 1.9), (356.0, -494.0), (361.6, -497.0), (361.8, -500.8), (369.6, -501.2), (358.5, -517.0), (349.8, -530.0)]), ASF), (Polygon([P(-4.5, 0), P(-4.5, 4.2), P(.4, 5.0), P(.4, 0)]), (104, 98, 92)), (Polygon([P(-14.5, 0), P(-14.5, 2.4), P(.4, 2.4), P(.4, 1.7), P(33, 1.7), P(33, 0)]), FLI)]
NYTRAE = [(363.4, -498.8, .33), (365.6, -499.2, .22)]
KLASSE = {}
