# Bethlehemkirche Linden-Nord (Karl Mohrmann, 1903–06): Grundriss OSM, Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = 2.95; KIRCHE = 1
G, GO, R, K, Z, C, HS = 'rst', 'sg', 'rss', 'kst', 'tl', 'kup', 'dh'       # Turm: Bruchstein unten, heller Sandstein in der Glockenzone, Gliederung rot; Schiff und Chor: Kalkstein mit graubrauner Gliederung
def kern(B, x0, x1, y0, y1, z0, z1): B.kasten(x0, y0, z0, x1 - x0, y1 - y0, z1 - z0, 'dark', 'dark', 'dark')
def sims(B, x0, x1, y0, y1, z, h=.3, e=.16, m=R): B.kasten(x0 - e, y0 - e, z, x1 - x0 + 2 * e, y1 - y0 + 2 * e, h, m, m, m)
def helm(B, x0, x1, y0, y1, z, zs, r, spitze, ue=.38):       # Helm: vier flache Schürzen, daraus achteckige Nadel mit Falzen und Lüftungshauben
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; E = [(x0 - ue, y1 + ue), (x1 + ue, y1 + ue), (x1 + ue, y0 - ue), (x0 - ue, y0 - ue)]; f = r / math.cos(pi / 8); O = [(cx + f * math.cos(a), cy + f * math.sin(a)) for a in (pi * 5 / 8, pi * 3 / 8, pi / 8, -pi / 8, -pi * 3 / 8, -pi * 5 / 8, -pi * 7 / 8, pi * 7 / 8)]
    B.kasten(x0 - ue, y0 - ue, z - .22, x1 - x0 + 2 * ue, y1 - y0 + 2 * ue, .24, C, C, C)
    for k in range(4):
        a, b, c, d = E[k], E[(k + 1) % 4], O[2 * k + 1], O[2 * k]; B.f([(*a, z), (*b, z), (*c, zs), (*d, zs)], C); e = O[(2 * k + 2) % 8]; B.f([(*b, z), (*e, zs), (*c, zs)], C); n = (*(np.array(c) + d - (2 * cx, 2 * cy)), 2.)
        for j in range(1, 6): t = j / 6; p, q = np.array(a) + (np.array(b) - a) * t, np.array(d) + (np.array(c) - d) * t; B.leiste([(*p, z), (*q, zs)], .07, .07, C, n)
        for p, q in ((b, c), (b, e)): B.leiste([(*p, z), (*q, zs)], .14, .09, C, (*(np.array(b) - (cx, cy)), 2.))
    B.f([(*o, zs - .01) for o in O], C); S = (cx, cy, spitze)
    for i in range(8):
        a, b = O[i], O[(i + 1) % 8]; B.f([(*a, zs), (*b, zs), S], C); B.leiste([(*a, zs), S], .14, .1, C, (a[0] - cx, a[1] - cy, .4)); m = (np.array(a) + b) / 2; B.leiste([(*m, zs), (*(m + (np.array((cx, cy)) - m) * .8), zs + (spitze - zs) * .8)], .07, .06, C, (m[0] - cx, m[1] - cy, .4))
        for t in (.12, .3, .48, .66) if i % 2 else (.21, .39, .57): p = m + (np.array((cx, cy)) - m) * t; q = (m - (cx, cy)) / np.linalg.norm(m - (cx, cy)); c = np.array((*p, zs + (spitze - zs) * t)); u = np.array([-q[1], q[0]]); h = .34 * (1 - t * .4); V = [tuple(c + (*(u * a + q * b), z_)) for a, b, z_ in ((-h * .6, .02, 0), (h * .6, .02, 0), (0, .06, h * 1.3), (-h * .5, .26, h * .35), (h * .5, .26, h * .35))]; B.f([V[3], V[4], V[2]], C); B.f([V[0], V[3], V[2]], C); B.f([V[4], V[1], V[2]], C); B.f([V[0], V[1], V[4], V[3]], 'dark')
    B.dreh(cx, cy, [(spitze - .5, .1), (spitze + .1, .12), (spitze + .3, .34), (spitze + .55, .4), (spitze + .8, .32), (spitze + 1., .04)], 'brz', 10)
def stern(B, x, y, z, r, n=(1, 0)):       # Bronzestern auf jeder Turmspitze
    u = np.array([-n[1], n[0]]); P = [(r * (1 if i % 2 == 0 else .5) * math.sin(pi * i / 6), r * (1 if i % 2 == 0 else .5) * math.cos(pi * i / 6)) for i in range(12)]
    for s in (1, -1): Q = [(x + u[0] * a + n[0] * .06 * s, y + u[1] * a + n[1] * .06 * s, z + b) for a, b in P]; B.f(Q[::s], 'brz')
    Q = [[(x + u[0] * a + n[0] * v, y + u[1] * a + n[1] * v, z + b) for a, b in P] for v in (.06, -.06)]; [B.f([Q[0][i], Q[0][(i + 1) % 12], Q[1][(i + 1) % 12], Q[1][i]], 'brz') for i in range(12)]
def schall(u, z, b, h, n=2, lit='hi'):       # gekuppelte Schallöffnung mit Mittelsäule
    e = b / n; return auf(u, z - .15, b + .6, h + .45, GO, 'b') + auf(u, z, b, h * .98, 'sb', 'b') + [q for i in range(n) for q in lam(u - b / 2 + e * (i + .5), z, e * .74, h * .72)] + auf(u, z - .3, b + .7, .2, GO)
