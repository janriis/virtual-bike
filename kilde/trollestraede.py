# Trollestraede between Strandgade and Frisegade: the long low workshop building and four tile-roofed houses along the lane.
# Reference only, no imagery included: Street View by Google, October 2025 (from both ends of the lane), aerial picture (roofs, dormers, house divisions) and building outlines from OpenStreetMap.
# Guessed: windows, doors and wall colours inside the lane, where no street picture exists.
import math
from shapely.geometry import Polygon, LineString
import gadehuse as G, brogade as Br
from gadehuse import B, TILE, TILEB, GLASS, bar, haek, trappe
from strandgade import W, DG, CON, SO, GP_, FS, buekvist, lys, skorst, roer, doer, bue

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
NP, SP = Br.linje([(-60.6, -300.2), (-10, -290.2)]), Br.linje([(-58.2, -302.7), (6.5, -289.9)])
def smaa(f, X, z0, z1, w, c, n=2, m=3): [(f.box(x - w / 2 - .07, x + w / 2 + .07, z0 - .12, z0, tuple(v * .8 for v in c), .1, 0), f.window(x, z0, z1, w, n, m, W, .08)) for x in X]
# ---- north side: the workshop building continues from the corner of Strandgade under a shallow felt roof, white parapets to the yard and the gable
WL = (.42, .415, .395); h = ny('Trollestræde 4'); q = Q(NP(-52.9), NP(-29.9)); L = math.dist(NP(-52.9), NP(-29.9)); D = 8.5; f, r, b, l = V = mur(h, q, 0, L, 0, D, 0, 3.45, WL); sadel(h, q, 0, L, 0, D, 3.5, .95, (.15, .155, .165), 's', WL, .12); b.box(-.1, L + .1, 3.35, 3.95, W, .12, -.12); r.box(-.1, D + .1, 3.3, 3.95, W, .12, -.12); r.poly([(0, 3.9), (D, 3.9), (D / 2, 4.75)], W, .1); f.box(0, L, 3.3, 3.5, (.17, .18, .19), .18, 0)
f.rect(0, L, 0, .5, FS, .05); [f.poly([(i * .6, .02), (i * .6 + .54, .02), (i * .6 + .48, .44), (i * .6 + .06, .46)], tuple(v * (.7, 1.3, 1.0, 1.55)[i * 7 % 4] for v in FS), .06) for i in range(int(L / .6))]; smaa(f, (2.6, 8.4, 11.6, 17.8), 1.35, 2.5, 1.1, WL); [f.rect(x - .5, x + .5, 2.15, 2.5, tuple(v * .82 for v in WL), .015) for x in (5.4, 20.6)]; doer(f, 14.8, .1, 2.2, 1.0, (.11, .13, .15), .05, 1); [roer(f, x, 3.35) for x in (6.9, 16.3)]; smaa(b, (3, 8, 13), 1.2, 2.5, 1.1, WL)
R = [(-38.1, -277.6), (-36.1, -286.8), (-29.9, -285.5), (-32.0, -276.3)]; h.parts.append(Polygon(R)); [h.face(R[i], R[(i + 1) % 4]).rect(0, math.dist(R[i], R[(i + 1) % 4]), 0, 3.0, W) for i in range(4)]; h.lid(R, 3.05, (.36, .36, .35), True); g = h.face(R[2], R[3]); g.box(-.05, g.L + .05, 2.95, 3.4, W, .1, -.14); g = h.face(R[0], R[1]); [g.rect(1 + i * 1.6, 2.4 + i * 1.6, .1, 2.3, GLASS, .03) for i in range(4)]; slut(h)
def raekke(navn, x0, x1, side, D, e, r, c, roof, ned, dore, kv, tag=(), dc=W, back=None, zz=(1.0, 2.35), base=SO):
    a, b = (NP(x0), NP(x1)) if side == 'N' else (SP(x1), SP(x0)); h = ny(navn); q = Q(a, b); L = math.dist(a, b); F = mur(h, q, 0, L, 0, D, 0, e, c); f = F[0]; X = (lambda x: (x - x0) / (x1 - x0) * L) if side == 'N' else (lambda x: (x1 - x) / (x1 - x0) * L)
    P = [q(-.1, -.12), q(L + .1, -.12), q(L + .1, D / 2), q(-.1, D / 2)]; h.slope([(*P[0], e - .05), (*P[1], e - .05), (*P[2], e + r), (*P[3], e + r)], roof); h.slope([(*q(L + .1, D + .12), e - .05), (*q(-.1, D + .12), e - .05), (*P[3], e + r), (*P[2], e + r)], back or roof); [g.poly([(0, e), (g.L, e), (g.L / 2, e + r)], c) for g in (F[1], F[3])]
    f.rect(0, L, 0, .3, base, .04); f.box(0, L, e - .3, e - .05, tuple(v * .92 for v in c), .1, 0); f.box(-.03, L + .03, e - .08, e + .05, (.15, .16, .17), .2, 0); smaa(f, [X(x) for x in ned], *zz, 1.05, c)
    for x in dore: x = X(x); f.rect(x - .58, x + .58, .1, 2.45, W, .035); doer(f, x, .1, 2.1, .92, dc, .05, 1); f.rect(x - .46, x + .46, 2.16, 2.36, GLASS, .05); trappe(h, f, x, 1.1, .1, 1, CON)
    [buekvist(h, f, X(x), e + .4, 1.05, 1.05, 1.7) for x in kv]; [lys(h, f, X(x), e, r, D / 2, .4) for x in tag]; [kvist(h, F[2], L - X(x), e + .4, 1.2, 1.15, 1.6, (.45, .47, .48), (.33, .355, .37), -.3) for x in kv]; roer(f, .12, e - .1); smaa(F[2], [1.6 + i * 2.7 for i in range(int((L - 1.2) / 2.7))], 1.0, 2.3, 1.05, c)
    return h, F, L, D, e, r, f, X
