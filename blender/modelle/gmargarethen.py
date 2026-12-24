# Margarethenkirche Gehrden (Turm 13. Jh., Langhaus gotisch, Südschiff 1909): Grundriss OSM, Höhen und Dachformen LGLN (LoD2, DOM1, Luftbild), Gliederung nach Fotos (Wikimedia Commons, gehrdener-ansichten.de)
# Ohne Foto-Beleg: Fenster der Nordseite, der Sakristei und der Ostwand
from modell import *
from modell import _bo
KIRCHE = 1; BLICK = 3.9
T, Q, N, P, D, K = 'rst', 'dh', 'dq', 'plg', 'tl', 'kbr'
X0, X1, YN, YS = -16.9, -7., -7.3, 3.9; YM = (YN + YS) / 2; ZT, ZF = 17., 24.4
def spitzfries(z, u0, u1, w=.62, h=.5):       # Fries aus kleinen Spitzbögen
    n = max(1, round((u1 - u0) / w)); w = (u1 - u0) / n; r = lin([(u0, z + h + .14), (u1, z + h + .14)])
    for i in range(n): a = u0 + w * i; r += lin([(a + .04, z), (a + .06, z + h * .45), (a + w * .25, z + h * .82), (a + w / 2, z + h), (a + w * .75, z + h * .82), (a + w - .06, z + h * .45), (a + w - .04, z)])
    return r
def paar(u, z, w=.72, h=2.15, e=.98): return [t for s in (-1, 1) for t in auf(u + s * e / 2, z - .02, w + .26, h + .17, 'sg', 'b') + lam(u + s * e / 2, z, w, h, 'b')] + auf(u, z - .22, 2 * e + .3, .2, 'sg')
def fenster(u, z, w, h, n=2): return auf(u, z - .02, w + .5, h + .3, 'sg', 'g') + mass(u, z, w, h, n, 'dh', 'hi') + auf(u, z - .26, w + .7, .24, 'sg')
def ecken(L, z0, z1, m='sg', s_=(0, 1)): return [q for s in s_ for i in range(int((z1 - z0) / .5)) for w in [.85 if i % 2 else .5] for q in auf(w / 2 if s == 0 else L - w / 2, z0 + .02 + i * .5, w, .46, m)]
def geschosse(L, unten=True):      # Lisenen und Spitzbogenfriese der beiden unteren Geschosse
    t = []
    for z0, z1 in ((1.2, 5.6), (6.2, 11.)):
        if z0 < 5 and not unten: continue
        t += [q for u in (.45, L - .45) for q in auf(u, z0, .9, z1 - z0, 'sg')] + spitzfries(z1 - .7, .9, L - .9)
    return t + auf(L / 2, 5.6, L, .2, 'sg') + auf(L / 2, 11., L, .22, 'sg')
