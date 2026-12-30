"""Cars: the body is a smooth sculpted surface, worked out as one implicit form per type, and everything on it (glass, seams,
lamps, grille, plates) is painted from the same 3D description, so it stays sharp. Wheels, mirrors and handles are modelled in Blender.
Writes materialer/biler.json, materialer/biler_farve.webp and materialer/biler_slags.webp. Run only when a car changes (about 1 min).
Sizes must match TYPES in web/main.js (collision, lights and wheels use them)."""
import numpy as np, json, base64, os, sys
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NZ, NA = 76, 44                       # half a car: stations along it, steps round it
TW, TH, SS = 1024, 512, 2             # picture per type, supersampled
T = [dict(n='hatch', L=4.05, W=.87, H=1.46, bh=.88, belt=.96, c=(-.98, 1.86, -.18, 1.42), wb=(-1.25, 1.3), tail=.10),
     dict(n='estate', L=4.62, W=.90, H=1.46, bh=.86, belt=.95, c=(-1.08, 2.16, -.22, 1.76), wb=(-1.42, 1.38), tail=.10),
     dict(n='suv', L=4.45, W=.92, H=1.66, bh=1.02, belt=1.10, c=(-1.08, 2.05, -.30, 1.66), wb=(-1.36, 1.34), tail=.08),
     dict(n='van', L=5.2, W=.97, H=2.02, bh=1.12, belt=1.22, c=(-1.75, 2.52, -1.02, 2.46), wb=(-1.62, 1.62), tail=.04, van=1)]
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def smax(a, b, r): h = np.clip(.5 + .5 * (a - b) / r, 0, 1); return b * (1 - h) + a * h + r * h * (1 - h)

