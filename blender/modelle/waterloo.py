# Waterloosäule (Laves, 1832; 46,3 m): Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -.8
def bau(B):
    D, H, K = 'sg', 'st', 'cu'; Q = lambda r, z: [(-r, r, z), (r, r, z), (r, -r, z), (-r, -r, z)]
    def prof(P, mat=H):
        for (z, r), (w, q) in zip(P, P[1:]):
            A, C = Q(r, z), Q(q, w)
            for i in range(4): B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], mat)
    # Terrasse, Einfriedung, Stufen
    B.kasten(-9.4, -9.4, 0, 18.8, 18.8, .7, 'dh', 'pave'); [B.kasten(-r, -r, .7 + .22 * i, 2 * r, 2 * r, .22, H) for i, r in enumerate((4.7, 4.35, 4., 3.7))]; [B.kasten(-2., -9.4 - .36 * (3 - i), 0, 4., .4 * 1.2, .23 * (i + 1), H) for i in range(3)]
    G = [(-8.9, 8.9), (8.9, 8.9), (8.9, -8.9), (-8.9, -8.9)]
    for i in range(4):
        a, b = np.array(G[i]), np.array(G[(i + 1) % 4]); L = 17.8; u = (b - a) / L
        for k in range(7): p = a + u * L * k / 6; B.kasten(p[0] - .16, p[1] - .16, .7, .32, .32, 1.05, H); B.dreh(*p, [(1.75, .2), (1.85, .22), (2., .05)], H, 8)
        [B.leiste([(*a, z), (*b, z)], .06, .06, 'iron') for z in (.95, 1.5)]; [B.stab((*(a + u * L * k / 72), .8), (*(a + u * L * k / 72), 1.62), .02, 'iron', 4) for k in range(72)]
    # ---- Postament mit Inschrifttafeln ----
    prof([(1.58, 3.35), (2.1, 3.35), (2.25, 3.15), (2.5, 3.1), (2.7, 2.8)]); h = 2.72; E = [(-h, h), (h, h), (h, -h), (-h, -h)]
    B.zug(E, 2.7, 7., D, lambda i, L: [*feld(L / 2, 3.3, 3.5, 2.9, 'pl' if i % 2 == 0 else 'dh', H), *[q for v in (.4, L - .4) for q in auf(v, 2.7, .7, 4.2, H)]])
    for i, (n, zeilen) in enumerate((((0, 1), ('DEN SIEGERN', 'VON WATERLOO', 'DAS DANKBARE', 'VATERLAND')), ((0, -1), ('DEN SIEGERN', 'VON WATERLOO', '18 · JVNI', 'MDCCCXV')))): [B.schrift((0, n[1] * (h + .1), 5.5 - .6 * k), n, .34, t, 'dark', 0., 'serif', .03) for k, t in enumerate(zeilen)]
    for s in (-1, 1): [B.dreh(s * (h + .12), y, [(3.5, .28), (4.1, .3), (4.7, .26), (5.3, .34), (5.7, .16), (5.95, .18), (6.1, .02)], K, 8) for y in (-.9, 0, .9)]
    prof([(6.9, 2.78), (7.05, 3.), (7.3, 3.2), (7.5, 3.22), (7.62, 2.9), (7.65, 2.4)]); B.f(Q(2.95, 7.62), H)
    for i in range(4):      # Kranz und Kanonen an den Ecken
        x, y = E[i]; B.dreh(x * .97, y * .97, [(7.6, .3), (7.9, .34), (8.2, .18), (8.35, .24), (8.5, .02)], H, 10)
    prof([(7.62, 2.35), (8.1, 2.35), (8.2, 2.2)]); B.dreh(0, 0, [(8.1, 2.3), (8.35, 2.42), (8.6, 2.34), (8.7, 2.12), (8.95, 2.2), (9.15, 2.1), (9.25, 1.98)], H, 40)
    # ---- dorischer Schaft: Trommeln mit Kanneluren ----
    z0, z1 = 9.25, 34.6; R = lambda z: 1.93 - .33 * ((z - z0) / (z1 - z0)) ** 1.6; n = 20; T = np.linspace(z0, z1, 24)
    for za, zb in zip(T, T[1:]):
        for i in range(n):
            a = 2 * pi * i / n; w = 2 * pi / n; pts = [(a, 1.), (a + w * .2, .955), (a + w * .5, .925), (a + w * .8, .955), (a + w, 1.)]
            for (p, r), (q, s) in zip(pts, pts[1:]): B.f([(R(za) * r * math.cos(p), R(za) * r * math.sin(p), za), (R(za) * s * math.cos(q), R(za) * s * math.sin(q), za), (R(zb) * s * math.cos(q), R(zb) * s * math.sin(q), zb), (R(zb) * r * math.cos(p), R(zb) * r * math.sin(p), zb)][::-1 if _in(R(za), p, q) else 1], D)
        B.dreh(0, 0, [(za - .02, R(za) * 1.002), (za + .02, R(za) * 1.002)], 'dh', n)
    for z, a in ((14., 0.), (20.4, 2.), (26.6, 4.)): c, s = math.cos(a) * R(z), math.sin(a) * R(z); B.kasten(c - .12, s - .12, z, .24, .24, .8, 'dark')
    B.dreh(0, 0, [(34.5, 1.62), (34.7, 1.75), (34.85, 1.7), (35.2, 1.72), (35.35, 1.95), (35.7, 2.2), (35.8, 2.25)], H, 40); [B.dreh(1.83 * math.cos(a), 1.83 * math.sin(a), [(34.95, .1), (35.15, .14), (35.3, .05)], H, 6) for a in np.linspace(0, 2 * pi, 25)[:-1]]
    # Aussichtsplattform
    prof([(35.8, 2.3), (35.85, 2.55), (36.2, 2.65), (36.3, 2.75), (36.55, 2.78), (36.6, 2.4)]); B.f(Q(2.72, 36.56), 'pave'); g = [p[:2] for p in Q(2.62, 0)]
    for i in range(4):
        a, b = np.array(g[i]), np.array(g[(i + 1) % 4]); u = (b - a) / 5.24; [B.leiste([(*a, z), (*b, z)], .06, .06, 'iron') for z in (36.75, 37.7)]; [B.stab((*(a + u * 5.24 * k / 20), 36.6), (*(a + u * 5.24 * k / 20), 37.7), .02, 'iron', 4) for k in range(20)]; B.stab((*a, 36.6), (*a, 37.85), .05, 'iron', 6)
    B.dreh(0, 0, [(36.5, 1.75), (37., 1.75), (37.1, 1.62), (39.6, 1.55), (39.7, 1.75), (40., 1.85), (40.15, 1.7), (40.5, 1.1), (40.7, .7)], H, 32); B.kasten(1.5, -.4, 36.6, .14, .8, 1.9, 'iron')
    # ---- Viktoria auf der Kugel ----
    B.dreh(0, 0, [(40.7 + .62 * (1 - math.cos(t)), .02 + .62 * math.sin(t)) for t in np.linspace(.35, pi, 12)], K); z = 41.9
    B.dreh(0, 0, [(z, .42), (z + .3, .62), (z + .8, .5), (z + 1.4, .38), (z + 1.8, .3), (z + 2.2, .38), (z + 2.5, .36), (z + 2.65, .14)], K, 11); [B.leiste([(.5 * math.cos(a) * 1.2, .5 * math.sin(a) * 1.2, z + .1), (.42 * math.cos(a + .1), .42 * math.sin(a + .1), z + 1.2), (.3 * math.cos(a + .2), .3 * math.sin(a + .2), z + 1.9)], .09, .08, K, (math.cos(a), math.sin(a), 0)) for a in np.linspace(0, 2 * pi, 12)[:-1]]
    B.dreh(0, .05, [(z + 2.62, .1), (z + 2.75, .17), (z + 2.95, .19), (z + 3.1, .14), (z + 3.18, .02)], K)
    B.stab((.3, 0, z + 2.45), (.85, .35, z + 3.1), .09, K, 7); B.stab((.85, .35, z + 3.1), (1., .5, z + 3.7), .07, K, 7); B.leiste([(1. + .28 * math.cos(t), .5, z + 3.95 + .28 * math.sin(t)) for t in np.linspace(0, 2 * pi, 17)], .1, .08, K, (0, 1, 0)); B.stab((-.3, 0, z + 2.4), (-.8, .3, z + 1.8), .09, K, 7); B.stab((-.8, .35, z + .9), (-.85, .35, z + 3.3), .03, K, 6)
    for s in (-1, 1):       # Flügel aus Federreihen
        for k in range(12):
            t = k / 11; a = (s * (.12 + .1 * t), -.25, z + 2.35 - .35 * t); b = (s * (.55 + .95 * math.sin(.35 + t * 1.15)), -.75 - .15 * t, z + 2.2 + 2.1 * math.cos(.25 + t * 1.5)); w = .42 - .1 * t; d = np.array(b) - a; q = np.cross(d, [0, 1., 0]); q = q / np.linalg.norm(q) * w / 2; F = [tuple(np.array(a) + q), tuple(np.array(a) - q), tuple(np.array(b) - q * .6), tuple(np.array(b) + q * .2)]; B.f(F, K); B.f(F[::-1], K)
def _in(R, p, q): return False
