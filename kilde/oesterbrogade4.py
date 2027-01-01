# Oesterbrogade from no. 65 to Enighedsvej: nos. 58-82 on the south side (past Tesdorpfsvej), nos. 67-89 on the north side (past Jes Jessensgade and Solvej).
# Reference only, no imagery included: Street View by Google, October 2025, the aerial picture on Google Maps and building outlines from OpenStreetMap.
# Seen: all fronts, the gables towards gaps, Jes Jessensgade, Solvej, Tesdorpfsvej and Enighedsvej. Guessed: all backs and rear wings, and the back half of the dart club.
import math
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
from shapely.affinity import translate
import gadehuse as G
from gadehuse import B, GLASS, bar
from strandgade import W, BL_, DG, doer, roer, skorst, lys, buet, braedder
from stald import stakit
from vendersgade import sokkel, kam
import oesterbrogade3 as O3

HOUSES = []
ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = G._hjaelp(HOUSES)
# s = metres along the road from (944, -750.1), d = metres to the left (north) of the centre line
LN = LineString([(944.0, -750.1), (961.3, -755.2), (987.4, -763.8), (1040.3, -778.9), (1119.0, -801.1), (1134.2, -805.3)])
def P(s, d):
    a, b = LN.interpolate(max(0, s - 1.5)), LN.interpolate(s + 1.5); p = LN.interpolate(s); L = math.dist((a.x, a.y), (b.x, b.y)); return (p.x - (b.y - a.y) / L * d, p.y + (b.x - a.x) / L * d)
FELT, RT, DT, SK, BT = (.085, .088, .090), (.36, .125, .050), (.27, .090, .045), (.050, .052, .058), (.150, .085, .055); ZK = (.36, .39, .42); SK_ = (.30, .12, .07); SI = (.20, .19, .18)
R1, R2, R3 = B(.36, .130, .075), B(.38, .145, .080), B(.33, .120, .072); DB = B(.25, .09, .055)
def fag(f, X, z0, z1, w, nx=2, nz=2, fr=W, s=SI): vin(f, X, z0, z1, w, nx, nz, fr, .08, s)
def hus(n, A, B_, D, e, c): h = ny(n); q = Q(A, B_); L = math.dist(A, B_); return h, q, L, mur(h, q, 0, L, 0, D, 0, e, c)
def bagside(b, z0=1.0, z1=2.3): vin(b, [1.6 + i * 2.8 for i in range(int((b.L - 1.2) / 2.8))], z0, z1, 1.0)
def bagv(h, q, x0, x1, d0, d1, e, r, c, roof): F = mur(h, q, x0, x1, d0, d1, 0, e, c); sadel(h, q, x0, x1, d0, d1, e, r, roof, 'd', c, .1); [vin(g, [1.6 + i * 3 for i in range(int((g.L - 1) / 3))], 1.0, 2.2, 1.0) for g in F[1:]]
def frontgavl(h, q, x0, x1, d0, D, e, r, c, roof, trim=None): F = mur(h, q, x0, x1, d0, D, 0, e, c); h.parts.pop(); sadel(h, q, x0, x1, d0, D, e, r, roof, 'd', c, .22, trim); return F
def stk(f, x0, x1, z, c, n=.3): f.box(x0, x1, z - .28, z, c, .09, 0); [f.box(x0 + .06 + i * n, x0 + .06 + n * .55 + i * n, z - .46, z - .28, c, .07, 0) for i in range(int((x1 - x0 - .1) / n))]
def gkv(h, f, x, z, w, hh, pk, back, c, roof, ww, z0, z1, nx=2, nz=2, o=-.45, fr=W, side=None, ov=.14):      # dormer with a pointed roof: box w x hh, peak pk above it, window ww wide from z0 to z1
    f.poly([(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + hh), (x, z + hh + pk), (x - w / 2, z + hh)], c, o); f.window(x, z0, z1, ww, nx, nz, fr, .07, o + .03); k = pk / (w / 2)
    for s in (-1, 1):
        u = x + s * w / 2; R = [f.p(u, z, o), f.p(u, z + hh, o), f.p(u, z + hh, o - back), f.p(u, z, o - back)]; h.quad(R, side or c); h.quad(R[::-1], side or c); v = x + s * (w / 2 + ov); a = z + hh - k * ov
        S = [f.p(v, a + .05, o + .18), f.p(x, z + hh + pk + .05, o + .18), f.p(x, z + hh + pk + .05, o - back - 1), f.p(v, a + .05, o - back)]; h.slope(S if s > 0 else S[::-1], roof); T = [(v, a - .08), (x, z + hh + pk - .08), (x, z + hh + pk + .06), (v, a + .06)]; f.poly(T if s < 0 else T[::-1], c, o + .19)
def mans(h, q, x0, x1, D, e, z1, ins, top, tile, roof, c, hip=0, ov=.25):       # steep tiled lower slope front and back, flatter roof on top, brick gables (hip: how far the ridge stops short of the gables)
    for d0, s in ((-ov, 1), (D + ov, -1)):
        A = [(*q(x0 - .08, d0), e - .08), (*q(x1 + .08, d0), e - .08), (*q(x1 + .08, d0 + s * (ins + ov)), z1), (*q(x0 - .08, d0 + s * (ins + ov)), z1)]
        C = [(*q(x0 - .2, d0 + s * (ins + ov - .12)), z1 - .02), (*q(x1 + .2, d0 + s * (ins + ov - .12)), z1 - .02), (*q(x1 + .2 - hip, D / 2), top), (*q(x0 - .2 + hip, D / 2), top)]
        for S, t in ((A, tile), (C, roof)): h.slope(S if s > 0 else [S[1], S[0], S[3], S[2]], t)
    if hip:
        for x, i, a, b_ in ((x0 - .2, 1, ins - .1, D - ins + .1), (x1 + .2, -1, D - ins + .1, ins - .1)): m = q(x + i * hip, D / 2); h.slope([(*q(x, b_), z1 - .02), (*q(x, a), z1 - .02), (*m, top), (*m, top)], roof)
    pr = [(0, e), (D, e), (D - ins, z1)] + ([] if hip else [(D / 2, top - .05)]) + [(ins, z1)]
    for x, m in ((x0, 0), (x1, 1)): g = h.face(q(x1, 0), q(x1, D)) if m else h.face(q(x0, D), q(x0, 0)); g.poly(pr, c)
def kasse(n, A, B_, D, c, tile, roof, e1=4.45, e2=6.75, top=9.9, ins=.45, kon=DB, tand=True):      # two-storey front, steep tiled sides, pyramid roof
    h = ny(n); q = Q(A, B_); L = math.dist(A, B_); F = mur(h, q, 0, L, 0, D, 0, e1, c)
    for g in (F[0], F[2]): g.poly([(0, e1), (g.L, e1), (g.L - ins, e2), (ins, e2)], c); stk(g, ins, L - ins, e2, kon, .26) if tand else g.box(ins, L - ins, e2 - .2, e2, kon, .12, 0); [g.box(a, b, e1 - .32, e1 + .05, kon, .16, 0) for a, b in ((-.05, .5), (L - .5, L + .05))]
    for x, s in ((0, 1), (L, -1)): S = [(*q(x - s * .28, D + .05), e1 - .1), (*q(x - s * .28, -.05), e1 - .1), (*q(x + s * ins, -.05), e2), (*q(x + s * ins, D + .05), e2)]; h.slope(S if s > 0 else [S[1], S[0], S[3], S[2]], tile)
    valm(h, q, ins, L - ins, 0, D, e2, top - e2, roof, .32); return h, q, L, F
def karnap(h, f, pts, z1, c, roof, wins, tz=.45, nx=2, sk=None, fr=W, cw=1.0, z=0):      # canted bay: pts = (x, out) in the front's own metres; wins = (z0, z1) per storey
    BY = [f.p(a, 0, o)[:2] for a, o in pts]; h.parts.append(Polygon(BY)); m = f.p((pts[0][0] + pts[-1][0]) / 2, 0, .02)[:2]
    for i in range(len(BY) - 1):
        g = h.face(BY[i], BY[i + 1]); g.rect(0, g.L, z, z1, c); mid = 0 < i < len(BY) - 2; ww = cw if mid else min(.8, g.L * .62)
        for a, b in wins: g.window(g.L / 2, a, b, ww, nx if mid else 1, 2, fr, .08); g.box(g.L / 2 - ww / 2 - .06, g.L / 2 + ww / 2 + .06, a - .13, a, SI, .1, 0)
        g.box(-.05, g.L + .05, z1 - .2, z1, DB if sk is None else sk, .1, 0); T = [(*g.p(-.08, 0, .16)[:2], z1), (*g.p(g.L + .08, 0, .16)[:2], z1), (*m, z1 + tz), (*m, z1 + tz)]; h.slope(T, roof)
def ror(h, p, r, z0, z1, c, m=8): R = [(p[0] + r * math.cos(-2 * math.pi * j / m), p[1] + r * math.sin(-2 * math.pi * j / m)) for j in range(m)]; h.block(R, z0, z1, c, c); return R
def rosen(f, x, z, r=.26): f.poly([(x + r * math.cos(math.pi * i / 6), z + r * math.sin(math.pi * i / 6)) for i in range(12)], (.05, .05, .052), .05); [f.poly([(x + r * .6 * math.cos(a) + r * .24 * math.cos(math.pi * i / 3), z + r * .6 * math.sin(a) + r * .24 * math.sin(math.pi * i / 3)) for i in range(6)], (.45, .46, .47), .06) for a in [math.pi * j / 3 for j in range(6)]]

