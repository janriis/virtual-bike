"""Torvet: the large rusty steel pots from the Street View pictures of September 2025 (the houses are in gadehuse.py and dronningensgade.py)"""
import math, random, sys
import oesterbrogade4 as O4, gadehuse as G
from shapely.geometry import Point
K0 = len(O4.HOUSES); CO, SO = (.20, .085, .040), (.05, .04, .03)
def potte(n, x, y, r, z, c, top, s):                     # a conical steel pot with a leafy bush
    R_ = random.Random(s); h = G.Hus('Torvet, ' + n); m = 14; K = lambda q, v=0: [(x + q * math.cos(2 * math.pi * i / m + v), y + q * math.sin(2 * math.pi * i / m + v)) for i in range(m)]
    a, b = K(r * .72), K(r)
    for i in range(m): j = (i + 1) % m; h.quad([(*a[i], 0), (*a[j], 0), (*b[j], z), (*b[i], z)], CO)
    h.quad([(*p, z - .06) for p in (b[0], b[4], b[7], b[11])], SO)
    for _ in range(520):                                 # leaves: small tilted squares in a rounded clump
        u, v = R_.uniform(0, 2 * math.pi), R_.uniform(0, 1); q = r * (1.15 - .5 * v) * math.sqrt(R_.uniform(.35, 1)); p = (x + q * math.cos(u), y + q * math.sin(u), z + top * v); w = R_.uniform(.03, .06); k = R_.uniform(.7, 1.3); t, e = R_.uniform(0, 6.28), R_.uniform(.2, .9)
        A, B = (math.cos(t) * w, math.sin(t) * w, 0), (-math.sin(t) * w * (1 - e), math.cos(t) * w * (1 - e), w * e); Q = [tuple(p[i] + s1 * A[i] + s2 * B[i] for i in range(3)) for s1, s2 in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; col = tuple(q_ * k for q_ in c); h.quad(Q, col); h.quad(Q[::-1], col)
    h.foot = Point(x, y).buffer(r); h.parts = [Point(x, y).buffer(r * .8)]; h.pois = []; O4.HOUSES.append(h)
potte('krukke ved Taskehuset 1', -8.2, 14.6, .55, 1.0, (.07, .11, .03), .7, 12001); potte('krukke ved Taskehuset 2', -7.0, 13.6, .75, 1.25, (.05, .09, .03), .6, 12002); potte('krukke ved Taskehuset 3', -6.0, 15.0, .5, .9, (.10, .10, .04), .8, 12003)
potte('krukke i gyden mod Langgade', -20.9, -29.9, .55, 1.0, (.20, .21, .09), 1.0, 12004); O4.HOUSES[-1].parts = [Point(-21.0, -28.3).buffer(.05)]          # its collision point lies inside the house wall: the passage is only 3.5 m wide and must stay open
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
