# Ihme-Zentrum: ein zusammenhängender Komplex. Sockel und Höhen aus dem Höhenmodell (LGLN), Riegel und Türme aus OSM-Gebäudeteilen (ihmezentrum.json), Fassaden nach Fotos (Wikimedia Commons)
from modell import *
import random
BLICK = .75       # Ihmeseite mit dem hellen Laubengang
RAHMEN = (-60., -5., 28., 105.)       # Start: Uferzeile und enercity-Hochhaus, der ganze Komplex ist auf dem Handy zu schmal
def bau(B):
    WS_ = 'ws' if B.karte else 'stamm'; J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ihmezentrum.json'))); rn = random.Random(4); N = B.net
    so_ = [sg.Polygon(p[0], p[1:]) for p in J['sockel']]; hoch = so.unary_union([sg.Polygon(p[0]).buffer(0) for p in J['hoch']]); H0 = 10.8; H1 = 15.
    FL = []
    for id_, a, b, h, P in J['fluegel']:
        if id_ in ('w137530486', 'w512130598', 'w137530497', 'w1553241880', 'w1553241881', 'w1553258763', 'w513159242', 'w513159239'): continue
        z = h[0] if abs(h[0] - b) < 5 else b
        if id_ == 'w137530499': z = 33.6
        FL.append([id_, a, z, sg.polygon.orient(sg.Polygon(P).buffer(0), 1.)])
    gross = [f for f in FL if f[1] < 20 and f[3].area > 90]; klein = [f for f in FL if f not in gross]
    # schmale Schlitze zwischen Sockel, Stufen und Häusern schließen: alles ist ein Komplex
    zu = lambda G, r=2.5: G.buffer(r, join_style=2).buffer(-r, join_style=2)
    teile_ = lambda G: [g for g in (G.geoms if hasattr(G, 'geoms') else [G]) if g.geom_type == 'Polygon' and g.area > .05]
    flach = [sg.Polygon(q[4]).buffer(0) for q in J['fluegel'] if q[0] in ('w137530497', 'w137530486')]; hoch = so.unary_union([hoch, *flach])      # flache Zwischenbauten in Höhe der oberen Sockelebene
    W = so.unary_union([f[3] for f in gross]); so_ = teile_(zu(so.unary_union([*so_, *[f[3].buffer(.05, join_style=2) for f in gross]])).simplify(.45))
    nah = so.unary_union([f[3] for f in gross if f[3].distance(hoch) < 2.]); hoch = so.unary_union([hoch, zu(so.unary_union([hoch, nah])).difference(nah)]).buffer(.05, join_style=2).buffer(-.05, join_style=2)
    S0 = so.unary_union(so_); hoch = zu(hoch.union(hoch.buffer(1.2, join_style=2).intersection(S0.difference(S0.buffer(-1.2, join_style=2)))), .1).intersection(S0); hoch = hoch.buffer(-1., join_style=2).buffer(1., join_style=2).intersection(S0)      # Stufe reicht bis an die Außenkante, sonst bleibt am Rand ein offener Streifen
    def aus(a, b, d): u = (b - a) / np.linalg.norm(b - a); return u, np.array([u[1], -u[0]])          # Kante eines gegen den Uhrzeigersinn (math.) laufenden Rings: außen = rechts
    fl = lambda P, m, lit=0., uv=None: N.face([B.T(p) for p in P], m, uv, lit)
    licht_ = lambda q=.62: 0. if rn.random() < q else rn.choice((.5, 1., 1., 1.6))       # Nachtfotos: rund ein Drittel der Fenster hell
    def scheibe(a, u, n, x, w, z, h, m='wn', d=.04, an=None):
        N.zz = (N.zz * 7.31 + .618) % 1; p, q = a + u * x + n * d, a + u * (x + w) + n * d; l = an if an is not None else licht_()
        fl([(*p, z), (*q, z), (*q, z + h), (*p, z + h)], m, l if m == 'wn' else 0., [(0, 0), (1, 0), (1, 1), (0, 1)])
    def riegel(a, u, n, x, w, z, h, t, m):          # vorstehendes Band: Front, Ober- und Unterseite, Enden
        k = max(1, round(w / 5)); X = [x + w * i / k for i in range(k + 1)]; P = lambda e, o, zz: (*(a + u * e + n * o), zz)
        for e, f in zip(X, X[1:]): fl([P(e, t, z), P(f, t, z), P(f, t, z + h), P(e, t, z + h)], m); fl([P(e, 0, z + h), P(e, t, z + h), P(f, t, z + h), P(f, 0, z + h)], m); fl([P(e, 0, z), P(f, 0, z), P(f, t, z), P(e, t, z)], m)
        for e in (x, x + w): fl([P(e, 0, z), P(e, t, z), P(e, t, z + h), P(e, 0, z + h)], m)
    def balkon(a, b, z0, z1, akz, oben=False):
        a, b = np.array(a), np.array(b); L = math.dist(a, b); u, n = aus(a, b, 0); wandf(a, b, z0, z1, oben); G = 2.82; m = max(1, int((z1 - z0 - .4) / G)); g = (z1 - z0) / m; k = max(1, round(L / 3.7)); w = L / k
        for j in range(m):
            z = z0 + j * g; dunkel = j >= m - 2 and oben; riegel(a, u, n, .15, L - .3, z - .12, 1.12 if not dunkel else .95, 1.25 if not dunkel else .7, 'be' if not dunkel else 'sf')
            for i in range(k):
                x = i * w; q = rn.random(); fenster(a, u, n, x + .3, w - .6 - (.75 if q < .5 else 0), z + 1.02, g - 1.3, akz[0] if dunkel else WS_ if (i * 7 + j) % 5 else akz[0], .04, 1)
                if q < .5: scheibe(a, u, n, x + w - .95, .7, z + 1.05, g - 1.35, akz[int(q * 2 * len(akz)) % len(akz)], .06)
        for i in range(0, k + 1, 2):
            x = min(max(i * w, .12), L - .12); p = a + u * x; P = lambda s, o, zz: (*(p + u * s * .12 + n * o), zz); mt = 'sf' if (i // 2) % 3 == 1 else 'be'
            for y0, y1 in [(z0 + (z1 - z0) * t / 5, z0 + (z1 - z0) * (t + 1) / 5) for t in range(5)]:
                fl([P(-1, 1.4, y0), P(1, 1.4, y0), P(1, 1.4, y1), P(-1, 1.4, y1)], mt); fl([P(1, 0, y0), P(1, 1.4, y0), P(1, 1.4, y1), P(1, 0, y1)], mt); fl([P(-1, 1.4, y0), P(-1, 0, y0), P(-1, 0, y1), P(-1, 1.4, y1)], mt)
            fl([P(-1, 0, z1), P(-1, 1.4, z1), P(1, 1.4, z1), P(1, 0, z1)], mt)
    def fenster(a, u, n, x, w, z, h, rahmen, d=.04, teile=2):      # Rahmen als Fläche, davor die Scheiben: nichts schwebt, keine Fuge dahinter
        d += .07; scheibe(a, u, n, x, w, z, h, rahmen, d); e = (w - .09 * (teile + 1)) / teile; an = licht_(); [scheibe(a, u, n, x + .09 + (e + .09) * i, e, z + .09, h - .18, 'wn', d + .07, an) for i in range(teile)]
    def wandf(a, b, z0, z1, oben):       # Wandfläche, die beiden obersten Geschosse mit Schiefer
        zs = z1 - 5.9 if oben and z1 - z0 > 9 else z1; B.f([(*a, z0), (*b, z0), (*b, zs), (*a, zs)], 'be')
        if zs < z1: B.f([(*a, zs), (*b, zs), (*b, z1), (*a, z1)], 'sf')
        return zs
    def tafel(a, b, z0, z1, str_, oben=False):         # Plattenwand mit Lochfenstern und farbigem Streifen über einer Fensterachse
        a, b = np.array(a), np.array(b); L = math.dist(a, b); u, n = aus(a, b, 0); zs = wandf(a, b, z0, z1, oben); G = 2.82; m = max(1, int((z1 - z0) / G)); g = (z1 - z0) / m; k = int(L / 3.4); P = lambda x, z, o: (*(a + u * x + n * o), z)
        if k:
            i0 = int(k * (.28 if L > 12 else .5)); q = (i0 + .5) * L / k; r = min(1.1, L / 2 - .05); Y = np.linspace(z0, z1, 9)
            for y0, y1 in zip(Y, Y[1:]): fl([P(q - r, y0, .06), P(q + r, y0, .06), P(q + r, y1, .06), P(q - r, y1, .06)], str_); [fl([P(q + s * r, y0, 0), P(q + s * r, y0, .06), P(q + s * r, y1, .06), P(q + s * r, y1, 0)], str_) for s in (-1, 1)]
            fl([P(q - r, z1, 0), P(q + r, z1, 0), P(q + r, z1, .06), P(q - r, z1, .06)], str_)
        for j in range(m):
            for i in range(k):
                x = (i + .5) * L / k; z = z0 + j * g + .92; d = .1 if i == i0 else .04; fenster(a, u, n, x - .75, 1.5, z, 1.35, 'rot' if str_ != 'sf' else 'gelb' if i == i0 else WS_, d); x0, x1, y = x - .85, x + .85, z - .1
                fl([P(x0, z, 0), P(x0, z, .22), P(x1, z, .22), P(x1, z, 0)], 'be'); fl([P(x0, y, 0), P(x1, y, 0), P(x1, z, .22), P(x0, z, .22)], 'be'); [fl([P(e, y, 0), P(e, z, .22), P(e, z, 0)], 'be') for e in (x0, x1)]      # Sohlbank als Keil
            if j and L > 3 and z0 + j * g < zs: fl([P(0, z0 + j * g - .02, .035), P(L, z0 + j * g - .02, .035), P(L, z0 + j * g + .02, .035), P(0, z0 + j * g + .02, .035)], 'dark')
    def baender(a, b, z0, z1, G=3.55, akz=None, t=.24, hb=1.75, dunkel=.8):      # glatte Brüstungsbänder und Fensterbänder dazwischen, keine Balkone: Büroreihe an der Blumenauer Straße, Ihmeplatz 1
        a, b = np.array(a), np.array(b); L = math.dist(a, b); u, n = aus(a, b, 0); B.f([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], 'dark'); m = max(1, round((z1 - z0) / G)); g = (z1 - z0) / m; k = max(1, round(L / 1.45)); w = L / k; e = t - .02
        for j in range(m):
            z = z0 + j * g; riegel(a, u, n, -e, L + 2 * e, z - (.25 if j else 0), hb + (0 if j else -.25), t, 'be'); zf, hf = z + hb - .25, g - hb; q_ = max(1, round(L / 5.2))
            for i in range(q_): scheibe(a, u, n, L * i / q_, L / q_, zf - .1, hf + .2, 'dark', .045)
            an = 0.
            for i in range(k):
                if i % 3 == 0: an = licht_(dunkel)
                f = akz and (i + j // 2) % 5 in (2, 4); scheibe(a, u, n, i * w + .06, w - .12, zf + .05, hf - .1, akz if f else 'wn', .1, None if f else an)
        riegel(a, u, n, -e, L + 2 * e, z1 - .3, .9, t, 'be')
    def buero(a, b, z0, z1):                         # enercity-Hochhaus: umlaufende Brüstungsbänder, dazwischen Fensterband mit Pfosten (liegen hinter den Bändern)
        a, b = np.array(a), np.array(b); L = math.dist(a, b); u, n = aus(a, b, 0); B.f([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], 'dark'); G = 3.55; m = int((z1 - z0) / G); g = (z1 - z0) / m; k = max(1, round(L / 1.9)); w = L / k
        for j in range(m):
            z = z0 + j * g; an = rn.random() < .22
            for i in range(k): scheibe(a, u, n, i * w + .06, w - .12, z + 1.4, g - 1.35, 'wn', .05, (licht_(.45) if an else 1. if rn.random() < .07 else 0.))
        for i in range(k + 1):
            r = .22 if i % 3 == 0 or i == k else .06; o = .34 if r > .1 else .16; p = a + u * min(max(i * w, r), L - r); P = lambda s, q, zz: (*(p + u * s * r + n * q), zz)
            for y0, y1 in zip(np.linspace(z0, z1, 11), np.linspace(z0, z1, 11)[1:]): fl([P(-1, o, y0), P(1, o, y0), P(1, o, y1), P(-1, o, y1)], 'kc' if r > .1 else 'zugd'); [fl([P(s, 0, y0), P(s, o, y0), P(s, o, y1), P(s, 0, y1)], 'kc' if r > .1 else 'zugd') for s in (-1, 1)]
    def band(G, z, h, t, m, frei=None):              # umlaufendes Band um einen Grundriss: an den Ecken geschlossen (Gehrung), nirgends offen
        R = G.buffer(t, join_style=2, mitre_limit=2.5).difference(G); R = R.difference(frei) if frei is not None else R; rand = G.boundary
        for g in teile_(R):
            for V, T, _ in tri(g.segmentize(5.5)):
                for zz, um in ((z + h, 0), (z, 1)): [fl([(*V[i], zz) for i in (q[::-1] if um else q)], m, 0., [tuple(V[i]) for i in q]) for q in T]
            for r in [sg.polygon.orient(g, 1.).exterior, *g.interiors]:
                C = np.array(r.coords)
                for a, b in zip(C, C[1:]):
                    L = math.dist(a, b)
                    if L < .02 or rand.distance(sg.Point((a + b) / 2)) < .02: continue
                    k = max(1, round(L / 5.5)); X = [a + (b - a) * i / k for i in range(k + 1)]; [fl([(*p, z), (*q, z), (*q, z + h), (*p, z + h)], m) for p, q in zip(X, X[1:])]
    def sockelwand(a, b, z1, aussen=True):
        a, b = np.array(a), np.array(b); L = math.dist(a, b)
        if L < .02: return
        schiefer = z1 > 13; u, n = aus(a, b, 0); B.f([(*a, 0), (*b, 0), (*b, 4. if schiefer else z1), (*a, 4. if schiefer else z1)], 'be')
        if schiefer: B.f([(*a, 4.), (*b, 4.), (*b, z1), (*a, z1)], 'sf')
        if L < 2: return
        k = max(1, round(L / 5.2)); w = L / k; fluss = aussen and not schiefer and n @ np.array([.5, -.866]) > .3
        if fluss:                        # Ihmeseite nach Nachtfotos: helles Fensterband der Tiefgarage, darüber der offene Laubengang mit Stützen, oben gelbbraune Tafeln
            for i in range(k):
                x = i * w; scheibe(a, u, n, x + .15, w - .3, 1.15, 1.75, 'zugd', .045); [scheibe(a, u, n, x + .22 + (w - .44) * j / 3, (w - .44) / 3 - .07, 1.22, 1.61, 'glk', .1) for j in range(3)]
                tür = rn.random(); tür < .7 and scheibe(a, u, n, x + .8, w - 1.6, 4.95, 2.2, 'kbr' if tür < .25 else 'zugd' if tür < .5 else 'rot', .05)
                p = a + u * (x + .3) + n * .9; E = [p + u * x_ * .22 + n * y_ * .22 for x_, y_ in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; [fl([(*c, 4.8), (*d, 4.8), (*d, 7.5), (*c, 7.5)], 'be') for c, d in zip(E, E[1:] + E[:1])]
            q_ = max(1, round(L / 1.3))
            for i in range(q_): f = rn.random(); scheibe(a, u, n, i * L / q_ + .04, L / q_ - .08, 8.6, z1 - .4 - 8.6, 'gelb' if f < .42 else 'kbr' if f < .72 else 'wn', .06)
            return
        for i in range(k): laden = rn.random(); fenster(a, u, n, i * w + .6, w - 1.2, .25, 3.1, 'zugd' if laden < .6 else 'rot' if laden < .8 else 'gelb', .04, 3) if laden < .75 else scheibe(a, u, n, i * w + .6, w - 1.2, .25, 3.1, 'zugd', .04)
        for i in range(k + 1):            # Betonstützen der Arkade
            if i and (L < 3.5 or i == k): break      # die Stütze am Ende gehört zur nächsten Kante
            p = a + u * (min(max(i * w, .5), L - .5) if L >= 3.5 else L / 2); q = p + n * .85; r = .3; E = [q + u * x * r + n * y * r for x, y in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
            if frei_(sg.Point(q), .5): [fl([(*c, 0), (*d, 0), (*d, 3.8), (*c, 3.8)], 'be') for c, d in zip(E, E[1:] + E[:1])]
        if schiefer:                      # Sockel der Hochhäuser: Schiefer mit rotvioletten Fensterreihen
            for z in (5.3, 8.5, 11.7): [fenster(a, u, n, L * (i + .5) / int(L / 3.1) - 1.05, 2.1, z, 1.45, 'rosa' if rn.random() < .7 else 'rot', .05, 3) for i in range(int(L / 3.1))]
            return
        E = [(3.7, 1.2), (7.4, 1.15), (z1 - .35, 1.25)]
        for (z_, h), (zo, _) in zip(E, E[1:]):
            hh = zo - z_ - h
            for i in range(int(L / 2.6)): x = i * L / max(1, int(L / 2.6)); scheibe(a, u, n, x + .1, 1.75, z_ + h + .05, hh - .1); scheibe(a, u, n, x + 1.9, .6, z_ + h + .05, hh - .1, 'gelb' if rn.random() < .8 else 'rot', .05)
    # ---- Sockel ----
    alle = so.unary_union(so_); frei_ = lambda p, r: alle.distance(p) > r
    for S in so_:
        S = sg.polygon.orient(S, 1.); hs = hoch.buffer(.01)
        for nr, r in enumerate([S.exterior, *S.interiors]):
            q = np.array(r.coords)
            for a, b in zip(q, q[1:]):       # Kante an den Höhenstufen teilen
                if math.dist(a, b) < .02: continue
                Z = sg.LineString([a, b]); I_ = Z.buffer(.03, cap_style=2).intersection(hoch.boundary); s_ = sorted({0., Z.length, *[round(Z.project(sg.Point(c)), 2) for g in (I_.geoms if hasattr(I_, 'geoms') else [I_]) for c in (g.coords if not g.is_empty else [])]})
                s_ = [d for d in sorted({*s_, *np.arange(.5, Z.length - .3, .5)})]; ob = lambda d0, d1: hs.contains(sg.Point(np.array(Z.interpolate((d0 + d1) / 2).coords[0]) - aus(a, b, 0)[1] * .2)); St = []
                for d0, d1 in zip(s_, s_[1:]):       # gleiche Höhe zusammenfassen
                    o = ob(d0, d1) if d1 - d0 > .02 else St[-1][2] if St else False
                    if St and St[-1][2] == o: St[-1][1] = d1
                    else: St.append([d0, d1, o])
                for d0, d1, o in St: sockelwand(np.array(Z.interpolate(d0).coords[0]), np.array(Z.interpolate(d1).coords[0]), H1 if o else H0, nr == 0)
        kante = hoch.buffer(1.6, join_style=2); band(S, 3.7, 1.2, 1.5, 'be'); band(S, 7.4, 1.15, 1.1, 'be', kante); band(S, H0 - .35, 1.25, .8, 'be')      # Brüstung läuft durch: am Schiefer liegt sie zwischen zwei Fensterreihen
        frei = S.difference(W.buffer(-.1)); p = [(frei.difference(hoch), H0), (frei.intersection(hoch), H1)]
        lang = sg.Polygon([(-94, 0), (104, 52), (96, 84), (60, 76), (-60, 42), (-98, 22)]).intersection(sg.Polygon([(x * .966 - y * .259, x * .259 + y * .966) for x, y in ((-74, -200), (300, -200), (300, 200), (-74, 200))]))
        for G, z in p:
            for T_, m in ((G.intersection(lang), 'be'), (G.difference(lang), 'rf')):
                for V, T, _ in felder(T_):
                    for t in T: fl([(V[i][0], V[i][1], z) for i in t], m, 0., [tuple(V[i]) for i in t])
        for g in teile_(hoch.intersection(S)):         # Stufe zwischen den beiden Sockelebenen
            g = sg.polygon.orient(g, 1.); band(g, H1 - .2, 1.05, .35, 'be', W)
            for r in [g.exterior, *g.interiors]:
                q = np.array(r.coords)
                for a, b in zip(q, q[1:]):
                    L = math.dist(a, b)
                    if L < .02: continue
                    u, n = aus(a, b, 0); m = sg.Point((a + b) / 2 + n * .2)
                    if W.contains(m) and W.contains(sg.Point(a + u * .1 * L + n * .4)) and W.contains(sg.Point(b - u * .1 * L + n * .4)) or not S.contains(m): continue
                    B.f([(*a, H0 - .1), (*b, H0 - .1), (*b, H1), (*a, H1)], 'sf'); [fenster(a, u, n, i * 2.8 + .5, 1.8, H0 + .9, 1.9, 'rosa', .04) for i in range(int(L / 2.8)) if not W.contains(sg.Point(a + u * (i * 2.8 + 1.4) + n * .3))]
    for i in range(9): c = np.array([-82, 12.]) + np.array([.966, .259]) * (12 + i * 20.5) + np.array([-.259, .966]) * 7; [B.prisma([tuple(c + np.array([.966, .259]) * x + np.array([-.259, .966]) * y) for x, y in ((-1.6, -1.6), (1.6, -1.6), (1.6, 1.6), (-1.6, 1.6))], H0, H0 + .9, 'be', 'glb')]
    # ---- Riegel und Türme ----
    U = []; FL_ = 'hex:b9b1c9'      # Flieder der Tafeln an der Spinnereistraße 1
    REIHE = {f[0] for f in gross if f[0][-4:] in ('0491', '2068', '6271', '1225', '1226', '1227', '1228')}; PLATZ1 = {f[0] for f in gross if f[0][-4:] in ('9721', '9722', '9723')}
    for id_, a0, z1, P in gross:
        q = np.array(P.exterior.coords); office = id_ == 'w502385859'; turm = z1 > 41; c = P.centroid; akz = ['gelb', 'rot'] if c.x > -120 else ['rot', 'gelb'] if c.y > -108 else [FL_, 'rot', 'gelb']; st = 'rot' if id_ in PLATZ1 or c.x > 60 or -122 < c.x < -80 and c.y < -30 else FL_ if c.x < -110 and c.y < -108 else 'gelb' if c.x < -140 else 'sf'; schiefer = z1 < 47 or id_[-4:] in ('8814', '5896', '1144')
        for a, b in zip(q, q[1:]):
            L = math.dist(a, b)
            if L < .4: continue
            u, n = aus(a, b, 0); Z = []
            for t in np.linspace(.06, .94, 9): m = sg.Point(a + (b - a) * t + n * .7); Z.append(max([H1 if hoch.contains(m) else H0 if alle.contains(m) else 0.] + [f[2] for f in gross if f[0] != id_ and f[3].contains(m)]))
            z0 = min(Z); innen = all(alle.contains(sg.Point(a + (b - a) * t + n * .3)) for t in (0., .25, .5, .75, 1.)); z0 = z0 if innen else H0 - .2 if alle.contains(sg.Point((a + b) / 2 - n * .3)) else 0.
            if z0 > H0: B.f([(*a, H0 - .3), (*b, H0 - .3), (*b, min(z0, z1)), (*a, min(z0, z1))], 'dark')       # hinter Anbauten geschlossen, sonst sieht man in den Turm
            if z1 - z0 < 1.5: continue
            if office: buero(a, b, z0, z1)
            elif id_ in REIHE: baender(a, b, z0, z1)
            elif id_ in PLATZ1 and L > 9: baender(a, b, z0, z1, 2.82, 'rot', .16, 1.45, .66)
            elif L > 10.5 and not (turm and L < 15): balkon(a, b, z0, z1, akz, schiefer)
            elif id_ == 'w137530499' and L < 5.6: B.f([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], 'be')      # helle Treppentürme der Uferzeile (Nachtfoto)
            else: tafel(a, b, z0, z1, st, schiefer)
        if office: G_ = 3.55; m_ = int((z1 - H0) / G_); [band(P, H0 + j * (z1 - H0) / m_, 1.4, .42, 'kc') for j in range(m_)]; band(P, z1 - .1, .75, .42, 'kc')
        for V, T, _ in felder(P):
            for t in T: fl([(V[i][0], V[i][1], z1) for i in t], 'rf', 0., [tuple(V[i]) for i in t])
        ring = [(*p, z1) for p in q[:-1]]; B.leiste([(p[0], p[1], z1 + .45) for p in ring], .35, .15, 'be', zu=True); [B.f([(*a, z1), (*b, z1), (*b, z1 + .6), (*a, z1 + .6)], 'be') for a, b in zip(q, q[1:]) if math.dist(a, b) > .4]
        x0, y0, x1, y1 = P.bounds
        for _ in range(int(P.area / 70)):
            x, y = rn.uniform(x0, x1), rn.uniform(y0, y1)
            if P.buffer(-2.6).contains(sg.Point(x, y)): w = rn.uniform(.8, 2.6); B.kasten(x - w / 2, y - .8, z1, w, 1.6, rn.uniform(.5, 1.6), rn.choice(('be', 'blei')))
    for g in teile_(zu(W, 1.1).difference(W)):         # Schlitze unter zwei Metern zwischen zwei Häusern ausfüllen
        an_ = sorted(f[2] for f in gross if f[3].distance(g) < .05)
        if g.area > .3 and len(an_) > 1: B.prisma(list(g.buffer(.04, join_style=2).simplify(.02).exterior.coords)[:-1], H0 - .3, an_[0] - .05, 'be', 'rf')
    for id_, a0, z1, P in klein:
        zu = max([f[2] for f in gross if f[3].contains(P.centroid)] + [H0]);
        if z1 - zu < .8: continue
        if id_[-4:] in ('2064', '2065', '2066', '2067', '1882', '1883', '1884'):       # Treppentürme der Straßenreihe: helles Wellblech und Schiefer, stehen vor dem Sockel bis auf den Gehweg
            n = np.array([-.259, .966]); c = np.array(P.centroid.coords[0]); d = next(e for e in np.arange(1., 30., .25) if not alle.contains(sg.Point(c + n * e))) + 1.75 - (.12 if id_[-4] == '1' else 0.); Q = so.unary_union([P, *[__import__('shapely.affinity', fromlist=['x']).translate(P, *(n * e)) for e in np.linspace(0, max(.1, d - 3.), 8)]]).convex_hull; Q = sg.polygon.orient(Q.simplify(.05), 1.); q = list(Q.exterior.coords)[:-1]; m = 'sf' if id_[-4] == '1' else 'be'; B.prisma(q, 0, z1, m, 'rf')
            if m == 'be':
                for a, b in zip(q, q[1:] + q[:1]):
                    a, b = np.array(a), np.array(b); L = math.dist(a, b); u, o = aus(a, b, 0)
                    if L > .8: [riegel(a, u, o, x, .13, 0, z1 - .07, .07, 'be') for x in np.arange(.2, L - .2, .42)]
            continue
        B.prisma(list(P.exterior.coords)[:-1], zu, z1, {'0496': 'be', '5895': 'be', '4645': 'hex:9a7434', '4646': 'hex:9a7434', '0600': 'rot', '5844': 'be', '0602': 'be', '0603': 'be', '9723': 'rot'}.get(id_[-4:], 'sf' if z1 < 60 or z1 > 80 else 'be'), 'kbr' if z1 > 80 else 'rf')
        if z1 > 80:                       # Schriftzug auf dem dunklen Dachaufbau des enercity-Hochhauses: weiß zur Stadt, rot zur Ihme (Nachtfoto)
            q = np.array(sg.polygon.orient(P, 1.).exterior.coords); K = sorted(zip(q, q[1:]), key=lambda e: -math.dist(*e))[:4]
            for a, b in K:
                u, n = aus(a, b, 0)
                if math.dist(a, b) > 11: B.schrift((*((a + b) / 2), z1 - 3.1), n, 1.45, 'enercity', 'dbr' if n @ np.array([.5, -.866]) > 0 else 'ltr', 1., 'sans', .12)
    import schmal; schmal.umfaerben(B, {'be': 'stamm', 'kc': 'stamm', 'sf': 'baum'})
