# Bager belægninger, mure og tage i Blender. Hver flade kan gentages uden synlige samlinger.
# Ud: materialer/<nr>_<navn>_c.webp (farve / middelfarve) og _n.webp (normal x, normal y og skygge under hinanden, gråtoner).
# Skal kun køres igen, når en overflade ændres:  python3 materialer.py [navn ...]
import sys, os, numpy as np
from PIL import Image
from bl import *
from scipy.spatial import cKDTree
os.chdir(os.path.dirname(os.path.abspath(__file__))); N = 1024
rng = np.random.default_rng(7)
def tone(c, dv, dh=0.012): v = max(.25, 1 + rng.normal(0, dv)); return tuple(np.clip(np.array(c) * v * (1 + rng.normal(0, dh, 3) * .6), .01, 1))
def wrap(cx, cy, T, r): return [(cx + i * T, cy + j * T) for i in (-1, 0, 1) for j in (-1, 0, 1) if -r < cx + i * T < T + r and -r < cy + j * T < T + r]
def paving(T, nx, ny, joint, col, jcol, dv, off=.5, top=.02, dz=.002, **kw):
    g = Geo(); w, h = T / nx, T / ny
    for j in range(ny):
        for i in range(nx):
            c = tone(col, dv); z = top + rng.normal(0, dz); s = rng.integers(1 << 30)
            for x, y in wrap((i + .5 + (off if j % 2 else 0)) % nx * w, (j + .5) * h, T, w): g.stone(x, y, w - joint, h - joint, z, c, np.random.default_rng(s), **kw)
    g.quad(-1, -1, T + 1, T + 1, 0, jcol); return g
def brick():
    T, g = 2.0, Geo(); h = T / 30; cols = [(.50, .20, .12), (.44, .16, .10), (.56, .25, .15), (.38, .14, .10), (.30, .12, .10)]
    for j in range(30):                                                       # krydsforbandt: løbere og koppe skiftevis
        w = .25 if j % 2 == 0 else .125; n = round(T / w); o = [0, .0625, .125, .0625][j % 4]
        for i in range(n):
            c = tone(cols[rng.choice(5, p=[.36, .28, .2, .12, .04])], .10); z = .008 + rng.normal(0, .0012); s = rng.integers(1 << 30)
            for x, y in wrap(((i + .5) * w + o) % T, (j + .5) * h, T, w): g.stone(x, y, w - .012, h - .012, z, c, np.random.default_rng(s), rnd=.003, bev=.004, wob=.0008, tilt=.01)
    g.quad(-1, -1, 3, 3, 0, (.50, .47, .41)); return g, T
def pantiles():                                                               # røde vingetegl
    T, g = 2.2, Geo(); w, h = .22, T / 7
    for j in range(-1, 8):
        for i in range(-1, 11):
            rs = np.random.default_rng((i % 10) * 100 + j % 7); c = tuple(np.array((.46, .15, .08)) * (1 + rs.normal(0, .13)) * (1 + rs.normal(0, .012, 3))); V, K = [], 15
            u = np.linspace(0, 1, K); prof = .030 * np.sin(u * 2 * np.pi - .5) + .022 * np.exp(-((u - .97) / .05) ** 2); jit = rs.normal(0, .004)
            for t, up in ((0, .052), (.03, .058), (1, .0)):
                V += [((i + a * 1.04) * w, j * h + t * h * 1.12 - .02 + jit, up + p + .06) for a, p in zip(u, prof)]
            V += [((i + a * 1.04) * w, j * h - .02 + jit, p + .02) for a, p in zip(u, prof)]
            F = [(r * K + k, r * K + k + 1, (r + 1) * K + k + 1, (r + 1) * K + k) for r in range(2) for k in range(K - 1)] + [(3 * K + k, 3 * K + k + 1, k + 1, k) for k in range(K - 1)]
            g.add(V, F, c, (1, 0), True)
    g.quad(-1, -1, 4, 4, -.03, (.05, .03, .02)); return g, T
def slates():
    T, g = 2.4, Geo(); w, h = .3, .2
    for j in range(-2, 13):
        for i in range(-1, 9):
            rs = np.random.default_rng((i % 8) * 100 + j % 12 + 5); c = tuple(np.array((.30, .31, .33)) * (1 + rs.normal(0, .13))); x = (i + .5 * (j % 2)) * w; y = j * h; a = .004 + rs.normal(0, .0015); d = rs.normal(0, .003)
            z0, z1 = .016 + a, .002; g.add([(x + .002, y + d, z0 - .012), (x + w - .002, y + d, z0 - .012), (x + .002, y + d, z0), (x + w - .002, y + d, z0), (x + w - .002, y + h * 1.4, z1 - .01), (x + .002, y + h * 1.4, z1 - .01)], [(0, 1, 3, 2), (2, 3, 4, 5)], c)
    g.quad(-1, -1, 4, 4, -.05, (.03, .03, .03)); return g, T
