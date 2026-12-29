# Facader modelleret i Blender: vinduer med dybde, karme, sprosser, sålbænke, døre og butiksfronter.
# Hver stil giver materialer/<felt>_<stil>.webp (farve; alfa = hvor detaljen dækker murens egen farve)
# og _n.webp (R,G = normal, B = skygge i hjørner, A = 128 mur/karme, 255 glas).
# Tager ca. 5 minutter og skal kun køres igen, når en facade ændres. byg.sh kører kun 'facade.py atlas' (butiksvinduernes fotos).
# Stil: 0 pudset, 1 mursten, 2 bindingsværk, 3 moderne. Et felt er 2,6 m bredt.
import os, sys, json, numpy as np
from PIL import Image, ImageEnhance, ImageOps
from bl import *
os.chdir(os.path.dirname(os.path.abspath(__file__)))
WHITE, CREAM, SAND, WOOD, ZINC, DARK = (.72, .71, .67), (.66, .64, .58), (.52, .46, .36), (.018, .015, .012), (.30, .31, .32), (.022, .024, .028)
GL = (1, 1); D = (1, 0); W0 = (0, 0)
def wall(g, w, h, holes, z=0.0, col=(.5, .5, .5), mask=W0):
    """Mur med huller: opdeles i felter efter hullernes kanter."""
    xs = sorted({0, w, *[v for q in holes for v in (q[0], q[2])]}); ys = sorted({0, h, *[v for q in holes for v in (q[1], q[3])]}); xs[0], xs[-1] = -.5, w + .5; ys[0], ys[-1] = -.5, h + .5
    for x0, x1 in zip(xs, xs[1:]):
        for y0, y1 in zip(ys, ys[1:]):
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            if not any(q[0] < mx < q[2] and q[1] < my < q[3] for q in holes): g.quad(x0, y0, x1, y1, z, col, mask)
def reveal(g, x0, y0, x1, y1, d, col=(.4, .39, .37)):
    for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))): g.add([(*a, 0), (*b, 0), (*b, -d), (*a, -d)], [(0, 1, 2, 3)], col, D)
def pane(g, x0, y0, x1, y1, z, curt=True):
    n = 10                                                                    # mørkt rum med lidt lys nederst, gardiner i siderne
    for k in range(n): t = k / n; c = .030 - .020 * t; g.quad(x0, y0 + (y1 - y0) * t, x1, y0 + (y1 - y0) * (t + 1 / n), z, (c, c * 1.02, c * 1.08), GL)
    if curt:
        for s in (0, 1):
            w = (x1 - x0) * .17
            for k in range(9): a = x0 + w * k / 9 if s == 0 else x1 - w * (k + 1) / 9; v = .20 + .09 * np.sin(k * 2.3 + s); g.quad(a, y0, a + w / 9, y1, z + .001, (v, v * .97, v * .9), GL)
