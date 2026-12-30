# Træer modelleret i Blender: stamme og grene, bladklynger, og fjerne træer som billeder (sommer og bar vinter) med normaler.
# Ud: materialer/trae.json (geometri), blade.webp (bladklynger med alfa), trae_fjern.webp / trae_fjern_n.webp.
import json, base64, sys, numpy as np
from PIL import Image
from bl import *
os.chdir(os.path.dirname(os.path.abspath(__file__)))
b64 = lambda a, t: base64.b64encode(np.asarray(a, t).tobytes()).decode(); srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-6) ** (1 / 2.4) - .055); u8 = lambda A: (np.clip(A[::-1], 0, 1) * 255 + .5).astype(np.uint8)
SEED = 73
# tre slags: løn (bred krone), lind (høj og tæt), birk (smal, lys og let). Hvilken slags der står hvor i byen, er gættet.
KIND = dict(loen=dict(cards=1500, bark=(.10, .078, .058)), lind=dict(cards=1750, seed=11, H=5.75, r0=.15, bole=2.1, wide=2.0, peak=.36, tilt=.95, droop=.10, nb=30, bark=(.085, .072, .060)), birk=dict(cards=1050, seed=29, H=6.9, r0=.10, bole=1.9, wide=1.3, peak=.30, tilt=.75, droop=-.30, nb=30, bark=(.52, .50, .46), birk=1))
def unit(v): return v / np.linalg.norm(v)
def bleed(rgb, a, n=24):                                                      # træk bladfarven ud under alfakanten
    c, w = rgb * a[..., None], a.copy()
    for _ in range(n): c2 = sum(np.roll(c, s, x) for s in (1, -1) for x in (0, 1)); w2 = sum(np.roll(w, s, x) for s in (1, -1) for x in (0, 1)); m = w < .02; c[m] = c2[m]; w[m] = w2[m]
    return c / np.maximum(w, 1e-3)[..., None]
def leaves():
    """2x2 bladklynger set forfra: hvert blad er en lille foldet flade på en kvist."""
    r = np.random.default_rng(5); g = Geo()
    for q in range(4):
        ox, oy = q % 2, q // 2
        for k in range(150 if q < 3 else 120):
            t = r.random(); a = r.uniform(-1.2, 1.2); base = np.array((.5 + (t - .3) * .62 * np.sin(a) * 1.1, .10 + .62 * t * np.cos(a) ** .5 if np.cos(a) > 0 else .3)); an = a * .9 + r.normal(0, .55); L = r.uniform(.085, .125) * (1 if q < 3 else .66); W = L * r.uniform(.34, .44); d = np.array((np.sin(an), np.cos(an))); s = np.array((d[1], -d[0]))
            if not (.03 < base[0] + d[0] * L < .97 and .03 < base[1] + d[1] * L < .97 and .06 < base[0] < .94): continue
            v = np.clip(1 + r.normal(0, .16), .6, 1.5); c = np.array((.115, .20, .040)) * v * (1 + r.normal(0, .05, 3)); z = r.uniform(0, .25); tl = r.normal(0, .35, 2); P = lambda u, o, h: (ox + base[0] + d[0] * u * L + s[0] * o * W, oy + base[1] + d[1] * u * L + s[1] * o * W, z + h * W + tl[0] * u * L + tl[1] * o * W)
            pr = [(0, 0), (.18, .55), (.42, .95), (.66, .78), (.86, .38), (1, 0)]
            for sd, m in ((1, 1.08), (-1, .92)):
                V = [P(u, 0, 0) for u, _ in pr] + [P(u, o * sd, .38 * o) for u, o in pr]; n = len(pr); F = [(i, i + 1, n + i + 1, n + i)[::sd] for i in range(n - 1)]; g.add(V, F, tuple(c * m), (1, 0), True)
            g.add([P(0, -.03, .05), P(0, .03, .05), P(.95, 0, .05)], [(0, 1, 2)], tuple(c * 1.35))
        g.add([(ox + .49, oy + .0, -.02), (ox + .51, oy + .0, -.02), (ox + .505, oy + .7, -.02), (ox + .498, oy + .7, -.02)], [(0, 1, 2, 3)], (.05, .035, .02))
    reset(); R = shoot([g.obj()], 0, 0, 2, 2, 1024, 1024, modes=('col', 'ao'), spp=24, ao=.12, ao_spp=24); a = R['col'][..., 3]; c = R['col'][..., :3] / np.maximum(a, .02)[..., None] * (.45 + .55 * R['ao'][..., :1] / np.maximum(R['ao'][..., 3:], .02)); c = bleed(c, a); c = c / c[a > .5].mean(0) * .5
    Image.fromarray(u8(np.concatenate([srgb(np.clip(c, 0, 1)), a[..., None]], -1))).save('materialer/blade.webp', quality=84, method=6, exact=True); return c, a