def grass():
    T, g = 1.6, Geo(); g.quad(-1, -1, 3, 3, 0, (.07, .11, .03)); clump = pnoise(64, 1.2, 3)
    for k in range(52000):
        x, y = rng.random(2) * T; cl = clump[int(y / T * 64) % 64, int(x / T * 64) % 64]; L = max(.02, rng.normal(.042 + .008 * cl, .010)); a = rng.random() * 6.283; bend = rng.uniform(.3, 1.1); w = rng.uniform(.0022, .0042)
        dry = rng.random() < .07; c = tone((.34, .30, .13) if dry else (.13, .24, .05), .20, .08); dx, dy = np.cos(a), np.sin(a); pts = []
        for t in (0, .4, .75, 1): r = L * bend * t * t * .8 + L * .15 * t; pts.append((r * dx, r * dy, L * (t - .35 * bend * t * t), w * (1 - t * .85)))
        V = []; [V.extend([(x + p[0] - dy * p[3], y + p[1] + dx * p[3], p[2]), (x + p[0] + dy * p[3], y + p[1] - dx * p[3], p[2])]) for p in pts]; V = np.array(V)
        for i in ((-1, 0, 1) if (x < .1 or x > T - .1) else (0,)):
            for j in ((-1, 0, 1) if (y < .1 or y > T - .1) else (0,)): g.add(V + (i * T, j * T, 0), [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6)], c)
    return g, T
def cells(T, n, seed, relief):                                               # tilslag i asfalt / skærver: runde korn i forskellig højde
    r = np.random.default_rng(seed); p = r.random((n, 2)) * N; ix = np.stack(np.meshgrid(np.arange(N), np.arange(N)), -1).reshape(-1, 2) + .5
    d, i = cKDTree(p, boxsize=N).query(ix, k=2); d1, d2 = d[:, 0], d[:, 1]; e = np.clip((d2 - d1) / (d2 + d1) * 2.2, 0, 1); hgt = np.sqrt(1 - (1 - e) ** 2) * (.55 + .45 * r.random(n)[i[:, 0]])
    return hgt.reshape(N, N) * relief, r.random(n)[i[:, 0]].reshape(N, N), e.reshape(N, N)
def hnorm(H, T): d = T / N; return -(np.roll(H, -1, 1) - np.roll(H, 1, 1)) / (2 * d), -(np.roll(H, -1, 0) - np.roll(H, 1, 0)) / (2 * d)
def blender(g, T, ao, spp=12): reset(); r = shoot([g.obj()], 0, 0, T, T, N, N, spp=spp, ao=ao, ao_spp=20); n = r['nrm'][..., :3] * 2 - 1; z = np.maximum(n[..., 2], .25); return r['col'][..., :3].astype(float), n[..., 0] / z, n[..., 1] / z, r['ao'][..., 0].astype(float)
def micro(c, nx, ny, T, seed, amp, cv, big=.05):                              # fin overflade ovenpå formen
    H = pnoise(N, .9, seed, 20) * amp; dx, dy = hnorm(H, T); m = 1 + cv * pnoise(N, .55, seed + 1, 8) + big * pnoise(N, 1.4, seed + 2, 2, 24); return c * np.clip(m, .4, 1.8)[..., None], nx + dx, ny + dy
def m_flis(): T = 3.0; c, x, y, a = blender(paving(T, 10, 20, .008, (.47, .45, .42), (.16, .14, .12), .10, rnd=.004, bev=.006, wob=.0008, tilt=.006, dz=.0012), T, .03); return (*micro(c, x, y, T, 11, .00035, .07), a, T)
def m_chausse(): T = 2.6; c, x, y, a = blender(paving(T, 20, 24, .014, (.40, .38, .37), (.17, .15, .12), .17, bev=.016, rnd=.028, wob=.004, tilt=.07, dz=.003), T, .05); return (*micro(c, x, y, T, 21, .0006, .10), a, T)
def m_torv(): T = 3.2; c, x, y, a = blender(paving(T, 20, 32, .011, (.45, .45, .46), (.19, .18, .16), .15, rnd=.012, bev=.010, wob=.0025, tilt=.035, dz=.002), T, .04); return (*micro(c, x, y, T, 31, .0005, .11), a, T)
def m_fortov(): T = 2.4; c, x, y, a = blender(paving(T, 3, 4, .008, (.50, .49, .47), (.15, .14, .12), .05, rnd=.004, bev=.005, wob=.001, tilt=.003, dz=.001), T, .03); return (*micro(c, x, y, T, 41, .00035, .07, .07), a, T)
def m_asfalt():
    T = 2.0; H, v, e = cells(T, 26000, 5, .0022); x, y = hnorm(H + pnoise(N, 1.1, 6, 2) * .0004, T); l = .55 + .75 * v ** 2.2; l = l * (.45 + .55 * e) * (1 + .06 * pnoise(N, 1.3, 8, 2, 30)); return np.stack([l, l * .99, l * .97], -1) * .25, x * .8, y * .8, .55 + .45 * e, T