def turm(B):
    # Wände: Westen (über dem Portal), Süden, Osten, Norden
    L = YS - YN; m = L / 2; zp = 5.45
    B.wand((X0, YN), (X0, YS), zp, ZT, T, [geschosse(L, False), paar(m - 2.2, 12.7), paar(m + 2.2, 12.7), *[auf(u, 6.2, .9, 4.8, 'sg') for u in (.45, L - .45)]])
    B.wand((X0, YS), (X1, YS), 0, ZT, T, [lambda l: [geschosse(l), paar(l / 2 - 1.45, 12.7), paar(l / 2 + 1.45, 12.7), auf(l * .62, 1.55, 1.15, 1.95, 'sg'), fen(l * .62, 1.7, .8, 1.6, 'r', 2, 3, 'iron', 'off'), fen(l / 2, 7.6, .26, 1.2, 'r', 1, 1, 'dh', 'off')]])
    B.wand((X1, YS), (X1, YN), 0, ZT, T, [lambda l: [auf(l / 2, 11., l, .22, 'sg')]])
    B.wand((X1, YN), (X0, YN), 0, ZT, T, [lambda l: [geschosse(l), paar(l / 2 - 1.45, 12.7), paar(l / 2 + 1.45, 12.7), fen(l / 2, 7.6, .26, 1.2, 'r', 1, 1, 'dh', 'off')]])
    portal(B, L, m, zp)
    for y in (YN, YS - .9): B.kasten(X0 - .05, y, 1.1, .1, .9, 4.5, 'sg', 'sg')
    n = 15; w = (L - 1.8) / n; B.leiste([(X0, YN + .9, 5.5), (X0, YS - .9, 5.5)], .14, .1, 'sg', (-1, 0, 0))
    for i in range(n): a = YN + .9 + w * i; B.leiste([(X0, a + q * w, 4.88 + z) for q, z in ((.07, 0), (.1, .23), (.26, .41), (.5, .5), (.74, .41), (.9, .23), (.93, 0))], .14, .1, 'sg', (-1, 0, 0))
    # profilierter Sockel, vor dem Portal unterbrochen
    for a, b, c, d in ((X0 - .3, YN - .3, X1, YN + .1), (X0 - .3, YS - .1, X1 - .05, YS + .3), (X0 - .3, YN - .3, X0 + .1, YM - 2.05), (X0 - .3, YM + 2.05, X0 + .1, YS + .3)):
        B.kasten(a, b, 0, c - a, d - b, .72, 'dh', 'dh'); e = .13; B.kasten(a + e, b + e, .7, c - a - 2 * e, d - b - 2 * e, .28, 'sg', 'sg'); e = .2; B.kasten(a + e, b + e, .96, c - a - 2 * e, d - b - 2 * e, .22, 'dh', 'dh')
    # Treppengiebel, verputzt
    zu = 16.35; st = 1.6; b0 = .95; e = (5.72 - b0) / 5; H = []
    for i in range(6): H.append((b0 + e * i, 25.95 - st * i))
    U = [(-H[-1][0], zu)] + [p for i in range(5, -1, -1) for p in ((-H[i][0], H[i + 1][1] if i < 5 else zu), (-H[i][0], H[i][1]))]; U = [U[0]] + U[2:]; U += [(-x, z) for x, z in U[::-1]]; zo = 25.95
    for x, r in ((X0 - .1, -1), (X1 + .1, 1)):
        a, b = ((x, YM - 5.9), (x, YM + 5.9)) if r < 0 else ((x, YM + 5.9), (x, YM - 5.9)); F = [(5.9 + u, zo - z) for u, z in U]
        tl = [fen(5.9 - 1.85, 19.75, .34, .95, 'b', 1, 1, 'dh', 'off'), fen(5.9 + 1.85, 19.75, .34, .95, 'b', 1, 1, 'dh', 'off')] + ([] if r < 0 else [fen(5.9, 20., .5, 1.2, 'b', 1, 1, 'dh', 'off')])
        B.wand(a, b, zu, zo, P, tl, F); d = .8; B.loch(tuple(np.array(a) - (r * .06, 0)), tuple(np.array(b) - (r * .06, 0)), zu, [(5.9 + u, z - zu) for u, z in U], [], d, P)
        x0, x1 = sorted((x + r * .12, x - r * (d + .14)))
        for i, (h, z) in enumerate(H):
            for s in ((1, -1) if i else (0,)): y0, y1 = (YM - h - .1, YM + h + .1) if not i else sorted((YM + s * (H[i - 1][0] - .04), YM + s * (h + .1))); B.kasten(x0, y0, z - .02, x1 - x0, y1 - y0, .13, 'sf', 'sf', 'sf')
        B.kasten(x0 + .03, YM - 5.82, zu - .12, x1 - x0 - .06, 11.64, .14, 'sg', 'sg', 'sg')
        if r < 0: B.uhr((x - .06, YM, 21.55), (-1, 0, 0), .95, 'dark')
    B.sattel(X0 + .55, X1 - .55, YN, YS, ZT + .05, ZF, D, .32)
    for y in (YN, YS): s = 1 if y > 0 else -1; B.kasten(X0 + .72, min(y, y + s * .2), ZT - .32, X1 - X0 - 1.44, .2, .3, 'holz', 'holz', 'holz')
    reiter(B, (X0 + X1) / 2, YM)
