# Gehry-Tower (Frank O. Gehry, 2001): Fuß aus dem OSM-Umriss, Dachkante aus Oberflächenmodell/Luftbild (LGLN), Fassade nach Fotos (Wikimedia Commons)
from modell import *
BLICK = 1.35
M = 'eds'
# Ecken: unten und oben (gegen den Uhrzeigersinn im Bild: Westen → Süden → Osten → Norden); dazwischen verdreht und gebaucht
UN = [(-5.6, -9.6), (-9.7, 5.6), (3.2, 9.5), (6.9, -4.4)]; OB = [(-7.0, -6.2), (-12.0, 5.8), (-.3, 10.9), (4.9, -1.2)]; HO = [35.2, 33.6, 32.4, 33.4]
def mitte(t, i):       # Ecke i in Höhe t (0…1): Verlauf mit Schwung wie auf den Fotos
    k = t * t * (3 - 2 * t) * .55 + t * .45; b = math.sin(pi * t) * (1.05, .85, .3, .8)[i]; a, c = np.array(UN[i]), np.array(OB[i]); m = np.array((-2.6, 1.0)); p = a + (c - a) * k; return p + (p - m) / np.linalg.norm(p - m) * b
def punkt(i, u, z):       # Fassade i (Ecke i → i + 1), u 0…1, Höhe z: leicht nach außen gewölbte Fläche
    j = (i + 1) % 4; h = HO[i] + (HO[j] - HO[i]) * u; t = min(1., z / h); a, b = mitte(t, i), mitte(t, j); d = b - a; n = np.array([-d[1], d[0]]) / np.linalg.norm(d); w = 4 * u * (1 - u) * ((.75, .35, .5, .6)[i] * (1 - t) + (.35, .5, .4, .35)[i] * t); return (*(a + d * u + n * w), z), (*n, 0)
