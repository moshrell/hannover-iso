# St. Bonifatius Gehrden (Maximilian Jagielski, 1910/11, erweitert 1980/81): Grundriss OSM, Höhen LGLN (DOM1), Gliederung nach Fotos (Wikimedia Commons, gehrdener-ansichten.de)
# x zeigt nach Süden (Schauseite bei -x = Norden), +y = Westen, -y = Osten (Turm). Ohne Foto-Beleg: Westseite, Flachbau im Westen. Zweistufiges Dach des Altbaus nach den Ansichtskarten um 1915 und 1962 (gehrdener-ansichten.de)
from modell import *
from modell import _bo
BLICK = 2.15; KIRCHE = 1
G, W, N, D, C = 'plo', 'ws', 'dq', 'tl', 'cu'; YM = -.95
def oval(u, z, w, h): return _ell(u, z, w + .5, h + .5, W) + _efen(u, z, w, h)
def _ell(u, z, w, h, m): return [{'c': m, 's': [{'p': [(u + w / 2 * math.cos(t), z + h / 2 * math.sin(t)) for t in np.linspace(0, 2 * pi, 25)[:-1]]}]}]
def _efen(u, z, w, h, lit='dim'): return [{'c': 'wn ' + lit + ' r:tm', 's': [{'p': [(u + w / 2 * math.cos(t), z + h / 2 * math.sin(t)) for t in np.linspace(0, 2 * pi, 21)[:-1]]}]}, {'c': 'mul r:tm', 'b': .06, 's': [{'z': False, 'p': [(u - w / 2, z), (u + w / 2, z)]}, {'z': False, 'p': [(u, z - h / 2), (u, z + h / 2)]}]}]
def rund(u, z, w, h, nz=3, bank='bk', nx=2, lit='dim'): return auf(u, z - .02, w + .5, h + .27, W, 'b') + fen(u, z, w, h, 'b', nx, nz, 'tm', lit, .06) + auf(u, z - .2, w + .5, .2, bank)
def schweif():       # rechte Hälfte des geschweiften Giebels (Abstand zur Mitte, Höhe)
    return [(6.55, 6.25), (6.45, 6.62), (6.22, 6.93), (6.02, 7.3), (5.88, 7.62), (5.76, 8.1), (5.6, 8.65), (5.33, 9.1), (5.08, 9.72), (4.75, 10.18), (4.35, 10.58), (3.95, 11.02), (3.55, 11.55), (3.15, 12.2), (2.72, 12.98), (2.4, 13.5), (2., 13.98), (1.55, 14.38), (.8, 15.06), (0, 15.75)]
def saum(B, U, a, y, d, b):       # heller Rand als ein durchgehender Körper: Linie U (u, z), halbe Breite a
    for g in [sg.LineString(U).buffer(b, cap_style='flat', join_style='round')]: B.loch((-a, y), (a, y), 0, [(a + u, z) for u, z in list(g.exterior.coords)[:-1]], [], d, W)
