# Ballhof, Ballhofplatz 5 (Saalbau 1649–1664 für Herzog Georg Wilhelm; Umbau 1936–39, Foyer aus Stahl und Glas mit Kupferdach 1973–75): Umriss OSM w29179561, Teilung nach OSM w1296935060
# Historischer Saal = Baukörper rechts: x 8,5…24,6, y −30,7…7,4. Seiten: −x = Nordnordwest zum Ballhofplatz (Bruchsteinmauer, drei Tore), +y = West mit dem Foyer davor,
# +x = Südsüdost zum Großmannweg, −y = Ost. Flügel mit Zickzackfachwerk = y −15…−27, Front +y zum Platz
# Fotos (nur angesehen): Commons „Ballhof 2019.JPG“ (Platzseite, Flügel, Foyer), „Hannover Ballhofplatz 02.jpg“, „Hannover Ballhof and Marktkirche.jpg“ (Ecke Flügel/Saal), „Großmannweg … Rückseite …“ (+x), hannover-living.de Ballhof (Abend)
# Ohne Foto: −y-Seite des Saals, Rückseite und Straßenende des Flügels (nach gleichem Muster), Flachdachanbauten vereinfacht. Höhen und Firstenden aus dem Abendfoto über eine angepasste Kamera (Augenhöhe 1,7 m, Traufe 7,5 m, First 17,5 m)
from modell import *
from modell import _bo
BLICK = 2.95; RAHMEN = (13.5, -3, 7.5, 27)
HO, WE, ST, DA, KU, BR = 'hex:3a2318', 'ws', 'st', 'gr', 'cu', 'hex:33291f'
SM = 'rst'
X0, X1, Y0, Y1, V = 8.5, 24.6, -30.7, 7.4, .6
ZM, ZT, ZF = 4.55, 7.5, 17.5
def rahmen_(a, b):
    a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); U = (b - a) / L; N = np.array([-U[1], U[0], 0.]); U = np.array([*U, 0.]); A = np.array([*a, 0.])
    return L, N, U, lambda u, n, z: tuple(A + U * u + N * n + np.array([0, 0, z]))
def relf(B, F, n, G, d, mat):        # Relief: Vieleck G auf der Ebene n, Stärke d, mit Kanten
    L, N, U, P = F; G = G.buffer(0)
    for g in (G.geoms if hasattr(G, 'geoms') else [G]):
        if g.geom_type != 'Polygon' or g.area < 1e-4: continue
        B.platte(P(0, n + d, 0), U, (0, 0, 1), g, mat, 0., N)
        for R in [g.exterior, *g.interiors]:
            C = list(R.coords)
            for p, q in zip(C, C[1:]): B.f([P(p[0], n, p[1]), P(q[0], n, q[1]), P(q[0], n + d, q[1]), P(p[0], n + d, p[1])], mat)
def strich(p, q, w):
    return sg.LineString([p, q]).buffer(w / 2, cap_style=2)
def knagge(B, F, u, n0, n1, z, h, b=.2):       # geschnitzte Kopfknagge unter dem vorkragenden Geschoss
    P = F[3]; t = n1 - n0; pr = [(n0 - .02, z - h), (n0 + t * .3, z - h * .97), (n0 + t * .36, z - h * .72), (n0 + t * .62, z - h * .58), (n0 + t * .66, z - h * .34), (n0 + t * .96, z - h * .22), (n0 + t * .98, z), (n0 - .02, z)]
    for s in (-1, 1): B.f([P(u + s * b / 2, n, zz) for n, zz in (pr if s > 0 else pr[::-1])], HO)
    for (n_, z_), (m_, y_) in zip(pr[:-1], pr[1:]): B.f([P(u - b / 2, n_, z_), P(u + b / 2, n_, z_), P(u + b / 2, m_, y_), P(u - b / 2, m_, y_)], HO)
