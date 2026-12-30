# The crossing Vesterskovvej / Rosendahlsgade / Groennegaardsvej: the OK and Q8 filling stations on the two northern corners,
# REMA 1000 up Groennegaardsvej, the big house west of OK, the two houses on the southern corners and the green lattice masts.
# Street View by Google, October 2025, used only as reference (no imagery is included). Lettering only, no logos.
# Footprints from OpenStreetMap. Guessed: backs, heights (by eye), pumps and small fittings, the sides of houses not seen.
import math, random
import shapely
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
import gadehuse as G
from gadehuse import B, TILE, GLASS, WHITE, LGREY, GREY, DARK, BLACK, STONE, haek, bar, railing, shop
from hospital import Bygning, rows, osm

HOUSES, SKIP = [], set()
ASPHALT = (62, 62, 65)
YARDS = [(Polygon(q), ASPHALT) for q in (
    [(880, -96), (933.5, -92), (928, -128.5), (916, -126), (897, -122.5), (880, -119)],          # OK
    [(948, -100), (989, -104), (983, -141.5), (951, -136)],                                        # Q8
    [(911, -68), (938, -66), (947, -10), (924, -6), (911, -10)])]                                  # car park in front of REMA 1000
LAWNS = [Polygon(q) for q in (
    [(897, -123.6), (916, -127), (928, -129.6), (927.6, -131.2), (897, -125.8)],                   # the strip with the railing in front of OK
    [(950.5, -77), (953, -77), (950.6, -64), (948.2, -64)])]
CLAIMED = {('Q8', 962, -125), ('OK', 924, -108)}

RED, WHITE2, NAVY, Q8RED, OKGREY = (.48, .018, .028), (.72, .72, .70), (.016, .026, .075), (.55, .025, .02), (.085, .085, .09)
MAST = (.018, .075, .055); ZINC = (.33, .35, .36); ROOFD = (.045, .048, .055); CONCRETE = (.34, .33, .31)

def new(name, drop=()):
    h = Bygning(name); HOUSES.append(h); SKIP.update(drop); h.trees = []; return h
def ring(i): return list(orient(osm(i).simplify(.15)).exterior.coords)[:-1]
def post(h, p, r, z0, z1, c, solid=True):
    q = [(p[0] - r, p[1] - r), (p[0] + r, p[1] - r), (p[0] + r, p[1] + r), (p[0] - r, p[1] + r)]; h.block(q, z0, z1, c)
    if solid: h.solid.append(Polygon(q))
def sign(h, p, n, w, z0, z1, bg, texts, d=.22):
    """box sign at p, read from the direction n and from the back; texts = [(text, height over z0, letter height, colour)]"""
    l = math.hypot(*n); n = (n[0] / l, n[1] / l); t = (-n[1], n[0])
    q = [(p[0] - t[0] * w / 2 + n[0] * d / 2, p[1] - t[1] * w / 2 + n[1] * d / 2), (p[0] + t[0] * w / 2 + n[0] * d / 2, p[1] + t[1] * w / 2 + n[1] * d / 2),
         (p[0] + t[0] * w / 2 - n[0] * d / 2, p[1] + t[1] * w / 2 - n[1] * d / 2), (p[0] - t[0] * w / 2 - n[0] * d / 2, p[1] - t[1] * w / 2 - n[1] * d / 2)]
    h.block(q, z0, z1, bg)
    for f in (h.face(q[0], q[1]), h.face(q[2], q[3])):
        for s, z, hh, fg in texts: f.label(w / 2, z0 + z, min(w - .08, hh * .66 * len(s) + .12), hh, .02, s, fg, '')
def pump(h, p, t, c):
    n = (-t[1], t[0]); h.kasse(p, 2.6, .9, 0, .14, CONCRETE, t); h.kasse(p, .85, .5, .14, 1.75, WHITE2, t); h.kasse(p, .9, .55, 1.75, 2.15, c, t); h.solid.append(Point(p).buffer(.7))
    for s in (-1, 1):
        q = (p[0] + n[0] * .26 * s, p[1] + n[1] * .26 * s); h.kasse(q, .6, .03, .75, 1.55, DARK, t)
