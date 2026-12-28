# Goseriedebad (1902–05, Carl Wolff; Kestner Gesellschaft seit 1997): Umriss OSM (w208147781 und w208147782), −y = Straße Goseriede, +x = Süden (Anzeiger-Hochhaus)
# Fassaden nach 20230320_Goseriedebad_Hannover_01/02.jpg und Kestner_Gesellschaft_neu.jpg (Wikimedia Commons, nur angesehen); Höhen aus diesen Fotos gemessen
# Ohne Foto: Rückseite und Hofwände (schlicht); Reliefs als eigene, vereinfachte Zeichnung
from modell import *
from modell import _bo
BLICK = .25; RAHMEN = (2, -14, 11, 38)
S, O, D = 'st', 'sb', 'gr'       # Werkstein, Zierrat, Ziegel
sx = lambda x, y: x - .185 * (y + 23.5)       # die Hallen laufen schräg zur Straße nach hinten
def ohr(u, z, w): return auf(u, z, w + .5, .26, O) + auf(u, z + .24, w + .2, .26, O, 's') + lin([(u + (w / 2 + .1) * math.cos(t), z + .25 + .42 * math.sin(t)) for t in np.linspace(0, pi, 9)])       # geschwungene Verdachung
def rahm(u, z, w, h, art='r', lit=None, nx=1, nz=2, e=.16): return auf(u, z - e, w + 2 * e, h + 2 * e, O, art) + fen(u, z, w, h, art, nx, nz, 'tm', lit, .05)
def feldr(u, z, w, h, s=1):       # Relieftafel mit Rankenlinien
    t = auf(u, z, w, h, O) + lin([(u - w / 2 + .07, z + .07), (u + w / 2 - .07, z + .07), (u + w / 2 - .07, z + h - .07), (u - w / 2 + .07, z + h - .07)], True)
    for k in (-1, 1): t += lin([(u + k * (w * .30 * math.sin(v * 1.7) * (.4 + .6 * v / 4)), z + .15 + (h - .3) * v / 4) for v in np.linspace(0, 4, 14)])
    return t + lin([(u + w * .17 * math.cos(v), z + h * .66 + w * .17 * math.sin(v)) for v in np.linspace(0, 2 * pi, 11)[:-1]], True)