def laterne(B, F, u, z, n0=0.):      # Wandlaterne auf Schmiedearm
    P = F[3]; e = .95; B.stab(P(u, n0, z - .25), P(u, n0 + e, z - .25), .03, 'iron', 6); B.stab(P(u, n0, z - .85), P(u, n0 + e * .75, z - .27), .022, 'iron', 6); B.stab(P(u, n0 + .02, z - .95), P(u, n0 + .02, z + .05), .035, 'iron', 6)
    x, y, _ = P(u, n0 + e, 0); B.dreh(x, y, [(z - .27, .05), (z - .18, .13), (z - .16, .14)], 'iron', 6); B.dreh(x, y, [(z - .16, .12), (z + .3, .24)], 'lant', 6, None, 1.); B.dreh(x, y, [(z + .29, .27), (z + .34, .27), (z + .5, .13), (z + .56, .13), (z + .62, .05), (z + .74, .02)], 'iron', 6)
def saal(B):
    # Mauer aus Quadern, rundum; Tore und Tafeln an der Platzseite
    G = [(X0, Y0), (X0, Y1), (X1, Y1), (X1, Y0)]; O = [(X0 - V, Y0 - V), (X0 - V, Y1 + V), (X1 + V, Y1 + V), (X1 + V, Y0 - V)]
    for i in range(4):
        a, b = G[i], G[(i + 1) % 4]; F = rahmen_(a, b); L, N, U, P = F; tore = [-2.3, -6.3, -10.4] if i == 0 else []
        B.wand(a, b, -.1, ZM + .1, SM); relf(B, F, 0., sg.box(-.05, 0, L + (.05 if i % 2 else 0), .32), .05, SM) if i in (0, 1) else None
        for y in tore:
            u = y - Y0; o = lambda w, h: sg.Polygon([(u + x, z) for x, z in _bo(w, h, 's')]); relf(B, F, .0, o(2.3, 2.62).difference(o(1.84, 2.36)), .07, ST); relf(B, F, .0, o(1.84, 2.36), .025, 'hex:2c2a28')
            relf(B, F, .025, sg.box(u - .02, .05, u + .02, 2.2), .02, 'dark'); [relf(B, F, .025, sg.box(u + s * .47 - .4, z, u + s * .47 + .4, z + .07), .02, 'iron') for s in (-1, 1) for z in (.45, 1.7)]
        if i == 0:
            relf(B, F, 0., sg.box(4. - Y0 - .28, 2.75, 4. - Y0 + .28, 3.35), .06, 'blei'); relf(B, F, 0., sg.box(4. - Y0 - .27, 1.95, 4. - Y0 + .27, 2.5), .05, 'brz')
            for y in (-.4, -4.35, -8.4, -12.6): laterne(B, F, y - Y0, 3.0)
        # Fachwerkobergeschoss, 60 cm vorgekragt: weiße Brüstungsfelder, Fensterband, breiter dunkler Rähm
        a, b = O[i], O[(i + 1) % 4]; F = rahmen_(a, b); L, N, U, P = F; n = 28 if i % 2 == 0 else 12; e = L / n; w, h, zf = e - .30, 1.22, 5.72; t = []
        for k in range(n): t += fen(e * (k + .5), zf, w, h, 'r', 2, 3, WE, ('dim' if (k * 7 + i * 3) % 11 == 4 else 'off'), .055)
        B.wand(a, b, ZM + .02, ZT + .1, WE, t); q = .055; r0, r1 = (-q, L + q) if i % 2 else (0, L)
        K = [sg.box(r0, ZM + .02, r1, ZM + .3), sg.box(r0, 5.46, r1, 5.62), sg.box(r0, 7.02, r1, ZT + .1)] + [sg.box(max(r0, e * k - .1), ZM + .1, min(r1, e * k + .1), ZT) for k in range(n + 1)] + [sg.box(r0, ZM + .1, .17, ZT), sg.box(L - .17, ZM + .1, r1, ZT)]
        relf(B, F, 0., so.unary_union(K), q, HO); z0 = ZM + .02
        for k in range(n + 1): u = min(max(e * k, .14), L - .14); (V < u < L - V) and knagge(B, F, u, -V, -.03, z0 + .05, 1.17)
        relf(B, F, q, sg.box(r0 - (.04 if i % 2 else 0), ZM + .1, r1 + (.04 if i % 2 else 0), ZM + .17), .04, HO)
    B.f([(*p, ZM + .02) for p in O], HO)
    for x, y in ((X0, Y1), (X0, Y0), (X1, Y1), (X1, Y0)):       # Eckknaggen, schräg gestellt
        s = np.array([1 if x > 12 else -1, 1 if y > 0 else -1]); d = np.array([-s[1], s[0]]) * .14; c = np.array([x, y]); F = rahmen_(tuple(c + d), tuple(c - d)); F = F if F[1][:2] @ s > 0 else rahmen_(tuple(c - d), tuple(c + d)); knagge(B, F, .14, 0, V * 1.3, ZM + .07, 1.17, .22)
    # Walmdach mit Aufschiebling, kurzer Abwalm an beiden Enden
    walm(B, O, .55, ZT + .1, 1.5, 1.12, ZF, 9.6, DA)
    # Schleppgauben an der Hofseite (eine davon im Foto)
    for y in (-3.5, -19.5): schlepp(B, (X1 + V + .55, y), (1, 0), 4.3, ZT + .1 + 4.72, 1.15, .95, DA)