def flag(h, p, c, txt, fg, z=8.6):
    post(h, p, .06, 0, z, WHITE2)
    f = h.face((p[0] + .06, p[1]), (p[0] + 1.25, p[1] - .35)); b = h.face(f.p(f.L, 0, -.01)[:2], f.p(0, 0, -.01)[:2])
    for g in (f, b): g.rect(0, g.L, z - 2.6, z - .1, c); g.label(g.L / 2, z - 1.2, g.L - .15, .55, .02, txt, fg, '')

# ------------------------------------------------------------------ OK
def ok():
    h = new('OK, pumpetag', (614427038,))
    A, B_, C, D = (920.7, -114.9), (927.5, -116.1), (930.3, -100.5), (923.4, -99.3)      # front left, front right, back right, back left
    R = [A, B_, C, D]; Z0, Z1 = 4.55, 5.2
    at = lambda u, v: (A[0] + (B_[0] - A[0]) * u + (D[0] - A[0]) * v, A[1] + (B_[1] - A[1]) * u + (D[1] - A[1]) * v)
    big = [at(-.06, -.04), at(1.06, -.04), at(1.06, 1.04), at(-.06, 1.04)]
    h.lid(big, Z1, (.20, .20, .21), True); h.ned([(*p, Z0) for p in big], (.66, .66, .64))
    for i in range(4):
        f = h.face(big[i], big[(i + 1) % 4]); f.rect(0, f.L, Z0, Z1, OKGREY); f.rect(0, f.L, Z0, Z0 + .16, RED, .02); f.rect(0, f.L, Z1 - .09, Z1, WHITE2, .02)
    t = ((D[0] - A[0]) / math.dist(A, D), (D[1] - A[1]) / math.dist(A, D))
    for v in (.22, .76):
        p = at(.5, v); h.kasse(p, 1.35, 1.0, 0, Z0, WHITE2, t, True); sign(h, p, (-t[0], -t[1]), 1.25, Z1, Z1 + 1.05, WHITE2, [('OK', .55, .72, '#c4141c')], .5)
        pump(h, at(.12, v), t, RED); pump(h, at(.88, v), t, RED)
    h.kasse(at(.5, .12), .9, .08, 1.2, 2.5, RED, (-t[1], t[0]))
    h.slut(('OK', 'service', 'fuel', at(.5, -.15)))

    h = new('OK, butik og Beauty Tan', (338938644,))
    R = [(901.6, -122.0), (910.0, -121.6), (914.0, -99.8), (902.0, -98.4)]
    h.solid.append(Polygon(R)); h.lid(R, 3.45, (.10, .10, .105), True)
    faces = [h.face(R[i], R[(i + 1) % 4]) for i in range(4)]
    BR = B(.33, .115, .065)
    for f in faces: f.rect(0, f.L, 0, 3.45, BR); f.box(-.35, f.L + .35, 3.35, 3.95, (.55, .56, .55), .55, -.1); h.ned([f.p(-.35, 3.35, 0), f.p(f.L + .35, 3.35, 0), f.p(f.L + .35, 3.35, .55), f.p(-.35, 3.35, .55)])
    def glas(f, x0, x1, tan=True):
        n = max(1, round((x1 - x0) / 1.15)); w = (x1 - x0) / n; f.rect(x0 - .1, x1 + .1, .1, 3.2, WHITE, .03)
        for i in range(n):
            u, v = x0 + i * w + .05, x0 + (i + 1) * w - .05
            for z0, z1 in ((1.0, 1.75), (1.82, 2.45), (2.52, 3.1)): f.rect(u, v, z0, z1, GLASS, .05)
            f.rect(u, v, .2, .92, WHITE2, .05)
            if tan and i % 2 == 0: f.label((u + v) / 2, .68, w - .1, .26, .07, 'BEAUTY', '#3b3b3b', ''); f.label((u + v) / 2, .4, w - .1, .26, .07, 'TAN', '#3b3b3b', '')
    east = faces[1]; L = east.L                       # towards the pumps: glazing, the door and a poster
    glas(east, 1.0, L * .56); east.rect(L * .58, L * .66, 0, 2.7, WHITE, .06); east.window(L * .62, .1, 2.6, L * .08 - .2, 2, 1, WHITE, .07, .08)
    east.rect(L * .68, L * .80, .2, 3.0, (.62, .55, .50), .05); east.poly([(L * .72, .4), (L * .77, .4), (L * .765, 1.9), (L * .735, 1.9)], (.12, .07, .05), .07); glas(east, L * .83, L * .93, False)
    south = faces[0]; glas(south, south.L * .3, south.L * .95)
    south.rect(.5, 2.0, .9, 2.9, (.60, .55, .52), .05); south.poly([(.9, 1.0), (1.6, 1.0), (1.45, 2.4), (1.05, 2.4)], (.13, .08, .06), .07)
    h.slut()

    h = new('OK, skilt og hegn')
    p = (912.0, -124.3); n = (.45, -.9)                                                   # price pylon
    post(h, (p[0] + 1.0, p[1] + .5), .13, 0, 7.6, ZINC)
    sign(h, p, n, 2.1, 6.1, 7.6, WHITE2, [('OK', .75, 1.1, '#c4141c')], .3)
    sign(h, p, n, 1.6, 3.2, 6.0, (.012, .012, .014), [('95  13.79', 2.45, .42, '#f4f4f4'), ('D  12.89', 1.95, .42, '#f4f4f4'), ('El  3.35', 1.45, .42, '#f4f4f4'), ('Betal nemt', .85, .27, '#ffffff'), ('med OK-appen', .45, .27, '#ffffff')], .26)
    q = (907.0, -123.2); sign(h, q, n, .85, .25, 3.3, NAVY, [('REMA', 2.65, .34, '#ffffff'), ('1000', 2.2, .34, '#ffffff'), ('7-21', .45, .3, '#ffffff')], .14)
    for c_, txt, fg, pp in ((RED, 'OK', '#ffffff', (920.6, -125.4)), (NAVY, 'Truck', '#ffffff', (922.8, -125.8)), (RED, 'OK', '#ffffff', (925.0, -126.2))): flag(h, pp, c_, txt, fg)
    for a, b in (((897.5, -123.6), (916.0, -126.4)), ((916.0, -126.4), (925.6, -127.8))):   # tube railing along the pavement
        g = h.face(a, b); n_ = max(1, int(g.L / 2.0))
        for i in range(n_ + 1): g.box(i * g.L / n_ - .03, i * g.L / n_ + .03, 0, 1.0, ZINC, .03, -.03)
        g.box(0, g.L, .94, 1.02, ZINC, .04, -.04); h.solid.append(LineString([a, b]).buffer(.08))
    for x, y in ((918.6, -124.2), (919.9, -124.4)): h.kasse((x, y), .75, .5, 0, 1.7, WHITE2, (.98, -.19), True); h.kasse((x, y), .3, .54, .8, 1.3, DARK, (.98, -.19))     # chargers
    sign(h, (933.0, -104.0), (.98, .2), 1.5, .35, 1.6, (.012, .045, .22), [('AdBlue', .65, .45, '#ffffff')])
    h.slut()