def skeleton(seed):
    r = np.random.default_rng(seed); segs, tips = [], []
    def grow(p, d, L, rad, lev):
        n = [5, 4, 3, 2, 1][lev]; pts = [(p, rad)]; q = p; dd = d
        for k in range(n):
            dd = unit(dd + r.normal(0, [.05, .13, .18, .2, .2][lev], 3) + np.array((0, 0, [.05, .06, .07, .03, 0][lev]))); q = q + dd * L / n; pts.append((q, rad * (1 - [.42, .55, .6, .7, .7][lev] * (k + 1) / n)))
            if lev and lev < 4 and k: child(q, dd, L, pts[-1][1], lev)
        segs.append((pts, lev)); e = pts[-1]
        if lev < 4:
            m = [5, 3, 3, 2][lev]; ph = r.random() * 6.28
            for i in range(m): fork(e[0], dd, L, e[1], lev, ph + i * 6.283 / m + r.normal(0, .25), [.62, .55, .55, .6][lev])
            if lev == 0: fork(e[0], dd, L, e[1], 0, 0, .06)
        if lev >= 3: tips.append((e[0], dd, lev))
    def fork(p, d, L, rad, lev, a, sp):
        u = unit(np.cross(d, (0.3, .8, .1))); v = np.cross(d, u); s = sp + r.normal(0, .1); grow(p, unit(d * np.cos(s) + (u * np.cos(a) + v * np.sin(a)) * np.sin(s)), [1.75, 1.15, .75, .42][lev] * r.uniform(.85, 1.15), rad * .72, lev + 1)
    def child(p, d, L, rad, lev): fork(p, d, L, rad * .8, lev, r.random() * 6.28, .85)
    grow(np.zeros(3), np.array((0, 0, 1.)), 2.9, .155, 0); return segs, tips, r
def leader(k):
    """Træ med gennemgående stamme: sidegrene hele vejen op, længst hvor kronen er bredest."""
    r = np.random.default_rng(k['seed']); segs, tips = [], []; H = k['H']; q = np.zeros(3); d = np.array((0, 0, 1.)); n = 16; tr = [(q, k['r0'])]
    for i in range(n): d = unit(d + r.normal(0, .045, 3) + (0, 0, .10)); q = q + d * H * .93 / n; tr.append((q, k['r0'] * (1 - (i + 1) / n) ** .85 + .008))
    segs.append((tr, 0)); at = lambda z: next(((a[0] + (b[0] - a[0]) * (z - a[0][2]) / (b[0][2] - a[0][2]), a[1]) for a, b in zip(tr, tr[1:]) if a[0][2] <= z <= b[0][2]), tr[-1])
    def limb(p, d, L, rad, lev):
        n = [0, 6, 3, 1][lev]; pts = [(p, rad)]; q = p
        for i in range(n):
            d = unit(d + r.normal(0, .13, 3) + np.array((0, 0, (.10 if k['droop'] > 0 else .02) + k['droop'] * (i / n) * (1.4 if lev > 1 else .8)))); q = q + d * L / n; pts.append((q, rad * (1 - .8 * (i + 1) / n)))
            if lev < 3 and i >= 1:
                for _ in range(1 + i % 2 if lev == 1 else 1): u = unit(np.cross(d, (.3, .8, .1))); v = np.cross(d, u); a = r.random() * 6.283; s = r.uniform(.55, .95); limb(q, unit(d * np.cos(s) + (u * np.cos(a) + v * np.sin(a) * .7) * np.sin(s)), L * r.uniform(.34, .52), pts[-1][1] * .7, lev + 1)
            if lev > 1 or i > 2: tips.append((q, d, 3 if lev > 1 else 2))
        segs.append((pts, lev + (lev > 1)))
    for i in range(k['nb']):
        f = (i + r.uniform(0, .8)) / k['nb']; z = k['bole'] + (H * .92 - k['bole']) * f; p, rad = at(z); a = i * 2.39996 + r.normal(0, .3); w = k['wide'] * (np.sin(np.pi * np.clip((f + .06) / (1.06), 0, 1) ** (np.log(.5) / np.log(k['peak']))) ** .75 + .10); t = k['tilt'] * (1.12 - .5 * f); limb(p, unit(np.array((np.cos(a) * np.sin(t), np.sin(a) * np.sin(t), np.cos(t)))), w * r.uniform(.85, 1.1) / max(.55, np.sin(t)), max(.014, rad * .42), 1)
    tips.append((tr[-1][0], d, 3)); return segs, tips, r
