# Struckmeyersche Mühle (Erdholländer, 1878, ohne Flügel): Maße OSM und LGLN (DOM1), Form nach Fotos (Wikimedia Commons, Zustand nach der Restaurierung). x = Stirnseite der Haube (Ostnordost)
from modell import *
BLICK = .9; KIRCHE = 0
S, H, D = 'rst', 'dh', 'rf'
R = lambda z: 4.8 - (4.8 - 3.42) * min(1, z / 9.1) ** .92       # Turmradius
def wandstueck(B, a, z, w, h, tuer_=False, lit=None):     # Öffnung im runden, schrägen Mauerwerk: senkrechter Steinkasten mit zurückgesetztem Gitterfenster
    B.system(0, 0, a - pi / 2); y = R(z) + .2; t = .24; b = w / 2 + t; hi = R(z + h) - .5
    for s in (-1, 1): x0, x1 = sorted((s * w / 2, s * b)); B.kasten(x0, hi, z, x1 - x0, y - hi, h, H, H, H)
    B.kasten(-b - .06, hi, z + h - .02, 2 * b + .12, y + .04 - hi, .26, H, H, H)
    if not tuer_: B.kasten(-b - .06, hi, z - .16, 2 * b + .12, y + .06 - hi, .18, H, H, H)
    e = R(z) + .05; B.f([(-w / 2, e, z), (w / 2, e, z), (w / 2, e, z + h), (-w / 2, e, z + h)], 'wn', {'hi': 1.3, None: .9}.get(lit, .5)); nx, nz = (4, 7) if tuer_ else (3, 3)
    for i in range(nx + 1): u = -w / 2 + w * i / nx; B.leiste([(u, e + .05, z), (u, e + .05, z + h)], .045, .04, 'iron', (0, 1, 0))
    for i in range(1, nz): B.leiste([(-w / 2, e + .05, z + h * i / nz), (w / 2, e + .05, z + h * i / nz)], .045, .04, 'iron', (0, 1, 0))
    B.system()
