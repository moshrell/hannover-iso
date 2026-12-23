# HCC / Stadthalle (1914, Bonatz & Scholer): Kuppelsaal mit Umgang, Gartensaalflügel; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -1.3
def bau(B):
    D, H, K = 'sb', 'st', 'cu'; cx, cy = -33., -35.; n = 48
    # ---- Umgang ----
    R1 = 39.4; O = B.ecke(cx, cy, R1, n)[::-1]
    def u_(i, L):
        m = L / 2; t = [ges(1.2), ges(11.8), ges(12.4), ges(17.8), fen(m, 13.6, 1.25, 2.2, 'o', 2, 3, 'ws'), bogen(m, 13.6, 1.25, 2.2, .01)] if i % 2 == 0 else [ges(1.2), ges(11.8), ges(12.4), ges(17.8)]
        return t + [fen(m, 7.2, 1.7, 3., 'r', 3, 4, 'ws'), (fen(m, 1.5, 1.7, 4., 'r', 3, 5, 'ws') if i % 3 else tuer(m, .3, 2.2, 4.4, 'r', 'ws')), auf(.25, 1.2, .5, 10.6, H)]
    B.zug(O, 0, 18.4, D, u_); B.dreh(cx, cy, [(18.3, R1), (18.6, R1 + .6), (19., R1 + .6), (19.05, R1 - .2)], H, n)
    B.dreh(cx, cy, [(19., R1 - .1), (20.4, 30.2)], 'rf', n)
    # ---- Trommel mit Blendbögen ----
    R2 = 30.2; n2 = 24; O2 = B.ecke(cx, cy, R2, n2)[::-1]; B.zug(O2, 19.6, 30., D, lambda i, L: [ges(20.4), ges(28.6), ges(29.8), auf(.35, 20.4, .7, 8.2, H), auf(L - .35, 20.4, .7, 8.2, H), auf(L / 2, 20.6, L - 2.2, 7., 'sd', 'b'), bogen(L / 2, 20.6, L - 2.2, 7., .25), fen(L / 2, 22., 1.6, 2.4, 'r', 2, 2, 'ws')])
    for i in range(n2): a = pi / n2 + 2 * pi * i / n2; r = R2 / math.cos(pi / n2); p = (cx + r * math.cos(a), cy + r * math.sin(a)); B.leiste([(*p, 20.4), (*p, 28.6)], 1., .35, H, (math.cos(a), math.sin(a), 0))
    B.dreh(cx, cy, [(29.8, R2 + .1), (30.1, R2 + .8), (30.6, R2 + .8), (30.9, R2 + .1)], H, 48)
    P = [(30.8, 30.4), (31.4, 28.6), (31.7, 28.)] + [(31.7 + 14.9 * math.sin(t), 7. + 21. * math.cos(t)) for t in np.linspace(.1, pi / 2 * .93, 13)]; B.dreh(cx, cy, P, K)
    for i in range(56): a = 2 * pi * i / 56; Q = [(cx + q * math.cos(a), cy + q * math.sin(a), z) for z, q in P[2:]]; [B.leiste([p, s], .16, .1, K, (math.cos(a) * .6, math.sin(a) * .6, .8)) for p, s in zip(Q, Q[1:])]
    B.dreh(cx, cy, [(46.2, 7.2), (47.2, 7.3), (47.3, 7.8), (47.6, 7.7), (49.2, .4)], 'blei', 32); B.stab((cx, cy, 49), (cx, cy, 51.5), .08, 'iron')
    # ---- gedrehtes System der Gartenseite ----
    w = -.54; c, s_ = math.cos(w), math.sin(w); o = np.array([-6., 8.4]); q = lambda u, v: (o[0] + u * c - v * s_, o[1] + u * s_ + v * c)
    def hausw(u0, u1, v0, v1, zt, f): E = [q(u0, v1), q(u1, v1), q(u1, v0), q(u0, v0)]; B.zug(E, 0, zt, D, f); return E
    # Verbindungsbauten zur Kuppel
    for u0, u1, z in ((-33., -19., 17.4), (4., 21., 16.6)): hausw(u0, u1, -29., -8., z, lambda i, L: [ges(z - .3), reihe(5, 9.4, 1.4, 2.6, nx=2, r='ws'), reihe(5, 2.4, 1.4, 3.6, nx=2, r='ws')]); B.f([(*q(*p), z) for p in ((u0, -8), (u1, -8), (u1, -29), (u0, -29))], 'rf')
    hausw(-7., 4., -26., -8., 21.8, lambda i, L: [ges(21.5)]); B.f([(*q(*p), 21.8) for p in ((-7, -8), (4, -8), (4, -26), (-7, -26))], 'rf')
    # Gartensaal mit rotem Walmdach, Gauben und geschwungenem Mittelgiebel
    a, b = -33., 33.5; zt = 14.2; zf = 23.
    def fg(i, L):
        t = [ges(1.2), ges(7.4), ges(zt - .3)]
        if L > 30: return t + [x for k in range(17) for x in fen(1.8 + (L - 3.6) * (k + .5) / 17, 8.4, 1.55, 4.4, 'r', 3, 6, 'ws', 'hi' if 5 < k < 11 else None)] + [auf(1.8 + (L - 3.6) * k / 17, 7.6, .45, 6., H) for k in range(18)]
        return t + [reihe(4, 8.4, 1.5, 4., nx=3, nz=5, r='ws'), reihe(4, 2.4, 1.5, 3.4, nx=3, nz=4, r='ws')]
    hausw(a, b, -8.6, 8.6, zt, fg); e = lambda u, v, z: (*q(u, v), z); A, C = e(a + 7.5, 0, zf), e(b - 7.5, 0, zf); W = [e(a - .5, 9.2, zt - .1), e(b + .5, 9.2, zt - .1), e(b + .5, -9.2, zt - .1), e(a - .5, -9.2, zt - .1)]
    for F in ([W[0], W[1], C, A], [W[1], W[2], C], [W[2], W[3], A, C], [W[3], W[0], A]): B.f(F, 'tl')
    for p, r in ((A, C), (W[0], A), (W[3], A), (W[1], C), (W[2], C)): B.leiste([p, r], .36, .12, 'tl')
    nS = np.array([-s_, c]); nO = np.array([c, s_])
    for sg_ in (1, -1):
        for k in range(16):
            u = -26.5 + k * 3.55
            if sg_ > 0 and abs(u) < 5.5: continue
            t = .2; B.gaube(e(u, sg_ * 9.2 * (1 - t), zt + (zf - zt) * t - .35), nS * sg_, 1.5, .95, 1.7, 'ws', 'kb', [fen(.75, zt + (zf - zt) * t - .2, 1.1, .7, 'r', 2, 1, 'ws')], False)
    for sg_, u0 in ((-1, a), (1, b)):
        for k in (-1, 0, 1): t = .22; B.gaube(e(u0 + sg_ * -8. * t, k * 3.6, zt + (zf - zt) * t - .3), nO * sg_, 1.4, .95, 1.6, 'ws', 'kb', None, False)
    Z = [(x, zt + 3.1 * math.cos(x / 6.2 * pi / 2) ** .8 if abs(x) < 6.2 else zt) for x in np.linspace(-6.2, 6.2, 15)]; g0, g1 = q(-6.2, 9.7), q(6.2, 9.7); L = 12.4; ho = zt + 3.2; B.wand(g0, g1, zt - .3, ho, D, [fen(6.2, zt + .5, 2.2, 1.5, 'o', 3, 2, 'ws', 'hi')], [(x + 6.2, ho - z) for x, z in Z[::1]] + [(L, ho - zt + .3), (0, ho - zt + .3)]); [B.leiste([e(p[0], 9.6, p[1]), e(r[0], 9.6, r[1])], .9, .2, H) for p, r in zip(Z, Z[1:])]
    # Terrassenvorbau mit Säulenhalle
    Tq = [(a - 2., 8.6), (a - 2, 17.), (-9, 17.), (-6, 19.6), (6, 19.6), (9, 17.), (b + 3, 17.), (b + 3, 8.6)]; B.zug([q(*p) for p in Tq], 0, 6.6, D, lambda i, L: [ges(6.4), ges(5.6)] + ([x for k in range(max(1, int(L / 2.7))) for x in fen((k + .5) * L / max(1, int(L / 2.7)), .7, 2., 4.4, 'r', 3, 4, 'ws', 'hi')] if L > 2 else []), False); B.f([(*q(*p), 6.6) for p in Tq], 'pave'); B.balustrade([q(*p) for p in Tq[1:-1]], 6.6, 1., H, .5, False)
    for k in range(25): u = a - .6 + (b - a + 2.4) * k / 24; v = 17.35 if abs(u) > 9 else 17.35 + 2.4 * min(1, (9 - abs(u)) / 3); p = q(u, v); B.saeule(*p, .1, 5.7, .24, H)
    # Ostflügel (Restaurant), niedrig mit braunem Dach
    hausw(b, 61., -9., 3.4, 6.4, lambda i, L: [ges(6.1), reihe(int(L / 2.6), 1.4, 1.5, 3.4, nx=3, nz=4, r='ws')]); W2 = [e(b, 3.9, 6.3), e(61.5, 3.9, 6.3), e(61.5, -9.5, 6.3), e(b, -9.5, 6.3)]; A2, C2 = e(b, -2.8, 12.), e(56, -2.8, 12.); [B.f(F, 'hb') for F in ([W2[0], W2[1], C2, A2], [W2[1], W2[2], C2], [W2[2], W2[3], A2, C2])]
    hausw(51., 64.6, -14., 17., 6.2, lambda i, L: [ges(5.9), reihe(int(L / 2.6), 1.4, 1.5, 3.4, nx=3, nz=4, r='ws')]); W3 = [e(50.5, 17.5, 6.1), e(65.1, 17.5, 6.1), e(65.1, -14.5, 6.1), e(50.5, -14.5, 6.1)]; A3, C3 = e(57.8, 11., 12.2), e(57.8, -8., 12.2); [B.f(F, 'hb') for F in ([W3[0], W3[1], A3], [W3[1], W3[2], C3, A3], [W3[2], W3[3], C3], [W3[3], W3[0], A3, C3])]
    for k in range(7): t = .25; B.gaube(e(65.1 - 7.3 * t, -9 + k * 3.7, 6.1 + 6.1 * t - .3), nO, 1.3, .9, 1.4, 'ws', 'kb', None, False)
    # Westlicher Zwischenbau
    hausw(-56., a - 1.5, -4., 20., 10.4, lambda i, L: [ges(10.1), ges(5.2), reihe(int(L / 3), 6., 2., 2.8, nx=2, r='ws'), reihe(int(L / 3), 1., 2., 3.4, nx=2, r='ws')]); B.f([(*q(*p), 10.4) for p in ((-56, 20), (a - 1.5, 20), (a - 1.5, -4), (-56, -4))], 'grf')
