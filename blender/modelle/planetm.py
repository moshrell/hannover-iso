# Planet M (Expo 2000; Triad/Karl Karau, Becker Gewers Kühn & Kühn): Grundrisse OSM (w25669036, w25669035), Höhen aus dem Foto 20230320_Expo_Plaza_Hannover_03.jpg geschätzt (Wikimedia Commons, nur angesehen); Unterkante rund 9 m (TRIAD)
# +y = Hochschulbau (heute „Planet MID“, Hochschule Hannover), Körper bei -y. Rückseite des Riegels und Untersicht: geschätzt
from modell import *
BLICK = .75
OV = [(-18.0, 4.8), (-16.0, 6.8), (-13.5, 8.5), (-11.2, 9.6), (-8.9, 10.5), (-6.3, 10.9), (-3.8, 10.9), (-1.2, 10.4), (1.1, 9.9), (3.4, 9.0), (8.2, 6.1), (11.4, 3.4), (14.7, -0.1), (17.7, -4.0), (20.2, -9.0), (21.3, -14.3), (21.2, -19.1), (19.7, -23.0), (18.2, -25.4), (16.4, -27.5), (14.4, -29.4), (12.3, -30.8), (9.3, -31.9), (6.3, -32.7), (3.0, -32.7), (-0.5, -32.0), (-3.2, -30.8), (-6.7, -28.5), (-10.2, -26.2), (-13.3, -23.3), (-16.6, -19.7), (-19.2, -15.1), (-20.9, -10.9), (-21.5, -6.0), (-21.4, -2.5), (-20.5, 0.2), (-19.5, 2.5)]
C = np.array((-.2, -11.)); K = 96
def oval():       # geglättet, gleichmäßig nach Winkel, Reihenfolge Westen → Süden → Osten → Norden
    P = np.array(OV) - C; a = np.unwrap(np.arctan2(P[:, 1], P[:, 0])); r = np.hypot(*P.T); o = np.argsort(a % (2 * pi)); a, r = (a % (2 * pi))[o], r[o]; t = np.arange(K) * 2 * pi / K; R = np.interp(t, np.r_[a - 2 * pi, a, a + 2 * pi], np.r_[r, r, r]); f = np.fft.rfft(R); f[5:] = 0; return t, np.fft.irfft(f, K)