# ------------------------------------------------------------------ Q8
def q8():
    h = new('Q8, pumpetag', (614426999,))
    A, B_, C, D = (953.8, -132.2), (968.5, -135.1), (971.0, -122.4), (956.3, -119.5)
    R = [A, B_, C, D]; Z0, Z1 = 4.5, 5.45
    at = lambda u, v: (A[0] + (B_[0] - A[0]) * u + (D[0] - A[0]) * v, A[1] + (B_[1] - A[1]) * u + (D[1] - A[1]) * v)
    h.lid(R, Z1, (.13, .14, .16), True); h.ned([(*p, Z0) for p in R], (.50, .50, .49))
    for i in range(4):
        f = h.face(R[i], R[(i + 1) % 4]); f.rect(0, f.L, Z0, Z1, NAVY); f.rect(0, f.L, Z0, Z0 + .2, Q8RED, .02)
        f.label(f.L * .42, (Z0 + Z1) / 2 + .1, 1.3, .62, .04, 'Q8', '#ffffff', ''); f.poly([(f.L * .42 + .75, Z0 + .3), (f.L * .42 + 1.35, Z0 + .45), (f.L * .42 + 1.15, Z1 - .15), (f.L * .42 + .8, Z1 - .2)], (.85, .33, .015), .03)
    t = ((B_[0] - A[0]) / math.dist(A, B_), (B_[1] - A[1]) / math.dist(A, B_))
    for u in (.24, .72):
        for v in (.18, .66): post(h, at(u, v), .16, 0, Z0, (.075, .08, .09))
        pump(h, at(u, .42), (-t[1], t[0]), NAVY)
    for u in (.24, .72):
        p = at(u, .14); sign(h, p, (t[1], -t[0]), 1.0, 1.9, 3.3, RED, [('Årets', 1.05, .3, '#ffffff'), ('Servicestation', .72, .16, '#ffffff'), ('2025', .34, .36, '#ffffff')], .1)
    for u, c_, lines in ((.14, (.50, .55, .68), [('Ta\' 3 betal for 2', .68, .24, '#1c3f8f'), ('3 for 42,-', .28, .34, '#c4141c')]), (.62, (.62, .50, .66), [('Ta\' 3 betal for 2', .68, .24, '#1c3f8f'), ('3 for 44,-', .28, .34, '#c4141c')])):
        a, b = at(u, -.04), at(u + .27, -.04); f = h.face(a, b); f.rect(0, f.L, .45, 1.45, c_)
        for s, z, hh, fg in lines: f.label(f.L * .36, .45 + z, min(f.L * .7, hh * .6 * len(s) + .1), hh, .02, s, fg, '')
        for x in (0, f.L): post(h, f.p(x, 0)[:2], .03, 0, 1.6, ZINC, False)
        h.solid.append(LineString([a, b]).buffer(.1))
    h.slut(('Q8', 'service', 'fuel', at(.5, -.1)))

    h = new('Q8, butik og bilvask', (338938633,))
    R = [(957.5, -118.7), (977.5, -121.9), (979.3, -111.2), (959.2, -108.0)]
    h.solid.append(Polygon(R)); h.lid(R, 3.9, (.14, .14, .145), True)
    F = [h.face(R[i], R[(i + 1) % 4]) for i in range(4)]; GR = (.23, .25, .28)
    for f in F: f.rect(0, f.L, 0, 3.9, GR); f.box(-.05, f.L + .05, 3.8, 4.0, ZINC, .06, -.1); [f.rect(x, x + .02, 0, 3.8, (.17, .19, .22), .012) for x in [i * 1.2 for i in range(1, int(f.L / 1.2))]]
    s = F[0]; L = s.L; s.rect(0, L * .64, 2.75, 3.6, (.012, .016, .04), .02); s.rect(.3, L * .62, 0, 2.7, (.02, .022, .03), .04)
    for i in range(7): x = .45 + i * (L * .62 - .5) / 7; s.window(x + .55, .15, 2.45, 1.05, 1, 2, (.05, .055, .065), .06, .06)
    s.poly([(L * .36 + .72 * math.cos(math.tau * k / 16), 3.0 + .55 * math.sin(math.tau * k / 16)) for k in range(16)], (.13, .012, .09), .09); s.label(L * .36, 3.13, 1.0, .24, .11, 'QVIK', '#ffffff', ''); s.label(L * .36, 2.87, 1.1, .24, .11, 'TO GO', '#ffffff', '')
    s.rect(L * .66, L, 2.95, 3.65, NAVY, .03); s.label(L * .85, 3.3, 3.0, .5, .05, 'BILVASK', '#ffffff', ''); s.rect(L * .74, L * .94, 0, 2.9, WHITE2, .03); s.rect(L * .76, L * .92, 0, 2.75, (.01, .011, .013), .05)
    for x in (L * .775, L * .905): s.box(x - .18, x + .18, .1, 2.5, (.015, .10, .42), .09, 0)
    for i in range(14):                                                                    # curved glass canopy over the shop front
        x = .4 + i * (L * .6 / 14); s.poly([(x, 3.62), (x + L * .6 / 14 - .08, 3.62), (x + L * .6 / 14 - .08, 4.25), (x + L * .3 / 14, 4.45), (x, 4.25)], (.30, .36, .40), .1)
    F[3].rect(1.5, 4.0, .9, 2.9, (.55, .52, .46), .03); F[3].label(2.75, 2.45, 2.3, .34, .05, 'SMAG VORES NYE', '#1a1a1a', ''); F[3].label(2.75, 2.05, 1.5, .34, .05, 'BAGVÆRK', '#1a1a1a', '')
    h.slut()

    h = new('Q8, prisskilt, flag og hegn')
    p = (974.4, -133.8); n = (-.2, -1)
    post(h, p, .28, 0, 2.7, NAVY)
    sign(h, p, n, 2.2, 4.9, 7.2, NAVY, [('Q8', 1.45, 1.25, '#ffffff')], .42)
    sign(h, p, n, 2.0, 2.6, 4.85, (.012, .016, .03), [('STARBUCKS on the go', 1.95, .2, '#7fd6a8'), ('95   13.89', 1.3, .5, '#ffb52e'), ('Diesel 12.99', .55, .5, '#ffb52e')], .36)
    for x, y in ((976.6, -130.0), (976.9, -127.0), (977.3, -124.0)): flag(h, (x, y), NAVY, 'Q8', '#ffffff', 7.6)
    for a, b in (((984.0, -138.0), (986.8, -108.0)), ((986.8, -108.0), (958.0, -103.0))): bar(h, a, b, .08, 1.9, (.42, .43, .44)); h.solid.append(LineString([a, b]).buffer(.08))
    h.slut()