def walm(B, O, ue, zt, kn, st, zf, w, mat, first=None):       # Umriss O (−x−y, −x+y, +x+y, +x−y); kn = Breite des Aufschieblings, st = Steigung der Hauptfläche
    xa, xb, ya, yb = O[0][0] - ue, O[2][0] + ue, O[0][1] - ue, O[2][1] + ue; mx = (xa + xb) / 2; zk = zf - (mx - xa - kn) * st; R = lambda k, z: [(xa + k, ya + k, z), (xa + k, yb - k, z), (xb - k, yb - k, z), (xb - k, ya + k, z)]
    A, C = R(0, zt - .12), R(kn, zk); fa, fb = (mx, ya + w, zf), (mx, yb - w, zf)
    for i in range(4): B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], mat)
    B.f([C[0], C[1], fb, fa], mat); B.f([C[2], C[3], fa, fb], mat); B.f([C[1], C[2], fb], mat); B.f([C[3], C[0], fa], mat); B.leiste([fa, fb], .3, .12, mat)
    for i, f in ((0, fa), (1, fb), (2, fb), (3, fa)): n = np.array([-1 if i in (0, 1) else 1, -1 if i in (0, 3) else 1, .9]); B.leiste([A[i], C[i], f], .26, .1, mat, n)
    B.f([(x, y, zt - .14) for x, y, _ in A], HO)
    for i in range(4): p, q = np.array(A[i]), np.array(A[(i + 1) % 4]); n = [(-1, 0, 0), (0, 1, 0), (1, 0, 0), (0, -1, 0)][i]; B.leiste([tuple(p - [0, 0, .05]), tuple(q - [0, 0, .05])], .15, .14, 'blei', n)
    for x, y, z in A: B.kasten(x - .17, y - .17, z - .2, .34, .34, .27, 'blei', unten='blei')
    for f in (fa, fb): B.dreh(f[0], f[1], [(zf - .1, .2), (zf + .15, .1), (zf + .75, .04), (zf + .78, .17), (zf + .9, .2), (zf + 1., .1), (zf + 1.03, .02)], 'blei', 8)
