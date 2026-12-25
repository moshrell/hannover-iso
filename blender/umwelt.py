"""Umgebung für die Karte eines Gebäudes (eigenes Netz neben dem Gebäude): Wiese, Wege, Teich aus OSM, Bäume, Laternen. umwelt(name, d) → (Netz, [Lichtpunkte für den Betrachter])"""
import math, random, numpy as np, shapely.geometry as sg, shapely.ops as so
import bau
from bau import Netz, mitte, felder, valid
R = 270.
def flaeche(net, G, z, mat, fein):
    alt = bau.FEIN; bau.FEIN = fein
    for g in (G.geoms if hasattr(G, 'geoms') else [G]):
        if g.geom_type == 'Polygon' and g.area > .3:
            for V, T, _ in felder(g):
                for t in T: net.face([(V[a][0], V[a][1], z) for a in t][::-1], mat, [tuple(V[a]) for a in t])
    bau.FEIN = alt
def baum(net, x, y, r, s=1., n=210, gb=1.):       # Laubkrone aus vielen kleinen Blattbüscheln auf mehreren Ballen, Stamm und Äste
    h = r.uniform(11, 17) * s; b = r.uniform(3.8, 5.6) * s; B = [(x + b * .55 * math.cos(a) * r.uniform(.5, 1), y + b * .55 * math.sin(a) * r.uniform(.5, 1), h * r.uniform(.48, .86), b * r.uniform(.42, .62)) for a in np.linspace(0, 6.28, 8)[:-1] + r.uniform(0, 1)] + [(x, y, h * .8, b * .6)]
    V, F = [], []
    for i in range(n):
        cx, cy, cz, q = B[r.randrange(len(B))]; u, w = r.uniform(-1, 1), r.uniform(0, 6.283); k = math.sqrt(1 - u * u); N = np.array((k * math.cos(w), k * math.sin(w), u)); c = np.array((cx, cy, cz)) + N * q * r.uniform(.72, 1.12) * (1, 1, .85)
        t = np.cross(N, (0, 0, 1.)); t /= (np.linalg.norm(t) or 1); e = np.cross(N, t); a0 = r.uniform(0, 6.28); g = r.uniform(.55, 1.05) * s * gb; j = len(V); V += [tuple(c + (t * math.cos(a) + e * math.sin(a)) * g * r.uniform(.6, 1.25) + N * r.uniform(-.35, .35)) for a in (a0, a0 + 1.5, a0 + 3.1, a0 + 4.6)]; F += [(j, j + 1, j + 2), (j, j + 2, j + 3)]
    for f in F: net.face([V[i] for i in f], 'baum')
    def ast(p, q, r0, r1):
        p, q = np.array(p, float), np.array(q, float); d = q - p; d /= np.linalg.norm(d); a = np.cross(d, (.3, .9, .1)); a /= np.linalg.norm(a); b_ = np.cross(d, a); K = [(math.cos(w), math.sin(w)) for w in np.linspace(0, 6.283, 6)[:-1]]
        for i in range(5): u, w = K[i], K[(i + 1) % 5]; net.face([tuple(p + (a * u[0] + b_ * u[1]) * r0), tuple(p + (a * w[0] + b_ * w[1]) * r0), tuple(q + (a * w[0] + b_ * w[1]) * r1), tuple(q + (a * u[0] + b_ * u[1]) * r1)], 'stamm')
    ast((x, y, -.1), (x, y, h * .5), .3 * s, .2 * s); [ast((x, y, h * .3), B[i][:3], .14 * s, .05) for i in ((0, 2, 4, 6) if gb < 2 else ())]