# ------------------------------------------------------------------ REMA 1000
def rema():
    h = new('Rema 1000', (229935564,))
    R = [(913.0, -53.0), (929.4, -55.9), (932.3, -53.3), (941.1, -4.8), (930.8, -3.0), (931.7, 1.9), (923.2, 3.4)]
    h.solid.append(Polygon(R)); BR = B(.34, .11, .06)
    for i in range(len(R)):
        f = h.face(R[i], R[(i + 1) % len(R)]); f.rect(0, f.L, 0, 3.3, BR); f.box(-.1, f.L + .1, 3.2, 3.38, (.30, .30, .31), .3, -.1)
    # hipped tile roof along the long side
    A, B2, C, D = (913.0, -53.0), (932.3, -53.3), (941.1, -4.8), (923.2, 3.4); r0, r1 = (923.2, -44.0), (931.6, -6.0); E, T = 3.35, 6.7
    for q in ([(*B2, E), (*C, E), (*r1, T), (*r0, T)], [(*D, E), (*A, E), (*r0, T), (*r1, T)], [(*A, E), (*B2, E), (*r0, T), (*r0, T)], [(*C, E), (*D, E), (*r1, T), (*r1, T)]): h.slope(q, ROOFD)
    front = h.face((932.3, -53.3), (941.1, -4.8)); L = front.L
    for x0, x1 in ((1.0, 3.6), (4.4, 7.0)):
        front.rect(x0 - .1, x1 + .1, .45, 2.9, WHITE, .03); front.window((x0 + x1) / 2, .55, 2.8, x1 - x0, 3, 3, DARK, .08, .05)
    front.rect(7.4, 8.9, .5, 2.75, (.30, .42, .24), .04); front.label(8.15, 1.95, 1.3, .3, .06, 'FRISK', '#ffffff', ''); front.label(8.15, 1.55, 1.3, .3, .06, 'FROST', '#ffffff', '')
    front.rect(.2, .85, 1.2, 2.3, NAVY, .05); front.label(.52, 1.95, .6, .24, .07, 'ÅBEN', '#ffffff', ''); front.label(.52, 1.55, .6, .24, .07, '7-21', '#ffffff', '')
    front.label(16.0, 2.55, 6.4, .8, .06, 'REMA 1000', '#1f3f8f', '')
    for x in (21.0, 27.0, 36.0): front.rect(x, x + 1.9, .5, 2.6, (.34, .46, .30), .03)
    front.rect(31.0, 32.2, 0, 2.3, DARK, .04); front.window(31.6, .1, 2.2, 1.0, 1, 1, WHITE, .06, .06)
    # the glazed tower over the entrance
    c = (931.0, -54.2); u = (.18, .984); v = (.984, -.18); hw = 2.6
    q = lambda a, b: (c[0] + v[0] * a + u[0] * b, c[1] + v[1] * a + u[1] * b)
    T4 = [q(-hw, -hw), q(hw, -hw), q(hw, hw), q(-hw, hw)]; h.solid.append(Polygon(T4)); W_ = (.60, .61, .62)
    for i in range(4):
        f = h.face(T4[i], T4[(i + 1) % 4]); f.rect(0, f.L, 0, 9.0, W_)
        for x in [j * .42 for j in range(1, int(f.L / .42))]: f.rect(x, x + .03, 3.3, 9.0, (.45, .46, .47), .012)
        for z0, z1 in ((3.7, 4.55), (4.65, 5.5), (5.6, 6.45)):
            for k in range(4): f.rect(.35 + k * 1.15, 1.4 + k * 1.15, z0, z1, (.09, .12, .15), .03)
        f.rect(.3, f.L - .3, 0, 2.9, WHITE, .02); f.window(f.L / 2, .1, 2.8, f.L - .8, 4, 2, (.16, .17, .18), .08, .04)
        f.box(-.1, f.L + .1, 8.9, 9.1, ZINC, .25, -.1); f.label(f.L / 2, 7.75, 4.3, .78, .05, 'REMA 1000', '#1f3f8f', '')
    top = [q(-hw - .35, -hw - .35), q(hw + .35, -hw - .35), q(hw + .35, hw + .35), q(-hw - .35, hw + .35)]
    for i in range(4): h.slope([(*top[i], 9.1), (*top[(i + 1) % 4], 9.1), (*c, 12.3), (*c, 12.3)], (.17, .19, .22))
    post(h, c, .05, 12.2, 13.0, ZINC, False)
    h.slut(('Rema 1000', 'mad', 'supermarket', q(4.0, 0)))

    h = new('Rema 1000, vognskur', (614429825, 614428653))
    q = [(940.9, -66.4), (945.5, -67.1), (946.1, -63.6), (941.5, -62.9)]; DW = (.035, .037, .042); h.solid.append(Polygon(q))
    for i in range(4):
        a, b = q[i], q[(i + 1) % 4]; f = h.face(a, b); g = h.face(b, a)
        for k in (f, g): k.rect(0, k.L, .1, .2, DW); k.rect(0, k.L, .9, 1.0, DW)
        for j in range(int(f.L / .45)): f.rect(j * .45, j * .45 + .16, .1, 1.0, DW, .01); g.rect(j * .45, j * .45 + .16, .1, 1.0, DW, .01)
        post(h, a, .09, 0, 2.5, DW)
    m = lambda i, j: ((q[i][0] + q[j][0]) / 2, (q[i][1] + q[j][1]) / 2); r0, r1 = m(0, 1), m(2, 3)
    h.slope([(*q[1], 2.45), (*q[2], 2.45), (*r1, 3.6), (*r0, 3.6)], DW); h.slope([(*q[3], 2.45), (*q[0], 2.45), (*r0, 3.6), (*r1, 3.6)], DW)
    for a, b, r in ((q[0], q[1], r0), (q[2], q[3], r1)): f = h.face(a, b); f.poly([(0, 2.45), (f.L, 2.45), (f.L / 2, 3.6)], DW)
    for k in range(3): h.kasse((943.0 + .45 * k, -65.0), .08, 1.6, .55, .7, ZINC, (1, -.17)); h.kasse((943.0 + .45 * k, -65.0), .4, 1.5, .7, 1.0, (.02, .05, .25), (1, -.17))
    h.slut()

    h = new('Rema 1000, traeer og lygter')
    h.trees = [(948.6, -49.0, .95), (949.8, -38.0, .8), (950.8, -27.0, .85), (951.6, -16.0, .75)]
    for p in ((946.6, -56.0), (949.2, -32.0), (951.0, -8.0)): post(h, p, .07, 0, 6.2, ZINC); h.kasse((p[0] - .4, p[1]), .8, .3, 6.15, 6.35, DARK)
    h.solid.append(Point(946.6, -56.0).buffer(.2)); h.slut()

