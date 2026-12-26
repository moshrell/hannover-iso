# Alte Börse (Landschaftliches Haus der Calenberg-Grubenhagenschen Landschaft, An der Börse 2): Tudorgotik, Schaufront nach Fotos (Wikimedia Commons), Höhen LGLN
from modell import *
BLICK = -2.4
F, H, P, R = 'sg', 'st', 'plg', 'holz'
def tud(w, h, r=.3, n=7):       # Tudorbogen, Ursprung unten Mitte
    z = h - w * r; A = [(w / 2 * math.cos(a), z + w * r * (.72 * math.sin(a) + .28 * (1 - math.cos(a)))) for a in np.linspace(0, pi / 2, n)]; return [(-w / 2, 0), (w / 2, 0)] + A + [(-x, y) for x, y in A[::-1][1:]]
def tfen(u, z, w, h, k=2, kaempfer=.36, lit=None):       # Fenster mit k Bahnen, Kämpfer und kleinen Tudorbögen in den Köpfen
    e = w / k; q = fen(u, z, w, h, 'r', k, 1, R, lit, .11); S = [{'z': False, 'p': [(u - w / 2, z + h * (1 - kaempfer)), (u + w / 2, z + h * (1 - kaempfer))]}]
    for i in range(k): m = u - w / 2 + e * (i + .5); S.append({'z': False, 'p': [(m + x, z + h - e * .06 - e * .42 + y) for x, y in tud(e, e * .42, .36)[2:]]}); S.append({'z': False, 'p': [(m, z), (m, z + h * (1 - kaempfer))]}) if e > .55 and h > 2.3 else None; S += [{'z': False, 'p': [(m - e / 2, z + h * (1 - kaempfer) * j / 3), (m + e / 2, z + h * (1 - kaempfer) * j / 3)]} for j in (1, 2)]
    return q + [{'c': f'mul r:{R}', 's': S, 'b': .06}]
def haube(B, x, y, z, w, d=.5, s=1):       # Wasserschlag über Öffnungen: waagerecht, seitlich herabgezogen, mit Endknöpfen
    y0 = y - .12 if s > 0 else y - .2
    B.kasten(x - w / 2 - .1, y0, z, w + .2, .32, .15, H, H, H)
    for k in (-1, 1): B.kasten(x + k * w / 2 - .1, y0, z - d, .2, .26, d + .02, H, H, H); B.kasten(x + k * (w / 2 + .09) - .17, y0, z - d - .16, .34, .3, .18, H, H, H)
def zinnen(B, a, b, z, mat, n, h=.62, t=.42, e=.72, g=.14):       # Brüstung mit Zinnen: Band, Zinnen mit vorspringender Deckplatte
    a, b, n = np.array(a, float), np.array(b, float), np.array(n, float); L = math.dist(a, b); d = (b - a) / L; K = lambda u0, u1, v0, v1, z0, z1, m: B.prisma([tuple(a + d * u + n * v) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))], z0, z1, m, m, m)
    K(0, L, -t, .06, z, z + .5, mat); K(0, L, -t - .02, g, z + .44, z + .54, H); k = max(2, round(L / e)); w = L / k
    for i in range(k): c = w * (i + .5); K(c - w * .3, c + w * .3, -t + .04, .06, z + .5, z + .5 + h, mat); K(c - w * .36, c + w * .36, -t - .02, .12, z + .48 + h, z + .58 + h, H)