def front(B):
    B.system(-15.1, YM, pi / 2); R = schweif(); zo = 15.75; a = 6.55      # örtlich: u nach rechts (von vorn gesehen nach Westen), Außenseite +y
    U = [(-u, z) for u, z in R] + R[::-1][1:]; F = [(a + u, zo - z) for u, z in U] + [(2 * a, zo - .0), (0, zo - .0)]
    T = [auf(a, 0, 2 * a, .9, N)]
    for s in (-1, 1): T += [auf(a + s * 2.35, 3.6, .46, 9.85, W), rund(a + s * 1.2, 4.75, 1.2, 2.35), oval(a + s * 1.2, 8.75, 1.15, .72), auf(a + s * 5.08, 3.6, .36, 5.7, W)]
    T += [oval(a, 12., .75, 1.25)]
    B.wand((-a, 0), (a, 0), 0, zo, G, T, F); B.loch((-a, -.42), (a, -.42), 0, [(0, 0), (2 * a, 0)] + [(a + u, z) for u, z in U[::-1]], [], .25, G)
    V = [(-a, 0)] + U + [(a, 0)]; [B.f([(p[0], 0, p[1]), (q[0], 0, q[1]), (q[0], -.45, q[1]), (p[0], -.45, p[1])], G) for p, q in zip(V, V[1:])]
    saum(B, [(u * .975, z - .12) for u, z in U], a, .16, .86, .24)
    for s in (-1, 1): B.leiste([(s * 1.2 + x, .0, 8.75 + y) for x, y in [(-1.02, -.28), (-.88, -.02)] + [(.80 * math.cos(t), .1 + .56 * math.sin(t)) for t in np.linspace(pi * .9, pi * .1, 9)] + [(.88, -.02), (1.02, -.28)]], .15, .09, W, (0, 1, 0))       # geschwungene Verdachung der Ovalfenster
    B.schrift((0, .0, 13.15), (0, 1, 0), .72, 'IHS', 'iron', art='serif', auf_=.1, fett=False); B.kasten(-.04, -.02, 13.5, .08, .11, 1.2, 'iron', 'iron', 'iron'); B.kasten(-.22, -.02, 14.3, .44, .10, .08, 'iron', 'iron', 'iron')
    # Giebelkreuz aus Schmiedeeisen
    B.kasten(-.3, -.55, 15.5, .6, .6, .42, W, W, W); y = -.25; B.stab((0, y, 15.85), (0, y, 17.5), .05, 'iron', 6); B.stab((-.5, y, 16.95), (.5, y, 16.95), .05, 'iron', 6)
    for cx, cz, r in ((0, 16.95, .27), (0, 17.5, .13), (-.5, 16.95, .13), (.5, 16.95, .13)): B.leiste([(cx + r * math.cos(t), y, cz + r * math.sin(t)) for t in np.linspace(0, 2 * pi, 13)], .06, .06, 'iron', (0, 1, 0))
    for s in (-1, 1): B.leiste([(s * x, y, z) for x, z in ((.26, 15.9), (.3, 16.05), (.2, 16.2), (.04, 16.45))], .06, .06, 'iron', (0, 1, 0))
    # Vorhalle mit Pultdach zwischen den Eckpfeilern
    d = 1.25; b = 5.46; e = d + .35; zu = 3.0; zw = 4.3; B.wand((-b, d), (b, d), 0, 3.15, G, [auf(b, 0, 2 * b, .55, N)] + [t for s in (-1, 1) for t in oval(b + s * 4.05, 2.2, 1., .62)])
    for x in (-b, b): B.f([(x, -.05, 0), (x, d, 0), (x, d, 3.1), (x, -.05, 4.15)], G)
    k = b + .04; B.f([(-k, e, zu), (k, e, zu), (k, -.02, zw), (-k, -.02, zw)], 'gr'); B.f([(-k, e, zu - .12), (k, e, zu - .12), (k, d - .1, zu + .1), (-k, d - .1, zu + .1)], 'holz'); B.leiste([(-k, e + .02, zu - .05), (k, e + .02, zu - .05)], .17, .13, 'kup', (0, 1, 0))
    for x in (-k, k): B.f([(x, e, zu - .12), (x, e, zu), (x, -.02, zw), (x, -.02, zw - .2)], 'holz')
    # Portalgiebel aus Bruchstein mit weißem, geschweiftem Rand
    y = d + .85; w = 2.75; K = [(w, 2.1), (2.4, 2.55), (2.1, 3.15), (1.5, 4.), (0, 5.5)]; Q = [(w + u, z) for u, z in K]; Q = [(0, 0), (2 * w, 0)] + Q + [(w - u, z) for u, z in K[::-1][1:]]
    O = lambda r: [(w - r, .3)] + [(w - r * math.cos(t), 1.75 + r * .78 * math.sin(t)) for t in np.linspace(0, pi, 15)] + [(w + r, .3)]
    B.loch((-w, y), (w, y), 0, Q, [O(1.55)[::1]], .4, N); B.loch((-w + .1, y - .38), (w - .1, y - .38), 0, [(p[0] - .1, p[1]) for p in [(.3, 0), (2 * w - .3, 0), (2 * w - .3, 2.1), (w, 4.6), (.3, 2.1)]], [[(p[0] - .1, p[1]) for p in O(1.35)]], .3, 'dh')
    B.wand((-1.7, d + .06), (1.7, d + .06), 0, 3.2, 'holz', [lambda L: [auf(L / 2, .3, .06, 2.7, 'dark'), auf(L / 2, 1.95, L, .1, 'dark')] + [q for s in (-1, 1) for q in auf(L / 2 + s * .65, .5, .9, 1.3, 'kbr')] + [q for s in (-1, 1) for q in fen(L / 2 + s * .55, 2.12, .7, .55, 'r', 2, 1, 'holz', 'hi')]])
    for s in (1, -1):
        B.f([(s * w, y, 0), (s * w, 0, 0), (s * w, 0, 2.1), (s * w, y, 2.1)], N)
        for p, q in zip(K, K[1:]): B.f([(s * p[0], y - .1, p[1] - .02), (s * p[0], 0, p[1] - .02), (s * q[0], 0, q[1] - .02), (s * q[0], y - .1, q[1] - .02)], 'gr')
    saum(B, [(-u, z) for u, z in K] + K[::-1][1:], w, y + .12, .6, .13)
    B.kasten(-1.9, y - .3, 0, 3.8, 1., .3, 'dh', 'dh'); B.kasten(-2.2, y + .3, 0, 4.4, .75, .15, 'dh', 'dh')
    for s in (-1, 1): pfeiler(B, s * 5.88, 0., (0, 1), 4.6, .95, 1.3); B.strebe(s * 6.5, -.32, (s, 0), .8, [(0, 2.9, .6)], N, G)
    B.system()
