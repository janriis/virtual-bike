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
    def quad(s, pts, c, roof=False):
        if len(pts) == 3: pts = [*pts, pts[-1]]        # a triangle repeats its last corner: the page reads four
        (s.roof if roof else s.wall).append((pts, s.col(c)))
    def slope(s, pts, c):                              # roof surface: always wound so that it faces up
        (ax, ay, _), (bx, by, _), (cx, cy, _) = pts[0], pts[1], pts[2]
        if (bx - ax) * (cy - ay) - (by - ay) * (cx - ax) < 0: pts = pts[::-1]
        if len(pts) == 4 and tuple(pts[0]) == tuple(pts[1]): pts = pts[2:] + pts[:2]          # a triangle with its first corner doubled has no light on it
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
    h = House(454207218, 'pakhus'); BR, OC, RF, DR = (.190, .078, .050), (.60, .405, .155), (.47, .12, .05), (.17, .19, .21)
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
        st.rect(m - 1.0, m + 1.0, .9, 4.4, (.50, .325, .115), .92); st.box(m - 1.1, m + 1.1, .78, .9, (.66, .46, .19), 1.0, .88)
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
    hedge = []; [f.rect(0, f.L, 0, .55, (.055, .05, .048), .035) for f in (st, se, nw, bk)]; X = lambda w: L - w                 # the steps lie between the two long hedges
    for k in range(5): q = [P(24.9, -3.3 + .32 * k), P(28.4, -3.3 + .32 * k), P(28.4, -1.7), P(24.9, -1.7)]; h.block(q, 0, .16 * (k + 1), (.42, .41, .385), (.45, .44, .415))
    for w in (19.4, 33.9): st.rect(X(w) - .62, X(w) + .62, .55, 4.5, WHITE, .05); [st.rect(X(w) + x, X(w) + x + .48, z, z + 1.0, GLASS, .07) for x in (-.54, .06) for z in (1.1, 2.25, 3.4)]
    for a_, b_ in ((.5, 24.8), (28.5, L)): q = [P(a_, -3.1), P(b_, -3.1), P(b_, -2.1), P(a_, -2.1)]; h.block(q, 0, .8, (.055, .085, .025)); hedge.append(Polygon(q))
    h.foot = hull(foot, Polygon([P(0, 0), P(L, 0), P(L, D), P(0, D)]), *[Polygon([P(L - a_, 0), P(L - b_, 0), P(L - b_, -.9), P(L - a_, -.9)]) for a_, b_ in tow]); h.extra = hedge
    h.trees = []; return h                         # the clipped hornbeams, the tubs and the flagpole stand in fejoe.py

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
    F[1].label(66.6, 6.0, 3.9, 1.05, .12, 'Kvickly', '#f4f4f2')             # towards Brovejen, at the far end (the wall itself gets its brick in brovejen.py)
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

def station(foot):
    """Nykoebing F Station (1960s, yellow brick): three-storey wing along the tracks with a white concrete grid towards the square, a two-storey wing along Vesterskovvej with slate-grey posts and white panels, flat roofs with a deep
    dark eave, a glazed gangway on red posts at the south gable and the long canopy with red posts by the buses. Street View Oct 2025 + aerial photo + Jan's own older photo of the front.
    Guessed: the side facing the tracks, bay counts within one or two, heights, and the exact places of the fountain, flagpole and bus shelters. Posters and logos are left out."""
    h = House(102471665, 'Station'); r = random.Random(3); lv = lambda z: [0, 0, 0, 0, z, 0, z, z]; h.dwall = []; h.extra = []
    YB, CONC, PEB, EAVE, SLATE, BLK_, PANEL = (.40, .29, .14), (.52, .51, .47), (.17, .155, .13), (.045, .045, .05), (.065, .09, .105), (.02, .022, .026), (.62, .62, .60)
    SKY, SKY2, NAVY, RED = (.30, .36, .41), (.20, .255, .30), (.03, .055, .12), (.60, .03, .025)
    A, B, C, D = (661.2, -41.0), (629.7, -92.8), (643.3, -101.0), (674.7, -49.3); H = 10.6          # three-storey wing: square side A -> B, south gable B -> C, tracks C -> D
    f, g, e, n = h.face(A, B), h.face(B, C), h.face(C, D), h.face(D, A)
    def roof(ring, z, o, eave=.9):                      # flat roof with a deep overhang, dark edge and underside
        q = list(Polygon(ring).buffer(eave, join_style=2).exterior.coords)[:-1]; h.block(q, z, z + .38, EAVE, (.075, .078, .085)); q = q if Polygon(q).exterior.is_ccw else q[::-1]; h.quad([(*p_, z) for p_ in q[::-1]], EAVE)
    for k in (f, g, e, n): k.rect(0, k.L, 0, H, YB)
    roof([A, B, C, D], H, 0)
    g0, nb = 20.4, 26; bw = (f.L - 1.0 - g0) / nb; LEV = [(.12, 3.15), (3.85, 6.55), (7.25, 9.95)]
    f.rect(g0, f.L - 1.0, 0, H, BLK_, .03)
    for i in range(nb):
        s0 = g0 + i * bw + .16; s1 = g0 + (i + 1) * bw - .04
        for j, (z0, z1) in enumerate(LEV):
            m = z0 + (.0 if j == 0 else .36 * (z1 - z0)); c_ = (SKY if r.random() < .6 else SKY2) if j else (.07, .085, .095)
            if j: f.rect(s0, s1, z0 + .08, m - .03, NAVY, .07)
            f.rect(s0, s1, m + (.35 if j == 0 else .03), z1 - .3, c_, .07)
    for z0, z1 in ((3.15, 3.85), (6.55, 7.25)):
        f.rect(g0, f.L - 1.0, z0, z1, PEB, .09); [f.box(g0, f.L - 1.0, q_, q_ + .12, CONC, .17) for q_ in (z0 - .04, z1 - .08)]
    f.box(g0, f.L - 1.0, 9.95, 10.1, CONC, .17); [f.box(g0 + i * bw - .02, g0 + i * bw + .14, 0, 10.1, CONC, .22) for i in range(nb + 1)]
    f.window(18.3, 7.9, 9.3, 1.5, 1, 1, BLK_)
    ds = g0 + 7.6 * bw; f.box(ds - 2.8, ds + 3.4, 2.95, 3.15, (.30, .29, .27), 2.6); f.rect(ds - 1.4, ds + 1.6, 0, 2.75, (.10, .085, .07), .1); [f.rect(ds - 1.3 + k * .74, ds - .66 + k * .74, .1, 2.6, (.09, .11, .12), .13) for k in range(4)]
    for k in (1, 3): f.label(g0 + (k + .55) * bw, 2.1, 1.25, .42, .12, '7-Eleven', '#ffffff', '#0b6b3a')
    # south gable: two windows, DSB and the clock over a glazed gangway that carries on along the platform
    for s_ in (3.4, 6.3): g.window(s_, 7.75, 9.6, 1.55, 1, 1, BLK_)
    g.label(10.3, 8.75, 1.5, .62, .06, 'DSB', '#25231f')
    for a_ in range(12):
        t_ = a_ * math.pi / 6; x_, z_ = 13.0 + .62 * math.sin(t_), 8.75 + .62 * math.cos(t_); g.rect(x_ - .06, x_ + .06, z_ - .06, z_ + .06, BLK_, .05)
    g.rect(12.96, 13.04, 8.7, 9.15, BLK_, .06); g.rect(12.7, 13.0, 8.7, 8.78, BLK_, .06)
    for s_, w_ in ((2.6, 1.0), (6.2, 1.0), (10.6, 1.8)): g.rect(s_ - w_ / 2, s_ + w_ / 2, 0, 2.3, BLK_, .04)
    q = [g.p(s_, 0, o_)[:2] for s_, o_ in ((.1, .02), (g.L, .02), (g.L, 4.6), (.1, 4.6))]; h.block(q, 3.35, 3.75, CONC); h.block(q, 3.75, 6.75, BLK_); h.block(list(Polygon(q).buffer(.35, join_style=2).exterior.coords)[:-1], 6.75, 7.0, EAVE)
    Q = Polygon(q).exterior; q = list(Q.coords)[:-1]; q = q if Q.is_ccw else q[::-1]; h.quad([(*p_, 3.35) for p_ in q[::-1]], CONC)
    for i in range(4):
        k = h.face(q[i], q[(i + 1) % 4]); m = max(1, round(k.L / 1.1)); u = k.L / m; [(k.rect(j * u + .07, (j + 1) * u - .07, 4.75, 6.5, SKY2, .03), k.rect(j * u + .07, (j + 1) * u - .07, 3.95, 4.6, (.10, .17, .34), .03)) for j in range(m)]
    def post(c, z1, w=.13, col=RED): q_ = [(c[0] - w, c[1] - w), (c[0] + w, c[1] - w), (c[0] + w, c[1] + w), (c[0] - w, c[1] + w)]; h.block(q_, 0, z1, col); h.dwall.append(dict(p=[(c[0] - .25, c[1] - .25), (c[0] + .25, c[1] - .25), (c[0] + .25, c[1] + .25), (c[0] - .25, c[1] + .25)], z=lv(0)))
    for s_ in (.5, 5.2, 10, 15): post(g.p(s_, 0, 4.2)[:2], 3.35, .06)
    # tracks and north end (guessed)
    for k, c0 in ((e, 1.6), (n, 1.6)):
        m = int((k.L - 1.5) / 2.4); [k.window(c0 + (j + .5) * 2.4 - .4, z0 + .7, z1 - .3, 1.7, 1, 1, BLK_) for j in range(m) for z0, z1 in LEV]
    # two-storey wing
    E_, F_, G_, I_ = (607.0, -27.3), (652.8, -54.8), (660.9, -41.1), (615.2, -13.7); h2 = 6.85; w1, w2, w3 = h.face(E_, F_), h.face(G_, I_), h.face(I_, E_); w1 = h.face(E_, F_)
    for k in (w1, w2, w3): k.rect(0, k.L, 0, h2, YB)
    roof([E_, F_, G_, I_], h2, 0)
    def bays(k, s0, s1, front):
        m = round((s1 - s0) / 1.95); u = (s1 - s0) / m; k.rect(s0, s1, 0, h2, SLATE, .03)
        for j in range(m):
            a_, b_ = s0 + j * u + .13, s0 + (j + 1) * u - .13; bal = front and j % 4 == 2; door = front and j in (12, 13)
            if not door: k.rect(a_, b_, .12, .85, PANEL, .06); k.rect(a_, b_, .93, 2.65, (.06, .07, .07) if front and 4 <= j <= 10 else (.36, .38, .38), .06)
            if bal:
                k.rect(a_ + .1, b_ - .1, 3.85, 6.15, (.10, .125, .145), .06); [k.rect(a_ + q_ * (b_ - a_) / 7 - .015, a_ + q_ * (b_ - a_) / 7 + .015, 3.85, 4.8, BLK_, .14) for q_ in range(8)]; k.rect(a_, b_, 4.78, 4.84, BLK_, .14)
            else: k.rect(a_, b_, 3.85, 4.8, PANEL, .06); k.rect(a_, b_, 4.88, 6.15, SKY if r.random() < .5 else SKY2, .06)
        k.rect(s0, s1, 3.05, 3.7, PEB, .08); [k.box(s0 + j * u - .09, s0 + j * u + .09, 0, h2, SLATE, .2) for j in range(m + 1)]; return u
    u = bays(w1, 0, 45.8, True); bays(w2, 7.5, w2.L, False)
    a_, b_ = 12 * u, 14 * u; w1.box(a_ - 2.6, b_ + 2.6, 2.75, 2.95, (.30, .29, .27), 2.4); w1.rect(a_ + .2, b_ - .2, 0, 2.6, (.09, .10, .10), .1); [w1.rect(a_ + .35 + j * .85, a_ + 1.1 + j * .85, .1, 2.35, (.17, .20, .21), .13) for j in range(4)]
    for j in (7, 8, 9): w1.label((j + .5) * u, 1.85, 1.35, .42, .1, 'CASA ITALIA', '#f3efe2', '#2a1712')
    w1.rect(47.2, 53.3, 0, 3.0, (.018, .018, .02), .05); w1.rect(47.2, 53.3, 3.0, 3.6, BLK_, .06); w1.rect(49.9, 53.3, 3.7, 6.2, PANEL, .06); w1.rect(47.5, 49.7, 3.9, 6.1, (.10, .125, .145), .06)       # link over the passage to Vesterskovvej
    for s_ in (4.0, 8.2, 11.6): w3.window(s_, 4.4, 5.9, 1.2, 1, 1, BLK_)
    pq = lambda s_, o_: w1.p(s_, 0, o_)[:2]; h.block([pq(13, -5), pq(36, -5), pq(36, -10), pq(13, -10)], h2 + .38, h2 + 2.0, (.16, .175, .19), EAVE)
    # canopy by the buses: brick wall, grey roof edge, red posts and beams
    a, b = (641.2, -105.2), (580.6, -202.6); k = h.face(a, b); L = k.L
    for o_, rev in ((.0, 0), (-.25, 1)):
        k_ = k if not rev else h.face(b, a); k_.rect(0, L, 0, 2.75, YB, o_ if not rev else .25)
    for j in range(int(L / 13)): k.rect(4 + j * 13, 5.5 + j * 13, 0, 2.5, (.05, .03, .025), .03)
    n_ = 8
    for j in range(n_):
        s0, s1 = j * L / n_, (j + 1) * L / n_; q = [k.p(s0, 0, 4.4)[:2], k.p(s1, 0, 4.4)[:2], k.p(s1, 0, -1.2)[:2], k.p(s0, 0, -1.2)[:2]]; h.block(q, 3.0, 3.75, (.27, .295, .31), (.17, .18, .19)); Q = Polygon(q).exterior; q = q if Q.is_ccw else q[::-1]; h.quad([(*p_, 3.0) for p_ in q[::-1]], (.12, .12, .125))
        q = [k.p(s0, 0, .15)[:2], k.p(s1, 0, .15)[:2], k.p(s1, 0, -.4)[:2], k.p(s0, 0, -.4)[:2]]; h.dwall.append(dict(p=q, z=lv(0)))
    for j in range(int(L / 7.3) + 1): s_ = .8 + j * 7.3; post(k.p(s_, 0, 3.4)[:2], 3.0, .15); q = [k.p(s_ - .12, 0, 3.4)[:2], k.p(s_ + .12, 0, 3.4)[:2], k.p(s_ + .12, 0, 0)[:2], k.p(s_ - .12, 0, 0)[:2]]; h.block(q, 2.72, 3.0, RED)
    # the square: fountain with the sugar beet, flagpole, two red bus shelters
    c = (624.5, -61.2); R = [(c[0] + 2.9 * math.cos(math.pi * i / 4 + .39), c[1] + 2.9 * math.sin(math.pi * i / 4 + .39)) for i in range(8)]; R2 = [(c[0] + .87 * (x - c[0]), c[1] + .87 * (y - c[1])) for x, y in R]
    for i in range(8): j = (i + 1) % 8; h.block([R[i], R[j], R2[j], R2[i]], 0, .42, (.36, .29, .25))
    h.lid(R2, .28, (.13, .16, .12)); h.block([(c[0] - .8, c[1] - .8), (c[0] + .8, c[1] - .8), (c[0] + .8, c[1] + .8), (c[0] - .8, c[1] + .8)], 0, .62, (.30, .22, .18))
    pr = [(.42, .62), (.66, 1.1), (.80, 1.7), (.82, 2.1), (.62, 2.4), (0, 2.5)]; BEET = [(.40, .31, .20), (.33, .25, .155)]
    for (r0, z0), (r1, z1) in zip(pr, pr[1:]):
        for i in range(12): a0, a1 = i * math.pi / 6, (i + 1) * math.pi / 6; pt = lambda r_, t_, z_: (c[0] + r_ * math.cos(t_), c[1] + r_ * math.sin(t_), z_); h.quad([pt(r0, a0, z0), pt(r0, a1, z0), pt(r1, a1, z1), pt(r1, a0, z1)], BEET[i % 3 == 0])
    h.dwall.append(dict(p=R, z=lv(0))); post((620.4, -83), 13.5, .08, (.75, .75, .74)); post((620.4, -83), 1.4, .17, BLK_)
    for x, y in ((601.9, -78), (608.4, -79)):
        h.block([(x - .75, y - 2), (x + .75, y - 2), (x + .75, y - 1.75), (x - .75, y - 1.75)], 0, 2.7, RED); h.block([(x - .75, y - 1.75), (x - .69, y - 1.75), (x - .69, y + 2), (x - .75, y + 2)], .3, 2.2, SKY2); h.block([(x - .9, y - 1.75), (x + .9, y - 1.75), (x + .9, y + 2.2), (x - .9, y + 2.2)], 2.3, 2.42, (.30, .32, .33)); h.block([(x + .6, y + 1.9), (x + .68, y + 1.9), (x + .68, y + 1.98), (x + .6, y + 1.98)], 0, 2.3, (.3, .3, .3))
        h.dwall += [dict(p=[(x - .85, y - 2.1), (x + .85, y - 2.1), (x + .85, y - 1.6), (x - .85, y - 1.6)], z=lv(0)), dict(p=[(x - .9, y - 1.75), (x - .55, y - 1.75), (x - .55, y + 2), (x - .9, y + 2)], z=lv(0))]
    h.trees = [(622.6, -70.5, .62), (625.3, -68.6, .62), (621.4, -76.5, .62)]; h.foot = foot; h.door = f.p(ds, 0, 3)[:2]; h.pois = [('Nykøbing F Station', 'transport', 'station')]; return h

