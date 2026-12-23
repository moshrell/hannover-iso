# Telemoritz / VW-Tower (1958, 141 m): Höhen LGLN, Gliederung und Lichtfarben nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -.8
def bau(B):
    D = 'be'; n = 48
    B.dreh(0, 0, [(0, 3.6), (20, 3.4), (45, 3.2), (71.5, 3.05)], D)      # Schaft glatt wie in echt
    for z, k in ((56., 6), (60., 6), (64., 6), (67., 12), (30., 3), (42., 3), (16., 3)):         # Bullaugen im Schaft
        for i in range(k): a = 2 * pi * i / k + z; r = float(np.interp(z, (0, 20, 45, 71.5), (3.6, 3.4, 3.2, 3.05))); c = np.array([math.cos(a), math.sin(a)]); t = np.array([-c[1], c[0]]); W = np.linspace(0, 2 * pi, 13); [B.net.face([B.T((*(c * (r + e) + t * q * math.cos(w)), z + q * math.sin(w))) for e, q, w in ((e0, q0, w0), (e0, q0, w1), (e1, q1, w1), (e1, q1, w0))], 'zugd') for e0, q0, e1, q1 in ((-.06, .3, .1, .3), (.1, .3, .1, .2), (.1, .2, .02, .2)) for w0, w1 in zip(W, W[1:])]; r += .04; B.f([(*(c * r + t * .21 * math.cos(w)), z + .21 * math.sin(w)) for w in np.linspace(0, 2 * pi, 13)[:-1]], 'lampe' if (i + int(z)) % 2 else 'dark')
    B.kasten(-1.5, 2.9, .3, 3., 1.3, 2.9, 'zugd'); B.wand((-1.3, 4.24), (1.3, 4.24), .36, 3.1, 'zugs', [tuer(1.3, .4, 1.7, 2.2, 'r', 'dark')]); B.kasten(-1.8, 2.9, 3.2, 3.6, 1.9, .16, 'zugd'); B.dreh(0, 0, [(0, 5.2), (.35, 5.2), (.36, 3.4)], 'st', 24)
    # ---- Kanzel ----
    B.dreh(0, 0, [(70.4, 3.05), (71.2, 4.4), (72.6, 7.2), (74.4, 9.8), (76., 11.1)], 'patd', n)
    for i in range(24): a = 2 * pi * (i + .5) / 24; Q = [(r * math.cos(a), r * math.sin(a), z) for z, r in ((71.2, 4.42), (72.6, 7.22), (74.4, 9.82), (76., 11.12))]; B.leiste(Q, .12, .1, 'zugd', (math.cos(a), math.sin(a), -1.2))
    E = B.ecke(0, 0, 11.1, n)[::-1]; B.zug(E, 76., 80., 'zugd', lambda i, L: [{'c': 'lbl', 's': [{'p': [(.1, 76.5), (L - .1, 76.5), (L - .1, 79.1), (.1, 79.1)]}]}, *lin([(L / 2, 76.5), (L / 2, 79.1)])]); B.dreh(0, 0, [(75.8, 11.1), (76.1, 11.4), (76.5, 11.4), (76.55, 11.1)], 'zugd', n); B.dreh(0, 0, [(79.1, 11.1), (79.2, 11.4), (80.6, 11.4), (80.7, 11.2)], 'zugd', n); B.dreh(0, 0, [(80.7, 11.2), (80.5, 2.6)], 'rf', n)
    for i in range(n): a = 2 * pi * (i + .5) / n; B.stab((11.2 * math.cos(a), 11.2 * math.sin(a), 76.4), (11.2 * math.cos(a), 11.2 * math.sin(a), 79.2), .07, 'zugd', 5)
    B.leiste([(11. * math.cos(a), 11. * math.sin(a), 81.7) for a in np.linspace(0, 2 * pi, 49)], .06, .06, 'iron'); [B.stab((11. * math.cos(a), 11. * math.sin(a), 80.6), (11. * math.cos(a), 11. * math.sin(a), 81.7), .03, 'iron', 5) for a in np.linspace(0, 2 * pi, 33)[:-1]]
    # ---- leuchtende Teller am achteckigen Kern ----
    kern = B.ecke(0, 0, 2.7, 8)[::-1]
    for z0, z1, l in ((80.6, 83.3, 'lbl'), (83.9, 90.4, 'lcy'), (91.4, 97.9, 'lge'), (98.9, 105.4, 'lpi')):
        r = 8.2 if z0 > 81 else 8.4; h = z1 - z0; B.zug(kern, z0, z1 + .5, D, lambda i, L: [{'c': l, 's': [{'p': [(L * .2, z0 + .7), (L * .8, z0 + .7), (L * .8, z1 - .3), (L * .2, z1 - .3)]}]}, *([] if h < 4 else fen(L / 2, z0 + 1., L * .3, h - 2., 'r', 1, 4, 'dark', 'off'))])
        B.dreh(0, 0, [(z1, 2.7), (z1 + .25, 5.4), (z1 + .55, r)], l, n); B.dreh(0, 0, [(z1 + .55, r), (z1 + .6, r + .1), (z1 + .9, r + .1), (z1 + 1., r - .1), (z1 + 1.05, 2.6)], D, n)
        for i in range(16): a = 2 * pi * i / 16; B.leiste([(2.7 * math.cos(a), 2.7 * math.sin(a), z1 - .02), (5.4 * math.cos(a), 5.4 * math.sin(a), z1 + .22), (r * math.cos(a), r * math.sin(a), z1 + .5)], .1, .1, 'dh', (0, 0, -1)); B.stab((r * .97 * math.cos(a), r * .97 * math.sin(a), z1 + .9), (r * .97 * math.cos(a), r * .97 * math.sin(a), z1 + 2.), .03, 'iron', 5)
        B.leiste([(r * .97 * math.cos(a), r * .97 * math.sin(a), z1 + 2.) for a in np.linspace(0, 2 * pi, 41)], .05, .05, 'iron')
    B.dreh(0, 0, [(106.4, 2.6), (109., 2.6), (109.3, 2.2), (109.35, .02)], D, 8)
    # ---- Gittermast und Antennen ----
    def gitter(z0, z1, w0, w1, st=2.2, mat='iron'):
        E = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; W = lambda z: w0 + (w1 - w0) * (z - z0) / (z1 - z0); k = max(1, round((z1 - z0) / st))
        for i in range(4):
            a, b = E[i], E[(i + 1) % 4]; B.stab((a[0] * w0, a[1] * w0, z0), (a[0] * w1, a[1] * w1, z1), .09, mat, 6)
            for j in range(k): u, v = z0 + (z1 - z0) * j / k, z0 + (z1 - z0) * (j + 1) / k; B.stab((a[0] * W(u), a[1] * W(u), u), (b[0] * W(v), b[1] * W(v), v), .045, mat, 5); B.stab((a[0] * W(v), a[1] * W(v), v), (b[0] * W(v), b[1] * W(v), v), .045, mat, 5); B.stab((b[0] * W(u), b[1] * W(u), u), (a[0] * W(v), a[1] * W(v), v), .045, mat, 5)
    gitter(109.3, 121., .9, .7); gitter(121., 129., .7, .45)
    for z in (111., 113.4, 116., 118.4, 122., 124.4, 126.6):
        for i in range(4): a = i * pi / 2 + z; x, y = 1.7 * math.cos(a), 1.7 * math.sin(a); B.stab((x * .4, y * .4, z), (x, y, z), .05, 'iron', 5); B.stab((x, y, z - .8), (x, y, z + .8), .07, 'zugs', 6)
    B.stab((0, 0, 129), (0, 0, 135.), .16, 'ws', 8); B.stab((0, 0, 135), (0, 0, 141.), .08, 'rot', 6)
    for z in (124., 110.): [B.kasten(1.1 * math.cos(a) - .25, 1.1 * math.sin(a) - .25, z, .5, .5, .5, 'nav-r') for a in np.linspace(0, 2 * pi, 5)[:-1]]
    B.kasten(-.15, -.15, 140.9, .3, .3, .4, 'nav-r')