def strauch(net, x, y, a, b, h, r, n=1500):       # geschnittene Eibe: geschlossener Körper mit rauer Oberfläche
    P = lambda u, w, k: (x + a * k * math.cos(u) * w ** .5 if w > 0 else x, y + b * k * math.sin(u) * w ** .5 if w > 0 else y, 0)
    m, l = 11, 28; K = [[(x + a * math.cos(2 * math.pi * j / l) * math.cos(t) ** .55, y + b * math.sin(2 * math.pi * j / l) * math.cos(t) ** .55, h * math.sin(t) ** .8) for j in range(l)] for t in np.linspace(0.02, math.pi / 2 - .02, m)]
    for i in range(m - 1):
        for j in range(l): net.face([K[i][j], K[i][(j + 1) % l], K[i + 1][(j + 1) % l], K[i + 1][j]], 'baum')
    net.face(K[-1], 'baum')
    for _ in range(n):
        i, j = r.randrange(m - 1), r.randrange(l); u, w = r.random(), r.random(); p = np.array(K[i][j]) * (1 - u) * (1 - w) + np.array(K[i][(j + 1) % l]) * u * (1 - w) + np.array(K[i + 1][(j + 1) % l]) * u * w + np.array(K[i + 1][j]) * (1 - u) * w; N = p - (x, y, h * .4); N /= np.linalg.norm(N); t = np.cross(N, (.1, .2, 1.)); t /= np.linalg.norm(t); e = np.cross(N, t); q = r.uniform(0, 6.28)
        net.face([tuple(p + (t * math.cos(q + k) + e * math.sin(q + k)) * .28 + N * r.uniform(-.06, .2)) for k in (0, 2.1, 4.2)], 'baum')
def laterne(net, x, y, h=4.2):
    for a, b, z0, z1 in ((.09, .09, 0, h), (.17, .17, 0, .6), (.24, .24, h, h + .08), (.3, .3, h + .52, h + .6)):
        Q = [(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)]; [net.face([(*Q[i], z0), (*Q[(i + 1) % 4], z0), (*Q[(i + 1) % 4], z1), (*Q[i], z1)], 'tm') for i in range(4)]; net.face([(*q, z1) for q in Q], 'tm')
    Q = [(x - .19, y - .19), (x + .19, y - .19), (x + .19, y + .19), (x - .19, y + .19)]; [net.face([(*Q[i], h + .08), (*Q[(i + 1) % 4], h + .08), (*Q[(i + 1) % 4], h + .52), (*Q[i], h + .52)], 'lampe') for i in range(4)]
def neuesRathaus(d):
    D = mitte(); cx, cy = d['cx'], d['cy']; net = Netz('umwelt'); r = random.Random(4); K = sg.Point(cx, cy).buffer(R, quad_segs=24); B = lambda x0, y0, x1, y1: sg.box(cx + x0, cy + y0, cx + x1, cy + y1)
    nah = lambda L: [g for g in (valid(np.array(q, float).reshape(-1, 2)) for q in L) if g.intersects(K)]
    teich = so.unary_union(nah(D['wa'])).intersection(K); haus = B(-66.5, -34, 66.5, 34).union(B(-24, 30, 24, 47)); W = {'a': 12, 'b': 9, 'c': 6.5, 'd': 4, 'p': 6, 'f': 2.6}
    def wege(ks): return so.unary_union([sg.LineString(p).buffer(W[k] / 2, quad_segs=4) for k in ks for l in D['rd'].get(k, []) for p in [np.array(l, float).reshape(-1, 2)] if len(p) > 1 and sg.LineString(p).intersects(K)]).intersection(K)
    str_ = wege('abc').difference(teich); weg = wege('dpf').difference(teich).difference(str_).difference(haus.buffer(1)); platz = B(-70, -118, 70, -34).union(haus.buffer(5)).union(B(-24, 46, 24, 90)).difference(teich).difference(str_); weg = weg.difference(platz)
    wiese = K.difference(so.unary_union([teich, str_, weg, platz])); innen = haus.buffer(-2.5); ring = sg.Point(cx, cy).buffer(115)
    for G, z, m in ((wiese, -.06, 'gras'), (weg, -.05, 'kie'), (platz.difference(innen), -.055, 'pave'), (str_, -.045, 'rf')): flaeche(net, G.intersection(ring), z, m, 3.2); flaeche(net, G.difference(ring), z, m, 11.)
    flaeche(net, teich, -1.15, 'wasser', 0.)
    for g in (teich.geoms if hasattr(teich, 'geoms') else [teich]):
        for q in [g.exterior, *g.interiors]: C = list(q.simplify(.4).coords); [net.face([(*a, -1.3), (*b, -1.3), (*b, -.04), (*a, -.04)], 'dh') for a, b in zip(C, C[1:])]
    frei = so.unary_union([teich.buffer(1.5), str_, haus.buffer(9), B(-30, 30, 30, 92)]); T = [t for t in np.array(D['tr'], float).reshape(-1, 2) if K.contains(sg.Point(t)) and not frei.contains(sg.Point(t)) and not (abs(t[0] - cx) < 95 and t[1] - cy > 120)]      # der Blick über den Teich bleibt frei
    for x, y in T: q = math.hypot(x - cx, y - cy); baum(net, x, y, r, 1., 210 if q < 85 else 95 if q < 135 else 40, 1. if q < 85 else 1.4 if q < 135 else 2.1)
    for s in (-1, 1): strauch(net, cx + s * 24.5, cy + 79, 8.6, 6.2, 7.4, r)
    L = [(cx + x, cy + y) for x, y in ((-39, 66), (39, 66), (-66, 74), (66, 74), (-84, -40), (84, -40), (-48, -56), (48, -56), (-20, -62), (20, -62), (-86, 20), (86, 20))]; L = [p for p in L if not teich.buffer(1).contains(sg.Point(p))]; [laterne(net, *p) for p in L]
    G = [(x - cx, y - cy, 4.35, 1., .72, .38, 2.6) for x, y in L] + [(s * 15, 76, .9, 1., .80, .50, 6.5) for s in (-1, 1)] + [(s * 33.8, 34.2, 39.2, 1., .80, .52, 3.6) for s in (-1, 1)]
    return net, G, [(x + .22, y + .22, 4.0) for x, y in L]
