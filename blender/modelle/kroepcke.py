# Kröpcke-Uhr (1885, Nachbau 1977): Gusseisen; Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -.7
def zifferblatt(B, p, n, r):       # leuchtendes Blatt mit römischen Ziffern und Minutenpunkten; Zeiger wie Bau.uhr
    n = np.array(n, float); w = np.array([0, 0, 1.]); u = np.cross(n, w); p = np.array(p, float); k = 40; K = lambda a, q, h=0.: tuple(p + n * h + (u * math.sin(a) + w * math.cos(a)) * q)
    B.net.face([B.T(K(2 * pi * i / k, r, .05)) for i in range(k)], 'clock', None, 1.)
    for i in range(k):
        a, b = 2 * pi * i / k, 2 * pi * (i + 1) / k
        for (q0, h0), (q1, h1) in (((r, .05), (r, .1)), ((r, .1), (r * 1.1, .1)), ((r * 1.1, .1), (r * 1.1, -.05))): B.net.face([B.T(q) for q in (K(a, q0, h0), K(b, q0, h0), K(b, q1, h1), K(a, q1, h1))], 'gold')
    G = {'I': (.055, [((0, 0), (0, 1))]), 'V': (.125, [((-.05, 1), (0, 0)), ((.05, 1), (0, 0))]), 'X': (.13, [((-.05, 1), (.05, 0)), ((.05, 1), (-.05, 0))])}
    for i, s in enumerate(('XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI')):
        a = i * pi / 6; d, t = u * math.sin(a) + w * math.cos(a), u * math.cos(a) - w * math.sin(a); L = lambda x, y: p + n * .062 + (d * (.64 + .24 * y) + t * x) * r; x = -sum(G[c][0] for c in s) / 2
        for c in s:
            b, S = G[c]; m = x + b / 2; x += b
            for A, C in S: A, C = L(m + A[0], A[1]), L(m + C[0], C[1]); v = (C - A) / np.linalg.norm(C - A); q = np.cross(n, v) * .017 * r; B.net.face([B.T(z) for z in (A - q, A + q, C + q, C - q)], 'dark')
        for y in (0, 1): A, C = L(-.09 * len(s) ** .5 * .8, y), L(.09 * len(s) ** .5 * .8, y); B.net.face([B.T(z) for z in (A - d * .008 * r, C - d * .008 * r, C + d * .008 * r, A + d * .008 * r)], 'dark')
    c = B.T(p + n * .13); B.uhren += [(q, c, B.V(u * r * l), B.V(w * r * l), 0) for q, l in (('h', .55), ('m', .86))]
