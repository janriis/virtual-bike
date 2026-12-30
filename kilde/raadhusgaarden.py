# Raadhusgaarden: the car park behind Dronningensgade with the old teacher college, the job centre, the music school, SportsStore365 and the brick workshop.
# Reference only, no imagery included: Street View by Google, October 2025 (from Raadhusgaarden, Dronningensgade and Skolegade), the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Guessed: the east and north side of the music school (newer street pictures do not reach them), the backs of SportsStore365 and the workshop, and everything behind the small two-storey house.
import math, random
from shapely.geometry import Polygon, Point
import gadehuse as G
from gadehuse import B, GLASS, SLATE, TILE, bar, haek, railing, trappe
from strandgade import W, BL_, DG, CON, bue, doer, roer, skorst, rude
from vestensborg2 import FELT
from vestensborg3 import ring, flat
from vestensborg5 import boks

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
SEM, RED, YEL, OLD, SKI = B(.150, .050, .031), B(.235, .078, .045), B(.36, .265, .125), B(.33, .305, .225), (.040, .046, .058)
SLA, LYS, CO = (.052, .060, .078), (.46, .45, .42), (.345, .335, .305)
def rund(f, x, z0, z1, w):                                                # tall round-headed window in stepped brick
    for i, c in enumerate(((.20, .070, .042), (.155, .052, .032), (.115, .040, .026))): bue(f, x, z0 - .12, z1 + .42 - i * .14, w + .84 - i * .28, c, None, .012 + i * .012)
    bue(f, x, z0, z1, w, W, None, .055); r = w / 2 - .07; f.rect(x - r, x + r, z0 + .08, z1 - w / 2, GLASS, .07); f.poly([(x + r * math.cos(math.pi * i / 12), z1 - w / 2 + r * math.sin(math.pi * i / 12)) for i in range(13)], GLASS, .07)
    for u in (-1, 1): f.rect(x + u * r / 2.6 - .022, x + u * r / 2.6 + .022, z0 + .05, z1 - .16, W, .085)
    [f.rect(x - r, x + r, z, z + .04, W, .085) for z in [z0 + .55 * i for i in range(1, int((z1 - w / 2 - z0) / .55) + 1)]]
def vildvin(f, x0, x1, z0, top, n, seed, fri=()):                         # Virginia creeper in autumn red on a wall, kept off the windows in fri
    R_ = random.Random(seed); C = [(.23, .014, .018), (.16, .010, .015), (.29, .026, .022), (.12, .035, .014), (.20, .055, .018)]; x = x0
    while x < x1: f.rect(x, min(x + .3, x1), z0, top(x) - .35 - R_.random() * .4, (.105, .014, .014), .03); x += .3
    for _ in range(n):
        x = R_.uniform(x0, x1); z = z0 + (top(x) - z0) * R_.random() ** .85; r = R_.uniform(.09, .17); t = R_.uniform(0, 3.1); o = R_.uniform(.04, .17)
        if not any(a < x < b and c < z < d for a, b, c, d in fri): f.poly([(x + r * (1 if i % 2 else .72) * math.cos(t + i * math.pi / 3), z + r * (1 if i % 2 else .72) * math.sin(t + i * math.pi / 3)) for i in range(6)], R_.choice(C), o)
def sneglen(h, p, r, z1, n, c=(.33, .345, .36)):                          # steel spiral stair
    boks(h, p, .14, .14, 0, z1 + 1.1, c); da = 2 * math.pi / 13; A = lambda i, q: (p[0] + q * math.cos(i * da), p[1] + q * math.sin(i * da))
    for i in range(n):
        z = z1 * (i + 1) / n; h.block([p, A(i, r), A(i + 1, r)], z - .04, z, c, c); a, b = A(i, r), A(i + 1, r); u = z1 / n
        for k in (1, -1):
            for v, w_ in ((1.0, .05), (.5, .03)): h.quad([(*a, z + v), (*b, z + v + u), (*b, z + v + u + w_), (*a, z + v + w_)][::k], c)
        h.block([(a[0] - .015, a[1] - .015), (a[0] + .015, a[1] - .015), (a[0] + .015, a[1] + .015), (a[0] - .015, a[1] + .015)], z, z + 1.0, c, c)