# ------------------------------------------------------------------ houses
def blok():
    """the yellow three-storey block west of the two shops"""
    h = new('Gul etageejendom ved Groennegaardsvej', (4800356,))
    h.krop(osm(4800356), 8.6, B(.55, .38, .15), rows(1.0, 3, 2.75, 1.45), sp=3.2, w=1.6, nx=3, nz=1, top=(.09, .095, .11), cap=ROOFD); h.slut()
def nabo():
    """red-brick house with white banners across Groennegaardsvej"""
    h = new('Roedstenshus med flag, Groennegaardsvej', (229935563,))
    h.krop(osm(229935563), 3.6, B(.33, .10, .058), rows(1.0, 1, 3, 1.5), sp=4.2, w=1.5, top=(.11, .11, .115), cap=WHITE2)
    for i in range(5):
        p = (965.0 + i * 1.2, -46.0 + i * 5.6); post(h, p, .05, 0, 6.0, ZINC)
        for f in (h.face(p, (p[0] - .2, p[1] - 1.0)), h.face((p[0] - .2, p[1] - 1.0), p)): f.rect(0, f.L, 2.6, 5.8, (.70, .71, .72)); f.rect(.15, f.L - .15, 3.6, 4.5, (.03, .12, .36), .01)
    h.slut()
