# St. Bonifatius Gehrden (Maximilian Jagielski, 1910/11, erweitert 1980/81): Grundriss OSM, Höhen LGLN (DOM1), Gliederung nach Fotos (Wikimedia Commons, gehrdener-ansichten.de)
# x zeigt nach Süden (Schauseite bei -x = Norden), +y = Westen, -y = Osten (Turm). Ohne Foto-Beleg: Westseite, Flachbau im Westen
from modell import *
from modell import _bo
BLICK = 2.15; KIRCHE = 1
G, W, N, D, C = 'plo', 'ws', 'dq', 'tl', 'cu'; YM = -.95
def oval(u, z, w, h): return _ell(u, z, w + .5, h + .5, W) + _efen(u, z, w, h)
def _ell(u, z, w, h, m): return [{'c': m, 's': [{'p': [(u + w / 2 * math.cos(t), z + h / 2 * math.sin(t)) for t in np.linspace(0, 2 * pi, 25)[:-1]]}]}]
def _efen(u, z, w, h, lit='hi'): return [{'c': 'wn ' + lit + ' r:tm', 's': [{'p': [(u + w / 2 * math.cos(t), z + h / 2 * math.sin(t)) for t in np.linspace(0, 2 * pi, 21)[:-1]]}]}, {'c': 'mul r:tm', 'b': .06, 's': [{'z': False, 'p': [(u - w / 2, z), (u + w / 2, z)]}, {'z': False, 'p': [(u, z - h / 2), (u, z + h / 2)]}]}]
def rund(u, z, w, h, nz=5, bank='bk'): return auf(u, z - .02, w + .5, h + .27, W, 'b') + fen(u, z, w, h, 'b', 3, nz, 'tm', 'hi', .06) + auf(u, z - .2, w + .5, .2, bank)
def schweif():       # rechte Hälfte des geschweiften Giebels (Abstand zur Mitte, Höhe)
    K = lambda c, r0, a, b, k=6: [(c[0] + r0[0] * math.cos(t), c[1] + r0[1] * math.sin(t)) for t in np.linspace(a, b, k)]
    return [(6.55, 6.3)] + K((5.3, 6.3), (1.25, 1.55), 0, pi / 2, 7)[1:] + [(5.3, 9.1)] + K((3.75, 9.1), (1.55, 2.5), 0, pi / 2 * .78, 7)[1:] + K((3.55, 13.9), (1.15, 2.4), -pi / 2 * .98, -pi, 7) + [(1.2, 14.95), (0, 15.75)]
def saum(B, U, a, y, d, b):       # heller Rand als ein durchgehender Körper: Linie U (u, z), halbe Breite a
    for g in [sg.LineString(U).buffer(b, cap_style='flat', join_style='round')]: B.loch((-a, y), (a, y), 0, [(a + u, z) for u, z in list(g.exterior.coords)[:-1]], [], d, W)