def schlepp(B, tr, n, ein, z, b, h, mat, st=1.12):     # Schleppgaube: tr Traufpunkt, Richtung n, ein = Abstand der Front von der Traufe, z Fußhöhe der Front
    n = np.array(n, float); u = np.array([-n[1], n[0]]); p = np.array(tr) - n * ein; Q = lambda k, e, zz: (*(p + u * k - n * e), zz); t = h / (st - .42) + .3
    a, c = Q(b / 2, 0, 0)[:2], Q(-b / 2, 0, 0)[:2]; B.wand(a, c, z - .3, z + h, HO, fen(b / 2, z + .16, b - .4, h - .3, 'r', 2, 2, WE, None, .05))
    for s in (-1, 1): B.f([Q(s * b / 2, 0, z - .3), Q(s * b / 2, t, z + t * .42), Q(s * b / 2, t, z + h + t * .42), Q(s * b / 2, 0, z + h)], HO)
    d = [Q(-b / 2 - .15, -.2, z + h - .05), Q(b / 2 + .15, -.2, z + h - .05), Q(b / 2 + .15, t, z + h + t * .42 + .03), Q(-b / 2 - .15, t, z + h + t * .42 + .03)]; B.f(d, mat); B.f([(x, y, zz - .09) for x, y, zz in d], HO)
    for i in (0, 1, 3): p_, q_ = d[i], d[(i + 1) % 4]; B.f([p_, q_, (*q_[:2], q_[2] - .09), (*p_[:2], p_[2] - .09)], HO)