def portal(B, L, m, zp):       # Stufenportal mit zwei romanischen Säulen, Bogenfeld mit segnendem Christus, zweiflüglige Tür
    a, b = (X0, YN), (X0, YS); O = lambda w, h: [(m + x, z) for x, z in _bo(w, h, 'b')]; w = lambda e: ((X0 + e, YN), (X0 + e, YS))
    B.loch(*w(0), 0, [(0, 0), (L, 0), (L, zp), (0, zp)], [O(3.3, 4.75)], .4, T)
    B.loch(*w(.38), 0, [(m - 2.3, 0), (m + 2.3, 0), (m + 2.3, zp), (m - 2.3, zp)], [O(2.6, 4.4)], .4, 'sg'); B.loch(*w(.76), 0, [(m - 2.1, 0), (m + 2.1, 0), (m + 2.1, zp - .3), (m - 2.1, zp - .3)], [O(2.2, 4.2)], .24, 'dh')
    B.wand((X0 + .98, YM - 1.6), (X0 + .98, YM + 1.6), 0, 4.8, 'sg', [auf(1.6, .3, 1.86, 2.72, 'holz'), auf(1.6, 3.02, 2.2, .16, 'dh')])
    x = X0 + .92
    for s in (-1, 1):
        f = YM + s * .47; B.kasten(x - .05, f - .42, .34, .07, .84, 2.62, 'hb', 'hb')
        for z, h in ((.5, .62), (1.25, .62)): B.kasten(x - .09, f - .3, z, .06, .6, h, 'holz', 'holz')
        B.f([(x - .07, f + q, z) for q, z in ((-.22, 2.02), (.22, 2.02), (.22, 2.45), (0, 2.78), (-.22, 2.45))], 'iron'); B.dreh(x - .09, YM + s * .12, [(1.45, .02), (1.5, .05), (1.55, .02)], 'gold', 6)
        # Säulen in der Stufe, Kämpfer
        y = YM + s * 1.47; k = X0 + .2; B.kasten(k - .22, y - .22, 0, .44, .44, .42, 'dh', 'dh'); B.dreh(k, y, [(.42, .2), (.5, .21), (.56, .15), (.62, .17), (.68, .13), (2.68, .125), (2.72, .16), (2.8, .13), (3.02, .22), (3.08, .24)], 'sg', 12); B.kasten(k - .27, y - .27, 3.06, .54, .54, .16, 'sg', 'sg', 'sg'); B.kasten(X0 + .36, min(YM + s * 1.08, YM + s * 1.4), 3.02, .5, .32, .16, 'sg', 'sg', 'sg')
    B.leiste([(X0 + .2, YM + 1.47 * math.cos(t), 3.12 + 1.47 * math.sin(t)) for t in np.linspace(0, pi, 21)], .22, .2, 'sg', (-1, 0, 0)); B.leiste([(X0 - .02, YM + 1.85 * math.cos(t), 3.1 + 1.85 * math.sin(t)) for t in np.linspace(0, pi, 23)], .2, .1, 'sg', (-1, 0, 0))
    # Bogenfeld: Laubkranz, Christus, zwei Rosetten
    e = X0 + .9; Y = lambda q: YM + q
    for i, t in enumerate(np.linspace(.18, pi - .18, 13)): r = .84; B.dreh(e + .02, Y(r * math.cos(t)), [(3.24 + r * math.sin(t) - .1, .02), (3.24 + r * math.sin(t), .11), (3.24 + r * math.sin(t) + .1, .02)], 'dh', 7)
    plastik(B, 'figur', e, YM, 3.2, .74, (-1, 0), 'dh')
    for s in (-1, 1): B.dreh(e + .04, Y(s * .46), [(3.42, .02), (3.5, .1), (3.58, .02)], 'dh', 8)
    B.kasten(X0 - .75, YM - 1.75, 0, 1.2, 3.5, .14, 'dh', 'dh'); B.kasten(X0 - .4, YM - 1.6, .12, 1.4, 3.2, .14, 'dh', 'dh')