class Car:
    def __init__(s, t):
        s.t = t; h = s.h = t['L'] / 2; z0, z3, z1, z2 = t['c']; bh, belt, H = t['bh'], t['belt'], t['H']; van = t.get('van')
        pts = [(-h - .3, bh - .40), (-h, bh - .19), (-h + .22, bh - .075), (-h + .55, bh - .005), (z0 - .05, belt + .015), (z0 + .02, belt + .05), (z0 + (z1 - z0) * .5, belt + (H - belt) * .56), (z1, H - .055), (z1 + .28, H - .012), ((z1 + z2) / 2, H), (z2 - .1, H - .028), (z2 + .06, H - .075)]
        if van: pts += [(h + .3, H - .10)]
        else: pts += [(z2 + (z3 - z2) * .55, belt + (H - belt) * .55), (z3 + .03, belt + .03), (h + .3, belt - .03)]
        g = np.linspace(-h - .3, h + .3, 1201); y = np.interp(g, *zip(*pts)); k = np.exp(-.5 * (np.arange(-60, 61) * (g[1] - g[0]) / .055) ** 2); k /= k.sum(); s.g = g; s.top = np.convolve(np.pad(y, 60, 'edge'), k, 'valid')
        ys = np.linspace(0, H + .2, 400); W = t['W']; tw = W * (.86 if van else .735)
        half = np.interp(ys, [0, .20, .30, .50, .66, belt - .10, belt - .03, belt + .02, H, H + .2], [W * .90, W * .925, W * .965, W * .985, W * .978, W * .992, W * .965, W * .925, tw, tw - .1]); k = np.exp(-.5 * (np.arange(-20, 21) * ys[1] / .022) ** 2); k /= k.sum(); s.ys = ys; s.half = np.convolve(np.pad(half, 20, 'edge'), k, 'valid'); s.arch = .375 if t['n'] != 'suv' else .39
    def T(s, z): return np.interp(z, s.g, s.top)
    def side(s, y, z):
        t = s.t; h = s.h; e = np.maximum(0, (np.abs(z) - (h - .85)) / .85); w = np.interp(y, s.ys, s.half) * (1 - np.where(z < 0, .17, .10) * e ** 2.6)
        for wz in t['wb']: d = np.hypot(z - wz, y - .33); w = w + .022 * np.exp(-((d - s.arch - .02) / .055) ** 2) * (y < t['belt'] - .05)
        return w
    def f(s, x, y, z):
        t = s.t; h = s.h; ax = np.abs(x); q = (ax / t['W']) ** 2; van = t.get('van')
        ze = z - .16 * q * ss(.3, -.6, z) + .10 * q * ss(.3, 1.2, z)
        top = y - (s.T(ze) - .055 * q)
        bump = .10 * ss(.55, t['bh'], y) ** 2 + .035 * ss(.36, .22, y) - .012 * np.exp(-((y - .47) / .07) ** 2)
        nose = -(z + h) + bump + .20 * q ** 1.4
        rb = t['tail'] * ss(.60, t['belt'] + .05, y) - .012 * np.exp(-((y - .47) / .09) ** 2) + .03 * ss(.36, .22, y)
        tail = (z - h) + rb + .10 * q ** 1.6
        a = smax(ax - s.side(y, z), top, .05 if not van else .07); a = smax(a, nose, .05); a = smax(a, tail, .045); return smax(a, .19 - y, .03)
    def rays(s, u, v):
        """u 0..1 from nose to tail, v 0..1 from the roof down one side to the floor -> origin, direction"""
        h = s.h; a = h - .55; uu = u * 1.; cap = .14; t1 = np.clip((uu - cap) / (1 - 2 * cap), 0, 1); oz = -a + 2 * a * t1; ps = np.where(uu < cap, -(1 - uu / cap), np.where(uu > 1 - cap, (uu - 1 + cap) / cap, 0)) * np.pi / 2 * .999
        ph = np.pi * v; c = np.cos(ps); oy = .62 + (.12 if s.t.get('van') else 0.); d = np.stack([np.sin(ph) * c, np.cos(ph) * c, np.sin(ps)], -1); o = np.stack([np.zeros_like(oz), np.full_like(oz, oy), oz], -1); return o, d
    def hit(s, u, v):
        o, d = s.rays(u, v); lo = np.zeros(u.shape); hi = np.full(u.shape, 2.6)
        for _ in range(26): m = (lo + hi) / 2; p = o + d * m[..., None]; i = s.f(p[..., 0], p[..., 1], p[..., 2]) < 0; lo = np.where(i, m, lo); hi = np.where(i, hi, m)
        return o + d * lo[..., None]
    def normal(s, p, e=.006):
        g = [s.f(*(p + np.eye(3)[k] * e).transpose(-1, *range(p.ndim - 1))) - s.f(*(p - np.eye(3)[k] * e).transpose(-1, *range(p.ndim - 1))) for k in range(3)]; g = np.stack(g, -1); return g / (np.linalg.norm(g, axis=-1, keepdims=True) + 1e-9)
    # ---- what is what on the surface: colour of what is not paint (rgb, already weighted) + share of paint (a), and slags: glass, front lamp, tail lamp
    def paint(s, p, n):
        t = s.t; h = s.h; x, y, z = np.abs(p[..., 0]), p[..., 1], p[..., 2]; bh, belt, H, W = t['bh'], t['belt'], t['H'], t['W']; z0, z3, z1, z2 = t['c']; van = t.get('van')
        col = np.zeros(p.shape[:-1] + (3,)); pa = np.ones(p.shape[:-1]); gl = np.zeros_like(pa); fl = np.zeros_like(pa); tl = np.zeros_like(pa)
        def put(m, c, a=0., g=None, f=None, r=None):
            m = np.clip(m, 0, 1); col[:] = col * (1 - m[..., None]) + np.array(c) * (m * (1 - a))[..., None]; pa[:] = pa * (1 - m) + a * m
            for A, v in ((gl, g), (fl, f), (tl, r)): A[:] = A * (1 - m) + (v or 0) * m
        E = .004; inn = lambda d: ss(-E, E, d)          # d: metres inside the edge
        line = lambda d, w=.0045: ss(w + .003, w - .001, np.abs(d))
        box = lambda a, a0, a1, b, b0, b1, r=.03: (lambda qx, qy: -(np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r))(np.abs(a - (a0 + a1) / 2) - (a1 - a0) / 2 + r, np.abs(b - (b0 + b1) / 2) - (b1 - b0) / 2 + r)
        up, sidew = n[..., 1], n[..., 0]; BL = (.012, .012, .014); GL = (.016, .020, .024)
        # seams
        dz = [z0 + .30, (z0 + z3) / 2 - .10, z3 - .62] if not van else [z0 + .30, z0 + 1.42]
        lower = ss(.30, .33, y); body = (y < belt + .03) * (sidew > .55)
        for k, d in enumerate(dz):
            off = .10 * ss(.75, .35, y) * (1 if k == 2 else 0) + (.02 * (belt - y) if k == 0 else 0); put(line(z - d + off) * lower * body, (.02,) * 3, .12)
        put(line(y - .315, .004) * body * (z > dz[0]) * (z < dz[-1] - .08), (.02,) * 3, .15)
        ha = W * .80; hood = (z < z0 + .02) * (y > .6); put(line(x - ha + .10 * ss(z0, -h, z)) * hood * (up > .3), (.02,) * 3, .12); put(line(y - (bh - .165) + .03 * (x / W) ** 2) * (z < -h + .5) * (x < ha - .09) * (up < .75), (.02,) * 3, .12)
        rr = (z > h - .55) * (n[..., 2] > .25); put(line(x - W * .83) * rr * (y > .58), (.02,) * 3, .12); put(line(y - .58) * rr * (x < W * .83), (.02,) * 3, .12)
        if van: put(line(x - .006, .005) * rr * (y > .5), (.02,) * 3, .12); put(line(y - 1.32, .006) * body * (z > z0 + 1.5), (.5,) * 3, .7)
        if not van: put(line(np.hypot(z - (t['wb'][1] + .30), y - (belt - .17)) - .075, .003) * (sidew > .5) * (p[..., 0] > 0), (.02,) * 3, .2)
        # lower black trim
        put(inn((.30 if t['n'] == 'suv' else .235) - y), (.022, .022, .024)); put(inn(.055 - np.minimum(*[np.abs(np.hypot(z - w, y - .33) - s.arch - .03) for w in t['wb']])) * (t['n'] == 'suv') * (sidew > .3), (.022, .022, .024))
        # greenhouse: one dark band of glass with pillars
        roof = s.T(z) - .055 * (x / W) ** 2; sg = np.minimum.reduce([y - (belt + .028 + .02 * ss(z0, z3, z)), (roof - y) - .105, (H - .115) - y]); front = z - (z0 + .24); sg = np.minimum(sg, front)
        if van: sg = np.minimum(sg, (z0 + 1.36) - z)
        else: sg = np.minimum(sg, (z3 - .16 - .50 * np.maximum(0, y - belt)) - z)
        sm = (sidew > .55); put(inn(sg + .018) * sm, BL); put(inn(sg) * sm, GL, 0, 1)
        if not van:
            for d, w in ((dz[1], .045), (dz[2] + .02, .022)): put(inn(w - np.abs(z - d - .06 * (y - belt))) * inn(sg + .012) * sm, (.010, .010, .011))
        # chrome strip under the side windows on some
        if t['n'] == 'estate': put(line(y - (belt + .012 + .02 * ss(z0, z3, z)), .006) * sm * (front > -.05) * (z < z3 - .2), (.55, .56, .58))
        wid = np.interp(y, s.ys, s.half) - .085; wy0 = belt + .045
        ws = np.minimum.reduce([wid - x, y - wy0, (z1 + .03 - .10 * (x / W) ** 2 - z) * .8]); wm = (z < z1 + .3) * (z > z0 - .2) * (n[..., 2] < -.03) * (up > .15); put(inn(ws + .03) * wm, BL); put(inn(ws) * wm, GL, 0, 1)
        put(inn(.030 - np.abs(y - belt - .035)) * wm * inn(wid - x + .02), (.014, .014, .015)); put(line(y - (belt + .06 + .16 * np.clip(.62 - x, 0, 1)), .006) * wm * (x < .62), (.008,) * 3)
        if van: rw = box(x, .10, W * .70, y, 1.34, 1.80, .05)
        else: rw = np.minimum.reduce([wid - .02 - x, y - (belt + .075), H - .105 - y])
        rm = (z > z2 - .15) * (n[..., 2] > .06); put(inn(rw + .02) * rm, BL); put(inn(rw) * rm, GL, 0, 1)
        if not van: put(inn(box(x, -.2, .19, y, H - .098, H - .080, .008)) * rm, (.20, .008, .008), 0, 0, 0, .35)
        # front: lamps, grille, intakes, plate
        fm = (z < -h + .75) * (up < .85); ly = bh - .205 + .06 * ss(W * .55, W, x); lamp = np.minimum(.062 + .022 * ss(W * .45, W * .95, x) - np.abs(y - ly), np.minimum(x - W * .52, (-h + .52) - z)); put(inn(lamp + .008) * fm, (.02,) * 3); put(inn(lamp) * fm, (.045, .05, .055), 0, .75)
        for cx in (.63, .78): r = np.hypot(x - W * cx, y - ly + .006); put(ss(.050, .046, r) * fm * (z < -h + .40), (.30, .31, .33), 0, .4); put(ss(.036, .032, r) * fm * (z < -h + .40), (.70, .72, .74), 0, .3, .55)
        put(inn(.0085 - np.abs(lamp - .012)) * fm * (y < ly - .01), (.95, .96, 1.), 0, .2, 1.)
        gr = box(x, -.5, W * .47, y, bh - .31, bh - .185, .03); bars = .5 + .5 * np.sign(np.sin(y * 2 * np.pi / .024)); put(inn(gr) * fm, (.010, .010, .011)); put(inn(gr - .012) * fm * bars, (.05, .05, .055)); put(inn(.010 - np.abs(gr - .004)) * fm, (.35, .36, .38)); put(ss(.052, .048, np.hypot(x, y - bh + .245)) * fm, (.50, .51, .53))
        lo = box(x, -.5, W * .62, y, .27, .385, .03); put(inn(lo) * fm, (.012,) * 3); put(inn(lo - .01) * fm * (.5 + .5 * np.sign(np.sin((x + y) * 2 * np.pi / .04)) * np.sign(np.sin((x - y) * 2 * np.pi / .04)) > .5), (.035,) * 3)
        fo = box(x, W * .70, W * .90, y, .29, .41, .03); put(inn(fo) * fm * (z < -h + .4), (.012,) * 3); put(ss(.034, .030, np.hypot(x - W * .78, y - .35)) * fm, (.5, .52, .54), 0, .4)
        pl = lambda yc, m: (put(inn(box(x, -.265, .265, y, yc - .064, yc + .064, .012)) * m, (.25, .02, .02)), put(inn(box(x, -.257, .257, y, yc - .056, yc + .056, .010)) * m, (.80, .80, .78)), [put(inn(box(p[..., 0], a - .022, a + .022, y, yc - .034, yc + .034, .006)) * m * (np.abs(np.abs(p[..., 0] - a) - .013) < .007), (.02,) * 3) for a in (-.19, -.125, -.03, .035, .10, .165, .215)])
        pl(.445, fm * (z < -h + .3))
        # rear: tall lamps, reflectors, plate
        bm = (z > h - .42) * (n[..., 2] > -.2); ty0, ty1 = (belt - .27, belt - .06) if not van else (.88, 1.30); tw = W * (.60 if not van else .86)
        tla = np.minimum.reduce([x - tw - .10 * ss(ty1 - .10, ty0, y) * (not van), y - ty0, ty1 - y, z - (h - .30)]); put(inn(tla + .006) * bm, (.02,) * 3); put(inn(tla) * bm, (.24, .008, .008), 0, .5, 0, .55); put(inn(.011 - np.abs(tla - .022)) * bm, (.60, .02, .015), 0, .3, 0, 1.); put(inn(np.minimum(tla - .02, .022 - np.abs(y - ty0 - .045))) * bm, (.55, .53, .50), 0, .4)
        put(inn(box(x, W * .62, W * .82, y, .36, .385, .008)) * bm, (.35, .01, .01), 0, .3, 0, .25); put(inn(box(x, -.5, W * .70, y, .20, .335, .03)) * bm, (.016,) * 3); pl(.72 if not van else .62, bm)
        if not van: put(ss(.050, .046, np.hypot(x, y - belt + .075)) * bm, (.50, .51, .53))
        return np.concatenate([col, pa[..., None]], -1), np.stack([gl, fl, tl], -1)

