# Aegidienkirche (1347, Turm 1717): Ruine und Mahnmal, Mauern mit offenen Fenstern, kein Dach; Grundriss/Höhen LGLN (Luftbild, Höhenmodell), Gliederung nach Fotos (Wikimedia Commons); Westportal ohne Fotobeleg
from modell import *
from modell import _bo
KIRCHE = 0; BLICK = -.75
# ---- Helfer ----
class Eb:       # senkrechte Ebene: Mitte p, u nach rechts (von außen gesehen), n nach außen; P(x, e, z)
    def __init__(s, B, p, u): s.B = B; s.p = np.array(p, float); s.u = np.array(u, float) / np.linalg.norm(u); s.n = np.array([-s.u[1], s.u[0]]); s.N = (*s.n, 0)
    def P(s, x, e, z): return (*(s.p + s.u * x + s.n * e), z)
    def platte(s, G, e, mat): s.B.platte(s.P(0, e, 0), (*s.u, 0), (0, 0, 1), G, mat, 0., s.N)
    def rueck(s, G, e, mat): s.B.platte(s.P(0, e, 0), (*s.u, 0), (0, 0, 1), G, mat, 0., (*-s.n, 0))
    def linie(s, Q, e, w, h, mat, zu=False): s.B.leiste([s.P(x, e, z) for x, z in Q], w, h, mat, s.N, zu)
    def strang(s, x0, x1, prof, mat):      # geschlossener Körper: Profil [(e, z)…] (konvex) entlang x
        A, C = [[s.P(x, e, z) for e, z in prof] for x in (x0, x1)]; c = np.mean(A + C, 0); k = len(prof); fo(s.B, A, c, mat); fo(s.B, C, c, mat); [fo(s.B, [A[i], C[i], C[(i + 1) % k], A[(i + 1) % k]], c, mat) for i in range(k)]
    def kasten(s, x0, x1, e0, e1, z0, z1, mat): s.strang(x0, x1, [(e0, z0), (e1, z0), (e1, z1), (e0, z1)], mat)
def fo(B, P, c, mat):       # Fläche eines konvexen Körpers mit Mitte c, Vorderseite außen
    Q = [np.array(p, float) for p in P]; n = sum(np.cross(Q[a] - Q[0], Q[a + 1] - Q[0]) for a in range(1, len(Q) - 1)); B.f([tuple(q) for q in (Q if n @ (np.mean(Q, 0) - c) < 0 else Q[::-1])], mat)
def balken(B, p, q, a, b, mat):       # geschlossener Balken p→q, Querschnitt a × b
    p, q, a, b = (np.array(t, float) for t in (p, q, a, b)); V = [p, p + a, p + a + b, p + b]; W = [v + q - p for v in V]; c = np.mean(V + W, 0); fo(B, V, c, mat); fo(B, W, c, mat); [fo(B, [V[i], W[i], W[(i + 1) % 4], V[(i + 1) % 4]], c, mat) for i in range(4)]
def pfad(w, zk, zs, beine=(0.,), k=6):      # Spitzbogen: Weite w, Kämpfer zk, Scheitel zs; von links unten über den Scheitel nach rechts unten
    a, s = w / 2, zs - zk; r = (a * a + s * s) / 2 / a; t = math.asin(min(1, s / r)); R = [(a - r + r * math.cos(t * i / k), zk + r * math.sin(t * i / k)) for i in range(k + 1)]; R[-1] = (0., zs); L = [(-x, z) for x, z in R]; b = [z for z in beine if z < zk - .02]
    return [(-a, z) for z in b] + L + R[::-1][1:] + [(a, z) for z in b[::-1]]
def trichter(E, ringe, mat, beine=(0.,), k=6):       # gestuftes Gewände: ringe [(e, w, zk, zs)…] von außen nach innen; mat(i, j, m) mit m = Segmentzahl
    S = [pfad(w, zk, zs, beine, k) for _, w, zk, zs in ringe]; m = len(S[0]) - 1
    for i in range(len(ringe) - 1):
        e0, e1 = ringe[i][0], ringe[i + 1][0]; A, C = S[i], S[i + 1]
        for j in range(m):
            q = mat(i, j, m); E.B.f([E.P(A[j][0], e0, A[j][1]), E.P(A[j][0], e1, A[j][1]), E.P(A[j + 1][0], e1, A[j + 1][1]), E.P(A[j + 1][0], e0, A[j + 1][1])], q)
            if math.dist(A[j], C[j]) > .01: E.B.f([E.P(A[j][0], e1, A[j][1]), E.P(C[j][0], e1, C[j][1]), E.P(C[j + 1][0], e1, C[j + 1][1]), E.P(A[j + 1][0], e1, A[j + 1][1])], q)