T_, R_ = oval()
PROF = [(9.0, .74), (9.35, .80), (10.2, .872), (11.6, .925), (13.2, .962), (14.8, .985), (16.4, .998), (18.0, 1.), (19.6, .99), (21.2, .962), (22.7, .915), (24.0, .85), (25.1, .765), (26.0, .66), (26.7, .53), (27.2, .38), (27.5, .2), (27.6, .0)]
def fk(z): return float(np.interp(z, [p[0] for p in PROF], [p[1] for p in PROF]))
def Q(i, f, z): i %= K; return (C[0] + R_[i] * f * math.cos(T_[i]), C[1] + R_[i] * f * math.sin(T_[i]), z)
def bau(B):
    if not B.karte: B.platte((0, 0, -.035), (1, 0, 0), (0, 1, 0), sg.Polygon([Q(i, 1.03, 0)[:2] for i in range(K)]).union(sg.box(-6, 5, 1, 16.5)).difference(sg.box(C[0] - 2.9, C[1] - 2.9, C[0] + 2.9, C[1] + 2.9)), 'nass', 0., (0, 0, 1))       # Boden unter dem Überhang (stadtbild.py schneidet ihn dort aus)
    # ---- Körper: äußere Metallhaut in Bändern mit dunklen Fugen, unten gelochtes Gewebe, oben glattes Blech ----
    for n, ((z0, f0), (z1, f1)) in enumerate(zip(PROF[1:], PROF[2:])):
        m = 'schiene' if z0 >= 19.5 else 'zugs'; k = 3 if z1 - z0 > 1 else 2; V, F, UV = [], [], []
        for j in range(k + 1):
            q = j / k; z = z0 + (z1 - z0) * q; f = f0 + (f1 - f0) * q
            for i in range(K + 1): V.append(tuple(B.T(Q(i, f, z)))); UV.append((i * 1.35, z))
        for j in range(k):
            for i in range(K):
                if n <= 2 and False: continue
                a, b = j * (K + 1) + i, (j + 1) * (K + 1) + i; F.append([a + 1, a, b, b + 1])
        B.net.grid(V, F, m, UV, 0, True)
        for i in range(0, K, 2):       # Fuge zwischen den Bändern
            p, q = np.array(Q(i, f0 + .004, z0)), np.array(Q(i + 2, f0 + .004, z0)); B.leiste([tuple(p), tuple(q)], .22 if z0 > 19 else .14, .05, 'tm', (*(p + q)[:2] / 2 - C, 3. if z0 > 24 else .4))
    for z in np.arange(10.6, 19.4, .8):       # feine Rippen des Gewebes
        if min(abs(z - p[0]) for p in PROF) < .25: continue
        [B.stab(Q(i, fk(z) + .004, z), Q(i + 2, fk(z) + .004, z), .035, 'zugd', 4) for i in range(0, K, 2)]
    for i in range(0, K, 4):       # senkrechte Stöße
        P = [Q(i, fk(z) + .003, z) for z in np.linspace(9.4, 19.6, 9)]; n = np.array(P[4]) - [*C, P[4][2]]; [B.leiste([a, b], .06, .04, 'tm', tuple(n)) for a, b in zip(P, P[1:])]
    # Untersicht: Kegelring, Boden, Tragrippen
    r0, r1 = .80, .62
    for i in range(K): B.f([Q(i, r0, 9.35), Q(i + 1, r0, 9.35), Q(i + 1, r0 - .05, 9.0), Q(i, r0 - .05, 9.0)], 'tm'); B.f([Q(i, r0 - .05, 9.0), Q(i + 1, r0 - .05, 9.0), Q(i + 1, r1, 7.9), Q(i, r1, 7.9)], 'zugs')
    B.f([Q(i, r1, 7.9) for i in range(K)], 'zugd'); [B.f([Q(i, .2, 7.86), Q(i, .26, 7.86), Q(i + 6, .26, 7.86), Q(i + 6, .2, 7.86)], 'spot') for i in range(0, K, 12)]
    for i in range(0, K, 6): a, b, c_ = Q(i, r0 - .02, 9.05), Q(i, r1 - .02, 7.95), Q(i, r1 + .05, 7.35); n = (-math.sin(T_[i]), math.cos(T_[i]), 0); B.leiste([a, tuple((np.array(a) + b) / 2 - [0, 0, .35]), c_], .55, .12, 'schiene', n); B.leiste([a, tuple((np.array(a) + b) / 2 - [0, 0, .35]), c_], .55, .12, 'schiene', tuple(-np.array(n)))
    # ---- Stützen: Bündel aus schrägen Rohren, dazu senkrechte ----
    for g in range(8):
        i = int(K * (g + .5) / 8); fu = Q(i, .60, 0)
        for d, f in ((-7, .86), (-2, .70), (5, .84)): o = Q(i + d, f, 9.4 if f > .8 else 8.2); B.stab(fu if d != -2 else Q(i + 1, .56, 0), o, .33, 'schiene', 12)
        B.dreh(fu[0], fu[1], [(0, .75), (.12, .75), (.14, .5)], 'be', 12)
    for g in range(6): t = pi * g / 3; x, y = C[0] + 7 * math.cos(t), C[1] + 6 * math.sin(t); B.stab((x, y, 0), (x, y, 7.95), .3, 'be', 12)
    # Aufzugsschacht, Fluchttreppe
    B.kasten(C[0] - 3., C[1] - 3., 0, 6., 6., 7.95, 'glh'); [B.stab((C[0] + x, C[1] + y, 0), (C[0] + x, C[1] + y, 7.9), .09, 'tm', 5) for x in (-3.05, 0, 3.05) for y in (-3.05, 3.05)]; [B.leiste([(C[0] - 3.03, C[1] + s * 3.03, z), (C[0] + 3.03, C[1] + s * 3.03, z)], .1, .06, 'tm', (0, s, 0)) for z in (2.6, 5.2) for s in (-1, 1)]
    sx, sy = 12.5, -24.
    for l in range(4):
        z0 = 2.2 * l
        for i in range(9): x = sx + (i if l % 2 == 0 else 8 - i) * .42; B.kasten(x, sy + (l % 2) * 1.35, z0 + .24 * (i + 1), .42, 1.2, .05, 'tm', None, 'tm')
        for y in (0, 1.2): a, b = (sx, sx + 3.8) if l % 2 == 0 else (sx + 3.8, sx); yy = sy + (l % 2) * 1.35 + y; B.stab((a, yy, z0 + .1), (b, yy, z0 + 2.2), .08, 'tm', 5); B.stab((a, yy, z0 + 1.1), (b, yy, z0 + 3.2), .03, 'tm', 5); [B.stab((a + (b - a) * q, yy, z0 + .1 + 2.1 * q), (a + (b - a) * q, yy, z0 + 1.1 + 2.1 * q), .022, 'tm', 4) for q in np.linspace(0, 1, 7)]
        x = sx + 3.8 if l % 2 == 0 else sx - 1.3; B.kasten(x, sy, z0 + 2.15, 1.3, 2.55, .07, 'tm', None, 'tm')
    for x in (sx - 1.3, sx + 5.1):
        for y in (sy, sy + 2.55): B.stab((x, y, 0), (x, y, 9.8), .07, 'tm', 5)
    # ---- Riegel der Hochschule: Terrakottaplatten, Fensterbänder ----
    x0, x1, y0, y1, H = -24.7, 24.75, 15.65, 32.7, 19.6; M = 'hex:8f4a2c'
    def platten(L, z1=H): return [q for z in np.arange(.62, z1 - .1, .62) for q in lin([(0, z), (L, z)])]
    def band(u0, u1, z, h, n, lit=None): return auf((u0 + u1) / 2, z - .12, u1 - u0 + .24, h + .24, 'tm') + [w for i in range(n) for w in fen(u0 + (u1 - u0) * (i + .5) / n, z, (u1 - u0) / n - .12, h, 'r', 1, 1, 'tm', lit if lit else None)]
    def eg(L, a, b, n): return band(a, b, .15, 3.0, n)
    def S_(L): return eg(L, 9, 45, 16) + band(8, 46.5, 5.3, 1.7, 17) + band(6, 48, 11.4, 2.5, 17)       # Seite zum Planeten
    B.wand((x1, y0), (x0, y0), 0, H, M, S_(49.45)); B.wand((x0, y1), (x1, y1), 0, H, M, band(3, 46, 5.3, 1.7, 19) + band(3, 46, 11.4, 2.5, 19) + eg(0, 6, 40, 15))
    W = y1 - y0
    B.wand((x0, y0), (x0, y1), 0, H, M, eg(W, 5, 9.4, 2) + band(4, W, 11.4, 2.5, 6) + band(2.2, W - 2.0, 16.4, 1.5, 6)); B.wand((x1, y1), (x1, y0), 0, H, M, eg(W, 7, 10, 1) + band(1, W - 1, 11.4, 2.5, 7))
    for (a, b, n) in (((x1, y0), (x0, y0), (0, -1, 0)), ((x0, y1), (x1, y1), (0, 1, 0)), ((x0, y0), (x0, y1), (-1, 0, 0)), ((x1, y1), (x1, y0), (1, 0, 0))):
        a, b = np.array(a), np.array(b); L = math.dist(a, b)
        for z in np.arange(.8, H, .8):       # Plattenfugen: nur wo keine Fenster liegen
            if .0 < z < 3.4 or 5.0 < z < 7.3 or 11.1 < z < 14.2 or 16.1 < z < 18.2: continue
            B.leiste([(*a, z), (*b, z)], .03, .012, 'dark', n)
        B.leiste([(*a, H), (*b, H)], .5, .14, 'tm', n)
    B.f([(x0, y0, H), (x1, y0, H), (x1, y1, H), (x0, y1, H)], 'kie'); B.zug([(x0, y0), (x0, y1), (x1, y1), (x1, y0)], H, H + .5, M); B.zug([(x0 + .35, y0 + .35), (x1 - .35, y0 + .35), (x1 - .35, y1 - .35), (x0 + .35, y1 - .35)], H, H + .5, 'tm'); B.zug([(x0 + .35, y1 - .35), (x0 + .35, y0 + .35), (x1 - .35, y0 + .35), (x1 - .35, y1 - .35)], H + .02, H + .5, 'tm')
    for a, b, c_, d in ((x0, y0, x1, y0 + .35), (x0, y1 - .35, x1, y1), (x0, y0 + .35, x0 + .35, y1 - .35), (x1 - .35, y0 + .35, x1, y1 - .35)): B.f([(a, b, H + .5), (c_, b, H + .5), (c_, d, H + .5), (a, d, H + .5)], 'tm')
    for x, y, w, d, h in ((-14, 21, 9, 5, 2.2), (2, 22, 12, 4.5, 1.8), (18, 25, 3, 3, 2.6)): B.kasten(x, y, H, w, d, h, 'pln', 'mem')
    B.kasten(x0 + .7, y0 + .7, .05, x1 - x0 - 1.4, y1 - y0 - 1.4, H - .4, 'dark', 'dark')
    # ---- Brücke: verglaster Fachwerksteg ----
    a, b, z0, z1 = -4.6, -1.0, 9.8, 13.2; ya, yb = 7.2, y0 + .3
    B.f([(a, ya, z0), (b, ya, z0), (b, yb, z0), (a, yb, z0)], 'zugs'); B.kasten(a, ya, z1, b - a, yb - ya, .22, 'zugs', 'mem', 'zugs'); B.kasten(a, ya, z0 - .25, b - a, yb - ya, .3, 'zugs', 'zugd', 'zugs')
    for x in (a, b):
        n = (-1, 0, 0) if x == a else (1, 0, 0); m = 4; d = (yb - ya) / m
        for i in range(m): p, q = ya + d * i, ya + d * (i + 1); B.stab((x, p, z0), (x, q, z1), .09, 'schiene', 6); B.stab((x, q, z0), (x, p, z1), .09, 'schiene', 6); B.stab((x, p, z0), (x, p, z1), .08, 'schiene', 6)
        B.net.face([B.T(p) for p in ((x * .985, ya, z0 + .05), (x * .985, yb, z0 + .05), (x * .985, yb, z1), (x * .985, ya, z1))], 'glh')
    # ---- Expo Plaza: Lichtstelen, Poller, Platten ----
    for x, y in ((29.5, 6), (30.5, -9), (28, -24), (-27, 2), (-28, -14), (-21, -28)): B.stab((x, y, 0), (x, y, 9.4), .16, 'schiene', 10); B.stab((x, y, 6.6), (x, y, 9.2), .175, 'neonw' if False else 'mil', 10); B.dreh(x, y, [(0, .3), (.1, .3), (.12, .18)], 'be', 10)
    for i in range(0, K, 5): p = Q(i, 1.12, 0); B.stab(p, (p[0], p[1], .95), .07, 'rot', 6)