def b64(a): return base64.b64encode(a.tobytes()).decode()
def main():
    big, sl, out = np.zeros((TH * 2, TW * 2, 4), np.float32), np.zeros((TH * 2, TW * 2, 3), np.float32), []
    for k, t in enumerate(T):
        c = Car(t); us = np.concatenate([np.linspace(0, .14, 20)[:-1], np.linspace(.14, .86, 38), np.linspace(.86, 1, 20)[1:]]); vs = np.linspace(0, 1, NA); U, V = np.meshgrid(us, vs, indexing='ij'); P = c.hit(U, V); N = c.normal(P); P[:, 0, 0] = P[:, -1, 0] = 0; N[:, [0, -1], 0] = 0
        n = NZ * NA; pos = np.concatenate([P.reshape(-1, 3), P.reshape(-1, 3) * [-1, 1, 1]]); nor = np.concatenate([N.reshape(-1, 3), N.reshape(-1, 3) * [-1, 1, 1]])
        e = .5 / TH; ox, oy = (k % 2) / 2, (k // 2) / 2; uv = np.stack([ox + (U * (1 - 2 / TW) + 1 / TW) / 2, 1 - (oy + (V * (1 - 2 / TH) + 1 / TH) / 2)], -1).reshape(-1, 2); uv = np.concatenate([uv, uv]); idx = []
        for i in range(NZ - 1):
            for j in range(NA - 1):
                a, b, d, e_ = i * NA + j, i * NA + j + 1, (i + 1) * NA + j, (i + 1) * NA + j + 1; idx += [a, d, b, b, d, e_, n + a, n + b, n + d, n + b, n + e_, n + d]
        idx = np.array(idx).reshape(-1, 3); tri = pos[idx]; fn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); good = np.linalg.norm(fn, axis=1) > 1e-7; flip = (fn * nor[idx].sum(1)).sum(1) < 0; idx[flip] = idx[flip][:, ::-1]; idx = idx[good]
        tu, tv = np.meshgrid((np.arange(TW * SS) / SS + .5 / SS - 1) / (TW - 2), (np.arange(TH * SS) / SS + .5 / SS - 1) / (TH - 2)); p = c.hit(np.clip(tu, 0, 1), np.clip(tv, 0, 1)); q = c.normal(p); A, B = c.paint(p, q)
        dn = lambda a: a.reshape(TH, SS, TW, SS, -1).mean((1, 3)); A, B = dn(A), dn(B); X, Y = (k % 2) * TW, (k // 2) * TH; big[Y:Y + TH, X:X + TW] = A; sl[Y:Y + TH, X:X + TW] = B
        out.append(dict(n=t['n'], pos=b64(np.round(pos * 10000).astype(np.int16)), nor=b64(np.round(nor * 127).astype(np.int8)), uv=b64(np.round(uv * 65535).astype(np.uint16)), idx=b64(idx.astype(np.uint16)), arch=c.arch)); print(t['n'], len(pos), len(idx))
    enc = lambda a: np.where(a <= .0031308, a * 12.92, 1.055 * np.maximum(a, 1e-9) ** (1 / 2.4) - .055)
    Image.fromarray((enc(np.clip(big[..., :3], 0, 1)) * 255 + .5).astype(np.uint8)).save('materialer/biler_farve.webp', quality=88, method=6)
    Image.fromarray((np.clip(np.stack([big[..., 3], sl[..., 0], sl[..., 1] * .5 + (1 - sl[..., 2]) * .5], -1), 0, 1) * 255 + .5).astype(np.uint8)).save('materialer/biler_slags.webp', lossless=True, quality=100, method=6)
    parts = {} if '--quick' in sys.argv and not os.path.exists('materialer/biler.json') else json.load(open('materialer/biler.json')).get('parts', {}) if '--quick' in sys.argv else blender_parts()
    json.dump(dict(types=out, parts=parts), open('materialer/biler.json', 'w'), separators=(',', ':'))

def blender_parts():
    """wheel (tyre with shoulders, five double spokes, brake disc), door mirror and door handle, with rounded edges"""
    import bpy, bmesh
    from mathutils import Matrix, Vector
    def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True)
    def add(bm_, bev=0, sub=0, seg=2):
        me = bpy.data.meshes.new('m'); bm_.to_mesh(me); o = bpy.data.objects.new('m', me); bpy.context.scene.collection.objects.link(o)
        if bev: m = o.modifiers.new('b', 'BEVEL'); m.width = bev; m.segments = seg; m.limit_method = 'ANGLE'; m.angle_limit = .6
        if sub: m = o.modifiers.new('s', 'SUBSURF'); m.levels = sub; m.render_levels = sub
        for f in o.data.polygons: f.use_smooth = True
        return o
    def dump(objs):
        dg = bpy.context.evaluated_depsgraph_get(); P, N, C, I = [], [], [], []
        for o, c in objs:
            e = o.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles(); cn = me.corner_normals; seen = {}
            for tr in me.loop_triangles:
                for li in tr.loops:
                    v = me.vertices[me.loops[li].vertex_index].co; nn = cn[li].vector; key = (tuple(round(a, 4) for a in v), tuple(round(a, 1) for a in nn))
                    if key not in seen: seen[key] = len(P); P.append(tuple(v)); N.append(tuple(nn)); C.append(c)
                    I.append(seen[key])
        print('part', len(P), len(I) // 3); return dict(pos=b64(np.round(np.array(P) * 10000).astype(np.int16)), nor=b64(np.round(np.array(N) * 127).astype(np.int8)), col=b64(np.round(np.sqrt(np.array(C)) * 255).astype(np.uint8)), idx=b64(np.array(I).astype(np.uint16)))
    def lathe(prof, seg):          # [x (axle), r]
        b = bmesh.new(); R = [[b.verts.new((x, r * np.cos(a), r * np.sin(a))) for x, r in prof] for a in np.linspace(0, 2 * np.pi, seg, endpoint=False)]
        for i in range(seg):
            for j in range(len(prof) - 1): b.faces.new((R[i][j], R[i][j + 1], R[(i + 1) % seg][j + 1], R[(i + 1) % seg][j]))
        bmesh.ops.recalc_face_normals(b, faces=b.faces); return b
    def slab(pts, x0, x1):         # polygon in the wheel's plane, given thickness along the axle
        b = bmesh.new(); a = [b.verts.new((x0, y, z)) for y, z in pts]; c = [b.verts.new((x1, y, z)) for y, z in pts]; b.faces.new(a); b.faces.new(c[::-1]); n = len(pts)
        for i in range(n): b.faces.new((a[i], c[i], c[(i + 1) % n], a[(i + 1) % n]))
        bmesh.ops.recalc_face_normals(b, faces=b.faces); return b
    TYRE, RIM, DARK, DISC = (.016, .016, .017), (.42, .43, .45), (.012, .012, .013), (.22, .22, .23)
    fresh(); o = [(add(lathe([(-.088, .222), (-.100, .235), (-.104, .275), (-.092, .312), (-.070, .320), (.070, .320), (.092, .312), (.104, .275), (.100, .235), (.088, .222)], 30)), TYRE), (add(lathe([(.084, .224), (.098, .222), (.098, .212), (.060, .204), (-.060, .204), (-.098, .212), (-.098, .222), (-.084, .224)], 30)), RIM), (add(lathe([(.012, .02), (.012, .150), (.0, .150)], 24)), DISC), (add(lathe([(-.02, .0), (-.02, .205)], 20)), DARK)]
    for k in range(5):
        for off in (-.17, .17):
            a = k * 2 * np.pi / 5 + off; ca, sa = np.cos(a), np.sin(a); b0 = k * 2 * np.pi / 5 + off * .55; q = [(np.cos(b0) * .045, np.sin(b0) * .045)]; w0, w1 = .017, .013; c0 = np.array([np.cos(b0), np.sin(b0)]) * .04; c1 = np.array([ca, sa]) * .212; d = (c1 - c0) / np.linalg.norm(c1 - c0); m = np.array([-d[1], d[0]])
            for sx in (1,): o.append((add(slab([tuple(c0 + m * w0), tuple(c0 - m * w0), tuple(c1 - m * w1), tuple(c1 + m * w1)], .066, .092), .005, 0, 1), RIM))
    o.append((add(lathe([(.060, .058), (.092, .054), (.098, .030), (.099, .001)], 16)), RIM)); wheel = dump(o)          # outer side at +x
    fresh(); b = bmesh.new(); bmesh.ops.create_cube(b, size=1); bmesh.ops.scale(b, verts=b.verts, vec=(.20, .135, .13)); 
    for v in b.verts:
        if v.co.z < 0: v.co.x *= .82; v.co.y *= .74
    mir = [(add(b, .03, 0, 3), (1, 1, 1))]; b = bmesh.new(); bmesh.ops.create_cube(b, size=1); bmesh.ops.scale(b, verts=b.verts, vec=(.165, .10, .012)); bmesh.ops.translate(b, verts=b.verts, vec=(0, 0, .062)); mir.append((add(b, .004), (.02, .022, .025))); b = bmesh.new(); bmesh.ops.create_cube(b, size=1); bmesh.ops.scale(b, verts=b.verts, vec=(.12, .03, .05)); bmesh.ops.translate(b, verts=b.verts, vec=(-.12, -.055, -.01)); mir.append((add(b, .008), DARK)); mirror = dump(mir)
    fresh(); b = bmesh.new(); bmesh.ops.create_cube(b, size=1); bmesh.ops.scale(b, verts=b.verts, vec=(.022, .024, .19)); bmesh.ops.translate(b, verts=b.verts, vec=(.016, 0, 0)); handle = dump([(add(b, .009, 0, 2), (1, 1, 1))])
    return dict(wheel=wheel, mirror=mirror, handle=handle)
if __name__ == '__main__': main()
