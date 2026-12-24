# Burgbergturm Gehrden (Fr. Krull, 1897/98): Achteck aus Bruchstein, Ruine der Waldwirtschaft. Lage/Höhen LGLN (Luftbild, DOM1), Gliederung nach Fotos (Wikimedia Commons, pizzatravel). x = Eingangsseite (Osten)
# Vereinfacht: Rückseite (Westen) des Schuppens und Innenwände der Ruine
from modell import *
BLICK = .55; KIRCHE = 0
S, H, Z = 'rst', 'dh', 'rk'
def okt(r): f = r / math.cos(pi / 8); return [(f * math.cos(pi + pi / 8 - i * pi / 4), f * math.sin(pi + pi / 8 - i * pi / 4)) for i in range(8)]      # Fläche i: 0 W, 2 S, 4 O, 6 N
def fenster(L, z, lit=None, lade=False): u = L / 2; return auf(u, z - .1, 1.15, 1.75, H, 'g') + fen(u, z, .78, 1.42, 'g', 2, 3, 'tm', lit) + auf(u, z - .24, 1.3, .16, H) + (auf(u + .82, z, .4, 1.25, 'gus', 'g') if lade else [])
def turm(B):
    r0, r1 = 3.55, 3.3
    def unten(i, L): return [auf(L / 2, 0, L, .5, H)] + ([auf(L / 2, .3, 1.9, 2.65, H), auf(L / 2, .4, 1.5, 2.4, 'dark')] if i == 4 else [fenster(L, 1.5, 'dim')] if i == 0 else [])
    def oben(i, L):
        t = []
        if i == 4: t = [fenster(L, 5.55, 'hi', True), fenster(L, 10.2, '', True), fenster(L, 14.75, 'hi', True)]
        if i in (0, 2, 6): t = [fenster(L, 7.2, ''), fenster(L, 11.6, 'hi' if i == 2 else '')]
        if i % 2 == 0: t += [auf(L / 2, 18.30, .95, .95, H, 'o'), fen(L / 2, 18.45, .62, .62, 'o', 1, 1, 'tm', '')]
        return t + ([auf(L / 2, z, .1, .8, 'iron') for z in (8.3, 12.9, 17.2)] if i == 4 else [])
    B.zug(okt(r0), 0, 5., S, unten); B.zug(okt(r1), 4.95, 19.75, S, oben)
    for r, z, h, m in ((3.72, 4.9, .14, H), (3.6, 5.03, .16, H), (3.42, 19.60, .22, Z), (3.62, 20.20, .2, Z), (3.72, 20.40, .55, Z), (3.8, 20.93, .14, H)): B.prisma(okt(r), z, z + h, m, m, m)
    P = okt(3.42); B.prisma(P, 19.75, 20.45, 'rz2', Z, Z)
    for a, b in zip(P, P[1:] + P[:1]):      # Konsolfries aus Ziegeln
        a, b = np.array(a), np.array(b); n = (a + b) / np.linalg.norm(a + b); L = math.dist(a, b)
        for k in range(6): p = a + (b - a) * (k + .5) / 6; d = (b - a) / L; B.prisma([tuple(p + d * s * .13 + n * e) for s, e in ((-1, -.05), (1, -.05), (1, .17), (-1, .17))], 19.83, 20.23, Z, Z, Z)
    Q = okt(3.55)         # Brüstung aus Metallprofil, Aussichtsplattform
    for a, b in zip(Q, Q[1:] + Q[:1]):
        L = math.dist(a, b); B.loch(a, b, 21.05, [(0, 0), (L, 0), (L, 1.05), (0, 1.05)], [], .09, 'eds'); n = (np.array(a) + b) / np.linalg.norm(np.array(a) + b)
        for k in range(10): p = np.array(a) + (np.array(b) - a) * (k + .5) / 10; B.leiste([(*p, 21.09), (*p, 22.05)], .11, .07, 'blei', (*n, 0))
        B.leiste([(*a, 22.12), (*b, 22.12)], .16, .06, 'blei')
    G = okt(1.75); B.zug(G, 21.05, 23.35, 'blei', lambda i, L: [auf(L / 2, .25 + 21.05, L - .2, 1.8, 'dark'), fen(L / 2, 21.35, L - .28, 1.65, 'r', 1, 2, 'blei', 'dim')]); B.prisma(okt(2.), 23.30, 23.45, 'blei', 'blei', 'blei'); B.pyramide(okt(2.), 23.43, (0, 0, 24.05), 'glh')
    B.stab((0, 0, 23.85), (0, 0, 28.15), .1, 'eds', 8)       # Funkmast mit drei Antennen
    for i in range(3):
        a = 2 * pi * i / 3 + .4; c, s = math.cos(a) * .42, math.sin(a) * .42; B.stab((0, 0, 26.15), (c, s, 26.15), .035, 'eds', 6); B.stab((0, 0, 27.65), (c, s, 27.65), .035, 'eds', 6); B.kasten(c - .14, s - .14, 25.85, .28, .28, 2.1, 'ws', 'ws', 'ws')
    # Tür: zwei offene Flügel, Stufen; Schaukasten auf der Südostseite
    x = r0; [B.kasten(x + .02, s * .8 - (.06 if s > 0 else 0), .4, .72, .06, 2.35, 'holz', 'holz', 'holz') for s in (-1, 1)]
    for i in range(4): B.kasten(x - .1, -1.9 - .12 * i, 0, 1.1 + .36 * i, 3.8 + .24 * i, .4 - .1 * i, H, H)
    c, s = math.cos(pi / 4), math.sin(pi / 4); K = lambda e, u, z: ((r0 + e) * c - u * s, (r0 + e) * s + u * c, z)
    B.f([K(.13, -.55, 1.2), K(.13, .55, 1.2), K(.13, .55, 2.6), K(.13, -.55, 2.6)], 'holz'); B.f([K(.16, -.45, 1.3), K(.16, .45, 1.3), K(.16, .45, 2.5), K(.16, -.45, 2.5)], 'ws')
