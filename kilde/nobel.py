# Nobelstraede: the lane from Torvet to Groenttorvet behind the houses on Slotsgade.
# Reference only, no imagery included: Street View by Google, October 2025 (north end, from Vestensborg Alle), a panorama by Rune Jensen from August 2018 (south end, from Torvet), and the aerial picture on Google Maps.
# Guessed: the middle of the lane, which no street picture shows (the workshop, the garage, doors and windows there), and the walls of the long shed.
import math
from shapely.geometry import Polygon, Point
import gadehuse as G
from gadehuse import B, GLASS, SLATE, TILE, bar, haek
from strandgade import W, BL_, DG, CON, doer, roer, skorst
from vestensborg2 import FELT
from vestensborg3 import HV, ring, flat

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
A0, A1 = (-13.1, 37.0), (-22.6, 108.4)                                       # the west side of the lane, south to north
q = Q(A0, A1); KAL, BEI, BLG, BRU, GUL = (.60, .60, .585), (.42, .375, .29), (.060, .080, .120), (.085, .050, .032), (.46, .270, .075)
RT, GRA = (.21, .215, .21), (.22, .225, .23)

# ---- south end: the white wing behind Cafe Zelo, then a low white wall building
h = ny('Nobelstræde, sidehuset'); s0, s1 = .1, 14.4; L = s1 - s0; f, r, b, l = mur(h, q, s0, s1, 0, 7.4, 0, 6.3, KAL); sadel(h, q, s0, s1, 0, 7.4, 6.3, 2.9, TILE, 's', KAL, .12)
f.rect(0, L, 0, .35, BL_, .03); f.box(0, L, 6.08, 6.3, DG, .16, 0); skorst(h, f, .8, 3.4, 8.2, 10.3, (.40, .37, .33), .8); vin(f, (3.2, 6.4, 9.6, 12.4), 4.0, 5.2, .95, 2, 2, W, .07, KAL); vin(f, (3.2, 9.6, 12.4), 1.2, 2.4, .95, 2, 2, W, .07, KAL); doer(f, 6.4, .1, 2.2, .95, BLG); roer(f, L - .3, 6.1)
f.box(1.9, 2.0, 3.35, 3.42, DG, .7, 0); f.box(1.78, 2.12, 3.05, 3.35, DG, .82, .5); slut(h)
h = ny('Nobelstræde, den lave længe'); s0, s1 = 14.5, 20.6; f, r, b, l = mur(h, q, s0, s1, 0, 9.5, 0, 3.15, (.52, .52, .50)); h.lid([g.a for g in (f, r, b, l)], 3.1, FELT, True); [g.box(-.05, g.L + .05, 3.0, 3.25, DG, .1, -.12) for g in (f, r, b, l)]; f.rect(0, 6.1, 0, .3, BL_, .03); doer(f, 1.2, .05, 2.1, .95, DG); vin(f, (3.9,), 1.2, 2.2, 1.3, 2, 1, W, .07); slut(h)
# ---- the workshop with the dark hipped roof, a garage and a wall with a gate towards the yards
h = ny('Nobelstræde, værkstedet'); s0, s1 = 20.7, 32.8; f, r, b, l = mur(h, q, s0, s1, .3, 8.6, 0, 3.1, B(.36, .215, .085)); valm(h, q, s0, s1, .3, 8.6, 3.1, 2.7, (.085, .088, .095), .3); f.rect(0, f.L, 0, .3, BL_, .03); [f.box(-.2, f.L + .2, 2.95, 3.12, DG, .3, .2)]
for a in (.9, 4.3): f.rect(a, a + 2.7, .05, 2.4, (.16, .17, .17), .04); [f.rect(a + i * .3, a + i * .3 + .025, .05, 2.4, (.10, .105, .105), .055) for i in range(1, 9)]
doer(f, 8.4, .05, 2.1, .95, BLG); vin(f, (10.4,), 1.1, 2.2, 1.3, 2, 2, W, .07); slut(h)
h = ny('Nobelstræde, garagen'); s0, s1 = 36.6, 43.8; f, r, b, l = mur(h, q, s0, s1, 1.6, 8.8, 0, 2.9, (.44, .435, .41)); h.lid([g.a for g in (f, r, b, l)], 2.85, FELT, True); [g.box(-.05, g.L + .05, 2.75, 3.0, DG, .1, -.12) for g in (f, r, b, l)]
for a in (.5, 3.9): f.rect(a, a + 2.7, .05, 2.3, (.50, .50, .48), .04); [f.rect(a, a + 2.7, z, z + .025, (.33, .33, .32), .055) for z in (.5, .95, 1.4, 1.85)]
slut(h)
h = ny('Nobelstræde, gårdmuren'); bar(h, q(32.9, .15), q(34.0, .15), .3, 2.0, (.47, .46, .43), DG); bar(h, q(34.0, .15), q(36.5, .15), .1, 1.85, (.115, .085, .055), solid=True); bar(h, q(43.9, .15), q(49.6, .15), .3, 2.1, (.47, .46, .43), DG); g = h.face(q(34.0, .08), q(36.5, .08)); [g.rect(i * .16, i * .16 + .02, .02, 1.84, (.05, .038, .026), .03) for i in range(1, 16)]; slut(h)
# ---- behind: a wing with half-timbered upper floor
h = ny('Nobelstræde, bindingsværket i gården'); s0, s1 = 43.9, 49.7; f, r, b, l = F = mur(h, q, s0, s1, 7.0, 14.2, 0, 7.2, HV); sadel(h, q, s0, s1, 7.0, 14.2, 7.2, 2.6, TILE, 's', HV, .2); TB = (.045, .055, .085); f.rect(0, f.L, 4.0, 7.2, (.55, .40, .15), .02)
for x in (0, 1.4, 2.8, 4.2, f.L - .16): f.rect(x, x + .16, 4.0, 7.2, TB, .05)
[f.rect(0, f.L, z, z + .16, TB, .055) for z in (4.0, 5.35, 7.02)]; vin(f, (2.18, 3.58), 5.6, 6.85, .85, 1, 2, W, .07); vin(f, (1.5, 4.2), 1.2, 2.6, 1.0, 2, 2, W, .07, HV); slut(h)
# ---- the beige pair: a two-storey house and the tall one whose roof only falls to the south
h = ny('Nobelstræde, det beige hus'); s0, s1 = 49.8, 53.2; f, r, b, l = mur(h, q, s0, s1, .6, 11.0, 0, 6.3, BEI); D = 10.4; L = s1 - s0; P = lambda s, d, z: (*q(s0 + s, d), z)
h.slope([P(-.1, .35, 6.15), P(L, .35, 6.15), P(L, 5.8, 9.9), P(-.1, 5.8, 9.9)], TILE); h.slope([P(L, 11.2, 6.15), P(-.1, 11.2, 6.15), P(-.1, 5.8, 9.9), P(L, 5.8, 9.9)], TILE); l.poly([(0, 6.3), (l.L, 6.3), (l.L / 2, 9.85)], BEI)
f.box(-.05, L, 6.1, 6.25, DG, .33, .2); vin(f, (1.9,), 3.8, 5.3, 1.05, 2, 1, BRU, .06, BEI); kvist(h, f, 2.4, 6.9, .8, .9, 1.4, BRU, DG); doer(f, 1.1, .05, 2.15, .95, BRU); vin(f, (2.5,), 1.1, 2.2, .85, 2, 1, BRU, .06); slut(h)
h = ny('Nobelstræde, det høje gavlhus'); s0, s1 = 53.25, 56.9; L = s1 - s0; D = 12.5; f = h.face(q(s0, 0), q(s1, 0)); r = h.face(q(s1, 0), q(s1, D)); b = h.face(q(s1, D), q(s0, D)); l = h.face(q(s0, D), q(s0, 0)); GR2 = (.345, .325, .285)
f.poly([(0, 0), (L, 0), (L, 11.2), (0, 7.4)], BEI); b.poly([(0, 0), (L, 0), (L, 7.4), (0, 11.2)], BEI); r.rect(0, D, 0, 11.2, GR2); l.rect(0, D, 0, 7.4, BEI); h.parts.append(Polygon([q(s0, 0), q(s1, 0), q(s1, D), q(s0, D)]))
h.slope([(*q(s0 - .15, D), 7.25), (*q(s0 - .15, -.08), 7.25), (*q(s1, -.08), 11.28), (*q(s1, D), 11.28)][::-1], TILE); r.box(0, D, 11.14, 11.32, (.27, .25, .23), .06, -.12); f.poly([(0, 7.36), (L, 11.16), (L, 11.34), (0, 7.54)], (.27, .25, .23), .05); skorst(h, r, D - 1.6, .5, 9.8, 12.6, (.37, .32, .27), .8)
vin(f, (2.4,), 8.3, 9.0, .5, 1, 1, BRU, .06); vin(f, (1.9,), 4.5, 6.5, 1.1, 2, 2, BRU, .06, BEI); vin(f, (2.5,), 1.1, 2.4, .95, 2, 1, BRU, .06, BEI); doer(f, .95, .05, 2.1, .9, BRU); slut(h)
# ---- the low white house with the big tile roof, blue double door and iron wall anchors
h = ny('Nobelstræde, det hvide hus'); s0, s1 = 57.0, 71.0; L = 14.0; f, r, b, l = F = mur(h, q, s0, s1, -.15, 6.6, 0, 2.7, (.66, .665, .66)); sadel(h, q, s0, s1, -.15, 6.6, 2.7, 3.7, TILE, 's', (.62, .62, .60), .1); [g.rect(0, g.L, 0, .32, BLG, .03) for g in F]
f.box(-.05, L + .05, 2.55, 2.7, (.42, .42, .41), .14, 0); vin(f, (1.75, 8.45, 10.6, 12.45), .85, 2.05, .9, 2, 2, BLG, .06); doer(f, 4.5, .08, 2.05, 1.9, (.105, .130, .185), .06)
for x, z in ((.25, 2.2), (3.0, 2.2), (6.05, 2.2), (7.45, 2.2), (9.3, 2.3), (13.6, 2.35), (13.6, .75)): [f.poly([(x - .13, z - .13 * k), (x - .09, z - .13 * k - .02), (x + .13, z + .13 * k), (x + .09, z + .13 * k + .02)][::k], BL_, .035) for k in (1, -1)]
f.box(13.05, 13.75, 2.40, 2.54, (.05, .08, .16), .05, 0); f.label(13.4, 2.47, .62, .1, .07, 'Nobelstræde', '#ffffff'); [f.box(x - .1, x + .1, 0, .8, DG, .3, .1) for x in (6.35,)]; slut(h)
# ---- the garden towards Groenttorvet: plank gate, then a red beech hedge along the path
h = ny('Nobelstræde, haven'); bar(h, q(71.1, .1), q(75.0, .1), .1, 1.75, (.135, .130, .075)); g = h.face(q(71.1, .04), q(75.0, .04)); [g.rect(i * .14, i * .14 + .018, .02, 1.74, (.075, .072, .042), .03) for i in range(1, 28)]; g.rect(1.7, 2.0, 1.2, 1.55, HV, .05)
haek(h, q(75.3, .5), (-29.6, 114.6), .9, 1.65, 5, (.150, .028, .024)); haek(h, (-29.9, 114.7), (-37.0, 115.7), .9, 1.65, 6, (.045, .080, .024)); slut(h)
# ---- the garden side of Slotsgade 16: white over grey-blue
h = ny('Slotsgade 16, havesiden'); f, r, b, l = mur(h, Q((-36.95, 107.2), (-37.72, 115.9)), 0, 8.73, 0, .25, 0, 7.5, HV); f.rect(0, 8.73, 0, 3.6, (.21, .235, .27), .015); vin(f, (2.0, 4.6, 7.0), 4.5, 6.0, 1.05, 2, 2, BRU, .07); vin(f, (4.6, 7.0), 1.1, 2.6, 1.05, 2, 2, BRU, .07); doer(f, 2.0, .1, 2.2, .95, BRU); slut(h)
# ---- east side: the long shed, the yellow brick hut with blind arches, the wall round the empty plot
h = ny('Nobelstræde, den lange garagebygning'); R, F = ring(h, [(-8.6, 58.6), (-3.9, 59.4), (-7.1, 82.0), (-11.9, 81.4)], 2.9, GUL); flat(h, R, 2.9, .25, .25, (.075, .068, .062)); [g.rect(0, g.L, 0, .55, BL_, .02) for g in F]
g = max(F, key=lambda g: g.n[0]); [(g.rect(.7 + i * 3.1, 3.2 + i * 3.1, .05, 2.3, (.125, .135, .130), .04), [g.rect(.7 + i * 3.1 + j * .31, .72 + i * 3.1 + j * .31, .05, 2.3, (.08, .085, .08), .055) for j in range(1, 8)]) for i in range(7)]
g = min(F, key=lambda g: g.n[0]); vin(g, (3, 8, 13, 18), 1.6, 2.2, 1.0, 2, 1, BRU, .05); slut(h)
h = ny('Nobelstræde, det gule skur'); R, F = ring(h, [(-12.95, 92.1), (-9.75, 91.6), (-9.35, 94.5), (-12.55, 95.0)], 3.45, GUL); flat(h, R, 3.45, .22, .12, (.20, .19, .165))
for g in F: g.rect(0, g.L, 0, 1.15, (.030, .029, .028), .02); g.box(-.15, g.L + .15, 3.4, 3.52, (.16, .15, .13), .2, 0)
for g in F:
    if g.n[1] > .8: [g.poly([(x - .36, 1.2), (x + .36, 1.2), (x + .36, 2.55)] + [(x + .36 * math.cos(t), 2.55 + .3 * math.sin(t)) for t in [math.pi * i / 8 for i in range(1, 8)]] + [(x - .36, 2.55)], tuple(v * .66 for v in GUL), .012) for x in (.62, 1.62, 2.62)]