# ================= north side
# ---- no. 67: grey house with a blue-grey boarded dormer
GR = (.47, .475, .46); BG = (.36, .42, .50); h, q, L, F = hus('Østerbrogade 67', (959.2, -742.4), (968.3, -744.9), 8.8, 3.05, GR); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.8, 3.05, 4.4, (.215, .075, .042), 's', GR, .3)
fag(f, (2.25, 6.3, 8.0), .85, 2.45, .95); gkv(h, f, 4.85, 3.7, 2.2, 1.75, 1.15, 3.6, BG, DT, 1.15, 4.0, 5.4, 3, 2, -.7); f.box(-.1, L + .1, 2.86, 3.02, (.40, .42, .43), .3, .18); bagside(b); sokkel(F, .35, (.30, .30, .29))
for x in (2.7, 5.4): r.window(x, 3.6, 4.9, .8, 2, 2, W); l.window(x, 3.6, 4.9, .8, 2, 2, W)
roer(f, .12, 2.9); roer(f, L - .12, 2.9); h2 = mur(h, q, .2, 4.4, 8.8, 15, 0, 2.6, GR); fladt(h, h2, 2.6, W, DG); slut(h)
h = ny('Østerbrogade 67, garagen'); q = Q((971.5, -734.1), (965.2, -732.3)); q = Q((965.2, -732.3), (971.5, -734.1)); F = mur(h, q, 0, 6.5, 0, 6.1, 0, 2.6, (.40, .40, .39)); fladt(h, F, 2.6, W, DG); F[0].rect(.8, 5.6, 0, 2.2, W, .04); slut(h)
# ---- no. 69: red brick, gable to the left, white frames
h, q, L, F = hus('Østerbrogade 69', (971.2, -745.5), (979.75, -747.95), 9.1, 3.35, R2); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.1, 3.35, 4.05, RT, 's', R2, .05); kam(h, f, (L - .12,), 3.35, 4.05, 9.1, SK_, .24)
t = frontgavl(h, q, .1, 4.7, -.3, 5, 5.65, 2.1, R2, RT)[0]
def wh(g, x, z0, z1, w, nx=2, nz=2): g.rect(x - w / 2 - .17, x + w / 2 + .17, z0 - .12, z1 + .16, W, .03); g.window(x, z0, z1, w, nx, nz, (.66, .66, .65), .08, .045); g.box(x - w / 2 - .22, x + w / 2 + .22, z0 - .2, z0 - .08, W, .1, 0)
[wh(t, x, z, z + 1.45, .8) for x in (1.35, 3.2) for z in (.95, 3.85)]; t.box(.75, 3.85, 2.98, 3.3, W, .06, 0); G._ring(t, 2.3, 6.55, .3, W, .03); stk(t, 0, .9, 5.7, DB, .2); stk(t, 3.7, 4.6, 5.7, DB, .2)
wh(f, 6.7, .95, 2.45, 1.6, 3); stk(f, 4.75, L, 3.3, W); [lys(h, f, x, 3.35, 4.05, 4.55, .5, .7, .8) for x in (6.2, 7.2)]; skorst(h, f, 5.6, 5, 7.0, 8.2, SK_, .6); sokkel(F, .35, (.05, .055, .065)); roer(f, 4.85, 3.2); bagside(b); l.window(4.5, 3.9, 5.1, .7, 2, 2, W); bagv(h, q, 4.6, 8.2, 9.1, 16.5, 2.8, 1.4, R3, FELT); slut(h)
# ---- no. 71: cream house on the corner of Jes Jessensgade, with a long wing
CR = (.52, .455, .36); h, q, L, F = hus('Østerbrogade 71', (980.9, -748.4), (987.4, -750.3), 8.9, 3.1, CR); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.9, 3.1, 4.0, RT, 's', CR, .12); SO = (.03, .034, .045)
f.window(1.75, .95, 2.35, .85, 2, 3, W); f.rect(3.15, 5.35, .85, 2.45, (.045, .045, .05), .03); [f.window(x, .92, 2.38, .42, 1, 3, W, .06, .05) for x in (3.45, 4.0, 4.55, 5.1)]; f.box(3.05, 5.45, .75, .87, SO, .08, 0); f.box(1.25, 2.25, .78, .9, SO, .08, 0)
f.box(-.1, L + .15, 2.92, 3.08, (.12, .12, .125), .3, .16); r.window(3.3, 4.1, 5.1, .6, 1, 1, W); r.window(5.6, 1.35, 2.35, .85, 2, 2, W); roer(f, .1, 3); F2 = mur(h, q, L - 4.1, L, 8.9, 19.1, 0, 2.95, CR); fladt(h, F2, 2.95, (.50, .46, .39), DG); [(F2[1].window(x, a, c, w, 2, n, W, .08, .05), F2[1].box(x - w / 2 - .12, x + w / 2 + .12, a - .12, a, SO, .1, 0)) for x, a, c, w, n in ((5.3, 1.75, 2.35, .85, 1), (7.1, .95, 2.4, 1.15, 3))]; sokkel(F + F2, .5, SO); bagside(b); skorst(h, f, 2.6, 4.45, 6.6, 7.7, (.33, .30, .26), .6); slut(h)
# ---- no. 73: ochre house on the other corner
OK = (.46, .250, .060); GB = (.40, .385, .355); h, q, L, F = hus('Østerbrogade 73', (996.9, -753.2), (1004.2, -755.3), 10.2, 2.8, OK); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.2, 2.8, 4.05, RT, 's', OK, .2, GB)
def gbue(g, x, z0, z1, w, nx=2, nz=2): buet(g, x, z0, z1, w, nx, nz, W, .1, 8, .05); g.box(x - w / 2 - .12, x + w / 2 + .12, z0 - .15, z0 - .01, GB, .11, 0); [g.box(x - w / 2 - .15 + i * (w + .3) / 9, x - w / 2 - .15 + (i + .6) * (w + .3) / 9, z1 + .16 - .012 * (i - 4) ** 2, z1 + .26 - .012 * (i - 4) ** 2, GB, .06, 0) for i in range(9)]
gbue(f, 2.4, .85, 2.2, 1.35, 3); gbue(f, 5.0, .85, 2.2, .9); gbue(f, 6.55, .85, 2.2, .9); stk(f, 0, L, 2.78, (.42, .22, .04), .26); f.rect(3.6, 4.4, .25, .7, GB, .02); f.rect(5.6, 6.0, 1.7, 2.1, GB, .02)
[gkv(h, f, x, 3.35, 1.65, 1.35, .75, 3.4, (.38, .38, .365), RT, .95, 3.6, 4.6, 2, 2, -.55) for x in (2.75, 5.6)]
gbue(l, 5.0, 1.0, 2.45, 1.9, 3); gbue(l, 4.7, 3.75, 5.0, .95); gbue(l, 6.3, 3.75, 4.9, .85); [l.poly([(x + .1 * math.cos(math.pi * i / 4), 5.75 + .1 * math.sin(math.pi * i / 4)) for i in range(8)], SO, .03) for x in (4.6, 5.7)]
for i in range(26): u = (i + .5) / 26; z = 2.8 + 4.05 * (1 - abs(1 - 2 * u)); l.box(10.2 * u - .1, 10.2 * u + .08, z - .5, z - .2, GB, .1, 0)
[l.poly(Z, GB, .015) for Z in ([(3.3, 2.75), (4.6, 2.7), (5.4, 3.0), (4.4, 3.15), (3.5, 3.05)], [(5.9, .3), (7.3, .35), (7.0, .7), (6.2, .75)], [(5.5, 4.1), (5.75, 4.1), (5.75, 4.8), (5.5, 4.7)])]
F2 = mur(h, q, 0, L, 10.2, 13.9, 0, 2.6, OK); fladt(h, F2, 2.6, GB, DG); bagside(F2[2]); r.window(5, 3.8, 5, .8, 2, 2, W); sokkel(F + F2, .2, (.33, .32, .30)); roer(f, L - .1, 2.7); f.box(6.95, 7.3, 1.2, 1.6, BL_, .14, 0); slut(h)
# ---- nos. 75-77: red brick double house, blue-black slate on the left half, tiles and a gable on the right
BS = (.085, .105, .135); h, q, L, F = hus('Østerbrogade 75-77', (1006.8, -756.2), (1021.2, -760.3), 8.3, 3.2, R1); f, r, b, l = F; m = 7.6; sadel(h, q, 0, m, 0, 8.3, 3.2, 3.9, BS, 's', R1, .05); sadel(h, q, m, L, 0, 8.3, 3.2, 3.9, RT, 's', R1, .05); kam(h, f, (.12, m), 3.2, 3.9, 8.3, SK_, .24)
[wh(f, x, .9, 2.5, w, n) for x, w, n in ((2.4, 1.75, 3), (5.1, .95, 2), (6.65, .95, 2))]; [wh(f, x, .9, 2.4, w, n) for x, w, n in ((10.15, 1.75, 3), (12.8, 1.15, 2))]; stk(f, .1, L - .05, 3.2, W, .32); gkv(h, f, 5.9, 3.6, 1.7, 1.15, .45, 3.0, (.055, .058, .065), BS, 1.05, 3.75, 4.7, 3, 2, -.5)
t = frontgavl(h, q, 8.75, 11.55, -.06, 4.2, 5.3, 1.55, R1, RT)[0]; wh(t, 1.4, 3.75, 5.0, 1.3, 3, 2); t.rect(0, 2.8, 2.5, 3.3, R1, .012); wh(t, 1.4, .9, 2.4, 1.75, 3); [t.box(i * .32, i * .32 + .18, 2.74, 2.92, W, .07, 0) for i in range(9)]; t.box(0, 2.8, 2.92, 3.2, W, .09, 0)
f.poly([(7.35, 2.9), (7.5, .1), (7.95, .1), (8.1, 1.4), (8.25, 3.3), (7.9, 3.7), (7.55, 3.5)], (.055, .085, .028), .12); bagside(b); doer(r, 4.2, .15, 2.3, .95, W, .05, True); [r.window(x, 3.7, 4.9, .7, 2, 2, W) for x in (3.2, 5.2)]; [l.window(x, 3.7, 4.8, .6, 2, 2, W) for x in (3.2, 5.0)]; skorst(h, f, 7.6, 5.2, 6.0, 7.7, SK_, .7); sokkel(F, .3, (.12, .12, .125))
bagv(h, q, 1.0, 5.2, 8.3, 15.5, 2.8, 1.4, R3, FELT); bagv(h, q, 9.2, 12.8, 8.3, 17.5, 2.8, 1.4, R3, FELT); slut(h)
# ---- no. 79 "Solvang" on the corner of Solvej
RS = B(.27, .115, .075); h, q, L, F = hus('Østerbrogade 79, Solvang', (1026.0, -761.8), (1037.2, -765.0), 9.6, 3.35, RS); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.6, 3.35, 4.3, RT, 's', RS, .25); stk(f, 0, L, 3.33, DB, .34); GO = (.56, .34, .085)
x0, x1 = 4.55, 9.0; BY = [(x0, 0), (x0, .25), (x0 + .55, .8), (x1 - .55, .8), (x1, .25), (x1, 0)]; PT = [f.p(a, 0, o)[:2] for a, o in BY]; h.parts.append(Polygon(PT))
for i in range(5):
    g = h.face(PT[i], PT[i + 1]); g.rect(0, g.L, 0, 5.6, RS)
    if i in (1, 3): [g.window(g.L / 2, a, c, .42, 1, 1, W, .06) for a, c in ((.95, 2.35), (3.95, 5.0))]; [g.box(g.L / 2 - .3, g.L / 2 + .3, a, a + .1, SI, .08, 0) for a in (.83, 3.83)]
    if i == 2:
        for z0, z1, zt in ((.95, 2.45, 3.25), (3.75, 5.1, 5.95)): u = g.L / 2; bb = [(u + .92 * math.cos(math.pi * j / 10), z1 - .02 + (zt - z1) * math.sin(math.pi * j / 10)) for j in range(11)]; cc = [(u + (.92 + .24) * math.cos(math.pi * j / 10), z1 - .02 + (zt - z1 + .24) * math.sin(math.pi * j / 10)) for j in range(11)]; (z1 > 5 and None) or g.poly(cc, DB, .02); z1 < 5 and g.poly(bb, GO, .035); g.window(u, z0, z1, 1.75, 3, 2, W, .08); g.box(u - .98, u + .98, z0 - .14, z0, SI, .1, 0)
        g.label(g.L / 2, 3.47, 1.45, .26, .04, 'SOLVANG', '#8f8f86')