def pfeiler(B, x, y, n, h=4.6, b=.95, t0=1.15):       # Pfeiler aus Bruchstein, steht gerade vor der Wand, mit hoher weißer Haube
    B.strebe(x, y, n, b, [(0, h - 1.3, t0), (h - 1.3, h, .74)], N, N); n = np.array(n, float); q = np.array([-n[1], n[0]]); p = np.array([x, y]); w = b / 2 + .11; Q = lambda s, e, z: (*(p + q * s * w + n * e), z); z0, z1, z2 = h - .12, h + .55, h + .95; o = [(-.3, z0), (.84, z0), (.84, z1), (.55, z2), (-.3, z2)]
    for (e0, a), (e1, c) in zip(o, o[1:] + o[:1]): B.f([Q(-1, e0, a), Q(1, e0, a), Q(1, e1, c), Q(-1, e1, c)], W)
    for s in (-1, 1): B.f([Q(s, e, z) for e, z in o], W)
def turm(B):
    x0, x1, y0, y1 = -14.9, -10.2, -10.6, -5.9; z = 16.2; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    def T(i, L): m = L / 2; return [auf(m, 0, L, .8, N)] + [q for s in (0, 1) for j in range(8) for w in [1.15 if j % 2 else .75] for q in auf(w / 2 if s == 0 else L - w / 2, .8 + j * .42, w, .4, N)] + (auf(m, 1.85, 1.0, 1.25, N, 's') + fen(m, 2.05, .62, .82, 's', 2, 1, 'tm', 'off') + rund(m, 4.5, .8, 1.4, 2) + oval(m, 9.4, .66, .74) + rund(m, 13.1, .85, 1.4, 2, lit='off') if i != 1 else []) + auf(m, z - .3, L, .3, W)
    P = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)]; B.zug(P, 0, z, G, lambda i, L: [T(i, L)]); 
    pfeiler(B, x0, y0 + .5, (-1, 0), 4.4, .95, 1.2); pfeiler(B, x1 - .5, y0, (0, -1), 4.4, .95, 1.2)
    # Kupferhaube: Traufe, Glockengeschoss mit Schallläden, Einzug, Laterne, Glocke
    sq = lambda r, k=0.: [(cx + a * r, cy + b * r * (1 - k)) if j else (cx + a * r * (1 - k), cy + b * r) for a, b, j in ((-1, -1, 0), (-1, -1, 1), (-1, 1, 1), (-1, 1, 0), (1, 1, 0), (1, 1, 1), (1, -1, 1), (1, -1, 0))]
    def ring(za, ra, ka, zb, rb, kb, m=C):
        A, E = sq(ra, ka), sq(rb, kb)
        for i in range(8): a, b, c, d = A[i], A[(i + 1) % 8], E[(i + 1) % 8], E[i]; math.dist(a, b) + math.dist(c, d) > .02 and (B.f([(*a, za), (*b, za), (*c, zb)], m), B.f([(*a, za), (*c, zb), (*d, zb)], m)); B.leiste([(*a, za), (*d, zb)], .09, .07, m, (a[0] - cx, a[1] - cy, .5)) if m == C else None
    B.kasten(cx - 2.75, cy - 2.75, z - .05, 5.5, 5.5, .2, C, C, C); ring(z + .15, 2.72, .02, z + .75, 2.2, .3); ring(z + .75, 2.2, .3, z + 2.35, 2.1, .34, 'patd'); B.prisma(sq(2.32, .34), z + 2.3, z + 2.5, C, C, C)
    ring(z + 2.5, 2.25, .34, z + 3.1, 1.95, .4); ring(z + 3.1, 1.95, .4, z + 4.1, 1.55, .42); B.prisma(sq(1.76, .42), z + 4.05, z + 4.2, C, C, C)
    for a in range(4):
        B.system(cx, cy, a * pi / 2); y = 2.2; B.wand((-.75, y + .06), (.75, y + .06), z + .55, z + 2.7, C, [auf(.75, z + .75, 1.1, 1.5, 'dark'), lam(.75, z + .8, .95, 1.4, 'r')], [(0, .35), (.35, .08), (.75, 0), (1.15, .08), (1.5, .35), (1.5, 2.15), (0, 2.15)]); B.leiste([(-.85, y + .1, z + 2.32), (-.4, y + .1, z + 2.62), (0, y + .1, z + 2.72), (.4, y + .1, z + 2.62), (.85, y + .1, z + 2.32)], .3, .12, C, (0, 1, 0)); [B.f([(s * .75, y + .06, z + .55), (s * .75, 1.6, z + .55), (s * .75, 1.6, z + 2.35), (s * .75, y + .06, z + 2.35)], C) for s in (1, -1)]; B.f([(-.75, y + .06, z + 2.35), (0, y + .06, z + 2.68), (0, 1.3, z + 2.68), (-.75, 1.3, z + 2.35)], C); B.f([(.75, y + .06, z + 2.35), (0, y + .06, z + 2.68), (0, 1.3, z + 2.68), (.75, 1.3, z + 2.35)], C); B.system()
    r = 1.5; O = [(cx + r / math.cos(pi / 8) * math.cos(pi + pi / 8 - i * pi / 4), cy + r / math.cos(pi / 8) * math.sin(pi + pi / 8 - i * pi / 4)) for i in range(8)]; L = math.dist(O[0], O[1]); zl = z + 4.2
    for i in range(8): B.loch(O[i], O[(i + 1) % 8], zl, [(0, 0), (L, 0), (L, 1.95), (0, 1.95)], [oeff(L / 2, .3, .62, 1.35, 'b')], .14, C)
    B.prisma([(cx + (p[0] - cx) * .72, cy + (p[1] - cy) * .72) for p in O], zl - .02, zl + 1.9, 'dark')
    B.dreh(cx, cy, [(zl + 1.85, 1.4), (zl + 1.9, 1.84), (zl + 2., 1.84), (zl + 2.12, 1.72), (zl + 2.5, 1.62), (zl + 2.9, 1.38), (zl + 3.2, 1.05), (zl + 3.6, .6), (zl + 3.85, .25), (zl + 4.05, .12)], C, 8); zt = zl + 4.; B.dreh(cx, cy, [(zt, .06), (zt + .1, .12), (zt + .22, .2), (zt + .38, .23), (zt + .54, .17), (zt + .62, .03)], 'gold', 12); B.stab((cx, cy, zt + .5), (cx, cy, zt + 1.35), .03, 'gold', 6)
    H = [(-.36, .24), (-.43, .47), (-.26, .53), (-.14, .34), (.07, .33), (.15, .53), (.26, .58), (.33, .48), (.4, .43), (.29, .4), (.24, .17), (.05, .05), (-.17, .09)]
    for s in (1, -1): B.platte((cx, cy + s * .03, zt + 1.25), (1, 0, 0), (0, 0, 1), sg.Polygon(H), 'gold', 0., (0, s, 0))
    [B.f([(cx + a[0], cy + .03, zt + 1.25 + a[1]), (cx + b[0], cy + .03, zt + 1.25 + b[1]), (cx + b[0], cy - .03, zt + 1.25 + b[1]), (cx + a[0], cy - .03, zt + 1.25 + a[1])], 'gold') for a, b in zip(H, H[1:] + H[:1])]
