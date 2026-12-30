# Rosenvaenget from Slotsgade to no. 20 and the church hall, both sides (the rest, towards Skolegade, has no street pictures newer than 2009).
# Reference only, no imagery included: Street View by Google, September and October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Guessed: all backs, the yard side of the kitchen shop, the inner yard of no. 15 and what trees and parked vans hide of the ground floors.
import math, random
from shapely.geometry import Polygon, Point
import gadehuse as G
from gadehuse import B, GLASS, SLATE, TILE, bar, haek, railing, trappe
from strandgade import W, BL_, DG, CON, bue, doer, roer, skorst, garage, lys
from vestensborg2 import FELT
from vestensborg3 import ring, flat
from vestensborg5 import boks

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
YB, GUL, HV, SO = B(.40, .295, .135), (.52, .43, .235), (.64, .64, .63), (.045, .045, .048)
OCK, TIM, MOS = (.50, .315, .095), (.040, .032, .026), (.155, .075, .040)
def tegl(h, f, x0, x1, z0, dz, c=(.17, .16, .145)): f.box(x0, x1, z0, z0 + dz, c, .1, 0)

# ==== south side, from no. 20 towards Vestensborg Alle
h = ny('Rosenvænget 20'); BE = (.49, .375, .275); q = Q((97.5, 171.2), (86.1, 179.0)); L = 13.8; D = 9.4; f, r, b, l = F = mur(h, q, 0, L, 0, D, 0, 5.9, BE); valm(h, q, 0, L, 0, D, 5.9, 5.6, (.235, .075, .035), .35, 2.6)
for g in F: g.rect(0, g.L, 0, .7, (.075, .08, .09), .03); g.box(0, g.L, 2.35, 2.55, HV, .06, 0); g.box(-.1, g.L + .1, 5.65, 5.9, HV, .18, 0)
vin(f, (1.5, 3.5, 5.5, 7.4, 9.4, 11.8), 3.15, 4.95, 1.05, 2, 3, W, .07); vin(f, (1.5, 3.5, 5.5, 7.4, 9.4, 11.8), 1.2, 1.85, 1.05, 3, 1, W, .07); kvist(h, f, 5.8, 6.5, 3.0, 1.35, 2.6, W, DG, -.5, 5); vin(l, (2.4, 6.6), 3.15, 4.9, 1.1, 2, 3, W); vin(l, (3.5, 6.2), 6.9, 7.9, .9, 2, 1, W) if 0 else None
vin(r, (2.4, 6.6), 3.15, 4.9, 1.1, 2, 3, W); skorst(h, f, 7.2, 4.7, 11, 12.4, (.26, .16, .11), .8); roer(f, .15, 5.6); roer(f, L - .15, 5.6); [b.window(x, z, z + 1.5, 1.1, 2, 2, W) for x in (2, 5, 8, 11.5) for z in (1.1, 3.4)]; slut(h)
h = ny('Rosenvænget 20, haven'); bar(h, (101.2, 174.4), (92.2, 180.5), .35, .45, (.27, .26, .23), (.32, .31, .28)); haek(h, (88.8, 181.6), (86.2, 178.0), 1.0, 1.7, 3); haek(h, (101.6, 174.0), (98.6, 169.6), .9, 1.6, 4); slut(h)
h = ny('Rosenvænget 18'); q = Q((84.1, 180.3), (76.3, 185.7)); L = 9.49; D = 9.9; f, r, b, l = F = mur(h, q, 0, L, 0, D, 0, 6.0, GUL); sadel(h, q, 0, L, 0, D, 6.0, 4.85, (.27, .080, .036), 'd', GUL, .1)
for x in (0, L - .75): f.box(x, x + .75, 5.75, 6.0, HV, .12, 0)
for g in F: g.rect(0, g.L, 0, .9, (.40, .34, .22), .025)
vin(f, (3.65, 5.9), 6.38, 7.5, .98, 2, 2, W, .07, HV); f.rect(4.6, 4.9, 9.3, 9.6, (.12, .10, .07), .03); vin(f, (7.1,), 3.25, 4.85, 1.5, 3, 2, W, .07, HV); vin(f, (2.9, 7.1), 1.25, 1.85, 1.3, 3, 1, W, .07)
R = [f.p(x, 0, o)[:2] for x, o in ((1.6, 0), (2.0, .55), (3.8, .55), (4.2, 0))]; h.block(R, 2.9, 3.6, GUL, HV); h.block(R, 3.6, 5.05, W, HV); h.block([f.p(x, 0, o)[:2] for x, o in ((1.45, 0), (1.9, .68), (3.9, .68), (4.35, 0))], 5.05, 5.25, HV, (.30, .31, .32)); g = h.face(R[1], R[2]); g.window(.9, 3.65, 5.0, 1.7, 3, 2, W)
for i in (0, 2): g = h.face(R[i], R[i + 1]); g.window(g.L / 2, 3.65, 5.0, g.L - .08, 1, 2, W)
[kvist(h, l, x, 6.7, 1.3, 1.5, 1.8, (.10, .11, .12), DG, -.5) for x in (3.2, 7.0)]; [l.window(x, 3.2, 4.7, 1.1, 2, 2, W) for x in (2.5, 7)]; [r.window(x, 3.2, 4.7, 1.1, 2, 2, W) for x in (2.5, 7)]; skorst(h, f, 5.2, 4.2, 10.0, 11.7, (.33, .15, .09), .7); nr = lambda f, x, z, t: f.label(x, z, .3, .24, .06, t, '#26221c'); nr(f, 9.0, 2.6, '18'); slut(h)
h = ny('Rosenvænget 16, garagen'); q = Q((76.2, 184.6), (74.0, 186.1)); f, r, b, l = F = mur(h, Q((76.35, 184.4), (73.7, 186.2)), 0, 3.2, 0, 5.4, 0, 2.95, (.55, .54, .53)); fladt(h, F, 3.0, HV, FELT); garage(f, 1.6, 2.5, 2.2, W); slut(h)
h = ny('Rosenvænget 16'); GR = (.40, .385, .39); BA = (.24, .27, .30); q = Q((74.3, 189.7), (65.1, 195.9)); L = 11.1; D = 11.4; f, r, b, l = F = mur(h, q, 0, L, 0, D, 0, 5.2, GR); sadel(h, q, 0, L, 0, D, 5.2, 6.1, MOS, 's', GR, .35, BA); x0, x1, m, T = 3.1, 5.95, 4.52, 10.1
R = [q(x0, -.02), q(x1, -.02), q(x1, 4.4), q(x0, 4.4)]; h.block(R, 5.0, 6.7, GR, MOS); f.rect(x0, x1, 5.0, 6.7, GR, .03); f.poly([(x0, 6.7), (x1, 6.7), (m, T - .25)], GR, .03)
for u in (x0 - .55, x1 + .55): P_ = [(*f.p(u, 0, .75)[:2], 6.15), (*f.p(m, 0, .75)[:2], T), (*f.p(m, 0, -5.0)[:2], T), (*f.p(u, 0, -2.0)[:2], 6.15)]; h.slope(P_ if u > m else P_[::-1], MOS); f.poly([(u, 5.95), (u + .3 * (1 if u < m else -1), 5.95), (m, T - .35), (m, T + .02)] if u < m else [(u - .3, 5.95), (u, 5.95), (m, T + .02), (m, T - .35)], BA, .76)
vin(f, (m,), 5.9, 7.1, 1.05, 2, 1, W, .07); vin(f, (2.0,), 3.1, 4.35, 1.0, 2, 1, W, .07); vin(f, (3.55, 5.5), 3.55, 4.3, .4, 1, 1, W, .06); vin(f, (8.2,), 3.05, 4.3, 2.5, 5, 1, W, .07); vin(f, (2.0, 8.2), .7, 1.3, 1.1, 2, 1, W, .06); doer(f, m, 2.05, 4.3, 1.05, W, .05); trappe(h, f, m, 1.7, 2.05, 10, CON, .28)
for x in (m - .85, m + .85): f.box(x - .02, x + .02, .9, 2.95, (.04, .05, .10), 1.5, 1.46); f.box(x - .02, x + .02, 2.9, 2.95, (.04, .05, .10), 1.5, 0)
f.box(-.2, L + .2, 5.0, 5.14, (.20, .21, .22), .42, .3); f.rect(0, L, 0, .5, (.20, .20, .20), .03); [l.window(x, z, z + 1.15, 1.2 if z < 6 else .9, 2, 1, W) for x, z in ((3.2, 3.1), (7.8, 3.1), (4.6, 6.3), (6.8, 6.3))]; l.rect(5.5, 5.9, 9.0, 9.5, W, .04); [r.window(x, z, z + 1.0, .8, 2, 1, W) for x, z in ((4.0, 6.3), (7.4, 6.3))]; skorst(h, f, 1.5, 7.0, 9.3, 12.0, (.30, .20, .15), .7); slut(h)
h = ny('Rosenvænget 16, hækken'); haek(h, (70.0, 194.75), (60.4, 201.2), .9, 1.25, 8, (.075, .085, .022)); haek(h, (76.0, 190.7), (74.0, 192.05), .9, 1.25, 9, (.075, .085, .022)); slut(h)

