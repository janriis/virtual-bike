# Hand-modelled houses outside the centre: described wall by wall from Street View (only pictures from after 2020, used as reference - no imagery is included).
# Each house gives a footprint (map + collision) and a list of flat coloured quads for web/main.js. Heights are judged by eye from the pictures.
import math, random
import shapely
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union

class House:
    """collects quads in map metres. frame(o, along, left): local (u, v) -> map"""
    def __init__(s, wid, name): s.id, s.name, s.pal, s.wall, s.roof, s.disc, s.text, s.pois, s.foot = wid, name, [], [], [], [], [], [], None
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
        return dict(o=[round(o[0], 2), round(o[1], 2)], pal=[list(c) for c in s.pal], w=enc(s.wall), r=enc(s.roof), disc=s.disc, text=s.text)
    def lid(s, ring, z, c, roof=False):                # flat roof on any outline
        for t in shapely.constrained_delaunay_triangles(Polygon(ring)).geoms:
            q = list((t if t.exterior.is_ccw else shapely.reverse(t)).exterior.coords)[:3]; s.quad([(*p[:2], z) for p in q + q[-1:]], c, roof)
class Face:
    def label(f, s, z, w, hh, o, txt, fg, bg='', turn=0):  # plain lettering, no logos. turn = 1: reads downwards
        x, y, _ = f.p(s, 0, o); f.h.text.append([round(x, 2), round(y, 2), z, w, hh, round(f.n[0], 4), round(f.n[1], 4), txt, fg, bg, turn])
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

KV_H = 7.0; HOEJBRO_Z = 6.6                            # roof car park and the road bridge beside it are almost level (Street View Oct 2025)
KV_RAMP = frame((370.5, -340.0), (25.5 / 39.375, -30 / 39.375))
KV = lambda u, v: (422.9 + .5547 * u - .832 * v, -407.1 + .832 * u + .5547 * v)       # roof: u along Brovejen, v away from it
KV_ROWS = [(21.6, 10, 37), (38, 10, 37), (54.5, 10, 28), (71, 10, 28)]               # double rows between the aisles in the map data
def roof_cars():
    r = random.Random(12); return [(*KV(c + sd * 2.5, v0 + 1.25 + 2.5 * j), math.atan2(.5547, .832) + math.pi * r.randrange(2)) for c, v0, v1 in KV_ROWS for sd in (-1, 1) for j in range(int((v1 - v0) / 2.5)) if r.random() < .42]

