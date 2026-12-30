# Loeyesgade from Markedsgade to Oesterbrogade, both sides, with Lollandsgade and the car park behind the row houses.
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Seen: every front in Loeyesgade, the fences and the west gable by the car park, and Lollandsgade at an angle from its corner (Street View does not go into that street).
# Guessed: all backs and yards, the doors and small windows in the far half of Lollandsgade, and the south side of the terrace nos. 30-44.
import math
from shapely.geometry import Polygon, Point, LineString
import gadehuse as G
from gadehuse import B, GLASS, SLATE, bar, haek
from strandgade import W, BL_, DG, CON, doer, roer, skorst, lys, garage, bue, buet, rude
from stald import ROT, stakit, tag as pkv
from voldgade import RM
from vendersgade import linje, sokkel, kam, BLYG, MOS
from markedsgade import trin, flise

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
ZINK = (.40, .43, .45)

def tagflade(h, q, F, x0, x1, D, e, r, roof, gav=None, ov=.22):                  # two slopes with the ridge along the street
    k = r / (D / 2)
    for d0, s in ((-ov, 1), (D + ov, -1)):
        S = [(*q(x0, d0), e - k * ov), (*q(x1, d0), e - k * ov), (*q(x1, D / 2), e + r), (*q(x0, D / 2), e + r)]; h.slope(S if s > 0 else [S[1], S[0], S[3], S[2]], roof)
    f = F[0]; f.box(x0, x1, e - k * ov - .1, e - k * ov + .02, ZINK, ov + .1, ov - .02)
    if gav: [F[i].poly([(0, e), (D, e), (D / 2, e + r)], g) for i, g in ((1, gav[1]), (3, gav[0]))]
def fag(f, x, z0, z1, w, n=2, nz=2, fr=W, sb=(.30, .30, .29)): f.window(x, z0, z1, w, n, nz, fr, .08, .04); f.box(x - w / 2 - .1, x + w / 2 + .1, z0 - .12, z0 - .01, sb, .12, 0)
def ind(f, x, z0, z1, w=.95, c=W, glas=None, om=None, tr=None):
    if om: f.rect(x - w / 2 - .1, x + w / 2 + .1, z0, z1 + .1, om, .03)
    doer(f, x, z0, z1, w, c, .05, glas)
    if tr: trin(f, x, w + .4, max(1, round(z0 / .17)), tr)

# ================= nos. 14-28 and 46-48: red brick semi-detached houses with pointed dormers, blue woodwork and low entrances in between
RK, ORT, BLT, BET = B(.315, .115, .066), (.36, .110, .050), (.045, .150, .270), (.40, .39, .365)
def spids(h, f, x, z, w, hh, back, c, kant, roof, o, spr=.95):                   # dormer with a steep pointed roof of its own
    f.poly([(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + hh), (x, z + hh + spr), (x - w / 2, z + hh)], c, o); f.window(x, z + .12, z + hh + .02, w - .3, 2, 1, BLT, .08, o + .04)
    for s in (-1, 1):
        u, v = x + s * w / 2, x + s * (w / 2 + .2); T = [f.p(u, z, o), f.p(u, z + hh, o), f.p(u, z + hh, o - back), f.p(u, z, o - back)]; h.quad(T, c); h.quad(T[::-1], c)
        lo, hi = z + hh - .2, z + hh + spr + .08; S = [f.p(v, lo, o + .22), f.p(x, hi, o + .22), f.p(x, hi, o - back - .9), f.p(v, lo, o - back)]; h.slope([S[3], S[0], S[1], S[2]] if s < 0 else [S[0], S[3], S[2], S[1]], roof)
        f.poly([(v, lo - .16), (x, hi - .2), (x, hi), (v, lo + .02)][::s], kant, o + .24)
def dobbelt(h, q, L, D, wx, kx, dx, nr, kant=(BLT, BLT), extra=()):
    F = mur(h, q, 0, L, 0, D, 0, 3.05, RK); f, r, b, l = F; [g.rect(0, g.L, 0, .33, BET, .02) for g in F]; tagflade(h, q, F, 0, L, D, 3.05, 5.2, ORT, (RK, RK)); f.box(0, L, 2.68, 2.8, B(.29, .10, .055), .03, 0)
    for x, w in wx: fag(f, x, 1.4, 2.56, w, 2 if w > 1 else 1, 1, BLT, (.33, .30, .27)); fag(b, L - x, 1.4, 2.56, w, 2 if w > 1 else 1, 1, BLT)
    for x, k in zip(kx, kant): spids(h, f, x, 4.2, 1.45, 1.35, 3.4, (.48, .47, .44), k, ORT, -1.15)
    for x in dx: h.block([f.p(x - .14, 0, -.75)[:2], f.p(x + .14, 0, -.75)[:2], f.p(x + .14, 0, -1.03)[:2], f.p(x - .14, 0, -1.03)[:2]][::-1], 3.6, 4.85, (.55, .56, .56), (.62, .63, .63))
    for x in extra: lys(h, f, x, 3.05, 5.2, D / 2, .42, .75, 1.0)
    [f.rect(L / 2 + u - .1, L / 2 + u + .1, 2.38, 2.54, (.46, .44, .40), .02) for u in (-.35, .35)]; [f.label(x, 2.2, .2, .18, .03, n, '#ffffff', '#22305c') for x, n in zip((.18, L - .18), nr)]; roer(f, L - .1, 2.9, ZINK); [lys(h, b, x, 3.05, 5.2, D / 2, .35, .8, 1.1) for x in (L * .28, L * .72)]; return F
def bislag(h, q, x0, x1, d0, d1, n, e=2.3, r=1.25, nr=()):                        # the low entrance: roof rising away from the street, one or two blue doors
    F = mur(h, q, x0, x1, d0, d1, 0, e, RK); f, r_, b, l = F; w = x1 - x0; h.slope([(*q(x0, d0 - .25), e - .06), (*q(x1, d0 - .25), e - .06), (*q(x1, d1), e + r), (*q(x0, d1), e + r)], ORT); b.rect(0, w, e, e + r, RK)
    r_.poly([(0, e), (d1 - d0, e), (d1 - d0, e + r)], RK); l.poly([(0, e), (d1 - d0, e), (0, e + r)], RK); f.box(0, w, e - .14, e - .04, ZINK, .34, .22)
    for x in ((w / 2,) if n == 1 else (.6, w - .6)): f.rect(x - .5, x + .5, .12, 2.18, W, .025); f.rect(x - .45, x + .45, .12, 2.12, (.035, .115, .235), .04); bue(f, x, 1.62, 1.95, .5, GLASS, .24, .055); f.rect(x - .45, x + .45, .12, .3, (.55, .56, .56), .055); f.box(x - .55, x + .55, 0, .1, (.42, .42, .41), .7, 0)
    if n == 2: [f.box(w / 2 + u - .22, w / 2 + u + .22, 0, .85, (.055, .075, .05), .5, .06) for u in (-.4, .4)]; [f.box(w / 2 + u - .13, w / 2 + u + .13, 1.35, 1.75, (.55, .55, .54), .12, 0) for u in (-.55, .55)]
    else: r_.rect(.2, .8, 1.3, 1.6, BL_, .03)
W4, D4 = ((1.7, .75), (3.4, 1.15), (5.75, 1.15), (7.45, .75)), (1.7, 7.4)
h = ny('Løyesgade 46-48'); q = Q((205.0, -554.3), (214.1, -553.6)); dobbelt(h, q, 9.13, 10.4, W4, (3.2, 5.9), D4, ('48', '46'), (BLT, W)); bislag(h, q, -2.5, 0, 2.8, 6.9, 1); bislag(h, q, 9.13, 11.5, 2.8, 6.9, 1); slut(h)
h = ny('Løyesgade 18-28'); q = Q((227.7, -552.6), (262.8, -550.1))
for i, nr in enumerate((('28', '26'), ('24', '22'), ('20', '18'))): x0 = 13.05 * i; qq = (lambda s, d, x0=x0: q(s + x0, d)); dobbelt(h, qq, 9.05, 10.4, W4, (3.15, 5.85), D4, nr, (W, BLT) if i == 0 else (BLT, BLT))
bislag(h, q, -2.6, 0, 2.7, 6.8, 1); bislag(h, q, 9.05, 13.05, 2.7, 6.8, 2); bislag(h, q, 22.1, 26.1, 2.7, 6.8, 2); bislag(h, q, 35.15, 37.4, 2.7, 6.8, 1); slut(h)
h = ny('Løyesgade 14-16'); q = Q((270.0, -549.6), (280.7, -548.8)); dobbelt(h, q, 10.73, 10.4, ((1.8, .8), (4.0, 1.2), (6.55, 1.2), (8.9, .85)), (2.35, 8.3), (4.7, 6.2), ('16', '14'), (W, BLT), (4.5, 6.4)); bislag(h, q, -2.1, 0, 2.7, 6.7, 1); bislag(h, q, 10.73, 12.6, 2.9, 6.7, 1); slut(h)