def reiter(B, x, y):       # Dachreiter, braunes Metall: je zwei Bogenöffnungen, geschweifter Helm, Kugel und Hahn
    r = 1.12; z0, z1, zt = 22.4, 28.4, 26.25; C = [(x - r, y - r), (x - r, y + r), (x + r, y + r), (x + r, y - r)]
    for a, b in zip(C, C[1:] + C[:1]):
        B.loch(a, b, z0, [(0, 0), (2 * r, 0), (2 * r, z1 - z0), (0, z1 - z0)], [[(u + v, zt - z0 + z) for v, z in _bo(.62, 1.6, 'b')] for u in (r - .47, r + .47)], .14, K)
        n = np.array([a[0] + b[0] - 2 * x, a[1] + b[1] - 2 * y]) / (2 * r); d = (np.array(b) - a) / (2 * r)
        for i in range(1, 7): p = np.array(a) + d * 2 * r * i / 7; B.leiste([(*p, z0), (*p, zt - .2)], .05, .05, K, (*n, 0))
        B.leiste([(*a, zt - .12), (*b, zt - .12)], .1, .1, K, (*n, 0))
    B.kasten(x - r + .05, y - r + .05, zt - .3, 2 * r - .1, 2 * r - .1, .08, K, K, K); B.kasten(x - r - .1, y - r - .1, z1 - .1, 2 * r + .2, 2 * r + .2, .14, K, K, K)
    B.dreh(x, y, [(zt + .35, .42), (zt + .5, .4), (zt + .9, .27), (zt + 1.1, .2), (zt + 1.2, .05)], 'brz', 14)       # Uhrglocke
    prof = [(z1, r + .28), (z1 + .4, .92), (z1 + 1.1, .6), (z1 + 4.4, .05)]; R = lambda q, i: (x + q * (-1, -1, 1, 1)[i % 4], y + q * (-1, 1, 1, -1)[i % 4])
    for (za, ra), (zb, rb) in zip(prof, prof[1:]):
        for i in range(4): a, b, c, d = R(ra, i), R(ra, i + 1), R(rb, i + 1), R(rb, i); B.f([(*a, za), (*b, za), (*c, zb), (*d, zb)], K); B.leiste([(*a, za), (*d, zb)], .07, .06, K, (a[0] - x, a[1] - y, .5))
    B.kasten(x - r - .28, y - r - .28, z1 - .02, 2 * r + .56, 2 * r + .56, .04, K, K, K); z = z1 + 4.35
    B.dreh(x, y, [(z, .06), (z + .1, .1), (z + .18, .2), (z + .35, .24), (z + .52, .18), (z + .6, .03)], 'gold', 12); B.stab((x, y, z + .5), (x, y, z + 1.2), .03, 'gold', 6)
    H = [(-.42, .28), (-.5, .55), (-.3, .62), (-.16, .4), (.08, .38), (.18, .62), (.3, .68), (.38, .56), (.46, .5), (.34, .46), (.28, .2), (.06, .06), (-.2, .1)]; V = [[(x + a, y + s * .035, z + 1.15 + b) for a, b in H] for s in (1, -1)]
    G = sg.Polygon(H).buffer(0); B.platte((x, y + .035, z + 1.15), (1, 0, 0), (0, 0, 1), G, 'gold', 0., (0, 1, 0)); B.platte((x, y - .035, z + 1.15), (1, 0, 0), (0, 0, 1), G, 'gold', 0., (0, -1, 0)); [B.f([V[0][i], V[0][(i + 1) % 13], V[1][(i + 1) % 13], V[1][i]], 'gold') for i in range(13)]