def fluegel(B):
    A, E, D, C, S = (-29.4, -15.4), (2.6, -15.4), (2.6, -27.4), (-31.5, -27.4), (-33., -24.8); z1, zt, zf = 3.4, 6.6, 12.4; pt = [A, E, D, C, S]; H = lambda px: (px - 35) / 1375 * 32
    ob = [105, 156, 210, 262, 370, 421, 533, 588, 700, 757, 868, 928, 1050, 1112, 1224, 1277, 1331]; un = [113, 188, 265, 535, 586, 701, 752, 868, 923, 1050, 1104, 1245, 1294]
    g = .22; au = list(sg.Polygon(pt).buffer(g, join_style=2).exterior.coords)[:-1]; au = [min(au, key=lambda q: math.dist(q, p)) for p in pt]
    for i in range(5):
        a, b = pt[i], pt[(i + 1) % 5]; F = rahmen_(a, b); L, N, U, P = F; nr = max(1, int(L / 2.6)); of = [H(x) for x in ob] if i == 0 else [L * (k + .5) / nr + s * .55 for k in range(nr) for s in (-1, 1)] if L > 5 else []; uf = [H(x) for x in un] if i == 0 else of
        t = [q for u in uf for q in fen(u, 1.45, .92, 1.3, 'r', 2, 2, WE, None, .06)]
        if i == 0: t += tuer(H(400), .02, 1.05, 2.3, 'r', 'hex:1e1a18')
        B.wand(a, b, -.1, z1 + .1, ST, t)
        # Obergeschoss leicht vorgekragt, weiß mit dunklem Fachwerk; Brüstung als Zickzack aus kurzen Streben
        oa, ob_ = au[i], au[(i + 1) % 5]; Fo = rahmen_(oa, ob_); du = float((np.array(a) - np.array(oa)) @ U[:2]); L = Fo[0]; of = [u + du for u in of]; B.wand(oa, ob_, z1, zt, WE, [q for u in of for q in fen(u, 4.52, .92, 1.5, 'r', 2, 3, WE, None, .05)])
        B.f([(*a, z1), (*b, z1), (*ob_, z1), (*oa, z1)], HO); r0, r1 = (-.05 if i in (0, 1, 3) else 0), L + (.05 if i in (1, 3) else 0)
        ps = sorted(set([.1, L - .1] + [round(u + s * .57, 2) for u in of for s in (-1, 1)])); q = [ps[0]]
        for p in ps[1:]:
            if p - q[-1] > .3: q.append(p)
            elif q[-1] != ps[0]: q[-1] = (q[-1] + p) / 2
        K = [sg.box(r0, z1, r1, z1 + .24), sg.box(r0, 4.3, r1, 4.43), sg.box(r0, 6.14, r1, zt), sg.box(r0, z1, .1, zt), sg.box(L - .1, z1, r1, zt)] + [sg.box(p - .08, z1, p + .08, zt) for p in q]
        for p, r in zip(q, q[1:]):
            m = max(1, round((r - p) / 1.15)); e = (r - p) / m
            for k in range(m): c = p + e * k; K += [strich((c + e * .5, z1 + .2), (c, 4.36), .12), strich((c + e * .5, z1 + .2), (c + e, 4.36), .12)]
        G = so.unary_union(K).intersection(sg.box(r0, z1, r1, zt)); G = G.difference(so.unary_union([sg.box(u - .47, 4.51, u + .47, 6.03) for u in of])) if of else G; relf(B, Fo, 0., G, .05, HO)
        for k in range(int(L / 1.15)): u = .5 + 1.15 * k; p = P(u, g * .5, 0); u < L - .3 and B.kasten(p[0] - .09, p[1] - .13, z1 - .16, .18, .26, .15, HO, unten=HO)
        for u in ([H(330), H(690) - 1.1, H(992), H(1352)] if i == 0 else []): laterne(B, F, u, 2.95)
    # Walmdach mit schräger Straßenseite
    c = np.array([-14., -21.4]); o = [tuple(np.array(p) + np.array(v)) for p, v in zip(pt, [(-.55, .75), (.75, .75), (.75, -.75), (-.4, -.8), (-.8, -.1)])]; f0, f1 = (-26.4, -21.4, zf), (-3.4, -21.4, zf); e = [(*p, zt - .08) for p in o]
    B.f([e[0], e[1], f1, f0], DA); B.f([e[1], e[2], f1], DA); B.f([e[2], e[3], f0, f1], DA); B.f([e[3], e[4], f0], DA); B.f([e[4], e[0], f0], DA); B.f([(x, y, zt - .1) for x, y, _ in e], HO); B.leiste([f0, f1], .3, .1, DA)
    for p, f in ((e[0], f0), (e[1], f1), (e[2], f1), (e[3], f0), (e[4], f0)): B.leiste([p, f], .24, .08, DA, (*((np.array(p[:2]) - np.array(f[:2])) * .15), 1.))
    for i in range(5): p, q = np.array(e[i]), np.array(e[(i + 1) % 5]); n = np.array([-(q - p)[1], (q - p)[0], 0]); B.leiste([tuple(p - [0, 0, .04]), tuple(q - [0, 0, .04])], .14, .12, 'blei', n)
    for x, y, z in e: B.kasten(x - .15, y - .15, z - .17, .3, .3, .23, 'blei', unten='blei')
    s = (zf - zt) / (21.4 - 14.65)
    for px in (200, 310, 400, 490, 612, 733, 850, 980, 1108, 1233): schlepp(B, (A[0] + H(px), -14.65), (0, 1), 1.75, zt - .08 + 1.75 * s, .95, .85, DA, s)
    B.kasten(-13.2, -22.2, zf - .8, 1.1, .8, 1.5, WE); B.kasten(-9.2, -21.9, zf - .8, .6, .6, 1.4, 'bk')
    # Verbindungsbau Flügel – Saal: niedrige Mauer mit vier kleinen Fenstern, Ziegeldach
    Fv = rahmen_((2.5, -15.9), (8.6, -15.9)); B.wand((2.5, -15.9), (8.6, -15.9), -.1, 2.95, ST, [q for u in (1.0, 1.95, 3.5, 4.45) for q in fen(u, 1.1, .62, 1.15, 'r', 2, 2, WE, None, .05)]); relf(B, Fv, 0., sg.box(.1, .98, 6., 1.08), .05, ST)
    B.wand((8.6, -29.4), (2.5, -29.4), -.1, 2.95, ST); f = lambda y, z: [(2.5, y, z), (8.6, y, z)]; B.f([*f(-15.35, 2.72), *f(-22.6, 6.3)[::-1]], DA); B.f([*f(-29.9, 2.72), *f(-22.6, 6.3)[::-1]], DA); B.leiste([(2.5, -15.35, 2.7), (8.45, -15.35, 2.7)], .13, .12, 'blei', (0, 1, 0)); B.f([*f(-15.35, 2.68), *f(-15.9, 2.68)[::-1]], HO)
    # rückwärtige niedrige Anbauten (Umriss OSM)
    B.prisma([(-15.8, -31.), (-10.5, -31.1), (-10.5, -29.7), (2.55, -29.6), (2.55, -27.2), (-31.4, -27.2), (-26.5, -26.), (-17.1, -28.7)], -.1, 3.2, 'hex:8b7f6c', 'gt')