def bau(B):
    D, G = 'gus', 'gold'
    def ring(r, z, h, mat=D, a=0.): B.kasten(-r, -r, z, 2 * r, 2 * r, h, mat)
    def prof(P, mat=D):      # quadratisches Profil aus (z, Halbmaß)
        for (z, r), (w, q) in zip(P, P[1:]):
            A = [(-r, r, z), (r, r, z), (r, -r, z), (-r, -r, z)]; C = [(-q, q, w), (q, q, w), (q, -q, w), (-q, -q, w)]
            for i in range(4): B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], mat)
    ring(1.75, 0, .32, 'st'); ring(1.6, .32, .06, 'dh')
    # offener Fuß mit vier Volutenstützen
    prof([(.38, 1.32), (.5, 1.32), (.55, 1.24), (.62, 1.24)]); B.f([(-1.24, 1.24, .62), (1.24, 1.24, .62), (1.24, -1.24, .62), (-1.24, -1.24, .62)], D)
    def klotz(cx, cy, P, mat=D):
        for (z, q), (z2, q2) in zip(P, P[1:]):
            A, C = [[(cx - e, cy + e, h), (cx + e, cy + e, h), (cx + e, cy - e, h), (cx - e, cy - e, h)] for h, e in ((z, q), (z2, q2))]; [B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], mat) for i in range(4)]
    for x in (-1, 1):       # vier gestufte Füße
        for y in (-1, 1): klotz(x * .92, y * .92, [(.6, .32), (.7, .32), (.74, .27), (.79, .27), (.82, .22), (.95, .2), (.98, .25), (1.05, .25), (1.08, .21), (1.18, .24), (1.24, .31), (1.35, .33)]); klotz(x * .92, y * .92, [(.985, .24), (.985, .262), (1.045, .262), (1.045, .24)], G)
    B.dreh(0, 0, [(.61, .3), (.9, .2), (1.36, .34)], D, 8)
    prof([(1.33, 1.1), (1.4, 1.32), (1.5, 1.36), (1.55, 1.3), (1.66, 1.12), (1.8, 1.02), (1.86, 1.02), (1.92, .96)]); ring(1.3, 1.34, .1); ring(1.02, 1.8, .3); ring(1., 4.58, .2); ring(1.05, 4.72, 1.16); ring(1.02, 6.2, .24); ring(.31, 7.1, .1); [B.leiste([(-1.36, 1.36, 1.47), (1.36, 1.36, 1.47), (1.36, -1.36, 1.47), (-1.36, -1.36, 1.47)], .05, .03, G, None, True)]
    # Schrein: vier Eckpfeiler, verglaste Seiten mit leuchtenden Tafeln
    a, z0, z1 = .92, 1.92, 4.75; N = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for x in (-1, 1):
        for y in (-1, 1): B.kasten(x * a - .15 if x < 0 else a - .15, y * a - .15 if y < 0 else a - .15, z0, .3, .3, z1 - z0, D)
    # Glasschrein: innen eine leuchtende Säule aus fünf Würfeln mit Bildtafeln
    farb = [['lge', 'lgr', 'lcy', 'ltr', 'lpi'], ['lbl', 'lpi', 'ltr', 'lgr', 'lbl']]; wort = [['ZUKUNFT', 'KULTUR', 'PERLEN', 'THEATER', 'HANNOVER'], ['2010', '2005', '2000', '2003', '750 JAHRE']]; ring(.42, 2.08, .1); ring(.42, 4.5, .1)
    kr = lambda x, y, q: sg.Point(x, y).buffer(q, 6); auge = kr(0, -.08, .17).intersection(kr(0, .08, .17)); st_ = so.unary_union([sg.LineString([(0, 0), (.11 * math.cos(a), .11 * math.sin(a))]).buffer(.008, 1) for a in np.linspace(0, 2 * pi, 13)[:-1]])
    bild = [[sg.Polygon([(-.24, .09), (.24, .13), (.24, -.05), (-.24, -.07)]).difference(so.unary_union([sg.box(-.2 + i * .09, -.03, -.15 + i * .09, .06) for i in range(5)])), auge.difference(kr(0, 0, .055)).union(kr(0, 0, .025)), sg.Polygon([(-.26, .13), (-.08, .13), (-.2, -.02), (-.26, -.1)]).union(sg.Polygon([(.26, .13), (.08, .13), (.2, -.02), (.26, -.1)])), so.unary_union([sg.box(-.24, -.1, .24, -.05), sg.box(-.17, -.1, -.09, .05), sg.Polygon([(-.05, -.1), (.05, -.1), (.05, .06), (0, .13), (-.05, .06)]), sg.box(.1, -.1, .2, .01)])], [st_, sg.box(-.2, -.1, .2, .12).difference(sg.box(-.185, -.085, .185, .105)).union(kr(-.08, .04, .03)).union(sg.Polygon([(-.11, -.07), (-.05, -.07), (-.06, .01), (-.1, .01)])).union(sg.box(.03, -.03, .13, .03)), kr(0, .02, .1).difference(kr(0, .02, .075)).union(kr(-.035, .04, .014)).union(kr(.035, .04, .014)).union(sg.box(-.04, -.03, .04, -.015)), so.unary_union([kr(x, .03, .05) for x in (-.13, 0, .13)] + [sg.box(x - .06, -.1, x + .06, -.03) for x in (-.13, 0, .13)])]]; bild[0].insert(0, st_); bild[1].append(so.unary_union([kr(x, 0, .1).difference(kr(x, 0, .085)) for x in (-.09, 0, .09)]))
    for i, (nx, ny) in enumerate(N):
        n = np.array([nx, ny, 0.]); u = np.array([ny, -nx, 0.]); P = lambda s, z, e=0.: tuple(n * (a + .1 + e) + u * s + [0, 0, z]); f = lambda s0, s1, za, zb, e, m, l=0.: (B.f([P(s0, za, e), P(s1, za, e), P(s1, zb, e), P(s0, zb, e)], m, l), B.f([P(s0, zb, e), P(s1, zb, e), P(s1, za, e), P(s0, za, e)], m, l))
        for k in range(5): z = 2.2 + k * .465; q = lambda s, h, e=0.: tuple(n * (.34 + e) + u * s + [0, 0, h]); B.f([q(-.34, z), q(.34, z), q(.34, z + .42), q(-.34, z + .42)], farb[i % 2][k], 1.); B.f([q(-.3, z - .05), q(.3, z - .05), q(.3, z, -.04), q(-.3, z, -.04)], 'dark'); B.schrift(q(0, z + .335), n, .05, wort[i % 2][k], 'dark', 0., 'sans', .008); B.platte(q(0, z + .16, .008), u, (0, 0, 1), bild[i % 2][k], 'dark', 0., n)
        for s0, s1 in ((-.84, -.6), (.6, .84)): f(s0, s1, 1.95, 4.75, -.02, D); B.f([P(s0 if s0 > 0 else s1, 1.95, -.02), P(s0 if s0 > 0 else s1, 1.95, -.2), P(s0 if s0 > 0 else s1, 4.75, -.2), P(s0 if s0 > 0 else s1, 4.75, -.02)], D)
        B.leiste([P(-.64, 2.1, .03), P(.64, 2.1, .03), P(.64, 4.42, .03), P(.5, 4.6, .03), P(-.5, 4.6, .03), P(-.64, 4.42, .03)], .13, .06, D, n, True); B.leiste([P(-.57, 2.17, .05), P(.57, 2.17, .05), P(.57, 4.4, .05), P(.46, 4.54, .05), P(-.46, 4.54, .05), P(-.57, 4.4, .05)], .03, .03, G, n, True)
        for s in (-.82, .82):      # Rosetten und Sterne auf den Pfeilern
            for k, z in enumerate(np.linspace(2.2, 4.5, 7)):
                w = [P(s + (.055 if j % 2 else .022) * math.sin(j * pi / 5), z + (.055 if j % 2 else .022) * math.cos(j * pi / 5), .07) for j in range(10)] if k % 2 else [P(s + .05 * math.sin(j * pi / 5), z + .06 * math.cos(j * pi / 5), .07) for j in range(10)]; B.net.face([B.T(q) for q in w], G if k % 2 else D); B.net.face([B.T(q) for q in w[::-1]], G if k % 2 else D)
            B.leiste([P(s - .1, 2.05, .055), P(s + .1, 2.05, .055), P(s + .1, 4.62, .055), P(s - .1, 4.62, .055)], .025, .02, D, n, True)
        # Uhrenkranz mit Bogen
        zc = 5.3; B.f([P(-.95, 4.75, .06), P(.95, 4.75, .06), P(.95, 5.86, .06), P(-.95, 5.86, .06)], D); B.f([P(-.95, 5.86, .06), P(.95, 5.86, .06), P(.95, 4.75, .06), P(-.95, 4.75, .06)], D)
        for r, h, w, m in ((.575, .1, .15, D), (.69, .16, .1, D), (.505, .12, .03, G)): B.leiste([P(r * math.cos(t), zc + r * math.sin(t), .06) for t in np.linspace(0, 2 * pi, 37)[:-1]], w, h, m, n, True)
        zifferblatt(B, P(0, zc, .06), n, .48)
        for s in (-.8, .8): B.leiste([P(s + .09 * math.cos(t), 4.93 + .09 * math.sin(t), .07) for t in np.linspace(0, 2 * pi, 13)[:-1]], .04, .05, G, n, True)
        B.leiste([P(s, z, .1) for s, z in ((-1.12, 5.9), (-.8, 5.9))] + [P(.8 * math.cos(t), 5.5 + .8 * math.sin(t), .1) for t in np.linspace(pi - .52, .52, 15)] + [P(.8, 5.9, .1), P(1.12, 5.9, .1)], .12, .2, D, n)
    prof([(4.75, .98), (4.8, 1.08), (4.86, 1.08), (4.9, 1.)]); prof([(5.84, 1.), (5.9, 1.16), (5.99, 1.2), (6.03, 1.05), (6.3, .92), (6.36, .98), (6.42, .98)])
    # Rippenhaube, Weltkugel, Windrose
    P = [(6.42, .94), (6.62, .98), (6.82, .92), (7., .74), (7.12, .5), (7.18, .3)]; prof(P)
    for i, (nx, ny) in enumerate(N): [B.leiste([(nx * r + ny * s * r, ny * r - nx * s * r, z) for z, r in P], .045, .035, D, (nx, ny, .6)) for s in np.linspace(-1, 1, 12)]
    B.dreh(0, 0, [(7.15, .3), (7.25, .12), (7.38, .1), (7.42, .2), (7.47, .1)], D, 12); B.dreh(0, 0, [(7.45 + .23 * (1 - math.cos(t)), .02 + .23 * math.sin(t)) for t in np.linspace(0, pi, 11)], D); B.leiste([(.25 * math.cos(t), .25 * math.sin(t), 7.68) for t in np.linspace(0, 2 * pi, 25)], .04, .03, G); B.stab((0, 0, 7.9), (0, 0, 8.9), .025, D, 8); B.dreh(0, 0, [(7.9, .04), (8., .09), (8.08, .03)], G)
    for k in range(8): w = k * pi / 4; B.leiste([(.02, 0, 8.32), (.2 * math.cos(w), 0, 8.32 + .2 * math.sin(w))], .05 if k % 2 == 0 else .03, .03, G if k % 2 == 0 else D, (0, 1, 0)); B.leiste([(.02, .0, 8.32), (.2 * math.cos(w), 0, 8.32 + .2 * math.sin(w))], .05 if k % 2 == 0 else .03, .03, G if k % 2 == 0 else D, (0, -1, 0))
    B.dreh(0, 0, [(8.85, .03), (8.95, .055), (9.25, .005)], G)
