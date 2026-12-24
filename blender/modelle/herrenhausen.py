# Schloss Herrenhausen mit Großem Garten (Laves 1819/20, Wiederaufbau 2013): Grundriss OSM, Höhen und Gartenzeichnung LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
import shapely.affinity as sa
BLICK = -1.05; RAHMEN = (0, -4, 4, 62)       # Startansicht: Schloss und Ehrenhof; der Garten liegt davor
W, S, D = 'hrw', 'sg', 'hb'
def quer(a, b, n, z0, t, h, mat, tief=.3):       # Balken an einer Wand von a nach b, Auskragung t in Richtung n, rundum geschlossen
    a, b, n = np.array(a, float), np.array(b, float), np.array(n, float); return lambda B: B.prisma([tuple(a - n * tief), tuple(b - n * tief), tuple(b + n * t), tuple(a + n * t)], z0, z0 + h, mat, mat, mat)
def normale(a, b): d = np.array(b, float) - a; d /= np.linalg.norm(d); return np.array([-d[1], d[0]])
def fx(u, z, w, h, nz=4): return fen(u, z, w, h, 'r', 2, nz, 'ws', None, .1)
def tuerg(u, z, w, h): return fen(u, z, w, h, 'r', 2, 3, 'ws', 'hi', .12)
def front(B, a, b, z1, us, og=True, ug=None, verd=True, sockel=True, luecke=()):       # Putzwand mit Quaderfugen, Sockel, Gurtgesims, Fenstern und Verdachungen
    a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u_ = (b - a) / L; n = normale(a, b); T = []; ug = ug or {}
    if sockel:
        g = [0.] + [v for u, w in sorted(luecke) for v in (u - w / 2, u + w / 2)] + [L]
        for p, q in zip(g[::2], g[1::2]): T += auf((p + q) / 2, 0, q - p, .95, S)
    zs = [z for z in np.arange(1.42, z1 - .9, .47) if abs(z - 4.75) > .2]; lo1 = [(u, 1.75) for u in us] ; lo2 = [(u, 1.5) for u in us]
    for z in zs:
        g = [0.] + [v for u, w in (lo1 if 1.4 < z < 4.1 else lo2 if og and 5.6 < z < 8.5 else []) for v in (u - w / 2, u + w / 2)] + [L]; T += [q for p, r in zip(g[::2], g[1::2]) if r - p > .3 for q in auf((p + r) / 2, z, r - p, .045, 'hrd')]
    for i, u in enumerate(us):
        k = ug.get(i, 'f'); T += [] if k is None else tuerg(u, .25, 1.35, 3.6) if k == 't' else fx(u, 1.65, 1.12, 2.15)
        if og: T += fx(u, 5.85, 1.12, 2.2)
    B.wand(a, b, 0, z1, W, [T]); P = lambda u: a + u_ * u
    for i, u in enumerate(us):
        if ug.get(i, 'f') is not None: quer(P(u - .95), P(u + .95), n, 4.12, .2, .13, W)(B)
        if og and verd: quer(P(u - .98), P(u + .98), n, 8.42, .26, .15, W)(B); quer(P(u - .8), P(u + .8), n, 8.24, .1, .18, W)(B)
    return P, n
def kranz(B, a, b, z, mat=W, e=.5, h=.62, z2=True):       # Kranzgesims mit Zahnschnitt
    n = normale(a, b); d = (np.array(b, float) - a) / math.dist(a, b); a, b = np.array(a) - d * e * z2, np.array(b) + d * e * z2
    quer(a, b, n, z - .55, .1, .3, mat)(B); quer(a, b, n, z - .02, e * .72, .2, mat)(B); quer(a, b, n, z + .18, e, .3, mat)(B); quer(a, b, n, z + .48, e + .1, .14, 'blei')(B)
    L = math.dist(a, b); k = int(L / .42)
    for i in range(k): p = a + d * L * (i + .5) / k; quer(p - d * .11, p + d * .11, n, z - .25, .24, .24, mat)(B)
def gel(B, P, h=.92, ab=.3, mat=W, pf=(), r=.075):       # Balustrade entlang eines Raumzugs [(x, y, z)…], auch steigend; pf = Stellen mit Pfosten
    for i, (p, q) in enumerate(zip(P, P[1:])):
        p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm((q - p)[:2]); d = (q - p) / L; m = np.array([-d[1], d[0]])
        for z0, z1, w in ((0, .14, .16), (h - .16, h, .19)):
            K = lambda t, s, z: tuple(p + d * t + [m[0] * s * w, m[1] * s * w, z]); A, C = -.02, L + .02
            for s in (1, -1): B.f([K(A, s, z0), K(C, s, z0), K(C, s, z1), K(A, s, z1)], mat)
            B.f([K(A, 1, z1), K(C, 1, z1), K(C, -1, z1), K(A, -1, z1)], mat); B.f([K(A, 1, z0), K(C, 1, z0), K(C, -1, z0), K(A, -1, z0)], mat)
        k = max(1, round(L / ab))
        for j in range(k): c = p + d * L * (j + .5) / k; B.dreh(c[0], c[1], [(c[2] + .1, r * .7), (c[2] + h * .34, r * 1.35), (c[2] + h - .12, r * .7)], mat, 5)
    for i in pf: x, y, z = P[i]; B.kasten(x - .23, y - .23, z - .05, .46, .46, h + .12, mat); B.kasten(x - .29, y - .29, z + h + .05, .58, .58, .12, mat)
def band(P, w): return sg.LineString(P).buffer(w / 2, cap_style='flat', join_style='round', quad_segs=3)
def bogenz(m, r, a0, a1, n=12): return [(m[0] + r * math.cos(a), m[1] + r * math.sin(a)) for a in np.linspace(math.radians(a0), math.radians(a1), n + 1)]
def glatt(P, n=5):       # Catmull-Rom durch die Punkte
    P = [np.array(p, float) for p in P]; Q = [2 * P[0] - P[1], *P, 2 * P[-1] - P[-2]]; r = []
    for i in range(1, len(Q) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): a, b, c, d = Q[i - 1:i + 3]; r.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return r + [tuple(P[-1])]