def bau(B):
    ez = 3.9; dz = 3.42
    for i in range(4):
        L = math.dist(UN[i], UN[(i + 1) % 4]); nf = 5 if i in (0, 2) else 5; top = lambda u: HO[i] + (HO[(i + 1) % 4] - HO[i]) * u + 4 * u * (1 - u) * .35; FE = []
        P = lambda u, z, e=0.: tuple(np.array(punkt(i, u, z)[0]) + np.array(punkt(i, u, z)[1]) * e)
        for g in range(8):
            z0 = ez + 1.25 + g * dz
            for k in range(nf):       # Fenster je Geschoss leicht versetzt, wie im Original
                u = (k + .5 + .16 * math.sin(g * 1.9 + k * 2.3 + i)) / nf; FE.append((u - .66 / L * 1.02, u + .66 / L * 1.02, z0, z0 + 1.92))
        EG = [(.09, .29, .12, 3.05), (.38, .62, .12, 3.05), (.71, .91, .12, 3.05)] if i in (0, 1) else [(.3, .5, .12, 2.6)] if i == 3 else []; Loch = FE + EG
        us = sorted({0., 1., *np.linspace(0, 1, 11).round(4), *[v for f in Loch for v in f[:2]]}); us = [u for a, u in enumerate(us)]
        # Fläche aus Zellen entlang der Öffnungskanten: je Geschossband eigene Teilung
        band = [0., .12, 3.05, ez] + [z for g in range(8) for z in (ez + 1.25 + g * dz, ez + 1.25 + g * dz + 1.92)]; band = sorted(set(band)); band += [None]
        V = {}
        def flaeche_(u0, u1, za, zb):
            nu, nz = max(1, round((u1 - u0) * L / 1.25)), max(1, round((min(zb(.5), 99) - za) / 1.25))
            for a in range(nu):
                for b in range(nz):
                    ua, ub = u0 + (u1 - u0) * a / nu, u0 + (u1 - u0) * (a + 1) / nu; q = lambda u, f: P(u, za + (zb(u) - za) * f); pts = [q(ua, b / nz), q(ub, b / nz), q(ub, (b + 1) / nz), q(ua, (b + 1) / nz)]; G.append((pts, [(ua * L, pts[0][2]), (ub * L, pts[1][2]), (ub * L, pts[2][2]), (ua * L, pts[3][2])]))
        G = []
        for za, zb in zip(band, band[1:]):
            f = [q for q in Loch if zb is not None and q[2] <= za + 1e-6 and q[3] >= zb - 1e-6]; g = [0.] + [v for q in sorted(f) for v in q[:2]] + [1.]; o = (lambda u, zb=zb: zb) if zb is not None else top
            for u0, u1 in zip(g[::2], g[1::2]): flaeche_(u0, u1, za, o)
        # glatte Schale: gemeinsame Punkte je Fassade, Kanten der Ecken bleiben scharf
        idx, VV, FF, UV = {}, [], [], []
        for pts, uv in G:
            t = []
            for p, w in zip(pts, uv):
                k = tuple(np.round(p, 3)); 
                if k not in idx: idx[k] = len(VV); VV.append(tuple(B.T(p))); UV.append(w)
                t.append(idx[k])
            FF.append(t)
        B.net.grid(VV, FF, M, UV, 0, True)
        # Öffnungen: tiefe Laibung, Scheibe, Rahmen
        for n_, (u0, u1, z0, z1) in enumerate(Loch):
            eg = z0 < 1; d = .42 if not eg else .7; A = [P(u0, z0), P(u1, z0), P(u1, z1), P(u0, z1)]; I = [P(u0, z0, -d), P(u1, z0, -d), P(u1, z1, -d), P(u0, z1, -d)]
            for a in range(4): b = (a + 1) % 4; B.f([A[a], A[b], I[b], I[a]], M)
            li = .0 if (n_ * n_ * 7 + n_ * 3 + i * 5) % 11 < 3 and not eg else 1.5 if eg else (.75, 1., 1.3)[(n_ * n_ + n_ // 3 + i) % 3]; B.net.zz = (B.net.zz * 7.31 + .618) % 1; B.net.face([B.T(p) for p in I], 'wn', [(0, 0), (1, 0), (1, 1), (0, 1)], li)
            nn = punkt(i, (u0 + u1) / 2, z0)[1]; R = [tuple(np.array(p) + np.array(nn) * .03) for p in I]; B.leiste(R, .1 if not eg else .12, .06, 'tm', nn, True); mid = lambda a, b, f=.5: tuple(np.array(R[a]) + (np.array(R[b]) - R[a]) * f)
            if eg: [B.leiste([tuple(np.array(R[0]) + (np.array(R[1]) - R[0]) * f), tuple(np.array(R[3]) + (np.array(R[2]) - R[3]) * f)], .07, .05, 'tm', nn) for f in (.34, .67)]; B.leiste([mid(0, 3, .74), mid(1, 2, .74)], .07, .05, 'tm', nn)
        # Blechfugen: liegende Tafeln, senkrechte Stöße versetzt
        nn = lambda u, z: punkt(i, u, z)[1]; frei = lambda u, z: not any(q[0] - .004 < u < q[1] + .004 and q[2] - .02 < z < q[3] + .02 for q in Loch)
        zs = np.arange(.98, 32, .98)
        for r, z in enumerate(zs):
            N = 10
            for a in range(N):
                u0, u1 = a / N, (a + 1) / N
                if z < top(u0) - .5 and frei(u0, z) and frei(u1, z) and frei((u0 + u1) / 2, z): B.leiste([P(u0, z, .004), P(u1, z, .004)], .022, .008, 'blei', nn((u0 + u1) / 2, z))
                us_ = (a + (.5 if r % 2 else 0)) / N
                if 0 < us_ < 1 and z + .98 < top(us_) and frei(us_, z + .1) and frei(us_, z + .49) and frei(us_, z + .9): B.leiste([P(us_, z, .004), P(us_, z + .98, .004)], .022, .008, 'blei', nn(us_, z))
        # Attika: Innenseite und Abdeckung
        for a in range(10):
            u0, u1 = a / 10, (a + 1) / 10; o0, o1 = P(u0, top(u0)), P(u1, top(u1)); i0, i1 = (tuple(np.array(P(u, top(u), -.55))) for u in (u0, u1)); B.f([o0, o1, i1, i0], M); B.f([i0, i1, (*i1[:2], 32.), (*i0[:2], 32.)], 'blei')
    D = [P_[:2] for i in range(4) for P_ in [punkt(i, u, 32.2)[0] for u in np.linspace(0, .9, 5)]]; G = sg.Polygon(D).buffer(-.15); B.platte((0, 0, 32.15), (1, 0, 0), (0, 1, 0), G, 'kc', 0., (0, 0, 1))
    B.system(-3.6, 2.2, .42); B.kasten(-2.2, -2.6, 32.1, 3.4, 3.6, 1.9, 'pln', 'mem'); B.kasten(2., 1.2, 32.1, 3., 2.6, 1.1, 'blei'); B.kasten(-3.8, 3.4, 32.1, 4.4, 1.3, 1., 'tm'); [B.kasten(-3.6 + k * 1.05, 3.55, 33.1, .7, 1., .12, 'dark') for k in range(4)]; B.stab((-2.8, -3.2, 32), (-2.8, -3.2, 35.6), .04, 'tm', 5); B.system()
    # Kern gegen Durchblick
    for z0, z1 in zip(np.arange(.1, 32, 4.), np.append(np.arange(4.1, 32, 4.), 32.)): t = (z0 + z1) / 2 / 34; q = np.array([mitte(t, i) for i in range(4)]); m = q.mean(0); B.prisma([tuple(m + (p - m) * .8) for p in q], z0, z1, 'dark', 'dark', 'dark')
    # blauer Treppen- und Anschlussbau zum Nachbarhaus
    q = [(3.4, 7.4), (9.8, 4.6), (9.8, -2.9), (5.2, -1.8), (4.2, .4)]; q = [(4.0, 6.8), (9.9, 4.6), (9.9, -3.0), (5.6, -2.0)]
    def T(i, L): return [t for g in range(6) for t in fen(L * (.68 if i == 2 else .5), 1.2 + g * 3.1, 1.35, 1.75, 'r', 1, 1, 'tm')] + [z for g in range(7) for z in auf(L / 2, .85 + g * 3.1, L, .05, 'bru')] if L > 4 else []
    B.zug(q, 0, 20.4, 'btb', T); B.f([(*p, 20.4) for p in q], 'blei'); [B.leiste([(*a, 20.42), (*b, 20.42)], .3, .12, 'btb') for a, b in zip(q, q[1:] + q[:1])]; c = np.mean(q, 0); B.prisma([tuple(c + (np.array(p) - c) * .72) for p in q], .1, 20., 'dark', 'dark', 'dark')
    # Gehwegplatten
    B.platte((0, 0, .02), (1, 0, 0), (0, 1, 0), sg.Polygon([punkt(i, u, 0)[0][:2] for i in range(4) for u in np.linspace(0, .9, 5)]).buffer(2.2), 'pave', 0., (0, 0, 1))
