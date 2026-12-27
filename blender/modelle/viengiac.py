# Pagode Viên Giác (1987–1993, Tran Phong Luu): Grundriss OSM (w113497672), Turm 24 m (Wikipedia); Halle, Vorbau, Turm und Quan-Âm-Figur nach den Fotos Pagode_Mittelfeld_09.jpg und Vien-Giac-Pagode_Hannover.jpg (Wikimedia Commons, nur angesehen)
# -y = Norden = Schauseite zum Hof. Lage des Turms aus dem Foto bestimmt (in OSM nicht enthalten); Flügel hinten: kein Foto außer dem Giebel, schlicht gehalten
from modell import *
from modell import _bo
BLICK = 1.35; RAHMEN = (-3, -20, 9, 27)
P, Z, H, RB, LI = 'plg', 'kbr', 'hex:3a2323', 'hex:8a4326', 'hex:4c2c3a'       # Putz, Dachziegel, dunkles Holz, rotbraune Bänder, violettbraune Pfosten
def ziegeldach(B, a, b, c_, d, m=None, n=8, durch=0., nw=None):       # gewölbte Dachfläche: Traufe a→b, First d→c_; durch = Durchhang; mit Rundziegelreihen
    a, b, c_, d = (np.array(v, float) for v in (a, b, c_, d)); m = m or Z; k = 6
    p = lambda u, t: (a + (b - a) * u) * (1 - t) + (d + (c_ - d) * u) * t - np.array([0, 0, durch * 4 * t * (1 - t)])
    g = np.linspace(0, 1, k + 1); V = [tuple(B.T(p(u, t))) for t in g for u in np.linspace(0, 1, 3)]; L = np.linalg.norm(b - a); M = np.linalg.norm(d - a); B.net.grid(V, [[j * 3 + i, j * 3 + i + 1, (j + 1) * 3 + i + 1, (j + 1) * 3 + i] for j in range(k) for i in range(2)], m, [(u * L, t * M) for t in g for u in np.linspace(0, 1, 3)], 0, True)
    nn = np.cross(b - a, d - a); nn = nn if nn[2] > 0 else -nn
    for i in range(max(2, round(L / .42)) + 1): u = i / max(2, round(L / .42)); B.leiste([tuple(p(u, t)) for t in g], .16, .09, m, tuple(nn))
    return p