def flach(B, G, z, mat):       # schmale Zierflächen ungeteilt, große Flächen in 5-m-Feldern (sonst wird das Paket zu groß)
    if B.karte and z < .19: z = {.03: .115, .1: .128, .13: .14, .16: .152, .18: .156}.get(z, z)       # Karte: über Wegen und Rasen der Umgebung, jede Fläche auf eigener Höhe (sonst schwarz)
    import bau as b_; f = b_.FEIN; b_.FEIN = f and (0. if mat in ('zwk', 'zrk', 'baum', 'grf') else 5.); B.platte((0, 0, z), (1, 0, 0), (0, 1, 0), G, mat, 0., (0, 0, 1)); b_.FEIN = f
def statue(B, x, y, z, h, n, mat='st'): k = B.karte; B.karte = True; plastik(B, 'figur', x, y, z, h, n, mat); B.karte = k
def hoch(B, G, z0, z1, mat, oben=None):       # Fläche als niedriger Körper (Hecke, Einfassung)
    G = G.simplify(.04)
    for g in (G.geoms if hasattr(G, 'geoms') else [G]):
        if g.geom_type != 'Polygon' or g.area < .02: continue
        g = sg.polygon.orient(g, 1.)
        for R in [g.exterior, *g.interiors]:
            C = list(R.coords)
            for p, q in zip(C, C[1:]): B.f([(*p, z0), (*q, z0), (*q, z1), (*p, z1)], mat)
        flach(B, g, z1, oben or mat)
def eibe(B, x, y, h=2.4): B.dreh(x, y, [(0, .62), (.25, .66), (h * .6, .36), (h, .03)], 'grf', 6)
def treppe(B, s):       # geschwungener Arm der Freitreppe zum Garten, s = ±1
    M = (s * 5., -10.35); r0, r1, zo = 1.75, 3.75, 4.6; n = 27; A = lambda r, t: (M[0] + s * r * math.sin(t), M[1] - r * math.cos(t)); q = [A]
    for i in range(n):
        t0, t1 = pi * i / n, pi * (i + 1) / n; z = zo - (i + 1) * zo / (n + 1); K = [A(r0, t0), A(r1, t0), A(r1, t1), A(r0, t1)]
        B.prisma(K, 0, z + .12, W, S)
    for r, rr in ((r1, r1), (r0, r0)):
        P = [(*A(rr, pi * i / 12), zo + .1 - zo * i / 12 * .97) for i in range(13)]; gel(B, P, .95, .32, W, (0, 6, 12) if r > 3 else (0, 12))
        for i in range(12):       # Wange, etwas vor den Stufen
            e = .17; pa, pb = P[i], P[i + 1]; a0, a1 = pi * i / 12, pi * (i + 1) / 12; Q = lambda t, ra, z: (*A(ra, t), z); za, zb = pa[2] + .02, pb[2] + .02
            for ra in (rr - e, rr + e): B.f([Q(a0, ra, 0), Q(a1, ra, 0), Q(a1, ra, zb), Q(a0, ra, za)], W)
            B.f([Q(a0, rr - e, za), Q(a1, rr - e, zb), Q(a1, rr + e, zb), Q(a0, rr + e, za)], W)
        B.f([(*A(rr - .17, pi), 0), (*A(rr + .17, pi), 0), (*A(rr + .17, pi), P[-1][2]), (*A(rr - .17, pi), P[-1][2])], W)