t = frontgavl(h, q, x0, x1, -.8, 5.2, 5.6, 2.2, RS, RT); [g.rect(0, g.L, 0, 5.3, RS, -.02) for g in ()]; t = t[0]; u = t.L / 2; t.poly([(u + 1.16 * math.cos(math.pi * j / 10), 5.08 + 1.1 * math.sin(math.pi * j / 10)) for j in range(11)], DB, .03); t.poly([(u + .92 * math.cos(math.pi * j / 10), 5.08 + .86 * math.sin(math.pi * j / 10)) for j in range(11)], GO, .045)
[t.box(a, c, 5.35, 5.6, DB, .12, 0) for a, c in ((-.05, .95), (t.L - .95, t.L + .05))]; [t.box(a, c, 5.15, 5.35, DB, .07, 0) for a, c in ((-.02, .7), (t.L - .7, t.L + .02))]
for i in range(16): v = (i + .5) / 16; z = 5.6 + 2.2 * (1 - abs(1 - 2 * v)); t.box(t.L * v - .08, t.L * v + .06, z - .34, z - .12, DB, .12, 0)
def sbue(g, x, z0, z1, w, nx=3): buet(g, x, z0, z1, w, nx, 2, W, .1, 8, .05); g.box(x - w / 2 - .06, x + w / 2 + .06, z0 - .13, z0, SI, .1, 0); g.box(x - w / 2 - .15, x + w / 2 + .15, z1 + .02, z1 + .26, DB, .02, 0)
sbue(f, 2.45, .95, 2.4, 1.6); sbue(f, 10.1, .95, 2.4, 1.3); gkv(h, f, 2.75, 3.65, 1.75, 1.55, .7, 3.2, W, RT, 1.35, 3.85, 5.1, 3, 2, -.5); doer(r, 5.2, .45, 2.75, 1.0, W, .05); r.box(4.6, 5.8, 2.75, 2.95, DB, .03, 0); G.trappe(h, r, 5.2, 1.9, .45, 2, (.36, .35, .33), .32)
[sbue(r, x, 4.1, 5.55, 1.0, 2) for x in (3.95, 6.1)]; G._ring(r, 4.8, 6.7, .24, (.10, .11, .12), .03); [r.box(9.6 * (i + .5) / 26 - .1, 9.6 * (i + .5) / 26 + .08, z - .5, z - .22, DB, .14, 0) for i in range(26) for z in (3.35 + 4.3 * (1 - abs(1 - 2 * (i + .5) / 26)),)]; [r.box(a, a + .3, 1.35, 1.75, (.42, .44, .45), .12, 0) for a in (4.1, 8.7)]
bagside(b); [l.window(x, 3.9, 5.2, .8, 2, 2, W) for x in (3.8, 5.8)]; sokkel(F, .35, (.36, .355, .34)); roer(f, 4.45, 3.2); roer(f, 9.15, 3.2); skorst(h, f, 5.0, 6.4, 6.6, 8.3, SK_, .6)
F2 = mur(h, q, 1.4, L, 12.6, 22.4, 0, 3.0, RS); g = F2[1]; sadel(h, q, 1.4, L, 12.6, 18.4, 3.0, 2.4, FELT, 's', RS, .12); h.lid([q(1.4, 18.4), q(L, 18.4), q(L, 22.4), q(1.4, 22.4)], 3.04, DG, True); [g.rect(x - .4, x + .4, .1, 2.0, W, .04) for x in (1.05, 4.75)]; g.window(2.9, 1.2, 2.0, .6, 2, 3, W); g.window(2.9, 3.9, 4.9, .75, 2, 2, W); g.rect(7.0, 9.2, .05, 2.3, W, .04); g.box(6.9, 9.3, 2.3, 2.5, (.45, .44, .41), .05, 0); g.box(5.8, g.L, 2.85, 3.08, DB, .06, 0); bagside(F2[2])
FM = mur(h, q, L - .35, L, 9.6, 12.6, 0, 3.0, RS); h.lid([a.a for a in FM], 3.02, DB, True); g = FM[1]; buet(g, 1.55, .05, 2.45, 2.3, 1, 1, W, .35, 8, .04); g.poly([(.42, .1), (2.68, .1), (2.68, 2.05), (2.2, 2.27), (1.55, 2.36), (.9, 2.27), (.42, 2.05)], W, .1); g.rect(1.53, 1.56, .1, 2.3, (.35, .35, .35), .11); slut(h)
# ---- no. 81A: the low flat building of Guldborgsund Dartklub
BRD, LG, FAS = B(.150, .105, .075), (.43, .44, .44), (.52, .515, .49); A5, B5 = (1051.3, -770.5), (1071.8, -776.5); h = ny('Østerbrogade 81, Guldborgsund Dartklub'); q = Q(A5, B5); L = math.dist(A5, B5); F = mur(h, q, .9, L - .9, .9, 13.1, 0, 2.5, BRD); f, r, b, l = F
FF = [h.face(a, c) for a, c in zip([q(0, 0), q(L, 0), q(L, 13.2), q(0, 13.2)], [q(L, 0), q(L, 13.2), q(0, 13.2), q(0, 0)])]
for g in FF: g.rect(0, g.L, 2.4, 3.05, FAS); [g.rect(i * 1.07, i * 1.07 + .025, 2.4, 3.05, (.33, .33, .32), .01) for i in range(1, int(g.L / 1.07) + 1)]; g.box(-.03, g.L + .03, 3.0, 3.09, (.40, .40, .39), .04, -.1)
h.lid([g.a for g in FF], 3.05, (.13, .135, .14), True); C0 = [g.a for g in FF]; h.quad([(*C0[i], 2.42) for i in (3, 2, 1, 0)], (.50, .50, .48)); fl = f.L
f.rect(2.45, 8.1, .95, 2.42, LG, .03); f.box(2.45, 8.1, .85, .97, (.30, .30, .29), .08, 0)
for i in range(3): [f.rect(2.6 + i * 1.88 + j * .88, 2.6 + i * 1.88 + j * .88 + .8, 1.08, 2.22, GLASS, .05) for j in range(2)]; f.box(2.45 + i * 1.88 - .05, 2.45 + i * 1.88 + .05, 0, 2.42, LG, .1, 0)
f.rect(8.55, 10.3, .05, 2.42, (.12, .10, .09), .02); f.box(8.9, 10.05, .05, 2.3, W, .06, 0); f.rect(9.05, 9.9, .85, 1.95, GLASS, .075); f.rect(9.05, 9.9, .2, .75, (.55, .55, .54), .075); f.box(8.5, 10.4, 2.1, 2.42, (.14, .12, .10), .5, 0); f.label(9.45, 2.26, 1.0, .2, .52, 'INDGANG', '#d8d8d2')
f.rect(10.7, 17.0, .05, 2.42, LG, .03)
for i in range(3): [(f.rect(10.8 + i * 2.1 + j * 1.0, 11.72 + i * 2.1 + j * 1.0, .98, 2.25, W, .045), f.rect(10.88 + i * 2.1 + j * 1.0, 11.64 + i * 2.1 + j * 1.0, 1.06, 2.17, (.30, .34, .37), .06)) for j in range(2)]; f.box(10.7 + i * 2.1 - .06, 10.7 + i * 2.1 + .06, 0, 2.42, (.52, .53, .53), .1, 0)
f.rect(17.4, fl - .15, .05, 2.42, (.34, .345, .35), .03); [f.box(x - .04, x + .04, 0, 2.42, LG, .08, 0) for x in (17.4, 18.5, 19.4)]; f.window(fl - .6, 1.0, 2.25, .55, 1, 1, W)
f0 = FF[0]; f0.rect(4.7, 7.4, 2.38, 3.08, (.020, .020, .022), .05); f0.label(6.5, 2.87, 1.7, .26, .06, 'GULDBORGSUND', '#d9c51e'); f0.label(6.5, 2.58, 1.15, .26, .06, 'DARTKLUB', '#d9c51e'); [f0.poly([(4.85, 2.55 + i * .11), (5.6, 2.6 + i * .11), (5.6, 2.63 + i * .11), (4.85, 2.58 + i * .11)], (.62, .52, .06), .06) for i in range(4)]
for x in (10.4, 6.0): l.window(x, 1.1, 2.0, .85, 1, 1, W)
bagside(b); [r.window(x, 1.1, 2.0, 1.0, 1, 1, W) for x in (4, 8)]; f.box(5.3, 7.4, .4, .48, (.16, .10, .06), .75, .35); [f.box(x, x + .08, 0, .4, (.2, .2, .2), .7, .4) for x in (5.5, 7.1)]; h.pois = []; slut(h, ('Guldborgsund Dartklub', 'service', 'sport', f.p(9.5, 0, 2.5)[:2]))
h = ny('Østerbrogade 81, havemuren'); g = bar(h, q(L + .1, 1.0), q(L + 3.2, 1.0), .3, 1.75, BRD, (.20, .16, .13)); slut(h)
# ---- no. 81B: tall white house with a red mansard and a canted bay
WH, SA = (.60, .605, .58), (.42, .375, .31); h, q, L, F = kasse('Østerbrogade 81B', (1078.75, -778.3), (1086.1, -780.35), 9.1, WH, RT, RT, 4.1, 6.75, 8.9, .5, WH, False); f, r, b, l = F
[f.window(5.9, a, c, 1.55, 3, 2, W, .09) for a, c in ((1.95, 3.45), (4.75, 6.2))]; [f.box(5.0, 6.8, a - .15, a, SA, .13, 0) for a in (1.95, 4.75)]; karnap(h, f, ((.45, 0), (1.15, .95), (2.7, .95), (3.6, 0)), 6.75, WH, RT, ((2.0, 3.45), (4.8, 6.2)), 1.15, 1, WH, W, .85)
[b.window(x, z, z + 1.4, 1.1, 2, 2, W) for x in (1.8, 5.4) for z in (1.95, 4.75)]; sokkel(F, 1.25, SA); buet(l, 7.4, 2.2, 3.4, .55, 1, 1, (.05, .05, .055), .25, 8, .05); [l.box(-.05, 9.15, 3.98, 4.12, SA, .3, 0) for l in (l, r)]; r.window(4.5, 2.0, 3.2, .8, 2, 2, W); skorst(h, f, 4.6, 5.6, 7.6, 9.3, SK_, .6); lys(h, l, 5.5, 4.1, 2.6, .5, .5, .5, .5); roer(f, L - .08, 4); slut(h)
BY0 = None
# ---- no. 83: low orange brick house with black tiles
h, q, L, F = hus('Østerbrogade 83', (1090.5, -781.6), (1098.1, -782.9), 8.8, 2.95, B(.42, .185, .095)); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.8, 2.95, 3.75, (.032, .034, .038), 's', R2, .12); stk(f, 0, L, 2.93, DB, .3)
[(buet(f, x, .75, 2.2, w, n, 2, W, .06, 8, .05), f.box(x - w / 2 - .12, x + w / 2 + .12, .6, .74, (.04, .042, .05), .12, 0), f.box(x - w / 2 - .1, x + w / 2 + .1, 2.24, 2.48, DB, .03, 0)) for x, w, n in ((1.45, .85, 2), (3.25, .85, 2), (5.5, 1.65, 3))]; gkv(h, f, 5.35, 3.3, 1.6, 1.25, .6, 3.0, W, (.40, .42, .43), 1.15, 3.5, 4.5, 3, 2, -.5); lys(h, f, 2.1, 2.95, 3.75, 4.4, .45, .6, .5)
skorst(h, f, 3.6, 4.9, 6.0, 7.5, SK_, .6); sokkel(F, .3, (.035, .037, .042)); roer(f, .1, 2.8); bagside(b); bagv(h, q, 1, 5, 8.8, 15, 2.6, 1.2, R3, FELT); slut(h)
# ---- no. 85: two storeys with a low roof
h, q, L, F = hus('Østerbrogade 85', (1099.9, -784.0), (1107.9, -785.2), 10.2, 5.1, R1); f, r, b, l = F; sadel(h, q, 0, L, 0, 10.2, 5.1, 1.5, DT, 's', R1, .12); f.box(-.05, L + .05, 4.98, 5.12, (.14, .14, .145), .22, .08)
[(buet(f, x, .75, 2.2, .85, 2, 2, W, .06, 8, .05), f.box(x - .52, x + .52, .6, .74, SK_, .1, 0), f.box(x - .52, x + .52, 2.24, 2.48, DB, .03, 0)) for x in (1.15, 2.85, 4.55, 6.3)]; fag(f, (2.0, 5.65), 3.35, 4.6, 1.2, 3); [b.window(x, z, z + 1.3, 1.1, 2, 2, W) for x in (1.8, 5.8) for z in (1, 3.4)]
[skorst(h, f, x, 5.4, 6.1, 7.2, SK_, .65) for x in (.7, 6.0)]; sokkel(F, .3, (.05, .055, .065)); roer(f, .1, 5); F2 = mur(h, q, 1.5, 4.8, 10.2, 11.6, 0, 2.6, R3); fladt(h, F2, 2.6, (.3, .3, .3), DG); slut(h)
h = ny('Østerbrogade 83-85, baghusene')
for A, B_, D, e, r_, c, t in (((1096.2, -773.0), (1102.8, -774.0), 7.0, 2.7, 1.0, (.50, .50, .48), FELT), ((1104.3, -773.5), (1109.6, -774.3), 7.5, 2.7, 1.8, (.48, .33, .18), RT)): q = Q(A, B_); L = math.dist(A, B_); FB = mur(h, q, 0, L, 0, D, 0, e, c); sadel(h, q, 0, L, 0, D, e, r_, t, 'd', c, .1); vin(FB[0], (L * .3, L * .7), 1, 2.1, .9)
slut(h)
# ---- no. 87: low brick house with a red corrugated roof
A7 = P(169.4, 12.15); B7 = P(177.4, 12.15); h, q, L, F = hus('Østerbrogade 87', A7, B7, 8.6, 2.65, B(.36, .150, .095)); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.6, 2.65, 3.35, (.30, .115, .075), 's', B(.40, .17, .10), .12); stk(f, 0, L, 2.63, (.10, .085, .075), .3)
[(buet(f, x, .85, 2.1, .85, 2, 2, W, .1, 8, .05), f.box(x - .52, x + .52, .7, .84, (.40, .38, .34), .1, 0), f.rect(x - .42, x + .42, .3, .6, (.38, .33, .28), .025)) for x in (1.15, 2.95, 4.75, 6.5)]; gkv(h, f, 4.05, 3.0, 1.35, 1.05, .55, 2.8, (.085, .055, .040), (.30, .115, .075), .8, 3.15, 4.05, 2, 2, -.5, (.33, .34, .34))
skorst(h, f, 3.2, 5.0, 5.3, 6.7, SK_, .6); sokkel(F, .2, (.42, .41, .39)); roer(f, .1, 2.6); bagside(b); F2 = mur(h, q, -1.6, 0, 3.4, 6.5, 0, 2.3, (.05, .06, .065)); fladt(h, F2, 2.3, (.05, .06, .065), DG); doer(F2[0], .8, .05, 2.1, .85, (.10, .035, .03), .04, True); slut(h)
# ---- no. 89 on the corner of Enighedsvej: brick house with a white flat-roofed extension
R9 = B(.37, .165, .100); h = ny('Østerbrogade 89'); a9 = (1119.4, -788.75); q = Q(a9, (1128.3, -791.3)); L = 9.2; F = mur(h, q, 0, L, 0, 8.7, 0, 2.95, R9); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.7, 2.95, 4.1, (.045, .047, .050), 's', R9, .14, (.05, .052, .055)); [fag(f, [x], .75, 2.1, .95) for x in (1.35, 3.1)]; f.box(0, 3.9, 2.55, 2.93, DB, .06, 0)
[lys(h, f, x, 2.95, 4.1, 4.35, .42, .75, .95) for x in (2.6, 5.7)]; r.window(3.6, 3.7, 5.2, .85, 2, 2, W); r.window(6.2, .95, 2.3, 1.7, 3, 2, W); r.box(5.3, 7.1, .8, .94, (.07, .07, .08), .1, 0); roer(f, .1, 2.9); kvist(h, b, 4.0, 3.3, 2.6, 1.7, 2.4, W, (.05, .052, .055), -.3, 3, (.05, .052, .055)); skorst(h, f, 5.0, 4.5, 6.7, 7.4, (.2, .2, .2), .4)
WX = (.62, .62, .61); E = [q(3.85, 0), q(3.85, -1.6), q(8.4, -1.6), q(9.65, -.55), q(9.55, 1.4), q(L - .1, 1.4)]; FE_ = [h.face(u, v) for u, v in zip(E, E[1:])]; [g.rect(0, g.L, 0, 2.85, WX) for g in FE_]; [g.box(-.03, g.L + .03, 2.75, 2.9, (.30, .30, .30), .05, -.1) for g in FE_]; h.lid(E, 2.86, DG, True); h.parts.append(Polygon(E))
g = FE_[1]; g.rect(1.2, 3.9, 1.0, 2.15, (.07, .06, .055), .03); [g.rect(1.28 + i * .87, 1.28 + i * .87 + .8, 1.08, 2.07, GLASS, .05) for i in range(3)]; g = FE_[2]; doer(g, g.L / 2, .05, 2.15, 1.05, W, .05, True)
F2 = mur(h, q, 3.9, L, 8.7, 15.2, 0, 3.25, B(.42, .130, .070)); fladt(h, F2, 3.25, W, DG); [F2[1].poly([(x + .16 * math.cos(math.pi * i / 6), 2.75 + .09 * math.sin(math.pi * i / 6)) for i in range(12)], (.55, .55, .53), .04) for x in (1.2, 2.9, 4.9)]; bagside(F2[2]); bagside(b, 1.0, 2.2); sokkel(F[1:2] + F2[1:2], .18, (.38, .37, .35)); slut(h)