STATION_SQ = [(Polygon([(590.5, -101), (590, -50), (596, -34), (606, -27), (653, -54.5), (629.5, -93), (643, -102), (580, -203), (575, -200), (600, -146), (590.5, -120)]), (70, 70, 73)),        # asphalt all over, then paving and the cobbled island
              (Polygon([(605, -28.5), (601.5, -34), (646, -60.5), (624.5, -95), (577, -205), (581, -203), (643, -102), (629.7, -92.8), (652.8, -54.8), (607, -27.3)]), (128, 121, 113)),
              (Polygon([(617.6, -54), (624, -55), (631, -60), (631, -63), (622.8, -78), (620.4, -88), (617.6, -87)]), (112, 106, 98)),
              (Polygon([(607, -87), (609.6, -87), (609.6, -55), (607, -57)]), (128, 121, 113)), (Polygon([(601, -87), (603.1, -87), (602.8, -53), (600.4, -55.5)]), (128, 121, 113))]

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

def folketidende(foot):
    """Lolland-Falsters Folketidende and Radio Sydhavsoeerne, Tvaergade 20: three storeys of pale yellow brick with a grid of thin concrete posts, dark bands and wooden slats towards the street, a black glazed porch,
    and pale grey bays, two spiral stairs and a loading platform at the back. Street View Oct 2025 (street, north gable and the yard) + aerial photo. Guessed: the wall towards the southern car park, heights and window sizes."""
    h = House(553474300, 'Folketidende'); h.dwall = []; h.extra = []; lv = [0, 0, 0, 0, 0, 0, 0, 0]; r = random.Random(7)
    YB, CONC, DK, BLK_, BAT, STEEL, PALE = (.52, .43, .255), (.40, .385, .35), (.040, .037, .045), (.017, .018, .021), (.36, .27, .20), (.30, .325, .34), (.47, .48, .50)
    SKY, SKY2 = (.30, .36, .41), (.19, .24, .285); H = 10.7
    N, S, W1, W2, T, V, X, A = (425.1, -123.4), (412.2, -147.3), (421.6, -152.3), (419.3, -156.6), (435.5, -165.3), (442.7, -151.9), (425.7, -142.8), (433.6, -128.0)
    ring = [N, S, W1, W2, T, V, X, A]; F = [h.face(ring[i], ring[(i + 1) % 8]) for i in range(8)]; st, s1, s2, so, ea, yn, ye, ng = F
    for f in F: f.rect(0, f.L, 0, H, YB); f.rect(0, f.L, 0, .75, BLK_, .03); f.box(0, f.L, H - .16, H + .1, DK, .08)
    h.lid(ring, H, (.33, .33, .32), True); LEV = [(1.1, 3.8), (4.55, 6.85), (7.55, 9.85)]
    def grid(f, a, b, rows, skip=()):                   # rows from the ground up: w = window, s = window with a low opening pane, b = wooden slats
        n = len(rows[0]); u = (b - a) / n; f.rect(a, b, .02, H - .16, DK, .04)
        for (z0, z1), row in zip(LEV, rows):
            for i, c in enumerate(row):
                s0, s1_ = a + i * u + .09, a + (i + 1) * u - .09
                if c == '-': continue
                if c == 'b':
                    f.rect(s0, s1_, z0 - .15, z1 + .1, BLK_, .06); m = 9; w = (s1_ - s0) / m; [f.rect(s0 + k * w, s0 + (k + .62) * w, z0 - .2, z1 + .15, BAT, .14) for k in range(m)]; continue
                g = SKY if r.random() < .55 else SKY2; f.rect(s0, s1_, z0, z1, BLK_, .06)
                if c == 's': m = z0 + .4 * (z1 - z0); f.rect(s0 + .06, s1_ - .06, z0 + .06, m - .04, g, .08); f.rect(s0 + .06, s1_ - .06, m + .04, z1 - .06, g, .08)
                else: f.rect(s0 + .06, s1_ - .06, z0 + .06, z1 - .06, g, .08)
        for i in range(n + 1): f.box(a + i * u - .07, a + i * u + .07, .25, H - .2, CONC, .26)
        return u
    grid(st, 5.8, 15.5, ['bww-----', 'wsbwwsbw', 'bwwsbwws']); u = grid(st, 16.3, 26.3, ['--bwwwwb', 'bwswwsbw', 'wbswwsww'])
    for i in (2, 3, 4, 5): st.label(16.3 + (i + .5) * u, 4.72, 1.0, .2, .1, 'Radio Sydhavsøerne', '#2b56a8')
    st.label(3.0, 9.0, 4.9, .95, .12, 'FOLKETIDENDE', '#4d5a72'); st.window(4.3, 1.2, 2.7, 1.9, 2, 1, BLK_); st.box(5.68, 5.8, 0, H, STEEL, .16)
    grid(ng, 4.35, 9.25, ['wwwb', 'bsbw', 'wswb']); ng.window(1.9, 1.3, 2.7, 1.0, 1, 1, BLK_)
    # the porch: a black drum, a glass door, a glazed front and a zinc edge
    P = lambda s, o: st.p(s, 0, o)[:2]; dr = [(9.7, 0)] + [(9.7 + 2.3 * (1 - math.cos(t)), 2.1 * math.sin(t)) for t in (.35, .75, 1.15, math.pi / 2)]; D = [P(*q) for q in dr]
    for a, b in zip(D, D[1:]): h.face(a, b).rect(0, 1, 0, 3.6, DK, rel=True)
    f = h.face(P(12, 2.1), P(18.6, 2.1)); g = h.face(P(18.6, 2.1), P(18.6, 0)); f.rect(0, f.L, 0, 3.6, BLK_); g.rect(0, g.L, 0, 3.6, BLK_)
    f.rect(.08, .95, .1, 2.75, (.16, .19, .20), .03); f.rect(.08, .95, 2.85, 3.5, SKY2, .03); f.label(.52, 3.15, .5, .4, .06, '20', '#e8e8e4'); f.box(.82, .86, .9, 2.0, STEEL, .1, .04)
    for k in range(5): a = 1.08 + k * 1.1; f.rect(a, a + 1.02, .8, 2.75, (.20, .235, .255) if k % 2 else (.15, .18, .20), .03); f.rect(a, a + 1.02, 2.85, 3.5, SKY2, .03)
    for k in range(2): g.rect(.1 + k * 1.0, 1.02 + k * 1.0, .8, 3.5, SKY2, .03)
    c = h.face(P(11.35, 1.95), P(12, 2.1)); c.label(c.L / 2, 2.15, .55, .13, .04, 'FOLKETIDENDE', '#e8e8e4'); c.label(c.L / 2, 1.9, .55, .11, .04, 'KUNDECENTRET', '#e8e8e4')
    q = [P(8.6, 0), P(8.6, .9), P(10.9, 2.5), P(18.95, 2.5), P(18.95, 0)]; Q = q if Polygon(q).exterior.is_ccw else q[::-1]
    for a, b in zip(Q, Q[1:] + Q[:1]): h.face(a, b).rect(0, 1, 3.55, 3.95, STEEL, rel=True)
    h.lid(q, 3.95, (.20, .215, .225)); h.lid(q, 3.56, DK)
    # the yard: brick with a few windows, a pale strip in the corner, doors to the spiral stairs, pale bays
    def pale(f, a, b, n, low=1.45):
        u = (b - a) / n; f.rect(a, b, .75, H - .16, PALE, .04)
        for i in range(n):
            for z0, z1 in ((low, 3.6), (5.0, 6.75), (8.0, 9.6)): s0, s_ = a + i * u + .1, a + (i + 1) * u - .1; f.rect(s0, s_, z0, z1, BLK_, .06); f.rect(s0 + .06, s_ - .06, z0 + .06, z1 - .06, SKY if r.random() < .4 else SKY2, .08)
        for i in range(n + 1): f.box(a + i * u - .06, a + i * u + .06, .1, H - .2, CONC, .24)
    pale(yn, 8.6, yn.L - .1, 9); yn.window(5.4, 1.5, 3.0, 2.2, 2, 1, BLK_)
    pale(ea, 1.0, 13.9, 12, 1.9); pale(so, 5.2, 13.2, 7)
    ye.rect(1.5, 2.3, .75, H - .16, PALE, .04); [ye.rect(1.55, 2.25, z, z + 1.0, BLK_, .07) for z in (1.9, 5.0, 8.1)]
    for a, z0, z1, w in ((6.3, 1.5, 3.0, 2.2), (6.0, 5.0, 6.2, 1.9), (9.4, 1.5, 3.3, 2.9), (9.2, 5.0, 6.6, 2.6)): ye.window(a, z0, z1, w, 2, 1, BLK_)
    ye.rect(12.2, 14.2, .75, H - .16, PALE, .04); ye.window(13.2, 1.5, 3.5, 1.9, 1, 1, BLK_)
    def post(c, w, z0, z1, col): h.block([(c[0] + a * w, c[1] + b * w) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], z0, z1, col)
    def spiral(f, s, d):                                # door d, stair pole at s, both along the wall
        c = f.p(s, 0, 1.75)[:2]; post(c, .07, 0, 9.3, STEEL); n = 38
        for z in (4.1, 7.3):
            f.rect(d - .5, d + .5, z + .08, z + 2.3, BLK_, .06); f.rect(d - .4, d + .4, z + .2, z + 2.2, SKY2, .09); a, b = min(d - .6, s), max(d + .6, s)
            f.box(a, b, z - .1, z, STEEL, 1.1); f.box(a, b, z + .95, z + 1.0, STEEL, 1.1, 1.06); m = max(2, round((b - a) / .3)); [f.box(a + k * (b - a) / m - .012, a + k * (b - a) / m + .012, z, z + .95, STEEL, 1.1, 1.07) for k in range(m + 1)]
        for k in range(n):
            t, t1 = k * .36, (k + 1) * .36; z = (k + 1) * 7.3 / n; p = lambda q_, r_: (c[0] + r_ * math.cos(q_), c[1] + r_ * math.sin(q_))
            tr = [p(t, .08), p(t, .9), p(t1, .9), p(t1, .08)]; h.block(tr, z - .05, z, STEEL); a, b = p(t, .9), p(t1, .9)
            h.quad([(*a, z + .85), (*b, z + 1.04), (*b, z + 1.09), (*a, z + .9)], STEEL); h.quad([(*b, z + 1.04), (*a, z + .85), (*a, z + .9), (*b, z + 1.09)], STEEL); post(a, .015, z, z + .9, STEEL)
        h.dwall.append(dict(p=[(c[0] + 1 * a, c[1] + 1 * b) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], z=lv))
    spiral(ye, 15.3, 13.2); spiral(yn, 7.5, 9.2)
    # loading platform with a chain rail and steps along the east end
    q = [ea.p(s, 0, o)[:2] for s, o in ((.6, 0), (.6, 1.5), (11.4, 1.5), (11.4, 0))]; h.block(q, 0, 1.2, (.42, .42, .41), (.30, .295, .28)); h.dwall.append(dict(p=[ea.p(s, 0, o)[:2] for s, o in ((.6, 0), (.6, 1.6), (13.4, 1.6), (13.4, 0))], z=lv))
    for k in range(6): h.block([ea.p(s, 0, o)[:2] for s, o in ((11.4 + k * .32, 0), (11.4 + k * .32, 1.4), (11.72 + k * .32, 1.4), (11.72 + k * .32, 0))], 0, 1.0 - k * .17, (.36, .355, .34))
    for k in range(8): post(ea.p(.75 + k * 1.5, 0, 1.4)[:2], .03, 1.2, 2.2, STEEL)
    for z in (1.72, 2.14): ea.box(.75, 11.25, z, z + .035, STEEL, 1.42, 1.385)
    # roof: masts for the radio and a few vents
    for x, y, z in ((430.6, -127.6, 13.6), (427.6, -128.4, 14.2), (428.3, -128.7, 13.4), (427.9, -127.7, 13.7)): post((x, y), .05, H, z, STEEL); post((x, y), .13, z - 1.5, z - .2, (.62, .63, .63))
    for x, y, w in ((424.5, -139, .45), (421, -146, .6), (430.5, -154, .7), (434, -158, .4)): post((x, y), w, H, H + .9, STEEL)
    # beds, bollards and stones towards the street
    for s0, s1_, o in ((1.0, 2.9, 1.5), (3.5, 5.3, 1.5), (19.6, 21.6, 1.4), (23.4, 25.2, 1.2)):
        h.extra.append(Polygon([P(s0, .35), P(s1_, .35), P(s1_, o + .1), P(s0, o + .1)]))
        n = round((s1_ - s0) / .95)
        for i in range(n):                              # shrubs: rounded lumps of two greens
            c_, R_, ht = P(s0 + (i + .5) * (s1_ - s0) / n, .35 + o / 2), .62 + .12 * r.random(), 1.15 + .4 * r.random(); pr = [(.35, .1), (1, .45), (.95, .75), (.6, .97), (0, 1)]
            for (r0, z0), (r1, z1) in zip(pr, pr[1:]):
                for k in range(8): a0, a1 = k * math.pi / 4, (k + 1) * math.pi / 4; pt = lambda q_, t_, z_: (c_[0] + q_ * R_ * math.cos(t_), c_[1] + q_ * R_ * math.sin(t_), z_ * ht); h.quad([pt(r0, a0, z0), pt(r0, a1, z0), pt(r1, a1, z1), pt(r1, a0, z1)], ((.055, .085, .025), (.085, .115, .035), (.04, .065, .02))[(k * 5 + i) % 3])
    for s, o in ((.6, 2.4), (3.2, 2.45), (5.7, 2.45), (9.2, 2.6), (19.4, 2.4), (22.4, 2.3), (25.6, 2.3)): c_ = P(s, o); post(c_, .07, 0, .85, BLK_); post(c_, .1, .85, 1.0, BLK_)
    for s in (6.4, 7.2): post(P(s, 1.0), .14, 0, .6, (.33, .33, .32))
    h.foot = Polygon([N, P(8.6, 0)] + [P(*q_) for q_ in dr[1:]] + [P(18.6, 2.1), P(18.6, 0), S, W1, W2, T, V, X, A]); h.door = P(12.5, 3.2)
    h.pois = [('Folketidende', 'kontor', 'newspaper'), ('Radio Sydhavsøerne', 'kontor', 'radio')]; return h