def schloss(B):
    x0, y0, y1, zt = 31.9, -31.2, -15.7, 10.9; ax = [7.15 + 2.92 * i for i in range(9)]
    # Vorplatzseite (Norden)
    N = lambda x: x0 - x      # Wand läuft von Osten nach Westen
    front(B, (x0, y0), (5.3, y0), zt, [N(x) for x in ax[::-1]], ug={0: None}); front(B, (-5.3, y0), (-x0, y0), zt, [-5.3 + x for x in ax], ug={8: None})
    yr = y0 - .4; front(B, (5.3, yr), (-5.3, yr), zt, [5.3 - 2.95, 5.3, 5.3 + 2.95], ug={1: None}, luecke=[(5.3, 2.4)]); B.kasten(-1.25, yr - .03, .1, 2.5, .3, 3.9, 'holz'); [B.kasten(k - .5, yr - .09, z, 1., .1, h, 'brz') for k in (-.6, .6) for z, h in ((.35, 1.), (1.5, 1.), (2.65, 1.1))]
    for s in (1, -1): B.f([(s * 5.3, y0 + .3, 0), (s * 5.3, yr, 0), (s * 5.3, yr, zt), (s * 5.3, y0 + .3, zt)], W)
    kranz(B, (x0, y0), (5.25, y0), zt); kranz(B, (-5.25, y0), (-x0, y0), zt); kranz(B, (5.3, yr), (-5.3, yr), zt)
    # Gartenseite (Süden)
    Q = [-x0 + 0, -5.3]; gx = ax[:8]; front(B, (-x0, y1), (-5.3, y1), zt, [x0 - x for x in gx[::-1]], ug={0: 't', 7: None}); front(B, (5.3, y1), (x0, y1), zt, [x - 5.3 for x in gx], ug={7: 't', 0: None})
    ys = y1 + .4; front(B, (-5.3, ys), (5.3, ys), zt, [2.35, 5.3, 8.25], ug={0: None, 1: None, 2: None}); [B.f([(s * 5.3, y1 - .3, 0), (s * 5.3, ys, 0), (s * 5.3, ys, zt), (s * 5.3, y1 - .3, zt)], W) for s in (1, -1)]
    kranz(B, (-x0, y1), (-5.25, y1), zt); kranz(B, (5.25, y1), (x0, y1), zt); kranz(B, (-5.3, ys), (5.3, ys), zt)
    # Schmalseiten
    for s in (1, -1): p, q = ((s * x0, y1), (s * x0, y0))[::s]; B.wand(p, q, 0, zt, W, [lambda L: [q_ for u in (L / 2 - 4.6, L / 2, L / 2 + 4.6) for q_ in fx(u, 5.85, 1.12, 2.2)]]); kranz(B, p, q, zt)
    # Gurtgesims rundum
    for a, b in (((x0, y0), (5.3, y0)), ((-5.3, y0), (-x0, y0)), ((5.3, yr), (-5.3, yr)), ((-x0, y1), (-5.3, y1)), ((5.3, y1), (x0, y1)), ((-5.3, ys), (5.3, ys))): quer(a, b, normale(a, b), 4.68, .12, .16, W)(B); quer(a, b, normale(a, b), 5.5, .1, .12, W)(B)
    # Dach
    B.prisma([(-x0, y0), (x0, y0), (x0, y1), (-x0, y1)], zt, zt + .55, W, 'blei'); B.sattel(-30.6, 30.6, y0 + 1.1, y1 - 1.1, 11.4, 15.45, D, .0, True, (6.2, 6.2), False); m = (y0 + y1) / 2
    for x in (-21.6, -15.2, -8., 8., 15.2, 21.6): B.kasten(x - .85, m - .6, 14.2, 1.7, 1.2, 1.9, W); B.kasten(x - 1., m - .75, 16.05, 2., 1.5, .16, W); B.kasten(x - .7, m - .45, 16.2, 1.4, .9, .14, 'dark')
    # Giebel: Vorplatz mit Attika und vier Figuren, Garten mit Relief
    for s, y in ((-1, yr), (1, ys)):
        a, b = ((5.3, y), (-5.3, y)) if s < 0 else ((-5.3, y), (5.3, y)); zg, zh = 11.48, 13.5
        B.giebel(a, b, zg - .05, zg, zh, W, [lambda L: [q for v in (-1.6, -.8, 0, .8, 1.6) for q in auf(L / 2 + v, zg + .32, .55, 1.1 - abs(v) * .32, W, 'o')] + auf(L / 2, zg + .3, .5, 1.45, W, 'b')])
        for k in (-1, 1):
            K = lambda u, e, z: (k * u, y + s * e, z)
            B.f([K(5.95, .62, zg), K(0, .62, zh + .35), K(0, -5.5, zh + .35), K(5.95, -5.5, zg)], 'blei')
            B.f([K(5.95, .6, zg - .02), K(0, .6, zh + .33), K(0, .6, zh - .02), K(5.3, .6, zg - .02)], W); B.f([K(5.3, .6, zg), K(0, .6, zh), K(0, -.1, zh), K(5.3, -.1, zg)], W); B.f([K(5.95, .62, zg), K(5.95, -5.5, zg), K(5.3, -5.5, zg), K(5.3, .62, zg)], W)
    B.kasten(-5., y0 + .25, 11.2, 10., 2.7, 3.05, W); B.kasten(-5.15, y0 + .1, 14.2, 10.3, 3., .2, W); B.kasten(-5.25, y0, 14.38, 10.5, 3.2, .1, 'blei')
    for x in (-4.5, -1.5, 1.5, 4.5): B.kasten(x - .42, y0 + .2, 14.4, .84, .84, .4, W); plastik(B, 'figur', x, y0 + .62, 14.8, 2.1, (0, -1), 'st')
    # Säulenvorhalle
    for x in (-4.65, -1.75, 1.75, 4.65): saeulchen(B, x, -34.45, 0, 4.1, .33)
    for x in (-4.65, 4.65): B.kasten(x - .36, yr - .3, 0, .72, .5, 4.12, W)
    B.kasten(-5.05, -34.9, 0, 10.1, 3.4, .14, S, 'pave'); altan(B, 5.1, -34.85, yr + .1, -1)
    gel(B, [(5., yr + .1, 4.98), (5., -34.72, 4.98), (1.7, -34.72, 4.98), (-1.7, -34.72, 4.98), (-5., -34.72, 4.98), (-5., yr + .1, 4.98)], .95, .3, W, (1, 2, 3, 4))
    # Freitreppe zum Garten: Altan über drei Nischen, zwei geschwungene Arme
    yv = -12.1; H = [oeff(5.1, 0, 2.7, 3.35, 'r')[:], *[oeff(u, .7, 1.25, 2.6, 'b') for u in (2.55, 7.65)]]; H[0] = [(3.75, -.1), (6.45, -.1), (6.45, 3.35), (3.75, 3.35)]
    B.loch((-5.1, yv), (5.1, yv), 0, [(0, 0), (10.2, 0), (10.2, 4.1), (0, 4.1)], H, .6, W); B.kasten(-5.1, ys - .2, .02, 10.2, yv - .5 - ys, 4.05, W) if False else None
    for s in (1, -1): B.wand((s * 2.55 - .9, yv - .5), (s * 2.55 + .9, yv - .5), 0, 4.1, W, [[*auf(.9, .7, .9, .12, W)]]); [B.kasten(s * u - .22, yv - .3, 0, .44, .5, 4.1, W) for u in (1.6, 3.7, 4.95)]; B.kasten(min(s * 1.35, s * 5.1), ys - .2, 0, 3.75, yv - .55 - ys + .2, 4.1, W)
    B.wand((-1.4, -14.2), (1.4, -14.2), 0, 4.1, W, [[*tuerg(1.4, .15, 1.9, 3.3)]]); altan(B, 5.1, yv + .05, ys - .1, 1); gel(B, [(-5., yv - .1, 4.98), (-1.7, yv - .1, 4.98), (1.7, yv - .1, 4.98), (5., yv - .1, 4.98)], .95, .3, W, (0, 1, 2, 3))
    for s in (1, -1): gel(B, [(s * 5., ys + .05, 4.98), (s * 5., -14.6, 4.98)], .95, .3, W, (1,)); treppe(B, s); B.f([(s * 5., -14.2, 4.6), (s * 5., -12.1, 4.6), (s * 5., -12.1, 0), (s * 5., -14.2, 0)], W)
