# Klosterkirken on Kirkepladsen, modelled from Google Street View (Oct 2025) and Trap Danmark's description:
# a long red-brick Gothic nave with a steep red tile roof, a stepped west gable with white blind niches, tall pointed windows between
# buttresses, a polygonal east end, a tower on the north side that only just clears the ridge and carries the dome and spire from 1766,
# and a two-storey west wing running north along Kirkepladsen.
import math
from shapely.geometry import Polygon, box
from shapely.affinity import affine_transform

O = (113.1, -245.3); D = (0.9985, 0.0551); N = (-D[1], D[0])      # local frame: u along the nave (east), w across (north)
def W(u, w, z): return [O[0] + u * D[0] + w * N[0], O[1] + u * D[1] + w * N[1], z]
def loc(x, y): return ((x - O[0]) * D[0] + (y - O[1]) * D[1], (x - O[0]) * N[0] + (y - O[1]) * N[1])
BRICK = (0.55, 0.21, 0.13); WHITE = (0.88, 0.87, 0.83); DOOR = (0.30, 0.17, 0.08); STONE = (0.62, 0.56, 0.50)
NW, UE = 11.95, 42.8          # nave width, and where the straight nave ends and the polygonal east end begins
HE, HR = 10.5, 18.0           # nave eaves and ridge
WE, WR = 6.8, 11.0            # wing eaves and ridge
TU0, TU1, TW0, TW1, TH = 14.0, 20.5, 9.8, 16.3, 20.5   # tower

def pointed(u, w, z0, z1, wd, plane, off):
    """pointed-arch outline (window or door) as a polygon; plane 'S','N' (walls along u) or 'W','E' (walls along w)"""
    pr = [(-wd / 2, z0), (wd / 2, z0), (wd / 2, z1 - wd * 0.75), (wd * 0.28, z1 - wd * 0.28), (0, z1), (-wd * 0.28, z1 - wd * 0.28), (-wd / 2, z1 - wd * 0.75)]
    if plane in 'SN': return [W(u + a, w + off, z) for a, z in pr]
    return [W(u + off, w + a, z) for a, z in pr]
def rect(u, w, z0, z1, wd, plane, off):
    pr = [(-wd / 2, z0), (wd / 2, z0), (wd / 2, z1), (-wd / 2, z1)]
    if plane in 'SN': return [W(u + a, w + off, z) for a, z in pr]
    return [W(u + off, w + a, z) for a, z in pr]
OUT = dict(S=[-N[0], -N[1], 0], N=[N[0], N[1], 0], W=[-D[0], -D[1], 0], E=[D[0], D[1], 0])

