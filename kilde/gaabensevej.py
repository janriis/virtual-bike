# Gaabensevej, house by house: from Slotsbryggen/Nybrogade north to XL-BYG (south part to Hospitalsvej: nos. 1-81 and 2-70; north part: nos. 74-116, 93-147 and the businesses).
# Street View by Google, September and October 2025, used only as reference. Shop names are read off the signs in those pictures.
# Each house takes its footprint from OpenStreetMap (the rectangle round the outline); where one outline holds several houses it is cut.
# Guessed: all backs and yards, heights (by eye), the sides that cannot be seen, and the plants in the front gardens.
import json, math, os, random
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import linemerge, unary_union
import shapely
import geo

WAYS = (4690462, 46610305, 46610303, 1064349592)
PAVED = []          # forecourts of the shops; gadehuse.py lays them in the ground

def build(G):
    P, B, WHITE, DARK, BLACK, STONE, GLASS = G.P, G.B, G.WHITE, G.DARK, G.BLACK, G.STONE, G.GLASS
    raw = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'by_osm.json')))['elements']
    els = {e['id']: e for e in raw if e['type'] == 'way' and ('building' in e.get('tags', {}) or e['id'] in WAYS)}
    L = max((lambda m: getattr(m, 'geoms', [m]))(linemerge([LineString([geo.xy(q) for q in els[i]['geometry']]) for i in WAYS])), key=lambda g: g.length)
    RED, DRED, ORED, BROWN, YEL, TAN = B(.38, .13, .085), B(.27, .085, .06), B(.47, .19, .11), B(.26, .125, .09), B(.55, .38, .17), B(.46, .35, .21)
    W, CREAM, PALEY, LGREY, GREY, DGREY, NAVY, PBLUE, OCHRE = (.74, .74, .71), (.72, .62, .40), (.75, .68, .47), (.55, .56, .57), (.34, .35, .36), (.13, .14, .16), (.045, .06, .10), (.40, .48, .60), (.60, .40, .11)
    RT, RTB, BT, CORR, FELT = (.42, .12, .06), (.24, .09, .055), (.045, .05, .062), (.14, .14, .135), (.075, .075, .08)
    H = []

    def frame(i, cut=None):
        """front a -> b (left to right seen from the street) and depth of the outline's rectangle; cut = the part of the front to use"""
        poly = Polygon([geo.xy(q) for q in els[i]['geometry']]).buffer(0)
        if i == 615804560:                                   # the bakery's front really is at an angle to the road
            c = list(poly.minimum_rotated_rectangle.exterior.coords)[:4]
            k = min(range(4), key=lambda j: L.distance(LineString([c[j], c[(j + 1) % 4]]).centroid))
            a, b = c[k], c[(k + 1) % 4]; D = math.dist(b, c[(k + 2) % 4])
        else:                                                # front along the street: many outlines are L-shaped, so their own rectangle lies askew
            s0 = L.project(poly.centroid); p, q = L.interpolate(s0 - 6), L.interpolate(s0 + 6); l = math.dist((p.x, p.y), (q.x, q.y)); t = ((q.x - p.x) / l, (q.y - p.y) / l)
            o = L.interpolate(s0); n = (-t[1], t[0])
            if (poly.centroid.x - o.x) * n[0] + (poly.centroid.y - o.y) * n[1] < 0: n = (-n[0], -n[1])
            V = [((x - o.x) * t[0] + (y - o.y) * t[1], (x - o.x) * n[0] + (y - o.y) * n[1]) for x, y in poly.exterior.coords]
            v0 = min(v for u, v in V); near = [u for u, v in V if v < v0 + 4.5]; u0, u1 = min(near), max(near); D = max(v for u, v in V) - v0
            a, b = ((o.x + t[0] * u + n[0] * v0, o.y + t[1] * u + n[1] * v0) for u in (u0, u1))
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); q = L.interpolate(L.project(Point(m))); d = (m[0] - q.x, m[1] - q.y)        # from the street to the house
        if (b[0] - a[0]) * -d[1] + (b[1] - a[1]) * d[0] > 0: a, b = b, a
        if cut: at = lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); a, b = at(cut[0]), at(cut[1])
        return poly, a, b, D

    def villa(name, i, cut=None, D=None, **kw):
        poly, a, b, dd = frame(i, cut); D = D or min(dd, 11.5)
        h = G.villa(name, a, b, D, **kw)
        h.clear = unary_union([h.foot, poly.buffer(.3)]) if not cut or cut[1] >= .99 else h.foot.buffer(.3)
        h.a, h.b = a, b; H.append(h); return h

    # ------------------------------------------------ small parts
    def chimney(h, x, z0, z1, c=None):
        f = h.F[0]; t = h.F[1].L * .5
        h.block([f.p(x - .3, 0, -t + .3)[:2], f.p(x + .3, 0, -t + .3)[:2], f.p(x + .3, 0, -t - .3)[:2], f.p(x - .3, 0, -t - .3)[:2]], z0, z1, c or B(.3, .1, .07), (.1, .1, .1))
    def win(f, xs, w, z0, z1, nx=2, nz=2, fr=WHITE, sill=STONE, o=None):
        for x in xs:
            if o: f.box(x - w / 2 - .14, x + w / 2 + .14, z0 - .12, z1 + .14, o, .04, 0)
            if sill: f.box(x - w / 2 - .07, x + w / 2 + .07, z0 - .12, z0, sill, .09, 0)
            f.window(x, z0, z1, w, nx, nz, fr, .08)
    def door(h, x, z0=.12, c=WHITE, w=1.0, f=None):
        f = f or h.F[0]; f.rect(x - w / 2 - .1, x + w / 2 + .1, z0, z0 + 2.25, WHITE, .04); f.rect(x - w / 2, x + w / 2, z0, z0 + 2.15, c, .06)
        f.rect(x - w / 4, x + w / 4, z0 + 1.2, z0 + 1.95, GLASS, .075)
        if z0 > .2: G.trappe(h, f, x, w + .5, z0, max(2, int(z0 / .18)))
    def skylights(h, xs, t=1.3, w=.8, hh=.9):
        f = h.F[0]
        for x in xs:
            z0, z1 = h.zr(t) + .08, h.zr(t + hh) + .08
            h.slope([f.p(x - w / 2, z0, -t), f.p(x + w / 2, z0, -t), f.p(x + w / 2, z1, -t - hh), f.p(x - w / 2, z1, -t - hh)], (.05, .07, .09))
    def dorm(h, x, w, wall=WHITE, top=BLACK, fr=WHITE, n=2, t=.5, hh=1.2, gable=False):
        """dormer standing back on the roof slope"""
        f = h.F[0]; z0 = h.zr(t); z1 = z0 + hh; back = max(t + .6, min(h.inv(min(z1, h.e + h.r - .05)), h.F[1].L / 2))
        f.rect(x - w / 2, x + w / 2, z0, z1, wall, -t); f.window(x, z0 + .15, z1 - .12, w - .3, n, 2 if hh > 1 else 1, fr, .07, -t + .02)
        for s in (-w / 2, w / 2):
            q = [f.p(x + s, z0, -t), f.p(x + s, z1, -t), f.p(x + s, z1, -back), f.p(x + s, z1, -back)]; h.quad(q if s > 0 else q[::-1], wall[:3])
        if gable:
            f.poly([(x - w / 2, z1), (x + w / 2, z1), (x, z1 + .75)], wall, -t)
            for s in (-1, 1):
                q = [f.p(x + s * (w / 2 + .15), z1 - .05, -t + .2), f.p(x, z1 + .82, -t + .2), f.p(x, z1 + .82, -back - .5), f.p(x + s * (w / 2 + .15), z1 - .05, -back)]; h.slope(q if s < 0 else q[::-1], top)
        else: f.box(x - w / 2 - .12, x + w / 2 + .12, z1, z1 + .14, top, -t + .18, -back)
    def gable(h, x0, x1, rise, wall, trim=None, up=0., wins=(), ring=False, roof=None):
        """a gable rising from the front wall, with its own little roof running back into the main one"""
        f = h.F[0]; e = h.e; m = (x0 + x1) / 2; z1 = e + up; top = z1 + rise; roof = roof or h.roofc
        if up: f.rect(x0, x1, e, z1, wall, .05)
        f.poly([(x0, z1), (x1, z1), (m, top)], wall, .05)
        d = max(1.0, h.inv(min(top, e + h.r - .05)))
        for s, x in ((-1, x0), (1, x1)):
            q = [f.p(x + s * .2, z1 - .05, .2), f.p(m, top + .1, .2), f.p(m, top + .1, -d), f.p(x + s * .2, z1 - .05, -max(.3, h.inv(z1)))]
            h.slope(q if s < 0 else q[::-1], roof)
        if trim:
            for s, x in ((-1, x0), (1, x1)): f.poly([(x + s * .22, z1 - .08), (x + s * .02, z1 - .08), (m, top - .1), (m, top + .12)] if s < 0 else [(x + .02, z1 - .08), (x + .22, z1 - .08), (m, top + .12), (m, top - .1)], trim, .23)
        if ring: f.poly([(m + .28 * math.cos(math.pi * i / 6), z1 + rise * .42 + .28 * math.sin(math.pi * i / 6)) for i in range(12)], trim or WHITE, .08)
        for x, a, b_, w, nx, nz in wins: f.window(x, a, b_, w, nx, nz, WHITE, .08, .09)
    def bay(h, x, w, z, wall, roof=None, fr=WHITE, d=.8):
        """square bay window"""
        g = G.ris(h, h.F[0], x - w / 2, x + w / 2, d, z, P(), wall=wall, lid=roof or (.30, .30, .31))
        g.window(g.L / 2, 1.1, 2.45, g.L - .4, 3, 2, fr, .07, .03)
        if z > 4: g.window(g.L / 2, 3.6, 4.85, g.L - .4, 3, 2, fr, .07, .03)
        g.box(-.1, g.L + .1, z - .12, z + .06, fr, .12, 0); return g

    # ------------------------------------------------ front gardens
    def hedge(h, a, b, w=.7, z=1.2, seed=1, c=(.05, .095, .028)): G.haek(h, a, b, w, z, seed, c, 9)
    def front(h, kind, gap=None, dist=6.3):
        """hedge, fence or low wall along the pavement; gap = (x0, x1) left open, in parts of the front"""
        if not kind: return
        f = h.F[0]; mid = f.p(f.L / 2, 0, 0)[:2]; o = max(.8, min(6.0, L.distance(Point(mid)) - dist))
        x = 0; seed = int(abs(mid[1])) + 1
        for g0, g1 in ([gap] if gap else []) + [(1, 1)]:
            if g0 - x > .08:
                a, b = f.p(x * f.L, 0, o)[:2], f.p(g0 * f.L, 0, o)[:2]
                if kind == 'h': hedge(h, a, b, .8, 1.35, seed)
                elif kind == 'i': G.railing(h, a, b, 0, 1.0, (.04, .04, .045), .22); h.parts = h.parts + [LineString([a, b]).buffer(.07)]
                elif kind == 'w':                                   # white wooden fence with crosses
                    g = h.face(a, b); n = max(1, round(g.L / 1.5)); u = g.L / n
                    for k in range(n + 1): g.box(k * u - .07, k * u + .07, 0, 1.15, W, .05, -.07)
                    for k in range(n):
                        for z0, z1 in ((.18, 1.0), (1.0, .18)): g.poly([(k * u, z0 - .06), ((k + 1) * u, z1 - .06), ((k + 1) * u, z1 + .06), (k * u, z0 + .06)], W, .02)
                        g.rect(k * u, (k + 1) * u, 1.0, 1.1, W, .03)
                    h.parts = h.parts + [LineString([a, b]).buffer(.08)]
                elif kind == 's': G.bar(h, a, b, .28, .5, (.33, .31, .28), (.42, .41, .38))
            x = g1
    def bush(h, x, o, r=.6, c=(.045, .09, .03)):
        f = h.F[0]; R = random.Random(int(x * 97 + r * 31))
        for k in range(int(130 * r)):
            u, v, z = R.gauss(0, r * .45), R.gauss(0, r * .45), abs(R.gauss(r * .9, r * .45)); s = R.uniform(.08, .16); m = R.choice((.65, .9, 1.15, 1.4))
            f.poly([(x + u - s, z), (x + u, z - s * .7), (x + u + s, z), (x + u, z + s * .7)], tuple(q * m for q in c), o + v)

    # ------------------------------------------------ the common house
    def hus(name, i, wall, roof, e=3.0, r=3.8, axis='s', hip=(0, 0), cut=None, D=None, g=(), g2=(), u=(), ww=1.15, uw=None, doors=(), dc=WHITE, base=None, gables=(), dorms=(), sky=(), chim=(.62,),
            fr=WHITE, hood=None, trim=None, hedge_=None, gap=None, plint=(.16, .16, .17), quoin=None, band=None, extra=None):
        """g / g2 = ground windows (parts of the front), u = first floor; doors in parts of the front"""
        h = villa(name, i, cut=cut, D=D, wall=wall, roof=roof, axis=axis, hip=hip, e=e, r=r); f = h.F[0]; w = f.L
        z = base or 0.
        f.rect(0, w, 0, z * .8 if z else .42, plint, .03)
        if z: win(f, [x * w for x in g], .9, .18, z * .8 - .15, 2, 1, fr, None)
        low = (z + .65) if z else .95
        ww_ = min(ww, w * .24)
        win(f, [x * w for x in g], ww_, low, low + 1.35, 2 if ww_ < 1.5 else 3, 2, fr, STONE, hood)
        win(f, [x * w for x in g2], min(1.9, w * .26), low, low + 1.35, 3, 2, fr, STONE, hood)
        if u: win(f, [x * w for x in u], min(uw or ww, w * .22), e - 1.95, e - .65, 2, 2, fr, STONE, hood)
        for x in doors: door(h, x * w, z + .12 if z else .12, dc)
        if band: f.box(-.02, w + .02, band[0], band[0] + .14, band[1], .1, 0)
        if quoin:
            for x in (0, w - .32):
                for k in range(int(e / .42)): f.box(x - (.0 if k % 2 else .08), x + .32 + (.08 if k % 2 and x == 0 else 0), k * .42 + .04, k * .42 + .36, quoin, .08, 0)
        if axis == 's' or trim: f.box(-.05, w + .05, e - .1, e + .02, trim or (.22, .23, .24), .14, 0)
        for x0, x1, rise, wc, up, tr, wins in gables:
            gable(h, x0 * w, x1 * w, rise, wc or wall, tr, up, [(m * w, e + a, e + b, ww2, nx, nz) for m, a, b, ww2, nx, nz in wins])
        for d in dorms: dorm(h, d[0] * w, d[1], *d[2:])
        if sky: skylights(h, [x * w for x in sky])
        for x in chim: chimney(h, x * w, e + r - 1.0, e + r + .75)
        for gs in (h.F[1], h.F[3]):                                     # gable ends: a window on each floor
            win(gs, [gs.L * .3, gs.L * .7], .95, low, low + 1.3, 2, 2, fr)
            if axis == 's' and not any(hip): gs.window(gs.L / 2, e + .35, e + 1.45, 1.0, 2, 2, fr, .07)
        if extra: extra(h, f, w)
        front(h, hedge_, gap); return h
    def gavl(name, i, wall, roof, e=3.6, r=3.8, cut=None, D=None, lower=(.3, .7), upper=(.3, .7), attic=True, fr=WHITE, verge=None, **kw):
        """house with its gable to the street"""
        def top(h, f, w):
            win(f, [x * w for x in upper], min(1.15, w * .22), e - .1, e + 1.2, 2, 2, fr)
            if attic: f.window(w / 2, e + r * .6, e + r * .6 + .5, .5, 1, 1, fr, .07)
            if verge:
                for s, x in ((-1, 0), (1, w)): f.poly([(x + s * .28, e - .28), (x, e - .28), (w / 2, e + r - .2), (w / 2, e + r + .1)] if s < 0 else [(x, e - .28), (x + .28, e - .28), (w / 2, e + r + .1), (w / 2, e + r - .2)], verge, .34)
        return hus(name, i, wall, roof, e=e, r=r, axis='t', cut=cut, D=D, g=lower, fr=fr, chim=(), extra=top, **kw)
    def kasse(h, c, w, d, z0, z1, col, t=(0, 1)):
        u, v = (t[0] * w / 2, t[1] * w / 2), (-t[1] * d / 2, t[0] * d / 2); h.block([(c[0] + a * u[0] + b * v[0], c[1] + a * u[1] + b * v[1]) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], z0, z1, col, col)
    def shoplabel(f, x, z, w, hh, t, fg, bg, o=.12):
        f.label(x, z, w, hh, o, t, fg, bg)

    # ============================================================ west side (odd numbers), from the south
    # ---- no. 1: the white functionalist villa with a round stair tower and roof terraces
    h = villa('Gaabensevej 1', 615807692, D=13, wall=W, roof=FELT, axis='s', hip=(1, 1), e=9.0, r=.35, ov=.05); f = h.F[0]; w = f.L; OCH = (.50, .34, .09); FRM = (.28, .15, .05)
    for z in (3.0, 6.0, 8.9): f.box(-.15, w * .62, z, z + .14, OCH, .18, 0)
    for z0 in (1.0, 4.0, 6.9):
        for x, ww2, n in ((w * .13, 2.0, 4), (w * .34, .8, 1), (w * .5, 1.0, 2)): f.window(x, z0, z0 + 1.35, ww2, n, 1, FRM, .09)
    door(h, w * .55, .5, (.30, .14, .05), 1.1)
    Q = G.runding(h, f, w * .76, 4.4, 2.0, 11.6, W, None, None, (.45, .45, .43))
    for k, x in enumerate((w * .76 - .3, w * .76 + .45)): f.rect(x - .22, x + .22, 1.6, 8.2, FRM, 2.06); f.rect(x - .16, x + .16, 1.7, 8.1, GLASS, 2.075)
    for g_, z in ((h.F[0], 9.0), (h.F[1], 9.0), (h.F[3], 9.0)):
        for k in range(int(g_.L / .9) + 1): g_.box(k * .9, k * .9 + .05, z, z + 1.0, DGREY, -.1, -.15)
        g_.box(0, g_.L, z + .95, z + 1.02, DGREY, -.1, -.16)
    for gs in (h.F[1],):                                                                                # west and south sides: nielsen.py
        for z0 in (1.0, 4.0, 6.9): win(gs, [gs.L * .25, gs.L * .7], 1.2, z0, z0 + 1.35, 2, 1, FRM, None)
    g_ = G.ris(h, f, w * .86, w * 1.0, 1.2, 2.9, P(), wall=W, lid=(.45, .45, .43)); g_.rect(.3, g_.L - .3, 0, 2.3, WHITE, .03)
    front(h, 's', (.45, .65)); bush(h, w * .15, 3.0, .6); bush(h, w * .3, 3.2, .45)

    # ---- no. 1B: white house with a front gable, hedge and black railing
    def nr1b(h, f, w): gable(h, w * .28, w * .74, 2.6, W, WHITE, .2, [(w * .51, h.e - .1, h.e + 1.25, 1.7, 3, 2)], roof=(.10, .12, .14)); bush(h, w * .1, 1.2, .55)
    hus('Gaabensevej 1B', 615804927, W, (.10, .12, .14), e=3.5, r=3.6, hip=(.5, .5), g=(.14, .36), g2=(.62,), doors=(.88,), base=.5, hedge_='i', extra=nr1b)
    # red brick house with a front gable
    hus('Gaabensevej 3', 615806466, RED, BT, e=3.0, r=3.4, hip=(.5, .5), g=(.13, .72, .88), g2=(.4,), plint=(.3, .29, .27), gables=((.2, .62, 1.9, None, .35, WHITE, ((.41, .1, 1.3, 1.3, 2, 2),)),), sky=(.82,), band=(2.55, STONE))
    # ---- no. 3A: Salon Likope, white with a black dormer and a white gable wing
    def nr3a(h, f, w):
        gable(h, w * .66, w * 1.0, 3.3, W, WHITE, .1, [(w * .83, h.e - .05, h.e + 1.45, 1.9, 3, 2)], roof=BT)
        dorm(h, w * .36, 1.9, (.03, .033, .038), BT, (.03, .033, .038), 3, .2, 1.7, True)
        win(f, [w * .08, w * .34], 1.7, .9, 2.35, 3, 2); win(f, [w * .57], 1.3, .9, 2.35, 2, 2); win(f, [w * .83], 2.1, .9, 2.35, 3, 2)
        f.rect(w * .41, w * .52, .1, 2.45, BLACK, .05); door(h, w * .465, .15, (.68, .68, .66), .9)
        shoplabel(f, w * .45, 2.68, 2.8, .3, 'SALON LIKOPE', '#77797c', '')
        f.box(w * .0 - .05, w * .66, 2.82, 3.0, W, .12, 0)
        h.pois = [('Salon Likope', 'butik', 'frisor', f.p(w * .46, 0, .4)[:2])]
    hus('Gaabensevej 3A, Salon Likope', 615808354, W, BT, e=3.0, r=4.0, D=10, plint=(.5, .5, .48), chim=(), extra=nr3a)
    # ---- 5-7: dark grey rendered, two floors
    hus('Gaabensevej 5-7', 615806097, (.135, .14, .15), FELT, e=5.6, r=1.2, g=(.2, .62), u=(.14, .38, .62, .86), ww=1.3, uw=1.0, doors=(.9,), chim=(.3,))
    # ---- no. 9: Slap a' Bodega, red brick, green woodwork
    h = villa("Gaabensevej 9, Slap a' Bodega", 615806398, D=11, wall=RED, roof=FELT, axis='s', hip=(1, 1), e=6.1, r=.5, ov=.15); f = h.F[0]; w = f.L; GRN = (.025, .075, .045)
    for x in (.11, .34, .53, .71, .89): f.window(x * w, 3.85, 5.35, 1.3, 1, 1, (.50, .62, .72), .09)
    door(h, w * .11, .15, WHITE, 1.1)
    for x0, x1 in ((.25, .58), (.73, .98)):
        f.box(x0 * w, x1 * w, 0, 1.4, GRN, .14, 0); f.rect(x0 * w, x1 * w, 1.4, 2.65, WHITE, .05)
        n = 3; u_ = (x1 - x0) * w / n
        for k in range(n): f.rect(x0 * w + k * u_ + .08, x0 * w + (k + 1) * u_ - .08, 1.5, 2.55, GLASS, .075)
        f.rect(x0 * w, x1 * w, 2.05, 2.12, WHITE, .09)
        cx = (x0 + x1) / 2 * w; f.poly([(cx + .7 * math.cos(t), .75 + .4 * math.sin(t)) for t in [math.tau * k / 14 for k in range(14)]], WHITE, .16); f.label(cx, .75, 1.1, .34, .18, 'TUBORG', '#14532d', '#f2f2ee')
    f.rect(.59 * w, .72 * w, 0, 2.65, GRN, .05); door(h, w * .655, .25, WHITE, 1.0)
    shoplabel(f, w * .63, 3.28, 2.1, .34, "Slap a'", '#f2f2ee', '', .1); shoplabel(f, w * .68, 2.92, 3.2, .52, 'BODEGA', '#f2f2ee', '', .1)
    h.pois = [("Slap a' Bodega", 'mad', 'bar', f.p(w * .65, 0, .5)[:2])]
    # ---- no. 11: white house, black tiled roof, dormer
    hus('Gaabensevej 11', 615804252, W, BT, e=3.1, r=3.7, g=(.16, .42, .68), doors=(.88,), dorms=((.48, 2.0, W, BT, WHITE, 3),))
    # ---- 13-17: one outline holds a small yellow house, a grey rendered one and a brick house
    hus('Gaabensevej 13', 615808427, OCHRE, RT, cut=(0, .23), D=9, e=2.9, r=3.9, g=(.58, .84), doors=(.22,), dorms=((.6, 1.5, W, CORR, WHITE, 2),), chim=(.4,))
    hus('Gaabensevej 15', 615808427, (.40, .41, .42), FELT, cut=(.23, .64), D=9.5, e=5.7, r=1.1, g=(.14, .36, .82), u=(.14, .44, .82), doors=(.6,), ww=1.3, chim=(), trim=W)
    def brickgrey(h, f, w): f.rect(0, w, 0, 2.75, GREY, .02); win(f, [w * .48, w * .84], 1.25, .95, 2.3); door(h, w * .14, .15)
    hus('Gaabensevej 17', 615808427, RED, BT, cut=(.64, 1.0), D=9.5, e=5.7, r=2.6, u=(.48, .84), ww=1.25, sky=(.3, .7), chim=(), extra=brickgrey)
    hus('Gaabensevej 19', 615806955, W, RT, cut=(0, .5), D=8.5, e=2.9, r=3.4, g=(.42, .76), doors=(.14,), dorms=((.55, 1.4, W, BLACK),), chim=(.9,))
    hus('Gaabensevej 21', 615806955, LGREY, CORR, cut=(.5, 1.0), D=8.5, e=2.9, r=3.4, g2=(.4,), doors=(.8,), dorms=((.45, 1.4, W, BLACK),), chim=())
    hus('Gaabensevej 23', 615804686, BROWN, CORR, cut=(0, .48), D=9, e=2.9, r=3.3, g=(.45, .75), doors=(.14,), dorms=((.6, 1.7, W, BLACK, DARK, 2),), chim=(.3,))
    def nr25(h, f, w):
        RS = (.40, .030, .022); f.rect(0, w, 0, 2.95, RS, .02); win(f, [w * .22, w * .52], 1.6, 1.0, 2.25, 2, 1); door(h, w * .8, .12, WHITE, 1.0)
        for gs in (h.F[1], h.F[3]): gs.rect(0, gs.L, 0, 2.95, RS, .02); win(gs, [gs.L * .3, gs.L * .7], 1.0, 1.0, 2.25, 2, 1)
    hus('Gaabensevej 25', 615804686, RED, BT, cut=(.48, 1.0), D=10, e=5.7, r=1.6, hip=(1, 1), u=(.27, .73), ww=1.5, chim=(), extra=nr25)
    # ---- 27: white with a front gable
    hus('Gaabensevej 27', 615807282, W, BT, e=3.1, r=3.8, g=(.12, .32, .55, .74), doors=(.91,), gables=((.45, .84, 2.0, None, .9, WHITE, ((.56, -.3, .9, .8, 2, 2), (.73, -.3, .9, .8, 2, 2))),), sky=(.14, .25))
    hus('Gaabensevej 29', 615806209, (.36, .36, .34), RTB, cut=(0, .52), D=9, e=2.9, r=3.8, g=(.55, .83), doors=(.15,), dorms=((.62, 1.5, DGREY, BLACK),), chim=(.5,))
    hus('Gaabensevej 31', 615806209, BROWN, RTB, cut=(.52, 1.0), D=9, e=2.9, r=3.8, g2=(.37,), doors=(.82,), dorms=((.45, 1.5, DGREY, BLACK),), chim=())
    def nr33(h, f, w): gable(h, w * .38, w * .96, 2.1, YEL, WHITE, .9, [(w * .56, h.e - .35, h.e + .95, .8, 2, 2), (w * .77, h.e - .35, h.e + .95, .8, 2, 2)])
    hus('Gaabensevej 33', 615805542, B(.58, .42, .18), CORR, e=3.1, r=3.5, g=(.34, .72), doors=(.9,), chim=(.25,), extra=nr33)
    hus('Gaabensevej 35', 615804028, TAN, RT, cut=(0, .5), e=5.3, r=2.2, g=(.3, .72), u=(.3, .72), fr=(.20, .06, .035), chim=(.2,))
    hus('Gaabensevej 37', 615804028, (.50, .47, .38), RT, cut=(.5, 1.0), D=9.5, e=5.3, r=2.2, g=(.28, .7), u=(.28, .7), chim=())
    hus('Gaabensevej 39', 615808502, RED, BT, e=3.3, r=4.2, g=(.2, .42, .78), gables=((.08, .52, 2.4, None, .5, WHITE, ((.3, -.1, 1.2, 1.2, 2, 2),)),), dorms=((.76, 1.4, DGREY, BLACK),), base=.5)
    hus('Gaabensevej 41', 615805095, RED, RT, e=3.3, r=3.8, hip=(.5, .5), g=(.2, .5, .8), gables=((.5, .96, 2.2, None, .5, None, ((.73, -.1, 1.2, 1.2, 2, 2),)),), base=.5, hedge_='i')
    def nr43(h, f, w):
        gable(h, w * .06, w * .74, 3.2, (.05, .065, .095), WHITE, .1, [(w * .4, h.e - .1, h.e + 1.25, 1.8, 3, 2)], roof=RT); bay(h, w * .36, 2.3, 3.1, (.05, .065, .095), RT)
    hus('Gaabensevej 43', 615807984, (.05, .065, .095), RT, cut=(0, .5), e=5.3, r=3.0, g=(.8,), u=(.85,), chim=(.9,), hedge_='h', quoin=W, extra=nr43)
    hus('Gaabensevej 45', 615807984, (.66, .66, .62), RT, cut=(.5, 1.0), D=10, e=5.3, r=2.9, g=(.34, .58, .86), u=(.14, .42, .68, .88), ww=1.0, doors=(.13,), chim=(.45, .85), trim=W)
    # ---- no. 47: the big red brick mansion with a slate roof and a copper turret
    h = villa('Gaabensevej 47', 615804579, D=13, wall=ORED, roof=BT, axis='s', hip=(1, 1), e=10.2, r=3.6); f = h.F[0]; w = f.L; COP = (.12, .28, .22)
    f.rect(0, w, 0, 1.2, (.33, .32, .30), .03)
    for z in (4.35, 7.25, 10.0): f.box(-.1, w + .1, z, z + .2, CREAM, .14, 0)
    for z0 in (1.9, 4.95, 7.85):
        win(f, [w * .32, w * .68], 1.25, z0, z0 + 1.65, 2, 3); win(f, [w * .5], 1.0, z0, z0 + 1.65, 2, 3) if z0 > 2 else None
    door(h, w * .5, .9, (.20, .22, .22), 1.3); win(f, [w * .32, w * .5, w * .68], .9, .2, .85, 2, 1, WHITE, None)
    for x in (w * .1, w * .9):
        g_ = G.ris(h, f, x - 1.6, x + 1.6, .7, 10.2, P(), wall=ORED, lid=(.25, .25, .27))
        for z0 in (1.9, 4.95, 7.85): win(g_, [g_.L / 2], 1.7, z0, z0 + 1.65, 3, 3)
        for k in range(int(g_.L / .3) + 1): g_.box(k * .3, k * .3 + .05, 10.2, 11.0, W, .06, 0)
        g_.box(0, g_.L, 10.95, 11.05, W, .09, 0); dorm(h, x, 2.0, W, BT, WHITE, 2, .9, 1.3, True)
    for x in (w * .34, w * .66): dorm(h, x, 1.1, W, BT, WHITE, 1, 1.8, 1.0, True)
    for gs in (h.F[1], h.F[3]):
        for z0 in (1.9, 4.95, 7.85): win(gs, [gs.L * .25, gs.L * .55, gs.L * .82], 1.1, z0, z0 + 1.6, 2, 3)
    t = h.F[1].L / 2; q = lambda s, o: f.p(w / 2 + s, 0, -t + o)[:2]
    h.block([q(-1.5, 1.5), q(1.5, 1.5), q(1.5, -1.5), q(-1.5, -1.5)], 13.4, 16.2, W, COP); h.block([q(-1.0, 1.0), q(1.0, 1.0), q(1.0, -1.0), q(-1.0, -1.0)], 16.2, 17.1, COP, COP); h.block([q(-.45, .45), q(.45, .45), q(.45, -.45), q(-.45, -.45)], 17.1, 17.7, COP, COP); h.block([q(-.05, .05), q(.05, .05), q(.05, -.05), q(-.05, -.05)], 17.7, 19.6, W)
    for k in (-.9, 0, .9):
        for o in (1.51,): f.window(w / 2 + k, 14.0, 15.5, .6, 1, 2, COP, .06, -t + o)
    front(h, 'i', (.45, .55)); bush(h, w * .12, 1.6, .7); bush(h, w * .7, 1.8, .9)
    # ---- 49-57: brick houses with front gables
    def nr49(h, f, w):
        gable(h, w * .42, w * .88, 2.6, RED, WHITE, .8, [(w * .65, h.e - .5, h.e + .85, 1.6, 3, 2)], roof=RT); bay(h, w * .66, 2.6, 3.0, RED)
    hus('Gaabensevej 49', 615805858, RED, RT, e=5.0, r=3.4, g=(.16, .32), u=(.14, .32), ww=1.0, dorms=(), chim=(.82,), extra=nr49, hedge_='h', gap=(.75, 1))
    def g51(name, i, win_=True):
        h = gavl(name, i, RED, RT, e=3.6, r=4.6, lower=(.28,), upper=(.5,), base=.4, hedge_='i'); f = h.F[0]; bay(h, f.L * .7, 2.2, 2.9, W); return h
    g51('Gaabensevej 51', 615807575); g51('Gaabensevej 53', 615807460)
    # ---- 59: red brick with white corner stones; 61: Inksane Studio in the corner house
    def nr59(h, f, w): gable(h, w * .5, w * .96, 2.3, RED, WHITE, .5, [(w * .63, h.e - .4, h.e + .9, .8, 1, 2), (w * .82, h.e - .4, h.e + .9, .8, 1, 2)], ring=True)
    hus('Gaabensevej 59', 615805281, RED, BT, cut=(0, .47), D=11, e=4.3, r=3.6, g=(.14, .36, .64, .82), ww=1.0, base=.5, quoin=W, chim=(), extra=nr59, hedge_='h', hood=(.55, .52, .46))
    def nr61(h, f, w):
        GR = (.42, .43, .44); g_ = G.ris(h, f, 0, w, .22, 3.35, P(), wall=GR, lid=(.55, .55, .54))
        for x, ww2 in ((.2, 2.5), (.84, 2.3)):
            g_.rect(x * w - ww2 / 2, x * w + ww2 / 2, .55, 2.75, (.015, .014, .013), .04); g_.label(x * w, 1.75, ww2 * .85, .5, .06, 'Inksane', '#f2f2ee', ''); g_.label(x * w, 1.2, ww2 * .6, .24, .06, 'Studio', '#c9a86a', '')
        door(h, w * .46, .15, (.04, .04, .045), 1.2, g_); g_.rect(w * .57, w * .71, 1.45, 2.35, (.012, .012, .014), .05); g_.label(w * .64, 1.9, w * .12, .42, .07, 'Inksane', '#ffffff', '')
        for x in (.2, .42, .7, .88):
            win(f, [x * w], 1.0, 4.0, 5.9, 1, 2, WHITE, STONE, (.33, .30, .25))
        dorm(h, w * .35, 2.6, (.06, .065, .07), BT, WHITE, 3, .3, 1.3)
        h.pois = [('Inksane Studio', 'butik', 'generic', f.p(w * .46, 0, .5)[:2])]
    hus('Gaabensevej 61, Inksane Studio', 615805281, RED, BT, cut=(.53, 1.0), D=11.5, e=6.6, r=2.9, chim=(.95,), trim=(.33, .30, .25), extra=nr61)
    def nr63(h, f, w): dorm(h, w * .28, 3.3, W, BT, WHITE, 5, .3, 1.35); f.rect(w * .52, w, 0, 2.9, NAVY, .02); win(f, [w * .64, w * .88], 1.5, .9, 2.25, 3, 2)
    hus('Gaabensevej 63-65', 615804931, (.33, .33, .31), BT, e=3.1, r=3.8, hip=(.5, .5), g=(.1, .27, .42), sky=(.44,), chim=(), extra=nr63)
    hus('Gaabensevej 67', 615808402, PBLUE, BT, cut=(0, .55), D=9.5, e=3.0, r=3.4, hip=(.5, .5), g=(.2, .5, .8), dorms=((.55, 2.0, W, BT, WHITE, 3),), chim=())
    def set_back(name, i, cut, back):                                   # no. 69 stands well back from the pavement
        poly, a, b, dd = frame(i, cut); n = ((b[1] - a[1]) / math.dist(a, b), -(b[0] - a[0]) / math.dist(a, b))
        a2, b2 = (a[0] - n[0] * back, a[1] - n[1] * back), (b[0] - n[0] * back, b[1] - n[1] * back)
        h = G.villa(name, a2, b2, 8.0, wall=TAN, roof=BT, axis='s', hip=(0, 0), e=2.9, r=3.3); h.clear = unary_union([h.foot.buffer(.3), Polygon([a, b, b2, a2])]); h.a, h.b = a, b; H.append(h); f = h.F[0]; w = f.L
        win(f, [w * .18, w * .38], 1.1, .95, 2.3); win(f, [w * .74], 2.0, .95, 2.3, 3, 2); door(h, w * .56)
        dorm(h, w * .5, min(5.0, w * .66), (.55, .20, .05), BT, WHITE, 5, .25, 1.35); chimney(h, w * .5, 5.4, 6.9); return h
    set_back('Gaabensevej 69', 615808402, (.56, 1.0), 7.0)
    # ---- 71-73: cream villa with two gables, and the red brick house with yellow ones
    def nr71(h, f, w):
        for x0, x1 in ((.03, .42), (.66, .99)):
            gable(h, w * x0, w * x1, 2.5, PALEY, WHITE, .7, [(w * (x0 + x1) / 2 - .6, h.e - .9, h.e + .45, .9, 2, 2), (w * (x0 + x1) / 2 + .6, h.e - .9, h.e + .45, .9, 2, 2)], ring=True)
    hus('Gaabensevej 71', 615808265, PALEY, BT, cut=(0, .6), D=9.5, e=5.2, r=2.8, g=(.14, .3, .52, .76, .9), u=(.54,), quoin=W, ww=1.05, chim=(.47,), trim=W, hedge_='s', extra=nr71)
    def red_gable(h, f, w, x0=.45, x1=.98):
        gable(h, w * x0, w * x1, 2.4, RED, (.62, .48, .20), .7, [(w * (x0 + x1) / 2, h.e - .8, h.e + .6, 1.4, 2, 2)], ring=True)
    hus('Gaabensevej 73-75', 615808265, RED, BT, cut=(.6, 1.0), D=10, e=4.4, r=3.4, g2=(.72,), g=(.24,), base=.5, hood=(.66, .52, .22), quoin=(.66, .52, .22), dorms=((.24, 1.7, (.30, .02, .02), BT, WHITE, 2),), chim=(), hedge_='i',
        extra=red_gable)
    def nr77(h, f, w): gable(h, w * .06, w * .6, 2.6, RED, (.62, .48, .20), .6, [(w * .33, h.e - .8, h.e + .6, 1.3, 2, 2)], ring=True); bay(h, w * .33, 2.6, 3.0, RED, fr=WHITE)
    hus('Gaabensevej 77', 615804800, RED, BT, e=4.2, r=3.6, g=(.8,), ww=1.3, base=.5, dorms=((.8, 1.6, DGREY, BT),), extra=nr77, hedge_='i')
    hus('Gaabensevej 79', 615804613, RED, BT, e=2.9, r=3.0, g=(.45, .75), doors=(.18,), dorms=((.55, 2.0, (.12, .18, .06), BLACK, WHITE, 2),), chim=(.3,))
    hus('Gaabensevej 81', 615805790, RED, RT, e=3.1, r=3.8, g=(.25, .55, .8), chim=(.6,))

    # ============================================================ east side (even numbers), from the south
    # ---- Jensby bakery: two floors of yellow brick with dark frames
    def jensby(h, f, w):
        DK = (.09, .03, .025)
        for x in (.08, .25, .42, .59, .82):
            ww2 = 2.0 if x > .8 else 1.05; f.box(x * w - ww2 / 2 - .2, x * w + ww2 / 2 + .2, 5.45, 5.75, B(.33, .24, .14), .1, 0); win(f, [x * w], ww2, 3.75, 5.4, 2, 1, DK, STONE)
        for x in (.155, .335, .5, .66): f.poly([(x * w - .22, 4.55), (x * w, 4.33), (x * w + .22, 4.55), (x * w, 4.77)], (.30, .07, .045), .03)
        for z in (3.15, 3.35, 6.05): f.box(-.03, w + .03, z, z + .1, B(.28, .18, .11), .08, 0)
        # seen from the street (from the west) the shop front is at the right-hand, southern end
        x0 = w * .55; f.rect(x0, w * .985, 0, 3.05, W, .09)
        f.rect(x0 + .5, w * .87, .75, 2.35, (.30, .16, .07), .12); f.rect(x0 + .6, w * .87 - .1, .85, 2.25, GLASS, .13); f.rect(w * .875, w * .945, .12, 2.35, (.30, .16, .07), .12); f.rect(w * .882, w * .938, .5, 2.25, GLASS, .13)
        f.label((x0 + w * .985) / 2, 2.72, 3.1, .62, .14, 'Jensby', '#a3151d', '#f2f2ee'); f.label(x0 + (w * .87 - x0) / 2, 1.05, 2.0, .3, .15, 'BAGERI & KONDITORI', '#5a3416', '#f2e6cf')
        win(f, [w * .08, w * .3], 1.25, 1.0, 2.55, 1, 1, DK); f.label(w * .08, 2.25, .9, .24, .1, 'SURDEJ', '#5a3416', '#e9d9a8'); door(h, w * .45, .15, (.07, .022, .018), 1.2)
        for x in (.19, .39):
            f.rect(x * w - .25, x * w + .25, 2.0, 3.6, W, .45); f.label(x * w, 2.8, 1.3, .26, .47, 'ÅBEN', '#a3151d', '#f2f2ee', 1)
        skylights(h, [w * .25, w * .66, w * .74], 1.2)
        h.pois = [('Jensby Bageri & Konditori', 'mad', 'bakery', f.p(w * .76, 0, .5)[:2])]
    hus('Jensby Bageri, Gaabensevej', 615804560, B(.42, .31, .16), BT, cut=(.46, 1.0), D=9, e=6.4, r=3.2, fr=(.09, .03, .025), plint=(.2, .15, .1), chim=(), extra=jensby)
    hus('Gaabensevej, huset nord for Jensby', 615804560, B(.30, .10, .07), RT, cut=(0, .46), D=8, e=3.2, r=3.4, g=(.18, .42, .68, .88), dorms=((.3, 1.6, RED, RT, WHITE, 2), (.7, 1.6, RED, RT, WHITE, 2)), chim=(.5,))
    # ---- no. 2: FTV Teknisk Tryghed and Airbox, one low brick house with arched shop windows and a cornice
    h = villa('Gaabensevej 2, FTV og Airbox', 615805573, D=11, wall=RED, roof=FELT, axis='s', hip=(1, 1), e=4.6, r=.25, ov=.02); f = h.F[0]; w = f.L; DR = B(.28, .09, .06)
    for fc in (h.F[0], h.F[3], h.F[1]):
        for k in range(int(fc.L / .55)):
            x = .3 + k * .55; fc.poly([(x - .16, 4.0), (x + .16, 4.0), (x + .16, 4.25), (x, 4.42), (x - .16, 4.25)], (.62, .56, .44), .03)
        fc.box(-.1, fc.L + .1, 4.55, 4.8, DR, .16, 0); fc.box(-.05, fc.L + .05, 3.75, 3.9, DR, .09, 0); fc.rect(0, fc.L, 0, .5, (.25, .2, .17), .03)
        n = max(2, round(fc.L / 3.3)); u_ = fc.L / n
        for k in range(n):
            x = (k + .5) * u_; glassw = min(2.4, u_ - .7)
            fc.poly([(x - glassw / 2 - .2, .5), (x + glassw / 2 + .2, .5), (x + glassw / 2 + .2, 2.65)] + [(x + (glassw / 2 + .2) * math.cos(t), 2.65 + .85 * math.sin(t)) for t in [math.pi * j / 8 for j in range(1, 8)]] + [(x - glassw / 2 - .2, 2.65)], DR, .02)
            fc.rect(x - glassw / 2, x + glassw / 2, .75, 2.6, WHITE, .05); fc.rect(x - glassw / 2 + .07, x + glassw / 2 - .07, .82, 2.53, GLASS, .065)
            fc.poly([(x - glassw / 2, 2.65), (x + glassw / 2, 2.65)] + [(x + glassw / 2 * math.cos(t), 2.65 + .68 * math.sin(t)) for t in [math.pi * j / 8 for j in range(1, 8)]], (.018, .019, .022), .055)
            fc.label(x, 3.05, .8, .3, .07, 'Airbox' if fc is h.F[0] and k == 0 else 'FTV', '#ffffff', ''); fc.label(x, 2.78, min(1.8, glassw), .18, .07, 'INTERNET & TELEFONI' if fc is h.F[0] and k == 0 else 'Teknisk Tryghed', '#ffffff', '')
    f.label(.35, 2.2, .5, .5, .08, '2', '#202020', '')
    h.pois = [('FTV Teknisk Tryghed', 'butik', 'generic', f.p(w * .3, 0, .5)[:2]), ('Airbox', 'butik', 'generic', f.p(w * .82, 0, .5)[:2])]
    # ---- no. 2B and 2C: brick with white corner stones and stepped / pointed gables
    def nr2b(h, f, w):
        for x0, x1, z in ((0, .56, 7.1), (.08, .48, 8.2), (.18, .38, 9.1)): f.box(x0 * w, x1 * w, 5.6 if x0 == 0 else z - 1.1, z, RED, .12, 0); f.box(x0 * w - .1, x1 * w + .1, z, z + .16, W, .2, 0)
        f.poly([(.18 * w, 9.25), (.38 * w, 9.25), (.28 * w, 9.95)], W, .1)
        for x in (.18, .38): win(f, [x * w], 1.0, 4.4, 6.0, 1, 2, WHITE, STONE, (.62, .60, .55))
        win(f, [.28 * w], 1.9, 1.65, 3.35, 2, 2, WHITE, STONE, (.62, .60, .55))
        dorm(h, w * .78, 1.3, W, (.12, .13, .15), WHITE, 1, .5, 1.1, True)
        for x in (0, .56 * w - .3, w - .3):
            for k in range(13): f.box(x - (.0 if k % 2 else .08), x + .3, k * .42 + .04, k * .42 + .36, W, .16, 0)
    hus('Gaabensevej 2B', 615805617, RED, RT, D=9, e=5.4, r=3.0, g=(.7, .87), ww=1.1, base=.9, hood=(.62, .60, .55), plint=(.55, .55, .53), band=(3.25, W), chim=(), extra=nr2b)
    def nr2c(h, f, w):
        win(f, [w * .5], 2.6, 1.55, 3.0, 4, 2, (.09, .03, .025)); f.label(w * .5, 3.35, 2.8, .3, .1, 'MED TRANSPORT', '#1c3f86', '#f2f2ee'); f.label(w * .06, 2.5, .5, .42, .1, '2c', '#202020', '#e8e8e4')
        dorm(h, w * .42, 1.3, W, (.12, .13, .15), WHITE, 2, .4, 1.1, True)
        h.pois = [('MED Transport', 'service', 'office', f.p(w * .5, 0, .4)[:2])]
    hus('Gaabensevej 2C', 615806037, RED, RT, D=9, e=4.0, r=3.4, base=.8, plint=(.55, .55, .53), quoin=W, chim=(.85,), extra=nr2c)
    # ---- 4-6: pediment house, HøreCenter, and the Fald-Ind grill (seen from the street the order is north to south)
    def pediment(h, f, w):
        f.rect(0, w, 0, 3.05, (.66, .65, .62), .03); win(f, [w * .3], 1.3, 1.0, 2.35); door(h, w * .76, .12, WHITE, 1.0)
        for x in (.3, .72): win(f, [x * w], 1.1, 3.85, 5.45, 1, 2, WHITE, W, W)
        f.box(-.05, w + .05, 6.0, 6.18, W, .2, 0); f.poly([(.08 * w, 6.18), (.92 * w, 6.18), (.5 * w, 7.45)], W, .08); f.poly([(.16 * w, 6.3), (.84 * w, 6.3), (.5 * w, 7.25)], RED, .1); f.box(0, w, 7.5, 7.7, RED, .08, 0); f.rect(0, w, 6.2, 7.5, RED, .02)
    hus('Gaabensevej 4', 615807462, RED, FELT, cut=(.66, 1.0), D=9, e=6.3, r=.9, chim=(), extra=pediment)
    def hore(h, f, w):
        GR = (.50, .49, .50); f.rect(0, w, 0, 3.05, GR, .03)
        win(f, [w * .09, w * .27], 1.05, 1.0, 2.4, 2, 3); win(f, [w * .6, w * .88], 1.6, 1.0, 2.4, 3, 3); door(h, w * .74, .15, WHITE, 1.1)
        f.box(w * .56, w * .93, 2.62, 3.2, (.72, .72, .70), .1, 0); f.label(w * .745, 2.9, 3.4, .42, .13, 'HøreCenter', '#d9651c', '')
        for x in (.6, .85): win(f, [x * w], 1.2, 3.9, 5.45, 1, 1, WHITE, W, W)
        win(f, [w * .14, w * .36], 1.2, 3.9, 5.45, 1, 1, WHITE, W, W)
        h.pois = [('HøreCenter', 'butik', 'generic', f.p(w * .74, 0, .4)[:2])]
    hus('Gaabensevej 4, HøreCenter', 615807462, RED, FELT, cut=(.24, .66), D=9.5, e=5.9, r=.8, chim=(), extra=hore)
    h = villa('Fald-Ind Grill og Pizza', 615807462, cut=(.0, .24), D=8, wall=(.38, .55, .68), roof=FELT, axis='s', hip=(1, 1), e=3.0, r=.2, ov=.05); f = h.F[0]; w = f.L; YL = (.72, .55, .05)
    for k in range(int(w / .22)): f.rect(k * .22, k * .22 + .03, 0, 3.0, (.26, .40, .52), .015)
    for x in (0, w - .22): f.box(x, x + .22, 0, 3.0, YL, .1, 0)
    f.box(0, w, 3.0, 3.95, (.72, .72, .70), .2, 0); f.label(w / 2, 3.66, w * .7, .48, .23, 'Fald-Ind', '#a3151d', '#f2f2ee'); f.label(w / 2, 3.22, w * .66, .3, .23, 'Pizza og Grillbar', '#a3151d', '#f2f2ee')
    win(f, [w * .34], w * .48, .7, 2.5, 2, 1, (.62, .63, .64), None); door(h, w * .76, .12, (.45, .47, .50), 1.0)
    h.pois = [('Fald-Ind Grill og Pizza', 'mad', 'fast_food', f.p(w * .5, 0, .4)[:2])]
    # ---- 8-12
    hus('Gaabensevej 8-10', 615808191, LGREY, RTB, e=2.9, r=3.9, g=(.1, .24, .38, .53, .7, .85), ww=.95, dorms=((.4, 1.7, W, RT, WHITE, 3),), sky=(.2, .72), chim=(), hedge_='w', gap=(.9, 1))
    def nr12(h, f, w): gable(h, w * .34, w * .7, 2.7, NAVY, None, .9, [(w * .45, h.e - .55, h.e + .8, .75, 1, 2), (w * .6, h.e - .55, h.e + .8, .75, 1, 2)], roof=RTB)
    hus('Gaabensevej 12', 615807066, NAVY, RTB, e=3.2, r=3.4, hip=(.5, .5), g=(.12, .28, .72, .88), ww=.9, doors=(.5,), base=.35, chim=(), extra=nr12)
    hus('Gaabensevej 14', 615804683, (.66, .46, .15), CORR, cut=(.5, 1.0), D=8, e=2.6, r=3.2, g=(.55, .82), doors=(.2,), sky=(.6,), chim=(.3,))
    hus('Gaabensevej 16', 615804683, (.30, .04, .03), CORR, cut=(0, .5), D=8, e=2.6, r=3.2, g=(.25, .55), doors=(.84,), dorms=((.55, 1.5, W, BLACK),), chim=(), hedge_='w')
    hus('Gaabensevej 18', 615808341, B(.50, .42, .27), FELT, D=8.5, e=5.6, r=1.2, hip=(1, 1), g=(.12, .32, .7, .9), u=(.12, .32, .5, .7, .9), ww=1.0, doors=(.5,), chim=())
    hus('Gaabensevej 20', 615805292, NAVY, CORR, cut=(0, .5), D=8.5, e=2.9, r=3.3, g=(.55, .8), doors=(.2,), dorms=((.6, 1.4, W, BLACK),), chim=())
    hus('Gaabensevej 22', 615805292, (.62, .62, .58), CORR, cut=(.5, 1.0), D=8.5, e=2.9, r=3.3, g=(.2, .45), doors=(.8,), dorms=((.4, 1.4, W, BLACK),), sky=(.72,), chim=())
    def garden(h, f, w):
        bush(h, w * .2, 2.0, .8); bush(h, w * .5, 2.6, .7); bush(h, w * .8, 1.6, 1.0)
    hus('Gaabensevej 24-26', 615804194, (.62, .62, .58), BT, e=2.9, r=3.4, g=(.2, .45, .75), dorms=((.3, 1.4, W, BT),), sky=(.62, .8), chim=(), hedge_='i', extra=garden)
    hus('Gaabensevej 28', 615807857, W, RTB, cut=(.5, 1.0), D=8.5, e=2.8, r=3.5, g=(.3,), doors=(.65, .86), dorms=((.45, 1.4, RED, BLACK),), chim=(.1,))
    hus('Gaabensevej 30', 615807857, TAN, RTB, cut=(0, .5), D=8.5, e=2.8, r=3.5, g=(.6, .85), doors=(.2,), dorms=((.55, 1.4, RED, BLACK),), chim=())
    hus('Gaabensevej 32', 615806971, W, RTB, cut=(.5, 1.0), D=8.5, e=2.8, r=3.4, g2=(.4,), doors=(.8,), dorms=((.45, 1.5, RTB, BLACK),), chim=(), hedge_='h', gap=(.6, 1))
    hus('Gaabensevej 34', 615806971, W, BT, cut=(0, .5), D=8.5, e=2.8, r=3.4, g=(.6,), g2=(.3,), doors=(.85,), dorms=((.5, 1.5, W, BLACK),), chim=())
    hus('Gaabensevej 36', 615806909, OCHRE, BT, cut=(0, .5), D=8.5, e=2.8, r=3.4, g2=(.42,), doors=(.83,), dorms=((.5, 1.4, DGREY, BT),), chim=(), hedge_='h', gap=(.0, .1))
    hus('Gaabensevej 38', 615806909, W, BT, cut=(.5, 1.0), D=8.5, e=2.8, r=3.4, g=(.7,), doors=(.3,), dorms=((.6, 1.4, DGREY, BT),), chim=(.1,))
    hus('Gaabensevej 40', 615804684, W, RT, e=2.9, r=3.5, g=(.2, .5, .78), doors=(.92,), sky=(.55,), chim=(), hedge_='h', gap=(.3, .7))
    hus('Gaabensevej 42', 615805411, (.50, .62, .76), BT, e=3.0, r=3.9, g=(.12, .28, .5, .8), ww=1.0, sky=(.6,), chim=(), extra=lambda h, f, w: bush(h, w * .15, 1.4, .7))
    # ---- no. 44: yellow brick with a front gable, black roof and clipped trees on the forecourt
    def nr44(h, f, w):
        gable(h, w * .36, w * .7, 2.6, TAN, W, 1.0, [(w * .53, h.e - .2, h.e + 1.1, 1.3, 2, 2)], ring=True)
        for x in (.14, .34, .55, .76, .92): win(f, [x * w], 1.1, .35, 2.45, 2, 2, (.06, .065, .07), None)
        h.trees = [(*f.p(x * w, 0, 1.6)[:2], .42) for x in (.08, .42, .66, .9)]
    hus('Gaabensevej 44', 615808024, TAN, BT, D=10, e=3.6, r=3.8, hip=(.5, .5), chim=(), extra=nr44)
    # ---- Bygma's showroom: white, flat roof, pilasters between big windows
    def showroom(h, fc):
        fc.rect(0, fc.L, 0, .45, (.05, .05, .055), .03); fc.box(-.15, fc.L + .15, 3.55, 3.75, W, .3, 0); fc.box(-.2, fc.L + .2, 4.85, 5.05, DGREY, .24, 0)
        n = max(1, round(fc.L / 3.4)); u_ = fc.L / n
        for k in range(n + 1): x = min(fc.L - .25, max(.25, k * u_)); fc.box(x - .25, x + .25, .45, 3.55, W, .2, 0)
        for k in range(n):
            x = (k + .5) * u_; fc.rect(x - u_ / 2 + .45, x + u_ / 2 - .45, .75, 3.2, (.08, .09, .1), .04); fc.rect(x - u_ / 2 + .53, x + u_ / 2 - .53, .83, 2.6, GLASS, .06); fc.label(x, 2.9, min(2.0, u_ - 1.2), .28, .07, 'SHOWROOM', '#202226', '#e8e8e4')
    h = villa('Bygma', 615808039, D=19, wall=W, roof=FELT, axis='s', hip=(1, 1), e=5.0, r=.15, ov=.02)
    for fc in (h.F[0], h.F[1], h.F[3]): showroom(h, fc)
    for fc in (h.F[0], h.F[1], h.F[3]): fc.label(fc.L * (.5 if fc is not h.F[0] else .25), 4.3, 3.4, .65, .26, 'BYGMA', '#1b2a4a', '#f2f2ee')
    h.F[0].label(h.F[0].L * .78, 4.3, 3.4, .65, .26, 'BYGMA', '#1b2a4a', '#f2f2ee')
    f = h.F[0]; h.pois = [('Bygma', 'butik', 'generic', f.p(f.L * .5, 0, .5)[:2])]
    # flags and the pylon by the drive, north of the showroom (left seen from the street)
    for k, x in enumerate((-2.0, -4.2, -6.4)):
        p = f.p(x, 0, -1.5)[:2]; kasse(h, p, .09, .09, 0, 8.2, W); g_ = h.face(p, f.p(x + 1.0, 0, -1.5)[:2])
        for fc in (g_, h.face(f.p(x + 1.0, 0, -1.5)[:2], p)): fc.rect(.05, 1.0, 5.6, 8.0, W, .01); fc.label(.53, 6.8, 1.9, .42, .03, 'BYGMA', '#b8101f', '#f2f2ee', 1)
    p, q = f.p(-15.2, 0, 1.0)[:2], f.p(-14.0, 0, 1.0)[:2]
    for fc in (h.face(p, q), h.face(q, p)): fc.box(0, fc.L, 0, 4.8, W, .12, 0); fc.label(fc.L / 2, 2.9, 3.4, .7, .14, 'BYGMA', '#b8101f', '#f2f2ee', 1)
    hus('Gaabensevej 50', 615807590, TAN, CORR, cut=(.5, 1.0), D=8.5, e=2.8, r=3.3, g=(.2, .5), doors=(.82,), dorms=((.4, 1.4, W, BLACK),), chim=(), hedge_='i')
    hus('Gaabensevej 52', 615807590, (.06, .065, .08), CORR, cut=(0, .5), D=8.5, e=2.8, r=3.3, g=(.55, .82), doors=(.2,), dorms=((.55, 1.4, W, BLACK),), chim=())
    hus('Gaabensevej 54-56', 615804184, BROWN, RT, D=9, e=2.9, r=3.7, g=(.1, .24, .38, .62, .76, .9), ww=.9, doors=(.5,), dorms=((.24, 1.4, DGREY, BLACK), (.7, 1.3, DGREY, BLACK), (.87, 1.3, DGREY, BLACK)), chim=(.45,), extra=lambda h, f, w: (bush(h, w * .7, 1.8, .9), bush(h, w * .9, 1.4, .7)))
    # ---- Ingo filling station: orange canopy on columns, pumps, shop building behind, price pylon
    poly, a, b, D = frame(615806570); h = G.Hus('Ingo'); h.foot = poly; h.parts = [poly.buffer(-2.0)]; h.clear = poly.buffer(.3); H.append(h); f = h.face(a, b); w = f.L; OR = (.85, .13, .01)
    DD = min(D, 13.0); R4 = [f.p(0, 0, 0)[:2], f.p(w, 0, 0)[:2], f.p(w, 0, -DD)[:2], f.p(0, 0, -DD)[:2]]
    h.lid(R4, 5.35, (.55, .55, .55), True); h.lid(R4[::-1], 4.45, (.62, .62, .60))
    for i in range(4):
        fc = h.face(R4[i], R4[(i + 1) % 4]); fc.rect(0, fc.L, 4.45, 5.35, OR, .02); fc.rect(0, fc.L, 5.05, 5.35, (.62, .03, .02), .04); fc.label(fc.L * .5, 4.85, 2.6, .62, .06, 'ingo', '#ffffff', '')
    for x in (w * .22, w * .78):
        for dd in (DD * .3, DD * .72):
            p = f.p(x, 0, -dd)[:2]; kasse(h, p, .35, .35, 0, 4.45, (.80, .42, .02)); kasse(h, f.p(x + 1.3, 0, -dd)[:2], .6, .6, 0, 1.55, (.75, .12, .02))
    p, q = f.p(-.9, 0, 2.0)[:2], f.p(-.9, 0, .4)[:2]
    for fc in (h.face(p, q), h.face(q, p)): fc.box(0, fc.L, 0, 5.6, OR, .18, 0); fc.label(fc.L / 2, 5.0, 1.4, .5, .2, 'ingo', '#ffffff', ''); fc.label(fc.L / 2, 3.9, 1.3, .36, .2, 'Benzin 95', '#ffffff', ''); fc.label(fc.L / 2, 3.2, 1.3, .36, .2, 'Diesel', '#ffffff', '')
    S4 = [f.p(w * .2, 0, -DD - 9)[:2], f.p(w * .85, 0, -DD - 9)[:2], f.p(w * .85, 0, -DD - 15)[:2], f.p(w * .2, 0, -DD - 15)[:2]]
    h.block(S4, 0, 3.4, W, FELT); g_ = h.face(S4[0], S4[1]); [g_.rect(g_.L * k / 4 + .4, g_.L * (k + 1) / 4 - .4, .1, 2.7, GREY, .02) for k in range(4)]; h.parts = h.parts + [Polygon(S4)]
    h.pois = [('Ingo', 'service', 'fuel', f.p(w * .5, 0, -3)[:2])]
    hus('Gaabensevej 60-62', 615806050, B(.47, .36, .20), FELT, D=8, e=6.0, r=.6, hip=(1, 1), g=(.3, .7), u=(.18, .5, .82), ww=1.05, doors=(.9,), hood=(.45, .08, .05), band=(3.1, (.45, .08, .05)), chim=())
    hus('Gaabensevej 64-66', 615806882, W, BT, D=8, e=2.9, r=3.5, g=(.15, .38, .72, .9), ww=.95, doors=(.55,), sky=(.3, .7), chim=(), hedge_='s')
    hus('Gaabensevej 68-70', 615804828, W, BT, D=8.5, e=3.0, r=3.6, g=(.12, .32, .52, .86), ww=.95, doors=(.68,), dorms=((.72, 1.6, W, BT),), chim=(.3,), hedge_='h', gap=(.55, .8))

    north(G, H, L, els, hus, gavl, villa, win, door, dorm, gable, bay, front, bush, chimney, kasse)
    # paving from the shop fronts out to the pavement (the rest of the front plots are grass)
    for h in H:
        if h.pois and hasattr(h, "F") and not getattr(h, 'nopave', False):
            f = h.F[0]; o = max(1.0, L.distance(Point(f.p(f.L / 2, 0, 0)[:2])) - 5.5)
            PAVED.append((Polygon([f.p(0, 0, 0)[:2], f.p(f.L, 0, 0)[:2], f.p(f.L, 0, o)[:2], f.p(0, 0, o)[:2]]), (128, 124, 118)))
    # asphalt: the filling station's forecourt, and Bygma's drive and car park
    PAVED.append((Polygon([(-21, 1043), (30, 1043), (30, 1099), (-21.3, 1099)]), (70, 70, 73)))
    PAVED.append((Polygon([(-16.5, 985.5), (32, 985.5), (32, 1006), (-16.8, 1006)]), (74, 74, 77)))
    # names that the map still has from before, at these houses
    G.huse.CLAIMED.update({("SLAP A", -33, 748), ('Fald Ind Grill- og Pizzeria', -10, 756), ("Steen's Bageri", -7, 656)})
    return H