# ================= south side (x runs from the east end of each front)
# ---- no. 58: grey plaster, white high plinth, big black boarded dormer
G5 = (.43, .435, .43); h, q, L, F = hus('Østerbrogade 58', (959.4, -761.35), (951.9, -759.2), 9.6, 3.75, G5); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.6, 3.75, 4.3, (.095, .092, .080), 's', G5, .12); sokkel(F, .75, (.60, .60, .585)); stk(f, 0, L, 3.73, (.36, .36, .355), .24); f.box(-.05, L + .05, 3.62, 3.76, (.45, .46, .46), .24, .1); BO = (.030, .032, .032)
fag(f, [1.8], 1.65, 3.2, 1.55, 3, 2, W, (.55, .55, .54)); fag(f, (4.45, 6.2), 1.65, 3.2, .95, 2, 2, W, (.55, .55, .54)); [(f.box(x - .4, x + .4, .2, .52, W, .03, 0), f.rect(x - .28, x + .28, .26, .46, BL_, .05)) for x in (1.8, 4.5, 6.2)]
gkv(h, f, 5.0, 4.1, 2.75, 2.15, 1.5, 4.2, BO, (.060, .060, .055), 2.2, 4.6, 6.1, 4, 2, -.55, W, None, .5); [f.box(a, a + .1, 4.1, 6.3, BO, -.38, -.55) for a in (3.6, 4.32, 5.6, 6.28)]
[l.window(x, 4.5, 5.8, w, 2, 2, W) for x, w in ((3.3, .75), (5.4, 1.0))]; doer(l, 2.2, .9, 3.0, .9, W, .05, True); G.trappe(h, l, 2.2, 1.5, .9, 4, (.42, .42, .41), .28); f.box(.15, .5, 1.2, 1.65, (.34, .37, .40), .15, 0); f.label(.35, 2.75, .32, .2, .03, '58', '#3a3a3a'); [roer(f, x, 3.6, (.52, .52, .51)) for x in (.45, L - .15)]; skorst(h, f, 3.0, 5.2, 7.0, 8.7, (.25, .245, .23), .6); bagside(b); bagv(h, q, 4.6, 7.4, 9.6, 15.2, 2.5, 1.0, G5, FELT); slut(h)
# ---- no. 60: low house of yellow brick with a corrugated roof, wall and gate
YB = B(.40, .285, .150); BR = (.085, .058, .042); a, c = P(28.65, -6.55), P(21.1, -6.55); h, q, L, F = hus('Østerbrogade 60', a, c, 8.2, 2.55, YB); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.2, 2.55, 3.95, (.080, .078, .068), 's', YB, .1); stk(f, 0, L, 2.5, B(.33, .23, .12), .26); f.box(-.05, L + .05, 2.36, 2.5, (.20, .22, .24), .2, .08)
for x in (.95, 2.75, 4.5, 6.25): f.rect(x - .5, x + .5, .55, 2.12, B(.28, .18, .09), .02); f.window(x, .65, 2.05, .85, 1, 1, BR, .1); f.rect(x - .4, x + .4, 1.55, 1.6, BR, .07); f.box(x - .52, x + .52, .5, .63, B(.25, .16, .09), .1, 0); [f.rect(x + k - .05, x + k + .05, .78, .95, (.40, .07, .05), .075) for k in (.12,)]
gkv(h, f, 2.0, 3.05, 1.65, 1.25, .25, 3.0, BR, (.055, .045, .036), 1.25, 3.3, 4.2, 1, 1, -.35, (.12, .08, .055)); [g.window(4.1, 3.3, 4.4, .85, 1, 1, BR, .1) for g in (l, r)]; roer(f, .08, 2.45); bagside(b); p = q(-.15, 2.2); ror(h, p, .025, 2, 9.2, (.35, .36, .37)); [h.quad([(p[0] - u * .96, p[1] + u * .27, z), (p[0] + u * .96, p[1] - u * .27, z), (p[0] + u * .96, p[1] - u * .27, z + .03), (p[0] - u * .96, p[1] + u * .27, z + .03)][::k], (.4, .41, .42)) for z, u in ((7.2, .8), (7.9, .55), (8.6, .75)) for k in (1, -1)]
bagv(h, q, 4.4, 7.5, 8.2, 20, 2.4, 1.2, YB, DT); bagv(h, q, -2.6, 4.4, 14.5, 20, 2.4, 1.2, YB, DT); slut(h)
h = ny('Østerbrogade 60, gårdmuren'); TT = (.34, .19, .11)
for s0, s1, z in ((30.6, 28.75, 1.75), (34.5, 32.95, 1.75)): bar(h, P(s0, -6.75), P(s1, -6.75), .28, z, YB, TT)
bar(h, P(32.95, -6.75), P(32.95, -8.6), .28, 1.75, YB, TT); g = h.face(P(33.0, -8.6), P(31.2, -9.4)); braedder(g, 0, g.L, .1, 1.7, BR, (.05, .035, .025), .14); q = Q(P(28.75, -6.75), P(30.6, -6.75)); g = h.face(P(30.55, -6.6), P(28.75, -6.6)); g.box(.1, .5, 1.15, 1.5, (.35, .39, .42), .15, 0); slut(h)
O = []
h = ny('Østerbrogade 60, plankeværket'); LG_ = [P(21.0, -6.7), P(19.4, -6.7), P(19.4, -9.5)]
for u, v in zip(LG_, LG_[1:]): [braedder(h.face(m, n), 0, math.dist(m, n), .05, 1.85, (.115, .085, .062), (.06, .045, .035), .15) for m, n in ((u, v), (v, u))]
h.parts = [LineString([(x, y) for x, y in LG_]).buffer(.05)]; slut(h)
h = ny('Østerbrogade 60, rækværket'); [h.block([(p[0] - .025, p[1] - .025), (p[0] - .025, p[1] + .025), (p[0] + .025, p[1] + .025), (p[0] + .025, p[1] - .025)], 0, .95, (.16, .075, .04), (.16, .075, .04)) for p in [P(21.2 + i * 1.95, -6.25) for i in range(5)]]; g = h.face(P(29.0, -6.25), P(21.2, -6.25)); [g.box(0, g.L, z, z + .04, (.16, .075, .04), .02, -.02) for z in (.5, .92)]; h.parts = [LineString([P(29.0, -6.75), P(21.2, -6.75)]).buffer(.05)]; slut(h)
# ---- no. 62: light grey house with a black tiled mansard and four iron rosettes
L6 = (.555, .57, .59); BK = (.040, .046, .040); a, c = P(47.4, -8.3), P(38.7, -8.4); h, q, L, F = hus('Østerbrogade 62', a, c, 9.6, 4.05, L6); f, r, b, l = F; mans(h, q, 0, L, 9.6, 4.05, 6.55, 1.0, 9.2, BK, BK, (.52, .52, .515)); stk(f, 0, L, 4.0, L6, .3); f.box(-.05, L + .05, 3.88, 4.02, (.30, .31, .32), .26, .1)
[rosen(f, x, 2.95) for x in (1.4, 3.0, 4.75, 6.95)]; [f.window(x, 1.15, 2.55, .8, 1, 1, W, .1) for x in (1.45, 3.05, 7.3)]; f.box(4.55, 5.75, .3, 2.65, W, .06, 0); [f.rect(4.65 + i * .52, 5.12 + i * .52, .45, 2.5, (.30, .40, .33), .075) for i in range(2)]; G.trappe(h, f, 5.15, 1.7, .3, 2, (.36, .355, .34), .32)
for i in range(6): a0, a1 = math.pi * i / 12, math.pi * (i + 1) / 12; T = [f.p(3.9, 2.55 + .55 * math.cos(a0) + .1, 1.15 * math.sin(a0)), f.p(6.4, 2.55 + .55 * math.cos(a0) + .1, 1.15 * math.sin(a0)), f.p(6.4, 2.55 + .55 * math.cos(a1) + .1, 1.15 * math.sin(a1)), f.p(3.9, 2.55 + .55 * math.cos(a1) + .1, 1.15 * math.sin(a1))]; h.quad(T, (.50, .46, .34)); h.quad(T[::-1], (.50, .46, .34))
[(kvist(h, f, x, 4.4, 1.6, 1.65, 1.6, W, (.10, .105, .10), -.05, 1, (.24, .26, .28))) for x in (2.55, 6.15)]; [g.window(x, 4.6, 5.8, .85, 1, 1, W) for g in (l, r) for x in (3.6, 6.0)]; skorst(h, f, 4.3, 4.8, 8.6, 10.0, SK_, .7); roer(f, L - .1, 3.9); bagside(b, 1.2, 2.5); f.label(8.35, 2.95, .3, .18, .03, '62', '#26262a'); bagv(h, q, 1.0, 5.0, 9.6, 14.5, 2.6, 1.1, L6, FELT); slut(h)
# ---- no. 64: red brick with a gable to the right
h, q, L, F = hus('Østerbrogade 64', P(58.2, -7.7), P(49.6, -8.1), 9.4, 3.6, R1); f, r, b, l = F; sadel(h, q, 0, L, 0, 9.4, 3.6, 4.6, BT, 's', R1, .06); stk(f, 0, 4.0, 3.58, DB, .24); kam(h, f, (.12,), 3.6, 4.6, 9.4, SK_, .22); sm = (.085, .085, .085)
t = frontgavl(h, q, 4.0, L, -.3, 5.4, 6.15, 2.35, R1, BT)[0]; [(buet(g, x, z, z + 1.6, w, 2, 2, W, .1, 8, .05), g.box(x - w / 2 - .1, x + w / 2 + .1, z - .14, z, sm, .1, 0), g.box(x - w / 2 - .12, x + w / 2 + .12, z + 1.64, z + 1.86, DB, .02, 0)) for g, x, z, w in ((f, 1.1, 1.35, 1.0), (f, 2.85, 1.35, 1.0), (t, 1.15, 1.35, .95), (t, 3.3, 1.35, .95), (t, 1.2, 4.4, .95), (t, 3.2, 4.4, .95))]
t.box(.6, 3.85, 3.55, 3.85, (.55, .54, .51), .05, 0); [t.box(.8 + i * .36, 1.0 + i * .36, 3.64, 3.76, (.36, .34, .31), .07, 0) for i in range(8)]; G._ring(t, t.L / 2, 7.3, .24, sm, .03); stk(t, 0, 1.0, 6.2, DB, .2); stk(t, t.L - 1.0, t.L, 6.2, DB, .2); t.box(1.95, 2.85, 1.0, 3.2, (.030, .048, .018), .16, 0)
gkv(h, f, 2.1, 4.05, 1.55, 1.75, .45, 3.0, ZK, (.40, .43, .46), 1.15, 4.3, 5.65, 3, 2, -.5); roer(f, 3.9, 3.5); l.window(3.3, 4.4, 5.7, .8, 2, 2, W); r.window(4, 1.5, 2.8, .8, 2, 2, W); bagside(b); sokkel(F, .55, (.33, .31, .29)); bagv(h, q, 2.2, 5.6, 9.4, 15.6, 2.7, 1.2, R3, FELT); slut(h)
# ---- no. 66: red brick with a mansard and a canted bay
h, q, L, F = hus('Østerbrogade 66', P(69.7, -8.7), P(61.35, -8.7), 9.0, 4.4, R2); f, r, b, l = F; mans(h, q, 0, L, 9.0, 4.4, 6.85, 1.0, 10.0, DT, BT, R2); stk(f, 0, L, 4.36, DB, .22); karnap(h, f, ((.35, 0), (1.1, .85), (2.95, .85), (3.7, 0)), 3.75, R2, ZK, ((1.25, 3.1),), .5, 3, None, W, 1.35)
doer(f, 5.7, .5, 2.75, 1.0, W, .05, True); f.window(5.7, 2.8, 3.15, 1.0, 1, 1, W, .06); G.trappe(h, f, 5.7, 1.6, .5, 3, (.36, .355, .34), .3); o = lambda x, z, a, c, e, u: f.poly([(x + a * math.cos(math.pi * i / 8), z + c * math.sin(math.pi * i / 8)) for i in range(16)], e, u); o(7.3, 2.45, .30, .46, W, .04); o(7.3, 2.45, .21, .36, GLASS, .055); f.rect(7.28, 7.32, 2.1, 2.8, W, .06); f.rect(7.1, 7.5, 2.43, 2.47, W, .06)
f.rect(4.4, 5.0, 1.95, 2.3, (.55, .50, .58), .05); f.box(4.55, 4.85, 2.5, 2.8, BL_, .16, 0); [(kvist(h, f, x, 4.8, 1.6, 1.6, 1.4, W, ZK, .05, 3, (.30, .33, .37)), f.box(x - .8, x + .8, 5.95, 6.0, W, .09, .05)) for x in (2.1, 5.65)]
[r.window(x, z, z + 1.3, .8, 2, 2, W) for x in (3, 6) for z in (1.4, 4.9)]; [l.window(x, 4.9, 6.2, .8, 2, 2, W) for x in (3.4, 5.6)]; skorst(h, f, 4.2, 4.5, 9.4, 11.0, SK_, .7); sokkel(F, .45, (.42, .41, .39)); roer(f, L - .1, 4.2, (.5, .5, .5)); bagside(b); bagv(h, q, 1.5, 5.0, 9.0, 13.6, 2.7, 1.0, R3, FELT); slut(h)
# ---- no. 68: two storeys, tiled sides
h, q, L, F = kasse('Østerbrogade 68', P(79.6, -8.0), P(71.5, -8.0), 8.9, R3, DT, DT); f, r, b, l = F; [fag(f, [x], z, z + 1.6, 1.85, 4, 2, W) for x in (1.75, 5.9) for z in (1.4, 4.75)]; [b.window(x, z, z + 1.4, 1.2, 2, 2, W) for x in (2, 6) for z in (1.4, 4.75)]; [(l.window(x, 1.5, 2.8, .9, 2, 2, W), r.window(x, 1.5, 2.8, .9, 2, 2, W)) for x in (2.5,)]; sokkel(F, .5, (.33, .31, .29)); [roer(f, x, 4.2) for x in (.08, L - .08)]; skorst(h, f, 4.9, 5.4, 9.0, 10.4, SK_, .6); f.box(.25, .33, 4.6, 6.3, (.45, .45, .44), .1, .04)
bagv(h, q, 1.2, 4.9, 8.9, 13.2, 2.7, 1.0, R3, FELT); slut(h)
# ---- nos. 70-72: double house with a mansard, arched dormers and oval windows
R70, R72 = B(.42, .150, .070), B(.40, .190, .120); h, q, L, F = hus('Østerbrogade 70-72', P(95.6, -9.65), P(82.35, -9.65), 8.4, 4.5, R72); f, r, b, l = F; m = 6.55; f.rect(m, L, 0, 4.5, R70, .02); r.rect(0, 8.4, 0, 4.5, R70, .02); mans(h, q, 0, L, 8.4, 4.5, 6.9, .8, 9.7, DT, BT, R72, 2.6)
for x, i in ((-.12, 1), (L + .12, -1)): S = [(*q(x - i * .2, 8.6), 4.4), (*q(x - i * .2, -.2), 4.4), (*q(x + i * .05, .8), 6.92), (*q(x + i * .05, 7.6), 6.92)]
for d0, z0, d1, z1 in ((-.35, 4.55, .8, 7.05), (.8, 7.05, 4.2, 9.85)):
    for s in (-1, 1): T = [f.p(m + s * .13, z0 - .3, -d0), f.p(m + s * .13, z0 + .1, -d0), f.p(m + s * .13, z1 + .1, -d1), f.p(m + s * .13, z1 - .3, -d1)]; h.quad(T, SK_); h.quad(T[::-1], SK_)
    T = [f.p(m - .13, z0 + .1, -d0), f.p(m + .13, z0 + .1, -d0), f.p(m + .13, z1 + .1, -d1), f.p(m - .13, z1 + .1, -d1)]; h.quad(T, SK_)
