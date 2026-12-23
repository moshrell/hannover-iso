# Kröpcke-Uhr (1885, Nachbau 1977): Gusseisen; Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -.7
def bau(B):
    D, G = 'gus', 'gold'
    def ring(r, z, h, mat=D, a=0.): B.kasten(-r, -r, z, 2 * r, 2 * r, h, mat)
    def prof(P, mat=D):      # quadratisches Profil aus (z, Halbmaß)
        for (z, r), (w, q) in zip(P, P[1:]):
            A = [(-r, r, z), (r, r, z), (r, -r, z), (-r, -r, z)]; C = [(-q, q, w), (q, q, w), (q, -q, w), (-q, -q, w)]
            for i in range(4): B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], mat)
    ring(1.75, 0, .32, 'st'); ring(1.6, .32, .06, 'dh')
    # offener Fuß mit vier Volutenstützen
    prof([(.38, 1.32), (.5, 1.32), (.55, 1.24), (.62, 1.24)]); B.f([(-1.24, 1.24, .62), (1.24, 1.24, .62), (1.24, -1.24, .62), (-1.24, -1.24, .62)], D)
    for x in (-1, 1):
        for y in (-1, 1): B.dreh(x * .98, y * .98, [(.62, .24), (.72, .24), (.78, .17), (.95, .13), (1.1, .15), (1.25, .22), (1.33, .25)], D, 12); B.dreh(x * .98, y * .98, [(.98, .19), (1.03, .2), (1.08, .19)], G, 12)
    B.dreh(0, 0, [(.62, .3), (.9, .2), (1.33, .34)], D, 8)
    prof([(1.33, 1.1), (1.4, 1.32), (1.5, 1.36), (1.55, 1.3), (1.66, 1.12), (1.8, 1.02), (1.86, 1.02), (1.92, .96)]); [B.leiste([(-1.36, 1.36, 1.47), (1.36, 1.36, 1.47), (1.36, -1.36, 1.47), (-1.36, -1.36, 1.47)], .05, .03, G, None, True)]
    # Schrein: vier Eckpfeiler, verglaste Seiten mit leuchtenden Tafeln
    a, z0, z1 = .92, 1.92, 4.75; N = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for x in (-1, 1):
        for y in (-1, 1): B.kasten(x * a - .15 if x < 0 else a - .15, y * a - .15 if y < 0 else a - .15, z0, .3, .3, z1 - z0, D)
    farb = ['lpi', 'ltr', 'lcy', 'lgr', 'lbl']
    for i, (nx, ny) in enumerate(N):
        n = np.array([nx, ny, 0.]); u = np.array([ny, -nx, 0.]); P = lambda s, z, e=0.: tuple(n * (a + .1 + e) + u * s + [0, 0, z]); f = lambda s0, s1, za, zb, e, m, l=0.: (B.f([P(s0, za, e), P(s1, za, e), P(s1, zb, e), P(s0, zb, e)], m, l), B.f([P(s0, zb, e), P(s1, zb, e), P(s1, za, e), P(s0, za, e)], m, l))
        f(-.62, .62, 2.12, 4.6, -.18, 'dark')
        for k in range(5): z = 2.24 + k * .46; f(-.34, .34, z, z + .4, -.12, farb[(k + i) % 5], 1.); B.schrift(P(0, z + .15, -.13), n, .078, ('ZVKVNFT', 'KVLTVR', 'PERLEN', 'THEATER', 'HANNOVER')[(k + i) % 5], 'dark', 0., 'sans', .02)
        B.leiste([P(-.64, 2.1, .03), P(.64, 2.1, .03), P(.64, 4.42, .03), P(.5, 4.6, .03), P(-.5, 4.6, .03), P(-.64, 4.42, .03)], .13, .06, D, n, True); B.leiste([P(-.57, 2.17, .05), P(.57, 2.17, .05), P(.57, 4.4, .05), P(.46, 4.54, .05), P(-.46, 4.54, .05), P(-.57, 4.4, .05)], .03, .03, G, n, True)
        for s in (-.82, .82):      # Rosetten und Sterne auf den Pfeilern
            for k, z in enumerate(np.linspace(2.2, 4.5, 7)):
                w = [P(s + (.055 if j % 2 else .022) * math.sin(j * pi / 5), z + (.055 if j % 2 else .022) * math.cos(j * pi / 5), .07) for j in range(10)] if k % 2 else [P(s + .05 * math.sin(j * pi / 5), z + .06 * math.cos(j * pi / 5), .07) for j in range(10)]; B.net.face([B.T(q) for q in w], G if k % 2 else D); B.net.face([B.T(q) for q in w[::-1]], G if k % 2 else D)
            B.leiste([P(s - .1, 2.05, .055), P(s + .1, 2.05, .055), P(s + .1, 4.62, .055), P(s - .1, 4.62, .055)], .025, .02, D, n, True)
        # Uhrenkranz mit Bogen
        zc = 5.3; B.f([P(-.95, 4.75, .06), P(.95, 4.75, .06), P(.95, 5.86, .06), P(-.95, 5.86, .06)], D); B.f([P(-.95, 5.86, .06), P(.95, 5.86, .06), P(.95, 4.75, .06), P(-.95, 4.75, .06)], D)
        for r, h, w, m in ((.575, .1, .15, D), (.69, .16, .1, D), (.505, .12, .03, G)): B.leiste([P(r * math.cos(t), zc + r * math.sin(t), .06) for t in np.linspace(0, 2 * pi, 37)[:-1]], w, h, m, n, True)
        B.uhr(P(0, zc, .06), n, .48, 'clock', True, 'gold')
        for s in (-.8, .8): B.leiste([P(s + .09 * math.cos(t), 4.93 + .09 * math.sin(t), .07) for t in np.linspace(0, 2 * pi, 13)[:-1]], .04, .05, G, n, True)
        B.leiste([P(s, z, .1) for s, z in ((-1.12, 5.9), (-.8, 5.9))] + [P(.8 * math.cos(t), 5.5 + .8 * math.sin(t), .1) for t in np.linspace(pi - .52, .52, 15)] + [P(.8, 5.9, .1), P(1.12, 5.9, .1)], .12, .2, D, n)
    prof([(4.75, .98), (4.8, 1.08), (4.86, 1.08), (4.9, 1.)]); prof([(5.84, 1.), (5.9, 1.16), (5.99, 1.2), (6.03, 1.05), (6.3, .92), (6.36, .98), (6.42, .98)])
    # Rippenhaube, Weltkugel, Windrose
    P = [(6.42, .94), (6.62, .98), (6.82, .92), (7., .74), (7.12, .5), (7.18, .3)]; prof(P)
    for i, (nx, ny) in enumerate(N): [B.leiste([(nx * r + ny * s * r, ny * r - nx * s * r, z) for z, r in P], .045, .035, D, (nx, ny, .6)) for s in np.linspace(-1, 1, 12)]
    B.dreh(0, 0, [(7.15, .3), (7.25, .12), (7.38, .1), (7.42, .2), (7.47, .1)], D, 12); B.dreh(0, 0, [(7.45 + .23 * (1 - math.cos(t)), .02 + .23 * math.sin(t)) for t in np.linspace(0, pi, 11)], D); B.leiste([(.25 * math.cos(t), .25 * math.sin(t), 7.68) for t in np.linspace(0, 2 * pi, 25)], .04, .03, G); B.stab((0, 0, 7.9), (0, 0, 8.9), .025, D, 8); B.dreh(0, 0, [(7.9, .04), (8., .09), (8.08, .03)], G)
    for k in range(8): w = k * pi / 4; B.leiste([(.02, 0, 8.32), (.2 * math.cos(w), 0, 8.32 + .2 * math.sin(w))], .05 if k % 2 == 0 else .03, .03, G if k % 2 == 0 else D, (0, 1, 0)); B.leiste([(.02, .0, 8.32), (.2 * math.cos(w), 0, 8.32 + .2 * math.sin(w))], .05 if k % 2 == 0 else .03, .03, G if k % 2 == 0 else D, (0, -1, 0))
    B.dreh(0, 0, [(8.85, .03), (8.95, .055), (9.25, .005)], G)