def front(B):
    B.system(-15.1, YM, pi / 2); R = schweif(); zo = 15.75; a = 6.55      # örtlich: u nach rechts (von vorn gesehen nach Westen), Außenseite +y
    U = [(-u, z) for u, z in R] + R[::-1][1:]; F = [(a + u, zo - z) for u, z in U] + [(2 * a, zo - .0), (0, zo - .0)]
    T = [auf(a, 0, 2 * a, .9, N)]
    for s in (-1, 1): T += [auf(a + s * 2.3, 3.6, .42, 9.3, W), rund(a + s * 1.2, 4.75, 1.15, 2.35), oval(a + s * 1.2, 8.75, 1.15, .72), auf(a + s * 5.35, 3.6, .4, 5.4, W), auf(a + s * 6.35, 3.6, .4, 2.7, W)]
    T += [oval(a, 12., .75, 1.25)]
    B.wand((-a, 0), (a, 0), 0, zo, G, T, F); B.loch((-a, -.42), (a, -.42), 0, [(0, 0), (2 * a, 0)] + [(a + u, z) for u, z in U[::-1]], [], .25, G)
    saum(B, U, a, .16, .86, .17)
    B.schrift((0, .0, 13.15), (0, 1, 0), .72, 'IHS', 'iron', art='serif', auf_=.1, fett=False); B.kasten(-.04, .02, 13.95, .08, .08, .8, 'iron', 'iron', 'iron'); B.kasten(-.24, .02, 14.35, .48, .08, .08, 'iron', 'iron', 'iron')
    # Giebelkreuz aus Schmiedeeisen
    B.kasten(-.35, -.6, 15.7, .7, .7, .35, W, W, W); y = -.25; B.stab((0, y, 16.), (0, y, 18.05), .05, 'iron', 6); B.stab((-.62, y, 17.2), (.62, y, 17.2), .05, 'iron', 6)
    for cx, cz, r in ((0, 17.2, .34), (0, 18.05, .16), (-.62, 17.2, .16), (.62, 17.2, .16), (0, 16.45, .22)): B.leiste([(cx + r * math.cos(t), y, cz + r * math.sin(t)) for t in np.linspace(0, 2 * pi, 15)], .06, .06, 'iron', (0, 1, 0))
    # Vorhalle mit Pultdach
    d = 1.25; B.wand((-a, d), (a, d), 0, 2.95, G, [auf(a, 0, 2 * a, .55, N)] + [t for s in (-1, 1) for t in oval(a + s * 4.55, 1.9, .95, .6)]); [B.wand(p, q, 0, 2.95, G, [auf(d / 2, 0, d, .55, N)]) for p, q in (((-a, -.05), (-a, d)), ((a, d), (a, -.05)))]
    for x in (-a, a): B.f([(x, -.05, 2.9), (x, d, 2.9), (x, -.05, 4.2)], G)
    B.f([(-a - .15, d + .35, 2.72), (a + .15, d + .35, 2.72), (a + .15, -.02, 4.25), (-a - .15, -.02, 4.25)], 'gr'); B.f([(-a - .15, d + .35, 2.62), (a + .15, d + .35, 2.62), (a + .15, -.02, 4.1), (-a - .15, -.02, 4.1)], 'holz'); B.leiste([(-a - .15, d + .4, 2.68), (a + .15, d + .4, 2.68)], .16, .14, 'kup', (0, 1, 0))
    for x in (-a - .15, a + .15): B.f([(x, d + .35, 2.62), (x, d + .35, 2.72), (x, -.02, 4.25), (x, -.02, 4.1)], 'holz')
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
    for x, n in ((-a + .1, (-1, .9)), (a - .1, (1, .9))): pfeiler(B, x, .5, n)
    B.system()
def pfeiler(B, x, y, n, h=4.7, b=.95):       # Eckpfeiler aus Bruchstein mit weißer Haube
    B.strebe(x, y, n, b, [(0, 2.3, 1.15), (2.3, h - .75, .72)], N, N); n = np.array(n, float) / np.linalg.norm(n); p = np.array([x, y]) + n * .3; q = np.array([-n[1], n[0]]); B.prisma([tuple(p + q * s * .55 + n * e) for s, e in ((-1, -.6), (1, -.6), (1, .62), (-1, .62))], h - .1, h + .55, W, W, W)