CLAIMED = {('Lolland-Falsters Folketidende A/S', 405, -162), ('Dhaba Indian Kitchen Nykøbing', 62.8, 26.8), ('Restaurant Asia', 338, -102), ('H&M', 352, -102), ('Hua Xin', 222.6, -235.8), ('Kb-smørrebrød', 224.3, -235.3), ('Pomle Nakke på Slotsbryggen', -172, 462)}         # address point lies in the block next door: the name belongs to a house modelled here
_st = lambda s, o: (425.1 - .4742 * s - .8804 * o, -123.4 - .8804 * s + .4742 * o)
FOLKE_SQ = [(Polygon([(433.6, -128), (425.1, -123.4), (421.5, -118.5), (426, -110.5), (436.5, -109), (446, -121), (451, -130), (456.5, -139), (460, -150), (450, -166), (443, -171), (434, -166), (442.7, -151.9), (425.7, -142.8)]), (88, 86, 84)),   # paved yard, soil in the beds, cobbles by the porch
            (Polygon([_st(.4, 0), _st(5.6, 0), _st(5.6, 2.3), _st(.4, 2.3)]), (72, 58, 46)), (Polygon([_st(19, 0), _st(27, 0), _st(27, 2.2), _st(19, 2.2)]), (72, 58, 46)), (Polygon([_st(5.8, 0), _st(19, 0), _st(19, 2.9), _st(5.8, 2.9)]), (118, 113, 106))]
def yard_cars():
    f = Face(None, (425.7, -142.8), (433.6, -128.0)); th = math.atan2(f.n[0], f.n[1]); return [(*f.p(s, 0, 3.1)[:2], th) for s in (3.4, 6.0, 8.6, 11.2)]