def kvickly(foot):
    """Kvickly, Hoejbrogade: low brick supermarket with roof parking, chequered grey panels towards the car park, a round glass entrance next to a brick tower and a concrete ramp to the roof.
    Street View Oct 2025 from Hoejbrogade and Oesterbrogade. Guessed: the side facing the railway, the ramp's exact slope (Oesterbrogade is higher than the car park in reality) and the panel pattern."""
    h = House(429567297, 'Kvickly'); BR, DARK, CON, GL2, MUL = (.25, .135, .085), (.055, .072, .088), (.30, .29, .27), (.085, .125, .155), (.016, .02, .024); H = KV_H; PAVE = (.235, .225, .205)
    PAN = [(.07, .092, .112), (.15, .185, .22), (.29, .335, .39), (.43, .48, .54), (.22, .26, .31)]; rnd = random.Random(5)
    ring = [(422.9, -407.1), (429.1, -397.8), (468.1, -339.1), (465.5, -330.4), (443.6, -316.1), (440.3, -321.0), (436.2, -318.5), (415.6, -349.0), (411.2, -346.2), (406.7, -343.3), (390.5, -368.0)]
    F = {}
    for i in range(len(ring)): f = F[i] = h.face(ring[i], ring[(i + 1) % len(ring)]); f.rect(0, f.L, 0, H, BR); (i in (9, 10)) or f.box(0, f.L, H - .02, H + .28, DARK, .08, -.2)
    h.lid(ring, H, PAVE, True); level = lambda z: [0, 0, 0, 0, z, 0, z, z]; h.deck = [dict(p=ring, z=level(H))]; h.dwall = []; tall = lambda q: h.dwall.append(dict(p=q, z=level(H), tall=1))
    f = F[6]; f.rect(0, f.L, 0, H, DARK, .05)          # chequered panels, dark goods gate at the far end
    y = .9
    while y < H - .3:
        x = 9.0
        while x < f.L - .05:
            w = min(rnd.choice((1.25, 1.25, 2.5)), f.L - x); f.rect(x, x + w - .03, y, min(y + .9, H) - .03, PAN[rnd.choices(range(5), (4, 3, 2, 2, 3))[0]], .08); x += w
        y += .9
    f.rect(2.2, 7.6, 0, 5.2, (.03, .036, .042), .07); f.rect(8.0, 8.95, .05, 2.2, (.10, .12, .14), .1)
    for i in (7, 8): F[i].rect(0, F[i].L, 0, H, PAN[1], .05)
    f = F[9]; back = lambda s, o: f.p(s, 0, o)[:2]      # entrance wall: brick, glass drum, brick tower, ramp
    h.block([back(0, .1), back(0, -9), back(23.6, -9), back(23.6, .1)][::-1], 0, 9.4, BR, DARK); tall([back(0, .1), back(0, -9.2), back(23.7, -9.2), back(23.7, .1)])
    h.block([back(17, -.6), back(17, -7), back(22.6, -7), back(22.6, -.6)][::-1], 9.4, 11.6, CON, DARK)
    n, s0, s1, bul = 12, 9.6, 19.4, 2.7; arc = [back(s0 + (s1 - s0) * (1 - math.cos(math.pi * i / n)) / 2, .1 + bul * math.sin(math.pi * i / n)) for i in range(n + 1)]
    for i in range(n):
        g = h.face(arc[i], arc[i + 1]); g.rect(0, g.L, 0, 10.3, MUL)
        for z0, z1 in ((.15, 2.7), (3.5, 5.1), (5.2, 6.8), (6.9, 8.5), (8.6, 9.7)):
            g.rect(.05, g.L - .05, z0, z1, GL2 if rnd.random() < .45 else (.05, .075, .095), .02)
    h.lid(arc, 10.3, DARK, True); f.box(12, 17, 2.75, 3.4, MUL, bul + .35, 1.5)
    f.label(14.5, 8.55, 6.6, 1.6, bul + .5, 'Kvickly', '#f4f4f2'); f.label(14.5, 3.08, 2.0, .55, bul + .4, '7-20', '#f4f4f2')
    f.box(19.5, 23.6, 0, 9.8, BR, .35); f.label(21.55, 8.7, 3.5, .95, .42, 'Kvickly', '#f4f4f2')
    F[0].label(5.2, 5.7, 4.4, 1.05, .1, 'Kvickly', '#f4f4f2')              # towards Brovejen, next to the bridge
    for k in (0, 1, 2, 3, 4, 5):                               # railing round the roof car park
        g = F[k]; g.box(0, g.L, H + 1, H + 1.05, (.4, .42, .44), -.1, -.14); m = max(1, round(g.L / 2.5)); [g.box(j * g.L / m - (.04 if j else 0), j * g.L / m + (.04 if j < m else 0), H, H + 1, (.4, .42, .44), -.1, -.14) for j in range(m + 1)]
    # on the roof: closed grey plant rooms behind the panels, stair houses, painted bays; a low brick parapet towards Oesterbrogade with an opening
    q6 = lambda s_, o: F[6].p(s_, 0, o)[:2]; L6 = F[6].L
    for q, z1, c in (([q6(0, -.3), q6(0, -8.5), q6(L6, -8.5), q6(L6, -.3)], H + 1.9, PAN[4]), ([KV(76, 27), KV(80.5, 27), KV(80.5, 33), KV(76, 33)], H + 2.8, DARK), ([KV(.6, .4), KV(13, .4), KV(13, 4.3), KV(1.6, 4.3)], H + 2.6, PAN[4])): h.block(q, H, z1, c, DARK); tall(q)
    for c, v0, v1 in KV_ROWS:
        n = int((v1 - v0) / 2.5); line = lambda u0, u1, a_, b_: h.slope([(*KV(u0, a_), H + .02), (*KV(u1, a_), H + .02), (*KV(u1, b_), H + .02), (*KV(u0, b_), H + .02)], (.62, .62, .60))
        for j in range(n + 1): line(c - 5, c + 5, v0 + j * 2.5 - .06, v0 + j * 2.5 + .06)
        line(c - .06, c + .06, v0, v0 + n * 2.5)
    g = F[10]; g0, g1 = 41.0, 44.8
    for a, b in ((.3, g0), (g1, g.L)): g.box(a, b, H - .02, H + .7, BR, .02, -.28); g.rect(b, a, H, H + .7, BR, -.28)
    # level crossing from the roof to Oesterbrogade, which has climbed to the bridge by now
    out = 4.9; zr = HOEJBRO_Z + .05; q = [(*g.p(g0, 0, -.2)[:2], H + .02), (*g.p(g1, 0, -.2)[:2], H + .02), (*g.p(g1, 0, out)[:2], zr), (*g.p(g0, 0, out)[:2], zr)]; h.slope(q, PAVE)
    h.deck.append(dict(p=[g.p(g0, 0, -.6)[:2], g.p(g1, 0, -.6)[:2], g.p(g1, 0, out)[:2], g.p(g0, 0, out)[:2]], z=[*g.p(g0, 0, 0)[:2], *g.n, H, (zr - H) / out, min(zr, H), max(zr, H)]))
    for s_, o0, o1 in ((g0, 0, out), (g1, 0, out)):
        for r_ in (((g.p(s_, 0, o0)[:2]), (g.p(s_, 0, o1)[:2])), ((g.p(s_, 0, o1)[:2]), (g.p(s_, 0, o0)[:2]))): w_ = h.face(*r_); w_.rect(0, w_.L, 1.5, min(zr, H), CON); [w_.rect(0, w_.L, min(zr, H) + z_, min(zr, H) + z_ + .05, (.4, .42, .44)) for z_ in (.55, 1.0)]
        h.dwall.append(dict(p=[g.p(s_ - .12, 0, .2)[:2], g.p(s_ + .12, 0, .2)[:2], g.p(s_ + .12, 0, o1 - 1.2)[:2], g.p(s_ - .12, 0, o1 - 1.2)[:2]], z=level(H)))
    # ramp: solid at the bottom, then an open concrete deck on two piers; it ends flush with the roof
    P, w = KV_RAMP, 2.9; tr = 31.0; top = lambda t: H * min(1, t / tr); cut = 20.0; end = lambda v: (32.1 + .283 * v) / .96
    seg = [0, 4, 8, 12, 16, cut, 26, tr, None]
    for a, b in zip(seg, seg[1:]):
        bb = lambda v: end(v) if b is None else b; za, zb = top(a), top(b or 99); h.slope([(*P(a, -w), za), (*P(bb(-w), -w), zb), (*P(bb(w), w), zb), (*P(a, w), za)], (.16, .16, .16))
        for sd in (-1, 1):
            e_ = bb(sd * w)
            for o, zl in ((w, 0), (w - .25, 1)):       # outer side, inner side of the parapet
                lo = lambda z: z if zl else (0 if a < cut else z - .9); q = [(*P(a, sd * o), lo(za)), (*P(e_, sd * o), lo(zb)), (*P(e_, sd * o), zb + .95), (*P(a, sd * o), za + .95)]; out_ = (sd > 0) != bool(zl); h.quad([q[1], q[0], q[3], q[2]] if not out_ else q, CON)
            h.slope([(*P(a, sd * w), za + .95), (*P(e_, sd * w), zb + .95), (*P(e_, sd * (w - .25)), zb + .95), (*P(a, sd * (w - .25)), za + .95)], CON)
        if a >= cut: h.slope([(*P(a, -w), za - .9), (*P(bb(-w), -w), zb - .9), (*P(bb(w), w), zb - .9), (*P(a, w), za - .9)], (.2, .2, .19))
    h.face(P(cut, -w), P(cut, w)).rect(0, 1, 0, top(cut), CON, rel=True); h.face(P(cut, w), P(cut, -w)).rect(0, 1, 0, top(cut), CON, rel=True)
    o_, e_ = P(0, 0), P(1, 0); plane = [*o_, e_[0] - o_[0], e_[1] - o_[1], 0, H / tr, 0, H]
    h.deck.append(dict(p=[P(-.5, -w), P(end(-w) + .8, -w), P(end(w) + .8, w), P(-.5, w)], z=plane))
    for sd in (-1, 1): h.dwall.append(dict(p=[P(.1, sd * (w + .1)), P(end(sd * w), sd * (w + .1)), P(end(sd * w), sd * (w - .3)), P(.1, sd * (w - .3))], z=plane))
    ramp = [P(2.5, -w), P(cut, -w), P(cut, w), P(2.5, w)]; h.extra = [Polygon(ramp)]
    for v in (-2.2, 2.2): c = P(29, v); q = [(c[0] - .3, c[1] - .3), (c[0] + .3, c[1] - .3), (c[0] + .3, c[1] + .3), (c[0] - .3, c[1] + .3)]; h.block(q, 0, top(29) - .5, CON); h.extra.append(Polygon(q))
    hq = [P(5, -w - .9), P(cut, -w - .9), P(cut, -w - .05), P(5, -w - .05)]; h.block(hq, 0, 2.2, (.055, .085, .025))
    # red totem at the car park entrance
    c = (399.0, -308.0); t = frame(c, (.8, .6)); q = [t(-.7, -.2), t(.7, -.2), t(.7, .2), t(-.7, .2)]; h.block(q, 0, 6.6, (.62, .03, .05)); h.extra.append(Polygon(q))
    for a, b in ((t(-.7, .2), t(.7, .2)), (t(.7, -.2), t(-.7, -.2))): g = h.face(a, b); g.label(.7, 4.1, 1.15, 4.2, .02, 'Kvickly', '#ffffff', '', 1)
    h.foot = hull(Polygon(ring), Polygon(arc)); h.door = F[9].p(14.5, 0, 5)[:2]; h.pois = [('Kvickly', 'mad', 'supermarket')]; return h