def rosef(u, z, w, n=12, m=HS): return auf(u, z - w / 2 - .42, w + .84, w + .84, m, 'o') + auf(u, z - w / 2 - .2, w + .4, w + .4, 'sb', 'o') + rose(u, z, w, n, 'dh', '')
def quoin(L, z1, seiten=(0, 1), m=R): return [q for s in seiten for i in range(int(z1 / .62)) for w in [.78 if i % 2 else .46] for q in auf(w / 2 if s == 0 else L - w / 2, .02 + i * .62, w, .58, m)]
def turm(B):
    x0, x1, yn, ys, cy = -19.3, -12.7, -9.1, 10.4, .65; zu, zm = 29.4, 36.6; B.system(x0, cy, pi / 2); a = 9.75; b = 3.9
    # Westfront
    def west(L):
        m = L / 2; T = [auf(m, 0, L, 1., 'rk'), auf(m, 1., L, .2, R), quoin(L, zu - 1.2)]
        T += [auf(m, 24.35, L - .9, zu - 24.4, GO), auf(m, 18.6 - 2.62, 5.24, 5.24, R, 'o'), auf(m, 18.6 - 2.25, 4.5, 4.5, 'dark', 'o')]
        for s in (-1, 1): T += schall(m + s * 6.75, 25.2, 2.1, 3.2) + schall(m + s * 1.75, 25.2, 2.3, 3.4) + fen(m + s * 6.2, 11.8, .28, 1.5, 'r', 1, 1, R, 'dim', .04) + fen(m + s * 6.2, 21., .28, 1.5, 'r', 1, 1, R, 'dim', .04)
        for s in (-1, 1): q = m + s * 6.6; T += [z for x, y in ((0, .3), (0, -.3), (.3, 0), (-.3, 0)) for z in auf(q + x, 3.55 + y, .75, .75, 'dh', 'o')] + [z for x, y in ((0, .2), (0, -.2), (.2, 0), (-.2, 0)) for z in auf(q + x, 3.7 + y, .44, .44, 'dark', 'o')]
        return T
    B.wand((-a, 0), (a, 0), 0, zu, G, [west])
    for s in (1, -1): p, q = ((a, 0), (a, -6.6)) if s > 0 else ((-a, -6.6), (-a, 0)); B.wand(p, q, 0, zu, G, [lambda L: [auf(L / 2, 0, L, 1., 'rk'), auf(L / 2, 1., L, .2, R), quoin(L, zu - 1.2), auf(L / 2, 24.35, L - .9, zu - 24.4, GO), schall(L / 2 - 1.45, 25.2, 2., 3.2), schall(L / 2 + 1.45, 25.2, 2., 3.2), fen(L / 2, 12., .28, 1.5, 'r', 1, 1, R, 'dim', .04), fen(L / 2, 18., .28, 1.5, 'r', 1, 1, R, 'dim', .04)]])
    B.wand((a, -6.6), (-a, -6.6), 0, zu, G, [lambda L: [quoin(L, zu - 1.2), auf(L / 2, 24.35, L - .9, zu - 24.4, GO), *[schall(L / 2 + k, 25.2, 2.1, 3.2) for k in (-6.75, -1.75, 1.75, 6.75)]]])
    # Aufsatz des Mittelturms mit Uhr
    def oben(L):
        m = L / 2; T = [quoin(L, 0)] + [[*auf(w / 2 if s < 0 else L - w / 2, zu + i * .62, w, .58, R)] for s in (-1, 1) for i in range(11) for w in [.72 if i % 2 else .42]]
        for k in (-2.25, 0, 2.25): T += auf(m + k, 34.05, 1.75, 1.75, 'sb', 'b') + [q for e in (-.4, .4) for q in lam(m + k + e, 34.25, .62, 1.25)] + auf(m + k, 33.9, 1.9, .16, GO)
        return T + auf(m, 30.6, 2.7, 2.7, R)
    q = [(-b, 0), (b, 0), (b, -6.6), (-b, -6.6)]; B.zug(q, zu - .6, zm, GO, lambda i, L: [oben(L)] if i in (0, 2) else [[*auf(w / 2 if s < 0 else L - w / 2, zu + j * .62, w, .58, R)] for s in (-1, 1) for j in range(11) for w in [.72 if j % 2 else .42]] + [t for k in (-1.4, 1.4) for t in auf(L / 2 + k, 34.05, 1.75, 1.75, 'sb', 'b') + [z for e in (-.4, .4) for z in lam(L / 2 + k + e, 34.25, .62, 1.25)]])
    B.uhr((0, .1, 31.95), (0, 1, 0), 1.08, 'uhrd'); B.uhr((0, -6.7, 31.95), (0, -1, 0), 1.08, 'uhrd')
    for x, y, z, h in ((-b - .1, -6.7, zm - .5, .3),): B.kasten(x, y, z, 2 * b + .2, 6.8, h, R, R, R)
    for s in (1, -1): X0, X1 = sorted((s * b, s * a)); B.kasten(X0 - .1, -6.7, zu - .5, X1 - X0 + .2, 6.8, .3, R, R, R); helm(B, X0, X1, -6.6, 0, zu - .05, zu + 4.6, 1.72, 56.8)
    helm(B, -b, b, -6.6, 0, zm + .02, zm + 5., 2.15, 71.2); stern(B, 0, -3.3, 73.2, .85, (0, 1)); B.stab((0, -3.3, 72.), (0, -3.3, 73.), .05, 'brz', 6); [(stern(B, v * (a + b) / 2, -3.3, 58.45, .62, (0, 1)), B.stab((v * (a + b) / 2, -3.3, 57.6), (v * (a + b) / 2, -3.3, 58.4), .045, 'brz', 6)) for v in (-1, 1)]; masswerk(B, 18.6)
    kern(B, -a + .7, a - .7, -5.85, -.75, .25, zu - .4); kern(B, -b + .7, b - .7, -5.9, -.7, zu - .4, zm - .2)
    apostel(B); portal(B); B.system()