def asia(foot):
    """Restaurant Asia and H&M between Nykoebing's car park and the alley: one tall storey of pale grey panels, flat roof, black glazed fronts. The restaurant has the north-west corner, H&M the rest of the front.
    Street View Oct 2025, seen from the car park and from Tvaergade; Jan (2026-12-29): the restaurant runs all the way round the corner. Guessed: how far its glass reaches down the alley, the east and south walls."""
    h = House(615808233, 'Restaurant Asia'); r = random.Random(11); H = 7.4
    WH, JOINT, DK, FR, BLIND, GOLD, DARK = (.56, .575, .59), (.42, .435, .45), (.035, .038, .045), (.022, .028, .032), (.50, .54, .54), (.68, .37, .02), (.028, .032, .034)
    NE, NW, SW, SE = (371.2, -106.6), (337.4, -92.6), (315.5, -144.7), (349.3, -158.7); no, we, so, ea = h.face(NE, NW), h.face(NW, SW), h.face(SW, SE), h.face(SE, NE)
    for f in (no, we, so, ea):
        f.rect(0, f.L, 0, H, WH); f.rect(0, f.L, 0, .18, DK, .03); f.box(0, f.L, H - .12, H + .12, DK, .1)
        for z in (1.45, 2.7, 3.95, 5.2, 6.4): f.rect(0, f.L, z, z + .025, JOINT, .012)
        n = round(f.L / 2.6); [f.rect(i * f.L / n, i * f.L / n + .025, .18, H - .12, JOINT, .012) for i in range(1, n)]
    h.lid([NE, NW, SW, SE], H, (.115, .12, .13), True)
    def glazing(f, xs, kind, door=None):                # floor to 5.15 m, crossbar at 2.45 m
        a, b = xs[0], xs[-1]; f.rect(a, b, .02, 5.2, FR, .04)
        for i, (s0, s1) in enumerate(zip(xs, xs[1:])):
            s0 += .06; s1 -= .06; k = kind[i]
            if k == 'p': f.rect(s0, s1, .3, 2.4, BLIND, .06); f.rect(s0, s1, 2.52, 5.08, (.42, .455, .46), .06); continue          # window covered from inside
            f.rect(s0, s1, 4.05 if k == 'a' else 3.75, 5.08, BLIND if k == 'a' else (.44, .42, .38), .06)
            f.rect(s0, s1, 2.52, 4.05 if k == 'a' else 3.75, DARK if k == 'a' else (.13, .085, .055), .06); f.rect(s0, s1, .22, 2.4, (.05, .048, .042) if k == 'a' else (.17, .125, .09), .06)
            if k == 'a':                                 # the restaurant: warm lamps, wooden lattice and chair backs
                for q in (.25, .7): c = s0 + q * (s1 - s0); f.rect(c - .16, c + .16, 3.15, 3.4, (.95, .62, .25), .075)
                if i != door: f.rect(s0, s1, .22, .5, BLIND, .07); m = 7; [f.rect(s0 + (j + .3) * (s1 - s0) / m, s0 + (j + .55) * (s1 - s0) / m, .5, 1.25, (.30, .17, .07), .075) for j in range(m)]
            else:                                       # H&M: rails with clothes and spotlights
                for q in (.2, .5, .8): c = s0 + q * (s1 - s0); f.rect(c - .06, c + .06, 3.55, 3.68, (1, .92, .75), .075)
                if i != door:
                    m = 9; w = (s1 - s0 - .1) / m; f.rect(s0, s1, 1.72, 1.75, (.5, .5, .5), .085)
                    for j in range(m): f.rect(s0 + .05 + j * w, s0 + .05 + (j + .8) * w, .75 + .15 * r.random(), 1.72, r.choice([(.55, .50, .42), (.07, .08, .10), (.35, .10, .08), (.62, .60, .56), (.12, .17, .24), (.24, .20, .13)]), .075)
            if i == door: m = (s0 + s1) / 2; f.rect(s0, s1, .05, 2.4, (.06, .07, .075), .08); [f.rect(q - .04, q + .04, .05, 2.4, FR, .1) for q in (s0 + .04, m, s1 - .04)]; f.rect(m + .1, m + .14, .8, 1.7, (.6, .6, .6), .12); f.rect(m - .14, m - .1, .8, 1.7, (.6, .6, .6), .12)
        for x in xs: f.box(x - .06, x + .06, .02, 5.2, FR, .13)
        for z in (.05, 2.4, 5.1): f.box(a, b, z, z + .1, FR, .12)
    glazing(no, [.15, 2.2, 4.6, 7.0, 9.4, 11.8, 14.0, 16.2, 18.4, 20.5, 22.6], 'ppppphhhhh', 7)
    glazing(no, [26.5, 28.7, 30.9, 33.0, 35.2, 36.5], 'aaaaa', 2)
    glazing(we, [.1, 2.4, 4.7, 7.0, 9.3, 11.6], 'aaaaa')
    no.rect(24.3, 25.4, .05, 2.45, DK, .05); [no.poly([(c + .17 * math.cos(t * math.pi / 4), 2.95 + .17 * math.sin(t * math.pi / 4)) for t in range(8)], (.16, .165, .17), .05) for c in (24.55, 25.15)]
    no.label(17.3, 3.35, 1.7, .95, .2, 'H&M', '#ff2a20'); no.label(32.0, 6.05, 7.0, .72, .14, 'RESTAURANT ASIA', '#f0a81c'); we.label(5.8, 6.05, 7.0, .72, .14, 'RESTAURANT ASIA', '#f0a81c')
    for f, c in ((no, 27.75), (we, 1.55)): f.poly([(c + .62 * math.cos(t * math.pi / 8), 6.05 + .62 * math.sin(t * math.pi / 8)) for t in range(16)], GOLD, .15); f.poly([(c + .36 * math.cos(t * math.pi / 8), 6.05 + .36 * math.sin(t * math.pi / 8)) for t in range(16)], (.42, .21, .01), .165)
    ea.rect(ea.L - 9.5, ea.L - 5.5, 3.2, 5.6, (.27, .285, .30), .05); [ea.rect(ea.L - 9.5, ea.L - 5.5, 3.3 + k * .3, 3.36 + k * .3, (.18, .19, .20), .06) for k in range(8)]          # louvre
    for f, s in ((ea, 12), (ea, 33), (we, 24), (we, 42)): f.rect(s, s + 1.1, .05, 2.3, DK, .05)
    for x, y, w, z in ((349, -109, .6, 1.0), (355, -118, 1.3, .8), (343, -122, .5, .9), (338, -138, .5, .8)): h.block([(x - w, y - w), (x + w, y - w), (x + w, y + w), (x - w, y + w)], H, H + z, (.20, .21, .22))
    b = no.p(35.6, 0, 1.4)[:2]; h.block([(b[0] - .3, b[1] - .3), (b[0] + .3, b[1] - .3), (b[0] + .3, b[1] + .3), (b[0] - .3, b[1] + .3)], 0, 1.05, (.20, .22, .22))          # litter bin
    h.foot = foot; h.door = no.p(32, 0, 2)[:2]; h.pois = [('Restaurant Asia', 'mad', 'restaurant', h.door), ('Restaurant Asia', 'mad', 'restaurant', we.p(6, 0, 2)[:2]), ('H&M', 'butik', 'clothes', no.p(17.3, 0, 2)[:2])]; return h
ASIA_SQ = [(Polygon([(371.2, -106.6), (337.4, -92.6), (315.5, -144.7), (308.5, -141.5), (323, -118), (334.4, -89), (337, -83), (374.5, -98.5)]), (126, 119, 110))]        # block paving in front and through the alley

def tent(h, outer, inner, z0, z1, c):                  # tiled roof: slopes from the outline up to a smaller outline, flat on top
    ring = Polygon(outer, [inner]); on = Polygon(inner).exterior
    for t in shapely.constrained_delaunay_triangles(ring).geoms:
        q = [(*p[:2], z1 if on.distance(Point(p[:2])) < 1e-3 else z0) for p in list((t if t.exterior.is_ccw else shapely.reverse(t)).exterior.coords)[:3]]; h.quad(q + q[-1:], c, True)
    h.lid(inner, z1, c, True)
def hip(h, f, s0, s1, o0, o1, z0, z1, ins, c):         # little hipped roof hanging on wall f, between o0 and o1 from the wall
    a = [f.p(s0, z0, o1), f.p(s1, z0, o1), f.p(s1, z0, o0), f.p(s0, z0, o0)]; m = (o0 + o1) / 2; b = [f.p(s0 + ins, z1, m), f.p(s1 - ins, z1, m)]
    h.slope([a[0], a[1], b[1], b[0]], c); h.slope([a[1], a[2], b[1], b[1]], c); h.slope([a[2], a[3], b[0], b[1]], c); h.slope([a[3], a[0], b[0], b[0]], c)
    f.box(s0, s1, z0 - .1, z0 + .02, c, o1, o0)