def windows(h, f, xs, z0, z1, w=1.05, fr=WHITE, nz=2):
    for x in xs: f.box(x - w / 2 - .08, x + w / 2 + .08, z0 - .12, z0, STONE, .09, 0); f.window(x, z0, z1, w, 2, nz, fr, .08)
def hvidt_hus():
    """south-east corner: white house with a black mansard roof, a low hedge of conifers round the garden"""
    h = new('Hvidt hjoernehus, Rosendahlsgade', (614431066,))
    a, b, D = (953.9, -163.1), (956.1, -153.8), 8.7; W_ = (.72, .72, .70); K = (.028, .028, .032)
    q = [a, (962.5, -164.7), (964.4, -154.9), b]; h.solid.append(Polygon(q))
    west, north = h.face(b, a), h.face(q[2], b); east, south = h.face(q[1], q[2]), h.face(a, q[1])
    for f in (west, north, east, south): f.rect(0, f.L, 0, 3.4, W_); f.rect(0, f.L, 0, .45, (.20, .20, .21), .02)
    # mansard: steep lower slope all round the long sides, gables at the street end and the back
    c = lambda p, r, k: (p[0] + (r[0] - p[0]) * k, p[1] + (r[1] - p[1]) * k)
    for p, r, p2, r2 in ((b, a, q[2], q[1]), (q[2], q[1], b, a)):
        m0, m1 = c(p, p2, .14), c(r, r2, .14); t0, t1 = c(p, p2, .5), c(r, r2, .5)
        h.slope([(*p, 3.4), (*r, 3.4), (*m1, 5.9), (*m0, 5.9)], K); h.slope([(*m0, 5.9), (*m1, 5.9), (*t1, 7.4), (*t0, 7.4)], K)
    for f in (west, east): f.poly([(0, 3.4), (f.L, 3.4), (f.L * .86, 5.9), (f.L / 2, 7.4), (f.L * .14, 5.9)], W_)
    windows(h, west, (1.6, 3.7, 5.8, 7.9), 1.1, 2.5, 1.0); windows(h, west, (west.L / 2 - .6, west.L / 2 + .6), 4.2, 5.6, 1.1)
    windows(h, north, (1.8, 4.5, 7.2), 1.1, 2.5, 1.2); windows(h, south, (2.0, 6.0), 1.1, 2.5, 1.2)
    h.kasse((960.0, -159.5), .7, .7, 6.6, 8.4, B(.30, .10, .06))
    haek(h, (951.6, -153.6), (951.2, -166.0), .7, 1.7, 41, (.035, .085, .035)); haek(h, (952.0, -153.4), (955.4, -153.4), .7, 1.6, 42, (.035, .085, .035))
    h.slut()
