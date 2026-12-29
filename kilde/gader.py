# Street-by-street house data read off Google Street View (imagery Sep 2025).
# OpenStreetMap maps the old town as whole blocks; here each block's frontage on a street is cut into the individual houses,
# so every house gets its own height, facade, colour and a saddle roof with the ridge along the street.
# One entry per house: (from, to) in metres along the street (measured from its north/first end), then what was seen.
import math
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import substring, unary_union

DEPTH = 17.0        # how far the houses reach back, measured from the middle of the street
P = dict                                             # shorthand
WHITE, GREYW, CREAM = (0.86, 0.86, 0.84), (0.74, 0.76, 0.78), (0.86, 0.78, 0.60)
STREETS = {
  # Langgade, Jernbanegade, Oestergaagade and Hollands Gaard are built house by house in gadehuse.py
  # Brogade runs from Langgade's south end west to Havnepladsen (metres counted from the east end); Street View Sep/Oct 2025
  'Brogade': dict(way=41498327, pts=[(1.4, -247.0), (-2.4, -248.0), (-39.4, -257.3), (-50.5, -260.0), (-55.3, -261.2), (-63.3, -263.3), (-79.3, -267.3), (-127.7, -279.4), (-134.0, -281.0)], sides={
    -1: [  # north side (odd numbers), east to west
      P(s=(7, 40),    style=0, tint=(0.86, 0.84, 0.78), floors=2, dark=True, shop='restaurant', name='Græsk Grill', note='nr. 1: cremehvidt pudset hus med karnap, restaurant i stuen'),
      P(s=(40, 58),   style=1, tint=(0.52, 0.22, 0.14), floors=3, note='røde mursten, rødt tegltag'),
      P(s=(59, 82),   style=1, tint=(0.50, 0.21, 0.14), floors=3, note='nr. 6 overfor: røde mursten på pudset sokkel, kviste'),
      P(s=(89, 100),  style=1, tint=(0.62, 0.42, 0.22), floors=2, note='gulbrune mursten, rødt tegltag'),
      P(s=(100, 112), style=0, tint=(0.66, 0.68, 0.66), floors=3, dark=True, note='lysegråt pudset hus med karnap'),
      P(s=(112, 134), style=0, tint=(0.86, 0.80, 0.66), floors=2, dark=True, shop='kokken', shop_all=True, name='JKE', note='nr. 5 på hjørnet af Havnepladsen: JKE køkkener, cremefarvet puds, mørkt mansardtag med kviste')],
    1: [   # south side (even numbers), east to west
      P(s=(4, 41),    style=0, tint=WHITE, floors=3, dark=True, note='nr. 2: hvidt pudset hus i tre etager, kviste'),
      P(s=(86, 98),   style=0, tint=(0.88, 0.70, 0.34), floors=2, note='gult hus med kamtakkede gavle'),
      P(s=(103, 118), style=0, tint=WHITE, floors=2, dark=True, note='hvidt klassisk hus med sort mansardtag'),
      P(s=(118, 133), style=0, tint=WHITE, floors=2, flat=True, note='hvidt moderne hus på hjørnet, fladt tag med glaskarnap')]}),
  # Tværgade beside Folketidende, metres from Nørregade; Street View Oct 2025. The real ground floors are grey plaster under the brick
  'Tværgade': dict(way=1392961208, sides={1: [
      P(s=(96, 121),  style=1, tint=(0.44, 0.22, 0.15), floors=2, note='nr. 18: røde mursten over grå pudset stue, kviste, tegltag'),
      P(s=(121, 146), style=1, tint=(0.44, 0.22, 0.15), floors=2, note='nr. 14-16: røde mursten over grå pudset stue, tegltag')]}),
}

def make_streets(find_way=None):
    out = []
    for nm, cfg in STREETS.items():
        pts = cfg.get('pts') or find_way(cfg['way'])
        if pts: out.append(Street(nm, cfg, LineString(pts)))
    return out