def huaxin(foot):
    """Hua Xin off Nygade: the shop (Hua Xin Multi House) with dark frames and big glass fronts towards the forecourt, a long white hall along the car park, and the restaurant's entrance at the far end under a green pagoda roof.
    Street View Sep 2025 from Nygade; the car park itself is only covered in 2019, so that picture was used for the layout alone. Jan (2026-12-29): the restaurant lies at the end of the car park with the shop to its right.
    Guessed: the side towards the abbey church, heights, the windows by the terrace and what stands on the shelves."""
    h = House(615808193, 'Hua Xin'); r = random.Random(8); H, HW = 5.1, 5.9; h.extra = []
    GR, FR, WH, ROOF, GREEN, RED, PLINTH = (.085, .09, .105), (.02, .022, .027), (.66, .67, .67), (.36, .37, .38), (.02, .17, .075), (.42, .025, .02), (.30, .31, .32)
    C0, N1, E0, E1 = (201.9, -235.7), (190.6, -225.5), (175.0, -267.7), (179.7, -271.6); no, dr, en = h.face(C0, N1), h.face(E0, C0), h.face(E1, E0); D = 8.0; gl = dr.L - D
    b0 = dr.p(gl, 0)[:2]; b1 = (b0[0] + N1[0] - C0[0], b0[1] + N1[1] - C0[1])
    # white hall: every wall of the outline that is not the shop or the old shed
    rg = list(Polygon(foot.exterior).exterior.coords)[:-1]; rg = rg if foot.exterior.is_ccw else rg[::-1]; shop = Polygon([C0, N1, b1, b0]); shed = Polygon([(187.8, -218.2), (193.1, -222.4), (188.7, -228.2), (183.2, -223.8)])
    hall = foot.difference(unary_union([shop.buffer(.3, join_style=2), shed.buffer(.05, join_style=2)])).buffer(-.2, join_style=2).buffer(.2, join_style=2); hall = max(hall.geoms, key=lambda g: g.area) if hasattr(hall, 'geoms') else hall; hall = hall.simplify(.12)
    hr = list(hall.exterior.coords)[:-1]; hr = hr if hall.exterior.is_ccw else hr[::-1]
    for a, b in zip(hr, hr[1:] + hr[:1]):
        f = h.face(a, b)
        if f.L > .2: f.rect(0, f.L, 0, HW, WH); f.rect(0, f.L, 0, .35, PLINTH, .02); f.box(0, f.L, HW - .06, HW + .1, (.30, .31, .32), .08)
    h.lid(hr, HW, ROOF, True)
    # the shop: grey panels, glass from the ground to 4.1 m
    for f in (no, h.face(b0, C0), h.face(N1, b1), h.face(b1, b0)): f.rect(0, f.L, 0, H, GR); f.box(0, f.L, H - .05, H + .1, (.13, .135, .15), .07)
    h.lid([C0, N1, b1, b0], H, (.16, .165, .17), True)
    m = no.L / 2; back = 7.5
    no.poly([(1.6, H), (no.L - 1.2, H), (m + .2, H + 1.35)], WH, -back)          # low white gable of the hall behind
    for sd in (0, 1): e = 1.6 if not sd else no.L - 1.2; h.slope([no.p(e, H, -back), no.p(m + .2, H + 1.35, -back), no.p(m + .2, H + 1.35, -back - 14), no.p(e, H, -back - 14)], ROOF)
    SH = [(.24, .10, .07), (.30, .25, .12), (.36, .36, .33), (.12, .17, .22), (.13, .19, .11), (.28, .19, .11), (.40, .39, .36)]
    def glazing(f, xs, door=None, posters=()):
        a, b = xs[0], xs[-1]; f.rect(a, b, .02, 4.15, FR, .03)
        for i, (s0, s1) in enumerate(zip(xs, xs[1:])):
            s0 += .05; s1 -= .05; f.rect(s0, s1, 3.35, 4.08, (.075, .095, .11), .05); f.rect(s0, s1, 2.42, 3.27, (.055, .07, .08), .05); f.rect(s0, s1, .12, 2.34, (.04, .045, .05), .05)
            if i == door: c = (s0 + s1) / 2; f.rect(s0, s1, .05, 2.34, (.028, .032, .038), .06); [f.rect(q - .035, q + .035, .05, 2.34, (.09, .095, .10), .08) for q in (s0 + .04, c, s1 - .04)]; [f.rect(c + d - .02, c + d + .02, .8, 1.6, (.5, .5, .5), .1) for d in (-.14, .14)]; continue
            for k in range(3):                          # goods on shelves behind the glass
                z = .95 + k * .47; x = s0 + .08; f.rect(s0, s1, z - .04, z, (.30, .30, .29), .06)
                while x < s1 - .2: w = .18 + .3 * r.random(); f.rect(x, min(x + w, s1 - .04), z, z + .18 + .16 * r.random(), r.choice(SH), .06); x += w + .03
            if i in posters: f.rect(s0 + .06, s1 - .06, .12, .95, (.60, .61, .62), .075); f.rect(s0 + .14, s1 - .14, .2, .87, r.choice([(.04, .08, .22), (.16, .20, .24), (.05, .06, .09)]), .085)
        for x in xs: f.box(x - .05, x + .05, .02, 4.15, FR, .1)
        for z in (.04, 2.34, 3.27, 4.08): f.box(a, b, z, z + .08, FR, .09)
    glazing(no, [.9, 2.3, 3.7, 5.2, 6.7, 8.7, 10.1, 11.5, 12.9, 14.4], 4, (0, 1, 2, 3)); glazing(dr, [gl + .2, gl + 2.1, gl + 4.0, gl + 5.9, gl + 7.3], None, (0, 1, 2, 3))
    BL = (.018, .018, .02)
    for c, w, t in ((4.0, 3.6, 'KINESISK RESTAURANT'), (12.0, 2.9, 'MULTI HOUSE')): no.box(c - w / 2, c + w / 2, 4.0, 5.0, BL, .16); no.label(c, 4.68, w * .74, .5, .18, 'HUA XIN', '#f2f2f0'); no.label(c, 4.23, w * .86, .28, .18, t, '#f2f2f0')
    no.box(6.6, 8.8, 2.5, 3.4, RED, .16); no.label(7.7, 3.12, 1.8, .42, .18, 'HUA XIN', '#ffffff'); no.label(7.7, 2.72, 1.8, .24, .18, 'MULTI HOUSE', '#ffffff')
    # the long wall by the car park: staff door with a small ramp, downpipe, windows by the terrace
    dr.window(gl - 3.2, 3.4, 4.7, .9, 1, 1, (.45, .46, .46)); dr.box(gl - 6.4, gl - 6.2, .1, 4.2, (.42, .43, .43), .2); dr.rect(gl - 9.6, gl - 8.4, .1, 2.5, (.10, .11, .12), .05); dr.rect(gl - 9.5, gl - 8.5, .2, 2.4, GLASS, .07); dr.box(gl - 10.2, gl - 7.6, 0, .14, (.36, .35, .33), 1.3)
    for s in (5.0, 8.2, 11.4): dr.window(s, .7, 2.4, 2.2, 2, 1, (.60, .61, .61)); [dr.poly([(s + d + .16 * math.cos(k * math.pi / 4), 1.9 + .19 * math.sin(k * math.pi / 4)) for k in range(8)], (.55, .03, .02), .085) for d in (-.55, .55)]
    dr.box(2.6, 13.0, 2.75, 2.9, (.40, .41, .42), .5)
    # entrance at the far end: pagoda roof on dragon columns, glass doors, stone lions, plants; the pale lean-to beside it
    en.box(3.9, en.L, 0, 2.9, WH, 2.2); en.window(4.6, .8, 2.4, .9, 1, 1, (.60, .61, .61), .08, 2.22); en.rect(5.2, 6.0, .1, 2.35, (.60, .61, .61), 2.24); en.rect(5.3, 5.9, .9, 2.25, GLASS, 2.26); en.box(3.8, en.L, 2.85, 3.0, (.40, .41, .42), 2.4)
    en.rect(.3, 3.8, 0, 2.7, (.62, .63, .63), .1); en.rect(.45, 3.65, .1, 2.45, GLASS, .12); [en.rect(q - .05, q + .05, .1, 2.45, (.62, .63, .63), .14) for q in (.45, 1.3, 2.05, 2.8, 3.65)]
    en.box(0, 3.9, 0, .1, (.40, .39, .36), 2.7)
    GOLD = (.46, .33, .12)
    for s in (.45, 3.5):
        for k in range(9): en.box(s - .15, s + .15, .1 + k * .3, .1 + (k + 1) * .3, GOLD if k % 2 else (.40, .30, .22), 2.45, 2.15)
        en.box(s - .25, s + .25, .1, .6, (.42, .41, .39), 3.0, 2.55); en.box(s - .17, s + .17, .6, 1.15, (.48, .47, .45), 2.95, 2.6); en.box(s - .14, s + .14, 1.15, 1.5, (.50, .49, .47), 3.02, 2.72)
    en.box(.15, 3.8, 2.75, 3.95, RED, 2.35, .05); en.label(1.98, 3.42, 1.9, .55, 2.4, '华鑫酒楼', '#e8b53a')
    for s0, s1 in ((-.5, 1.0), (2.95, 4.45)): hip(h, en, s0, s1, .1, 2.95, 3.0, 3.85, .5, GREEN)
    hip(h, en, -.05, 4.0, .1, 2.8, 3.98, 4.75, .65, GREEN); en.box(.6, 3.35, 4.72, 4.86, GREEN, 1.6, 1.3)
    for s in (-.15, 4.15): q = [en.p(s - .28, 0, 2.5)[:2], en.p(s + .28, 0, 2.5)[:2], en.p(s + .28, 0, 3.05)[:2], en.p(s - .28, 0, 3.05)[:2]]; h.block(q, 0, .5, (.10, .10, .10)); h.block(q, .5, 1.6, (.035, .075, .025))
    # terrace behind a red picket fence, with folded red parasols
    F_ = [dr.p(4.0, 0, 2.3)[:2], dr.p(12.6, 0, 2.3)[:2], dr.p(12.6, 0, .1)[:2]]
    for a, b in zip(F_, F_[1:]):
        for g in (h.face(a, b), h.face(b, a)): n = int(g.L / .16); [g.rect(j * g.L / n, (j + .8) * g.L / n, .08, .9, (.24, .045, .03), .02) for j in range(n)]; g.rect(0, g.L, .3, .4, (.18, .035, .025), .01); g.rect(0, g.L, .68, .76, (.18, .035, .025), .01)
    for s in (6.6, 9.8):
        c = dr.p(s, 0, 1.2)
        for w, z0, z1, cc in ((.03, 0, 1.3, (.4, .4, .4)), (.13, 1.3, 2.5, (.50, .04, .06))): h.block([(c[0] + a * w, c[1] + b * w) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], z0, z1, cc)
    # old whitewashed shed with red tiles beside the shop
    S_ = [(187.8, -218.2), (193.1, -222.4), (188.7, -228.2), (183.2, -223.8)][::-1]; g1 = h.face(S_[1], S_[2]); W2 = (.52, .51, .48)
    for i in range(4): g = h.face(S_[i], S_[(i + 1) % 4]); g.rect(0, g.L, 0, 2.6, W2); g.rect(0, g.L, 0, .5, (.36, .34, .31), .01)
    for i in (1, 3): g = h.face(S_[i], S_[(i + 1) % 4]); g.poly([(0, 2.6), (g.L, 2.6), (g.L / 2, 5.4)], W2)
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 5.45); ra, rb = mid(S_[1], S_[2]), mid(S_[3], S_[0]); TILE = (.33, .10, .055)
    h.slope([(*S_[2], 2.55), (*S_[3], 2.55), rb, ra], TILE); h.slope([(*S_[0], 2.55), (*S_[1], 2.55), ra, rb], TILE)
    # forecourt: concrete planters towards the drive, bicycle racks
    f = frame((203.6, -234.0), (.635, .772))
    for a, b in ((3.6, 5.0), (7.6, 9.4), (13.4, 15.6)): q = [f(a, -.9), f(b, -.9), f(b, .0), f(a, .0)]; h.block(q, 0, .5, (.36, .35, .32), (.07, .06, .045)); q2 = [f(a + .2, -.75), f(b - .2, -.75), f(b - .2, -.15), f(a + .2, -.15)]; h.block(q2, .5, .72, (.08, .12, .035)); h.extra.append(Polygon(q))
    h.extra += [Polygon([dr.p(3.6, 0, 0)[:2], dr.p(3.6, 0, 2.4)[:2], dr.p(12.7, 0, 2.4)[:2], dr.p(12.7, 0, 0)[:2]]), Polygon([en.p(-.4, 0, 0)[:2], en.p(-.4, 0, 3.0)[:2], en.p(4.4, 0, 3.0)[:2], en.p(6.1, 0, 2.3)[:2], en.p(6.1, 0, 0)[:2]])]
    h.foot = foot; h.door = en.p(2, 0, 4)[:2]; h.pois = [('Hua Xin Kinesisk Restaurant', 'mad', 'restaurant', h.door), ('Hua Xin Multi House', 'butik', 'supermarket', no.p(7.7, 0, 2)[:2])]; return h