def gult_hus():
    """south-west corner: cream house with a dark roof and brick-brown gables; grey wooden fence round the garden"""
    h = new('Gult hjoernehus, Rosendahlsgade', (614430153,))
    a, b = (896.8, -142.4), (887.2, -140.4); C = (.60, .53, .35)
    v = G.villa('', a, b, 9.0, e=3.3, r=4.2, wall=C, roof=(.050, .048, .050), axis='s', hip=(0, 0))      # borrow the shape
    for attr in ('wall', 'roof'):
        for pts, col in getattr(v, attr): (h.roof if attr == 'roof' else h.wall).append((pts, h.col(v.pal[col])))
    h.solid.append(v.foot)
    for f in (v.F[1], v.F[3]):
        g = h.face(f.p(0, 0)[:2], f.p(f.L, 0)[:2]); g.poly([(g.L * .2, 5.0), (g.L * .8, 5.0), (g.L / 2, 7.45)], (.17, .065, .04), .02); windows(h, g, (g.L / 2 - .8, g.L / 2 + .8), 3.7, 5.0, .9); windows(h, g, (2.0, 7.0), 1.1, 2.5, 1.1)
    f = h.face(a, b); windows(h, f, (1.5, 3.6, 7.9), 1.1, 2.5, 1.1, (.12, .08, .05)); f.rect(5.25, 6.35, .1, 2.35, (.10, .055, .035), .04)
    h.kasse((892.6, -138.6), .6, .6, 5.6, 8.2, B(.30, .10, .06))
    h.slut()
    h = new('Graat plankevaerk ved hjoernet')
    FE = (.17, .18, .185)
    for a, b in (((897.5, -143.2), (925.0, -149.6)), ((925.0, -149.6), (930.0, -153.2)), ((930.0, -153.2), (928.8, -169.0))):
        bar(h, a, b, .08, 1.55, FE); h.solid.append(LineString([a, b]).buffer(.08))
        for f in (h.face(a, b), h.face(b, a)):
            for i in range(int(f.L / .17)): f.rect(i * .17, i * .17 + .02, .05, 1.55, (.10, .105, .11), .05)
    haek(h, (916.0, -149.6), (924.0, -151.4), 1.6, 1.9, 43, (.085, .050, .030), 8)
    h.trees = [(919.0, -155.0, .7), (924.5, -160.0, .55), (913.0, -152.0, .5)]
    h.slut()