stk(f, 0, m, 4.46, DB, .24); stk(f, m, L, 4.46, DB, .24); f.box(-.1, L + .1, 4.38, 4.5, (.22, .23, .24), .28, .12)
fag(f, (1.05, 3.0), 1.4, 3.05, 1.1); fag(f, (9.95, 11.85), 1.4, 3.05, 1.1); [(doer(f, x, .5, 2.7, .95, W, .05, True), f.window(x, 2.75, 3.1, .95, 1, 1, W, .06), G.trappe(h, f, x, 1.4, .5, 3, (.36, .355, .34), .28)) for x in (4.9, 8.2)]
for x in (6.1, 7.0): o(x, 2.45, .28, .46, W, .05); o(x, 2.45, .20, .37, GLASS, .065); f.rect(x - .02, x + .02, 2.1, 2.8, W, .075); f.rect(x - .2, x + .2, 2.43, 2.47, W, .075)
for x, w, z1 in ((1.75, 1.85, 6.45), (4.55, 1.2, 6.0), (8.15, 1.2, 6.0), (11.2, 1.85, 6.45)):
    kvist(h, f, x, 4.72, w, z1 - 4.72, 1.6, W, ZK, .05, 3 if w > 1.5 else 2, (.40, .43, .46)); PB = [(x + (w / 2 + .14) * math.cos(math.pi * i / 8), z1 + .02 + .26 * math.sin(math.pi * i / 8)) for i in range(9)]; f.poly(PB, (.50, .52, .54), .14); [h.quad([f.p(*u, .16), f.p(*v, .16), f.p(*v, -1.7), f.p(*u, -1.7)][::k], (.40, .43, .46)) for u, v in zip(PB, PB[1:]) for k in (1, -1)]