# ---- the terrace nos. 30-44 behind the gardens, the garden sheds and the grey fences by the car park
h = ny('Løyesgade 30-44'); q = Q((224.5, -523.4), (262.9, -520.6)); L, D = 38.5, 7.8; F = mur(h, q, 0, L, 0, D, 0, 3.0, RK); f, r, b, l = F; tagflade(h, q, F, 0, L, D, 3.0, 4.6, ORT, (RK, RK), .4)
for i in range(8): x = 2.4 + i * 4.81; fag(f, x - .9, 1.0, 2.35, 1.3, 2, 1, BLT); ind(f, x + .75, .1, 2.2, .9, BLT, True); lys(h, f, x, 3.0, 4.6, D / 2, .5 if i % 2 else .3, .8, 1.1); fag(b, L - x, 1.2, 2.35, 1.2, 2, 1, BLT)
[spids(h, b, x, 4.0, 1.4, 1.2, 2.6, (.48, .47, .44), BLT, ORT, -1.0) for x in (8.4, 13.0, 27.0, 31.5)]
l.rect(.35, 3.3, .05, 2.75, (.60, .61, .60), .10); [l.rect(x, x + .12, .05, 2.8, BLT, .12) for x in (.3, 1.3, 2.3, 3.3)]; [l.poly(p, BLT, .5) for p in ([(-.4, 2.75), (3.9, 7.35), (3.9, 7.7), (-.4, 3.05)], [(3.9, 7.35), (8.2, 2.75), (8.2, 3.05), (3.9, 7.7)])]; l.box(-.1, 7.9, 2.75, 2.95, BLT, .5, 0)
[l.box(x, x + .14, 0 if x > 4.4 else 2.9, z, BLT, .5, .38) for x, z in ((.1, 3.0), (3.35, 6.8), (5.0, 6.0), (7.6, 3.0))]; [l.box(.9, 5.0, z, z + .07, BLT, .48, .4) for z in (3.25, 3.55, 3.85)]; l.rect(2.4, 3.2, 3.0, 5.0, (.04, .09, .15), .04)
for i in range(12): l.box(4.9 + i * .24, 5.16 + i * .24, 2.7 - i * .23, 2.76 - i * .23, (.42, .42, .41), 1.35, .5)
[l.poly([(4.9, z0), (7.8, z0 - 2.78), (7.8, z0 - 2.66), (4.9, z0 + .12)], BLT, 1.36) for z0 in (3.1, 3.4, 3.7)]; slut(h)
HG = (.125, .130, .142)
def skur(n, a, c, D, c_=(.50, .50, .48)):
    h = ny(n); q = Q(a, c); L = math.dist(a, c); F = mur(h, q, 0, L, 0, D, 0, 2.15, c_); f, r, b, l = F; tagflade(h, q, F, 0, L, D, 2.15, 1.25, ORT, (c_, c_), .2); m = D / 2
    for g in (r, l): [g.poly(p, BLT, .04) for p in ([(-.2, 1.92), (m, 3.2), (m, 3.42), (-.2, 2.12)], [(m, 3.2), (D + .2, 1.92), (D + .2, 2.12), (m, 3.42)])]; g.rect(m - .07, m + .07, 2.1, 3.25, BLT, .035); g.rect(0, D, 2.05, 2.2, BLT, .035)
    for g in (f, b): [ind(g, x, .05, 2.0, .85, BLT) for x in (L * .25, L * .75)]
    slut(h)
for i, (x0, y0, x1, y1) in enumerate(((228.0, -535.6, 234.2, -535.1), (241.1, -534.5, 247.2, -534.1), (254.2, -533.7, 260.3, -533.3), (231.6, -531.0, 237.8, -530.6), (250.8, -529.4, 257.0, -529.0), (271.1, -532.5, 277.3, -532.0), (202.4, -534.9, 208.2, -534.5), (205.6, -537.2, 211.5, -536.7))): skur('Løyesgade, haveskur %d' % (i + 1), (x0, y0), (x1, y1), 2.75)
def plank(n, P, z=1.75, c=HG, k=(.080, .084, .092), st=2.2):                       # grey fence of lying boards between posts
    h = ny(n)
    for a, c_ in zip(P, P[1:]):
        g = bar(h, a, c_, .06, z, c, solid=False); w = h.face(c_, a); m = max(1, round(g.L / st)); [e.rect(0, e.L, .22 * i, .22 * i + .018, k, .04) for e in (g, w) for i in range(1, int(z / .22) + 1)]; [e.box(i * e.L / m - .06, i * e.L / m + .06, 0, z + .08, (.20, .205, .215), .07, 0) for e in (g, w) for i in range(m + 1)]
    h.parts = [LineString(p).buffer(.08) for p in zip(P, P[1:])]; slut(h)
plank('Løyesgade 48, hegnet', [(202.0, -532.0), (213.4, -531.6), (214.3, -543.0)]); plank('Løyesgade 28, hegnet', [(225.6, -541.6), (224.2, -528.4)]); plank('Løyesgade 28-44, hegnet', [(224.4, -529.8), (264.9, -526.9), (265.6, -540.0)]); plank('Løyesgade 30, hegnet', [(224.2, -527.0), (223.6, -523.8)])
h = ny('Løyesgade, sten ved indkørslen')
for i, y in enumerate((-534.9, -538.0, -541.5, -545.7, -549.6)):
    for x in (216.0 - (y + 545) * .08 * 0 + (y + 549) * -.05, 222.4 + (y + 549) * -.05): R = [(x + (.42 + .06 * ((i + j) % 3)) * math.cos(j * math.pi / 3.5), y + .32 * math.sin(j * math.pi / 3.5)) for j in range(7)][::-1]; h.block(R, 0, .32, (.60, .60, .58), (.64, .64, .62)); h.block([(x + .7 * (u - x), y + .7 * (v - y)) for u, v in R],   .32, .5, (.62, .62, .60), (.66, .66, .64))
h.parts = [Point(216.2, -549.6).buffer(.2)]; slut(h)
h = ny('Løyesgade 50, plankeværket'); stakit(h, [(190.9, -555.0), (202.0, -554.2)], 1.8, (.150, .065, .045), .16, .15, 2.4); h.block([(198.4, -555.3), (199.3, -555.25), (199.3, -554.85), (198.4, -554.9)], 0, .95, (.075, .09, .065), (.09, .105, .08)); slut(h)

# ================= nos. 2-12: small plastered houses with dormers on the north side
def raekke(n, a, c, D, e, r, dele, gav):                                         # a row of small houses under one ridge; dele = (x0, x1, wall, roof)
    h = ny(n); q = Q(a, c); L = math.dist(a, c); F = mur(h, q, 0, L, 0, D, 0, e, dele[0][2]); f = F[0]
    for x0, x1, k, t in dele: f.rect(x0, x1, 0, e, k, .012); f.box(x0, x1, e - .22, e - .04, tuple(v * .92 for v in k) if isinstance(k[0], float) else k, .1, 0); tagflade(h, q, F, x0 - (.12 if x0 == 0 else 0), x1 + (.12 if x1 > L - .1 else 0), D, e, r, t)
    for i, k in ((1, gav[1]), (3, gav[0])): F[i].rect(0, D, 0, e, k, .012); F[i].poly([(0, e), (D, e), (D / 2, e + r)], k, .012)
    vin(F[2], [1.4 + i * 2.6 for i in range(int((L - 1.4) / 2.6) + 1)], 1.0, 2.3, 1.0, 2, 2, W); return h, q, L, F