def schiff(B):
    m = YM; x0, x1, zf = -14.6, 2.6, 15.1; hb = 5.9; yo, yw = m - hb, m + hb; zt = 7.25; st = (zf - 7.1) / 7.6; e0 = 2.5
    f = lambda us: lambda L: [auf(L / 2, 0, L, .9, N), auf(L / 2, 6.62, L, .16, W)] + [t for u in us for t in rund(u, 2.7, 1.75, 3.6, 5, 'bk', 4, 'hi')]
    B.wand((x0, yw), (x1, yw), 0, zt, G, [f([2.9])]); B.wand((x1, yo), (x0, yo), 0, zt, G, [f([6., 10.2])])
    for x in (-9.5, -5.4, -1.3): B.strebe(x, yo, (0, -1), .8, [(0, 3., .9), (3., 5.4, .6)], N, W)
    B.strebe(-9.5, yw, (0, 1), .8, [(0, 3., .9), (3., 5.4, .6)], N, W)
    # zweistufiges Dach: oben flacher, Absatz, darunter steiler; vorn steckt es im Giebel, hinten stößt es an das Dach der Erweiterung
    X0, X1 = x0, e0 - .1; PR = [(0, zf), (5.1, zf - 5.1 * st), (5.1, 9.52), (4.72, 9.52), (6.2, 6.86), (6.2, 6.74), (5.85, 6.74)]
    for s in (-1, 1):
        for i, (p, q) in enumerate(zip(PR, PR[1:])): B.f([(X0, m + s * p[0], p[1]), (X1, m + s * p[0], p[1]), (X1, m + s * q[0], q[1]), (X0, m + s * q[0], q[1])], D if i in (0, 3) else 'holz')
        B.leiste([(X0 + .1, m + s * 6.2, 6.8), (X1, m + s * 6.2, 6.8)], .17, .15, 'kup', (0, s, 0)); B.f([(X0 + .02, m + s * u, z) for u, z in [(0, 0), (5.85, 0)] + PR[:0:-1] + [(0, zf)]], G)
    B.leiste([(X0, m, zf), (X1, m, zf)], .36, .12, D)
    # Erweiterung 1980/81: breiter, vieleckiger Schluss mit Glaswänden
    e0, e1, a, b, zw = 2.5, 11.75, -8.6, 6.65, 7.1; P = [(e0, b), (e1, b), (16.05, 2.35), (16.05, -4.3), (e1, a), (e0, a)]
    def gross(u, w, h=5.5): return auf(u, .75, w + .5, h + .45, W) + fen(u, .95, w, h, 'r', 4, 6, 'dark', 'hi', .1)
    def band(L, us): return [t for u in us for t in auf(u, 5.3, 2.5, 1.35, W) + fen(u, 5.45, 2.2, 1.05, 'r', 3, 1, 'dark', 'hi', .08)]
    def T(i, L):
        t = [auf(L / 2, 0, L, .55, N), auf(L / 2, zw - .45, L, .28, W)] + [q for u in (.2, L - .2) for q in auf(u, .3, .4, zw - .4, W)]
        if i in (0, 4): q = [L / 6, L / 2, L * 5 / 6]; t += band(L, q) + [z for u in (L / 3, L * 2 / 3) for z in auf(u, .3, .36, zw - .4, W)]
        if i in (1, 3): t += gross(L / 2, L - 1.3)
        return t
    for i in range(5): p, q = P[i], P[i + 1]; L = math.dist(p, q); B.wand(p, q, 0, zw - .15, G, [T(i, L)])
    B.f([(e0, a, 0), (e0, b, 0), (e0, b, 7.0), (e0, a, 7.0)], G)
    ue = .55; c = (8., m); st = (zf - zw) / (b - m); R = [(e0 - .1, b + ue), (e1 + .25, b + ue), (16.05 + ue, 2.35 + .25), (16.05 + ue, -4.3 - .25), (e1 + .25, a - ue), (e0 - .1, a - ue)]; zu = zw - ue * st * .9; S_ = (*c, zf); F = (e0 - .1, m, zf)
    B.f([(*R[0], zu), (*R[1], zu), S_, F], D); B.f([(*R[4], zu), (*R[5], zu), F, S_], D)
    for i in (1, 2, 3): B.f([(*R[i], zu), (*R[i + 1], zu), S_], D)
    for i in (1, 2, 3, 4): B.leiste([(*R[i], zu), S_], .32, .1, D, (R[i][0] - c[0], R[i][1] - c[1], 4.))
    B.leiste([F, S_], .36, .12, D); B.f([(*R[k], zu - .02) for k in range(6)], 'holz')
    for i in range(5): n = np.array([R[i + 1][1] - R[i][1], -(R[i + 1][0] - R[i][0])]); mm = (np.array(R[i]) + R[i + 1]) / 2 - np.array(c); n = n if n @ mm > 0 else -n; B.leiste([(*R[i], zu + .02), (*R[i + 1], zu + .02)], .2, .16, 'kup', (*n, 0))
    B.f([(e0 - .08, R[5][1], zu), (e0 - .08, R[0][1], zu), (e0 - .08, m, zf - .02)], G)
    B.stab((8., m, zf), (8., m, zf + 1.3), .035, 'iron', 6); B.stab((8., m - .3, zf + .95), (8., m + .3, zf + .95), .035, 'iron', 6)
    # Seiteneingang (Osten), Flachbau (Westen)
    B.kasten(4.4, -9.6, 0, 2.1, 1.1, 2.75, 'be', 'rf'); B.kasten(4.2, -9.8, 2.7, 2.5, 1.3, .2, 'kbr', 'rf', 'kbr'); B.wand((6.1, -9.62), (4.8, -9.62), .1, 2.4, 'dark', [fen(.65, .15, 1.2, 2.2, 'r', 2, 1, 'kbr', 'hi')])
    h = 3.; Q = [(-6.1, 4.8), (-6.1, 10.6), (1.6, 10.6), (6.3, 9.8), (6.3, 6.5)]
    for i in range(4): B.wand(Q[i], Q[i + 1], 0, h, G, [lambda L: [auf(L / 2, 0, L, .4, N), auf(L / 2, h - .3, L, .3, W)] + [t for k in range(max(1, int(L / 2.6))) for t in auf(L * (k + .5) / max(1, int(L / 2.6)), .95, 1.35, 1.4, W) + fen(L * (k + .5) / max(1, int(L / 2.6)), 1.05, 1.1, 1.2, 'r', 2, 1, 'tm')]])
    B.f([(*p, h - .05) for p in Q + [(2.4, 6.5), (2.4, 4.8)]], 'rf'); [B.leiste([(*p, h), (*q, h)], .4, .14, 'blei') for p, q in zip(Q, Q[1:])]
def bau(B): front(B); turm(B); schiff(B)