def foyer(B):
    # Glasfoyer mit Kupferpultdach vor der Westseite; Schürze aus dunklem Metall mit Leuchtschrift
    xa, xf, ya, yb = 9.75, 17.4, Y1 - .1, 31.3; za, zs, zf = 2.95, 3.72, 6.75; L = yb - ya
    F = rahmen_((xa, ya), (xa, yb)); P = F[3]; n = 17; e = L / n; gl = {4: 'off', 5: 'dim', 6: 'off', 7: 'dim', 11: 'dim', 12: '', 13: 'off', 14: 'dim', 15: 'off', 16: 'off'}; B.wand((xa, ya), (xa, yb), -.1, za + .04, BR, [q for k, l in gl.items() for q in fen(e * (k + .5), .14, e - .14, za - .26, 'r', 1, 1, 'dark', l, .03)])
    for k in (0, 2, 8, 9, 10):
        u0, u1 = e * k + .06, e * (k + 1) - .06; m = (u0 + u1) / 2; r = sg.box(u0, .12, u1, za - .08)
        if k in (0, 1, 2, 3):       # Schaukästen mit Plakaten: je zwei Felder
            if k % 2 == 0: r = sg.box(u0, .3, e * (k + 2) - .06, za - .15); relf(B, F, .02, r, .03, 'wsg'); relf(B, F, .05, r.buffer(-.14), .015, ('hex:4a1a20', 'hex:6b2a22')[k // 2]); relf(B, F, .065, sg.box(m - .1, 2.05, m + 1.2, 2.25), .01, WE); relf(B, F, .065, sg.Polygon([(m + .1, .5), (m + 1.2, .5), (m + .85, 1.3), (m + .65, 1.75), (m + .45, 1.3)]), .01, WE)
        elif k in (9, 10): relf(B, F, .02, r, .02, 'hex:8c1512'); [relf(B, F, .04, sg.box(u0 + .1 + j * .2, .2, u0 + .17 + j * .2, za - .2), .03, 'hex:5e0c0c') for j in range(6)]
        elif k == 8: relf(B, F, .02, r, .02, 'glb'); relf(B, F, .04, sg.box(u0 + .1, .8, u1 - .1, 2.55), .02, WE)
    ra = so.unary_union([sg.box(e * k - .06, 0, e * k + .06, za) for k in range(n + 1) if k not in (1, 3)] + [sg.box(0, 0, L, .13), sg.box(0, za - .1, L, za)] + [sg.box(e * 4, 1.02, L, 1.1)]).intersection(sg.box(0, 0, L, za)); relf(B, F, .02, ra, .1, BR)
    for u in (e * 9 + .75, e * 10 + .4): B.stab(P(u, .17, .95), P(u, .17, 1.75), .025, 'gold', 6)
    x0 = xa - .55; Q = [(x0, ya + .02), (x0, yb), (xf, yb), (xf, ya + .02)]      # Dachkörper
    B.f([(*p, za) for p in Q], BR); B.f([(x0, ya, za), (x0, yb, za), (x0, yb, zs), (x0, ya, zs)], BR); B.f([(x0 - .06, ya, zs), (x0 - .06, yb + .1, zs), (xf, yb + .1, zf), (xf, ya, zf)], KU)
    for y, s in ((yb, 1), (ya + .02, -1)): B.f([(x0, y, za), (xf, y, za), (xf, y, zf - .03), (x0, y, zs - .03)], BR)
    B.f([(xf, ya, za), (xf, yb, za), (xf, yb, zf), (xf, ya, zf)], BR); B.wand((xf - .02, yb - .12), (xa, yb - .12), -.1, za + .05, 'hex:4a4034', reihe(4, .4, 1.4, 2.2, 'r', .6, nx=1, r='dark', lit='off')); B.f([(x0 - .06, ya, zs), (x0 - .06, yb + .1, zs), (x0 - .06, yb + .1, zs - .1), (x0 - .06, ya, zs - .1)], KU); B.f([(x0 - .06, yb + .1, zs), (xf, yb + .1, zf), (xf, yb + .1, zf - .14), (x0 - .06, yb + .1, zs - .14)], BR); B.f([(x0 - .06, yb + .1, zs - .1), (xf, yb + .1, zf - .14), (xf, yb - .02, zf - .14), (x0 - .06, yb - .02, zs - .1)], BR)
    for k in range(int(L / .62) + 1): y = ya + .15 + k * .62; y < yb and (B.leiste([(x0 - .05, y, zs + .005), (xf, y, zf + .005)], .045, .05, KU, (-.38, 0, .92)), B.leiste([(x0, y, za + .02), (x0, y, zs - .11)], .035, .025, BR, (-1, 0, 0)))
    m = 19.6; h = .5; B.schrift((x0 - .04, m, za + .14), (-1, 0), h, 'BALLHOF EINS', 'ltr', 1., 'serif', .07)
    for y in (m - 3.55, m + 3.55):      # gekreuzte Blitze
        Fx = rahmen_((x0, y - 1), (x0, y + 1)); bl = [(-.62, .36), (-.1, .1), (-.06, .16), (.62, -.36), (.1, -.1), (.06, -.16)]
        for s in (-1, 1): relf(B, Fx, .05 + .03 * (s > 0), sg.Polygon([(1 + s * p, za + .39 + q) for p, q in bl]).buffer(.02), .03, 'ltr')
    # Flachdachanbauten hinter dem Foyer und an der Hofseite, dunkle Metallschürze
    for dz, p in zip((0, -.07, .06), ([(xf - .05, Y1 - .1), (xf - .05, 29.6), (22.9, 28.5), (22.2, 24.4), (23.3, 24.), (25.2, 16.4), (27.1, 11.1), (28.6, 4.7), (X1 - .05, 4.3), (X1 - .05, Y1 - .1)], [(X1 - .05, 4.8), (26.6, 4.8), (25.7, -12.6), (X1 - .05, -12.6)], [(X1 - .05, -12.65), (33.1, -12.85), (33.1, -23.4), (32.3, -23.5), (32.4, -29.9), (X1 - .05, -30.)])):
        B.prisma(p, -.1, 3.3, 'hex:3b3a36'); g = sg.Polygon(p).buffer(.18, join_style=2); q = list(g.exterior.coords)[:-1]; q = [(max(x, X1 - .04) if y < 4.3 else max(x, xf - .04) if y > Y1 else max(x, X1 - .04) if y < Y1 - .2 else x, y) for x, y in q]; B.prisma(q, 3.05 + dz, 4.05 + dz, BR, 'gt', BR)
    Fh = rahmen_((33.1, -12.85), (33.1, -23.4)); [relf(B, Fh, 0., sg.box(u, .1, u + 1.6, 2.5), .03, 'glb') for u in (1.2, 4.4, 7.6)]
def bau(B):
    saal(B); fluegel(B); foyer(B)