# ================================================================ north of Hospitalsvej
def north(G, H, L, els, hus, gavl, villa, win, door, dorm, gable, bay, front, bush, chimney, kasse):
    P, B, WHITE, DARK, BLACK, STONE, GLASS = G.P, G.B, G.WHITE, G.DARK, G.BLACK, G.STONE, G.GLASS
    RED, ORED, BROWN, TAN = B(.38, .13, .085), B(.47, .19, .11), B(.26, .125, .09), B(.46, .35, .21)
    YEL, W, DGREY, GREY, LGREY = B(.55, .38, .12), (.74, .74, .71), (.13, .14, .16), (.34, .35, .36), (.55, .56, .57)
    RT, BT, FELT = (.42, .12, .06), (.045, .05, .062), (.075, .075, .08)
    ASF, CONC = (72, 72, 75), (128, 124, 118)

    def rx(y):
        g = L.intersection(LineString([(-500, y), (900, y)])); g = g if g.geom_type == 'Point' else g.geoms[0]; return g.x
    def at(side, y, d): return (rx(y) + side * d, y)              # d metres from the middle of the road; side -1 = west
    def lot(side, y0, y1, d0, d1, col=ASF):
        ys = [y0 + (y1 - y0) * k / 4 for k in range(5)]
        PAVED.append((Polygon([at(side, y, d0) for y in ys] + [at(side, y, d1) for y in ys[::-1]]), col))
    def new(name, poly):
        h = G.Hus(name); h.foot = poly; h.parts = [poly]; h.clear = poly.buffer(.3); h.pois = []; h.nopave = True; H.append(h); return h
    def osm(*ids): return unary_union([Polygon([geo.xy(q) for q in els[i]['geometry']]).buffer(.4) for i in ids])      # outlines the generic town must leave out
    def omrids(name, i, e, wall, rows=(), sp=3.0, w=1.4, nx=2, top=FELT, cap=None, frame=WHITE, fs=None, poly=None):
        """walls round the real outline, with rows of windows and a flat roof; fs(face) may dress a wall itself"""
        poly = poly or Polygon([geo.xy(q) for q in els[i]['geometry']]).buffer(0)
        poly = shapely.geometry.polygon.orient(poly.simplify(.6)); h = new(name, poly); h.walls = []
        cs = list(poly.exterior.coords)
        for a, b in zip(cs, cs[1:]):
            if math.dist(a, b) < .3: continue
            f = h.face(a, b); h.walls.append(f); f.rect(0, f.L, 0, e, wall)
            if cap: f.box(-.05, f.L + .05, e - .35, e + .15, cap, .08, -.1)
            if fs: fs(f)
            if rows and f.L > 2.6:
                n = max(1, round((f.L - .6) / sp))
                for k in range(n):
                    x = (k + .5) * f.L / n
                    for z0, z1 in rows: f.window(x, z0, z1, min(w, f.L / n - .4), nx, 1 if z1 - z0 < 1 else 2, frame, .07)
        for t in shapely.constrained_delaunay_triangles(poly).geoms:
            q = list((t if t.exterior.is_ccw else shapely.reverse(t)).exterior.coords)[:3]; h.quad([(*p[:2], e - .05) for p in q + q[-1:]], top, True)
        return h
    def street(h, minl=4.0):
        """the longest wall that looks towards the road"""
        def score(f):
            m = f.p(f.L / 2, 0, 0)[:2]; q = L.interpolate(L.project(Point(m))); d = (q.x - m[0], q.y - m[1]); l = math.hypot(*d) or 1
            return f.L * max(0, (f.n[0] * d[0] + f.n[1] * d[1]) / l) if f.L >= minl else -1
        return max(h.walls, key=score)
    def two(h, a, b):                                                    # both faces of a free-standing board
        return h.face(a, b), h.face(b, a)
    def pylon(h, p, width, z, col, texts, t=(1, 0), z0=0.):
        """sign on the forecourt that faces along the road; texts = (z, height, text, colour)"""
        a, b = (p[0] - t[0] * width / 2, p[1] - t[1] * width / 2), (p[0] + t[0] * width / 2, p[1] + t[1] * width / 2)
        for fc in two(h, a, b):
            fc.box(0, width, z0, z, col, .09, 0)
            for tz, th, txt, c in texts: fc.label(width / 2, tz, width * .92, th, .11, txt, c, '')
    def flag(h, p, col, txt='', c='#ffffff'):
        kasse(h, p, .09, .09, 0, 8.0, W)
        for fc in two(h, p, (p[0] + 1.1, p[1])):
            fc.rect(.05, 1.1, 5.6, 7.9, col, .01)
            if txt: fc.label(.58, 6.9, 1.0, .42, .03, txt, c, '')
    def canopy(h, side, y0, y1, d0, d1, fascia, stripe, txt, c='#ffffff', z=4.5):
        R = [at(side, y0, d0), at(side, y1, d0), at(side, y1, d1), at(side, y0, d1)]
        if Polygon(R).exterior.is_ccw is False: R = R[::-1]
        h.lid(R, z + .85, (.55, .55, .55), True); h.lid(R[::-1], z, (.62, .62, .60))
        for i in range(4):
            fc = h.face(R[i], R[(i + 1) % 4]); fc.rect(0, fc.L, z, z + .85, fascia, .02); fc.rect(0, fc.L, z + .6, z + .85, stripe, .04)
            if txt: fc.label(fc.L / 2, z + .35, min(3.2, fc.L - 1), .5, .06, txt, c, '')
        for y in (y0 + (y1 - y0) * .25, y0 + (y1 - y0) * .75):
            for d in (d0 + (d1 - d0) * .3, d0 + (d1 - d0) * .72):
                p = at(side, y, d); kasse(h, p, .32, .32, 0, z, GREY); kasse(h, (p[0], p[1] + 1.2), .55, .55, 0, 1.55, stripe); h.parts = h.parts + [Point(p).buffer(.3)]
    def vehicle(h, p, along, col, ln=4.9, wd=2.0, hh=2.1):              # a parked van; along = unit vector towards its nose
        n = (-along[1], along[0])
        def box(u0, u1, v, z0, z1, c):
            h.block([(p[0] + along[0] * u + n[0] * s, p[1] + along[1] * u + n[1] * s) for u, s in ((u0, -v), (u1, -v), (u1, v), (u0, v))], z0, z1, c, c)
        box(-ln / 2, ln * .22, wd / 2, .45, hh, col); box(ln * .22, ln / 2, wd / 2, .45, hh * .62, col); box(ln * .22, ln * .34, wd / 2 - .05, hh * .62, hh * .92, (.05, .07, .09))
        for u in (-ln * .3, ln * .32):
            box(u - .36, u + .36, wd / 2 + .05, 0, .66, BLACK)
        h.parts = h.parts + [LineString([(p[0] - along[0] * ln / 2, p[1] - along[1] * ln / 2), (p[0] + along[0] * ln / 2, p[1] + along[1] * ln / 2)]).buffer(wd / 2)]
    def iron(h, side, y0, y1, d, gates=()):                             # black iron fence between white posts
        y = y0
        while y < y1 - 1.5:
            a, b = at(side, y, d), at(side, min(y1, y + 2.6), d)
            if not any(g0 < y + 1.3 < g1 for g0, g1 in gates):
                G.railing(h, a, b, 0, 1.05, (.04, .04, .045), .2); h.parts = h.parts + [LineString([a, b]).buffer(.07)]
            kasse(h, a, .26, .26, 0, 1.35, W); kasse(h, a, .34, .34, 1.35, 1.47, W); y += 2.6

    # ============================================================ west side (odd numbers), from the south
    def garage(h, f, w):
        f.rect(w * .2, w * .8, 0, 2.3, W, .03); f.box(-.05, w + .05, h.e - .1, h.e + .1, DGREY, .1, 0)
    hus('Gaabensevej 93, garage', 615807667, W, FELT, cut=(0, .34), D=7, e=2.9, r=.2, hip=(1, 1), chim=(), extra=garage)
    hus('Gaabensevej 93', 615807667, W, BT, cut=(.34, 1.0), D=10, e=3.1, r=2.6, hip=(.7, .7), g=(.2, .52, .84), ww=1.2, doors=(.68,), chim=(.3,))
    def nr95(h, f, w):
        G.railing(h, f.p(w * .42, 0, .5)[:2], f.p(w * .92, 0, .5)[:2], 2.95, 1.0, W, .18); f.box(w * .4, w * .94, 2.8, 2.96, W, .55, 0)
    hus('Gaabensevej 95', 615808159, YEL, RT, axis='t', D=10, e=4.4, r=3.2, g=(.26, .72), u=(.3, .7), ww=1.3, chim=(), extra=nr95)
    hus('Gaabensevej 97', 615807478, RED, RT, D=8, e=2.8, r=2.6, g=(.3, .72), chim=(), extra=lambda h, f, w: (bush(h, w * .3, 1.8, 1.0), bush(h, w * .65, 2.2, .8)))
    def nr99(h, f, w):
        SW = (.62, .60, .55); x0, x1 = w * .48, w * .97; m = (x0 + x1) / 2
        gable(h, x0, x1, 3.0, RED, W, .9, [(m, h.e - .9, h.e + .55, 1.6, 3, 2)], roof=RT)
        for s in (-1, 1):                                                # the curved shoulders of the gable
            f.poly([(m + s * (x1 - x0) / 2 + .42 * math.cos(math.pi * k / 7), h.e + .9 + .5 * math.sin(math.pi * k / 7)) for k in range(8)], W, .24)
        f.poly([(m + .34 * math.cos(math.tau * k / 14), h.e + 2.25 + .34 * math.sin(math.tau * k / 14)) for k in range(14)], W, .12)
        f.poly([(m + .2 * math.cos(math.tau * k / 14), h.e + 2.25 + .2 * math.sin(math.tau * k / 14)) for k in range(14)], GLASS, .14)
        dorm(h, w * .25, 1.9, W, RT, WHITE, 3, .4, 1.3, True)
    hus('Gaabensevej 99', 615805080, RED, RT, D=10, e=4.3, r=3.6, g=(.14, .36, .72), ww=1.15, base=.8, hood=(.66, .64, .58), band=(3.35, (.62, .6, .55)), chim=(.3,), hedge_='i', extra=nr99)
    hus('Gaabensevej 101', 615804924, RED, BT, D=10, e=3.6, r=3.8, g=(.2, .45, .78), ww=1.05, base=.7, sky=(.3, .65), chim=(.5,), extra=lambda h, f, w: bush(h, w * .3, 2.0, 1.0))
    def nr103(h, f, w):
        f.rect(w * .2, w * .8, 0, 2.35, W, .03)
        for z in (.55, 1.1, 1.65): f.rect(w * .2, w * .8, z, z + .04, (.5, .5, .5), .045)
    hus('Gaabensevej 103, garage', 615805902, W, FELT, D=7, e=3.0, r=.2, hip=(1, 1), chim=(), extra=nr103)
    def nr105(h, f, w):
        x0, x1 = w * .5, w * .98; m = (x0 + x1) / 2
        gable(h, x0, x1, 3.0, W, WHITE, 1.3, [(m - .7, h.e - .2, h.e + 1.2, 1.0, 2, 2), (m + .7, h.e - .2, h.e + 1.2, 1.0, 2, 2)], roof=RT)
        top = h.e + 1.3 + 3.0; f.box(m - .05, m + .05, top - .1, top + 1.0, WHITE, .26, .16); f.box(x0 + .3, x1 - .3, h.e + 1.35, h.e + 1.45, WHITE, .12, 0)
        for s in (-1, 1): f.poly([(m + s * .5, top - .9), (m, top - .2), (m, top - .4)] if s < 0 else [(m, top - .4), (m + s * .5, top - .9), (m, top - .2)], WHITE, .2)
        bay(h, m, 2.6, 3.0, W, RT)
    hus('Gaabensevej 105', 615805596, W, RT, D=10, e=4.4, r=3.4, hip=(.6, .6), g=(.14, .32), u=(.16, .36), ww=1.0, base=.5, chim=(.2,), extra=nr105)
    def nr107(h, f, w):
        f.rect(0, w, 0, .75, (.55, .55, .53), .035); win(f, [w * .34, w * .66], 1.6, .18, .62, 3, 1, WHITE, None)
        f.box(w * .84, w * .98, 2.55, 2.68, RT, .9, 0)
    hus('Gaabensevej 107-109', 615807877, ORED, RT, D=9, e=3.6, r=3.8, hip=(.35, .35), g=(.34, .66), ww=1.9, doors=(.09, .9), base=.7, dorms=((.3, 2.3, W, RT, WHITE, 4, .2, 1.45), (.7, 2.3, W, RT, WHITE, 4, .2, 1.45)), chim=(.5,), extra=nr107)
    fx = new('Gaabensevej 103-109, hegn', LineString([at(-1, 1262, 10.5), at(-1, 1304, 10.5)]).buffer(.05)); fx.parts = []; iron(fx, -1, 1262, 1304, 10.5, ((1269, 1275),))
    # ---- 113-115: yellow brick block of flats, three floors, dark roof
    def block113(h, f, w):
        for x in (.07, .2, .33, .46, .6, .74, .9):
            for z0 in (3.55, 6.3): win(f, [x * w], 1.3 if x != .6 else 1.0, z0, z0 + 1.45, 2, 1, (.22, .07, .05))
        for x in (.07, .2, .33, .46, .74, .9): win(f, [x * w], 1.3, .95, 2.4, 2, 1, (.22, .07, .05)); win(f, [x * w], .9, .15, .55, 2, 1, WHITE, None)
        door(h, w * .6, .15, (.22, .06, .05), 1.2)
        for gs in (h.F[1], h.F[3]):
            for z0 in (.95, 3.55, 6.3): win(gs, [gs.L * .3, gs.L * .7], 1.1, z0, z0 + 1.4, 2, 1, (.22, .07, .05))
    hus('Gaabensevej 113-115', 615805988, B(.55, .40, .12), BT, D=10, e=8.3, r=2.4, hip=(.6, .6), chim=(), extra=block113)
    # ---- no. 117: Nymetal A/S, red brick offices with blue lettering, the works behind
    CAP = (.05, .05, .055); NBL = '#1f3f7a'
    front_y = (1363.5, 1379.0)
    q = Polygon([at(-1, front_y[0], 13), at(-1, front_y[1], 13), at(-1, front_y[1], 46), at(-1, front_y[0], 46)])
    ny = omrids('Nymetal A/S', 0, 7.0, RED, ((1.15, 2.65), (4.2, 5.7)), 2.35, 1.5, 2, cap=CAP, poly=q)
    f = street(ny); f.label(f.L * .42, 3.45, 6.4, .7, .1, 'NYMETAL A/S', NBL, ''); f.rect(f.L * .1, f.L * .1 + .75, 3.1, 3.85, WHITE, .06); f.label(f.L * .1 + .37, 3.47, .6, .4, .08, 'NM', '#b8101f', '')
    ny.pois = [('Nymetal A/S', 'service', 'office', f.p(f.L * .5, 0, .5)[:2])]
    ny.clear = unary_union([ny.clear, Polygon([geo.xy(q) for q in els[615807976]['geometry']]).buffer(.4)])      # the whole works is replaced, also the middle
    omrids('Nymetal, hallen', 0, 6.2, ORED, ((1.3, 2.7), (3.9, 5.3)), 3.0, 2.4, 3, cap=CAP, poly=Polygon([at(-1, 1403, 20), at(-1, 1437, 20), at(-1, 1437, 50), at(-1, 1403, 50)]))
    br = omrids('Nymetal, gangbro', 0, 6.0, DGREY, poly=Polygon([at(-1, 1379, 34), at(-1, 1403, 34), at(-1, 1403, 38), at(-1, 1379, 38)]))
    br.clear = unary_union([br.clear, osm(615804096)])
    for fc in br.walls:
        if fc.L > 10:
            fc.rect(0, fc.L, 0, 3.4, (.05, .05, .055), .03); fc.rect(.3, fc.L - .3, 3.9, 5.3, GLASS, .05)
    kasse(br, at(-1, 1395, 44), 6, 6, 0, 13.5, (.36, .07, .055))
    for y in (1390, 1397, 1412, 1421, 1430): br.trees = getattr(br, 'trees', []) + [(*at(-1, y, 13), .8)]
    lot(-1, 1380, 1401, 7, 34)
    # ---- REMA 1000: the gable in dark boards to the street, red tiles, a porch on columns, the car park in front
    BRD = (.085, .045, .03)
    h = villa('REMA 1000, Gaabensevej', 229927103, D=44, wall=RED, roof=RT, axis='t', hip=(0, 0), e=3.7, r=5.2, ov=.7); h.nopave = True; f = h.F[0]; w = f.L
    f.poly([(0, 3.5), (w, 3.5), (w / 2, 8.9)], BRD, .12)
    for k in range(1, int(w / .6)):
        x = k * .6; zt = 3.5 + 5.4 * (1 - abs(x - w / 2) / (w / 2))
        if zt > 3.8: f.rect(x, x + .04, 3.55, zt - .15, (.04, .022, .015), .135)
    f.box(-.3, w + .3, 3.2, 3.55, BRD, 1.6, 0)
    for k in range(6): p = f.p(.3 + k * (w - .6) / 5, 0, 1.45)[:2]; kasse(h, p, .28, .28, 0, 3.2, W)
    f.label(w / 2, 5.0, 7.6, 1.1, .16, 'REMA 1000', '#f2f2f0', '#14367a')
    f.rect(w * .5, w * .93, .1, 2.8, GLASS, .05)
    for k in range(6): x = w * .5 + k * w * .43 / 5; f.rect(x - .04, x + .04, .1, 2.8, W, .07)
    win(f, [w * .12, w * .3], 1.6, 1.0, 2.5, 2, 1)
    h.pois = [('REMA 1000', 'butik', 'supermarket', f.p(w * .7, 0, 1.0)[:2])]
    lot(-1, 1455, 1516, 7.5, 24.5)
    pylon(h, at(-1, 1497, 10), 1.5, 6.6, (.02, .05, .2), ((5.9, .7, 'REMA', '#ffffff'), (5.0, .7, '1000', '#ffffff'), (3.8, .4, '7-21', '#ffffff')), z0=2.8); kasse(h, at(-1, 1497, 10), .25, .25, 0, 2.8, GREY)
    G.huse.CLAIMED.add(('REMA 1000 Nykøbing Falster, Møllebakken', -57, 1482))
    # ---- no. 123: red house with its gable to the road, and the white building with flags
    def nr123(h, f, w): bush(h, w * .2, 3.0, .7)
    hus('Gaabensevej 123', 615807745, ORED, RT, axis='s', hip=(.3, .3), D=11, e=3.4, r=3.8, g=(.2, .45, .75), u=(), dorms=((.3, 1.5, W, RT), (.7, 1.5, W, RT)), chim=(.5,), extra=nr123, hedge_='h')
    # ---- no. 127: the car wash, and F24 lavpris with its canopy and price sign
    wash = omrids('F24 bilvask', 615806650, 4.6, W, cap=(.02, .10, .07)); f = street(wash)
    for x in (.27, .73):
        f.rect(f.L * x - 1.6, f.L * x + 1.6, 0, 3.2, (.55, .57, .58), .03)
        for k in range(1, 6): f.rect(f.L * x - 1.6, f.L * x + 1.6, k * .52, k * .52 + .04, (.40, .42, .44), .045)
    f.label(f.L * .5, 3.9, 3.0, .55, .14, 'Bilvask', '#ffffff', '#0d3b2a')
    GRN, LIM = (.012, .045, .04), (.20, .55, .06)
    f24 = new('F24', Polygon([at(-1, 1574, 12), at(-1, 1590, 12), at(-1, 1590, 22), at(-1, 1574, 22)]).buffer(-4)); f24.parts = []; f24.clear = osm(615807342)
    canopy(f24, -1, 1575, 1590, 13, 23, GRN, LIM, 'F24 lavpris')
    pylon(f24, at(-1, 1570.5, 9), 2.2, 7.4, GRN, ((6.7, 1.0, 'F24', '#ffffff'), (5.8, .55, 'lavpris', '#8ee04a'), (4.6, .5, '95  13,69', '#ffffff'), (3.8, .5, 'Diesel  13,09', '#ffffff'), (2.8, .5, 'Bilvask', '#ffffff')))
    for y in (1546, 1551): flag(f24, at(-1, y, 8.5), GRN, 'F24', '#8ee04a')
    f24.pois = [('F24', 'service', 'fuel', at(-1, 1582, 12))]
    lot(-1, 1557, 1592, 7, 28, (120, 108, 96))
    # ---- 137-147: three semi-detached cottages in yellow-grey brick
    def yard(h, f, w): bush(h, w * .15, 1.2, .35); bush(h, w * .85, 1.6, .4)
    hus('Gaabensevej 137-139', 615804822, B(.47, .38, .22), BT, D=9, e=3.0, r=3.8, g=(.14, .34, .84), doors=(.52, .66), dorms=((.68, 1.9, W, BT, WHITE, 3),), chim=(), extra=yard)
    hus('Gaabensevej 141-143', 615805016, B(.45, .36, .22), RT, D=9, e=2.9, r=3.8, g=(.12, .3, .7, .88), ww=1.0, doors=(.43, .57), sky=(.32, .52, .74), chim=(.2,), extra=yard)
    def nr145(h, f, w):
        f.rect(w * .5, w, 0, 2.9, (.09, .11, .14), .02); win(f, [w * .62, w * .84], 1.1, .95, 2.3)
    hus('Gaabensevej 145-147', 615806011, (.55, .55, .52), BT, D=9, e=2.9, r=3.5, g=(.12, .32), doors=(.43,), sky=(.55, .76), chim=(), extra=nr145, hedge_='h', gap=(.3, .7))
    # ---- Meny: set back behind its car park
    meny = omrids('MENY', 615806273, 4.2, RED, ((.8, 2.6),), 4.6, 2.6, 3, cap=(.06, .06, .065))
    f = street(meny, 9.0); m = f.L / 2
    f.poly([(m - 5.5, 4.2), (m + 5.5, 4.2), (m, 7.0)], (.07, .075, .09), .1)
    f.rect(m - 3.0, m + 3.0, .1, 2.9, GLASS, .1)
    for k in range(5): f.rect(m - 3.0 + k * 1.5 - .04, m - 3.0 + k * 1.5 + .04, .1, 2.9, W, .12)
    f.label(m, 5.0, 4.6, 1.1, .16, 'MENY', '#ffffff', '#b8101f')
    meny.pois = [('MENY', 'butik', 'supermarket', f.p(m, 0, 1.0)[:2])]
    lot(-1, 1650, 1700, 7.5, 40); lot(-1, 1622, 1650, 40.5, 41.5)
    pylon(meny, at(-1, 1668, 9), 1.9, 5.2, (.55, .55, .56), ((4.6, .8, 'MENY', '#b8101f'), (3.4, .6, '7 : 20', '#202020'), (2.6, .28, 'ÅBEN ALLE DAGE', '#202020')), z0=0)
    # ---- XL-BYG
    XLW = (.055, .065, .07)
    xl = omrids('XL-BYG', 615805533, 5.4, XLW, ((.45, 2.7),), 3.4, 2.7, 3, cap=(.02, .025, .028), frame=(.30, .31, .32)); f = street(xl, 6.0)
    for fc in xl.walls:
        if fc.L > 6:
            for k in range(int(fc.L / 3.2)): x = (k + .5) * fc.L / int(fc.L / 3.2); fc.rect(x - 1.2, x + 1.2, 3.6, 4.6, GLASS, .04)
    f.rect(f.L * .3, f.L * .7, .1, 2.9, GLASS, .06); f.label(f.L * .5, 4.3, 5.0, 1.1, .14, 'XL-BYG', '#f4c300', '#111416')
    xl.pois = [('XL-BYG', 'butik', 'doityourself', f.p(f.L * .5, 0, 1.0)[:2])]
    lot(-1, 1890, 1975, 8, 30)
    for y in (1905, 1925, 1958): flag(xl, at(-1, y, 10), (.03, .033, .036), 'XL', '#f4c300')

    # ============================================================ east side (even numbers), from the south
    def semi(name, i, roof, cut=None, wall=None, **kw):
        kw.setdefault('dorms', ((.3, 1.7, W, roof, WHITE, 2, .2, 1.4), (.7, 1.7, W, roof, WHITE, 2, .2, 1.4)) if not cut else ((.5, 1.7, W, roof, WHITE, 2, .2, 1.4),))
        kw.setdefault('g', (.15, .34, .66, .85) if not cut else (.3, .7)); kw.setdefault('doors', (.5,) if not cut else ())
        return hus(name, i, wall or RED, roof, cut=cut, D=9, e=3.5, r=3.9, hip=(.35, .35) if not cut else (0, 0), ww=1.05, base=.7, chim=(.5,), hedge_='i' if int(i) % 2 else 'h', gap=(.4, .6), **kw)
    gavl('Gaabensevej 74', 615805099, RED, RT, e=4.8, r=3.6, lower=(.28, .72), upper=(.3, .7), base=.6, verge=WHITE)
    semi('Gaabensevej 76-78', 615807485, RT)
    semi('Gaabensevej 80-82', 615805382, RT)
    semi('Gaabensevej 84', 615808543, BT, cut=(0, .5)); semi('Gaabensevej 86', 615808543, RT, cut=(.5, 1.0))
    semi('Gaabensevej 88-90', 615806968, RT)
    semi('Gaabensevej 92-94', 615805164, RT)
    semi('Gaabensevej 96-98', 615804342, BT)
    def nr100(h, f, w): gable(h, w * .08, w * .58, 3.0, RED, WHITE, .8, [(w * .33, h.e - .7, h.e + .7, 1.3, 2, 2)]); bush(h, w * .8, 1.8, .7)
    hus('Gaabensevej 100', 615807996, RED, RT, D=9, e=4.0, r=3.4, g=(.2, .45, .78), base=.6, doors=(.92,), chim=(.7,), extra=nr100, hedge_='w')
    def nr102(h, f, w):
        gable(h, w * .04, w * .44, 2.6, RED, None, .5, [(w * .24, h.e - .7, h.e + .6, 1.0, 2, 2)]); gable(h, w * .56, w * .96, 2.6, RED, None, .5, [(w * .76, h.e - .7, h.e + .6, 1.0, 2, 2)])
    hus('Gaabensevej 102', 615807251, RED, RT, D=9, e=3.8, r=3.0, g=(.2, .76), doors=(.5,), base=.6, chim=(), extra=nr102)
    def nr104(h, f, w):
        G.railing(h, f.p(w * .5, 0, .7)[:2], f.p(w * .95, 0, .7)[:2], 3.0, 1.0, DGREY, .18); f.box(w * .48, w * .97, 2.85, 3.0, W, .75, 0)
    hus('Gaabensevej 104', 615804575, B(.50, .34, .13), RT, D=10, e=5.4, r=3.2, hip=(.6, .6), g=(.22, .55), u=(.22, .55, .8), ww=1.1, base=.9, doors=(.82,), chim=(.3,), extra=nr104, hedge_='h', gap=(.7, 1))
    # ---- no. 106: F.B. auto-service
    BLU = (.02, .09, .30)
    fb = omrids('F.B. auto-service', 615806003, 4.3, W, cap=BLU); f = street(fb)
    for x in (.25, .7): f.rect(f.L * x - 1.3, f.L * x + 1.3, 0, 3.0, (.30, .36, .45), .03); f.window(f.L * x, 1.2, 2.6, 2.3, 4, 2, W, .06, .045)
    f.label(f.L * .5, 3.75, 5.0, .55, .14, 'F.B. auto-service', '#ffffff', '#1b3f8c')
    canopy(fb, 1, 1415, 1428, 9.5, 16, BLU, (.03, .12, .36), 'F.B. auto-service', z=3.9)
    fb.pois = [('F.B. auto-service', 'service', 'car_repair', at(1, 1421, 9))]
    lot(1, 1401, 1433, 7.5, 17, (96, 94, 92))
    # ---- no. 108-110: Ingo
    OR, RD = (.85, .13, .01), (.62, .03, .02)
    ig = new('Ingo, Gaabensevej 108', Polygon([at(1, 1473, 18), at(1, 1480, 18), at(1, 1480, 26), at(1, 1473, 26)]).buffer(-3)); ig.parts = []; ig.clear = osm(615804140)
    canopy(ig, 1, 1470, 1483, 14, 30, OR, RD, 'ingo')
    pylon(ig, at(1, 1468, 9.5), 1.3, 6.0, OR, ((5.4, .6, 'ingo', '#ffffff'), (4.2, .4, 'Benzin 95', '#ffffff'), (3.4, .4, 'Diesel', '#ffffff')))
    for y in (1456, 1461, 1466): flag(ig, at(1, y, 8.6), OR, 'ingo')
    ig.pois = [('Ingo', 'service', 'fuel', at(1, 1476, 11))]
    lot(1, 1454, 1495, 7.5, 40)
    # ---- no. 112: Circle K, canopy by the road and the shop behind
    CKR = (.55, .02, .02)
    ck = omrids('Circle K', 599735038, 3.8, (.20, .20, .21), ((.5, 2.7),), 3.4, 2.4, 3, cap=CKR); f = street(ck); ck.clear = unary_union([ck.clear, osm(615803990)])
    f.label(f.L * .5, 3.45, 3.6, .5, .12, 'CIRCLE K', '#ffffff', '#b8101f')
    canopy(ck, 1, 1528, 1543, 10, 27, W, CKR, 'CIRCLE K', '#b8101f')
    pylon(ck, at(1, 1551, 10), 4.2, 3.0, CKR, ((2.1, .7, 'VASK BILEN HER', '#ffffff'),), z0=.5)
    ck.pois = [('Circle K', 'service', 'fuel', at(1, 1535, 9))]
    lot(1, 1520, 1556, 7.5, 48)
    # ---- no. 114: Go2 Fitness in a grey steel hall
    ST = (.36, .38, .40)
    def ribs(fc):
        for k in range(1, int(fc.L / .7)): fc.rect(k * .7, k * .7 + .04, 0, 4.2, (.28, .30, .32), .015)
    go = omrids('Go2 Fitness', 615807681, 4.2, ST, fs=ribs, cap=W, top=(.16, .17, .18))
    f = street(go); f.window(f.L * .22, 1.4, 2.9, 2.2, 3, 1, W, .08, .06); f.label(f.L * .66, 2.9, 3.6, 1.0, .1, 'Go2', '#f26a1b', ''); f.label(f.L * .66, 2.0, 3.8, .55, .1, 'FITNESS', '#202226', '')
    go.pois = [('Go2 Fitness', 'service', 'sports', f.p(f.L * .5, 0, 1.0)[:2])]
    lot(1, 1558, 1571, 7.5, 34); lot(1, 1584, 1613, 8.5, 20)
    # ---- no. 116: three-storey block in yellow brick with a flat roof
    b116 = omrids('Gaabensevej 116', 615805278, 8.2, B(.52, .38, .15), ((.3, .95), (2.3, 3.7), (5.3, 6.7)), 3.1, 1.6, 3, cap=(.55, .55, .53))
    for k, y in enumerate((1622, 1627, 1632)): flag(b116, at(1, y, 8.3), W)
    # ---- the Renault dealer: long glass showrooms, the new and used cars in front
    FR = (.035, .04, .045)
    def glasswall(fc):
        if fc.L < 3: return
        fc.rect(.15, fc.L - .15, .35, 3.7, GLASS, .03)
        for k in range(int(fc.L / 1.6) + 1): x = min(fc.L - .2, .15 + k * 1.6); fc.rect(x, x + .07, .35, 3.7, FR, .05)
        fc.rect(0, fc.L, 2.5, 2.57, FR, .045)
    rn = omrids('Renault', 615807474, 4.7, (.09, .10, .11), fs=glasswall, cap=(.05, .055, .06))
    f = street(rn, 10.0); f.label(f.L * .5, 4.15, 7.0, .55, .12, 'Den nye Renault forhandler i Nykøbing', '#e8e8e4', '')
    rn.pois = [('Renault', 'butik', 'car', f.p(f.L * .5, 0, 1.0)[:2])]
    omrids('Renault, hallen', 615805805, 5.4, (.11, .12, .13), fs=glasswall, cap=(.05, .055, .06))
    pylon(rn, at(1, 1706, 9), 1.6, 6.4, (.72, .72, .70), ((5.5, .9, '◆', '#c99700'), (4.4, .45, 'RENAULT', '#202020'), (3.6, .4, 'DACIA', '#202020')))
    for y in (1692, 1695.5, 1699): flag(rn, at(1, y, 8.6), (.22, .2, .24), 'R')
    lot(1, 1680, 1795, 7.5, 16); lot(1, 1680, 1712, 16, 32)
    for y, c in ((1718, (.75, .45, .02)), (1724, W), (1760, (.04, .3, .08)), (1784, W)): vehicle(rn, at(1, y, 10.5), (-1, 0), c, 4.2, 1.8, 1.5)
    # ---- the dealer in tractors and vans north of Renault
    tr = omrids('Maskinhandel, Gaabensevej', 615807045, 5.0, (.20, .26, .20), cap=(.05, .06, .05)); f = street(tr)
    for x in (.3, .7): f.rect(f.L * x - 1.7, f.L * x + 1.7, 0, 3.6, (.55, .57, .58), .03)
    for y in (1797, 1801, 1805, 1809): vehicle(tr, at(1, y, 11.5), (-1, 0), W)
    for y in (1816, 1822, 1829, 1836):                                   # green tractors
        p = at(1, y, 12); vehicle(tr, p, (-1, 0), (.06, .36, .03), 3.6, 1.7, 1.7); kasse(tr, (p[0] + .7, p[1]), 1.3, 1.3, 1.7, 2.9, (.05, .07, .09)); kasse(tr, (p[0] + .7, p[1]), 1.5, 1.5, 2.9, 3.02, (.06, .36, .03))
        for s in (-1.05, 1.05): kasse(tr, (p[0] + .9, p[1] + s), 1.5, .45, 0, 1.5, BLACK)
    lot(1, 1795, 1843, 7.5, 26, (112, 108, 102))
    of = omrids('Gaabensevej, kontorhus nord for Maskinhandlen', 615805719, 7.0, (.38, .39, .40), ((1.2, 2.6), (4.2, 5.6)), 2.6, 2.1, 3, cap=(.10, .11, .12), frame=(.08, .09, .1))
    f = of.walls and min(of.walls, key=lambda f: f.p(f.L / 2, 0, 0)[1] + (0 if f.L > 8 else 999)); f.rect(0, f.L, 0, 7.0, B(.50, .36, .14), .12)
    lot(1, 1848, 1912, 8, 28)
    for y in (1866, 1869): flag(of, at(1, y, 10), W)