def m_skaerver():
    T = 2.0; H, v, e = cells(T, 3600, 15, .016); x, y = hnorm(H, T); l = (.6 + .7 * v) * (.25 + .75 * e) * (1 + .10 * pnoise(N, .6, 18, 10)); w = np.random.default_rng(3).random((N, N)) * 0 + v; return np.stack([l * (1 + .06 * w), l, l * (1 - .08 * w)], -1) * .3, np.clip(x, -1.2, 1.2), np.clip(y, -1.2, 1.2), .3 + .7 * e, T
def m_graes(): g, T = grass(); c, x, y, a = blender(g, T, .06, 16); f = .55; return c, x * f, y * f, a, T
def m_mursten():
    g, T = brick(); c, x, y, a = blender(g, T, .015); mo = np.clip((c[..., 2] / c[..., 0] - .45) / .3, 0, 1); v = c.mean(-1) / .27          # fugen kendes på blåtonen, så muren kan få enhver farve
    c = (v * (1 - mo) + mo)[..., None] * (1 - mo[..., None]) * .5 + mo[..., None] * np.array((.22, .5, .95)); _, x, y = micro(c, x, y, T, 51, .0004, 0, 0); m = np.clip(1 + .09 * pnoise(N, .55, 52, 8) + .06 * pnoise(N, 1.4, 53, 2, 24), .5, 1.6); return c * m[..., None], x, y, a, T
def m_puds(): T = 3.0; H = pnoise(N, 1.0, 61, 12) * .0007 + pnoise(N, 2.0, 62, 1, 12) * .002; x, y = hnorm(H, T); l = 1 + .022 * pnoise(N, .7, 63, 10) + .05 * pnoise(N, 1.6, 64, 1, 30); return np.stack([l, l * .997, l * .99], -1) * .5, x, y, np.clip(1 + .05 * pnoise(N, .8, 65, 20), 0, 1), T
def m_tegl(): g, T = pantiles(); c, x, y, a = blender(g, T, .08); return (*micro(c, x, y, T, 71, .0004, .08, .10), a, T)
def m_skifer(): g, T = slates(); c, x, y, a = blender(g, T, .02); return (*micro(c, x, y, T, 81, .0005, .08, .08), a, T)
LAY = ['flis', 'chausse', 'torv', 'fortov', 'asfalt', 'graes', 'mursten', 'puds', 'tegl', 'skifer', 'skaerver']
if __name__ == '__main__':
    for k, nm in enumerate(LAY):
        if len(sys.argv) > 1 and nm not in sys.argv[1:]: continue
        c, x, y, a, T = globals()['m_' + nm]()
        # farven gemmes relativt til middel (0,5 = middel), så byens egne farver bevares; mørke fuger følger med
        if nm != 'mursten': r = c / c.reshape(-1, 3).mean(0); g = r.mean(-1, keepdims=True); c = (g + (r - g) * (.45 if nm == 'graes' else 1)) * (.36 if nm == 'graes' else .5)
        c = np.clip(c, 0, 1); s = np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-6) ** (1 / 2.4) - .055)
        im = lambda A: Image.fromarray((np.clip(A[::-1], 0, 1) * 255 + .5).astype(np.uint8))
        l = 1 / np.sqrt(1 + x * x + y * y); im(s).save(f'materialer/{k:02d}_{nm}_c.webp', quality=80, method=6)
        im(np.concatenate([a, y * l * .5 + .5, x * l * .5 + .5])).save(f'materialer/{k:02d}_{nm}_n.webp', quality=42, method=6)
        print(nm, T, [os.path.getsize(f'materialer/{k:02d}_{nm}_{q}.webp') // 1024 for q in 'cn'], 'KB', flush=True)
