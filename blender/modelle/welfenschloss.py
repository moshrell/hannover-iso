# Welfenschloss (1857–66, Tramm): Rundbogenstil, heller Sandstein; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -1.75
def bau(B):
    D, H, S = 'sg', 'st', 'sl'; W = 'dark'
    def zinnen(pts, z, mat=H, w=.7, zu=True):          # Zinnenkranz auf Konsolfries
        q = list(pts) + ([pts[0]] if zu else [])
        for a, b in zip(q, q[1:]):
            L = math.dist(a, b); n = max(1, round(L / 1.9)); u = (np.array(b) - a) / L; B.leiste([(*a, z), (*b, z)], .5, .35, mat)
            for i in range(n): p = np.array(a) + u * L * (i + .5) / n; o = np.array([-u[1], u[0]]) * .2; e = u * .5; B.prisma([tuple(p - e - o), tuple(p + e - o), tuple(p + e + o), tuple(p - e + o)], z + .3, z + 1.1, mat)
    def zwilling(u, z, w, h, r=W): k = w * .27; return fen(u - k, z, w * .44, h, 'b', 1, 3, r) + fen(u + k, z, w * .44, h, 'b', 1, 3, r) + bogen(u, z - .1, w * 1.05, h + w * .32, .22)
    def front(n, zt, rand=1.6, gross=True, tor=()):       # dreigeschossig: Sockel, hohes EG mit Rundbogen, OG, Mezzanin
        def f(L):
            t = [ges(1.6), ges(7.7), ges(8.2), ges(15.), ges(zt - 1.7), bogenfries(zt - 1.5, .3, L - .3, .9), ges(zt - .2)]; e = (L - 2 * rand) / n
            for i in range(n):
                u = rand + e * (i + .5)
                if i in tor: t += [auf(u, 0, 4.6, 7.4, H, 'b'), {'c': 'dark', 's': [{'p': [(u + x, .6 + y) for x, y in _bg(2.8, 5.6)]}]}, bogen(u, .6, 2.8, 5.6, .3), bogen(u, .6, 2.8, 5.6, .7), tuer(u, .6, 1.6, 3.2, 'b')]
                else: t += [fen(u, 2.4, min(2., e * .5), 4.3, 'b', 2, 4, W), bogen(u, 2.3, min(2., e * .5), 4.4, .3)]
                t += zwilling(u, 9.3, min(2.8, e * .62), 4.2); t += zwilling(u, 16.3, min(2.2, e * .5), 2.6) if zt > 20 else []
            return t
        return f
    # ---- Hauptbau: Vierflügelanlage mit Glasdach-Lichthof ----
    x0, x1, y0, y1 = -4.6, 58.6, -25., 44.4; zt = 22.6; xm = 26.6
    B.wand((x0, y1), (12.4, y1), 0, zt, D, [front(4, zt)]); B.wand((41., y1), (x1, y1), 0, zt, D, [front(4, zt)])
    yv = y1 + 1.; B.wand((12.4, yv), (41., yv), 0, zt + 1.2, D, [front(5, zt + 1.2, 1., True, (1, 2, 3))]); B.wand((12.4, y1), (12.4, yv), 0, zt + 1.2, D); B.wand((41., yv), (41., y1), 0, zt + 1.2, D)
    B.wand((x1, y1), (x1, y0), 0, zt, D, [front(13, zt)]); B.wand((x1, y0), (x0, y0), 0, zt, D, [front(13, zt)]); B.wand((x0, y0), (x0, y1), 0, zt, D, [front(13, zt)])
    zinnen([(x0, y1), (12.4, y1), (12.4, yv), (41., yv), (41., y1), (x1, y1), (x1, y0), (x0, y0)], zt + .5)
    ix0, ix1, iy0, iy1 = 11., 43., -8.6, 24.8; zf = 26.4; mx = lambda a, b: (a + b) / 2; R0 = [(x0 + .3, y0 + .3), (x1 - .3, y0 + .3), (x1 - .3, y1 - .3), (x0 + .3, y1 - .3)]; R1 = [(ix0, iy0), (ix1, iy0), (ix1, iy1), (ix0, iy1)]; RM = [tuple((np.array(a) + b) / 2) for a, b in zip(R0, R1)]
    for i in range(4):
        j = (i + 1) % 4; B.f([(*R0[i], zt), (*R0[j], zt), (*RM[j], zf), (*RM[i], zf)], S); B.f([(*RM[i], zf), (*RM[j], zf), (*R1[j], 23.), (*R1[i], 23.)], S); B.leiste([(*RM[i], zf), (*RM[j], zf)], .4, .15, 'blei')
        B.wand(R1[j], R1[i], 17.5, 23., D, [reihe(9, 18.6, 1.5, 2.8, 'b', 1., nx=2)])
    B.f([(*p, 18.) for p in R1], 'rf'); g0 = [(15.4, -4.), (38., -4.), (38., 20.4), (15.4, 20.4)]; B.zug(g0[::-1], 18., 19.4, 'blei'); B.f([(*g0[0], 19.4), (*g0[1], 19.4), (26.7, 5., 23.4)], 'glh'); B.f([(*g0[1], 19.4), (*g0[2], 19.4), (26.7, 11.4, 23.4), (26.7, 5., 23.4)], 'glh'); B.f([(*g0[2], 19.4), (*g0[3], 19.4), (26.7, 11.4, 23.4)], 'glh'); B.f([(*g0[3], 19.4), (*g0[0], 19.4), (26.7, 5., 23.4), (26.7, 11.4, 23.4)], 'glh')
    for t in np.linspace(0, 1, 13): a = 15.4 + 22.6 * t; [B.leiste([(a, yy, 19.45), (26.7 + (a - 26.7) * .02, min(max(yy, 5.), 11.4), 23.45)], .1, .08, 'ws', (0, k, 1)) for yy, k in ((-4., -1), (20.4, 1))]; b = -4 + 24.4 * t; [B.leiste([(xx, b, 19.45), (26.7, min(max(b, 5.), 11.4), 23.45)], .1, .08, 'ws', (k, 0, 1)) for xx, k in ((15.4, -1), (38., 1))]
    # Nordseite: zwei Eckpavillons und Apsis
    for a, b in ((-4.8, 6.2), (47.4, 58.8)): q = [(b, y0), (b, y0 - 7.4), (a, y0 - 7.4), (a, y0)]; B.zug(q, 0, zt, D, lambda i, L: front(2 if L > 9 else 1, zt, .9)(L), False); zinnen(q, zt + .4, zu=False); B.f([(a, y0 - 7.2, zt), (b, y0 - 7.2, zt), (b, y0, zt), (a, y0, zt)], S)
    ap = [(xm + 6. * math.cos(t), y0 - 5. * math.sin(t)) for t in np.linspace(0, pi, 6)]; B.zug(ap, 0, zt - 1, D, lambda i, L: front(1, zt - 1, .5)(L), False); zinnen(ap, zt - .6, zu=False); B.f([(*p, zt - 1) for p in ap], S)
    # ---- Hauptturm über dem Eingang ----
    tx, ty, h = 26.7, 40., 3.6; E = [(tx - h, ty + h), (tx + h, ty + h), (tx + h, ty - h), (tx - h, ty - h)]
    B.zug(E, 21., 38.4, D, lambda i, L: [ges(27.4), ges(28.), ges(35.6), bogenfries(36.4, .2, L - .2, .8), ges(38.2), *zwilling(L / 2, 29.4, 3.6, 4.6, 'dark'), auf(.45, 21, .9, 17, H), auf(L - .45, 21, .9, 17, H), fen(L / 2, 23.6, 1.2, 2.2, 'b', 1, 2)]); G = [(tx - h - .5, ty + h + .5), (tx + h + .5, ty + h + .5), (tx + h + .5, ty - h - .5), (tx - h - .5, ty - h - .5)]; B.prisma(G, 38.2, 38.8, H); zinnen(G, 39.); B.dreh(tx, ty, [(38.8, 2.5), (41.2, 2.5), (41.5, 2.8)], D, 8); zinnen(B.ecke(tx, ty, 2.6), 41.4); B.f([(*p, 38.8) for p in G], 'rf'); B.stab((tx, ty, 41), (tx, ty, 47.4), .07, 'iron')
    # ---- Achtecktürme ----
    for i, (x, y) in enumerate(((-7.6, -12.4), (-6.8, 25.6), (60.8, -13.4), (66.4, 16.6))):
        O = B.ecke(x, y, 3.)[::-1]; q = i == 3; r = 3.
        B.zug(O, 0, 27.6, D, lambda j, L: [ges(1.6), ges(8.2), ges(15.), ges(21.6), ges(27.4)] + ([fen(L / 2, z, .8, 2.4, 'b', 1, 2) for z in (3., 10., 17., 23.4)] if j % 2 else [])); B.dreh(x, y, [(27.6, r), (28.2, r + .5), (28.7, r + .5)], H, 8)
        O2 = B.ecke(x, y, 2.75)[::-1]; B.zug(O2, 28.6, 34.4, D, lambda j, L: [q_ for q_ in lam(L / 2, 29.8, 1.15, 3.1)] + [bogen(L / 2, 29.7, 1.15, 3.2, .18), ges(29.1), ges(34.2), bogenfries(33.5, .1, L - .1, .6)]); B.dreh(x, y, [(34.2, 2.75), (34.7, 3.2), (35., 3.2)], H, 8); zinnen(B.ecke(x, y, 3.), 35.1, w=.5); B.dreh(x, y, [(35., 2.3), (36.6, 2.2)], D, 8)
        if q: B.pyramide(B.ecke(x, y, 2.4), 36.5, (x, y, 42.4), S, .15); B.fahne(x, y, 42.2, 1.8)
        else: B.dreh(x, y, [(36.6, 2.2), (36.9, 2.5), (37.2, 2.4)], H, 8)
    # Verbindung Ostturm
    B.kasten(58.6, 14.6, 0, 5.4, 4., 20., D, S)
    # ---- Seitenflügel ----
    def satt(a, b, c, d, zt_, zf_, laengs, fl, n, m, walm=(0, 0)):
        for p, q, k in (((a, d), (b, d), n), ((b, d), (b, c), m), ((b, c), (a, c), n), ((a, c), (a, d), m)): B.wand(p, q, 0, zt_, D, [fl(k, zt_)] if k else [])
        B.sattel(a, b, c, d, zt_, zf_, S, .35, laengs, walm); [B.f(([(e, c, zt_), (e, d, zt_), (e, (c + d) / 2, zf_ - .05)] if laengs else [(a, e, zt_), (b, e, zt_), ((a + b) / 2, e, zf_ - .05)]), D) for e in ((a, b) if laengs else (c, d))]
    fl2 = lambda n, z: (lambda L: [ges(1.6), ges(7.7), ges(8.2), ges(z - .3), bogenfries(z - 1.4, .2, L - .2, .8)] + [t for i in range(n) for u in [1. + (L - 2) * (i + .5) / n] for t in fen(u, 2.6, 1.6, 4., 'b', 2, 4, W) + bogen(u, 2.5, 1.6, 4.1, .25) + zwilling(u, 9.4, min(2.4, (L - 2) / n * .6), 3.9)])
    satt(-46.4, -30.6, -11., 43.6, 16.8, 20.4, False, fl2, 3, 11, (0, 0)); satt(83.6, 99.6, -13., 43.2, 16.8, 20.2, False, fl2, 3, 11, (0, 0))
    for a, b in ((-46.4, -30.6), (83.6, 99.6)):        # Giebelseiten der Flügel
        m = (a + b) / 2; B.giebel((a, 43.8), (b, 43.8), 0, 17.4, 21.8, D, [fl2(3, 17.6), fen(7.9, 18., 1.4, 1.8, 'b', 2, 2)]); B.leiste([(a - .3, 43.9, 17.4), (m, 43.9, 22.1), (b + .3, 43.9, 17.4)], .5, .4, H, (0, 1, 0))
        for x in (a, b): O = B.ecke(x, 43.4, 1.)[::-1]; B.zug(O, 0, 20.6, D, lambda j, L: [ges(8.2), ges(20.4)]); B.dreh(x, 43.4, [(20.6, 1.), (21., 1.35), (21.8, 1.3), (22.1, .9), (23.4, .1)], H, 8)
    satt(-100., -5., -24.2, -9.6, 17.2, 20.6, True, fl2, 18, 2, (0, 0)); B.zug([(-62.5, -8.8), (-46.6, -8.8), (-46.6, -24.8), (-62.5, -24.8)], 0, 18.2, D, lambda i, L: fl2(3, 18.2)(L)); B.pyramide([(-62.8, -8.5), (-46.3, -8.5), (-46.3, -25.1), (-62.8, -25.1)], 18.2, (-54.5, -16.8, 23.4), S, .2)
    # Verbindungsbauten mit Arkaden zur Front
    ark = lambda n: (lambda L: [ges(1.6), ges(8.3), ges(8.9)] + [t for i in range(n) for u in [.6 + (L - 1.2) * (i + .5) / n] for t in fen(u, 2.6, (L - 1.2) / n * .62, 4.8, 'b', 2, 4, W) + bogen(u, 2.5, (L - 1.2) / n * .62, 4.9, .25)])
    for a, b, n in ((-30.6, -4.6, 8), (58.6, 83.6, 8)): B.wand((a, 42.6), (b, 42.6), 0, 9.6, D, [ark(n)]); B.wand((b, 34.6), (a, 34.6), 0, 9.6, D, [ark(n)]); B.f([(a, 42.6, 9.5), (b, 42.6, 9.5), (b, 34.6, 9.5), (a, 34.6, 9.5)], 'rf'); B.balustrade([(a, 42.5), (b, 42.5)], 9.6, 1., H, .55, False)
    B.kasten(-30.6, 11., 0, 26., 12.6, 12.6, D, S)
    # jüngere Anbauten im Nordosten
    P = [(61., -47.), (97., -47.), (97., -11.), (61., -11.)]; B.zug(P[::-1], 0, 14.2, 'be', lambda i, L: [t for z in (1.6, 5.6, 9.6) for t in reihe(int(L / 3.2), z, 2.2, 2.2, 'r', .6, nx=2, nz=1)(L)] + [ges(14.)])
    for V, T, _ in felder(sg.Polygon(P).difference(sg.box(68., -40., 82., -22.))): [B.f([(*V[i], 14.2) for i in t], 'rf') for t in T]
    B.zug([(68., -40.), (82., -40.), (82., -22.), (68., -22.)], 3.6, 14.2, 'be', lambda i, L: [t for z in (5.6, 9.6) for t in reihe(int(L / 3.2), z, 2.2, 2.2, 'r', .6, nx=2, nz=1)(L)]); B.f([(68., -40., 3.8), (82., -40., 3.8), (82., -22., 3.8), (68., -22., 3.8)], 'rf')
    Q = [(85., -17.6), (117., -15.6), (118.6, -38.), (100., -41.6), (85., -41.)]; B.prisma(Q, 0, 21.4, 'be', 'rf'); B.zug(Q, 0, 21.6, 'be', lambda i, L: [t for z in (1.8, 6., 10.2, 14.4) for t in reihe(max(1, int(L / 3.4)), z, 2.4, 2.4, 'r', .6, nx=2, nz=1)(L)])
def _bg(w, h):
    import modell; return modell._bo(w, h, 'b')
