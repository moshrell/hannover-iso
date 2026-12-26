# Anzeiger-Hochhaus (Höger, 1927/28): Klinkerexpressionismus, Kupferkuppel; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons, Google Earth)
from modell import *
BLICK = 1.05
def kern(B, x0, x1, y0, y1, z0, z1):       # lichtdichter Kern hinter den Fenstern
    Q = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]
    for i in range(4): a, b = Q[i], Q[(i + 1) % 4]; B.net.face([B.T(p) for p in ((*a, z0), (*b, z0), (*b, z1), (*a, z1))], 'dark')
    for z in (z0, z1): B.net.face([B.T((*p, z)) for p in Q], 'dark')
def buchstabe(ch, w, h, t):       # schmale Leuchtbuchstaben der 20er Jahre als Strichzug, Ursprung unten Mitte
    l, r = -w / 2 + t / 2, w / 2 - t / 2; o, u = h - t / 2, t / 2; m = h * .5; k = w * .3
    rund = lambda P: sg.LineString(P)
    Z = {'A': [[(l, 0), (l, o - k), (l + k * .8, o), (r - k * .8, o), (r, o - k), (r, 0)], [(l, h * .3), (r, h * .3)]], 'N': [[(l, 0), (l, h)], [(l, h - t * .7), (r, t * .7)], [(r, 0), (r, h)]], 'Z': [[(l - t / 2, o), (r, o), (l, u), (r + t / 2, u)]],
         'E': [[(r + t / 2, o), (l, o), (l, u), (r + t / 2, u)], [(l, m), (r, m)]], 'I': [[(0, 0), (0, h)]], 'G': [[(r, h * .72), (r, o - k * .7), (r - k * .7, o), (l + k * .7, o), (l, o - k * .7), (l, u + k * .7), (l + k * .7, u), (r - k * .7, u), (r, u + k * .7), (r, h * .42), (0, h * .42)]],
         'R': [[(l, 0), (l, o), (r - k * .6, o), (r, o - k * .7), (r, h * .52), (r - k * .6, h * .42), (l, h * .42)], [(0, h * .42), (r, 0)]]}[ch]
    return so.unary_union([rund(P).buffer(t / 2, cap_style=2, join_style=2, mitre_limit=2.) for P in Z]).intersection(sg.box(-w, 0, w, h))
