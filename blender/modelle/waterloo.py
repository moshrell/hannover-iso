# Waterloosäule (Laves, 1832; 46,3 m): Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -.8
def viktoria(h):       # Siegesgöttin als Plastik: weiche Vereinigung runder Kegel (Abstandsfeld) → Netz; Ursprung = Standpunkt auf der Kugel, y = vorn
    from skimage import measure
    lo, hi = np.array([-1.35, -1.25, -.1]), np.array([1.35, .75, 4.45]); N = ((hi - lo) / h).astype(int) + 1; G = np.stack(np.meshgrid(*[lo[i] + np.arange(N[i]) * h for i in range(3)], indexing='ij'), -1).astype(np.float32)
    def k(a, b, ra, rb): a, b = np.array(a, np.float32), np.array(b, np.float32); ab = b - a; t = np.clip(((G - a) @ ab) / max(ab @ ab, 1e-9), 0, 1); return np.linalg.norm(G - a - t[..., None] * ab, axis=-1) - (ra + (rb - ra) * t)
    def weich(L, q):
        d = L[0]
        for e in L[1:]: t = np.clip(.5 + .5 * (e - d) / q, 0, 1); d = e * (1 - t) + d * t - q * t * (1 - t)
        return d
    def kranz(c, R, r, n): c, n = np.array(c), np.array(n, float); n /= np.linalg.norm(n); z = (G - c) @ n; w = np.sqrt(np.maximum(((G - c) ** 2).sum(-1) - z * z, 0)); return np.sqrt((w - R) ** 2 + z * z) - r
    rock = [k((0, 0, 1.95), (0, -.02, .55), .25, .40), k((0, -.1, 1.5), (-.05, -.62, .38), .28, .20), k((.1, .1, 1.6), (.08, .12, .5), .2, .2)] + [k((.24 * math.cos(a), .2 * math.sin(a), 1.9), ((.44 + .1 * (i % 2)) * math.cos(a), (.42 + .1 * (i % 2)) * math.sin(a) - .12, .34 + .07 * (i % 3)), .05, .085) for i, a in enumerate(np.linspace(0, 2 * pi, 16)[:-1])]
    beine = [k((.1, .12, .8), (.05, .1, .1), .13, .075), k((.05, .08, .07), (.05, .3, .04), .075, .05), k((-.16, -.35, .6), (-.16, -.62, .3), .11, .07), k((-.16, -.62, .3), (-.16, -.6, .1), .06, .045)]
    leib = [k((0, 0, 1.95), (0, .03, 2.3), .235, .25), k((-.24, .02, 2.52), (.24, .02, 2.52), .135, .135), k((.11, .2, 2.33), (.11, .21, 2.33), .11, .11), k((-.11, .2, 2.33), (-.11, .21, 2.33), .11, .11), k((0, .01, 2.55), (0, .05, 2.82), .095, .085)]
    kopf = [k((0, .07, 2.93), (0, .06, 3.05), .14, .165), k((0, -.09, 3.02), (0, -.17, 2.95), .13, .09), k((0, .22, 2.95), (0, .23, 2.98), .025, .02)]
    arme = [k((.32, .02, 2.54), (.64, .1, 2.86), .1, .085), k((.64, .1, 2.86), (.62, .22, 3.3), .08, .055), k((.62, .22, 3.3), (.62, .24, 3.42), .065, .06), k((-.32, .02, 2.52), (-.62, .06, 2.14), .1, .08), k((-.62, .06, 2.14), (-.8, .2, 1.76), .075, .055), k((-.8, .2, 1.76), (-.83, .22, 1.66), .06, .055)]
    band = [k((.27 * math.cos(a), .22 * math.sin(a) + .02, 2.0), (.27 * math.cos(b), .22 * math.sin(b) + .02, 2.0), .035, .035) for a, b in zip(np.linspace(0, 2 * pi, 13), np.linspace(0, 2 * pi, 13)[1:])]
    flug = []
    for s in (1, -1):
        W = [np.array(p) for p in ((s * .12, -.2, 2.42), (s * .5, -.42, 2.75), (s * .72, -.6, 3.18), (s * .84, -.76, 3.62))]; flug += [k(W[0], W[1], .1, .085), k(W[1], W[2], .085, .065), k(W[2], W[3], .065, .04)]
        for i in range(19): i /= 1.8; t = i / 10 * 2.9; j = min(2, int(t)); p = W[j] + (W[j + 1] - W[j]) * (t - j); a = -.75 + 2.1 * (i / 10) ** .9; l = .62 + .16 * math.sin(i / 10 * pi); flug.append(k(p, p + np.array([s * l * math.cos(a), -.24, l * math.sin(a)]), .085, .06))
    d = weich([weich(rock, .06), weich(leib, .09)], .08); d = weich([d, weich(beine, .05)], .05); d = weich([d, weich(kopf, .05)], .05); d = weich([d, weich(arme, .06)], .05); d = np.minimum(d, weich(band, .02)); d = weich([d, weich(flug, .045)], .04)
    d = np.minimum(d, np.minimum(kranz((.62, .24, 3.72), .25, .065, (.25, 1, 0)), kranz((-.86, .24, 1.4), .25, .065, (.5, 1, 0)))); v, f, n, _ = measure.marching_cubes(d, 0., spacing=(h,) * 3); return v + lo, f