# ==== south side west of Vestensborg Alle: the white wall with blind arches, plank fence, picket fence, the half-timbered barn
h = ny('Rosenvænget 9, muren med buer'); BU = (.30, .32, .35); q = Q((13.6, 230.4), (2.9, 235.9)); L = 12.03; f, r, b, l = F = mur(h, q, 0, L, 0, 2.6, 0, 3.4, HV); h.lid([g.a for g in F], 3.4, FELT, True); f.box(-.05, L + .05, 3.4, 3.5, BU, .06, -.3); f.box(0, L, 0, .14, BU, .05, 0)
[(bue(f, x, .25, 2.45, 2.15, (.50, .50, .50), .55, .012), bue(f, x + .06, .25, 2.37, 2.03, (.60, .60, .595), .5, .02)) for x in (1.8, 4.7, 7.5, 10.3)]; b.rect(.3, b.L - .3, .1, 2.4, (.10, .11, .12), .03); slut(h)
h = ny('Rosenvænget 9, den lave mur'); f = bar(h, (22.6, 225.8), (13.7, 230.35), .3, 1.55, HV, BU); g = h.face((22.6, 225.8), (13.7, 230.35)); [bue(g, 1.1 + i * 1.65, .2, 1.3, 1.2, (.52, .52, .52), .35, .17) for i in range(6)]; slut(h)
h = ny('Rosenvænget, plankeværket'); PL = (.150, .125, .090); P = [(2.8, 236.0), (-3.6, 239.2), (-9.8, 242.0)]
for a, b_ in zip(P, P[1:]): bar(h, a, b_, .08, 1.85, PL); g = h.face(a, b_); [g.rect(i * .15, i * .15 + .02, .02, 1.84, (.075, .062, .045), .055) for i in range(1, int(g.L / .15))]
slut(h)
h = ny('Rosenvænget, vildvinshegnet'); haek(h, (-9.8, 242.0), (-14.6, 243.4), .9, 1.9, 11, (.040, .070, .018)); haek(h, (-14.6, 243.4), (-18.6, 242.7), .8, 1.7, 12, (.045, .075, .018)); bar(h, (-18.6, 242.65), (-20.1, 242.35), .35, 2.05, OCK); slut(h)
h = ny('Rosenvænget 4, stakittet'); P = [(-20.2, 242.3), (-26.6, 240.75), (-28.2, 240.3), (-33.0, 239.0), (-41.0, 237.0), (-53.8, 234.0)]; SO = (.060, .042, .034)
for i, (a, b_) in enumerate(zip(P, P[1:])):
    if i == 1: continue                                                    # the open garden gate
    f = h.face(a, b_); [f.box(j * .17, j * .17 + .10, .08, 1.35, SO, .02, -.02) for j in range(int(f.L / .17))]; [f.box(0, f.L, z, z + .08, SO, -.02, -.07) for z in (.35, 1.05)]; h.parts.append(Polygon([f.p(0, 0, .05)[:2], f.p(f.L, 0, .05)[:2], f.p(f.L, 0, -.1)[:2], f.p(0, 0, -.1)[:2]]))
    if i > 2: haek(h, f.p(.4 if i == 3 else 0, 0, -.18)[:2], f.p(f.L, 0, -.18)[:2], .85, 1.65, 20 + i, (.050, .085, .018))
