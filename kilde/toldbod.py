# Gammel Toldbod, house by house: nos. 1-33 on the south-west side, nos. 6-16 on the north-east side.
# Seen on Street View September 2025 (Street View writes "Gamle Toldbod") and from the air.
# Guessed: backs, back gardens, the side of the corner house towards Vestergade, parts hidden behind parked cars, the middle of the brick house beside the garages.
# vp(s, o): metres from Vestergade towards Stengade along the OLD OSM line, o > 0 = south-west (odd numbers), o < 0 = north-east. The centre line itself was moved 1-2 m north-east in by_osm.json.
import nybro, nbouley4, nbouley3, nbouley2, nbouley, sys, types
globals().update({k: v for k, v in vars(nbouley3).items() if not k.startswith('__')})
K0 = len(O4.HOUSES); S3 = O4.O3_s; k0 = len(S3); random.seed(113); N = 'Gammel Toldbod '
JJ = sys.modules['jesjessen']; TV1 = sys.modules['tvaer']; NO = sys.modules['noerre']; E3 = sys.modules['engboul3']; TE = sys.modules['tesdorpf']; OB4 = sys.modules['oesterbrogade4']
V = [(-108.5, 211), (-112.0, 223.8), (-118.2, 245.5), (-126.0, 254.8), (-161.2, 301.3), (-164.1, 304.4), (-215.1, 359.2), (-217.8, 362.1), (-232.7, 373.3)]
S_ = [0]
for a, b_ in zip(V, V[1:]): S_.append(S_[-1] + math.dist(a, b_))
VS = S_[1:-1]
def vp(s, o):
    i = max(0, min(len(V) - 2, next((i for i in range(len(V) - 1) if s <= S_[i + 1]), len(V) - 2))); a, b = V[i], V[i + 1]; L = S_[i + 1] - S_[i]; u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); d = s - S_[i]
    return (a[0] + u[0] * d - u[1] * o, a[1] + u[1] * d + u[0] * o)
def _om(M_, names):
    for n in names.split(): f = getattr(M_, n); globals()[n] = types.FunctionType(f.__code__, globals(), n, f.__defaults__)
pt = vp; _om(JJ, 'pl mu stakit kv kl _P M skab lygte'); _om(TV1, 'hm'); _om(NO, 'plk'); _om(sys.modules['engboul'], 'rhx silh karnap busk plader sten_ bed'); _om(sys.modules['engboul2'], 'hoejre lister'); _om(sys.modules['solvej'], '_bil')
_om(E3, 'ccw rund rundvin pylon mod kube baenk sten paddehat staak lampe lw frit konsol'); _om(TE, 'liste brev'); _om(nbouley, 'led hek tvhek kant pille rundt sok trin kv_ port flade baand hv'); _om(nbouley2, 'hydrant he vd'); _om(nbouley3, 'ryk_ind')
BUND[0] = (.42, .41, .38); HK3, LYSG = (.062, .092, .026), (.072, .098, .030); BRF, HVID, GRP, CRG, BAR = (.050, .036, .028), (.74, .735, .70), (.44, .425, .39), B(.50, .43, .32), (.15, .045, .030); RBL = B(.330, .135, .070)
def rum(h, q, x0, x1, d0, d1, z, c, foot=True): Y = mur(h, q, x0, x1, d0, d1, 0, z, c); h.parts.append(Polygon([q(x0, d0), q(x1, d0), q(x1, d1), q(x0, d1)])); return Y
def mansr(h, R, e, ins, z1, roof, top, ov=.25):                                           # mansard on any outline (counter-clockwise): steep slope along every edge, flat top
    def off(d):
        n = len(R); E = []
        for i in range(n): a, b = R[i], R[(i + 1) % n]; L = math.dist(a, b); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); E.append(((a[0] - u[1] * d, a[1] + u[0] * d), u))
        out = []
        for i in range(n): (p, u), (q_, w) = E[i - 1], E[i]; k = u[0] * w[1] - u[1] * w[0]; t = ((q_[0] - p[0]) * w[1] - (q_[1] - p[1]) * w[0]) / k; out.append((p[0] + u[0] * t, p[1] + u[1] * t))
        return out
    A, I = off(-ov), off(ins); [h.slope([(*A[i], e), (*A[(i + 1) % len(R)], e), (*I[(i + 1) % len(R)], z1), (*I[i], z1)], roof) for i in range(len(R))]; h.lid(I, z1, top, True); [h.face(a, b).box(-.02, h.face(a, b).L + .02, e - .18, e - .02, (.50, .49, .46), .2, 0) for a, b in zip(R, R[1:] + R[:1])]
def tom(f, xs, zs, c, x0=0, x1=None, w=.15):                                              # exposed timber: posts at xs, rails at zs
    x1 = f.L if x1 is None else x1; z0, z1 = zs[0], zs[-1]; [f.box(max(x0, x - w / 2), min(x1, x + w / 2), z0, z1, c, .035, 0) for x in xs]; [f.box(x0, x1, z - w / 2, z + w / 2, c, .03, 0) for z in zs]
def rude(f, x, z0, z1, w, nx=2, nz=3, fr=HVID, s=(.50, .49, .46)): f.box(x - w / 2 - .1, x + w / 2 + .1, z0 - .1, z0, s, .09, 0); f.window(x, z0, z1, w, nx, nz, fr, .08, .05)
def vifte(f, x, z0, z1, w, c=HVID): doer(f, x, z0, z1, w, c, .05); f.poly([(x + w * .34 * math.cos(math.pi * i / 8), z1 - .42 + w * .34 * math.sin(math.pi * i / 8)) for i in range(9)], GLASS, .075)      # door with a fan light
def gkvist(h, f, x, z, w, hh, back=3.2, c=(.40, .42, .43), o=-.75, pk=.28, nx=2): gkv(h, f, x, z, w, hh, pk, back, c, GRTG, w - .28, z + .12, z + hh - .06, nx, 3, o, HVID, c, .1)      # grey zinc dormer under a low gable
TAG, TAGM = ROED, (.23, .085, .045); SORT, LILA, PUD = (.035, .035, .04), (.46, .43, .43), (.58, .56, .50)

# ---- corner house towards Vestergade: undertaker's shop, red brick over a white shop floor, tiled mansard
R = [(-138.0, 225.4), (-122.5, 229.6), (-121.1, 231.9), (-122.4, 237.5), (-131.0, 235.6), (-132.6, 231.9), (-139.4, 230.2)]; h, F = rhx('hjørnet af Vestergade, bedemanden', R, 0, 6.05, RBR); mansr(h, R[:3] + R[3:], 6.05, .8, 8.9, TAG, FELT)
for y in F[:3]: y.rect(0, y.L, .3, 2.6, (.72, .71, .68), .03); y.rect(0, y.L, 0, .32, SORT, .035); y.box(0, y.L, 2.6, 2.68, (.72, .71, .68), .08, 0); rende(y, 6.05)
c_, k_, f = F[0], F[1], F[2]
for x in (1.75, 4.25): rude(f, x, 3.65, 5.0, 1.0, 2, 1)
f.rect(.6, 2.55, .5, 2.25, (.60, .59, .56), .035); f.window(1.58, .55, 2.15, 1.75, 1, 1, HVID, .06, .05); f.label(1.58, 2.24, 1.6, .17, .06, 'www.bedemandbrunsborg.dk', '#b9a6d8', '#4a3f78'); f.label(2.05, .72, .6, .18, .09, '2929 4326', '#4b4f4a', '#f0efe8'); f.window(4.2, 1.0, 2.1, 2.0, 2, 1, (.45, .45, .44), .06, .05)
rude(k_, k_.L / 2, 3.65, 5.0, .95, 2, 1); doer(k_, k_.L / 2, .32, 2.35, 1.0, HVID, .05, True); k_.box(k_.L / 2 - .7, k_.L / 2 + .7, 0, .3, STENC, .45, 0)
for x in (2.0, 5.2, 8.4, 11.6, 14.2): rude(c_, x, 3.65, 5.0, 1.0, 2, 1); c_.window(x, .9, 2.1, 1.3, 2, 1, HVID, .07, .05)
for y, X in ((f, (1.9, 4.1)), (c_, (4.0, 9.5))): [gkv(h, y, x, 6.55, 1.25, 1.45, .25, 1.6, (.42, .40, .38), TAG, .95, 6.7, 7.9, 2, 1, -.3, HVID, (.42, .40, .38), .1) for x in X]
for y in F[3:]: [rude(y, x, 3.65, 5.0, .9, 2, 1) for x in (y.L * .3, y.L * .7) if y.L > 4]
f.box(5.55, 5.72, 2.45, 2.85, (.72, .71, .68), .9, .0); skorst(h, c_, 9.0, 2.5, 8.7, 10.0, RBR, .7); slut(h, ('Bedemand Brunsborg', 'butik', 'funeral_directors', f.p(1.6, 0, 1.2)[:2]))

