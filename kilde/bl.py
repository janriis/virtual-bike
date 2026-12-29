# Fælles hjælp til at bage teksturer i Blender (Cycles): modellér en flade, se den lige forfra, og gem farve, normal og skygge.
import bpy, os, tempfile, numpy as np
TMP = tempfile.mkdtemp()

class Geo:
    """Samler flader. Farven er lineær; mask = (detalje, glas)."""
    def __init__(s): s.nb = 0; s.v = []; s.f = []; s.c = []; s.m = []; s.sm = []; s.n = 0
    def add(s, verts, faces, col, mask=(1, 0), smooth=False):
        s.v.append(np.asarray(verts, float)); s.f += [tuple(i + s.n for i in f) for f in faces]
        s.c += [col] * len(faces); s.m += [mask] * len(faces); s.sm += [smooth] * len(faces); s.n += len(verts)
    def box(s, x0, y0, z0, x1, y1, z1, col, mask=(1, 0), bev=0.0):
        s.nb += 1; z1 += (s.nb % 23) * .00025                 # ingen helt sammenfaldende flader, ellers bliver skyggen sort
        b = min(bev, (x1 - x0) / 2.01, (y1 - y0) / 2.01)
        v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)]
        if b > 0:
            v += [(x0, y0, z1 - b), (x1, y0, z1 - b), (x1, y1, z1 - b), (x0, y1, z1 - b)]
        k = len(v) - 4
        v += [(x0 + b, y0 + b, z1), (x1 - b, y0 + b, z1), (x1 - b, y1 - b, z1), (x0 + b, y1 - b, z1)]
        f = [tuple(range(len(v) - 4, len(v)))]
        for r in range(0, k + 1, 4):
            f += [(r + i, r + (i + 1) % 4, r + 4 + (i + 1) % 4, r + 4 + i) for i in range(4)]
        s.add(v, f, col, mask)
    def quad(s, x0, y0, x1, y1, z, col, mask=(1, 0)):
        s.add([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)], col, mask)
    def stone(s, cx, cy, w, h, top, col, rng, rnd=0.012, bev=0.012, wob=0.003, tilt=0.03):
        """Afrundet sten med blød kant."""
        n = 28; ph = rng.uniform(0, 6.28, 3); q = np.linspace(0, np.pi / 2, 7); rd = min(rnd, w * .45, h * .45); a = np.concatenate([q + k * np.pi / 2 for k in range(4)])
        ux = np.concatenate([[sx * (w / 2 - rd)] * 7 for sx in (1, -1, -1, 1)]) + rd * np.cos(a); uy = np.concatenate([[sy * (h / 2 - rd)] * 7 for sy in (1, 1, -1, -1)]) + rd * np.sin(a)
        k = 1 + wob / min(w, h) * (np.sin(2 * a + ph[0]) + np.sin(3 * a + ph[1]) + .6 * np.sin(5 * a + ph[2])); ux, uy = ux * k, uy * k
        tx, ty = rng.normal(0, tilt, 2); V = []
        for t in np.linspace(0, 1, 5):                 # kantprofil
            ins = bev * (1 - np.cos(t * np.pi / 2)); z = top - bev * (1 - np.sin(t * np.pi / 2))
            V += [(cx + x, cy + y, (z if t else -.05) + tx * x + ty * y) for x, y in zip(ux * (1 - 2 * ins / w), uy * (1 - 2 * ins / h))]
        F = [(r * n + i, r * n + (i + 1) % n, (r + 1) * n + (i + 1) % n, (r + 1) * n + i) for r in range(4) for i in range(n)]
        s.add(V, F, col, (1, 0), True); s.add(V[4 * n:], [tuple(range(n))], col, (1, 0))
    def obj(s, name='g'):
        me = bpy.data.meshes.new(name); me.from_pydata(np.concatenate(s.v).tolist(), [], s.f)
        for nm, dat in (('col', s.c), ('msk', [(a, b, 0) for a, b in s.m])):
            at = me.attributes.new(nm, 'FLOAT_COLOR', 'FACE'); d = np.ones((len(s.f), 4), np.float32); d[:, :3] = dat; at.data.foreach_set('color', d.ravel())
        me.polygons.foreach_set('use_smooth', s.sm); me.update()
        o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0
    sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.image_settings.color_depth = '32'; sc.render.film_transparent = True
    sc.render.image_settings.color_mode = 'RGBA'; return sc

def material(mode, ao=0.25):
    m = bpy.data.materials.new(mode); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); nt.links.new(e.outputs[0], out.inputs[0])
    if mode in ('col', 'msk'):
        a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = mode; nt.links.new(a.outputs['Color'], e.inputs[0])
    elif mode == 'nrm':
        g = nt.nodes.new('ShaderNodeNewGeometry'); v = nt.nodes.new('ShaderNodeVectorMath'); v.operation = 'MULTIPLY_ADD'
        v.inputs[1].default_value = (.5, .5, .5); v.inputs[2].default_value = (.5, .5, .5); nt.links.new(g.outputs['Normal'], v.inputs[0]); nt.links.new(v.outputs[0], e.inputs[0])
    else:
        a = nt.nodes.new('ShaderNodeAmbientOcclusion'); a.inputs['Distance'].default_value = ao; a.samples = 16; nt.links.new(a.outputs['AO'], e.inputs[0])
    return m

def shoot(objs, x0, y0, x1, y1, px, py, modes=('col', 'nrm', 'ao'), spp=16, ao=0.25, view='top', ao_spp=24):
    """Retvinklet billede af rektanglet. Række 0 er nederst. view='front' ser langs +y (til træer)."""
    sc = bpy.context.scene; cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.type = 'ORTHO'; w, h = x1 - x0, y1 - y0; cam.data.ortho_scale = max(w, h) if px >= py else h; cam.data.clip_end = 200
    cam.data.sensor_fit = 'HORIZONTAL' if w >= h else 'VERTICAL'; cam.data.ortho_scale = max(w, h)
    if view == 'top': cam.location = ((x0 + x1) / 2, (y0 + y1) / 2, 50)
    else: cam.location = ((x0 + x1) / 2, -50, (y0 + y1) / 2); cam.rotation_euler = (np.pi / 2, 0, 0)
    sc.render.resolution_x, sc.render.resolution_y = px, py; res = {}
    sc.render.pixel_aspect_x = 1; sc.render.pixel_aspect_y = (h / py) / (w / px)
    for md in modes:
        mt = material(md, ao); sc.cycles.samples = ao_spp if md == 'ao' else spp
        for o in objs: o.data.materials.clear(); o.data.materials.append(mt)
        p = os.path.join(TMP, md + '.exr'); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
        im = bpy.data.images.load(p, check_existing=False); im.colorspace_settings.name = 'Non-Color'; a = np.empty(px * py * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); res[md] = a.reshape(py, px, 4)
    bpy.data.objects.remove(cam); return res

def pnoise(n, beta, seed, lo=1, hi=1e9):
    """Støj der kan gentages uden samling: spektrum f^-beta, middel 0, spredning 1."""
    r = np.random.default_rng(seed); f = np.hypot(*np.meshgrid(np.fft.fftfreq(n) * n, np.fft.fftfreq(n) * n)); a = np.where((f >= lo) & (f <= hi), np.maximum(f, 1) ** -beta, 0)
    x = np.fft.ifft2(a * np.exp(2j * np.pi * r.random((n, n)))).real; return (x - x.mean()) / x.std()
