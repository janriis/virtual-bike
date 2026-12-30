# Danmarksvej and Jyllandsvej house by house, after Street View October 2025 (the blocks by Danmarksvej: July 2021).
# Reference only, no imagery included. Coordinates as in tunoevej.py: u = metres along the front from the left as
# seen from the street, d = metres from the middle of that street.
# Positions are read off the pictures, so they are approximate (about half a metre).
# Guessed: heights, the sides facing away from the street, and the houses hidden behind hedges and trees
# (Jyllandsvej by the pines and the tall hedges, Danmarksvej nr. 429056 and 430304).
import math
from shapely.geometry import LineString
from huse import GLASS
from gadehuse import B, WHITE, DARK, STONE
from tunoevej import plotter, YB, YD, YL, BLK, DGR, GBR, GRY, WOOD, DWOOD, BROWN, WH, BLACK, FASC, GRN, DGRN, THUJA, BEECH, RED, OLIVE, LAV, YEL, WALL, LWALL, WWALL, PAVER, SLAB, GRAVEL, ASPH, SOIL, LGRAV

BRICK, OLIVEB, MOTT = B(.20, .07, .045), B(.33, .26, .13), B(.46, .31, .13)
RTILE, BTILE = (.26, .085, .045), (.085, .052, .04)
RENDER, GREYR, OCHRE, REDWOOD = (.55, .55, .52), (.36, .35, .37), (.62, .30, .05), (.20, .035, .025)
JYTILE = (.038, .024, .016)                # dark tiles; a touch of brown gives the tile surface, not the glossy slate
CORR, LAWN = (.17, .175, .18), (92, 112, 62)
AUTUMN, RUST = (.20, .11, .02), (.16, .05, .025)