# ---- no. 5: blue, one storey, one wide white dormer
BL5 = (.20, .30, .47); h, q, L, F = hm('5', (-122.4, 237.5), (-123.6, 242.9), 7.5, 2.65, BL5); f, r, b, l = F; sadel(h, q, 0, L, 0, 7.5, 2.65, 3.3, TAGM, 's', BL5, .12); sok(F, .18, (.10, .10, .11)); rende(f, 2.65)
doer(f, 1.05, .15, 2.15, .85, HVID, .05, True); [rude(f, x, .95, 2.05, .9, 2, 3) for x in (2.6, 4.25)]; gkv(h, f, 2.35, 3.05, 1.75, 1.3, .25, 3.0, (.70, .70, .68), GRTG, 1.35, 3.15, 4.3, 3, 2, -.45, HVID, (.42, .43, .44), .14); skorst(h, f, .6, 3.6, 5.2, 7.0, (.25, .25, .25), .55); f.label(1.75, 1.95, .2, .16, .05, '5', '#23304f', '#e8e6dc'); [b.window(x, 1, 2.1, .9, 2, 2, HVID, .07, .05) for x in (1.3, 3.9)]; slut(h)

# ---- no. 7: black and white timber front with a white gable; no. 9: two storeys of cream-painted brick
u_ = (-4.1, 9.6); m_ = (-121.4 - 4.1 * .612, 243.4 + 9.6 * .612); HV7 = (.72, .715, .70)
h, q, L, F = hm('7', (-121.4, 243.4), m_, 7.0, 2.55, HV7); f, r, b, l = F; sadel(h, q, 0, L, 0, 7.0, 2.55, 3.5, OTG, 's', HV7, .15); tom(f, (.08, .75, 2.25, 3.75, 4.85, L - .08), (.12, .85, 2.48), (.11, .09, .075)); rende(f, 2.55); f.rect(0, L, 0, .12, SORT, .02)
[rude(f, x, .98, 2.2, 1.0, 2, 3, HVID, (.11, .09, .075)) for x in (1.5, 3.0, 5.45)]; doer(f, 4.3, .12, 2.15, .85, HVID, .05, True); l.window(3.5, 3.75, 4.75, .85, 2, 2, HVID, .07, .05); l.box(5.1, 5.45, 1.3, 1.95, (.55, .54, .52), .06, 0); skorst(h, f, 3.4, 3.5, 5.7, 7.2, B(.50, .40, .24), .8); [b.window(x, 1, 2.1, .9, 2, 2, HVID, .07, .05) for x in (1.6, 4.6)]; slut(h)
h = ny(N + '7, bænkkasse'); g = h.face((-121.55, 243.2), (-123.3, 242.75)); h.block([(-122.0, 243.25), (-122.15, 242.75), (-123.5, 243.05), (-123.4, 243.5)][::-1], 0, .62, (.30, .28, .25)); h.parts = [Point(-122.8, 243.1).buffer(.3)]; slut(h)
CRE9 = (.62, .575, .49); h, q, L, F = hm('9', m_, (-125.5, 253.0), 7.4, 5.4, CRE9); f, r, b, l = F; sadel(h, q, 0, L, 0, 7.4, 5.4, 1.7, FELT, 's', CRE9, .1); f.box(0, L, 2.95, 3.2, CRE9, .07, 0); f.box(0, L, 5.15, 5.4, CRE9, .09, 0); rende(f, 5.4)
[rude(f, x, 3.55, 4.85, .68, 2, 2, HVID, CRE9) for x in (.75, 1.95, 3.15)]; [rude(f, x, 1.0, 2.3, .72, 2, 2, HVID, (.15, .15, .16)) for x in (1.95, 3.2)]; doer(f, .72, .12, 2.2, .8, HVID, .05); f.box(.35, .6, 1.3, 1.55, HVID, .1, 0); [b.window(x, z, z + 1.2, .8, 2, 2, HVID, .07, .05) for x in (1, 3) for z in (1, 3.6)]; slut(h)

# ---- the passage with a bench niche, no. 11 in lilac timber work, no. 13A in blue
h = ny(N + '11, porthuset'); A, Z = (-125.5, 253.0), (-128.1, 255.0); R = [A, Z, (-129.3, 253.4), (-126.7, 251.4)]; R = R if Polygon(R).exterior.is_ccw else R[::-1]; h, F = h, mure(h, R, 0, 2.75, LILA); f = h.face(A, Z); h.lid(R, 2.76, FELT, True); f.box(-.03, f.L + .03, 2.75, 2.88, ROED, .16, -.2)
f.rect(.5, 1.95, .05, 2.35, (.36, .335, .34), .03); f.rect(.58, 1.87, .05, 2.28, (.27, .25, .255), .04); f.box(.55, 1.9, .55, .64, (.42, .25, .11), .12, .0); f.box(1.05, 1.35, .05, .55, LILA, .1, 0); f.rect(2.2, 3.1, .05, 2.3, (.15, .14, .15), .04); f.box(3.0, 3.06, 1.05, 1.12, (.5, .5, .5), .1, 0); slut(h)
BL13 = (.055, .095, .20); A, Z = (-128.1, 255.0), (-135.2, 263.5); w_ = lambda x: (A[0] + (Z[0] - A[0]) * x / 11.08, A[1] + (Z[1] - A[1]) * x / 11.08)
h, q, L, F = hm('11', A, w_(4.85), 6.6, 5.15, LILA); f, r, b, l = F; sadel(h, q, 0, L, 0, 6.6, 5.15, 1.6, ROED, 's', LILA, .15); tom(f, (.08, .95 - .25, 2.1, 2.85, 3.95, L - .08), (2.72, 3.75, 5.05), SORT); f.box(0, L, 2.58, 2.72, LILA, .09, 0); f.rect(0, L, 0, .12, SORT, .02); rende(f, 5.15)
[rude(f, x, 3.5, 4.65, .95, 2, 3, HVID, SORT) for x in (1.45, 3.4)]; [rude(f, x, .95, 2.2, 1.0, 2, 3, HVID, LILA) for x in (1.45, 3.45)]; f.label(4.6, 1.95, .18, .15, .04, '11', '#23242c', '#e8e6dc'); [b.window(x, z, z + 1.1, .9, 2, 2, HVID, .07, .05) for x in (1.3, 3.5) for z in (1, 3.6)]; slut(h)
h, q, L, F = hm('13A', w_(4.85), Z, 6.6, 2.5, BL13); f, r, b, l = F; sadel(h, q, 0, L, 0, 6.6, 2.5, 3.4, TAGM, 's', (.66, .65, .62), .12); f.rect(0, 1.25, 0, 2.5, LILA, .012); f.rect(0, L, 0, .12, SORT, .02); rende(f, 2.5)
vifte(f, .58, .12, 2.15, .85); doer(f, 1.9, .12, 2.1, .75, HVID, .05, True); [rude(f, x, 1.05, 2.1, 1.0, 2, 2, HVID, BL13) for x in (3.85, 5.35)]; lys(h, f, 1.5, 2.5, 3.4, 3.3, .42, .8); f.box(1.28, 1.4, 0, 2.45, (.30, .31, .33), .1, 0)
g_ = lambda u, z, o: f.p(u, z, o); f.rect(3.55, 5.85, 3.0, 4.25, (.52, .40, .22), -.35); f.rect(4.0, 5.3, 3.1, 4.2, (.16, .07, .04), -.33); f.window(4.65, 3.2, 4.1, 1.05, 2, 2, (.16, .07, .04), .09, -.31); [h.quad(Q_, (.64, .63, .60)) for u in (3.55, 5.85) for Q_ in ([g_(u, 2.6, -.35), g_(u, 4.25, -.35), g_(u, 5.0, -2.7), g_(u, 2.9, -2.7)], [g_(u, 2.9, -2.7), g_(u, 5.0, -2.7), g_(u, 4.25, -.35), g_(u, 2.6, -.35)])]; h.slope([g_(3.4, 4.22, -.15), g_(6.0, 4.22, -.15), g_(6.0, 5.1, -2.9), g_(3.4, 5.1, -2.9)], OTG); skorst(h, f, 5.2, 3.3, 5.5, 7.0, B(.33, .15, .09), .7); [b.window(x, 1, 2.0, .9, 2, 2, HVID, .07, .05) for x in (1.5, 4.5)]; slut(h)
h, F = rhx('13B, baghuset', [(-145.8, 245.2), (-136.4, 250.6), (-142.7, 257.9), (-150.9, 253.9)], 0, 3.0, (.60, .58, .53)); R = [(-145.8, 245.2), (-136.4, 250.6), (-142.7, 257.9), (-150.9, 253.9)]; M1, M2 = ((R[0][0] + R[3][0]) / 2, (R[0][1] + R[3][1]) / 2), ((R[1][0] + R[2][0]) / 2, (R[1][1] + R[2][1]) / 2)
h.slope([(*R[0], 2.95), (*R[1], 2.95), (*M2, 6.3), (*M1, 6.3)], OTG); h.slope([(*R[2], 2.95), (*R[3], 2.95), (*M1, 6.3), (*M2, 6.3)], OTG); [(y.poly([(0, 3), (y.L, 3), (y.L / 2, 6.25)], (.60, .58, .53)), y.window(y.L / 2, 3.6, 4.6, .9, 2, 2, HVID, .07, .05)) for y in (F[1], F[3])]; [y.window(x, 1, 2.1, 1.0, 2, 2, HVID, .07, .05) for y in (F[0], F[2]) for x in (2, 4.5, 7)]; slut(h)

