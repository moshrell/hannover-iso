# Georgenpalais (Museum Wilhelm Busch, 1796): Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = 1.2
def versatz(pts, e, zu):       # Grundriss-Zug parallel nach außen (rechts der Laufrichtung Westen → Süden → Osten → Norden), Ecken auf Gehrung
    n = len(pts); r = []
    for i in range(n):
        N = []
        for a, b in ((i - 1, i), (i, i + 1)):
            if not zu and (a < 0 or b >= n): continue
            d = np.array(pts[b % n], float) - pts[a % n]; d /= np.linalg.norm(d); N.append(np.array([-d[1], d[0]]))
        m = N[0] if len(N) < 2 else (N[0] + N[1]) / (1 + N[0] @ N[1]); r.append(tuple(np.array(pts[i], float) + m * e))
    return r
def kranz(B, pts, prof, mat, zu=True, deckel=True):       # Gesims mit Gehrung: prof [(Ausladung, z)…] von unten nach oben; oben bis zur Wand geschlossen
    n = len(pts); R = [versatz(pts, e, zu) for e, z in prof]; k = n if zu else n - 1
    for (A, (_, za)), (C, (_, zb)) in zip(zip(R, prof), list(zip(R, prof))[1:]):
        for i in range(k): j = (i + 1) % n; B.f([(*A[i], za), (*A[j], za), (*C[j], zb), (*C[i], zb)], mat)
    if not zu:
        for i in (0, -1): B.f([(*r[i], z) for r, (_, z) in zip(R, prof)] + [(*pts[i], prof[-1][1])], mat)
def saeule_k(B, x, y, z0, z1, r, mat, ion=False, quer=False):       # kannelierte Säule: Plinthe, Wulst, Schaft mit 16 Kanneluren und Schwellung, Kapitell (dorisch oder ionisch mit Voluten)
    B.kasten(x - r * 1.35, y - r * 1.35, z0, r * 2.7, r * 2.7, r * .45, mat); B.dreh(x, y, [(z0 + r * .45, r * 1.3), (z0 + r * .7, r * 1.3), (z0 + r * .85, r * 1.1)], mat, 12); za, zb, n = z0 + r * .8, z1 - r * (1.05 if ion else .95), 16
    Z = [(za, 1.), (za + (zb - za) * .4, .98), (zb, .84)]; R = [[(x + r * f * q * math.cos(a), y + r * f * q * math.sin(a), z) for i in range(n) for a, q in ((2 * pi * i / n, 1.), (2 * pi * (i + .3) / n, .91), (2 * pi * (i + .7) / n, .91))] for z, f in Z]
    for A, C in zip(R, R[1:]):
        for i in range(3 * n): j = (i + 1) % (3 * n); B.f([A[i], A[j], C[j], C[i]], mat)
    B.dreh(x, y, [(zb - .02, r * .86), (zb + r * .15, r * .92), (zb + r * .2, r * .86), (zb + r * .5, r * (1.05 if ion else 1.3)), (z1 - r * .3, r * (1.05 if ion else 1.36))], mat, 12); B.kasten(x - r * 1.4, y - r * 1.4, z1 - r * .34, r * 2.8, r * 2.8, r * .36, mat)
    if ion:
        for k in (-1, 1): c = (0, k * r * 1.12) if quer else (k * r * 1.12, 0); e = (r * 1.1, 0) if quer else (0, r * 1.1); B.stab((x + c[0] - e[0], y + c[1] - e[1], z1 - r * .72), (x + c[0] + e[0], y + c[1] + e[1], z1 - r * .72), r * .38, mat, 10); [B.f([(x + c[0] + v * e[0] + (0 if quer else r * .38 * math.cos(a)), y + c[1] + v * e[1] + (r * .38 * math.cos(a) if quer else 0), z1 - r * .72 + r * .38 * math.sin(a)) for a in np.linspace(0, 2 * pi, 11)[:-1]], mat) for v in (-1, 1)]