def saeulchen(B, x, y, z0, z1, r): B.kasten(x - .5, y - .5, z0, 1., 1., .22, S); B.dreh(x, y, [(z0 + .2, r * 1.25), (z0 + .36, r * 1.25), (z0 + .42, r), (z0 + 1.6, r), (z1 - .4, r * .84), (z1 - .36, r * .95), (z1 - .3, r * .86), (z1 - .16, r * 1.2)], W); B.kasten(x - r * 1.35, y - r * 1.35, z1 - .16, r * 2.7, r * 2.7, .2, W)
def altan(B, b, yv, yh, s):       # Gebälk und Platte zwischen Vorderkante yv und Wand yh
    y0, y1 = sorted((yv, yh)); B.kasten(-b, y0, 4.05, 2 * b, y1 - y0, .45, W, W, W); a, c = (-b, yv), (b, yv); e = s * .3
    B.kasten(-b - .3, min(y0, yv + e), 4.5, 2 * b + .6, abs(yv + e - yh), .34, W, 'blei', W)
    for i in range(int(2 * b / .45)): x = -b + .22 + .45 * i; B.kasten(x - .1, yv - .02 if s > 0 else yv - .2, 4.3, .2, .22, .19, W)
    B.kasten(-b, y0, 4.8, 2 * b, y1 - y0, .19, W, 'pave')
def fluegel(B, s):       # Seitenflügel: vorn zwei Geschosse, zum Garten ein Geschoss mit Dachterrasse
    a, b, c, d = np.array((26.1, -16.)), np.array((28.6, 37.5)), np.array((37.6, 37.1)), np.array((34.7, -16.)); t = .2; e, f = a + (b - a) * t, d + (c - d) * t; M = lambda p: (s * p[0], p[1])
    def zug(P, z1, n, og, **k):
        p, q = (P if s < 0 else P[::-1]) if False else P; return p, q
    def w(p, q, z1, n, og, ug=None, st=2.75, rand=1.5):       # p → q so, dass außen rechts liegt (für s = +1); gespiegelt umgekehrt
        L = math.dist(p, q); us = [rand + (L - 2 * rand) * (i + .5) / n for i in range(n)] if n else []; ug = ug or {}
        if s < 0: p, q = q, p; us = [L - u for u in us][::-1]; ug = {n - 1 - i: v for i, v in ug.items()}
        front(B, M(p), M(q), z1, us, og, ug); return M(p), M(q)
    # innen (zum Hof), Süden, außen
    k = [w(a, e, 9.8, 4, True), w(d + (f - d) * 0, d + (f - d) * .001, 9.8, 0, False) if False else None]
    w(f, d, 9.8, 4, True); w(e, b, 4.6, 14, False, {0: 't'}); w(b, c, 4.6, 3, False, {1: 't'}); w(c, f, 4.6, 12, False)
    # Südwand des Obergeschosses
    p, q = (d, (31.5, -16.)) if s > 0 else ((31.5, -16.), d); B.wand(M(p), M(q), 0, 9.8, W, [])
    p, q = (e, f) if s > 0 else (f, e); L = math.dist(p, q); B.wand(M(p), M(q), 4.4, 9.8, W, [[z for u in (L / 2 - 2.4, L / 2, L / 2 + 2.4) for z in (fx(u, 5.85, 1.12, 2.2) if abs(u - L / 2) > .1 else tuerg(u, 5.05, 1.35, 3.))]])
    for p, q in ((a, e), (e, f), (f, d)): p, q = (p, q) if s > 0 else (q, p); kranz(B, M(p), M(q), 9.35, z2=False)
    B.prisma([M(v) for v in (a - (0, 3), e, f, d - (0, 3))], 9.7, 9.92, W, 'blei', W); B.prisma([M(v * [1, 1] + o) for v, o in ((a, (.9, -1)), (e, (.9, -.9)), (f, (-.9, -.9)), (d, (-.9, -1)))], 9.9, 10.4, 'blei')
    B.prisma([M(v) for v in (e, b, c, f)], 4.5, 4.75, W, 'pave', W); dd = lambda p, q, r: tuple(np.array(p) + (np.array(q) - p) / math.dist(p, q) * r)
    for p, q in ((e, b), (b, c), (c, f)): p_, q_ = (p, q) if s > 0 else (q, p); n = normale(M(p_), M(q_)); quer(M(p_), M(q_), n, 4.4, .16, .2, W)(B); quer(M(p_), M(q_), n, 4.6, .3, .2, W)(B)
    m = np.mean([b, c, e, f], 0); G = [tuple(np.array(v) + (m - v) / np.linalg.norm(m - v) * .25) for v in (e, b, c, f)]; R = []
    for i, (p, q) in enumerate(zip(G, G[1:])): n = max(1, round(math.dist(p, q) / 5.4)); R += [tuple(np.array(p) + (np.array(q) - p) * j / n) for j in range(n)]
    R.append(G[-1]); gel(B, [(*M(v), 4.78) for v in R], .92, .34, W, range(1, len(R)))
    for y, y2 in ((11., 21.),): x = 31.6 + .05 * (y - 10); B.prisma([M((x - 1.3, y)), M((x + 1.3, y)), M((x + 1.8, y2)), M((x - .8, y2))], 4.7, 5.5, 'glm', 'glm'); B.prisma([M((x - 1.5, y - .2)), M((x + 1.5, y - .2)), M((x + 2., y2 + .2)), M((x - 1., y2 + .2))], 4.7, 5.05, W)
    # Eckbau am Vorplatz und Gang an der Schmalseite
    p = [(31.6, -30.2), (37.7, -30.2), (37.7, -15.6), (31.6, -15.6)]; ec = [(31.9, -37.6), (40.1, -37.6), (40.1, -30.1), (31.9, -30.1)]
    def z(P, i, n, ug=None): u, v = P[i], P[(i + 1) % 4]; w(v, u, 4.6, n, False, ug)
    z(p, 1, 5); z(ec, 0, 3, {1: 't'}); z(ec, 1, 3); z(ec, 3, 2); z(p, 2, 0) ; z(ec, 2, 0)
    for P in (p, ec):
        B.prisma([M(v) for v in P], 4.5, 4.75, W, 'pave', W)
        for i in ((1,) if P is p else (0, 1, 2, 3)): u, v = P[i], P[(i + 1) % 4]; u, v = (v, u) if s > 0 else (u, v); n = normale(M(u), M(v)); quer(M(u), M(v), n, 4.4, .16, .2, W)(B); quer(M(u), M(v), n, 4.6, .3, .2, W)(B)
    gel(B, [(*M(v), 4.78) for v in ((32.1, -31.4), (32.1, -37.4), (36., -37.4), (39.9, -37.4), (39.9, -33.8), (39.9, -30.3), (37.5, -30.3), (37.5, -25.4), (37.5, -20.6), (37.5, -15.8))], .92, .34, W, range(1, 9))