slut(h)
h = ny('Nobelstræde, muren om den tomme grund'); MU = (.38, .365, .325); bar(h, (-14.5, 92.8), (-13.6, 84.6), .3, .75, MU); bar(h, (-13.6, 84.6), (-6.2, 85.7), .3, .75, MU); bar(h, (-6.2, 85.7), (-6.8, 92.0), .3, .75, MU); slut(h)
h = ny('Nobelstræde, p-båsene')
for i in range(6): a = (-14.6 + i * 2.6, 101.5 - i * .30); c = (a[0] - .6, a[1] - 4.3); dx = .06; h.slope([(a[0] - dx, a[1], .035), (c[0] - dx, c[1], .035), (c[0] + dx, c[1], .035), (a[0] + dx, a[1], .035)], (.62, .62, .61))
h.parts = [Point(-14.6, 101.5).buffer(.02)]; slut(h)

CLEAR = [Polygon([(-13.0, 37.0), (-20.6, 36.2), (-28.2, 41.2), (-29.6, 51.6), (-31.3, 65.5), (-33.6, 90.7), (-37.6, 116.2), (-24.0, 115.0), (-20.4, 108.6), (-22.4, 108.5)]), Polygon([(-14.9, 97.0), (-12.3, 78.9), (-8.4, 56.0), (-3.0, 57.0), (-3.7, 89.0), (-4.6, 97.2)])]
YARDS, LANES, NYTRAE, PAVED = [], [], [], []
LAWNS = [Polygon([q(71.5, 1.2), q(74.8, 1.2), (-30, 113.6), (-36.5, 114.6), (-36.0, 107.6), q(71.5, 11)])]
ASFALT = [Polygon([(-15.6, 97.5), (-13.0, 80.0), (-9.4, 57.0), (-9.0, 47.0), (10.0, 49.6), (5.6, 87.6), (1.8, 88.0), (.8, 96.4), (-6.0, 101.5), (-16.5, 101.5)])]