f = h.face((-35.9, 234.9), (-37.6, 233.2)); [f.box(x, x + .1, 0, 5.6, BL_, .05, -.05) for x in (0, f.L - .1)]; f.box(0, f.L, 1.9, 5.6, (.035, .085, .30), .07, -.07)                       # the tall painted sign in the garden (only hinted at)
[f.poly([(1.2 + rx * math.cos(t), z + rz * math.sin(t)) for t in [math.pi * j / 6 for j in range(12)]], c, .09 + .004 * i) for i, (z, rx, rz, c) in enumerate(((4.75, .95, .42, (.36, .05, .035)), (4.75, .62, .2, (.45, .32, .06)), (3.0, .85, .7, (.14, .22, .36)), (2.9, .3, .5, (.36, .07, .04))))]
slut(h)
h = ny('Rosenvænget 4, markisen'); f = h.face((-47.4, 231.2), (-51.4, 230.0)); f.box(0, f.L, 2.75, 3.05, (.55, .56, .57), .5, -.5); [f.box(x, x + .08, 0, 2.8, BL_, .04, -.04) for x in (.2, f.L / 2, f.L - .3)]; h.parts = [Point(-49.4, 230.6).buffer(.05)]; slut(h)
h = ny('Rosenvænget 4, baghuset'); q = Q((-46.6, 215.5), (-61.3, 209.7)); L = 15.8; f, r, b, l = F = mur(h, q, 7.4, L, 0, 3.5, 0, 3.7, (.50, .335, .12)); sadel(h, q, 7.4, L, 0, 3.5, 3.7, 1.7, (.17, .065, .040), 's', (.50, .335, .12), .15); l.window(1.75, 2.5, 3.5, .8, 2, 1, (.12, .15, .20)); f.window(2, 1.1, 2.3, 1.0, 2, 1, W); f.window(6, 1.1, 2.3, 1.0, 2, 1, W); [lys(h, f, x, 3.7, 1.7, 1.75, .3, .6, .7) for x in (2.2, 3.4)]
F = mur(h, q, 0, 7.4, 0, 3.5, 0, 2.5, (.40, .30, .16)); fladt(h, F, 2.55, SO, FELT); F = mur(h, Q((-48.4, 210.6), (-52.1, 208.9)), 0, 4.0, 0, 5.4, 0, 2.5, (.40, .30, .16)); fladt(h, F, 2.55, SO, FELT); slut(h)
h = ny('Rosenvænget 4, laden'); q = Q((-20.1, 226.8), (-31.7, 223.5)); L = 12.06; D = 18.5; f, r, b, l = F = mur(h, q, 0, L, 0, D, 0, 4.3, OCK); sadel(h, q, 0, L, 0, D, 4.3, 4.2, (.20, .080, .042), 'd', OCK, .25, TIM); m = L / 2; k = 4.2 / m
for g in F:
    g.box(0, g.L, 0, .4, (.16, .15, .14), .04, 0); [g.rect(0, g.L, z, z + .16, TIM, .02) for z in (.4, 2.75, 4.14)]; n = round(g.L / 1.34); [g.rect(i * (g.L - .15) / n, i * (g.L - .15) / n + .15, .4, 4.3, TIM, .02) for i in range(n + 1)]