# ---- no. 15 in pink timber work and the little brick no. 17
ROSA = (.50, .245, .175); A, Z = (-136.1, 264.5), (-143.5, 273.7); w_ = lambda x: (A[0] + (Z[0] - A[0]) * x / 11.81, A[1] + (Z[1] - A[1]) * x / 11.81)
h, q, L, F = hm('15', A, w_(8.2), 8.3, 2.55, ROSA); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.3, 2.55, 3.8, TAGM, 's', (.42, .38, .34), .12); tom(f, (.08, 1.6, 3.15, 4.65, 6.6, L - .08), (.18, .95, 2.48), SORT, 0, L, .17); rende(f, 2.55)
[rude(f, x, 1.05, 2.2, .95, 2, 3, HVID, SORT) for x in (.9, 2.35, 5.65, 7.4)]; doer(f, 3.9, .18, 2.25, .95, HVID, .05, True); f.box(4.45, 4.75, 1.85, 1.95, HVID, .25, 0); f.label(3.9, 2.36, .2, .14, .05, '15', '#23242c', '#e8e6dc'); [gkvist(h, f, x, 3.35, .95, 1.3) for x in (1.9, 5.6)]; skorst(h, f, 5.9, 4.15, 6.1, 7.6, B(.42, .25, .15), .85); [b.window(x, 1, 2.1, .95, 2, 2, HVID, .07, .05) for x in (1.5, 4, 6.5)]; slut(h)
h, q, L, F = hm('17', w_(8.2), Z, 8.3, 2.55, RBR); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.3, 2.55, 3.6, ROED, 's', (.60, .58, .55), .06); rende(f, 2.55); [rude(f, x, .85, 2.25, .85, 2, 2, HVID, (.20, .09, .06)) for x in (.75, 2.05)]; vifte(f, 3.1, .08, 2.25, .82); gkvist(h, f, 1.75, 3.2, 1.55, 1.55, 2.6, nx=3); f.label(3.1, 2.37, .2, .14, .05, '17', '#23242c', '#e8e6dc'); [b.window(x, 1, 2.1, .9, 2, 2, HVID, .07, .05) for x in (1, 2.7)]; slut(h)

# ---- nos. 19-21: long white house over a black basement, two red doors up a broad stair; no. 23 yellow, no. 25 dark blue with a gable, no. 27 yellow brick
A, Z = (-144.9, 272.7), (-163.1, 297.7); w_ = lambda x: (A[0] + (Z[0] - A[0]) * x / 30.92, A[1] + (Z[1] - A[1]) * x / 30.92); HV19, DRD = (.70, .695, .69), (.24, .035, .030)
h, q, L, F = hm('19-21', w_(0), w_(14.0), 8.8, 3.5, HV19); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.8, 3.5, 3.8, OTG, 's', HV19, .15); [y.rect(0, y.L, 0, 1.15, SORT, .025) for y in F]; f.box(0, L, 3.36, 3.5, HV19, .1, 0)
[rude(f, x, 2.15, 3.15, .85, 2, 3, HVID, (.45, .44, .42)) for x in (2.6, 4.2, 5.8, 10.35, 11.85, 13.25)]; [doer(f, x, 1.3, 3.25, .85, DRD, .05) for x in (7.15, 8.55)]; [f.window(x, .5, .95, .75, 2, 1, (.30, .09, .05), .06, .05) for x in (4.3, 5.9)]; doer(f, 13.2, .05, 1.1, .8, DRD, .05); [gkvist(h, f, x, 4.35, 1.0, 1.25) for x in (2.6, 5.6, 9.9, 12.4)]; [skorst(h, f, x, 4.4, 7.1, 8.2, HV19, .75) for x in (4.7, 11.6)]
f.box(6.5, 9.15, 0, 1.28, (.30, .29, .27), .95, 0); [f.box(6.7, 8.95, 0, 1.28 - .213 * i, (.36, .35, .33), .95 + .2 * i, .9) for i in range(1, 6)]
for x in (6.6, 9.05):
    P_, K_ = f.p(x, 0, .95)[:2], f.p(x, 0, 1.95)[:2]; railing(h, f.p(x, 0, .05)[:2], P_, 1.28, 2.2, HVID, .2); [h.block([(p[0] - .06, p[1] - .06), (p[0] + .06, p[1] - .06), (p[0] + .06, p[1] + .06), (p[0] - .06, p[1] + .06)], z0, z1, HVID) for p, z0, z1 in ((P_, 0, 2.3), (K_, 0, 1.15))]
    for da, c in ((.0, HVID), (.55, HVID)): a_, b_ = f.p(x, 0, .95), f.p(x, 0, 1.95); R = [(a_[0], a_[1], 2.05 - da), (b_[0], b_[1], .98 - da), (b_[0], b_[1], 1.1 - da), (a_[0], a_[1], 2.17 - da)]; h.quad(R, c); h.quad(R[::-1], c)
h.parts.append(Polygon([f.p(x, 0, o)[:2] for x, o in ((6.6, 0), (9.05, 0), (9.05, 1.4), (6.6, 1.4))])); [f.label(x, 2.95, .18, .15, .05, t, '#23242c', '#e8e6dc') for x, t in ((6.5, '19'), (9.2, '21'))]; [b.window(x, 1.6, 2.8, 1.0, 2, 2, HVID, .07, .05) for x in (1.5, 4, 7, 10, 12.5)]; slut(h)
GU23, TMB, TG = (.54, .33, .10), (.055, .035, .025), (.095, .080, .072)
h, q, L, F = hm('23', w_(14.0), w_(19.4), 8.9, 2.85, GU23); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.9, 2.85, 3.9, TG, 's', GU23, .06); f.rect(0, L, 0, .14, SORT, .02); rende(f, 2.85)
[buet(f, x, .95, 2.3, .95, 2, 3, HVID, .12) for x in (1.15, 2.95)]; [f.box(x - .58, x + .58, .84, .95, (.50, .49, .46), .09, 0) for x in (1.15, 2.95)]; vifte(f, 4.55, .2, 2.4, .9); f.rect(.95, 4.15, 2.85, 5.5, (.50, .31, .10), -.12); tom(f, (1.02, 2.55, 4.08), (2.95, 3.7, 5.42), TMB, .95, 4.15, .16); [f.window(x, 3.85, 5.3, 1.1, 2, 3, (.42, .50, .56), .08, .05) for x in (1.8, 3.3)]
[h.quad(Q_, (.07, .05, .04)) for u in (.95, 4.15) for Q_ in ([f.p(u, 2.85, -.1), f.p(u, 5.5, -.1), f.p(u, 6.3, -3.9), f.p(u, 2.85, -.5)], [f.p(u, 2.85, -.5), f.p(u, 6.3, -3.9), f.p(u, 5.5, -.1), f.p(u, 2.85, -.1)])]; h.slope([f.p(.8, 5.45, .12), f.p(4.3, 5.45, .12), f.p(4.3, 6.4, -3.95), f.p(.8, 6.4, -3.95)], TG); f.label(3.9, 1.75, .2, .15, .05, '23', '#23242c', '#e8e6dc'); f.box(3.65, 4.0, 1.25, 1.5, (.12, .12, .13), .12, 0); [b.window(x, 1, 2.1, 1, 2, 2, HVID, .07, .05) for x in (1.3, 3.8)]; slut(h)
BL25 = (.085, .085, .155); h, q, L, F = hm('25', w_(19.4), w_(25.0), 8.9, 2.95, BL25); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.9, 2.95, 3.8, TG, 's', BL25, .06); f.rect(0, L, 0, .2, (.07, .07, .08), .02); g0, g1, gm = .55, 4.25, 2.4
f.poly([(g0, 2.9), (g1, 2.9), (g1, 5.45), (gm, 7.15), (g0, 5.45)], BL25, .02); k = 1.7 / 1.85
for s in (-1, 1):
    u = gm + s * 1.85; v = gm + s * 2.05; Q_ = [f.p(u, 2.9, .02), f.p(u, 5.45, .02), f.p(u, 5.45, -3.6), f.p(u, 2.9, -.3)]; h.quad(Q_, BL25); h.quad(Q_[::-1], BL25); S = [f.p(v, 5.45 - .2 * k + .05, .2), f.p(gm, 7.2, .2), f.p(gm, 7.2, -4.4), f.p(v, 5.45 - .2 * k + .05, -3.6)]; h.slope(S if s > 0 else S[::-1], TG); T = [(v, 5.14), (gm, 7.03), (gm, 7.2), (v, 5.31)]; f.poly(T if s < 0 else T[::-1], HVID, .215)