# ==== Dronningensgade 24, the former college for nursery teachers
h = ny('Dronningensgade 24, Børnehaveseminariet'); q = Q((193.1, -5.9), (180.6, -3.8)); L = 12.67; E1 = 11.2; D = 11.4
f, r, b, l = mur(h, q, 0, L, 0, D, 0, E1, SEM); f2, r2, b2, l2 = mur(h, q, L, 18.0, 1.0, D, 0, E1, SEM); w = mur(h, q, 1.0, 13.0, D, 25.0, 0, E1, SEM); so, sv = w[2], w[1]
P = lambda s, d, z: (*q(s, d), z); T = 17.6; m = D / 2; v = .35
h.slope([P(-v, -v, E1), P(18.0, -v, E1), P(18.0, m, T), P(5.2, m, T)], SLA); h.slope([P(18.0, D + v, E1), P(-v, D + v, E1), P(5.2, m, T), P(18.0, m, T)], SLA); h.slope([P(-v, D + v, E1), P(-v, -v, E1), P(5.2, m, T), P(5.2, m, T)], SLA)
h.slope([P(13.0 + v, m, E1), P(13.0 + v, 25 + v, E1), P(7.0, 19.0, 17.9), P(7.0, m, 17.9)], SLA); h.slope([P(1.0 - v, 25 + v, E1), P(1.0 - v, m, E1), P(7.0, m, 17.9), P(7.0, 19.0, 17.9)], SLA); h.slope([P(13.0 + v, 25 + v, E1), P(1.0 - v, 25 + v, E1), P(7.0, 19.0, 17.9), P(7.0, 19.0, 17.9)], SLA)
TER = (.185, .080, .055); g = h.face(q(18.0, 1.0), q(18.0, D)); g.rect(0, g.L, 0, E1, TER, .02); G0 = h.face(q(18.0, 0), q(18.0, D)); G0.poly([(0, E1), (D, E1), (m, T + .1)], TER, .02); g.poly([(1.0, 8.3), (7.8, 7.4), (8.6, 10.0), (6.6, 12.6), (3.4, 12.9), (1.4, 10.6)], (.46, .35, .20), .03); g.rect(5.4, 6.4, 2.75, 3.3, BL_, .05)
for k in (f, f2, so, sv, w[3], r): k.box(-.05, k.L + .05, 10.3, 10.42, LYS, .10, 0); k.box(-.2, k.L + .2, 10.75, E1, LYS, .26, 0)
f.rect(0, L, 0, 1.95, (.27, .265, .25), .05); f.box(0, L, 1.95, 2.1, LYS, .10, 0); [f.rect(0, L, z, z + .02, (.17, .17, .16), .06) for z in (.5, 1.0, 1.5)]; [rund(f, x, 3.0, 6.7, 1.75) for x in (2.2, 5.7, 9.2)]; [f.window(x, .55, 1.35, 1.0, 2, 1, W, .07, .06) for x in (2.2, 5.7, 9.2)]
vin(f, (1.2, 3.4, 5.7, 8.0, 10.2), 8.1, 9.6, 1.0, 2, 3, W, .07, LYS); e = 2.65; f2.rect(0, f2.L, 0, 1.3, (.27, .265, .25), .05)
[bue(f2, e, 1.3, 4.7 - i * .18, 2.7 - i * .36, c, None, .02 + i * .012) for i, c in enumerate(((.20, .070, .042), (.155, .052, .032), (.10, .036, .024)))]; doer(f2, e, 1.35, 3.6, 1.6, (.075, .042, .028), .06); f2.rect(e - .8, e + .8, 3.64, 4.0, GLASS, .06)
f2.rect(e - 2.1, e + 2.1, 4.95, 5.5, LYS, .06); f2.label(e, 5.22, 3.9, .34, .075, 'BØRNEHAVESEMINARIUM', '#2c2b29'); trappe(h, f2, e, 3.4, 1.32, 8, (.42, .41, .39), .32); [f2.box(a, a + .3, 0, 1.6, (.33, .32, .30), 2.6, 0) for a in (e - 2.0, e + 1.7)]; vin(f2, (1.4, 3.9), 8.1, 9.6, 1.0, 2, 3, W, .07, LYS); vin(f2, (2.65,), 6.1, 7.2, 1.0, 2, 2, W, .07)
f2.rect(.25, .95, 1.75, 2.3, (.05, .10, .28), .06)
for x in (3.2, 6.9, 10.6): kvist(h, f, x, 11.75, 1.3, 1.5, 1.8, W, SLA, -.55)
# west side towards the car park; sv runs from the north corner to the south corner
X = lambda s: s + .6
[sv.window(X(s), 7.8, 10.1, 1.15, 3, 4, W, .06, .06) for s in (.95, 4.7, 8.55)]; vin(sv, [X(s) for s in (.95, 4.7, 8.55)], 5.25, 6.3, 1.25, 3, 2, W, .06, BL_); vin(sv, [X(s) for s in (.95, 4.7)], 2.1, 3.55, 1.3, 3, 3, W, .06, BL_); vin(sv, [X(s) for s in (7.35, 8.65, 9.9)], 2.25, 3.4, .65, 2, 2, W, .06, BL_)
sv.rect(0, sv.L, 0, .9, (.13, .050, .034), .03); [sv.window(X(s), .15, .7, .9, 2, 1, BL_, .05, .05) for s in (4.7, 8.6)]; altan(h, sv, .75, 2.35, 7.45, .9, (.13, .06, .045)); roer(sv, .15, 10.6); roer(sv, sv.L - .15, 10.6); roer(sv, 7.3, 4.6)
for x in (X(.3), X(4.4), X(8.6)): kvist(h, sv, x, 11.75, 1.5, 1.5, 1.9, W, SLA, -.6)
u = h.face(q(18.0, D), q(13.0, D)); u.box(-.1, u.L + .1, 10.75, E1, LYS, .26, 0); [u.window(4.0, z, z + 1.1, .75, 2, 3, W, .06, .05) for z in (2.6, 5.2, 8.2)]
# south side: spiral stair, creeper; so runs from the west corner (stair) to the east
[so.window(x, z, z + hh, 1.05, 3, 3, W, .06, .06) for x in (6.4, 9.6) for z, hh in ((2.1, 1.4), (5.3, 1.1), (7.8, 2.2))]; so.rect(3.25, 4.45, 7.35, 9.65, W, .05); so.rect(3.45, 4.25, 8.2, 9.5, GLASS, .065); altan(h, so, 2.6, 4.9, 7.35, 1.5, (.33, .345, .36)); sneglen(h, so.p(1.4, 0, 1.35)[:2], 1.2, 7.35, 39)
TO = lambda x: 9.4 + .8 * math.sin(x * 1.7) + .5 * math.sin(x * 4.1) if x > 5 else 4.2 + .9 * x
vildvin(so, 2.4, so.L, 0, TO, 1900, 5, [(x - .5, x + .5, z, z + hh) for x in (6.4, 9.6) for z, hh in ((2.1, 1.4), (5.3, 1.1), (7.8, 2.2))] + [(3.2, 4.5, 7.3, 9.7)]); vildvin(w[3], 0, 5, 0, lambda x: 9.0 - x, 420, 6); vildvin(sv, sv.L - 1.2, sv.L, 0, lambda x: 3.2, 70, 7); [kvist(h, so, x, 11.75, 1.4, 1.5, 1.9, W, SLA, -.6) for x in (3.8, 8.4)]
for s, d, z in ((14.8, 6.2, 19.6), (3.8, 8.6, 19.0), (9.2, 13.0, 19.8)): h.block([q(s - .75, d - .45), q(s + .75, d - .45), q(s + .75, d + .45), q(s - .75, d + .45)], 14.5, z, SEM, BL_); h.block([q(s - .83, d - .53), q(s + .83, d - .53), q(s + .83, d + .53), q(s - .83, d + .53)], z - .35, z - .15, (.16, .06, .04), BL_)
slut(h)

