# Hand-modelled houses outside the centre: described wall by wall from Street View (only pictures from after 2020, used as reference - no imagery is included).
# Each house gives a footprint (map + collision) and a list of flat coloured quads for web/main.js. Heights are judged by eye from the pictures.
import math
from shapely.geometry import Polygon, LineString
from shapely.ops import unary_union

class House:
    """collects quads in map metres. frame(o, along, left): local (u, v) -> map"""
    def __init__(s, wid, name): s.id, s.name, s.pal, s.wall, s.roof, s.disc, s.foot = wid, name, [], [], [], [], None
    def col(s, c):
        c = tuple(c)
        if c not in s.pal: s.pal.append(c)
        return s.pal.index(c)
    def quad(s, pts, c, roof=False): (s.roof if roof else s.wall).append((pts, s.col(c)))
    def slope(s, pts, c):                              # roof surface: always wound so that it faces up
        (ax, ay, _), (bx, by, _), (cx, cy, _) = pts[0], pts[1], pts[2]
        if (bx - ax) * (cy - ay) - (by - ay) * (cx - ax) < 0: pts = pts[::-1]
        s.quad(pts, c, True)
    def face(s, a, b): return Face(s, a, b)            # outside is to the right when walking a -> b
    def block(s, ring, z0, z1, c, top=None):           # solid with vertical sides; convex 4-point ring gives a lid
        if not Polygon(ring).exterior.is_ccw: ring = ring[::-1]
        for i in range(len(ring)): s.face(ring[i], ring[(i + 1) % len(ring)]).rect(0, 1, z0, z1, c, rel=True)
        if len(ring) == 4 and z1 < 50: s.quad([(*p, z1) for p in ring], top or c)
    def out(s):
        o = s.foot.exterior.coords[0]; cm = lambda v: int(round(v * 100)); enc = lambda l: [n for pts, c in l for n in [c] + [cm(w) for p in pts for w in (p[0] - o[0], p[1] - o[1], p[2])]]
        return dict(o=[round(o[0], 2), round(o[1], 2)], pal=[list(c) for c in s.pal], w=enc(s.wall), r=enc(s.roof), disc=s.disc)
class Face:
    def __init__(f, h, a, b): f.h, f.a, f.L = h, a, math.dist(a, b); f.t = ((b[0] - a[0]) / f.L, (b[1] - a[1]) / f.L); f.n = (f.t[1], -f.t[0])
    def p(f, s, z, o=0): return (f.a[0] + f.t[0] * s + f.n[0] * o, f.a[1] + f.t[1] * s + f.n[1] * o, z)
    def rect(f, s0, s1, z0, z1, c, o=0, rel=False):
        if rel: s0, s1 = s0 * f.L, s1 * f.L
        f.h.quad([f.p(s0, z0, o), f.p(s1, z0, o), f.p(s1, z1, o), f.p(s0, z1, o)], c)
    def box(f, s0, s1, z0, z1, c, o, o0=0):            # something sticking out of the wall
        f.rect(s0, s1, z0, z1, c, o); q = f.h.quad
        q([f.p(s1, z0, o), f.p(s1, z0, o0), f.p(s1, z1, o0), f.p(s1, z1, o)], c); q([f.p(s0, z0, o0), f.p(s0, z0, o), f.p(s0, z1, o), f.p(s0, z1, o0)], c)
        q([f.p(s0, z1, o), f.p(s1, z1, o), f.p(s1, z1, o0), f.p(s0, z1, o0)], c)
    def poly(f, pts, c, o=0):                          # convex outline (s, z), counter-clockwise from outside
        P = [f.p(s, z, o) for s, z in pts]
        for i in range(1, len(P) - 1): f.h.quad([P[0], P[i], P[i + 1], P[i + 1]], c)
    def window(f, s, z0, z1, w, nx, nz, frame, fw=.09, o=.05):
        f.rect(s - w / 2, s + w / 2, z0, z1, frame, o); pw, ph = (w - fw) / nx, (z1 - z0 - fw) / nz
        for i in range(nx):
            for j in range(nz): f.rect(s - w / 2 + fw + i * pw, s - w / 2 + (i + 1) * pw, z0 + fw + j * ph, z0 + (j + 1) * ph, GLASS, o + .025)
GLASS = (.025, .033, .042); WHITE = (.74, .74, .71)

def frame(o, u):                                       # u = unit vector along the street, v = into the plot (to the right of u)
    v = (u[1], -u[0]); return lambda a, b: (o[0] + u[0] * a + v[0] * b, o[1] + u[1] * a + v[1] * b)