def bogenloch(c, r, z0, zs, n=14): return [(c - r, z0)] + [(c - r * math.cos(a), zs + r * math.sin(a)) for a in np.linspace(0, pi, n + 1)] + [(c + r, z0)]
def gaupe(B, x, y, n, z0, st, b=1.7, h=1.45, g=.6):       # Schleppfreie Giebelgaube: Schieferwangen, weißer Dreiecksgiebel; läuft hinten in die Dachfläche (Neigung st) aus
    n = np.array(n, float); u = np.array([-n[1], n[0]]); p = np.array([x, y], float); Q = lambda k, e, z: (*(p + u * k * b / 2 - n * e), z0 + z); hf = h + g
    B.wand(Q(1, 0, 0)[:2], Q(-1, 0, 0)[:2], z0 - .15, z0 + hf, 'ws', [fen(b / 2, z0 + .22, b * .62, h - .42, 'r', 2, 2, 'ws')], [(0, g), (b / 2, 0), (b, g), (b, hf + .15), (0, hf + .15)])
    for k in (1, -1): B.f([Q(k, 0, -.15), Q(k, 0, h), Q(k, h / st + .1, h)], 'sl'); B.f([Q(k * 1.22, -.22, h - .1), Q(k * 1.22, h / st + .4, h - .1), Q(0, hf / st + .4, hf + .06), Q(0, -.22, hf + .06)], 'tl')
    B.leiste([Q(1.2, 0, h - .1), Q(0, 0, hf - .02), Q(-1.2, 0, h - .1)], .13, .2, 'ws', (*n, 0)); B.leiste([Q(1.2, 0, h - .06), Q(-1.2, 0, h - .06)], .13, .2, 'ws', (*n, 0)); B.leiste([Q(0, -.22, hf + .05), Q(0, hf / st + .2, hf + .05)], .2, .07, 'tl')
def ell(B, x, y, z, n, c, r, mat, k=11, m=7):       # Ellipsoid in einem nach n ausgerichteten System (vor, seitlich, hoch)
    s = (-n[1], n[0]); V = [(x + n[0] * f + s[0] * q, y + n[1] * f + s[1] * q, z + h) for i in range(m + 1) for j in range(k) for a, w in [(pi * i / m, 2 * pi * j / k)] for f, q, h in [(c[0] + r[0] * math.sin(a) * math.cos(w), c[1] + r[1] * math.sin(a) * math.sin(w), c[2] + r[2] * math.cos(a))]]
    B.net.grid([tuple(B.T(v)) for v in V], [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(m) for j in range(k)], mat, [(v[0], v[2]) for v in V], 0, True)
def sphinx(B, x, y, z, n, g=1.25, mat='st'):       # liegende Sphinx: Löwenleib, Frauenbüste, hochgestecktes Haar
    P = [((-.25, 0, .3), (.55, .19, .2))] + [q for k in (-1, 1) for q in (((-.62, k * .13, .26), (.24, .13, .25)), ((-.38, k * .2, .07), (.24, .07, .07)), ((.42, k * .15, .07), (.32, .07, .07)), ((.22, k * .18, .3), (.1, .08, .24)), ((.36, k * .08, .5), (.1, .085, .09)))]
    P += [((.18, 0, .45), (.24, .2, .27)), ((.2, 0, .64), (.13, .2, .11)), ((.25, 0, .73), (.085, .08, .13)), ((.3, 0, .89), (.105, .09, .135)), ((.2, 0, .93), (.15, .13, .14)), ((.05, 0, .87), (.08, .08, .09)), ((.1, .08, .74), (.05, .05, .16)), ((-.12, 0, .4), (.1, .22, .14))]
    for c, r in P: ell(B, x, y, z, n, [v * g for v in c], [v * g for v in r], mat)
def aedikula(B, x, y, s, z, mat='st'):       # Türrahmung: tiefe Laibung zwischen Säulen, Gebälk, Dreiecksgiebel
    F = lambda v, e: (x + s * v, y + s * e); w = 2.05
    B.loch(F(-w, .5), F(w, .5), z - .3, [(0, 0), (2 * w, 0), (2 * w, 4.1), (0, 4.1)], [[(w - 1., .28), (w + 1., .28), (w + 1., 3.6), (w - 1., 3.6)]], .55, mat)
    for v in (-1.5, 1.5): c = F(v, .62); saeule_k(B, *c, z, z + 3.72, .23, mat)
    B.f([(*F(v, e), z + 3.72) for v, e in ((-1.95, 0), (1.95, 0), (1.95, .95), (-1.95, .95))], mat); q = [F(-1.95, -.05), F(-1.95, .9), F(1.95, .9), F(1.95, -.05)]
    kranz(B, q, [(0, z + 3.72), (0, z + 4.02), (.06, z + 4.06), (.2, z + 4.18), (.2, z + 4.28), (-.95, z + 4.32)], mat, False); B.loch(F(-5, .85), F(5, .85), z + 4.28, [(3, 0), (7, 0), (5, .62)], [], .95, mat)
    B.leiste([(*F(-2.12, .8), z + 4.3), (*F(0, .8), z + 4.98), (*F(2.12, .8), z + 4.3)], .14, .25, mat, (0, s, 0)); [B.f([(*F(k * 2.18, -.05), z + 4.33), (*F(k * 2.18, 1.05), z + 4.33), (*F(0, 1.05), z + 5.03), (*F(0, -.05), z + 5.03)], 'blei') for k in (-1, 1)]
