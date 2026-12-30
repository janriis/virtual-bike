# Tunoevej house by house, after Street View October 2025 (reference only, no imagery included).
# u = metres along the front, from the left as seen from the street. d = metres from the middle of the road.
# Positions of windows, doors, drives and hedges are read off the pictures, so they are approximate (about half a metre).
# Guessed: heights, the sides not listed, and the houses hidden behind trees and hedges (nr. 8, 10 and 12).
import math, random
from shapely.geometry import Polygon, box
from shapely.geometry.polygon import orient
from huse import GLASS
from gadehuse import B, WHITE, DARK, STONE, haek, bar

YB, YD, YL, CR = B(.56, .39, .16), B(.43, .28, .10), B(.66, .50, .23), B(.74, .66, .46)
BLK, DGR, GBR, GRY, RBR = (.042, .043, .048), (.085, .085, .09), (.105, .075, .062), (.19, .19, .20), (.17, .085, .055)
WOOD, DWOOD, BROWN, WH = (.13, .07, .035), (.045, .035, .03), (.085, .042, .022), (.78, .78, .76)
BLACK, FASC = (.018, .018, .02), (.20, .055, .04)
GRN, DGRN, THUJA, BEECH = (.045, .085, .025), (.028, .055, .022), (.075, .16, .02), (.09, .06, .022)
RED, OLIVE, LAV, YEL = (.17, .03, .015), (.085, .11, .02), (.115, .085, .13), (.22, .18, .02)
WALL, LWALL, WWALL = (.17, .155, .14), (.27, .25, .22), (.50, .47, .40)
# ground colours (0-255)
PAVER, SLAB, GRAVEL, ASPH, SOIL, LGRAV = (124, 115, 106), (122, 121, 114), (136, 127, 112), (92, 92, 94), (98, 82, 62), (158, 153, 142)