# ==== Dronningensgade 26, the job centre: concrete ground floor, brick piers and brown metal bays, slate roof
h = ny('Dronningensgade 26, Jobcenter'); q = Q((222.0, -11.6), (197.4, -7.4)); L = 24.95; D = 13.3; EV = 10.7; f, r, b, l = F = mur(h, q, 0, L, 0, D, 0, EV, RED); sadel(h, q, 0, L, 0, D, EV, 4.4, SKI, 's', RED, .25); BRU = (.070, .048, .034)
def fag(g, n, x0, x1):                                                    # one storey-high bay per pier
    st = (x1 - x0) / n
    for i in range(n):
        x = x0 + (i + .5) * st; w2 = st * .27
        for z in (3.95, 7.25): g.rect(x - w2, x + w2, z, z + 3.1, (.028, .020, .015), .02); g.box(x - w2, x + w2, z, z + .85, BRU, .16, 0); g.quad([(x - w2, z + .85), (x + w2, z + .85), (x + w2, z + 1.15), (x - w2, z + 1.15)], (.095, .080, .045), .1) if hasattr(g, 'quad') else g.rect(x - w2, x + w2, z + .85, z + 1.15, (.085, .072, .042), .08); g.rect(x - w2 + .07, x + w2 - .07, z + 1.2, z + 2.75, GLASS, .05); g.rect(x - .03, x + .03, z + 1.2, z + 2.75, BRU, .065); g.rect(x - w2, x + w2, z + 2.8, z + 3.1, BRU, .06)
    g.rect(0, g.L, .0, 3.75, CO, .02); g.box(-.05, g.L + .05, 3.3, 3.9, CO, .22, 0); g.rect(.2, g.L - .2, .95, 3.0, GLASS, .04)
    for i in range(int(g.L / 1.24) + 1): g.rect(i * 1.24, i * 1.24 + .09, .9, 3.05, BRU, .055)
    g.box(0, g.L, 0, .9, CO, .2, 0); linjer(g, 0, g.L, .02, .88, .21, (.23, .225, .205), .21, .025); [g.box(x0 + i * st - .19, x0 + i * st + .19, 0, 3.9, CO, .32, 0) for i in range(n + 1)]
