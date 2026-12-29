# Gehry-Tower (Frank O. Gehry, 2001): Dachkante aus Oberflächenmodell/Luftbild (LGLN), Fassade nach Fotos (Wikimedia Commons)
# Fuß 26.12.2026 berichtigt: er steht in der Bauflucht der beiden Straßen, erst der Schaft dreht sich um rund 22°. Rechnung mit sechs Fotos (Kamera eingepasst): alter Fuß 45 Bildpunkte Fehler, dieser 11
# Seiten: 0 Goethestraße, 1 Brandwand zum Nachbarn (glatt, eine Fensterreihe an der Straßenecke), 2 Hof (kein Foto), 3 Reuterstraße
from modell import *
BLICK = 1.62
M = 'schiene'       # glattes Metall ohne Putzfaktur (Farbe im Lichtplan)
M2 = 'eds'          # jede dritte Tafel etwas heller: so entsteht das unruhige Schimmern der Edelstahltafeln auf den Fotos
GLAS = 'glh'        # unbeleuchtete Scheiben: dunkel grünlich wie auf den Fotos, nicht himmelblau
# Ecken: unten und oben (gegen den Uhrzeigersinn im Bild: Westen → Süden → Osten → Norden); dazwischen verdreht und gebaucht
UN = [(-9.6, -2.9), (-9.5, 9.6), (3.0, 9.4), (4.0, -3.0)]; OB = [(-6.6, -6.4), (-12.4, 5.3), (-.3, 10.9), (4.6, -1.8)]; HO = [35.2, 33.6, 32.4, 33.4]
def mitte(t, i):       # Ecke i in Höhe t (0…1): Verlauf mit Schwung wie auf den Fotos
    b = math.sin(pi * t) * (.1, .7, .3, .5)[i]; a, c = np.array(UN[i]), np.array(OB[i]); m = np.array((-3., 2.8)); p = a + (c - a) * t; return p + (p - m) / np.linalg.norm(p - m) * b
def punkt(i, u, z):       # Fassade i (Ecke i → i + 1), u 0…1, Höhe z: leicht nach außen gewölbte Fläche
    j = (i + 1) % 4; h = HO[i] + (HO[j] - HO[i]) * u; t = min(1., z / h); a, b = mitte(t, i), mitte(t, j); d = b - a; n = np.array([-d[1], d[0]]) / np.linalg.norm(d); w = 4 * u * (1 - u) * ((.55, .2, .3, .55)[i] * (1 - t) + (.6, .5, .4, 1.15)[i] * t); return (*(a + d * u + n * w), z), (*n, 0)
