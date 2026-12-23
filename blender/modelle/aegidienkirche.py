# Aegidienkirche (1347, Turm 1717): Ruine und Mahnmal, Mauern mit offenen Fenstern; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
KIRCHE = 0; BLICK = -.75
def bau(B):
    D, H = 'hs', 'sg'; yS, yN = 9.6, -9.2; xW, xE = -15.2, 18.6; d = 1.15; n = 5; e = (xE - xW) / n; L = xE - xW
    def lang(s):       # Langwand: je Joch ein Giebel, Spitzbogenfenster mit Resten vom Maßwerk
        ho = [17.4, 17.2, 17., 21.4, 21.2]; ho = ho if s > 0 else [20.6, 19.4, 16.4, 16.8, 15.6][::-1]; o = [(0, 0), (L, 0)]; hz = ho if s > 0 else ho
        for i in range(n)[::-1]: h = hz[i]; g = e * .5 * (1 if h < 19 else 1); o += [(e * (i + 1), 11.), (e * (i + .5), h), (e * i, 11.)]
        F = []; T = []
        for i in range(n):
            u = e * (i + .5); w = 2.5
            if (i == 1 and s > 0): F += [oeff(u, 5.6, w, 5.6), oeff(u, 0, 1.7, 3.6)]
            else: F.append(oeff(u, 3., w, 8.4))
            F += [oeff(u, 13., .7, 1.7)] if hz[i] > 16 else []
        a, b = ((xW, yS), (xE, yS)) if s > 0 else ((xE, yN), (xW, yN)); B.loch(a, b, 0, o, F, d, D); N = (0, s, 0); X = lambda u: (xW + u) if s > 0 else xE - u; y0 = yS if s > 0 else yN
        for i in range(n):
            h = hz[i]; B.leiste([(X(e * i), y0 - s * d / 2, 11.), (X(e * (i + .5)), y0 - s * d / 2, h + .1), (X(e * (i + 1)), y0 - s * d / 2, 11.)], d + .3, .16, 'blei', (0, 0, 1)); u = e * (i + .5)
            for z, w, hh, k in ((3. if not (i == 1 and s > 0) else 5.6, 2.5, 8.4 if not (i == 1 and s > 0) else 5.6, .2), (0, 1.7, 3.6, .25))[:2 if (i == 1 and s > 0) else 1]: B.leiste([(X(u + x), y0 + s * .02, z + v) for x, v in _bo_(w + 2 * k, hh + k)[1:]] + [(X(u - w / 2 - k), y0 + s * .02, z)], .32, .14, H, N)
            z0, hh = (5.6, 5.6) if (i == 1 and s > 0) else (3., 8.4)
            for x in (-.42, .42): B.leiste([(X(u + x), y0 - s * .5, z0), (X(u + x), y0 - s * .5, z0 + hh * .72)], .16, .2, H, N)
            for x in (-.83, 0, .83): B.leiste([(X(u + x - .4), y0 - s * .5, z0 + hh * .66), (X(u + x), y0 - s * .5, z0 + hh * .78), (X(u + x + .4), y0 - s * .5, z0 + hh * .66)], .14, .2, H, N)
            B.leiste([(X(u + .7 * math.cos(q)), y0 - s * .5, z0 + hh * .84 + .5 * math.sin(q)) for q in np.linspace(0, 2 * pi, 13)], .13, .2, H, N)
        for i in range(n + 1): B.strebe(X(min(L - .5, max(.5, e * i))), y0, N[:2], .95, [(0, 4., 1.5), (4., 9.6, 1.)], D, H)
        B.leiste([(X(0), y0 + s * .02, 2.4), (X(L), y0 + s * .02, 2.4)], .25, .16, H, N); B.leiste([(X(0), y0 + s * .02, .9), (X(L), y0 + s * .02, .9)], .3, .2, H, N)
    lang(1); lang(-1)
    # Ostseite: Stirnwände und fünfseitiger Chor ohne Dach
    B.loch((xE, yS), (xE, 4.6), 0, [(0, 0), (5., 0), (5., 12.6), (2.6, 14.6), (0, 11.)], [oeff(2.6, 3.4, 1.5, 6.4)], d, D); B.loch((xE, -4.2), (xE, yN), 0, [(0, 0), (5., 0), (5., 11.), (2.4, 13.6), (0, 12.)], [oeff(2.4, 3.4, 1.5, 6.4)], d, D)
    CH = [(xE, 4.6), (22.6, 4.4), (25.4, 2.), (25.4, -1.8), (22.6, -4.1), (xE, -4.2)]
    for a, b in zip(CH, CH[1:]):
        l = math.dist(a, b); B.loch(a, b, 0, [(0, 0), (l, 0), (l, 12.4), (0, 12.4)], [oeff(l / 2, 3.2, 1.7, 7.4)], .9, D); u = (np.array(b) - a) / l; nn = np.array([-u[1], u[0]]); P = lambda x, z, o=.02: (*(np.array(a) + u * x + nn * o), z); N = (*nn, 0)
        B.leiste([P(l / 2 + x, 3.2 + v) for x, v in _bo_(2.1, 7.6)[1:]] + [P(l / 2 - 1.05, 3.2)], .3, .14, H, N); B.leiste([P(l / 2, 3.2, -.4), P(l / 2, 9.4, -.4)], .15, .18, H, N); [B.leiste([P(l / 2 + k * .42 - .42, 8.2, -.4), P(l / 2 + k * .42, 9.3, -.4), P(l / 2 + k * .42 + .42, 8.2, -.4)], .13, .18, H, N) for k in (-1, 1)]
        for z, w in ((.9, .3), (2.6, .25), (12.3, .4)): B.leiste([P(0, z), P(l, z)], w, .18, H, N)
    for p in CH[1:-1]: B.strebe(*p, np.array(p) - [20., 0], .9, [(0, 4., 1.4), (4., 10., .9)], D, H)
    # ---- Westwand mit geschwungenen Schultern ----
    a, b = (xW + .1, yN), (xW + .1, yS); W = yS - yN; k = 10; sh = [(W * .5 - 5.9 - 3.4 * (1 - math.sin(t)), 16. + 10.4 * (1 - math.cos(t))) for t in np.linspace(0, pi / 2, k)]; P = [(0, 0), (W, 0), (W, 16.)] + [(W - x, z) for x, z in sh] + [(x, z) for x, z in sh[::-1]] + [(0, 16.)]
    B.loch(a, b, 0, P, [], 1.2, D)
    # ---- Turm ----
    cx, cy, h = -20.4, .1, 5.7; E = lambda q: [(cx - q, cy + q), (cx + q, cy + q), (cx + q, cy - q), (cx - q, cy - q)]
    def t1(i, l):
        m = l / 2; t = [ges(1.4), ges(9.4), ges(18.4)] + [auf(v, z, 1.3 - (j % 2) * .45, .55, H) for v in (.65, l - .65) for j, z in enumerate(np.arange(1.6, 25.6, .78))]
        t += [tuer(m, .3, 2.4, 5.4, 'b', 'holz'), bogen(m, .3, 2.4, 5.4, .35), bogen(m, .3, 2.4, 5.4, .8), fen(m, 11.4, 1.7, 4.6, 'b', 2, 4)] if i == 3 else [lam(m, 11., 2.6, 5., 'b'), bogen(m, 10.9, 2.6, 5.1, .3)] if i == 1 else [fen(m, 12., 1., 3., 'b', 2, 3)]
        return t + [lam(m, 20.4, 1.1, 2., 'r')]
    B.zug(E(h), 0, 26.4, D, t1); B.prisma(E(h + .3), 26.4, 26.9, H); B.prisma(E(h + .8), 26.9, 27.5, H); B.prisma(E(h + .3), 27.5, 28.1, H)
    q = h - .9; B.zug(E(q), 28., 36.4, H, lambda i, l: [auf(v, 28.2, .95, 7.2, H) for v in (.6, l - .6)] + [ges(29.), lam(l / 2, 29.8, 1.9, 4.6, 'b'), bogen(l / 2, 29.7, 1.9, 4.7, .3), bogen(l / 2, 29.7, 1.9, 4.7, .7)]); B.prisma(E(q + .3), 36.4, 36.8, H); B.prisma(E(q + .7), 36.8, 37.3, H)
    q = h - 1.5; B.zug(E(q), 37.2, 43.2, H, lambda i, l: [auf(v, 37.4, .8, 5.2, H) for v in (.5, l - .5)] + [ges(37.9), auf(l / 2, 38.1, 4.4, 4.6, 'dh')]); B.prisma(E(q + .3), 43.2, 43.6, H); B.prisma(E(q + .75), 43.6, 44.1, H); B.f([(*p, 44.1) for p in E(q + .75)], 'cu')
    for nn in ((0, 1, 0), (1, 0, 0), (0, -1, 0), (-1, 0, 0)): B.uhr((cx + nn[0] * (q + .06), cy + nn[1] * (q + .06), 40.4), nn, 1.7, 'uhrd', True, 'gold')
    for p in E(q + .1): B.dreh(*p, [(44.1, .3), (44.5, .32), (44.7, .2), (45.3, .34), (45.8, .22), (46.1, .04)], H, 8)
    K = 'cu'; B.dreh(cx, cy, [(44.1, 3.), (45.6, 2.9), (45.7, 3.2), (46., 3.2)], K, 8)      # offene Laterne: acht Doppelstützen
    for i in range(8):
        w = pi / 8 + i * pi / 4
        for r, g in ((2.55, .2), (1.75, .1)): x, y = cx + r * math.cos(w), cy + r * math.sin(w); B.stab((x, y, 46), (x, y, 53.2), g, K); B.dreh(x, y, [(46., g * 1.7), (46.4, g * 1.7), (46.5, g)], K, 8); B.dreh(x, y, [(52.7, g), (53., g * 1.8), (53.3, g * 1.8)], K, 8)
        v = w + pi / 4; A = [np.array([cx + 2.55 * math.cos(t), cy + 2.55 * math.sin(t)]) for t in (w, v)]; bo = [(*(A[0] + (A[1] - A[0]) * j / 8), 51.8 + 1.3 * math.sin(pi * j / 8) ** .6) for j in range(9)]; B.leiste(bo, .22, .2, K, (math.cos(w + pi / 8), math.sin(w + pi / 8), 0)); [B.leiste([(*A[0], z), (*A[1], z)], .08, .08, K) for z in (47.1, 46.5)]
    B.stab((cx, cy, 46), (cx, cy, 53), .45, 'iron'); B.dreh(cx, cy, [(53.2, 2.7), (53.5, 3.3), (53.9, 3.3), (54.3, 2.8), (55.2, 2.5), (56.2, 1.7), (56.8, .8), (57.3, .5), (58.2, .4), (58.6, .1)], K, 8); B.fahne(cx, cy, 58.4, 2., 'gold', True)
    # ---- Innenhof: Pflaster mit Linien, Kreuz und Skulptur ----
    B.f([(xW, yS - 1), (xE, yS - 1), (xE, yN + 1), (xW, yN + 1)][::1] and [(xW, yS - 1, .06), (xE, yS - 1, .06), (xE, yN + 1, .06), (xW, yN + 1, .06)], 'pave'); B.kasten(16., -2., 0, 2.6, 4., .5, 'st'); B.kasten(16.8, -.9, .5, .9, 1.8, 1., 'dh'); B.kasten(17.1, -.08, 1.5, .16, .16, 3.4, 'iron'); B.kasten(17.1, -.9, 3.7, .16, 1.8, .16, 'iron')
    figur(B, -11.4, -4.6, .06, 3.2, 'dh')
def _bo_(w, h):
    import modell; return modell._bo(w, h, 'g')
