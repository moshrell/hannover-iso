# Nazarethkirche (Südstadt, 1907): neuromanisch, dunkler Bruchstein; Grundriss und Höhen aus Luftbild/Höhenmodell (LGLN), Gliederung nach Fotos (Wikimedia Commons)
from modell import *
KIRCHE = 1; BLICK = 2.3
def bau(B):
    D, H = 'dq', 'dh'; W0, X1 = -23.3, 11.8; YS, YN = 6.7, -12.; zf = 24.; st = 1.12; zS = zf - YS * st; zN = zf + YN * st
    bog = lambda u, z, w, h, k=.3: lin([(u - w / 2 - k, z), (u - w / 2 - k, z + h - w / 2)] + [(u + (w / 2 + k) * math.cos(t), z + h - w / 2 + (w / 2 + k) * math.sin(t)) for t in np.linspace(pi, 0, 9)] + [(u + w / 2 + k, z + h - w / 2), (u + w / 2 + k, z)])
    def fries(z, u0, u1, n): w = (u1 - u0) / n; return [q for i in range(n) for q in lin([(u0 + w * (i + .5) + w / 2 * math.cos(t), z + w / 2 * math.sin(t)) for t in np.linspace(pi, 0, 6)])]
    def felder_(z, u0, u1, n): w = (u1 - u0) / n; return [q for i in range(n) for q in auf(u0 + w * (i + .5), z, w * .72, .75, 'rk')]
    def drei(u, z, h=5.2):         # Drillingsfenster unter Blendbogen
        return [fen(u - 1.35, z, .95, h - 1., 'b', 2, 6), fen(u, z, 1.05, h, 'b', 2, 7), fen(u + 1.35, z, .95, h - 1., 'b', 2, 6)] + [bog(u, z - .3, 4.2, h + 1.)]
    # ---- Schiff ----
    B.wand((-13.8, YS), (X1, YS), 0, zS, D, [ges(1.1), ges(4.6), ges(zS - .3), fries(zS - 1.2, .4, 25.2, 26)] + [t for i in range(5) for t in drei(2.75 + i * 5.05, 5.6)] + [fen(2.75 + i * 5.05, 1.9, 1., 1.6, 'b') for i in range(3)])
    for i in range(6): B.strebe(-13.6 + i * 5.05 + (.2 if i == 0 else 0), YS, (0, 1), 1., [(0, 4.6, 1.1), (4.6, 12.6, .7)], D, H)
    B.f([(W0 - .2, YS + .45, zS - .5), (X1 + .2, YS + .45, zS - .5), (X1 + .2, 0, zf), (W0 - .2, 0, zf)], 'tl'); B.f([(X1 + .2, YN - .4, zN - .45), (-15.2, YN - .4, zN - .45), (-15.2, 0, zf), (X1 + .2, 0, zf)], 'tl'); B.f([(-15.2, -4.8, zf - 4.8 * st), (W0 - .2, -4.8, zf - 4.8 * st), (W0 - .2, 0, zf), (-15.2, 0, zf)], 'tl')
    B.leiste([(W0, 0, zf), (X1 + .2, 0, zf)], .4, .13, 'tl'); B.leiste([(-13.8, YS + .5, zS - .55), (X1 + .2, YS + .5, zS - .55)], .17, .16, 'blei', (0, 1, 0))
    # Ostgiebel des Schiffs
    B.wand((X1, YS), (X1, YN), 0, zf, D, [ges(1.1), ges(12.)], [(0, zf - zS), (YS, 0), (YS - YN, zf - zN), (YS - YN, zf), (0, zf)])
    B.leiste([(X1 + .05, YS + .5, zS - .3), (X1 + .05, 0, zf + .25), (X1 + .05, YN - .4, zN - .2)], .5, .3, H, (1, 0, 0))
    # ---- Nordseite: zwei Quergiebel, dazwischen das Schleppdach ----
    for xm in (-9.35, .75):
        b, zt, zg = 4.75, 13.4, 22.; L = 2 * b; u = b
        B.giebel((xm + b, YN - .1), (xm - b, YN - .1), 0, zt, zg, D, [ges(1.1), ges(4.6), ges(zt - .1), *drei(u - 2.05, 5.7, 5.4), *drei(u + 2.05, 5.7, 5.4)][:3] + [t for v in (u - 2.1, u + 2.1) for t in (fen(v - .72, 5.8, .85, 4.6, 'b', 2, 6), fen(v + .72, 5.8, .85, 4.6, 'b', 2, 6), fen(v, 10.9, .8, .8, 'o', 1, 1), bog(v, 5.5, 2.7, 6.6))] + [fen(v, 1.9, .9, 1.5, 'b') for v in (u - 2.1, u + 2.1)] + [fen(u + k * .95, 15.2, .6, 1.9 + (.5 if k == 0 else 0), 'b', 1, 3) for k in (-1, 0, 1)] + [lam(u, 19., .6, 1.2)])
        yk = -(zf - zg) / st
        for s in (1, -1): B.f([(xm + s * (b + .4), YN - .5, zt - .7), (xm + s * (b + .4), -9.6, zt - .7), (xm, yk, zg), (xm, YN - .5, zg)], 'tl'); B.wand(*[((xm + s * b, YN), (xm + s * b, -9)), ((xm + s * b, -9), (xm + s * b, YN))][s > 0], 0, zt, D)
        B.leiste([(xm, YN - .5, zg), (xm, yk, zg)], .4, .13, 'tl'); B.leiste([(xm - b - .4, YN - .15, zt - .5), (xm, YN - .15, zg + .2), (xm + b + .4, YN - .15, zt - .5)], .55, .4, 'cu', (0, -1, 0))
        for x in (xm - b, xm, xm + b): B.strebe(x, YN - .1, (0, -1), 1., [(0, 4.6, 1.2), (4.6, 11., .75)], D, H)
    B.wand((X1, YN), (5.4, YN), 0, zN, D, [ges(1.1), ges(4.6), ges(zN - .3), fen(3.2, 5.2, 1., 3., 'b')])
    # ---- Westfront ----
    a, b_ = (W0 - .15, -5.), (W0 - .15, YS + .1); L = 11.8; mi = 5. / L; zt = zS + .3; mu = 5.
    B.wand(a, b_, 0, zf, D, [ges(1.1), ges(15.3), auf(.55, 0, 1.1, 15.2, H), auf(L - .55, 0, 1.1, 15.2, H), auf(3., 7.6, .45, 5.4, H), auf(8.4, 7.6, .45, 5.4, H), felder_(13.4, 1.4, 10.4, 9), fen(5.7, 9.2, 2.7, 2.7, 'o', 3, 3, H, 'hi'), [fen(5.7 + k * .85, 16., .6, 1.8, 'b', 1, 3) for k in (-1.5, -.5, .5, 1.5)][0], fen(5.3, 16., .6, 1.8, 'b', 1, 3), fen(6.1, 16., .6, 1.8, 'b', 1, 3), fen(7., 16., .6, 1.8, 'b', 1, 3), fries(18.2, 2.2, 8.4, 8), lam(5., 20.2, .6, 1.3), fen(2.1, 2.2, .95, 2.2, 'b'), fen(9.6, 2.2, .95, 2.2, 'b')],
           [(0, 5 * st), (mu, 0), (L, 6.8 * st), (L, zf), (0, zf)])
    B.f([(W0 - .15, YS + .1, 0), (W0 + .2, YS + .1, 0), (W0 + .2, YS + .1, zS), (W0 - .15, YS + .1, zS)], D); B.f([(W0 + .3, -5., 0), (W0 - .15, -5., 0), (W0 - .15, -5., zf - 5 * st), (W0 + .3, -5., zf - 5 * st)], D); B.f([(-14., YN, 0), (-15.3, YN, 0), (-15.3, YN, zN), (-14., YN, zN)], D)
    B.leiste([(W0 - .2, -5.2, zf - 5.2 * st + .1), (W0 - .2, 0, zf + .3), (W0 - .2, YS + .5, zf - 7.2 * 1.12)], .6, .45, H, (-1, 0, 0))
    # Portal mit Giebel
    p0, p1 = -1.2, 2.6; zp = 4.6; xw = W0 - 1.; B.giebel((xw, p0), (xw, p1), 0, zp, zp + 2.6, H, [tuer(1.9, .3, 1.8, 3.4, 'b', 'uhrg'), bog(1.9, .3, 1.8, 3.5, .35), bog(1.9, .3, 1.8, 3.5, .75)]); B.f([(xw, p0, 0), (W0, p0, 0), (W0, p0, zp), (xw, p0, zp)], D); B.f([(W0, p1, 0), (xw, p1, 0), (xw, p1, zp), (W0, p1, zp)], D)
    for y in (p0 - .2, p1 + .2): B.f([(xw - .15, y, zp - .15), (W0, y, zp - .15), (W0, (p0 + p1) / 2, zp + 2.75), (xw - .15, (p0 + p1) / 2, zp + 2.75)], 'blei')
    # südlicher Querbau (Emporentreppe) mit Giebel
    x0, x1, ys = W0, -13.8, 9.9; xm = (x0 + x1) / 2; ze = 16.8; zq = 23.5
    B.wand((x0, YS), (x0, ys), 0, ze, D, [ges(1.1), ges(15.3), fen(1.6, 2.2, .9, 2., 'b'), fen(1.6, 11.6, .7, 1.7, 'b')]); B.wand((x1, ys), (x1, YS), 0, ze, D, [ges(1.1), fen(1.6, 6, .9, 3., 'b')])
    B.giebel((x0, ys), (x1, ys), 0, ze, zq, D, [ges(1.1), ges(ze - .1), auf(.5, 0, 1., ze - .5, H), auf(9., 0, 1., ze - .5, H), fries(ze - 1.3, 1.2, 8.3, 7), fen(2.8, 7, .9, 3.4, 'b', 2, 4), fen(4.75, 7, .9, 3.9, 'b', 2, 5), fen(6.7, 7, .9, 3.4, 'b', 2, 4), fen(2.8, 2, .9, 1.8, 'b'), fen(6.7, 2, .9, 1.8, 'b'), fen(4., 18., .6, 1.7, 'b', 1, 3), fen(5.5, 18., .6, 1.7, 'b', 1, 3)])
    for s, x in ((-1, x0 - .3), (1, x1 + .4)): B.f([(x, ys + .4, ze - .4), (x, 4.8, ze - .4), (xm, .4, zq), (xm, ys + .4, zq)], 'tl')
    B.leiste([(xm, ys + .4, zq), (xm, .4, zq)], .4, .13, 'tl'); B.leiste([(x0 - .3, ys + .1, ze - .2), (xm, ys + .1, zq + .25), (x1 + .4, ys + .1, ze - .2)], .55, .4, H, (0, 1, 0))
    # ---- Turm ----
    tx, ty, h = -19.1, -9., 4.15; E = [(tx - h, ty + h), (tx + h, ty + h), (tx + h, ty - h), (tx - h, ty - h)]
    def seite(i, L):
        m = L / 2; t = [ges(1.2), ges(8.), ges(13.2), ges(27.6), ges(29.7), ges(34.9), auf(.55, 0, 1.1, 34.7, H), auf(L - .55, 0, 1.1, 34.7, H), auf(m, 14.6, .8, 13., H), felder_(28.1, 1.4, L - 1.4, 7)]
        for s in (-1, 1): v = m + s * 1.55; t += [lam(v, 19., 1.35, 7.6), bog(v, 18.7, 1.35, 8., .25), fen(v, 14.4, .55, 1.5, 'b', 1, 2), fen(v, 9.4, .75, 1.8, 'b', 1, 2, 'dark'), bog(v, 30.2, 2.3, 4.2, .1), lam(v - .55, 30.4, .8, 3.1), lam(v + .55, 30.4, .8, 3.1)]
        return t + [fen(m, 3.2, 1.2, 2.6, 'b')]
    B.zug(E, 0, 35., D, seite); B.kasten(tx - h - .25, ty - h - .25, 34.9, 2 * h + .5, 2 * h + .5, .35, H)
    z0, z1, g, w = 35.25, 43.4, 3.35, 2.15                    # vier geneigte Steintrapeze, Ecken in Kupfer
    for i in range(4):
        c, s = [(0, 1), (1, 0), (0, -1), (-1, 0)][i]; R = lambda a, e, z: (tx + c * e + s * a, ty + s * e - c * a, z); P = [R(-h, h, z0), R(h, h, z0), R(w, g, z1), R(-w, g, z1)]; B.f(P, D); n = np.array([c, s, (h - g) / (z1 - z0)]); M = lambda z: h - (h - g) * (z - z0) / (z1 - z0)
        for a in (-1, 1): B.leiste([R(a * h, h, z0), R(a * w, g, z1)], .5, .12, H, n)
        zu = 38.; q = R(0, M(zu) + .08, zu)
        for k in (0,):
            K = [R(-1.15, M(zu - 1.2) + .1, zu - 1.2), R(1.15, M(zu - 1.2) + .1, zu - 1.2), R(1.15, M(zu + 1.2) + .1, zu + 1.2), R(-1.15, M(zu + 1.2) + .1, zu + 1.2)]; B.f(K, 'uhrg'); B.leiste(K, .16, .08, 'cu', n, True)
        B.uhr(R(0, M(zu) + .16, zu), n, 1., 'uhrg', True, 'uhrg')
        for a in (-.75, 0, .75): F = [R(a - .22, M(40.4) + .06, 40.4), R(a + .22, M(40.4) + .06, 40.4), R(a + .22, M(41.7) + .06, 41.7), R(a - .22, M(41.7) + .06, 41.7)]; B.f(F, 'dark'); B.leiste(F, .14, .1, H, n, True)
        c2, s2 = [(1, 0), (0, -1), (-1, 0), (0, 1)][i]; R2 = lambda a, e, z: (tx + c2 * e + s2 * a, ty + s2 * e - c2 * a, z); ec = R(h, h, z0); B.f([ec, R(w, g, z1), R2(-w, g, z1)], 'kb')
        for t in (.25, .5, .75): e1 = np.array(R(w, g, z1)); e2 = np.array(R2(-w, g, z1)); B.leiste([ec, tuple(e1 + (e2 - e1) * t)], .1, .07, 'kb', (c + c2, s + s2, .2))
    O = []
    for c, s in ((0, 1), (1, 0), (0, -1), (-1, 0)): O += [(tx + c * (g + .35) - s * -(w + .15), ty + s * (g + .35) + c * -(w + .15)), (tx + c * (g + .35) - s * (w + .15), ty + s * (g + .35) + c * (w + .15))]
    H_ = list(sg.MultiPoint(O).convex_hull.exterior.coords)[:-1]; B.prisma(H_, z1 - .1, z1 + .15, 'kb'); B.pyramide(H_, z1 + .15, (tx, ty, 46.4), 'kb', .1); B.fahne(tx, ty, 46.3, 2.4, kreuz=True)
    # ---- Osten: Apsis, Sakristei, Treppenturm mit Schieferhelm ----
    ap = [(X1 + 4.3 * math.sin(t), 0.1 - 4.1 * math.cos(t)) for t in np.linspace(0, pi, 10)]
    B.zug(ap[::-1], 0, 11.6, D, lambda i, L: [ges(1.1), ges(11.2), fries(10.3, .1, L - .1, 3)] + ([fen(L / 2, 6.4, .8, 3.2, 'b')] if i % 2 else []), False)
    for j in range(5):
        a, b = j / 5 * pi / 2, (j + 1) / 5 * pi / 2; P = lambda k, q: (X1 + 4.6 * math.sin(k) * math.cos(q), .1 - 4.4 * math.cos(k) * math.cos(q), 11.6 + 4.6 * math.sin(q))
        for i in range(9): k0, k1 = np.linspace(0, pi, 10)[i:i + 2]; B.f([P(k0, a), P(k1, a), P(k1, b), P(k0, b)], 'blei')
    S = [(15.6, 6.), (20.6, 5.7), (21.4, .2), (20.8, -2.8), (16., -3.), (15.2, 1.)]; B.zug([(15.2, 6.), (20.6, 5.7), (21.4, .2), (20.6, -2.9), (15.6, -3.)], 0, 5.8, D, lambda i, L: [ges(1.), ges(5.5), reihe(max(1, int(L / 2)), 2., .9, 2.1, 'b', .6)]); B.pyramide([(15.2, 6.), (20.6, 5.7), (21.4, .2), (20.6, -2.9), (15.6, -3.)], 5.75, (18.2, 1.6, 9.6), 'hb', .45)
    T = B.ecke(13., -10.2, 1.75)[::-1]; B.zug(T, 0, 15.2, D, lambda i, L: [ges(1.1), ges(12.), ges(14.9)] + ([fen(L / 2, 5 + (i % 4) * 1.6, .4, 1.3, 'b', 1, 1)] if i % 2 else []) + [lam(L / 2, 12.6, .6, 1.8)]); B.pyramide(B.ecke(13., -10.2, 1.75), 15.2, (13., -10.2, 27.2), 'sl', .3); B.stab((13, -10.2, 27.), (13, -10.2, 28.6), .05, 'iron')
    B.dreh(16.2, -10.2, [(0, 1.8), (6.8, 1.8)], D, 12); B.dreh(16.2, -10.2, [(6.8, 2.05), (9.4, .05)], 'blei', 12)
    B.kasten(2., YS, 0, 5.4, 1.9, 4.2, D, 'blei'); B.zug(B.ecke(9.4, 7.7, 1.9)[::-1], 0, 5.6, D, lambda i, L: [fen(L / 2, 2., .7, 2., 'b', 1, 2)]); B.pyramide(B.ecke(9.4, 7.7, 1.9), 5.6, (9.4, 7.7, 8.), 'blei', .3)