f.rect(g0, g1, 5.38, 5.48, (.60, .60, .60), .035); [rude(f, x, .95, 2.35, 1.0, 2, 3, HVID, HVID) for x in (1.35, 3.25)]; [rude(f, x, 3.95, 5.0, .85, 2, 2, HVID, (.3, .3, .36)) for x in (1.75, 3.05)]; doer(f, 4.95, .25, 2.45, .85, DRD, .05); f.box(4.45, 5.45, 0, .22, STENC, .4, 0); f.label(4.95, 2.6, .2, .15, .05, '25', '#23242c', '#e8e6dc'); [b.window(x, 1, 2.1, 1, 2, 2, HVID, .07, .05) for x in (1.3, 3.8)]; slut(h)
GUM, RBV = B(.48, .38, .21), (.20, .035, .030); h, q, L, F = hm('27', w_(25.0), w_(30.92), 6.9, 2.75, GUM); f, r, b, l = F; CG = (.66, .58, .42); sadel(h, q, 0, L, 0, 6.9, 2.75, 3.4, TAGM, 's', CG, .2, RBV); r.rect(0, r.L, 0, 2.75, CG, .02); rende(f, 2.75)
[rude(f, x, 1.1, 2.3, .95, 2, 2, RBV, GUM) for x in (1.9, 3.5, 5.05)]; gkv(h, f, 1.0, 3.4, 1.0, 1.25, .12, 2.6, (.42, .43, .44), GRTG, .75, 3.5, 4.55, 2, 1, -.5, RBV, (.42, .43, .44), .1); skorst(h, f, 1.1, 3.45, 5.8, 7.2, B(.42, .25, .15), .8); doer(r, 3.1, .1, 2.15, .9, DRD, .05); r.window(4.0, 3.7, 4.5, .8, 1, 1, RBV, .08, .05); r.box(.9, 1.5, 1.05, 1.4, SORT, .15, 0); r.box(1.95, 2.2, 1.3, 1.65, SORT, .08, 0); r.box(4.3, 4.45, 1.9, 2.15, SORT, .2, 0); [b.window(x, 1, 2.1, 1, 2, 2, HVID, .07, .05) for x in (1.3, 3.8)]; slut(h)
h, q, L, F = hm('27, sidehuset', (-169.5, 295.0), (-174.7, 291.5), 5.6, 2.6, GUM); f, r, b, l = F; sadel(h, q, 0, L, 0, 5.6, 2.6, 2.5, OTG, 's', GUM, .15); doer(f, 1.3, .1, 2.1, .85, DRD, .05); [rude(f, x, 1.1, 2.1, .9, 2, 1, RBV, GUM) for x in (3.0, 4.8)]; lys(h, f, 2.8, 2.6, 2.5, 2.8, .3, .8); rende(f, 2.6); slut(h)
h = ny(N + '27, mur med tagsten'); C = [vp(108.6, 5.9), vp(109.0, 12.6)]; g1_ = h.face(C[0], C[1]); g2_ = h.face(C[1], C[0]); [g.rect(0, g.L, 0, 1.1, (.56, .43, .22), .09) for g in (g1_, g2_)]; [g.box(-.05, g.L + .05, 1.1, 1.22, ROED, .17, -.05) for g in (g1_, g2_)]; [h.face(a, b_).rect(0, .2, 0, 1.1, (.56, .43, .22), 0) for a, b_ in ((C[0], C[1]),)]; h.parts = [LineString(C).buffer(.1)]; slut(h)
[skab('27, affaldsspand %d' % i, (109.9 + .1 * (i % 2), 7.2 + .72 * i, .58, 1.05)) for i in range(6)]

# ---- no. 29: three storeys of red brick, two stairs in shallow projections, hipped tiled roof
RB29 = B(.300, .120, .070); h, q, L, F = hm('29', vp(114.3, 6.75), vp(128.3, 6.6), 10.2, 9.8, RB29); f, r, b, l = F; valm(h, q, 0, L, 0, 10.2, 9.8, 4.0, OTG, .35); sok(F, .16, (.28, .275, .26)); WG = (.66, .66, .64); SB = (.15, .07, .045); rende(f, 9.8); rende(b, 9.8)
def w29(y, x, z, hh, w, n): y.box(x - w / 2 - .06, x + w / 2 + .06, z - .12, z, SB, .07, 0); y.window(x, z, z + hh, w, n, 1, WG, .07, .05)
for a, b_, dx in ((-.05, 3.2, 1.65), (10.75, L + .05, 12.35)):
    K_ = mur(h, q, a, b_, -.5, .3, 0, 9.8, RB29); g = K_[0]; x = dx - a; g.box(x - .68, x + .68, .1, 2.35, (.12, .055, .035), .05, 0); g.rect(x - .5, x + .5, .12, 2.2, (.42, .40, .39), .07); g.rect(x - .42, x + .42, 1.55, 2.05, (.30, .29, .28), .08); g.rect(x - .5, x + .5, 1.42, 1.5, (.12, .055, .035), .09); w29(g, x, 2.75, .5, 1.05, 2); [w29(g, x, z, 1.35, 1.0, 2) for z in (4.75, 7.65)]; g.box(0, g.L, 9.62, 9.8, (.50, .49, .47), .12, 0); g.rect(0, g.L, 0, .16, (.28, .275, .26), .02); h.lid([q(a, -.55), q(b_, -.55), q(b_, .3), q(a, .3)], 9.81, OTG, True)
for x in (5.0, 9.0): [w29(f, x, z, 1.3, 2.0, 4) for z in (1.9, 4.75, 7.65)]; f.window(x, .3, .78, 2.0, 4, 1, WG, .06, .05)
for x in (2.0, 5.2, 8.8, 12.0): [w29(b, x, z, 1.3, 1.5, 3) for z in (1.9, 4.75, 7.65)]
for y in (r, l): [w29(y, x, z, 1.0, .7, 1) for x in (3.2, 5.0) for z in (2.1, 4.95, 7.85)]
r.box(1.0, 2.5, 1.25, 1.55, (.45, .44, .42), .12, 0); skorst(h, f, 7.0, 5.1, 12.6, 14.6, RB29, .9); slut(h)

