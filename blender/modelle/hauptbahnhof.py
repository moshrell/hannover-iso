# Hauptbahnhof (Stier, 1876–79) mit Ernst-August-Denkmal: Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -1.2
def bau(B):
    D, H, S = 'gb', 'st', 'sl'; Y1, Y0 = 15.2, -14.6
    def konsolen(L, z, ab=1.05): n = max(1, round((L - .4) / ab)); w = (L - .4) / n; return [q for i in range(n) for q in auf(.2 + w * (i + .5), z, w * .34, .95, H) + bogen(.2 + w * (i + .5), z + .3, w * .62, .75, .04)]
    def band(L, z0, z1, ab=.62, lo=()): return fugen(np.arange(z0, z1, ab), L, lo)
    def attika(a, b, z, eck=True, felder_=1):        # durchbrochene Brüstung mit Voluten-Akroterien
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]]); B.leiste([(*a, z - .1), (*b, z - .1)], .45, .75, H, (*m, 0)); B.leiste([(*a, z - .55), (*b, z - .55)], .3, .45, H, (*m, 0)); n = max(2, round(L / 1.15))
        B.leiste([(*(a - m * .1), z + .2), (*(b - m * .1), z + .2)], .3, .2, H); B.leiste([(*(a - m * .1), z + 1.05), (*(b - m * .1), z + 1.05)], .34, .18, H)
        for i in range(n): c = a + u * L * (i + .5) / n - m * .1; [B.leiste([(*(c + u * .32 * math.cos(t) + m * e), z + .64 + .32 * math.sin(t)) for t in np.linspace(0, 2 * pi, 13)[:-1]], .13, .1, H, (*(m if e > 0 else -m), 0), True) for e in (.08, -.08)]
        for k in range(felder_ + 1):
            for d in ((.3, 1.7) if k == 0 else (-.3, -1.7) if k == felder_ else (-.7, .7)): c = a + u * (L * k / felder_ + d) - m * .1; B.kasten(c[0] - .3, c[1] - .3, z + .1, .6, .6, 1.25, H); B.dreh(*c, [(z + 1.35, .34), (z + 1.5, .2), (z + 1.75, .38), (z + 2.05, .42), (z + 2.2, .1)], 'dh', 7)
    # ---- Empfangshalle ----
    X = 16.8; zt = 21.2; ax = (-9.75, 0, 9.75)
    def halle(vorn):
        def f(L):
            m = L / 2; lo = [(m + a, 8.) for a in ax]; t = [auf(m, 0, L, 4.4, H), ges(4.5), *band(L, 5.2, 13.8, .62, lo), ges(14.4), ges(14.9), ges(19.6)] + konsolen(L, 19.9)
            for v in (1.75, L - 1.75): t += auf(v, 4.6, 3.3, 15., 'gbh') + [q for z in np.arange(5.2, 14.2, .62) for q in lin([(v - 1.6, z), (v + 1.6, z)])] + feld(v, 16.2, 2., 2.6, 'gb', H)
            for v in (m - 4.87, m + 4.87): t += auf(v, 4.6, 1.5, 15., 'gbh') + [q for z in np.arange(5.2, 19.4, .62) for q in lin([(v - .72, z), (v + .72, z)])]
            for a in ax:
                t += [*auf(m + a, 4.7, 7.6, 9.4, H), *auf(m + a, 4.6, 6.7, 9.1, 'pls', 'b'), *[q for k in (.35, .8, 1.25) for q in bogen(m + a, 4.6, 4.7, 7.9, k)], *fen(m + a, 4.7, 4.7, 5.5, 'r', 4, 5, 'dark', 'hi'), *fen(m + a, 10.2, 4.7, 2.35, 'b', 6, 2, 'dark', 'hi'), *bogen(m + a, 10.2, 2.3, 1.2, .01)]
                t += [q for i in range(5) for u in [m + a + (i - 2) * 1.12] for q in fen(u, 15.5, .78, 3.2, 'b', 1, 3, 'dark') + bogen(u, 15.5, .78, 3.2, .13)] + auf(m + a, 15.2, 6., .25, H)
                t += [*fen(m + a, .3, 4.6, 3., 'r', 4, 1, 'dark', 'hi')] if vorn else []
            return t
        return f
    B.wand((-X, Y1), (X, Y1), 0, zt, D, [halle(True)]); B.wand((X, Y0), (-X, Y0), 0, zt, D, [halle(False)]); [B.wand(p, q, 0, zt, D, [lambda L: [*band(L, 15.6, 19.4), ges(14.4), ges(14.9), ges(19.6), *konsolen(L, 19.9), *[t for k in (-1, 1) for i in range(3) for u in [L / 2 + k * 8.4 + (i - 1) * 1.2] for t in fen(u, 15.9, .78, 2.8, 'b', 1, 3, 'dark') + bogen(u, 15.9, .78, 2.8, .13)]]]) for p, q in (((X, Y1), (X, Y0)), ((-X, Y0), (-X, Y1)))]
    for a, b, n in (((-X, Y1), (X, Y1), 3), ((X, Y1), (X, Y0), 1), ((X, Y0), (-X, Y0), 3), ((-X, Y0), (-X, Y1), 1)): attika(a, b, zt, True, n)
    for a in ax:         # Säulchen der Galerie, Vordach, Leuchtband
        for i in range(6): B.saeule(a + (i - 2.5) * 1.12, Y1 + .16, 15.4, 18.3, .13, H)
        B.schrift((a, Y1 + .32, 5.35), (0, 1), .5, 'HANNOVER HBF', 'ltr', 1., 'sans', .12) if a else None
        if a: B.kasten(a - 3.2, Y1 + .1, 5.1, 6.4, .2, 1.15, 'fin-b')
    B.f([(-14., Y1, 4.75), (14., Y1, 4.75), (14., Y1 + 3.4, 4.3), (-14., Y1 + 3.4, 4.3)][::-1], 'glh'); B.f([(-14., Y1, 4.77), (14., Y1, 4.77), (14., Y1 + 3.4, 4.32), (-14., Y1 + 3.4, 4.32)], 'glh'); [B.leiste([(x, Y1, 4.7), (x, Y1 + 3.4, 4.25)], .14, .2, 'zugd') for x in np.linspace(-14, 14, 13)]; B.leiste([(-14, Y1 + 3.4, 4.3), (14, Y1 + 3.4, 4.3)], .2, .2, 'zugd', (0, 1, 0)); [B.stab((x, Y1 + 3., 4.35), (x, Y1, 6.6), .05, 'zugd', 6) for x in (-14., -4.8, 4.8, 14.)]
    for x in (-14.8, 14.8): B.uhr((x, Y1 + .2, 17.5), (0, 1, 0), .95, 'clock', True, 'dh')
    for x in (-14.9, -4.87, 4.87, 14.9): B.kasten(x - .7, Y1, .8, 1.4, .18, 2.3, 'dark'); B.kasten(x - .55, Y1 + .1, 1., 1.1, .12, 1.9, 'lant')
    B.pyramide([(-X + 1.2, Y1 - 1.2), (X - 1.2, Y1 - 1.2), (X - 1.2, Y0 + 1.2), (-X + 1.2, Y0 + 1.2)], zt + .2, (0, .3, 27.4), 'zugd', 0); q = [(-X + 1.2, Y1 - 1.2), (X - 1.2, Y1 - 1.2), (X - 1.2, Y0 + 1.2), (-X + 1.2, Y0 + 1.2)]
    for i in range(4): a, b = np.array(q[i]), np.array(q[(i + 1) % 4]); [B.leiste([(*(a + (b - a) * t), zt + .25), (*(a + (b - a) * t + (np.array([0, .3]) - (a + (b - a) * t)) * min(.94, 2 * min(t, 1 - t))), zt + .25 + 6.95 * min(.94, 2 * min(t, 1 - t)))], .08, .1, 'zugd') for t in np.linspace(.04, .96, 22)]
    B.f([(*p, zt - .2) for p in [(-X, Y1), (X, Y1), (X, Y0), (-X, Y0)]], 'rf')
    # DB-Zeichen
    B.kasten(-1.75, Y1 - 1.2, 22.8, 3.5, .3, 2.5, 'ws'); B.leiste([(-1.55, Y1 - .88, 23.), (1.55, Y1 - .88, 23.), (1.55, Y1 - .88, 25.1), (-1.55, Y1 - .88, 25.1)], .22, .05, 'dbr', (0, 1, 0), True); B.schrift((0, Y1 - .88, 23.4), (0, 1), 1.3, 'DB', 'dbr', 1., 'sans', .06); [B.stab((x, Y1 - 1.3, 21.4), (x, Y1 - 1.3, 23.), .07, 'zugd', 6) for x in (-1.2, 1.2)]
    # ---- Seitenflügel ----
    y1, y0 = 9.4, -13.4; ze, zf = 12.4, 17.2
    for s in (1, -1):
        a, b = (X, 68.) if s > 0 else (-68., -X); L = b - a
        def dreier(L): n = 12; e = (L - 1.) / n; return [ges(8.2), ges(11.2), *band(L, 8.8, 11., .55, [(.5 + e * (i + .5), 3.) for i in range(n)]), *konsolen(L, 11.3, .9)] + [q for i in range(n) for k in (-1, 0, 1) for u in [.5 + e * (i + .5) + k * .98] for q in fen(u, 8.7, .7, 2.2, 'b', 1, 2, 'dark') + bogen(u, 8.7, .7, 2.2, .12)]
        B.wand((a, y1), (b, y1), 0, ze, D, [dreier]); B.wand((b, y0), (a, y0), 0, ze, D, [lambda L: [auf(L / 2, 0, L, 5., H), ges(5.1), *dreier(L)[1:], *[q for i in range(12) for u in [.5 + (L - 1) / 12 * (i + .5)] for q in fen(u, 5.4, 2.2, 2.6, 'b', 3, 3, 'dark') + bogen(u, 5.4, 2.2, 2.6, .25)]]])
        B.sattel(a, b, y0, y1, ze + .1, zf, 'zugd', .7); st = (zf - ze) / ((y1 - y0) / 2)
        for v, n in ((1, 1), (-1, -1)):            # Lichtbänder im Dach
            ym = (y0 + y1) / 2; f = lambda x, t: (x, ym + v * t, zf - t * st + .12); k = int(L / 4.2)
            for i in range(k): x = a + 1. + i * 4.2; q = [f(x, 7.4), f(x + 3.8, 7.4), f(x + 3.8, 3.2), f(x, 3.2)]; B.f(q if v > 0 else q[::-1], 'glh', .3); B.leiste(q, .12, .1, 'zugs', (0, v, 2), True); B.leiste([f(x + 1.9, 7.4), f(x + 1.9, 3.2)], .1, .08, 'zugs', (0, v, 2))
        # gläserne Ladenzeile
        ya = 14.2; a2, b2 = (a + .1, b - .2) if s > 0 else (a + .2, b - .1); B.wand((a2, ya), (b2, ya), 0, 7.8, 'zugd', [lambda L: [t for i in range(17) for u in [L * (i + .5) / 17] for t in fen(u, .2, L / 17 - .16, 3.5, 'r', 2, 1, 'zugd', 'hi') + auf(u, 3.9, L / 17 - .1, .7, 'dark') + (fen(u, 4.8, L / 17 - .16, 2.6, 'r', 2, 2, 'zugd', 'dim') if i % 3 else auf(u, 4.8, L / 17 - .16, 2.6, 'glg'))]]); B.f([(a2, ya, 7.8), (b2, ya, 7.8), (b2, y1, 8.1), (a2, y1, 8.1)], 'glh'); [B.leiste([(x, ya, 7.85), (x, y1, 8.15)], .1, .1, 'zugd') for x in np.linspace(a2, b2, 18)]; B.leiste([(a2, ya + .1, 7.7), (b2, ya + .1, 7.7)], .3, .3, 'zugd', (0, 1, 0))
        for x, t, m in ((a + 8, 'MARKTHALLE', 'ltr'), (a + 25, 'BUCH + PRESSE', 'lcy'), (a + 42, 'BÄCKEREI', 'lge')): B.schrift((x, ya + .08, 3.98), (0, 1), .48, t, m, 1., 'sans', .06)
    # ---- Eckpavillons ----
    zp = 19.6
    for s in (1, -1):
        a, b = (68., 85.) if s > 0 else (-86., -68.); cx = (a + b) / 2; E = [(a, Y1 - .4), (b, Y1 - .4), (b, Y0), (a, Y0)]
        def pav(i, L):
            n = 3 if L < 20 else 5; e = (L - 3.) / n; t = [auf(L / 2, 0, L, 1.4, H), ges(1.4), ges(4.6), ges(9.4), ges(9.9), ges(12.9), ges(18.), *konsolen(L, 18.2), *band(L, 5.2, 9.2, .62, [(1.5 + e * (j + .5), 2.7) for j in range(n)]), *band(L, 2., 4.4, .62, [(1.5 + e * (j + .5), 2.7) for j in range(n)])]
            for v in (.75, L - .75): t += auf(v, 1.5, 1.4, 16.5, 'gbh') + [q for z in np.arange(2., 17.8, .62) for q in lin([(v - .66, z), (v + .66, z)])]
            for j in range(n):
                u = 1.5 + e * (j + .5); t += [*fen(u, 1.6, 1.7, 2.7, 's', 2, 3, 'dark'), *bogen(u, 1.6, 1.7, 2.7, .25, 's'), *fen(u, 5.4, 1.8, 3.5, 'b', 2, 4, 'dark'), *bogen(u, 5.4, 1.8, 3.5, .22), *bogen(u, 5.4, 1.8, 3.5, .5), *[q for k in (-.55, .55) for q in fen(u + k, 10.4, .75, 2., 'b', 1, 2, 'dark') + bogen(u + k, 10.4, .75, 2., .12)]]
            k = 8 if L < 20 else 13; t += [q for j in range(k) for u in [1.9 + (L - 3.8) * (j + .5) / k] for q in fen(u, 13.6, .95, 3.4, 'b', 1, 3, 'dark') + bogen(u, 13.6, .95, 3.4, .16)]
            return t
        B.zug(E, 0, zp, D, pav); [attika(E[i], E[(i + 1) % 4], zp, True, 1) for i in range(4)]; B.pyramide([(p[0] + (1 if p[0] < cx else -1), p[1] + (1 if p[1] < 0 else -1)) for p in E], zp + .2, (cx, 0, 24.4), 'zugd', 0)
    # Portikus am Ostpavillon
    cx = 76.5; B.zug([(cx - 4.6, Y1 - .4), (cx - 4.6, 19.), (cx + 4.6, 19.), (cx + 4.6, Y1 - .4)], 8.4, 10., H, None, False); B.f([(cx - 4.6, Y1 - .4, 10.), (cx - 4.6, 19., 10.), (cx + 4.6, 19., 10.), (cx + 4.6, Y1 - .4, 10.)], 'rf')
    for x in (-4.2, 0, 4.2): B.kasten(cx + x - .7, 17.6, 0, 1.4, 1.4, 2.2, H); [B.saeule(cx + x + k * .3, 18.3, 2.2, 5.4, .22, H) for k in (-1, 1)]
    for x in (-2.1, 2.1): B.loch((cx + x - 2.1, 19.), (cx + x + 2.1, 19.), 5.4, [(0, 0), (4.2, 0), (4.2, 3.1), (0, 3.1)], [[(2.1 + 1.6 * math.cos(t), 1.6 * math.sin(t)) for t in np.linspace(0, pi, 13)]], .9, H)
    attika((cx - 4.8, 19.2), (cx + 4.8, 19.2), 10., True, 1)
    # ---- Ernst-August-Denkmal ----
    x, y = -1.2, 30.4; B.kasten(x - 2.3, y - 3.2, 0, 4.6, 6.4, .35, 'gr2'); B.kasten(x - 2., y - 2.9, .35, 4., 5.8, .35, 'gr2'); B.prisma([(x - 1.6, y - 2.5), (x + 1.6, y - 2.5), (x + 1.6, y + 2.5), (x - 1.6, y + 2.5)], .7, 3.9, 'gr2'); B.prisma([(x - 1.85, y - 2.75), (x + 1.85, y - 2.75), (x + 1.85, y + 2.75), (x - 1.85, y + 2.75)], 3.9, 4.3, 'gr2')
    [B.schrift((x + sx * 1.62, y, z), (sx, 0), .3, t, 'gold', 0., 'serif', .03) for sx in (1, -1) for z, t in ((2.9, 'DEM LANDESVATER'), (2.4, 'SEIN TREUES VOLK'))]; B.schrift((x, y + 2.52, 2.7), (0, 1), .26, 'ERNST AUGUST', 'gold', 0., 'serif', .03)
    K = 'brd'; z = 4.3; P = lambda a, b, c: (x + b, y + a, z + c)       # a = vorwärts (zum Platz)
    B.stab(P(-1.1, 0, 1.55), P(.9, 0, 1.75), .52, K, 12); [B.stab(P(a, b, .0), P(c, b, 1.5), r, K, 8) for a, b, c, r in ((-1.35, .28, -1.05, .15), (-1.0, -.28, -.95, .15), (.75, .26, .8, .14))]; B.stab(P(.85, -.26, 1.4), P(1.45, -.26, 1.), .14, K, 8); B.stab(P(1.45, -.26, 1.), P(1.3, -.26, .5), .1, K, 8); B.stab(P(.75, 0, 1.85), P(1.35, 0, 2.95), .3, K, 10); B.stab(P(1.25, 0, 2.95), P(1.95, 0, 2.55), .19, K, 9); [B.stab(P(1.3, b, 3.), P(1.3, b * 1.2, 3.35), .05, K, 6) for b in (-.1, .1)]; B.stab(P(-1.5, 0, 1.75), P(-2., 0, .7), .16, K, 8)
    B.stab(P(-.1, 0, 2.1), P(-.05, 0, 3.3), .36, K, 10); B.stab(P(-.05, 0, 3.3), P(-.02, 0, 3.55), .16, K, 8); B.stab(P(0, 0, 3.5), P(0, 0, 3.85), .19, K, 9); B.stab(P(0, 0, 3.85), P(-.02, 0, 4.35), .22, K, 10); B.stab(P(0, 0, 4.35), P(0, 0, 5.05), .06, K, 7); [(B.stab(P(.05, b, 2.2), P(.5, b * 1.25, 1.5), .16, K, 8), B.stab(P(.5, b * 1.25, 1.5), P(.2, b * 1.2, .8), .12, K, 8)) for b in (-.42, .42)]; B.stab(P(0, .36, 3.2), P(.5, .3, 2.5), .11, K, 7); B.stab(P(0, -.36, 3.2), P(.35, -.55, 2.5), .11, K, 7); [B.f([P(-.2, -.45, 3.3), P(-.2, .45, 3.3), P(-1.1, .55, 1.95), P(-1.1, -.55, 1.95)][::s], K) for s in (1, -1)]
    # Lichtschacht zur Passage (Niki-de-Saint-Phalle-Promenade)
    q = [(-5.4, 56.), (3.2, 56.), (3.2, 40.), (-5.4, 40.)]
    for i in range(4): a, b = q[i], q[(i + 1) % 4]; B.prisma([a, b, tuple(np.array(b) * .96 + np.array([-1.1, 48.]) * .04), tuple(np.array(a) * .96 + np.array([-1.1, 48.]) * .04)], 0, 1.1, 'be')
    B.f([(*p, .12) for p in q], 'dark'); [B.kasten(-4.9, 41. + k * 1.2, .13, 7.6, .5, .1 + 0 * k, 'lant' if k % 4 == 0 else 'court') for k in range(12)]
    # ---- Bahnsteigdächer: nur auf der Karte (dort liegen die Gleise auf Straßenhöhe) ----
    if not B.karte: return
    for y0, y1 in ((-34., -23.), (-56., -43.), (-83.4, -67.), (-109., -95.)):
        m = (y0 + y1) / 2; B.kasten(-118., m - 4., 0, 200., 8., .9, 'be', 'pave'); B.kasten(-119., y0, 5.6, 200., y1 - y0, .5, 'zugs', 'rf', 'pl'); [B.kasten(x, m - .3, .9, .5, .6, 4.7, 'zugd') for x in np.arange(-114., 82., 9.)]; [B.kasten(x, m - .25, 5.35, 3., .5, .2, 'lampe') for x in np.arange(-112., 80., 9.)]
        a, b = -28., 27.5; B.zug([(a, y1 - 2), (b, y1 - 2), (b, y0 + 2), (a, y0 + 2)], 6.1, 7.4, 'zugs'); [B.f([(x, y1 - 2, 7.4), (x + 4.4, y1 - 2, 7.4), (x + 4.4, m, 8.4), (x, m, 8.4)], 'glh', .5) for x in np.arange(a, b - 1, 4.62)]; [B.f([(x, m, 8.4), (x + 4.4, m, 8.4), (x + 4.4, y0 + 2, 7.4), (x, y0 + 2, 7.4)], 'glh', .5) for x in np.arange(a, b - 1, 4.62)]; [B.leiste([(x, y1 - 2, 7.45), (x, m, 8.45), (x, y0 + 2, 7.45)], .22, .12, 'ws') for x in np.arange(a, b + 1, 4.62)]