def masswerk(B, z0):       # Westrose: zwölf Felder mit eckigen Spitzen, Kranz aus sechs Dreipässen um das Auge, außen vierundzwanzig kleine Löcher; ohne Verglasung
    G_ = sg.Point(0, 0).buffer(2.24, 24); P = lambda r, t: (r * math.cos(t), r * math.sin(t)); H = [sg.Point(0, 0).buffer(.6, 12)]
    for i in range(12):
        t = 2 * pi * i / 12 + pi / 12; H.append(sg.Polygon([P(1.36, t - .15), P(1.66, t - .205), P(1.93, t), P(1.66, t + .205), P(1.36, t + .15), P(1.27, t)])); u = 2 * pi * i / 12; H += [sg.Point(*P(2.03, u + v * .062)).buffer(.085, 4) for v in (-1, 1)]
    for i in range(6): t = 2 * pi * i / 6; H += [sg.Point(P(.98, t)[0] + .1 * math.cos(t + q), P(.98, t)[1] + .1 * math.sin(t + q)).buffer(.085, 4) for q in (0, 2 * pi / 3, 4 * pi / 3)]
    G_ = G_.difference(so.unary_union(H))
    for e, n in ((.085, (0, 1, 0)), (-.03, (0, -1, 0))): B.platte((0, e, z0), (1, 0, 0), (0, 0, 1), G_, R, 0., n)
    for g in (G_.geoms if hasattr(G_, 'geoms') else [G_]):
        for Q in (sg.polygon.orient(g, 1.).exterior, *sg.polygon.orient(g, 1.).interiors): V = list(Q.coords); [B.f([(p[0], .085, z0 + p[1]), (p[0], -.03, z0 + p[1]), (q[0], -.03, z0 + q[1]), (q[0], .085, z0 + q[1])], R) for p, q in zip(V, V[1:])]
    ring = lambda r, w, h, m, e, k: B.leiste([(r * math.cos(t), e, z0 + r * math.sin(t)) for t in np.linspace(0, 2 * pi, k + 1)[:-1]], w, h, m, (0, 1, 0), True)
    ring(2.42, .38, .14, 'rk', .05, 40); ring(.66, .15, .07, R, .085, 24)
    for i in range(12): t = 2 * pi * i / 12; B.leiste([(1.24 * math.cos(t), .085, z0 + 1.24 * math.sin(t)), (1.72 * math.cos(t), .085, z0 + 1.72 * math.sin(t))], .09, .07, R, (0, 1, 0))
    for i in range(6): t = 2 * pi * i / 6; B.leiste([(.98 * math.cos(t) + .25 * math.cos(q), .085, z0 + .98 * math.sin(t) + .25 * math.sin(q)) for q in np.linspace(0, 2 * pi, 13)[:-1]], .07, .06, R, (0, 1, 0), True)
def apostel(B):       # je vier Apostel auf Goldgrund in Rundbogennischen
    for s in (1, -1):
        c = s * 6.95; w = 5.2; N = [w / 2 + (i - 1.5) * 1.22 for i in range(4)]; B.loch((c - w / 2, .32), (c + w / 2, .32), 4.75, [(0, 0), (w, 0), (w, 2.7), (0, 2.7)], [oeff(u, .36, .94, 1.92, 'b') for u in N], .3, 'dq'); B.wand((c - w / 2, .03), (c + w / 2, .03), 4.8, 7.4, 'gold', []); B.kasten(c - w / 2 - .1, -.1, 7.4, w + .2, .62, .2, 'dq', 'dq', 'dq'); B.kasten(c - w / 2 - .1, -.1, 4.6, w + .2, .62, .2, 'dq', 'dq', 'dq')
        for v in (-1, 1): x = c + v * w / 2; B.f([(x, -.1, 4.75), (x, .32, 4.75), (x, .32, 7.45), (x, -.1, 7.45)], 'dq')
        for u in N: plastik(B, 'figur', c - w / 2 + u, .2, 5.12, 1.72, (0, 1), 'brz')
        for i in range(5): x = c + (i - 2) * 1.22; B.dreh(x, .4, [(5.05, .13), (5.2, .09), (6.25, .09), (6.4, .15), (6.5, .15)], R, 8)
