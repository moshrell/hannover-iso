# Neustädter Hof- und Stadtkirche St. Johannis: Maße aus Luftbild 10 cm und Höhenmodell (LGLN), Gliederung nach Fotos (Wikimedia Commons)
from modell import *
KIRCHE = 2; BLICK = -1.15
def bau(B):
    q = lambda x, y: (x - 29.55, y - 15.6); W = 'ws'
    fuss = [ges(.9), ges(4.7)]
    # ---- Saal ----
    y0, y1, zt, zf = 4.9, 25.7, 11.6, 24.; xa, xb = 16.5, 51.6; ax = 5.35; ba = [xa + ax * (i + .5) + .3 for i in range(6)]
    def lang(sued):
        t = list(fuss) + [ges(zt - .35)]; U = lambda x: (x - xa) if sued else (xb - x)
        for i, x in enumerate(ba):
            t.append(fen(U(x), 5.4, 1.75, 4.7, 'b', 4, 9, W, 'hi' if i % 3 else ''))
            if i == 2 and sued: t += [auf(U(x), 0, 3.6, 4.3, 'st'), tuer(U(x), .15, 1.9, 3.2, 'b', 'ws'), ges(3.95, U(x) - 1.9, U(x) + 1.9)]
            else: t.append(fen(U(x), 1.7, 1.9, 1.5, 'r', 4, 2, W))
        t.append(fen(U(50.4), 1.7, 1., 1.5, 'r', 2, 2, W)); t.append(fen(U(50.4), 6.4, 1., 1.6, 'r', 2, 2, W)); return t
    B.wand(q(xa, y1), q(xb, y1), 0, zt + .75, 'sg', lang(True)); B.wand(q(xb, y0), q(xa, y0), 0, zt + .75, 'sg', lang(False))
    for i in range(7):
        x = xa + .3 + ax * i
        for y, n in ((y1, (0, 1)), (y0, (0, -1))):
            if i: B.strebe(*q(x, y), n, 1.25, [(0, 4.7, .85), (4.7, 9.6, .5)], 'oc', 'blei')
    zo = zf - 7 * (zf - zt) / 10.4; B.wand(q(xb, y1), q(xb, 22.3), 0, zo, 'sg', fuss, [(0, zo - 12.3), (1.6, zo - 13.45), (3.4, 0), (3.4, zo), (0, zo)]); zo = zf - 7.8 * (zf - zt) / 10.4; B.wand(q(xb, 7.5), q(xb, y0), 0, zo, 'sg', fuss, [(0, 0), (1., zo - 13.45), (2.6, zo - 12.3), (2.6, zo), (0, zo)])
    e = lambda x, y, z: (*q(x, y), z); ym = 15.3; st = (zf - zt) / (y1 - ym); u = .5
    for y, s in ((y1, 1), (y0, -1)):          # Dach: Saal breit, Chor schmaler, gleicher First; Aufschiebling an der Traufe
        yk = y - s * 1.6; zk = zf - abs(yk - ym) * st; yr = y + s * u; zr = zk - 1.6 * .72 - .3
        F = [e(9.5, yk, zk), e(xb + .25, yk, zk), e(xb + .25, ym, zf), e(9.5, ym, zf)]; B.f([e(15.7, yk, zk), F[1], F[2], F[3], e(9.5, ym + s * 4.95, zf - 4.95 * st), e(12.25, ym + s * (zf - 17.6) / st, 17.6)], 'tl'); B.f([e(9.5, ym + s * 4.95, zf - 4.95 * st), e(12.25, ym + s * (zf - 17.6) / st, 17.6), e(9.5, ym + s * 4.95, 14.2)], 'tl')      # Kehle zum Querriegel, Anschluss am Turm
        B.f([e(xa - 1, yr, zr), e(xb + .25, yr, zr), F[1], e(xa - 1, yk, zk)], 'tl'); B.leiste([e(xa, yr, zr - .06), e(xb + .25, yr, zr - .06)], .17, .16, 'kb', (0, s, 0))
        yc = 22.3 if s > 0 else 7.5; ycr = yc + s * .45; zc = zf - abs(ycr - ym) * st; B.f([e(xb, ycr, zc), e(58.95, ycr, zc), e(58.95, ym, zf), e(xb, ym, zf)], 'tl'); B.leiste([e(xb, ycr, zc - .06), e(58.95, ycr, zc - .06)], .17, .16, 'kb', (0, s, 0))
        a, b = (q(xb, yc), q(58.7, yc)); a, b = (a, b) if s > 0 else (b, a); zw = zc + .35; B.wand(a, b, 0, zw, 'sg', fuss + [ges(zw - .4), reihe(2, 1.7, 1.1, 1.5, nz=2, r=W), reihe(2, 5.6, 1.1, 1.7, nz=2, r=W), reihe(2, 9.2, 1.1, 1.6, nz=2, r=W)])
        for t, xs in ((.23, (19.4, 29, 38.6, 48.2)), (.47, (24.2, 33.8, 43.3)), (.70, (29, 38.6))):
            for x in xs: yy = y - s * t * abs(y - ym); B.gaube(e(x, yy, zf - abs(yy - ym) * st - .1), (0, s), 1., .75, 1.1, 'ws', 'kb', [fen(.5, zf - abs(yy - ym) * st + .05, .6, .6, 'r', 2, 1, W)])
    B.leiste([e(9.5, ym, zf), e(58.95, ym, zf)], .4, .13, 'tl')
    B.wand(q(58.7, 22.3), q(58.7, 7.5), 0, zf - .15, 'sg', fuss + [*[fen(u, z, 1.15, h_, 'r', 2, 2, W) for z, h_ in ((1.7, 1.6), (5.6, 1.8), (9.4, 1.7)) for u in (2.6, 6.55, 8.55, 12.3)], ges(8.5), ges(12.6), fen(5.2, 14.2, 1.1, 1.5, 'r', 2, 2, W), fen(9.6, 14.2, 1.1, 1.5, 'r', 2, 2, W), fen(7.4, 18.2, .9, 1.3, 'r', 2, 2, W)], [(0, 7 * st - .05), (7., 0), (14.8, 7.8 * st - .05), (14.8, zf - .15), (0, zf - .15)])
    for y in (22.1, 17.2, 12.4, 7.7): B.strebe(*q(58.7, y), (1, 0), 1.05, [(0, 8.3, .35), (8.3, 12.2, .22)], 'oc', 'blei')
    # Dachreiter mit Kupferhaube
    x, y = q(56.9, ym); B.dreh(x, y, [(zf - .8, .95), (zf + .3, .95), (zf + .45, 1.1), (zf + .6, .8)], 'cu', 8); [B.saeule(x + .62 * math.cos(a), y + .62 * math.sin(a), zf + .6, zf + 1.9, .09, 'cu') for a in np.arange(8) * pi / 4]; B.dreh(x, y, [(zf + 1.9, .85), (zf + 2.1, 1.), (zf + 2.6, .85), (zf + 3., .45), (zf + 3.4, .2), (zf + 4., .02)], 'cu', 8)
    # ---- Westbau: Querriegel mit Giebeln ----
    a, b, zq, zg = 7.9, 16.6, 12.3, 17.6; xm = (a + b) / 2
    seite = [ges(.9), ges(4.6), ges(8.4), ges(zq - .3)]; F3 = lambda u: [fen(u, z, 1.35, 1.75, 'r', 2, 3, W) for z in (1.7, 5.6, 9.2)]
    for (p, r_) in ((q(a, 31.3), q(b, 31.3)), (q(b, -.1), q(a, -.1))): B.giebel(p, r_, 0, zq, zg, 'sg', seite + F3(4.35) + [fen(4.35, 13.3, 1.15, 1.45, 'r', 2, 2, W)])
    B.wand(q(b, 31.3), q(b, y1), 0, zq, 'sg', seite + F3(2.8)); B.wand(q(b, y0), q(b, -.1), 0, zq, 'sg', seite + F3(2.5)); B.wand(q(a, -.1), q(a, 10.6), 0, zq, 'sg', seite + F3(3.) + F3(7.6)); B.wand(q(a, 20.4), q(a, 31.3), 0, zq, 'sg', seite + F3(3.2) + F3(7.8))
    for x, n in ((a, -1), (b, 1)):
        for y in (31., .2): B.strebe(*q(x, y - (.4 if y > 9 else -.4)), (n, 0), 1.1, [(0, 11.4, .22)], 'oc', 'blei')
    for y, n in ((31.3, 1), (-.1, -1)):
        for x in (a + .55, b - .55): B.strebe(*q(x, y), (0, n), 1.1, [(0, 11.4, .22)], 'oc', 'blei')
    for x, s in ((a - .4, -1), (b + .4, 1)):
        for ya, yb, yi in ((31.6, 18, 22.), (-.4, 13, 9.)): B.f([e(x, ya, zq - .15), e(x, yb, zq - .15), e(xm, yb, zg), e(xm, ya, zg)], 'tl')
    B.leiste([e(xm, 31.6, zg), e(xm, -.4, zg)], .36, .12, 'tl')
    # ---- Turm ----
    tx, ty = q(4.95, 15.5); h = 4.95; D = 'dq'; E = [(tx - h, ty + h), (tx + h, ty + h), (tx + h, ty - h), (tx - h, ty - h)]; zs = 28.4
    def seite_(i, L):
        t = [ges(1.2), ges(11.4), ges(12.), ges(19.3), auf(.7, 0, 1.3, zs - .8, 'dh'), auf(L - .7, 0, 1.3, zs - .8, 'dh'), ges(zs - .75), fen(L / 2, 20.6, 2.1, 5.6, 'g', 2, 6, W, 'hi'), lin([(L / 2 - 1.5, 19.6), (L / 2 - 1.5, 26.6), (L / 2 + 1.5, 26.6), (L / 2 + 1.5, 19.6)]), fen(L / 2, 13.6, 1.5, 3.6, 'b', 2, 4, W)]
        return t + ([tuer(L / 2, .1, 2.2, 3.9, 'b'), auf(L / 2, 5.6, 1.6, .9, 'dh')] if i == 3 else [fen(L / 2, 3.2, 1.3, 3., 'b', 2, 3, W)])
    B.zug(E, 0, zs, D, seite_)
    B.kasten(tx - h - .45, ty - h - .45, zs, 2 * h + .9, 2 * h + .9, .55, 'dh')
    for i in range(4):          # vier Dreiecksgiebel
        a_, b_ = np.array(E[i]), np.array(E[(i + 1) % 4]); n = np.array([-(b_ - a_)[1], (b_ - a_)[0]]) / 9.9; a_, b_ = a_ + n * .3 - (b_ - a_) * .035, b_ + n * .3 + (b_ - a_) * .035
        n_ = -n if (a_ + n - [tx, ty]) @ (a_ + n - [tx, ty]) < (a_ - [tx, ty]) @ (a_ - [tx, ty]) else n
        m_ = (a_ + b_) / 2; B.f([(*a_, zs + .55), (*b_, zs + .55), (*m_, zs + 3.2)], D); s_ = [(*a_, zs + .65), (*m_, zs + 3.3), (*b_, zs + .65)]; B.leiste(s_, .3, .32, 'dh', (*n_, 0)); c_ = (tx, ty); B.f([s_[0], s_[1], (*c_, zs + 3.3)], 'blei'); B.f([s_[1], s_[2], (*c_, zs + 3.3)], 'blei')
    z1, z2 = zs + 1.2, 40.6; R = 4.35; O = B.ecke(tx, ty, R)[::-1]
    B.zug(O, z1, z2, D, lambda i, L: [auf(.25, z1, .5, z2 - z1 - .9, 'dh'), auf(L - .25, z1, .5, z2 - z1 - .9, 'dh'), {'c': 'wn off r:ws' if i % 2 else 'dh', 's': [{'p': [(L / 2 + x, z1 + 3.4 + y) for x, y in _bo_(1.5, 3.7)]}]}, lin([(L / 2 - 1., z1 + 3.3), (L / 2 - 1., z1 + 7.6), (L / 2 + 1., z1 + 7.6), (L / 2 + 1., z1 + 3.3)])])
    B.dreh(tx, ty, [(z2 - .7, R + .02), (z2 - .5, R + .35), (z2 - .2, R + .4), (z2, R + .7), (z2 + .2, R + .7)], 'st', 8); B.balustrade(B.ecke(tx, ty, R + .4), z2 + .2, 1.15, 'st')
    k = 'kb'; r0, r1 = 3.45, 3.15; z3, z4 = z2 + .2, 48.4
    B.dreh(tx, ty, [(z3, r0 + .2), (z3 + .5, r0 + .15), (z3 + .55, r0), (z4 - .5, r1), (z4 - .3, r1 + .35), (z4, r1 + .75), (z4 + .25, r1 + .7)], k, 8)
    for i in range(8): a0 = pi / 8 + i * pi / 4; f = 1 / math.cos(pi / 8); B.leiste([(tx + r * f * math.cos(a0), ty + r * f * math.sin(a0), z) for z, r in ((z3 + .5, r0), (z4 - .5, r1))], .26, .1, k, (math.cos(a0), math.sin(a0), 0))
    for i in range(4): a0 = i * pi / 2; rr = (r0 + r1) / 2 + .05; B.uhr((tx + rr * math.cos(a0), ty + rr * math.sin(a0), 45.1), (math.cos(a0), math.sin(a0), 0), 1.22, 'uhrd', True)
    z5 = 52.4; B.dreh(tx, ty, [(z4 + .25, r1 + .7), (z4 + .9, 3.1), (z4 + 1.8, 2.6), (z4 + 2.8, 2.3), (z5 - .5, 2.15), (z5 - .35, 2.45), (z5, 2.45)], k, 8); B.balustrade(B.ecke(tx, ty, 2.25), z5, .8, k, .4)
    for i in range(8): a0 = pi / 8 + i * pi / 4; x, y = tx + 2.05 * math.cos(a0), ty + 2.05 * math.sin(a0); B.dreh(x, y, [(z5, .3), (z5 + 3.6, .28)], k, 4)
    B.dreh(tx, ty, [(z5, 1.1), (z5 + 3.6, 1.1)], 'dark', 8)
    for i in range(8):          # Bögen der offenen Laterne
        a0 = i * pi / 4; u_ = np.array([-math.sin(a0), math.cos(a0)]); m_ = np.array([tx + 1.92 * math.cos(a0), ty + 1.92 * math.sin(a0)]); P = [(*(m_ + u_ * .62 * math.cos(t)), z5 + 2.5 + .62 * math.sin(t)) for t in np.linspace(0, pi, 8)]
        for p, r_ in zip(P, P[1:]): B.f([p, r_, (r_[0], r_[1], z5 + 3.7), (p[0], p[1], z5 + 3.7)], k)
    z6 = z5 + 3.6; B.dreh(tx, ty, [(z6, 2.1), (z6 + .2, 2.6), (z6 + .45, 2.65), (z6 + .7, 2.35), (z6 + 1.5, 2.3), (z6 + 2.2, 2.), (z6 + 2.8, 1.35), (z6 + 3.2, .95), (z6 + 3.9, .85), (z6 + 4.2, 1.25), (z6 + 4.4, 1.3), (z6 + 5., 1.38), (z6 + 5.8, 1.15), (z6 + 7., .7), (z6 + 9., .32), (z6 + 11.2, .08)], k, 8)
    B.fahne(tx, ty, z6 + 11.1, 2.4)
def _bo_(w, h):
    import modell; return modell._bo(w, h, 'b')
