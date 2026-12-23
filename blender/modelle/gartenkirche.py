# Gartenkirche St. Marien (1891, Hillebrand): Neugotik, Sandstein; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
KIRCHE = 1; BLICK = -1.0
def bau(B):
    D, H, S = 'dh', 'sg', 'sl'; ym = 1.7; yS, yN = 10.4, -7.; zf = 23.; st = 1.12; zt = zf - (yS - ym) * st; xW, xE = -15., 15.6
    # ---- Langhaus ----
    U = [-12.2, -7.6, -3., ]
    def seite(sued):
        f = (lambda x: x - xW) if sued else (lambda x: xE - x); t = [ges(1.2), ges(5.), ges(zt - .35), bogenfries(zt - 1.3, .3, xE - xW - .3)]
        for x in U + ([14.] if True else []): t += [mass(f(x), 5.9, 2.1 if x < 13 else 1.4, 6., 2, H), fen(f(x), 2., 1.1, 1.9, 's', 2, 2)]
        return t
    B.wand((xW, yS), (xE, yS), 0, zt + .3, D, seite(True)); B.wand((xE, yN), (xW, yN), 0, zt + .3, D, seite(False))
    for x in (-14.6, -9.9, -5.3, -.7, 13.):
        for y, n in ((yS, (0, 1)), (yN, (0, -1))): B.strebe(x, y, n, .95, [(0, 5., 1.5), (5., 10.2, 1.)], D, H); fiale(B, x, y + n[1] * .45, 10.9, .75, 3., H)
    P = B.sattel(xW, xE - .1, yN, yS, zt, zf, S, .5); B.giebel((xW, yN), (xW, yS), 0, zt, zf, D); B.giebel((xE, yS), (xE, yN), 0, zt, zf, D)
    # Chor: fünf Seiten
    ch = [(xE, yS - .6), (18.6, 8.2), (21.5, 4.4), (21.5, -1.), (18.6, -4.8), (xE, yN + .6)]
    B.zug(ch, 0, zt + .3, D, lambda i, L: [ges(1.2), ges(5.), ges(zt - .35), bogenfries(zt - 1.3, .2, L - .2), mass(L / 2, 5.6, 1.8, 6.6, 2, H, 'hi')], False)
    sp = (xE - .4, ym, zf); Q = [(*(np.array(p) + (np.array(p) - [14, ym]) / math.dist(p, (14, ym)) * .5), zt - .4) for p in ch]
    for a, b in zip(Q, Q[1:]): B.f([a, b, sp], S); B.leiste([b, sp], .25, .1, S, (1, 0, 1))
    for p in ch[1:-1]: n = np.array(p) - [14, ym]; B.strebe(*p, n, .9, [(0, 5., 1.4), (5., 10.2, .9)], D, H); m = np.array(p) + n / np.linalg.norm(n) * .5; fiale(B, *m, 10.8, .7, 2.8, H)
    # ---- Querhaus ----
    for s, y1, x0, x1, zq in ((1, 13., 2.1, 12.7, 23.6), (-1, -9.2, 2.6, 12.2, 22.8)):
        xm = (x0 + x1) / 2; L = x1 - x0; ze = 13.6; a, b = ((x0, y1), (x1, y1)) if s > 0 else ((x1, y1), (x0, y1)); yi = yS if s > 0 else yN; m = L / 2
        T = [ges(1.2), ges(5.), ges(ze - .1), rose(m, 10.2, 4.9, 10, H), bogen(m, 6.2, 5.6, 7.2, .4, 'g'), [q for k in (-1.05, 0, 1.05) for q in fen(m + k, 15.6, .75, 3.2 + (.8 if k == 0 else 0), 'g', 1, 4, H)], bogen(m, 15.3, 3.3, 4.8, .25, 'g'), fen(m - 3.6, 2., .8, 2.2, 'g', 1, 2), fen(m + 3.6, 2., .8, 2.2, 'g', 1, 2)]
        B.giebel(a, b, 0, ze, zq, D, T); B.wand(*[((x0, yi), (x0, y1)), ((x0, y1), (x0, yi))][s < 0], 0, ze, D, [ges(1.2)]); B.wand(*[((x1, y1), (x1, yi)), ((x1, yi), (x1, y1))][s < 0], 0, ze, D, [ges(1.2)])
        dy = (zq - ze) / (L / 2); yk = ym + s * max(0, (zf - zq) / st)
        for k in (-1, 1): xx = xm + k * (L / 2 + .45); zz = ze - .45 * dy; B.f([(xx, y1 + s * .3, zz), (xx, ym + s * (zf - zz) / st, zz), (xm, yk, zq), (xm, y1 + s * .3, zq)], S)
        B.leiste([(xm, y1 + s * .3, zq), (xm, yk, zq)], .3, .1, S); ortgang(B, (x0 - .4, y1 + s * .1, ze - .3), (xm, y1 + s * .1, zq + .35), (x1 + .4, y1 + s * .1, ze - .3), .6, .4, H, (0, s, 0)); B.fahne(xm, y1, zq + .3, 1.2, H, True)
        for x in (x0, x1): B.strebe(x + (.45 if x == x0 else -.45), y1, (0, s), .95, [(0, 5., 1.4), (5., 11., .9)], D, H); fiale(B, x + (.45 if x == x0 else -.45), y1 + s * .4, 11.6, .8, 3.4, H)
        if s > 0:          # Portal
            yp = y1 + 1.3; B.giebel((xm - 1.9, yp), (xm + 1.9, yp), 0, 3.9, 6.6, H, [tuer(1.9, .35, 1.7, 3.3, 'g', 'uhrg'), bogen(1.9, .35, 1.7, 3.4, .3, 'g'), bogen(1.9, .35, 1.7, 3.4, .65, 'g')]); B.f([(xm - 1.9, y1, 0), (xm - 1.9, yp, 0), (xm - 1.9, yp, 3.9), (xm - 1.9, y1, 3.9)], D); B.f([(xm + 1.9, yp, 0), (xm + 1.9, y1, 0), (xm + 1.9, y1, 3.9), (xm + 1.9, yp, 3.9)], D)
            for k in (-1, 1): B.f([(xm + k * 2.1, yp + .15, 3.7), (xm + k * 2.1, y1, 3.7), (xm, y1, 6.8), (xm, yp + .15, 6.8)], S)
    # ---- Turm ----
    x0, x1, y0, y1 = -23.2, -15.1, -2.7, 5.9; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; zg = 24.6
    def tw(i, L):
        m = L / 2; t = [ges(1.2), ges(9.6), ges(16.6), mass(m, 10.6, 2.1, 5.2, 2, H, 'hi'), bogen(m, 10.4, 2.1, 5.4, .35, 'g'), mass(m, 18., 1.3, 4.4, 1, H), bogen(m, 17.8, 1.3, 4.6, .3, 'g')]
        return t + ([tuer(m, .3, 2., 4.6, 'g', 'holz'), bogen(m, .3, 2., 4.7, .35, 'g'), bogen(m, .3, 2., 4.7, .8, 'g')] if i == 3 else [fen(m, 3.2, 1.1, 2.8, 'g', 2, 3, H)])
    B.zug(E, 0, zg, D, tw)
    def abs_(z, a, b): R = lambda e: [(x0 - e, y1 + e), (x1 + e, y1 + e), (x1 + e, y0 - e), (x0 - e, y0 - e)]; A, C = R(a), R(b); [B.f([(*A[i], z), (*A[(i + 1) % 4], z), (*C[(i + 1) % 4], z + (a - b) * 1.6), (*C[i], z + (a - b) * 1.6)], H) for i in range(4)]; B.kasten(x0 - a, y0 - a, z - .25, x1 - x0 + 2 * a, y1 - y0 + 2 * a, .25, H)
    abs_(zg, .25, -.45); d = .45; G = [(x0 + d, y1 - d), (x1 - d, y1 - d), (x1 - d, y0 + d), (x0 + d, y0 + d)]; zo = 37.4
    B.zug(G, zg, zo, D, lambda i, L: [q for k in (-1, 1) for q in lam(L / 2 + k * 1.45, 26.6, 1.35, 8.2, 'g') + bogen(L / 2 + k * 1.45, 26.4, 1.35, 8.4, .3, 'g')] + [bogenfries(zo - 1.1, .2, L - .2, .9), ges(zo - .15), ges(25.9)])
    for px, py in G:
        for n in ((np.sign(px - cx), 0), (0, np.sign(py - cy))): B.strebe(px - (n[1] != 0) * np.sign(px - cx) * .6, py - (n[0] != 0) * np.sign(py - cy) * .6, n, .95, [(zg, 30.2, .95), (30.2, 34.8, .6)], D, H)
    B.kasten(x0 - .15, y0 - .15, zo, x1 - x0 + .3, y1 - y0 + .3, .5, H); O = [(x0 - .5, y1 + .5), (x1 + .5, y1 + .5), (x1 + .5, y0 - .5), (x0 - .5, y0 - .5)]; B.prisma(O, zo + .5, zo + .75, H); B.zug(O, zo + .75, zo + 1.1, 'blei')
    ry = 1.6; A, C = (cx, cy - ry, 42.), (cx, cy + ry, 42.); B.f([(*O[0], zo + .8), (*O[1], zo + .8), C], 'hb'); B.f([(*O[1], zo + .8), (*O[2], zo + .8), A, C], 'hb'); B.f([(*O[2], zo + .8), (*O[3], zo + .8), A], 'hb'); B.f([(*O[3], zo + .8), (*O[0], zo + .8), C, A], 'hb'); B.leiste([A, C], .3, .12, 'hb')
    for a, b in zip(O, O[1:] + O[:1]): B.leiste([(*a, zo + 2.), (*b, zo + 2.)], .06, .06, 'iron')
    # ---- Treppentürme ----
    for x, y, r, h, zp in ((-18.2, 9.4, 2.2, 13.6, 17.4), (-18.2, -6., 2.2, 13.6, 17.4), (17.3, 9.2, 1.5, 11.5, 15.2)):
        T = B.ecke(x, y, r)[::-1]; B.zug(T, 0, h, D, lambda i, L: [ges(1.2), ges(5.), ges(h - .2), bogenfries(h - 1., .1, L - .1, .7)] + ([fen(L / 2, 6.5, .55, 2.6, 'g', 1, 2)] if i % 2 else [])); B.pyramide(B.ecke(x, y, r), h, (x, y, zp), S, .3)
    B.zug([(15.4, -8.), (21., -8.), (21., -12.6), (13.6, -12.6), (13.6, -8.)], 0, 4.6, D, lambda i, L: [ges(1.), reihe(max(1, int(L / 2.6)), 1.7, 1., 1.9, 's', .6)]); B.sattel(13.6, 21., -12.6, -8., 4.6, 7.4, S, .35, True, (2.2, 2.2))
