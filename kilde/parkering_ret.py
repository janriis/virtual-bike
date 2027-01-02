# Parked cars that stood the wrong way round: mirrored angles on slanting streets, cars square across a carriageway, and cars that ran into each other.
import math, sys
from shapely.geometry import box
from shapely.affinity import rotate, translate
SPEJL = ('gedservej2', 'gedservej3', 'gedservej4', 'gedservej5', 'gedservej6', 'kringel2')                      # the angle was counted from east instead of north
LANGS = {'nybro': range(7), 'toldbod': range(10), 'skovboul': range(7)}                                        # cars along the kerb
KASSE = lambda c, a=0: translate(rotate(box(-.85, -2.1, .85, 2.1), -math.degrees(c[2] + a), origin=(0, 0)), c[0], c[1])
def _ram(c, L): b = KASSE(c); return [d for d in L if d is not c and math.dist(c[:2], d[:2]) < 5 and b.intersection(KASSE(d)).area > .5]
def ret():
    for n in SPEJL: m = sys.modules[n]; m.CARS = [(c[0], c[1], math.pi / 2 - c[2], *c[3:]) for c in m.CARS]
    for n, I in LANGS.items():
        m = sys.modules[n]
        if not hasattr(m, 'CARS'): continue                                                                # the street file is being tested on its own
        m.CARS = [(c[0], c[1], c[2] + math.pi / 2, *c[3:]) if i in I else c for i, c in enumerate(m.CARS)]
    for n in ('finsens', 'kringel', 'aage2', 'toldbod', 'oestrealle2', 'oestrealle4'):                          # side by side: turn the whole row
        m = sys.modules[n]; S = [c for c in m.CARS if _ram(c, m.CARS)]; m.CARS = [(c[0], c[1], c[2] + math.pi / 2, *c[3:]) if c in S else c for c in m.CARS]
    m = sys.modules['gedservej6']; m.CARS = [c for i, c in enumerate(m.CARS) if i != 17]                     # stood inside its neighbour