for g in (f, b):
    for z in (5.45, 6.75): w_ = (8.5 - z) / k; g.rect(m - w_, m + w_, z, z + .15, TIM, .02)
    for i in range(-3, 4): x = m + i * 1.34; g.rect(x - .07, x + .07, 4.3, 8.4 - abs(x - m) * k, TIM, .02)
f.rect(3.9, 8.2, .1, 3.5, (.050, .040, .036), .04); [f.rect(3.9 + i * .24, 3.92 + i * .24, .1, 3.5, BL_, .05) for i in range(1, 18)]; f.rect(6.02, 6.08, .1, 3.5, (.13, .10, .08), .05); vin(f, (2.44, 9.9), 1.55, 2.55, 1.05, 3, 2, W, .07); vin(l, (3, 8, 13), 1.4, 2.4, 1.0, 2, 2, W); vin(r, (3, 8, 13), 1.4, 2.4, 1.0, 2, 2, W); slut(h)

# ==== north side: the church hall, no. 15 behind its boulder wall
h = ny('Rosenvænget 13, Lolland-Falster Kirken'); KB = B(.42, .30, .125); ZN, PA = (.205, .225, .24), (.30, .345, .40); q = Q((77.9, 219.1), (92.1, 209.5)); L = 17.14; D = 13.4
for x0, x1, d0, e in ((0, 8.3, 0, 5.9), (8.3, L, .5, 5.0)):
    f, r, b, l = F = mur(h, q, x0, x1, d0, D, 0, e, KB); h.lid([g.a for g in F], e - .05, FELT, True); [g.box(-.05, g.L + .05, e - .28, e + .05, ZN, .10, -.2) for g in F]; w = x1 - x0; a = .35 if x0 == 0 else .1; c = w - (.1 if x0 == 0 else .35); n = 9 if x0 == 0 else 8; f.rect(a, c, 1.4, 1.75, CON, .02); f.rect(a, c, 0, 1.4, (.17, .165, .155), .02)
    f.rect(a, c, 1.75, e - .3, W, .05); s = (c - a) / n; zt = e - .38
    for i in range(n): f.rect(a + i * s + .06, a + (i + 1) * s - .06, 1.8, 2.4, PA, .07); f.rect(a + i * s + .06, a + (i + 1) * s - .06, 2.5, zt - .85, GLASS, .07); f.rect(a + i * s + .06, a + (i + 1) * s - .06, zt - .77, zt, GLASS, .07)
    [f.window(a + w * t, .5, 1.15, .8, 1, 1, BL_, .06, .04) for t in (.16, .45, .75)]; [(l if x0 == 0 else r).window(x, 2.6, 3.9, 1.6, 2, 1, W) for x in (3, 9.5)]; [b.window(x, 2.4, 4.0, 1.5, 2, 1, W) for x in (2, 5.5)]
