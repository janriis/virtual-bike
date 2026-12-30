# Kraghave Gaabensevej, house by house, from the XL-BYG end (nos. 1-2) north to Gammel Kirstineberg (nos. 93-116).
# Street View by Google, September and October 2025, used only as reference. North of the last houses the road runs between fields and young trees.
# Each house takes its footprint from OpenStreetMap (front along the street, depth of the outline).
# Guessed: all backs and yards, heights (by eye), sides that cannot be seen, plants, houses hidden behind hedges and trees,
# and which outline a house seen between two panoramas belongs to.
import json, math, os, random
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import linemerge, unary_union
import geo

WAYS = (34942618, 465431042, 465431038)

# id: (number, wall, roof, type, eave height, roof rise, options)
# type: l = long side to the road, g = gable to the road, h = half-hipped, f = flat
# options: g / u = windows on the ground / first floor, d = dormers, sky = skylights, hedge h/H/w/s, front = gable on the front,
#          timber = half-timbering (colour), mans = tiled upper floor, up = colour of the upper floor, big = one wide window
H = {
 615806617: ('2A', 'WH', 'BT', 'g', 3.0, 3.6, dict(g=2, u=1)),
 615804512: ('4', 'RB', 'BT', 'h', 3.4, 4.0, dict(g=3, sky=2, hedge='h')),
 615804947: ('8', 'GW', 'RT', 'l', 2.9, 3.4, dict(g=1)),
 615807794: ('10', 'YB', 'CG', 'l', 2.9, 3.0, dict(g=2, sky=2)),
 615804656: ('14', 'RB', 'BT', 'l', 3.4, 4.0, dict(g=3, front=1)),
 615804950: ('16', 'WH', 'RT', 'l', 3.0, 3.8, dict(g=4, front=1, hedge='h')),
 615808032: ('1', 'WH', 'CG', 'l', 2.7, 2.8, dict(g=2, d=1, hedge='w')),
 615806511: ('3', 'RB', 'RT', 'h', 5.6, 3.6, dict(g=3, u=3, hedge='w')),
 615808215: ('5', 'YB', 'CG', 'l', 3.0, 3.8, dict(g=5, sky=2, hedge='h')),
 615804807: ('18', 'GW', 'RT', 'l', 3.0, 3.6, dict(g=3, front=1, hedge='h')),
 615804578: ('20', 'GW', 'RT', 'l', 3.0, 3.6, dict(g=3, shed=1, hedge='h')),
 615804272: ('22', 'WH', 'BT', 'l', 3.0, 3.6, dict(g=3, d=2, hedge='h')),
 615807466: ('24', 'RB', 'RT', 'g', 3.0, 4.0, dict(g=3, hedge='H')),
 615808588: ('7', 'WH', 'RT', 'l', 3.0, 3.6, dict(g=4, d=1)),
 615808446: ('9A', 'WH', 'BT', 'l', 3.0, 3.6, dict(g=3)),
 615805606: ('9B', 'RB', 'RT', 'g', 3.6, 3.4, dict(g=2)),
 615807425: ('11', 'WH', 'BT', 'l', 5.4, 2.8, dict(g=4, u=4, up='RB')),
 615807595: ('13', 'RB', 'RT', 'l', 3.2, 3.6, dict(g=2, big=1, d=1)),
 615806729: ('17', 'WH', 'CG', 'l', 2.6, 2.8, dict(g=3)),
 615808788: ('19', 'WH', 'BT', 'g', 3.2, 3.6, dict(g=2, u=2, hedge='h')),
 615804507: ('21', 'GW', 'BT', 'l', 3.0, 3.6, dict(g=3, d=1, hedge='h')),
 615807412: ('25', 'YP', 'RT', 'l', 2.7, 3.2, dict(g=4, hedge='h')),
 615806384: ('27', 'WH', 'CG', 'l', 3.0, 3.8, dict(g=4, sky=1, hedge='h')),
 615807569: ('29', 'GW', 'BT', 'l', 3.0, 3.4, dict(g=3)),
 615805502: ('31', 'RB', 'BT', 'l', 3.4, 3.8, dict(g=2, d=1)),
 615808665: ('33', 'OR', 'BT', 'l', 3.0, 3.6, dict(g=2, d=1)),
 615806409: ('35', 'WH', 'CG', 'l', 3.0, 3.6, dict(g=3, sky=2)),
 615804810: ('37', 'WH', 'BT', 'l', 5.0, 2.4, dict(g=4, u=4, mans=1)),
 615808497: ('26A', 'RB', 'RT', 'g', 3.0, 3.8, dict(g=2, hedge='h')),
 615806302: ('28', 'RB', 'SL', 'h', 5.4, 2.8, dict(g=4, u=4, d=2)),
 615806342: ('30', 'YP', 'RT', 'l', 3.0, 3.6, dict(g=3, sky=3, hedge='h')),
 615807886: ('32', 'GW', 'BT', 'l', 3.0, 3.4, dict(g=3, d=1, hedge='h')),
 615804337: ('40', 'WH', 'RT', 'l', 2.8, 3.4, dict(g=5, timber='dark', sky=1, hedge='h')),
 615807384: ('44', 'YP', 'RT', 'l', 2.7, 3.2, dict(g=4, sky=2)),
 615805366: ('46A', 'CR', 'RT', 'l', 2.9, 3.6, dict(g=3, sky=2, hedge='h')),
 615806334: ('48', 'WH', 'RT', 'l', 3.0, 3.6, dict(g=4)),
 615807022: ('50', 'RB', 'SL', 'f', 5.6, 0.3, dict(g=2, u=2)),
 615807228: ('50A', 'RB', 'RT', 'g', 2.9, 3.2, dict(g=2)),
 615806463: ('43', 'YB', 'BT', 'g', 3.0, 2.6, dict(g=2, hedge='s')),
 615806999: ('46B', 'WH', 'BT', 'g', 3.0, 3.6, dict(g=2, u=1)),
 615804180: ('45', 'WH', 'CG', 'l', 2.9, 3.6, dict(g=4)),
 615806286: ('52', 'WH', 'RT', 'l', 3.2, 4.0, dict(g=4, d=2)),
 615807588: ('54', 'GW', 'RT', 'l', 3.0, 3.8, dict(g=5)),
 615805677: ('47', 'WH', 'BT', 'l', 3.0, 3.8, dict(g=2, d=1, hedge='h')),
 615806943: ('49', 'WH', 'BT', 'l', 3.0, 3.6, dict(g=4, d=2, timber='black')),
 615804707: ('56', 'YP', 'RT', 'l', 2.6, 3.2, dict(g=6, hedge='h')),
 615807754: ('51', 'GY', 'BT', 'l', 3.6, 3.6, dict(g=3, u=1, front=1)),
 615806532: ('60A', 'CR', 'BT', 'l', 3.4, 3.8, dict(g=4, front=1)),
 615806828: ('53', 'WH', 'RT', 'g', 3.4, 3.8, dict(g=2, u=2, hedge='w')),
 615806900: ('62A', 'CR', 'BT', 'l', 3.4, 3.8, dict(g=4, u=1, front=1, hedge='h')),
 615805745: ('57', 'CR', 'BT', 'g', 3.4, 4.0, dict(g=2, u=2)),
 615806813: ('64', 'WH', 'BT', 'l', 2.8, 3.4, dict(g=5, sky=3, hedge='h')),
 615806703: ('70B', 'GW', 'RT', 'g', 5.0, 3.0, dict(g=2, u=2)),
 615806017: ('59', 'WH', 'BT', 'l', 3.0, 3.6, dict(g=4, d=2)),
 615804492: ('61', 'YP', 'RT', 'h', 3.8, 4.2, dict(g=2, u=1, front=1)),
 615806911: ('63', 'WH', 'RT', 'l', 3.0, 3.6, dict(g=3, sky=2)),
 615807844: ('65', 'RB', 'RT', 'l', 3.0, 3.8, dict(g=3, sky=2)),
 615807069: ('72A', 'CR', 'RT', 'g', 5.0, 3.4, dict(g=2, u=2, hedge='H')),
 615808413: ('72B', 'CR', 'RT', 'l', 3.0, 3.4, dict(g=3, hedge='H')),
 615804848: ('67', 'RB', 'RT', 'l', 5.0, 2.8, dict(g=4, u=5, mans=1, hedge='s')),
 615808376: ('72C', 'WH', 'BT', 'l', 2.8, 3.6, dict(g=5, sky=2, hedge='H')),
 615808728: ('74', 'RB', 'BT', 'l', 2.9, 3.4, dict(g=3)),
 615806670: ('73', 'RB', 'RT', 'l', 3.4, 3.6, dict(g=3)),
 615806019: ('78', 'GY', 'RT', 'g', 3.2, 3.8, dict(g=1, u=1, hedge='H')),
 615804367: ('75', 'RB', 'RT', 'l', 3.0, 3.6, dict(g=3, hedge='s')),
 615808302: ('80', 'RB', 'RT', 'l', 3.0, 3.6, dict(g=3, hedge='H')),
 615806578: ('82', 'RB', 'BT', 'l', 3.4, 3.8, dict(g=3, d=1, hedge='h')),
 615806283: ('77', 'YP', 'BT', 'g', 2.6, 4.4, dict(g=2, u=1)),
 615808195: ('79A', 'RB', 'RT', 'l', 2.9, 3.4, dict(g=3)),
 615804346: ('84', 'YB', 'RT', 'h', 3.2, 3.8, dict(g=3, d=1, hedge='h')),
 615806829: ('79B', 'TAR', 'TH', 'h', 2.2, 3.4, dict(g=4)),
 615804035: ('86', 'WH', 'RT', 'g', 3.4, 4.4, dict(g=2, u=2, hedge='h')),
 615807728: ('83', 'WH', 'BT', 'h', 2.6, 3.8, dict(g=4, u=2, timber='black')),
 615807566: ('90', 'WH', 'BT', 'l', 2.9, 3.4, dict(g=7, sky=1, hedge='s', fr='GREEN')),
 615807002: ('85', 'GW', 'BT', 'h', 2.8, 3.0, dict(g=6, doors=2, plain=1)),
 615804747: ('88A', 'WH', 'RT', 'l', 3.0, 3.8, dict(g=3, sky=1)),
 615804317: ('92', 'WH', 'RT', 'l', 3.0, 3.8, dict(g=7, d=2, front=1, timber='red', fr='GREEN')),
 615806529: ('94', 'WH', 'CG', 'l', 2.7, 3.2, dict(g=3, sky=1, hedge='w')),
 615807504: ('96', 'CR', 'CG', 'l', 2.9, 3.6, dict(g=5, sky=1, hedge='s')),
 615806442: ('89', 'WH', 'CG', 'l', 2.8, 3.0, dict(g=3)),
 615808187: ('98', 'YP', 'RT', 'g', 2.9, 4.8, dict(g=2, u=2, timber='black', hedge='H')),
 615807635: ('102', 'YB', 'RT', 'l', 3.0, 3.6, dict(g=3, sky=1, hedge='H')),
 615804824: ('104', 'WH', 'RT', 'h', 3.0, 3.6, dict(g=4, hedge='H')),
 615805761: ('106', 'WH', 'BT', 'l', 2.9, 3.0, dict(g=5)),
 615807807: ('108', 'GY', 'RT', 'l', 3.0, 3.6, dict(g=5, d=1)),
 250843749: ('93', 'WH', 'RT', 'h', 3.4, 4.2, dict(g=4)),
 250843544: ('95', 'WH', 'OLD', 'h', 3.2, 4.6, dict(g=9, sky=3, plain=1, plinth='BLACK', fr='BROWN')),
 250843543: ('95', 'WH', 'OLD', 'h', 3.2, 4.6, dict(g=8, sky=2, plain=1, plinth='BLACK', fr='BROWN')),
 250843545: ('95', 'WH', 'OLD', 'h', 3.2, 4.6, dict(g=7, plain=1, plinth='BLACK', fr='BROWN')),
 615808572: ('114', 'WH', 'RT', 'h', 2.9, 3.8, dict(g=2, hedge='H')),
}

