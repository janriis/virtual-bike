# Streets rebuilt house by house from Street View. OpenStreetMap maps the old town as whole blocks; here the street side of a block is
# replaced by its real houses: width, storeys, colours, windows, gables, dormers, shop fronts and the gateways that lead to the yards behind.
# Pictures are only used as reference - no imagery is included. Heights are judged by eye.
# Jernbanegade: pictures from August 2018 (west of Tvaergade; Google also labels them July 2022, but they were taken in 2018) and October 2025 (the crossings at both ends). Shop names: OpenStreetMap, December 2026.
import json, math, os
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union, substring
import huse
from huse import House, Face, GLASS
import geo

P = dict
WHITE, CREAM, PINK, LGREY, GREY, STONE = (.74, .74, .71), (.70, .59, .41), (.62, .47, .39), (.56, .57, .57), (.36, .37, .38), (.60, .57, .50)
DARK, BLACK, SLATE, TILE, TILEB, COPPER = (.05, .05, .052), (.022, .022, .022), (.075, .08, .09), (.40, .105, .055), (.22, .085, .055), (.10, .23, .19)
B = lambda *c: (*c, 1)                                                                  # brick wall (drawn with the brick surface)
RED, DRED, ORED, BROWN, YBRICK = B(.38, .13, .085), B(.27, .085, .06), B(.47, .19, .11), B(.26, .125, .09), B(.46, .35, .21)

class Hus(House):
    def __init__(s, name): super().__init__(0, name); s.brick, s.shopq, s.parts = [], [], []
    def quad(s, pts, c, roof=False):
        if len(c) == 4 and not roof: s.brick.append((pts, s.col(c[:3])))
        else: super().quad(pts, c[:3], roof)
    def glass(s, pts, kind, uv): s.shopq.append((pts, kind, uv))
    def out(s, disp):
        o = s.foot.exterior.coords[0]; cm = lambda v: int(round(v * 100)); rel = lambda pts: [cm(w) for p in pts for w in (p[0] - o[0], p[1] - o[1], p[2])]
        d = super().out(); d['b'] = [n for pts, c in s.brick for n in [c] + rel(pts)]; d['s'] = [n for pts, k, uv in s.shopq for n in [disp.index(k)] + [cm(v) for v in uv] + rel(pts)]; return d

# ------------------------------------------------------------------ one house
def cross(p, u, q, v):
    d = u[0] * v[1] - u[1] * v[0]; t = ((q[0] - p[0]) * v[1] - (q[1] - p[1]) * v[0]) / d; return (p[0] + u[0] * t, p[1] + u[1] * t)
