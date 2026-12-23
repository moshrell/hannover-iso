# Hauptbahnhof (Stier, 1876–79) mit Ernst-August-Denkmal: Grundriss, Höhen und Dachprofile aus LGLN-Oberflächenmodell (Platz = 0), Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -1.2
def versatz(pts, e, zu):       # Grundriss-Zug parallel nach außen (rechts der Laufrichtung Westen → Süden → Osten → Norden), Ecken auf Gehrung
    n = len(pts); r = []
    for i in range(n):
        N = []
        for a, b in ((i - 1, i), (i, i + 1)):
            if not zu and (a < 0 or b >= n): continue
            d = np.array(pts[b % n], float) - pts[a % n]; d /= np.linalg.norm(d); N.append(np.array([-d[1], d[0]]))
        m = N[0] if len(N) < 2 else (N[0] + N[1]) / (1 + N[0] @ N[1]); r.append(tuple(np.array(pts[i], float) + m * e))
    return r
def kranz(B, pts, prof, mat, zu=True, deckel=True):       # Gesims mit Gehrung: prof [(Ausladung, z)…] von unten nach oben; oben bis zur Wand geschlossen
    n = len(pts); R = [versatz(pts, e, zu) for e, z in prof]; k = n if zu else n - 1
    for (A, (_, za)), (C, (_, zb)) in zip(zip(R, prof), list(zip(R, prof))[1:]):
        for i in range(k): j = (i + 1) % n; B.f([(*A[i], za), (*A[j], za), (*C[j], zb), (*C[i], zb)], mat)
    if not zu:
        for i in (0, -1): B.f([(*r[i], z) for r, (_, z) in zip(R, prof)] + [(*pts[i], prof[-1][1])], mat)
def fries(B, pts, z, mat, zu=True, e=.34, h=.95, ab=1.):       # Bogenfries auf Kragsteinen: vorgesetzte Platte mit Bögen, Untersicht geschlossen
    Q = versatz(pts, e, zu); n = len(pts)
    for i in range(n if zu else n - 1):
        a, b = np.array(Q[i]), np.array(Q[(i + 1) % n]); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]]); k = max(0, round(L / ab)) if L > .9 else 0; P = [(0, h), (0, .3)] if not k else [(0, h), (0, 0), (L / k * .15, 0)]
        for j in range(k):
            w = L / k; c = w * (j + .5); r = w * .34; P += [(c - r, .06), (c - r, .3)] + [(c - r * math.cos(t), .3 + r * math.sin(t)) for t in np.linspace(0, pi, 6)[1:-1]] + [(c + r, .3), (c + r, .06)] + ([(c + r + w * .01, 0), (c + w - r - w * .01, 0)] if j < k - 1 else [(L - w * .15, 0)])
        P += [(L, 0 if k else .3), (L, h)]; B.platte((*a, z), (*u, 0), (0, 0, 1), sg.Polygon(P).buffer(0), mat, 0., (*m, 0)); q = lambda p, t: (*(a + u * min(max(p[0], t), L - t) - m * t), z + p[1])
        for p, s in zip(P, P[1:]):
            if p[1] < h or s[1] < h: B.f([q(p, 0), q(s, 0), q(s, e + .03), q(p, e + .03)], mat)