MG = (.095, .093, .090); HVD = (.68, .68, .66)
h, q, L, F = raekke('Løyesgade 10-12', (285.6, -548.6), (296.9, -547.8), 9.2, 2.85, 4.5, ((0, 5.7, HVD, MG), (5.7, 11.33, HVD, (.17, .135, .11))), ((.60, .57, .50), (.64, .64, .62))); f, r, b, l = F; f.rect(5.7, L, 0, .25, (.42, .42, .41), .02)
fag(f, 2.2, .9, 2.3, 1.55, 3, 2, W); f.rect(4.55, 5.55, .12, 2.42, (.26, .20, .14), .02); ind(f, 5.05, .15, 2.35, .88, W, True); ind(f, 6.4, .15, 2.35, .88, W, True); [fag(f, x, .9, 2.3, .88) for x in (8.6, 10.0)]; [f.box(x - .22, x + .22, 1.1, 1.45, (.30, .31, .31), .14, 0) for x in (4.1, 7.3)]
pkv(h, f, 2.1, 3.55, 1.75, 1.45, 2.8, (.52, .53, .52), BLYG, -.75); f.rect(1.45, 2.75, 3.8, 4.95, GLASS, -.68); pkv(h, f, 9.5, 3.7, 1.2, 1.25, 2.6, HVD, (.17, .135, .11), -.8); kam(h, f, (5.7,), 2.85, 4.5, 9.2, (.42, .44, .46), .28); roer(f, 5.7, 2.7, (.44, .46, .47))
[f.box(x, x + .75, .1, .95, (.13, .15, .11), .5, .05) for x in (.35, 1.15)]; f.label(4.2, 2.2, .3, .2, .03, '12', '#55524a'); f.label(6.4, 2.6, .24, .18, .03, '10', '#ffffff', '#22305c'); slut(h)
h = ny('Løyesgade 12, muren'); g = bar(h, (285.3, -548.5), (283.4, -546.6), .22, 1.95, B(.50, .40, .24), (.30, .12, .07)); slut(h)
GB8 = (.56, .54, .49); h, q, L, F = raekke('Løyesgade 6-8', (299.6, -547.6), (312.6, -546.6), 9.2, 3.35, 4.35, ((0, 6.3, GB8, (.42, .125, .055)), (6.3, 13.04, HVD, (.40, .115, .05))), ((.46, .45, .40), B(.40, .32, .21))); f, r, b, l = F
[fag(f, x, 1.1, 2.7, .95, 2, 2, W, (.20, .17, .15)) for x in (1.5, 3.2, 5.0, 7.7, 9.4, 11.2)]; [f.rect(i * .26, i * .26 + .13, 3.02, 3.13, B(.44, .37, .25), .06) for i in range(50)]; f.box(0, L, 3.13, 3.3, (.44, .38, .27), .12, 0)
pkv(h, f, 3.5, 4.0, 1.95, 1.4, 2.7, W, (.50, .51, .51), -.8); pkv(h, f, 10.0, 4.0, 1.7, 1.45, 2.8, (.40, .41, .41), (.44, .46, .47), -.8); [f.window(x, 4.15, 5.35, 1.4, 3, 2, W, .07, -.72) for x in (3.5, 10.0)]; kam(h, f, (6.3,), 3.35, 4.35, 9.2, (.26, .16, .12), .3); [roer(f, x, 3.2, ZINK) for x in (6.15, 6.45)]; [skorst(h, f, x, 5.0, 7.0, 8.5, RM, .6) for x in (4.4, 8.3)]
f.label(.5, 2.75, .16, .2, .03, '8', '#3a3a38'); f.label(12.7, 2.6, .16, .2, .03, '6', '#3a3a38'); slut(h)
CR4 = (.66, .555, .395); h, q, L, F = raekke('Løyesgade 2-4', (314.7, -546.3), (325.9, -545.5), 8.6, 3.3, 4.0, ((0, 5.6, CR4, (.36, .060, .045)), (5.6, 11.23, (.090, .096, .102), (.21, .125, .080))), ((.50, .37, .17), (.40, .40, .40))); f, r, b, l = F
f.rect(0, 5.6, 0, .42, (.27, .21, .17), .025); fag(f, 2.0, 1.25, 2.7, 1.85, 3, 2, W); ind(f, 4.6, .3, 2.75, .95, W, None, None, CON); ind(f, 6.25, .3, 2.75, .95, W, None, None, CON); fag(f, 8.75, 1.25, 2.65, 1.85, 3, 1, W, W); [f.box(x - .28, x + .28, 1.25, 1.65, k, .2, 0) for x, k in ((3.55, (.42, .41, .39)), (7.25, W))]; [f.rect(5.7 + i * .3, 5.85 + i * .3, 3.02, 3.12, W, .06) for i in range(18)]
pkv(h, f, 3.1, 3.95, 1.85, 1.4, 2.7, W, (.25, .20, .17), -.8); f.window(3.1, 4.1, 5.3, 1.45, 3, 2, W, .07, -.72); pkv(h, f, 9.3, 3.95, 1.35, 1.3, 2.6, W, (.24, .20, .17), -.8); [lys(h, f, x, 3.3, 4.0, 4.3, .45, .7, .8) for x in (5.0, 7.1)]; kam(h, f, (5.6,), 3.3, 4.0, 8.6, (.22, .14, .10), .3); [skorst(h, f, x, 4.7, 6.7, 8.0, RM, .55) for x in (4.6, 7.4)]; roer(f, .1, 3.1, ZINK)
[f.box(x, x + .62, 0, .85, k, .4, .05) for x, k in ((.85, (.30, .33, .35)), (1.5, (.13, .17, .12)), (2.15, (.13, .17, .12)))]; f.label(4.6, 2.95, .22, .18, .03, '4', '#ffffff', '#22305c'); slut(h)
h = ny('Østerbrogade 12'); q = Q((331.0, -542.7), (339.9, -545.0)); L, D = 9.2, 12.3; F = mur(h, q, 0, L, 0, D, 0, 3.1, HVD); f, r, b, l = F; sadel(h, q, 0, L, 0, D, 3.1, 4.6, ROT, 'd', HVD, .08); [f.window(x, 4.4, 5.75, .85, 2, 3, W, .07, .05) for x in (3.65, 5.5)]; f.window(6.3, 1.3, 2.75, 1.15, 3, 3, W, .07, .05); f.box(.35, .75, 1.1, 1.55, (.42, .44, .46), .18, 0)
vin(r, (2, 5, 8, 10.6), 1.1, 2.5, 1.1, 2, 2, W); vin(l, (3, 6, 9.5), 1.1, 2.4, 1.0, 2, 2, W); kvist(h, l, 8.2, 3.2, 3.4, 2.1, 2.4, HVD, BLYG, -.1, 3, HVD); slut(h)
h = ny('Løyesgade 2, hegnet'); stakit(h, [(326.1, -545.4), (327.4, -544.9)], 1.6, W, .2, .19, 1.4); slut(h); plank('Løyesgade 2, flethegnet', [(327.5, -544.8), (331.0, -543.0)], 1.75, (.33, .29, .20), (.20, .17, .11), 1.8)

h = ny('Løyesgade, pullerterne mod Brovejen'); PZ = [(340.6, -545.4), (338.2, -547.0), (335.8, -548.5), (333.4, -550.0)]
for x, y in PZ: R = [(x + .11 * math.cos(math.pi * i / 4), y + .11 * math.sin(math.pi * i / 4)) for i in range(8)][::-1]; h.block(R, 0, .85, (.40, .37, .28), (.36, .33, .25)); h.block([(x + 1.06 * (u - x), y + 1.06 * (v - y)) for u, v in R], .62, .74, (.45, .05, .04), None)
for a, c in (((333.0, -551.0), (331.2, -554.4)), ((331.2, -554.4), (333.0, -551.0))): g = h.face(a, c); n = 7; [g.rect(i * g.L / n, (i + 1) * g.L / n, .55, .95, ((.50, .045, .035), W)[i % 2], .03) for i in range(n)]; [g.rect(x - .04, x + .04, 0, .95, (.42, .43, .44), .02) for x in (.3, g.L - .3)]
h.parts = [LineString([(333.0, -551.0), (331.2, -554.4)]).buffer(.08)] + [Point(p).buffer(.12) for p in PZ]; slut(h)