def sash(g, x0, y0, x1, y1, bars, z=-.09, col=WHITE, fr=.055, bar=.024, curt=True, cas=2):
    """Karm + rammer (cas = antal fag) + sprosser foran ruden."""
    pane(g, x0, y0, x1, y1, z - .035, curt)
    B = lambda a, b, c, d, zz, bv=.006: g.box(a, b, z - .06, c, d, zz, col, D, bv)
    B(x0, y0, x0 + fr, y1, z + .02); B(x1 - fr, y0, x1, y1, z + .02); B(x0, y0, x1, y0 + fr, z + .02); B(x0, y1 - fr, x1, y1, z + .02)
    for k in range(1, cas): m = x0 + (x1 - x0) * k / cas; B(m - .038, y0 + fr, m + .038, y1 - fr, z + .025)
    for c in range(cas):
        a = x0 + (x1 - x0) * c / cas + (.038 if c else fr); b = x0 + (x1 - x0) * (c + 1) / cas - (.038 if c < cas - 1 else fr); q = .030
        B(a + .006, y0 + fr + .006, a + q, y1 - fr - .006, z + .008); B(b - q, y0 + fr + .006, b - .006, y1 - fr - .006, z + .008); B(a, y0 + fr + .006, b, y0 + fr + q, z + .008); B(a, y1 - fr - q, b, y1 - fr - .006, z + .008)
        for k in range(1, bars[1]): y = y0 + (y1 - y0) * k / bars[1]; B(a, y - bar / 2, b, y + bar / 2, z + .004, .008)
        for k in range(1, bars[0] // cas): x = a + (b - a) * k / (bars[0] // cas); B(x - bar / 2, y0 + fr, x + bar / 2, y1 - fr, z + .004, .008)
def window(g, H, x, ytop, w, h, st, bars=(2, 3)):
    x0, x1, y1, y0 = x, x + w, H - ytop, H - ytop - h; H_ = (x0, y0, x1, y1)
    reveal(g, x0, y0, x1, y1, .16, (.42, .41, .38) if st != 1 else (.30, .15, .10)); sash(g, x0, y0, x1, y1, bars, col=WHITE if st != 2 else CREAM)
    if st == 1:                                                               # murstik og sålbænk
        n = 15; tw = w + .20
        for k in range(n): v = .9 + .25 * ((k * 7919) % 5) / 5; g.box(x0 - .10 + tw * k / n + .005, y1 + .012, -.02, x0 - .10 + tw * (k + 1) / n - .005, y1 + .235, .012, (.30 * v, .125 * v, .08 * v), D, .004)
        g.box(x0 - .10, y1 + .008, -.02, x1 + .10, y1 + .239, .003, (.42, .39, .33), D); g.box(x0 - .09, y0 - .085, -.1, x1 + .09, y0, .055, SAND, D, .012)
    elif st == 0:                                                             # profileret indfatning, gesims og sålbænk
        for a, b, c, d in ((x0 - .13, y0, x0, y1 + .13), (x1, y0, x1 + .13, y1 + .13), (x0 - .13, y1, x1 + .13, y1 + .13)): g.box(a, b, -.01, c, d, .028, WHITE, D, .010); 
        g.box(x0 - .16, y1 + .13, -.01, x1 + .16, y1 + .20, .075, WHITE, D, .02); g.box(x0 - .16, y0 - .08, -.10, x1 + .16, y0, .075, (.60, .59, .56), D, .016)
    else: 
        for a, b, c, d in ((x0 - .05, y0 - .04, x0, y1 + .05), (x1, y0 - .04, x1 + .05, y1 + .05), (x0 - .05, y1, x1 + .05, y1 + .05), (x0 - .07, y0 - .06, x1 + .07, y0)): g.box(a, b, -.05, c, d, .03, CREAM, D, .008)
    return H_
def modern(g, H, x, ytop, w, h):
    x0, x1, y1, y0 = x, x + w, H - ytop, H - ytop - h; reveal(g, x0, y0, x1, y1, .2, (.10, .10, .11)); z = -.12; pane(g, x0, y0, x1, y1, z - .03, False)
    B = lambda a, b, c, d: g.box(a, b, z - .05, c, d, z + .02, (.30, .31, .32), D, .005)
    B(x0, y0, x0 + .05, y1); B(x1 - .05, y0, x1, y1); B(x0, y0, x1, y0 + .05); B(x0, y1 - .05, x1, y1); B((x0 + x1) / 2 - .03, y0, (x0 + x1) / 2 + .03, y1); B(x0, y1 - h * .3 - .02, x1, y1 - h * .3 + .02); g.box(x0 - .04, y0 - .04, -.1, x1 + .04, y0, .05, ZINC, D, .008); return x0, y0, x1, y1
def beam(g, x0, y0, x1, y1): g.box(x0, y0, -.03, x1, y1, .014, tuple(np.array(WOOD) * 1.5), D, .008)
def timber(g, w, H, bays, wt, wb):                                            # bindingsværk; wt/wb = vinduets top og bund fra oven
    bw = w / bays; beam(g, -.2, H - .14, w + .2, H + .2); beam(g, -.2, -.2, w + .2, .13); beam(g, -.2, H - wb - .26, w + .2, H - wb - .16)
    for b in range(bays + 1):
        beam(g, b * bw - .065, .13, b * bw + .065, H - .14)
        if b < bays:
            for q in (.25, .75): beam(g, (b + q) * bw - .05, .13, (b + q) * bw + .05, H - .14)
            if b % 2 == 0: a, c = np.array((b * bw + .07, .13)), np.array(((b + .25) * bw - .05, H - wb - .26)); t = c - a; t = t / np.hypot(*t); p = np.array((-t[1], t[0])) * .05; g.add([(*(a - p), .010), (*(a + p), .010), (*(c + p), .010), (*(c - p), .010)], [(3, 2, 1, 0)], tuple(np.array(WOOD) * 1.5), D)
def door(g, H, st):
    xc = 2.6 * 1.5; x0, x1, y0, y1 = xc - .53, xc + .53, .18, H - .66; z = -.10
    col = [(.012, .042, .030), (.028, .013, .008), (.085, .030, .010), (.014, .016, .020)][st]; fr = [WHITE, WHITE, tuple(np.array(WOOD) * 1.5), DARK][st]
    reveal(g, x0, y0, x1, y1, .16); 
    for a, b, c, d in ((x0 - .12, 0.1, x0, y1 + .12), (x1, .1, x1 + .12, y1 + .12), (x0 - .12, y1, x1 + .12, y1 + .12)): g.box(a, b, -.01, c, d, .035, fr, D, .012)
    if st == 0: g.box(x0 - .18, y1 + .12, -.01, x1 + .18, y1 + .20, .10, fr, D, .02)
    g.box(x0, y0, z - .06, x1, y1, z, col, D); top = y1 - .52
    pane(g, x0 + .07, top + .05, x1 - .07, y1 - .06, z + .001, False); g.box(x0, top - .04, z - .02, x1, top + .04, z + .05, fr, D, .01)             # overvindue og tværpost
    for a, b in ((y0 + .12, y0 + .86), (y0 + .98, top - .14)):
        for s in (0, 1):
            p0 = x0 + .10 + s * .46; p1 = p0 + .40; g.box(p0, a, z - .02, p1, b, z + .012, tuple(np.array(col) * 1.25), D, .012); g.box(p0 + .05, a + .05, z - .02, p1 - .05, b - .05, z + .026, col, D, .014)
    g.box(x1 - .13, y0 + .90, z, x1 - .09, y0 + 1.06, z + .05, (.55, .42, .16), D, .01); g.box(x0 - .22, 0, -.05, x1 + .22, y0, .12, (.34, .33, .31), D, .02); return x0, y0, x1, y1
def save(r, name):
    c, m = r['col'], r['msk'][..., :2]; a = np.clip(m[..., 0], 0, 1); rgb = c[..., :3] / np.maximum(a, .02)[..., None]
    # murens grå skal ikke smitte af på kanterne
    rgb = np.where(a[..., None] > .02, (c[..., :3] - .5 * (1 - a)[..., None]) / np.maximum(a, .02)[..., None], .3); rgb = np.clip(rgb, 0, 1)
    s = np.where(rgb <= .0031308, rgb * 12.92, 1.055 * np.maximum(rgb, 1e-6) ** (1 / 2.4) - .055); u8 = lambda A: (np.clip(A[::-1], 0, 1) * 255 + .5).astype(np.uint8)
    Image.fromarray(u8(np.concatenate([s, a[..., None]], -1))).save(f'materialer/{name}.webp', lossless=True, method=6, exact=True); n = r['nrm']; Image.fromarray(u8(np.concatenate([n[..., :2], r['ao'][..., :1], (.5 + .5 * np.clip(m[..., 1:2], 0, 1))], -1))).save(f'materialer/{name}_n.webp', quality=82, method=6, exact=True)
    return s, m, n, r['ao'][..., 0]
def render(g, w, h, px, py): reset(); return shoot([g.obj()], 0, 0, w, h, px, py, modes=('col', 'msk', 'nrm', 'ao'), spp=16, ao=.35, ao_spp=32)
def upper(st):
    w, h = 2.6, 2.92; g = Geo()
    if st == 3: q = modern(g, h, .26, h * .2, 2.08, h * .52); g.box(-.1, h - .02, -.02, w + .1, h + .1, .001, (.25, .25, .25), D)
    elif st == 2: q = window(g, h, 2.6 * .27 + .05, h * .24, 2.6 * .46 - .10, h * .46, 2, (2, 2)); timber(g, w, h, 1, h * .24, h * .70)
    else:
        q = window(g, h, 2.6 * .29, h * .22, 2.6 * .42, h * .5, st)
        if st == 0: g.box(-.2, h - .09, -.02, w + .2, h + .2, .05, WHITE, D, .02); g.box(-.2, h - .13, -.02, w + .2, h - .09, .025, (.6, .59, .56), D, .01)
        else: [g.box(k * .0867 + .005, h - .11, -.02, (k + 1) * .0867 - .005, h + .1, .014, (.27 * (1 + .1 * (k % 3)), .11, .07), D, .004) for k in range(30)]
    wall(g, w, h, [q]); save(render(g, w, h, 512, 576), f'upper_{st}')
def ground(st):
    w, h = 10.4, 3.41; g = Geo(); Q = []
    for b in (0, 2, 3):
        x = b * 2.6
        if st == 3: Q.append(modern(g, h, x + .26, .71, 2.08, 1.73))
        elif st == 2: Q.append(window(g, h, x + 2.6 * .27 + .05, .85, 2.6 * .46 - .1, 1.26, 2, (2, 2)))
        else: Q.append(window(g, h, x + 2.6 * .29, .79, 2.6 * .42, 1.52, st))
    Q.append(door(g, h, st))
    if st == 2: timber(g, w, h, 4, .81, 2.13)
    for a, b in ((-.2, 3.9 - .77), (3.9 + .77, w + .2)): g.box(a, -.1, -.05, b, .44, .035, (.085, .08, .075) if st != 2 else (.03, .028, .025), D, .015)
    if st == 0: g.box(-.2, h - .09, -.02, w + .2, h + .2, .05, WHITE, D, .02)
    wall(g, w, h, Q); save(render(g, w, h, 2048, 672), f'ground_res_{st}')
def shop():
    """Butiksfront: pilastre, gesims, skiltebånd, brystning, to udstillingsvinduer og en tilbagetrukket glasdør. Ruderne får fotos bagefter."""
    w, h = 10.4, 3.41; k = 98.46; g = Geo(); F, F2 = (.030, .034, .040), (.052, .056, .063); Q = [(34 / k, 34 / k, 406 / k, (336 - 82) / k), (618 / k, 34 / k, 990 / k, (336 - 82) / k), (440 / k, 0, 584 / k, (336 - 76) / k)]
    for x0, y0, x1, y1 in Q[:2]:
        reveal(g, x0, y0, x1, y1, .10, F); g.quad(x0, y0, x1, y1, -.09, (.3, .3, .3), GL); m = (x0 + x1) / 2
        for a, b, c, d in ((x0, y0, x0 + .05, y1), (x1 - .05, y0, x1, y1), (x0, y0, x1, y0 + .06), (x0, y1 - .05, x1, y1), (m - .03, y0, m + .03, y1)): g.box(a, b, -.12, c, d, -.04, F2, D, .008)
        g.box(x0 - .02, .0, -.02, x1 + .02, y0 - .04, .02, F2, D, .012); g.box(x0 - .04, y0 - .05, -.05, x1 + .04, y0, .06, F2, D, .012)
    x0, y0, x1, y1 = Q[2]; reveal(g, x0, y0, x1, y1, .45, F); g.quad(x0, y0, x1, y1, -.45, F, D); a, b, c, d = 462 / k, 14 / k, 562 / k, (336 - 88) / k; g.quad(a, b, c, d, -.40, (.2, .2, .2), GL)
    for p in ((a - .07, b - .1, a, d + .07), (c, b - .1, c + .07, d + .07), (a, d, c, d + .07), (a, b - .12, c, b + .04)): g.box(p[0], p[1], -.45, p[2], p[3], -.36, F2, D, .008)
    g.box(548 / k, 1.0, -.36, 554 / k, 1.5, -.31, (.6, .6, .57), D, .01); g.box(x0, -.1, -.45, x1, .05, -.01, (.30, .29, .27), D)
    for x in (.12, 422 / k, 602 / k, w - .12): g.box(x - .10, .02, -.02, x + .10, (336 - 72) / k, .045, F2, D, .014); g.box(x - .13, 0, -.02, x + .13, .22, .07, F2, D, .012)
    g.box(-.2, (336 - 70) / k, -.02, w + .2, (336 - 18) / k, .06, F, D, .012); g.box(-.2, (336 - 18) / k, -.02, w + .2, h + .2, .16, CREAM, D, .03); g.box(-.2, (336 - 24) / k, -.02, w + .2, (336 - 18) / k, .11, CREAM, D, .02)
    wall(g, w, h, Q, col=F, mask=D); return save(render(g, w, h, 1536, 504), 'ground_shop')
def atlas():
    KINDS = json.load(open('scene.json'))['disp']; base = Image.open('materialer/ground_shop.webp').convert('RGB'); n = Image.open('materialer/ground_shop_n.webp'); gl = n.split()[3].point(lambda v: max(0, min(255, (v - 128) * 2))); z = 1.25; base = base.resize((1280, 420), Image.LANCZOS); gl = gl.resize((1280, 420), Image.LANCZOS); out = Image.new('RGB', (1280, 420 * len(KINDS)))            # højst 8192 punkter høj
    for k, name in enumerate(KINDS):
        p = f'shopphotos/{name}.jpg'; ph = Image.open(p if k and os.path.exists(p) else 'shopphotos/neutral.jpg').convert('RGB'); lay = Image.new('RGB', base.size)
        for j, x in enumerate((34, 618)): lay.paste(ImageEnhance.Brightness(ImageOps.fit(ph if j == 0 else ImageOps.mirror(ph), (465, 275), Image.LANCZOS, centering=(.5, .55))).enhance(.92), (int(x * z), int(82 * z)))
        lay.paste(ImageEnhance.Brightness(ImageOps.fit(ph, (126, 294), Image.LANCZOS)).enhance(.6), (int(462 * z), int(88 * z)))
        out.paste(Image.composite(lay, base, gl), (0, 420 * (len(KINDS) - 1 - k)))
    out.save('tex_shop_atlas.webp', quality=82, method=6)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a: {'upper': lambda: [upper(s) for s in range(4)], 'ground': lambda: ground(int(a[1])), 'shop': lambda: (shop(), atlas()), 'atlas': atlas}[a[0]]()
    else:
        import subprocess; jobs = [['upper'], *[['ground', str(s)] for s in range(4)], ['shop']]                 # to ad gangen
        for i in range(0, len(jobs), 2):
            for p in [subprocess.Popen([sys.executable, __file__, *j], stdout=subprocess.DEVNULL) for j in jobs[i:i + 2]]:
                if p.wait(): sys.exit('facade.py fejlede')
