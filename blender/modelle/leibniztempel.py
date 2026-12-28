# Leibniztempel im Georgengarten (1787–1790, Johann Daniel Ramberg): offener Rundtempel, zwölf ionische Säulen, gestufte Steinkuppel, innen die Büste
# Maße: Durchmesser des Kranzgesimses 9 m aus dem OSM-Umriss, alles andere danach aus dem Foto Leibniztempel_monument_Georgengarten… (Wikimedia Commons, nur angesehen)
from modell import *
BLICK = -.7; RAHMEN = (0, 0, 5.2, 14.5)
S, K, M = 'sg', 'hex:8f8470', 'ws'
def ring(B, prof, mat, n=60, innen=False, weich_=True):       # Drehfläche: jede Stufe eigene Ecken (scharfe Kante), rundum glatt; innen = Fläche zeigt zur Achse
    for (z0, r0), (z1, r1) in zip(prof, prof[1:]):
        k = max(1, round(math.hypot(z1 - z0, r1 - r0) / .9)); V, U = [], []
        for j in range(k + 1):
            z, r = z0 + (z1 - z0) * j / k, r0 + (r1 - r0) * j / k
            for i in range(n + 1): t = 2 * pi * i / n; V.append(tuple(B.T((r * math.cos(t), r * math.sin(t), z)))); U.append((t * max(r0, r1), j / k * math.hypot(z1 - z0, r1 - r0)))
        F = [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in range(k) for i in range(n)]; B.net.grid(V, [f[::-1] for f in F] if innen else F, mat, U, 0, True)
def saeule(B, a, r, z0, z1):       # ionisch: attische Basis, Schaft mit Schwellung, Kapitell mit vier Schnecken
    c, s = math.cos(a), math.sin(a); x, y = r * c, r * s; h = z1 - z0
    B.dreh(x, y, [(z0, .44), (z0 + .1, .46), (z0 + .15, .43), (z0 + .2, .37), (z0 + .25, .38), (z0 + .31, .39), (z0 + .35, .35), (z0 + .42, .335), (z0 + h * .35, .33), (z0 + h * .7, .305), (z1 - .5, .275), (z1 - .46, .30), (z1 - .42, .275), (z1 - .34, .28), (z1 - .24, .36)], S)
    P = lambda u, v, z: (x + c * u - s * v, y + s * u + c * v, z)       # u nach außen, v längs des Rings
    for u0, u1 in ((-.36, .36),):
        E = [P(u0, -.42, 0), P(u1, -.42, 0), P(u1, .42, 0), P(u0, .42, 0)]; B.prisma([e[:2] for e in E], z1 - .1, z1, S, S, S); E = [P(u0 + .04, -.38, 0), P(u1 - .04, -.38, 0), P(u1 - .04, .38, 0), P(u0 + .04, .38, 0)]; B.prisma([e[:2] for e in E], z1 - .24, z1 - .1, S, S, S)
    for v in (-.36, .36):
        B.stab(P(-.36, v, z1 - .27), P(.36, v, z1 - .27), .125, S, 14)
        for u, n in ((-.36, -1), (.36, 1)):
            Q = [P(u + n * .001, v + .125 * math.cos(t), z1 - .27 + .125 * math.sin(t)) for t in np.linspace(0, 2 * pi, 15)[:-1]]; B.f(Q if n > 0 else Q[::-1], S)
            G = [P(u + n * .012, v + (.105 - .085 * t / 9.4) * math.cos(t) * (1 if v > 0 else -1), z1 - .27 + (.105 - .085 * t / 9.4) * math.sin(t)) for t in np.linspace(1.57, 9.4 + 1.57, 24) - 1.57]; B.leiste(G, .028, .022, S, (c * n, s * n, 0))
def bau(B):
    for i in range(4): r = 5.33 - .33 * i; ring(B, [(.19 * i, r), (.19 * i + .19, r), (.19 * i + .19, r - .34 if i < 3 else 0.02)], K)
    z, R, zk = .76, 3.88, 6.85
    for i in range(12): saeule(B, 2 * pi * (i + .5) / 12, R, z, zk)
    # Gebälk: Architrav mit zwei Bändern, Fries, Zahnschnitt, Kranzgesims
    ring(B, [(zk, 3.52), (zk, 4.2), (zk + .2, 4.2), (zk + .2, 4.23), (zk + .42, 4.23), (zk + .44, 4.29), (zk + .5, 4.29), (zk + .5, 4.2), (zk + .92, 4.2), (zk + .95, 4.25), (zk + 1.0, 4.26), (zk + 1.13, 4.26), (zk + 1.13, 4.36), (zk + 1.13, 4.46), (zk + 1.2, 4.47), (zk + 1.3, 4.5), (zk + 1.33, 4.5), (zk + 1.36, 4.1)], S)
    n = 96
    for i in range(n):
        t = 2 * pi * (i + .5) / n; c, s = math.cos(t), math.sin(t); w = .085; B.prisma([(c * a - s * b, s * a + c * b) for a, b in ((4.24, -w), (4.35, -w), (4.35, w), (4.24, w))], zk + 1.0, zk + 1.15, S, None, S)
    # innen: Gebälkring, flache Kuppel mit Kassettenringen
    ring(B, [(zk, 3.52), (zk + .85, 3.52), (zk + .85, 3.36), (zk + .95, 3.34)], S, innen=True)
    q = [(zk + .95 + 1.75 * math.sin(a), 3.34 * math.cos(a)) for a in np.linspace(0, 1.5, 8)]; ring(B, q + [(q[-1][0] + .02, .02)], M, innen=True)
    # Kuppel: Stufen am Fuß, Schriftring, Wölbung aus Steinringen, Deckscheibe
    k = zk + 1.36
    ring(B, [(k, 4.44), (k + .08, 4.4), (k + .34, 4.12), (k + .36, 4.02), (k + .74, 3.96), (k + .76, 3.86), (k + 1.12, 3.72), (k + 1.14, 3.58)], K)
    a = [(k + 1.14 + 1.02 * math.sin(t) / math.sin(1.2), 3.58 * math.cos(t)) for t in np.linspace(0, 1.2, 6)]
    for i, (p, q) in enumerate(zip(a, a[1:])): ring(B, [p, (q[0] - .035, q[1] + .03), (q[0], q[1] - .02)], K)
    e = a[-1]; ring(B, [(e[0], e[1]), (e[0] + .05, .95), (e[0] + .05, .86), (e[0] + .22, .84), (e[0] + .25, .7), (e[0] + .33, .66), (e[0] + .36, .02)], K)
    # Büste auf Sockel, Blick nach Süden zum Wasser
    x = y = 0; B.kasten(-.42, -.42, z, .84, .84, .14, M, M); B.kasten(-.32, -.32, z + .14, .64, .64, 1.0, M, M); B.kasten(-.38, -.38, z + 1.14, .76, .76, .1, M, M)
    r = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leibniztempel.npz')); V = r['v']; B.net.grid([tuple(B.T((-p[1], p[0], z + 1.24 + p[2]))) for p in V], [tuple(int(i) for i in t)[::-1] for t in r['f']], M, [(float(p[0]), float(p[2])) for p in V], 0, True)
