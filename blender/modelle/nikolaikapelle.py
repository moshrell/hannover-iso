# Nikolaikapelle (Ruine, 13./14. Jh.): Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
KIRCHE = 0; BLICK = -.7
def bau(B):
    D, H = 'hs', 'sg'; d = .75; cx, cy = 3.4, -.3
    # ---- Chor: fünf Seiten des Achtecks, offen, mit Fensterhöhlen ----
    r = 4.25; f = r / math.cos(pi / 8); C = [(-.3, cy + 4.25), (cx + 1.76, cy + 4.25), (cx + 4.25, cy + 1.76), (cx + 4.25, cy - 1.76), (cx + 1.76, cy - 4.25), (-.3, cy - 4.25)]; rn = np.random.default_rng(3); hz = 6.9
    for i, (a, b) in enumerate(zip(C, C[1:])):
        L = math.dist(a, b); n = 6; o = [(0, 0), (L, 0)] + [(L * (n - k) / n, hz + (0 if k in (0, n) else rn.uniform(-.3, .12))) for k in range(n + 1)]; ff = [oeff(L * (.5 if L < 4 else .62), 2.2, 1.55, 3.9)] + ([oeff(L * .2, 2.2, 1.2, 3.5)] if L > 4.6 and i == 0 else []); B.loch(a, b, 0, o, ff, d, D, 'rz2')
        u = (np.array(b) - a) / L; m = np.array([-u[1], u[0]]); P = lambda x, z, e=.02: (*(np.array(a) + u * x + m * e), z); N = (*m, 0); uu = L * (.5 if L < 4 else .62)
        B.leiste([P(uu + x, 2.2 + z) for x, z in _s(1.95, 4.1)[1:]] + [P(uu - .975, 2.2)], .22, .12, H, N); B.leiste([P(uu - 1.1, 2.12), P(uu + 1.1, 2.12)], .26, .22, H, N)
        for z, w in ((.7, .3), (1.8, .22)): B.leiste([P(0, z), P(L, z)], w, .16, H, N)
        [B.leiste([P(L * k / n, hz - .1, -d / 2), P(L * (k + 1) / n, hz - .1, -d / 2)], d + .1, .22, H) for k in range(n) if k % 3 != 1]
        B.leiste([P(uu, 2.2, -.38), P(uu, 3.1 + rn.uniform(0, .5), -.38)], .12, .14, H, N)
    for k, p in enumerate(C[1:-1]): m = np.array(p) - [cx, cy]; B.strebe(*p, m, .85, [(0, 2., 1.15), (2., 5.4, .75)], D, H); mm = m / np.linalg.norm(m); [B.kasten(p[0] + mm[0] * .2 - .5, p[1] + mm[1] * .2 - .5, z, 1., 1., .2, H) for z in (5.6,)]
    B.strebe(.4, cy + 4.25, (0, 1), .85, [(0, 2., 1.1), (2., 5.2, .7)], D, H)
    # ---- Triumphbogenwand mit steilem Giebel ----
    a, b = (-.3, cy - 4.9), (-.3, cy + 4.9); L = 9.8; B.loch(b, a, 0, [(0, 0), (L, 0), (L, 5.2), (L - .7, 6.4), (L / 2 + .25, 12.4), (L / 2 - .25, 12.4), (.7, 6.4), (0, 5.2)], [oeff(L / 2, 0, 4.4, 6.), oeff(L / 2, 8.6, .7, 1.7)], .8, D); B.leiste([(-.7 + .8, cy + 4.3, 6.4), (.1, cy, 12.55), (.1, cy - 4.3, 6.4)], .95, .16, H, (0, 0, 1)); B.kasten(-.1, cy - .2, 12.4, .4, .4, .5, H); B.dreh(.1, cy, [(12.9, .16), (13.2, .2), (13.5, .05)], H, 8)
    B.leiste([(-.28, cy + x, z) for x, z in _s(4.9, 6.25)[1:]] + [(-.28, cy - 2.45, 0)], .26, .14, H, (-1, 0, 0)); B.leiste([(.52, cy + x, z) for x, z in _s(4.9, 6.25)[1:]] + [(.52, cy - 2.45, 0)], .26, .14, H, (1, 0, 0))
    # ---- Reste des Langhauses ----
    y = cy - 4.3; B.loch((-.3, y), (-7.2, y), 0, [(0, 0), (6.9, 0), (6.9, 1.7), (6.3, 3.5), (5.4, 4.6), (4., 5.2), (0, 5.3)], [oeff(2.2, 1.9, 1.25, 2.6)], d, D); B.leiste([(-.3 - 2.2 + x, y - .02, 1.9 + z) for x, z in _s(1.6, 2.8)[1:]] + [(-3.3, y - .02, 1.9)], .2, .1, H, (0, -1, 0)); B.leiste([(-.3, y, .7), (-7.2, y, .7)], .3, .16, H, (0, -1, 0)); B.strebe(-4.4, y, (0, -1), .8, [(0, 1.8, .9), (1.8, 3.6, .55)], D, H)
    y = cy + 4.3; B.loch((-6.9, y), (-.3, y), 0, [(0, 0), (6.6, 0), (6.6, 5.2), (4.6, 4.2), (2.4, 2.4), (.8, 1.1), (0, .7)], [], d, D); B.prisma([(-7.2, cy - 4.3), (-6.5, cy - 4.3), (-6.4, cy + 4.3), (-6.9, cy + 4.3)], 0, .5, D); [B.kasten(-6.9 + .3 * k, cy - 3.2 + 1.5 * k, 0, .6, .8, .3 + .12 * (k % 3), H) for k in range(5)]
    B.f([(-6.5, cy + 3.6, .05), (cx + 1.6, cy + 3.6, .05), (cx + 3.5, cy + 1.6, .05), (cx + 3.5, cy - 1.6, .05), (cx + 1.6, cy - 3.6, .05), (-6.5, cy - 3.6, .05)], 'pave'); B.kasten(cx + .8, cy - 1., .05, 1., 2., 1., H); B.kasten(cx + .7, cy - 1.1, 1.05, 1.2, 2.2, .15, 'st')
    # ---- barocke Grabsteine auf der Wiese, Grabplatten an der Wand ----
    B.f([(-10., 11., .02), (12., 11., .02), (12., 5.6, .02), (-10., 5.6, .02)], 'gras')
    for x, y, h, w in ((-4.6, 8.2, 2.7, .95), (2.4, 9.4, 2.3, .85), (7.6, 8., 2.5, .9), (-8.4, 9.4, 2.1, .8), (10.2, 1.2, 2.2, .8)):
        B.kasten(x - w * .62, y - .28, 0, w * 1.24, .56, .3, 'dh'); B.wand((x - w / 2, y + .15), (x + w / 2, y + .15), .3, h, 'dq', [*feld(w / 2, .3 + h * .28, w * .62, h * .3, 'dh', 'dq', 'o'), *auf(w / 2, h * .7, w * .5, h * .12, 'dh', 'o')], _stein(w, h - .3)); B.wand((x + w / 2, y - .15), (x - w / 2, y - .15), .3, h, 'dq', [], _stein(w, h - .3)); Q = _stein(w, h - .3); [B.f([(x - w / 2 + p[0], y + .15, h - p[1]), (x - w / 2 + q[0], y + .15, h - q[1]), (x - w / 2 + q[0], y - .15, h - q[1]), (x - w / 2 + p[0], y - .15, h - p[1])][::s], 'dq') for p, q in zip(Q, Q[1:] + Q[:1]) for s in (1, -1)]
    for x, z, w, h in ((-1.4, .9, 1., 2.2), (-3.1, .6, .9, 1.7)): B.wand((x - w / 2, cy + 4.42), (x + w / 2, cy + 4.42), z, z + h, 'dh', [*feld(w / 2, z + .2, w * .7, h * .5, 'dq', 'dh'), *auf(w / 2, z + h * .72, w * .5, h * .16, 'dq', 'o')])
    [B.kasten(x, y, .02, 1.1, 2.1, .1, 'dh') for x, y in ((-1.4, 7.8), (4.6, 7.2), (-7., 6.6))]
    for x, y in ((9.6, 6.4), (-9., 4.6)): B.stab((x, y, 0), (x, y, 3.6), .06, 'iron', 6); B.dreh(x, y, [(3.6, .1), (3.7, .2), (4.1, .22), (4.2, .05)], 'lampe', 8)
def _s(w, h):
    import modell; return modell._bo(w, h, 'g')
def _stein(w, h):         # geschweifter Umriss, y nach unten
    P = [(0, h), (0, h * .3), (w * .06, h * .22), (0, h * .16), (w * .14, h * .1), (w * .3, h * .07), (w * .42, 0), (w * .58, 0), (w * .7, h * .07), (w * .86, h * .1), (w, h * .16), (w * .94, h * .22), (w, h * .3), (w, h)]; return P
