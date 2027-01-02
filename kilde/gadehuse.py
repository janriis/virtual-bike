# Streets rebuilt house by house from Street View. OpenStreetMap maps the old town as whole blocks; here the street side of a block is
# replaced by its real houses: width, storeys, colours, windows, gables, dormers, shop fronts and the gateways that lead to the yards behind.
# Pictures are only used as reference - no imagery is included. Heights are judged by eye.
# Jernbanegade: pictures from August 2018 (west of Tvaergade; Google also labels them July 2022, but they were taken in 2018) and October 2025 (the crossings at both ends). Shop names: OpenStreetMap, December 2026.
import json, math, os
from shapely.geometry import LineString, Point, Polygon
from shapely.prepared import prep
from shapely.ops import clip_by_rect, unary_union, substring
import sys
import huse
import enighedsvej
import gaabensevej, kraghave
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
    q = {'karn': [(.5, 0), (.5, .10), (.345, .12), (.315, .20), (.285, .36), (.27, .52), (.225, .72), (.16, .87), (.08, .97), (0, 1)], 'step': [(.5, 0), (.5, .3), (.33, .3), (.33, .62), (.17, .62), (.17, 1)], 'dutch': [(.5, 0), (.5, .12), (.44, .16), (.36, .30), (.32, .50), (.32, .60), (.24, .64), (.20, .86), (.11, .97), (.0, 1)], 'bell': [(.5, 0), (.42, .08), (.37, .22), (.345, .47), (.41, .5), (0, 1)], 'svai': [(.5, 0), (.45, .06), (.33, .30), (.27, .42), (.25, .42), (.25, .60), (.21, .80), (.12, .95), (0, 1)], 'shoulder': [(.5, 0), (.5, .25), (.34, .25), (.30, .55), (.19, .82), (0, 1)]}[kind]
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
    u = (.469, .8833); C2 = (369.0, -202.3); T19 = (C2[0] + u[0] * 19, C2[1] + u[1] * 19); T42 = (C2[0] + u[0] * 42.2, C2[1] + u[1] * 42.2); wt = lambda n: [([(i + .5) / n for i in range(n)], 1.15, 4.25, 5.9, 2, 2, P(s='sur', c=(.76, .75, .72)))]
    add(house('Tid & Stil', [F(229.3, N), (366.5, -203.1), C2, T19], [
        P(**tw, win=wt(4), band=[(3.45, .2, (.76, .75, .72)), (6.6, .28, (.76, .75, .72))], base=(.5, GREY), shop=[(.02, .98, *T('smykker', **ts))], dorm=[(4, 1.35, 1.7, 'seg', WHITE)]),
        P(cham=True, win=[(1, 1.2, 4.25, 5.9, 2, 2)], shop=[(.02, .98, *T('smykker', None, **{**ts, 'door': .5, 'pane': 9}))], text=[(.5, 3.2, 2.3, .55, .2, 'Tid & Stil', '#8a6a2a')], band=[(3.45, .2, (.76, .75, .72))], gable=[(.5, 2.55, 3.0, 'dutch', (.76, .72, .62), P(ring=.42, rz=1.45, trim=(.76, .75, .72)))]),
        P(**tw, win=wt(6), band=[(3.45, .2, (.76, .75, .72)), (6.6, .28, (.76, .75, .72))], base=(.5, GREY), shop=[(.02, .80, *T('smykker', **ts))], door=[(.92, .1, 1.1, 2.3, (.10, .10, .11))], dorm=[(4, 1.35, 1.7, 'seg', WHITE)])],
        D=9.5, e=6.9, r=3.4, wall=PINK, roof=(.23, .06, .045)), ('Tid & Stil', 'butik', 'smykker', (366, -205)))
    add(house('Tværgade, teglejendom', [(T19[0] + .02, T19[1] + .03), T42], [P(gf=(3.85, (.60, .545, .430)), base=(.5, (.16, .22, .30)), band=[(3.85, .25, (.72, .68, .58)), (12.3, .3, (.72, .68, .58))], win=[([.055, .17, .285, .40, .515, .63], 1.15, 1.2, 2.8, 2, 2, P(s='sur', c=(.66, .60, .48))), *[(8, 1.2, a, b, 2, 2) for a, b in (W1, W2, (10.1, 11.6))]], bay=[(.31, 2.4, 6.9, 12.2, RED, P(fl=[7.3, 10.1])), (.69, 2.4, 6.9, 12.2, RED, P(fl=[7.3, 10.1]))], door=[(.745, .1, 1.1, 2.5, (.10, .05, .03)), (.90, .0, 2.9, 2.5, (.045, .12, .26))])], D=9.5, e=12.7, r=3.0, wall=BROWN, roof=SLATE))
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
    add(house('Matas', [F(266.6, S_), (373.9, -216.3), (371.2, -217.2), (359.90, -237.86)], [
        P(quoin=(.4, 6.6, mw), win=[(4, 1.15, *W1, 2, 2, P(s='sur', c=mw))], band=[(3.55, .2, mw), (6.6, .25, mw)], shop=[(.06, .94, *T('apotek', 'matas', **{**ms_, 'fas': (.02, .10, .42)}, door=.75, tw=2.4))], dorm=[(2, 1.2, 1.5, 'flat', WHITE)]),
        P(cham=True, win=[(1, 1.1, *W1, 2, 2, P(s='sur', c=mw))], band=[(3.55, .2, mw), (6.6, .25, mw)], door=[(.5, .15, 1.2, 2.5, (.22, .10, .045))]),
        P(quoin=(.4, 6.6, mw), win=[(7, 1.15, *W1, 2, 2, P(s='sur', c=mw))], band=[(3.55, .2, mw), (6.6, .25, mw)], shop=[(.06, .94, *T('apotek', 'matas', **{**ms_, 'fas': (.02, .10, .42)}, door=None, tw=2.4))], dorm=[])],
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
    g_ = ogrow(E_, 85.3, 92.3, 'glashus', P(port=[(.43, .943, 8.1)], frame=LGREY), D=7.0, kind='flat', e=9.0, wall=cc); add(g_, poi('MetteF', 'toj', 90, E_)); f = g_.face(F(85.3, E_), F(92.3, E_)); fr_ = (.62, .63, .64)      # glass front up through the storeys, with the passage to the car park on its right
    f.rect(0, .5, 0, 8.6, cc, .1); f.box(6.6, 7.0, 0, 8.6, cc, .12, 0); f.box(0, 7.0, 8.1, 8.75, cc, .3, 0); f.rect(.5, 2.85, 2.9, 8.1, GLASS, .02); shop(g_, f, .5, 2.85, 'toj', fr=fr_, base=.12, top=2.9, door=None, pane=1.2)
    [f.box(.5, 2.85, z, z + .09, fr_, .12, .02) for z in (.05, 1.0, 1.95, 2.95, 4.2, 5.5, 6.8, 8.02)]; [f.box(x, x + .08, .05, 8.1, fr_, .12, .02) for x in (.5, 1.25, 2.0, 2.77)]; f.label(.95, 2.45, .75, .2, .13, 'METTE F', '#2b2e31')
    c_ = f.p(2.98, 0, .1)[:2]; q_ = [(c_[0] + .17 * math.cos(t * math.pi / 5), c_[1] + .17 * math.sin(t * math.pi / 5)) for t in range(10)]; g_.block(q_, 0, 8.1, fr_)
    v_ = g_.face(f.p(2.95, 0, -.1)[:2], f.p(3.2, 0, -3.0)[:2]); v_.rect(0, v_.L, .1, 8.0, GLASS, .02); [v_.box(0, v_.L, z, z + .08, fr_, .08, .02) for z in (.05, 1.0, 2.1, 2.95, 4.2, 5.5, 6.8)]; [v_.box(x, x + .07, .05, 8.0, fr_, .08, .02) for x in (.0, .95, 1.9, 2.8)]
    for d_, a_, b_ in ((3.0, f.p(2.9, 0, -3)[:2], f.p(6.6, 0, -3)[:2]), (6.9, f.p(2.9, 0, -6.9)[:2], f.p(6.6, 0, -6.9)[:2])):          # glazed screens above the way through
        for y_ in (g_.face(a_, b_), g_.face(b_, a_)): y_.rect(0, y_.L, 3.1, 8.1, GLASS, .02); [y_.box(0, y_.L, z, z + .09, fr_, .07, .02) for z in (3.02, 4.6, 6.4)]; [y_.box(x, x + .07, 3.1, 8.1, fr_, .07, .02) for x in (0, 1.2, 2.4, 3.6)]
    g_.parts = [Polygon([f.p(0, 0, 0)[:2], f.p(2.8, 0, 0)[:2], f.p(2.8, 0, -7)[:2], f.p(0, 0, -7)[:2]])]             # the slim pier on the right is left out, so that the bike does not catch on it
    f.box(2.95, 6.9, 2.75, 3.1, (.70, .71, .72), .42, .1); [g_.quad(p_, (.55, .56, .57)) for p_ in ([f.p(2.95, 2.75, .1), f.p(6.9, 2.75, .1), f.p(6.9, 2.75, .42), f.p(2.95, 2.75, .42)], [f.p(2.95, 2.75, .42), f.p(6.9, 2.75, .42), f.p(6.9, 2.75, .1), f.p(2.95, 2.75, .1)])]
    wc = (.76, .76, .75); bk = (.045, .045, .05)
    add(ogrow(E_, 92.3, 98.8, 'huset med søjlerne', P(area=[(.04, .96, 4.6, 6.4, (.60, .60, .58))], pil=[([.05, .23, .41, .59, .77, .95], .24, 4.6, 6.4, wc)], band=[(4.2, .4, bk, .3), (6.4, .55, bk, .3), (7.25, .1, bk, .25)], win=[(5, .55, 6.98, 7.22, 5, 1, P(c=bk, f=wc))],
        shop=[(.02, .98, *T('toj', 'CREME FRAICHE', fr=bk, base=.3, door=.5, fas=(.74, .74, .73), awn=(.03, .03, .032), fg='#1b1c1e', tw=4.2))], text=[(.5, 6.68, 1.3, .3, .34, 'MCMXV', '#b9a064', '#0c0c0d')]), kind='flat', D=5.6, e=7.4, wall=bk), poi('Creme Fraiche', 'toj', 95.5, E_))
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
    aw = (.64, .64, .67); rd = (.50, .035, .03); ab = lambda n, **k: P(win=[(n, 1.95 + k.pop('x', 0), a, b, 4, 2, P(c=aw)) for a, b in ((5.1, 7.9), (9.5, 11.2), (12.5, 14.2))], band=[(15.3, .2, (.50, .50, .52))], base=(.4, (.05, .05, .055)), **k)
    fr = dict(fr=(.62, .62, .64), base=.45, top=2.55, fas=rd, post=.35, pane=3.0)
    c = house('Bog & idé', [(44.7, -51.2), (37.1, -26.6), (18.4, -28.6)], [
        ab(9, shop=[(.13, .97, *T('gave', 'Bog & idé', **fr, door=.17, tw=2.8))], door=[(.06, .1, 1.6, 2.5, (.10, .11, .12))]), ab(5, x=.55, shop=[(a, b, *T('gave', 'Bog & idé' if i == 1 else None, **fr, door=None, tw=2.2)) for i, (a, b) in enumerate(((.03, .18), (.22, .38), (.42, .57)))] + [(.61, .77, *T('gave', None, **{**fr, 'base': .1}, door=.5)), (.82, .97, *T('gave', None, **fr, door=None))])], kind='flat', D=11, e=15.6, wall=aw)
    storey(c, [(43.1, -49.6), (36.5, -28.6), (20.2, -30.4), (19.5, -37.6), (30.4, -36.6), (35.9, -51.8)], 15.5, 18.1, (.12, .125, .135)); add(c, ('Bog & idé', 'butik', 'gave', (41, -39)))
    # the south side of Torvet, left to right (2018 and 2019 pictures; the shops also in OpenStreetMap, December 2026, and ungthaar.dk's sign in September 2025)
    st_, dk = (.66, .60, .47), (.045, .05, .065); yw = lambda a, b: [([.12, .36, .79], 2.15, a, b, 3, 1, P(c=dk)), ([.585], 1.1, a, b, 1, 1, P(c=dk))]
    c = house('Torvet, Yaki Sushi', [(18.4, -28.6), (4.2, -30.2)], [P(win=yw(6.2, 8.05) + yw(9.65, 11.3) + [([.12, .8], 2.15, 3.55, 5.3, 2, 1, P(c=dk)), ([.585], 1.0, 3.6, 5.1, 1, 1, P(c=dk))], band=[(12.6, .22, (.20, .13, .09), .28)], base=(.4, (.20, .19, .18)),
        shop=[(.04, .50, *T('restaurant', None, fr=dk, base=.3, top=2.8, door=.6, pane=2.2)), (.56, .96, *T('slik', 'SlikParadiset', fr=dk, base=.3, top=2.55, door=.5, fas=(.70, .70, .68), fg='#b3122b', tw=3.0))], text=[(.38, 5.74, 2.0, .6, .09, 'YAKI', '#a3161c'), (.72, 5.74, 2.4, .6, .09, 'SUSHI', '#a3161c')])],
        kind='flat', D=11, e=12.75, wall=st_); add(c, ('Yaki Sushi', 'mad', 'restaurant', (13.5, -27.5)), ('SlikParadiset', 'butik', 'slik', (7.5, -28)))
    gw, gf = (.66, .67, .69), (.36, .38, .42); xs = [(4.2 - x) / 15.7 for x in (2.9, .1, -2.8, -5.2, -7.6, -10.0)]
    c = house('Torvet, ungthaar.dk', [(4.2, -30.2), (-11.45, -31.5)], [P(win=[(xs, 1.15, 4.6, 6.35, 2, 2, P(s='sur', c=gf))], band=[(3.65, .16, gf), (6.85, .3, gw, .22)], base=(.45, (.30, .31, .34)), shop=[(x - .05, x + .05, *T('frisor', None, fr=gf, base=.55 if i != 2 else .1, top=2.9, door=.5 if i == 2 else None, post=.1)) for i, x in enumerate(xs)],
        text=[(.47, 3.28, 2.8, .5, .1, 'ungthaar.dk', '#15181f')], dorm=[([.10, .43, .72], 1.3, 1.5, 'tri', (.70, .70, .69))])], D=9.5, e=7.1, r=4.6, wall=gw, roof=(.30, .155, .10)); add(c, ('ungthaar.dk', 'butik', 'frisor', (-2.8, -29)))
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
    add(house('Din Tøjmand', [(117.4, -164.0), (123.9, -148.1), F(130.9, V_)], [dn(12, [(.03, .97, *T('toj', None, **dk, door=None))]), dn(14, [(.01, .30, *T('toj', None, **dk, door=.4)), (.31, .99, *T('toj', 'DIN TØJMAND', **dk, door=None, tw=3.6))])], kind='flat', D=11, e=10.7, wall=wz, side=B(.40, .135, .075)), poi('Din Tøjmand', 'toj', 140, V_))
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
    pa = [(5.0, .22, wh), (8.75, .45, wh, .3)]
    c = house('Taskehuset', [(-7.5, -3.2), (-8.45, 1.25), (-10.9, 3.65), (-24.4, 3.9), (-26.4, .7), (-25.8, -11.9)], [
        P(win=[([.3, .72], 1.05, 5.72, 7.75, 2, 2, tw)], band=pa, pil=[([.04, .96], .5, 0, 8.8, wh)], shop=[(.14, .46, *T('sko', None, **{**fs, 'base': .1}, door=.5, arch=True)), (.56, .88, *T('sko', None, **{**fs, 'base': .1}, door=.5))], text=[(.66, 3.75, 1.7, .32, .08, 'TASKER', '#f4f0ea')], dorm=[([.5], 1.2, 1.5, 'tri', wh)]),
        P(cham=True, win=bal(1), band=pa, pil=[([.05, .95], .4, 3.9, 8.8, wh)], shop=[(.16, .84, *T('sko', None, **fs, door=.5))], text=[(.5, 4.2, 1.9, .4, .08, 'Taskehuset', '#f4f0ea')]),
        P(win=bal(5), band=[(5.0, .22, wh), (8.75, .45, wh, .3)], pil=[([0, 1], .75, 3.9, 8.8, wh)], shop=[(.02, .55, *T('sko', None, **fs, door=None)), (.58, .97, *T('sko', None, **{**fs, 'pane': 2.2}, door=None))], text=[(.3, 4.3, 2.6, .55, .08, 'Taskehuset', '#f4f0ea')], dorm=[(3, 1.25, 1.5, 'tri', wh)]),
        P(win=bal(1), band=[(5.0, .22, wh), (8.75, .45, wh, .3)], shop=[(.04, .96, *T('sko', None, **fs, door=.5))], text=[(.5, 4.35, 2.0, .5, .08, 'Taskehuset', '#f4f0ea')]),
        P(win=bal(4), band=[(5.0, .22, wh), (8.75, .45, wh, .3)], pil=[([0, 1], .75, 3.9, 8.8, wh)], shop=[(.02, .32, *T('sko', None, **fs, door=None)), (.38, .97, *T('sko', None, **fs, door=None))], text=[(.6, 4.35, 2.4, .6, .08, 'Taskehuset', '#f4f0ea')], dorm=[(3, 1.25, 1.5, 'tri', wh)])],
        D=7.6, e=9.2, r=3.2, wall=rd, roof=SLATE)
    for a, b, n in (((-10.9, 3.65), (-24.4, 3.9), 5), ((-8.45, 1.25), (-10.9, 3.65), 1), ((-24.4, 3.9), (-26.4, .7), 1), ((-26.4, .7), (-25.8, -11.9), 4)):      # white lattice panels under the windows, small brackets under the cornice
        f = c.face(a, b)
        for i in range(n):
            x = (i + .5) * f.L / n; f.rect(x - .7, x + .7, 5.22, 5.62, wh, .05)
            for j in range(4): f.rect(x - .62 + j * .33, x - .38 + j * .33, 5.28, 5.56, rd, .06)
        for i in range(int(f.L / .55)): f.box(.2 + i * .55, .42 + i * .55, 8.45, 8.75, wh, .2)
    add(c, ('Taske huset', 'butik', 'sko', (-24, -1)))
    # the west side of Torvet, left to right (pictures of 2018 and 2019, the shops from OpenStreetMap, December 2026)
    bg, bk, tt = (.60, .61, .63), (.05, .05, .055), (.30, .31, .335); bw = P(c=(.74, .74, .73))
    c = house('Torvet, Bogholdergaarden', [(-14.2, -27.9), (-3.7, -22.7), (-6.0, -10.8)], [
        P(win=[([.2, .5, .8], 1.1, 4.7, 6.3, 2, 2, bw)], band=[(7.1, .28, wh, .2)], base=(.4, tt)),
        P(win=[([.12, .35, .67, .87], 1.15, 4.1, 6.2, 2, 3, bw)], band=[(7.1, .28, wh, .2)], base=(.3, tt), shop=[(.06, .24, *T('slik', None, fr=(.10, .07, .05), base=.5, top=2.9, door=None)), (.27, .41, *T('slik', None, fr=(.10, .07, .05), base=.1, top=2.9, door=.5)), (.44, .66, *T('slik', None, fr=(.10, .07, .05), base=.5, top=2.9, door=None))],
          door=[(.86, .15, 1.15, 2.35, (.66, .66, .66))], text=[(.5, 6.72, 6.2, .36, .08, 'BOGHOLDERGAARDEN', '#22252b'), (.35, 3.25, 2.6, .36, .08, 'Is og pølser', '#22252b')], dorm=[([.36, .72], 1.3, 1.6, 'tri', wh)])], D=9.4, e=7.4, r=4.5, wall=bg, roof=TILE, side=tt)
    f = c.face((-3.7, -22.7), (-6.0, -10.8)); L = f.L; f.box(.5, L * .97, 3.62, 3.82, tt, 1.5); [c.quad(q_, tt) for q_ in ([f.p(.5, 3.62, 0), f.p(L * .97, 3.62, 0), f.p(L * .97, 3.62, 1.5), f.p(.5, 3.62, 1.5)], [f.p(.5, 3.62, 1.5), f.p(L * .97, 3.62, 1.5), f.p(L * .97, 3.62, 0), f.p(.5, 3.62, 0)])]                                                        # the balcony with its steel railing
    for z in (4.2, 4.5, 4.8): f.box(.5, L * .97, z, z + .03, (.34, .35, .37), 1.5, 1.46)
    for i in range(9): x = .5 + i * (L * .97 - .55) / 8; f.box(x, x + .05, 3.8, 4.85, (.34, .35, .37), 1.5, 1.45)
    for x in (.5, L * .97 - .04): [f.box(x, x + .04, z, z + .03, (.34, .35, .37), 1.5, .02) for z in (4.5, 4.8)]
    add(c, ('Is og pølser', 'mad', 'slik', (-2.5, -17)))
    c = house('Torvet, Momses smørrebrød', [(-6.0, -10.8), (-7.5, -3.2)], [P(win=[([.27], 2.7, 5.15, 6.95, 1, 1, P(c=(.60, .62, .64))), ([.78], 3.0, 5.15, 6.95, 1, 1, P(c=(.60, .62, .64)))], band=[(4.55, .16, wh), (8.0, .2, wh, .12)], base=(.35, bk), shop=[(.04, .93, *T('restaurant', 'Momses smørrebrød', fr=bk, base=.35, top=2.95, door=.62, fas=wh, fg='#22252b', awn=(.72, .72, .71), pane=2.0, tw=3.6))])],
        kind='flat', D=10, e=8.5, wall=wh); add(c, ('Momses smørrebrød', 'mad', 'restaurant', (-5.5, -7)))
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
    A, B1, C, D_ = _at(LineString([(-38.9, 3.2), (-35.6, -13.5)]), -3.9), (-38.9, 3.2), (-54.4, 2.6), _at(LineString([(-38.9, 3.2), (-35.6, -13.5)]), -13.45)
    c = house('Czarens Hus', [A, B1, C], [P(), P()], D=7.4, e=6.5, r=4.6, wall=rb, roof=(.27, .085, .05)); rails = [(.12, .22), (1.28, .16), (3.0, .3), (3.5, .2), (4.15, .15), (6.2, .3)]
    for a, b, up, lo, n in ((A, B1, (.18, .36, .58), (.07, .22, .40, .59, .82), 6), (B1, C, (0.142, 0.303, 0.523, 0.606, 0.839, 0.916), (0.071, 0.155, 0.239, 0.439, 0.523, 0.600, 0.684, 0.832, 0.897), 14)):
        f = c.face(a, b); L = f.L; timbered(f, 0, L, rails, [i * (L - .2) / n + .1 for i in range(n + 1)], [(.34, 1.28), (3.7, 4.15)])
        for x in up: f.window(x * L, 4.35, 5.95, .95, 4, 3, wh, .06, .12)
        for x in lo: f.window(x * L, 1.45, 2.95, 1.05, 4, 4, wh, .055, .12)
    add(c, ('Czarens Hus', 'mad', 'restaurant', (-39, -1)))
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

SW = LineString([(-42.1, 11.9), (-45.1, 33.2), (-47.3, 35.1), (-48.3, 40.2), (-52.8, 102.2), (-55.3, 121.5), (-65.2, 163.5), (-68.0, 172.8), (-73.6, 184.6), (-83.4, 199.2), (-88.6, 205.8), (-97.9, 220.2)])
SE = LineString([(-36.5, 28.3), (-41.7, 67.8), (-46.0, 115.4)])
SN = LineString([(-31.7, 133.1), (-46.3, 153.6), (-57.9, 174.1), (-62.6, 184.9), (-79.7, 224.8)])
def _aty(l, y):                                          # the point on a street line at height y (the line runs north)
    for a, b in zip(l.coords, l.coords[1:]):
        if a[1] <= y <= b[1]: t = (y - a[1]) / (b[1] - a[1]); return (a[0] + (b[0] - a[0]) * t, y)
    return l.coords[0][:2] if y < l.coords[0][1] else l.coords[-1][:2]
def segshop(h, f, x, w, z0, zs, rise, k, frame, surround=None):
    """shop window under a low segment arch"""
    arc = lambda r, u: [(x + (r / (w / 2)) * w / 2 * math.cos(a), zs + (rise + u) * math.sin(a)) for a in [math.pi * i / 10 for i in range(11)]]
    if surround: f.poly([(x - w / 2 - .2, z0 - .1), (x + w / 2 + .2, z0 - .1)] + arc(w / 2 + .2, .2), surround, .04)
    f.poly([(x - w / 2, z0), (x + w / 2, z0)] + arc(w / 2, 0), frame, .06); f.poly(arc(w / 2 - .1, -.1), GLASS, .08)
    q = lambda s_, z: f.p(s_, z, .09); a, b = x - w / 2 + .1, x + w / 2 - .1; h.glass([q(a, z0 + .1), q(b, z0 + .1), q(b, zs - .06), q(a, zs - .06)], k, (.13, .15, .13 + .3 * w, .73)); f.rect(x - .03, x + .03, z0, zs + rise - .05, frame, .11)
def ivy(c, p, r, z0, z1, n=70, seed=1):
    """climbing plant round the point p: small leaf patches turned every way"""
    import random; R_ = random.Random(seed)
    for _ in range(n):
        a = R_.random() * 2 * math.pi; z = z0 + (z1 - z0) * R_.random(); d = r * (.55 + .45 * R_.random()) * (1 - .35 * (z - z0) / (z1 - z0)); x, y = p[0] + d * math.cos(a), p[1] + d * math.sin(a); w, h_, t = .1 + .1 * R_.random(), .1 + .12 * R_.random(), .12 * (R_.random() - .5); u = a + math.pi / 2 + (R_.random() - .5)
        ux, uy = math.cos(u) * w, math.sin(u) * w; g = R_.random(); q = [(x - ux, y - uy, z - h_), (x + ux, y + uy, z - h_ + t), (x + ux * .7 + math.cos(a) * .06, y + uy * .7 + math.sin(a) * .06, z + h_), (x - ux * .7, y - uy * .7, z + h_ - t)]; col = (.035 + .05 * g, .085 + .09 * g, .02 + .025 * g); c.quad(q, col); c.quad(q[::-1], col)
def slotsgade():
    """Slotsgade from Torvet to the square at Rosenvaenget. North of Slotsgade 16 from pictures of September 2025; the south end from August 2018, checked against 2025 pictures taken from both ends"""
    H = []; add = lambda h, *pois: (H.append(h), setattr(h, 'pois', list(pois)))
    wh, lg, gl = (.72, .72, .70), (.46, .47, .48), dict(frame=(.10, .11, .12))
    def west(name, y0, y1, seg, **kw): return house(name, [_aty(SW, y0), _aty(SW, y1)], [seg], **kw)        # y0 = south end
    def east(name, y0, y1, seg, l=SE, **kw): return house(name, [_aty(l, y1), _aty(l, y0)], [seg], **kw)
    wx = lambda y0, y1, *ys: [(y - y0) / (y1 - y0) for y in ys]; ex = lambda y0, y1, *ys: [(y1 - y) / (y1 - y0) for y in ys]
    wf = lambda c, y0, y1: c.face(_aty(SW, y0), _aty(SW, y1)); ef = lambda c, y0, y1, l=SE: c.face(_aty(l, y1), _aty(l, y0))
    # ================================================================ west side, south to north
    # --- the baroque corner house of Nordea: brick between tall white pilasters on a grey channelled ground floor, shell brackets, curved gable over the door
    rb, gg, st = B(.33, .125, .08), (.235, .22, .20), (.66, .65, .62); P0, P1, P2, P3, P4 = (-76.9, 7.8), (-43.9, 9.5), (-42.1, 11.9), (-45.1, 33.2), (-47.3, 35.1)
    c = house('Nordea hjørnehus', [P0, P1, P2, P3], [P(), P(cham=True), P()], D=11, e=10.8, r=3.8, wall=rb, roof=SLATE, side=(.50, .45, .33))
    dk = (.035, .035, .037)
    def bay(f, x, w, big=True, gd=None):                  # one window axis; gd = width of the ground-floor window
        for z0, z1, s_ in ((4.85, 7.05, 1), (8.0, 9.75, 0)):
            f.rect(x - w / 2 - .2, x + w / 2 + .2, z0 - .22, z1 + .2, st, .06); f.poly([(x - w / 2 - .1, z0 - .2), (x, z0 - .62), (x + w / 2 + .1, z0 - .2)], st, .08)
            if s_: f.poly([(x + (w / 2 + .26) * math.cos(a), z1 + .18 + .42 * math.sin(a)) for a in [math.pi * i / 8 for i in range(9)]], st, .1)
            f.window(x, z0, z1, w, 2, 2, wh, .09, .1)
        if gd: f.rect(x - gd / 2 - .1, x + gd / 2 + .1, 1.0, 3.35, dk, .05); q = lambda s_, z: f.p(s_, z, .08); c.glass([q(x - gd / 2, 1.1), q(x + gd / 2, 1.1), q(x + gd / 2, 3.25), q(x - gd / 2, 3.25)], 'bank', (.13, .15, .13 + .62 * gd, .73) if gd < 2.3 else (.13, .15, 1.55, .73))
    def dressing(f, L, pil):                              # channelled ground floor, cornice and pilasters
        f.rect(0, L, 0, 3.8, gg, .02); f.box(0, L, 3.8, 4.1, st, .16); f.box(0, L, 10.35, 10.85, st, .35)
        for i in range(9): f.rect(0, L, .5 + i * .4, .53 + i * .4, (.10, .095, .09), .03)
        for x in pil:
            f.box(x - .42, x + .42, 4.1, 10.35, st, .12); f.box(x - .5, x + .5, 4.05, 4.45, st, .2); f.box(x - .5, x + .5, 10.0, 10.4, st, .2)
            for w, z0, z1, d in ((.8, 3.35, 3.8, .3), (.6, 3.0, 3.35, .24), (.3, 2.75, 3.0, .16)): f.box(x - w / 2, x + w / 2, z0, z1, st, d)
    f = c.face(P0, P1); L = f.L; pil = [.5, 4.0, 12.0, 17.0, 21.7, 28.6, L - .45]; dressing(f, L, pil)
    for x in (2.2, 6.0, 8.0, 10.1, 13.6, 15.5, 18.4, 20.3, 23.0, 25.2, 27.2, 30.6): bay(f, x, 1.15, gd=1.25 if x < 22 else 1.5)
    for i in range(14): f.rect(1.5 + i * 2.25, 2.6 + i * 2.25, .15, .6, (.17, .19, .18), .05)
    f = c.face(P1, P2); dressing(f, f.L, []); bay(f, f.L / 2, 1.2, gd=1.5)
    f = c.face(P2, P3); L = f.L; m = L / 2; dressing(f, L, [.5, m - 1.75, m + 1.75, L - .5])
    for x, g in ((2.5, 2.7), (5.0, 0), (7.4, 1.7), (L - 7.4, 1.5), (L - 5.0, 0), (L - 2.5, 1.7)): bay(f, x, 1.2, gd=g or None)
    bay(f, m, 1.1); f.poly([(m - .95, 0), (m + .95, 0)] + [(m + .95 * math.cos(a), 2.5 + .95 * math.sin(a)) for a in [math.pi * i / 10 for i in range(11)]], st, .1); f.poly([(m - .7, .1), (m + .7, .1)] + [(m + .7 * math.cos(a), 2.5 + .7 * math.sin(a)) for a in [math.pi * i / 10 for i in range(11)]], (.24, .06, .03), .12); f.rect(m - .02, m + .02, .1, 3.1, BLACK, .13)
    q = [(m + 2.2 * math.cos(a), 10.85 + 2.0 * math.sin(a)) for a in [math.pi * i / 12 for i in range(13)]]; f.poly(q, st, .3); f.poly([(m + (x - m) * .8, 10.85 + (z - 10.85) * .8) for x, z in q], rb, .33); f.box(m - .5, m + .5, 11.2, 12.0, st, .42)
    c.slope([f.p(m - 2.2, 10.85, .3), f.p(m, 12.8, .3), f.p(m, 12.8, -3), f.p(m - 2.2, 10.85, -.1)], SLATE); c.slope([f.p(m, 12.8, .3), f.p(m + 2.2, 10.85, .3), f.p(m + 2.2, 10.85, -.1), f.p(m, 12.8, -3)], SLATE)
    dress(c, f, P(dorm=[([.12, .26, .74, .88], 1.2, 1.35, 'seg', wh, P(rc=SLATE))]), 10.8, 3.8, lambda t: 10.8 + 3.8 / 5.5 * t, lambda z: (z - 10.8) / (3.8 / 5.5), rb, SLATE, 'saddle')
    q = lambda x: f.p(x, 1.6, .12); g_ = (.08, .10, .30); f.rect(L - 3.0, L - 2.0, 1.0, 2.35, lg, .11); f.rect(L - 3.0, L - 2.0, 2.05, 2.35, g_, .13); f.rect(L - 2.8, L - 2.25, 1.5, 1.95, dk, .13)            # cash machine
    f = c.face(P3, P4); f.rect(0, f.L, 0, 10.8, rb, .0); dressing(f, f.L, []); bay(f, f.L / 2 + .2, 1.1); c.lid([P3, P4, (-46.4, 32.8)], 10.8, SLATE, True); f.rect(1.2, 2.0, 1.0, 2.3, lg, .06); f.rect(1.2, 2.0, 2.0, 2.3, g_, .08)
    add(c, ('Nordea', 'bank', 'bank', (-47.5, 37)))
    # --- glass link with the entrance under a dark curved canopy
    y0, y1 = 35.1, 39.5; a, b = P4, _aty(SW, y1); bz = (.05, .04, .035)
    c = house('Nordea indgang', [a, b], [P(shop=[(.04, .96, *T('bank', None, fr=bz, base=.1, top=3.0, door=.5, pane=1.2))])], kind='flat', D=9, e=8.6, wall=bz); f = c.face(a, b); L = f.L
    for i in range(4):
        for j in range(3): f.rect(.12 + i * (L - .2) / 4, (i + 1) * (L - .2) / 4 + .04, 3.75 + j * 1.55, 5.22 + j * 1.55, GLASS, .04)
    f.box(-.4, L + 1.6, 3.1, 3.55, bz, 2.0); f.box(-.5, 1.5, 3.0, 3.75, (.12, .10, .09), 2.1); f.label(.5, 3.38, 1.5, .5, 2.14, 'Nordea', '#1a1a78', '#e4e6ec'); add(c)
    y0, y1 = 39.5, 50.6; nb = B(.44, .14, .075); g = lambda *y: wx(y0, y1, *y); w6 = [.075 + i * .17 for i in range(6)]; bs = (.40, .37, .33)
    c = west('Nordea', y0, y1, P(frame=(.13, .06, .04), win=[(w6, 1.15, 4.85, 6.0, 1, 1, P(c=bs)), (w6, 1.15, 7.55, 8.65, 1, 1, P(c=bs))], area=[(a, b, z, z + .16, bs) for x in w6 for a, b in ((x - .065, x + .065),) for z in (6.05, 8.7)], band=[(9.45, .2, B(.34, .10, .055), .12)]), D=11, e=9.7, r=2.8, wall=nb, roof=TILEB); f = wf(c, y0, y1); L = f.L
    for x in (.18, .5, .82): segshop(c, f, x * L, 2.75, .6, 2.45, .45, 'bank', (.10, .055, .04), (.30, .08, .045))
    f.label(.44 * L, 3.75, 2.5, .62, .08, 'Nordea', '#16166e'); add(c)
    # --- Slotsgade 5: Røde Kors and the gallery
    y0, y1 = 50.6, 70.5; gr = (.40, .41, .43); g = lambda *y: wx(y0, y1, *y); fr = dict(fr=(.20, .21, .22), base=.55, top=2.6, basec=(.24, .10, .06), pane=2.8)
    c = west('Slotsgade 5', y0, y1, P(win=[(g(52.6, 54.7, 57.2, 59.5, 62.1, 64.6, 67.1, 69.1), 1.1, 3.95, 5.35, 1, 2, P(c=gr))], band=[(5.85, .3, (.50, .51, .53), .2)], shop=[(g(51.4)[0], g(60.2)[0], *T('genbrug', None, **fr, door=.47)), (g(63.9)[0], g(69.7)[0], *T('kultur', None, **fr, door=.45))],
        door=[(g(62.1)[0], .15, 1.0, 2.35, (.15, .155, .16))], text=[(g(55.6)[0], 3.1, 3.0, .5, .07, 'RØDE KORS', '#c8202a'), (g(58.6)[0], 3.1, 1.7, .5, .07, 'BUTIK', '#23262a'), (g(66.8)[0], 3.0, 2.8, .36, .07, 'Voss & Keller', '#23262a')], dorm=[(g(54.5, 58.7, 67.3), 1.5, 1.45, 'tri', (.09, .09, .10), P(rc=SLATE))]), D=7.3, e=6.1, r=3.0, wall=gr, roof=TILE); f = wf(c, y0, y1)
    for y in (53.0, 58.7): x = g(y)[0] * f.L; f.rect(x - .32, x + .32, 1.35, 1.57, (.62, .03, .03), .12); f.rect(x - .11, x + .11, 1.14, 1.78, (.62, .03, .03), .12)
    x = .25; f.box(x - .06, x + .06, 2.6, 3.3, (.62, .03, .03), .75, .1); f.box(x - .06, x + .06, 2.85, 3.05, (.62, .03, .03), .95, 0); add(c, ('Røde Kors Butik', 'genbrug', 'genbrug', (-49.5, 56)), ('Voss & Keller - Galleri', 'butik', 'kultur', (-50, 66.5)))
    # --- Slotsgade 7: the long brick range with a gateway in the south pavilion
    y0, y1 = 70.5, 102.8; rn = B(.29, .12, .075); so = (.24, .20, .165); g = lambda *y: wx(y0, y1, *y); mid = [77.2 + i * 1.79 for i in range(12)]; w_ = P(c=so)
    c = west('Slotsgade 7', y0, y1, P(win=[(g(*mid, 100.5), 1.05, 2.75, 4.6, 4, 4, w_), (g(73.2, *mid, 100.5), 1.05, 5.75, 7.6, 4, 4, w_)], band=[(5.15, .28, so, .08), (8.75, .2, so, .14), (9.15, .3, so, .3)], base=(.75, (.17, .155, .14)), pil=[(g(71.1, 75.3, 98.5, 102.3), .95, 0, 8.75, rn)], dorm=[([.03 + i * .0725 for i in range(14)], 1.5, 1.4, 'flat', wh, P(nx=3, cap=(.13, .24, .20)))]), kind='mansard', D=12, e=9.4, r=3.3, wall=rn, roof=TILE); f = wf(c, y0, y1); X = lambda y: g(y)[0] * f.L
    for y in (*mid, 100.5):                              # barred cellar windows
        x = X(y); f.rect(x - .55, x + .55, .85, 1.5, (.03, .03, .03), .05)
        for i in range(6): f.rect(x - .5 + i * .19, x - .47 + i * .19, .85, 1.5, (.16, .16, .16), .06)
    for y in (71.1, 75.3, 98.5, 102.3): x = X(y); f.poly([(x + .42 * math.cos(a), 8.1 + .3 * math.sin(a)) for a in [math.pi * i / 8 for i in range(16)]], so, .14); f.box(x - .47, x + .47, 7.45, 7.6, so, .14)
    for y, op in ((73.2, 1), (100.5, 0)):
        x = X(y); arc = lambda r: [(x + r * math.cos(a), 3.35 + r * math.sin(a)) for a in [math.pi * i / 12 for i in range(13)]]
        if op: f.poly([(x - 1.5, 0), (x + 1.5, 0)] + arc(1.5), B(.22, .085, .055), .03); f.poly([(x - 1.25, 0), (x + 1.25, 0)] + arc(1.25), (.03, .055, .05), .05); f.poly(arc(1.12), GLASS, .06); f.rect(x - .02, x + .02, 0, 3.2, BLACK, .07); f.box(x - 1.25, x + 1.25, 3.2, 3.36, (.03, .055, .05), .1)
        for i in range(1, 6 if op else 1): a = math.pi * i / 6; f.poly([(x - .03, 3.4), (x + .03, 3.4), (x + 1.1 * math.cos(a) + .03, 3.4 + 1.1 * math.sin(a)), (x + 1.1 * math.cos(a) - .03, 3.4 + 1.1 * math.sin(a))], wh, .07)
        if not op:
            for t0, t1 in zip([math.pi * i / 12 for i in range(12)], [math.pi * i / 12 for i in range(1, 13)]): f.poly([(x + 1.5 * math.cos(t0), 3.6 + 1.5 * math.sin(t0)), (x + 1.5 * math.cos(t1), 3.6 + 1.5 * math.sin(t1)), (x + 1.25 * math.cos(t1), 3.6 + 1.25 * math.sin(t1)), (x + 1.25 * math.cos(t0), 3.6 + 1.25 * math.sin(t0))], B(.22, .085, .055), .03)
    x = X(75.3); f.box(x - .05, x + .05, 3.35, 3.45, BLACK, 1.0, .1); f.box(x - .2, x + .2, 3.4, 4.0, (.02, .20, .09), 1.2, .8); f.box(x - .28, x + .28, 4.0, 4.1, BLACK, 1.28, .72); add(c)         # the green lamp by the gate
    # --- Slotsgade 9
    y0, y1 = 102.8, 121.5; g = lambda *y: wx(y0, y1, *y); w8 = g(104.4, 106.9, 109.1, 111.1, 113.3, 115.5, 117.7, 119.9); fr = dict(fr=(.60, .60, .60), base=.4, top=2.75, basec=(.28, .29, .31), fas=wh, post=.1); md = '#d23a44'
    c = west('Slotsgade 9', y0, y1, P(win=[(w8, 1.15, 4.95, 6.75, 2, 2), (w8, 1.15, 7.95, 9.15, 2, 2)], band=[(4.6, .2, (.30, .31, .33), .12), (3.6, .04, lg, .04), (9.7, .25, wh, .2)], base=(.35, (.28, .29, .31)), area=[(g(103.6)[0], g(110.2)[0], 0, 2.9, (.10, .10, .105))], shop=[(g(103.8)[0], g(106.4)[0], *T('neutral', None, **fr, door=None)), (g(106.6)[0], g(110.4)[0], *T('neutral', None, **{**fr, 'base': .15}, door=.9)), (g(111.2)[0], g(113.9)[0], *T('neutral', None, **fr, door=None)), (g(114.6)[0], g(120.9)[0], *T('genbrug', None, **fr, door=.48, pane=1.9))],
        text=[(g(y)[0], 3.2, 1.55, .36, .18, 'Mødrehjælpen', md) for y in (115.4, 117.6, 119.8)] + [(g(112.6)[0], 1.6, 1.3, .42, .1, 'TIL LEJE', '#222222', '#e8dc20')]), D=11.5, e=10.0, r=3.2, wall=wh, roof=(.17, .10, .08)); f = wf(c, y0, y1)
    for y in (106.1, 108.6): x = g(y)[0] * f.L; f.box(x - .16, x + .16, 0, 2.85, (.27, .28, .30), .3, .0)
    add(c, ('Mødrehjælpen', 'genbrug', 'genbrug', (-54.3, 117.6)))
    # --- Slotsgade 11: øernes revision, with the curled gable and the stone portal
    y0, y1 = 121.5, 150.3; ob = B(.37, .125, .075); ss = (.52, .46, .37); zk = (.27, .33, .32); g = lambda *y: wx(y0, y1, *y); gy = g(123.4, 125.8, 128.2, 130.5, 133.6, 136.1, 138.7, 141.8, 144.3); uy = g(123.4, 125.8, 128.2, 130.5, 133.6, 136.1, 138.7, 141.8, 144.1, 146.4, 148.6); df = (.25, .26, .26)
    c = west('Slotsgade 11', y0, y1, P(win=[(uy, 1.15, 5.5, 7.6, 2, 2, P(c=ob[:3]))], base=(.5, (.27, .25, .23)), band=[(z, .1, ss, .02) for z in (1.75, 2.85, 5.05, 6.45, 8.0)] + [(8.75, .45, ss, .35)], gable=[(g(136.1)[0], 7.6, 5.6, 'dutch', ob, P(trim=wh, win=[(1.1, .9, 2.4, 2, 2)], ball=wh))], dorm=[(g(124.8, 128.9, 143.4, 147.7), 1.9, 2.0, 'seg', wh, P(rc=zk, cheek=zk, nx=3, t=.4))]), D=11.5, e=9.2, r=4.2, wall=ob, roof=TILE); f = wf(c, y0, y1); L = f.L
    for x in gy: x *= L; f.rect(x - .62, x + .62, .45, 3.95, df, .05); q = lambda s_, z: f.p(s_, z, .08); c.glass([q(x - .5, 1.15), q(x + .5, 1.15), q(x + .5, 3.0), q(x - .5, 3.0)], 'neutral', (.13, .15, .75, .73)); f.rect(x - .5, x - .04, 3.1, 3.82, GLASS, .08); f.rect(x + .04, x + .5, 3.1, 3.82, GLASS, .08); f.rect(x - .5, x + .5, 1.15, 1.75, (.50, .51, .51), .09); f.label(x, 1.45, .9, .2, .1, 'øernes revision', '#8a1c22')
    for zs, xs in ((3.95, gy), (7.62, uy)):
        for x in xs:
            for d, h_ in ((-.62, .22), (0, .34), (.62, .22)): f.box(x * L + d - .13, x * L + d + .13, zs, zs + h_, ss, .07)
    for i, x in enumerate(g(122.3, 124.6, 127.0, 129.4, 132.0, 134.9, 137.4, 140.2, 143.1)):
        for z in (4.65, 8.45): x_ = x * L; f.poly([(x_, z - .28), (x_ + .1, z), (x_, z + .28), (x_ - .1, z)], BLACK, .06); f.poly([(x_ - .25, z), (x_, z - .08), (x_ + .25, z), (x_, z + .08)], BLACK, .06)
    x = g(136.1)[0] * L; f.box(x - .9, x + .9, 12.05, 12.85, ss, .14); f.box(x - 1.6, x + 1.6, 4.75, 5.12, (.05, .06, .09), .12); f.label(x, 4.94, 3.0, .3, .15, 'øernes revision', '#f0f0f0')
    x = g(147.4)[0] * L; f.rect(x - 1.75, x + 1.75, 0, 4.7, ss, .14); f.box(x - 2.0, x + 2.0, 4.7, 4.95, (.60, .56, .49), .45)
    for i in range(6): f.box(x - 1.8, x - 1.3, .3 + i * .6, .62 + i * .6, (.60, .56, .49), .2); f.box(x + 1.3, x + 1.8, .3 + i * .6, .62 + i * .6, (.60, .56, .49), .2)
    dg = (.065, .08, .07); f.poly([(x - 1.25, 0), (x + 1.25, 0)] + [(x + 1.25 * math.cos(a), 2.95 + 1.25 * math.sin(a)) for a in [math.pi * i / 12 for i in range(13)]], dg, .18); f.poly([(x + 1.05 * math.cos(a), 3.0 + 1.05 * math.sin(a)) for a in [math.pi * i / 12 for i in range(13)]], GLASS, .19); f.rect(x - .03, x + .03, 0, 4.1, dg, .22)
    for s_ in (-1, 1): f.rect(x + s_ * .6 - .35, x + s_ * .6 + .35, 1.7, 2.6, (.03, .04, .035), .2); f.rect(x + s_ * .6 - .35, x + s_ * .6 + .35, .3, 1.4, (.045, .055, .05), .2)
    f.box(x - .75, x + .75, 4.95, 5.95, ss, .22); f.poly([(x - 1.0, 5.95), (x + 1.0, 5.95), (x, 7.1)], (.60, .56, .49), .3); f.box(x - .12, x + .12, 7.0, 7.4, ss, .2); f.poly([(x - 1.35, 4.95), (x - .75, 4.95), (x - .75, 5.6)], ss, .2); f.poly([(x + .75, 4.95), (x + 1.35, 4.95), (x + .75, 5.6)], ss, .2)
    add(c, ('Øernes Revision', 'butik', 'neutral', (-59, 137)))
    # --- Slotsgade 13: four yellow-brick floors over a white ground floor, with a recessed stair bay
    y0, y1 = 150.3, 163.7; yb = B(.37, .30, .19); by = B(.27, .215, .135); g = lambda *y: wx(y0, y1, *y); gw = (.58, .58, .57); rs = (.33, .11, .07); fr = dict(fr=wh, base=.55, top=2.7, basec=gw, door=None, pane=2.4)
    c = west('Slotsgade 13', y0, y1, P(gf=(3.55, gw), win=[(g(153.5, 160.9), 2.4, z, z + 1.35, 2, 1, P(c=by[:3])) for z in (4.3, 7.0, 9.7, 12.2)] + [(g(159.5, 162.3), 1.7, 1.15, 2.7, 3, 1, P(c=rs))], base=(.35, (.42, .42, .40)), band=[(3.5, .14, rs, .06), (13.8, .25, by, .25)], shop=[(g(150.7)[0], g(153.0)[0], *T('neutral', None, **fr)), (g(153.6)[0], g(155.8)[0], *T('neutral', None, **fr))]), D=11, e=14.0, r=2.6, wall=yb, roof=(.17, .10, .08)); f = wf(c, y0, y1); X = lambda y: g(y)[0] * f.L
    f.rect(X(156.2), X(158.5), 3.7, 13.8, by, .02)
    for y in (151.0, 156.0, 158.7, 163.1): f.box(X(y) - .22, X(y) + .22, 3.7, 13.8, yb, .1)
    for i in range(8): f.rect(X(156.75), X(157.85), 3.95 + i * 1.22, 4.95 + i * 1.22, (.05, .045, .04), .05); f.rect(X(157.3) - .03, X(157.3) + .03, 3.95 + i * 1.22, 4.95 + i * 1.22, (.20, .19, .17), .07)
    x = X(157.1); f.rect(x - .95, x + .95, 0, 2.75, rs, .12); f.rect(x - .55, x + .55, .15, 2.55, wh, .14); f.rect(x - .32, x + .32, .85, 2.3, GLASS, .16); f.label(x, 2.95, .4, .24, .08, '13', '#33373c'); f.rect(x + .95, x + 1.5, 1.0, 1.4, rs, .05); f.rect(x - 2.0, x - .95, 1.0, 1.4, rs, .05); add(c)
    # --- Slotsgade 15 and 17
    y0, y1 = 163.7, 172.4; b5 = B(.34, .14, .085); b6 = (.25, .09, .055); g = lambda *y: wx(y0, y1, *y); fr = dict(door=None, base=.6, top=2.55, pane=3)
    c = west('Slotsgade 15', y0, y1, P(win=[(g(165.2, 167.6), 1.05, 4.5, 6.05, 2, 2, P(s='seg', c=b6)), (g(170.3), 1.75, 4.5, 6.05, 3, 2, P(s='seg', c=b6))], band=[(6.75, .16, b6, .12), (7.0, .2, b6, .24)], base=(.45, (.24, .22, .20)), quoin=(.5, 6.7, b6), door=[(g(165.0)[0], .4, .95, 2.1, (.13, .045, .03))], dorm=[(g(165.2, 167.3), 1.15, 1.35, 'seg', wh, P(rc=(.35, .36, .36), t=.3)), (g(170.3), 1.7, 1.35, 'seg', wh, P(nx=3, rc=(.35, .36, .36), t=.3))]), kind='mansard', D=9, e=7.2, r=3.2, wall=b5, roof=TILE); f = wf(c, y0, y1); X = lambda y: g(y)[0] * f.L
    for y, k in ((167.3, 0), (169.9, 1)): segshop(c, f, X(y), 1.9, .6, 2.15, .55, 'neutral', wh, b6)
    f.poly([(X(167.3) - .95, 2.45), (X(167.3) + .95, 2.45), (X(167.3) + .5, 2.85), (X(167.3) - .5, 2.85)], (.60, .60, .60), .12); f.label(X(167.3), 2.62, 1.7, .26, .14, 'MASSAGETERAPI', '#1f3f9a'); f.rect(X(167.3) - .95, X(167.3) + .95, 2.15, 2.42, (.03, .07, .36), .12); f.rect(X(167.3) - .95, X(167.3) + .95, .45, .75, (.03, .07, .36), .12)
    f.rect(X(169.9) + .02, X(169.9) + .85, .95, 2.35, (.12, .07, .26), .13); f.label(X(169.9) + .43, 1.75, .74, .7, .15, 'Stafet For Livet', '#f2d43a'); f.rect(X(171.55), X(172.2), 1.3, 2.6, (.28, .19, .14), .09); add(c)
    y0, y1 = 172.4, 184.7; b7 = B(.255, .10, .065); g = lambda *y: wx(y0, y1, *y); u = g(174.4, 177.1, 179.8, 182.6)
    c = west('Slotsgade 17', y0, y1, P(win=[(u, 1.95, 4.45, 5.85, 2, 1, P(c=b7[:3])), (g(174.9, 177.4, 182.5), 1.95, 1.3, 2.8, 2, 1, P(c=b7[:3]))], base=(.35, (.16, .10, .08)), door=[(g(180.0)[0], .25, 1.0, 2.2, (.17, .06, .04))], dorm=[(g(175.4, 178.7, 182.2), 2.3, 1.4, 'flat', wh, P(cap=(.33, .34, .35), cheek=(.33, .34, .35), t=.3))]), kind='mansard', D=9, e=7.0, r=3.2, wall=b7, roof=(.20, .085, .06)); f = wf(c, y0, y1)
    for i in range(7): f.rect(.6 + i * .55, 1.0 + i * .55, .4, .8, (.03, .03, .03), .05)
    add(c)
    # --- Slotsgade 19, 21, 23 and 25
    y0, y1 = 184.7, 192.0; b9 = B(.37, .16, .09); g = lambda *y: wx(y0, y1, *y); fr = dict(fr=(.56, .57, .58), base=.35, top=2.75, basec=(.33, .33, .33))
    c = west('Slotsgade 19', y0, y1, P(win=[(g(186.35, 189.1), 2.05, 4.45, 5.8, 3, 1, P(c=b9[:3])), (g(191.2), .55, 4.35, 5.6, 1, 1, P(c=b9[:3]))], band=[(6.75, .2, b9, .12)], area=[(0, 1, 0, 2.95, (.56, .57, .58))], shop=[(g(184.95)[0], g(190.55)[0], *T('frisor', None, **fr, door=.5, pane=2.4))], door=[(g(191.3)[0], .1, .8, 2.5, (.19, .075, .045))],
        text=[(g(186.0)[0], 1.0, 1.3, .5, .14, 'chelle', '#d8407a'), (g(189.6)[0], 2.2, 1.2, .3, .14, 'Klinik Friis', '#ffffff')], dorm=[(g(186.45, 189.2), 2.1, 1.35, 'flat', wh, P(nx=3, t=.3))]), kind='mansard', D=9, e=7.0, r=3.2, wall=b9, roof=(.24, .09, .06)); add(c, ('Klinik Friis', 'butik', 'frisor', (-76.8, 189.3)))
    y0, y1 = 192.0, 198.6; bl = (.095, .15, .255); g = lambda *y: wx(y0, y1, *y)
    c = west('Slotsgade 21', y0, y1, P(win=[(g(193.5, 195.3, 197.1), 1.15, 4.35, 5.6, 2, 1, P(c=(.06, .09, .15))), (g(193.1, 196.1), 1.95, 1.15, 2.7, 3, 1, P(c=(.06, .09, .15)))], base=(.35, (.05, .075, .12)), band=[(3.5, .1, wh, .04), (6.35, .25, (.55, .52, .45), .15)], door=[(g(194.65)[0], .25, .85, 2.35, wh), (g(197.85)[0], .25, .8, 2.35, wh)], dorm=[(g(193.6, 195.3, 197.0), 1.15, 1.2, 'flat', (.30, .33, .37))]), D=9, e=6.6, r=3.4, wall=bl, roof=TILE, side=B(.40, .27, .18)); f = wf(c, y0, y1)
    for y in (194.65, 197.85): x = g(y)[0] * f.L; f.rect(x - .28, x + .28, 1.3, 2.4, GLASS, .1); f.label(x, 3.0, .4, .22, .05, '21', '#e8e8e8')
    add(c)
    y0, y1 = 198.6, 205.9; og = (.42, .135, .055); g = lambda *y: wx(y0, y1, *y)
    c = west('Slotsgade 23', y0, y1, P(win=[(g(199.6, 203.0, 204.8), 1.05, 1.5, 3.0, 2, 3, P(s='sur', c=wh))], base=(.75, (.09, .095, .11)), band=[(3.75, .22, (.50, .33, .22), .2)], dorm=[(g(200.3, 203.6), 1.45, 1.55, 'seg', (.27, .29, .31), P(rc=(.27, .29, .31), t=.35))]), kind='mansard', D=8.5, e=4.0, r=4.4, wall=og, roof=TILE, side=B(.42, .24, .15)); f = wf(c, y0, y1); x = g(201.35)[0] * f.L
    f.rect(x - .6, x + .6, .75, 3.0, (.10, .04, .025), .04); f.rect(x - .42, x + .42, .8, 2.8, (.17, .075, .04), .06)
    for i in range(4): f.box(x - .85, x + .85, i * .19, (i + 1) * .19, (.10, .10, .11), 1.15 - i * .28)
    f.label(x, 3.3, .8, .2, .04, 'Slotsgade 23', '#ffffff', '#2a4a8a'); add(c)
    y0, y1 = 205.9, 220.2; bt = B(.34, .125, .075); g = lambda *y: wx(y0, y1, *y); bk = (.035, .037, .035); fr = dict(fr=bk, base=.2, top=2.6, pane=1.2)
    c = west('Slotsgade 25', y0, y1, P(win=[(g(207.7, 209.5, 211.4, 213.1, 216.7, 218.7), 1.15, 4.3, 5.75, 2, 1, P(c=bt[:3]))], base=(.35, (.10, .09, .09)), band=[(6.75, .2, bt, .12)], area=[(g(205.9)[0], g(214.0)[0], 2.72, 3.3, bk), (g(215.9)[0], 1, 2.72, 3.25, (.60, .60, .60))], shop=[(g(207.2)[0], g(210.3)[0], *T('restaurant', None, **fr, door=.35)), (g(210.9)[0], g(213.8)[0], *T('restaurant', None, **fr, door=None)), (g(216.2)[0], g(219.2)[0], *T('genbrug', None, fr=wh, base=.35, top=2.6, door=None, pane=3.5))],
        text=[(g(210.3)[0], 3.01, 1.9, .42, .06, 'RISTORANTE', '#f4f4f4'), (g(212.35)[0], 3.01, 1.8, .42, .06, 'PORTOFINO', '#b4cc3a'), (g(206.7)[0], 3.01, 1.0, .3, .06, 'PORTOFINO', '#b4cc3a'), (g(217.8)[0], 2.99, 1.5, .36, .06, 'Genbrug', '#26282c')], door=[(g(214.95)[0], .15, 1.0, 2.35, (.50, .50, .49))], dorm=[(g(208.0, 209.9), 1.6, 1.3, 'flat', bt, P(t=.5)), (g(211.6, 213.3), 1.6, 1.3, 'flat', bt, P(t=.5)), (g(216.9, 218.7), 1.6, 1.3, 'flat', bt, P(t=.5))]), D=10, e=7.0, r=3.8, wall=bt, roof=TILEB); f = wf(c, y0, y1); X = lambda y: g(y)[0] * f.L
    x = X(214.95); f.rect(x - .7, x + .7, 3.05, 6.2, (.23, .12, .09), .03); f.rect(x - .55, x + .55, 3.15, 6.05, GLASS, .05)
    for i in range(6): f.rect(x - .57 + i * .22, x - .53 + i * .22, 3.15, 6.05, (.42, .42, .42), .07)
    for y in (206.4, 210.6, 214.0, 215.7, 219.6):        # climbing roses between the shop windows
        ivy(c, f.p(X(y), 0, .1)[:2], .38, .1, 2.7, 80, int(y * 10))
    add(c, ('Ristorante Portofino', 'mad', 'restaurant', (-92, 211)), ('Folkekirkens Nødhjælp', 'genbrug', 'genbrug', (-96.5, 218)))
    # ================================================================ east side, south to north
    # --- the corner of Torvet: The Burger, three floors with a tall slate cap and iron cresting over the cut-off corner (painted white since 2018)
    A, C1, C2, D1 = _aty(SE, 39.9), (-36.5, 28.3), (-33.7, 26.2), (-19.9, 27.45); wb, sb = (.70, .70, .68), (.50, .50, .49); ws = P(s='sur', c=sb); L1, L2 = math.dist(A, C1), math.dist(C2, D1); bk = (.04, .04, .042); fb = dict(fr=bk, base=.5, top=2.9, pane=2.8, basec=(.17, .18, .19))
    bd = [(4.15, .28, sb, .2), (7.35, .16, sb, .1), (10.3, .4, sb, .35)]; ff = lambda y: (39.9 - y) / 11.6
    c = house('The Burger', [A, C1, C2, D1], [
        P(win=[([ff(y) for y in (38.3, 35.9, 33.3, 30.4)], 1.1, z, z + h_, 2, 2, ws) for z, h_ in ((5.0, 1.75), (8.1, 1.5))], band=bd, base=(.45, (.17, .18, .19)), shop=[(ff(36.7), ff(33.1), *T('restaurant', None, **fb, door=None)), (ff(32.6), ff(29.0), *T('restaurant', None, **fb, door=None))], text=[(ff(35.0), 3.65, 2.1, .56, .09, 'THE BURGER', '#1a1a1a', '#e8e8e6')], dorm=[(2, 1.15, 1.35, 'seg', (.55, .56, .57), P(rc=SLATE))]),
        P(cham=True, win=[(1, 1.1, z, z + h_, 2, 2, ws) for z, h_ in ((5.0, 1.75), (8.1, 1.5))], band=bd, base=(.45, (.17, .18, .19))),
        P(win=[([.20, .45, .67, .86], 1.1, z, z + h_, 2, 2, ws) for z, h_ in ((5.0, 1.75), (8.1, 1.5))], band=bd, base=(.45, (.17, .18, .19)), shop=[(.06, .34, *T('restaurant', None, **fb, door=None, awn=bk)), (.42, .74, *T('restaurant', None, **fb, door=.5, awn=bk))], text=[(.58, 3.65, 2.1, .56, .09, 'THE BURGER', '#1a1a1a', '#e8e8e6')], dorm=[([.38, .62, .84], 1.15, 1.35, 'seg', (.55, .56, .57), P(rc=SLATE))])],
        D=9.5, e=10.7, r=3.0, wall=wb, roof=SLATE)
    archwin(c.face(A, C1), ff(38.3) * L1, .15, 2.3, 1.15, wb); archwin(c.face(C2, D1), .86 * L2, .15, 2.3, 1.15, wb)
    f = c.face(C1, C2); archwin(f, f.L / 2, .1, 2.45, 1.7, sb); f.label(f.L / 2, 3.95, 1.5, .3, .1, 'THE BURGER', '#1a1a1a')
    q = [(-36.9, 28.5), (-33.6, 25.9), (-30.2, 28.6), (-33.2, 31.6)]; m = (sum(p[0] for p in q) / 4, sum(p[1] for p in q) / 4); lv = [(10.75, 1.0), (12.2, .72), (15.2, .5)]
    for (z0, k0), (z1, k1) in zip(lv, lv[1:]):
        a, b = [[(m[0] + (p[0] - m[0]) * k, m[1] + (p[1] - m[1]) * k) for p in q] for k in (k0, k1)]
        for i in range(4): j = (i + 1) % 4; c.slope([(*a[i], z0), (*a[j], z0), (*b[j], z1), (*b[i], z1)], SLATE)
    c.lid(b, 15.2, SLATE, True)
    for i in range(4):
        f = c.face(b[i], b[(i + 1) % 4]); cr = (.13, .20, .34); f.box(-.1, f.L + .1, 15.1, 15.3, (.40, .41, .42), .1, -.05); f.box(0, f.L, 15.95, 16.0, cr, .02, -.02)
        for k in range(8): x = k * f.L / 7; f.box(x - .02, x + .02, 15.3, 16.25, cr, .02, -.02)
    add(c, ('The Burger Guldborgsund', 'mad', 'restaurant', (-35, 27)))
    # --- Cafe Zelo on Torvet, white with a balcony
    a, b, d = (-19.9, 27.45), (-11.9, 28.2), (-13.05, 37.0); tr = P(c=(.50, .52, .55))
    c = house('Cafe Zelo', [a, b, d], [P(frame=(.60, .61, .62), win=[([.13, .37, .63, .87], .95, 3.95, 5.75, 2, 2, tr), ([.13, .37, .63, .87], .95, 6.7, 8.25, 2, 2, tr)], band=[(8.7, .3, wh, .22)], shop=[(.04, .96, *T('cafe', None, fr=(.035, .036, .04), base=.35, top=2.75, door=.45, pane=2.0, fas=(.035, .036, .04)))], text=[(.5, 3.15, 1.9, .42, .18, 'CAFE ZELO', '#e8e2d2')]), P(win=[([.3, .7], .95, 6.7, 8.1, 2, 2, tr), ([.3, .7], .95, 3.95, 5.4, 2, 2, tr)], base=(.4, lg))], D=7.5, e=9.0, r=2.8, wall=wh, roof=TILE); f = c.face(a, b); L = f.L
    f.box(.1, L - .1, 3.6, 3.75, wh, 1.15); f.box(.1, L - .1, 4.7, 4.78, wh, 1.15, 1.07); f.box(.1, L - .1, 3.85, 3.92, wh, 1.13, 1.08)
    for i in range(7):
        x0, x1 = .12 + i * (L - .24) / 7, .12 + (i + 1) * (L - .24) / 7; f.box(x0 - .03, x0 + .03, 3.75, 4.78, wh, 1.15, 1.07)
        for s_ in (0, 1): p, q = (x0, x1) if s_ else (x1, x0); t = [(p, 3.9), (p + .06, 3.9), (q + .06, 4.7), (q, 4.7)]; f.poly(t if p < q else t, wh, 1.11); f.poly(t[::-1], wh, 1.10)
    f.box(L - .15, L - .09, 3.75, 4.78, wh, 1.15, 1.07); add(c, ('Cafe Zelo', 'mad', 'cafe', (-16, 27)))
    # --- Slotsgade 4, 6 and 8
    y0, y1 = 39.9, 50.3; lv = (.50, .50, .53); g = lambda *y: ex(y0, y1, *y); fr = dict(fr=(.16, .10, .05), base=.45, top=2.85, basec=(.30, .30, .32), pane=2.8)
    c = east('Slotsgade 4', y0, y1, P(win=[(g(49.4, 48.0, 46.7, 43.6, 42.2, 40.9), .95, 4.75, 6.25, 1, 2, P(c=(.58, .58, .61))), (g(45.1), 1.45, 4.75, 6.25, 2, 2, P(c=(.58, .58, .61)))], band=[(4.4, .16, (.58, .58, .61)), (6.7, .4, (.58, .58, .61), .3)], quoin=(.4, 3.0, (.56, .56, .59)), shop=[(g(49.9)[0], g(47.8)[0], *T('neutral', None, **fr, door=None)), (g(47.6)[0], g(46.3)[0], *T('neutral', None, **{**fr, 'base': .1}, door=.5, post=0)), (g(46.1)[0], g(44.2)[0], *T('neutral', None, **fr, door=None)), (g(42.4)[0], g(40.3)[0], *T('neutral', None, **fr, door=None))], door=[(g(43.35)[0], .1, .9, 2.35, (.11, .06, .035))], text=[(g(47.0)[0], 3.55, 1.5, .5, .06, 'TRYG', '#c81e28')], dorm=[(3, 1.15, 1.3, 'tri', wh, P(rc=SLATE))]), D=10, e=7.1, r=3.6, wall=lv, roof=TILE); add(c, ('Tryg Lokalsalg', 'butik', 'neutral', (-40, 47)))
    f = ef(c, y0, y1); f.box(.35, .45, 3.3, 4.1, (.62, .04, .05), .95, .2)
    y0, y1 = 50.3, 57.0; dg = (.19, .195, .21); g = lambda *y: ex(y0, y1, *y)
    c = east('Slotsgade 6', y0, y1, P(win=[([.24, .52, .80], 1.0, 4.35, 5.9, 2, 3)], area=[(.02, .98, 2.75, 3.7, (.58, .58, .58))], band=[(3.7, .06, dg, .1), (6.5, .3, (.08, .08, .09), .25)], shop=[(.10, .90, *T('neutral', None, fr=(.22, .225, .24), base=.5, top=2.6, door=.6, pane=1.7))]), D=10, e=6.8, r=3.4, wall=dg, roof=TILE); add(c)
    y0, y1 = 57.0, 64.5; g = lambda *y: ex(y0, y1, *y)
    c = east('Slotsgade 8', y0, y1, P(win=[(g(63.0, 60.8, 58.7), 1.05, 4.75, 6.4, 2, 2)], band=[(4.45, .16, lg, .06), (6.95, .45, wh, .32)], area=[(g(64.1)[0], g(57.5)[0], 0, 2.9, (.13, .13, .135))], shop=[(g(63.2)[0], g(57.7)[0], *T('genbrug', None, fr=wh, base=.45, top=2.75, door=.42, pane=2.2))]), D=10, e=7.4, r=3.6, wall=wh, roof=TILE); f = ef(c, y0, y1); x = g(63.7)[0] * f.L
    f.box(x - .4, x + .4, .1, 1.6, wh, .15); f.box(x - .05, x + .05, 3.0, 3.85, (.10, .055, .06), 1.15, .15); f.label(.42 * f.L, 3.6, 3.6, .46, .06, 'Frelsens Hær Genbrug', '#b8202a')
    add(c, ('Frelsens Hær Genbrug', 'genbrug', 'genbrug', (-41.5, 61)))
    # --- Slotsgade 10 (danbolig since the 2018 pictures), 12, 14 and 16
    y0, y1 = 64.5, 76.4; bg = (.42, .44, .49); g = lambda *y: ex(y0, y1, *y)
    c = east('Slotsgade 10', y0, y1, P(gf=(4.1, (.50, .52, .56)), win=[(6, 1.1, 4.85, 6.5, 2, 2)], band=[(4.1, .22, wh), (7.05, .45, wh, .32)], area=[(a, b, z, z + .36, bg) for a, b in ((0, .055), (.33, .385), (.615, .67), (.945, 1)) for z in (.3, .8, 1.3, 1.8, 2.3, 2.8)], dorm=[([.5], 2.0, 1.4, 'tri', (.15, .10, .08), P(nx=3))]), D=10, e=7.5, r=3.6, wall=wh, roof=TILE); f = ef(c, y0, y1); L = f.L
    for x, k in ((.19, None), (.5, .5), (.81, None)): f.rect(x * L - 1.55, x * L + 1.55, 0, 3.55, wh, .035); segshop(c, f, x * L, 2.8, .4, 2.55, .5, 'neutral', (.10, .11, .12), bg)
    x = .5 * L; f.rect(x - .5, x + .5, .1, 2.5, (.10, .11, .12), .13); f.rect(x - .38, x + .38, .3, 2.4, GLASS, .15); f.label(x, 3.6, 3.0, .56, .07, 'danbolig', '#5b636d'); f.box(.15, .25, 3.35, 3.95, (.62, .62, .63), 1.15, .2); add(c, ('danbolig', 'butik', 'neutral', (-43, 70.5)))
    y0, y1 = 76.4, 89.8; db = B(.20, .125, .105); re = (.36, .05, .045); g = lambda *y: ex(y0, y1, *y); fr = dict(fr=(.44, .44, .43), base=.5, top=2.75, pane=2.6); w5 = [.1, .3, .5, .7, .9]
    c = east('Slotsgade 12', y0, y1, P(frame=(.17, .085, .055), win=[(w5, 1.35, 5.0, 7.1, 2, 2, P(s='seg', c=db[:3]))], band=[(4.65, .2, (.05, .045, .04), .16), (7.75, .4, db, .3)], pil=[([0, .2, .4, .6, .8, 1], .5, 4.85, 7.8, db)], area=[(0, 1, 0, 3.25, (.46, .46, .45)), (0, 1, 3.3, 4.2, re)], shop=[(g(87.0)[0], g(83.6)[0], *T('genbrug', None, **fr, door=None)), (g(83.5)[0], g(81.2)[0], *T('genbrug', None, **{**fr, 'fr': (.10, .10, .10)}, door=.75)), (g(81.0)[0], g(77.0)[0], *T('genbrug', None, **fr, door=None))]), D=9.5, e=8.2, r=3.4, wall=db, roof=SLATE); f = ef(c, y0, y1); L = f.L
    archwin(f, g(88.5)[0] * L, .1, 2.2, 1.1, (.19, .07, .04)); f.box(0, L, 3.2, 3.32, (.50, .50, .49), .3)
    for y in (85.3, 79.0): x = g(y)[0] * L; f.label(x, 2.45, 1.6, .28, .13, 'Filialen i Slotsgade', '#f0f0f0'); f.label(x, 2.12, 2.1, .3, .13, 'www.markedshallen.dk', '#f0f0f0')
    add(c, ('www.markedshallen.dk', 'genbrug', 'genbrug', (-44, 83)))
    y0, y1 = 89.8, 106.3; pk = (.60, .52, .44); g = lambda *y: ex(y0, y1, *y); w6 = [(i + .5) / 6 for i in range(6)]; fr = dict(fr=(.60, .56, .50), base=.4, top=3.1, basec=(.17, .18, .20), pane=2.5)
    c = east('Slotsgade 14', y0, y1, P(win=[(w6, 1.35, 4.95, 6.75, 2, 2, P(s='sur', c=(.66, .59, .51)))], band=[(4.35, .24, (.66, .59, .51), .1), (7.2, .4, (.66, .59, .51), .3)], base=(.5, (.17, .18, .20)), shop=[(.03, .40, *T('neutral', None, **fr, door=.5)), (.60, .97, *T('neutral', None, **fr, door=.5))]), D=10, e=7.6, r=3.6, wall=pk, roof=TILE); f = ef(c, y0, y1); L = f.L
    x = .5 * L; f.rect(x - .75, x + .75, 0, 3.2, (.66, .59, .51), .05); f.rect(x - .5, x + .5, .1, 2.2, wh, .07); f.rect(x - .35, x + .35, .5, 2.05, GLASS, .09); f.poly([(x + .48 * math.cos(a), 2.7 + .32 * math.sin(a)) for a in [math.pi * i / 8 for i in range(16)]], GLASS, .08)
    for a, b in ((.03, .40), (.60, .97)):                # latticed top lights
        f.rect(a * L, b * L, 2.28, 2.34, wh, .11)
        for i in range(27): x = a * L + (b - a) * L * i / 26; f.rect(x - .018, x + .018, 2.3, 3.1, wh, .11)
        for z in (2.58, 2.84): f.rect(a * L, b * L, z, z + .035, wh, .11)
    for x in (.44, .56, .985, .015):
        for i in range(12): f.rect(x * L - .2, x * L + .2, .7 + i * .22, .715 + i * .22, (.16, .13, .10), .04)
    add(c)
    y0, y1 = 106.3, 115.35; pg = (.37, .39, .43); wr = (.17, .05, .035); g = lambda *y: ex(y0, y1, *y); fr = dict(fr=wr, base=.85, top=3.25, basec=(.055, .07, .10), pane=3.4, door=None)
    c = east('Slotsgade 16', y0, y1, P(gf=(4.05, pg), win=[(g(114.0, 112.4, 110.8, 109.0, 107.5), 1.05, 5.05, 6.65, 2, 3)], base=(.6, (.055, .07, .10)), band=[(4.05, .12, wh, .06), (7.25, .3, wh, .22)], shop=[(g(114.95)[0], g(112.1)[0], *T('restaurant', None, **fr)), (g(109.5)[0], g(106.7)[0], *T('frisor', None, **fr))], area=[(g(112.0)[0], g(109.6)[0], 0, 3.25, (.10, .055, .045))]), D=8.2, e=7.6, r=3.6, wall=wh, roof=TILE, side=(.60, .61, .62)); f = ef(c, y0, y1); X = lambda y: g(y)[0] * f.L
    for a, b in ((114.95, 112.1), (109.5, 106.7)):
        f.rect(X(a), X(b), 2.6, 2.68, wr, .11)
        for i in range(6): x = X(a) + (X(b) - X(a)) * i / 5; f.rect(x - .035, x + .035, 2.6, 3.25, wr, .11)
    for y in (111.6, 110.0): x = X(y); f.rect(x - .34, x + .34, .1, 2.35, wh, .06); f.rect(x - .25, x + .25, .95, 2.2, GLASS, .08)
    x = X(110.8); f.rect(x - .45, x + .45, .1, 3.0, (.045, .06, .045), .05); f.rect(x - .36, x - .05, 1.1, 2.3, (.36, .37, .36), .07); f.rect(x + .05, x + .36, 1.1, 2.3, (.36, .37, .36), .07); f.box(x - .1, x + .1, 0, .12, STONE, .5)
    f.label(X(113.4), 1.55, 1.7, .5, .14, 'Pinto', '#f6f6f6'); f.label(X(113.0), 1.22, 1.2, .2, .14, 'THAI take away', '#f6f6f6'); f.label(X(108.2), 3.75, 2.3, .4, .06, 'FRISØR', '#f2f2f2'); f.label(X(107.6), 3.43, 1.3, .24, .06, 'Mogens J.', '#f2f2f2'); f.box(X(112.15) - .05, X(112.15) + .05, 3.45, 4.0, (.05, .05, .055), .8, .15)
    k = c.face((-37.8, 116.1), _aty(SE, 115.35)); k.rect(k.L - 8.2, k.L, 0, 4.05, (.40, .41, .43), .03); add(c, ('Pinto thai take away', 'mad', 'restaurant', (-46, 113.5)), ('Frisør Mogens J.', 'butik', 'frisor', (-45.4, 108)))
    # --- Grønttorvet: Nykøbing F. Boligselskab, the house with the wine cellar
    a, b = _aty(SN, 153.6), (-31.7, 133.1); rk = B(.36, .15, .095); gw = (.60, .60, .60); zn = (.25, .29, .33); cols = [.09, .19, .28, .39, .55, .67, .76, .88]; big = (0, 3, 4, 7)
    wn = lambda z: [([cols[i] for i in big], 1.75, z, z + 1.35, 3, 1, P(c=rk[:3])), ([cols[i] for i in range(8) if i not in big], 1.15, z, z + 1.35, 2, 1, P(c=rk[:3]))]
    c = house('Nykøbing F. Boligselskab', [a, b], [P(gf=(3.55, gw), win=wn(4.3) + wn(6.95) + wn(9.6) + wn(12.25) + [([.60, .70, .82, .92], 1.4, 1.1, 2.7, 2, 1, P(c=lg))], base=(.4, lg), band=[(3.55, .12, wh, .06), (14.2, .25, rk, .2)], shop=[(.05, .19, *T('neutral', None, fr=wh, base=.5, top=2.7, door=None, basec=gw, pane=3.6)), (.28, .40, *T('neutral', None, fr=wh, base=.5, top=2.7, door=None, basec=gw, pane=3.2))], door=[(.235, .1, 1.1, 2.4, wh), (.50, .1, 1.1, 2.4, wh)], text=[(.24, 3.1, 4.2, .34, .06, 'NYKØBING F. BOLIGSELSKAB', '#2a2d31')],
        dorm=[([cols[i] for i in big], 2.2, 2.0, 'tri', zn, P(rc=zn, cheek=zn, t=.3)), ([cols[i] for i in range(8) if i not in big], 1.2, 1.5, 'tri', zn, P(rc=zn, cheek=zn, t=.3))])], D=10, e=14.4, r=3.6, wall=rk, roof=TILE); f = c.face(a, b); L = f.L
    for x in (.235, .47): f.box(x * L - .05, x * L + .05, 3.6, 14.2, (.24, .22, .21), .12)
    for i in (0, 3, 7):                                  # French balconies
        for z in (4.2, 6.85, 9.5, 12.15):
            x = cols[i] * L + (-.45 if i == 0 else .45); f.box(x - .5, x + .5, z + 1.0, z + 1.05, lg, .32, .27); f.box(x - .5, x + .5, z, z + .05, lg, .32, .0)
            for j in range(6): f.box(x - .5 + j * .195, x - .475 + j * .195, z, z + 1.0, lg, .32, .29)
    add(c, ('Nykøbing F. Boligselskab', 'butik', 'neutral', (-43.5, 147)))
    a, b = (-57.9, 174.1), (-46.3, 153.6); w1, wg = (.66, .67, .70), (.44, .46, .50); xs = [.225, .32, .405, .495, .585, .675, .765, .855, .945]; wn_ = P(s='sur', c=w1)
    xs = [.245 + i * .099 for i in range(8)]; c = house('Vinkælderen', [a, b], [P(gf=(1.95, wg), win=[(xs, 1.1, 2.75, 4.65, 2, 3, wn_), (xs, 1.05, 6.1, 7.6, 2, 3, wn_), ([.1], 1.9, 6.1, 7.6, 3, 3, wn_)], band=[(1.95, .2, w1), (5.35, .18, w1), (8.3, .45, wh, .3)], area=[(x - .026, x + .026, .45, 1.6, (.045, .055, .05)) for i, x in enumerate(xs) if i != 3])], D=11, e=8.7, r=3.9, wall=w1, roof=TILE); f = c.face(a, b); L = f.L
    x = .1 * L; f.poly([(x - 1.75, 0), (x + 1.75, 0)] + [(x + 1.75 * math.cos(t), 3.2 + 1.75 * math.sin(t)) for t in [math.pi * i / 14 for i in range(15)]], wh, .1); gn = (.035, .05, .042); f.rect(x - 1.4, x + 1.4, 0, 3.05, gn, .12); f.poly([(x + 1.4 * math.cos(t), 3.25 + 1.4 * math.sin(t)) for t in [math.pi * i / 14 for i in range(15)]], GLASS, .12); f.rect(x - .03, x + .03, 0, 3.05, BLACK, .14)
    for i in range(1, 9): t = math.pi * i / 9; f.poly([(x - .02, 3.25), (x + .02, 3.25), (x + 1.4 * math.cos(t) + .02, 3.25 + 1.4 * math.sin(t)), (x + 1.4 * math.cos(t) - .02, 3.25 + 1.4 * math.sin(t))], wh, .14)
    for i in range(1, 6): f.rect(x - 1.4, x + 1.4, i * .5, i * .5 + .03, (.02, .03, .025), .13)
    x = xs[3] * L; f.rect(x - .8, x + .8, 0, 2.0, (.04, .055, .048), .06); f.rect(x - .55, x + .55, .05, 1.75, (.02, .03, .025), .09); f.label(x, 2.35, 2.0, .3, .09, 'Restaurant Vinkælderen', '#30353b'); f.label(x, 1.86, 1.0, .14, .1, 'Vinkælderen', '#e8e2cc')
    for d in (-1.0, 1.0): f.box(x + d - .025, x + d + .025, 0, .95, BLACK, .9, .85); f.box(x + d - .025, x + d + .025, .9, .95, BLACK, .9, 0); f.rect(x + d * 1.25 - .28, x + d * 1.25 + .28, .8, 1.7, (.55, .55, .52), .07)
    for i in range(7): f.rect(.22 * L, L, .3 + i * .25, .315 + i * .25, (.36, .38, .42), .03)
    add(c, ('Vinkælderen', 'mad', 'restaurant', (-52.5, 163.5)))
    # --- Slotsgade 24, 26 and 28
    N_ = SN; y0, y1 = 174.1, 184.9; bb = B(.30, .105, .07); cr = (.64, .62, .57); g = lambda *y: ex(y0, y1, *y); fr = dict(fr=cr, base=.5, top=2.55, pane=2.6, fas=cr, basec=(.40, .39, .36))
    c = east('Slotsgade 24', y0, y1, P(win=[(g(183.2, 180.7, 178.2, 175.7), 1.15, 5.0, 6.7, 2, 2, P(s='sur', c=cr))], band=[(4.55, .28, cr, .12), (7.6, .55, cr, .35)], base=(.5, (.14, .13, .125)), shop=[(g(184.3)[0], g(181.5)[0], *T('toj', None, **fr, door=None)), (g(181.4)[0], g(180.2)[0], *T('toj', None, **{**fr, 'base': .2}, door=.5, post=0)), (g(180.1)[0], g(177.5)[0], *T('toj', None, **fr, door=None))]), l=N_, D=9.5, e=8.2, r=2.8, wall=bb, roof=SLATE); f = ef(c, y0, y1, N_); L = f.L
    for y in (183.2, 180.7, 178.2, 175.7): x = g(y)[0] * L; f.box(x - .85, x + .85, 6.95, 7.15, cr, .2)
    f.box(g(184.4)[0] * L, g(177.4)[0] * L, 3.3, 3.42, (.35, .38, .40), .4)
    for y in (182.9, 178.8): f.label(g(y)[0] * L, 2.95, 1.9, .5, .18, 'ChapeLina Fashion', '#3a3f55')
    f.label(g(180.8)[0] * L, 2.95, .5, .36, .18, '24', '#3a3f55'); x = g(175.5)[0] * L
    for d in (-.8, .8): f.box(x + d - .2, x + d + .2, .3, 3.3, cr, .22)
    f.box(x - 1.1, x + 1.1, 3.3, 3.6, cr, .3); f.poly([(x - 1.2, 3.6), (x + 1.2, 3.6), (x, 4.25)], cr, .32); f.rect(x - .5, x + .5, .3, 2.6, wh, .1); f.rect(x - .32, x + .32, .7, 2.3, GLASS, .12); f.box(x - 1.1, x + 1.1, 0, .16, STONE, .8); f.box(x - .95, x + .95, .16, .32, STONE, .5)
    ivy(c, f.p(g(176.9)[0] * L, 0, .1)[:2], .42, .1, 3.0, 90)
    add(c, ('ChapeLina Fashion', 'butik', 'toj', (-61, 180.5)))
    y0, y1 = 184.9, 194.5; b2 = B(.37, .12, .075); g = lambda *y: ex(y0, y1, *y); sg = (.42, .22, .085)
    c = east('Slottet', y0, y1, P(win=[(g(193.2, 191.5, 189.8, 188.1, 186.4), 1.0, 4.5, 6.05, 2, 2, P(c=b2[:3])), (g(190.6, 188.4), 1.3, 1.3, 3.1, 3, 2, P(c=(.05, .06, .09)))], base=(.3, (.20, .15, .13)), band=[(6.95, .14, (.45, .45, .44), .2)], door=[(g(186.3)[0], .3, .95, 2.7, wh)], dorm=[(g(192.2, 189.7, 187.2), 1.35, 1.6, 'tri', wh)]), l=N_, D=9, e=7.1, r=3.4, wall=b2, roof=TILE); f = ef(c, y0, y1, N_); L = f.L
    x0, x1 = g(194.0)[0] * L, g(192.1)[0] * L; f.rect(x0, x1, .1, 3.2, sg, .06)
    for i in range(10): x = x0 + (x1 - x0) * i / 9; f.rect(x - .012, x + .012, .1, 3.2, (.12, .06, .03), .08)
    f.rect(x0, x1, 2.6, 2.68, (.25, .12, .05), .08); f.box(x0 + .15, x0 + .6, 1.0, 2.1, wh, .16); x = g(186.3)[0] * L; f.rect(x - .28, x + .28, 1.1, 2.1, dk, .09); f.box(x - .45, x + .85, 3.35, 4.1, (.03, .11, .055), .22); f.label(x + .2, 3.75, 1.2, .42, .25, 'Slottet', '#f2f2ea'); f.box(x - .7, x + .7, 0, .28, STONE, .6)
    for y in (189.55, 187.3): x = g(y)[0] * L; f.rect(x - .26, x + .26, 1.5, 2.3, (.10, .08, .07), .06); f.rect(x - .2, x + .2, 1.57, 2.2, (.62, .62, .58), .08)
    add(c, ('Slottet', 'mad', 'bar', (-65, 187.5)))
    y0, y1 = 194.5, 205.8; b3 = B(.29, .12, .08); g = lambda *y: ex(y0, y1, *y); bk = (.022, .022, .022)
    u = lambda z: [(g(204.3, 196.2), 1.95, z, z + 1.35, 2, 1, P(c=b3[:3])), (g(201.1, 199.3), 1.05, z, z + 1.35, 1, 1, P(c=b3[:3]))]
    c = east('Ozzy Mex', y0, y1, P(win=u(4.5) + u(7.15), band=[(9.4, .2, b3, .16)], area=[(0, 1, 0, 3.7, (.60, .60, .60)), (g(200.0)[0], g(198.4)[0], 0, 3.1, bk), (g(198.0)[0], g(194.7)[0], 2.6, 3.3, wh)], shop=[(g(205.4)[0], g(200.3)[0], *T('restaurant', None, fr=wh, base=.75, top=2.55, door=.98, pane=2.0)), (g(197.8)[0], g(195.0)[0], *T('neutral', None, fr=wh, base=.55, top=2.5, door=.05, pane=2.4))], door=[(g(199.1)[0], .15, .9, 2.2, (.035, .03, .032))]), l=N_, D=9.3, e=9.7, r=2.6, wall=b3, roof=SLATE); f = ef(c, y0, y1, N_); L = f.L
    x0, x1 = 0, g(199.4)[0] * L; f.box(x0, x1, 2.85, 3.0, wh, 1.1); f.box(x0, x1, 3.0, 3.75, bk, 1.05); q = (x0 + x1) / 2
    f.label(q - .85, 3.38, 1.5, .52, 1.08, 'OZZY', '#f0f0f0'); f.label(q + .85, 3.38, 1.3, .52, 1.08, 'MEX', '#c8b82e')
    for s_ in (-1, 1): f.rect(q + s_ * 2.6 - .9, q + s_ * 2.6 + .9, 3.36, 3.39, (.55, .47, .06), 1.07)
    x = x1 + .1; f.box(x - .04, x + .04, 2.0, 2.6, bk, .95, .3); add(c, ('Ozzy Mex', 'mad', 'restaurant', (-71, 202.5)))
    # --- Slotsgade 30: the long half-timbered warehouse; the north end stands on posts over the pavement
    y0, y1, ym = 205.8, 224.8, 222.3; yl, tb = (.56, .36, .085), (.028, .025, .023); g = lambda *y: ex(y0, ym, *y); D, e, r = 9.4, 6.0, 6.3; tl = (.33, .12, .07)
    c = east('Slotsgade 30', y0, ym, P(), l=N_, D=D, e=e, r=r, wall=yl, roof=tl); f = ef(c, y0, ym, N_); L = f.L
    timbered(f, 0, L, [(0, .75), (1.45, .16), (3.1, .2), (3.42, .2), (4.15, .15), (5.75, .25)], [i * (L - .2) / 19 + .1 for i in range(20)], [])
    for x in (1.7, 6.5, 11.2, 15.4):
        for z0, z1 in ((.8, 3.1), (3.6, 5.75)): f.poly([(x, z0), (x + .18, z0), (x + 1.1, z1), (x + .92, z1)], tb, .075)
    def small(f, x, z): f.rect(x - .5, x + .5, z - .06, z + 1.35, yl, .08); f.poly([(x - .36, z), (x + .36, z), (x + .36, z + 1.05), (x + .2, z + 1.18), (x - .2, z + 1.18), (x - .36, z + 1.05)], (.05, .06, .07), .1); [f.rect(x + d - .015, x + d + .015, z, z + 1.1, (.17, .18, .19), .11) for d in (-.18, 0, .18)]; [f.rect(x - .36, x + .36, z + h_, z + h_ + .03, (.17, .18, .19), .11) for h_ in (.35, .72)]
    for y in (220.7, 218.3, 215.9, 213.5, 211.1, 208.6): small(f, g(y)[0] * L, 4.4)
    for y in (220.6, 218.2, 215.8, 213.4): small(f, g(y)[0] * L, 1.75)
    x = g(210.9)[0] * L; f.rect(x - .6, x + .6, .2, 3.0, tb, .1); f.rect(x - .48, x + .48, .4, 2.9, GLASS, .12); x = g(207.0)[0] * L; f.rect(x - .75, x + .75, .5, 3.1, (.04, .04, .042), .1); f.rect(x - .75, x + .75, 2.7, 3.1, (.33, .36, .40), .12); f.label(x, 2.9, 1.4, .26, .14, 'GALLERI FINNERMANN', '#f4f4f4'); f.label(g(209.2)[0] * L, 2.85, 1.2, .36, .13, 'GALLERI', '#1c1c1c', '#e8e8e6')
    for i in range(3): f.box(x - .9, x + .9, i * .17, (i + 1) * .17, (.13, .125, .12), 1.0 - i * .3)
    f.box(g(216.9)[0] * L - .05, g(216.9)[0] * L + .05, 0, 5.9, (.42, .44, .46), .16)
    # hoist dormer in weathered boards
    x, w = g(211.0)[0] * L, 2.6; bo = (.16, .15, .14); f.rect(x - w / 2, x + w / 2, e, e + 2.2, bo, .02); f.poly([(x - w / 2, e + 2.2), (x + w / 2, e + 2.2), (x, e + 4.0)], bo, .02); f.rect(x - .6, x + .6, e + .2, e + 2.1, (.09, .085, .08), .04); k1 = r / (D / 2)
    for s_ in (-1, 1): c.quad([f.p(x + s_ * w / 2, e, .02), f.p(x + s_ * w / 2, e + 2.2, .02), f.p(x + s_ * w / 2, e + 2.2, -2.2 / k1), f.p(x + s_ * w / 2, e, 0)][::s_ and (1 if s_ < 0 else -1)], bo); q = [f.p(x + s_ * (w / 2 + .25), e + 1.9, .9), f.p(x, e + 4.05, .9), f.p(x, e + 4.05, -4.05 / k1), f.p(x + s_ * (w / 2 + .25), e + 1.9, -1.9 / k1)]; c.slope(q if s_ > 0 else q[::-1], tl); c.quad([(*p[:2], p[2] - .06) for p in (q[::-1] if s_ > 0 else q)], bo)
    # the overhanging north end
    a, b = _aty(N_, y1), _aty(N_, ym); f = c.face(a, b); L = f.L; n = f.n; bA, bB = (a[0] - n[0] * D, a[1] - n[1] * D), (b[0] - n[0] * D, b[1] - n[1] * D); z0 = 2.95
    f.rect(0, L, z0, e, yl); timbered(f, 0, L, [(z0, .25), (3.42, .2), (4.15, .15), (5.75, .25)], [.1, L / 3, L * 2 / 3, L - .1], []); f.poly([(.15, 3.6), (.33, 3.6), (1.0, 5.75), (.82, 5.75)], tb, .075)
    h = c.face(bB, bA); h.rect(0, h.L, z0, e, yl); G = c.face(bA, a); G.rect(0, G.L, z0, e, yl); G.poly([(0, e), (G.L, e), (G.L / 2, e + r)], yl); G.rect(0, G.L, z0, z0 + .12, (.42, .27, .07), .03); m = G.L / 2
    for x in (m - 2.5, m, m + 2.5): small(G, x, 4.5)
    for x in (m - 1.2, m + 1.2): small(G, x, 7.0)
    small(G, m, 9.2)
    for x, z, w_, h_ in ((m + 2.6, 5.7, 1.2, .5), (m + 1.9, 8.2, .8, .5), (m - 2.0, 6.6, .9, .4)): G.poly([(x - w_ / 2, z), (x + w_ * .3, z - h_ * .4), (x + w_ / 2, z + h_ * .3), (x, z + h_)], (.50, .47, .40), .01)
    c.quad([(*p, z0) for p in (bA, a, b, bB)], (.14, .10, .06)); c.quad([(*p, z0) for p in (bB, b, a, bA)], (.14, .10, .06))
    rA, rB = (a[0] - n[0] * D / 2, a[1] - n[1] * D / 2), (b[0] - n[0] * D / 2, b[1] - n[1] * D / 2); c.slope([f.p(-.15, e - .4, .3), f.p(L, e - .4, .3), (*rB, e + r), (*rA, e + r)], tl); c.slope([(*bB, e), (*bA, e), (*rA, e + r), (*rB, e + r)], tl)
    for i in range(5):                                   # posts with climbers
        t = i / 4; p = (a[0] + (bA[0] - a[0]) * (t * .96 + .02) - f.t[0] * -.2, a[1] + (bA[1] - a[1]) * (t * .96 + .02) - f.t[1] * -.2); sq = lambda k: [(p[0] - k, p[1] - k), (p[0] + k, p[1] - k), (p[0] + k, p[1] + k), (p[0] - k, p[1] + k)]
        c.block(sq(.2), 0, .7, tb); c.block(sq(.17), .7, z0, yl)
        ivy(c, p, .5, .5, 2.9, 90, i)
    e_ = _aty(N_, y0); g_ = c.face((e_[0] - n[0] * D, e_[1] - n[1] * D), bB); n_ = round(g_.L / .95); g_.rect(0, g_.L, 0, e, yl, .12); [g_.window((i + .5) * g_.L / n_, 4.75, 5.7, .62, 2, 1, (.05, .05, .05), .13) for i in range(1, n_, 3)]      # timber on the garden side too, as seen from Rosenvaenget
    timbered(g_, 0, g_.L, [(0, .5), (1.45, .16), (3.1, .2), (3.42, .2), (4.6, .15), (5.75, .25)], [i * (g_.L - .2) / n_ + .1 for i in range(n_ + 1)], [], o=.15); timbered(h, 0, h.L, [(z0, .25), (3.42, .2), (4.6, .15), (5.75, .25)], [.1, h.L / 3, h.L * 2 / 3, h.L - .1], [])
    c.clear = Polygon([a, b, bB, bA]).buffer(.1); add(c, ('Galleri Finnermann', 'butik', 'kultur', (-73, 207)))
    # the small orange wing on the north side of the warehouse
    a, b = (-62.2, 229.2), (-70.7, 227.6); oz = (.56, .22, .07); c = house('Slotsgade 30, sidefløj', [a, b], [P()], D=5.6, e=3.1, r=2.9, wall=oz, roof=tl); f = c.face(a, b); L = f.L; timbered(f, 0, L, [(0, .3), (1.5, .15), (2.9, .2)], [i * (L - .2) / 8 + .1 for i in range(9)], [(.3, 2.9)])
    g_ = c.face((a[0] - f.n[0] * 5.6, a[1] - f.n[1] * 5.6), a); timbered(g_, 0, 5.6, [(0, .3), (1.5, .15), (2.9, .2)], [i * 5.4 / 4 + .1 for i in range(5)], [(.3, 2.9)]); g_.rect(2.7, 2.9, 3.1, 5.9, (.028, .025, .023), .07); g_.rect(1.5, 4.1, 4.3, 4.45, (.028, .025, .023), .07)
    for x_ in (0, 5.6): g_.poly([(x_, 3.0), (x_ + (.3 if x_ < 1 else -.3), 3.0), (2.8, 5.75), (2.8, 6.0)] if x_ < 1 else [(x_ - .3, 3.0), (x_, 3.0), (2.8, 6.0), (2.8, 5.75)], (.028, .025, .023), .075)
    for x in (.22, .75): f.window(x * L, 1.1, 2.6, 1.0, 1, 1, (.05, .05, .05), .08, .1)
    x = .5 * L; f.rect(x - .5, x + .5, .1, 2.6, (.12, .125, .11), .1); add(c)
    return H

def faergestraede():
    """Faergestraede from Torvet to the harbour, both sides, from pictures of September 2025"""
    H = []; add = lambda h, *pois: (H.append(h), setattr(h, 'pois', list(pois)))
    wh, lg, dk = (.72, .72, .70), (.46, .47, .48), (.035, .035, .037)
    S = LineString([(-54.45, 1.6), (-71.7, 1.4), (-71.75, .8), (-81, .6), (-81.05, 1.2), (-123.8, .3)])
    def at(x, l=S):
        for a, b in zip(l.coords, l.coords[1:]):
            if b[0] <= x <= a[0]: t = (a[0] - x) / (a[0] - b[0]); return (x, a[1] + (b[1] - a[1]) * t)
    def south(name, x0, x1, seg, **kw): return house(name, [at(x0), at(x1)], [seg], **kw)                # x0 = east end
    sf = lambda c, x0, x1: c.face(at(x0), at(x1)); G = lambda x0, x1: (lambda *x: [(x0 - v) / (x0 - x1) for v in x])
    # ================================================================ south side, from Torvet to the west
    # --- the merchant's museum: a tall brick gable and the main house with its arched door and red ramp
    mb = B(.33, .19, .12); ms = (.20, .10, .065); w_ = P(c=ms); gb = (.17, .19, .15)
    x0, x1 = -54.5, -60.2; g = G(x0, x1)
    c = south('Museet, gavlhus', x0, x1, P(win=[(g(-56.2, -58.4), 1.2, 1.85, 3.55, 4, 4, w_), (g(-56.2, -58.4), 1.15, 5.25, 7.1, 4, 4, w_)], base=(.25, (.10, .10, .10)), area=[(a - .1, a + .1, .3, .85, gb) for a in g(-56.2, -58.4)], gable=[(.5, 5.6, 4.6, 'tri', mb, P(win=[(1.0, 1.35, 2.35, 4, 2)]))]), D=9, e=7.7, r=4.7, wall=mb, roof=TILE); add(c)
    x0, x1 = -60.2, -71.65; g = G(x0, x1); up = g(-61.2, -64.0, -66.5, -69.0)
    c = south('Museet', x0, x1, P(win=[(g(-61.3, -66.6, -69.2), 1.3, 2.05, 3.7, 4, 4, w_), (up, 1.2, 5.3, 7.15, 4, 4, w_)], base=(.95, (.17, .16, .15)), area=[(a - .062, a + .062, .15, .8, gb) for a in g(-61.3, -66.6, -69.2)], band=[(7.75, .12, ms, .1), (8.0, .25, ms, .2)]), D=9, e=8.3, r=3.4, wall=mb, roof=TILE); f = sf(c, x0, x1); L = f.L; X = lambda x: g(x)[0] * L
    x = X(-64.0); hd = lambda r: [(x + r * math.cos(a), 2.85 + r * math.sin(a)) for a in [math.pi * i / 12 for i in range(13)]]
    f.poly([(x - 1.35, .8), (x + 1.35, .8)] + hd(1.35), ms, .05); f.poly([(x - 1.05, .8), (x + 1.05, .8)] + hd(1.05), (.06, .075, .045), .07); f.poly([(x - .9, 2.95), (x + .9, 2.95)] + hd(.9)[1:-1], GLASS, .09)
    for s_ in (-1, 1): f.box(x + s_ * 1.2 - .25, x + s_ * 1.2 + .25, 2.6, 2.85, STONE, .12); f.rect(x + s_ * .5 - .33, x + s_ * .5 + .33, 1.75, 2.75, GLASS, .09); f.rect(x + s_ * .5 - .33, x + s_ * .5 + .33, 1.0, 1.55, (.04, .05, .03), .09)
    f.rect(x - .02, x + .02, .8, 2.85, BLACK, .1); f.box(x - .15, x + .15, 3.75, 4.3, STONE, .14); f.box(x - .14, x + .14, 2.95, 3.5, (.30, .28, .22), .45, .2); f.rect(X(-62.75) - .45, X(-62.75) + .45, 1.75, 2.75, (.45, .45, .44), .08); f.rect(X(-62.75) - .33, X(-62.75) + .33, 1.88, 2.62, (.34, .30, .22), .1)
    for xb in (-62.4, -67.8):                            # the red banners on their brackets
        x = X(xb); f.box(x - .025, x + .025, 4.65, 7.0, (.40, .07, .045), 1.0, .2)
        for z in (4.6, 7.0): f.box(x - .03, x + .03, z, z + .05, BLACK, 1.1)
    rd, wd = (.50, .085, .04), (.20, .165, .13); xa, xb, xc = X(-60.9), X(-65.6), X(-66.9); o0, o1 = .12, 1.55      # ramp: from the east up to the door, steps on the west side
    x_ = xa - 6.0; q = lambda s_, z, o: f.p(s_, z, o); c.quad([q(x_, .06, o1), q(xa, .8, o1), q(xa, .8, o0), q(x_, .06, o0)], wd); c.quad([q(xa, .8, o1), q(xb, .8, o1), q(xb, .8, o0), q(xa, .8, o0)], wd); f.poly([(x_, 0), (xb, 0), (xb, .8), (xa, .8), (x_, .06)], (.24, .20, .16), o1)
    for i in range(4): f.box(xb + i * .33, xb + (i + 1) * .33, 0, .8 - (i + 1) * .16, wd, o1 - .05, o0)
    top = lambda s_: 0 if s_ < x_ else .06 + .74 * min(1, (s_ - x_) / (xa - x_))
    for i in range(33):
        s_ = x_ + .1 + (xb - x_ - .2) * i / 32; z = top(s_); w = .035 if i % 4 == 0 else .014; f.box(s_ - w, s_ + w, z, z + .95, rd, o1 + .03, o1 - .03)
    for z in (.12, .92): f.poly([(x_ + .05, top(x_ + .05) + z), (xa, .8 + z), (xb, .8 + z), (xb, .86 + z), (xa, .86 + z), (x_ + .05, top(x_ + .05) + z + .06)], rd, o1 + .04); bk = c.face(f.p(L, 0, o1 - .04)[:2], f.p(0, 0, o1 - .04)[:2]); bk.poly([(L - xb, .8 + z), (L - xa, .8 + z), (L - x_ - .05, top(x_ + .05) + z), (L - x_ - .05, top(x_ + .05) + z + .06), (L - xa, .86 + z), (L - xb, .86 + z)], rd)
    add(c, ('Falsters Minder', 'butik', 'kultur', (-64, 0)))
    # --- Faergestraede 1: three floors of red brick, hairdresser below
    x0, x1 = -71.75, -81.0; g = G(x0, x1); b1 = B(.39, .165, .095); u5 = g(-72.65, -74.3, -76.1, -77.9, -79.6); bd = (.27, .10, .06); st = P(c=bd)
    c = south('Færgestræde 1', x0, x1, P(win=[(g(-75.9, -77.6), 1.15, 1.1, 3.15, 2, 2, st), (u5, 1.1, 4.6, 6.15, 2, 2, st), (u5, 1.0, 7.6, 9.0, 2, 2, st)], base=(.55, (.20, .20, .20)), band=[(3.65, .13, bd, .05), (4.35, .13, bd, .05), (9.6, .2, bd, .1), (9.9, .2, bd, .22)], shop=[(g(-71.85)[0], g(-73.15)[0], *T('frisor', None, fr=wh, base=1.0, top=3.1, door=None, pane=1.2, basec=(.22, .10, .065)))], door=[(g(-74.15)[0], .3, .95, 2.75, wh), (g(-79.3)[0], .3, .9, 2.75, wh)], dorm=[([.2, .5, .8], 1.35, 1.35, 'flat', lg, P(nx=2, t=.3))]), kind='mansard', D=9.5, e=10.2, r=3.5, wall=b1, roof=TILE, side=(.55, .54, .51)); f = sf(c, x0, x1); L = f.L; X = lambda x: g(x)[0] * L
    f.rect(X(-74.15) - .36, X(-74.15) + .36, .5, 2.9, GLASS, .09); f.rect(X(-79.3) - .3, X(-79.3) + .3, 1.5, 2.9, GLASS, .09)
    for i in range(5): f.box(X(-78.55) - .17, X(-78.55) + .17, .5 + i * .32, .79 + i * .32, wh, .2)
    x = X(-74.9); f.box(x - .04, x + .04, 3.05, 3.85, BLACK, 1.15, .15)
    for a, b in ((f.p(x - .05, 0, .15), f.p(x - .05, 0, 1.15)), (f.p(x + .05, 0, 1.15), f.p(x + .05, 0, .15))): k = c.face(b[:2], a[:2]); k.label(k.L / 2, 3.45, .85, .5, .01, 'HÅR STUDIET', '#f2f2f2')
    add(c)
    # --- Faergestraede 3 (grey), 5 (yellow), 7 (dark blue, Salon 1001)
    x0, x1 = -81.05, -89.05; g = G(x0, x1); g3, w3 = (.17, .185, .20), (.50, .51, .52); fr = P(s='sur', c=w3)
    c = south('Færgestræde 3', x0, x1, P(win=[(g(-83.6, -85.6, -87.7), .95, 1.2, 2.4, 2, 3, P(c=(.10, .11, .125))), (g(-81.95, -83.9, -85.75, -87.7), .95, 3.75, 5.2, 2, 2, fr)], base=(.4, (.12, .13, .14)), band=[(3.45, .12, g3, .1), (5.6, .16, w3, .1), (5.8, .22, w3, .22)], area=[(.06, .97, 2.7, 3.2, (.62, .63, .64))], door=[(g(-81.75)[0], .1, .95, 2.35, wh)]), D=8.5, e=6.0, r=3.0, wall=g3, roof=TILEB); f = sf(c, x0, x1); x = g(-81.75)[0] * f.L
    for i in (-1, 1): [f.rect(x + i * .2 - .17, x + i * .2 + .17, 1.0 + j * .48, 1.42 + j * .48, GLASS, .09) for j in range(3)]
    f.label(x, 2.62, .3, .16, .05, '3', '#ffffff', '#22408a'); add(c)
    x0, x1 = -89.05, -98.0; g = G(x0, x1); y5 = (.55, .40, .20); st = P(c=(.17, .18, .20))
    c = south('Færgestræde 5', x0, x1, P(win=[(g(-91.9, -93.45, -95.1, -96.8), .95, 1.05, 2.5, 2, 3, st), (g(-90.3, -92.0, -93.4, -95.1, -96.8), .85, 3.75, 5.05, 2, 3, st)], base=(.3, (.10, .10, .10)), door=[(g(-90.45)[0], .1, .95, 2.4, (.03, .05, .035))], band=[(5.6, .3, y5, .15)], dorm=[(g(-93.3, -95.9), 1.15, 1.35, 'tri', wh, P(rc=lg, cheek=wh, t=.8))]), D=8.5, e=5.95, r=3.4, wall=y5, roof=TILE); add(c)
    x0, x1 = -98.0, -106.2; g = G(x0, x1); b7 = (.062, .068, .092); st = P(c=(.08, .09, .14)); u5 = g(-98.8, -100.5, -102.2, -103.7, -105.3)
    c = south('Færgestræde 7', x0, x1, P(win=[(g(-103.75, -105.35), 1.0, 1.15, 2.6, 2, 3, st), (u5, .95, 4.2, 5.4, 2, 3, st)], base=(.35, (.04, .045, .07)), band=[(6.05, .35, wh, .22)], area=[(g(-98.6)[0], g(-99.4)[0], 3.2, 3.6, (.11, .12, .17)), (g(-101.6)[0], g(-102.7)[0], 3.3, 3.75, (.11, .12, .17)), (g(-104.8)[0], g(-105.7)[0], 3.3, 3.65, (.11, .12, .17))], shop=[(g(-100.05)[0], g(-101.15)[0], *T('frisor', None, fr=wh, base=1.15, top=2.6, door=None, pane=.55, basec=b7))], door=[(g(-98.8)[0], .1, .95, 2.45, wh), (g(-102.1)[0], .1, .95, 2.45, wh)]), D=9, e=6.4, r=3.5, wall=b7, roof=TILEB); f = sf(c, x0, x1); X = lambda x: g(x)[0] * f.L
    for x in (X(-98.8), X(-102.1)):
        for i in (-1, 1): [f.rect(x + i * .2 - .17, x + i * .2 + .17, 1.0 + j * .48, 1.42 + j * .48, GLASS, .09) for j in range(3)]
    for xx in (-101.35, -102.9): x = X(xx); f.rect(x - .26, x + .26, 1.5, 2.3, (.12, .13, .18), .06); f.label(x, 2.0, .42, .2, .08, 'SALON', '#e8e8ea'); f.label(x, 1.74, .38, .2, .08, '1001', '#e8e8ea')
    x = X(-101.75); f.box(x - .025, x + .025, 2.9, 3.75, BLACK, .08); f.box(x - .025, x + .025, 3.7, 3.75, BLACK, 1.35); f.box(x - .02, x + .02, 2.85, 3.45, (.10, .10, .105), 1.3, .65); f.box(x - .025, x + .025, 3.0, 3.3, lg, 1.18, .8)
    add(c)
    # --- Faergestraede 9: the long low ochre house on the corner of Toldbodgade, and its side wing
    x0, x1 = -106.2, -123.8; g = G(x0, x1); oc = (.53, .275, .055); st = P(c=(.06, .06, .06)); gy = (.10, .115, .14); pl = (.045, .042, .042)
    c = south('Færgestræde 9', x0, x1, P(win=[(g(-107.5, -109.25, -110.95, -112.65, -116.15, -118.25, -120.35, -122.1), 1.05, 1.1, 2.6, 2, 3, st)], base=(.5, pl), band=[(2.8, .5, wh, .08), (3.3, .25, wh, .24)], door=[(g(-114.25)[0], .25, 1.05, 2.4, wh)], dorm=[(g(-111.4, -120.1), 1.1, 1.45, 'tri', gy, P(cheek=gy, t=1.1, rc=gy, cap=lg))]), D=9.6, e=3.55, r=5.0, wall=oc, roof=(.29, .10, .055)); f = sf(c, x0, x1)
    for x, d in ((-108.6, 1.4), (-116.0, 1.5)):          # skylights
        for z in (4.6, 5.5): u = (z - 3.55) / 5 * 4.8; c.quad([f.p(g(x)[0] * f.L - .35, z, -u + .3), f.p(g(x)[0] * f.L + .35, z, -u + .3), f.p(g(x)[0] * f.L + .35, z + .7, -u - .37), f.p(g(x)[0] * f.L - .35, z + .7, -u - .37)], (.10, .10, .10))
    a = at(x1); b = (a[0] - f.n[0] * 9.6, a[1] - f.n[1] * 9.6); k = c.face(a, b); s_ = lambda y: math.dist(a, (a[0] + (b[0] - a[0]) * (a[1] - y) / (a[1] - b[1]), y))
    k.rect(0, k.L, 0, .55, pl, .03)
    for y, z0, z1, w in ((-1.7, 1.2, 2.75, 1.25), (-6.6, 1.35, 2.65, .8), (-3.4, 4.15, 5.35, .85), (-5.9, 4.1, 5.15, .6)): k.rect(s_(y) - w / 2 - .06, s_(y) + w / 2 + .06, z0 - .12, z0, dk, .06); k.window(s_(y), z0, z1, w, 2, 3, wh, .07, .06)
    k.label(s_(-.9), 3.3, .9, .2, .06, 'Toldbodgade', '#ffffff', '#16243e'); k.box(s_(-5.2) - .15, s_(-5.2) + .15, 2.9, 3.5, (.06, .055, .05), .75, .45); k.box(s_(-5.2) - .03, s_(-5.2) + .03, 2.7, 2.76, (.06, .055, .05), .65); add(c)
    tt = lambda y: (-123.8 + 2.4 * (.3 - y) / 19.2, y); ya, yb = -9.35, -18.7
    c = house('Toldbodgade 1', [tt(ya), tt(yb)], [P()], D=6.2, e=3.0, r=2.9, wall=oc, roof=TILE); f = c.face(tt(ya), tt(yb)); L = f.L; X = lambda y: L * (ya - y) / (ya - yb); f.rect(0, L, 0, .4, pl, .03)
    for y in (-14.4, -16.1): f.rect(X(y) - .58, X(y) + .58, 1.3, 1.42, pl, .07); f.window(X(y), 1.42, 2.6, 1.0, 2, 3, wh, .07, .06)
    f.rect(X(-10.3), X(-12.3), .05, 2.65, (.10, .075, .055), .05); f.rect(X(-11.3) - .02, X(-11.3) + .02, .05, 2.65, BLACK, .07); dress(c, f, P(dorm=[([X(-15.4) / L], 1.15, 1.4, 'tri', gy, P(cheek=wh, rc=gy, cap=lg))]), 3.0, 2.9, lambda t: 3.0 + 2.9 / 3.1 * t, lambda z: (z - 3.0) / (2.9 / 3.1), oc, TILE, 'saddle'); add(c)
    # ================================================================ north side
    # --- the wall round Nordea's parking deck. The street climbs beside it in reality; here the ground is level, so the wall gets lower towards Nordea instead
    rb, cc, bf = B(.42, .13, .07), (.30, .285, .255), (.13, .17, .25)
    pts = [(-82.0, 8.75, .9), (-119.2, 7.1, 2.15), (-121.6, 9.6, 2.2), (-120.6, 26.8, 2.2), (-112.0, 27.3, 2.2)]; fp = LineString([p[:2] for p in pts]).buffer(.17, cap_style=2, join_style=2); c = Hus('Nordeas parkeringsdæk'); c.foot = fp; c.parts = [fp]
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        for sd in (1, -1):                               # street side and deck side
            A, Q = (q, p) if sd > 0 else (p, q); f = c.face(A[:2], Q[:2]); L = f.L; za, zq = A[2], Q[2]; o = .17; zt = lambda s_: za + (zq - za) * s_ / L; b_ = .55
            m, M = (-.13, L + .13) if sd > 0 else (0, L); f.poly([(m, 0), (M, 0), (M, zq - b_), (m, za - b_)], rb, o); m -= .07 * (sd > 0); M += .07 * (sd > 0); f.poly([(m, za - b_), (M, zq - b_), (M, zq), (m, za)], cc, o + .07); f.poly([(m, 0), (M, 0), (M, .15), (m, .15)], cc, o + .03)
            if sd > 0:
                c.quad([f.p(0, za, o + .07), f.p(L, zq, o + .07), f.p(L, zq, -.24), f.p(0, za, -.24)], cc)
                n = int(L // 1.55)
                for j in range(n + 1): s_ = L * j / max(1, n); f.box(s_ - .035, s_ + .035, zt(s_), zt(s_) + 1.05, bf, .035, -.035)
                for zz in (.12, .62): f.poly([(0, za + zz), (L, zq + zz), (L, zq + zz + .045), (0, za + zz + .045)], bf, .02); f.poly([(0, za + zz + .045), (L, zq + zz + .045), (L, zq + zz), (0, za + zz)], bf, -.02)
                m = int(L / .31)
                for j in range(m):                       # loops
                    s_ = L * (j + .5) / m; z = zt(s_)
                    for d in (-.09, .09): f.box(s_ + d - .012, s_ + d + .012, z + .12, z + .98, bf, .012, -.012)
                    f.box(s_ - .09, s_ + .09, z + .97, z + 1.0, bf, .012, -.012)
                for j in range(int(L // 6)):             # groups of three narrow vents
                    for d in (-.75, 0, .75):
                        s_ = 3 + j * 6 + d; z = zt(s_) - b_ - .25
                        if s_ < L - .4 and z > .75: f.rect(s_ - .13, s_ + .13, z - .75 if z > 1.1 else z - .35, z, (.09, .10, .085), o + .02)
    f = c.face((-120.6, 26.8), (-121.6, 9.6)); L = f.L; f.rect(8.0, 9.0, .1, 1.62, (.42, .42, .40), .2); f.rect(12.2, 15.4, .05, 1.62, (.05, .055, .06), .2); f.rect(13.1, 14.2, .05, 1.62, (.36, .37, .37), .22)
    f = c.face((-121.6, 9.6), (-119.2, 7.1)); f.label(f.L / 2, 1.35, 2.4, .32, .27, 'Nordea P', '#1a1a78', '#e4e6ec')
    a, b = (-81.9, 8.75), (-78.6, 9.6); k = c.face(a, b); k.rect(0, k.L, 0, 1.35, rb, .1); k.box(0, k.L, 1.35, 1.45, TILE, .2, -.2); k.label(k.L / 2, .95, 1.7, .4, .13, 'Nordea', '#1a1a78', '#e4e6ec'); c.face(b, a).rect(0, k.L, 0, 1.35, rb, .1); add(c)
    # --- Faergegaarden: white towards Faergestraede, a curved gable over the cut corner, peach-coloured gable towards Vestergade
    A, C1, C2, D1 = (-147.6, 6.7), (-133.1, 6.5), (-131.1, 8.2), (-131.1, 17.4); fw, pc = (.71, .69, .62), (.58, .42, .26); LA = 14.5; gg = lambda *x: [(x_ + 147.6) / LA for x_ in x]; pw = P(c=dk)
    c = house('Færgegaarden', [A, C1, C2, D1], [P(base=(.3, dk), band=[(3.35, .14, wh, .12), (3.55, .14, wh, .26)]), P(cham=True, wall=fw, base=(.3, dk)), P(wall=pc, base=(.3, dk), win=[([.13, .37, .61, .87], 1.0, .75, 2.4, 2, 2, pw)], gable=[(.5, 9.15, 4.9, 'tri', pc)])], D=9.2, e=3.75, r=4.9, wall=fw, roof=TILE, side=pc); f = c.face(A, C1); L = f.L
    for x in gg(-134.0, -136.1, -138.4, -140.7, -143.0, -145.3):                                     # arched recesses
        x *= L; f.poly([(x - .82, .3), (x + .82, .3), (x + .82, 2.75), (x + .5, 2.95), (x, 3.03), (x - .5, 2.95), (x - .82, 2.75)], pc, .02); f.poly([(x - .8, .3), (x + .8, .3), (x + .8, .95), (x - .8, .95)], fw, .04); f.rect(x - .7, x + .7, .95, 1.05, dk, .09); f.window(x, 1.05, 2.6, 1.3, 2, 2, wh, .08, .06)
    for i in range(int(L / .5)): f.box(.1 + i * .5, .28 + i * .5, 3.12, 3.35, wh, .12)
    xa, xb = gg(-145.3, -135.9); xa *= L; xb *= L; kk = 4.9 / 4.6; o = .7; z0 = 3.75 + kk * o; zt = z0 + 1.5; f.rect(xa, xb, z0, zt, pc, -o); f.box(xa - .15, xb + .15, zt, zt + .12, lg, -o + .2, -o - 1.6)                       # long dormer
    for s_ in (xa, xb): q = [f.p(s_, z0, -o), f.p(s_, zt, -o - 1.45), f.p(s_, zt, -o - 1.45), f.p(s_, zt, -o)]; c.quad(q if s_ == xb else q[::-1], pc)
    for x in (.11, .37, .63, .89): f.window(xa + x * (xb - xa), z0 + .2, zt - .15, .95, 2, 1, wh, .08, -o + .04)
    k = c.face(C1, C2); L = k.L; m = L / 2; o = .33; k.box(0, L, 0, 5.3, fw, o, -.12); k.rect(0, L, 0, .3, dk, o + .02)                                                  # the corner wall with its curved top
    arc = [(L, 5.3), (L - .12, 5.5), (L - .4, 5.62)] + [(m + .92 * math.cos(t), 5.62 + .8 * math.sin(t)) for t in [math.pi * i / 12 for i in range(13)]] + [(.4, 5.62), (.12, 5.5), (0, 5.3)]; k.poly(arc, fw, o); kb = c.face(k.p(L, 0, -.12)[:2], k.p(0, 0, -.12)[:2]); kb.poly([(L - x, z) for x, z in arc][::-1], fw)
    for (a, za), (b, zb) in zip(arc, arc[1:]): q = [k.p(a, za + .1, o + .1), k.p(b, zb + .1, o + .1), k.p(b, zb + .1, -.2), k.p(a, za + .1, -.2)]; c.quad(q, wh); c.quad(q[::-1], wh); k.poly([(b, zb - .06), (a, za - .06), (a, za + .1), (b, zb + .1)], wh, o + .1)
    for x, z in ((.22, 5.62), (m, 6.5), (L - .22, 5.62)): k.box(x - .12, x + .12, z, z + .34, wh, .22, 0)
    k.rect(m - 1.2, m + 1.2, 3.75, 4.3, wh, o + .03); k.label(m, 4.03, 2.2, .4, o + .06, 'FÆRGEGAARDEN', '#3a3530'); k.poly([(m + .32 * math.cos(t), 5.45 + .38 * math.sin(t)) for t in [math.pi * i / 10 for i in range(20)]], wh, o + .03)
    k = c.face(C2, D1)
    for x in (.36, .64): k.rect(x * k.L - .6, x * k.L + .6, 4.02, 4.12, dk, .1); k.window(x * k.L, 4.12, 5.6, 1.0, 2, 2, wh, .08, .06)
    k.label(.6, 3.35, .9, .18, .06, 'Vestergade', '#ffffff', '#16243e'); add(c, ('Færgegaarden', 'butik', 'neutral', (-133, 8)))
    y = lambda *v: [(v_ - 17.4) / 11.3 for v_ in v]
    c = house('Vestergade 30', [(-131.1, 17.4), (-130.4, 28.7)], [P(win=[(y(21.9), 1.3, .75, 2.4, 2, 2, pw), (y(24.5, 27.1), 1.05, .75, 2.4, 2, 2, pw)], base=(.25, dk), band=[(3.0, .3, (.50, .50, .52), .2)], door=[(y(19.2)[0], .1, .95, 2.15, wh)], dorm=[(y(22.1), 1.4, 1.5, 'tri', wh, P(nx=3, cheek=wh, rc=lg, t=.8))])], D=9.3, e=3.3, r=4.2, wall=pc, roof=TILE); f = c.face((-131.1, 17.4), (-130.4, 28.7)); x = y(19.2)[0] * f.L; f.rect(x - .34, x + .34, .3, 2.05, (.30, .33, .33), .09); add(c)
    # --- the white villa with the round bay
    A, C1 = (-159.9, 5.75), (-147.9, 6.55); vg = (.40, .405, .41); g = lambda *x: [(x_ + 159.9) / 12 for x_ in x]; tr = P(c=wh)
    c = house('Færgestræde, hvid villa', [A, C1], [P(win=[(g(-156.4, -152.6), 1.7, 2.1, 3.75, 3, 2, tr), (g(-156.4, -152.6), 1.7, 5.4, 7.05, 3, 2, tr), (g(-156.4, -152.6), 1.4, .25, .85, 3, 1)], base=(1.1, (.55, .55, .54)), band=[(1.1, .14, wh, .06), (7.55, .14, wh, .14), (7.85, .25, wh, .3)], dorm=[(g(-153.2), 2.3, 1.1, 'flat', wh, P(nx=4, t=1.0, cap=lg))])], D=10, e=8.1, r=5.0, wall=(.70, .70, .69), roof=SLATE, side=vg); f = c.face(A, C1); L = f.L; x = g(-149.6)[0] * L
    for i in range(int(L / .45)): f.box(.1 + i * .45, .28 + i * .45, 7.3, 7.55, wh, .12)
    archwin(f, x, 3.9, 6.9, 1.35, wh, bars=3); [f.rect(x - .65, x + .65, 3.9 + i * .6, 3.95 + i * .6, wh, .1) for i in range(1, 6)]
    f.rect(x - 1.0, x + 1.0, .1, 3.0, wh, .1); f.box(x - 1.25, x + 1.25, 3.0, 3.25, wh, .4); f.poly([(x - .6, .3), (x + .6, .3)] + [(x + .6 * math.cos(t), 2.2 + .6 * math.sin(t)) for t in [math.pi * i / 10 for i in range(11)]], (.13, .12, .11), .12); f.box(x - .9, x + .9, 0, .3, STONE, .9)
    back = (A[0] - f.n[0] * 10, A[1] - f.n[1] * 10); k = c.face(back, A); L = k.L                                  # west gable
    for x_ in (3.2,): [k.window(x_, z, z + 1.65, 1.6, 3, 2, wh, .08, .04) for z in (2.1, 5.4)]
    for i in range(4): k.window(3.0 + i * 1.35, 8.75, 9.65, .75, 2, 2, wh, .07, .04)
    m, R = L - 2.4, 1.55; ring = [(m - R * math.cos(math.pi * i / 10), R * math.sin(math.pi * i / 10) * .8) for i in range(11)]; pr = lambda s_, o: k.p(s_, 0, o)[:2]                       # round bay
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        h = c.face(pr(*a), pr(*b)); h.rect(0, h.L, 0, 7.6, vg); h.rect(0, h.L, 1.6, 1.75, wh, .05); h.rect(0, h.L, 4.6, 4.75, wh, .05); h.box(0, h.L, 7.6, 7.85, wh, .12, -.1)
        if i in (1, 2, 4, 5, 7, 8): [h.rect(.03, h.L - .03, z, z + 1.65, wh, .03) for z in (2.1, 5.4)]; [h.rect(.07, h.L - .05, z + za_, z + zb_, GLASS, .045) for z in (2.1, 5.4) for za_, zb_ in ((.08, 1.0), (1.1, 1.57))]
    R2 = 1.75; rg = [pr(m - R2 * math.cos(math.pi * i / 10), R2 * math.sin(math.pi * i / 10) * .8) for i in range(11)]; c.lid(rg, 7.85, COPPER, True); top_ = pr(m, .0)
    for a, b in zip(rg, rg[1:]): c.slope([(*a, 7.85), (*b, 7.85), (*top_, 8.7), (*top_, 8.7)], COPPER)
    add(c)
    # --- the red villa by the harbour road, steep hipped mansard roof
    A, C1 = (-181.0, 6.6), (-171.75, 7.5); rv = B(.29, .105, .06); fb = (.17, .085, .045); e = 5.5; sills = P(c=(.22, .10, .065))
    c = house('Havnepladsen, rød villa', [A, C1], [P(frame=fb, win=[([.31, .72], 1.75, 2.3, 4.2, 4, 4, sills)], band=[(5.0, .12, (.26, .11, .07), .06), (5.25, .12, (.26, .11, .07), .14)], base=(.3, (.15, .10, .08)), cap=(.60, .61, .60))], kind='flat', D=10.4, e=e, wall=rv, side=rv); f = c.face(A, C1); W, D = f.L, 10.4; pt = lambda s_, d: f.p(s_, 0, -d)[:2]
    lv = [(-.35, e - .05), (.25, e + .7), (1.35, e + 3.1), (1.2, e + 3.1), (4.0, e + 5.0)]; sq = lambda i: [pt(i, i), pt(W - i, i), pt(W - i, D - i), pt(i, D - i)]
    for (i0, z0), (i1, z1) in zip(lv, lv[1:]):
        if z1 == z0: continue
        a, b = sq(i0), sq(i1)
        for j in range(4): j2 = (j + 1) % 4; c.slope([(*a[j], z0), (*a[j2], z0), (*b[j2], z1), (*b[j], z1)], TILE)
    c.lid(sq(4.0), e + 5.0, TILE, True); c.block([pt(4.1, 5.8), pt(4.9, 5.8), pt(4.9, 6.6), pt(4.1, 6.6)], e + 4.6, e + 6.0, rv)
    zr = lambda t: e + .7 + 2.4 * (t - .25) / 1.1; inv = lambda z: .25 + (z - e - .7) / 2.4 * 1.1; wl = c.face(pt(0, D), pt(0, 0)); er = c.face(pt(W, 0), pt(W, D)); dd = lambda *x: P(frame=fb, dorm=[(list(x), 1.3, 1.45, 'seg', fb, P(nx=3, t=.45, cheek=lg, rc=(.20, .21, .21), cap=wh))])
    dress(c, f, dd(.31, .74), e, 5.0, zr, inv, rv, TILE, 'mansard'); dress(c, wl, dd(.17, .80), e, 5.0, zr, inv, rv, TILE, 'mansard'); dress(c, er, dd(.3, .7), e, 5.0, zr, inv, rv, TILE, 'mansard')
    for x, w, z0, z1 in ((.16, 1.3, 2.3, 4.2), (.80, 1.5, 3.5, 4.3), (.30, 1.4, .3, 1.2), (.84, 1.4, .3, 1.2)): x *= wl.L; wl.rect(x - w / 2 - .1, x + w / 2 + .1, z0 - .15, z0, (.22, .10, .065), .07); wl.window(x, z0, z1, w, 4, 4 if z1 - z0 > 1.5 else 2, fb, .06, .05)
    x = .48 * wl.L; wl.rect(x - 1.25, x + 1.25, 5.4, 7.6, rv, .06); wl.poly([(x + 1.25 * math.cos(t), 7.6 + 1.25 * math.sin(t)) for t in [math.pi * i / 10 for i in range(11)]], rv, .06); wl.poly([(x - .5, 5.6), (x + .5, 5.6)] + [(x + .5 * math.cos(t), 7.3 + .5 * math.sin(t)) for t in [math.pi * i / 10 for i in range(11)]], dk, .08)
    top_ = [(x - 1.25, 7.6)] + [(x - 1.35 * math.cos(t), 7.65 + 1.35 * math.sin(t)) for t in [math.pi * i / 8 for i in range(9)]] + [(x + 1.25, 7.6)]
    for (a, za), (b, zb) in zip(top_, top_[1:]):
        if b > a + .02: c.slope([wl.p(b, zb, .2), wl.p(a, za, .2), wl.p(a, za, -2.4), wl.p(b, zb, -2.4)][::-1], TILE)
    for s_ in (-1, 1): q = [wl.p(x + s_ * 1.25, 5.4, .06), wl.p(x + s_ * 1.25, 5.4, -.4), wl.p(x + s_ * 1.25, 7.6, -1.6), wl.p(x + s_ * 1.25, 7.6, .06)]; c.quad(q, rv); c.quad(q[::-1], rv)
    wl.box(x - 1.0, x + 1.0, 5.3, 5.5, (.35, .34, .31), 1.0)
    for i in range(3): wl.box(x - .8 + .2 * i, x + .8 - .2 * i, 5.3 - .3 * (i + 1), 5.3 - .3 * i, rv, .75 - .22 * i)
    for i in range(13): s_ = x - .97 + i * 1.94 / 12; wl.box(s_ - .015, s_ + .015, 5.5, 6.4, fb, .97, .93)
    wl.box(x - 1.0, x + 1.0, 6.38, 6.44, fb, 1.0, .93)
    add(c); fc = [pt(-.2, -2.6), pt(W + .6, -2.6)]; k = c.face(*fc); bl = (.02, .13, .42); k.rect(0, k.L, .05, .95, bl, .02); c.face(fc[1], fc[0]).rect(0, k.L, .05, .95, bl, .02); k.box(0, k.L, 0, .15, (.2, .2, .2), .12, -.12)                       # fence with blue tarpaulin
    for i in range(41): s_ = k.L * i / 40; w = .04 if i % 5 == 0 else .014; k.box(s_ - w, s_ + w, .1, 1.7, (.09, .11, .15), .05, -.0)
    k.box(0, k.L, 1.45, 1.5, (.09, .11, .15), .045, -.0)
    # ================================================================ Meny: seven ridges side by side, white boarded gables over ochre walls, glazed entrance on Toldbodgade
    foot = Polygon(_way(381792058)).buffer(0); my, bw = (.56, .335, .095), (.62, .63, .63); E0, E1 = (-135.4, -5.4), (-125.7, -66.3); W0 = (-174.8, -12.9); ln = math.dist(E0, E1); et = ((E1[0] - E0[0]) / ln, (E1[1] - E0[1]) / ln); n0 = math.dist(E0, W0); wd_ = ((W0[0] - E0[0]) / n0, (W0[1] - E0[1]) / n0)
    c = Hus('Meny'); c.foot = foot; c.parts = [foot]; ring = list(foot.exterior.coords)[:-1]; ccw = foot.exterior.is_ccw; e = 4.3; N = 7; sl = (.12, .12, .125)
    for a, b in zip(ring, ring[1:] + ring[:1]):
        a, b = (a, b) if ccw else (b, a); f = c.face(a, b); L = f.L; f.rect(0, L, 0, 2.85, my); f.rect(0, L, 0, .3, (.30, .29, .27), .02); f.rect(0, L, 2.85, 3.35, (.16, .165, .17)); f.box(0, L, 3.35, e, bw, .15); [f.rect(0, L, z, z + .03, (.42, .25, .07), .01) for z in (1.0, 1.9)]
        if L > 6:
            n = max(2, round(L / 8.8))
            for i in range(n + 1): s_ = min(L - .2, max(.2, i * L / n)); f.box(s_ - .18, s_ + .18, 0, 3.9, bw, .28)
    def far(p): r = foot.buffer(.05).intersection(LineString([p, (p[0] + wd_[0] * 60, p[1] + wd_[1] * 60)])); r = min(getattr(r, 'geoms', [r]), key=lambda g_: g_.distance(Point(p))); return max(r.coords, key=lambda q: math.dist(q, p))
    for i in range(N):
        t0, t1 = i * ln / N, (i + 1) * ln / N; pe = lambda t: (E0[0] + et[0] * t, E0[1] + et[1] * t); tm = (t0 + t1) / 2; dl = [math.dist(pe(t), far(pe(t))) for t in (t0 + .3, tm, t1 - .3)]; d0, d1 = min(dl[0], dl[1] + 2), min(dl[2], dl[1] + 2); dm = (d0 + d1) / 2; pw_ = lambda t, d: (pe(t)[0] + wd_[0] * d, pe(t)[1] + wd_[1] * d); z = 7.0
        a, b, m, a2, b2, m2 = pe(t0), pe(t1), pe(tm), pw_(t0, d0), pw_(t1, d1), pw_(tm, dm)
        c.slope([(*a, e), (*a2, e), (*m2, z), (*m, z)], sl); c.slope([(*b2, e), (*b, e), (*m, z), (*m2, z)], sl)
        for f in (c.face(b, a), c.face(a2, b2)):
            L = f.L; f.poly([(0, e - .05), (L, e - .05), (L / 2, z)], bw, .16); f.poly([(0, e - .35), (L, e - .35), (L, e), (0, e)], bw, .17)
            for j in range(1, int(L / .5)): s_ = j * .5; h_ = (z - e) * (1 - abs(s_ - L / 2) / (L / 2)); h_ > .1 and f.rect(s_ - .01, s_ + .01, e - .3, e + h_ - .03, (.42, .43, .43), .175)
        if i == 0:
            for f in (c.face(b, a), c.face(a2, b2)): m_ = f.L / 2; f.rect(m_ - 1.5, m_ + 1.5, 4.55, 5.55, (.52, .02, .025), .3); f.label(m_, 5.05, 2.6, .7, .33, 'MENY', '#ffffff')
            f = c.face(b, a); [(f.rect(s_ - .4, s_ + .4, 1.5, 2.6, (.60, .60, .58), .04), f.rect(s_ - .4, s_ + .4, 2.25, 2.6, (.50, .03, .03), .05)) for s_ in (4.2, 5.3, 6.4)]
        if i == 1:                                       # entrance: red portal under a glass gable
            f = c.face(b, a); m_ = f.L / 2; w = 3.6; o = 1.7; rd = (.52, .02, .025); f.rect(m_ - w, m_ + w, .05, 3.2, dk, .3); q = lambda s_, z_, o_=.34: f.p(s_, z_, o_)
            for s0 in (-3.3, -1.1, 1.1): c.glass([q(m_ + s0, .2), q(m_ + s0 + 2.1, .2), q(m_ + s0 + 2.1, 2.7), q(m_ + s0, 2.7)], 'madvarer', (.13, .15, .9, .73))
            f.box(m_ - w - .1, m_ + w + .1, 3.2, 4.1, rd, o); f.box(m_ - w - .1, m_ - w + .3, 0, 3.2, rd, o, o - .4); f.box(m_ + w - .3, m_ + w + .1, 0, 3.2, rd, o, o - .4); f.rect(m_ - w, m_ + w, 4.1, 6.4, bw, o - .1); f.poly([(m_ - w, 6.4), (m_ + w, 6.4), (m_, 8.0)], (.22, .27, .30), o - .1)
            for s0 in (-w, -w / 2, 0, w / 2, w): f.box(m_ + s0 - .05, m_ + s0 + .05, 4.1, 6.4 + 1.6 * (1 - abs(s0) / w), wh, o - .04, o - .12)
            for s0, s1 in ((-w, m_), (w, m_)): c.slope([f.p(m_ + s0, 6.4, o), f.p(m_, 8.0, o), f.p(m_, 8.0, -4), f.p(m_ + s0, 6.4, -4)][:: 1 if s0 > 0 else -1], (.30, .35, .37)); k = c.face(*((f.p(m_ + s0, 0, o - .1)[:2], f.p(m_ + s0, 0, -4)[:2]) if s0 > 0 else (f.p(m_ + s0, 0, -4)[:2], f.p(m_ + s0, 0, o - .1)[:2]))); k.rect(0, k.L, 4.1, 6.4, (.24, .29, .32)); [k.box(j - .04, j + .04, 4.1, 6.4, wh, .05) for j in (.1, 1.5, 3.0, 4.4)]
            f.rect(m_ - 2.0, m_ + 2.0, 4.6, 5.9, rd, o + .05); f.label(m_, 5.25, 3.5, .95, o + .08, 'MENY', '#ffffff')
        if i in (3, 4): f = c.face(b, a); f.rect(3.5, 6.5, 1.3, 2.3, (.55, .56, .57), .04)
    f = c.face(E0, W0); x = .14 * f.L
    f.rect(x - .5, x + .5, .1, 2.2, wh, .04); f.rect(.2 * f.L - .5, .2 * f.L + .5, .1, 2.2, wh, .04); add(c, ('Meny Havnen Slagter', 'mad', 'madvarer', (-140, -14)))
    return H

def villa(name, a, b, D, F_=None, L_=None, R_=None, B_=None, e=5.2, r=5, mz=0, m0=1, wall=WHITE, roof=TILE, axis='s', hip=(1, 1), ov=.3):
    """detached house: front a -> b (left to right from outside), D metres deep. axis 's': ridge along the street, 't': into the plot. hip per ridge end: 1 hipped, .5 gable wall with a hipped top, 0 gable. mz = height of a steep lower roof slope"""
    h = Hus(name); f = h.face(a, b); L = f.L; q = lambda s, t, z: f.p(s, z, -t); c, d = q(L, D, 0)[:2], q(0, D, 0)[:2]; FS = [f, h.face(b, c), h.face(c, d), h.face(d, a)]; h.foot = Polygon([a, b, c, d]); h.parts = [h.foot]; h.clear = h.foot
    U, V = (L, D) if axis == 's' else (D, L); g = (lambda u, v, z: q(u, v, z)) if axis == 's' else (lambda u, v, z: q(v, u, z)); m = m0 if mz else 0; k = (r - mz) / (V / 2 - m)
    for w in FS: w.rect(0, w.L, 0, e, wall)
    i0, i1 = (m if hip[0] == 1 else 0), (m if hip[1] == 1 else 0); o0, o1 = (ov if x < 1 or not mz else .12 for x in hip)
    if mz:
        for v0, v1 in ((-.12, m), (V + .12, V - m)): h.slope([g(-o0, v0, e), g(U + o1, v0, e), g(U + o1 if hip[1] < 1 else U - m, v1, e + mz), g(-o0 if hip[0] < 1 else m, v1, e + mz)], roof)
        for x, u0, u1 in ((hip[0], -.12, m), (hip[1], U + .12, U - m)):
            if x == 1: h.slope([g(u0, -.12, e), g(u0, V + .12, e), g(u1, V - m, e + mz), g(u1, m, e + mz)], roof)
    z0 = e + mz - (0 if mz else k * ov); y0, y1 = (m, V - m) if mz else (-ov, V + ov); u0, u1 = (i0 if mz and hip[0] == 1 else -o0), (U - i1 if mz and hip[1] == 1 else U + o1); hw = V / 2 - m + (0 if mz else ov); r0, r1 = u0 + (hw if hip[0] else 0), u1 - (hw if hip[1] else 0)
    if r0 > r1: r0 = r1 = (u0 + u1) / 2
    top = e + r
    for v in (y0, y1): h.slope([g(u0, v, z0), g(u1, v, z0), g(r1, V / 2, top), g(r0, V / 2, top)], roof)
    for x, u, rr in ((hip[0], u0, r0), (hip[1], u1, r1)):
        if x: h.slope([g(u, y0, z0), g(u, y1, z0), g(rr, V / 2, top), g(rr, V / 2, top)], roof)
    for x, w in ((hip[0], FS[3] if axis == 's' else FS[0]), (hip[1], FS[1] if axis == 's' else FS[2])):                      # gable walls
        if x == 1: continue
        if mz: w.poly([(0, e), (V, e), (V - m, e + mz), (m, e + mz)], wall)
        if x == 0: w.poly([(m, e + mz), (V - m, e + mz), (V / 2, e + r)], wall)
    def zr(t): return e + mz * t / m if t < m else e + mz + k * (t - m)
    def inv(z): return max(0, (z - e) / mz * m if z < e + mz else m + (z - e - mz) / k)
    h.F, h.zr, h.inv, h.e, h.r, h.roofc, h.wallc = FS, zr, inv, e, r, roof, wall
    for w, sp in zip(FS, (F_, R_, B_, L_)):
        if sp: dress(h, w, sp, e, r, zr, inv, wall, roof, 'mansard' if mz else 'saddle')
    return h
def ris(h, f, x0, x1, d, z, seg, wall=None, lid=None):
    """part of the front that stands d metres out from the wall"""
    wall = wall or h.wallc; P0, P1 = f.p(x0, 0, 0)[:2], f.p(x1, 0, 0)[:2]; g = h.face(f.p(x0, 0, d)[:2], f.p(x1, 0, d)[:2]); l, r = h.face(P0, g.p(0, 0)[:2]), h.face(g.p(g.L, 0)[:2], P1)
    for w in (l, g, r):
        w.rect(0, w.L, 0, z, wall)
        if seg.get('base'): w.rect(0, w.L, 0, seg['base'][0], seg['base'][1], .035)
    if lid: h.lid([P0, g.p(0, 0)[:2], g.p(g.L, 0)[:2], P1], z, lid, True)
    dress(h, g, seg, z, 3, lambda t: z, lambda y: d + h.inv(y), wall, h.roofc, 'flat'); h.parts = h.parts + [Polygon([P0, g.p(0, 0)[:2], g.p(g.L, 0)[:2], P1]).buffer(.01)]; return g
def spids(h, g, x0, x1, z, rise, back, wall, roof, trim=None, ov=.25):
    """pointed gable over a stretch of wall, with its own roof running back into the house"""
    m = (x0 + x1) / 2; k = rise / ((x1 - x0) / 2); g.poly([(x0, z), (x1, z), (m, z + rise)], wall)
    for s_, e_ in ((-1, x0), (1, x1)):
        u = e_ + s_ * ov; h.slope([g.p(u, z - k * ov, ov), g.p(m, z + rise, ov), g.p(m, z + rise, -back), g.p(u, z - k * ov, -back)], roof); b = h.face(g.p(e_, 0, 0)[:2], g.p(e_, 0, -back)[:2]) if s_ > 0 else h.face(g.p(e_, 0, -back)[:2], g.p(e_, 0, 0)[:2])
        if z > h.e: b.rect(0, b.L, h.e, z, wall)
        if trim: g.poly([(u, z - k * ov - .22), (m, z + rise - .22), (m, z + rise + .06), (u, z - k * ov + .06)] if s_ < 0 else [(m, z + rise - .22), (u, z - k * ov - .22), (u, z - k * ov + .06), (m, z + rise + .06)], trim, ov + .02)
def baluster(h, g, x0, x1, z, hh=.75, c=WHITE, o=.12, n=None, th=.22):
    n = n or max(3, int((x1 - x0) / .26)); w = (x1 - x0) / n; g.box(x0, x1, z, z + .1, c, o, o - th); g.box(x0, x1, z + hh - .12, z + hh, c, o, o - th)
    for i in range(n + 1): x = x0 + i * w; k = .09 if i in (0, n) else .05; g.box(max(x0, x - k), min(x1, x + k), z + .1, z + hh - .12, c, o - .03, o - th + .03)
def railing(h, a, b, z0, z1, c=(.03, .03, .032), step=.16):
    for p, q in ((a, b), (b, a)):
        f = h.face(p, q)
        for z in (z0 + .08, z1 - .1): f.rect(0, f.L, z, z + .035, c, .015)
        for i in range(int(f.L / step) + 1): f.rect(i * step, i * step + .022, z0, z1, c, .012)
def bar(h, a, b, w, z, c, top=None, solid=True):       # wall between two points
    f = h.face(a, b); q = [f.p(0, 0, w / 2)[:2], f.p(f.L, 0, w / 2)[:2], f.p(f.L, 0, -w / 2)[:2], f.p(0, 0, -w / 2)[:2]]; h.block(q, 0, z, c, top)
    if solid: h.parts = h.parts + [Polygon(q).buffer(.01)]
    return f
def haek(h, a, b, w=.9, z=1.4, seed=1, c=(.045, .085, .025), taet=16):
    """hedge: a green body with loose leaf patches all over it"""
    import random; R_ = random.Random(seed); f = bar(h, a, b, w, z, c); g = h.face(b, a); e = (h.face(f.p(0, 0, -w / 2)[:2], f.p(0, 0, w / 2)[:2]), h.face(f.p(f.L, 0, w / 2)[:2], f.p(f.L, 0, -w / 2)[:2])); T = [.6, .8, 1, 1.25, 1.55]
    for _ in range(int((f.L * (w + 2 * z) + 2 * w * z) * taet)):                                    # pointed leaves, on the top, the two sides and the ends
        k = R_.random() * (f.L * (w + 2 * z) + 2 * w * z); v, t = R_.uniform(.05, .10), R_.uniform(0, 3.1); m = R_.choice(T); col = tuple(round(q * m, 4) for q in c); D = [(v * r_ * math.cos(t + i * math.pi / 2), v * r_ * math.sin(t + i * math.pi / 2)) for i, r_ in enumerate((1.25, .6, 1.25, .6))]; u = [R_.uniform(0, .05) for _ in D]
        if k < f.L * w: s, o = R_.random() * f.L, R_.uniform(-w / 2, w / 2); h.quad([f.p(s + x, z + .015 + q, o - y) for (x, y), q in zip(D, u)], col)
        else: w_ = (f if k < f.L * (w + z) else g) if k < f.L * (w + 2 * z) else e[R_.random() < .5]; s, y0 = R_.random() * w_.L, R_.uniform(.06, z); d = (w / 2 if w_ in (f, g) else 0) + .015; h.quad([w_.p(s + x, y0 + y, d + q) for (x, y), q in zip(D, u)], col)
def trappe(h, g, x, w, z, n, c=(.40, .39, .37), d=.3, side=None):  # steps straight out from the wall
    for i in range(n):
        z1 = z * (n - i) / n; o0, o1 = i * d, (i + 1) * d; g.box(x - w / 2, x + w / 2, 0, z1, c, o1 + .02, o0)
    if side:
        for s_ in (x - w / 2 - .22, x + w / 2): g.box(s_, s_ + .22, 0, z * .55, side, n * d, 0); g.box(s_, s_ + .22, z * .55, z + .35, side, n * d * .45, 0)
def runding(h, f, x, w, d, z, c, win=None, base=None, lid=None, frame=WHITE, n=8):
    """rounded bay window from the ground up"""
    R = [(x - w / 2 * math.cos(math.pi * i / n), d * math.sin(math.pi * i / n)) for i in range(n + 1)]; Q = [f.p(s, 0, o)[:2] for s, o in R]
    for i in range(n):
        g = h.face(Q[i], Q[i + 1]); g.rect(0, g.L, 0, z, c); g.box(0, g.L, z - .3, z, c, .12)
        if base: g.rect(0, g.L, 0, *base, .03)
        if win and 0 < i < n - 1: g.window(g.L / 2, win[0], win[1], g.L - .14, 2 if g.L > .9 else 1, 3, frame, .06)
    h.lid(Q, z, lid or (.42, .42, .40), True); h.parts = h.parts + [Polygon(Q).buffer(.01)]; return Q
def _ring(f, x, z, r, c, o=.07): f.poly([(x + r * math.cos(a), z + r * math.sin(a)) for a in [math.pi * i / 8 for i in range(16)]], c, o); f.poly([(x + r * .68 * math.cos(a), z + r * .68 * math.sin(a)) for a in [math.pi * i / 8 for i in range(16)]], GLASS, o + .015); f.rect(x - r * .66, x + r * .66, z - .025, z + .025, c, o + .02); f.rect(x - .025, x + .025, z - r * .66, z + r * .66, c, o + .02)

KG = LineString([(34.1, 32.9), (79.8, 46.0), (153.6, 67.2), (186.0, 76.5), (187.5, 78.5), (208.2, 108.0), (247.9, 165.8), (268.1, 195.8), (288.2, 226.8), (290.7, 232.5)])
def kongensgade():
    """Kongensgade from Torvet to Noerre Boulevard. Street View October 2025 (all houses); only the west end by Torvet is from September 2019, checked against the October 2025 pictures taken further along.
    Guessed: the backs, the sides that cannot be seen from the street, and the middle of 31-33, which was behind scaffolding."""
    H = []; add = lambda h, *p: (h.pois.extend(p), H.append(h), h)[2]; W = (.70, .70, .68); BT = (.055, .06, .068); OT = (.46, .125, .055)
    n5 = lambda s, o=0: (85.9 + .963 * s - .27 * o, 52.6 + .27 * s + .963 * o)
    # ---- Vestensborg Alle 2 / Kongensgade 2: long whitewashed brick building with an arcade at the corner of Torvet
    PV, FR = B(.50, .48, .44), (.12, .135, .16); a, b, c = (41.5, 39.4), (70.8, 47.5), (38.8, 48.8); up = P(f=FR, fw=.1); x = lambda *s: [v / 30.4 for v in s]
    h = house('Provi', [a, b], [P(port=[(.03, .105, 2.45)], portc=PV, portarch=True, base=(.35, (.05, .05, .052)), win=[(x(4.5, 5.8, 7.1), .72, 4.2, 5.75, 1, 2, up), (x(10.9, 12.2, 13.5), .72, 3.55, 5.75, 1, 3, up), (x(17.1, 18.4, 19.6, 20.9), .72, 4.2, 5.75, 1, 2, up), (x(24.2, 25.4, 26.6), .72, 4.2, 5.75, 1, 2, up)], band=[(5.95, .14, PV, .12), (6.2, .16, PV, .2)])], D=9.8, e=6.4, r=3.7, wall=PV, roof=(.10, .10, .105), ends=(0, 1)); f = h.face(a, b)
    for s in (6.8, 9.2, 16.8, 19.2, 21.6, 25.9, 28.4):
        f.poly([(s - .95, 1.05), (s + .95, 1.05), (s + .95, 2.2), (s + .6, 2.55), (s, 2.7), (s - .6, 2.55), (s - .95, 2.2)], (.33, .31, .28), .02); f.box(s - 1.05, s + 1.05, .88, 1.05, (.28, .22, .20), .1); f.poly([(s - .82, 1.08), (s + .82, 1.08), (s + .82, 2.15), (s + .5, 2.44), (s, 2.56), (s - .5, 2.44), (s - .82, 2.15)], GLASS, .04); f.rect(s - .82, s + .82, 1.78, 1.86, (.45, .46, .47), .06)
        f.window(s, 1.08, 1.78, 1.0, 1, 1, FR, .16, .05); f.label(s, 2.14, .75, .26, .07, 'provi', '#ffffff')
    for s in (9.95, 22.8): f.box(s - .05, s + .05, .1, 6.2, (.26, .29, .32), .14)
    g = h.face(c, a); ops = [(1.7, 3.3), (3.95, 5.75), (6.45, 8.3)]; q = 0
    for s0, s1 in ops:
        g.rect(q, s0, 0, 2.5, PV); q = s1; m, R = (s0 + s1) / 2, (s1 - s0) / 2; A = [math.pi * i / 8 for i in range(9)]; Z = lambda t: 1.95 + .5 * math.sin(t); T = [(m + R * math.cos(t), Z(t)) for t in A]
        for (x1, z1), (x0, z0) in zip(T, T[1:]): g.poly([(x0, z0), (x1, z1), (x1, 2.5), (x0, 2.5)], PV); h.quad([g.p(x1, z1), g.p(x0, z0), g.p(x0, z0, -.5), g.p(x1, z1, -.5)], (.34, .33, .30))
        h.quad([g.p(s0, 0, 0), g.p(s0, 0, -.5), g.p(s0, 1.95, -.5), g.p(s0, 1.95, 0)], PV); h.quad([g.p(s1, 0, -.5), g.p(s1, 0, 0), g.p(s1, 1.95, 0), g.p(s1, 1.95, -.5)], PV)
    g.rect(q, g.L, 0, 2.5, PV); g.rect(0, g.L, 2.5, 6.4, PV); g.poly([(0, 6.4), (g.L, 6.4), (g.L / 2, 10.1)], PV)
    for s in (1.1, 2.4, 5.2, 6.6, 7.9): g.window(s, 4.15, 5.7, .78, 1, 2, FR, .1); g.box(s - .45, s + .45, 4.03, 4.13, STONE, .08)
    w = h.face(g.p(0, 0, -3.15)[:2], g.p(g.L, 0, -3.15)[:2])                                                        # shop front inside the arcade
    for s0, s1 in ((1.2, 3.4), (4.1, 5.9), (6.6, 8.7)): shop(h, w, s0, s1, 'neutral', None, FR, .5, 2.3, .5 if s0 < 2 else None)
    w.label(2.3, 2.38, .9, .22, .1, 'provi', '#ffffff', '#1f2329'); h.parts += [Polygon([g.p(s0, 0, 0)[:2], g.p(s1, 0, 0)[:2], g.p(s1, 0, -.6)[:2], g.p(s0, 0, -.6)[:2]]).buffer(.01) for s0, s1 in ((0, 1.7), (3.3, 3.95), (5.75, 6.45), (8.3, g.L))]
    add(h, ('Provi Aps', 'neutral', 'generic', (40.9, 47.4)))
    gw = P(f=FR, fw=.1); add(house('Vestensborg Alle 2', [(37.5, 65.5), c], [P(base=(.35, (.05, .05, .052)), win=[([.09, .17, .37, .45, .65, .73, .91], .78, 4.15, 5.7, 1, 2, gw), ([.13, .41, .69, .91], 1.6, 1.05, 2.3, 2, 2, P(s='seg', f=FR, c=(.33, .31, .28)))], band=[(5.95, .14, PV, .12), (6.2, .16, PV, .2)])], D=8.4, e=6.4, r=3.2, wall=PV, roof=(.10, .10, .105), ends=(1, 1)))
    # ---- the paved car park between Provi and no. 5, behind a low wall
    h = Hus('P-plads Kongensgade'); GW = (.47, .46, .43); h.parts = []; h.foot = Polygon([(72, 58.3), (83, 61.4), (82.9, 61.9), (71.9, 58.8)])
    for p, q in (((71.0, 47.55), (77.2, 49.35)), ((82.0, 50.75), (85.7, 51.85))): bar(h, p, q, .3, 1.5, GW, (.30, .31, .32)); bar(h, p, q, .4, .25, (.05, .05, .052), None, False)
    f = bar(h, (71.9, 58.5), (83.0, 61.6), .3, 2.2, GW, TILEB); f.rect(.2, 4.2, 0, 2.05, (.045, .05, .06), .17); f.label(3.4, 1.6, .5, .5, .19, 'P', '#ffffff', '#15181c'); w = h.face((82.0, 50.75), (85.7, 51.85)); w.label(1.1, .95, .6, .6, .17, 'P', '#ffffff', '#15181c'); add(h)
    # ---- no. 5: blue plaster, tall stepped gable over the bay
    BLU, LT = (.155, .235, .315), (.52, .49, .48); w3 = P(s='sur', c=LT); h = house('Kongensgade 5', [n5(0), n5(11.9)], [P(gf=(1.8, LT), win=[([.755], 2.3, 2.6, 4.9, 3, 2, w3), ([.65, .88], 1.35, .15, 1.45, 4, 3, P(c=LT))], area=[(.62, .89, 1.95, 2.45, LT)], band=[(1.8, .12, LT, .1), (5.65, .35, LT, .22), (5.05, .16, LT, .24)], door=[(.07, .5, 1.05, 3.3, (.03, .035, .035))], pil=[([.018, .122], .22, .3, 4.5, LT)], dorm=[([.74], 1.7, 2.1, 'tri', (.62, .62, .60), P(rc=(.05, .055, .06), t=.7))])], D=10.2, e=6, r=3.7, wall=BLU, roof=(.09, .10, .11)); f = h.face(n5(0), n5(11.9)); h.e, h.r, h.inv, h.roofc, h.wallc = 6, 3.7, (lambda z: (z - 6) / (3.7 / 5.1)), (.09, .10, .11), BLU
    g = ris(h, f, 1.75, 5.35, .55, 9.0, P(base=(1.8, LT), win=[([.5], 2.1, 2.6, 4.9, 3, 2, w3), ([.5], 1.9, 7.4, 9.1, 3, 2, w3)], area=[(.16, .84, 1.95, 2.45, LT)], band=[(1.8, .12, LT, .1), (5.05, .16, LT, .16), (6.95, .14, LT, .12)], gable=[(.5, 3.6, 3.7, 'step', BLU, P(ring=.36, rz=1.15, rc=LT, trim=LT))])); g.poly([(1.8 + 1.15 * math.cos(t), 5.25 + 1.05 * math.sin(t)) for t in [math.pi * i / 10 for i in range(11)]], LT, .08)
    for s_ in (0, 3.6):
        w = h.face(g.p(s_, 0, 0)[:2], g.p(s_, 0, -5)[:2]) if s_ else h.face(g.p(s_, 0, -5)[:2], g.p(s_, 0, 0)[:2]); w.rect(0, w.L, 6, 9.0, BLU)
    for i in range(6): [g.rect(p, q, 6.2 + i * .5, 6.36 + i * .5, LT, .05) for p, q in ((0, .3), (3.3, 3.6))]
    w = h.face(f.p(5.35, 0, .55)[:2], f.p(6.1, 0, 0)[:2]); w.rect(0, w.L, 0, 5.6, BLU); w.rect(0, w.L, 0, 1.8, LT, .02); w.window(w.L / 2, 2.6, 4.9, .7, 1, 2, WHITE); h.lid([f.p(5.35, 0, 0)[:2], f.p(5.35, 0, .55)[:2], f.p(6.1, 0, 0)[:2]], 5.6, BLU, True)
    trappe(h, f, .85, 1.5, .5, 3); railing(h, f.p(5.6, 0, 1.1)[:2], f.p(11.8, 0, 1.1)[:2], 0, .95, (.16, .06, .04), 1.9); add(h)
    # ---- nos. 7 and 9: red brick with two oriels
    OB, CR = B(.42, .165, .09), (.60, .54, .44); sw = P(s='sur', c=CR); mid = [.385, .447, .509, .571, .633]; h = house('Kongensgade 7-9', [n5(11.9), n5(34.8)], [P(base=(1.2, CR), door=[(.068, .3, 1.25, 3.6, (.56, .56, .54)), (.932, .3, 1.25, 3.6, (.56, .56, .54))], win=[(mid + [.285, .715], .95, 1.95, 3.95, 2, 2, sw), ([.285, .715], 1.5, 1.95, 3.95, 3, 2, sw), (mid + [.068, .932], .95, 5.5, 7.3, 2, 2, sw), (mid + [.285, .715], .9, .35, .85, 1, 1, P(c=CR, f=BLACK))], band=[(4.55, .22, CR, .12), (5.15, .14, CR, .1), (7.8, .35, CR, .25)], area=[(v - .021, v + .021, 4.8, 5.15, CR) for v in mid + [.068, .932]], dorm=[([.41, .509, .61, .14, .86], 1.0, 1.15, 'tri', (.42, .42, .40), P(rc=(.08, .085, .09), t=1.0))])], D=9.6, e=8.15, r=3, wall=OB, roof=(.085, .09, .095)); f = h.face(n5(11.9), n5(34.8)); h.e, h.inv, h.roofc, h.wallc = 8.15, (lambda z: (z - 8.15) / .62), (.085, .09, .095), OB
    for s in (.285 * f.L, .715 * f.L):
        PP = [f.p(s - 1.45, 0, 0)[:2], f.p(s - 1.45, 0, .75)[:2], f.p(s + 1.45, 0, .75)[:2], f.p(s + 1.45, 0, 0)[:2]]
        for p, q in zip(PP, PP[1:]): w = h.face(p, q); w.rect(0, w.L, 4.55, 8.15, OB); w.box(0, w.L, 4.5, 4.8, CR, .08); w.rect(0, w.L, 5.1, 5.24, CR, .04); w.box(0, w.L, 7.8, 8.15, CR, .12); w.window(w.L / 2, 5.45, 7.35, 1.6 if w.L > 1 else .45, 3 if w.L > 1 else 1, 2, WHITE)
        h.quad([(*p, 4.5) for p in PP[::-1]], CR); g = h.face(PP[1], PP[2]); spids(h, g, -.1, 3.0, 8.15, .95, 3, CR, (.085, .09, .095), CR, .12)
        for u in (s - 1.2, s + 1.0): f.poly([(u, 3.6), (u + .2, 3.6), (u + .2, 4.5), (u, 4.5)], CR, .5); f.box(u, u + .2, 3.7, 4.5, CR, .5)
    [f.rect(s * f.L + u, s * f.L + u + w_, z, z + t, GLASS, .085) for s in (.068, .932) for u, w_ in ((-.5, .26), (-.2, .4), (.24, .26)) for z, t in ((1.75, .4), (2.2, .4), (2.72, .32), (3.1, .32))]; trappe(h, f, .932 * f.L, 1.7, .3, 2); f.box(2.6, 4.0, 1.4, 1.85, BLACK, .2)
    for s in (4.35, 8.7, 14.2, 18.6): f.box(s - .05, s + .05, .1, 4.5 if s in (8.7, 14.2) else 8, (.13, .16, .18), .14)
    add(h)
    # ---- no. 11: white, covered steps, a two-storey front and a lower part with a round dormer
    SB = (.27, .31, .37); d11 = P(f=(.24, .27, .32), fw=.07); a, b, c = n5(36.3), n5(42.0), n5(46.3)
    h = Hus('Kongensgade 11 trappe'); f = h.face(n5(34.8), a); h.foot = Polygon([n5(34.8), a, n5(36.3, 6), n5(34.8, 6)]); h.parts = [h.foot]; TR = B(.33, .11, .06)
    for i in range(7): f.box(0, f.L, 0, .2 * (i + 1), TR, -.35 * i, -.35 * (i + 1))
    f.rect(0, f.L, 1.4, 3.4, W, -5); w = h.face(n5(34.82, 5), n5(34.82, 0)); w = h.face(n5(34.82), n5(34.82, 5)); w.rect(0, 5, 0, 4.3, W); f.rect(0, f.L, 3.35, 4.3, W); h.quad([(*n5(34.8, 5), 3.35), (*n5(36.3, 5), 3.35), (*a, 3.35), (*n5(34.8), 3.35)][::-1], (.35, .35, .34)); h.lid([n5(34.8), a, n5(36.3, 6), n5(34.8, 6)], 4.3, (.3, .3, .3), True); f.label(.75, 3.85, .4, .34, .03, '11', '#2b3038'); f.rect(.45, 1.15, 1.4, 3.2, (.09, .10, .12), -4.95); railing(h, n5(34.85, .05), n5(36.25, .05), 4.3, 5.3); railing(h, n5(34.95, .1), n5(34.95, 2.1), .9, 1.9, step=.5); add(h)
    ks = P(f=(.24, .27, .32), fw=.12); h = villa('Kongensgade 11', a, b, 11.5, P(base=(1.35, SB), win=[([.47], 2.9, 2.35, 4.6, 3, 4, d11), ([.30, .68], 1.35, 5.95, 7.4, 4, 4, d11), ([.25, .75], 1.3, .35, 1.0, 1, 1, ks)], area=[(.22, .76, 5.05, 5.45, SB)], band=[(7.65, .35, (.16, .19, .23), .3)]), e=7.95, r=2.6, wall=W, roof=BT); add(h)
    h = villa('Kongensgade 11 lav', b, c, 11.0, P(base=(1.35, SB), win=[([.45], 2.7, 2.35, 4.6, 3, 4, d11), ([.36, .78], 1.0, .35, 1.0, 1, 1, ks)], band=[(4.85, .35, SB, .25)], dorm=[([.42], 1.7, 1.7, 'seg', (.24, .28, .33), P(nx=3, rc=SB, cheek=SB, t=.5))]), e=5.2, r=4.4, wall=W, roof=BT, hip=(0, 0)); add(h)
    h = villa('Garage Kongensgade 11', (130.2, 71.35), (133.9, 72.4), 9.5, P(area=[(.12, .88, .1, 2.15, (.60, .60, .585))], band=[(2.35, .35, (.38, .41, .44), .08)]), e=2.7, r=.15, wall=(.40, .43, .46), roof=(.2, .21, .22)); railing(h, (130.9, 65.6), (134.6, 66.6), 0, 1.15); h.parts = h.parts + [LineString([(130.9, 65.6), (134.6, 66.6)]).buffer(.1)]; add(h)
    # ---- no. 15: brick villa with a cut-off gable and a copper-roofed bay
    DB = B(.32, .15, .09); BD = (.33, .14, .10); wh = P(c=BD); h = villa('Kongensgade 15', (138.0, 68.9), (148.7, 71.9), 12.7, P(win=[([.32], 2.45, 2.55, 4.45, 4, 3, wh), ([.355, .67], 1.6, 6.35, 7.75, 4, 3, wh), ([.32], 2.2, .4, 1.25, 4, 1, wh)], band=[(1.7, .12, DB, .07)]), R_=P(win=[([.35, .7], 1.1, 2.6, 3.6, 3, 2, wh)]), L_=P(win=[([.3, .7], 1.3, 2.6, 4.1, 3, 3, wh)]), e=5.7, r=5.1, mz=3.15, m0=2.5, wall=DB, roof=BT, axis='t', hip=(.5, .5)); f = h.F[0]
    runding(h, f, 8.0, 3.9, 1.15, 5.0, DB, (2.35, 4.4), None, COPPER); Q = [f.p(8 - 1.95 * math.cos(math.pi * i / 8), 5.0, 1.15 * math.sin(math.pi * i / 8)) for i in range(9)]; t = f.p(8, 5.9, 0); [h.slope([p, q, t, t], (.17, .36, .29)) for p, q in zip(Q, Q[1:])]
    for s0, s1 in ((0, 1.3), (9.8, f.L)): f.box(s0 - .1, s1 + .1, 5.35, 5.7, (.40, .36, .31), .22)
    pts = [n5(0)] and [(134.9, 66.7), (137.6, 67.5), (140.4, 68.25), (143.2, 69.05), (146.0, 69.85), (148.8, 70.6)]; o = lambda p: (p[0] + .30, p[1] - 1.05)
    for p in pts: p = o(p); w = h.face((p[0] - .24, p[1] - .07), (p[0] + .24, p[1] + .07)); q = [w.p(0, 0, .25)[:2], w.p(.5, 0, .25)[:2], w.p(.5, 0, -.25)[:2], w.p(0, 0, -.25)[:2]]; h.block(q, 0, 1.35, B(.44, .17, .09), (.10, .07, .07)); h.block([w.p(-.06, 0, .31)[:2], w.p(.56, 0, .31)[:2], w.p(.56, 0, -.31)[:2], w.p(-.06, 0, -.31)[:2]], 1.35, 1.45, (.10, .07, .07)); h.parts += [Polygon(q)]
    for p, q in zip(pts, pts[1:]): railing(h, o(p), o(q), .12, 1.2); h.parts += [LineString([o(p), o(q)]).buffer(.08)]
    haek(h, (138.6, 68.1), (140.2, 68.55), .7, 1.3, 3, (.06, .10, .03)); haek(h, (147.6, 70.6), (148.8, 70.95), .7, 1.6, 4, (.06, .10, .03)); add(h)
    # ---- no. 17: white villa with a balustraded bay
    PL = (.40, .375, .365); BF = P(f=(.55, .56, .57), s='sur', c=W); h = villa('Kongensgade 17', (156.1, 74.2), (168.0, 76.8), 14.5, P(base=(1.35, PL), win=[([.34], 1.9, 2.3, 4.3, 3, 2, BF)], band=[(1.35, .1, W, .08), (5.05, .25, W, .2)] + [(z, .035, (.50, .50, .48), .012) for z in (2.0, 2.7, 3.4, 4.1, 4.7)], dorm=[([.36], 1.5, 1.8, 'flat', (.62, .62, .60), P(nx=4, t=.25))]), R_=P(base=(1.35, PL), win=[([.3, .7], 1.1, 2.5, 3.8, 3, 3), ([.7], 1.0, 6.0, 7.2, 3, 2)]), L_=P(base=(1.35, PL), win=[([.25, .6], 1.2, 2.4, 4.1, 2, 2)]), e=5.3, r=4.1, mz=2.5, m0=.95, wall=W, roof=BT)
    g = ris(h, h.F[0], 7.9, 12.0, .95, 5.45, P(base=(1.35, PL), win=[([.52], 2.1, 2.3, 4.6, 3, 2, BF)], band=[(1.35, .1, W, .08), (5.1, .35, W, .2)]), lid=(.4, .4, .39)); baluster(h, g, .1, 4.0, 5.45, .9, W, .05); k = ris(h, h.F[0], 8.3, 11.5, -.35, 7.7, P(win=[([.5], 1.7, 6.3, 7.1, 4, 2)], gable=[(.5, 3.2, 1.25, 'seg', W, P(trim=W))]), lid=BT)
    A = (.30, -1.1); railing(h, (151.4 + 3.2, 72.75), (163.3, 74.75), .1, 1.25); h.parts += [LineString([(154.6, 72.75), (163.3, 74.75)]).buffer(.08)]; haek(h, (168.6, 76.0), (173.3, 77.35), 2.0, 1.75, 5, (.075, .055, .022)); add(h)
    # ---- no. 19: white corner villa facing the bend, meander frieze, curved gable
    RD = (.24, .075, .025); a = (174.8, 79.8); b = (183.4, 86.25); h = villa('Kongensgade 19', a, b, 10.8, P(base=(1.1, W), band=[(4.4, .1, W, .1), (5.2, .3, (.10, .07, .06), .3)], door=[(.22, 1.2, 1.7, 2.6, RD)], win=[([.86], 1.5, 2.2, 4.1, 3, 2, P(c=W, s='sur'))], dorm=[([.22, .86], 1.6, 1.6, 'seg', W, P(nx=3, t=.2, rc=W))], gable=[(.54, 4.0, 3.9, 'shoulder', W, P(win=[(1.7, .3, 1.5, 4, 2)], ring=.5, rz=2.75, trim=W))]), R_=P(win=[([.82], 1.0, 2.6, 3.4, 3, 2)], dorm=[([.4], 1.5, 1.5, 'flat', W, P(nx=3, t=.2))]), L_=P(win=[([.3, .7], 1.2, 2.3, 4.1, 2, 2)]), e=5.5, r=4.3, mz=2.4, m0=1.0, wall=W, roof=BT); f = h.F[0]
    for ff in (f, h.F[1]):
        for i in range(int(ff.L / .62)): u = .15 + i * .62; [ff.rect(u + p, u + q, z, z + t, (.50, .50, .485), .03) for p, q, z, t in ((0, .5, 5.0, .05), (.45, .5, 4.66, .34), (.17, .5, 4.66, .05), (.17, .22, 4.66, .2), (0, .05, 4.66, .34))]
    g = ris(h, f, 4.2, 7.1, 1.0, 5.4, P(win=[([.5], 1.9, 2.2, 4.1, 3, 2, P(c=W, s='sur')), ([.5], 1.9, .5, 1.3, 4, 2)], band=[(4.4, .1, W, .1), (5.2, .25, (.10, .07, .06), .25)]), lid=(.10, .10, .10))
    for s0, s1 in ((3.4, 4.2), (7.9, 7.1)): p, q = f.p(s0, 0, 0)[:2], f.p(s1, 0, 1.0)[:2]; w = h.face(p, q) if s0 < s1 else h.face(q, p); w.rect(0, w.L, 0, 5.4, W); w.window(w.L / 2, 2.2, 4.1, .8, 1, 2, WHITE); h.lid([f.p(s0, 0, 0)[:2], f.p(s1, 0, 1.0)[:2], f.p(s1, 0, 0)[:2]], 5.4, (.10, .10, .10), True)
    trappe(h, f, .22 * f.L, 1.8, 1.2, 5, (.55, .55, .53), side=W); runding(h, h.F[1], 4.2, 4.6, 1.3, 4.7, W, (2.3, 4.1), None, (.09, .08, .08)); off = KG.offset_curve(6.0); sa, sb = off.project(Point(176.4, 81)), off.project(Point(188, 91)); cut_ = [(sa, sa + 7.3), (sa + 9.1, sb)]
    for i, (s0, s1) in enumerate(cut_): R = list(substring(off, s0, s1).coords); [haek(h, p, q, .8, 1.75, 10 + i * 5 + j, (.075, .055, .022)) for j, (p, q) in enumerate(zip(R, R[1:])) if math.dist(p, q) > .3]
    p, q = off.interpolate(sa + 7.35), off.interpolate(sa + 9.05); railing(h, (p.x, p.y), (q.x, q.y), .1, 1.4); add(h)
    # ---- no. 21: brick villa behind the old ginkgo
    BB = B(.36, .175, .105); GP = (.33, .32, .30); w2 = P(c=BD); f_ = P(base=(1.35, GP), win=[([.17, .85], 1.8, 2.3, 4.25, 3, 2, w2), ([.17], 1.8, .55, 1.05, 4, 1, w2)], band=[(5.05, .25, (.42, .40, .37), .25)], dorm=[([.15, .87], 1.6, 1.75, 'seg', (.5, .5, .48), P(nx=3, t=.25))]); h = villa('Kongensgade 21', (189.7, 96.1), (198.3, 108.8), 14.5, f_, R_=P(base=(1.35, GP), win=[([.2, .5, .8], 1.3, 2.3, 4.1, 2, 2, w2)]), L_=P(base=(1.35, GP), door=[(.8, 1.2, 1.2, 2.5, (.06, .05, .04))], win=[([.25, .5], 1.2, 2.3, 4.1, 2, 2, w2)]), e=5.3, r=4.6, mz=2.4, m0=1.1, wall=BB, roof=OT); f = h.F[0]
    g = ris(h, f, 5.2, 10.5, .35, 7.7, P(base=(1.35, GP), win=[([.5], 2.4, 2.3, 4.35, 4, 2, w2), ([.5], 1.8, 5.75, 7.15, 4, 2, w2), ([.5], 2.0, .55, 1.05, 4, 1, w2)]), BB); spids(h, g, 0, 5.3, 7.7, 2.75, 7, BB, OT, (.36, .34, .31), .3); g.poly([(2.65 + .5 * math.cos(t), 8.5 + .5 * math.sin(t)) for t in [math.pi * i / 8 for i in range(9)]], WHITE, .05); g.poly([(2.65 + .4 * math.cos(t), 8.54 + .4 * math.sin(t)) for t in [math.pi * i / 8 for i in range(9)]], GLASS, .07); w = h.F[3]; trappe(h, w, .8 * w.L, 1.8, 1.15, 5, side=B(.40, .15, .08)); o = lambda s, t: f.p(s, 0, t)[:2]; haek(h, o(13.4, 1.6), o(16.8, 1.8), 1.1, 1.4, 21); haek(h, o(10.2, 1.7), o(12.2, 1.8), 1.0, 1.0, 22, (.10, .13, .04)); add(h)
    # ---- no. 29: white corner house by Rosenvaenget
    h = villa('Kongensgade 29', (206.4, 118.2), (211.5, 126.1), 13, P(base=(1.35, W), band=[(1.35, .08, W, .06), (4.95, .25, W, .22)], win=[([.55], 1.1, 2.4, 3.2, 4, 2), ([.45], 1.9, .45, 1.15, 4, 2)]), L_=P(base=(1.35, W), band=[(1.35, .08, W, .06), (4.95, .25, W, .22)], win=[([.22], 1.3, 2.2, 4.0, 3, 2)], dorm=[([.22], 1.6, 1.6, 'flat', W, P(nx=3, t=.2))]), R_=P(base=(1.35, W), win=[([.3], .9, 2.4, 3.3, 2, 2)]), e=5.2, r=4.4, mz=2.7, m0=1.0, wall=W, roof=(.075, .08, .09)); f, w = h.F[0], h.F[3]
    f.box(3.6, 6.4, 4.6, 6.6, W, .1, -1.2); f.poly([(3.6, 6.6), (6.4, 6.6), (5.7, 7.1), (5.0, 7.45), (4.3, 7.1)], W, .1); h.slope([f.p(3.4, 6.55, .15), f.p(5.0, 7.5, .15), f.p(5.0, 7.5, -1.8), f.p(3.4, 6.55, -1.5)], (.075, .08, .09)); h.slope([f.p(6.6, 6.55, .15), f.p(5.0, 7.5, .15), f.p(5.0, 7.5, -1.8), f.p(6.6, 6.55, -1.5)], (.075, .08, .09)); archwin(f, 5.0, 4.0, 5.9, 1.05, (.36, .37, .38), .07, .13, 1)
    g = ris(h, w, 7.4, 12.0, 1.0, 5.1, P(base=(1.35, W), win=[([.5], 2.3, 2.2, 4.2, 3, 2), ([.5], 1.8, .45, 1.2, 3, 2)], band=[(1.35, .08, W, .06), (4.85, .25, W, .2)]), lid=(.4, .4, .39)); [railing(h, p, q, 5.1, 6.0) for p, q in ((g.p(0, 0, 0)[:2], g.p(g.L, 0, 0)[:2]), (g.p(0, 0, -1)[:2], g.p(0, 0, 0)[:2]), (g.p(g.L, 0, 0)[:2], g.p(g.L, 0, -1)[:2]))]; ris(h, w, 7.8, 11.6, .05, 7.6, P(win=[([.5], 2.0, 5.3, 7.3, 4, 3)], gable=[(.5, 3.8, 2.0, 'shoulder', W, P(ring=.35, rz=.9, trim=W))]))
    o = lambda s, t: f.p(s, 0, t)[:2]; haek(h, o(.3, 1.3), o(7.2, 1.3), 1.0, 1.3, 31, (.05, .085, .03)); add(h)
    # ---- nos. 31-33: three white houses in one row
    BF = (.035, .055, .115); a, b = (212.8, 127.9), (224.8, 145.6); f0 = (P(f=BF, c=W)); t33 = lambda f, x, c: (f.box(x - .85, x + .85, 3.95, 4.05, c, .3), f.poly([(x - .9, 4.05), (x + .9, 4.05), (x, 4.55)], c, .3), h.slope([f.p(x - .95, 4.03, .33), f.p(x, 4.58, .33), f.p(x, 4.58, 0), f.p(x - .95, 4.03, 0)], c), h.slope([f.p(x + .95, 4.03, .33), f.p(x, 4.58, .33), f.p(x, 4.58, 0), f.p(x + .95, 4.03, 0)], c))
    h = house('Kongensgade 31-33', [a, b], [P(base=(1.35, (.40, .41, .43)), win=[([.24, .41], 2.2, 2.1, 4.0, 3, 3, f0), ([.24], 1.9, 5.5, 7.2, 3, 3, f0), ([.075], 1.2, 5.5, 7.2, 2, 3, f0), ([.41], 2.3, 5.5, 7.2, 4, 3, f0), ([.51], 1.1, 2.1, 4.0, 2, 3), ([.51], 1.1, 5.5, 7.2, 2, 3), ([.60], 1.9, 2.1, 4.0, 3, 3), ([.60], 1.9, 5.5, 7.2, 3, 3), ([.79], 2.0, 2.1, 4.0, 3, 2), ([.79], 1.9, 5.5, 7.2, 3, 2), ([.935], 1.2, 5.5, 7.2, 2, 2), ([.24, .41, .60], 1.6, .45, 1.05, 4, 2, f0)], door=[(.075, .25, 1.05, 3.1, (.05, .10, .17)), (.935, .5, 1.0, 2.9, (.60, .60, .58))], band=[(7.85, .3, W, .3), (7.55, .1, W, .1)], dorm=[([.18, .41, .62, .82], 1.4, 1.75, 'tri', (.33, .32, .30), P(nx=4, t=.7, rc=(.07, .075, .08)))])], D=11.8, e=8.1, r=3.2, wall=W, roof=(.08, .085, .09)); f = h.face(a, b)
    for s in (.41, .60):
        s *= f.L; f.box(s - 1.6, s + 1.6, 4.75, 5.0, W, .95); g = h.face(f.p(s - 1.55, 0, .9)[:2], f.p(s + 1.55, 0, .9)[:2]); baluster(h, g, 0, 3.1, 5.0, .85, W, .02)
        for u in (s - 1.35, s + 1.1): f.box(u, u + .25, 4.1, 4.75, W, .45)
        for u in (0, 1): w = h.face(f.p(s - 1.6 if not u else s + 1.6, 0, 0 if not u else .9)[:2], f.p(s - 1.6 if not u else s + 1.6, 0, .9 if not u else 0)[:2]); baluster(h, w, 0, .9, 5.0, .85, W, .02)
    [t33(f, x * f.L, W) for x in (.075, .935)]; trappe(h, f, .935 * f.L, 1.5, .5, 3)
    for s in (.325, .70): f.box(s * f.L - .05, s * f.L + .05, .1, 7.8, (.36, .38, .40), .14)
    o = lambda s, t: f.p(s, 0, t)[:2]; railing(h, o(3.3, 2.3), o(10.4, 2.3), .05, 1.1, step=.12); h.parts = h.parts + [LineString([o(3.3, 2.3), o(10.4, 2.3)]).buffer(.08)]; haek(h, o(10.7, 2.1), o(18.4, 2.1), 1.2, 1.5, 41); add(h)
    # ---- no. 35: yellow with white quoins and a curved gable
    YE, GB = (.66, .47, .185), (.30, .30, .315); aw = P(s='seg', c=W); h = villa('Kongensgade 35', (225.3, 147.5), (230.5, 155.0), 12.5, P(base=(1.35, GB), quoin=(1.4, 4.8, W), win=[([.27], 1.75, 2.2, 3.95, 3, 2, aw), ([.27], 1.6, .45, 1.1, 4, 2)], band=[(4.85, .3, W, .25)], dorm=[([.27], 1.35, 1.7, 'seg', W, P(nx=3, t=.25, rc=W))]), L_=P(base=(1.35, GB), quoin=(1.4, 4.8, W), win=[([.25, .7], 1.1, 2.2, 3.9, 2, 2)], band=[(4.85, .3, W, .25)]), R_=P(wall=GREY, area=[(0, 1, 0, 5.1, (.33, .33, .32))]), e=5.1, r=4.1, mz=2.2, m0=1.0, wall=YE, roof=OT)
    g = ris(h, h.F[0], 4.75, 8.95, .95, 5.1, P(base=(1.35, GB), quoin=(1.4, 4.8, W), win=[([.5], 2.0, 2.2, 4.1, 3, 2, aw), ([.5], 1.8, .45, 1.1, 4, 2)], band=[(4.85, .3, W, .25)], gable=[(.5, 4.2, 4.6, 'dutch', YE, P(win=[(1.15, .55, 2.2, 2, 2)], trim=W, ring=.3, rz=3.65, rc=W))])); add(h)
    # ---- nos. 37 and 39: mirrored brick houses with white pilasters
    a, b, m = (233.0, 157.2), (243.7, 173.0), (238.35, 165.1); RB = B(.31, .135, .085)
    for nm, p, q, fl, rf in (('Kongensgade 37', a, m, 0, (.13, .105, .09)), ('Kongensgade 39', m, b, 1, (.45, .13, .065))):
        X = lambda v: 1 - v if fl else v; h = house(nm, [p, q], [P(base=(.7, (.17, .16, .145)), win=[([X(.69), X(.87)], 1.0, 1.75, 3.6, 2, 2, P(s='sur', c=W))], area=[(X(v) - .062, X(v) + .062, .75, 1.65, W) for v in (.69, .87)], band=[(4.1, .35, W, .22)], dorm=[([X(.8)], 1.5, 1.6, 'tri', W, P(nx=3, t=.45, rc=W))])], D=11.5, e=4.45, r=4.3, wall=RB, roof=rf, ends=(1, 1) if not fl else (1, 1)); f = h.face(p, q); h.e, h.inv, h.roofc, h.wallc = 4.45, (lambda z: (z - 4.45) / .75), rf, RB; x0, x1 = (.45, 5.2) if not fl else (f.L - 5.2, f.L - .45)
        g = ris(h, f, x0, x1, .35, 7.3, P(base=(.7, (.17, .16, .145)), win=[([.5], 2.2, 1.75, 3.75, 3, 2, P(s='sur', c=W)), ([.5], 1.75, 5.35, 7.0, 3, 2, P(s='sur', c=W))], area=[(.23, .77, .75, 1.65, W), (.27, .73, 4.75, 5.25, W)], pil=[([.0, 1.0], .62, .7, 7.3, W)], band=[(4.1, .3, W, .16), (7.2, .2, W, .2)])); g.rect(.62, g.L - .62, 7.19, 7.42, RB, .21); spids(h, g, 0, g.L, 7.3, 2.75, 5.6, RB, rf, W, .3); _ring(g, g.L / 2, 8.3, .42, W)
        o = lambda s, t: f.p(s, 0, t)[:2]; s0, s1 = (-.6, f.L - .1) if not fl else (.1, f.L - 1.0); G_ = (.42, .44, .45); railing(h, o(s0, 2.4), o(s1, 2.4), .1, 1.0, G_, .14); h.parts = h.parts + [LineString([o(s0, 2.4), o(s1, 2.4)]).buffer(.08)]; add(h)
    # ---- no. 41: white with a black plinth
    BK = (.025, .025, .027); ar = P(s='sur', c=W); h = villa('Kongensgade 41', (246.3, 178.7), (252.4, 187.9), 12.8, P(base=(1.35, BK), win=[([.68], 2.0, 2.3, 4.2, 4, 2, ar)], band=[(5.0, .25, W, .25)], dorm=[([.66], 1.9, 1.5, 'flat', (.12, .125, .14), P(nx=5, t=.8, cap=(.10, .10, .11)))]), R_=P(base=(1.35, BK), win=[([.62], 1.2, 2.3, 4.0, 3, 2), ([.3, .7], 1.2, 6.2, 7.5, 2, 2)], band=[(5.0, .25, W, .2)]), L_=P(base=(1.35, BK), win=[([.3, .6], 1.2, 2.3, 4.0, 2, 2)]), e=5.2, r=4.3, wall=W, roof=(.07, .075, .085), hip=(1, .5) if False else (1, 1)); f = h.F[0]; archwin(f, .885 * f.L, 2.2, 3.5, 1.1, W, .07, .06, 1); [archwin(h.F[1], s, 2.2, 3.4, 1.0, W, .07, .06, 1) for s in (1.6, 3.4, 5.2)]
    g = ris(h, f, .5, 5.3, 1.2, 4.95, P(base=(1.35, BK), win=[([.54], 2.2, 2.3, 4.3, 4, 2, ar), ([.14], .8, 2.3, 4.2, 2, 2, ar), ([.2, .65], 1.2, .5, 1.1, 3, 2)], band=[(1.95, .1, W, .1), (4.6, .35, W, .22)]), lid=(.4, .4, .39)); baluster(h, g, .1, 4.7, 4.95, .9, W, .05); k = ris(h, f, .7, 5.1, .15, 7.7, P(win=[([.55], 2.1, 5.9, 7.0, 5, 2)], band=[(7.3, .2, W, .12)]))
    for s_ in (0, 4.4): w = h.face(k.p(s_, 0, 0)[:2], k.p(s_, 0, -4)[:2]) if s_ else h.face(k.p(s_, 0, -4)[:2], k.p(s_, 0, 0)[:2]); w.rect(0, w.L, 5.2, 7.7, W)
    t0, t1 = k.p(2.2, 9.2, -2.4), k.p(2.2, 9.2, -6); [h.slope(q, (.07, .075, .085)) for q in ([k.p(-.3, 7.65, .3), k.p(4.7, 7.65, .3), t0, t0], [k.p(-.3, 7.65, .3), t0, t1, k.p(-.3, 7.65, -6)], [k.p(4.7, 7.65, .3), t0, t1, k.p(4.7, 7.65, -6)])]
    w = h.F[3]; g = ris(h, w, 9.2, 11.6, 1.2, 4.0, P(base=(1.35, BK), door=[(.5, 1.2, 1.1, 2.2, (.17, .045, .03))]), lid=BT); trappe(h, h.face(f.p(-1.2, 0, 0)[:2], f.p(0, 0, 0)[:2]), .6, 1.2, 1.1, 5); add(h)

    # ================= the other side, from Torvet
    h = Hus('Port ved Torvet 7'); q = lambda s, o=0: (83.5 - .963 * s + .27 * o, 41 - .27 * s - .963 * o); h.parts = []; h.foot = Polygon([q(1.7), q(5.3), q(5.3, .3), q(1.7, .3)]); OB2 = B(.40, .13, .07); GG = (.25, .235, .21); f = h.face(q(0), q(17.2))
    for s0, s1, c, z in ((0, .35, OB2, 2.1), (1.65, 5.35, OB2, 2.1), (5.35, 6.0, GG, 2.5), (11.8, 17.2, GG, 2.0)): bar(h, q(s0, .15), q(s1, .15), .3, z, c, TILE if c == OB2 else GG)
    f.rect(.35, 1.65, .1, 2.05, (.17, .19, .08), -.1); [f.rect(.35 + i * .13, .36 + i * .13, .1, 2.05, (.08, .09, .04), -.09) for i in range(11)]
    for i in range(12): z_ = 11.6 * .5; f.box(6.0 + i * .48, 6.0 + i * .48 + .3, 2.42, 2.52, (.40, .05, .04) if i % 2 else (.62, .62, .60), .02, -.06)
    railing(h, q(6.0), q(7.9, 1.2), .1, 2.3, (.36, .39, .42), .13); h.parts += [LineString([q(6), q(7.9, 1.2)]).buffer(.08)]; add(h)
    # ---- no. 4: three storeys of yellow-brown brick
    YG = B(.33, .27, .155); sl = P(c=(.10, .09, .07)); a, b = (99.5, 45.6), (83.5, 41.0); h = house('Kongensgade 4', [a, b], [P(base=(.3, (.30, .29, .27)), win=[([.15, .855], 1.95, z, z + 1.55, 2, 1, sl) for z in (2.45, 5.25, 7.95)] + [([.36, .665], 1.35, z, z + 1.55, 1, 1, sl) for z in (2.45, 5.25, 7.95)] + [([.512], 1.35, 3.25, 4.0, 2, 2, sl), ([.512], 1.3, 5.15, 6.6, 2, 4, sl), ([.512], 1.3, 7.95, 9.4, 2, 4, sl), ([.15, .36, .665, .855], 1.5, .35, 1.15, 3, 1, P(c=(.2, .19, .17), f=(.13, .11, .08)))], area=[(0, 1, 1.45, 1.72, (.36, .18, .08))], door=[(.512, .4, 1.15, 2.6, (.50, .52, .52))], band=[(9.85, .15, (.09, .10, .11), .35)])], D=9.8, e=10, r=2.7, wall=YG, roof=(.12, .105, .10)); f = h.face(a, b); s = .512 * f.L; [f.rect(s - .38 + i * .4, s - .02 + i * .4, .6 + j * .62, 1.12 + j * .62, GLASS, .09) for i in range(2) for j in range(4)]; trappe(h, f, s, 1.6, .38, 2); f.box(f.L - .15, f.L - .05, .1, 9.9, (.15, .18, .19), .14)
    w = h.face(b, f.p(f.L, 0, -9.8)[:2]); [w.window(3.4, z, z + 2.1, 1.0, 1, 1, WHITE) for z in (2.3, 5.1, 7.8)]; [w.box(2.7, 4.1, z, z + .12, (.2, .2, .2), .6) for z in (5.0, 7.7)]; [railing(h, w.p(2.7, 0, .6)[:2], w.p(4.1, 0, .6)[:2], z, z + 1.0) for z in (5.1, 7.8)]; add(h)
    # ---- garage and no. 8
    h = villa('Garage Kongensgade 8', (104.95, 46.9), (99.75, 45.4), 6, P(area=[(.05, .27, .1, 2.45, (.028, .028, .032)), (.62, .95, .1, 2.45, (.07, .07, .072))], band=[(2.9, .2, (.42, .44, .45), .08)]), e=3.1, r=.12, wall=W, roof=(.25, .26, .27)); f = h.F[0]; [f.rect(.62 * f.L + .1, .95 * f.L - .1, .3 + i * .42, .33 + i * .42, (.13, .13, .135), .04) for i in range(5)]; add(h)
    kw = P(c=(.15, .16, .17)); a, b = (116.9, 50.75), (105.3, 47.0); h = villa('Kongensgade 8', a, b, 13, P(base=(.3, (.06, .065, .07)), win=[([.89], 1.35, 2.75, 4.85, 4, 4, kw), ([.89], 1.2, .4, 1.35, 4, 3, kw), ([.085], 1.1, 4.0, 4.9, 4, 3, kw)], door=[(.085, .45, 1.15, 2.75, (.035, .038, .038))], band=[(3.45, .16, W, .16), (5.3, .25, W, .25)]), R_=P(win=[([.25, .55, .85], 1.2, 2.7, 4.6, 3, 4, kw), ([.25, .6], 1.2, 6.2, 7.8, 3, 4, kw)]), e=5.5, r=5.2, mz=3, m0=1.1, wall=W, roof=(.045, .05, .055)); f = h.F[0]
    g = ris(h, f, 2.2, 9.75, .2, 8.6, P(base=(.3, (.06, .065, .07)), win=[([.155, .5, .83], 1.35, 2.75, 4.85, 4, 4, kw), ([.155, .5, .83], 1.3, 6.4, 8.0, 4, 4, kw), ([.155, .5, .83], 1.2, .4, 1.35, 4, 3, kw)], band=[(8.45, .2, W, .16)])); spids(h, g, 0, g.L, 8.6, 3.1, 11, W, (.045, .05, .055), W, .25); _ring(g, g.L / 2, 9.85, .55, WHITE); trappe(h, f, 1.0, 1.7, .42, 3, B(.34, .14, .08)); add(h)
    # ---- no. 10: red brick, two storeys
    a, b = (126.4, 54.0), (116.95, 51.1); RB2 = B(.40, .145, .08); cw = (.56, .55, .49); h = house('Kongensgade 10', [a, b], [P(base=(.75, (.66, .65, .62)), win=[([.24, .565, .85], 1.2, 1.95, 3.75, 2, 2, P(s='seg', c=B(.30, .10, .06))), ([.24, .565, .85], 1.2, 5.65, 7.35, 2, 2, P(s='seg', c=B(.30, .10, .06)))], band=[(4.85, .28, cw, .16), (7.95, .45, cw, .25)])], D=12, e=8.3, r=2, wall=RB2, roof=(.10, .105, .11), side=B(.38, .14, .08)); f = h.face(a, b); f.box(f.L - .12, f.L - .02, .1, 7.9, (.13, .16, .19), .14); add(h)
    # ---- carport in the yard beside no. 10
    h = Hus('Carport Kongensgade 12'); c0, c1, c2, c3 = (140.0, 52.2), (133.4, 50.4), (134.8, 45.4), (141.4, 47.3); h.foot = Polygon([c0, c1, c2, c3]); h.parts = []; [h.block([p, q, (q[0] * .97 + r_[0] * .03, q[1] * .97 + r_[1] * .03), (p[0] * .97 + s_[0] * .03, p[1] * .97 + s_[1] * .03)], 0, 2.3, (.045, .045, .048)) for p, q, r_, s_ in ((c1, c2, c3, c0), (c2, c3, c0, c1))]; h.parts += [LineString([c1, c2, c3]).buffer(.12)]
    for p, q in zip((c0, c1, c2, c3), (c1, c2, c3, c0)): w = h.face(p, q); w.rect(0, w.L, 2.3, 2.65, (.035, .035, .037), .15)
    h.lid([c0, c1, c2, c3], 2.62, (.16, .165, .17), True); h.quad([(*p, 2.3) for p in (c3, c2, c1, c0)], (.05, .05, .05)); f = bar(h, (141.2, 52.7), (141.6, 47.4), .25, 1.0, W); add(h)
    # ---- no. 12: white villa, bell gable, red tiles
    a, b = (155.8, 60.1), (139.6, 55.8); T12 = (.40, .105, .055); lw = P(c=W, s=None); h = villa('Kongensgade 12', a, b, 11, P(base=(.95, (.08, .085, .09)), win=[([.125, .865], 2.1, 1.9, 4.1, 4, 4, lw)], band=[(4.75, .35, W, .25), (.95, .1, W, .1)], dorm=[([.13, .87], 2.0, 2.0, 'flat', W, P(nx=4, t=.2, cap=(.20, .21, .22)))]), R_=P(base=(.95, (.08, .085, .09)), win=[([.3, .7], 1.8, 1.9, 4.0, 4, 4)]), L_=P(base=(.95, (.08, .085, .09)), win=[([.5], 1.8, 1.9, 4.0, 4, 4)]), e=5.1, r=4.7, mz=2.5, m0=1.2, wall=W, roof=T12); f = h.F[0]
    g = ris(h, f, 4.6, 12.0, .45, 5.1, P(base=(.95, (.08, .085, .09)), win=[([.14, .87], 1.15, 1.9, 4.0, 3, 4)], band=[(4.75, .35, W, .2), (.95, .1, W, .1)], gable=[(.5, 7.4, 5.6, 'bell', W, P(trim=W))])); [g.window(3.7 + d, 6.0, 7.75, .62, 2, 4, WHITE, .06) for d in (-1.05, 0, 1.05)]; railing(h, g.p(2.2, 0, .3)[:2], g.p(5.2, 0, .3)[:2], 5.8, 6.25, step=.12); g.poly([(3.7 + .75 * math.cos(t), 9.0 + .7 * math.sin(t)) for t in [math.pi * i / 8 for i in range(9)]], WHITE, .06); g.poly([(3.7 + .65 * math.cos(t), 9.04 + .6 * math.sin(t)) for t in [math.pi * i / 8 for i in range(9)]], GLASS, .08)
    k = ris(h, g, 2.1, 5.3, 1.0, 4.0, P(base=(.35, (.08, .085, .09)), door=[(.5, .4, 1.8, 2.75, (.56, .56, .545))])); k.box(-.15, 3.35, 3.85, 4.1, W, .15, -1.0); t0, t1 = k.p(1.0, 5.0, -.7), k.p(2.2, 5.0, -.7); [h.slope(q, T12) for q in ([k.p(-.3, 4.05, .3), k.p(3.5, 4.05, .3), t1, t0], [k.p(-.3, 4.05, .3), k.p(-.3, 4.05, -1), t0, t0], [k.p(3.5, 4.05, .3), k.p(3.5, 4.05, -1), t1, t1])]; k.rect(1.58, 1.62, .4, 3.15, (.3, .3, .3), .09); [k.window(u, 2.45, 3.05, .55, 1, 1, WHITE, .05, .08) for u in (1.15, 2.05)]; trappe(h, k, 1.6, 2.0, .35, 2, B(.36, .14, .08))
    haek(h, f.p(12.3, 0, .8)[:2], f.p(16.4, 0, .8)[:2], .6, .6, 51); add(h)
    h = Hus('Mur Kongensgade 14'); h.parts = []; h.foot = Polygon([(158.9, 61.0), (160.6, 55.5), (160.3, 55.4), (158.6, 60.9)]); w = bar(h, (158.75, 60.9), (160.4, 55.4), .35, 2.5, W, TILE); bar(h, (160.4, 55.4), (159.6, 48.0), .35, 2.5, W, TILE); c0, c1, c2, c3 = (158.5, 59.6), (156.7, 59.1), (157.6, 53.6), (160.0, 54.2); h.lid([c0, c1, c2, c3], 2.45, (.10, .105, .11), True); [h.face(p, q).rect(0, math.dist(p, q), 2.2, 2.45, (.05, .05, .052)) for p, q in zip((c0, c1, c2, c3), (c1, c2, c3, c0))]; add(h)
    # ---- no. 14 Malermester Damgaard and no. 16 LF trykteam (1920), one storey
    p0, p1 = (187.9, 71.0), (161.5, 63.4); L = math.dist(p0, p1); pt = lambda s: (p0[0] + (p1[0] - p0[0]) * s / L, p0[1] + (p1[1] - p0[1]) * s / L); BR = B(.37, .165, .09); NV = (.012, .016, .028); X = [.13, .325, .67, .865]; pw = P(c=(.05, .06, .08))
    h = house('Kongensgade 14', [pt(14.3), pt(L)], [P(base=(.35, (.08, .09, .105)), win=[(X, 1.85, 1.3, 3.45, 4, 5, pw)], area=[(v - .09, v + .09, 3.5, 3.72, B(.27, .11, .06)) for v in X], pil=[([0, .23, .42, .575, .77, 1], .5, .35, 3.7, BR)], door=[(.5, .35, 1.15, 3.05, (.58, .58, .56))], band=[(3.8, .25, BR, .16)])], D=11.5, e=5.35, wall=BR, kind='flat'); f = h.face(pt(14.3), pt(L)); f.box(-.0, f.L, 4.05, 5.4, NV, .2); f.label(f.L * .5, 5.0, 5.4, .55, .23, 'MALERMESTER DAMGAARD', '#e6e8ea', ''); f.label(f.L * .5, 4.33, 4.0, .38, .23, 'Kreativ malerentreprise', '#e6e8ea', ''); f.rect(f.L * .5 - 1.6, f.L * .5 + 2.6, 4.62, 4.65, (.45, .13, .04), .22); trappe(h, f, .5 * f.L, 1.7, .3, 2, (.2, .2, .2)); [f.rect(.5 * f.L + u, .5 * f.L + u + .38, z, z + .62, (.46, .46, .445), .085) for u in (-.43, .05) for z in (.6, 1.4, 2.2)]; add(h, ('Malermester Damgaard', 'neutral', 'generic', f.p(.5 * f.L, 0, .8)[:2]))
    CN, FX = (.24, .23, .205), (.075, .022, .024); X = [.14, .35, .70, .895]; fw = P(f=FX, c=B(.27, .11, .06), fw=.13); h = house('Kongensgade 16', [pt(0), pt(14.25)], [P(base=(.45, (.33, .32, .30)), win=[(X, 1.95, 1.35, 3.75, 1, 1, fw)], area=[(v - .085, v + .085, 3.9, 4.3, B(.42, .20, .12)) for v in X], pil=[([0, .245, .44, .59, .80, 1], .5, .45, 4.75, BR)], door=[(.515, .2, 1.45, 3.4, FX)], band=[(4.75, .18, B(.27, .11, .06), .18), (4.95, .25, CN, .28)])], D=11.5, e=5.1, wall=BR, kind='flat', roof=SLATE); f = h.face(pt(0), pt(14.25))
    for i, v in enumerate(X):
        s = v * f.L; f.rect(s - .85, s + .85, 1.5, 2.15, (.46, .48, .50), .085); f.rect(s - .97, s + .97, 3.05, 3.15, FX, .09); f.rect(s - .04, s + .04, 3.1, 3.7, FX, .09); f.box(s - 1.1, s + 1.1, 1.2, 1.35, B(.30, .12, .07), .14)
        if i < 2: f.label(s - .42, 1.9, .36, .26, .1, 'LF', '#c22a2a'); f.label(s + .22, 1.9, .95, .26, .1, 'trykteam', '#2255a4'); f.label(s, 1.65, .9, .16, .1, 'DIGITALTRYK' if i == 0 else 'PLAKATER', '#8a8f94')
    s = .515 * f.L; [f.rect(s + u, s + u + .5, z, z + t, GLASS, .09) for u in (-.58, .08) for z, t in ((1.35, .45), (1.85, .45), (2.35, .4), (2.95, .55))]; f.label(s, 3.85, .22, .24, .03, '16', '#c8d0d8', '#26303c')
    for v0, v1 in ((.09, .24), (.29, .43), (.62, .79), (.84, .95)): baluster(h, f, v0 * f.L, v1 * f.L, 5.2, .95, CN, .2, th=.3)
    for v0, v1 in ((0, .09), (.24, .29), (.43, .62), (.79, .84), (.95, 1)): f.box(v0 * f.L, v1 * f.L, 5.2, 6.15, CN, .24, -.12); f.box(v0 * f.L, v1 * f.L, 6.05, 6.2, CN, .3, -.18)
    f.label(.515 * f.L, 5.65, 1.7, .42, .26, 'MCMXX', '#1d1b18'); add(h, ('LF Trykteam', 'neutral', 'generic', f.p(s, 0, .8)[:2]), ('Vintjenesten', 'neutral', 'generic', f.p(.8 * f.L, 0, .8)[:2]))
    # ---- no. 20: brick villa behind a wall with arched railings
    B20 = B(.36, .18, .12); a, b = (204.0, 83.2), (197.9, 74.3); g2 = (.46, .46, .44); sw = P(c=BD, f=(.62, .62, .6)); h = villa('Kongensgade 20', a, b, 13.5, P(base=(1.5, g2), win=[([.13, .36], 1.5, 2.6, 4.3, 3, 3, sw), ([.13, .36], 1.4, .5, 1.15, 4, 2, sw)], band=[(4.9, .35, (.50, .36, .28), .2)], dorm=[([.13, .36], 1.45, 1.7, 'seg', (.30, .33, .38), P(nx=3, t=.3, rc=(.16, .18, .2)))]), L_=P(base=(1.5, g2), win=[([.3, .6], 1.3, 2.6, 4.2, 3, 3, sw)]), R_=P(base=(1.5, g2), win=[([.3, .7], 1.4, 2.6, 4.3, 3, 3, sw)]), e=5.25, r=4.6, mz=2.4, m0=1.1, wall=B20, roof=(.27, .11, .065)); f = h.F[0]
    g = ris(h, f, 5.3, 10.6, 1.0, 5.3, P(base=(1.5, g2), win=[([.25, .75], 1.3, 2.6, 4.3, 3, 3, sw), ([.5], 1.6, 6.0, 7.5, 4, 3, sw)]), B20); spids(h, g, 0, 5.3, 5.3, 4.6, 8, B20, (.27, .11, .065), W, .25); g.window(2.65, 6.0, 7.5, 1.6, 4, 3, WHITE, .07); w = h.F[3]; k = ris(h, w, 9.6, 12.2, 2.0, 4.0, P(base=(1.5, g2)), B20, lid=(.2, .21, .22)); u = h.face(k.p(2.6, 0, 0)[:2], w.p(12.2, 0, 0)[:2]); u.rect(.5, 1.5, 1.2, 3.4, (.30, .055, .025), .05); trappe(h, u, 1.0, 1.4, 1.2, 6, (.45, .43, .40))
    off = KG.offset_curve(-5.9); sa, sb = off.project(Point(196, 72.6)), off.project(Point(204.9, 88.5)); n = 5; S = [sa + (sb - sa) * i / n for i in range(n + 1)]; Q = [(q.x, q.y) for q in map(off.interpolate, S)]; RW = B(.38, .15, .085)
    for i, p in enumerate(Q): h.block([(p[0] + .24 * math.cos(t), p[1] + .24 * math.sin(t)) for t in [.60 + math.pi / 2 * j for j in range(4)]], 0, 1.35, RW, (.42, .41, .39)); h.parts += [Point(p).buffer(.24)]
    for i, (p, q) in enumerate(zip(Q, Q[1:])):
        if i != 3: bar(h, p, q, .24, .6, RW, (.42, .41, .39))
        railing(h, p, q, .62 if i != 3 else .1, 1.2, (.20, .21, .22)); h.parts += [LineString([p, q]).buffer(.1)]
    haek(h, f.p(6.0, 0, 3.0)[:2], f.p(9.5, 0, 3.0)[:2], 1.6, 2.6, 61, (.03, .055, .025)); add(h)
    # ---- no. 22: grey plaster, two storeys, corner of Rosenvaenget
    GP2, GT = (.30, .27, .22), (.35, .315, .26); fr = P(s='sur', c=GT); a, b = (206.7, 101.0), (200.7, 92.1); h = villa('Kongensgade 22', a, b, 14.4, P(base=(1.5, (.40, .41, .40)), win=[([.17, .42], 1.25, 2.4, 4.3, 2, 2, fr), ([.76], 2.7, 2.4, 4.3, 3, 2, P(s='ped', c=GT)), ([.17, .42], 1.2, 5.8, 7.5, 2, 2, fr), ([.76], 2.5, 5.8, 7.5, 3, 2, fr), ([.17, .42], .95, .45, 1.1, 3, 2), ([.76], 2.4, .45, 1.1, 5, 2)], area=[(.1, .24, 1.75, 2.2, (.21, .165, .12)), (.35, .49, 1.75, 2.2, (.21, .165, .12)), (.62, .90, 1.75, 2.2, (.21, .165, .12))], band=[(1.5, .1, GT, .08), (5.1, .2, GT, .16), (8.05, .3, GT, .35)], dorm=[([.3, .72], 1.9, 1.0, 'flat', (.36, .22, .14), P(t=.15, cap=(.36, .22, .14)))]), L_=P(base=(1.5, (.40, .41, .40)), win=[([.2, .85], .8, 2.5, 4.0, 1, 2, fr), ([.5], 1.9, 2.4, 4.3, 4, 3, fr), ([.2, .85], .8, 5.8, 7.2, 1, 2, fr), ([.25, .6], 1.0, .45, 1.1, 3, 2)], bay=[(.5, 1.9, 5.6, 7.6, (.12, .07, .05), P(d=.6, fl=[5.9], h=1.5, cap=.3, top=(.2, .1, .07)))], band=[(5.1, .2, GT, .16), (8.05, .3, GT, .35)], dorm=[([.35], 1.4, 1.0, 'flat', (.36, .22, .14), P(t=.15))]), R_=P(base=(1.5, (.40, .41, .40)), win=[([.3], 1.2, 5.8, 7.4, 2, 2, fr), ([.3], 1.2, 2.5, 4.2, 3, 3, fr)], band=[(5.1, .2, GT, .16), (8.05, .3, GT, .3)]), e=8.35, r=3.6, mz=1.9, m0=1.0, wall=GP2, roof=(.42, .115, .05)); f = h.F[0]
    for s, w_ in ((.17, 1.7), (.42, 1.7)): f.box(s * f.L - w_ / 2, s * f.L + w_ / 2, 4.6, 4.8, GT, .3)
    f.label(f.L - .8, 2.35, .8, .5, .03, '22', '#a9a398'); w = f.p(f.L, 0, 0); bar(h, f.p(f.L + 1.6, 0, .2)[:2], f.p(f.L + 1.6, 0, -9)[:2], .3, 1.9, (.42, .38, .32), TILE); ivy(h, f.p(f.L - .5, 0, .1)[:2], .8, .1, 1.8, 120, 7); add(h)
    # ---- no. 24: pale corner house with a round bay
    CP = (.57, .54, .46); a, b = (217.2, 114.9), (214.3, 110.5); h = villa('Kongensgade 24', a, b, 15.2, P(base=(1.3, (.62, .61, .58)), quoin=(1.35, 4.8, W), band=[(4.85, .3, (.60, .58, .52), .22)]), R_=P(base=(1.3, (.62, .61, .58)), quoin=(1.35, 4.8, W), win=[([.18, .82], 1.4, 2.2, 4.1, 4, 4), ([.5], 2.4, 2.2, 4.1, 5, 2, P(s='ped', c=CP)), ([.18, .5, .82], 1.2, .4, 1.0, 4, 2)], band=[(4.85, .3, (.60, .58, .52), .22)], gable=[(.5, 4.0, 3.9, 'tri', CP, P(win=[(1.8, .6, 2.1, 5, 2)]))], dorm=[([.2, .82], 1.6, 1.7, 'flat', CP, P(nx=4, t=.25))]), L_=P(base=(1.3, (.62, .61, .58)), quoin=(1.35, 4.8, W), band=[(4.85, .3, (.60, .58, .52), .22)]), e=5.15, r=4.3, mz=2.7, m0=.7, wall=CP, roof=OT, axis='s' if False else 't', hip=(.5, 1)); f = h.F[0]
    f.window(f.L / 2, 5.4, 7.4, 1.9, 4, 3, WHITE); Q = runding(h, f, f.L / 2, 4.0, 1.25, 5.15, CP, (2.0, 4.1), (1.3, (.62, .61, .58)), (.45, .44, .41)); [railing(h, p, q, 5.15, 5.75, step=.12) for p, q in zip(Q, Q[1:])]; w = h.F[3]; [_ring(w, s, 3.1, .42, (.64, .62, .56), .05) for s in (w.L - 2.5, w.L - 5.2, w.L - 8)]; haek(h, f.p(-.2, 0, .75)[:2], f.p(1.2, 0, .75)[:2], .9, 1.3, 71, (.05, .06, .028)); add(h)
    # ---- no. 26: two steep gables with timber framing
    PG, RF, BBO = (.37, .36, .32), (.25, .115, .07), (.23, .28, .35); a, b = (226.3, 124.2), (221.1, 116.5); BEAM = (.17, .06, .04); h = villa('Kongensgade 26', a, b, 14.6, P(base=(1.1, (.32, .31, .28)), door=[(.13, 1.2, 1.1, 2.5, (.03, .04, .055))], win=[([.14], 1.2, 5.3, 6.6, 4, 3, P(c=PG, f=(.05, .055, .06)))]), R_=P(win=[([.3, .6], 1.1, 2.3, 3.4, 2, 2)]), L_=P(win=[([.3, .6], 1.1, 2.3, 3.4, 2, 2)]), e=4.0, r=7.6, wall=PG, roof=RF, axis='t', hip=(0, 0), ov=.45); f = h.F[0]; M = f.L / 2
    def timr(g, m, z0, z1, hw):                                   # framing inside the point of a gable
        k = hw / (z1 - z0); g.poly([(m - hw, z0), (m + hw, z0), (m, z1)], (.45, .42, .35), .04)
        for z in (z0, z0 + (z1 - z0) * .38): x_ = (z1 - z) * k; g.rect(m - x_, m + x_, z, z + .15, BEAM, .07)
        n_ = 7
        for i in range(1, n_): x_ = m - hw + 2 * hw * i / n_; zt = z1 - abs(x_ - m) / k; g.rect(x_ - .06, x_ + .06, z0, zt - .05, BEAM, .07)
    timr(f, M, 7.2, 11.4, 2.5); f.window(M, 9.2, 10.2, .9, 4, 2, (.10, .12, .15), .05, .1)
    g = ris(h, f, 2.7, 9.2, 1.1, 4.0, P(base=(1.1, (.32, .31, .28)), win=[([.5], 1.9, 2.2, 4.1, 2, 2, P(c=PG, f=(.05, .06, .075)))], quoin=(1.2, 4.0, (.42, .41, .37))), PG); spids(h, g, 0, 6.5, 4.0, 6.4, 7, PG, RF, BBO, .45); timr(g, 3.25, 7.7, 10.3, 1.3); archwin(g, 3.25, 5.7, 6.5, 1.9, (.42, .41, .37), .1, .05, 2); railing(h, g.p(2.3, 0, .15)[:2], g.p(4.2, 0, .15)[:2], 5.7, 6.2, step=.12); g.box(2.2, 4.3, 5.1, 5.55, (.48, .47, .43), .06); g.box(2.0, 4.5, 1.8, 2.1, (.25, .27, .29), .3)
    for s_ in (-1, 1): u = M + s_ * (M + .45); z_ = 4.0 - .45 * 7.6 / M; f.poly([(u, z_ - .25), (M, 11.35), (M, 11.65), (u, z_ + .05)] if s_ < 0 else [(M, 11.35), (u, z_ - .25), (u, z_ + .05), (M, 11.65)], BBO, .47)
    trappe(h, f, .13 * f.L, 1.4, 1.1, 5, (.42, .27, .14)); haek(h, f.p(-.2, 0, 3.2)[:2], f.p(.9, 0, 3.2)[:2], .7, .9, 81); haek(h, f.p(3.2, 0, 3.2)[:2], f.p(9.0, 0, 3.2)[:2], .7, .9, 82); ivy(h, g.p(1.0, 0, .1)[:2], .55, .1, 3.0, 160, 8); ivy(h, g.p(5.6, 0, .1)[:2], .55, .1, 3.0, 160, 9); add(h)
    # ---- no. 28: red brick with one big gable
    R28 = B(.40, .14, .075); dk = P(f=(.07, .05, .045), c=(.16, .07, .05)); a, b = (233.2, 135.2), (227.3, 126.6); h = villa('Kongensgade 28', a, b, 13.2, P(win=[([.72], 2.5, 2.5, 4.3, 3, 2, dk), ([.29, .53, .78], 1.3, 6.1, 7.6, 2, 1, dk), ([.53], 1.8, 9.0, 9.9, 1, 1, dk), ([.62, .84], 1.3, .45, 1.2, 2, 1, dk)], band=[(1.5, .14, R28, .06)]), R_=P(win=[([.3, .7], 1.3, 2.5, 4.0, 2, 2, dk)]), L_=P(win=[([.3], 1.3, 2.5, 4.0, 2, 2, dk)]), e=5.0, r=7.5, wall=R28, roof=(.10, .105, .115), axis='t', hip=(0, 0), ov=.12); f = h.F[0]; Q = runding(h, f, 2.9, 4.1, 1.05, 4.9, R28, (2.3, 4.2), None, COPPER, (.07, .05, .045), 6); t = f.p(2.9, 5.5, 0); [h.slope([(*p, 4.95), (*q, 4.95), t, t], (.17, .36, .29)) for p, q in zip(Q, Q[1:])]
    w = h.F[3]; g = ris(h, w, 9.4, 12.6, 1.6, 4.4, P(), R28, lid=(.10, .105, .115)); u = h.face(g.p(3.2, 0, 0)[:2], w.p(12.6, 0, 0)[:2]); u.rect(.3, 1.35, 1.4, 3.6, (.05, .04, .035), .05); trappe(h, u, .8, 1.4, 1.35, 7, (.32, .32, .29)); haek(h, f.p(.6, 0, 1.9)[:2], f.p(10.2, 0, 1.9)[:2], .5, .4, 91, (.06, .11, .035)); add(h)
    # ---- no. 30: pale blue, two storeys, broken gable over the middle
    PB = (.55, .60, .66); a, b = (243.3, 152.0), (235.9, 141.1); pb = P(s='sur', c=PB); BR_ = P(base=(1.3, PB), win=[([.17, .82], 2.0, 2.3, 4.3, 3, 2, pb), ([.17, .82], 1.9, 5.6, 7.3, 3, 2, pb), ([.17, .82], 1.2, .4, 1.0, 3, 2)], band=[(1.3, .1, PB, .08), (4.95, .14, PB, .12), (7.85, .35, PB, .3)]); h = villa('Kongensgade 30', a, b, 11.2, BR_, R_=P(base=(1.3, PB), win=[([.3, .6], .9, 6.0, 7.2, 2, 2), ([.45, .75], .9, 3.4, 4.6, 2, 2)], door=[(.35, 1.0, 1.1, 2.3, (.10, .08, .07))], band=[(4.95, .14, PB, .12), (7.85, .35, PB, .3)]), L_=P(base=(1.3, PB), win=[([.3, .7], .9, 5.8, 7.2, 2, 2)], band=[(7.85, .35, PB, .3)]), e=8.2, r=3.4, wall=PB, roof=(.065, .07, .085)); f = h.F[0]
    for v in (.17, .82): f.poly([(v * f.L + 1.25 * math.cos(t), 4.5 + .55 * math.sin(t)) for t in [math.pi * i / 8 for i in range(9)]], (.60, .64, .69), .1); f.box(v * f.L - 1.35, v * f.L + 1.35, 4.42, 4.55, PB, .16)
    g = ris(h, f, 4.2, 8.8, .95, 9.0, P(base=(1.3, PB), win=[([.22, .5, .78], .95, 2.3, 4.3, 2, 2, pb), ([.22, .5, .78], .85, 5.6, 7.3, 2, 2, pb), ([.33, .66], 1.0, .4, 1.0, 3, 2), ([.5], 1.7, 9.0, 10.2, 3, 2, pb)], band=[(1.3, .1, PB, .08), (4.95, .14, PB, .12), (7.85, .3, PB, .25)])); g.poly([(0, 9.0), (4.6, 9.0), (3.7, 11.2), (.9, 11.2)], PB); g.window(2.3, 9.1, 10.3, 1.7, 3, 2, WHITE); g.poly([(1.0, 4.5), (3.6, 4.5), (2.3, 5.15)], (.60, .64, .69), .12); g.poly([(2.3 + 1.2 * math.cos(t), 7.95 + .75 * math.sin(t)) for t in [math.pi * i / 8 for i in range(9)]], (.60, .64, .69), .28)
    for s_ in (0, 4.6): w = h.face(g.p(s_, 0, 0)[:2], g.p(s_, 0, -6)[:2]) if s_ else h.face(g.p(s_, 0, -6)[:2], g.p(s_, 0, 0)[:2]); w.rect(0, w.L, 8.2, 9.0, PB); x0 = s_ + (.15 if s_ else -.15); x1 = 3.7 if s_ else .9; h.slope([g.p(x0, 8.9, .2), g.p(x1, 11.25, .2), g.p(x1, 11.25, -6), g.p(x0, 8.9, -6)], (.065, .07, .085))
    h.lid([g.p(.9, 0, .2)[:2], g.p(3.7, 0, .2)[:2], g.p(3.7, 0, -6)[:2], g.p(.9, 0, -6)[:2]], 11.25, (.065, .07, .085), True); g.box(.8, 3.8, 11.1, 11.25, PB, .22)
    for i, s in enumerate((1.0, 3.2, 9.6, 11.6)): haek(h, f.p(s, 0, 1.5)[:2], f.p(s + 1.3, 0, 1.5)[:2], .9, 1.0 + .3 * (i % 2), 101 + i, (.10, .035, .035) if i == 1 else (.05, .09, .03))
    add(h)
    # ---- no. 32: low house on the corner of Holchsgade
    TA = (.47, .335, .22); a, b = (249.6, 159.7), (244.9, 152.5); ws = P(s='sur', c=W); h = villa('Kongensgade 32', a, b, 9.4, P(base=(.45, (.04, .04, .042)), win=[([.25, .72], 1.5, 1.6, 3.3, 3, 2, ws)], area=[(.14, .36, .7, 1.5, W), (.61, .83, .7, 1.5, W)], band=[(3.7, .25, W, .18)]), L_=P(base=(.45, (.04, .04, .042)), win=[([.72], 1.1, 1.6, 2.9, 2, 2, ws), ([.3, .5, .7], .9, 4.4, 5.5, 2, 2, ws)], door=[(.38, .4, 1.15, 2.5, (.60, .60, .58))], text=[(.9, 3.1, .9, .2, .06, 'Holchsgade', '#ffffff', '#22314f')]), e=3.95, r=3.9, wall=TA, roof=(.33, .095, .05), hip=(0, 0), ov=.2); f = h.F[0]
    for s in (.36, .74): s *= f.L; k = 3.9 / 4.7; h.slope([f.p(s - .45, 5.15 + .08, -1.45), f.p(s + .45, 5.15 + .08, -1.45), f.p(s + .45, 6.15 + .08, -2.65), f.p(s - .45, 6.15 + .08, -2.65)], (.16, .19, .22))
    add(h)
    # ---- no. 34: white, black hipped roof
    a, b = (261.2, 178.1), (254.4, 168.0); h = villa('Kongensgade 34', a, b, 12.2, P(win=[([.52], 2.2, 2.35, 4.1, 4, 2), ([.45, .62], 1.0, .4, 1.0, 1, 1, P(f=BLACK))], door=[(.16, 1.45, 1.2, 2.5, (.19, .06, .03))], band=[(1.55, .1, W, .07), (4.75, .3, W, .25), (4.15, .0, W, .05)]), R_=P(win=[([.2, .75], 1.2, 2.35, 3.9, 3, 2), ([.45], .7, 2.7, 3.4, 1, 1), ([.4], 1.7, 6.1, 7.2, 5, 2)], band=[(4.75, .3, W, .25)], gable=[(.4, 5.0, 3.0, 'tri', W, P())]), L_=P(win=[([.3, .6], .7, 2.5, 3.2, 1, 1)], band=[(4.75, .3, W, .25)]), e=5.05, r=5.0, wall=W, roof=(.05, .058, .068)); f = h.F[0]; f.box(1.0, 2.9, 4.0, 4.2, W, .25)
    k = h.face(f.p(3.9, 0, .02)[:2], f.p(8.2, 0, .02)[:2]); k.rect(0, k.L, 4.9, 7.6, W); k.window(k.L / 2, 5.5, 6.9, 2.1, 4, 2, WHITE); k.box(-.1, k.L + .1, 7.4, 7.6, W, .2)
    for s_ in (0, k.L): w = h.face(k.p(s_, 0, 0)[:2], k.p(s_, 0, -3.5)[:2]) if s_ else h.face(k.p(s_, 0, -3.5)[:2], k.p(s_, 0, 0)[:2]); w.rect(0, 3.5, 5.0, 7.6, W)
    t0, t1 = k.p(k.L / 2, 9.0, -2.4), k.p(k.L / 2, 9.0, -6); [h.slope(q, (.05, .058, .068)) for q in ([k.p(-.3, 7.55, .35), k.p(k.L + .3, 7.55, .35), t0, t0], [k.p(-.3, 7.55, .35), t0, t1, k.p(-.3, 7.55, -6)], [k.p(k.L + .3, 7.55, .35), t0, t1, k.p(k.L + .3, 7.55, -6)])]; trappe(h, f, .16 * f.L, 1.7, 1.45, 7, (.36, .32, .28), side=W); haek(h, f.p(4.2, 0, 1.9)[:2], f.p(11.8, 0, 1.9)[:2], .7, .8, 111); add(h)
    # ---- no. 36: white, three-sided bay with a parapet
    a, b = (268.4, 188.6), (263.2, 180.9); BT2 = (.13, .115, .105); h = villa('Kongensgade 36', a, b, 11.3, P(base=(1.4, W), win=[([.76], 1.8, 2.3, 4.1, 2, 2)], band=[(1.4, .1, W, .07), (4.85, .3, W, .25)], dorm=[([.74], 1.8, 1.45, 'flat', (.36, .35, .33), P(t=.25))]), L_=P(win=[([.3, .7], 1.2, 2.3, 4.0, 2, 2)], band=[(4.85, .3, W, .25)]), R_=P(win=[([.3, .7], 1.2, 2.3, 4.0, 2, 2)], band=[(4.85, .3, W, .25)]), e=5.15, r=4.0, mz=1.9, m0=1.2, wall=W, roof=BT2); f = h.F[0]
    PP = [f.p(s, 0, o)[:2] for s, o in ((.7, 0), (.7, .5), (1.6, 1.25), (3.9, 1.25), (4.8, .5), (4.8, 0))]
    for p, q in zip(PP, PP[1:]):
        w = h.face(p, q); w.rect(0, w.L, 0, 6.2, W); w.box(0, w.L, 4.85, 5.15, W, .15); w.box(0, w.L, 6.0, 6.2, W, .15); w.box(0, w.L, 1.4, 1.5, W, .07)
        if w.L > .8: w.window(w.L / 2, 2.2, 4.2, 1.6 if w.L > 2 else .7, 1, 1, WHITE); w.rect(w.L * .15, w.L * .85, 5.35, 5.85, (.50, .50, .485), .03)
    h.lid(PP, 6.15, (.35, .35, .34), True); h.parts += [Polygon(PP).buffer(.01)]; haek(h, f.p(.2, 0, 1.9)[:2], f.p(5.0, 0, 1.9)[:2], 1.0, 1.3, 121); haek(h, f.p(5.6, 0, 1.6)[:2], f.p(7.4, 0, 1.6)[:2], 1.4, 2.6, 122, (.035, .06, .03)); haek(h, f.p(7.5, 0, 1.9)[:2], f.p(9.2, 0, 1.9)[:2], 1.0, 1.3, 123); add(h)
    # ---- no. 36 A: striped brick, red mansard
    SB_ = B(.36, .145, .085); a, b = (276.7, 200.3), (271.7, 192.7); st = [(z, .14, W, .035) for z in (1.35, 2.45, 3.45)]; h = villa('Kongensgade 36 A', a, b, 11.5, P(win=[([.24], 2.7, 1.6, 3.55, 3, 1, P(s='sur', c=W))], band=st + [(4.1, .4, W, .22)], dorm=[([.27, .68], 1.6, 1.55, 'seg', (.25, .28, .31), P(nx=2, t=.3, rc=(.25, .28, .31), cheek=(.22, .24, .27)))]), R_=P(band=st + [(4.1, .4, W, .22)], area=[(.15, .4, 1.6, 3.6, B(.33, .13, .08))]), L_=P(band=st + [(4.1, .4, W, .22)], win=[([.4], 1.3, 1.7, 3.5, 2, 2)]), e=4.45, r=3.8, mz=1.9, m0=1.0, wall=SB_, roof=OT); f = h.F[0]
    PP = [f.p(s, 0, o)[:2] for s, o in ((4.3, 0), (4.9, .85), (7.1, .85), (8.7, 0))]
    for p, q in zip(PP, PP[1:]): w = h.face(p, q); w.rect(0, w.L, 0, 4.45, SB_); [w.box(0, w.L, z, z + t, c, o) for z, t, c, o in st + [(4.1, .4, W, .18)]]; wd = min(1.9, w.L - .3); w.rect(w.L / 2 - wd / 2 - .12, w.L / 2 + wd / 2 + .12, 1.45, 3.7, W, .045); w.window(w.L / 2, 1.6, 3.55, wd, 1, 1, WHITE, .1, .06)
    h.lid(PP, 4.5, (.35, .20, .13), True); h.parts += [Polygon(PP).buffer(.01)]; haek(h, f.p(-.6, 0, 2.4)[:2], f.p(9.0, 0, 2.4)[:2], .8, .8, 131); add(h)
    # ---- no. 38: red brick with a scrolled gable and granite quoins
    R38, QN = B(.45, .175, .08), (.40, .37, .32); a, b = (284.7, 212.3), (279.5, 204.7); aw = P(s='seg', c=W); ws2 = [(2.85, .18, W, .03), (3.75, .18, W, .03)]; h = villa('Kongensgade 38', a, b, 11.5, P(base=(1.15, (.52, .51, .48)), quoin=(1.2, 4.9, QN), win=[([.775], 1.9, 2.1, 3.95, 3, 2, aw)], band=ws2 + [(4.85, .3, W, .22)]), R_=P(base=(1.15, (.52, .51, .48)), win=[([.3, .7], 1.2, 2.1, 3.8, 2, 2)], band=[(4.85, .3, W, .22)]), L_=P(base=(1.15, (.52, .51, .48)), win=[([.3, .7], 1.0, 2.1, 3.8, 2, 2)]), e=5.15, r=3.4, wall=R38, roof=(.055, .058, .062)); f = h.F[0]
    g = ris(h, f, 0, 5.0, .4, 7.9, P(base=(1.15, (.52, .51, .48)), quoin=(1.2, 7.8, QN), win=[([.29, .69], 1.15, 2.1, 3.95, 2, 2, aw), ([.29, .69], 1.05, 5.5, 7.1, 2, 2, aw), ([.72], .8, .3, .9, 1, 1)], band=ws2, gable=[(.5, 5.0, 3.2, 'svai', R38, P(trim=QN, ball=(.12, .11, .10)))])); [g.box(s - .14, s + .14, z, z + .45, (.13, .12, .11), .12, -.14) for s, z in ((.1, 7.9), (4.9, 7.9), (1.25, 9.3), (3.75, 9.3))]
    for s_ in (0, 5.0): w = h.face(g.p(s_, 0, 0)[:2], g.p(s_, 0, -6)[:2]) if s_ else h.face(g.p(s_, 0, -6)[:2], g.p(s_, 0, 0)[:2]); w.rect(0, w.L, 5.1, 7.9, R38); h.slope([g.p(s_, 7.85, -.1), g.p(2.5, 9.9, -.1), g.p(2.5, 9.9, -6), g.p(s_, 7.85, -6)], (.055, .058, .062))
    for i, (s, z, c) in enumerate(((-.8, 1.2, (.04, .08, .03)), (1.6, 1.6, (.035, .075, .03)), (3.2, .8, (.07, .13, .04)), (6.0, 1.2, (.045, .085, .035)), (7.6, 1.0, (.05, .09, .04)))): haek(h, f.p(s, 0, 1.7)[:2], f.p(s + 1.4, 0, 1.7)[:2], 1.2, z, 141 + i, c)
    add(h)
    # ---- no. 40: worn white house on the corner of Noerre Boulevard
    WO = (.60, .585, .54); a, b = (291.4, 222.5), (285.7, 214.0); h = villa('Kongensgade 40', a, b, 11.8, P(base=(1.1, WO), win=[([.80], 2.0, 2.3, 4.1, 3, 1, P(c=WO))], door=[(.56, 1.1, 1.15, 2.6, (.24, .12, .06))], band=[(1.1, .08, WO, .06), (4.8, .25, WO, .22)], dorm=[([.75], 3.4, 1.55, 'flat', (.20, .165, .14), P(nx=4, t=.5, cap=(.36, .37, .38)))]), L_=P(base=(1.1, WO), win=[([.25, .6, .85], 1.4, 2.3, 4.1, 2, 2, P(c=WO))], band=[(4.8, .25, WO, .22)]), R_=P(base=(1.1, WO), win=[([.6], 1.3, 2.3, 4.0, 1, 1, P(c=WO, f=WO))], band=[(4.8, .25, WO, .22)]), e=5.05, r=4.0, wall=WO, roof=(.06, .068, .08)); f = h.F[0]
    g = ris(h, f, .2, 4.9, 1.3, 6.3, P(base=(1.1, WO), win=[([.3], 2.3, 2.3, 4.2, 3, 1, P(c=WO)), ([.83], 1.1, 2.3, 4.1, 1, 2, P(c=WO)), ([.3], 1.4, .4, 1.0, 4, 2)], band=[(1.1, .08, WO, .06), (4.8, .2, WO, .15), (6.15, .15, WO, .25)]), lid=(.34, .34, .33)); PP = [f.p(s, 0, o)[:2] for s, o in ((.4, -1), (.4, 1.1), (4.7, 1.1), (4.7, -1))]
    for p, q in zip(PP, PP[1:]): w = h.face(p, q); w.rect(0, w.L, 6.3, 7.7, (.48, .47, .44)); n = max(2, int(w.L / .75)); [w.window((i + .5) * w.L / n, 6.45, 7.55, w.L / n - .12, 1, 2, WHITE, .06) for i in range(n)]; w.box(0, w.L, 7.65, 7.8, (.36, .37, .38), .18)
    h.lid(PP, 7.75, (.2, .21, .22), True); [f.poly([(s, z), (s + .6, z - .1), (s + .9, z + .15), (s + .4, z + .3)], (.40, .33, .27), .03) for s, z in ((9.0, 3.3), (8.7, 1.4), (5.2, 4.3))]; trappe(h, f, .56 * f.L, 1.5, 1.1, 6, (.33, .33, .31), side=WO); haek(h, f.p(8.4, 0, 1.6)[:2], f.p(9.6, 0, 1.6)[:2], 1.1, 1.3, 151, (.08, .11, .03)); add(h)
    return H
# ------------------------------------------------------------------ Nygade
_NV = [(148.3, -154.2), (196.5, -193.7), (205.9, -201.6), (234.4, -225.7), (270.9, -256.1), (303.2, -282.5)]
_NH = [(140.8, -164.0), (170.4, -185.6), (191.7, -202.3), (203.5, -211.9), (221.4, -226.3), (260.3, -258.8), (299.3, -290.6)]
def nyg(s, side):
    """point on the house line of Nygade, s metres from Lilletorv; side 1 = north-east side"""
    ox, oy = _NV[0]; ux, uy = .770, -.638; L_ = _NV if side == 1 else _NH; S = [(x - ox) * ux + (y - oy) * uy for x, y in L_]; i = max(0, min(len(S) - 2, sum(1 for v in S[1:] if v < s))); k = (s - S[i]) / (S[i + 1] - S[i]); a, b = L_[i], L_[i + 1]; return (a[0] + k * (b[0] - a[0]), a[1] + k * (b[1] - a[1]))
def nygade():
    """Nygade from Lilletorv to Oesterbrogade. Street View September and October 2025 from no. 15 onwards. The pedestrian part is only covered in August 2009 and (from Lilletorv) August 2018: those pictures gave the shape of the houses,
    and the view up the street from September 2025 was used to check that they still look like that. Shop names: Google Maps in December 2026. Guessed: backs, roofs seen from above, shop windows in the pedestrian part, and what no. 15 looks like after the bicycle shop moved out"""
    H = []; add = lambda h, *p: (h.pois.extend(p), H.append(h), h)[2]; F = nyg; W = (.70, .70, .68)
    def v(s0, s1, name, seg, **kw): return house(name, [F(s0 + .02, 1), F(s1 - .02, 1)], [seg], **kw)
    def hh(s0, s1, name, seg, **kw): return house(name, [F(s1 - .02, -1), F(s0 + .02, -1)], [seg], **kw)
    def front(h, side, s0, s1): return h.face(F(s0 + .02, 1), F(s1 - .02, 1)) if side == 1 else h.face(F(s1 - .02, -1), F(s0 + .02, -1))
    poi = lambda n, a, k, s, side: (n, a, k, F(s, side))
    # ---- no. 2: the long side of the petrol blue house on Lilletorv
    s0, s1 = .3, 21.3; L = s1 - s0; u = lambda s: (s - s0) / L; BL, DW = PETROL, (.035, .04, .045); dw = P(f=DW, c=(.10, .12, .14))
    h = v(s0, s1, 'Nygade 2', P(win=[([u(x) for x in (3.6, 7.0, 8.15, 14.4, 16.2, 18.1)], .95, 1.35, 2.85, 2, 4, dw)], base=(.5, (.075, .085, .095)), area=[(0, 1, z, z + .1, (.20, .07, .03)) for z in (.86, 1.0, 1.14)] + [(u(10.75), u(12.45), 0, 2.85, DW)], door=[(u(11.6), .75, 1.35, 1.95, (.022, .022, .024))]), D=7.7, e=3.4, r=4.65, wall=BL, roof=(.105, .095, .085), ends=(0, 1)); f = front(h, 1, s0, s1); h.e = 3.4
    a, b = 8.75 - s0, 13.95 - s0; f.rect(a, b, 3.3, 5.5, BL, .03); spids(h, f, a, b, 5.5, 2.2, 5.5, BL, (.105, .095, .085), (.09, .12, .15), .55)
    for x, d in ((a, -1), (b, 1)): q = [f.p(x, 3.3, .03), f.p(x, 5.5, .03), f.p(x, 5.5, -4), f.p(x, 3.3, -.05)]; h.quad(q if d < 0 else q[::-1], (.05, .05, .052))
    [f.window(x - s0, 4.05, 5.15, .95, 2, 3, DW, .07, .06) for x in (10.0, 11.35, 12.7)]
    trappe(h, f, 11.6 - s0, 2.0, .75, 4, (.30, .24, .17)); [railing(h, f.p(11.6 - s0 + d, 0, .1)[:2], f.p(11.6 - s0 + d, 0, 1.2)[:2], .6, 1.6, step=.6) for d in (-1.05, 1.05)]; add(h)
    # ---- no. 4: pale yellow
    s0, s1 = 21.3, 30.5; Y4 = (.60, .49, .31)
    add(v(s0, s1, 'Nygade 4', P(win=[([.21, .425, .64], 1.15, .5, 2.55, 2, 3, P(s='sur', c=W)), ([.21, .425, .64, .86], 1.05, 3.8, 5.3, 2, 3, P(s='sur', c=W))], area=[(.785, .935, 0, 2.7, W)], door=[(.86, .15, 1.05, 2.3, (.045, .05, .055))], band=[(5.65, .3, (.66, .60, .48), .25)], base=(.25, (.10, .11, .12)), dorm=[([.42], 1.5, 1.6, 'tri', W, P(nx=3, t=.4))]), D=9.5, e=6.0, r=2.6, wall=Y4, roof=SLATE))
    # ---- no. 6: long low grey house, AudioNova
    LG = (.50, .51, .50); s0, s1 = 30.5, 46.3; L = s1 - s0; u = lambda s: (s - s0) / L; ow = dict(fr=(.40, .41, .41), base=.45, top=2.45, pane=2.4)
    add(v(s0, s1, 'Nygade 6', P(door=[(u(31.45), .02, 1.9, 2.2, (.045, .06, .05))], shop=[(u(33.0), u(45.8), *T('optiker', 'AudioNova', **ow, door=.62, fas=LG, fg='#23305e', tw=2.6))], dorm=[([u(34.9)], 1.6, 1.5, 'tri', (.13, .14, .07), P(t=.9, nx=3))]), D=9, e=3.35, r=3.9, wall=LG, roof=TILE), poi('AudioNova', 'butik', 'hearing_aids', 40, 1))
    # ---- no. 8: the same height, with a dark gate
    s0, s1 = 46.3, 53.4; L = s1 - s0; u = lambda s: (s - s0) / L
    add(v(s0, s1, 'Nygade 8', P(area=[(u(46.75), u(48.55), 0, 2.5, (.028, .04, .036))] + [(u(47.6), u(47.68), 0, 2.45, (.07, .085, .08))], shop=[(u(49.0), u(52.6), *T('neutral', None, **ow, door=None))]), D=9, e=3.35, r=3.7, wall=LG, roof=TILE))
    # ---- red brick with a curved gable
    s0, s1 = 53.4, 62.4; L = s1 - s0; u = lambda s: (s - s0) / L; RB, CP = B(.36, .15, .085), (.36, .38, .37); dg = (.045, .055, .05)
    h = v(s0, s1, 'gavlhuset i Nygade', P(gable=[(.5, L, 2.9, 'karn', None, P(trim=CP, ring=.42, rz=1.25, rc=CP, ball=CP))], area=[(u(x) - .065, u(x) + .065, 0, 2.15, dg) for x in (55.15, 60.85)] + [(u(x) - .085, u(x) + .085, 2.2, 2.4, B(.30, .11, .06)) for x in (55.15, 60.85)]), D=11, e=3.75, r=2.5, wall=RB, roof=TILE); f = front(h, 1, s0, s1)
    for x in (56.95, 59.1): archshop(h, f, x - s0, .3, 2.0, 1.75, 'neutral', dg)
    for x in (.45, L - .45): f.box(x - .16, x + .16, 3.95, 4.5, CP, .1, -.22); f.box(x - .24, x + .24, 4.2, 4.42, CP, .16, -.3)
    add(h)
    # ---- narrow brick link and Creative Art
    add(v(62.4, 64.9, 'mellembygning i Nygade', P(door=[(.45, .05, 1.0, 2.0, (.03, .045, .04))], band=[(2.95, .12, RB, .05)]), kind='flat', D=7, e=3.35, wall=RB))
    s0, s1 = 64.9, 76.0; GP = (.42, .43, .42)
    add(v(s0, s1, 'Creative Art', P(shop=[(.05, .47, *T('gave', 'Creative Art', fr=(.52, .53, .52), base=.45, top=2.3, door=None, fas=(.55, .55, .54), fg='#2a2c2e', tw=2.6)), (.53, .96, *T('gave', None, fr=(.52, .53, .52), base=.45, top=2.3, door=.12, fas=(.55, .55, .54)))]), D=8.5, e=3.2, r=3.9, wall=GP, roof=TILE), poi('Creative Art', 'butik', 'art', 70, 1))
    # ---- no. 13: hairdresser under a band of windows
    s0, s1 = 76.0, 84.7; L = s1 - s0; B13 = B(.34, .125, .075); gr = (.20, .205, .21)
    h = v(s0, s1, 'Nygade 13', P(gf=(3.75, gr), area=[(.035, .97, 3.85, 5.0, W)], shop=[(.17, .97, *T('frisor', 'Frisørsalonen i Nygade', fr=(.27, .28, .285), base=.35, top=2.35, door=.45, fas=gr, fg='#e6e6e2', tw=3.6, sz=2.72))], door=[(.08, .05, .95, 2.15, (.60, .60, .57))]), D=10, e=6.0, r=2.4, wall=B13, roof=SLATE); f = front(h, 1, s0, s1); [f.window(L * (.035 + .935 * (i + .5) / 6), 3.95, 4.92, .935 * L / 6 - .14, 1, 1, W, .07, .06) for i in range(6)]
    f.box(.7, .75, 3.0, 3.05, BLACK, 1.35); q = [(.55 + .0, 0)]; m = f.p(.72, 0, 1.0); g = h.face(f.p(.72, 0, .55)[:2], f.p(.72, 0, 1.45)[:2]); g2 = h.face(f.p(.72, 0, 1.45)[:2], f.p(.72, 0, .55)[:2])
    for w in (g, g2): w.poly([(.45 + .45 * math.cos(t), 2.75 + .24 * math.sin(t)) for t in [math.pi * i / 8 for i in range(16)]], (.02, .02, .02))
    add(h, poi('Frisørsalonen i Nygade', 'butik', 'hairdresser', 80, 1))
    # ---- no. 15: four storeys, balconies at both ends, two shops
    s0, s1 = 84.7, 103.2; L = s1 - s0; u = lambda s: (s - s0) / L; B15 = B(.36, .135, .075); wh = (.62, .62, .60); xs = [87.4, 89.7, 91.9, 94.1, 96.3, 98.5, 101.2]; sf = dict(fr=(.60, .61, .60), base=.4, top=2.5, pane=2.6)
    h = v(s0, s1, 'Nygade 15', P(gf=(3.55, B(.60, .60, .58)), base=(.4, (.20, .22, .26)), win=[([u(x) for x in xs[1:-1]], 1.15, z, z + 1.35, 2, 1) for z in (3.85, 6.5, 9.1)] + [([u(xs[0]), u(xs[-1])], 1.05, z, z + 1.95, 2, 1) for z in (3.55, 6.15, 8.75)], band=[(10.85, .3, B(.40, .14, .08), .16)],
        shop=[(.02, u(93.0), *T('neutral', 'Up 2 Eleven', **sf, door=.42, fas=W, fg='#1d1f22', tw=3.2)), (u(95.6), .97, *T('neutral', 'Angels Ink', **sf, door=.48, fas=W, fg='#1d1f22', tw=2.8))], area=[(u(93.25), u(95.1), 0, 2.55, (.035, .035, .037))]), D=11, e=11.2, r=3.6, wall=B15, roof=TILE); f = front(h, 1, s0, s1)
    for z in (3.42, 6.05, 8.65):
        for x in (xs[0], xs[-1]): f.box(x - s0 - 1.1, x - s0 + 1.1, z, z + .95, (.58, .58, .56), 1.0); f.rect(x - s0 - 1.1, x - s0 + 1.1, z, z + .08, (.22, .21, .20), 1.01)
    add(h, poi('Up 2 Eleven', 'butik', 'kiosk', 89, 1), poi('Angels Ink', 'butik', 'tattoo', 100, 1))
    # ---- no. 17: empty shop with a glazed wooden storey
    s0, s1 = 103.2, 113.1; L = s1 - s0; BW = (.085, .04, .022); ST = (.17, .175, .175)
    h = v(s0, s1, 'Nygade 17', P(port=[(.03, .27, 3.0)], portc=ST, area=[(.28, 1, z * .3, z * .3 + .02, (.10, .10, .10)) for z in range(1, 10)] + [(0, 1, 3.1, 4.3, (.42, .44, .46)), (.86, 1, 3.1, 4.3, (.42, .39, .34)), (0, 1, 4.3, 7.3, BW)], shop=[(.29, .84, *T('neutral', None, fr=(.52, .53, .53), base=.5, top=2.75, door=None, pane=2.7))]), D=11, e=7.4, r=1.5, wall=ST, roof=(.12, .12, .125)); f = front(h, 1, s0, s1)
    for i in range(6): a = L * (.02 + .96 * i / 6); f.rect(a + .08, a + .96 * L / 6 - .08, 4.45, 6.95, (.10, .125, .14), .05)
    f.box(.3 * L, .84 * L, 2.95, 3.05, (.30, .28, .25), .7); add(h)
    # ---- nos. 21-23: new flats in pale brick, gateway to the parking behind
    s0, s1 = 113.1, 143.8; L = s1 - s0; u = lambda s: (s - s0) / L; PB = B(.40, .345, .29); AN = (.035, .042, .052); ZN = (.085, .10, .115); an = P(f=AN, c=(.30, .26, .22)); g_ = [114.8, 117.5, 120.6, 123.3, 131.6, 134.3, 139.6, 142.3]; o_ = g_[:4] + [126.2, 128.8] + g_[4:]
    h = v(s0, s1, 'Nygade 21-23', P(port=[(u(125.4), u(129.6), 3.0)], portc=PB, win=[([u(x) for x in g_], 1.6, .45, 2.95, 2, 2, an), ([u(x) for x in o_], 1.5, 3.75, 6.0, 2, 2, an), ([u(x) for x in o_], 1.5, 6.75, 8.75, 2, 2, an)], band=[(9.2, .16, ZN, .2)], dorm=[([u(x) for x in (116.2, 122.0, 127.5, 133.0, 141.0)], 3.0, 2.35, 'flat', ZN, P(nx=5, t=.25, cheek=ZN, cap=(.12, .10, .08)))], pil=[([u(124.7), u(137.0)], .12, .3, 9.2, (.22, .23, .24))]), kind='mansard', D=11, e=9.3, r=3.2, wall=PB, roof=ZN, side=ZN); add(h)
    # ---- walls in front of the yard, and the LOOP building
    RW = B(.36, .115, .065); CO = (.30, .29, .27); h = Hus('mur Nygade'); h.foot = Polygon([F(143.9, 1), F(149.3, 1), F(149.3, 1.0), F(143.9, 1)]).buffer(.05)
    for a, b in ((143.9, 149.2), (155.2, 160.0)): bar(h, F(a, 1), F(b, 1), .3, 1.55, RW, CO)
    h.foot = unary_union(h.parts).convex_hull.buffer(-.01) if 0 else h.parts[0]; g = h.face(F(155.4, 1), F(159.8, 1)); g.label(1.0, 1.05, .5, .7, .2, 'P', '#ffffff', '#15181c'); add(h)
    BR, GRA = B(.40, .135, .075), (.33, .325, .31); wn = [163.3, 166.3, 169.9, 172.9, 176.2, 178.9, 182.0, 185.0, 188.4, 191.0, 193.4, 196.3, 199.6]; c0, c1 = F(160.1, 1), (303.2, -282.5); LL = math.dist(c0, c1); uw = [(x - 160.1) / LL for x in wn if (x - 160.1) / LL < .97]; rows = lambda xs: [(xs, 1.35, 2.5, 5.0, 1, 2), (xs, 1.35, 8.2, 9.5, 1, 1), (xs, 1.4, .35, 1.1, 5, 1, P(f=(.25, .26, .27)))]
    seg = lambda xs, **k: P(base=(.95, GRA), win=rows(xs), band=[(10.2, .2, (.20, .20, .20), .3)], **k)
    h = house('LOOP', [(294.0, -227.8), c0, c1, (315.9, -274.6)], [P(base=(.95, GRA), win=[([.08, .15, .22, .29, .36, .43, .5], 1.3, 2.6, 3.9, 1, 1), ([.08, .15, .22, .29, .36, .43, .5], 1.3, 7.4, 8.7, 1, 1), ([.64, .72, .80, .93], 1.35, 2.5, 5.0, 1, 2), ([.62, .69, .76], 1.2, 7.9, 9.2, 1, 1)], band=[(10.2, .2, (.20, .20, .20), .3)], door=[(.92, 6.9, 1.1, 2.4, (.40, .42, .42))]), seg(uw), P(base=(.95, GRA), win=[([.2, .8], 1.6, 2.5, 4.2, 2, 1), ([.5], .9, 3.0, 4.2, 1, 1), ([.2, .8], 1.6, 7.6, 9.2, 2, 1), ([.5], .9, 8.1, 9.2, 1, 1), ([.2, .5, .8], 1.5, .35, 1.1, 5, 1)], band=[(10.2, .2, (.20, .20, .20), .3)])], D=13.5, e=10.4, r=3.9, wall=BR, roof=TILE)
    f = h.face((294.0, -227.8), c0); ZS = (.24, .25, .26); x = .92 * f.L; f.box(x - 1.5, x + 1.6, 6.6, 6.85, ZS, 1.9)
    for i in range(17): z = 6.5 - i * .24; f.box(x - 1.5 - (i + 1) * .3, x - 1.5 - i * .3, z - .06, z, ZS, 1.8, .6)
    f.box(x - 9.0, x - 6.6, 2.2, 2.42, ZS, 1.9, .4)
    for i in range(9): z = 2.1 - i * .24; f.box(x - 6.6 + i * .3, x - 6.6 + (i + 1) * .3, z - .06, z, ZS, 1.8, .6)
    for s in (x - 1.3, x + 1.4, x - 8.8, x - 6.8): f.box(s - .06, s + .06, 0, 6.6 if s > x - 2 else 2.2, ZS, 1.85, 1.72)
    railing(h, f.p(x - 1.5, 0, 1.9)[:2], f.p(x + 1.6, 0, 1.9)[:2], 6.85, 7.9, ZS, .4); h.parts += [Polygon([f.p(x - 9, 0, 0)[:2], f.p(x + 1.6, 0, 0)[:2], f.p(x + 1.6, 0, 1.9)[:2], f.p(x - 9, 0, 1.9)[:2]]).buffer(.01)]
    f.label(x - 1.2, 7.3, 2.2, .8, 1.96, 'LOOP', '#ffffff', '#5fb531'); f.label(x - 8.6, 5.9, 2.8, .8, .1, 'LOOP', '#ffffff', '#5fb531'); g = h.face(c0, c1); g.label(2.0, 7.0, 1.7, 1.0, .12, 'LOOP', '#ffffff', '#5fb531'); add(h, ('LOOP Fitness', 'fritid', 'fitness_centre', f.p(x - 3, 0, 3)[:2]))
    # ================================================================ south-west side, from Lilletorv
    # ---- the concrete office building on the corner of Raadhusstraede
    CC, FI, PN = (.40, .385, .355), (.13, .12, .11), (.075, .19, .26); s1 = 35.0
    h = house('Deichmann', [F(s1, -1), (140.8, -164.0), (132.5, -174.0)], [P(cap=CC), P(cap=CC)], kind='flat', D=12.5, e=11.4, wall=CC); f, g = h.face(F(s1, -1), (140.8, -164.0)), h.face((140.8, -164.0), (132.5, -174.0)); ST2 = (.56, .50, .40)
    g.rect(0, g.L * .64, 3.7, 11.3, ST2, .04)
    for z in (4.9, 6.1, 7.3, 8.5, 9.7): g.rect(0, g.L * .64, z, z + .025, (.42, .37, .29), .045)
    for w, x0, x1 in ((f, .7, f.L - .7), (g, g.L * .64 + .2, g.L - .2)):
        n = max(1, round((x1 - x0) / 1.5)); p = (x1 - x0) / n
        for i in range(n):
            a, b = x0 + i * p + .13, x0 + (i + 1) * p - .13
            for z in (4.4, 7.85): w.rect(a, b, z, z + .85, PN, .04); w.window((a + b) / 2, z + .92, z + 2.75, b - a, 1, 1, (.50, .52, .53), .05, .06)
        for i in range(n + 1): w.box(x0 + i * p - .09, x0 + i * p + .09, 4.1, 11.0, FI, .3)
    sh = dict(fr=(.38, .39, .40), base=.2, top=3.0, pane=2.3); sg = dict(sh, fas=(.24, .25, .26)); L = f.L
    shop(h, f, .8, L * .36, 'neutral', None, door=.5, **sg); shop(h, f, L * .37, L * .72, 'neutral', None, door=.5, **sg); shop(h, f, L * .73, L - 1.4, 'sko', None, door=None, **sg); shop(h, g, .5, g.L - .5, 'sko', 'DEICHMANN', door=.62, fg='#0c7a3c', tw=4.2, **dict(sh, fas=(.46, .44, .40)))
    g.poly([(g.L * .2 + .85 * math.cos(t), 9.7 + .85 * math.sin(t)) for t in [math.pi * i / 12 for i in range(24)]], (.03, .03, .03), .1); g.poly([(g.L * .2 + .78 * math.cos(t), 9.7 + .78 * math.sin(t)) for t in [math.pi * i / 12 for i in range(24)]], WHITE, .12); g.rect(g.L * .2 - .03, g.L * .2 + .03, 9.7, 10.3, BLACK, .14); g.rect(g.L * .2, g.L * .2 + .42, 9.67, 9.73, BLACK, .14)
    t_ = [f.p(3, 0, -3.2)[:2], f.p(L - 3, 0, -3.2)[:2], f.p(L - 3, 0, -9.5)[:2], f.p(3, 0, -9.5)[:2]]; h.block(t_, 11.2, 13.6, (.20, .20, .205), (.13, .13, .135)); railing(h, f.p(.2, 0, -.2)[:2], f.p(L - .2, 0, -.2)[:2], 11.5, 12.4, (.45, .46, .46), 1.2); add(h, ('Deichmann', 'butik', 'shoes', g.p(6, 0, 2)[:2]))
    # ---- white house with five rounded dormers
    h = hh(35.0, 49.2, 'hvidt hus i Nygade', P(win=[([.13, .31, .5, .69, .87], 1.15, 3.95, 5.35, 1, 1)], dorm=[([.13, .31, .5, .69, .87], 1.3, 1.55, 'seg', W, P(t=.35))], band=[(6.5, .2, LGREY)], door=[(.05, .05, 1.0, 2.5, (.10, .10, .10))], shop=[(.12, .97, *T('neutral', None, fr=(.33, .34, .34), base=.45, top=2.6, door=.35, pane=2.6, awn=(.55, .56, .55)))]), D=9.5, e=6.8, r=3.4, wall=(.60, .61, .63), roof=TILE); add(h)
    # ---- ochre house with pilasters, arched shop windows and a gateway
    s0, s1 = 49.2, 64.1; L = s1 - s0; u = lambda s: (s1 - s) / L; Y8, BRN = (.62, .40, .13), (.13, .045, .035); xs = [.075, .24, .395, .555, .72, .885]
    h = hh(s0, s1, 'Clubtan', P(port=[(.79, .945, 2.75)], portarch=1, portc=Y8, win=[(xs, 1.15, 3.95, 5.45, 3, 4, P(s='seg', c=Y8, f=BRN))], band=[(3.45, .16, Y8, .1), (6.35, .35, Y8, .25)], pil=[([.0, .157, .318, .475, .637, .80, .972], .42, 3.65, 6.3, (.66, .44, .16))], dorm=[(5, 1.45, 1.5, 'flat', BRN, P(t=.4, nx=2))], base=(.35, BLACK)), D=8.6, e=6.7, r=3.6, wall=Y8, roof=TILEB); f = front(h, -1, s0, s1)
    for x in (.12, .36, .61): archshop(h, f, x * L, .35, 2.15, 2.7, 'neutral', W)
    f.label(.36 * L, 3.13, 2.6, .42, .08, 'CLUBTAN', '#2a1c12'); add(h, poi('Clubtan', 'butik', 'beauty', 58, -1))
    # ---- nos. 10-12: grey-violet plaster, white gable towards the car park
    s0, s1 = 64.1, 79.3; L = s1 - s0; GV, OR = (.31, .29, .28), (.36, .17, .09); dk = P(f=(.05, .05, .052), c=GV); gx = [.165, .275, .496, .606, .83]
    h = hh(s0, s1, 'Nygade 10-12', P(win=[([.055, .165, .27, .37, .48, .61, .745, .865], 1.0, 4.0, 5.45, 2, 3, P(c=GV)), ([.965], .5, 4.1, 5.2, 1, 2, P(c=GV)), (gx, 1.15, .6, 2.75, 1, 1, dk)], band=[(3.5, .14, OR, .08), (5.95, .12, OR, .08), (6.4, .28, OR, .22)], area=[(0, 1, z, z + .025, (.20, .19, .185)) for z in (.95, 1.45, 1.95, 2.45)], door=[(.05, .1, 1.05, 2.75, (.075, .035, .02)), (.385, .1, 1.05, 2.6, (.62, .62, .60)), (.72, .1, 1.1, 2.6, (.03, .03, .032))], base=(.4, (.15, .15, .15)), dorm=[([.165, .41, .72], 1.55, 1.45, 'flat', W, P(t=.45, nx=3))], text=[(.27, 3.12, 1.9, .4, .06, 'ANOME', '#2a2826'), (.86, 3.12, 2.4, .32, .06, 'FRISØR SAMSON', '#2a2826')]), D=10.5, e=6.7, r=4.4, wall=GV, roof=TILE, side=(.50, .49, .46))
    add(h, poi('Anome.dk', 'butik', 'shop', 75, -1), poi('Frisør Samson', 'butik', 'hairdresser', 66, -1), poi('Ad Libitum', 'kontor', 'office', 72, -1))
    # ---- brick block with rounded zinc dormers
    s0, s1 = 153.6, 182.5; L = s1 - s0; u = lambda s: (s1 - s) / L; BK, BD, GW = B(.27, .085, .05), (.33, .32, .31), (.52, .52, .51); gw = P(f=GW, c=(.20, .06, .035)); zn = (.24, .27, .30)
    h = hh(s0, s1, 'Nygade 26-32', P(win=[([u(x) for x in (180.5, 174.8, 171.8, 165.2, 162.0, 156.3)], 1.75, .5, 2.4, 1, 3, P(s='seg', f=GW, c=(.20, .06, .035))), ([u(x) for x in (179.0, 173.4, 166.4, 160.8, 158.6)], .95, 3.3, 5.5, 1, 2, gw), ([u(x) for x in (181.1, 171.3, 168.6, 154.8)], 1.05, 4.05, 5.45, 1, 2, gw), ([u(x) for x in (177.1, 175.3, 164.7, 162.7, 156.7)], .75, 3.4, 4.25, 1, 2, gw), ([u(x) for x in (177.1, 175.3, 164.7, 162.7, 156.7)], .7, 5.95, 6.75, 1, 2, P(f=GW, c=BD))], area=[(0, 1, 5.8, 7.0, BD)], band=[(6.95, .12, (.10, .10, .105), .25)], dorm=[([u(x) for x in (181.1, 179.0, 173.4, 171.3, 168.6, 166.4, 160.8, 158.6, 154.9)], 1.45, 1.5, 'seg', zn, P(t=.12, nx=1, cheek=zn, rc=zn))], pil=[([u(176.2), u(163.7)], .12, .2, 7.0, (.14, .16, .19))]), D=9.4, e=7.1, r=3.9, wall=BK, roof=TILE); f = front(h, -1, s0, s1)
    for x in (177.8, 168.3, 159.2): c = s1 - x; f.rect(c - .95, c + .95, 0, 2.55, GW, .05); f.poly([(c + .95 * math.cos(t), 2.5 + .35 * math.sin(t)) for t in [math.pi * i / 8 for i in range(9)]], GLASS, .045); [f.rect(a, b, .1, 2.45, GLASS, .07) for a, b in ((c - .87, c - .6), (c - .45, c + .45), (c + .6, c + .87))]
    add(h)
    # ---- dental technician
    s0, s1 = 182.5, 191.6; BGR = (.10, .115, .135)
    h = hh(s0, s1, 'tandteknikeren', P(area=[(0, 1, 2.75, 3.25, BGR), (0, 1, 3.25, 3.75, (.03, .03, .032))], shop=[(.16, .52, *T('neutral', None, fr=BGR, base=.35, top=2.6, door=None, pane=9)), (.62, .95, *T('neutral', None, fr=BGR, base=.35, top=2.6, door=None, pane=9))], door=[(.07, .1, 1.0, 2.2, (.07, .08, .095)), (.57, .1, .8, 2.3, (.05, .05, .055))], dorm=[([.55], 1.5, 1.5, 'tri', (.52, .51, .49), P(t=1.3, nx=1))]), D=8.5, e=3.8, r=4.0, wall=(.05, .055, .062), roof=TILEB); f = front(h, -1, s0, s1)
    for m in (.34, .785): f.rect(m * f.L - 1.2, m * f.L + 1.2, .8, 1.75, (.44, .48, .48), .095); f.label(m * f.L, 1.45, 2.1, .3, .11, 'Aut. klinisk tandtekniker', '#4a5558'); f.label(m * f.L, 1.12, 1.4, .26, .11, 'Dental laboratorium', '#4a5558')
    f.box(-.02, f.L + .02, 3.25, 3.75, (.03, .03, .032), .45); add(h, poi('Aut. klinisk tandtekniker', 'kontor', 'dental_technician', 187, -1))
    # ---- the yellow corner house and its wing along Voldgade
    s0, s1 = 191.6, 203.2; OG_ = (.66, .42, .13); GN = (.035, .05, .045); gn = P(f=GN, c=(.10, .11, .11)); c = F(s1, -1); vd = (-.481, -.877); at = lambda t: (c[0] + vd[0] * t, c[1] + vd[1] * t)
    h = hh(s0, s1, 'gult hjørnehus', P(win=[([.125, .32, .515, .705, .895], 1.15, 1.15, 3.15, 2, 3, gn)], base=(.5, BLACK), band=[(3.75, .22, (.62, .36, .09), .12)], dorm=[([.42, .74], 1.4, 1.5, 'tri', (.09, .10, .105), P(t=.9, nx=3, cheek=(.09, .10, .105)))]), D=8.6, e=4.0, r=4.1, wall=OG_, roof=TILE, side=OG_); f = h.face(at(8.6), at(0))
    # Voldgade does not meet Nygade at a right angle: the gable stands along Voldgade, a wedge outside the square house
    gb = h.face(F(s1, -1), F(s0, -1)).p(0, 0, -8.6)[:2]; gm = ((c[0] + gb[0]) / 2, (c[1] + gb[1]) / 2, 8.1); vm = (*at(4.3), 8.1); f.poly([(0, 0), (8.6, 0), (8.6, 4.0), (4.3, 8.1), (0, 4.0)], OG_, .01); h.slope([(*c, 4.0), vm, gm, gm], TILE); h.slope([(*gb, 4.0), gm, vm, (*at(8.6), 4.0)], TILE); w = h.face(gb, at(8.6)); w.rect(0, w.L, 0, 4.0, OG_); h.parts = h.parts + [Polygon([c, gb, at(8.6)]).buffer(.01)]
    f.window(4.3, 5.3, 6.4, .95, 3, 2, GN, .07, .05); f.rect(0, f.L, 0, .5, BLACK, .03); f.label(7.6, 3.5, 1.1, .26, .05, 'Voldgade', '#ffffff', '#1d3f8e'); add(h)
    h = house('gul fløj i Voldgade', [at(26.5), at(8.65)], [P(base=(.5, BLACK), door=[(.62, .1, 1.7, 2.7, GN)], cap=(.40, .16, .09))], kind='flat', D=5.5, e=5.2, wall=OG_); add(h)
    return H

# ------------------------------------------------------------------ Raadhusstraede
def raadhusstraede():
    """Raadhusstraede from Lilletorv to the church, with the corner of Store Kirkestraede. Street View August 2018 (nothing newer exists in the street), checked against a customer photo of the Thai restaurant from July 2025 and the aerial picture and shop
    names on Google Maps in December 2026. Guessed: backs, the courtyard, the empty shops in the low concrete wing"""
    H = []; add = lambda h, *p: (h.pois.extend(p), H.append(h), h)[2]; W = (.70, .70, .68)
    # ---- no. 4: yellow plaster, hairdresser
    Y = (.62, .47, .25); a, b = (112.75, -175.7), (116.7, -166.1); sp = dict(f=W, c=(.60, .57, .50)); six = [.105, .26, .415, .57, .725, .88]
    h = house('Rådhusstræde 4', [a, b], [P(win=[(six, .95, 3.85, 5.35, 2, 3, P(s='sur', **sp)), (six[:3] + six[4:], 1.15, .45, 2.5, 2, 2, P(f=(.10, .11, .13), c=(.55, .55, .53)))], door=[(six[3], .08, 1.15, 2.4, (.05, .045, .045))], band=[(3.45, .12, (.62, .58, .50), .06), (2.72, .07, (.34, .37, .42), .22), (5.7, .25, (.62, .55, .42), .2)], base=(.32, (.13, .12, .12)), dorm=[([.79], 1.35, 1.45, 'tri', W, P(t=.35))], text=[(.57, 3.08, 4.4, .42, .07, 'Kicki Merkel · Grøn Frisørsalon', '#26402b')])], D=9, e=5.9, r=3.1, wall=Y, roof=TILE)
    f = h.face(a, b)
    for x in (.18, .34, .49, .65, .80): f.box(x * f.L - .1, x * f.L + .1, 1.85, 2.1, W, .14)
    h.trees = [(119.0, -168.6, .42)]; add(h, ('Kicki Merkel - Grøn Frisørsalon', 'butik', 'hairdresser', f.p(.57 * f.L, 0, 2)[:2]))
    # ---- red brick corner building round a courtyard, with a gateway from Store Kirkestraede
    RB, FR = B(.27, .085, .055), (.62, .63, .64); w2 = P(f=FR, c=(.12, .05, .04)); A = [(90.1, -198.2), (101.0, -201.9), (103.5, -200.8), (112.25, -177.2)]; L = math.dist(A[2], A[3]); u = lambda s: 1 - (s - 10.9) / L; LS = math.dist(A[0], A[1]); v = lambda s: 1 - s / LS
    up = [u(s) for s in (12.6, 15.7, 18.8, 21.9, 29.3, 31.8, 34.2)]; big, sm = up[:4], up[4:]
    h = house('Rette Kurs', A, [
        P(win=[([v(2.9), v(5.8)], 2.0, 4.6, 6.05, 2, 1, w2), ([v(2.9), v(5.8)], 2.0, 1.35, 2.85, 2, 1, w2), ([v(2.9), v(5.8)], 1.6, .12, .5, 4, 1, P(f=(.05, .05, .05), c=(.10, .10, .10)))], port=[(v(11.4), v(7.5), 3.05)], portc=RB, area=[(v(11.2), v(7.7), 4.6, 6.1, (.04, .045, .05))]),
        P(win=[([.5], .95, 4.6, 6.05, 1, 1, w2), ([.5], .95, 1.35, 2.85, 1, 1, w2)]),
        P(win=[(big, 2.25, 4.65, 6.15, 2, 1, w2), (sm, 1.75, 4.65, 6.1, 2, 1, w2), (big, 2.1, 1.15, 3.35, 2, 2, w2), (sm, 1.75, 1.15, 3.0, 2, 2, w2)], pil=[([u(11.1)], .12, .2, 6.9, (.06, .06, .065))])], D=7, e=7.0, r=2.6, wall=RB, roof=(.10, .095, .095))
    f = h.face(A[2], A[3]); m = u(25.6) * L; WG = (.66, .67, .69); T3 = [(m - 1.75, 0), (m + 1.75, 0), (m + 1.75, 7.3), (m, 9.1), (m - 1.75, 7.3)]
    f.box(m - 1.75, m + 1.75, 0, 7.3, WG, .4); spids(_eaves(h, 7.0), h.face(f.p(0, 0, .4)[:2], f.p(L, 0, .4)[:2]), m - 1.75, m + 1.75, 7.3, 1.8, 4.5, WG, (.55, .56, .58), None, .02); f.poly([(m - 1.0, 5.0), (m + 1.0, 5.0), (m + 1.0, 7.1), (m, 8.15), (m - 1.0, 7.1)], GLASS, .43)
    for x in (m - .35, m + .35): f.rect(x - .04, x + .04, 5.0, 7.5, WG, .45)
    f.rect(m - 1.0, m + 1.0, 5.9, 5.98, WG, .45); f.window(m, 3.35, 4.6, 2.0, 2, 1, WG, .07, .45); f.rect(m - 1.0, m + 1.0, 0, 2.7, GLASS, .43); f.rect(m - .04, m + .04, 0, 2.7, WG, .45); f.rect(m - 1.0, m + 1.0, 2.15, 2.22, WG, .45); f.label(m, 2.95, 1.7, .26, .45, 'Rette Kurs', '#2a2c30')
    g = h.face(A[0], A[1]); x0, x1 = LS - 11.3, LS - 7.4; [g.rect(x0 + .15 + i * 1.22, x0 + 1.25 + i * 1.22, 4.75, 6.0, GLASS, .05) for i in range(3)]; g.box(x0, x1, 3.75, 3.95, (.05, .05, .055), 1.1); g.box(x0, x1, 3.95, 4.85, (.045, .045, .05), 1.12, 1.04); g.label(LS - .9, 3.3, 1.5, .24, .05, 'Store Kirkestræde', '#ffffff', '#1d3f8e')
    h.trees = [(111.4, -186.8, .42), (106.6, -198.6, .5)]; add(h, ('Rette Kurs', 'kultur', 'education', f.p(m, 0, 2)[:2]))
    # ---- nos. 7-11: the low concrete wing, shops under a long canopy
    CC, ST, BP, DK, WE = (.40, .39, .36), (.46, .44, .39), (.10, .32, .50), (.035, .036, .04), (.62, .62, .60); a, b, z = (128.2, -172.4), (118.8, -197.4), (132.5, -174.0)
    h = house('Rådhusstræde 7', [z, a, b], [P(cap=CC), P(cap=CC)], kind='flat', D=10.4, e=7.15, wall=CC, side=ST); f, n = h.face(a, b), h.face(z, a); L = f.L; n.rect(0, n.L, 0, 7.0, (.38, .385, .39), .02); n.box(.6, 1.7, 0, 2.3, (.12, .13, .14), .03)
    for k in range(1, 7): n.rect(0, n.L, k, k + .025, (.25, .25, .26), .025)
    for k in range(1, 4): n.rect(k * n.L / 4, k * n.L / 4 + .025, 0, 7, (.25, .25, .26), .025)
    p = L / 9
    for i in range(9):
        x0, x1 = i * p + .17, (i + 1) * p - .17; m = (x0 + x1) / 2
        if i in (1, 5): f.window(m, 4.3, 6.6, x1 - x0, 4, 1, WE, .08, .05); railing(h, f.p(x0 + .55, 0, .16)[:2], f.p(x1 - .55, 0, .16)[:2], 4.35, 5.35, (.5, .51, .52), .14)
        else: f.rect(x0, x1, 4.3, 5.2, BP, .04); f.window(m, 5.2, 6.6, x1 - x0, 2, 1, WE, .08, .05); f.rect(m - .04, m + .04, 4.3, 5.2, WE, .06)
    for i in range(10): x = min(max(i * p, .15), L - .15); f.box(x - .15, x + .15, 4.0, 6.95, CC, .38)
    f.box(0, L, 3.05, 3.95, DK, .9); f.box(0, L, 2.72, 3.05, (.60, .59, .56), 1.25)
    sf = dict(fr=(.36, .37, .38), base=.65, top=2.62, fas=DK, pane=2.4); q = lambda i, k=0: i * p + k
    shop(h, f, .15, q(3, -.5), 'restaurant', None, door=.12, **sf); f.rect(q(3, -.5), q(3, .8), 0, 2.65, (.03, .03, .032), .03); shop(h, f, q(3, .8), q(6, -.6), 'frisor', None, door=.85, **sf); shop(h, f, q(6, -.5), q(8, -.2), 'neutral', None, door=.12, **sf); shop(h, f, q(8, -.1), L - .15, 'neutral', None, door=.25, **sf)
    f.label(q(1.75), 3.52, 3.3, .5, .92, 'BANG RACHAN', '#f4f4f2'); f.label(q(2.75), 3.42, 1.7, .22, .92, 'THAILANSK KØKKEN', '#f4f4f2'); f.label(q(4.3), 3.48, 2.6, .3, .92, 'HERSKOV & JENSEN', '#e8e8e4')
    c = q(.55); ring = lambda r, t0, t1, col, o: f.poly([(c + r * math.cos(t0 + (t1 - t0) * i / 12), 3.85 + 1.2 * r * math.sin(t0 + (t1 - t0) * i / 12)) for i in range(13)], col, o); ring(.86, 0, 2 * math.pi - .01, W, .95); ring(.8, math.pi / 2, 3 * math.pi / 2, (.04, .05, .10), .97); ring(.8, -math.pi / 2, math.pi / 2, (.55, .035, .05), .97); f.label(c, 3.82, 1.1, .3, .99, 'BANG RACHAN', '#ffffff')
    s = h.face(b, (b[0] + 10.4 * .936, b[1] - 10.4 * .352))
    for k in range(1, 9): s.rect(0, s.L, k * .8, k * .8 + .025, (.30, .28, .25), .02)
    for k in range(1, 9): s.rect(k * s.L / 9, k * s.L / 9 + .02, 0, 7.1, (.32, .30, .27), .02)
    s.label(3.0, .95, .45, .45, .04, 'P', '#ffffff', '#1d4f9e'); h.parts = h.parts + []
    add(h, ('Bang Rachan', 'mad', 'restaurant', f.p(q(1.5), 0, 3)[:2]), ('Herskov & Jensen', 'butik', 'beauty', f.p(q(4.3), 0, 3)[:2]))
    # ---- low brick wall beside the way in to the car park
    h = Hus('mur Rådhusstræde'); bar(h, (120.6, -203.9), (136.5, -209.3), .3, 1.0, B(.42, .16, .09), (.14, .14, .14)); bar(h, (120.3, -203.8), (120.6, -203.9), .34, 1.05, W, W); h.foot = h.parts[0]; add(h)
    return H
def _eaves(h, e): h.e = e; return h

def storekirkestraede():
    """Store Kirkestraede from Langgade to the church. Street View by Google September 2019 (nothing newer in the street itself), checked against the view in from Langgade September 2025, a photo up the street from August 2023, and the
    aerial picture and shop names on Google Maps in December 2026. Frisegade side of Ritmestergaarden: photo from 2018. Guessed: backs, the west end of Ritmestergaarden's timbered front, and the shops that have closed since 2019 (shown empty)"""
    H = []; add = lambda h, *p: (h.pois.extend(p), H.append(h), h)[2]; W = (.70, .70, .68); LW_ = (.60, .60, .59)
    NL = LineString([(6.2, -188.7), (14.6, -188.1), (38.5, -188.1), (52.9, -189.6)]); SL = LineString([(18.2, -192.0), (46.7, -194.2), (61.2, -197.0)])
    def at(l, x):
        for a, b in zip(l.coords, l.coords[1:]):
            if a[0] - .01 <= x <= b[0] + .01: return (x, a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]))
    def n_(x0, x1, name, seg, **kw): h = house(name, [at(NL, x0), at(NL, x1)], [seg], **kw); return h, h.face(at(NL, x0), at(NL, x1)), (lambda x: (x - x0) / (x1 - x0))
    def s_(x0, x1, name, seg, **kw): h = house(name, [at(SL, x1), at(SL, x0)], [seg], **kw); return h, h.face(at(SL, x1), at(SL, x0)), (lambda x: (x1 - x) / (x1 - x0))
    U = lambda x0, x1: (lambda x: (x - x0) / (x1 - x0)); V = lambda x0, x1: (lambda x: (x1 - x) / (x1 - x0)); m_ = lambda *q: sum(q) / len(q)
    # ================================================================ north side, west to east
    # ---- no. 1A-B: the rest of the red corner building, with plain windows upstairs and a green double door
    rc, pw, pr = B(.40, .14, .085), (.62, .59, .55), (.36, .10, .065); u = U(6.2, 14.6); ck = dict(fr=(.10, .075, .05), base=.45, top=2.9, pane=2.6, fas=pw, basec=(.50, .49, .47), door=None)
    h, f, _ = n_(6.2, 14.6, 'Store Kirkestræde 1A-B', P(win=[([u(7.9), u(10.4), u(12.9)], 1.15, 4.6, 6.2, 2, 2, P(f=W, c=(.34, .10, .06)))], band=[(3.05, .1, (.10, .16, .13), .3), (3.15, .95, pw, .12), (4.1, .16, B(.28, .08, .05), .16), (7.0, .3, B(.30, .09, .055), .22)], pil=[([u(6.55), u(9.4), u(12.35), u(14.3)], .6, 0, 3.05, pr)], shop=[(u(6.9), u(9.1), *T('kultur', None, **ck)), (u(9.7), u(12.05), *T('kultur', None, **ck))], area=[(u(12.6), u(14.05), 0, 2.95, (.025, .05, .04))]), D=8, e=7.3, r=2.6, wall=rc, roof=SLATE)
    f.rect(f.L * u(12.68), f.L * u(13.97), 2.2, 2.85, GLASS, .05); f.rect(f.L * u(13.31), f.L * u(13.34), 0, 2.15, BLACK, .05); f.label(f.L * u(13.32), 2.5, .7, .36, .07, '1 A&B', '#e8e8e4'); add(h)
    # ---- no. 1: low white house, gallery, with the green gate it shares with no. 3
    x0, x1 = 14.6, 23.0; u = U(x0, x1); GD, GW, OLV = (.24, .25, .26), (.62, .62, .61), (.075, .10, .055)
    h, f, _ = n_(x0, x1, 'Store Kirkestræde 1', P(shop=[(u(a), u(b), *T('kultur', None, fr=LW_, base=.4, top=2.4, door=None, pane=2.2)) for a, b in ((15.9, 17.2), (18.5, 19.8))], band=[(3.15, .16, GW, .2), (2.5, .5, GW, .05)], dorm=[([u(18.1)], 4.6, 1.45, 'flat', (.40, .42, .44), P(nx=7, t=1.0, cheek=GD, cap=GD))]), D=8.5, e=3.3, r=4.3, wall=GW, roof=TILE)
    f.rect(f.L * u(21.15), f.L * u(21.95), 0, 2.4, OLV, .04); f.rect(f.L * u(21.28), f.L * u(21.82), .3, 2.25, GLASS, .06); a, b = f.L * u(22.0), f.L; f.rect(a, b, 0, 2.4, (.055, .085, .035), .04)
    m = f.L * u(18.1); f.rect(m - 2.3, m + 2.3, 4.35, 5.75, (.40, .42, .44), -.93); [f.window(m + d, 4.6, 5.65, 1.15, 2, 1, W, .07, -.9) for d in (-1.3, 1.3)]
    x = f.L * u(17.85); q = [(f.L * u(15.5), .1), (f.L * u(20.3), .1)]; h.quad([f.p(q[0][0], 2.45, .75), f.p(q[1][0], 2.45, .75), f.p(q[1][0], 2.85, .1), f.p(q[0][0], 2.85, .1)], (.50, .50, .47)); h.quad([f.p(q[1][0], 2.45, .75), f.p(q[0][0], 2.45, .75), f.p(q[0][0], 2.85, .1), f.p(q[1][0], 2.85, .1)], (.35, .35, .33))
    f.label(f.L * u(16.5), 1.95, .95, .22, .13, 'GALLERI', '#e8e8e4'); f.label(f.L * u(20.5), 1.5, .62, .7, .04, 'KUNST\nGALLERI', '#e6c9b0', '#7a2416'); f.label(f.L * u(21.0), 2.2, .2, .2, .04, '1', '#ffffff', '#1d3f8e'); add(h, ('Galleri Peter Pitsch', 'butik', 'kultur', f.p(f.L * u(18), 0, 3)[:2]))
    # ---- no. 3: glazed orange brick, jeweller
    x0, x1 = 23.0, 28.8; u = U(x0, x1); OB, DB = B(.50, .19, .045), (.035, .028, .025); sf = dict(fr=(.045, .04, .038), base=.4, top=2.45, door=None, pane=1.6)
    h, f, _ = n_(x0, x1, 'Store Kirkestræde 3', P(area=[(u(23.0), u(23.25), 0, 2.4, (.055, .085, .035)), (u(23.7), u(24.75), 0, 2.4, DB), (0, u(24.95), 2.4, 3.1, GW)], shop=[(u(25.05), u(26.45), *T('smykker', None, **sf)), (u(26.95), u(28.35), *T('smykker', None, **sf))], band=[(3.1, .14, GW, .18), (2.82, .16, (.10, .08, .07), .3)]), D=8.5, e=3.3, r=3.8, wall=OB, roof=TILE)
    f.rect(f.L * u(23.82), f.L * u(24.63), .3, 2.25, GLASS, .05); f.box(f.L * u(24.75) - .025, f.L * u(24.75) + .025, 2.75, 2.8, BLACK, .95); g = h.face(f.p(f.L * u(24.72), 0, .3)[:2], f.p(f.L * u(24.72), 0, 1.05)[:2]); g2 = h.face(f.p(f.L * u(24.78), 0, 1.05)[:2], f.p(f.L * u(24.78), 0, .3)[:2])
    for k in (g, g2): k.poly([(k.L / 2 + .4 * math.cos(t), 2.42 + .29 * math.sin(t)) for t in [math.pi * i / 8 for i in range(16)]], (.03, .03, .03), .01); k.label(k.L / 2, 2.44, .6, .16, .03, 'Holmsgaard', '#c9a45a')
    add(h, ('Holmsgaard Smykker', 'butik', 'jewelry', f.p(f.L * u(26), 0, 3)[:2]))
    # ---- no. 5: red brick over pale stone slabs, two awnings, a gated passage
    x0, x1 = 28.8, 39.1; u = U(x0, x1); RB, ST, AW = B(.36, .115, .065), (.52, .47, .39), (.58, .56, .50); sg = (.42, .43, .42); sf = dict(fr=(.56, .55, .52), base=.42, top=2.9, awn=AW, pane=1.9)
    h, f, _ = n_(x0, x1, 'Store Kirkestræde 5', P(gf=(4.05, ST), win=[([u(31.0), u(34.15), u(37.2)], 1.75, 4.55, 6.15, 3, 2, P(s='sur', c=sg, f=W))], band=[(4.05, .2, sg, .16), (6.85, .4, (.16, .165, .17), .25)], shop=[(u(29.5), u(32.4), *T('neutral', None, **sf, door=.98)), (u(33.1), u(35.8), *T('neutral', None, **sf, door=None))], area=[(u(36.6), u(38.1), 0, 2.95, (.035, .035, .036))], dorm=[([u(31.4), u(36.3)], 1.5, 1.4, 'flat', W, P(nx=3))]), D=10, e=7.2, r=4.6, kind='mansard', wall=RB, roof=(.10, .095, .095), side=(.36, .17, .115))
    for i in range(10): x = f.L * u(36.62) + i * .165; f.box(x, x + .03, .1, 2.2 + .25 * math.sin(math.pi * i / 9), BLACK, .10, .06)
    f.box(f.L * u(36.6), f.L * u(38.1), .95, 1.0, BLACK, .10, .06); [f.rect(x * f.L / 7, x * f.L / 7 + .025, 3.05, 4.05, (.40, .36, .30), .03) for x in range(1, 7)]; f.label(f.L * u(37.35), 3.25, .22, .28, .04, '5', '#1c1c1c'); add(h)
    # ---- no. 7: pale grey house, the bandagist
    x0, x1 = 39.1, 47.5; u = U(x0, x1); PG = (.47, .49, .52); sf = dict(fr=(.55, .56, .57), base=.4, top=2.6, door=None, pane=2.9)
    h, f, _ = n_(x0, x1, 'Store Kirkestræde 7', P(win=[([.13, .315, .50, .685, .87], 1.05, 4.25, 5.75, 2, 2, P(f=W, c=PG))], band=[(3.3, .55, (.58, .59, .60), .1), (3.85, .1, (.60, .61, .62), .18), (6.3, .3, (.40, .42, .44), .24)], shop=[(u(39.8), u(42.5), *T('apotek', None, **sf)), (u(43.1), u(45.6), *T('apotek', None, **sf))], area=[(u(46.15), u(47.1), 0, 2.75, (.10, .105, .11))], dorm=[([.36, .66], 1.6, 1.4, 'flat', (.20, .215, .23), P(nx=2, cheek=(.18, .19, .2)))]), D=9.5, e=6.6, r=3.4, wall=PG, roof=(.13, .125, .125))
    f.box(f.L * u(39.5), f.L * u(46.0), 2.72, 2.86, (.52, .52, .51), .5)
    for a in (41.15, 44.35): f.label(f.L * u(a), 2.2, 2.0, .34, .14, 'Bandagist', '#2f5fae')
    for g in (h.face(f.p(f.L - .3, 0, .25)[:2], f.p(f.L - .3, 0, 1.15)[:2]), h.face(f.p(f.L - .24, 0, 1.15)[:2], f.p(f.L - .24, 0, .25)[:2])): g.poly([(.45 + .45 * math.cos(t), 3.15 + .3 * math.sin(t)) for t in [math.pi * i / 8 for i in range(16)]], (.72, .55, .06), .01); g.label(.45, 3.15, .72, .17, .03, 'BANDAGIST', '#2a2a28')
    # the strip down the middle of the street is painted blue, with small crowns (photo August 2023, seen again September 2025)
    ln = LineString([(-8.0, -190.7), (6, -190.2), (16, -190.0), (31, -190.6), (45.7, -191.5), (55, -193.1), (66.5, -196.2)]); st = [ln.interpolate(i * 1.5) for i in range(int(ln.length / 1.5) + 1)]; e0, e1 = ln.parallel_offset(1.35, 'left'), ln.parallel_offset(1.35, 'right')
    q_ = [(e0.interpolate(e0.project(p)).coords[0], e1.interpolate(e1.project(p)).coords[0]) for p in st]
    for i, ((a0, b0), (a1, b1)) in enumerate(zip(q_, q_[1:])):
        h.quad([(*b0, .035), (*b1, .035), (*a1, .035), (*a0, .035)], (.06, .118, .20) if i % 3 else (.055, .108, .185))
        if i % 2 == 0:
            c = st[i]; tx, ty = (st[i + 1].x - c.x) / 1.5, (st[i + 1].y - c.y) / 1.5; w_ = lambda u, v_: (c.x + tx * u - ty * v_, c.y + ty * u + tx * v_, .045)
            for v0, v1, v2 in ((-.17, -.17, -.06), (-.09, 0, .09), (.06, .17, .17)): h.quad([w_(0, v0), w_(.0, v2), w_(.2, v1 + .01), w_(.2, v1 - .01)][::-1], (.50, .47, .36))
    f.box(f.L - .3, f.L - .25, 3.45, 3.5, BLACK, 1.15); add(h, ('Din lokale bandagist - Bandagist Jan Nielsen', 'butik', 'medical_supply', f.p(f.L * .45, 0, 3)[:2]))
    # ---- no. 9: red ground floor, brick above; the restaurant has closed. Its long gable faces the passage to Hollands Gaard
    x0, x1 = 47.5, 52.9; u = U(x0, x1); RD, SB, SM, BD = (.23, .028, .022), B(.48, .20, .115), (.47, .17, .115), (.085, .03, .024); wh = (.62, .62, .60)
    h, f, _ = n_(x0, x1, 'Store Kirkestræde 9', P(gf=(4.0, RD), win=[([.20, .55, .885], 1.0, 4.5, 6.05, 1, 2, P(s='sur', c=wh, f=W)), ([.57], 1.35, .5, 2.5, 1, 1, P(s='sur', c=wh, f=BD))], band=[(4.0, .18, wh, .14), (6.55, .35, (.50, .47, .43), .22)], area=[(.06, .34, 0, 2.62, wh), (.75, 1.0, 0, 2.62, wh)], dorm=[([.5], 1.5, 1.4, 'flat', DARK, P(nx=2))]), D=11, e=6.9, r=3.4, wall=SB, roof=(.12, .11, .11), side=SM)
    for x, w in ((.20, 1.05), (.88, 1.0)): f.rect(x * f.L - w / 2, x * f.L + w / 2, .12, 2.5, BD, .045); f.window(x * f.L, 1.35 if x < .5 else 1.1, 2.3, w - .3, 2 if x < .5 else 1, 2 if x < .5 else 1, BD, .05, .05)
    trappe(h, f, .20 * f.L, 1.4, .22, 1, (.20, .19, .18)); g = h.face((52.9, -189.6), (54.05, -178.6)); g.poly([(0, 0), (g.L, 0), (g.L, 3.6), (3.4, 4.1), (0, 5.6)], RD, .02); g.rect(0, g.L, 0, .35, (.05, .05, .055), .03); [g.window(x, 1.4, 2.35, .7, 2, 2, W, .06, .03) for x in (7.0, 8.4)]; add(h)
    # ================================================================ Kirkepladsen: no. 13 to no. 19
    KL = LineString([(58.5, -190.3), (69.9, -192.6), (72.2, -193.3), (89.8, -199.2)]); k_ = lambda s: KL.interpolate(s).coords[0]; LK = KL.length
    # ---- no. 13: 1001 Nat, brick with yellow bands and panels, slate mansard, white shop floor
    s0, s1 = 0, 12.3; L = s1 - s0; YB, SF, OF = (.52, .39, .19), (.60, .60, .58), (.055, .06, .035); P0, P1, P2 = k_(0), (69.9, -192.6), k_(s1); u = lambda s: s / math.dist(P0, P1)
    h = house('Store Kirkestræde 13', [P0, k_(s1)], [P(gf=(3.55, SF), base=(.6, (.26, .26, .25)), win=[([.15, .385, .635, .875], 1.25, 4.75, 5.95, 1, 1, P(f=OF, c=YB))], band=[(3.4, .16, SF, .16), (4.55, .14, YB, .05), (6.55, .14, YB, .05), (7.35, .6, YB, .3)], shop=[(.08, .30, *T('kokken', None, fr=SF, base=.85, top=2.95, door=None, awn=(.62, .62, .61), pane=3)), (.33, .55, *T('kokken', None, fr=SF, base=.85, top=2.95, door=None, awn=(.62, .62, .61), pane=3)), (.71, .94, *T('kokken', None, fr=SF, base=.85, top=2.95, door=None, awn=(.20, .20, .21), pane=3))], area=[(.585, .665, 0, 2.7, (.03, .032, .036))], dorm=[([.14, .385, .63, .875], 1.15, 1.55, 'tri', (.045, .05, .035), P(cheek=(.06, .06, .06), rc=(.075, .08, .085)))])], D=10.2, e=7.9, r=3.9, kind='mansard', wall=B(.36, .12, .07), roof=(.085, .09, .095), side=(.50, .48, .47)); f = h.face(P0, k_(s1)); L = f.L
    for x in (.15, .385, .635, .875):
        x *= L; f.rect(x - .63, x + .63, 6.0, 6.6, YB, .05); f.poly([(x - .8, 6.6), (x + .8, 6.6), (x + .95, 7.05), (x - .95, 7.05)], (.50, .34, .16), .06)
    [f.box(i * L / 26, i * L / 26 + .16, 7.05, 7.4, YB, .22) for i in range(27) if i * L / 26 + .16 <= L]
    for x in (.19, .44, .825): f.label(x * L, 2.2, 2.0, .45, .14, '1001 Nat', '#a3221c', '#efece4'); f.rect(x * L - 1.15, x * L + 1.15, .92, 1.5, (.035, .11, .42), .12)
    for a, b in ((.06, .55), (.70, .96)):                # green sales racks in front of the windows
        q0, q1 = f.p(a * L, 0, .45)[:2], f.p(b * L, 0, .45)[:2]; q2, q3 = f.p(a * L, 0, 1.15)[:2], f.p(b * L, 0, 1.15)[:2]; railing(h, q2, q3, .55, .6, (.05, .24, .09), 1.2); railing(h, q0, q1, 1.0, 1.05, (.05, .24, .09), 1.2)
    g = h.face(h.foot.exterior.coords[0], P0) if 0 else h.face((60.5, -180.3), P0); g.rect(g.L - 3.6, g.L - .9, .8, 2.9, (.05, .055, .06), .05); g.rect(g.L - 3.5, g.L - 1.0, .9, 1.5, (.035, .11, .42), .06); g.label(g.L - 2.25, 2.5, 2.2, .5, .08, '1001 Nat', '#a3221c', '#efece4'); add(h, ('1001 Nat Frugt og Grønt', 'butik', 'supermarket', f.p(.45 * L, 0, 3)[:2]))
    # ---- nos. 15-19: one long brick house: Kirkens Genbrug, a rusticated gateway with blue doors, and the coffee bar Viva
    P0, P1 = k_(s1), (89.8, -199.2); L = math.dist(P0, P1); u = lambda s: (s - s1) / L; RB, GP, GB, BLU = B(.33, .125, .08), (.36, .37, .38), (.44, .43, .41), (.022, .035, .15); wn = P(s='seg', f=W, c=B(.30, .09, .055)); sh = dict(fr=(.21, .22, .23), base=.75, top=2.95, pane=3.2, basec=(.24, .15, .11))
    h = house('Store Kirkestræde 15-19', [P0, P1], [P(win=[([u(s) for s in (13.3, 15.1, 16.9, 19.0, 24.3, 26.6, 28.8, 31.2)], .98, 4.75, 6.2, 2, 2, wn), ([u(21.7)], 1.7, 4.75, 6.2, 3, 2, wn)], band=[(4.2, .22, (.42, .42, .42), .16), (4.95, .09, GP, .03), (5.75, .09, GP, .03), (6.75, .16, B(.26, .08, .05), .1), (7.05, .2, B(.26, .08, .05), .2)],
        gf=(4.2, (.58, .57, .55)), area=[(0, u(20.0), 0, 2.95, GP), (0, u(20.0), 0, .55, (.055, .055, .058)), (u(20.0), u(23.5), 0, 4.2, GB), (u(23.5), 1, 0, 4.2, (.29, .295, .31)), (u(23.5), 1, 0, .4, (.50, .50, .50))], shop=[(u(12.75), u(15.55), *T('genbrug', None, **sh, door=None)), (u(17.1), u(19.8), *T('genbrug', None, **sh, door=None)), (u(25.8), u(27.5), *T('cafe', None, fr=W, base=.75, top=3.0, door=None, pane=2.4)), (u(29.9), u(31.9), *T('cafe', None, fr=W, base=.75, top=3.0, door=None, pane=2.4))],
        dorm=[([u(14.3), u(20.9), u(27.6)], 1.3, 1.4, 'tri', W, P(t=.7, cheek=(.55, .55, .54)))])], D=10, e=7.2, r=4.2, wall=RB, roof=TILE); f = h.face(P0, P1); X = lambda s: s - s1
    f.rect(X(15.85), X(16.85), .35, 2.9, BLU, .06); f.rect(X(15.98), X(16.72), 1.05, 2.6, GLASS, .075); f.box(X(15.75), X(16.95), 0, .35, (.33, .32, .31), .75); f.box(X(15.75), X(16.95), 0, .18, (.33, .32, .31), 1.05); f.label(X(16.3), 3.55, 3.9, .52, .06, 'Kirkens genbrug', '#b3201c', '#eceae5')
    a, b = X(20.75), X(22.85); m = (a + b) / 2                             # the gateway: blocks of stone round a low arch
    f.poly([(a, 0), (b, 0), (b, 2.5)] + [(m + (b - a) / 2 * math.cos(t), 2.5 + .6 * math.sin(t)) for t in [math.pi * i / 10 for i in range(11)]], BLU, .05); f.rect(m - .02, m + .02, 0, 3.05, BLACK, .06)
    for z in [i * .42 for i in range(7)]:
        for x in (X(20.1), b + .06): f.box(x, x + .58, z + .03, z + .39, (.40, .40, .39) if int(z / .42) % 2 else (.34, .34, .335), .1)
    for i in range(7): t0, t1 = [math.pi * (i + e_) / 7 for e_ in (.04, .96)]; q = lambda r_, r2, t: (m + r_ * math.cos(t), 2.55 + r2 * math.sin(t)); f.poly([q(1.1, .66, t0), q(1.62, 1.3, t0), q(1.62, 1.3, t1), q(1.1, .66, t1)], (.38, .38, .37), .09)
    f.window(X(24.3), 1.3, 2.7, .8, 1, 2, W, .07, .06); f.rect(X(28.2), X(29.25), .45, 3.0, W, .05); f.rect(X(28.36), X(29.09), .7, 2.85, GLASS, .065); trappe(h, f, X(28.72), 1.5, .45, 3, (.42, .41, .40))
    f.label(X(26.65), 1.75, .95, .42, .15, 'Viva', '#f2efe8'); f.label(X(30.9), 1.75, .95, .42, .15, 'Viva', '#f2efe8'); f.label(X(28.72), 3.45, 1.3, .4, .06, 'Viva', '#22252a')
    c1, w1 = (.55, .47, .36), (.10, .10, .11)                                # cafe tables under two parasols
    for s, d in ((25.7, 2.2), (27.6, 2.9), (30.3, 2.3)):
        p = f.p(X(s), 0, d); T_ = h.face((p[0] - .35, p[1]), (p[0] + .35, p[1])); T_.box(0, .7, .70, .74, c1, .35, -.35); T_.box(.32, .38, 0, .70, w1, .03, -.03)
        for dx in (-.75, .75): k = h.face((p[0] + dx - .2, p[1]), (p[0] + dx + .2, p[1])); k.box(0, .4, .42, .46, c1, .2, -.2); k.box(0, .04, 0, .85, c1, .2, -.2) if dx < 0 else k.box(.36, .4, 0, .85, c1, .2, -.2)
    add(h, ('Kirkens Genbrug', 'butik', 'charity', f.p(X(16.3), 0, 3)[:2]), ('VIVA', 'mad', 'cafe', f.p(X(28.5), 0, 3)[:2]))
    # ================================================================ south side, west to east
    # ---- Ritmestergaarden: yellow half-timbering towards Store Kirkestraede, yellow plaster towards Langgade
    RY, TB, SW = (.70, .43, .16), (.022, .020, .018), (.64, .62, .56); A = [(15.6, -191.8), (-5.8, -192.75), (-5.4, -200.5), (-1.4, -217.8)]; La, Lb = math.dist(A[1], A[2]), math.dist(A[2], A[3]); gb = (.6, (.045, .045, .048)); gw = P(f=SW, c=RY); dg = (.03, .065, .045)
    h = house('Ritmestergården', A, [P(), P(base=gb, win=[([s / La for s in (1.9, 3.1, 4.3, 5.7)], .72, 4.35, 5.3, 2, 3, gw), ([5.75 / La], .95, 1.35, 2.75, 2, 3, gw)], area=[(2.25 / La, 3.0 / La, .3, 2.65, dg)]),
        P(base=gb, win=[([(s - La) / Lb for s in (9.4, 13.0, 15.7, 20.0, 22.8, 25.0)], .95, 4.35, 5.3, 4, 2, gw), ([(s - La) / Lb for s in (13.0, 15.7, 20.0, 24.2)], 1.15, 1.35, 3.2, 3, 4, gw)], area=[((8.85 - La) / Lb, (10.05 - La) / Lb, .3, 3.1, dg)])], D=8.6, e=5.6, r=4.9, wall=RY, roof=TILE)
    f = h.face(A[0], A[1]); L = f.L; bw = 1.945; X = lambda i: i * bw; J = .28; g = h.face(f.p(0, 0, J)[:2], f.p(X(8), 0, J)[:2])       # the upper floor stands out over the street
    g.rect(0, g.L, 2.75, 5.5, RY); h.quad([f.p(0, 2.75, 0), f.p(X(8), 2.75, 0), f.p(X(8), 2.75, J), f.p(0, 2.75, J)][::-1], TB)
    for x, (p, q) in ((0, ((0, 0), (0, J))), (X(8), ((X(8), J), (X(8), 0)))): e_ = h.face(f.p(p[0], 0, p[1])[:2], f.p(q[0], 0, q[1])[:2]); e_.rect(0, e_.L, 2.75, 5.5, TB)
    timbered(g, 0, g.L, [(2.75, .3), (3.95, .12), (5.35, .2)], [min(max(X(i), .1), g.L - .1) for i in range(9)] + [X(5.5)], [], TB, .03)
    for i in range(8):
        a, b = X(i) + .1, X(i + 1) - .1; m = (a + b) / 2
        for s, t in ((a + .08, m - .1), (b - .08, m + .1)): g.poly([(t - .07, 3.05), (t + .07, 3.05), (s + .07, 3.95), (s - .07, 3.95)], TB, .035)
        if i not in (2, 5): g.window(m, 4.15, 5.25, .95, 2, 3, SW, .055, .05)
        z = X(i); [f.box(z - .09 if z > .1 else 0, z + .09 if z > .1 else .18, z0, 2.75, TB, d_) for z0, d_ in ((0, .06), (2.2, .17), (2.5, .26))]
    f.rect(0, X(8), 0, .3, (.16, .155, .15), .05); f.box(0, X(1), .85, .98, TB, .05); f.box(X(2), X(3), .85, .98, TB, .05); a, b = X(1) + .15, X(2) - .15; f.rect(a, b, .15, 2.55, (.022, .035, .032), .05); [f.rect(m - .2, m + .2, .95, 1.95, (.42, .40, .40), .065) for m in ((a * .72 + b * .28), (a * .28 + b * .72))]; f.rect(a + .05, b - .05, 2.15, 2.5, GLASS, .065)
    for i in (3, 4, 5, 6, 7): shop(h, f, X(i) + .12, X(i + 1) - .12, 'bar' if i < 6 else 'neutral', None, fr=TB, base=.6, top=2.35, door=None, pane=2)
    for i, t in ((3, 'ØL OG VINSTUE'), (4, 'MARINESTUEN')): f.rect(X(i) + .2, X(i + 1) - .2, .68, 1.25, (.42, .37, .38), .10); f.label(X(i + .5), 1.38, 1.5, .2, .11, t, '#2a1d1c', '#a8595c')
    f.rect(X(8), L, 0, .5, (.045, .045, .048), .035); f.box(X(8) + .02, L, 2.8, 3.0, TB, .06); [f.window(x, 4.15, 5.2, .95, 2, 3, SW, .055, .05) for x in (X(9), X(10.2))]
    k = h.face(A[1], A[2]); [segshop(h, k, x, 1.05, .65, 2.3, .3, 'neutral', dg) for x in (1.2, 4.1)]; k.rect(2.36, 2.89, 1.0, 2.5, GLASS, .05); trappe(h, k, 2.63, 1.2, .3, 2, (.40, .38, .34)); k2 = h.face(A[2], A[3]); trappe(h, k2, 9.45 - La, 1.9, .3, 2, (.40, .39, .37)); k2.rect(8.95 - La, 9.95 - La, 2.45, 3.0, GLASS, .05)
    e_ = h.face((14.6, -200.4), A[0]); e_.poly([(0, 0), (e_.L, 0), (e_.L, 5.6), (e_.L / 2, 10.4), (0, 5.6)], RY, .015); timbered(e_, 0, e_.L, [(0, .3), (1.4, .14), (2.75, .25), (3.95, .14), (5.45, .2)], [.1, 1.9, 3.7, e_.L - 3.2, e_.L - 1.5, e_.L - .1], [], TB, .04); [e_.box(a, b, z, z + .14, TB, .06) for a, b, z in ((1.4, e_.L - 1.4, 6.9), (2.8, e_.L - 2.8, 8.3))]
    q = f.p(X(3), 0, -1.2)[:2]; r_ = h.face(f.p(X(3) - .55, 0, -.9)[:2], f.p(X(3) + .55, 0, -.9)[:2]); r_.rect(0, 1.1, 6.2, 7.3, (.05, .04, .035)); r_.poly([(-.1, 7.3), (1.2, 7.3), (.55, 8.1)], (.05, .04, .035)); [h.slope([r_.p(x_, 7.25, .2), r_.p(.55, 8.15, .2), r_.p(.55, 8.15, -2.0), r_.p(x_, 7.25, -2.0)], TILE) for x_ in (-.2, 1.3)]
    add(h, ("Mama's Marinestue", 'mad', 'bar', f.p(X(4.5), 0, 3)[:2]), ('Ritmestergården', 'kultur', 'historic', k.p(5, 0, 3)[:2]))
    # ---- no. 2: dark grey, boarded upstairs
    x0, x1 = 18.2, 24.9; v = V(x0, x1); DG, BG = (.12, .12, .135), (.15, .15, .165); sf = dict(fr=W, base=.42, top=2.3, door=None, pane=1.35)
    h, f, _ = s_(x0, x1, 'Store Kirkestræde 2', P(gf=(2.85, DG), win=[([v(23.8), v(21.9), v(20.2)], .98, 4.0, 5.3, 2, 3, P(s='sur', f=W, c=W))], band=[(5.65, .2, (.07, .065, .065), .25)], shop=[(v(24.6), v(22.95), *T('neutral', None, **sf)), (v(20.9), v(18.65), *T('neutral', None, **sf))], area=[(v(22.4), v(21.4), 0, 2.35, W)]), D=8.5, e=5.8, r=3.3, wall=BG, roof=TILE, side=(.22, .22, .24))
    f.rect(f.L * v(22.27), f.L * v(21.53), .3, 2.2, GLASS, .05); [f.rect(i * f.L / 40, i * f.L / 40 + .02, 2.85, 5.65, (.085, .085, .095), .015) for i in range(1, 40)]
    for x in (22.75, 21.05): f.box(f.L * v(x) - .1, f.L * v(x) + .1, 2.35, 2.65, (.16, .09, .05), .32, .12); f.box(f.L * v(x) - .02, f.L * v(x) + .02, 2.78, 2.82, BLACK, .25)
    f.label(f.L * v(22.0), 2.98, .2, .28, .06, '2', '#0c0c0c'); add(h)
    # ---- nos. 4-6: low tiled house, the clothes shop has closed
    x0, x1 = 24.9, 39.7; v = V(x0, x1); GR, BE = B(.26, .05, .035), (.44, .40, .38); sf = dict(fr=(.52, .50, .48), base=.4, top=2.3, pane=2.9)
    h, f, _ = s_(x0, x1, 'Store Kirkestræde 4', P(area=[(0, v(33.1), 0, 2.95, (.55, .53, .51)), (v(26.95), v(25.9), 0, 2.25, (.56, .53, .51)), (v(35.0), v(33.4), 0, 2.4, (.50, .48, .46))], shop=[(v(38.6), v(35.1), *T('neutral', None, **sf, door=None)), (v(32.05), v(29.4), *T('neutral', None, **sf, door=.5)), (v(28.6), v(27.5), *T('neutral', None, **{**sf, 'fr': DARK}, door=None))], band=[(2.62, .16, (.50, .49, .47), .3), (2.98, .14, (.42, .41, .40), .2)], dorm=[([v(30.05)], 3.1, 1.5, 'tri', BE, P(t=1.0, nx=4, cheek=BE, cap=BE))]), D=9, e=3.15, r=4.0, wall=GR, roof=TILE)
    m = f.L * v(30.05); f.rect(m - 1.5, m + 1.5, h_z(4.0, 9, 3.15, 1.0), 5.45, BE, -.95); [f.window(m + d, 4.2, 5.3, .85, 2, 3, W, .06, -.92) for d in (-.8, .8)]; f.window(f.L * v(26.42), 1.15, 2.05, .6, 2, 3, W, .05, .05); f.rect(f.L * v(39.55), f.L * v(38.75), .1, 2.3, (.08, .09, .085), .05); add(h)
    # ---- no. 8: pale brown brick with white window frames, clad gables
    x0, x1 = 39.7, 46.7; v = V(x0, x1); MB, CL, fr_ = (.42, .37, .36), (.095, .062, .052), (.60, .58, .57)
    h, f, _ = s_(x0, x1, 'Store Kirkestræde 8', P(win=[([v(45.95), v(44.4), v(42.75), v(41.1)], .95, 4.15, 5.5, 2, 3, P(s='sur', f=W, c=fr_))], band=[(3.75, .22, fr_, .14), (2.72, .16, MB, .14), (6.2, .25, fr_, .2)], shop=[(v(44.7), v(42.05), *T('neutral', None, fr=fr_, base=.5, top=2.45, door=None, pane=2.8))], area=[(v(46.1), v(45.2), 0, 2.4, (.10, .10, .11)), (v(41.4), v(40.45), 0, 2.4, (.54, .51, .50))]), D=9, e=6.5, r=3.6, wall=MB, roof=(.15, .14, .14), side=CL); add(h)
    # ---- no. 10: Hudplejeklinikken, tall and pale green
    x0, x1 = 46.7, 51.7; v = V(x0, x1); PG, PG2, DGN = (.50, .53, .49), (.33, .37, .29), '#5f8a6c'; sf = dict(fr=W, base=.42, top=2.45, door=None, pane=1.8)
    h, f, _ = s_(x0, x1, 'Store Kirkestræde 10', P(gf=(5.0, PG), win=[([v(50.95)], .62, 4.05, 4.75, 2, 2, P(f=W, c=PG)), ([v(49.2)], 1.45, 5.45, 7.4, 2, 2, P(f=W, c=PG2)), ([v(51.0), v(47.4)], .65, 6.7, 7.4, 2, 2, P(f=W, c=PG2))], band=[(5.0, .2, fr_, .1), (2.72, .3, fr_, .16), (7.75, .25, fr_, .2)], shop=[(v(51.5), v(50.2), *T('apotek', None, **sf)), (v(48.4), v(47.0), *T('apotek', None, **sf))], area=[(v(49.75), v(48.75), 0, 2.5, W)]), D=9, e=8.0, r=3.0, wall=PG2, roof=(.14, .13, .13), side=(.40, .40, .37))
    f.rect(f.L * v(49.62), f.L * v(48.88), .3, 2.35, GLASS, .05); c = f.L * v(48.6)
    for g in (h.face(f.p(c - .03, 0, .1)[:2], f.p(c - .03, 0, 1.25)[:2]), h.face(f.p(c + .03, 0, 1.25)[:2], f.p(c + .03, 0, .1)[:2])): g.label(g.L / 2, 4.1, 1.1, .5, .01, 'HUDPLEJE\nKLINIKKEN', '#eef2ea', DGN)
    f.label(f.L * v(50.0), 2.2, .24, .24, .05, '10', '#ffffff', '#1d3f8e'); add(h, ('Hudplejeklinikken v/A. Kurek', 'butik', 'beauty', f.p(f.L * .5, 0, 3)[:2]))
    # ---- no. 12: grey-green brick; the cafe has closed
    x0, x1 = 51.7, 61.2; v = V(x0, x1); GG = (.30, .34, .29); sf = dict(fr=W, base=.42, top=2.55, door=None, pane=1.8)
    h, f, _ = s_(x0, x1, 'Store Kirkestræde 12', P(win=[([v(60.4), v(58.6), v(56.75), v(54.85), v(52.85)], 1.0, 4.4, 6.05, 2, 2, P(f=W, c=GG))], band=[(4.05, .2, fr_, .13), (3.0, .16, (.45, .45, .42), .35), (6.6, .16, fr_, .12), (6.8, .2, fr_, .24)], shop=[(v(61.0), v(59.7), *T('neutral', None, **sf)), (v(58.95), v(57.55), *T('neutral', None, **sf)), (v(55.1), v(53.75), *T('neutral', None, **sf))], area=[(v(56.9), v(55.85), 0, 2.6, W), (v(53.1), v(52.25), 0, 2.6, (.03, .03, .03))]), D=8, e=7.0, r=3.4, wall=GG, roof=(.14, .13, .13), side=(.36, .38, .33))
    f.rect(f.L * v(56.77), f.L * v(55.98), .95, 2.45, GLASS, .05); f.rect(f.L * v(56.77), f.L * v(55.98), .15, .8, (.05, .05, .055), .05); [f.box(i * f.L / 34, i * f.L / 34 + .13, 6.45, 6.6, fr_, .12) for i in range(34)]; f.label(f.L * v(52.7), 2.8, .24, .24, .05, '12', '#ffffff', '#1d3f8e'); add(h)
    # ---- Frisoerhuset on the corner of Klosterstraede: brick, round oriel over the entrance and a curved gable
    A = [(69.72, -211.5), (69.8, -203.0), (68.4, -200.6), (60.9, -198.65)]; FB, ZC, SG = B(.38, .135, .075), (.27, .29, .285), (.055, .055, .058); K, C, S = [math.dist(a, b) for a, b in zip(A, A[1:])]
    h = house('Frisørhuset', A, [P(base=(.45, SG), win=[([4.5 / K, 6.3 / K], .95, 4.35, 5.9, 2, 2, P(f=W, c=FB)), ([7.85 / K], .95, 4.35, 5.9, 2, 2, P(f=W, c=FB)), ([2.6 / K], .5, 4.0, 4.6, 1, 1, P(f=W, c=FB))], area=[(1.7 / K, 2.8 / K, .2, 2.5, (.20, .06, .035))], band=[(6.75, .3, SG, .28)], dorm=[([.32, .68], 1.3, 1.55, 'round', W, P(cheek=SG, cap=SG, rc=SG, t=.25))]), P(cham=True, base=(.45, SG)),
        P(base=(.45, SG), win=[([6.2 / S], 1.0, 4.35, 5.8, 2, 2, P(f=W, c=FB))], band=[(6.75, .3, SG, .28)], dorm=[([.30, .74], 1.4, 1.55, 'round', W, P(cheek=SG, cap=SG, rc=SG, t=.25))])], D=7.6, e=7.0, r=4.3, kind='mansard', wall=FB, roof=TILE, side=B(.36, .14, .09))
    f = h.face(A[0], A[1]); segshop(h, f, 6.75, 2.1, .6, 2.45, .65, 'frisor', W); segshop(h, f, 4.0, .75, .75, 2.4, .35, 'frisor', W); f.rect(1.9, 2.6, 1.0, 2.3, GLASS, .04); f.poly([(1.45, 2.65), (3.05, 2.65), (2.25, 3.15)], SG, .14); f.label(3.25, 2.2, .3, .45, .05, '♿', '#ffffff', '#1d4f9e')
    f = h.face(A[2], A[3]); segshop(h, f, 2.3, 2.1, .6, 2.45, .65, 'frisor', W); segshop(h, f, 5.3, 1.15, .75, 2.4, .4, 'frisor', W); f.label(.8, 3.75, 1.3, .22, .05, 'Store Kirkestræde', '#ffffff', '#1d3f8e'); f.poly([(3.0 + .32 * math.cos(t), 5.0 + .5 * math.sin(t)) for t in [math.pi * i / 8 for i in range(16)]], B(.30, .10, .06), .05)
    f = h.face(A[1], A[2]); m = f.L / 2; aw = .95; arch = lambda r, z: [(m + r * math.cos(t), z + r * math.sin(t)) for t in [math.pi * i / 10 for i in range(11)]]
    f.poly([(m - 1.2, .2), (m + 1.2, .2)] + arch(1.2, 1.75), B(.32, .10, .06), .02); f.poly([(m - aw, .2), (m + aw, .2)] + arch(aw, 1.75), (.40, .39, .37), .03)
    for s in (-1, 1): f.rect(m + s * .5 - .4, m + s * .5 + .4, .25, 2.05, W, .05); f.rect(m + s * .5 - .3, m + s * .5 + .3, 1.0, 2.0, GLASS, .065); f.box(m + s * 1.32 - .08, m + s * 1.32 + .08, 2.7, 3.0, BLACK, .28, .1)
    f.box(m - 1.15, m + 1.15, 0, .2, (.40, .37, .34), .55); n = 10
    def ring(w, d): return [f.p(m - w / 2 * math.cos(math.pi * i / n), 0, .02 + d * math.sin(math.pi * i / n))[:2] for i in range(n + 1)]
    lv = [(3.0, .9, .25), (3.25, 1.7, .5), (3.5, 2.2, .75), (3.75, 2.6, .95), (4.35, 2.6, .95)]
    for (z0, w0, d0), (z1, w1_, d1) in zip(lv, lv[1:]):       # corbelled brick base with the sign
        R0, R1 = ring(w0, d0), ring(w1_, d1)
        for i in range(n): h.quad([(*R0[i], z0), (*R0[i + 1], z0), (*R1[i + 1], z1), (*R1[i], z1)], B(.36, .125, .07))
    R = ring(2.6, .95)
    for i in range(n): g = h.face(R[i], R[i + 1]); g.rect(0, g.L, 4.35, 6.35, ZC); g.box(0, g.L, 4.35, 4.5, ZC, .08); g.box(0, g.L, 6.3, 6.42, ZC, .1); g.rect(0, g.L, 6.4, 6.95, FB); g.box(0, g.L, 6.95, 7.1, SG, .12); 0 < i < n - 1 and g.window(g.L / 2, 4.55, 6.2, g.L - .08, 1, 2, W, .05, .03)
    h.lid(R, 7.08, SG, True); g = h.face(f.p(m - 1.2, 0, 1.0)[:2], f.p(m + 1.2, 0, 1.0)[:2]); g.label(1.2, 4.08, 1.9, .42, .02, 'Frisørhuset', '#f2efe8')
    o_ = outline('karn', 3.0, 2.7); g = h.face(f.p(m - 1.5, 0, .05)[:2], f.p(m + 1.5, 0, .05)[:2]); strips(g, 1.5, 7.0, o_, FB, 0); b_ = h.face(g.p(3.0, 0, -.3)[:2], g.p(0, 0, -.3)[:2]); strips(b_, 1.5, 7.0, o_, FB, 0)
    for (ax, az), (bx, bz) in zip(o_, o_[1:]): h.quad([g.p(1.5 + ax, 7.02 + az, .04), g.p(1.5 + ax, 7.02 + az, -.34), g.p(1.5 + bx, 7.02 + bz, -.34), g.p(1.5 + bx, 7.02 + bz, .04)], SG); h.quad([g.p(1.5 + bx, 7.02 + bz, .04), g.p(1.5 + bx, 7.02 + bz, -.34), g.p(1.5 + ax, 7.02 + az, -.34), g.p(1.5 + ax, 7.02 + az, .04)], SG)
    g.poly([(1.5 + .5 * math.cos(t), 8.75 + .32 * math.sin(t)) for t in [math.pi * i / 8 for i in range(16)]], B(.28, .09, .055), .03); g.window(1.5, 7.15, 7.95, .9, 2, 1, W, .06, .03)
    add(h, ('Frisørhuset', 'butik', 'hairdresser', f.p(m, 0, 2.5)[:2]))
    return H
h_z = lambda r, D, e, t: e + r / (D / 2) * t

def klosterstraede():
    """Klosterstraede from Frisoerhuset to the side street by no. 24. Street View by Google October 2025; the grey house nearest Frisoerhuset and the front of the timbered one: pictures from August 2018, their shapes checked against the view from the
    south October 2025 and the aerial picture on Google Maps in December 2026. Guessed: backs, yards, the side street wing of no. 24 and the far side of the old water tower"""
    H = []; add = lambda h, *p: (h.pois.extend(p), H.append(h), h)[2]; W = (.70, .70, .68); LG = (.60, .61, .61)
    WL = LineString([(69.7, -211.7), (71.4, -231.3), (71.7, -232.7), (77.3, -256.7), (79.4, -265.2), (80.9, -274.4)]); at = lambda s: WL.interpolate(s).coords[0]
    def w_(s0, s1, name, seg, **kw): a, b = at(s1), at(s0); h = house(name, [a, b], [seg], **kw); return h, h.face(a, b), (lambda s: (s1 - s) / (s1 - s0))
    # ---- three storeys of grey plaster, medallions beside the top windows, a low arched gate with a grille
    GP, GP2 = (.40, .41, .42), (.33, .34, .35); s0, s1 = 0, 12.4; g = P(f=W, c=(.46, .47, .48)); v = lambda s: (s1 - s) / (s1 - s0)
    h, f, _ = w_(s0, s1, 'Klosterstræde 4', P(base=(.45, (.24, .245, .25)), win=[([v(8.0), v(4.5)], 2.15, 6.0, 7.35, 4, 2, g), ([v(11.2), v(2.5)], .95, 3.75, 5.25, 2, 2, g), ([v(8.55), v(5.7)], 1.6, 3.75, 5.25, 3, 2, g), ([v(11.6), v(10.8)], .5, 1.5, 2.4, 1, 2, g), ([v(5.4), v(3.4)], 1.3, 1.15, 2.6, 3, 2, g)], band=[(5.55, .1, GP2, .06), (7.75, .25, W, .28)]), D=9.5, e=8.0, r=3.8, wall=GP, roof=TILE, side=(.36, .33, .29))
    m, r_ = f.L * v(8.7), 1.35; f.poly([(m - r_, 0), (m + r_, 0), (m + r_, 2.1)] + [(m + r_ * math.cos(t), 2.1 + .75 * math.sin(t)) for t in [math.pi * i / 10 for i in range(1, 10)]] + [(m - r_, 2.1)], (.018, .018, .02), .03)
    for i in range(17): x = m - r_ + .08 + i * (2 * r_ - .16) / 16; f.rect(x - .014, x + .014, 0, 2.1 + .75 * math.sqrt(max(0, 1 - ((x - m) / r_) ** 2)), (.10, .10, .105), .05)
    [f.rect(m - r_, m + r_, z, z + .05, (.10, .10, .105), .055) for z in (.25, 1.15, 2.05)]
    x = f.L * v(1.6); f.box(x - .75, x + .75, 0, .2, (.42, .41, .39), .5); f.rect(x - .62, x + .62, .2, 2.75, W, .05); f.rect(x - .47, x + .47, .28, 2.15, (.52, .53, .53), .07); [f.rect(x + d - .17, x + d + .17, a, b, (.60, .60, .59), .08) for d in (-.22, .22) for a, b in ((.4, .95), (1.1, 2.0))]; f.rect(x - .47, x + .47, 2.27, 2.65, GLASS, .07)
    for s in (10.2, 2.35): _ring(f, f.L * v(s), 6.65, .42, (.22, .12, .08), .05); f.poly([(f.L * v(s) + .27 * math.cos(t), 6.65 + .27 * math.sin(t)) for t in [math.pi * i / 6 for i in range(12)]], (.30, .19, .13), .09)
    [f.rect(f.L * v(s) - .1, f.L * v(s) + .1, 6.25, 7.1, W, .04) for s in (11.2, 9.5, 3.05, 1.5)]; add(h)
    # ---- white ground floor under dark timber with pale brick panels
    s0, s1 = 12.4, 21.5; v = lambda s: (s1 - s) / (s1 - s0); TB, PB, WP = (.045, .025, .02), B(.36, .30, .20), (.62, .62, .60)
    h, f, _ = w_(s0, s1, 'Klosterstræde 6', P(gf=(3.25, WP), base=(.25, (.20, .20, .20)), dorm=[([v(17.0)], 1.5, 1.35, 'seg', W, P(nx=2, t=1.0, cheek=W, cap=W))]), D=9.5, e=6.2, r=3.9, wall=PB, roof=TILE, side=(.42, .38, .30)); X = lambda s: f.L * v(s)
    timbered(f, 0, f.L, [(3.2, .22), (3.72, .13), (5.98, .22)], [.1, X(20.95), X(19.55), X(18.15), X(17.2), X(16.55), X(15.15), X(13.75), X(13.1), f.L - .1], [], TB, .04)
    for a, b in ((20.9, 18.2), (16.5, 13.8)): w = (a - b) / 4; [f.window(X(a - w * (i + .5)), 4.15, 5.8, w - .1, 1, 1, W, .08, .06) for i in range(4)]
    a, b = X(21.35), X(19.3); f.rect(a, b, 0, 2.7, (.05, .06, .07), .04); [f.rect(a + i * (b - a) / 12, a + i * (b - a) / 12 + .02, 0, 2.7, BLACK, .05) for i in range(13)]; f.window(X(18.4), 1.35, 2.5, .6, 1, 1, W, .08, .05); [f.window(X(16.25 - i * .66), 1.35, 2.55, .58, 1, 2, W, .06, .05) for i in range(4)]
    zz = lambda t: 6.2 + 3.9 / 4.75 * t + .05
    for s in (19.6, 14.4): h.quad([f.p(X(s) - .5, zz(1.0), -1.0), f.p(X(s) + .5, zz(1.0), -1.0), f.p(X(s) + .5, zz(1.9), -1.9), f.p(X(s) - .5, zz(1.9), -1.9)], (.09, .11, .13))
    f.label(X(17.6), 2.2, .24, .24, .05, '6', '#ffffff', '#1d3f8e'); add(h)
    # ---- yellow-grey brick, two storeys, gate at the south end
    s0, s1 = 21.5, 31.3; v = lambda s: (s1 - s) / (s1 - s0); YG = B(.33, .27, .165); wn = P(s='seg', f=W, c=B(.28, .225, .135)); GT = (.045, .055, .065)
    h, f, _ = w_(s0, s1, 'Klosterstræde 8', P(base=(.4, (.17, .165, .15)), win=[([v(29.0), v(27.0), v(24.9), v(22.8)], 1.0, 4.5, 5.95, 1, 2, wn), ([v(27.2), v(25.0), v(22.8)], 1.05, 1.25, 2.6, 2, 2, wn)], band=[(3.65, .3, (.085, .08, .07), .1), (6.55, .14, B(.30, .24, .145), .12), (6.75, .15, (.10, .10, .10), .26)], dorm=[([v(26.3)], 1.5, 1.35, 'seg', (.16, .175, .19), P(nx=3, t=.75, cheek=(.14, .15, .165), cap=(.14, .15, .165)))]), D=9.5, e=6.9, r=3.4, wall=YG, roof=TILE, side=(.42, .38, .30)); X = lambda s: f.L * v(s)
    a, b = X(30.85), X(28.75); m = (a + b) / 2; f.poly([(a, 0), (b, 0), (b, 2.65)] + [(m + (b - a) / 2 * math.cos(t), 2.65 + .3 * math.sin(t)) for t in [math.pi * i / 8 for i in range(1, 8)]] + [(a, 2.65)], GT, .03); [f.rect(a + i * (b - a) / 14, a + i * (b - a) / 14 + .02, 0, 2.65, BLACK, .045) for i in range(1, 14)]; [f.box(i * f.L / 40, i * f.L / 40 + .12, 6.4, 6.55, YG, .11) for i in range(40)]
    zz = lambda t: 6.9 + 3.4 / 4.75 * t + .05
    for s in (29.3, 23.6): h.quad([f.p(X(s) - .6, zz(1.0), -1.0), f.p(X(s) + .6, zz(1.0), -1.0), f.p(X(s) + .6, zz(1.8), -1.8), f.p(X(s) - .6, zz(1.8), -1.8)], (.09, .11, .13))
    f.label(X(28.35), 2.1, .24, .24, .05, '8', '#ffffff', '#1d3f8e'); add(h, ('Massør Ahle', 'butik', 'massage', f.p(m, 0, 2.5)[:2]))
    # ---- red brick with grey stone: rustic ground floor, round arches below, flat arches above
    s0, s1 = 31.3, 45.75; v = lambda s: (s1 - s) / (s1 - s0); RB, SG, SG2, GRN = B(.42, .13, .07), (.40, .405, .41), (.33, .335, .34), (.02, .035, .028)
    h, f, _ = w_(s0, s1, 'Klosterstræde 10', P(base=(.55, (.27, .275, .28)), win=[([v(43.4), v(33.9)], 1.8, 5.05, 6.75, 3, 2, P(s='sur', f=W, c=SG)), ([v(40.1), v(37.1)], 1.15, 5.05, 6.75, 2, 2, P(s='sur', f=W, c=SG))], band=[(4.25, .28, SG, .16), (4.72, .1, SG, .06), (6.0, .2, SG, .045), (7.75, .16, SG, .1), (8.1, .2, SG2, .2), (8.3, .2, SG, .36)], dorm=[([v(44.0), v(32.9)], 1.45, 1.6, 'tri', W, P(nx=2, t=.45, cheek=SG2, cap=SG2, rc=SG2))]), D=10.5, e=8.5, r=2.9, wall=RB, roof=TILE, side=(.62, .62, .60)); X = lambda s: f.L * v(s)
    arch = lambda m, r, z, k=1, n=12: [(m + r * math.cos(math.pi * i / n), z + r * k * math.sin(math.pi * i / n)) for i in range(n + 1)]
    def ringarch(m, r0, r1, z, c, o, k=1, n=12):
        A, Q = arch(m, r0, z, k, n), arch(m, r1, z, k, n)
        for i in range(n): h.quad([f.p(*A[i], o), f.p(*Q[i], o), f.p(*Q[i + 1], o), f.p(*A[i + 1], o)], c)
    bays = [(43.3, 1.0), (40.1, .9), (37.1, .9), (33.95, .9)]
    for i in range(6):                                 # courses of rough blocks between the openings
        z = .55 + i * .32; xs = [0] + [q for s, r in bays for q in (X(s) - r - .02, X(s) + r + .02)] + [f.L]
        for a, b in zip(xs[::2], xs[1::2]):
            n = max(1, round((b - a) / .62))
            for k in range(n): f.box(a + k * (b - a) / n + .02, a + (k + 1) * (b - a) / n - .02, z + .02, z + .30, (.36, .30, .285) if (i + k) % 2 else (.40, .40, .40), .07)
    f.box(0, f.L, 2.47, 2.58, SG, .1)
    for j, (s, r) in enumerate(bays):
        m = X(s); ringarch(m, r, r + .33, 2.55, SG, .11); ringarch(m, r + .33, r + .43, 2.55, SG2, .15)
        if j: f.poly([(m - r, .95), (m + r, .95)] + arch(m, r, 2.55), W, .05); [f.rect(m + u - r * .30, m + u + r * .30, 1.05, 2.05, GLASS, .065) for u in (-r * .64, 0, r * .64)]; f.poly([(m - r * .94, 2.15), (m + r * .94, 2.15), (m + r * .94, 2.5)] + arch(m, r * .92, 2.5)[1:-1] + [(m - r * .94, 2.5)], GLASS, .06); [f.rect(m + u - .03, m + u + .03, 2.1, 3.3, W, .075) for u in (-r * .33, r * .33)]; f.box(m - r - .1, m + r + .1, .82, .95, SG, .16)
        else: f.poly([(m - r, 0), (m + r, 0)] + arch(m, r, 2.55), GRN, .05); f.rect(m - .025, m + .025, 0, 3.5, BLACK, .07); [f.rect(m + u - .33, m + u + .33, a, b, (.035, .055, .045), .065) for u in (-.48, .48) for a, b in ((.3, 1.1), (1.3, 2.4))]; f.poly([(m + .75 * math.cos(t), 2.62 + .75 * math.sin(t)) for t in [math.pi * i / 10 for i in range(11)]], GLASS, .065)
    for s, w in ((43.4, 1.8), (40.1, 1.15), (37.1, 1.15), (33.9, 1.8)): m = X(s); f.poly([(m - w / 2 - .35, 6.2), (m - w / 2 - .02, 6.2), (m - w / 2 - .02, 6.85), (m - w / 2 - .35, 6.85)], SG, .08); f.poly([(m + w / 2 + .02, 6.2), (m + w / 2 + .35, 6.2), (m + w / 2 + .35, 6.85), (m + w / 2 + .02, 6.85)], SG, .08); f.poly([(m - w / 2 - .35, 6.82), (m + w / 2 + .35, 6.82)] + arch(m, w / 2 + .35, 6.82, .42)[1:-1], SG, .08); f.poly([(m - w / 2, 6.72), (m + w / 2, 6.72)] + arch(m, w / 2 - .02, 6.75, .16)[1:-1], GLASS, .095)
    for s in (45.2, 41.75, 38.6, 35.55, 32.05): x = X(s); f.poly([(x - .26, 5.4), (x, 5.12), (x + .26, 5.4), (x, 5.68)], (.10, .06, .05), .05); f.poly([(x - .13, 5.4), (x, 5.26), (x + .13, 5.4), (x, 5.54)], SG2, .07)
    [f.box(i * f.L / 60, i * f.L / 60 + .12, 7.95, 8.1, SG, .16) for i in range(60)]; [f.box(a, b, z, z + .3, SG, .06) for z in (2.7, 3.4, 4.0) for a, b in ((0, .5), (f.L - .5, f.L))]; f.label(X(41.95), 2.3, .24, .24, .12, '10', '#ffffff', '#1d3f8e'); add(h)
    # ---- low yellow garage with two blue doors, and the plank gate beside it
    s0, s1 = 45.75, 53.0; v = lambda s: (s1 - s) / (s1 - s0); YP, DB, CAP = (.66, .53, .31), (.022, .036, .081), (.30, .30, .31)
    h, f, _ = w_(s0, s1, 'Lille Kirkestræde, garage', P(cap=CAP), D=6.5, e=3.4, kind='flat', wall=YP, side=YP); X = lambda s: f.L * v(s)
    for a, b in ((52.75, 50.1), (49.3, 46.65)): f.rect(X(a), X(b), 0, 2.45, DB, .03); [f.rect(X(a), X(b), z, z + .03, BLACK, .04) for z in (.35, .7, 1.05, 1.4, 1.75, 2.1)]
    q = h.face(at(54.5), at(53.0)); q.box(0, q.L, 0, 2.25, DB, 0, -.06); [q.rect(i * q.L / 10, i * q.L / 10 + .02, 0, 2.25, BLACK, .01) for i in range(11)]; h.parts = h.parts + [Polygon([q.p(0, 0, 0)[:2], q.p(q.L, 0, 0)[:2], q.p(q.L, 0, -.3)[:2], q.p(0, 0, -.3)[:2]])]; add(h)
    # ---- the two corner houses at Lille Kirkestraede are in lillekirke.py
    # ---- no. 12: low whitewashed brick house, slate roof with a wooden dormer
    a, b, c_ = (88.95, -299.6), (87.0, -291.5), (91.2, -308.45); WB, SL, OLD = (.50, .50, .50), (.10, .105, .11), (.42, .42, .39); L = math.dist(a, b); u = P(s='sur', f=OLD, c=(.55, .55, .55))
    h = house('Klosterstræde 12', [a, b], [P(base=(.25, (.33, .33, .33)), win=[([.21, .475], 1.1, 1.05, 2.65, 2, 2, u), ([.80], 1.6, 1.05, 2.65, 3, 2, u)], band=[(3.7, .3, (.20, .17, .13), .1)], dorm=[([.42], 1.7, 1.6, 'tri', OLD, P(nx=3, t=.8, cheek=SL, cap=OLD, rc=SL))])], D=8.5, e=4.05, r=2.9, wall=WB, roof=SL, side=(.47, .47, .47)); add(h)
    # ---- no. 14: white gable with a round window and a spike, and its low wing with a double door
    LL = LineString([a, c_]); p_ = lambda s: LL.interpolate(s).coords[0]; WH, TR = (.64, .64, .625), (.70, .70, .69)
    h = villa('Klosterstræde 14', p_(5.35), a, 9, P(base=(.3, (.36, .36, .36)), win=[([.27, .53], .92, 1.15, 2.7, 2, 2, P(f=W, c=WH)), ([.32, .69], 1.05, 4.55, 6.15, 2, 2, P(f=W, c=WH))], area=[(.76, .96, 0, 2.95, TR)]), e=7.1, r=2.55, wall=WH, roof=TILE, axis='t', hip=(0, 0), ov=.05); f = h.F[0]; m = f.L / 2
    f.rect(f.L * .79, f.L * .93, .12, 2.2, (.30, .32, .32), .05); f.rect(f.L * .805, f.L * .915, .95, 2.1, GLASS, .06); f.label(f.L * .86, 2.62, .4, .3, .06, '14', '#26262a'); _ring(f, m, 8.15, .36, TR); [f.poly(q, TR, .1) for q in ([(-.02, 6.85), (.55, 6.85), (.55, 7.05), (m, 9.45), (m, 9.75), (.35, 7.3), (-.02, 7.3)], [(f.L + .02, 7.3), (f.L - .35, 7.3), (m, 9.75), (m, 9.45), (f.L - .55, 7.05), (f.L - .55, 6.85), (f.L + .02, 6.85)])]; f.box(m - .05, m + .05, 9.7, 10.4, (.12, .13, .14), .08, -.02); f.box(m - .13, m + .13, 9.95, 10.2, (.12, .13, .14), .14, -.1); add(h)
    q0, q1 = c_, p_(5.35); h = house('Klosterstræde 14, sidehus', [q0, q1], [P(win=[([.47], 1.5, 4.55, 6.15, 3, 2, P(f=W, c=WH))], band=[(6.75, .16, (.16, .16, .16), .25)])], D=7, e=6.9, r=1.1, wall=WH, roof=SL); f = h.face(q0, q1); f.rect(.35, f.L - .35, 0, 2.75, TR, .04); [f.rect(.35 + i * (f.L - .7) / 14, .37 + i * (f.L - .7) / 14, 0, 2.75, (.40, .40, .39), .05) for i in range(15)]; add(h)
    # ---- no. 16: the old factory building in three storeys, clinic at the north end, gateway to the yard at the south end
    a, b = (102.9, -324.0), (93.4, -307.9); L = math.dist(a, b); v = lambda s: (L - s) / L; OB = B(.40, .165, .085); ws = [v(s) for s in (13.1, 10.8, 8.5, 6.2, 3.9)]; wn = P(f=(.62, .62, .60), c=B(.34, .13, .065)); rows = ((1.15, 3.2), (4.7, 6.75), (8.2, 10.2))
    h = house('Klosterstræde 16', [a, b], [P(port=[(v(18.35), v(14.85), 3.25)], portc=OB, base=(.5, (.33, .325, .31)), win=[(ws, 1.4, z0, z1, 4, 5, wn) for z0, z1 in rows] + [([v(16.6), v(1.5)], 2.1, z0, z1, 6, 5, wn) for z0, z1 in rows[1:]], band=[(10.75, .25, B(.32, .12, .06), .2)])], D=11, e=11, r=4.6, wall=OB, roof=TILE, side=(.56, .56, .54)); f = h.face(a, b); X = lambda s: L - s
    [f.box(0, X(s0), .0, .5, (.33, .325, .31), .04) if 0 else f.box(X(14.5), X(2.65), 0, .5, (.33, .325, .31), .04) for s0 in (1,)]; [f.box(X(s) - .055, X(s) + .055, .05, 10.75, (.20, .23, .27), .2, .08) for s in (14.55, 2.6)]
    for s in (13.1, 10.8, 8.5, 6.2, 3.9): f.box(X(s) - .8, X(s) + .8, 1.0, 1.13, (.36, .35, .33), .12)
    x = X(1.5); f.rect(x - 1.0, x + 1.0, 0, 3.3, W, .05); f.rect(x - .92, x + .92, 2.55, 3.2, (.16, .19, .23), .065); f.label(x, 2.88, 1.6, .36, .09, 'Sahva', '#e8ecf2', ''); f.rect(x - .42, x + .42, .7, 2.2, GLASS, .065); [f.rect(x + d - .2, x + d + .2, .75, 2.35, GLASS, .065) for d in (-.72, .72)]; f.rect(x - .42, x + .42, .1, .55, GLASS, .065)
    for g in (h.face(f.p(X(4.75), 0, .1)[:2], f.p(X(4.75), 0, 1.35)[:2]), h.face(f.p(X(4.7), 0, 1.35)[:2], f.p(X(4.7), 0, .1)[:2])): g.poly([(.62 + .62 * math.cos(t), 3.75 + .32 * math.sin(t)) for t in [math.pi * i / 8 for i in range(16)]], W, .01); g.label(.62, 3.75, .85, .26, .03, 'Sahva', '#20407c')
    f.label(X(14.2), 2.2, .3, .24, .05, '16', '#ffffff', '#1d3f8e'); add(h, ('Sahva A/S - Nykøbing F klinikken', 'butik', 'medical_supply', f.p(x, 0, 3)[:2]), ('Tandlæge Damgaard v/Pernille Damgaard', 'kultur', 'dentist', f.p(X(16.6), 0, -13)[:2]))
    # ---- nos. 18-24: flats in red, yellow and salmon brick, eaves far out over the cut corner
    a, b, c_ = (97.7, -367.5), (119.2, -355.6), (105.3, -328.5); d1, d2 = math.dist(a, b), math.dist(b, c_); k = 2.7; m1, m2 = (b[0] - (b[0] - a[0]) * k / d1, b[1] - (b[1] - a[1]) * k / d1), (b[0] + (c_[0] - b[0]) * k / d2, b[1] + (c_[1] - b[1]) * k / d2); L = d2 - k; v = lambda s: (L - s) / L
    R1, YL, SA, ST, AL = B(.44, .125, .065), B(.55, .42, .20), B(.55, .25, .15), (.40, .40, .39), (.62, .63, .63); w = P(f=AL, c=(.24, .25, .26)); fl = ((1.0, 2.5), (3.8, 5.3), (6.6, 7.95))
    h = house('Klosterstræde 18-24', [a, m1, m2, c_], [P(wall=SA, base=(.45, ST), win=[([.12, .30, .48, .66, .84], 1.2, z0, z1, 2, 1, w) for z0, z1 in fl]), P(wall=SA, cham=True, base=(.45, ST), win=[([.5], 2.4, z0, z1, 2, 2, w) for z0, z1 in fl]),
        P(wall=R1, base=(.45, ST), area=[(v(20.9), v(13.5), 0, 8.6, YL), (0, v(20.9), 0, 8.6, SA), (0, 1, 0, .45, ST), (v(8.35), v(5.9), 0, 8.5, (.55, .56, .55))], win=[([v(1.35), v(2.8), v(10.8), v(12.3)], 1.1, z0, z1, 1, 2, w) for z0, z1 in fl] + [([v(4.9), v(8.95), v(22.7)], .6, z0 + .35, z0 + 1.0, 1, 1, w) for z0, z1 in fl] + [([v(17.95)], 1.15, z0, z1, 1, 2, w) for z0, z1 in fl] + [([v(15.3)], 1.8, z0 + .3, z0 + 1.1, 2, 1, w) for z0, z1 in fl] + [([v(20.45)], .75, z0, z1, 1, 2, w) for z0, z1 in fl], band=[(8.35, .3, AL, .55)])], D=9.4, e=8.6, r=3.2, wall=R1, roof=(.085, .08, .075), side=R1)
    f = h.face(m2, c_); X = lambda s: f.L * v(s); [f.box(X(s) - .05, X(s) + .05, 0, 8.4, (.22, .24, .27), .16, .03) for s in (20.0, 8.4, 5.85, .15)]
    for z in (3.6, 6.2): [f.window(X(7.12) + d, z + .25, z + 1.5, .74, 1, 1, AL, .06, .05) for d in (-.76, 0, .76)]
    f.window(X(7.12), .25, 2.6, 1.9, 2, 1, AL, .1, .05); f.rect(X(8.0), X(6.25), 2.7, 2.95, AL, .06); f.box(X(8.3), X(5.95), 0, .22, (.40, .40, .39), .6)
    f.label(X(25.2), 1.75, 1.0, .9, .06, 'KLOSTERSTRÆDE\n18 - 24', '#f0f0ee', '#274f4c'); n = 10; C = [(b[0] - 1.0 * (b[0] - (m1[0] + m2[0]) / 2) / math.dist(b, ((m1[0] + m2[0]) / 2, (m1[1] + m2[1]) / 2)) + .2 * math.cos(math.pi * 2 * i / n), b[1] - 1.0 * (b[1] - (m1[1] + m2[1]) / 2) / math.dist(b, ((m1[0] + m2[0]) / 2, (m1[1] + m2[1]) / 2)) + .2 * math.sin(math.pi * 2 * i / n)) for i in range(n)]
    [h.quad([(*C[i], 0), (*C[(i + 1) % n], 0), (*C[(i + 1) % n], 8.4), (*C[i], 8.4)], (.50, .49, .46)) for i in range(n)]; [h.quad([(*p, zz_) for p in q], cc) for q in ([m1, b, m2, m2], [m2, b, m1, m1]) for zz_, cc in ((8.64, (.10, .095, .09)), (8.38, (.55, .55, .54)))]; [h.quad([(*p, 8.35), (*q, 8.35), (*q, 8.65), (*p, 8.65)], AL) for p, q in ((m1, b), (b, m2))]; h.parts = h.parts + [Polygon(C)]; add(h)
    # ================================================================ the church side
    # ---- the old water tower: tapering round shaft of red brick on a wider foot, eight-sided top under a pointed roof. Heights measured from the picture (about 27 m; the 43 m in the map data belongs to the tower in Hollands Gaard)
    T = Hus('Det gamle vandtårn'); c = (100.0, -290.8); BR, BR2, ZN = B(.46, .155, .075), B(.38, .125, .065), (.13, .14, .15)
    def V(k, r, z, n=32, a0=0): t = math.tau * k / n + a0; return (c[0] + r * math.sin(t), c[1] + r * math.cos(t), z)
    def rng(r0, z0, r1, z1, col, roof=False, n=32, a0=0): [T.quad([V(k + 1, r0, z0, n, a0), V(k, r0, z0, n, a0), V(k, r1, z1, n, a0), V(k + 1, r1, z1, n, a0)], col, roof) for k in range(n)]
    rng(4.0, 0, 3.95, .3, (.36, .355, .34)); rng(3.85, .3, 3.8, 3.3, BR); rng(3.88, 3.3, 3.88, 3.45, BR2); rng(3.88, 3.45, 3.5, 3.75, (.40, .385, .35)); rng(3.5, 3.75, 3.1, 14.0, BR)
    A8 = math.pi / 8 + math.radians(28); O8 = 3.75
    for i in range(24):                                # corbels with small arches between them
        t = math.tau * i / 24; q = lambda s, r: (c[0] + r * math.sin(t) + s * math.cos(t), c[1] + r * math.cos(t) - s * math.sin(t)); T.block([q(-.17, 3.05), q(.17, 3.05), q(.17, 3.5), q(-.17, 3.5)], 13.7, 14.5, BR2)
    rng(3.1, 14.0, 3.15, 14.5, (.10, .05, .035)); rng(3.15, 14.5, O8, 14.5, BR2, n=8, a0=A8); rng(O8, 14.5, O8, 15.0, BR, n=8, a0=A8); rng(O8 + .1, 15.0, O8 + .1, 15.15, ZN, n=8, a0=A8); rng(O8 + .1, 15.15, O8 - .05, 15.25, ZN, n=8, a0=A8); rng(O8 - .05, 15.2, O8 - .05, 18.2, BR, n=8, a0=A8)
    for k in range(8):
        p, q = V(k + 1, O8 - .05, 0, 8, A8)[:2], V(k, O8 - .05, 0, 8, A8)[:2]; g = T.face(p, q); g.rect(g.L / 2 - .33, g.L / 2 + .33, 16.7, 17.5, (.05, .05, .05), .03); g.box(g.L / 2 - .42, g.L / 2 + .42, 16.6, 16.7, BR2, .08); g.box(0, g.L, 17.9, 18.15, ZN, .06)
    rng(O8 - .2, 18.1, 4.9, 17.75, (.12, .11, .10), n=8, a0=A8); rng(4.9, 17.75, 3.0, 20.1, ZN, True, n=8, a0=A8); rng(3.0, 20.1, .12, 26.5, ZN, True, n=8, a0=A8); rng(.07, 26.4, .03, 27.6, ZN, n=6)
    def on(az, zc, r): t = math.radians(az); m = (c[0] + r * math.sin(t), c[1] + r * math.cos(t)); d = (-math.cos(t), math.sin(t)); return T.face((m[0] - d[0] * 1.5, m[1] - d[1] * 1.5), (m[0] + d[0] * 1.5, m[1] + d[1] * 1.5))
    ar = lambda m, w, z0, z1: [(m - w / 2, z0), (m + w / 2, z0)] + [(m + w / 2 * math.cos(math.pi * i / 8), z1 - w / 2 + w / 2 * math.sin(math.pi * i / 8)) for i in range(9)]
    for az, z, r in ((262, 5.8, 3.42), (255, 10.0, 3.26), (82, 7.2, 3.37), (172, 8.6, 3.31), (352, 11.0, 3.22)): g = on(az, z, r); g.poly(ar(1.5, 1.5, z - .15, z + 2.4), BR2, .06); g.window(1.5, z, z + 1.45, .85, 3, 4, (.55, .55, .54), .06, .09); g.box(.7, 2.3, z - .2, z - .08, (.08, .07, .07), .2)
    g = on(255, 0, 3.86); g.poly(ar(1.5, 2.1, 0, 2.85), BR2, .06); g.poly(ar(1.5, 1.6, 0, 2.6), (.03, .022, .018), .09); g.box(.5, 2.5, 0, .12, (.36, .355, .34), .8)
    T.foot = Polygon([V(k, 4.0, 0)[:2] for k in range(32)]); T.parts = [T.foot]; SN = (.20, .197, .188)
    # lawns behind a low granite wall, hedge round the car park, flagpole and parking sign
    for a, b in (((90.0, -251.2), (95.9, -276.6)), ((95.9, -276.6), (104.5, -275.6)), ((90.0, -251.2), (97, -250.7))): bar(T, a, b, .35, .34, SN)
    for i, (a, b) in enumerate((((114.5, -266.4), (132, -265.3)), ((132, -265.3), (151, -264.2)), ((113.3, -251), (113.6, -265.9)))): haek(T, a, b, .8, 1.1, 40 + i)
    T.block([(100.45, -259.05), (100.55, -259.05), (100.55, -258.95), (100.45, -258.95)], 0, 9.5, W); q = T.face((98.4, -284.6), (98.95, -284.85)); T.block([(98.65, -284.75), (98.71, -284.75), (98.71, -284.69), (98.65, -284.69)], 0, 2.3, (.35, .36, .37)); q.label(.3, 1.85, .6, .65, .05, 'P', '#ffffff', '#1d4fa8'); q.label(.3, 1.35, .6, .28, .05, '2 timer', '#ffffff', '#1d4fa8')
    # the garden of the monastery: fieldstone wall, iron fence and hedge along the pavement
    FA, FB = (101.9, -300.0), (113.8, -320.1); f = bar(T, FA, FB, .45, .42, (.17, .165, .16)); [f.poly([(x + .05, z), (x + .42, z + .02), (x + .38, z + .17), (x + .08, z + .16)], cc, .24) for i in range(int(f.L / .5)) for x, z, cc in ((i * .5, .03, (.23, .21, .19)), (i * .5 + .02, .22, (.14, .145, .15)))]
    o_ = f.p(0, 0, -.55)[:2], f.p(f.L, 0, -.55)[:2]; haek(T, *o_, .8, 1.55, 51, (.05, .07, .022)); railing(T, FA, FB, .42, 1.95, (.07, .04, .03), .2); T.trees = [(105.8, -297.0, .55), (109.2, -302.5, .6), (113.0, -309.5, .5)]
    T.pois = [('Det gamle vandtårn', 'kultur', 'water_tower', on(255, 0, 3.86).p(1.5, 0, 1.5)[:2])]; H.append(T)
    # ---- the monastery wings: long low yellow house with red-brown windows, gate to the garden at its corner
    YM, RBR, BB = (.70, .54, .27), (.16, .03, .02), (.4, (.02, .02, .022)); a, b = (118.2, -291.1), (118.2, -327.6); L = b[1] and math.dist(a, b); u = P(f=RBR, c=YM)
    h = house('Klosterstræde 1', [a, b], [P(base=BB, win=[([(i + .5) / 12 for i in range(12)], 1.15, 1.15, 2.4, 3, 2, u)], area=[(.925, .955, 0, 2.3, RBR)], band=[(2.95, .12, W, .2)])], D=8.6, e=3.05, r=3.9, wall=YM, roof=TILE, side=YM); f = h.face(a, b)
    k = h.face(f.p(L, 0, -8.6)[:2], f.p(0, 0, -8.6)[:2]); k.rect(0, k.L, 0, .4, BB[1], .03); [k.window((i + .5) * L / 12, 1.15, 2.4, 1.15, 3, 2, RBR, .08, .05) for i in range(12) if i not in (3, 8)]; [k.rect((i + .5) * L / 12 - .5, (i + .5) * L / 12 + .5, .1, 2.35, RBR, .05) for i in (3, 8)]          # court side guessed
    for s in (.06, .19, .33, .47, .60, .73, .90): q = f.p(s * L, 0, -4.3)[:2]; h.block([(q[0] - .35, q[1] - .35), (q[0] + .35, q[1] - .35), (q[0] + .35, q[1] + .35), (q[0] - .35, q[1] + .35)], 6.5, 7.9 if s < .85 else 8.2, (.55, .55, .53))
    g = h.face(b, f.p(L, 0, -8.6)[:2]); g.rect(0, g.L, 0, .4, BB[1], .03); [g.window(x, 1.05, 2.45, 1.45, 4, 3, RBR, .08, .05) for x in (1.75, 6.4)]; [g.poly(q, (.33, .35, .38), .06) for q in ([(-.15, 2.95), (4.3, 6.95), (4.3, 7.15), (-.15, 3.2)], [(8.75, 2.95), (8.75, 3.2), (4.3, 7.15), (4.3, 6.95)])]
    def pier(h, q, w, z): h.block([(q[0] - w / 2, q[1] - w / 2), (q[0] + w / 2, q[1] - w / 2), (q[0] + w / 2, q[1] + w / 2), (q[0] - w / 2, q[1] + w / 2)], 0, z, YM); h.block([(q[0] - w / 2 - .08, q[1] - w / 2 - .08), (q[0] + w / 2 + .08, q[1] - w / 2 - .08), (q[0] + w / 2 + .08, q[1] + w / 2 + .08), (q[0] - w / 2 - .08, q[1] + w / 2 + .08)], z, z + .14, (.30, .17, .10)); h.parts = h.parts + [Polygon([(q[0] - w / 2, q[1] - w / 2), (q[0] + w / 2, q[1] - w / 2), (q[0] + w / 2, q[1] + w / 2), (q[0] - w / 2, q[1] + w / 2)])]
    pier(h, (114.2, -320.8), .75, 2.6); pier(h, (115.6, -323.2), .75, 2.55); bar(h, (115.9, -323.6), (118.3, -327.4), .35, 1.95, YM, (.36, .10, .055)); k = bar(h, (115.3, -322.7), (114.5, -321.3), .07, 2.0, RBR); [k.rect(.1 + i * .19, .16 + i * .19, 1.1, 1.8, (.05, .04, .03), .05) for i in range(8)]
    pier(h, (125.2, -334.3), .8, 2.7); bar(h, f.p(L, 0, -8.5)[:2], (125.2, -334.0), .35, 2.2, YM, (.36, .10, .055)); h.trees = [(121.5, -331.6, .5)] if 0 else []; add(h)
    # ---- no. 3-5: yellow house with a half-hipped gable, and a low building along the pavement
    a, b = (126.9, -349.65), (152.8, -349.7); L = math.dist(a, b); u = P(f=W, c=YM); FA_, RZ, KN = 3.35, 4.7, 6.15
    h = house('Klosterstræde 3', [a, b], [P(win=[([.08, .2, .32, .44, .56, .68, .80, .92], 1.0, 1.1, 2.6, 2, 3, u)], dorm=[([.16], 1.5, 1.2, 'flat', (.16, .17, .18), P(nx=2))])], D=10.1, e=FA_, r=RZ, wall=YM, roof=TILE, side=YM, ends=(0, 1)); g = h.face((126.9, -339.5), a); w2 = g.L / 2; q = w2 * (KN - FA_) / RZ
    g.rect(0, g.L, 0, FA_, YM); g.poly([(0, FA_), (g.L, FA_), (g.L - q, KN), (q, KN)], YM); h.slope([g.p(q - .3, KN - .1, .35), g.p(g.L - q + .3, KN - .1, .35), g.p(w2, FA_ + RZ + .02, -.02), g.p(w2, FA_ + RZ + .02, -.02)], TILE); g.poly([(q, KN), (g.L - q, KN), (w2, FA_ + RZ)], YM, -.03); g.box(q - .3, g.L - q + .3, KN - .28, KN - .1, W, .35)
    [g.window(x, 1.05, 2.75, 1.15, 2, 3, W, .09, .05) for x in (2.9, 7.2)]; [g.box(x - .72, x + .72, .9, 1.05, W, .14) for x in (2.9, 7.2)]; g.window(w2 - .1, 4.55, 5.55, .95, 2, 2, W, .08, .05); f = h.face(a, b)
    for s in (.05, .4, .8): p = f.p(s * L, 0, -5.05)[:2]; h.block([(p[0] - .4, p[1] - .4), (p[0] + .4, p[1] - .4), (p[0] + .4, p[1] + .4), (p[0] - .4, p[1] + .4)], 7.6, 9.1, (.52, .52, .50))
    pier(h, (126.8, -338.7), .8, 2.7); add(h)
    a, b = (128.6, -353.0), (132.4, -360.5); h = house('Klosterstræde 5, sidebygning', [b[::1], a][::-1], [P(band=[(2.35, .1, (.24, .26, .29), .16)])], D=4.6, e=2.45, r=1.5, wall=YM, roof=TILE, side=YM); f = h.face(a, b); f.window(3.6, 1.25, 1.85, .5, 1, 1, (.20, .17, .13), .07, .05); p = f.p(5.2, 0, -2.3)[:2]; h.block([(p[0] - .6, p[1] - .4), (p[0] + .6, p[1] - .4), (p[0] + .6, p[1] + .4), (p[0] - .6, p[1] + .4)], 3.6, 5.0, (.55, .55, .54))
    bar(h, (127.0, -349.8), a, .35, 2.45, YM, (.24, .26, .29)); add(h); return H
def klosterstraede2():
    """Klosterstraede south of the side street by no. 24, down to Voldgade and Markedsgade. All from Street View by Google, October 2025. The two yellow brick houses stand 3.2 m further east than on the map: measured in Street View and seen on the
    aerial picture. Guessed: courtyard sides, the wing along the side street, most of the long front towards the car park at Markedsgade"""
    H = []; W = (.70, .70, .68); WL = LineString([(123.3, -363.8), (146, -409.2)]); at = lambda s: WL.interpolate(s).coords[0]; GR = (.075, .085, .095)
    def fransk(f, x, z, w): [f.box(x - w / 2, x + w / 2, zz, zz + .05, GR, .12, .08) for zz in (z + .08, z + .92)]; [f.rect(x - w / 2 + i * w / round(w / .13), x - w / 2 + i * w / round(w / .13) + .025, z + .08, z + .95, GR, .115) for i in range(round(w / .13) + 1)]
    def win(f, x, z0, z1, w, nx, rail=False, nz=2, fr=W): f.rect(x - w / 2 - .06, x + w / 2 + .06, z0 - .12, z0, (.55, .55, .53), .07); f.window(x, z0, z1, w, nx, nz, fr, .09, .05); rail and fransk(f, x, z0, w * (.5 if nx == 3 else .98))
    def pipe(f, x, z, c=(.33, .37, .41)): f.box(x - .06, x + .06, .1, z, c, .16)
    def trapperum(f, a, b, z):                              # stairwell in pale concrete: glass strips on both sides, white door, curved top
        m = (a + b) / 2; CO2 = (.56, .57, .57); f.box(a, b, 0, z, CO2, .10); f.poly([(a, z), (b, z)] + [(m + (b - a) / 2 * math.cos(t), z + .75 * math.sin(t)) for t in [math.pi * i / 8 for i in range(1, 8)]], (.40, .42, .43), .10)
        for u in (a + .5, b - .5): [f.window(u, z0, z1, .72, 1, 1, W, .07, .12) for z0, z1 in ((.15, 2.45), (2.95, 5.2), (5.3, z - .25))]
        f.rect(m - .62, m + .62, .1, 2.45, W, .12); f.rect(m - .5, m + .5, .15, 2.3, (.62, .63, .63), .135); f.rect(m - .07, m + .07, .55, 2.0, BLACK, .15); [f.rect(a + 1.0, b - 1.0, zz, zz + .02, (.36, .37, .37), .11) for zz in (3.0, 3.9, 4.8, 5.7, 6.6)]; [pipe(f, u, z - .1) for u in (a - .1, b + .1)]
    # ---- nos. 26-32: orange brick and pale concrete panels, three storeys, cut-off corner with three-part windows
    S0 = 32.6; OB, CO, TG = B(.50, .19, .095), (.50, .515, .505), (.15, .065, .045); base = (.38, (.34, .34, .335)); F3 = [(.8, 2.65), (3.75, 5.55), (6.7, 8.35)]
    c1, c2, c3 = (123.3, -363.8), (120.4, -363.1), (101.1, -373.9); h = house('Klosterstræde 26-32', [at(S0), c1, c2, c3], [P(), P(cham=True), P()], D=9.3, e=8.9, r=3.1, wall=OB, roof=TG, side=OB); f, k, g = h.face(at(S0), c1), h.face(c1, c2), h.face(c2, c3); X = lambda s: f.L * (S0 - s) / S0
    for q, a, b, z in ((f, X(S0), X(18.6), 6.55), (f, X(13.9), X(5.4), 6.55), (f, X(5.4), X(0), 2.95), (k, 0, k.L, 2.95), (g, 0, g.L, 2.95)):
        q.rect(a, b, z, 8.9, CO, .03); [q.rect(a, b, zz, zz + .025, (.30, .31, .305), .04) for zz in (2.95, 3.7, 4.45, 5.2, 5.95, 6.7, 7.45, 8.2) if zz >= z]
    for q in (f, k, g): q.rect(0, q.L, 0, *base, .035); q.box(0, q.L, 8.75, 8.95, (.10, .11, .12), .34, .1)
    for z0, z1 in F3:
        for s, w, n in ((3.9, .95, 2), (7.4, .95, 2), (11.75, 1.8, 3), (19.6, 1.8, 3), (23.9, .95, 2), (27.2, .95, 2), (30.5, 1.8, 3)): win(f, X(s), z0, z1, w, n, True)
        win(f, X(.62), z0, z1, .5, 1); win(k, k.L / 2, z0, z1, 1.85, 3, True); [win(f, X(s), z0 + .55, z1 - .35, .42, 1, nz=1) for s in (9.5, 21.8)]
        for i in range(6): win(g, 2.0 + i * 3.5, z0, z1, .95 if i % 2 else 1.8, 2 if i % 2 else 3, True)
    for a, b in ((13.6, 9.0), (5.4, 9.0), (18.8, 23.2)): [f.rect(min(X(a), X(b)), max(X(a), X(b)), z, z + .09, (.30, .07, .045), .02) for z in (.85, 1.75, 2.62, 3.8, 4.7, 5.52)]
    trapperum(f, X(18.4), X(14.1), 9.1); pipe(f, X(S0) + .12, 8.8); H.append(h); k.label(k.L / 2 + 1.1, 3.35, .5, .5, .06, 'BO', '#ffffff', '#b3262a'); f.label(X(14.9), 1.7, .5, .45, .15, '28-32', '#ffffff', '#2d3338')
    # ---- no. 34: the same, one storey lower: red brick, windows in the edge of the roof, gable with a pale top
    RB2, LB = B(.42, .125, .07), (.60, .61, .59); h = house('Klosterstræde 34', [at(50.76), at(S0)], [P()], D=9.6, e=7.35, r=3.3, wall=RB2, roof=TG, side=RB2, ends=(1, 0)); f = h.face(at(50.76), at(S0)); X = lambda s: 50.76 - s
    f.rect(0, f.L, 0, *base, .035); f.box(0, f.L, 6.5, 7.35, LB, .06); f.box(0, f.L, 7.25, 7.42, (.10, .11, .12), .34, .1); f.rect(0, f.L, 6.45, 6.52, (.10, .11, .12), .08)
    for s, r_ in ((34.3, 1), (37.4, 1), (43.2, 1), (46.4, 0), (49.0, 1)): [win(f, X(s), z0, z1, .95, 2, bool(r_)) for z0, z1 in ((.8, 2.65), (3.85, 5.7))]; f.box(X(s) - .72, X(s) + .72, 6.55, 7.4, (.10, .11, .12), .2); f.rect(X(s) - .62, X(s) + .62, 6.62, 7.3, GLASS, .215)
    trapperum(f, X(41.6), X(38.7), 7.6); pipe(f, .12, 7.2); g = h.face(f.p(0, 0, -9.6)[:2], at(50.76)); m = g.L / 2; k_ = 3.3 / m
    g.rect(0, g.L, 0, *base, .035); y = 5.75; g.poly([(0, y), (g.L, y), (g.L, 7.35), (m, 10.6), (0, 7.35)], CO, .03); [g.rect(max(0, (z - 7.35) / k_), g.L - max(0, (z - 7.35) / k_), z, z + .025, (.30, .31, .305), .04) for z in (6.5, 7.25, 8.0, 8.75, 9.5)]
    [win(g, 6.0, z0, z1, .5, 1) for z0, z1 in ((.8, 2.6), (3.8, 5.5), (6.6, 8.0))]; g.label(8.2, 2.75, .8, .6, .05, 'BO', '#ffffff', '#b3262a'); g.label(8.1, 2.2, 1.9, .22, .05, '‹ Klosterstræde 34A & 34B', '#ffffff', '#1d4fa8'); H.append(h)
    # ---- nos. 36-40: red-brown brick flats in three storeys over a cellar, bays between grey balconies, windows round the corners
    h_k = lambda p, q, d: (q[0] + (p[0] - q[0]) * d / math.dist(p, q), q[1] + (p[1] - q[1]) * d / math.dist(p, q)); BR, GB, TR, DK = B(.31, .125, .08), (.43, .445, .465), (.30, .10, .055), (.05, .035, .035); a, b, c = (114.3, -482.4), (167.3, -451.6), (150.7, -417.7); ZE = 9.9
    h = house('Klosterstræde 36-40', [a, b, h_k(b, c, 5.45)], [P(), P()], D=10.9, e=ZE, r=4.3, wall=BR, roof=TR, side=BR, ends=(1, 0)); g, f = h.face(a, b), h.face(b, c); X = lambda s: f.L - s; FL = [(2.2, 3.5), (5.1, 6.45), (8.0, 9.35)]
    n = h.face(c, f.p(f.L, 0, -10.9)[:2]); k = h.face(n.p(n.L, 0, 0)[:2], n.p(n.L, 0, -5.45)[:2]); n.rect(0, n.L, 0, ZE, BR); f.rect(f.L - 5.45, f.L, 0, ZE, BR); k.rect(0, k.L, 0, ZE, BR)
    top = n.p(n.L / 2, ZE + 4.3, -5.45); C_ = lambda x, o: n.p(x, ZE - .24, o); [h.slope([p, q, top, top], TR) for p, q in ((C_(n.L + .3, .3), C_(-.3, .3)), (C_(-.3, .3), C_(-.3, -5.45)), (C_(n.L + .3, -5.45), C_(n.L + .3, .3)))]          # hipped north end
    h.foot = Polygon([a, b, c, n.p(n.L, 0, 0)[:2], h.face(a, b).p(0, 0, -10.9)[:2]]).buffer(0); q = Polygon([n.p(0, 0, 0)[:2], n.p(n.L, 0, 0)[:2], n.p(n.L, 0, -5.5)[:2], n.p(0, 0, -5.5)[:2]]); h.foot = h.foot.intersection(LineString([a, b, c]).buffer(10.95, cap_style=2, join_style=2)); h.parts = h.parts + [q]
    def karnap(q, x, w, z0, z1, d=1.0):                     # square bay from the first floor up through the eaves, one wide window on each floor
        q0, q1 = q.p(x - w / 2, 0, d)[:2], q.p(x + w / 2, 0, d)[:2]; w0, w1 = q.p(x - w / 2, 0, -1.6)[:2], q.p(x + w / 2, 0, -1.6)[:2]; m = h.face(q0, q1); L_, R_ = h.face(w0, q0), h.face(q1, w1); [y.rect(0, y.L, z0, z1, BR) for y in (m, L_, R_)]
        h.quad([(*w0, z0), (*w1, z0), (*q1, z0), (*q0, z0)], (.16, .13, .115)); h.lid([q0, q1, w1, w0], z1, (.13, .13, .135), True); [y.box(-.1, y.L + .1, z1 - .02, z1 + .12, (.20, .20, .205), .12) for y in (m, L_, R_)]
        for u, v in FL[1:]: win(m, m.L / 2, u, v, m.L - .5, 2)
    def altan(q, x0, x1, z, d=1.25):                        # balcony: slab and pale steel front
        q.box(x0, x1, z - .16, z, (.30, .30, .295), d); e0, e1 = q.p(x0, 0, d)[:2], q.p(x1, 0, d)[:2]; w0, w1 = q.p(x0, 0, 0)[:2], q.p(x1, 0, 0)[:2]
        for s0, s1 in ((e0, e1), (w0, e0), (e1, w1)): m = h.face(s0, s1); m.box(0, m.L, z - .1, z + .95, GB, 0, -.04); m.box(0, m.L, z + 1.0, z + 1.05, (.55, .56, .57), .02, -.05)
        q.window((x0 + x1) / 2, z + .02, z + 2.1, .85, 1, 2, W, .08, .05)
    def opgang(q, x, nr):                                   # stairs: glass door in a dark brick frame, small windows between the floors
        q.rect(x - .78, x + .78, 0, 2.55, DK, .06); q.box(x - 1.0, x + 1.0, 0, .16, (.30, .32, .34), .75); q.rect(x - .5, x + .5, .16, 2.4, W, .08); q.rect(x - .36, x + .36, .4, 2.25, GLASS, .095)
        [win(q, x, z, z + 1.05, .95, 2, nz=1) for z in (4.0, 6.9)]; q.poly([(x + .2 * math.cos(t), 2.85 + .2 * math.sin(t)) for t in [math.pi * i / 6 for i in range(12)]], (.72, .72, .70), .1); q.label(x, 2.85, .22, .18, .115, nr, '#222222', '#dcdcd8')
    kaeld = lambda q, x: q.window(x, .32, 1.02, 1.2, 2, 1, (.50, .52, .53), .09, .04)
    for q in (g, f, n): q.rect(0, q.L, 0, .2, (.36, .35, .34), .05); q.box(0, q.L, ZE - .22, ZE, (.10, .07, .06), .3, .1)
    for s, nr in ((8.1, '36'), (18.6, '38'), (29.1, '40')): opgang(f, X(s), nr)
    for z0, z1 in FL: win(f, X(1.35), z0, z1, 2.4, 2); [win(f, X(s), z0, z1, 1.15, 2) for s in (5.3, 32.0)]; win(n, 1.0, z0, z1, 1.7, 1); win(n, 7.4, z0, z1, 1.2, 2)
    for z0, z1 in FL[1:]: win(f, X(36.75), z0, z1, 1.9, 1); win(g, g.L - 1.1, z0, z1, 1.95, 1); win(f, X(34.6), z0, z1, 1.0, 2); f.box(0, .16, z0, z1, W, .1); g.box(g.L - .16, g.L, z0, z1, W, .1); f.box(f.L - .16, f.L, z0, z1, W, .1); n.box(0, .16, z0, z1, W, .1)
    win(f, X(34.9), *FL[0], 1.05, 2); win(g, g.L - 1.9, *FL[0], 1.05, 2)
    for s, w, k_ in ((11.85, 1.9, 2), (15.5, 2.7, 3), (21.6, 2.6, 3), (25.25, 1.9, 2)): win(f, X(s), *FL[0], w, k_)
    v = h.face(g.p(0, 0, -10.9)[:2], a); v.rect(0, v.L, 0, .2, (.36, .35, .34), .05); karnap(v, 4.6, 2.5, 3.95, 10.7, .9); [altan(v, 5.95, 7.7, z, 1.05) for z in (4.95, 7.85)]; win(v, 4.7, 2.15, 3.45, 1.5, 2); win(v, 8.9, .75, 2.15, 1.25, 2); kaeld(v, 4.7); [win(v, v.L - 1.1, z0, z1, 1.95, 2) for z0, z1 in FL[1:]]; v.box(.35, .44, .2, ZE - .3, (.36, .38, .40), .14, .05)        # the end towards Frisegade
    [kaeld(f, X(s)) for s in (5.2, 11.8, 15.6, 21.7, 25.3, 32.0)]; f.label(X(36.0), 4.35, 1.5, .24, .05, 'Klosterstræde', '#ffffff', '#1d3f8e')
    for s, l_, r_ in ((12.9, 17.2, 9.3), (24.0, 27.8, 19.8)): karnap(f, X(s), 3.0, 4.6, 10.75); [altan(f, X(l_), X(s + 1.5), z) for z in (4.75, 7.65)]; [altan(f, X(s - 1.5), X(r_), z) for z in (4.75, 7.65)]
    [pipe(f, X(s), ZE - .1, (.30, .30, .31)) for s in (9.15, 28.0)]
    for z in (4.75, 7.65): altan(n, 3.0, 5.6, z)
    # the long side towards the car park: four stairs, bays and balconies in turn
    for i, x in enumerate((6.4, 20.4, 34.4, 47.6)): opgang(g, x, ''); pipe(g, x + 1.0, ZE - .1, (.30, .30, .31))
    for m in (2.6, 10.6, 16.4, 24.6, 30.4, 38.4, 43.9, 51.6, 56.6):
        karnap(g, m, 2.5, 4.6, 10.75); win(g, m, *FL[0], 1.5, 2); kaeld(g, m); r1 = m + 3.0 if m not in (43.9, 2.6, 16.4, 30.4) else m + 2.6; [altan(g, m + 1.25, r1, z) for z in (4.75, 7.65)]
    for q, xs in ((f, (X(12.9), X(24.0), X(33.5))), (g, (10.6, 24.6, 38.4, 51.6))):                  # flat dormers above
        for x in xs: h_ = ZE + .75; q.rect(x - 1.2, x + 1.2, h_, h_ + 1.35, (.50, .52, .54), -.95); q.window(x, h_ + .2, h_ + 1.2, 2.1, 3, 1, W, .08, -.92); q.box(x - 1.35, x + 1.35, h_ + 1.35, h_ + 1.5, (.40, .42, .44), -.7, -3.0); [h.quad(p if u > 0 else p[::-1], (.45, .47, .49)) for u in (-1, 1) for p in [[q.p(x + u * 1.2, h_, -.95), q.p(x + u * 1.2, h_ + .1, -2.7), q.p(x + u * 1.2, h_ + 1.35, -2.7), q.p(x + u * 1.2, h_ + 1.35, -.95)]]]
    # concrete wall, green transformer box and hedge between the footpath by the flats and the drive to the car park
    p, d = n.p(1.7, 0, 2.0)[:2], n.p(24, 0, 2.0)[:2]; k = bar(h, d, p, .2, 1.45, (.30, .30, .285)); bar(h, p, n.p(1.7, 0, 2.6)[:2], .2, 1.45, (.30, .30, .285))
    q = [n.p(x, 0, o)[:2] for x, o in ((2.1, 2.15), (2.1, 2.95), (4.6, 2.95), (4.6, 2.15))]; h.block(q[::-1], 0, 1.3, (.10, .14, .075)); h.block([n.p(x, 0, o)[:2] for x, o in ((4.7, 2.12), (4.7, 3.03), (2.0, 3.03), (2.0, 2.12))], 1.3, 1.42, (.17, .20, .14)); h.parts = h.parts + [Polygon(q)]
    t = h.face(q[2], q[1]); [t.rect(i * .16, i * .16 + .02, .1, 1.3, (.05, .07, .04), .01) for i in range(17)]; haek(h, n.p(5.2, 0, 2.65)[:2], n.p(17, 0, 2.65)[:2], .8, 1.15, 61, (.075, .085, .022)); h.trees = [(*n.p(5.8, 0, 2.6)[:2], .42)]
    u = h.face(n.p(1.59, 0, 1.9)[:2], n.p(1.59, 0, 2.6)[:2]); u.label(.38, 1.0, .5, .5, .03, 'P', '#ffffff', '#15171a'); H.append(h)
    # ---- nos. 7 and 9: two-storey houses of yellow-grey brick, nine windows wide, blue double door under a stone pediment
    AX = [1.8, 4.7, 7.6, 10.5, 16.9, 20.0, 23.1, 26.2]; NM = 13.7; BD = (.028, .075, .155); SK = (.075, .078, .085); ST = (.36, .325, .26); u7 = (142.4, -378.5), (155.4, -404.9); u9 = (159.4, -412.9), (172.5, -439.6)
    def fag(f, x, z0, z1, w=1.0):                           # window with a low brick arch, two casements and a heavy sill on brackets
        r1 = .16; f.poly([(x - w / 2, z0), (x + w / 2, z0)] + [(x + w / 2 * math.cos(t), z1 - r1 + r1 * math.sin(t)) for t in [math.pi * i / 6 for i in range(7)]], W, .04); m = z0 + (z1 - z0) * .60
        for u in (-1, 1): y = x + u * w * .245; f.rect(y - w * .19, y + w * .19, z0 + .09, m - .04, GLASS, .055); f.rect(y - w * .19, y + w * .19, m + .05, z1 - r1 * .9, GLASS, .055); f.rect(y - w * .19, y + w * .19, z0 + (m - z0) * .5, z0 + (m - z0) * .5 + .035, W, .06)
        f.box(x - w / 2 - .16, x + w / 2 + .16, z0 - .13, z0, (.11, .11, .10), .14)
    def kvist(f, x, z): f.poly([(x - .5, z), (x + .5, z)] + [(x + .5 * math.cos(t), z + .26 + .2 * math.sin(t)) for t in [math.pi * i / 6 for i in range(7)]], W, .05); [f.rect(x + a - .19, x + a + .19, z + .06, z + .33, GLASS, .065) for a in (-.23, .23)]
    def doer(f, z, n):                                      # portal: pilasters, entablature, pediment
        f.rect(NM - 1.05, NM + 1.05, z, z + 3.05, ST, .06); [f.box(NM + a - .2, NM + a + .2, z, z + 2.85, ST, .2) for a in (-.95, .95)]; f.box(NM - 1.3, NM + 1.3, z + 2.85, z + 3.3, ST, .24); f.box(NM - 1.5, NM + 1.5, z + 3.3, z + 3.42, (.20, .19, .165), .36); f.poly([(NM - 1.5, z + 3.42), (NM + 1.5, z + 3.42), (NM, z + 4.05)], ST, .3)
        h.quad([f.p(NM - 1.55, z + 3.42, .36), f.p(NM, z + 4.12, .36), f.p(NM, z + 4.12, 0), f.p(NM - 1.55, z + 3.42, 0)], (.13, .125, .11)); h.quad([f.p(NM, z + 4.12, .36), f.p(NM + 1.55, z + 3.42, .36), f.p(NM + 1.55, z + 3.42, 0), f.p(NM, z + 4.12, 0)], (.13, .125, .11))
        f.rect(NM - .68, NM + .68, z, z + 2.75, W, .08); f.rect(NM - .55, NM + .55, z, z + 2.0, BD, .1); f.rect(NM - .55, NM + .55, z + 2.12, z + 2.65, (.03, .05, .065), .1); f.rect(NM - .015, NM + .015, z, z + 2.0, BLACK, .11); f.rect(NM - .03, NM + .03, z + 2.12, z + 2.65, BD, .11)
        for a in (-.28, .28): [f.rect(NM + a - .17, NM + a + .17, z + p0, z + p1, (.02, .055, .12), .11) for p0, p1 in ((.15, .55), (.7, 1.2), (1.32, 1.85))]
        x = NM - 1.95; f.box(x - .02, x + .02, z + 2.3, z + 2.35, BLACK, .35, 0); m = f.p(x, 0, .35)[:2]; h.block([(m[0] - .1, m[1] - .1), (m[0] + .1, m[1] - .1), (m[0] + .1, m[1] + .1), (m[0] - .1, m[1] + .1)], z + 2.0, z + 2.4, (.10, .10, .09)); f.label(NM + 1.6, z + 1.9, .24, .24, .05, n, '#ffffff', '#1d3f8e')
    for nr, (a, b), D, wall, G0, G1, U0, U1, ZE, zd in (('7', u7, 12.0, B(.315, .25, .14), 2.3, 3.85, 5.15, 6.6, 7.9, .75), ('9', u9, 12.0, B(.285, .245, .17), 1.95, 3.6, 4.75, 6.35, 7.35, 1.2)):
        h = villa('Klosterstræde ' + nr, a, b, D, e=ZE, r=4.4, wall=wall, roof=SK, hip=(1, 1), ov=.45); f, s, k, n = h.F; L = f.L
        for q in h.F:
            q.rect(0, q.L, 0, .32, (.20, .175, .155), .06); nr == '9' and q.rect(0, q.L, .32, 1.35, (.27, .215, .15), .03); q.box(-.2, q.L + .2, ZE - .3, ZE - .02, (.12, .105, .08) if nr == '7' else (.05, .04, .032), .42, .02)
        if nr == '7': [q.box(.1 + i * .42, .28 + i * .42, ZE - .62, ZE - .3, (.20, .165, .105), .3) for q in (f, s, n) for i in range(int(q.L / .42))]; [q.box(0, q.L, ZE - .78, ZE - .66, (.27, .215, .13), .08) for q in (f, s, n)]
        for x in AX: fag(f, x, G0, G1); fag(f, x, U0, U1); kvist(f, x, .42 if nr == '7' else .45)
        fag(f, NM, U0, U1); doer(f, zd, nr); [pipe(f, x, ZE - .3) for x in (.12, L - .12)]
        for x in (6.0,): fag(s, x, G0, G1); fag(s, x, U0, U1); kvist(s, x, .45)
        fag(n, 5.5, G0, G1); fag(n, 5.5, U0, U1); [fag(k, x, z0, z1) for x in (1.9, 5.1, 8.3, 11.5, 14.7, 17.9, 21.1, 24.3, 27.5) for z0, z1 in ((G0, G1), (U0, U1))]          # garden side guessed
        for x in (6.5, L - 6.5): q = f.p(x, 0, -D / 2)[:2]; h.block([(q[0] - .5, q[1] - .4), (q[0] + .5, q[1] - .4), (q[0] + .5, q[1] + .4), (q[0] - .5, q[1] + .4)], ZE + 3.4, ZE + 5.3, (.36, .28, .17)); h.block([(q[0] - .6, q[1] - .5), (q[0] + .6, q[1] - .5), (q[0] + .6, q[1] + .5), (q[0] - .6, q[1] + .5)], ZE + 5.3, ZE + 5.45, (.22, .18, .12))
        if nr == '7':
            for i in range(4): f.box(NM - 1.7 - .3 * i, NM + 1.7 + .3 * i, 0, zd * (4 - i) / 4, (.27, .245, .22), .55 + .26 * i, 0)
            for x in (NM - 1.6, NM + 1.6): f.box(x - .03, x + .03, .5, 1.75, BLACK, .5, .45); h.quad([f.p(x - .02, 1.7, .5), f.p(x + .02, 1.7, .5), f.p(x + (.02 if x > NM else -.02), 1.35, 1.25), f.p(x - .02, 1.35, 1.25)], BLACK)
            h.parts = h.parts + [Polygon([f.p(NM - 2.6, 0, 0)[:2], f.p(NM + 2.6, 0, 0)[:2], f.p(NM + 2.6, 0, 1.3)[:2], f.p(NM - 2.6, 0, 1.3)[:2]])]
            c_ = n.p(4.3, 0, 1.2)[:2]; O_ = [(c_[0] + 2.0 * math.cos(math.pi * i / 4 + .3), c_[1] + 2.0 * math.sin(math.pi * i / 4 + .3)) for i in range(8)]; h.block(O_, 0, 6.6, wall); h.block([(c_[0] + (x - c_[0]) * 1.12, c_[1] + (y - c_[1]) * 1.12) for x, y in O_], 6.35, 6.6, (.16, .13, .09))          # stair turret at the north end
            for i in range(8): p0, p1 = O_[i], O_[(i + 1) % 8]; h.slope([(*p0, 6.6), (*p1, 6.6), (*c_, 7.5), (*c_, 7.5)], SK); w_ = h.face(p0, p1); i % 2 and all(not h.foot.buffer(.1).contains(Point(w_.p(x, 0, .25)[:2])) for x in (.1, w_.L - .1)) and [w_.window(w_.L / 2, z, z + 1.2, .7, 2, 2, W, .08, .04) for z in (2.6, 4.7)]
            h.parts = h.parts + [Polygon(O_)]
        else:                                               # broad granite steps along the front, down on both sides, with iron rails
            f.box(NM - 1.3, NM + 1.9, 0, zd, (.215, .22, .21), 1.35, 0); [f.rect(NM - 1.3, NM + 1.9, z, z + .02, (.10, .105, .10), 1.36) for z in (.38, .78)]
            for i in range(5): z = zd * (5 - i) / 6; f.box(NM - 1.3 - .28 * (i + 1), NM - 1.3 - .28 * i, 0, z, (.235, .24, .23), 1.35, 0); f.box(NM + 1.9 + .28 * i, NM + 1.9 + .28 * (i + 1), 0, z, (.235, .24, .23), 1.35, 0)
            R0, R1, RT = f.p(NM - 1.3, 0, 1.3), f.p(NM + 1.9, 0, 1.3), zd + .85
            for (x0, z0), (x1, z1) in (((NM - 1.3, RT), (NM + 1.9, RT)), ((NM - 2.7, .9), (NM - 1.3, RT)), ((NM + 1.9, RT), (NM + 3.3, .9))): f.poly([(x0, z0), (x1, z1), (x1, z1 + .05), (x0, z0 + .05)], BLACK, 1.3); w_ = h.face(f.p(L, 0, 0)[:2], f.p(0, 0, 0)[:2]); w_.poly([(L - x1, z1), (L - x0, z0), (L - x0, z0 + .05), (L - x1, z1 + .05)], BLACK, -1.29)
            for x, z in ((NM - 2.7, 0), (NM - 1.3, zd), (NM + 1.9, zd), (NM + 3.3, 0)): f.box(x - .025, x + .025, z, z + .87, BLACK, 1.32, 1.27)
            h.parts = h.parts + [Polygon([f.p(NM - 2.7, 0, 0)[:2], f.p(NM + 3.3, 0, 0)[:2], f.p(NM + 3.3, 0, 1.35)[:2], f.p(NM - 2.7, 0, 1.35)[:2]])]
        H.append(h)
    # ---- brick wall with a blue gate north of no. 7; iron fence on a stone foot between the two houses, a tall lime behind it
    h = H[-2]; YB = B(.36, .27, .14); f = h.face((133.1, -361.2), (142.4, -378.5)); 
    def mur(x0, x1, z, th=.4, top=(.30, .22, .13)): q = [f.p(x0, 0, 0)[:2], f.p(x1, 0, 0)[:2], f.p(x1, 0, -th)[:2], f.p(x0, 0, -th)[:2]]; h.block(q, 0, z, YB); h.block([f.p(x, 0, o)[:2] for x, o in ((x0 - .05, .07), (x1 + .05, .07), (x1 + .05, -th - .07), (x0 - .05, -th - .07))], z, z + .1, top); h.parts = h.parts + [Polygon(q)]
    mur(-.6, 4.1, 2.35, .5); mur(4.1, 5.0, 2.55, .75); mur(7.2, 8.05, 2.55, .75); mur(8.05, f.L, 2.1); q = h.face(f.p(5.0, 0, -.3)[:2], f.p(7.2, 0, -.3)[:2]); bar(h, q.p(0, 0, 0)[:2], q.p(q.L, 0, 0)[:2], .1, 2.1, (.03, .085, .16)); [q.rect(i * .2, i * .2 + .02, .05, 2.1, (.012, .035, .081), .06) for i in range(1, 11)]; q.rect(1.08, 1.13, .05, 2.1, BLACK, .065)
    f = h.face(u7[1], u9[0]); a, b = f.p(1.5, 0, -.35)[:2], f.p(f.L, 0, -.35)[:2]; bar(h, a, b, .4, .5, (.25, .235, .215)); railing(h, a, b, .5, 1.95, (.07, .055, .045), .15); railing(h, f.p(0, 0, -.35)[:2], a, .05, 1.9, (.07, .055, .045), .13)
    h.parts = h.parts + [Polygon([f.p(0, 0, -.3)[:2], a, f.p(1.5, 0, -.5)[:2], f.p(0, 0, -.5)[:2]])]
    for x in (0.05, 1.5, 4.0, 6.4, f.L - .1): p = f.p(x, 0, -.35)[:2]; h.block([(p[0] - .05, p[1] - .05), (p[0] + .05, p[1] - .05), (p[0] + .05, p[1] + .05), (p[0] - .05, p[1] + .05)], 0, 2.15, (.07, .055, .045))
    h.trees = [(*f.p(5.3, 0, -3.0)[:2], .85), (143.5, -366.5, .5)]; return H

_FW = LineString([(-15.6, -190.2), (-12.9, -202.5), (-10.2, -220), (-9.8, -223), (-8.6, -230.1), (-6.6, -242.7)]); _FS = LineString([(-1.8, -255.9), (5.5, -286)]); _FE = LineString([(-1.4, -217.8), (1.6, -230.1), (4.8, -241.9), (6.4, -245.2), (8.1, -251.9), (16.6, -284.8)])
def frisegade():
    """Frisegade from Store Kirkestraede to Trollestraede and Lille Kirkestraede. Street View by Google, September and October 2025; the corner shop at no. 2 also from visitors' pictures (2018, compared with 2025) and its photo on Google Maps.
    Guessed: courtyard sides, the far part of the Brogade fronts, and the gable of no. 11 in Lille Kirkestraede"""
    H = []; W = (.72, .72, .70); GR = (.20, .22, .24); LEAD = (.21, .235, .26); at = lambda l, s: l.interpolate(s).coords[0]
    def vest(l, s0, s1, name, seg, **kw): h = house(name, [at(l, s1), at(l, s0)], [seg], **kw); H.append(h); return h, h.face(at(l, s1), at(l, s0)), lambda s: (s1 - s) * math.dist(at(l, s1), at(l, s0)) / (s1 - s0)
    def oest(s0, s1, name, seg, **kw): h = house(name, [at(_FE, s0), at(_FE, s1)], [seg], **kw); H.append(h); return h, h.face(at(_FE, s0), at(_FE, s1)), lambda s: (s - s0) * math.dist(at(_FE, s1), at(_FE, s0)) / (s1 - s0)
    def pipe(f, x, z, c=(.30, .33, .36)): f.box(x - .055, x + .055, .05, z, c, .15)
    def win(f, x, z0, z1, w=1.0, nx=2, fr=W, sill=(.20, .20, .20), nz=2): f.rect(x - w / 2 - .08, x + w / 2 + .08, z0 - .13, z0 - .02, sill, .09); f.window(x, z0, z1, w, nx, nz, fr, .085, .045)
    def ram(f, x, z0, z1, w, nx, c, fr=W, t=.17, cap=True): f.rect(x - w / 2 - t, x + w / 2 + t, z0 - .16, z1 + t, c, .05); cap and f.box(x - w / 2 - t - .06, x + w / 2 + t + .06, z1 + t, z1 + t + .1, c, .13); f.box(x - w / 2 - t - .05, x + w / 2 + t + .05, z0 - .26, z0 - .14, c, .13); f.window(x, z0, z1, w, nx, 2, fr, .08, .07)
    def fransk(f, x, z0, z1, w=1.2, rail=1.0):              # tall window with an iron rail
        f.rect(x - w / 2 - .06, x + w / 2 + .06, z0, z1 + .05, W, .04); [f.rect(x + a - w * .19, x + a + w * .19, z0 + .12, z1 - .1, GLASS, .055) for a in (-w * .24, w * .24)]
        [f.box(x - w / 2 - .1, x + w / 2 + .1, z, z + .04, GR, .16, .11) for z in (z0 + .06, z0 + rail)]; n = round(w / .12); [f.rect(x - w / 2 - .08 + i * (w + .14) / n, x - w / 2 - .06 + i * (w + .14) / n, z0 + .06, z0 + rail, GR, .15) for i in range(n + 1)]
    def tand(f, x0, x1, z, c, d=.24, st=.34): f.box(x0, x1, z, z + .2, c, d, 0); under(f, x0, x1, z, d, c); [f.box(x0 + .06 + i * st, x0 + .06 + i * st + .16, z - .16, z, c, d * .7, 0) for i in range(int((x1 - x0) / st))]
    def under(f, x0, x1, z, o, c, o0=0): f.h.quad([f.p(x0, z, o0), f.p(x1, z, o0), f.p(x1, z, o), f.p(x0, z, o)], tuple(v * .6 for v in c[:3]))
    def spir(h, f, x, t, z): p = f.p(x, 0, -t)[:2]; h.block([(p[0] - .04, p[1] - .04), (p[0] + .04, p[1] - .04), (p[0] + .04, p[1] + .04), (p[0] - .04, p[1] + .04)], z, z + .42, LEAD)
    def fuge(f, x0, x1, z0, z1, c, st=.42): [f.rect(x0, x1, z0 + i * st, z0 + i * st + .025, c, .045) for i in range(1, int((z1 - z0) / st) + 1)]
    kv = lambda xs, w=1.25, hh=1.55, t=.7, k='tri': (xs, w, hh, k, LEAD, P(t=t, cheek=(.55, .56, .56), rc=LEAD, cap=LEAD))
    # ---- no. 2, Marius Mortensens Eftf.: ochre over a panelled shop front in brown, green and dark red, door on the cut corner
    OC, BR, DR, GN, GD = (.68, .46, .20), (.095, .042, .03), (.24, .022, .022), (.022, .07, .042), '#d9b45c'; a, c, b, d = at(_FW, 11.7), (-15.6, -190.2), (-16.9, -189.5), (-26.8, -190.85)
    h = house('Marius Mortensens Eftf.', [a, c, b, d], [P(), P(cham=True), P()], D=9.4, e=6.7, r=4.0, wall=OC, roof=TILEB, side=OC); H.append(h); f, k, g = h.face(a, c), h.face(c, b), h.face(b, d); L = f.L; q3 = 4.3
    for i in range(6): win(f, 1.15 + i * 1.98, 4.45, 6.05, 1.1, 2, W, (.40, .27, .12), 3)
    win(k, k.L / 2, 4.4, 6.05, 1.05, 2, W, (.40, .27, .12), 3); [win(g, x, 4.45, 6.0, .95, 2, W, (.40, .27, .12), 3) for x in (1.4, 3.6, 5.8, 8.0)]
    for q, x0, x1 in ((f, .15, L), (k, 0, k.L), (g, 0, q3)):
        q.rect(x0, x1, 0, .5, (.30, .29, .27), .06); q.rect(x0, x1, .5, 3.05, BR, .06); q.box(x0, x1, 3.05, 3.85, DR, .2); q.box(x0, x1, 3.85, 4.0, BR, .32); q.box(x0, x1, 2.98, 3.08, BR, .26)
    for x0, x1, dr in ((.35, 2.35, 0), (2.65, 3.65, 1), (3.95, 6.0, 0), (6.7, 8.75, 0), (9.05, 11.2, 0)):
        x1 = min(x1, L - .25)
        if dr: f.rect(x0, x1, .15, 3.0, GN, .075); f.rect(x0 + .22, x1 - .22, .95, 2.2, GLASS, .09); f.rect(x0 + .1, x1 - .1, 2.4, 2.92, GLASS, .09); continue
        f.rect(x0, x1, .6, 3.0, GN, .075); f.rect(x0 + .08, x1 - .08, 2.35, 2.95, (.05, .13, .105), .09); m = (x0 + x1) / 2; q = lambda s, z: f.p(s, z, .095); h.glass([q(x0 + .1, .72), q(x1 - .1, .72), q(x1 - .1, 2.28), q(x0 + .1, 2.28)], 'madvarer', (.13, .15, 1.55, .73))
    for x in (2.5, 3.8, 6.35, 8.9): f.box(x - .13, x + .13, .5, 3.05, BR, .16)
    f.rect(6.15, 6.55, .7, 2.9, GN, .17)
    f.label(L / 2, 3.45, 4.2, .42, .23, 'Marius Mortensens Eftf.', GD); f.label(1.6, 3.45, 2.4, .36, .23, 'Vin Piber Tobak', GD); f.label(L - 1.55, 3.45, 2.4, .36, .23, 'Vin Piber Tobak', GD); g.label(q3 / 2, 3.45, 2.6, .42, .23, 'Vin & Tobak', GD)
    m = k.L / 2; k.box(-.05, k.L + .05, 3.05, 4.2, DR, .24); k.poly([(-.05, 4.2), (k.L + .05, 4.2)] + [(m + (m + .05) * math.cos(t), 4.2 + .3 * math.sin(t)) for t in [math.pi * i / 8 for i in range(1, 8)]], BR, .25); k.label(m, 3.72, .95, .5, .27, 'MM 1865', GD); k.label(m, 2.78, .8, .3, .1, 'Frisegade 2', GD, '#4d0b0b'); k.rect(m - .42, m + .42, .15, 2.5, GLASS, .08)
    for x in (.12, k.L - .12): k.rect(x - .09, x + .09, .6, 2.95, DR, .09)
    g.rect(.25, 2.2, .7, 2.95, DR, .08); g.rect(.3, 2.15, 1.9, 2.9, (.05, .13, .105), .09); g.label(1.22, 1.35, .9, .5, .1, 'BORN 1865', GD); g.rect(2.45, 3.9, .7, 2.95, GN, .08); g.rect(2.6, 3.75, .85, 2.2, GLASS, .09)
    g.rect(5.0, 6.0, .25, 2.7, W, .05); g.rect(5.12, 5.88, 2.2, 2.6, GLASS, .065); g.rect(0, g.L, 0, .35, (.14, .14, .14), .035); win(g, 7.9, 1.2, 2.6, .95, 2, W, (.40, .27, .12), 3); pipe(g, 4.45, 6.6); [q.box(0, q.L, 6.5, 6.68, (.12, .12, .12), .3, .1) for q in (f, k, g)]
    h.block([k.p(x, 0, o)[:2] for x, o in ((-.1, .06), (-.1, .5), (k.L + .1, .5), (k.L + .1, .06))][::-1], 0, .15, (.42, .41, .38))
    # ---- no. 4, Thea: pale grey with blue-grey trim, smooth blocks round the shop windows, panelled gate
    PG, TR, SP = (.55, .56, .56), (.115, .125, .145), (.63, .63, .62); h, f, X = vest(_FW, 11.7, 25.4, 'Thea', P(), D=9.6, e=7.0, r=4.1, wall=PG, roof=TILEB); L = f.L
    f.rect(0, L, 0, 3.55, SP, .03); [f.rect(0, L, z, z + .022, (.36, .36, .36), .04) for z in (.55, .98, 1.41, 1.84, 2.27, 2.7, 3.12)]; f.box(0, L, 3.55, 3.72, TR, .13); f.box(0, L, 3.72, 3.86, TR, .24); tand(f, 0, L, 6.72, TR, .34)
    ram(f, X(24.2), 4.55, 6.15, 1.75, 3, TR, W); [ram(f, X(s), 4.55, 6.1, 1.0, 2, TR, W) for s in (21.5, 19.4, 17.25, 15.15, 13.05)]
    def thea(s0, s1, dr):                                   # three panes with slim fluted columns, small panes on top; the middle one is the door
        x0, x1 = X(s1), X(s0); w = x1 - x0; f.rect(x0 - .06, x1 + .06, 0, 3.12, TR, .05); f.rect(x0, x1, 0, .5, (.42, .43, .43), .06); y = [x0 + .05, x0 + w * .385, x0 + w * .615, x1 - .05]
        for i in range(3):
            u, v = y[i] + .1, y[i + 1] - .1; n = 3 if i == 1 else 4; [f.rect(u + j * (v - u) / n + .025, u + (j + 1) * (v - u) / n - .025, 2.5, 3.02, GLASS, .065) for j in range(n)]
            if i == 1 and dr: f.rect(u, v, .12, 2.42, (.30, .31, .32), .065); f.rect(u + .14, v - .14, .55, 2.25, GLASS, .08); f.label((u + v) / 2, 1.85, .5, .3, .085, 'Thea', GD)
            else: q = lambda s, z: f.p(s, z, .065); h.glass([q(u, .6), q(v, .6), q(v, 2.42), q(u, 2.42)], 'gave' if i else 'cafe', (.13, .15, 1.55 if v - u > 1 else .8, .73)); f.label((u + v) / 2, 2.12, min(.9, v - u - .1), .4, .085, 'Thea', GD)
        for z in y[1:3]: f.box(z - .08, z + .08, .3, 3.1, W, .14)
    thea(17.8, 22.25, True); thea(12.65, 17.0, False); a, b = X(25.05), X(23.0); f.poly([(a - .12, 0), (b + .12, 0), (b + .12, 2.95)] + [((a + b) / 2 + (b - a + .24) / 2 * math.cos(t), 2.95 + .26 * math.sin(t)) for t in [math.pi * i / 8 for i in range(1, 8)]] + [(a - .12, 2.95)], (.44, .45, .45), .05)
    [f.rect(a + .22 + i * .27, a + .44 + i * .27, 2.62, 3.0, GLASS, .065) for i in range(6)]; f.box(a, b, 2.4, 2.52, W, .16); f.rect(a, b, 0, 2.4, (.115, .125, .145), .06); m = (a + b) / 2; f.rect(m - .07, m + .07, 0, 2.4, W, .09)
    for u in (-.75, -.33, .33, .75): [f.rect(m + u - .15, m + u + .15, z0, z1, (.48, .49, .49), .08) for z0, z1 in ((.15, .75), (.88, 1.45), (1.58, 2.0), (2.1, 2.32))]
    f.box(X(19.55) - .02, X(19.55) + .02, 3.3, 3.36, BLACK, 1.0, 0); m = X(19.55); h.quad([f.p(m, 2.75, .3), f.p(m, 2.75, 1.0), f.p(m, 3.3, 1.0), f.p(m, 3.3, .3)], BLACK); h.quad([f.p(m, 2.75, 1.0), f.p(m, 2.75, .3), f.p(m, 3.3, .3), f.p(m, 3.3, 1.0)], BLACK)
    for u in (1, -1): p, q = (f.p(m + .02 * u, 0, .3)[:2], f.p(m + .02 * u, 0, 1.0)[:2]); y = h.face(p, q) if u > 0 else h.face(q, p); y.label(.35, 3.03, .62, .4, .01, 'Thea', '#ffffff', '#0d0d0d')
    f.rect(X(21.2), X(15.4), 7.55, 9.0, (.055, .058, .062), -.9); [f.window(X(21.2) + .55 + i * .81, 8.15, 8.85, .7, 1, 1, W, .07, -.87) for i in range(7)]; f.box(X(21.2) - .15, X(15.4) + .15, 9.0, 9.14, (.055, .058, .062), -.65, -3.6); under(f, X(21.2) - .15, X(15.4) + .15, 9.0, -.65, (.055, .058, .062), -3.6)          # the wide flat dormer
    for x, s in ((X(21.2), 1), (X(15.4), -1)): q = [f.p(x, 7.5, -.9), f.p(x, 9.0, -.9), f.p(x, 9.0, -3.0), f.p(x, 7.5, -1.0)]; h.quad(q if s > 0 else q[::-1], (.055, .058, .062))
    pipe(f, .06, 6.9, (.62, .63, .62)); pipe(f, L - .06, 6.9, (.62, .63, .62)); h.pois = [('Thea', 'mad', 'cafe', f.p(X(19.6), 0, 2.5)[:2])]
    # ---- nos. 6-8, Boligselskabet Fjordparken: yellow-brown brick from the 1980s, two bays clad with boards, low arches over the windows
    YB, CO, BD, BD2 = B(.40, .255, .145), (.60, .595, .56), (.33, .30, .265), (.62, .63, .62); S0, S1 = 25.4, 47.45; h, f, X = vest(_FW, S0, S1, 'Fjordparken', P(), D=9.8, e=6.85, r=3.9, wall=YB, roof=TILE); L = f.L
    f.rect(0, L, 0, .22, (.40, .39, .37), .035); f.box(0, L, 2.72, 3.12, CO, .05); f.box(0, L, 6.72, 6.9, (.20, .22, .235), .34, .1)
    def bue(a, b, c=YB): m = (a + b) / 2; f.poly([(a, 2.55), (b, 2.55)] + [(m + (b - a) / 2 * math.cos(t), 2.6 + .24 * math.sin(t)) for t in [math.pi * i / 8 for i in range(9)]], c, .058)
    for s0, s1 in ((29.6, 32.15), (33.1, 35.85), (36.45, 39.55), (40.1, 42.6)):
        a, b = X(s1), X(s0); bue(a, b); f.rect(a, b, .2, 2.58, W, .06); [f.rect(a + .1, b - .1, z0, z1, GLASS, .075) for z0, z1 in ((.3, .62), (.74, 2.12), (2.24, 2.5))]; f.rect(a + .14, b - .14, .8, 1.55, (.30, .33, .34), .08); s0 < 39 and f.label((a + b) / 2, 1.3, 1.7, .34, .09, 'Fjordparken', '#1d2c4d', '#aab2b4')
    a, b = X(28.6), X(25.75); bue(a, b); f.rect(a, b, .1, 2.58, W, .06); f.rect(a + .12, a + .85, .25, 2.4, GLASS, .075); [f.rect(a + 1.05, b - .1, z0, z1, GLASS, .075) for z0, z1 in ((.3, .62), (.74, 2.12), (2.24, 2.5))]; f.label(a - .22, 2.35, .16, .24, .06, '6', '#111111')
    f.label(X(27.0), 3.62, 2.3, .42, .06, 'Fjordparken', '#161616'); f.poly([(X(28.2), 3.7), (X(28.0), 3.7), (X(27.75), 4.02), (X(27.35), 3.78), (X(27.35), 3.88), (X(27.75), 4.15)], BLACK, .06)
    a, b = X(46.25), X(43.8); bue(a, b, (.05, .05, .05)); f.rect(a, b, 0, 2.6, (.05, .05, .052), .055); f.rect(a + .1, b - .1, .5, 1.7, (.21, .21, .2), .057)          # closed iron gate, daylight behind it
    [f.box(a, b, z, z + .05, (.45, .46, .46), .13, .08) for z in (.12, 1.05, 2.15)]; [f.rect(a + i * .136, a + i * .136 + .03, .08, 2.35, (.45, .46, .46), .12) for i in range(18)]; [_ring(f, (a + b) / 2 + u, 1.45, .2, (.45, .46, .46), .135) for u in (-.6, .6)]; f.box((a + b) / 2 - .05, (a + b) / 2 + .05, 0, 2.4, (.45, .46, .46), .14)
    for s, z0, w in ((26.5, 4.65, .95), (28.0, 4.0, .75), (33.65, 4.6, .95), (35.2, 4.0, .8), (40.65, 4.0, .8), (42.4, 4.0, .8), (44.25, 4.0, .8), (45.95, 4.55, .95)): win(f, X(s), z0, 5.5, w, 1, W, (.25, .22, .19), 1 if z0 > 4.2 else 2)
    for s0, s1 in ((30.15, 33.0), (36.85, 39.6)):           # the bays
        a, b = X(s1), X(s0); q0, q1, w0, w1 = (f.p(x, 0, o)[:2] for x, o in ((a, .75), (b, .75), (a, -.5), (b, -.5))); m, l_, r_ = h.face(q0, q1), h.face(w0, q0), h.face(q1, w1)
        for y, c in ((m, BD), (l_, BD2), (r_, BD2)): y.rect(0, y.L, 3.05, 6.95, c); [y.rect(0, y.L, 3.05 + i * .27, 3.08 + i * .27, tuple(v * .7 for v in c), .012) for i in range(1, 15)]; y.box(-.05, y.L + .05, 6.85, 7.0, (.20, .22, .235), .1)
        h.quad([(*w0, 3.05), (*w1, 3.05), (*q1, 3.05), (*q0, 3.05)], (.4, .39, .37)); win(m, m.L / 2, 4.2, 5.95, 2.1, 2, W, BD2); [win(y, y.L * .62, 4.2, 5.95, .55, 1, W, BD2) for y in (l_, r_)]; h.slope([(*q0, 6.98), (*q1, 6.98), f.p(b, 7.6, -1.4), f.p(a, 7.6, -1.4)], (.20, .22, .235)); [h.quad(p + p[2:], (.20, .22, .235)) for p in ([(*q1, 6.95), f.p(b, 6.95, -1.4), f.p(b, 7.6, -1.4)], [f.p(a, 6.95, -1.4), (*q0, 6.95), f.p(a, 7.6, -1.4)])]
    [pipe(f, X(s), 6.8, (.5, .52, .52)) for s in (33.05, 36.8)]
    q = f.p(X(43.2), 0, .35)[:2]; h.block([(q[0] - .35, q[1] - .2), (q[0] + .35, q[1] - .2), (q[0] + .35, q[1] + .2), (q[0] - .35, q[1] + .2)], 0, 1.2, (.12, .125, .05))
    # ---- no. 10, Alexander den Store: white and cream corner house with stucco blocks, cut corner, long front towards Brogade
    CR, HV = (.62, .59, .51), (.76, .76, .74); G = LineString([(-7.7, -244.5), (-55.1, -256.3)]); a, b, c, d = at(G, 12.8), (-7.7, -244.5), (-6.6, -242.7), at(_FW, 47.45); h = house('Alexander den Store', [a, b, c, d], [P(), P(cham=True), P()], D=9.2, e=6.85, r=3.7, wall=CR, roof=TILE, side=CR); H.append(h); g, k, f = h.face(a, b), h.face(b, c), h.face(c, d); Y = lambda s: g.L - s; X = lambda s: 52.35 - s
    def pille(q, x0, x1, z0, z1): q.rect(x0, x1, z0, z1, HV, .06); fuge(q, x0, x1, z0, z1, (.40, .40, .385), .38)
    for q in (g, k, f): q.rect(0, q.L, 0, .4, (.42, .41, .38), .07); q.box(0, q.L, 3.72, 3.95, HV, .2); q.box(0, q.L, 3.95, 4.05, HV, .3); q.box(0, q.L, 2.78, 2.86, HV, .1); q.box(0, q.L, 6.35, 6.6, HV, .16); q.box(0, q.L, 6.6, 6.85, HV, .32); under(q, 0, q.L, 6.6, .32, HV); under(q, 0, q.L, 3.95, .3, HV)
    def butik(q, x0, x1, t=None, base=.45):
        q.rect(x0, x1, base, 2.72, HV, .065); n = max(2, round((x1 - x0) / .45)); [q.rect(x0 + .06 + i * (x1 - x0 - .12) / n + .02, x0 + .06 + (i + 1) * (x1 - x0 - .12) / n - .02, 2.12, 2.64, GLASS, .08) for i in range(n)]; p = lambda s, z: q.p(s, z, .08); h.glass([p(x0 + .08, base + .08), p(x1 - .08, base + .08), p(x1 - .08, 2.04), p(x0 + .08, 2.04)], 'restaurant', (.13, .15, 1.0, .73)); t and q.label((x0 + x1) / 2, t[1], x1 - x0 - .2, t[2], .1, t[0], t[3], *t[4:])
    def ov(q, x, w=1.05, nx=2): q.rect(x - w / 2 - .16, x + w / 2 + .16, 4.1, 6.05, HV, .06); q.box(x - .13, x + .13, 5.95, 6.25, HV, .16); q.window(x, 4.3, 5.9, w, nx, 2, HV, .08, .075)
    ov(f, X(48.7)); ov(f, X(50.85)); ov(k, k.L / 2, .8); f.rect(X(49.95), X(49.6), 4.15, 6.0, HV, .06); f.rect(.95, f.L - .65, 2.95, 3.6, tuple(v * .94 for v in CR), .045)
    pille(f, 0, .75, .4, 2.75); pille(f, X(50.05), X(49.35), .4, 2.75); pille(f, X(48.05), f.L, .4, 2.75); pille(f, 0, .6, 4.1, 6.3); pille(f, f.L - .35, f.L, 4.1, 6.3); LB = '#f0f2ee'
    for u, v in ((X(51.55), X(50.1)), (X(49.3), X(48.1))): butik(f, u, v, ('ALEXANDER', 1.35, .26, '#25306e', '#a9b3a5')); f.label((u + v) / 2, 1.08, .8, .18, .1, 'DEN STORE', '#25306e', '#a9b3a5')
    k.rect(0, k.L, .4, 3.7, HV, .06); m = k.L / 2; k.rect(m - .5, m + .5, .3, 2.6, (.60, .61, .60), .075); k.rect(m - .38, m + .38, .5, 2.5, GLASS, .09); k.label(m, 3.22, 1.5, .3, .1, 'ALEXANDER', '#25306e', '#e9e6dc'); k.label(m, 2.98, .9, .16, .1, 'DEN STORE', '#b08a2e', '#e9e6dc'); tr = [k.p(m + 1.0 * math.cos(t), 0, .05 + .75 * math.sin(t))[:2] for t in [math.pi * i / 6 for i in range(7)]][::-1]; h.block(tr, 0, .28, (.46, .45, .42)); h.lid(tr, .28, (.46, .45, .42), True)
    for i, s in enumerate((1.2, 2.6, 4.0, 5.5, 7.0, 8.7)): ov(g, Y(s), .95 if s > 1 else 1.05)
    for i, s in enumerate((1.15, 2.7, 4.15, 5.55, 7.05, 8.65)): butik(g, Y(s) - .5, Y(s) + .5, [('TAKE-AWAY', .85, .2, LB), None, ('GRÆSK GRILL', .85, .2, LB), None, None, None][i])
    for s0, s1 in ((0, .55), (1.75, 2.1), (3.3, 3.55), (4.75, 4.95), (6.15, 6.45), (7.65, 8.05), (9.25, 9.7), (12.3, 12.8)): pille(g, Y(s1), Y(s0), .4, 2.75)
    a, b = Y(12.2), Y(9.9); q0, q1, w0, w1 = (g.p(x, 0, o)[:2] for x, o in ((a + .45, .6), (b - .45, .6), (a, 0), (b, 0)))                     # bay at the far end
    for u, v in ((w0, q0), (q0, q1), (q1, w1)): y = h.face(u, v); y.rect(0, y.L, 3.6, 6.85, HV); y.window(y.L / 2, 4.3, 5.9, min(.95, y.L - .2), 2 if y.L > 1 else 1, 2, HV, .08, .02); y.box(-.05, y.L + .05, 6.6, 6.9, HV, .12); y.box(-.05, y.L + .05, 3.75, 4.0, HV, .1)
    h.quad([(*w0, 3.6), (*w1, 3.6), (*q1, 3.6), (*q0, 3.6)], HV); h.lid([w0, q0, q1, w1], 6.9, LEAD, True); g.rect(a + .5, b - .5, .4, 2.7, HV, .065); g.rect(a + .62, b - .62, .5, 2.55, GLASS, .08)
    [g.window(Y(s), .02, .34, .8, 1, 1, HV, .05, .08) for s in (2.7, 4.15, 5.55, 7.05)]; pipe(f, f.L - .06, 6.8, (.6, .61, .6))
    p = g.p(Y(2.3), 0, .55)[:2]; m = h.face(g.p(Y(3.1), 0, .55)[:2], g.p(Y(1.5), 0, .55)[:2]); BL = (.02, .045, .24); m.box(0, 1.6, .42, .48, BL, .22, -.2); m.box(0, 1.6, .6, .95, BL, -.22, -.27); [m.box(x, x + .08, 0, .45, BL, .2, -.2) for x in (.08, 1.44)]; h.pois = [('Alexander den Store', 'mad', 'restaurant', k.p(k.L / 2, 0, 2.5)[:2])]          # the blue bench
    # ---- corner south of Brogade: grey-white plaster, two storeys, moulded window frames
    GW, TP = (.58, .59, .60), (.63, .64, .645); BG_ = LineString([(-6.2, -253.2), (-35.9, -260.9)]); a, b, c, d = at(_FS, 4.75), (-1.8, -255.9), (-6.2, -253.2), at(BG_, 20.2); h = house('Frisegade 12', [a, b, c, d], [P(), P(cham=True), P()], D=9.2, e=7.0, r=3.9, wall=GW, roof=TILEB, side=GW); H.append(h); f, k, g = h.face(a, b), h.face(b, c), h.face(c, d); X = lambda s: f.L - s
    for q in (f, k, g): q.box(0, q.L, 3.55, 3.7, TP, .1); q.box(0, q.L, 3.7, 3.78, TP, .2); q.box(0, q.L, 6.75, 7.0, (.16, .165, .17), .32, .05); q.rect(0, q.L, 0, .25, (.40, .40, .40), .03)
    [(ram(f, X(s), .95, 2.75, 1.05, 2, TP), ram(f, X(s), 4.3, 6.1, 1.0, 2, TP)) for s in (.95, 3.45)]; ram(k, k.L / 2, .95, 2.75, 1.65, 3, TP); ram(k, k.L / 2, 4.3, 6.0, 1.65, 3, TP)
    for s in (1.7, 4.7, 7.0, 9.7, 12.6, 15.2, 18.1): ram(g, s, 4.2, 5.75, 1.0, 2, TP)
    for s in (1.9, 7.2, 9.6, 15.1): ram(g, s, .95, 2.45, 1.0, 2, TP)
    for s in (4.5, 12.5): g.rect(s - .68, s + .68, 0, 2.75, TP, .05); g.box(s - .8, s + .8, 2.75, 2.88, TP, .18); g.rect(s - .5, s + .5, .1, 2.6, (.36, .37, .36), .065); [g.rect(s + u - .17, s + u + .17, .95, 2.05, GLASS, .08) for u in (-.22, .22)]; g.rect(s - .42, s + .42, 2.2, 2.5, GLASS, .08)
    pipe(f, .08, 6.8); pipe(g, 8.4, 6.8); g.label(.55, 3.3, .75, .2, .05, 'Brogade', '#ffffff', '#1d3f8e')
    # ---- yellow brick terrace down to Trollestraede: windows in pairs between the downpipes
    GB, SB = B(.43, .29, .145), (.33, .33, .32); S0 = 4.75; S1 = _FS.length; a, b, c, d = (-3.3, -289.2), (4.6, -287.1), (5.5, -286.0), at(_FS, S0); h = house('Frisegade 12A-F', [a, b, c, d], [P(), P(cham=True), P(dorm=[kv([(S1 - s) / (S1 - S0) for s in (8.0, 14.6, 20.4, 27.0)], 1.7, 1.75, .75)])], D=8.4, e=7.1, r=3.9, wall=GB, roof=TILE, side=GB); H.append(h); g, k, f = h.face(a, b), h.face(b, c), h.face(c, d); X = lambda s: S1 - s
    for q in (g, k, f): q.rect(0, q.L, 0, .48, (.44, .44, .43), .05); q.box(0, q.L, 6.62, 6.76, B(.25, .14, .08), .08); q.box(0, q.L, 6.88, 7.12, (.11, .13, .14), .34, .1); q.rect(0, q.L, 3.62, 3.67, B(.24, .15, .075), .02)
    for s in (6.9, 9.75, 13.2, 16.0, 19.5, 22.4, 26.0, 28.8): win(f, X(s), 1.15, 2.7, 1.12, 2, W, SB, 1); win(f, X(s), 4.35, 5.65, 1.05, 2, W, SB, 1)
    [pipe(f, X(s), 6.9, (.24, .29, .32)) for s in (11.35, 17.85, 24.5)]; [win(q, x, z0, z1, w, n, W, SB, 1) for q, x, w, n in ((k, k.L / 2, .7, 1), (g, 2.2, 1.05, 2), (g, 5.6, 1.05, 2)) for z0, z1 in ((1.15, 2.7), (4.35, 5.65))]
    # ---- no. 3: low house over a cellar, white window frames, grey stone foot, wooden gate at the south end
    LG, SG = (.33, .325, .305), (.185, .175, .17); h, f, X = oest(.05, 11.4, 'Frisegade 3', P(dorm=[kv([.158, .44, .70], 1.45, 1.6)]), D=9.5, e=4.05, r=4.2, wall=LG, roof=TILE); L = f.L
    f.rect(0, X(7.85), 0, 1.22, SG, .05); f.box(0, X(7.85), 1.22, 1.3, (.36, .35, .34), .09); f.rect(X(7.6), X(8.0), 0, 1.0, SG, .06); f.rect(X(9.75), L, 0, 1.0, SG, .06); tand(f, 0, L, 3.75, (.58, .575, .55), .22)
    [ram(f, X(s), 1.95, 3.25, .98, 2, (.62, .61, .59), cap=False) for s in (1.05, 2.45, 3.8, 5.35, 6.85)]; [(f.rect(X(s) - .62, X(s) + .62, .28, 1.0, W, .065), f.rect(X(s) - .54, X(s) + .54, .36, .93, (.30, .32, .30), .075)) for s in (1.0, 2.45, 5.4, 6.85)]
    f.rect(X(3.75) - .52, X(3.75) + .52, 0, 1.5, (.40, .40, .38), .07); f.rect(X(3.75) - .32, X(3.75) + .32, .2, 1.3, GLASS, .085); [bar(h, f.p(X(3.75) + u, 0, .1)[:2], f.p(X(3.75) + u, 0, .9)[:2], .04, .95, BLACK, solid=False) for u in (-.75, .75)]
    a, b = X(8.0), X(9.75); f.rect(a, b, 0, 2.2, (.055, .035, .028), .04); [f.rect(a + i * .115, a + i * .115 + .035, .04, 2.15, (.15, .095, .075), .055) for i in range(16)]; f.box(a - .1, b + .1, 2.2, 2.42, (.55, .545, .52), .1); f.poly([(a, 2.6), (b, 2.6), (b, 3.2)] + [((a + b) / 2 + (b - a) / 2 * math.cos(t), 3.2 + .25 * math.sin(t)) for t in [math.pi * i / 8 for i in range(1, 8)]] + [(a, 3.2)], (.29, .285, .265), .02); pipe(f, L - .1, 4.0); f.label((a + b) / 2, 2.31, .14, .16, .12, '3', '#111111')
    [spir(h, f, L * t, 1.0, 5.75) for t in (.158, .44, .70)]
    q = h.face(f.p(1.9, 0, 1.2)[:2], f.p(2.8, 0, 1.2)[:2]); BU = (.03, .20, .42); [q.box(x, x + .04, 0, .55, BU, .02, -.02) for x in (0, .3, .6, .9)]; q.box(0, .94, 0, .05, BU, .02, -.3); [q.poly([(.47 + a * .24, 1.35), (.47 + a * .1, .5), (.47 + a * .1 + .05, .5), (.47 + a * .24 + .05, 1.35)] if a > 0 else [(.47 - .24, 1.35), (.47 - .1, .5), (.47 - .05, .5), (.47 - .19, 1.35)], BU, 0) for a in (-1, 1)]; q.rect(.2, .78, 1.1, 1.4, BU, .01)          # the blue bicycle stand
    # ---- no. 5: pale plaster, five windows wide, glazed white door
    BE = (.40, .375, .33); h, f, X = oest(11.4, 24.0, 'Frisegade 5', P(dorm=[kv([(s - 11.4) / 12.6 for s in (13.1, 14.8, 18.0, 20.6)], 1.35, 1.55)]), D=9.0, e=5.45, r=4.1, wall=BE, roof=TILE); L = f.L
    f.rect(0, L, 0, .3, BLACK, .04); f.box(0, L, 2.68, 2.78, (.66, .65, .62), .09); tand(f, 0, L, 5.15, (.66, .65, .62), .22)
    for s, w, n in ((12.9, 1.0, 2), (14.8, 1.0, 2), (16.8, 1.0, 2), (18.9, 1.0, 2), (21.6, 1.45, 3)): win(f, X(s), 3.2, 4.6, w, n); s != 16.8 and win(f, X(s), 1.0, 2.25, w, n)
    f.rect(X(16.8) - .56, X(16.8) + .56, .05, 2.4, W, .06); f.rect(X(16.8) - .4, X(16.8) + .4, 1.0, 1.95, GLASS, .075); f.rect(X(16.8) - .45, X(16.8) + .45, 2.08, 2.3, GLASS, .075); [spir(h, f, X(s), 1.1, 7.15) for s in (13.1, 14.8, 18.0, 20.6)]; pipe(f, L - .05, 5.4)
    # ---- no. 7: gabled middle, open gateway to the car park behind
    PL = (.375, .365, .335); s0, s1 = 24.0, 36.2; F = lambda s: (s - s0) / (s1 - s0); h, f, X = oest(s0, s1, 'Frisegade 7', P(dorm=[kv([F(26.3), F(34.3)], 1.2, 1.45)], port=[(F(32.0), F(35.55), 2.65)], portc=LEAD), D=8.6, e=6.05, r=4.0, wall=PL, roof=TILE); L = f.L
    def gavl(h, f, x0, x1, ze, za, wall, wins, roof=TILE):   # wide flush gable through the eaves with its own roof
        m = (x0 + x1) / 2; f.poly([(x0, h.e_), (x1, h.e_), (x1, ze), (m, za), (x0, ze)], wall, .03); bk = 4.2
        for x, u in ((x0, -1), (x1, 1)): q = [f.p(x, h.e_ - .3, .03), f.p(x, ze, .03), f.p(x, ze, -bk), f.p(x, h.e_ - .3, -.3)]; h.quad(q if u < 0 else q[::-1], wall); h.slope([f.p(x + u * .25, ze - .12, .3), f.p(m, za + .06, .3), f.p(m, za + .06, -bk), f.p(x + u * .25, ze - .12, -bk)], roof)
        for (ax, az), (bx, bz) in (((x0 - .25, ze - .12), (m, za + .06)), ((m, za + .06), (x1 + .25, ze - .12))): f.poly([(ax, az - .3), (bx, bz - .3), (bx, bz), (ax, az)], (.66, .65, .62), .3)
        bkf = h.face(f.p(x1, 0, -bk)[:2], f.p(x0, 0, -bk)[:2]); bkf.poly([(0, h.e_), (x1 - x0, h.e_), (x1 - x0, ze), ((x1 - x0) / 2, za), (0, ze)], tuple(v * .9 for v in wall[:3]))
        for s, z0, z1, w, n, r_ in wins: fransk(f, s, z0, z1, w) if r_ else win(f, s, z0, z1, w, n)
    h.e_ = 6.05; gavl(h, f, X(27.55), X(33.1), 8.0, 9.7, PL, [(X(28.7), 6.2, 7.85, 1.0, 2, 1), (X(30.3), 6.75, 7.75, .95, 2, 0), (X(31.85), 6.2, 7.85, 1.0, 2, 1)])
    a, b = X(32.0), X(35.55); f.rect(0, a - .28, 0, .32, BLACK, .04); [win(f, X(s), 4.05, 5.45, 1.0, 2) for s in (25.25, 26.95, 28.7, 30.3, 31.85)]; [win(f, X(s), 1.05, 2.5, 1.0, 2) for s in (25.25, 26.95, 28.7, 30.3)]; fransk(f, X(34.2), 3.2, 5.4, 1.15); [f.box(u, v, 5.8, 6.03, (.66, .65, .62), .2, 0) for u, v in ((0, X(27.4)), (X(33.3), L))]; f.label(X(31.2), 1.95, .42, .42, .05, 'P', '#b3262a', '#eceae4'); pipe(f, L - .05, 6.0); spir(h, f, X(30.33), 0, 9.7)
    LANE7 = [f.p(X(33.78), 0, 3.0)[:2], f.p(X(33.78), 0, -9.0)[:2]]
    # ---- no. 9: old rose plaster, gable with three openings, white band, three tall windows with rails
    RO, LI = (.33, .235, .21), (.70, .69, .67); s0, s1 = 36.2, 53.3; F = lambda s: (s - s0) / (s1 - s0); h, f, X = oest(s0, s1, 'Frisegade 9', P(dorm=[kv([F(39.3), F(50.0)], 1.7, 1.5)]), D=8.6, e=7.55, r=4.2, wall=RO, roof=TILE); L = f.L; h.e_ = 7.55
    gavl(h, f, X(41.2), X(48.15), 9.75, 11.6, RO, [(X(42.5), 7.7, 9.3, 1.05, 2, 1), (X(44.7), 8.0, 9.3, 1.45, 3, 0), (X(46.95), 7.7, 9.3, 1.05, 2, 1)]); f.box(X(44.7) - .85, X(44.7) + .85, 7.72, 7.88, LI, .16); [f.box(u, v, 7.2, 7.53, LI, .24, 0) for u, v in ((0, X(41.0)), (X(48.35), L))]
    f.rect(0, L, 0, .34, BLACK, .04); xs = (38.0, 44.75, 51.3); y = [0] + [X(s) + u for s in xs for u in (-.68, .68)] + [L]; [(f.box(y[i], y[i + 1], 4.25, 4.42, LI, .1), f.box(y[i], y[i + 1], 4.42, 4.65, LI, .05)) for i in (0, 2, 4, 6)]
    [fransk(f, X(s), 4.1, 6.35, 1.2) for s in xs]; [win(f, X(s), 1.5, 3.05, 1.5, 3) for s in xs]; [(win(f, X(s), 1.5, 3.05, 1.0, 2), win(f, X(s), 4.85, 6.35, .98, 2)) for s in (40.7, 42.4, 47.05, 48.85)]; pipe(f, L - .06, 7.4)
    # ---- no. 11: worn grey plaster over a cellar, low arches over the windows, blue-grey door in an arched niche; gable towards Lille Kirkestraede
    WG, WL = (.215, .205, .19), (.285, .275, .255); s0, s1 = 53.3, 68.3; F = lambda s: (s - s0) / (s1 - s0); h, f, X = oest(s0, s1, 'Frisegade 11', P(dorm=[kv([F(60.3)], 1.9, 1.6, .5)]), D=8.4, e=8.0, r=3.8, wall=WG, roof=TILEB); L = f.L; DB = (.17, .225, .285)
    def bu(f, x, z0, z1, w=1.05): f.poly([(x - w / 2, z0), (x + w / 2, z0)] + [(x + w / 2 * math.cos(t), z1 - .14 + .14 * math.sin(t)) for t in [math.pi * i / 6 for i in range(7)]], W, .045); [f.rect(x + u * w * .24 - w * .19, x + u * w * .24 + w * .19, a, b, GLASS, .06) for u in (-1, 1) for a, b in ((z0 + .09, z0 + (z1 - z0) * .6), (z0 + (z1 - z0) * .66, z1 - .17))]; f.rect(x - w / 2 - .1, x + w / 2 + .1, z0 - .12, z0, (.17, .165, .155), .1)
    f.rect(X(56.1), L, 0, 1.3, (.245, .24, .225), .04); f.box(X(56.1), L, 1.3, 1.38, (.25, .245, .23), .1); f.box(0, L, 7.75, 8.0, (.12, .125, .13), .3, .05); f.rect(0, L, 4.3, 4.34, (.22, .215, .2), .015)
    for x0, x1, z0, z1 in ((X(53.4), X(54.6), 6.1, 7.4), (X(58.6), X(60.0), 6.9, 7.6), (X(62), X(64.4), 4.5, 5.1), (X(57.8), X(59.4), 1.5, 2.2)): f.poly([((x0 + x1) / 2 + (x1 - x0) / 2 * math.cos(t) * (1 if i % 2 else .8), (z0 + z1) / 2 + (z1 - z0) / 2 * math.sin(t) * (1 if i % 2 else .85)) for i, t in enumerate([math.pi * j / 6 for j in range(12)])], WL, .012)          # patched plaster
    S_ = (55.05, 57.15, 59.3, 61.4, 63.5, 65.65); [bu(f, X(s), 5.25, 6.95) for s in S_]; [bu(f, X(s), 2.15, 3.8) for s in S_[1:]]; [win(f, X(s), .15, .9, .95, 2, W, (.17, .165, .155), 1) for s in S_[1:4]]; f.rect(X(65.1), X(66.3), 0, 1.05, (.05, .05, .05), .05)
    a, b = X(54.25), X(55.9); m = (a + b) / 2; f.poly([(a, 0), (b, 0), (b, 3.55)] + [(m + (b - a) / 2 * math.cos(t), 3.55 + .24 * math.sin(t)) for t in [math.pi * i / 8 for i in range(1, 8)]] + [(a, 3.55)], DB, .045); f.rect(a + .1, b - .1, 2.75, 3.5, GLASS, .06); [f.rect(a + .1 + i * .24, a + .13 + i * .24, 2.75, 3.5, DB, .07) for i in range(1, 6)]; f.box(a, b, 2.55, 2.72, DB, .14); [f.box(x - .1, x + .1, .15, 2.55, DB, .12) for x in (a + .12, b - .12)]
    for u in (-.33, .33): f.rect(m + u - .29, m + u + .29, .2, 2.5, (.20, .26, .325), .06); f.rect(m + u - .19, m + u + .19, 1.35, 2.3, GLASS, .075); f.rect(m + u - .19, m + u + .19, .4, 1.15, (.15, .20, .255), .07)
    trappe(h, f, m, 1.7, .15, 1, (.42, .41, .39)); pipe(f, .1, 7.8, (.5, .51, .5)); pipe(f, L - .08, 7.8, (.5, .51, .5)); g = h.face(f.p(L, 0, 0)[:2], f.p(L, 0, -8.4)[:2]); g.rect(0, g.L, 0, 1.3, (.245, .24, .225), .03); [win(g, x, z, z + 1.1, .7, 2, W, (.17, .165, .155)) for x, z in ((2.6, 5.4), (5.8, 5.4), (4.2, 8.3))]; g.label(.95, 3.3, 1.5, .22, .05, 'Lille Kirkestræde', '#ffffff', '#1d3f8e')
    frisegade.lane = LANE7
    H[0].pois = [('Marius Mortensens eftf.', 'butik', 'wine', H[0].face(at(_FW, 11.7), (-15.6, -190.2)).p(8, 0, 2.5)[:2])]; return H

def lidl():
    """Lidl, Toemmergade 12: low brick hall with a tiled roof and pale panelled gable towards the car park, entrance wing with its own gable. Street View by Google, September 2025, and the aerial picture on Google Maps.
    Guessed: the north end and most of the wall towards the car park in the north-east"""
    h = Hus('Lidl'); O, A = (-202.5, 119.0), (-168.9, 121.7); W, DP, WE, DE = 25.2, 66.0, 33.7, 19.0; BR, PA, GF, BL, YE = B(.42, .145, .075), (.60, .61, .61), (.40, .42, .44), (.012, .045, .25), (.80, .58, .02); WH = (.72, .72, .71); EZ, RZ = 3.1, 7.55; k = (RZ - EZ) / (W / 2)
    m = Face(h, O, A); q = lambda s, d: m.p(s, 0, -d)[:2]; f, e, n, w = h.face(q(0, 0), q(W, 0)), h.face(q(W, DE), q(W, DP)), h.face(q(W, DP), q(0, DP)), h.face(q(0, DP), q(0, 0))
    def pipe(g, x, z): g.box(x - .06, x + .06, .05, z, (.14, .155, .17), .16)
    def skilt(g, x, z, r=.8):                               # blue square with the name on a yellow disc (plain letters)
        g.box(x - r, x + r, z - r, z + r, BL, .22, 0); g.poly([(x + r * .82 * math.cos(t), z + r * .82 * math.sin(t)) for t in [math.pi * i / 12 for i in range(24)]], (.62, .03, .03), .23); g.poly([(x + r * .74 * math.cos(t), z + r * .74 * math.sin(t)) for t in [math.pi * i / 12 for i in range(24)]], YE, .24); g.label(x, z, r * 1.25, r * .5, .26, 'LIDL', '#123a8c')
    def plakat(g, x0, x1, z0, z1, t1, t2): g.rect(x0 - .06, x1 + .06, z0 - .06, z1 + .06, (.10, .11, .12), .05); g.rect(x0, x1, z0, z1, BL, .065); g.rect(x0 + .1, x1 - .1, z0 + .1, z0 + (z1 - z0) * .28, YE, .075); g.label((x0 + x1) / 2, z0 + (z1 - z0) * .66, (x1 - x0) * .86, (z1 - z0) * .3, .08, t1, '#ffffff'); g.label((x0 + x1) / 2, z0 + (z1 - z0) * .2, (x1 - x0) * .8, (z1 - z0) * .13, .085, t2, '#123a8c')
    # walls and the gable of pale panels
    for g in (f, e, n, w): g.rect(0, g.L, 0, EZ, BR); g.rect(0, g.L, 0, .22, (.42, .41, .39), .04)
    h.face(q(W, 0), q(W, DE)).rect(0, DE, EZ - .4, EZ, PA)
    for g in (f, n): g.poly([(0, 2.75), (W, 2.75), (W, EZ), (W / 2, RZ), (0, EZ)], PA, .06); [g.rect(max(.05, (z - EZ) / k), W - max(.05, (z - EZ) / k), z, z + .03, (.34, .35, .36), .07) for z in (3.35, 3.95, 4.55, 5.15, 5.75, 6.35, 6.95)]; [g.rect(x, x + .025, 2.75, min(EZ + k * min(x, W - x), RZ) - .05, (.42, .43, .44), .068) for x in (4.2, 8.4, 12.6, 16.8, 21.0)]
    for x0, x1, s in ((-.45, W / 2, -1), (W / 2, W + .45, 1)):                    # roof, with a dark gutter and a pale board under the eaves
        z0, z1 = (EZ - k * .45 + .12, RZ + .12) if s < 0 else (RZ + .12, EZ - k * .45 + .12); r = [(*q(x0, -.35), z0), (*q(x1, -.35), z1), (*q(x1, DP + .35), z1), (*q(x0, DP + .35), z0)]; h.slope(r, TILE)
        for g in (f, n): a, b = (x0, x1) if g is f else (W - x1, W - x0); u, v = (z0, z1) if g is f else (z1, z0); g.poly([(a, u - .26), (b, v - .26), (b, v), (a, u)], (.36, .095, .055), .35)
    for g in (w, e): g.box(-.3, g.L + .3, EZ - .42, EZ - .12, GF, .30, 0); g.box(-.3, g.L + .3, EZ - .16, EZ - .04, (.12, .135, .15), .47, .3); h.quad([g.p(-.3, EZ - .42, 0), g.p(g.L + .3, EZ - .42, 0), g.p(g.L + .3, EZ - .42, .3), g.p(-.3, EZ - .42, .3)], (.3, .31, .32))
    for s, d, u in ((W / 2, 8, .45), (W / 2 + .2, 34, .45), (4.0, 7, .22), (W / 2, 52, .3)): z = min(RZ, EZ + k * min(s, W - s)) - .1; h.block([q(s - u, d - u), q(s + u, d - u), q(s + u, d + u), q(s - u, d + u)], z, z + .75, (.50, .52, .53)); h.block([q(s - u * 1.3, d - u * 1.3), q(s + u * 1.3, d - u * 1.3), q(s + u * 1.3, d + u * 1.3), q(s - u * 1.3, d + u * 1.3)], z + .75, z + .87, (.40, .42, .43))
    # front: poster on the brick pier, long window with white blinds over a low strip of glass in blue frames
    skilt(f, 12.2, 5.0); plakat(f, .95, 4.55, .45, 2.6, 'KÆMPE FØDSELSDAGSFEST', 'Lidl Nykøbing F.')
    f.rect(5.1, 22.0, .1, 2.7, BL, .05); f.rect(5.15, 21.95, .22, .52, GLASS, .065); [f.rect(5.1 + i * 1.69, 5.16 + i * 1.69, .1, 2.7, BL, .10) for i in range(11)]
    for i in range(10): a = 5.2 + i * 1.69; f.rect(a, a + 1.56, .58, 2.66, WH, .07); [f.rect(a + j * .13, a + j * .13 + .012, .58, 2.66, (.48, .49, .5), .08) for j in range(1, 12)]
    f.rect(22.1, W, .1, 2.7, GLASS, .05); [f.rect(x, x + .08, .1, 2.7, BL, .08) for x in (22.05, 23.1, 24.15, W - .08)]
    # towards the road: posters, blue door, windows with bars, cooling units on the wall and behind a fence
    x_ = DP - 70.2; plakat(w, 24.6, 28.4, .5, 2.5, 'LIDL PLUS', 'Skarpe tilbud hver dag')
    plakat(w, 34.6 + x_, 40.4 + x_, .35, 2.5, 'FRISK FRUGT OG GRØNT', 'Hver dag'); plakat(w, 46.5 + x_, 49.8 + x_, .45, 2.55, 'SKARPE TILBUD', 'Lidl Plus')
    w.rect(53.95 + x_, 54.95 + x_, .1, 2.1, BL, .06); w.box(53.8 + x_, 55.1 + x_, 2.15, 2.22, (.6, .61, .61), .2); [(w.window(s + x_, .95, 1.95, .95, 2, 1, (.05, .08, .16), .08, .05), [w.rect(s + x_ - .5 + i * .16, s + x_ - .48 + i * .16, .92, 1.98, (.10, .11, .12), .12) for i in range(7)]) for s in (58.6, 60.7)]; [pipe(w, s + x_, 2.8) for s in (50.9, 59.7, 41.0, 30.5, 22, 12)]
    def boks(a, b, d0, d1, z0, z1, c, fan=0):
        r = [w.p(a, 0, d0)[:2], w.p(b, 0, d0)[:2], w.p(b, 0, d1)[:2], w.p(a, 0, d1)[:2]]; h.block(r, z0, z1, c); g = h.face(w.p(a, 0, d1)[:2], w.p(b, 0, d1)[:2]); [_ring(g, g.L * (i + .5) / max(1, fan), z0 + (z1 - z0) * u, .3, (.16, .17, .18), .01) for i in range(fan) for u in ((.28, .72) if z1 - z0 > 1.2 else (.5,))]; return Polygon(r)
    P_ = [boks(s + x_ - .5, s + x_ + .5, .25, .8, .05, 1.65, (.55, .56, .55), 1) for s in (41.4, 42.8, 51.95)]; P_ += [boks(7.5, 9.0, .5, 1.9, .1, 1.9, (.60, .61, .59)), boks(9.4, 21.5, .6, 1.8, .5, 1.45, (.13, .13, .13))]; [h.block([w.p(9.9 + i * 1.6 + u * .5, 0, 1.2 + v * .5)[:2] for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], 1.45, 1.62, (.62, .63, .62)) for i in range(7)]
    y0, y1 = w.p(5.5, 0, 2.35)[:2], w.p(23.5, 0, 2.35)[:2]; [railing(h, a, b, .05, 1.9, (.40, .41, .42), .22) for a, b in ((y0, y1), (w.p(5.5, 0, .1)[:2], y0), (y1, w.p(23.5, 0, .1)[:2]))]; P_.append(Polygon([w.p(5.5, 0, 0)[:2], w.p(23.5, 0, 0)[:2], w.p(23.5, 0, 2.4)[:2], w.p(5.5, 0, 2.4)[:2]]))
    # north-west corner stands a little further north
    a, b, c, d = q(0, DP), q(8.1, DP), q(8.1, 70.2), q(0, 70.2); [(g.rect(0, g.L, 0, 2.9, BR), g.box(-.05, g.L + .05, 2.6, 2.95, GF, .2, 0)) for g in (h.face(b, c), h.face(c, d), h.face(d, a))]; h.lid([a, b, c, d], 2.93, (.15, .15, .155), True)
    # the entrance wing: brick piers, glass between them, tiled roof with its own gable towards the car park
    s_, g, t_ = h.face(q(W, 0), q(WE, 0)), h.face(q(WE, 0), q(WE, DE)), h.face(q(WE, DE), q(W, DE)); LZ, RI = 2.95, 6.0; L = WE - W
    for y in (s_, t_): y.rect(0, L, 0, LZ, BR); y.box(0, L + .35, LZ - .3, LZ, GF, .35, 0)
    s_.rect(.05, L - 1.5, .1, 2.6, BL, .05); [s_.rect(.1 + i * 1.72, 1.74 + i * 1.72, .2, 2.5, GLASS, .065) for i in range(4)]
    g.rect(0, DE, 0, LZ, BR); g.poly([(0, 2.65), (DE, 2.65), (DE, LZ), (DE / 2, RI), (0, LZ)], (.42, .44, .46), .06); [g.rect(max(0, (z - LZ) / (RI - LZ) * DE / 2) + .1, DE - max(0, (z - LZ) / (RI - LZ) * DE / 2) - .1, z, z + .03, (.28, .295, .31), .07) for z in (3.25, 3.85, 4.45, 5.05)]; skilt(g, DE / 2, 4.15, .75)
    g.rect(5.2, 17.3, .1, 2.62, BL, .05); [g.rect(5.3 + i * 1.5, 6.7 + i * 1.5, .2, 2.05, GLASS, .065) for i in range(8)]; [g.rect(5.3 + i * 1.5, 6.7 + i * 1.5, 2.13, 2.55, GLASS, .065) for i in range(8)]; [g.rect(x, x + .1, .1, 2.6, WH, .08) for x in (9.7, 11.2, 12.7)]; g.label(11.25, 2.34, 1.6, .28, .09, 'INDGANG', '#ffffff', '#123a8c'); plakat(g, 1.0, 4.2, .5, 2.4, 'LIDL PLUS', 'Hent appen')
    kw = (RI - LZ) / (DE / 2); xm = W - (RI - EZ) / k                                                                                # where the ridge of the wing meets the hall's roof
    h.slope([(*q(W + .45, -.35), LZ - .05), (*q(WE + .35, -.35), LZ - .05), (*q(WE + .35, DE / 2), RI + .12), (*q(xm, DE / 2), RI + .12)], TILE); h.slope([(*q(WE + .35, DE + .35), LZ - .05), (*q(W + .45, DE + .35), LZ - .05), (*q(xm, DE / 2), RI + .12), (*q(WE + .35, DE / 2), RI + .12)], TILE)
    [g.poly(p, (.30, .32, .34), .35) for p in ([(-.35, LZ - .3), (DE / 2, RI - .14), (DE / 2, RI + .12), (-.35, LZ - .05)], [(DE / 2, RI - .14), (DE + .35, LZ - .3), (DE + .35, LZ - .05), (DE / 2, RI + .12)])]
    e.rect(3, 4, .1, 2.1, BL, .06); plakat(e, 7, 12, .5, 2.5, 'TÆT PÅ DIG', 'Åbent alle dage 7-21.30'); [pipe(e, s, 2.8) for s in (6, 18, 30, 42)]
    # shelter for the trolleys in the car park: glass in grey frames
    R_ = [(-160.3, 110.4), (-159.9, 105.4), (-153.2, 105.9), (-153.5, 110.9)]; r = [h.face(a, b) for a, b in zip(R_, R_[1:] + R_[:1])]; ST = (.42, .44, .46)
    for i, y in enumerate(r):
        [y.rect(j * y.L / 4 - .03, j * y.L / 4 + .05, 0, 2.3, ST, .02) for j in range(5)]; y.box(0, y.L, 2.25, 2.42, ST, .08, 0)
        if i != 2: [(y.rect(j * y.L / 4 + .08, (j + 1) * y.L / 4 - .06, .25, 2.2, (.50, .10, .08) if (i, j) in ((1, 1), (3, 2)) else GLASS, .01)) for j in range(4)]
    h.lid(R_, 2.42, (.45, .48, .50), True)
    for y in range(3):                                     # rows of trolleys
        for x in range(9): a = (-158.9 + x * .42, 106.6 + y * 1.35); h.block([(a[0], a[1]), (a[0] + .3, a[1]), (a[0] + .3, a[1] + .6), (a[0], a[1] + .6)], .35, .95, (.34, .36, .38))
    # dark board fence along the south side of the car park, sign post and direction board by the way in
    a, b = (-161.0, 92.4), (-131.5, 96.5); bar(h, a, b, .12, 1.75, (.085, .09, .10)); y = h.face(b, a); z_ = h.face(a, b); [u.rect(i * .5, i * .5 + .02, .05, 1.72, (.04, .045, .05), .075) for u in (y, z_) for i in range(int(u.L / .5))]
    # the sign post (Street View, Sept 2025): one blue post, the orange disc on a square board, a grey board with the opening hours; the folding board beside it
    a, b = (-200.0, 92.5), (-198.3, 92.6); OR, RO = (.80, .33, .02), (.60, .035, .03); h.block([(-198.38, 92.52), (-198.22, 92.52), (-198.22, 92.68), (-198.38, 92.68)], 0, 5.25, BL)
    for u in (h.face(a, b), h.face(b, a)): u.box(0, u.L, 3.55, 5.25, BL, .1, 0); m_ = u.L / 2; ci = lambda k: [(m_ + k * math.cos(t), 4.4 + k * math.sin(t)) for t in [math.pi * i / 12 for i in range(24)]]; u.poly(ci(.76), RO, .11); u.poly(ci(.70), OR, .12); u.label(m_, 4.4, 1.2, .48, .13, 'LIDL', '#123a8c'); u.box(.12, u.L - .12, 2.62, 3.45, (.17, .20, .22), .06, 0); u.label(m_, 3.22, 1.1, .3, .07, 'Alle dage', '#d8dcdc'); u.label(m_, 2.86, 1.1, .34, .07, '7-21.30', '#d8dcdc')
    for a, b, s_ in (((-200.9, 94.6), (-200.0, 94.5), -.32), ((-200.0, 94.9), (-200.9, 95.0), -.32)): u = h.face(a, b); Z_ = [u.p(x, z, o) for x, z, o in ((0, .1, .1), (.9, .1, .1), (.9, 1.45, -.18), (0, 1.45, -.18))]; h.quad(Z_, (.045, .10, .32)); h.quad(Z_[::-1], (.03, .05, .12)); Y_ = [u.p(x, z, .1 - (z - .1) * .207 + .01) for x, z in ((.1, .3), (.8, .3), (.8, .85), (.1, .85))]; h.quad(Y_, (.62, .40, .16))
    v = h.face((-203.9, 106.4), (-203.4, 105.0)); v2 = h.face((-203.4, 105.0), (-203.9, 106.4)); [(u.rect(0, u.L, .1, 1.25, (.055, .055, .055), 0), u.label(u.L / 2, .7, 1.1, .6, .01, t, '#e8e8e6')) for u, t in ((v, 'P'), (v2, '← P'))]
    # lawn between pavement and wall, and along the car park
    for r in ([w.p(-6, 0, .05)[:2], w.p(w.L, 0, .05)[:2], w.p(w.L, 0, 3.4)[:2], w.p(-6, 0, 3.4)[:2]], [q(0, 0), q(-3.4, 0), (-205.2, 104.0), (-201.9, 104.0)][::1]): r = r if Polygon(r).exterior.is_ccw else r[::-1]; h.quad([(*p, .035) for p in r], (.085, .125, .035))
    h.foot = Polygon([q(0, 0), q(WE, 0), q(WE, DE), q(W, DE), q(W, DP), q(8.1, DP), q(8.1, 70.2), q(0, 70.2)]); h.parts = [h.foot, Polygon(R_)] + P_ + [LineString([(-161.0, 92.4), (-131.5, 96.5)]).buffer(.15), Point(-198.3, 92.6).buffer(.2), Point(-200.45, 94.75).buffer(.5), LineString([(-203.9, 106.4), (-203.4, 105.0)]).buffer(.1)]
    h.trees = [(*w.p(s + x_, 0, 2.6)[:2], .55) for s in (54.4, 46.0, 38.0, 30.2)]; h.pois = [('Lidl', 'butik', 'supermarket', g.p(11.2, 0, 2.5)[:2])]; return [h]

_MP = lambda s, d: (OG.F(s, 1)[0] + .754 * d, OG.F(s, 1)[1] + .657 * d)
MFL = [_MP(90.1, 0), _MP(90.1, 6.9), (100.2, -89.9), (108.2, -89.8), (111.6, -89.0)]
for _ in range(3): MFL = MFL[:1] + [(a[0] * u + b[0] * (1 - u), a[1] * u + b[1] * (1 - u)) for a, b in zip(MFL[1:], MFL[2:]) for u in (.75, .25)] + MFL[-1:]
MFL = [MFL[0], _MP(90.1, 7.0)] + [p for p in MFL[1:] if p[0] > _MP(90.1, 7.0)[0] + .3]             # centre line of the passage by MetteF, under a glazed roof
def mettef():
    """Passage beside MetteF from Oestergaagade to the car park by Dronningensgade, with the houses round its far end. Street View: August 2018 (the street) and October 2025 (the car park), aerial picture on Google Maps.
    The brewery that used to lie at the end has closed and is left out (Jan, 30 December 2026). Guessed: the bend inside the passage and the walls round the small yard"""
    H = []; WP, GR, LG_, BLU, YB = (.62, .62, .60), (.40, .40, .385), (.60, .61, .62), (.045, .07, .20), B(.78, .53, .22); DK = (.13, .13, .135)
    def ny(n): h = Hus(n); H.append(h); return h
    h = ny('gennemgang ved MetteF'); a = LineString(MFL[1:]).parallel_offset(2.0, 'left', join_style=2); b = LineString(MFL[1:]).parallel_offset(2.0, 'right', join_style=2); L, R = list(a.coords), list(b.coords)
    if math.dist(L[0], MFL[1]) > 3: L = L[::-1]
    if math.dist(R[0], MFL[1]) > 3: R = R[::-1]
    c = _MP(90.1 - 1.75, 7.0); d = _MP(90.1 + 1.75, 7.0); L[0] = _MP(90.1 - 1.8, 7.0) if L[0][1] > R[0][1] else L[0]; R[0] = _MP(90.1 + 1.8, 7.0); Z = 3.3; h.parts = []
    for W, s in ((L, 1), (R, -1)):
        for p, q in zip(W, W[1:]):
            for f in (h.face(p, q), h.face(q, p)): f.rect(0, f.L, 0, Z, WP); f.rect(0, f.L, 0, .25, GR, .02); f.rect(0, f.L, Z - .22, Z, LG_, .03)
            h.parts.append(LineString([p, q]).buffer(.08))
    for i in range(min(len(L), len(R)) - 1):                      # the roof: panes between pale bars; no underside, so that the sky shows through
        p, q, r, s = L[i], L[i + 1], R[i + 1], R[i]; n = max(1, round(math.dist(MFL[i + 1], MFL[i + 2]) / 1.2)); t = lambda u, v, k: (u[0] + (v[0] - u[0]) * k, u[1] + (v[1] - u[1]) * k)
        h.quad([(*s, Z + .04), (*r, Z + .04), (*q, Z + .04), (*p, Z + .04)], (.50, .56, .58))
        for j in range(n + 1): u, v = t(p, q, j / n), t(s, r, j / n); [h.quad([(*u, Z - .13), (*v, Z - .13), (*v, Z), (*u, Z)], (.74, .75, .75)), h.quad([(*v, Z - .13), (*u, Z - .13), (*u, Z), (*v, Z)], (.74, .75, .75))]
    h.foot = Polygon(L + R[::-1]).buffer(0); h.clear = h.foot
    g = h.face(L[-1], R[-1]); k = h.face(R[-1], L[-1]); [x.rect(0, x.L, 2.75, Z + .12, LG_, .05) for x in (g, k)]
    def klods(n, ring, z, wall, top=DK, cap=LGREY):
        o = ny(n); ring = ring if Polygon(ring).exterior.is_ccw else ring[::-1]; F = [o.face(p, q) for p, q in zip(ring, ring[1:] + ring[:1])]; [(f.rect(0, f.L, 0, z, wall), f.box(-.03, f.L + .03, z - .1, z + .1, cap, .07, -.25)) for f in F]; o.lid(ring, z - .02, top, True); o.foot = Polygon(ring); o.clear = o.foot.buffer(.3); return o, F
    vend = lambda F, p: min(F, key=lambda f: math.dist(f.p(f.L / 2, 0, 0)[:2], p))
    # the low grey house between passage and yard
    o, F = klods('gråt baghus', [(99.4, -87.6), (100.2, -85.8), (107.0, -84.3), (107.5, -87.2)], 5.4, GR); f = vend(F, (104, -85)); [f.window(x, z, z + 1.2, 1.1, 2, 2, WHITE) for x in (1.6, 4, 6.4) for z in (1.0, 3.6)]; f = vend(F, (108.5, -86)); f.rect(1.4, 2.4, 0, 2.1, (.16, .18, .20), .03)
    # the grey concrete house with blue windows (blogogshop.com): long front towards the car park
    P0 = [(143.7, -76.9), (145.1, -88.9), (125.9, -92.8), (116.2, -90.6), (116.2, -80.1), (124.8, -79.1)]; h, F = klods('Blog and Shop, bagsiden', P0, 7.3, GR); f, g, w = vend(F, (134, -78)), vend(F, (120, -79.6)), vend(F, (116.2, -85)); X = lambda s: s if f.a[0] > 140 else f.L - s
    def vin(f, x, z0, z1, w_, nx, nz): f.rect(x - w_ / 2 - .05, x + w_ / 2 + .05, z0 - .12, z0, (.30, .30, .29), .10); f.window(x, z0, z1, w_, nx, nz, BLU, .08)
    [vin(f, X(s), 5.3, 6.8, 1.5, 2, 2) for s in (2.3, 4.4, 6.6, 8.8, 11, 13.2, 17.1)]; [f.window(X(s), .15, 3.75, 1.65, 3, 3, BLU, .09) for s in (2.3, 4.5, 6.7, 8.9)]
    for s, z, c_ in ((1.9, 1.7, (.75, .30, .42)), (2.6, 1.3, (.35, .55, .75)), (2.0, 1.1, (.80, .75, .35)), (6.4, 1.7, (.35, .55, .75)), (7.0, 1.2, (.75, .30, .42)), (6.4, 1.0, (.55, .45, .70))): f.poly([(X(s) + .2 * math.cos(math.pi * i / 6), z + .2 * math.sin(math.pi * i / 6)) for i in range(12)], c_, .1)
    a, b = sorted((X(10.9), X(f.L - .05))); f.rect(a, b, .1, 2.85, BLU, .03); n = 6; [f.rect(a + .08 + i * (b - a) / n, a + (i + 1) * (b - a) / n - .06, .55, 2.75, GLASS, .05) for i in range(n)]; f.box(a - .8, b, 2.85, 3.45, (.70, .72, .73), .85, 0); f.label((a + b) / 2, 3.15, 4.8, .36, .87, 'www.blogogshop.com', '#4c565e', '#d3d7d9')
    pp = [f.p(a - .8, 2.85, 0), f.p(b, 2.85, 0), f.p(b, 2.85, .85), f.p(a - .8, 2.85, .85)]; h.quad(pp, (.6, .61, .62)); h.quad(pp[::-1], (.6, .61, .62))
    g.rect(0, g.L, 7.3, 8.1, GR); h.block([(116.2, -86), (124.9, -85), (124.9, -79.15), (116.2, -80.15)], 7.2, 8.1, GR); h.lid([(116.2, -86), (124.9, -85), (124.9, -79.15), (116.2, -80.15)], 8.1, DK, True); Y = lambda s: (s if g.a[0] > 120 else g.L - s)
    [vin(g, Y(s), 5.3, 6.9, 1.05, 2, 2) for s in (3.0, 5.2, 7.4)]; g.rect(*sorted((Y(0), Y(1.7))), .3, 2.8, GLASS, .05); g.rect(*sorted((Y(1.75), Y(8.6))), 0, 2.3, YB, .04); g.box(*sorted((Y(0), Y(4.9))), 2.85, 3.45, (.70, .72, .73), .85, 0)
    [vin(w, s, z, z + 1.4, 1.1, 2, 2) for s in (2.5, 6) for z in (1.1, 5.2)]
    S_, T_ = [(132.5, -88), (138, -87.4), (138.6, -82), (133, -82.6)], (135.5, -85); h.block(S_, 7.2, 8.4, DK); S_ = S_ if Polygon(S_).exterior.is_ccw else S_[::-1]; [h.slope([(*p, 8.4), (*q, 8.4), (*T_, 10.3), (*T_, 10.3)], (.42, .50, .52)) for p, q in zip(S_, S_[1:] + S_[:1])]        # the glass pyramid on the roof
    # low wall of yellow brick between the yard and the parked cars; the way out is between its end and Normal
    q = ny('gul mur'); m = [(120.2, -78.2), (116.1, -78.7), (112.0, -78.3)]; q.parts = []
    for p, r in zip(m, m[1:]): y0, y1 = q.face(p, r), q.face(r, p); [(y.rect(0, y.L, 0, 1.35, YB, .12), y.box(-.05, y.L + .05, 1.35, 1.45, (.42, .40, .36), .16, -.02)) for y in (y0, y1)]; q.parts.append(LineString([p, r]).buffer(.14))
    q.block([(111.88, -78.44), (112.12, -78.44), (112.12, -78.16), (111.88, -78.16)], 0, 1.45, (.50, .38, .20)); q.foot = Polygon([(112, -78.4), (116.1, -78.8), (120.2, -78.3), (120.2, -78.1), (116.1, -78.6), (112, -78.2)]); q.clear = q.foot; q.trees = [(115.0, -80.6, .7)]
    # back of Normal: yellow brick with sign, steel stairs to a door upstairs
    h, F = klods('Normal, bagsiden', [(92.6, -80.7), (104.9, -77.5), (102.1, -67.9), (84.5, -71.4)], 7.7, YB); f = vend(F, (103.5, -72.7)); X = lambda s: s if math.dist(f.a, (104.9, -77.5)) < 1 else f.L - s; u = lambda p, r: sorted((X(p), X(r)))
    f.rect(*u(.95, 3.5), 5.45, 6.45, (.10, .45, .45), .05); f.label(X(2.22), 5.95, 2.3, .8, .07, 'Normal', '#ffffff', '#14383a'); f.rect(*u(6.0, 7.0), 4.95, 7.0, (.45, .47, .48), .04); f.rect(*u(7.5, f.L), 0, 3.6, (.17, .18, .20), .06); f.rect(*u(9.0, 9.8), 0, 2.1, (.55, .56, .56), .08); f.rect(0, f.L, 0, .5, (.27, .26, .25), .03)
    ST = (.40, .42, .43); lo, hi = X(1.0), X(5.6)
    for i in range(24): t0 = lo + (hi - lo) * i / 24; f.box(min(t0, t0 + (hi - lo) / 24), max(t0, t0 + (hi - lo) / 24), .2 + i * .2, .24 + i * .2, ST, 1.15, .15)
    for o_ in (.15, 1.15):
        A0, A1 = f.p(lo, .05, o_), f.p(hi, 4.75, o_); up = lambda p, z: (p[0], p[1], p[2] + z); [(h.quad([up(A0, z), up(A1, z), up(A1, z + d_), up(A0, z + d_)], ST), h.quad([up(A1, z), up(A0, z), up(A0, z + d_), up(A1, z + d_)], ST)) for z, d_ in ((0, .25), (1.0, .06), (.6, .04))]
    f.box(*u(5.6, 7.3), 4.75, 4.9, ST, 1.2, 0); [f.box(*u(s, s + .1), 0, 5.9, ST, 1.2, 1.1) for s in (5.6, 7.2)]; f.box(*u(5.6, 7.3), 5.85, 5.92, ST, 1.2, 1.14); f.box(*u(5.6, 7.3), 5.4, 5.45, ST, 1.2, 1.14)
    h.parts = [h.foot, Polygon([f.p(X(.9), 0, 0)[:2], f.p(X(7.4), 0, 0)[:2], f.p(X(7.4), 0, 1.25)[:2], f.p(X(.9), 0, 1.25)[:2]]).buffer(0)]
    return H

def _hjaelp(H):
    """small building kit shared by havnepladsen() and vestergade(): boxes in a house's own frame (metres along the front, metres into the plot), roofs, dormers, windows"""
    BL_, DG = (.03, .03, .032), (.12, .125, .135)
    def ny(n): h = Hus(n); H.append(h); h.parts = []; return h
    def Q(a, b): F = Face(None, a, b); return lambda s, d: F.p(s, 0, -d)[:2]
    def mur(h, q, x0, x1, d0, d1, z0, z1, c):                    # four walls: front, right, back, left (seen from outside)
        R = [q(x0, d0), q(x1, d0), q(x1, d1), q(x0, d1)]; F = [h.face(R[i], R[(i + 1) % 4]) for i in range(4)]; [f.rect(0, f.L, z0, z1, c) for f in F]
        if z0 < .5: h.parts.append(Polygon(R))
        return F
    def fladt(h, F, z, cap=LGREY, top=DG): h.lid([f.a for f in F], z - .05, top, True); [f.box(-.05, f.L + .05, z - .12, z + .12, cap, .08, -.22) for f in F]
    def sadel(h, q, x0, x1, d0, d1, e, r, roof, axis, gav, ov=.3, trim=None):
        if axis == 'd': P_ = lambda u, v: q(x0 + u, d0 + v); w, l = x1 - x0, d1 - d0
        else: P_ = lambda u, v: q(x0 + v, d0 + u); w, l = d1 - d0, x1 - x0
        k = r / (w / 2)
        for u0, u1 in ((-ov, w / 2), (w + ov, w / 2)): h.slope([(*P_(u0, -ov), e - k * ov), (*P_(u0, l + ov), e - k * ov), (*P_(u1, l + ov), e + r), (*P_(u1, -ov), e + r)], roof)
        E = [h.face(P_(0, 0), P_(w, 0)), h.face(P_(w, l), P_(0, l))] if axis == 'd' else [h.face(P_(w, 0), P_(0, 0)), h.face(P_(0, l), P_(w, l))]
        for g in E:
            g.poly([(0, e), (w, e), (w / 2, e + r)], gav)
            if trim: [g.poly(p, trim, ov + .02) for p in ([(-ov, e - k * ov - .24), (w / 2, e + r - .24), (w / 2, e + r + .05), (-ov, e - k * ov + .05)], [(w / 2, e + r - .24), (w + ov, e - k * ov - .24), (w + ov, e - k * ov + .05), (w / 2, e + r + .05)])]
        return E
    def valm(h, q, x0, x1, d0, d1, e, r, roof, ov=.3, run=None):
        x0 -= ov; x1 += ov; d0 -= ov; d1 += ov; w, l = x1 - x0, d1 - d0; run = min(w, l) / 2 if run is None else run; A = [q(x0, d0), q(x1, d0), q(x1, d1), q(x0, d1)]
        if w > l: a, b = q(x0 + run, (d0 + d1) / 2), q(x1 - run, (d0 + d1) / 2); S = [(A[0], A[1], b, a), (A[2], A[3], a, b), (A[1], A[2], b, b), (A[3], A[0], a, a)]
        else: a, b = q((x0 + x1) / 2, d0 + run), q((x0 + x1) / 2, d1 - run); S = [(A[1], A[2], b, a), (A[3], A[0], a, b), (A[0], A[1], a, a), (A[2], A[3], b, b)]
        [h.slope([(*m, e), (*n, e), (*o, e + r), (*p, e + r)], roof) for m, n, o, p in S]
    def mansard(h, q, x0, x1, d0, d1, e, m0, mz, r, roof, top=None):
        A = [q(x0 - .35, d0 - .35), q(x1 + .35, d0 - .35), q(x1 + .35, d1 + .35), q(x0 - .35, d1 + .35)]; I = [q(x0 + m0, d0 + m0), q(x1 - m0, d0 + m0), q(x1 - m0, d1 - m0), q(x0 + m0, d1 - m0)]
        [h.slope([(*A[i], e), (*A[(i + 1) % 4], e), (*I[(i + 1) % 4], e + mz), (*I[i], e + mz)], roof) for i in range(4)]
        if r: valm(h, q, x0 + m0, x1 - m0, d0 + m0, d1 - m0, e + mz, r, roof, 0)
        else: h.lid(I, e + mz, top or DG, True)
    def kvist(h, f, x, z, w, hh, back, frame=WHITE, roof=SLATE, o=-.2, nx=2, side=None):      # flat dormer
        R = [f.p(x - w / 2, 0, o)[:2], f.p(x + w / 2, 0, o)[:2], f.p(x + w / 2, 0, o - back)[:2], f.p(x - w / 2, 0, o - back)[:2]]; h.block(R, z, z + hh, side or frame, roof); g = h.face(R[0], R[1]); g.window(w / 2, z + .12, z + hh - .15, w - .25, nx, 1, frame, .08, .02); g.box(-.1, w + .1, z + hh - .08, z + hh + .06, frame, .12, -.02)
    def vin(f, X, z0, z1, w, nx=2, nz=2, fr=WHITE, fw=.08, sill=None):
        for x in X:
            if sill: f.box(x - w / 2 - .06, x + w / 2 + .06, z0 - .13, z0, sill, .12, 0)
            f.window(x, z0, z1, w, nx, nz, fr, fw)
    def linjer(f, x0, x1, z0, z1, step, c, o=.015, b=.02): [f.rect(x0 + i * step, x0 + i * step + b, z0, z1, c, o) for i in range(1, int((x1 - x0) / step) + 1) if x0 + i * step + b < x1]
    def slut(h, *p): h.foot = unary_union([g.buffer(.01) for g in h.parts]); h.foot = max(h.foot.geoms, key=lambda g: g.area) if hasattr(h.foot, 'geoms') else h.foot; h.foot = Polygon(h.foot.exterior); h.clear = h.foot.buffer(.3); h.pois = list(p); return h
    def altan(h, f, a, b, z, d, c=BL_):                           # steel balcony with railing
        f.box(a, b, z - .14, z, c, d, 0); u = [f.p(a, z - .14, 0), f.p(b, z - .14, 0), f.p(b, z - .14, d), f.p(a, z - .14, d)]; h.quad(u, c); h.quad(u[::-1], c)
        P0, P1, P2, P3 = f.p(a, 0, .05)[:2], f.p(a, 0, d)[:2], f.p(b, 0, d)[:2], f.p(b, 0, .05)[:2]; [railing(h, m, n, z, z + 1.05, c, .2) for m, n in ((P0, P1), (P1, P2), (P2, P3))]
    return ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan
def havnepladsen():
    """Havnepladsen along the harbour, from the coffee hut in the north to the Kia dealer in the south, and the two houses on the quay. Street View by Google, October 2025 (the Kia yard October 2023, the north end of Danish Agro September 2025), and the aerial picture on Google Maps.
    Guessed: all backs and yards, the roofs that cannot be seen from the street and the north half of Danish Agro towards the water"""
    H = []; W, BL_, DG, FELT = (.72, .72, .70), (.03, .03, .032), (.12, .125, .135), (.10, .10, .105); ST = (.34, .35, .36)
    ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = _hjaelp(H)
    # ---- Kaffevognen: coffee hut of dark-blue boards with two gables
    h = ny('Kaffevognen'); BLU = (.030, .050, .100); q = Q((-147.7, -192.7), (-146.7, -200.2)); L = 7.56; f, r, b, l = mur(h, q, 0, L, 0, 4.3, 0, 2.1, BLU); half = L / 2
    for x in (0, half): sadel(h, q, x, x + half, 0, 4.3, 2.1, 1.15, FELT, 'd', BLU, .16, W)
    for g in (f, r, b, l): linjer(g, 0, g.L, .05, 2.05, .16, (.018, .032, .080))
    for x in (1.0, 2.6, 4.45, 5.95): f.window(x, 1.0, 1.95, .9, 2, 1, W, .07)
    f.box(.4, L - .4, .88, .97, W, .28, 0)
    for x in (1.82, 3.5, 5.2, 6.9): f.rect(x - .26, x + .26, .95, 1.95, (.42, .04, .035), .03); f.rect(x - .21, x + .21, 1.0, 1.9, (.36, .55, .66), .045); [f.rect(x - .15, x + .13, z, z + .03, (.10, .12, .16), .055) for z in (1.15, 1.27, 1.39, 1.51, 1.63, 1.75)]
    f.label(1.9, 2.42, 1.9, .3, .05, 'Kaffevognen', '#ffffff'); f.label(5.67, 2.42, 1.7, .3, .05, 'Kaffe & is', '#ffffff'); h.block([q(3.6, 2.9), q(4.0, 2.9), q(4.0, 3.3), q(3.6, 3.3)], 2.1, 3.7, (.30, .10, .07)); l.rect(1.4, 2.3, .05, 2.0, W, .03); r.window(2.1, 1.0, 1.9, 1.2, 2, 1, W)
    slut(h, ('Kaffevognen', 'mad', 'cafe', f.p(half, 0, 2)[:2]))
    # ---- Havnepalaeet, Havnepladsen 8
    h = ny('Havnepalæet'); q = Q((-112.0, -204.7), (-144.5, -211.8)); L = 33.27; D = 13.2; SA, GRA = (.40, .385, .36), (.26, .26, .265); f, r, b, l = mur(h, q, 0, L, 0, D, 0, 6.5, W); mansard(h, q, 0, L, 0, D, 6.55, 1.5, 2.3, 1.6, (.040, .040, .041))
    for g in (f, r, b, l): g.rect(0, g.L, 0, 1.0, GRA, .05); g.box(0, g.L, 1.0, 1.1, SA, .09, 0); g.box(-.1, g.L + .1, 5.75, 6.0, SA, .10, 0); g.box(-.3, g.L + .3, 6.32, 6.56, SA, .34, 0); [g.box(.3 + i * .62, .55 + i * .62, 6.08, 6.32, SA, .2, 0) for i in range(int(g.L / .62))]
    def pil(g, a, b, z1=5.75, z0=1.1): g.box(a, b, z0, z1, SA, .08, 0); [g.rect(a, b, z, z + .025, (.22, .21, .20), .09) for z in [z0 + .5 * i for i in range(1, int((z1 - z0) / .5) + 1)]]
    [pil(f, a, b) for a, b in ((0, .9), (5.2, 6.0), (10.2, 11.2), (22.1, 23.1), (26.0, 26.8), (L - .9, L))]; [pil(r, a, b) for a, b in ((.0, 1.6), (5.9, 7.0), (11.6, D))]; [pil(l, a, b) for a, b in ((0, 1.2), (6.1, 7.1), (12.0, D))]
    def sten(g, x, z0, z1, w): g.box(x - w / 2 - .22, x + w / 2 + .22, z0 - .22, z0, SA, .16, 0); g.rect(x - w / 2 - .18, x + w / 2 + .18, z0, z1 + .28, SA, .06); g.window(x, z0, z1, w, 2, 2, WHITE, .1, .075); [g.rect(x - w / 2 + (i + .5) * w / 4 - .015, x - w / 2 + (i + .5) * w / 4 + .015, z0 + .08, z1 - .08, WHITE, .1) for i in range(4)]; [g.rect(x - w / 2 + .08, x + w / 2 - .08, z0 + (j + 1) * (z1 - z0) / 6 - .015, z0 + (j + 1) * (z1 - z0) / 6 + .015, WHITE, .1) for j in range(5)]
    [sten(f, x, 1.9, 4.6, 1.7) for x in (3.0, 8.2, 24.6, 28.7)]; [sten(r, x, 2.2, 4.4, 1.75) for x in (4.0, 9.3)]; [r.window(x, .3, .8, 1.1, 2, 1, WHITE, .06, .06) for x in (4.0, 9.3)]; [f.window(x, .3, .8, 1.0, 2, 1, WHITE, .06, .06) for x in (3.0, 8.2, 24.6, 28.7)]; [b.window(x, z, z + 2.4, 1.5, 2, 2, WHITE) for x in (3, 7.4, 11.8, 16.2, 20.6, 25, 29.6) for z in (1.7,)]; [sten(l, x, 1.9, 4.6, 1.75) for x in (3.6, 9.6)]
    F2 = mur(h, q, 11.2, 22.1, -.55, 9.5, 0, 10.6, W); h.parts.pop(); m = F2[0]; M = m.L / 2; h.lid([g.a for g in F2], 10.3, DG, True); m.rect(0, m.L, 0, 1.0, GRA, .05)
    for g in F2: g.box(-.1, g.L + .1, 5.75, 6.0, SA, .10, 0); g.box(-.25, g.L + .25, 9.45, 9.7, SA, .28, 0); g.box(-.06, g.L + .06, 10.45, 10.75, SA, .1, -.2)
    [pil(m, a, b, 9.4) for a, b in ((0, .95), (m.L - .95, m.L))]; [pil(m, a, b, 9.4, 6.0) for a, b in ((3.55, 4.05), (m.L - 4.05, m.L - 3.55))]; [sten(m, x, 6.7, 8.5, 1.45) for x in (2.3, M, m.L - 2.3)]; [sten(m, x, 1.9, 4.5, 1.5) for x in (2.3, m.L - 2.3)]
    [m.box(.6 + i * .42, .78 + i * .42, 9.75, 10.4, (.64, .63, .60), .09, 0) for i in range(int((m.L - 1.2) / .42) + 1)]; m.label(M, 9.02, 5.0, .5, .13, 'HAVNEPALÆET', '#3b3733')
    m.box(M - 1.25, M - .75, 0, 4.0, SA, .3, 0); m.box(M + .75, M + 1.25, 0, 4.0, SA, .3, 0); m.box(M - 1.6, M + 1.6, 4.0, 4.4, SA, .95, 0); m.rect(M - .75, M + .75, .45, 4.0, W, .03); m.rect(M - .6, M + .6, 3.1, 3.85, GLASS, .05); [m.rect(M + a, M + a + .48, 1.5, 2.8, GLASS, .05) for a in (-.58, .1)]; m.rect(M - .015, M + .015, .45, 3.0, (.3, .3, .3), .055); trappe(h, m, M, 2.8, .45, 3, GRA, .32)
    for x in (M - 1.75, M + 1.75): m.box(x - .12, x + .12, 2.7, 3.15, BL_, .32, .08)
    m.rect(M - 3.0, M - 1.9, 1.35, 1.85, (.10, .11, .12), .1); m.label(M - 2.45, 1.6, 1.0, .4, .115, 'oceam|Tandlæge', '#ffffff')
    [kvist(h, r, x, 6.95, w_, 1.35, 1.6, WHITE, SLATE, -.25) for x, w_ in ((3.7, 2.0), (9.2, 2.3))]; [kvist(h, f, x, 6.95, 1.5, 1.35, 1.6, WHITE, SLATE, -.25) for x in (3.0, 8.2, 24.6, 28.7)]
    for g, x, w_ in [(r, 3.7, 2.0), (r, 9.2, 2.3)] + [(f, x, 1.5) for x in (3.0, 8.2, 24.6, 28.7)]:                                   # round heads on the dormers
        P = [(x + (w_ / 2 + .12) * math.cos(math.pi * i / 10), 8.32 + .5 * math.sin(math.pi * i / 10)) for i in range(11)]; g.poly(P, WHITE, -.12); [h.quad([g.p(*u, -.08), g.p(*v, -.08), g.p(*v, -1.9), g.p(*u, -1.9)][::d], ST) for u, v in zip(P, P[1:]) for d in (1, -1)]
    slut(h, ('Tandlægerne Ved Havnen', 'service', 'dentist', m.p(M, 0, 2.5)[:2]))
    # ---- the low annex between Havnepalaeet and no. 6
    h = ny('Havnepalæet, sidehus'); q = Q((-141.1, -224.75), (-138.9, -234.7)); f, r, b, l = mur(h, q, 0, 10.2, 0, 10.4, 0, 4.7, W); valm(h, q, 0, 10.2, 0, 10.4, 4.75, 1.5, SLATE)
    for g in (f, r, b): g.rect(0, g.L, 0, .8, GRA, .05); g.box(-.05, g.L + .05, 3.9, 4.15, SA, .1, 0); g.box(-.2, g.L + .2, 4.5, 4.76, SA, .28, 0)
    [pil(f, a, b_, 3.9, .8) for a, b_ in ((0, .3), (1.6, 2.6), (5.7, 6.7), (9.0, 10.2))]; f.box(3.2, 5.2, 1.1, 1.28, SA, .16, 0); f.window(4.2, 1.28, 3.4, 1.7, 2, 2, WHITE); [f.window(x, 1.28, 3.4, .85, 1, 2, WHITE) for x in (.95, 7.8)]; [f.window(x, .25, .65, .8, 2, 1, WHITE, .05, .06) for x in (4.2, 7.8)]
    c = h.face(q(10.25, .8), q(11.2, .8)); c.rect(0, c.L, 0, 2.2, (.15, .09, .05)); linjer(c, 0, c.L, .05, 2.15, .15, (.09, .05, .03)); h.parts.append(LineString([q(10.2, .8), q(11.3, .8)]).buffer(.08)); slut(h)
    # ---- no. 6: the old warehouse, with Nybolig on the ground floor
    h = ny('Havnepladsen 6, pakhuset'); GB, RB = B(.40, .36, .27), B(.33, .125, .085); q = Q((-138.3, -235.8), (-135.5, -246.4)); L = 10.96; D = 30; f, r, b, l = mur(h, q, 0, L, 0, D, 0, 12.4, GB); r.rect(1.5, D, 0, 12.4, RB, .02); sadel(h, q, 0, L, 0, D, 12.4, 1.15, DG, 'd', GB, .2, (.20, .20, .20)); DF = (.085, .09, .10)
    f.rect(0, L, 0, 3.05, (.66, .66, .64), .03); f.rect(0, L, 0, .4, (.28, .28, .28), .05); r.rect(0, 1.5, 0, 3.05, (.66, .66, .64), .03)
    [f.window(x, .8, 2.2, w_, 2, 1, DF, .08, .06) for x, w_ in ((1.35, 1.5), (4.7, 1.7), (8.0, 1.5))]; f.rect(9.45, 10.4, .1, 2.3, DF, .05); f.rect(9.55, 10.3, .5, 2.2, GLASS, .065)
    for x in (2.9, 7.7): f.rect(x - 1.15, x + 1.15, 2.42, 2.95, (.02, .10, .085), .07); f.label(x, 2.68, 2.0, .42, .085, 'Nybolig', '#ffffff')
    [vin(f, (1.3, 3.3, 7.65, 9.65), 3.35, 4.7, .95, 2, 2, DF)]; [vin(f, (2.0, 8.95), z, z + 1.45, 1.05, 2, 2, DF) for z in (5.75, 8.35, 10.85)]
    for z in (3.15, 5.6, 8.2, 10.7): f.window(L / 2, z, z + 2.0, 1.5, 2, 1, DF, .08, .05); altan(h, f, L / 2 - 1.25, L / 2 + 1.25, z, .95)
    [f.box(x - .22, x + .22, z - .03, z + .03, BL_, .05, 0) or f.box(x - .03, x + .03, z - .3, z + .3, BL_, .05, 0) for x in (.45, 3.9, 7.05, 10.5) for z in (5.2, 7.75, 10.35)]
    for z in (.1, 3.15, 5.7, 8.3, 10.85): [r.window(x, z + .05, z + 2.0, 1.6, 2, 1, DF, .08, .045) for x in (4.6, 7.2, 9.8, 12.4, 15.0)]; vin(r, (18.6, 20.4), z + .7, z + 2.0, .95, 2, 1, DF)
    [altan(h, r, 3.3, 16.8, z, 1.7) for z in (3.15, 5.7, 8.3, 10.85)]; [r.box(x - .06, x + .06, 0, 11.9, BL_, 1.72, 1.6) for x in (3.4, 6.7, 10.0, 13.4, 16.7)]
    t = mur(h, q, L, L + 2.4, 22, 27.2, 0, 14.8, SLATE); fladt(h, t, 14.8, DF); [g.rect(0, g.L, .4 + i * .42, .425 + i * .42, (.045, .05, .055), .02) for g in t for i in range(34)]; t[0].rect(.7, 1.7, .1, 2.2, DF, .04); t[1].window(2.6, .1, 13.6, 1.3, 1, 5, DF, .1, .04); r.rect(.3, 1.4, 2.4, 2.95, (.02, .10, .085), .05); r.label(.85, 2.68, 1.0, .3, .065, 'Nybolig', '#ffffff')
    vin(l, [3 + i * 4 for i in range(7)], 4.0, 5.4, 1, 2, 2, DF); vin(l, [3 + i * 4 for i in range(7)], 7.0, 8.4, 1, 2, 2, DF); [vin(b, (2.2, 5.5, 8.8), z, z + 1.45, 1.05, 2, 2, DF) for z in (.8, 3.3, 5.75, 8.35, 10.85)]; slut(h, ('Nybolig Nykøbing F.', 'service', 'estate_agent', f.p(5, 0, 2)[:2]))
    # ---- JKE Design on the corner of Brogade, with the low shop in black boards and the garage
    h = ny('JKE Design'); q = Q((-132.35, -256.9), (-128.1, -274.0)); YE, LG, BK = (.70, .53, .25), (.50, .505, .50), (.035, .034, .033); JL = 17.62
    F1 = mur(h, q, 0, 3.2, .2, 8, 0, 2.7, BK); fladt(h, F1, 2.75, BK); F1[0].rect(.2, 2.95, .05, 2.3, (.30, .31, .32), .04); [F1[0].rect(.2, 2.95, z, z + .02, (.2, .21, .22), .05) for z in (.5, 1.0, 1.5, 2.0)]; linjer(F1[3], 0, 8, 0, 2.7, .2, (.018, .018, .018))
    F2 = mur(h, q, 3.2, 10.8, 0, 11, 0, 3.35, BK); g = F2[0]; linjer(g, 0, g.L, .05, 2.7, .18, (.016, .016, .016)); [shop(h, g, a, b_, 'kokken', None, fr=BK, base=.45, top=2.3, door=None) for a, b_ in ((.4, 2.5), (2.9, 5.0), (5.4, 7.3))]
    h.slope([(*g.p(0, 0, .25)[:2], 2.7), (*g.p(g.L, 0, .25)[:2], 2.7), (*g.p(g.L, 0, -.9)[:2], 3.75), (*g.p(0, 0, -.9)[:2], 3.75)], (.60, .61, .60)); g.label(3.8, 2.5, 5.2, .3, .06, 'JKE  NORDIC KITCHEN DESIGN', '#ffffff'); h.lid([q(3.2, .9), q(10.8, .9), q(10.8, 11), q(3.2, 11)], 3.6, (.30, .30, .29), True); h.block([q(3.2, .9), q(10.8, .9), q(10.8, 1.0), q(3.2, 1.0)], 3.3, 3.75, (.6, .61, .6))
    for a, b_ in ((q(3.3, 1.3), q(10.8, 1.3)), (q(3.3, 11), q(3.3, 1.3))): y = h.face(a, b_); y2 = h.face(b_, a); [(u.rect(0, u.L, 3.7, 4.65, (.34, .40, .42), 0), u.rect(0, u.L, 4.65, 4.71, (.5, .51, .52), .01)) for u in (y, y2)]
    R = [q(10.8, 0), q(JL - 1.5, 0), q(JL - .1, 1.4), q(JL - .1, 11.4), q(10.8, 11.4)]; h.parts.append(Polygon(R)); f, k, s, b, n = [h.face(R[i], R[(i + 1) % 5]) for i in range(5)]
    for g in (f, k, s, b, n): g.rect(0, g.L, 0, 3.05, LG); g.rect(0, g.L, 3.05, 5.75, YE); g.rect(0, g.L, 0, .35, (.2, .2, .2), .03); g.box(0, g.L, 3.0, 3.12, (.62, .62, .60), .07, 0); g.box(-.1, g.L + .1, 5.6, 5.85, W, .25, 0)
    I = [q(11.9, 1.2), q(JL - 1.9, 1.2), q(JL - 1.2, 1.9), q(JL - 1.2, 10.3), q(11.9, 10.3)]; [h.slope([(*R[i], 5.85), (*R[(i + 1) % 5], 5.85), (*I[(i + 1) % 5], 8.3), (*I[i], 8.3)], SLATE) for i in range(5)]; h.lid(I, 8.3, DG, True)
    [shop(h, f, a, b_, 'kokken', None, fr=BK, base=.5, top=2.6, door=None) for a, b_ in ((.4, 2.4), (2.8, 4.8))]; shop(h, k, .15, k.L - .15, 'kokken', None, fr=BK, base=.12, top=2.6, door=.5); shop(h, s, .4, 6.6, 'kokken', None, fr=BK, base=.5, top=2.6, door=None); s.window(8.6, .9, 2.3, 1.2, 2, 2, WHITE)
    vin(f, (.95, 2.65, 4.3), 3.75, 5.1, 1.05, 2, 2); vin(s, (1.2, 3.4, 5.6, 7.8), 3.75, 5.1, 1.1, 2, 2); k.window(k.L / 2, 3.75, 5.1, 1.0, 2, 2, WHITE); [kvist(h, s, x, 6.3, 1.5, 1.4, 1.4, W, SLATE, -.35) for x in (2.0, 4.9, 7.8)]; [kvist(h, f, x, 6.3, 1.4, 1.4, 1.4, W, SLATE, -.35) for x in (2.6,)]; [g.label(g.L / 2, 2.8, w_, .3, .05, 'JKE Design', '#2a2a2a') for g, w_ in ((f, 1.9), (s, 2.0), (k, 1.5))]
    slut(h, ('JKE Design Nykøbing F.', 'butik', 'kitchen', k.p(k.L / 2, 0, 2)[:2]))
    # ---- south corner of Brogade: white shop building with a round glazed roof, and the white and red warehouse
    q = Q((-124.1, -283.7), (-113.0, -313.4)); GC, OX = (.42, .43, .43), (.115, .026, .021); X0 = 11.5         # the white building on the corner itself is Brogade 14, in brogade.py
    h = ny('Havnepladsen, hvidt og rødt pakhus'); LW = 31.7; f, r, b, l = mur(h, q, X0, LW, 0, 13.8, 0, 7.0, W); sadel(h, q, X0, LW, 0, 13.8, 7.0, 3.2, (.30, .30, .30), 's', OX, .3, (.10, .10, .10))
    for g in (f, r, l): g.rect(0, g.L, 5.0, 7.0, OX, .05); linjer(g, 0, g.L, 5.0, 6.98, .22, (.07, .016, .013), .06)
    [linjer(r, x, x + 1.2, 7.0, 7.0 + 3.2 * (1 - abs(x + .6 - 6.9) / 6.9) - .3, .3, (.07, .016, .013), .02) for x in (2.4, 3.6, 4.8, 6.0, 7.2, 8.4, 9.6)]
    f.rect(0, f.L, 0, .3, GC, .03); S_ = lambda s: s - X0; AR = (.05, .05, .052)
    [archwin(f, S_(s), 3.55, 4.25, .85, AR, .07, .04) for s in (13.7, 16.5, 22.7, 25.9, 29.1)]
    for s in (13.7, 16.5, 22.7, 25.5): f.rect(S_(s) - .55, S_(s) + .55, .8, 1.75, (.52, .52, .51), .012); f.poly([(S_(s) + .55 * math.cos(math.pi * i / 8), 1.75 + .32 * math.sin(math.pi * i / 8)) for i in range(9)], (.52, .52, .51), .012); f.box(S_(s) - .6, S_(s) + .6, .7, .8, W, .06, 0)
    f.rect(S_(27.6), S_(30.9), .05, 2.85, (.24, .022, .018), .04); [f.rect(S_(27.6), S_(30.9), .3 + i * .28, .32 + i * .28, (.15, .012, .01), .05) for i in range(9)]
    bx = mur(h, q, 17.9, 21.3, -1.0, .2, 2.3, 7.0, OX); g = bx[0]; linjer(g, 0, 3.4, 2.35, 6.95, .2, (.07, .016, .013)); c = [(*q(17.9, -1.0), 2.3), (*q(21.3, -1.0), 2.3), (*q(21.3, 0), 2.3), (*q(17.9, 0), 2.3)]; h.quad(c, OX); h.quad(c[::-1], OX); g.poly([(0, 7), (3.4, 7), (1.7, 8.9)], OX)
    for u in (-.25, 3.65): h.slope([(*q(17.9 + u, -1.3), 6.75), (*q(19.6, -1.3), 9.05), (*q(19.6, 4.4), 9.05), (*q(17.9 + u, .2), 6.75)], (.16, .16, .165))
    [g.poly(p, W, .3) for p in ([(-.25, 6.5), (1.7, 8.8), (1.7, 9.08), (-.25, 6.78)], [(1.7, 8.8), (3.65, 6.5), (3.65, 6.78), (1.7, 9.08)])]
    for x, z, w_, hh in ((1.7, 5.35, 1.9, 2.0), (1.7, 2.7, 2.3, 1.9)): g.window(x, z, z + hh, w_, 2, 2, W, .1, .04); [g.rect(x - w_ / 2, x + w_ / 2, z + u, z + u + .05, W, .12) for u in (.05, .95)]; [g.poly([(x + s0, z + .1), (x + s0 + .06, z + .1), (x + s1 + .06, z + .95), (x + s1, z + .95)] if s1 > s0 else [(x + s0, z + .1), (x + s0 + .06, z + .1), (x + s1 + .06, z + .95), (x + s1, z + .95)], W, .12) for s0, s1 in ((-w_ / 2, -.05), (-.05, -w_ / 2), (.02, w_ / 2 - .06), (w_ / 2 - .06, .02))]
    slut(h)
    # ---- Guldborgsund Dyrehospital
    h = ny('Guldborgsund Dyrehospital'); q = Q((-102.2, -319.7), (-96.26, -334.55)); HG, DB, LB = (.52, .535, .54), (.03, .07, .22), (.34, .52, .62); f, r, b, l = mur(h, q, 0, 16, 0, 24, 0, 5.3, HG); E_ = sadel(h, q, 0, 16, 0, 24, 5.3, 2.0, (.44, .455, .46), 'd', HG, .25, (.62, .64, .65))
    for g in (f, r, l): linjer(g, 0, g.L, 0, 5.3, .32, (.41, .425, .43))
    E_[0].label(8.1, 6.0, 4.4, .55, .06, 'Dyrehospital', '#1c3f86'); [l.rect(x, x + 2.2, 1.4, 3.6, (.70, .71, .70), .04) for x in (3, 8, 13, 18)]
    for x, t_ in ((3, 'hund'), (8, 'kat'), (13, 'kanin'), (18, 'hest')): l.poly([(x + 1.1 + .7 * math.cos(math.pi * i / 6), 2.4 + .5 * math.sin(math.pi * i / 6)) for i in range(12)], {'hund': (.30, .17, .08), 'kat': (.25, .25, .26), 'kanin': (.45, .38, .30), 'hest': (.20, .09, .045)}[t_], .055); l.poly([(x + 1.75 + .3 * math.cos(math.pi * i / 6), 2.95 + .3 * math.sin(math.pi * i / 6)) for i in range(12)], {'hund': (.30, .17, .08), 'kat': (.25, .25, .26), 'kanin': (.45, .38, .30), 'hest': (.20, .09, .045)}[t_], .06)
    LO = mur(h, q, 6.9, 18.5, -4.3, 3.5, 0, 3.0, HG); valm(h, q, 6.9, 18.5, -4.3, .3, 3.05, .75, DG, .4); TO = mur(h, q, 1.7, 6.9, -2.2, .4, 0, 5.1, HG); fladt(h, TO, 5.1, DB)
    for g, a, b_ in ((LO[0], .3, 11.3), (LO[1], .4, 5.5), (LO[3], 4.0, 7.4)): n_ = max(2, round((b_ - a) / 1.4)); g.rect(a, b_, .5, 2.6, DB, .04); [g.rect(a + .08 + i * (b_ - a) / n_, a + (i + 1) * (b_ - a) / n_ - .06, .6, 2.5, GLASS, .055) for i in range(n_)]; g.box(-.1, g.L + .1, 2.75, 3.0, DB, .35, 0)
    g = TO[0]; g.rect(.1, 5.1, .1, 4.95, DB, .04); [g.rect(.2 + i * 1.23, 1.32 + i * 1.23, z0, z1, GLASS, .055) for i in range(4) for z0, z1 in ((.2, 2.4), (2.55, 3.65), (3.8, 4.8))]; g = TO[3]; g.rect(.1, g.L - .1, .1, 4.95, DB, .04); [g.rect(.2 + i * 1.25, 1.35 + i * 1.25, z0, z1, GLASS, .055) for i in range(int(g.L / 1.25)) for z0, z1 in ((.2, 2.4), (2.55, 3.65), (3.8, 4.8))]
    for a, b_ in (((-111.5, -322.2), (-109.3, -327.6)), ((-103.9, -340.8), (-102.4, -344.4))):
        y = bar(h, a, b_, .2, 1.0, LB); y2 = h.face(b_, a)
        for u in (y, y2): [(u.poly([(x + .3 * math.cos(math.pi * i / 5), .42 + .18 * math.sin(math.pi * i / 5)) for i in range(10)], W, .115), u.poly([(x + .34 + .13 * math.cos(math.pi * i / 4), .66 + .13 * math.sin(math.pi * i / 4)) for i in range(8)], W, .12), [u.rect(x + v, x + v + .06, .08, .35, W, .115) for v in (-.2, .15)]) for x in ((.9, 2.4, 3.9, 5.0) if u.L > 5 else (.8, 2.3))]
    haek(h, (-108.9, -328.6), (-104.6, -339.2), .8, .85, 5); PY = [(-110.0, -319.8), (-109.55, -320.9)]
    for a, b_ in (PY, PY[::-1]): g = h.face(a, b_); g.box(0, g.L, 0, 4.7, DB, .12, 0); g.label(g.L / 2, 2.6, .8, 3.0, .14, 'Dyrehospital', '#ffffff', turn=1); [g.poly([(g.L / 2 + dx + rr * math.cos(math.pi * i / 6), 4.25 + dz + rr * math.sin(math.pi * i / 6)) for i in range(12)], W, .14) for dx, dz, rr in ((0, -.1, .14), (-.2, .06, .07), (-.07, .17, .07), (.07, .17, .07), (.2, .06, .07))]
    h.parts.append(LineString(PY).buffer(.15)); h.block([(-106.0, -326.0), (-105.9, -326.0), (-105.9, -325.9), (-106.0, -325.9)], 0, 8.5, W); slut(h, ('Guldborgsund Dyrehospital', 'service', 'veterinary', TO[0].p(2.6, 0, 2)[:2]))
    # ---- Laegehuset, Havnepladsen 4
    h = ny('Lægehuset'); RBR, DRF, PL = B(.22, .075, .052), (.17, .022, .02), (.33, .13, .10); q = Q((-97.8, -352.1), (-89.2, -372.6)); L = 22.23; D = 40.4; SK = 1.9; R = [q(0, 0), q(L - SK, 0), q(L, SK), q(L, D), q(0, D)]; h.parts.append(Polygon(R)); f, k, s, b, l = [h.face(R[i], R[(i + 1) % 5]) for i in range(5)]
    for g in (f, k, s, b): g.rect(0, g.L, 0, 5.6, RBR)
    l.rect(0, l.L, 0, 7.8, PL); l.rect(0, 23, 0, 7.8, (.50, .515, .53), .03); [l.rect(0, 23, .1 + i * .2, .14 + i * .2, (.36, .375, .39), .04) for i in range(38)]; l.rect(23, 31, 0, 6.6, (.29, .29, .30), .03); [l.rect(23, 31, i * .4, i * .4 + .02, (.20, .20, .21), .04) for i in range(17)]        # white sheet metal and grey blocks towards the vet's car park; h.lid(R, 5.62, (.30, .29, .28), True)
    def oppe(x0, x1, d0, d1, z=7.6): F = mur(h, q, x0, x1, d0, d1, 5.6, z, RBR); fladt(h, F, z, (.18, .18, .185)); return F
    A_ = oppe(0, 6.3, 0, 8); B_ = oppe(10.3, 13.7, 0, 8); C_ = oppe(17.9, L - .02, SK, 9); T1 = oppe(0, L, 8, 14); [oppe(0, L, a, a + 5.6) for a in (17, 24, 31)]
    [g.box(-.02, g.L + .02, 5.5, 5.72, (.18, .18, .185), .06, 0) for g in (f, k, s)]
    for a, b_ in ((6.3, 10.3), (13.7, 17.9)): f.rect(a, b_, 5.72, 6.65, (.36, .42, .44), .0); y = h.face(f.p(b_, 0, 0)[:2], f.p(a, 0, 0)[:2]); y.rect(0, y.L, 5.72, 6.65, (.36, .42, .44), .01); f.rect(a, b_, 6.62, 6.68, (.5, .5, .5), .02); T1[0].rect(a + .3, b_ - .3, 5.7, 7.3, DRF, .04); [T1[0].rect(a + .4 + i * .9, a + 1.2 + i * .9, 5.8, 7.2, GLASS, .055) for i in range(int((b_ - a - .6) / .9))]
    [g.window(x, 6.0, 7.1, w_, 2, 1, DRF) for g, X in ((A_[0], ((3.0, 1.3), (5.0, 1.3), (1.0, 1.2))), (B_[0], ((1.7, 1.6),)), (C_[0], ((1.8, 1.6),))) for x, w_ in X]
    vin(f, (1.6, 3.6, 5.6, 7.5, 9.3, 11.6, 14.1, 16.8, 19.4), 3.5, 4.8, 1.25, 2, 1, DRF, .08, (.30, .30, .29)); vin(f, (1.6, 3.4, 7.5, 9.3, 11.7, 14.2, 16.8), .65, 2.2, 1.3, 2, 1, DRF, .08, (.30, .30, .29)); [(f.rect(x - .55, x + .55, .05, 2.3, DRF, .04), f.rect(x - .42, x + .42, .3, 2.15, GLASS, .055)) for x in (5.6, 19.4)]; f.rect(0, f.L, 0, .3, (.22, .21, .2), .03)
    [f.box(x - 1.0, x + 1.0, 2.45, 2.6, DRF, .8, 0) for x in (5.6, 19.4)]; f.rect(3.2, 5.0, 2.68, 3.1, W, .05); f.label(4.1, 2.89, 1.7, .3, .065, 'Hair by Mysse', '#232323'); f.rect(9.6, 10.9, 2.68, 3.1, (.03, .08, .25), .05); f.label(10.25, 2.89, 1.0, .3, .065, 'VVS', '#ffffff')
    k.rect(.3, k.L - .3, .05, 2.3, DRF, .04); [k.rect(a, a + .95, .3, 2.15, GLASS, .055) for a in (.4, 1.4)]; k.window(k.L / 2, 3.5, 4.8, 1.5, 2, 1, DRF); k.rect(.2, k.L - .2, 2.6, 3.2, W, .06); k.label(k.L / 2, 2.9, 2.1, .42, .075, 'LÆGEHUS', '#8a1a14')
    n_ = [2 + i * 2.6 for i in range(15)]; vin(s, n_, .8, 2.2, 1.3, 2, 1, DRF, .08); vin(s, n_, 3.5, 4.8, 1.3, 2, 1, DRF, .08); X = lambda x: l.L - x; vin(l, [X(x) for x in (5.4, 7.2, 10.3, 11.9, 20, 28, 36)], 6.2, 7.2, .9, 2, 1, DRF); vin(l, [X(8.5)], 3.7, 4.9, 1.1, 2, 1, DRF); [l.rect(X(x) - .5, X(x) + .5, .05, 2.1, (.3, .3, .31), .04) for x in (3.5, 7.6)]; l.box(-.05, l.L + .05, 7.7, 7.95, (.18, .18, .185), .08, -.2)
    vin(b, [1.6 + i * 2.5 for i in range(8)], .8, 2.2, 1.3, 2, 1, DRF, .08); vin(b, [1.6 + i * 2.5 for i in range(8)], 3.5, 4.8, 1.3, 2, 1, DRF, .08); [g.box(-.02, g.L + .02, 5.5, 5.72, (.18, .18, .185), .06, 0) for g in (b,)]
    slut(h, ('Lægerne på Havnen', 'service', 'doctors', k.p(k.L / 2, 0, 2)[:2]), ('Hair by Mysse', 'butik', 'hairdresser', f.p(5.6, 0, 2)[:2]))
    # ---- Kia (AutoCentro), Havnepladsen 2: hall along Havnegade with a low pavilion in front, the tiled wing at the back, and the south hall
    h = ny('Kia, Havnepladsen 2'); KS, KR = (.055, .056, .058), (.34, .02, .03); q = Q((-76.4, -381.5), (-69.5, -400.0)); V = mur(h, q, 0, 19.74, 0, 6.2, 0, 3.0, KS); fladt(h, V, 3.35, W, (.62, .62, .61)); [g.rect(-.03, g.L + .03, 2.95, 3.4, W, .06) for g in V]; g = V[0]
    def bue(g, a, b_, z0=.45, zs=1.6, rise=.5): P_ = [(a, z0), (b_, z0)] + [((a + b_) / 2 + (b_ - a) / 2 * math.cos(math.pi * i / 10), zs + rise * math.sin(math.pi * i / 10)) for i in range(11)]; g.poly([(x + (.1 if x > (a + b_) / 2 else -.1), z + (.1 if z > z0 else -.1)) for x, z in P_], W, .03); g.poly(P_, GLASS, .045); [g.rect(x - .03, x + .03, z0, zs, W, .06) for x in ((a * 2 + b_) / 3, (a + 2 * b_) / 3)]
    [bue(g, a, b_) for a, b_ in ((5.4, 8.2), (9.2, 12.1), (13.0, 15.5), (16.2, 19.0))]; [bue(V[1], a, a + 2.3) for a in (.6, 3.4)]; t = mur(h, q, .2, 3.7, -.5, 2.6, 0, 5.4, KS); fladt(h, t, 5.4, KS); [(y.rect(.25, y.L - .25, 3.5, 5.0, W, .03), y.label(y.L / 2, 4.25, 2.5, 1.0, .05, 'KIA', '#1b1b1b')) for y in (t[0], t[3])]; t[0].rect(.3, 3.2, .1, 2.9, DG, .03); [t[0].rect(.4 + i * .95, 1.25 + i * .95, .2, 2.8, GLASS, .045) for i in range(3)]
    HA = mur(h, q, -1.8, 15.5, 6.2, 33.5, 0, 4.5, KS); fladt(h, HA, 4.5, KS); [linjer(y, 0, y.L, .05, 4.4, .3, (.035, .036, .038)) for y in HA]; [(HA[1].rect(a, a + 3.6, .1, 3.2, (.40, .41, .42), .04), HA[1].rect(a + .1, a + 3.5, 1.5, 2.1, GLASS, .055)) for a in (3, 8.5, 14)]; [HA[3].window(x, 2.2, 3.4, 2.4, 3, 1, DG) for x in (4, 9, 14, 19, 24)]
    slut(h, ('AutoCentro Kia', 'butik', 'car', t[0].p(1.7, 0, 2.5)[:2]))
    h = ny('Kia, sydhal'); q = Q((-63.5, -427.5), (-55.5, -444.0)); L = 18.34; F = mur(h, q, 0, L, 0, 41, 0, 3.2, (.17, .175, .18)); E_ = sadel(h, q, 0, L, 0, 41, 3.2, 1.35, (.20, .205, .21), 'd', (.17, .175, .18), .25, KS); [linjer(y, 0, y.L, .05, 3.15, .3, (.12, .125, .13)) for y in F]
    [h.slope([(*q(L / 2 + u, 2), 4.62 - abs(u) * .147), (*q(L / 2 + u, 39), 4.62 - abs(u) * .147), (*q(L / 2, 39), 4.66), (*q(L / 2, 2), 4.66)], (.46, .56, .50)) for u in (-1.3, 1.3)]; g = F[0]; g.rect(8.6, 12.5, .05, 3.1, W, .04); [g.rect(8.7 + i * .96, 9.55 + i * .96, z0, z1, GLASS, .055) for i in range(4) for z0, z1 in ((.15, 2.1), (2.2, 3.0))]; g.poly([(6.0, 3.25), (12.4, 3.25), (12.0, 3.85), (6.4, 3.85)], KS, .05); g.label(L / 2, 3.62, 1.9, .55, .07, 'KIA', '#ffffff')
    [g.window(x, 2.0, 2.8, .95, 2, 1, W) for x in (3.0, 4.1, 5.1, 15.7)]; [g.rect(x - .5, x + .5, .05, 1.95, W, .04) for x in (4.2, 16.0)]; [F[3].rect(41 - a - 3.4, 41 - a, .1, 2.9, (.44, .45, .46), .04) for a in (6, 12, 24, 30)]
    # planters along the edge of the yard
    for i in range(6): a = (-74.0 + i * 1.9 + 1.6, -405.2 - i * 3.7); v = [(a[0] + dx, a[1] + dy) for dx, dy in ((-.3, 0), (.35, -1.35), (.8, -1.13), (.15, .22))]; h.block(v, 0, .55, (.22, .13, .07), (.06, .10, .03)); h.parts.append(Polygon(v))
    slut(h)
    # ---- the small brick house on the quay
    h = ny('Marquardt & Tørnøe, kajen'); q = Q((-154.9, -238.0), (-158.2, -226.6)); L = 11.87; RQ, SQ, MO = B(.33, .095, .06), (.27, .075, .05), (.19, .085, .05); F1 = mur(h, q, 0, 7.9, 0, 4.8, 0, 3.5, RQ); valm(h, q, 0, 7.9, 0, 4.8, 3.45, 3.0, MO, .35, 2.2); F2 = mur(h, q, 7.9, L, .5, 4.3, 0, 3.0, RQ); valm(h, q, 7.0, L, .5, 4.3, 2.95, 2.3, MO, .3, 1.7)
    for g in F1 + F2: g.rect(0, g.L, 0, .5, (.27, .26, .25), .04); g.box(-.06, g.L + .06, 2.72 if g in F2 else 3.2, 2.92 if g in F2 else 3.42, W, .2, 0)
    for g in (F1[0], F1[1], F1[3], F1[2]): [g.box(a, a + .5, .55 + i * .36, .82 + i * .36, B(.40, .12, .075), .05, 0) for a in (0, g.L - .5) for i in range(7)]
    vin(F1[0], (2.7, 4.9), 1.05, 2.65, 1.15, 2, 3, WHITE, .09, (.42, .41, .39)); F1[0].window(7.1, 1.05, 2.65, .9, 2, 3, WHITE); g = F2[1]; g.poly([(1.9 + .38 * math.cos(math.pi * i / 8), 1.85 + .55 * math.sin(math.pi * i / 8)) for i in range(16)], W, .04); g.poly([(1.9 + .28 * math.cos(math.pi * i / 8), 1.85 + .44 * math.sin(math.pi * i / 8)) for i in range(16)], GLASS, .055); F1[0].label(4.6, 2.98, 5.4, .3, .06, "Marquardt & Tornøe's Eftf.", '#f2efe8'); F1[2].rect(3, 4, .1, 2.2, (.10, .16, .12), .04); vin(F1[2], (1.5, 6), 1.05, 2.5, 1.1, 2, 3)
    slut(h, ("Marquardt & Tornøe's Eftf.", 'service', 'office', F1[0].p(4, 0, 1.5)[:2]))
    # ---- Danish Agro: long store on the quay
    h = ny('Danish Agro'); q = Q((-168.3, -158.7), (-207.2, -18.2)); D = 36.4; CO, RF, GM, S0 = (.36, .345, .32), (.105, .105, .095), (.045, .13, .085), 104.0; BB = B(.24, .13, .085); f, r, b, l = mur(h, q, 0, S0, 0, D, 0, 4.4, CO); E_ = sadel(h, q, 0, S0, 0, D, 4.4, 12.3, RF, 's', GM, .5, (.03, .08, .055))
    for g in (f, b): linjer(g, 0, g.L, .1, 4.3, 3.0, (.22, .21, .195), .015, .05); [g.box(x - .22, x + .22, 0, 4.3, (.42, .405, .38), .14, 0) for x in [i * 16.5 + .3 for i in range(7)]]; g.rect(0, g.L, 0, .4, (.24, .235, .22), .03); g.box(0, g.L, 4.15, 4.35, (.20, .20, .19), .5, 0)
    [f.rect(x - .5, x + .5, .05, 2.05, W, .04) for x in (1.7, 18.0, 33.8)]; [(f.rect(a, b_, .05, 3.6, (.30, .31, .31), .05), [f.rect(a, b_, z, z + .03, (.2, .21, .21), .06) for z in (.7, 1.4, 2.1, 2.8)]) for a, b_ in ((47.6, 52.0), (68.5, 72.9))]; [f.window(x, 2.6, 3.3, 2.0, 3, 1, W) for x in (24, 40, 60, 80, 92)]
    for a, b_ in ((11.6, 15.5), (28.6, 31.6), (36.5, 40.2)): R = [f.p(a, 0, .3)[:2], f.p(b_, 0, .3)[:2], f.p(b_, 0, 1.5)[:2], f.p(a, 0, 1.5)[:2]]; h.block(R, 0, .85, (.50, .49, .47)); h.parts.append(Polygon(R))
    g = l; g.rect(0, g.L, 0, 3.4, BB, .03); g.rect(0, g.L, 3.4, 4.4, GM, .03); y = E_[0] if math.dist(E_[0].a, l.a) < 2 or math.dist(E_[0].b, l.b) < 2 else E_[1]; k_ = 12.3 / (D / 2); [y.rect(x, x + .05, 4.4, 4.4 + k_ * min(x, D - x) - .3, (.03, .095, .06), .02) for x in [1 + i * .9 for i in range(39)]]
    y.rect(12.7, 23.7, 6.0, 8.2, W, .05); y.label(15.9, 7.1, 5.4, 1.3, .07, 'Danish', '#17713d'); y.label(21.1, 7.1, 3.9, 1.3, .07, 'Agro', '#c3202b'); [(g.rect(a, a + 4, .05, 3.3, (.33, .34, .34), .05), [g.rect(a, a + 4, z, z + .03, (.2, .21, .21), .06) for z in (.7, 1.4, 2.1, 2.8)]) for a in (9, 22)]
    c = l.p(29.5, 0, 1.4)[:2]; [h.block([(c[0] + math.cos(a_) * .1, c[1] + math.sin(a_) * .1) for a_ in (0, 1.57, 3.14, 4.71)], 0, 9.5, ST)]; h.parts.append(Point(c).buffer(1.25))
    for i in range(40): a_, a2 = i * .42, (i + 1) * .42; z = .2 + i * .21; P_ = [(*c, z), (c[0] + 1.15 * math.cos(a_), c[1] + 1.15 * math.sin(a_), z), (c[0] + 1.15 * math.cos(a2), c[1] + 1.15 * math.sin(a2), z)]; h.quad(P_ + P_[-1:], ST, True); h.quad(P_[::-1] + P_[:1], ST, True); u0, u1 = P_[1], P_[2]; [h.quad([(u0[0], u0[1], z + v), (u1[0], u1[1], z + .21 + v), (u1[0], u1[1], z + .26 + v), (u0[0], u0[1], z + .05 + v)][::w_], ST) for v in (.5, 1.0) for w_ in (1, -1)]
    t = mur(h, q, 47.6, 51.9, 16.0, 20.4, 15.0, 19.0, GM); sadel(h, q, 47.6, 51.9, 16.0, 20.4, 19.0, 1.3, RF, 's', GM, .2)
    h.slope([(*q(52, 18.0), 16.75), (*q(80, 18.0), 16.75), (*q(80, 17.0), 16.2), (*q(52, 17.0), 16.2)], (.13, .13, .12)); slut(h, ('Danish Agro', 'butik', 'agrarian', f.p(1.7, 0, 3)[:2]))
    h = ny('Danish Agro, nordhal'); GH = (.10, .19, .14); f, r, b, l = mur(h, q, S0 + .1, 145.8, 0, D, 0, 6.2, GH); sadel(h, q, S0 + .1, 145.8, 0, D, 6.2, 5.2, (.27, .27, .265), 's', GH, .3, (.05, .10, .075)); [linjer(g, 0, g.L, .1, 6.1, .45, (.075, .15, .11)) for g in (f, r, b)]; [(g.rect(a, a + 4.6, .05, 4.6, (.48, .49, .49), .04), [g.rect(a, a + 4.6, z, z + .03, (.3, .31, .31), .05) for z in (.9, 1.8, 2.7, 3.6)]) for g, X in ((f, (6, 20, 33)), (r, (8, 23))) for a in X]; r.label(D / 2, 5.4, 6, .9, .06, 'Danish Agro', '#ffffff'); slut(h)
    # ---- fence, gate and heaps of stone on the quay
    RV = LineString([(-155.7, -193.5), (-152.6, -208.0), (-140.7, -254.9), (-134.0, -281.0), (-121.5, -318.5), (-109.5, -347.7), (-95.0, -382.9), (-83.5, -409.2), (-78.0, -421.5)]); K = RV.parallel_offset(7.6, 'right', join_style=2); K = K if K.coords[0][1] > K.coords[-1][1] else LineString(list(K.coords)[::-1]); h = ny('hegn på kajen'); FB = (.035, .055, .105); port = K.project(Point(-141.5, -283.0)); s1 = K.project(Point(-129, -319))
    def hegn(a, b_, c, zt, step, solid=True):
        n_ = max(1, round((b_ - a) / 2.6)); P_ = [K.interpolate(a + (b_ - a) * i / n_).coords[0] for i in range(n_ + 1)]
        for p, p2 in zip(P_, P_[1:]): railing(h, p, p2, .12, zt, c, step)
        for p in P_: h.block([(p[0] + u, p[1] + v) for u, v in ((-.05, -.05), (.05, -.05), (.05, .05), (-.05, .05))], 0, zt + .08, c)
        h.parts.append(LineString(P_).buffer(.1))
    hegn(0, port - 4.5, FB, 1.75, .14); hegn(port + 4.5, s1, FB, 1.75, .14); hegn(s1 + .2, K.length, (.30, .31, .32), 1.85, .22)
    for s_, v in ((port - 4.5, 1), (port + 4.5, -1)): p = K.interpolate(s_).coords[0]; p2 = (p[0] - 4.2, p[1] - 1.4 + v * .5); railing(h, p, p2, .15, 1.75, FB, .14); h.parts.append(LineString([p, p2]).buffer(.1))
    import random; R_ = random.Random(4)
    def bunke(x, y, ra, rb, a_, hh, c):                           # loose heap: rings of uneven points up to a rounded top
        n_ = 14; ring = lambda k, z: [(x + (ra * math.cos(t) * math.cos(a_) - rb * math.sin(t) * math.sin(a_)) * k * R_.uniform(.88, 1.1), y + (ra * math.cos(t) * math.sin(a_) + rb * math.sin(t) * math.cos(a_)) * k * R_.uniform(.88, 1.1), z * R_.uniform(.9, 1.1)) for t in [2 * math.pi * i / n_ for i in range(n_)]]; RR = [ring(1, 0), ring(.72, hh * .42), ring(.42, hh * .78), ring(.14, hh)]
        for A, A2 in zip(RR, RR[1:]):
            for i in range(n_): m_ = R_.uniform(.82, 1.15); h.slope([A[i], A[(i + 1) % n_], A2[(i + 1) % n_], A2[i]], tuple(v * m_ for v in c))
        h.slope([RR[-1][0], RR[-1][4], RR[-1][7], RR[-1][11]], c); h.parts.append(Polygon([p[:2] for p in RR[1]]).buffer(ra * .12))
        for _ in range(int(ra * 9)): t, u = R_.uniform(0, 6.28), R_.uniform(.85, 1.15); e_ = R_.uniform(.12, .32); X_, Y_ = x + (ra * math.cos(t) * math.cos(a_) - rb * math.sin(t) * math.sin(a_)) * u, y + (ra * math.cos(t) * math.sin(a_) + rb * math.sin(t) * math.cos(a_)) * u; h.block([(X_ - e_, Y_ - e_ * .7), (X_ + e_ * .8, Y_ - e_), (X_ + e_, Y_ + e_ * .8), (X_ - e_ * .7, Y_ + e_)], 0, e_ * 1.1, tuple(v * R_.uniform(.8, 1.15) for v in c))
    GRUS, STEN = (.34, .33, .31), (.42, .41, .385); [bunke(*u) for u in ((-172, -192, 7, 4.5, -1.1, 3.0, GRUS), (-134, -345, 9, 5, -1.15, 3.4, STEN), (-127, -363, 7.5, 4.5, -1.2, 2.8, GRUS), (-117, -381, 9, 5, -1.1, 3.6, STEN), (-108, -399, 6, 4, -1.0, 2.4, GRUS))]
    for s_ in range(12, int(K.length), 48): p = K.interpolate(s_).coords[0]; p = (p[0] - 1.2, p[1]); [h.block([(p[0] + u * w_, p[1] + v * w_) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], z0, z1, (.45, .46, .47)) for w_, z0, z1 in ((.09, 0, 6), (.06, 6, 11.5))]; h.block([(p[0] - .2, p[1] - .12), (p[0] + 1.7, p[1] - .12), (p[0] + 1.7, p[1] + .12), (p[0] - .2, p[1] + .12)], 11.4, 11.55, (.45, .46, .47)); h.parts.append(Point(p).buffer(.14))
    h.foot = Polygon([(-172, -192), (-171, -192), (-171, -191)]); h.clear = h.foot; h.pois = []; return H

def vestergade():
    """Vestergade from Faergestraede to Sundbystraede: garages, car parks, the police station and small houses. Street View by Google, September 2025, and the aerial picture on Google Maps.
    Guessed: the backs, the yards, the hall behind the garages and the north side of the police station"""
    H = []; ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = _hjaelp(H); W, BL_, DG = (.72, .72, .70), (.03, .03, .032), (.12, .125, .135); PE, SO = (.66, .48, .31), (.38, .37, .35)
    def tagsten(h, a, b, z, w=.3, c=B(.38, .115, .07), foot=(.45, .44, .42)):          # brick wall with a little tiled roof
        f = bar(h, a, b, w, z, c); g = h.face(b, a)
        for y in (f, g): y.rect(0, y.L, 0, .3, foot, w / 2 + .02); h.slope([y.p(-.05, z - .06, w / 2 + .16), y.p(y.L + .05, z - .06, w / 2 + .16), y.p(y.L + .05, z + .2, 0), y.p(-.05, z + .2, 0)], TILE)
        return f
    # ---- the plastered workshop, no. 22, with a roof that rises towards the north
    h = ny('Vestergade 24'); q = Q((-130.3, 31.9), (-131.1, 41.5)); L = 9.63; D = 28.6; GB = B(.34, .29, .22); f, r, b, l = mur(h, q, 0, L, 0, D, 0, 5.0, PE); f.poly([(0, 5), (L, 5), (L, 7.0)], PE); b.poly([(0, 5), (L, 5), (0, 7.0)], PE); r.rect(0, D, 0, 7.0, GB, .01); h.slope([(*q(-.4, -.25), 4.95), (*q(L + .15, -.25), 7.1), (*q(L + .15, D + .2), 7.1), (*q(-.4, D + .2), 4.95)], DG)
    f.poly([(-.4, 4.75), (L + .1, 6.92), (L + .1, 7.12), (-.4, 4.97)], (.10, .10, .10), .27); f.rect(0, L, 0, .35, SO, .04); l.box(-.1, D + .1, 4.8, 4.95, (.45, .47, .48), .5, .3); f.box(.18, .3, .1, 4.8, (.45, .47, .48), .12, 0)
    for x, z0, z1, w_, nx, nz in ((4.2, 1.1, 2.6, 1.5, 1, 1), (8.2, 1.1, 2.5, 1.6, 2, 1), (6.3, 4.0, 5.6, 1.25, 2, 2), (8.75, 4.5, 5.7, .8, 2, 2)): f.box(x - w_ / 2 - .08, x + w_ / 2 + .08, z0 - .1, z0, DG, .1, 0); f.window(x, z0, z1, w_, nx, nz, W, .09)
    vin(l, [3 + i * 3.6 for i in range(7)], 1.1, 2.4, 1.2, 2, 2); vin(l, [3 + i * 3.6 for i in range(7)], 3.2, 4.4, 1.1, 2, 2); slut(h)
    # ---- five garages with dark gates, no. 22
    h = ny('Vestergade 22, garager'); q = Q((-131.1, 41.6), (-129.9, 60.2)); L = 18.64; GA = (.075, .085, .09); F = mur(h, q, 0, L, 0, 8.7, 0, 3.9, PE); fladt(h, F, 3.9, (.60, .50, .38)); f = F[0]; P_ = [.35, 4.4, 7.6, 12.1, 15.5, 18.25]; Q_ = [1.2, 4.9, 8.3, 12.5, 16.0]
    f.rect(.3, 18.3, 0, 3.1, BL_, .02); f.box(.2, 7.7, 3.05, 3.2, (.25, .11, .07), .09, 0); f.box(12.1, 18.3, 3.05, 3.2, (.25, .11, .07), .09, 0)
    for a in (0, 4.4, 7.6, 12.1, 15.5, 18.2): f.box(a, a + .5, 0, 3.9, PE, .22, 0)
    for i, a in enumerate(Q_):
        a = max(a, .55); b_ = P_[i + 1]; f.rect(a, b_, .05, 3.0, GA, .04); [f.rect(a, b_, z, z + .02, (.045, .05, .055), .05) for z in (.6, 1.15, 1.7, 2.6)]; m = (a + b_) / 2
        for x in (m - .95, m, m + .95): f.rect(x - .33, x + .33, 2.12, 2.5, (.32, .34, .35), .055); f.rect(x - .28, x + .28, 2.17, 2.45, (.60, .62, .61), .065)
        [f.rect(*u, (.55, .56, .57), .06) for u in ((m - .5, m - .46, .15, 2.0), (m + .46, m + .5, .15, 2.0), (m - .5, m + .5, 1.97, 2.01), (m - .5, m + .5, .13, .17))]; f.rect(m + .32, m + .42, 1.0, 1.04, (.7, .7, .7), .08)
        if i != 2: f.poly([(m + .13 * math.cos(math.pi * j / 6), 2.75 + .13 * math.sin(math.pi * j / 6)) for j in range(12)], (.5, .03, .03), .07); f.poly([(m + .09 * math.cos(math.pi * j / 6), 2.75 + .09 * math.sin(math.pi * j / 6)) for j in range(12)], (.02, .1, .45), .08)
    f.label(9.95, 2.06, .3, .18, .07, '22', '#e6e6e6'); slut(h)
    h = ny('Vestergade 22, haller'); q = Q((-139.9, 41.7), (-138.8, 60.2)); F = mur(h, q, .1, 18.5, 0, 20.5, 0, 5.2, GB); fladt(h, F, 5.2, DG); slut(h)
    # ---- car park at no. 18: open sheds, pale board fence, slim young trees
    h = ny('Vestergade 18, bilskur'); q = Q((-153.4, 61.7), (-153.0, 88.0)); WO = (.40, .34, .25); F = mur(h, q, 0, 26.3, 2.4, 5.4, 0, 2.5, (.20, .17, .13)); h.slope([(*q(-.2, -.1), 2.35), (*q(26.5, -.1), 2.35), (*q(26.5, 5.5), 2.95), (*q(-.2, 5.5), 2.95)], DG); h.quad([(*q(-.2, 5.5), 2.9), (*q(26.5, 5.5), 2.9), (*q(26.5, -.1), 2.3), (*q(-.2, -.1), 2.3)], (.22, .20, .17))
    for i in range(9): p = q(.1 + i * 3.26, .1); h.block([(p[0] - .07, p[1] - .07), (p[0] + .07, p[1] - .07), (p[0] + .07, p[1] + .07), (p[0] - .07, p[1] + .07)], 0, 2.33, (.33, .27, .19))
    def plank(h, a, b, z, c=WO): 
        f = h.face(a, b); g = h.face(b, a)
        for y in (f, g): y.rect(0, y.L, .08, z, c, .05); linjer(y, 0, y.L, .08, z, .16, tuple(v * .72 for v in c), .055, .018); [y.rect(i * 2.4 - .06, i * 2.4 + .06, 0, z + .08, tuple(v * .8 for v in c), .09) for i in range(int(y.L / 2.4) + 1)]
        h.parts.append(LineString([a, b]).buffer(.1))
    plank(h, (-139.2, 60.9), (-152.5, 61.2), 1.8); f = h.face((-190, 92.38), (-131.5, 96.37)); f.rect(0, f.L, .08, 1.78, WO, .0); linjer(f, 0, f.L, .08, 1.76, .2, (.28, .24, .175), .008)
    f = h.face((-128.4, 73.2), (-128.3, 74.0)); g = h.face((-128.3, 74.0), (-128.4, 73.2))
    for y in (f, g): y.box(.36, .42, 0, 2.6, (.5, .51, .52), .03, -.03); y.rect(.02, .78, 2.0, 2.75, (.01, .10, .45), .04); y.label(.4, 2.38, .5, .55, .05, 'P', '#ffffff')
    slut(h)
    # ---- low brick walls round the car park opposite
    h = ny('mur om parkeringen'); [tagsten(h, a, b, z) for a, b, z in (((-120.9, 52.2), (-109.0, 52.7), 1.7), ((-109.0, 52.7), (-97.5, 53.2), 1.45), ((-120.4, 31.5), (-108.0, 31.6), 1.5), ((-108.0, 31.6), (-91.0, 31.7), 1.25), ((-120.7, 36.5), (-120.4, 31.6), 1.5))]; h.trees = [(-95.5, 49.0, .55), (-91.0, 42.0, .5)]; slut(h)
    # ---- no. 19: storehouse in red boards with a hipped felt roof
    h = ny('Vestergade 19'); RB = (.135, .022, .020); q = Q((-115.5, 70.8), (-116.0, 58.6)); L = 12.2; F = mur(h, q, 0, L, 0, 23.3, 0, 3.2, RB)
    for g in F: linjer(g, 0, g.L, .4, 3.15, .2, (.12, .016, .016), .015, .03); g.rect(0, g.L, 0, .4, (.36, .35, .33), .03); g.box(-.3, g.L + .3, 3.08, 3.26, (.55, .56, .57), .32, 0)
    valm(h, q, 0, L, 0, 8.6, 3.22, 1.7, (.105, .105, .10), .3, 4.0); [valm(h, q, 0, L, a, a + 7.6, 3.22, 1.6, (.105, .105, .10), .3) for a in (8.4, 15.7)]; F[0].box(4.9, 5.02, .2, 3.1, (.55, .56, .57), .12, 0); [(F[0].rect(6.0, 6.6, 2.0, 2.6, (.01, .10, .45), .12), F[0].label(6.3, 2.3, .4, .45, .13, 'P', '#ffffff'), F[1].rect(2.8, 3.4, 1.3, 2.1, W, .04))]
    F = mur(h, q, 1.5, 10, 23.3, 29, 0, 2.9, RB); valm(h, q, 1.5, 10, 23.2, 29, 2.95, 1.2, (.105, .105, .10)); slut(h)
    # ---- the police: low pavilion in red boards with white strips
    h = ny('Politiet, pavillon'); PR = (.15, .020, .025); q = Q((-113.4, 93.2), (-113.0, 77.3)); L = 15.9; F = mur(h, q, 0, L, 0, 15.0, 0, 3.2, PR); valm(h, q, 0, L, 0, 15.0, 3.25, 1.0, (.10, .105, .11), .35, 5.5)
    for g in F: linjer(g, 0, g.L, .9, 3.2, .17, (.15, .016, .022), .012, .02); g.rect(0, g.L, 0, .85, (.52, .53, .53), .05); [g.box(0, g.L, z, z + .055, (.62, .62, .61), .05, 0) for z in (1.05, 1.52, 2.0, 2.47, 2.95)]; g.box(-.3, g.L + .3, 3.1, 3.27, (.13, .135, .14), .36, 0)
    for g in F: vin(g, (2.0, 4.7, 7.35, 10.0, 12.7), 1.62, 2.86, 1.25, 2, 2, W, .08)
    slut(h)
    # ---- the police station: three storeys of red brick on a grey stone floor
    h = ny('Politigården'); BR, GS, CO = B(.27, .095, .06), (.36, .36, .345), (.50, .49, .455); q = Q((-114.4, 111.3), (-114.1, 97.7)); LW, SD = 13.6, 33.0; EZ = 14.4; ROW = [(3.6, 5.6), (7.2, 9.2), (10.7, 12.6)]
    def pol(F, ez=EZ):
        for g in F:
            g.rect(0, g.L, 0, 3.05, GS, .06); [g.rect(0, g.L, z, z + .025, (.24, .24, .23), .068) for z in (.6, 1.15, 1.7, 2.25)]; g.box(-.06, g.L + .06, 2.95, 3.15, GS, .13, 0); g.box(-.05, g.L + .05, 6.3, 6.55, CO, .1, 0)
            if ez > 13: g.box(-.05, g.L + .05, ez - .75, ez - .3, CO, .09, 0); g.box(-.4, g.L + .4, ez - .3, ez, CO, .45, 0)
    def rude(g, X, rows=3, kl=True, w_=1.2):
        for x in X:
            for z0, z1 in ROW[:rows]: g.box(x - w_ / 2 - .08, x + w_ / 2 + .08, z0 - .13, z0, CO, .1, 0); g.window(x, z0, z1, w_, 4, 4, W, .06, .04)
            if kl: g.window(x, .85, 2.3, w_, 4, 3, W, .06, .08)
    M_ = mur(h, q, 3.1, LW, 0, SD, 0, EZ, BR); V_ = mur(h, q, 0, 3.2, 0, 7.9, 0, EZ, BR); E_ = mur(h, q, -.6, 3.2, 25.3, SD, 0, EZ, BR); C_ = mur(h, q, -1.6, 3.2, 13.7, 19.5, 0, 12.0, BR); [pol(F, z) for F, z in ((M_, EZ), (V_, EZ), (E_, EZ), (C_, 12.0))]
    f = h.face(q(0, 0), q(LW, 0)); rude(f, (3.4, 6.0, 8.7, 11.4), 3, False); [f.window(x, .85, 2.3, 1.2, 4, 3, W, .06, .08) for x in (3.6, 11.4)]; f.rect(5.4, 6.6, .85, 2.3, (.30, .30, .285), .08); f.rect(1.0, 2.3, .3, 2.6, W, .09); f.rect(1.95, 2.2, 1.5, 2.45, GLASS, .1); trappe(h, f, 1.65, 1.9, .3, 2, GS); f.box(3.85, 3.97, .1, EZ - .4, (.28, .33, .37), .16, 0)
    s = M_[1]; AX = [1.9, 4.4, 7.3, 9.8, 12.1, 15.4, 18.0, 20.4, 22.7, 25.7, 28.4, 31.1]; rude(s, AX); s.box(5.8, 5.92, .1, EZ - .4, (.28, .33, .37), .16, 0); s.box(14.3, 16.5, 6.9, 7.1, CO, .9, 0); pp = [s.p(14.3, 6.9, 0), s.p(16.5, 6.9, 0), s.p(16.5, 6.9, .9), s.p(14.3, 6.9, .9)]; h.quad(pp, CO); h.quad(pp[::-1], CO); [railing(h, s.p(a, 0, o)[:2], s.p(b, 0, o2)[:2], 7.1, 8.0, BL_, .14) for a, b, o, o2 in ((14.35, 16.45, .85, .85), (14.35, 14.35, .05, .85), (16.45, 16.45, .85, .05))]; s.rect(14.5, 14.75, 7.1, 9.5, CO, .06); s.rect(16.05, 16.3, 7.1, 9.5, CO, .06); s.box(14.4, 16.4, 9.4, 9.65, CO, .14, 0)
    rude(M_[3], [SD - x for x in (10.8, 22.4)]); rude(V_[3], [3.9]); rude(E_[3], [3.9]); rude(C_[3], [1.6, 4.2], 3); rude(E_[1], [1.9]); rude(M_[2], [2, 5, 8]); valm(h, q, 3.1, LW, 0, SD, EZ, 4.6, TILE, .45); [valm(h, q, x0, 8.4, a, b, EZ, 3.9, TILE, .45) for x0, a, b in ((0, 0, 7.9), (-.6, 25.3, SD))]; valm(h, q, -1.6, 4, 13.7, 19.5, 12.0, 2.4, TILE, .4)
    for x, d in ((11.6, 2.4), (6.0, 21.6), (8.4, 28.5), (6.8, 12.8)): h.block([q(x - .45, d - .8), q(x + .45, d - .8), q(x + .45, d + .8), q(x - .45, d + .8)], EZ, 19.4, BR)
    for x, w_ in ((10.9, 2.6), (15.9, 1.4), (22.7, 1.4)): kvist(h, s, x, EZ + .35, w_, 1.3, 1.5, W, (.20, .23, .22), -.45, 3 if w_ > 2 else 2)
    for a, w_ in ((3.5, 1.2), (13.2, 1.1), (18.5, 1.1), (25.8, 1.1), (28.6, 1.1)): h.slope([s.p(a, EZ + 1.6, -1.75), s.p(a + w_, EZ + 1.6, -1.75), s.p(a + w_, EZ + 2.5, -2.9), s.p(a, EZ + 2.5, -2.9)], (.06, .075, .095))
    v = [(-117.5, 95.6), (-117.45, 94.5)]
    for a, b in (v, v[::-1]): g = h.face(a, b); g.box(0, g.L, .05, 2.4, (.20, .25, .31), .09, 0); g.label(g.L / 2, 1.8, .85, .24, .1, 'POLITI', '#ffffff'); g.label(g.L / 2, 1.35, .6, .1, .1, 'Vestergade 17', '#ffffff')
    h.parts.append(LineString(v).buffer(.12)); h.trees = [(-117.0, y, .5) for y in (108.6, 104.4, 100.4)]
    f = bar(h, (-116.9, 113.3), (-109.5, 113.3), .28, 1.35, YBRICK); g = h.face((-114.5, 111.4), (-114.5, 113.2)); y = h.face((-114.5, 113.2), (-114.5, 111.4)); [(u.rect(0, u.L, .1, 1.7, (.26, .34, .40), .02), linjer(u, 0, u.L, .1, 1.7, .2, (.18, .25, .30), .03)) for u in (g, y)]; slut(h, ('Nykøbing Falster Politi', 'service', 'police', h.face(q(0, 0), q(LW, 0)).p(12.6, 0, 3)[:2]))
    # ---- forecourt of Oernes Revision
    h = ny('Øernes Revision, forplads'); KA = (.42, .41, .385)
    for a, b in (((-117.0, 114.2), (-116.5, 123.4)), ((-116.4, 130.6), (-115.9, 143.6)), ((-116.5, 123.4), (-113.6, 123.5)), ((-116.4, 130.6), (-113.6, 130.5))): bar(h, a, b, .35, .5, KA); y = h.face(b, a); g = h.face(a, b); [u.rect(0, u.L, 0, .2, (.06, .06, .06), .185) for u in (y, g)]
    haek(h, (-115.6, 115.4), (-115.2, 122.6), 1.5, .85, 11, (.075, .115, .030)); haek(h, (-113.4, 122.7), (-106, 122.9), .8, .8, 12); haek(h, (-115.0, 132.4), (-114.6, 142.5), 1.5, .75, 13, (.075, .115, .030)); haek(h, (-113.2, 131.4), (-104.5, 131.5), .9, .8, 14); haek(h, (-97.5, 124.4), (-97.5, 130.2), 1.2, .9, 15); haek(h, (-104.5, 142.2), (-99, 142.8), 1.0, .9, 16)
    v = [(-114.2, 131.9), (-113.4, 130.95)]
    for a, b in (v, v[::-1]): g = h.face(a, b); g.box(0, g.L, .15, 2.1, W, .08, 0); g.rect(0, g.L, .1, .25, (.03, .04, .09), .09); g.rect(.1, g.L - .1, 1.45, 1.75, (.03, .04, .09), .09); g.label(g.L / 2, 1.6, 1.05, .3, .1, 'øernes', '#ffffff'); g.label(g.L / 2, 1.2, 1.0, .28, .1, 'revision', '#1a2140')
    h.parts.append(LineString(v).buffer(.12)); f = tagsten(h, (-115.8, 144.6), (-104, 146.2), 1.45, .3, W); tagsten(h, (-104, 146.2), (-96.5, 147.2), 1.75, .3, W); h.block([(-98.6, 127.2), (-98.5, 127.2), (-98.5, 127.3), (-98.6, 127.3)], 0, 9, W); h.parts.append(Point(-98.55, 127.25).buffer(.12)); y = h.face((-98.5, 127.1), (-98.5, 125.6)); [u.poly([(0, 8.1), (1.5, 8.35), (0, 8.8)] if u is y else [(0, 8.35), (1.5, 8.1), (1.5, 8.8)], (.55, .03, .04), .0) for u in (y, h.face((-98.5, 125.6), (-98.5, 127.1)))]; h.trees = [(-112.4, 141.0, .6), (-111.5, 116.5, .55)]; slut(h)
    # ---- the east side: garage behind a grey fence, nos. 7, 5, 3 and 1
    LN = LineString([(-120.45, 186.2), (-115.7, 151.1)]); at = lambda s: LN.interpolate(s).coords[0]; S1, S3, S5, S7 = 7.1, 20.7, 30.3, LN.length; BK = B(.33, .10, .062); GG, BG = B(.36, .355, .33), (.12, .16, .21); sten = (.33, .32, .30)
    h = ny('Vestergade 7, garage'); q = Q(at(S5), at(S7)); L = S7 - S5; F = mur(h, q, 0, L, 0, 9.5, 0, 2.4, (.52, .54, .55)); fladt(h, F, 2.4, (.45, .47, .48)); [linjer(g, 0, g.L, .05, 2.3, .17, (.40, .42, .43)) for g in F]; F[0].box(0, L, 1.75, 1.83, (.44, .46, .47), .05, 0); [(F[1].rect(a, a + 2.6, .05, 2.05, W, .04), F[1].rect(a + 1.15, a + 1.45, .95, 1.05, (.3, .3, .3), .05)) for a in (.8, 3.8, 6.6)]; slut(h)
    h = ny('Vestergade 7'); q = Q(at(S3), at(S5)); L = S5 - S3; f, r, b, l = F = mur(h, q, 0, L, 0, 8.7, 0, 7.4, BK); sadel(h, q, 0, L, 0, 8.7, 7.4, 3.9, TILE, 's', BK, .22); f.rect(0, L, 0, 3.4, GG, .03); f.box(0, L, 3.36, 3.56, (.44, .43, .41), .16, 0); f.box(-.05, L + .05, 7.15, 7.42, B(.27, .08, .05), .16, 0); f.rect(0, L, 0, .15, sten, .05)
    for a, b_ in ((3.9, 6.0), (7.0, 9.2)):
        m = (a + b_) / 2; f.rect(a - .12, b_ + .12, .1, 3.32, BG, .045); f.rect(a, b_, .1, .8, W, .06); [f.rect(a + .06 + i * (b_ - a) / 3, a + (i + 1) * (b_ - a) / 3 - .03, .16, .74, GLASS, .07) for i in range(3)]; f.rect(a, b_, .86, 1.6, (.16, .20, .245), .06); [f.rect(a, b_, z, z + .015, (.09, .12, .16), .07) for z in (1.05, 1.24, 1.43)]; f.window(m, 1.65, 3.25, b_ - a, 3, 2, W, .07, .06)
    f.rect(.6, 2.9, .05, 2.5, (.018, .018, .018), .045); [f.rect(.65 + i * .16, .68 + i * .16, .1, 2.45, (.09, .07, .06), .07) for i in range(14)]; f.rect(.75, 2.75, 2.62, 3.25, (.16, .20, .245), .05); h.slope([f.p(.3, 2.45, .75), f.p(3.2, 2.45, .75), f.p(3.2, 2.72, .03), f.p(.3, 2.72, .03)], (.36, .37, .37)); vin(f, (1.8, 5.0, 8.2), 4.75, 6.4, 1.15, 2, 3, W, .08); kvist(h, f, 2.0, 8.0, 3.2, 1.7, 2.0, (.10, .105, .11), DG, -.45, 3); r.window(3.2, .9, 1.9, .9, 2, 1, W); vin(b, (2, 5, 8), 1.2, 2.6, 1.1, 2, 2); vin(b, (2, 5, 8), 4.7, 6.1, 1.1, 2, 2); slut(h)
    h = ny('Vestergade 5'); q = Q(at(S1), at(S3)); L = S3 - S1; f, r, b, l = mur(h, q, 0, L, 0, 8.9, 0, 7.6, BK); sadel(h, q, 0, L, 0, 8.9, 7.6, 4.1, TILE, 's', BK, .22); f.box(-.03, L + .03, 7.1, 7.62, B(.27, .08, .05), .13, 0); f.rect(.35, 2.9, .05, 3.15, (.016, .016, .016), .02); f.box(.2, .35, 0, 3.3, BK, .02, 0); f.label(3.2, 2.35, .22, .3, .05, '5', '#3c4146'); f.box(6.0, 6.12, .1, 7.2, (.33, .37, .40), .15, 0)
    vin(f, (4.6, 7.7, 9.3, 12.2), 2.0, 3.35, 1.75, 3, 1, W, .07, sten); vin(f, (1.6, 4.6, 7.7, 9.3, 12.2), 4.85, 6.05, 1.65, 3, 1, W, .07, sten); vin(f, (4.6, 7.7, 9.3, 12.2), .15, .75, 1.7, 3, 1, W, .06)
    [kvist(h, f, x, 8.0, 1.7, 1.35, 1.6, W, TILE, -.35, 3) for x in (1.8, 4.6, 9.0, 12.0)]; vin(b, (2, 5, 8, 11), 1.8, 3.1, 1.3, 2, 1); vin(b, (2, 5, 8, 11), 4.7, 5.9, 1.3, 2, 1); slut(h)
    h = ny('Vestergade 3'); q = Q(at(0), at(S1)); BT = B(.30, .098, .066); KZ = (.27, .27, .27); GV = (.70, .70, .68)
    def dobbelt(g, m, z0, z1, w_=.95):                            # two windows in one moulded white frame
        g.rect(m - w_ - .32, m + w_ + .32, z0 - .1, z1 + .28, GV, .06); g.box(m - w_ - .42, m + w_ + .42, z0 - .28, z0 - .1, GV, .16, 0); g.rect(m - .09, m + .09, z0, z1 + .28, BT, .065); [g.window(m + u * (w_ / 2 + .14), z0, z1, w_, 2, 2, W, .09, .075) for u in (-1, 1)]
    D_ = mur(h, q, 0, 1.0, 1.2, 6, 0, 3.0, PE); D_[0].rect(.08, .95, .3, 2.35, W, .03); D_[0].rect(.22, .8, 1.5, 2.2, GLASS, .05); h.slope([D_[0].p(-.1, 2.55, .8), D_[0].p(1.1, 2.55, .8), D_[0].p(1.1, 2.85, 0), D_[0].p(-.1, 2.85, 0)], (.34, .33, .32)); h.lid([g.a for g in D_], 3.0, DG, True)
    f, r, b, l = mur(h, q, 1.0, 4.55, 0, 9.5, 0, 6.6, BT); sadel(h, q, 1.0, 4.55, 0, 9.5, 6.6, 2.0, SLATE, 'd', BT, .25, GV); f.rect(0, f.L, 0, 1.15, KZ, .04); m = f.L / 2; dobbelt(f, m, 1.95, 3.75, .92); dobbelt(f, m, 5.3, 6.6, .85); f.rect(m - 1.05, m + 1.05, 4.55, 4.85, GV, .07); [f.poly([(x + .15 * math.cos(math.pi * i / 8 + math.pi / 2 * (1 if x < m else -1)), 4.7 + .15 * math.sin(math.pi * i / 8 + math.pi / 2 * (1 if x < m else -1))) for i in range(9)], GV, .07) for x in (m - 1.05, m + 1.05)]
    f.poly([(m + .36 * math.cos(math.pi * i / 8), 7.45 + .28 * math.sin(math.pi * i / 8)) for i in range(16)], GV, .06); f.poly([(m + .25 * math.cos(math.pi * i / 8), 7.45 + .18 * math.sin(math.pi * i / 8)) for i in range(16)], GLASS, .075); [f.window(x, .25, .85, .85, 1, 1, GV, .07, .06) for x in (m - .9, m + .9)]
    f, r, b, l = mur(h, q, 4.55, S1, 0, 9.0, 0, 4.7, BT); sadel(h, q, 4.55, S1, 0, 9.0, 4.7, 3.2, SLATE, 's', BT, .02); f.box(0, f.L, 4.15, 4.7, GV, .16, 0); f.rect(0, f.L, 0, 1.15, KZ, .04); m = f.L / 2 + .05; dobbelt(f, m, 1.95, 3.6, .82); f.window(m, .25, .85, .95, 1, 1, GV, .07, .06); kvist(h, f, m, 5.0, 1.1, 1.35, 1.5, (.23, .27, .29), SLATE, -.25, 1); g = f; g.poly([(m - .62, 6.38), (m + .62, 6.38), (m, 6.75)], GV, -.1); f.box(-.06, .06, .1, 4.6, (.36, .41, .44), .16, 0); slut(h)
    h = ny('Vestergade 1'); q = Q((-121.6, 194.25), (-120.4, 186.35)); L = 7.99; GP = (.60, .585, .54); f, r, b, l = mur(h, q, 0, L, 0, 16, 0, 2.95, GP); sadel(h, q, 0, L, 0, 16, 2.95, 3.95, TILE, 'd', GP, .1); f.rect(0, L, 0, .32, BL_, .04)
    for x in (1.35, 3.1, 4.85, 6.6): f.box(x - .6, x + .6, 1.0, 1.12, (.07, .08, .09), .12, 0); f.window(x, 1.12, 2.55, .98, 2, 2, W, .09)
    f.box(3.35, 4.75, 3.6, 3.7, (.07, .08, .09), .12, 0); f.window(4.05, 3.7, 4.85, 1.0, 2, 1, W, .09); [vin(g, (3, 6.5, 10, 13.5), 1.05, 2.3, 1.1, 2, 2) for g in (r, l)]; slut(h)
    # ---- the yellow corner house towards Sundbystraede, with its low annex
    h = ny('Vestergade, gult hjørnehus'); YL = (.70, .58, .34); BN = (.075, .035, .025); R = [(-116.0, 213.65), (-122.4, 211.65), (-124.0, 209.4), (-121.75, 194.6), (-114.6, 196.0)]; EH = 2.75; F = [h.face(R[i], R[(i + 1) % 5]) for i in range(5)]; [g.rect(0, g.L, 0, EH, YL) for g in F]; h.parts.append(Polygon(R)); [g.rect(0, g.L, 0, .22, BL_, .03) for g in F]; [g.box(-.1, g.L + .1, EH - .12, EH + .02, (.36, .38, .39), .32, 0) for g in F]
    T1, T2 = (-119.2, 208.6), (-117.9, 199.0); e = lambda p, z=EH: (p[0], p[1], z); O = [(-115.5, 214.0), (-122.55, 212.0), (-124.35, 209.45), (-122.05, 194.3), (-114.3, 195.7)]; top = lambda p: (*p, 5.65); MT = (.30, .075, .042)
    h.slope([e(O[0]), e(O[1]), top(T1), top(T1)], MT); h.slope([e(O[1]), e(O[2]), top(T1), top(T1)], MT); h.slope([e(O[2]), e(O[3]), top(T2), top(T1)], MT); h.slope([e(O[4]), e(O[0]), top(T1), top(T2)], MT); h.slope([e(O[3]), e(O[4]), top(T2), top(T2)], MT); h.block([(-118.6, 201.6), (-117.6, 201.8), (-117.7, 202.5), (-118.7, 202.3)], 4.8, 6.4, BR)
    f = F[0]; f.rect(2.1, 4.6, .75, 2.1, BN, .03); [f.rect(2.15 + i * .3, 2.2 + i * .3, .8, 2.05, (.16, .10, .07), .06) for i in range(9)]; [f.rect(a, a + .55, .85, 2.0, GLASS, .045) for a in (2.2, 2.8, 3.4, 4.0)]; k = F[1]; k.rect(k.L / 2 - .55, k.L / 2 + .55, .15, 2.35, BN, .04); k.rect(k.L / 2 - .15, k.L / 2 + .15, 1.1, 1.17, (.5, .45, .3), .06); k.rect(k.L / 2 - .55, k.L / 2 + .55, .15, .35, (.6, .6, .58), .05)
    f = F[2]; f.rect(.5, 1.7, 1.65, 2.2, BN, .03); f.rect(3.0, 3.75, .95, 2.3, BN, .03); f.rect(4.0, 6.0, 1.05, 2.3, BN, .03); [f.rect(4.08 + i * .64, 4.64 + i * .64, 1.13, 2.22, GLASS, .045) for i in range(3)]; f.rect(3.08, 3.67, 1.03, 2.22, GLASS, .045); f.rect(7.2, 10.2, .05, 2.45, (.018, .016, .015), .03); [f.rect(a, b_, .05, 2.4, (.10, .065, .045), .05) for a, b_ in ((7.2, 7.45), (9.6, 10.2))]; f.rect(11.4, 12.5, 1.05, 2.3, BN, .03); f.rect(11.48, 12.42, 1.13, 2.22, GLASS, .045); f.rect(13.4, 14.6, .05, 2.2, (.085, .055, .04), .03); f.box(2.3, 2.4, .1, 2.6, (.36, .38, .39), .12, 0)
    A_ = [(-107.6, 216.3), (-116.0, 213.65), (-114.5, 207.8), (-107.9, 209.9)]; G_ = [h.face(A_[i], A_[(i + 1) % 4]) for i in range(4)]; [g.rect(0, g.L, 0, 3.9, YL) for g in G_]; h.parts.append(Polygon(A_)); fladt(h, G_, 3.9, (.60, .52, .36)); g = G_[0]; g.rect(2.4, 7.6, .85, 2.5, BN, .03); [g.rect(2.5 + i * .72, 3.12 + i * .72, .95, 2.4, GLASS, .045) for i in range(7)]; g.box(2.3, 7.7, .1, .85, (.24, .15, .08), .1, 0); linjer(g, 2.3, 7.7, .1, .85, .1, (.15, .09, .05), .11); g.rect(3.8, 6.4, 2.95, 3.3, BN, .04); slut(h)
    # ---- no. 10: three storeys of red brick over a high basement; the picture side is symmetrical round the stairs
    h = ny('Vestergade 10'); BU = B(.33, .115, .075); q = Q((-130.0, 153.8), (-132.1, 169.7)); L = 16.04; f, r, b, l = mur(h, q, 0, L, 0, 10.4, 0, 10.3, BU); sadel(h, q, 0, L, 0, 10.4, 10.3, 4.0, TILE, 's', BU, .2); f.rect(0, L, 0, .2, SO, .04); f.box(-.05, L + .05, 10.15, 10.33, (.36, .39, .41), .2, 0); [f.box(x, x + .1, .1, 10.2, (.5, .52, .53), .13, 0) for x in (.1, L - .2)]
    for z in (2.15, 5.0, 7.85): vin(f, (2.85, 14.45), z, z + 1.3, 2.15, 2, 1, W, .09, SO); vin(f, (6.05, 11.2), z, z + 1.3, 1.15, 1, 1, W, .09, SO)
    vin(f, (2.85, 14.45), .3, .9, 2.1, 2, 1, W, .08); vin(f, (6.05, 11.2), .3, .9, 1.1, 1, 1, W, .08); vin(f, (8.65,), 3.7, 4.9, 1.1, 1, 1, W, .09, SO); vin(f, (8.65,), 6.5, 7.7, 1.1, 1, 1, W, .09, SO); f.rect(8.1, 9.2, .3, 2.35, (.13, .05, .025), .04); f.rect(8.35, 8.95, 1.2, 2.2, GLASS, .05); f.box(7.9, 9.4, 2.4, 2.5, SO, .45, 0); f.box(6.9, 7.95, .75, 2.05, (.42, .43, .42), .14, 0); [f.rect(6.95, 7.9, z, z + .02, (.25, .26, .26), .15) for z in (1.0, 1.25, 1.5, 1.75)]
    [kvist(h, f, x, 10.55, w_, 1.35, 1.6, W, (.55, .56, .56), -.25, n_) for x, w_, n_ in ((2.85, 2.3, 2), (6.05, 1.4, 1), (11.2, 1.4, 1), (14.4, 2.3, 2))]; r.window(5.2, 11.3, 12.4, .9, 2, 1, W); [vin(b, (2.5, 6, 10, 13.5), z, z + 1.3, 1.5, 2, 1) for z in (2.15, 5.0, 7.85)]; [haek(h, a, b_, 1.0, .9, s_) for a, b_, s_ in (((-128.9, 157.0), (-129.1, 159.5), 21), ((-129.8, 163.8), (-130.0, 165.4), 22), ((-130.6, 167.6), (-130.9, 169.2), 23))]; h.trees = [(-126.3, 152.4, 1.0), (-125.4, 143.0, .85), (-124.6, 131.0, .95)]; slut(h)
    # ---- no. 6: low plastered house over a high basement, stairs between two walls
    h = ny('Vestergade 6'); GP = (.55, .50, .43); q = Q((-132.4, 172.3), (-134.8, 191.9)); L = 19.75; f, r, b, l = mur(h, q, 0, L, 0, 12.1, 0, 4.15, GP); sadel(h, q, 0, L, 0, 12.1, 4.15, 5.0, (.135, .13, .12), 's', (.60, .59, .57), .35); f.box(0, L, 1.25, 1.33, (.50, .455, .39), .05, 0); f.rect(0, L, 0, 1.25, (.52, .475, .41), .03); f.box(-.3, L + .3, 4.0, 4.16, (.13, .14, .14), .42, 0)
    vin(f, (3.2, 5.7, 8.1, 13.2, 15.6, 18.0), 1.85, 3.6, 1.05, 2, 2, W, .09, (.24, .23, .21)); vin(f, (3.2, 5.7), .15, .65, 1.1, 2, 1, W, .07); [(f.poly([(x - .6, .1), (x + .6, .1)] + [(x + .6 * math.cos(math.pi * i / 8), .3 + .32 * math.sin(math.pi * i / 8)) for i in range(9)], (.08, .08, .08), .04), [f.rect(x + v_, x + v_ + .03, .1, .52, (.5, .5, .48), .05) for v_ in (-.4, -.2, 0, .2, .4)]) for x in (8.1, 13.2, 15.6, 18.0)]
    f.rect(9.9, 11.7, 1.0, 3.95, W, .04); f.rect(10.2, 11.4, 1.0, 3.6, (.035, .05, .095), .055); [f.rect(a, a + .4, z, z + .8, (.055, .075, .13), .065) for a in (10.33, 10.87) for z in (1.2, 2.2)]; f.rect(10.3, 11.3, 3.15, 3.5, GLASS, .065); trappe(h, f, 10.8, 1.4, 1.0, 5, (.36, .35, .33), .32)
    for a in (9.85, 11.5): f.box(a, a + .25, 0, .6, GP, 2.0, 0); f.poly([(a, .6), (a + .25, .6), (a + .25, .62), (a, .62)], GP, 2.0); [h.quad(p, GP) for p in ([f.p(a, .6, 2.0), f.p(a, .6, 0), f.p(a, 1.9, 0), f.p(a, 1.9, 0)], [f.p(a, .6, 0), f.p(a, .6, 2.0), f.p(a, 1.9, 0), f.p(a, 1.9, 0)], [f.p(a + .25, .6, 0), f.p(a + .25, .6, 2.0), f.p(a + .25, 1.9, 0), f.p(a + .25, 1.9, 0)], [f.p(a + .25, .6, 2.0), f.p(a + .25, .6, 0), f.p(a + .25, 1.9, 0), f.p(a + .25, 1.9, 0)])]; h.slope([f.p(a, .6, 2.0), f.p(a + .25, .6, 2.0), f.p(a + .25, 1.9, 0), f.p(a, 1.9, 0)], GP)
    k_ = 5.0 / 6.05
    for x in (8.4, 9.4, 11.2, 13.6, 15.4): t0, t1 = 2.1, 3.0; h.slope([f.p(x, 4.2 + k_ * t0, -t0), f.p(x + .7, 4.2 + k_ * t0, -t0), f.p(x + .7, 4.2 + k_ * t1, -t1), f.p(x, 4.2 + k_ * t1, -t1)], (.50, .51, .51)); h.slope([f.p(x + .08, 4.24 + k_ * (t0 + .1), -t0 - .1), f.p(x + .62, 4.24 + k_ * (t0 + .1), -t0 - .1), f.p(x + .62, 4.24 + k_ * (t1 - .1), -t1 + .1), f.p(x + .08, 4.24 + k_ * (t1 - .1), -t1 + .1)], (.06, .075, .095))
    h.block([q(9.4, 5.3), q(10.4, 5.3), q(10.4, 6.0), q(9.4, 6.0)], 8.2, 9.9, BR); [vin(g, (4.5, 7.6), 5.0, 6.2, .9, 2, 2) for g in (l, r)]; [vin(g, (4.0,), 1.9, 3.1, .9, 2, 2) for g in (l, r)]
    import random; R_ = random.Random(9)
    for i in range(30): s_ = .8 + i * .63; o = 3.6 + R_.uniform(-.2, .2); e_ = R_.uniform(.12, .22); p = f.p(s_, 0, o); (9.8 < s_ < 11.9) or h.block([(p[0] - e_, p[1] - e_ * .8), (p[0] + e_ * .9, p[1] - e_), (p[0] + e_, p[1] + e_ * .8), (p[0] - e_ * .8, p[1] + e_)], 0, e_ * 1.3, (lambda k_: tuple(v * k_ for v in (.36, .33, .30)))(R_.uniform(.7, 1.15)))
    haek(h, (-133.9, 194.0), (-146.5, 193.0), .9, 1.7, 24); h.trees = [(*f.p(5.0, 0, 2.7)[:2], .55), (-133.5, 205.0, .9)]; slut(h)
    return H

def slotsbryggen():
    """Slotsbryggen: the cinema, the zinc houses along the canal with Fund Bar, Rosmarino and Cafe 3kanten, the pharmacy, the castle ruin and the quays.
    Street View by Google, September 2025 (car park, Slotsgade and the pharmacy) and panoramas by Rune Jensen from August 2018 (the quay), checked against the 2025 pictures; aerial picture on Google Maps.
    Guessed: the backs, the order of the balconies east of Fund Bar, and the shop units there, which are shown without names"""
    H = []; ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = _hjaelp(H); W, BL_, DG = (.72, .72, .70), (.03, .03, .032), (.12, .125, .135)
    ZN, ZD, ALU, CON, REDW = (.082, .087, .097), (.050, .051, .054), (.46, .48, .50), (.36, .355, .34), (.092, .030, .018)
    def linjev(f, x0, x1, z0, z1, step, c, o=.014, b=.02): [f.rect(x0, x1, z0 + i * step, z0 + i * step + b, c, o) for i in range(1, int((z1 - z0) / step) + 1) if z0 + i * step + b < z1]          # level seams
    def glas(f, x0, x1, z0, z1, n, fr=ALU, m=0):                         # large panes in a thin metal frame
        f.rect(x0, x1, z0, z1, fr, .035); w = (x1 - x0) / n
        for i in range(n):
            for a, b in (((z0, z1),) if not m else ((z0, m), (m, z1))): f.rect(x0 + i * w + .06, x0 + (i + 1) * w - .06, a + .06, b - .06, GLASS, .05)
    def balkon(f, x0, x1, z, d=1.45, c=(.30, .32, .34)):
        f.box(x0, x1, z - .22, z, (.27, .27, .265), d, 0); h = f.h if hasattr(f, 'h') else None
        for zz in (.35, .65, 1.0): f.box(x0, x1, z + zz, z + zz + .04, c, d, d - .04); [f.box(a, a + .04, z + zz, z + zz + .04, c, d, 0) for a in (x0, x1 - .04)]
        n = max(2, int((x1 - x0) / 1.4)); [f.box(x0 + (x1 - x0 - .05) * i / n, x0 + (x1 - x0 - .05) * i / n + .05, z, z + 1.04, c, d, d - .05) for i in range(n + 1)]
    def under(h, f, x0, x1, z, d, c): p = [f.p(x0, z, 0), f.p(x1, z, 0), f.p(x1, z, d), f.p(x0, z, d)]; h.quad(p, c); h.quad(p[::-1], c)
    def etage(f, x0, x1, zs, seed, rust=True, alt=True, fh=3.3):          # the flats: wide glass, balconies in stepped rows, red-brown wooden niches
        import random; R_ = random.Random(seed)
        for k, z in enumerate(zs):
            x = x0 + .5 + (k * 1.9) % 3.1
            while x < x1 - 2.6:
                w = min(R_.choice((3.0, 3.6, 4.4)), x1 - x - .5); glas(f, x, x + w, z + .1, z + 2.45, 2 if w < 3.5 else 3)
                if alt and R_.random() < .8: balkon(f, x + R_.choice((-.35, .3)), x + w + .25, z + .02)
                x += w
                if rust and R_.random() < .55 and x < x1 - 1.9: f.rect(x + .05, x + 1.25, z + .1, z + 2.45, REDW, .03); linjev(f, x + .05, x + 1.25, z + .1, z + 2.45, .16, (.055, .018, .011), .036); x += 1.3
                x += R_.choice((.7, 1.2))
                if x < x1 - 2.2: glas(f, x, x + .95, z + (.1 if R_.random() < .5 else 1.0), z + 2.45, 1); x += .95 + R_.choice((.6, 1.0, 1.4))
    def zink(F, z0, z1, c=ZN): [linjev(f, 0, f.L, z0, z1, .55, tuple(v * .6 for v in c)) for f in F]
    def butik(h, f, x0, x1, k='neutral', door=.5, top=2.6, zt=3.45): shop(h, f, x0, x1, k, None, ALU, .22, top, door); glas(f, x0, x1, top + .1, zt, max(1, round((x1 - x0) / 1.7)))
    def bord(h, f, x, o, w=.8, l=2.2, c=(.035, .035, .035)):              # long table out from the wall with chairs on both sides
        blk = lambda a, b, o0, o1, z0, z1, c_: h.block([f.p(a, 0, o0)[:2], f.p(a, 0, o1)[:2], f.p(b, 0, o1)[:2], f.p(b, 0, o0)[:2]][::-1], z0, z1, c_)
        blk(x - w / 2, x + w / 2, o, o + l, .70, .75, c); [blk(x + a, x + a + .06, u, u + .06, 0, .7, c) for a in (-w / 2, w / 2 - .06) for u in (o, o + l - .06)]
        for i in range(int(l / .7)):
            for s_ in (-1, 1): a = x + s_ * (w / 2 + .3); u = o + .2 + i * .72; blk(a - .21, a + .21, u, u + .42, .40, .45, (.05, .045, .04)); blk(a + s_ * .19 - .02, a + s_ * .19 + .02, u, u + .42, .45, .85, (.05, .045, .04)); [blk(a + p - .015, a + p + .015, u + q_, u + q_ + .03, 0, .4, (.05, .045, .04)) for p in (-.18, .18) for q_ in (.02, .36)]
    def parasol(h, x, y, z=2.6, r=1.7, c=(.03, .03, .032), lukket=False):
        h.block([(x - .03, y - .03), (x + .03, y - .03), (x + .03, y + .03), (x - .03, y + .03)], 0, z + .5, (.4, .4, .4)); R = [(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)]
        for i in range(4): a, b = R[i], R[(i + 1) % 4]; p = [(*a, z), (*b, z), (x, y, z + .7), (x, y, z + .7)]; h.quad(p, c); h.quad([p[1], p[0], p[3], p[2]], c)
    # ---- the long zinc house on the north quay
    h = ny('Slotsbryggen 10-22'); q = Q((-198.2, 527.1), (-86.4, 469.5)); D1, D2 = 13.6, 9.6
    G1 = mur(h, q, 0, 25.5, 0, D1, 0, 3.8, ZN); G2 = mur(h, q, 29.9, 95.5, 0, D1, 0, 3.8, ZN); G3 = mur(h, q, 95.5, 123.2, 0, D2, 0, 3.8, ZN); f = h.face(q(0, 0), q(125.77, 0)); bag = h.face(q(95.5, D1), q(0, D1)); p = [q(25.5, 0), q(29.9, 0), q(29.9, D1), q(25.5, D1)]; [h.quad([(*u, 3.4) for u in v], (.42, .42, .41)) for v in (p, p[::-1])]; [y.rect(a, b, 3.4, 3.8, ZN) for y, a, b in ((f, 25.5, 29.9), (bag, 95.5 - 29.9, 95.5 - 25.5))]
    p = [q(123.2, 0), q(125.77, 0), q(125.77, D2), q(123.2, D2)]; [h.quad([(*u, 3.75) for u in v], (.24, .15, .08)) for v in (p, p[::-1])]; c = q(125.2, .6); h.block([(c[0] + .22 * math.cos(math.pi * i / 6), c[1] + .22 * math.sin(math.pi * i / 6)) for i in range(12)], 0, 3.75, CON)
    for a, b, d, top, n in ((0, 40.5, D1, 17.5, 4), (40.5, 50.6, D1, 16.0, 3), (50.6, 73, D1, 14.4, 3), (73, 95.5, D1, 14.0, 3), (95.5, 125.77, D2, 10.7, 2)):
        F = mur(h, q, a, b, 0, d, 3.75, top, ZN); zink(F, 3.75, top); fladt(h, F, top, (.20, .21, .225), (.16, .165, .17)); zs = [4.15 + 3.3 * i for i in range(n)]; etage(F[0], .3, b - a, zs, int(a) + 3); etage(F[2], .3, b - a, zs, int(a) + 40, False, a < 90)
        if a == 0: etage(F[3], .6, d - .5, zs, 77); glas(F[3], 1, 5, .2, 3.4, 2, m=2.6)
        if a == 40.5: P_ = mur(h, q, a + .3, b - .3, 1.8, d - 2, top, top + 1.4, ZN); fladt(h, P_, top + 1.4)
    for a, b, z in ((56, 62, 14.4), (66, 72, 14.4), (79, 85, 14.0), (90, 95.4, 14.0), (99.5, 105, 10.7), (112, 118.5, 10.7)): P_ = mur(h, q, a, b, 2.2, 7.5, z, z + 1.9, (.085, .088, .094)); fladt(h, P_, z + 1.9); glas(P_[0], .5, b - a - .5, z + .5, z + 1.6, 3)
    for a, b, k, dr in ((.8, 8.9, 'neutral', .3), (11.2, 25.2, 'neutral', .55), (40.2, 48.4, 'neutral', .35), (51.7, 60, 'neutral', .4), (62, 71.5, 'neutral', .6), (74, 83, 'neutral', .4), (85, 94.5, 'neutral', .5), (98, 107, 'neutral', .4), (109, 120.5, 'neutral', .6)): butik(h, f, a, b, k, dr)
    butik(h, f, 32.1, 39.9, 'bar', .5); f.box(35.0, 37.0, 2.5, 3.5, (.17, .115, .075), .16, 0); linjev(f, 35.0, 37.0, 2.5, 3.5, .2, (.09, .06, .04), .165); f.rect(35.0, 37.0, 3.32, 3.5, (.02, .30, .27), .17); f.label(36.0, 3.0, 1.5, .52, .19, 'FUND', '#17c3b2'); f.label(36.0, 2.62, .9, .15, .19, 'FUND BAR', '#17110c')
    for x in (33.2, 38.6, 41.6): bord(h, f, x, 1.3, .7, 1.4, (.16, .11, .07))
    for x in (0, 9.9, 30.9, 49.9, 60.9, 72.7, 84, 96.7, 108): f.box(x + .1, x + .3, 2.1, 2.3, (.5, .5, .5), .12, 0)
    g = h.face(q(125.77, 0), q(125.77, D2)); g2 = h.face(q(123.2, 0), q(123.2, D2)); glas(g2, .2, 6.4, .25, 3.6, 3, m=1.5); g2.label(1.3, 2.9, 1.1, .5, .08, 'EDC', '#f3a81c')
    for z in (4.5, 7.7): glas(g, .35, 6.2, z + .15, z + 1.95, 4); [g.rect(a, b, z + .2, z + 1.9, (.09, .085, .085), .06) for a, b in ((1.85, 3.2), (4.8, 6.1)) if z < 5]; glas(g, 6.3, 7.3, z - .75, z + 1.95, 1)
    g.box(7.75, 9.5, .1, 10.6, (.30, .32, .335), .12, 0); linjer(g, 7.75, 9.5, .1, 10.6, .12, (.19, .20, .215), .125, .035); f.label(125.2, 4.0, .01, .01, .1, '.', '#445566'); g.box(.15, 1.55, 3.95, 4.2, (.03, .12, .42), .06, 0); g.label(.85, 4.07, 1.2, .16, .08, 'Slotsgade', '#ffffff'); P_ = slut(h, ('Fund Bar', 'mad', 'bar', f.p(36, 0, 2)[:2]), ('EDC', 'service', 'office', g2.p(3, 0, 2.6)[:2]))
    # ---- Cafe 3kanten and Rosmarino in the dark house at the harbour mouth
    h = ny('Slotsbryggen 24'); R = [(-293.4, 554.5), (-246.8, 530.4), (-240.6, 542.3), (-277.3, 561.2)]; F = [h.face(R[i], R[(i + 1) % 4]) for i in range(4)]; [y.rect(0, y.L, 0, 16.6, ZD) for y in F]; zink(F, .3, 16.5, ZD); h.parts.append(Polygon(R)); fladt(h, F, 16.6, (.09, .092, .098)); zs = [4.1 + 3.15 * i for i in range(4)]; f = F[0]
    for i, y in enumerate(F): etage(y, .4, y.L, zs, 11 + i, True, i != 1)
    P_ = [h.face(*u) for u in zip([q_ for q_ in ((-279, 551), (-262, 542.2), (-259.5, 547), (-276.5, 555.8))], [(-262, 542.2), (-259.5, 547), (-276.5, 555.8), (-279, 551)])]; [y.rect(0, y.L, 16.6, 18.4, ZD) for y in P_]; fladt(h, P_, 18.4)
    butik(h, f, 1.0, 5.4, 'restaurant', None); butik(h, f, 7.2, 17.6, 'restaurant', .5); f.rect(19.3, 30.2, .1, 3.7, REDW, .03); linjev(f, 19.3, 30.2, .1, 3.7, .13, (.055, .018, .011), .036); shop(h, f, 20.2, 28.8, 'restaurant', None, W, .15, 2.55, .62); glas(f, 24.2, 27.4, 2.7, 3.45, 1, W); f.label(22.4, 2.05, 1.5, .24, .14, 'INDGANG', '#ffffff'); butik(h, f, 33.2, 35.2, 'restaurant', None)
    f.rect(35.6, 40.2, .1, 3.5, REDW, .03); shop(h, f, 35.7, 38.3, 'restaurant', None, W, .15, 2.6, .8); f.box(35.6, 40.2, 2.75, 3.5, (.72, .72, .71), .07, 0); f.label(37.9, 3.12, 3.6, .5, .09, 'Café 3kanten', '#2a2624'); butik(h, f, 42.2, 48.4, 'restaurant', .62, 2.7); f.rect(42.8, 45.0, 1.82, 2.75, (.035, .034, .032), .13); f.label(43.9, 2.05, 1.9, .3, .16, 'ROSMARINO', '#f4f4f0'); _ring(f, 43.9, 2.5, .17, (.75, .76, .74), .15); butik(h, f, 49.8, 52.1, 'restaurant', None)
    [f.box(x, x + .22, 2.0, 2.2, (.5, .5, .5), .12, 0) for x in (6.2, 18.4, 31.6, 41.1, 49.0)]; [bord(h, f, x, 1.2) for x in (31.9, 34.4, 41.0, 43.0, 45.2, 49.4, 51.2)]; [bord(h, f, x, 1.6, .7, 1.5) for x in (3.4, 9.5, 12.0, 14.6)]; g = F[3]; butik(h, g, 1.0, 8.0, 'restaurant', .5); butik(h, g, 9.2, 16.4, 'restaurant', None); [parasol(h, *u) for u in ((-290.6, 561.8), (-286.6, 563.3), (-294.6, 560.2))]
    for a, b in (((-298.4, 559.8), (-292.0, 566.2)),): y = h.face(a, b); [railing(h, a, b, 0, 1.2, (.45, .47, .48), 1.2)]; [y.rect(0, y.L, .15, 1.05, GLASS, .0)]
    slut(h, ('Café 3Kanten', 'mad', 'restaurant', f.p(38, 0, 3)[:2]), ('Rosmarino', 'mad', 'restaurant', f.p(46.2, 0, 3)[:2]))
    # ---- the cinema and Go2 Fitness: concrete below, grey weathered boards above
    h = ny('Slotsbryggen 5-9, biografen'); q = Q((-173.0, 475.2), (-189.8, 442.5)); LW, LN = 36.76, 51.0; BO, B2, PI, CO = (.40, .355, .325), (.52, .50, .47), (.125, .14, .155), (.40, .39, .37); T_, M, E = 8.8, 6.0, 3.35
    w, s, e, n = F = mur(h, q, 0, LW, 0, LN, 0, T_, CO); fladt(h, F, T_, (.20, .215, .23), (.15, .15, .155)); bw = LW / 5; cw = LN / 7
    w.rect(0, LW, E, T_, BO, .02); linjev(w, 0, LW, E, T_, .16, (.27, .24, .22), .03); w.box(0, LW, M - .06, M + .04, (.20, .17, .15), .09, 0); w.rect(0, LW, 0, E, PI, .03)
    for i in range(6): x = min(max(0, i * bw - .2), LW - .4); w.box(x, x + .4, 0, T_, PI, .06, 0); w.box(x - .05, x + .5, 0, E, (.30, .31, .32), .08, 0)
    for i in range(5):
        a, b = i * bw + .5, (i + 1) * bw - .3; m = (a + b) / 2
        if i: glas(w, m - 1.15, m + 1.15, M + .5, M + 1.85, 2, PI)
        for x0, x1, k in (((a, b, 5),) if i != 3 else ((a, a + 3.4, 2), (a + 3.4, b, 2))): glas(w, x0, x1, 2.55, E - .05, k, PI); glas(w, x0, x1, .15, 2.55, k, PI)
        if i in (2, 3, 4): x = a + (2.0 if i == 2 else 1.0 if i == 3 else 4.6); [w.rect(x + (j % 3) * .52, x + (j % 3) * .52 + .42, .35 + j * .1, .39 + j * .1, (.50, .51, .51), .075) for j in range(20)]; w.label(x + .8, 2.95, 1.3, .36, .1, 'Go2', '#ffffff')
    w.label(3 * bw + 5.2, 2.95, 2.4, .26, .1, 'Velkommen til Go2', '#ffffff'); w.rect(3 * bw + 4.3, 3 * bw + 6.3, .1, 2.5, (.55, .56, .57), .07); [w.rect(3 * bw + u, 3 * bw + u + .88, .22, 2.4, GLASS, .085) for u in (4.38, 5.34)]; w.rect(bw + .6, bw + 5.0, .1, E - .1, (.42, .44, .45), .06); w.rect(bw + 5.3, bw + 6.5, .1, 2.5, (.085, .09, .1), .07); w.rect(bw + 1.0, bw + 2.8, .1, 2.45, PI, .07); [w.rect(bw + u, bw + u + .75, .25, 2.35, GLASS, .085) for u in (1.1, 1.95)]
    glas(w, .4, 5.6, M - 1.2, T_ - .5, 4, PI); x0, x1 = 2 * bw + .3, 2 * bw + 6.6; w.box(x0, x1, 0, .32, CON, 2.1, 1.75); [w.box(x, x + .05, 0, 1.15, PI, 2.0, 1.95) for x in (x0, x0 + 1.55, x0 + 3.1, x0 + 4.65, x1 - .06)]; [w.box(x0, x1, z, z + .045, PI, 2.0, 1.95) for z in (.55, 1.1)]; h.parts.append(Polygon([w.p(x0, 0, 0)[:2], w.p(x1, 0, 0)[:2], w.p(x1, 0, 2.1)[:2], w.p(x0, 0, 2.1)[:2]]))
    # balcony round the north-western corner
    A = [q(-2.4, -3.0), q(6.6, -3.0), q(6.6, 0), q(0, 0), q(0, 8.0), q(-2.4, 8.0)]
    for z0, z1, c in ((4.35, 4.8, PI),): [h.face(A[i], A[(i + 1) % 6]).rect(0, h.face(A[i], A[(i + 1) % 6]).L, z0, z1, c) for i in range(6)]
    for u in ([q(-2.4, -3.0), q(6.6, -3.0), q(6.6, 0), q(-2.4, 0)], [q(-2.4, 0), q(0, 0), q(0, 8), q(-2.4, 8)]): [h.quad([(*v, z) for v in o_], (.24, .25, .26)) for z in (4.35, 4.8) for o_ in (u, u[::-1])]
    for a, b in ((A[5], A[0]), (A[0], A[1]), (A[1], A[2])):
        for y in (h.face(a, b), h.face(b, a)): [y.rect(0, y.L, 4.8 + z, 4.83 + z, (.10, .13, .17), .01) for z in (.2, .4, .6, .8)]; y.rect(0, y.L, 5.8, 5.87, (.10, .13, .17), .01); [y.rect(i * y.L / 5 - .03, i * y.L / 5 + .03, 4.8, 5.85, (.10, .13, .17), .02) for i in range(6)]
    # canal side: seen from the water the glass foyer is to the left
    n.rect(2 * cw, LN, 5.6, T_, (.17, .15, .135), .02); linjev(n, 2 * cw, LN, 5.6, T_, .16, (.10, .09, .08), .03); [n.box(max(0, i * cw - .2), min(LN, i * cw + .2), 0, T_, PI, .07, 0) for i in range(8)]; n.box(0, LN, T_ - .5, T_, PI, .08, 0)
    for i in (0, 1): [glas(n, i * cw + .25, (i + 1) * cw - .25, a, b, 5, PI) for a, b in ((.1, 2.9), (2.9, 6.0), (6.0, 8.25))]
    glas(n, 2 * cw + .4, 2 * cw + 3.8, 4.9, 8.2, 3, PI); glas(n, 2 * cw + 3.8, 3 * cw - .3, 6.6, 8.2, 2, PI); n.rect(4 * cw + 2, 4 * cw + 3.1, .1, 2.3, DG, .05); n.rect(4 * cw + 5, 4 * cw + 6, .1, 2.3, BL_, .05); n.rect(5 * cw, LN, E, 5.6, (.17, .15, .135), .02); [glas(n, i * cw + .3, (i + 1) * cw - .3, a, b, 5, PI) for i in (5, 6) for a, b in ((.15, 2.4), (2.4, E))]; glas(n, 5 * cw + 1.6, 5 * cw + 3.8, 6.5, 7.8, 2, PI); glas(n, 6 * cw + .4, LN - .3, 4.9, 8.0, 5, PI); [n.rect(2 * cw + a, 2 * cw + a + .5, z, z + .35, (.22, .22, .21), .03) for a, z in ((3, 4.2), (3.6, 1.6), (9.6, 1.4), (11, 2.6))]
    # towards the ruin: white-grey boards over concrete, glass entrance nearest the canal
    e.rect(0, 4 * bw, 5.7, T_, B2, .02); linjev(e, 0, 4 * bw, 5.7, T_, .2, (.40, .385, .36), .028); [e.box(max(0, i * bw - .12), i * bw + .12, 0, T_, (.27, .275, .28), .04, 0) for i in range(5)]; e.box(4 * bw, LW, 0, T_, PI, .05, 0); a, b = 4 * bw + .35, LW - .6; glas(e, a, b, 7.0, 8.25, 3, PI); e.rect(a, b, 3.1, 6.9, (.105, .108, .115), .07); [e.rect(a, b, z, z + .03, (.06, .062, .068), .08) for z in (4.3, 5.6)]; [e.rect(x, x + .04, 3.1, 6.9, (.06, .062, .068), .08) for x in (a + 3.2,)]; glas(e, a, a + 1.0, .1, 3.0, 1, PI); glas(e, a + 3.4, b, .1, 3.0, 2, PI); e.rect(a + 1.1, a + 3.3, .1, 2.6, (.55, .56, .57), .07); [e.rect(a + u, a + u + .95, .2, 2.5, GLASS, .085) for u in (1.2, 2.25)]
    e.label((a + b) / 2, 5.0, 4.2, .5, .1, 'NORDISK FILM', '#e9ebee'); e.label((a + b) / 2, 4.55, 2.6, .3, .1, 'BIOGRAFER', '#e9ebee'); n.label(cw / 2, 5.0, 4.2, .5, .1, 'NORDISK FILM', '#e9ebee'); n.label(cw / 2, 4.55, 2.6, .3, .1, 'BIOGRAFER', '#e9ebee')        # in place of the polar bear logo
    e.rect(2 * bw + 1.8, 2 * bw + 2.9, 7.2, 7.9, (.10, .10, .09), .04); e.box(3 * bw + 1.9, 4 * bw - .7, 1.0, 1.95, (.62, .63, .64), .07, 0); [e.rect(3 * bw + 2.0 + i * 1.15, 3 * bw + 2.95 + i * 1.15, 1.1, 1.85, c, .08) for i, c in enumerate(((.42, .05, .06), (.35, .42, .48), (.45, .43, .40), (.28, .33, .42)))]
    pl = [(1.2, 2.3), (1.0, 2.9), (1.5, 3.3), (1.3, 3.9), (2.0, 4.7), (2.6, 4.6), (4.6, 5.3), (4.7, 5.0), (5.0, 5.0), (5.0, 4.0), (4.5, 3.6), (4.6, 3.1), (4.0, 2.6), (3.6, 2.0), (3.1, 1.6), (2.4, 2.4), (1.8, 2.0), (1.2, 2.3)]; X = 3 * bw + 1.4                            # the ground plan of the castle drawn on the wall
    for (a0, z0), (a1, z1) in zip(pl, pl[1:]): l = math.hypot(a1 - a0, z1 - z0); u, v = -(z1 - z0) / l * .04, (a1 - a0) / l * .04; p = [(X + a0 - u, z0 - v), (X + a1 - u, z1 - v), (X + a1 + u, z1 + v), (X + a0 + u, z0 + v)]; e.poly(p if (p[1][0] - p[0][0]) * (p[2][1] - p[1][1]) - (p[1][1] - p[0][1]) * (p[2][0] - p[1][0]) > 0 else p[::-1], (.38, .07, .04), .03)
    e.poly([(X + 5.0 + .2 * math.cos(math.pi * i / 6), 4.0 + .2 * math.sin(math.pi * i / 6)) for i in range(12)], (.50, .07, .04), .035)
    # car park side with the low white annexe
    s.rect(0, LN, 5.7, T_, (.33, .30, .27), .02); linjev(s, 0, LN, 5.7, T_, .16, (.22, .20, .18), .03); [s.box(max(0, i * cw - .15), min(LN, i * cw + .15), 0, T_, PI, .05, 0) for i in range(8)]; glas(s, .4, cw - .3, .15, 2.6, 4, PI); glas(s, .4, cw - .3, 2.6, 3.4, 4, PI); s.label(3.6, 4.7, 3.6, .9, .06, 'Go2 Fitness', '#2c2a28'); glas(s, 2.4, 4.7, 6.5, 7.8, 2, PI); glas(s, 11.5, 13.8, 6.5, 7.8, 2, PI); vin(s, (30, 33, 36, 39, 42, 45), .6, 2.0, 1.8, 2, 1, PI)
    V = Q((-184.1, 433.9), (-168.9, 426.2)); A = mur(h, V, 0, 17.0, 0, 5.2, 0, 5.4, (.50, .51, .51)); fladt(h, A, 5.4, (.42, .43, .44)); [(linjer(y, 0, y.L, .1, 5.3, 2.1, (.36, .37, .38), .015, .03), linjev(y, 0, y.L, 0, 5.3, 1.3, (.38, .39, .40), .015, .025)) for y in A]; A[0].rect(12.6, 14.0, .1, 2.4, DG, .05); A[0].box(11.8, 16.6, 2.6, 2.75, (.4, .41, .42), 1.5, 0); c = q(14, 20); h.block([(c[0] - .4, c[1] - .4), (c[0] + .4, c[1] - .4), (c[0] + .4, c[1] + .4), (c[0] - .4, c[1] + .4)], T_, 10.4, (.4, .41, .42)); c = q(9, 14); h.block([q(8, 12), q(12, 12), q(12, 17), q(8, 17)], T_, 9.9, (.36, .37, .38))
    for x, o in ((LW - 3.0, 4.6), (LW - 6.3, 5.4)): parasol(h, *e.p(x, 0, o)[:2], 2.1, .42)
    [bord(h, e, x, o, .7, 1.4, (.10, .10, .10)) for x, o in ((LW - 2.0, 2.6), (LW - 4.4, 3.6), (LW - 7.0, 2.4))]; k = [e.p(LW - 1.2, 0, 6.6)[:2], e.p(LW - 8.2, 0, 7.4)[:2]]; bar(h, (k[0][0], k[0][1]), (k[0][0] + 2.6 * (k[1][0] - k[0][0]) / 7, k[0][1] + 2.6 * (k[1][1] - k[0][1]) / 7), .5, .5, (.16, .12, .09), (.08, .13, .04))
    slut(h, ('Nordisk Film Biografer', 'kultur', 'cinema', e.p(LW - 5, 0, 2.2)[:2]), ('Go2 Fitness', 'service', 'fitness', w.p(3 * bw + 5.2, 0, 2)[:2]))
    # ---- Fars Hat: the last tower stump of Nykoebing castle on its mound inside a spiral of rusty steel
    h = ny('Fars Hat'); import random; R_ = random.Random(5); C_ = (-125.7, 432.5); N_ = 32; hgt = lambda t: .25 + 2.2 * ((1 + math.cos(t - math.radians(235))) / 2) ** 1.2; P = [(C_[0] + 5.9 * math.cos(2 * math.pi * i / N_), C_[1] + 5.9 * math.sin(2 * math.pi * i / N_), hgt(2 * math.pi * i / N_)) for i in range(N_)]; RU = (.095, .036, .020); GR = (.085, .13, .035)
    for i in range(N_):
        a, b = P[i], P[(i + 1) % N_]; h.quad([(a[0], a[1], 0), (b[0], b[1], 0), b, a], RU); h.quad([(b[0], b[1], b[2] - .5), (a[0], a[1], a[2] - .5), a, b], RU); i0, i1 = [(C_[0] + .55 * (u[0] - C_[0]), C_[1] + .55 * (u[1] - C_[1]), .35 * u[2] + 1.25) for u in (a, b)]; h.quad([(a[0], a[1], a[2] - .12), (b[0], b[1], b[2] - .12), i1, i0], GR); h.quad([i0, i1, (*C_, 2.2), (*C_, 2.2)], GR)
    h.parts.append(Polygon([u[:2] for u in P])); c = (-126.5, 431.8); ux = (math.cos(math.radians(25)), math.sin(math.radians(25)))
    for i in range(420):                                                    # rubble core: field stones and brick
        a, o = R_.uniform(-2.7, 2.7), R_.uniform(-1.25, 1.25); top = 4.6 - .22 * abs(a) ** 1.6 - .3 * abs(o); z = R_.uniform(1.4, max(1.6, top - .3)); r = R_.uniform(.13, .27); x, y = c[0] + a * ux[0] - o * ux[1], c[1] + a * ux[1] + o * ux[0]; k = R_.uniform(.65, 1.2); t = R_.uniform(0, 1.5); col = (.27, .10, .065) if R_.random() < .14 else (.25, .235, .21); h.block([(x + r * R_.uniform(.8, 1.2) * math.cos(t + j * math.pi / 2), y + r * R_.uniform(.8, 1.2) * math.sin(t + j * math.pi / 2)) for j in range(4)], z - .22, z + r * .75, tuple(v * k for v in col))
    for x, y, r, z in ((-122.6, 433.4, .75, 2.6), (-122.0, 432.3, .5, 2.2), (-129.8, 430.2, .5, 2.6)):                                                                                # shrubs of loose leaves
        for _ in range(420): t, p_, k = R_.uniform(0, 6.28), R_.uniform(0, 1.5), R_.uniform(.7, 1.6); a = (x + r * math.cos(t) * math.cos(p_), y + r * math.sin(t) * math.cos(p_), 1.5 + (z - 1.5) * math.sin(p_)); o = [R_.uniform(-.13, .13) for _ in range(9)]; Q_ = [(a[0] + o[0], a[1] + o[1], a[2] + o[2]), (a[0] + o[3], a[1] + o[4], a[2] + o[5]), (a[0] + o[6], a[1] + o[7], a[2] + o[8])]; Q_.append(Q_[2]); h.quad(Q_, (.05 * k, .09 * k, .025 * k)); h.quad([Q_[1], Q_[0], Q_[2], Q_[2]], (.05 * k, .09 * k, .025 * k))
    c = (-114.6, 437.2); h.block([(c[0] - .07, c[1] - .07), (c[0] + .07, c[1] - .07), (c[0] + .07, c[1] + .07), (c[0] - .07, c[1] + .07)], 0, 8.4, (.13, .032, .022)); m = [(-93.3, 424.9), (-92.2, 425.3), (-92.35, 425.65), (-93.45, 425.25)]; h.block(m, 0, 2.5, (.34, .055, .04)); [h.face(a, b).rect(.12, 1.05, .35, 2.1, (.20, .195, .19), .02) for a, b in ((m[0], m[1]), (m[2], m[3]))]; h.parts += [Polygon(m), Point(c).buffer(.12)]; slut(h, ('Nykøbing Slotsruin (Fars Hat)', 'kultur', 'ruins', (-118.0, 431.0)))
    # ---- the pharmacy and the clinic: red brick with a zinc storey, rounded at the corner
    h = ny('Slotsbryggen 1, apoteket'); BR = B(.29, .098, .056); ZK = (.33, .36, .38); GA = (.36, .39, .41); R = [(-46.6, 440.8), (-72.9, 439.0), (-76.4, 437.3), (-78.1, 435.2), (-79.0, 431.8), (-79.35, 412.4), (-69.9, 412.1), (-69.3, 429.5), (-45.9, 431.0)]; F = [h.face(R[i], R[(i + 1) % 9]) for i in range(9)]; h.parts.append(Polygon(R))
    for y in F: y.rect(0, y.L, 0, 8.6, BR); y.rect(0, y.L, 8.6, 11.3, ZK, .02); linjev(y, 0, y.L, 8.6, 11.3, .3, (.25, .275, .29), .028); y.box(-.05, y.L + .05, 11.2, 11.42, (.16, .17, .18), .2, 0); y.rect(0, y.L, 0, .55, (.035, .037, .045), .03)
    h.lid(R, 11.4, DG, True)
    def bk(f, x, z, w_=2.6, d=1.25): f.box(x - w_ / 2, x + w_ / 2, z - .12, z, (.34, .35, .36), d, 0); f.box(x - w_ / 2, x + w_ / 2, z, z + 1.0, GA, d, d - .04); [f.box(a, a + .04, z, z + 1.0, GA, d, 0) for a in (x - w_ / 2, x + w_ / 2 - .04)]
    f = F[0]
    for z in (3.95, 6.45, 9.1): vin(f, (3.2, 6.2, 9.2, 12.0, 14.4, 21.8, 24.4), z + .1, z + 1.35, 1.35, 1, 1, W); vin(f, (17.0, 19.2), z - .35, z + 1.4, 1.3, 2, 1, W); bk(f, 18.1, z - .4, 4.4); vin(f, (.9,), z - .35, z + 1.4, 1.2, 2, 1, W); bk(f, 1.3, z - .4, 2.6)
    shop(h, f, 1.4, 7.0, 'apotek', None, W, .55, 2.85, None); f.rect(7.6, 8.9, .1, 2.5, (.20, .10, .045), .05); [f.rect(a, a + .45, .3, 2.3, GLASS, .06) for a in (7.7, 8.33)]; f.label(9.25, 1.9, .2, .2, .05, '1', '#e8e4da'); shop(h, f, 9.5, 19.9, 'apotek', None, W, .55, 2.85, .98); f.rect(9.75, 13.2, .75, 2.7, (.60, .63, .64), .12); f.label(11.3, 1.7, 1.0, 1.2, .14, '§', '#33474d'); f.label(12.0, 3.22, 3.0, .5, .1, 'apotek', '#f3dfb2'); f.rect(20.9, 21.9, .1, 2.4, (.20, .085, .035), .05); f.rect(21.05, 21.75, .4, 2.2, GLASS, .06); shop(h, f, 23.2, 26.0, 'apotek', None, W, .55, 2.7, None)
    for i in (1, 2, 3): [F[i].window(F[i].L / 2, z + .1, z + 1.35, 1.25, 1, 1, W) for z in (3.95, 6.45, 9.1)]; shop(h, F[i], .3, F[i].L - .3, 'neutral', None, W, .55, 2.7, None)
    f = F[4]
    for z in (3.95, 6.45, 9.1): vin(f, (3.6, 6.0, 8.6, 11.2, 17.6), z + .1, z + 1.35, 1.25, 1, 1, W); vin(f, (1.8, 14.4), z - .35, z + 1.4, 1.6, 2, 1, W); bk(f, 1.9, z - .4, 2.8); bk(f, 14.4, z - .4, 3.0)
    shop(h, f, 1.0, 7.0, 'neutral', None, W, .4, 2.6, .5, (.62, .62, .60)); f.rect(8.0, 9.1, .1, 2.4, (.17, .09, .045), .05); shop(h, f, 10.4, 18.0, 'neutral', None, W, .2, 2.7, .42, (.62, .62, .60)); f.rect(10.6, 13.0, .3, 2.6, (.42, .44, .44), .12); f.rect(14.7, 17.8, .3, 2.6, (.42, .44, .44), .12)
    for i in (5, 6, 7, 8): [vin(F[i], [2 + k * 3.2 for k in range(int((F[i].L - 1) / 3.2))], z + .1, z + 1.35, 1.3, 1, 1, W) for z in (1.0, 3.95, 6.45, 9.1)]
    B3 = B(.36, .155, .085); q = Q((-79.35, 412.3), (-80.2, 394.1)); F = mur(h, q, 0, 18.22, 0, 9.6, 0, 9.3, B3); fladt(h, F, 9.3, (.2, .2, .2)); f = F[0]; f.rect(0, .5, 0, 9.3, BR, .05); f.box(-.1, .05, .1, 9.2, (.2, .21, .22), .14, 0); f.box(.2, 18.2, 9.35, 10.35, (.30, .26, .20), .05, .0); linjer(f, .2, 18.2, 9.4, 10.3, .28, (.17, .14, .10), .06, .05)
    for z in (3.95, 6.55): vin(f, (1.5, 6.6, 9.2, 14.6, 17.0), z + .1, z + 1.4, 1.3, 1, 1, W); [(vin(f, (x,), z - .35, z + 1.45, 1.6, 2, 1, W), bk(f, x + .2, z - .4, 3.3)) for x in (4.2, 12.2)]; vin(F[2], [2.2 + k * 3.4 for k in range(5)], z + .1, z + 1.4, 1.5, 1, 1, W)
    shop(h, f, .4, 8.0, 'neutral', None, W, .55, 2.45, .33, (.62, .61, .60)); f.box(.3, 8.1, 2.6, 3.2, (.70, .69, .68), .1, 0); f.label(4.2, 2.9, 4.4, .34, .12, 'KLINIK FOR FODTERAPI', '#26285c'); f.rect(8.35, 9.3, .1, 2.45, (.13, .03, .02), .05); f.rect(9.3, 10.1, .1, 2.45, (.12, .12, .12), .05); shop(h, f, 10.3, 17.9, 'neutral', None, W, .5, 2.45, .8, (.62, .61, .60)); f.box(10.2, 18.0, 2.6, 3.2, (.70, .69, .68), .1, 0); f.label(13.2, 2.9, 3.2, .44, .12, 'Studie Kaare', '#55584f'); f.label(16.4, 2.87, 2.2, .24, .12, 'Enjoy your hair', '#6f8a55')
    slut(h, ('Nykøbing Falster Svane Apotek', 'butik', 'pharmacy', h.face(R[0], R[1]).p(19.4, 0, 2)[:2]), ('Klinik for Fodterapi', 'service', 'health', f.p(4.2, 0, 2)[:2]), ('Studie Kaare', 'service', 'hair', f.p(14.0, 0, 2)[:2]))
    # ---- Slotsgade 43 and 41 on the corner of the lime trees
    h = ny('Slotsgade 43'); HV = (.66, .64, .58); q = Q((-94.9, 395.5), (-94.2, 412.7)); L = 17.2; f, r, b, l = F = mur(h, q, 0, L, 0, 10, 0, 7.0, HV); sadel(h, q, 0, L, 0, 10, 7.0, 4.1, TILE, 's', HV, .15); f.box(-.05, L + .05, 6.7, 7.02, HV, .22, 0); f.box(0, L, 3.7, 3.85, HV, .1, 0); f.rect(0, L, 0, .55, (.13, .145, .16), .03); X = (1.6, 4.0, 6.4, 8.9, 11.3, 13.5, 15.8); vin(f, X, 4.25, 6.1, 1.05, 2, 2, W, .09, HV)
    for i, x in enumerate(X):
        if i == 3: f.box(x - .85, x + .85, .2, 3.2, HV, .12, 0); f.rect(x - .5, x + .5, .35, 2.6, W, .14); [f.rect(x + a, x + a + .32, z, z + .75, (.60, .60, .58), .15) for a in (-.4, .08) for z in (.5, 1.5)]; trappe(h, f, x, 1.6, .3, 2)
        else: f.window(x, 1.15, 3.0, 1.05, 2, 2, W, .09); f.box(x - .85, x + .85, 3.25, 3.42, HV, .25, 0); f.box(x - .7, x + .7, .95, 1.12, HV, .14, 0)
    f.label(7.55, 1.9, .45, .25, .05, '43', '#777168'); [kvist(h, f, x, 7.35, 1.3, 1.5, 1.8, W, TILE, -.4, 2) for x in (3.0, 5.6, 11.6, 15.0)]; [f.poly([(x - .75, 8.9), (x + .75, 8.9), (x, 9.35)], W, -.38) for x in (3.0, 5.6, 11.6, 15.0)]; vin(r, (3.4, 6.2), 4.2, 5.9, 1.0, 2, 3, W); vin(r, (3.8, 6.0), 8.0, 9.2, .9, 2, 2, W); vin(r, (3.4, 6.2), .3, 2.5, .9, 1, 3, W); [h.block([q(x - .4, 4.6), q(x + .4, 4.6), q(x + .4, 5.4), q(x - .4, 5.4)], 10.6, 12.2, HV) for x in (6.5, 13.0)]; vin(b, X, 1.2, 2.9, 1.05, 2, 2, W); vin(b, X, 4.25, 5.9, 1.05, 2, 2, W); slut(h)
    h = ny('Slotsgade 41'); GU = (.66, .59, .42); q = Q((-95.45, 383.1), (-94.95, 395.4)); L = 12.3; f, r, b, l = mur(h, q, 0, L, 0, 9, 0, 4.4, GU); sadel(h, q, 0, L, 0, 9, 4.4, 4.2, TILE, 's', GU, .15); f.box(0, L, 4.15, 4.42, GU, .2, 0); f.rect(0, L, 0, .3, SLATE, .03); vin(f, (1.2, 2.6, 4.6, 6.0, 11.0), 1.55, 3.4, 1.0, 2, 2, W, .09, GU); vin(f, (8.4,), 3.1, 3.7, .8, 2, 1, W); vin(f, (1.9, 5.3), .35, .85, 1.0, 1, 1, W); f.rect(7.9, 8.9, .3, 2.6, (.50, .44, .30), .05); trappe(h, f, 8.4, 1.4, .3, 2); [kvist(h, f, x, 4.7, 1.5, 1.7, 2.0, W, TILE, -.4, 2) for x in (4.6, 9.6)]; vin(b, (2, 5, 8.5, 11), 1.5, 3.0, 1.0, 2, 2, W); slut(h)
    # ---- the long yellow-brick house and the low white one between cinema and harbour
    h = ny('Slotsbryggen 11'); YB = B(.50, .37, .20); q = Q((-231.7, 433.5), (-208.7, 477.7)); L = 49.8; f, r, b, l = F = mur(h, q, 0, L, 0, 10, 0, 8.7, YB); sadel(h, q, 0, L, 0, 10, 8.7, 4.4, TILE, 's', YB, .3); [y.rect(0, y.L, z, z + .06, B(.27, .18, .10), .012) for y in F for z in (3.1, 5.9)]; [y.box(-.1, y.L + .1, 8.45, 8.72, YB, .25, 0) for y in (f, b)]; l.rect(4.4, 5.6, .5, 9.6, (.60, .59, .56), .03); [l.rect(4.5, 5.5, z, z + 1.7, GLASS, .045) for z in (.7, 3.0, 5.3, 7.6)]; r.rect(4.4, 5.6, .5, 9.6, (.60, .59, .56), .03); [r.rect(4.5, 5.5, z, z + 1.7, GLASS, .045) for z in (.7, 3.0, 5.3, 7.6)]
    for z in (.9, 3.7, 6.5): vin(b, (1.6, 4.0, 15.5, 18.0, 24.9, 31.6, 34.2, 45.6, 48.2), z, z + 1.35, 1.25, 2, 2, W); vin(f, [2 + i * 3.8 for i in range(13)], z, z + 1.35, 1.25, 2, 2, W); [(glas(b, x - 2.6, x + 2.6, z - .6, z + 1.5, 4, W), (z > 1 and (b.box(x - 3, x + 3, z - .85, z - .7, (.42, .43, .43), 1.5, 0), b.box(x - 3, x + 3, z - .7, z + .35, (.42, .50, .52), 1.5, 1.46), [b.box(a, a + .05, z - .7, z + .4, (.4, .42, .43), 1.5, 0) for a in (x - 3, x - .02, x + 2.95)]))) for x in (9.6, 40.0)]
    for x in (14, 36): f.poly([(x - 3, 8.7), (x + 3, 8.7), (x, 11.4)], (.72, .72, .70), .2); [h.slope([f.p(a, 8.6, .4), f.p(x, 11.5, .4), f.p(x, 11.5, -3.1), f.p(a, 8.6, 0)], TILE) for a in (x - 3.2, x + 3.2)]
    for a, b_ in (((-236.0, 431.0), (-245.0, 436.4)), ((-245.0, 436.4), (-248.3, 449.0)), ((-248.3, 449.0), (-247.6, 460.6)), ((-247.6, 460.6), (-230.2, 493.2)), ((-230.2, 493.2), (-206.5, 482.6)), ((-226.6, 431.0), (-235.4, 430.6))): haek(h, a, b_, .9, 1.25, int(-a[0]), (.075, .10, .028), 5)
    slut(h); h = ny('Slotsbryggen, lavt hus'); q = Q((-213.7, 436.0), (-195.0, 470.4)); L = 39.15; F = mur(h, q, 0, L, 0, 7.6, 0, 2.9, W); sadel(h, q, 0, L, 0, 7.6, 2.9, 3.3, TILE, 's', W, .25); F[0].box(-.2, L + .2, 2.75, 2.9, (.5, .52, .53), .36, .22); F[0].rect(0, L, 0, .25, (.35, .35, .34), .02); [F[0].box(x, x + .8, .5, 1.3, (.13, .15, .18), .1, 0) for x in (30, 33.6, 37.2)]; vin(F[2], (4, 10, 16, 22, 28, 34), .9, 2.1, 1.2, 2, 2, W); slut(h)
    # ---- quays: light bands in the asphalt, timber edge, steel steps of granite at the head of the canal, bridge frame, a boat
    h = ny('Slotsbryggen, kaj'); LB, GB_ = (.33, .325, .31), (.42, .415, .40); f = h.face((-198.2, 527.1), (-86.4, 469.5)); flad = lambda P_, c, z=.03: h.lid(P_, z, c, True); pt = lambda s_, o: f.p(s_, 0, o)[:2]
    flad([pt(0, 2.5), pt(125.5, 2.5), pt(125.5, 0), pt(0, 0)], LB); [flad([pt(x, 9.0), pt(x + .35, 9.0), pt(x + .35, 2.5), pt(x, 2.5)], LB, .034) for x in range(20, 124, 8)]; TM = (.17, .125, .09); [bar(h, pt(a, 9.35), pt(b_, 9.35), .3, .32, TM, None, False) for a, b_ in ((20, 108), (108, 122))]; [h.block([pt(x, 9.75), pt(x + .25, 9.75), pt(x + .25, 9.5), pt(x, 9.5)], 0, .75, (.12, .09, .07)) for x in range(21, 122, 6)]; [h.block([pt(x, 7.7), pt(x + .5, 7.7), pt(x + .5, 7.2), pt(x, 7.2)], 0, 1.05, (.36, .37, .37)) for x in (46, 88)]
    y = h.face((-108.4, 450.7), (-175.2, 484.1)); py = lambda s_, o: y.p(s_, 0, o)[:2]; bar(h, py(1, -.3), py(74, -.3), .35, .3, (.30, .29, .28), None, False); [flad([py(x, -.6), py(x + .35, -.6), py(x + .35, -7.4), py(x, -7.4)], LB, .034) for x in range(14, 74, 7)]
    for i in range(9): a = .4 + i * 1.45; flad([(-109.6 + a * 1.25, 424.4), (-109.35 + a * 1.25, 424.4), (-106.6 + a * .98, 435.4), (-106.85 + a * .98, 435.4)], (.20, .20, .195), .036)
    for i in range(5): o = 1.0 + i * 1.3; flad([py(1 + i * .4, -o - .22), py(13, -o - .22), py(13, -o), py(1 + i * .4, -o)][::-1], (.20, .20, .195), .036)
    [bar(h, (-91.7, a), (-91.6, b_), .55, .45, GB_) for a, b_ in ((428.5, 431.5), (434, 437), (439.5, 442.5))]; [railing(h, a, b_, 0, 1.05, (.42, .44, .45), 1.0) for a, b_ in (((-93.6, 446.5), (-93.9, 462.6)), ((-93.6, 446.5), (-94.6, 437.0)))]; [bar(h, (x, 460.6), (x + .5, 460.35), .9, .5, (.10, .07, .055), (.10, .15, .05)) for x in (-92.6,)]
    for x0, y0 in ((-222.0, 515.6), (-229.6, 500.6)): dx, dy = .447, .894; nx_, ny_ = -dy, dx
    A_, B_ = (-222.4, 515.2), (-229.8, 500.4); l = math.dist(A_, B_); d = ((B_[0] - A_[0]) / l, (B_[1] - A_[1]) / l); nn = (-d[1], d[0]); at = lambda t, o: (A_[0] + d[0] * t + nn[0] * o, A_[1] + d[1] * t + nn[1] * o); GS = (.50, .52, .52); [railing(h, at(0, o), at(l, o), 0, 1.1, (.42, .44, .45), 1.1) for o in (-2.0, 2.0)]
    for t in (l - 1.0, l - 1.0 - 5): [h.block([at(t - .1, o - .1), at(t + .1, o - .1), at(t + .1, o + .1), at(t - .1, o + .1)], 0, 4.7, GS) for o in (-2.15, 2.15)]; h.block([at(t - .1, -2.3), at(t + .1, -2.3), at(t + .1, 2.3), at(t - .1, 2.3)], 4.5, 4.75, GS)
    [h.block([at(l - 6.1, o - .1), at(l - .9, o - .1), at(l - .9, o + .1), at(l - 6.1, o + .1)], 4.7, 4.95, GS) for o in (-2.15, 2.15)]
    for (x0, y0, a, l_, hv) in ((*pt(42, 12.4), 0, 9.5, (.62, .62, .61)), (*pt(12, 28), 0, 8, (.60, .60, .58)), (-278.0, 537.5, 0, 9.0, (.62, .62, .61))):
        u = (.889, -.458); v = (.458, .889); K = lambda s_, o: (x0 + u[0] * s_ + v[0] * o, y0 + u[1] * s_ + v[1] * o); h.block([K(-l_ / 2, -1.2), K(l_ * .2, -1.45), K(l_ / 2, 0), K(l_ * .2, 1.45), K(-l_ / 2, 1.2)], 0, 1.0, hv); h.block([K(-l_ * .2, -.8), K(l_ * .18, -.7), K(l_ * .18, .7), K(-l_ * .2, .8)], 1.0, 1.55, (.55, .55, .54)); g = h.face(K(-l_ * .2, -.8), K(l_ * .18, -.7)); g.rect(.3, g.L - .3, 1.15, 1.4, GLASS, .03); h.block([K(l_ * .05 - .05, -.05), K(l_ * .05 + .05, -.05), K(l_ * .05 + .05, .05), K(l_ * .05 - .05, .05)], 1.5, 11.5, (.6, .6, .6)); h.block([K(-l_ * .35, -.05), K(l_ * .05, -.05), K(l_ * .05, .05), K(-l_ * .35, .05)], 2.4, 2.55, (.45, .47, .5))
    [bar(h, a, b_, .25, 1.6, (.70, .70, .68)) for a, b_ in (((-200.2, 529.9), (-216.8, 525.9)), ((-218.4, 526.0), (-229.0, 531.6)), ((-233.0, 531.8), (-237.5, 536.6)))]; h.trees = [(-203.5, 533.0, .95), (-207.5, 531.0, .8)]
    h.parts.append(Point(-91.7, 428).buffer(.05)); slut(h); return H

def frisegade_syd():
    """Frisegade from Trollestraede to Strandgade. Street View by Google, October 2025.
    Guessed: the backs, how deep the houses are, and what the parked cars hide of the ground floors"""
    H = []; ny, Q, mur, fladt, sadel, valm, mansard, kvist, vin, linjer, slut, altan = _hjaelp(H); W, BL_, DG, ZK = (.72, .72, .70), (.03, .03, .032), (.12, .125, .135), (.33, .355, .37)
    VL = LineString([(6.35, -289.4), (6.5, -289.9), (21.0, -334.7), (25.0, -343.7), (25.7, -343.4), (28.6, -352.5), (29.5, -352.2), (41.7, -375.8), (51.0, -392.7)]); OL = LineString([(19.6, -288.5), (18.0, -290.7), (24.0, -313.5), (41.2, -353.0), (53.1, -376.8), (60.5, -388.4)])
    vp = lambda s: VL.interpolate(s + .52).coords[0]; op = lambda s: OL.interpolate(s).coords[0]
    def buet(f, x, z0, z1, w, nx=2, nz=2, fr=W, r=None, n=8, o=.05):      # window with a round or segmental head
        r = w / 2 if r is None else r; f.window(x, z0, z1 - r, w, nx, nz, fr, .08, o); P = [(x + w / 2 * math.cos(math.pi * i / n), z1 - r + r * math.sin(math.pi * i / n)) for i in range(n + 1)]; f.poly(P, fr, o); f.poly([(x + (a - x) * .84, z1 - r + (b - z1 + r) * .84) for a, b in P], GLASS, o + .025); f.rect(x - .03, x + .03, z1 - r, z1 - .1 * r, fr, o + .03)
    def bue(f, x, z0, z1, w, c, r=None, o=.03, n=12):                      # filled arch
        r = w / 2 if r is None else r; f.rect(x - w / 2, x + w / 2, z0, z1 - r, c, o); f.poly([(x + w / 2 * math.cos(math.pi * i / n), z1 - r + r * math.sin(math.pi * i / n)) for i in range(n + 1)], c, o)
    def ramme(f, x, z0, z1, w, b=.17, c=W, nx=2, nz=2, o=.06): f.box(x - w / 2 - b, x + w / 2 + b, z0 - .13, z1 + b, c, o, 0); f.window(x, z0, z1, w, nx, nz, W, .08, o + .01)
    def rude(f, x, z0, z1, w, nx, nz, fr=W, o=.05): f.rect(x - w / 2, x + w / 2, z0, z1, fr, o); pw, ph = (w - .1) / nx, (z1 - z0 - .1) / nz; [f.rect(x - w / 2 + .05 + i * pw + .018, x - w / 2 + .05 + (i + 1) * pw - .018, z0 + .05 + j * ph + .018, z0 + .05 + (j + 1) * ph - .018, GLASS, o + .02) for i in range(nx) for j in range(nz)]; f.rect(x - .035, x + .035, z0, z1, fr, o + .025)     # small panes
    def doer(f, x, z0, z1, w, c, o=.05, glas=None):
        f.rect(x - w / 2, x + w / 2, z0, z1, c, o); k = tuple(v * .72 for v in c); f.rect(x - .012, x + .012, z0, z1, k, o + .015) if w > 1 else None
        for a in ((-.25, .25) if w > 1 else (0,)):
            for u, v in ((.08, .36), (.42, .9)): f.rect(x + a * w - (.17 if w > 1 else .33) * w, x + a * w + (.17 if w > 1 else .33) * w, z0 + u * (z1 - z0), z0 + v * (z1 - z0), GLASS if glas and u > .3 else k, o + .015)
    def tag(h, q, x0, x1, D, e, r, roof, gav, ov=.12): sadel(h, q, x0, x1, 0, D, e, r, roof, 's', gav, ov)
    def buekvist(h, f, x, z, w, hh, back): kvist(h, f, x, z, w, hh, back, W, ZK, -.25, 2); P = [(x + (w / 2 + .1) * math.cos(math.pi * i / 8), z + hh + .32 * math.sin(math.pi * i / 8)) for i in range(9)]; f.poly(P, W, -.12); [h.quad([f.p(P[i][0], P[i][1], -.12), f.p(P[i + 1][0], P[i + 1][1], -.12), f.p(P[i + 1][0], P[i + 1][1], -.25 - back), f.p(P[i][0], P[i][1], -.25 - back)][::k], ZK) for i in range(8) for k in (1, -1)]
    def spidskvist(h, f, x, z, w, hh, back, c=ZK):                         # dormer with a pointed front
        P = [(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + hh * .45), (x, z + hh), (x - w / 2, z + hh * .45)]; f.poly(P, c, -.3); f.poly([(x + (a - x) * .62, z + .14 + (b - z) * .76) for a, b in P], W, -.28); f.poly([(x + (a - x) * .50, z + .2 + (b - z) * .68) for a, b in P], GLASS, -.26); f.rect(x - .03, x + .03, z + .2, z + hh * .85, W, -.25)
        for i in (1, 2, 3, 4): a, b = P[i], P[(i + 1) % 5]; u = [f.p(a[0], a[1], -.3), f.p(b[0], b[1], -.3), f.p(b[0], b[1], -.3 - back), f.p(a[0], a[1], -.3 - back)]; h.quad(u, c); h.quad(u[::-1], c)
    # ================= west side
    def vest(n, s0, s1): h = ny(n); q = Q(vp(s1), vp(s0)); return h, q, math.dist(vp(s0), vp(s1)), (lambda s: (s1 - s) / (s1 - s0) * math.dist(vp(s0), vp(s1)))
    # ---- no. 14: three yellow parts with white mouldings
    GU, SO = (.50, .325, .115), (.035, .037, .045); h, q, L, X = vest('Frisegade 14', .15, 13.75); a, b = X(10.4), X(3.35); D = 9.0
    F1 = mur(h, q, 0, a, 0, D, 0, 3.3, GU); F2 = mur(h, q, a, b, 0, D, 0, 5.7, GU); F3 = mur(h, q, b, L, 0, D, 0, 3.35, GU); tag(h, q, 0, a, D, 3.3, 3.2, TILE, GU); tag(h, q, b, L, D, 3.35, 3.2, TILE, GU); sadel(h, q, a, b, 0, D, 5.7, 2.2, TILE, 'd', GU, .1, W); f = h.face(q(0, 0), q(L, 0)); f.rect(0, L, 0, .32, SO, .03)
    for u, v, z in ((0, a, 3.3), (b, L, 3.35)): f.box(u, v, z - .38, z - .02, W, .14, 0); f.box(u, v, z - .1, z, W, .24, 0)
    [f.box(u, v, 5.35, 5.62, W, .2, 0) for u, v in ((a - .1, a + .75), (b - .75, b + .1))]; m = (a + b) / 2; _ring(f, m, 6.75, .27, W)
    for s, n, w in ((4.6, 3, 1.55), (6.75, 2, 1.1), (9.0, 3, 1.55)): ramme(f, X(s), .85, 2.65, w, nx=n)
    [ramme(f, X(s), 3.95, 5.35, .95) for s in (4.65, 6.75, 8.8)]; ramme(f, X(.8), .85, 2.65, .8); x = X(2.2); f.box(x - .82, x + .82, .05, 2.75, W, .07, 0); f.rect(x - .6, x + .6, .1, 2.6, (.60, .61, .61), .09); f.rect(x - .52, x + .52, 2.15, 2.52, GLASS, .1); f.rect(x - .5, x + .12, .95, 2.05, GLASS, .1); f.rect(x + .24, x + .5, .95, 2.05, GLASS, .1); f.label(x - .36, .85, .3, .1, .11, '14 A', '#3a3a3a')
    x = X(12.1); f.box(x - 1.32, x + 1.32, 0, 2.75, W, .09, 0); f.rect(x - 1.1, x + 1.1, 0, 2.5, (.016, .016, .018), .1); [f.rect(x - 1.1 + i * .2, x - 1.075 + i * .2, .05, 2.45, (.07, .07, .075), .115) for i in range(12)]; [f.rect(x - 1.1, x + 1.1, z, z + .03, (.07, .07, .075), .115) for z in (.1, .85, 1.6, 2.35)]; f.box(X(10.75) + .0, X(10.75) + .62, 1.35, 1.8, (.07, .075, .09), .05, 0)
    [buekvist(h, f, X(s), 3.75, .95, 1.05, 1.7) for s in (1.35, 12.0)]; slut(h)
    # ---- no. 16: centre part with a curved gable and three urns, gateway to the yard
    GD = (.44, .27, .11); h, q, L, X = vest('Frisegade 16', 13.75, 27.2); a, b = X(23.85), X(18.2); F1 = mur(h, q, 0, a, 0, D, 0, 3.25, GD); F2 = mur(h, q, a, b, 0, D, 0, 6.3, GD); F3 = mur(h, q, b, L, 0, D, 0, 3.25, GD); tag(h, q, 0, a, D, 3.25, 3.3, TILE, GD); tag(h, q, b, L, D, 3.25, 3.3, TILE, GD); f = h.face(q(0, 0), q(L, 0)); m = (a + b) / 2; f.rect(0, L, 0, .32, SO, .03)
    P = [(a, 6.3), (b, 6.3), (b, 6.42), (b - 1.0, 6.62), (m + .75, 7.35), (m + .3, 7.55), (m - .3, 7.55), (m - .75, 7.35), (a + 1.0, 6.62), (a, 6.42)]; f.poly(P, GD); g = h.face(q(b, .3), q(a, .3)); g.poly([(b - x, z) for x, z in P][::-1], GD); [h.quad([f.p(*u, .06), f.p(*v, .06), f.p(*v, -.36), f.p(*u, -.36)][::k], (.13, .135, .14)) for u, v in zip(P[2:], P[3:]) for k in (1, -1)]; sadel(h, q, a, b, .3, D, 6.0, 1.3, TILEB, 'd', GD, .0); f.box(a - .1, b + .1, 5.52, 5.68, (.30, .24, .15), .16, 0)
    for x, z in ((a + .35, 6.5), (m, 7.55), (b - .35, 6.5)): f.box(x - .16, x + .16, z, z + .12, (.17, .17, .16), .05, -.3); f.box(x - .09, x + .09, z + .12, z + .25, (.17, .17, .16), -.02, -.2); f.box(x - .2, x + .2, z + .25, z + .55, (.17, .17, .16), .08, -.32)
    f.window(m, 5.95, 6.4, .5, 1, 1, W, .07); [(f.box(X(s) - .62, X(s) + .62, 3.75, 5.3, W, .06, 0), buet(f, X(s), 3.88, 5.2, .92, 2, 2, W, .16, 6, .07)) for s in (19.15, 20.95, 22.8)]; [ (vin(f, (X(s),), 1.1, 2.4, .85, 2, 3, W), f.box(X(s) - .55, X(s) + .55, .98, 1.1, W, .12, 0)) for s in (15.45, 16.95, 21.35, 22.9)]
    x = X(19.05); doer(f, x, .35, 2.55, 1.15, (.235, .018, .022)); trappe(h, f, x, 1.6, .33, 2); x = X(25.35); f.box(x - 1.42, x + 1.42, 0, 2.5, W, .08, 0); f.poly([(x - 1.42, 2.5), (x + 1.42, 2.5), (x + .9, 2.68), (x, 2.75), (x - .9, 2.68)], W, .08); f.rect(x - 1.15, x + 1.15, 0, 2.35, (.05, .035, .015), .09); f.rect(x - .7, x + .7, .0, 1.95, (.16, .15, .13), .1); [f.rect(x - 1.1 + i * .22, x - 1.07 + i * .22, .15, 1.75, BL_, .115) for i in range(11)]; [f.rect(x - 1.12, x + 1.12, z, z + .04, BL_, .117) for z in (.2, 1.6)]; f.label(x - .2, 2.48, .16, .12, .1, '16', '#ffffff', '#20264d')
    for u, v in ((0, a), (b, L)): f.box(u, v, 2.95, 3.22, (.42, .41, .39), .15, 0)
    [kvist(h, f, X(s), 3.75, 1.45, 1.35, 1.9, (.52, .53, .53), SLATE, -.5, 3, ZK) for s in (15.2, 25.0)]; slut(h)
    # ---- no. 18 Broedregaarden
    BG, BR_, WB, MB = (.275, .235, .165), (.36, .315, .245), (.50, .46, .385), (.050, .062, .085); h, q, L, X = vest('Frisegade 18, Brødregaarden', 27.2, 46.15); f, r, b, l = F = mur(h, q, 0, L, 0, 10.5, 0, 10.2, BG); tag(h, q, 0, L, 10.5, 10.2, 4.0, TILE, (.25, .235, .20)); f.rect(0, L, 0, 3.95, BR_, .02); f.rect(0, L, 0, .45, MB, .04); f.box(0, L, 3.55, 3.72, WB, .13, 0); f.box(0, L, 4.15, 4.3, WB, .12, 0); f.box(-.1, L + .1, 9.9, 10.22, WB, .32, 0)
    r.poly([(1.5, 6.5), (4.6, 6.2), (5.2, 9.6), (1.0, 9.8)], (.10, .13, .30), .02); tomt = lambda x, z0, z1, w, nz: (rude(f, x, z0, z1, w, 4, nz), f.box(x - w / 2 - .12, x + w / 2 + .12, z1 + .22, z1 + .34, WB, .14, 0))
    for s in (29.55, 35.05, 38.35, 44.45): tomt(X(s), 4.6, 6.15, 1.15, 5); rude(f, X(s), 7.75, 9.15, 1.15, 4, 4)
    for s in (32.6, 41.8):                                                  # square bay with a round top, on two brackets
        x = X(s); w = 1.62; f.box(x - w, x + w, 3.55, 4.55, WB, .95, 0); f.box(x - w - .15, x + w + .15, 3.95, 4.1, WB, 1.1, 0); f.box(x - w + .1, x + w - .1, 4.55, 6.85, BG, .78, 0); f.box(x - w + .02, x + w - .02, 6.85, 6.98, WB, .86, 0); c = h.face(f.p(x - w + .1, 0, .78)[:2], f.p(x + w - .1, 0, .78)[:2]); k = c.L / 2; rude(c, k, 4.75, 6.55, 1.6, 6, 6); bue(c, k, 6.6, 7.55, 2.1, WB, .85, .0); bue(c, k, 6.6, 7.4, 1.8, BG, .72, .015); [h.lid([f.p(x - w, 0, .82)[:2], f.p(x + w, 0, .82)[:2], f.p(x + w, 0, 0)[:2], f.p(x - w, 0, 0)[:2]], 6.99, (.2, .2, .2), True)]; u = [f.p(x - w - .15, 3.55, 0), f.p(x + w + .15, 3.55, 0), f.p(x + w, 3.55, .95), f.p(x - w, 3.55, .95)]; [h.quad(u[::k_], WB) for k_ in (1, -1)]; rude(f, x, 7.75, 9.15, 1.5, 5, 4)
        for e in (x - w + .35, x + w - .35): f.box(e - .2, e + .2, 2.9, 3.55, WB, .45, 0); f.box(e - .2, e + .2, 3.2, 3.55, WB, .75, 0)
    f.label(X(36.7), 7.25, 4.6, .5, .1, 'BRØDREGAARDEN', '#a09a88')
    x = X(29.55); bue(f, x, .42, 3.25, 2.55, W, .85, .05); shop(h, f, x - 1.2, x + 1.2, 'neutral', None, W, .5, 2.35, None); f.label(x, 2.68, 1.75, .36, .1, 'e-account', '#3b3f45'); [f.label(x - .35, 1.75 - i * .16, 1.0, .12, .2, t, '#ffffff') for i, t in enumerate(('Bogholderiopgaver', 'Momsregnskaber', 'Årsregnskaber', 'Rådgivning', 'Budgetter'))]
    x = X(32.3); bue(f, x, .1, 3.0, 1.6, W, .6, .05); doer(f, x, .2, 2.3, 1.35, W, .07, 1); f.label(x, 2.62, .5, .24, .1, '18A', '#2a2c30'); f.box(X(33.3) - .1, X(33.3) + .9, 3.0, 3.25, (.55, .56, .57), .5, .44); f.label(X(33.3) + .4, 3.12, .9, .2, .53, 'e-account', '#3b3f45')
    x = X(35.0); HS = (.105, .105, .108); [f.poly([(x + u * math.cos(t) * k, 1.72 + u * math.sin(t)), (x + v * math.cos(t) * k, 1.72 + v * math.sin(t)), (x + v * math.cos(t2) * k, 1.72 + v * math.sin(t2)), (x + u * math.cos(t2) * k, 1.72 + u * math.sin(t2))], HS, .09) for k in (1.0,) for u, v in ((1.34, 1.72),) for t, t2 in [(math.radians(-68 + i * 316 / 24 - 0), math.radians(-68 + (i + 1) * 316 / 24)) for i in range(24)]]
    f.poly([(x + 1.34 * math.cos(math.radians(-62 + i * 304 / 20)), 1.72 + 1.34 * math.sin(math.radians(-62 + i * 304 / 20))) for i in range(21)], (.022, .021, .020), .05); f.rect(x - .66, x + .66, 0, .6, (.022, .021, .020), .05); [f.rect(x + a, x + a + 1.0, .1, 1.95, (.045, .046, .05), .07) for a in (-1.03, .03)]; f.label(x, 3.24, .3, .24, .11, 'BD', '#8a8a86'); [f.box(x + a, x + a + .38, 0, .5, HS, .1, 0) for a in (-1.12, .74)]
    for s in (38.4, 44.2): x = X(s); bue(f, x, .4, 3.0, 2.7, W, 1.0, .05); bue(f, x, 2.15, 2.92, 2.5, (.08, .10, .10), .75, .065); shop(h, f, x - 1.25, x + 1.25, 'neutral', None, W, .5, 2.05, None); f.rect(x - 1.18, x + 1.18, .55, 1.35, (.40, .44, .42), .2); f.label(x + .1, 1.62, 1.1, .3, .21, 'bailine', '#1f9a3c')
    x = X(41.1); bue(f, x, .3, 2.95, 1.3, (.24, .21, .165), .6, .04); doer(f, x, .32, 2.1, .95, W, .06, 1); bue(f, x, 2.15, 2.75, 1.0, GLASS, .5, .06); trappe(h, f, x, 1.6, .3, 2); f.box(X(43.1), X(43.1) + 1.5, 3.05, 3.5, (.012, .014, .016), .6, .54); f.label(X(43.1) + .75, 3.32, 1.1, .24, .63, 'bailine', '#2fc04e'); f.label(X(43.1) + .75, 3.13, 1.2, .09, .63, 'SMERTE OG SLANKEKLINIK', '#ffffff'); slut(h, ('bailine', 'service', 'health', f.p(X(41.1), 0, 1.8)[:2]), ('e-account', 'service', 'office', f.p(X(32.3), 0, 1.8)[:2]))
    # ---- no. 20: light grey stucco
    LG, LK = (.47, .475, .48), (.36, .37, .37); h, q, L, X = vest('Frisegade 20', 46.15, 56.3); f, r, b, l = mur(h, q, 0, L, 0, 10.5, 0, 10.6, LG); tag(h, q, 0, L, 10.5, 10.6, 3.6, SLATE, (.55, .55, .53)); f.rect(0, L, 0, .4, LK, .05); [f.rect(0, L, z, z + .035, LK, .015) for z in [.4 + .42 * i for i in range(8)]]; f.box(-.05, L + .05, 3.6, 3.85, LK, .2, 0); f.box(-.1, L + .1, 10.25, 10.62, LK, .4, 0); f.box(0, L, 7.75, 7.85, LK, .08, 0)
    for s in (47.9, 50.2, 52.5, 54.7):
        x = X(s); ramme(f, x, 4.75, 6.6, 1.05, .16, LK); f.box(x - .85, x + .85, 4.5, 4.64, LK, .16, 0); f.poly([(x - .85, 7.02), (x + .85, 7.02), (x, 7.5)], LK, .12); f.box(x - .88, x + .88, 6.95, 7.06, LK, .18, 0); [f.poly([(x + a + .22 * math.cos(math.pi * i / 6), 6.92 - .2 * math.sin(math.pi * i / 6)) for i in range(6, -1, -1)][::-1][::-1], (.28, .29, .29), .1) for a in ()]; ramme(f, x, 8.2, 9.8, 1.0, .14, LK)
        if s < 54: f.window(x, 1.05, 3.25, 1.2, 2, 2, W, .09); f.box(x - .72, x + .72, .9, 1.04, LK, .14, 0)
    x = X(54.8); f.box(x - .85, x + .85, 0, 2.05, LK, .12, 0); bue(f, x, 2.0, 2.85, 1.7, LK, .8, .12); bue(f, x, .1, 2.6, 1.15, (.20, .20, .20), .5, .13); doer(f, x + .1, .12, 2.05, .85, (.55, .55, .53), .15); f.box(x - .65, x + .65, 2.95, 3.45, LK, .1, 0); f.poly([(x - .85, 3.45), (x + .85, 3.45), (x, 4.0)], LK, .16); [kvist(h, f, X(s), 10.95, 1.3, 1.2, 1.6, DG, DG, -.7, 2) for s in (48.8, 53.4)]; slut(h)
    # ---- no. 22: small cream house with a gable
    CR, BV = (.53, .41, .235), (.20, .075, .045); BT = (.055, .058, .062); h, q, L, X = vest('Frisegade 22', 56.3, 66.75); a, b = X(64.2), X(59.7); D = 8.5; mur(h, q, 0, a, 0, D, 0, 3.0, CR); mur(h, q, a, b, 0, D, 0, 5.15, CR); mur(h, q, b, L, 0, D, 0, 3.1, CR); tag(h, q, 0, a, D, 3.0, 2.9, BT, CR); tag(h, q, b, L, D, 3.1, 2.9, BT, CR); sadel(h, q, a, b, 0, D, 5.15, 2.05, BT, 'd', CR, .2, (.07, .04, .03)); f = h.face(q(0, 0), q(L, 0)); f.rect(0, L, 0, .28, SO, .03)
    for s in (60.75, 62.95): f.window(X(s), .85, 2.15, .98, 1, 1, BV, .09); f.window(X(s), 3.7, 4.8, .95, 1, 1, BV, .09); f.box(X(s) - .6, X(s) + .6, .73, .85, (.20, .13, .09), .1, 0); f.rect(X(s) - .55, X(s) + .55, 2.75, 3.25, tuple(v * .86 for v in CR), .012)
    _ring(f, (a + b) / 2, 6.3, .24, CR); x = X(58.0); bue(f, x, .3, 2.75, 2.35, tuple(v * .84 for v in CR), .55, .015); f.window(x, .9, 2.15, 1.05, 1, 1, BV, .09); f.box(x - .62, x + .62, .78, .9, (.20, .13, .09), .1, 0); x = X(65.35); bue(f, x, 0, 2.3, 1.15, tuple(v * .84 for v in CR), .18, .015); doer(f, x, .1, 2.12, .92, W, .04, 1); f.box(x - 1.15, x - .7, 1.05, 1.75, (.60, .60, .58), .16, 0); f.label(X(64.5), 2.35, .16, .12, .05, '22', '#ffffff', '#20264d'); [f.box(u, v, 2.75, 3.0, tuple(k * .92 for k in CR), .14, 0) for u, v in ((0, a), (b, L))]; kvist(h, f, X(57.8), 3.35, 1.25, 1.2, 1.7, W, ZK, -.25, 2, ZK); slut(h)
    # ---- no. 24: red brick with round arches
    RB, RT, GP = B(.215, .070, .046), (.13, .035, .024), (.030, .058, .055); h, q, L, X = vest('Frisegade 24', 66.75, 78.3); f, r, b, l = mur(h, q, 0, L, 0, 11, 0, 8.7, RB); tag(h, q, 0, L, 11, 8.7, 4.0, SLATE, RB); f.rect(0, L, 0, .3, (.20, .20, .195), .04); f.box(0, L, 3.85, 3.95, RT, .07, 0); f.box(0, L, 4.5, 4.66, RT, .14, 0); [f.box(x_ * .24, x_ * .24 + .12, z, z + .1, RT, .09, 0) for x_ in range(int(L / .24)) for z in (3.75, 4.4)]; f.box(-.1, L + .1, 8.4, 8.72, RT, .3, 0)
    for s in (68.6, 71.35, 74.1): x = X(s); f.rect(x - 1.0, x + 1.0, .35, 3.5, B(.19, .068, .045), .015); f.window(x, 1.05, 3.15, 1.15, 2, 2, W, .09); f.box(x - .7, x + .7, .92, 1.04, GP, .13, 0); [f.box(x + a, x + a + .45, .3, 3.72, RB, .07, 0) for a in (-1.55, 1.1)]
    for s in (68.65, 71.25, 73.85, 76.45): x = X(s); [bue(f, x, 4.7, 7.95 - i * .16, 2.1 - i * .3, c, None, .02 + .012 * i) for i, c in enumerate((RT, RB, RT, RB))]; f.window(x, 4.85, 6.55, 1.05, 2, 2, W, .09, .07)
    x = X(76.95); f.box(x - 1.08, x + 1.08, 0, 3.45, GP, .12, 0); f.rect(x - .72, x + .72, .1, 3.0, (.012, .02, .02), .13); f.rect(x - .66, x + .66, 2.55, 2.95, GLASS, .14); f.label(x, 2.75, .8, .22, .17, 'No 232.', '#b98d3f'); doer(f, x, .1, 2.45, 1.35, GP, .14); f.label(x, 3.25, .2, .14, .14, '24', '#ffffff', '#20264d'); [kvist(h, f, X(s), 9.0, 1.3, 1.2, 1.6, DG, DG, -.6, 2) for s in (70.0, 75.2)]; slut(h)
    # ---- no. 26-28 Merkurgaarden and the brick house at the corner
    MG, MF, YP = (.165, .170, .185), (.10, .103, .11), (.43, .38, .29); h, q, L, X = vest('Frisegade 26-28, Merkurgaarden', 78.3, 101.6); f, r, b, l = F = mur(h, q, 0, L, 0, 10.5, 0, 7.4, MG); G = mur(h, q, .0, L, .05, 10.5, 7.4, 9.7, YP); tag(h, q, 0, L, 10.5, 9.7, 3.4, TILEB, YP); [f.box(0, L, z, z + .08, MF, .1, 0) for z in (3.42, 7.36)]; f.box(-.1, L + .1, 9.5, 9.72, (.5, .5, .48), .3, 0); f.rect(0, L, 0, .22, MF, .02)
    US = (79.7, 81.25, 83.05, 85.2, 86.8, 88.4, 90.0, 91.65, 93.25, 95.9, 98.4, 100.6); vin(f, [X(s) for s in US], 4.1, 5.5, .95, 1, 1, W, .1, MF); vin(G[0], [X(s) for s in US], 7.65, 9.0, 1.0, 2, 1, W, .1); [f.rect(X(s), X(s) + .02, 3.5, 7.36, MF, .012) for s in (80.5, 84.1, 87.6, 90.8, 94.5, 97.2, 99.6)]; vin(f, [X(s) for s in (86.9, 88.25, 91.95, 93.3, 96.0, 97.95, 100.2)], 1.05, 2.45, .95, 1, 1, W, .1, MF); f.box(X(94.2) - .06, X(94.2) + .06, 0, 9.5, (.42, .45, .48), .14, 0)
    shop(h, f, X(83.35), X(79.1), 'neutral', None, W, .3, 2.55, None); f.rect(X(83.25), X(79.2), .4, 2.5, (.42, .43, .42), .13); [f.rect(X(83.25) + i * .13, X(83.25) + i * .13 + .02, .4, 2.5, (.26, .27, .27), .135) for i in range(31)]; f.rect(X(81.25) - .05, X(81.25) + .05, .3, 2.55, W, .15); f.rect(X(85.6), X(83.7), 0, 2.5, (.018, .018, .02), .03); f.rect(X(84.7), X(83.8), .1, 2.35, (.10, .11, .11), .04); f.label(X(84.9), 2.95, 2.0, .24, .06, 'MERKURGAARDEN', '#24262a'); slut(h)
    RR = B(.225, .088, .058); h, q, L, X = vest('Frisegade 30', 101.6, 114.1); f, r, b, l = F = mur(h, q, 0, L, 0, 10, 0, 7.45, RR); G = mur(h, q, 0, L, 0, 10, 7.45, 9.5, (.245, .225, .20)); l.rect(0, 10, 0, 7.45, B(.55, .50, .45), .01); fladt(h, G, 9.6, (.06, .05, .045)); [g.box(-.4, g.L + .4, 9.45, 9.75, (.06, .05, .045), .5, -.2) for g in G]; f.box(0, L, 7.38, 7.5, (.10, .05, .04), .06, 0); f.rect(0, L, 0, .55, (.25, .25, .24), .03)
    for s in (111.2, 106.8, 103.0): [(f.window(X(s), z, z + 1.2, 2.0 if s > 104 else 1.6, 2, 1, W, .12), f.box(X(s) - 1.1, X(s) + 1.1, z - .1, z, (.12, .05, .04), .08, 0)) for z in (1.55, 4.6)]; G[0].window(X(s), 7.8, 8.6, 1.7, 2, 1, W, .1); f.window(X(s), .1, .48, 2.2, 3, 1, (.4, .4, .4), .06)
    slut(h)
    # ================= east side
    def ost(n, s0, s1): h = ny(n); return h, Q(op(s0), op(s1)), math.dist(op(s0), op(s1)), (lambda s: (s - s0) / (s1 - s0) * math.dist(op(s0), op(s1)))
    # ---- no. 13: rose-grey corner house with a cut corner
    RO = (.44, .355, .325); h = ny('Frisegade 13'); p0, p1, p2 = (19.6, -288.5), (18.0, -290.7), op(7.0); q = Q(p1, p2); L = math.dist(p1, p2); c3, c4 = q(L, 8.5), (28.9, -287.0); R = [p0, p1, p2, c3, c4]; F = [h.face(R[i], R[(i + 1) % 5]) for i in range(5)]; h.parts.append(Polygon(R)); c, f, _, _, n = F
    for y in F: y.rect(0, y.L, 0, 6.05, RO); y.rect(0, y.L, 0, .5, SO, .03); y.box(0, y.L, 3.5, 3.72, W, .09, 0); y.box(-.05, y.L + .05, 5.8, 6.06, (.58, .56, .54), .18, 0); [y.rect(0, y.L, z, z + .025, (.33, .265, .24), .012) for z in (1.0, 1.5, 2.0, 2.5, 3.0)]
    T = ((23.4, -292.6), (24.3, -295.3)); a_, b_ = T; [h.slope([(*u, 6.0), (*v, 6.0), (*m_, 9.3), (*k_, 9.3)], TILEB) for u, v, m_, k_ in ((p1, p2, b_, a_), (p0, p1, a_, a_), (c4, p0, a_, a_), (c3, c4, a_, b_), (p2, c3, b_, b_))]
    for x in (1.25, 3.0): ramme(f, x, 3.95, 5.3, 1.0, .17); vin(f, (x,), 1.05, 2.6, 1.0, 2, 2, W, .08, W)
    x = c.L / 2; ramme(c, x, 3.95, 5.3, 1.05, .17); vin(c, (x,), 1.05, 2.6, 1.1, 2, 2, W, .08, W); f.label(.25, 2.3, .2, .16, .03, '13', '#6b5d55'); vin(n, (2.0, 4.2, 6.6), 4.1, 5.2, .9, 2, 2, W); vin(n, (3.6, 7.6), 1.2, 2.3, .9, 2, 2, W); n.rect(5.0, 6.0, .3, 2.4, (.30, .25, .22), .03); kvist(h, f, 2.3, 6.45, 1.1, 1.2, 1.6, (.50, .52, .53), SLATE, -.35, 1, ZK); slut(h)
    # ---- no. 15: blue
    BB = B(.125, .175, .46); h, q, L, X = ost('Frisegade 15', 7.0, 14.6); f, r, b, l = mur(h, q, 0, L, 0, 8.8, 0, 6.05, BB); [g_.rect(0, g_.L, 0, 6.05, (.56, .56, .55), .012) for g_ in (l, b)]; tag(h, q, 0, L, 8.8, 6.05, 3.3, TILEB, (.40, .38, .35)); f.box(0, L, 3.55, 3.7, (.20, .20, .22), .1, 0); f.box(-.05, L + .05, 5.75, 6.05, (.50, .49, .47), .16, 0); f.rect(0, L, 0, .35, (.40, .40, .42), .03)
    vin(f, [X(s) for s in (8.15, 9.75, 11.4, 13.05)], 3.85, 5.2, 1.0, 1, 2, W, .08, (.16, .17, .20)); vin(f, [X(s) for s in (9.85, 11.5, 13.15)], 1.15, 2.25, 1.15, 1, 2, W, .08, (.16, .17, .20)); x = X(8.15); f.rect(x - .62, x + .62, .1, 2.55, W, .05); f.rect(x - .5, x + .5, 2.12, 2.45, GLASS, .07); f.rect(x - .5, x + .15, .8, 2.0, GLASS, .07); f.rect(x + .25, x + .5, .8, 2.0, GLASS, .07); f.box(X(8.7), X(12.8), 2.82, 3.28, (.60, .61, .61), .07, 0); [f.box(u, u + .2, 2.92, 3.18, (.60, .61, .61), .07, 0) for u in (X(8.7) - .19, X(12.8) - .01)]; [kvist(h, f, X(s), 6.4, 1.05, 1.2, 1.6, (.55, .56, .57), SLATE, -.35, 1, ZK) for s in (9.5, 11.9)]; slut(h)
    # ---- no. 17: brick over a grey stone ground floor
    BK, GS, GV = B(.150, .062, .044), (.41, .42, .39), (.035, .052, .045); h, q, L, X = ost('Frisegade 17', 14.6, 25.15); D = 10; pa, pb = X(19.35), X(21.25)
    f, r, b, l = mur(h, q, 0, L, 0, D, 0, 10.1, BK); tag(h, q, 0, L, D, 10.1, 3.2, SLATE, (.32, .30, .27)); f.rect(0, L, 0, 3.85, GS, .03); f.box(0, L, 3.75, 3.95, GS, .12, 0); f.box(0, L, 9.05, 9.35, GS, .06, 0); f.box(-.05, L + .05, 9.85, 10.15, DG, .4, 0); [f.box(i * .4 + .1, i * .4 + .24, 9.65, 9.85, GS, .25, 0) for i in range(int(L / .4))]; [f.rect(0, L, z, z + .025, (.30, .31, .29), .035) for z in (.9, 1.5, 2.1)]; f.rect(0, L, 0, .4, (.36, .36, .34), .05)
    for s, w, ww in ((17.25, 2.7, 1.5), (23.15, 2.0, 1.15)): x = X(s); bue(f, x, .55, 2.95, w, B(.17, .055, .04), .85, .05); f.window(x, .65, 2.15, ww, 3 if ww > 1.3 else 2, 2, GV, .09, .06); buet(f, x, 4.1, 6.1, ww + .05, 3 if ww > 1.3 else 2, 2, GV, .42, 8); f.window(x, 6.95, 8.4, ww, 3 if ww > 1.3 else 2, 2, GV, .09); f.box(x - .13, x + .13, 6.12, 6.4, GS, .07, 0); f.box(x - ww / 2 - .1, x + ww / 2 + .1, 6.85, 6.95, (.10, .04, .03), .08, 0)
    m = (pa + pb) / 2; bue(f, m, 0, 2.95, 2.0, (.020, .020, .018), .95, .06); bue(f, m, .0, 2.1, .95, (.15, .15, .12), .47, .07); f.label(m, 3.45, .22, .2, .15, '17', '#3f4040')
    ka = [(m - 1.35, 0), (m - .75, .8), (m + .75, .8), (m + 1.35, 0)]; [f.box(m + a, m + a + .22, 2.95, 3.35, GS, .55, 0) for a in (-.85, .63)]
    for z0, z1, c, k in ((3.3, 4.1, GS, 1.08), (4.1, 9.9, BK, 1.0)):
        V = [f.p(m + (x - m) * k, 0, o * k)[:2] for x, o in ka]; h.block([V[0], V[1], V[2], V[3]], z0, z1, c, DG)
        if c is BK:
            for i in range(3): g = h.face(V[i], V[i + 1]); w = 1.1 if i == 1 else .55; (buet(g, g.L / 2, 4.15, 6.4, w, 2 if i == 1 else 1, 2, GV, .3, 6) if i == 1 else g.window(g.L / 2, 4.15, 5.9, w, 1, 2, GV, .08)); g.window(g.L / 2, 7.1, 8.95, w, 2 if i == 1 else 1, 2, GV, .08)
    u = [f.p(m + (x - m) * 1.08, 3.3, o * 1.08) for x, o in ka]; [h.quad(u[::k], GS) for k in (1, -1)]; [kvist(h, f, X(s), 10.35, 1.75, 1.15, 1.6, DG, DG, -.55, 3) for s in (17.2, 20.3, 23.3)]; slut(h)
    # ---- no. 19: grey stucco with pediments and rusticated windows
    GG, GR_ = (.235, .230, .215), (.30, .295, .275); h, q, L, X = ost('Frisegade 19', 25.15, 37.8); f, r, b, l = mur(h, q, 0, L, 0, 10.5, 0, 10.3, GG); tag(h, q, 0, L, 10.5, 10.3, 3.2, SLATE, B(.40, .345, .22)); r.rect(0, 10.5, 0, 10.3, B(.40, .345, .22), .01); f.rect(0, L, 0, 1.0, GR_, .05); f.box(0, L, 3.35, 3.55, GR_, .14, 0); f.box(0, L, 9.3, 9.42, GR_, .1, 0); f.box(-.1, L + .1, 10.05, 10.35, (.17, .165, .16), .5, 0); [f.box(i * .45 + .1, i * .45 + .3, 9.78, 10.05, GR_, .35, 0) for i in range(int(L / .45))]
    for i, s in enumerate((27.45, 30.0, 32.65, 35.3)):
        x = X(s); [f.box(x + a, x + a + .16, 3.95, 6.3, GR_, .11, 0) for a in (-.85, .69)]; f.box(x - .9, x + .9, 6.3, 6.45, GR_, .24, 0); f.poly([(x + 1.0 * math.cos(math.pi * j / 8), 6.5 + .5 * math.sin(math.pi * j / 8)) for j in range(9)], GR_, .24); f.poly([(x + .8 * math.cos(math.pi * j / 8), 6.55 + .34 * math.sin(math.pi * j / 8)) for j in range(9)], GG, .26); rude(f, x, 4.0, 6.05, 1.15, 4, 6); f.box(x - .85, x + .85, 3.88, 3.98, GR_, .2, 0); f.rect(x - .75, x + .75, 3.55, 3.88, (.07, .068, .065), .03); [f.box(x - .7 + j * .2, x - .6 + j * .2, 3.55, 3.88, GR_, .13, .03) for j in range(8)]
        f.box(x - .72, x + .72, 7.35, 8.85, GR_, .06, 0); rude(f, x, 7.5, 8.7, 1.05, 4, 4, W, .07)
        if i < 3: [f.box(x + a, x + a + .45 - .15 * (j % 2), 1.25 + j * .3, 1.5 + j * .3, GR_, .09, 0) if a > 0 else f.box(x - .6 - .45 + .15 * (j % 2), x - .6, 1.25 + j * .3, 1.5 + j * .3, GR_, .09, 0) for j in range(6) for a in (.6, -1)]; f.box(x - .3, x + .3, 3.0, 3.35, GR_, .15, 0); rude(f, x, 1.3, 2.9, 1.15, 4, 5); f.rect(x - .5, x + .5, .1, .6, (.02, .02, .02), .06)
        else: f.rect(x - .75, x + .75, 0, 3.1, (.33, .33, .31), .03); doer(f, x, .95, 2.65, 1.15, W, .05, 1); rude(f, x, 2.7, 3.1, 1.15, 4, 2, W, .05); [f.box(x + a, x + a + .4, 1.0 + j * .3, 1.25 + j * .3, GR_, .12, 0) for a in (-1.15, .75) for j in range(7)]; trappe(h, f, x, 1.7, .95, 5, GR_, .24); f.label(x, 3.25, .4, .22, .17, '19', '#5d5c55')
    slut(h)
    # ---- the long low brick house with the blue door
    RM, CF = B(.27, .092, .056), (.56, .54, .46); h, q, L, X = ost('Frisegade 19A', 37.8, 55.0); f, r, b, l = mur(h, q, 0, L, 0, 9.5, 0, 4.25, RM); tag(h, q, 0, L, 9.5, 4.25, 3.7, TILE, RM); f.rect(0, L, 0, 1.0, (.36, .32, .26), .05); f.box(0, L, .98, 1.05, (.40, .36, .30), .08, 0); f.box(-.05, L + .05, 3.95, 4.25, (.23, .24, .23), .24, 0); [f.box(i * .3, i * .3 + .14, 3.78, 3.95, (.33, .30, .26), .14, 0) for i in range(int(L / .3))]
    for s in (43.15, 45.15, 47.15, 49.15, 51.15, 53.1): x = X(s); f.box(x - .72, x + .72, 1.72, 3.7, CF, .08, 0); rude(f, x, 1.88, 3.55, 1.1, 4, 5, W, .09); f.box(x - .78, x + .78, 1.62, 1.75, (.42, .40, .36), .14, 0)
    [rude(f, X(s), .3, .8, .95, 4, 2) for s in (47.1, 49.3)]; x = X(39.95); f.box(x - 1.3, x + 1.3, 0, 3.72, W, .1, 0); f.rect(x - 1.05, x + 1.05, 2.95, 3.5, (.03, .035, .04), .11); [f.poly([(x - 1.05 + j * .35 + d0, 2.95), (x - 1.0 + j * .35 + d0, 2.95), (x - 1.0 + j * .35 + d1, 3.5), (x - 1.05 + j * .35 + d1, 3.5)], W, .12) for j in range(6) for d0, d1 in ((0, .35), (.35, 0))]; f.box(x - 1.05, x + 1.05, 2.72, 2.95, (.06, .16, .22), .16, 0); doer(f, x, .05, 2.72, 2.1, (.050, .150, .255), .11); [f.rect(x + a, x + a + .04, .1, 2.7, (.30, .13, .05), .13) for a in (-.95, -.12, .1, .92)]
    [spidskvist(h, f, X(s), 4.75, 1.45, 1.7, 1.7) for s in (44.9, 47.7, 50.5)]; [h.slope([f.p(X(s) - .45, 5.0, -.85), f.p(X(s) + .45, 5.0, -.85), f.p(X(s) + .45, 5.6, -1.6), f.p(X(s) - .45, 5.6, -1.6)], GLASS) for s in (42.6, 53.4)]; [h.block([q(x_ - .35, 4.4), q(x_ + .35, 4.4), q(x_ + .35, 5.1), q(x_ - .35, 5.1)], 7.4, 8.9, (.34, .30, .25)) for x_ in (X(44.4), X(50.3))]; slut(h)
    # ---- no. 21: orange brick from the 1980s, white panel with a diamond window
    OR, BT_ = B(.36, .125, .062), (.15, .058, .036); h, q, L, X = ost('Frisegade 21', 55.0, 67.1); f, r, b, l = mur(h, q, 0, L, 0, 9.5, 0, 4.2, OR); tag(h, q, 0, L, 9.5, 4.2, 3.9, BT_, W); f.box(-.05, L + .05, 3.98, 4.2, (.40, .40, .38), .28, 0); f.rect(0, L, 0, .22, (.32, .31, .29), .03)
    for s in (56.95, 58.8, 63.05, 64.85): vin(f, (X(s),), .8, 2.05, .98, 2, 2, W, .08, (.25, .09, .05)); h.block([f.p(X(s) + a, 0, o)[:2] for a, o in ((-.62, .06), (.62, .06), (.62, -1.2), (-.62, -1.2))], 4.0, 4.55, W, ZK); f.window(X(s), 3.35, 4.45, .95, 2, 1, W, .08, .08); [h.slope([f.p(X(s) + a, 4.5, .3), f.p(X(s), 4.98, .3), f.p(X(s), 4.98, -1.4), f.p(X(s) + a, 4.5, -1.4)], ZK) for a in (-.85, .85)]; f.poly([(X(s) - .8, 4.5), (X(s) + .8, 4.5), (X(s), 4.95)], ZK, .28)
    x = X(60.95); f.rect(x - .95, x + .95, 2.55, 3.98, (.60, .59, .56), .03); f.poly([(x, 2.85), (x + .42, 3.27), (x, 3.69), (x - .42, 3.27)], (.35, .36, .36), .05); f.poly([(x, 3.0), (x + .27, 3.27), (x, 3.54), (x - .27, 3.27)], GLASS, .06); f.box(x - 1.2, x + 1.2, 2.3, 2.55, (.42, .41, .39), .15, 0); f.rect(x - .95, x + .95, .1, 2.3, W, .04); [f.rect(x - .85, x - .1, z, z + .62, GLASS, .06) for z in (.2, .88, 1.56)]; f.label(x + .1, 2.42, .2, .13, .17, '21', '#ffffff', '#20264d'); slut(h)
    # ---- no. 23-25: low orange part, cream brick with a gable, recessed entrance
    O2, CB, VG = B(.39, .165, .095), B(.52, .47, .36), (.15, .19, .21); h, q, L, X = ost('Frisegade 23-27', 67.1, 93.5); a, b_ = X(76.7), X(84.3); D = 9.5; f1 = mur(h, q, 0, a, 0, D, 0, 2.6, O2)[0]; f2 = mur(h, q, a, b_, -.12, D, 0, 3.05, CB)[0]; f3 = mur(h, q, b_, L, 0, D, 0, 2.6, O2)[0]
    tag(h, q, 0, a, D, 2.6, 3.4, TILE, W); tag(h, q, a, b_, D, 3.05, 3.7, BT_, W); tag(h, q, b_, L, D, 2.6, 3.4, BT_, W); f = h.face(q(0, 0), q(L, 0)); [f.box(u, v, 2.42, 2.6, (.16, .17, .17), .26, 0) for u, v in ((0, a), (b_, L))]
    [vin(f, (X(s),), .8, 2.05, w, 1, 1 if w < .8 else 2, VG, .07, (.26, .09, .05)) for s, w in ((70.4, .6), (72.35, 1.05), (74.05, 1.05), (75.85, .6), (90.8, 1.15), (92.45, 1.15))]
    g = f2; m = g.L / 2; GW = 2.35; g.poly([(m - GW, 3.05), (m + GW, 3.05), (m, 5.25)], CB); [h.slope([g.p(m + k * (GW + .1), 3.0, .12), g.p(m, 5.33, .12), g.p(m, 5.33, -3.2), g.p(m + k * (GW + .1), 3.0, -.1)], BT_) for k in (-1, 1)]; [g.box(u, v, 2.85, 3.05, (.16, .17, .17), .26, 0) for u, v in ((0, m - GW), (m + GW, g.L))]; vin(g, (m - 2.65, m + 2.65), .6, 2.35, .6, 1, 3, VG, .07, (.26, .09, .05)); vin(g, (m - .82, m + .82), .5, 2.72, 1.15, 1, 3, VG, .07, (.26, .09, .05)); g.rect(m - .24, m + .24, .5, 2.72, (.20, .185, .165), .02); [g.poly(p, c, o) for k, c, o in ((1.0, VG, .04), (.82, GLASS, .055)) for p in ([(m + .75 + (x_ - .75) * k, 3.75 + (z_ - 3.75) * k) for x_, z_ in ((.18, 3.4), (1.45, 3.4), (.18, 4.5))], [(m - .75 + (x_ + .75) * k, 3.75 + (z_ - 3.75) * k) for x_, z_ in ((-1.45, 3.4), (-.18, 3.4), (-.18, 4.5))])]
    f.rect(X(84.5), X(89.6), 0, 2.38, (.075, .073, .068), .02); x = X(86.1); f.rect(x - .95, x + .95, .05, 2.2, (.62, .61, .55), .04); [f.rect(x - .87 + i * .6, x - .33 + i * .6, .12, 2.1, GLASS, .055) for i in range(3)]; f.box(X(84.3), X(89.8), 2.12, 2.42, (.50, .49, .42), .1, 0); [h.slope([f.p(X(s) - .6, 3.7, -1.35), f.p(X(s) + .6, 3.7, -1.35), f.p(X(s) + .6, 4.45, -2.4), f.p(X(s) - .6, 4.45, -2.4)], GLASS) for s in (87.4, 90.8)]; slut(h)
    # ---- no. 29-31: brick below, white above, pointed zinc dormers
    h, q, L, X = ost('Frisegade 29-31', 93.5, 109.7); WP = (.60, .585, .545); f, r, b, l = F = mur(h, q, 0, L, 0, 9.5, 0, 3.9, OR); tag(h, q, 0, L, 9.5, 3.9, 4.0, TILE, WP)
    for g in (f, r, b): g.rect(0, g.L, 2.5, 3.9, WP, .02); g.rect(0, g.L, 0, .3, (.32, .31, .29), .03)
    f.box(-.1, L + .1, 3.72, 3.92, (.16, .17, .17), .5, 0)
    for s in (94.95, 96.7, 100.0, 101.8, 104.6, 106.55, 108.2): vin(f, (X(s),), .95, 2.1, 1.1, 2, 2, W, .08, (.4, .4, .38)); f.window(X(s), 2.75, 3.62, .95, 2, 1, W, .07); x = X(s); [h.slope([f.p(x + k * .85, 3.95, .45), f.p(x, 4.95, -.75), f.p(x, 4.95, -.76), f.p(x + k * .85, 4.05, -.9)], ZK) for k in (-1, 1)]; h.slope([f.p(x - .85, 3.95, .45), f.p(x + .85, 3.95, .45), f.p(x, 4.95, -.75), f.p(x, 4.95, -.75)], ZK)
    vin(r, (1.6, 4.9, 8.2), .9, 2.1, .9, 2, 2, W); vin(r, (3.3, 6.6), 2.8, 4.1, .9, 1, 2, W); r.window(1.5, 2.9, 4.6, .9, 1, 2, W); slut(h)
    # ================= southern half, west side
    WL = LineString([(63.3, -411.6), (88.1, -455.6), (105, -489.2)]); EL = LineString([(64.9, -395), (75.7, -412), (80.9, -422.9), (88.5, -437.6), (104.7, -470)]); wp = lambda s: WL.interpolate(s).coords[0]; ep = lambda s: EL.interpolate(s).coords[0]
    def ve(n, s0, s1): h = ny(n); L = math.dist(wp(s0), wp(s1)); return h, Q(wp(s1), wp(s0)), L, (lambda s: (s1 - s) / (s1 - s0) * L)
    def oe(n, s0, s1): h = ny(n); L = math.dist(ep(s0), ep(s1)); return h, Q(ep(s0), ep(s1)), L, (lambda s: (s - s0) / (s1 - s0) * L)
    def lys(h, f, x, e, r, d, t, w=.75, l=.95):                             # roof window: t = how far up the slope
        k = r / d; p = lambda u, a, o: f.p(x + u, e + k * a + o, -a); a0 = t * d; a1 = a0 + l * .75; h.quad([p(-w / 2 - .07, a0 - .07, .07), p(w / 2 + .07, a0 - .07, .07), p(w / 2 + .07, a1 + .07, .07), p(-w / 2 - .07, a1 + .07, .07)], DG); h.quad([p(-w / 2, a0, .1), p(w / 2, a0, .1), p(w / 2, a1, .1), p(-w / 2, a1, .1)], GLASS)
    skorst = lambda h, f, x, d, z0, z1, c, w=.55: h.block([f.p(x - w / 2, 0, -d + w / 2)[:2], f.p(x + w / 2, 0, -d + w / 2)[:2], f.p(x + w / 2, 0, -d - w / 2)[:2], f.p(x - w / 2, 0, -d - w / 2)[:2]][::-1], z0, z1, c, BL_)
    GY, TB = (.54, .345, .115), (.022, .020, .020); GRN = (.055, .080, .072)
    # ---- no. 34 at the end of the yard: yellow, white balcony, tall chimney; ivy-covered trees, hedges and gateposts towards the street
    h = ny('Frisegade 34'); a, b = (50.1, -417.0), (45.3, -406.1); q = Q(a, b); L = math.dist(a, b); f, r, bk, l = mur(h, q, 0, L, 0, 8.0, 0, 5.3, GU); tag(h, q, 0, L, 8.0, 5.3, 2.9, TILEB, GU); X = lambda u: (u - 545) / 225 * L
    vin(f, [X(u) for u in (568, 594, 625, 657, 690, 724)], 3.35, 4.55, .8, 2, 3, W, .06); vin(f, [X(u) for u in (590, 621, 652, 688)], .9, 2.15, .85, 2, 3, W, .06); doer(f, X(720), .1, 2.2, 1.3, W, .05, 1); f.box(X(611) - .28, X(611) + .28, 0, 9.6, GU, .55, 0); vin(r, (2.5, 5.5), 3.3, 4.5, .9, 2, 2, W); vin(r, (2.5, 5.5), .9, 2.1, .9, 2, 2, W)
    b0, b1 = X(622), X(745); f.box(b0, b1, 2.7, 2.85, (.40, .38, .35), 1.4, 0); f.box(b0, b1, 2.85, 3.75, (.66, .66, .64), 1.4, 1.34); [f.box(b0 + i * .22, b0 + i * .22 + .11, 2.62, 2.85, (.66, .66, .64), 1.42, 1.36) for i in range(int((b1 - b0) / .22))]; [f.box(x, x + .14, 0, 4.0, (.42, .36, .27), 1.38, 1.24) for x in (b0, (b0 + b1) / 2, b1 - .14)]; f.box(b0, b0 + .06, 2.85, 3.75, (.66, .66, .64), 1.4, 0); f.box(b1 - .06, b1, 2.85, 3.75, (.66, .66, .64), 1.4, 0); slut(h, ('Frisegade 34', 'kultur', 'attraction', (0, 0))); h.pois = []
    h = ny('hæk og stolper ved Frisegade 34'); gp = lambda s, d=0: (63.3 - .4797 * s - .8779 * d, -411.6 + .8779 * s - .4797 * d); haek(h, gp(.4, .6), gp(13.2, .6), 1.0, 1.55, 71); haek(h, gp(17.6, .6), gp(18.6, .6), 1.0, 1.5, 72)
    for s in (13.55, 17.25): v = gp(s, .4); R = [(v[0] + i, v[1] + j) for i, j in ((-.24, -.24), (.24, -.24), (.24, .24), (-.24, .24))]; h.block(R, 0, 1.6, GY, (.25, .24, .22)); h.block([(v[0] + i, v[1] + j) for i, j in ((-.05, -.05), (.05, -.05), (.05, .05), (-.05, .05))], 1.6, 1.85, BL_); h.block([(v[0] + i, v[1] + j) for i, j in ((-.12, -.12), (.12, -.12), (.12, .12), (-.12, .12))], 1.85, 2.15, (.55, .53, .42), BL_); h.parts.append(Polygon(R))
    for u, i in ((gp(12.0, 2.2), 0), (gp(17.6, 3.4), 1)):                   # trunks wrapped in ivy
        R = [(u[0] + .42 * math.cos(math.pi * j / 4), u[1] + .42 * math.sin(math.pi * j / 4)) for j in range(8)]; h.block(R, 0, 3.6, (.030, .050, .016)); g = haek(h, (u[0] - .3, u[1]), (u[0] + .3, u[1]), .6, 3.4, 81 + i, (.035, .062, .018), 30)
    h.trees = [(*gp(12.0, 2.2), 1.15), (*gp(17.6, 3.4), 1.05), (*gp(7.5, 3.4), 1.1), (*gp(3.0, 4.2), .9)]; h.parts.append(LineString([gp(.4, .6), gp(13.2, .6)]).buffer(.4)); slut(h); h.clear = unary_union([Polygon(_way(615806871)).buffer(.2), LineString([gp(0, .6), gp(18.6, .6)]).buffer(.3)])
    h.bins = 0
    v = h.face((52.7, -393.7), (43.5, -398.2))
    for i in range(7):                                                     # bins along the gable of no. 30
        o = (50.75 - i * .70, -393.75 - i * .382); R = [(o[0] + x * .9 - y * .44, o[1] + x * .44 + y * .9) for x, y in ((-.28, -.33), (.28, -.33), (.28, .33), (-.28, .33))]; h.block(R, .05, 1.0, (.030, .032, .034), (.045, .048, .05))
    # ---- no. 36: dark grey plaster, white windows, recessed door
    MK, SK = (.046, .046, .050), (.034, .034, .038); h, q, L, X = ve('Frisegade 36', 0, 10.0); f, r, b, l = mur(h, q, 0, L, 0, 8.4, 0, 6.35, MK); tag(h, q, 0, L, 8.4, 6.35, 3.0, TILE, MK, .15); f.rect(0, L, 0, .55, SK, .03); f.box(0, L, 6.0, 6.33, W, .1, 0)
    for s, n in ((1.5, 4), (5.6, 2), (8.55, 4)): f.window(X(s), 4.55, 5.8, .5 * n - .1, n, 2, W, .06); f.box(X(s) - .28 * n, X(s) + .28 * n, 4.45, 4.54, SK, .1, 0)
    for s in (1.55, 5.45): f.window(X(s), 1.15, 2.75, 2.1, 4, 2, W, .065); f.box(X(s) - 1.2, X(s) + 1.2, 1.03, 1.14, SK, .1, 0)
    x = X(9.05); f.rect(x - .66, x + .66, 0, 2.75, (.020, .022, .028), .03); f.rect(x - .5, x + .5, .4, 2.65, W, .045); [f.rect(x - .5 + i * .2, x - .488 + i * .2, .4, 2.65, (.4, .4, .4), .055) for i in range(1, 5)]; trappe(h, f, x, 1.3, .38, 2, (.30, .30, .30)); vin(r, (2.4, 5.6), 4.5, 5.7, 1.0, 2, 2, W); slut(h)
    # ---- no. 38: narrow, rose-beige
    RB_ = (.50, .385, .305); h, q, L, X = ve('Frisegade 38', 10.0, 14.6); f, r, b, l = mur(h, q, 0, L, 0, 8.4, 0, 6.5, RB_); tag(h, q, 0, L, 8.4, 6.5, 2.7, TILE, (.46, .44, .41), .1); f.rect(0, L, 0, .35, (.30, .29, .28), .03); f.box(0, L, 6.3, 6.5, (.33, .33, .33), .2, 0); f.window(X(11.6), 4.5, 5.85, 1.75, 4, 2, W, .06); f.window(X(13.7), 4.5, 5.85, .95, 2, 2, W, .06); f.window(X(11.7), 1.15, 2.65, 1.9, 4, 2, W, .06)
    x = X(13.75); f.rect(x - .55, x + .55, .3, 2.55, W, .05); f.rect(x - .4, x + .4, 1.1, 2.45, GLASS, .07); trappe(h, f, x, 1.3, .3, 2, (.36, .36, .35)); [f.box(x + .75, x + 1.05, z, z + .22, (.32, .33, .34), .14, 0) for z in (1.1, 1.36)]; slut(h)
    # ---- no. 40: yellow half-timbering, black posts, green windows and door, black gate
    def stolper(f, X, S, z1, sill, rail, w=.24): [f.rect(X(s) - w / 2, X(s) + w / 2, sill, z1, TB, .03) for s in S]; f.rect(0, f.L, sill - .05, sill + .16, TB, .035)
    h, q, L, X = ve('Frisegade 40', 14.6, 31.0); f, r, b, l = mur(h, q, 0, L, 0, 7.6, 0, 3.2, GY); tag(h, q, 0, L, 7.6, 3.2, 3.5, TILE, GY, .12); f.box(0, L, 2.8, 3.02, W, .12, 0); f.box(0, L, 3.02, 3.2, W, .24, 0); f.rect(0, L, 0, .22, (.05, .05, .05), .04); stolper(f, X, (17.45, 19.15, 21.0, 21.65, 23.2, 25.3, 27.2), 2.8, .27, 1); f.rect(X(27.3), X(17.3), .88, 1.03, TB, .032)
    for s in (18.3, 20.05, 22.3, 24.25, 26.25): f.rect(X(s) - .66, X(s) + .66, .98, 2.78, GRN, .04); f.window(X(s), 1.05, 2.72, 1.1, 2, 3, GRN, .06, .05)
    x = X(16.0); f.box(x - 1.0, x + 1.0, 0, 2.98, W, .1, 0); f.rect(x - .72, x + .72, .15, 2.35, GRN, .11); doer(f, x, .15, 2.32, 1.3, (.045, .085, .072), .115); f.rect(x - .7, x + .7, 2.42, 2.8, GLASS, .115); [f.rect(x + a, x + a + .04, 2.42, 2.8, W, .125) for a in (-.25, .22)]; f.label(x, 2.9, .2, .12, .115, '40', '#ffffff', '#20264d'); f.box(X(17.45) - .16, X(17.45) + .16, 2.5, 2.68, BL_, .5, 0)
    x = X(28.95); f.rect(x - 1.75, x + 1.75, 0, 2.95, TB, .035); [f.rect(x - 1.45 + i * .24, x - 1.43 + i * .24, .1, 2.7, (.065, .065, .068), .05) for i in range(13)]; f.rect(x - .02, x + .02, .1, 2.7, (.09, .09, .09), .055); [f.box(x + a - .16, x + a + .16, 0, .85, (.14, .14, .13), .38, 0) for a in (-1.7, 1.7)]; [lys(h, f, X(s), 3.2, 3.5, 3.8, .42) for s in (18.3, 20.0, 22.6, 25.2, 28.5)]; skorst(h, f, X(20.9), 3.8, 6.3, 7.4, (.30, .29, .27)); skorst(h, f, X(27.3), 3.8, 6.3, 7.5, (.30, .29, .27), .7); slut(h)
    # ---- no. 42: tall gable in half-timbering, then the long low wing with barred windows
    h, q, L, X = ve('Frisegade 42, gavlen', 31.0, 35.9); f, r, b, l = F = mur(h, q, 0, L, 0, 9.5, 0, 5.0, GY); sadel(h, q, 0, L, 0, 9.5, 5.0, 2.7, TILE, 'd', GY, .25, W); f.rect(0, L, 0, .3, (.045, .045, .045), .04); stolper(f, lambda s: s, (.12, 1.25, 2.45, 3.65, L - .12), 5.0, .32, 1); [f.rect(0, L, z, z + .2, TB, .035) for z in (.95, 2.72, 3.1, 4.85)]; f.poly([(.7, 5.9), (L - .7, 5.9), (L - .9, 6.1), (.9, 6.1)], TB, .035); f.rect(L / 2 - .12, L / 2 + .12, 5.0, 7.3, TB, .035)
    [(f.rect(x - .5, x + .5, z0 - .04, z1 + .04, GRN, .04), f.window(x, z0, z1, .82, 2, 3, GRN, .06, .05)) for x in (.68, 1.85, 3.05, 4.25) for z0, z1 in ((1.2, 2.65), (3.4, 4.6))]; [(l.rect(i * 1.5, i * 1.5 + .2, 0, 5.0, TB, .03), r.rect(i * 1.5, i * 1.5 + .2, 0, 5.0, TB, .03)) for i in range(7)]; slut(h)
    h, q, L, X = ve('Frisegade 42, længen', 35.9, 50.0); f, r, b, l = mur(h, q, 0, L, 0, 7.4, 0, 3.55, GY); tag(h, q, 0, L, 7.4, 3.55, 3.4, TILE, GY, .12); f.box(0, L, 3.12, 3.35, W, .1, 0); f.box(0, L, 3.35, 3.55, W, .22, 0); f.rect(0, L, 0, .45, (.035, .034, .036), .05)
    import random; R_ = random.Random(7); [f.box(i * .42 + .03, i * .42 + .38, z + .02, z + .2, tuple(round(v * R_.uniform(.7, 1.7), 3) for v in (.036, .035, .038)), .09, 0) for i in range(int(L / .42)) for z in (0, .21)]
    j = X(44.95); [f.rect(X(s) - .13, X(s) + .13, .45, 3.12, TB, .03) for s in (44.8, 43.7, 42.3, 40.8, 39.3, 38.1, 37.5, 36.2)]; f.rect(j, L, .45, .62, TB, .035); f.rect(j, L, 1.4, 1.58, TB, .033)
    for s in (47.8, 46.15, 43.0, 41.5, 38.7, 36.85): x = X(s); bue(f, x, 2.35, 2.92, .95, (.33, .21, .075), .16, .02); buet(f, x, 2.38, 2.88, .84, 3, 1, (.06, .05, .045), .14, 6, .03); [f.box(x - .4 + i * .2, x - .385 + i * .2, 2.36, 2.88, BL_, .1, .085) for i in range(5)]; f.box(x - .44, x + .44, 2.6, 2.62, BL_, .1, .085)
    [lys(h, f, X(s), 3.55, 3.4, 3.7, .42) for s in (44.3, 41.9, 39.6, 38.5, 37.4)]; skorst(h, f, X(38.2), 3.9, 6.7, 7.8, W, .7); f.box(X(49.75) - .05, X(49.75) + .05, 0, 3.4, (.30, .33, .36), .15, .05); slut(h)
    # ---- no. 44: white-washed, black windows, patched cracks
    HV, PA = (.60, .575, .55), (.36, .34, .31); h, q, L, X = ve('Frisegade 44', 50.0, 64.8); f, r, b, l = mur(h, q, 0, L, 0, 8.0, 0, 4.85, HV); tag(h, q, 0, L, 8.0, 4.85, 3.3, TILE, HV, .12); r.rect(0, 8, 0, 4.85, (.40, .39, .37), .01); f.box(0, L, 4.55, 4.85, HV, .14, 0); f.rect(0, L, 0, .12, (.12, .12, .12), .03)
    for s, z in ((64.0, .85), (62.2, .85), (56.5, 2.2)): x = X(s); f.window(x, z, z + 1.5, 1.0, 2, 3, (.018, .018, .02), .08); f.box(x - .6, x + .6, z - .1, z, (.03, .03, .035), .09, 0)
    x = X(60.2); f.rect(x - .6, x + .6, .1, 2.4, (.018, .012, .010), .04); doer(f, x, .15, 2.35, 1.05, (.035, .017, .013), .05); f.box(x + .95, x + 1.4, 1.35, 1.9, (.16, .17, .19), .18, 0)
    for P in ([(62.9, 2.6), (60.9, 2.55), (60.7, 2.75), (61.5, 2.95), (62.8, 2.85)], [(59.3, 4.5), (59.1, 4.5), (58.6, 2.9), (58.95, 2.9)], [(58.9, 2.9), (58.7, 2.95), (56.9, .95), (57.2, .95)], [(59.4, .75), (58.6, .7), (58.7, 1.2), (59.3, 1.15)], [(55.8, 2.2), (54.2, 1.1), (54.4, 1.0), (55.8, 1.9)]): p_ = [(X(s), z) for s, z in P]; a_ = sum(u[0] * v[1] - v[0] * u[1] for u, v in zip(p_, p_[1:] + p_[:1])); f.poly(p_ if a_ > 0 else p_[::-1], PA, .015)
    f.poly([(X(50.4), .9), (X(51.6), 1.1), (X(51.6), 1.2), (X(50.4), 1.0)][::-1], (.12, .12, .12), .02); [lys(h, f, X(s), 4.85, 3.3, 4.0, .3, .6, .7) for s in (62.3, 60.6, 56.0, 54.0)]; skorst(h, f, X(59.2), 4.0, 7.6, 8.7, W, .7); f.box(X(64.7) - .05, X(64.7) + .05, 0, 4.7, (.20, .21, .23), .15, .05); slut(h)
    # ---- no. 46: low and pale grey, black door
    LV, = (.47, .475, .495),; h, q, L, X = ve('Frisegade 46', 64.8, 75.4); f, r, b, l = mur(h, q, 0, L, 0, 7.6, 0, 3.25, LV); tag(h, q, 0, L, 7.6, 3.25, 3.0, TILEB, LV, .12); f.rect(0, L, 0, .32, (.030, .031, .036), .03); f.box(0, L, 3.05, 3.25, (.50, .46, .38), .14, 0)
    for s in (74.25, 70.3, 68.5, 66.4): x = X(s); buet(f, x, .95, 2.5, 1.02, 2, 3, W, .12, 6, .04); f.box(x - .62, x + .62, .83, .94, (.035, .036, .042), .1, 0)
    x = X(72.3); f.rect(x - .66, x + .66, .3, 2.6, (.016, .016, .018), .035); doer(f, x, .32, 2.55, 1.2, (.028, .028, .031), .045); trappe(h, f, x, 1.7, .32, 1, (.20, .20, .20), .5); kvist(h, f, X(68.2), 3.75, 1.95, 1.35, 1.9, W, (.10, .105, .12), -.35, 3, (.10, .105, .12)); [lys(h, f, X(s), 3.25, 3.0, 3.8, t, .55, .65) for s, t in ((73.0, .4), (74.0, .65))]; skorst(h, f, X(71.6), 3.8, 5.9, 6.8, (.28, .26, .23)); slut(h)
    # ---- no. 48 at the corner of Strandgade: ochre over a high cellar, white arched windows
    OG = (.56, .36, .125); HG = (.62, .61, .58); h, q, L, X = ve('Frisegade 48', 75.4, 88.05); D = 11.8; f, r, b, l = F = mur(h, q, 0, L, 0, D, 0, 5.75, OG)
    q_ = lambda x, d, z: (*q(x, d), z); [h.slope(p, TILEB) for p in ([q_(-.2, -.2, 5.7), q_(L, -.2, 5.7), q_(L, D / 2, 10.7), q_(3.6, D / 2, 10.7)], [q_(L, D + .2, 5.7), q_(-.2, D + .2, 5.7), q_(3.6, D / 2, 10.7), q_(L, D / 2, 10.7)], [q_(-.2, D + .2, 5.7), q_(-.2, -.2, 5.7), q_(3.6, D / 2, 10.7), q_(3.6, D / 2, 10.7)])]; r.poly([(0, 5.75), (D, 5.75), (D / 2, 10.7)], OG)
    for y in (f, l, b): y.rect(0, y.L, 0, .42, (.36, .37, .39), .04); y.box(0, y.L, 5.4, 5.75, HG, .18, 0); y.box(0, y.L, 1.5, 1.6, HG, .07, 0)
    def hvid(f, x): bue(f, x, 2.75, 5.0, 1.55, HG, .26, .07); buet(f, x, 2.88, 4.82, 1.12, 2, 2, W, .2, 6, .08); f.box(x - .92, x + .92, 2.62, 2.76, HG, .14, 0); [f.box(x + a - .09, x + a + .09, 2.48, 2.62, HG, .1, 0) for a in (-.75, .75)]
    [hvid(f, X(s)) for s in (76.75, 79.25, 81.7, 84.15, 86.6)]; [buet(f, X(s), .5, 1.25, 1.1, 2, 1, W, .16, 6, .04) for s in (76.6, 79.15, 84.15, 86.6)]; [hvid(l, x) for x in (2.2, 5.0, 7.8, 10.2)]; [buet(l, x, .5, 1.25, 1.1, 2, 1, W, .16, 6, .04) for x in (2.2, 7.8)]; x = X(81.7); bue(f, x, 0, 1.4, 1.25, (.075, .08, .09), .2, .05); [f.rect(x - .6 + i * .15, x - .59 + i * .15, .05, 1.2, (.14, .15, .165), .06) for i in range(9)]
    for a in (-.95, .85): f.box(x + a, x + a + .06, .55, .62, BL_, .7, .05); f.box(x + a, x + a + .06, 0, .6, BL_, .7, .64)
    [lys(h, f, X(s), 5.72, 4.97, D / 2, t, w) for s, t, w in ((76.9, .32, .9), (79.4, .32, .7), (81.1, .32, .7), (84.3, .3, .8), (78.6, .7, .6), (80.9, .7, .6))]; f.box(X(75.6), X(75.6) + .1, 0, 5.5, (.30, .33, .36), .16, .05); slut(h)
    # ================= southern half, east side
    OB, ZN = B(.38, .135, .078), (.19, .205, .215); h, q, L, X = oe('Frisegade 33-37', 0, 19.0)
    # ---- nos. 33-37: orange brick flats with a glazed stair bay
    h, q = (H.pop(), None)[0:2] if 0 else (h, q); D = 9.2; f, r, b, l = mur(h, q, 0, L, 0, D, 0, 3.95, OB); tag(h, q, 0, L, D, 3.95, 4.5, TILE, OB, .18); f.rect(0, L, 0, .3, (.42, .41, .39), .03); f.box(0, L, 3.8, 3.95, ZN, .2, .05)
    for s0, s1 in ((.6, 2.4), (3.7, 5.5)): f.rect(X(s0), X(s1), .35, 3.8, (.66, .66, .64), .03)
    def fransk(x, w, k=2): f.window(x, .55, 2.25, w, k, 2, W, .07, .05); f.box(x - w / 2 - .06, x + w / 2 + .06, 1.18, 1.22, BL_, .15, .1); [f.box(x - w / 2 + i * .11, x - w / 2 + i * .11 + .02, .55, 1.2, BL_, .14, .11) for i in range(int(w / .11) + 1)]
    for s, w, k in ((1.5, .95, 2), (4.65, .95, 2), (7.35, .95, 2), (14.6, .95, 2), (17.35, 1.55, 3)): x = X(s); fransk(x, w, k); f.window(x, 3.0, 3.78, w + .1, max(1, k - 1), 1, ZN, .08, .05); lys(h, f, x, 3.95, 4.5, D / 2, .12, w + .1, 1.0)
    f.window(X(12.5), 1.05, 2.0, .55, 1, 1, W, .07); lys(h, f, X(12.4), 3.95, 4.5, D / 2, .12, .7); x = X(10.15); w = 2.25; zt = 5.6; P = [(x + w / 2 * math.cos(math.pi * i / 10), zt - .95 + .95 * math.sin(math.pi * i / 10)) for i in range(11)]
    f.rect(x - w / 2, x + w / 2, 0, zt - .95, ZN, .06); f.poly(P, ZN, .06); f.rect(x - w / 2 + .12, x + w / 2 - .12, .05, zt - .98, W, .075); f.poly([(x + (a - x) * .88, zt - 1.0 + (z - zt + .95) * .86) for a, z in P], W, .075); [h.quad([f.p(*u, .06), f.p(*v, .06), f.p(*v, -2.4), f.p(*u, -2.4)][::k], ZN) for u, v in zip(P, P[1:]) for k in (1, -1)]
    for a0, a1 in ((-.92, -.42), (.42, .92)): [f.rect(x + a0, x + a1, z0, z1, GLASS, .09) for z0, z1 in ((.15, 2.3), (2.6, 3.4), (3.48, 4.3), (4.38, 4.75))]
    f.rect(x - .34, x + .34, 2.6, 4.2, (.72, .72, .70), .09); f.rect(x - .34, x + .34, 4.3, 5.2, GLASS, .09); f.rect(x - .32, x + .32, .15, 2.3, (.62, .62, .61), .09); f.rect(x - .1, x + .1, .6, 2.0, GLASS, .1); f.label(x + .6, 2.45, .3, .16, .1, '37', '#3a3a3a'); vin(l, (2.5, 6.5), .9, 2.2, 1.1, 2, 2, W); skorst(h, f, X(8.2), 4.6, 8.0, 8.9, ZN, .5); slut(h)
    # ---- no. 39: cream, tiled mansard with zinc dormers
    CM = (.66, .61, .48); h, q, L, X = oe('Frisegade 39', 19.0, 31.2); D = 9.0; f, r, b, l = mur(h, q, 0, L, 0, D, 0, 2.85, CM); f.box(0, L, 2.68, 2.88, CM, .16, 0); f.rect(0, L, 0, .4, (.60, .56, .45), .03); I = lambda x, d, z: (*q(x, d), z); h.slope([I(0, -.25, 2.8), I(L, -.25, 2.8), I(L, 1.55, 5.45), I(0, 1.55, 5.45)], TILE); h.slope([I(L, D + .25, 2.8), I(0, D + .25, 2.8), I(0, D - 1.55, 5.45), I(L, D - 1.55, 5.45)], TILE); h.lid([q(0, 1.5), q(L, 1.5), q(L, D - 1.5), q(0, D - 1.5)], 5.45, (.09, .095, .10), True); f.box(0, L, 5.4, 5.52, (.13, .135, .14), -1.45, -1.7); [g.poly([(-.1, 2.85), (D + .1, 2.85), (D - 1.5, 5.5), (1.5, 5.5)], (.52, .50, .46)) for g in (r, l)]
    for s in (20.0, 21.6, 23.1, 24.6, 26.1, 27.7): f.window(X(s), 1.05, 2.35, .9, 2, 3, W, .07); f.box(X(s) - .52, X(s) + .52, .95, 1.05, CM, .09, 0)
    [spidskvist(h, f, X(s), 3.35, 1.15, 1.5, 1.4) for s in ()]; [kvist(h, f, X(s), 3.4, 1.15, 1.25, 1.5, W, ZN, -.35, 2, ZN) for s in (21.0, 23.2, 25.4, 27.6)]; x = X(29.7); f.rect(x - .55, x + .55, .55, 2.6, (.45, .37, .25), .03); doer(f, x, .55, 2.5, .85, W, .045, 1); trappe(h, f, x, 1.4, .55, 3, (.42, .41, .39)); slut(h)
    # ---- no. 41: white, gabled dormers, light blue arched gate
    LB = (.145, .275, .37); h, q, L, X = oe('Frisegade 41', 31.2, 47.7); D = 8.4; WW = (.68, .68, .67); f, r, b, l = mur(h, q, 0, L, 0, D, 0, 3.35, WW); tag(h, q, 0, L, D, 3.35, 4.3, TILE, (.55, .54, .51), .15); f.box(0, L, 3.1, 3.35, WW, .16, 0); f.rect(0, L, 0, .75, (.56, .57, .58), .02)
    for s in (34.9, 36.55, 38.35, 39.95, 41.65, 43.3): x = X(s); buet(f, x, 1.3, 2.85, .92, 2, 3, W, .14, 6, .04); f.box(x - .55, x + .55, 1.18, 1.3, (.40, .41, .42), .09, 0); f.rect(x - .55, x + .55, .2, .62, (.36, .37, .38), .03); f.window(x, .24, .58, .85, 2, 1, W, .05, .04)
    for s in (34.8, 37.6, 40.6, 43.4): x = X(s); kvist(h, f, x, 3.85, 1.15, 1.2, 1.8, W, ZN, -.3, 2, ZN); u = [f.p(x - .72, 5.0, -.15), f.p(x + .72, 5.0, -.15), f.p(x, 5.42, -.15)]; f.poly([(x - .72, 5.0), (x + .72, 5.0), (x, 5.42)], W, -.16); [h.quad([p, u[2], f.p(x, 5.42, -2.1), f.p(e, 5.0, -2.1)][::k], ZN) for p, e in ((u[0], x - .72), (u[1], x + .72)) for k in (1, -1)]
    x = X(33.05); bue(f, x, .8, 2.9, 1.05, (.50, .51, .52), .12, .025); doer(f, x, .85, 2.4, .85, W, .035); f.rect(x - .42, x + .42, 2.45, 2.75, GLASS, .04); trappe(h, f, x, 1.3, .82, 4, (.44, .43, .41), .28); [f.box(x + a, x + a + .04, .8, 1.55, BL_, .95, .9) for a in (-.75, .71)]; [f.box(x + a, x + a + .04, 1.5, 1.55, BL_, .95, 0) for a in (-.75, .71)]
    x = X(46.1); bue(f, x, 0, 2.85, 2.5, (.42, .43, .44), .62, .02); bue(f, x, 0, 2.78, 2.36, LB, .56, .03); f.box(x - 1.18, x + 1.18, 2.16, 2.26, (.24, .40, .50), .08, 0); [f.poly([(x + .2 * math.cos(t), 2.3 + .1 * math.sin(t)), (x + 1.0 * math.cos(t - .07), 2.3 + .4 * math.sin(t - .07)), (x + 1.0 * math.cos(t + .07), 2.3 + .4 * math.sin(t + .07))], GLASS, .05) for t in [math.pi * (i + .5) / 9 for i in range(9)]]
    f.rect(x - .02, x + .02, 0, 2.16, (.07, .15, .21), .05); [f.rect(x + a, x + a + .82, z0, z1, (.115, .225, .31), .045) for a in (-1.0, .18) for z0, z1 in ((.2, .7), (.85, 1.35), (1.5, 2.0))]; slut(h)
    # ---- no. 43: red half-timbered merchant's warehouse, upper floor jettied
    RD, RT_, RS = (.27, .048, .034), (.19, .030, .023), (.155, .019, .016); h, q, L, X = oe('Frisegade 43', 47.7, 71.4); D = 9.0; f, r, b, l = mur(h, q, 0, L, .25, D, 0, 2.85, RD); F2 = mur(h, q, 0, L, 0, D, 2.85, 5.6, RD); g = F2[0]; tag(h, q, 0, L, D, 5.6, 4.9, (.20, .070, .036), RT_, .3); h.quad([f.p(0, 2.85, 0), f.p(L, 2.85, 0), f.p(L, 2.85, .25), f.p(0, 2.85, .25)], (.07, .012, .010)); f.rect(0, L, 0, .3, (.16, .145, .13), .05)
    n = 37; [(f.rect(i * L / n - .07, i * L / n + .07, .3, 2.6, RT_, .025), g.rect(i * L / n - .07, i * L / n + .07, 3.05, 5.4, RT_, .025)) for i in range(n + 1)]; [f.rect(0, L, z, z + .14, RT_, .028) for z in (.3, 1.1)]; g.box(0, L, 2.85, 3.05, RT_, .06, 0); g.rect(0, L, 3.55, 3.68, RT_, .028); g.rect(0, L, 5.3, 5.6, RT_, .03); f.box(0, L, 2.62, 2.8, RT_, .08, 0); [f.box(i * L / n - .08, i * L / n + .08, 2.68, 2.85, RT_, .32, 0) for i in range(n + 1)]
    for y in (r, F2[1], l, F2[3]): z0, z1 = (0, 2.85) if y in (r, l) else (2.85, 5.6); [y.rect(i * .95, i * .95 + .14, z0, z1, RT_, .02) for i in range(10)]
    def lem(f, x, z0, z1, w): f.box(x - w / 2, x + w / 2, z0, z1, RS, .06, 0); [f.rect(x - w / 2, x + w / 2, z, z + .05, (.03, .02, .02), .07) for z in (z0 + .12, z1 - .17)]; f.rect(x - .09, x + .09, (z0 + z1) / 2 - .1, (z0 + z1) / 2 + .12, (.05, .02, .02), .068)
    def vl(f, s, z0, z1): x = X(s); f.rect(x - .62, x + .62, z0 - .08, z1 + .08, RT_, .035); f.window(x, z0, z1, 1.05, 2, 1, (.16, .03, .022), .08, .04); lem(f, x - .98, z0 - .1, z1 + .1, .64); lem(f, x + .98, z0 - .1, z1 + .1, .64)
    [vl(g, s, 3.85, 4.75) for s in (52.6, 55.7, 58.9, 64.7, 68.0)]; [vl(f, s, 1.4, 2.3) for s in (52.7, 55.8, 58.9)]; g.window(X(62.1), 3.75, 4.8, .5, 2, 3, (.12, .03, .025), .04, .035)
    for s in (61.7, 64.9): [lem(f, X(s) + a, 1.35, 2.35, .7) for a in (-.36, .36)]
    x = X(49.45); f.rect(x - .62, x + .62, .2, 2.45, RT_, .035); f.rect(x - .5, x + .5, .25, 2.35, (.33, .035, .028), .045); [f.rect(x - .5 + i * .2, x - .49 + i * .2, .25, 2.35, RS, .05) for i in range(1, 5)]; x = X(67.9); f.rect(x - 1.0, x + 1.0, .1, 2.5, RT_, .035); f.rect(x - .85, x + .85, .15, 2.4, RS, .045); [f.rect(x - .85 + i * .21, x - .84 + i * .21, .15, 2.4, (.09, .012, .010), .05) for i in range(1, 9)]
    g.box(0, L, 5.38, 5.5, (.17, .18, .19), .42, .3); [g.box(X(s), X(s) + .1, -2.8, 0, (.30, .33, .36), .1, 0) for s in ()]; [(g.box(X(s), X(s) + .09, .1, 5.5, (.30, .33, .36), .16, .07)) for s in (65.9,)]; p = f.p(.4, 0, -4.4)[:2]; h.block([(p[0] - .03, p[1] - .03), (p[0] + .03, p[1] - .03), (p[0] + .03, p[1] + .03), (p[0] - .03, p[1] + .03)], 10.4, 11.6, BL_); [h.quad([(p[0], p[1], 11.2), (p[0] + .75, p[1] - .2, 11.2), (p[0] + .6, p[1] - .16, 11.55), (p[0], p[1], 11.55)][::k], W) for k in (1, -1)]; slut(h)
    # ---- no. 45: brick over a white shop floor, the local history archive of Museum Falsters Minder
    R4, GB_, PH = B(.27, .092, .062), (.185, .175, .125), (.60, .58, .55); GT = (.060, .092, .068); h, q, L, X = oe('Lokalhistorisk Arkiv, Museet Falsters Minder', 71.4, 84.9); D = 10.6; f, r, b, l = mur(h, q, 0, L, 0, D, 0, 7.3, R4); tag(h, q, 0, L, D, 7.3, 4.1, SLATE, (.42, .40, .37), .12); r.rect(0, D, 0, 7.3, (.42, .40, .37), .01); f.rect(0, L, 0, 3.4, PH, .04); f.rect(0, L, 0, .25, (.13, .125, .12), .05)
    f.box(0, L, 3.85, 3.98, (.10, .07, .055), .12, 0); f.box(0, L, 3.98, 4.12, (.10, .07, .055), .2, 0); f.box(0, L, 6.75, 6.85, (.10, .07, .055), .1, 0); [f.box(i * .3 + .05, i * .3 + .2, 6.85, 7.0, R4, .16, 0) for i in range(int(L / .3))]; f.box(0, L, 7.0, 7.3, (.10, .07, .055), .28, 0)
    for s, w in ((73.55, 1.5), (76.0, 1.0), (78.1, 1.0), (80.2, 1.0), (82.75, 1.05)):
        x = X(s); bue(f, x, 4.2, 6.2, w + .75, GB_, .22, .05); [f.box(x + a * (w / 2 + .3) - .16, x + a * (w / 2 + .3) + .16, z, z + .22, GB_, .09, 0) for a in (-1, 1) for z in (4.25, 5.0, 5.75)]; f.box(x - .14, x + .14, 5.95, 6.35, GB_, .1, 0); buet(f, x, 4.3, 5.92, w, 3 if w > 1.2 else 2, 2, W, .14, 6, .065)
    x = X(73.55); f.rect(x - 1.35, x + 1.35, 0, 2.95, (.50, .48, .45), .05); f.rect(x - 1.15, x + 1.15, .05, 2.8, GT, .06); [f.rect(x - 1.15 + i * .19, x - 1.14 + i * .19, .05, 2.8, (.03, .05, .036), .07) for i in range(1, 12)]; f.rect(x - .02, x + .02, .05, 2.8, (.02, .03, .024), .075)
    for s, t in ((75.95, 0), (80.35, 1)):
        x = X(s); f.rect(x - .95, x + .95, .3, 3.0, (.50, .48, .45), .05); f.rect(x - .8, x + .8, .4, 2.85, GT, .06); f.rect(x - .72, x + .72, .48, 2.77, GLASS, .07); f.rect(x - .3, x + .38, .85, 2.1, (.62, .62, .60), .08); f.rect(x + .05 if not t else x - .2, x + .33 if not t else x + .3, 1.75, 2.0, (.50, .10, .05) if not t else (.35, .40, .45), .09); [f.rect(x - .22 + i * .19, x - .1 + i * .19, .95 + j * .25, 1.13 + j * .25, (.16, .16, .17) if not t else (.30, .27, .22), .09) for i in range(3) for j in range(3)]
        t and f.rect(x + .45, x + .7, .5, 1.6, (.12, .30, .40), .08)
    f.label(X(75.95), 2.42, 1.35, .2, .1, 'Museet Falsters Minder', '#ffffff'); x = X(78.1); f.rect(x - .85, x + .85, .2, 3.0, (.50, .48, .45), .05); f.rect(x - .75, x + .75, .3, 2.9, (.19, .075, .028), .06); f.rect(x - .65, x + .15, .45, 2.2, GLASS, .07); f.rect(x + .3, x + .68, .45, 2.2, GLASS, .07); f.rect(x - .65, x + .68, 2.35, 2.82, GLASS, .07); f.rect(x - .66, x + .16, 1.05, 1.15, (.19, .075, .028), .08); f.label(x, 2.68, 1.2, .13, .09, 'Falsters egnshistoriske', '#ffffff'); f.label(x, 2.5, .5, .15, .09, 'Arkiv', '#ffffff'); f.label(x + .49, 1.75, .36, .1, .09, 'aktuelt', '#ffffff'); trappe(h, f, x, 1.9, .28, 2, (.40, .38, .34))
    x = X(82.75); f.rect(x - .95, x + .95, .1, 3.0, (.50, .48, .45), .05); f.rect(x - .75, x + .75, .3, 2.85, GT, .06); doer(f, x, .32, 2.35, 1.3, (.075, .115, .085), .065); f.rect(x - .65, x + .65, 2.45, 2.78, GLASS, .075); f.rect(x - .32, x - .02, 1.45, 1.95, W, .09); trappe(h, f, x, 1.9, .3, 2, (.40, .38, .34)); f.label(X(78.1), 3.2, 5.2, .26, .05, 'MERCEDES-BENZ', '#aaa59c')
    for s in (76.6, 79.6): x = X(s); kvist(h, f, x, 7.75, 1.5, 1.35, 1.8, (.45, .46, .40), (.16, .20, .19), -.4, 4, (.16, .20, .19)); f.poly([(x - .95, 9.05), (x + .95, 9.05), (x, 9.5)], (.16, .20, .19), -.25); [h.quad([f.p(e, 9.05, -.25), f.p(x, 9.5, -.25), f.p(x, 9.5, -2.4), f.p(e, 9.05, -2.4)][::k], (.16, .20, .19)) for e in (x - .95, x + .95) for k in (1, -1)]
    LP = (.60, .59, .56)
    for P in ([(3.9, 5.7), (5.4, 5.8), (5.3, 7.2), (3.8, 7.1)], [(3.0, 7.5), (3.9, 7.1), (4.0, 7.25), (3.1, 7.8)], [(1.5, 5.3), (3.9, 5.75), (3.9, 5.85), (1.5, 5.4)], [(3.6, 4.6), (3.75, 4.6), (4.2, 5.75), (3.95, 5.75)], [(7.6, .5), (8.2, .5), (8.0, 2.9), (7.5, 3.0)], [(7.2, 3.9), (8.4, 4.0), (8.2, 5.3), (7.6, 5.0)], [(4.5, .4), (5.0, .4), (5.1, 1.9), (4.9, 1.9)], [(3.7, 2.8), (4.9, 1.9), (5.0, 2.0), (3.8, 3.0)], [(4.95, 1.9), (5.1, 1.9), (6.1, 2.8), (5.9, 2.9)]): r.poly(P, LP, .015)
    for i, (x0, z0, x1, z1) in enumerate(((1.6, 1.5, 2.0, .7), (1.6, 1.5, 2.3, 1.2), (2.4, 1.2, 2.5, .75), (2.7, 1.25, 2.65, .7), (2.7, .95, 3.1, 1.25), (2.7, .95, 3.1, .7), (3.3, 1.2, 3.35, .75), (3.3, 1.0, 3.9, 1.1), (3.9, 1.1, 3.6, .7))): d_ = math.dist((x0, z0), (x1, z1)); nx, nz = -(z1 - z0) / d_ * .035, (x1 - x0) / d_ * .035; p_ = [(x0 - nx, z0 - nz), (x1 - nx, z1 - nz), (x1 + nx, z1 + nz), (x0 + nx, z0 + nz)]; r.poly(p_, (.10, .24, .13), .02)
    slut(h, ('Lokalhistorisk Arkiv, Museet Falsters Minder', 'kultur', 'museum', f.p(X(78.1), 0, 2.0)[:2]))
    return H

TREES = {2321029647: 0, 2321031160: 0, 2321031170: 0, 2321031255: 0, 2321031185: .4, 2321033292: 2.0, 2321034740: .5, 2321034763: .45, 2321034773: .5, 2321037331: 0, 2321032948: 0, **dict.fromkeys((2321031989, 2321032006, 2321032028, 2321032044, 2321032055, 2321032097, 2321032144, 2321032177, 2321032237, 2321032346, 2321032417, 2321032470, 2321032509, 2321032526, 2321032539, 2321032546, 2321032552, 2321032558, 2321032568, 2321032618, 2321032632, 2321032640, 2321032656, 2321032701, 2321032724, 2321032733, 2321032800, 2321032826, 2321032845, 2321032862, 2321032880, 2321032764, 2321032795, 2321032805, 2321032819, 2321032872, 2321033037, 2321033134), 0)}         # 0 = no longer there; the big chestnut on Kirkepladsen
LAWNS = [Polygon([(90.2, -251.2), (96.1, -276.4), (110.6, -274.8), (110, -249.6)]), Polygon([(113.6, -249.6), (151, -247.6), (151, -264), (114, -266.2)]), Polygon([(97.6, -284.4), (107.5, -281.6), (112, -283.4), (116.5, -290.8), (117.6, -326), (102.2, -300.2)])]

HOUSES = jernbanegade() + oestergaagade() + hollandsgaard() + langgade() + slotsgade() + faergestraede() + kongensgade() + nygade() + raadhusstraede() + storekirkestraede() + klosterstraede() + klosterstraede2() + frisegade() + lidl() + mettef() + havnepladsen() + vestergade() + slotsbryggen() + frisegade_syd() + enighedsvej.build(sys.modules[__name__]) + gaabensevej.build(sys.modules[__name__]) + kraghave.build(sys.modules[__name__])
# ways through to the car parks and yards behind the houses: kept open through the old block, and drawn as paths
LANES = [([(185.7, -145.2), (186.9, -134.2), (186.4, -132.0), (191.0, -98.6)], 2.0), ([(320.9, -186.2), (325.2, -175.2), (324.2, -171.3), (322.3, -168.5)], 1.7), ([(438.9, -244.2), (434.4, -254.2), (424.5, -265.5), (419.6, -272.0), (414.2, -287.7)], 1.6)] + [([(51.2, -49.2), (55.2, -48.0), (74.6, -41.9), (79.0, -37.0), (80.5, -33.0)], 2.0)]
LANES += [([(-12.5, -162.6), (-10.4, -162.35), (-.45, -161.0), (3.5, -162.0)], 2.0)]
YARDS = [(LANES[3][0], 5, (124, 119, 113)), (LANES[0][0], 6, (124, 119, 113)), (LANES[1][0], 6, (124, 119, 113)), ([(438, -246), (430, -258), (416, -266), (412, -284)], 13, (126, 116, 108))]
YARDS += [([(78.5, 49), (76.5, 57.5)], 6.5, (124, 119, 113)), ([(74.5, 39.2), (72.5, 35.5)], 4.5, (118, 116, 113)), ([(136.8, 53), (138, 47)], 5, (124, 119, 113))]
_g = nyg(127.5, 1); _h = nyg(152.2, 1); _i = nyg(50.95, -1)          # Nygade: gateway in no. 21-23, drive by LOOP, gateway in the ochre house
LANES += [([(_g[0] - 2.6, _g[1] - 3.1), (_g[0] + 9.6, _g[1] + 11.6), (_g[0] + 13, _g[1] + 15.6)], 1.9), ([(_h[0] - 2.6, _h[1] - 3.1), (_h[0] + 8, _h[1] + 9.6), (_h[0] + 21, _h[1] + 25)], 2.4), ([(_i[0] + 2.6, _i[1] + 3.1), (_i[0] - 6.6, _i[1] - 7.9), (_i[0] - 9.6, _i[1] - 11.6)], 1.7)]
YARDS += [([(_g[0] + 11, _g[1] + 13.5), (_g[0] + 17, _g[1] + 9)], 5, (124, 119, 113)), ([(_h[0] + 3, _h[1] + 3.6), (_h[0] + 21, _h[1] + 25)], 6, (118, 116, 113)), ([(_i[0] - 8.5, _i[1] - 10.2), (_i[0] - 11, _i[1] - 13)], 3.5, (124, 119, 113))]
_y = lambda s, d: (nyg(s, 1)[0] + .638 * d, nyg(s, 1)[1] + .770 * d); YARDS += [([_y(24, 11), _y(60, 17), _y(85, 20), _y(113, 21), _y(143, 17)], 9, (121, 117, 111))]        # paved back yards (guessed)
# Raadhusstraede: gateway into the courtyard of the brick building, and the drive to the car park behind the concrete wing
LANES += [([(91.3, -203.4), (93.6, -196.6), (95.6, -190.2), (99.5, -184.5)], 1.9), ([(113.5, -198.6), (121.5, -201.6), (131, -205.2), (143, -209.8)], 1.9)]
YARDS += [([(95.6, -190), (99.3, -183.5)], 4, (118, 116, 113)), ([(131, -204.5), (148, -212)], 5, (112, 111, 110))]
# Klosterstraede: the gateway in no. 16 and the way in beside it, both to the car park behind; the entrance to the monastery court
LANES += [([(104.4, -320.6), (101.75, -322.15), (91.4, -328.25), (88.5, -330)], 1.9), ([(108.4, -324.8), (103.7, -326.4), (95.4, -330.8), (88, -333)], 1.9), ([(121, -336.6), (126, -336.4), (134, -336)], 1.9)]
YARDS += [([(107, -325.6), (95, -331), (72, -330)], 5, (112, 111, 110)), ([(70, -326), (74, -338)], 6, (112, 111, 110)), ([(121, -336.6), (150, -335.5)], 3, (121, 117, 111)), ([(139.5, -334), (139.5, -296)], 9, (121, 117, 111)), ([(92, -279.8), (116, -278.8)], 2.6, (112, 110, 106)), ([(123, -361.5), (98, -374), (76, -388)], 6.5, (121, 112, 108)), ([(86, -275.4), (20, -286)], 2.6, (112, 110, 106))]
# Klosterstraede south: the drive and the footpath to the car park behind nos. 26-34, and the lawn on the corner of Voldgade
LANES += [([(153.3, -412.3), (147.0, -413.7), (134, -417.6), (123.5, -419.4)], 2.0)]
YARDS += [([(152.5, -413.5), (146, -414.8), (124, -421)], 4, (124, 119, 113)), ([(111, -404), (122, -424)], 7, (112, 111, 110))]
LAWNS += [Polygon([(173.8, -443.0), (188.2, -436.2), (199.5, -431.0), (203.5, -436.0), (196.5, -445.5), (189.0, -455.8), (181.5, -452.3)])]
# Frisegade: the gateway in no. 7 to the car park behind
LANES += [(frisegade.lane + [(18.5, -249.0), (28, -246.9)], 1.8)]
YARDS += [([frisegade.lane[1], (18.5, -249.0)], 4, (112, 111, 110)), ([(17, -249), (28.0, -248.5), (62, -243)], 9, (112, 111, 110))]
# parts of the mapped blocks that are open yards or lower than the block: nothing is put up there
CLEAR = [Polygon([(-18, -125), (14.5, -123), (14.5, -113.2), (26, -95), (26, -78.5), (-18, -78.5)]), Polygon([(41, -69.5), (63, -80), (72, -97), (72, -108), (58, -105), (45, -92)]), Polygon([(-15, -131), (18, -130), (18, -146), (22, -153), (22, -168), (12, -168), (12, -157), (1, -153), (-14, -154)]), Polygon([(-34, 4.2), (-24.4, 4.2), (-26.4, .7), (-25.8, -11.9), (-23.9, -29.2), (-24, -31.8), (-29, -31.8)])]
CLEAR += [Polygon(_way(i)).buffer(.1) for i in (615808345, 615805372, 615807738, 615804877, 615806341, 615806957, 615804867, 615804500, 615807249, 615808412, 615807326, 615806922, 615807095, 553338645, 553338646, 553338647, 553338648, 553338656, 553338655, 553338654, 553338653, 553338652, 553338651, 553338650, 553338649)]      # Kongensgade: detached houses, replaced whole
_o1 = lambda s, d: (nyg(s, 1)[0] + .638 * d, nyg(s, 1)[1] + .770 * d); CLEAR += [Polygon([_o1(22, 0), _o1(113, 0), _o1(113, 34), _o1(60, 26), _o1(22, 14)])]        # Nygade: low back yards, not a tall block behind the low houses
CLEAR += [Polygon([(80, -286), (88, -292), (92, -308), (103.5, -324), (90, -331), (80, -322), (80, -309), (78, -298)])]        # Klosterstraede: yards behind nos. 12-16
CLEAR += [Polygon(_way(i)).buffer(.1) for i in (615804983, 615804657, 387167461, 387167458)]        # Klosterstraede 26-40, 7 and 9: replaced whole
CLEAR += [Polygon(_way(615804580)).buffer(.1)]        # Frisegade 12 and the brick terrace: replaced whole
LANES += [([_MP(90.1, -3)] + MFL, 2.0), ([MFL[-1], (113.2, -86.8), (112.4, -82.6), (109, -79.8), (107.9, -78.2), (108.4, -72)], 1.9)]
YARDS += [([(112.3, -87), (110, -80), (108, -74)], 4.5, (112, 111, 110))]
CLEAR += [Polygon([(109.5, -84), (110.5, -92.2), (117, -93.2), (117, -84)])]
CLEAR += [Polygon([(92.7, -84), (99.5, -90.2), (109, -89.2), (116, -87), (116, -77), (106, -77), (92, -81)]), Polygon([(116, -80), (124, -76), (130, -75), (134.5, -77), (144, -76.5), (145.4, -89), (126, -93), (116, -90.8)])]        # yard and houses at the far end of the passage by MetteF
CLEAR += [Polygon(_way(i)).buffer(.1) for i in (381792059, 615804542)]        # Lidl and its trolley shelter
CLEAR += [Polygon(_way(i)).buffer(.1) for i in (615805966, 615805907, 615806150, 615805083, 615806265, 615805692, 302297153)]        # Havnepladsen: replaced whole
PAVED = [(Polygon([(-196, -5), (-165, -79), (-156, -126), (-157, -182), (-153, -208), (-141, -255), (-134, -281), (-121, -319), (-95, -383), (-76, -426), (-63, -455), (-80, -463), (-90, -520), (-150, -520), (-300, -200), (-330, 30), (-212, 30)]), (136, 133, 128)), (Polygon([(-134, -275), (-153, -205), (-156, -186), (-104, -186), (-100, -196), (-97, -250), (-60, -300), (-20, -400), (0, -432), (-20, -445), (-63, -455)]), (122, 118, 113))]        # the quay; yards along Havnepladsen
CLEAR += [Polygon(_way(i)).buffer(.1) for i in (615804270, 615804528, 615804910, 615806748)] + [Polygon([(-118, 56), (-92.3, 56), (-92.3, 71.2), (-118, 72)]), Polygon([(-126, 150), (-106.5, 150), (-97.5, 166), (-97.5, 198), (-104, 203), (-107.8, 212), (-107, 217.5), (-126, 213)])]        # Vestergade: garages, police station and low houses instead of tall blocks
YARDS += [([(-117.5, 99), (-117.5, 110)], 2.6, (92, 95, 100)), ([(-118, 127), (-90, 127)], 3.2, (112, 108, 101)), ([(-104, 118), (-90, 118), (-88, 136), (-104, 138)], 6, (118, 116, 113)), ([(-117, 55.5), (-94, 55.5)], 3.5, (112, 111, 110)), ([(-108, 160), (-103, 175), (-108, 205)], 6, (112, 111, 110))]
LAWNS += [Polygon([(-127, 99), (-124.8, 98), (-122.8, 146), (-125.2, 171.5), (-130.6, 169.9), (-129, 153), (-130.5, 152), (-126.6, 112)]), Polygon([(-131.5, 61.8), (-127.4, 61.5), (-126.6, 82), (-131.2, 82)]), Polygon([(-131, 199.5), (-147, 198.8), (-165, 203.5), (-165, 209.5), (-131.5, 215.5)]), Polygon([(-116.6, 114), (-105, 114), (-105, 122.8), (-116.2, 123.4)]), Polygon([(-116, 131), (-106, 131), (-106, 143.5), (-115.7, 143.8)])]
CLEAR += [Polygon([(13.5, -288), (24.7, -288), (24.7, -281), (15, -281)])]        # the gable of Frisegade 11 is the corner of Lille Kirkestraede
CLEAR += [Polygon(_way(i)).buffer(.1) for i in (615806105, 615806664, 615806871)]        # Frisegade, southern half: replaced whole
LANES += [([(59.0, -396.4), (56.2, -397.9), (51.5, -400.5)], 1.75), ([(11.9, -287.6), (6.5, -288.6), (0, -290), (-8, -291.4), (-64, -303), (-80, -307.3)], 1.6), ([(57.5, -393), (53, -395.8), (43, -400.4)], 1.5)]
YARDS += [([(57.6, -397.2), (52.5, -400.0), (51.0, -411.0)], 7, (121, 112, 108)), ([(57, -393), (43, -400)], 4.2, (121, 112, 108)), ([(63.5, -388.2), (72.8, -383.4)], 5, (124, 119, 113)), ([(105.5, -471.5), (116, -465.5)], 5.5, (136, 133, 128))]
CLEAR += [Polygon(_way(i)).buffer(.1) for i in (301195294, 301195293, 301195292, 492843362, 492843354, 615805842, 698045406, 615807642)] + [Polygon([(-120, 382.6), (-93, 382.6), (-93, 414.5), (-120, 414.5)])]        # Slotsbryggen: replaced whole
PAVED += [(Polygon([(-232, 407), (-234, 432), (-214, 434.5), (-194, 471), (-203, 485.5), (-186, 484.5), (-174, 489.5), (-104, 455), (-104, 446), (-110, 446), (-128, 452), (-145, 419), (-137, 415.5), (-104, 415.5), (-104, 404)]), (58, 58, 60)), (Polygon([(-91, 446), (-97, 446), (-97, 460), (-181, 503), (-204.5, 496), (-222, 505), (-310, 548), (-313, 560), (-296, 566), (-291, 556), (-246, 531), (-222, 520), (-202, 521.5), (-198, 528), (-84, 470), (-86, 462)]), (58, 58, 60)), (Polygon([(-111, 421.5), (-92, 421.5), (-91, 447), (-107.5, 447), (-109, 452), (-128, 452), (-118, 446), (-113, 437)]), (150, 148, 143)), (Polygon([(-82, 440), (-44, 443), (-44, 429), (-68, 428), (-68, 372), (-83, 372)]), (112, 110, 106))]
PAVED += gaabensevej.PAVED
ASFSTI = {112505929, 131551389, 80763192}        # paths that are asphalt like the quay around them, not gravel
ASFALT = [Polygon([(-122.5, 57), (-116.5, 57), (-115.5, 76), (-114, 96.5), (-119, 97.5), (-121, 90)]), Polygon([(-120, 97.5), (-114.6, 97.5), (-114.9, 111), (-119, 112)])]        # drawn as asphalt in the centre's ground mask: forecourts of the police station
import skolegade                                          # Skolegade and Realskolen, in their own file
HOUSES += skolegade.HOUSES; CLEAR += skolegade.CLEAR; PAVED += skolegade.YARDS; LAWNS += skolegade.LAWNS; ASFALT += [skolegade.YARD]; ASFSTI |= {553338670, 553435451}
import strandgade                                         # Strandgade with the corners of Brogade, in its own file
HOUSES += strandgade.HOUSES; CLEAR += strandgade.CLEAR; LANES += strandgade.LANES; YARDS += strandgade.YARDS; LAWNS += strandgade.LAWNS
import brogade                                            # the rest of Brogade, Bastebrostraede and the Toldbod Bar corner, in their own file
HOUSES += brogade.HOUSES; CLEAR += brogade.CLEAR; LANES += brogade.LANES; YARDS += brogade.YARDS; PAVED += brogade.PAVED; KLASSE, INGENTRAE = brogade.KLASSE, brogade.INGENTRAE
import trollestraede                                      # the lane between Strandgade and Frisegade, in its own file
HOUSES += trollestraede.HOUSES; CLEAR += trollestraede.CLEAR; YARDS += trollestraede.YARDS
import toldbodgade                                       # Jyske Bank, Havnepakhuset and the warehouse in Toldbodgade, in their own file
HOUSES += toldbodgade.HOUSES; CLEAR += toldbodgade.CLEAR; YARDS += toldbodgade.YARDS
import dronningensgade                                   # Dronningensgade and the east side of Torvet beside Helsam, in their own file
HOUSES += dronningensgade.HOUSES; CLEAR += dronningensgade.CLEAR; YARDS += dronningensgade.YARDS; LAWNS += dronningensgade.LAWNS; LANES += dronningensgade.LANES
import vestensborg                                       # Vestensborg Alle from Torvet to Engboulevarden with the flats at Groenttorvet, in their own file
HOUSES += vestensborg.HOUSES; CLEAR += vestensborg.CLEAR; YARDS += vestensborg.YARDS; LAWNS += vestensborg.LAWNS; LANES += vestensborg.LANES; ASFALT += vestensborg.ASFALT; PAVED += vestensborg.PAVED
import vestensborg2                                      # Vestensborg Alle from the bridge to Thorsensvej, in their own file
HOUSES += vestensborg2.HOUSES; CLEAR += vestensborg2.CLEAR; YARDS += vestensborg2.YARDS; LAWNS += vestensborg2.LAWNS; PAVED += vestensborg2.PAVED
import vestensborg3                                      # Vestensborg Alle from Thorsensvej to the green at Noerre Boulevard, in their own file
HOUSES += vestensborg3.HOUSES; CLEAR += vestensborg3.CLEAR; YARDS += vestensborg3.YARDS; LAWNS += vestensborg3.LAWNS; PAVED += vestensborg3.PAVED
import vestensborg4                                      # Vestensborg Alle from the green to Merkurs Plads, in their own file
HOUSES += vestensborg4.HOUSES; CLEAR += vestensborg4.CLEAR; YARDS += vestensborg4.YARDS; LAWNS += vestensborg4.LAWNS; PAVED += vestensborg4.PAVED
import vestensborg5                                      # Vestensborg Alle from Merkurs Plads to the ring road, in their own file
HOUSES += vestensborg5.HOUSES; CLEAR += vestensborg5.CLEAR; YARDS += vestensborg5.YARDS; LAWNS += vestensborg5.LAWNS; PAVED += vestensborg5.PAVED
import toemmergade                                       # Toemmergade with the silo and the flats at Sundbystraede, in their own file
HOUSES += toemmergade.HOUSES; CLEAR += toemmergade.CLEAR; YARDS += toemmergade.YARDS; LAWNS += toemmergade.LAWNS; PAVED += toemmergade.PAVED; ASFALT += toemmergade.ASFALT
import havnen                                            # Femoegade and Tankgade inside the harbour fence, in their own file
HOUSES += havnen.HOUSES; CLEAR += havnen.CLEAR; LAWNS += havnen.LAWNS; PAVED += havnen.PAVED; ASFALT += havnen.ASFALT
import nobel                                             # Nobelstraede, in its own file
HOUSES += nobel.HOUSES; CLEAR += nobel.CLEAR; LAWNS += nobel.LAWNS; ASFALT += nobel.ASFALT
import raadhusgaarden                                    # Raadhusgaarden, the car park with the music school and the job centre, in its own file
HOUSES += raadhusgaarden.HOUSES; CLEAR += raadhusgaarden.CLEAR; LAWNS += raadhusgaarden.LAWNS; ASFALT += raadhusgaarden.ASFALT
import rosen                                             # Rosenvaenget from Slotsgade to no. 20, in its own file
HOUSES += rosen.HOUSES; CLEAR += rosen.CLEAR; LAWNS += rosen.LAWNS; PAVED += rosen.PAVED; ASFALT += rosen.ASFALT
import stald                                             # Staldgaarden, the path to Engvej and Soehusstraede, in its own file
HOUSES += stald.HOUSES; CLEAR += stald.CLEAR; PAVED += stald.PAVED; KLASSE = {**KLASSE, **stald.KLASSE}
import engvej                                            # Engvej, Slotsgade 34-50 and the brick houses at the car park, in its own file
HOUSES += engvej.HOUSES; CLEAR += engvej.CLEAR; PAVED += engvej.PAVED; KLASSE = {**KLASSE, **engvej.KLASSE}
import voldgade                                          # Voldgade, in its own file
HOUSES += voldgade.HOUSES; CLEAR += voldgade.CLEAR; PAVED += voldgade.PAVED; LAWNS += voldgade.LAWNS; KLASSE = {**KLASSE, **voldgade.KLASSE}
import vendersgade                                       # Vendersgade and the first houses of Benzonsgade, in its own file
HOUSES += vendersgade.HOUSES; CLEAR += vendersgade.CLEAR; PAVED += vendersgade.PAVED; LAWNS += vendersgade.LAWNS; KLASSE = {**KLASSE, **vendersgade.KLASSE}
import markedsgade                                       # Markedsgade with the corner of Loeyesgade, in its own file
HOUSES += markedsgade.HOUSES; CLEAR += markedsgade.CLEAR; PAVED += markedsgade.PAVED; LAWNS += markedsgade.LAWNS
import loeyesgade                                        # Loeyesgade and Lollandsgade, in its own file
HOUSES += loeyesgade.HOUSES; CLEAR += loeyesgade.CLEAR; PAVED += loeyesgade.PAVED; LAWNS += loeyesgade.LAWNS
import hoejbrogade                                       # Hoejbrogade nos. 9-19 and Brovejen 12-14, in its own file
HOUSES += hoejbrogade.HOUSES; CLEAR += hoejbrogade.CLEAR; PAVED += hoejbrogade.PAVED; LAWNS += hoejbrogade.LAWNS
import benzonsgade                                       # Benzonsgade nos. 6-12 and the lay-by, in its own file
HOUSES += benzonsgade.HOUSES; CLEAR += benzonsgade.CLEAR; PAVED += benzonsgade.PAVED; LAWNS += benzonsgade.LAWNS
import brovejen                                          # Brovejen along the railway: carriageways, grass strip, lamps, noise barrier
HOUSES += brovejen.HOUSES; KLASSE = {**KLASSE, **brovejen.KLASSE}
import oesterbrogade                                     # Oesterbrogade east of the railway, from the ramp to Fromsgade, in its own file
HOUSES += oesterbrogade.HOUSES; CLEAR += oesterbrogade.CLEAR; PAVED += oesterbrogade.PAVED; LAWNS += oesterbrogade.LAWNS
import oesterbrogade2                                    # Oesterbrogade from Fromsgade to Ryesgade, in its own file
HOUSES += oesterbrogade2.HOUSES; CLEAR += oesterbrogade2.CLEAR; PAVED += oesterbrogade2.PAVED; LAWNS += oesterbrogade2.LAWNS
import oesterbrogade3                                    # Oesterbrogade from Ryesgade to no. 65, in its own file
HOUSES += oesterbrogade3.HOUSES; CLEAR += oesterbrogade3.CLEAR; PAVED += oesterbrogade3.PAVED; LAWNS += oesterbrogade3.LAWNS
import oesterbrogade4                                    # Oesterbrogade from no. 65 to Enighedsvej, in its own file
HOUSES += oesterbrogade4.HOUSES; CLEAR += oesterbrogade4.CLEAR; PAVED += oesterbrogade4.PAVED; LAWNS += oesterbrogade4.LAWNS
import oesterbrogade5                                    # Oesterbrogade east of Enighedsvej to no. 110, with V-Stedet and Enighedsvej 53, in its own file
HOUSES += oesterbrogade5.HOUSES; CLEAR += oesterbrogade5.CLEAR; PAVED += oesterbrogade5.PAVED; LAWNS += oesterbrogade5.LAWNS
import oesterbrogade6                                    # Oesterbrogade from no. 111/114 to Peter Freuchensvej and Groenlandsvej, in its own file
HOUSES += oesterbrogade6.HOUSES; CLEAR += oesterbrogade6.CLEAR; PAVED += oesterbrogade6.PAVED; LAWNS += oesterbrogade6.LAWNS
import oesterbrogade7                                    # Oesterbrogade from Peter Freuchensvej to the crossing with Vesterskovvej, with REMA 1000 and OK, in its own file
HOUSES += oesterbrogade7.HOUSES; CLEAR += oesterbrogade7.CLEAR; PAVED += oesterbrogade7.PAVED; LAWNS += oesterbrogade7.LAWNS
import fromsgade                                        # Fromsgade with Oestre Skole, in its own file
HOUSES += fromsgade.HOUSES; CLEAR += fromsgade.CLEAR; PAVED += fromsgade.PAVED; LAWNS += fromsgade.LAWNS
import monradsgade                                      # Monradsgade with the corners at Gedservej, in its own file
HOUSES += monradsgade.HOUSES; CLEAR += monradsgade.CLEAR; PAVED += monradsgade.PAVED; LAWNS += monradsgade.LAWNS
import frederik7                                         # Frederik VII's Gade with the corners at Gedservej, in its own file
HOUSES += frederik7.HOUSES; CLEAR += frederik7.CLEAR; PAVED += frederik7.PAVED; LAWNS += frederik7.LAWNS
import gedservej                                         # Gedservej's east side from Oesterbrogade to Fromsgade, in its own file
HOUSES += gedservej.HOUSES; CLEAR += gedservej.CLEAR; PAVED += gedservej.PAVED; LAWNS += gedservej.LAWNS
import sukker                                            # Gedservej's west side: the sugar factory and the edge of the cemetery, in its own file
HOUSES += sukker.HOUSES; CLEAR += sukker.CLEAR; PAVED += sukker.PAVED; LAWNS += sukker.LAWNS; TREES.update(sukker.TREES)
import gedservej2                                        # Gedservej from the cemetery corner eastwards, in its own file
HOUSES += gedservej2.HOUSES; CLEAR += gedservej2.CLEAR; PAVED += gedservej2.PAVED; LAWNS += gedservej2.LAWNS; TREES.update(gedservej2.TREES)
import gedservej3                                        # Gedservej from no. 93 to Classensgade, in its own file
HOUSES += gedservej3.HOUSES; CLEAR += gedservej3.CLEAR; PAVED += gedservej3.PAVED; LAWNS += gedservej3.LAWNS; TREES.update(gedservej3.TREES)
import rosen2                                            # Rosenvaenget from Skolegade to no. 22 and the library, in its own file
HOUSES += rosen2.HOUSES; CLEAR += rosen2.CLEAR; PAVED += rosen2.PAVED; LAWNS += rosen2.LAWNS; TREES.update(rosen2.TREES)
import lillekirke                                        # Lille Kirkestraede, in its own file
HOUSES += lillekirke.HOUSES; CLEAR += lillekirke.CLEAR; PAVED += lillekirke.PAVED; LAWNS += lillekirke.LAWNS; KLASSE = {**KLASSE, **lillekirke.KLASSE}
import ryesgade                                          # Ryesgade, in its own file
HOUSES += ryesgade.HOUSES; CLEAR += ryesgade.CLEAR; PAVED += ryesgade.PAVED; LAWNS += ryesgade.LAWNS
import neckel                                            # Neckelmannsgade, in its own file
HOUSES += neckel.HOUSES; CLEAR += neckel.CLEAR; PAVED += neckel.PAVED; LAWNS += neckel.LAWNS
import pontop                                            # Pontoppidansgade, in its own file
HOUSES += pontop.HOUSES; CLEAR += pontop.CLEAR; PAVED += pontop.PAVED; LAWNS += pontop.LAWNS
import gedservej4                                        # Gedservej from Classensgade to Enighedsvej, in its own file
HOUSES += gedservej4.HOUSES; CLEAR += gedservej4.CLEAR; PAVED += gedservej4.PAVED; LAWNS += gedservej4.LAWNS
import gedservej5                                        # Gedservej from Enighedsvej to Danmarksvej, in its own file
HOUSES += gedservej5.HOUSES; CLEAR += gedservej5.CLEAR; PAVED += gedservej5.PAVED; LAWNS += gedservej5.LAWNS
import gedservej6                                        # Gedservej from Danmarksvej to Vendsysselvej (Netto, DK Biler), in its own file
HOUSES += gedservej6.HOUSES; CLEAR += gedservej6.CLEAR; PAVED += gedservej6.PAVED; LAWNS += gedservej6.LAWNS
import gedservej7                                        # Gedservej from Vendsysselvej to Lindevaenget (the hall with Kikko, nos. 164-192), in its own file
HOUSES += gedservej7.HOUSES; CLEAR += gedservej7.CLEAR; PAVED += gedservej7.PAVED; LAWNS += gedservej7.LAWNS; TREES.update(gedservej7.TREES)
import gedservej8                                        # Gedservej from Lindevaenget to Prinsholmvej (Godthaabsvej's gardens, Oesterbroskolen's entrance, the hall no. 235), in its own file
HOUSES += gedservej8.HOUSES; CLEAR += gedservej8.CLEAR; PAVED += gedservej8.PAVED; LAWNS += gedservej8.LAWNS
import solvej                                            # Solvej from Oesterbrogade to Finsensgade, in its own file
HOUSES += solvej.HOUSES; CLEAR += solvej.CLEAR; PAVED += solvej.PAVED; LAWNS += solvej.LAWNS
import solvej2                                            # Solvej from Oesterbrogade to Finsensgade, in its own file
HOUSES += solvej2.HOUSES; CLEAR += solvej2.CLEAR; PAVED += solvej2.PAVED; LAWNS += solvej2.LAWNS
import oestrealle                                         # Oestre Alle from the roundabout to Solvej, in its own file
HOUSES += oestrealle.HOUSES; CLEAR += oestrealle.CLEAR; PAVED += oestrealle.PAVED; LAWNS += oestrealle.LAWNS; TREES.update(oestrealle.TREES)
import oestrealle2                                        # Oestre Alle east of Vesterskovvej, in its own file
HOUSES += oestrealle2.HOUSES; CLEAR += oestrealle2.CLEAR; PAVED += oestrealle2.PAVED; LAWNS += oestrealle2.LAWNS; TREES.update(oestrealle2.TREES); KLASSE = {**KLASSE, **oestrealle2.KLASSE}
import oestrealle3                                        # Oestre Alle from the hostel to Kringelborg Alle, in its own file
HOUSES += oestrealle3.HOUSES; CLEAR += oestrealle3.CLEAR; PAVED += oestrealle3.PAVED; LAWNS += oestrealle3.LAWNS; TREES.update(oestrealle3.TREES); KLASSE = {**KLASSE, **oestrealle3.KLASSE}
import oestrealle4                                        # Oestre Alle west of the roundabout, in its own file
HOUSES += oestrealle4.HOUSES; CLEAR += oestrealle4.CLEAR; PAVED += oestrealle4.PAVED; LAWNS += oestrealle4.LAWNS; TREES.update(oestrealle4.TREES)
import hansd                                              # Hans Ditlevsensgade, in its own file
HOUSES += hansd.HOUSES; CLEAR += hansd.CLEAR; PAVED += hansd.PAVED; LAWNS += hansd.LAWNS; TREES.update(hansd.TREES)
import finsens                                            # Finsensgade, in its own file
HOUSES += finsens.HOUSES; CLEAR += finsens.CLEAR; PAVED += finsens.PAVED; LAWNS += finsens.LAWNS; TREES.update(finsens.TREES)
import freuchen                                           # Peter Freuchensvej, in its own file
HOUSES += freuchen.HOUSES; CLEAR += freuchen.CLEAR; PAVED += freuchen.PAVED; LAWNS += freuchen.LAWNS; TREES.update(freuchen.TREES)
import groenland                                          # Grønlandsvej, in its own file
HOUSES += groenland.HOUSES; CLEAR += groenland.CLEAR; PAVED += groenland.PAVED; LAWNS += groenland.LAWNS; TREES.update(groenland.TREES)
import norgesvej                                          # Norgesvej, in its own file
HOUSES += norgesvej.HOUSES; CLEAR += norgesvej.CLEAR; PAVED += norgesvej.PAVED; LAWNS += norgesvej.LAWNS; TREES.update(norgesvej.TREES)
import finland                                            # Finlandsvej, in its own file
HOUSES += finland.HOUSES; CLEAR += finland.CLEAR; PAVED += finland.PAVED; LAWNS += finland.LAWNS; TREES.update(finland.TREES)
import island                                             # Islandsvej, in its own file
HOUSES += island.HOUSES; CLEAR += island.CLEAR; PAVED += island.PAVED; LAWNS += island.LAWNS; TREES.update(island.TREES)
import tesdorpf                                           # Tesdorpfsvej, in its own file
HOUSES += tesdorpf.HOUSES; CLEAR += tesdorpf.CLEAR; PAVED += tesdorpf.PAVED; LAWNS += tesdorpf.LAWNS; TREES.update(tesdorpf.TREES)
import roald                                              # Roald Amundsensvej, in its own file
HOUSES += roald.HOUSES; CLEAR += roald.CLEAR; PAVED += roald.PAVED; LAWNS += roald.LAWNS; TREES.update(roald.TREES)
import nansen                                             # Fridtjof Nansensvej, in its own file
HOUSES += nansen.HOUSES; CLEAR += nansen.CLEAR; PAVED += nansen.PAVED; LAWNS += nansen.LAWNS; TREES.update(nansen.TREES)
import jesjessen                                          # Jes Jessensgade, in its own file
HOUSES += jesjessen.HOUSES; CLEAR += jesjessen.CLEAR; PAVED += jesjessen.PAVED; LAWNS += jesjessen.LAWNS; TREES.update(jesjessen.TREES)
import jesjessen2
HOUSES += jesjessen2.HOUSES; CLEAR += jesjessen2.CLEAR; PAVED += jesjessen2.PAVED; LAWNS += jesjessen2.LAWNS; TREES.update(jesjessen2.TREES)
import jesjessen3
HOUSES += jesjessen3.HOUSES; CLEAR += jesjessen3.CLEAR; PAVED += jesjessen3.PAVED; LAWNS += jesjessen3.LAWNS; TREES.update(jesjessen3.TREES); FRI_ = jesjessen3.fri_fortov(HOUSES)
import kringel                                            # Kringelborg Alle, in its own file
HOUSES += kringel.HOUSES; CLEAR += kringel.CLEAR; PAVED += kringel.PAVED; LAWNS += kringel.LAWNS; TREES.update(kringel.TREES); KLASSE = {**KLASSE, **kringel.KLASSE}
import kringel2                                           # its arm to CELF and the swimming centre
HOUSES += kringel2.HOUSES; CLEAR += kringel2.CLEAR; PAVED += kringel2.PAVED; LAWNS += kringel2.LAWNS; TREES.update(kringel2.TREES); KLASSE = {**KLASSE, **kringel2.KLASSE}
import aage                                               # Aage Soerensensgade, the north side
HOUSES += aage.HOUSES; CLEAR += aage.CLEAR
import aage2                                              # its south side, pavements, lines and lamps
HOUSES += aage2.HOUSES; CLEAR += aage2.CLEAR; PAVED += aage2.PAVED; LAWNS += aage2.LAWNS; TREES.update(aage2.TREES); KLASSE = {**KLASSE, **aage2.KLASSE}
import tvaer                                              # Tvaergade, the west side to Noerregade
HOUSES += tvaer.HOUSES; CLEAR += tvaer.CLEAR
import tvaer2                                             # its east side
HOUSES += tvaer2.HOUSES; CLEAR += tvaer2.CLEAR; PAVED += tvaer2.PAVED
import tvaer3                                             # Noerregade to Engboulevarden, signs and lamps
HOUSES += tvaer3.HOUSES; CLEAR += tvaer3.CLEAR; PAVED += tvaer3.PAVED; LAWNS += tvaer3.LAWNS; TREES.update(tvaer3.TREES); KLASSE = {**KLASSE, **tvaer3.KLASSE}
import torvet2                                            # the steel pots on Torvet
HOUSES += torvet2.HOUSES
import noerre                                             # Noerregade: the houses on both sides
HOUSES += noerre.HOUSES; CLEAR += noerre.CLEAR; PAVED += noerre.PAVED; LAWNS += noerre.LAWNS; TREES.update(noerre.TREES); KLASSE = {**KLASSE, **noerre.KLASSE}
import noerre2                                            # Noerregade east of Tvaergade: Frivilligcenter, Dagmarhus, the lodge
HOUSES += noerre2.HOUSES; CLEAR += noerre2.CLEAR; PAVED += noerre2.PAVED; LAWNS += noerre2.LAWNS; TREES.update(noerre2.TREES); KLASSE = {**KLASSE, **noerre2.KLASSE}
import soender                                            # Soendergade 1-19 and the brick wall opposite
HOUSES += soender.HOUSES; CLEAR += soender.CLEAR; PAVED += soender.PAVED; LAWNS += soender.LAWNS; TREES.update(soender.TREES); KLASSE = {**KLASSE, **soender.KLASSE}
import engboul                                            # Engboulevarden, south side, Brovejen to Kongensgade
HOUSES += engboul.HOUSES; CLEAR += engboul.CLEAR; PAVED += engboul.PAVED; LAWNS += engboul.LAWNS; TREES.update(engboul.TREES); KLASSE = {**KLASSE, **engboul.KLASSE}
import engboul2                                           # Engboulevarden, north side: McDonald's, the villa, the office, the new flats
HOUSES += engboul2.HOUSES; CLEAR += engboul2.CLEAR; PAVED += engboul2.PAVED; LAWNS += engboul2.LAWNS; TREES.update(engboul2.TREES); KLASSE = {**KLASSE, **engboul2.KLASSE}
import engboul3                                             # Engboulevarden, south and west side from Kongensgade: the library, OK, Slotsgade 57-67, nos. 10-2
HOUSES += engboul3.HOUSES; CLEAR += engboul3.CLEAR; PAVED += engboul3.PAVED; LAWNS += engboul3.LAWNS; TREES.update(engboul3.TREES); KLASSE = {**KLASSE, **engboul3.KLASSE}
import engboul4                                             # Engboulevarden, north and east side from Kongensgade: 365discount, Netto, the flats, nos. 11-1
HOUSES += engboul4.HOUSES; CLEAR += engboul4.CLEAR; PAVED += engboul4.PAVED; LAWNS += engboul4.LAWNS; TREES.update(engboul4.TREES); KLASSE = {**KLASSE, **engboul4.KLASSE}
import nbouley, nbouley2, nbouley3, nbouley4, nybro, toldbod, stengade, slotsport, moelle, tinghus, skovboul, thorsen, thorsen2, baagoe, brorson, ingemann, hoest, hpjens, nielsen, hemming, pmoller, fejoe, rosendahl, groennegade, bispegade                                    # Nørre Boulevard, Engboulevarden to Vestensborg Alle: park and west side; east side
for M_ in (nbouley, nbouley2, nbouley3, nbouley4, nybro, toldbod, stengade, slotsport, moelle, tinghus, skovboul, thorsen, thorsen2, baagoe, brorson, ingemann, hoest, hpjens, nielsen, hemming, pmoller, fejoe, rosendahl, groennegade, bispegade): HOUSES += M_.HOUSES; CLEAR += M_.CLEAR; PAVED += M_.PAVED; LAWNS += M_.LAWNS; TREES.update(M_.TREES); KLASSE = {**KLASSE, **M_.KLASSE}
import parkering_ret; parkering_ret.ret()                                                    # parked cars that stood across the road or on top of each other
STRIP = unary_union(CLEAR + [h.clear for h in HOUSES if hasattr(h, 'clear')] + [Polygon(h.foot.exterior).buffer(.05, join_style=2) for h in HOUSES] + [LineString(p).buffer(w, cap_style=2, join_style=2) for p, w in LANES])
GONE = {'Fri BikeShop', 'Vulkan Cykler'}        # moved from Nygade 15 to Eggertsvej 24
NAMES = {(p[0]) for h in HOUSES for p in h.pois} | {'Søstrene Grene Nykøbing Falster'}
ALIAS = {'Friseurhuset', 'Marinestuen'}        # map names of shops that are listed here under the name on the sign
taken = lambda name, p: name in ALIAS and math.dist(p, (35, -198)) < 45 or name in GONE and math.dist(p, (228, -218)) < 25 or name in NAMES and (min(JB.line.distance(Point(p)), OG.line.distance(Point(p))) < 26 or math.dist(p, (38, -128)) < 62 or any(q[0] == name and math.dist(q[3], p) < 45 for h in HOUSES for q in h.pois))
STRIP_B, STRIP_P = STRIP.buffer(.02), prep(STRIP)
def cut(p):
    """the part of a block that is left behind the rebuilt houses"""
    if not STRIP_P.intersects(p): return None
    x0, y0, x1, y1 = p.bounds; box_ = (x0 - 3, y0 - 3, x1 + 3, y1 + 3)                   # only the piece near the block: the whole strip covers the town and is slow
    if p.intersection(clip_by_rect(STRIP, *box_)).area < 4: return None
    q = p.difference(clip_by_rect(STRIP_B, *box_)); q = q.buffer(-.6, join_style=2).buffer(.6, join_style=2); return [Polygon(g.exterior).simplify(.15) for g in (q.geoms if hasattr(q, 'geoms') else [q]) if g.area > 30]
