# Expo-Dach (2000; Herzog + Partner, Tragwerk IEZ Natterer): zehn Holzschirme je rund 40 × 40 m, über 26 m hoch (hannover.de); Umriss OSM (w96063916), Pavillons OSM (w333158321, …324, …327, …328, 8,8 m)
# Gitterschalen, Kragträger und Stützen nach den Fotos EXPO-Holzdach_Messe_Hannover.jpg, Expo_2000_Dach_Holzkonstruktion.jpg, EXPO-2000-Dach_Februar_2016.jpg (Wikimedia Commons, nur angesehen). Hermesturm 88,8 m (Structurae), Lage OSM, Form nach 2000-08-Expo-Hannover-Expo-Dach-01.jpg
# Höhe von Stützenkopf und Schirmecken aus den Fotos geschätzt; Rasterweite der Rippen vergröbert
from modell import *
BLICK = .95; RAHMEN = (0, -10, 12, 78)
HR, HS, HB, WE = 'hex:7a4f2e', 'hex:a9774a', 'hex:5c3a22', 'ws'       # Rippen, Stützen, Schalung, Dachbahn
M_ = [(x, y) for x in (-39.85, 0.) for y in (-59.75, -19.9, 19.95, 59.8)] + [(39.85, -59.75), (39.85, -19.9)]
Z0, Z1, Z2, R = 17.3, 26.0, 22.9, 19.72       # Schalenfuß, Spitze der Kragträger (Seitenmitte), Schirmecke, halbe Seitenlänge
def kr(u): return Z0 + (Z1 - Z0) * (1 - (1 - u) ** 1.75)       # Kragträger: steil am Kopf, flach außen
def rd(v): return Z1 - (Z1 - Z2) * (1 - (1 - v) ** 2.1)       # Rand: von der Spitze durchhängend zur Ecke
def schale(u, v): a = (1 - v) * kr(u) + v * rd(u) + (1 - u) * kr(v) + u * rd(v); return a - ((1 - u) * (1 - v) * Z0 + u * (1 - v) * Z1 + (1 - u) * v * Z1 + u * v * Z2)
def bau(B):
    if not B.karte: B.platte((0, 0, -.035), (1, 0, 0), (0, 1, 0), sg.Polygon([(-61, -81), (-61, 81), (21.5, 81), (21.5, 1.6), (61, 1.6), (61, -81)]).union(sg.box(55, -8, 65, 16)).union(sg.Point(-100.2, -4.4).buffer(7.5)), 'nass', 0., (0, 0, 1))       # Boden unter dem Überhang (stadtbild.py schneidet ihn dort aus)
    k = 10; g = np.linspace(0, 1, k + 1)
    for n_, (mx, my) in enumerate(M_):
        for sx in (-1, 1):
            for sy in (-1, 1):
                P = lambda u, v, d=0.: (mx + sx * u * R, my + sy * v * R, schale(u, v) + d)
                V = [(u, v) for v in g for u in g]; F = [[j * (k + 1) + i, j * (k + 1) + i + 1, (j + 1) * (k + 1) + i + 1, (j + 1) * (k + 1) + i] for j in range(k) for i in range(k)]
                for d, m, um in ((.62, WE, 1), (.30, HB, -1)): Fq = F if sx * sy * um > 0 else [f[::-1] for f in F]; Fq = [t_ for f in Fq for t_ in (f[:3], [f[0], f[2], f[3]])]; B.net.grid([tuple(B.T(P(u, v, d))) for u, v in V], Fq, m, [(u * R, v * R) for u, v in V], 0, True)
                q = 17       # Schalen oben als ebene Dreiecke: bei verwundenen Vierecken lag der Messpunkt fürs Licht stellenweise unter der Dachhaut
                for i in range(1, q):       # Rippen in beiden Richtungen, die zweite Lage unter der ersten
                    t = i / q; s = np.linspace(0, 1, 7)
                    if t > .06: B.leiste([P(u, t, .30) for u in s], .17, -.34, HR); B.leiste([P(t, v, .02) for v in s], .17, -.26, HR)
                for f in (lambda t, d: P(1, t, d), lambda t, d: P(t, 1, d)):       # Randträger mit weißer Blende
                    for a, b in zip(g, g[1:]):
                        p, r, e, o = f(a, .66), f(b, .66), f(b, .1), f(a, .1); B.f([p, r, e, o], WE); B.leiste([f(a, .05), f(b, .05)], .3, -.5, HR)
        # Kragträger: je zwei Gurte mit Ausfachung, an der Spitze weiße Kappe
        for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            K = lambda u, e, d: (mx + c * u * R - s * e, my + s * u * R + c * e, kr(u) + d); u_ = np.linspace(.06, .985, 12)
            for e in (-.42, .42): B.leiste([K(u, e, .22) for u in u_], .26, -.62, HS); B.leiste([K(u, e, -.55 - 1.05 * (1 - u) ** 1.5) for u in u_], .26, -.3, HS)
            for i, (a, b) in enumerate(zip(u_, u_[1:])):
                for e in (-.42, .42): lo = lambda u: -.6 - 1.05 * (1 - u) ** 1.5; B.stab(K(a, e, -.3) if i % 2 else K(a, e, lo(a)), K(b, e, lo(b)) if i % 2 else K(b, e, -.3), .09, HS, 5)
                if i % 3 == 0: B.stab(K(a, -.42, -.45), K(a, .42, -.45), .07, 'tm', 5)
            p = [K(.955, e, d) for e, d in ((-.85, .2), (.85, .2), (.85, .95), (-.85, .95))]; q_ = [K(1.004, e, d) for e, d in ((-.85, .1), (.85, .1), (.85, .95), (-.85, .95))]; B.f(q_ if True else q_[::-1], WE); B.f([p[3], p[2], q_[2], q_[3]], WE); [B.f([p[i], q_[i], q_[j], p[j]], WE) for i, j in ((0, 3), (1, 2), (0, 1))]
            B.stab(K(.30, .1, -1.35), K(.30, .1, -1.6), .16, 'spot', 8)       # Leuchte am Kragträger
        # Stützenkopf aus Stahl
        B.kasten(mx - 1.55, my - 1.55, Z0 - 1.75, 3.1, 3.1, .5, 'dark', 'dark', 'dark')
        for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1)): [B.f([(mx + c * .9 - s * e, my + s * .9 + c * e, Z0 - 1.3), (mx + c * 2.7 - s * e, my + s * 2.7 + c * e, Z0 + .6), (mx + c * 1.6 - s * e, my + s * 1.6 + c * e, Z0 + 1.0), (mx + c * .6 - s * e, my + s * .6 + c * e, Z0 + .5)], 'dark') for e in (-.55, -.2, .2, .55)]
        B.kasten(mx - .95, my - .95, Z0 - 1.3, 1.9, 1.9, 1.75, 'dark', 'dark')
        # Turm: vier Tannenstämme, dazwischen Scheiben mit Rautenöffnungen
        zt = Z0 - 1.7; rr = lambda z: 3.15 - 1.75 * (z / zt) ** .92; E = lambda a, b, z, f=1.: (mx + a * rr(z) * f, my + b * rr(z) * f, z)
        for a in (-1, 1):
            for b in (-1, 1): z_ = np.linspace(.55, zt, 6); [B.stab(E(a, b, p), E(a, b, q), .37 - .02 * i, HS, 12) for i, (p, q) in enumerate(zip(z_, z_[1:]))]; B.dreh(*E(a, b, .3)[:2], [(0, .5), (.12, .5), (.14, .2), (.5, .16), (.62, .32)], 'tm', 10)
        zz = [.7, 4.6, 8.6, 12.3, zt - .1]
        for (c, s) in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            W = lambda e, z, d=0.: (mx + (c * (rr(z) + d) - s * e * rr(z)), my + (s * (rr(z) + d) + c * e * rr(z)), z)       # e = −1…1 zwischen den Stämmen
            for side in (-1, 1):       # Dreiecksscheiben: an den Stämmen breit, zur Mitte in Zacken
                pts = [(side * .96, zz[0]), (side * .12, zz[0] + .1), (side * .62, (zz[0] + zz[1]) / 2 + .5), (side * .06, zz[1] + .4), (side * .06, zz[1] + 1.2), (side * .66, (zz[1] + zz[2]) / 2 + 1.0), (side * .07, zz[2] + .7), (side * .07, zz[2] + 1.4), (side * .66, (zz[2] + zz[3]) / 2 + 1.0), (side * .1, zz[3] + .9), (side * .1, zz[4]), (side * .96, zz[4])]
                for a, b in zip(pts[1:], pts[2:-1]):
                    if b[1] - a[1] < .05: continue
                    q0, q1 = (side * .96, a[1]), (side * .96, b[1]); f = [W(*q0), W(*a), W(*b), W(*q1)]; B.f(f if side > 0 else f[::-1], HS); f2 = [W(*q0, -.14), W(*a, -.14), W(*b, -.14), W(*q1, -.14)]; B.f(f2[::-1] if side > 0 else f2, HS); B.f([W(*a), W(*a, -.14), W(*b, -.14), W(*b)], 'rot')       # rote Schnittkanten
                [B.leiste([W(side * .9, z, .02), W(side * .14, z, .02)], .05, .02, HB, (c, s, 0)) for z in (zz[1] + .8, zz[2] + 1.05)]
            for z in (zz[1] + .8, zz[2] + 1.05): B.stab(W(-.98, z, -.05), W(.98, z, -.05), .09, 'tm', 6)
    # Entwässerung und Kreuzverbände zwischen den Schirmen
    # ---- Pavillons unter dem Dach ----
    PV = [[(-5.1, 27.6), (-5.1, 53.7), (35.3, 53.7), (35.3, 47.5), (39.5, 47.5), (39.5, 34.05), (35.3, 34.05), (35.3, 27.6)], [(18.2, -12.1), (18.2, 14.0), (58.6, 14.0), (58.6, 7.75), (62.8, 7.75), (62.8, -5.7), (58.6, -5.7), (58.6, -12.1)], [(18.2, -52.8), (18.2, -26.7), (40.3, -26.7), (40.3, -33.), (44.5, -33.), (44.5, -46.4), (40.3, -46.4), (40.3, -52.8)], [(-32.5, -67.15), (-32.5, -26.9), (-6.35, -26.9), (-6.35, -67.15), (-12.8, -67.15), (-12.8, -71.4), (-26.25, -71.4), (-26.25, -67.15)]]
    for n_, P in enumerate(PV):
        P = [p for p in P]; A = sg.Polygon(P); H = 8.3; q = list(P)
        def T(i, L, n_=n_):
            m = max(1, round(L / 5.2)); w = L / m; t = []
            for a in range(m):
                if (a + i + n_) % 3 == 0 and L > 9: t += []
                else: t += [v for b in range(3) for c in range(4) for v in fen(w * a + (w - .2) * (b + .5) / 3 + .1, .2 + 1.98 * c, (w - .2) / 3 - .08, 1.9, 'r', 1, 1, 'tm', ('dim', 'hi', 'off', 'dim', 'dim')[(a * 5 + b * 3 + c + i) % 5])]
            return t
        for i in range(len(q)):       # Holzfelder als eigene Tafeln vor der Pfosten-Riegel-Wand
            a, b = np.array(q[i]), np.array(q[(i + 1) % len(q)]); L = math.dist(a, b); m = max(1, round(L / 5.2)); w = L / m; u = (b - a) / L; o = np.array([-u[1], u[0]])
            for e in range(m):
                if (e + i + n_) % 3 or L <= 9: continue
                K = lambda x, z, d: (*(a + u * (w * e + x) + o * d), z); x0, x1 = .15, w - .15
                B.f([K(x0, .15, .1), K(x1, .15, .1), K(x1, H - .3, .1), K(x0, H - .3, .1)], HB); [B.f([K(x, .15, .1), K(x, .15, 0), K(x, H - .3, 0), K(x, H - .3, .1)], HB) for x in (x0, x1)]; B.f([K(x0, H - .3, .1), K(x1, H - .3, .1), K(x1, H - .3, 0), K(x0, H - .3, 0)], HB)
                for z in np.arange(.75, H - .5, .6): B.leiste([K(x0 + .02, z, .1), K(x1 - .02, z, .1)], .05, .03, HR, (*o, 0))
        B.zug(q, 0, H, 'tm', T); B.f([(*p, H - .02) for p in q[::-1]], 'kie'); B.zug([p for p in A.buffer(.45, join_style=2).exterior.coords][:-1][::-1] if sg.polygon.orient(A, 1).equals_exact(A, 1e-6) else q, H, H + .5, 'zugs'); G = A.buffer(.45, join_style=2).difference(A.buffer(-.3, join_style=2)); B.platte((0, 0, H + .5), (1, 0, 0), (0, 1, 0), G, 'zugs', 0., (0, 0, 1)); B.platte((0, 0, H), (1, 0, 0), (0, 1, 0), A.buffer(.45, join_style=2).difference(A.buffer(-.02)), 'zugs', 0., (0, 0, -1))
        I = A.buffer(-.8, join_style=2); B.prisma(list(I.exterior.coords)[:-1], .05, H - .3, 'dark', 'dark')
    # ---- Hermesturm: Hauptschaft und Aufzugsröhre, Ringbühnen, Kanzel, Mast ----
    hx, hy = -100.2, -4.4
    B.dreh(hx, hy, [(0, 2.15), (62., 2.05)], 'be', 28); B.dreh(hx - 2.2, hy + 1.8, [(0, .95), (64., .95)], 'be', 18)
    for z in np.arange(3, 62, 2.9): B.kasten(hx - 2.0, hy + 1.3, z, .9, .9, .14, 'zugs')
    for z, r in ((58.6, 3.9), (64.2, 6.3)):
        B.dreh(hx, hy, [(z - .9, 2.1), (z - .2, r - .2), (z, r), (z + .22, r), (z + .24, 2.0)], 'be', 24); [B.stab((hx + (r - .1) * math.cos(t), hy + (r - .1) * math.sin(t), z + h), (hx + (r - .1) * math.cos(t + pi / 16), hy + (r - .1) * math.sin(t + pi / 16), z + h), .03, 'iron', 4) for t in np.arange(32) * pi / 16 for h in (.75, 1.3)]; [B.stab((hx + (r - .1) * math.cos(t), hy + (r - .1) * math.sin(t), z + .2), (hx + (r - .1) * math.cos(t), hy + (r - .1) * math.sin(t), z + 1.3), .03, 'iron', 4) for t in np.arange(32) * pi / 16]
    B.dreh(hx, hy, [(62, 2.05), (67.6, 2.05), (68.2, 3.4), (68.9, 4.2), (69., 4.2)], 'be', 28); N = 24; r = 4.2
    for i in range(N):
        a, b = 2 * pi * i / N, 2 * pi * (i + 1) / N; p, q = (hx + r * math.cos(a), hy + r * math.sin(a)), (hx + r * math.cos(b), hy + r * math.sin(b)); B.wand(q, p, 69., 72.9, 'zugs', fen(math.dist(p, q) / 2, 69.9, math.dist(p, q) - .12, 2.1, 'r', 1, 1, 'tm', ('hi', 'dim', 'hi')[i % 3]))
    B.dreh(hx, hy, [(72.9, 4.2), (72.95, 4.5), (73.2, 4.5), (73.5, 3.6), (73.55, .4)], 'zugs', 28); B.dreh(hx, hy, [(69.1, 3.5), (72.8, 3.5)], 'dark', 16)
    for i in range(4): t = pi / 4 + i * pi / 2; B.stab((hx + 1.5 * math.cos(t), hy + 1.5 * math.sin(t), 73.4), (hx + .15 * math.cos(t), hy + .15 * math.sin(t), 83.5), .08, 'zugs', 6)
    B.stab((hx, hy, 73.4), (hx, hy, 88.6), .11, 'zugs', 8); [B.dreh(hx, hy, [(z, .5), (z + .1, .5)], 'zugs', 10) for z in (77., 80., 83.4)]; B.dreh(hx, hy, [(88.5, .1), (88.65, .22), (88.8, .1)], 'dbr', 8)
    B.dreh(hx, hy, [(0, 3.4), (3.2, 3.4), (3.3, 3.7), (3.6, 3.7), (3.62, 2.1)], 'glh', 20)