fag(f, 9, .3, L - .3); fag(b, 9, .3, L - .3)
for g in F: g.box(-.1, g.L + .1, EV - .25, EV + .05, (.05, .05, .055), .28, 0)
f.rect(L - 3.2, L - 1.1, .05, 3.0, BRU, .22); [f.rect(L - 3.1 + i * 1.0, L - 2.2 + i * 1.0, .15, 2.9, GLASS, .24) for i in (0, 1)]; f.label(L - 1.85, 3.6, 1.7, .32, .34, 'Jobcenter', '#1d4e89')
[(f.rect(i * 2.73 + 1.2, i * 2.73 + 1.75, 1.6, 1.8, (.05, .14, .36), .06)) for i in range(8)]
R = [q(.6, D - .05), q(L - .6, D - .05), q(L - .6, D - 3.6), q(.6, D - 3.6)]; h.block(R[::-1], EV, 12.95, CO, SKI); g = h.face(q(L - .6, D - .05), q(.6, D - .05)); [(g.rect(.3 + i * 1.32, 1.42 + i * 1.32, 11.2, 12.5, (.030, .030, .032), .02), g.rect(.36 + i * 1.32, 1.36 + i * 1.32, 11.26, 12.44, GLASS, .035)) for i in range(18)]
for x in (3.4, 9.3, 15.4, 21.4): h.block([q(x - 1.1, 1.6), q(x + 1.1, 1.6), q(x + 1.1, 4.8), q(x - 1.1, 4.8)], EV, 13.2, (.055, .060, .070), SKI); k = h.face(q(x - 1.1, 1.6), q(x + 1.1, 1.6)); k.window(1.1, 12.0, 13.0, 1.9, 3, 1, BRU, .04, .05)
slut(h, ('Jobcenter Guldborgsund', 'service', 'office', f.p(L - 2.1, 0, 2)[:2]))
h = ny('Dronningensgade 24-26, mellembygning'); a, b_, c, d = (197.1, -9.4), (192.8, -8.7), (191.2, -17.8), (195.4, -18.6); R, F = ring(h, [a, b_, c, d], 8.6, CO); h.lid(R, 8.55, FELT, True); TEA = (.045, .16, .15)
g = h.face(a, b_); [g.rect(.2, g.L - .2, z, z + 2.0, GLASS, .03) for z in (3.4, 6.0)]; g.rect(.2, g.L - .2, .05, 2.8, (.10, .11, .115), .03); [g.rect(.3 + i * 1.3, 1.5 + i * 1.3, .1, 2.6, TEA, .045) for i in range(3)]; k = h.face((191.2, -17.9), (195.4, -18.7)); k.rect(.2, k.L - .2, .1, 2.6, TEA, .03); [k.rect(.2, k.L - .2, z, z + 2, GLASS, .03) for z in (3.4, 6.0)]; slut(h)

# ==== Guldborgsund Musikskole: long yellow-brick school, white cross-barred windows in three rows
h = ny('Guldborgsund Musikskole'); N0, S0 = (197.4, -52.3), (194.6, -99.7); LW = 47.48; sk = 47.48 - 24.4; at = lambda s: (N0[0] + (S0[0] - N0[0]) * s / LW, N0[1] + (S0[1] - N0[1]) * s / LW); EM = 9.5
R = [N0, S0, (215.9, -100.9), (216.9, -84.4), (206.7, -83.7), (208.6, -53.0)]; R, F = ring(h, R, EM, YEL); TA = (.058, .058, .062)
for p in ([N0, at(sk), (207.2, -76.0), (208.6, -53.0)], [at(sk), S0, (206.6, -100.4), (206.7, -76.0)], [(205.5, -100.3), (215.9, -100.9), (216.9, -84.4), (206.2, -83.7)]):
    q = Q(p[0], p[1]); valm(h, q, 0, math.dist(p[0], p[1]), 0, math.dist(p[1], p[2]), EM, 1.35, TA, .35)