def turm(B):
    x0, x1, y0, y1 = -14.9, -10.2, -10.6, -5.9; z = 16.2; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    def T(i, L): m = L / 2; return [auf(m, 0, L, .8, N)] + [q for s in (0, 1) for j in range(8) for w in [1.15 if j % 2 else .75] for q in auf(w / 2 if s == 0 else L - w / 2, .8 + j * .42, w, .4, N)] + (auf(m, 1.55, .9, 1.1, N) + fen(m, 1.7, .6, .75, 'r', 2, 1, 'tm', 'dim') + rund(m, 4.6, .75, 1.35, 3) + oval(m, 9.3, .7, .7) + rund(m, 13.1, .8, 1.35, 3) if i != 1 else []) + auf(m, z - .3, L, .3, W)
    P = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)]; B.zug(P, 0, z, G, lambda i, L: [T(i, L)]); 
    for p, n in (((x0 + .15, y0 + .15), (-1, -1)), ((x1 - .15, y0 + .15), (1, -1))): pfeiler(B, *p, n, 4.2, .9)
    # Kupferhaube: Traufe, Glockengeschoss mit Schallläden, Einzug, Laterne, Glocke
    sq = lambda r, k=0.: [(cx + a * r, cy + b * r * (1 - k)) if j else (cx + a * r * (1 - k), cy + b * r) for a, b, j in ((-1, -1, 0), (-1, -1, 1), (-1, 1, 1), (-1, 1, 0), (1, 1, 0), (1, 1, 1), (1, -1, 1), (1, -1, 0))]
    def ring(za, ra, ka, zb, rb, kb, m=C):
        A, E = sq(ra, ka), sq(rb, kb)
        for i in range(8): a, b, c, d = A[i], A[(i + 1) % 8], E[(i + 1) % 8], E[i]; math.dist(a, b) + math.dist(c, d) > .02 and (B.f([(*a, za), (*b, za), (*c, zb)], m), B.f([(*a, za), (*c, zb), (*d, zb)], m)); B.leiste([(*a, za), (*d, zb)], .09, .07, m, (a[0] - cx, a[1] - cy, .5)) if m == C else None
    B.kasten(cx - 2.75, cy - 2.75, z - .05, 5.5, 5.5, .2, C, C, C); ring(z + .15, 2.72, .02, z + .75, 2.2, .3); ring(z + .75, 2.2, .3, z + 2.35, 2.1, .34, 'patd'); B.prisma(sq(2.32, .34), z + 2.3, z + 2.5, C, C, C)
    ring(z + 2.5, 2.25, .34, z + 3.1, 1.95, .4); ring(z + 3.1, 1.95, .4, z + 4.1, 1.55, .42); B.prisma(sq(1.6, .42), z + 4.05, z + 4.2, C, C, C)
    for a in range(4):
        B.system(cx, cy, a * pi / 2); y = 2.2; B.wand((-.75, y + .06), (.75, y + .06), z + .55, z + 2.7, C, [auf(.75, z + .75, 1.1, 1.5, 'dark'), lam(.75, z + .8, .95, 1.4, 'r')], [(0, .35), (.35, .08), (.75, 0), (1.15, .08), (1.5, .35), (1.5, 2.15), (0, 2.15)]); B.leiste([(-.85, y + .1, z + 2.32), (-.4, y + .1, z + 2.62), (0, y + .1, z + 2.72), (.4, y + .1, z + 2.62), (.85, y + .1, z + 2.32)], .3, .12, C, (0, 1, 0)); [B.f([(s * .75, y + .06, z + .55), (s * .75, 1.6, z + .55), (s * .75, 1.6, z + 2.35), (s * .75, y + .06, z + 2.35)], C) for s in (1, -1)]; B.f([(-.75, y + .06, z + 2.35), (0, y + .06, z + 2.68), (0, 1.3, z + 2.68), (-.75, 1.3, z + 2.35)], C); B.f([(.75, y + .06, z + 2.35), (0, y + .06, z + 2.68), (0, 1.3, z + 2.68), (.75, 1.3, z + 2.35)], C); B.system()
    r = 1.36; O = [(cx + r / math.cos(pi / 8) * math.cos(pi + pi / 8 - i * pi / 4), cy + r / math.cos(pi / 8) * math.sin(pi + pi / 8 - i * pi / 4)) for i in range(8)]; L = math.dist(O[0], O[1]); zl = z + 4.2
    for i in range(8): B.loch(O[i], O[(i + 1) % 8], zl, [(0, 0), (L, 0), (L, 1.95), (0, 1.95)], [oeff(L / 2, .3, .62, 1.35, 'b')], .14, C)
    B.prisma([(cx + (p[0] - cx) * .72, cy + (p[1] - cy) * .72) for p in O], zl - .02, zl + 1.9, 'dark')
    B.dreh(cx, cy, [(zl + 1.85, 1.36), (zl + 1.9, 1.78), (zl + 2., 1.78), (zl + 2.15, 1.6), (zl + 2.7, 1.38), (zl + 3.2, 1.05), (zl + 3.6, .6), (zl + 3.85, .25), (zl + 4.05, .12)], C, 8); zt = zl + 4.; B.dreh(cx, cy, [(zt, .06), (zt + .1, .12), (zt + .22, .2), (zt + .38, .23), (zt + .54, .17), (zt + .62, .03)], 'gold', 12); B.stab((cx, cy, zt + .5), (cx, cy, zt + 1.35), .03, 'gold', 6)
    H = [(-.36, .24), (-.43, .47), (-.26, .53), (-.14, .34), (.07, .33), (.15, .53), (.26, .58), (.33, .48), (.4, .43), (.29, .4), (.24, .17), (.05, .05), (-.17, .09)]
    for s in (1, -1): B.platte((cx, cy + s * .03, zt + 1.25), (1, 0, 0), (0, 0, 1), sg.Polygon(H), 'gold', 0., (0, s, 0))
    [B.f([(cx + a[0], cy + .03, zt + 1.25 + a[1]), (cx + b[0], cy + .03, zt + 1.25 + b[1]), (cx + b[0], cy - .03, zt + 1.25 + b[1]), (cx + a[0], cy - .03, zt + 1.25 + a[1])], 'gold') for a, b in zip(H, H[1:] + H[:1])]