def bau(B):
    D, K, G = 'kl', 'cu', 'be'; X, Y0, Y1, XA = 11.4, -12.2, 12.4, 16.1; n = 10; e = 2 * X / n; Z = [7.55 + 3.71 * i for i in range(7)]; top = 38.4; ZP = 7.4; FH = 2.42      # Achse 2,28 m, sieben Reihen, ZP = Oberkante der Portalzone
    def pfeiler(a, b, k, z0, z1, neon=False, spitz=1.2, ohne=(), tief=1.4):       # dreieckige Klinkerpfeiler mit Zackenreihen und dachförmiger Spitze, die über die Brüstung nach hinten läuft
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]])
        for i in range(k + 1):
            if i in ohne: continue
            zu = z0(i) if callable(z0) else z0; w = .43 if 0 < i < k else .3; c = a + u * L * i / k + u * (w if i == 0 else -w if i == k else 0); P = [c - u * w - m * .05, c + m * .55, c + u * w - m * .05]; q = P[1] + m * .07
            for s, t in zip(P, P[1:]): B.f([(*s, zu), (*t, zu), (*t, z1), (*s, z1)], D)
            B.f([(*p, zu) for p in P], D)
            for z in np.arange(max(zu, .2) + .35, z1 - .1, .62):       # vorstehende Schichten, unten und oben abgeschrägt
                for s, t, r in ((P[0], P[0], 0), (P[2], P[2], 1)):
                    for y0, y1 in ((z - .1, z), (z + .1, z)): B.f([(*s, y0), (*P[1], y0), (*q, y1), (*(s + (m * .05)), y1)], D)
            zz = z1 + spitz; g = P[1]; h = c - m * tief
            B.f([(*P[0], z1), (*g, z1), (*g, zz)], D); B.f([(*g, z1), (*P[2], z1), (*g, zz)], D)
            for s in (P[0], P[2]): B.f([(*s, z1), (*g, zz), (*h, z1 + .02)], 'bkb'); B.f([(*s, z1 - .75), (*h, z1 - .75), (*h, z1 + .02), (*s, z1)], D)
            if neon: g = c + m * .66; B.leiste([(*g, 12.), (*g, z1 + spitz * .75)], .08, .08, 'neon', (*m, 0))
    def winkel(L, us, z0, z1, a, m):       # Zickzack-Relief im Klinker zwischen den Fensterreihen: flache Grate
        u_ = np.array(m[1]); m_ = np.array(m[0]); Q = lambda x, z, d: (*(np.array(a) + u_ * x + m_ * d), z)
        for u in us:
            for k in (0, .36):
                h = .55; z = z0 + .08 + k; b = .66
                for s in (-1, 1):
                    p, q = (u + s * b, z), (u, z + h); B.f([Q(p[0], p[1] - .06, .0), Q(q[0], q[1] - .06, .0), Q(q[0], q[1], .05), Q(p[0], p[1], .05)], D); B.f([Q(p[0], p[1] + .06, .0), Q(q[0], q[1] + .06, .0), Q(q[0], q[1], .05), Q(p[0], p[1], .05)], D)
    def fe(u, z, w, h=FH, lit=None): return fen(u, z, w, h, 'r', 2, 1, 'ws', lit) + [{'c': 'mul r:ws', 's': [{'z': False, 'p': [(u - w / 2, z + h / 2), (u + w / 2, z + h / 2)]}], 'b': .12}, {'c': 'mul r:ws', 's': [{'z': False, 'p': [(u - w / 2, z + h * j / 6), (u + w / 2, z + h * j / 6)]} for j in (1, 2, 4, 5)], 'b': .05}]
    def schlitz(u): return fen(u, 33.1, .42, 3.2, 'r', 1, 6, 'ws', 'off')
    def turm(a, b, z0, plan):       # plan(i) → 'v' alle Reihen, 'o' nur oberste, 't' Treppenhausstreifen
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); q = L / n; u = (b - a) / L; m = np.array([-u[1], u[0]]); t = []
        for i in range(n):
            c = q * (i + .5); p = plan(i); t += schlitz(c); zs = Z if z0 else [.5, 3.95] + Z
            if p == 't': t += [y for k in range(7) for y in fen(c, 7.6 + 3.5 * k, 1.4, 3.42, 'r', 3, 3, 'ws')]
            else: t += [y for z in zs if p == 'v' or z > 29.5 for y in fe(c, z, 1.36)]
        B.wand(a, b, z0, top, D, [t])
        winkel(L, [q * (i + .5) for i in range(n) if plan(i) != 't'], Z[-1] + FH, 0, a, (m, u))
        for i in range(n):
            if plan(i) == 'v': [winkel(L, [q * (i + .5)], z + FH + .06, 0, a, (m, u)) for z in Z[:-1]]
    # ---- Portale: abgetreppte Klinkeröffnungen, tief durchlaufend, mit Steinplatten, Laterne im Scheitel und goldenem ANZEIGER ----
    S = [(1.83, 2.13), (1.75, 3.19), (1.42, 4.28), (1.08, 5.28), (.62, 6.38)]; TF = 2.3
    def portal(a, b, mitten, art):
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]]); Q = lambda x, z, d: (*(a + u * x - m * d), z)
        def zack(x):
            r = []; l = 0.
            for w, z in S: r += [(x + w, l), (x + w, z)]; l = z
            return r + [(2 * x - p, z) for p, z in r[::-1]]
        g = sg.box(0, 0, L, ZP)
        for x in mitten: g = g.difference(sg.Polygon(zack(x)))
        B.platte(Q(0, 0, 0), (*u, 0), (0, 0, 1), g, D, 0., (*m, 0))
        for x, ar in zip(mitten, art):
            P = zack(x)
            for p, q in zip(P, P[1:]): B.f([Q(*p, 0), Q(*q, 0), Q(*q, TF + .1), Q(*p, TF + .1)], D)
            B.prisma([Q(x + i * 1.9, 0, d)[:2] for i, d in ((-1, -.15), (1, -.15), (1, TF + .1), (-1, TF + .1))], 0, .07, 'pave')
            for (w0, z), (w1, _) in zip(S, S[1:] + [(-.02, 0)]):      # helle Steinplatten unter jeder Stufe, laufen in die Tiefe
                for s in (1, -1): c = [x + s * (w1 - .1), x + s * (w0 + .1)]; B.prisma([Q(c[0], 0, -.1)[:2], Q(c[1], 0, -.1)[:2], Q(c[1], 0, TF)[:2], Q(c[0], 0, TF)[:2]], z - .07, z + .06, G, None, G)
            w = 1.95; A, C = Q(x - w, 0, TF)[:2], Q(x + w, 0, TF)[:2]; r = 'iron'
            hoch = fen(w, 3.3, 2.7, .85, 'r', 3, 1, r, 'dim') + fen(w, 4.4, 2., .75, 'r', 2, 1, r, 'dim') + fen(w, 5.4, 1.1, .85, 'r', 1, 1, r, 'dim')
            if ar == 'holz':       # Medienzentrum: Holztor im Fischgrät, darüber graues Schild
                B.wand(A, C, 0, 6.5, 'dark', [*hoch[:0], *auf(w, .08, 3.5, 2., 'holz')])
                for i in range(-4, 5):
                    for zz in np.arange(.15, 1.85, .22): x0 = x + i * .38; B.leiste([Q(x0 - .17, zz + (.17 if i % 2 else 0), TF - .06), Q(x0 + .17, zz + (0 if i % 2 else .17), TF - .06)], .035, .03, 'holz', (*m, 0))
                for s in (-.62, .62): B.leiste([Q(x + s, .1, TF - .06), Q(x + s, 2.05, TF - .06)], .06, .05, 'dark', (*m, 0))
                B.prisma([Q(x + i, 0, d)[:2] for i, d in ((-1.35, .5), (1.35, .5), (1.35, .62), (-1.35, .62))], 2.35, 4.1, 'mem', None, 'mem'); [B.schrift(Q(x + s, z, .5), tuple(m), .3, tx, 'dark', 0., 'sans', .05, False) for s, z, tx in ((-.25, 3.35, 'medien'), (.2, 2.85, 'zentrum'))]
            else:
                g = 3.5 / 3; B.wand(A, C, 0, 6.5, 'dark', [fen(w + g * (i - 1), .1, g - .1, 1.95, 'r', 1, 1, r, 'hi') for i in range(3)] + [fen(w, 2.4, 3.3, .7, 'r', 3, 1, r, 'dim'), hoch])
                for i in (-1, 0, 1): B.stab(Q(x + g * (i + .32), .8, TF - .1), Q(x + g * (i + .32), 1.4, TF - .1), .02, 'gold', 6)
            for s in (1, -1):
                for j, ch in enumerate('ANZEIGER'):
                    B.platte(Q(x + s * 1.6, 7. - j * .5 - .1, -.05), (*u, 0), (0, 0, 1), buchstabe(ch, .17, .25, .045), 'gold', 0., (*m, 0))
                B.leiste([Q(x + s * 1.8, 3.3, .0), Q(x + s * 1.8, 7.3, .0)], .035, .06, 'gold', (*m, 0))
                for j in range(2):       # schräge Schichten im Klinker beiderseits der Laterne
                    p, q = Q(x + s * 1.46, 7.15 - j * .5, 0), Q(x + s * max(.74, S[max(0, 4 - j)][0] + .16), 7.15 - j * .5 - (1.46 - max(.74, S[max(0, 4 - j)][0] + .16)) * .8, 0); math.dist(p, q) > .2 and B.leiste([p, q], .07, .04, D, (*m, 0))
            p = Q(x, 0, -.3)[:2]; B.dreh(*p, [(6.85, .3), (6.95, .33), (7.02, .33), (7.04, .37), (7.18, .39), (7.2, .43), (7.42, .46), (7.5, .46)], G, 8, 0); B.dreh(*p, [(5.85, .3), (6.86, .3)], 'lant', 6, 0); B.dreh(*p, [(5.45, .02), (5.8, .27), (5.86, .32), (5.92, .32)], 'iron', 6, 0); B.dreh(*p, [(6.34, .325), (6.4, .325)], 'iron', 6, 0)
            for i in range(6): w_ = pi / 3 * i; f = .3 / math.cos(pi / 6); q = (p[0] + f * math.cos(w_), p[1] + f * math.sin(w_)); B.stab((*q, 5.86), (*q, 6.88), .025, 'iron', 4)
    E = [(-X, Y1), (X, Y1), (X, Y0), (-X, Y0)]; LS = Y1 - Y0; es = LS / n; ys = Y0 + 6 * es + .1; art = lambda j: 'o' if j < 6 else 't' if j < 8 else 'v'      # j = Achse von vorn: über den Schultern nur die oberste Reihe, dann zwei Treppenhausstreifen, hinten zwei Fensterachsen
    turm(E[0], E[1], 0, lambda i: 'v'); pfeiler(E[0], E[1], n, 0, top)
    turm(E[1], E[2], 0, lambda i: art(n - 1 - i)); turm(E[3], E[0], 0, art)
    pfeiler(E[1], E[2], n, lambda i: 28.9 if n - i < 7 else 0, top); pfeiler(E[3], E[0], n, lambda i: 28.9 if i < 7 else 0, top)
    turm(E[2], E[3], ZP, lambda i: 'v'); portal(E[2], E[3], [e * (2 * i + 1) for i in range(5)], ['glas'] * 5); pfeiler(E[2], E[3], n, lambda i: ZP + .1 if i % 2 else 0, top, True)
    for i in range(n):       # goldene Punkte neben den Schlitzfenstern
        for j in range(7):
            for s in (-.33, .33): x, z = X - e * (i + .5) + s, 33.15 + j * .52; B.f([(x + .05, Y0 - .04, z), (x, Y0 - .04, z + .05), (x - .05, Y0 - .04, z), (x, Y0 - .04, z - .05)], 'gold')
    B.f([(*p, top - .6) for p in E], 'rf')
    for x, y, w, d in ((-X, Y0, 2 * X, .35), (-X, Y1 - .35, 2 * X, .35), (-X, Y0, .35, 2 * Y1 - .3), (X - .35, Y0, .35, 2 * Y1 - .3)): B.kasten(x + .02, y + .02, top - .65, w - .04, d - .02, .69, D, 'blei')       # Brüstung mit Dicke und Blechabdeckung
    # Schultern mit verglasten Eckgeschossen
    GL = ((22.65, 2.45), (26.15, 2.6))
    for s in (1, -1):
        xi, xa = s * (X - .1), s * XA; y0, y1 = Y0 + .5, ys; w_ = [((xi, y1), (xa, y1)), ((xa, y1), (xa, y0)), ((xa, y0), (xi, y0))]; w_ = w_ if s > 0 else [(q, p) for p, q in w_]
        for i, (a, b) in enumerate(w_):
            L = math.dist(a, b); vorn = i == 2; mi = lambda k: (.1 + e * (k + .5)) if (i == 0) == (s > 0) else L - .1 - e * (k + .5)      # Fensterachsen im Raster des Turms, von innen gezählt
            t = []; feld_ = lambda c, w, z, h, k: auf(c, z, w, h, 'ws') + [y for j in range(k) for y in fen(c - w / 2 + w / k * (j + .5), z + .22, w / k - .42, h - .5, 'r', 4 if w / k > 2.3 else 2, 3, 'ws')]
            if i != 1: t = [x for k in (0, 1) for z in ([] if vorn else [.5, 3.95]) + Z[:4] for x in fe(mi(k), z, 1.36)] + [x for z, h in GL for x in feld_(L / 2, L - .12, z, h, 2)]
            elif s < 0: t = [x for z, h in GL for x in feld_(L / 2, L - .12, z, h, 6)]      # Nordseite: durchlaufende Fensterbänder über fensterlosen Pfeilern
            else: t = [x for c, w, z, h, k in ((2.4, 4.6, *GL[1], 2), (1.25, 2.3, *GL[0], 1), (L - 2.4, 4.6, *GL[1], 2), (L - 1.25, 2.3, *GL[0], 1)) for x in feld_(c, w, z, h, k)]      # Südseite: Ziegelwand, nur die Ecken verglast
            B.wand(a, b, ZP if vorn else 0, 29.7, D, t)
            if i == 1 and s < 0: pfeiler(a, b, 6, 0, 22.1, False, .5, (), .3)
            if i != 1: pfeiler(a, b, 2, (lambda i: ZP + .1 if i == 1 else 0) if vorn else 0, 22.1, False, .5, (0 if (i == 0) == (s > 0) else 2,), .3)
            u = (np.array(b) - a) / L; m = np.array([-u[1], u[0]])
            if i != 1: [winkel(L, [mi(k)], z + FH + .06, 0, a, (m, u)) for k in (0, 1) for z in Z[:3]]
            if vorn: portal(a, b, [mi(.5)], ['holz' if s > 0 else 'glas'])
            for z, d, h in ((25.35, .1, .16), (28.95, .14, .2)): B.leiste([(*(np.array(a) - m * .02), z), (*(np.array(b) - m * .02), z)], h, d, D, (*m, 0)) if i != 1 or s < 0 else None
        if s > 0:       # grün abgedeckte Rücksprünge unter den Eckfenstern
            for ya, yb, z in ((y1 - 2.4, y1, 22.6), (y1 - 4.7, y1 - 2.4, 26.1), (y0, y0 + 2.4, 22.6), (y0 + 2.4, y0 + 4.7, 26.1)): B.f([(xa - .02, ya, z + .05), (xa - .02, yb, z + .05), (xa + .35, yb, z - .18), (xa + .35, ya, z - .18)], K); B.kasten(xa - .05, ya, z - .75, .38, yb - ya, .58, D, None, D)
        xl, xr = sorted((xi, xa)); B.f([(xl, y0, 29.3), (xr, y0, 29.3), (xr, y1, 29.3), (xl, y1, 29.3)], 'rf')
        for x, y, w, d in ((xl - .1, y0 - .15, xr - xl + .25, .45), (xl - .1, y1 - .3, xr - xl + .25, .45), ((xa - .3) if s > 0 else xa - .15, y0 - .15, .45, y1 - y0 + .3)): B.kasten(x, y, 29.25, w, d, .55, D, 'blei', D)
        xl, xr = sorted((s * (X + .5), s * (XA - .7))); kern(B, xl, xr, y0 + 3.2, y1 - .7, .3, 21.5); kern(B, xl, xr, y0 + .7, y1 - .7, 7.8, 29.)
    kern(B, -X + .7, X - .7, Y0 + 3.2, Y1 - .7, .3, 7.8); kern(B, -X + .7, X - .7, Y0 + .7, Y1 - .7, 7.9, 37.5)
    # ---- Kuppel: sitzt ohne Trommel auf dem Dach, oben leicht zugespitzt (Umriss aus dem Abendfoto gemessen) ----
    R, zk, hk = 10.7, 38.6, 12.4; HK = [0, .08, .16, .24, .32, .4, .48, .56, .64, .72, .79, .86, .92, .97, 1.]; RK = np.interp(HK, [0, .08, .15, .23, .3, .38, .45, .55, .65, .73, .82, .9, .96, 1.], [1., .998, .985, .962, .93, .892, .85, .78, .695, .61, .485, .335, .18, .012])
    P = [(37.7, R - .05)] + [(zk + hk * h, R * r) for h, r in zip(HK, RK)]; B.dreh(0, 0, P, K); rz = lambda z: float(np.interp(z, [p[0] for p in P], [p[1] for p in P])); auss = lambda a, z, d=0.: ((rz(z) + d) * math.cos(a), (rz(z) + d) * math.sin(a), z)
    for i in range(40): a = 2 * pi * i / 40; Q = [auss(a, z) for z, r in P[1:-4]]; [B.leiste([p, q], .09, .06, K, (math.cos(a) * .7, math.sin(a) * .7, .7)) for p, q in zip(Q, Q[1:])]
    for z, r in P[2:-3]: B.leiste([auss(a, z) for a in np.linspace(0, 2 * pi, 61)], .07, .05, K)
    B.leiste([auss(a, P[-3][0] - .1) for a in np.linspace(0, 2 * pi, 33)], .16, .12, K)
    B.dreh(0, 0, [(37.7, R + .32), (38.3, R + .34), (38.36, R + .36), (38.46, R - .1)], K, 48); [B.leiste([((R + .3) * math.cos(a), (R + .3) * math.sin(a), z) for a in np.linspace(0, 2 * pi, 61)], .06, .06, 'patd') for z in (39., 39.45)]      # Traufring mit Laufgeländer
    for i in range(40): a = 2 * pi * (i + .5) / 40; q = ((R + .3) * math.cos(a), (R + .3) * math.sin(a)); B.stab((*q, 38.3), (*q, 39.45), .03, 'patd', 4)
    for i in range(8):       # acht spitze Lüftungsgauben rund um den Scheitel, First waagerecht
        a = pi / 8 + i * pi / 4; c = np.array([math.cos(a), math.sin(a)]); g = np.array([-c[1], c[0]]); r0 = 4.15; z0 = 49.2; U = [(-.55, 0), (-.5, .55), (0, 1.15), (.5, .55), (.55, 0)]
        V = lambda p, r, k=1.: (*(c * r + g * p[0] * k), z0 + p[1] * k); hint = lambda p: V(p, max(.2, rz(z0 + p[1]) - .35)); J = [(p[0] * .74, .1 + p[1] * .74) for p in U]; W = lambda p, r: (*(c * r + g * p[0]), z0 + p[1])
        for p, q, jp, jq in zip(U, U[1:], J, J[1:]): B.f([V(p, r0), V(q, r0), hint(q), hint(p)], K); B.f([V(p, r0), V(q, r0), W(jq, r0), W(jp, r0)], K); B.f([W(jp, r0), W(jq, r0), W(jq, r0 - .3), W(jp, r0 - .3)], K)
        B.f([V(U[0], r0), V(U[-1], r0), W(J[-1], r0), W(J[0], r0)], K); B.f([W(J[0], r0), W(J[-1], r0), W(J[-1], r0 - .3), W(J[0], r0 - .3)], K); B.f([W(p, r0 - .3) for p in J], 'dark'); B.f([V(U[0], r0), V(U[-1], r0), (*(c * (r0 - .2) - g * .55), z0 - .5), (*(c * (r0 - .2) + g * .55), z0 - .5)][:4], K)
    # Leuchtschrift
    def leucht(m, G_, d, mat='ltr'):
        for g in (G_.geoms if hasattr(G_, 'geoms') else [G_]):
            B.platte((m[0], m[1] - d, m[2]), (-1, 0, 0), (0, 0, 1), g, mat, 1., (0, -1, 0)); B.platte((m[0], m[1], m[2]), (-1, 0, 0), (0, 0, 1), g, 'gelb', 0., (0, 1, 0))
            for r in [g.exterior, *g.interiors]:
                C = [(m[0] - p[0], m[1], m[2] + p[1]) for p in r.coords]; [B.f([p, q, (q[0], q[1] - d, q[2]), (p[0], p[1] - d, p[2])], 'gelb') for p, q in zip(C, C[1:])]
    for i, ch in enumerate('ANZEIGER'):
        x = X - e * (i + 1.5); leucht((x, Y0 - .3, 36.95), buchstabe(ch, .82, 1.6, .17), .14); [B.stab((x + s, Y0 + .1, 37.25), (x + s, Y0 - .32, 37.25), .03, 'dark', 4) for s in ((-.3, .3) if ch != 'I' else (0,))]
    from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties; import shapely.affinity as sa
    T = TextPath((0, 0), 'HANNOVERSCHE ALLGEMEINE ZEITUNG', size=100, prop=FontProperties(family='DejaVu Sans', weight='bold')).to_polygons(); G_ = sg.Polygon()
    for p in T: G_ = G_.symmetric_difference(sg.Polygon(p).buffer(0))
    b0, _, b1, _ = G_.bounds; k = 22.3 / (b1 - b0); G_ = sa.affine_transform(G_.simplify(.6), [k, 0, 0, .86 / 72.9, -k * (b0 + b1) / 2, 0]); leucht((0, Y0 - .66, 10.18), G_, .12)
    for z in (10.3, 10.9): B.leiste([(X - .1, Y0 - .6, z), (-X + .1, Y0 - .6, z)], .05, .05, 'dark', (0, -1, 0))