for g in F: g.rect(0, g.L, 0, .55, (.085, .080, .070), .03); g.box(-.3, g.L + .3, EM - .14, EM + .04, (.10, .10, .10), .34, 0)
g = h.face(N0, S0); M = lambda s: LW - s; kv = lambda g, x, z0, z1, wd=1.12: (g.box(x - wd / 2 - .06, x + wd / 2 + .06, z0 - .1, z0, (.17, .155, .13), .09, 0), g.window(x, z0, z1, wd, 2, 2, W, .08, .05))
for i in range(12): x = M(3.24 + i * 1.77); kv(g, x, 7.3, 9.15); kv(g, x, 3.95, 5.8); kv(g, x, 1.0, 2.58)
for i in range(10): kv(g, M(25.97 + i * 1.5), 5.62, 8.0, .98)
for i in range(11): kv(g, M(26.1 + i * 1.68), 1.1, 2.65, 1.12)
[roer(g, x, 9.4) for x in (sk, .2, LW - .2)]; g.rect(M(46.9), M(45.9), 6.6, 8.05, B(.27, .17, .09), .02); kv(g, M(46.1), 1.2, 2.68); x = M(46.1); [g.poly([(x + r_ * math.cos(math.pi * i / 10), 4.55 + r_ * math.sin(math.pi * i / 10)) for i in range(20)], c, o) for r_, c, o in ((.56, W, .03), (.45, GLASS, .05))]
S = h.face(S0, (215.9, -100.9)); [kv(S, 6.6 + i * 2.2, *z) for i in range(7) for z in ((7.3, 9.15), (3.95, 5.8), (1.0, 2.58))]; S.rect(1.6, 2.8, 3.9, 5.8, B(.42, .33, .18), .02); S.box(3.9, 3.98, 4.6, 4.66, BL_, .8, 0); S.box(3.84, 4.04, 4.4, 4.6, W, .9, .6)
for a, b_, n in (((216.9, -84.4), (206.7, -83.7), 4), ((215.9, -100.9), (216.9, -84.4), 7), ((206.7, -83.7), (208.6, -53.0), 13), ((208.6, -53.0), N0, 0)):
    k = h.face(a, b_); [kv(k, 1.6 + i * (k.L - 3.2) / max(1, n - 1), *z) for i in range(n) for z in ((7.3, 9.15), (3.95, 5.8), (1.0, 2.58))]
    if not n: [kv(k, x, *z) for x in (3.4, 7.8) for z in ((5.62, 8.0), (1.1, 2.65))]
for x, y, z in ((200.6, -80, 11.7), (200.3, -90, 11.7), (200.1, -94, 11.4), (202.6, -60, 11.4), (202.2, -68, 11.4)): boks(h, (x, y), .7, .7, 10, z, (.30, .27, .22), BL_)
g.rect(LW - 1.9, LW - .9, 1.5, 2.2, (.05, .08, .16), .05); g.label(LW - 1.4, 1.85, .9, .3, .06, 'Musikskolen', '#ffffff'); slut(h, ('Guldborgsund Musikskole', 'service', 'music_school', g.p(LW - 3, 0, 2)[:2]))
h = ny('Musikskolen, vedbed'); a, b_ = (193.9, -62), (192.0, -94.0); haek(h, a, b_, 1.4, .3, 31, (.030, .060, .022)); slut(h)