# ------------------------------------------------------------------ masts
def master():
    """the tall green lattice masts at the crossing, with a lamp or a signal head on an arm"""
    for k, (p, d) in enumerate((((926.6, -128.0), (.30, -.95)), ((950.6, -131.0), (-.98, -.19)), ((948.6, -152.4), (-.19, .98)), ((928.6, -149.6), (.98, .19)))):
        h = new(f'Gittermast {k + 1}'); H = 8.6; s = .28
        cs = [(p[0] - s, p[1] - s), (p[0] + s, p[1] - s), (p[0] + s, p[1] + s), (p[0] - s, p[1] + s)]
        for c in cs: post(h, c, .045, 0, H, MAST, False)
        for i in range(4):
            a, b = cs[i], cs[(i + 1) % 4]; L = math.dist(a, b)
            for g in (h.face(a, b), h.face(b, a)):
                for j in range(12):
                    z = .2 + j * .68; x0, x1 = (0, L) if j % 2 else (L, 0); q = [g.p(x0, z, .05), g.p(x1, z + .68, .05), g.p(x1, z + .75, .05), g.p(x0, z + .07, .05)]; h.quad(q, MAST)
        arm = (p[0] + d[0] * 4.6, p[1] + d[1] * 4.6); t = ((arm[0] - p[0]) / 4.6, (arm[1] - p[1]) / 4.6)
        h.kasse(((p[0] + arm[0]) / 2, (p[1] + arm[1]) / 2), 4.6, .1, 7.1, 7.22, MAST, t)
        g = h.face(p, arm); g.poly([(0, 8.45), (g.L, 7.15), (g.L, 7.25), (0, 8.55)], MAST); g = h.face(arm, p); g.poly([(0, 7.15), (g.L, 8.45), (g.L, 8.55), (0, 7.25)], MAST)
        h.kasse(arm, .7, .32, 6.95, 7.25, DARK, t)
        h.solid.append(Point(p).buffer(.4)); h.slut()

ok(); q8(); rema(); blok(); nabo(); hvidt_hus(); gult_hus(); master()
