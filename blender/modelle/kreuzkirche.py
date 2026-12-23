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
    B.wand((xW, yS), (xE, yS), 0, zt, D, seite(1)); B.wand((xE, yN), (xW, yN), 0, zt, D, seite(-1)); B.sattel(xW, xE, yN, yS, zt, zf, S, .4); B.giebel((xE, yS), (xE, yN), 0, zt, zf, D, []); B.giebel((xW + .02, yN), (xW + .02, yS), 0, zt, zf, D, [])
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
    B.f([(19.6, yN + .25, 0), (19.6, yN - .1, 0), (19.6, yN - .1, 9.1), (19.6, yN + .25, 9.2)], D); B.f([(19.6, b + .2, 0), (19.6, yN, 0), (19.6, yN, 9.1), (19.6, b + .2, 10.1)], D); B.f([(xE - .1, yN, 9.2), (19.9, yN, 9.2), (19.9, b + .35, 10.2), (xE - .1, b + .35, 10.2)], S)          # Anschluss an den schmaleren Chor
    k = [(12.6, a), (12.6, 10.6), (18.4, 10.6), (18.4, a)]; B.zug(k, 0, 6.2, 'st', lambda i, L: [ges(.8), ges(4.9), ges(6.)] + [x for u in ([L * .27, L * .73] if L > 5 else [L / 2]) for x in fen(u, 1.6, 1.3, 2.9, 'b', 3, 4, 'dark') + bogen(u, 1.5, 1.3, 3., .2)] + [pil(u, .8, 4.9, .4) for u in (.4, L / 2, L - .4)], False); B.f([(*p, 6.2) for p in k], 'rf'); B.balustrade(k, 6.2, 1., 'st', .45, False)
    for x in (12.6, 18.4): B.dreh(x, 10.6, [(7.3, .2), (7.5, .3), (7.9, .32), (8.2, .1), (8.7, .03)], 'st', 8)
    # ---- Turm ----
    x0, x1, y0, y1 = -21.9, -11.9, -4.2, 7.8; m = 5.; cx, cy = -16.9, ym; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]
    zq = 20.6
    def tw(i, L):
        u = L / 2; t = [ges(1.2), ges(11.4), ges(zq - .2)] + [auf(v, z, 1.15 - (k % 2) * .4, .5, 'st') for v in (.58, L - .58) for k, z in enumerate(np.arange(1.4, 20., .72))]
        t += [lam(u, 13.2, 1.9, 5., 'g'), bogen(u, 13.1, 1.9, 5.1, .3, 'g'), bogen(u, 13.1, 1.9, 5.1, .6, 'g')]
        if i == 3: t += [tuer(u, .3, 2., 4.2, 'g', 'holz'), *[bogen(u, .3, 2., 4.2, q, 'g') for q in (.3, .65)], mass(u, 6., 1.7, 4., 2, H)]
        elif i != 1: t += [fen(u, 5., .6, 2.4, 'g', 1, 2), bogen(u, 5., .6, 2.4, .2, 'g')]
        return t
    B.zug(E, 0, zq, D, tw)
    for (px, py), (nx, ny) in zip(E, ((-1, 1), (1, 1), (1, -1), (-1, -1))):
        if nx < 0: B.strebe(px + .6, py, (0, ny), 1.2, [(0, 8., 1.3), (8., 18., .8)], D, H); B.strebe(px, py - ny * .6, (nx, 0), 1.2, [(0, 8., 1.3), (8., 18., .8)], D, H)
    # Achteckgeschoss mit Kupferzwickeln
    O = B.ecke(cx, cy, 5.05, 8); ro = 5.05 / math.cos(pi / 8); zo = 38.2
    def achteck(j, L):
        u = L / 2; q = j % 2 == ACHS; t = [ges(29.6), ges(30.), ges(zo - .3)] + [auf(v, z, .62 - (k % 2) * .2, .5, 'st') for v in (.32, L - .32) for k, z in enumerate(np.arange(zq + .4, 37.4, .72))]
        t += [*lam(u, 22.6, 1.7, 5.4, 'g'), *bogen(u, 22.5, 1.7, 5.5, .28, 'g')] if q else [*lam(u, 24.8, .8, 3.2, 'g'), *bogen(u, 24.7, .8, 3.3, .22, 'g')]
        return t + ([*lam(u, 32., .95, 3.2, 'b'), *bogen(u, 31.9, .95, 3.3, .22), *auf(u, 31.6, 1.6, .25, 'st')] if not q else [])
    P8 = O[::-1]; ACHS = 0 if abs(abs((P8[0][0] + P8[1][0]) / 2 - cx) * abs((P8[0][1] + P8[1][1]) / 2 - cy)) < .5 else 1
    B.zug(P8, zq, zo, D, achteck); B.prisma([(x0 - .12, y0 - .12), (x1 + .12, y0 - .12), (x1 + .12, y1 + .12), (x0 - .12, y1 + .12)], zq - .3, zq + .06, H, K)
    for px, py in E:
        sx, sy = np.sign(px - cx), np.sign(py - cy); a_ = (cx + sx * ro * math.cos(pi / 8), cy + sy * ro * math.sin(pi / 8)); b_ = (cx + sx * ro * math.sin(pi / 8), cy + sy * ro * math.cos(pi / 8)); sp_ = (*((np.array(a_) + b_) / 2), 27.4); p = (px + sx * .15, py + sy * .15, zq)
        for F in ([p, (a_[0], a_[1], zq + .1), sp_], [p, (b_[0], b_[1], zq + .1), sp_]): B.f(F, K); B.f(F[::-1], K)
        B.leiste([p, sp_], .2, .1, K, (sx, sy, 1))
    for n in ((0, 1, 0), (1, 0, 0), (0, -1, 0), (-1, 0, 0)):
        t_ = np.array([-n[1], n[0], 0.]); m_ = np.array([cx, cy, 33.9]) + np.array(n) * 5.12; q = [tuple(m_ + t_ * a * 1.75 + [0, 0, b * 1.75]) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; B.f(q, 'dq'); B.f(q[::-1], 'dq'); B.leiste(q, .22, .1, 'st', n, True); B.uhr(tuple(m_ + np.array(n) * .05), n, 1.5, 'uhrd', True, 'gold')
    B.dreh(cx, cy, [(zo - .1, 5.1), (zo + .15, 5.55), (zo + .5, 5.6), (zo + .55, 5.)], 'st', 8)
    # Haube, offene Laterne, Nadel (Kupfer)
    P = [(38.7, 5.5), (39.2, 5.1), (40.2, 4.7), (41.4, 4.35), (42.2, 3.7), (43., 3.2)]; B.dreh(cx, cy, P, K, 8)
    rip = lambda P: [B.leiste([(cx + r / math.cos(pi / 8) * math.cos(pi / 8 + i * pi / 4), cy + r / math.cos(pi / 8) * math.sin(pi / 8 + i * pi / 4), z) for z, r in P], .16, .11, K, (math.cos(pi / 8 + i * pi / 4), math.sin(pi / 8 + i * pi / 4), .3)) for i in range(8)]; rip(P)
    for i in range(4): w = i * pi / 2 + pi / 4 * 0; n = np.array([math.cos(w), math.sin(w)]); B.gaube((*(np.array([cx, cy]) + n * 4.95), 39.6), n, .9, .8, 1.2, K, K, [lam(.45, 39.75, .5, .7, 'b')])
    B.dreh(cx, cy, [(42.9, 3.2), (43.1, 3.5), (43.4, 3.5), (43.5, 2.8)], K, 8)
    for i in range(8):
        w = pi / 8 + i * pi / 4; v = w + pi / 4; a, b = [np.array([cx + 2.75 * math.cos(q), cy + 2.75 * math.sin(q)]) for q in (w, v)]; B.stab((*a, 43.4), (*a, 47.9), .24, K, 8); B.leiste([(*(a + (b - a) * j / 8), 46.6 + 1.1 * math.sin(pi * j / 8) ** .6) for j in range(9)], .3, .25, K, (math.cos(w + pi / 8), math.sin(w + pi / 8), 0)); [B.leiste([(*a, z), (*b, z)], .1, .1, K) for z in (44.3, 43.8)]
    B.dreh(cx, cy, [(43.4, .9), (47.8, .9)], 'brz', 8); B.f([(*p, 47.6) for p in B.ecke(cx, cy, 2.8)], K)
    P = [(47.7, 2.8), (48., 3.7), (48.4, 3.75), (48.9, 3.3), (50., 2.85), (53., 2.3), (73.2, .12)]; B.dreh(cx, cy, P, K, 8); rip(P[2:])
    for z, r in ((51.6, 2.5), (56.5, 1.95)): [B.gaube((cx + (r + .12) * math.cos(w), cy + (r + .12) * math.sin(w), z), (math.cos(w), math.sin(w)), .5, .55, .8, K, K, [lam(.25, z + .1, .28, .4, 'b')]) for w in (0, pi / 2, pi, 3 * pi / 2)]
    B.dreh(cx, cy, [(73., .1), (73.3, .42), (73.7, .5), (74.1, .4), (74.4, .1)], 'gold'); B.stab((cx, cy, 74.4), (cx, cy, 76.6), .05, 'iron'); B.kasten(cx - .03, cy - .1, 75.5, .06, 1., .45, 'gold')
