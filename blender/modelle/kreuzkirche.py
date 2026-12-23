# Kreuzkirche (1333), Turmhelm 1652: Grundriss/Höhen LGLN, Gliederung nach Fotos
from modell import *
KIRCHE = 2; BLICK = -.7
def bau(B):
    D, H, S, K = 'hs', 'st', 'tl', 'cu'; ym = 1.8
    # ---- Schiff ----
    yS, yN, zt, zf = 8.4, -5., 10.6, 18.8; xW, xE = -11.9, 12.; FE = [-8.8, -3.2, 2.4, 8.4]; PF = [-6., -.4, 5.2, 11.4]
    def seite(s):
        f = (lambda x: x - xW) if s > 0 else (lambda x: xE - x); t = [ges(1.1), ges(zt - .3)]
        for i, x in enumerate(FE): t += [mass(f(x), 3.2, 1.9, 6., 3, H), bogen(f(x), 3.1, 1.9, 6.1, .3, 'g')] if not (i == 0 and s > 0) else [mass(f(x), 5.6, 1.9, 3.8, 3, H), tuer(f(x), .3, 1.7, 3.6, 'g', 'holz'), bogen(f(x), .3, 1.7, 3.6, .3, 'g'), bogen(f(x), .3, 1.7, 3.6, .6, 'g')]
        return t
    B.wand((xW, yS), (xE, yS), 0, zt, D, seite(1)); B.wand((xE, yN), (xW, yN), 0, zt, D, seite(-1)); B.sattel(xW, xE, yN, yS, zt, zf, S, .4); B.giebel((xE, yS), (xE, yN), 0, zt, zf, D, [])
    for x in PF:
        for y, s in ((yS, 1), (yN, -1)):
            if x < 3 or s > 0: B.strebe(x, y, (0, s), .95, [(0, 4.2, 1.35), (4.2, 8.6, .9)], D, H)
    # ---- Chor ----
    a, b = 6.9, -3.2; zc, zk = 10.4, 17.2; ch = [(xE, a), (19.4, a), (23.2, 4.), (23.2, -.3), (19.4, b), (xE, b)]
    B.zug(ch, 0, zc, D, lambda i, L: [ges(1.1), ges(zc - .3)] + ([x for u in ((2.2, 5.4) if L > 6 else (L / 2,)) for x in mass(u, 3.2, 1.5, 6.2, 2, H, 'hi') + bogen(u, 3.1, 1.5, 6.3, .25, 'g')]), False)
    sp = (19.2, ym, zk); c = np.array([17., ym]); Q = [(*(np.array(p) + (np.array(p) - c) / math.dist(p, c) * .5), zc - .3) for p in ch]; Q[0] = (xE, a + .4, zc - .3); Q[-1] = (xE, b - .4, zc - .3)
    B.f([Q[0], Q[1], sp, (xE, ym, zk)], S); B.f([Q[4], Q[5], (xE, ym, zk), sp], S); [B.f([Q[i], Q[i + 1], sp], S) for i in (1, 2, 3)]; B.leiste([(xE, ym, zk), sp], .36, .12, S); [B.leiste([Q[i], sp], .3, .1, S, (1, 0, 1)) for i in (1, 2, 3, 4)]
    for p in ch[1:-1]: B.strebe(*p, np.array(p) - c, .85, [(0, 4.2, 1.2), (4.2, 8.4, .8)], D, H)
    # Sakristei Nord, Duve-Kapelle Süd (Barock)
    B.zug([(19.6, yN + .2), (19.6, -10.2), (5.2, -10.2), (5.2, yN + .2)], 0, 5.4, D, lambda i, L: [ges(.8), ges(5.2), reihe(max(1, int(L / 3.2)), 1.8, 1.2, 2.2, 's', .8, nx=2, nz=3, r='ws')], False); B.f([(4.9, -10.6, 5.3), (4.9, yN, 9.2), (19.9, yN, 9.2), (19.9, -10.6, 5.3)][::-1], S); B.f([(5.2, -10.2, 5.4), (5.2, yN, 5.4), (5.2, yN, 9.1)], D); B.f([(19.6, yN, 5.4), (19.6, -10.2, 5.4), (19.6, yN, 9.1)], D)
    k = [(12.6, a), (12.6, 10.6), (18.4, 10.6), (18.4, a)]; B.zug(k, 0, 6.2, 'st', lambda i, L: [ges(.8), ges(4.9), ges(6.)] + [x for u in ([L * .27, L * .73] if L > 5 else [L / 2]) for x in fen(u, 1.6, 1.3, 2.9, 'b', 3, 4, 'dark') + bogen(u, 1.5, 1.3, 3., .2)] + [pil(u, .8, 4.9, .4) for u in (.4, L / 2, L - .4)], False); B.f([(*p, 6.2) for p in k], 'rf'); B.balustrade(k, 6.2, 1., 'st', .45, False)
    for x in (12.6, 18.4): B.dreh(x, 10.6, [(7.3, .2), (7.5, .3), (7.9, .32), (8.2, .1), (8.7, .03)], 'st', 8)
    # ---- Turm ----
    x0, x1, y0, y1 = -21.9, -11.9, -4.2, 7.8; m = 5.; cx, cy = -16.9, ym; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]
    def tw(i, L):
        u = L / 2; t = [ges(1.2), ges(11.), ges(20.4), ges(35.3)] + [auf(v, z, 1.15 - (k % 2) * .4, .5, 'st') for v in (.58, L - .58) for k, z in enumerate(np.arange(1.4, 34.6, .72))]
        for d in (-1.25, 1.25): t += [lam(u + d, 28.8, 1.25, 4.4, 'g'), bogen(u + d, 28.7, 1.25, 4.5, .25, 'g')]
        t += [fen(u, 22.6, .6, 2.2, 'g', 1, 2), fen(u, 14., .6, 2.2, 'g', 1, 2)]
        if i == 3: t += [tuer(u, .3, 2., 4.2, 'g', 'holz'), *[bogen(u, .3, 2., 4.2, q, 'g') for q in (.3, .65)], mass(u, 6., 1.7, 4., 2, H)]
        return t
    B.zug(E, 0, 35.6, D, tw)
    for (px, py), (nx, ny) in zip(E, ((-1, 1), (1, 1), (1, -1), (-1, -1))):
        if nx < 0: B.strebe(px + .6, py, (0, ny), 1.2, [(0, 8., 1.3), (8., 18., .8)], D, H); B.strebe(px, py - ny * .6, (nx, 0), 1.2, [(0, 8., 1.3), (8., 18., .8)], D, H)
    # Helm (Kupfer): Schweifhaube, Achtecklaterne, Nadel
    ex, ey = (x1 - x0) / 2, (y1 - y0) / 2; R = lambda e, z: [(cx - ex * e, cy + ey * e, z), (cx + ex * e, cy + ey * e, z), (cx + ex * e, cy - ey * e, z), (cx - ex * e, cy - ey * e, z)]
    B.prisma([p[:2] for p in R(1.06, 0)], 35.6, 36., 'st'); P = [(1.1, 36.), (1.04, 36.6), (.9, 37.6), (.8, 39.), (.735, 41.)]; o = B.ecke(cx, cy, 3.6)
    for (e, z), (g, w) in zip(P, P[1:]):
        A, C = R(e, z), R(g, w); [B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], K) for i in range(4)]; [B.leiste([A[i], C[i]], .22, .12, K, (A[i][0] - cx, A[i][1] - cy, 3.)) for i in range(4)]
    A = R(.735, 41.); W = lambda r, z: [(*p, z) for p in B.ecke(cx, cy, r)[::-1]]; V = W(3.5, 43.6); f = [min(range(8), key=lambda j: math.dist(V[j][:2], A[i][:2]) + (0 if True else 0)) for i in range(4)]
    B.dreh(cx, cy, [(40.4, 4.6), (42., 3.7), (43.6, 3.3)], K, 8); B.f([p for p in A], K)
    for i in range(4):          # Uhrengauben
        n = [(0, 1), (1, 0), (0, -1), (-1, 0)][i]; d = (ey if n[1] else ex) * .93; q = np.array([cx, cy]) + np.array(n) * d; t_ = np.array([-n[1], n[0]]); B.wand(q + t_ * 1.6, q - t_ * 1.6, 36.4, 40.6, K, [], [(1.6, 0), (2.6, .5), (3.2, 1.5), (3.2, 4.2), (0, 4.2), (0, 1.5), (.6, .5)]); B.uhr((*(q + np.array(n) * .05), 38.5), (*n, 0), 1.15, 'uhrd', True, 'gold'); ho = [(-1.75, 39.1), (-1.15, 40.2), (0, 40.75), (1.15, 40.2), (1.75, 39.1)]; [B.f([(*(q + np.array(n) * .3 + t_ * u), z), (*(q + np.array(n) * .3 + t_ * v), w), (*(q - np.array(n) * 2.6 + t_ * v), w), (*(q - np.array(n) * 2.6 + t_ * u), z)], K) for (u, z), (v, w) in zip(ho, ho[1:])]
        for k in (-1, 1): B.f([(*(q + t_ * 1.6 * k), 36.4), (*(q + t_ * 1.6 * k - np.array(n) * 2.6), 36.4), (*(q + t_ * 1.6 * k - np.array(n) * 2.6), 39.1), (*(q + t_ * 1.6 * k), 39.1)][::k], K)
    B.dreh(cx, cy, [(43.4, 3.3), (43.7, 3.8), (44., 3.8), (44.1, 3.1)], K, 8); B.zug(B.ecke(cx, cy, 2.75)[::-1], 44., 49.4, K, lambda i, L: [lam(L / 2, 44.8, 1.25, 3.7, 'b'), bogen(L / 2, 44.7, 1.25, 3.8, .16), auf(.14, 44, .28, 5.4, K), auf(L - .14, 44, .28, 5.4, K)]); B.dreh(cx, cy, [(49.3, 2.8), (49.6, 3.5), (50., 3.5), (50.6, 3.), (51.5, 2.7), (52.3, 1.9), (53.2, 1.35), (55., 1.05), (62.8, .12)], K, 8)
    for i in range(8): w = pi / 8 + i * pi / 4; f_ = 1 / math.cos(pi / 8); B.leiste([(cx + r * f_ * math.cos(w), cy + r * f_ * math.sin(w), z) for z, r in ((50., 3.5), (50.6, 3.), (51.5, 2.7), (52.3, 1.9), (53.2, 1.35), (55., 1.05), (62.8, .12))], .14, .1, K, (math.cos(w), math.sin(w), .3))
    B.dreh(cx, cy, [(62.6, .1), (62.9, .42), (63.3, .5), (63.7, .4), (64., .1)], 'gold'); B.stab((cx, cy, 64), (cx, cy, 66.), .05, 'iron'); B.kasten(cx - .03, cy - .1, 65., .06, 1., .45, 'gold')