# ---- no. 33: garden wall, low cream wing, and the tall house between Gammel Toldbod and Stengade (its other street front is Stengade)
GR33 = (.57, .52, .435); KV33 = (.66, .65, .62); W0, W1 = (-181.7, 314.1), (-206.0, 341.45); Lw = math.dist(W0, W1); w_ = lambda x: (W0[0] + (W1[0] - W0[0]) * x / Lw, W0[1] + (W1[1] - W0[1]) * x / Lw)
h, q, L, F = hm('33, havemuren', w_(0), w_(16.2), 5.9, 2.05, GR33); f, r, b, l = F; h.lid([q(0, 0), q(L, 0), q(L, 5.9), q(0, 5.9)], 2.06, (.60, .60, .58), True); [y.box(-.03, y.L + .03, 2.05, 2.15, (.42, .41, .38), .05, -.1) for y in F]; f.rect(0, L, 0, .1, SORT, .02); slut(h)
h, q, L, F = hm('33, sidefløjen', w_(16.2), w_(32.1), 6.0, 2.65, GR33); f, r, b, l = F; h.lid([q(0, 0), q(L, 0), q(L, 6), q(0, 6)], 2.66, (.60, .60, .58), True); [y.box(-.03, y.L + .03, 2.65, 2.76, (.42, .41, .38), .05, -.1) for y in F]; f.rect(0, L, 0, .1, SORT, .02)
def w33(y, x, z0, z1, w, nx=2, nz=1): y.box(x - w / 2 - .13, x + w / 2 + .13, z0 - .13, z1 + .13, KV33, .025, 0); y.window(x, z0, z1, w, nx, nz, HVID, .07, .05)
[rude(f, x, 1.2, 2.1, .9, 2, 1, HVID, GR33) for x in (2.2, 5.3, 7.4, 10.6, 13.7)]; [b.window(x, 1.0, 2.1, 1.1, 2, 1, HVID, .07, .05) for x in (2.5, 6, 9.5, 13)]; slut(h)
h, q, L, F = hm('33, mellembygningen', w_(32.1), w_(Lw), 6.2, 4.25, GR33); f, r, b, l = F; h.lid([q(0, 0), q(L, 0), q(L, 6.2), q(0, 6.2)], 4.26, (.60, .60, .58), True); [y.box(-.03, y.L + .03, 4.25, 4.35, (.42, .41, .38), .05, -.1) for y in F]; f.rect(0, L, 0, .1, SORT, .02); [rude(f, x, .95, 2.1, 1.1, 2, 1, HVID, GR33) for x in (1.2, 3.55)]; f.box(4.45, 4.85, .95, 1.6, (.50, .50, .50), .16, 0); slut(h)
T = [(-223.1, 343.3), (-222.4, 335.8), (-214.6, 337.7), (-206.0, 341.45), (-212.0, 348.1), (-216.9, 344.9)]; h, F = rhx('33-35', T, 0, 8.9, GR33); g, s_, s2, f, n2, n1 = F; M_ = [(-222.75, 339.55), (-215.75, 341.3), (-209.0, 344.78)]; ZR = 13.2
def tag35(A, B_, P, Q_, c): h.slope([(*A, 8.85), (*B_, 8.85), (*Q_, ZR), (*P, ZR)], c)
oud = lambda p, m, k=.3: (p[0] + (p[0] - m[0]) / math.dist(p, m) * k, p[1] + (p[1] - m[1]) / math.dist(p, m) * k)
X0, X1, X2, Y0, Y1, Y2 = oud(T[1], M_[0]), oud(T[2], M_[1]), oud(T[3], M_[2]), oud(T[0], M_[0]), oud(T[5], M_[1]), oud(T[4], M_[2]); tag35(X0, X1, M_[0], M_[1], OTG); tag35(X1, X2, M_[1], M_[2], OTG); tag35(Y1, Y0, M_[1], M_[0], (.085, .060, .050)); tag35(Y2, Y1, M_[2], M_[1], (.085, .060, .050))
for y in (g, f): y.poly([(0, 8.9), (y.L, 8.9), (y.L / 2, ZR - .05)], GR33); [y.box(a, a + .01, 0, .01, GR33, .01, 0) for a in (0,)]
f.rect(0, f.L, 0, .12, SORT, .02); d_ = 1.75; f.box(d_ - .78, d_ + .78, .1, 2.45, KV33, .08, 0); f.rect(d_ - .55, d_ + .55, .1, 2.25, (.22, .21, .20), .09); f.window(d_ - .1, .3, 2.15, .75, 3, 6, HVID, .05, .11); f.label(d_, 2.95, .95, .48, .05, '33', '#a9a395', '#f4f2ec')
[w33(f, x, .7, 2.05, 1.3) for x in (4.45, 7.3)]; [w33(f, x, 3.55, 4.95, 1.2) for x in (d_, 7.3)]; [w33(f, x, 6.5, 8.0, 1.2) for x in (d_, 4.45, 7.3)]; w33(f, 4.45, 9.6, 10.9, 1.1)
m = g.L / 2; w33(g, m, .95, 2.6, 1.7, 3); g.box(m - 1.05, m + 1.05, 3.65, 8.55, KV33, .025, 0); g.window(m, 3.8, 8.4, 1.8, 3, 5, HVID, .08, .05); w33(g, m, 9.0, 10.7, 1.7, 3); g.rect(0, g.L, 0, .15, SORT, .02)
for y, X in ((n1, (1.6, 4.7)), (n2, (1.5, 4.3)), (s_, (2.0, 5.8)), (s2, (2.2, 6.6))):
    y.rect(0, y.L, 0, .15, SORT, .02)
    for x in X: [w33(y, x, a, b_, 1.3, 3) for a, b_ in ((1.0, 2.3), (3.5, 4.9), (5.9, 7.1)) if a > 4.4 or y is not s2]
skorst(h, s2, 1.0, 1.0, 9.2, 12.6, HVID, 1.0); skorst(h, s_, 7.0, 1.2, 9.3, 12.6, HVID, .9); slut(h); h.parts = [Polygon(T).buffer(-1.25)]

# ---- north-east side: no. 6, red corner house by the square, and the red wall with four pairs of black doors
R6 = (.27, .060, .042); SDR = (.030, .030, .032); h, q, L, F = hm('6', (-128.5, 266.9), (-124.0, 260.2), 7.1, 2.95, R6); f, r, b, l = F; sadel(h, q, 0, L, 0, 7.1, 2.95, 3.3, OTG, 's', R6, .12, SDR); rende(f, 2.95)
f.rect(4.05, 6.1, .55, 2.15, SDR, .03); f.window(5.08, .65, 2.08, 1.85, 1, 1, SDR, .07, .05); f.box(4.0, 6.15, .42, .56, (.16, .16, .165), .14, 0); f.rect(5.2, 6.0, .7, 2.04, (.20, .16, .11), .09); f.rect(4.3, 4.72, .72, 1.3, (.52, .42, .22), .09); f.label(4.5, .8, .4, .12, .1, 'TUBORG ØL', '#c9a35a', '#7a2018'); f.rect(6.75, 7.75, .02, 2.15, SDR, .03); f.window(7.25, .85, 2.05, .8, 3, 3, SDR, .05, .05); [f.rect(6.85 + .16 * i, 6.99 + .16 * i, .1, .75, (.06, .06, .062), .05) for i in range(5)]; f.label(7.92, 2.1, .14, .22, .04, '6', '#7c1a10', '#d9b25f')
r.rect(.35, 2.1, .6, 2.15, SDR, .03); r.window(1.22, .7, 2.05, 1.55, 2, 1, SDR, .07, .05); r.label(.65, 2.5, .6, .16, .04, 'Gamle Toldbod', '#1f4fa0', '#f2f2f2'); r.window(3.55, 3.7, 4.9, .9, 1, 1, SDR, .07, .05); [r.rect(a, a + w, z, z + hh, (.66, .62, .58), .015) for a, w, z, hh in ((.3, .25, 2.75, .2), (.45, .2, 2.2, .22), (1.0, .18, 2.62, .25))]; r.window(5.3, .9, 2.0, 1.0, 2, 1, SDR, .07, .05); l.window(3.5, 3.6, 4.8, .9, 1, 1, SDR, .07, .05); skorst(h, f, 2.2, 3.55, 5.9, 6.9, RBR, .55); slut(h)
h, q, L, F = hm('6, garagerne', (-137.8, 279.7), (-128.0, 267.3), 5.0, 2.85, R6); f, r, b, l = F; h.lid([q(0, 0), q(L, 0), q(L, 5), q(0, 5)], 2.5, FELT, True); [f.box(a, a + .2, 2.83, 2.97, ROED, .15, -.25) for a in [.24 * i for i in range(int(L / .24))]]; f.box(0, L, 2.83, 2.9, ROED, .12, -.25)
for a, b_ in ((.5, 2.75), (3.1, 5.45), (6.5, 8.75), (9.3, 11.55)): f.rect(a, b_, .05, 2.05, (.016, .018, .017), .03); [f.box(a + .06 + .14 * i, a + .06 + .14 * i + .11, .07, 2.0, (.022, .025, .023), .05, .03) for i in range(int((b_ - a - .1) / .14))]
slut(h); [busk('6, ukrudt %d' % i, vp(s, -5.5), w, z, LYSG, 17110 + i) for i, (s, w, z) in enumerate(((75.0, .5, .35), (69.9, .5, .4), (68.1, 1.2, 1.0), (66.6, .8, .7)))]

