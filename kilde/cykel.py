# Cycle tracks (raised, "cykelsti") and painted cycle lanes ("cykelbane") along the carriageway.
# From the cycleway tags in OpenStreetMap, plus the streets that only Google Maps' cycling layer shows (seen 30 December 2026);
# whether those are raised or painted was read off Street View (pictures from September and October 2025).
import json
from shapely.geometry import LineString, box
from shapely.ops import unary_union, linemerge
from shapely.strtree import STRtree
from geo import *

TRACK, LANE, ADVISORY = 'track', 'lane', 'advisory'          # raised track, painted solid line, painted broken line
W6 = {'primary': 9, 'primary_link': 9, 'trunk': 9, 'secondary': 9, 'tertiary': 7.5, 'tertiary_link': 7.5, 'residential': 6, 'unclassified': 6, 'living_street': 6}
LL = lambda a=-90, b=-180, c=90, d=180: box(*xy({'lat': a, 'lon': b}), *xy({'lat': c, 'lon': d}))      # south, west, north, east
# (way id, kind, sides, the part of the way that has it)
EXTRA = [(157731565, TRACK, 'both', LL()), (25101843, TRACK, 'both', LL(d=11.8873)), (37974147, TRACK, 'both', LL(d=11.8873)),          # Østre Alle
         (492843388, TRACK, 'both', LL(a=54.7604, c=54.7632)),                       # Enighedsvej, Østerbrogade to Finsensgade
         (666321989, LANE, 'both', LL()), (666321991, LANE, 'both', LL()), (25334551, LANE, 'both', LL(c=54.7560)),                      # Enighedsvej from Prinsholmvej
         (34941283, LANE, 'both', LL()),                                             # Hammerlodden
         (34942303, LANE, 'both', LL(b=11.8624)),                                    # Ejegodvej
         (157731554, LANE, 'both', LL(b=11.87815)),                                  # Bispegade
         (11727826, ADVISORY, 'both', LL(b=11.8483, d=11.8552)),                     # Sundby Alle
         (45975523, ADVISORY, 'both', LL()),                                         # Hamborgskovvej
         (25510444, ADVISORY, 'east', LL(c=54.7600))]                                # Fromsgade, against the one-way traffic
NARROW = {11727826}                                                                  # two-minus-one road: no centre line

RABAT = {'Østre Alle'}                                                              # asphalt track, then a grass strip with trees, then a footpath of small yellow bricks (Street View, October 2025)

def _load():
    el = json.load(open('by_osm.json'))['elements']
    ways = [e for e in el if e['type'] == 'way' and e.get('tags', {}).get('highway') in W6 and len(e.get('geometry', ())) > 1]
    byid = {e['id']: e for e in ways}; out = []          # (name, kind, side, width of the carriageway, line)
    done = {i for i, *_ in EXTRA}
    for i, kind, side, clip in EXTRA:
        e = byid[i]; g = LineString([xy(p) for p in e['geometry']]).intersection(clip)
        w = 6 if i in NARROW else W6[e['tags']['highway']]
        for p in getattr(g, 'geoms', [g]):
            if p.geom_type == 'LineString' and p.length > 2: out.append((e['tags'].get('name', ''), kind, side, w, p))
    for e in ways:
        t = e['tags']; w = W6[t['highway']]; ln = LineString([xy(p) for p in e['geometry']])
        if e['id'] in done: continue
        got = {}
        for key, sides in (('cycleway', ('left', 'right')), ('cycleway:both', ('left', 'right')), ('cycleway:left', ('left',)), ('cycleway:right', ('right',))):
            v = t.get(key)
            if v in ('lane', 'track'):
                for s in sides: got[s] = TRACK if v == 'track' else ADVISORY if t.get(key + ':lane', t.get('cycleway:lane')) == 'advisory' else LANE
        if not got and t.get('name') == 'Gaabensevej' and ln.centroid.y < xy({'lat': 54.7815, 'lon': 0})[1]: got = dict(left=LANE, right=LANE)   # gap in the tags, lanes on Google's map
        for s, kind in got.items(): out.append((t.get('name', ''), kind, s, w, ln))
    return out, ways, byid

SEGS, _WAYS, _BYID = _load()

def lanes():
    """[(type, points)]: 0 track surface (1.7 m), 1 solid line, 2 broken line, 3 kerb, 4 wider pavement under a track, 5 asphalt track, 6 footpath of yellow bricks behind a grass strip"""
    drv = [LineString([xy(p) for p in e['geometry']]) for e in _WAYS]; tree = STRtree(drv); out = []
    groups = {}
    for name, kind, side, w, ln in SEGS: groups.setdefault((name or id(ln), kind, side, w), []).append(ln)
    for (name, kind, side, w), lns in groups.items():
        m = linemerge(lns) if len(lns) > 1 else lns[0]
        for ln in getattr(m, 'geoms', [m]):
            near = [k for k in tree.query(ln.buffer(16)) if _WAYS[k]['tags'].get('name', '') != name or not name]
            cross = unary_union([drv[k].buffer(W6[_WAYS[k]['tags']['highway']] / 2 + .2, cap_style='flat') for k in near if drv[k].distance(ln) < 12 and not ln.buffer(1).contains(drv[k])])
            sides = ('left', 'right') if side == 'both' else (side,)
            if side == 'east': sides = ('left',) if ln.offset_curve(2).centroid.x > ln.offset_curve(-2).centroid.x else ('right',)
            def put(t, g):
                g = g.difference(cross) if not cross.is_empty else g
                for p in getattr(g, 'geoms', [g]):
                    if p.geom_type == 'LineString' and p.length > 1.2: out.append((t, list(p.simplify(.15).coords)))
            for s in sides:
                sg = 1 if s == 'left' else -1
                off = lambda d: ln.offset_curve(sg * d, join_style='round')
                if kind == TRACK and name in RABAT: put(5, off(w / 2 + .85)); put(3, off(w / 2 + .08)); put(6, off(w / 2 + 3.95))
                elif kind == TRACK: put(0, off(w / 2 + .85)); put(3, off(w / 2 + .08))
                else: put(1 if kind == LANE else 2, off(w / 2 - (1.5 if kind == LANE else 1.15)))
            if kind == TRACK and name not in RABAT: out.append((4, list(ln.simplify(.2).coords), w))
    return [o if len(o) == 3 else (o[0], o[1], 0) for o in out]

# nobody parks on a painted lane or halfway up on a raised track
NOSTOP = unary_union([ln.buffer(w / 2 + 1) for _, kind, _, w, ln in SEGS])

# no tree stands on a raised track
TRACKBED = unary_union([ln.buffer(w / 2 + 2.1).difference(ln.buffer(w / 2 - .2)) for _, kind, _, w, ln in SEGS if kind == TRACK])
