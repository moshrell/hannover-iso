# Landesmuseum (Stier, 1897–1902): Neurenaissance, vier Flügel um einen Hof; Grundriss/Höhen LGLN, Gliederung nach Luftaufnahmen
from modell import *
BLICK = -1.0
def bau(B):
    D, H, S, K, R = 'sg', 'st', 'sl', 'cu', 'gru'
    zt = 17.8
    def att(pts, z, ab=5.2, zu=False, v=True):      # Attika mit Balustrade und Vasen
        B.leiste([(*p, z - .5) for p in pts], .5, .3, H, None, zu); q = pts + (pts[:1] if zu else [])
        for a, b in zip(q, q[1:]):
            L = math.dist(a, b); u = (np.array(b) - a) / L; m = np.array([-u[1], u[0]]); B.leiste([(*a, z - .25), (*b, z - .25)], .5, .7, H, (*m, 0)); B.leiste([(*a, z - .75), (*b, z - .75)], .3, .4, H, (*m, 0)); n = max(1, round(L / ab)); B.balustrade([a, b], z, 1.05, H, .5, False)
            for i in range(n + 1): p = np.array(a) + u * L * i / n; B.kasten(p[0] - .35, p[1] - .35, z, .7, .7, 1.25, H); B.dreh(p[0], p[1], [(z + 1.25, .3), (z + 1.5, .14), (z + 1.8, .32), (z + 2.2, .34), (z + 2.6, .12), (z + 2.9, .05)], H, 8) if v else 0
    def front(n, rand=1.2, gross=False, z1=17.6, stuck=True):
        def f(L):
            e = (L - 2 * rand) / n; t = [ges(.9)] + fugen((1.8, 2.7, 3.6), L, [(rand + e * (i + .5), min(2.2, e * .52) * .8 + .55) for i in range(n)]) + [ges(5.5), ges(6.1), ges(12.7), ges(z1 - 1.2)]
            for i in range(n):
                u = rand + e * (i + .5); w = min(2.2, e * .52); t += fen(u, 1.6, w * .8, 2.6, 's', 3, 3, R) + bogen(u, 1.6, w * .8, 2.6, .25, 's') + [*fen(u, 6.9, w, 3.4, 'r', 3, 3, R), *fen(u, 10.4, w, w / 2, 'b', 4, 1, R), *bogen(u, 6.9, w, 3.5 + w / 2, .25), *auf(u, 10.35 + w / 2 + .1, .4, .8, H), *fen(u, 13.5, w * .82, 1.9, 'r', 3, 2, R)]
                if stuck: t += pil(u - e / 2, 6.1, 12.6, .55, H) + auf(u - e / 2, 13., .6, 3.2, H) + (pil(u + e / 2, 6.1, 12.6, .55, H) + auf(u + e / 2, 13., .6, 3.2, H) if i == n - 1 else [])
            return t
        return f
    X0, X1, Y0, Y1 = -41.6, 40.6, -30.8, 31.4; hx0, hx1, hy0, hy1 = -23.4, 22., -13.4, 13.4
    # Außenwände der Flügel (zurückliegend zwischen den Pavillons)
    d = 1.2; F = [((-32., Y1 - d), (-11.2, Y1 - d), 5), ((9.8, Y1 - d), (31.6, Y1 - d), 5), ((X1 - d, 13.), (X1 - d, -13.4), 6), ((31.6, Y0 + d), (8.6, Y0 + d), 5), ((-8.8, Y0 + d), (-32., Y0 + d), 5), ((X0 + d, -13.4), (X0 + d, 13.), 6)]
    for a, b, n in F: B.wand(a, b, 0, zt, D, [front(n)]); att([a, b], zt)
    # Hofwände
    hof = [((hx0, hy1), (hx0, hy0), 6), ((hx0, hy0), (hx1, hy0), 8), ((hx1, hy0), (hx1, hy1), 6), ((hx1, hy1), (hx0, hy1), 8)]
    for a, b, n in hof: B.wand(a, b, 0, zt, 'pls', [front(n, stuck=False)]); B.leiste([(*a, zt), (*b, zt)], .5, .3, H)
    G = sg.box(X0 + d, Y0 + d, X1 - d, Y1 - d).difference(sg.box(hx0, hy0, hx1, hy1)); [B.f([(*V[i], zt) for i in t], 'ter') for V, T, _ in felder(G) for t in T]; B.f([(hx0, hy0, .1), (hx1, hy0, .1), (hx1, hy1, .1), (hx0, hy1, .1)], 'pave')
    # Oberlichtdächer: weiß gestrichene Glassättel
    def ober(x0, x1, y0, y1, laengs):
        z0, z1, z2 = zt, 19., 21.2; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; B.zug(E, z0, z1, 'pls'); m = (y0 + y1) / 2 if laengs else (x0 + x1) / 2; A, C = ((x0, m, z2), (x1, m, z2)) if laengs else ((m, y0, z2), (m, y1, z2)); X = lambda a, b, z: (a, b, z) if laengs else (b, a, z); a0, a1, b0, b1 = (x0, x1, y0, y1) if laengs else (y0, y1, x0, x1)
        for s, b in ((1, b1 + .3), (-1, b0 - .3)):
            B.f([X(a0, b, z1), X(a1, b, z1), X(a1, m, z2), X(a0, m, z2)], 'mil', .5); n = int((a1 - a0) / 1.5); [B.leiste([X(a0 + (a1 - a0) * i / n, b, z1 + .02), X(a0 + (a1 - a0) * i / n, m, z2 + .02)], .1, .07, 'zugd', X(0, s * .4, 1)) for i in range(n + 1)]
        for a in (a0, a1): B.f([X(a, b0 - .3, z1), X(a, b1 + .3, z1), X(a, m, z2)], 'pls'); B.f([X(a, b0 - .3, z1), X(a, m, z2), X(a, b1 + .3, z1)], 'pls')
        B.leiste([A, C], .4, .15, 'blei')
    ober(-32., -11.4, 20.2, 28.8, True); ober(10., 31.6, 20.2, 28.8, True); ober(-32., -8.8, -23., -14., True); ober(8.6, 31.6, -23., -14., True); ober(-33., -24., -13.4, 13.4, False); ober(22.6, 31., -13.4, 13.4, False)
    # ---- Eckpavillons ----
    zp = 20.6
    for x0, x1 in ((X0, -31.8), (31.4, X1)):
        for y0, y1 in ((12.8, Y1), (Y0, -13.2)):
            E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; B.zug(E, 0, zp, D, lambda i, L: [*front(2 if L < 12 else 4, 1.3, True, 17.6)(L), ges(zp - .3), *[auf(v, 0, .9, zp - .4, H) for v in (.45, L - .45)], *fen(L / 2, 17.4, 1.3, 1.9, 'o', 3, 2, R)])
            B.zug([(x0 - .3, y1 + .3), (x1 + .3, y1 + .3), (x1 + .3, y0 - .3), (x0 - .3, y0 - .3)], zp - .6, zp, H); B.prisma([(x0 - .7, y1 + .7), (x1 + .7, y1 + .7), (x1 + .7, y0 - .7), (x0 - .7, y0 - .7)], zp, zp + .4, H)
            zz = zp + .4; r = [(cx, y1 - 3.6, 24.6), (cx, y0 + 3.6, 24.6)]; Q = [(*p, zz) for p in E]; B.f([Q[0], Q[1], r[0]], S); B.f([Q[1], Q[2], r[1], r[0]], S); B.f([Q[2], Q[3], r[1]], S); B.f([Q[3], Q[0], r[0], r[1]], S); B.leiste(r, .5, .2, K); [B.leiste([Q[i], r[0] if i < 2 else r[1]], .3, .12, K, (Q[i][0] - cx, Q[i][1] - cy, 6)) for i in range(4)]
            for (nx, ny), (px, py) in (((1, 0), (x1, cy)), ((-1, 0), (x0, cy)), ((0, 1), (cx, y1)), ((0, -1), (cx, y0))):       # Segmentgiebel mit Kupferkalotte
                n = np.array([nx, ny, 0.]); t = np.array([-ny, nx, 0.]); c = np.array([px, py, zz]); q = [(2.2 * math.cos(w), 2. * math.sin(w)) for w in np.linspace(0, pi, 13)]
                B.platte(c + n * .1, -t if np.cross(-t, [0, 0, 1.]) @ n > 0 else t, (0, 0, 1), sg.Polygon([(-2.2, 0)] + q[::-1]), D); B.leiste([tuple(c + n * .1 + t * a + [0, 0, b]) for a, b in q], .4, .35, H, tuple(n)); q2 = [(1.7 * math.cos(w), 1.5 * math.sin(w)) for w in np.linspace(0, pi, 11)]
                for i in range(12): a, b = q[i], q[i + 1]; B.f([tuple(c + t * a[0] + [0, 0, a[1]]), tuple(c + t * b[0] + [0, 0, b[1]]), tuple(c - n * 2.6 + [0, 0, 1.])], K); B.f([tuple(c + t * b[0] + [0, 0, b[1]]), tuple(c + t * a[0] + [0, 0, a[1]]), tuple(c - n * 2.6 + [0, 0, 1.])], K)
                B.dreh(px, py, [(zz + 2., .3), (zz + 2.3, .16), (zz + 2.7, .3), (zz + 3.1, .05)], H, 8)
            for p in E: B.kasten(p[0] - .5, p[1] - .5, zz, 1., 1., 1.2, H); B.dreh(*p, [(zz + 1.2, .4), (zz + 1.5, .2), (zz + 2., .45), (zz + 2.5, .35), (zz + 3.2, .06)], H, 8)
    # ---- Mittelpavillon Süd (Eingang) ----
    x0, x1, y0, y1 = -11.2, 9.8, 13., 33.6; zm = 25.4; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    def mit(i, L):
        m = L / 2; t = (fugen((1.8, 2.7, 3.6, 4.4), L, [(m - 6.4, 2.6), (m, 4.8), (m + 6.4, 2.6)]) if i == 0 else []) + [ges(.9), ges(5.5), ges(6.1), ges(17.), ges(20.4), ges(zm - .4)]
        if i == 0:
            for k in (-6.4, 0, 6.4): t += [*(fen(m + k, 1.4, 2., 3., 's', 3, 3, R) if k else tuer(m, .3, 3., 4.6, 'b', 'holz') + bogen(m, .3, 3., 4.6, .3) + bogen(m, .3, 3., 4.6, .7)), *fen(m + k, 7., 2.9, 6., 'r', 4, 5, R, 'hi'), *fen(m + k, 13.2, 2.9, 1.45, 'b', 4, 1, R, 'hi'), *bogen(m + k, 7., 2.9, 7.7, .35), *auf(m + k, 14.6, .55, 1.1, H)]
            t += [q for u in (.9, 2.3, m - 3.9, m - 2.6, m + 2.6, m + 3.9, L - 2.3, L - .9) for q in auf(u, 6.2, .8, 10.7, H)] + auf(m, 17.6, L - 1.6, 2.5, 'dh') + [q for k in range(18) for q in auf(1.4 + (L - 2.8) * (k + .5) / 18, 17.8, .5, 1.9, H)]
        else: t += front(3 if L < 21 else 4, 1.4)(L) if i != 2 else []
        return t + [q for k in range(int(L / 2.6)) for q in fen(1.3 + (L - 2.6) * (k + .5) / int(L / 2.6), 21.4, 1.2, 1.9, 'r', 2, 2, R)]
    B.zug(E, 0, zm, D, mit)
    for u in (.9, 2.3, 10.5 - 3.9, 10.5 - 2.6, 10.5 + 2.6, 10.5 + 3.9, 21 - 2.3, 21 - .9): B.saeule(x0 + u, y1 + .5, 6.1, 17., .5, H); B.kasten(x0 + u - .7, y1, 0, 1.4, 1.2, 6.1, D)
    B.kasten(x0 - .2, y1, 17., x1 - x0 + .4, 1.4, .7, H); B.prisma([(x0 - .9, y1 + .9), (x1 + .9, y1 + .9), (x1 + .9, y0 - .5), (x0 - .9, y0 - .5)], zm, zm + .5, H); att([(x0, y1 + .3), (x1, y1 + .3), (x1, y0), (x0, y0)], zm + .5, 5., True, False)
    for px, py in E: B.kasten(px - 1.1, py - 1.1, zm + .4, 2.2, 2.2, 2.2, D); B.dreh(px, py, [(zm + 2.6, 1.3), (zm + 2.9, 1.3), (zm + 3., 1.), (zm + 3.5, .9), (zm + 4., .5), (zm + 4.3, .2), (zm + 5.2, .05)], H, 8)
    Q = [(x0 + .8, y1 - .8), (x1 - .8, y1 - .8), (x1 - .8, y0 + .8), (x0 + .8, y0 + .8)]; B.pyramide(Q, zm + .5, (cx, cy, 31.), S, 0); B.dreh(cx, cy, [(30.6, .5), (31.2, .4), (31.6, .1)], K, 8)
    B.prisma([(cx - 6, y1), (cx + 6, y1), (cx + 6, y1 + 3.6), (cx - 6, y1 + 3.6)], 0, .3, 'st'); [B.kasten(cx - 5 + .3 * i, y1, .0 + .15 * i, 10 - .6 * i, 3.4 - .5 * i, .3, 'st') for i in range(4)]
    # Rotunde zum Hof
    A = [(cx + 8.8 * math.cos(w), y0 - 8.6 * math.sin(w)) for w in np.linspace(0, pi, 12)]; B.zug(A, 0, 20.6, 'pls', lambda i, L: [ges(9.4), ges(16.6), ges(20.2), *fen(L / 2, 10.6, 1.6, 4.8, 'r', 3, 5, R, 'hi'), *auf(.15, 9.6, .4, 7., H), *auf(L - .15, 9.6, .4, 7., H)], False); O = [(cx + 9.4 * math.cos(w), y0 - 9.2 * math.sin(w), 20.6) for w in np.linspace(0, pi, 12)]; [B.f([O[i], O[i + 1], (cx, y0, 22.6)], 'blei') for i in range(11)]; B.leiste(O, .5, .3, H)
    A = [(cx + 11. * math.cos(w), y0 - 10.8 * math.sin(w)) for w in np.linspace(0, pi, 14)]; B.zug(A, 0, 5.6, 'dark', lambda i, L: fen(L / 2, .3, L - .15, 5., 'r', 2, 3, 'ws', 'hi'), False); I = [(cx + 8.8 * math.cos(w), y0 - 8.6 * math.sin(w), 8.6) for w in np.linspace(0, pi, 14)]; [B.f([(*A[i], 5.6), (*A[i + 1], 5.6), I[i + 1], I[i]], 'glh') for i in range(13)]; [B.leiste([(*A[i], 5.62), I[i]], .1, .1, 'ws') for i in range(14)]; B.leiste([(*p, 5.6) for p in A], .16, .12, 'ws')
    # ---- Mittelpavillon Nord ----
    x0, x1, y0, y1 = -8.8, 8.6, -33., -13.4; zn = 19.4; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    B.zug(E, 0, zn, D, lambda i, L: [*(front(3, 1.6)(L) if L < 19 else front(4, 1.4)(L)), ges(zn - .3), *[q for u in ([1., 2.2, L - 1., L - 2.2]) for q in auf(u, 6.2, .75, 10.9, H)]]); att([(x1, y0), (x0, y0)], zn, 4.4); B.zug(E, zn, zn + .5, H)
    q0 = [(*p, zn + .3) for p in E]; g = 4.; q1 = [(x0 + g, y1 - g, 23.), (x1 - g, y1 - g, 23.), (x1 - g, y0 + g, 23.), (x0 + g, y0 + g, 23.)]; [B.f([q0[i], q0[(i + 1) % 4], q1[(i + 1) % 4], q1[i]], S) for i in range(4)]; [B.f([q1[i], q1[(i + 1) % 4], (cx, cy, 25.4)], 'mil', .5) for i in range(4)]; [B.leiste([q0[i], q1[i], (cx, cy, 25.4)], .25, .12, 'blei', (q0[i][0] - cx, q0[i][1] - cy, 12)) for i in range(4)]
    # Hofanbau Ost
    B.kasten(13.6, -11., 0, 8.2, 20., 4.6, 'be', 'rf')
