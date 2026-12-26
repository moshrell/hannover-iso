# Telemoritz / VW-Tower (1958, 141 m): Höhen LGLN; Gliederung und Licht nach Fotos vom 25.09.2025 (01_2025-09-25_VW_Tower_farbig_beleuchtet_hell, …_blau_beleuchtet) und VW_Tower_Eingangstür (Wikimedia Commons). Logos 2024 abgebaut
from modell import *
BLICK = -.8; SATT = 1.3
def bau(B):
    D = 'be'; n = 48; SR = lambda z: float(np.interp(z, (0, 6, 20, 45, 72), (3.75, 3.6, 3.42, 3.22, 3.05)))
    B.dreh(0, 0, [(z, SR(z)) for z in (0, 3, 6, 13, 20, 28, 36, 45, 54, 63, 72)], D)      # Schaft glatt, ohne Fenster bis unter die Kanzel
    def rund(a, z, r0, ring, mat, scheibe):       # Bullauge im Schaft
        r = SR(z); c = np.array([math.cos(a), math.sin(a)]); t = np.array([-c[1], c[0]]); W = np.linspace(0, 2 * pi, 15); P = lambda e, q, w: B.T((*(c * (r + e) + t * q * math.cos(w)), z + q * math.sin(w)))
        [B.net.face([P(e0, q0, w0), P(e0, q0, w1), P(e1, q1, w1), P(e1, q1, w0)], mat) for e0, q0, e1, q1 in ((-.1, r0 * ring, .05, r0 * ring), (.05, r0 * ring, .05, r0)) for w0, w1 in zip(W, W[1:])]; B.net.face([P(.03, r0, w) for w in W[:-1]], scheibe)
    for j, z in enumerate((60.2, 63.1, 66., 68.9)):       # vier Reihen zu acht Bullaugen dicht unter der Kanzel, einzelne beleuchtet
        for i in range(8): rund(2 * pi * i / 8 + .35, z, .24, 1.25, 'zugd', 'lge' if (i * 3 + j * 5) % 7 in (0, 2, 5) else 'dark')
    # Fuß: graue Stahltür bündig im Schaft, zwei Lüftungsgitter darüber, flache Stufen
    r = SR(1.4); B.kasten(-.72, r - .5, .32, 1.44, .56, 2.5, 'zugd'); B.kasten(-.6, r - .4, .34, 1.2, .5, 2.36, 'zugs'); B.kasten(.4, r + .1, 1.3, .06, .05, .22, 'dark'); B.kasten(-.78, r - .4, 2.82, 1.56, .52, .07, 'zugd')
    for z in (4.7, 6.3): q = SR(z); B.kasten(-.2, q - .3, z, .4, .36, .34, 'zugs'); [B.kasten(-.17, q + .06, z + .05 + k * .07, .34, .02, .035, 'dark') for k in range(4)]
    B.dreh(0, 0, [(0, 5.3), (.14, 5.3), (.15, 4.95), (.29, 4.95), (.3, 3.4)], 'st', 32)
    for q0, q1 in () if B.karte else ((5.2, 7.), (7., 9.), (9., 10.7)): [B.net.face([B.T((q * math.cos(w), q * math.sin(w), 0.)) for q, w in ((q0, a), (q0, b), (q1, b), (q1, a))], 'nass') for a, b in zip(np.linspace(0, 2 * pi, 33), np.linspace(0, 2 * pi, 33)[1:])]      # Pflaster unter der Kanzel: stadtbild.py spart den Boden unter allem Auskragenden aus
    # ---- Kanzel: dunkle Schale, Fensterband mit blauem Licht, Rippen, Rand ----
    B.dreh(0, 0, [(69.9, 3.05), (70.3, 3.9), (71., 6.), (72.2, 8.3), (73.7, 10.1), (75.2, 11.05)], 'patd', n)
    for i in range(24): a = 2 * pi * (i + .5) / 24; Q = [((r + .02) * math.cos(a), (r + .02) * math.sin(a), z) for z, r in ((70.3, 3.9), (71., 6.), (72.2, 8.3), (73.7, 10.1), (75.2, 11.05))]; B.leiste(Q, .12, .1, 'zugd', (math.cos(a), math.sin(a), -1.2))
    B.dreh(0, 0, [(75.2, 11.05), (75.25, 11.3), (75.75, 11.3), (75.8, 11.05), (79.6, 11.05), (79.65, 11.35), (80.4, 11.35), (80.45, 11.1), (80.4, 2.6)], 'zugd', n); f = 1 / math.cos(pi / n)
    for i in range(n):
        A = [2 * pi * (i + .5 + k) / n for k in (-.5, .5)]; p, q = [np.array([math.cos(a), math.sin(a)]) * 11.05 * f for a in A]; m = (p + q) / np.linalg.norm(p + q); u = q - p
        for k0, k1, z0, z1, mat in (((.08, .92, 76.1, 78.9, 'lcy'),) if i % 3 == 0 else ((.08, .92, 76.1, 78.9, 'lbl'),) if i % 3 == 1 else ((.08, .48, 76.1, 78.9, 'lbl'), (.52, .92, 76.1, 78.9, 'lcy'))): B.f([(*(p + u * k + m * .03), z) for k, z in ((k0, z0), (k1, z0), (k1, z1), (k0, z1))], mat)
        B.stab((*(p * 1.012), 75.7), (*(p * 1.012), 79.8), .1, 'zugd', 5)
    B.leiste([(11. * math.cos(a), 11. * math.sin(a), 81.4) for a in np.linspace(0, 2 * pi, 49)], .06, .06, 'iron'); [B.stab((11. * math.cos(a), 11. * math.sin(a), 80.4), (11. * math.cos(a), 11. * math.sin(a), 81.4), .03, 'iron', 5) for a in np.linspace(0, 2 * pi, 33)[:-1]]
    # ---- vier Betonteller am achteckigen Kern; ihre Unterseiten werden vom Kern her angestrahlt (lichtplan/vwtower.py) ----
    KR = 2.9
    for z0, z1, WM in ((80.4, 83.3, 'hrw'), (83.9, 90.4, 'hrw'), (91.4, 97.9, 'plg'), (98.9, 105.4, 'mem')):       # heller Beton, je Farbe des Lichts ein eigenes Material (Nachtfarben in lichtplan/vwtower.py)
        r = 8.2; h = z1 - z0; T = B.ecke(0, 0, KR, 8)[::-1]
        for i in range(8):
            a, b = T[i], T[(i + 1) % 8]; L = math.dist(a, b); H = [oeff(L / 2, .9, L * .4, h - 1.5, 'r')] if h > 4 else []; B.loch(a, b, z0, [(0, 0), (L, 0), (L, h + .4), (0, h + .4)], H, .45, WM)
        B.dreh(0, 0, [(z0 + .1, KR - .53), (z1 + .2, KR - .53)], 'dark', 8); B.dreh(0, 0, [(z1, KR - .1), (z1 + .25, 5.4), (z1 + .5, r)], WM, n); B.dreh(0, 0, [(z1 + .5, r), (z1 + .52, r + .12), (z1 + .95, r + .12), (z1 + 1.02, r - .1), (z1 + 1.06, 2.6)], 'zugd', n)
        for q, k in ((4.7, 12), (6.6, 20), (7.7, 28)):       # dunkle Einlässe in der Untersicht
            zz = float(np.interp(q, (KR, 5.4, r), (z1, z1 + .25, z1 + .5))) - .03
            for i in range(k): a = 2 * pi * (i + .3 * (q > 5)) / k; e = .11 if q < 7 else .07; B.f([(q * math.cos(a) + e * math.cos(w), q * math.sin(a) + e * math.sin(w), zz + e * math.cos(w - a) * .1) for w in np.linspace(0, 2 * pi, 9)[:-1]], 'dark')
        for i in range(16): a = 2 * pi * i / 16; B.stab((r * .97 * math.cos(a), r * .97 * math.sin(a), z1 + .95), (r * .97 * math.cos(a), r * .97 * math.sin(a), z1 + 2.), .03, 'iron', 5)
        B.leiste([(r * .97 * math.cos(a), r * .97 * math.sin(a), z1 + 2.) for a in np.linspace(0, 2 * pi, 41)], .05, .05, 'iron')
    B.dreh(0, 0, [(106.4, 2.6), (108.2, 2.6), (108.5, 2.2), (108.55, .02)], D, 8)
    # ---- Gittermast und Antennen ----
    def gitter(z0, z1, w0, w1, st=2.2, mat='zugd'):
        E = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; W = lambda z: w0 + (w1 - w0) * (z - z0) / (z1 - z0); k = max(1, round((z1 - z0) / st))
        for i in range(4):
            a, b = E[i], E[(i + 1) % 4]; B.stab((a[0] * w0, a[1] * w0, z0), (a[0] * w1, a[1] * w1, z1), .1, mat, 6)
            for j in range(k): u, v = z0 + (z1 - z0) * j / k, z0 + (z1 - z0) * (j + 1) / k; B.stab((a[0] * W(u), a[1] * W(u), u), (b[0] * W(v), b[1] * W(v), v), .05, mat, 5); B.stab((a[0] * W(v), a[1] * W(v), v), (b[0] * W(v), b[1] * W(v), v), .05, mat, 5); B.stab((b[0] * W(u), b[1] * W(u), u), (a[0] * W(v), a[1] * W(v), v), .05, mat, 5)
    gitter(108.5, 121., .85, .7); gitter(121., 127.6, .7, .5); B.stab((0, 0, 108.5), (0, 0, 129.), .17, 'zugs', 8)
    B.dreh(0, 0, [(110.9, .3), (110.95, 1.9), (111.1, 1.9), (111.15, .3)], 'zugd', 12); [B.stab((1.8 * math.cos(a), 1.8 * math.sin(a), 111.), (1.8 * math.cos(a), 1.8 * math.sin(a), 112.2), .03, 'iron', 4) for a in np.linspace(0, 2 * pi, 13)[:-1]]; B.leiste([(1.8 * math.cos(a), 1.8 * math.sin(a), 112.2) for a in np.linspace(0, 2 * pi, 25)], .05, .05, 'iron')
    B.stab((-.6, 0, 116.), (-3.6, 0, 115.6), .05, 'zugd', 5); [B.stab((-x, 0, 115.95 - x * .1), (-x, 0, 116.95 - x * .1), .03, 'zugd', 4) or B.stab((-x, 0, 115.95 - x * .1), (-x, 0, 114.95 - x * .1), .03, 'zugd', 4) for x in (2., 2.7, 3.4)]      # Yagi
    for z in (120.6, 122.6, 125., 127.):       # Dipolkränze um das rote Hindernisfeuer
        for i in range(8): a = i * pi / 4 + .2; x, y = 1.75 * math.cos(a), 1.75 * math.sin(a); B.stab((x * .3, y * .3, z), (x, y, z), .04, 'zugd', 5); B.stab((x, y, z - .7), (x, y, z + .7), .055, 'zugs', 5)
    B.dreh(0, 0, [(122.8, .1), (122.9, .34), (124.3, .34), (124.4, .1)], 'dbr', 10)
    B.stab((0, 0, 129), (0, 0, 133.), .13, 'zugs', 8); B.stab((0, 0, 133), (0, 0, 141.), .07, 'zugs', 6)
    for a in (.6, 2.7, 4.8): B.kasten(8. * math.cos(a) - .13, 8. * math.sin(a) - .13, 106.45, .26, .26, .5, 'dbr')