def smoerrebroed(foot):
    """KB Smoerrebroed on the corner of Nygade and the drive to the car park: low blue house with a green gable, white windows and a steep red roof, a black timber extension with a white porch behind it,
    and further along Nygade the red-brick block with grey dormers (GF Forsikring). Street View Sep 2025. Guessed: the yard side, the rear of the brick block and its south wing."""
    h = House(615808230, 'KB Smoerrebroed'); h.extra = []; P = frame((221.4, -226.3), (.776, -.630)); U, V, E, R = 11.0, 8.0, 3.35, 7.9
    BLUE, GREEN, DK, TILE, WOOD, ZINC = (.075, .125, .18), (.235, .32, .275), (.022, .024, .027), (.30, .062, .035), (.018, .018, .02), (.20, .215, .225)
    st, ga, bk, sg = h.face(P(U, 0), P(0, 0)), h.face(P(0, 0), P(0, V)), h.face(P(0, V), P(U, V)), h.face(P(U, V), P(U, 0))
    st.rect(0, U, 0, E, BLUE); bk.rect(0, U, 0, E, GREEN); st.box(-.1, U + .1, E - .12, E + .1, (.60, .60, .57), .28)
    for f in (ga, sg): f.rect(0, V, 0, E, GREEN); f.poly([(0, E), (V, E), (V / 2, R)], GREEN)
    for f in (st, ga): f.rect(0, f.L, 0, .5, DK, .03)
    k = (R - E) / (V / 2); o = .3
    h.slope([(*P(-.08, -o), E - k * o + .1), (*P(U + .08, -o), E - k * o + .1), (*P(U + .08, V / 2), R + .1), (*P(-.08, V / 2), R + .1)], TILE); h.slope([(*P(-.08, V + o), E - k * o + .1), (*P(U + .08, V + o), E - k * o + .1), (*P(U + .08, V / 2), R + .1), (*P(-.08, V / 2), R + .1)], TILE)
    for s in (1.5, 3.4, 5.3, 7.2): st.window(s, 1.15, 2.75, 1.05, 2, 2, WHITE, .1)
    st.rect(8.75, 9.95, .45, 2.95, WHITE, .05); st.rect(8.95, 9.75, 1.0, 2.2, (.06, .07, .08), .07); st.rect(8.95, 9.75, 2.35, 2.8, GLASS, .07); st.box(8.6, 10.1, 0, .45, (.30, .29, .27), .85); st.box(8.9, 9.8, .0, .22, (.30, .29, .27), 1.2, .85)
    for s in (8.55, 10.15): st.box(s - .025, s + .025, 0, 1.35, DK, 1.1, 1.05); st.box(s - .025, s + .025, 1.3, 1.35, DK, 1.1, .05)
    for s in (3.2, 7.4):                               # grey dormers with white casements
        v0 = 1.0; z = E + k * v0; f = h.face(P(U - s + .75, v0), P(U - s - .75, v0)); f.rect(0, 1.5, z - .1, z + 1.35, ZINC); f.window(.75, z + .1, z + 1.2, 1.05, 2, 2, WHITE); vb = v0 + 1.5 / k
        for u0, sd in ((U - s + .75, 1), (U - s - .75, -1)): q = [(*P(u0, v0), z - .1), (*P(u0, vb), z + 1.4), (*P(u0, vb), z + 1.4), (*P(u0, v0), z + 1.35)]; h.quad(q if sd > 0 else [q[1], q[0], q[3], q[2]], ZINC)
        c = U - s; h.slope([(*P(c - .95, v0 - .2), z + 1.3), (*P(c, v0 - .2), z + 1.85), (*P(c, v0 + 1.95 / k), z + 1.95), (*P(c - .95, vb), z + 1.4)], ZINC); h.slope([(*P(c + .95, v0 - .2), z + 1.3), (*P(c, v0 - .2), z + 1.85), (*P(c, v0 + 1.95 / k), z + 1.95), (*P(c + .95, vb), z + 1.4)], ZINC); f.poly([(-.2, z + 1.3), (1.7, z + 1.3), (.75, z + 1.85)], ZINC, .15)
    c = P(6.2, V / 2); h.block([(c[0] + a * .35, c[1] + b * .35) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], R - .5, R + 1.0, (.34, .31, .25))
    ga.window(3.0, 1.35, 3.1, 1.15, 2, 2, WHITE); ga.window(4.3, 4.6, 5.7, .8, 2, 2, WHITE)
    ga.box(1.5, 5.2, 3.45, 4.15, (.60, .61, .62), .08); ga.box(1.5, 2.45, 3.45, 4.15, (.07, .15, .23), .1); ga.label(1.98, 3.8, .8, .55, .12, 'KB', '#ffffff'); ga.label(3.65, 3.8, 2.2, .45, .1, 'Smørrebrød', '#5c6b73')
    for s in (5.0, 6.4): ga.rect(s - .3, s + .3, 1.2, 2.25, DK, .04); ga.poly([(s - .3, 2.25), (s + .3, 2.25), (s + .15, 2.5), (s - .15, 2.5)], DK, .04); ga.rect(s - .2, s + .2, 1.3, 2.15, (.45, .47, .40), .06)
    st.box(6.35 + 1.75, 6.35 + 1.8, 2.75, 2.8, DK, .9); q = [P(U - 8.1 - .03, -.2), P(U - 8.1 + .03, -.2), P(U - 8.1 + .03, -.95), P(U - 8.1 - .03, -.95)]; h.block(q, 2.3, 2.75, DK)
    for a, b in ((q[0], q[3]), (q[2], q[1])): g = h.face(a, b); g.label(.375, 2.53, .62, .3, .02, 'KB', '#f2f2f0'); g = h.face(b, a); g.label(.375, 2.53, .62, .3, .02, 'KB', '#f2f2f0')
    # black timber extension with a roof terrace, white porch, ramp with a steel rail
    X, V2 = 15.0, 14.5; h.block([P(0, V), P(X, V), P(X, V2), P(0, V2)], 0, 3.9, WOOD, (.16, .15, .14)); f = h.face(P(0, V), P(0, V2)); n = 24; [f.rect(i * f.L / n, i * f.L / n + .03, .1, 3.9, (.05, .05, .055), .015) for i in range(n)]
    f.rect(0, f.L, 3.9, 4.75, (.20, .25, .24), -.05); h.face(P(0, V2), P(0, V)).rect(0, f.L, 3.9, 4.75, (.20, .25, .24), .05); f.rect(1.5, 2.1, 1.3, 2.3, (.50, .51, .48), .03)
    a, b = 3.6, 5.4; f.box(a, b, 0, 2.7, WHITE, .9); f.poly([(a, 2.7), (b, 2.7), ((a + b) / 2, 3.75)], WHITE, .9); f.rect(a + .4, b - .4, .4, 2.4, (.45, .46, .46), .93); f.rect(a + .5, b - .5, .9, 2.3, GLASS, .95)
    for s, e_ in ((a - .1, 0), (b + .1, 0)): h.slope([f.p(s, 2.6, 1.0), f.p((a + b) / 2, 3.85, 1.0), f.p((a + b) / 2, 3.85, 0), f.p(s, 2.6, 0)], WOOD)
    f.box(.2, 6.2, 0, .38, (.32, .30, .27), 1.75); [f.box(s, s + .05, .3, 1.35, (.40, .42, .43), 1.72, 1.67) for s in (.2, 1.7, 3.2, 4.7, 6.1)]; [f.box(.2, 6.15, z, z + .05, (.40, .42, .43), 1.72, 1.67) for z in (.8, 1.3)]; h.extra.append(Polygon([f.p(.1, 0, 0)[:2], f.p(.1, 0, 1.8)[:2], f.p(6.3, 0, 1.8)[:2], f.p(6.3, 0, 0)[:2]]))
    c = f.p(8.2, 0, 1.2)[:2]; q = [(c[0] - .3, c[1] - .3), (c[0] + .3, c[1] - .3), (c[0] + .3, c[1] + .3), (c[0] - .3, c[1] + .3)]; h.block(q, 0, 1.75, (.60, .03, .03)); h.extra.append(Polygon(q))
    # dark gate between the corner house and the brick block
    Q0 = (232.7, -235.9); L = math.dist(Q0, (247.0, -247.7)); B = frame(Q0, ((247.0 - Q0[0]) / L, (-247.7 - Q0[1]) / L)); g = h.face(B(0, .5), P(U, .5)); g.rect(0, g.L, 0, 3.6, WOOD); g.rect(g.L * .3, g.L * .8, .1, 2.2, (.05, .05, .055), .03); h.face(P(U, .6), B(0, .6)).rect(0, g.L, 0, 3.6, WOOD)
    # red-brick block along Nygade
    BR, BAND, D, EV, RG = (.27, .085, .05), (.33, .35, .36), 9.4, 6.9, 10.9; s1, s2, s3, s4 = h.face(B(L, 0), B(0, 0)), h.face(B(0, 0), B(0, D)), h.face(B(0, D), B(L, D)), h.face(B(L, D), B(L, 0))
    def brick(f, n, small=1):
        f.rect(0, f.L, 0, 5.7, BR); f.rect(0, f.L, 5.7, EV, BAND); f.box(0, f.L, EV - .1, EV + .06, ZINC, .25); f.rect(0, f.L, 3.05, 3.13, (.55, .55, .53), .03)
        for i in range(n):
            m = (i + .5) * f.L / n; f.window(m, .75, 2.55, 1.6, 1, 3, (.52, .53, .53)); f.poly([(m - .8, 2.55), (m + .8, 2.55), (m + .4, 2.75), (m - .4, 2.75)], (.20, .06, .035), .04)
            f.window(m, 3.5, 5.4, 1.1 if i % 2 else 1.3, 1, 2, (.62, .62, .60)); (i % 2 and small) and f.window(m + 1.6 if m + 2.2 < f.L else m - 1.6, 3.9, 4.8, .8, 1, 2, (.62, .62, .60))
    brick(s1, 5); s3.rect(0, L, 0, EV, BR); [s3.window((i + .5) * L / 5, z, z + 1.4, 1.2, 2, 1, WHITE) for i in range(5) for z in (.9, 3.8)]
    for f in (s2, s4): f.rect(0, D, 0, EV, BR); f.poly([(0, EV), (D, EV), (D / 2, RG)], BR)
    kk = (RG - EV) / (D / 2)
    for v0 in (-.2, D + .2): h.slope([(*B(-.05, v0), EV - kk * .2 + .05), (*B(L + .05, v0), EV - kk * .2 + .05), (*B(L + .05, D / 2), RG + .05), (*B(-.05, D / 2), RG + .05)], TILE)
    for i in range(5):                                 # rounded zinc dormers, standing on the grey band
        u = (i + .5) * L / 5; v0 = .15; z = EV; f = h.face(B(u + .75, v0), B(u - .75, v0)); vb = 1.75 / kk; f.rect(0, 1.5, z - .2, z + 1.4, ZINC); f.poly([(0, z + 1.4), (1.5, z + 1.4), (1.1, z + 1.72), (.4, z + 1.72)], ZINC); f.window(.75, z - .1, z + 1.3, 1.0, 1, 2, WHITE)
        for u0, sd in ((u + .75, 1), (u - .75, -1)): q = [(*B(u0, v0), z - .1), (*B(u0, vb), z + 1.4), (*B(u0, vb), z + 1.4), (*B(u0, v0), z + 1.4)]; h.quad(q if sd > 0 else [q[1], q[0], q[3], q[2]], ZINC)
        for e0, e1, z0, z1 in ((-.75, -.35, 1.4, 1.72), (-.35, .35, 1.72, 1.72), (.35, .75, 1.72, 1.4)): h.slope([(*B(u + e0, v0), z + z0), (*B(u + e1, v0), z + z1), (*B(u + e1, z1 / kk), z + z1), (*B(u + e0, z0 / kk), z + z0)], ZINC)
    s1.label(3.4, 3.32, 3.4, .42, .06, 'GF Forsikring', '#f0f0ee', '#128a3a')
    kb = Polygon([P(-.5, -.5), P(X + .1, -.5), P(X + .1, V2 + .5), P(-.5, V2 + .5)]); wing = foot.difference(unary_union([kb, Polygon([B(-9, -1), B(L, -1), B(L, D), B(-9, D)])])).buffer(-.6, join_style=2).buffer(.6, join_style=2); parts = list(wing.geoms) if hasattr(wing, 'geoms') else [wing]
    for w in parts:
        if w.area < 8: continue
        w = w.simplify(.5); rg = list(w.exterior.coords)[:-1]; rg = rg if w.exterior.is_ccw else rg[::-1]; big = w.area > 60
        for a, b in zip(rg, rg[1:] + rg[:1]):
            f = h.face(a, b)
            if f.L > 3 and big and f.n[0] > -.2: brick(f, max(1, round(f.L / 3)), 0)
            else: f.rect(0, f.L, 0, EV if big else 6, BR)
        i_ = w.buffer(-3.2, join_style=2)
        if big and i_.geom_type == 'Polygon' and not i_.is_empty: tent(h, rg, list(i_.exterior.coords)[:-1], EV + .05, RG - .4, TILE)
        else: h.lid(rg, EV if big else 6, ZINC, True)
    h.foot = foot; h.door = P(1.7, -2); h.pois = [('KB Smørrebrød', 'mad', 'deli', h.door), ('GF Forsikring', 'kontor', 'insurance', s1.p(3.4, 0, 2)[:2])]; return h
NOSTOP = LineString([(123.4, -354.9), (131.3, -369.5), (149.4, -405.5), (154.8, -415.4), (168.3, -443.7), (175.2, -452), (189.7, -462.1)]).buffer(6)       # Klosterstraede south of no. 24: no-stopping signs on both sides (Street View, October 2025)
NOSTOP = NOSTOP.union(LineString([(-10.4, -190.9), (-1.2, -234.6), (6.6, -268.1)]).buffer(5)).union(LineString([(107, -80), (107.5, -73)]).buffer(4.5))       # narrow part of Frisegade; the way out of the passage by MetteF
NOPARK = Polygon([(172, -266), (200, -233), (206, -240), (186.5, -263.5), (189, -274), (182, -276)])                 # lane and entrance in front of Hua Xin stay free of parked cars
HUAXIN_SQ = [(Polygon([(222.5, -221.5), (212.2, -237.7), (222.1, -252.5), (196, -284), (179.7, -273), (173, -268), (200, -234), (217, -218)]), (70, 70, 73)),        # asphalt drive and car park, paved forecourt
             (Polygon([(203.2, -235.0), (190.6, -225.5), (193.1, -222.4), (197.2, -218.8), (203.5, -211.8), (216.0, -218.6)]), (138, 130, 120))]

