# Beginenturm (1357) mit dem Historischen Museum (Oesterlen, 1966): Grundriss OSM/LGLN, Gliederung nach Fotos (Google Earth ref/beginenturm, Wikimedia Commons, hannover.de)
from modell import *
from modell import _bo
BLICK = 3.75
RAHMEN = (9., -2., 11.5, 21.)       # Karte öffnet auf Turm und Zeughausmauer, das Museum liegt dahinter
def bau(B):
    D, H, S = 'rst', 'st', 'zi'; R, yc, yf = 5.25, -.3, 4.4; k = 18; n = k + 3      # Hufeisen: Halbrund zur Leine, gerade Flanken, Rückseite zur Stadt flach
    def ring(e): return [((R + e) * math.cos(t), yc + (R + e) * math.sin(t)) for t in np.linspace(pi, 2 * pi, k + 1)] + [(R + e, yf + e), (-R - e, yf + e)]
    # Öffnungen nach den Rundumbildern: drei Achsen (Süden, Leine, Norden), oben mit Rundbogen
    schl = {0: (18.5, 11.9), 10: (18.5, 11.9), k - 1: (18.5,)}
    def teile(i, L): return [q for z in schl.get(i, ()) for q in ring_(L / 2, z, .46, 1.05, .15, H, z > 15) + fen(L / 2, z, .46, 1.05, 'b' if z > 15 else 'r', 1, 1, 'dark', 'dim' if z > 15 else 'off')]
    def mauer(z0, z1, e):
        q = ring(e)
        for i in range(n):
            if i == n - 2: continue        # Rückseite eigens
            a, b = q[i], q[(i + 1) % n]; L = math.dist(a, b); B.u0 = (n - i) * L + z0 * .37; B.wand(b, a, z0, z1, D, teile(i, L) if z0 > 7 else ()); B.u0 = 0.
    mauer(0, 7.9, .2); mauer(7.9, 15.6, .1); mauer(15.6, 22.7, 0.)
    for z, e in ((7.9, .2), (15.6, .1)):      # Rücksprünge mit schrägem Wasserschlag, enden an der Rückseite
        a, b, c = ring(e + .05), ring(e - .16), ring(e - .1); J = [i for i in range(n) if i != n - 2]
        for i in J: j = (i + 1) % n; B.f([(*a[i], z - .02), (*a[j], z - .02), (*b[j], z + .2), (*b[i], z + .2)], H); B.f([(*a[i], z - .16), (*a[j], z - .16), (*a[j], z - .02), (*a[i], z - .02)], H); B.f([(*a[i], z - .16), (*c[i], z - .16), (*c[j], z - .16), (*a[j], z - .16)], H)
    rn = np.random.default_rng(4)           # einzelne vorstehende Quader
    for i in range(k):
        q0 = ring(.3); a, b = np.array(q0[i]), np.array(q0[i + 1]); u = (b - a) / math.dist(a, b); m = (a + b) / 2 - [0, yc]; m /= np.linalg.norm(m)
        for z0, z1, e in ((.4, 7.3, .2), (8.6, 15., .1), (16.2, 22.2, 0.)):
            q = ring(e); p0 = (np.array(q[i]) + q[i + 1]) / 2
            for _ in range(5):
                z = rn.uniform(z0, z1); w = rn.uniform(.25, .5); c = p0 + u * rn.uniform(-.18, .18); h = rn.uniform(.18, .34)
                if not any(-.6 < z - v < 1.5 for v in schl.get(i, ())): B.prisma([tuple(c + u * s * w / 2 + m * t) for s, t in ((-1, -.1), (1, -.1), (1, .05), (-1, .05))], z, z + h, D)
    # ---- Rückseite: zwei Pfeiler, dazwischen Mauer mit offener Loggia unter dem Dach ----
    X0, X1 = -R - .2, R + .2; pa, pb = X0 + 2.35, X1 - 2.45; zl = 14.7; zt = 22.7; ym = yf - .15
    for a, b in ((X0, pa), (pb, X1)):
        B.wand((a, yf + .2), (b, yf + .2), 0, zt, D); xi = b if a == X0 else a; q = [(xi, yf + .2), (xi, ym - .9)]; B.wand(*(q if a == X0 else q[::-1]), 0, zt, D); xo = a if a == X0 else b; q = [(xo, yf - .55), (xo, yf + .2)]; B.wand(*(q if a == X0 else q[::-1]), 0, zt, D); xw = xo - math.copysign(.45, xo); q = [(xw, yf - .55), (xo, yf - .55)]; B.wand(*(q[::-1] if a == X0 else q[::-1]), 0, zt, D) if xo > 0 else B.wand((xo + .45, yf - .55), (xo, yf - .55), 0, zt, D)
    W = pb - pa; ax = lambda x: x - pa; P = [(0, zt - 16.7), (.55, zt - 16.7), (.55, zt - zl), (W - .45, zt - zl), (W - .45, zt - 16.7), (W, zt - 16.7), (W, zt), (0, zt)]
    drei = [q for x in (-1.85, -.4, 1.05) for q in auf(ax(x), 10.75, 1.2, 2.1, H) + fen(ax(x), 10.9, .92, 1.8, 'r', 2, 4, 'ws')]
    unten = auf(ax(-1.4), 7.2, .74, 1.04, H) + fen(ax(-1.4), 7.32, .5, .8, 'r', 1, 2, 'dark', 'off') + bogen(ax(.55), 6.2, .8, 1.75, .16, 'g') + fen(ax(.55), 6.2, .8, 1.75, 'g', 2, 4, 'ws', 'hi') + auf(ax(-.95), 0, 1.9, 2.9, H) + tuer(ax(-.95), .05, 1.3, 2.35, 'r', 'blei')
    B.wand((pa, ym), (pb, ym), 0, zt, D, [drei, unten], P)
    for x in (-1.1, .3): B.kasten(x - .13, ym - .05, 13.35, .26, .42, .3, 'dh', 'dh', 'dh')       # Kragsteine über den Fenstern
    d = .8; g = [(pa, 16.7), (pa + .55, 16.7), (pa + .55, zl), (pb - .45, zl), (pb - .45, 16.7), (pb, 16.7)]; [B.f([(x, ym, z), (x_, ym, z_), (x_, ym - d, z_), (x, ym - d, z)], D) for (x, z), (x_, z_) in zip(g, g[1:])]
    ri = 4.25; zb = zl + .02; T = np.linspace(pi, 2 * pi, 15); inn = [(ri, ym - d), *[(ri * math.cos(t), yc + ri * math.sin(t)) for t in T[::-1]], (-ri, ym - d)]      # Innenraum: runde Mauer, Boden, Balkendecke
    for a, b in zip(inn, inn[1:]): B.wand(b, a, zb, zt, 'dq')
    for a, b in ((-ri, pa), (pb, ri)): B.wand((b, ym - d), (a, ym - d), zb, zt, 'dq')
    B.wand((pa + .55, ym - d), (pa, ym - d), zb, 16.7, 'dq'); B.wand((pb, ym - d), (pb - .45, ym - d), zb, 16.7, 'dq')
    B.f([(*p, zb) for p in inn], 'holz'); B.f([(*p, zt - .12) for p in inn[::-1]], 'holz'); [B.kasten(-ri + .1, y, zt - .42, 2 * ri - .2, .2, .26, 'holz', 'holz', 'holz') for y in (-2.3, -.9, .5, 1.9, 3.2)]
    pl = lambda G, y, t: (B.platte((0, y, 0), (1, 0, 0), (0, 0, 1), G, 'blei', 0., (0, 1, 0)), B.platte((0, y - t, 0), (1, 0, 0), (0, 0, 1), G, 'blei', 0., (0, -1, 0)), [B.f([(p[0], y, p[1]), (q[0], y, q[1]), (q[0], y - t, q[1]), (p[0], y - t, p[1])], 'blei') for p, q in zip(G.exterior.coords, G.exterior.coords[1:])])
    pl(sg.box(pa + .62, zl + .05, pb - .52, 16.0), ym - .22, .08); pl(sg.Polygon([(-1.6, 15.2), (1.5, 17.5), (2.2, 17.5), (2.2, 16.6), (-.6, 14.9), (-1.6, 14.9)]), ym - 1.3, .08); pl(sg.box(-2.4, 16.0, -.2, 17.2), ym - 1.7, .08)      # Aussichtsplattform und Treppe aus grauem Blech
    # ---- Dach: vorn Kegel, hinten zwei Grate ----
    a = ring(.42); b = ring(.12); ap = (0, -.2, 26.7); [B.f([(*b[i], 22.5), (*a[i], 22.55), (*a[(i + 1) % n], 22.55), (*b[(i + 1) % n], 22.5)], 'holz') for i in range(n)]; [B.f([(*a[i], 22.72), (*a[(i + 1) % n], 22.72), ap], S) for i in range(n)]; [B.f([(*a[i], 22.55), (*a[(i + 1) % n], 22.55), (*a[(i + 1) % n], 22.72), (*a[i], 22.72)], 'holz') for i in range(n)]
    [B.leiste([(*a[i], 22.76), (ap[0], ap[1], 26.76)], .2, .12, S, (*a[i], 8.)) for i in [*range(0, k + 1, 2), k + 1, k + 2]]
    B.dreh(0, -.2, [(26.4, .42), (26.75, .26), (27., .12), (27.4, .1), (27.6, .26), (27.9, .26), (28.1, .06), (29.1, .03)], 'cu')
    if B.karte: return        # auf der Karte steht das Museum schon als OSM-Haus
    museum(B, D, H)
