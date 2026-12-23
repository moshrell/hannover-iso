# Ihme-Zentrum: ein zusammenhängender Komplex. Sockel und Höhen aus dem Höhenmodell (LGLN), Riegel und Türme aus OSM-Gebäudeteilen (ihmezentrum.json), Fassaden nach Fotos (Wikimedia Commons)
from modell import *
import random
BLICK = -1.15
def bau(B):
    J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ihmezentrum.json'))); rn = random.Random(4); N = B.net
    so_ = [sg.Polygon(p[0], p[1:]) for p in J['sockel']]; hoch = so.unary_union([sg.Polygon(p[0]).buffer(0) for p in J['hoch']]); H0 = 10.8; H1 = 15.
    FL = []
    for id_, a, b, h, P in J['fluegel']:
        if id_ in ('w137530486', 'w512130598', 'w137530497', 'w1553241880', 'w1553241881', 'w1553258763', 'w513159242', 'w513159239'): continue
        z = h[0] if abs(h[0] - b) < 5 else b
        if id_ == 'w137530499': z = 33.6
        FL.append([id_, a, z, sg.polygon.orient(sg.Polygon(P).buffer(0), 1.)])
    gross = [f for f in FL if f[1] < 20 and f[3].area > 90]; klein = [f for f in FL if f not in gross]
    def aus(a, b, d): u = (b - a) / np.linalg.norm(b - a); return u, np.array([u[1], -u[0]])          # Kante eines gegen den Uhrzeigersinn (math.) laufenden Rings: außen = rechts
    fl = lambda P, m, lit=0., uv=None: N.face([B.T(p) for p in P], m, uv, lit)
    def scheibe(a, u, n, x, w, z, h, m='wn', d=.04, an=None):
        N.zz = (N.zz * 7.31 + .618) % 1; p, q = a + u * x + n * d, a + u * (x + w) + n * d; l = an if an is not None else (0. if rn.random() < .42 else rn.choice((.5, 1., 1., 1.6)))
        fl([(*p, z), (*q, z), (*q, z + h), (*p, z + h)], m, l if m == 'wn' else 0., [(0, 0), (1, 0), (1, 1), (0, 1)])
    def riegel(a, u, n, x, w, z, h, t, m):          # vorstehendes Band: Front, Ober- und Unterseite, Enden
        k = max(1, round(w / 5)); X = [x + w * i / k for i in range(k + 1)]; P = lambda e, o, zz: (*(a + u * e + n * o), zz)
        for e, f in zip(X, X[1:]): fl([P(e, t, z), P(f, t, z), P(f, t, z + h), P(e, t, z + h)], m); fl([P(e, 0, z + h), P(e, t, z + h), P(f, t, z + h), P(f, 0, z + h)], m); fl([P(e, 0, z), P(f, 0, z), P(f, t, z), P(e, t, z)], m)
        for e in (x, x + w): fl([P(e, 0, z), P(e, t, z), P(e, t, z + h), P(e, 0, z + h)], m)
    def balkon(a, b, z0, z1, akz):
        a, b = np.array(a), np.array(b); L = math.dist(a, b); u, n = aus(a, b, 0); B.f([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], 'be'); G = 2.82; m = max(1, int((z1 - z0 - .4) / G)); g = (z1 - z0) / m; k = max(1, round(L / 3.7)); w = L / k
        for j in range(m):
            z = z0 + j * g; dunkel = j >= m - 2 and m > 6; riegel(a, u, n, .15, L - .3, z - .12, 1.12 if not dunkel else .95, 1.25 if not dunkel else .7, 'be' if not dunkel else 'sf')
            for i in range(k):
                x = i * w; q = rn.random(); scheibe(a, u, n, x + .3, w - .6 - (.75 if q < .5 else 0), z + 1.05, g - 1.35)
                if q < .5: scheibe(a, u, n, x + w - .95, .7, z + 1.05, g - 1.35, akz[int(q * 2 * len(akz)) % len(akz)], .06)
        for i in range(0, k + 1, 2):
            x = min(max(i * w, .12), L - .12); p = a + u * x; P = lambda s, o, zz: (*(p + u * s * .12 + n * o), zz); mt = 'sf' if (i // 2) % 3 == 1 else 'be'
            for y0, y1 in [(z0 + (z1 - z0) * t / 5, z0 + (z1 - z0) * (t + 1) / 5) for t in range(5)]:
                fl([P(-1, 1.4, y0), P(1, 1.4, y0), P(1, 1.4, y1), P(-1, 1.4, y1)], mt); fl([P(1, 0, y0), P(1, 1.4, y0), P(1, 1.4, y1), P(1, 0, y1)], mt); fl([P(-1, 1.4, y0), P(-1, 0, y0), P(-1, 0, y1), P(-1, 1.4, y1)], mt)
    def tafel(a, b, z0, z1, str_, dicht=1.):         # Plattenwand mit Lochfenstern und farbigem Streifen
        a, b = np.array(a), np.array(b); L = math.dist(a, b); u, n = aus(a, b, 0); B.f([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], 'be'); G = 2.82; m = max(1, int((z1 - z0) / G)); g = (z1 - z0) / m; k = int(L / 3.4)
        if L > 5: q = L * (.28 if L > 12 else .5); P = lambda x, z: (*(a + u * x + n * .07), z); [fl([P(q - 1.1, y0), P(q + 1.1, y0), P(q + 1.1, y1), P(q - 1.1, y1)], str_) for y0, y1 in zip(np.linspace(z0, z1, 9), np.linspace(z0, z1, 9)[1:])]
        for j in range(m):
            for i in range(k):
                x = (i + .5) * L / k; riegel(a, u, n, x - .85, 1.7, z0 + j * g + .82, .1, .16, 'be'); scheibe(a, u, n, x - .75, 1.5, z0 + j * g + .92, 1.35, 'wn', .1); [scheibe(a, u, n, x + s - .05, .1, z0 + j * g + .92, 1.35, 'rot' if str_ != 'sf' else 'dark', .13) for s in (-.75, 0, .75)]
            if j and L > 3: N.face([B.T((*(a + n * .015 + u * 0), z0 + j * g - .03)), B.T((*(b + n * .015), z0 + j * g - .03)), B.T((*(b + n * .015), z0 + j * g + .03)), B.T((*(a + n * .015), z0 + j * g + .03))], 'dark')
    def buero(a, b, z0, z1):                         # enercity-Hochhaus: durchgehende Fensterbänder, Stützenraster
        a, b = np.array(a), np.array(b); L = math.dist(a, b); u, n = aus(a, b, 0); B.f([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], 'be'); G = 3.55; m = int((z1 - z0) / G); g = (z1 - z0) / m; k = max(1, round(L / 1.9)); w = L / k
        for j in range(m):
            z = z0 + j * g; an = rn.random() < .75; riegel(a, u, n, 0, L, z, 1.15, .42, 'be')
            for i in range(k): scheibe(a, u, n, i * w + .1, w - .2, z + 1.2, g - 1.25, 'wn', .05, None if an else (1. if rn.random() < .12 else 0.))
        for i in range(k + 1):
            if i % 2 and i < k: continue
            p = a + u * min(max(i * w, .15), L - .15); P = lambda s, o, zz: (*(p + u * s * .16 + n * o), zz)
            for y0, y1 in zip(np.linspace(z0, z1, 13), np.linspace(z0, z1, 13)[1:]): fl([P(-1, .62, y0), P(1, .62, y0), P(1, .62, y1), P(-1, .62, y1)], 'be'); [fl([P(s, 0, y0), P(s, .62, y0), P(s, .62, y1), P(s, 0, y1)], 'be') for s in (-1, 1)]
    def sockelwand(a, b, z1):
        a, b = np.array(a), np.array(b); L = math.dist(a, b)
        if L < .5: return
        u, n = aus(a, b, 0); B.f([(*a, 0), (*b, 0), (*b, z1), (*a, z1)], 'be')
        if L < 2: return
        z = .0; k = max(1, round(L / 5.2)); w = L / k
        for i in range(k): scheibe(a, u, n, i * w + .5, w - 1., .3, 3., 'wn' if rn.random() < .45 else 'dark', .03, rn.choice((0, .6, 1.2)))
        for i in range(k + 1): p = a + u * min(max(i * w, .3), L - .3); q = p + n * .9; r = .3; [fl([(*(q + u * s * r - n * r), 0), (*(q + u * s * r + n * r), 0), (*(q + u * s * r + n * r), 3.7), (*(q + u * s * r - n * r), 3.7)], 'be') for s in (-1, 1)]; fl([(*(q - u * r + n * r), 0), (*(q + u * r + n * r), 0), (*(q + u * r + n * r), 3.7), (*(q - u * r + n * r), 3.7)], 'be')
        E = [(3.7, 1.2, 1.5)] + ([(7.4, 1.15, 1.1)] if z1 > 9 else []) + ([(z1 - 3.9, 1.1, 1.)] if z1 > 13 else []) + [(z1 - .35, 1.25, .8)]
        for zz, h, t in E: riegel(a, u, n, 0, L, zz, h, t, 'be')
        for (z_, h, _), (zo, _, _) in zip(E, E[1:]):
            hh = zo - z_ - h
            if hh > .8:
                for i in range(int(L / 2.6)): x = i * L / max(1, int(L / 2.6)); scheibe(a, u, n, x + .1, 1.75, z_ + h + .05, hh - .1); scheibe(a, u, n, x + 1.9, .6, z_ + h + .05, hh - .1, 'gelb' if rn.random() < .8 else 'rot', .05)
    # ---- Sockel ----
    for S in so_:
        S = sg.polygon.orient(S, 1.)
        for r in [S.exterior, *S.interiors]:
            q = np.array(r.coords)
            for a, b in zip(q, q[1:]): m = (a + b) / 2; L = math.dist(a, b); u, n = aus(a, b, 0) if L > .01 else (0, 0); sockelwand(a, b, H1 if L > .01 and hoch.contains(sg.Point(m - n * 1.5)) else H0)
        W = so.unary_union([f[3] for f in gross]); frei = S.difference(W.buffer(-.1)); p = [(frei.difference(hoch), H0), (frei.intersection(hoch), H1)]
        lang = sg.Polygon([(-94, 0), (104, 52), (96, 84), (60, 76), (-60, 42), (-98, 22)])
        for G, z in p:
            for T_, m in ((G.intersection(lang), 'be'), (G.difference(lang), 'rf')):
                for V, T, _ in felder(T_):
                    for t in T: fl([(V[i][0], V[i][1], z) for i in t], m, 0., [tuple(V[i]) for i in t])
        for g in (hoch.intersection(S).geoms if hasattr(hoch.intersection(S), 'geoms') else [hoch.intersection(S)]):         # Stufe zwischen den beiden Sockelebenen
            q = np.array(sg.polygon.orient(g, 1.).exterior.coords)
            for a, b in zip(q, q[1:]):
                L = math.dist(a, b)
                if L < .3: continue
                u, n = aus(a, b, 0); m = (a + b) / 2 + n * .8; B.f([(*a, H0 - .1), (*b, H0 - .1), (*b, H1), (*a, H1)], 'be')
                if S.contains(sg.Point(m)) and not W.contains(sg.Point(m)):
                    B.f([(*a, H0), (*b, H0), (*b, H1), (*a, H1)], 'be'); riegel(a, u, n, 0, L, H1 - .2, 1.1, .35, 'be'); [scheibe(a, u, n, i * 2.8 + .5, 1.8, H0 + .9, 1.9) for i in range(int(L / 2.8))]
    for i in range(9): c = np.array([-82, 12.]) + np.array([.966, .259]) * (12 + i * 20.5) + np.array([-.259, .966]) * 7; [B.prisma([tuple(c + np.array([.966, .259]) * x + np.array([-.259, .966]) * y) for x, y in ((-1.6, -1.6), (1.6, -1.6), (1.6, 1.6), (-1.6, 1.6))], H0, H0 + .9, 'be', 'glb')]
    # ---- Riegel und Türme ----
    U = []
    for id_, a0, z1, P in gross:
        q = np.array(P.exterior.coords); office = id_ == 'w502385859'; turm = z1 > 41; c = P.centroid; akz = ['gelb', 'rot'] if c.x > -120 else ['blau', 'rosa']; st = 'blau' if c.x < -140 else 'rot' if c.x > 100 else 'sf'
        for a, b in zip(q, q[1:]):
            L = math.dist(a, b)
            if L < .4: continue
            u, n = aus(a, b, 0); m = (a + b) / 2 + n * .7; nb = [f[2] for f in gross if f[0] != id_ and f[3].contains(sg.Point(m))]; z0 = max([H1 if hoch.contains(sg.Point(m)) else H0 if any(s.contains(sg.Point(m)) for s in so_) else 0.] + nb); z0 = z0 if z0 > 1 or z1 > 60 else H0 - .2
            zb = H0 - .3 if any(s.distance(sg.Point(m)) < 1.5 for s in so_) else 0.
            if z0 > zb + .4: B.f([(*a, zb), (*b, zb), (*b, min(z0, z1)), (*a, min(z0, z1))], 'be')       # hinter Anbauten geschlossen, sonst sieht man in den Turm
            if z1 - z0 < 1.5: continue
            if office: buero(a, b, z0, z1)
            elif L > 10.5 and not (turm and L < 15): balkon(a, b, z0, z1, akz)
            else: tafel(a, b, z0, z1, st)
        for V, T, _ in felder(P):
            for t in T: fl([(V[i][0], V[i][1], z1) for i in t], 'rf', 0., [tuple(V[i]) for i in t])
        ring = [(*p, z1) for p in q[:-1]]; B.leiste([(p[0], p[1], z1 + .45) for p in ring], .35, .15, 'be', zu=True); [B.f([(*a, z1), (*b, z1), (*b, z1 + .6), (*a, z1 + .6)], 'be') for a, b in zip(q, q[1:]) if math.dist(a, b) > .4]
        x0, y0, x1, y1 = P.bounds
        for _ in range(int(P.area / 70)):
            x, y = rn.uniform(x0, x1), rn.uniform(y0, y1)
            if P.buffer(-2.6).contains(sg.Point(x, y)): w = rn.uniform(.8, 2.6); B.kasten(x - w / 2, y - .8, z1, w, 1.6, rn.uniform(.5, 1.6), rn.choice(('be', 'blei')))
    for id_, a0, z1, P in klein:
        zu = max([f[2] for f in gross if f[3].contains(P.centroid)] + [H0]);
        if z1 - zu > .8: B.prisma(list(P.exterior.coords)[:-1], zu, z1 + (0 if z1 > 80 else 0), 'sf' if z1 < 60 else 'be', 'rf')