def build(poly):
    """poly: the church footprint from OpenStreetMap. Returns building dicts for prep.py."""
    L = Polygon([loc(x, y) for x, y in poly.exterior.coords])                      # footprint in the local frame
    back = lambda g: Polygon([W(u, w, 0)[:2] for u, w in g.exterior.coords])
    big = lambda g: max(g.geoms, key=lambda q: q.area) if hasattr(g, 'geoms') else g
    nave = big(L.intersection(box(-5, -5, 60, NW))); wing = big(L.intersection(box(-5, NW, 12.2, 60))); strip = big(L.intersection(box(12.2, NW, 60, 60)))
    F = []                                                                          # extra faces of the nave/tower
    add = lambda pts, m, out, col=None: F.append(dict(p=pts, m=m, out=out, col=list(col) if col else None))
    # nave roof and polygonal east end
    wm = NW / 2; R = W(UE, wm, HR); a = W(UE, 0, HE); c = W(UE, NW, HE); tip = W(UE + 4.6, wm, HE)
    roof = [[W(-0.2, -0.3, HE - 0.35), W(UE, -0.3, HE - 0.35), R, W(-0.2, wm, HR)], [W(UE, NW + 0.3, HE - 0.35), W(-0.2, NW + 0.3, HE - 0.35), W(-0.2, wm, HR), R],
            [a, tip, R], [tip, c, R]]
    # stepped west gable (both faces) with white blind niches, the big west window and the portal
    steps = 6; top = HR + 1.7; prof = [(-0.35, 0), (-0.35, HE)]
    for k in range(steps): z = HE + (k + 1) * (top - HE) / steps; prof += [(-0.35 + k * (wm + 0.35) / steps, z), (-0.35 + (k + 1) * (wm + 0.35) / steps, z)]
    prof = prof[:-1] + [(wm - 0.55, top), (wm + 0.55, top)] + [(2 * wm - w_, z) for w_, z in reversed(prof[:-1])]
    for u_, o in ((0.0, 'W'), (0.45, 'E')): add([W(u_, w_, z) for w_, z in (prof if o == 'W' else [p for p in prof if p[1] >= HE - 0.01])], 'wall', OUT[o], BRICK)
    for j in range(-3, 4):
        zt = HE + (steps - abs(j)) * (top - HE) / steps - 0.55 if j else top - 0.6
        add(rect(-0.05, wm + j * 1.55, HE + 0.9, max(HE + 2.0, zt - 0.3), 0.62, 'W', 0), 'wall', OUT['W'], WHITE)
    add(pointed(-0.06, wm, 4.6, 9.9, 2.6, 'W', 0), 'glass', OUT['W']); add(pointed(-0.07, wm, 0, 3.5, 2.1, 'W', 0), 'wall', OUT['W'], DOOR)
    # tall pointed windows between the buttresses on the south side, and where the north wall is free
    for u in (5.3, 10.9, 16.4, 22.2, 28.0, 33.6, 39.4): add(pointed(u, -0.06, 3.4, 9.0, 1.7, 'S', 0), 'glass', OUT['S'])
    for u in (24.5, 30.0, 36.0, 40.5): add(pointed(u, NW + 0.06, 5.2, 9.0, 1.5, 'N', 0), 'glass', OUT['N'])
    # tower: brick shaft, then the dome and the slender spire in dark metal
    for pts, o in (([W(TU0, TW0, 0), W(TU1, TW0, 0), W(TU1, TW0, TH), W(TU0, TW0, TH)], 'S'), ([W(TU1, TW1, 0), W(TU0, TW1, 0), W(TU0, TW1, TH), W(TU1, TW1, TH)], 'N'),
                   ([W(TU0, TW1, 0), W(TU0, TW0, 0), W(TU0, TW0, TH), W(TU0, TW1, TH)], 'W'), ([W(TU1, TW0, 0), W(TU1, TW1, 0), W(TU1, TW1, TH), W(TU1, TW0, TH)], 'E')):
        add(pts, 'wall', OUT[o], BRICK)
    cu, cw = (TU0 + TU1) / 2, (TW0 + TW1) / 2
    for o, (uu, ww) in (('S', (cu, TW0 - 0.05)), ('N', (cu, TW1 + 0.05)), ('W', (TU0 - 0.05, cw)), ('E', (TU1 + 0.05, cw))):     # belfry openings and a clock face
        add(pointed(uu if o in 'SN' else uu, ww if o in 'SN' else ww, 16.2, 18.6, 1.0, o, 0), 'glass', OUT[o])
        add(rect(uu, ww, 19.0, 20.0, 1.0, o, -0.02 if o in 'SW' else 0.02), 'wall', OUT[o], WHITE)
    add([W(TU0 - 0.2, TW0 - 0.2, TH), W(TU1 + 0.2, TW0 - 0.2, TH), W(TU1 + 0.2, TW1 + 0.2, TH), W(TU0 - 0.2, TW1 + 0.2, TH)], 'dark', [0, 0, 1])
    rings = [(3.25, TH), (3.1, TH + 1.1), (2.4, TH + 2.2), (1.25, TH + 3.0), (0.95, TH + 3.2), (0.95, TH + 4.9), (1.2, TH + 5.1), (0.55, TH + 6.4), (0.05, TH + 11.0)]
    oct_ = lambda r, z: [W(cu + r * math.cos(math.pi / 8 + k * math.pi / 4), cw + r * math.sin(math.pi / 8 + k * math.pi / 4), z) for k in range(8)]
    for (r0, z0), (r1, z1) in zip(rings, rings[1:]):
        A, B = oct_(r0, z0), oct_(r1, z1)
        for k in range(8):
            mid = [(A[k][0] + A[(k + 1) % 8][0]) / 2 - W(cu, cw, 0)[0], (A[k][1] + A[(k + 1) % 8][1]) / 2 - W(cu, cw, 0)[1], 0.3]
            add([A[k], A[(k + 1) % 8], B[(k + 1) % 8], B[k]], 'dark', mid)
    # west wing: ridge runs north, gable to the north, two rows of white-framed round-topped windows towards Kirkepladsen and the yard
    wb = wing.bounds; u0, u1, w1 = wb[0] - 0.25, wb[2] + 0.25, wb[3]; um = (wb[0] + wb[2]) / 2
    wroof = [[W(u0, w1 + 0.25, WE - 0.3), W(u0, NW, WE - 0.3), W(um, NW, WR), W(um, w1 + 0.25, WR)], [W(u1, NW, WE - 0.3), W(u1, w1 + 0.25, WE - 0.3), W(um, w1 + 0.25, WR), W(um, NW, WR)]]
    WF = [dict(p=[W(wb[0], w1, WE), W(wb[2], w1, WE), W(um, w1, WR)], m='wall', out=OUT['N'], col=list(BRICK))]
    w_ = NW + 2.2
    while w_ < w1 - 1.5:
        for z0 in (1.1, 4.1):
            for o, uu, off in (('W', wb[0], -0.05), ('E', wb[2], 0.05)):
                WF.append(dict(p=rect(uu + off, w_, z0 - 0.12, z0 + 1.95, 1.15, o, 0), m='wall', out=OUT[o], col=list(WHITE)))
                WF.append(dict(p=pointed(uu + off * 1.6, w_, z0, z0 + 1.8, 0.9, o, 0), m='glass', out=OUT[o], col=None))
        w_ += 2.7
    ring = lambda g: [list(q) for q in back(g).exterior.coords][:-1]
    return [dict(sfx='h0', ring=ring(nave), H=HE, roofparts=roof, faces=F),
            dict(sfx='h1', ring=ring(wing), H=WE, roofparts=wroof, faces=WF),
            dict(sfx='h2', ring=ring(strip), H=6.0, roofparts=None, faces=None)]