# ==== Raadhusgaarden 22, SportsStore365: two gables, yellow brick to the left and old grey brick to the right, blue windows
h = ny('Rådhusgården 22, SportsStore365'); q = Q((179.5, -87.6), (159.3, -90.3)); BLU = (.035, .055, .19); D = 15.6
f, r, b, l = mur(h, q, 0, 6.1, 0, D, 0, 6.8, YEL); sadel(h, q, 0, 6.1, 0, D, 6.8, 1.85, SKI, 'd', YEL, .12); DG_ = (.075, .080, .088)
for x in (2.14, 4.66): [(f.box(x - .85, x + .85, z0 - .12, z0, (.17, .12, .07), .09, 0), f.window(x, z0, z1, 1.55, 3, 2, DG_, .09, .05)) for z0, z1 in ((5.1, 7.0), (1.7, 3.7))]
[r.window(x, z, z + 1.8, 1.4, 2, 2, DG_, .08) for x in (3, 7, 11) for z in (1.7, 5.0)]
f, r, b, l = mur(h, q, 6.1, 17.4, .1, D, 0, 7.6, OLD); sadel(h, q, 6.1, 17.4, .1, D, 7.6, 1.6, SKI, 'd', OLD, .12); x = 8.5 - 6.1
f.rect(x - .95, x + .95, 4.45, 7.15, BLU, .04); [f.rect(x + a, x + a + .78, 5.35, 6.5, GLASS, .055) for a in (-.86, .08)]; f.rect(x - .86, x + .86, 6.6, 7.05, GLASS, .055); altan(h, f, x - 1.05, x + 1.05, 4.45, .8, BLU)
f.rect(x - .95, x + .95, .1, 3.75, BLU, .04); [f.rect(x + a, x + a + .72, 1.1, 2.6, GLASS, .055) for a in (-.82, .1)]; f.rect(x - .86, x + .86, 2.85, 3.6, GLASS, .055); f.rect(x - 1.7, x - 1.15, 1.6, 2.0, W, .04)
for x in (11.7 - 6.1, 14.9 - 6.1): [(f.box(x - .85, x + .85, z0 - .12, z0, (.20, .18, .14), .09, 0), f.window(x, z0, z1, 1.6, 3, 2, BLU, .09, .05)) for z0, z1 in ((5.0, 7.0), (1.4, 3.7))]
f.label(7.2, 4.45, 3.4, .5, .06, 'SportsStore365', '#1a2c66'); [l.window(x, 5.1, 6.7, 1.3, 2, 2, BLU, .08) for x in (3, 7, 11)]
sk_ = (.20, .235, .28); f, r, b, l = mur(h, q, 17.4, 20.3, .3, 9.5, 0, 3.9, sk_); h.slope([(*q(17.4, .1), 4.55), (*q(17.4, 9.6), 4.55), (*q(20.5, 9.6), 3.85), (*q(20.5, .1), 3.85)], SKI); f.poly([(0, 3.9), (2.9, 3.9), (0, 4.5)], sk_); doer(f, 1.35, .1, 3.0, 2.1, BLU, .04); slut(h, ('SportsStore365', 'butik', 'sport', q(8.5, -.5)))
# ==== the old brick workshop beside it
h = ny('Rådhusgården, det gamle værksted'); q = Q((154.5, -101.8), (152.5, -87.9)); L = 14.04; f, r, b, l = F = mur(h, q, 0, L, 0, 5.7, 0, 6.3, OLD); fladt(h, F, 6.35, (.075, .07, .065), FELT); BV = (.085, .052, .033); IN = B(.42, .37, .25)
[(f.box(x - .62, x + .62, 4.0, 4.1, (.20, .18, .14), .08, 0), f.window(x, 4.1, 5.5, 1.1, 2, 3, BV, .07, .05)) for x in (1.5, 4.2, 7.0, 9.8, 12.5)]; [f.window(x, 1.2, 2.6, 1.1, 2, 3, BV, .07, .05) for x in (4.2, 12.5)]; f.rect(6.4, 7.6, 1.2, 2.6, IN, .02); doer(f, 1.5, .05, 2.2, 1.0, BV); f.rect(8.7, 10.9, .05, 2.6, BV, .04); [f.rect(8.7 + i * .22, 8.72 + i * .22, .05, 2.6, BL_, .055) for i in range(1, 10)]
r.rect(1.6, 2.8, 4.0, 5.4, IN, .02); [g.rect(0, g.L, 0, .45, (.13, .125, .11), .02) for g in F]; roer(f, L - .15, 6.2); slut(h)
# ---- the overgrown mound with a concrete ramp in front of the gable of Blog and Shop
h = ny('Rådhusgården, den tilgroede høj'); O = [(145.7, -78.6), (149.4, -78.2), (150.0, -86.6), (146.0, -87.2)]
for i, (k, z0, z1) in enumerate(((1, 0, .35), (.8, .35, .75), (.55, .75, 1.1))): cx, cy = 147.8, -82.6; h.block([(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in O][::-1], z0, z1, (.050, .075, .026), (.060, .090, .030))
haek(h, (147.3, -86.2), (147.0, -79.4), 2.2, 1.2, 77, (.050, .080, .024)); h.parts.append(Polygon(O)); [bar(h, a, b_, .15, .22, CO, solid=False) for a, b_ in ((O[1], O[2]), (O[0], O[1]))]; slut(h)

# ==== west side: the small two-storey house (white below, yellow brick above) and what is behind it
h = ny('Rådhusgården, gavlhuset'); q = Q((119.4, -57.3), (118.4, -50.5)); L = 6.87; WHI = (.60, .61, .61); f, r, b, l = F = mur(h, q, 0, L, 0, 8.0, 0, 7.3, YEL); BV = (.060, .030, .022)
[g.rect(0, g.L, 0, 4.0, WHI, .015) for g in F]; f.poly([(0, 7.3), (L, 7.3), (0, 8.2)], YEL); b.poly([(0, 7.3), (L, 7.3), (L, 8.2)], YEL); l.rect(0, l.L, 7.3, 8.2, YEL); h.slope([(*q(L + .15, -.15), 7.3), (*q(L + .15, 8.1), 7.3), (*q(-.1, 8.1), 8.25), (*q(-.1, -.15), 8.25)], FELT)
[f.window(x, z, z + 1.4, 1.15, 2, 2, BV, .08, .05) for x in (2.6, 5.05) for z in (5.35, 2.35)]; [r.window(x, z, z + 1.3, 1.1, 2, 2, BV, .08, .05) for x in (2.2, 5.6) for z in (5.35, 2.35)]; r.box(1.0, 7.0, 3.9, 4.0, DG, 1.1, 0); slut(h)
h = ny('Rådhusgården, bagved gavlhuset'); f, r, b, l = mur(h, q, .2, L, 8.1, 21, 0, 6.0, WHI); sadel(h, q, .2, L, 8.1, 21, 6.0, 3.2, SKI, 'd', WHI, .15); [r.window(x, z, z + 1.2, 1.0, 2, 2, BV) for x in (2, 5, 8, 11) for z in (1.1, 3.9)]; [skorst(h, r, x, 3.3, 8.5, 10.2, (.30, .27, .22), .7) for x in (1.2, 10.5)]; slut(h)
# ---- brown board shed with a white door, garages with flat roofs and a hedge
h = ny('Rådhusgården, skuret'); q = Q((128.8, -17.5), (141.8, -18.3)); L = 13.0; BR = (.105, .058, .036); f, r, b, l = F = mur(h, q, 0, L, 0, 2.8, 0, 2.55, BR); fladt(h, F, 2.6, (.06, .045, .035), FELT); [f.rect(0, L, z, z + .025, (.060, .034, .022), .02) for z in [.17 * i for i in range(1, 15)]]
f.rect(L - 1.75, L - .75, .05, 2.25, W, .04); f.rect(5.6, 6.6, 1.65, 1.95, (.62, .62, .60), .05); f.box(6.0, 6.25, 1.2, 1.6, BL_, .16, 0); slut(h)
h = ny('Rådhusgården, garagerne'); R, F = ring(h, [(126.0, -19.6), (129.4, -19.6), (129.4, -36.4), (122.6, -36.9)], 2.35, (.46, .45, .42)); flat(h, R, 2.35, .25, .22, (.20, .20, .195)); g = max(F, key=lambda g: g.n[0]); [(g.rect(.5 + i * 2.75, 2.95 + i * 2.75, .05, 2.1, (.40, .41, .41), .03), [g.rect(.5 + i * 2.75, 2.95 + i * 2.75, z, z + .02, (.27, .28, .28), .04) for z in (.45, .85, 1.25, 1.65)]) for i in range(6)]; slut(h)
h = ny('Rådhusgården, hækken'); haek(h, (140.6, -20.2), (140.9, -29.6), 1.0, 1.35, 41, (.045, .080, .024)); slut(h)

# ==== the car park: bays, give-way teeth, P signs and chargers
HV_ = (.60, .60, .59)
CARS = []; RB = random.Random(1912)
def baase(navn, a, b, n, d, side, fyldt=.8):                                        # n bays along a -> b, d metres deep to the given side
    h = ny(navn); L = math.dist(a, b); t = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); k = (-t[1] * side, t[0] * side); s = L / n
    CARS.extend((a[0] + t[0] * (i + .5) * s + k[0] * (d / 2 + RB.uniform(-.15, .2)), a[1] + t[1] * (i + .5) * s + k[1] * d / 2, math.atan2(*k) + (math.pi if RB.random() < .7 else 0), RB.randrange(1 << 16)) for i in range(n) if RB.random() < fyldt)
    for i in range(n + 1):
        p = (a[0] + t[0] * i * s, a[1] + t[1] * i * s); e = (p[0] + k[0] * d, p[1] + k[1] * d); w = .05; q4 = [(p[0] - t[0] * w, p[1] - t[1] * w, .035), (p[0] + t[0] * w, p[1] + t[1] * w, .035), (e[0] + t[0] * w, e[1] + t[1] * w, .035), (e[0] - t[0] * w, e[1] - t[1] * w, .035)]
        h.slope(q4 if Polygon([v[:2] for v in q4]).exterior.is_ccw else q4[::-1], HV_)
    h.parts = [Point(a).buffer(.02)]; slut(h)