def mauer(B, a, b, h, loecher=(), d=.55, zacken=0, blend=()):       # Ruinenmauer mit unruhiger Krone, Blendbögen
    L = math.dist(a, b); rn = np.random.default_rng(int(abs(a[0] * 31 + b[1] * 17)) + 5); k = max(2, int(L / 1.1)); top = [(L * i / k, h + (rn.uniform(-zacken, zacken * .4) if 0 < i < k else 0)) for i in range(k + 1)]
    B.loch(a, b, 0, [(0, 0), (L, 0)] + top[::-1], [oeff(u, z, w, q, 'r') for u, z, w, q in loecher], d, S)
    a, b = np.array(a, float), np.array(b, float); e = (b - a) / L; n = np.array([-e[1], e[0]])
    for u, z, w, q in blend:
        A = [(w / 2 * math.cos(t), q - w * .32 + w * .32 * math.sin(t)) for t in np.linspace(0, pi, 11)]; F = lambda x, y, o: (*(a + e * (u + x) + n * o), z + y)
        B.f([F(x, y, .05) for x, y in [(-w / 2, 0), (w / 2, 0)] + A], 'kc'); B.leiste([F(x, y, 0) for x, y in [(w / 2, 0)] + A + [(-w / 2, 0)]], .24, .14, 'sg', (*n, 0))
        B.leiste([(*(a + e * (u - w / 2 - .3) + n * .02), z - .08), (*(a + e * (u + w / 2 + .3) + n * .02), z - .08)], .18, .2, H, (*n, 0))
    B.leiste([(*(a + e * x - n * d / 2), z + .01) for x, z in top], d + .08, .06, 'grf')