def portal(B):       # Vorbau mit gestuftem Säulenportal, Mosaik im Bogenfeld, drei Bronzetüren
    y, w, zt, zg = 1.25, 4., 5.5, 11.4; O = lambda r: [(w - r, 1.)] + [(w - r * math.cos(t), 4.1 + r * math.sin(t)) for t in np.linspace(0, pi, 19)] + [(w + r, 1.)]; P = [(0, 0), (2 * w, 0), (2 * w, zt), (w, zg), (0, zt)]; rr = (3.05, 2.72, 2.4, 2.1)
    B.loch((-w, y), (w, y), 0, P, [O(rr[0])], .35, R)
    for i, r in enumerate(rr[1:]): B.loch((-w, y - .34 * (i + 1)), (w, y - .34 * (i + 1)), 0, [(.3, 0), (2 * w - .3, 0), (2 * w - .3, 5.3), (w + 1.6, 7.4), (w - 1.6, 7.4), (.3, 5.3)], [O(r)], .36 if i < 2 else .5, ('sb', R, 'sb')[i] if i != 2 else R)
    for i, r in enumerate(rr[:3]):       # Säulen in den Stufen, Bogenwulste
        yy = y - .34 * i - .17; m = (r + rr[i + 1]) / 2 + .02; [B.dreh(s * m, yy, [(1., .19), (1.3, .19), (1.4, .125), (3.45, .12), (3.55, .16), (3.95, .21)], R, 9) for s in (-1, 1)]; [B.kasten(s * m - .22, yy - .22, 3.92, .44, .44, .16, R, R, R) for s in (-1, 1)]; B.leiste([(r * math.cos(t), yy + .17, 4.1 + r * math.sin(t)) for t in np.linspace(0, pi, 21)], .1, .07, 'sb', (0, 1, 0)); B.leiste([((r + .22) * math.cos(t), y, 4.1 + (r + .22) * math.sin(t)) for t in np.linspace(0, pi, 21)], .16, .12, R, (0, 1, 0)) if i == 0 else None
    yb = y - 1.35; T = lambda L: [auf(L / 2, 1., 4.3, 5.3, R, 'b'), [{'c': 'gold', 's': [{'p': [(L / 2 + 2. * math.cos(t), 4.15 + 1.98 * math.sin(t)) for t in np.linspace(0, pi, 19)]}]}], *[tuer_(L / 2 + k * 1.38, 1.02, 1.12, 2.5) for k in (-1, 0, 1)], auf(L / 2, 3.68, 4.2, .34, R)]
    B.wand((-2.4, yb), (2.4, yb), .5, 6.8, R, [T])
    # Mosaik: thronender Christus, Begleitfiguren, blauer Grund
    M = lambda pts, m, e: B.f([(x, yb + e, z) for x, z in pts], m); M([(1.9 * math.cos(t), 4.2 + 1.84 * math.sin(t)) for t in np.linspace(0, pi, 19)], 'gold', .09); M([(1.86, 4.2), (1.7, 4.75), (-1.7, 4.75), (-1.86, 4.2)], 'gru', .11)
    kr = lambda x, z, r, m, e, k=14: M([(x + r * math.cos(t), z + r * math.sin(t)) for t in np.linspace(0, 2 * pi, k + 1)[:-1]], m, e)
    def person(x, h, rock, mantel, n, e, v=0.):       # Gewandfigur: Rock, umgelegter Mantel, Falten, Kopf mit Nimbus; n = Neigung zur Mitte, v = hintere Reihe
        q = h / 1.; z = 4.24 + v; P_ = lambda L: [(x + a * q + n * b * q, z + b * q) for a, b in L]
        kr(x + n * .86 * q, z + .86 * q, .125 * q, 'mos', e); M(P_([(-.2, 0), (.2, 0), (.19, .3), (.15, .56), (.09, .74), (-.09, .74), (-.15, .56), (-.19, .3)]), rock, e + .006)
        M(P_([(-.21, .02), (-.02, 0), (.06, .3), (.13, .55), (.08, .75), (-.09, .75), (-.17, .56), (-.2, .3)]), mantel, e + .012); [M(P_([(a, .04), (a + .016, .04), (a * .62 + .012, .6), (a * .62, .6)]), 'ink', e + .017) for a in (-.14, -.07, .08, .14)]
        M(P_([(-.055, .78), (0, .745), (.055, .78), (.06, .87), (.03, .94), (-.03, .94), (-.06, .87)]), 'sof', e + .019); M(P_([(-.062, .86), (-.05, .93), (0, .965), (.05, .93), (.062, .86), (.03, .915), (-.03, .915)]), 'holz', e + .024)
    for i, (x, h, r_, m_) in enumerate(((-1.18, .86, 'gru', 'rosa'), (-.78, 1.02, 'btb', 'plg'), (.78, 1.02, 'rosa', 'gru'), (1.18, .86, 'plg', 'btb'))): person(x, h, r_, m_, -.1 * np.sign(x), .13, .12)
    for i, (x, h, r_, m_) in enumerate(((-1.42, .74, 'pln', 'btb'), (-1., .84, 'plg', 'rot'), (-.6, .92, 'btb', 'pln'), (.6, .92, 'pln', 'rot'), (1., .84, 'gru', 'plg'), (1.42, .74, 'rot', 'pln'))): person(x, h, r_, m_, -.12 * np.sign(x), .165)
    M([(-.4, 4.24), (.4, 4.24), (.38, 5.35), (.3, 5.45), (-.3, 5.45), (-.38, 5.35)], 'mos', .165); kr(0, 5.5, .27, 'gold', .172, 20); kr(0, 5.5, .235, 'rot', .178, 20)      # Thron und Kreuznimbus
    M([(-.3, 4.24), (.3, 4.24), (.33, 4.62), (.27, 5.), (.2, 5.28), (-.2, 5.28), (-.27, 5.), (-.33, 4.62)], 'btb', .186); M([(-.1, 4.24), (.3, 4.24), (.33, 4.62), (.1, 4.82), (.16, 5.25), (-.02, 5.28), (-.08, 4.8), (-.2, 4.6)], 'rot', .193); [M([(a, 4.27), (a + .02, 4.27), (a * .6 + .015, 4.75), (a * .6, 4.75)], 'ink', .2) for a in (-.2, -.1, .1, .2)]
    M([(-.085, 5.36), (0, 5.3), (.085, 5.36), (.095, 5.5), (.05, 5.62), (-.05, 5.62), (-.095, 5.5)], 'sof', .2); M([(-.1, 5.42), (-.105, 5.55), (0, 5.66), (.105, 5.55), (.1, 5.42), (.055, 5.57), (-.055, 5.57)], 'holz', .206); M([(-.06, 5.38), (0, 5.27), (.06, 5.38), (0, 5.41)], 'holz', .206)
    # Seiten, Dach, Abdeckung, Kreuz, Stufen
    for s in (1, -1): B.f([(s * w, -.2, 0), (s * w, y, 0), (s * w, y, zt), (s * w, -.2, zt)], R); B.f([(s * (w + .22), y + .16, zt - .26), (0, y + .16, zg + .1), (0, -.2, zg + .1), (s * (w + .22), -.2, zt - .26)], 'sf'); B.leiste([(s * (w + .22), y, zt - .3), (0, y, zg + .05)], .34, .17, 'sb', (0, 1, 0)); B.kasten(min(s * w, s * (w - .75)), y - .1, 0, .75, .32, 1.15, 'rk'); B.kasten(s * 3.5 - .32, y + .02, 4.1, .64, .35, .16, R, R, R); plastik(B, 'figur', s * 3.5, y + .24, 4.26, 1.15, (0, 1), 'brz')
    for x, z in ((0, .33), (-.29, -.17), (.29, -.17)): c = (x, 9.3 + z); B.leiste([(c[0] + .3 * math.cos(t), y, c[1] + .3 * math.sin(t)) for t in np.linspace(0, 2 * pi, 15)], .11, .08, 'sb', (0, 1, 0)); B.f([(c[0] + .26 * math.cos(t), y + .02, c[1] + .26 * math.sin(t)) for t in np.linspace(0, 2 * pi, 15)[:-1]], 'dark')
    B.kasten(-.09, y - .06, zg, .18, .18, 1.35, R, R, R); B.kasten(-.42, y - .06, zg + .72, .84, .18, .18, R, R, R); [B.dreh(x, y + .03, [(z - .14, .02), (z, .15), (z + .14, .02)], R, 6) for x, z in ((-.45, zg + .81), (.45, zg + .81), (0, zg + 1.4))]
    B.kasten(-2.95, yb - .1, 0, 5.9, 1.55, 1., R, 'rk'); [B.kasten(-3.6 - .1 * i, y - .2, 0, 7.2 + .2 * i, .55 + .34 * i, .84 - .167 * i, 'rk', 'rk') for i in range(5)]