def strebe2(B, x, y, n, h=5.6): B.strebe(x, y, n, .95, [(0, .9, 1.25), (.9, h * .55, 1.1), (h * .55, h, .75)], N, 'sg')
def schiff(B):
    x0, x1, yn, ys, zt, zf = X1 - .1, 15.6, -7., 4.8, 7.9, 14.; m = (yn + ys) / 2
    B.wand((x0, ys), (x1, ys), 0, zt, N, [lambda L: [auf(L / 2, 0, L, .6, 'dh'), auf(3., 5.15, 1.5, 1.5, 'sg', 'o'), rose(3., 5.9, 1.1, 6, 'dh', 'hi'), *fenster(L - 1.75, 2.7, 1.1, 3.6, 2)]])
    B.giebel((x1, ys), (x1, yn), 0, zt + .2, zf + .27, N, [lambda L: [auf(L / 2, 0, L, .6, 'dh'), ecken(L, .6, 7.6), *fenster(L / 2, 2.6, 2.7, 6., 3), auf(L / 2, 10.9, .8, .8, 'sg', 'o'), fen(L / 2, 11.05, .5, .5, 'o', 1, 1, 'dh', 'off')]])
    B.wand((x1, yn), (x0, yn), 0, zt, N, [lambda L: [auf(L / 2, 0, L, .6, 'dh'), *fenster(2.7, 2.6, 1.5, 4.), *fenster(L - 9.2 + .7, 2.6, 1.6, 4.), *fenster(L - 3.1, 2.6, 1.6, 4.)]])
    B.sattel(x0 + .1, x1 - .45, yn, ys, zt, zf, D, .4); B.wand((X1 - .04, YS - .3), (X1 - .04, ys), 0, 9.05, N, [auf(.6, 0, 1.2, .6, 'dh')], [(0, 0), (ys - YS + .3, 1.2), (ys - YS + .3, 9.05), (0, 9.05)])
    # Ostgiebel: Steinabdeckung über dem Dach
    st = (zf - zt) / (m - yn)
    for s in (1, -1): a, b = (m + s * (ys - m + .45), zt - .3), (m, zf + .28); B.f([(x1 + .12, *a), (x1 + .12, *b), (x1 - .6, *b), (x1 - .6, *a)], 'sg'); [B.f([(x, *a), (x, *b), (x, b[0], b[1] - .55), (x, a[0] - s * .3, a[1] - .35)], 'sg') for x in (x1 + .12, x1 - .6)]; B.kasten(x1 - .62, min(a[0], a[0] - s * .6), zt - .85, .76, .6, .72, 'sg', 'sg', 'sg')
    B.kasten(x1 - .32, m - .09, zf + .2, .18, .18, 1.3, 'sg'); B.kasten(x1 - .32, m - .42, zf + .9, .18, .84, .18, 'sg', 'sg', 'sg')
    strebe2(B, x0 + .75, yn, (0, -1)); strebe2(B, -1.3, yn, (0, -1)); strebe2(B, x1 - .1, yn + .1, (1, -1)); strebe2(B, x1 - .1, ys - .1, (1, 1))
    # Vorbau am Südeingang zwischen Turm und Südschiff
    a, b, y1 = X1 + .05, -1.35, 6.6; B.wand((a, y1), (b, y1), 0, 2.95, 'sg', [lambda L: [auf(L / 2, 0, L, .35, 'dh'), auf(L * .58, .1, 2., 2.75, 'dh', 'g'), *tuer(L * .58, .15, 1.6, 2.5, 'g', 'holz'), fen(1.05, 1.2, .5, 1.1, 'r', 1, 2, 'dh', 'off')]])
    B.wand((a, ys - .1), (a, y1), 0, 2.95, 'sg'); B.f([(a - .1, y1 + .35, 2.8), (b + .05, y1 + .35, 2.8), (b + .05, ys - .02, 4.3), (a - .1, ys - .02, 4.3)], D); B.f([(a, y1, 2.9), (a, ys - .05, 2.9), (a, ys - .05, 4.32), (a, y1, 3.05)], 'sg'); B.kasten(a - .1, y1 + .02, 2.72, b - a + .1, .3, .1, 'holz', 'holz', 'holz'); B.leiste([(a - .1, y1 + .4, 2.78), (b, y1 + .4, 2.78)], .16, .14, 'blei', (0, 1, 0)); B.kasten(a + 1.9, y1 - .1, 0, 2.6, .75, .14, 'dh', 'dh')