def bau(B):
    if not B.karte: B.platte((0, 0, -.035), (1, 0, 0), (0, 1, 0), sg.box(-19, -27, 18, -18.5).union(sg.Point(-15.3, -26.4).buffer(5.6)), 'nass', 0., (0, 0, 1))       # Boden unter dem Überhang (stadtbild.py schneidet ihn dort aus)
    # ---- Halle mit geschwungenem Giebeldach (First Nord–Süd) ----
    xm, hw, yn, ys = .8, 12.7, -19.7, 1.5; zf, zt = 16.2, 9.0
    prof = lambda t: (hw * 1.04 * t, zf - (zf - zt) * (t * 1.16 - .16 * t * t) + .0) ; ts = np.linspace(0, 1.06, 9)
    D = [(prof(t)[0], prof(t)[1] + (max(0, t - .86) * 1.8)) for t in ts]
    um = [(xm - x, z) for x, z in D[:-1][::-1]] + [(xm + x, z) for x, z in D[1:-1]]
    F = [(xm - hw, 0)] + [(max(xm - hw, min(xm + hw, x)), z - .05) for x, z in um] + [(xm + hw, 0)]
    # Giebelwand Nord mit echten Öffnungen: Eingangshalle, Rundfenster
    u = lambda x: (xm + hw) - x       # Wand läuft von Ost nach West (Außenseite Norden)
    rund = lambda x, z, r: [(u(x) + r * math.cos(t), z + r * math.sin(t)) for t in np.linspace(0, 2 * pi, 29)[:-1]]
    B.loch((xm + hw, yn), (xm - hw, yn), 0, [(u(x), z) for x, z in F], [rund(xm, 12.6, .82), rund(xm + 5.9, 6.9, .92), rund(xm - 5.9, 6.9, .92), [(u(xm + 3.3), 2.35), (u(xm - 3.3), 2.35), (u(xm - 3.3), 8.7), (u(xm + 3.3), 8.7)]], .35, P)
    for x, z, r, l in ((xm, 12.6, .82, .8), (xm + 5.9, 6.9, .92, 1.1), (xm - 5.9, 6.9, .92, 1.1)):
        B.net.face([B.T((x - r * math.cos(t), yn + .2, z + r * math.sin(t))) for t in np.linspace(0, 2 * pi, 25)[:-1]], 'wn', [(.5 + .5 * math.cos(t), .5 + .5 * math.sin(t)) for t in np.linspace(0, 2 * pi, 25)[:-1]], l); B.leiste([(x - (r + .08) * math.cos(t), yn - .01, z + (r + .08) * math.sin(t)) for t in np.linspace(0, 2 * pi, 25)[:-1]], .24, .08, H, (0, -1, 0), True)
        [B.leiste(q, .05, .05, H, (0, -1, 0)) for q in ([(x - r, yn + .17, z), (x + r, yn + .17, z)], [(x, yn + .17, z - r), (x, yn + .17, z + r)])]
    B.wand((xm - hw, yn), (xm - hw, ys), 0, zt + .3, P, [q for i in range(4) for q in fen(3.5 + 4.6 * i, 5., 1.5, 2., 'r', 2, 2, 'holz')]); B.wand((xm + hw, ys), (xm + hw, yn), 0, zt + .3, P, [q for i in range(4) for q in fen(3.5 + 4.6 * i, 5., 1.5, 2., 'r', 2, 2, 'holz')])
    B.wand((xm - hw, ys), (xm + hw, ys), 0, zf, P, [], [(x - xm + hw, zf - z) for x, z in F])
    y0, y1 = yn - 1.0, ys + .5
    for s in (-1, 1):
        for (xa, za), (xb, zb) in zip(D, D[1:]):
            p = [(xm + s * xa, y0, za), (xm + s * xb, y0, zb), (xm + s * xb, y1, zb), (xm + s * xa, y1, za)]; B.f(p, Z); q = [(x, y, z - .28) for x, y, z in p]; B.f(q[::-1], H); B.f([p[0], p[1], q[1], q[0]], H); B.f([p[3], p[2], q[2], q[3]], H)
        p = D[-1]; B.f([(xm + s * p[0], y0, p[1]), (xm + s * p[0], y1, p[1]), (xm + s * p[0], y1, p[1] - .28), (xm + s * p[0], y0, p[1] - .28)], H)
        n = 44
        for i in range(n): y = y0 + .25 + (y1 - y0 - .5) * i / (n - 1); B.leiste([(xm + s * x, y, z) for x, z in D], .2, .1, Z, (s * .4, 0, 1))
        B.leiste([(xm + s * x, y0 + .1, z + .05) for x, z in D], .34, .22, Z, (s * .4, 0, 1))
        for t in np.linspace(.12, .96, 8): x, z = prof(t); B.kasten(xm + s * x - .11, y0 + .05, z - .62, .22, 1.2, .3, H, None, H)       # Pfettenköpfe
    B.stab((xm, y0, zf + .1), (xm, y1, zf + .1), .26, Z, 10); B.kasten(xm - .16, y0 - .05, zf + .1, .32, .5, 1.5, H); B.kasten(xm - .22, y0 - .1, zf + 1.5, .44, .6, .16, H)
    # Eingangshalle: rot ausgeleuchtet, Türen, Lichtband
    q = lambda x0, x1, y, z0, z1: [(x1, y, z0), (x0, y, z0), (x0, y, z1), (x1, y, z1)]
    B.f(q(xm - 3.3, xm + 3.3, yn + 2.4, 2.35, 8.7), 'hex:7a3a22'); B.f([(xm - 3.3, yn, 8.7), (xm + 3.3, yn, 8.7), (xm + 3.3, yn + 2.4, 8.7), (xm - 3.3, yn + 2.4, 8.7)], 'plo')
    for s in (-1, 1): B.f([(xm + s * 3.3, yn, 2.35), (xm + s * 3.3, yn + 2.4, 2.35), (xm + s * 3.3, yn + 2.4, 8.7), (xm + s * 3.3, yn, 8.7)][::s], 'plo')
    for x in (-2., 0, 2.): B.net.face([B.T(p) for p in q(xm + x - .82, xm + x + .82, yn + 2.33, 2.45, 5.9)], 'wn', [(0, 0), (1, 0), (1, 1), (0, 1)], 1.3); [B.leiste([(xm + x + d, yn + 2.31, 2.45), (xm + x + d, yn + 2.31, 5.9)], .1, .06, LI, (0, -1, 0)) for d in (-.82, 0, .82)]
    B.kasten(xm - 3.2, yn + 1.9, 6.1, 6.4, .3, .7, 'hex:8a1f1c'); B.leiste([(xm + 3.0, yn + 1.88, 6.45), (xm - 3.0, yn + 1.88, 6.45)], .1, .04, 'gold', (0, -1, 0))
    # Vordach und seitliche Schutzdächer
    B.kasten(xm - 3.75, yn - .12, 10.95, 7.5, .3, .42, 'plo'); ziegeldach(B, (xm + 3.75, yn - 2.3, 8.95), (xm - 3.75, yn - 2.3, 8.95), (xm - 3.6, yn, 10.95), (xm + 3.6, yn, 10.95), None, 8, .22); B.f([(xm - 3.75, yn - 2.3, 8.82), (xm + 3.75, yn - 2.3, 8.82), (xm + 3.6, yn, 8.82), (xm - 3.6, yn, 8.82)], H); B.leiste([(xm - 3.8, yn - 2.32, 8.87), (xm + 3.8, yn - 2.32, 8.87)], .24, .1, H, (0, -1, 0)); [B.f([(xm + s * 3.72, yn - 2.3, 8.82), (xm + s * 3.72, yn, 8.82), (xm + s * 3.6, yn, 10.9), (xm + s * 3.66, yn - 1.2, 9.6)], H) for s in (-1, 1)]
    for s in (-1, 1):
        x = xm + s * 3.95; B.kasten(x - .24, yn - 2.2, 2.3, .48, .48, 7.4, LI); B.kasten(x - .34, yn - 2.3, 9.6, .68, .68, 1.6, 'blau'); B.f([(x - .34, yn - 2.3, 11.2), (x + .34, yn - 2.3, 11.2), (x + .34, yn - 1.62, 11.7), (x - .34, yn - 1.62, 11.7)], 'blau'); B.kasten(x - .3, yn - 1.7, 9.6, .6, 1.7, 1.7, 'blau')
        a, b = sorted((xm + s * 4.4, xm + s * 9.2)); ziegeldach(B, (b + .1, yn - 2.0, 8.0), (a - .1, yn - 2.0, 8.0), (a, yn, 9.35), (b - .3, yn, 9.35), None, 8, .16); B.f([(a, yn - 2., 7.9), (b, yn - 2., 7.9), (b, yn, 7.9), (a, yn, 7.9)], H); B.leiste([(a - .1, yn - 2.02, 7.95), (b + .15, yn - 2.02, 7.95)], .2, .1, H, (0, -1, 0)); e = b if s > 0 else a; ziegeldach(B, (e + s * .1, yn, 8.0), (e + s * .1, yn - 2.0, 8.0), (e - s * .3, yn - .3, 9.3), (e - s * .3, yn - .1, 9.3), None, 4)
        B.kasten(e - s * .3 - .16, yn - 1.8, 2.3, .32, .32, 5.7, LI)
    # ---- Terrasse auf Stützen, Rampe zum Turm, Treppe ----
    d0, d1, zd = yn - 6.2, yn - .02, 2.3; xa, xb = xm - 8.8, xm + 12.4
    B.kasten(xa, d0, zd - .28, xb - xa, d1 - d0, .28, 'be', 'pave', 'be')
    for x in np.linspace(xa + .5, xb - .5, 7):
        for y in (d0 + .4, d0 + 3.4): B.kasten(x - .14, y - .14, 0, .28, .28, zd - .28, 'rot')
    def gel(a, b, za, zb, gold=True):
        L = math.dist(a, b); [B.stab((*a, za + h), (*b, zb + h), .04, H, 6) for h in (.12, 1.05)]; n = max(2, int(L / .24)); w = lambda f: (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        for i in range(n + 1): f = i / n; z = za + (zb - za) * f; B.stab((*w(f), z), (*w(f), z + 1.05), .035 if i % 8 == 0 else .016, H, 5)
        if gold:
            for i in range(int(L / 2.4)): c = w((i + .5) / int(L / 2.4)); r = .36; e = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); [B.stab((c[0] + e[0] * r * k * math.cos(t), c[1] + e[1] * r * k * math.cos(t), za + .58 + r * math.sin(t)), (c[0] + e[0] * r * k * math.cos(t + .52), c[1] + e[1] * r * k * math.cos(t + .52), za + .58 + r * math.sin(t + .52)), .022, 'gold', 4) for k in (1.3, .7) for t in np.arange(12) * pi / 6]
    gel((xb, d0 + .1), (xa, d0 + .1), zd, zd); gel((xb - .1, d1 - .3), (xb - .1, d0 + 1.8), zd, zd); gel((xa + .1, d0 + 1.8), (xa + .1, d1 - .3), zd, zd, False)
    re = xa - 9.; yr = d0 - .0; P4 = [(xa, yr, zd), (re, yr, .1), (re, yr + 1.7, .1), (xa, yr + 1.7, zd)]; B.f(P4, 'pave'); B.f([(x, y, z - .22) for x, y, z in P4[::-1]], 'be'); [B.f([(xa, y, zd), (re, y, .1), (re, y, 0), (xa, y, zd - .3)], 'be') for y in (yr, yr + 1.7)]; gel((xa, yr + .06), (re, yr + .06), zd, .1, False); gel((xa, yr + 1.64), (re, yr + 1.64), zd, .1, False)
    for i in range(12): B.kasten(xb + .32 * i, d0 + .1, 0, .34, 1.7, zd * (12 - i) / 13, 'be')
    # ---- Turm: Quadrat mit abgefasten Ecken, vier geschwungene Dächer ----
    B.system(-15.3, -26.4, math.radians(-29.8))
    def ring(r, f): return [(-r + f, -r), (-r, -r + f), (-r, r - f), (-r + f, r), (r - f, r), (r, r - f), (r, -r + f), (r - f, -r)]       # W → S → O → N
    def stock(z0, z1, r, f, zart):
        q = ring(r, f)
        def T(i, L):
            h = z1 - z0; t = []
            if L < 2.4:       # Fase: Achteckfenster oder Glasbausteine
                if zart == 'a': o = [(L / 2 + .52 * x, z0 + h * .5 + .68 * y) for x, y in ((-.5, -1), (.5, -1), (1, -.55), (1, .55), (.5, 1), (-.5, 1), (-1, .55), (-1, -.55))]; g = [(L / 2 + (x - L / 2) * 1.28, z0 + h * .5 + (y - z0 - h * .5) * 1.22) for x, y in o]; t = [{'c': H, 's': [{'p': g}]}, {'c': f'wn r:{H}', 's': [{'p': o}]}]
                else: t = [w for a in range(3) for b in range(3) for w in auf(L / 2 + (a - 1) * .34, z0 + h * .5 + (b - 1) * .34 - .15, .3, .3, 'glh')]
            else:       # Hauptseite: Blendbogen mit rotem Rand, im Hauptgeschoss Fenster
                w, k = (1.5, min(h - .7, 2.35)); t = [{'c': RB, 's': [{'p': [(L / 2 + x, z0 + .25 + y) for x, y in _bo(w + .34, k + .17, 'b')]}]}] + ([{'c': 'plo', 's': [{'p': [(L / 2 + x, z0 + .25 + y) for x, y in _bo(w, k, 'b')]}]}] if i % 4 in (1,) or zart == 'b' else fen(L / 2, z0 + .25, w, k, 'b', 2, 3, H))
            return t
        B.zug(q, z0, z1, 'plg', T)
    def band(z, r, f):
        q = ring(r, f); B.prisma(ring(r + .28, f + .16), z, z + .5, RB, RB, RB)
    def dach(ze, zo, r0, r1, f0, f1, spitze=None):       # Traufring r0 mit hochgezogenen Ecken, oben Ring r1 (oder Spitze)
        U, O = ring(r0, f0), ring(r1, f1); hub = .5
        for i in range(8):
            j = (i + 1) % 8; a, b, c_, d = U[i], U[j], O[j], O[i]; fase = math.dist(a, b) < 2.6 and i % 2 == 0; n = 4 if not fase else 2; k = 5; V, UV = [], []
            for t in np.linspace(0, 1, k + 1):
                for u in np.linspace(0, 1, n + 1):
                    e = hub * ((2 * abs(u - .5)) ** 2 if not fase else 1.) * (1 - t) ** 2; p = (np.array(a) + (np.array(b) - a) * u) * (1 - t) + (np.array(d) + (np.array(c_) - d) * u) * t; V.append((*p, ze + (zo - ze) * t ** 1.55 + e)); UV.append((u * math.dist(a, b), t * 2.2))
            W_ = [tuple(B.T(p)) for p in V]; Fq = [[q * (n + 1) + g, q * (n + 1) + g + 1, (q + 1) * (n + 1) + g + 1, (q + 1) * (n + 1) + g] for q in range(k) for g in range(n)]; B.net.grid(W_, Fq, Z, UV, 0, True)
            m = max(1, round(math.dist(a, b) / .38)); N = (*(np.array(a) + b) / 2, 2.2)
            for g in range(m + 1):
                u = g / m; L_ = []
                for q in range(k + 1): x = u * n; g0 = min(n - 1, int(x)); w = x - g0; L_.append(tuple(np.array(V[q * (n + 1) + g0]) * (1 - w) + np.array(V[q * (n + 1) + g0 + 1]) * w))
                B.leiste(L_, .15, .1, Z, N)
            T_ = V[:n + 1]; I_ = ring(r1 + .02, f1); ia, ib = np.array(I_[i]), np.array(I_[j])
            for g in range(n): p, q = T_[g], T_[g + 1]; s0, s1 = ia + (ib - ia) * g / n, ia + (ib - ia) * (g + 1) / n; B.f([(*q[:2], q[2] - .16), (*p[:2], p[2] - .16), (*s0, ze - .05), (*s1, ze - .05)], H); B.f([p, q, (*q[:2], q[2] - .16), (*p[:2], p[2] - .16)], H)
            if fase: G = [tuple((np.array(V[q * (n + 1)]) + np.array(V[q * (n + 1) + n])) / 2) for q in range(k + 1)]; o = np.array(G[0]) - G[1]; B.leiste([tuple(np.array(G[0]) + o * .22 + [0, 0, .32])] + G, .34, .26, Z, N)       # Grat mit aufgebogener Spitze
    stock(0, 3.4, 2.85, 1.15, 'g'); band(3.4, 2.85, 1.15); stock(3.9, 7.3, 2.85, 1.15, 'a'); dach(6.75, 8.35, 4.6, 2.62, 1.9, 1.05)
    stock(8.0, 10.3, 2.62, 1.05, 'g'); band(10.3, 2.62, 1.05); stock(10.8, 13.7, 2.62, 1.05, 'a'); dach(13.05, 14.6, 4.25, 2.38, 1.75, .95)
    stock(14.3, 16.1, 2.38, .95, 'g'); band(16.1, 2.38, .95); stock(16.6, 18.7, 2.38, .95, 'a'); dach(17.95, 19.35, 3.9, 2.1, 1.6, .85); stock(19.1, 20.9, 2.1, .85, 'b')
    dach(20.35, 23.9, 3.55, .14, 1.45, .06); B.dreh(0, 0, [(23.6, .2), (23.95, .3), (24.2, .12), (24.4, .2), (24.6, .02)], Z, 10)
    B.prisma(ring(2.2, .9), .05, 13, 'dark', 'dark'); B.prisma(ring(1.75, .8), 13, 20.8, 'dark', 'dark'); B.system()
    # ---- Teich mit Quan-Âm-Figur und Felsen ----
    B.system(-1.8, yn - 13.6, 0); B.dreh(0, 0, [(0, 5.6), (.62, 5.6), (.72, 5.7), (.82, 5.6), (.82, 5.05), (.4, 5.0)], 'pln'); B.dreh(0, 0, [(.42, 5.05), (.43, .01)], 'wasser', 40)
    M = 'ws'; z = .4
    B.dreh(0, 0, [(z, 1.0), (z + .75, .72), (z + .8, 1.15), (z + 1.0, 1.15), (z + 1.05, 1.0), (z + 1.3, .95)], M, 24)
    for r_, z_, n_, l_ in ((.95, z + 1.25, 14, .62), (.85, z + 1.45, 14, .6)):
        for i in range(n_):
            t = 2 * pi * (i + (.5 if r_ < .9 else 0)) / n_; c, s = math.cos(t), math.sin(t); w = .24; pt = lambda r, e, h: (r * c - e * s, r * s + e * c, h); B.f([pt(r_ - .2, -w * .7, z_), pt(r_ - .2, w * .7, z_), pt(r_ + .1, w, z_ + l_ * .6), pt(r_ + .22, 0, z_ + l_), pt(r_ + .1, -w, z_ + l_ * .6)], M); B.f([pt(r_ - .24, w * .7, z_), pt(r_ - .24, -w * .7, z_), pt(r_ + .06, -w, z_ + l_ * .6), pt(r_ + .18, 0, z_ + l_), pt(r_ + .06, w, z_ + l_ * .6)], M)
    B.dreh(0, 0, [(z + 1.3, .8), (z + 1.75, .82), (z + 1.8, .55)], M, 24); s0 = z + 1.75
    # Gewandfigur: ovale Schnitte mit Falten
    SCH = [(0, .52, .46), (.5, .48, .42), (1.2, .44, .38), (1.9, .46, .38), (2.45, .5, .36), (2.85, .5, .34), (3.1, .4, .28), (3.22, .16, .16), (3.32, .14, .14), (3.42, .2, .21), (3.6, .235, .25), (3.78, .2, .22), (3.9, .17, .18), (4.05, .15, .15), (4.2, .09, .09), (4.28, .02, .02)]; k = 28; V, UV = [], []
    for h, a, b in SCH:
        for i in range(k + 1): t = 2 * pi * i / k; f = 1 + (.05 * math.cos(7 * t) if h < 2.6 else 0); V.append(tuple(B.T((a * f * math.cos(t), b * f * math.sin(t) - .04, s0 + h)))); UV.append((t, h))
    B.net.grid(V, [[j * (k + 1) + i, j * (k + 1) + i + 1, (j + 1) * (k + 1) + i + 1, (j + 1) * (k + 1) + i] for j in range(len(SCH) - 1) for i in range(k)], M, UV, 0, True)
    for s, P_ in ((1, [(.48, -.02, 2.85), (.58, -.16, 2.2), (.18, -.5, 2.05)]), (-1, [(-.48, -.02, 2.85), (-.62, -.12, 2.3), (-.42, -.42, 2.75), (-.4, -.44, 3.05)])):
        for p, q in zip(P_, P_[1:]): B.stab((p[0], p[1], s0 + p[2]), (q[0], q[1], s0 + q[2]), .115, M, 10)
        e = P_[1]; B.f([(e[0], e[1], s0 + e[2]), (e[0] + s * .22, e[1] - .06, s0 + e[2] - 1.0), (e[0] + s * .05, e[1] - .02, s0 + e[2] - 1.35), (e[0] - s * .16, e[1] - .05, s0 + e[2] - .5)], M); B.f([(e[0], e[1] + .1, s0 + e[2]), (e[0] - s * .16, e[1] + .05, s0 + e[2] - .5), (e[0] + s * .05, e[1] + .06, s0 + e[2] - 1.35), (e[0] + s * .22, e[1] + .04, s0 + e[2] - 1.0)], M)
    B.dreh(0, -.04, [(s0 + 3.55, .245), (s0 + 3.72, .26), (s0 + 3.76, .22)], 'gold', 16)
    rn = np.random.default_rng(3)
    for i in range(16): x, y, h, r = -3.4 + rn.uniform(-1.1, 1.1), 1.2 + rn.uniform(-.9, .9), rn.uniform(.2, 1.7), rn.uniform(.35, .7); h *= 1 - .3 * abs(x + 3.4); B.dreh(x, y, [(h - .1, r * .6), (h + r * .3, r), (h + r * .8, r * .7), (h + r * 1.05, .05)], 'rk' if i % 3 else 'be', 7, rn.uniform(0, 3))
    B.system()
    # ---- Klosterflügel ----
    def fluegel(o, w, L, b, zt_, zf_, giebel):       # o = Mitte, Länge L entlang x
        B.system(*o, w); x0, x1, y0, y1 = -L / 2, L / 2, -b / 2, b / 2
        for a, c_ in (((x0, y1), (x1, y1)), ((x1, y0), (x0, y0))): B.wand(a, c_, 0, zt_, 'gb', lambda L_: [q for z in (1.0, 3.7, 6.3) if z + 1.5 < zt_ for i in range(int(L_ / 3.4)) for q in fen(L_ * (i + .5) / int(L_ / 3.4), z, 1.15, 1.3, 'r', 2, 1, 'ws')])
        ra = [q for u, z in ((.32, 6.2), (.68, 6.2), (.5, 3.4)) for i, j in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)) for q in auf(b * u + .27 * i, z + .27 * j, .24, .24, 'glh')]
        B.giebel((x0, y0), (x0, y1), 0, zt_, zf_, 'gb', ra + fen(b * .5, 8.2, 1., 1.1, 'r', 1, 1, 'ws') if giebel else []); B.giebel((x1, y1), (x1, y0), 0, zt_, zf_, 'gb', []); B.sattel(x0, x1, y0, y1, zt_, zf_, 'tl', .4)
        B.kasten(x0 + .5, y0 + .5, .1, L - 1, b - 1, zt_ - .4, 'dark', 'dark'); B.system()
    w = math.radians(60.2); fluegel((-11.3, 0.1), w, 46.6, 10.5, 8.0, 11.4, True)
    fluegel((14.0, 11.0), math.radians(-28.6), 29.4, 7.4, 7.6, 10.4, False)