ANB = [(3.4, 5.4), (9.9, 4.1), (9.7, -1.7), (3.4, -1.7)]       # blauer Treppen- und Anschlussbau, Westen → Süden → Osten → Norden
def innen(p): return p[2] < 21.5 and p[1] < 6.4 and p[0] > 0
def bau(B):
    ez = 3.9; dz = 3.42
    for i in range(4):
        L = math.dist(UN[i], UN[(i + 1) % 4]); nf = 5; top = lambda u: HO[i] + (HO[(i + 1) % 4] - HO[i]) * u + 4 * u * (1 - u) * .35; FE = []
        P = lambda u, z, e=0.: tuple(np.array(punkt(i, u, z)[0]) + np.array(punkt(i, u, z)[1]) * e)
        for g in range(8):
            z0 = ez + 1.25 + g * dz
            for k in range(nf):       # Fenster je Geschoss leicht versetzt, wie im Original
                u = (k + .5 + .16 * math.sin(g * 1.9 + k * 2.3 + i)) / nf; 
                if i == 1:
                    if k or g < 2: continue
                    u = .1
                if i == 2 and innen(P(u, z0 + 1.9)): continue       # steckt hinter dem blauen Bau
                FE.append((u - .66 / L * 1.02, u + .66 / L * 1.02, z0, z0 + 1.92))
        EG = [(.09, .29, .12, 3.05), (.38, .62, .12, 3.05), (.71, .91, .12, 3.05)] if i == 0 else [(.08, .3, .12, 3.05), (.4, .62, .12, 3.05), (.72, .92, .12, 3.05)] if i == 3 else []; Loch = FE + EG
        us = sorted({0., 1., *np.linspace(0, 1, 11).round(4), *[v for f in Loch for v in f[:2]]}); us = [u for a, u in enumerate(us)]
        # Fläche aus Zellen entlang der Öffnungskanten: je Geschossband eigene Teilung
        band = [0., .12, 3.05, ez] + [z for g in range(8) for z in (ez + 1.25 + g * dz, ez + 1.25 + g * dz + 1.92)]; band = sorted(set(band)); band += [None]
        V = {}
        def flaeche_(u0, u1, za, zb):
            oben = zb(.5); zl = [za] + [r * .98 for r in range(1, 40) if za + .02 < r * .98 < oben - .35] + [None]       # Teilung genau an den Blechfugen
            for z0_, z1_ in zip(zl, zl[1:]):
                r = int(((z0_ + (z1_ if z1_ is not None else z0_ + .1)) / 2) / .98); us_ = [u0] + sorted({v for v in [(a + (.5 if (r - 1) % 2 else 0)) / 14 for a in range(0, 15)] if u0 + .004 < v < u1 - .004}) + [u1]
                for ua, ub in zip(us_, us_[1:]):
                    q = lambda u, z: P(u, zb(u) if z is None else z); pts = [q(ua, z0_), q(ub, z0_), q(ub, z1_), q(ua, z1_)]; ta = int(((ua + ub) / 2 - (.5 / 14 if (r - 1) % 2 else 0)) * 14 + 1); h_ = math.sin(ta * 12.9898 + r * 78.233 + i * 37.7) * 43758.5453 % 1; G.append((pts, [(ua * L, pts[0][2]), (ub * L, pts[1][2]), (ub * L, pts[2][2]), (ua * L, pts[3][2])], M2 if h_ < .36 or B.karte else M))
        G = []
        for za, zb in zip(band, band[1:]):
            f = [q for q in Loch if zb is not None and q[2] <= za + 1e-6 and q[3] >= zb - 1e-6]; g = [0.] + [v for q in sorted(f) for v in q[:2]] + [1.]; o = (lambda u, zb=zb: zb) if zb is not None else top
            for u0, u1 in zip(g[::2], g[1::2]): flaeche_(u0, u1, za, o)
        # glatte Schale: gemeinsame Punkte je Fassade, Kanten der Ecken bleiben scharf
        idx, VV, FF, UV = {}, [], {M: [], M2: []}, []
        for pts, uv, m_ in G:
            t = []
            for p, w in zip(pts, uv):
                k = tuple(np.round(p, 3)); 
                if k not in idx: idx[k] = len(VV); VV.append(tuple(B.T(p))); UV.append(w)
                t.append(idx[k])
            FF[m_].append(t)
        [B.net.grid(VV, FF[m_], m_, UV, 0, True) for m_ in FF]
        # Öffnungen: tiefe Laibung, Scheibe, Rahmen
        for n_, (u0, u1, z0, z1) in enumerate(Loch):
            eg = z0 < 1; d = .42 if not eg else .7; A = [P(u0, z0), P(u1, z0), P(u1, z1), P(u0, z1)]; I = [P(u0, z0, -d), P(u1, z0, -d), P(u1, z1, -d), P(u0, z1, -d)]
            for a in range(4): b = (a + 1) % 4; B.f([A[a], A[b], I[b], I[a]], M)
            q_ = math.sin(n_ * 12.9 + i * 4.1) * 43758.5 % 1; g_ = n_ and int((z0 - ez) / dz); an_ = {0: .85, 1: .45, 3: .7, 5: .8}.get(g_, .06); li = 1.5 if eg else 0. if q_ > an_ else 1.4 if q_ < an_ * .5 else 1.       # ganze Geschosse hell wie auf dem Abendfoto
            B.net.zz = (B.net.zz * 7.31 + .618) % 1; B.net.face([B.T(p) for p in I], 'wn' if li else GLAS, [(0, 0), (1, 0), (1, 1), (0, 1)], li)
            nn = punkt(i, (u0 + u1) / 2, z0)[1]; R = [tuple(np.array(p) + np.array(nn) * .03) for p in I]; B.leiste(R, .1 if not eg else .12, .06, 'tm', nn, True); mid = lambda a, b, f=.5: tuple(np.array(R[a]) + (np.array(R[b]) - R[a]) * f)
            if eg: [B.leiste([tuple(np.array(R[0]) + (np.array(R[1]) - R[0]) * f), tuple(np.array(R[3]) + (np.array(R[2]) - R[3]) * f)], .07, .05, 'tm', nn) for f in (.34, .67)]; B.leiste([mid(0, 3, .74), mid(1, 2, .74)], .07, .05, 'tm', nn)
        # Blechfugen: liegende Tafeln, senkrechte Stöße versetzt
        nn = lambda u, z: punkt(i, u, z)[1]
        def laeufe(a, b, S):       # freie Stücke zwischen a und b, S = gesperrte Bereiche
            r = []; c = a
            for p, q in sorted(S):
                if p > c + .004: r.append((c, min(p, b)))
                c = max(c, q)
            return r + ([(c, b)] if c < b - .004 else [])
        zs = np.arange(.98, 36, .98)
        for r, z in enumerate(zs):
            for a, b in laeufe(0., 1., [(q[0], q[1]) for q in Loch if q[2] - .01 < z < q[3] + .01]):
                U = [a] + [v / 10 for v in range(1, 10) if a + .02 < v / 10 < b - .02] + [b]; U = [u for u in U if z < top(u) - .3]
                if len(U) > 1: B.leiste([P(u, z, .004) for u in U], .011, .006, 'blei', nn((a + b) / 2, z))
            for a in range(1, 14):
                u = (a + (.5 if r % 2 else 0)) / 14
                if u >= 1: continue
                for c, d in laeufe(z, min(z + .98, top(u) - .05), [(q[2], q[3]) for q in Loch if q[0] - .003 < u < q[1] + .003]):
                    if d - c > .12: B.leiste([P(u, c, .004), P(u, d, .004)], .011, .006, 'blei', nn(u, c))
        # Attika: Innenseite und Abdeckung
        for a in range(10):
            u0, u1 = a / 10, (a + 1) / 10; o0, o1 = P(u0, top(u0)), P(u1, top(u1)); i0, i1 = (tuple(np.array(P(u, top(u), -.55))) for u in (u0, u1)); B.f([o0, o1, i1, i0], M); B.f([i0, i1, (*i1[:2], 32.), (*i0[:2], 32.)], 'blei')
    D = [P_[:2] for i in range(4) for P_ in [punkt(i, u, 32.2)[0] for u in np.linspace(0, .9, 5)]]; G = sg.Polygon(D).buffer(-.15); B.platte((0, 0, 32.15), (1, 0, 0), (0, 1, 0), G, 'kc', 0., (0, 0, 1))
    B.system(-3.4, 2.0, .42); B.kasten(-2.2, -2.6, 32.1, 3.4, 3.6, 1.9, 'pln', 'mem'); B.kasten(2., 1.2, 32.1, 3., 2.6, 1.1, 'blei'); B.kasten(-3.8, 3.4, 32.1, 4.4, 1.3, 1., 'tm'); [B.kasten(-3.6 + k * 1.05, 3.55, 33.1, .7, 1., .12, 'dark') for k in range(4)]; B.stab((-2.8, -3.2, 32), (-2.8, -3.2, 35.6), .04, 'tm', 5); B.system()
    # Kern gegen Durchblick
    for z0, z1 in zip(np.arange(.1, 32, 4.), np.append(np.arange(4.1, 32, 4.), 32.)): t = (z0 + z1) / 2 / 34; q = np.array([mitte(t, i) for i in range(4)]); m = q.mean(0); B.prisma([tuple(m + (p - m) * .8) for p in q], z0, z1, 'dark', 'dark', 'dark')
    # blauer Treppen- und Anschlussbau zum Nachbarhaus
    q = ANB; H_ = 20.6
    def T(i, L):       # 0 Hof (kein Foto), 1 Nachbarhaus, 2 Reuterstraße: zwei Fensterreihen, unten dunkles Tor, 3 steckt im Turm
        if i in (1, 3): return []
        t = [w for g in range(5) for u in ([.27, .69] if i == 2 else [.5]) for w in fen(L * u, 4.75 + g * 3.2, 1.35, 1.85, 'r', 1, 1, 'tm')]
        return t + (fen(L * .47, .15, L * .74, 3., 'r', 4, 1, 'tm', 'dim', .08) if i == 2 else [])
    for a in (0, 1, 2):       # Stöße der blauen Glastafeln
        A_, B_ = np.array(q[a]), np.array(q[a + 1]); L = math.dist(A_, B_); d = (B_ - A_) / L; n = np.array((-d[1], d[0])); [B.leiste([(*(A_ + n * .004), z), (*(B_ + n * .004), z)], .03, .012, 'dark', (*n, 0)) for z in np.arange(4.25, 20., 3.2)]
    B.zug(q, 0, H_, 'fin-b', T); B.f([(*p, H_ - .25) for p in q], 'blei'); B.zug(q, H_, H_ + .18, 'fin-b'); c = np.mean(q, 0); B.zug([tuple(c + (np.array(p) - c) * .955) for p in q][::-1], H_ - .3, H_ + .18, 'blei'); K = [tuple(c + (np.array(p) - c) * .955) for p in q]
    for a in range(4): b = (a + 1) % 4; B.f([(*q[a], H_ + .18), (*q[b], H_ + .18), (*K[b], H_ + .18), (*K[a], H_ + .18)], 'fin-b')
    B.prisma([tuple(c + (np.array(p) - c) * .72) for p in q], .1, 20., 'dark', 'dark', 'dark')
    # Gehwegplatten
    B.platte((0, 0, .02), (1, 0, 0), (0, 1, 0), sg.Polygon([punkt(i, u, 0)[0][:2] for i in range(4) for u in np.linspace(0, .9, 5)]).buffer(2.2), 'pave', 0., (0, 0, 1))
