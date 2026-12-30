# Enighedsvej fra Oestre Alle mod syd til Sakskoebingbroen, hus for hus. Street View by Google, October 2025, used only as reference.
# Each house takes its footprint from OpenStreetMap (the rectangle round the outline); what it looks like is read off the pictures.
# Guessed: all backs and yards, heights (by eye), and the houses south of no. 78, which stand behind hedges.
import json, math, os, random
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union
import geo, grave

WAYS = (492843388, 25334551, 666321991, 666321989)

def build(G):
    P, B, WHITE, W, DARK, BLACK, TILE, STONE, GLASS = G.P, G.B, G.WHITE, G.WHITE, G.DARK, G.BLACK, G.TILE, G.STONE, G.GLASS
    els = {e['id']: e for e in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'by_osm.json')))['elements'] if e['type'] == 'way' and ('building' in e.get('tags', {}) or e['id'] in WAYS)}
    line = []
    for i in WAYS:
        p = [geo.xy(q) for q in els[i]['geometry']]
        if line and math.dist(line[-1], p[0]) > 1: p = p[::-1]
        line += p[1:] if line else p
    L = LineString(line)
    RED, DRED, ORED, BROWN, YEL = B(.38, .13, .085), B(.27, .085, .06), B(.47, .19, .11), B(.26, .125, .09), B(.46, .35, .21)
    PINK, ORANGE, OCHRE = B(.50, .24, .17), (.66, .33, .09), (.55, .36, .11)
    CREAM, PALE, GREY, LGREY, GREYW, BOARD = (.74, .62, .36), (.66, .62, .46), (.47, .46, .42), (.60, .61, .61), (.66, .66, .64), (.055, .065, .07)
    BT, RT, MT, FELT = (.05, .055, .065), (.42, .12, .06), (.24, .09, .055), (.085, .085, .09)
    H = []

    def frame(i, cut=None):
        """front a -> b (left to right seen from the street) and depth of the outline's rectangle; cut = the part of the front to use"""
        poly = Polygon(i if isinstance(i, list) else [geo.xy(q) for q in els[i]['geometry']]).buffer(0)   # an id, or the corners of one part
        c = list(poly.minimum_rotated_rectangle.exterior.coords)[:4]
        k = min(range(4), key=lambda j: L.distance(LineString([c[j], c[(j + 1) % 4]]).centroid))
        a, b = c[k], c[(k + 1) % 4]; back = (c[(k + 2) % 4], c[(k + 3) % 4]); D = math.dist(b, back[0])
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); q = L.interpolate(L.project(Point(m))); d = (m[0] - q.x, m[1] - q.y)        # from the street to the house
        left = (-d[1], d[0])
        if (b[0] - a[0]) * left[0] + (b[1] - a[1]) * left[1] > 0: a, b = b, a
        if cut: x0, x1 = cut; at = lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); a, b = at(x0), at(x1)
        return poly, a, b, D

    def villa(name, i, cut=None, D=None, F=None, Ls=None, R=None, Bk=None, **kw):
        poly, a, b, dd = frame(i, cut)
        h = G.villa(name, a, b, D or dd, F, Ls, R, Bk, **kw); h.clear = unary_union([h.foot, poly.buffer(.3)]); h.a, h.b = a, b; H.append(h); return h

    # ------------------------------------------------ small parts
    def chimney(h, x, t, z0, z1, c=None):
        f = h.F[0]; h.block([f.p(x - .3, 0, -t + .3)[:2], f.p(x + .3, 0, -t + .3)[:2], f.p(x + .3, 0, -t - .3)[:2], f.p(x - .3, 0, -t - .3)[:2]], z0, z1, c or B(.3, .1, .07), (.1, .1, .1))
    def skylights(h, xs, t=1.3, w=.8, hh=.9):
        f = h.F[0]
        for x in xs:
            z0, z1 = h.zr(t) + .08, h.zr(t + hh) + .08
            h.slope([f.p(x - w / 2, z0, -t), f.p(x + w / 2, z0, -t), f.p(x + w / 2, z1, -t - hh), f.p(x - w / 2, z1, -t - hh)], (.05, .07, .09))
    def front_gable(h, x0, x1, rise, wall, roof, trim=WHITE, up=.0, win=None, ring=False):
        """a gable that rises from the front wall, with its own little roof running back into the main one"""
        f = h.F[0]; e = h.e; m = (x0 + x1) / 2; z1 = e + up; top = z1 + rise
        if up: f.rect(x0, x1, e, z1, wall, .05)
        f.poly([(x0, z1), (x1, z1), (m, top)], wall, .05)
        d = max(1.0, h.inv(min(top, e + h.r - .05)))
        for s, x in ((-1, x0), (1, x1)):
            q = [f.p(x + s * .2, z1 - .05, .2), f.p(m, top + .1, .2), f.p(m, top + .1, -d), f.p(x + s * .2, z1 - .05, -max(.3, h.inv(z1)))]
            h.slope(q if s < 0 else q[::-1], roof)
        if trim:
            for s, x in ((-1, x0), (1, x1)):
                f.poly([(x + s * .22, z1 - .08), (x + s * .02, z1 - .08), (m, top - .1), (m, top + .12)], trim, .23)
            if up: f.box(x0 - .1, x1 + .1, z1 - .12, z1 + .02, trim, .12)
        if ring: f.poly([(m + .28 * math.cos(math.pi * i / 6), z1 + rise * .38 + .28 * math.sin(math.pi * i / 6)) for i in range(12)], trim or WHITE, .08)
        for x, z0, zt, w, nx, nz in win or []: f.window(x, z0, zt, w, nx, nz, WHITE, .08, .09)
    def windows(f, xs, w, z0, z1, nx=2, nz=2, fr=WHITE, sill=STONE, o=None):
        for x in xs:
            if sill: f.box(x - w / 2 - .07, x + w / 2 + .07, z0 - .12, z0, sill, .09, 0)
            f.window(x, z0, z1, w, nx, nz, fr, .08)
    def door(h, f, x, z0, c=WHITE, steps=True, w=1.0, glass=True):
        f.rect(x - w / 2 - .1, x + w / 2 + .1, z0, z0 + 2.25, WHITE, .04); f.rect(x - w / 2, x + w / 2, z0, z0 + 2.15, c, .06)
        if glass: f.rect(x - w / 4, x + w / 4, z0 + 1.2, z0 + 1.95, GLASS, .075)
        if steps and z0 > .15: G.trappe(h, f, x, w + .5, z0, max(2, int(z0 / .18)))

    def light_hedge(h, a, b, w=.8, z=1.3, seed=1, c=(.05, .09, .028)):
        R_ = random.Random(seed); f = G.bar(h, a, b, w, z, c); g = h.face(b, a)
        for side in (f, g):
            for _ in range(int(side.L * z * 3)):
                x, y, r = R_.uniform(0, side.L), R_.uniform(.1, z), R_.uniform(.09, .18); m = R_.choice((.65, .85, 1.15, 1.45))
                side.poly([(x - r, y), (x, y + r * .7), (x + r, y), (x, y - r * .7)], tuple(round(v * m, 4) for v in c), w / 2 + R_.uniform(.01, .06))
    def fence(h, a, b, kind, seed=1):
        if kind == 'h': light_hedge(h, a, b, .8, 1.35, seed)
        elif kind == 'H': light_hedge(h, a, b, 1.0, 1.9, seed)
        elif kind == 'r': light_hedge(h, a, b, .7, 1.1, seed, (.12, .07, .02))
        elif kind in ('f', 'w', 'i'):
            c = {'f': (.72, .72, .70), 'w': (.20, .11, .055), 'i': (.05, .05, .055)}[kind]; G.railing(h, a, b, 0, 1.0 if kind != 'w' else 1.15, c, .35 if kind == 'i' else .19); h.parts = h.parts + [LineString([a, b]).buffer(.07)]
        elif kind in ('s', 'b'): G.bar(h, a, b, .3, .7 if kind == 's' else 1.9, (.33, .32, .29) if kind == 's' else B(.34, .11, .07), (.42, .41, .38))
    def boundary(h, kind, gap=None, dist=6.6):
        """hedge or fence along the pavement in front of the house; gap = (x0, x1) left open for the drive, in parts of the front"""
        if not kind: return
        f = h.F[0]; mid = f.p(f.L / 2, 0, 0)[:2]; o = max(.9, min(7.0, L.distance(Point(mid)) - dist))
        if grave.ENIGHEDSVEJ.CUT.distance(Point(mid)) < 12:                     # by the cutting the raised pavement reaches 6.1 m out: both ends of the hedge stay clear of it
            while o > .5 and min(L.distance(Point(f.p(x, 0, o)[:2])) for x in (0, f.L)) < 7.15: o -= .1
        x = 0; seed = int(abs(mid[1])) + 1
        for g0, g1 in ([gap] if gap else []) + [(1, 1)]:
            if g0 - x > .08: fence(h, f.p(x * f.L, 0, o)[:2], f.p(g0 * f.L, 0, o)[:2], kind, seed)
            x = g1

    def xs(f_or_len, *fr): return [v * f_or_len for v in fr]

    # ------------------------------------------------ house types
    def gavlhus(name, i, wall, roof, e=4.4, r=4.6, lower=(.27, .73), upper=(.3, .7), lw=2.0, uw=1.6, base=(.30, .29, .27), bz=1.0, verge=None, extra=None, hedge=None, gap=None, attic=True, cut=None, D=None):
        """brick house with its gable to the street, raised ground floor over a basement"""
        h = villa(name, i, cut=cut, D=D, wall=wall, roof=roof, axis='t', hip=(0, 0), e=e, r=r); f = h.F[0]; w = f.L
        if bz > .3: f.rect(0, w, 0, bz * .75, base, .03); windows(f, xs(w, *lower), 1.0, .18, bz * .75 - .12, 2, 1, sill=None)
        windows(f, xs(w, *lower), min(lw, w * .26), bz + .7, bz + 2.0, 3 if lw > 1.6 else 2, 2)
        windows(f, xs(w, *upper), min(uw, w * .22), e - .1, e + 1.2, 2, 2)
        if attic: f.window(w / 2, e + r * .55, e + r * .55 + .55, .5, 1, 1, WHITE, .07)
        if verge:
            for s, x in ((-1, 0), (1, w)): f.poly([(x + s * .25, e - .22), (x, e - .22), (w / 2, e + r - .18), (w / 2, e + r + .08)], verge, .32)
        for x, z0, z1, ww in ((w * .25, bz + .8, bz + 2.0, 1.2), (w * .75, bz + .8, bz + 2.0, 1.2)): windows(h.F[1], [h.F[1].L * x / w], ww, z0, z1); windows(h.F[3], [h.F[3].L * x / w], ww, z0, z1)
        chimney(h, w / 2 + .9, h.F[1].L * .6, e + r - 1.2, e + r + .9)
        if extra: extra(h, f, w)
        boundary(h, hedge, gap); return h

    def mansardhus(name, i, wall, roof, side='left', gwall=None, base=(.15, .17, .2), e=5.3, r=3.6, win=(.27, .73), hedge=None, gap=None, cut=None, D=None, dorm=False, fr=WHITE, trim=WHITE, extra=None):
        """two full floors, a steep tiled lower roof at the sides and a front gable"""
        h = villa(name, i, cut=cut, D=D, wall=wall, roof=roof, axis='s', hip=(.5, .5), e=e, r=r, mz=1.7, m0=1.0); f = h.F[0]; w = f.L
        f.rect(0, w, 0, .95, base, .03); windows(f, xs(w, *win), .9, .25, .75, 2, 1, fr, None)
        windows(f, xs(w, *win), min(1.7, w * .2), 1.75, 3.15, 3, 2, fr)
        f.box(-.05, w + .05, e - .2, e, trim, .16, 0)
        if side:
            x0, x1 = {'left': (0, w * .52), 'right': (w * .48, w), 'mid': (w * .25, w * .75)}[side]; m = (x0 + x1) / 2
            front_gable(h, x0, x1, 1.35, gwall or wall, roof, trim, 1.75, [(m, e + .15, e + 1.45, 1.5, 3, 2)], ring=True)
            other = [x for x in xs(w, *win) if not x0 < x < x1]
            if dorm:
                for x in other: f.rect(x - .8, x + .8, e + .2, e + 1.45, WHITE, -.45); f.window(x, e + .35, e + 1.3, 1.25, 2, 2, WHITE, .08, -.42); f.box(x - .9, x + .9, e + 1.45, e + 1.6, BLACK, -.3, -1.4)
        for g in (h.F[1], h.F[3]): windows(g, (g.L * .3, g.L * .7), 1.0, 1.75, 3.0)
        chimney(h, w * .62, h.F[1].L * .5, e + r - .8, e + r + 1.0)
        if extra: extra(h, f, w)
        boundary(h, hedge, gap); return h

    def blok(name, i, wall=RED, roof=RT, floors=3, doors=(.2, .75), wins=(.1, .39, .61, .92), dorms=(.1, .39, .61, .92), hedge=None, gap=None, cut=None, D=None, r=3.4, stair=True, fr=WHITE, base=1.25, ww=1.9):
        """flats in brick: basement, floors, flat dormers"""
        e = base + floors * 2.75; h = villa(name, i, cut=cut, D=D, wall=wall, roof=roof, axis='s', hip=(0, 0), e=e, r=r); f = h.F[0]; w = f.L
        for g in (f, h.F[2]):
            for x in xs(g.L, *wins):
                g.window(x, .3, .85, 1.35, 3, 1, fr, .07)
                for k in range(floors): windows(g, [x], min(ww, g.L * .14), base + .75 + k * 2.75, base + 2.15 + k * 2.75, 3, 1, fr)
        for x in xs(w, *doors):
            door(h, f, x, .45, (.55, .56, .57), True, .9)
            if stair:
                f.rect(x - .6, x + .6, 3.1, e - .5, STONE, .03); f.window(x, 3.2, e - .6, .95, 1, 4, fr, .07, .05)
        for x in xs(w, *[(p + q) / 2 for p, q in zip(wins, wins[1:])]): f.box(x - .04, x + .04, .1, e - .1, (.30, .33, .35), .09, 0)
        f.box(-.1, w + .1, e - .12, e + .02, (.30, .31, .32), .22, 0)
        for x in xs(w, *dorms):
            f.rect(x - 1.1, x + 1.1, e + .35, e + 1.65, (.25, .28, .30), -.6); f.window(x, e + .5, e + 1.5, 1.8, 3, 1, fr, .08, -.57)
            f.box(x - 1.2, x + 1.2, e + 1.65, e + 1.8, (.12, .12, .13), -.45, -2.0)
            for s in (-1.1, 1.1): h.quad([f.p(x + s, e + .35, -.6), f.p(x + s, e + 1.65, -.6), f.p(x + s, e + 1.65, -1.9), f.p(x + s, e + 1.65, -1.9)][::1 if s > 0 else -1], (.20, .22, .24))
        for x in (w * .3, w * .72): chimney(h, x, h.F[1].L * .5, e + r - .7, e + r + .9)
        for g in (h.F[1], h.F[3]):
            for k in range(floors): windows(g, (g.L * .28, g.L * .72), 1.2, base + .75 + k * 2.75, base + 2.15 + k * 2.75, 2, 1, fr)
        boundary(h, hedge, gap); return h

    def laengehus(name, i, wall, roof, unit=9.0, hedge='f', cut=None, D=None, e=2.75, r=2.9, doorc=WHITE, lights=True, dist=6.6):
        """a long low row: windows and a door for every dwelling"""
        h = villa(name, i, cut=cut, D=D, wall=wall, roof=roof, axis='s', hip=(0, 0), e=e, r=r); f = h.F[0]; w = f.L; n = max(1, round(w / unit)); u = w / n
        for k in range(n):
            x = k * u; windows(f, (x + u * .2, x + u * .44), min(1.3, u * .18), .95, 2.2, 2, 2); door(h, f, x + u * .68, .1, doorc, False, .95); f.window(x + u * .86, 1.45, 2.05, .6, 1, 1, WHITE, .07)
            if lights: skylights(h, (x + u * .3, x + u * .6), 1.0, .75, .7)
            chimney(h, x + u * .97 if k < n - 1 else x + u * .5, D / 2 if D else h.F[1].L * .5, e + r - .7, e + r + .6, wall)
        f.box(-.1, w + .1, e - .1, e + .02, (.25, .26, .27), .18, 0)
        boundary(h, hedge, None, dist); return h

    def bungalow(name, i, wall=RED, roof=FELT, gable=True, verge=(.06, .06, .065), hedge='h', gap=None, shutters=None, win=None, cut=None, D=None, e=2.6, r=1.9, carport=False):
        h = villa(name, i, cut=cut, D=D, wall=wall, roof=roof, axis='t' if gable else 's', hip=(0, 0) if gable else (1, 1), e=e, r=r, ov=.45); f = h.F[0]; w = f.L
        for x in (win or ((w * .68,) if gable else (w * .2, w * .45, w * .72))):
            windows(f, [x], min(1.3, w * .2), .9, 2.15, 2, 1)
            if shutters:
                for s in (-1, 1): f.rect(x + s * .7, x + s * 1.1, .85, 2.2, shutters, .05)
        if gable and verge:
            for s, x in ((-1, 0), (1, w)): f.poly([(x + s * .45, e - .34), (x + s * .2, e - .34), (w / 2, e + r - .2), (w / 2, e + r + .05)], verge, .47)
        for g in (h.F[1], h.F[3]): windows(g, (g.L * .25, g.L * .55, g.L * .8), 1.2, .9, 2.1, 2, 1)
        boundary(h, hedge, gap); return h

    # ================================================= the east side (odd numbers), from north to south
    def nr1(h, f, w):
        windows(f, (w * .5,), min(1.5, w * .14), 2.2, 3.5); windows(f, (w * .5,), 1.4, 4.3, 5.6)
    gavlhus('Enighedsvej 1', 614431445, RED, MT, e=5.3, r=4.6, lower=(.24, .76), upper=(.24, .76), extra=nr1, hedge=None, cut=(.22, .80), D=11)
    mansardhus('Enighedsvej 3', 614429400, PALE, RT, 'left', base=(.45, .40, .24), hedge=None)
    def nr5(h, f, w):
        front_gable(h, w * .42, w * .97, 2.7, RED, BT, (.55, .56, .56), 0, [(w * .69, h.e - .1, h.e + 1.15, 1.7, 3, 2)])
        windows(f, (w * .7,), 1.9, 1.9, 3.3, 3, 2); windows(f, (w * .7,), 1.2, .25, .8, 2, 1, sill=None); door(h, f, w * .22, 1.1, (.10, .11, .12)); skylights(h, (w * .2,), 1.0)
    h = villa('Enighedsvej 5', 614429031, cut=(.0, .66), D=10, wall=RED, roof=BT, axis='s', hip=(0, 0), e=4.2, r=4.6); h.F[0].rect(0, h.F[0].L, 0, 1.1, (.27, .27, .26), .03); nr5(h, h.F[0], h.F[0].L); chimney(h, h.F[0].L * .35, 5, 7.6, 9.8)
    mansardhus('Enighedsvej 7', 614427860, WHITE, RT, 'right', base=(.3, .31, .31), cut=(0, .24), D=10, win=(.25, .72), hedge='h')
    def carport(h, a, b, d=6.5, c=(.055, .045, .035), z=2.5):
        f = h.face(a, b); R = [f.p(0, 0, -1)[:2], f.p(f.L, 0, -1)[:2], f.p(f.L, 0, -d - 1)[:2], f.p(0, 0, -d - 1)[:2]]
        h.lid(R, z, FELT, True); g = h.face(R[0], R[1]); g.box(0, g.L, z - .18, z + .06, (.55, .56, .56), .08, -.12); bk = h.face(R[3], R[2]); bk.rect(0, bk.L, 0, z - .15, c)
        for x in (.08, g.L / 2, g.L - .18): g.box(x, x + .12, 0, z - .1, c, 0, -.12)
    h = H[-1]; poly, a, b, D = frame(614427860); at = lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); carport(h, at(.26), at(.50))
    def nr9(h, f, w):
        for x in (w * .18, w * .42, w * .68, w * .88): f.rect(x - .8, x + .8, h.e + .15, h.e + 1.5, WHITE, -.45); f.window(x, h.e + .3, h.e + 1.35, 1.25, 2, 2, WHITE, .08, -.42); f.box(x - .9, x + .9, h.e + 1.5, h.e + 1.65, (.2, .2, .2), -.3, -1.5)
    mansardhus('Enighedsvej 9', 614427860, GREYW, RT, None, base=(.07, .075, .09), cut=(.52, .76), D=10, win=(.27, .73), hedge='s', extra=nr9)
    mansardhus('Enighedsvej 11', 614427860, LGREY, BT, None, base=(.07, .075, .09), cut=(.76, 1.0), D=10, win=(.27, .73), hedge='s', extra=nr9)
    mansardhus('Enighedsvej 13', 614427965, WHITE, RT, 'left', base=(.19, .20, .21), hedge='f')
    mansardhus('Enighedsvej 15', 614429638, ORANGE, RT, 'left', base=(.05, .05, .055), cut=(0, .5), D=10, hedge=None, trim=(.5, .25, .08), extra=lambda h, f, w: [f.box(x - .06, x + .06, 4.0, 5.3, (.10, .06, .035), .07, 0) for x in (w * .58, w * .7, w * .82, w * .97)] + [f.box(w * .55, w, z, z + .12, (.10, .06, .035), .08, 0) for z in (4.0, 5.2)])
    gavlhus('Enighedsvej 17', 614429638, OCHRE, BT, e=5.3, r=3.4, lower=(.3, .72), upper=(.3, .72), lw=1.3, uw=1.3, cut=(.5, 1.0), D=10, hedge='i', verge=(.09, .08, .07))
    mansardhus('Enighedsvej 19', 614429359, RED, BT, 'left', base=(.035, .035, .04), hedge='f', gap=(.0, .12))
    def karnap(h, f, w):
        G.runding(h, f, w * .29, 3.0, .9, 4.0, GREY, (1.75, 3.25), None, BT)
    gavlhus('Enighedsvej 21', 614427887, GREY, BT, e=5.4, r=3.9, lower=(.72,), upper=(.3, .72), lw=2.0, uw=1.7, base=(.38, .38, .35), hedge='i', attic=False, extra=karnap)
    gavlhus('Enighedsvej 23', 614429095, ORED, BT, e=5.0, r=3.8, verge=(.7, .7, .68), hedge=None)
    hipped = lambda name, i, wall=RED, roof=RT, hedge='H', **kw: bungalow(name, i, wall, roof, False, hedge=hedge, e=3.0, r=2.6, **kw)
    hipped('Enighedsvej 25 baghus', 614427977)
    bungalow('Enighedsvej, hjoernehuset ved Fuglsangvej', 614427769, ORED, RT, True, (.6, .6, .6), hedge='H', e=3.2, r=2.6, win=(3.5, 8.5))
    gavlhus('Enighedsvej 27', 614429967, DRED, RT, e=4.3, r=5.3, lower=(.36,), upper=(.42,), lw=2.6, uw=2.2, base=(.20, .12, .09), hedge=None, extra=lambda h, f, w: (f.rect(w * .7, w * .7 + .9, 1.6, 4.9, STONE, .04), f.window(w * .7 + .45, 1.7, 4.8, .75, 1, 5, WHITE, .07, .07)))
    gavlhus('Enighedsvej 29', 614430611, BROWN, RT, e=4.0, r=4.6, lower=(.28, .72), upper=(.5,), lw=1.5, uw=2.2, base=(.22, .14, .10), bz=.4, hedge='f')
    bungalow('Enighedsvej 31', 614427637, YEL, RT, True, (.72, .72, .70), hedge='w', gap=(.72, 1), e=2.8, r=2.4)
    def nr33(h, f, w):
        front_gable(h, w * .3, w * .72, 2.7, RED, RT, BT, .3, [(w * .42, h.e - .2, h.e + .9, 1.0, 1, 1), (w * .6, h.e - .2, h.e + .9, 1.0, 1, 1)]); door(h, f, w * .46, 1.6, WHITE, True, .9)
    h = villa('Enighedsvej 33', 614428704, wall=RED, roof=RT, axis='s', hip=(0, 0), e=4.2, r=4.4); nr33(h, h.F[0], h.F[0].L); boundary(h, 'h')
    laengehus('Enighedsvej 35-59 raekkehuse', 614428969, YEL, RT, 10.4, 'f', D=9.0, e=2.7, r=3.0)
    blok('Enighedsvej 61', 492843320, RED, RT, 1, (), (.08, .2, .31, .43, .55, .67, .78, .93), (.86,), base=3.1, D=9.6, r=3.2, stair=False, ww=1.1)
    h53 = H[-1]; f = h53.F[0]; w = f.L
    f.rect(0, w, 0, .45, (.30, .29, .27), .03)
    for x in (w * .07, w * .29): f.window(x, 1.25, 2.55, 1.2, 1, 1, WHITE, .08)
    door(h53, f, w * .18, .35, (.55, .57, .58), False)
    G.shop(h53, f, w * .38, w * .58, 'neutral', None, (.62, .62, .60), .6, 2.7, None, pane=1.8)
    door(h53, f, w * .63, .25, (.62, .63, .63), False, 1.0); f.label(w * .63, 2.0, .8, .35, .09, 'Art in Inks', '#f0d060', '#141018'); f.label(w * .63, 1.55, .8, .22, .09, 'SCHLOTFELDT TATTOO', '#ffffff', '#141018')
    for x, t in ((w * .73, 'MICHELLE SCHLOTFELDT'), (w * .85, 'MELISSA LANDSCHOF')):
        f.rect(x - 1.05, x + 1.05, .6, 2.75, WHITE, .04); f.rect(x - .97, x + .97, .68, 2.67, (.02, .016, .03), .055); f.label(x, 2.4, 1.85, .28, .07, t, '#e8d080')
        for dx, z in ((-.55, 1.65), (0, 1.75), (.55, 1.65), (-.3, 1.05), (.3, 1.05)): f.rect(x + dx - .22, x + dx + .22, z - .28, z + .28, (.22, .09, .07), .065)
    f.poly([(w * .665 - 1.1, 2.45), (w * .665 + 1.1, 2.45), (w * .665, 3.2)], (.07, .03, .10), .9)
    h53.pois = [('Art in Inks', 'butik', 'generic', f.p(w * .63, 0, .1)[:2])]
    blok('Enighedsvej 57', 492843319, RED, RT, 1, (), (.12, .31, .52, .73, .92), (), base=3.1, D=9.6, r=3.0, stair=False, ww=1.2)
    h57 = H[-1]; f = h57.F[0]; w = f.L
    G.shop(h57, f, .2, w * .44, 'frisor', 'SALON BERNER', (.55, .56, .57), .7, 2.6, .25, fas=(.035, .04, .055), pane=2.0)
    door(h57, f, w * .54, .2, (.70, .70, .68), False, .95)
    f.rect(w * .63, w * .95, .75, 2.75, WHITE, .04); f.window(w * .86, .9, 2.65, w * .16, 1, 1, WHITE, .06, .07); door(h57, f, w * .685, .1, (.60, .61, .62), False, .95)
    f.label(w * .86, 1.8, 1.2, 1.0, .12, 'Roma Pizza', '#b02020', '#f4f2ec'); f.label(w * .80, 2.45, .6, .35, .12, 'PIZZA', '#ffffff', '#0c7a3c'); f.label(w * .92, 2.45, .6, .35, .12, 'GRILL', '#ffffff', '#c01822')
    h57.pois = [('Salon Berner', 'butik', 'frisor', f.p(w * .22, 0, .1)[:2]), ('Roma Pizza', 'mad', 'restaurant', f.p(w * .8, 0, .1)[:2])]
    # ---- Spar and the bakery: a low shop front under one big tiled roof
    h = villa('Spar og Bageriet', 492843321, D=15, wall=ORED, roof=RT, axis='s', hip=(0, 0), e=3.4, r=5.6); f = h.F[0]; w = f.L; FAS = (.035, .038, .045)
    # seen from the street: Spar's glazed end on the left, the deep canopy, then the bakery on the right
    G.shop(h, f, .2, w * .23, 'madvarer', None, (.40, .41, .42), .5, 2.75, None, pane=1.6)
    G.shop(h, f, w * .27, w * .43, 'madvarer', None, (.10, .10, .11), .25, 2.7, .5, pane=1.8)
    f.rect(w * .47, w * .63, .7, 2.5, (.60, .03, .03), .05); f.label(w * .55, 1.95, w * .14, .5, .07, 'Åben alle dage', '#ffffff'); f.label(w * .55, 1.25, w * .12, .8, .07, '8-20', '#ffffff')
    G.shop(h, f, w * .69, w - .2, 'cafe', None, (.10, .10, .11), .6, 2.7, .12, pane=2.0)
    f.box(0, w * .66, 2.85, 3.45, FAS, 1.6, 0); f.box(w * .66, w, 2.85, 3.7, FAS, .25, 0)
    g = h.face(f.p(0, 0, 1.62)[:2], f.p(w * .66, 0, 1.62)[:2]); g.label(w * .1, 3.15, 3.0, .5, .01, 'SPAR', '#ffffff', '#c8102e')
    f.label(w * .83, 3.3, 4.2, .6, .28, 'BAGERI', '#20222a', '#f2f0ea')
    skylights(h, xs(w, .1, .19, .28, .37, .46, .56, .66, .76), 1.6, .9, 1.0); skylights(h, xs(w, .24, .33, .42, .52, .61), 3.3, .8, .8)
    chimney(h, w * .68, 7.0, 7.5, 12.2)
    h.pois = [('Spar', 'butik', 'madvarer', f.p(w * .35, 0, .1)[:2]), ('Bageriet Bendix & Lyng', 'mad', 'cafe', f.p(w * .83, 0, .1)[:2])]

    # ---- the long flats between Østerbrogade and Vesterskovvej
    def lang_blok(name, i, gavle=False, **kw):
        h = villa(name, i, D=kw.get('D'), wall=RED, roof=RT, axis='s', hip=(0, 0), e=8.1, r=3.4); f = h.F[0]; w = f.L
        n = max(2, round(w / 10.2)); u = w / n
        for k in range(n):
            x0 = k * u; m = x0 + u / 2
            if gavle:       # white bays with a small gable breaking the eaves
                f.rect(m - 1.55, m + 1.55, .2, 1.1, B(.22, .08, .055), .1)
                f.rect(m - 1.5, m + 1.5, 1.1, h.e, (.62, .63, .62), .35)
                for z in (1.9, 4.6, 7.0): f.window(m, z, z + 1.35, 2.5, 4, 2, WHITE, .08, .37)
                for s in (-1.75, 1.5): f.box(m + s, m + s + .25, 0, h.e, ORED, .42, 0)
                front_gable(h, m - 1.9, m + 1.9, 1.7, (.62, .63, .62), RT, WHITE, .5, [(m, h.e + .05, h.e + 1.05, 2.3, 4, 1)])
            else:           # white stair bay with the entrance
                f.rect(m - 1.25, m + 1.25, .1, h.e - .6, (.66, .66, .64), .04)
                door(h, f, m, .25, (.55, .57, .58), False, 1.6)
                for z in (3.5, 6.0): f.window(m, z, z + 1.2, 2.2, 3, 1, WHITE, .08, .06)
            for x in (x0 + u * .11, x0 + u * .25, x0 + u * .75, x0 + u * .89) if not gavle else (x0 + u * .12, x0 + u * .88):
                if not gavle: f.window(x, .25, .8, 1.0, 2, 1, WHITE, .07)
                for z in (1.9, 4.5, 6.8): windows(f, [x], 1.35, z, z + 1.3, 2, 1)
            skylights(h, (x0 + u * .18, x0 + u * .5, x0 + u * .82), 1.2 if not gavle else 1.0)
        f.box(-.1, w + .1, h.e - .14, h.e + .02, (.55, .56, .56), .24, 0)
        for x in (w * .27, w * .76): chimney(h, x, h.F[1].L * .5, h.e + h.r - .7, h.e + h.r + 1.0)
        for g in (h.F[1], h.F[3], h.F[2]):
            for z in (1.9, 4.5, 6.8): windows(g, [g.L * t for t in ((.3, .7) if g.L < 20 else [(j + .5) / 10 for j in range(10)])], 1.2, z, z + 1.3, 2, 1)
        return h
    # The long blocks are stepped (two bars offset about 3 m), and 68-72 has a cross wing at its north end.
    # One rectangle round the whole outline reaches out into the road, so each part is built by itself (map corners).
    for name, gavle, parts in (
            ('Enighedsvej 52-58', False, ([(1104.7, -884.3), (1115.5, -887.4), (1107.3, -916.0), (1096.3, -913.6)], [(1099.3, -914.5), (1110.3, -916.8), (1101.7, -946.6), (1090.9, -943.5)])),
            ('Enighedsvej 59-63', True, ([(1136.1, -894.3), (1146.8, -897.3), (1138.6, -925.9), (1127.6, -923.6)], [(1130.6, -924.4), (1141.6, -926.7), (1133.1, -956.5), (1122.3, -953.4)])),
            ('Enighedsvej 60-66', False, ([(1094.1, -959.8), (1104.8, -962.9), (1096.6, -991.4), (1085.6, -989.1)], [(1088.6, -989.9), (1099.6, -992.3), (1091.1, -1022.0), (1080.2, -1019.0)])),
            ('Enighedsvej 65-71', True, ([(1125.0, -972.3), (1135.8, -975.4), (1127.6, -1003.9), (1116.6, -1001.6)], [(1119.6, -1002.4), (1130.6, -1004.8), (1122.0, -1034.5), (1111.2, -1031.5)])),
            ('Enighedsvej 68-72', True, ([(1114.2, -1061.3), (1125.1, -1064.1), (1113.2, -1106.6), (1102.4, -1103.6)],))):
        for part in parts: lang_blok(name, part, gavle)
    # the cross wing of 68-72 (its plan is from the map; windows guessed)
    h = villa('Enighedsvej 68-72, tværfløj', [(1108.4, -1051.6), (1129.9, -1057.5), (1127.8, -1064.9), (1106.2, -1059.1)], wall=RED, roof=RT, axis='t', hip=(0, 0), e=8.1, r=3.4)
    for g in (h.F[0], h.F[1], h.F[2], h.F[3]):
        for z in (1.9, 4.5, 6.8): windows(g, [g.L * t for t in ((.3, .7) if g.L < 12 else (.15, .38, .62, .85))], 1.2, z, z + 1.3, 2, 1)
    bungalow('Enighedsvej 64', 492843327, RED, RT, True, (.5, .5, .5), hedge='h', e=3.0, r=2.6, win=(4.0,))
    mansardhus('Enighedsvej, huset ved krydset', 614429637, RED, RT, 'mid', base=(.20, .12, .09), hedge=None, D=9)

    bungalow('Enighedsvej 73', 614430376, ORED, RT, True, hedge='H', e=3.2, r=3.0)
    bungalow('Enighedsvej 75', 614429106, RED, BT, True, (.75, .75, .73), hedge='h', e=3.0, r=2.6, win=(3.2,))
    bungalow('Enighedsvej 77', 614429144, BROWN, FELT, True, hedge='h', gap=(.0, .22))
    bungalow('Enighedsvej 74', 614428144, (.70, .69, .64), BT, False, shutters=(.62, .63, .62), hedge='r')
    bungalow('Enighedsvej 76', 614431380, RED, FELT, True, (.75, .75, .73), hedge='s', gap=(.75, 1))
    bungalow('Enighedsvej 78', 614427455, PINK, BT, True, (.18, .07, .05), hedge='h', gap=(.62, 1))
    bungalow('Enighedsvej 80', 614430279, PINK, BT, True, (.18, .05, .04), hedge='r', gap=(.72, 1), win=(9.5,), e=2.7)
    bungalow('Enighedsvej 82', 614429201, RED, FELT, True, hedge='s')
    bungalow('Enighedsvej 84', 614429773, PINK, FELT, True, hedge='s', gap=(.7, 1))
    bungalow('Enighedsvej 86', 614428362, PINK, FELT, True, (.55, .56, .56), hedge='s', gap=(.7, 1))
    bungalow('Enighedsvej 88', 614430994, YEL, FELT, False, hedge='h', gap=(.7, 1))
    # ---- the empty shop premises south of the last houses on the east side
    h = villa('tomme butikslokaler', 614431026, cut=(.30, .68), D=14, wall=(.33, .30, .24), roof=FELT, axis='t', hip=(0, 0), e=3.1, r=2.6); f = h.F[0]; w = f.L
    f.poly([(-.1, 3.05), (w + .1, 3.05), (w / 2, 5.65)], (.66, .66, .65), .06)
    for i in range(int(w / .28)): x = .14 + i * .28; f.rect(x, x + .035, 3.08, 3.05 + 2.55 * (1 - abs(x - w / 2) / (w / 2)), (.48, .48, .48), .07)
    windows(f, xs(w, .13, .38, .63, .87), min(1.9, w * .18), 1.15, 2.75, 1, 2)
    poly, a, b, D = frame(614431026); at = lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    g = h.face(at(0), at(.30)); R = [g.p(0, 0, 0)[:2], g.p(g.L, 0, 0)[:2], g.p(g.L, 0, -10)[:2], g.p(0, 0, -10)[:2]]; h.block(R, 0, 3.0, (.60, .60, .58), FELT)
    G.shop(h, g, .15, g.L - .15, 'neutral', None, (.68, .68, .66), .35, 2.7, .9, pane=1.2); g.box(-.3, g.L, 2.85, 3.45, (.64, .63, .58), .5, 0)
    g = h.face(at(.68), at(1)); R = [g.p(0, 0, -.4)[:2], g.p(g.L, 0, -.4)[:2], g.p(g.L, 0, -10)[:2], g.p(0, 0, -10)[:2]]; h.block(R, 0, 2.9, RED, FELT); k = h.face(R[0], R[1]); windows(k, [k.L * t for t in (.12, .3, .62, .8)], .9, 1.3, 2.2, 1, 1); h.parts = h.parts + [Polygon(R)]

    # ================================================= the west side (even numbers), from north to south
    mansardhus('Enighedsvej 2', 614429299, WHITE, RT, 'right', base=(.34, .36, .40), hedge='i', fr=(.06, .10, .22), trim=(.10, .14, .22))
    def nr6(h, f, w):
        front_gable(h, w * .2, w * .8, 2.1, (.66, .62, .46), RT, WHITE, 1.7, [(w * .34, h.e + .1, h.e + 1.35, 1.5, 3, 2), (w * .66, h.e + .1, h.e + 1.35, 1.5, 3, 2)], ring=True)
    mansardhus('Enighedsvej 4-6', 614430213, PALE, RT, None, base=(.05, .07, .13), win=(.13, .34, .66, .87), hedge=None, extra=nr6)
    mansardhus('Enighedsvej 8', 614427229, RED, BT, None, base=(.30, .31, .33), win=(.17, .5, .83), hedge='i', gap=(.0, .0), D=10, cut=(0, .82), extra=lambda h, f, w: [front_gable(h, x0 * w, x1 * w, 1.3, RED, BT, WHITE, 1.7, [((x0 + x1) / 2 * w, h.e + .15, h.e + 1.4, 1.5, 3, 2)]) for x0, x1 in ((.0, .33), (.67, 1.0))] + [f.rect(w * .5 - .9, w * .5 + .9, h.e + .1, h.e + 1.6, (.30, .32, .34), -.35), f.window(w * .5, h.e + .3, h.e + 1.45, 1.4, 3, 2, WHITE, .08, -.32)])
    carport(H[-1], frame(614427229, (.85, 1.0))[1], frame(614427229, (.85, 1.0))[2], 6)
    def erker(h, f, w):
        x = w * .68; f.box(x - 1.4, x + 1.4, 0, 3.55, (.56, .55, .50), .7, 0); g = h.face(f.p(x - 1.4, 0, .71)[:2], f.p(x + 1.4, 0, .71)[:2]); windows(g, (.75, 2.05), 1.0, 1.7, 3.2, 2, 3); windows(g, (.75, 2.05), .8, .25, .7, 1, 1, sill=None)
        h.slope([f.p(x - 1.55, 3.55, .9), f.p(x + 1.55, 3.55, .9), f.p(x + 1.0, 4.25, 0), f.p(x - 1.0, 4.25, 0)], RT)
    gavlhus('Enighedsvej 10', 614429964, GREYW, BT, e=4.9, r=3.9, lower=(.25,), upper=(.3, .7), lw=1.2, uw=1.3, base=(.48, .48, .45), hedge='i', attic=False, extra=erker)
    mansardhus('Enighedsvej 12', 614429014, GREYW, BT, 'right', base=(.35, .35, .34), hedge='h', gap=(.0, .1))
    gavlhus('Enighedsvej 14', 614427128, RED, BT, e=5.6, r=3.0, lower=(.3, .74), upper=(.3, .74), lw=1.9, uw=1.9, base=(.33, .30, .27), verge=(.07, .07, .075), hedge=None)
    def kapel(h, f, w):
        f.box(w * .28, w * .28 + .85, 0, h.e + h.r - .2, B(.30, .09, .06), .35, 0); f.box(w * .28 + .05, w * .28 + .8, h.e + h.r - .2, h.e + h.r + .8, B(.30, .09, .06), .3, -.3)
        f.rect(w * .55, w * .55 + 1.15, 2.6, 6.0, STONE, .04); f.window(w * .55 + .575, 2.7, 5.9, 1.0, 3, 3, (.6, .62, .62), .06, .07)
        g = h.face(f.p(w + .1, 0, .2)[:2], f.p(w + 5.2, 0, .2)[:2]); R = [g.p(0, 0, 0)[:2], g.p(g.L, 0, 0)[:2], g.p(g.L, 0, -3.5)[:2], g.p(0, 0, -3.5)[:2]]; h.block(R, 0, 2.9, RED, (.2, .1, .07)); g = h.face(R[0], R[1]); g.rect(2.1, 4.6, 0, 2.2, (.03, .03, .032), .02)
        for i in range(12): g.rect(.3 + (i % 4) * .4, .5 + (i % 4) * .4, 1.6 + (i // 4) * .3, 1.75 + (i // 4) * .3, (.04, .02, .015), .02)
    h = villa('Enighedsvej 16', 614429357, cut=(0, .55), D=11, wall=YEL, roof=RT, axis='t', hip=(0, 0), e=3.6, r=5.4); kapel(h, h.F[0], h.F[0].L)
    for s, x in ((-1, 0), (1, h.F[0].L)): h.F[0].poly([(x + s * .3, h.e - .35), (x, h.e - .35), (h.F[0].L / 2, h.e + h.r - .2), (h.F[0].L / 2, h.e + h.r + .1)], BLACK, .32)
    boundary(h, 'h')
    bungalow('Enighedsvej 20, hjoernehuset', 614431110, YEL, BT, False, hedge='H', e=2.8, r=2.4, win=(3.0, 6.0, 9.0, 12.5, 16.0, 20.0))
    blok('Enighedsvej 22', 614430197, RED, RT, 2, (), (.08, .2, .3, .42, .52, .62, .74, .9), (), hedge='h', gap=(.92, 1.0), stair=False, base=1.3, ww=1.1, D=14)
    blok('Enighedsvej 24-28', 614431089, RED, RT, 2, (.2,), (.08, .2, .32, .44, .56, .68, .8, .92), (), hedge='f', base=.8, ww=1.6, D=14, fr=(.10, .07, .05), stair=False)
    blok('Enighedsvej 30', 614429952, ORED, RT, 3, (.2, .76), (.09, .38, .62, .92), (.09, .38, .62, .92))
    blok('Enighedsvej 32', 614430442, RED, RT, 3, (.24, .76), (.11, .5, .89), (.11, .39, .61, .89))
    blok('Enighedsvej 34', 614428973, ORED, RT, 3, (.52,), (.2, .82), (.2, .82), ww=1.7)
    def gavlblok(name, i, wall, fr, D=None, cut=None):
        h = villa(name, i, cut=cut, D=D, wall=wall, roof=RT, axis='t', hip=(0, 0), e=8.9, r=3.6); f = h.F[0]; w = f.L
        for x in (w * .36, w * .64):
            for z in (2.0, 4.8, 7.6, 10.0)[:4]: windows(f, [x], 1.3, z, z + (1.35 if z < 10 else 1.1), 2, 1, fr)
            f.window(x, .3, .9, 1.2, 2, 1, fr, .07)
        for s, x in ((-1, 0), (1, w)): f.poly([(x + s * .3, h.e - .35), (x, h.e - .35), (w / 2, h.e + h.r - .2), (w / 2, h.e + h.r + .1)], (.7, .7, .68), .32)
        for g in (h.F[1], h.F[3]):
            for z in (2.0, 4.8, 7.6): windows(g, [g.L * (j + .5) / 7 for j in range(7)], 1.3, z, z + 1.35, 2, 1, fr)
        return h
    h = gavlblok('Enighedsvej 36', 614427698, ORED, (.035, .04, .045), D=30)
    f = h.F[0]; f.label(f.L * .08, 1.9, .9, .6, .06, '36', '#ffffff', '#30343a')
    blok('Enighedsvej 38-40', 614430877, RED, RT, 3, (.18, .82), (.08, .3, .5, .7, .92), (.08, .3, .7, .92), ww=1.6)
    blok('Enighedsvej 42', 614428371, B(.42, .33, .18), FELT, 3, (.45,), (.18, .78), (), r=1.4, ww=1.8)
    mansardhus('Enighedsvej 44', 614428394, RED, BT, None, base=(.2, .13, .1), hedge='b', win=(.3, .7), D=9)
    gavlhus('Enighedsvej 46', 614430965, RED, BT, e=3.6, r=3.8, lower=(.6,), upper=(.6,), lw=1.6, uw=1.0, bz=.2, hedge=None)
    blok('Enighedsvej 50', 614430778, RED, FELT, 2, (.35,), (.35, .75), (), r=1.3, base=.3, ww=1.0, hedge='w', D=9, stair=False)
    # ---- the paint shop: dark boarded hall, with the drive in front of it
    h = villa('Paint S, hallen', 614430076, cut=(.05, .6), D=18, wall=BOARD, roof=(.06, .06, .065), axis='t', hip=(0, 0), e=3.6, r=2.2); f = h.F[0]; w = f.L
    for i in range(int(w / .32)): f.rect(.2 + i * .32, .235 + i * .32, 0, 3.6, (.025, .03, .033), .015)
    f.rect(w * .35, w * .62, 0, 2.8, (.55, .56, .56), .03); f.label(w * .15, 1.6, 2.2, 1.0, .06, 'Paint S', '#ffffff', '#123a8a'); h.pois = [('Paint S', 'butik', 'generic', f.p(w * .5, 0, .2)[:2])]
    boundary(h, 'h', (.25, .75))
    blok('Enighedsvej 48', 614430302, RED, BT, 2, (.5,), (.22, .78), (), r=3.4, base=.5, ww=1.3, D=9, stair=False)

    # the drive in front of no. 61-63's old garage
    bungalow('Enighedsvej 51, garagen', 614431584, RED, FELT, False, hedge=None, win=(1.5,), e=2.5, r=.2)

    # ---- south of no. 88 the houses stand behind tall hedges
    for k, (i, wall, roof) in enumerate(((614431748, YEL, FELT), (614430834, RED, FELT), (614427960, YEL, BT), (614429729, RED, FELT), (614428673, (.70, .70, .66), BT), (801639781, RED, FELT), (801639780, RED, FELT), (614429730, RED, FELT), (614429279, YEL, FELT))):
        if i in els: bungalow(f'Enighedsvej syd {k}', i, wall, roof, k % 2 == 0, hedge='H', e=2.7, r=2.2)
    return H