def shelter(wid):
    """small footprint in a supermarket car park = arched shelter for the trolleys. Seen in Street View at Kvickly; assumed at the two Netto shops."""
    def make(foot):
        h = House(wid, 'indkoebsvogne'); o = list(foot.minimum_rotated_rectangle.exterior.coords); i = 0 if math.dist(o[0], o[1]) >= math.dist(o[1], o[2]) else 1; a, b, c = o[i], o[i + 1], o[i + 2]; L = math.dist(a, b); P = frame(a, ((b[0] - a[0]) / L, (b[1] - a[1]) / L)); W = math.dist(b, c)
        if Polygon([P(0, 0), P(L, 0), P(L, W)]).distance(foot.centroid) > .5: P0 = P; P = lambda u, v: P0(u, -v)
        n = 8; pr = [(W * (1 - math.cos(math.pi * k / n)) / 2, .9 + 1.4 * math.sin(math.pi * k / n)) for k in range(n + 1)]; pr = [(0, 0)] + pr + [(W, 0)]; ST, GL = (.45, .47, .48), (.33, .37, .37)
        for (v0, z0), (v1, z1) in zip(pr, pr[1:]):
            q = [(*P(0, v0), z0), (*P(L, v0), z0), (*P(L, v1), z1), (*P(0, v1), z1)]; h.quad(q, GL); h.quad(q[::-1], GL)
            for u in (0, L / 3, 2 * L / 3, L - .08): q = [(*P(u, v0), z0 + .02), (*P(u + .08, v0), z0 + .02), (*P(u + .08, v1), z1 + .02), (*P(u, v1), z1 + .02)]; h.quad(q, ST); h.quad(q[::-1], ST)
        for k in range(4):                              # rows of trolleys
            u = .5 + k * .75
            for v in (W * .28, W * .72): q = [P(u, v - .25), P(u + .6, v - .25), P(u + .6, v + .25), P(u, v + .25)]; h.block(q, .35, .95, (.30, .31, .32))
        h.foot = foot; h.door = P(-1, W / 2); return h
    return make

