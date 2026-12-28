# Expowal (Pavillon der Hoffnung, Expo 2000): Umriss OSM (w26413740); Schale, Rippen, Glaswand und Schwanzflosse nach den Fotos 20230320_Pavilion_of_Hope_Expo_2000_01/02.jpg, Hannover_Expo-Wal-2009.jpg, Pavilion_of_Hope_(Expo_2000)_01.jpg (Wikimedia Commons, nur angesehen)
# Höhen aus dem Größenvergleich geschätzt (Scheitel rund 14,5 m, Flosse rund 21 m); x = Süden (Teich), +y = Westen
from modell import *
BLICK = -1.75; RAHMEN = (1, 0, 8.5, 41)
DA, BR, BI, ST = 'sf', 'hex:7b4a30', 'hex:5a3828', 'hex:6e675d'       # Metallschindeln, Rippen, Untersicht, Stahl der Flosse
UM = [(26.6, 1.2), (24.1, -3.9), (20.5, -8.3), (16.3, -11.6), (11.4, -14.1), (2.6, -15.6), (-7.9, -15.2), (-17.0, -13.1), (-24.6, -10.2), (-32.6, -5.8), (-37.1, -2.9), (-40.1, 1.3), (-40.6, 6.4), (-38.0, 10.7), (-32.0, 13.9), (-25.5, 15.6), (-16.9, 15.4), (-9.5, 14.0), (-2.6, 11.3), (4.6, 7.9), (10.8, 6.0), (14.6, 5.4), (18.6, 5.3), (22.6, 4.4), (25.6, 2.9)]
CX, CY, H = -7., .2, 14.5
_g = sg.Polygon(UM); _w = np.linspace(-pi, pi, 721)
def _strahl(w):
    c = _g.exterior.intersection(sg.LineString([(CX, CY), (CX + 90 * math.cos(w), CY + 90 * math.sin(w))])); p = [q for q in (c.geoms if hasattr(c, 'geoms') else [c])]; return max(math.hypot(q.x - CX, q.y - CY) for q in p)
_r = np.array([_strahl(w) for w in _w]); _k = np.exp(-(np.arange(-24, 25) / 9.) ** 2); _k /= _k.sum(); _r = np.convolve(np.r_[_r[-25:-1], _r, _r[1:25]], _k, 'valid')
def norm(w): return (w + pi) % (2 * pi) - pi
def R(w): return float(np.interp(norm(w), _w, _r))
def heb(w): return 5.4 * math.exp(-(norm(w - 2.99) / .50) ** 2) + 2.6 * math.exp(-(norm(w - .22) / .30) ** 2)       # Maul im Norden und Heck im Süden sind angehoben
def z_(w, t, bein=False):
    t = max(0., min(1., t)); z = H * max(0., 1 - t ** 2.2) ** .62; te = kante(w); f = 1. if t <= te else max(0., 1 - ((t - te) / max(1e-6, 1 - te)) ** 1.3); return z + heb(w) * t ** 4 * f
BE = sorted([2.62, 2.25, 1.87, 1.40, .86, .50, -.10, -.42, -.78, -1.18, -1.62, -2.05, -2.42, -2.82])       # Rippen (Winkel um die Mitte)
def kante(w):
    w = norm(w); L = [BE[-1] - 2 * pi] + BE + [BE[0] + 2 * pi]
    for a, b in zip(L, L[1:]):
        if a <= w <= b: s = (w - a) / (b - a); q = math.sin(pi * s) ** .85; return .875 + .085 * q if b - a > .7 else .875 - min(.13, .30 * (b - a)) * q
    return .87
def P(w, t, d=0.):
    r = R(w) * t; return np.array([CX + r * math.cos(w), CY + r * math.sin(w), z_(w, t) + d])