def model(kind='loen'):
    k = KIND[kind]; segs, tips, r = skeleton(SEED) if kind == 'loen' else leader(k); P, Nn, U, I = [], [], [], []; SIDE = [10, 6, 4, 3, 3]
    T = np.array([t[0] for t in tips]); T = T[T[:, 2] > np.percentile(T[:, 2], 1)]; C = np.array((T[:, 0].mean(), T[:, 1].mean(), T[:, 2].mean() - .3)); ex = np.percentile(np.abs(T - C), 92, axis=0) + .3; inn = lambda p, m=1.30: np.linalg.norm((p - C) / ex) < m; T = np.array([t for t in T if inn(t)])
    for pts, lev in segs:
        if lev >= 3 and (not inn(pts[-1][0]) or r.random() < .15): continue        # ingen nøgne kviste uden for løvet
        while lev in (1, 2) and len(pts) > 2 and not inn(pts[-1][0]): pts = pts[:-1]
        n = SIDE[lev]; b = len(P); v = 0
        for k, (p, rad) in enumerate(pts):
            d = unit(pts[min(k + 1, len(pts) - 1)][0] - pts[max(k - 1, 0)][0]); u = unit(np.cross(d, (.31, .17, .93) if abs(d[2]) < .9 else (1, .1, 0))); w = np.cross(d, u); v += 0 if not k else np.linalg.norm(p - pts[k - 1][0]); fl = 1 + (.55 if lev == 0 and k == 0 else 0)
            for i in range(n): a = i * 2 * np.pi / n; o = u * np.cos(a) + w * np.sin(a); P.append(p + o * max(rad, .009) * fl); Nn.append(o); U.append((i / n, v))
            if k: I += [t for i in range(n) for t in (b + (k - 1) * n + i, b + (k - 1) * n + (i + 1) % n, b + k * n + (i + 1) % n, b + (k - 1) * n + i, b + k * n + (i + 1) % n, b + k * n + i)]
    return np.array(P), np.array(Nn), np.array(U), np.array(I), T, C, ex, r
