# Wasserturm Vahrenwald (1911, Hermann Schaedtler): Grundriss OSM (Terrasse w197375794, Turm Ø 24,2 m), Höhe 62 m (visit-hannover.com), Gliederung nach Fotos vom 26.02.2026 (Hannes Grobe, Wikimedia Commons, nur angesehen)
# +x = Haupteingang an der Vahrenwalder Straße, -x = Rückseite mit Treppenhauserker. Höhen zwischen Terrasse und Spitze aus den Fotos geschätzt
from modell import *
BLICK = .45
K, G, P = 'rs', 'st', 'plo'       # Bruchstein, glatter Kalkstein, Rauputz der oberen Felder
ZT, ZB, ZF, ZE = 5.2, 42.6, 47.6, 52.2       # Terrasse, Gurt, Unterkante der Fenster, Traufe
N = 12; RU, RO, RP = 12.1, 11.05, 11.75       # Halbmesser: Fuß, unter den Bögen, Vieleck
def rad(z): t = (z - ZT) / (ZB - ZT); return RU - (RU - RO) * t ** .8
def V(r, a, z): return (r * math.cos(a), r * math.sin(a), z)
def bau(B):
    # ---- Terrasse mit Brüstung ----
    T = [(-22.8, -21.3), (-22.8, 21.3), (22.8, 21.3), (22.8, 8.6), (20.3, 8.6), (20.3, -8.6), (22.8, -8.6), (22.8, -21.3)]
    B.zug(T, 0, ZT, K); B.platte((0, 0, ZT), (1, 0, 0), (0, 1, 0), sg.Polygon(T).difference(sg.Point(0, 0).buffer(RU - .3)), 'pave', 0., (0, 0, 1))
    for a, b in zip(T, T[1:] + T[:1]):
        if a[0] == b[0] == 20.3: continue
        L = math.dist(a, b); n = max(1, round(L / 5.4)); u = (np.array(b) - a) / L; q = np.array([-u[1], u[0]])
        for i in range(n + 1): p = np.array(a) + u * L * i / n - q * .55; B.kasten(p[0] - .62, p[1] - .62, ZT, 1.24, 1.24, 1.55, K); B.kasten(p[0] - .7, p[1] - .7, ZT + 1.55, 1.4, 1.4, .2, G)
        for h in (.35, 1.05): p, e = np.array(a) - q * .55, np.array(b) - q * .55; B.stab((*p, ZT + h), (*e, ZT + h), .035, 'iron', 5)
        for i in range(int(L / .32)): p = np.array(a) + u * (.16 + .32 * i) - q * .55; B.stab((*p, ZT + .1), (*p, ZT + 1.05), .013, 'iron', 4)
    # Freitreppe
    m = 17; t = .34
    hs = [ZT * (m + 1 - i) / (m + 1) for i in range(m + 2)]       # nur Auftritte und Setzstufen, nichts überlappt (sonst bleiben Stufen ohne Licht)
    for i in range(m + 1):
        x = 20.3 + t * i; B.platte((x, 0, 0), (0, 1, 0), (0, 0, 1), sg.box(-8.55, hs[i + 1], 8.55, hs[i]), G, 0., (1, 0, 0))
        if i < m: B.platte((0, 0, hs[i + 1]), (1, 0, 0), (0, 1, 0), sg.box(x, -8.55, x + t, 8.55), G, 0., (0, 0, 1))
    for s in (-1, 1):
        B.kasten(20.3, s * 9.3 - .72, 0, 7.4, 1.44, 2.3, K, G); B.kasten(26.6, s * 9.3 - 1.05, 0, 2.1, 2.1, 5.0, K); B.kasten(26.48, s * 9.3 - 1.17, 5.0, 2.34, 2.34, .3, G); B.stab((20.8, s * 8.1, ZT + .95), (26.3, s * 8.1, 1.2), .035, 'iron', 6)
    B.stab((20.6, 0, ZT + .95), (26.4, 0, 1.2), .035, 'iron', 6); [B.stab((x, 0, ZT - (x - 20.3) * .9), (x, 0, ZT + .95 - (x - 20.6) * .7), .03, 'iron', 5) for x in (20.8, 23.4, 26.1)]
    # ---- Schaft: runde Schale mit echten Öffnungen ----
    k = 96; w = 2 * pi / k; F = []       # Fenster: (Winkel, z0, z1, halbe Breite in Winkelschritten)
    for a in range(0, 360, 30):
        r = math.radians(a)
        if a == 0: continue
        for z, h in ((14.2, 1.7), (22.4, 1.6), (29.4, 1.5), (35.2, 1.4)): (z > 29 and a == 180) or F.append((r + math.radians(15 if a % 60 else -15) * (a not in (180,)), z, z + h))
    F += [(math.radians(a), ZT + 2.0, ZT + 4.3) for a in (24, 28, -24, -28, 62, 66, -62, -66, 118, 122, -118, -122, 152, 156, -152, -156)] + [(0, 29.6, 31.2)]
    Loch = {}
    for a, z0, z1 in F: Loch.setdefault(int(round((a % (2 * pi)) / w)) % k, []).append((z0, z1))
    # Ringe aus je drei Steinreihen, geschnitten in den Fugen der Textur 'rs' (Bildzeilen); die eine dunkle Reihe bleibt weg und jeder Ring ist verdreht, sonst wirkt der Schaft gestreift
    RI = []; zr = ZT; rr = np.random.default_rng(11); al = -1
    while zr < ZB: c = int(rr.choice([i for i in range(3) if i != al])); al = c; o, u = ((240, 439), (321, 518), (381, 595))[c]; h = (u - o) * 3 / 512; RI.append((zr, zr + h, u, float(rr.uniform(0, 3)))); zr += h
    tor = lambda j: j in (k - 1, 0, 1)       # Portal: Öffnung in der Schale, Bogen davor
    for j in range(k):
        L = sorted(Loch.get(j, [])); zs = [ZT] + [z for q in L for z in q] + [ZB]
        if tor(j): zs[0] = ZT + 5.2
        a0, a1 = (j - .5) * w, (j + .5) * w
        for z0, z1 in zip(zs[::2], zs[1::2]):
            for r0_, r1_, y0, o_ in RI:       # nur der Teil des Rings zwischen den Öffnungen
                p, q = max(z0, r0_), min(z1, r1_)
                if q - p < .01: continue
                X = [V(rad(p), a1, p), V(rad(p), a0, p), V(rad(q), a0, q), V(rad(q), a1, q)]; g1 = -a1 * 12 + o_; g0 = g1 + w * 12; m_ = math.floor(g1 / 3) * 3; g1 -= m_; g0 -= m_; v = lambda z: 6 - y0 * 3 / 512 + (z - r0_); B.net.grid([tuple(B.T(v_)) for v_ in X], [[0, 1, 2, 3]], K, [(g1, v(p)), (g0, v(p)), (g0, v(q)), (g1, v(q))], 0, True)       # glatt = eigene Texturlage (koerper.py)
        for z0, z1 in L:
            i0, i1 = rad(z0) - .6, rad(z1) - .6; A = [V(rad(z0), a1, z0), V(rad(z0), a0, z0), V(rad(z1), a0, z1), V(rad(z1), a1, z1)]; I = [V(i0, a1, z0), V(i0, a0, z0), V(i1, a0, z1), V(i1, a1, z1)]
            for e in range(4): B.f([A[e], A[(e + 1) % 4], I[(e + 1) % 4], I[e]], G)
            B.net.zz = (B.net.zz * 7.31 + .618) % 1; B.net.face([B.T(p) for p in I], 'wn', [(0, 0), (1, 0), (1, 1), (0, 1)], .9 if (j * 7 + int(z0)) % 5 < 2 else 0.)
            c = [(np.array(p) + np.array(V(.04, j * w, 0))) for p in I]; B.leiste([tuple((c[0] + c[1]) / 2), tuple((c[3] + c[2]) / 2)], .05, .04, 'tm', V(1, j * w, 0)); B.leiste([tuple((c[0] + c[3]) / 2), tuple((c[1] + c[2]) / 2)], .05, .04, 'tm', V(1, j * w, 0))
            B.leiste([V(rad(z0) + .02, a1 + .01, z0 - .06), V(rad(z0) + .02, a0 - .01, z0 - .06)], .2, .14, G, V(1, j * w, 0)); B.leiste([V(rad(z1) + .02, a1 + .01, z1 + .14), V(rad(z1) + .02, a0 - .01, z1 + .14)], .32, .1, G, V(1, j * w, 0))
    # vorstehende Bossensteine
    rn = np.random.default_rng(5)
    for i in range(46):
        a, z = rn.uniform(0, 2 * pi), rn.uniform(11, 39)
        if any(abs((a - f[0] + pi) % (2 * pi) - pi) < .13 and f[1] - 1.2 < z < f[2] + 1 for f in F) or abs((a + pi) % (2 * pi) - pi) < .24 or abs(a - pi) < .3: continue
        B.system(0, 0, a); B.kasten(rad(z) - .4, -.3, z, .62, .6, .42, K, None, K); B.system()
    # ---- Portal ----
    r0 = rad(ZT) - .35; X = r0 + .75
    O = [(-3.1, 0), (3.1, 0), (3.1, 3.4)] + [(3.1 * math.cos(t), 3.4 + 2.5 * math.sin(t)) for t in np.linspace(0, pi, 15)[1:-1]] + [(-3.1, 3.4)]; oe = [(u, max(z, .02)) for u, z in _bo(2.7, 4.3, 'b')]
    B.loch((X, 3.1), (X, -3.1), ZT, [(u + 3.1, z) for u, z in O], [[(u + 3.1, z) for u, z in oe]], 1.7, K, G)
    for i in range(11): t = pi * (i + .5) / 11; c = lambda r, d: (X + .06, -(r * math.cos(t + d)), ZT + 2.95 + r * math.sin(t + d)); B.f([c(1.42, -.13), c(1.42, .13), c(2.35, .12), c(2.35, -.12)], G)       # Keilsteine
    B.system(X - 1.3, 0, 0); TB = _bo(2.72, 4.32, 'b'); B.f([(0, -u, ZT + z) for u, z in TB], 'holz'); B.net.face([B.T((.03, -u, ZT + z)) for u, z in TB if z >= 2.85], 'wn', None, 1.7); [B.leiste([(.06, y, ZT + .05), (.06, y, ZT + 2.8)], .1, .05, 'holz', (1, 0, 0)) for y in (-1.25, -.65, 0, .65, 1.25)]; [B.leiste([(.06, y, ZT + 2.85), (.06, y, ZT + 3.05 + math.sqrt(max(.01, 1.36 ** 2 - y * y)))], .05, .05, 'iron', (1, 0, 0)) for y in (-.9, -.45, 0, .45, .9)]; B.leiste([(.06, -1.33, ZT + 2.8), (.06, 1.33, ZT + 2.8)], .22, .08, 'holz', (1, 0, 0)); B.system()
    for s in (-1, 1): B.kasten(X + .2, s * 2.7 - .6, ZT, 1.2, 1.2, .9, G); B.dreh(X + .8, s * 2.7, [(ZT + .9, .3), (ZT + 1.05, .55), (ZT + 1.45, .68), (ZT + 1.9, .5), (ZT + 2.12, .02)], G)
    [B.kasten(X, -1.9, ZT, .45 * (3 - i), 3.8, .16 * (i + 1), G) for i in range(3)]
    # Stadtwappen aus Keramik (eigene, vereinfachte Zeichnung)
    a = rad(ZT + 8) - .15; W = lambda y, z, e=0.: (a + .32 + e, -y, ZT + 6.3 + z); B.kasten(a - .3, -1.85, ZT + 6.3, .6, 3.7, 4.4, 'ws', G)
    sch = [(-.8, 2.5), (-.8, 1.1), (-.45, .55), (0, .3), (.45, .55), (.8, 1.1), (.8, 2.5)]; f = lambda P_, m_, e: B.f([W(y, z, e) for y, z in P_], m_)
    f(sch, 'rot', .05); f([(-.6, 1.3), (.6, 1.3), (.6, 1.75), (.35, 1.75), (.35, 2.2), (.12, 2.2), (.12, 1.85), (-.12, 1.85), (-.12, 2.2), (-.35, 2.2), (-.35, 1.75), (-.6, 1.75)], 'ws', .09); f([(-.45, 2.6), (.45, 2.6), (.3, 3.2), (0, 3.5), (-.3, 3.2)], 'gru', .06); f([(-.3, 3.55), (.3, 3.55), (0, 4.1)], 'gelb', .06)
    for s in (-1, 1): f([(s * y, z) for y, z in ((.95, .5), (1.6, .7), (1.68, 1.8), (1.3, 2.5), (1.55, 3.1), (1.2, 3.55), (.9, 3.1), (1.05, 2.2), (.9, 1.4))][::s], 'hex:c4502a', .06)
    # kleiner Erker über dem Eingang
    z = 33.4; x = rad(z) - .3; B.kasten(x, -1.15, z, 1.5, 2.3, 2.6, G); B.kasten(x, -1.3, z + 2.6, 1.7, 2.6, .25, G); B.f([(x + 1.7, -1.3, z + 2.85), (x + 1.7, 1.3, z + 2.85), (x, 1.3, z + 3.9), (x, -1.3, z + 3.9)], G); [B.f([(x + 1.7 * (1 - q), y, z + 2.85 + 1.05 * q) for q, _ in ((0, 0), (1, 0))] + [(x, y, z + 2.85)], G) for y in (-1.3, 1.3)]; B.f([(x + 1.52, -.75, z + 1.2), (x + 1.52, .75, z + 1.2), (x + 1.52, .75, z + 2.2), (x + 1.52, -.75, z + 2.2)], 'ws'); B.f([(x, -1.15, z), (x + 1.5, -1.15, z), (x + 1.5, 1.15, z), (x, 1.15, z)], G)
    for y in (-.95, 0, .95): B.kasten(x, y - .22, z - 1.6, .75, .44, 1.6, G, None, G); B.kasten(x + .6, y - .22, z - .85, .75, .44, .85, G, None, G)
    # ---- Bogenkranz: Pfeilervorlagen auf Konsolen, dazwischen je drei Blendbögen ----
    ph = pi / N; ECK = [2 * pi * i / N + ph for i in range(N)]; co = math.cos(ph); E = lambda i, r, z: V(r / co, ECK[i % N], z)
    for i in range(N):
        a, b = np.array(E(i, RP, 0)[:2]), np.array(E(i - 1, RP, 0)[:2]); L = math.dist(a, b); hinten = i == N // 2
        H = [oeff(L * q, 0, 1.12, 2.5 if e else 2.1, 'b') for q, e in ((.29, 0), (.5, 1), (.71, 0))]; B.loch(tuple(a), tuple(b), ZB - 3.2, [(0, 0), (L, 0), (L, 3.2), (0, 3.2)], [[(u, max(.0, z)) for u, z in h] for h in H] if not hinten else [], 1.4, G)
        n = V(1, 2 * pi * i / N, 0); u = np.array([-n[1], n[0]])       # kleines Rundfenster im mittleren Bogen
        if not hinten: c = np.array(n[:2]) * (rad(ZB) + .12); w_ = lambda y, z: (*(c + u * y), ZB - 2.35 + z); q_ = _bo(.8, 1.15, 'b'); B.f([w_(-y, z) for y, z in _bo(1.05, 1.42, 'b')], G); B.net.face([B.T(tuple(np.array(w_(-y, z + .12)) + np.array(n) * .05)) for y, z in q_], 'wn', None, (1.5, 0., .8)[i % 3])
    for i in range(N):       # Vorlagen an den Ecken
        B.system(0, 0, ECK[i]); r = RP / co; B.kasten(rad(ZB) - .6, -.95, ZB - 5.2, r - rad(ZB) + .75, 1.9, 5.2, G, None, G); B.dreh(r - .5, 0, [(ZB - 6.1, .25), (ZB - 5.6, .75), (ZB - 5.2, .95)], G, 8); B.system()
    # ---- Vieleck mit Putzfeldern, Fensterband, Traufe ----
    P1 = [E(i, RP + .02, 0)[:2] for i in range(N)][::-1]
    def teile(j, L):
        i = (N - 1 - j) % N       # Feldnummer
        if i == N // 2: return ges(ZB + .3) + [] if False else [ges(ZE - .35)]
        t = auf(L / 2, ZB + .55, L - 1.7, ZF - ZB - .75, P)
        for q in (.24, .5, .76): t += fen(L * q, ZF + .35, 1.25, 1.35, 'r', 2, 2, 'tm', None, .07)
        return t + fen(L / 2, ZB + 2.0, .34, .8, 'r', 1, 1, 'dark') + [ges(ZF), ges(ZF + 2.1), ges(ZE - .35)]
    B.zug(P1, ZB, ZE, G, teile)
    for i in range(N):
        a, b = E(i, RP, 0)[:2], E(i - 1, RP, 0)[:2]; n = V(1, 2 * pi * i / N, 0); B.leiste([(*a, ZB), (*b, ZB)], .5, .32, G, n); B.leiste([(*a, ZB - .34), (*b, ZB - .34)], .2, .16, G, n)
        B.system(0, 0, ECK[i]); r = RP / co; B.kasten(r - .7, -.72, ZB + .25, .86, 1.44, ZE - ZB - .3, G); B.system()
    # ---- Treppenhauserker hinten ----
    x0, x1 = 9.2, 13.0; za = 33.4; h = 2.75
    B.system(0, 0, pi)
    for (a, b, f_) in (((x1, h), (x1, -h), 1), ((x0, h), (x1, h), 0), ((x1, -h), (x0, -h), 0)):
        L = math.dist(a, b); t = []
        if f_:
            for q, c in enumerate((-1.15, -.05, 1.05)):
                for g in range(4): z = za + 1.3 + g * 4.35 - q * .35; [t.extend(fen(L / 2 + c, z + e, .72, 1.25, 'r', 1, 2, 'tm')) for e in (0, 1.9)]
            t += auf(.42, za + .1, .84, ZE - za - .6, G) + auf(L - .42, za + .1, .84, ZE - za - .6, G)
        B.wand(a, b, za, ZE, K if not f_ else G, t + [ges(za + .8), ges(ZB), ges(ZE - .35)])
    B.f([(x0, -h, za), (x1, -h, za), (x1, h, za), (x0, h, za)], G); B.kasten(x0, -h - .12, za - .55, x1 - x0 + .15, 2 * h + .24, .6, G, None, G)
    for y in (-2.3, -.78, .78, 2.3): B.kasten(x0, y - .42, za - 2.7, 2.1, .84, 2.3, G, None, G); B.kasten(x0 + 1.4, y - .42, za - 1.7, 1.6, .84, 1.3, G, None, G)
    # Austritt zur Terrasse und Anbau
    z = ZT + 4.6; B.kasten(rad(z) - .4, -.95, z, .75, 1.9, 3.0, G); B.f([(rad(z) + .37, .62, z + .1), (rad(z) + .37, -.62, z + .1), (rad(z) + .37, -.62, z + 2.5), (rad(z) + .37, .62, z + 2.5)], 'tm'); B.kasten(rad(z) - .4, -1.6, z - .22, 2.2, 3.2, .22, G, None, G)
    for s in (-1, 1):
        for i in range(12): B.kasten(rad(z) + .35, s * (1.6 + .32 * i) - .16 * (s < 0) * 2 - .0, z - .22 - .36 * (i + 1), 1.3, .33, .1, 'tm', None, 'tm')
        for x in (rad(z) + .35, rad(z) + 1.65): B.stab((x, s * 1.6, z - .4), (x, s * 5.4, ZT + .1), .09, 'tm', 5); B.stab((x, s * 1.6, z + .85), (x, s * 5.4, ZT + 1.2), .03, 'iron', 5); [B.stab((x, s * (1.6 + 3.8 * q), z - .4 - 4.1 * q), (x, s * (1.6 + 3.8 * q), z + .85 - 4.2 * q), .02, 'iron', 4) for q in np.linspace(0, 1, 9)]
    B.stab((rad(z) + 1.75, -1.6, z + .85), (rad(z) + 1.75, 1.6, z + .85), .03, 'iron', 5)
    B.kasten(22.6, -7.2, 0, 4.2, 14.4, ZT + .5, K, 'pave'); B.kasten(22.5, -7.35, ZT + .5, 4.45, 14.7, .28, G); B.f([(26.84, 1.9, .1), (26.84, -1.9, .1), (26.84, -1.9, 2.7), (26.84, 1.9, 2.7)], 'zugs'); [B.leiste([(26.86, y, .1), (26.86, y, 2.7)], .07, .04, 'tm', (1, 0, 0)) for y in (-1.9, -.95, 0, .95, 1.9)]; B.f([(26.84, -3.4, .1), (26.84, -4.9, .1), (26.84, -4.9, 2.9), (26.84, -3.4, 2.9)], 'dark'); B.leiste([(26.86, -3.3, 3.05), (26.86, -5., 3.05)], .3, .1, G, (1, 0, 0))
    B.system()
    # ---- Dach: flaches Zeltdach mit weitem Überstand, Kupferspitze ----
    U = [E(i, RP + 1.75, ZE - .35) for i in range(N)]; M_ = [E(i, RP * .62, ZE + 2.6) for i in range(N)]; S = [E(i, .8, 58.2) for i in range(N)]
    for i in range(N):
        j = (i + 1) % N; B.f([U[i], U[j], M_[j], M_[i]], 'hb'); B.f([M_[i], M_[j], S[j], S[i]], 'hb'); B.leiste([U[i], M_[i], S[i]], .34, .12, 'hb', V(.5, ECK[i], 1))
        w0, w1 = E(i, RP - .1, ZE - .05), E(j, RP - .1, ZE - .05); u0, u1 = (*U[i][:2], ZE - .45), (*U[j][:2], ZE - .45); B.f([w0, w1, u1, u0], 'holz'); B.leiste([U[i], U[j]], .26, .16, 'cu', V(1, 2 * pi * j / N, 0))
        for q in np.linspace(.06, .94, 9): p, e = np.array(w0) + (np.array(w1) - w0) * q, np.array(u0) + (np.array(u1) - u0) * q; B.leiste([tuple(p - [0, 0, .05]), tuple(e - [0, 0, .05])], .16, -.2, 'holz')
        B.system(0, 0, ECK[i]); B.stab((U[0][0] * 0 + (RP + 1.75) / co, 0, ZE - .3), ((RP + 1.75) / co + .75, 0, ZE - .15), .06, 'cu', 5); B.system()
    B.dreh(0, 0, [(57.9, 1.05), (58.5, .8), (59.1, .42), (60., .24), (61.2, .13), (61.4, .26), (61.6, .26), (61.8, .1), (62.1, .02)], 'cu'); B.kasten(.05, -.02, 60.2, .75, .04, .4, 'cu')
    B.system(0, 0, pi); B.gaube((8.4, 0, 54.), (1, 0), 1.3, .9, 1.6, 'cu', 'cu', [], True); B.system()
    # Kern gegen Durchblick
    B.dreh(0, 0, [(ZT + .05, 10.6), (ZB - .3, 9.5), (ZB, 10.4), (ZE - .6, 10.4), (ZE - .5, .1)], 'dark', 24); B.prisma([(r0 - 1.7, -1.7), (r0 - .6, -1.7), (r0 - .6, 1.7), (r0 - 1.7, 1.7)], ZT + .05, ZT + 6, 'dark', 'dark')
from modell import _bo