def hof(B):
    for s in (1, -1):
        for q, hoch_ in (([(8.6, 9.), (8.6, -3.), (13., -8.6), (22.6, -8.6), (22.6, 9.)], 1), ([(8.4, 14.), (23., 14.), (23.6, 32.), (8.4, 32.)], 0)):
            G = sg.Polygon([(s * x, y) for x, y in q]); hoch(B, G.difference(G.buffer(-.38)), 0, .42, 'st'); G2 = G.buffer(-.3)
            if hoch_: L = sg.box(*sorted((s * 14.4, s * 20.4)), 0, 0) if False else sg.box(min(s * 14.4, s * 20.4), -7.4, max(s * 14.4, s * 20.4), 7.6); hoch(B, L.buffer(.35).difference(L), 0, .62, 'st'); flach(B, G2.difference(L), .32, 'rasen'); flach(B, L, .2, 'wsl'); [B.kasten(s * 17.4 - 3., y, .2, 6., .09, .12, 'tm') for y in np.arange(-6., 7.5, 1.7)]; B.kasten(s * 17.4 - .05, -7.4, .2, .1, 15., .12, 'tm'); hoch(B, L.buffer(1.3).difference(L.buffer(.36)), 0, .75, 'grf')
            else: flach(B, G2, .32, 'rasen'); B.kasten(min(s * 17., s * 19.6), 16, .3, 2.6, 14., .45, 'grf')
    # Gitter zum Garten: Pfeiler mit Fruchtkörben, offenes Tor
    y = 35.4
    for x in (-27.6, -21.4, -15.2, -9.2, -4.4, 4.4, 9.2, 15.2, 21.4, 27.6):
        g = abs(x) < 10; b, h = (.62, 4.3) if g else (.42, 3.); [B.kasten(x - b, y - b, z, 2 * b, 2 * b, .62, 'dh') for z in np.arange(0, h - .3, .7)]; B.kasten(x - b * .9, y - b * .9, 0, b * 1.8, b * 1.8, h, 'dh'); B.kasten(x - b * 1.35, y - b * 1.35, h, b * 2.7, b * 2.7, .26, 'dh')
        if g: B.dreh(x, y, [(h + .25, .3), (h + .4, .14), (h + .55, .2), (h + .85, .5), (h + 1.05, .52), (h + 1.35, .56), (h + 1.75, .34), (h + 2., .05)], 'dh', 9)
    def gitter(a, b, h=2.7):
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); d = (b - a) / L; P = lambda u, z: (*(a + d * u), z); n = max(1, round(L / .55)); k = round(h / .55 / 1.4)
        for z in (.12, h * .97): B.stab(P(0, z), P(L, z), .035, 'tm', 4)
        for i in range(n + 1): B.stab(P(L * i / n, .1), P(L * i / n, h + .35), .022, 'tm', 4) if i % 2 == 0 else None
        for i in range(-k, n):
            for v in (1, -1):
                u0, u1 = i * L / n, (i + k) * L / n; z0, z1 = .12, h * .97; q0, q1 = max(0, u0), min(L, u1)
                if q1 - q0 < .1: continue
                f = lambda u: z0 + (z1 - z0) * ((u - u0) / (u1 - u0) if v > 0 else (u1 - u) / (u1 - u0)); B.stab(P(q0, f(q0)), P(q1, f(q1)), .016, 'tm', 3)
    X = [-27.6, -21.4, -15.2, -9.2, -4.4]
    for s in (1, -1):
        for p, q in zip(X, X[1:]): gitter((s * p, y), (s * q, y))
        gitter((s * 4., y), (s * 3.2, y - 3.7), 3.2)