def cards(T, C, ex, r, ncard, birk=0):
    """Blade som små kort omkring grenspidserne. Normalen peger ud fra kronen, så lyset falder blødt."""
    P, Nn, U, I, A = [], [], [], [], []
    for k in range(ncard):
        t = T[k * 7919 % len(T)] + r.normal(0, .20, 3); o = (t - C) / ex; d = unit(o + r.normal(0, .55, 3) + (0, 0, .15)); up = unit(d + r.normal(0, .5, 3)); s = unit(np.cross(up, r.normal(0, 1, 3))); sz = r.uniform(.62, .92); q = 3 if birk else r.integers(3); u0, v0 = (q % 2) * .5, (q // 2) * .5; b = len(P); nn = np.cross(s, up)
        dep = np.clip(np.linalg.norm(o), 0, 1.15); ao = .30 + .70 * min(1, dep) ** 1.7 * (.82 + .18 * np.clip(o[2], -1, 1))
        for a, h in ((-.5, 0), (.5, 0), (.5, 1), (-.5, 1)): p = t + s * a * sz + up * (h - .35) * sz; P.append(p); Nn.append(unit(unit((p - C) / ex) + .25 * nn * np.sign(nn @ d))); U.append((u0 + (a + .5) * .5, v0 + h * .5)); A.append(ao)
        I += [b, b + 1, b + 2, b, b + 2, b + 3]
    return np.array(P), np.array(Nn), np.array(U), np.array(I), np.array(A)
def to3(a): return np.stack([a[:, 0], a[:, 2], -a[:, 1]], 1)
def main():
    c, a = leaves(); M = []; out = []
    for kn, k in KIND.items():
        P, Nn, U, I, T, C, ex, r = model(kn); L = cards(T, C, ex, r, k['cards'], k.get('birk', 0)); print(kn, 'kviste', len(T), 'stamme-trekanter', len(I) // 3, 'krone', C.round(2), ex.round(2), 'top', L[0][:, 2].max().round(2), 'bredde', np.abs(L[0][:, :2]).max().round(2)); M.append((P, Nn, U, I, L, k))
        i16 = lambda a: b64(np.round(a * 3000), np.int16); i8 = lambda a: b64(np.round(a * 127), np.int8); u8b = lambda a: b64(np.round(np.clip(a, 0, 1) * 255), np.uint8); out.append(dict(kind=kn, bark=k['bark'], birk=k.get('birk', 0), wood=dict(pos=i16(to3(P)), nor=i8(to3(Nn)), idx=b64(I, np.uint16)), leaf=dict(pos=i16(to3(L[0])), nor=i8(to3(L[1])), uv=u8b(L[2]), ao=u8b(L[4]), idx=b64(L[3], np.uint16))))
    json.dump(out, open('materialer/trae.json', 'w'), separators=(',', ':'))
    # fjerne træer: samme model set forfra i Blender, 8 x 8 m
    img = bpy.data.images.new('b', 1024, 1024, alpha=True, float_buffer=True); buf = np.ones((1024, 1024, 4), np.float32); buf[..., :3] = c; buf[..., 3] = a; img.pixels.foreach_set(buf.ravel()); W = 8.4
    def scene(leaf, M):
        P, Nn, U, I, L, k = M
        reset(); img = bpy.data.images.new('b', 1024, 1024, alpha=True, float_buffer=True); img.colorspace_settings.name = 'Non-Color'; img.pixels.foreach_set(buf.ravel()); img.pack() if False else None; sc = bpy.context.scene; sc.cycles.transparent_max_bounces = 64; obs = []
        for (p, n, u, ix, ao), kind in ([((P, Nn, U, I, np.full(len(P), .8)), 0)] + ([(L, 1)] if leaf else [])):
            me = bpy.data.meshes.new('t'); me.from_pydata(p.tolist(), [], ix.reshape(-1, 3).tolist()); uv = me.uv_layers.new(name='uv'); uv.data.foreach_set('uv', u[ix].astype(np.float32).ravel()); 
            for nm, dat in (('n', n * .5 + .5), ('ao', np.repeat(ao[:, None], 3, 1))): at = me.attributes.new(nm, 'FLOAT_COLOR', 'POINT'); d = np.ones((len(p), 4), np.float32); d[:, :3] = dat; at.data.foreach_set('color', d.ravel())
            o = bpy.data.objects.new('t', me); sc.collection.objects.link(o); obs.append((o, kind))
        out = {}
        for md in ('c', 'n'):
            for o, kind in obs:
                m = bpy.data.materials.new('m'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); O = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'n' if md == 'n' else 'ao'
                if kind:
                    ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = img; ti.interpolation = 'Linear'; tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader'); gt = nt.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = .45; nt.links.new(ti.outputs['Alpha'], gt.inputs[0]); nt.links.new(gt.outputs[0], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], O.inputs[0])
                else: nt.links.new(e.outputs[0], O.inputs[0])
                if md == 'n': nt.links.new(at.outputs['Color'], e.inputs[0])
                else:
                    mu = nt.nodes.new('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(at.outputs['Color'], mu.inputs[0]); nt.links.new(mu.outputs[0], e.inputs[0])
                    if kind: nt.links.new(ti.outputs['Color'], mu.inputs[1])
                    else: mu.inputs[1].default_value = tuple(k['bark'])
                o.data.materials.clear(); o.data.materials.append(m)
            cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.ortho_scale = W; cam.location = (0, -50, W / 2 - .1); cam.rotation_euler = (np.pi / 2, 0, 0); cam.data.clip_end = 200; sc.render.resolution_x = sc.render.resolution_y = 512; sc.cycles.samples = 48; f = os.path.join(TMP, md + '.exr'); sc.render.filepath = f; bpy.ops.render.render(write_still=True); q = bpy.data.images.load(f, check_existing=False); q.colorspace_settings.name = 'Non-Color'; A = np.empty(512 * 512 * 4, np.float32); q.pixels.foreach_get(A); out[md] = A.reshape(512, 512, 4)
        al = out['c'][..., 3]; return bleed(out['c'][..., :3] / np.maximum(al, .02)[..., None], al), bleed(out['n'][..., :3] / np.maximum(al, .02)[..., None], al), al
    X = [[scene(lf, m) for lf in (True, False)] for m in M]; col, nr, al = (np.concatenate([np.concatenate([x[i] for x in row], 1) for row in X], 0) for i in range(3))     # en række pr. slags, sommer til venstre, nederst = løn
    Image.fromarray(u8(np.concatenate([srgb(np.clip(col, 0, 1)), al[..., None]], -1))).save('materialer/trae_fjern.webp', quality=86, method=6, exact=True)
    Image.fromarray(u8(np.stack([nr[..., 0], nr[..., 2], 1 - nr[..., 1]], -1))).save('materialer/trae_fjern_n.webp', quality=80, method=6)     # x = højre, y = op, z = mod kameraet
if __name__ == '__main__': main()