def duomo(foot):
    """Restaurant Duomo, Fejoegade: slate-blue 1 1/2 storey house with two gabled wings towards the street, a raised terrace and low rear buildings.
    Street View Sep + Oct 2025, seen from Fejoegade and Strandgade. Guessed: the wall facing the brick block, the back, and the stair/porch details."""
    h = House(615805772, 'Duomo'); P = frame((14.5, -518.6), (-.595, .804)); P0 = P
    B, B2, DK, ROOF, STEEL = (.105, .125, .175), (.075, .09, .13), (.028, .026, .025), (.052, .046, .042), (.42, .44, .46)
    U, V, E, R, VR = 20.0, 11.8, 4.7, 8.0, 5.9; W1, W2 = (0, 4.6), (14.6, 20.0); EW, RW = 6.5, 7.6; k = (R - E) / VR; vE, vR = (EW - E) / k, (RW - E) / k
    se, nw, st, bk = h.face(P(0, 0), P(0, V)), h.face(P(U, V), P(U, 0)), h.face(P(U, 0), P(0, 0)), h.face(P(0, V), P(U, V))
    st.rect(0, U, 0, E, B); bk.rect(0, U, 0, E, B)
    for f, m in ((se, lambda v: v), (nw, lambda v: V - v)):
        f.rect(0, V, 0, E, B); g = [(m(0), E), (m(V), E), (m(VR), R)]; w = [(m(0), E), (m(vE), EW), (m(0), EW)]
        f.poly(g if f is se else [g[1], g[0], g[2]], B); f.poly(w if f is se else [w[0], w[2], w[1]], B)
    # main roof with white verges, broken by the wings
    ov = .35; zs = lambda v: E + k * v
    for a, b in ((W1[1], W2[0]),): h.slope([(*P(a, -ov), zs(-ov)), (*P(b, -ov), zs(-ov)), (*P(b, VR), R), (*P(a, VR), R)], ROOF)
    for a, b in ((-ov, W1[1]), (W2[0], U + ov)): h.slope([(*P(a, vE), EW), (*P(b, vE), EW), (*P(b, VR), R), (*P(a, VR), R)], ROOF)
    h.slope([(*P(-ov, V + ov), zs(-ov)), (*P(U + ov, V + ov), zs(-ov)), (*P(U + ov, VR), R), (*P(-ov, VR), R)], ROOF)
    for f, m in ((se, lambda v: v), (nw, lambda v: V - v)):
        for v0, v1 in ((vE, VR), (V + ov, VR)):
            z0, z1 = (EW if v0 == vE else zs(-ov)), R; q = [f.p(m(v0), z0 - .24, ov), f.p(m(v1), z1 - .24, ov), f.p(m(v1), z1 + .03, ov), f.p(m(v0), z0 + .03, ov)]
            h.quad(q if m(v1) > m(v0) else [q[1], q[0], q[3], q[2]], WHITE)
    # the two street wings
    for (a, b), set_ in ((W1, 0), (W2, .9)):
        m_ = (a + b) / 2; f = h.face(P(b, set_), P(a, set_)); L = b - a
        f.rect(0, L, E - .4 if set_ else E, EW, B); f.poly([(0, EW), (L, EW), (L / 2, RW)], B)
        for u, o_ in ((b, 1), (a, 0)):                  # cheek walls above the main roof
            q = h.face(P(u, 0 if not set_ else set_), P(u, vE)) if not o_ else h.face(P(u, vE), P(u, set_)); q.poly([(0, zs(set_)), (q.L, EW), (0, EW)] if not o_ else [(0, EW - .01), (q.L, zs(set_)), (q.L, EW)], B)
        dz = (RW - EW) / (L / 2) * ov
        for u, s_ in ((a, -1), (b, 1)): h.slope([(*P(u + s_ * ov, set_ - .4), EW - dz), (*P(m_, set_ - .4), RW), (*P(m_, vR), RW), (*P(u + s_ * ov, vE), EW - dz)], ROOF)
        g = h.face(P(b + ov, set_ - .4), P(a - ov, set_ - .4)); M = g.L / 2
        g.poly([(0, EW - dz - .22), (M, RW - .22), (M, RW + .02), (0, EW - dz + .02)], WHITE); g.poly([(M, RW - .22), (g.L, EW - dz - .22), (g.L, EW - dz + .02), (M, RW + .02)], WHITE)
        if not set_: f.window(L / 2, 5.0, 6.1, 1.7, 3, 1, WHITE); f.window(L / 2, 2.2, 3.7, 1.8, 3, 1, WHITE, .12)
        else:                                          # balcony with a pale railing
            f.window(L / 2, 4.35, 6.2, 1.0, 1, 1, WHITE, .12); [f.window(L / 2 + d, 4.35, 6.2, 1.15, 1, 1, WHITE) for d in (-1.2, 1.2)]
            c = h.face(P(b, 0), P(a, 0)); c.box(0, L, E - .5, E - .32, STEEL, .25, -.9); c.box(.05, L - .05, 5.2, 5.26, STEEL, .2, .14); [c.box(i * L / 18 + .05, i * L / 18 + .08, E - .32, 5.2, STEEL, .19, .15) for i in range(18)]
    for s in (2.6, 7.0, 10.0, 13.1): st.window(s, 1.1, 3.4, 2.0, 2, 1, WHITE, .16)                                        # glazed doors to the terrace
    st.box(0, U - W1[1], 3.7, 3.78, DK, .1)
    for u in (6.8, 9.2, 12.6):                         # roof lights
        q = lambda a, v, d: (*P(a, v), zs(v) + d)
        for w, d, c in ((.55, .05, STEEL), (.45, .08, (.10, .14, .19))): h.slope([q(u - w, 1.6 - w * .1, d), q(u + w, 1.6 - w * .1, d), q(u + w, 2.9 + w * .1, d), q(u - w, 2.9 + w * .1, d)], c)
    # gable towards Netto: name disc, porch with steps, window, door
    se.window(7.8, 5.2, 6.3, 1.7, 3, 1, WHITE, .13); se.window(5.75, 2.4, 3.8, 1.4, 2, 1, WHITE, .1); se.window(10.2, 3.1, 3.9, 1.4, 1, 1, WHITE, .14)
    se.rect(7.85, 9.15, .1, 3.9, WHITE, .05); se.rect(8.1, 8.9, .1, 3.7, DK, .07)
    se.box(2.0, 4.8, 0, 1.0, B2, 1.7); se.box(2.0, 4.8, 1.0, 2.3, (.17, .18, .20), 1.5); se.box(2.0, 4.8, 2.3, 3.4, WHITE, 1.45); se.box(1.9, 4.9, 3.4, 3.62, (.03, .05, .10), 1.75)
    for i in range(3): se.rect(2.1 + i * .9, 2.9 + i * .9, 2.38, 3.32, GLASS, 1.48)
    for i in range(5): se.box(.4 + i * .32, 2.0, 0, .2 * (i + 1), (.06, .06, .065), 1.4)
    se.box(.35, .4, 0, 1.3, STEEL, 1.42, 1.37); se.box(.35, 2.0, 1.75, 1.8, STEEL, 1.42, 1.37)
    x, y, _ = se.p(2.9, 0, .1); h.disc.append([round(x, 2), round(y, 2), 5.2, 1.0, round(se.n[0], 4), round(se.n[1], 4), 'DUOMO'])
    f = h.face(P(4.6, 0), P(0, 0)); x, y, _ = f.p(2.3, 0, .1); h.disc.append([round(x, 2), round(y, 2), 4.35, .48, round(f.n[0], 4), round(f.n[1], 4), 'DUOMO'])
    # terrace: slate base, dark slats, flower boxes, thin rail, folded parasols
    T = [P(2, -3.7), P(16.5, -3.7), P(16.5, 0), P(2, 0)]; h.block(T, 0, 1.1, B2, (.20, .15, .10))
    for a, b in ((P(16.5, -3.7), P(2, -3.7)), (P(2, -3.7), P(2, -.1)), (P(16.5, -.1), P(16.5, -3.7))):
        f = h.face(a, b); f.box(0, f.L, 1.1, 2.0, DK, .06, -.04); g = h.face(b, a); g.rect(0, g.L, 1.1, 2.0, DK, .04); f.box(0, f.L, 2.86, 2.91, STEEL, .03, -.02); n = max(2, round(f.L / 2.1))
        for i in range(n + 1): s = min(max(i * f.L / n, .04), f.L - .04); f.box(s - .025, s + .025, 2.0, 2.9, STEEL, .03, -.02); g.rect(f.L - s - .025, f.L - s + .025, 2.0, 2.9, STEEL, .03)
        if f.L > 6:
            for i in range(n): s = (i + .5) * f.L / n; f.box(s - .5, s + .5, 1.9, 2.08, (.05, .035, .025), .3, .06); f.box(s - .46, s + .46, 2.08, 2.26, (.10, .13, .04) if i % 2 else (.20, .07, .05), .27, .09)
    for u in (6.6, 10.4, 14.2):
        c = P(u, -1.9)
        for r, z0, z1 in ((.03, 1.1, 1.7), (.14, 1.7, 3.6)): h.block([(c[0] + a * r, c[1] + b * r) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], z0, z1, DK)
    # low rear buildings (deliveries)
    for a, b, c, d in ((2.5, 6.7, V, 27.1), (6.7, 15.5, V, 24.8), (15.5, U, V, 16.5)): h.block([P(a, c), P(b, c), P(b, d), P(a, d)], 0, 3.2, B, ROOF)
    f = h.face(P(2.5, V), P(2.5, 27.1)); f.box(-.1, f.L, 3.0, 3.25, DK, .15); f.rect(.9, 2.1, .1, 2.2, WHITE, .04); f.window(7.4, .9, 2.3, 1.3, 2, 1, WHITE); f.window(10.3, .9, 2.3, 1.9, 3, 1, WHITE)
    stair = Polygon([P(0, .3), P(-1.7, .3), P(-1.7, 4.8), P(0, 4.8)])
    h.foot = hull(foot, Polygon(T), stair, Polygon([P(0, 0), P(U, 0), P(U, V), P(0, V)])); h.door = P0(-2.5, -1); return h

