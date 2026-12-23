# Beginenturm (1357) mit anschließendem Flügel des Historischen Museums (1966): Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = 3.35
def bau(B):
    D, H, S = 'rst', 'st', 'zi'; R = 5.7; n = 28; yf = 4.4; th = math.asin(yf / R); P = [(R * math.cos(t), R * math.sin(t)) for t in np.linspace(pi - th, 2 * pi + th, n)]      # Hufeisen: Rückseite zur Stadt flach
    def ring(e): return [((R + e) * math.cos(t), min(yf + e, (R + e) * math.sin(t))) for t in np.linspace(pi - th, 2 * pi + th, n)]
    def mauer(z0, z1, e, T):
        q = ring(e)
        for i in range(n):
            a, b = q[i], q[(i + 1) % n]; L = math.dist(a, b); B.u0 = i * L + .001 + z0 * .37; B.wand(a, b, z0, z1, D, T(i, L)); B.u0 = 0.
    schl = {5: (10.2, 17.6), 9: (13.4, 5.2), 14: (18.4, 9.6), 19: (12.2, 4.4), 22: (17.8, 9.2)}
    def teile(i, L):
        t = []
        for z in schl.get(i, ()): t += fen(L / 2, z, .5, 1.25, 'g', 1, 1, 'dark', 'hi' if z > 12 else 'dim') + bogen(L / 2, z, .5, 1.25, .17, 'g') + auf(L / 2, z - .22, 1., .2, H)
        if i == n - 1: t += [*tuer(L / 2 - 1.6, .2, 1.3, 2.7, 'g', 'holz'), *bogen(L / 2 - 1.6, .2, 1.3, 2.7, .22, 'g'), *[q for z in (6.4, 11.6, 17.6) for u in (L / 2 - 1.8, L / 2 + 1.8) for q in fen(u, z, .8, 1.5, 's', 2, 2, 'dark') + bogen(u, z, .8, 1.5, .18, 's')]]
        return t
    mauer(0, 7.9, .28, teile); mauer(7.9, 15.6, .12, lambda i, L: [t for t in teile(i, L)]); mauer(15.6, 22.7, 0., teile)
    for z, e in ((7.9, .3), (15.6, .14)):      # Absätze mit Wasserschlag
        a, b = ring(e + .1), ring(e - .2); [B.f([(*a[i], z - .1), (*a[(i + 1) % n], z - .1), (*b[(i + 1) % n], z + .22), (*b[i], z + .22)], H) for i in range(n)]; [B.f([(*a[i], z - .28), (*a[(i + 1) % n], z - .28), (*a[(i + 1) % n], z - .1), (*a[i], z - .1)], H) for i in range(n)]
    rn = np.random.default_rng(4)           # einzelne vorstehende Quader, Rüstlöcher
    for i in range(n - 1):
        a, b = np.array(ring(.3)[i]), np.array(ring(.3)[i + 1]); u = (b - a) / math.dist(a, b); m = np.array([-u[1], u[0]]) * (1 if np.array([-u[1], u[0]]) @ ((a + b) / 2) > 0 else -1)
        for z0, z1, e in ((.4, 7.3, .28), (8.6, 15., .12), (16.2, 22.2, 0.)):
            q = ring(e); p0 = (np.array(q[i]) + q[i + 1]) / 2
            for k in range(5): z = rn.uniform(z0, z1); w = rn.uniform(.3, .6); c = p0 + u * rn.uniform(-.35, .35); B.prisma([tuple(c - u * w / 2 - m * .1), tuple(c + u * w / 2 - m * .1), tuple(c + u * w / 2 + m * .06), tuple(c - u * w / 2 + m * .06)], z, z + rn.uniform(.18, .34), D)
            if i % 3 == 0: c = p0; B.prisma([tuple(c - u * .13 - m * .1), tuple(c + u * .13 - m * .1), tuple(c + u * .13 + m * .02), tuple(c - u * .13 + m * .02)], (z0 + z1) / 2, (z0 + z1) / 2 + .26, 'dark')
    # Kegeldach mit Ziegeln, Kupferknauf
    a = ring(.62); b = ring(.35); [B.f([(*b[i], 22.5), (*b[(i + 1) % n], 22.5), (*a[(i + 1) % n], 22.55), (*a[i], 22.55)][::-1], 'holz') for i in range(n)]; [B.f([(*a[i], 22.55), (*a[(i + 1) % n], 22.55), (0, -.2, 26.6)], S) for i in range(n)]; B.leiste([(*p, 22.55) for p in a], .16, .14, 'kb', None, True); [B.leiste([(*a[i], 22.6), (0, -.2, 26.65)], .16, .1, S, (*a[i], 8.)) for i in range(0, n, 2)]
    B.dreh(0, -.2, [(26.3, .5), (26.7, .3), (27., .12), (27.4, .1), (27.6, .3), (27.9, .3), (28.1, .06), (29.2, .03)], 'cu')
    if B.karte: return        # auf der Karte steht das Museum schon als OSM-Haus
    # ---- Museumsflügel mit Resten der Stadtmauer ----
    B.system(0, 0, -.27); y0, y1 = -2.4, 8.8; x0, x1 = 4.4, 32.; L = x1 - x0
    B.wand((x1, y0 - .4), (x0, y0 - .4), 0, 4.2, D, [q for k in range(3) for q in lam(5 + k * 8.4, 1.6, .5, 1.4, 'r')]); B.f([(x0, y0 - .4, 4.2), (x1, y0 - .4, 4.2), (x1, y0 + .2, 4.2), (x0, y0 + .2, 4.2)], H)
    B.zug([(x0, y1), (x1, y1), (x1, y0), (x0, y0)], 4.1, 5.4, 'be'); B.zug([(x0, y1), (x1, y1), (x1, y0), (x0, y0)], 0, 4.1, 'be', lambda i, l: [t for k in range(int(l / 2.4)) for t in fen(l / int(l / 2.4) * (k + .5), .6, 2., 3., 'r', 2, 1, 'dark')] if i == 0 else [])
    for z, h, art in ((5.4, 2.1, 'f'), (7.5, 2.5, 'm'), (10., 2., 'f')): e = -.25 if art == 'f' else 0; B.zug([(x0 - e, y1 + e), (x1 + e, y1 + e), (x1 + e, y0 - e), (x0 - e, y0 - e)], z, z + h, 'dark' if art == 'f' else D, (lambda i, l, z=z: [t for k in range(int(l / 1.9)) for t in fen(l / int(l / 1.9) * (k + .5), z + .15, 1.7, 1.75, 'r', 1, 1, 'dark')]) if art == 'f' else None)
    B.zug([(x0 - .35, y1 + .35), (x1 + .35, y1 + .35), (x1 + .35, y0 - .35), (x0 - .35, y0 - .35)], 12., 13.1, 'be'); B.f([(x0 - .35, y1 + .35, 12.), (x1 + .35, y1 + .35, 12.), (x1 + .35, y0 - .35, 12.), (x0 - .35, y0 - .35, 12.)][::-1], 'be'); B.f([(x0 - .35, y1 + .35, 13.), (x1 + .35, y1 + .35, 13.), (x1 + .35, y0 - .35, 13.), (x0 - .35, y0 - .35, 13.)], 'ter')
    for k in range(4): B.kasten(8.6 + k * 6., 2.4, 13., 1.6, 1.6, .5, 'glh')
    B.system()
