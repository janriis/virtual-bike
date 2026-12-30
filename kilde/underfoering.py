# The underpass where Vesterskovvej dives under the railway and Søvej (Street View, October 2025).
# The town model is flat, so the tracks stay at street level (0) and the road is sunk. Everything is laid out along the road:
# s = metres from Brovejen, o = metres to the left (north) of the southern lane. A row of the table is one cross-section:
#   south bank top - wall - raised walkway - railing - cycle track, lane, median, two lanes - railing - raised path - wall - north bank top
# Read off Street View: two carriageways with a median, round pillars, raised walkways with railings, piers along both sides, lamps, "4,0 m" signs,
# the corrugated steel guard along the tracks. Guessed: the exact depths, the slope of the banks and the number of pillars.
import json, math
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union, substring
from geo import *

AXIS = LineString([(604, 4.5), (646, -19), (657, -26), (779, -97), (810, -112), (824, -115), (877, -130), (938, -140)])
S0, S1 = 12.0, 312.0                                     # where the road leaves street level and comes back to it
RAIL, ROAD = (89.5, 145.6), (171.2, 181.6)               # the two decks: railway, and the bridge that carries Søvej
STAIR = [(182.9, 1.1, -1), (169.7, 1.1, 1)]              # stairs down from Søvej: s, half width, side (-1 south, 1 north)
SOVEJ = 46333003
LANES = {46333000, 1486163668, 1466686501}                # the lanes that have a cycle path beside them
_el = {e['id']: e for e in json.load(open('by_osm.json'))['elements'] if e['type'] == 'way'}
_line = lambda i: LineString([xy(p) for p in _el[i]['geometry']])

def tab(t, s):                                           # piecewise straight table [(s, value), ...]
    if s <= t[0][0]: return t[0][1]
    for (a, u), (b, v) in zip(t, t[1:]):
        if s <= b: return u + (v - u) * (s - a) / (b - a)
    return t[-1][1]
_ZP = [(S0 + 5, 0), (89.5, -4.6), (117, -4.8), (145.6, -4.65), (186, -4.35), (S1 - 5, 0)]
def depth(s): return sum(tab(_ZP, s + d / 2) for d in range(-10, 11)) / 21              # straight slopes, rounded off where they meet
def rise(s): return tab([(30, 0), (75, 1.2), (190, 1.2), (232, 0)], s)                        # walkways above the road
PN = [(12, 16.2), (20, 15.8), (44, 12.9), (169, 13.3), (216, 11.6), (243, 9.8), (263, 6.6), (312, 6.7)]      # middle of the northern path

def frame(s):
    p = AXIS.interpolate(s); a, b = AXIS.interpolate(max(0, s - 9)), AXIS.interpolate(s + 9); L = math.dist(a.coords[0], b.coords[0])
    return p.x, p.y, -(b.y - a.y) / L, (b.x - a.x) / L
def pt(s, o): x, y, nx, ny = frame(s); return x + nx * o, y + ny * o

def section(s, tunnel):
    z = min(0, depth(s)); r = min(rise(s), -z); zt = z + r; h = -zt; st = s < RAIL[0]
    s_in = -6.4; s_out = -10.2 if st else -8.8
    n = tab(PN, s); n_in, n_out = n - 1.35, n + 1.45
    if tunnel: s_top, n_top = s_out, n_out
    else:
        s_top = s_out if st else max(s_out - 1.4 * h - .1, tab([(145, -11.3), (172, -11.4), (175, -14.5), (205, -14.0), (225, -12.4), (265, -11.5), (284, -9.0), (S1, -9.0)], s))
        n_top = min(n_out + 1.4 * h + .1, tab([(12, 20), (26, 18), (28, 16.3), (37, 16.3), (42, 20), (70, 21), (180, 19.9), (210, 19.9), (270, 12), (288, 7.9), (S1, 7.8)], s))
        n_top = max(n_top, n_out)
    return [round(v, 3) for v in (z, zt, s_top, s_out, s_in, n_in, n_out, n_top)]

_ss = sorted({S0, S1, *RAIL, *ROAD, *[S0 + 2 * k for k in range(int((S1 - S0) / 2) + 1)]} - {90.0, 146.0, 172.0, 182.0})
ROWS = []                                                 # s, x, y, nx, ny, z road, z walkway, six offsets; the portals of the tunnel have two rows
for s in _ss:
    f = [round(v, 4) for v in frame(s)]; t = RAIL[0] <= s <= RAIL[1]
    if s == RAIL[0]: ROWS.append([s, *f, *section(s - .001, False)])
    ROWS.append([s, *f, *section(s, t)])
    if s == RAIL[1]: ROWS.append([s, *f, *section(s + .001, False)])