# ================= nos. 1-17: the south side
SO1 = (.060, .060, .062)
h, q, L, F = raekke('Løyesgade 1-3', (320.9, -555.5), (309.4, -556.4), 8.6, 3.05, 4.25, ((0, 5.65, (.55, .55, .54), SO1), (5.65, 11.53, (.52, .285, .095), SO1)), ((.52, .52, .50), (.62, .52, .36))); f, r, b, l = F
f.rect(0, 5.65, 0, .3, BL_, .02); ind(f, 1.2, .35, 2.5, .95, W, True, None, CON); [fag(f, x, 1.0, 2.5, .88) for x in (2.85, 4.65)]; [fag(f, x, 1.0, 2.5, .95, 2, 2, W, (.09, .06, .05)) for x in (6.8, 8.6)]; ind(f, 10.3, .35, 2.5, .95, W, True, None, CON); f.box(5.65, L, 2.78, 2.95, (.09, .055, .045), .12, 0)
for x, w, k in ((2.6, 1.75, (.33, .35, .36)), (8.4, 1.6, (.085, .088, .095))): pkv(h, f, x, 3.6, w, 1.45, 2.7, k, k, -.75); f.window(x, 3.75, 5.0, w - .35, 3, 2 if x < 5 else 1, W, .07, -.67)
kam(h, f, (5.65,), 3.05, 4.25, 8.6, (.20, .10, .07), .28); [skorst(h, f, x, 5.0, 6.6, 7.9, k, .6) for x, k in ((3.6, (.36, .34, .31)), (7.4, RM))]; [roer(f, x, 2.9, k) for x, k in ((.1, ZINK), (L - .08, BL_))]; f.box(.25, .7, 1.05, 1.4, (.42, .44, .45), .16, 0); f.label(10.3, 2.72, .18, .22, .03, '3', '#4a2f1c'); f.label(.55, 2.4, .2, .2, .03, '1', '#ffffff', '#22305c')
r.window(3.2, 3.9, 5.0, .75, 2, 1, W, .07, .03); r.window(4.9, 4.0, 4.7, .4, 1, 1, W, .07, .03); slut(h)
RK5 = B(.35, .14, .080); RF = (.24, .040, .032); h = ny('Løyesgade 5'); q = Q((305.6, -556.6), (297.85, -557.25)); L, D, e = 7.78, 8.8, 3.6; F = mur(h, q, 0, L, 0, D, 0, e, RK5); f, r, b, l = F; l.rect(0, D, 0, e, (.52, .36, .10), .012); tagflade(h, q, F, -.1, L, D, e, 4.4, MG, ((.52, .36, .10), RK5)); f.rect(0, L, 0, .42, (.17, .165, .16), .03)
[f.box(0, 3.5, z, z + .1, RK5, o, 0) for z, o in ((3.2, .05), (3.32, .1), (3.44, .15))]; [fag(f, x, 1.15, 2.85, 1.0, 2, 2, RF, BL_) for x in (1.35, 3.1, 4.95, 6.7)]; g5 = mur(h, q, 3.5, L, 0, D / 2 - .6, e, 6.0, RK5); f.rect(3.5, L, e, 6.0, RK5, .01); m = (3.5 + L) / 2; f.poly([(3.5, 6.0), (L, 6.0), (m, 7.85)], RK5, .01)
for u in (3.3, L + .2): S = [(*q(u, -.12), 5.86), (*q(u, 4.4), 5.86), (*q(m, 4.4), 7.98), (*q(m, -.12), 7.98)]; h.slope(S[::-1] if u > m else S, MG)
[f.poly(p, (.40, .42, .43), .13) for p in ([(3.3, 5.78), (m, 7.88), (m, 8.02), (3.3, 5.92)], [(m, 7.88), (L + .2, 5.78), (L + .2, 5.92), (m, 8.02)])]; [f.box(x, x + .5, 5.7, 5.95, RK5, .1, 0) for x in (3.45, L - .45)]; bue(f, m, 6.55, 7.0, .45, (.13, .06, .045), None, .03); fag(f, m, 4.35, 5.85, 1.5, 3, 2, RF, BL_)
kvist(h, f, 1.75, 3.95, 1.9, 1.75, 2.6, (.20, .030, .028), (.18, .028, .026), -.35, 3, (.055, .055, .057)); f.window(1.75, 4.2, 5.5, 1.55, 3, 2, RF, .07, -.28); f.poly([(.7, 5.7), (2.8, 5.7), (1.75, 6.1)], (.20, .030, .028), -.3); [roer(f, x, 3.4, ZINK) for x in (.08, L - .08)]; skorst(h, f, 7.2, 5.0, 7.0, 8.4, RM, .6)
l.window(2.6, 3.9, 5.0, .95, 1, 1, W, .07, .03); f.label(.5, 2.95, .16, .22, .03, '5', '#ffffff', '#22305c'); vin(b, (1.8, 5.2), 1.1, 2.5, 1.1, 2, 2, W); slut(h)
BL7 = (.090, .105, .130); h, q, L, F = raekke('Løyesgade 7', (297.85, -557.25), (291.1, -557.8), 8.6, 3.95, 4.3, ((0, 6.77, BL7, MG),), (BL7, (.17, .17, .17))); f, r, b, l = F; f.rect(0, L, 0, .3, (.045, .045, .048), .02); [fag(f, x, 1.15, 2.95, .98, 2, 2, W, (.20, .225, .26)) for x in (1.55, 3.5, 5.4)]; [f.rect(i * .22, i * .22 + .1, 3.5, 3.62, (.065, .072, .085), .11) for i in range(1, 30)]
pkv(h, f, 1.75, 4.45, 1.75, 1.5, 2.8, (.20, .205, .205), (.10, .105, .11), -.7); skorst(h, f, 3.4, 4.7, 7.6, 9.0, RM, .6); roer(f, .1, 3.7, ZINK); f.box(L - .75, L - .05, 0, 1.0, (.085, .095, .075), .55, .05); f.label(3.5, 3.3, .16, .2, .03, '7', '#ffffff'); slut(h)
CR9, RD9 = (.66, .61, .44), (.38, .125, .085)
h, q, L, F = raekke('Løyesgade 9-11', (288.0, -558.0), (274.3, -559.4), 8.6, 3.25, 4.2, ((0, 5.5, RD9, (.115, .085, .070)), (5.5, 13.77, (.62, .555, .36), (.205, .075, .055))), (CR9, (.60, .56, .44))); f, r, b, l = F
[fag(f, x, .95, 2.65, .95, 2, 2, W, (.42, .42, .40)) for x in (1.2, 2.9, 4.45)]; [fag(f, x, .85, 2.65, 1.12, 2, 2, W, (.055, .060, .085)) for x in (6.75, 9.2, 11.75)]; f.rect(5.5, L, 0, .3, (.060, .064, .085), .02); f.rect(0, 5.5, 2.85, 3.05, B(.34, .11, .07), .115); f.box(5.5, L, 2.95, 3.1, (.10, .07, .06), .12, 0)
pkv(h, f, 3.6, 3.8, 1.6, 1.4, 2.7, (.33, .36, .36), (.13, .20, .16), -.75); f.rect(3.05, 4.15, 4.0, 5.1, GLASS, -.68); pkv(h, f, 6.9, 3.8, 1.95, 1.45, 2.8, (.38, .39, .41), BLYG, -.75); f.window(6.9, 3.95, 5.15, 1.55, 3, 2, W, .07, -.67); kam(h, f, (5.5,), 3.25, 4.2, 8.6, (.26, .23, .19), .28); [skorst(h, f, x, 4.9, 6.9, 8.2, (.17, .11, .085), .6) for x in (2.2, 9.7)]
ind(l, 8.6 - 4.6, .2, 2.1, .85, W, True); [l.window(8.6 - x, z, z + 1.0, w, 1, 1, W, .07, .03) for x, z, w in ((3.7, 3.7, .75), (5.6, 3.6, .6))]; l.box(8.6 - 1.4, 8.6 - .75, 1.0, 1.35, (.62, .62, .60), .2, 0); f.label(13.3, 2.45, .3, .24, .03, '11', '#3a352a'); r.box(1.2, 1.5, 1.3, 1.7, BL_, .15, 0); [r.window(x, 3.7, 4.7, .7, 1, 1, W, .07, .03) for x in (2.6, 4.4)]; slut(h)
h = ny('Løyesgade 11-13, lågen'); stakit(h, [(274.0, -568.4), (271.6, -568.2)], 1.8, (.06, .055, .05), .16, .15, 1.3); slut(h)
PI13 = (.46, .225, .205); h, q, L, F = raekke('Løyesgade 13', (271.9, -559.5), (265.3, -560.05), 8.4, 3.15, 4.0, ((0, 6.62, PI13, (.225, .075, .055)),), (B(.42, .33, .20), B(.40, .32, .2))); f, r, b, l = F; f.rect(0, L, 0, .25, BL_, .02); [fag(f, x, 1.0, 2.6, .95, 2, 2, W, PI13) for x in (1.8, 3.6)]; ind(f, 5.45, .2, 2.5, .82, W, True, None, CON); f.box(4.55, 5.0, 1.3, 1.65, BL_, .18, 0)
pkv(h, f, 2.2, 3.7, 1.6, 1.5, 2.8, (.33, .35, .37), (.20, .21, .22), -.75); f.rect(1.6, 2.8, 3.85, 5.1, GLASS, -.67); lys(h, f, 4.3, 3.15, 4.0, 4.2, .5, .6, .7); roer(f, .4, 3.0, (.40, .33, .34)); h.block([f.p(4.4, 0, .75)[:2], f.p(5.0, 0, .75)[:2], f.p(5.0, 0, .2)[:2], f.p(4.4, 0, .2)[:2]][::-1], 0, .65, (.07, .13, .035), (.09, .16, .045)); slut(h)
VK = (.40, .385, .355); h = ny('Løyesgade 13, værkstedet'); q = Q((265.3, -560.05), (256.7, -560.8)); L, D = 8.63, 11.0; F = mur(h, q, 0, L, 0, D, 0, 3.5, VK); f, r, b, l = F; fladt(h, F, 3.6, (.46, .50, .54), (.13, .135, .14)); r.rect(0, D, 0, 3.5, (.60, .60, .58), .02); linjer(r, 0, D, 0, 3.5, .001 + D, VK); [r.rect(0, D, z, z + .02, (.42, .42, .41), .03) for z in [.2 * i for i in range(1, 18)]]
[f.box(0, L, z, z + .09, B(.36, .16, .11), o, 0) for z, o in ((2.95, .05), (3.1, .09), (3.25, .13))]; import random; RR = random.Random(5)
for _ in range(120): x, z, w = RR.uniform(.05, L - .5), RR.choice([.07 * i for i in range(2, 42)]), RR.uniform(.12, .4); (x + w < L) and f.rect(x, x + w, z, z + .06, (.30, .115, .075), .012)
for x in (1.0, 3.0, 6.7): bue(f, x, .98, 2.72, 1.35, (.31, .115, .075), .5, .02); bue(f, x, 1.05, 2.6, 1.05, W, .45, .035); f.rect(x - .43, x + .43, 1.15, 2.1, (.50, .50, .47), .05); f.box(x - .68, x + .68, .9, 1.02, (.10, .11, .13), .13, 0)
slut(h)
h = ny('Løyesgade 13, hegnet og garagen'); stakit(h, [(256.6, -561.0), (255.0, -561.1), (255.4, -566.6)], 1.75, (.185, .150, .105), .16, .15, 1.8); q = Q((256.7, -566.6), (251.0, -567.05)); F = mur(h, q, 0, 5.7, 0, 6.2, 0, 2.3, B(.27, .11, .075)); garage(F[0], 3.0, 2.5, 2.0, (.55, .55, .56)); valm(h, q, 0, 5.7, 0, 6.2, 2.35, .9, (.115, .115, .11), .3); F[0].box(4.9, 5.4, 1.2, 1.6, (.42, .43, .44), .12, 0); slut(h)
PI15, YE17 = (.56, .235, .185), (.60, .40, .145)
h = ny('Løyesgade 15, porten'); q = Q((250.4, -561.2), (245.2, -561.6)); L = 5.22; F = mur(h, q, 0, L, 0, 7.6, 0, 3.05, PI15); f, r, b, l = F; l.rect(0, 7.6, 0, 3.05, (.36, .37, .38), .012); h.lid([g.a for g in F], 2.95, (.13, .135, .14), True); f.box(0, L, 3.0, 3.12, (.30, .11, .08), .06, -.2); f.rect(0, L, 0, .18, BL_, .02)
f.rect(.75, 2.95, .1, 2.25, (.38, .38, .40), .03); linjer(f, .75, 2.95, .1, 2.25, .14, (.27, .27, .29), .04); f.rect(3.85, 4.75, .1, 2.25, (.37, .37, .39), .03); [f.rect(3.85, 4.75, .1 + .12 * i, .12 + .12 * i, (.26, .26, .28), .04) for i in range(18)]; slut(h)
h, q, L, F = raekke('Løyesgade 15-17', (245.2, -561.35), (233.4, -562.2), 8.4, 3.65, 3.9, ((0, 4.6, PI15, (.050, .050, .052)), (4.6, 11.83, YE17, (.075, .068, .062))), (PI15, YE17)); f, r, b, l = F; f.rect(0, L, 0, .5, (.022, .021, .021), .025)
bue(f, .85, .3, 2.95, 1.15, tuple(v * .75 for v in PI15), .3, .02); ind(f, .85, .4, 2.5, .85, (.42, .43, .45), True, None, CON); [fag(f, x, 1.25, 2.95, .85, 2, 2, (.34, .35, .38), PI15) for x in (2.45, 3.85)]; [fag(f, x, 1.25, 3.0, 1.15, 2, 2, W, YE17) for x in (5.95, 8.2)]; bue(f, 10.5, .5, 3.1, 1.2, tuple(v * .78 for v in YE17), .35, .02); ind(f, 10.5, .5, 2.8, 1.0, W, True, None, (.03, .03, .032))
[f.rect(i * .33, i * .33 + .16, 3.18, 3.42, YE17 if i * .33 > 4.6 else PI15, .09) for i in range(1, 36)]; [f.rect(x - .32, x + .32, .22, .38, (.50, .50, .48), .035) for x in (5.95, 8.2)]; [pkv(h, f, x, 4.1, 1.75, 1.6, 2.7, (.21, .22, .235), (.15, .16, .17), -.6) for x in (2.6, 7.6)]; kam(h, f, (4.6,), 3.65, 3.9, 8.4, (.36, .35, .33), .3); [skorst(h, f, x, 4.6, 6.9, 8.4, RM, .55) for x in (3.6, 10.6)]
f.box(3.0, 3.45, 1.1, 1.45, (.42, .43, .44), .2, .0) if 0 else None; f.box(1.5, 1.95, 1.15, 1.55, (.42, .43, .44), .18, 0); roer(f, L - .25, 3.4, (.42, .42, .42)); f.label(1.65, 2.2, .3, .2, .03, '15', '#3a3330'); f.box(4.15, 4.8, 0, .9, (.10, .12, .10), .5, .08); r.window(3.0, 4.4, 5.4, .6, 1, 1, W, .07, .03); slut(h)
h = ny('Løyesgade 17, garagen'); q = Q((232.4, -562.35), (226.2, -562.8)); L = 6.2; F = mur(h, q, 0, L, 0, 5.4, 0, 2.3, YE17); f, r, b, l = F; f.rect(0, L, 0, .22, (.022, .021, .021), .025); f.rect(1.65, 3.55, .08, 2.25, (.37, .38, .41), .03); linjer(f, 1.65, 3.55, .08, 2.25, .24, (.26, .27, .29), .04); h.lid([q(-.25, -.3), q(L + .1, -.3), q(L + .1, 5.6), q(-.25, 5.6)], 2.72, (.14, .145, .15), True); h.block([q(-.25, -.3), q(L + .1, -.3), q(L + .1, 5.6), q(-.25, 5.6)], 2.3, 2.7, (.34, .35, .39))
g = h.face((233.4, -562.2), (232.4, -562.3)); g.rect(0, g.L, .05, 2.15, (.37, .38, .41)); linjer(g, 0, g.L, .05, 2.15, .17, (.26, .27, .29)); f.box(.2, .65, 1.35, 1.75, (.42, .43, .44), .16, 0); f.label(.42, 2.0, .3, .2, .03, '17', '#ffffff', '#3a3a3c'); slut(h)