OK_, OD, TB = (.46, .285, .095), (.50, .325, .115), (.105, .034, .028)
h, F, L, D, e, r, f, X = raekke('Trollestræde 6-8', -29.75, -10.1, 'N', 8.3, 3.3, 3.7, (.60, .585, .54), TILE, (-28, -25.6, -21.2, -18.8, -14.4, -12.0), (-23.4, -16.6), (), (-27.6, -23.6, -19.6, -15.5), (.06, .10, .15), TB); skorst(h, f, X(-20), D / 2, 6.7, 7.8, (.24, .09, .055)); slut(h)
bar_ = ny('Trollestræde, havemur'); bar(bar_, (-9.9, -290.3), (-4.9, -289.5), .14, 1.8, (.10, .085, .07)); slut(bar_)
# ---- south side: a low ochre house behind the corner house, then three with round-topped zinc dormers
for n_, x0, x1, D, e, r, c, ned, dore, kv, ch, dc in (('Trollestræde 7', -48.6, -32.1, 6.2, 2.9, 3.1, OK_, (-46.3, -43.6, -38.2, -34.4), (-41.0,), (), -40, (.05, .11, .07)), ('Trollestræde 5', -32.1, -20.0, 7.2, 3.3, 3.4, (.58, .52, .42), (-30.6, -28.4, -23.7, -21.6), (-26.1,), (-28.8, -23.7), -31, (.16, .05, .04)),
                                                  ('Trollestræde 3', -20.0, -12.2, 7.2, 3.3, 3.4, (.56, .56, .54), (-18.8, -13.5), (-16.2,), (-18.6, -14.6), -19.4, (.05, .09, .15)), ('Trollestræde 1', -12.2, -2.2, 7.2, 3.3, 3.4, OD, (-10.8, -8.4, -3.6), (-6.0,), (-9.9, -5.1), -11.6, W)):
    h, F, L, D, e, r, f, X = raekke(n_, x0, x1, 'S', D, e, r, c, TILEB, ned, dore, kv, (), dc, TILE); skorst(h, f, X(ch), D / 2, e + r - .4, e + r + .8, (.24, .09, .055)); slut(h)
CLEAR = [Polygon([(-61, -300.6), (-9.5, -290.4), (-11, -281), (-30, -274.5), (-39.5, -276.5), (-56, -289)]), Polygon([(-58.5, -302.4), (1, -290.4), (-1, -303), (-5, -303.5), (-47, -308.5)])]
YARDS = [([(-59.5, -302.0), (8, -288.2)], 2.2, (104, 99, 91)), ([(-9, -286.5), (-5, -286)], 2.5, (112, 111, 110))]