def turm(B, x, y, mat):       # achteckiger Eckturm: Sockel, Schaft mit Blendfeldern, auskragende Zinnenkrone
    r = .72; B.dreh(x, y, [(0, r + .22), (1.55, r + .22), (1.75, r + .1), (5.9, r + .1), (6.05, r + .24), (6.3, r + .24), (6.45, r), (12.3, r), (12.45, r + .12), (12.6, r + .12), (12.7, r - .04), (14.9, r - .04), (15.35, r + .3), (15.7, r + .34)], mat, 8); B.dreh(x, y, [(15.7, r + .36), (15.7, .02)], 'blei', 8)
    for i in range(8):
        a = pi / 8 + pi / 4 * i; c, s = math.cos(a), math.sin(a); m = np.array((x + c * (r + .22), y + s * (r + .22))); d = np.array((-s, c)); q = np.array((c, s)); B.prisma([tuple(m + d * u + q * v) for u, v in ((-.2, -.16), (.2, -.16), (.2, .14), (-.2, .14))], 15.68, 16.6, mat, H)
        a = pi / 4 * i; c, s = math.cos(a), math.sin(a); d = np.array((-s, c, 0)); q = np.array((c, s, 0))
        for z0, z1 in ((9.4, 11.7), (6.9, 9.2)): e = np.array((x, y, 0)) + q * (r + .01); B.leiste([tuple(e + d * u + (0, 0, z)) for u, z in ((-.17, z0), (.17, z0), (.17, z1 - .25), (0, z1), (-.17, z1 - .25), (-.17, z0))], .07, .05, H, (c, s, 0))
def rahm(u, z, w, h): return lin([(u - w / 2, z), (u + w / 2, z), (u + w / 2, z + h), (u - w / 2, z + h)], True)
def rosette(u, z, w): return rahm(u, z + .05, w + .08, w + .08) + rahm(u, z + .14, w - .1, w - .1) + [q for i in range(8) for q in auf(u + w * .27 * math.cos(pi / 4 * i), z + .08 + w * .5 - w * .12 + w * .27 * math.sin(pi / 4 * i), w * .24, w * .24, H, 'o')] + auf(u, z + .08 + w * .36, w * .28, w * .28, H, 'o')
PFERD = [(-.62, .1), (-.5, .12), (-.42, .38), (-.36, .1), (-.24, .1), (-.26, .42), (-.12, .56), (.1, .6), (.2, .42), (.38, .5), (.4, .42), (.5, .46), (.46, .6), (.28, .66), (.3, .8), (.5, .84), (.58, .76), (.68, .82), (.56, 1.04), (.42, 1.14), (.38, 1.24), (.3, 1.12), (.14, 1.02), (.06, .86), (-.2, .8), (-.42, .78), (-.56, .9), (-.72, .82), (-.6, .78), (-.52, .62), (-.6, .36)]
def kern(B, x0, x1, y0, y1, z0, z1): B.kasten(x0, y0, z0, x1 - x0, y1 - y0, z1 - z0, 'dark', 'dark', 'dark')
def quer(B, a, d, n, u0, u1, v0, v1, z0, z1, m): B.prisma([tuple(a + d * u + n * v) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))], z0, z1, m, m, m)
def haubeq(B, a, d, n, u, z, w, t=.5):       # Wasserschlag wie haube(), an beliebiger Wand
    K = lambda *q: quer(B, a, d, n, *q); K(u - w / 2 - .1, u + w / 2 + .1, -.1, .2, z, z + .15, H)
    for k in (-1, 1): K(u + k * w / 2 - .1, u + k * w / 2 + .1, -.1, .14, z - t, z + .02, H); K(u + k * (w / 2 + .09) - .17, u + k * (w / 2 + .09) + .17, -.1, .19, z - t - .16, z - t + .02, H)