def keller(us): return [q for u in us for q in fen(u, .35, .95, .42, 'r', 2, 1, 'iron', 'off', .04)]
def giebel(B):
    X0, X1, Y = -26.6, -4.25, -24.4; H0 = 9.6; ga, gb, gm, HS, HF = -23.1, -7.1, -15.1, 14.9, 21.8; x_ = lambda x: X1 - x       # Wandkoordinate von links (Süden)
    r5 = [-11.9, -14.0, -16.2, -18.3]; u6 = [-9.1, *r5, -21.2, -24.9]
    T = keller([x_(x) for x in (-9.0, -11.9, -14.5, -17.4, -20.5, -24.6)]) + [ges(1.05), ges(H0 - .55)] + auf(11.17, .02, 22.35, .28, O)
    T += rahm(x_(-5.75), 6.35, .85, 1.8) + ohr(x_(-5.75), 8.35, .85) + feldr(x_(-5.75), 4.6, .75, 1.45) + rahm(x_(-24.9), 6.35, .85, 1.8) + ohr(x_(-24.9), 8.35, .85) + feldr(x_(-24.9), 4.6, .75, 1.45) + rahm(x_(-24.9), 2.75, 1.05, 1.3, 'o', None, 2, 2)
    for x in (-9.1, -21.2): T += rahm(x_(x), 6.35, .9, 1.9) + ohr(x_(x), 8.45, .9) + rahm(x_(x), 2.75, .9, 1.35) + auf(x_(x), 4.25, 1.3, .22, O, 's')
    for x in r5: T += rahm(x_(x), 6.35, .82, 1.95) + feldr(x_(x), 4.65, .8, 1.35) + rahm(x_(x), 2.7, 1.05, 1.35, 'o', None, 2, 2) + auf(x_(x), 8.45, .5, .5, O)
    for x in (-10.7, -19.8): T += auf(x_(x), 1.1, .3, H0 - 1.7, O)
    B.wand((X1, Y), (X0, Y), 0, H0, S, T); B.kasten(X0 - .02, Y - .28, H0, X1 - X0 + .04, .6, .34, O, None, O)
    # Tor aus Stahl neben dem Glasbau
    B.kasten(-6.6, Y - .32, .05, 1.55, .3, 4.2, 'tm'); [B.leiste([(x, Y - .33, .2), (x, Y - .33, 4.15)], .05, .04, 'iron', (0, -1, 0)) for x in np.arange(-6.45, -5.1, .19)]
    # Giebelwand mit dem großen Bogenfenster
    L = gb - ga; m = L / 2; z0 = H0 + .34; Yg = Y + .12; bw, bh, bz = 6.5, 6.75, 10.35; o = oeff(m, bz - z0, bw, bh, 'b'); h2 = 1.5
    B.loch((gb, Yg), (ga, Yg), z0, [(0, 0), (L, 0), (L, HS - z0), (m + h2, HF - z0), (m - h2, HF - z0), (0, HS - z0)], [o], .85, S)
    P = lambda u, z, d=0.: (gb - u, Yg - d, z)
    for r, w_, d in ((bw / 2 + .28, .5, .10), (bw / 2 + .75, .16, .06)): A = np.linspace(0, pi, 23); B.leiste([P(m - r * math.cos(t), bz + bh - bw / 2 + r * math.sin(t), 0) for t in A], w_, d, O, (0, -1, 0)); [B.leiste([P(m + s * r, bz), P(m + s * r, bz + bh - bw / 2)], w_, d, O, (0, -1, 0)) for s in (-1, 1)]
    ob = _bo(bw, bh, 'b'); B.net.face([B.T(P(m + x, bz + z, -.62)) for x, z in ob][::1], 'wn', [((x + bw / 2) / bw, z / bh) for x, z in ob], .9)
    G = sg.Polygon(ob); Z = lambda a, b, c, e, w=.13: [B.leiste([P(m + p[0], bz + p[1], -.60) for p in l.coords], w, .14, O, (0, -1, 0)) for l in [G.intersection(sg.LineString([(a, b), (c, e)]))] if l.geom_type == 'LineString' and not l.is_empty]
    for x in (-2.1, -1.28, 1.28, 2.1): Z(x, 0, x, 9, .2 if abs(x) < 2 else .12)
    for x in (-.45, .45, -2.7, 2.7): Z(x, 0, x, 9, .08)
    for z in np.arange(.85, 6.6, .82): Z(-4, z, 4, z, .08)
    B.leiste([P(m - 1.28 * math.cos(t), bz + 4.0 + 1.0 * math.sin(t), -.58) for t in np.linspace(0, pi, 15)], .2, .16, O, (0, -1, 0)); B.kasten(gb - m - 3.25, Yg + .1, bz, 6.5, .6, .16, O)
    q = [B.leiste([P(m - 2.5 * math.cos(t), H0 + .42 + .55 * math.sin(t), .34) for t in np.linspace(.0, pi, 13)], .3, .12, O, (0, -1, 0))]; W = [(-.75, .1), (.75, .1), (.62, 1.0), (.3, 1.25), (-.3, 1.25), (-.62, 1.0)]; B.prisma([(gm - .7, Y - .42), (gm + .7, Y - .42), (gm + .7, Y), (gm - .7, Y)], H0 - .75, H0 + .55, O); B.dreh(gm, Y - .2, [(H0 + .55, .34), (H0 + .8, .4), (H0 + 1.1, .28), (H0 + 1.3, .03)], O, 10)
    for s in (-1, 1):       # Schrägen, Eckstücke, Tafeln, Pfeilerstreifen
        a, b = P(m + s * m, HS), P(m + s * h2, HF); B.leiste([(a[0], Yg + .3, a[2]), (b[0], Yg + .3, b[2])], .95, .26, O, (-s * (HF - HS), 0, m - h2)); e = [(a[0] + (b[0] - a[0]) * t, Yg, a[2] - .32 + (b[2] - a[2]) * t) for t in np.linspace(.04, .98, 26)]
        for v in e: B.kasten(v[0] - .09, Yg - .12, v[2] - .1, .18, .14, .2, O)
        B.kasten(a[0] - .42 - (0 if s < 0 else .0), Yg - .22, HS - .5, .84, 1.25, .75, O, None, O); B.kasten(a[0] - .32, Yg - .15, HS + .25, .64, .9, .3, O)
        x = gb - m - s * 5.35; B.f([(x + .62, Yg - .05, 12.5), (x - .62, Yg - .05, 12.5), (x - .62, Yg - .05, 13.4), (x + .62, Yg - .05, 13.4)], O); [B.leiste([(x + d - .16, Yg - .05, 12.62), (x + d + .16, Yg - .05, 13.28)], .09, .05, O, (0, -1, 0)) for d in (-.38, 0, .38)]
        B.leiste([(gb - m - s * 4.35, Yg, 10.3), (gb - m - s * 4.35, Yg, 13.6)], .34, .06, O, (0, -1, 0))
    B.prisma([(gm - .55, Yg - .3), (gm + .55, Yg - .3), (gm + .55, Yg), (gm - .55, Yg)], 17.0, 18.3, O); B.dreh(gm, Yg - .22, [(17.3, .1), (17.5, .36), (17.9, .36), (18.15, .12)], O, 12)
    [B.f([(gm + .8, Yg - .06, z), (gm - .8, Yg - .06, z), (gm - .8, Yg - .06, z + .5), (gm + .8, Yg - .06, z + .5)], O) for z in (19.4, 20.3)]; B.f([(gm + .55, Yg - .08, 19.55), (gm - .55, Yg - .08, 19.55), (gm - .55, Yg - .08, 20.6), (gm + .55, Yg - .08, 20.6)], 'sd')
    B.kasten(gm - 1.45, Yg - .1, HF - .02, 2.9, 1.0, .95, S, None); B.f([(gm + 1.1, Yg - .13, HF + .12), (gm - 1.1, Yg - .13, HF + .12), (gm - 1.1, Yg - .13, HF + .8), (gm + 1.1, Yg - .13, HF + .8)], O); B.kasten(gm - 1.75, Yg - .28, HF + .93, 3.5, 1.35, .24, O, None, O)
    A = [(gm + 1.55 * math.cos(t), HF + 1.17 + .95 * math.sin(t)) for t in np.linspace(0, pi, 13)]
    B.f([(x, Yg - .12, z) for x, z in A], S); B.f([(x, Yg + .85, z) for x, z in A[::-1]], S); [B.f([(p[0], Yg - .12, p[1]), (p[0], Yg + .85, p[1]), (r[0], Yg + .85, r[1]), (r[0], Yg - .12, r[1])][::-1], O) for p, r in zip(A, A[1:])]; B.leiste([(x, Yg - .12, z) for x, z in A], .18, .1, O, (0, -1, 0)); B.dreh(gm, Yg + .35, [(HF + 2.05, .42), (HF + 2.3, .5), (HF + 2.5, .26), (HF + 2.9, .3), (HF + 3.15, .2), (HF + 3.5, .03)], O, 10)
    # Volute und Kugel links, niedriger Teil rechts
    V = [(gb + 2.75, H0 + .34)] + [(gb + 2.45 - 2.35 * math.sin(t), H0 + .9 + 3.4 * (1 - math.cos(t))) for t in np.linspace(0, pi / 2, 12)] + [(gb + .0, HS - .55), (gb + .0, H0 + .34)]
    B.f([(x, Yg, z) for x, z in V], S); B.f([(x, Yg + .7, z) for x, z in V[::-1]], S); [B.f([(p[0], Yg, p[1]), (r[0], Yg, r[1]), (r[0], Yg + .7, r[1]), (p[0], Yg + .7, p[1])], O) for p, r in zip(V[:-2], V[1:-1])]; B.leiste([(x, Yg, z) for x, z in V[1:-2]], .22, .1, O, (0, -1, 0))
    B.kasten(gb + 2.2, Y - .2, H0 + .34, .66, .8, .75, O); B.dreh(gb + 2.53, Y + .2, [(H0 + 1.09, .2), (H0 + 1.2, .32), (H0 + 1.5, .36), (H0 + 1.8, .25), (H0 + 1.95, .02)], O, 12)
    HR = 13.9; Lr = ga - X0; B.wand((ga, Yg + .05), (X0, Yg + .05), z0, HR, S, rahm(1.25, 11.2, .55, 1.3) + rahm(2.15, 11.2, .55, 1.3)); B.kasten(X0 - .12, Yg - .12, HR, Lr + .1, .6, .28, O, None, O)
    B.kasten(X0 + .15, Y - .16, H0 + .34, .66, .7, .6, O); B.dreh(X0 + .48, Y + .16, [(H0 + .94, .2), (H0 + 1.05, .32), (H0 + 1.35, .36), (H0 + 1.65, .25), (H0 + 1.8, .02)], O, 12)
    # Baukörper dahinter: hohe Halle mit Satteldach, Seitenteil flach
    ye = 21.; Q = lambda x, y, z: (sx(x, y), y, z); yb = Yg + .85; pu = 'pl'
    a, b = Q(X1, Y + .02, 0)[:2], Q(X1, ye, 0)[:2]; n9 = 8; B.wand(b, a, 0, H0 + .3, pu, lambda L: [q for i in range(n9) for z in (2.4, 6.3) for q in (fen(L * (i + .3) / n9, z, 1.3, 1.9, 'r', 2, 2, 'ws') if L * (i + .3) / n9 < 15.5 else [])])
    a, b = Q(X0, Y + .02, 0)[:2], Q(X0, ye, 0)[:2]; B.wand(a, b, 0, HR, pu, lambda L: [q for i in range(9) for z in (2.4, 6.3, 10.2) for q in fen(L * (i + .5) / 9, z, 1.3, 1.9, 'r', 2, 2, 'ws')])
    B.wand(Q(X0, ye, 0)[:2], Q(X1, ye, 0)[:2], 0, H0 + .3, pu, reihe(7, 2.4, 1.3, 1.9, 'r', 1.2, nx=2, nz=2, r='ws')); B.wand(Q(X0, ye, 0)[:2], Q(ga, ye, 0)[:2], H0 + .3, HR, pu)
    HT, HX = HS - .6, 20.9; L = gb - ga; B.wand(Q(ga, ye, 0)[:2], Q(gb, ye, 0)[:2], H0 + .3, HX, pu, reihe(3, 12.2, 1.6, 2.2, 'b', 3.5, nx=2, nz=3, r='ws'), [(0, HX - HT), (L / 2, 0), (L, HX - HT), (L, HX - H0 - .3), (0, HX - H0 - .3)])
    B.wand(Q(gb, ye, 0)[:2], Q(gb, yb, 0)[:2], H0 + .3, HT, pu); B.wand(Q(ga, yb, 0)[:2], Q(ga, ye, 0)[:2], HR - .4, HT, pu)
    for s, xa in ((1, gb), (-1, ga)):
        q = [Q(xa + s * .4, yb - .02, HT - .3), Q(xa + s * .4, ye + .3, HT - .3), Q(gm, ye + .3, HX), Q(gm, yb - .02, HX)]; B.f(q if s > 0 else q[::-1], D); B.leiste([tuple(np.array(q[0]) - [0, 0, .06]), tuple(np.array(q[1]) - [0, 0, .06])], .18, .16, 'blei', (s, 0, 0))
        g = lambda t, y: (np.array(Q(xa + s * .4, y, HT - .3)) * (1 - t) + np.array(Q(gm, y, HX)) * t) + np.array([s * .05, 0, .07]); f = [g(.30, -8.), g(.30, 6.), g(.62, 6.), g(.62, -8.)]; B.f([tuple(v) for v in (f if s > 0 else f[::-1])], 'glh'); [B.leiste([tuple(g(.30, y)), tuple(g(.62, y))], .1, .06, 'zugs', (s * .6, 0, .8)) for y in np.linspace(-8, 6, 9)]       # Dachverglasung
    B.leiste([Q(gm, yb, HX), Q(gm, ye + .3, HX)], .4, .14, D); B.f([Q(X1, Y + .2, H0 + .28), Q(gb, Y + .2, H0 + .28), Q(gb, ye, H0 + .28), Q(X1, ye, H0 + .28)], 'kie'); B.f([Q(ga, Y + .6, HR - .05), Q(X0, Y + .6, HR - .05), Q(X0, ye, HR - .05), Q(ga, ye, HR - .05)], 'kie')
    k = [Q(X0 + .8, Y + 1.4, 0)[:2], Q(X1 - .8, Y + 1.4, 0)[:2], Q(X1 - .8, ye - .7, 0)[:2], Q(X0 + .8, ye - .7, 0)[:2]]; B.prisma(k, .1, H0 - .3, 'dark', 'dark')