def tuerblatt(u, z, w, h, W): return [*auf(u, z, w, h, W), *[q for k in (-1, 1) for q in fen(u + k * w * .24, z + h * .36, w * .36, h * .56, 'r', 1, 3, W, 'hi') + auf(u + k * w * .24, z + .22, w * .36, h * .25, W)]]
def kern(B, x0, x1, y0, y1, z0, z1):       # lichtdichter Kern hinter den Fenstern: sonst leuchten ihre Rückseiten die Wände von innen an und das Einbrennen hält die Innenseite für außen (dunkle Felder)
    Q = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]
    for i in range(4): a, b = Q[i], Q[(i + 1) % 4]; B.net.face([B.T(p) for p in ((*a, z0), (*b, z0), (*b, z1), (*a, z1))], 'dark')
    for z in (z0, z1): B.net.face([B.T((*p, z)) for p in Q], 'dark')
def bau(B):
    D, H, S = 'plg', 'st', 'tl'; W = 'ws'
    quad = lambda us, z1: [q for u in us for k, z in enumerate(np.arange(.5, z1 - .4, .55)) for q in auf(u, z, 1.02, .43, H)]
    laden = lambda u, z, w, h: [*fen(u, z, w, h, 'r', 2, max(2, round(h / .7)), W)]
    # ---- Seitenflügel ----
    y0, y1 = -7.6, 5.6; zt, zd, zf = 6.5, 6.88, 10.1; st = (zf - zd) / ((y1 - y0) / 2)
    for s in (1, -1):
        a, b = (16.6, 40.) if s > 0 else (-40.4, -16.6); L = b - a; e = (L - 1.6) / 9; xe = b if s > 0 else a
        def sued(l): ax = [.8 + e * (i + .5) for i in range(9)]; return [ges(.7, 0, ax[4] - 1.6), ges(.7, ax[4] + 1.6, l), *quad((.55, l - .55), 6.1)] + [q for i, u in enumerate(ax) for q in ([*auf(u, .85, 1.72, 5., H), *auf(u, 3.3, 1.15, .62, D), *laden(u, 1., 1.15, 2.15), *laden(u, 4.1, 1.15, 1.5)] if i != 4 else [*tuerblatt(u, .2, 2.1, 2.7, W), *auf(u, 2.95, 2.2, 1.05, W), *fen(u, 4.1, 2.1, 1.05, 'b', 4, 1, W, 'hi')])]
        def nord(l):       # Seitenflügel zum Vorplatz: sieben Achsen, dunkelgrüne Tür in der mittleren, darum Quaderrahmen bis zur Traufe
            t = [ges(.7, 0, l * .484 - 1.35), ges(.7, l * .484 + 1.35, l), *quad((.55, l - .55), 6.1), *quad((l * .484 - 1.02, l * .484 + 1.02), 6.1)]
            for k, f in enumerate((.128, .24, .35, .484, .62, .732, .848)): u = l * f; t += laden(u, 4.2, 1.05, 1.35) + (auf(u, 1.0, 1.35, 1.6, H) + laden(u, 1.12, 1.05, 1.32) if k != 3 else auf(u, .12, 1.1, 2.75, 'gru') + [q for v in (-.26, .26) for z, h in ((.35, .8), (1.3, 1.35)) for q in auf(u + v, z, .36, h, 'gru')] + auf(u, 2.95, 1.1, .75, H)) + (auf(u, 4.08, 1.35, .1, H))
            return t
        def stirn(l): return [ges(.7, 0, l / 2 - .8), ges(.7, l / 2 + .8, l), *quad((.55, l - .55), 6.1), *[t for i in range(3) for u in [2.6 + i * 4.] for t in (laden(u, 1.1, 1.15, 1.8) if i != 1 else [*auf(u, .2, 1.6, 2.9, H), *auf(u, .2, 1.15, 2.6, 'gru'), *auf(u, .45, .8, .8, 'gru'), *auf(u, 1.45, .8, 1.15, 'gru')]) + laden(u, 4.1, 1.15, 1.6)]]
        B.wand((a, y1), (b, y1), 0, zt, D, [sued]); B.wand((b, y0), (a, y0), 0, zt, D, [nord]); p, q = ((xe, y1), (xe, y0)) if s > 0 else ((xe, y0), (xe, y1)); B.wand(p, q, 0, zt, D, [stirn])
        kranz(B, [(a, y1), (b, y1), (b, y0), (a, y0)] if s > 0 else [(b, y0), (a, y0), (a, y1), (b, y1)], [(0, 6.), (.12, 6.05), (.12, 6.18), (.4, 6.4), (.4, 6.56), (-.5, 6.72)], H, False)
        xp = a + .8 + e * 4.5; B.loch((xp - 2., y1 + .32), (xp + 2., y1 + .32), 0, [(0, 0), (4., 0), (4., 6.02), (0, 6.02)], [bogenloch(2., 1.22, .18, 4.1)], .45, H); B.leiste([(xp - 1.36 * math.cos(w), y1 + .32, 4.1 + 1.36 * math.sin(w)) for w in np.linspace(0, pi, 15)], .24, .08, H, (0, 1, 0)); B.kasten(xp - .2, y1 + .3, 5.3, .4, .22, .62, H, H, H)
        [B.leiste([(xp + k * 1.98, y1 + .32, z), (xp + k * 1.3, y1 + .32, z)], .06, .05, H, (0, 1, 0)) for k in (-1, 1) for z in np.arange(.75, 4., .55)]; B.kasten(xp - 1.3, y1, 0, 2.6, .75, .17, H)
        B.sattel(a, b, y0, y1, zd, zf, S, .55, True, (0, 5.4) if s > 0 else (5.4, 0))
        for v, n, X_ in ((y1, 1, (22.5, 33.2) if s > 0 else (-34.2, -28.8, -23.4)), (y0, -1, (21.3, 27.2, 33.) if s > 0 else (-33.7, -27.8, -21.9))): [gaupe(B, x, v - n * 1.35, (0, n), zd + 1.35 * st, st) for x in X_]
        if s > 0: [(B.kasten(x - .5, -1.5, zf - 1.2, 1., 1., 2.3, 'pl'), B.kasten(x - .62, -1.62, zf + 1.05, 1.24, 1.24, .2, H)) for x in (22.8, 33.6)]
        gaupe(B, xe - s * 1.3, (y0 + y1) / 2, (s, 0), zd + 1.3 * (zf - zd) / 5.4, (zf - zd) / 5.4)
    # ---- Mittelbau ----
    X, m0, m1 = 16.8, -8.2, 6.2; zh, zd, zr = 10.4, 10.9, 15.7; st = (zr - zd) / 7.2
    def grp(us, z=.9): return [t for u in us for t in [*auf(u, z - .16, 1.86, 4.5 - z, H), *laden(u, z, 1.3, 4.2 - z), *auf(u, 6.66, 1.75, 2.2, H), *laden(u, 6.9, 1.25, 1.75)]]
    gem = [ges(9.35)]
    kel = lambda us: [t for u in us for k in (-.32, .32) for t in fen(u + k, .16, .44, .42, 'r', 1, 1, 'dark', 'off')]
    verd = lambda x, y, n: (B.prisma([(x - 1.02, y), (x + 1.02, y), (x + 1.02, y + n * .42), (x - 1.02, y + n * .42)], 4.62, 4.8, H, 'blei', H), [B.kasten(x + k * .82 - .1, y if n > 0 else y - .26, 4.3, .2, .26, .34, H, H, H) for k in (-1, 1)])
    [verd(k * (X - 2.4 - i * 2.75), m1, 1) for k in (-1, 1) for i in range(4)]; [verd(k * v, m0, -1) for k in (-1, 1) for v in (15., 12.2, 8., 4.2)]
    B.wand((-X, m1), (-4.6, m1), 0, zh, D, [lambda l: [ges(.7), *gem, *quad((.6, l - .6), 9.3), *grp([2.4 + i * 2.75 for i in range(4)]), *kel([2.4 + i * 2.75 for i in range(4)])]]); B.wand((4.6, m1), (X, m1), 0, zh, D, [lambda l: [ges(.7), *gem, *quad((.6, l - .6), 9.3), *grp([l - 2.4 - i * 2.75 for i in range(4)]), *kel([l - 2.4 - i * 2.75 for i in range(4)])]])
    def nm(l): c = l / 2; return [ges(.7, 0, c - 2.35), ges(.7, c + 2.35, l), ges(9.35), *quad((.6, l - .6, c - 10.05, c + 10.05), 9.3), *grp([c + k * v for k in (-1, 1) for v in (15., 12.2)]), *grp([c + k * v for k in (-1, 1) for v in (8., 4.2)], 1.05), *kel([c + k * v for k in (-1, 1) for v in (15., 12.2)]), *laden(c, 6.9, 1.25, 1.75), *auf(c, 6.6, 1.7, .2, H), *auf(c, 8.75, .7, .95, H, 's'), *auf(c, .95, 1.75, 3.3, 'gru'), *[q for v in (-.43, .43) for z, h in ((1.15, .95), (2.25, 1.75)) for q in auf(c + v, z, .62, h, 'gru')]]
    B.wand((X, m0), (-X, m0), 0, zh, D, [nm]); [B.wand(p, q, 0, zh, D, [lambda l: [*gem, *quad((.6, l - .6), 9.3), *laden(3.2, 7.6, 1.1, 1.55), *laden(l - 3.2, 7.6, 1.1, 1.55)]]) for p, q in (((X, m1), (X, m0)), ((-X, m0), (-X, m1)))]
    # dreiseitiger Gartenrisalit mit Gartentür
    q = [(-4.6, m1), (-2.6, 8.7), (2.6, 8.7), (4.6, m1)]
    def ris(i, l): u = l / 2; return [*gem] + ([*tuerblatt(u, 1., 1.9, 3.25, W), *auf(u, 6.66, 1.9, 2.2, H), *laden(u, 6.9, 1.4, 1.75), *quad((.55, l - .55), 9.3)] if i == 1 else [ges(.7), *grp([u])])
    B.zug(q, 0, zh, D, ris, False); aedikula(B, 0, 8.7, 1, 1.); [B.kasten(k * 4.62 - .13, m1 - .1, z, .26, .4, .42, H, H, H) for k in (-1, 1) for z in (9.2, .58)]; [B.dreh(k * 2.6, 8.7, [(z, .02), (z, .22), (z + .36, .22), (z + .36, .02)], H, 8) for k in (-1, 1) for z in (9.22,)]; [B.f([(k * x, y, 10.44) for x, y in ((5.7, m1 - .2), (5.7, m1 + .6), (5.25, m1 + .57), (2.95, 9.33), (0, 9.33), (0, 8.6), (2.6, 8.6), (4.6, m1 - .2))], H) for k in (-1, 1)]
    U = [(-X, m1), *q, (X, m1), (X, m0), (-X, m0)]; kranz(B, U, [(0, 9.72), (.14, 9.78), (.14, 9.94), (.5, 10.22), (.5, 10.42), (-.6, 10.62)], H)
    B.sattel(-X, X, m0, m1, zd, zr, S, .62, True, (7.6, 7.6)); o = [(-5.3, m1 + .55), (-2.95, 9.35), (2.95, 9.35), (5.3, m1 + .55)]; zo = 10.47; sp, hi = (0, 3.2, 13.3), (0, 2.2, 13.3); [B.f([(*o[i], zo), (*o[i + 1], zo), sp], S) for i in range(3)]; [B.f([(*p, zo), sp, hi], S) for p in (o[0], o[3])]; [B.leiste([(*p, zo), sp], .3, .1, S, (p[0], 3, 6)) for p in o[1:3]]; B.leiste([sp, hi], .3, .1, S); [B.leiste([(*p, zo - .06), (*r_, zo - .06)], .16, .14, 'kb', n) for p, r_, n in ((o[0], o[1], (-1, 1, 0)), (o[1], o[2], (0, 1, 0)), (o[2], o[3], (1, 1, 0)))]
    # Gartentreppe zwischen zwei Sphingen
    B.kasten(-1.8, 8.6, 0, 3.6, 1.3, 1., H, 'pave'); [B.kasten(-1.8, 9.85, 0, 3.6, .05 + .33 * (i + 1), 1. - .165 * (i + 1), H) for i in range(4)]; B.prisma([(3.1 * math.sin(w) , 11.1 + .85 * max(0, math.cos(w))) for w in np.linspace(-pi / 2, pi / 2, 13)], 0, .17, H)
    for k in (-1, 1): B.kasten(k * 2.25 - .5, 8.6, 0, 1., 2.65, .95, H); B.kasten(k * 2.25 - .56, 8.6, .9, 1.12, 2.72, .14, H); B.kasten(k * 2.25 - .56, 8.6, 0, 1.12, 2.72, .2, H); B.kasten(k * 2.25 - .4, 9.45, 1.03, .8, 1.75, .28, H); sphinx(B, k * 2.25, 10.45, 1.31, (0, 1))
    # Nordseite: Terrasse mit breiter Freitreppe (kein Vorbau mehr, siehe Oberflächenmodell)
    yt = m0 - 4.2; B.prisma([(-6.3, m0 + .1), (6.3, m0 + .1), (6.3, yt), (-6.3, yt)], 0, 1., H, 'pave')
    for k in (-1, 1):       # seitliche Rampen
        A, C = (6.3, 11.4) if k > 0 else (-6.3, -11.4); B.f([(A, m0, 1.), (C, m0, .04), (C, yt + .5, .04), (A, yt + .5, 1.)][::-k], 'pave'); B.f([(A, yt + .5, 0), (C, yt + .5, 0), (C, yt + .5, .04), (A, yt + .5, 1.)][::k], H)
        B.prisma([(A, yt + .5), (C, yt + .5), (C, yt + .22), (A, yt + .22)], 0, .16, H)
    for i in range(6): B.kasten(-6.1, yt - .34 * (i + 1) - (.55 if i > 2 else 0), 0, 12.2, .12 + .34 * (i + 1) + (.55 if i > 2 else 0), 1. - .143 * (i + 1), H)
    for x in (-6.2, -3.15, 3.15, 6.2):       # vier Wangen mit Laternen
        B.kasten(x - .42, yt - .9, 0, .84, 1.5, 1.28, H); B.kasten(x - .42, yt - 1.85, 0, .84, 1., .88, H); B.kasten(x - .42, yt - 2.75, 0, .84, .95, .48, H); B.kasten(x - .3, yt - .45, 1.26, .6, .6, .5, H); y = yt - .15
        B.dreh(x, y, [(1.74, .2), (1.9, .2), (2., .09), (2.5, .06), (4.3, .045), (4.36, .1), (4.45, .12)], 'iron', 10); B.dreh(x, y, [(4.44, .13), (4.95, .22)], 'lant', 6, None, 1.); B.dreh(x, y, [(4.93, .27), (5., .27), (5.18, .1), (5.24, .05), (5.4, .02)], 'iron', 6); [B.stab((x + .15 * math.cos(w), y + .15 * math.sin(w), 4.42), (x + .255 * math.cos(w), y + .255 * math.sin(w), 4.96), .014, 'iron', 4) for w in (2 * pi * (j + 0.) / 6 for j in range(6))]
    for k in (-1, 1): B.prisma([(k * .98, m0 + .05), (k * 2.02, m0 + .05), (k * 2.02, m0 - .32), (k * .98, m0 - .32)], .98, 4.35, H); [B.prisma([(k * .95, m0 + .05), (k * 2.05, m0 + .05), (k * 2.05, m0 - .37), (k * .95, m0 - .37)], z, z + .42, H, H, H) for z in np.arange(1.1, 4.2, .53)]       # Quaderpfeiler des Portals
    B.prisma([(-2.05, m0 + .05), (2.05, m0 + .05), (2.05, m0 - .34), (-2.05, m0 - .34)], 4.33, 4.75, H, H, H); B.prisma([(-2.3, m0 + .05), (2.3, m0 + .05), (2.3, m0 - .6), (-2.3, m0 - .6)], 4.75, 4.93, H, H, H); B.loch((2.2, m0 - .5), (-2.2, m0 - .5), 4.93, [(0, 0), (4.4, 0), (2.2, .82)], [], .5, H); [B.f([(k * 2.36, m0 + .05, 4.95), (k * 2.36, m0 - .66, 4.95), (0, m0 - .66, 5.86), (0, m0 + .05, 5.86)][::k], 'blei') for k in (-1, 1)]; B.leiste([(-2.34, m0 - .58, 4.92), (0, m0 - .58, 5.8), (2.34, m0 - .58, 4.92)], .12, .1, H, (0, -1, 0))
    # niedriger Anbau am Ostende: Pultdach, Blendbögen zum Garten (nur die Gartenseite ist auf Fotos zu sehen)
    B.wand((39.9, 4.3), (49.5, 4.3), 0, 2.9, D, [lambda l: [t for i in range(4) for t in auf(1.35 + 2.3 * i, .5, 1.7, 1.9, 'pl', 'b') + bogen(1.35 + 2.3 * i, .5, 1.7, 1.9, .12)]]); B.giebel((49.5, 4.3), (49.5, -1.2), 0, 2.9, 4.05, D, (), 1.); B.wand((49.5, -1.2), (39.9, -1.2), 0, 4.05, D); B.f([(39.9, 4.6, 2.86), (49.75, 4.6, 2.86), (49.75, -1.35, 4.12), (39.9, -1.35, 4.12)], 'rf'); B.f([(39.9, 4.6, 2.74), (49.75, 4.6, 2.74), (49.75, 4.6, 2.86), (39.9, 4.6, 2.86)], 'blei'); B.f([(49.75, 4.6, 2.74), (49.75, -1.35, 4.), (49.75, -1.35, 4.12), (49.75, 4.6, 2.86)], 'blei'); B.f([(49.75, 4.6, 2.74), (49.75, 4.3, 2.8), (49.75, -1.2, 3.97), (49.75, -1.35, 4.)], 'blei')
    # Dachfenster der Gartenseite
    for x in (-8.6, 7.4):
        g = lambda y: zd + (m1 + .1 - y) * st; q = [(x - .6, 3.4), (x + .6, 3.4), (x + .6, 2.3), (x - .6, 2.3)]; B.f([(*p, g(p[1]) + .14) for p in q], 'glh'); [B.f([(*a, g(a[1]) - .1), (*b, g(b[1]) - .1), (*b, g(b[1]) + .14), (*a, g(a[1]) + .14)], 'tl') for a, b in zip(q, q[1:] + q[:1])]
    # Kamine und Fahne
    for x in (-9.9, -5.8, 1.3, 9.): B.kasten(x - .55, -1.9, zr - 2., 1.1, 1.1, 3.3, 'pl'); B.kasten(x - .7, -2.05, zr + 1.25, 1.4, 1.4, .22, H); [B.dreh(x + k, -1.35, [(zr + 1.45, .17), (zr + 1.95, .15)], 'kb', 8) for k in (-.28, .28)]
    B.stab((0, -1, zr - .3), (0, -1, zr + 9), .07, 'ws')
    for x in (-7.8, -4.1, 3.4, 7.1): gaupe(B, x, m0 + 1.6, (0, -1), zd + 1.6 * st, st)
    # Hecken und Brunnen im Gartenparterre
    for s in (-1, 1): [B.kasten(min(s * a, s * b), y, 0, abs(b - a), .9, 1.1, 'grf') for a, b, y in ((6.4, 25., 8.4), (28.5, 39., 8.4))]; [B.kasten(s * x - .45, 9.3, 0, .9, 9.2, 1.1, 'grf') for x in (6.4, 24.6, 29., 38.6)]
    B.dreh(0, 14.6, [(0, 1.9), (.5, 1.95), (.55, 1.6), (.35, 1.5)], 'st', 24); B.dreh(0, 14.6, [(.3, 1.55), (.31, .02)], 'glh'); B.dreh(0, 14.6, [(.3, .3), (1.2, .18), (1.5, .8), (1.65, .85), (1.7, .1), (2.2, .08)], 'st', 16)
    for q in [(-16, 16, -7.4, 5.4, 0.3, 10.3), (17.3, 39.3, -6.9, 4.9, 0.3, 6.4), (-39.7, -17.3, -6.9, 4.9, 0.3, 6.4)]: kern(B, *q)