def plotter(v, L, street, T_):
    """a plot class in the frame of one road; also used by sydkvarter.py"""
    class Plot:
        def __init__(P, i, nr):
            v.SKIP.add(i); p = v.osm(i)
            if p.geom_type != 'Polygon': p = max(v.geoms(p), key=lambda g: g.area)
            c = p.centroid; q = L.interpolate(L.project(c)); n = (c.x - q.x, c.y - q.y); m = math.hypot(*n)
            P.away = (n[0] / m, n[1] / m); P.t = (P.away[1], -P.away[0])          # t = the viewer's right
            u0 = min(x * P.t[0] + y * P.t[1] for x, y in p.exterior.coords); s = u0 - (q.x * P.t[0] + q.y * P.t[1])
            P.o = (q.x + P.t[0] * s, q.y + P.t[1] * s); P.poly = p; P.h = v.Villa(f'{street} {nr}'); P.seed = nr * 101; T_.append(P)

        def xy(P, u, d): return (P.o[0] + P.t[0] * u + P.away[0] * d, P.o[1] + P.t[1] * u + P.away[1] * d)
        def ud(P, p): x, y = p[0] - P.o[0], p[1] - P.o[1]; return (x * P.t[0] + y * P.t[1], x * P.away[0] + y * P.away[1])
        def rect(P, u0, u1, d0, d1): return Polygon([P.xy(u0, d0), P.xy(u1, d0), P.xy(u1, d1), P.xy(u0, d1)])

        def walls(P, wall, e=2.75, open_=(), sides='F', frame=WHITE):
            """the outline as walls. open_ = rectangles (u0, u1, d0, d1) left out (carports). Faces in `sides` get only the listed openings"""
            p = P.poly
            for r in open_: p = p.difference(P.rect(*r).buffer(.05, join_style=2))
            if p.geom_type != 'Polygon': p = max(v.geoms(p), key=lambda g: g.area)
            P.body = orient(p.simplify(.25)); P.e, P.wall = e, wall; P.faces = {'F': [], 'L': [], 'R': []}
            cs = list(P.body.exterior.coords)
            for a, b in zip(cs, cs[1:]):
                f = P.h.face(a, b)
                if f.L < .5: continue
                nu, nd = f.n[0] * P.t[0] + f.n[1] * P.t[1], f.n[0] * P.away[0] + f.n[1] * P.away[1]
                k = 'F' if nd < -.7 else 'L' if nu < -.7 else 'R' if nu > .7 else None
                if k: P.faces[k].append((a, b))
            done = {tuple(round(q, 2) for q in (*a, *b)) for k in sides for a, b in P.faces[k]}
            def fs(f, mid):
                a = f.a; b = f.p(f.L, 0)[:2]
                return tuple(round(q, 2) for q in (*a, *b)) in done
            P.h.krop(p, e, wall, [(.95, 2.15)], sp=4.2, w=1.3, nx=2, nz=1, frame=frame, fs=fs)

        def at(P, side, x):
            """the face on that side which holds position x (u for the front, d for the sides), and s on it"""
            best = None
            for a, b in P.faces[side]:
                (ua, da), (ub, db) = P.ud(a), P.ud(b); i = 0 if side == 'F' else 1
                p0, p1 = sorted(((ua, da)[i], (ub, db)[i])); miss = max(p0 - x, x - p1, 0)
                depth = (da + db) / 2 if side == 'F' else (ua + ub) / 2 * (1 if side == 'L' else -1)
                if not best or (miss, depth) < best[0]: best = ((miss, depth), a, b)
            _, a, b = best; f = P.h.face(a, b); ua, da = P.ud(a)
            s = x - ua if side == 'F' else da - x if side == 'L' else x - da
            return f, s

        def win(P, x, w, z0=.95, z1=2.15, nx=2, frame=WHITE, side='F', sill=STONE, shut=None):
            f, s = P.at(side, x); s = min(max(s, w / 2 + .1), f.L - w / 2 - .1)
            if sill: f.box(s - w / 2 - .06, s + w / 2 + .06, z0 - .1, z0, sill, .08)
            f.window(s, z0, z1, w, nx, 1, frame, .07)
            if shut:
                for k in (-1, 1): m = s + k * (w / 2 + .32); f.box(m - .26, m + .26, z0 - .05, z1 + .05, shut, .06)

        def door(P, x, w=1.0, c=DWOOD, frame=WHITE, side='F', light=True, z=2.15):
            f, s = P.at(side, x); f.rect(s - w / 2 - .07, s + w / 2 + .07, 0, z + .07, frame, .05); f.rect(s - w / 2, s + w / 2, .05, z, c, .065)
            if light: f.rect(s - .14, s + .14, .9, z - .2, GLASS, .08)

        def panel(P, x, w, z0, z1, c, side='F', o=.04, ribs=0):
            f, s = P.at(side, x); f.rect(s - w / 2, s + w / 2, z0, z1, c, o)
            for i in range(1, ribs): q = s - w / 2 + w * i / ribs; f.rect(q - .015, q + .015, z0, z1, tuple(k * .55 for k in c), o + .01)

        def speckle(P, sides='FL', n=14):
            """the darker bricks scattered through a mottled wall"""
            R = random.Random(P.seed)
            for k in sides:
                for a, b in P.faces[k]:
                    f = P.h.face(a, b)
                    for _ in range(int(f.L * n)):
                        s = R.uniform(.1, max(.11, f.L - .35)); z = .075 * R.randrange(1, int(P.e / .075) - 1); g = R.uniform(.45, .7)
                        f.rect(s, s + R.choice((.11, .23)), z, z + .065, tuple(q * g for q in P.wall[:3]), .012)

        def roof(P, u0, u1, d0, d1, c, r=1.6, ridge='x', hip=False, wall=None, ov=.45, e=None):
            e = e or P.e
            q = [P.xy(u0, d0), P.xy(u1, d0), P.xy(u1, d1), P.xy(u0, d1)] if ridge == 'x' else [P.xy(u1, d0), P.xy(u1, d1), P.xy(u0, d1), P.xy(u0, d0)]
            P.h.tag(q, e, r, c, (1, 1) if hip else (0, 0), wall=wall or P.wall, ov=ov)
            P.h.solid.append(Polygon(q).buffer(-.05))

        def flat(P, u0, u1, d0, d1, fascia=DWOOD, e=None, top=DGR, ov=.25):
            e = e or P.e; q = [P.xy(u0, d0), P.xy(u1, d0), P.xy(u1, d1), P.xy(u0, d1)]
            P.h.quad([(*p, e + .2) for p in q], top, True)
            for i in range(4):
                f = P.h.face(q[i], q[(i + 1) % 4]); f.box(-ov, f.L + ov, e - .08, e + .22, fascia, ov, 0)
                P.h.ned([f.p(-ov, e - .08, 0), f.p(f.L + ov, e - .08, 0), f.p(f.L + ov, e - .08, ov), f.p(-ov, e - .08, ov)])

        def carport(P, u0, u1, d0, d1, fascia=DWOOD, back=None, e=2.45):
            for u in (u0 + .15, u1 - .15):
                for d in (d0 + .15, d1 - .15): P.block(u - .06, u + .06, d - .06, d + .06, 0, e, fascia)
            if back: P.block(u0, u1, d1 - .2, d1, 0, e, back)
            P.flat(u0, u1, d0, d1, fascia, e, ov=.15)

        def chimney(P, u, d, z0, z1, c, w=.55):
            q = [P.xy(u - w / 2, d - w / 2), P.xy(u + w / 2, d - w / 2), P.xy(u + w / 2, d + w / 2), P.xy(u - w / 2, d + w / 2)]; P.h.block(q, z0, z1, c, DGR)

        def block(P, u0, u1, d0, d1, z0, z1, c, top=None):
            P.h.block([P.xy(u0, d0), P.xy(u1, d0), P.xy(u1, d1), P.xy(u0, d1)], z0, z1, c, top)

        # ---------------- the garden
        def ground(P, u0, u1, d0, d1, c): v.YARDS.append((P.rect(u0, u1, d0, d1), c))
        def hedge(P, a, b, z, c=GRN, w=.7, taet=9): P.seed += 1; haek(P.h, P.xy(*a), P.xy(*b), w, z, P.seed, c, taet)
        def low(P, a, b, z, c=WALL, w=.3):                # a low wall of blocks, joints and coping
            f = bar(P.h, P.xy(*a), P.xy(*b), w, z, c, tuple(k * 1.15 for k in c[:3])); R = random.Random(P.seed)
            for g in (f, P.h.face(P.xy(*b), P.xy(*a))):
                for j in range(int(z / .16) + 1):
                    s = R.uniform(0, .4)
                    while s < g.L - .02: g.rect(s, s + .02, j * .16, min(z, (j + 1) * .16), tuple(k * .6 for k in c[:3]), w / 2 + .004); s += R.uniform(.35, .6)
        def bush(P, u, d, r, z, c=GRN):
            P.seed += 1; haek(P.h, P.xy(u - r * .8, d), P.xy(u + r * .8, d), r * 1.3, z * .72, P.seed, c, 14); P.seed += 1
            haek(P.h, P.xy(u - r * .4, d), P.xy(u + r * .4, d), r * .8, z, P.seed, c, 18)
        def shrubs(P, u0, u1, d, cols, r=.45, z=.7, step=1.3):
            u = u0; i = 0; R = random.Random(P.seed)
            while u <= u1: P.bush(u, d + R.uniform(-.2, .3), r * R.uniform(.8, 1.15), z * R.uniform(.75, 1.2), cols[i % len(cols)]); u += step; i += 1
        def conifer(P, u, d, z, r=.9, c=DGRN):
            for k, (rr, zz) in enumerate(((1, .35), (.78, .6), (.52, .82), (.24, 1.0))):
                P.seed += 1; haek(P.h, P.xy(u - r * rr * .7, d), P.xy(u + r * rr * .7, d), r * rr * 1.4, z * zz, P.seed, c, 11)
        def tree(P, u, d, s): P.h.trees = list(getattr(P.h, 'trees', [])) + [(*P.xy(u, d), s)]
        def bins(P, u, d, n=2):
            for i in range(n): P.block(u + i * .72, u + i * .72 + .6, d, d + .7, .08, 1.1, (.025, .03, .03), (.04, .045, .045))
        def postbox(P, u, d, c=(.03, .032, .035)):
            P.block(u - .03, u + .03, d - .03, d + .03, 0, .9, (.3, .3, .3)); P.block(u - .2, u + .2, d - .15, d + .15, .9, 1.35, c)
        def slabs(P, u0, u1, d0, d1):
            """concrete flags with grass in the joints"""
            R = random.Random(P.seed); d = d0; P.ground(u0, u1, d0, d1, (96, 108, 72))
            while d < d1 - .3:
                u = u0
                while u < u1 - .3:
                    w = min(u1 - u, .62); g = R.uniform(.85, 1.1)
                    P.h.quad([(*P.xy(a, b), .035) for a, b in ((u + .03, d + .03), (u + w - .03, d + .03), (u + w - .03, min(d1, d + .6) - .03), (u + .03, min(d1, d + .6) - .03))], (.21 * g, .205 * g, .19 * g))
                    u += .62
                d += .6

    return Plot