f.label(8.95, 2.95, .34, .2, .03, '70', '#26262a'); [g.window(x, 1.5, 2.7, .9, 2, 2, W) for g in (l, r) for x in (5.6,)]; bagside(b, 1.4, 2.7); sokkel(F, .6, (.37, .365, .35)); roer(f, .1, 4.3); roer(f, L - .1, 4.3); F2 = mur(h, q, .1, 6.2, 8.4, 12.6, 0, 3.0, R72); fladt(h, F2, 3.0, DB, DG); [F2[3].window(x, 1.3, 2.3, .8, 2, 2, W) for x in (2.2,)]; slut(h)
# ---- no. 74 on the corner of Tesdorpfsvej: tall gable with a bay
h, q, L, F = hus('Østerbrogade 74', P(118.7, -9.9), P(109.7, -9.9), 8.6, 4.4, R1); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.6, 4.4, 5.3, BT, 'd', R1, .18); [f.box(a, c, 4.1, 4.42, DB, .16, 0) for a, c in ((-.08, .75), (L - .75, L + .08))]
for i in range(34): u = (i + .5) / 34; z = 4.4 + 5.3 * (1 - abs(1 - 2 * u)); f.box(L * u - .08, L * u + .06, z - .5, z - .28, DB, .1, 0)
fag(f, (3.3, 5.6), 4.55, 6.1, 1.05, 2, 3); fag(f, [6.55], 1.6, 3.2, 1.55, 3, 3); karnap(h, f, ((.8, 0), (1.45, .8), (3.35, .8), (4.0, 0)), 3.85, R1, ZK, ((1.6, 3.2),), .45, 2, None, W, 1.15); sokkel(F, .75, (.34, .33, .31)); f.rect(.5, 1.0, .1, .5, GLASS, .05)
qe = Q(q(L, 0), q(L, 8.6)); E = mur(h, qe, .3, 4.5, -.05, 4, 0, 6.7, R1); h.parts.pop(); sadel(h, qe, .3, 4.5, -.05, 4.5, 6.7, 2.2, BT, 'd', R1, .15); g = E[0]; fag(g, [2.1], 4.55, 6.2, 1.5, 3, 3); fag(g, [2.6], 1.7, 3.2, .8, 2, 3); fag(r, [6.6], 1.6, 3.4, 1.0, 2, 3); r.box(4.5, 8.6, 4.0, 4.38, DB, .12, 0); [b.window(x, z, z + 1.5, w, 2, 3, W) for x, z, w in ((3.2, 4.5, .9), (5.6, 4.5, .9))]; skorst(h, f, 4.9, 6.2, 9.2, 10.6, SK_, .6)
FP = mur(h, q, -1.6, 0, 1.2, 4.6, 0, 2.95, R1); h.slope([(*q(-1.8, 1.0), 2.85), (*q(-1.8, 4.8), 2.85), (*q(0, 4.8), 4.1), (*q(0, 1.0), 4.1)][::-1], BT); FP[0].poly([(0, 2.9), (1.6, 2.9), (1.6, 4.0)], R1); g = FP[0]; g.rect(.3, 1.35, .8, 2.9, (.12, .05, .035), .02); buet(g, .82, .8, 2.85, .95, 1, 1, W, .35, 8, .03); doer(g, .82, .8, 2.5, .85, (.60, .60, .585), .06); G.trappe(h, g, .82, 1.5, .8, 5, (.20, .18, .165), .28); roer(f, .1, 4.3); roer(f, L - .1, 4.2); slut(h)
h = ny('Tesdorpfsvej, garagen bag nr. 74'); q = Q(P(109.7, -18.7), P(111.8, -26.2)); q = Q(P(109.6, -18.6), P(109.6, -26.4)); F = mur(h, q, 0, 7.8, 0, 4.6, 0, 2.75, R1); fladt(h, F, 2.75, DT, DG); g = F[0]; g.rect(.4, 7.2, .05, 2.3, (.21, .185, .16), .03); [g.rect(.4 + i * .19, .425 + i * .19, .05, 2.3, (.10, .085, .07), .04) for i in range(1, 36)]; g.box(.3, 6.5, 2.32, 2.5, (.30, .22, .14), .1, 0); slut(h)
# ---- no. 76: two storeys with a bay
h, q, L, F = kasse('Østerbrogade 76', P(144.4, -9.9), P(136.3, -9.9), 9.8, R2, RT, DT, 4.5, 6.85, 10.0); f, r, b, l = F; [fag(f, [x], 4.75, 6.25, 1.6, 3, 3) for x in (1.75, 6.0)]; fag(f, [1.75], 1.45, 3.05, 1.65, 3, 3); karnap(h, f, ((4.1, 0), (4.85, .85), (6.75, .85), (7.5, 0)), 3.7, R2, ZK, ((1.45, 3.05),), .45, 2, None, W, 1.2); sokkel(F, .7, (.35, .345, .33)); [f.window(x, .15, .55, .8, 2, 1, W, .06) for x in (1.7,)]
[b.window(x, z, z + 1.4, 1.2, 2, 2, W) for x in (2, 6) for z in (1.4, 4.75)]; fag(r, [2.6], 1.5, 2.9, 1.1, 2, 3); doer(r, 6.2, .5, 2.7, .95, W, .05, True); G.trappe(h, r, 6.2, 1.4, .5, 3, (.36, .355, .34), .3); [l.window(x, 1.5, 2.8, .9, 2, 2, W) for x in (3, 6.5)]; r.window(4.8, 5.1, 5.7, .5, 1, 1, BL_, .06, -.2); skorst(h, f, 4.6, 6.2, 9.2, 10.5, (.14, .10, .085), .6); f.box(.3, .38, 4.7, 6.4, (.45, .45, .44), .1, .04); [roer(f, x, 4.3) for x in (.08, L - .08)]
c0 = (.20, .11, .065); [ror(h, q(L + u, v), .05, 0, 2.2, c0) for u, v in ((2.9, 6.8), (2.9, 9.4))]; h.block([q(L, 6.6), q(L, 9.6), q(L + 3.1, 9.6), q(L + 3.1, 6.6)], 2.2, 2.45, c0, FELT); F2 = mur(h, q, 1.5, 4.3, 9.8, 20.0, 0, 2.7, R3); fladt(h, F2, 2.7, DB, DG); slut(h)
# ---- no. 78
h, q, L, F = kasse('Østerbrogade 78', P(156.0, -9.2), P(147.7, -9.2), 9.4, R2, RT, DT, 4.6, 6.85, 10.0); f, r, b, l = F; ST_ = (.42, .415, .40); [fag(f, [x], z, z + 1.5, 1.75, 3, 2, W, ST_) for x in (1.7, 6.55) for z in (1.75, 4.75)]; f.box(.5, L - .5, 6.72, 6.86, W, .3, .1); [f.window(x, .3, .8, .95, 2, 1, W, .06) for x in (1.7, 6.55)]; [b.window(x, z, z + 1.4, 1.2, 2, 2, W) for x in (2, 6) for z in (1.6, 4.75)]
[l.window(x, 1.75, 3.0, .9, 2, 2, W) for x in (3, 6.5)]; [r.window(x, 1.75, 3.0, .9, 2, 2, W) for x in (3, 6.5)]; sokkel(F, .95, (.33, .32, .31)); lys(h, f, 4.2, 6.85, 3.2, 3.8, .45, .6, .5); [roer(f, x, 4.4) for x in (.08, L - .08)]; ror(h, f.p(4.4, 0, 1.6)[:2], .045, 0, 7.6, W); slut(h)
# ---- no. 80: brown window frames
h, q, L, F = kasse('Østerbrogade 80', P(167.1, -9.25), P(159.1, -9.25), 7.6, R1, RT, BT, 4.5, 6.85, 9.7); f, r, b, l = F; BF = (.075, .050, .036); [fag(f, [x], z, z + 1.45, 1.65, 2, 1 if z > 4 else 2, BF, (.12, .10, .09)) for x in (1.95, 5.9) for z in (1.85, 4.85)]; f.window(1.95, .3, .85, 1.2, 2, 1, W, .06); [l.window(x, 1.9, 3.0, .7, 1, 1, BF) for x in (2.6, 5.4)]; [b.window(x, z, z + 1.4, 1.2, 2, 2, BF) for x in (2, 6) for z in (1.6, 4.75)]
sokkel(F, 1.1, (.34, .335, .32)); skorst(h, f, 4.1, 3.9, 9.2, 10.3, SK_, .6); f.box(L - .42, L - .34, 4.7, 6.4, (.45, .45, .44), .1, .04); [roer(f, x, 4.3) for x in (.08, L - .08)]; slut(h)
h = ny('Østerbrogade 80, garagen'); q = Q(P(171.9, -24.5), P(168.3, -24.5)); F = mur(h, q, 0, 3.6, 0, 6, 0, 2.4, (.42, .41, .39)); fladt(h, F, 2.4, (.16, .16, .16), DG); F[0].rect(.5, 3.1, .02, 2.1, W, .04); slut(h)
# ---- no. 82: long two-storey block on the corner of Enighedsvej, low hipped roof with wide eaves
R82 = B(.38, .155, .085); h, q, L, F = hus('Østerbrogade 82', (1124.7, -812.45), (1107.3, -807.45), 9.3, 6.65, R82); f, r, b, l = F; h.block([q(-.6, -.6), q(L + .6, -.6), q(L + .6, 9.9), q(-.6, 9.9)][::-1], 6.62, 6.82, (.045, .055, .050), (.045, .055, .050)); valm(h, q, 0, L, 0, 9.3, 6.82, 1.15, (.055, .066, .062), .6)
f.box(4.1, 13.2, 0, 6.6, R82, .12, 0)
for x, n, u in ((2.45, 2, .0), (6.55, 2, .12), (10.75, 4, .12), (14.95, 4, .0)): [(f.window(x, z, z + 1.25, 2.05, n, 1, W, .09, u + .04), f.box(x - 1.1, x + 1.1, z - .15, z, (.12, .12, .12), u + .1, 0)) for z in (1.65, 4.65)]
[(l.window(5.0, z, z + 1.25, 1.1, 1, 1, W, .09), l.box(4.4, 5.6, z - .15, z, (.12, .12, .12), .1, 0)) for z in (1.75, 4.8)]; doer(l, 2.6, .3, 2.45, 1.05, W, .05); G.trappe(h, l, 2.6, 1.5, .3, 2, (.4, .4, .39), .3); [r.window(x, z, z + 1.2, .8, 1, 1, W) for x, z in ((2.2, 1.7), (2.2, 4.75), (6.6, 4.75))]; doer(r, 5.0, .3, 2.4, 1.0, W, .05); [b.window(x, z, z + 1.2, 1.5, 2, 1, W) for x in (2.6, 6.6, 10.8, 15) for z in (1.65, 4.65)]
sokkel(F, .35, (.33, .31, .29)); [roer(f, x, 6.5) for x in (.1, L - .1)]; f.box(8.55, 8.63, 5.2, 6.4, (.45, .45, .44), .2, .14); slut(h)