def suedschiff(B):       # Querbau von 1909: zwei Walmdächer nebeneinander, dazwischen ein Glasdach
    x0, x1, y0, y1, zt, zf = -1.3, 12.1, 4., 10.4, 7.9, 13.2; m = (x0 + x1) / 2; h = (x1 - x0) / 2
    B.wand((x0, y0), (x0, y1), 0, zt, N, [lambda L: [auf(L / 2, 0, L, .6, 'dh'), ecken(L, .6, 7.7, 'sg', (1,)), *fenster(L - 2.3, 3.1, 1.2, 3.2)]])
    B.wand((x0, y1), (x1, y1), 0, zt, N, [lambda L: [auf(L / 2, 0, L, .6, 'dh'), auf(L / 2, 2.05, L, .16, 'sg'), ecken(L, .6, 7.7), *fenster(L / 4 + .1, 2.6, 2.5, 4.5, 3), *fenster(L * .75 - .1, 2.6, 2.5, 4.5, 3)]])
    B.wand((x1, y1), (x1, y0), 0, zt, N, [lambda L: [auf(L / 2, 0, L, .6, 'dh'), ecken(L, .6, 7.7, 'sg', (0,)), *fenster(2.4, 3.1, 1.2, 3.2)]])
    for i in (0, 1): a = x0 + i * h; B.sattel(a, a + h, -.1, y1, zt, zf, D, .38, False, (0, 3.)); B.dreh(a + h / 2, y1 - 3., [(zf - .05, .16), (zf + .2, .13), (zf + .35, .18), (zf + .55, .03)], 'blei', 8)
    st = (zf - zt) / (h / 2); g = lambda z: (z - zt) / st; ya, zo, zv = 1.4, 11.55, 8.35; B.f([(m, 9.7, zv + .02), (m + g(zo) + .1, ya, zo), (m - g(zo) - .1, ya, zo)], 'glh')
    for t in np.linspace(-.8, .8, 7): B.leiste([(m + t * g(zo), ya, zo + .02), (m + t * g(zo) * abs(t), 9.7 - (9.7 - ya) * abs(t), zv + (zo - zv) * abs(t) + .03)], .06, .05, 'blei', (0, .4, 1))
    B.kasten(x0 - .1, y1 - .05, zt - .34, x1 - x0 + .2, .22, .28, 'sg', 'sg', 'sg'); B.stab((m, y1 + 1.12, .1), (m, y1 + 1.12, 7.6), .06, 'kb', 7)
    strebe2(B, m, y1, (0, 1), 6.2); strebe2(B, x0 + .1, y1 - .1, (-1, 1), 6.2); strebe2(B, x1 - .1, y1 - .1, (1, 1), 6.2)
def sakristei(B):
    x0, x1, y0, y1 = 3.5, 10.3, -11., -6.9; zt, zo = 4.1, 6.7
    B.wand((x1, y0), (x0, y0), 0, zt, N, [lambda L: [auf(L / 2, 0, L, .5, 'dh'), ecken(L, .5, 4.), *fenster(L / 2, 1.5, 1.1, 2.1)]])
    for x, a, b in ((x1, y1, y0), (x0, y0, y1)): L = y1 - y0; B.wand((x, a), (x, b), 0, zo, N, [auf(L / 2, 0, L, .5, 'dh')] + ([auf(1.7, .1, 1.5, 2.6, 'sg', 'g'), *tuer(1.7, .12, 1.1, 2.25, 'g', 'holz')] if x == x1 else []), [(0, 0), (L, zo - zt), (L, zo), (0, zo)] if x == x1 else [(0, zo - zt), (L, 0), (L, zo), (0, zo)])
    s = (zo - zt) / (y1 - y0); B.f([(x0 - .25, y0 - .4, zt - .4 * s + .06), (x1 + .25, y0 - .4, zt - .4 * s + .06), (x1 + .25, y1, zo + .06), (x0 - .25, y1, zo + .06)], D); B.f([(x0 - .25, y0 - .4, zt - .4 * s - .08), (x1 + .25, y0 - .4, zt - .4 * s - .08), (x1 + .25, y1, zo - .08), (x0 - .25, y1, zo - .08)], 'holz'); B.leiste([(x0 - .25, y0 - .42, zt - .4 * s), (x1 + .25, y0 - .42, zt - .4 * s)], .18, .15, 'blei', (0, -1, 0))
    for x in (x0 - .25, x1 + .25): B.f([(x, y0 - .4, zt - .4 * s - .08), (x, y0 - .4, zt - .4 * s + .06), (x, y1, zo + .06), (x, y1, zo - .08)], 'holz')
    for x, n in ((x0 + .1, (-1, -1)), (x1 - .1, (1, -1))): B.strebe(x, y0 + .1, n, .7, [(0, .6, .85), (.6, 2.7, .7)], N, 'sg')
def bau(B): turm(B); schiff(B); suedschiff(B); sakristei(B)
