# Pferdeturm in Kleefeld (Warte der Hannoverschen Landwehr, 1387; Fachwerkgeschoss mit Spitzhelm 1892): Umriss OSM w33177524, 4,2 × 4,2 m
# Seiten: +x = Südsüdost, zur Straße Am Pferdeturm (Commons: 2021-06-10 Pferdeturm (Hannover).JPG, links im Bild) · −y = Nordost (dasselbe Foto rechts; Hannover-Pferdeturm 1.jpg frontal)
# −x = Nordwest mit niedriger Tür, hohem Stichbogenfenster und Tafel (Hannover-Pferdeturm 3.jpg rechts, Seite aus der Bildfolge erschlossen) · +y (Südwest) ohne Foto: wie die Nordostseite. Höhen aus den Fotos über die bekannte Breite 4,2 m geschätzt
from modell import *
from modell import _bo
BLICK = 5.6
HO, HD, FS, ZI, GR = 'hex:8b7f70', 'hex:4b4239', 'rst', 'bk', 'hex:1d2b22'
R, RF = 2.1, 2.24                  # Halbmesser Schaft, Fachwerk
Z1, Z2, Z3, ZS = 3.45, 9.0, 11.95, 17.3
def seite(k):                      # Ansicht k: örtliche Punkte aus (u nach rechts, n nach außen, z)
    a = k * pi / 2; N = np.array([round(math.cos(a)), round(math.sin(a)), 0.]); U = np.array([N[1], -N[0], 0.]); return N, U, lambda u, n, z: tuple(U * u + N * n + np.array([0, 0, z]))
def relf(B, P, N, U, n, G, d, mat, innen=0.):      # Relief: Vieleck G in der Ebene n, Stärke d, mit Kanten
    G = G.buffer(0)
    for g in (G.geoms if hasattr(G, 'geoms') else [G]):
        B.platte(P(0, n + d, 0), U, (0, 0, 1), g, mat, 0., N)
        for R_ in [g.exterior, *g.interiors]:
            C = list(R_.coords)
            for p, q in zip(C, C[1:]): B.f([P(p[0], n - innen, p[1]), P(q[0], n - innen, q[1]), P(q[0], n + d, q[1]), P(p[0], n + d, p[1])], mat)