def build(v):
    T_ = []; Plot = plotter(v, v.ROADS[30082204], 'Tunøvej', T_)

    # ====================== odd numbers ======================
    # nr. 1: hipped black tiles, brown garage with flat roof on the right, conifer in a gravel bed, hedge on the left
    P = Plot(614431146, 1); P.walls(YB, sides='F', frame=DARK)
    P.roof(0, 11.2, 8.8, 25.4, BLK, 1.9, 'd', hip=True); P.flat(11.2, 14.7, 9.4, 17.2, BROWN)
    P.win(2.4, 1.6, frame=DWOOD); P.panel(6.9, 2.0, 0, 2.3, (.05, .035, .03)); P.door(6.6, 1.0, BROWN, DWOOD)
    P.panel(13.4, 2.3, 0, 2.3, BROWN, ribs=12); P.door(11.75, .8, BROWN, DWOOD)
    P.ground(11.0, 15.0, 4.8, 9.5, ASPH); P.ground(3.5, 10.8, 5.2, 8.6, LGRAV)
    P.low((-.5, 5.4), (4.6, 5.4), .35); P.hedge((-.5, 5.9), (4.3, 5.9), 1.25); P.hedge((-.5, 5.9), (-.5, 9.5), 1.3)
    P.conifer(9.6, 6.6, 4.2, 1.1); P.bush(7.8, 6.3, .8, .7); P.postbox(5.2, 5.3)

    # nr. 3: hipped black tiles, big yellow chimney, dark shutters, covered entrance on the left, drive on the left
    P = Plot(614427792, 3); P.walls(YB, sides='F', frame=DARK)
    P.roof(4.6, 15.7, 8.5, 27.6, BLK, 2.0, 'd', hip=True); P.flat(0, 4.8, 26.5, 35.1); P.chimney(11.2, 14.5, 3.4, 5.6, YB[:3], .9)
    P.door(5.6, 1.0, DWOOD, DWOOD); P.win(9.0, 1.5, frame=DWOOD, shut=DWOOD); P.win(13.4, 1.5, frame=DWOOD, shut=DWOOD)
    P.panel(2.4, 3.4, 0, 2.2, BROWN, ribs=10)
    P.block(4.6, 4.75, 7.9, 8.05, 0, 2.6, DWOOD)
    P.ground(0, 4.0, 4.8, 26.5, PAVER)
    P.low((4.4, 5.5), (16.0, 5.5), .3); P.shrubs(5.2, 8.0, 6.2, (OLIVE, GRN), .55, .75); P.bush(13.6, 6.6, 1.0, 1.3); P.bush(15.2, 6.0, .6, .8, BEECH)
    P.postbox(.1, 5.3); P.hedge((-.4, 6.0), (-.4, 20), 1.5)

    # nr. 5: from Jan's picture. Gable to the street, mottled yellow-brown brick, slab drive on the left, lavender along the front
    P = Plot(614431772, 5); P.walls(YD, sides='FL', frame=DARK)
    P.roof(2.8, 11.45, 8.5, 32.7, GBR, 2.35, 'd', ov=.6); P.flat(0, 2.8, 24.0, 32.7, GRY)
    P.win(4.95, 1.65, .85, 2.2, nx=1, frame=DWOOD); P.win(7.05, .85, 1.45, 2.2, nx=1, frame=DWOOD)
    P.panel(7.1, 8.5, 2.22, 2.29, DWOOD, o=.05)
    for d, w, z0 in ((11.0, .9, .95), (15.5, 1.5, .95), (18.5, 1.5, .95), (22.0, .8, 1.3)): P.win(d, w, z0, 2.15, side='L', frame=DARK)
    P.door(13.2, 1.0, DWOOD, side='L')
    P.door(1.4, 1.05, WH, (.6, .6, .58)); P.speckle('FL'); P.chimney(7.1, 17, 4.4, 5.5, (.24, .07, .04), .45)
    P.slabs(-.2, 2.7, 4.8, 24.0); P.bins(2.95, 6.3); P.postbox(3.9, 5.6)
    P.shrubs(4.6, 12.0, 5.5, (LAV, (.085, .105, .06), LAV, (.11, .12, .085)), .42, .48, .6); P.bush(9.3, 7.9, .7, 1.5, DGRN)
    P.hedge((-.9, 6.0), (-.9, 22), 1.3, DGRN, .9); P.conifer(-1.0, 19, 4.5, 1.0)

    # nr. 7: long front, door with side light, three narrow slits, one big window, carport on the right
    P = Plot(614431647, 7); P.walls(YB, open_=[(15.45, 19.3, 9.5, 23.3)], sides='F', frame=DARK)
    P.roof(0, 15.45, 8.5, 18.5, BLK, 1.75); P.carport(15.5, 19.2, 9.9, 18.5, BLACK, back=DWOOD)
    P.door(5.6, 1.0, BLACK, DARK); P.panel(6.45, .45, .1, 2.15, GLASS, o=.07)
    for u in (7.25, 7.75, 8.25): P.win(u, .22, 1.25, 2.1, nx=1, frame=DARK, sill=None)
    P.win(10.6, 1.7, .9, 2.15, nx=1, frame=BLACK)
    P.ground(0, 15.3, 4.9, 8.5, SOIL); P.ground(4.4, 6.6, 4.8, 8.5, PAVER); P.ground(15.3, 19.2, 4.8, 9.9, PAVER)
    P.low((0, 5.2), (4.3, 5.2), .2); P.low((6.7, 5.2), (15.0, 5.2), .2)
    for u in (2.0, 9.6, 12.8):
        P.block(u - .7, u + .7, 5.9, 7.1, 0, .25, (.3, .28, .25), (.09, .06, .04)); P.bush(u, 6.5, .45, 1.0, RED if u > 9 else OLIVE)
    P.shrubs(3.2, 4.2, 6.6, (GRN,), .4, .6); P.shrubs(7.6, 8.8, 5.8, (GRN, OLIVE), .45, .6); P.shrubs(11.0, 14.4, 5.9, (GRN, YEL), .45, .55)
    P.hedge((-.3, 5.6), (-.3, 15), 1.7); P.hedge((15.0, 5.8), (15.0, 9.6), 1.5)

    # nr. 9: pale yellow brick, black gable roof, dark window band and two black doors, chimney to the right
    P = Plot(614431007, 9); P.walls(YL, sides='F', frame=DARK)
    P.roof(0, 14.0, 8.6, 17.3, BLK, 1.9, wall=DWOOD); P.flat(13.2, 19.0, 11.8, 19.7); P.chimney(14.3, 13.0, 0, 5.3, YB[:3], .6)
    P.panel(4.6, 6.4, 1.32, 2.3, BLACK)
    P.win(2.6, 2.3, 1.4, 2.2, nx=3, frame=BLACK, sill=None); P.door(4.55, 1.1, BLACK, DARK); P.win(5.9, 1.1, 1.4, 2.2, nx=1, frame=BLACK, sill=None); P.door(7.15, 1.1, BLACK, DARK)
    P.ground(0, 13.5, 4.9, 8.6, SOIL); P.ground(13.8, 18.5, 4.8, 11.8, PAVER)
    P.low((0, 5.3), (13.4, 5.3), .25, LWALL); P.shrubs(1.0, 12.4, 6.4, (OLIVE, RED, GRN, (.11, .06, .02), OLIVE, GRN, YEL, RED, DGRN), .5, .85, 1.4)
    P.hedge((-.6, 5.6), (-.6, 14), 1.9); P.postbox(15.3, 5.3, (.6, .6, .6))
    P.block(14.2, 19.4, 11.0, 11.12, 0, 1.7, (.09, .045, .025))

    # nr. 11: one and a half storeys, steep dark tiles with a skylight, stone wall and flower bed, carport on the right
    P = Plot(614428270, 11); P.walls(YB, open_=[(14.35, 18.4, 8.2, 16)], sides='F', frame=DARK)
    P.roof(0, 14.35, 8.5, 21.8, BLK, 4.3, wall=YB); P.carport(14.4, 18.2, 9.4, 16.0, (.55, .55, .53), back=YB)
    for u, w, z0 in ((4.2, 1.3, .9), (7.3, 1.2, .9), (13.0, 1.4, .9)): P.win(u, w, z0, 2.15, frame=DWOOD)
    P.door(9.7, 1.0, DWOOD, DWOOD); P.win(11.4, .6, 1.45, 2.1, nx=1, frame=DWOOD)
    k = 4.3 / 6.65; zr = lambda d: 2.75 + k * (d - 8.5) + .09
    P.h.slope([(*P.xy(a, b), zr(b)) for a, b in ((7.4, 11.6), (8.5, 11.6), (8.5, 12.8), (7.4, 12.8))], (.7, .7, .68))
    P.h.slope([(*P.xy(a, b), zr(b) + .02) for a, b in ((7.5, 11.7), (8.4, 11.7), (8.4, 12.7), (7.5, 12.7))], (.12, .16, .2))
    P.low((-.8, 5.3), (14.0, 5.3), .7, (.14, .13, .12), .4); P.ground(-.6, 14.0, 5.3, 8.5, SOIL); P.ground(14.2, 18.4, 4.8, 9.6, PAVER)
    P.shrubs(.2, 13.4, 6.2, (GRN, RED, OLIVE, GRN, (.2, .07, .05), DGRN), .55, .95, 1.1)
    P.block(-.9, -.75, 5.6, 14, 0, 1.5, (.06, .035, .022))

    # nr. 13: long low yellow house with white windows, grey roof, carport on the left
    P = Plot(614430047, 13); P.walls(YB, open_=[(-.2, 4.1, 8, 20)], sides='F')
    P.roof(4.1, 20.8, 9.2, 17.9, (.13, .13, .14), 1.15, wall=DWOOD); P.carport(.2, 4.1, 10.2, 19.0, BLACK)
    for u, w, nx in ((6.1, 1.2, 2), (9.3, 2.4, 3), (12.5, 1.3, 2), (16.4, 1.3, 2)): P.win(u, w, 1.15, 2.2, nx=nx)
    P.door(14.2, .9, WH, WH)
    P.ground(0, 4.2, 4.8, 19, ASPH); P.ground(13.5, 14.9, 4.8, 9.2, PAVER)
    P.bush(11.6, 6.6, 1.1, 1.7, (.09, .08, .03)); P.bush(15.8, 6.5, 1.1, 2.3, DGRN); P.bush(18.0, 6.3, .9, 1.1, OLIVE); P.tree(19.8, 8.0, 1.0); P.conifer(22.0, 6.8, 4.5, 1.2)
    P.postbox(3.9, 5.3, (.6, .6, .6))

    # nr. 15: two flat-roofed wings in yellow brick with red-brown fascia, big windows, carport, clipped hedge
    P = Plot(614431223, 15); P.walls(YB, sides='F')
    P.flat(.3, 7.8, 10.8, 23.4, FASC); P.flat(10.4, 19.5, 8.2, 23.5, FASC); P.flat(7.7, 10.5, 14.7, 23.0, FASC)
    P.panel(3.7, 3.7, .05, 2.3, WH); P.win(2.5, 1.1, .7, 2.2, nx=1, sill=None); P.door(3.8, 1.0, WH, WH); P.win(5.0, 1.0, .7, 2.2, nx=1, sill=None)
    P.win(12.7, 2.4, .7, 2.25, nx=3); P.win(16.8, 3.0, .7, 2.25, nx=4); P.door(9.0, 1.0, DWOOD)
    P.carport(-3.6, .2, 11.5, 18.0, DWOOD)
    P.ground(-3.6, 7.6, 4.8, 10.7, PAVER); P.hedge((7.9, 5.6), (23.0, 5.6), 1.15, (.08, .085, .022), .9)
    P.postbox(8.4, 4.95, (.55, .55, .55)); P.bush(13.4, 7.0, .9, 1.7, RED); P.bush(19.0, 6.9, 1.0, 1.4, OLIVE); P.hedge((-4.2, 5.6), (-4.2, 18), 1.4)

    # ====================== even numbers ======================
    # nr. 2: set far back. White gable with a glass front to the street, long paved drive with a brick post, clipped shrubs
    P = Plot(614430138, 2); P.walls(YB, sides='F')
    P.roof(3.0, 13.4, 22.1, 38.9, GRY, 2.1, 'd', wall=WH); P.roof(4.5, 12.7, 18.4, 22.3, GRY, 1.75, 'd', wall=WH, ov=.35); P.flat(0, 3.2, 35.7, 45.1)
    P.panel(8.6, 8.0, .25, 2.75, WH)
    for i in range(6): P.win(5.3 + i * 1.32, 1.18, .45, 2.55, nx=1, sill=None)
    f, s = P.at('F', 8.6)
    for k in (-1, 1): f.poly([(s, 2.95), (s + k * 2.6, 2.95), (s, 4.05)] if k > 0 else [(s + k * 2.6, 2.95), (s, 2.95), (s, 4.05)], GLASS, .06)
    f.rect(s - .06, s + .06, 2.9, 4.1, WH, .08)
    P.ground(0, 3.9, 4.8, 35.7, PAVER); P.ground(3.9, 6, 14, 18.4, PAVER)
    P.block(3.9, 4.5, 5.2, 5.7, 0, 1.15, (.3, .11, .055), (.3, .11, .055))   # brick post with the number
    P.block(4.05, 4.35, 5.17, 5.2, .55, .95, WH)
    P.low((4.8, 5.5), (16, 5.5), .28, (.13, .115, .095)); P.shrubs(5.3, 15.5, 6.5, (GRN,), .55, .85, 1.6); P.shrubs(5.6, 7.0, 10, (GRN,), .6, 1.1, 1.4)

    # nr. 4: gable to the street on the left, glazed porch to the right, stone wall and lawn
    P = Plot(614431626, 4); P.walls(YB, sides='F', frame=DARK)
    P.roof(3.0, 11.7, 13.7, 32.1, DGR, 2.2, 'd'); P.roof(11.6, 17.8, 15.6, 22.5, DGR, 1.5, wall=DWOOD); P.flat(0, 3.2, 28.3, 38.1)
    P.win(5.2, 2.0, .95, 2.15, frame=DWOOD); P.win(9.0, 1.8, 1.35, 2.1, nx=3, frame=DWOOD)
    P.panel(14.6, 5.4, .05, 2.4, BLACK)
    for u in (12.9, 14.6, 16.3): P.win(u, 1.4, .2, 2.25, nx=1, frame=DARK, sill=None)
    P.low((2.6, 5.4), (18.0, 5.4), .55, (.13, .11, .085)); P.shrubs(3.3, 6.5, 6.3, (OLIVE, GRN), .6, .9); P.bush(9.4, 6.4, 1.0, .9, DGRN); P.bush(12.4, 6.2, .7, .8, RED); P.shrubs(14.2, 17.0, 6.2, (GRN, (.11, .06, .02)), .5, .65)

    # nr. 6: behind a tall clipped hedge, white double garage at the end of a gravel drive
    P = Plot(614430460, 6); P.walls(YB, sides='F', frame=DARK)
    P.roof(5.6, 12.6, 13.8, 40.5, DGR, 1.9, 'd'); P.flat(0, 5.7, 31.1, 40.6, DGR)
    P.win(7.6, 1.7, .95, 2.15, frame=DWOOD); P.win(10.4, 1.4, 1.35, 2.05, nx=2, frame=DWOOD)
    for u in (1.55, 4.15): P.panel(u, 2.4, 0, 2.25, WH, ribs=2)
    P.ground(.2, 5.4, 4.8, 31.1, GRAVEL); P.ground(5.4, 12.6, 4.8, 13.8, PAVER)
    P.hedge((-6.5, 5.6), (-.1, 5.6), 1.75, GRN, .9); P.hedge((-.1, 5.6), (-.1, 29), 1.6); P.hedge((5.6, 6.0), (5.6, 12.5), .9)
    P.bins(9.6, 5.3, 3); P.tree(-4.0, 11, .8); P.conifer(-2.5, 20, 6, 1.6)

    # nr. 8: mostly hidden. Low house with a glazed front and dark hipped roof behind the copper beech (guessed)
    P = Plot(614430503, 8); P.walls(YB, sides='F', frame=DARK)
    P.roof(0, 8.8, 17.0, 40.3, DGR, 1.7, 'd', hip=True); P.roof(8.7, 20.2, 29.2, 44.0, DGR, 1.6, hip=True)
    P.panel(4.2, 7.4, .4, 2.35, BLACK)
    for i in range(6): P.win(1.1 + i * 1.22, 1.1, .5, 2.3, nx=1, frame=DARK, sill=None)
    P.low((0, 5.4), (13.2, 5.4), .25); P.shrubs(.8, 12.6, 6.4, ((.11, .06, .02), OLIVE, GRN, RED, OLIVE, GRN, YEL, GRN), .8, 1.25, 1.55)
    P.tree(10.0, 10.5, 1.7); P.tree(1.5, 9.5, 1.15)
    P.ground(13.6, 16.6, 4.8, 29, GRAVEL); P.hedge((17.0, 5.6), (21.0, 5.6), 1.55, GRN, .9); P.hedge((17.0, 5.6), (17.0, 17), 1.55)
    P.postbox(18.5, 5.0)

    # nr. 10: set back up a drive with two wheel tracks, open carport, stone wall (house guessed)
    P = Plot(614429833, 10); P.walls(CR, open_=[(10.95, 17.3, 17.5, 23.0)], sides='F', frame=DARK)
    P.roof(0, 11.0, 25.3, 34.3, GRY, 1.3); P.roof(11.0, 17.2, 23.0, 38.4, GRY, 1.3, 'd'); P.carport(11.0, 17.2, 17.9, 23.0, DWOOD, back=(.05, .05, .055))
    P.ground(12.0, 12.8, 4.8, 18, PAVER); P.ground(14.2, 15.0, 4.8, 18, PAVER)
    P.low((-1, 5.4), (10.8, 5.4), .65, (.13, .115, .095), .45); P.low((16.0, 5.4), (18.5, 5.4), .65, (.13, .115, .095), .45)
    P.bush(7.0, 8.0, 1.4, 2.4); P.shrubs(.2, 4.6, 7.0, (OLIVE, (.09, .13, .03), DGRN), .9, 1.3, 2.0); P.hedge((17.6, 6), (17.6, 17), 1.6); P.bush(18.6, 6.6, 1.2, 2.0, DGRN)

    # nr. 12: raised bed behind a stone wall, a group of conifers, drive on the right; pale flat-roofed house behind
    P = Plot(614431536, 12); P.walls(B(.55, .50, .36), e=3.3, sides='F', frame=DARK)
    P.flat(0, 10.1, 15.8, 33.9, (.45, .45, .42)); P.flat(0, 13.8, 29.2, 37.9, (.45, .45, .42), e=3.32)
    P.win(5.0, 4.0, 1.0, 2.6, nx=4, frame=DWOOD)
    P.low((-1, 5.5), (10.4, 5.5), .75, LWALL, .4); P.block(-.8, 10.2, 5.7, 11.5, 0, .55, (.11, .085, .065), (.12, .095, .07))
    P.ground(10.6, 13.8, 4.8, 29, PAVER)
    for u, z in ((4.8, 3.6), (6.3, 4.0), (7.8, 3.9), (9.3, 3.5)): P.conifer(u, 12.4, z, 1.0, (.04, .06, .025))
    P.shrubs(.0, 9.4, 6.2, ((.2, .09, .08), OLIVE), .3, .8, 1.5); P.hedge((14.4, 6), (14.4, 22), 1.7)

    # nr. 14: two storeys clad in dark wood, flat roof, balcony along the front
    P = Plot(614427879, 14); P.walls((.09, .058, .038), e=5.3, sides='F', frame=DARK)
    P.flat(3.5, 16.5, 19.6, 32.8, DWOOD); P.flat(0, 7.6, 28.0, 37.3, DWOOD, e=5.28)
    for u in (6.0, 9.6, 13.4): P.win(u, 2.0, .9, 2.2, frame=DARK); P.win(u, 2.4, 3.05, 4.85, nx=3, frame=DARK)
    f, s = P.at('F', 9.6); f.box(.2, f.L - .2, 2.6, 2.8, (.12, .08, .05), 1.2); f.box(.2, f.L - .2, 3.65, 3.78, (.12, .08, .05), 1.25, 1.12)
    for i in range(int((f.L - .4) / .9) + 1): x = .2 + i * .9; f.box(x, x + .08, 2.8, 3.66, (.12, .08, .05), 1.22, 1.14)
    P.low((-1, 5.6), (13, 5.6), .5, (.2, .19, .17), .5); P.shrubs(0, 12, 8.0, (GRN, OLIVE, DGRN, GRN), .9, 1.3, 2.1); P.ground(14, 19, 4.8, 20, GRAVEL)

    # nr. 16: pale brick with a brown wooden gable, long garden wall, brown garage on the left
    P = Plot(614430994, 16); P.walls(CR, sides='F')
    P.roof(15.4, 24.7, 9.2, 29.4, DGR, 2.1, 'd', wall=WOOD, ov=.55); P.roof(0, 15.4, 25.7, 31.0, DGR, 1.3)
    P.win(21.8, 2.2, .95, 2.2)
    P.block(0, 15.6, 9.8, 10.05, 0, 1.85, CR[:3], (.3, .28, .25))
    P.block(-4.0, 0, 9.8, 15.5, 0, 2.45, CR[:3]); P.flat(-4.0, 0, 9.8, 15.5, BROWN, e=2.45)
    P.block(-3.5, -.9, 9.73, 9.8, 0, 2.15, BROWN)
    P.block(19.0, 20.6, 8.6, 9.0, .42, .48, WOOD); P.block(19.0, 20.6, 8.95, 9.05, .48, .9, WOOD)
    P.low((-4, 5.4), (25, 5.4), .5, WWALL, .35); P.shrubs(-3.5, 7, 5.95, (LAV, OLIVE, LAV), .5, .45, 1.1); P.shrubs(18, 24, 5.95, (LAV, OLIVE), .55, .5, 1.1); P.shrubs(3, 9, 9.2, (OLIVE, GRN), .7, 1.6, 1.9)
    P.hedge((25.4, 6), (25.4, 20), 1.7, (.07, .075, .025))

    # nr. 18: black panels and a long row of windows, white door and pale brick, tall thuja hedge on the left
    P = Plot(614431748, 18); P.walls(CR, open_=[(15.3, 23.7, 9.0, 18.0)], sides='F')
    P.roof(0, 15.2, 8.8, 18.1, BLK, 1.0, wall=DWOOD); P.roof(0, 7.8, 18.1, 25.0, BLK, 1.0, 'd', wall=DWOOD); P.carport(15.3, 23.5, 9.8, 17.9, DWOOD, back=BROWN)
    P.panel(3.6, 7.2, 0, 2.4, BLACK)
    for u in (.95, 2.7, 4.45, 6.2): P.win(u, 1.55, 1.15, 2.3, nx=1, frame=BLACK, sill=None); P.panel(u, 1.35, 1.2, 1.65, (.7, .7, .66), o=.11)
    P.door(7.9, 1.05, WH, (.6, .6, .58)); P.win(9.6, .65, 1.35, 1.95, nx=1, sill=None); P.win(12.1, .65, 1.35, 1.95, nx=1, sill=None)
    P.panel(13.95, 2.3, 0, 2.4, BLACK); P.win(13.95, 2.0, 1.0, 2.3, nx=3, frame=BLACK, sill=None)
    P.ground(0, 15.2, 5.3, 8.8, (86, 86, 88)); P.ground(8.0, 9.8, 4.8, 8.8, LGRAV); P.ground(15.3, 23.5, 4.8, 17.9, PAVER)
    P.low((-1.0, 5.3), (7.8, 5.3), .5, LWALL, .4); P.low((10.2, 5.3), (15.0, 5.3), .5, LWALL, .4)
    P.hedge((-7.0, 6.2), (-.2, 6.2), 2.1, THUJA, 1.3, 14); P.hedge((-.7, 6.4), (-.7, 12), 2.1, THUJA, .9, 14)
    for u in (3.0, 4.2, 5.4, 11.4, 13.6): P.block(u, u + .4, 6.6, 7.0, 0, .4, BLACK); P.bush(u + .2, 6.8, .28, .7, (.2, .05, .02) if u > 11 else GRN)
    P.postbox(10.6, 4.95, (.45, .45, .45))

    for P in T_:
        trees = getattr(P.h, 'trees', None); P.h.slut()
        if trees: P.h.trees = trees