def tuer_(u, z, w, h): return auf(u, z, w, h, 'holz') + [q for i in range(2) for j in range(5) for q in auf(u - w * .24 + i * w * .48, z + .12 + j * h * .19, w * .38, h * .155, 'brz')] + auf(u, z, .05, h, 'dark')
def giebelwand(B, a, zt, zg, z0=0., m=K, unten=(), felder=True, ros=11.2, rw=4.2):       # Giebel mit Rose und gestaffelten Blendnischen, Front bei y = 0
    def T(L):
        c = L / 2; t = [auf(c, 0, L, .8, HS), quoin(L, zt, m=HS)] + [rosef(c, ros, rw, 10)] + list(unten)
        if felder:
            for u, z, w, h in ((c, 14.3, 1.4, 5.5), (c - 1.72, 14.3, 1.35, 3.2), (c + 1.72, 14.3, 1.35, 3.2), (c - 3.3, 14.3, 1.05, 1.2), (c + 3.3, 14.3, 1.05, 1.2)): t += auf(u, z, w + .3, h + .15, HS, 'b') + auf(u, z + .02, w, h, m, 'b')
            t += [fen(c - 1.72, 15.3, .42, 1., 'b', 1, 1, HS, 'hi', .05), fen(c + 1.72, 15.3, .42, 1., 'b', 1, 1, HS, 'hi', .05), auf(c, 17.6, .5, .5, 'dark', 'o')]
        return t
    B.giebel((-a, 0), (a, 0), z0, zt, zg, m, [T])
    for s in (1, -1): B.leiste([(s * (a + .1), 0, zt - .15), (0, 0, zg + .15)], .42, .14, 'dh', (0, 1, 0)); B.f([(s * (a + .25), .2, zt - .2), (0, .2, zg + .3), (0, -.7, zg + .3), (s * (a + .25), -.7, zt - .2)], 'dh'); B.f([(s * (a + .25), -.7, zt - .2), (0, -.7, zg + .3), (0, -.7, zg - .6), (s * (a - .3), -.7, zt - .4)], 'dh'); B.kasten(min(s * (a - .3), s * (a + .3)), -.6, zt - .75, .6, .85, .6, 'dh', 'dh', 'dh')
    B.kasten(-.1, -.15, zg + .2, .2, .2, 1.3, 'dh'); B.kasten(-.45, -.15, zg + .85, .9, .2, .2, 'dh')