rect = lambda u, z, w, h: sg.box(u - w / 2, z, u + w / 2, z + h)
def quad(B, r, z0, z1, mat): B.kasten(-r, -r, z0, 2 * r, 2 * r, z1 - z0, mat, unten=mat)
def bau(B):
    rn = np.random.default_rng(5)
    for k in range(4):
        N, U, P = seite(k); a, b = P(-R, R, 0)[:2], P(R, R, 0)[:2]
        # Sockel: Bruchstein in unregelmäßigen Brocken, zur Straße (k = 0) mit vielen hellen Quadern; −x mit Tür und Schlitz
        B.wand(a, b, -.1, Z1, FS); tb = [rect(.55, -.1, .98, 1.92), rect(.42, 2.3, .2, .75), rect(1.32, 2.55, .42, .58)] if k == 2 else []; Q = []
        if k == 0:
            z = .1
            while z < Z1 - .3:
                h = .3 + .12 * rn.random(); u = -1.55 + .3 * rn.random()
                while u < 1.4:
                    w = .4 + .4 * rn.random()
                    if rn.random() < .5: Q.append(sg.box(u, z, min(u + w, 1.55), min(z + h, Z1 - .06)))
                    u += w
                z += h
        K = [(u + rn.uniform(-.13, .13), z + rn.uniform(-.07, .07)) for i, z in enumerate(np.arange(-.2, Z1 + .4, .27)) for u in np.arange(-2.5 + .2 * (i % 2), 2.6, .43)]
        weg = so.unary_union([q.buffer(.015) for q in Q] + [q.buffer(.05) for q in tb] + [sg.Point(9, 9).buffer(.1)])
        for g in so.voronoi_diagram(sg.MultiPoint(K)).geoms:
            g = g.intersection(sg.box(-R + .03, .0, R - .03, Z1 - .02)).difference(weg).buffer(-.03).buffer(.012, join_style=2)
            for g in (g.geoms if hasattr(g, 'geoms') else [g]): g.area > .015 and relf(B, P, N, U, R, g.simplify(.02), .03 + .02 * rn.random(), ('sb', 'dh', FS, 'st', 'dh', FS)[rn.integers(6)])
        for g in Q: relf(B, P, N, U, R, g.buffer(-.015, join_style=2), .045, 'st')
        # Ziegelschaft: Blendnische mit Stichbogenfenster, Schlitze
        if k == 2: ni = sg.Polygon([(.1 + x, 6.0 + y) for x, y in _bo(.62, 1.95, 's')])
        else: ni = rect(0, 7.02, .74, 1.34)
        sl = [rect(.05, 4.45, .16, .55), rect(-.66, 8.3, .13, .42), rect(.62, 8.3, .13, .42)]; G = sg.box(-R, Z1, R, Z2 + .1)
        for h in [ni, *sl]: G = G.difference(h)
        B.platte(P(0, R, 0), U, (0, 0, 1), G, ZI, 0., N); of = sg.Polygon([(x, 7.04 + y) for x, y in _bo(.44, .92, 's')])
        def leib(h, t0, t1):
            C = list(h.exterior.coords)
            for p, q in zip(C, C[1:]): B.f([P(p[0], R - t0, p[1]), P(q[0], R - t0, q[1]), P(q[0], R - t1, q[1]), P(p[0], R - t1, p[1])], ZI)
        for h in sl: leib(h, 0, .3); B.platte(P(0, R - .3, 0), U, (0, 0, 1), h, 'dark', 0., N)
        if k == 2: leib(ni, 0, .32); B.platte(P(0, R - .32, 0), U, (0, 0, 1), ni, 'glb', 0., N)
        else: leib(ni, 0, .13); B.platte(P(0, R - .13, 0), U, (0, 0, 1), ni.difference(of), ZI, 0., N); leib(of, .13, .32); B.platte(P(0, R - .32, 0), U, (0, 0, 1), of, 'glb', 0., N); relf(B, P, N, U, R, rect(0, 6.93, .9, .08), .045, ZI)
        if k == 2:      # niedrige Tür mit Sandsteingewände, Schlitz, Hinweistafel
            relf(B, P, N, U, R, rect(.55, .02, 1.0, 1.86).difference(rect(.55, -.1, .68, 1.76)), .06, 'st'); relf(B, P, N, U, R, rect(.55, .02, .66, 1.73), .015, 'holz'); [relf(B, P, N, U, R + .015, rect(.55 + d_, .06, .015, 1.65), .008, 'dark') for d_ in (-.16, 0, .16)]
            relf(B, P, N, U, R, rect(.42, 2.32, .18, .7), .012, 'dark'); relf(B, P, N, U, R, rect(1.32, 2.6, .36, .46), .06, 'ws')
        # helle Eckquader an der Straßenseite und der angrenzenden Kante
        if k in (0, 3):
            z = .06; i = 0
            while z < Z1 - .25:
                h = min(.34 + .1 * rn.random(), Z1 - .02 - z); l, m = (.72, .36) if i % 2 else (.38, .6); q = [P(R + .06, R + .06, 0)[:2], P(R - l, R + .06, 0)[:2], P(R - l, R - m, 0)[:2], P(R + .06, R - m, 0)[:2]]; B.prisma(q, z, z + h - .03, 'st'); z += h; i += 1
        # Balkenköpfe unter der Schwelle
        for u in np.linspace(-1.75, 1.75, 6): p = P(u, RF + .02, 0); B.kasten(p[0] - .09, p[1] - .09, Z2 + .04, .18, .18, .2, HO, unten=HO)
        # Fachwerk: Ziegelfelder, Ständer, Riegel, Fußwinkelhölzer; Fenster mit dunkler Lade
        zs, zr, zo = Z2 + .52, Z2 + .98, Z3 - .16; B.wand(P(-RF, RF, 0)[:2], P(RF, RF, 0)[:2], Z2 + .22, Z3, ZI, ()); B.platte(P(0, RF + .012, 0), U, (0, 0, 1), rect(0, zr + .05, .92, 1.44), 'glb', 0., N)
        E = RF + .05; st = [-1.42, -.55, .55, 1.42]; F = [sg.box(-E, Z2 + .22, E, zs), sg.box(-E, zo, E, Z3), sg.box(-E, zr - .06, E, zr + .06), sg.box(-E, zs, -E + .27, zo), sg.box(E - .27, zs, E, zo)] + [rect(u, zs - .01, .2, zo - zs + .02) for u in st]
        for u in [-E + .13, *st, E - .13]:
            F.append(sg.Polygon([(u - .36, zs - .01), (u + .36, zs - .01), (u + .09, zr), (u - .09, zr)]))
        G = so.unary_union(F).intersection(sg.box(-E, 0, E, 20)).difference(rect(0, zr + .06, .9, 1.42)); G = G.intersection(sg.box(-RF, 0, RF, 20)) if k % 2 else G; relf(B, P, N, U, RF, G, .05, HO); relf(B, P, N, U, RF + .05, rect(0, zr + .0, 1.04, 1.54).difference(rect(0, zr + .06, .9, 1.42)), .03, HO); relf(B, P, N, U, RF + .012, rect(0, zr + .06, .9, 1.42).difference(rect(0, zr + .1, .82, 1.34)), .02, 'dark')
        relf(B, P, N, U, RF + .05, sg.box(-E - .04 * (1 - k % 2), Z2 + .4, E + .04 * (1 - k % 2), Z2 + .47), .04, HD)
        # Zwerchhaus über dem Fenster: vorgekragt auf Knaggen
        g0, g1, zd, ze, w = 2.4, .7, Z3 - .2, Z3 + 1.82, .7
        for s in (-1, 1):
            q = [(s * .56 - .08), (s * .56 + .08)]
            for u in q: B.f([P(u, RF + .02, zd - .42), P(u, RF + .2, zd - .3), P(u, g0 + .03, zd), P(u, RF, zd)], HD)
            for (n0, z0), (n1, z1) in (((RF + .02, zd - .42), (RF + .2, zd - .3)), ((RF + .2, zd - .3), (g0 + .03, zd))): B.f([P(q[0], n0, z0), P(q[1], n0, z0), P(q[1], n1, z1), P(q[0], n1, z1)], HD)
        B.f([P(-w, g0, zd), P(w, g0, zd), P(w, g1, zd), P(-w, g1, zd)], HD); zf = zd + .82
        B.wand(P(-w, g0, 0)[:2], P(w, g0, 0)[:2], zd, ze, ZI, ()); B.platte(P(0, g0 + .01, 0), U, (0, 0, 1), rect(0, zf - .01, .94, .94), 'glb', 0., N)
        D = w + .04; H = sg.box(-D, zd - .02, D, ze).difference(rect(0, zf, .92, .92)).difference(sg.Polygon([(-.42, zf - .13), (.42, zf - .13), (.2, zd + .24), (-.2, zd + .24)])); relf(B, P, N, U, g0, H, .05, HO); relf(B, P, N, U, g0 + .01, rect(0, zf, .92, .92).difference(rect(0, zf + .04, .84, .84)), .02, 'dark')
        for s in (-1, 1):
            t = [P(s * w, g0, zd), P(s * w, g1, zd), P(s * w, g1, ze), P(s * w, g0, ze)]; B.f(t, ZI)
            for x0, x1, z0, z1 in ((g0 - .2, g0, zd, ze), (g1, g0 - .2, ze - .16, ze)): B.f([P(s * D, x0, z0), P(s * D, x1, z0), P(s * D, x1, z1), P(s * D, x0, z1)], HO); B.f([P(s * w, x0, z0), P(s * D, x0, z0), P(s * D, x0, z1), P(s * w, x0, z1)], HO); B.f([P(s * w, x0, z0), P(s * D, x0, z0), P(s * D, x1, z0), P(s * w, x1, z0)], HO)
        T, gv, zg, zk = .9, g0 + .2, ze - .1, ze + 1.2; ap, hi = P(0, g0 - .62, zk), P(0, .3, zk)      # Walmdach des Zwerchhauses
        B.f([P(-T, gv, zg), P(T, gv, zg), ap], 'tl'); B.f([P(-T, gv, zg), P(T, gv, zg), P(T, 1.5, zg), P(-T, 1.5, zg)], HD)
        for s in (-1, 1): B.f([P(s * T, gv, zg), P(s * T, g1 - .3, zg), hi, ap], 'tl'); B.leiste([P(s * T, gv, zg), ap], .15, .05, 'tl', tuple(N * .6 + U * s * .6 + np.array([0, 0, .7]))); B.leiste([P(-T if s < 0 else T, gv + .01, zg - .02), P(s * T, g1, zg - .02)], .09, .05, HD, tuple(U * s))
        B.leiste([P(-T, gv, zg - .02), P(T, gv, zg - .02)], .09, .05, HD, tuple(N)); B.leiste([ap, hi], .18, .06, 'tl')
        x, y, _ = ap; B.dreh(x, y, [(zk - .22, .2), (zk + .05, .12), (zk + .4, .05), (zk + .85, .035)], 'blei', 8); B.dreh(x, y, [(zk + .8, .03), (zk + .84, .16), (zk + .9, .17), (zk + .98, .1), (zk + 1.02, .02)], 'blei', 10)
    quad(B, RF + .06, Z2 - .02, Z2 + .06, HD); quad(B, RF, Z2 + .2, Z2 + .27, HD)
    # Helm: steiler vierseitiger Spitzhelm mit Aufschiebling
    prof = [(Z3 - .1, 2.52), (Z3 + .55, 2.1), (Z3 + 1.5, 1.66), (ZS - .02, .13)]
    for (z0, r0), (z1, r1) in zip(prof, prof[1:]):
        for k in range(4):
            N, U, P = seite(k); B.f([P(-r0, r0, z0), P(r0, r0, z0), P(r1, r1, z1), P(-r1, r1, z1)], 'tl')
            B.leiste([P(r0, r0, z0), P(r1, r1, z1)], .2, .06, 'tl', tuple(N + U + np.array([0, 0, .8])))
    quad(B, 2.52, Z3 - .17, Z3 - .1, HD)
    B.dreh(0, 0, [(ZS - .3, .24), (ZS + .02, .17), (ZS + .12, .2), (ZS + .2, .1)], 'blei', 10); B.dreh(0, 0, [(ZS + .16, .05), (ZS + .24, .2), (ZS + .32, .22), (ZS + .42, .08), (ZS + .5, .03)], 'gold', 10)
    # Wetterfahne: Stange, geschmiedete Kugel, Pfeil, Stern
    B.stab((0, 0, ZS), (0, 0, ZS + 3.1), .035, 'iron', 6); c = ZS + 1.15
    for i in range(6): a = pi * i / 6; L = [(.24 * math.cos(t) * math.cos(a), .24 * math.cos(t) * math.sin(a), c + .27 * math.sin(t)) for t in np.linspace(0, 2 * pi, 13)]; [B.stab(p, q, .014, 'iron', 4) for p, q in zip(L, L[1:])]
    e = np.array([.62, -.62, 0]); m = np.array([0, 0, ZS + 2.15]); B.stab(tuple(m - e * 1.05), tuple(m + e * 1.05), .022, 'gold', 5)
    q = np.array([e[1], -e[0], 0]) * .02; H = [(-.95, .06), (-.8, .2), (-.62, .16), (-.45, .24), (-.3, .08), (-.36, -.02), (-.55, .06), (-.8, .02)]
    for o in (-1, 1): B.f([tuple(m + e * u + q * o + [0, 0, z]) for u, z in H], 'gold'); B.f([tuple(m + e * -u * .8 + q * o + [0, 0, z * .8]) for u, z in H], 'gold')
    for s in (-1, 1): p = m + s * e * 1.05; B.dreh(p[0], p[1], [(p[2] - .09, .01), (p[2], .09), (p[2] + .09, .01)], 'gold', 6)
    B.dreh(0, 0, [(ZS + 2.98, .02), (ZS + 3.1, .13), (ZS + 3.24, .02)], 'gold', 6)
    for i in range(8): a = pi * i / 4; B.stab((0, 0, ZS + 3.1), (.24 * math.cos(a) * .78, -.24 * math.cos(a) * .62, ZS + 3.1 + .24 * math.sin(a)), .016, 'gold', 4)