R, F = ring(h, [q(7.6, -3.1), q(13.7, -3.1), q(13.7, .5), q(7.6, .5)], 3.0, W); flat(h, R, 3.0, .18, .3, ZN); f = h.face(q(7.6, -3.1), q(13.7, -3.1)); [f.rect(.12 + i * .74, .12 + i * .74 + .66, .15, 2.85, GLASS, .03) for i in range(8)]; [g.rect(.12 + i * 1.1, 1.12 + i * 1.1, .15, 2.85, GLASS, .03) for g in (h.face(q(7.6, .4), q(7.6, -3.1)), h.face(q(13.7, -3.1), q(13.7, .4))) for i in range(3)]; f.rect(5.1, 5.7, .5, 2.3, (.05, .16, .30), .05)
slut(h, ('Lolland-Falster Kirken', 'service', 'place_of_worship', f.p(3, 0, 1)[:2]))
h = ny('Rosenvænget 13, forpladsen'); BH = (.115, .062, .028); [haek(h, a, b_, .8, .85, 30 + i, BH) for i, (a, b_) in enumerate((((74.0, 209.2), (82.6, 203.1)), ((82.6, 203.1), (85.6, 206.2)), ((74.0, 209.2), (75.9, 212.2)), ((87.6, 200.2), (90.3, 198.2)), ((66.6, 214.2), (70.2, 211.7))))]
haek(h, (69.6, 217.9), (77.0, 228.6), .9, 1.1, 41, (.060, .090, .024)); boks(h, (88.6, 201.6), .05, .05, 0, 9.0, HV)
for a, b_ in (((85.7, 201.9), (87.3, 200.8)), ((67.5, 214.5), (69.3, 213.2))):
    f = h.face(a, b_); [f.box(x, x + .08, 0, 1.25, W, .06, -.06) for x in (0, f.L - .08)]; f.box(0, f.L, .45, 1.2, W, .04, -.04); [f.label(f.L / 2, z, f.L - .3, .17, .05, t, '#1d2f4a') for z, t in ((1.04, 'Luthersk Mission'), (.82, 'Lolland-Falster Kirken'), (.60, 'Familienetværket'))]
for x, y in ((79.4, 208.9), (82.0, 207.2)):                                # picnic tables
    f = h.face((x - .8, y + .55), (x + .8, y - .55)); [f.box(0, f.L, z, z + .06, SO, o + .25 if z > .6 else o + .13, o - .25 if z > .6 else o - .13) for z, o in ((.72, 0), (.42, .62), (.42, -.62))]; [f.box(u, u + .08, 0, .72, (.045, .045, .048), .6, -.6) for u in (.35, f.L - .43)]
h.parts = [Point(88.6, 201.6).buffer(.1)]; slut(h)
h = ny('Rosenvænget 15'); q = Q((106.1, 199.7), (120.0, 190.3)); L = 16.78; D = 15.9; f, r, b, l = F = mur(h, q, 0, L, 0, D, 0, 4.55, YB); mansard(h, q, 0, L, 0, D, 4.55, 4.6, 5.0, 0, (.40, .105, .035), FELT)
for g in F: g.box(-.25, g.L + .25, 4.38, 4.55, W, .32, 0); g.rect(0, g.L, 0, .6, (.22, .20, .16), .02); vin(g, (6.1, 9.2) if g is f else (3.0, 6.4, 9.6, 12.8), 2.0, 3.45, 1.5, 4, 3, W, .07, (.24, .20, .13)); [kvist(h, g, x, 5.55, 1.7, 1.3, 1.5, W, (.16, .24, .20), -1.0, 3) for x in ((7.3,) if g is f else (4.5, 11))]
boks(h, q(6.4, 5.4), .9, .9, 9.3, 10.3, (.27, .13, .08), (.16, .30, .26)); boks(h, q(6.4, 5.4), 1.2, 1.2, 10.3, 10.5, (.15, .30, .25)); [roer(f, x, 4.4) for x in (.12, L - .12)]; slut(h)
h = ny('Rosenvænget 15, stendiget'); SB = [(90.7, 196.9), (102.3, 189.3), (112.4, 182.4)]; R_ = random.Random(5); ST = [(.24, .20, .17), (.30, .27, .24), (.20, .19, .19), (.33, .24, .20), (.27, .25, .21), (.17, .165, .17)]
for a, b_ in zip(SB, SB[1:]):
    bar(h, a, b_, .5, .62, (.11, .10, .085)); f = h.face(a, b_); s = 0
    for z0, hh in ((.02, .34), (.36, .33)):
        s = R_.uniform(0, .2)
        while s < f.L - .3: w_ = R_.uniform(.32, .62); c = R_.choice(ST); H_ = hh * R_.uniform(.85, 1.1); P_ = [(s + w_ / 2 + w_ * .48 * math.cos(t), z0 + H_ / 2 + H_ * .5 * math.sin(t)) for t in [math.pi * j / 4 + .3 for j in range(8)]]; f.poly(P_, c, .29); f.poly([(s + w_ / 2 + (x - s - w_ / 2) * .7, z0 + H_ / 2 + (z - z0 - H_ / 2) * .7) for x, z in P_], tuple(v * 1.18 for v in c), .33); s += w_ + .02