def traufe(B, a, b, z, n, m=K):       # Bogenfries unter der Traufe
    a, b, n = np.array(a, float), np.array(b, float), np.array(n, float); L = math.dist(a, b); d = (b - a) / L; B.prisma([tuple(a - n * .2), tuple(b - n * .2), tuple(b + n * .3), tuple(a + n * .3)], z - .3, z, HS, HS, HS); k = max(1, int(L / .95))
    for i in range(k): c = a + d * L * (i + .5) / k + n * .1; B.leiste([(*(c + d * .42 * math.cos(t)), z - .75 + .42 * math.sin(t)) for t in np.linspace(pi, 0, 7)], .12, .1, HS, (*n, 0))
def bau(B):
    turm(B); cy = .7; yn, ys = -6.75, 8.15; zt, zf = 13.7, 22.7
    # ---- Langhaus: Obergaden, Seitenschiffe mit Pultdach, Strebepfeiler ----
    for s, ya, yo in ((1, 10.1, ys), (-1, -8.7, yn)):
        x0, x1 = -12.9, 2.4; o = lambda p, q: (p, q) if s > 0 else (q, p); L = x1 - x0; us = [2., 5.4, 10., 13.3]; us = us if s > 0 else [L - u for u in us][::-1]
        B.wand(*o((x0, yo), (x1, yo)), 7., zt, K, [[t for u in us for t in auf(u, 9.45, 1.75, 3.05, HS, 'b') + fen(u, 9.6, 1.25, 2.75, 'b', 2, 5, 'tm', None, .07)]]); traufe(B, (x0, yo), (x1, yo), zt - .02, (0, s))
        B.wand(*o((x0, ya), (x1, ya)), 0, 7.35, K, [lambda l: [auf(l / 2, 0, l, .8, HS), auf(l / 2, 4.75, l, .16, HS)] + [t for u in us for t in auf(u, 2.1, 2., 2., HS, 'o') + rose(u, 3.1, 1.5, 6, 'dh')] + [t for i in range(16) for t in auf(l * (i + .5) / 16, 5.05, .72, 1.75, HS, 'b') + auf(l * (i + .5) / 16, 5.07, .5, 1.6, K, 'b')]])
        B.f([(x0, ya + s * .35, 7.25), (x1, ya + s * .35, 7.25), (x1, yo - s * .1, 9.2), (x0, yo - s * .1, 9.2)], 'sf'); B.kasten(x0, min(ya, ya + s * .35), 7.1, L, .35, .17, 'blei', 'blei', 'blei'); [B.leiste([(x, ya + s * .35, 7.27), (x, yo, 9.2)], .06, .05, 'blei', (0, s, 2)) for x in np.arange(x0 + .6, x1, .62)]
        x = -5.05; B.prisma([(x - .7, min(ya, ya + s * 1.7)), (x + .7, min(ya, ya + s * 1.7)), (x + .7, max(ya, ya + s * 1.7)), (x - .7, max(ya, ya + s * 1.7))], 0, 5.4, K)
        for k in (-1, 1): B.f([(x + k * .7, ya + s * 1.7, 5.3), (x + k * .7, ya, 5.3), (x + k * .7, yo, 8.9), (x + k * .7, yo, 10.6), (x + k * .7, ya + s * .5, 8.), (x + k * .7, ya + s * .5, 6.9)], K)
        A = [(ya + s * 1.85, 5.3), (ya + s * .55, 6.9), (ya + s * .55, 8.05), (yo - s * .05, 10.7)]
        for (p, a_), (q, b_) in zip(A, A[1:]): B.f([(x - .82, p, a_), (x + .82, p, a_), (x + .82, q, b_), (x - .82, q, b_)], 'dh') if a_ != 6.9 else B.f([(x - .7, p, a_), (x + .7, p, a_), (x + .7, q, b_), (x - .7, q, b_)], K); [B.f([(x + k * .82, p, a_), (x + k * .82, q, b_), (x + k * .82, q, b_ - .22), (x + k * .82, p, a_ - .22)], 'dh') for k in (-1, 1) if a_ != 6.9]; B.f([(x - .82, p, a_), (x + .82, p, a_), (x + .82, p, a_ - .22), (x - .82, p, a_ - .22)], 'dh') if a_ != 6.9 else None
        # Chor
        B.wand(*o((12.2, yo), (18.4, yo)), 0, zt, K, [lambda l: [auf(l / 2, 0, l, .8, HS)] + [t for u in (l * .36, l * .72) for t in auf(u, 8.45, 1.75, 4.05, HS, 'b') + fen(u, 8.6, 1.25, 3.75, 'b', 2, 6, 'tm', None, .07)]]); traufe(B, (12.2, yo), (18.4, yo), zt - .02, (0, s))
    B.sattel(-12.9, 18.1, yn, ys, zt, zf, Z, .5, True)
    # ---- Querhaus ----
    a = 5.05; cx = 7.25; yN, yS = -11.4, 13.
    for y, w in ((yN, pi), (yS, 0.)):
        B.system(cx, y, w); q = -1 if w else 1
        pf = lambda c: auf(c + 2.6 * q, 3.2, 2.5, 3.1, HS, 'b') + [t for e in (-.55, .55) for t in fen(c + 2.6 * q + e, 3.5, .8, 2.2, 'b', 1, 3, 'tm', 'hi', .06)]
        giebelwand(B, a, 13.8, 21.9, unten=[pf(a)])
        # Seiteneingang mit steigendem Treppenlauf
        xe = -q * 2.9 if False else -2.9 * q; B.wand((xe - 1.35, .5), (xe + 1.35, .5), 0, 6.2, K, [auf(1.35, .2, 1.8, 3.1, HS, 'b'), *tuer(1.35, .3, 1.2, 2.55, 'b', 'holz'), auf(1.35, 4.1, .55, .55, 'dark', 'o'), auf(1.35, 0, 2.7, .3, HS)]); [B.f([(xe + k * 1.35, .5, 0), (xe + k * 1.35, -.2, 0), (xe + k * 1.35, -.2, 6.2), (xe + k * 1.35, .5, 6.2)], K) for k in (-1, 1)]; B.kasten(xe - 1.5, -.2, 6.1, 3., .85, .25, 'dh', 'dh', 'dh'); B.kasten(xe - .9, .45, 0, 1.8, .8, .3, 'dh', 'dh')
        B.system()
    for s in (1, -1):
        for x, n in ((cx - a, -1), (cx + a, 1)):
            for y0, y1 in ((yN, yn), (ys, yS)): p, q = ((x, y0), (x, y1)) if n < 0 else ((x, y1), (x, y0)); (B.wand(p, q, 0, 13.8, K, [lambda L: [auf(L / 2, 0, L, .8, HS), quoin(L, 13.6, (1,) if (n < 0) == (y0 > 0) else (0,), HS), auf(L / 2, 9.05, 1.5, 2.95, HS, 'b'), fen(L / 2, 9.2, 1.1, 2.7, 'b', 2, 5, 'tm', None, .07)]]), traufe(B, (x, y0), (x, y1), 13.78, (n, 0))) if s > 0 else None
    B.sattel(cx - a, cx + a, yN + .3, yS - .3, 13.8, 21.4, Z, .45, False)
    # ---- Runde Treppentürmchen ----
    for y in (yN + 1.3, yS - 1.3):
        x = cx + a + .35; B.dreh(x, y, [(0, 1.35), (.8, 1.35), (.9, 1.2), (14.2, 1.2), (14.4, 1.32), (14.9, 1.5), (15.3, 1.52)], K, 14); B.dreh(x, y, [(15.2, 1.55), (15.4, 1.62), (15.55, 1.55)], HS, 14); B.dreh(x, y, [(15.35, 1.85), (15.5, 1.82), (17., 1.1), (20., .06)], 'dq', 14); B.dreh(x, y, [(15.34, 1.85), (15.35, 1.)], 'dark', 14); B.dreh(x, y, [(19.8, .07), (20.3, .14), (20.5, .2), (20.7, .02)], 'dq', 8)
        for i in range(5): t = (-1.2, -.4, .5, -1., .2)[i] * (1 if y > 0 else -1) + (pi / 4 if y > 0 else -pi / 4); z = 3 + i * 2.5; c, s_ = math.cos(t), math.sin(t); u = np.array([-s_, c]); p = np.array([x, y]) + np.array([c, s_]) * 1.22; B.f([(*(p + u * v), z + h) for v, h in ((-.16, 0), (.16, 0), (.16, .85), (0, 1.02), (-.16, .85))], 'wn', 1.2); B.leiste([(*(p + u * v), z + h) for v, h in ((-.2, 0), (-.2, .85), (0, 1.08), (.2, .85), (.2, 0))], .1, .07, HS, (c, s_, 0))
    # ---- Ostgiebel, Sakristeikranz mit zwei Eingängen ----
    B.system(18.4, cy, -pi / 2); c = 7.45; bo = lambda u, zs, w, zl, zr: lin([(c + u - w / 2, zl), (c + u - w / 2, zs - w / 2)] + [(c + u - w / 2 * math.cos(t), zs - w / 2 + w / 2 * math.sin(t)) for t in np.linspace(0, pi, 7)[1:-1]] + [(c + u + w / 2, zs - w / 2), (c + u + w / 2, zr)])
    FR = [bo(0, 22.05, .74, 20.95, 20.95)] + [q for v in (-1, 1) for u, zs, zi, za in ((.8, 21.2, 20.5, 20.1), (1.6, 20.35, 19.6, 19.2), (2.42, 19.4, 18.75, 16.7), (3.95, 17.5, 13.75, 16.3), (4.78, 16.5, 15.8, 15.2), (5.62, 15.45, 14.75, 13.75)) for q in bo(v * u, zs, .76, zi if v > 0 else za, za if v > 0 else zi)]      # gestaffelter Rundbogenfries
    STERN = auf(c, 18.95, 1.12, 1.1, 'rz') + [t for i in range(6) for t in auf(c + .27 * math.cos(pi * i / 3), 19.42 + .27 * math.sin(pi * i / 3), .13, .13, 'dark', 'o')] + auf(c, 19.42, .15, .15, 'dark', 'o')
    giebelwand(B, 7.45, 13.75, 23., felder=False, ros=10.6, rw=5.2, unten=[FR, STERN, auf(c - 4.9, 13.5, 3.6, .2, HS), auf(c + 4.9, 13.5, 3.6, .2, HS), auf(c - 3.4, 7.4, .3, 3.4, HS), auf(c + 3.4, 7.4, .3, 3.4, HS)])
    for v in (-1, 1): B.strebe(v * 7.2, -.75, (v, 0), 1., [(0, 7.4, 1.7), (7.4, 9.1, .85)], K, HS)
    B.wand((-7.5, 2.), (7.5, 2.), 0, 5.1, K, [lambda L: [auf(L / 2, 0, L, .8, HS), auf(L / 2, 4.65, L, .2, HS)] + [t for u in (L / 2 - 1.6, L / 2, L / 2 + 1.6) for t in fen(u, 3.5, .5, .5, 'r', 1, 1, HS, 'hi', .04)] + [t for q in (-3, 0, 3) for t in lin([(L / 2 + q * .95 - 1.25 + i * .25, 4.42 if i % 2 else 4.2) for i in range(11)])]]); B.f([(-7.6, 2.4, 4.95), (7.6, 2.4, 4.95), (7.6, -.1, 6.9), (-7.6, -.1, 6.9)], 'dq'); B.kasten(-7.6, 2., 4.8, 15.2, .42, .16, 'blei', 'blei', 'blei')
    for s in (1, -1):
        c = s * 5.4; e = 1.55; B.giebel((c - e, 2.85), (c + e, 2.85), 0, 4.1, 6.05, K, [auf(e, .2, 1.65, 3.3, HS, 'b'), *tuer(e, .4, 1.15, 2.85, 'b', 'holz')]); [B.f([(c + k * e, 2.85, 0), (c + k * e, 1.9, 0), (c + k * e, 1.9, 4.1), (c + k * e, 2.85, 4.1)], K) for k in (-1, 1)]; [B.f([(c + k * 1.85, 3.05, 3.88), (c, 3.05, 6.2), (c, -.1, 6.2), (c + k * 1.85, -.1, 3.88)], 'dq') for k in (-1, 1)]; [B.leiste([(c + k * 1.8, 2.85, 3.83), (c, 2.85, 6.08)], .28, .2, 'dh', (0, 1, 0)) for k in (-1, 1)]; B.kasten(c - .8, 2.8, 0, 1.6, .9, .36, 'dh', 'dh')
        x0, x1 = sorted((s * 7.5, s * 7.6)); B.f([(s * 7.5, 2., 0), (s * 7.5, -.1, 0), (s * 7.5, -.1, 6.89), (s * 7.5, 2., 5.26)], K); B.f([(s * 7.6, 2.4, 4.95), (s * 7.6, -.1, 6.9), (s * 7.6, -.1, 6.7), (s * 7.6, 2.4, 4.8)], 'dq')
    B.system()
    # Eckbauten zwischen Chor und Querhaus
    for s, yi, ya in ((1, ys, 14.2), (-1, yn, -12.95)):
        q = [(12.1, ya), (19.25, ya), (19.25, yi), (12.1, yi)]; q = q if s > 0 else [(19.25, ya), (12.1, ya), (12.1, yi), (19.25, yi)]
        B.zug(q[:3] if s > 0 else [q[3], q[0], q[1]], 0, 5.2, K, lambda i, L: [auf(L / 2, 0, L, .8, HS), auf(L / 2, 4.75, L, .2, HS)] + [t for u in (L / 2 - 1.3, L / 2 + 1.3) for t in auf(u, 2., 1.75, 2.2, HS, 'b') + [z for e in (-.4, .4) for z in fen(u + e, 2.15, .6, 1.7, 'b', 1, 2, 'tm', None, .05)]], False)
        w_ = [(12.1, yi), (12.1, ya)]; B.wand(*(w_ if s > 0 else w_[::-1]), 0, 5.2, K, [lambda L: [auf(L / 2, 0, L, .8, HS), auf(L / 2, 4.75, L, .2, HS)]])       # Westseite geschlossen
        x0, x1 = 11.8, 19.6; yy = ya + s * .4; D = abs(yy - yi); h = 5.1 + D * .56; B.kasten(12.1, min(ya, yi), 5.05, 7.3, abs(ya - yi), .16, 'blei', 'blei', 'blei')
        B.f([(x0, yy, 5.1), (x1, yy, 5.1), (x1 - D, yi, h), (x0, yi, h)], Z); B.f([(x1, yy, 5.1), (x1, yi - s * .1, 5.1), (x1 - D, yi - s * .1, h), (x1 - D, yi, h)], Z); B.f([(x1 - .1, yi - s * .08, 5.1), (x1 - D, yi - s * .08, h), (x1 - D, yi - s * .08, 5.1)], K); B.leiste([(x1, yy, 5.12), (x1 - D, yi, h + .02)], .3, .1, Z, (1, s, 1.6)); B.kasten(x1 - .2, min(yy, yi), 4.95, .32, D, .17, 'blei', 'blei', 'blei'); B.kasten(x0 + .3, min(yy, yy - s * .3) , 4.95, x1 - x0 - .2, .32, .17, 'blei', 'blei', 'blei'); kern(B, 12.8, 18.45, *sorted((yi - s * .3, ya - s * .8)), .2, 4.85)
    kern(B, -12.4, 17.6, yn + .85, ys - .85, .25, 13.4); kern(B, -12.5, 1.9, -7.9, 9.3, .2, 7.); kern(B, 3., 11.5, yN + .9, yS - .9, .2, 13.5); kern(B, 18.1, 19.6, -4.4, 5.8, .2, 4.7)