for navn, *v in (('ved seminariet', (177.2, -16.6), (175.5, -26.6), 4, 4.7, -1), ('ved jobcentret', (180.6, -33.9), (219.0, -38.4), 15, 4.6, 1), ('ved træerne, vest', (154.9, -8.6), (154.9, -29.0), 8, 4.6, -1), ('ved træerne, øst', (156.8, -8.6), (156.8, -29.0), 8, 4.6, 1),
    ('i midten, nord', (155.0, -50.4), (188.4, -46.8), 13, 4.4, 1), ('i midten, syd', (155.0, -51.6), (188.4, -48.0), 13, 4.4, -1), ('mod syd', (166.0, -73.4), (180.0, -71.7), 5, 4.7, 1), ('ved SportsStore', (161.2, -88.4), (178.6, -86.0), 7, 4.7, 1), ('ved musikskolen', (191.0, -80.0), (192.1, -62.0), 7, 4.6, 1),
    ('ved græsset', (121.5, -59.6), (143.2, -56.2), 8, 4.5, -1), ('ved Blog and Shop', (121.0, -77.9), (143.0, -75.9), 8, 4.5, 1), ('mod nordvest', (125.5, -40.0), (140.6, -38.0), 6, 4.3, -1)): baase('Rådhusgården, p-båse ' + navn, *v)