# ---- the lane to no. 21 with its long shed, and the plank fence of the corner house
h = ny('Lollandsgade 1, plankeværket'); LI = (.30, .31, .36); g = bar(h, (221.0, -563.0), (210.0, -563.75), .12, 2.25, LI, solid=False); g = h.face((221.0, -563.0), (210.0, -563.75)); linjer(g, 0, g.L, .05, 2.2, .19, (.20, .21, .25), .075); g.rect(.8, 4.8, 2.05, 2.1, (.20, .21, .25), .08); g.box(9.9, 10.4, 1.2, 1.6, (.24, .26, .30), .25, .06); g.rect(8.5, 9.6, 2.05, 2.1, (.20, .21, .25), .08); g.rect(8.45, 8.5, .05, 2.1, (.20, .21, .25), .08); g.rect(9.6, 9.65, .05, 2.1, (.20, .21, .25), .08)
h.parts = [LineString([(221.0, -563.0), (210.0, -563.75)]).buffer(.1)]; GS = B(.50, .37, .20); h.block([(221.0, -563.5), (222.1, -563.45), (222.1, -562.75), (221.0, -562.8)][::1], 0, 3.05, GS, CON); h.block([(220.9, -563.6), (222.2, -563.55), (222.2, -562.65), (220.9, -562.7)], 3.05, 3.25, (.30, .27, .23), (.33, .30, .26))
q = Q((222.0, -565.9), (217.4, -568.6)); q = Q((222.6, -567.0), (213.4, -569.6)); F = mur(h, q, 0, 9.0, 0, 5.0, 0, 2.7, (.36, .345, .32)); fladt(h, F, 2.75, DG, (.14, .145, .15)); slut(h)
h = ny('Løyesgade 21, trådporten'); GT = (.40, .42, .43); g = h.face((226.0, -563.0), (222.3, -563.2)); w = h.face((222.3, -563.2), (226.0, -563.0))
for e in (g, w): [e.rect(0, e.L, z, z + .04, GT, .01) for z in (.15, 1.1, 2.05)]; [e.rect(i * .16, i * .16 + .012, .15, 2.05, GT, .01) for i in range(1, 24)]; [e.box(x - .04, x + .04, 0, 2.2, GT, .04, -.04) for x in (.04, e.L / 2, e.L - .04)]
h.parts = [LineString([(222.3, -563.2), (226.0, -563.0)]).buffer(.05)]; slut(h)
h = ny('Løyesgade 21'); q = Q((235.5, -594.1), (237.0, -630.8)); SB = (.23, .235, .24); F = mur(h, q, 0, 36.7, 0, 6.6, 0, 3.0, SB); fladt(h, F, 3.1, DG, (.085, .09, .10)); [linjer(e, 0, e.L, 0, 3.0, .5, (.16, .165, .17)) for e in F]; [F[2].rect(x, x + 3.0, .05, 2.6, (.30, .31, .32), .03) for x in (3, 9, 15, 21, 27)]; slut(h)
h = ny('Løyesgade 9, værkstedet'); q = Q((287.5, -569.0), (280.4, -569.3)); F = mur(h, q, 0, 7.1, 0, 14.0, 0, 2.7, (.30, .30, .29)); fladt(h, F, 2.75, DG); slut(h)