def hull(*ps):
    p = unary_union([q.buffer(.25, join_style=2) for q in ps]).buffer(-.25, join_style=2).simplify(.15); p = max(p.geoms, key=lambda g: g.area) if hasattr(p, 'geoms') else p
    return Polygon(p.exterior)

S0, SW = (-1.9, -502.2), (-39.4, -457.7)
def pakhus(foot):
    """The large brick block next door (Fejoegade 1): tall ochre ground floor, three floors of brick between ochre pilasters, two brick stair towers, red mansard roof.
    Street View Sep + Oct 2025. Guessed: north-west end, back and rear wing."""
    h = House(454207218, 'pakhus'); BR, OC, RF, DR = (.235, .092, .058), (.60, .405, .155), (.47, .12, .05), (.17, .19, .21)
    L = math.dist(S0, SW); P = frame(S0, ((SW[0] - S0[0]) / L, (SW[1] - S0[1]) / L)); D = 18.0; G, FH, H = 6.0, 3.75, 17.7
    st, se, nw, bk = h.face(P(L, 0), P(0, 0)), h.face(P(0, 0), P(0, D)), h.face(P(L, D), P(L, 0)), h.face(P(0, D), P(L, D))
    def wall(f, bays, blind=(), pair=True):
        f.rect(0, f.L, 0, G, OC); f.rect(0, f.L, G, H, BR); f.box(0, f.L, G - .1, G + .35, OC, .16); f.box(0, f.L, H - .75, H, OC, .22)
        for a, b in bays:
            for s0, s1 in ((a, a + .5), (b - .5, b)): f.box(s0, s1, G + .35, H - .75, OC, .12)
            m = (a + b) / 2; i = bays.index((a, b))
            if i in blind: continue
            for fl in range(3):
                z = G + .95 + fl * FH
                for d in ((-.95, .95) if pair else (0,)): f.window(m + d, z, z + 2.05, 1.25, 2, 3, WHITE)
            f.window(m, 1.5, 4.5, 1.9, 2, 3, WHITE)
    bw, tw = 5.12, (L - 9 * 5.12) / 2; bays, tow, s = [], [], 0
    for g in range(3):
        for _ in range(3): bays.append((s, s + bw)); s += bw
        if g < 2: tow.append((s, s + tw)); s += tw
    wall(st, bays)
    for a, b in tow:                                   # stair towers rise through the eaves and end in a gable
        st.box(a + .4, b - .4, G + .35, 21.2, BR, .9); st.box(a + .4, b - .4, 0, G + .35, OC, .9); m = (a + b) / 2; w = (b - a) / 2 - .4
        st.poly([(a + .4, 21.2), (b - .4, 21.2), (m, 23.2)], BR, .9)
        for s_ in (-1, 1): h.slope([st.p(m + s_ * (w + .2), 21.1, 1.1), st.p(m, 23.35, 1.1), st.p(m, 23.35, -6), st.p(m + s_ * (w + .2), 21.1, -6)], RF); q = [st.p(m + s_ * w, 17, .9), st.p(m + s_ * w, 17, -5), st.p(m + s_ * w, 21.2, -5), st.p(m + s_ * w, 21.2, .9)]; h.quad(q if s_ > 0 else [q[1], q[0], q[3], q[2]], BR)
        for z in (9.0, 12.4, 15.8, 19.0): st.window(m, z, z + 1.1, .55, 1, 1, WHITE, .07, .95)
        st.window(m, .4, 4.2, 2.2, 3, 3, WHITE, .1, .95)
    ends = [(0, 5.6), (5.6, 12.4), (12.4, D)]; wall(se, ends, (0, 2)); wall(nw, ends, (0, 2)); n = 9; wall(bk, [(i * L / n, (i + 1) * L / n) for i in range(n)])
    # mansard: steep lower part, shallow hipped top
    ring = lambda i, z: [(*P(-i, -i), z), (*P(L + i, -i), z), (*P(L + i, D + i), z), (*P(-i, D + i), z)]
    a, b = ring(.5, H - .02), ring(-1.5, 21.4); a2, b2 = ring(-1.45, 21.4), None
    for i in range(4): h.slope([a[i], a[(i + 1) % 4], b[(i + 1) % 4], b[i]], RF)
    r0, r1 = (*P(8.5, D / 2), 24.4), (*P(L - 8.5, D / 2), 24.4); c = ring(-1.3, 21.35)
    h.slope([c[0], c[1], r1, r0], RF); h.slope([c[2], c[3], r0, r1], RF); h.slope([c[1], c[2], r1, r1], RF); h.slope([c[3], c[0], r0, r0], RF)
    for a_, b_ in bays:                                # pointed dormers
        m = (a_ + b_) / 2
        for f, mm in ((st, m), (bk, L - m)):
            f.poly([(mm - .8, 19.0), (mm + .8, 19.0), (mm + .8, 20.1), (mm, 21.3), (mm - .8, 20.1)], WHITE, -.35); f.rect(mm - .62, mm + .62, 19.15, 20.15, GLASS, -.32)
            for s_ in (-1, 1): h.slope([f.p(mm + s_ * .95, 19.95, -.2), f.p(mm, 21.45, -.2), f.p(mm, 21.45, -1.9), f.p(mm + s_ * .95, 19.95, -1.9)], DR); q = [f.p(mm + s_ * .8, 19, -.35), f.p(mm + s_ * .8, 19, -1.5), f.p(mm + s_ * .8, 20.1, -1.5), f.p(mm + s_ * .8, 20.1, -.35)]; h.quad(q if s_ > 0 else [q[1], q[0], q[3], q[2]], DR)
    # rear wing: flat-roofed brick
    W = [(-1.2, -475.2), (14.2, -462.4), (3.5, -449.7), (-11.9, -462.5)]; h.block(W, 0, 14.2, BR, (.13, .13, .135))
    for i in (0, 1, 2):
        f = h.face(W[i], W[i + 1]); f.box(0, f.L, 13.8, 14.3, OC, .12); n = max(2, round(f.L / 4))
        for j in range(n): [f.window((j + .5) * f.L / n, 1.3 + 3.9 * fl, 3.4 + 3.9 * fl, 1.9, 3, 2, WHITE) for fl in range(3)]
    # clipped hedge along the car park, open at the two entrances
    hedge = []
    for a_, b_ in ((.5, 13.5), (23.5, 35), (45, L)): q = [P(a_, -3.1), P(b_, -3.1), P(b_, -2.1), P(a_, -2.1)]; h.block(q, 0, .8, (.055, .085, .025)); hedge.append(Polygon(q))
    h.foot = hull(foot, Polygon([P(0, 0), P(L, 0), P(L, D), P(0, D)]), *[Polygon([P(L - a_, 0), P(L - b_, 0), P(L - b_, -.9), P(L - a_, -.9)]) for a_, b_ in tow]); h.extra = hedge
    h.trees = [(*P(s_, -1.35), .5) for s_ in (4, 9, 26, 31.5, 49, 54)]; return h

BUILD = {615805772: duomo, 454207218: pakhus}
_L = math.dist(S0, SW); _P = frame(S0, ((SW[0] - S0[0]) / _L, (SW[1] - S0[1]) / _L))
FORECOURT = [Polygon([_P(-24, 6), _P(-24, -13), _P(62, -13), _P(62, 2)])]          # asphalt in front of both houses (the map data has none, so it was drawn as lawn)
CARS = [(*_P(s, -7.9), s) for s in [2 + 2.75 * i for i in range(20)]]               # marked bays along the block
CAR_DIR = math.atan2(_P(0, 1)[0] - _P(0, 0)[0], _P(0, 1)[1] - _P(0, 0)[1])