EGNE = Polygon([(108, -36), (148, -36), (148, 0), (176, -4), (178, -28), (222, -31), (222, -41), (193, -46), (193, -95), (150, -88), (108, -80)])        # only the cars above are parked here
h = ny('Rådhusgården, vigelinje')
for i in range(5): x, y = 141.8 + .2 * i, -47.4 + i * .95; h.slope([(x, y, .035), (x + .75, y + .22, .035), (x, y + .5, .035), (x, y + .5, .035)], HV_)
h.parts = [Point(142, -47).buffer(.02)]; slut(h)
def pskilt(h, p, t=(0, -1)):
    boks(h, p, .07, .07, 0, 2.9, (.30, .31, .32)); a, b_ = (p[0] - t[1] * .3, p[1] + t[0] * .3), (p[0] + t[1] * .3, p[1] - t[0] * .3)
    for u, v_ in ((a, b_), (b_, a)): g = h.face(u, v_); g.rect(0, .6, 2.25, 2.85, W, .045); g.rect(.03, .57, 2.28, 2.82, (.02, .12, .48), .05); g.label(.3, 2.55, .34, .42, .055, 'P', '#ffffff'); g.rect(.03, .57, 1.95, 2.2, (.02, .12, .48), .05)
h = ny('Rådhusgården, p-skilte'); [pskilt(h, p) for p in ((155.9, -17.4), (176.9, -30.6), (171.6, -29.4))]; h.parts = [Point(155.9, -17.4).buffer(.1)]; slut(h)
h = ny('Rådhusgården, ladestandere')
for p in ((152.6, -3.2), (152.9, -6.2)): boks(h, p, .3, .3, 0, 1.5, (.05, .055, .06)); g = h.face((p[0] - .15, p[1] + .15), (p[0] - .15, p[1] - .15)); g.rect(.05, .25, 1.05, 1.35, (.10, .45, .30), .01); g.rect(.05, .25, .1, .18, (.10, .45, .30), .01)
h.parts = [Point(152.6, -3.2).buffer(.2)]; slut(h)

CLEAR = [Polygon([(173.8, -3.0), (222.4, -10.8), (224.7, -25.8), (195.0, -21.5), (187.2, -30.2), (176.4, -28.2)]), Polygon([(194, -52), (209.4, -52.6), (207.4, -83), (217.6, -83.8), (216.6, -101.6), (194, -100.4)]), Polygon([(146, -88), (153, -87.3), (155.2, -102.2), (148.4, -103.2)]), Polygon([(158.6, -89.6), (179.8, -86.8), (182, -103), (158.4, -106.8)]), Polygon([(97, -49), (119, -49.8), (120, -58), (98, -61.4)])]
YARDS, LANES, NYTRAE, PAVED = [], [], [], []
LAWNS = [Polygon([(155.1, -4), (156.6, -4), (156.6, -33.0), (155.1, -33.0)]), Polygon([(108.6, -53.0), (143.8, -47.6), (146.0, -51.6), (143.4, -55.8), (121, -59.2)]), Polygon([(152.0, -48.4), (154.6, -47.6), (155, -50.4), (188.6, -46.8), (189, -48), (155, -51.6), (155, -54.6), (152.4, -55.2)]), Polygon([(192.8, -56), (194.8, -56), (192.8, -96), (191.2, -96)]), Polygon([(141.6, -19), (143.4, -19), (143.4, -36), (141.6, -36)])]
ASFALT = [Polygon([(146, 3), (174, -2), (176, -15), (174, -30), (190, -31), (195, -22), (224, -26), (221, -44), (209, -51), (194, -51), (191, -100), (181, -99), (179, -86), (159, -88), (152, -86), (149, -78), (120, -77), (108, -71), (108, -58.6), (121, -58), (119, -49), (108, -48), (122, -38), (130, -37), (129.6, -20.4), (143, -20.4), (143, 3)])]
