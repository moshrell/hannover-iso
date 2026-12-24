"""Stadt ringsum für die Karte eines Gebäudes: echte Nachbarhäuser, Straßen, Plätze, Parks und Bäume aus OSM. Jedes Haus und jeder Baum ist ein eigener Abschnitt des Netzes (net.teile), damit der Betrachter ausblenden kann, was vor dem Gebäude steht."""
import math, random, json, os, numpy as np, shapely, shapely.geometry as sg, shapely.ops as so
import bau, umwelt as U
from bau import Netz, mitte, valid, tri, SOLID
for n, c in {'hwa': (.42, .37, .30), 'hwb': (.36, .33, .29), 'hwc': (.45, .40, .31), 'hwz': (.26, .115, .075), 'hdz': (.21, .080, .050), 'hdf': (.085, .088, .092), 'hrm': (.34, .32, .29)}.items(): SOLID.setdefault(n, (c, .8, .12, 0, 0, 0))
SOLID.setdefault('nass', SOLID['pave'])
SCHICHT = {'hwa': (6, 3.2), 'hwb': (6, 3.2), 'hwc': (1, 3.), 'hwz': (3, 3.), 'hdz': (8, 2.6), 'hdf': (13, 3.), 'nass': (11, 2.)}
KONF = {       # nah: Häuser mit Fenstern, weit: Häuserkörper; boden: Grundfläche; weg: Bereiche im Gebäudesystem ohne OSM-Bäume/Häuser; platz: Kreis um das Gebäude, der gepflastert ist
    'marktkirche': dict(nah=150, weit=620, boden='nass'), 'altesRathaus': dict(nah=150, weit=620, boden='nass'), 'opernhaus': dict(nah=190, weit=640, boden='nass'),
    'hauptbahnhof': dict(nah=210, weit=640, boden='nass', weg=[(-121, -111, 90, -14)]), 'herrenhausen': dict(nah=190, weit=520, boden='gras', weg=[(-104, -84, 104, 218)])}
def lokal(d):
    c, s, cx, cy = math.cos(d['phi']), math.sin(d['phi']), d['cx'], d['cy']; return lambda x, y, z=None: (cx + x * c - y * s, cy + x * s + y * c) + (() if z is None else (z,))
def fussabdruck(net, z=2.):       # Umriss des Gebäudes aus seinen Flächen über z
    V = np.array(net.v); G = []
    for f in net.f:
        p = V[list(f)]
        if p[:, 2].max() < z or len(p) < 3: continue
        g = sg.MultiPoint(p[:, :2]).convex_hull
        if g.area > .3: G.append(g)
    return so.unary_union(G).buffer(.3)