# ================= Lollandsgade: small houses in rows of two or three under mansard roofs, with white arches over doors and windows
def ring(R, d):                                                                  # outline moved outwards (d > 0) or inwards, corner by corner; R counter-clockwise seen from above
    n = len(R); U = []
    for i in range(n):
        a, b = R[i], R[(i + 1) % n]; l = math.dist(a, b); nx, ny_ = (b[1] - a[1]) / l, (a[0] - b[0]) / l; U.append(((a[0] + nx * d, a[1] + ny_ * d), ((b[0] - a[0]) / l, (b[1] - a[1]) / l)))
    O = []
    for i in range(n):
        (p, u), (q_, v) = U[i - 1], U[i]; den = u[0] * v[1] - u[1] * v[0]; t = ((q_[0] - p[0]) * v[1] - (q_[1] - p[1]) * v[0]) / den; O.append((p[0] + u[0] * t, p[1] + u[1] * t))
    return O
def gang(h, R, e, dele, KL=(.60, .60, .58), roof2=None):                         # walls, cornice and a mansard roof hipped at both ends; edge 0 of R is the street front, dele = (x0, x1, wall, roof)
    if Polygon(R).exterior.is_ccw is False: raise ValueError('ring must be counter-clockwise')
    h.parts.append(Polygon(R)); n = len(R); F = [h.face(R[i], R[(i + 1) % n]) for i in range(n)]; c0, c1 = dele[0][2], dele[-1][2]
    [g.rect(0, g.L, 0, e, c1 if i == 1 else c0) for i, g in enumerate(F)]; f = F[0]; L = f.L; m0, mz, r = 1.15, 2.35, 1.15
    [f.rect(x0, x1, 0, e, k, .012) for x0, x1, k, t in dele]; [g.box(-.06, g.L + .06, e - .32, e - .16, KL, .08, 0) or g.box(-.12, g.L + .12, e - .16, e, KL, .18, 0) or g.box(-.2, g.L + .2, e, e + .09, ZINK, .3, .16) for g in F]
    O, I = ring(R, .28), ring(R, -m0); t0 = dele[0][3]; t1 = dele[-1][3]
    for i in range(1, n): h.slope([(*O[i], e), (*O[(i + 1) % n], e), (*I[(i + 1) % n], e + mz), (*I[i], e + mz)], t1 if i == 1 else t0)
    P = lambda s, o, z: (*f.p(s, 0, o)[:2], z)
    ld = lambda p: ((p[0] - R[0][0]) * (R[1][0] - R[0][0]) + (p[1] - R[0][1]) * (R[1][1] - R[0][1])) / L; a0, a1, b0, b1 = ld(O[0]), ld(O[1]), ld(I[0]), ld(I[1])
    for j, (x0, x1, k, t) in enumerate(dele): first, last = j == 0, j == len(dele) - 1; h.slope([P(a0 if first else x0, .28, e), P(a1 if last else x1, .28, e), P(b1 if last else x1, -m0, e + mz), P(b0 if first else x0, -m0, e + mz)], t)
    dm = max(((R[1][0] - R[0][0]) * (p[1] - R[0][1]) - (R[1][1] - R[0][1]) * (p[0] - R[0][0])) / L for p in R) / 2; run = dm - m0
    K = [P(b0 + run, -dm, e + mz + r), P(b1 - run, -dm, e + mz + r)]
    for i in range(n):
        p, q_ = I[i], I[(i + 1) % n]; s0, s1 = ld(p), ld(q_); z = e + mz
        top = (K[1], K[0]) if i == 0 else (K[0], K[1]) if s0 - s1 > L * .4 else (K[1], K[1]) if (s0 + s1) / 2 > L / 2 else (K[0], K[0]); h.slope([(*p, z), (*q_, z), top[0], top[1]], roof2 or t0)
    return F
HB_ = (.64, .64, .625)
def bueom(f, x, z1, w, c=HB_, tk=.2, o=.05):                                     # painted band round an arched opening, with a small keystone and feet
    n = 12; r0, r1 = w / 2, w / 2 + tk; zc = z1 - r0; P = [(math.pi * i / n) for i in range(n + 1)]
    [f.poly([(x + r0 * math.cos(b), zc + r0 * math.sin(b)), (x + r0 * math.cos(a), zc + r0 * math.sin(a)), (x + r1 * math.cos(a), zc + r1 * math.sin(a)), (x + r1 * math.cos(b), zc + r1 * math.sin(b))], c, o) for a, b in zip(P, P[1:])]
    [f.box(x + s * (r0 + tk / 2) - tk * .62, x + s * (r0 + tk / 2) + tk * .62, zc - .3, zc + .04, c, o + .04, 0) for s in (-1, 1)]; f.box(x - .09, x + .09, z1 - .02, z1 + tk + .14, c, o + .05, 0)
def bvin(f, x, z1=2.95, w=1.35, c=HB_, z0=.95, fr=W, nx=3, blind=None):          # window under an arch
    bueom(f, x, z1, w, c); r = w / 2; bue(f, x, z0, z1, w, blind or fr, None, .02)
    if blind: f.window(x, z0, z1 - r, w - .06, nx, 2, fr, .07, .04)
    else: f.window(x, z0, z1 - r - .02, w, nx, 2, fr, .07, .035); bue(f, x, z1 - r + .02, z1 - .08, w - .16, GLASS, None, .035); f.rect(x - .02, x + .02, z1 - r, z1 - .06, fr, .05)
    f.box(x - w / 2 - .15, x + w / 2 + .15, z0 - .13, z0, fr if fr is W else CON, .13, 0)
def bdoer(f, x, z1=2.95, w=.85, c=HB_, d=W, blind=None):                         # door under an arch
    bueom(f, x, z1, w, c); r = w / 2; bue(f, x, .15, z1, w, blind or (.42, .42, .41), None, .02)
    if d: doer(f, x, .15, z1 - r - .05, w - .04, d, .035, True); f.box(x - .55, x + .55, 0, .14, CON, .32, 0)
    f.box(x + w / 2 + .28, x + w / 2 + .62, 1.2, 1.6, (.50, .51, .51), .15, 0)