# ---- the long house: brick with blue-grey doors, half-timbered gable, then red render; annex with a flat roof
RD4 = (.31, .066, .044); A, Z = (-149.2, 293.9), (-139.65, 281.7); h, q, L, F = hm('8-10', A, Z, 8.2, 2.9, RBR); f, r, b, l = F; sadel(h, q, 0, L, 0, 8.2, 2.9, 3.8, OTG, 's', RD4, .1); rende(f, 2.9); [y.rect(0, x, 0, 2.9, RD4, .012) for y, x in ((f, 9.9),)]; l.rect(0, l.L, 0, 2.9, RD4, .012); f.rect(0, 9.9, 0, .14, SORT, .02); CGV = (.62, .54, .40)
r.rect(0, r.L, 0, 2.9, RBR, .01); r.poly([(.1, 2.9), (r.L - .1, 2.9), (r.L / 2, 6.6)], CGV, .012); [r.poly([(a, z0), (a + .18, z0), (b_ + .18, z1), (b_, z1)], TMB, .03) for a, b_, z0, z1 in ((1.1, 2.3, 2.95, 3.9), (2.4, 2.4, 2.95, 4.7), (5.6, 5.6, 2.95, 4.7), (6.9, 5.7, 2.95, 3.9))]; r.rect(.2, 8.0, 2.85, 3.0, TMB, .03); r.rect(2.1, 6.1, 4.7, 4.85, TMB, .03); r.window(4.1, 3.3, 4.5, 1.0, 2, 2, HVID, .07, .05)
GRV = (.60, .60, .58); [rude(f, x, .9, 2.15, 1.4, 2, 3, GRV, (.50, .49, .46)) for x in (2.1, 6.75, 8.9 - .0)]; doer(f, 4.9, .05, 2.2, .85, GRV, .05, True)
[rude(f, x, .9, 2.05, 1.15, 1, 1, GRV, (.50, .49, .46)) for x in (11.3, 14.6)]; f.rect(12.5, 13.4, .05, 2.1, (.17, .20, .26), .04); gkv(h, f, .95, 3.0, 1.35, 1.55, .1, 2.6, (.40, .42, .43), GRTG, 1.0, 3.2, 4.45, 2, 3, -.4, HVID, (.40, .42, .43), .1); lys(h, f, 4.4, 2.9, 3.8, 4.1, .45, .9); lys(h, f, 11.0, 2.9, 3.8, 4.1, .55, .9); skorst(h, f, 4.4, 4.2, 6.2, 7.6, (.34, .31, .26), .65); f.box(15.2, 15.32, 0, 2.8, (.66, .66, .65), .1, 0); [b.window(x, 1, 2.1, 1.1, 2, 2, HVID, .07, .05) for x in (2, 5, 8.5, 12)]; slut(h)
h, q, L, F = hm('8, portmuren', Z, (-138.9, 280.7), 1.0, 2.55, RBR); f = F[0]; f.box(0, L, 2.55, 2.7, ROED, .14, -.3); h.lid([q(0, 0), q(L, 0), q(L, 1), q(0, 1)], 2.56, ROED, True); f.rect(.3, 1.05, .05, 2.05, (.17, .20, .26), .04); slut(h)
A, Z = vp(99.0, -8.3), vp(93.25, -8.3); h, q, L, F = hm('10, tilbygningen', A, Z, 5.0, 2.55, RD4); f, r, b, l = F; h.lid([q(-.1, -.15), q(L, -.15), q(L, 5), q(-.1, 5)], 2.62, FELT, True); f.box(-.1, L, 2.5, 2.62, (.14, .145, .15), .15, 0); l.box(0, l.L, 2.55, 2.85, RD4, .0, -.25); l.box(0, l.L, 2.85, 2.97, ROED, .1, -.35); doer(f, 1.75, .08, 2.1, .9, GRV, .05, True); rude(f, 3.3, 1.35, 2.15, .8, 1, 1, GRV, RD4); slut(h)
[skab('10, affaldsspand %d' % i, (s, o, .58, 1.05)) for i, (s, o) in enumerate(((98.0, -7.6), (97.3, -7.5), (95.0, -7.7), (94.3, -7.8)))]
h = ny(N + '10, grønne elskabe'); [h.block(ccw([vp(a, -7.0), vp(b_, -7.0), vp(b_, -6.5), vp(a, -6.5)]), 0, z, (.13, .12, .035)) for a, b_, z in ((95.6, 96.5, .95), (94.3, 95.2, 1.05))]; h.parts = [Polygon([vp(94.3, -7.0), vp(96.5, -7.0), vp(96.5, -6.5), vp(94.3, -6.5)])]; slut(h)

# ---- parking court: two-storey brick house with a mono-pitch roof and a balcony, yellow-brick wall with a red door
R = [(-148.8, 314.4), (-147.9, 302.5), (-131.4, 303.7), (-132.3, 315.7)]; h, F = rhx('12, huset i gården', R, 0, 6.3, RBR); f, r, b, l = F; L = f.L; f.poly([(0, 6.3), (L, 6.3), (L, 7.5)], RBR); b.poly([(0, 6.3), (b.L, 6.3), (0, 7.5)], RBR); r.rect(0, r.L, 6.3, 7.5, RBR); AL_ = (.45, .46, .47)
e_ = [f.p(-.35, 6.28, .5), f.p(L + .5, 7.6, .5), f.p(L + .5, 7.6, -17.0), f.p(-.35, 6.28, -17.0)]; h.slope(e_, FELT); f.poly([(-.35, 6.1), (L + .5, 7.42), (L + .5, 7.6), (-.35, 6.28)], AL_, .51); [y.box(0, y.L, 4.05, 4.22, AL_, .03, 0) for y in (f, r)]; f.rect(0, L, 0, .25, (.10, .10, .11), .02)
[f.window(x, 1.0, 2.2, w, 2, 1, HVID, .07, .05) for x, w in ((2.3, 1.7), (4.9, 1.9), (8.2, 2.4))]; f.window(2.3, 4.55, 5.7, 1.7, 2, 1, HVID, .07, .05); f.window(8.0, 3.25 + .1, 5.9, 2.0, 2, 1, HVID, .08, .05); altan(h, f, 6.7, 9.4, 3.25, .55, AL_); [r.window(x, z, z + 1.1, 1.4, 2, 1, HVID, .07, .05) for x in (3, 7, 11, 14.5) for z in (1.0, 4.6)]; slut(h)
h = ny(N + '12, sort plankeværk'); h.block(ccw([(-147.7, 302.35), (-147.8, 301.0), (-147.65, 301.0), (-147.55, 302.35)]), 0, 1.9, (.045, .048, .055)); h.parts = [LineString([(-147.7, 302.35), (-147.7, 301.0)]).buffer(.07)]; slut(h)
GM12 = B(.44, .36, .21); h = ny(N + '12-14, den gule mur'); C = [vp(134.9, -6.35), vp(120.4, -6.35), vp(109.3, -17.6)]
for a, b_ in zip(C, C[1:]):
    for y in (h.face(a, b_), h.face(b_, a)): y.rect(0, y.L, 0, 2.3, GM12, .12); y.box(-.05, y.L + .05, 2.3, 2.44, ROED, .22, -.02)
O4.ror(h, C[1], .135, 0, 2.3, GM12, 10); O4.ror(h, C[1], .22, 2.3, 2.44, ROED, 10); y = h.face(C[0], C[1]); d_ = 4.0; y.rect(d_ - .55, d_ + .55, .05, 2.05, (.10, .05, .035), .13); [y.box(d_ - .5 + .2 * i, d_ - .5 + .2 * i + .17, .07, 1.98, (.25, .065, .045), .16, .13) for i in range(5)]; h.parts = [LineString(C).buffer(.14)]; slut(h)
h = ny(N + 'parkering forbudt ved gården'); p = vp(121.0, -5.75); O4.ror(h, p, .035, 0, 2.6, (.50, .51, .52), 8); d = mod(p, vp(118, 0)); y = h.face((p[0] + d[1] * .3, p[1] - d[0] * .3), (p[0] - d[1] * .3, p[1] + d[0] * .3))
for Y, s in ((y, 1), (h.face((p[0] - d[1] * .3, p[1] + d[0] * .3), (p[0] + d[1] * .3, p[1] - d[0] * .3)), -1)): Y.poly([(.3 + .32 * math.cos(math.pi * i / 10), 2.35 + .32 * math.sin(math.pi * i / 10)) for i in range(20)], (.52, .03, .03) if s > 0 else (.4, .41, .42), .05); s > 0 and (Y.poly([(.3 + .24 * math.cos(math.pi * i / 10), 2.35 + .24 * math.sin(math.pi * i / 10)) for i in range(20)], (.02, .12, .50), .056), Y.poly([(.11, 2.50), (.15, 2.54), (.49, 2.20), (.45, 2.16)][::-1], (.52, .03, .03), .062))
h.parts = [Point(p).buffer(.05)]; slut(h)