def nordseite(B, a, d, n, L):       # Seite zum Hof der Nachbarn nach Foto: vorn zwei gerahmte Achsen, dann eine moderne ohne Rahmen, dann wieder gerahmt; oben schmale Fenster in halbem Abstand
    U = [2.6 + (L - 5.2) * (i + .5) / 6 for i in range(6)]; t = [auf(L / 2, 0, L, .3, 'dh')]; h = (L - 5.2) / 12
    for i, u in enumerate(U):
        if i == 3: t += tfen(u, 2.3, 1.45, 3.1, 1, .3, 'off') + tfen(u, 5.85, 1.45, 3.6, 1, .3, 'off')
        else: t += auf(u, 2.55, 1.6, 2.4, H) + tfen(u, 2.7, 1.28, 2.1, 2, .34) + auf(u, 6.6, 1.65, 2.75, H) + tfen(u, 6.75, 1.3, 2.4); haubeq(B, a, d, n, u, 4.98, 1.75); haubeq(B, a, d, n, u, 9.42, 1.85)
        for v in ([u, u + h] if i < 5 else [u]): t += fen(v, 10.15, .78, 1.15, 'r', 2, 2, R)
    u = (U[4] + U[5]) / 2; return t + auf(u, .02, 1.75, 1.46, 'hex:4a2016') + lin([(u, .05), (u, 1.45)])
