# Heinz von Heiden Arena (Umbau 2003/04): Membrandach mit Druckring, zwei Ränge; Maße LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -.8
def bau(B):
    cx, cy, N = 1.5, 11.5, 96; R = 'zugs'
    def P(a, b, t, n=2.25, dx=0., dy=0.): c, s = math.cos(t), math.sin(t); return (cx + dx + a * math.copysign(abs(c) ** (2 / n), c), cy + dy + b * math.copysign(abs(s) ** (2 / n), s))
    T = np.linspace(0, 2 * pi, N + 1); nord = lambda t: max(0., -math.sin(t))      # Norden = kleines y = Haupttribüne auf dem Wall, höher
    def ring(f, g, mat, lit=0., inv=False, uv=None):      # Band zwischen zwei Kurven f(t), g(t) → (x, y, z)
        for i in range(N): q = [f(T[i]), f(T[i + 1]), g(T[i + 1]), g(T[i])]; B.f(q[::-1] if inv else q, mat, lit)
    def rohr(pts, r_, mat, n=4): [B.stab(tuple(p), tuple(q), r_, mat, n) for p, q in zip(pts, list(pts[1:]) + [pts[0]])]       # umlaufendes Rohr aus Stäben (runde Kanten kommen nicht in die Lichtkarte, flache Ringe wären dort riesig)
    K = lambda a, b, z, n=2.25: (lambda t: (*P(a, b, t, n), z(t) if callable(z) else z))
    # ---- Spielfeld ----
    x0, x1, y0, y1 = -51., 54., -22.5, 45.5; m = lambda x, y, z=.12: (x, y, z); B.f([(*P(66., 46.5, t, 3.2), .03) for t in T[:-1]][::-1], 'pave')
    for i in range(14): a, b = x0 - 3 + 111 / 14 * i, x0 - 3 + 111 / 14 * (i + 1); B.f([m(a, y1 + 3, .08), m(b, y1 + 3, .08), m(b, y0 - 3, .08), m(a, y0 - 3, .08)], 'rasen' if i % 2 else 'rasen2')
    L = lambda pts, zu=False: B.leiste([m(*p, .12 if abs(pts[1][0] - pts[0][0]) > abs(pts[1][1] - pts[0][1]) else .155) for p in pts], .22, .03, 'ws', None, zu); xm, ym = (x0 + x1) / 2, (y0 + y1) / 2; [L(q) for q in ([(x0, y0), (x1, y0)], [(x1, y0), (x1, y1)], [(x1, y1), (x0, y1)], [(x0, y1), (x0, y0)])]; L([(xm, y0), (xm, y1)]); L([(xm + 9.15 * math.cos(t), ym + 9.15 * math.sin(t)) for t in np.linspace(0, 2 * pi, 41)[:-1]], True); B.dreh(xm, ym, [(.12, .4), (.14, .35)], 'ws', 10)
    for s, x in ((1, x0), (-1, x1)):
        for d, w in ((16.5, 20.16), (5.5, 9.16)): [L(q) for q in ([(x, ym - w), (x + s * d, ym - w)], [(x + s * d, ym - w), (x + s * d, ym + w)], [(x + s * d, ym + w), (x, ym + w)])]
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
                q = mat if a0 < 80 else 'dark' if abs(m[0] - cx) < 66. else 'sg2' if j < k * .34 else 'ws' if j < k * .67 else 'dark'       # neue Sitze 2026: unten grün, oben an den Längsseiten schwarz, in den Kurven unten grün, Mitte weiß, oben schwarz
                sitz = lambda e: not (schrift and e + 1 in tj or schrift and e in tj); ge = min(.045, ti * .032); tf = min(1., (ti - .92) / ti) if sitz(j) else 1.; B.f([(*p1, zb), (*p0, zb), (*(p0 + (p3 - p0) * tf), zb - ge * tf), (*(p1 + (p2 - p1) * tf), zb - ge * tf)], 'rf' if sitz(j) else q)
                if j == 0 or gang_ or not sitz(j - 1): B.f([(*p1, za - .05), (*p0, za - .05), (*p0, zb), (*p1, zb)], q)       # sonst verdeckt die Lehne davor die Setzstufe       # Trittfläche mit Gefälle: sonst liegt jede Stufe als Ring in einer Ebene und die Lichtkarte wird zu hoch fürs Handy
                if gang_:          # Treppe: ganze und halbe Stufe als Block, etwas vor dem Rang
                    for y0, y1, z_ in ((-.05, ti, zb + .05), (-.05 - min(.5, ti * .45), -.05, (za + zb) / 2 + .03)):
                        fl([Q(-.6, y0, za), Q(.6, y0, za), Q(.6, y0, z_), Q(-.6, y0, z_)], 'be'); fl([Q(-.6, y0, z_), Q(.6, y0, z_), Q(.6, y1, z_), Q(-.6, y1, z_)], 'be'); [fl([Q(e, y0, za), Q(e, y1, za), Q(e, y1, z_), Q(e, y0, z_)], 'be') for e in (-.6, .6)]
                if sitz(j):      # Sitzreihe: durchgehende Schalen mit Lehne
                    for x0, x1 in (((-9, -.75), (.75, 9)) if gang_ else ((-9, 9),)):
                        y0, y1 = ti - .95, ti - .08; h0, h1, h2 = zb + .3, zb + .34, zb + max(.74, (z1 - z0) / k * 1.3); W_ = lambda x, y, z: Q(x, y, z) if abs(x) < 9 else (*((p1 + (p2 - p1) * y / ti) if x > 0 else (p0 + (p3 - p0) * y / ti)), z)      # an den Knicken stoßen die Reihen genau aneinander
                        xs = (x0, x1); pr = ((y0, zb - .03), (y0, h1), (y1, h1 - .02), (y1 + .06, h2)); V = [tuple(B.T(W_(x, y, z))) for x in xs for y, z in pr]       # Sitzschale als gerundetes Band
                        B.net.grid(V, [[4 * e + c, 4 * e + 4 + c, 4 * e + 5 + c, 4 * e + 1 + c] for e in (0,) for c in range(3)], q, [(e * 7., c * .4) for e in range(2) for c in range(4)], 0, True)
    TX[65.], TX[86.4] = (range(4, 9), 41.), (range(4, 12), 64.)
    B_ = K(64., 45.5, .05, 3.); ring(K(65., 46.5, 1.5, 3.), B_, 'be'); rang(65., 46.5, 1.5, 84., 66., 9.6, 13, 'sg2', None, 3., 2.6); ring(K(86.4, 68.6, 12.6, 2.6), K(86.4, 68.6, 9.6, 2.6), 'be'); ring(K(86.3, 68.5, 12.3, 2.6), K(86.3, 68.5, 10., 2.6), 'dark'); ring(K(84., 66., 9.55, 2.6), K(86.4, 68.6, 9.63, 2.6), 'be', 0., True)
    [B.f([(*P(86.2, 68.4, T[i], 2.6), 10.1), (*P(86.2, 68.4, T[i + 1], 2.6), 10.1), (*P(86.2, 68.4, T[i + 1], 2.6), 12.1), (*P(86.2, 68.4, T[i], 2.6), 12.1)][::-1], 'lant') for i in range(N) if 56 < i < 88 and i % 2]
    rang(86.4, 68.6, 12.6, 107., 90., 19.8, 15, 'scw', None, 2.6, 2.25)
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
    tribtext('H A N N O V E R  96', .67, 4, 8, 86.4, 68.6, 12.6, 107., 90., 19.8, 15, 2.6, 2.25); tribtext('HEINZ VON HEIDEN', .65, 4, 5, 65., 46.5, 1.5, 84., 66., 9.6, 13, 3., 2.6)
    # ---- Außenseite nach Fotos 2023–2025: offener Umgang unter dem Oberrang, Glasbrüstung unter der Dachkante, Osten mit drei Glasgeschossen ----
    ost = lambda i: 13 <= i <= 34; za = lambda a, z: K(a, a - 17., z); RB = lambda a, z0, z1, m, inv=False: ring(za(a, z0), za(a, z1), m, 0., inv)
    ring(K(88., 70.2, 11.6, 2.5), K(110.4, 93.4, 18.9), 'rf', 0., True)                          # Unterseite des Oberrangs
    ring(K(107., 90., 19.88), K(110.4, 93.4, 19.77), 'be', 0., True); RB(110.4, 18.9, 19.82, 'be', True)
    for z, h in ((21.75, .07), (20.02, .05)): rohr([za(110.25, z)(t) for t in T[:-1]], h, 'zugd', 6)
    for t in np.linspace(0, 2 * pi, 161)[:-1]: p = za(110.25, 19.9)(t); B.stab(p, (*p[:2], 21.75), .05, 'zugd', 3)
    [B.f([za(110.25, z)(t) for t, z in ((T[i], 20.1), (T[i + 1], 20.1), (T[i + 1], 21.1), (T[i], 21.1))][::d], 'gls2') for i in range(N) for d in (1, -1)]
    [ring(K(a_, a_ - 17., .32 - .3 * k / 5), K(a_ + 3.3, a_ - 13.7, .26 - .3 * k / 5 + .003), 'pave', 0., True) for k, a_ in enumerate((100., 103.3, 106.6, 109.9, 113.2))]      # Boden unter Dachkante und Umgang
    # Umgang: Rückwand dunkel mit erleuchteten Mundlöchern und Kiosken, Geschossdecke, schwarz-weiße Stützen
    for i in range(N):
        a, b = P(101., 84., T[i]), P(101., 84., T[i + 1]); L_ = math.dist(a, b)
        if not ost(i): B.wand(b, a, 0, 15.4, 'zugd', [auf(L_ / 2, .1, L_ - .8, 3.1, ('sgd', 'dark', 'ws', 'dark')[i % 4]), fen(L_ / 2, 3.4, L_ - .9, .9, 'r', 2, 1, 'zugd', 'hi' if i % 4 == 2 else 'dim' if i % 4 == 0 else 'off')] + ([fen(L_ / 2, 7.6, 3.4, 3., 'r', 3, 1, 'zugd', 'hi')] if i % 3 == 0 else []))
    def dw(i0, i1, z0, z1, a0, a1, m):       # Deckenring über einen Teil des Umfangs
        for i in range(i0, i1): q = i % N; c = [P(a, a - 17., T[k]) for a in (a0, a1) for k in (q, q + 1)]; B.f([(*c[0], z1 + .2), (*c[1], z1 + .2), (*c[3], z1), (*c[2], z1)], m); B.f([(*c[2], z0), (*c[3], z0), (*c[1], z0 + .2), (*c[0], z0 + .2)], m); B.f([(*c[2], z1), (*c[3], z1), (*c[3], z0), (*c[2], z0)], m)
        for i, d in ((i0, 1), (i1, -1)): u, v = P(a0, a0 - 17., T[i % N]), P(a1, a1 - 17., T[i % N]); B.f([(*u, z0), (*v, z0), (*v, z1), (*u, z1)][::d], m)
    dw(35, N + 13, 6.4, 6.95, 101., 109.6, 'be'); dw(13, 35, 11.9, 12.5, 101., 110.2, 'be')
    for i in range(35, N + 13):
        a, b = P(109.4, 92.4, T[i % N]), P(109.4, 92.4, T[i % N + 1]); [B.stab((*a, z), (*b, z), .045, 'zugd', 3) for z in (7.45, 8.0)]; B.f([(*a, 7.0), (*b, 7.0), (*b, 7.4), (*a, 7.4)], 'gls2'); B.f([(*b, 7.0), (*a, 7.0), (*a, 7.4), (*b, 7.4)], 'gls2')
        if i % 2 == 0: p = P(107.6, 90.6, T[i % N]); B.stab((*p, 0), (*p, 3.2), .32, 'scw', 10); B.stab((*p, 3.2), (*p, 6.45), .32, 'ws', 10); B.stab((*p, 6.9), (*p, 17.9), .28, 'be', 8)
    # Osten: drei Geschosse Glas zwischen den Brüstungsbändern, darüber zurückgesetzt die hellen Platten hinter dem Oberrang
    for i in range(13, 35):
        a, b = P(108.2, 91.2, T[i]), P(108.2, 91.2, T[i + 1]); L_ = math.dist(a, b); te = []
        for g, z in enumerate((.35, 4.15, 7.95)):
            for k in range(3):
                e = (L_ - .3) / 3; u = .15 + e * (k + .5); h = (i * 7 + k * 5 + g * 11) % 9; te += auf(u, z, e - .14, 1.15, ('fin-b', 'gls1', 'fin-b')[(i + k) % 3]) + fen(u, z + 1.25, e - .14, 2.1, 'r', 2, 1, 'zugd', 'hi' if h < 3 else 'dim' if h < 5 else 'off')
        B.wand(b, a, 0, 11.95, 'zugd', te); a, b = P(107., 90., T[i]), P(107., 90., T[i + 1]); L_ = math.dist(a, b); B.wand(b, a, 12.4, 17.8, 'be', [lin([(L_ * k / 2, 12.5), (L_ * k / 2, 17.7)]) for k in (0, 1)]  )
        for z in (13., 13.5): c, d = P(110., 93., T[i]), P(110., 93., T[i + 1]); B.stab((*c, z), (*d, z), .045, 'zugd', 3)
    for t in (T[13], T[35]): u, v = P(101., 84., t), P(108.2, 91.2, t); [B.f([(*u, 0), (*v, 0), (*v, 17.6), (*u, 14.6)][::d], 'be') for d in (1, -1)]
    # ---- Dach: äußere Membran, innerer Folienring, Fachwerke ----
    zo = lambda t: 22.4 + .8 * abs(math.sin(t)) + 1.4 * nord(t) * .5; zm = lambda t: 25.4 + 2.6 * abs(math.sin(t)) ** 1.5 + 1.2 * nord(t); zi = lambda t: 26.6 + 3. * abs(math.sin(t)) ** 1.5 + 1.6 * nord(t)
    A, M, I = K(114., 97., zo), K(88., 71., zm, 2.35), K(66.6, 47.2, zi, 2.8)
    ring(A, M, 'mem', 0., True); ring(M, I, 'glm', 0., True); ring(lambda t: tuple(np.array(I(t)) - [0, 0, .2]), lambda t: tuple(np.array(M(t)) - [0, 0, .2]), 'rf', 0., True); ring(lambda t: tuple(np.array(M(t)) - [0, 0, .35]), lambda t: tuple(np.array(A(t)) - [0, 0, .35]), 'rf', 0., True)       # Untersicht: dunkles Trapezblech
    ring(lambda t: tuple(np.array(A(t)) + [0, 0, .5]), lambda t: tuple(np.array(A(t)) - [0, 0, 1.]), 'zugs', 0., True)
    mix_ = lambda f, g, s: (lambda t: tuple(np.array(f(t)) * (1 - s) + np.array(g(t)) * s + [0, 0, .06]))
    for s in np.linspace(0, 1, 8): f = mix_(M, I, s); rohr([f(t) for t in T[:-1]], .13, R, 3)
    for t in T[:-1]: B.leiste([mix_(M, I, 0)(t), mix_(M, I, 1)(t)], .24, .12, R)       # genau auf den Nähten der Folienfelder, sonst bleiben dort Spalten offen
    for t in T[1:-1:2]: B.leiste([mix_(A, M, 0)(t), mix_(A, M, 1)(t)], .16, .07, 'mem')       # Naht der Membran
    for t in np.linspace(0, 2 * pi, 49)[:-1]:
        B.leiste([mix_(A, M, 0)(t), mix_(A, M, 1)(t)], .22, .14, 'zugd'); a, b = np.array(I(t)), np.array(M(t)); c = np.array(A(t)); B.stab(tuple(a - [0, 0, .4]), tuple(b - [0, 0, 3.4]), .16, R, 6); B.stab(tuple(b - [0, 0, 3.4]), tuple(c - [0, 0, 1.4]), .2, R, 6); B.stab(tuple(b), tuple(b - [0, 0, 3.4]), .12, R, 5)
        d = (a + b) / 2; B.stab(tuple(d - [0, 0, .1]), tuple((a + b) / 2 - [0, 0, 1.9]), .08, R, 5)
    rohr([np.array(I(t)) - [0, 0, .4] for t in T[:-1]], .27, R, 7); rohr([np.array(M(t)) - [0, 0, 3.4] for t in T[:-1]], .22, R, 7)
    for i, t in enumerate(np.linspace(0, 2 * pi, 145)[:-1]):
        if abs(math.sin(t)) > .32: p = np.array(I(t)); u = np.array(I(t + .02)) - p; u /= np.linalg.norm(u[:2]); n = np.array([cx, cy]) - p[:2]; n /= np.linalg.norm(n); q = p + [n[0] * .5, n[1] * .5, -.7]; B.f([tuple(q - u * .55), tuple(q + u * .55), tuple(q + u * .55 - [0, 0, .7]), tuple(q - u * .55 - [0, 0, .7])], 'scheinw'); B.f([tuple(q - u * .55 - [0, 0, .7]), tuple(q + u * .55 - [0, 0, .7]), tuple(q + u * .55), tuple(q - u * .55)], 'scheinw')
    # ---- Druckring auf Pylonen, Abspannung ----
    zr = lambda t: 28. + 1.6 * abs(math.sin(t)) + 5.6 * nord(t) ** 1.4; D = K(119.5, 102.5, zr); rohr([D(t) for t in np.linspace(0, 2 * pi, 121)[:-1]], .5, 'mem', 9); n = 30
    ro = [np.array(A(t)) + [0, 0, -.25] for t in np.linspace(0, 2 * pi, 121)]; [B.stab(tuple(p), tuple(q), .55, 'mem', 9) for p, q in zip(ro, ro[1:])]       # Randrohr der Dachkante
    for i in range(n):
        t = 2 * pi * i / n; p, f = np.array(D(t)), np.array(A(t)); B.stab((*f[:2], 0.), tuple(f - [0, 0, .3]), .46, 'mem', 11); B.stab(tuple(f + [0, 0, .1]), tuple(p), .36, 'mem', 9); w = 2 * pi / n
        for s in (-.5, .5): B.stab(tuple(p + [0, 0, .2]), tuple(np.array(M(t + s * w)) + [0, 0, .1]), .075, 'zugd', 3); B.stab(tuple(p), tuple(np.array(A(t + s * 2 * w)) * .5 + np.array(D(t + s * 2 * w)) * .5 if False else np.array(A(t + s * 1.0 * w)) + [0, 0, .2]), .05, 'zugd', 3)
    # Anzeigetafeln, Haupteingang, Schriftzug
    for t in (pi * .985 + .32, pi * 2.015 - .32): p = np.array(P(80., 62., t, 2.5)); n = np.array([cx, cy]) - p; n /= np.linalg.norm(n); u = np.array([-n[1], n[0]]); [B.f([(*(p - u * 5 * s), 17.), (*(p + u * 5 * s), 17.), (*(p + u * 5 * s), 22.4), (*(p - u * 5 * s), 22.4)], 'dbt') for s in (1, -1)]; B.leiste([(*(p - u * 5), 17.), (*(p + u * 5), 17.), (*(p + u * 5), 22.4), (*(p - u * 5), 22.4)], .3, .3, 'dark', (*n, 0), True); [B.stab((*(p + u * 4. * s), 22.4), (*(p + u * 4. * s), 27.4), .12, R, 6) for s in (-1, 1)]; B.schrift((*(p + n * .1), 18.6), n, 2.2, '96 : 0', 'ltr', 1., 'sans', .05)
    y1 = cy + 100.6; B.kasten(cx - 11., cy + 88., 0, 22., 11.6, 12.9, 'zugd', 'rf'); [B.kasten(cx + v * 10.97 - .06, cy + 99.5, 0, .12, 1.12, 6.4, 'zugd') for v in (-1, 1)]; B.wand((cx - 11.04, y1), (cx + 11.04, y1), 0, 6.3, 'zugd', [lambda L: [t for i in range(8) for z in (.2, 3.3) for t in fen(L * (i + .5) / 8, z, L / 8 - .2, 2.7, 'r', 2, 1, R, 'hi')]]); B.kasten(cx - 11.3, cy + 96., 6.3, 22.6, 5.2, 6.4, 'be'); B.kasten(cx - 11.5, cy + 95.9, 12.7, 23., 5.5, .3, 'zugd')
    B.kasten(cx - 6.5, cy + 90., 12.9, 5.4, 5., 3.2, 'be'); B.kasten(cx + 1.6, cy + 90., 12.9, 5.4, 5., 3.2, 'be'); ys = cy + 101.2
    B.f([(cx + 2.35 * math.cos(q), ys + .08, 9.5 + 2.35 * math.sin(q)) for q in np.linspace(0, 2 * pi, 37)[:-1]], 'scw'); B.f([(cx + 2.1 * math.cos(q), ys + .13, 9.5 + 2.1 * math.sin(q)) for q in np.linspace(0, 2 * pi, 37)[:-1]], 'sg2'); B.leiste([(cx + 2.22 * math.cos(q), ys + .06, 9.5 + 2.22 * math.sin(q)) for q in np.linspace(0, 2 * pi, 37)[:-1]], .26, .16, 'scw', (0, 1, 0), True); B.schrift((cx, ys + .1, 8.6), (0, 1), 1.8, '96', 'ws', 0., 'sans', .12)
    for v in (-1, 1): B.schrift((cx + v * 6.7, ys + .02, 9.25), (0, 1), .56, 'HEINZ VON HEIDEN', 'dbr', 1., 'sans', .12)
    B.f([(cx - 3., y1 + 9., .08), (cx + 3., y1 + 9., .08), (cx + 3., y1, .3), (cx - 3., y1, .3)], 'be')
    def leuchtschrift(t, br):       # rote Buchstaben auf einem Gestell über der Dachkante
        p = np.array(P(107.5, 90.5, t)); e = 1e-3; u = np.array(P(107.5, 90.5, t + e)) - P(107.5, 90.5, t - e); u /= np.linalg.norm(u); g = np.array([-u[1], u[0]]); g = g if g @ (p - [cx, cy]) > 0 else -g; z0 = 24.9; X = lambda x, y, z: (*(p + u * x + g * y), z)
        B.schrift(X(0, 0, z0 + 1.75), g, 3.1, 'HEINZ VON HEIDEN', 'dbr', 1., 'sans', .35); B.schrift(X(0, 0, z0 + .3), g, 1.05, 'A R E N A', 'dbr', 1., 'sans', .3)
        for z in (z0 + 1.55, z0 + 4.6): B.leiste([X(-br, -.18, z), X(br, -.18, z)], .12, .12, R, (*g, 0))
        for x in np.linspace(-br, br, 9): B.stab(X(x, -.25, z0 - 2.2), X(x, -.25, z0 + 4.6), .07, R, 5); B.stab(X(x, -3.2, z0 - 1.2), X(x, -.25, z0 + 3.4), .05, R, 4)
    leuchtschrift(pi / 2, 16.5); leuchtschrift(.50, 16.5)
    def block(t, text=True):       # Kasten auf Stelzen mit Banner
        p = np.array(P(116.5, 99.5, t)); e = 1e-3; u = np.array(P(110., 93., t + e)) - P(110., 93., t - e); u /= np.linalg.norm(u); g = np.array([-u[1], u[0]]); g = g if g @ (p - [cx, cy]) > 0 else -g; u = np.array([g[1], -g[0]]); B.system(*p, math.atan2(-g[0], g[1]) if False else math.atan2(g[1], g[0]) - pi / 2)
        B.kasten(-6.5, -7., 4.6, 13., 8., 5.6, 'zugd', 'rf', 'zugd'); B.kasten(-6.9, -7.3, 10.2, 13.8, 8.7, .45, 'be', 'rf', 'be'); [B.stab((x, y, 0), (x, y, 4.65), .22, 'mem', 8) for x in (-6., 0., 6.) for y in (-6.4, .5)]
        B.f([(-6.3, 1.06, 4.8), (6.3, 1.06, 4.8), (6.3, 1.06, 10.), (-6.3, 1.06, 10.)], 'hex:8a4a45'); B.f([(-6.3, 1.09, 4.8), (6.3, 1.09, 4.8), (6.3, 1.09, 5.6), (-6.3, 1.09, 5.6)], 'sg2'); B.schrift((0, 1.05, 7.1), (0, 1), 1.0, 'HEINZ VON HEIDEN', 'ws', 0., 'sans', .1); B.system()
    for t in (pi / 2 - .72, pi / 2 + .72, .34, -.42): block(t)
def _dt(P, a, b, t, n): e = 1e-3; return .75 * 2 * e / max(1e-4, math.dist(P(a, b, t + e, n), P(a, b, t - e, n))) if abs(math.sin(2 * t)) > .02 else .75 / max(a, b) * .35
