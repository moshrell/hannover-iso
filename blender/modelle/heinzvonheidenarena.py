# Heinz von Heiden Arena (Umbau 2003/04): Membrandach mit Druckring, zwei Ränge; Maße LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -.8
def bau(B):
    cx, cy, N = 1.5, 11.5, 96; R = 'zugs'
    def P(a, b, t, n=2.25, dx=0., dy=0.): c, s = math.cos(t), math.sin(t); return (cx + dx + a * math.copysign(abs(c) ** (2 / n), c), cy + dy + b * math.copysign(abs(s) ** (2 / n), s))
    T = np.linspace(0, 2 * pi, N + 1); nord = lambda t: max(0., -math.sin(t))      # Norden = kleines y = Haupttribüne auf dem Wall, höher
    def ring(f, g, mat, lit=0., inv=False, uv=None):      # Band zwischen zwei Kurven f(t), g(t) → (x, y, z)
        for i in range(N): q = [f(T[i]), f(T[i + 1]), g(T[i + 1]), g(T[i])]; B.f(q[::-1] if inv else q, mat, lit)
    K = lambda a, b, z, n=2.25: (lambda t: (*P(a, b, t, n), z(t) if callable(z) else z))
    # ---- Spielfeld ----
    x0, x1, y0, y1 = -51., 54., -22.5, 45.5; m = lambda x, y, z=.12: (x, y, z); B.f([(*P(66., 46.5, t, 3.2), .03) for t in T[:-1]][::-1], 'pave')
    for i in range(14): a, b = x0 - 3 + 111 / 14 * i, x0 - 3 + 111 / 14 * (i + 1); B.f([m(a, y1 + 3, .08), m(b, y1 + 3, .08), m(b, y0 - 3, .08), m(a, y0 - 3, .08)], 'rasen' if i % 2 else 'rasen2')
    L = lambda pts, zu=False: B.leiste([m(*p) for p in pts], .22, .03, 'ws', None, zu); xm, ym = (x0 + x1) / 2, (y0 + y1) / 2; L([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], True); L([(xm, y0), (xm, y1)]); L([(xm + 9.15 * math.cos(t), ym + 9.15 * math.sin(t)) for t in np.linspace(0, 2 * pi, 41)[:-1]], True); B.dreh(xm, ym, [(.12, .4), (.14, .35)], 'ws', 10)
    for s, x in ((1, x0), (-1, x1)):
        for d, w in ((16.5, 20.16), (5.5, 9.16)): L([(x, ym - w), (x + s * d, ym - w), (x + s * d, ym + w), (x, ym + w)])
        L([(x + s * 11 + s * 9.15 * math.cos(t), ym + 9.15 * math.sin(t)) for t in np.linspace(-.92, .92, 13)]); g = [(x, ym - 3.66), (x, ym + 3.66)]; B.leiste([(*g[0], 0), (*g[0], 2.44), (*g[1], 2.44), (*g[1], 0)], .14, .14, 'ws', (s, 0, 0)); [B.leiste([(*p, 2.4), (x - s * 2., p[1], 1.9), (x - s * 2., p[1], 0)], .05, .05, R, (0, 1, 0)) for p in g]
    for y, z in ((y0 - 4.6, 1.), (y1 + 4.6, 1.)): [B.kasten(x0 + 2 + 10.2 * i, y - .1, .05, 9.8, .2, z, ('lgr', 'dark', 'ws', 'dbr')[i % 4]) for i in range(10)]
    for x in (x0 - 5.4, x1 + 5.4): [B.kasten(x - .1, y0 + 2 + 9.4 * i, .05, .2, 9., 1., ('dark', 'lgr', 'dark', 'ws')[i % 4]) for i in range(7)]
    for x in (-16., 12.): B.kasten(x, y1 + 5.4, .05, 9., 2., .3, 'be'); B.kasten(x, y1 + 6.8, .3, 9., .5, 1.9, 'glh')
    # ---- Ränge: Stufen als Ringe, grüne Schalen, Treppen, Schriftzüge ----
    TX = {}       # Schriftfelder: Rang → (Stufen, halbe Breite), dort keine Treppen und keine Sitzreihen
    def rang(a0, b0, z0, a1, b1, z1, k, mat, hell, na, nb, gang=16):
        fl = lambda q, m: B.net.face([B.T(p) for p in q], m); st = N // gang; tj, tb = TX.get(a0, ((), 0.))
        for j in range(k):
            s, r = j / k, (j + 1) / k; f = lambda q: (a0 + (a1 - a0) * q, b0 + (b1 - b0) * q); za = z0 + (z1 - z0) * s ** 1.12; zb = z0 + (z1 - z0) * r ** 1.12; (a, b), (c, d) = f(s), f(r); n, n2 = na + (nb - na) * s, na + (nb - na) * r
            for i in range(N):
                t0, t1 = T[i], T[i + 1]; q = mat if (i // st) % 2 or hell is None else hell; p0, p1, p2, p3 = (np.array(v) for v in (P(a, b, t0, n), P(a, b, t1, n), P(c, d, t1, n2), P(c, d, t0, n2)))
                u = (p1 - p0) / np.linalg.norm(p1 - p0); m = (p0 + p1) / 2; g = np.array([-u[1], u[0]]); g = g if g @ ((p2 + p3) / 2 - m) > 0 else -g; ti = np.linalg.norm((p2 + p3) / 2 - m); Q = lambda x, y, z: (*(m + u * x + g * y), z); L = np.linalg.norm(p1 - p0)
                schrift = m[1] < cy and abs(m[0] - cx) < tb; gang_ = i % st == st // 2 and not schrift
                q = 'scw' if schrift and a0 > 80 else q       # hinter HANNOVER 96 durchgehend schwarze Sitze
                B.f([(*p1, za), (*p0, za), (*p0, zb), (*p1, zb)], q); B.f([(*p1, zb), (*p0, zb), (*p3, zb), (*p2, zb)], q)
                if gang_:          # Treppe: ganze und halbe Stufe als Block, etwas vor dem Rang
                    for y0, y1, z_ in ((-.05, ti, zb + .05), (-.05 - min(.5, ti * .45), -.05, (za + zb) / 2 + .03)):
                        fl([Q(-.6, y0, za), Q(.6, y0, za), Q(.6, y0, z_), Q(-.6, y0, z_)], 'be'); fl([Q(-.6, y0, z_), Q(.6, y0, z_), Q(.6, y1, z_), Q(-.6, y1, z_)], 'be'); [fl([Q(e, y0, za), Q(e, y1, za), Q(e, y1, z_), Q(e, y0, z_)], 'be') for e in (-.6, .6)]
                if not (schrift and j + 1 in tj or schrift and j in tj):      # Sitzreihe: durchgehende Schalen mit Lehne
                    for x0, x1 in (((-9, -.75), (.75, 9)) if gang_ else ((-9, 9),)):
                        y0, y1 = ti * .52, ti * .52 + .42; h0, h1, h2 = zb + .3, zb + .34, zb + .72; W_ = lambda x, y, z: Q(x, y, z) if abs(x) < 9 else (*((p1 + (p2 - p1) * y / ti) if x > 0 else (p0 + (p3 - p0) * y / ti)), z)      # an den Knicken stoßen die Reihen genau aneinander
                        fl([W_(x0, y0, h0), W_(x1, y0, h0), W_(x1, y0, h1), W_(x0, y0, h1)], q); fl([W_(x0, y0, h1), W_(x1, y0, h1), W_(x1, y1, h1), W_(x0, y1, h1)], q); fl([W_(x0, y1, zb), W_(x1, y1, zb), W_(x1, y1 + .06, h2), W_(x0, y1 + .06, h2)], q)
    TX[65.], TX[86.4] = (range(4, 9), 39.), (range(5, 11), 45.)
    B_ = K(64., 45.5, .05, 3.); ring(K(65., 46.5, 1.5, 3.), B_, 'be'); rang(65., 46.5, 1.5, 84., 66., 9.6, 13, 'sgr', 'sg2', 3., 2.6); ring(K(86.4, 68.6, 12.6, 2.6), K(86.4, 68.6, 9.6, 2.6), 'be'); ring(K(86.3, 68.5, 12.3, 2.6), K(86.3, 68.5, 10., 2.6), 'dark'); ring(K(84., 66., 9.6, 2.6), K(86.4, 68.6, 9.6, 2.6), 'be', 0., True)
    [B.f([(*P(86.2, 68.4, T[i], 2.6), 10.1), (*P(86.2, 68.4, T[i + 1], 2.6), 10.1), (*P(86.2, 68.4, T[i + 1], 2.6), 12.1), (*P(86.2, 68.4, T[i], 2.6), 12.1)][::-1], 'lant') for i in range(N) if 56 < i < 88 and i % 2]
    rang(86.4, 68.6, 12.6, 107., 90., 21.6, 15, 'scw', 'sgd', 2.6, 2.25)
    def tribtext(t, eng, j0, hs, a0, b0, z0, a1, b1, z1, k, na, nb):       # weiße Sitze: Buchstaben folgen den Stufen der Nordtribüne (Setz- und Trittstufe), j0 = erste Stufe, hs = Höhe in Stufen
        from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties; import shapely.affinity as sa; G = sg.Polygon(); f = lambda q: (a0 + (a1 - a0) * q, b0 + (b1 - b0) * q); zz = lambda q: z0 + (z1 - z0) * q ** 1.12
        for p in TextPath((0, 0), t, size=100, prop=FontProperties(family='DejaVu Sans', weight='bold')).to_polygons(): G = G.symmetric_difference(sg.Polygon(p).buffer(0))
        e = [(zz((j + 1) / k) - zz(j / k), f((j + 1) / k)[1] - f(j / k)[1]) for j in range(k)]; hoch = sum(math.hypot(*e[j]) for j in range(j0, j0 + hs)); q = hoch / 72.9; m = (G.bounds[0] + G.bounds[2]) / 2; G = sa.affine_transform(G.simplify(.5), [q * eng, 0, 0, hs / 72.9, -m * q * eng, 0])
        tn = np.linspace(pi, 2 * pi, 241); yk = lambda a, b, n: (lambda x, C=np.array([P(a, b, w, n) for w in T if pi - .01 <= w <= 2 * pi + .01]): float(np.interp(x, C[:, 0], C[:, 1])))
        for i in range(hs):
            j = j0 + i; vo, hi_ = yk(*f(j / k), na + (nb - na) * j / k), yk(*f((j + 1) / k), na + (nb - na) * (j + 1) / k); za, zb = zz(j / k), zz((j + 1) / k); w = e[j][0] / sum(e[j])
            for u0, u1, art in ((0, w, 0), (w, 1, 1)):
                C = G.intersection(sg.box(-200, i + u0, 200, i + u1))
                for g in (C.geoms if hasattr(C, 'geoms') else [C]):
                    if g.geom_type != 'Polygon' or g.area < 1e-4: continue
                    for V, Tr, _ in felder(sa.scale(g, 1, 1, origin=(0, 0))):
                        A = []
                        for x, v in V:
                            r = min(1, max(0, (v - i - u0) / (u1 - u0))); X = cx + x; yv = vo(X)
                            A.append((X, yv + .06, za + (zb - za) * r + .02) if not art else (X, yv + (hi_(X) - yv) * r, zb + .06))
                        for d in Tr: B.f([A[c] for c in d], 'ws')
    tribtext('HANNOVER 96', .86, 5, 6, 86.4, 68.6, 12.6, 107., 90., 21.6, 15, 2.6, 2.25); tribtext('HEINZ VON HEIDEN', .62, 4, 5, 65., 46.5, 1.5, 84., 66., 9.6, 13, 3., 2.6)
    # ---- Außenhaut: Betonstützen, Umgang, Glasfronten ----
    za = lambda t: 22.2 + 1.2 * abs(math.sin(t))
    for i in range(N):
        a, b = P(111., 94., T[i]), P(111., 94., T[i + 1]); sued = 10 < i < 38; L_ = math.dist(a, b)
        B.wand(b, a, 0, 13.6, 'be' if not sued else 'zugd', [ges(4.2), ges(8.8), ges(13.2)] + ([q for z in (.4, 4.6, 9.2) for q in fen(L_ / 2, z, L_ - .5, 3.5, 'r', 3, 2, R, 'hi' if (i + int(z)) % 3 else 'dim')] if sued else fen(L_ / 2, 4.8, L_ * .6, 3.2, 'r', 2, 2, R) + (tuer(L_ / 2, .1, 3.6, 3.2, 'r', 'zugd') if i % 3 == 0 else [])))
        c, d = P(111.4, 94.4, T[i]), P(107., 90., T[i]); B.stab((*c, 0), (*c, 13.6), .35, 'be', 8); B.leiste([(*c, 13.4), (*P(112.6, 95.6, T[i]), za(T[i]) - 1.4)], .5, .5, 'be', (0, 0, -1))
    ring(K(111.6, 94.6, 13.6), K(107., 90., 21.6), 'be'); ring(K(113.2, 96.2, 5.), K(110.8, 93.8, 5.), 'be', 0., True); ring(K(113.2, 96.2, 4.6), K(113.2, 96.2, 6.2), 'be')
    # ---- Dach: äußere Membran, innerer Folienring, Fachwerke ----
    zo = lambda t: 22.4 + .8 * abs(math.sin(t)) + 1.4 * nord(t) * .5; zm = lambda t: 25.4 + 2.6 * abs(math.sin(t)) ** 1.5 + 1.2 * nord(t); zi = lambda t: 26.6 + 3. * abs(math.sin(t)) ** 1.5 + 1.6 * nord(t)
    A, M, I = K(114., 97., zo), K(88., 71., zm, 2.35), K(66.6, 47.2, zi, 2.8)
    ring(A, M, 'mem', 0., True); ring(M, I, 'glm', 0., True); ring(lambda t: tuple(np.array(M(t)) - [0, 0, .35]), lambda t: tuple(np.array(A(t)) - [0, 0, .35]), 'mem', 0., True); ring(lambda t: tuple(np.array(I(t)) - [0, 0, .3]), lambda t: tuple(np.array(M(t)) - [0, 0, .3]), 'glm', 0., True)
    ring(lambda t: tuple(np.array(A(t)) + [0, 0, .5]), lambda t: tuple(np.array(A(t)) - [0, 0, 1.]), 'zugs', 0., True)
    mix_ = lambda f, g, s: (lambda t: tuple(np.array(f(t)) * (1 - s) + np.array(g(t)) * s + [0, 0, .06]))
    for s in np.linspace(0, 1, 8): f = mix_(M, I, s); B.leiste([f(t) for t in T[:-1]], .16, .1, R, None, True)
    for t in np.linspace(0, 2 * pi, 121)[:-1]: B.leiste([mix_(M, I, 0)(t), mix_(M, I, 1)(t)], .12, .1, R)
    for t in np.linspace(0, 2 * pi, 49)[:-1]:
        B.leiste([mix_(A, M, 0)(t), mix_(A, M, 1)(t)], .22, .14, 'zugd'); a, b = np.array(I(t)), np.array(M(t)); c = np.array(A(t)); B.stab(tuple(a - [0, 0, .4]), tuple(b - [0, 0, 3.4]), .16, R, 6); B.stab(tuple(b - [0, 0, 3.4]), tuple(c - [0, 0, 1.4]), .2, R, 6); B.stab(tuple(b), tuple(b - [0, 0, 3.4]), .12, R, 5)
        d = (a + b) / 2; B.stab(tuple(d - [0, 0, .1]), tuple((a + b) / 2 - [0, 0, 1.9]), .08, R, 5)
    B.leiste([tuple(np.array(I(t)) - [0, 0, .5]) for t in T[:-1]], .5, .5, R, None, True); B.leiste([tuple(np.array(M(t)) - [0, 0, 3.4]) for t in T[:-1]], .4, .4, R, None, True)
    for i, t in enumerate(np.linspace(0, 2 * pi, 145)[:-1]):
        if abs(math.sin(t)) > .32: p = np.array(I(t)); u = np.array(I(t + .02)) - p; u /= np.linalg.norm(u[:2]); n = np.array([cx, cy]) - p[:2]; n /= np.linalg.norm(n); q = p + [n[0] * .5, n[1] * .5, -.7]; B.f([tuple(q - u * .55), tuple(q + u * .55), tuple(q + u * .55 - [0, 0, .7]), tuple(q - u * .55 - [0, 0, .7])], 'scheinw'); B.f([tuple(q - u * .55 - [0, 0, .7]), tuple(q + u * .55 - [0, 0, .7]), tuple(q + u * .55), tuple(q - u * .55)], 'scheinw')
    # ---- Druckring auf Pylonen, Abspannung ----
    zr = lambda t: 28. + 1.6 * abs(math.sin(t)) + 5.6 * nord(t) ** 1.4; D = K(118.5, 101.5, zr); B.leiste([D(t) for t in np.linspace(0, 2 * pi, 145)[:-1]], 1., 1., 'mem', None, True); n = 36
    for i in range(n):
        t = 2 * pi * (i + .5) / n; p, q = np.array(D(t)), np.array((*P(116.5, 99.5, t), 0.)); B.stab(tuple(q), tuple(p), .38, 'mem', 9); w = 2 * pi / n
        for s in (-.5, .5): B.stab(tuple(p + [0, 0, .5]), tuple(np.array(M(t + s * w)) + [0, 0, .1]), .1, R, 5)
        B.stab(tuple(p + [0, 0, .4]), tuple(np.array(mix_(A, M, .45)(t)) + [0, 0, .1]), .09, R, 5); B.stab(tuple(np.array(A(t))), tuple(p - [0, 0, 1.]), .12, R, 5)
    # Anzeigetafeln, Haupteingang, Schriftzug
    for t in (pi * .985 + .32, pi * 2.015 - .32): p = np.array(P(80., 62., t, 2.5)); n = np.array([cx, cy]) - p; n /= np.linalg.norm(n); u = np.array([-n[1], n[0]]); [B.f([(*(p - u * 5 * s), 17.), (*(p + u * 5 * s), 17.), (*(p + u * 5 * s), 22.4), (*(p - u * 5 * s), 22.4)], 'dbt') for s in (1, -1)]; B.leiste([(*(p - u * 5), 17.), (*(p + u * 5), 17.), (*(p + u * 5), 22.4), (*(p - u * 5), 22.4)], .3, .3, 'dark', (*n, 0), True); [B.stab((*(p + u * 4. * s), 22.4), (*(p + u * 4. * s), 27.4), .12, R, 6) for s in (-1, 1)]; B.schrift((*(p + n * .1), 18.6), n, 2.2, '96 : 0', 'ltr', 1., 'sans', .05)
    B.kasten(cx - 13., cy + 93., 0, 26., 8., 8.6, 'glb2', 'rf'); B.wand((cx - 13.02, cy + 101.04), (cx + 13.02, cy + 101.04), 0, 8.6, 'zugd', [lambda L: [t for i in range(9) for z in (.2, 4.4) for t in fen(L * (i + .5) / 9, z, L / 9 - .2, 3.7, 'r', 2, 2, R, 'hi')]]); B.kasten(cx - 12.6, cy + 100.3, 8.5, 25.2, .7, 2.9, 'ws'); B.schrift((cx, cy + 101., 9.4), (0, 1), 1.12, 'HEINZ VON HEIDEN ARENA', 'lgr', 1., 'sans', .1)      # Schild auf der Vorderkante
    for s in (-1, 1): x_ = cx + s * 34.; E = [(x_ - 5., cy + 95.), (x_ + 5., cy + 95.), (x_ + 5., cy + 86.), (x_ - 5., cy + 86.)]; B.zug(E, 0, 6., 'be', lambda i, L: [ges(.5), ges(5.7)] + (tuer(L * .25, .1, 2.2, 2.6, 'r', 'zugd') + fen(L * .68, 1.2, 3.6, 1.6, 'r', 3, 1, R) + fen(L / 2, 4., 8., 1.1, 'r', 5, 1, R) if i == 0 else [])); B.f([(*p, 6.) for p in E], 'rf')
def _dt(P, a, b, t, n): e = 1e-3; return .75 * 2 * e / max(1e-4, math.dist(P(a, b, t + e, n), P(a, b, t - e, n))) if abs(math.sin(2 * t)) > .02 else .75 / max(a, b) * .35