def build(G):
    P, B, WHITE, DARK, BLACK, STONE, GLASS = G.P, G.B, G.WHITE, G.DARK, G.BLACK, G.STONE, G.GLASS
    here = os.path.dirname(os.path.abspath(__file__))
    els = {e['id']: e for e in json.load(open(os.path.join(here, 'by_osm.json')))['elements'] if e['type'] == 'way'}
    L = max((lambda m: getattr(m, 'geoms', [m]))(linemerge([LineString([geo.xy(q) for q in els[i]['geometry']]) for i in WAYS])), key=lambda g: g.length)
    W = (.74, .74, .71)
    WALL = dict(RB=B(.38, .13, .085), OR=B(.50, .22, .10), YB=B(.55, .40, .20), YP=(.70, .50, .17), WH=W, GW=(.52, .53, .53), GY=(.30, .31, .32), CR=(.72, .63, .42), TAR=(.022, .023, .027))
    ROOF = dict(RT=(.42, .12, .06), BT=(.045, .05, .062), CG=(.14, .14, .135), SL=(.08, .09, .11), TH=(.13, .115, .08), OLD=(.20, .075, .045))
    FR = dict(GREEN=(.03, .075, .05), BROWN=(.19, .11, .05))
    TIMBER = dict(black=(.02, .018, .016), dark=(.06, .03, .02), red=(.27, .035, .025))

    def frame(i):
        poly = Polygon([geo.xy(q) for q in els[i]['geometry']]).buffer(0)
        s0 = L.project(poly.centroid); p, q = L.interpolate(s0 - 6), L.interpolate(s0 + 6); l = math.dist((p.x, p.y), (q.x, q.y)); t = ((q.x - p.x) / l, (q.y - p.y) / l)
        o = L.interpolate(s0); n = (-t[1], t[0])
        if (poly.centroid.x - o.x) * n[0] + (poly.centroid.y - o.y) * n[1] < 0: n = (-n[0], -n[1])
        V = [((x - o.x) * t[0] + (y - o.y) * t[1], (x - o.x) * n[0] + (y - o.y) * n[1]) for x, y in poly.exterior.coords]
        v0 = min(v for u, v in V); near = [u for u, v in V if v < v0 + 4.5]; u0, u1 = min(near), max(near); D = max(v for u, v in V) - v0
        if u1 - u0 < 3.5: u0, u1 = min(u for u, v in V), max(u for u, v in V)
        a, b = ((o.x + t[0] * u + n[0] * v0, o.y + t[1] * u + n[1] * v0) for u in (u0, u1))
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); q = L.interpolate(L.project(Point(m))); d = (m[0] - q.x, m[1] - q.y)
        if (b[0] - a[0]) * -d[1] + (b[1] - a[1]) * d[0] > 0: a, b = b, a
        return poly, a, b, D

    def win(f, xs, w, z0, z1, nx, nz, fr):
        for x in xs: f.box(x - w / 2 - .07, x + w / 2 + .07, z0 - .12, z0, STONE, .09, 0); f.window(x, z0, z1, w, nx, nz, fr, .08)
    def door(f, x, c=WHITE):
        f.rect(x - .6, x + .6, .12, 2.37, WHITE, .09); f.rect(x - .5, x + .5, .12, 2.27, c, .105); f.rect(x - .25, x + .25, 1.3, 2.05, GLASS, .12)
    def timber(f, x0, x1, z0, z1, c, o=.035):
        n = max(2, round((x1 - x0) / 1.15)); u = (x1 - x0) / n
        for k in range(n + 1): f.rect(x0 + k * u - .06, x0 + k * u + .06, z0, z1, c, o)
        for z in (z0, (z0 + z1) / 2, z1 - .12): f.rect(x0, x1, z, z + .12, c, o + .002)
    def dorm(h, x, w, wall, top, fr):
        f = h.F[0]; t = .5; z0 = h.zr(t); z1 = z0 + 1.15; back = max(t + .6, min(h.inv(min(z1, h.e + h.r - .05)), h.F[1].L / 2))
        f.rect(x - w / 2, x + w / 2, z0, z1, wall, -t); f.window(x, z0 + .15, z1 - .12, w - .3, 2 if w < 2.5 else 5, 2, fr, .07, -t + .02)
        for s in (-w / 2, w / 2):
            q = [f.p(x + s, z0, -t), f.p(x + s, z1, -t), f.p(x + s, z1, -back), f.p(x + s, z1, -back)]; h.quad(q if s > 0 else q[::-1], wall[:3])
        f.box(x - w / 2 - .12, x + w / 2 + .12, z1, z1 + .14, top, -t + .18, -back)
    def gable(h, x0, x1, wall, roof, fr, tim=None):
        f = h.F[0]; e = h.e; m = (x0 + x1) / 2; z1 = e + .4; top = z1 + min(h.r - .5, (x1 - x0) * .55)
        f.rect(x0, x1, e, z1, wall, .06); f.poly([(x0, z1), (x1, z1), (m, top)], wall, .06)
        d = max(1.0, h.inv(min(top, e + h.r - .05)))
        for s, x in ((-1, x0), (1, x1)):
            q = [f.p(x + s * .2, z1 - .05, .22), f.p(m, top + .1, .22), f.p(m, top + .1, -d), f.p(x + s * .2, z1 - .05, -max(.3, h.inv(z1)))]
            h.slope(q if s < 0 else q[::-1], roof)
        if tim: timber(f, x0 + .25, x1 - .25, e - .1, z1 + .5, tim, .075)
        f.window(m, e - .15, min(top - .5, e + 1.15), min(1.5, (x1 - x0) * .5), 2, 2, fr, .08, .09)
    def skylights(h, xs):
        f = h.F[0]
        for x in xs:
            z0, z1 = h.zr(1.2) + .08, h.zr(2.1) + .08
            h.slope([f.p(x - .4, z0, -1.2), f.p(x + .4, z0, -1.2), f.p(x + .4, z1, -2.1), f.p(x - .4, z1, -2.1)], (.05, .07, .09))
    def front(h, kind):
        """hedge, white fence or field stones along the pavement, with a gap for the drive at one end"""
        f = h.F[0]; o = max(.8, min(7.0, L.distance(Point(f.p(f.L / 2, 0, 0)[:2])) - 6.3)); seed = int(abs(f.p(0, 0, 0)[1])) + 1
        x1 = f.L * .78 if kind != 'H' else f.L * .86
        a, b = f.p(0, 0, o)[:2], f.p(x1, 0, o)[:2]
        if kind in 'hH': G.haek(h, a, b, .8, 1.25 if kind == 'h' else 1.9, seed, (.05, .095, .028), 9)
        elif kind == 's': G.bar(h, a, b, .5, .42, (.33, .31, .28), (.42, .41, .38))
        else:
            g = h.face(a, b); n = max(1, round(g.L / .28))
            for k in range(n + 1): g.box(k * g.L / n - .04, k * g.L / n + .04, 0, .95, W, .03, -.03)
            g.box(0, g.L, .62, .72, W, .05, -.02); h.parts = h.parts + [LineString([a, b]).buffer(.08)]

    def house(i, num, wall, roof, kind, e, r, o):
        poly, a, b, dd = frame(i); D = max(4.5, min(dd, 11.0))
        wc, rc = WALL[wall], ROOF[roof]; fr = FR.get(o.get('fr'), WHITE)
        hip = (1, 1) if kind == 'f' else (.55, .55) if kind == 'h' else (0, 0)
        h = G.villa('Kraghave Gaabensevej ' + num, a, b, D, wall=wc, roof=rc, axis='t' if kind == 'g' else 's', hip=hip, e=e, r=r)
        h.clear = unary_union([h.foot, poly.buffer(.3)]); f = h.F[0]; w = f.L
        R = random.Random(i)
        f.rect(0, w, 0, .45, BLACK if o.get('plinth') else (.17, .17, .18), .03)
        if o.get('up'): f.rect(0, w, 2.75, e, WALL[o['up']], .02)
        if o.get('mans'): f.rect(0, w, 2.85, e, ROOF[roof], .03); f.box(-.05, w + .05, 2.8, 2.92, W, .1, 0)
        if o.get('timber'):
            tc = TIMBER[o['timber']]; timber(f, .06, w - .06, .45, e - .08, tc)
            for gs in (h.F[1], h.F[3]): timber(gs, .06, gs.L - .06, .45, e - .08, tc)
        n = max(1, min(o.get('g', 3), int(w / 1.35))); nd = o.get('doors', 1); slots = n + nd; u = w / slots
        ds = {int(slots * (k + 1) / (nd + 1)) for k in range(nd)}
        ww = min(1.25, u * .72)
        for k in range(slots):
            x = (k + .5) * u
            if k in ds: door(f, x, R.choice((WHITE, (.10, .04, .02), (.05, .07, .10))) if not o.get('timber') else FR['GREEN'])
            else: win(f, [x], min(2.2, u * .9) if o.get('big') else ww, .95, 2.3, 3 if o.get('big') else 2, 2, fr)
        low_u = o.get('u') and e < 4.4            # one floor and a loft: the upper windows sit in the gable, not above the ground windows
        if o.get('u') and not low_u:
            nu = max(1, min(o['u'], int(w / 1.5)))
            win(f, [(k + .5) * w / nu for k in range(nu)], min(1.2, w / nu * .6), e - 1.8, e - .55, 2, 2, fr)
        if kind == 'g':
            if not o.get('u'): win(f, [w * .34, w * .66], 1.0, e - .15, e + 1.05, 2, 2, fr)
            elif low_u: win(f, [w * .38, w * .62], .9, e + .1, e + 1.2, 2, 2, fr)
            else: win(f, [w * .5], 1.0, e + .2, e + 1.3, 2, 2, fr)
            for s, x in ((-1, 0), (1, w)): f.poly([(x + s * .28, e - .28), (x, e - .28), (w / 2, e + r - .2), (w / 2, e + r + .1)] if s < 0 else [(x, e - .28), (x + .28, e - .28), (w / 2, e + r + .1), (w / 2, e + r - .2)], W, .34)
        elif not o.get('plain'): f.box(-.05, w + .05, e - .1, e + .02, (.55, .55, .54), .14, 0)
        if kind != 'f':
            if o.get('front') and kind != 'g': gable(h, w * .34, w * .72, WALL.get(o.get('up'), wc), rc, fr, TIMBER.get(o.get('timber')))
            if o.get('d') and kind != 'g':
                xs = [w * .5] if o['d'] == 1 else [w * .24, w * .78]
                for x in xs: dorm(h, x, min(1.8, w * .22), wc if not o.get('timber') else W, rc, fr)
            if o.get('shed') and kind != 'g': dorm(h, w * .5, w * .62, wc, rc, fr)
            if o.get('sky') and kind != 'g': skylights(h, [w * (k + 1) / (o['sky'] + 1) for k in range(o['sky'])])
            x = w * R.choice((.2, .5, .72)); t = h.F[1].L * .5
            if roof != 'TH':
                h.block([f.p(x - .28, 0, -t + .28)[:2], f.p(x + .28, 0, -t + .28)[:2], f.p(x + .28, 0, -t - .28)[:2], f.p(x - .28, 0, -t - .28)[:2]], e + r - 1.0, e + r + .7,
                        W if roof == 'OLD' else B(.3, .1, .07), (.1, .1, .1))
        for gs in (h.F[1], h.F[3]):
            win(gs, [gs.L * .3, gs.L * .7], .95, .95, 2.25, 2, 2, fr)
            if kind == 'l' and r > 2.5: gs.window(gs.L / 2, e + .35, e + 1.45, 1.0, 2, 2, fr, .07)
        if o.get('hedge'): front(h, o['hedge'])
        return h

    out = []
    for i, v in H.items():
        if i in els and i not in G.huse.CLAIMED: out.append(house(i, *v))

    return out
