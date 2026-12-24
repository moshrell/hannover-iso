# Beginenturm (1357) mit anschließendem Flügel des Historischen Museums (1966): Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
from modell import _bo
BLICK = 3.35
def bau(B):
    D, H, S = 'rst', 'st', 'zi'; R = 5.4; n = 28; yf = 4.4; th = math.asin(yf / R); P = [(R * math.cos(t), R * math.sin(t)) for t in np.linspace(pi - th, 2 * pi + th, n)]      # Hufeisen: Rückseite zur Stadt flach
    def ring(e): return [((R + e) * math.cos(t), min(yf + e, (R + e) * math.sin(t))) for t in np.linspace(pi - th, 2 * pi + th, n)]
    def mauer(z0, z1, e, T):
        q = ring(e)
        for i in range(n):
            a, b = q[i], q[(i + 1) % n]; L = math.dist(a, b); B.u0 = (n - i) * L + .001 + z0 * .37; B.wand(b, a, z0, z1, D, T(i, L)); B.u0 = 0.
    schl = {5: (10.2, 17.6), 9: (13.4, 5.2), 14: (18.4, 9.6), 19: (18.2,), 23: (17.8,)}
    def teile(i, L):
        t = []
        for z in schl.get(i, ()): t += ring_(L / 2, z, .5, 1.1, .16, H) + auf(L / 2, z - .18, .86, .18, H) + fen(L / 2, z, .5, 1.1, 'b' if z > 11 else 'r', 1, 1, 'dark', 'hi' if z > 12 else 'dim')
        if i == n - 1: t += [*tuer(L / 2 - 1.6, .2, 1.3, 2.7, 'g', 'holz'), *bogen(L / 2 - 1.6, .2, 1.3, 2.7, .22, 'g'), *[q for z in (5.5, 11.6, 17.6) for u in (L / 2 - 1.8, L / 2 + 1.8) for q in fen(u, z, .8, 1.5, 's', 2, 2, 'dark') + bogen(u, z, .8, 1.5, .18, 's')]]
        return t
    mauer(0, 7.9, .2, teile); mauer(7.9, 15.6, .1, teile); mauer(15.6, 22.7, 0., teile)
    for z, e in ((7.9, .2), (15.6, .1)):      # Rücksprünge der Mauer mit schrägem Wasserschlag
        a, b = ring(e + .05), ring(e - .16); [B.f([(*a[i], z - .02), (*a[(i + 1) % n], z - .02), (*b[(i + 1) % n], z + .2), (*b[i], z + .2)], H) for i in range(n)]; [B.f([(*a[i], z - .16), (*a[(i + 1) % n], z - .16), (*a[(i + 1) % n], z - .02), (*a[i], z - .02)], H) for i in range(n)]; c = ring(e - .1); [B.f([(*a[i], z - .16), (*a[(i + 1) % n], z - .16), (*c[(i + 1) % n], z - .16), (*c[i], z - .16)], H) for i in range(n)]
    rn = np.random.default_rng(4)           # einzelne vorstehende Quader
    for i in range(n - 1):
        a, b = np.array(ring(.3)[i]), np.array(ring(.3)[i + 1]); u = (b - a) / math.dist(a, b); m = np.array([-u[1], u[0]]) * (1 if np.array([-u[1], u[0]]) @ ((a + b) / 2) > 0 else -1)
        for z0, z1, e in ((.4, 7.3, .2), (8.6, 15., .1), (16.2, 22.2, 0.)):
            q = ring(e); p0 = (np.array(q[i]) + q[i + 1]) / 2
            for k in range(5): z = rn.uniform(z0, z1); w = rn.uniform(.3, .6); c = p0 + u * rn.uniform(-.35, .35); any(-.5 < z - v < 1.4 for v in schl.get(i, ())) or B.prisma([tuple(c - u * w / 2 - m * .1), tuple(c + u * w / 2 - m * .1), tuple(c + u * w / 2 + m * .06), tuple(c - u * w / 2 + m * .06)], z, z + rn.uniform(.18, .34), D)
    # Kegeldach mit Ziegeln, Kupferknauf
    a = ring(.62); b = ring(.35); [B.f([(*b[i], 22.5), (*b[(i + 1) % n], 22.5), (*a[(i + 1) % n], 22.55), (*a[i], 22.55)][::-1], 'holz') for i in range(n)]; [B.f([(*a[i], 22.55), (*a[(i + 1) % n], 22.55), (0, -.2, 26.6)], S) for i in range(n)]; B.leiste([(*p, 22.55) for p in a], .16, .14, 'kb', None, True); [B.leiste([(*a[i], 22.6), (0, -.2, 26.65)], .16, .1, S, (*a[i], 8.)) for i in range(0, n, 2)]
    B.dreh(0, -.2, [(26.3, .5), (26.7, .3), (27., .12), (27.4, .1), (27.6, .3), (27.9, .3), (28.1, .06), (29.2, .03)], 'cu')
    if B.karte: return        # auf der Karte steht das Museum schon als OSM-Haus
    # ---- Historisches Museum: zum Hohen Ufer die alte Zeughausmauer, sonst Fensterbänder, Bruchsteinbrüstung, Betonplatten ----
    M = [(4.4, -2.1), (22., -8.2), (31.1, -11.3), (34.7, -.9), (8., 8.3), (5., .6)]; G = sg.Polygon(M); F = sg.LineString(M[:3]); alt = lambda d: F.buffer(d, cap_style='flat', join_style='mitre').intersection(G); K = G.difference(F.buffer(.5, cap_style='flat', join_style='mitre'))
    mod = sg.LineString(M[2:]); ein = lambda e: K.difference(mod.buffer(e, join_style='mitre'))
    um = lambda P: list(sg.polygon.orient(P, -1.).exterior.coords)[:-1]
    def platte(P, z0, z1, m, oben=None): B.prisma(um(P), z0, z1, m, oben, m)
    def band(P, z0, z1, h, b): B.zug(um(P), z0, z1, 'dark', lambda i, L: [t for k in range(int(L / b)) for t in fen(L / int(L / b) * (k + .5), z0 + .2, L / int(L / b) - .22, h, 'r', 1, 1, 'dark')] if L > b else [])
    band(ein(1.1), 0, 3.7, 3.1, 2.4); platte(K, 3.6, 4.5, 'be'); band(ein(.4), 4.4, 6.5, 1.7, 1.95); platte(K, 6.4, 10.2, 'rz2'); band(ein(.4), 10.1, 12.1, 1.65, 1.95); platte(G.buffer(.4, join_style='mitre').difference(sg.Point(0, 0).buffer(4.6)), 12., 13.05, 'be', 'ter')
    for a, b in zip(M[2:5], M[3:5]): a, b = np.array(a), np.array(b); L = math.dist(a, b); d = (b - a) / L; m = np.array([d[1], -d[0]]); k = max(2, round(L / 4.6)); [B.dreh(*(a + d * (.5 + (L - 1.) * j / k) + m * .45), [(0, .27), (3.65, .27)], 'be', 14) for j in range(k + 1)]
    for a, b, f in ((M[0], M[1], (3.6, 11., 16.)), (M[1], M[2], (2.6, 7.2))):          # Zeughausmauer mit quadratischen Fenstern
        L = math.dist(a, b); f = [L - u for u in f]; tu = L - 3.6; un = L - 7.2; t = [q for u in f if abs(u - tu) > .1 or a != M[0] for q in auf(u, 3.35, 2.5, 1.9, H) + fen(u, 3.5, 2.1, 1.6, 'r', 2, 1, 'dark')]; t += auf(tu, 2.7, 1.7, 3., H) + fen(tu, 2.8, 1.4, 2.8, 'r', 2, 2, 'dark') if a == M[0] else auf(un, .7, 2.5, 1.7, H) + fen(un, .85, 2.1, 1.4, 'r', 2, 1, 'dark'); B.u0 = 9.65 if a == M[0] else 0.; B.wand(b, a, 0, 11., D, t); B.u0 = 0.
    I = um(alt(.9)); q = [p for p in I if F.distance(sg.Point(p)) > .5]; B.f([(*p, 10.98) for p in I], H); a, b = M[1], M[2]; d = (np.array(b) - a) / math.dist(a, b); n_ = np.array([d[1], -d[0]]) * -1; e = np.array(b); B.f([(*e, 0), (*(e + n_ * .9), 0), (*(e + n_ * .9), 11.), (*e, 11.)], D); [B.f([(*p, 0), (*r_, 0), (*r_, 11.), (*p, 11.)], D) for p, r_ in zip(q, q[1:])]
    c = np.array(M[0]) + (np.array(M[1]) - M[0]) / math.dist(M[0], M[1]) * 3.6; d = (np.array(M[1]) - M[0]) / math.dist(M[0], M[1]); m = np.array([d[1], -d[0]]); P = lambda u, t: tuple(c + d * u + m * t); B.prisma([P(-1., -.1), P(1., -.1), P(1., .8), P(-1., .8)], 2.5, 2.68, 'be', None, 'be'); [B.stab((*P(u, .75), 2.6), (*P(u, .75), 3.65), .02, 'iron', 4) for u in np.linspace(-.95, .95, 13)]; [B.stab((*P(s * .95, 0), 3.65), (*P(s * .95, .75), 3.65), .025, 'iron', 4) for s in (-1, 1)]; B.stab((*P(-.95, .75), 3.65), (*P(.95, .75), 3.65), .025, 'iron', 4)
    d = (np.array(M[1]) - M[0]) / math.dist(M[0], M[1]); m = np.array([-d[1], d[0]]); [B.prisma([tuple(np.array(M[0]) + d * (5.5 + k * 6. + u) + m * (5. + v)) for u, v in ((0, 0), (1.6, 0), (1.6, 1.6), (0, 1.6))], 13., 13.5, 'glh') for k in range(4)]
def ring_(u, z, w, h, k, mat):       # Gewände als ein Stück
    o, i = _bo(w + 2 * k, h + k, 'b' if z > 11 else 'r'), _bo(w, h, 'b' if z > 11 else 'r'); return [{'c': mat, 's': [{'p': [(u + x, z + y) for x, y in o[1:] + o[:1] + i[:1] + i[1:][::-1]]}]}]