def _ext(line, d=40):
    c = list(line.coords); (ax, ay), (bx, by) = c[0], c[1]; L = math.hypot(bx - ax, by - ay); c.insert(0, (ax - (bx - ax) / L * d, ay - (by - ay) / L * d))
    (ax, ay), (bx, by) = c[-2], c[-1]; L = math.hypot(bx - ax, by - ay); c.append((bx + (bx - ax) / L * d, by + (by - ay) / L * d)); return LineString(c), d

class Street:
    def __init__(self, name, cfg, line):
        self.name, self.cfg = name, cfg; self.line, self.pad = _ext(line)
    def band(self, s0, s1, side, o0, o1):          # area between two offsets from the centre line, on one side, between two stations
        sub = substring(self.line, s0 + self.pad, s1 + self.pad)
        g = sub.buffer(side * o1, single_sided=True, join_style=2)
        if o0 > 0: g = g.difference(sub.buffer(side * o0, single_sided=True, join_style=2).buffer(0.01))
        return g
    def station(self, p): return self.line.project(Point(p)) - self.pad
    def split(self, block):
        """returns (houses, rest): houses = list of dicts with ring + roof parts, rest = what is left of the block"""
        houses = []; taken = []
        for side, lst in self.cfg['sides'].items():
            for hs in lst:
                s0, s1 = hs['s']; band = self.band(s0, s1, side, 0, DEPTH); pc = block.intersection(band)
                if pc.is_empty: continue
                pc = max(pc.geoms, key=lambda g: g.area) if hasattr(pc, 'geoms') else pc
                if pc.geom_type != 'Polygon' or pc.area < 25: continue
                pc = Polygon(pc.exterior).simplify(0.05); dmin = pc.distance(self.line)
                if dmin > 9: continue
                r = (dmin + DEPTH) / 2; half = DEPTH - r; flat = hs.get('flat'); H = 3.4 + 2.9 * (hs['floors'] - 1) + 0.5; rise = 0.0 if flat else min(3.6, half * 0.85)
                z = lambda q: H + (0.3 if flat else rise * max(0.0, 1 - abs(Point(q).distance(self.line) - r) / half))
                roofs, gables = [], []
                parts = [pc] if flat else [pc.intersection(self.band(s0 - 2, s1 + 2, side, 0, r)), pc.intersection(self.band(s0 - 2, s1 + 2, side, r, DEPTH + 2))]
                for part in parts:
                    for g in (part.geoms if hasattr(part, 'geoms') else [part]):
                        if g.geom_type != 'Polygon' or g.area < 1: continue
                        ring = list(g.exterior.coords)[:-1]
                        if not g.exterior.is_ccw: ring = ring[::-1]
                        roofs.append([[x, y, z((x, y))] for x, y in ring])
                        for i in range(len(ring)):
                            a, b = ring[i], ring[(i + 1) % len(ring)]; za, zb = z(a), z(b)
                            on_ridge = (not flat) and abs(Point(a).distance(self.line) - r) < 0.06 and abs(Point(b).distance(self.line) - r) < 0.06
                            if not on_ridge and max(za, zb) > H + 0.05: gables.append([[a[0], a[1], H], [b[0], b[1], H], [b[0], b[1], zb], [a[0], a[1], za]])
                ring = list(pc.exterior.coords)[:-1]
                if not pc.exterior.is_ccw: ring = ring[::-1]
                houses.append(dict(ring=ring, poly=pc, H=H, fix=dict(style=hs['style'], tint=list(hs['tint']), floors=hs['floors'], flat=bool(flat), dark=bool(hs.get('dark') or flat), shop=hs.get('shop'), shop_all=bool(hs.get('shop_all')), name=hs.get('name'), s=list(hs['s']),
                                   street=self.name, front=dmin + 2.6, note=hs['note']), roofparts=roofs, gables=gables))
                taken.append(pc)
        rest = block.difference(unary_union(taken).buffer(0.02)) if taken else block
        rest = [g for g in (rest.geoms if hasattr(rest, 'geoms') else [rest]) if g.geom_type == 'Polygon' and g.area > 30]
        return houses, [Polygon(g.exterior).simplify(0.15) for g in rest]