def vandtaarn(foot):
    """Nykoebing F. Vandtaarn (1908), Hollands Gaard: tapering octagonal tower in pale yellow plaster, a ribbed collar under the tank storey, wide red eaves, tiled roof with a red lookout
    lantern and a bell-shaped tiled dome with a vane. Measured from Street View Sep 2025 (two views from Hollands Gaard, one from Havnepladsen); total height 43 m from OpenStreetMap.
    Guessed: the four faces towards Oestergaade, taken to repeat the pattern of the ones that can be seen."""
    h = House(284605085, 'Nykøbing F. Vandtårn'); c = (51.2, -108.9); A0 = 6.5                     # azimuth of a corner; faces look towards 29 + 45k degrees
    PL, PL2, ROLL, BASE, RED, RED2, TILE, LEAD, STONE = (.75, .58, .29), (.58, .43, .20), (.95, .72, .36), (.42, .45, .44), (.56, .11, .07), (.36, .075, .045), (.36, .095, .05), (.33, .37, .37), (.50, .48, .43)
    PROF = [(0, 6.28), (.75, 6.24), (6.0, 6.12), (21.2, 5.12), (23.6, 5.82), (28.4, 5.88)]
    def rad(z):
        for (a, r0), (b, r1) in zip(PROF, PROF[1:]):
            if z <= b: return r0 + (r1 - r0) * (z - a) / (b - a)
        return PROF[-1][1]
    def V(k, r, z): t = math.radians(A0 + 45 * k); return (c[0] + r * math.sin(t), c[1] + r * math.cos(t), z)
    def ring(r0, z0, r1, z1, col, roof=False, n=range(8)):                                         # eight-sided band; corners run clockwise, so k + 1 -> k has the outside to the right
        for k in n: h.quad([V(k + 1, r0, z0), V(k, r0, z0), V(k, r1, z1), V(k + 1, r1, z1)], col, roof)
    def on(az, s, z, o, r=None):                                                                    # point on the face looking towards az: s metres to the right seen from outside
        t = math.radians(az); a = (r or rad(z)) * math.cos(math.pi / 8) + o; return (c[0] + a * math.sin(t) - s * math.cos(t), c[1] + a * math.cos(t) + s * math.sin(t), z)
    def pane(az, s0, s1, z0, z1, col, o, r=None): h.quad([on(az, s0, z0, o, r), on(az, s1, z0, o, r), on(az, s1, z1, o, r), on(az, s0, z1, o, r)], col)
    def win(az, s, z0, z1, w, nx, nz, r=None, fr=WHITE):
        pane(az, s - w / 2 - .1, s + w / 2 + .1, z0 - .1, z1 + .1, fr, .05, r); pw, ph = w / nx, (z1 - z0) / nz
        for i in range(nx):
            for j in range(nz): pane(az, s - w / 2 + i * pw + .035, s - w / 2 + (i + 1) * pw - .035, z0 + j * ph + .035, z0 + (j + 1) * ph - .035, GLASS, .075, r)
    ring(6.34, 0, 6.32, .8, BASE); ring(6.32, .8, 6.24, .82, BASE)
    ring(rad(.8), .8, rad(5.8), 5.8, PL); ring(6.12, 5.75, 6.32, 5.85, PL2); ring(6.32, 5.85, 6.32, 6.1, PL2); ring(6.32, 6.1, 6.1, 6.25, PL)            # string course above the first floor
    ring(rad(6), 6, 5.12, 21.2, PL)
    for i in range(6):                                                                              # the ribbed collar: six rolls, each a little further out
        z, r0, r1 = 21.2 + i * .4, 5.12 + i * .7 / 6, 5.12 + (i + 1) * .7 / 6
        ring(r0, z, r1 + .05, z + .12, ROLL); ring(r1 + .05, z + .12, r1 + .05, z + .3, PL); ring(r1 + .05, z + .3, r1, z + .4, PL)
    ring(5.82, 23.6, 5.88, 28.4, PL)
    for k in range(8): az = A0 + 22.5 + 45 * k; pane(az, -2.3, 2.3, 27.95, 28.25, PL2, .06)
    for k in range(8):
        az = round(A0 + 22.5 + 45 * k)
        if k % 2:                                                                                   # 74, 164, 254, 344 degrees: two tall windows below, small ones above
            win(az, 0, 1.25, 3.05, 1.0, 4, 4); win(az, 0, 4.2, 5.4, 1.0, 4, 3)
            for z in (7.4, 15.2, 23.9 if az == 254 else 26.1): win(az, 0, z, z + .75, .5, 1, 1)
            for z in (7.4, 15.2): pane(az, -.32, .32, z + 1.05, z + 1.13, PL2, .05)
            if az == 254: pane(az, -.55, .55, 18.1, 19.2, PL2, .04); pane(az, -.45, .45, 18.2, 19.1, (.40, .33, .20), .06)                                             # tablet with relief
        else:                                                                                       # 29, 119, 209, 299 degrees: half a turn of the stairs higher
            for z in (11.5, 18.7, 25.7): win(az, .25, z, z + .75, .5, 1, 1)
            for z in (11.5, 18.7): pane(az, -.07, .57, z + 1.05, z + 1.13, PL2, .05)
            pane(az, -1.15, -.95, 2.55, 2.8, (.12, .11, .10), .04)
            if az == 119: win(az, .5, 6.3, 8.2, .95, 3, 5)
    ring(5.8, 28.35, 7.1, 28.0, RED); ring(7.1, 28.0, 7.12, 28.18, WHITE)                           # red boarded eaves with a white gutter
    ring(7.12, 28.18, 3.75, 31.4, TILE, True)
    ring(3.6, 31.3, 3.45, 33.95, RED2); ring(3.72, 31.35, 3.72, 31.5, RED)
    for k in range(8):                                                                              # lantern: two arched openings in each side, boarded below
        az = A0 + 22.5 + 45 * k
        for s in (-.62, .62):
            for z0, z1, w in ((32.45, 33.25, .92), (33.25, 33.45, .82), (33.45, 33.6, .56)): pane(az, s - w / 2, s + w / 2, z0, z1, GLASS, .04, 3.53)
        pane(az, -1.3, 1.3, 32.28, 32.38, RED, .07, 3.56)
        for i in range(5): pane(az, -1.1 + i * .55 - .02, -1.1 + i * .55 + .02, 31.5, 32.28, RED, .05, 3.6)
    ring(3.4, 34.1, 4.0, 33.9, RED); ring(4.0, 33.9, 4.0, 34.0, RED)
    D = [(4.0, 34.0), (3.62, 34.6), (3.42, 35.4), (3.18, 36.3), (2.78, 37.2), (2.2, 37.95), (1.4, 38.55), (.42, 39.0)]                                               # bell-shaped dome
    for (r0, z0), (r1, z1) in zip(D, D[1:]): ring(r0, z0, r1, z1, TILE, True)
    for (r0, z0), (r1, z1) in zip([(.46, 38.95), (.2, 39.5), (.08, 41.2)], [(.2, 39.5), (.08, 41.2), (.05, 42.9)]): ring(r0, z0, r1, z1, LEAD)
    ring(.03, 41.05, .2, 41.25, LEAD); ring(.2, 41.25, .03, 41.45, LEAD)
    for d in (1, -1): h.quad([(c[0] + a * .8, c[1] + a * .6, z) for a, z in ((0, 42.3), (.9, 42.2), (.9, 42.6), (0, 42.5))][::d], (.30, .25, .12))                      # vane
    for k, r in ((3, 4.6), (4, 5.4), (5, 4.7), (7, 4.7)):                                           # aerials round the lantern
        a, b = V(k + .3, r, 30.2)[:2], V(k + .3, r + .5, 34.6)[:2]
        for d in (1, -1): h.quad([(a[0], a[1], 30.2), (a[0] + .07, a[1] + .05, 30.2), (b[0] + .05, b[1] + .03, 34.8), (b[0], b[1], 34.8)][::d], (.62, .62, .60))
    # the curved basin in front of the tower, with a low stone kerb on both sides and shrubs along the wall
    P = lambda t, r, z=0: (c[0] + r * math.sin(math.radians(t)), c[1] + r * math.cos(math.radians(t)), z); h.extra = []
    for t in range(170, 290, 10):
        for r0, r1, z in ((8.7, 8.95, .5), (9.75, 10.1, .5)):
            h.quad([P(t + 10, r1), P(t, r1), P(t, r1, z), P(t + 10, r1, z)], STONE); h.quad([P(t, r0), P(t + 10, r0), P(t + 10, r0, z), P(t, r0, z)], STONE)
            h.quad([P(t, r0, z), P(t + 10, r0, z), P(t + 10, r1, z), P(t, r1, z)][::-1], STONE)
        h.quad([P(t, 8.95, .36), P(t + 10, 8.95, .36), P(t + 10, 9.75, .36), P(t, 9.75, .36)][::-1], (.16, .24, .23))
        h.extra.append(Polygon([P(t, 8.7)[:2], P(t + 10, 8.7)[:2], P(t + 10, 10.1)[:2], P(t, 10.1)[:2]]))
    for t in (170, 290):
        q = [P(t, 8.7), P(t, 10.1), P(t, 10.1, .5), P(t, 8.7, .5)]; h.quad(q if t == 170 else q[::-1], STONE); h.quad(q[::-1] if t == 170 else q, STONE)
    for t, w in ((152, .9), (184, 1.3), (207, .8), (233, 1.0), (278, 1.1)):                           # lavender and low shrubs
        x, y, _ = P(t, 7.0); f = frame((x, y), (math.cos(math.radians(t)), -math.sin(math.radians(t)))); 
        for i in range(int(w * 5)):
            u, v, q, g = -w + i * .42, .18 * math.sin(i * 2.3 + t), .30 + .07 * math.sin(i * 1.7 + t), (.10 + .03 * (i % 3), .14 + .02 * (i % 2), .075 + .02 * (i % 3))
            for a in range(6):
                e0, e1 = [(math.cos(b * math.pi / 3), math.sin(b * math.pi / 3)) for b in (a, a + 1)]; m = lambda e, k, z: (*f(u + e[0] * q * k, v + e[1] * q * k), z)
                for (k0, z0), (k1, z1) in (((.8, 0), (1.1, .3)), ((1.1, .3), (.6, .55 + q * .3)), ((.6, .55 + q * .3), (.02, .65 + q * .3))): h.quad([m(e1, k0, z0), m(e0, k0, z0), m(e0, k1, z1), m(e1, k1, z1)], g)
    h.foot = Polygon([V(k, 6.34, 0)[:2] for k in range(8)][::-1]); h.door = on(164, 0, 0, 1.2)[:2]; h.pois = [('Nykøbing F. Vandtårn', 'kultur', 'water_tower', h.door)]; return h