def grotte(B):       # westlich: Grotte (1676, innen Niki de Saint Phalle)
    P = [(-64.4, 27.), (-57.4, 27.), (-57.4, 23.2), (-47., 23.2), (-47., 27.), (-40., 27.), (-40., 37.2), (-46.6, 37.2), (-48.2, 34.3), (-56.4, 34.3), (-58., 37.2), (-64.4, 37.2)]; h = 4.7; m = 'kst'
    def T(i, L):
        if i == 3: return [q for u in (L / 2 - 2.6, L / 2, L / 2 + 2.6) for q in (auf(u, 0, 2., 3.5, 'dh', 'b') + auf(u, .1, 1.55, 3.1, 'glh', 'b') + lin([(u, .1), (u, 3.1)]))]
        if i in (1, 5): return [*auf(L / 2, .4, 2.6, 3.5, 'dh', 'b'), *auf(L / 2, .55, 2., 3., 'mos', 'b')]
        return [q for k in range(max(1, int(L / 3.4))) for q in auf(L * (k + .5) / max(1, int(L / 3.4)), .5, min(2., L * .6), 3.2, 'dh', 'b')] if L > 3 else []
    q = [P[11], P[10], P[9], P[8], P[7], P[6], P[5], P[4], P[3], P[2], P[1], P[0]]; q = [P[11], P[10], P[9], P[8], P[7], P[6], P[5], P[4], P[3], P[2], P[1], P[0]]
    B.zug(q, 0, h, m, lambda i, L: [ges(.55), ges(h - .35), *T({1: 9, 2: 3, 3: 9}.get(i, 5 if i in (0, 4) else 8), L)]); G = sg.Polygon(P); flach(B, G, h, 'pave'); hoch(B, G.buffer(.28, join_style='mitre').difference(G.buffer(-.4, join_style='mitre')), h - .02, h + .28, 'dh')
    g = G.buffer(-.12, join_style='mitre'); C = list(sg.polygon.orient(g, 1.).exterior.coords); gel(B, [(*p, h + .26) for p in C], .95, .42, 'dh', range(len(C) - 1), .085)
    for x, y in ((-64., 36.9), (-58.2, 36.9), (-46.4, 36.9), (-40.4, 36.9), (-54.4, 34.), (-50.2, 34.)): statue(B, x, y, h + 1.4, 2., (0, 1), 'st')
    for x in (-60.9, -43.3): statue(B, x, 37.35, 1., 2.3, (0, 1), 'st'); B.kasten(x - .5, 36.9, 0, 1., .95, 1., 'dh')
def kaskade(B):       # östlich: Große Kaskade (1676): Schalen aus Tuffstein und Muscheln, Figuren in den Nischen
    x0, x1, y, h = 43.4, 59.6, 31.2, 5.2; L = x1 - x0; m = 'kst'; sp = [L * (i + .5) / 9 for i in range(9)]; N = sp[::2]; K = sp[1::2]
    B.loch((x0, y), (x1, y), 0, [(0, 0), (L, 0), (L, h), (0, h)], [oeff(u, 1., 1.3, 3., 'b') for u in N], .75, m, 'mos'); B.wand((x0, y - .7), (x1, y - .7), 0, h, 'mos'); B.kasten(x0, y - 3.4, 0, L, 2.75, h, m, 'pave'); hoch(B, sg.box(x0 - .2, y - 3.6, x1 + .2, y + .3), h - .05, h + .22, 'dh', 'pave')
    for u in N: statue(B, x0 + u, y - .32, 1.05, 2., (0, 1), 'mil'); B.leiste([(x0 + u + .82 * math.cos(t), y, 3.35 + .82 * math.sin(t)) for t in np.linspace(0, pi, 9)], .22, .12, 'dh', (0, 1, 0)); B.dreh(x0 + u, y + .05, [(4.38, .02), (4.38, .3), (4.62, .3), (4.62, .02)], 'dh', 8)
    for u in K:
        x = x0 + u; B.kasten(x - .62, y - .1, 0, 1.24, .55, 5., 'mos')
        for i in range(5): z = .95 + i * .9; r = 1.12 - i * .1; B.dreh(x, y + .42, [(z - .42, .12), (z - .18, r * .55), (z, r * .92), (z + .1, r), (z + .1, r * .84), (z + .02, r * .8)], 'mos', 11); B.dreh(x, y + .42, [(z + .05, r * .84), (z + .06, .02)], 'wsl', 11); [B.stab((x + r * .8 * math.cos(a), y + .42 + r * .8 * math.sin(a), z + .06), (x + (r + .08) * math.cos(a), y + .42 + (r + .08) * math.sin(a), max(.3, z - .82)), .035, 'wsl', 4) for a in (.35, 1.1, 1.57, 2.05, 2.8)]
        statue(B, x, y - .3, h + 1.35, 1.9, (0, 1), 'st')
    gel(B, [(x0, y - 3.4, h + .2)] + [(x0 + L * i / 8, y + .05, h + .2) for i in range(9)] + [(x1, y - 3.4, h + .2)], .95, .4, 'dh', range(1, 10), .085)
    # Treppen an beiden Enden, Becken davor
    for s, xa in ((-1, x0), (1, x1)):
        n = 26; A = np.array((xa, y - 1.6)); E = np.array((xa + s * 3.4, y + 7.2)); d = (E - A) / n; q = np.array([-d[1], d[0]]) / np.linalg.norm(d) * 1.25
        for i in range(n): p0, p1 = A + d * i, A + d * (i + 1); B.prisma([tuple(p0 - q), tuple(p0 + q), tuple(p1 + q), tuple(p1 - q)], 0, h * (1 - (i + .5) / n) + .1, m, 'st')
        for v in (-1, 1):
            o = q * v * 1.02; P = [(*(A + (E - A) * i / 4 + o), h * (1 - i / 4) + .22) for i in range(5)]; gel(B, P, .92, .42, 'dh', (0, 2, 4), .085)
            for g, w in zip(P, P[1:]): B.f([(g[0], g[1], 0), (w[0], w[1], 0), (*w[:2], w[2] + .02), (*g[:2], g[2] + .02)], m)
        B.prisma([(xa - .1, y - 3.4), (xa + s * 1.2, y - 3.4), (xa + s * 1.2, y - 1.), (xa - .1, y - .5)], 0, h + .1, m, 'pave')
    c = (x0 + x1) / 2; G = sg.Polygon([(x0 + .6, y + .1), (x1 - .6, y + .1), (x1 - .6, y + 3.5)] + [(c + 7.5 * math.cos(t), y + 3.5 + 3.6 * math.sin(t)) for t in np.linspace(0, pi, 13)] + [(x0 + .6, y + 3.5)]); hoch(B, G.buffer(.3).difference(G.buffer(-.15)), 0, .55, 'dh'); flach(B, G, .36, 'wsl')
