# Kröpcke-Uhr (1885, Nachbau 1977): Gusseisen, dunkelgrün; Gold nur an Sternen und Kleeblatt. Nach Fotos (Wikimedia Commons): Hannover_Kröpcke-Uhr_545-dh, 20230320_Kröpcke-Uhr, 2021-12-16_Kröpcke_weihnachtlich (Nacht), Kroepcke_square_Hanover_Germany_a (Leuchtsäule)
from modell import *
BLICK = -1.15
def zifferblatt(B, p, n, r):       # leuchtendes Blatt mit römischen Ziffern und Minutenpunkten; Zeiger wie Bau.uhr
    n = np.array(n, float); w = np.array([0, 0, 1.]); u = np.cross(n, w); p = np.array(p, float); k = 40; K = lambda a, q, h=0.: tuple(p + n * h + (u * math.sin(a) + w * math.cos(a)) * q)
    B.net.face([B.T(K(2 * pi * i / k, r, .05)) for i in range(k)], 'clock', None, 1.)
    for i in range(k):
        a, b = 2 * pi * i / k, 2 * pi * (i + 1) / k
        for (q0, h0), (q1, h1) in (((r, .05), (r, .1)), ((r, .1), (r * 1.1, .1)), ((r * 1.1, .1), (r * 1.1, -.05))): B.net.face([B.T(q) for q in (K(a, q0, h0), K(b, q0, h0), K(b, q1, h1), K(a, q1, h1))], 'gus')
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
    def ring(r, z, h, mat=D): B.kasten(-r, -r, z, 2 * r, 2 * r, h, mat, None, mat)
    def klotz(cx, cy, P, mat=D):      # quadratisches Profil aus (z, Halbmaß)
        for (z, q), (z2, q2) in zip(P, P[1:]):
            A, C = [[(cx - e, cy + e, h), (cx + e, cy + e, h), (cx + e, cy - e, h), (cx - e, cy - e, h)] for h, e in ((z, q), (z2, q2))]; [B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], mat) for i in range(4)]
    prof = lambda P, mat=D: klotz(0, 0, P, mat); deck = lambda r, z, mat=D: B.f([(-r, r, z), (r, r, z), (r, -r, z), (-r, -r, z)], mat); kugel = lambda x, y, z, r, mat=D, h=1., n=9: B.dreh(x, y, [(z - r * h * math.cos(t), max(.004, r * math.sin(t))) for t in np.linspace(0, pi, 7)], mat, n)
    # Steinplatte, Sockelprofil, vier gestufte Füße, ausladende Tischplatte
    B.kasten(-1.98, -1.98, 0, 3.96, 3.96, .3, 'dq'); prof([(.3, 1.62), (.35, 1.63), (.38, 1.6), (.43, 1.5), (.48, 1.47), (.54, 1.44), (.57, 1.38), (.62, 1.36)]); deck(1.36, .62)
    for x in (-1, 1):
        for y in (-1, 1):
            klotz(x * 1., y * 1., [(.61, .36), (.67, .36), (.7, .3), (.745, .325), (.77, .27), (.8, .27), (.835, .34), (.875, .34), (.9, .27), (.94, .25), (.975, .32), (1.01, .335), (1.04, .27), (1.07, .27), (1.105, .34), (1.145, .34), (1.17, .28), (1.21, .3), (1.25, .35), (1.31, .37), (1.38, .37)])
            for s, t in ((x, 0), (0, y)):       # senkrechter Steg in der Mitte jeder Fußseite
                B.kasten(x - .03 + s * .29, y - .03 + t * .29, .7, .06, .06, .62, D)
    deck(1.42, 1.37); prof([(1.37, 1.42), (1.4, 1.55), (1.43, 1.6), (1.47, 1.6), (1.49, 1.56), (1.53, 1.47), (1.6, 1.35), (1.69, 1.25), (1.77, 1.21), (1.8, 1.21), (1.82, 1.16), (1.88, 1.14), (1.92, 1.12)]); deck(1.12, 1.92)
    # Schrein: vier Eckpfeiler, offene Seiten mit profiliertem Rahmen; innen die Leuchtsäule (Stand der Aufnahme von 2013)
    a, z1 = .92, 4.78; N = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for x in (-1, 1):
        for y in (-1, 1): B.kasten(x * a - .15, y * a - .15, 1.9, .3, .3, z1 - 1.9, D); B.stab((x * 1.075, y * 1.075, 2.02), (x * 1.075, y * 1.075, 4.72), .035, D, 8); [kugel(x * 1.085, y * 1.085, z, .05) for z in np.linspace(2.25, 4.6, 9)]; klotz(x * a, y * a, [(1.9, .21), (1.98, .21), (2.02, .17), (2.06, .16)])
    farb = [['lge', 'lgr', 'lcy', 'ltr', 'lpi'], ['lbl', 'lpi', 'ltr', 'lgr', 'lbl']]; wort = [['ZUKUNFT', 'KULTUR', 'PERLEN', 'THEATER', 'HANNOVER'], ['2010', '2005', '2000', '2003', '750 JAHRE']]; ring(.42, 2.08, .1); ring(.42, 4.5, .1)
    kr = lambda x, y, q: sg.Point(x, y).buffer(q, 6); auge = kr(0, -.08, .17).intersection(kr(0, .08, .17)); st_ = so.unary_union([sg.LineString([(0, 0), (.11 * math.cos(a), .11 * math.sin(a))]).buffer(.008, 1) for a in np.linspace(0, 2 * pi, 13)[:-1]])
    bild = [[sg.Polygon([(-.24, .09), (.24, .13), (.24, -.05), (-.24, -.07)]).difference(so.unary_union([sg.box(-.2 + i * .09, -.03, -.15 + i * .09, .06) for i in range(5)])), auge.difference(kr(0, 0, .055)).union(kr(0, 0, .025)), sg.Polygon([(-.26, .13), (-.08, .13), (-.2, -.02), (-.26, -.1)]).union(sg.Polygon([(.26, .13), (.08, .13), (.2, -.02), (.26, -.1)])), so.unary_union([sg.box(-.24, -.1, .24, -.05), sg.box(-.17, -.1, -.09, .05), sg.Polygon([(-.05, -.1), (.05, -.1), (.05, .06), (0, .13), (-.05, .06)]), sg.box(.1, -.1, .2, .01)])], [st_, sg.box(-.2, -.1, .2, .12).difference(sg.box(-.185, -.085, .185, .105)).union(kr(-.08, .04, .03)).union(sg.Polygon([(-.11, -.07), (-.05, -.07), (-.06, .01), (-.1, .01)])).union(sg.box(.03, -.03, .13, .03)), kr(0, .02, .1).difference(kr(0, .02, .075)).union(kr(-.035, .04, .014)).union(kr(.035, .04, .014)).union(sg.box(-.04, -.03, .04, -.015)), so.unary_union([kr(x, .03, .05) for x in (-.13, 0, .13)] + [sg.box(x - .06, -.1, x + .06, -.03) for x in (-.13, 0, .13)])]]; bild[0].insert(0, st_); bild[1].append(so.unary_union([kr(x, 0, .1).difference(kr(x, 0, .085)) for x in (-.09, 0, .09)]))
    def band(q0, q1): m = len(q0); V = [*q0, *q1]; B.net.grid([tuple(B.T(p)) for p in V], [[j, j + 1, m + j + 1, m + j] for j in range(m - 1)], D, [(p[0] + p[1], p[2]) for p in V], 0, True)       # Profilstreifen, längs weich schattiert
    def stern(p, u, w, r):       # fünfzackiger Stern, leicht erhaben
        p = np.array(p, float); n = np.cross(u, w); K = [p + (u * math.sin(j * pi / 5) + w * math.cos(j * pi / 5)) * (r if j % 2 == 0 else r * .42) for j in range(10)]; [B.net.face([B.T(q) for q in (K[j], K[(j + 1) % 10], p + n * SI * r * .35)], G) for j in range(10)]
    for i, (nx, ny) in enumerate(N):
        n = np.array([nx, ny, 0.]); u = np.array([ny, -nx, 0.]); w_ = np.array([0, 0, 1.]); SI = 1 if np.cross(u, w_) @ n > 0 else -1; P = lambda s, z, e=0.: tuple(n * (a + .1 + e) + u * s + [0, 0, z])
        for k in range(5): z = 2.2 + k * .465; q = lambda s, h, e=0.: tuple(n * (.34 + e) + u * s + [0, 0, h]); B.f([q(-.34, z), q(.34, z), q(.34, z + .42), q(-.34, z + .42)], farb[i % 2][k], 1.); B.f([q(-.3, z - .05), q(.3, z - .05), q(.3, z, -.04), q(-.3, z, -.04)], 'dark'); B.schrift(q(0, z + .335), n, .05, wort[i % 2][k], 'dark', 0., 'sans', .008); B.platte(q(0, z + .16, .008), u, (0, 0, 1), bild[i % 2][k], 'dark', 0., n)
        for s0, s1 in ((-.84, -.6), (.6, .84)): B.prisma([tuple(P(v, 0, e)[:2]) for v, e in ((s0, -.02), (s1, -.02), (s1, -.3), (s0, -.3))], 1.93, z1, D)
        B.prisma([tuple(P(v, 0, e)[:2]) for v, e in ((-.62, -.03), (.62, -.03), (.62, -.29), (-.62, -.29))], 1.93, 2.1, D); B.prisma([tuple(P(v, 0, e)[:2]) for v, e in ((-.62, -.03), (.62, -.03), (.62, -.29), (-.62, -.29))], 4.56, z1, D, None, D)
        R = lambda d, e: [P(s, z, e) for s, z in ((-.66 + d, 2.08 + d), (.66 - d, 2.08 + d), (.66 - d, 4.5 - d), (.5 - d, 4.5 - d), (.44 - d, 4.6 - d), (-.44 + d, 4.6 - d), (-.5 + d, 4.5 - d), (-.66 + d, 4.5 - d))]       # Rahmen mit eingezogenen oberen Ecken
        B.leiste(R(0, .0), .11, .07, D, n, True); B.leiste(R(.07, -.01), .06, .04, D, n, True); B.leiste([P(-.72, 4.68, .0), P(.72, 4.68, .0)], .1, .06, D, n)
        for s in (-.84, .84):      # Pfeilerschmuck: Figürchen und goldene Sterne im Wechsel
            for k, z in enumerate(np.linspace(2.24, 4.6, 11)):
                if k % 2: stern(P(s, z, .062), u, w_, .055)
                else: c = np.array(P(s, z, .05)); kugel(c[0], c[1], z - .02, .042, D, 1.5, 7); kugel(c[0], c[1], z + .065, .026, D, 1., 6)
            B.leiste([P(s - .085, 2.1, .045), P(s + .085, 2.1, .045), P(s + .085, 4.72, .045), P(s - .085, 4.72, .045)], .025, .02, D, n, True); [B.leiste([P(s - .08, z, .045), P(s + .08, z, .045)], .018, .015, D, n) for z in np.linspace(2.36, 4.48, 10)]
        # Uhrengeschoss: Gesims steigt als Bogen über das Zifferblatt
        zc, zb, rb = 5.4, 5.62, .84; ge = 5.95; al = math.asin((ge - zb) / rb); form = so.unary_union([sg.box(-1.05, z1 - .04, 1.05, ge + .02), sg.Point(0, zb).buffer(rb, 24)]).difference(sg.box(-2, 0, 2, z1 - .04))
        B.platte(tuple(n * (a + .13)), u, (0, 0, 1), form, D, 0., n); O = [(rb * math.cos(t), zb + rb * math.sin(t)) for t in np.linspace(al, pi - al, 25)]
        for p, q in zip(O, O[1:]): B.f([P(*p, .03), P(*q, .03), P(*q, -.4), P(*p, -.4)], D)
        L_ = lambda d, e: [P(1.03 + e, ge + d, e), *[P((rb + d) * math.cos(t), zb + (rb + d) * math.sin(t), e) for t in np.linspace(math.asin((ge + d - zb) / (rb + d)), pi - math.asin((ge + d - zb) / (rb + d)), 25)], P(-1.03 - e, ge + d, e)]
        PR = [(-.1, .03), (-.1, .07), (-.04, .1), (-.02, .17), (.04, .18), (.06, .22), (.13, .24), (.17, .2), (.17, -.1)]      # Gesimsprofil (Abstand, Ausladung), läuft als Bogen durch
        for (d0, e0), (d1, e1) in zip(PR, PR[1:]):
            q0, q1 = L_(d0, e0), L_(d1, e1); [B.net.face([B.T(q) for q in (q0[j], q0[j + 1], q1[j + 1], q1[j])], D, None, 0., False) for j in (0, len(q0) - 2)]; band(q0[1:-1], q1[1:-1])
        RK, TK = [(.5, .035), (.5, .07), (.53, .1), (.565, .11), (.575, .15), (.615, .165), (.655, .15), (.665, .11), (.7, .1), (.74, .06), (.74, .03)], np.linspace(0, 2 * pi, 49)      # gestufter Rahmen als Drehprofil
        for (r0, h0), (r1, h1) in zip(RK, RK[1:]):
            band([P(r0 * math.cos(w), zc + r0 * math.sin(w), h0) for w in TK], [P(r1 * math.cos(w), zc + r1 * math.sin(w), h1) for w in TK])
        zifferblatt(B, P(0, zc, .035), n, .47)
        for s in (-.86, .86):      # Medaillons neben dem Zifferblatt
            B.f([P(s + .085 * math.cos(t), 4.9 + .085 * math.sin(t), .045) for t in np.linspace(0, 2 * pi, 17)[:-1]], 'patd'); B.leiste([P(s + .095 * math.cos(t), 4.9 + .095 * math.sin(t), .03) for t in np.linspace(0, 2 * pi, 17)[:-1]], .035, .045, D, n, True); [B.leiste([P(s + .03 * math.cos(t), 4.9 + .03 * math.sin(t), .045), P(s + .075 * math.cos(t), 4.9 + .075 * math.sin(t), .045)], .012, .012, D, n) for t in np.linspace(0, 2 * pi, 13)[:-1]]
            for z in (5.45, 5.55, 5.66, 5.78): B.leiste([P(s - .1, z, .03), P(s + .17, z, .03)], .05, .04 + (z - 5.45) * .12, D, n)       # Kämpferprofile unter dem Gesims
        # Attika: vergittertes Feld mit Girlande, an den Ecken waagerechte Rillen; Stern über dem Bogen
        A = lambda s, z, e=0.: tuple(n * (.9 + e) + u * s + [0, 0, z]); B.f([A(-.46, 6.44, .012), A(.46, 6.44, .012), A(.46, 6.74, .012), A(-.46, 6.74, .012)], 'dark')
        for k in range(-7, 8):
            for q in (1, -1): G_ = sg.LineString([(k * .115 - .3 * q, 6.29), (k * .115 + .3 * q, 6.89)]).intersection(sg.box(-.46, 6.44, .46, 6.74)); G_.length > .05 and G_.geom_type == 'LineString' and B.leiste([A(x, z, .012) for x, z in G_.coords], .016, .012 + .008 * (q > 0), D, n)
        B.leiste([A(-.49, 6.41), A(.49, 6.41), A(.49, 6.77), A(-.49, 6.77)], .06, .045, D, n, True); g = [A(s, 6.75 - .19 * math.cos(s / .44 * pi / 2), .05) for s in np.linspace(-.44, .44, 11)]; [B.stab(p, q, .028 + .02 * math.cos((j - 4.5) / 5 * pi / 2), D, 6) for j, (p, q) in enumerate(zip(g, g[1:]))]
        for s in (-.72, .72): [B.leiste([A(s - .17, z), A(s + .17, z)], .045, .04, D, n) for z in (6.4, 6.49, 6.58, 6.67)]
        stern(P(0, 6.56, .08), u, w_, .075); B.stab(P(0, 6.47, -.02), P(0, 6.53, .07), .018, D, 5)
    for x in (-1, 1):
        for y in (-1, 1): klotz(x, y, [(5.8, .09), (5.87, .14), (5.93, .17), (6.0, .22), (6.07, .27), (6.12, .275)]); B.f([(x + s * .275, y + t * .275, 6.12) for s, t in ((-1, 1), (1, 1), (1, -1), (-1, -1))], D)
    ring(1., z1 - .1, 1.3); ring(1.12, 6.0, .06); prof([(6.06, 1.12), (6.12, 1.0), (6.24, .95), (6.3, .97), (6.34, .9)]); ring(.9, 6.3, .5); [kugel(x * 1.12, y * 1.12, 6.13, .06) for x in (-1, 1) for y in (-1, 1)]
    prof([(6.76, .9), (6.8, .98), (6.83, 1.0), (6.87, 1.07), (6.93, 1.1), (6.97, 1.1), (6.99, 1.02), (7.02, .98)]); deck(.98, 7.02)
    # geriefelte Haube mit Perlstab an den Graten und Voluten am Fuß
    K = [(7.02 + .66 * math.sin(t), .44 + .5 * math.cos(t)) for t in np.linspace(0, pi / 2, 9)]; prof(K)
    for nx, ny in N:
        Tz, m = np.linspace(0, pi / 2, 15), 13 * 6; V = []       # 13 halbrunde Rippen je Seite als eine glatte Fläche
        for t in Tz:
            r, z = .44 + .5 * math.cos(t), 7.02 + .66 * math.sin(t)
            for j in range(m + 1): s = -.97 + 1.94 * j / m; e = .006 + .05 * abs(math.sin(j / 6 * pi)) ** .6; V.append(((nx * (r + e * math.cos(t)) + ny * s * r), (ny * (r + e * math.cos(t)) - nx * s * r), z + e * math.sin(t)))
        B.net.grid([tuple(B.T(p)) for p in V], [[i_ * (m + 1) + j, i_ * (m + 1) + j + 1, (i_ + 1) * (m + 1) + j + 1, (i_ + 1) * (m + 1) + j] for i_ in range(14) for j in range(m)], D, [(p[0] + p[1], p[2]) for p in V], 0, True)
    for x in (-1, 1):
        for y in (-1, 1): [kugel(x * float(np.interp(t, np.linspace(0, 1, 9), [k[1] for k in K])), y * float(np.interp(t, np.linspace(0, 1, 9), [k[1] for k in K])), float(np.interp(t, np.linspace(0, 1, 9), [k[0] for k in K])), .05) for t in np.linspace(.12, 1, 13)]; kugel(x * 1., y * 1., 7.07, .09); kugel(x * 1.03, y * 1.03, 7.0, .045)
    prof([(7.66, .44), (7.68, .52), (7.74, .53), (7.76, .47), (7.79, .3)]); deck(.3, 7.79); [kugel(x * .34, y * .34, 7.82, .06) for x in (-1, 1) for y in (-1, 1)]
    # Kugel, Zierknoten, Ring mit goldenem Kleeblatt, Spitze
    B.dreh(0, 0, [(7.78, .26), (7.82, .15), (7.88, .08), (7.93, .13), (7.96, .13), (7.99, .07), (8.03, .06)], D, 12); B.dreh(0, 0, [(8.27 - .265 * math.cos(t), max(.02, .265 * math.sin(t))) for t in np.linspace(0, pi, 15)], D); B.dreh(0, 0, [(8.24, .262), (8.25, .282), (8.29, .282), (8.3, .262)], D)
    B.dreh(0, 0, [(8.52, .05), (8.55, .1), (8.58, .1), (8.61, .05), (8.65, .09), (8.68, .09), (8.71, .04), (8.76, .035)], D, 12); zr = 8.95; T = np.linspace(0, 2 * pi, 25); [B.stab((.18 * math.cos(p), 0, zr + .18 * math.sin(p)), (.18 * math.cos(q), 0, zr + .18 * math.sin(q)), .02, D, 7) for p, q in zip(T, T[1:])]
    for t in (.35, 1.1, 2.04, 2.8, 3.5, 5.9): kugel(.215 * math.cos(t), 0, zr + .215 * math.sin(t), .034)
    for x, z in ((-.058, .04), (.058, .04), (0, -.062)): kugel(x, 0, zr + z, .058, G, 1.05, 10)
    B.dreh(0, 0, [(9.12, .035), (9.16, .06), (9.19, .035), (9.24, .075), (9.28, .075), (9.31, .03), (9.36, .055), (9.39, .055), (9.42, .024), (9.62, .014), (9.86, .003)], D, 10)