# ================= gardens
def hk(n, a, b, w=1.1, z=1.9, c=(.045, .075, .022), seed=1): h = ny(n); G.haek(h, a, b, w, z, seed, c, 9); slut(h)
def busk(n, a, b, w=1.1, z=1.2, c=(.045, .075, .022), seed=1, loft=10 ** 6):    # a row of rounded, uneven bushes; loft = most loose leaves per bush (fewer means larger ones)
    import random; R_ = random.Random(seed); h = ny(n); L = math.dist(a, b); k = max(1, round(L / (w * .72))); m = 9; T = [(0, .62), (.16, .92), (.42, 1), (.68, .84), (.88, .5), (1, .08)]
    for i in range(k):
        t = (i + .5) / k; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; r_ = w * R_.uniform(.52, .66); zz = z * R_.uniform(.8, 1.08); J = [[R_.uniform(.84, 1.14) for _ in range(m)] for _ in T]; o_ = R_.uniform(0, 1)
        K = [[(x + r_ * u * J[e][j] * math.cos(2 * math.pi * j / m + o_), y + r_ * u * J[e][j] * math.sin(2 * math.pi * j / m + o_), zz * v) for j in range(m)] for e, (v, u) in enumerate(T)]
        for e, (g, d) in enumerate(zip(K, K[1:])):
            for j in range(m): q_ = R_.uniform(.7, 1.3) * (.75 + .1 * e); h.quad([g[j], g[(j + 1) % m], d[(j + 1) % m], d[j]], tuple(q_ * v for v in c))
        nl = int(46 * w * z); ns = min(nl, loft)
        for _ in range(ns):                                         # loose leaves
            u, v = R_.uniform(0, 2 * math.pi), R_.uniform(.12, .98); e = min(4, next(i_ for i_ in range(5) if T[i_ + 1][0] >= v)); rr = r_ * (T[e][1] + (T[e + 1][1] - T[e][1]) * (v - T[e][0]) / (T[e + 1][0] - T[e][0])) * 1.05; cx, cy, cz = x + rr * math.cos(u), y + rr * math.sin(u), zz * v; q_ = R_.choice((.55, .8, 1.3, 1.7)); d = .075 * (nl / max(1, ns)) ** .5
            Z = [(cx - d * math.sin(u), cy + d * math.cos(u), cz), (cx, cy, cz - d), (cx + d * math.sin(u), cy - d * math.cos(u), cz), (cx + .03 * math.cos(u), cy + .03 * math.sin(u), cz + d)]; h.quad(Z, tuple(q_ * v_ for v_ in c)); h.quad(Z[::-1], tuple(q_ * v_ for v_ in c))
    h.parts = [LineString([a, b]).buffer(w * .4) if L > .1 else Point(a).buffer(w * .4)]; slut(h)
def fence(n, C, z, c, gab=.16, br=.085, st=2.2):
    h = ny(n)
    for p in (C, C[::-1]): stakit(h, p, z, c, gab, br, st)
    h.parts = [LineString(C).buffer(.05)]; slut(h)
def rail(n, C, z, c, k=2, st=2.0, w=.05):                                        # posts and rails
    h = ny(n)
    for a, b in zip(C, C[1:]): g = h.face(a, b); [g.box(0, g.L, z * (i + 1) / k - .08, z * (i + 1) / k, c, .03, -.03) for i in range(k)]; m = max(1, round(g.L / st)); [g.box(i * g.L / m - w, i * g.L / m + w, 0, z + .08, c, .05, -.05) for i in range(m + 1)]
    h.parts = [LineString(C).buffer(.05)]; slut(h)
def brede(n, C, z, c, m):                                                        # horizontal boards with gaps
    h = ny(n)
    for p in (C, C[::-1]):
        for a, b in zip(p, p[1:]): g = h.face(a, b); g.rect(0, g.L, .05, z, m); [g.box(0, g.L, .08 + i * .19, .08 + i * .19 + .14, c, .03, 0) for i in range(int((z - .05) / .19))]
    h.parts = [LineString(C).buffer(.06)]; slut(h)