def ziffern(B, p, n, r):       # vergoldete römische Ziffern, Sonne, laufende Zeiger, ohne Rand (wie am Turm)
    n = np.array(n, float); w = np.array([0, 0, 1.]); u = np.cross(n, w); p = np.array(p, float)
    for i, t in enumerate(('XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI')):
        a = i * pi / 6; R = u * math.sin(a) + w * math.cos(a); Q = u * math.cos(a) - w * math.sin(a); br = {'I': .105, 'V': .2, 'X': .2}; x = -sum(br[c] for c in t) / 2; K = lambda o, q: tuple(p + (R * q + Q * o) * r)
        for c in t:
            m = x + br[c] / 2; x += br[c]; s = {'I': [((m, .68), (m, 1.))], 'V': [((m - .075, 1.), (m, .68)), ((m + .075, 1.), (m, .68))], 'X': [((m - .075, 1.), (m + .075, .68)), ((m + .075, 1.), (m - .075, .68))]}[c]
            for k, (g, h) in enumerate(s): B.leiste([K(*g), K(*h)], .055 * r, .11 + .015 * k, 'gold', tuple(n))
    S = sg.Polygon([((.27 if i % 2 else .13) * r * math.sin(pi * i / 14), (.27 if i % 2 else .13) * r * math.cos(pi * i / 14)) for i in range(28)]); B.platte(tuple(p + n * .12), tuple(u), (0, 0, 1), S, 'gold', 0., tuple(n)); c = B.T(p + n * .2)
    B.uhren += [(q, c, B.V(u * r * l), B.V(w * r * l), 1) for q, l in (('h', .55), ('m', .86))]
def rand(E, G, e0, e1, mat):       # ausgeschnittene Platte mit Dicke (e0 vorn, e1 hinten), auch mit Löchern
    for g in (G.geoms if hasattr(G, 'geoms') else [G]):
        if g.geom_type != 'Polygon' or g.area < .01: continue
        g = sg.polygon.orient(g, 1.); E.platte(g, e0, mat); E.rueck(g, e1, mat)
        for R in (g.exterior, *g.interiors): C = list(R.coords); [E.B.f([E.P(p[0], e1, p[1]), E.P(q[0], e1, q[1]), E.P(q[0], e0, q[1]), E.P(p[0], e0, p[1])], mat) for p, q in zip(C, C[1:])]
def band(P, b): return sg.LineString(P).buffer(b, cap_style='flat', join_style='mitre', mitre_limit=8)
def rest(w, h, voll):       # Maßwerk im Spitzbogen (Ursprung unten Mitte): voll = Pfosten und Kreis, sonst nur die Reste am Bogen
    O = sg.Polygon(_bo(w + .06, h + .03, 'g')); I = sg.Polygon(_bo(w - .3, h - .16, 'g')); zk = h - w * .9; T = O.difference(I)
    for v in (-1, 1): T = T.union(sg.Polygon([(v * w * .5, zk + w * .12), (v * w * .25, zk + w * .2), (v * w * .40, zk + w * .32)])).union(sg.Polygon([(v * w * .42, zk + w * .42), (v * w * .13, zk + w * .55), (v * w * .22, zk + w * .7)]))
    if voll:
        e = w / 2; T = T.union(sg.box(-.07, 0, .07, zk + .05)); [T := T.union(sg.LineString([(v * e / 2 + x, zk - .25 + y - _bo(e, e, 'g')[2][1]) for x, y in _bo(e, e, 'g')[2:]]).buffer(.06, 2)) for v in (-1, 1)]; T = T.union(sg.Point(0, zk + w * .42).buffer(w * .24, 5).difference(sg.Point(0, zk + w * .42).buffer(w * .24 - .13, 5)))
    return T.intersection(O)