def vorplatz(B):       # Mauerbogen um den Vorplatz mit Tor zur Herrenhäuser Straße
    for s in (1, -1):
        P = [(s * 37.3 * math.cos(t), -45. - 37.5 * math.sin(t)) for t in np.linspace(0, math.radians(82.5), 14)]; a, i = [tuple(np.array((0, -45.)) + (np.array(p) - (0, -45.)) * f) for p in P for f in (1.,)], [tuple(np.array((0, -45.)) + (np.array(p) - (0, -45.)) * .982) for p in P]
        for k in range(13):
            T = lambda L: [*ges(3.5)(L), *ges(.5)(L), *auf(L / 2, .5, L * .66, 2.7, 'sb', 'b')]
            for u, v in ((a[k], a[k + 1]), (i[k + 1], i[k])): u, v = (u, v) if s < 0 else (v, u); u, v = v, u; B.wand(u, v, 0, 3.8, 'sg', [T])
            q = [np.array(z) for z in (a[k], a[k + 1], i[k + 1], i[k])]; m = np.mean(q, 0); B.prisma([tuple(z + (z - np.array((0, -45.))) / 37.5 * e) for z, e in zip(q, (.16, .16, -.16, -.16))], 3.75, 3.98, 'dh', 'dh', 'dh')
        for (x, y) in (P[-1], P[0]): B.kasten(x - .7, y - .7, 0, 1.4, 1.4, 4.6, 'dh'); B.kasten(x - .9, y - .9, 4.6, 1.8, 1.8, .3, 'dh'); B.dreh(x, y, [(4.9, .3), (5.05, .16), (5.5, .62), (5.95, .55), (6.3, .1)], 'dh', 9)
    for x in (-15.5, -10.5, -7.5, 7.5, 10.5, 15.5): B.dreh(x, -33.2, [(0, .34), (.5, .42)], 'kb', 8); B.stab((x, -33.2, .45), (x, -33.2, 1.2), .06, 'stamm', 6); B.dreh(x, -33.2, [(.95, .05), (1.1, .5), (1.5, .72), (1.9, .5), (2.1, .05)], 'grf', 8)