def bau(B):
    D, H, K = 'sg', 'st', 'cu'; Q = lambda r, z: [(-r, r, z), (r, r, z), (r, -r, z), (-r, -r, z)]
    def prof(P, mat=H):
        for (z, r), (w, q) in zip(P, P[1:]):
            A, C = Q(r, z), Q(q, w)
            for i in range(4): B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], mat)
    # Terrasse mit umlaufenden Stufen, eiserne Einfriedung
    for i, r in enumerate((10.2, 9.8, 9.4)): B.kasten(-r, -r, 0, 2 * r, 2 * r, .24 * (i + 1) - .02, 'dh', 'pave' if i == 2 else 'dh')
    G = [(-8.9, 8.9), (8.9, 8.9), (8.9, -8.9), (-8.9, -8.9)]; L = 17.8
    for i in range(4):
        a, b = np.array(G[i]), np.array(G[(i + 1) % 4]); u = (b - a) / L
        for k in range(7): p = a + u * L * k / 7; B.kasten(p[0] - .11, p[1] - .11, .68, .22, .22, .16, 'iron'); B.dreh(*p, [(.82, .075), (1.95, .07), (1.98, .12), (2.05, .12), (2.08, .05), (2.16, .1), (2.26, .1), (2.36, .02)], 'iron', 8)
        [B.leiste([(*a, z), (*b, z)], .05, .05, 'iron') for z in (.86, 1.62, 1.8)]; [B.leiste([(*a, z - .002), (*b, z - .002)], .05, .05, 'iron', (0, 0, -1)) for z in (.86, 1.62, 1.8)]
        [B.stab((*(a + u * L * k / 84), .8), (*(a + u * L * k / 84), 1.95), .016, 'iron', 4) for k in range(84) if k % 12]
    # ---- Sockelblock mit Karnies, auf der Türseite (Süden) für den Eingang unterbrochen ----
    tb = 1.05; ps = 3.32; hd = 2.72; N = [(-tb, hd - .1), (-tb, ps), (-ps, ps), (-ps, -ps), (ps, -ps), (ps, ps), (tb, ps), (tb, hd - .1)]
    B.prisma(N, .66, 2.1, 'dh', H); B.f([(-tb - .1, hd - .15, .7), (tb + .1, hd - .15, .7), (tb + .1, hd - .15, 3.1), (-tb - .1, hd - .15, 3.1)], D)
    W = [(tb, ps), (ps, ps), (ps, -ps), (-ps, -ps), (-ps, ps), (-tb, ps)]; I = lambda d: [(tb, ps - d), (ps - d, ps - d), (ps - d, -ps + d), (-ps + d, -ps + d), (-ps + d, ps - d), (-tb, ps - d)]; KP = [(0., 2.02), (-.07, 2.02), (-.07, 2.12), (.02, 2.2), (.10, 2.27), (.26, 2.36), (.42, 2.52), (.62, 2.6), (.75, 2.6)]
    for (d, z), (e, y) in zip(KP, KP[1:]):
        A, C = I(d), I(e); [B.f([(*A[i], z), (*A[i + 1], z), (*C[i + 1], y), (*C[i], y)], H) for i in range(5)]
    for s in (0, -1): B.f([(*I(d)[s], z) for d, z in KP + [(.75, 2.02)]], H)
    # ---- Postament: Nischen mit Kanonenrohren, Tafeln, Tür mit Verdachung ----
    z0, z1 = 2.55, 6.95; no = lambda w, h, k=12: [(-w / 2, 0), (w / 2, 0)] + [(w / 2 * math.cos(pi * i / k), h - w / 2 + w / 2 * math.sin(pi * i / k)) for i in range(k + 1)]; zn = 2.95; P = no(.72, 2.6)
    for i, n in enumerate(((0, 1), (1, 0), (0, -1), (-1, 0))):
        n = np.array(n, float); u = np.array([n[1], -n[0]]); X = lambda x, z, d=0.: (*(n * (hd + d) + u * x), z); g = sg.box(-hd, z0, hd, z1) if i else sg.box(-hd, z0, hd, z1).difference(sg.box(-.54, 0, .54, 3.))
        def pl(q, mat, d0, d1):       # aufgesetzte Platte mit Rändern
            B.platte(X(0, 0, d1), (*u, 0), (0, 0, 1), q, mat, 0., (*n, 0))
            for R in [q.exterior, *q.interiors]: C = list(R.coords); [B.f([X(*p, d0), X(*r, d0), X(*r, d1), X(*p, d1)], mat) for p, r in zip(C, C[1:])]
        for s in (-2.02, 2.02):
            C = [(s + x, zn + z) for x, z in P]; g = g.difference(sg.Polygon(C)); [B.f([X(*p), X(*q), X(*q, -.5), X(*p, -.5)], H) for p, q in zip(C, C[1:] + C[:1])]; B.platte(X(0, 0, -.5), (*u, 0), (0, 0, 1), sg.Polygon(C), H, 0., (*n, 0)); c = X(s, 0, -.2)[:2]
            pl(sg.Polygon([(s + x, zn + z) for x, z in no(.92, 2.72)] ).difference(sg.Polygon(C)).intersection(sg.box(-5, zn + 1.9, 5, 9)), H, -.02, .05)
            B.prisma([tuple(np.array(c) + a * u * .23 + b * n * .2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], zn - .02, zn + .3, 'dh'); B.dreh(*c, [(zn + .3, .04), (zn + .34, .09), (zn + .4, .05), (zn + .46, .15), (zn + .5, .17), (zn + .95, .155), (zn + .97, .175), (zn + 1.03, .15), (zn + 1.4, .135), (zn + 1.42, .15), (zn + 1.47, .13), (zn + 1.95, .1), (zn + 1.98, .125), (zn + 2.06, .14), (zn + 2.12, .1), (zn + 2.12, .06), (zn + 1.9, .055)], 'brr')
            zt = zn + 1.16; B.stab(tuple(np.array([*c, zt]) - [*(u * .25), 0]), tuple(np.array([*c, zt]) + [*(u * .25), 0]), .055, 'brr', 8)
        B.platte(X(0, 0), (*u, 0), (0, 0, 1), g, D, 0., (*n, 0))
        if i:       # Namenstafel: gerahmt, Zeilen
            a, b = sg.box(-1.42, 3., 1.42, 5.62), sg.box(-1.3, 3.12, 1.3, 5.5); pl(a.difference(b), H, -.02, .09); pl(b, 'pl', -.02, .035); B.schrift(X(0, 5.31), n, .072, 'KÖNIGLICH HANNOVERSCHE TRUPPEN' if i < 3 else 'KÖNIGLICH DEUTSCHE LEGION', 'dh', 0., 'serif', .06)
            r = np.random.default_rng(i)
            for k in range(19):
                z = 5.13 - .102 * k; kurz = k % 5 == 0; x = -.55 if kurz else -1.16
                while x < (.5 if kurz else 1.1): w = float(r.uniform(.12, .34)); e = min(x + w, .55 if kurz else 1.16); B.f([X(x, z, .066), X(e, z, .066), X(e, z + .05, .066), X(x, z + .05, .066)], 'dh'); x = e + .045
        else:       # Eingang
            t = sg.box(-.52, .95, .52, 2.98); pl(sg.box(-.86, .7, .86, 3.3).difference(t), H, -.2, .16); pl(sg.box(-.7, .8, .7, 3.14).difference(sg.box(-.6, .7, .6, 3.05)), D, .1, .2); B.f([X(*p, -.06) for p in ((-.55, .9), (.55, .9), (.55, 3.), (-.55, 3.))], 'blei')
            for q in (sg.box(-.36, 1.1, .36, 1.42), sg.box(-.36, 1.56, .36, 2.36), sg.box(-.36, 2.5, .36, 2.82)): pl(q, 'blei', -.06, -.025); pl(q.buffer(.035, join_style='mitre').difference(q), 'blei', -.06, 0.)
            [pl(sg.Point(x, z).buffer(1.).intersection(sg.box(x - w, z - h, x + w, z + h)).simplify(.01), 'blei', -.04, .0) for x, z, w, h in ((0, 1.92, .13, .16), (0, 2.16, .1, .06), (-.23, 1.9, .07, .22), (.23, 1.9, .07, .22))]; [pl(sg.Polygon([(x + .035, z), (x, z + .05), (x - .035, z), (x, z - .05)]), 'blei', -.06, -.01) for x in (-.45, .45) for z in np.linspace(1.12, 2.82, 8)]; B.stab(X(-.42, 1.95, -.02), X(-.42, 2.05, .03), .035, 'gold', 6)
            for w, za, zb, d in ((.98, 3.3, 3.42, .22), (1.06, 3.42, 3.5, .34), (1.12, 3.5, 3.6, .42)): pl(sg.box(-w, za, w, zb), H, -.02, d); B.f([X(-w, zb, -.02), X(w, zb, -.02), X(w, zb, d), X(-w, zb, d)], H); B.f([X(-w, za, -.02), X(w, za, -.02), X(w, za, d), X(-w, za, d)], H)
            a, b = sg.box(-1.3, 3.95, 1.3, 5.5), sg.box(-1.2, 4.05, 1.2, 5.4); pl(a.difference(b), H, -.02, .06); [B.schrift(X(0, z), n, .2, t_, 'dark', 0., 'serif', .03) for z, t_ in ((6.52, 'DEN SIEGERN VON WATERLOO'), (6.18, 'DAS DANKBARE VATERLAND'))]
            [B.prisma([X(-w, 0, -.2)[:2], X(w, 0, -.2)[:2], X(w, 0, d)[:2], X(-w, 0, d)[:2]], .66, z, H) for w, d, z in ((1.04, 1.25, .82), (1.04, .85, .96))]
    prof([(5.86, 2.7), (5.88, 2.78), (5.96, 2.84), (6.02, 2.84), (6.05, 2.7)]); prof([(6.8, 2.7), (6.85, 2.8), (7., 2.86), (7.05, 3.12), (7.2, 3.3), (7.42, 3.34), (7.5, 3.38), (7.56, 3.3), (7.66, 2.5)])
    prof([(7.55, 2.56), (8.36, 2.56), (8.38, 2.6), (8.46, 2.6)]); B.f(Q(2.6, 8.46), H)
    TW = [(8.44, 2.2), (8.5, 2.36), (8.64, 2.46), (8.78, 2.42), (8.9, 2.26), (8.94, 2.14), (9.02, 2.16), (9.12, 2.1), (9.27, 1.95), (9.3, 1.9)]; B.dreh(0, 0, TW, H)      # Wulst als Eichenlaubkranz
    for i in range(48):
        for j, (z, r) in enumerate(((8.55, 2.42), (8.68, 2.47), (8.8, 2.41))): a = 2 * pi * (i + .5 * (j % 2)) / 48; c = np.array([math.cos(a), math.sin(a), 0]); t = np.array([-c[1], c[0], 0]); p = c * r + [0, 0, z]; B.f([tuple(p - t * .15), tuple(p + c * .035 - [0, 0, .06]), tuple(p + t * .15)], H); B.f([tuple(p + t * .15), tuple(p + c * .035 - [0, 0, .06]), tuple(p + c * .05 + [0, 0, .06]), tuple(p + [0, 0, .07])], H); B.f([tuple(p - t * .15), tuple(p + [0, 0, .07]), tuple(p + c * .05 + [0, 0, .06]), tuple(p + c * .035 - [0, 0, .06])], H)
    # ---- dorischer Schaft mit Kanneluren ----
    z0, z1 = 9.25, 34.6; R = lambda z: 1.93 - .33 * ((z - z0) / (z1 - z0)) ** 1.6; n = 20; T = np.linspace(z0, z1, 14)
    for za, zb in zip(T, T[1:]):
        for i in range(n):
            a = 2 * pi * i / n; w = 2 * pi / n; pts = [(a, 1.), (a + w * .06, 1.), (a + w * .24, .955), (a + w * .53, .93), (a + w * .82, .955), (a + w, 1.)]
            for (p, r), (q, s) in zip(pts, pts[1:]): B.f([(R(za) * r * math.cos(p), R(za) * r * math.sin(p), za), (R(za) * s * math.cos(q), R(za) * s * math.sin(q), za), (R(zb) * s * math.cos(q), R(zb) * s * math.sin(q), zb), (R(zb) * r * math.cos(p), R(zb) * r * math.sin(p), zb)], D)
    for z, a in ((14., 0.), (20.4, 2.), (26.6, 4.)):       # Lichtschlitze der Wendeltreppe
        c = np.array([math.cos(a), math.sin(a)]); t = np.array([-c[1], c[0]]); r = R(z); B.prisma([tuple(c * q + t * k) for q, k in ((r - .4, -.13), (r - .01, -.13), (r - .01, .13), (r - .4, .13))], z, z + .85, 'dark')
    B.dreh(0, 0, [(34.3, 1.45), (34.35, 1.66), (34.45, 1.7), (34.55, 1.66), (34.7, 1.68), (34.8, 1.8), (34.92, 1.8), (35., 1.74), (35.12, 1.8), (35.35, 2.), (35.6, 2.25), (35.72, 2.36), (35.8, 2.38), (35.86, 2.3)], H)      # Kapitell mit Eierstab
    for a in np.linspace(0, 2 * pi, 29)[:-1]:
        c = np.array([math.cos(a), math.sin(a), 0]); t = np.array([-c[1], c[0], 0]); M = np.array([0, 0, 35.42]) + c * 2.03; o = np.array([c[0] * .7, c[1] * .7, -.7]); v = np.array([c[0] * .7, c[1] * .7, .7]); ri = [tuple(M + t * .19 * math.cos(q) + v * .27 * math.sin(q)) for q in np.linspace(0, 2 * pi, 9)[:-1]]; mi = [tuple(M + o * .1 + t * .13 * math.cos(q) + v * .19 * math.sin(q)) for q in np.linspace(0, 2 * pi, 9)[:-1]]
        for i in range(8): B.f([ri[i], ri[(i + 1) % 8], mi[(i + 1) % 8], mi[i]], H)
        B.f(mi, H)
    # Aussichtsplattform
    prof([(35.8, 1.5), (35.8, 2.62), (36.1, 2.66), (36.14, 2.74), (36.3, 2.84), (36.5, 2.88), (36.6, 2.84), (36.6, 1.)]); g = [p[:2] for p in Q(2.7, 0)]
    for i in range(4):
        a, b = np.array(g[i]), np.array(g[(i + 1) % 4]); u = (b - a) / 5.4; [B.stab((*a, z), (*b, z), .03, 'iron', 6) for z in (36.72, 37.7)]; [B.stab((*(a + u * 5.4 * k / 22), 36.6), (*(a + u * 5.4 * k / 22), 37.7), .018, 'iron', 4) for k in range(22)]; B.stab((*a, 36.6), (*a, 37.85), .05, 'iron', 6)
    B.dreh(0, 0, [(36.5, 1.78), (36.8, 1.78), (36.95, 1.64), (39.3, 1.58), (39.4, 1.66), (39.55, 1.66), (39.65, 1.82), (39.95, 1.92), (40.1, 1.86), (40.2, 1.6), (40.55, 1.1), (40.72, .66), (40.8, .5)], H)
    for x, w, h, m in ((1.5, 1.08, 2.16, H), (1.53, .84, 1.98, 'kb')): B.kasten(x - .3, -w / 2, 36.55, .46, w, h, m)       # Austrittstür
    # ---- Viktoria auf der Kugel ----
    B.dreh(0, 0, [(40.7 + .62 * (1 - math.cos(t)), .02 + .62 * math.sin(t)) for t in np.linspace(.1, pi, 14)], K); V, F = viktoria(.13 if B.karte else .062); B.net.grid([tuple(B.T((p[0], p[1] - .02, p[2] + 41.86))) for p in V], [tuple(int(i) for i in t) for t in F], K, [(float(p[0]), float(p[2])) for p in V], 0, True)
