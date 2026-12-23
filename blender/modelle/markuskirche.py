# Markuskirche (Hehl, 1902–06): Sandstein, neuromanisch-gotisch, Turm mit Kupferhelm; Grundriss/Höhen LGLN, Gliederung nach Luftaufnahmen
from modell import *
KIRCHE = 1; BLICK = -.6
def bau(B):
    B.system(0, 0, -pi / 4); D, H, S, K = 'hs', 'sg', 'sf', 'cu'; u0, u1, vS, vN, zf = -14.8, 12.8, 8.2, -13.6, 27.4
    gross = lambda m, z, w, h: [*mass(m, z, w, h, 3, H, 'hi', .16, 'b'), *bogen(m, z, w, h, .35), *bogen(m, z, w, h, .75)]
    # Hauptdach und Giebel
    zS, zN = 16.2, 14.6; B.f([(u0, vS + .4, zS - .4), (u1, vS + .4, zS - .4), (u1, 0, zf), (u0, 0, zf)], S); B.f([(u1, vN - .4, zN - .4), (u0, vN - .4, zN - .4), (u0, 0, zf), (u1, 0, zf)], S); B.leiste([(u0, 0, zf), (u1, 0, zf)], .4, .16, S)
    L = vS - vN
    B.wand((u0, vN), (u0, vS), 0, zf, D, [ges(1.2), ges(6.), ges(14.)], [(0, zf - zN), (-vN, 0), (L, zf - zS), (L, zf), (0, zf)]); B.wand((u1, vS), (u1, vN), 0, zf, D, [ges(1.2), ges(6.), ges(14.)], [(0, zf - zS), (vS, 0), (L, zf - zN), (L, zf), (0, zf)])
    for u, s in ((u0, -1), (u1, 1)): B.leiste([(u + s * .1, vS + .5, zS - .3), (u + s * .1, 0, zf + .3), (u + s * .1, vN - .5, zN - .3)], .9, .35, K, (s, 0, 0)); B.leiste([(u + s * .3, vS + .3, zS - 1.), (u + s * .3, 0, zf - .5), (u + s * .3, vN - .3, zN - 1.)], .4, .25, H, (s, 0, 0))
    B.fahne(u1, 0, zf + .3, 2.2, 'iron', True); B.fahne(u0, 0, zf + .3, 1.6, 'iron', True)
    # Nordseite: drei Joche mit abgewalmten Zwerchdächern
    e = (u1 - u0) / 3; B.wand((u1, vN), (u0, vN), 0, zN, D, [ges(1.2), ges(5.4), ges(6.), *[t for i in range(3) for t in gross(e * (i + .5), 6.8, 5.2, 6.8) + [q for k in (-1.7, 0, 1.7) for q in fen(e * (i + .5) + k, 2., 1., 2.6, 'b', 1, 3, H) + bogen(e * (i + .5) + k, 2., 1., 2.6, .16)]], bogenfries(zN - 1.1, .3, u1 - u0 - .3, .8)])
    for i in range(3):
        c = u0 + e * (i + .5); a, b = c - e / 2, c + e / 2; g = 21.6; vi = -(zf - g) / ((zf - zN) / -vN); w = -9.2; B.f([(a, vN - .4, zN - .3), (c, w, g), (c, vi, g)], S); B.f([(b, vN - .4, zN - .3), (c, vi, g), (c, w, g)], S); B.f([(b, vN - .5, zN - .4), (a, vN - .5, zN - .4), (c, w, g)], S); B.leiste([(c, w, g), (c, vi, g)], .3, .12, S); [B.leiste([(x, vN - .4, zN - .3), (c, w, g)], .24, .1, S, (0, -1, 1)) for x in (a, b)]; B.gaube((c, -12.3, 16.6), (0, -1), 1.1, 1., 1.4, 'holz', S)
    for i in range(4): B.strebe(u0 + e * i + (.5 if i == 0 else -.5 if i == 3 else 0), vN, (0, -1), 1.3, [(0, 6., 1.7), (6., 11.6, 1.1)], D, H)
    # Südseite: zwei Zwerchgiebel, dazwischen der Turm
    for a, b in ((u0, -5.2), (5., u1)):
        c = (a + b) / 2; l = b - a; g = 21.8; zz = 14.; B.giebel((a, vS), (b, vS), 0, zz, g, D, [ges(1.2), ges(5.4), ges(6.), *[q for k in (-2.4, -.8, .8, 2.4) for q in fen(l / 2 + k * .85, 6.8, .95, 3.4, 'b', 1, 3, H, 'hi') + bogen(l / 2 + k * .85, 6.8, .95, 3.4, .14)], *rose(l / 2, 13.8, 3.9, 10, H), *lin([(l / 2 + 2.3 * math.cos(w), 13.8 + 2.3 * math.sin(w)) for w in np.linspace(0, 2 * pi, 30)[:-1]], True), *bogen(l / 2, 6.6, 4.6, 9.7, .3), *fen(l / 2 - 1.2, 2.2, 1., 2.4, 'b', 1, 2, H), *fen(l / 2 + 1.2, 2.2, 1., 2.4, 'b', 1, 2, H), *auf(l / 2, 18.4, .6, 1.4, 'dark', 'b')])
        vi = (zf - g) / ((zf - zS) / vS); [B.f([(x, vS + .3, zz), (c, vS + .3, g), (c, vi, g), (x, max(vi, (zf - zz) / ((zf - zS) / vS)), zz)][::k], S) for x, k in ((a, 1), (b, -1))]; B.leiste([(c, vS, g), (c, vi, g)], .3, .12, S); B.leiste([(a - .2, vS + .1, zz - .2), (c, vS + .1, g + .3), (b + .2, vS + .1, zz - .2)], .8, .35, K, (0, 1, 0)); B.leiste([(a, vS + .25, zz - .7), (c, vS + .25, g - .3), (b, vS + .25, zz - .7)], .35, .2, H, (0, 1, 0))
        for x in (a + .5, b - .5): B.strebe(x, vS, (0, 1), 1.1, [(0, 6., 1.5), (6., 11.6, 1.)], D, H)
    # ---- Westbau mit Hauptportal ----
    a, b, x = -6.4, 5., -19.2; m = (a + b) / 2; l = b - a; B.giebel((x, a), (x, b), 0, 14.4, 22.4, D, [ges(1.2), ges(14.2), auf(l / 2, 6.6, 6.2, 7.8, 'dq', 'b'), *feld(l / 2, 7.4, 4.6, 6.2, 'mos', H, 'b'), *bogen(l / 2, 6.6, 6.2, 7.8, .35), *bogen(l / 2, 6.6, 6.2, 7.8, .8), *tuer(l / 2, .4, 3., 5., 'b', 'holz'), *[t for k in (.3, .65, 1.) for t in bogen(l / 2, .4, 3., 5., k)], *[q for k in (-1.1, 0, 1.1) for q in fen(l / 2 + k, 16., .7, 2.4 + (.6 if k == 0 else 0), 'b', 1, 3, H)], *[q for k in (-4.4, 4.4) for q in fen(l / 2 + k, 8., .7, 3., 'b', 1, 3, H)]]); B.wand((u0, a), (x, a), 0, 14.4, D, [ges(1.2), ges(14.2)]); B.wand((x, b), (u0, b), 0, 14.4, D, [ges(1.2), ges(14.2)])
    [B.f([(x - .3, v, 14.2), (x - .3, m, 22.6), (u0, m, 22.6), (u0, v, 14.2)][::k], S) for v, k in ((a - .3, -1), (b + .3, 1))]; B.leiste([(x - .1, a - .4, 14.1), (x - .1, m, 22.9), (x - .1, b + .4, 14.1)], .8, .35, K, (-1, 0, 0)); B.leiste([(x - .1, m, 22.6), (u0, m, 22.6)], .3, .12, S); B.fahne(x, m, 22.8, 1.4, 'iron', True)
    for v in (a + .5, b - .5): B.strebe(x, v, (-1, 0), 1.1, [(0, 6., 1.5), (6., 11., 1.)], D, H)
    B.kasten(-17.6, -9.4, 0, 3., 3., 18.8, D); B.pyramide([(-17.9, -6.1), (-14.3, -6.1), (-14.3, -9.7), (-17.9, -9.7)], 18.8, (-16.1, -7.9, 24.6), S, .1); [B.leiste([(-17.7, v, z), (-14.6, v, z)], .3, .2, H, (0, -1, 0)) for v in (-9.4,) for z in (6., 14.2, 18.5)]; B.leiste([(-17.6, -9.4, 18.5), (-17.6, -6.4, 18.5)], .3, .2, H, (-1, 0, 0))
    O = B.ecke(-19.4, -11.2, 2.3)[::-1]; B.zug(O, 0, 7.6, D, lambda i, q: [ges(1.), ges(7.3), *fen(q / 2, 2.6, .8, 3., 'b', 1, 3, H)]); B.pyramide(B.ecke(-19.4, -11.2, 2.3), 7.6, (-19.4, -11.2, 13.), S, .3); B.kasten(-19.4, -12.4, 0, 4.8, 3.4, 6.4, D, S)
    q = [(-19.4, 9.4), (-15., 9.4), (-15., 5.), (-19.4, 5.)]; [B.loch(q[i], q[(i + 1) % 4], 0, [(0, 0), (4.4, 0), (4.4, 5.2), (0, 5.2)], [oeff(2.2, 0, 2.6, 3.9, 'b')], .5, D) for i in range(4)]; B.pyramide([(-19.4, 9.4), (-15., 9.4), (-15., 5.), (-19.4, 5.)], 5.2, (-17.2, 7.2, 10.2), S, .4)
    # ---- Chor ----
    CH = [(u1, 6.6), (17., 6.6), (21., 3.), (21., -3.), (17., -6.6), (u1, -6.6)]; zc = 14.4; B.zug(CH, 0, zc, D, lambda i, q: [ges(1.2), ges(5.4), ges(zc - .2), bogenfries(zc - 1., .2, q - .2, .7), *mass(q / 2, 6.4, 2.1, 6., 2, H, 'hi', .13, 'b'), *bogen(q / 2, 6.4, 2.1, 6., .35), *fen(q / 2, 2.4, .8, 2., 'b', 1, 2, H)], False)
    sp = (15.4, 0, 22.4); Q = [(*(np.array(p) + (np.array(p) - [15.4, 0]) / math.dist(p, (15.4, 0)) * .45), zc - .3) for p in CH]; Q[0], Q[-1] = (u1, 7.1, zc - .3), (u1, -7.1, zc - .3); B.f([Q[0], Q[1], sp, (u1, 0, 22.4)], S); B.f([Q[4], Q[5], (u1, 0, 22.4), sp], S); [B.f([Q[i], Q[i + 1], sp], S) for i in (1, 2, 3)]; [B.leiste([Q[i], sp], .26, .1, S, (1, 0, 1)) for i in range(1, 5)]
    for p in CH[1:-1]: B.strebe(*p, np.array(p) - [15., 0], .95, [(0, 5.6, 1.4), (5.6, 10.6, .95)], D, H)
    O = B.ecke(20.4, 7.6, 3.4)[::-1]; B.zug(O, 0, 4.8, D, lambda i, q: [ges(1.), ges(4.6), *fen(q / 2, 1.8, .9, 2., 'b', 2, 2, H), *bogen(q / 2, 1.8, .9, 2., .16)]); B.pyramide(B.ecke(20.4, 7.6, 3.4), 4.8, (20.4, 7.6, 7.8), S, .35)
    B.zug([(24.6, -6.), (25.4, -9.), (24., -12.4), (16., -12.6), (13., -12.6), (13., -6.), (17, -5.4)], 0, 5.8, D, lambda i, q: [ges(1.), ges(5.6), *([t for t in reihe(max(1, int(q / 2.6)), 1.9, 1., 2.4, 'b', .6, nx=2, nz=3, r=H)(q)])]); c = (19., -9.2, 9.2); P = [(24.9, -5.8, 5.6), (25.9, -9., 5.6), (24.3, -12.9, 5.6), (13., -13., 5.6), (13., -5.8, 5.6)]; B.f([P[0], c, P[1]], S); B.f([P[1], c, P[2]], S); B.f([P[2], c, (15., -9.2, 9.2), P[3]], S); B.f([P[3], (15., -9.2, 9.2), P[4]], S); B.f([P[4], (15., -9.2, 9.2), c, P[0]], S)
    B.dreh(12.8, 10.4, [(0, 1.5), (1., 1.5), (1.1, 1.35), (10.2, 1.35), (10.4, 1.6), (10.8, 1.6)], D); B.dreh(12.8, 10.4, [(10.8, 1.7), (11.6, 1.3), (12.6, .8), (13.8, .05)], K); [B.kasten(12.8 + 1.33 * math.cos(w) - .2, 10.4 + 1.33 * math.sin(w) - .2, z, .4, .4, 1.4, 'dark') for z, w in ((3., 1.), (6., 1.6), (8., .6))]
    # ---- Turm ----
    cx, cy, h = -1.6, 11.6, 4.8; E = lambda q: [(cx - q, cy + q), (cx + q, cy + q), (cx + q, cy - q), (cx - q, cy - q)]; zg = 29.6
    def tw(i, l):
        m = l / 2; t = [ges(1.2), ges(6.), ges(15.), ges(22.6), ges(zg - .2), bogenfries(zg - 1.3, .2, l - .2, .8)] + [q for k in (-1.1, 1.1) for q in fen(m + k, 24.2, 1., 3.2, 'b', 1, 3, H, 'dim') + bogen(m + k, 24.2, 1., 3.2, .2)] + fen(m, 17.2, .8, 3., 'b', 1, 3, H) + bogen(m, 17.2, .8, 3., .2)
        return t + ([*tuer(m, .3, 2.6, 5., 'b', 'holz'), *[q for k in (.3, .65, 1.) for q in bogen(m, .3, 2.6, 5., k)], *mass(m, 7.6, 2., 5.4, 2, H, 'hi', .13, 'b'), *bogen(m, 7.6, 2., 5.4, .35)] if i == 0 else [*fen(m, 8., 1., 4., 'b', 1, 4, H), *bogen(m, 8., 1., 4., .25)])
    B.zug(E(h), 0, zg, D, tw)
    for px, py in E(h):
        for n in ((np.sign(px - cx), 0), (0, np.sign(py - cy))): B.strebe(px - (n[1] != 0) * np.sign(px - cx) * .65, py - (n[0] != 0) * np.sign(py - cy) * .65, n, 1.2, [(0, 6., 1.7), (6., 15., 1.2), (15., 23.6, .7)], D, H)
        fiale(B, px - np.sign(px - cx) * .6, py - np.sign(py - cy) * .6, zg, 1.3, 5.2, H)
    B.prisma(E(h + .35), zg, zg + .5, H); r = 3.75; z1 = 44.4
    O = B.ecke(cx, cy, r)[::-1]; B.zug(O, zg, z1, D, lambda i, l: [ges(31.4), ges(37.8), ges(38.4), ges(z1 - .2), *lam(l / 2, 32., 1.5, 4.9, 'b'), *bogen(l / 2, 32., 1.5, 4.9, .25), *auf(.14, 31.4, .3, 12.8, H), *auf(l - .14, 31.4, .3, 12.8, H), *([*lam(l / 2, 39., .7, 2.6, 'b')] if i % 2 else [])])
    for i in range(8): w = pi / 8 + i * pi / 4; f_ = 1 / math.cos(pi / 8) * (r + .1); B.dreh(cx + f_ * math.cos(w), cy + f_ * math.sin(w), [(31.6, .4), (36.4, .36), (36.7, .5), (37.2, .5)], H, 8)
    for i in range(8):          # Giebelkranz, in den Hauptrichtungen Uhr
        w = i * pi / 4; n = np.array([math.cos(w), math.sin(w)]); t = np.array([-n[1], n[0]]); c = np.array([cx, cy]) + n * (r + .12); b = 1.6; g0, g1 = c - t * b, c + t * b; g0, g1 = (g0, g1) if np.cross(np.array([*(g1 - g0), 0]), [0, 0, 1.])[:2] @ n < 0 else (g1, g0)
        g0, g1 = (g1, g0) if (-(g1 - g0)[1] * n[0] + (g1 - g0)[0] * n[1]) < 0 else (g0, g1); B.wand(g0, g1, z1 - 3.2, z1 + 2.6, H, [], [(0, 2.6), (b, 0), (2 * b, 2.6), (2 * b, 5.8), (0, 5.8)]); B.leiste([(*g0, z1), (*c, z1 + 2.8), (*g1, z1)], .4, .3, K, (*n, 0)); [B.f([(*(c + t * k * b), z1), (*c, z1 + 2.7), (*(c - n * 2.6), z1 + 2.7)][::q], 'hb') for k in (-1, 1) for q in (1, -1)]
        if i % 2 == 0: B.uhr((*(c + n * .06), z1 - .9), (*n, 0), 1.35, 'uhrg', True, 'gold')
    B.dreh(cx, cy, [(z1, r + .25), (z1 + .4, r + .2), (z1 + 6, 2.75), (69.2, .12)], 'kbr', 8); [B.leiste([(cx + q * math.cos(pi / 8 + i * pi / 4) / math.cos(pi / 8), cy + q * math.sin(pi / 8 + i * pi / 4) / math.cos(pi / 8), z) for z, q in ((z1 + .4, r + .2), (z1 + 6, 2.75), (69.2, .12))], .16, .12, 'kbr', (math.cos(pi / 8 + i * pi / 4), math.sin(pi / 8 + i * pi / 4), .2)) for i in range(8)]
    B.fahne(cx, cy, 69., 2.6, 'gold', True); B.system()