def bau(B):
    X, ys, yn = 16.5, 14.4, -10.6; zk = 12.35; gx = 6.2; U = [-7.32, -3.66, 0, 3.66, 7.32]
    # ---- Schaufront ----
    T = []
    for x in U:
        u = x + X; T += rosette(u, 10.25, .95) + auf(u, 6.62, 1.72, 2.72, H) + tfen(u, 6.75, 1.36, 2.4)
    B.wand((-X, ys), (X, ys), gx, zk, F, [T])
    for s in (1, -1):
        a, b = (2.1, X) if s > 0 else (-X, -2.1); T = []
        for x in [v for v in U if v * s > .1]: u = x - a; T += auf(u, 2.55, 1.62, 2.4, H) + tfen(u, 2.7, 1.28, 2.1, 2, .34) + auf(u, .42, 1.25, .8, H) + fen(u, .5, 1., .62, 'r', 4, 1, 'tm', 'off', .06)
        B.wand((a, ys), (b, ys), 0, gx, F, [auf((b - a) / 2, 0, b - a, .3, 'dh'), T])
        for x in [v for v in U if v * s > .1]: haube(B, x, ys, 4.98, 1.75); B.kasten(x - .85, ys - .1, 2.4, 1.7, .32, .16, H, H, H)
    for x in U: haube(B, x, ys, 9.42, 1.85); B.kasten(x - .85, ys - .1, 6.48, 1.7, .3, .16, H, H, H)
    for a, b in ((-10.4, -1.95), (1.95, 10.4)): B.kasten(a, ys - .1, 1.55, b - a, .3, .16, H, H, H)
    B.kasten(-10.4, ys - .1, 6.12, 20.8, .3, .2, H, H, H); B.kasten(-X, ys - .1, zk - .1, 2 * X, .34, .28, H, H, H); B.kasten(-X, ys - .1, zk + .12, 2 * X, .42, .1, H, H, H)
    for a, b in ((-X, -1.75), (1.75, X)): zinnen(B, (a, ys + .02), (b, ys + .02), zk + .2, F, (0, 1))
    # Portal: gestufte Laibung, Gitter im Bogen, Treppe im Licht
    w = 4.2; O = lambda k: [(w / 2 + x, z) for x, z in tud(1.86 + k * 2, 4.2 + k, .34)]
    B.loch((-2.1, ys), (2.1, ys), 0, [(0, 0), (w, 0), (w, gx), (0, gx)], [O(.36)], .3, F, H); B.loch((-2.1, ys - .28), (2.1, ys - .28), 0, [(.3, 0), (w - .3, 0), (w - .3, 5.2), (.3, 5.2)], [O(.18)], .3, H); B.loch((-2.1, ys - .56), (2.1, ys - .56), 0, [(.3, 0), (w - .3, 0), (w - .3, 5.2), (.3, 5.2)], [O(0)], .4, H)
    for k in (.36, .18, 0): B.leiste([(x - w / 2, ys + (.0 if k == .36 else -.28 if k == .18 else -.56), z) for x, z in O(k)[2:]], .09, .06, H, (0, 1, 0))
    for s in (-1, 1): B.kasten(s * 1.55 - .16, ys - .05, .25, .32, .22, 4.75, H, H, H); [B.stab((s * v, ys + e, .3), (s * v, ys + e, 3.6), .055, H, 6) for v, e in ((1.3, .02), (1.17, -.24))]; B.kasten(min(s * 1.75, s * 1.35), ys - .02, 0, .4, .3, .4, H, H, H)
    for s in (-1, 1):       # Zwickel: Blattwerk
        for a, z, r in ((0, 4.52, .15), (.24, 4.2, .1), (.27, 4.62, .11), (-.22, 4.68, .09), (.08, 4.24, .06)):
            c = (s * (1. + a), ys + .06, z); k = [(c[0] + r * math.cos(v), c[1], c[2] + r * math.sin(v)) for v in np.linspace(0, 2 * pi, 11)[:-1]]; B.f(k, H); B.leiste([(p[0], ys - .02, p[2]) for p in k], .05, .1, H, (0, 1, 0), True)
    B.kasten(-1.71, ys - .05, 4.86, 3.42, .22, .16, H, H, H); haube(B, 0, ys, 5.3, 3.9, 1.1); B.schrift((0, ys + .02, 5.62), (0, 1), .42, 'B Ö R S E', 'gold', 0., 'serif', .1)
    kern(B, -2.1, -1.1, 8., ys - .97, .05, 6.1); kern(B, 1.1, 2.1, 8., ys - .97, .05, 6.1)
    for s in (-1, 1): B.f([(s * .99, ys - .9, 0), (s * .99, 9.6, 0), (s * .99, 9.6, 5.2), (s * .99, ys - .9, 5.2)][::s], 'or')
    B.f([(-1, 9.6, 0), (1, 9.6, 0), (1, 9.6, 5.2), (-1, 9.6, 5.2)], 'or', .3); B.f([(-1, 9.6, 4.95), (1, 9.6, 4.95), (1, ys - .5, 4.95), (-1, ys - .5, 4.95)], 'or')
    for i in range(10): v = ys - .97 - i * .31; e = 9.55 if i == 9 else v - .34; B.kasten(-1.03, e, .16 * i - .06, 2.06, v - e, .22, 'dh')
    B.kasten(-1.25, ys - .95, -.02, 2.5, 1.4, .13, 'dq'); B.kasten(-1.08, ys - .97, .0, 2.16, .62, .2, 'dq')
    for y in (13., 12.2, 11.4, 10.6): B.dreh(-.86, y, [(3.2, .02), (3.21, .062), (3.52, .062), (3.53, .02)], 'tm', 10); B.kasten(-1., y - .03, 3.33, .12, .06, .07, 'tm')       # Wandleuchten, Licht nach oben und unten
    B.stab((-.93, 13.05, 1.12), (-.93, 10.2, 2.6), .022, 'lant', 6); [B.stab((-1., 13.05 - 2.85 * f, 1.12 + 1.48 * f), (-.93, 13.05 - 2.85 * f, 1.12 + 1.48 * f), .012, 'tm', 4) for f in (.1, .5, .9)]
    # Gitter im Bogen: senkrechte Stäbe, darüber ein Netz aus sich kreuzenden Bögen
    G = sg.Polygon(tud(1.84, 4.18, .34)); gy = ys - .76; zg = 3.22; X8 = np.linspace(-.8, .8, 8)
    for x in X8:
        B.stab((x, gy, 2.5), (x, gy, zg + .02), .013, 'tm', 4)
        for k in (-1, 1):
            g = G.intersection(sg.LineString([(x + k * 1.25 * (1 - math.cos(t)), zg + 1.25 * math.sin(t)) for t in np.linspace(0, 1.4, 12)])); g = max(g.geoms, key=lambda q: q.length) if hasattr(g, 'geoms') else g
            if g.geom_type == 'LineString' and g.length > .05: C = list(g.coords); [B.stab((*p[:1], gy + k * .012, p[1]), (*q[:1], gy + k * .012, q[1]), .012, 'tm', 4) for p, q in zip(C, C[1:])]
    B.stab((-.93, gy, 2.5), (.93, gy, 2.5), .024, 'tm', 5); B.stab((-.93, gy, zg), (.93, gy, zg), .015, 'tm', 4)
    # Wappenaufsatz zwischen zwei Pfeilerchen
    B.wand((-1.5, ys + .16), (1.5, ys + .16), zk, 15.2, P, [rahm(1.5, 12.98, 2.66, 1.9), rahm(1.5, 13.1, 2.4, 1.66), [{'c': H, 's': [{'p': [(1.5 + x * 1.35, 13.12 + z * 1.18) for x, z in PFERD]}]}], [q for x, z in ((.5, 13.2), (2.42, 13.2), (.5, 14.4), (2.42, 14.4), (1.75, 13.15), (.55, 13.65), (2.4, 13.75), (1.1, 14.4), (.85, 14.5), (1.35, 14.52), (.75, 13.1), (2.15, 13.1)) for q in auf(x, z, .3, .3, H, 'o')]]); B.kasten(-1.5, ys - .55, zk, 3., .69, 2.84, P); B.kasten(-1.55, ys - .6, 15.1, 3.1, .86, .16, H, H, H)
    for i in range(9): x = -1.28 + .32 * i; B.kasten(x - .1, ys - .5, 15.25, .2, .62, .24, H)
    for s in (-1, 1):
        x, y = s * 1.75, ys - .16; B.dreh(x, y, [(zk - .5, .3), (zk + .2, .4), (13., .4), (13.1, .33), (16.5, .31), (16.75, .5), (16.95, .5)], P, 8); B.dreh(x, y, [(16.95, .5), (16.96, .02)], H, 8)
        for i in range(4): a = pi / 4 + pi / 2 * i; B.kasten(x + .34 * math.cos(a) - .11, y + .34 * math.sin(a) - .11, 16.93, .22, .22, .3, H)
    # Vieleckige Erker in den Eckachsen
    for s in (-1, 1):
        q = [(s * 12.9 + v, y) for v, y in ((-2.45, ys - .3), (-2.45, ys), (-1.55, ys + .85), (1.55, ys + .85), (2.45, ys), (2.45, ys - .3))]
        def T(i, L):
            u = L / 2
            if i == 2: return [auf(u, 0, L, .3, 'dh'), auf(u, 2.55, 1.72, 2.45, H), tfen(u, 2.7, 1.36, 2.15, 2, .34), auf(u, 6.62, 2.3, 3.12, H), tfen(u, 6.75, 1.95, 2.85, 3), auf(u, .42, 1.3, .8, H), fen(u, .5, 1.05, .62, 'r', 4, 1, 'tm', 'off', .06)]
            return [auf(u, 0, L, .3, 'dh')]
        B.zug(q, 0, 10.5, F, T, False); haube(B, s * 12.9, ys + .85, 5.03, 1.9); B.kasten(s * 12.9 - .92, ys + .75, 2.4, 1.84, .32, .16, H, H, H); B.kasten(s * 12.9 - 1.2, ys + .75, 6.48, 2.4, .3, .16, H, H, H); haube(B, s * 12.9, ys + .85, 9.82, 2.5)
        for z, h, e in ((1.55, .16, .16), (6.12, .2, .16), (10.3, .24, .2)): B.prisma([(s * 12.9 + v * (1 + e / 2.6), y + (e if y > ys - .1 else 0)) for v, y in ((-2.45, ys - .3), (-2.45, ys), (-1.55, ys + .85), (1.55, ys + .85), (2.45, ys), (2.45, ys - .3))], z, z + h, H, H, H)
        B.prisma(q, 10.45, 10.7, F, 'blei')
        for a, b in zip(q[1:], q[2:-1]): d = (np.array(b) - a) / math.dist(a, b); zinnen(B, a, b, 10.45, F, (-d[1], d[0]), .3, .28, .5, .1)
    # ---- Seiten und Rückseite: Putz ----
    def seite(L): u = [2.6 + (L - 5.2) * (i + .5) / 6 for i in range(6)]; return [auf(L / 2, 0, L, .3, 'dh'), [q for v in u for q in auf(v, 2.55, 1.5, 2.4, H) + tfen(v, 2.7, 1.2, 2.1, 2, .34) + auf(v, 6.6, 1.5, 2.55, H) + tfen(v, 6.75, 1.2, 2.25) + (tfen(v, 10., 1.1, 1.1, 2, .2))]]
    def rueck(L): n = max(2, int(L / 3.4)); return [auf(L / 2, 0, L, .3, 'dh'), [q for i in range(n) for v in [L * (i + .5) / n] for q in auf(v, 2.55, 1.5, 2.4, H) + tfen(v, 2.7, 1.2, 2.1, 2, .34) + auf(v, 6.6, 1.5, 2.55, H) + tfen(v, 6.75, 1.2, 2.25)]]
    Q = [(X, ys), (X, yn), (4.55, yn), (4.55, -14.4), (-4.55, -14.4), (-4.55, yn), (-X, yn), (-X, ys)]
    for i, (a, b) in enumerate(zip(Q, Q[1:])):
        L = math.dist(a, b); d = (np.array(b) - a) / L; n = np.array((-d[1], d[0])); mitte = i == 3
        B.wand(a, b, 0, zk, P, [nordseite(B, np.array(a, float), d, n, L)] if i == 6 else [seite] if L > 20 else [auf(L / 2, 0, L, .3, 'dh')] if L < 5 else [auf(L / 2, 0, L, .3, 'dh'), [q for v in (1.9, L / 2, L - 1.9) for q in auf(v, 2.6, 1.75, 6.9, H) + tfen(v, 2.75, 1.45, 6.6, 2, .3)]] if mitte else [rueck])
        if i == 6: um = 2.6 + (L - 5.2) * 3.5 / 6; [quer(B, np.array(a, float), d, n, *q, -.1, .13, 6.12, 6.3, H) for q in ((0, um - .74), (um + .74, L))]       # die moderne Achse schneidet das Gurtgesims
        for z, h, e in ((1.55, .16, .15), (6.12, .18, .13), (zk - .1, .3, .24)): z == 6.12 and i == 6 or B.prisma([tuple(np.array(p) + n * k + d * f) for p, k, f in ((a, -.1, 0), (b, -.1, 0), (b, e, e if mitte else 0), (a, e, -e if mitte else 0))], z, z + h, H, H, H)
        zinnen(B, np.array(a) + n * .02, np.array(b) + n * .02, zk + .2, P, n)
    for x, y in ((-X, ys), (X, ys), (X, yn), (-X, yn)): turm(B, x, y, F if y > 0 else P)
    # ---- Dächer aus Blech um den Lichthof ----
    M = 'blei'; h = [(-8., 2.), (7., 2.), (7., 6.6), (-8., 6.6)]
    B.platte((0, 0, 12.45), (1, 0, 0), (0, 1, 0), sg.box(-X, yn, X, ys).union(sg.box(-4.55, -14.4, 4.55, yn + .1)).difference(sg.box(-8, 2, 7, 6.6)), M, 0., (0, 0, 1))
    B.sattel(-15.9, 15.9, yn + .6, 2., 12.5, 15.3, M, 0., True, (6., 6.), False); B.sattel(-4., 4., yn - 3.3, -2., 12.5, 14.6, M, 0., False, (3.4, 0), False); B.sattel(-15.9, 15.9, 6.6, ys - .5, 12.5, 13.9, M, 0., True, (3.4, 3.4), False)
    for a, b in ((-15.9, -8.), (7., 15.9)): B.sattel(a, b, -1.3, 10.4, 12.5, 13.9, M, 0., False, (0, 0), False)
    for i in range(4): a, b = h[i], h[(i + 1) % 4]; L = math.dist(a, b); B.wand(b, a, 9.9, 13.0, P, [[q for k in range(int(L / 2.3)) for q in fen(L * (k + .5) / int(L / 2.3), 10.3, 1.1, 1.6, 'r', 2, 2, 'ws')]])
    for a, b in zip(h, h[1:] + h[:1]): x0, x1, y0, y1 = min(a[0], b[0]) - .18, max(a[0], b[0]) + .18, min(a[1], b[1]) - .18, max(a[1], b[1]) + .18; B.kasten(x0, y0, 12.8, x1 - x0, y1 - y0, .28, M, M, M)
    B.kasten(-8, 2, 9.5, 15, 4.6, .5, P, 'ter')
    for x, y, z in ((-6.4, -7.8, 13.2), (1.2, -6.4, 14.2), (-1.6, -1.2, 14.6), (1.5, -1.2, 14.6), (-13.4, 12.3, 12.95), (-11.4, 12.3, 12.95), (10.2, 12.3, 12.95), (12.2, 12.3, 12.95)): B.kasten(x - .6, y - .6, z - .8, 1.2, 1.2, 1.15, 'pln', 'glm')
    for x, y, z in ((-5., -4.6, 14.6), (6., -3.6, 15.), (13.4, -8.2, 12.6)): B.kasten(x - .5, y - .4, z - 1.2, 1., .8, 2.4, 'bk'); B.kasten(x - .6, y - .5, z + 1.15, 1.2, 1., .14, H)
    kern(B, -X + .7, X - .7, yn + .7, 9.4, .2, 9.3); kern(B, -X + .7, -2.2, 9., ys - .7, .2, 12.2); kern(B, 2.2, X - .7, 9., ys - .7, .2, 12.2); kern(B, -2.3, 2.3, 9.7, ys - .7, 6.2, 12.2); kern(B, -4., 4., -13.8, yn + 1, .2, 12.2); kern(B, -X + .7, X - .7, yn + .7, 1.6, 9.2, 12.2); [kern(B, s * 12.9 - 1.6, s * 12.9 + 1.6, ys - .8, ys + .25, .2, 10.3) for s in (-1, 1)]; kern(B, -X + .7, -8.4, 1., 9.5, 9.2, 12.2); kern(B, 7.4, X - .7, 1., 9.5, 9.2, 12.2)
    # Fahnenstangen an den fünf mittleren Achsen, an den äußeren hängt eine Fahne
    for x in U:
        a, b = np.array((x - .62, ys + .02, 7.35)), np.array((x - .74, ys + 1.75, 9.35)); B.stab(tuple(a), tuple(b), .028, 'ws', 6); B.dreh(b[0], b[1], [(b[2] - .04, .02), (b[2], .05), (b[2] + .07, .05), (b[2] + .1, .02)], 'gold', 6); B.kasten(a[0] - .07, ys - .02, 7.2, .14, .12, .3, 'tm')
        if abs(x) < 7: continue
        T_ = np.linspace(.97, .42, 9); O_ = [a + (b - a) * t + (.055 * (-1) ** i, 0, 0) for i, t in enumerate(T_)]; W_ = [np.array((p[0] * 1. + .02 * (-1) ** i, ys + .55 + (p[1] - ys - .55) * .55, p[2] - 2.25 - .25 * (1 - i / 8))) for i, p in enumerate(O_)]
        for i in range(8): B.f([tuple(O_[i]), tuple(O_[i + 1]), tuple(W_[i + 1]), tuple(W_[i])], 'btb')