def torvet7(foot):
    """Torvet 7, the grey three-storey house with fluted pilasters where Dhaba Indian Kitchen is, with the restaurant's terrace towards Torvet: zinc pavilion, planters with bamboo, tables.
    Street View Sep 2019 (front and terrace) and Oct 2025 (Kongensgade side and the pavilion). Guessed: the south side, the low part in the corner towards Dronningensgade, the roof."""
    h = House(615806503, 'Torvet 7'); GR, GR2, PLI, WH, SL, BRZ = (.215, .20, .175), (.27, .235, .195), (.165, .135, .122), (.74, .74, .71), (.075, .077, .08), (.035, .035, .038); EV = 10.2
    A, C = (53.0, 34.2), (54.16, 26.5); up = lambda r: r if Polygon(r).exterior.is_ccw else r[::-1]
    main = up([A, C, (59.2, 27.0), (59.7, 22.95), (76.0, 23.2), (75.9, 31.4), (75.0, 34.1), (67.3, 34.0), (66.5, 38.0)]); low = up([C, (54.7, 22.9), (59.7, 22.95), (59.2, 27.0)])
    def win(f, s, z, w=1.15, hh=1.75, nx=4, nz=4): f.window(s, z, z + hh, w, nx, nz, WH, .07, .06); f.box(s - w / 2 - .12, s + w / 2 + .12, z - .12, z, (.20, .14, .12), .12)
    BAYS = {(A, C): 0, ((66.5, 38.0), A): 4, ((59.7, 22.95), (76.0, 23.2)): 5, ((76.0, 23.2), (75.9, 31.4)): 3, ((75.0, 34.1), (67.3, 34.0)): 3, ((67.3, 34.0), (66.5, 38.0)): 1, (C, (59.2, 27.0)): 1}
    for a, b in zip(main, main[1:] + main[:1]):
        f = h.face(a, b); f.rect(0, f.L, 0, EV, GR); f.rect(0, f.L, 0, 1.35, PLI, .04); f.box(0, f.L, 3.95, 4.2, GR2, .1); f.box(0, f.L, EV - .35, EV, (.30, .16, .12), .35); n = BAYS.get((a, b), 0)
        for i in range(n):
            for z in (1.75, 4.75, 7.45): win(f, (i + .5) * f.L / n, z)
            if n == 4: f.window((i + .5) * f.L / n, .35, 1.0, 1.1, 4, 1, WH, .08, .07)
    W = h.face(A, C)                                   # front towards Torvet: four pilasters, three bays, the door in the middle
    for s in (.42, 2.62, 5.18, 7.36):
        W.box(s - .36, s + .36, 4.2, 9.5, GR2, .16); W.box(s - .44, s + .44, 9.3, 9.75, GR2, .24); W.box(s - .42, s + .42, 1.35, 3.95, GR, .1)
        for k in range(5): W.rect(s - .28 + k * .13, s - .24 + k * .13, 4.5, 9.2, tuple(v * .6 for v in GR2), .175)
    W.box(0, W.L, 9.75, EV, GR2, .42); W.rect(.2, W.L - .2, EV, EV + .85, GR); W.rect(.2, W.L - .2, EV + .75, EV + .85, GR2, .05)
    h.quad([W.p(W.L - .2, EV, -.05), W.p(.2, EV, -.05), W.p(.2, EV + .85, -.05), W.p(W.L - .2, EV + .85, -.05)], GR)
    for s in (1.52, 3.9, 6.28):
        for z in ((4.75, 7.45) if s == 3.9 else (1.75, 4.75, 7.45)): win(W, s, z)
    W.box(3.15, 4.65, 1.2, 3.8, (.30, .20, .17), .1); W.rect(3.42, 4.38, 1.3, 3.0, (.36, .15, .05), .13); W.rect(3.42, 4.38, 3.1, 3.6, GLASS, .13); W.rect(3.88, 3.92, 1.35, 2.95, (.18, .07, .03), .15)
    for s in (2.6, 5.2): W.box(s - .36, s + .36, 1.95, 2.4, BRZ, .16); W.label(s, 2.17, .66, .36, .18, 'DHABA', '#d9a441', '#0c0c0d')
    h.lid(main, EV, SL, True)                          # low roof, not visible from the street
    for a, b in zip(low, low[1:] + low[:1]):
        f = h.face(a, b); f.rect(0, f.L, 0, 3.4, GR); f.rect(0, f.L, 0, .6, PLI, .04)
        if a[1] < 23 and b[1] < 23: win(f, f.L * .5, 1.1, 1.6, 1.5)
    h.lid(low, 3.4, SL, True)
    def stick(a, b, t, c):                             # square bar between two points
        d = [b[i] - a[i] for i in range(3)]; L = math.hypot(*d); d = [v / L for v in d]; u = (-d[1], d[0], 0) if abs(d[2]) < .95 else (1, 0, 0); m = math.hypot(*u); u = [v * t / m for v in u]
        w = [d[1] * u[2] - d[2] * u[1], d[2] * u[0] - d[0] * u[2], d[0] * u[1] - d[1] * u[0]]; q = [[u[i] * p + w[i] * r for i in range(3)] for p, r in ((1, 1), (-1, 1), (-1, -1), (1, -1))]; P = lambda o, e: tuple(o[i] + e[i] for i in range(3))
        for i in range(4): h.quad([P(a, q[i]), P(a, q[(i + 1) % 4]), P(b, q[(i + 1) % 4]), P(b, q[i])], c)
    p = W.p(3.9, EV, -.5); stick(p, (p[0], p[1], EV + 5), .05, (.6, .6, .58))
    for g in (1, -1): h.quad([(p[0], p[1], EV + 3.9), (p[0] + 1.5, p[1] + .5, EV + 3.75), (p[0] + 1.5, p[1] + .5, EV + 4.75), (p[0], p[1], EV + 4.9)][::g], (.03, .04, .09))
    # steps up to the door, with black railings
    G, RAIL = (.36, .35, .335), (.03, .03, .032); cw = lambda a, b, c, d: [W.p(a, 0, c)[:2], W.p(b, 0, c)[:2], W.p(b, 0, d)[:2], W.p(a, 0, d)[:2]]
    h.block(cw(2.9, 5.6, .02, 1.7), 0, 1.25, G)
    for i in range(6): h.block(cw(2.9 - (i + 1) * .33, 2.9 - i * .33, .02, 1.7), 0, 1.25 - (i + 1) * .18, G)
    for zz in (1.4, 2.15): stick(W.p(2.9, zz, 1.65), W.p(5.55, zz, 1.65), .025, RAIL); stick(W.p(5.55, zz, 1.65), W.p(5.55, zz, .1), .025, RAIL); stick(W.p(.95, zz - 1.1, 1.65), W.p(2.9, zz, 1.65), .025, RAIL)
    for i in range(14): stick(W.p(2.9 + i * .2, 1.25, 1.65), W.p(2.9 + i * .2, 2.15, 1.65), .012, RAIL)
    for i in range(1, 9): x = .95 + i * .22; z = 1.05 + (x - .95) / 1.95 * 1.1; stick(W.p(x, max(0, z - .95), 1.65), W.p(x, z, 1.65), .012, RAIL)
    # pavilion of dark zinc with a pyramid roof and a cowl
    ZN, ZN2, COR, SG = (.105, .11, .115), (.17, .178, .185), (.17, .055, .03), (.045, .045, .046); c = (45.2, 29.2); a0 = .30
    ring = lambda r, k=8: [(c[0] + r * math.cos(a0 + i * 2 * math.pi / k), c[1] + r * math.sin(a0 + i * 2 * math.pi / k)) for i in range(k)]; r0, r1, r2 = ring(2.35), ring(2.5), ring(.42)
    for i in range(8):
        j = (i + 1) % 8; f = h.face(r0[i], r0[j]); f.rect(0, f.L, 0, 2.7, ZN); f.box(0, f.L, 2.55, 2.75, ZN2, .08); f.rect(0, f.L, .95, 1.0, ZN2, .03)
        for s in (.02, .5, .98): f.rect(f.L * s - .02, f.L * s + .02, 0, 2.55, ZN2, .04)
        h.slope([(*r1[i], 2.75), (*r1[j], 2.75), (*r2[j], 3.65), (*r2[i], 3.65)], (.20, .21, .225)); g = h.face(r2[i], r2[j]); g.rect(0, g.L, 3.6, 4.15, ZN); h.slope([(*r2[i], 4.15), (*r2[j], 4.15), (*c, 4.3), (*c, 4.3)], ZN)
    f = h.face(r0[3], r0[4]); f.rect(.25, f.L - .25, 1.0, 2.15, (.30, .22, .13), .05); f.box(.1, f.L - .1, .92, 1.02, WH, .3); f.label(f.L / 2, 2.36, 1.3, .3, .1, 'DHABA', '#d9a441', '#0c0c0d')      # serving hatch
    # planters with bamboo towards Torvet and Dronningensgade, every other one with the restaurant's sign
    rnd = random.Random(7); h.extra = []
    def planter(a, b, sign, w=1.0):                    # a -> b with the outside to the right
        f = h.face(a, b); L = f.L; q = [f.p(.04, 0)[:2], f.p(L - .04, 0)[:2], f.p(L - .04, 0, -w)[:2], f.p(.04, 0, -w)[:2]]; h.block(q, 0, .85, COR, (.05, .035, .025)); h.extra.append(Polygon(q))
        if sign: f.rect(L / 2 - .5, L / 2 + .5, .22, .68, SG, .02); f.label(L / 2, .45, .9, .36, .035, 'DHABA', '#d9a441', '#0c0c0d')
        for i in range(int(L * 44)):
            s, d, hh, t, r = rnd.uniform(.1, L - .1), -rnd.uniform(.1, w - .1), rnd.uniform(.28, .55), rnd.uniform(0, math.pi), rnd.uniform(.05, .13); z = .85 + rnd.uniform(-.1, 1.35); col = [(.07, .125, .03), (.10, .16, .04), (.05, .09, .025)][i % 3]
            x, y, _ = f.p(s, 0, d); dx, dy = math.cos(t) * r, math.sin(t) * r
            for e in (1, -1): h.quad([(x - dx * .2, y - dy * .2, z), (x + dx, y + dy, z + hh * .45), (x + dx * .2, y + dy * .2, z + hh), (x - dx, y - dy, z + hh * .55)][::e], col)
    for i in range(5): planter((40.6 + i * .10, 31.2 - i * 1.85), (40.7 + i * .10, 29.35 - i * 1.85), i % 2 == 0)
    for i in range(4): planter((41.3 + i * 2.0, 21.9 + i * .08), (43.3 + i * 2.0, 21.98 + i * .08), i % 2 == 1)
    q = [(42.6, 32.2), (50.2, 33.4), (50.3, 32.8), (42.7, 31.6)]; h.block(up(q), 0, .5, (.17, .172, .175), (.22, .224, .228)); h.extra.append(Polygon(q))                             # long granite bench along Kongensgade
    q = [(49.2, 31.6), (50.6, 31.8), (50.7, 31.1), (49.3, 30.9)]; h.block(up(q), 0, 1.15, (.42, .41, .38)); f = h.face(q[1], q[0]); f.rect(.2, 1.2, .4, .9, SG, .02); f.label(.7, .65, .95, .4, .035, 'DHABA', '#d9a441', '#0c0c0d'); h.extra.append(Polygon(q))
    WD = (.30, .17, .085)                              # tables with benches, folded black parasols
    for tx, ty in ((43.4, 25.4), (46.2, 25.0), (49.0, 25.3), (43.8, 23.6), (47.0, 23.4), (50.2, 23.7), (50.4, 27.6)):
        T = frame((tx, ty), (.985, .17)); B = lambda u, v, a, b: up([T(u - a, v - b), T(u + a, v - b), T(u + a, v + b), T(u - a, v + b)])
        h.block(B(0, 0, .9, .4), .68, .75, WD)
        for v in (-.75, .75): h.block(B(0, v, .9, .15), .40, .46, WD)
        for u in (-.65, .65): h.block(B(u, 0, .05, .8), 0, .40, tuple(v * .7 for v in WD)); h.block(B(u, 0, .05, .08), .4, .68, WD)
    for tx, ty in ((44.8, 24.6), (48.2, 24.3), (51.3, 25.6)):
        rr = lambda r: [(tx + r * math.cos(i * math.pi / 3), ty + r * math.sin(i * math.pi / 3)) for i in range(6)]
        for (ra, za), (rb, zb) in (((.04, 0), (.04, 1.2)), ((.20, 1.2), (.14, 2.2)), ((.14, 2.2), (.02, 2.7))):
            u, v = rr(ra), rr(rb)
            for i in range(6): j = (i + 1) % 6; h.quad([(*u[i], za), (*u[j], za), (*v[j], zb), (*v[i], zb)], (.02, .02, .0205))
    h.extra += [Polygon(r1), Polygon(cw(.9, 5.6, .02, 1.7)), Polygon([(42.3, 22.9), (52.2, 23.0), (52.2, 28.6), (49.3, 28.6), (48.5, 26.2), (42.3, 26.4)])]
    h.foot = unary_union([Polygon(main), Polygon(low)]).buffer(.02).buffer(-.02); h.door = W.p(3.9, 0, 2.4)[:2]; h.pois = [('Dhaba Indian Kitchen', 'mad', 'restaurant', h.door)]; return h

BUILD = {615806503: torvet7, 284605085: vandtaarn, 615808193: huaxin, 615808230: smoerrebroed, 615808233: asia, 553474300: folketidende, 615805772: duomo, 454207218: pakhus, 429567297: kvickly, 102471665: station, **{i: shelter(i) for i in (615804678, 615804577, 614430634)}}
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
NOSTOP = NOSTOP.union(LineString([(-196, -3), (-162, -79), (-156, -126), (-157, -182), (-152.6, -208), (-134, -281), (-121.5, -318.5), (-95, -383), (-62.7, -454.7)]).buffer(6)).union(LineString([(-153, -208), (-108.5, -200.5)]).buffer(3))       # Havnepladsen: bike lanes on both sides, nobody parks on the road (Street View, October 2025)
NOSTOP = NOSTOP.union(LineString([(-19.5, -399.5), (-15.5, -396.5)]).buffer(6)).union(LineString([(-57, -327.5), (-50, -326)]).buffer(5)).union(LineString([(-98, -239), (-101, -240)]).buffer(5)).union(LineString([(2, -423), (6, -420)]).buffer(5)).union(LineString([(-104, -219), (-99, -220)]).buffer(4))       # Strandgade: the ways in to the yards and passages
NOSTOP = NOSTOP.union(LineString([(-111.5, -55), (-114.5, -80), (-111.5, -120)]).buffer(5)).union(LineString([(-110.5, -150), (-110.5, -170)]).buffer(5))       # Toldbodgade: the shop, the drives and the bank's gable stay clear (Street View, September 2025)
