# Christuskirche (1859–64, Hase): Backstein-Neugotik; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
KIRCHE = 1; BLICK = -1.0
def bau(B):
    D, H, S = 'bk', 'st', 'sl'; ym = -.5; h = 10.1; yS, yN = ym + h, ym - h; zf = 29.5; st = 1.2; zt = zf - h * st; xW, xE = -23., 17.6
    # ---- Schiff mit Wimpergen über jedem Joch ----
    joch = [-18.4, -10.8, -3.6, 14.6]
    for s, y in ((1, yS), (-1, yN)):
        a, b = ((xW, y), (xE, y)) if s > 0 else ((xE, y), (xW, y)); f = lambda x: (x - xW) if s > 0 else (xE - x); t = [ges(1.4), ges(5.2), bogenfries(zt - 1.2, .4, xE - xW - .4), ges(zt - .25)]
        for x in joch: t += [mass(f(x), 6., 2.6 if x < 10 else 2., 8.2, 3 if x < 10 else 2, H, None), bogen(f(x), 5.8, 2.6 if x < 10 else 2., 8.4, .35, 'g'), fen(f(x) - .8, 2., .8, 1.8, 'g', 1, 2), fen(f(x) + .8, 2., .8, 1.8, 'g', 1, 2)]
        B.wand(a, b, 0, zt + .3, D, t)
        for x in joch:         # Wimperg
            w = 3.1; p = [(x - w, y), (x + w, y)]; p = p if s > 0 else p[::-1]; zg = zt + 5.4; B.giebel((p[0][0], y + s * .35), (p[1][0], y + s * .35), zt - .2, zt - .1, zg, D, [fen(w, zt + 1.1, 1.5, 1.5, 'o', 1, 1, H), bogenfries(zt + .3, .6, 2 * w - .6, .8)])
            for k in (-1, 1): B.f([(x + k * (w + .2), y + s * .5, zt - .3), (x + k * (w + .2), y - s * .2, zt - .3), (x, y - s * (zg - zt) / st, zg), (x, y + s * .5, zg)], S)
            ortgang(B, (x - w - .2, y + s * .4, zt - .2), (x, y + s * .4, zg + .25), (x + w + .2, y + s * .4, zt - .2), .45, .3, H, (0, s, 0)); B.fahne(x, y + s * .4, zg, 1., H, True)
        for x in (-22.4, -14.6, -7.2, 0. if 0 else -.4, 11.9, 17.2): B.strebe(x, y, (0, s), 1.05, [(0, 5.2, 1.9), (5.2, 12.4, 1.25)], D, H); fiale(B, x, y + s * .6, 13.2, .95, 5.4, D)
    for s, y in ((1, yS), (-1, yN)): B.f([(xW - .2, y + s * .4, zt - .45), (xE + .3, y + s * .4, zt - .45), (xE + .3, ym, zf), (xW - .2, ym, zf)], S)
    B.leiste([(xW, ym, zf), (xE + .4, ym, zf)], .4, .3, 'blei'); B.wand((xW, yN), (xW, yS), 0, zf, D, [ges(1.4), ges(5.2), mass(3., 6., 1.7, 7., 2, H), mass(2 * h - 3., 6., 1.7, 7., 2, H)], [(0, zf - zt), (h, 0), (2 * h, zf - zt), (2 * h, zf), (0, zf)])
    # ---- Querhaus ----
    for s, ye in ((1, 16.2), (-1, -16.9)):
        x0, x1 = .9, 11.1; xm = 6.; L = x1 - x0; m = L / 2; zq = 27.; ze = 17.6; a, b = ((x0, ye), (x1, ye)) if s > 0 else ((x1, ye), (x0, ye)); y0 = yS if s > 0 else yN
        T = [ges(1.4), ges(5.2), ges(ze - .2), mass(m, 6.6, 3.9, 9.6, 4, H, 'hi'), bogen(m, 6.4, 3.9, 9.8, .45, 'g'), bogenfries(ze + .4, .5, L - .5, .8), ges(ze + 1.5), rose(m, 21.2, 2.7, 8, H, 'dim'), tuer(m, .3, 2.2, 3.8, 'g'), bogen(m, .3, 2.2, 4., .35, 'g'), bogen(m, .3, 2.2, 4., .8, 'g'), fen(m - 3.6, 2., .8, 2.2, 'g', 1, 2), fen(m + 3.6, 2., .8, 2.2, 'g', 1, 2)] + [auf(m + k * 1.5, 23.2, .5, 1.4, 'dark', 'g') for k in (0,)]
        B.giebel(a, b, 0, ze, zq, D, T)
        for x, k in ((x0, -1), (x1, 1)): p, q = ((x, y0), (x, ye)) if (s > 0) == (k < 0) else ((x, ye), (x, y0)); B.wand(p, q, 0, ze, D, [ges(1.4), ges(5.2), ges(ze - .2), mass(abs(ye - y0) / 2, 6., 1.7, 7.6, 2, H)])
        dy = (zq - ze) / m
        for k in (-1, 1): xx = xm + k * (m + .4); zz = ze - .4 * dy; B.f([(xx, ye + s * .1, zz), (xx, ym + s * (zf - zz) / st, zz), (xm, ym + s * (zf - zq) / st, zq), (xm, ye + s * .1, zq)], S)
        ortgang(B, (x0 - .4, ye + s * .1, ze - .3), (xm, ye + s * .1, zq + .4), (x1 + .4, ye + s * .1, ze - .3), .6, .45, H, (0, s, 0)); B.fahne(xm, ye, zq + .3, 1.6, H, True)
        for k in np.linspace(.18, .82, 4): z = ze + (zq - ze) * k; w = m * (1 - k); [fiale(B, xm + j * w, ye + s * .15, z + .2, .35, 1.3, H) for j in (-1, 1)]       # Krabben am Ortgang
        for x in (x0, x1): B.strebe(x + (.5 if x == x0 else -.5), ye, (0, s), 1.1, [(0, 5.2, 1.7), (5.2, 13.5, 1.1)], D, H); B.zug([(x + u, ye + s * .3 + v) for u, v in ((-.95, .95), (.95, .95), (.95, -.95), (-.95, -.95))], 13.5, 20.4, D, lambda i, L_: [auf(L_ / 2, 16.4, .5, 2.6, 'dark', 'g'), ges(20.2), ges(15.6)]); konsole(B, [(x + u, ye + s * .3 + v) for u, v in ((-.95, .95), (.95, .95), (.95, -.95), (-.95, -.95))], 13.5, (x, ye + s * .1, 12.2), H); B.pyramide([(x + u, ye + s * .3 + v) for u, v in ((-.95, .95), (.95, .95), (.95, -.95), (-.95, -.95))], 20.4, (x, ye + s * .3, 25.6), H, .12)
    # ---- Chor mit Kapellenkranz ----
    c = np.array([16.6, ym]); R = 6.4; A = np.linspace(-pi / 2, pi / 2, 6); hoch_ = [tuple(c + R * np.array([math.cos(a), math.sin(a)])) for a in A][::-1]
    B.zug([(xE, yS - .1)] + hoch_[1:-1] + [(xE, yN + .1)], 0, zt + .6, D, lambda i, L: [bogenfries(zt - .8, .2, L - .2, .9), ges(zt + .4)] + ([mass(L / 2, 10.6, 1.9, 5.8, 2, H, 'hi')] if 0 < i < 4 or L < 8 else []), False)
    Q = [(xE, yS + .3)] + [tuple(c + (R + .5) * np.array([math.cos(a), math.sin(a)])) for a in A[::-1][1:-1]] + [(xE, yN - .3)]; sp = (xE - .2, ym, zf)
    for a, b in zip(Q, Q[1:]): B.f([(*a, zt + .4), (*b, zt + .4), sp], S); B.leiste([(*b, zt + .4), sp], .3, .12, 'blei', (1, 0, 1))
    B.fahne(xE - .2, ym, zf, 2.6, 'gold', True)
    for a in np.linspace(-pi / 2 + .32, pi / 2 - .32, 5):
        d = np.array([math.cos(a), math.sin(a)]); t = np.array([-d[1], d[0]]); m = c + d * 8.6; K = [m - d * 2.4 + t * 2.1, m + d * 1. + t * 2.1, m + d * 2.7 + t * .95, m + d * 2.7 - t * .95, m + d * 1. - t * 2.1, m - d * 2.4 - t * 2.1]
        B.zug([tuple(p) for p in K][1:5] if 0 else [tuple(p) for p in K], 0, 8.6, D, lambda i, L: [ges(1.4), ges(8.4), bogenfries(7.5, .15, L - .15, .8)] + ([mass(L / 2, 2.7, 1.05, 4.6, 1, H)] if i in (1, 2, 3) else [])); B.pyramide([tuple(p + (p - m) / np.linalg.norm(p - m) * .35) for p in K], 8.6, (*(m - d * .3), 13.2), S, 0.)
        for p in K[1:5]: n = p - m; B.strebe(*p, n, .7, [(0, 3., .9), (3., 6.6, .55)], D, H); fiale(B, *(p + n / np.linalg.norm(n) * .3), 7., .55, 2.6, H)
    # ---- Westturm ----
    x0, x1, y0, y1 = -23.6, -14.2, -5.2, 4.2; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; m = (x1 - x0) / 2; zg = 31.; zo = 44.
    B.zug(E, 0, zg, D, lambda i, L: [ges(1.4), ges(5.2), ges(15.), ges(22.6), ges(zg - .2), bogenfries(zg - 1.4, .4, L - .4)] + ([rose(m, 19., 4.6, 12, H, 'hi'), bogen(m, 16.2, 5., 5.4, .3, 'b')] if i == 3 else [mass(m, 16.4, 2.2, 5.2, 2, H), mass(m, 7., 2., 6.4, 2, H)]) + [auf(m + k * 1.5, 24., .9, 4.8, 'dark', 'g') for k in (-1, 0, 1)] + [bogen(m + k * 1.5, 23.9, .9, 4.9, .2, 'g') for k in (-1, 0, 1)])
    B.prisma(E, zg - .2, zg + .12, H); e = .55; G = [(x0 + e, y1 - e), (x1 - e, y1 - e), (x1 - e, y0 + e), (x0 + e, y0 + e)]
    B.zug(G, zg, zo, D, lambda i, L: [q for k in (-1, 1) for q in lam(L / 2 + k * 1.75, zg + 1.4, 1.7, 9.4, 'g') + bogen(L / 2 + k * 1.75, zg + 1.2, 1.7, 9.6, .3, 'g')] + [ges(zo - .2), bogenfries(zo - 1.2, .3, L - .3)])
    B.prisma([(x0 + .1, y0 + .1), (x1 - .1, y0 + .1), (x1 - .1, y1 - .1), (x0 + .1, y1 - .1)], zo - .1, zo + .12, H)
    for i, (px, py) in enumerate(E):
        ux, uy = np.sign(px - cx), np.sign(py - cy); B.strebe(px - ux * .7, py, (0, uy), 1.2, [(0, 5.2, 1.6), (5.2, 15., 1.2), (15., 29., .8)], D, H); B.strebe(px, py - uy * .7, (ux, 0), 1.2, [(0, 5.2, 1.6), (5.2, 15., 1.2), (15., 29., .8)], D, H)
        q = (px - ux * .35, py - uy * .35); O = B.ecke(*q, 1.05)[::-1]; B.zug(O, zg - 1.2, zo + 1.2, D, lambda j, L: [ges(zo + 1.), ges(zg + 6.)] + ([auf(L / 2, zg + 8., .38, 4., 'dark', 'g')] if j % 2 else [])); B.pyramide(B.ecke(*q, 1.05), zo + 1.2, (*q, zo + 7.8), H, .12); konsole(B, B.ecke(*q, 1.05), zg - 1.2, (*(np.array(q) - [ux * .5, uy * .5]), zg - 3.), H)
    for i in range(4):         # Giebel über den Schallöffnungen
        a, b = np.array(G[i]), np.array(G[(i + 1) % 4]); n = np.array([-(b - a)[1], (b - a)[0]]); n = n / np.linalg.norm(n); n = n if (a + b) @ n / 2 - np.array([cx, cy]) @ n > 0 else -n; u = (b - a) / np.linalg.norm(b - a); mm = (a + b) / 2 + n * .2; w = 2.7; B.giebel(tuple(mm - u * w), tuple(mm + u * w), zo - .3, zo - .2, zo + 5.4, D, [fen(w, zo + .8, 1.7, 1.7, 'o', 1, 1, H)]); P1, P2 = mm - u * w, mm + u * w; ortgang(B, (*P1, zo - .2), (*mm, zo + 5.7), (*P2, zo - .2), .4, .3, H, (*n, 0))
        for k, p in ((0, P1), (1, P2)): B.f([(*p, zo - .2), (*(p - n * 2.4), zo - .2), (*(mm - n * 2.4), zo + 5.5), (*mm, zo + 5.5)], S)
    r0 = 3.85; zt_ = 70.4; B.dreh(cx, cy, [(zo - .2, r0 + .15), (zo + .6, r0), (zt_ - 1.2, .16), (zt_ - .9, .42), (zt_ - .6, .16)], 'dh', 8)
    for i in range(8):          # Helm: Rippen mit Krabben, durchbrochene Schlitze
        a = pi / 8 + i * pi / 4; f = 1 / math.cos(pi / 8); P = lambda t, d=0.: (cx + (r0 * (1 - t) * f + d) * math.cos(a), cy + (r0 * (1 - t) * f + d) * math.sin(a), zo + .6 + (zt_ - zo - 1.8) * t); B.leiste([P(0), P(.99)], .3, .2, H, (math.cos(a), math.sin(a), .15))
        for t in np.linspace(.08, .9, 12): p = P(t, .2); B.kasten(p[0] - .13, p[1] - .13, p[2], .26, .26, .42, H)
        a2 = i * pi / 4
        for t in (.16, .32, .48, .62): r = r0 * (1 - t) + .04; z = zo + .6 + (zt_ - zo - 1.8) * t; w = .32 * (1 - t) + .08; v = np.array([-math.sin(a2), math.cos(a2)]); o = np.array([cx, cy]) + r * np.array([math.cos(a2), math.sin(a2)]); r2 = r0 * (1 - t - .06) + .04; o2 = np.array([cx, cy]) + r2 * np.array([math.cos(a2), math.sin(a2)]); B.f([(*(o - v * w), z), (*(o + v * w), z), (*(o2 + v * w * .8), z + 1.5), (*(o2 - v * w * .8), z + 1.5)], 'dark')
    B.fahne(cx, cy, zt_ - .4, 1.7, 'gold', True)
    # ---- Westvorhalle ----
    xv = -30.; w0, w1 = -5., 4.; m = (w1 - w0) / 2; ze, zg = 9.4, 17.2
    B.giebel((xv, w0), (xv, w1), 0, ze, zg, D, [ges(1.4, 0, m - 3.), {'c': 'dark', 's': [{'p': [(m + x, .2 + y) for x, y in _bog(4.6, 8.4)]}]}, bogen(m, .2, 4.6, 8.4, .3, 'g'), bogen(m, .2, 4.6, 8.4, .75, 'g'), bogen(m, .2, 4.6, 8.4, 1.2, 'g'), rose(m, 12.4, 2.6, 8, H, 'dim'), tuer(m - .95, .3, 1.5, 3.6, 'g'), tuer(m + .95, .3, 1.5, 3.6, 'g')])
    for y, p, q in ((w1, (xv, w1), (x0, w1)), (w0, (x0, w0), (xv, w0))): B.wand(p, q, 0, ze, D, [ges(1.4), mass(3.2, 2.6, 2.4, 5.4, 2, H)])
    for k, y in ((-1, w0 - .4), (1, w1 + .4)): dz = (zg - ze) / m; B.f([(xv + .1, y, ze - .4 * dz), (x0, y, ze - .4 * dz), (x0, (w0 + w1) / 2, zg), (xv + .1, (w0 + w1) / 2, zg)], S)
    ortgang(B, (xv - .1, w0 - .4, ze - .5), (xv - .1, (w0 + w1) / 2, zg + .5), (xv - .1, w1 + .4, ze - .5), .6, .4, H, (-1, 0, 0)); B.fahne(xv, (w0 + w1) / 2, zg + .3, 1.6, H, True)
    for y in (w0, w1): B.strebe(xv, y, (-1, 0), 1.3, [(0, 5., 1.5), (5., 8.6, .9)], D, H); B.zug(B.ecke(xv + .2, y, .85)[::-1], 8.6, 13.4, D, lambda j, L: [ges(13.2)] + ([auf(L / 2, 10., .32, 2.2, 'dark', 'g')] if j % 2 else [])); B.pyramide(B.ecke(xv + .2, y, .85), 13.4, (xv + .2, y, 17.6), H, .1); konsole(B, B.ecke(xv + .2, y, .85), 8.6, (xv + .4, y, 7.2), H)
def _bog(w, h):
    import modell; return modell._bo(w, h, 'g')
