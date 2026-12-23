# Basilika St. Clemens (1712–18, Tommaso Giusti): venezianischer Barock; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
KIRCHE = 2; BLICK = -.75
def bau(B):
    D, H, K = 'or', 'st', 'cu'; za, zk = 15.4, 19.
    geb = [ges(1.3), ges(za), ges(za + .5), ges(za + 1.5), ges(zk - .2)]
    def achse(u, w=2.2, f=True): return ([fen(u, 8.6, w, 5., 'b', 3, 6, 'ws'), bogen(u, 8.4, w, 5.3, .3), fen(u, 2.6, w * .8, 2.6, 's', 2, 3, 'ws')] if f else [feld(u, 9., w, 4.6, 'rz'), feld(u, 3., w, 3.6, 'rz')])
    # Zentralbau
    P = [(-9., 13.1), (5.8, 13.1), (9.6, 9.3), (9.6, -9.3), (5.8, -13.1), (-9., -13.1)]
    def z_(i, L):
        if i in (0, 4): return geb + [pil(u, 1.3, za, 1.) for u in (.7, L * .355, L * .655, L - .7)] + achse(L * .18, 1.9) + achse(L / 2, 2.6) + achse(L * .82, 1.9)
        if i in (1, 3): return geb + [pil(.7, 1.3, za, 1.), pil(L - .7, 1.3, za, 1.)] + achse(L / 2, 1.8, False)
        return geb
    B.zug(P, 0, zk, D, z_); B.f([(*p, zk - .4) for p in P], 'rf')
    Q = [(-10.4, 9.7), (5., 9.7), (9.3, 5.4), (9.3, -5.4), (5., -9.7), (-10.4, -9.7)]; B.zug(Q, zk - .5, 22., H, lambda i, L: [ges(21.8)]); B.f([(*p, 21.9) for p in Q], 'rf')
    # Tambour und Kuppel
    cx = -1.1; R = 7.9; n = 16; O = B.ecke(cx, 0, R - .35, n)[::-1]; B.zug(O, 21.8, 30.4, D, lambda i, L: [ges(22.4), ges(29.5), ges(30.2), fen(L / 2, 23.7, 1.45, 4.6, 'b', 2, 5, 'ws', 'hi'), bogen(L / 2, 23.6, 1.45, 4.8, .22)])
    for i in range(n): a = pi / n + 2 * pi * i / n; x, y = cx + (R + .05) * math.cos(a), (R + .05) * math.sin(a); B.saeule(x, y, 22.4, 29.5, .34, H)
    B.dreh(cx, 0, [(21.9, R + .55), (22.4, R + .5)], H, 32); B.dreh(cx, 0, [(29.4, R + .2), (29.6, R + .45), (30.1, R + .45), (30.3, R + .85), (30.8, R + .8)], H, 32); B.dreh(cx, 0, [(30.8, R + .15), (32.2, R + .05), (32.4, R + .3), (32.6, R + .1)], K)
    kuppel(B, cx, 0, 32.6, R, 7.9, K, 32)
    B.dreh(cx, 0, [(40., 2.3), (40.6, 2.4), (40.9, 2.4)], K, 8); [B.saeule(cx + 1.65 * math.cos(a), 1.65 * math.sin(a), 40.9, 44.2, .2, K) for a in np.arange(8) * pi / 4 + pi / 8]; B.dreh(cx, 0, [(40.9, .95), (44.2, .95)], 'lant', 8, None, 1.); B.balustrade(B.ecke(cx, 0, 2.1), 40.9, .7, K, .45)
    B.dreh(cx, 0, [(44.2, 2.05), (44.6, 2.2), (44.9, 1.9), (45.8, 1.35), (46.6, .7), (47.4, .4), (48.6, .14), (49., .3), (49.4, .3), (49.7, .05)], K, 8); B.fahne(cx, 0, 49.5, .8, 'gold', True)
    # ---- Vorderarm mit Fassade (Osten) ----
    X0, xf = 9.4, 20.6; F = [(X0, 8.6), (15.3, 8.6), (16.8, 10.4), (xf, 6.2), (xf, -6.2), (16.8, -10.4), (15.3, -8.6), (X0, -8.6)]
    def f_(i, L):
        if i in (0, 6): return geb + achse(L / 2, 2.) + [pil(.8, 1.3, za, 1.), pil(L - .8, 1.3, za, 1.)]
        if i in (2, 4): return geb + [pil(.75, 1.3, za, 1.05, H), pil(L - .75, 1.3, za, 1.05, H), feld(L / 2, 2.6, 2.1, 4.6, 'rz'), feld(L / 2, 9., 2.1, 4.8, 'rz', H, 'b'), feld(L / 2, 16.9, 2.2, 1.2, 'rz')]
        if i == 3: m = L / 2; return geb + [pil(.8, 1.3, za, 1.2, H), pil(3., 1.3, za, 1.2, H), pil(L - .8, 1.3, za, 1.2, H), pil(L - 3., 1.3, za, 1.2, H), auf(m, 0, 5., 13.2, H, 'b'), tuer(m, .7, 2.7, 5.4, 'b'), bogen(m, .6, 2.7, 5.6, .4), fen(m, 7.7, 3., 4.4, 'b', 4, 5, 'ws', 'hi'), feld(m, 16.9, 3.6, 1.2, 'rz')]
        return geb
    B.zug(F, 0, zk, D, f_, False); B.f([(*p, zk - .4) for p in F], 'rf')
    for y in (-2.6, 2.6): B.saeule(xf + .9, y, .6, 6.9, .42, H)
    B.kasten(xf, -3.2, 6.9, 1.5, 6.4, .7, H); B.f([(xf + 1.5, -3.3, 7.6), (xf + 1.5, 3.3, 7.6), (xf + 1.5, 0, 9.)], H); [B.f([(xf + 1.6, k * 3.5, 7.55), (xf - .1, k * 3.5, 7.55), (xf - .1, 0, 9.1), (xf + 1.6, 0, 9.1)], H) for k in (-1, 1)]
    for i in range(5): B.kasten(xf, -4. - i * .35, 0, 1.6 + (5 - i) * .38, 8. + i * .7, .7 - i * .14, H)
    Fg = [(xf, 0)]; B.giebel((xf + .15, 4.3), (xf + .15, -4.3), zk - .1, zk, zk + 2.6, H, [ges(zk + .1), auf(4.3, zk + .5, 1.4, 1.1, 'rz', 'o')]); [B.f([(xf + .3, k * 4.5, zk - .05), (xf - 1.5, k * 4.5, zk - .05), (xf - 1.5, 0, zk + 2.7), (xf + .3, 0, zk + 2.7)], K) for k in (-1, 1)]; B.fahne(xf - .2, 0, zk + 2.6, 1.2, 'gold', True)
    for x, y in ((xf - .5, 5.6), (xf - .5, -5.6), (17., 9.6), (17., -9.6)): B.kasten(x - .55, y - .55, zk - .1, 1.1, 1.1, 1., H); figur(B, x, y, zk + .9, 2.7)
    for a, b in ((( X0, 8.6), (15.3, 8.6)), ((15.3, -8.6), (X0, -8.6))): B.balustrade([a, b], zk - .1, 1.1, H, .4, False)
    # ---- Westtürme und Chor ----
    for s in (-1, 1):
        y = s * 10.8; x0, x1, y0, y1 = -17., -9., y - 4., y + 4.; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]
        B.zug(E, 0, 28.4, D, lambda i, L: geb + [ges(20.6), ges(27.2), ges(28.2), pil(.7, 20.6, 27.2, .95, H), pil(L - .7, 20.6, 27.2, .95, H), pil(.7, 1.3, za, .95, H), pil(L - .7, 1.3, za, .95, H), feld(L / 2, 16.9, 3., 1.2, 'rz')] + [q for k in (-1, 1) for q in lam(L / 2 + k * 1.15, 21.6, 1.6, 4.6) + bogen(L / 2 + k * 1.15, 21.5, 1.6, 4.8, .22)] + [fen(L / 2, 9., 1.7, 4.2, 'b', 2, 5, 'ws'), fen(L / 2, 3., 1.5, 2.6, 's', 2, 3, 'ws')])
        B.kasten(x0 - .5, y0 - .5, 28.3, 9., 9., .55, H); B.pyramide([(x0 - .3, y1 + .3), (x1 + .3, y1 + .3), (x1 + .3, y0 - .3), (x0 - .3, y0 - .3)], 28.85, (-13., y, 31.4), K); kuppel(B, -13., y, 31., .6, .8, K, 0, 12); B.fahne(-13., y, 31.7, 1.2)
    C = [(-16.6, -6.9), (-19.8, -3.), (-19.8, 3.), (-16.6, 6.9)]; B.zug(C, 0, zk, D, lambda i, L: geb + achse(L / 2, 1.9) + [pil(.6, 1.3, za, .9), pil(L - .6, 1.3, za, .9)], False); B.f([(*p, zk - .4) for p in C + [(-9, 6.9), (-9, -6.9)]], 'rf')