# ---- no. 16: three storeys of yellow-brown brick over a high cellar, projections with loggias, wing along Slotsporten
BG = B(.265, .187, .126); R = [(-205.3, 359.4), (-176.1, 327.1), (-171.4, 336.7), (-189.4, 356.5), (-187.5, 358.2), (-169.0, 357.6), (-169.0, 368.1), (-198.8, 368.6)]; E16 = 11.0
h, F = rhx('16', R, 0, E16, BG); f, e1, b1, _a, b2, e2, n_, k_ = F; BET = (.34, .33, .31); [y.rect(0, y.L, 0, .55, BET, .02) for y in F]; [y.box(-.1, y.L + .1, E16 - .05, E16 + .12, (.13, .085, .055), .3, 0) for y in F]
TG16 = (.085, .075, .070); rk = [(-199.5, 359.5), (-176.0, 333.5)]; h.slope([(-205.6, 359.5, E16 + .1), (-176.2, 326.8, E16 + .1), (*rk[1], 13.0), (*rk[0], 13.0)], TG16); h.slope([(-171.1, 336.8, E16 + .1), (-190.5, 358.0, E16 + .1), (*rk[0], 13.0), (*rk[1], 13.0)], TG16); h.slope([(-176.2, 326.8, E16 + .1), (-171.1, 336.8, E16 + .1), (*rk[1], 13.0), (*rk[1], 13.0)], TG16)
h.slope([(-168.7, 368.5, E16 + .1), (-199.0, 368.9, E16 + .1), (*rk[0], 13.0), (-168.7, 363.0, 13.0)], TG16); h.slope([(-190.5, 357.3, E16 + .1), (-168.7, 357.3, E16 + .1), (-168.7, 363.0, 13.0), (*rk[0], 13.0)], TG16); e2.poly([(0, E16), (e2.L, E16), (e2.L / 2, 12.95)], BG); h.slope([(-199.0, 368.9, E16 + .1), (-205.6, 359.5, E16 + .1), (*rk[0], 13.0), (*rk[0], 13.0)], TG16)
ZS, EAV = (2.6, 5.75, 8.9), (.13, .085, .055); q = lambda x, d: f.p(x, 0, -d)[:2]
def frem(y, x0, x1, kind, d=1.35):                                                        # projection with three storeys: 'v' two windows, 'a' loggia + window
    Q_ = lambda x, o: y.p(x, 0, o)[:2]; P = [Q_(x0, 0), Q_(x0, d), Q_(x1, d), Q_(x1, 0)]; Y = [h.face(a, b_) for a, b_ in zip(P, P[1:])]; w = x1 - x0; g = Y[1]
    for s_ in (Y[0], Y[2]): s_.rect(0, s_.L, 0, E16, BG); s_.rect(0, s_.L, 0, .55, BET, .02)
    h.lid(P if Polygon(P).exterior.is_ccw else P[::-1], E16 + .1, TG16, True); g.box(-.25, g.L + .25, E16 - .05, E16 + .12, EAV, .3, 0); g.rect(0, w, 0, ZS[0] - .1, BG); g.rect(0, w, 0, .55, BET, .02); [g.window(x, .7, 1.35, 1.1, 2, 1, HVID, .07, .05) for x in (1.2, w - 1.4)]
    for i, z in enumerate(ZS):
        zt = ZS[i + 1] if i < 2 else E16
        if kind == 'v': g.rect(0, w, z, zt, BG); [g.window(x, z, z + 1.5, 1.7, 3, 1, HVID, .08, .05) for x in (1.3, w - 1.3)]
        else:
            g.rect(0, .25, z, zt, BG); g.rect(2.35, w, z, zt, BG); g.rect(.25, 2.35, z + 1.55, zt, BG); g.window(3.75, z, z + 1.5, 1.75, 3, 1, HVID, .08, .05); y.rect(x0 + .1, x0 + 2.5, z - .1, z + 1.7, tuple(.8 * v for v in BG[:3]), .01); y.window(x0 + 1.1, z + .0, z + 1.4, 1.1, 2, 1, HVID, .08, .03); R_ = [g.p(.25, z, 0), g.p(2.35, z, 0), g.p(2.35, z, -d + .02), g.p(.25, z, -d + .02)]; h.quad(R_, (.30, .24, .19)); S_s = [g.p(2.35, z + 1.55, 0), g.p(.25, z + 1.55, 0), g.p(.25, z + 1.55, -d + .02), g.p(2.35, z + 1.55, -d + .02)]; h.quad(S_s, (.55, .54, .50)); h.quad([g.p(2.35, z, 0), g.p(2.35, z + 1.55, 0), g.p(2.35, z + 1.55, -d), g.p(2.35, z, -d)], BG); h.quad([g.p(.25, z, -d), g.p(.25, z + 1.55, -d), g.p(.25, z + 1.55, 0), g.p(.25, z, 0)], BG)
            [g.box(.45 + .48 * k, .85 + .48 * k, z, z + .1, (.55, .54, .50), .0, -.12) for k in range(4)]; [g.box(.5 + .22 * k, .62 + .22 * k, z + .08, z + .2, ((.45, .05, .09), (.06, .13, .04))[k % 2], -.01, -.12) for k in range(8) if i < 2]
        g.box(0, w, z - .1, z, (.20, .145, .10), .05, 0)
    h.parts.append(Polygon(P))
XF = lambda s: 178.95 - s
for s0, s1, kd in ((139.0, 144.2, 'v'), (149.0, 154.2, 'a'), (159.6, 165.0, 'a'), (169.5, 174.7, 'a')): frem(f, XF(s1), XF(s0), kd)
for s_ in (146.6, 156.9, 167.2, 177.0): [f.window(XF(s_), a, b_, w, 2, 1, HVID, .08, .05) for a, b_, w in ((.7, 1.45, 1.0), (2.6, 4.15, 1.1), (5.75, 7.3, 1.1), (8.9, 10.4, 1.1))]
x = XF(136.3); f.box(x - .65, x + .65, .2, 3.45, HVID, .03, 0); f.window(x, .9, 2.45, .95, 2, 3, HVID, .07, .05); f.window(x, 2.75, 3.35, .95, 2, 1, HVID, .07, .05); [f.window(x, a, a + 1.4, 1.0, 2, 1, HVID, .08, .05) for a in (4.6, 7.75)]; f.label(x, 2.6, .25, .16, .05, '16', '#f0efe8', '#2a2c30'); f.box(x - .8, x + .8, 0, .2, STENC, .5, 0); x = XF(156.9 + .9)
for y, X in ((k_, (2.4, 5.6, 8.6)), (e1, (3, 7.5)), (b1, (3, 7, 11, 15, 19, 23)), (b2, (3, 7, 11, 15.5))): [y.window(x, z, z + 1.45, 1.5, 3, 1, HVID, .08, .05) for x in X for z in ZS]
ZN = (2.25, 5.05, 7.85); HB = .75                                                          # the front on Slotsporten: bays with a window and a loggia, doors in the recesses; measured west from the east gable
def bay(x0, x1, glas):
    Q_ = lambda x, o: n_.p(x, 0, o)[:2]; P = [Q_(x0, 0), Q_(x0, HB), Q_(x1, HB), Q_(x1, 0)]; Y = [h.face(a, b_) for a, b_ in zip(P, P[1:])]; w = x1 - x0; g = Y[1]; l0, l1 = 3.35, w - .3; D = .72
    for s_ in (Y[0], Y[2]): s_.rect(0, s_.L, 0, E16, BG); s_.rect(0, s_.L, 0, .3, BET, .02)
    h.lid(P if Polygon(P).exterior.is_ccw else P[::-1], E16 + .1, TG16, True); g.box(-.25, g.L + .25, E16 - .05, E16 + .12, EAV, .3, 0); g.rect(0, w, 0, ZN[0], BG); g.rect(0, w, 0, .3, BET, .02); [g.window(x, .55, 1.15, 1.15, 2, 1, HVID, .07, .05) for x in (2.1, w - 1.4)]; g.rect(0, l0, ZN[0], E16, BG); g.rect(l1, w, ZN[0], E16, BG)
    for i, z in enumerate(ZN):
        zt = ZN[i + 1] if i < 2 else E16; g.rect(l0, l1, z + 1.45, zt, BG); g.window(2.1, z, z + 1.4, 1.75, 3, 1, HVID, .08, .05); g.box(1.1, w, z - .1, z, (.20, .145, .10), .06, 0)
        if i in glas: g.window((l0 + l1) / 2, z, z + 1.45, l1 - l0, 4, 1, HVID, .07, .0)
        else:
            G_ = lambda x, zz, o: g.p(x, zz, o); IB = tuple(.8 * v for v in BG[:3]); h.quad([G_(l0, z, -D), G_(l1, z, -D), G_(l1, z + 1.45, -D), G_(l0, z + 1.45, -D)], IB); h.quad([G_(l0, z, 0), G_(l1, z, 0), G_(l1, z, -D), G_(l0, z, -D)], (.33, .31, .28)); h.quad([G_(l1, z + 1.45, 0), G_(l0, z + 1.45, 0), G_(l0, z + 1.45, -D), G_(l1, z + 1.45, -D)], (.58, .565, .52)); h.quad([G_(l1, z, -D), G_(l1, z, 0), G_(l1, z + 1.45, 0), G_(l1, z + 1.45, -D)], IB); h.quad([G_(l0, z, 0), G_(l0, z, -D), G_(l0, z + 1.45, -D), G_(l0, z + 1.45, 0)], IB)
            g.window((l0 + l1) / 2, z, z + 1.35, 1.25, 2, 1, HVID, .08, .04 - D); [g.box(a, a + .62, z, z + .15, (.50, .49, .46), .0, -.18) for a in (l0 + .1, l0 + .82, l0 + 1.54) if a + .62 < l1]
            if i < 2: [g.box(l0 + .12 + .2 * k, l0 + .22 + .2 * k, z + .13, z + .27, ((.06, .13, .04), (.45, .05, .09), (.08, .15, .05))[k % 3], -.02, -.14) for k in range(int((l1 - l0) / .2) - 1)]
    h.parts.append(Polygon(P).buffer(-.2))