_at = lambda r, k: (r[1] + r[3] * r[k], r[2] + r[4] * r[k])
CUT = Polygon([_at(r, 7) for r in ROWS] + [_at(r, 12) for r in ROWS[::-1]]).buffer(0)
FLOOR = Polygon([_at(r, 8) for r in ROWS] + [_at(r, 11) for r in ROWS[::-1]]).buffer(0)       # road and walkways, without the banks
DECKS = unary_union([Polygon([pt(a, -30), pt(b, -30), pt(b, 30), pt(a, 30)]) for a, b in (RAIL, ROAD)])
assert CUT.is_valid and CUT.geom_type == 'Polygon'
UPEDGE = {SOVEJ}                                          # traffic on these starts on top of the bridge

def _strip(ids, w, kind, col, lo=S0, hi=S1):
    """road surface along the mapped ways, a point every 2 m, with the height of the road there"""
    out = []
    for i in ids:
        g = _line(i).intersection(CUT)
        for p in getattr(g, 'geoms', [g]):
            if p.geom_type == 'LineString' and p.length > .3: out.append([p.interpolate(min(p.length, 2 * k)).coords[0] for k in range(int(math.ceil(p.length / 2)) + 1)])
    return [dict(w=w, k=kind, c=col, p=[[round(x, 2), round(y, 2)] for x, y in q]) for q in out]
ASF, PATH, WHITE = [.055, .055, .06], [.085, .082, .08], [.55, .55, .53]
STRIPS = _strip([45975500], 2.6, 0, PATH) + _strip([159081263, 394118359], 2.5, 0, PATH) + _strip([46333000], 4.4, 0, ASF) + _strip([1486163668, 1466686501], 7.5, 1, ASF) + _strip([502979812], 3.2, 0, ASF) + _strip([1486163669, 1466686498], 9.4, 1, ASF)
for q in _strip([46333000], .12, 6, WHITE):
    l = LineString(q['p']); l = substring(l, 0, l.project(Point(pt(226, 0))))          # the edge lines stop where the two carriageways begin to meet
    for o in (1.95, -1.95):
        m = l.offset_curve(o); STRIPS.append(dict(q, p=[[round(v, 2) for v in m.interpolate(min(m.length, 2 * k)).coords[0]] for k in range(int(math.ceil(m.length / 2)) + 1)]))

def split(ln, i):
    """(piece, sunk?) of a way: the sunk pieces are drawn by the underpass itself; Søvej passes above"""
    if i == SOVEJ or not ln.intersects(CUT): return [(ln, False)]
    f = lambda g: [p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'LineString' and p.length > .3]
    return [(p, False) for p in f(ln.difference(CUT))] + [(p, True) for p in f(ln.intersection(CUT))]

def ground(size=16000, n=128):
    """the big ground plane is a grid of squares; these are the squares the cutting goes through, with the cutting taken out"""
    c = size / n; x0, y0, x1, y1 = CUT.bounds; cells, rings_ = [], []
    for i in range(int((x0 + size / 2) // c), int((x1 + size / 2) // c) + 1):
        for j in range(int((y0 + size / 2) // c), int((y1 + size / 2) // c) + 1):
            q = box(-size / 2 + i * c, -size / 2 + j * c, -size / 2 + (i + 1) * c, -size / 2 + (j + 1) * c)
            if not q.intersects(CUT): continue
            cells.append([i, j]); g = q.difference(CUT)
            for p in getattr(g, 'geoms', [g]):
                if p.geom_type == 'Polygon' and p.area > .01: rings_.append([[[round(x, 3), round(y, 3)] for x, y in r.coords[:-1]] for r in (p.exterior, *p.interiors)])
    return dict(cells=cells, polys=rings_)

# trees and bushes on the banks as in Street View (exact places guessed)
TREES = [(*pt(s, o), k) for s, o, k in ((30, 20.6, .9), (38, 22.6, 1.1), (47, 21.8, 1.2), (55, 22.8, 1.15), (63, 22, 1.2), (71, 21.8, 1.0), (79, 21.4, .8),
         (84, 20.4, .5), (191, 20, .55), (200, 19.6, .8), (209, 19.4, .9), (219, 18.6, .7), (228, 17.6, .8), (152, 20.4, .45), (193, -14.6, .5), (238, -14.4, .8), (251, -14.6, .7))]
def out(): return dict(rows=ROWS, rail=RAIL, road=ROAD, stair=STAIR, strips=STRIPS, ground=ground())
if __name__ == '__main__':
    for r in ROWS[::8]: print(r[0], r[5:])
    print('cut', round(CUT.area), 'm2', [round(v) for v in CUT.bounds], 'steepest', max(abs(b[5] - a[5]) / (b[0] - a[0]) for a, b in zip(ROWS, ROWS[1:]) if b[0] - a[0] > .1))
    for e in json.load(open('by_osm.json'))['elements']:
        if e['type'] == 'way' and len(e['geometry']) > 1:
            t = e.get('tags', {}); l = _line(e['id'])
            if l.intersects(CUT): 
                a = Polygon(l.coords).buffer(0).intersection(CUT).area if 'building' in t and len(l.coords) > 3 else 0
                print(e['id'], {k: v for k, v in t.items() if k in ('highway', 'building', 'railway', 'landuse', 'man_made', 'barrier')}, round(a, 1))