def kontur(r, z0, zs, n=14): return [(-r, z0)] + [(-r * math.cos(t), zs + r * math.sin(t)) for t in np.linspace(0, pi, n + 1)] + [(r, z0)]
def bau(B):
    D, H, S, R = 'gb', 'st', 'zugd', 'rz'; Y1, Y0, X = 15.2, -14.6, 16.8
    def lagen(L, z0, z1, ab=.92, a=0., b=None): b = L if b is None else b; return [q for z in np.arange(z0, z1, ab) for q in auf((a + b) / 2, z, b - a, .11, R)]       # rote Ziegellagen
    def zahnfries(L, z): return auf(L / 2, z, L, .1, R) + auf(L / 2, z + .62, L, .1, R) + [q for i in range(max(1, int(L / .5))) for u in [L * (i + .5) / max(1, int(L / .5))] for q in auf(u, z + .16, .22, .4, 'gbh')]
    def gitter(a, b, z, pf=(0., 1.)):       # durchbrochene Brüstung mit Kreisen, Pfosten mit Voluten
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]]); n = max(1, round(L / .86)); w = L / n; kr = [[(w * (i + .5) + .31 * math.cos(t), .47 + .31 * math.sin(t)) for t in np.linspace(0, 2 * pi, 11)[:-1]] for i in range(n)]
        for i in range(0, n, 3): j = min(n, i + 3); B.loch(a, b, z, [(w * i, 0), (w * j, 0), (w * j, .9), (w * i, .9)], kr[i:j], .2, H)
        c = m * .1; B.leiste([(*(a - c), z + .88), (*(b - c), z + .88)], .36, .13, H); B.leiste([(*(a - c), z - .02), (*(b - c), z - .02)], .34, .12, H)
        for t in pf:
            p = a + u * L * t - c; B.kasten(p[0] - .29, p[1] - .29, z - .05, .58, .58, 1.12, H); B.kasten(p[0] - .35, p[1] - .35, z + 1.05, .7, .7, .1, H); s = 1 if t < .5 else -1; f = [(-.3, 0), (.3, 0), (.32, .22), (.2, .36), (.3, .56), (.16, .74), (-.04, .7), (-.1, .5), (-.02, .34), (-.2, .26)]; B.loch(p - u * .5 + m * .15, p + u * .5 + m * .15, z + 1.13, [(.5 + s * x, y) for x, y in f], [], .3, 'dh')
    # ---- Empfangshalle ----
    V = .45; zk, z2, z3, zt = 4.25, 13.1, 13.75, 19.5; AX = (-9.07, 0., 9.07); W = 3.68
    vor = [(-X, V), (-12.75, V), (-12.75, 0), (-5.39, 0), (-5.39, V), (-3.68, V), (-3.68, 0), (3.68, 0), (3.68, V), (5.39, V), (5.39, 0), (12.75, 0), (12.75, V), (X, V)]
    um = [(x, Y1 + e) for x, e in vor] + [(-x, Y0 - e) for x, e in vor]       # Umriss über Kopf: Front, Ostseite, Rückseite, Westseite
    for s, y in ((1, Y1), (-1, Y0)):
        F = lambda x, e, z: (s * x, y + s * e, z); G = lambda x, e: (s * x, y + s * e); n3 = (0, s, 0)
        def pfeiler(L, z0=4.25): return [*auf(L / 2, 0, L, zk, H), *lagen(L, 5., 12.2), *zahnfries(L, 12.35), *lagen(L, 14.7, 17.4, .92)]
        def eckfeld(L):
            c = L / 2; return pfeiler(L) + feld(c, 14.45, 1.75, 2.35, 'gbh', 'gb') + auf(c, 17., 1.9, .14, H)
        for a, b in zip(vor, vor[1:]):
            if a[1] == b[1] == 0: continue
            L = math.dist(a, b); B.wand(G(*a), G(*b), 0, 18.4, D, [eckfeld if L > 3 else pfeiler if L > 1 else lambda L: [*auf(L / 2, 0, L, zk, H), *lagen(L, 5., 12.2), *lagen(L, 14.7, 17.4)]])
        for a in AX:
            # Erdgeschoss: tiefe Eingänge zwischen Steinpfeilern
            if s > 0:
                B.loch(G(a - W, 0), G(a + W, 0), 0, [(0, 0), (.62, 0), (.62, 3.55), (2 * W - .62, 3.55), (2 * W - .62, 0), (2 * W, 0), (2 * W, zk), (0, zk)], [], 2.2, H)
                B.wand(G(a - W + .1, -1.9), G(a + W - .1, -1.9), 0, 3.8, 'zugd', [lambda L: [*[q for k in (-1, 1) for q in fen(L / 2 + k * 2.35, .1, 1.5, 2.5, 'r', 1, 1, 'zugd', 'hi') + fen(L / 2 + k * .79, .06, 1.5, 2.5, 'r', 1, 1, 'zugs', 'hi')], *auf(L / 2, 2.68, L, .3, 'dark'), *[q for k in (-2, -1, 0, 1, 2) for q in fen(L / 2 + k * 1.25, 3.04, 1.15, .48, 'r', 1, 1, 'zugd', 'hi')]]]); B.f([F(a - W, 0, .03), F(a + W, 0, .03), F(a + W, -2, .03), F(a - W, -2, .03)], 'pave')
            else: B.wand(G(a - W, 0), G(a + W, 0), 0, zk, H, [])
            # Rundbogen mit gestufter Laibung
            zs = 8.5; RR = [(3.42, 0), (3.02, -.38), (2.66, -.76), (2.4, -1.1)]; pl = lambda g, e: B.platte(F(a, e, 0), (s, 0, 0), (0, 0, 1), g, H, 0., n3); poly = lambda r, d=0: sg.Polygon(kontur(r, zk - .02 - d, zs))
            pl(sg.box(-W, zk - .02, W, 12.35).difference(poly(RR[0][0], .1)), 0)
            for (r, e), (r2, e2) in zip(RR, RR[1:]):
                c = kontur(r, zk - .02, zs)
                for p, q in zip(c, c[1:]): B.f([F(a + p[0], e, p[1]), F(a + q[0], e, q[1]), F(a + q[0], e2, q[1]), F(a + p[0], e2, p[1])], H)
                if e2 > -1.: pl(poly(r).difference(poly(r2, .1)), e2)
                B.f([F(a - r, e, zk + .02), F(a + r, e, zk + .02), F(a + r, e2 - .3, zk + .02), F(a - r, e2 - .3, zk + .02)], H)
                for k in (-1, 1): x, yy = F(a + k * (r - .15), e2 + .15, 0)[:2]; B.dreh(x, yy, [(zk, .2), (zk + .3, .2), (zk + .4, .145), (zs - .5, .135), (zs - .44, .17), (zs - .12, .23)], H); B.kasten(x - .25, yy - .25, zs - .13, .5, .5, .14, H)
                w = np.linspace(0, pi, 15); T = [F(a - (r - .2) * math.cos(t), e2 + .17, zs + (r - .2) * math.sin(t)) for t in w]; [B.stab(p, q, .15, H, 6) for p, q in zip(T, T[1:])]
            B.wand(G(a - 3.1, -1.1), G(a + 3.1, -1.1), zk - .3, 11.9, H, [lambda L: [*fen(L / 2, 4.75, 4.7, 6.1, 'b', 1, 1, 'dark', 'hi')]])
            m = lambda p, q, b=.09: B.leiste([F(a + p[0], -1.34, p[1]), F(a + q[0], -1.34, q[1])], b, .07, 'zugd', n3)       # Sprossen: Kreuze, Halbkreis, Strahlen
            [m((x, 4.75), (x, zs)) for x in (-1.17, 1.17)]; m((0, 4.75), (0, zs + 2.35)); [m((-2.35, z), (2.35, z)) for z in (5.95, 7.2)]; m((-2.35, zs), (2.35, zs), .14); B.leiste([F(a - 1.17 * math.cos(t), -1.34, zs + 1.17 * math.sin(t)) for t in np.linspace(0, pi, 13)], .09, .07, 'zugd', n3); [m((0, zs), (k * 1.66, zs + 1.66)) for k in (-1, 1)]
            for k in (-1, 1):        # Wappenschilde und Laubwerk in den Zwickeln
                x = k * 3.02; g = sg.Polygon([(x - .42, 11.95), (x + .42, 11.95), (x + .42, 11.4), (x + .2, 11.05), (x, 10.95), (x - .2, 11.05), (x - .42, 11.4)]); c = list(g.exterior.coords); B.platte(F(a, .16, 0), (s, 0, 0), (0, 0, 1), g, H, 0., n3); [B.f([F(a + p[0], 0, p[1]), F(a + q[0], 0, q[1]), F(a + q[0], .16, q[1]), F(a + p[0], .16, p[1])], H) for p, q in zip(c, c[1:])]
                for px, pz, r in ((2.25, 11.85, .2), (1.75, 12.05, .15), (3.3, 10.45, .17), (3.42, 9.95, .13), (2.45, 11.45, .13)): B.dreh(*F(a + k * px, .02, 0)[:2], [(pz - r, .02), (pz - r * .6, r * .8), (pz, r), (pz + r * .6, r * .8), (pz + r, .02)], H, 6)
            # Galerie: fünf Bögen auf Säulchen vor zurückliegenden Fenstern
            ab = 1.2; z0 = 14.05; sp = 15.95; loch = so.unary_union([sg.box(-2.5 * ab + .15, z0, 2.5 * ab - .15, sp)] + [sg.Polygon([(ab * i - .45 * math.cos(t), sp - .01 + .45 * math.sin(t)) for t in np.linspace(0, pi, 9)]) for i in range(-2, 3)])
            B.loch(G(a - W, 0), G(a + W, 0), 0, [(0, 12.33), (2 * W, 12.33), (2 * W, 18.4), (0, 18.4)], [[(x + W, z) for x, z in loch.exterior.coords]], .5, D)
            B.wand(G(a - 3.2, -.5), G(a + 3.2, -.5), 13.8, 16.7, D, [lambda L: [q for i in range(5) for q in fen(L / 2 + (i - 2) * ab, z0 + .12, .82, 2.1, 'b', 1, 3, 'dark')]])
            for i in range(6): x, yy = F(a + (i - 2.5) * ab, -.2, 0)[:2]; B.saeule(x, yy, z0, sp, .125, H)
            for i in range(-2, 3): B.leiste([F(a + ab * i - .52 * math.cos(t), 0, sp + .52 * math.sin(t)) for t in np.linspace(0, pi, 9)], .13, .06, H, n3)
            B.leiste([F(a - W, 0, 17.05), F(a + W, 0, 17.05)], .14, .08, H, n3); [B.leiste([F(a - W, 0, z), F(a + W, 0, z)], .11, .05, R, n3) for z in (12.45, 13.02)]; [B.leiste([F(a + (i - 6.5) * .54, 0, 12.55), F(a + (i - 6.5) * .54, 0, 12.93)], .22, .05, 'gbh', n3) for i in range(14)]
        for x in (-16.62, -12.93, -5.21, -3.86, 3.86, 5.21, 12.93, 16.62): B.stab(F(x, V + .02, 14.0), F(x, V + .02, 16.9), .09, H, 6)       # Eckstäbe der Pfeiler
        for x in (-14.77, 14.77): B.uhr(F(x, V + .17, 15.62), (0, s, 0), .62, 'clock', True, 'dh') if s > 0 else None
    for s in (1, -1):       # Seitenwände: Uhr im Eckfeld, Blendbögen, glatt über den Dächern der Flügel
        a, b = ((X, Y1 + V), (X, Y0 - V)) if s > 0 else ((-X, Y0 - V), (-X, Y1 + V)); m = lambda L, y: (Y1 + V - y) if s > 0 else L - (Y1 + V - y)
        B.wand(a, b, 0, 18.4, D, [lambda L: [*lagen(L, 5., 12.2), *zahnfries(L, 12.35), *lagen(L, 14.7, 17.4), *auf(m(L, 13.6), 14.35, 2.1, 2.75, D), *feld(m(L, 13.6), 14.5, 1.75, 2.35, 'gbh', 'gb'), *[q for y in (11.6, 10.6) for q in auf(m(L, y), 14.2, .74, 2.6, 'gbh', 'b') + bogen(m(L, y), 14.2, .74, 2.6, .08)]]]); B.uhr((s * (X + .24), 13.6, 15.65), (s, 0, 0), .62, 'clock', True, 'dh')
    kranz(B, um, [(0, zk - .18), (.16, zk - .12), (.16, zk + .02), (0, zk + .12)], H); kranz(B, um, [(0, z2), (.1, z2 + .06), (.2, z2 + .2), (.2, z2 + .34), (0, z2 + .42)], H); kranz(B, um, [(0, z3), (.12, z3 + .05), (.12, z3 + .17), (0, z3 + .24)], H)
    fries(B, um, 17.45, D); kranz(B, um, [(.34, 18.38), (.44, 18.42), (.44, 18.56), (.56, 18.66), (.56, 18.8), (.84, 19.), (.84, 19.22), (.78, 19.3), (-.6, zt)], H)
    at = [(-X - .4, Y1 + .85), (X + .4, Y1 + .85), (X + .4, Y0 - .85), (-X - .4, Y0 - .85)]; teil = [0, .122, .335, .39, .61, .665, .878, 1]
    for i in range(4):
        a, b = np.array(at[i]), np.array(at[(i + 1) % 4]); T = teil if i % 2 == 0 else [0, .12, .88, 1]
        for j, (t, w) in enumerate(zip(T, T[1:])): gitter(a + (b - a) * t, a + (b - a) * w, zt - .06, (0, 1) if j % 2 == 0 else ())
    B.f([(*p, zt - .12) for p in versatz(um, .3, True)], 'rf')
    # Walmdach mit First, Stehfalzblech
    x1, ya, yb, zu, xf, yf, zf = X - .3, Y1 - .1, Y0 + .1, zt - .15, 5., .2, 26.4; E = [(-x1, ya, zu), (x1, ya, zu), (x1, yb, zu), (-x1, yb, zu)]; P, Q = (-xf, yf, zf), (xf, yf, zf)
    B.f([E[0], E[1], Q, P], S); B.f([E[2], E[3], P, Q], S); B.f([E[1], E[2], Q], S); B.f([E[3], E[0], P], S); B.leiste([(*P[:2], zf - .1), (*Q[:2], zf - .1)], .4, .2, S); [B.leiste([e, p], .26, .09, S, (np.sign(e[0]), np.sign(e[1]), 2)) for e, p in zip(E, (P, Q, Q, P))]
    for i in range(1, 24):
        x = -x1 + 2 * x1 * i / 24; t = min(1., (x1 - abs(x)) / (x1 - xf)); [B.leiste([(x, y, zu + .01), (x, y + (yf - y) * t, zu + (zf - zu) * t + .01)], .07, .07, S, (0, np.sign(y), 2)) for y in (ya, yb)]
    for i in range(1, 20):
        y = yb + (ya - yb) * i / 20; t = (ya - y) / (ya - yf) if y > yf else (y - yb) / (yf - yb); [B.leiste([(k * x1, y, zu + .01), (k * (x1 - (x1 - xf) * t), y, zu + (zf - zu) * t + .01)], .07, .07, S, (k, 0, 2)) for k in (1, -1)]
    # Vordach: Stahlrippen mit Glas, Leuchtbänder, Schaukästen
    c0, c1, ye = -12.6, 12.6, Y1 + 3.7; B.prisma([(c0, Y1 - .3), (c1, Y1 - .3), (c1, ye), (c0, ye)], 4.02, 4.09, 'glh'); B.leiste([(c0, ye, 4.05), (c1, ye, 4.05)], .2, .1, S, (0, 1, 0))
    for x in np.linspace(c0, c1, 15): B.f([(x, Y1, 4.02), (x, ye, 4.02), (x, ye, 3.85), (x, Y1, 3.45)], S); B.leiste([(x, Y1, 4.09), (x, ye, 4.09)], .1, .06, S); B.leiste([(x, Y1, 3.45), (x, ye, 3.85)], .12, .05, S, (0, 0, -1))
    for x in (-9.8, 9.7): B.kasten(x - 2.75, Y1 + .55, 4.5, 5.5, .22, .78, 'fin-b'); B.schrift((x, Y1 + .77, 4.77), (0, 1), .25, 'HANNOVER HAUPTBAHNHOF', 'ltr', 1., 'sans', .06); [B.stab((x + k, Y1 + .66, 4.05), (x + k, Y1 + .66, 4.55), .05, S, 6) for k in (-2.2, 2.2)]
    for x, e in ((-14.8, V), (-4.53, V), (4.53, V), (14.8, V)): B.kasten(x - .5, Y1 + e - .05, .95, 1., .17, 1.75, 'dark'); B.kasten(x - .4, Y1 + e, 1.05, .8, .16, 1.55, 'lant')
    # DB-Zeichen auf dem Dach hinter der Brüstung
    yd = Y1 - 1.1; B.kasten(-1.32, yd - .15, 20.75, 2.64, .3, 1.95, 'ws'); B.leiste([(-1.16, yd + .15, 20.91), (1.16, yd + .15, 20.91), (1.16, yd + .15, 22.54), (-1.16, yd + .15, 22.54)], .2, .05, 'dbr', (0, 1, 0), True); B.schrift((0, yd + .15, 21.24), (0, 1), .98, 'DB', 'dbr', 1., 'sans', .06); [B.stab((x, yd, 19.4), (x, yd, 20.8), .07, S, 6) for x in (-.9, .9)]; [B.stab((x, yd - .3, 19.4), (x, yd - .3, 24.), .035, S, 5) for x in (-.8, .8)]
    # ---- Seitenflügel ----
    y1, y0, ze = 9.4, -13.4, 12.95; nF = 12
    for s in (1, -1):
        a, b = (X - .2, 68.2) if s > 0 else (-68.2, -X + .2); L = b - a; e = (L - 1.2) / nF
        def dreier(L, z=8.): return [*lagen(L, z + .55, 11.3), *auf(L / 2, z, L, .22, H)] + [q for i in range(nF) for u0 in [.6 + e * (i + .5)] for q in [*auf(u0, 8.55, 3.15, .2, H), *[t for k in (-1, 0, 1) for u in [u0 + k * .98] for t in fen(u, 8.75, .7, 2.2, 'b', 1, 2, 'dark') + bogen(u, 8.75, .7, 2.2, .12)]]]
        B.wand((a, y1), (b, y1), 0, 12.3, D, [dreier]); B.wand((b, y0), (a, y0), 0, 12.3, D, [lambda L: [*auf(L / 2, 0, L, 5., H), ges(5.1), *dreier(L), *[q for i in range(nF) for u in [.6 + e * (i + .5)] for q in fen(u, 5.4, 2.2, 2.4, 'b', 3, 3, 'dark') + bogen(u, 5.4, 2.2, 2.4, .25)]]])
        for p, q in (((a, y1), (b, y1)), ((b, y0), (a, y0))): fries(B, [p, q], 11.42, D, False, .28, .9, .92); kranz(B, [p, q], [(.28, 12.3), (.38, 12.34), (.38, 12.46), (.6, 12.66), (.6, 12.86), (0, 12.9)], H, False)
        # Dach: steile Traufe, flacher Rücken (Profil aus dem Oberflächenmodell), Stehfalze, Schneefang
        pr = [(y1 + .85, 12.8), (y1 + .8, 12.98), (6.2, 16.35), (-2., 17.4), (-10.2, 16.35), (y0 - .8, 12.98), (y0 - .85, 12.8)]
        for p, q in zip(pr, pr[1:]): B.f([(a, *p), (b, *p), (b, *q), (a, *q)], S)
        B.leiste([(a, -2., 17.34), (b, -2., 17.34)], .36, .12, S); [B.leiste([(a, y, z), (b, y, z)], .2, .1, S, (0, k, 1)) for y, z, k in ((6.2, 16.35, .6), (-10.2, 16.35, -.6))]; [B.leiste([(a, y, 12.87), (b, y, 12.87)], .2, .14, 'blei', (0, k, 0)) for y, k in ((y1 + .8, 1), (y0 - .8, -1))]
        for i in range(1, 26): x = a + L * i / 26; [B.leiste([(x, *p), (x, *q)], .07, .06, S, (0, k, 1.5)) for p, q, k in ((pr[1], pr[2], 1), (pr[2], pr[3], .2), (pr[3], pr[4], -.2), (pr[4], pr[5], -1))]
        for t in (.25, .6): [B.leiste([(a, p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t), (b, p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)], .08, .14, 'blei', (0, k, .9)) for p, q, k in ((pr[1], pr[2], 1), (pr[5], pr[4], -1))]
        x = 55. if s > 0 else -50.5; B.kasten(x - 5, -9.2, 15.4, 10., 3.6, 1.75, 'dark'); [B.dreh(x - 4 + 2 * i, y, [(17.1, .7), (17.35, .7), (17.35, .45)], 'blei', 10) for i in range(5) for y in (-8.3, -6.5)]       # Kühler
        # gläserne Ladenzeile
        ya = 14.2; a2, b2 = a, b; B.wand((a2, ya), (b2, ya), 0, 7.7, S, [lambda L: [t for i in range(17) for u in [L * (i + .5) / 17] for t in fen(u, .2, L / 17 - .16, 3.5, 'r', 2, 1, S, 'hi') + auf(u, 3.9, L / 17 - .1, .7, 'dark') + (fen(u, 4.8, L / 17 - .16, 2.6, 'r', 2, 2, S, 'dim') if i % 3 else auf(u, 4.8, L / 17 - .16, 2.6, 'glg'))]])
        B.prisma([(a2, ya + .35), (b2, ya + .35), (b2, y1 - .1), (a2, y1 - .1)], 7.62, 7.98, 'zugs', S); [B.leiste([(x, ya + .35, 7.98), (x, y1, 7.98)], .07, .06, S) for x in np.linspace(a2, b2, 26)[1:-1]]; [B.leiste([(x, ya + .02, 0), (x, ya + .02, 7.7)], .14, .16, S, (0, 1, 0)) for x in np.linspace(a2, b2, 18)[1:-1]]
        for x, t, m in ((a + 8, 'MARKTHALLE', 'ltr'), (a + 25, 'BUCH + PRESSE', 'lcy'), (a + 42, 'BÄCKEREI', 'lge')): B.kasten(x - 2.8, ya, 3.85, 5.6, .22, .8, 'dark'); B.schrift((x, ya + .22, 4.03), (0, 1), .44, t, m, 1., 'sans', .06)
    # ---- Eckpavillons mit Seitenrisalit und Dachlaterne ----
    zw = 18.05
    for s in (1, -1):
        xi, xa, xr = s * 68., s * 85., s * 86.6; yv, yh = 14.8, -14.6; U = [(xi, yv), (xa, yv), (xa, 5.8), (xr, 5.8), (xr, -5.3), (xa, -5.3), (xa, yh), (xi, yh)]; U = [(xa, yv), (xi, yv), (xi, yh), (xa, yh), (xa, -5.3), (xr, -5.3), (xr, 5.8), (xa, 5.8)] if s < 0 else U; cx = s * 76.3
        def pav(i, L):
            m = np.array(U[i]), np.array(U[(i + 1) % 8]); innen = abs(m[0][0] - xi) < .1 and abs(m[1][0] - xi) < .1; ris = abs(m[0][0] - xr) < .1 and abs(m[1][0] - xr) < .1
            t = [*auf(L / 2, 0, L, 1.7, H), *lagen(L, 2.35, 4.2), *lagen(L, 5.6, 12.4), *lagen(L, 13.95, 17.)]
            if L < 2 or innen: return t
            t += [q for u in (.12, L - .12) for q in auf(u, 14., .16, 2.9, H)]
            if ris:       # Risalit zum Platz: je drei hohe Bögen in zwei Geschossen
                for z, h in ((2.4, 6.9), (11.4, 5.6)):
                    t += auf(L / 2, z - (.3 if z < 5 else .95), 7.6, .3 if z < 5 else .95, H) + auf(L / 2, z, 7.3, h - .9, H)
                    for k in (-1, 0, 1): u = L / 2 + k * 2.35; t += auf(u, z, 2.3, h + .28, H, 'b') + fen(u, z + .1, 1.55, h - .35, 'b', 2, 6, 'dark') + bogen(u, z, 1.55, h - .25, .2)
                return t
            n = 3 if L > 14 else 2; e = (L - 3.) / n if L > 14 else 3.6; us = [L / 2 + (j - (n - 1) / 2) * e for j in range(n)]; hinten = m[0][1] < -14 and m[1][1] < -14
            for u in us:
                mitte = L > 14 and u == us[1]; t += [] if mitte and not hinten else [*fen(u, 1.95, 1.6, 2.2, 's', 2, 2, 'dark'), *bogen(u, 1.95, 1.6, 2.2, .22, 's')]
                t += [*auf(u, 5.6, 2.4, .2, H), *fen(u, 5.8, 1.7, 3.4, 'b', 2, 3, 'dark'), *bogen(u, 5.8, 1.7, 3.4, .22), *bogen(u, 5.8, 1.7, 3.4, .5), *auf(u, 10.45, 2.1, .18, H), *[q for k in (-.5, .5) for q in fen(u + k, 10.65, .72, 1.75, 'b', 1, 2, 'dark') + bogen(u + k, 10.65, .72, 1.75, .1)]]
            k = 9 if L > 14 else 4; bl = ('100111101' if s > 0 else '011011011') if L > 14 else '0110'; w = 1.62 if L > 14 else 1.5
            for j in range(k):
                u = L / 2 + (j - (k - 1) / 2) * w; t += fen(u, 14.1, .92, 2.65, 'b', 1, 3, 'dark') + bogen(u, 14.1, .92, 2.65, .14) if bl[j] == '1' else auf(u, 14.1, .92, 2.65, 'gbh', 'b') + bogen(u, 14.1, .92, 2.65, .1)
            return t
        B.zug(U, 0, zw, D, pav); kranz(B, U, [(0, 1.55), (.14, 1.62), (.14, 1.76), (0, 1.9)], H)
        Uo = [(xr, -3.4), (xr, -5.3), (xa, -5.3), (xa, yh), (xi, yh), (xi, yv), (xa, yv), (xa, 5.8), (xr, 5.8), (xr, 3.9)]; Uo = Uo if s > 0 else Uo[::-1]       # Gurte enden vor den hohen Bögen des Risalits
        kranz(B, Uo, [(0, 4.75), (.1, 4.8), (.22, 4.95), (.22, 5.1), (0, 5.22)], H, False); kranz(B, Uo, [(0, 13.35), (.1, 13.4), (.22, 13.55), (.22, 13.72), (0, 13.84)], H, False); kranz(B, Uo, [(0, 12.75), (.08, 12.78), (.08, 12.9), (0, 12.94)], R, False)
        for q in ([(xr, 2.9), (xr, -2.4)],): [[B.saeule(xr + s * .16, .25 + k * 1.175, z, z + h, .15, H) for k in (-3, -1, 1, 3)] for z, h in ((2.4, 6.0), (11.4, 4.7))]
        fries(B, U, 17.1, D); zz = 19.1; kranz(B, U, [(.34, 18.03), (.44, 18.07), (.44, 18.2), (.56, 18.3), (.56, 18.44), (.82, 18.62), (.82, 18.84), (.76, 18.92), (-.6, zz)], H); B.f([(*p, zz - .1) for p in versatz(U, .3, True)], 'rf')
        O = versatz(U, .42, True); [gitter(O[i], O[(i + 1) % 8], zz - .05, (0, 1) if math.dist(O[i], O[(i + 1) % 8]) > 3 else ()) for i in range(8)]
        # flaches Zeltdach, Kreuzdach zum Risalit, Laterne mit Glasband
        zu, zo = zz - .15, 22.2; u0, u1 = sorted((xi + s * .3, xa - s * .3)); K = [(u0, yv - .3), (u1, yv - .3), (u1, yh + .3), (u0, yh + .3)]; l0, l1 = cx - 3.6, cx + 3.6; M = [(l0, 3.6), (l1, 3.6), (l1, -3.4), (l0, -3.4)]
        for i in range(4):
            j = (i + 1) % 4; B.f([(*K[i], zu), (*K[j], zu), (*M[j], zo), (*M[i], zo)], S); B.leiste([(*K[i], zu), (*M[i], zo)], .26, .09, S, (np.sign(K[i][0] - cx), np.sign(K[i][1]), 5)); L = math.dist(K[i], K[j]); n = round(L / 1.45)
            for v in range(1, n): t = v / n; p = np.array(K[i]) + (np.array(K[j]) - K[i]) * t; q = np.array(M[i]) + (np.array(M[j]) - M[i]) * t; B.leiste([(*p, zu + .01), (*q, zo + .01)], .07, .06, S)
        ry = .25; B.f([(xr - s * .3, 5.5, zu), (xr - s * .3, -5., zu), (cx, ry, 22.4)], S); [B.f([(xr - s * .3, y, zu), (xa - s * 1.2, y, zu), (cx, ry, 22.4)], S) for y in (5.5, -5.)]; [B.leiste([(xr - s * .3, y, zu), (cx, ry, 22.4)], .24, .09, S, (s * .3, np.sign(y), 3)) for y in (5.5, -5.)]
        B.zug(M, 21., 23.7, S, lambda i, L: [q for j in range(5) for q in fen(.35 + (L - .7) * (j + .5) / 5, 22.45, (L - .7) / 5 - .14, 1., 'r', 2, 1, S, 'dim')]); kranz(B, M, [(0, 23.55), (.3, 23.62), (.3, 23.78), (0, 23.8)], S); B.pyramide(versatz(M, .3, True), 23.76, (cx, .1, 25.9), S, 0)
    # Portikus am Ostpavillon: Freitreppe, hohe Postamente, Säulen mit Bögen
    cx = 76.3; y0_, y1_ = 14.8, 19.3; b = 3.2; k = [(cx - b, y0_ - .1), (cx - b, y1_), (cx + b, y1_), (cx + b, y0_ - .1)]
    B.kasten(cx - b + .1, y0_ - .1, 0, 2 * b - .2, 2.4, 2.05, H, 'pave'); [B.kasten(cx - b + .3, y0_ + 2.3 + .2 * i, 0, 2 * b - .6, .32, 2.05 - .17 * (i + 1), H) for i in range(11)]
    for x in (-b + .1, 0, b - .1): B.kasten(cx + x - .62, y1_ - 1.2, 0, 1.24, 1.24, 2.05, H); B.kasten(cx + x - .7, y1_ - 1.28, 0, 1.4, 1.4, .35, H); B.kasten(cx + x - .69, y1_ - 1.27, 1.95, 1.38, 1.38, .18, H); B.saeule(cx + x, y1_ - .55, 2.12, 6.4, .3, H)
    for x in (-b + .1, b - .1): B.saeule(cx + x, y0_ + .3, 2.05, 6.4, .28, H); [B.kasten(cx + x - .1, y0_ + 1.2 + .7 * i, 2.0, .2, .12, .95, H) for i in range(3)]; B.kasten(cx + x - .16, y0_ + .5, 2.9, .32, 2.7, .14, H)
    bo = lambda c, r: [(c + r, -.3), (c - r, -.3)] + [(c - r * math.cos(t), r * math.sin(t)) for t in np.linspace(0, pi, 15)]
    B.loch(k[1], k[2], 6.4, [(0, 0), (6.4, 0), (6.4, 2.3), (0, 2.3)], [bo(1.63, 1.33) , bo(4.77, 1.33)], .62, H); B.loch(k[0], k[1], 6.4, [(0, 0), (4.6, 0), (4.6, 2.3), (0, 2.3)], [bo(2.25, 1.55)], .62, H); B.loch(k[2], k[3], 6.4, [(0, 0), (4.6, 0), (4.6, 2.3), (0, 2.3)], [bo(2.35, 1.55)], .62, H)
    for c in (cx - 1.57, cx + 1.57): B.leiste([(c - 1.42 * math.cos(t), y1_, 6.4 + 1.42 * math.sin(t)) for t in np.linspace(0, pi, 15)], .16, .07, H, (0, 1, 0))
    B.f([(cx - b, y0_, 8.55), (cx + b, y0_, 8.55), (cx + b, y1_, 8.55), (cx - b, y1_, 8.55)], H); kranz(B, k, [(0, 8.3), (.1, 8.36), (.1, 8.5), (.04, 8.55), (.04, 9.15), (.2, 9.25), (.2, 9.38), (.55, 9.62), (.55, 9.86), (.45, 9.95), (-1.2, 10.15)], H, False); B.f([(cx - b + 1, y0_, 10.12), (cx + b - 1, y0_, 10.12), (cx + b - 1, y1_ - 1, 10.12), (cx - b + 1, y1_ - 1, 10.12)], 'rf')
    for x, y, u in ((-b - .1, y1_ + .1, 1), (b + .1, y1_ + .1, -1), (0, y1_ + .1, 0)): f = [(-.35, 0), (.35, 0), (.3, .3), (.12, .62), (0, .75), (-.12, .62), (-.3, .3)]; B.loch((cx + x - .5, y + .15), (cx + x + .5, y + .15), 9.9, [(.5 + p, q) for p, q in f], [], .3, H)
    B.wand((cx - 1.6, y0_ + .14), (cx + 1.6, y0_ + .14), 2.05, 5.2, H, [lambda L: [*tuer(L / 2, 2.08, 2.1, 2.9, 'r', 'holz'), *[q for k in (-.52, .52) for z, h in ((2.3, .8), (3.25, 1.5)) for q in auf(L / 2 + k, z, .74, h, 'holz')]]]); B.f([(cx - 1.6, y0_, 5.2), (cx + 1.6, y0_, 5.2), (cx + 1.6, y0_ + .14, 5.2), (cx - 1.6, y0_ + .14, 5.2)], H)
    # Eingang am Westpavillon: Steinrahmen mit Verdachung auf Konsolen
    cx = -76.5; ye = 14.8; B.kasten(cx - 2.3, ye - .1, 0, 4.6, 1.9, .16, H); B.kasten(cx - 2.1, ye - .1, .1, 4.2, 1.45, .22, H)
    B.loch((cx - 1.75, ye + .75), (cx + 1.75, ye + .75), .3, [(0, 0), (.6, 0), (.6, 2.6)] + [(1.75 - 1.15 * math.cos(t), 2.6 + .5 * math.sin(t)) for t in np.linspace(0, pi, 11)][1:-1] + [(2.9, 2.6), (2.9, 0), (3.5, 0), (3.5, 4.1), (0, 4.1)], [], .8, H); B.wand((cx - 1.4, ye + .45), (cx + 1.4, ye + .45), .3, 3.9, 'dark', [lambda L: [*[q for k in (-.56, .56) for q in fen(L / 2 + k, .4, 1., 2.3, 'r', 1, 2, 'dark', 'hi')], *fen(L / 2, 2.85, 2.1, .5, 'r', 3, 1, 'dark', 'hi')]])
    kranz(B, [(cx - 1.75, ye - .05), (cx - 1.75, ye + .75), (cx + 1.75, ye + .75), (cx + 1.75, ye - .05)], [(0, 4.05), (.12, 4.1), (.12, 4.22), (.45, 4.4), (.45, 4.56), (-.85, 4.7)], H, False); [B.prisma([(cx + x - .17, ye + .65), (cx + x + .17, ye + .65), (cx + x + .17, ye + 1.07), (cx + x - .17, ye + 1.07)], 3.45, 4.15, H, None, H) for x in (-1.45, 1.45)]
    # ---- Ernst-August-Denkmal: Granitsockel mit Karnies, Reiter als eigene Plastik (blender/reiter.py) ----
    x, y = -1.2, 30.4; G = 'gr2'; hx, hy = 1.62, 2.55
    def block(prof):       # Rechteckprofil: [(z, Überstand)…]
        for (z0, e0), (z1, e1) in zip(prof, prof[1:]):
            A, C = [[(x - hx - e, y + hy + e, z), (x + hx + e, y + hy + e, z), (x + hx + e, y - hy - e, z), (x - hx - e, y - hy - e, z)] for z, e in ((z0, e0), (z1, e1))]
            for i in range(4): B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], G)
        z, e = prof[-1]; B.f([(x - hx - e, y + hy + e, z), (x + hx + e, y + hy + e, z), (x + hx + e, y - hy - e, z), (x - hx - e, y - hy - e, z)], G)
    block([(0, .95), (.12, .82), (.3, .66), (.5, .6), (.95, .6), (.96, .42), (1.7, .42), (1.72, .5), (1.82, .5), (1.95, .22), (2.02, .2), (2.1, 0.), (3.55, 0.), (3.62, .1), (3.72, .14), (3.86, .34), (3.98, .4), (4.1, .4), (4.12, .22), (4.2, .2)]); B.prisma([(x - 1.35, y - 2.35), (x + 1.35, y - 2.35), (x + 1.35, y + 2.35), (x - 1.35, y + 2.35)], 4.2, 4.42, 'brr')
    [B.schrift((x + sx * hx, y, z), (sx, 0), h, t, 'dh', 0., 'serif', .025) for sx in (1, -1) for z, h, t in ((3.2, .16, 'DEM'), (2.84, .27, 'LANDESVATER'), (2.6, .16, 'SEIN'), (2.24, .27, 'TREUES VOLK'))]; B.schrift((x, y + hy, 2.75), (0, 1), .2, 'ERNST AUGUST', 'dh', 0., 'serif', .025)
    r = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reiter.npz')); V = r['v']; B.net.grid([tuple(B.T((x + p[1], y + p[0] + .3, 4.42 + p[2]))) for p in V], [tuple(int(i) for i in t) for t in r['f']], 'brr', [(float(p[0]), float(p[2])) for p in V], 0, True)
    # ---- Bahnsteigdächer: nur auf der Karte (dort liegen die Gleise auf Straßenhöhe) ----
    if not B.karte: return
    for y0, y1 in ((-34., -23.), (-56., -43.), (-83.4, -67.), (-109., -95.)):
        m = (y0 + y1) / 2; B.kasten(-118., m - 4., 0, 200., 8., .9, 'be', 'pave'); B.kasten(-119., y0, 5.6, 200., y1 - y0, .5, 'zugs', 'rf', 'pl'); [B.kasten(x, m - .3, .9, .5, .6, 4.7, 'zugd') for x in np.arange(-114., 82., 9.)]; [B.kasten(x, m - .25, 5.35, 3., .5, .2, 'lampe') for x in np.arange(-112., 80., 9.)]
        a, b = -28., 27.5; B.zug([(a, y1 - 2), (b, y1 - 2), (b, y0 + 2), (a, y0 + 2)], 6.1, 7.4, 'zugs'); [B.f([(x, y1 - 2, 7.4), (x + 4.4, y1 - 2, 7.4), (x + 4.4, m, 8.4), (x, m, 8.4)], 'glh', .5) for x in np.arange(a, b - 1, 4.62)]; [B.f([(x, m, 8.4), (x + 4.4, m, 8.4), (x + 4.4, y0 + 2, 7.4), (x, y0 + 2, 7.4)], 'glh', .5) for x in np.arange(a, b - 1, 4.62)]; [B.leiste([(x, y1 - 2, 7.45), (x, m, 8.45), (x, y0 + 2, 7.45)], .22, .12, 'ws') for x in np.arange(a, b + 1, 4.62)]