def umwelt(name, d, net=None):
    if name == 'neuesRathaus': return neuesRathaus(d)
    import stadtbild; return stadtbild.grund(name, d, net)
def stadtlichter(name, d, weit=5200.):       # Straßenlaternen entlang der echten Straßen (OSM) und einzelne Fenster ringsum: base64 von int16 [x, y, z in dm, Art]; y wie im Betrachter gespiegelt
    import base64
    import stadtbild; ab0, fe0 = (175, 230) if name == 'neuesRathaus' else (stadtbild.KONF[name]['stadt'],) * 2
    D = mitte(); cx, cy = d['cx'], d['cy']; r = random.Random(9); Q = []
    for k, schritt, ab in (('a', 34, 11), ('b', 34, 8), ('c', 38, 6), ('d', 46, 4), ('f', 90, 2)):
        for l in D['rd'].get(k, []):
            p = np.array(l, float).reshape(-1, 2) - (cx, cy)
            if len(p) < 2 or np.hypot(*p.T).min() > (900 if k == 'f' else 1900 if k == 'd' else 2700 if k == 'c' else weit): continue
            L = sg.LineString(p)
            for s in np.arange(r.uniform(0, schritt), L.length, schritt):
                a, b = np.array(L.interpolate(s).coords[0]), np.array(L.interpolate(min(L.length, s + 1)).coords[0]); t = b - a; t /= np.linalg.norm(t) or 1; q = a + np.array((-t[1], t[0])) * ab * (1 if int(s / schritt) % 2 else -1); w = np.hypot(*q)
                if ab0 < w < (900 if k == 'f' else 1900 if k == 'd' else 2700 if k == 'c' else weit): Q.append((q[0], -q[1], 7 if k in 'ab' else 5, 0 if r.random() < .7 else 1))
    for b in D['b']:
        try: p = np.array(b[0] if hasattr(b[0], '__len__') else b, float).reshape(-1, 2)
        except Exception: continue
        w = math.hypot(*(p.mean(0) - (cx, cy)))
        if fe0 < w < 1500 and r.random() < .5: i = r.randrange(len(p)); q = p[i] - (cx, cy); Q.append((q[0], -q[1], r.uniform(3, max(5, float(b[1]) - 2)), 2))
    A = np.array(Q); print('Stadtlichter', len(A), np.bincount(A[:, 3].astype(int))); A[:, 2] *= 10; return base64.b64encode(np.round(A).astype('<i2').tobytes()).decode()
def leuchten(P, n=40):       # Lampen am Gebäude selbst (Kandelaber, Portalleuchten): Mitte je Gruppe von Eckpunkten bekommt einen Lichthof; P im System des Betrachters
    from scipy.cluster.hierarchy import fcluster, linkage
    if len(P) < 3: return []
    P = np.unique(np.round(P, 2), axis=0); P = P[np.linspace(0, len(P) - 1, min(len(P), 6000)).astype(int)]; g = fcluster(linkage(P, 'single'), .45, 'distance'); L = [P[g == i] for i in range(1, g.max() + 1)]; L = [q for q in L if len(q) > 3 and np.ptp(q, 0).max() < 1.6]
    return [[*[round(float(v), 2) for v in (q.min(0) + q.max(0)) / 2], 1., .74, .42, 1.5] for q in L[:n]]