LA = (.028, .052, .020); [haek(h, (a[0] + .4, a[1] + .62), (b_[0] + .4, b_[1] + .62), .9, 2.0, 50 + i, LA) for i, (a, b_) in enumerate(zip(SB, SB[1:]))]; haek(h, (91.2, 198.2), (104.6, 219.0), 1.0, 1.9, 53, LA); slut(h)
# ==== north side west of Vestensborg Alle: brick wall with tile coping, the yard with garages
h = ny('Rosenvænget, teglstensmuren'); LB = B(.40, .20, .13); a, b_ = (20.6, 240.9), (10.4, 246.0); bar(h, a, b_, .3, 1.5, LB)
f = h.face(b_, a); E_ = f.L; [h.slope([f.p(-.05, 1.45, o * .32), f.p(E_ + .05, 1.45, o * .32), f.p(E_ + .05, 1.72, 0), f.p(-.05, 1.72, 0)][::o], (.42, .125, .05)) for o in (1, -1)]; haek(h, (20.3, 241.9), (11.0, 246.6), .8, 2.35, 61, (.050, .085, .020)); haek(h, (10.6, 247.0), (18.6, 263.0), .9, 1.6, 62, (.035, .065, .020)); slut(h)
h = ny('Rosenvænget 7, garagerne'); RB = B(.33, .125, .075); q = Q((-7.5, 259.6), (11.7, 268.9)); L = 21.33; f, r, b, l = F = mur(h, q, 0, L, 0, 5.0, 0, 2.5, RB); flat(h, [g.a for g in F], 2.45, .25, .3, (.055, .058, .062))
[garage(f, .15 + (i + .5) * L / 7, 2.35, 2.15, HV) for i in range(7)]; slut(h)
h = ny('Rosenvænget 5'); q = Q((-17.9, 254.0), (-9.1, 254.75)); L = 8.83; f, r, b, l = F = mur(h, q, 0, L, 0, 8.6, 0, 3.35, HV); CR = (.63, .575, .37); f.rect(2.9, 6.8, .3, 3.2, CR, .012); f.rect(0, L, 0, .3, BL_, .03); BR = (.115, .062, .035)
h.lid([g.a for g in F], 3.3, FELT, True); f.box(-.1, L + .1, 3.3, 3.5, (.40, .30, .24), .12, -.25); [(f.window(x, 1.3, 2.5, 1.05, 2, 2, BR, .08, .04), f.box(x - .62, x + .62, 1.18, 1.3, (.40, .33, .24), .1, 0)) for x in (1.95, 5.55)]; doer(f, 3.95, .28, 2.5, .95, (.14, .045, .025)); trappe(h, f, 3.95, 1.3, .26, 1, CON); f.box(6.5, 6.9, .05, .55, (.07, .08, .05), .3, .02); l.window(2.4, 1.4, 2.4, 1.6, 2, 1, BR); l.box(1.0, 4.2, 2.6, 2.7, (.32, .06, .045), .9, 0)
u = h.face(q(L, 0), q(L + .9, -.35)); f2, r2, b2, l2 = F2 = mur(h, Q((-9.1, 254.75), (-7.0, 258.9)), 0, 4.65, 0, 4.5, 0, 3.2, RB); flat(h, [g.a for g in F2], 3.1, .06, .16, (.33, .13, .07)); garage(f2, 2.55, 2.9, 2.35, HV); slut(h)
h = ny('Rosenvænget 7, pillerne')
for p, z in (((-4.6, 253.1), 1.45), ((-.8, 250.9), 1.55)): boks(h, p, .42, .42, 0, z, RB); boks(h, p, .52, .52, z, z + .1, (.30, .28, .24))
[bar(h, a, b_, .45, .28, (.27, .26, .23), (.21, .21, .21)) for a, b_ in (((-.5, 250.75), (9.9, 246.4)), ((-7.3, 255.2), (-4.9, 253.3)))]; h.parts = [Point(-4.6, 253.1).buffer(.25)]; slut(h)
# ==== the corner of Staldgaarden: no. 3 with its high tile roof, the brick house behind, the kitchen shop
h = ny('Rosenvænget 3'); q = Q((-37.3, 250.1), (-28.8, 251.8)); L = 8.67; D = 8.0; GB = B(.30, .19, .075); HB = (.68, .66, .61); f, r, b, l = F = mur(h, q, 0, L, 0, D, 0, 4.0, HB); [g.rect(0, g.L, 0, 4.0, GB, .012) for g in (r, b)]; TAN = (.40, .265, .115); l.rect(0, l.L, 0, 4.0, TAN, .012)
sadel(h, q, 0, L, 0, D, 4.0, 6.2, (.45, .125, .045), 's', GB, .1); g = h.face(q(0, D), q(0, 0)); g.poly([(0, 4), (D, 4), (D / 2, 10.1)], TAN, .015); f.box(-.05, L + .05, 3.68, 3.86, (.42, .25, .06), .08, 0); f.box(-.1, L + .1, 3.86, 4.02, W, .16, 0)
for x, w_ in ((2.0, 1.75), (5.4, 1.75)): vin(f, (x,), 1.95, 3.05, w_, 3, 2, W, .07, (.40, .25, .08)); vin(f, (x,), .3, .9, w_ * .8, 2, 1, W, .07)
vin(l, (2.4, 5.6), 1.95, 3.0, 1.1, 2, 2, W); vin(l, (4.0,), 5.2, 6.4, 1.2, 2, 2, W); [r.window(x, 6.0, 6.75, .9, 1, 1, BL_, .07) for x in (3.2, 5.5)]; skorst(h, f, 6.5, 4.4, 9.5, 11.2, GB, .7)
[bar(h, a, b_, .3, .32, (.33, .30, .25), (.36, .33, .28)) for a, b_ in ((q(-1.6, -.2), q(-1.6, 7.0)), (q(-1.75, -.2), q(0, -.2)))]; h.quad([(*q(-1.6, -.1), .22), (*q(0, -.1), .22), (*q(0, 7), .22), (*q(-1.6, 7), .22)], (.10, .10, .105)); slut(h)
h = ny('Staldgaarden 12'); q = Q((-26.8, 257.2), (-17.1, 265.7)); L = 12.9; f, r, b, l = F = mur(h, q, 0, L, 0, 7.2, 0, 3.2, HB); sadel(h, q, 0, L, 0, 7.2, 3.2, 4.7, (.42, .125, .05), 's', GB, .15); [f.window(x, 1.1, 2.4, 1.2, 2, 2, W) for x in (2, 5, 8, 11)]; [kvist(h, b, x, 4.0, 1.2, 1.2, 1.4, W, DG, -.5) for x in (3.5, 9)]; [b.window(x, 1.1, 2.4, 1.2, 2, 2, W) for x in (2, 8, 11)]; doer(b, 5, .1, 2.2, 1.0, (.10, .14, .12)); [g.window(3.6, 4.2, 5.3, 1.1, 2, 2, W) for g in (l, r)]; slut(h)
h = ny('Rosenvænget 3, hækken'); haek(h, (-28.3, 251.9), (-21.6, 253.4), 1.2, 2.1, 71, (.060, .105, .020)); f = h.face((-21.5, 253.4), (-18.0, 254.0)); bar(h, (-21.5, 253.4), (-18.0, 254.0), .08, 1.8, (.30, .26, .21)); [f.rect(0, f.L, z, z + .02, (.17, .145, .11), .055) for z in [i * .15 for i in range(1, 12)]]; slut(h)
h = ny('Rosenvænget 2, Designa Køkken'); SB_ = (.040, .042, .046); DS = lambda f, a, b_, z0, z1: (f.rect(a, b_, z0, z1, SB_, .02), [f.rect(a, b_, z, z + .02, (.018, .018, .020), .03) for z in [z0 + .15 * i for i in range(1, int((z1 - z0) / .15))]])
WW = [(-86.5, 245.6), (-77.1, 245.5), (-76.9, 264.6), (-74.8, 264.6), (-68.4, 279.4), (-86.0, 279.7)]; EW = [(-67.4, 252.8), (-60.7, 245.8), (-46.3, 259.5), (-52.5, 266.0), (-68.4, 279.4), (-74.8, 264.6), (-74.0, 264.0), (-75.1, 262.5), (-65.1, 254.9)]
R, F = ring(h, WW, 2.7, (.44, .44, .43)); flat(h, R, 2.55, .35, .6, SB_); f = h.face(WW[0], WW[1]); DS(f, 4.7, f.L, 0, 2.55); f.rect(.25, 4.6, .15, 2.0, GLASS, .03); [f.rect(.2 + i * 1.1, .26 + i * 1.1, .1, 2.1, (.42, .43, .43), .05) for i in range(5)]; DS(f, .1, 4.7, 2.05, 2.55); f.label(f.L * .52, 2.86, 6.3, .42, .39, 'DESIGNA  KØKKEN', '#ffffff')
e = h.face(WW[1], WW[2]); DS(e, 0, e.L, 0, 2.55); [(e.rect(9 + i * 3.1, 11.6 + i * 3.1, .05, 2.4, (.42, .43, .43), .04), [e.rect(9.07 + i * 3.1 + j * .64, 9.61 + i * 3.1 + j * .64, .1 + k * .58, .62 + k * .58, GLASS, .055) for j in range(4) for k in range(4)]) for i in range(3)]; w_ = h.face(WW[5], WW[0]); [w_.rect(w_.L - 2.3 - i * 2.3, w_.L - .2 - i * 2.3, .15, 2.4, GLASS, .03) for i in range(6)]
R, F = ring(h, EW, 4.0, YB); flat(h, R, 3.95, .08, .25, (.13, .135, .14)); f = h.face(EW[0], EW[1]); DS(f, 0, f.L, 0, 3.1); f.box(-.1, f.L + .1, 3.1, 4.25, SB_, .3, 0); f.label(2.7, 3.7, 2.6, .36, .32, 'DESIGNA', '#ffffff')
for x in (2.7, 7.0): f.rect(x - 1.45, x + 1.45, .1, 2.95, (.50, .50, .49), .04); [f.rect(x - 1.38 + j * .7, x - .74 + j * .7, .15 + k * .55, .65 + k * .55, GLASS, .055) for j in range(4) for k in range(5)]
g = h.face(EW[1], EW[2]); g.rect(0, g.L, 0, .35, BL_, .03); g.rect(11.4, 14.55, .05, 3.2, W, .04); [g.rect(11.52 + j * 1.0, 12.4 + j * 1.0, .75 + k * .8, 1.45 + k * .8, GLASS if (j + k) % 3 else (.55, .55, .54), .055) for j in range(3) for k in range(3)]; g.rect(17.0, 17.6, 1.5, 2.3, (.03, .09, .06), .05)
slut(h, ('Designa Køkken', 'butik', 'kitchen', h.face(WW[0], WW[1]).p(5, 0, .5)[:2]))
h = ny('Staldgaarden, pullerterne')
for x, y in ((-73.2, 239.6), (-68.2, 240.7), (-63.4, 241.8), (-58.4, 243.0), (-53.2, 244.2), (-49.4, 246.0), (-43.6, 246.6)): h.block([(x + .14 * math.cos(i * math.pi / 3), y + .14 * math.sin(i * math.pi / 3)) for i in range(6)], 0, .85, (.33, .31, .28), (.36, .34, .31))
h.parts = [Point(-63.4, 241.8).buffer(.15)]; slut(h)