def glas(B):       # Eingangshalle der Kestner Gesellschaft 1997
    X0, X1, Y, H = -4.2, 16.65, -23.0, 8.55; n, m = 8, 8; w = (X1 - X0) / n; h = (H - .75) / m; B.wand((X1, Y - .12), (X0, Y - .12), 0, .75, 'be'); B.kasten(X0, Y - .12, .73, X1 - X0, .3, .03, 'be')
    for i in range(n):
        for j in range(m):
            x, z = X1 - w * i, .75 + h * j; tor = 4 <= i <= 5 and j < 3; a = (i * 5 + j * 3) % 7
            mat = 'wn' if j == 1 else 'wsg' if j in (0, 2, 3) else ('hex:23594a', 'hex:2b6a55', 'hex:1f5044', 'hex:3b6d42', 'hex:23594a', 'hex:2f7058', 'hex:275f4c')[a]
            if mat == 'wn': B.net.face([B.T(p) for p in ((x - .04, Y, z), (x - w + .04, Y, z), (x - w + .04, Y, z + h), (x - .04, Y, z + h))], 'wn', [(0, 0), (1, 0), (1, 1), (0, 1)], 1.3)
            else: B.f([(x - .04, Y, z + .03), (x - w + .04, Y, z + .03), (x - w + .04, Y, z + h - .03), (x - .04, Y, z + h - .03)], mat, .8 if mat == 'wsg' else 0.)
    for i in range(n + 1): B.leiste([(X1 - w * i, Y, .75), (X1 - w * i, Y, H)], .09, .1, 'tm', (0, -1, 0))
    for j in range(m + 1): B.leiste([(X1, Y, .75 + h * j), (X0, Y, .75 + h * j)], .06, .08, 'tm', (0, -1, 0))
    [B.f([(x - .05, Y - .16, 3.85), (x - 2.9, Y - .16, 3.85), (x - 2.9, Y - .16, 5.45), (x - .05, Y - .16, 5.45)], 'zugs') for x in 15.2 - np.arange(6) * 2.95]; B.kasten(-2.55, Y - .15, 3.8, 17.8, .1, 1.7, 'tm')
    B.kasten(X0 + .02, Y - .30, H, X1 - X0 - .04, 1.2, .95, 'tm', 'blei'); B.kasten(X0 + .02, Y - 1.05, H + .95, X1 - X0 - .04, 2.4, .14, 'blei', 'blei', 'zugs'); B.schrift((6.4, Y - .30, H + .27), (0, -1), .5, 'KESTNER GESELLSCHAFT', 'zugs', 0., 'sans', .06, False)
    for x in (0., 5.0, 10.0, 14.6): B.stab((x, Y - 1.0, H + 1.12), (x, Y - 1.9, H + 1.75), .035, 'iron', 6); B.kasten(x - .16, Y - 2.1, H + 1.62, .32, .3, .24, 'iron')
    # Drehtür mit Stufen
    x, y = 5.9, Y - .15; B.dreh(x, y, [(.62, 1.15), (3.2, 1.15)], 'tm', 20); B.dreh(x, y, [(3.2, 1.2), (3.25, 1.2), (3.26, .02)], 'blei', 20); [B.f([(x + 1.17 * math.cos(a), y + 1.17 * math.sin(a), z) for a, z in ((p, .72), (r, .72), (r, 2.95), (p, 2.95))][::-1], 'wsg', 1.2) for p, r in ((-pi / 2 + .05, -pi / 2 + .42), (-pi / 2 + .42, -pi / 2 + .80), (-pi / 2 - .42, -pi / 2 - .05), (-pi / 2 - .80, -pi / 2 - .42))]
    for i in range(4): B.prisma([(x - 3.6 - .32 * i, y - 1.7 - .32 * i), (x + 3.6 + .32 * i, y - 1.7 - .32 * i), (x + 3.6 + .32 * i, Y - .13), (x - 3.6 - .32 * i, Y - .13)], 0, .60 - .15 * i, 'be')
    # Ausstellungshalle dahinter, flaches Dach mit Oberlichtern
    ye = 3.6; B.f([(X1, Y + .8, H + .88), (X0, Y + .8, H + .88), (sx(X0, ye), ye, H + .88), (sx(X1, ye), ye, H + .88)], 'kie'); B.wand((sx(X0, ye), ye), (sx(X1, ye), ye), 0, H + .9, 'pl', reihe(5, 2.2, 1.6, 2.2, 'r', 1.5, nx=2, nz=2, r='ws'))
    for y in (-17., -12., -7.): B.system(sx(6, y), y); B.kasten(-6.5, -1.1, H + .88, 13., 2.2, .5, 'zugs', 'tm'); B.net.face([B.T(p) for p in ((-6.3, -.9, H + 1.40), (6.3, -.9, H + 1.40), (6.3, .9, H + 1.40), (-6.3, .9, H + 1.40))], 'wsl', None, .5); [B.leiste([(q, -.95, H + 1.41), (q, .95, H + 1.41)], .08, .04, 'zugs') for q in np.linspace(-5, 5, 9)]; B.system()
    B.prisma([(X0 + .5, Y + 1.6), (X1 - .5, Y + 1.6), (sx(X1, ye) - .5, ye - .6), (sx(X0, ye) + .5, ye - .6)], .1, H - .2, 'dark', 'dark')