BUILD = {615805772: duomo, 454207218: pakhus, 429567297: kvickly, **{i: shelter(i) for i in (615804678, 615804577, 614430634)}}
OFFGROUND = {372211979, 372211980, 372211981, 372211983, 405146700, 497282110}   # Kvickly's roof car park, its ramp and a footbridge: not at street level, so they are not drawn as roads through the shop
_L = math.dist(S0, SW); _P = frame(S0, ((SW[0] - S0[0]) / _L, (SW[1] - S0[1]) / _L))
FORECOURT = [Polygon([KV_RAMP(-9, -4), KV_RAMP(4, -3.4), KV_RAMP(4, 3.4), KV_RAMP(-9, 4)]), Polygon([(383, -349), (388, -372), (400, -362), (408, -343), (416, -349), (436, -318), (441, -321), (444, -316), (436, -300), (424, -306), (405, -330)]),
             Polygon([_P(-24, 6), _P(-24, -13), _P(62, -13), _P(62, 2)])]          # asphalt in front of both houses (the map data has none, so it was drawn as lawn)
CARS = [(*_P(s, -7.9), s) for s in [2 + 2.75 * i for i in range(20)]]               # marked bays along the block
CAR_DIR = math.atan2(_P(0, 1)[0] - _P(0, 0)[0], _P(0, 1)[1] - _P(0, 0)[1])