def schiff(B):
    x0, x1, yo, yw, zt, zf = -15.14, 2.6, -7.5, 5.6, 7.9, 15.1; m = YM; X = [(-7.4, 1.7), (-3.6, 1.7)] ; S = [auf(0, 0, 0, 0, N)]
    f = lambda us: lambda L: [auf(L / 2, 0, L, .9, N), auf(L / 2, zt - .5, L, .3, W)] + [t for u in us for t in rund(u, 2.7, 1.75, 3.6, 7)]
    B.wand((x0, yw), (x1, yw), 0, zt, G, [f([3.4])]); B.wand((x1, yo), (x0, yo), 0, zt, G, [f([x1 + 3.4, x1 + 7.6])])
    for x in (-9.5, -5.4, -1.3): B.strebe(x, yo, (0, -1), .8, [(0, 3., .9), (3., 5.6, .6)], N, W)
    B.strebe(-9.2, yw, (0, 1), .8, [(0, 3., .9), (3., 5.6, .6)], N, W)
    B.sattel(x0 + .35, 8., yo, yw, zt, zf, D, .45); B.giebel((x0 + .42, yo), (x0 + .42, yw), 0, zt, zf - .05, G)
    # Erweiterung 1980/81: breiter, vieleckiger Schluss mit Glaswänden
    e0, e1, a, b, zw = 2.5, 11.75, -8.6, 6.65, 7.1; P = [(e0, b), (e1, b), (16.05, 2.35), (16.05, -4.3), (e1, a), (e0, a)]
    def gross(u, w, h=5.9): return auf(u, .75, w + .5, h + .45, W) + fen(u, .95, w, h, 'r', 5, 8, 'dark', 'hi', .1)
    def band(L, us): return [t for u in us for t in auf(u, 5.3, 2.5, 1.35, W) + fen(u, 5.45, 2.2, 1.05, 'r', 5, 2, 'dark', 'hi', .07)]
    def T(i, L):
        t = [auf(L / 2, 0, L, .55, N), auf(L / 2, zw - .45, L, .28, W)] + [q for u in (.2, L - .2) for q in auf(u, .3, .4, zw - .4, W)]
        if i in (0, 4): q = [L / 6, L / 2, L * 5 / 6]; t += band(L, q) + [z for u in (L / 3, L * 2 / 3) for z in auf(u, .3, .36, zw - .4, W)]
        if i in (1, 3): t += gross(L / 2, L - 1.3)
        return t
    for i in range(5): p, q = P[i], P[i + 1]; L = math.dist(p, q); B.wand(p, q, 0, zw, G, [T(i, L)])
    for y0, y1 in ((a, yo + .1), (yw - .1, b)): B.f([(e0, y0, 0), (e0, y1, 0), (e0, y1, 8.3), (e0, y0, 7.1)] if y0 == a else [(e0, y0, 0), (e0, y1, 0), (e0, y1, 7.1), (e0, y0, 8.3)], G)
    ue = .55; c = (8., m); st = (zf - zw) / (b - m); R = [(e0 - .1, b + ue), (e1 + .25, b + ue), (16.05 + ue, 2.35 + .25), (16.05 + ue, -4.3 - .25), (e1 + .25, a - ue), (e0 - .1, a - ue)]; zu = zw - ue * st * .9; S_ = (*c, zf); F = (e0 - .1, m, zf)
    B.f([(*R[0], zu), (*R[1], zu), S_, F], D); B.f([(*R[4], zu), (*R[5], zu), F, S_], D)
    for i in (1, 2, 3): B.f([(*R[i], zu), (*R[i + 1], zu), S_], D)
    for i in (1, 2, 3, 4): B.leiste([(*R[i], zu), S_], .32, .1, D, (R[i][0] - c[0], R[i][1] - c[1], 4.))
    B.leiste([F, S_], .36, .12, D); B.f([(*R[k], zu - .02) for k in range(6)], 'holz')
    for i in range(5): n = np.array([R[i + 1][1] - R[i][1], -(R[i + 1][0] - R[i][0])]); mm = (np.array(R[i]) + R[i + 1]) / 2 - np.array(c); n = n if n @ mm > 0 else -n; B.leiste([(*R[i], zu + .02), (*R[i + 1], zu + .02)], .2, .16, 'kup', (*n, 0))
    for y0, y1, z1 in ((R[5][1], m, 0), (R[0][1], m, 0)): B.f([(e0 - .1, y0, zu - .02), (e0 - .1, y0, zu), (e0 - .1, m, zf), (e0 - .1, m, zf - .7)], D)
    for y0, y1 in ((R[5][1], yo), (R[0][1], yw)): B.f([(e0 - .08, y0, zu - .02), (e0 - .08, y1, zu - .02), (e0 - .08, y1, zf - abs(y1 - m) * st - .1)], G)
    B.stab((8., m, zf), (8., m, zf + 1.3), .035, 'iron', 6); B.stab((8., m - .3, zf + .95), (8., m + .3, zf + .95), .035, 'iron', 6)
    # Seiteneingang (Osten), Flachbau (Westen)
    B.kasten(4.4, -9.6, 0, 2.1, 1.1, 2.75, 'kbr', 'rf'); B.kasten(4.2, -9.8, 2.7, 2.5, 1.3, .2, 'kbr', 'rf', 'kbr'); B.wand((6.1, -9.62), (4.8, -9.62), .1, 2.4, 'dark', [fen(.65, .15, 1.2, 2.2, 'r', 2, 1, 'kbr', 'hi')])
    h = 3.; Q = [(-6.1, 5.5), (-6.1, 10.6), (1.6, 10.6), (6.3, 9.8), (6.3, 6.5)]
    for i in range(4): B.wand(Q[i], Q[i + 1], 0, h, G, [lambda L: [auf(L / 2, 0, L, .4, N), auf(L / 2, h - .3, L, .3, W)] + [t for k in range(max(1, int(L / 2.6))) for t in auf(L * (k + .5) / max(1, int(L / 2.6)), .95, 1.35, 1.4, W) + fen(L * (k + .5) / max(1, int(L / 2.6)), 1.05, 1.1, 1.2, 'r', 2, 1, 'tm')]])
    B.f([(*p, h - .05) for p in Q], 'rf'); [B.leiste([(*p, h), (*q, h)], .4, .14, 'blei') for p, q in zip(Q, Q[1:])]
def bau(B): front(B); turm(B); schiff(B)