def rotunde(B):
    Y = -23.3; HP = 10.35
    # linker Turm (Süden)
    a, b, y, H = 35.75, 31.25, -24.6, 14.6; L = a - b; m = L * .52; T = keller((1.2, 2.5)) + [ges(1.05), ges(H - .9)] + auf(L / 2, .02, L, .28, O)
    for s in (-.52, .52): T += rahm(m + s, 4.35, .62, 2.9, 'r', 'dim', 1, 3, .14) + feldr(m + s, 7.55, .74, 1.05) + rahm(m + s, 8.9, .62, 2.35, 'r', 'dim', 1, 3, .14)
    T += ohr(m, 11.6, 1.9) + auf(m, 11.85, 1.3, .3, O, 's'); B.wand((a, y), (b, y), 0, H, S, T); B.wand((a, -16.), (a, y), 0, H, S, [ges(H - .9)]); B.wand((b, y), (b, -16.), 0, H, S, [ges(H - .9)]); B.wand((b, -16.), (a, -16.), 0, H, 'pl')
    B.prisma([(b - .22, y - .25), (a + .05, y - .25), (a + .05, -15.8), (b - .22, -15.8)], H, H + .22, O, O, O); B.prisma([(b - .38, y - .42), (a + .1, y - .42), (a + .1, -15.7), (b - .38, -15.7)], H + .22, H + .46, O, 'blei', O)
    # Mittelwand mit Auslucht
    A = [(30.1, Y), (29.55, Y - .55), (28.4, Y - 1.0), (27.1, Y - 1.28), (25.55, Y - 1.38), (24.0, Y - 1.28), (22.7, Y - 1.0), (21.55, Y - .55), (21.0, Y)]; cu = 25.55
    B.wand((b, Y), (30.1, Y), 0, HP, S, [ges(1.05), ges(HP - .6)]); B.wand((21.0, Y), (18.9, Y), 0, HP, S, [ges(1.05), ges(HP - .6)] + auf(1.05, 7.9, .7, .3, O)); hz = lambda x: HP + 1.0 * max(0, math.cos((x - cu) / 4.55 * pi / 2)) ** .8
    for i, (p, q) in enumerate(zip(A, A[1:])):
        L = math.dist(p, q); mx = (p[0] + q[0]) / 2; T = [ges(1.05)] + auf(L / 2, .02, L, .28, O)
        if 0 < i < 7: zt = 9.75 - .16 * (mx - cu) ** 2 * .9; T += keller([L / 2]) if i in (1, 3, 5) else []; T += rahm(L / 2, 6.55, L - .34, zt - 6.55, 'r', 'hi' if i in (2, 3, 4) else 'dim', 1, 3, .1) + feldr(L / 2, 4.75, L - .3, 1.5, i) + (rahm(L / 2, 2.6, 1.02, 1.5, 'o', None, 2, 2, .15) if i not in () else [])
        B.wand(p, q, 0, HP, S, T); z0, z1 = hz(p[0]), hz(q[0])
        for d0, d1, e, mt in ((0, -.0, 0, S),): B.f([(*p, HP), (*q, HP), (*q, z1), (*p, z0)], mt) if max(z0, z1) > HP + .02 else None
        n = np.array([-(q[1] - p[1]), q[0] - p[0]]); n = n / np.linalg.norm(n); n = n if n[1] < 0 else -n; g = lambda v, d: (v[0] + n[0] * d, v[1] + n[1] * d)
        for za, zb, d in ((-.35, -.12, .2), (-.12, .16, .38)): B.f([(*g(p, d), z0 + za), (*g(q, d), z1 + za), (*g(q, d), z1 + zb), (*g(p, d), z0 + zb)], O); B.f([(*p, z0 + za), (*q, z1 + za), (*g(q, d), z1 + za), (*g(p, d), z0 + za)], O)
        B.f([(*g(p, .38), z0 + .16), (*g(q, .38), z1 + .16), (q[0], Y + 1.3, z1 + .3), (p[0], Y + 1.3, z0 + .3)], 'blei')
    for x in (24.55, 25.55, 26.55, 23.3, 27.8): y = Y - 1.38 + .055 * (x - cu) ** 2; B.kasten(x - .14, y - .3, 6.0, .28, .5, .5, O)
    B.kasten(cu - .55, Y - 1.75, HP + .7, 1.1, .5, .9, O); B.dreh(cu, Y - 1.6, [(HP + .85, .15), (HP + 1.05, .42), (HP + 1.45, .40), (HP + 1.65, .1)], O, 12)
    for xa, xb in ((31.3, 30.0), (21.1, 18.9)): B.kasten(xb, Y - .3, HP - .12, xa - xb, .7, .3, O, 'blei', O)
    # rechter kleiner Turm mit Kupferdach
    a, b, y, H = 18.95, 16.68, -23.75, 10.7; L = a - b; T = keller((L / 2,)) + [ges(1.05), ges(H - .7)] + auf(L / 2, .02, L, .28, O) + rahm(L / 2, 6.45, .85, 1.95) + ohr(L / 2, 8.6, .85) + feldr(L / 2, 4.6, .75, 1.5) + rahm(L / 2, 2.6, 1.05, 1.4, 'o', None, 2, 2)
    B.wand((a, y), (b, y), 0, H, S, T); B.wand((a, -20.6), (a, y), 0, H, S); B.wand((b, y), (b, -20.6), 0, H, S, [ges(H - .7)]); B.wand((b, -20.6), (a, -20.6), 0, H, 'pl'); q = [(b - .35, y - .4), (a + .35, y - .4), (a + .35, -20.3), (b - .35, -20.3)]; B.prisma(q, H, H + .25, O, O, O); B.pyramide([(p[0], p[1]) for p in q][::-1], H + .25, ((a + b) / 2, (y - 20.45) / 2, H + 1.25), 'cu', .05)
    # Tambour
    cx, cy, r, z0, z1 = 25.5, -16.75, 6.15, 9.4, 14.9; N = 16
    q = [(cx + r / math.cos(pi / N) * math.cos(-pi / 2 + pi / N - 2 * pi * i / N), cy + r / math.cos(pi / N) * math.sin(-pi / 2 + pi / N - 2 * pi * i / N)) for i in range(N)]; l = math.dist(q[0], q[1])
    K = 8       # acht Achsen; Fenster als gebogene Tafeln vor der runden Wand
    B.dreh(cx, cy, [(z0, r), (z1 - .5, r)], S, 48); B.dreh(cx, cy, [(z1 - .5, r), (z1 - .4, r + .16), (z1 - .15, r + .2), (z1 - .05, r + .42), (z1 + .18, r + .5), (z1 + .2, r + .2)], O, 48); B.dreh(cx, cy, [(10.55, r + .01), (10.6, r + .16), (10.8, r + .16), (10.85, r + .01)], O, 48)
    for i in range(K):
        t0 = -pi / 2 + i * 2 * pi / K; C = lambda u, z, d: (cx + (r + d) * math.cos(t0 + u / r), cy + (r + d) * math.sin(t0 + u / r), z); w, h, zb = 3.0, 2.75, 11.0; bo = lambda u: zb + h - w / 2 + math.sqrt(max(0, (w / 2) ** 2 - u * u)); us = np.linspace(-w / 2, w / 2, 13)
        for u, v in zip(us, us[1:]): B.net.face([B.T(C(*p, .03)) for p in ((u, zb), (v, zb), (v, bo(v)), (u, bo(u)))], 'wn', [((p + w / 2) / w, k) for p, k in ((u, 0), (v, 0), (v, .5 + (bo(v) - zb - h / 2) / h), (u, .5 + (bo(u) - zb - h / 2) / h))], 1.0 if i % 3 != 1 else .5)
        for u in (-.52, .52): B.leiste([C(u, zb, .02), C(u, bo(u), .02)], .26, .17, O, (math.cos(t0), math.sin(t0), 0))
        for z in (11.7, 12.4, 13.1): B.leiste([C(u, z, .03) for u in us if bo(u) > z], .05, .05, 'tm', (math.cos(t0), math.sin(t0), 0))
        L = [C(-w / 2 - .1, zb, .01)] + [C((w / 2 + .1) * -math.cos(t), zb + h - w / 2 + (w / 2 + .1) * math.sin(t), .01) for t in np.linspace(0, pi, 15)] + [C(w / 2 + .1, zb, .01)]; [B.leiste([p, s], .24, .15, O, (math.cos(math.atan2(p[1] - cy, p[0] - cx)), math.sin(math.atan2(p[1] - cy, p[0] - cx)), 0)) for p, s in zip(L, L[1:])]
        t1 = t0 + pi / K; e = (math.cos(t1), math.sin(t1), 0); C2 = lambda u, z, d: (cx + (r + d) * math.cos(t1 + u / r), cy + (r + d) * math.sin(t1 + u / r), z); V = [C2(-1.05, 14.15, .05), C2(-.75, 13.6, .06), C2(-.2, 12.6, .07), C2(.2, 12.6, .07), C2(.75, 13.6, .06), C2(1.05, 14.15, .05)]; [B.f(f, O) for f in ([V[0], V[1], V[4], V[5]], [V[1], V[2], V[3], V[4]])]       # Zwickelrelief
        for s in (-1, 1): L = [C2(s * (.12 + .5 * math.sin(v * .8)), 12.7 + .31 * v, .07) for v in np.linspace(0, 4, 9)]; B.leiste(L, .09, .05, O, e)
    B.dreh(cx, cy, [(z0, r - .5), (z1, r - .5)], 'dark', 24)
    # Kegeldach mit Schwung, Gaube, Kupferlaterne
    P = [(z1 + .18, r + .45), (z1 + .9, r - .35), (z1 + 2.2, 4.55), (z1 + 3.6, 3.15), (z1 + 4.7, 2.0), (z1 + 5.5, 1.32), (z1 + 6.4, 1.08), (z1 + 7.6, .98)]; B.dreh(cx, cy, P, D, 28)
    zl = z1 + 7.55; B.dreh(cx, cy, [(zl, 1.02), (zl + .1, 1.22), (zl + .32, 1.22), (zl + .4, .92), (zl + 1.9, .92), (zl + 2.0, 1.22), (zl + 2.15, 1.25), (zl + 2.3, 1.05), (zl + 2.8, .82), (zl + 3.2, .42), (zl + 3.4, .14), (zl + 4.0, .06)], 'cu', 8); [B.f([(cx + 1.0 * math.cos(t + s) , cy + 1.0 * math.sin(t + s), z) for s, z in ((-.26, zl + .55), (.26, zl + .55), (.26, zl + 1.75), (-.26, zl + 1.75))][::-1], 'dark') for t in np.arange(8) * pi / 4]
    B.stab((cx, cy, zl + 4.), (cx, cy, zl + 5.3), .035, 'iron', 5); B.dreh(cx, cy, [(zl + 4.3, .03), (zl + 4.45, .15), (zl + 4.6, .03)], 'gold', 8); B.kasten(cx - .02, cy - .45, zl + 4.75, .04, .9, .4, 'gold')
    yg = cy - r + .15; z = z1 + .45; B.wand((cx + 1.3, yg), (cx - 1.3, yg), z, z + 2.75, S, rahm(1.3, z + .55, .95, 1.55, 'b', 'dim', 2, 2) + feldr(.35, z + .5, .38, 1.5) + feldr(2.25, z + .5, .38, 1.5)); [B.f([(cx + s * 1.3, yg, z), (cx + s * 1.3, yg + 2.9, z), (cx + s * 1.3, yg + 2.9, z + 2.75), (cx + s * 1.3, yg, z + 2.75)], S) for s in (-1, 1)]
    B.kasten(cx - 1.5, yg - .2, z + 2.75, 3.0, 3.2, .22, O, None, O); G = [(1.4 * math.cos(t), z + 2.97 + .85 * math.sin(t)) for t in np.linspace(0, pi, 13)]; B.f([(cx + u, yg - .08, v) for u, v in G], S); [B.f([(cx + p[0], yg - .08, p[1]), (cx + s[0], yg - .08, s[1]), (cx + s[0] * .7, yg + 3.6, s[1]), (cx + p[0] * .7, yg + 3.6, p[1])], 'cu') for p, s in zip(G, G[1:])]; B.leiste([(cx + u, yg - .08, v) for u, v in G], .16, .1, O, (0, -1, 0))
    [(B.dreh(cx + s * 1.62, yg + .1, [(z - .1, .3), (z + .3, .34), (z + .6, .16), (z + .75, .03)], O, 10)) for s in (-1, 1)]
    # Badehalle dahinter: weiße Wand, hohes Ziegeldach mit First nach hinten
    Q = lambda x, y, zz: (sx(x, y), y, zz); xa, xb, ye, HT, HX = 18.2, 34.4, 7.2, 10.6, 17.6; xm = (xa + xb) / 2; yv = -15.5
    B.wand(Q(xb, ye, 0)[:2], Q(xb, yv, 0)[:2], 0, HT, 'pl', reihe(6, 5.6, 1.5, 2.6, 'b', 1.2, nx=2, nz=3, r='ws')); B.wand(Q(xa, yv, 0)[:2], Q(xa, ye, 0)[:2], 0, HT, 'pl', reihe(5, 9.3 - 6.7 + 3., 1.5, 2.6, 'b', 1.2, nx=2, nz=3, r='ws')); L = xb - xa
    B.wand(Q(xa, ye, 0)[:2], Q(xb, ye, 0)[:2], 0, HX, 'pl', reihe(3, 4.6, 2.2, 4.4, 'b', 2.6, nx=3, nz=5, r='ws'), [(0, HX - HT), (L / 2, 0), (L, HX - HT), (L, HX), (0, HX)])
    B.wand(Q(xb, yv, 0)[:2], Q(xa, yv, 0)[:2], 9.6, HX, 'pl', (), [(0, HX - HT), (L / 2, 0), (L, HX - HT), (L, HX - 9.6), (0, HX - 9.6)])
    for s, x in ((1, xb), (-1, xa)):
        f = [Q(x + s * .45, yv, HT - .35), Q(x + s * .45, ye + .3, HT - .35), Q(xm, ye + .3, HX), Q(xm, yv, HX)]; B.f(f if s > 0 else f[::-1], D); B.leiste([tuple(np.array(f[0]) - [0, 0, .06]), tuple(np.array(f[1]) - [0, 0, .06])], .18, .16, 'blei', (s, 0, 0))
        for y in (-8, -2, 4): g = lambda t, yy: tuple(np.array(Q(x + s * .45, yy, HT - .35)) * (1 - t) + np.array(Q(xm, yy, HX)) * t + np.array([s * .05, 0, .07])); f = [g(.35, y - .7), g(.35, y + .7), g(.52, y + .7), g(.52, y - .7)]; B.f(f if s > 0 else f[::-1], 'glh'); B.leiste(f, .1, .06, 'zugs', (s * .65, 0, .75), True)
    B.leiste([Q(xm, yv, HX), Q(xm, ye + .3, HX)], .4, .14, D); B.prisma([Q(xa + .7, yv, 0)[:2], Q(xb - .7, yv, 0)[:2], Q(xb - .7, ye - .7, 0)[:2], Q(xa + .7, ye - .7, 0)[:2]], .1, HT - .6, 'dark', 'dark')
    B.f([(31.2, Y + 1.2, HP + .02), (18.9, Y + 1.2, HP + .02), (18.9, -12, HP + .02), (31.2, -12, HP + .02)], 'blei'); B.wand((sx(34.6, -9), -9.), (35.72, -16.05), 0, 9.6, 'pl'); B.prisma([(35.6, -16.), (31., -16.), (31., -10.), (sx(34.6, -10), -10.)], 9.5, 9.65, 'blei', 'blei'); B.prisma([(b + .5, Y + 1.7), (34.8, Y + 1.7), (33.0, -13), (b + .5, -13)], .1, 9.0, 'dark', 'dark')
def bau(B): giebel(B); glas(B); rotunde(B)