def build(v):
    T_ = []
    Dn = LineString(list(v.ROADS[25507605].coords)[::-1])
    DnP = plotter(v, Dn, 'Danmarksvej nord', T_)
    DsP = plotter(v, v.ROADS[30082045], 'Danmarksvej', T_)
    JyP = plotter(v, v.ROADS[30081905], 'Jyllandsvej', T_)
    n = [0]
    def plot(cls, i):
        n[0] += 1; return cls(i, n[0])
    def house(cls, i, wall, sides='F', e=2.75, frame=WHITE):
        P = plot(cls, i); P.walls(wall, e, sides=sides, frame=frame); return P

    def steps(P, u, d, w=1.2, rail=True):
        for k in range(3): P.block(u - w / 2, u + w / 2, d + k * .28, d + .9, k * .17, (k + 1) * .17, (.27, .26, .24))
        if rail:
            for s in (-1, 1): P.block(u + s * w / 2 - .02, u + s * w / 2 + .02, d, d + .04, 0, 1.3, BLACK); P.block(u + s * w / 2 - .02, u + s * w / 2 + .02, d, d + .9, 1.25, 1.3, BLACK)
    def standard(P, u, d, z=1.7, r=.42, c=GRN):                 # a clipped little tree on a stem
        P.block(u - .04, u + .04, d - .04, d + .04, 0, z - r, BROWN)
        for k, q in enumerate((.6, 1, .8)):
            P.seed += 1
            from gadehuse import haek
            zz = z - r + k * r * .6
            f = P.h.face(P.xy(u - r * q, d), P.xy(u + r * q, d)); g = P.h.face(P.xy(u + r * q, d), P.xy(u - r * q, d))
            import random; R_ = random.Random(P.seed)
            for h_ in (f, g):
                for _ in range(45):
                    s = R_.uniform(0, h_.L - .08); y = zz + R_.uniform(0, r * .7); m = R_.choice((.7, 1, 1.3))
                    h_.rect(s, s + .09, y, y + .07, tuple(t * m for t in c), R_.uniform(.02, r * q))
    def skylight(P, u0, u1, d0, d1, r, a=.3, b=.62):            # on the slope that faces the street
        z = lambda f: P.e + r * f + .09; d = lambda f: d0 + (d1 - d0) / 2 * f
        P.h.slope([(*P.xy(u0, d(a)), z(a)), (*P.xy(u1, d(a)), z(a)), (*P.xy(u1, d(b)), z(b)), (*P.xy(u0, d(b)), z(b))], (.03, .045, .075))
    def fence(P, a, b, z, c=DWOOD, step=.16):
        f = P.h.face(P.xy(*a), P.xy(*b)); g = P.h.face(P.xy(*b), P.xy(*a))
        for h_ in (f, g):
            s = 0
            while s < h_.L - .09: h_.rect(s, s + .09, .08, z, c, .02); s += step
            h_.box(0, h_.L, z * .72, z * .72 + .08, c, .045)
    def spruce(P, u, d, z, r, c=DGRN, tiers=10):
        from gadehuse import haek
        P.block(u - .12, u + .12, d - .12, d + .12, 0, z * .5, BROWN)
        for k in range(tiers):                                   # tier k sits higher and is narrower
            t = k / tiers; rr = r * (1 - .88 * t); zz = .5 + (z - .5) * t; P.seed += 1
            a, b = P.xy(u - rr * .72, d), P.xy(u + rr * .72, d); f = P.h.face(a, b); g = P.h.face(b, a)
            import random; R_ = random.Random(P.seed)
            for h_ in (f, g):
                for off in (rr * .72, rr * .36, .02):
                    half = math.sqrt(max(.05, 1 - (off / rr) ** 2))
                    for _ in range(int(rr * 26)):
                        x = h_.L / 2 + R_.uniform(-1, 1) * h_.L / 2 * half; y = zz + R_.uniform(0, (z - .5) / tiers * 1.25) - abs(x - h_.L / 2) * .22; m = R_.choice((.65, .9, 1.15, 1.4))
                        P.h.quad([h_.p(x - .2, y, off), h_.p(x, y - .09, off + .06), h_.p(x + .2, y, off), h_.p(x, y + .2, off - .03)], tuple(q * m for q in c))
    def lawn(P, u0, u1, d0, d1): P.ground(u0, u1, d0, d1, LAWN)

    # ====================== Danmarksvej, north part, west side (from Norgesvej southwards) ======================
    P = house(DnP, 614427290, BRICK)                             # red brick bungalow on the corner, white barge board
    P.roof(.6, 14.2, 10.6, 22.0, GBR, 1.9, 'x', wall=BRICK)
    for u in (3.0, 6.6, 10.4): P.win(u, 1.0, 1.05, 2.15, nx=1)
    P.win(14.0, 1.2, side='R', frame=WHITE)
    P.hedge((-1.0, 6.0), (15.8, 6.0), 1.55); P.hedge((15.8, 6.0), (15.8, 24), 1.55)

    P = house(DnP, 614429476, BRICK, sides='')                   # behind it along Norgesvej: steep red tiles
    P.roof(1.0, 17.4, 29.0, 38.5, RTILE, 3.2, 'd')

    P = plot(DnP, 614431436); P.walls(BRICK, open_=[(-.5, 6.0, 10.5, 19.3)], sides='', frame=DARK)   # brown hipped roof, carport
    P.roof(1.0, 21.6, 12.0, 23.8, BTILE, 1.8, 'x', hip=True); P.carport(.3, 6.0, 11.3, 19.2, DWOOD)
    P.ground(.2, 6.0, 4.8, 19.2, PAVER); P.hedge((6.3, 6.0), (22.5, 6.0), 1.5); P.tree(20.5, 8.5, .55)

    P = house(DnP, 614427717, BRICK)                             # gable to the street, two white windows, ivy on the fence
    P.roof(6.9, 15.9, 11.6, 21.8, DGR, 2.5, 'd'); P.roof(.2, 6.9, 12.0, 21.5, DGR, 1.6, 'd')
    for u in (10.4, 11.9): P.win(u, .95, .95, 2.3, nx=1)
    P.hedge((-.5, 6.2), (3.4, 6.2), 1.45); P.hedge((3.2, 7.0), (6.8, 7.0), 2.0, DGRN, .9); P.conifer(8.6, 6.8, 3.6, 1.1)
    fence(P, (10.2, 5.6), (11.8, 5.6), 1.0, LWALL); P.hedge((12.0, 6.2), (16.4, 6.2), 1.5); P.hedge((14.2, 6.6), (16.6, 6.6), 2.1, DGRN, 1.1)
    P.ground(9.9, 12.0, 4.8, 11.6, SLAB)

    P = house(DnP, 614431509, MOTT, sides='', frame=DARK)        # low yellow brick behind a tall hedge
    P.roof(.3, 18.2, 11.0, 27.0, BTILE, 1.2, 'x', hip=True)
    P.hedge((-.5, 5.8), (19.0, 5.8), 1.6, GRN, .9); P.bush(6.5, 7.6, 1.6, 2.9, RUST); P.tree(16.5, 8.0, .5)

    P = house(DnP, 614428255, RENDER)                            # pale render, dark gable roof, on the corner of Finlandsvej
    P.roof(1.0, 14.6, 18.0, 29.0, DGR, 2.0, 'x', wall=RENDER)
    P.win(5.0, 1.4); P.win(9.6, 1.4)
    P.hedge((-.5, 6.0), (15.5, 6.0), 1.35); P.hedge((15.5, 6.0), (15.5, 20), 1.35)

    P = house(DnP, 614429056, BRICK, sides='')                   # hidden (guessed)
    P.roof(.5, 13.2, 16.0, 25.8, DGR, 2.0, 'x'); P.hedge((-.5, 6.0), (14.5, 6.0), 1.9, GRN, .9)

    P = house(DnP, 614430304, RENDER, sides='')                  # hidden behind a tall hedge (guessed)
    P.roof(.3, 13.0, 11.0, 21.5, GRY, 1.8, 'x', wall=RENDER); P.hedge((-.5, 6.0), (14.0, 6.0), 2.0, GRN, 1.0); spruce(P, 13.6, 8.5, 6.0, 1.3)

    # ====================== Danmarksvej, north part, east side ======================
    P = house(DnP, 614427805, RENDER, sides='')                  # white render with a red brick middle, red tiles (towards Norgesvej)
    P.roof(.3, 13.6, 19.5, 30.5, RTILE, 3.0, 'x', wall=RENDER); P.flat(12.8, 16.8, 17.5, 24.0, WH)
    P.chimney(9.5, 25.0, 3.0, 6.6, BRICK[:3], .7)

    P = house(DnP, 614428330, BRICK, sides='')                   # red brick bungalow, big white window, picket fence
    P.roof(.2, 12.6, 17.6, 32.0, DGR, 1.7, 'x', wall=BRICK); P.roof(2.6, 9.0, 11.0, 20.0, DGR, 1.5, 'd')
    P.win(5.8, 2.8, .7, 2.2, nx=3)
    fence(P, (-.5, 5.8), (13.5, 5.8), 1.0, (.24, .2, .16)); lawn(P, -.5, 13.5, 6.0, 11.0)

    P = house(DnP, 614428325, BRICK, sides='')                   # red brick, steep red roof with a dormer to Norgesvej
    P.roof(.4, 15.6, 12.8, 21.4, RTILE, 3.3, 'd')
    P.block(6.4, 9.0, 13.3, 15.4, 3.4, 4.6, BRICK[:3], RTILE)
    P.hedge((-1.0, 6.0), (17.0, 6.0), 1.7, GRN, .9)

    P = house(DnP, 614427177, BRICK)                             # one and a half storeys, two skylights, low flat wing in front
    P.roof(5.4, 15.4, 11.8, 24.0, RTILE, 3.4, 'x'); P.flat(.2, 8.0, 21.0, 24.6, WH)
    P.roof(.2, 8.0, 20.9, 24.4, DGR, .25, 'x', e=2.8)
    skylight(P, 7.2, 8.6, 11.8, 24.0, 3.4); skylight(P, 11.6, 13.0, 11.8, 24.0, 3.4)
    P.win(7.4, 1.6, frame=WHITE); P.win(12.6, 1.6); P.chimney(10.5, 17.9, 5.0, 6.8, BRICK[:3], .55)
    P.hedge((-.5, 6.0), (6.2, 6.0), 1.45); P.hedge((8.0, 6.0), (16.5, 6.0), 1.55)

    P = house(DnP, 614430853, RENDER, sides='')                  # low grey corrugated roof behind a hedge on a stone edge
    P.roof(.3, 16.8, 11.2, 23.0, CORR, 1.0, 'x', hip=True, wall=RENDER)
    P.low((-.8, 5.3), (18.0, 5.3), .25, (.2, .19, .17), .45); P.hedge((-.8, 6.0), (18.0, 6.0), 1.5, GRN, 1.0); P.bush(2.2, 7.6, 1.0, 2.7, (.10, .025, .045))

    P = house(DnP, 614431033, RENDER, sides='FR', e=2.9)         # white render, grey roof, window bay to Finlandsvej, big spruces
    P.roof(.3, 11.0, 15.0, 24.6, CORR, 3.0, 'd', wall=RENDER)
    P.win(3.8, .9, 3.3, 4.3, nx=2, sill=STONE); P.win(7.2, .9, 3.3, 4.3, nx=2)
    P.win(18.8, 2.6, .9, 2.25, nx=4, side='R'); P.win(22.4, 1.0, side='R')
    P.chimney(6.0, 21.0, 3.6, 6.4, BRICK[:3], .6)
    P.low((-1.0, 6.3), (12.5, 6.3), .3, LWALL, .3); lawn(P, -1, 12.5, 6.4, 14)
    spruce(P, 8.6, 8.2, 10.5, 2.0); spruce(P, 11.2, 10.0, 9.0, 1.7); P.bush(2.6, 9.5, 1.0, 1.4, RUST); P.shrubs(3.5, 7.0, 12.8, (YEL, OLIVE), .6, .9)

    P = house(DnP, 614431540, OCHRE, sides='', e=2.9)            # ochre render, red tiles, white garden wall to Finlandsvej
    P.roof(.3, 17.6, 14.0, 23.6, RTILE, 2.3, 'd', wall=OCHRE)
    P.chimney(5.5, 13.6, 0, 5.6, RENDER, .75); P.block(5.47, 5.53, 13.57, 13.63, 5.6, 7.6, (.2, .2, .2))
    for z in (6.7, 7.1, 7.5): P.block(5.15, 5.85, 13.58, 13.62, z, z + .03, (.2, .2, .2))
    # the wall and the hedge on it run along Finlandsvej, the viewer's left
    P.low((-.9, 5.4), (-.9, 24.0), .75, (.62, .62, .59), .3); P.hedge((-.3, 6.2), (-.3, 23.0), 1.7, GRN, .7)
    P.conifer(1.0, 24.6, 6.4, .9, DGRN); P.hedge((0, 6.0), (17.0, 6.0), 1.3)

    P = house(DnP, 614428847, BRICK, sides='')                   # further along Finlandsvej
    P.roof(1.0, 13.6, 27.5, 40.0, RTILE, 2.3, 'd')

    P = plot(DnP, 614429559)                                     # flat grey garage with black double doors
    P.walls((.3, .31, .31), 2.4, sides='FLR'); P.flat(.6, 14.4, 8.6, 14.6, DWOOD, 2.4)
    P.panel(2.8, 2.4, 0, 2.15, BLACK, ribs=4); P.panel(7.4, 2.4, 0, 2.15, BLACK, ribs=4)
    P = house(DnP, 614428179, (.34, .34, .33), sides='', e=2.5)  # low grey house behind it (guessed)
    P.roof(1.0, 17.6, 12.5, 24.0, DGR, .5, 'x', hip=True); fence(P, (-.3, 6.2), (18.5, 6.2), 1.5, (.16, .14, .12), .11)

    # the green where Sverigesvej loops: lawn with rowan and lime trees in autumn colours
    g = plot(DnP, 614430129)                                     # red walls, pale grey gable boards (on Sverigesvej)
    g.walls(REDWOOD, sides='', frame=WHITE); g.roof(.2, 17.2, 25.8, 33.2, DGR, 2.2, 'd', wall=(.45, .46, .46))

    # ====================== Danmarksvej, south of Gedservej ======================
    P = house(DsP, 614429171, REDWOOD, sides='FR')               # red painted boards, red tiles, white window band to Gedservej
    P.roof(.4, 14.8, 10.0, 23.0, (.17, .07, .048), 2.6, 'd')
    for u in (4.6, 8.2): P.win(u, 1.0, 1.0, 2.2)
    P.win(17.0, 2.9, .95, 2.2, nx=4, side='R')
    for k in range(1, 40):
        u = .4 * k
        if u < 12: P.panel(u, .03, 0, 2.7, (.11, .02, .015), o=.008)
    P.shrubs(-.5, 13.0, 6.6, (GRN, RUST, OLIVE), .6, .8, 1.5)

    P = house(DsP, 614427811, GREYR, sides='FL', e=2.8)          # pale grey render, orange tiles, gable to Danmarksvej
    P.roof(.4, 22.3, 9.4, 17.5, (.36, .12, .05), 3.3, 'x', wall=GREYR)
    P.win(14.0, .85, 3.5, 4.5, side='L', nx=2)
    P.win(15.0, 1.0, 1.0, 2.1, side='L'); P.win(17.5, 1.0, 1.0, 2.1, side='L')
    for u in (3.0, 6.5, 15.5, 19.5): P.win(u, 1.2)
    fence(P, (-.6, 5.6), (22.5, 5.6), .95, BLACK, .2); P.shrubs(1.0, 21.0, 6.8, (OLIVE, RUST, GRN, GRN), .65, 1.0, 2.1)

    P = house(DsP, 614431733, MOTT, sides='')                    # behind a tall beech hedge, solar panels
    P.roof(.3, 15.0, 15.2, 24.2, BLK, 2.0, 'x'); skylight(P, 2.0, 12.5, 15.2, 24.2, 2.0, .2, .8)
    P.roof(2.0, 11.3, 11.4, 16.0, BLK, 1.4, 'd')
    P.hedge((-1.5, 6.0), (17.0, 6.0), 2.2, BEECH, 1.0)

    P = house(DsP, 614431182, BRICK, sides='', e=5.2)            # two storeys of red brick, set back
    P.roof(.4, 10.0, 19.0, 35.2, DGR, 1.8, 'x')

    P = house(DsP, 614430253, RENDER, sides='F', frame=DARK)     # white render, black gable, red-framed picture window, sunroom
    P.roof(0, 8.2, 9.5, 20.0, BLK, 2.6, 'd', wall=RENDER); P.roof(8.2, 13.5, 8.3, 18.0, BLK, .6, 'x', hip=True)
    P.win(3.6, 2.7, .95, 2.4, nx=3, frame=(.16, .035, .03))
    P.panel(10.9, 4.6, 0, .95, BRICK[:3], o=.05); P.win(9.9, 2.0, 1.05, 2.15, nx=3, sill=None); P.win(12.1, 1.9, 1.05, 2.15, nx=3, sill=None)
    fence(P, (-.3, 5.6), (10.0, 5.6), .85, DWOOD); P.shrubs(.5, 8.5, 6.8, (GRN, OLIVE), .5, .7); P.ground(10.5, 14.0, 4.8, 8.0, PAVER)

    P = plot(DsP, 614429848)                                     # white garage with a black door at the end of a pale drive
    P.walls(RENDER, 2.5, sides='FLR'); P.flat(0, 10.2, 12.0, 25.6, BLACK, 2.5)
    P.panel(3.8, 2.3, 0, 2.2, BLACK, ribs=2); P.ground(-.2, 6.5, 4.8, 12.6, LGRAV)

    P = house(DsP, 614428427, RENDER, sides='F', frame=DARK)     # white render, gable to the street, one window
    P.roof(.3, 9.5, 9.4, 26.4, BLK, 2.4, 'd', wall=RENDER); P.win(2.3, .95, 1.0, 2.2, nx=1, frame=BLACK)
    P.low((-.5, 5.4), (10.4, 5.4), .22, LWALL); P.hedge((-.5, 6.0), (3.5, 6.0), 1.25, GRN); P.hedge((3.5, 6.0), (7.0, 6.0), 1.3, RUST); P.hedge((7.0, 6.0), (10.2, 6.0), 1.2, OLIVE)

    P = plot(DsP, 614430978); P.walls(MOTT, open_=[(-.5, 3.8, 21.8, 30.6)], sides='F', frame=DARK)   # yellow gable, drive and carport on the left
    P.roof(3.8, 12.8, 10.6, 30.2, BLK, 2.3, 'd'); P.carport(.2, 3.7, 21.9, 30.2, DWOOD)
    P.ground(-.2, 3.8, 4.8, 21.9, LGRAV); P.hedge((4.2, 6.0), (14.0, 6.0), 1.45); P.bins(3.0, 9.4)

    P = house(DsP, 614429827, MOTT, sides='F', frame=DARK)       # long yellow brick, black hipped roof, small window band
    P.roof(.3, 22.3, 10.6, 24.6, BLK, 2.6, 'x', hip=True, ov=.6)
    for u in (1.9, 3.15, 4.4, 5.65): P.win(u, 1.0, 1.55, 2.2, nx=1, sill=None)
    P.panel(3.8, 5.3, 1.45, 1.55, STONE, o=.06); P.win(13.0, 1.4, .95, 2.15); P.win(18.3, 3.0, .95, 2.15, nx=3)
    skylight(P, 5.2, 6.4, 10.6, 24.6, 2.6, .25, .5)
    f, s = P.at('R', 17.0); f.rect(.2, f.L - .2, 2.15, 2.72, BLACK, .05)
    P.hedge((-.4, 5.5), (23.5, 5.5), .85, GRN, .6); fence(P, (-4.5, 5.6), (-.6, 5.6), 1.6, BLACK, .2)
    P.shrubs(.8, 3.0, 8.4, (OLIVE,), .7, 1.6, 2.0); P.bush(8.2, 8.6, .8, 1.5, YEL); P.bush(10.2, 8.8, .7, 1.2, OLIVE); P.bush(15.6, 8.8, .5, .9, GRN)

    P = house(DsP, 614430915, MOTT, sides='F', frame=DARK)       # yellow brick, black hipped roof, clipped hedge
    P.roof(.4, 22.0, 10.2, 20.6, BLK, 2.4, 'x', hip=True)
    P.win(8.0, 1.5); P.win(14.5, 1.5); P.hedge((-.5, 5.8), (22.5, 5.8), 1.25)

    # the long garage row, dark boards and a flat roof
    P = plot(DsP, 1507402285); P.walls(DWOOD, 2.35, sides='FLR', frame=DWOOD)
    for k in 'FLR':
        for a, b in P.faces[k]:
            f = P.h.face(a, b); s = .1
            while s < f.L - .05: f.rect(s, s + .025, .05, 2.2, (.016, .012, .01), .012); s += .34
            s = 2.6
            while s < f.L - .5: f.rect(s, s + .09, 0, 2.3, (.014, .01, .008), .02); s += 2.6
    q = list(P.body.exterior.coords)[:-1]; P.h.quad([(*p, 2.55) for p in q], DGR, True)
    for a, b in zip(q, q[1:] + q[:1]):
        f = P.h.face(a, b); f.box(-.25, f.L + .25, 2.33, 2.57, (.3, .3, .3), .25, 0)

    # ====================== the two four-storey blocks by Danmarksvej (July 2021) ======================
    def blok(i, wall, sp, w, nx, balconies=False):
        P = plot(DsP, i); p = P.poly; rows = [(.95 + 2.8 * k, 2.3 + 2.8 * k) for k in range(4)]
        P.h.krop(p, 11.4, wall, rows, sp=sp, w=w, nx=nx, nz=1, frame=WHITE, minl=2.4)
        R = v.rects(p)
        for k, q in enumerate(R): P.h.tag(q, 11.4 + .02 * k, 2.8, (.27, .09, .055), (1, 1), wall=wall, ov=.4)
        if balconies:
            a, b = R[0][2], R[0][3]; f = P.h.face(a, b); s = 6.0
            while s + 4 < f.L - 3:
                for k in (1, 2, 3): f.box(s, s + 4.0, 2.8 * k - .1, 2.8 * k + 1.0, (.55, .55, .53), 1.0)
                s += 12.0
    blok(319753898, (.17, .16, .15), 2.3, 2.05, 2, True)
    blok(319753899, B(.19, .14, .11), 3.0, 1.25, 2)

    # ====================== Jyllandsvej, south-west side (from the north-western end) ======================
    P = house(JyP, 614430834, BRICK, sides='')                   # red brick gable with white barge, white garage on the left
    P.roof(3.9, 14.5, 9.2, 30.6, JYTILE, 2.6, 'd'); P.flat(.1, 4.2, 9.2, 13.4, WH)
    P.panel(1.9, 3.7, 0, 2.7, RENDER, ribs=12)
    P.low((-1.0, 6.0), (16.0, 6.0), .2, LWALL); P.hedge((-1.0, 6.8), (16.0, 6.8), 1.4, GRN, .9); P.hedge((16.0, 6.8), (16.0, 22), 1.4)

    P = house(JyP, 614429894, OLIVEB, sides='F', frame=DARK)     # nr. 12: olive-yellow brick, wide low hipped roof
    P.roof(.2, 18.4, 6.5, 18.6, JYTILE, 1.6, 'x', hip=True, ov=.9)
    P.win(6.3, 1.2, 1.55, 2.2, nx=2, frame=DWOOD); P.win(8.4, 1.5, .9, 2.25, nx=1, frame=DWOOD)
    P.win(10.7, 1.5, .9, 2.25, nx=1, frame=DWOOD); P.win(15.4, 1.5, .9, 2.25, nx=1, frame=DWOOD)
    P.low((-.5, 5.2), (19.0, 5.2), .22, (.2, .19, .17), .3); P.hedge((-.5, 5.6), (19.0, 5.6), 1.2, GRN, .6)

    P = house(JyP, 614431528, BRICK)                             # red brick, dark roof, white doors, stone wall with steps
    P.roof(4.1, 19.1, 7.2, 20.0, JYTILE, 1.9, 'x', hip=True, ov=.55)
    P.door(8.6, 1.0, WH, WH, light=False, z=2.3); P.win(10.5, 1.0, 1.1, 2.1, nx=2); P.win(15.3, .95, 1.1, 2.1, nx=2)
    P.door(17.2, .95, WH, WH, z=2.3); steps(P, 17.3, 5.2, 1.3, False)
    P.low((-.5, 5.2), (16.4, 5.2), .5, (.24, .21, .18), .35); P.low((18.2, 5.2), (27.0, 5.2), .5, (.24, .21, .18), .35)
    P.ground(3.5, 19.5, 5.3, 7.0, GRAVEL); P.conifer(12.9, 6.1, 2.5, .8)
    P.hedge((1.0, 6.2), (6.8, 6.2), 1.1, DGRN, 1.0); P.bush(7.6, 6.0, .8, .7, RUST); P.hedge((20.0, 6.2), (27.0, 6.2), 1.35, GRN, 1.0)

    P = house(JyP, 614428949, MOTT, sides='F', frame=DARK)       # nr. 6: mottled yellow, door up some steps, three slits
    P.roof(0, 15.3, 7.3, 16.0, JYTILE, 1.7, 'x')
    P.win(1.5, 1.1, 1.45, 2.15, nx=1); [P.win(u, .22, 1.3, 2.3, nx=1, sill=None) for u in (4.55, 5.0, 5.45)]
    P.door(7.0, 1.0, BLACK, DARK, z=2.4); P.panel(7.85, .45, .4, 2.4, GLASS, o=.07); P.win(11.1, 1.5, 1.1, 2.3, nx=1, frame=BLACK)
    steps(P, 7.3, 6.2, 2.4)
    for u in (3.0, 6.0, 8.8, 11.0): standard(P, u, 5.7)
    P.ground(-4.5, -.1, 4.8, 16.0, PAVER); fence(P, (-6.0, 6.2), (-1.2, 6.2), 1.7, DWOOD, .1)
    P.hedge((14.0, 5.8), (20.0, 5.8), 2.0, OLIVE, 1.1); P.low((8.6, 5.0), (20.0, 5.0), .35, (.24, .21, .18))

    P = house(JyP, 614430555, MOTT, sides='')                    # nr. 4: grey roof with pale fascia behind a high hedge
    P.roof(7.0, 22.0, 7.6, 20.4, JYTILE, 1.9, 'x', wall=(.45, .46, .47)); P.roof(.2, 7.0, 13.4, 21.0, JYTILE, 1.4, 'x', hip=True)
    P.chimney(14.0, 12.0, 4.2, 5.3, BLACK, .3)
    P.hedge((3.8, 5.8), (23.0, 5.8), 1.85, GRN, .9); fence(P, (-3.0, 5.8), (3.6, 5.8), 1.6, DWOOD, .1)

    P = house(JyP, 614429991, MOTT, sides='')                    # behind pines and shrubs, pale stone wall (house guessed)
    P.roof(.3, 19.5, 11.0, 20.6, JYTILE, 2.0, 'x', hip=True)
    P.low((2.0, 5.4), (21.0, 5.4), .4, (.4, .39, .36))
    for u, d, z, r in ((4.0, 7.4, 3.6, 1.7), (9.0, 8.0, 2.6, 1.5), (16.5, 7.6, 3.9, 1.8)): spruce(P, u, d, z, r, GRN, 6)
    P.shrubs(2.5, 20.0, 6.4, (GRN, RUST, OLIVE, DGRN), .7, 1.1, 1.6)

    P = house(JyP, 614429303, MOTT, sides='')                    # hidden by a tall wild hedge (guessed)
    P.roof(.3, 15.0, 8.0, 20.0, JYTILE, 1.8, 'x', hip=True)
    P.hedge((-.5, 5.9), (8.0, 5.9), 2.3, DGRN, 1.0); P.hedge((8.0, 5.9), (15.0, 5.9), 2.1, GRN, 1.1); P.hedge((15.0, 6.0), (19.0, 6.0), 1.8, OLIVE, 1.0)
    spruce(P, 19.5, 8.0, 7.5, 2.4)

    P = house(JyP, 614429059, BRICK)                             # red brick, brown-grey roof, three white windows, flagpole
    P.roof(0, 14.9, 8.0, 20.0, (.11, .085, .065), 1.6, 'x', hip=True, ov=.8)
    P.door(5.15, .75, DWOOD, WH, light=False); [P.panel(4.95 + .14 * k, .04, .1, 2.1, WH, o=.075) for k in range(4)]
    for u in (6.7, 8.4, 11.3): P.win(u, 1.15, 1.1, 2.2, nx=2)
    P.chimney(8.3, 12.5, 3.6, 5.0, DGR, .35)
    P.block(-1.45, -1.35, 8.4, 8.5, 0, 7.5, (.75, .75, .75)); lawn(P, -6, -.2, 5.0, 9)
    P.shrubs(4.5, 14.5, 6.2, (GRN, OLIVE, RED, GRN), .5, .65, 1.1); P.bush(3.3, 6.4, .9, 1.0, DGRN); P.hedge((15.0, 6.2), (20.0, 6.2), 1.9, OLIVE, 1.1)

    P = house(JyP, 614428486, MOTT, sides='F', frame=DARK)       # yellow brick, black roof, three dark windows, young hedge
    P.roof(.2, 14.9, 7.8, 19.6, JYTILE, 1.7, 'x', hip=True, ov=.7)
    for u in (7.4, 10.2, 14.0): P.win(u, 1.4, .9, 2.25, nx=1, frame=DWOOD)
    lawn(P, -6, 4.0, 5.0, 10); P.hedge((-6.0, 5.6), (18.5, 5.6), .95, GRN, .45)

    P = house(JyP, 614427316, MOTT, sides='F', frame=DARK)       # nr. 10 on the corner: flat black roof, shrubs and rocks
    P.flat(0, 9.5, 8.0, 19.6, BLACK); P.flat(9.5, 17.8, 11.1, 19.6, BLACK); P.flat(.2, 8.7, 19.5, 24.7, BLACK)
    P.door(12.4, 1.0, DWOOD, DWOOD); P.win(14.8, .9, 1.2, 2.15, nx=1)
    P.ground(0, 17.8, 5.0, 11.0, LGRAV)
    P.bush(5.0, 6.8, 2.0, 2.9, (.09, .10, .022)); P.bush(1.0, 6.4, 1.0, 1.5, GRN); P.shrubs(.5, 9.0, 5.6, (LWALL, OLIVE), .5, .35, 1.0)
    P.shrubs(14.0, 19.5, 6.8, (RUST, GRN, OLIVE), .8, 1.5, 1.5); P.postbox(11.3, 6.0)
    P.block(14.4, 15.4, 5.3, 6.1, 0, .55, (.55, .55, .53))

    # ====================== Jyllandsvej, north-east side ======================
    P = house(JyP, 614431460, MOTT, sides='')                    # behind high shrubs in red and yellow (house guessed)
    P.roof(.2, 11.9, 17.8, 33.0, BLK, 1.9, 'd', hip=True)
    P.shrubs(-6.0, 14.0, 6.9, (GRN, (.1, .06, .02), OLIVE, DGRN, (.09, .035, .022)), .9, 2.1, 1.1)
    P.shrubs(-5.4, 14.0, 6.0, (OLIVE, GRN, (.14, .1, .02), DGRN, GRN, (.11, .03, .02)), .6, 1.2, .8)

    P = house(JyP, 614428587, MOTT, sides='')                    # nr. 4 opposite: two wings, drives between them
    P.roof(.2, 9.3, 17.6, 37.5, BTILE, 2.0, 'd', wall=OLIVEB[:3]); P.roof(16.2, 29.4, 17.4, 37.0, DGR, 2.4, 'd', wall=MOTT)
    P.win(23.0, 1.1, 1.1, 2.2, nx=2)
    P.ground(9.3, 16.0, 4.8, 30.0, LGRAV); fence(P, (9.4, 8.5), (10.8, 8.5), 1.7, (.12, .05, .03), .1); fence(P, (9.3, 17.0), (11.5, 17.0), 1.8, (.12, .05, .03), .1)
    P.hedge((12.6, 6.0), (12.6, 17.0), 1.1, BEECH, .5); P.hedge((-4.0, 6.0), (9.0, 6.0), 1.4, BEECH, .9); P.hedge((17.5, 6.0), (30.0, 6.0), 1.5, GRN, .9)

    for Q in T_:
        trees = getattr(Q.h, "trees", []); Q.h.slut(); Q.h.trees = list(trees or [])