def ruine(B):
    # Umlaufrichtung: Außenseite rechts (Westen → Süden → Osten → Norden)
    mauer(B, (4.4, 13.2), (4.4, 2.), 3.6, (), .5, .12, [(2.6, .45, 1.6, 2.55), (6., .45, 1.6, 2.55)])
    mauer(B, (-6.3, 1.9), (-6.3, 13.1), 3.6, [(3., 1., 1.1, 1.8), (7., 1., 1.1, 1.8)], .5, .25); mauer(B, (-3.2, 1.9), (-6.3, 1.9), 3.6, (), .5, .1)
    x0, x1, y0, y1 = -8.9, 6.8, 13.1, 23.6
    mauer(B, (x1, y1), (x1, y0), 5.1, (), .55, .1, [(3., 1., 1.7, 2.6), (7.6, 1., 1.7, 2.6)]); mauer(B, (x0, y1), (x1, y1), 5.1, [(2.4, 1.1, 1.3, 2.2), (6., 1.1, 1.3, 2.2), (9.8, 1.1, 1.3, 2.2), (13.3, 1.1, 1.3, 2.2)], .55, .15)
    mauer(B, (x0, y0), (x0, y1), 5.1, [(3., 1.1, 1.3, 2.2), (7.3, 1.1, 1.3, 2.2)], .55, .3); mauer(B, (x1, y0), (x0, y0), 4.6, [(4.6, .1, 1.3, 2.4), (9.6, .1, 1.3, 2.4)], .55, .25)
    for x in (-4.6, -1., 3.1): B.kasten(x - .11, y0 - .1, 4.45, .22, y1 - y0 + .1, .24, 'holz', 'holz', 'holz')      # freiliegende Deckenbalken
    for x in (-3.2, .2, 2.4): B.kasten(x - .1, 5.2, 3.3, .2, 8., .22, 'holz', 'holz', 'holz')
    B.f([(x0, y0, .06), (x1, y0, .06), (x1, y1, .06), (x0, y1, .06)], 'grf'); B.f([(-6.3, 1.9, .05), (4.4, 1.9, .05), (4.4, 13.1, .05), (-6.3, 13.1, .05)], 'grf')
def stumpf(B):       # hoher Mauerrest mit Spitzbogenschlitz an der Südostecke des Turms
    a, b = (4.4, 4.1), (3.3, 1.35); L = math.dist(a, b); P = [(0, 0), (L, 0), (L, 7.5), (2.3, 7.35), (2.2, 7.9), (1.6, 8.), (1.35, 7.5), (.95, 7.2), (.85, 6.), (.45, 5.5), (.35, 4.7), (0, 4.4)]; B.loch(a, b, 0, P, [oeff(1.65, 5.3, .42, 1.55, 'g')], .6, S)
    B.f([(*(np.array(a) + (np.array(b) - a) * u / L + np.array([-.2, .08])), z) for u, z in ((1.4, 5.2), (1.9, 5.2), (1.9, 6.95), (1.4, 6.95))], 'dark')
def schuppen(B):       # niedriger Anbau im Norden, in Wirklichkeit grün gestrichen, auf Wunsch neutral, flaches Pultdach
    P = [(-5.7, 1.7), (-3., 1.7), (2.95, -1.6), (2.95, -5.7), (-2.2, -6.1), (-5.7, -2.8)]; zt = lambda p: 4.1 - .16 * max(0, math.hypot(*p) - 3.3)
    U = [(-5.7, -2.8), (-5.7, 1.7), (-3., 1.7)]
    for a, b in ((P[5], P[0]), (P[0], P[1]), (P[3], P[4]), (P[4], P[5])): B.f([(*a, 0), (*b, 0), (*b, zt(b)), (*a, zt(a))], 'hex:77705f')
    a, b = P[2], P[3]; B.f([(*b, 0), (*a, 0), (*a, zt(a)), (*b, zt(b))], 'hex:77705f'); x = 3.; B.f([(x, -4.55, .1), (x, -3.35, .1), (x, -3.35, 2.2), (x, -4.55, 2.2)], 'dark'); B.f([(x + .02, -4.45, .1), (x + .02, -3.45, .1), (x + .02, -3.45, 2.1), (x + .02, -4.45, 2.1)], 'holz')
    c = (-.8, -2.6); z0 = 4.05; R = [(p[0] + (p[0] - c[0]) * .06, p[1] + (p[1] - c[1]) * .06) for p in P]
    for i in range(6): a, b, p, q = R[i], R[(i + 1) % 6], P[i], P[(i + 1) % 6]; B.f([(*a, zt(p) + .02), (*b, zt(q) + .02), (*c, z0 + .06)], 'rf'); B.f([(*a, zt(p) - .1), (*b, zt(q) - .1), (*b, zt(q) + .02), (*a, zt(p) + .02)], 'holz'); B.f([(*a, zt(p) - .1), (*b, zt(q) - .1), (*c, z0 - .06)], 'holz')
def bau(B):
    turm(B); ruine(B); stumpf(B); schuppen(B)
