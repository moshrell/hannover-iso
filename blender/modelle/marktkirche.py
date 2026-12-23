# Marktkirche St. Georgii et Jacobi (14. Jh.): Backsteinhalle; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
KIRCHE = 2; BLICK = -.75
def bau(B):
    D, H, S, K = 'bk', 'kb', 'tl', 'kup'
    zt, zf, yq = 20., 39.6, 13.2; xW, xE = -15.8, 21.6; st = (zf - zt) / yq
    # ---- Halle ----
    PF = [-15.2, -10.4, -3.1, 4.2, 11.5, 19.6]; FE = [-12.8, -6.7, .5, 7.9, 15.4]
    def seite(s):
        f = (lambda x: x - xW) if s > 0 else (lambda x: xE - x); t = [ges(1.4), ges(4.4), ges(zt - .4), bogenfries(zt - 1.2, .3, xE - xW - .3, .9)]
        for i, x in enumerate(FE):
            w = 2.9 if i else 1.8
            if i == 1 or (i == 4 and s < 0): t += [mass(f(x), 8.6, w, 9.2, 3, 'dh'), bogen(f(x), 8.5, w, 9.3, .35, 'g'), tuer(f(x), .4, 2.1, 4.8, 'g', 'uhrg'), *[bogen(f(x), .4, 2.1, 4.8, k, 'g') for k in (.3, .65, 1.)]]
            else: t += [mass(f(x), 5., w, 12.8, 3 if i else 2, 'dh'), bogen(f(x), 4.9, w, 12.9, .35, 'g')]
        return t
    B.wand((xW, yq), (xE, yq), 0, zt + .2, D, seite(1)); B.wand((xE, -yq), (xW, -yq), 0, zt + .2, D, seite(-1))
    for x in PF:
        for s in (1, -1): B.strebe(x, s * yq, (0, s), 1.15, [(0, 4.4, 2.1), (4.4, 12.4, 1.65), (12.4, 17., 1.1)], D, 'cu')
    B.sattel(xW - .3, xE, -yq, yq, zt, zf, S, .5)
    for s in (1, -1): B.f([(xW, s * y, z) for y, z in ((yq, 0), (8., 0), (8., zf - 8. * st), (yq, zt))], D)      # Westwand neben dem Turm
    # Chor: drei Apsiden, gemeinsamer Walm
    CH = [(xE, yq), (25.6, 10.4), (26.6, 6.8), (29.6, 4.), (31.2, 0.), (29.6, -4.), (26.6, -6.8), (25.6, -10.4), (xE, -yq)]
    def ch(i, L):
        w = 1.9 if L > 4 else 1.35; return [ges(1.4), ges(4.4), ges(zt - .4), bogenfries(zt - 1.2, .2, L - .2, .8), mass(L / 2, 5.4, w, 12.2, 2, 'dh', 'hi'), bogen(L / 2, 5.3, w, 12.3, .3, 'g')]
    B.zug(CH, 0, zt + .2, D, ch, False); c = np.array([16., 0]); sp = (xE - .3, 0, zf)
    Q = [(*(np.array(p) + (np.array(p) - c) / math.dist(p, c) * .5), zt - .6) for p in CH]
    for a, b in zip(Q, Q[1:]): B.f([a, b, sp], S); B.leiste([b, sp], .3, .12, S, (1, 0, 1))
    for p in CH[1:-1]: n = np.array(p) - c; B.strebe(*p, n, .95, [(0, 4.4, 1.7), (4.4, 12.4, 1.3), (12.4, 16.6, .85)], D, 'cu')
    for y in (yq, -yq): s = np.sign(y); T = B.ecke(20.2, y + s * .4, 1.25)[::-1]; B.zug(T, 0, 21.4, D, lambda i, L: [ges(4.4), ges(12.4), ges(21.2)] + ([fen(L / 2, 8., .35, 1.6, 'g', 1, 1), fen(L / 2, 15., .35, 1.6, 'g', 1, 1)] if i % 2 else [])); B.pyramide(B.ecke(20.2, y + s * .4, 1.25), 21.4, (20.2, y + s * .4, 26.8), D, .25); B.stab((20.2, y + s * .4, 26.6), (20.2, y + s * .4, 27.8), .05, 'iron')
    # ---- Turm ----
    x0, x1, h = -32.4, -15.8, 8.3; cx, a = -24.1, 8.3; zg, zs = 47.6, 67.2; L = 2 * a
    E = [(cx - a, a), (cx + a, a), (cx + a, -a), (cx - a, -a)]; N = [(0, 1, 0), (1, 0, 0), (0, -1, 0), (-1, 0, 0)]
    def turm(i):
        m = L / 2; t = [ges(1.6), ges(12.2), ges(22.4), ges(30.6), ges(37.4), ges(zg - .1, .2, L - .2)]
        for u in (.55, L - .55): t += [auf(u, z, 1.1 - (k % 2) * .4, .55, 'rs') for k, z in enumerate(np.arange(1.8, 46.6, .75))]
        for k in (-3., 0, 3.): t += [lam(m + k, 39., 1.5, 5.6, 'b'), bogen(m + k, 38.9, 1.5, 5.7, .22), bogen(m + k, 38.9, 1.5, 5.7, .45)]
        t += [lam(m, 32., 1.3, 3.6, 'b'), bogen(m, 31.9, 1.3, 3.7, .3), lam(m, 24., 1.2, 4., 'b'), bogen(m, 23.9, 1.2, 4.1, .3)] if i != 1 else [lam(m, 41., .1, .3)] * 0
        if i == 3: t += [auf(m, .2, 6.4, 20.4, 'bkd', 'g'), mass(m, 9., 3.4, 9.6, 3, 'dh', 'dim'), bogen(m, .2, 6.4, 20.4, .1, 'g'), tuer(m, .5, 2.6, 5.8, 'g', 'uhrg'), *[bogen(m, .5, 2.6, 5.8, k, 'g') for k in (.35, .75, 1.15)]]
        elif i != 1: t += [mass(m, 13.4, 2.2, 7.4, 2, 'dh', 'dim'), bogen(m, 13.3, 2.2, 7.5, .3, 'g')]
        # Giebel: Stern im Ring, gemauertes Kreuz, Luken
        zc = 54.6; r = 3.9; ring = [(m + (r + .35) * math.cos(q), zc + (r + .35) * math.sin(q)) for q in np.linspace(0, 2 * pi, 41)[:-1]]
        t += [auf(m, 60.8, .35, 3., 'bkd'), auf(m, 62.2, 1.5, .35, 'bkd'), *[lam(m + k, 49.2, .5, 1.1, 'b') for k in (-3.6, 3.6)], *[lam(m + k, 59.6, .35, 1.2, 'b') for k in (-1.5, 1.5)]]
        return t
    for i in range(4):
        p, q = E[i], E[(i + 1) % 4]; B.giebel(p, q, 0, zg, zs, D, turm(i)); n = np.array(N[i], float); u = np.array([(q[0] - p[0]) / L, (q[1] - p[1]) / L, 0]); M = np.array([cx, 0, 0]) + n * (a + .12)
        for k in (-1, 1): B.leiste([tuple(M + u * k * (a + .35) + [0, 0, zg - .8]), tuple(M + [0, 0, zs + .15])], .55, .3, 'cu', tuple(n))
        zc, r = 54.6, 3.9; V = lambda x, z: tuple(M + u * x + n * .03 + [0, 0, z]); Z = lambda P: B.leiste([V(*p) for p in P], .26, .11, 'bkd', tuple(n), True)
        if i != 3: Z([((r + .35) * math.cos(w), zc + (r + .35) * math.sin(w)) for w in np.linspace(0, 2 * pi, 41)[:-1]])
        if i in (0, 2): [Z([(r * math.sin(o + 2 * pi * k / 3), zc + r * math.cos(o + 2 * pi * k / 3)) for k in range(3)]) for o in (0, pi)]
        elif i == 1: Z([(r * math.sin(pi + 4 * pi * k / 5), zc + r * math.cos(pi + 4 * pi * k / 5)) for k in range(5)])
        if i != 1: B.uhr(tuple(M + n * .04 + [0, 0, 54.6]), n, 1.95, 'bkd', True, 'gold')
        B.fahne(*(np.array([cx, 0]) + n[:2] * (a - .1)), zs + .1, 2.1, 'gold')
    for t in [B.ecke(cx, 0, a, 4)]:      # Kreuzdach
        for i in range(4):
            n = np.array(N[i][:2], float); u = np.array([-n[1], n[0]]); C = np.array([cx, 0.])
            for k in (-1, 1): B.f([(*(C + n * (a + .3) + u * k * (a + .3)), zg - .7), (*(C + n * (a + .3)), zs), (*C, zs), ], K)
            B.leiste([(*(C + n * (a + .3)), zs), (*C, zs)], .4, .14, K); [B.leiste([(*(C + n * e + u * k * a), zg), (*(C + n * e + u * k * a * (e / a if e < a else 1) * 0), zs)], .1, .08, K, tuple(np.array([*(u * k), .5]))) for e in () for k in (1, -1)]
    # Laterne und Helm
    Q = lambda r, z: [(cx - r, r), (cx + r, r), (cx + r, -r), (cx - r, -r)]
    B.zug(Q(2.9, 0), 61., 70.6, K, lambda i, L: [auf(L / 2 + k * .72, 61, .1, 9.6, K) for k in range(-3, 4)] + [ges(70.4)]); B.prisma(Q(3.3, 0), 70.6, 71., K)
    B.zug(Q(2.7, 0), 71., 74.2, K, lambda i, L: [q for k in range(4) for q in lam(.85 + k * 1.23, 71.5, .75, 1.9, 'b') + bogen(.85 + k * 1.23, 71.4, .75, 2., .1)]); B.prisma(Q(3.2, 0), 74.2, 74.6, K)
    for i in range(4):
        n = np.array(N[i], float); u = np.array([-n[1], n[0], 0]); C = np.array([cx, 0, 0.]); g = [C + n * 2.75 + u * -2.75 + [0, 0, 74.6], C + n * 2.75 + u * 2.75 + [0, 0, 74.6], C + n * 2.75 + [0, 0, 79.4]]; B.wand(g[1][:2], g[0][:2], 74.6, 79.4, K, [auf(2.75, 74.8, .1, 4., K)], [(2.75, 0), (5.5, 4.8), (0, 4.8)]); B.fahne(cx + n[0] * 2.75, n[1] * 2.75, 79.3, 1.2, 'gold')
        for k in (-1, 1): B.f([tuple(C + n * 2.95 + u * k * 2.95 + [0, 0, 74.5]), tuple(C + n * 2.95 + [0, 0, 79.6]), tuple(C + [0, 0, 79.6])], K)
    B.dreh(cx, 0, [(75., 2.95), (79., 2.15), (84., 1.4), (90., .62), (95.6, .1)], K, 8); 
    for i in range(8): w = pi / 8 + i * pi / 4; f = 1 / math.cos(pi / 8); B.leiste([(cx + r * f * math.cos(w), r * f * math.sin(w), z) for z, r in ((79., 2.15), (84., 1.4), (90., .62), (95.6, .1))], .14, .1, K, (math.cos(w), math.sin(w), .2))
    B.dreh(cx, 0, [(95.4, .1), (95.8, .5), (96.3, .62), (96.8, .5), (97.2, .1)], 'gold'); B.stab((cx, 0, 97), (cx, 0, 99.6), .06, 'iron'); B.kasten(cx - .03, -.1, 98.6, .06, 1.1, .5, 'gold')
    for s in (1, -1): B.kasten(cx - a - .1 + (0 if s < 0 else 0), s * a - (0 if s > 0 else 1.6), 0, 1.6, 1.6, 9., D, 'cu')
    B.kasten(cx - a - 2.4, -2.6, 0, 2.4, 5.2, .3, 'st'); B.kasten(cx - a - 1.6, -2.2, .3, 1.6, 4.4, .25, 'st')