def haube(B):
    P = [(8.75, 4.2), (9.1, 4.28), (9.7, 4.18), (10.4, 3.85), (11.1, 3.25), (11.7, 2.4), (12.15, 1.45), (12.5, .72), (12.85, .32), (13.2, .16)]; F = [(8.55, 2.5), (8.95, 2.45), (9.6, 2.2), (10.3, 1.85), (11., 1.5), (11.5, 1.2), (11.72, .8), (11.8, .4), (11.84, .18), (11.86, .02)]; X = lambda z: 4.85 - .3 * (z - 8.55); n = 20
    for (za, ra), (zb, rb) in zip(P, P[1:]):          # hinten rund
        for i in range(n): a, b = pi / 2 + pi * i / n, pi / 2 + pi * (i + 1) / n; B.f([(ra * math.cos(a), ra * math.sin(a), za), (ra * math.cos(b), ra * math.sin(b), za), (rb * math.cos(b), rb * math.sin(b), zb), (rb * math.cos(a), rb * math.sin(a), zb)], D)
    m = 6; V = lambda i, s, k: tuple((1 - k) * np.array([0, s * P[i][1], P[i][0]]) + k * np.array([X(F[i][0]), s * F[i][1], F[i][0]]) + np.array([.9 * 4 * k * (1 - k) * .25, s * .55 * math.sin(pi * k) * (P[i][1] / 4.28), .12 * math.sin(pi * k)]))
    for s in (1, -1):
        for i in range(len(P) - 1):
            for j in range(m): q = [V(i, s, j / m), V(i, s, (j + 1) / m), V(i + 1, s, (j + 1) / m), V(i + 1, s, j / m)]; B.f(q[:3], D); B.f([q[0], q[2], q[3]], D)
        for j in range(m): B.leiste([V(1, s, j / m), V(1, s, (j + 1) / m)], .12, .1, 'blei', (.3, s, 0)); B.f([V(0, s, j / m), V(0, s, (j + 1) / m), (0, 0, 8.72)], 'holz')
        for i in range(len(P) - 1): B.leiste([V(i, s, 1), V(i + 1, s, 1)], .14, .08, D, (1, s * .4, .3))
        for k in (.33, .67): [B.leiste([V(i, s, round(k * m) / m), V(i + 1, s, round(k * m) / m)], .06, .04, 'blei', (.2, s, .6)) for i in range(1, 8)]
    for j in range(m): B.f([V(9, 1, j / m), V(9, 1, (j + 1) / m), V(9, -1, (j + 1) / m), V(9, -1, j / m)], D)
    B.f([V(i, 1, 1) for i in range(10)] + [V(i, -1, 1) for i in range(9, -1, -1)], D)
    for i in range(n): a, b = pi / 2 + pi * i / n, pi / 2 + pi * (i + 1) / n; B.f([(4.2 * math.cos(a), 4.2 * math.sin(a), 8.75), (4.2 * math.cos(b), 4.2 * math.sin(b), 8.75), (0, 0, 8.72)], 'holz'); B.leiste([(4.28 * math.cos(a), 4.28 * math.sin(a), 9.1), (4.28 * math.cos(b), 4.28 * math.sin(b), 9.1)], .12, .1, 'blei', (math.cos(a), math.sin(a), 0))
    for k in range(1, 6): a = pi / 2 + pi * k / 6; [B.leiste([(p[1] * math.cos(a), p[1] * math.sin(a), p[0]), (q[1] * math.cos(a), q[1] * math.sin(a), q[0])], .06, .04, 'blei', (math.cos(a), math.sin(a), .6)) for p, q in zip(P[1:8], P[2:9])]
    # Stirnseite: rundes Fenster, zwei Balkenköpfe
    z = 10.55; c = X(z) + .06; w = np.array([-.3, 0, 1.]); w /= np.linalg.norm(w); K = lambda r, e, t: tuple(np.array([c + e, 0, z]) + np.array([0, 1, 0]) * r * math.cos(t) + w * r * math.sin(t)); T = np.linspace(0, 2 * pi, 21)
    B.f([K(.46, 0, t) for t in T[:-1]], 'blei'); B.f([K(.36, .03, t) for t in T[:-1]], 'glh')
    for y in (-1.3, 1.3): B.kasten(1.5, y - .17, 8.35, 3.7, .34, .34, 'holz', 'holz', 'holz')
    B.kasten(3.2, -2.3, 8.3, .3, 4.6, .3, 'holz', 'holz', 'holz')
    B.dreh(0, 0, [(13.1, .17), (13.3, .1), (13.4, .16), (13.55, .24), (13.72, .2), (13.85, .03)], 'blei', 12)
def bau(B):
    Z = [0, .12, 1.5, 3., 4.5, 6., 7.5, 8.5]; B.dreh(0, 0, [(z, R(z)) for z in Z] + [(8.52, 3.56), (9.3, 3.5)], S); B.dreh(0, 0, [(0, 4.98), (.22, 4.95), (.26, 4.7)], H); B.dreh(0, 0, [(8.35, 3.5), (8.4, 3.62), (8.62, 3.6), (8.66, 3.4)], 'sg')
    t = -math.radians(85)       # Tür nach Nordnordwest
    wandstueck(B, t, .1, 1.15, 2.55, True, 'hi'); wandstueck(B, t, 4.35, .72, .95, lit='hi'); wandstueck(B, t, 6.95, .52, .6, lit='')
    for a, z in ((0, 1.7), (0, 4.4), (0, 7.), (pi / 2, 1.7), (pi / 2, 4.4), (pi, 1.7), (pi, 4.4), (pi, 7.)): wandstueck(B, a, z, .68 if z < 6 else .5, .9 if z < 6 else .58, lit='hi' if (z == 4.4) else '')
    haube(B); B.system(0, 0, t - pi / 2); B.kasten(-1.1, 4.6, 0, 2.2, 1.1, .12, H, H); B.system()