def gross(g): return max(g.geoms, key=lambda q: q.area) if hasattr(g, 'geoms') else g
def museum(B, D, H):
    M = [(4.4, -2.1), (22., -8.2), (31.1, -11.3), (37.8, -15.3)]; F = sg.LineString(M[:3])
    voll = sg.Polygon([M[0], M[1], M[2], M[3], (47.4, -.8), (46.4, -.2), (64.8, 28.2), (37.6, 57.1), (19.1, 65.4), (2.3, 62.7), (.4, 12.9), (10.1, 8.8), (5.7, 2.2)])
    schlitz = sg.Polygon([(5., 2.0), (5.6, 1.3), (6.7, 2.3), (24.6, -4.2), (26.8, 1.7), (10.4, 8.4), (9.6, 9.6)]); hof = sg.Polygon([(18.5, 17.5), (33.5, 12.), (46., 29.5), (34., 41.5), (20., 45.)])
    G = gross(voll.difference(schlitz).buffer(0)).difference(hof); mj = dict(join_style='mitre')
    K = G.difference(F.buffer(.55, cap_style='flat', **mj)).difference(sg.LineString(M[2:4]).buffer(.6, cap_style='flat', **mj)); K = gross(K)
    ein = lambda e: gross(K.buffer(-e, **mj).simplify(.03))
    ringe = lambda P: (lambda o: [list(o.exterior.coords)[:-1], *[list(r.coords)[:-1] for r in o.interiors]])(sg.polygon.orient(P, -1.))
    def lage(P, z0, z1, m, oben=None, unten=None):       # Geschossplatte mit Hoflöchern
        if hasattr(P, 'geoms'): [lage(p, z0, z1, m, oben, unten) for p in P.geoms if p.area > .05]; return
        for r in ringe(P): [B.f([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], m) for a, b in zip(r, r[1:] + r[:1])]
        B.platte((0, 0, z1), (1, 0, 0), (0, 1, 0), P, oben or m, 0., (0, 0, 1)); B.platte((0, 0, z0), (1, 0, 0), (0, 1, 0), P, unten or m, 0., (0, 0, -1))
    def band(P, z0, z1, h, b, r='brd'):
        for q in ringe(P): [B.wand(a, c, z0, z1, 'dark', [t for L in (math.dist(a, c),) if L > 1.2 for N in (max(1, round(L / b)),) for i in range(N) for t in fen(L / N * (i + .5), z0 + .12, L / N - .2, h, 'r', 1, 1, r)]) for a, c in zip(q, q[1:] + q[:1])]
    def stein(P, z0, z1): [B.wand(a, c, z0, z1, 'rz2') for q in ringe(P) for a, c in zip(q, q[1:] + q[:1])]
    band(ein(1.5), 0, 3.4, 3.1, 3.2); lage(K, 3.3, 4.3, 'be'); stein(ein(.18), 4.25, 6.4); band(ein(.45), 6.35, 7.5, .95, 1.9); B.platte((0, 0, 6.4), (1, 0, 0), (0, 1, 0), ein(.165).difference(ein(.5)), 'be', 0., (0, 0, 1)); lage(K, 7.4, 8.4, 'be'); stein(ein(.18), 8.35, 11.); B.platte((0, 0, 11.), (1, 0, 0), (0, 1, 0), ein(.165).difference(ein(.5)), 'be', 0., (0, 0, 1)); band(ein(.45), 10.95, 12.1, .95, 1.9)
    turm = sg.box(-5.9, -7., 5.72, 5.1); dach = G.buffer(.45, **mj).difference(turm); dach = gross(dach); innen = gross(dach.buffer(-.55, **mj))
    lage(dach, 12., 12.85, 'be', 'ter'); lage(dach.buffer(.04, **mj).difference(innen), 12.8, 13.1, 'kc'); B.platte((0, 0, 12.9), (1, 0, 0), (0, 1, 0), innen.buffer(.05), 'grf', 0., (0, 0, 1))      # rotes Sedumdach mit heller Attika
    # Eckverglasung im ersten Stock (Pferdestraße) und Rundstützen im Erdgeschoss
    e = ringe(ein(.10))[0]; i0 = min(range(len(e)), key=lambda i: math.dist(e[i], (.4, 12.9)))
    for a, b, t0 in ((e[i0], e[i0 - 1], .35), ):
        a, b = np.array(a), np.array(b); u = (b - a) / math.dist(a, b); p, q = a + u * t0, a + u * 9.; B.wand(tuple(q), tuple(p), 4.3, 7.4, 'dark', [lambda L: [t for i in range(4) for t in fen(L * (i + .5) / 4, 4.42, L / 4 - .24, 2.85, 'r', 1, 3, 'brd', 'hi' if i != 1 else 'dim')]]); [B.f([(*tuple(w), 4.3), (*tuple(w + s), 4.3), (*tuple(w + s), 7.4), (*tuple(w), 7.4)], 'be') for w in (p, q) for s in (np.array([u[1], -u[0]]) * .5, np.array([-u[1], u[0]]) * .5)]
    for r in ringe(ein(.62))[:1]:
        for a, b in zip(r, r[1:] + r[:1]):
            L = math.dist(a, b); a, b = np.array(a), np.array(b)
            if L < 6 or F.distance(sg.LineString([a, b])) < 1.5 or sg.LineString([a, b]).distance(sg.Point(22., -1.)) < 5: continue
            N = max(1, round(L / 7.)); [B.dreh(*(a + (b - a) * (j + .5) / N), [(0, .27), (3.32, .27)], 'be', 14) for j in range(N)]
    for x, y in ((8., 24.), (8.6, 40.), (30., 50.), (52., 28.)): B.prisma([(x, y), (x + 2.6, y - .9), (x + 3.5, y + 1.6), (x + .9, y + 2.5)], 12.9, 13.5, 'be', 'glh')      # Oberlichter
    # Lichtschlitz zwischen Zeughausflügel und Haupthaus: gepflasterte Terrasse, vorn Schirmwand mit Glasbausteinen
    B.platte((0, 0, 7.42), (1, 0, 0), (0, 1, 0), schlitz.difference(sg.box(-9, -9, 6.6, 99)).difference(sg.Polygon([(5., 1.), (6.3, 2.2), (10.2, 8.7), (8., 10.)])), 'pave', 0., (0, 0, 1)); a, b = (6.35, 2.45), (10.15, 8.35); L = math.dist(a, b)
    B.wand(b, a, 0, 8.9, D, [auf(L / 2, 4.6, L - .5, 1.9, 'dark'), *[lin([(.25, z), (L - .25, z)]) for z in np.arange(4.8, 6.5, .27)], *[lin([(u, 4.6), (u, 6.5)]) for u in np.arange(.5, L - .3, .3)], [{'c': 'be', 's': [{'p': [(0, 6.6), (L, 6.6), (L, 7.4), (0, 8.9)]}]}]], [(0, 0), (L, 1.5), (L, 8.9), (0, 8.9)]); B.f([(*a, 7.3), (*b, 8.8), (*b, 7.4), (*a, 7.2)], 'be')
    # ---- Zeughausmauer (1649): Doppelfenster mit Steinpfosten, dunkles Quaderband, Balkontür ----
    zw = 11.45
    for a, b, f, unt in ((M[0], M[1], (7.4, 11., 16.2), ()), (M[1], M[2], (2.8, 6.4), (2.8, 6.4))):
        L = math.dist(a, b); w2 = lambda u, z, h, l: auf(u, z - .14, 2.24, h + .28, H) + [t for s in (-.52, .52) for t in fen(u + s, z, .84, h, 'r', 1, 1, 'ws', l)]; t = [q for u in f for q in w2(L - u, 3.7, 1.75, 'hi')] + [q for i, u in enumerate(unt) for q in w2(L - u, .75, 1.6, 'hi' if i else 'off')]; fr = sorted([(L - u, 2.3) for u in f] + ([(L - 3.6, 2.1)] if a == M[0] else []))
        g = [0., *[v for u, w in fr for v in (u - w / 2, u + w / 2)], L]; t += [q for p, r in zip(g[::2], g[1::2]) if r - p > .2 for q in auf((p + r) / 2, 3.05, r - p, .5, 'dq')]
        if a == M[0]: t += auf(L - 3.6, 2.68, 1.95, 3.25, H) + [q for s in (-.45, .45) for q in fen(L - 3.6 + s, 2.8, .74, 3., 'r', 1, 2, 'dark', 'dim')]
        B.u0 = 9.65 if a == M[0] else 0.; B.wand(b, a, 0, zw, D, t); B.u0 = 0.
    I = sg.polygon.orient(F.buffer(.9, cap_style='flat', **mj).intersection(voll), -1.); I = list(I.exterior.coords)[:-1]; q = [p for p in I if F.distance(sg.Point(p)) > .5]; B.f([(*p, zw - .02) for p in I], H); [B.f([(*p, 10.9), (*r_, 10.9), (*r_, zw), (*p, zw)], D) for p, r_ in zip(q, q[1:])]
    d = (np.array(M[1]) - M[0]) / math.dist(M[0], M[1]); c = np.array(M[0]) + d * 3.6; m = np.array([d[1], -d[0]]); P = lambda u, t: tuple(c + d * u + m * t); B.prisma([P(-1.1, -.1), P(1.1, -.1), P(1.1, .85), P(-1.1, .85)], 2.5, 2.7, 'dh', None, 'dh'); [B.prisma([P(s - .12, -.1), P(s + .12, -.1), P(s + .12, .6), P(s - .12, .6)], 2.05, 2.52, 'dh', None, 'dh') for s in (-.85, .85)]
    [B.stab((*P(u, .78), 2.68), (*P(u, .78), 3.65), .02, 'iron', 4) for u in np.linspace(-1.02, 1.02, 13)]; [B.stab((*P(s * 1.02, 0), 3.65), (*P(s * 1.02, .78), 3.65), .025, 'iron', 4) for s in (-1, 1)]; B.stab((*P(-1.02, .78), 3.65), (*P(1.02, .78), 3.65), .025, 'iron', 4)
    # Leuchtzeilen unter der Traufe: am Bau eine Lichtschrift (Kunst am Bau), hier nur als Rhythmus heller Striche ohne lesbaren Text
    rn = np.random.default_rng(9)
    for a, b, s0 in ((M[0], M[1], 1.9), (M[1], M[2], .1)):
        a, b = np.array(a), np.array(b); L = math.dist(a, b); d = (b - a) / L; m = np.array([d[1], -d[0]])
        for z in (10.62, 10.02):
            x = s0 + rn.uniform(0, .2)
            while x < L - .25:
                for _ in range(rn.integers(3, 10)):       # ein „Wort“
                    w = rn.uniform(.05, .11); h = .30 if rn.random() < .75 else .42
                    if x + w > L - .1: break
                    p, r = a + d * x + m * .16, a + d * (x + w) + m * .16; B.f([(*r, z), (*p, z), (*p, z + h), (*r, z + h)], 'lant', 1.); x += w + .075
                x += .24
            B.leiste([(*(a + d * s0 + m * .12), z - .05), (*(b - d * .1 + m * .12), z - .05)], .05, .04, 'iron', (*m, 0))
    # Zeughausportal am Nordende: Quaderwand mit Rundbogentor, vereinfacht
    a, b = M[2], M[3]; L = math.dist(a, b); u = L / 2; B.wand(b, a, 0, 9.2, D, [*auf(u, 0, 5., 7.3, H), *bogen(u, .1, 2.8, 4.4, .45, 'b'), *tuer(u, .1, 2.8, 4.4, 'b', 'holz'), *pil(u - 2.05, .1, 5.6, .5, H), *pil(u + 2.05, .1, 5.6, .5, H), *auf(u, 5.7, 4.9, .5, 'dh'), ges(6.3, u - 2.5, u + 2.5)]); d = (np.array(b) - a) / L; m = np.array([-d[1], d[0]]); q = [tuple(np.array(p) + m * .6) for p in (a, b)]; B.prisma([tuple(np.array(p) + m * .06) for p in (a, b)] + q[::-1], 0, 9.2, D, H)
def ring_(u, z, w, h, k, mat, rund=True):       # Gewände als ein Stück
    o, i = _bo(w + 2 * k, h + k, 'b' if rund else 'r'), _bo(w, h, 'b' if rund else 'r'); return [{'c': mat, 's': [{'p': [(u + x, z + y) for x, y in o[1:] + o[:1] + i[:1] + i[1:][::-1]]}]}]