def kv(h, f, x, w=1.5, k=(.36, .38, .40), e=3.45, n=2, side=None): kvist(h, f, x, e + .3, w, 1.7, 1.7, k, BLYG, -.12, n, side or (.24, .26, .28)); f.window(x, e + .45, e + 1.85, w - .3, n, 2, W, .07, -.05)
def rod(f, x, z=3.2): roer(f, x, z, (.20, .215, .23))
MB = B(.335, .130, .080); T1, T2, T3 = (.105, .11, .115), (.050, .050, .052), (.155, .140, .125); E = 3.45
h = ny('Lollandsgade 1-3'); MB1, OR3 = (.088, .100, .118), (.56, .235, .115); R = [(200.7, -566.0), (201.7, -578.9), (211.0, -578.2), (209.9, -563.6), (202.4, -564.1)]; F = gang(h, R, E, ((0, 6.15, MB1, T1), (6.15, 12.94, OR3, T2))); f = F[0]; N = F[3]; F[2].rect(0, 7.0, 0, E, OR3, .01)
fag(f, 1.25, 1.0, 2.35, 1.75, 3, 2, W, W); fag(f, 4.25, 1.0, 2.35, 1.6, 3, 2, W, W); bvin(f, 8.2, 2.95, 1.6); bvin(f, 10.9, 2.75, .85, HB_, 1.35, W, 1, OR3); kv(h, f, 1.4, 1.6, n=3); kv(h, f, 4.3, 1.4, n=3); kv(h, f, 8.4, 1.45, (.20, .075, .045), side=(.13, .05, .035)); [rod(f, x) for x in (.1, 9.7)]; [f.box(x, x + .85, 0, .95, (.11, .085, .065), .4, .05) for x in ()]
C1 = F[4]; [C1.box(x, x + .95, 0, .95, (.095, .075, .06), .35, .05) for x in (.25, 1.3)]; bue(N, 4.6, .15, 2.55, .95, (.30, .31, .32), .12, .03); ind(N, 4.6, .2, 2.4, .85, W, True, None, (.10, .10, .105)); N.box(5.4, 5.6, 2.1, 2.4, BL_, .2, 0); lys(h, N, 2.2, E, 2.35, 1.4, .4, .75, 1.3); skorst(h, f, 6.3, 5.2, 6.2, 7.9, RM, .6); f.label(.75, 3.0, 1.0, .18, .03, 'Lollandsgade', '#ffffff', '#2c3138')
for i in range(70): z = RR.uniform(.1, 2.9); x, w = 9.7 + RR.uniform(-.3, .3) * (1.1 - z / 4), RR.uniform(.10, .22); f.box(x - w / 2, x + w / 2, z, z + w * 1.1, RR.choice([(.07, .12, .025), (.10, .15, .035), (.14, .17, .045)]), RR.uniform(.08, .2), 0)
slut(h)
h = ny('Lollandsgade 5-7'); YE5, GR7_ = (.58, .40, .135), (.30, .305, .31); R = [(201.8, -580.8), (202.8, -593.1), (212.1, -592.4), (211.1, -580.1)]; F = gang(h, R, E, ((0, 5.6, YE5, T3), (5.6, 12.34, GR7_, T3))); f = F[0]; bdoer(f, 1.15, 3.0, .85, d=(.50, .51, .51)); bvin(f, 3.75, 3.0, 1.5, nx=4); fag(f, 7.5, 1.2, 2.5, 1.45, 3, 1, W, GR7_); f.window(10.0, 1.65, 2.35, .5, 1, 1, W, .07, .04); kv(h, f, 3.75, 1.5, (.44, .45, .45), n=3); kv(h, f, 7.7, 1.4, (.44, .45, .45)); lys(h, f, 9.8, E, 2.35, 1.4, .35, .8, 1.4); rod(f, 2.35); skorst(h, f, 9.5, 5.2, 6.4, 7.8, RM, .6)
[f.box(x - .3, x + .3, 0, 1.05, (.030, .031, .033), .7, .1) for x in (1.95, 2.6)]; slut(h)
h = ny('Lollandsgade 3-5, lågen'); stakit(h, [(201.85, -579.0), (201.95, -580.7)], 1.9, (.33, .35, .39), .14, .13, 1.7); slut(h)
h = ny('Lollandsgade 9-13'); BL9, HV13 = (.055, .115, .320), (.60, .60, .565); R = [(203.0, -595.1), (204.2, -612.9), (213.4, -612.3), (212.2, -594.5)]; F = gang(h, R, E, ((0, 5.95, BL9, T3), (5.95, 11.9, MB, T3), (11.9, 17.84, HV13, T3))); f = F[0]
bdoer(f, 1.45, 3.0, .85, d=(.30, .36, .46)); bvin(f, 4.2, 3.0, 1.35); bvin(f, 8.0, 3.0, 1.35, z0=.9); bdoer(f, 10.5, 3.0, .85, d=(.10, .06, .045)); bvin(f, 13.7, 3.0, 1.35); bdoer(f, 16.3, 3.0, .85, d=(.16, .17, .18)); [kv(h, f, x, 1.45, (.42, .43, .43)) for x in (4.3, 8.2, 14.0)]; lys(h, f, 1.7, E, 2.35, 1.4, .4, .7, 1.2); lys(h, f, 10.6, E, 2.35, 1.4, .4, .7, 1.2); [rod(f, x) for x in (2.75, 9.4, 11.9)]; [skorst(h, f, x, 5.2, 6.4, 7.9, RM, .6) for x in (6.0, 11.9)]
[f.box(.1 + .02 * i, .5, .3 * i, .3 * i + .2, W, .5, .2) for i in range(1, 7)]; slut(h)
h = ny('Lollandsgade 15-19'); R = [(204.2, -615.0), (205.5, -632.6), (215.1, -631.9), (213.8, -614.3)]; MG19 = B(.27, .15, .115); F = gang(h, R, E, ((0, 5.9, MB, T3), (5.9, 11.8, MB, T2), (11.8, 17.65, MG19, T3))); f = F[0]; bdoer(f, 1.45, 3.0, .85, d=(.20, .035, .03)); bvin(f, 4.2); bvin(f, 7.5); bdoer(f, 10.3, 3.0, .85, d=(.16, .17, .18)); bvin(f, 13.6); bdoer(f, 16.2, 3.0, .85, d=(.05, .10, .07))
[kv(h, f, x, 1.45, k) for x, k in ((3.9, (.44, .45, .45)), (7.8, (.20, .075, .05)), (13.6, (.30, .32, .33)))]; [rod(f, x) for x in (2.8, 8.9, 14.9)]; [skorst(h, f, x, 5.2, 6.4, 7.9, RM, .6) for x in (5.9, 11.8)]; slut(h)