bay(.05, 6.0, (1,)); bay(10.2, 16.1, (0,)); bay(19.9, 26.1, (1,))
n_.rect(0, n_.L, 0, .3, BET, .025)
for x, w in ((7.1, 1.05), (17.9, 1.0), (28.2, 1.15)): [n_.window(x, z, z + 1.35, w, 2, 1, HVID, .08, .05) for z in ZN]; n_.box(x - w / 2 - .08, x + w / 2 + .08, ZN[0] - .1, ZN[0], (.20, .145, .10), .06, 0); n_.window(x, .6, 1.2, 1.0, 2, 1, HVID, .07, .05)
n_.rect(8.3, 9.6, .25, 3.55, HVID, .03); n_.window(8.95, .95, 2.45, .95, 2, 3, HVID, .07, .06); n_.window(8.95, 2.75, 3.45, 1.05, 2, 1, HVID, .07, .06); n_.label(8.95, 2.62, .2, .15, .06, '7', '#f0efe8', '#2a2c30'); [n_.window(8.95, z, z + 1.25, 1.0, 2, 1, HVID, .08, .05) for z in (4.95, 7.75)]; n_.box(7.0, 9.9, 0, .25, STENC, 1.1, 0); [railing(h, n_.p(a, 0, o0)[:2], n_.p(b_, 0, o1)[:2], .25, 1.15, (.03, .05, .13), .9) for a, o0, b_, o1 in ((6.9, 1.1, 8.2, 1.1), (6.9, .8, 6.9, 1.1))]
for x in (6.2, 16.3, 29.6): O4.ror(h, n_.p(x, 0, .1)[:2], .055, 0, E16, (.42, .44, .46), 7)
[skorst(h, f, x, 5.0, 12.7, 14.3, BG, .9) for x in (10, 31)]; slut(h)
# ---- lanterns, signs, concrete blocks, hedge at the corner garden, areas
def LY(h, p, z):                                                                          # old town lantern: tapering glass under a dark cap
    R = lambda r: [(p[0] + r * math.cos(i * math.pi / 3), p[1] + r * math.sin(i * math.pi / 3)) for i in range(6)]; SL = (.022, .024, .026); h.block(R(.05), 0, z, SL); h.block(R(.10), z, z + .05, SL); h.parts.append(Point(p).buffer(.12)); A, C = R(.12), R(.21); D = R(.25)
    for i in range(6): j = (i + 1) % 6; h.quad([(*A[i], z + .05), (*A[j], z + .05), (*C[j], z + .47), (*C[i], z + .47)], (.66, .64, .56)); h.quad([(*D[i], z + .47), (*D[j], z + .47), (*p, z + .68), (*p, z + .68)], SL)
    h.lid(D[::-1], z + .47, SL, True); h.block(R(.03), z + .66, z + .78, SL)
for i, (s, o) in enumerate(((50.9, .95), (98.2, 2.1), (147.5, 4.6), (20.5, 4.2), (190.0, -6.4))): h = ny(N + 'lygten %d' % i); LY(h, vp(s, o), 3.6); O4.ror(h, vp(s, o), .09, 0, .9, BL_, 8); slut(h)
h = ny(N + 'skiltet ensrettet'); p = vp(48.9, .75); O4.ror(h, p, .035, 0, 2.9, (.50, .51, .52), 8); a, b_ = vp(48.9, .65), vp(50.2, .65)
for y in (h.face(a, b_), h.face(b_, a)): y.rect(0, 1.3, 1.02, 1.42, (.02, .16, .55), .03); y.rect(0, 1.3, .58, .98, (.02, .05, .42), .03); y.label(.6, 1.22, .95, .26, .045, 'Ensrettet', '#0e3fa8', '#f4f4f4'); y.label(.75, .78, .85, .24, .045, 'undtaget', '#0a1f8c', '#f4f4f4')
h.parts = [LineString([a, b_]).buffer(.05)]; slut(h)
[kube('betonklods %d' % i, vp(s, o), .5, .72, (.42, .40, .365)) for i, (s, o) in enumerate(((16.5, 4.3), (21.5, 3.9), (41.0, -4.6), (36.0, -5.0), (31.0, -5.2)))]
hek('33, hækken mod hjørnet', 177.0, 191.5, 5.7, 1.55, 1.1, HK1, 332); [busk('33, buskads %d' % i, vp(s, o), w, z, c, 17120 + i) for i, (s, o, w, z, c) in enumerate(((178.2, 8.6, 3.2, 2.9, HK3), (181.5, 8.9, 3.4, 3.3, HK1), (184.8, 8.4, 3.0, 2.8, HK2)))]; [busk('33, buskads %d' % (4 + i), p, w, z, c, 17126 + i) for i, (p, w, z, c) in enumerate((((-221.4, 357.0), 2.4, 2.3, HK3), ((-221.6, 350.3), 3.0, 2.8, HK1)))]
[busk('16, busk %d' % i, p, w, z, c, 17130 + i) for i, (p, w, z, c) in enumerate((((-207.0, 366.3), 2.0, 1.4, LYSG), ((-204.6, 368.6), 2.4, 1.9, HK3), ((-202.4, 370.2), 2.0, 1.3, HK1), ((-208.0, 363.6), 1.9, 1.2, HK1), ((-204.6, 364.6), 2.2, 2.2, HK3)))]; baenk('16, bænken', (-209.3, 366.4), (-.72, .69), 2.6, (.085, .095, .075)); busk('16, busk ved døren', vp(139.6, -7.4), 1.3, .8, LYSG, 17140)
h = ny(N + 'blind vej'); p = (-206.5, 372.0); O4.ror(h, p, .035, 0, 3.0, (.50, .51, .52), 8); y = h.face((p[0] - .3, p[1] - .06), (p[0] + .3, p[1] - .06)); y.rect(0, .6, 2.3, 2.9, (.02, .12, .50), .0); y.rect(.25, .35, 2.38, 2.72, (.70, .70, .68), .006); y.rect(.15, .45, 2.66, 2.78, (.50, .03, .03), .008); h.parts = [Point(p).buffer(.05)]; slut(h)
CP = ((0, 0), (13.3, 0), (35.8, -1.6), (48.0, -2.0), (106.3, -1.3), (110.5, -.9), (185.4, -.3), (210, 0))
def cen(s): i = next(i for i in range(len(CP) - 1) if s <= CP[i + 1][0]); (a, u), (b_, w) = CP[i:i + 2]; return u + (w - u) * (s - a) / (b_ - a)      # where the carriageway's centre line runs now
def langs(a, b_, d): return [vp(s, cen(s) + d) for s in [a] + [v for v in (35.8, 48.0, 49.5, 75, 106.3, 110.5, 130, 150, 185.4) if a + .5 < v < b_ - .5] + [b_]]
NYTRAE = [(-200.3, 372.4, .7)]; ART = [(-200.3, 372.4, 0, 0)]; TREES = {}; SKILTE = []; KLASSE = {381792061: 17}
CARS = [_bil(430 + i, s, o, 0, 1) for i, (s, o) in enumerate(((89.5, 1.75), (95.0, 1.75), (101.0, 1.7), (118.0, 3.1), (124.5, 3.1), (132.5, 3.1), (140.0, 3.1), (152.0, 3.1), (158.5, 3.1), (171.5, 3.1)))] + [_bil(440 + i, *p, 1, 0) for i, p in enumerate(((103.2, -12.2), (106.2, -12.8)))]
EGNE = Polygon([vp(s, 5.9) for s in range(4, 196, 8)] + [vp(s, -18) for s in range(192, 2, -8)]).buffer(0)
STRIBER = [(5, langs(112, 184, 3.25), 2.2), (5, langs(86.5, 104.5, 3.1), 1.9), (3, langs(37, 86.3, 2.35), .15), (3, langs(104.7, 111.8, 2.35), .15), (3, langs(112, 184, 4.4), .15), (3, langs(86.5, 104.5, 4.1), .15), (3, langs(50, 184, -2.35), .15)]
OSM = (615808229, 615807736, 615804724, 615807477, 615804837, 615806845, 615807630, 615807455, 615807748, 615804658); CLEAR = [Polygon(G._way(i)).buffer(.1) for i in OSM]
LAWNS = [Polygon([(-215.5, 351.5), (-224.3, 344.5), (-225.6, 352.5), (-225.8, 362.5), (-221.5, 360.0)]), Polygon([(-168, 338), (-150, 320), (-148, 356), (-186, 356.5)]), Polygon([(-146, 251), (-131, 254), (-140, 262), (-168, 288), (-185, 280)])]
PAVED = [(Polygon([vp(s, -3.6) for s in (36, 48, 75, 99, 120, 150, 182)] + [vp(s, -7.0) for s in (182, 150, 120, 99, 75, 48, 36)]), (128, 121, 110)), (Polygon([vp(99.3, -6.5), vp(120.3, -6.5), vp(109.3, -17.6), vp(99.3, -11.3)]), (118, 108, 96)), (Polygon([vp(s, 1) for s in (36, 50, 75, 110, 130, 176)] + [vp(s, o) for s, o in ((176, 6), (130, 6.6), (110, 6.6), (75, 4.4), (50, 1.8), (36, 4))]), (116, 114, 110)), (Polygon([(-184, 367.8), (-206, 359.6), (-214, 362), (-208, 372.5), (-184, 372.0)]), (128, 121, 110))]
O4.HOUSES += S3[k0:]; del S3[k0:]
HOUSES = O4.HOUSES[K0:]; del O4.HOUSES[K0:]
ryk_ind(HOUSES, -4.95, -3.75, ((52, 94),), -1); ryk_ind(HOUSES, 4.5, 5.6, ((130, 174),), 1)
for h in HOUSES:
    if h.name.endswith(('33, buskads 4', '33, buskads 5')): h.parts = [p.buffer(-.9) for p in h.parts]        # the leaves hang over the corner, the pavement beside Stengade stays free