def bau(B):
    if not B.karte: B.platte((0, 0, -.035), (1, 0, 0), (0, 1, 0), _g.buffer(3.2).union(sg.Point(28, 4).buffer(6)).union(sg.Point(-33, -6).buffer(6)), 'nass', 0., (0, 0, 1))       # Boden unter dem Überhang (stadtbild.py schneidet ihn dort aus)
    # ---- Dachhaut: Spalten laufen schraubenförmig, damit der Versatz (Wirbel) genau auf einer Spalte liegt ----
    N, M = 168, 22; DR = -1.05; W0 = 1.02; A = [W0 + 2 * pi * j / N for j in range(N + 1)]; S = [(i / M) ** .9 for i in range(M + 1)]
    ver = lambda j, s: .62 * max(0., 1 - j / (N * .42)) ** .8 * min(1, max(0, (s - .06) / .2))
    def Q(j, s, d=0.): w = A[j] + DR * (1 - s); te = kante(A[j]) * s + kante(w) * 0; return P(w, te * 1., d)
    V, UV = [], []
    for i, s in enumerate(S):
        for j in range(N + 1): V.append(tuple(B.T(Q(j, s, ver(j, s))))); UV.append((A[j] * R(A[j]) * .9, s * 21.))
    F = []
    for i in range(M):
        for j in range(N): a, b, c, d = i * (N + 1) + j, i * (N + 1) + j + 1, (i + 1) * (N + 1) + j + 1, (i + 1) * (N + 1) + j; F += [[a, c, b][::1], [a, d, c][::1]] if i else [[a, d, c]]
    B.net.grid(V, F, DA, UV, 0, True)
    for a, b in zip(S, S[1:]):       # Stirn des Versatzes
        p, q, r, t = Q(0, a, ver(0, a)), Q(0, b, ver(0, b)), Q(0, b), Q(0, a); B.f([tuple(p), tuple(q), tuple(r - [0, 0, .05]), tuple(t - [0, 0, .05])], 'zugs')
    # Lüftungsband am Scheitel entlang des Versatzes
    L = [tuple(Q(0, s, ver(0, s) + .12)) for s in np.linspace(.03, .34, 9)]; B.leiste(L, 1.5, .42, 'zugs'); L = [tuple(Q(N // 2, s, .10)) for s in np.linspace(.02, .16, 5)]; B.leiste(L, 1.5, .36, 'zugs')
    for s_, j in ((.30, 90), (.34, 96), (.38, 101)): p = Q(j, s_); B.kasten(p[0] - .5, p[1] - .35, p[2] - .3, 1., .7, .75, 'zugs', 'zugs')
    # Rand: Metallkante, darunter Brettschichtholz; Untersicht
    o = [Q(j, 1., ver(j, 1.)) for j in range(N + 1)]; AU = [np.array([math.cos(w), math.sin(w), 0]) for w in A]
    for j in range(N):
        p, q, a, b = o[j], o[j + 1], AU[j], AU[j + 1]; h0, h1 = ver(j, 1), ver(j + 1, 1)
        for d0, d1, e, m in ((0, -.16, .05, 'zugs'), (-.16, -.92, 0., BR)):
            f = [p + a * e + [0, 0, d0], q + b * e + [0, 0, d0], q + b * e + [0, 0, d1 - h1], p + a * e + [0, 0, d1 - h0]] if m == BR else [p + a * e + [0, 0, d0], q + b * e + [0, 0, d0], q + b * e + [0, 0, d1], p + a * e + [0, 0, d1]]
            for t in ((0, 1, 2), (0, 2, 3)): B.f([tuple(f[i]) for i in t], m)
    # Untersicht von der Kante bis hinter die Glaswand
    SU = np.linspace(.52, 1, 9); V, UV = [], []
    for s in SU:
        for j in range(N + 1): V.append(tuple(B.T(Q(j, s, -.62 - .28 * s ** 6)))); UV.append((A[j] * 14, s * 20))
    F = [t for i in range(8) for j in range(N) for t in ([i * (N + 1) + j, i * (N + 1) + j + 1, (i + 1) * (N + 1) + j + 1], [i * (N + 1) + j, (i + 1) * (N + 1) + j + 1, (i + 1) * (N + 1) + j])]; B.net.grid(V, F, BI, UV, 0, True)
    # ---- Rippen: vom Dachrand in weitem Bogen zum Boden ----
    for w in BE:
        t_ = np.array([-math.sin(w), math.cos(w), 0]); rad = np.array([math.cos(w), math.sin(w), 0]); T = np.r_[np.linspace(.60, .9, 7), np.linspace(.925, 1, 8)]; te = kante(w)
        pt = [P(w, t, -.70 if t < te - .02 else -.70 * max(0, 1 - (t - te + .02) / .05)) for t in T]; ab = []
        for i in range(len(pt)): d = pt[min(i + 1, len(pt) - 1)] - pt[max(i - 1, 0)]; d /= np.linalg.norm(d); n = np.array([*(rad[:2] * d[2] * -1), d @ rad]); n = n if n @ (rad + [0, 0, 1]) > 0 else -n; ab.append(n / np.linalg.norm(n))
        pt[-1][2] = 0.; tf = [1.25 - .15 * t for t in np.linspace(0, 1, len(pt))]; inn = [p - n * h for p, n, h in zip(pt, ab, tf)]; inn[-1][2] = 0.; b = .29
        for i in range(len(pt) - 1):
            a0, a1, i0, i1 = pt[i], pt[i + 1], inn[i], inn[i + 1]
            for s in (-1, 1): f = [a0 + t_ * b * s, a1 + t_ * b * s, i1 + t_ * b * s, i0 + t_ * b * s]; B.f([tuple(q) for q in (f if s < 0 else f[::-1])], BR)
            B.f([tuple(q) for q in (i0 - t_ * b, i1 - t_ * b, i1 + t_ * b, i0 + t_ * b)], BR); u = ab[i] * .03; v = ab[i + 1] * .03; e = b + .05; f = [a0 + u - t_ * e, a1 + v - t_ * e, a1 + v + t_ * e, a0 + u + t_ * e]; B.f([tuple(q) for q in f[::-1]], 'zugs')
            for s in (-1, 1): g = [a0 + u + t_ * e * s, a1 + v + t_ * e * s, a1 - v * 2 + t_ * e * s, a0 - u * 2 + t_ * e * s]; B.f([tuple(q) for q in (g if s < 0 else g[::-1])], 'zugs')
        p = P(w, .985); B.system(p[0], p[1], w); B.kasten(-1.1, -.55, 0, 1.9, 1.1, .28, 'be'); B.system()
    # ---- Glaswand ----
    n = 46; tg = lambda w: .655 - .10 * math.exp(-(norm(w - 2.99) / .55) ** 2); C = [(lambda w: (CX + R(w) * tg(w) * math.cos(w), CY + R(w) * tg(w) * math.sin(w), w))(-pi + 2 * pi * i / n) for i in range(n)]
    un = lambda x, y, w: z_(w, tg(w)) - .75
    for i in range(n):
        b, a = C[i], C[(i + 1) % n]; L = math.dist(a[:2], b[:2]); top = (un(*a) + un(*b)) / 2 + .35; wm = math.atan2((a[1] + b[1]) / 2 - CY, (a[0] + b[0]) / 2 - CX); sued = abs(norm(wm - .3)) < 1.35; z0 = 1.75 if sued else .35; T = []; k = 2 if L > 1.7 else 1; zz = [z0, 3.1 if sued else 2.55, 4.55, 5.75, 7.0, 8.4, 9.8]; zz = [q for q in zz if q < top - .9] + [top - .55]
        for g, (p, q) in enumerate(zip(zz, zz[1:])):
            for e in range(k):
                r = (i * 7 + g * 3 + e * 5) % 11; T += fen(L * (e + .5) / k, p + .05, L / k - .1, q - p - .1, 'r', 1, 1, BR if g in (0, 2) and r % 3 == 0 else 'tm', 'hi' if r < 4 and g in (0, 1, 2) else 'dim' if r < 8 else None, .05)
        if sued and i % 3 == 0: T += fen(L / 2, .55, .9, .6, 'r', 1, 1, 'tm', 'dim')
        B.wand(a[:2], b[:2], 0, top, 'ws' if False else 'tm', T)
        if sued: d = np.array([math.cos(wm), math.sin(wm)]) * .06; f = [(a[0] + d[0], a[1] + d[1]), (b[0] + d[0], b[1] + d[1])]; B.f([(*f[1], .02), (*f[0], .02), (*f[0], 1.62), (*f[1], 1.62)][::-1], 'ws')
    B.prisma([(CX + (x - CX) * .90, CY + (y - CY) * .90) for x, y, _ in C], .05, 7.6, 'dark', 'dark')
    # umlaufende Galerie im Obergeschoss mit Geländer
    zg = 4.3; ga = lambda i, f: (lambda c: (CX + (c[0] - CX) * f, CY + (c[1] - CY) * f))(C[i % n])
    for i in range(n):
        q = [ga(i, 1.005), ga(i + 1, 1.005), ga(i + 1, 1.10), ga(i, 1.10)]; B.f([(*p, zg) for p in q][::-1], 'kc'); B.f([(*p, zg - .22) for p in q], 'tm'); B.f([(*q[3], zg - .22), (*q[2], zg - .22), (*q[2], zg), (*q[3], zg)][::-1], 'tm'); g = ga(i, 1.09), ga(i + 1, 1.09)
        [B.stab((*g[0], zg + h), (*g[1], zg + h), r, 'zugs', 5) for h, r in ((1.05, .03), (.28, .014), (.54, .014), (.80, .014))]; B.stab((*g[0], zg), (*g[0], zg + 1.05), .025, 'zugs', 5)
        if i % 4 == 0: B.stab((*g[0], 0), (*g[0], zg - .2), .08, 'zugs', 8)
    # Freitreppe unter dem Maul im Norden, Brücke zur Galerie
    x0 = -31.6; wx = CX + (C[0][0] - CX) * 1.08
    for i in range(24): y = -9.6 + .31 * i; B.kasten(x0, y, .18 * i + .06, 2.4, .33, .06, 'zugs', None, 'zugs')
    for s in (-.06, 2.4): B.leiste([(x0 + s + .03, -9.7, 0.02), (x0 + s + .03, -2.2, 4.3)], .3, .05, 'tm', (1 if s > 0 else -1, 0, 0)); [B.stab((x0 + s + .03, -9.6, h), (x0 + s + .03, -2.2, 4.3 + h), r, 'zugs', 5) for h, r in ((1.0, .03), (.5, .015), (.75, .015))]; [B.stab((x0 + s + .03, y, .58 * (y + 9.6)), (x0 + s + .03, y, .58 * (y + 9.6) + 1.), .025, 'zugs', 5) for y in np.arange(-9.6, -2.3, 1.2)]
    B.kasten(x0 - .1, -2.2, zg - .2, wx - x0 + .3, 3.6, .2, 'tm', 'kc', 'tm'); [B.stab((x0, y, zg + h), (wx, y, zg + h), r, 'zugs', 5) for y in (-2.15, 1.35) for h, r in ((1.05, .03), (.55, .015), (.8, .015))]; [B.stab((x, y, 0), (x, y, zg + 1.05), .06, 'zugs', 8) for x in (x0 + .1, x0 + 4.2) for y in (-2.1, 1.3)]
    # niedrige Steinmauer um das Maul, Mauerbank
    wa = np.linspace(2.30, 3.80, 26)
    for a, b in zip(wa, wa[1:]):
        if 3.42 < a < 3.66: continue
        q = [(CX + (R(w) + e) * math.cos(w), CY + (R(w) + e) * math.sin(w)) for w, e in ((a, 1.5), (b, 1.5), (b, 2.05), (a, 2.05))]; B.prisma(q, 0, .85, 'dq', 'st')
    # ---- Schwanzflosse ----
    r_ = .24; a = np.array([.875, .484, 0]); q = np.array([-.484, .875, 0]); FU = np.array([26.8, 2.7, 0]); sp = np.array([.875 * .82, .484 * .82, .57]); qu = q * .95 - np.array([0, 0, .33]); TT = np.array([35.6, 8.2, 18.3]); FL = lambda w, b: TT + qu * w + sp * (b - 3.2)
    def spline(K, m=7):
        n = len(K); K = [np.array(k, float) for k in K]; L = []
        for i in range(n):
            a_, b_, c_, d_ = (K[(i + e) % n] for e in (-1, 0, 1, 2)); L += [tuple(.5 * (2 * b_ + (c_ - a_) * t + (2 * a_ - 5 * b_ + 4 * c_ - d_) * t * t + (3 * b_ - a_ - 3 * c_ + d_) * t ** 3)) for t in np.arange(m) / m]
        return L
    K = [(0, -.9), (-3.4, -.35), (-6.6, 1.2), (-8.9, 3.3), (-10.1, 5.0), (-9.5, 5.7), (-7.2, 5.7), (-4.0, 5.6), (-1.6, 5.3), (0, 4.1), (1.6, 5.3), (4.0, 5.6), (7.2, 5.7), (9.5, 5.7), (10.1, 5.0), (8.9, 3.3), (6.6, 1.2), (3.4, -.35)]
    L = spline(K); [B.stab(tuple(FL(*u)), tuple(FL(*v)), r_, ST, 9) for u, v in zip(L, L[1:] + L[:1])]
    IN = spline([(0, .15), (-3.3, .65), (-6.2, 2.1), (-8.2, 3.9)] , 1); IN = [(-8.6, 4.2), (-7.4, 3.0), (-5.6, 1.75), (-3.3, .75), (-1.2, .2), (0, .1), (1.2, .2), (3.3, .75), (5.6, 1.75), (7.4, 3.0), (8.6, 4.2)]
    [B.stab(tuple(FL(*u)), tuple(FL(*v)), .14, ST, 7) for u, v in zip(IN, IN[1:])]
    AUS = [(-9.2, 3.7), (-8.0, 2.3), (-6.0, .85), (-3.5, -.3), (-1.3, -.8), (0, -.9), (1.3, -.8), (3.5, -.3), (6.0, .85), (8.0, 2.3), (9.2, 3.7)]; [B.stab(tuple(FL(*u)), tuple(FL(*v)), .09, ST, 6) for u, v in zip(IN, AUS)]
    # Schaft: Fachwerk aus zwei Rohrpaaren, das sich in zwei Arme teilt
    kl = [FL(s * 1.0, -.9) for s in (-1, 1)]; ob = [FL(s * 3.1, 5.55) for s in (-1, 1)]; tie = np.array([-.72, -.40, .0]) * 1.15
    for s, k, o_ in zip((-1, 1), kl, ob):
        f0 = FU + q * s * 1.55; f1 = f0 + tie * 1.4
        for u, v, r in ((f0, k, r_), (f1, k + tie * .9, r_ * .8), (k, o_, r_), (k + tie * .9, o_, r_ * .6)): B.stab(tuple(u), tuple(v), r, ST, 9)
        for i in range(8): g = lambda u, v, t: u + (v - u) * t; B.stab(tuple(g(f0, k, i / 8)), tuple(g(f1, k + tie * .9, (i + .5) / 8)), .09, ST, 6); B.stab(tuple(g(f1, k + tie * .9, (i + .5) / 8)), tuple(g(f0, k, (i + 1) / 8)), .09, ST, 6)
        for i in range(4): g = lambda u, v, t: u + (v - u) * t; B.stab(tuple(g(k, o_, i / 4)), tuple(g(k + tie * .9, o_, (i + .5) / 4)), .07, ST, 6); B.stab(tuple(g(k + tie * .9, o_, (i + .5) / 4)), tuple(g(k, o_, (i + 1) / 4)), .07, ST, 6)
    for i in range(9): g = lambda s, t: FU + q * s * 1.55 + (kl[(s + 1) // 2] - FU - q * s * 1.55) * t; B.stab(tuple(g(-1, i / 8)), tuple(g(1, i / 8)), .10, ST, 6); (i < 8) and B.stab(tuple(g(-1 if i % 2 else 1, i / 8)), tuple(g(1 if i % 2 else -1, (i + 1) / 8)), .08, ST, 6)
    m = (kl[0] + kl[1]) / 2; e = P(.05, .55, .1); B.stab(tuple(m), tuple(e), .055, 'iron', 6); B.stab(tuple(FL(-3.3, .75)), (31.5, 13.4, .1), .045, 'iron', 6); B.stab(tuple(FL(3.3, .75)), (36.2, -1.8, .1), .045, 'iron', 6)
    B.system(FU[0] - .8, FU[1] - .4, .505); B.kasten(-1.7, -2.4, 0, 3.4, 4.8, .5, 'be'); B.system(); [B.kasten(x - .4, y - .4, 0, .8, .8, .35, 'be') for x, y in ((31.5, 13.4), (36.2, -1.8))]