OSM = (615805736, 615808503, 615807349, 615806047, 615804840, 615807436, 615806260, 615804752, 615807938, 615804689, 615806512, 615806127)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
YARDS, LANES = [], []
NYTRAE = [(91.2, 178.8, .75), (84.2, 184.2, .38), (72.0, 215.6, .75), (-13.0, 233.4, 1.15), (-42.0, 221.5, 1.0), (100.5, 194.0, .95)]
TER, KLI = (150, 146, 138), (124, 116, 104)
PAVED = [(Polygon([(66.4, 214.6), (90.6, 197.8), (97.0, 208.0), (90, 212), (77.6, 220.0), (72, 218)]), TER), (Polygon([(-4.4, 253.4), (10, 246.8), (18, 263), (11.5, 268.6), (-7.2, 259.4), (-6.8, 255.6)]), KLI), (Polygon([(-85.8, 245.2), (-85, 238.4), (-75, 238.8), (-50, 244.6), (-47, 252), (-46.5, 259), (-60.7, 245.6), (-67.5, 252.6), (-65, 254.6), (-76.9, 262)]), KLI), (Polygon([(84.4, 185.2), (89.6, 181.7), (86.4, 177.6), (84.3, 180), (76.6, 185.4), (73.4, 188.0), (76.6, 190.6)]), KLI)]
ASFALT = [p for p, c in PAVED]
LAWNS = [Polygon([(-52, 226.5), (-56.5, 219), (-54, 214.5), (-46, 217.8), (-42, 209), (-34, 212.6), (-31.2, 223), (-32.4, 224.8)]), Polygon([(3.4, 235.2), (-9.6, 241.6), (-22, 241), (-29, 239.4), (-19.6, 227.4), (-14.4, 210), (2, 209), (13, 226)]), Polygon([(-33.6, 238.4), (-53, 233.6), (-52, 226), (-32, 224.4)]), Polygon([(97.8, 172.0), (100.8, 174.0), (92.4, 179.8), (89.2, 178.0)]), Polygon([(92.4, 197.6), (112.4, 183.8), (119.4, 190.2), (106, 199.4), (114.8, 212.8), (105, 218), (102, 214.6)])]