def house(name, front, segs, D=10.5, e=6.6, r=3.4, wall=WHITE, roof=TILE, kind='saddle', side=None, ends=(1, 1)):
    """front = points along the street, left to right seen from outside; segs = one description per stretch (a cut-off corner is a stretch marked cham=True)"""
    h = Hus(name); n = len(front) - 1; F = [h.face(front[i], front[i + 1]) for i in range(n)]; main = [i for i in range(n) if not segs[i].get('cham')]
    def inner(d):                                      # the front line moved d metres into the plot; a cut-off corner shrinks to a point
        L = []; pts = {}
        for i in main: f = F[i]; L.append(((f.a[0] - f.n[0] * d, f.a[1] - f.n[1] * d), f.t, i))
        pts[0] = L[0][0]
        for (p, u, i), (q, v, j) in zip(L, L[1:]):
            x = cross(p, u, q, v)
            for k in range(i + 1, j + 1): pts[k] = x
        p, u, i = L[-1]; f = F[i]; pts[n] = (p[0] + u[0] * f.L, p[1] + u[1] * f.L); return [pts[k] for k in range(n + 1)]
    mid = D / 2; k1 = r / mid; mans = kind == 'mansard'; m0, mz = 1.2, 2.5
    zr = (lambda t: e + mz * t / m0 if t < m0 else e + mz + (r - mz) * (t - m0) / (mid - m0)) if mans else (lambda t: e + k1 * t)
    inv = lambda z: (z - e) / mz * m0 if mans and z < e + mz else (m0 + (z - e - mz) / max(.01, r - mz) * (mid - m0) if mans else (z - e) / max(k1, .01))
    back, ridge = inner(D), inner(mid); side = side or (wall if len(wall) == 4 else tuple(v * .92 for v in wall))
    h.foot = Polygon(list(front) + back[::-1]).buffer(0); h.foot = max(h.foot.geoms, key=lambda g: g.area) if hasattr(h.foot, 'geoms') else h.foot
    holes = []
    for i, f in enumerate(F):
        sp = segs[i]; w_ = sp.get('wall', wall); ports = sorted(sp.get('port', []), key=lambda q: q[0]); x = 0
        for (a, b, hp) in ports:
            a, b = a * f.L, b * f.L
            if a > x + .01: f.rect(x, a, 0, e, w_)
            f.rect(a, b, hp, e, w_); x = b
            pin = lambda s_, d, z: f.p(s_, z, -d)
            c = tuple(v * .8 for v in side[:3])
            h.quad([pin(a, 0, 0), pin(a, D, 0), pin(a, D, hp), pin(a, 0, hp)], c); h.quad([pin(b, D, 0), pin(b, 0, 0), pin(b, 0, hp), pin(b, D, hp)], c)
            h.quad([pin(a, 0, hp), pin(a, D, hp), pin(b, D, hp), pin(b, 0, hp)], tuple(v * .7 for v in c)); holes.append(Polygon([f.p(a, 0, 1)[:2], f.p(b, 0, 1)[:2], f.p(b, 0, -D - 1)[:2], f.p(a, 0, -D - 1)[:2]]))
        if x < f.L - .01: f.rect(x, f.L, 0, e, w_)
        bp = h.face(back[i + 1], back[i]) if math.dist(back[i], back[i + 1]) > .1 else None
        if bp:                                         # rear wall, open where a gateway comes out
            cuts = sorted((bp.L - b * f.L * bp.L / f.L, bp.L - a * f.L * bp.L / f.L, hp) for a, b, hp in ports); x = 0
            for a, b, hp in cuts: bp.rect(x, a, 0, e, side); bp.rect(a, b, hp, e, side); x = b
            bp.rect(x, bp.L, 0, e, side)
            for fl in range(int((e - 1.2) // 2.9)):
                for q in range(int(bp.L // 3)):
                    s_ = (q + .5) * bp.L / max(1, int(bp.L // 3))
                    if not any(a - .8 < s_ < b + .8 for a, b, _ in cuts): bp.window(s_, 1 + fl * 2.9, 2.4 + fl * 2.9, 1.1, 2, 1, WHITE)
    for (p, q, m, on) in ((back[0], front[0], ridge[0], ends[0]), (front[-1], back[-1], ridge[-1], ends[1])):          # end walls against the neighbours
        if not on: continue
        g = h.face(p, q); g.rect(0, g.L, 0, e, side)
        if kind == 'saddle': g.poly([(0, e), (g.L, e), (g.L / 2, e + r)], side)
        elif mans: g.poly([(0, e), (g.L, e), (g.L - m0, e + mz), (g.L / 2, e + r), (m0, e + mz)], side)
    if kind == 'flat':
        ring = list(h.foot.exterior.coords)[:-1]; h.lid(ring, e - .25, (.13, .13, .135), True)
        for i, f in enumerate(F): f.box(-.02, f.L + .02, e - .05, e + .12, segs[i].get('cap', LGREY), .06, -.25)
    else:
        ov = .3
        for i, f in enumerate(F):
            o0 = [f.p(0, 0, ov)[:2], f.p(f.L, 0, ov)[:2]]
            if mans:
                a = inner(m0); h.slope([(*f.p(0, 0, .1)[:2], e), (*f.p(f.L, 0, .1)[:2], e), (*a[i + 1], e + mz), (*a[i], e + mz)], roof); h.slope([(*a[i], e + mz), (*a[i + 1], e + mz), (*ridge[i + 1], e + r), (*ridge[i], e + r)], roof)
            else: h.slope([(*o0[0], e - k1 * ov), (*o0[1], e - k1 * ov), (*ridge[i + 1], e + r), (*ridge[i], e + r)], roof)
            if math.dist(back[i], back[i + 1]) > .1: h.slope([(*back[i + 1], e), (*back[i], e), (*ridge[i], e + r), (*ridge[i + 1], e + r)], roof)
    for i, f in enumerate(F): dress(h, f, segs[i], e, r, zr, inv, w_wall(segs[i], wall), roof, kind)
    ft = h.foot.buffer(0)
    for q in holes: ft = ft.difference(q)
    h.parts = [g for g in (ft.geoms if hasattr(ft, 'geoms') else [ft]) if g.area > 1]; return h
w_wall = lambda sp, wall: sp.get('wall', wall)

def outline(kind, w, rise):                            # gable shapes, from the right foot over the top to the left foot
    if kind == 'tri': return [(w / 2, 0), (0, rise), (-w / 2, 0)]
    if kind == 'round': return [(w / 2 * math.cos(a), rise * math.sin(a)) for a in [math.pi * i / 12 for i in range(13)]]
    if kind == 'seg': return [(w / 2, 0)] + [(w / 2 * math.cos(a), rise * (.35 + .65 * math.sin(a))) for a in [math.pi * i / 10 for i in range(11)]] + [(-w / 2, 0)]
    q = {'step': [(.5, 0), (.5, .3), (.33, .3), (.33, .62), (.17, .62), (.17, 1)], 'dutch': [(.5, 0), (.5, .12), (.44, .16), (.36, .30), (.32, .50), (.32, .60), (.24, .64), (.20, .86), (.11, .97), (.0, 1)], 'shoulder': [(.5, 0), (.5, .25), (.34, .25), (.30, .55), (.19, .82), (0, 1)]}[kind]
    q = [(x * w, z * rise) for x, z in q]; return q + [(-x, z) for x, z in q[::-1] if x > 0]
def strips(f, x, z, pts, c, o):                        # fill a gable outline with horizontal bands (it need not be convex)
    half = [(max(0, px), pz) for px, pz in pts[:len(pts) // 2 + 1]]
    for (a, za), (b, zb) in zip(half, half[1:]):
        if zb - za > .01: f.rect(x - a, x + a, z + za, z + zb, c, o) if abs(a - b) < .01 else f.poly([(x - a, z + za), (x + a, z + za), (x + b, z + zb), (x - b, z + zb)] if b > .01 else [(x - a, z + za), (x + a, z + za), (x, z + zb)], c, o)

def shop(h, f, x0, x1, k='neutral', sign=None, fr=DARK, base=.45, top=2.85, door=.5, fas=None, fg='#ffffff', bg=None, awn=None, basec=None, pane=2.3, arch=False, tw=None, sz=None, post=.14):
    """shop front between x0 and x1 (metres): base, panes with the goods of that kind of shop, door, name board, awning"""
    W = x1 - x0; dw = 1.15 if door is not None else 0; o = .05
    f.rect(x0, x1, 0, top + .12, fr, o); f.rect(x0, x1, 0, base, basec or tuple(v * .7 for v in fr[:3]), o + .02)
    runs = [(x0, x1)]
    if door is not None:
        c = x0 + dw / 2 + post + door * (W - dw - 2 * post); runs = [(x0, c - dw / 2), (c + dw / 2, x1)]
        f.rect(c - dw / 2, c + dw / 2, 0, top, fr, o + .03); q = lambda s, z: f.p(s, z, o + .05); a, b = c - dw / 2 + .12, c + dw / 2 - .12; h.glass([q(a, .15), q(b, .15), q(b, top - .15), q(a, top - .15)], k, (1.80, .08, 2.20, .74))
    for a, b in runs:
        w = b - a
        if w < .7: continue
        m = max(1, round(w / pane)); pw = w / m
        for i in range(m):
            p0, p1 = a + i * pw + post / 2, a + (i + 1) * pw - post / 2; q = lambda s, z: f.p(s, z, o + .03); u = (.13, .15, 1.55, .73) if i % 2 == 0 else (2.45, .15, 3.87, .73)
            if p1 - p0 < 1.5: u = (u[0], u[1], u[0] + .70, u[3])
            h.glass([q(p0, base + .06), q(p1, base + .06), q(p1, top), q(p0, top)], k, u)
    if fas or sign: f.box(x0, x1, top + .12, top + .72, fas or fr, o + .1)
    if sign:
        w = tw or min(W - .4, .30 * len(sign) + .4); f.label((x0 + x1) / 2, sz or top + .42, w, .46, o + .13, sign, fg, bg or '')
    if awn:
        z1, z0, d = top + .05, top - .55, 1.25; q = [f.p(x0, z0, d), f.p(x1, z0, d), f.p(x1, z1, .1), f.p(x0, z1, .1)]; h.quad(q, awn); h.quad([q[1], q[0], q[3], q[2]], tuple(v * .6 for v in awn)); f.rect(x0, x1, z0 - .18, z0, awn, d); h.quad([f.p(x1, z0 - .18, d - .01), f.p(x0, z0 - .18, d - .01), f.p(x0, z0, d - .01), f.p(x1, z0, d - .01)], awn)

def spread(xs, L): return [(i + .5) * L / xs for i in range(xs)] if isinstance(xs, int) else [x * L for x in xs]
def dress(h, f, sp, e, r, zr, inv, wall, roof, kind):
    L = f.L; WF = sp.get('frame', WHITE)
    if sp.get('gf'):                                   # ground floor in another colour: (height, colour[, x0, x1])
        z, c, *x = sp['gf']; ports = sorted(sp.get('port', [])); s_ = 0
        for a, b, hp in ports: f.rect(s_, a * L, 0, z, c, .02); (z > hp and f.rect(a * L, b * L, hp, z, c, .02)); s_ = b * L
        f.rect(s_, L, 0, z, c, .02)
    if sp.get('base'): f.rect(0, L, 0, sp['base'][0], sp['base'][1], .035) if not sp.get('port') else None
    for x0, x1, z0, z1, c in sp.get('area', []): f.rect(x0 * L, x1 * L, z0, z1, c, .025)
    for z, hh, c, *o in sp.get('band', []): f.box(0, L, z, z + hh, c, o[0] if o else .12)
    for xs, w, z0, z1, c in sp.get('pil', []):
        for x in spread(xs, L): x = min(max(x, w / 2), L - w / 2); f.box(x - w / 2, x + w / 2, z0, z1, c, .10)
    if sp.get('quoin'):
        z0, z1, c = sp['quoin']; k = 0; z = z0
        while z < z1 - .1:
            for a, b in ((0, .62 if k % 2 else .38), (L - (.62 if k % 2 else .38), L)): f.rect(a, b, z + .03, z + .37, c, .05)
            z += .4; k += 1
    for xs, w, z0, z1, nx, nz, *opt in sp.get('win', []):
        opt = opt[0] if opt else {}
        for x in spread(xs, L):
            c = opt.get('c', WHITE if len(wall) == 4 else tuple(min(.8, v * 1.25) for v in wall)); s_ = opt.get('s')
            if s_ in ('sur', 'ped', 'arch', 'seg'): f.rect(x - w / 2 - .14, x + w / 2 + .14, z0 - .16, z1 + .16, c, .035)
            else: f.rect(x - w / 2 - .08, x + w / 2 + .08, z0 - .14, z0, STONE, .07)
            if s_ == 'ped': f.poly([(x - w / 2 - .25, z1 + .16), (x + w / 2 + .25, z1 + .16), (x, z1 + .62)], c, .06)
            if s_ in ('arch', 'seg'):
                rr = (w / 2 + .14); hh = rr if s_ == 'arch' else rr * .4; f.poly([(x + rr * math.cos(a), z1 + hh * math.sin(a) - .01) for a in [math.pi * i / 8 for i in range(9)]], c, .035); rr = w / 2 - .06; hh = rr if s_ == 'arch' else rr * .4
                f.poly([(x + rr * math.cos(a), z1 - .05 + hh * math.sin(a)) for a in [math.pi * i / 8 for i in range(9)]], GLASS, .06)
            f.window(x, z0, z1, w, nx, nz, opt.get('f', WF), opt.get('fw', .08))
    for x, w, rise, k, c, *o in sp.get('gable', []):   # gables that stand up from the wall, with a small roof behind
        o = o[0] if o else {}; x *= L; pts = outline(k, w, rise); z = o.get('z', e); c = c or wall; strips(f, x, z, pts, c, .03)
        bk = h.face(f.p(L, 0, -.02)[:2], f.p(0, 0, -.02)[:2]); strips(bk, L - x, z, pts, tuple(v * .7 for v in c[:3]), .2)
        if o.get('trim'):
            for (ax, az), (bx, bz) in zip(pts, pts[1:]):
                l = math.hypot(bx - ax, bz - az)
                if l > .05: nx, nz = (bz - az) / l * .16, -(bx - ax) / l * .16; q = [f.p(x + ax - nx * .2, z + az - nz * .2, .12), f.p(x + ax + nx, z + az + nz, .12), f.p(x + bx + nx, z + bz + nz, .12), f.p(x + bx - nx * .2, z + bz - nz * .2, .12)]; h.quad(q, o['trim']); h.quad([(*p[:2], p[2]) for p in (f.p(x + ax + nx, z + az + nz, .12), f.p(x + ax + nx, z + az + nz, -.2), f.p(x + bx + nx, z + bz + nz, -.2), f.p(x + bx + nx, z + bz + nz, .12))], o['trim'])
        if kind != 'flat' and rise > 1:
            top = min(z + rise * (.96 if k == 'tri' else .82), e + r - .05); d = max(.5, inv(top))
            for s_ in (-1, 1): h.slope([f.p(x + s_ * w / 2 * .98, e, 0), f.p(x, top, 0), f.p(x, top, -d), f.p(x + s_ * w / 2 * .98, e, -.05)], roof)
        for ww, z0, z1, nx, nz, *opt in o.get('win', []): f.rect(x - ww / 2 - .1, x + ww / 2 + .1, z + z0 - .1, z + z1 + .1, STONE, .05); f.window(x, z + z0, z + z1, ww, nx, nz, WF, .08, .07)
        if o.get('ring'): R = o['ring']; f.poly([(x + R * math.cos(a), z + o.get('rz', rise * .5) + R * math.sin(a)) for a in [math.pi * i / 8 for i in range(16)]], o.get('rc', WHITE), .07); f.poly([(x + R * .68 * math.cos(a), z + o.get('rz', rise * .5) + R * .68 * math.sin(a)) for a in [math.pi * i / 8 for i in range(16)]], c, .085)
        if o.get('ball'): z_ = z + rise; f.box(x - .13, x + .13, z_ - .05, z_ + .45, o['ball'], .12, -.14)
    for xs, w, hh, k, c, *o in sp.get('dorm', []):     # dormers
        o = o[0] if o else {}; t0 = o.get('t', .12 if kind == 'mansard' else .55); zb = zr(t0) - .1; zt = zb + hh; d = min(inv(zt), 5)
        for x in spread(xs, L):
            f.rect(x - w / 2, x + w / 2, zb, zt, c, -t0); f.window(x, zb + .25, zt - .12, w - .3, o.get('nx', 2), 2, WF, .08, -t0 + .03)
            for s_ in (-1, 1):
                q = [f.p(x + s_ * w / 2, zb, -t0), f.p(x + s_ * w / 2, zt, -d), f.p(x + s_ * w / 2, zt, -d), f.p(x + s_ * w / 2, zt, -t0)]; h.quad(q if s_ > 0 else q[::-1], o.get('cheek', DARK))
            a, b = x - w / 2 - .12, x + w / 2 + .12; oo = -t0 + .18
            if k == 'flat': f.box(a, b, zt, zt + .14, o.get('cap', c), oo, -d - .1)
            else:
                ri = w * (.42 if k == 'tri' else .28); pts = [(a, zt), (b, zt), (x, zt + ri)] if k == 'tri' else [(a, zt)] + [(x - (b - a) / 2 * math.cos(t), zt + .05 + ri * math.sin(t)) for t in [math.pi * i / 6 for i in range(7)]][::-1][:0] + [(x + (b - a) / 2 * math.cos(t), zt + .05 + ri * math.sin(t)) for t in [math.pi * i / 6 for i in range(7)]]; f.poly(pts, o.get('cap', c), oo)
                top = [p for p in pts if p[1] > zt] if k != 'tri' else pts[1:]; top = [(b, zt)] + top + [(a, zt)]
                for (ax, az), (bx, bz) in zip(top, top[1:]):
                    if abs(ax - bx) > .02: h.slope([f.p(ax, az, oo), f.p(bx, bz, oo), f.p(bx, bz, -min(5, inv(min(bz, e + r))) - .05), f.p(ax, az, -min(5, inv(min(az, e + r))) - .05)], o.get('rc', roof))
    for x, w, z0, z1, c, *o in sp.get('bay', []):      # bay windows
        o = o[0] if o else {}; x *= L; pr = o.get('d', .8); q = w * .24; P_ = [f.p(x - w / 2, 0, 0)[:2], f.p(x - w / 2 + q, 0, pr)[:2], f.p(x + w / 2 - q, 0, pr)[:2], f.p(x + w / 2, 0, 0)[:2]]
        for a, b in zip(P_, P_[1:]):
            g = h.face(a, b); g.rect(0, g.L, z0, z1, c)
            for zz in o.get('fl', [z0 + .7]): g.window(g.L / 2, zz, zz + o.get('h', 1.5), g.L - .25, 2 if g.L > 1.3 else 1, 2, WF)
        m = f.p(x, 0, .05); h.lid(P_, z1, COPPER, True); h.quad([(*P_[3], z0), (*P_[2], z0), (*P_[1], z0), (*P_[0], z0)], tuple(v * .6 for v in c[:3])); tc = o.get('top', COPPER)
        for a, b in zip(P_, P_[1:]): h.slope([(*a, z1), (*b, z1), (m[0], m[1], z1 + o.get('cap', .7)), (m[0], m[1], z1 + o.get('cap', .7))], tc)
    for x0, x1, k, kw in sp.get('shop', []): shop(h, f, x0 * L, x1 * L, k, **kw)
    for x, z0, w, hh, c in sp.get('door', []):
        x *= L; f.rect(x - w / 2 - .12, x + w / 2 + .12, z0, z0 + hh + .12, WF, .05); f.rect(x - w / 2, x + w / 2, z0, z0 + hh, c, .07)
        if w > 1.6:                                    # a closed gate: two leaves with an arched head
            f.poly([(x + w / 2 * math.cos(a), z0 + hh + .5 * math.sin(a)) for a in [math.pi * i / 8 for i in range(9)]], c, .065)
            for i in range(9): f.rect(x - w / 2 + i * w / 9 + .02, x - w / 2 + i * w / 9 + .05, z0, z0 + hh, tuple(v * .45 for v in c), .08)
            f.rect(x - .03, x + .03, z0, z0 + hh, BLACK, .085)
    for a, b, hp in sp.get('port', []):                # gateway: a frame, and an arched head if the description asks for it
        a, b = a * L, b * L; c = sp.get('portc', STONE)
        if sp.get('portarch'):
            m, R = (a + b) / 2, (b - a) / 2; n = 10; A = [math.pi * i / n for i in range(n + 1)]; zs = hp - R * .7
            for t0, t1 in zip(A, A[1:]): p0, p1 = (m + R * math.cos(t0), zs + R * .7 * math.sin(t0)), (m + R * math.cos(t1), zs + R * .7 * math.sin(t1)); f.poly([(p1[0], p1[1]), (p0[0], p0[1]), (p0[0], hp + .01), (p1[0], hp + .01)], c, .02)
        f.box(a - .28, a, 0, hp + .2, c, .1); f.box(b, b + .28, 0, hp + .2, c, .1); f.box(a - .28, b + .28, hp, hp + .3, c, .12)
    for x, z, w, hh, o, txt, fg, *bg in sp.get('text', []): f.label(x * L, z, w, hh, o, txt, fg, bg[0] if bg else '')

# ------------------------------------------------------------------ the street
_o = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'by_osm.json')))['elements']
_way = lambda i: [geo.xy(p) for p in next(e for e in _o if e['type'] == 'way' and e['id'] == i)['geometry']]
class Gade:
    """a street line with the old block fronts on both sides: F(s, side) is the point on the wall opposite station s"""
    def __init__(g, pts):
        g.line = LineString(pts); near = []
        for e in _o:
            if 'building' not in e.get('tags', {}): continue
            for r in ([e['geometry']] if e.get('geometry') else [m['geometry'] for m in e.get('members', []) if m.get('role') == 'outer' and m.get('geometry')]):
                if len(r) > 3:
                    p = Polygon([geo.xy(q) for q in r]).buffer(0)
                    if p.area > 60 and p.distance(g.line) < 12: near.append(p)
        g.blocks = unary_union(near)
    def frame(g, s):
        a, b = g.line.interpolate(max(0, s - 2)), g.line.interpolate(min(g.line.length, s + 2)); l = a.distance(b); return g.line.interpolate(s), ((b.x - a.x) / l, (b.y - a.y) / l)
    def F(g, s, side):                                 # side 1 = left of the line
        p, t = g.frame(s); n = (-t[1] * side, t[0] * side); r = LineString([(p.x, p.y), (p.x + n[0] * 12, p.y + n[1] * 12)]).intersection(g.blocks.exterior if hasattr(g.blocks, 'exterior') else unary_union([q.exterior for q in g.blocks.geoms]))
        if r.is_empty: raise ValueError((s, side))
        d = Point(p).distance(r); return (p.x + n[0] * d, p.y + n[1] * d)

_a, _b = _way(300967018), _way(157739956); _p = _a if math.dist(_a[0], (131, -144)) < 8 else _a[::-1]; _p += _b if math.dist(_b[0], _p[-1]) < 1 else _b[::-1]; _q = []
for p_ in _p:
    if not _q or math.dist(_q[-1], p_) > .05: _q.append(p_)
JB = Gade(_q)
N, S_ = 1, -1
def row(side, s0, s1, name, seg, **kw):
    a, b = JB.F(s0 + .02, side), JB.F(s1 - .02, side); return house(name, [a, b] if side == N else [b, a], [seg], **kw)
W1, W2, W3 = (4.35, 6.05), (7.25, 8.85), (10.1, 11.6)                                    # usual window heights on the first, second and third floor
YEL, OCH, ORA, GRN, LBL, PETROL, NAVY, VIO = (.70, .52, .24), (.70, .47, .20), (.66, .33, .10), (.33, .40, .24), (.46, .52, .58), (.045, .085, .11), (.05, .075, .115), (.46, .45, .47)
T = lambda k, sign=None, **kw: (k, P(sign=sign, **kw))
def jernbanegade():
    F = JB.F; H = []; add = lambda h, *pois: (H.append(h), setattr(h, 'pois', list(pois)))
    poi = lambda n, k, s, side: (n, {'cafe': 'mad', 'restaurant': 'mad', 'slik': 'mad', 'bank': 'bank', 'apotek': 'apotek', 'genbrug': 'genbrug'}.get(k, 'butik'), k, F(s, side))
    # ---------------------------------------------------------------- north side, west to east
    c = dict(frame=(.16, .035, .03)); fx = dict(fr=(.16, .035, .03), base=.7, top=2.6)
    add(house('Lilletorv Cafe', [(138.6, -140.15), (145.3, -141.8), (147.3, -141.6), (148.9, -139.7), (149.9, -134.6)], [
        P(**c, win=[(3, .95, 3.9, 5.1, 2, 2)], shop=[(.06, .94, *T('restaurant', 'Lilletorv Café & Pizzeria', **fx, door=.85, tw=5.4, fas=(.62, .52, .44), fg='#5a1712'))], dorm=[(2, 1.3, 1.5, 'tri', WHITE)]),
        P(cham=True), P(cham=True, door=[(.5, .1, 1.0, 2.2, (.14, .035, .03))]), P(**c, win=[(2, .95, 3.9, 5.1, 2, 2), (2, .95, 1.0, 2.5, 2, 2)], text=[(.5, 3.3, 1.6, .42, .08, 'Café', '#5a1712')])],
        D=6.6, e=5.5, r=2.6, wall=PINK), poi('Lilletorv Café & Pizzeria', 'restaurant', 11, N))
    add(row(N, 20.9, 24.6, 'smalt teglhus', P(bay=[(.5, 2.2, 4.0, 9.3, RED, P(fl=[4.6, 7.2], h=1.6))], gable=[(.5, 3.5, 3.6, 'step', None, P(win=[(.9, .8, 2.0, 2, 1)]))],
        shop=[(.02, .98, *T('apotek', 'Ham og Hende', fr=(.42, .48, .54), door=.9, fas=(.50, .56, .62), fg='#23303c'))]), e=9.9, r=3.8, wall=RED, roof=SLATE), poi('Ham og Hende', 'apotek', 22.8, N))
    add(row(N, 24.6, 28.5, 'gråt pudshus', P(win=[(2, 1.1, *W1, 2, 1, P(f=DARK))], shop=[(.03, .97, *T('mobil', 'LF FIX', fr=(.70, .70, .68), fas=(.72, .72, .70), fg='#1b2430', awn=(.10, .10, .11), door=.1))], dorm=[(1, 1.4, 1.5, 'flat', GREY)]), e=6.9, r=3.4, wall=GREY, roof=SLATE), poi('LF FIX', 'mobil', 26.5, N))
    add(row(N, 28.5, 32.8, 'orange teglhus', P(win=[([.34], 1.9, *W1, 3, 2, P(s='sur')), ([.80], .75, 4.6, 5.9, 1, 2, P(s='ped'))], shop=[(.03, .97, *T('slik', 'Candy', fr=(.72, .72, .70), fas=(.74, .74, .72), fg='#b0246a', door=.85))], dorm=[(2, 1.05, 1.4, 'tri', WHITE)]), e=6.9, r=3.4, wall=ORED, roof=TILEB), poi('Candy Nykøbing F.', 'slik', 30.6, N))
    add(row(N, 32.8, 39.0, 'mørkt gavlhus', P(win=[([.27, .73], 1.25, *W1, 2, 2, P(s='ped'))], band=[(6.55, .22, (.50, .28, .18))], gable=[(.5, 5.4, 3.7, 'tri', None, P(trim=(.62, .60, .55), win=[(1.1, .9, 2.3, 2, 2)]))],
        shop=[(.03, .97, *T('frisor', 'Skön', fr=(.24, .29, .34), fas=(.28, .33, .38), door=.5))]), e=7.1, r=3.9, wall=DRED, roof=SLATE), poi('Skön', 'frisor', 35.9, N))
    add(row(N, 39.0, 48.0, 'karnaphus', P(bay=[(.30, 2.5, 3.9, 7.6, RED, P(d=1.0, fl=[4.7], h=1.8, cap=1.5))], win=[([.62, .84], 1.15, *W1, 2, 2, P(s='sur'))], band=[(7.0, .25, STONE)], dorm=[([.62, .84], 1.2, 1.6, 'tri', WHITE)],
        shop=[(.30, .98, *T('toj', 'Dissing', fr=(.72, .72, .70), fas=(.70, .69, .66), fg='#20242a', door=.08, pane=2.8))], door=[(.13, .1, 1.3, 2.5, (.70, .69, .66))]), e=7.4, r=3.8, wall=RED, roof=TILE), poi('Dissing', 'toj', 44, N))
    add(row(N, 48.0, 56.6, 'hvidt moderne hus', P(frame=DARK, win=[([.09, .27, .45, .63, .81], .85, 4.1, 6.5, 1, 2, P(c=WHITE)), ([.09, .27, .45, .63, .81], .85, 7.1, 9.0, 1, 1, P(c=WHITE))], pil=[([.0, .18, .36, .54, .72, .90], .22, 3.7, 9.3, WHITE)],
        port=[(.52, .90, 3.1)], portc=(.66, .66, .64), shop=[(.02, .47, *T('neutral', None, fr=DARK, door=None, fas=(.66, .66, .64)))]), e=9.4, r=2.8, wall=WHITE, roof=TILE))
    add(row(N, 56.6, 78.0, 'stort nyt teglhus', P(frame=DARK, gf=(3.7, (.42, .42, .41)), win=[(8, 1.45, 4.3, 7.2, 1, 2), (8, 1.45, 8.1, 10.6, 1, 1)], band=[(3.65, .2, (.50, .50, .49)), (11.1, .35, (.30, .13, .09))],
        shop=[(.03, .60, *T('toj', 'Sportmaster', fr=DARK, base=.25, top=2.9, door=.5, pane=3, sz=3.32, fas=(.03, .06, .20), tw=4.4)), (.64, .97, *T('toj', 'ONLY', fr=BLACK, base=.25, top=2.9, door=.5, pane=3))]), kind='flat', e=11.6, wall=ORED), poi('Sportmaster', 'toj', 63, N), poi('ONLY', 'toj', 74, N))
    stone = (.62, .58, .50)
    add(row(N, 78.0, 94.0, 'stor teglejendom vest', P(quoin=(3.7, 12.6, RED), win=[([.05, .32, .43, .70, .83, .95], 1.15, z0, z1, 2, 3) for z0, z1 in (W1, W2, (10.1, 11.7))], bay=[(.18, 2.4, 6.9, 12.4, WHITE, P(d=.9, fl=[7.3, 10.1], h=1.7, cap=1.8))],
        band=[(3.7, .28, stone), (12.45, .3, stone)], area=[(.49, .72, 0, 4.2, stone)], shop=[(.02, .47, *T('mobil', 'youSee', fr=(.02, .09, .07), fas=(.02, .10, .07), awn=(.02, .12, .08), door=.5)), (.74, .99, *T('toj', None, fr=BLACK, door=None))],
        door=[(.605, .05, 2.6, 2.75, (.09, .05, .03))], dorm=[(4, 1.3, 1.6, 'tri', WHITE)]), e=12.8, r=3.6, wall=DRED, roof=TILE), poi('youSee', 'mobil', 82, N))
    add(row(N, 94.0, 103.2, 'stor teglejendom øst', P(quoin=(3.7, 12.6, RED), win=[([.12, .37, .63, .88], 1.5, z0, z1, 3, 3) for z0, z1 in (W1, W2, (10.1, 11.7))], band=[(3.7, .28, stone), (12.45, .3, stone)],
        shop=[(.02, .98, *T('toj', None, fr=BLACK, base=.25, door=.5, pane=2.6, fas=BLACK))], dorm=[(3, 1.3, 1.6, 'tri', WHITE)]), e=12.8, r=3.6, wall=DRED, roof=TILE))
    add(row(N, 103.2, 113.6, 'teglhus med buer', P(quoin=(3.7, 9.6, stone), win=[(4, 1.2, 4.3, 5.9, 2, 2, P(s='arch', c=stone)), (4, 1.2, 7.4, 9.0, 2, 2, P(s='seg', c=stone))], band=[(3.65, .22, stone), (6.75, .18, stone), (9.55, .3, stone)], dorm=[(3, 1.2, 1.6, 'tri', WHITE)],
        shop=[(.02, .49, *T('toj', 'Maddox', fr=(.70, .70, .68), fas=(.74, .74, .72), fg='#15181c', door=.5)), (.51, .98, *T('restaurant', 'Mindbjergs', fr=(.70, .70, .68), fas=(.74, .74, .72), fg='#15181c', door=.5))]), e=9.9, r=3.7, wall=RED, roof=TILEB), poi('Maddox', 'toj', 106, N), poi('Mindbjergs', 'restaurant', 111, N))
    jy = P(fr=(.20, .06, .045), base=.2, top=3.1, fas=(.13, .035, .03), door=None, pane=2.2); post = lambda n: ([i / n for i in range(n + 1)], .3, 3.9, 7.0, (.24, .06, .045))
    add(house('Jyske Bank', [F(113.6, N), (264.0, -156.35), (265.7, -146.2)], [
        P(frame=(.20, .06, .045), win=[(8, 2.1, 4.3, 6.7, 2, 1, P(c=(.20, .06, .045)))], pil=[post(8)], shop=[(.02, .70, *T('bank', **jy)), (.72, .98, *T('bank', **{**jy, 'door': .5, 'sign': 'Jyske Bank', 'fas': (.03, .22, .10)}))]),
        P(frame=(.20, .06, .045), win=[(4, 2.1, 4.3, 6.7, 2, 1, P(c=(.20, .06, .045)))], pil=[post(4)], shop=[(.02, .98, *T('bank', **{**jy, 'sign': 'Jyske Bank', 'fas': (.03, .22, .10), 'tw': 3.2}))])], kind='flat', D=10, e=10.2, wall=B(.44, .13, .085)), poi('Jyske Bank', 'bank', 125, N))
    # Midtpunktet (s 149-192) is modelled in prep_by.py
    wn = lambda xs, z0, z1: ([(x + .5) / 13 for x in xs], 1.5, z0, z1, 1, 2, P(f=DARK, c=(.05, .05, .055), s='sur'))
    add(row(N, 192.9, 229.1, 'hvidt butikshus', P(frame=DARK, win=[wn((1, 2, 4, 5, 7, 9, 10, 12), 4.7, 7.2), wn((0, 2, 3, 5, 6, 8, 10, 11), 8.2, 10.6)], port=[(.014, .104, 3.6)], portc=(.68, .68, .66), band=[(3.95, .16, (.30, .30, .31))],
        shop=[(.125, .52, *T('toj', 'H&M', fr=BLACK, base=.2, top=3.1, pane=3, fas=BLACK, fg='#d0122a', tw=2, door=.5)), (.54, .985, *T('gave', 'Søstrene Grene', fr=BLACK, base=.2, top=3.1, pane=3, fas=BLACK, tw=5.2, door=.5))]), kind='flat', D=10.5, e=11.6, wall=(.78, .78, .76)), poi('H&M', 'toj', 205, N), poi('Søstrene Grene', 'gave', 220, N))
    ts = dict(fr=(.70, .68, .64), base=.5, top=2.75, fas=(.72, .62, .54), door=None, pane=2.3); cr = (.74, .69, .60); tw = P(pil=[([.02, .26, .5, .74, .98], .5, 3.6, 6.7, (.76, .75, .72))])
    u = (.469, .8833); C2 = (369.0, -202.3); T19 = (C2[0] + u[0] * 19, C2[1] + u[1] * 19); T47 = (391.3, -160.3); wt = lambda n: [([(i + .5) / n for i in range(n)], 1.15, 4.25, 5.9, 2, 2, P(s='sur', c=(.76, .75, .72)))]
    add(house('Tid & Stil', [F(229.3, N), (366.5, -203.1), C2, T19], [
        P(**tw, win=wt(4), band=[(3.45, .2, (.76, .75, .72)), (6.6, .28, (.76, .75, .72))], base=(.5, GREY), shop=[(.02, .98, *T('smykker', **ts))], dorm=[(4, 1.35, 1.7, 'seg', WHITE)]),
        P(cham=True, win=[(1, 1.2, 4.25, 5.9, 2, 2)], shop=[(.02, .98, *T('smykker', None, **{**ts, 'door': .5, 'pane': 9}))], text=[(.5, 3.2, 2.3, .55, .2, 'Tid & Stil', '#8a6a2a')], band=[(3.45, .2, (.76, .75, .72))], gable=[(.5, 2.55, 3.0, 'dutch', (.76, .72, .62), P(ring=.42, rz=1.45, trim=(.76, .75, .72)))]),
        P(**tw, win=wt(6), band=[(3.45, .2, (.76, .75, .72)), (6.6, .28, (.76, .75, .72))], base=(.5, GREY), shop=[(.02, .80, *T('smykker', **ts))], door=[(.92, .1, 1.1, 2.3, (.10, .10, .11))], dorm=[(4, 1.35, 1.7, 'seg', WHITE)])],
        D=9.5, e=6.9, r=3.4, wall=PINK, roof=(.23, .06, .045)), ('Tid & Stil', 'butik', 'smykker', (366, -205)))
    add(house('Tværgade, teglejendom', [(T19[0] + .02, T19[1] + .03), T47], [P(gf=(3.6, YEL), band=[(3.6, .25, (.72, .68, .58)), (12.3, .3, (.72, .68, .58))], win=[(8, 1.15, 1.2, 2.8, 2, 2, P(s='sur', c=(.72, .68, .58))), *[(8, 1.2, a, b, 2, 2) for a, b in (W1, W2, (10.1, 11.6))]], bay=[(.31, 2.4, 6.9, 12.2, RED, P(fl=[7.3, 10.1])), (.69, 2.4, 6.9, 12.2, RED, P(fl=[7.3, 10.1]))], door=[(.5, .1, 1.3, 2.5, (.10, .05, .03))])], D=9.5, e=12.7, r=3.0, wall=BROWN, roof=SLATE))
    # east of Tvaergade
    pan = (.70, .70, .68); g1 = (.10, .35, .12)
    add(house('Danmission', [(382.8, -196.45), (377.0, -207.0), (378.8, -209.1), F(273.0, N)], [
        P(gf=(3.7, pan), win=[(4, 1.1, *W1, 2, 2, P(s='sur')), (3, 1.3, 1.1, 2.7, 1, 1)], band=[(6.75, .25, STONE)], dorm=[(2, 1.2, 1.5, 'tri', WHITE)]),
        P(cham=True, gf=(3.7, pan), win=[(1, 1.1, *W1, 2, 2, P(s='sur'))], bay=[(.5, 2.7, 7.0, 8.7, SLATE, P(d=1.1, fl=[7.4], h=1.0, cap=3.6, top=SLATE))]),
        P(gf=(3.7, pan), win=[(6, 1.1, *W1, 2, 2, P(s='sur'))], band=[(6.75, .25, STONE)], dorm=[([.42, .80], 1.35, 1.7, 'tri', WHITE)], door=[(.47, .3, 1.0, 2.5, (.03, .12, .07))],
          shop=[(.03, .40, *T('genbrug', 'Danmission Genbrug', fr=pan, fas=(.72, .72, .70), fg='#2c8a35', tw=4.6, door=None, pane=2.7)), (.54, .985, *T('genbrug', None, fr=BLACK, fas=BLACK, door=.5))])],
        D=9.5, e=7.1, r=3.6, wall=RED, roof=SLATE), poi('Danmission Genbrug', 'genbrug', 262, N))
    add(row(N, 273.0, 284.0, 'hvidt hus', P(win=[(4, 1.05, 4.0, 5.3, 2, 2)], shop=[(.04, .55, *T('neutral', None, fr=(.68, .68, .66), awn=(.42, .10, .08), door=.5)), (.6, .96, *T('neutral', None, fr=(.68, .68, .66), door=None))], dorm=[([.5], 2.2, 1.4, 'flat', (.16, .17, .18))]), e=5.9, r=3.4, wall=WHITE, roof=SLATE))
    add(row(N, 284.0, 298.0, 'lavt hvidt hus', P(base=(.5, GREY), win=[(5, 1.1, 1.1, 2.6, 2, 2)], dorm=[(3, 1.3, 1.4, 'tri', WHITE)], door=[(.4, .1, 1.0, 2.2, (.05, .12, .10))]), e=3.7, r=4.0, wall=(.70, .70, .67)))
    add(row(N, 298.0, 312.0, 'gråt hus', P(win=[(5, 1.1, *W1, 2, 2, P(s='sur')), (5, 1.5, 1.0, 2.8, 2, 1)], base=(.6, DARK), door=[(.4, .1, 1.0, 2.3, DARK)], band=[(3.5, .16, LGREY)]), e=6.7, r=3.4, wall=(.20, .21, .22), roof=SLATE))
    add(row(N, 312.0, 330.0, 'orange hus', P(win=[(6, 1.1, *W1, 2, 2), (6, 1.1, 7.2, 8.5, 2, 2)], band=[(3.6, .16, (.70, .42, .18))], shop=[(.04, .46, *T('neutral', None, fr=(.05, .06, .07), door=.5)), (.54, .96, *T('neutral', None, fr=(.05, .06, .07), door=.5))]), e=9.2, r=3.2, wall=ORA))
    add(row(N, 330.0, 347.4, 'hvidt hus med pilastre', P(win=[(6, 1.1, *W1, 2, 2, P(s='ped')), ([.12, .30, .70, .88], 1.9, .9, 2.9, 1, 1)], base=(.6, GREY), pil=[([0, 1], .5, .6, 6.7, WHITE)], band=[(3.5, .18, WHITE), (6.7, .25, WHITE)], door=[(.5, .2, 1.2, 2.6, (.12, .10, .09))], dorm=[(3, 1.3, 1.6, 'tri', WHITE)]), e=7.0, r=3.6, wall=(.72, .72, .70)))
    ms = (.56, .53, .46); q9 = [i / 14 for i in range(15)]
    lang = lambda n: dict(gf=(3.9, (.50, .475, .42)), base=(1.0, GREY), pil=[([i / n for i in range(0, n + 1, 3)], .7, 1.0, 12.9, (.72, .67, .54))], win=[(n * 1, 1.25, 1.5, 2.9, 2, 2, P(s='arch', c=(.72, .67, .54))), *[(n, 1.25, a, b, 2, 3, P(s='sur', c=(.72, .67, .54))) for a, b in ((4.7, 6.5), (7.7, 9.4), (10.5, 11.9))]], band=[(3.9, .25, (.72, .67, .54)), (12.7, .4, (.72, .67, .54))], dorm=[(n // 2, 1.3, 1.7, 'tri', WHITE)])
    add(house('den lange ejendom', [F(347.6, N), (509.9, -270.5), (515.8, -260.1)], [P(**lang(15), door=[(.4667, .2, 1.4, 3.0, (.10, .06, .04)), (.1333, .2, 1.3, 2.7, (.10, .06, .04))], text=[(.27, 4.02, 5.6, .46, .16, 'Kirkens Korshær Genbrug', '#7a1a1a', '#e6e0d2')]), P(**lang(3))], D=11, e=13.1, r=3.9, wall=ms), poi('Kirkens Korshær Genbrug', 'genbrug', 358.7, N))
    # ---------------------------------------------------------------- south side, west to east (left = east when you look at the house)
    owl = P(rz=2.0, ring=.0001)
    add(house('Sport 24', [F(41, S_), (153.4, -147.9), (148.6, -153.9)], [
        P(shop=[(.03, .97, *T('toj', 'SPORT 24', fr=(.32, .13, .045), base=.35, top=2.9, door=.5, fas=PETROL, pane=2.6))], band=[(3.75, .3, WHITE)]),
        P(shop=[(.08, .92, *T('toj', None, fr=(.32, .13, .045), base=.35, top=2.9, door=.5))], band=[(3.75, .3, WHITE)], gable=[(.5, 6.6, 4.2, 'dutch', PETROL, P(trim=WHITE, z=4.05, win=[(.8, .5, 1.9, 2, 2)]))], win=[([.24, .76], .85, 4.4, 5.6, 2, 2)])],
        D=9.5, e=4.1, r=3.9, wall=PETROL, roof=SLATE), poi('Sport 24', 'toj', 32, S_))
    dr = (.23, .045, .04)
    add(row(S_, 41.0, 57.4, 'rødt hus med buegavle', P(quoin=(.4, 6.2, WHITE), win=[([.17, .83], 2.2, 4.0, 5.7, 3, 2, P(s='seg', c=WHITE)), ([.5], 4.6, 4.0, 5.6, 6, 2, P(c=(.10, .10, .11), f=DARK))], gable=[(.17, 4.7, 2.7, 'round', dr, P(trim=WHITE, win=[(.9, .6, 1.6, 2, 1)])), (.83, 4.7, 2.7, 'round', dr, P(trim=WHITE, win=[(.9, .6, 1.6, 2, 1)]))],
        band=[(3.62, .18, WHITE), (6.2, .25, WHITE)], shop=[(.02, .46, *T('restaurant', 'Sushi Egawa', fr=BLACK, fas=(.08, .02, .02), door=.5)), (.54, .98, *T('frisor', 'Salon Jan', fr=(.68, .68, .66), fas=dr, door=.5))]), e=6.5, r=3.6, wall=dr, roof=SLATE), poi('Sushi Egawa', 'restaurant', 53, S_), poi('Salon Jan', 'frisor', 45, S_))
    gg = (.40, .42, .43); nb = 7; al = [('Imerco', 'gave'), ('Imerco', 'gave'), ('Café Frellsen', 'cafe'), ('Imerco', 'gave'), ('Imerco', 'gave'), ('Flying Tiger', 'gave'), ('Flying Tiger', 'gave')]
    add(row(S_, 57.4, 98.2, 'arkaden', P(gable=[((i + .5) / nb, 5.0, 2.3, 'dutch', gg, P(trim=LGREY, ring=.62, rz=.95, rc=(.62, .62, .60), ball=LGREY)) for i in range(nb)], pil=[([i / nb for i in range(nb + 1)], .6, 0, 4.9, (.50, .51, .52))], band=[(4.45, .22, (.50, .51, .52))],
        shop=[((i + .06) / nb, (i + .94) / nb, *T(k_, n_, fr=DARK, base=.3, top=2.9, door=.5 if i in (0, 2, 3, 5) else None, fas={'Café Frellsen': (.33, .02, .03), 'Flying Tiger': (.03, .03, .03)}.get(n_, (.30, .02, .025)), awn=COPPER if i % 2 else None, pane=2.2, sz=3.3)) for i, (n_, k_) in enumerate(al)]), e=4.9, r=3.4, wall=gg, roof=SLATE),
        poi('Flying Tiger Copenhagen', 'gave', 62, S_), poi('Café Frellsen', 'cafe', 83, S_), poi('Imerco', 'gave', 92, S_), poi('Imerco', 'gave', 74, S_))
    add(row(S_, 98.2, 106.0, 'brunt teglhus', P(win=[(4, 1.05, *W1, 2, 2), (4, 1.05, *W2, 2, 2)], gable=[(.5, 4.6, 3.8, 'tri', None, P(trim=(.62, .60, .55), win=[(1.0, .8, 2.1, 2, 2)]))], shop=[(.02, .98, *T('frisor', 'BOLD', fr=(.30, .31, .32), fas=(.34, .35, .36), door=.5))]), e=9.4, r=4.0, wall=BROWN, roof=TILEB), poi('Bold', 'frisor', 102, S_))
    add(row(S_, 106.0, 122.7, 'teglhus med buegavle', P(win=[([.12, .24, .5, .76, .88], 1.05, 4.2, 5.6, 2, 2)], gable=[(.18, 4.8, 3.0, 'round', None, P(trim=(.62, .60, .55), win=[(1.0, .5, 1.7, 2, 2)])), (.82, 4.8, 3.0, 'round', None, P(trim=(.62, .60, .55), win=[(1.0, .5, 1.7, 2, 2)]))], bay=[(.5, 2.2, 3.9, 6.3, RED, P(fl=[4.3], cap=1.1, top=(.10, .40, .40)))],
        shop=[(.02, .70, *T('toj', 'jacobsen', fg='#0f1113', fr=(.36, .37, .38), fas=(.42, .43, .44), door=.5, pane=2.6)), (.86, .985, *T('toj', None, fr=(.36, .37, .38), fas=(.42, .43, .44), door=None))], door=[(.78, .05, 1.9, 2.8, (.09, .055, .035))]), e=6.3, r=3.6, wall=RED, roof=TILE), poi('jacobsen', 'toj', 114, S_))
    add(row(S_, 122.7, 135.4, 'gråviolet hus', P(win=[([.09, .23, .42, .58, .77, .91], 1.0, *W1, 2, 2, P(s='sur', c=(.62, .61, .62)))], gable=[(.5, 4.4, 1.9, 'tri', None, P(trim=(.66, .65, .65), ring=.4, rz=.65))], band=[(3.6, .18, (.62, .61, .62)), (6.75, .25, (.62, .61, .62))], dorm=[([.12, .27, .73, .88], 1.15, 1.7, 'seg', WHITE)],
        shop=[(.02, .48, *T('frisor', 'Mona Lisa', fr=(.24, .25, .27), fas=(.28, .29, .31), door=.5)), (.52, .98, *T('toj', 'CHANGE', fr=(.24, .25, .27), fas=(.28, .29, .31), door=.5))]), kind='mansard', e=7.0, r=3.5, wall=VIO, roof=SLATE), poi('Change', 'toj', 126, S_), poi('Mona Lisa', 'frisor', 132, S_))
    add(row(S_, 135.4, 154.5, 'Skoringen', P(win=[([.08, .2, .32, .44, .56, .68, .80, .92], 1.05, *W1, 2, 2, P(s='sur'))], gable=[(.5, 6.0, 3.6, 'tri', None, P(trim=(.62, .60, .55), win=[(1.8, .7, 2.0, 3, 2)]))], band=[(6.7, .22, STONE)], dorm=[([.12, .24, .76, .88], 1.2, 1.5, 'tri', WHITE)], shop=[(.02, .98, *T('sko', 'SKORINGEN', fr=(.06, .055, .05), fas=(.05, .05, .05), awn=(.03, .03, .03), door=.5, pane=2.6))]), e=7.0, r=3.8, wall=RED, roof=TILE), poi('Skoringen', 'sko', 145, S_))
    add(row(S_, 154.5, 171.0, 'sort moderne hus', P(frame=(.10, .10, .105), win=[(5, 2.4, 4.4, 6.0, 2, 1, P(c=(.10, .10, .105)))], shop=[(.02, .98, *T('sko', 'SNEAX', fr=BLACK, base=.2, top=2.95, fas=(.72, .72, .71), fg='#111111', awn=(.03, .03, .032), door=.5, pane=3))]), kind='flat', e=6.9, wall=(.033, .033, .034)), poi('Sneax', 'sko', 163, S_))
    add(row(S_, 171.0, 180.8, 'Sams', P(gf=(3.5, (.36, .10, .06)), win=[(4, 1.1, *W1, 2, 2), (4, 1.1, *W2, 2, 2)], dorm=[([.5], 2.6, 1.8, 'tri', (.36, .10, .06), P(nx=3))], shop=[(.05, .95, *T('toj', 'Sams', fr=(.12, .06, .045), fas=(.10, .10, .10), door=.5))]), e=9.3, r=3.6, wall=BROWN, roof=TILE), poi('Sams', 'toj', 176, S_))
    wf = dict(fr=(.72, .72, .70), base=.75, top=2.75, post=.32)
    add(row(S_, 180.8, 191.4, 'Emil Hansen & Søn', P(win=[([.10, .17, .24], .72, *W1, 1, 2), ([.68, .79, .90], 1.0, *W1, 1, 2)], bay=[(.46, 1.3, 4.2, 6.0, NAVY, P(d=.7, fl=[4.6], h=1.1, cap=.5, top=NAVY))], band=[(3.75, .14, (.07, .10, .15)), (6.55, .25, (.60, .60, .58))], dorm=[(3, 1.2, 1.7, 'seg', WHITE)],
        shop=[(.03, .36, *T('smykker', None, **wf, door=None, pane=1.2)), (.40, .60, *T('smykker', None, **wf, door=.5)), (.64, .97, *T('smykker', None, **wf, door=None, pane=1.6))], text=[(.55, 3.4, 5.2, .55, .1, 'EMIL HANSEN & SØN', '#e8e4d8')]), e=6.9, r=3.6, wall=NAVY, roof=TILE), ('Emil Hansen & Søn', 'butik', 'jewelry', F(186, S_)))
    add(row(S_, 191.4, 198.8, 'Panino', P(win=[(3, 1.0, *W1, 2, 2, P(s='sur', c=(.62, .61, .58))), (3, 1.0, 7.1, 8.5, 2, 2, P(s='seg', c=(.62, .61, .58)))], band=[(3.65, .16, (.60, .59, .56)), (9.0, .28, (.60, .59, .56))], gf=(3.65, (.44, .43, .41)), area=[(.70, .97, 0, 3.4, (.50, .49, .47))], door=[(.835, .02, 1.7, 2.7, (.03, .03, .032))],
        shop=[(.02, .67, *T('restaurant', 'PANINO', fr=(.13, .14, .14), fas=(.20, .215, .21), fg='#cfe0d8', door=.75))]), e=9.3, r=3.2, wall=(.68, .67, .64), roof=TILEB), poi('Panino', 'restaurant', 195, S_))
    add(row(S_, 198.8, 209.0, 'MillaMe', P(win=[(4, 1.05, *W1, 2, 2, P(s='sur')), (4, 1.05, *W2, 2, 2, P(s='sur'))], band=[(3.6, .16, LGREY), (9.2, .25, LGREY)], shop=[(.02, .98, *T('toj', 'MillaMe', fr=(.10, .10, .105), fas=(.13, .13, .135), door=.5))], dorm=[(3, 1.15, 1.5, 'flat', WHITE)]), e=9.5, r=3.2, wall=(.42, .43, .43), roof=TILE), poi('MillaMe', 'toj', 204, S_))
    cw, wh = (.70, .58, .39), (.74, .73, .69); csp = dict(fr=(.66, .55, .38), base=.75, top=2.9, fas=(.66, .55, .38), pane=2.9, post=.35)
    wc = lambda n: [(n, 1.15, *W1, 2, 2, P(s='sur', c=wh)), (n, 1.15, *W2, 2, 2, P(s='sur', c=wh))]; bd = [(3.65, .2, (.50, .51, .53)), (9.35, .3, wh)]
    add(house('Perronens Genbrugsbutik', [(350.1, -236.6), (362.5, -214.3), (361.4, -211.0), F(209.0, S_)], [
        P(win=wc(7), band=bd, pil=[([0, .28, .57, .86], .55, 3.8, 9.3, wh)], dorm=[(5, 1.2, 1.6, 'tri', WHITE, P(cheek=TILE))], shop=[(.02, .98, *T('genbrug', None, **csp, door=None))]),
        P(cham=True, win=[(1, 1.2, *W1, 2, 2, P(s='sur', c=wh)), (1, 1.2, *W2, 2, 2, P(s='sur', c=wh))], band=bd, shop=[(.05, .95, *T('genbrug', None, **{**csp, 'pane': 9}, door=None))], text=[(.5, 3.25, 2.7, .36, .2, 'Perronens Genbrugsbutik', '#33473a', '#d9dccf')]),
        P(win=wc(10), band=bd, pil=[([.0, .2, .4, .6, .8, 1], .55, 3.8, 9.3, wh)], dorm=[(6, 1.2, 1.6, 'tri', WHITE, P(cheek=TILE))],
          shop=[(.02, .34, *T('genbrug', 'Perronens Genbrugsbutik', **csp, fg='#33473a', door=.8, tw=5.2)), (.36, .66, *T('optiker', 'Sørens', **csp, fg='#33302a', door=.5)), (.70, .97, *T('neutral', None, **csp, door=.5))])],
        D=10, e=9.7, r=3.6, wall=cw, roof=TILE), poi('Perronens Genbrugsbutik', 'genbrug', 240, S_), poi('Sørens', 'optiker', 227, S_))
    # east of Tvaergade
    mb, mw = (.47, .52, .59), (.60, .63, .67); ms_ = dict(fr=(.55, .56, .58), base=.5, top=2.75, fas=(.50, .53, .58), pane=2.8, post=.2)
    add(house('Matas', [F(266.6, S_), (373.9, -216.3), (371.2, -217.2), (364.7, -229.6)], [
        P(quoin=(.4, 6.6, mw), win=[(4, 1.15, *W1, 2, 2, P(s='sur', c=mw))], band=[(3.55, .2, mw), (6.6, .25, mw)], shop=[(.06, .94, *T('apotek', 'matas', **{**ms_, 'fas': (.02, .10, .42)}, door=.75, tw=2.4))], dorm=[(2, 1.2, 1.5, 'flat', WHITE)]),
        P(cham=True, win=[(1, 1.1, *W1, 2, 2, P(s='sur', c=mw))], band=[(3.55, .2, mw), (6.6, .25, mw)], door=[(.5, .15, 1.2, 2.5, (.22, .10, .045))]),
        P(quoin=(.4, 6.6, mw), win=[(4, 1.15, *W1, 2, 2, P(s='sur', c=mw))], band=[(3.55, .2, mw), (6.6, .25, mw)], shop=[(.06, .94, *T('apotek', 'matas', **{**ms_, 'fas': (.02, .10, .42)}, door=None, tw=2.4))], dorm=[(2, 1.2, 1.5, 'flat', WHITE)])],
        D=9.5, e=6.9, r=3.5, wall=mb, roof=TILE), ('Matas', 'apotek', 'chemist', (373, -214)))
    add(row(S_, 266.6, 278.0, 'Ali Baba House', P(win=[(4, 1.05, *W1, 2, 2)], shop=[(.03, .97, *T('restaurant', 'Ali Baba House', fr=(.68, .68, .66), fas=(.40, .06, .05), door=.5))], gable=[(.5, 4.0, 2.6, 'tri', None, P(trim=WHITE, win=[(1, .6, 1.6, 2, 1)]))]), e=6.7, r=3.4, wall=(.62, .24, .15), roof=TILE), poi('Ali Baba House', 'restaurant', 272, S_))
    add(row(S_, 278.0, 288.5, 'hvidt hus', P(win=[(4, 1.05, *W1, 2, 2, P(s='sur')), (2, 2.4, .8, 2.8, 2, 1)], base=(.5, GREY), door=[(.5, .1, 1.0, 2.4, DARK)], dorm=[(2, 1.2, 1.5, 'tri', WHITE)], band=[(3.6, .16, LGREY)]), e=6.7, r=3.4, wall=(.70, .70, .69), roof=SLATE))
    add(row(S_, 288.5, 304.5, 'okkergult hus', P(win=[(6, 1.05, *W1, 2, 2, P(s='sur')), (6, 1.05, *W2, 2, 2, P(s='sur'))], band=[(3.6, .2, (.76, .62, .38)), (9.2, .28, (.76, .62, .38))], dorm=[(4, 1.2, 1.5, 'tri', WHITE, P(cheek=TILE))], shop=[(.03, .62, *T('genbrug', 'Antikvariat & Kunstgalleri', fr=(.17, .19, .20), door=.5, tw=6)), (.66, .97, *T('neutral', None, fr=(.17, .19, .20), door=.5))]), e=9.5, r=3.5, wall=YEL, roof=TILE), poi('Antikvariat & Kunstgalleri', 'genbrug', 293, S_))
    add(row(S_, 304.7, 318.9, 'grønt hus', P(win=[([.10, .26, .42, .58, .74], 1.05, *W1, 2, 2, P(s='sur')), ([.90], 1.05, *W1, 2, 2, P(s='ped'))], band=[(3.6, .16, (.42, .50, .32)), (6.7, .22, (.42, .50, .32))], dorm=[(5, 1.15, 1.7, 'flat', WHITE, P(cheek=TILE, cap=TILE))], shop=[(.05, .45, *T('neutral', None, fr=(.10, .07, .05), door=.5)), (.55, .95, *T('neutral', None, fr=(.10, .07, .05), door=.5))]), kind='mansard', e=6.9, r=3.4, wall=GRN, roof=TILE))
    y2 = (.70, .50, .20); lat = [(i / 12 * .4 + .01, i / 12 * .4 + .018, 3.35, 4.7, WHITE) for i in range(12)]
    add(house('gult lavt hus med passage', [(445.5, -247.15), (431.3, -240.75)], [P(port=[(.045, .37, 3.1)], portc=WHITE, area=[(.03, .39, 3.4, 4.75, (.35, .27, .13))] + [(.03, .39, 3.4 + i * .33, 3.46 + i * .33, WHITE) for i in range(5)] + [(.03 + i * .045, .036 + i * .045, 3.4, 4.75, WHITE) for i in range(9)],
        win=[([.52, .72, .90], 1.9, 3.75, 4.85, 2, 1)], shop=[(.42, .74, *T('neutral', None, fr=(.62, .16, .11), door=.9, fas=(.66, .66, .64))), (.80, .97, *T('neutral', None, fr=(.62, .16, .11), door=None))], text=[(.21, 3.18, 2.6, .3, .16, 'P  Højbrogade', '#ffffff', '#1d4f9e')])], D=11, e=5.3, r=3.2, wall=y2, roof=TILE))
    gb = (.40, .36, .32)
    add(row(S_, 334.2, 340.6, 'nr. 40', P(win=[(3, 1.05, *W1, 2, 2, P(s='sur')), (3, 1.05, *W2, 2, 2, P(s='sur'))], band=[(3.6, .16, LGREY), (9.2, .22, LGREY)], shop=[(.03, .97, *T('neutral', None, fr=(.70, .70, .68), door=.3))]), e=9.4, r=3.2, wall=gb, roof=TILE))
    add(row(S_, 340.6, 347.5, 'nr. 42', P(win=[(3, 1.05, a, b, 2, 2) for a, b in (W1, W2, (10.1, 11.5))], band=[(3.6, .16, LGREY), (12.1, .25, LGREY)], shop=[(.03, .97, *T('neutral', None, fr=(.13, .13, .135), door=.6))]), e=12.3, r=3.0, wall=(.27, .25, .23), roof=SLATE))
    add(row(S_, 347.5, 361.0, 'hvidgråt hus', P(win=[(5, 1.05, *W1, 2, 2, P(s='sur'))], dorm=[(3, 1.3, 1.6, 'tri', WHITE)], band=[(6.7, .22, WHITE)], shop=[(.03, .97, *T('neutral', None, fr=(.09, .095, .10), door=.5, pane=2.6))]), e=7.0, r=3.6, wall=(.64, .64, .62), roof=TILE))
    add(row(S_, 361.0, 375.5, 'blågråt hus', P(win=[(6, 1.05, *W1, 2, 2, P(s='sur')), (6, 1.05, *W2, 2, 2, P(s='sur')), ([.08, .25, .75, .92], 1.05, 1.1, 2.7, 2, 2, P(s='sur'))], base=(.7, GREY), band=[(3.6, .18, LGREY), (9.2, .25, LGREY)], door=[(.5, .2, 1.3, 2.5, (.05, .08, .12))]), e=9.5, r=3.3, wall=(.36, .43, .50), roof=TILE))
    add(row(S_, 375.5, 382.6, 'gammelt teglhus', P(win=[(3, 1.0, *W1, 2, 2), ([.2, .8], 1.0, 1.1, 2.6, 2, 2)], gable=[(.5, 6.6, 4.0, 'tri', None, P(win=[(1.0, .8, 2.1, 2, 2)]))], door=[(.5, .15, 1.0, 2.2, (.05, .10, .07))]), e=6.8, r=4.2, wall=B(.30, .13, .10), roof=TILEB))
    hm = dict(quoin=(1.0, 6.6, RED), base=(.9, GREY), band=[(3.65, .2, STONE), (6.7, .28, STONE)])
    add(house('home', [(498.8, -289.5), (503.9, -280.5), (503.0, -277.7), F(385.0, S_)], [
        P(**hm, win=[(3, 1.3, 1.3, 2.7, 2, 2, P(s='arch', c=STONE)), (3, 1.15, *W1, 2, 2, P(s='sur', c=STONE))], dorm=[(2, 1.3, 1.6, 'flat', LGREY)]),
        P(cham=True, base=(.9, GREY), band=hm['band'], win=[(1, 1.2, *W1, 2, 2, P(s='sur', c=STONE))], pil=[([0, 1], .5, 0, 3.6, WHITE)], door=[(.5, .3, 1.2, 2.5, (.10, .10, .11))], text=[(.5, 3.32, 1.6, .5, .13, 'home', '#ffffff', '#a01522')]),
        P(**hm, win=[(4, 1.5, 1.3, 2.7, 2, 2, P(s='arch', c=STONE)), (5, 1.15, *W1, 2, 2, P(s='sur', c=STONE))], dorm=[(4, 1.3, 1.6, 'flat', LGREY)])], D=9.5, e=7.0, r=3.8, wall=RED, roof=SLATE), ('home', 'butik', 'estate_agent', (506, -279)))
    return H

def turret(h, c, R, z0, z1, z2, wall, roof, n=4, mid=None, glass=True, knob=False):
    """a small tower (4 sides) or a round one (n sides) with a pointed roof"""
    a0 = math.pi / 4 + .6 if n == 4 else 0; ring = [(c[0] + R * math.cos(a0 + i * 2 * math.pi / n), c[1] + R * math.sin(a0 + i * 2 * math.pi / n)) for i in range(n)]
    for a, b in zip(ring, ring[1:] + ring[:1]):
        f = h.face(a, b); f.rect(0, f.L, z0, z1, wall)
        if mid: f.rect(0, f.L, mid[0], mid[1], mid[2], .04)
        if glass:
            for x in (.28, .72): f.window(f.L * x, z1 - 1.35, z1 - .3, f.L * .32, 2, 2, WHITE, .06)
        A, B = [(c[0] + (p[0] - c[0]) * 1.12, c[1] + (p[1] - c[1]) * 1.12) for p in (a, b)]
        if knob:                                       # rounded cap with a lantern on top
            q = lambda p, k, z: (c[0] + (p[0] - c[0]) * k, c[1] + (p[1] - c[1]) * k, z); L_ = [(1.12, z1), (.98, z1 + (z2 - z1) * .45), (.62, z1 + (z2 - z1) * .8), (.22, z2)]
            for (k, u), (m, v) in zip(L_, L_[1:]): h.slope([q(a, k, u), q(b, k, u), q(b, m, v), q(a, m, v)], roof)
            g = h.face(q(a, .22, 0)[:2], q(b, .22, 0)[:2]); g.rect(0, g.L, z2, z2 + .8, (.30, .24, .16)); h.slope([q(a, .28, z2 + .8), q(b, .28, z2 + .8), (*c, z2 + 1.5), (*c, z2 + 1.5)], roof)
        else: h.slope([(*A, z1), (*B, z1), (*c, z2), (*c, z2)], roof)
def storey(h, ring, z0, z1, wall):
    """a set-back top floor with a band of windows"""
    if not Polygon(ring).exterior.is_ccw: ring = ring[::-1]
    for a, b in zip(ring, ring[1:] + ring[:1]):
        f = h.face(a, b); f.rect(0, f.L, z0, z1, wall); n = int(f.L // 2.6)
        for i in range(n): f.window((i + .5) * f.L / n, z0 + .8, z1 - .5, 1.8, 3, 1, WHITE)
    h.lid(ring, z1, (.13, .13, .135), True)

# ------------------------------------------------------------------ Oestergaagade
# Stations run from Torvet (0) to Lilletorv (152). Pictures: August 2018 (Jan accepted them on 29 December 2026), January 2022 around Keis.
# Shop names: OpenStreetMap, December 2026.
_o1 = _way(25340124); OG = Gade(_o1 if math.dist(_o1[0], (43, -23)) < 6 else _o1[::-1])
E_, V_ = 1, -1                                           # east and west side
def ogrow(sd, a, b, name, seg, **kw):
    q = lambda v: v if isinstance(v, tuple) else OG.F(v, sd)
    a, b = q(a), q(b); return house(name, [a, b] if sd == E_ else [b, a], [seg], **kw)
def oestergaagade():
    F = OG.F; H = []; add = lambda h, *pois: (H.append(h), setattr(h, 'pois', list(pois)))
    poi = lambda n, k, s, side: (n, {'cafe': 'mad', 'restaurant': 'mad', 'apotek': 'apotek', 'genbrug': 'genbrug'}.get(k, 'butik'), k, F(s, side))
    # ---------------------------------------------------------------- east side, north to south
    add(ogrow(E_, (46.9, -9.8), (47.8, -18.4), 'Helsam', P(win=[([.22], 2.0, *W1, 3, 2, P(s='sur')), ([.56, .84], 1.1, *W1, 2, 2, P(s='sur'))], band=[(3.65, .2, WHITE), (6.6, .3, WHITE)], quoin=(3.9, 6.6, WHITE),
        shop=[(.03, .97, *T('apotek', 'Helsam', fr=(.60, .60, .58), base=.45, door=.55, fas=(.62, .20, .09)))], dorm=[([.25], 2.5, 1.7, 'tri', WHITE, P(nx=3)), ([.75], 1.3, 1.6, 'tri', WHITE)]), e=6.9, r=3.8, wall=(.60, .19, .085), roof=SLATE), ('Helsam', 'butik', 'apotek', (47.4, -14)))
    lg = (.62, .63, .65)
    add(ogrow(E_, (47.8, -18.4), (50.9, -34.5), 'Catwalk', P(win=[([.11, .27, .44, .59, .71, .89], 1.15, *W1, 2, 4, P(s='sur', c=WHITE))], band=[(3.65, .2, WHITE), (6.6, .3, WHITE)], base=(.45, GREY), door=[(.09, .1, 1.3, 2.6, (.20, .24, .25))],
        shop=[(.17, .99, *T('toj', 'Catwalk', fr=lg, base=.5, top=2.8, door=.5, fas=lg, fg='#c4161c', awn=(.74, .74, .73), pane=2.3, tw=2.6))], dorm=[([.2, .8], 1.35, 1.6, 'tri', WHITE), ([.45], 1.9, 1.9, 'flat', WHITE)]), e=7.0, r=3.8, wall=lg, roof=TILE), ('Catwalk', 'butik', 'toj', (49.5, -27)))
    add(ogrow(E_, (50.9, -34.5), (53.4, -42.3), 'Matas', P(gf=(3.9, (.075, .08, .09)), win=[(3, 1.6, 4.4, 5.9, 3, 2, P(s='seg', c=STONE, f=(.16, .21, .22)))], band=[(3.9, .2, (.62, .62, .60)), (6.75, .3, B(.24, .08, .06))], dorm=[(3, 1.75, 1.7, 'flat', (.16, .21, .22), P(nx=2, cap=SLATE))],
        shop=[(.03, .97, *T('apotek', 'matas', fr=(.66, .66, .65), base=.5, top=2.75, door=.62, fas=(.075, .08, .09), awn=(.02, .06, .22), fg='#ffffff', bg='#0f2f7a', tw=2.2, sz=3.45))]), kind='mansard', e=7.1, r=3.3, wall=DRED, roof=TILE), ('Matas', 'apotek', 'chemist', (52.3, -38.5)))
    ye = (.66, .50, .26); yp = dict(frame=(.66, .66, .65), band=[(3.6, .16, (.56, .42, .22)), (6.55, .25, (.30, .27, .22))])
    add(house('gult hus med port', [(53.4, -42.3), (56.5, -52.0), (59.7, -59.2)], [
        P(**yp, win=[([.10, .24, .50, .74], 1.0, *W1, 2, 2)], port=[(.40, .775, 3.0)], portc=ye, shop=[(.03, .36, *T('neutral', None, fr=(.68, .68, .66), base=.3, door=.5)), (.815, .99, *T('genbrug', None, fr=(.05, .16, .26), base=.35, door=None, fas=(.70, .70, .69)))], dorm=[([.3, .75], 1.4, 1.7, 'tri', WHITE)]),
        P(**yp, win=[([.18, .36, .74], 1.0, *W1, 2, 2)], shop=[(.02, .97, *T('genbrug', 'Røde Kors Butik', fr=(.05, .16, .26), base=.35, door=.5, fas=(.70, .70, .69), fg='#c4161c', tw=4.4))], dorm=[([.25, .7], 1.4, 1.7, 'tri', WHITE)])],
        e=6.8, r=3.7, wall=ye, roof=TILE, side=(.62, .47, .25)), ('Røde Kors Butik', 'genbrug', 'charity', (57.8, -55.4)))
    yv, gv = (.74, .62, .30), (.40, .41, .42); rl = [(4.05 * i / 9, .035, (.27, .28, .29), .035) for i in range(1, 9)]
    add(ogrow(E_, (61.1, -58.5), (69.5, -70.3), 'De Lolland-Falsterske Venstreblade', P(gf=(4.1, gv), base=(.6, (.28, .29, .30)), win=[([.17, .52, .87], 2.0, .75, 2.65, 4, 2, P(s='arch', c=(.33, .34, .35))), ([.345, .695], .95, 3.05, 3.6, 3, 1, P(c=gv)), (5, 1.15, 4.9, 6.6, 2, 3, P(s='sur', c=(.76, .66, .38))), (5, 1.15, 8.1, 9.6, 2, 3, P(s='sur', c=(.76, .66, .38)))],
        band=[(4.1, .25, (.72, .66, .46)), (4.75, .1, (.72, .66, .46)), (10.2, .35, (.70, .60, .34))] + rl, area=[(.08, .92, 7.05, 7.6, (.76, .76, .73))], door=[(.345, .35, 1.0, 2.2, (.05, .05, .055)), (.695, .35, 1.0, 2.2, (.05, .05, .055))], dorm=[(5, 1.1, 1.3, 'flat', WHITE)],
        text=[(.5, 7.32, 10.8, .42, .05, 'DE LOLLAND-FALSTERSKE VENSTREBLADE', '#7d7a70', '#e4e4de'), (.17, 2.95, 1.5, .28, .1, 'Blog and Shop', '#ffffff', '#2b2c2e')]), e=10.5, r=3.2, wall=yv, roof=TILEB), ('Blog and Shop', 'butik', 'toj', (65, -64)))
    nw, nc = (.66, .65, .61), (.72, .71, .68)            # stood behind scaffolding in the pictures: a white plastered house of four storeys, details guessed
    add(ogrow(E_, (69.5, -70.3), 78.7, 'Normal', P(win=[(8, 1.1, a, b, 2, 3, P(s='sur', c=nc)) for a, b in ((4.5, 6.2), (7.4, 9.0), (10.2, 11.6))], band=[(3.7, .22, nc), (12.2, .35, nc)], quoin=(3.9, 12.2, nc), door=[(.70, .02, 2.4, 2.4, (.13, .11, .09))],
        shop=[(.03, .60, *T('gave', 'NORMAL', fr=(.30, .31, .31), base=.3, door=.5, fas=(.02, .20, .19), pane=2.7, tw=3.0)), (.79, .98, *T('gave', None, fr=(.30, .31, .31), base=.3, door=None))], dorm=[(4, 1.2, 1.4, 'flat', WHITE)]), e=12.5, r=3.2, wall=nw, roof=TILE), poi('Normal', 'gave', 66, E_))
    add(ogrow(E_, 78.7, 85.3, 'teglhus med karnap', P(win=[([.76], 1.9, *W1, 3, 2, P(s='sur', c=STONE)), ([.76], 1.9, *W2, 3, 2, P(s='sur', c=STONE))], bay=[(.32, 2.6, 3.9, 9.4, RED, P(d=.9, fl=[4.5, 7.3], h=1.6, cap=2.2, top=TILE))], band=[(3.55, .2, STONE), (9.3, .3, B(.30, .10, .07))], dorm=[([.76], 1.5, 1.5, 'flat', WHITE)],
        shop=[(.03, .97, *T('toj', None, fr=(.05, .05, .052), base=.3, door=.5, awn=(.02, .15, .11), fas=ORED[:3]))]), e=9.6, r=3.4, wall=RED, roof=TILE))
    cc = (.52, .52, .51)
    add(ogrow(E_, 85.3, 92.3, 'glashus', P(frame=(.60, .61, .62), pil=[([0, 1], .55, 0, 8.6, cc), ([.5], .5, 0, 8.3, (.62, .62, .64))], win=[([.27], 2.6, 3.7, 8.2, 4, 5, P(c=cc)), ([.74], 2.6, 4.4, 8.2, 4, 4, P(c=cc))], band=[(8.4, .5, cc, .3), (3.35, .55, (.72, .72, .71), .25)],
        shop=[(.08, .47, *T('toj', None, fr=(.60, .61, .62), base=.15, top=3.1, door=None, pane=1.3)), (.53, .92, *T('toj', None, fr=(.60, .61, .62), base=.15, top=3.1, door=.5))], text=[(.5, 3.62, 2.6, .42, .4, 'MetteF', '#1c1f22', '#d8d8d6')]), kind='flat', e=9.0, wall=cc), poi('MetteF', 'toj', 90, E_))
    wc = (.76, .76, .75); bk = (.045, .045, .05)
    add(ogrow(E_, 92.3, 98.8, 'huset med søjlerne', P(area=[(.04, .96, 4.6, 6.4, (.60, .60, .58))], pil=[([.05, .23, .41, .59, .77, .95], .24, 4.6, 6.4, wc)], band=[(4.2, .4, bk, .3), (6.4, .55, bk, .3), (7.25, .1, bk, .25)], win=[(5, .55, 6.98, 7.22, 5, 1, P(c=bk, f=wc))],
        shop=[(.02, .98, *T('toj', None, fr=bk, base=.3, door=.5, fas=(.74, .74, .73), awn=(.03, .03, .032)))], text=[(.5, 6.68, 1.3, .3, .34, 'MCMXV', '#b9a064', '#0c0c0d')]), kind='flat', e=7.4, wall=bk))
    add(ogrow(E_, 98.8, 108.4, 'Unik', P(win=[(4, 1.15, 4.4, 6.0, 2, 2, P(s='sur', c=wc)), (4, 1.15, 7.3, 8.7, 2, 2, P(s='sur', c=wc))], band=[(3.75, .3, wc), (6.75, .2, wc), (9.2, .35, wc)], shop=[(.02, .98, *T('sko', 'UNIK', fr=(.05, .06, .06), base=.25, door=.55, fas=(.04, .04, .042), pane=2.5, tw=1.6))]), e=9.6, r=3.2, wall=ORED, roof=TILEB), poi('Unik', 'sko', 103.5, E_))
    tb = (.17, .22, .25)
    add(ogrow(E_, 108.4, (110.8, -117.3), 'Norlys', P(gf=(3.8, tb), win=[([.16, .45], 1.25, 4.4, 5.9, 2, 4), ([.79], 2.4, 4.4, 5.9, 4, 4), ([.16, .45], 1.25, 7.3, 8.7, 2, 4), ([.79], 2.4, 7.3, 8.7, 4, 4)], band=[(3.75, .14, tb), (9.2, .3, B(.24, .08, .06))],
        shop=[(.03, .97, *T('mobil', 'Norlys', fr=tb, base=.35, door=.82, fas=tb, tw=2.2, pane=2.8))]), e=9.5, r=3.2, wall=RED, roof=TILEB), poi('Norlys', 'mobil', 113, E_))
    bb = (.055, .085, .13)
    add(ogrow(E_, (110.8, -117.3), (115.0, -123.2), 'mørkeblåt hus', P(frame=(.36, .40, .44), win=[([.14, .36, .59], .95, 4.5, 5.7, 2, 2, P(c=bb)), ([.86], 1.5, 4.5, 5.7, 3, 2, P(c=bb))], band=[(4.15, .15, (.09, .12, .17)), (6.0, .2, bb)], shop=[(.04, .96, *T('neutral', None, fr=(.10, .11, .125), base=.35, door=.08, fas=bb, pane=3.0))]), e=6.2, r=3.3, wall=bb, roof=TILE))
    sg = (.06, .065, .072)
    add(ogrow(E_, (115.0, -123.2), (119.6, -127.7), 'lav sort butik', P(shop=[(.02, .98, *T('neutral', None, fr=(.05, .05, .055), base=.45, door=.2, pane=2.4))], pil=[(20, .05, 3.0, 4.5, (.10, .105, .115))], dorm=[]), kind='flat', e=4.6, wall=sg))
    hw, ht = (.74, .74, .73), (.20, .21, .24); po = lambda *x: [(list(x), .26, 3.75, 6.6, ht)]
    kq = lambda **k: T('toj', k.pop('sign', None), **{**dict(fr=(.09, .095, .10), base=.3, door=None, fas=hw, pane=2.4), **k}); fb = [(3.6, .16, ht), (6.55, .28, ht)]
    c = house('hjørnehuset med tårnet', [(119.6, -127.7), (124.8, -133.9), (127.3, -135.8), (134.3, -139.1), (138.55, -140.1)], [
        P(win=[([.17, .47, .77], 1.05, 4.2, 5.7, 2, 2, P(s='sur', c=ht))], pil=po(.02, .32, .62, .94), band=fb, shop=[(.04, .97, *kq())], dorm=[([.5], 1.2, 1.5, 'tri', (.13, .09, .075))]),
        P(win=[([.5], 1.05, 4.2, 5.7, 2, 2, P(s='ped', c=ht))], pil=po(.05, .95), band=fb, shop=[(.05, .95, *kq())]),
        P(win=[([.18, .5, .82], 1.1, 4.2, 5.7, 2, 2, P(s='sur', c=ht))], pil=po(.03, .97), band=fb, shop=[(.03, .97, *kq(sign='Kings & Queens', fg='#14161a', door=.45, tw=4.4))], dorm=[([.45], 1.3, 1.7, 'tri', (.13, .09, .075))]),
        P(win=[([.28, .74], 1.0, 4.2, 5.6, 2, 2, P(s='arch', c=ht))], band=fb, shop=[(.03, .97, *kq())], dorm=[([.3, .75], 1.2, 1.5, 'seg', (.13, .09, .075))])], D=7.5, e=6.9, r=3.2, wall=hw, roof=SLATE)
    turret(c, (126.9, -132.4), 1.35, 7.4, 10.2, 13.6, (.13, .09, .075), SLATE); add(c, ('Kings Queens', 'butik', 'toj', (130.8, -137)))
    # ---------------------------------------------------------------- west side, north to south (left = south when you look at the house)
    aw = (.64, .64, .67); rd = (.50, .035, .03); ab = lambda n, **k: P(win=[(n, 1.95, a, b, 4, 2, P(c=aw)) for a, b in ((4.6, 6.3), (7.8, 9.0), (10.8, 12.0))], band=[(12.95, .2, (.50, .50, .52))], base=(.4, (.05, .05, .055)), **k)
    fr = dict(fr=(.62, .62, .64), base=.45, top=2.55, fas=rd, post=.35, pane=3.0)
    c = house('Bog & idé', [(44.7, -51.2), (37.1, -26.6), (23.9, -28.0)], [
        ab(9, shop=[(.13, .97, *T('gave', 'Bog & idé', **fr, door=.17, tw=2.8))], door=[(.06, .1, 1.6, 2.5, (.10, .11, .12))]), ab(4, shop=[(.05, .95, *T('gave', 'Bog & idé', **fr, door=.5, tw=2.8))])], kind='flat', D=11, e=13.2, wall=aw)
    storey(c, [(43.1, -49.6), (36.5, -28.6), (25.9, -29.6), (24.9, -37.0), (30.4, -36.6), (35.9, -51.8)], 13.1, 15.8, (.12, .125, .135)); add(c, ('Bog & idé', 'butik', 'gave', (41, -39)))
    tk, pr = (.04, .04, .043), (.62, .50, .36)
    c = house('Nykøbing F. Teater', [(45.8, -69.0), (51.9, -64.4), (50.6, -62.2), (44.7, -51.2)], [
        P(wall=(.60, .60, .59), win=[([.55], 1.0, 4.4, 5.6, 1, 2), ([.55], 1.0, 7.0, 8.2, 1, 2)]), P(cham=True),
        P(win=[([.62], 6.6, 3.95, 6.3, 7, 1, P(c=tk, f=DARK))], area=[(.02, .98, 2.95, 3.5, pr)], band=[(3.55, .3, tk, 1.5)],
          shop=[(.22, .97, *T('restaurant', None, fr=(.05, .05, .055), base=.1, top=2.75, door=.5, pane=2.4))], text=[(.55, 3.22, 5.4, .42, .06, 'NYKØBING F. TEATER', '#5a1712', '#d9c39a')])], kind='flat', D=9, e=8.8, wall=tk)
    f = c.face((50.6, -62.2), (44.7, -51.2))
    for z in (4.05, 4.3, 4.55, 4.8): f.box(.1, f.L - .1, z, z + .045, (.32, .32, .33), 1.46, 1.41)
    for i in range(9): x = .1 + i * (f.L - .25) / 8; f.box(x, x + .05, 3.85, 4.8, (.32, .32, .33), 1.46, 1.41)
    turret(c, (49.6, -64.2), 2.35, 0, 8.6, 11.0, tk, (.24, .085, .055), n=12, mid=(5.0, 8.3, (.66, .52, .42)), glass=False, knob=True); add(c, ('Nykøbing F Teater', 'butik', 'neutral', (48.5, -58.5)))
    gl = (.13, .14, .15); gw = dict(frame=(.10, .105, .11)); al = (.62, .61, .59)
    ga = [(0, 1, 3.35, 3.75, (.05, .05, .055)), (0, 1, 6.15, 6.65, al)]; gwin = lambda n: [(n, 1.35, 3.95, 6.05, 1, 3, P(c=gl)), (n, 1.35, 6.8, 8.7, 1, 3, P(c=gl))]
    th = lambda **k: T('optiker', 'THIELE', **{**dict(fr=(.20, .21, .22), base=.2, top=2.9, fas=(.05, .05, .055), tw=1.9, pane=2.2), **k})
    add(house('Thiele', [F(51.0, V_), (56.3, -67.8), (48.6, -72.8)], [P(**gw, area=ga, win=gwin(4), shop=[(.03, .97, *th(door=.35))], band=[(8.95, .5, al)]), P(**gw, area=ga, win=gwin(6), shop=[(.03, .97, *th(door=None))], band=[(8.95, .5, al)])], kind='flat', D=5.6, e=9.4, wall=gl), poi('Thiele', 'optiker', 48, V_))
    cr = (.62, .57, .46); nv = B(.045, .05, .065)
    add(ogrow(V_, 51.0, 55.3, 'sort teglhus', P(gf=(3.9, (.68, .67, .65)), win=[(2, 1.05, 4.5, 6.0, 2, 2, P(s='seg', c=cr))], pil=[([0, 1], .38, 4.2, 6.9, cr)], band=[(3.9, .3, cr), (6.7, .45, cr)], dorm=[(2, 1.25, 1.6, 'seg', (.08, .085, .09))],
        shop=[(.05, .95, *T('neutral', None, fr=(.66, .65, .63), base=.3, door=.5, fas=(.68, .67, .65)))]), kind='mansard', e=7.2, r=3.2, wall=nv, roof=SLATE))
    add(ogrow(V_, 55.3, 61.8, 'Steen Andersen', P(win=[([.27, .73], 1.9, 4.5, 5.7, 3, 2, P(s='seg', c=STONE))], band=[(3.95, .25, STONE), (6.65, .5, STONE)], pil=[(15, .16, 6.3, 6.65, STONE)], dorm=[(3, 1.0, 1.2, 'seg', WHITE)],
        shop=[(.02, .98, *T('smykker', 'STEEN ANDERSEN', fr=(.045, .042, .04), base=.55, door=.5, fas=(.05, .043, .04), fg='#b9b2a2', tw=4.6))]), kind='mansard', e=7.2, r=3.2, wall=BROWN, roof=SLATE), poi('Steen Andersen', 'smykker', 58.5, V_))
    gg = (.33, .345, .35); mn = (.30, .52, .44); ws = [.075, .175, .32, .43, .56, .67, .82, .925]
    add(ogrow(V_, 61.8, 77.6, 'Louis Nielsen', P(gf=(3.75, gg), quoin=(4.0, 9.2, B(.20, .065, .045)), win=[(ws, 1.1, 4.3, 5.9, 2, 3), (ws, 1.1, 7.1, 8.4, 2, 3)], band=[(3.7, .16, (.42, .43, .43)), (9.1, .4, B(.22, .07, .05))], dorm=[(5, 1.0, 1.0, 'seg', SLATE)], door=[(.07, .05, 1.8, 2.5, (.16, .04, .03))],
        shop=[(.15, .29, *T('optiker', None, fr=gg, base=.3, door=None)), (.31, .98, *T('optiker', 'Louis Nielsen', fr=(.24, .24, .245), base=.3, door=.38, fas=mn, bg='#0f5a3c', tw=2.6, pane=2.4))]), e=9.5, r=3.6, wall=DRED, roof=TILE), poi('Louis Nielsen', 'optiker', 69, V_))
    dg = (.26, .27, .275)
    add(ogrow(V_, 77.6, 82.8, 'gråt hus', P(win=[(3, .95, 4.3, 5.9, 2, 2)], band=[(3.65, .14, (.36, .37, .375)), (6.4, .35, (.36, .37, .375))], shop=[(.05, .95, *T('toj', 'Solo', fr=(.10, .10, .105), base=.3, door=.5, fas=dg, awn=(.55, .55, .54), tw=1.4))]), e=6.8, r=3.3, wall=dg, roof=TILE), poi('Solo', 'toj', 80, V_))
    pw, ow = (.70, .66, .58), P(s='sur', c=(.72, .69, .62)); st = lambda *z: [(v, .12, (.70, .66, .58), .035) for v in z]; bn = [(3.55, .3, (.70, .66, .58))]
    add(ogrow(V_, 82.8, 88.9, 'stribet teglhus syd', P(gf=(3.6, pw), win=[(2, 1.35, 4.2, 5.8, 2, 2, ow)], band=bn + st(4.6, 5.5) + [(6.3, .22, pw)], shop=[(.08, .92, *T('toj', None, fr=(.70, .69, .66), base=.15, door=.5, fas=pw, pane=1.2))], dorm=[([.4], 1.9, 1.6, 'tri', WHITE, P(nx=3))]), e=6.7, r=3.5, wall=RED, roof=SLATE))
    add(ogrow(V_, 88.9, 96.7, 'stribet teglhus', P(gf=(3.6, pw), win=[(3, 1.2, 4.2, 5.8, 2, 2, ow)], band=bn + st(4.6, 5.5) + [(6.3, .22, pw)], shop=[(.03, .97, *T('toj', 'Tippy', fr=(.17, .165, .16), base=.2, door=.4, fas=pw, fg='#23262a', awn=(.03, .03, .032), tw=1.7))], dorm=[(2, 1.2, 1.4, 'tri', (.10, .105, .11))]), e=6.7, r=3.5, wall=RED, roof=SLATE), poi('Tippy', 'toj', 93, V_))
    add(ogrow(V_, 96.7, 101.6, 'stribet teglhus, højt', P(gf=(3.6, gg), win=[(2, 1.15, 4.2, 5.8, 2, 2, ow), (2, 1.15, 7.0, 8.4, 2, 2, ow)], band=bn + st(4.6, 5.5, 7.4, 8.2) + [(9.0, .3, pw)], shop=[(.04, .96, *T('mobil', 'PC Fone', fr=(.16, .17, .175), base=.4, door=.2, fas=gg, tw=2.2))], dorm=[([.5], 2.4, 1.6, 'flat', SLATE, P(nx=3))]), e=9.4, r=3.4, wall=RED, roof=SLATE), poi('PC Fone', 'mobil', 99, V_))
    kg = (.60, .63, .63)
    add(ogrow(V_, 101.6, (108.9, -128.8), 'Keis og Synoptik', P(gf=(3.9, kg), base=(.4, (.24, .27, .31)), win=[(10, 1.3, 4.6, 6.2, 3, 4), (10, 1.3, 7.4, 8.8, 3, 4)], band=[(3.9, .28, (.68, .70, .70)), (9.6, .35, (.60, .59, .56))] + [(v, .035, (.48, .51, .51), .035) for v in (3.1, 3.5)], dorm=[(6, 1.3, 1.5, 'seg', (.12, .125, .13))],
        shop=[(.04, .17, *T('smykker', None, fr=(.05, .055, .07), base=.45, top=2.7, door=None)), (.20, .28, *T('smykker', None, fr=(.05, .055, .07), base=.1, top=2.7, door=.5)), (.31, .46, *T('smykker', None, fr=(.05, .055, .07), base=.45, top=2.7, door=None)), (.52, .62, *T('optiker', None, fr=(.045, .045, .055), base=.2, top=2.8, door=None)), (.67, .96, *T('optiker', None, fr=(.045, .045, .055), base=.2, top=2.8, door=.5))],
        text=[(.24, 3.28, 2.4, .55, .1, 'KEIS', '#14161b', '#c9d0d1'), (.80, 3.3, 3.0, .55, .12, 'synoptik', '#ffffff', '#101014')]), e=9.9, r=3.6, wall=DRED, roof=SLATE), poi('Keis', 'smykker', 119, V_), poi('Synoptik', 'optiker', 107, V_))
    add(ogrow(V_, (108.9, -128.8), 130.9, "gult hus", P(gf=(3.75, gg), frame=(.13, .19, .21), win=[(3, .9, 4.2, 5.5, 2, 2, P(c=YBRICK))], shop=[(.05, .95, *T('toj', None, fr=(.62, .62, .61), base=.2, door=.55, fas=gg))]), e=5.9, r=3.2, wall=B(.60, .42, .15), roof=TILEB, side=RED[:3]))
    mz, wz = (.24, .255, .28), (.07, .075, .085); rib = lambda n: [(n, .07, a, b, (.17, .18, .20)) for a, b in ((3.6, 5.2), (6.7, 7.9), (9.4, 10.6))] + [(n * 2, .09, a, b, wz) for a, b in ((5.2, 6.7), (7.9, 9.4))]
    dn = lambda n, sh: P(area=[(0, 1, 3.5, 5.2, mz), (0, 1, 6.7, 7.9, mz), (0, 1, 9.4, 10.6, mz)], win=[(n, 1.28, 5.25, 6.65, 2, 1, P(c=wz, f=wz)), (n, 1.28, 7.95, 9.35, 2, 1, P(c=wz, f=wz))], pil=rib(n), shop=sh)
    dk = dict(fr=(.05, .055, .065), base=.2, top=2.85, pane=2.8, fas=(.05, .055, .065))
    add(house('Din Tøjmand', [(117.4, -164.0), (123.9, -148.1), F(130.9, V_)], [dn(12, [(.03, .97, *T('toj', None, **dk, door=None))]), dn(14, [(.01, .30, *T('toj', None, **dk, door=.4)), (.31, .99, *T('toj', 'DIN TØJMAND', **dk, door=None, tw=3.6))])], kind='flat', D=11, e=10.7, wall=wz), poi('Din Tøjmand', 'toj', 140, V_))
    return H

# ------------------------------------------------------------------ Hollands Gaard
# The square by the water tower and its lane to Langgade. Pictures: September 2025. The mapped block outlines fit the real corners here, so the houses stand on them.
def wedge(name, a, b, D, zl, zr, sp, wall, roof=(.13, .13, .135), side=None):
    """a house whose top slants along the front: zl high at the left end, zr at the right"""
    lo = min(zl, zr); h = house(name, [a, b], [sp], kind='flat', D=D, e=lo, wall=wall, side=side); f = h.face(a, b); L = f.L; w = side or wall
    A, B_, C, D_ = f.p(0, 0)[:2], f.p(L, 0)[:2], f.p(L, 0, -D)[:2], f.p(0, 0, -D)[:2]; bk = h.face(C, D_)
    f.poly([(0, lo), (L, lo), (0, zl)] if zl > zr else [(0, lo), (L, lo), (L, zr)], wall); bk.poly([(0, lo), (L, lo), (L, zl)] if zl > zr else [(0, lo), (L, lo), (0, zr)], w)
    g = h.face(D_, A) if zl > zr else h.face(B_, C); g.rect(0, g.L, lo, max(zl, zr), w)
    h.slope([(*A, zl + .03), (*B_, zr + .03), (*C, zr + .03), (*D_, zl + .03)], roof); return h
def hollandsgaard():
    H = []; add = lambda h, *pois: (H.append(h), setattr(h, 'pois', list(pois)))
    bk, wh, off = (.045, .045, .05), (.72, .72, .70), (.66, .64, .59)
    # -------- north side of the lane and the square
    y1, y2 = (.68, .43, .13), (.60, .37, .08)
    nt = dict(fr=(.05, .05, .055), base=.35, top=3.0, fas=(.05, .05, .055), pane=2.6, awn=None); sw = lambda z, h: ([.14, .38, .62, .86], 1.3, z, z + h, 1, 1, P(s='sur', c=WHITE, f=WHITE))
    c = house('nettoline mod Langgade', [(-16.2, -114.3), (-14.9, -123.3)], [P(win=[sw(5.1, 2.0), sw(8.4, 1.8)], band=[(7.7, .16, WHITE), (10.7, .3, WHITE)], area=[(0, 1, 3.3, 4.6, (.05, .05, .055))], shop=[(.09, .93, *T('kokken', None, **nt, door=.22))], text=[(.55, 4.05, 3.6, .7, .06, 'nettoline', '#ffffff', '#0e0e0f'), (.55, 3.5, 2.6, .28, .06, 'Det personlige køkken', '#d8d8d6', '#0e0e0f')], dorm=[(2, 1.5, 1.6, 'tri', y1)])], D=7.4, e=11.0, r=3.8, wall=y1, roof=TILE, side=wh)
    f = c.face((-14.9, -123.3), (-7.6, -122.85)); f.poly([(0, 0), (f.L, 0), (f.L, 3.8), (2.0, 6.2), (0, 6.2)], y2, .04); f.rect(0, f.L, 0, .35, bk, .06); add(c, ('nettoline', 'butik', 'neutral', (-14.5, -119)))
    ol = (.70, .69, .66)
    add(house('Din Ølhandler', [(-17.0, -104.2), (-16.2, -114.3)], [P(gf=(3.9, (.66, .65, .62)), win=[([.19, .43, .65, .87], 1.15, 4.8, 6.3, 3, 2, P(s='sur', c=ol)), ([.41, .64, .88], 1.1, 1.0, 2.75, 2, 3, P(s='arch', c=ol))], door=[(.15, .3, 1.35, 2.4, (.10, .11, .12))], band=[(3.9, .2, ol), (6.95, .45, ol, .2)] + [(v, .03, (.50, .49, .47), .035) for v in (.8, 1.4, 2.0, 2.6, 3.2)],
        text=[(.53, 3.55, 2.3, .42, .1, 'DIN ØLHANDLER', '#d9cfae', '#1d1c1a')])], D=8.5, e=7.4, r=3.2, wall=(.64, .63, .61), roof=TILE), ('Din Ølhandler', 'butik', 'alcohol', (-15.5, -108)))
    add(house('okkergul opgang', [(-7.6, -122.85), (-3.9, -122.6)], [P(gf=(3.1, y2), win=[([.42], 1.35, a, a + 1.75, 2, 2) for a in (4.3, 7.4)], door=[(.42, .05, 1.0, 2.2, bk)], band=[(4.1, .1, y2)])], D=9.5, e=10.4, r=2.4, wall=y1, roof=TILE))
    sh = dict(fr=(.05, .05, .055), base=.45, top=2.6, fas=(.05, .05, .055), pane=2.6)
    c = house('nettoline', [(-3.9, -122.6), (14.0, -121.0)], [P(win=[([.12, .38, .62, .86], 1.3, 4.2, 5.4, 2, 1)], area=[(0, 1, 0, 3.75, (.05, .05, .055))], shop=[(.02, .62, *T('kokken', 'KØKKEN', **sh, door=.12, tw=2.2)), (.66, .98, *T('kokken', None, **sh, door=None))])], D=8.4, e=6.1, r=3.5, wall=wh, roof=TILE)
    f = c.face((14.0, -121.0), (14.0 - .75, -121.0 + 8.36)); f.rect(0, f.L, 0, 3.75, (.05, .05, .055), .06)
    for i in range(28): f.rect(.12 + i * .3, .15 + i * .3, 0, 3.0, (.10, .10, .105), .08)
    f.box(-.1, f.L, 3.0, 3.85, (.055, .055, .06), .16); f.window(6.1, 1.0, 2.35, .95, 1, 1, WHITE, .1, .1); f.window(3.9, 7.1, 8.3, .7, 1, 2, WHITE); f.window(6.0, 4.75, 5.3, .8, 1, 1, WHITE); f.label(4.6, 3.45, 3.0, .55, .2, 'nettoline', '#ffffff', '#0e0e0f')
    c.extra = []
    for a, b in (((13.2, -110.4), (12.6, -107.6)), ((11.6, -105.6), (11.9, -100.8))):    # brick garden walls with a gap
        g = c.face(a, b); g.box(0, g.L, 0, 2.2, (.36, .13, .085), .15, -.15); g.box(-.03, g.L + .03, 2.2, 2.32, (.24, .085, .055), .2, -.2); q = c.face(b, a); q.rect(0, q.L, 0, 2.2, (.36, .13, .085), .16); c.extra.append(Polygon([g.p(0, 0, .15)[:2], g.p(g.L, 0, .15)[:2], g.p(g.L, 0, -.15)[:2], g.p(0, 0, -.15)[:2]]))
    add(c)
    add(wedge('hvidt gårdhus', (-1.0, -112.9), (-1.0, -103.2), 8, 5.0, 7.6, P(), wh, TILE))
    con, gls = (.50, .50, .49), (.60, .61, .61); rows = [([(i + .5) / 13 for i in range(13)], 1.1, a, a + 1.75, 1, 2, P(c=con, f=DARK)) for a in (5.0, 7.9, 10.6)]; ribs = [([i / 26 for i in range(27)], .22, 4.7, 12.5, gls)]
    gwin = lambda n: P(win=[([(i + .5) / n for i in range(n)], 1.1, a, a + 1.75, 1, 2, P(c=con, f=DARK)) for a in (5.0, 7.9, 10.6)], pil=[([i / (2 * n) for i in range(2 * n + 1)], .22, 4.7, 12.5, gls)], band=[(12.4, .5, wh), (7.1, .35, gls), (10.0, .35, gls)])
    # the facade to Langgade stood behind scaffolding in the pictures: guessed from the side that faces the square
    add(house('Danske Bank, høj del', [(-16.6, -79.0), (-14.4, -103.9), (-1.5, -102.2), (-1.5, -80.0)], [{**gwin(16), 'shop': [(.03, .97, *T('bank', None, fr=(.30, .31, .32), base=.6, top=3.0, pane=2.9, fas=gls, door=.55))], 'text': [(.5, 3.4, 4.0, .5, .2, 'Danske Bank', '#ffffff', '#0b2f45')]}, P(), gwin(13)], kind='flat', D=6.3, e=12.9, wall=wh), ('Danske Bank', 'bank', 'bank', (-14, -92)))
    fb = dict(fr=(.62, .63, .63), base=.75, top=3.0, pane=2.9, fas=wh)
    c = house('Danske Bank', [(-1.5, -96.7), (25.5, -93.8), (25.1, -79.7)], [P(shop=[(.30, .985, *T('bank', None, **fb, door=.93))], band=[(4.2, .35, (.76, .76, .75), .25)], text=[(.72, 3.4, 4.2, .5, .2, 'Danske Bank', '#ffffff', '#0b2f45')]), P(shop=[(.03, .97, *T('bank', None, **fb, door=None))], band=[(4.2, .35, (.76, .76, .75), .25)])], kind='flat', D=12, e=4.5, wall=wh); add(c, ('Danske Bank', 'bank', 'bank', (18, -92)))
    storey(c, [(3.0, -91.5), (15.0, -90.2), (14.4, -84.4), (2.4, -85.6)], 4.4, 6.6, wh)
    # -------- the back of the theatre with its drum and outside stair, and the backs of the shops in Oestergaagade
    c = house('Teatrets bagside', [(24.0, -72.6), (37.3, -71.3), (45.7, -69.0)], [P(band=[(6.7, .12, (.40, .41, .41))], shop=[(.60, .86, *T('restaurant', None, fr=(.16, .16, .165), base=.7, top=2.2, door=None))]), P()], kind='flat', D=8.0, e=14.3, wall=wh)
    turret(c, (40.2, -71.0), 2.9, 0, 12.9, 13.1, wh, (.16, .16, .165), n=16, glass=False)
    f = c.face((24.0, -72.6), (37.3, -71.3))
    for i in range(14): f.box(1.6 + i * .42, 2.04 + i * .42, 3.1 - i * .22 - .12, 3.1 - i * .22, (.42, .42, .42), 1.25, .05); f.rect(1.6 + i * .42, 1.64 + i * .42, 3.1 - i * .22, 4.1 - i * .22, (.45, .46, .47), 1.25)
    add(c)
    dk = (.14, .15, .165)
    add(house('Thiele, bagsiden', [(41.5, -77.4), (43.8, -82.9)], [P(area=[(.03, .97, 3.6, 5.0, wh)], win=[(4, 1.3, 5.0, 6.35, 1, 1, P(c=DARK, f=DARK))], band=[(3.2, .15, DARK)], shop=[(.02, .98, *T('optiker', 'THIELE', fr=dk, base=.2, top=2.4, door=.45, fas=dk, tw=1.7))])], kind='flat', D=5.2, e=8.8, wall=(.55, .57, .59)))
    add(house('Profil Optik, bagsiden', [(43.8, -82.9), (46.3, -86.8)], [P(door=[(.30, .1, 1.0, 2.2, (.45, .46, .48))], area=[(.52, .95, 1.6, 2.4, (.62, .16, .06))], text=[(.6, 3.3, 2.7, .5, .06, 'PROFIL OPTIK', '#c8371c', '#c9cfd8')])], kind='flat', D=6, e=4.8, wall=(.60, .63, .68)))
    pl = (.47, .47, .46)
    c = house('gråt baghus med altan', [(50.2, -84.4), (52.1, -86.9), (54.2, -85.2)], [P(win=[([.35], .95, 9.2, 10.4, 1, 1), ([.5], .9, 5.0, 6.9, 1, 1)]), P(win=[([.5], .8, a, a + 1.5, 2, 2) for a in (2.6, 5.4)])], kind='mansard', D=4.4, e=8.2, r=3.0, wall=pl, roof=TILE)
    f = c.face((50.2, -84.4), (52.1, -86.9)); f.box(.2, f.L, 4.6, 4.75, LGREY, 1.2, 0)
    for i in range(16): f.box(.2 + i * .19, .23 + i * .19, 4.75, 5.7, WHITE, 1.2, 1.16)
    f.box(.2, f.L, 5.68, 5.74, WHITE, 1.22, 1.15); f.box(1.6, 1.7, 0, 4.6, WHITE, 1.15, 1.05); add(c)
    nb = (.035, .045, .065)
    c = house('Louis Nielsen, bagsiden', [(49.7, -93.7), (51.0, -97.1), (59.0, -94.1)], [P(wall=nb, band=[(3.05, .1, (.09, .10, .13)), (5.35, .16, (.10, .11, .14), .3)], shop=[(.05, .95, *T('optiker', None, fr=nb, base=.35, top=2.75, door=.5, pane=1.3))], text=[(.5, 3.95, 1.75, .55, .06, 'Louis Nielsen', '#ffffff', '#1f9a3a')]), P(door=[(.25, .3, 1.1, 2.3, (.30, .30, .30))])], kind='flat', D=3.5, e=6.3, wall=B(.40, .32, .22)); add(c, ('Louis Nielsen', 'optiker', 'optiker', (52, -94.5)))
    add(wedge('høj grå gavl', (57.5, -88.0), (60.7, -91.0), 6, 16.8, 13.3, P(win=[([.85], .9, 7.2, 8.9, 1, 1, P(c=pl))]), (.36, .36, .36), TILE, side=(.40, .33, .24)))
    # -------- east side
    be = (.62, .56, .45)
    add(wedge('høj brandmur', (58.7, -104.4), (60.0, -107.7), 9.5, 10.5, 15.6, P(), be, TILE, side=(.70, .68, .63)))
    add(house('beige sidehus', [(60.0, -107.7), (62.3, -113.5)], [P(win=[([.18, .46, .78], .95, 3.7, 5.1, 2, 2), ([.18, .46], .95, .9, 2.3, 2, 2)], door=[(.80, .05, .95, 2.2, (.66, .66, .64))], band=[(5.9, .2, (.20, .20, .2))])], kind='flat', D=5, e=6.2, wall=be, side=(.70, .68, .63)))
    add(house('lavt hus med rødt tag', [(63.8, -112.9), (65.7, -117.3), (72.4, -114.8)], [P(), P(win=[([.62, .78], .6, 3.0, 3.9, 1, 1)])], D=6.6, e=3.7, r=3.4, wall=B(.62, .52, .36), roof=(.48, .13, .06), side=(.68, .66, .62)))
    ic = (.66, .61, .50)
    c = house('Isbar', [(61.6, -115.7), (63.7, -119.6)], [P(shop=[(.02, .98, *T('slik', None, fr=ic, base=.25, top=2.35, door=.45, pane=1.2, fas=ic))], gable=[(.5, 4.2, .75, 'round', ic, P(z=2.9))], text=[(.5, 2.98, 2.2, .5, .14, 'Isbar', '#7a4a2a', '#e6dcc4')])], kind='flat', D=2.4, e=2.95, wall=ic)
    for a, b in (((61.6 + 2.11, -115.7 + 1.14), (61.6, -115.7)), ((63.7, -119.6), (63.7 + 2.11, -119.6 + 1.14))): g = c.face(a, b); g.window(g.L / 2, .35, 2.4, g.L - .3, 2, 1, ic)
    add(c, ('Jørgen Lydolphs Isbar', 'mad', 'ice_cream', (63, -117.5)))
    ok = (.47, .26, .05)
    add(wedge('okkergult baghus', (72.6, -114.7), (74.7, -119.3), 8, 10.2, 7.8, P(win=[([.28], .85, 6.4, 7.7, 2, 1, P(f=(.12, .16, .20)))], band=[(4.4, .1, (.40, .22, .03))]), ok, TILE))
    sy = (.66, .68, .71)
    add(wedge('Synoptik, Hollands Gaard', (63.6, -129.0), (65.5, -139.6), 9, 9.1, 6.9, P(win=[([.11, .34, .575, .80], 1.55, 4.35, 6.25, 3, 2, P(s='sur', c=sy))], band=[(6.42, .1, (.22, .23, .25), .28)], shop=[(.03, .97, *T('optiker', None, fr=(.05, .052, .058), base=.25, top=2.65, door=.32, fas=sy, pane=2.6))], text=[(.33, 3.5, 2.3, .62, .16, 'Synoptik', '#ffffff', '#131313')]), sy), ('Synoptik', 'optiker', 'optiker', (66, -134)))
    wr = (.36, .055, .045)
    add(house('Konya Pizza', [(75.6, -141.9), (75.6, -152.5)], [P(shop=[(.58, .93, *T('restaurant', 'Pizza & Café', fr=(.34, .06, .05), base=.6, top=2.35, door=.75, fas=(.34, .06, .05), tw=2.4))])], D=9, e=3.3, r=5.2, wall=RED, roof=(.36, .10, .06)))
    c = House(0, 'pizzeria-pavillon'); c = house('pizzeria-pavillon', [(67.2, -141.8), (67.2, -147.8), (75.4, -147.8)], [P(shop=[(.17, .80, *T('restaurant', None, fr=WHITE, base=.75, top=2.5, door=None, pane=3.4))], text=[(.5, 2.78, 1.5, .3, .1, 'Pizzeria', '#f2ded2', '#a31d17')], area=[(.82, .98, .9, 2.6, (.70, .52, .34))]), P(shop=[(.50, .95, *T('restaurant', None, fr=wr, base=.6, top=2.4, door=.5))])], kind='flat', D=6.0, e=2.95, wall=wr)
    top = (72.6, -144.8, 4.75); q = [(66.8, -141.4, 3.0), (66.8, -148.2, 3.0), (75.6, -148.2, 3.0), (75.6, -141.4, 3.0)]; R_ = (.17, .115, .085)
    c.slope([q[0], q[1], (70.0, -144.8, 4.75), (70.0, -144.8, 4.75)], R_); c.slope([q[1], q[2], (75.6, -144.8, 4.75), (70.0, -144.8, 4.75)], R_); c.slope([q[3], q[0], (70.0, -144.8, 4.75), (75.6, -144.8, 4.75)], R_)
    for i in range(3):                                 # cafe tables in the open corner south of the pavilion
        tx, ty = 71.2 + i * 1.7, -149.9
        for dx, dy, w, z0, z1, k in ((0, 0, .38, .70, .74, WHITE), (0, 0, .04, 0, .70, DARK), (-.75, .1, .22, .42, .47, WHITE), (.75, -.1, .22, .42, .47, WHITE), (-.95, .1, .03, .47, .9, WHITE), (.95, -.1, .03, .47, .9, WHITE)): g = c.face((tx + dx - w, ty + dy - w), (tx + dx + w, ty + dy - w)); g.box(0, 2 * w, z0, z1, k, 0, -2 * w)
    add(c, ('Konya Pizza & Cafe', 'mad', 'restaurant', (69, -145)))
    # -------- south side, from east to west
    fs = dict(fr=(.42, .43, .44), base=.3, top=2.45, fas=(.10, .11, .15), pane=2.2); pr = lambda *x: [(list(x), .7, 0, 3.5, (.30, .10, .065))]
    c = house('butikslænge i tegl', [(68.5, -157.8), (67.3, -173.3)], [P(pil=pr(.02, .19, .40, .62, .83, .98), shop=[(.05, .165, *T('frisor', None, **fs, door=.5)), (.215, .375, *T('frisor', 'FRISØR HOS MARIZA', **fs, door=None, tw=2.2)), (.425, .595, *T('neutral', None, **{**fs, 'fas': (.72, .72, .71)}, door=None)), (.645, .805, *T('neutral', None, **fs, door=.5)), (.855, .955, *T('mobil', None, **fs, door=None))])], D=10.8, e=3.6, r=4.2, wall=RED, roof=(.27, .10, .06))
    f = c.face((79.3, -158.6), (68.5, -157.8))
    for a, b, d in ((2.2, 4.6, .5), (6.0, 9.4, None)): shop(c, f, a, b, 'frisor', 'FRISØR HOS MARIZA' if d is None else None, **fs, door=d, tw=2.4)
    for x in (4.6, 6.1): f.window(x, 4.4, 5.7, .75, 1, 1, (.16, .09, .07))
    add(c, ('Frisør hos Mariza', 'butik', 'frisor', (69.5, -161)))
    gr = (.62, .62, .60)
    add(house('Restaurant Italy, udestue', [(56.6, -163.2), (53.3, -162.85)], [P(shop=[(.02, .98, *T('restaurant', 'Restaurant Italy', fr=gr, base=.3, top=2.3, door=.5, fas=(.05, .05, .055), pane=1.2, tw=2.5))])], kind='flat', D=5, e=3.0, wall=gr), ('Restaurant Italy', 'mad', 'restaurant', (55, -164.5)))
    dr = (.40, .10, .075)
    c = wedge('mørkerødt baghus', (53.3, -162.85), (49.3, -162.4), 8, 6.6, 7.5, P(gf=(3.7, (.25, .03, .03)), area=[(.36, .74, 1.2, 2.7, (.68, .42, .40))]), dr, SLATE, side=(.42, .41, .39)); f = c.face((53.3, -162.85), (49.3, -162.4)); f.box(3.1, 3.65, 3.2, 8.1, (.46, .20, .17), .4, 0); f.box(3.05, 3.7, 8.1, 8.35, (.36, .16, .14), .45, -.05); add(c)
    yb = B(.55, .45, .29); st = lambda a, b, **k: (a, b, *T('restaurant', None, **{**dict(fr=(.05, .055, .065), base=.35, top=2.75, door=None, pane=2.2), **k}))
    c = house('SMAG Mad & Vin', [(42.3, -165.0), (39.0, -154.6), (27.4, -155.2)], [
        P(win=[([.30], 1.5, 5.0, 5.9, 3, 1, P(f=DARK)), ([.30], 1.5, 8.0, 8.8, 3, 1, P(f=DARK)), ([.72], 1.35, 3.7, 6.4, 1, 1, P(f=DARK)), ([.72], 1.35, 7.2, 9.3, 1, 1, P(f=DARK))], base=(.5, (.06, .06, .065)), shop=[st(.22, .37, door=.5), st(.65, .78)]),
        P(win=[([.86], 1.0, 8.3, 9.1, 1, 1, P(f=DARK))], base=(.5, (.06, .06, .065)), band=[(3.0, .3, (.52, .50, .46), .03)], shop=[st(.13, .30), st(.50, .66), st(.80, .90)], text=[(.40, 2.2, 1.5, .4, .05, 'SMAG', '#2a2622', '#c9b48a')])], kind='flat', D=9, e=9.9, wall=yb)
    storey(c, [(38.6, -164.0), (37.7, -156.0), (31.0, -156.3), (31.4, -164.0)], 9.9, 11.2, (.16, .19, .22)); add(c, ('SMAG Mad & Vin', 'mad', 'restaurant', (37, -157)))
    cb = B(.66, .57, .44)
    add(house('beige længe', [(21.6, -166.7), (20.6, -153.0)], [P(win=[([.10, .32, .54, .76, .93], 1.05, a, a + 1.3, 2, 2, P(s='seg', c=(.60, .52, .40))) for a in (4.6, 7.7, 10.2)] + [([.30], .9, 1.0, 2.2, 2, 1)], door=[(.62, .05, 1.1, 2.3, (.62, .64, .66)), (.88, .02, 2.6, 2.6, BLACK)])], kind='flat', D=8, e=12.0, wall=cb))
    lg = (.60, .60, .58); fw = lambda n, z: (n, 1.0, z, z + 1.65, 2, 2, P(s='sur', c=(.66, .66, .64)))
    add(house('lyst etagehus', [(17.6, -153.2), (17.5, -147.4), (3.1, -147.8)], [P(win=[([.5], 1.5, z, z + 2.1, 2, 2, P(s='sur', c=(.66, .66, .64))) for z in (4.4, 7.4, 10.3)] + [([.5], 1.2, .9, 2.3, 2, 2)]), P(win=[fw(5, 4.5), fw(5, 7.5), fw(5, 10.4)], dorm=[(5, .95, 1.25, 'flat', (.10, .11, .13))])], kind='mansard', D=8.5, e=12.6, r=3.4, wall=lg, roof=(.075, .08, .09)))
    c = house('altanhuset', [(3.1, -147.0), (.25, -146.6)], [P(win=[([.4], 1.7, z, z + 2.1, 3, 1, P(f=WHITE)) for z in (4.3, 7.2, 10.1)])], kind='flat', D=7, e=13.3, wall=lg); f = c.face((3.1, -147.0), (.25, -146.6))
    for z in (4.2, 7.1, 10.0):
        f.box(.1, 2.5, z - .15, z, LGREY, .8, 0); f.box(.1, 2.5, z + .95, z + 1.0, WHITE, .8, .75)
        for i in range(13): f.box(.1 + i * .197, .13 + i * .197, z, z + .95, WHITE, .79, .76)
    add(c)
    rp = (.42, .10, .045); b_ = B(.34, .12, .08)
    c = house('rødt hus mod Langgade', [(.45, -144.3), (.2, -133.2)], [P(win=[([.09, .55], 1.5, 7.1, 9.2, 2, 1, P(f=WHITE)), ([.21, .39, .85], 1.4, 7.6, 8.9, 2, 1), ([.09, .55], 1.5, 4.0, 6.1, 2, 1), ([.21, .39, .85], 1.4, 4.5, 5.8, 2, 1)], dorm=[([.32], 1.2, 1.4, 'tri', WHITE)])], D=12, e=9.7, r=5.4, wall=b_, roof=TILE, side=rp); f = c.face((-11.8, -132.95), (-11.55, -144.25)); f.rect(0, f.L, 3.8, 9.7, b_, .16)
    for z in (4.5, 7.5):
        for i in range(5): f.window((i + .5) * f.L / 5, z, z + 1.5, 1.35, 1, 2, WHITE, .09, .2)
    f = c.face((.2, -133.2), (-13.8, -133.2))
    for x in (3.3, 5.9): f.box(x, x + 1.35, 4.05, 5.05, (.62, .62, .60), .55, .1); f.rect(x + .1, x + .95, 4.15, 4.95, (.25, .25, .25), .56)
    add(c)
    lb, cn = (.52, .49, .43), (.33, .33, .32); ls = dict(fr=(.50, .47, .41), base=.55, top=2.75, pane=2.7, fas=lb)
    add(house('rødt hus mod gården', [(.6, -151.6), (.45, -144.3)], [P(win=[(2, 1.4, a, a + 1.4, 2, 1) for a in (4.5, 7.6)])], kind='flat', D=2.2, e=9.7, wall=b_))
    c = house('Lollands Bank', [(17.4, -143.7), (16.7, -134.2), (13.0, -130.8), (-1.7, -131.9), (-14.0, -132.8), (-12.75, -144.2)], [P(shop=[(.05, .97, *T('bank', None, **ls, door=None))], band=[(3.25, .55, cn, .7)], text=[(.5, 3.52, 3.4, .46, .74, 'Lollands Bank', '#f2f2ee', '#3f3f3d')]), P(shop=[(.12, .9, *T('bank', None, **ls, door=.7))], band=[(3.25, .55, cn, .7)]),
        P(shop=[(.03, .97, *T('bank', None, **ls, door=None))], band=[(3.25, .55, cn, .7)], text=[(.5, 3.52, 3.4, .46, .74, 'Lollands Bank', '#f2f2ee', '#3f3f3d')]), P(shop=[(.03, .97, *T('bank', None, **ls, door=.8))], band=[(3.25, .55, cn, .7)]), P(shop=[(.03, .97, *T('bank', None, **ls, door=None))], band=[(3.25, .55, cn, .7)])], kind='flat', D=6, e=3.75, wall=lb); add(c, ('Lollands Bank', 'bank', 'bank', (5, -133)))
    return H

# ------------------------------------------------------------------ Langgade
# House by house from Torvet to Straedet. Pictures: Street View September 2025 (the corner towards Torvet also August 2018). Shop names: the pictures and OpenStreetMap, December 2026.
LW = LineString([(-35.6, -13.5), (-31.3, -44.4), (-30.9, -44.4), (-27.8, -104.6), (-25.1, -130.2), (-22.7, -146.2), (-20.6, -154.8), (-19.9, -157.4), (-16.6, -184.7)])
LE = LineString([(-22.6, -34.8), (-19.7, -70.5), (-19.6, -72.1), (-19.1, -79.3), (-14, -133.7), (-8.3, -178.6), (-7.2, -188.2)])
def _at(l, y):
    q = l.intersection(LineString([(-60, y), (20, y)])); q = q.geoms[0] if hasattr(q, 'geoms') else q; return (q.x, q.y) if q.geom_type == 'Point' else q.coords[0]
def timbered(f, x0, x1, rails, posts, braces, c=(.028, .025, .023), o=.07):
    """half-timbering on a brick wall: horizontal rails (z, height), posts at x, and zones (z0, z1) with a V between the posts"""
    for z, hh in rails: f.box(x0, x1, z, z + hh, c, o + .04)
    for x in posts: f.rect(x - .1, x + .1, rails[0][0], rails[-1][0], c, o)
    for z0, z1 in braces:
        for a, b in zip(posts, posts[1:]):
            m = (a + b) / 2; w = .09
            if b - a < .7: continue
            for t, u in ((m - .1, a + .15), (m + .1, b - .15)): f.poly([(t - w, z0), (t + w, z0), (u + w, z1), (u - w, z1)], c, o - .01)
def archwin(f, x, z0, zs, w, frame, fw=.09, o=.06, bars=2, glass=GLASS):
    """window with a round head: straight up to zs, half circle above"""
    A = [math.pi * i / 10 for i in range(11)]
    for r_, c, d in ((w / 2, frame, 0), (w / 2 - fw, glass, .025)): f.poly([(x - r_, z0 + (w / 2 - r_)), (x + r_, z0 + (w / 2 - r_))] + [(x + r_ * math.cos(a), zs + r_ * math.sin(a)) for a in A], c, o + d)
    f.rect(x - w / 2, x + w / 2, zs - .05, zs + .05, frame, o + .04)
    for i in range(1, bars): f.rect(x - w / 2 + i * w / bars - .035, x - w / 2 + i * w / bars + .035, z0, zs, frame, o + .04)
def archshop(h, f, x, z0, zs, w, k, frame, surround=None):
    if surround: f.poly([(x - w / 2 - .22, z0 - .1), (x + w / 2 + .22, z0 - .1)] + [(x + (w / 2 + .22) * math.cos(a), zs + (w / 2 + .22) * math.sin(a)) for a in [math.pi * i / 10 for i in range(11)]], surround, .035)
    archwin(f, x, z0, zs, w, frame, bars=1); q = lambda s_, z: f.p(s_, z, .10); a, b = x - w / 2 + .1, x + w / 2 - .1; h.glass([q(a, z0 + .1), q(b, z0 + .1), q(b, zs - .06), q(a, zs - .06)], k, (.13, .15, .13 + .5 * w, .73))
def langgade():
    H = []; add = lambda h, *pois: (H.append(h), setattr(h, 'pois', list(pois)))
    wh, lb, tb = (.74, .74, .72), (.55, .60, .68), (.028, .025, .023); rb = B(.42, .16, .095)
    def west(name, y0, y1, seg, **kw): return house(name, [_at(LW, y1), _at(LW, y0)], [seg], **kw)          # y0 = north end, y1 = south end
    def east(name, y0, y1, seg, **kw): return house(name, [_at(LE, y0), _at(LE, y1)], [seg], **kw)
    wx = lambda y0, y1, *ys: [(y - y1) / (y0 - y1) for y in ys]; ex = lambda y0, y1, *ys: [(y0 - y) / (y0 - y1) for y in ys]
    # ================================================================ east side, north to south
    rd, tw = (.40, .045, .032), P(s='sur', c=wh); fs = dict(fr=(.66, .65, .62), base=.65, top=2.95, pane=2.6, fas=rd, basec=(.50, .49, .46))
    bal = lambda n: [(n, 1.15, 5.72, 7.75, 2, 2, tw)]
    c = house('Taskehuset', [(-8.9, 3.6), (-24.4, 3.9), (-26.4, .7), (-25.8, -11.9)], [
        P(win=bal(5), band=[(5.0, .22, wh), (8.75, .45, wh, .3)], pil=[([0, 1], .75, 3.9, 8.8, wh)], shop=[(.02, .55, *T('sko', None, **fs, door=None)), (.58, .97, *T('sko', 'TASKE-HUSET', **{**fs, 'pane': 2.2}, door=None, tw=3.6))], dorm=[(3, 1.25, 1.5, 'tri', wh)]),
        P(win=bal(1), band=[(5.0, .22, wh), (8.75, .45, wh, .3)], shop=[(.04, .96, *T('sko', None, **fs, door=.5))], text=[(.5, 4.35, 2.0, .5, .08, 'Taskehuset', '#f4f0ea')]),
        P(win=bal(4), band=[(5.0, .22, wh), (8.75, .45, wh, .3)], pil=[([0, 1], .75, 3.9, 8.8, wh)], shop=[(.02, .32, *T('sko', None, **fs, door=None)), (.38, .97, *T('sko', None, **fs, door=None))], text=[(.6, 4.35, 2.4, .6, .08, 'Taskehuset', '#f4f0ea')], dorm=[(3, 1.25, 1.5, 'tri', wh)])],
        D=7.6, e=9.2, r=3.2, wall=rd, roof=SLATE)
    for a, b, n in (((-8.9, 3.6), (-24.4, 3.9), 5), ((-24.4, 3.9), (-26.4, .7), 1), ((-26.4, .7), (-25.8, -11.9), 4)):      # white lattice panels under the windows, small brackets under the cornice
        f = c.face(a, b)
        for i in range(n):
            x = (i + .5) * f.L / n; f.rect(x - .7, x + .7, 5.22, 5.62, wh, .05)
            for j in range(4): f.rect(x - .62 + j * .33, x - .38 + j * .33, 5.28, 5.56, rd, .06)
        for i in range(int(f.L / .55)): f.box(.2 + i * .55, .42 + i * .55, 8.45, 8.75, wh, .2)
    add(c, ('Taske huset', 'butik', 'sko', (-24, -1)))
    lg = (.40, .40, .44); s3 = dict(fr=(.66, .66, .67), base=.5, top=3.2, pane=2.2, basec=lg)
    fl = [(4.05, .14, wh), (3.55, .1, wh), (7.3, .3, wh, .22)]
    add(house('Langgade 3', [(-25.8, -11.95), (-23.9, -29.2), (-15.5, -28.4)], [
        P(win=[(5, 1.75, 4.75, 6.65, 3, 2, P(s='sur', c=wh))], band=fl, shop=[(.03, .145, *T('frisor', None, **s3, door=None)), (.16, .23, *T('frisor', None, **{**s3, 'fr': (.17, .05, .035), 'base': .1}, door=.5, post=0)), (.25, .37, *T('frisor', None, **s3, door=None)), (.42, .50, *T('neutral', None, **{**s3, 'base': .1}, door=.5, post=0)), (.54, .68, *T('neutral', None, **s3, door=None)), (.72, .79, *T('neutral', None, **{**s3, 'base': .1}, door=.5, post=0)), (.82, .96, *T('neutral', None, **s3, door=None))],
          text=[(.20, 3.82, 2.0, .36, .08, 'norslev.dk', '#2a3a55', '#d9dade')], dorm=[([.2, .42, .62, .82], 1.35, 1.6, 'tri', wh)]),
        P(win=[([.25, .7], 1.6, 4.75, 6.65, 3, 2, P(s='sur', c=wh))], band=fl, shop=[(.10, .42, *T('neutral', None, **s3, door=None))], dorm=[([.5], 1.35, 1.6, 'tri', wh)])], D=7.6, e=7.6, r=3.4, wall=lg, roof=SLATE), ('norslev.dk', 'butik', 'frisor', (-24.5, -16)))
    es = (.36, .37, .42); sb = (.68, .68, .69); er = [(z, .035, (.28, .29, .33), .035) for z in (4.7, 5.2, 5.7, 6.2, 7.5, 8.0, 8.5, 9.0)]; eb = [(3.95, .2, sb), (6.95, .16, sb), (9.55, .4, sb, .3)] + er
    ew = lambda xs: [(xs, 1.15, 4.75, 6.5, 2, 2, P(s='sur', c=sb)), (xs, .95, 7.9, 9.0, 2, 1, P(s='sur', c=sb))]; ef = dict(fr=(.17, .07, .045), base=.7, top=3.0, fas=es, pane=2.6)
    add(house('Estate', [(-11.5, -31.9), (-20.8, -32.6), (-22.6, -34.8), (-22.35, -38.1)], [P(win=ew(3), band=eb, shop=[(.76, .98, *T('neutral', None, **ef, door=None))]), P(win=ew(1), band=eb, shop=[(.03, .97, *T('neutral', None, **ef, door=.3))], text=[(.5, 3.62, 2.3, .42, .1, 'Estate', '#f4f4f4')]), P(win=ew(1), band=eb, shop=[(.06, .94, *T('neutral', None, **ef, door=None))], text=[(.5, 3.45, 2.8, .32, .1, 'Nykøbing Falster', '#f4f4f4')])],
        kind='flat', D=5.4, e=10.0, wall=es), ('Estate Nykøbing Falster', 'butik', 'neutral', (-21.8, -36)))
    y0, y1 = -38.1, -56.4; ap = (.27, .32, .40); wd = (.18, .07, .035)
    c = east('Løve Apotek', y0, y1, P(win=[(ex(y0, y1, -39.7, -41.9, -44.1, -46.3, -48.3, -50.3, -52.5, -54.6), 1.15, 4.55, 6.3, 2, 2, P(s='sur', c=wh))], band=[(3.98, .22, wh), (6.75, .45, wh, .25)], base=(.5, (.34, .36, .39)), door=[(ex(y0, y1, -40.3)[0], .2, 1.2, 2.6, (.22, .09, .04))]), D=10.5, e=7.3, r=3.6, wall=ap, roof=TILE)
    f = c.face(_at(LE, y0), _at(LE, y1)); X = lambda y: (y0 - y) / (y0 - y1) * f.L
    for y in (-43.8, -46.0, -48.2, -54.5):
        x = X(y); f.rect(x - .82, x + .82, .8, 3.2, wh, .05); f.box(x - .95, x + .95, 3.3, 3.5, wh, .22); shop(c, f, x - .68, x + .68, 'apotek', fr=wd, base=.95, top=2.9, door=None, basec=wh)
    x = X(-51.3)
    for d in (-1.75, -1.15, 1.15, 1.75): f.box(x + d - .17, x + d + .17, .4, 3.35, wh, .32); f.box(x + d - .24, x + d + .24, .0, .4, sb, .38); f.box(x + d - .24, x + d + .24, 3.35, 3.55, wh, .38)
    f.box(x - 2.1, x + 2.1, 3.55, 4.05, ap, .34); f.box(x - 2.2, x + 2.2, 4.05, 4.25, wh, .42); shop(c, f, x - .85, x + .85, 'apotek', fr=(.40, .20, .07), base=.1, top=2.55, door=.5, pane=.3); f.rect(x - .85, x + .85, 2.62, 3.0, (.42, .08, .05), .1); f.label(x, 2.81, 1.3, .26, .12, 'løve apotek', '#f6e8d8'); f.label(x, 3.8, 1.5, .36, .37, 'apotek', '#f0c860')
    g_ = (.55, .40, .13); f.box(x - .55, x + .45, 4.25, 4.5, g_, .4, .1); f.box(x - .75, x - .42, 4.35, 4.78, g_, .42, .08)            # the gilded lion over the door
    add(c, ('Nykøbing F Løve Apotek', 'apotek', 'apotek', (-20.5, -51)))
    y0, y1 = -56.4, -70.8; ti = (.45, .47, .49); w7 = ex(y0, y1, -60.4, -62.2, -64.0, -65.9, -67.7, -69.5); k7 = dict(fr=wh, base=.45, top=2.85, basec=(.05, .05, .055), fas=ti, post=0)
    c = east('Langgade 7', y0, y1, P(win=[(w7, 1.05, 4.7, 6.35, 2, 2, P(c=wh)), (ex(y0, y1, -57.9), 1.1, 4.2, 6.35, 2, 3, P(c=wh))], base=(.45, (.045, .045, .05)), band=[(6.85, .22, wh)], area=[(.05, .17, 0, 2.9, (.10, .10, .105))],
        shop=[(a - .037, a + .037, *T('frisor', None, **k7, door=None)) for a in w7[:3] + w7[4:]] + [(w7[3] - .05, w7[3] + .05, *T('frisor', None, **{**k7, 'base': .1}, door=.5))], dorm=[([.16, .42, .62], 1.5, 1.45, 'flat', wh), ([.86], 2.3, 1.5, 'flat', wh, P(nx=3))]), kind='mansard', D=10.3, e=7.1, r=3.7, wall=ti, roof=TILEB, side=B(.40, .27, .19))
    f = c.face(_at(LE, y0), _at(LE, y1))
    for i in range(1, 12): f.rect(0, f.L, i * .6, i * .6 + .014, (.30, .32, .33), .012)          # joints between the pale tiles
    for i in range(1, 24): f.rect(i * .6, i * .6 + .014, .45, 6.85, (.30, .32, .33), .012)
    x = (y0 + 57.9) / (y0 - y1) * f.L; f.box(x - .8, x + .8, 4.08, 4.16, DARK, .45); f.box(x - .8, x + .8, 5.0, 5.05, DARK, .45, .4)
    for i in range(12): f.box(x - .78 + i * .14, x - .76 + i * .14, 4.16, 5.0, DARK, .44, .41)
    f.label(.8 * f.L, 3.35, 2.1, .36, .06, 'Kicki Merkel', '#3a3f45'); add(c, ('Kicki Merkel', 'butik', 'frisor', (-19.8, -64)))
    y0, y1 = -72.1, -78.9; oc, ob = (.68, .42, .12), B(.62, .42, .17); x9 = ex(y0, y1, -73.05, -74.6, -76.1, -77.6); k9 = dict(fr=wh, base=.5, top=2.75, basec=oc, fas=oc, post=0)
    c = east('Langgade 9', y0, y1, P(gf=(3.6, oc), win=[(x9, 1.0, 4.35, 5.85, 2, 2, P(c=wh))], band=[(3.6, .2, wh), (6.2, .4, wh, .25)], pil=[([.03, .27, .73, .97], .36, 3.8, 6.2, wh), ([.03, .27, .73, .97], .34, 0, 3.6, wh)],
        shop=[(x9[0] - .075, x9[0] + .075, *T('neutral', None, **{**k9, 'base': .1}, door=.5))] + [(a - .085, a + .085, *T('neutral', None, **k9, door=None)) for a in x9[1:]], text=[(x9[1], 3.05, 1.0, .24, .06, 'TOILET', '#6a4a20'), (x9[2], 3.05, 1.0, .24, .06, 'TOILET', '#6a4a20')], dorm=[([.3, .72], 1.15, 1.35, 'tri', wh)]), D=8.6, e=6.6, r=3.3, wall=ob, roof=TILE); add(c)
    # --- south of Hollands Gaard
    y0, y1 = -144.3, -155.7; br = B(.37, .15, .095); so = (.33, .29, .25); x_ = ex(y0, y1, -147.3)[0]
    tri = lambda z0, z1: [([x_], 1.0, z0, z1, 1, 2, P(c=so)), ([x_ - .095, x_ + .095], .68, z0, z1, 1, 2, P(c=so))]
    c = east('Rødt hus med buer', y0, y1, P(win=tri(5.3, 7.2) + tri(8.6, 10.4), band=[(5.0, .16, so), (8.2, .16, so), (11.0, .2, so), (11.35, .4, (.30, .27, .24), .35)], base=(.95, (.27, .25, .24)), bay=[(ex(y0, y1, -151.9)[0], 3.7, 5.0, 11.1, br, P(d=.85, fl=[5.4, 8.7], h=1.75, cap=.4, top=SLATE))]), kind='flat', D=10.2, e=11.7, wall=br)
    f = c.face(_at(LE, y0), _at(LE, y1)); X = lambda y: (y0 - y) / (y0 - y1) * f.L
    for y in (-148.35, -150.75, -153.15): archshop(c, f, X(y), 1.25, 2.75, 1.75, 'neutral', (.66, .66, .64), B(.28, .085, .06))
    x = X(-145.9); f.poly([(x - 1.0, 0), (x + 1.0, 0)] + [(x + 1.0 * math.cos(a), 2.75 + 1.0 * math.sin(a)) for a in [math.pi * i / 10 for i in range(11)]], B(.28, .085, .06), .04); f.poly([(x - .72, .1), (x + .72, .1)] + [(x + .72 * math.cos(a), 2.75 + .72 * math.sin(a)) for a in [math.pi * i / 10 for i in range(11)]], (.02, .018, .017), .06); f.rect(x - .5, x + .5, .3, 2.5, (.055, .035, .025), .08)
    f.rect(x - .72, x + .72, 0, .2, STONE, .2); add(c)
    y0, y1 = -155.7, -169.9; tr = (.46, .37, .245); wst = (.58, .57, .54); g = lambda y: ex(y0, y1, y)[0]
    c = east('Langgade 23', y0, y1, P(win=[(5, 1.2, 4.6, 6.3, 2, 3, P(c=(.16, .15, .13)))], band=[(3.4, .1, (.48, .41, .29), .04), (6.75, .3, (.50, .43, .31), .22)], port=[(g(-160.5), g(-164.2), 3.1)], portc=wst,
        shop=[(g(-156.3), g(-160.1), *T('frisor', None, fr=(.21, .09, .04), base=.35, top=3.0, door=.5, pane=1.7, fas=tr)), (g(-164.6), g(-169.3), *T('gave', None, fr=wst, base=.5, top=3.0, door=.45, pane=1.9, fas=tr))], pil=[([.012, .988], .5, 0, 3.4, wst)], dorm=[(4, 1.45, 1.5, 'tri', (.07, .11, .10), P(rc=SLATE, cap=(.07, .11, .10)))]), D=10.0, e=7.0, r=3.9, wall=tr, roof=SLATE, side=B(.44, .36, .24))
    f = c.face(_at(LE, y0), _at(LE, y1))
    for y in (-160.0, -164.7):                           # two flagpoles that lean out over the pavement
        x = g(y) * f.L; f.box(x - .04, x + .04, 3.9, 11.5, wh, .55, .47); f.box(x - .03, x + .03, 5.5, 5.56, DARK, .5, 0)
    x = g(-162.3) * f.L; f.poly([(x - .3, 3.95), (x, 3.65), (x + .3, 3.95), (x + .3, 4.45), (x - .3, 4.45)], (.27, .24, .19), .07); add(c)
    y0, y1 = -169.9, -178.7; pg = (.38, .37, .38); bg = (.16, .19, .22); gp = (.27, .25, .235); g = lambda y: ex(y0, y1, y)[0]; kg = dict(fr=bg, base=.35, top=3.1, pane=1.5, fas=pg, post=.12)
    c = east('Hos Janna', y0, y1, P(win=[([.24, .80], 1.65, 4.5, 6.4, 3, 2, P(s='sur', c=(.62, .61, .60))), ([.20, .42, .62, .80], .85, 7.35, 8.75, 2, 2, P(c=(.62, .61, .60)))], band=[(3.75, .2, (.60, .59, .58)), (6.85, .16, (.60, .59, .58)), (9.3, .4, (.55, .54, .54), .25)], bay=[(g(-174.4), 2.3, 4.0, 7.0, bg, P(d=.95, fl=[4.75], h=1.7, cap=.6, top=bg))],
        shop=[(.07, .55, *T('frisor', None, **kg, door=.98)), (.57, .92, *T('frisor', None, **kg, door=None))], pil=[([.02, .98], .62, 0, 3.7, gp)], text=[(.75, 1.3, 1.7, .42, .13, 'Janna Frisør', '#ffffff', '#27303a')], dorm=[([.36, .70], 1.7, 1.5, 'tri', (.60, .60, .59), P(nx=3))]), D=10, e=9.7, r=3.4, wall=pg, roof=SLATE, side=B(.46, .38, .27)); add(c)
    # the red corner house: arched panels round the windows, a pale fascia and a small tower roof over the cut-off corner
    rc, rd2, pw = B(.42, .145, .085), B(.30, .085, .055), (.62, .59, .55); pr = (.36, .10, .065); cg = lambda k, **q: T(k, None, **{**dict(fr=(.10, .075, .05), base=.45, top=2.9, pane=2.3, fas=pw, basec=(.50, .49, .47)), **q})
    def seg(n, shops, pn): return P(band=[(3.05, .1, (.10, .16, .13), .3), (3.15, .95, pw, .16), (6.85, .25, rd2, .12), (7.3, .4, B(.34, .10, .06), .28)], pil=[([i / pn for i in range(pn + 1)], .5, 0, 3.05, pr)], shop=shops, dorm=[(n, 1.35, 1.45, 'seg', wh, P(rc=SLATE))] if n > 1 else [])
    P0, P1, P2, P3 = _at(LE, -178.7), (-7.35, -186.9), (-5.2, -189.4), (6.2, -188.8)
    c = house('Rødt hjørnehus', [P0, P1, P2, P3], [seg(3, [(.03, .30, *cg('neutral', door=None)), (.34, .60, *cg('neutral', door=.95)), (.70, .97, *cg('kultur', door=None))], 3), seg(1, [(.10, .90, *cg('kultur', door=None))], 1), seg(3, [(.03, .30, *cg('kultur', door=None)), (.36, .63, *cg('kultur', door=.5)), (.69, .97, *cg('kultur', door=None))], 3)], D=8.0, e=7.7, r=2.6, wall=rc, roof=SLATE)
    for a, b, n in ((P0, P1, 3), (P1, P2, 1), (P2, P3, 3)):
        f = c.face(a, b)
        for i in range(n):
            x = (i + .5) * f.L / n
            for r_, cc, o in ((1.12, rd2, .05), (.95, rc, .07), (.82, rd2, .08), (.68, rc, .10)): f.poly([(x - r_, 4.4), (x + r_, 4.4)] + [(x + r_ * math.cos(t), 5.85 + r_ * math.sin(t)) for t in [math.pi * j / 10 for j in range(11)]], cc, o)
            f.window(x, 4.4, 6.0, 1.15, 2, 2, wh, .09, .13)
    f = c.face(P0, P1); f.label(f.L * .83, 1.9, 1.5, .36, .14, 'PROINK', '#d9a35a'); f = c.face(P1, P2); f.label(f.L / 2, 3.62, 1.9, .42, .2, 'PROINK', '#3a2a20')
    q = [(-7.6, -186.4), (-5.6, -189.3), (-2.6, -187.2), (-4.6, -184.3)]; m = (sum(p[0] for p in q) / 4, sum(p[1] for p in q) / 4); t = [(m[0] + (p[0] - m[0]) * .42, m[1] + (p[1] - m[1]) * .42) for p in q]
    for i in range(4): j = (i + 1) % 4; c.slope([(*q[i], 7.75), (*q[j], 7.75), (*t[j], 11.2), (*t[i], 11.2)], SLATE)
    c.lid(t, 11.2, SLATE, True)
    for i in range(4):                                   # wrought-iron cresting
        f = c.face(t[i], t[(i + 1) % 4]); f.box(0, f.L, 11.65, 11.69, BLACK, .02, -.02)
        for k in range(7): x = k * f.L / 6; f.box(x - .015, x + .015, 11.2, 11.95, BLACK, .02, -.02)
    add(c, ('Proink', 'butik', 'kultur', (-7.2, -184)))
    # ================================================================ west side, north to south
    A, B1, C, D_ = _at(LineString([(-38.9, 3.2), (-35.6, -13.5)]), -3.9), (-38.9, 3.2), (-51.5, 2.75), _at(LineString([(-38.9, 3.2), (-35.6, -13.5)]), -13.45)
    c = house('Czarens Hus', [A, B1, C], [P(), P()], D=7.4, e=6.5, r=4.6, wall=rb, roof=(.27, .085, .05)); rails = [(.12, .22), (1.28, .16), (3.0, .3), (3.5, .2), (4.15, .15), (6.2, .3)]
    for a, b, up, lo, n in ((A, B1, (.18, .36, .58), (.07, .22, .40, .59, .82), 6), (B1, C, (.19, .43, .60, .70, .90), (.06, .19, .32, .58, .69, .80, .92), 11)):
        f = c.face(a, b); L = f.L; timbered(f, 0, L, rails, [i * (L - .2) / n + .1 for i in range(n + 1)], [(.34, 1.28), (3.7, 4.15)])
        for x in up: f.window(x * L, 4.35, 5.95, 1.0, 4, 3, wh, .06, .12)
        for x in lo: f.window(x * L, 1.45, 2.95, 1.05, 4, 4, wh, .055, .12)
    add(c, ('Czarens Hus', 'mad', 'restaurant', (-39, -1)), ('Falsters Minder', 'butik', 'kultur', (-45, 2)))
    gn, gw = (.05, .10, .075), (.30, .33, .28)
    c = house('Restaurant Czarens Hus', [D_, A], [P(frame=gw, win=[([.14, .40, .56, .72, .92], .95, 4.35, 5.65, 2, 3)], base=(.45, STONE), band=[(6.0, .22, wh)], shop=[(.06, .20, *T('restaurant', None, fr=gn, base=.65, top=2.75, door=None, fas=wh, post=.08)), (.25, .39, *T('restaurant', None, fr=gn, base=.65, top=2.75, door=None, fas=wh, post=.08)), (.45, .59, *T('restaurant', None, fr=gn, base=.65, top=2.75, door=None, fas=wh, post=.08))], door=[(.75, .1, 1.35, 2.5, gn)], text=[(.75, 3.15, 2.6, .34, .12, 'Restaurant Czarens Hus', '#26302a', '#d9d6c9')])], D=7.2, e=6.2, r=3.4, wall=wh, roof=TILE)
    f = c.face(D_, A)
    for x in (.60, .96): f.box(x * f.L - .16, x * f.L + .16, 2.95, 3.4, (.10, .10, .095), .62, .32); f.box(x * f.L - .03, x * f.L + .03, 3.4, 3.46, BLACK, .5, 0)
    add(c)
    y0, y1 = -13.5, -23.1; g = lambda *y: wx(y0, y1, *y); w6 = g(-15.1, -17.3, -19.5, -21.7)
    c = west('Sparekassen Sjælland-Fyn', y0, y1, P(win=[(w6, 1.2, 4.6, 6.3, 2, 3, P(c=wh)), (w6, 1.2, 8.0, 9.6, 2, 3, P(c=wh))], band=[(10.2, .25, wh, .2)], base=(.55, (.40, .36, .32))), D=10.5, e=10.4, r=3.0, wall=(.76, .76, .75), roof=SLATE); f = c.face(_at(LW, y1), _at(LW, y0))
    for y, w, d in ((-15.6, 1.9, 0), (-19.0, 2.0, 0), (-21.7, 1.3, 1)):
        x = g(y)[0] * f.L; f.poly([(x - w / 2 - .1, .1), (x + w / 2 + .1, .1), (x + w / 2 + .1, 2.65), (x + w * .25, 2.95), (x - w * .25, 2.95), (x - w / 2 - .1, 2.65)], WHITE, .05); shop(c, f, x - w / 2, x + w / 2, 'bank', fr=WHITE, base=.15, top=2.5, door=.5 if d else None, pane=1.0)
        d or f.box(x - w / 2 - .1, x + w / 2 + .1, 3.05, 3.17, wh, .25)
    f.label(g(-18.6)[0] * f.L, 3.85, 2.6, .36, .1, 'SPAREKASSEN', '#55585c'); f.label(g(-18.6)[0] * f.L, 3.48, 2.6, .36, .1, 'SJÆLLAND-FYN', '#55585c'); x = g(-20.4)[0] * f.L; f.box(x - .2, x + .1, 3.7, 4.15, (.05, .45, .10), .1); f.box(x - .02, x + .2, 3.35, 3.75, (.05, .45, .10), .1); f.box(x - .08, x + .08, 3.75, 3.92, (.55, .05, .05), .13)
    add(c, ('Sparekassen', 'bank', 'bank', (-34.8, -18.5)))
    # House of Fashion & Art: the shop front stands back under a dark box with a long glazed bay
    y0, y1 = -23.1, -44.4; dg = (.17, .17, .175); a, b = _at(LW, y1), _at(LW, y0); l = math.dist(a, b); n_ = ((b[1] - a[1]) / l, -(b[0] - a[0]) / l); bk = 2.2; a2, b2 = [(p[0] - n_[0] * bk, p[1] - n_[1] * bk) for p in (a, b)]
    bz = (.16, .12, .08); c = house('The House of Fashion & Art', [a2, b2], [P(shop=[(.01, .34, *T('toj', None, fr=bz, base=.2, top=3.0, door=.92, pane=2.4)), (.34, .66, *T('toj', None, fr=bz, base=.2, top=3.0, door=.06, pane=2.6)), (.66, .92, *T('toj', None, fr=bz, base=.2, top=3.0, door=None, pane=2.4))], area=[(.92, 1, 0, 3.2, (.11, .065, .04))])], kind='flat', D=10, e=9.2, wall=dg)
    f = c.face(a2, b2); f.box(0, f.L, 3.3, 9.2, dg, bk, 0); f.box(-.02, f.L + .02, 9.2, 9.32, (.30, .30, .31), bk + .06, bk - .3); c.quad([f.p(f.L, 3.3, bk), f.p(0, 3.3, bk), f.p(0, 3.3, 0), f.p(f.L, 3.3, 0)], (.42, .42, .42)); f.box(0, f.L, 2.95, 3.35, wh, bk + .55, bk - .05); c.quad([f.p(f.L, 2.95, bk + .55), f.p(0, 2.95, bk + .55), f.p(0, 2.95, 0), f.p(f.L, 2.95, 0)], (.55, .55, .54))
    x0, x1 = 1.2, f.L - 2.2; f.box(x0, x1, 4.1, 7.1, wh, bk + .6, bk); x = x0; ws = (1.7, 1.0, 2.5, 1.5, 2.6, 1.7, 2.9, 1.5, 2.2); k = (x1 - x0) / sum(ws)
    for i, w in enumerate(ws):
        p0, p1 = x + .06, x + w * k - .06; x += w * k; q = lambda s_, z: f.p(s_, z, bk + .64); u = (.13, .15, 1.55, .73) if i % 2 else (2.45, .15, 3.87, .73); c.glass([q(p0, 4.32), q(p1, 4.32), q(p1, 6.95), q(p0, 6.95)], 'toj', u if p1 - p0 > 1.5 else (u[0], u[1], u[0] + .6, u[3]))
    f.label(f.L * .53, 8.45, 8.6, .95, bk + .08, 'THE HOUSE OF', '#ffffff'); f.label(f.L * .53, 7.6, 6.2, .55, bk + .08, 'FASHION & ART', '#ffffff')
    for x in (3.2, 9.6, 14.2, f.L - 1.2): c.block([(f.p(x, 0, bk - .3)[0] + .24 * math.cos(t), f.p(x, 0, bk - .3)[1] + .24 * math.sin(t)) for t in [math.pi * i / 5 for i in range(10)]], 0, 2.95, wh)
    c.clear = Polygon([a, b, b2, a2]).buffer(.05); add(c, ('RueBirch', 'butik', 'toj', (-34, -33)))
    y0, y1 = -44.4, -63.2; nk = (.55, .61, .70); lat = dict(fr=(.62, .64, .67), base=.6, top=3.0, pane=2.6, fas=nk, basec=(.36, .37, .39)); sh = [(.03, .10), (.15, .28), (.33, .46), (.51, .64), (.69, .80)]
    c = west('Nykredit', y0, y1, P(win=[(8, 1.15, 4.75, 6.4, 2, 2, P(s='sur', c=wh))], band=[(3.95, .2, wh), (6.95, .4, wh, .25)], base=(.55, (.36, .37, .39)), shop=[(a, b, *T('bank', None, **lat, door=None)) for a, b in sh] + [(.84, .91, *T('bank', None, **{**lat, 'base': .1}, door=.5, post=0))], door=[(.965, .05, .85, 2.3, (.12, .12, .13))]), D=10.5, e=7.4, r=3.6, wall=nk, roof=TILEB); f = c.face(_at(LW, y1), _at(LW, y0))
    for a, b in sh:                                      # latticed top lights
        n = max(2, round((b - a) * f.L / .5)); w = (b - a) * f.L / n
        for i in range(n): x = a * f.L + i * w; f.poly([(x, 2.5), (x + .05, 2.5), (x + w, 2.98), (x + w - .05, 2.98)], wh, .1); f.poly([(x + w - .05, 2.5), (x + w, 2.5), (x + .05, 2.98), (x, 2.98)], wh, .1)
        f.rect(a * f.L, b * f.L, 2.44, 2.5, wh, .1)
    f.label(.40 * f.L, 3.5, 4.0, .62, .14, 'Nykredit', '#2b2d31'); add(c, ('Nykredit', 'bank', 'bank', (-30.5, -54)))
    y0, y1 = -63.2, -77.3; cm = (.66, .52, .32); g = lambda *y: wx(y0, y1, *y)
    c = west('Gahrn-Jensen', y0, y1, P(win=[(g(-65.6, -68.3, -71.0, -73.9, -76.1), 1.1, 4.7, 6.1, 2, 2, P(s='seg', c=wh))], area=[(0, g(-63.9)[0], .5, 3.05, cm)], band=[(3.05, .8, wh, .16), (4.2, .16, wh), (6.55, .35, wh, .22)], base=(.4, (.33, .34, .36)), dorm=[([.35, .7], 1.4, 1.5, 'tri', wh)]), D=10.5, e=6.9, r=3.6, wall=wh, roof=TILE); f = c.face(_at(LW, y1), _at(LW, y0)); X = lambda y: (y - y1) / (y0 - y1) * f.L
    f.rect(X(-75.1), X(-63.8), .4, 3.05, cm, .04)
    for y in (-65.3, -68.1, -70.9, -73.7):
        x = X(y); f.poly([(x - 1.28, .4), (x + 1.28, .4), (x + 1.28, 2.45), (x + .8, 2.85), (x - .8, 2.85), (x - 1.28, 2.45)], wh, .06); f.poly([(x - 1.1, .45), (x + 1.1, .45), (x + 1.1, 2.4), (x + .7, 2.72), (x - .7, 2.72), (x - 1.1, 2.4)], GLASS, .08)
        q = lambda s_, z: f.p(s_, z, .10); c.glass([q(x - 1.1, .45), q(x + 1.1, .45), q(x + 1.1, 2.36), q(x - 1.1, 2.36)], 'toj', (.13, .15, 1.55, .73))
    x = X(-76.0); f.rect(x - .62, x + .62, .1, 2.6, wh, .05); f.poly([(x - .42, .15), (x + .42, .15), (x + .42, 2.2), (x + .25, 2.42), (x - .25, 2.42), (x - .42, 2.2)], (.05, .05, .05), .08); f.label(X(-68.6), 3.45, 5.2, .58, .2, 'Gahrn-Jensen', '#7d7a72'); add(c, ('Gahrn-Jensen', 'butik', 'toj', (-29.5, -69)))
    y0, y1 = -77.3, -84.4; yb, bn = B(.60, .46, .22), (.115, .065, .05); g = lambda *y: wx(y0, y1, *y); gg = (.13, .17, .15)
    c = west('Langgade 14', y0, y1, P(frame=(.20, .23, .22), gf=(3.6, bn), win=[(g(-78.2, -79.7, -81.3, -82.9), .95, 4.5, 6.0, 2, 2, P(c=bn))], pil=[(g(-77.5, -78.9, -82.1, -83.9), .42, 3.7, 6.3, bn)], band=[(3.55, .2, bn), (6.25, .4, bn, .25)]), D=10, e=6.7, r=3.6, wall=yb, roof=TILE); f = c.face(_at(LW, y1), _at(LW, y0)); X = lambda y: (y - y1) / (y0 - y1) * f.L
    for y in (-78.2, -82.9):
        x = X(y); f.rect(x - .5, x + .5, 3.78, 4.4, yb[:3], .06)
        for i in range(5): f.box(x - .4 + i * .18, x - .32 + i * .18, 3.82, 4.36, bn, .12)
        shop(c, f, x - .62, x + .62, 'gave', fr=gg, base=.55, top=3.0, door=None, basec=bn)
    x = X(-80.55)
    for d in (-1.35, 1.35): f.rect(x + d - .25, x + d + .25, .3, 3.0, yb[:3], .04)
    f.box(x - 1.05, x + 1.05, 0, 2.95, bn, .16); f.poly([(x - 1.2, 2.95), (x + 1.2, 2.95)] + [(x + 1.2 * math.cos(t), 3.0 + .75 * math.sin(t)) for t in [math.pi * i / 10 for i in range(11)]], bn, .24); f.rect(x - .72, x + .72, .1, 2.6, gg, .18); f.rect(x - .02, x + .02, .1, 2.6, BLACK, .2)
    for s_ in (-1, 1): f.rect(x + s_ * .36 - .22, x + s_ * .36 + .22, 1.0, 2.4, GLASS, .2)
    add(c)
    y0, y1 = -84.4, -103.9; X = lambda y: (y - y1) / (y0 - y1) * f.L
    c = west('Langgade 16-18', y0, y1, P(), D=9.5, e=6.4, r=4.5, wall=rb, roof=TILE); f = c.face(_at(LW, y1), _at(LW, y0)); n = 15; timbered(f, 0, f.L, [(.15, .2), (1.2, .15), (2.85, .15), (3.25, .3), (3.95, .15), (6.15, .25)], [i * (f.L - .2) / n + .1 for i in range(n + 1)], [(.35, 1.2), (3.55, 3.95)])
    for y in (-86.2, -88.5, -91.0, -93.0, -95.7, -97.1, -99.6, -101.9): f.window(X(y), 4.2, 5.75, 1.0, 4, 4, wh, .055, .12)
    for y in (-85.6, -87.1, -88.6, -92.6, -94.4, -95.8, -97.1, -98.4, -99.7, -101.9, -103.2): f.window(X(y), 1.35, 2.8, 1.0, 4, 4, wh, .055, .12)
    for i in range(n + 1): x = i * (f.L - .2) / n + .1; f.box(x - .08, x + .08, 2.95, 3.3, tb, .3)
    x = X(-90.6); f.rect(x - .75, x + .75, .3, 2.75, tb, .11); f.rect(x - .55, x + .55, .4, 2.6, (.16, .085, .045), .13); f.box(x - .9, x + .9, 0, .18, STONE, .75); f.box(x - .8, x + .8, .18, .36, STONE, .45)
    for y in (-87.8, -99.0):                             # brick chimneys on the ridge
        m = f.p(X(y), 0, -4.75); c.block([(m[0] - .4, m[1] - .4), (m[0] + .4, m[1] - .4), (m[0] + .4, m[1] + .4), (m[0] - .4, m[1] + .4)], 10.2, 11.9, (.34, .14, .09))
    add(c)
    y0, y1 = -103.9, -114.0; yc = (.68, .56, .34); g = lambda *y: wx(y0, y1, *y); wr = g(-105.6, -108.0, -110.4, -112.6); bl = (.045, .065, .14)
    c = west('RealMæglerne', y0, y1, P(win=[(wr, 1.2, 5.6, 7.6, 2, 3, P(s='seg', c=yc)), (wr, 1.2, 8.7, 10.3, 2, 3, P(s='seg', c=yc))], base=(.35, (.09, .085, .08)), band=[(10.9, .3, (.60, .50, .31), .2)], shop=[(.07 + .04, .39, *T('neutral', None, fr=wh, base=.75, top=3.3, door=None, pane=3.2, basec=wh)), (.665, .945, *T('neutral', None, fr=wh, base=.75, top=3.3, door=None, pane=3.2, basec=wh))], door=[(.045, .1, .85, 2.2, (.20, .10, .05))]), D=10.5, e=11.2, r=3.0, wall=yc, roof=TILE, side=(.66, .63, .56)); f = c.face(_at(LW, y1), _at(LW, y0)); L = f.L
    x = .53 * L; archwin(f, x, .15, 2.5, 1.5, wh, glass=GLASS)
    for a, b in ((.115, .385), (.67, .94)): f.rect(a * L, b * L, .8, 1.15, bl, .11); f.label((a + b) / 2 * L, .97, 1.9, .24, .13, 'RealMæglerne', '#ffffff')
    f.box(.30 * L, .74 * L, 3.75, 4.35, (.10, .115, .15), .12); f.label(.52 * L, 4.05, 3.8, .46, .15, 'REAL  RealMæglerne', '#ffffff'); add(c, ('RealMæglerne', 'butik', 'neutral', (-27.5, -109)))
    y0, y1 = -114.0, -129.0; g = lambda *y: wx(y0, y1, *y); sl = (.10, .11, .12)
    c = west('Langgade 22', y0, y1, P(), D=9.5, e=6.4, r=4.3, wall=rb, roof=TILE); f = c.face(_at(LW, y1), _at(LW, y0)); L = f.L; n = 13; timbered(f, 0, L, [(3.3, .25), (4.2, .15), (6.1, .3)], [i * (L - .2) / n + .1 for i in range(n + 1)], [])
    for x in (.10, .24, .40, .60, .80, .92): f.window(x * L, 4.35, 5.85, 1.5 if x in (.24, .40) else 1.1, 4, 3, wh, .06, .12)
    pr2 = (.36, .13, .08); gk = dict(fr=wh, base=.5, top=2.75, pane=2.0, fas=sl)
    shop(c, f, .02 * L, .15 * L, 'madvarer', awn=(.68, .68, .67), door=None, **gk); shop(c, f, .16 * L, .27 * L, 'madvarer', door=.5, **gk); shop(c, f, .28 * L, .44 * L, 'madvarer', awn=(.68, .68, .67), door=None, **gk)
    f.box(.155 * L, .275 * L, 2.95, 3.75, (.02, .045, .05), .28); f.label(.215 * L, 3.55, 1.5, .3, .31, 'Det Lille', '#2fd45a'); f.label(.215 * L, 3.2, 1.6, .3, .31, 'Grønne Køkken', '#2fd45a')
    f.rect(.47 * L, .55 * L, .1, 2.7, BLACK, .08); f.rect(.509 * L, .511 * L, .1, 2.7, (.10, .10, .10), .1); shop(c, f, .58 * L, .98 * L, 'gave', 'Papirlageret', fr=(.12, .125, .13), base=.5, top=2.75, door=.5, fas=(.13, .135, .14), pane=1.9, tw=2.8, basec=pr2)
    for x in (.58, .71, .85, .98): f.box(x * L - .2, x * L + .2, 0, 2.85, pr2, .14)
    add(c, ('Det Lille Grønne Køkken', 'mad', 'madvarer', (-25.5, -126)), ('Papirlageret', 'butik', 'gave', (-26.5, -117.5)))
    y0, y1 = -129.0, -139.4; ch = (.075, .08, .09)
    c = west("Jb's Cajun", y0, y1, P(frame=(.10, .115, .11), win=[(5, 1.05, 4.05, 5.45, 2, 2, P(c=wh))], area=[(.22, 1, 2.85, 3.55, ch)], shop=[(.24, .52, *T('madvarer', None, fr=wh, base=.35, top=2.7, door=None, pane=2.6)), (.55, .98, *T('madvarer', None, fr=ch, base=.75, top=2.7, door=.08, pane=2.8, basec=ch))], door=[(.10, .1, .95, 2.2, (.03, .03, .032))], text=[(.62, 3.2, 3.6, .42, .1, "Jb's Cajun & Creole Cuisine", '#efeae0')]), D=9, e=5.9, r=4.0, wall=wh, roof=TILE); add(c, ("Jb'S Cajun & Creole Cuisine", 'mad', 'madvarer', (-24.5, -134)))
    y0, y1 = -139.4, -145.9; dk = (.075, .082, .092); g = lambda *y: wx(y0, y1, *y)
    c = west('Nadia Lykke', y0, y1, P(gf=(3.35, dk), win=[(g(-140.4, -142.6, -144.9), 1.05, 4.7, 6.3, 2, 2, P(c=wh))], band=[(3.35, .16, wh), (3.95, .1, wh), (6.75, .3, wh, .2)] + [(z, .02, (.045, .05, .056), .03) for z in (.4, .8, 1.2, 1.6, 2.0, 2.4, 2.8)], shop=[(.10, .79, *T('frisor', None, fr=wh, base=.9, top=2.65, door=None, pane=2.3, basec=dk))], door=[(.90, .15, .85, 2.35, (.04, .042, .046))], text=[(.30, 3.05, 2.3, .34, .06, 'NADIA LYKKE', '#f2f2f2', '#2f353c'), (.62, 3.05, 1.6, .24, .06, 'ART OF HAIR', '#f2f2f2', '#2f353c')]), D=9.5, e=7.1, r=3.5, wall=wh, roof=TILE); add(c, ('Nadia Lykke', 'butik', 'frisor', (-23, -143)))
    y0, y1 = -145.9, -152.1; go = (.50, .36, .12)
    c = west('Kontoret', y0, y1, P(frame=(.16, .12, .09), win=[(3, 1.35, 4.55, 6.15, 4, 5, P(s='seg', c=B(.26, .08, .055)[:3]))], band=[(6.75, .3, B(.24, .075, .05), .18)], base=(.4, BLACK), shop=[(.05, .60, *T('bar', None, fr=(.022, .021, .02), base=.75, top=2.75, door=None, pane=1.7)), (.66, .92, *T('bar', None, fr=(.022, .021, .02), base=.5, top=2.75, door=.5, pane=1.5))]), D=10, e=7.1, r=3.5, wall=B(.30, .11, .075), roof=TILEB); f = c.face(_at(LW, y1), _at(LW, y0)); L = f.L
    c.slope([f.p(0, 3.25, .75), f.p(L, 3.25, .75), f.p(L, 3.85, .05), f.p(0, 3.85, .05)], TILE); c.quad([f.p(L, 3.2, .75), f.p(0, 3.2, .75), f.p(0, 3.2, .05), f.p(L, 3.2, .05)], wh)
    for x in (.02, .33, .63, .95): f.box(x * L, x * L + .14, 2.6, 3.2, BLACK, .6); f.box(x * L, x * L + .14, .4, 2.6, go, .12)
    f.label(.33 * L, 2.5, 1.7, .4, .15, 'Kontoret', '#d9ab4a'); f.label(.80 * L, 2.5, 1.1, .3, .15, 'Kontoret', '#d9ab4a'); add(c, ('Kontoret Nykøbing', 'mad', 'bar', (-21.8, -149)))
    y0, y1 = -152.1, -157.2; gd = (.17, .165, .16)
    c = west('Landsbankens Hus', y0, y1, P(win=[(3, 1.0, 5.0, 6.9, 2, 2, P(c=gd)), (3, 1.0, 8.0, 9.5, 2, 2, P(c=gd))], band=[(4.55, .2, gd, .2), (7.4, .14, gd), (10.0, .35, gd, .25)], area=[(.30, .74, 3.1, 3.55, (.10, .10, .10))], text=[(.5, 3.75, 2.6, .3, .1, 'LANDSBANKENS HUS', '#9a948a')]), D=10.5, e=10.3, r=3.0, wall=(.21, .205, .20), roof=SLATE); f = c.face(_at(LW, y1), _at(LW, y0)); archwin(f, f.L / 2, .05, 1.75, 2.7, (.12, .118, .115), glass=(.035, .034, .033)); add(c)
    y0, y1 = -157.2, -174.8; gy = (.36, .35, .33); f = None; n = 7
    c = west('Arbejdernes Landsbank', y0, y1, P(pil=[([i / n for i in range(n + 1)], .75, 0, 3.95, (.66, .66, .65)), ([i / n for i in range(n + 1)], .62, 4.2, 8.0, (.66, .66, .65))], band=[(3.98, .22, (.48, .47, .44), .2), (7.95, .5, (.62, .62, .60), .3), (8.45, .5, (.60, .60, .58), .14)], base=(.6, (.24, .235, .23))), D=10.5, e=8.9, r=2.8, wall=gy, roof=SLATE); f = c.face(_at(LW, y1), _at(LW, y0)); L = f.L
    for i in range(n + 1):
        x = min(max(i * L / n, .38), L - .38)
        for k in range(1, 9): f.rect(x - .375, x + .375, k * .44, k * .44 + .03, (.42, .42, .41), .11)
        for k in range(1, 9): f.rect(x - .31, x + .31, 4.2 + k * .42, 4.23 + k * .42, (.42, .42, .41), .11)
    for i in range(n):
        x = (i + .5) * L / n; archwin(f, x, 4.75, 6.4, 1.35, wh, bars=1); f.box(x - .1, x + .1, 7.0, 7.5, (.60, .60, .58), .14)
        if i < n - 1: archshop(c, f, x, .8, 2.6, 1.4, 'bank', (.58, .57, .54))
        else: archwin(f, x, .1, 2.6, 1.4, (.62, .62, .61), bars=2); f.box(x - .28, x + .28, 2.72, 3.12, (.60, .04, .05), .12)
    f.box(.46 * L, .73 * L, 3.62, 3.92, (.55, .60, .60), .16); f.box(.46 * L, .46 * L + .36, 3.6, 3.95, (.60, .04, .05), .18); f.label(.61 * L, 3.77, 3.8, .32, .19, 'Arbejdernes Landsbank', '#2a3140'); add(c, ('Arbejdernes Landsbank', 'bank', 'bank', (-19, -166)))
    yg, sn, wc = B(.40, .345, .235), (.42, .36, .28), (.22, .235, .26); ss = [(5.0, .1, (.50, .44, .35), .03), (5.95, .1, (.50, .44, .35), .03), (4.0, .22, sn), (7.0, .5, sn, .28)]; sw = lambda xs, w=1.35: [(xs, w, 4.4, 6.15, 3 if w > 1.2 else 2, 2, P(s='sur', c=sn))]; v = lambda **k: T('bar', None, **{**dict(fr=wc, base=.75, top=2.75, door=None, pane=2.9), **k}); gf_ = [(0, 1, 2.85, 3.95, (.40, .405, .42))]
    c = house('Little Vegas', [(-29, -186.9), (-18.2, -185.4), (-16.75, -183.7), _at(LW, -174.8)], [P(gf=(2.85, wc), area=gf_, win=sw(3), band=ss, shop=[(.60, .92, *v())]), P(gf=(2.85, wc), area=gf_, win=sw(1, 1.1), band=ss, shop=[(.12, .88, *v())], gable=[(.5, 2.2, 1.0, 'round', sn)]),
        P(gf=(2.85, wc), area=gf_, win=[(wx(-174.8, -184.7, -182.1, -176.6), 1.45, 4.4, 6.15, 3, 2, P(s='sur', c=sn)), (wx(-174.8, -184.7, -179.5), 1.05, 4.4, 6.15, 2, 2, P(s='sur', c=sn))], band=ss, shop=[(.29, .56, *v()), (.68, .97, *v())], door=[(.20, .05, 1.0, 2.45, (.03, .022, .022))], text=[(.42, 2.5, 1.9, .26, .16, 'SPILLEHAL', '#ffffff', '#123a22'), (.42, 1.75, 2.2, .55, .13, 'Little Vegas', '#d9ab4a')], dorm=[([.3, .72], 1.3, 1.4, 'seg', wh)])], D=8.5, e=7.5, r=3.2, wall=yg, roof=SLATE)
    add(c, ('Little Vegas', 'butik', 'bar', (-17.5, -180)))
    return H

HOUSES = jernbanegade() + oestergaagade() + hollandsgaard() + langgade()
# ways through to the car parks and yards behind the houses: kept open through the old block, and drawn as paths
LANES = [([(185.7, -145.2), (186.9, -134.2), (186.4, -132.0), (191.0, -98.6)], 2.0), ([(320.9, -186.2), (325.2, -175.2), (324.2, -171.3), (322.3, -168.5)], 1.7), ([(438.9, -244.2), (434.4, -254.2), (424.5, -265.5), (419.6, -272.0), (414.2, -287.7)], 1.6)] + [([(51.2, -49.2), (55.2, -48.0), (74.6, -41.9), (79.0, -37.0), (80.5, -33.0)], 2.0)]
LANES += [([(-12.5, -162.6), (-10.4, -162.35), (-.45, -161.0), (3.5, -162.0)], 2.0)]
YARDS = [(LANES[3][0], 5, (124, 119, 113)), (LANES[0][0], 6, (124, 119, 113)), (LANES[1][0], 6, (124, 119, 113)), ([(438, -246), (430, -258), (416, -266), (412, -284)], 13, (126, 116, 108))]
# parts of the mapped blocks that are open yards or lower than the block: nothing is put up there
CLEAR = [Polygon([(-18, -125), (14.5, -123), (14.5, -113.2), (26, -95), (26, -78.5), (-18, -78.5)]), Polygon([(41, -69.5), (63, -80), (72, -97), (72, -108), (58, -105), (45, -92)]), Polygon([(-15, -131), (18, -130), (18, -146), (22, -153), (22, -168), (12, -168), (12, -157), (1, -153), (-14, -154)]), Polygon([(-34, 4.2), (-24.4, 4.2), (-26.4, .7), (-25.8, -11.9), (-23.9, -29.2), (-24, -31.8), (-29, -31.8)])]
STRIP = unary_union(CLEAR + [h.clear for h in HOUSES if hasattr(h, 'clear')] + [Polygon(h.foot.exterior).buffer(.05, join_style=2) for h in HOUSES] + [LineString(p).buffer(w, cap_style=2, join_style=2) for p, w in LANES])
NAMES = {(p[0]) for h in HOUSES for p in h.pois} | {'Søstrene Grene Nykøbing Falster'}
taken = lambda name, p: name in NAMES and (min(JB.line.distance(Point(p)), OG.line.distance(Point(p))) < 26 or math.dist(p, (38, -128)) < 62 or any(q[0] == name and math.dist(q[3], p) < 45 for h in HOUSES for q in h.pois))
def cut(p):
    """the part of a block that is left behind the rebuilt houses"""
    if not p.intersects(STRIP) or p.intersection(STRIP).area < 4: return None
    q = p.difference(STRIP.buffer(.02)); q = q.buffer(-.6, join_style=2).buffer(.6, join_style=2); return [Polygon(g.exterior).simplify(.15) for g in (q.geoms if hasattr(q, 'geoms') else [q]) if g.area > 30]