HW, SV = (.62, .62, .60), (.020, .021, .023); N = 'Østerbrogade '
h = ny(N + '67, kanten'); bar(h, P(13.0, 7.8), P(25.1, 7.8), .25, .25, (.36, .355, .33), (.40, .39, .37)); slut(h); hk(N + '67, hækken', P(13.0, 8.3), P(25.1, 8.3), .9, 1.35); hk(N + '67, sidehækken', P(24.7, 8.8), P(23.4, 12.2), .9, 1.3, seed=3); fence(N + '67, stakittet', [P(10.6, 8.4), P(11.6, 13.4)], 1.0, (.035, .055, .040), .12, .1); busk(N + '67, busken', P(17.0, 10.0), P(19.2, 10.0), 2.0, 2.7, (.060, .095, .018), 5)
fence(N + '69-71, stakittet', [P(28.3, 11.8), P(28.3, 8.0), P(35.6, 8.0), P(34.6, 12.2)], .9, HW); rail(N + '71, hegnet', [P(35.8, 8.0), P(42.7, 8.0), P(41.6, 12.5)], .9, SV, 2); busk(N + '71, buskene', P(36.3, 11.6), P(39.8, 11.8), 1.0, .6, (.045, .050, .022), 6)
rail(N + '73, hegnet', [P(50.9, 12.4), P(51.9, 8.0), P(57.3, 8.0)], .95, (.26, .27, .265), 3, 1.8, .03); h = ny(N + '73, skabene'); [h.block([Q(P(s, 7.45), P(s + w, 7.45))(*u) for u in ((0, 0), (0, .4), (w, .4), (w, 0))], 0, z, (.085, .095, .075), (.11, .12, .10)) for s, w, z in ((52.6, .55, 1.05), (53.25, .7, 1.2))]; h.parts = [LineString([P(52.6, 7.6), P(54.0, 7.6)]).buffer(.15)]; slut(h)
h = ny(N + '75, kanten'); bar(h, P(66.2, 7.8), P(71.4, 7.8), .25, .2, (.36, .355, .33), (.40, .39, .37)); slut(h); hk(N + '75, hækken', P(66.3, 8.6), P(71.4, 8.6), 1.3, 1.55, (.075, .082, .020), 7); brede(N + '77, hegnet', [P(71.5, 8.0), P(75.5, 8.0), P(74.9, 11.6)], 1.25, SV, (.012, .012, .013)); brede(N + '79, sidehegnet', [P(78.7, 9.4), P(80.6, 12.2)], 1.2, SV, (.012, .012, .013)); hk(N + '79, sidehækken', P(80.9, 13.0), P(80.2, 16.5), .8, 1.7, seed=8)
fence(N + '79, det hvide stakit', [P(78.8, 9.3), P(78.8, 8.0), P(93.9, 8.0), P(94.4, 12.3)], .85, HW, .17, .095); busk(N + '79, bænkbedet', P(83.2, 11.4), P(84.2, 11.4), .7, .5, (.10, .13, .03), 9)
h = ny(N + '81, bedene'); K = (.33, .30, .26); B1 = [P(108.6, 8.0), P(116.2, 8.0), P(117.0, 9.2), P(115.0, 10.6), P(109.4, 10.4)]; B2 = [P(119.7, 9.6), P(120.6, 8.0), P(127.4, 8.0), P(127.6, 9.8), P(121.0, 10.4)]
for R in (B1, B2): [bar(h, a, c, .2, .13, K, K, False) for a, c in zip(R, R[1:] + R[:1])]
h.lid(B1[::-1], .1, (.055, .057, .062), True); h.lid(B2[::-1], .1, (.36, .33, .29), True); h.parts = [Point(P(112, 9)).buffer(.1)]; slut(h)
busk(N + '81, buskadset', P(125.4, 8.9), P(134.6, 9.0), 1.7, 1.35, (.060, .068, .022), 10); h = ny(N + '81, brandhanen'); RO = (.45, .035, .03); p = P(110.4, 8.3); ror(h, p, .11, 0, .75, RO); ror(h, p, .16, .75, .95, RO); ror(h, p, .08, .95, 1.08, RO); h.parts = [Point(p).buffer(.15)]; slut(h); p = P(42.0, 15.0); h = ny(N + '71, brandhanen'); ror(h, p, .10, 0, .75, RO); ror(h, p, .15, .75, .95, RO); h.parts = [Point(p).buffer(.15)]; slut(h)
hk(N + '81B, hækken', P(136.0, 8.7), P(144.3, 8.7), 1.3, 1.45, (.040, .070, .022), 11); h = ny(N + '81B, skraldespandene')
for i in range(3): q = Q(P(145.0 + i * .75, 9.2), P(145.6 + i * .75, 9.2)); h.block([q(0, 0), q(0, .7), q(.6, .7), q(.6, 0)], .05, 1.02, (.028, .030, .031), (.04, .042, .044)); h.face(q(0, 0), q(.6, 0)).rect(.2, .4, .65, .85, [(.45, .12, .30), (.10, .35, .15), (.10, .28, .48)][i], .02)
h.parts = [LineString([P(145.0, 9.5), P(147.1, 9.5)]).buffer(.3)]; slut(h)
h = ny(N + '83, stenkanten'); [bar(h, a, c, .3, .38, (.35, .33, .28), (.40, .38, .33)) for a, c in ((P(150.2, 8.1), P(159.8, 8.1)),)]; slut(h); [busk(N + '83, busk %d' % i, P(a, 8.7), P(c, 8.7), .8, z, k, 12 + i) for i, (a, c, z, k) in enumerate(((150.4, 152.6, .95, (.10, .16, .03)), (154.0, 155.0, .55, (.10, .11, .09)), (157.0, 159.2, .85, (.11, .13, .07))))]
h = ny(N + '83, stenen'); p = P(156.2, 10.0); [ror(h, p, r_, z0, z1, (.36, .23, .17), 9) for r_, z0, z1 in ((.75, 0, .22), (.6, .22, .4))]; h.parts = [Point(p).buffer(.6)]; slut(h); NA = (.46, .29, .125); fence(N + '85, det lyse stakit', [P(160.3, 11.0), P(160.3, 8.1), P(167.5, 8.1), P(167.9, 11.8)], 1.0, NA, .17, .12); busk(N + '85, hortensiaen', P(162.0, 9.3), P(163.4, 9.3), 1.1, 1.2, (.24, .13, .09), 16)
h = ny(N + '87, kanten'); bar(h, P(172.8, 8.0), P(177.2, 8.0), .3, .22, (.33, .31, .28), (.38, .36, .32)); p = P(173.0, 8.6); ror(h, p, .03, 0, 1.0, BL_); q = Q(P(172.75, 8.45), P(173.25, 8.45)); h.block([q(0, 0), q(0, .3), q(.5, .3), q(.5, 0)], 1.0, 1.4, BL_, BL_); slut(h)
brede(N + '89, hegnet', [P(178.6, 11.6), P(177.4, 8.1), P(184.3, 8.1), P(184.9, 10.2)], 1.3, SV, (.010, .011, .012)); h = ny(N + '89, skabene')
for s, w, z, c in ((180.7, .55, 1.0, (.36, .36, .33)), (181.7, .4, .8, (.16, .16, .16)), (182.3, 1.0, .95, (.14, .125, .055)), (183.5, .4, 1.1, (.05, .13, .085))): q = Q(P(s, 7.5), P(s + w, 7.5)); h.block([q(0, 0), q(0, .35), q(w, .35), q(w, 0)], 0, z, c, tuple(v * 1.2 for v in c))
h.parts = [LineString([P(180.7, 7.7), P(183.9, 7.7)]).buffer(.15)]; slut(h)
# south side
O3_s = O3.HOUSES; k0 = len(O3_s); O3.smede(N + '62, jernhegnet', [P(48.3, -7.0), P(34.7, -7.0)][::1], 1.05, 0); HOUSES += O3_s[k0:]; del O3_s[k0:]
[busk(N + '62, busk %d' % i, P(s, -7.75), P(s + w, -7.75), .75, z, c, 20 + i) for i, (s, w, z, c) in enumerate(((39.6, 1.4, 1.0, (.035, .06, .022)), (42.6, 1.6, 1.15, (.035, .06, .022)), (45.0, 1.4, 1.35, (.13, .10, .035))))]
hk(N + '64, hækken', P(48.6, -7.15), P(60.6, -7.15), .7, 1.4, (.040, .085, .018), 24); TR_ = (.075, .058, .045); rail(N + '66, rækværket', [P(71.6, -7.0), P(65.2, -7.0)], .85, TR_, 1, 1.9, .07); rail(N + '66, rækværket 2', [P(63.8, -7.0), P(61.4, -7.0)], .85, TR_, 1, 1.9, .07)
[busk(N + '66, busk %d' % i, P(s, -7.7), P(s + .9, -7.7), .8, z, c, 25 + i) for i, (s, z, c) in enumerate(((69.4, 1.1, (.16, .030, .030)), (65.4, 1.35, (.075, .115, .022)), (62.2, .95, (.10, .12, .022))))]
fence(N + '68, stakittet', [P(79.4, -7.0), P(72.6, -7.0)], .95, HW, .16, .08); busk(N + '68, buskene', P(78.8, -7.65), P(73.6, -7.65), .55, 1.5, (.075, .100, .030), 29); fence(N + '68, lågen', [P(71.4, -8.1), P(70.0, -8.1)], 1.7, HW, .12, .115)
h = ny(N + '70, skabene'); [h.block([Q(P(s, -7.0), P(s - w, -7.0))(*u) for u in ((0, 0), (0, .4), (w, .4), (w, 0))], 0, 1.05, (.11, .11, .095), (.14, .14, .12)) for s, w in ((80.6, .5), (79.9, .5))]; h.parts = [LineString([P(80.6, -7.2), P(79.4, -7.2)]).buffer(.15)]; slut(h)
hk(N + '70, hækken', P(81.0, -7.7), P(88.0, -7.7), 1.2, 1.45, (.030, .065, .018), 30); hk(N + '72, hækken', P(89.5, -7.7), P(91.6, -7.7), 1.2, 1.5, (.030, .062, .020), 31); rail(N + '72, trådhegnet', [P(92.0, -7.1), P(97.0, -7.1), P(96.4, -11.0)], .95, (.33, .34, .34), 3, 1.7, .03); busk(N + '72, bunddækket', P(92.4, -8.1), P(96.2, -8.1), 1.2, .8, (.060, .085, .030), 32)
hk(N + '74, hækken', P(105.6, -7.75), P(117.5, -7.75), 1.2, 1.55, (.070, .090, .018), 33); hk(N + '74, sidehækken', P(106.2, -8.2), P(108.6, -17.8), 1.1, 1.5, (.070, .090, .018), 34)
GN = (.040, .062, .042); rail(N + '76, rækværket', [P(124.4, -7.0), P(135.4, -7.0)], .75, GN, 2, 2.6, .06); hk(N + '76, hækken', P(124.7, -7.7), P(135.0, -7.7), .8, 1.1, (.030, .055, .020), 35); rail(N + '76, rækværket 2', [P(140.0, -7.0), P(144.4, -7.0)], .75, GN, 2, 2.2, .06); busk(N + '76, hortensiaerne', P(141.0, -8.0), P(144.8, -8.0), 1.2, 1.05, (.20, .10, .09), 36)
h = ny(N + '78, kanten'); bar(h, P(147.4, -7.0), P(157.4, -7.0), .25, .35, (.36, .355, .34), (.42, .41, .39)); slut(h); O3_c = lambda *a: None
[busk(N + '78, busk %d' % i, P(s, -7.75), P(s + w, -7.75), 1.0, z, c, 40 + i) for i, (s, w, z, c) in enumerate(((147.8, 1.8, 1.1, (.045, .070, .025)), (152.2, 2.4, 1.35, (.040, .055, .028)), (155.4, 1.8, 1.25, (.050, .062, .035))))]; k0 = len(O3_s); O3.cypres(N + '78, cypressen', P(151.0, -7.9), 2.0, .75); HOUSES += O3_s[k0:]; del O3_s[k0:]
h = ny(N + '80, stenkanten'); bar(h, P(158.4, -7.0), P(165.4, -7.0), .35, .32, (.25, .245, .225), (.30, .29, .27)); bar(h, P(159.0, -7.8), P(165.6, -7.8), .25, .6, (.36, .35, .33), (.38, .37, .35)); slut(h); busk(N + '80, bedet', P(159.2, -8.4), P(165.4, -8.4), .9, 1.25, (.105, .125, .025), 45)
h = ny(N + '82, stenene'); import random; R_ = random.Random(82)
for i in range(16): p = P(174.0 + i * .74, -7.15 + R_.uniform(-.08, .08)); v = R_.uniform(.8, 1.25); c = tuple(v * a for a in R_.choice(((.34, .30, .27), (.27, .26, .25), (.33, .22, .17)))); r_ = R_.uniform(.24, .34); ror(h, p, r_, 0, r_ * .7, c, 7); ror(h, p, r_ * .72, r_ * .7, r_ * 1.2, c, 7)
h.parts = [LineString([P(174, -7.3), P(185.1, -7.3)]).buffer(.15)]; slut(h)
[busk(N + '82, busk %d' % i, P(s, -8.1), P(s + w, -8.1), 1.2, z, c, 50 + i) for i, (s, w, z, c) in enumerate(((173.4, 1.7, 1.2, (.16, .165, .025)), (175.8, 2.6, 2.1, (.050, .095, .022)), (179.0, 2.0, 1.7, (.035, .055, .020)), (181.6, 2.2, 2.3, (.075, .055, .022))))]
hk(N + '82, hækken', P(184.3, -7.8), P(189.6, -7.8), 1.1, 1.5, (.032, .060, .018), 55); hk(N + '82, hækken mod Enighedsvej', (1126.3, -813.9), (1124.7, -819.6), .9, 1.5, (.032, .060, .018), 56)
h = ny('Østerbrogade 82, carporten'); TI = (.23, .20, .17); C = [(1122.3, -822.0), (1125.7, -823.0), (1124.9, -827.4), (1119.7, -825.9)]
for a, c in zip(C, C[1:] + C[:1]): g = h.face(c, a); g.rect(0, g.L, 0, 2.1, (.10, .085, .07)); [g.box(0, g.L, .1 + i * .15, .1 + i * .15 + .125, TI, .03, 0) for i in range(13)]; g.box(-.1, g.L + .1, 2.1, 2.35, (.15, .13, .11), .1, -.1)
h.lid(C[::-1], 2.34, DG, True); h.parts = [Polygon(C)]; slut(h)
for i, (s, d) in enumerate(((74.3, 7.9), (108.0, 7.9), (142.4, 7.7), (177.9, 7.5))):                   # lamps
    h = ny('Østerbrogade ved Solvej, lampe %d' % (i + 1)); x, y = P(s, d); c = (.35, .37, .38); m = 8; ring = lambda a, b_, r: [(a + r * math.cos(-2 * math.pi * j / m), b_ + r * math.sin(-2 * math.pi * j / m)) for j in range(m)]
    h.block(ring(x, y, .09), 0, 1.3, c, c); h.block(ring(x, y, .055), 1.3, 8, c, c); t = P(s, d - 1.1); f = h.face((x, y), t); f.box(0, f.L, 7.94, 8.02, c, .04, -.04); h.block(ring(*t, .27), 7.78, 7.98, (.20, .21, .22), c); h.lid(ring(*t, .24), 7.77, (.75, .74, .68), True); h.parts = [Polygon(ring(x, y, .1))]; slut(h)

# the first two houses on the south side stand close to the cycle track: their solid part starts .7 m behind the front
for h in HOUSES:
    if h.name in (N + '58', N + '60'): h.parts = [translate(g, -.19, -.67) for g in h.parts]

OSM = (614430593, 614428630, 614428055, 614430184, 614429770, 614428931, 614427159, 614431660, 614428365, 614431074, 614428714, 614430511, 614430536, 614430161, 614428394, 614430965, 614427949, 614430741, 614428523, 614427702, 614431225, 614430778, 614431764)
CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM] + [Polygon([P(36, -7), P(98, -7), P(98, -24), P(36, -26)])]
SLID, GRUS, SORT, BRO, FLI = (84, 82, 78), (112, 108, 100), (52, 53, 56), (92, 86, 78), (104, 102, 97)
_b = lambda s0, s1, d0, d1: Polygon([P(s0, d0), P(s1, d0), P(s1, d1), P(s0, d1)])
PAVED = [(_b(9.0, 12.2, 5.5, 24), FLI), (_b(24.8, 28.0, 6, 24), SLID), (_b(28.4, 42.0, 8, 12), SORT), (_b(60.0, 65.8, 6, 26), SLID), (_b(76.0, 78.2, 6, 26), SLID), (_b(94.6, 97.2, 8, 34), SLID), (_b(107.6, 134, 6, 11), FLI), (_b(146.0, 148.8, 6, 24), GRUS), (_b(150, 159.6, 9, 11.5), GRUS), (_b(168.2, 171.6, 6, 22), FLI), (_b(185.4, 190.5, 6, 11), SLID),
    (_b(18.4, 21.0, -6, -20), SLID), (_b(30, 35.5, -6, -16), GRUS), (_b(36, 47, -7.4, -8), SLID), (_b(61.5, 71, -7, -8.5), SLID), (_b(58.6, 61, -9, -20), SLID), (_b(118.8, 123.6, -6, -20), SLID), (Polygon([P(106.0, -18.4), P(109.4, -18.4), P(109.4, -27), P(106.0, -27)]), SLID), (_b(145.4, 147, -6, -20), SLID), (_b(167.6, 172.2, -6, -24), SLID)]
PAVED = [(p.buffer(1.0, join_style=2), c) for p, c in PAVED]      # 2 m cells in the ground picture
_L = [_b(13, 24.4, 8, 12), _b(52, 59.4, 8, 12.8), _b(66, 75.6, 8, 12.6), _b(79, 93.8, 8, 12.5), _b(136, 144.6, 8, 11), _b(160.4, 167.4, 8, 11.5), _b(172.8, 184, 8, 12), _b(80, 96, -7.5, -9.6), _b(106, 118, -7.5, -9.9), _b(124.4, 144.8, -7.4, -9.8), _b(148, 157, -7.4, -9.2), _b(159, 166, -7.4, -9.2), _b(173, 192, -7.4, -9.4)]
_U = unary_union([p for p, c in PAVED]); LAWNS = [g for p in _L for g in getattr(p.difference(_U), 'geoms', [p.difference(_U)]) if g.area > 1]
NYTRAE = [(*P(s, d), k) for s, d, k in ((54.2, 9.7, .55), (75.9, 8.7, .5), (144.9, 9.6, .3), (176.6, 9.9, .45), (180.6, 9.6, .25), (34.0, -10.5, .4), (153.6, -8.0, .42), (128, -17, .5), (55, 28, .8), (20, -26, .8), (150, -24, .7), (88, -24, .8))]