import shapely.affinity as sa
def krone(B, C, a, i, z0, z1, mat, x0):       # Mauerabdeckung in einem Stück: a außen, i innen über den Mauerzug C, ab x0
    P = sg.Polygon(C); G = P.buffer(a, join_style='mitre').difference(P.buffer(-i, join_style='mitre')).intersection(sg.box(x0, -50, 90, 50)); [B.platte((0, 0, z), (1, 0, 0), (0, 1, 0), G, mat, 0., n) for z, n in ((z1, (0, 0, 1)), (z0, (0, 0, -1)))]
    for g in (G.geoms if hasattr(G, 'geoms') else [G]): R = list(sg.polygon.orient(g, 1.).exterior.coords); [B.f([(*q, z0), (*p, z0), (*p, z1), (*q, z1)], mat) for p, q in zip(R, R[1:])]
def bau(B):
    D, H, W, IN, CH_, TH, TP = 'hs', 'sg', 'dq', 'rz2', 'rst', 'rs', 'rs'; yS, yN = 9.6, -9.2; xW, xE = -15.2, 18.6; d = 1.15; L = xE - xW; XX = [xW, -8.1, -2.2, 4.3, 11.2, xE]; zv = 11.6
    SOCK = [(-.05, .85), (.2, .85), (.2, .98), (-.05, 1.25)]; KAFF = [(-.05, 2.3), (.2, 2.3), (.2, 2.42), (-.05, 2.65)]
    def lang(s):       # Langwand: je Joch ein Giebel (Höhen aus dem Höhenmodell), Spitzbogenfenster mit Resten vom Maßwerk
        hz = [18.9, 18.6, 17.5, 18.2, 19.4] if s > 0 else [18.4, 18., 17.8, 18.9, 19.]; y0 = yS if s > 0 else yN; E = Eb(B, ((xW + xE) / 2, y0), (s, 0)); f = lambda x: (x - (xW + xE) / 2) * s; Z = []; F = []
        for i in range(5): Z += [(f(XX[i]), zv), (f((XX[i] + XX[i + 1]) / 2), hz[i])]
        Z.append((f(xE), zv)); Z = Z if s > 0 else Z[::-1]; o = [(0, 0), (L, 0)] + [(x + L / 2, z) for x, z in Z[::-1]]; tore = {0: (1.2, 2.9), 3: (1.8, 3.6)}
        J = [((XX[i] + XX[i + 1]) / 2, (5.6, 5.8) if i == 3 else (4.6, 6.6) if i == 0 else (3., 8.6)) for i in range(5)]
        for i, (x, (z, h)) in enumerate(J): F += [oeff(f(x) + L / 2, z, 2.5, h), oeff(f(x) + L / 2, 13.2, .8, 1.7, 'g' if i == 4 else 'r')] + ([oeff(f(x) + L / 2, 0, *tore[i])] if i in tore else [])
        B.loch(E.P(-L / 2, 0, 0)[:2], E.P(L / 2, 0, 0)[:2], 0, o, F, d, D, IN); rand(E, band([(x, z + .02) for x, z in Z], .07), .07, -d - .07, 'blei')
        for i, (x, (z, h)) in enumerate(J):
            rand(E, sa.translate(rest(2.5, h, False), f(x), z), -.4, -.62, H); G = sg.Polygon(_bo(2.94, h + .24, 'g')).difference(sg.Polygon(_bo(2.46, h - .025, 'g'))).difference(sg.box(-3, -1, 3, 0)); rand(E, sa.translate(G, f(x), z), .1, -.05, H); E.strang(f(x) - 1.5, f(x) + 1.5, [(-.05, z - .22), (.2, z - .22), (.2, z - .1), (-.05, z + .06)], H)
            B.dreh(*E.P(f(x), -d / 2, 0)[:2], [(hz[i] - .1, .3), (hz[i] + .15, .24), (hz[i] + .95, .06), (hz[i] + 1., .01)], 'dh', 4); E.strang(f(x) - (.95 if i == 4 else .75), f(x) + (.95 if i == 4 else .75), [(-.05, 12.95), (.12, 12.95), (.12, 13.05), (-.05, 13.15)], H)
            if i == 4: rand(E, sg.Polygon([(f(x) - .42, 16.1), (f(x), 15.5), (f(x) + .42, 16.1), (f(x), 16.7)]), .05, -.05, H); rand(E, sg.Polygon([(f(x) - .25, 16.1), (f(x), 15.74), (f(x) + .25, 16.1), (f(x), 16.46)]), .07, -.03, 'dark')
            if i in tore:
                w, h_ = tore[i]; T_ = lambda a, b, c, e: sa.translate(sg.Polygon(_bo(a, b, 'g')).difference(sg.Polygon(_bo(c, e, 'g')).union(sg.box(-c / 2, -1, c / 2, .5))), f(x), 0)
                rand(E, T_(w + .8, h_ + .42, w, h_), .16, -.05, H); rand(E, T_(w + .1, h_ + .05, w - .3, h_ - .2), -.3, -.55, H); rand(E, T_(w + .1, h_ + .05, w - .5, h_ - .34), -.55, -.8, 'dh'); E.kasten(f(x) - w / 2 - .2, f(x) + w / 2 + .2, -d, .4, 0, .14, 'dh')
                k_ = w / 2 - .25; yg = -.68; hg = lambda x_: h_ - .42 - abs(x_) * 1.25       # Gittertor
                for x_ in np.linspace(-k_, k_, 9 if w > 1.5 else 7): B.stab(E.P(f(x) + x_, yg, .14), E.P(f(x) + x_, yg, hg(x_)), .022, 'iron', 5)
                for z_ in (.35, 1.2, 2.1): E.linie([(f(x) - k_ - .05, z_), (f(x) + k_ + .05, z_)], yg, .06, .05, 'iron')
            a, b = sorted((f(XX[i]), f(XX[i + 1]))); wt = tore[i][0] / 2 + .4 if i in tore else 0; g = [(a, f(x) - wt), (f(x) + wt, b)] if i in tore else [(a, b)]
            for u0, u1 in g: E.strang(u0, u1, SOCK, H); E.strang(u0, u1, KAFF, H)
        for x in XX[1:-1]: B.strebe(x, y0, (0, s), .95, [(0, 4., 1.5), (4., 9.8, 1.)], D, H)
        for x, v in ((xW + .5, 0), (xE - .5, 0)): B.strebe(x, y0, (0, s), .95, [(0, 4., 1.5), (4., 9.8, 1.)], D, H)
    lang(1); lang(-1)
    # Ostseite: Stirnwände und fünfseitiger Chor ohne Dach
    for a, b, o in (((xE, yS), (xE, 4.6), [(0, 0), (5., 0), (5., 11.6), (2.5, 16.4), (0, 11.5)]), ((xE, -4.2), (xE, yN), [(0, 0), (5., 0), (5., 11.5), (2.5, 16.), (0, 11.6)])):
        E = Eb(B, np.mean([a, b], 0), np.array(b) - a); B.loch(a, b, 0, o, [oeff(2.5, 3., 1.7, 7.), oeff(2.5, 13., .6, .65, 'r')], d, CH_, IN); rand(E, band([(x - 2.5, z + .02) for x, z in o[2:]], .07), .07, -d - .07, 'blei'); B.dreh(*E.P(0, -d / 2, 0)[:2], [(o[3][1] - .1, .3), (o[3][1] + .15, .24), (o[3][1] + .95, .06), (o[3][1] + 1., .01)], 'dh', 4); rand(E, sa.translate(rest(1.7, 7., False), 0, 3.), -.4, -.6, H); rand(E, sa.translate(sg.Polygon(_bo(2.1, 7.22, 'g')).difference(sg.Polygon(_bo(1.66, 6.975, 'g'))), 0, 3.), .1, -.05, H); E.strang(-2.5, 2.5, SOCK, H); E.strang(-2.5, 2.5, KAFF, H)
    CH = [(xE - .3, 4.6), (22.6, 4.4), (25.4, 2.), (25.4, -1.8), (22.6, -4.1), (xE - .3, -4.2)]
    for i, (a, b) in enumerate(zip(CH, CH[1:])):
        l = math.dist(a, b); E = Eb(B, np.mean([a, b], 0), np.array(b) - a); B.loch(a, b, 0, [(0, 0), (l, 0), (l, 12.3), (0, 12.3)], [oeff(l / 2, 3.1, 1.8, 7.5)], .9, CH_, IN); rand(E, sa.translate(rest(1.8, 7.5, False), 0, 3.1), -.35, -.55, H); rand(E, sa.translate(sg.Polygon(_bo(2.2, 7.72, 'g')).difference(sg.Polygon(_bo(1.76, 7.475, 'g'))), 0, 3.1), .1, -.05, H)
        x0, x1 = -l / 2 - (.09 if i else 0), l / 2 + (.09 if i < 4 else 0); [E.strang(x0, x1, p, H) for p in (SOCK, KAFF)]
    krone(B, [(15., 4.6)] + CH[1:-1] + [(15., -4.2)], .2, 1., 12.15, 12.45, H, xE - .25)
    for p in CH[1:-1]: B.strebe(*p, np.array(p) - [20., 0], .9, [(0, 4., 1.4), (4., 10., .9)], CH_, H)
    # ---- Westwand mit geschwungenen Schultern, innen Tür, Empore und Fenster zum Turm ----
    cx, cy, h = -20.4, .1, 5.7; a, b = (xW + .1, yN), (xW + .1, yS); w = yS - yN; k = 10; m = cy - yN; sh = [(m - 5.9 - 3.4 * (1 - math.sin(t)), 16. + 10.4 * (1 - math.cos(t))) for t in np.linspace(0, pi / 2, k)]
    P = [(0, 0), (w, 0), (w, 16.)] + [(2 * m - x, z) for x, z in sh if 2 * m - x < w - .05] + [(x, z) for x, z in sh[::-1] if x > .05] + [(0, 16.)]; B.loch(a, b, 0, P, [oeff(m, .02, 2.2, 3.2, 'r'), oeff(m, 6.4, 3.4, 4.6, 'b'), oeff(m, 13.4, 1.3, 2.5, 'r')], 1.2, D, IN)
    E = Eb(B, (xW + .1, cy), (0, 1)); G = sg.Polygon([(x - m, z) for x, z in P]); rand(E, band([(x - m, z) for x, z in [(0, 16.)] + sh if x > -.01], .08).intersection(sg.box(-m, 0, 0, 27)), .08, -1.28, 'blei'); rand(E, band([(w - m, 16.)] + [(m - x, z) for x, z in sh if m - x < w - m - .05], .08).intersection(sg.box(0, 0, w - m, 27)), .08, -1.28, 'blei'); [E.strang(x0, x1, [(-.05, 15.3), (.3, 15.5), (.34, 15.7), (-.05, 15.86)], H) for x0, x1 in ((-m, -5.6), (5.6, w - m))]
    [E.strang(x0, x1, SOCK, H) for x0, x1 in ((-m, -5.6), (5.6, w - m))]; I = Eb(B, (xW + 1.3, cy), (0, -1)); rand(I, sa.translate(sg.Polygon(_bo(1.1, 2.1, 'b')), -4.6, 0), .05, -.05, 'sd'); rand(I, sg.box(-1.4, 0, 1.4, 3.5).difference(sg.box(-1.1, -.1, 1.1, 3.22)), .1, -.05, H); I.linie([(-1.7, 7.4), (1.7, 7.4)], -.4, .08, .08, 'iron'); [B.stab(I.P(x, -.35, 6.4), I.P(x, -.35, 7.4), .025, 'iron', 5) for x in np.linspace(-1.5, 1.5, 9)]
    # ---- Turm (dunkler Sandstein) ----
    E4 = lambda q: [(cx - q, cy + q), (cx + q, cy + q), (cx + q, cy - q), (cx - q, cy - q)]; Nn = ((0, 1), (1, 0), (0, -1), (-1, 0)); ring = lambda q, *S: [B.prisma([(min(x, cx + h - .1) if z0 < 20 else x, y) for x, y in E4(q + a_)], z0, z1, TH if mm is None else mm, None, TH if mm is None else mm) for z0, z1, a_, mm in S]
    def t1(i, l):
        m = l / 2; t = [auf(v, z, 1.3 - (j % 2) * .45, .55, TP) for v in (.65, l - .65) for j, z in enumerate(np.arange(1.6, 25.6, .78))]
        if i == 1: return [auf(m, 0, 2.6, 3.4, 'dark'), auf(m, 6.2, 3.8, 5., 'dark', 'b'), auf(m, 13.2, 1.6, 2.9, 'dark')]
        t += [auf(m, 11.2, 2., 5.2, 'sd', 'b'), bogen(m, 11.2, 2., 5.2, .3), auf(m, 10.8, 3., .35, H), auf(m, 16.7, .5, .7, H)] if i == 3 else [fen(m, 12., 1.1, 3.2, 'b', 2, 3, lit='off'), bogen(m, 11.9, 1.1, 3.3, .25)]
        return t + [auf(v, 19.2, .9, 6.4, TP) for v in (m - 2.1, m + 2.1)] + [auf(m, 19.6, 2.3, 5.3, TP, 'b'), fen(m, 20.1, 1.5, 4., 'b', 1, 1, lit='dim'), auf(m, 19.3, 2.7, .3, 'dh')]
    [B.wand(E4(h)[i], E4(h)[(i + 1) % 4], 0, 26.4, W, t1(i, 2 * h)) for i in (0, 1, 2)]; O = pfad(2.6, 3.9, 5.2, (0.,), 8); B.wand(E4(h)[3], E4(h)[0], 0, 26.4, W, t1(3, 2 * h), [(0, 0), (2 * h, 0), (2 * h, 26.4)] + [(h + x, 26.4 - z) for x, z in O[::-1]] + [(0, 26.4)])
    ring(h, (9.3, 9.5, .2, None), (9.5, 9.66, .3, None), (18.3, 18.46, .2, None), (18.46, 18.6, .3, None), (26.1, 26.35, .15, None), (26.35, 26.6, .35, None), (26.6, 26.85, .6, None), (26.85, 27.15, .95, 'dh'), (27.15, 27.6, .6, None), (27.6, 28.1, .15, W))
    V = Eb(B, (cx - h, cy), (0, 1)); [G_.strang(u0, u1, SOCK, H) for G_, g in ((V, ((-h - .2, -2.1), (2.1, h + .2))), (Eb(B, (cx, cy + h), (1, 0)), ((-h - .2, h),)), (Eb(B, (cx, cy - h), (-1, 0)), ((-h, h + .2),))) for u0, u1 in g]
    # Westportal: gestuftes Rundbogengewände, zweiflügelige Tür, Pilaster mit Gebälk
    trichter(V, [(.0, 2.6, 3.9, 5.2), (-.25, 2.6, 3.9, 5.2), (-.26, 2.3, 3.9, 5.05), (-.5, 2.3, 3.9, 5.05), (-.51, 2., 3.9, 4.9), (-.8, 2., 3.9, 4.9)], lambda i, j, q: 'dh', (0.,), 8); V.platte(sg.box(-1.1, 0, 1.1, 5.), -.74, 'holz'); V.kasten(-1.05, 1.05, -.78, -.62, 3.5, 3.68, 'holz'); V.linie([(0, .3), (0, 3.5)], -.74, .1, .06, 'holz'); [V.linie([(v * .5 - .3, z0), (v * .5 + .3, z0), (v * .5 + .3, z1), (v * .5 - .3, z1)], -.74, .07, .05, 'holz', True) for v in (-1, 1) for z0, z1 in ((.55, 1.4), (1.65, 3.2))]; V.kasten(.1, .16, -.74, -.62, 1.4, 1.65, 'iron')
    [V.linie([(0, 3.7), (1. * math.sin(t), 3.7 + 1.1 * math.cos(t))], -.74, .06, .05, 'holz') for t in (-1., -.5, 0, .5, 1.)]
    for v in (-1, 1): x = 1.72 * v; V.kasten(x - .36, x + .36, -.05, .3, 0, 1.1, 'dh'); V.kasten(x - .28, x + .28, -.05, .2, 1.05, 5., 'dh'); V.kasten(x - .36, x + .36, -.05, .28, 4.95, 5.25, 'dh')
    V.kasten(-2.15, 2.15, -.05, .22, 5.25, 5.65, 'dh'); V.strang(-2.35, 2.35, [(-.05, 5.65), (.3, 5.65), (.5, 5.85), (.5, 5.98), (-.05, 6.1)], H); V.kasten(-.2, .2, -.05, .24, 4.98, 5.4, H); [V.kasten(-1.9 - .3 * k, 1.9 + .3 * k, -.8, .75 + .32 * k - .32, 0, .28 - .14 * k, 'dh') for k in (0, 1)]
    q = h - .9; l = 2 * q; mq = l / 2; Q4 = E4(q); ring(q, (28., 28.5, .25, None), (35.6, 36., .15, None), (36., 36.3, .3, None), (36.3, 36.55, .55, None), (36.55, 36.85, .85, 'dh'), (36.85, 37.3, .35, None))
    for i in range(4):       # vier offene Schallfenster, innen beleuchtet (Nachtfoto)
        e_ = .96 if i % 2 else 0.; p_, r_ = np.array(Q4[i]), np.array(Q4[(i + 1) % 4]); n_ = (r_ - p_) / l; B.loch(p_ + n_ * e_, r_ - n_ * e_, 28.4, [(0, 0), (l - 2 * e_, 0), (l - 2 * e_, 7.3), (0, 7.3)], [oeff(mq - e_, 1.9, 1.9, 4.5, 'b')], 1., W, 'dh'); G = Eb(B, np.mean([Q4[i], Q4[(i + 1) % 4]], 0), np.array(Q4[(i + 1) % 4]) - Q4[i])
        rand(G, sa.translate(sg.Polygon(_bo(2.7, 4.95, 'b')).difference(sg.Polygon(_bo(1.86, 4.48, 'b'))), 0, 30.3), .12, -.05, TP); G.kasten(-1.6, 1.6, -.4, .22, 30.02, 30.34, 'dh'); G.kasten(-.22, .22, -.05, .22, 34.7, 35.4, 'dh');
        for v in (-1, 1):
            for x in (.75, 2.2): u = v * (mq - x); G.kasten(u - .47, u + .47, -.05, .1, 28.5, 35.6, TP); G.kasten(u - .56, u + .56, -.05, .17, 35.05, 35.35, 'dh'); G.kasten(u - .56, u + .56, -.05, .17, 28.5, 28.85, 'dh')
    q = h - 1.5; B.zug(E4(q), 37.2, 43.4, W, lambda i, l: [auf(v, 37.9, .8, 4.9, TP) for v in (.5, l - .5)] + [auf(l / 2, 37.75, 1., 1., 'st'), auf(l / 2, 37.9, .55, .65, 'dark')]); ring(q, (37.2, 37.8, .2, None), (43., 43.25, .15, None), (43.25, 43.5, .45, None), (43.5, 43.8, .65, None)); B.balustrade(E4(q + .35), 43.8, 1., TP, .62)
    for nn in Nn: n = (*nn, 0); G = Eb(B, (cx + nn[0] * q, cy + nn[1] * q), (nn[1], -nn[0])); rand(G, sg.Point(0, 40.7).buffer(1.75, 8), .06, -.05, 'uhrd'); G.linie([(1.72 * math.cos(t), 40.7 + 1.72 * math.sin(t)) for t in np.linspace(0, 2 * pi, 33)[:-1]], .05, .1, .07, 'gold', True); ziffern(B, G.P(0, .06, 40.7), n, 1.5)
    # ---- offene Laterne (Kupfer): hoher Fuß, acht Stützen, Glockenspiel im Stahlgerüst, flaches Traufdach mit kleiner Kuppel und Kreuz ----
    K = 'cu'; B.dreh(cx, cy, [(43.8, 3.5), (44.15, 3.4), (44.3, 3.1), (46., 2.75), (46.05, 2.95), (46.3, 2.95), (46.31, .02)], K, 8); We = [pi / 8 + i * pi / 4 for i in range(8)]; f8 = 1 / math.cos(pi / 8)
    for i in range(8):
        w_ = We[i]; v = w_ + pi / 4; a, b = [np.array([cx + 2.5 * math.cos(t), cy + 2.5 * math.sin(t)]) for t in (w_, v)]; B.stab((*a, 46.2), (*a, 54.8), .17, K, 8); B.dreh(*a, [(46.25, .28), (46.5, .28), (46.6, .17)], K, 8); B.dreh(*a, [(54.2, .17), (54.4, .28), (54.75, .28)], K, 8)
        [B.stab((*a, z), (*b, z), .04, K, 5) for z in (47.25, 46.5)]; [B.stab((*(a + (b - a) * t), 46.5), (*(a + (b - a) * t), 47.25), .025, K, 4) for t in np.linspace(.12, .88, 7)]
    for i in (0, 2, 4, 6):       # Lukenfenster im Fuß
        m_ = i * pi / 4 + pi / 4; G = Eb(B, (cx + 2.95 * math.cos(m_), cy + 2.95 * math.sin(m_)), (math.sin(m_), -math.cos(m_))); G.kasten(-.4, .4, -.3, .1, 44.75, 45.6, K); G.platte(sg.box(-.28, 44.87, .28, 45.48), .13, 'dark')
    g = lambda z: 1.25 - (z - 46.3) * .055; EC = ((1, 1), (-1, 1), (-1, -1), (1, -1)); LV = np.linspace(46.9, 54.2, 8)       # Gerüst nach oben enger
    for i, (a, b) in enumerate(EC):
        c_, e_ = EC[(i + 1) % 4]; B.stab((cx + a * g(46.3), cy + b * g(46.3), 46.3), (cx + a * g(54.8), cy + b * g(54.8), 54.8), .07, 'brz', 5)
        for k_, (z, zz) in enumerate(zip(LV, LV[1:])):
            p, p_, o_ = (cx + a * g(z), cy + b * g(z), z), (cx + c_ * g(z), cy + e_ * g(z), z), (cx + c_ * g(zz), cy + e_ * g(zz), zz); B.stab(p, p_, .045, 'brz', 4); B.stab(p, o_, .03, 'brz', 4) if k_ % 2 == 0 else B.stab(p_, (cx + a * g(zz), cy + b * g(zz), zz), .03, 'brz', 4)
    for k_, z in enumerate(LV[1:-1]):       # Glocken, unten groß, oben klein
        R = .42 - k_ * .045
        for i, (a, b) in enumerate(EC): x, y = cx + (a * .55 if k_ % 2 else a * .62 * (i % 2)), cy + (b * .55 if k_ % 2 else b * .62 * ((i + 1) % 2)); B.dreh(x, y, [(z - R * 1.7, R), (z - R * 1.45, R * .82), (z - R * .6, R * .6), (z - R * .2, R * .45), (z, .04)], 'brz', 8)
    [B.stab((cx - 1.2, cy + t, z), (cx + 1.2, cy + t, z), .04, 'brz', 4) for z in LV[1:-1] for t in (-.55, 0, .55)]; B.dreh(cx, cy, [(54.55, .02), (54.56, 2.75), (54.75, 2.85), (54.8, 3.2), (55., 3.25), (55.1, 3.1), (55.75, 1.65), (55.8, 1.5), (56.1, 1.5), (56.12, 1.42)], K, 8)
    B.dreh(cx, cy, [(56.1, 1.42)] + [(56.1 + 1.25 * math.sin(t), 1.42 * math.cos(t)) for t in np.linspace(.15, pi / 2 * .93, 9)] + [(57.5, .1)], K); [B.leiste([(cx + 1.44 * math.cos(t) * math.cos(w_), cy + 1.44 * math.cos(t) * math.sin(w_), 56.1 + 1.27 * math.sin(t)) for t in np.linspace(0, 1.4, 8)], .08, .05, K, (math.cos(w_) * .7, math.sin(w_) * .7, .7)) for w_ in We]
    B.dreh(cx, cy, [(57.3, .05), (57.45, .2), (57.6, .24), (57.75, .18), (57.85, .03)], 'gold'); B.kasten(cx - .05, cy - .05, 57.7, .1, .1, 2.3, 'gold'); B.kasten(cx - .05, cy - .6, 59., .1, 1.2, .1, 'gold')
    # ---- Innenhof: Pflaster mit Schattenlinie, Altar mit Kreuz, Figur „Demut“ ----
    B.f([(xW + 1, yS - 1, .06), (xE + .2, yS - 1, .06), (xE + .2, yN + 1, .06), (xW + 1, yN + 1, .06)], 'pave'); B.f([(xE - .2, 4., .06), (22.4, 3.8, .06), (24.7, 1.8, .06), (24.7, -1.6, .06), (22.4, -3.5, .06), (xE - .2, -3.6, .06)], 'pave')
    for i in range(5): a_, b_ = XX[i] + 1.2, XX[i + 1] + 1.2; b_ = min(b_, 18.); B.leiste([(a_, -1.6, .06), (b_, 2.6, .06)], .07, .03, 'ws'); B.leiste([(b_, 2.6, .06), (b_ - .2, -1.6, .06)], .07, .03, 'ws')
    B.kasten(16., -2., 0, 2.6, 4., .3, 'st'); B.kasten(16.8, -.9, .3, .9, 1.8, 1., 'dh'); B.kasten(16.7, -1., 1.3, 1.1, 2., .14, 'dh'); B.kasten(21.6, -.08, 0, .16, .16, 4.8, 'iron'); B.kasten(21.6, -.95, 3.5, .16, 1.9, .16, 'iron'); B.kasten(21.3, -.4, 0, .76, .8, .4, 'dh')
    B.kasten(-12.9, -7.4, .0, 1.3, 1.3, .8, 'be'); plastik(B, 'figur', -12.25, -6.75, .78, 2., (1, .3), 'st')
    for x, y in ((-6.5, -7.45), (-1.4, -7.45), (6., -7.45), (-6.5, 7.75), (0., 7.75), (5.2, 7.75)): B.kasten(x - 1., y - .22, .42, 2., .44, .12, 'dh', None, 'dh'); [B.kasten(x + v - .12, y - .18, 0, .24, .36, .44, 'dh') for v in (-.7, .7)]       # Steinbänke