# ---- the railway between the sugar factory and Soevej (Street View + aerial photo 2025): bare gravel, a grey steel screen beside the cycle path along Brovejen, brown masts, and hedges behind the gardens on Soevej
YARD = Polygon([(431, -452), (447, -414), (498.8, -335), (530.9, -286), (551.6, -247), (566, -220), (590, -190), (687, -155), (660, -195), (624, -248), (593, -282), (567, -315), (527, -359), (491, -413), (470, -455), (408, -545), (372, -607), (350, -660), (344, -655), (368, -560), (405, -500)])
SOEVEJ_HEDGE = [(495, -408), (527, -361), (567, -317), (593, -284), (624, -250), (654, -205)]
def side(line, d):                                     # parallel line, d metres to the right
    l = LineString(line).offset_curve(-d); return list(l.coords)
def railway(ways, keepout):
    """ways(id) -> points. Returns loose objects: a House per stretch, with walls that only count at ground level"""
    res = []; zero = [0, 0, 0, 0, 0, 0, 0, 0]
    def piece(name, a): h = House(0, name); h.foot = Polygon([(a[0], a[1]), (a[0] + 1, a[1]), (a[0], a[1] + 1)]); h.dwall = []; res.append(h); return h
    def strip(name, line, th, z1, bands):
        for a, b in zip(line, line[1:]):
            L = math.dist(a, b)
            if L < .3: continue
            n = max(1, round(L / 30))
            for k in range(n):
                p = lambda f: (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); c, d = p(k / n), p((k + 1) / n); f = frame(c, ((b[0] - a[0]) / L, (b[1] - a[1]) / L)); l = L / n; q = [f(0, -th / 2), f(l, -th / 2), f(l, th / 2), f(0, th / 2)]
                h = piece(name, c); m = len(bands)
                for j, col in enumerate(bands): h.block(q, z1 * j / m, z1 * (j + 1) / m, col)
                h.dwall.append(dict(p=[f(-.1, -max(th, .5) / 2), f(l + .1, -max(th, .5) / 2), f(l + .1, max(th, .5) / 2), f(-.1, max(th, .5) / 2)], z=zero))
    cyc = [p for p in ways(39463989) if p[1] > -442 and p[0] > 429]; cyc = cyc + [p for p in ways(465426211)[1:] if p[1] < -221]
    strip('stoejskaerm', side(cyc, 2.4), .16, 1.5, [(.30, .325, .34), (.20, .22, .235), (.33, .355, .37), (.21, .23, .245), (.34, .365, .38)])
    strip('haek', SOEVEJ_HEDGE, 1.3, 2.3, [(.05, .08, .028), (.06, .095, .032)])
    RUST = (.15, .08, .05)
    for wid, d in ((205770095, 2.9), (941495895, 2.9)):
        ln = LineString(ways(wid)); s = 12
        while s < ln.length - 5:
            p, q = ln.interpolate(s), ln.interpolate(s + 1); u = (q.x - p.x, q.y - p.y); f = frame((p.x, p.y), u); c = Point(f(0, d))
            if -600 < c.y < -225 and not keepout.contains(c):
                h = piece('koereledningsmast', (c.x, c.y)); h.block([f(-.15, d - .15), f(.15, d - .15), f(.15, d + .15), f(-.15, d + .15)], 0, 7.6, RUST); h.block([f(-.05, 0), f(.05, 0), f(.05, d - .15), f(-.05, d - .15)], 6.1, 6.2, RUST)
                h.dwall.append(dict(p=[f(-.25, d - .25), f(.25, d - .25), f(.25, d + .25), f(-.25, d + .25)], z=zero))
            s += 42
    return res