def parterre(B):       # Großes Parterre mit Glockenfontäne; eigenes System, Mitte = Fontäne, minimal gedreht wie im Luftbild
    B.system(-2, 141, -.022); kr = lambda r: sg.Point(0, 0).buffer(r, quad_segs=14); H = 'grf'
    for s in (1, -1):
        for v0, v1 in ((-69., -23.8), (23.8, 70.)): pass
    ras = [sg.box(-3.7, -69, 3.7, -17), sg.box(-3.7, 17, 3.7, 70)] + [sg.box(min(s * a, s * b), c, max(s * a, s * b), d) for s in (1, -1) for a, b, c, d in ((46.2, 53.4, -69, -7.6), (46.2, 53.4, -3.6, 3.6), (46.2, 53.4, 7.6, 70), (17., 42.6, -3.6, 3.6), (58., 92., -3.6, 3.6))]
    ras += [kr(24).difference(kr(17.2)).intersection(sg.box(*b)) for b in ((-30, -30, -5.4, -5.4), (5.4, -30, 30, -5.4), (-30, 5.4, -5.4, 30), (5.4, 5.4, 30, 30))]
    for g in ras: flach(B, g, .1, 'rasen')
    # Schwungfeld (oben rechts gezeichnet, sonst gespiegelt)
    F = sg.box(8.2, -69., 41.4, -8.2).difference(kr(27.6)); innen = F.buffer(-1.7, join_style='mitre')
    c = lambda x, y: (x + 2 - 0., y - 141.)       # Bildmaß → Feldmaß
    S_ = glatt([c(*p) for p in ((38.6, 81.4), (34.5, 81.4), (31.2, 80.2), (28.6, 81.6), (28.4, 84.4), (31., 85.4), (32.6, 83.), (32., 79.2), (28.6, 76.), (23., 74.8), (16.4, 77.), (11.6, 82.6), (10.2, 89.4), (12.4, 95.4), (17.4, 99.6), (24.6, 101.4), (25., 105.6), (30.8, 107.8), (35.6, 112.4), (37.4, 118.4), (35.8, 124.6), (31., 128.2), (26.6, 127.2), (25., 123.6), (27.2, 121.2), (29.4, 123.)) ], 4)
    fa = [glatt([c(*p) for p in q], 4) for q in (((28., 87.), (26.4, 91.), (22., 94.6)), ((29., 87.4), (28.6, 92.), (26.2, 97.)), ((30.2, 87.4), (31., 92.), (30.6, 97.)), ((31.4, 87.), (33.4, 90.8), (35.2, 94.6)), ((27., 86.), (23., 88.4), (18.6, 89.)), ((26.8, 84.4), (22.4, 84.), (18.2, 81.)), ((24., 121.6), (21., 118.4), (15.6, 116.8)), ((25., 120.), (23.4, 116.), (19.4, 112.4)), ((26.6, 119.2), (26.6, 115.), (24.8, 111.)), ((28., 119.2), (30., 115.6), (30.6, 112.6)), ((14., 103.), (15.6, 106.6), (19.4, 108.)), ((14.4, 108.6), (17., 105.6), (17.4, 101.8)), ((31., 98.4), (34., 100.4), (35.6, 104.)), ((36.4, 98.), (33.4, 101.), (30.4, 102.6)))]
    # Kreisfeld außen
    A = sg.box(59., -69., 92.4, -7.8); u0, v0 = 75.7, -38.4
    R = [A.buffer(-2.6, join_style='mitre').exterior]; kap = sg.LineString([(u0, v0 - 9.4), (u0, v0 + 9.4)]).buffer(6.6, quad_segs=5); kap = kap.intersection(sg.box(u0 - 6.6, v0 - 15., u0 + 6.6, v0 + 15.))
    W1 = R[0].buffer(.36, join_style='mitre').union(kap.exterior.buffer(.36)); hk = []
    for k in (1, -1):
        w = [glatt([(u0, v0 + k * 17.6), (u0 + e * 3., v0 + k * 15.8), (u0 + e * 6.6, v0 + k * 17.6), (u0 + e * 5.6, v0 + k * 20.6), (u0 + e * 3., v0 + k * 19.6)], 4) for e in (1, -1)]; W1 = W1.union(so.unary_union([band(p, .62) for p in w])).union(so.unary_union([band(glatt([(u0 + e * 13.9, v0 + k * 21.4), (u0 + e * 9.6, v0 + k * 21.4), (u0 + e * 7.6, v0 + k * 24.), (u0 + e * 7.4, v0 + k * 27.8)], 4), .5) for e in (1, -1)]))
        hk += [band([(u0 + 1.5 * math.sin(t), v0 + k * (19.4 + 1.5 * math.cos(t))), (u0 + 8. * math.sin(t), v0 + k * (19.2 + 8. * math.cos(t)))], .85) for t in np.radians((-52, -35, -17, 0, 17, 35, 52))]
    kreis = [sg.Point(u0 + e * 10.6, v0).buffer(3.5, quad_segs=6) for e in (1, -1)]; W1 = W1.difference(so.unary_union(kreis)).union(so.unary_union([g.buffer(.35).difference(g) for g in kreis]))
    M = [(1, 1), (-1, 1), (1, -1), (-1, -1)]
    for a, b in M:
        t = lambda g: sa.scale(g, a, b, origin=(0, 0)); weiss, dick = band(S_, .55), band(S_, 2.1).difference(band(S_, .56))
        hf = so.unary_union([band(p, .62) for p in fa]).difference(band(S_, 2.4)); flach(B, t(innen), .1, 'rasen2'); hoch(B, t(F.difference(innen.buffer(.5, join_style='mitre'))), 0, .62, H); flach(B, t(innen.buffer(.5, join_style='mitre').difference(innen)), .13, 'zwk'); hoch(B, t(dick.intersection(innen)), .08, .42, H); flach(B, t(weiss.intersection(innen)), .16, 'zwk'); hoch(B, t(hf.intersection(innen)), .08, .36, 'baum')
        flach(B, t(A.buffer(-1., join_style='mitre')), .1, 'rasen2'); hoch(B, t(A.difference(A.buffer(-1., join_style='mitre'))), 0, .62, H); flach(B, t(W1), .16, 'zwk'); [hoch(B, t(g), .08, .38, H) for g in hk]; [flach(B, t(g), .18, 'zrk') for g in kreis]
        for x in (u0,): [B.dreh(a * x, b * (v0 + k * 19.4), [(.1, .5), (.8, .55), (1.2, .1)], H, 8) for k in (1, -1)]
        for x0, x1, vv in ((8.2, 41.4, (-60, -52, -44, -36, -28)), (59., 92.4, (-61, -53, -45, -37, -29, -21, -13))):
            for x in (x0, x1): [eibe(B, a * x, b * v) for v in vv]
        for x, v in ((8.2, -69.4), (41.6, -69.4), (58.8, -69.4), (92.6, -69.4), (41.6, -7.4), (58.8, -7.6), (92.6, -7.6), (19.6, -19.6)): B.kasten(a * x - .5, b * v - .5, 0, 1., 1., 1.25, 'st'); B.kasten(a * x - .6, b * v - .6, 1.2, 1.2, 1.2, .14, 'st'); statue(B, a * x, b * v, 1.34, 2.3, (0, -1), 'mil')
    # Glockenfontäne
    hoch(B, kr(11.).difference(kr(10.2)), 0, .72, 'st'); flach(B, kr(10.3), .45, 'wsl'); hoch(B, kr(1.5), .3, .9, 'st')
    def strahl(r0, r1, h, n, d, z0=.5, k=9, th=.05):
        for i in range(n):
            t = 2 * pi * i / n; P = [((r0 + (r1 - r0) * j / k) * math.cos(t + d * j / k), (r0 + (r1 - r0) * j / k) * math.sin(t + d * j / k), z0 + (h - z0) * (1 - ((j / k - q) / (1 - q if j / k > q else q)) ** 2)) for q in (.42,) for j in range(k + 1)]; [B.stab(p, q_, th, 'wsl', 4) for p, q_ in zip(P, P[1:])]
    strahl(.5, 4., 4.6, 14, .1, .8, 8, .06); strahl(9.6, 3.4, 2.6, 24, .55, .5, 8, .05); strahl(1., 7.4, 3.2, 20, -.3, .7, 8, .05); B.dreh(0, 0, [(.8, .22), (3., .14), (5.4, .1), (6.4, .02)], 'wsl', 7)
    B.system()
def bau(B):
    schloss(B); [fluegel(B, s) for s in (1, -1)]; B.licht = list(B.net.v); hof(B); grotte(B); kaskade(B); vorplatz(B); parterre(B)
    flach(B, sg.Polygon([(-104, 36), (100, 33), (104, 212), (-100, 217)]).union(sg.box(-31, -15.2, 31, 38)).union(sg.box(-66, 30, 66, 40)).union(sg.Point(0, -45).buffer(36.6).union(sg.box(-36, -45, 36, -31))), .03, 'kie')
    for K in ((-31.4, 31.4, -30.6, -16.3, .2, 10.7), (-39.5, -32.6, -37., -30.8, .2, 4.4), (32.6, 39.5, -37., -30.8, .2, 4.4)): kern(B, *K)
    for s in (1, -1): B.prisma([(s * x, y) for x, y in ((27.2, -15.), (28.9, 36.5), (36.6, 36.3), (33.6, -15.))], .2, 4.3, 'dark'); B.prisma([(s * x, y) for x, y in ((27.2, -15.), (27.5, -6.2), (33.9, -6.2), (33.6, -15.))], 4.3, 9.3, 'dark'); kern(B, *sorted((s * 32.4, s * 37.)), -29.9, -16.3, .2, 4.4)
def kern(B, x0, x1, y0, y1, z0, z1): B.kasten(x0, y0, z0, x1 - x0, y1 - y0, z1 - z0, 'dark', 'dark', 'dark')