def haus(net, b, r, nah, rad, dk):       # ein OSM-Haus; nah: mit Fenstern und Läden
    p = np.array(b[0], float).reshape(-1, 2); a = np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]); P = p if a > 0 else p[::-1]; k = len(P); h = float(b[1]); rf = b[3] if len(b) > 3 and b[3] else None; he = float(rf[1]) if rf else h
    q = r.random(); wa = 'hwz' if b[2] == 'b' or q < .22 else ('hwa', 'hwb', 'hwc')[int(q * 97) % 3]; st = 3.3; ng = max(1, int((he - .6) // st)); laden = nah and r.random() < .6 and he > 7
    for i in range(k):
        A, B = P[i], P[(i + 1) % k]; L = math.dist(A, B)
        if L < .05: continue
        u = (B - A) / L; n = np.array([u[1], -u[0]]); fx = max(1, round(L / (4. if nah else 40))); fz = max(1, round(he / (3.6 if nah else 40)))
        for i_ in range(fx):
            for j in range(fz): x0, x1, z0, z1 = L * i_ / fx, L * (i_ + 1) / fx, he * j / fz, he * (j + 1) / fz; net.face([(*(A + u * x0), z0), (*(A + u * x1), z0), (*(A + u * x1), z1), (*(A + u * x0), z1)], wa, None, 0. if nah or he < 4 or L < 3 else 1.)
        if not nah or L < 2.6 or he < 4: continue
        m = int((L - .8) // 2.9); o = (L - m * 2.9) / 2; Q = lambda x, z, e: (*(A + u * x + n * e), z)
        def platte(x0, x1, z0, z1, e, mt, li=0.): net.face([Q(x0, z0, e), Q(x1, z0, e), Q(x1, z1, e), Q(x0, z1, e)], mt, [(0, 0), (1, 0), (1, 1), (0, 1)], li)
        for g in range(ng):
            z = g * st
            if g == 0 and laden:
                for v in range(max(1, m // 2)): w = (L - .8) / max(1, m // 2); x = .4 + w * v; net.zz = r.random(); platte(x + .25, x + w - .25, .35, 2.95, .05, 'wn', 1.5 if r.random() < .75 else .15)
                continue
            for v in range(m):
                x = o + 2.9 * v + .8; net.zz = r.random(); li = (1.1 if r.random() < .5 else .6) if r.random() < .2 else 0.
                if rad < 95: platte(x - .16, x + 1.46, z + .74, z + 2.72, .03, 'hrm')
                platte(x, x + 1.3, z + .9, z + 2.6, .06, 'wn', li)
        if rad < 95:
            for z, e, t in ((3.15, .12, .22), (he - .35, .3, .35)): net.face([Q(0, z, e), Q(L, z, e), Q(L, z + t, e), Q(0, z + t, e)], 'hrm'); net.face([Q(0, z, 0), Q(L, z, 0), Q(L, z, e), Q(0, z, e)], 'hrm'); net.face([Q(0, z + t, 0), Q(L, z + t, 0), Q(L, z + t, e), Q(0, z + t, e)], 'hrm')
    if not rf:
        for v, T, _ in tri(valid(P)):
            for t in T: net.face([(v[a_][0], v[a_][1], h) for a_ in t], 'hdf')
        if nah and abs(a) > 320 and r.random() < .7:
            for _ in range(r.randrange(1, 4)):
                c = P.mean(0) + (r.uniform(-9, 9), r.uniform(-9, 9))
                if valid(P).contains(sg.Point(c).buffer(3)): bau.kiste(net, c[0] - 1.5, c[1] - 1.2, h, r.uniform(1.4, 4), r.uniform(1.4, 3), r.uniform(.8, 2.2), 'hdf')
    else:
        kd, he, rh, cx, cy, th, w, dd = rf; co, si = math.cos(th), math.sin(th); pt = lambda u, v, z: (cx + u * co - v * si, cy + u * si + v * co, z); ov = .35; a_, c = w / 2 + (ov if kd == 2 else 0), dd / 2 + ov; rr = max(0, w / 2 - dd / 2) if kd == 2 else w / 2; g = [pt(-a_, -c, he - .1), pt(a_, -c, he - .1), pt(a_, c, he - .1), pt(-a_, c, he - .1)]; r0, r1 = pt(-rr, 0, he + rh), pt(rr, 0, he + rh)
        net.face([g[0], g[1], r1, r0], 'hdz'); net.face([g[2], g[3], r0, r1], 'hdz'); gm = 'hdz' if kd == 2 else wa; net.face([g[1], g[2], r1], gm); net.face([g[3], g[0], r0], gm)
    return P
def bahn(net, d, W, fuss, kreis, r):       # Gleise des Hauptbahnhofs auf ihrem Damm (4,6 m über dem Platz), Bahnsteige mit Dächern und Licht; Lage der Dächer aus OSM
    H0 = 4.6; G = json.load(open(os.path.join(bau.ROOT, 'data/gleise.json'))); L = []
    for _, voll, l in G:
        p = np.array(l, float).reshape(-1, 2)
        if voll and len(p) > 1 and sg.LineString(p).intersects(kreis): L.append(sg.LineString(p).intersection(kreis))
    steig = [(-101, 6.3), (-74, 7.8), (-48, 6.2), (-27.5, 5.)]; X0, X1 = -119, 80; rechteck = lambda a, b, c, e: sg.Polygon([W(a, b), W(c, b), W(c, e), W(a, e)])
    damm = so.unary_union([l.buffer(3.2, quad_segs=3) for l in L] + [rechteck(X0, -109, X1, -20)]).buffer(4, quad_segs=2).buffer(-4, quad_segs=2).difference(fuss.buffer(3.)).intersection(kreis); damm = sg.MultiPolygon([g for g in (damm.geoms if hasattr(damm, 'geoms') else [damm]) if g.area > 400]); st = so.unary_union([rechteck(X0, y - b, X1, y + b) for y, b in steig]); nah = sg.Point(d['cx'], d['cy']).buffer(170)
    for g in damm.geoms:
        for q in [g.exterior, *g.interiors]:
            C = list(q.simplify(.5).coords)
            for a, b in zip(C, C[1:]):
                m = max(1, round(math.dist(a, b) / 8)) if nah.contains(sg.Point(a)) else 1; Q = np.linspace(a, b, m + 1)
                for u, v in zip(Q, Q[1:]): net.face([(*u, 0), (*v, 0), (*v, H0), (*u, H0)], 'dh'); net.face([(*u, H0), (*v, H0), (*v, H0 + .5), (*u, H0 + .5)], 'dh')
    bett = damm.difference(st); U.flaeche(net, bett.intersection(nah), H0, 'kie', 4.); U.flaeche(net, bett.difference(nah), H0, 'kie', 20.)
    for l in L:
        for g in (l.geoms if hasattr(l, 'geoms') else [l]):
            g = g.difference(st)
            for h in (g.geoms if hasattr(g, 'geoms') else [g]):
                if h.geom_type != 'LineString' or h.length < 4: continue
                for o in (-.75, .75):
                    k = h.offset_curve(o)
                    if k.geom_type == 'LineString' and len(k.coords) > 1: P = np.array(k.coords); [net.face([(*(a - n), H0 + .2), (*(b - n), H0 + .2), (*(b + n), H0 + .2), (*(a + n), H0 + .2)], 'schiene') for a, b in zip(P, P[1:]) if math.dist(a, b) > .05 for t in [(b - a) / math.dist(a, b)] for n in [np.array([-t[1], t[0]]) * .07]]
    lat = []; f = lambda P, m: net.face([W(*p) for p in P], m); K4 = lambda a, b, c, e, z: [(a, b, z), (c, b, z), (c, e, z), (a, e, z)]
    for y, b in steig:
        n = 40; X = np.linspace(X0, X1, n + 1); z = H0 + .76; zd = z + 3.9
        for u, v in zip(X, X[1:]):
            [f(K4(u, p0, v, p1, z), 'pave') for q in [np.linspace(y - b, y + b, 5)] for p0, p1 in zip(q, q[1:])]; f(K4(u, y - b - .4, v, y, zd), 'hdf'); f(K4(u, y, v, y + b + .4, zd), 'hdf'); f(K4(u, y - b - .4, v, y + b + .4, zd - .35), 'hrm')
            for s in (-1, 1): e = y + s * b; f([(u, e, H0), (v, e, H0), (v, e, z), (u, e, z)], 'dh'); f([(u, e + s * -.5, z + .01), (v, e + s * -.5, z + .01), (v, e + s * -.7, z + .01), (u, e + s * -.7, z + .01)], 'hrm'); e = y + s * (b + .4); f([(u, e, zd - .35), (v, e, zd - .35), (v, e, zd), (u, e, zd)], 'hdf')
            m = (u + v) / 2; [f(K4(m - 1.6, y + s * b * .5 - .12, m + 1.6, y + s * b * .5 + .12, zd - .37), 'lampe') for s in (-1, 1)]
        for x in X[::2][:-1] + 1.2:
            for i in range(4): p, q = [(-.16, -.16), (.16, -.16), (.16, .16), (-.16, .16)][i], [(-.16, -.16), (.16, -.16), (.16, .16), (-.16, .16)][(i + 1) % 4]; f([(x + p[0], y + p[1], z), (x + q[0], y + q[1], z), (x + q[0], y + q[1], zd - .35), (x + p[0], y + p[1], zd - .35)], 'tm')
        lat += [(*W(x, y, zd - .9), 1) for x in np.linspace(X0 + 8, X1 - 8, 12)]
    for y, u, n, rot in ((-87.5, -110, 7, 1), (-37.6, -70, 5, 0), (-61, -20, 3, 1)):       # wartende Züge
        for w in range(n):
            a, b = u + w * 26, u + w * 26 + 25.3; m = 'zug1' if rot else 'zug2'; net.zz = .3
            for s in (-1, 1): e = y + s * 1.45; f([(a, e, H0 + .5), (b, e, H0 + .5), (b, e, H0 + 2.05), (a, e, H0 + 2.05)], m); f([(a, e, H0 + 2.95), (b, e, H0 + 2.95), (b, e, H0 + 3.9), (a, e, H0 + 3.9)], m); net.face([W(*p) for p in ((a, e, H0 + 2.05), (b, e, H0 + 2.05), (b, e, H0 + 2.95), (a, e, H0 + 2.95))], 'wn', [(0, 0), (1, 0), (1, 1), (0, 1)], 1.3)
            for x in (a, b): f([(x, y - 1.45, H0 + .5), (x, y + 1.45, H0 + .5), (x, y + 1.45, H0 + 3.9), (x, y - 1.45, H0 + 3.9)], m)
            f(K4(a, y - 1.45, b, y + 1.45, H0 + 3.9), 'zugd')
    return damm, lat
def stadt(name, d, eigen):
    K = KONF[name]; D = mitte(); cx, cy = d['cx'], d['cy']; net = Netz('umwelt'); net.teile = []; r = random.Random(4); W = lokal(d); R, RN = K['weit'], K['nah']; kreis = sg.Point(cx, cy).buffer(R, quad_segs=32); nah = sg.Point(cx, cy).buffer(115)
    fuss = fussabdruck(eigen); frei = [sg.Polygon([W(a, b), W(c, b), W(c, e), W(a, e)]) for a, b, c, e in K.get('weg', [])]; sperr = so.unary_union([fuss] + frei); shapely.prepare(sperr)
    try: WEG = set(json.load(open(os.path.join(bau.ROOT, 'blender/box.json')))['weg'])
    except FileNotFoundError: WEG = set()
    H = []
    for i, b in enumerate(D['b']):
        if i in WEG: continue
        p = np.array(b[0], float).reshape(-1, 2); m = p.mean(0) - (cx, cy); w = math.hypot(*m)
        if w > R * .96: continue
        g = valid(p)
        if g.is_empty or g.area < 6 or (g.intersects(sperr) and g.intersection(sperr).area > .25 * g.area): continue
        H.append((i, b, g, w))
    hz = so.unary_union([h[2] for h in H]); fl = lambda L: so.unary_union([g for g in (valid(np.array(q, float).reshape(-1, 2)) for q in L) if g.intersects(kreis)] or [sg.Polygon()]).intersection(kreis)
    B = {'a': 13, 'b': 9, 'c': 6.5, 'd': 3.4, 'p': 6, 'f': 2.2}
    def wege(ks): return so.unary_union([sg.LineString(p).buffer(B[k] / 2, quad_segs=3) for k in ks for l in D['rd'].get(k, []) for p in [np.array(l, float).reshape(-1, 2)] if len(p) > 1 and sg.LineString(p).intersects(kreis)] or [sg.Polygon()]).intersection(kreis)
    wasser = fl([q for q in D['wa'] if len(q) > 5 and valid(np.array(q, float).reshape(-1, 2)).area > 500]); strasse = wege('abc').difference(wasser); park = fl(D['pk']).difference(strasse).difference(wasser); land = K['boden'] == 'gras'; weg = wege('dpf').difference(strasse).difference(wasser)
    if land: rest = kreis.difference(so.unary_union([wasser, strasse, weg])); L = [(rest, -.06, 'gras'), (weg, -.05, 'kie')]
    else: gr = park.difference(weg).difference(fuss.buffer(4)); L = [(gr, -.06, 'gras'), (kreis.difference(so.unary_union([wasser, strasse, gr])), -.05, 'nass')]
    innen = fuss.buffer(-3); L += [(strasse, -.045, 'rf')]
    for G, z, m in L: G = G.difference(innen); U.flaeche(net, G.intersection(nah), z, m, 3.4); U.flaeche(net, G.difference(nah), z, m, 14. if RN > 0 else 30.)
    if not wasser.is_empty: U.flaeche(net, wasser, -.9, 'wasser', 0.)
    steiglicht = []
    f0_b = len(net.f)
    if name == 'hauptbahnhof': damm, steiglicht = bahn(net, d, W, fuss, kreis, r); net.eckig = (f0_b, len(net.f)); sperr = so.unary_union([sperr, damm]); H = [h for h in H if h[2].intersection(damm).area < .3 * h[2].area]; hz = so.unary_union([h[2] for h in H])
    # Straßenlaternen: nah als Mast mit Licht, weiter weg macht sie der Betrachter
    lat = []; glanz = []; tabu = so.unary_union([hz.buffer(.6), sperr.buffer(3.)]); shapely.prepare(tabu)
    for k, ab in (('a', 7.4), ('b', 5.4), ('c', 4.2), ('p', 3.6), ('d', 2.6)):
        for l in D['rd'].get(k, []):
            p = np.array(l, float).reshape(-1, 2)
            if len(p) < 2 or np.hypot(*(p - (cx, cy)).T).min() > 260: continue
            S = sg.LineString(p)
            for j, s in enumerate(np.arange(r.uniform(4, 20), S.length, 27.)):
                a, b = np.array(S.interpolate(s).coords[0]), np.array(S.interpolate(min(S.length, s + 1)).coords[0]); t = b - a; t /= np.linalg.norm(t) or 1; q = a + np.array((-t[1], t[0])) * ab * (1 if j % 2 else -1)
                if math.hypot(*(q - (cx, cy))) < 135 and not tabu.contains(sg.Point(q)) and not strasse.contains(sg.Point(q)) and all(math.dist(q, v) > 15 for v in lat): lat.append(tuple(q))
    for q in lat: U.laterne(net, *q, 4.6)
    glanz = [(x - cx, y - cy, 4.95, 1., .66, .32, 1.7) for x, y in sorted(lat, key=lambda q: math.dist(q, (cx, cy)))[:48]]
    # Häuser und Bäume als einzelne Abschnitte, nach Richtung sortiert (dann sind ausgeblendete Stücke meist zusammenhängend)
    tabu2 = so.unary_union([hz, strasse, wasser, sperr.buffer(3.5)]); shapely.prepare(tabu2); T = [('b', t, math.hypot(t[0] - cx, t[1] - cy)) for t in np.array(D['tr'], float).reshape(-1, 2) if math.hypot(t[0] - cx, t[1] - cy) < R * .8 and not tabu2.contains(sg.Point(t))]
    if len(T) > 700: T = sorted(T, key=lambda t: t[2] + r.uniform(0, 260))[:700]
    S = [(math.atan2(h[2].centroid.y - cy, h[2].centroid.x - cx), 'h', h) for h in H] + [(math.atan2(t[1][1] - cy, t[1][0] - cx), 'b', t) for t in T]; S.sort(key=lambda s: (s[0], s[1]))
    for _, art, x in S:
        f0 = len(net.f)
        if art == 'h': i, b, g, w = x; q = haus(net, b, random.Random(i * 7919 + 3), w < RN, w, d); c = g.centroid; net.teile.append((f0, len(net.f), c.x - cx, -(c.y - cy), float(b[1]) if len(b) < 4 or not b[3] else float(b[3][1] + b[3][2]), max(math.dist((c.x, c.y), p) for p in q)))
        else: _, t, w = x; U.baum(net, *t, r, .82, 170 if w < 70 else 80 if w < 130 else 30, 1. if w < 70 else 1.5 if w < 130 else 2.4); net.teile.append((f0, len(net.f), t[0] - cx, -(t[1] - cy), 13., 4.8))
    print('Stadt', name, 'Häuser', len(H), 'Bäume', len(T), 'Laternen', len(lat), 'Flächen', len(net.f), flush=True); return net, glanz, [(x + .24, y + .24, 4.4) for x, y in lat] + steiglicht
