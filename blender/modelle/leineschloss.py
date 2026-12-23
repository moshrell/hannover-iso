# Leineschloss (Niedersächsischer Landtag): Flügel an der Leine, Portikus (Laves 1830er), Plenarbau 1962/2017: Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -2.3
def bau(B):
    D, H, S = 'oc', 'sg', 'sl'; zt = 14.6; zk = 18.6; zf = 20.4
    def achse(u, w=1.35, r='ws', bog=True):     # EG Rundbogen, zwei Obergeschosse
        return [*fen(u, 1.5, w, 2.3, 'b' if bog else 'r', 2, 3, r), *bogen(u, 1.5, w, 2.3, .28, 'b' if bog else 'r'), *auf(u, 5.5, w + .7, 3.3, H), *fen(u, 5.8, w, 2.7, 'r', 2, 4, r), *auf(u, 8.75, w + .9, .22, H), *auf(u, 10., w + .6, 2.7, H), *fen(u, 10.2, w, 2.2, 's', 2, 3, r)]
    gem = [ges(.9), ges(4.7), ges(5.1), ges(9.5), ges(zt - .7), ges(zt - .2)]
    def fass(n, rand=1.4): return lambda L: gem + [q for v in (.5, L - .5) for k, z in enumerate(np.arange(1., 13.6, .62)) for q in auf(v, z, 1. - (k % 2) * .3, .5, H)] + [q for i in range(n) for q in achse(rand + (L - 2 * rand) * (i + .5) / n)]
    def mansarde(P, z0, z1, zd, d, teile=None, gab=3.):     # Mansarddach über Rechteck (Eckenfolge W-S-O-N)
        P = [np.array(p, float) for p in P]; c = sum(P) / 4; rein = lambda e: [P[i] + ((P[(i - 1) % 4] - P[i]) / math.dist(P[(i - 1) % 4], P[i]) + (P[(i + 1) % 4] - P[i]) / math.dist(P[(i + 1) % 4], P[i])) * e for i in range(4)]
        A, C = rein(-.35), rein(1.25)
        for i in range(4):
            j = (i + 1) % 4; B.f([(*A[i], z0), (*A[j], z0), (*C[j], z1), (*C[i], z1)], S); B.leiste([(*C[i], z1), (*C[j], z1)], .3, .22, 'blei'); B.leiste([(*A[i], z0 - .05), (*A[j], z0 - .05)], .3, .3, H); L = math.dist(P[i], P[j]); n = max(1, int(L / gab)); u = (P[j] - P[i]) / L; m = np.array([-u[1], u[0]])
            for k in range(n): q = P[i] + u * L * (k + .5) / n - m * .42; B.gaube((*q, z0 + 1.1), m, 1.25, 1.75, 1.2, 'blei', 'blei', [fen(.625, z0 + 1.3, .8, 1.4, 's', 2, 3, 'ws')], False)
        e = min(math.dist(P[0], P[1]), math.dist(P[1], P[2])) / 2; lang = math.dist(P[0], P[1]) > math.dist(P[1], P[2]); q = [(P[1] + P[2]) / 2, (P[3] + P[0]) / 2] if lang else [(P[0] + P[1]) / 2, (P[2] + P[3]) / 2]; v = (q[1] - q[0]) / math.dist(*q); q = [q[0] + v * e, q[1] - v * e]; r = [(*x, zd) for x in q]
        for i in range(4): j = (i + 1) % 4; a, b = (*C[i], z1), (*C[j], z1); s = sorted(r, key=lambda x: math.dist(x[:2], C[i])); t = sorted(r, key=lambda x: math.dist(x[:2], C[j])); B.f([a, b, t[0]] if s[0] == t[0] else [a, b, t[0], s[0]], S)
        B.leiste(r, .35, .14, 'blei')
    # ---- Flügel an der Leine ----
    xa, xb = -31.2, -19.8
    B.wand((xa, -26.), (xa, -3.6), 0, zt, D, [fass(7)]); B.wand((xa, 15.4), (xa, 36.4), 0, zt, D, [fass(7)]); B.wand((xb, 16.), (xb, -21.), 0, zt, D, [fass(5)])
    B.wand((xa, -3.6), (xa, 15.4), 5., zt, D, [ges(9.5), ges(zt - .7), ges(zt - .2)])
    P = [(xa, 38.), (xb, 38.), (xb, -28.), (xa, -28.)]; mansarde(P, zt, zk, zf, 1.2)
    B.wand((xb, 41.), (xb, 16.), 0, zt, D, gem); B.wand((xa, 36.4), (xa, 41.), 0, zt, D, gem)
    # Loggia (Laves) auf Rundbogensockel
    q = [(xa, -3.6), (-36.4, -3.6), (-36.4, 15.4), (xa, 15.4)]
    B.zug(q, 0, 5.1, H, lambda i, L: [ges(.9), ges(4.7)] + [t for k in range(7 if L > 9 else 1) for u in [(L - 1.) * (k + .5) / (7 if L > 9 else 1) + .5] for t in fen(u, 1.2, 1.5, 2.6, 'b', 2, 3, 'ws') + bogen(u, 1.2, 1.5, 2.6, .35)], False); B.f([(*p, 5.1) for p in q], 'pave'); B.balustrade(q, 5.1, .9, H, .45, False)
    i_ = [(xa, -2.6), (-35., -2.6), (-35., 14.4), (xa, 14.4)]; B.zug(i_, 5.1, 12.4, 'pls', lambda i, L: [t for k in range(7 if L > 9 else 1) for u in [(L - 1.) * (k + .5) / (7 if L > 9 else 1) + .5] for t in fen(u, 5.8, 1.9, 5., 'r', 2, 5, 'ws', 'hi')], False)
    for y in np.linspace(-3., 14.8, 8): B.saeule(-36., y, 5.1, 12., .36, 'pls')
    for x in (-33.4,): [B.saeule(x, y, 5.1, 12., .36, 'pls') for y in (-3., 14.8)]
    B.zug(q, 12., 13.2, H, lambda i, L: [ges(13.)], False); B.f([(*p, 12.) for p in q][::-1], 'pls'); B.f([(*p, 13.2) for p in q], 'rf'); [figur(B, -36., y, 13.2, 1.9, 'dh') for y in np.linspace(-2.4, 14.2, 7)]
    # Südpavillon, leicht gedreht
    P = [(-37.2, 50.8), (-18., 53.4), (-16.6, 40.), (-35.8, 36.6)]
    for i, n in enumerate((3, 3, 4, 3)): a, b = P[i], P[(i + 1) % 4]; B.wand(a, b, 0, zt + .8, D, [fass(n, 2.2 if i else 3.)])
    mansarde(P, zt + .8, zk + .9, zf + .5, 1.2)
    # mittlerer Pavillon und schräger Nordflügel
    P = [(-36.4, -25.6), (-21.6, -25.6), (-21.6, -39.), (-36.4, -39.)]
    for i, n in enumerate((4, 3, 4, 3)): B.wand(P[i], P[(i + 1) % 4], 0, zt + .4, D, [fass(n, 1.6)])
    mansarde(P, zt + .4, zk + .4, zf + .3, 1.2)
    w = np.array([11., -48.]); w /= np.linalg.norm(w); m = np.array([-w[1], w[0]]); o = np.array([-28.4, -34.]); q = lambda u, v: tuple(o + w * u + m * v); P = [q(0, -7.), q(0, 7.), q(50., 7.), q(50., -7.)]; P = P if sg.LinearRing(P).is_ccw is False else P[::-1]; k = [i for i in range(4)]
    for i in range(4):
        a, b = P[i], P[(i + 1) % 4]; L = math.dist(a, b)
        if min(a[1], b[1]) > -36: B.wand(a, b, 0, zt, D, gem); continue
        B.wand(a, b, 0, zt, D, [fass(13 if L > 20 else 4)])
    mansarde(P, zt, zk, zf, 1.2)
    # ---- Hofflügel (Klassizismus, heller Sandstein) ----
    N, Z = 'pls', 14.4
    def hell(n, rand=1.2): return lambda L: [ges(.9), ges(4.9), ges(5.4), ges(Z - 1.1), ges(Z - .25), *fugen((1.7, 2.4, 3.1, 3.8, 4.5), L, [(rand + (L - 2 * rand) * (i + .5) / n, 2.4) for i in range(n)])] + [t for i in range(n) for u in [rand + (L - 2 * rand) * (i + .5) / n] for t in [*fen(u, 1.5, 1.5, 2.6, 'r', 2, 3, 'ws'), *auf(u, 6.2, 2.2, 3.3, H), *fen(u, 6.4, 1.5, 2.9, 'r', 2, 4, 'ws'), *auf(u, 9.45, 2.5, .26, H), *lin([(u - 1.2, 9.75), (u, 10.35), (u + 1.2, 9.75)], True), *fen(u, 11., 1.4, 1.9, 'r', 2, 3, 'ws')]]
    B.wand((36.8, -21.), (xb, -21.), 0, Z, N, [hell(15)]); B.wand((36.8, 15.2), (36.8, -21.), 0, Z, N, [hell(9)]); B.wand((36.8, 21.), (36.8, 15.2), 0, Z, N, [hell(1)])
    hof = [(-15., 13.4), (-15., -6.), (16.6, -6.), (16.6, 13.4)]; [B.wand(hof[i], hof[(i + 1) % 4], 0, Z, N, [hell(5 if i % 2 == 0 else 8)]) for i in range(4)]
    G = sg.box(xb, -21., 36.8, 58.).difference(sg.Polygon(hof)).difference(sg.box(24., 21., 38., 49.6)); [B.f([(*V[i], Z) for i in t], 'rf') for V, T, _ in felder(G) for t in T]; B.f([(*p, .1) for p in hof], 'pave')
    for a, b in (((36.8, -21.), (xb, -21.)), ((36.8, 21.), (36.8, -21.))): L = math.dist(a, b); u = (np.array(b) - a) / L; n = np.array([-u[1], u[0]]); B.leiste([(*a, Z - .1), (*b, Z - .1)], .5, .7, H, (*n, 0)); [B.prisma([tuple(np.array(a) + u * (j * .7 + .2)), tuple(np.array(a) + u * (j * .7 + .5)), tuple(np.array(a) + u * (j * .7 + .5) + n * .5), tuple(np.array(a) + u * (j * .7 + .2) + n * .5)], Z - .6, Z - .32, H) for j in range(int(L / .7))]
    B.kasten(-12., -25., 3.6, 10., 4., .5, 'be'); [B.dreh(x, -24.4, [(0, .2), (3.6, .2)], 'zugd') for x in (-11.4, -7., -2.6)]
    B.zug([(28., -12.), (36., -12.), (36., -19.6), (28., -19.6)], Z, Z + 3.4, 'zugd'); [B.kasten(29 + (k % 4) * 1.7, -18.6 + (k // 4) * 2., Z + 3.4, 1.3, 1.5, .5, 'dark') for k in range(12)]; B.kasten(33.4, -11., Z, 3.2, 25., 2., N, 'rf')
    # ---- Portikus zur Leinstraße ----
    x0, x1, y0, y1 = 24., 38., 21., 49.6; ze, zg = 17.2, 21.6; ym = (y0 + y1) / 2; W = y1 - y0
    B.wand((x1, y1), (x1, y0), 0, ze, N, [lambda L: [ges(2.6), ges(ze - 1.)] + [t for k in (-2, -1, 0, 1, 2) for u in [L / 2 + k * 4.75] for t in [*tuer(u, 2.8, 1.9, 4.4, 'r', 'holz'), *auf(u, 7.3, 2.8, .3, H), *fen(u, 9., 2.2, 1.9, 'b', 4, 2, 'dark', 'hi'), *bogen(u, 9., 2.2, 1.9, .3)]]]); B.wand((x0, y0), (x0, y1), Z, ze, N); B.wand((x1, y0), (x0, y0), 0, ze, N); B.wand((x0, y1), (x1, y1), 0, ze, N)
    xp = 45.4; zs = 2.6; B.kasten(x1, y0 + .4, 0, xp - x1 - .2, W - .8, zs, H); [B.kasten(xp - .3, y0 + 3.6, 0, .42 * (13 - i), W - 7.2, .2 * (i + 1), H) for i in range(12)]; [B.kasten(xp - .4, y, 0, 5.6, 3.2, zs, H) for y in (y0 + .4, y1 - 3.6)]
    def kor(x, y):          # korinthische Säule mit Kanneluren
        B.kasten(x - 1.05, y - 1.05, zs, 2.1, 2.1, .4, H); B.dreh(x, y, [(zs + .4, 1.), (zs + .7, 1.), (zs + .85, .84), (zs + 1.1, .8)], H, 20); B.dreh(x, y, [(zs + 1.1, .77), (9., .74), (ze - 2.9, .66)], H, 20); [B.leiste([(x + r * math.cos(a), y + r * math.sin(a), z) for z, r in ((zs + 1.1, .78), (9., .75), (ze - 2.9, .67))], .1, .07, H, (math.cos(a), math.sin(a), 0)) for a in np.linspace(0, 2 * pi, 21)[:-1]]
        B.dreh(x, y, [(ze - 2.9, .74), (ze - 2.7, .74), (ze - 2.6, .66), (ze - 2.1, .82), (ze - 1.9, .74), (ze - 1.5, .95), (ze - 1.35, 1.)], H, 8); B.kasten(x - 1.05, y - 1.05, ze - 1.35, 2.1, 2.1, .25, H)
    for y in np.linspace(y0 + 1.6, y1 - 1.6, 6): kor(xp - 1.7, y)
    for y in (y0 + 1.6, y1 - 1.6): B.kasten(x1, y - .9, zs, .5, 1.8, ze - zs - 1.1, H)
    q = [(x1, y1 - .3), (xp - .5, y1 - .3), (xp - .5, y0 + .3), (x1, y0 + .3)]; B.zug(q, ze - 1.1, ze + 1.1, H, lambda i, L: [ges(ze - .5), ges(ze + .85)], False); B.f([(*p, ze - 1.1) for p in q][::-1], N); a, b = (xp - .5, y1 - .3), (xp - .5, y0 + .3); L = y1 - y0 - .6
    B.wand(a, b, ze + 1.1, zg + .9, N, [], [(0, zg - ze - .2), (L / 2, 0), (L, zg - ze - .2)]); B.leiste([(xp - .5, y1 + .3, ze + 1.25), (xp - .5, ym, zg + 1.2), (xp - .5, y0 - .3, ze + 1.25)], .55, 1., H, (1, 0, 0)); B.leiste([(xp - .5, y1 + .3, ze + 1.), (xp - .5, y0 - .3, ze + 1.)], .4, 1., H, (1, 0, 0)); [B.kasten(xp - .5, y0 + .5 + j * .72, ze + .55, .75, .32, .3, H) for j in range(int(W / .72))]
    for k, r in ((-3.6, .5), (-2.1, .75), (-.7, .9), (.7, .9), (2.1, .75), (3.6, .5)): B.dreh(xp - .3, ym + k, [(ze + 1.4, r * .5), (ze + 1.4 + r * 1.2, r * .45), (ze + 1.4 + r * 2.1, r * .3), (ze + 1.4 + r * 2.5, .05)], H, 8)
    for s, y in ((1, y1 + .5), (-1, y0 - .5)): F = [(x0 - .3, y, ze + 1.2), (xp + .4, y, ze + 1.2), (xp + .4, ym, zg + 1.4), (x0 - .3, ym, zg + 1.4)]; B.f(F if s > 0 else F[::-1], 'blei'); B.leiste([(x0, y - s * .4, ze + .6), (xp, y - s * .4, ze + .6)], .8, .5, H, (0, s, 0))
    B.wand((x0, y0 - .2), (x0, y1 + .2), ze - .1, zg + 1.3, N, [], [(0, zg - ze + .2), (W / 2 + .2, 0), (W + .4, zg - ze + .2), (W + .4, zg - ze + 1.4), (0, zg - ze + 1.4)]); B.leiste([(x0, ym, zg + 1.4), (xp + .4, ym, zg + 1.4)], .4, .15, 'blei')
    # ---- Plenarbau Süd ----
    a, b, c, d = -20.4, 31., 57.6, 86.; zp = 14.6
    def plen(i, L):
        t = [auf(L / 2, 0, L, 3.9, 'dark'), ges(3.95), ges(zp - .4)] + [q for k in range(int(L / 3.)) for q in fen(L / int(L / 3.) * (k + .5), .4, 2.7, 3.2, 'r', 2, 1, 'dark', 'hi')] + [q for z in (6.6, 9.2, 11.8) for q in lin([(.1, z), (L - .1, z)])] + [q for u in np.arange(3.2, L - 1, 3.2) for q in lin([(u, 4.), (u, zp - .5)])]
        if i == 3: t += [q for k in range(4) for q in fen(L * .52 + k * 2.2, 5., 1.6, 2.6, 'r', 1, 1, 'dark', 'hi')] + auf(L * .52 + 3.3, 4.7, 9.4, .18, H)
        elif i in (0, 1): t += [q for k in range(int(L / 5.2)) for q in fen(L / int(L / 5.2) * (k + .5), 4.4, 1., 9.6, 'r', 1, 6, 'dark', 'hi')]
        return t
    E = [(a, d), (b, d), (b, c), (a, c)]; B.zug(E, 0, zp, 'pls', plen); B.f([(*p, zp - .3) for p in E], 'rf'); T = [(-12.6, 78.), (22.6, 78.), (22.6, 60.6), (-12.6, 60.6)]; B.zug(T, zp - .3, 17.4, 'zugd'); B.sattel(-12.6, 22.6, 60.6, 78., 17.4, 19.2, 'tm', .4, True, (4., 4.)); [B.kasten(x, y, 18.6, 1.4, 1., .9, 'zugd') for x in (0., 5., 10.) for y in (66., 70.)]
    B.kasten(-6., 26.6, Z, 25., 15., .9, 'zugd'); B.f([(-5.6, 41.2, Z + 1.), (18.6, 41.2, Z + 1.), (18.6, 27., Z + 1.), (-5.6, 27., Z + 1.)], 'glh'); [B.leiste([(x, 27., Z + 1.05), (x, 41.2, Z + 1.05)], .14, .1, 'ws') for x in np.linspace(-5.6, 18.6, 9)]; [B.leiste([(-5.6, y, Z + 1.05), (18.6, y, Z + 1.05)], .12, .1, 'ws') for y in np.linspace(27, 41.2, 6)]
    for x, y, w_, l_, h in ((-10., 46.4, 7., 3., 2.6), (0., 45., 12., 2.4, 2.), (14., 47., 5., 5., 2.8), (-10.6, 30., 2.2, 14., 1.6), (21., 32., 2.2, 24., 1.6), (-8., 52., 16., 2.6, 2.)): B.kasten(x, y, Z, w_, l_, h, 'zugs')
    B.wand((36.8, 57.6), (36.8, 49.6), 0, Z, N, [hell(2)]); B.wand((31., 57.6), (36.8, 57.6), 0, Z, N); B.wand((xb, 52.8), (-20.4, 57.6), 0, Z, 'pls', []); B.kasten(-21.8, 16.4, Z, 5.4, 10.6, 5.4, D, 'rf')