h = ny('Lollandsgade 2-4'); YE2, HV4 = (.60, .375, .135), (.53, .54, .56); R = [(190.6, -577.3), (189.8, -566.4), (188.1, -565.1), (180.4, -565.6), (181.3, -578.0)]; F = gang(h, R, E, ((0, 4.95, HV4, T3), (4.95, 10.93, YE2, T1)), (.50, .50, .49)); f, ch, N, w_, s_ = F; N.rect(0, N.L, 0, E - .3, YE2, .01); ch.rect(0, ch.L, 0, E - .3, YE2, .01)
X = lambda s: 10.93 - s; fag(f, X(3.2), .95, 2.7, 1.6, 3, 2, W, (.25, .26, .28)); f.rect(0, 4.95, 0, 1.25, (.30, .30, .305), .02); GB4 = (.27, .29, .33); bvin(f, X(8.1), 2.95, 1.35, GB4, .95, W, 3, (.40, .40, .39)); bueom(f, X(10.2), 2.9, .7, GB4); bue(f, X(10.2), .1, 2.9, .7, (.40, .40, .39), None, .025)
kv(h, f, X(3.35), 1.55, (.24, .26, .28), n=3); kv(h, f, X(8.2), 1.4, (.24, .26, .28)); [rod(f, X(x)) for x in (.12, 7.0)]; f.box(X(9.55) - .2, X(9.55) + .2, 1.3, 1.75, BL_, .16, 0)
m = ch.L / 2; bue(ch, m, .25, 2.6, 1.15, tuple(v * .8 for v in YE2), .12, .02); doer(ch, m, .3, 2.45, 1.05, W, .035, True); trin(ch, m, 1.7, 2, (.27, .29, .33), .28); ch.box(.05, .4, 1.4, 1.75, W, .1, 0) if 0 else None; [g.rect(0, g.L, 0, .16, (.27, .29, .33), .025) for g in (ch, N)]; f.rect(4.95, 10.93, 0, .16, (.27, .29, .33), .025)
N.window(5.0 - 1.0, 1.3, 2.25, .45, 1, 1, W, .07, .03) if 0 else None; fag(N, 1.9 + .6, 1.2, 2.3, .4, 1, 1, W, (.25, .26, .28)); fag(N, 4.7, 1.2, 2.4, .95, 2, 1, W, (.25, .26, .28)); N.box(5.9, 6.1, 1.6, 1.8, (.55, .55, .54), .06, 0); [lys(h, N, x, E, 2.35, 1.4, .45, .6, 1.1) for x in (2.3, 4.9)]; ch.label(m, 2.85, .3, .25, .04, '2', '#22262c', '#c9cdd0'); N.box(2.2, 2.6, 0, .85, (.03, .035, .03), .35, .06); skorst(h, f, 5.0, 5.0, 6.2, 7.8, (.40, .31, .18), .6); slut(h)
h = ny('Lollandsgade 2, porten'); stakit(h, [(180.2, -565.9), (174.6, -566.25)], 1.95, (.36, .42, .49), .17, .16, 1.9); slut(h)
h = ny('Lollandsgade 4-6, lågen'); stakit(h, [(190.75, -579.2), (190.7, -577.4)], 1.85, (.11, .085, .065), .14, .13, 1.8); slut(h)
h = ny('Lollandsgade 6-8'); GR8 = (.44, .445, .45); R = [(191.8, -591.7), (190.9, -579.3), (181.4, -579.9), (182.3, -592.4)]; F = gang(h, R, E, ((0, 5.8, GR8, T3), (5.8, 12.43, MB, T3))); f = F[0]; X = lambda s: 12.43 - s; F[1].rect(0, 9.5, 0, E - .3, B(.34, .20, .13), .015); bdoer(f, X(1.4), 3.0, .85, d=(.20, .15, .11)); bvin(f, X(4.2), 3.0, 1.35); bvin(f, X(8.5), 3.0, 1.35); bdoer(f, X(11.1), 2.95, .8, d=(.05, .05, .052)); kv(h, f, X(4.2), 1.4, (.40, .42, .44)); kv(h, f, X(8.7), 1.4, (.40, .42, .44)); lys(h, f, X(10.8), E, 2.35, 1.4, .4, .7, 1.2)
[rod(f, X(x)) for x in (2.9, 6.6, 9.8)]; skorst(h, f, X(6.4), 5.2, 6.4, 7.9, RM, .6)
for s, c, z in ((2.6, (.03, .045, .16), .45), (3.1, (.03, .045, .16), .38), (3.5, (.05, .04, .035), .5), (5.4, (.05, .04, .035), .4)): f.box(X(s) - .2, X(s) + .2, 0, z, c, .75, .32); f.box(X(s) - .24, X(s) + .24, z, z + .35, (.06, .11, .03), .8, .28)
[f.box(X(s) - .3, X(s) + .3, 0, 1.05, (.030, .031, .033), .75, .1) for s in (9.4, 10.05)]; slut(h)
h = ny('Lollandsgade 10-14'); BL10, OR12, HV14 = (.20, .27, .46), B(.42, .185, .105), (.60, .585, .52); R = [(193.4, -612.5), (191.9, -593.7), (182.6, -594.4), (184.0, -613.3)]; F = gang(h, R, E, ((0, 6.4, HV14, T3), (6.4, 16.6, OR12, T3), (16.6, 18.86, BL10, T3))); f = F[0]; X = lambda s: 18.86 - s
bdoer(f, X(1.25), 3.0, .85, d=(.10, .13, .22)); bvin(f, X(4.0), 3.0, 1.35); bvin(f, X(7.9), 3.0, 1.35); bdoer(f, X(10.9), 3.0, .85, d=(.13, .07, .05)); bvin(f, X(14.2), 3.0, 1.35); bdoer(f, X(17.0), 3.0, .85, d=(.16, .17, .18)); [kv(h, f, X(x), 1.4, (.40, .42, .44)) for x in (4.0, 8.2, 14.2)]; lys(h, f, X(6.2), E, 2.35, 1.4, .4, .7, 1.2); [rod(f, X(x)) for x in (2.6, 9.4, 12.4)]; [skorst(h, f, X(x), 5.2, 6.4, 7.9, RM, .6) for x in (6.3, 12.5)]; slut(h)
h = ny('Lollandsgade 16-20'); CR16, BL20 = (.60, .55, .42), (.40, .45, .52); R = [(194.6, -631.9), (193.4, -614.5), (184.1, -615.1), (185.3, -631.5)]; F = gang(h, R, E, ((0, 8.6, BL20, T2), (8.6, 17.44, CR16, T3))); f = F[0]; X = lambda s: 17.44 - s
bdoer(f, X(1.45), 3.0, .85, d=(.16, .17, .18)); bvin(f, X(4.2)); bvin(f, X(7.4)); bdoer(f, X(10.2), 3.0, .85, d=(.20, .035, .03)); bvin(f, X(13.4)); bdoer(f, X(15.9), 3.0, .85, d=(.10, .13, .22)); [kv(h, f, X(x), 1.4, (.40, .42, .44)) for x in (4.0, 7.6, 13.4)]; [rod(f, X(x)) for x in (2.8, 8.8, 14.6)]; [skorst(h, f, X(x), 5.2, 6.4, 7.9, RM, .6) for x in (5.8, 11.6)]; slut(h)
h = ny('Lollandsgade, muren for enden'); bar(h, (194.8, -632.2), (205.4, -632.7), .35, .55, B(.30, .15, .10), (.33, .30, .27)); haek(h, (194.4, -633.9), (206.5, -634.4), 1.8, 2.4, 31, (.055, .085, .025)); slut(h)

# ---- low wings and sheds in the yards (outlines from the map, looks guessed)
for i, (a, c, D, e, k) in enumerate((((222.0, -582.8), (213.7, -583.3), 6.4, 2.6, (.40, .39, .37)), ((223.7, -595.6), (212.4, -596.3), 4.1, 2.6, (.42, .41, .40)), ((221.9, -603.0), (213.0, -603.6), 2.9, 2.5, (.36, .35, .33)), ((226.3, -621.6), (216.4, -622.4), 6.6, 2.6, (.38, .37, .36)),
                                     ((180.6, -580.2), (173.8, -583.6), 5.4, 2.5, (.36, .30, .25)), ((182.4, -599.4), (173.0, -598.6), 5.2, 2.5, (.38, .37, .36)), ((184.2, -616.0), (177.0, -616.8), 6.8, 2.5, (.37, .36, .35)), ((295.5, -566.4), (292.6, -566.7), 12.5, 2.6, (.42, .40, .37)), ((304.9, -565.6), (301.6, -565.9), 5.0, 2.7, (.42, .40, .37)), ((318.9, -565.2), (316.0, -565.5), 6.6, 2.6, (.44, .43, .41)), ((271.3, -568.3), (267.6, -568.6), 14.0, 2.6, (.34, .33, .31)))):
    h = ny('Løyesgade og Lollandsgade, baghus %d' % (i + 1)); q = Q(a, c); L = math.dist(a, c); F = mur(h, q, 0, L, 0, D, 0, e, k); fladt(h, F, e + .1, DG, (.13, .135, .14)); fag(F[0], L / 2, 1.0, 2.0, 1.0); fag(F[2], L / 2, 1.0, 2.0, 1.0); slut(h)

OSM = (615804044, 615804063, 615804142, 615804154, 615804173, 615804200, 615804316, 615804362, 615804382, 615804428, 615804644, 615804685, 615805303, 615805336, 615805538, 615805626, 615806368, 615806915, 615807015, 615807144, 615807149, 615807268, 615807447, 615807677, 615807779, 615807961, 615807978, 615808425, 615808519, 615808548, 615808763)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
FLI, SF, GRUS = (122, 119, 114), (112, 106, 98), (138, 126, 106); ASFG = (84, 84, 86)
PAVED = [(Polygon([(326.0, -545.6), (331.0, -543.2), (340.0, -545.6), (333.6, -549.8), (330.6, -556.0), (321.0, -555.6)]), (84, 84, 86)), (LineString([(190, -560), (221.1, -557.9), (266.8, -554.7), (328.0, -550.4)]).buffer(6.4, cap_style=2), FLI), (LineString([(194.9, -562), (195.9, -580), (199.9, -632)]).buffer(6.6, cap_style=2), FLI), (Polygon([(214.6, -551.0), (213.6, -531.6), (201.8, -531.8), (201.0, -508.0), (222.8, -506.4), (224.4, -528.0), (225.6, -541.8), (224.9, -551.0)]), ASFG),
         (Polygon([(222.3, -563.0), (226.2, -562.9), (237.0, -580.0), (243.0, -588.0), (246.0, -574.0), (262.0, -574.0), (264.0, -600.0), (260.0, -617.0), (244.0, -617.0), (243.0, -594.0), (234.8, -593.5), (230.0, -580.0)]), GRUS), (Polygon([(274.2, -559.0), (271.9, -559.2), (271.2, -568.2), (274.0, -568.4)]), SF), (Polygon([(255.0, -560.8), (250.5, -561.0), (251.0, -567.0), (255.4, -566.7)]), SF), (Polygon([(291.0, -557.6), (288.0, -557.8), (288.6, -569.0), (291.8, -569.0)]), SF),
         (Polygon([(309.4, -556.2), (305.7, -556.4), (306.4, -569.0), (310.4, -569.0)]), SF), (Polygon([(236.9, -552.2), (240.6, -552.0), (240.4, -549.2), (236.6, -549.4)]), SF), (Polygon([(249.9, -551.2), (253.6, -551.0), (253.4, -548.2), (249.6, -548.4)]), SF), (Polygon([(262.9, -550.6), (269.9, -550.0), (269.4, -530.0), (265.2, -530.2)]), SF), (Polygon([(297.0, -548.0), (299.6, -547.8), (299.0, -538.0), (296.4, -538.2)]), SF), (Polygon([(312.7, -546.8), (314.7, -546.6), (314.2, -537.6), (312.1, -537.8)]), SF)]
LAWNS = [Polygon([(265.0, -508.0), (281.0, -506.8), (282.0, -526.0), (265.4, -526.8)])]
ASFALT, YARDS, LANES = [], [], []
NYTRAE = [(209.0, -521.5, 1.25), (199.5, -551.0, .45), (229.0, -639.0, .9), (201.0, -638.5, 1.0), (195.5, -640.0, .85), (268.0, -610.0, .9)]
KLASSE = {}
