# Aegidienkirche (1347, Turm 1717): Ruine und Mahnmal, Mauern mit offenen Fenstern, kein Dach; Grundriss/Höhen LGLN (Luftbild, Höhenmodell), Gliederung nach Fotos (Wikimedia Commons)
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
    D, H, W = 'hs', 'sg', 'rs'; yS, yN = 9.6, -9.2; xW, xE = -15.2, 18.6; d = 1.15; L = xE - xW; XX = [xW, -8.1, -2.2, 4.3, 11.2, xE]; zv = 11.6
    SOCK = [(-.05, .85), (.2, .85), (.2, .98), (-.05, 1.25)]; KAFF = [(-.05, 2.3), (.2, 2.3), (.2, 2.42), (-.05, 2.65)]
    def lang(s):       # Langwand: je Joch ein Giebel (Höhen aus dem Höhenmodell), Spitzbogenfenster mit Resten vom Maßwerk
        hz = [18.9, 18.6, 17.5, 18.2, 19.4] if s > 0 else [18.4, 18., 17.8, 18.9, 19.]; y0 = yS if s > 0 else yN; E = Eb(B, ((xW + xE) / 2, y0), (s, 0)); f = lambda x: (x - (xW + xE) / 2) * s; Z = []; F = []
        for i in range(5): Z += [(f(XX[i]), zv), (f((XX[i] + XX[i + 1]) / 2), hz[i])]
        Z.append((f(xE), zv)); Z = Z if s > 0 else Z[::-1]; o = [(0, 0), (L, 0)] + [(x + L / 2, z) for x, z in Z[::-1]]; tor = 1 if s > 0 else 3
        J = [((XX[i] + XX[i + 1]) / 2, (5.6, 5.8) if i == tor else (3., 8.6)) for i in range(5)]
        for i, (x, (z, h)) in enumerate(J): F += [oeff(f(x) + L / 2, z, 2.5, h), oeff(f(x) + L / 2, 13.2, .7, 1.7)] + ([oeff(f(x) + L / 2, 0, 1.8, 3.6)] if i == tor else [])
        B.loch(E.P(-L / 2, 0, 0)[:2], E.P(L / 2, 0, 0)[:2], 0, o, F, d, D); rand(E, band([(x, z + .02) for x, z in Z], .13), .14, -d - .14, 'blei')
        for i, (x, (z, h)) in enumerate(J):
            rand(E, sa.translate(rest(2.5, h, i in (0, 3)), f(x), z), -.4, -.62, H); G = sg.Polygon(_bo(2.94, h + .24, 'g')).difference(sg.Polygon(_bo(2.5, h, 'g'))).difference(sg.box(-3, -1, 3, 0)); rand(E, sa.translate(G, f(x), z), .1, -.05, H); E.strang(f(x) - 1.5, f(x) + 1.5, [(-.05, z - .22), (.2, z - .22), (.2, z - .1), (-.05, z + .06)], H)
            if i == tor: G = sg.Polygon(_bo(2.5, 3.95, 'g')).difference(sg.Polygon(_bo(1.8, 3.6, 'g'))); rand(E, sa.translate(G, f(x), 0), .16, -.05, H); G = sg.Polygon(_bo(2., 3.7, 'g')).difference(sg.Polygon(_bo(1.45, 3.36, 'g'))); rand(E, sa.translate(G, f(x), 0), -.3, -.7, H); E.kasten(f(x) - 1.15, f(x) + 1.15, -d, .45, 0, .14, 'dh')
            a, b = sorted((f(XX[i]), f(XX[i + 1]))); g = [(a, f(x) - 1.25), (f(x) + 1.25, b)] if i == tor else [(a, b)]
            for u0, u1 in g: E.strang(u0, u1, SOCK, H); E.strang(u0, u1, KAFF, H)
        for x in XX[1:-1]: B.strebe(x, y0, (0, s), .95, [(0, 4., 1.5), (4., 9.8, 1.)], D, H)
        for x, v in ((xW + .5, 0), (xE - .5, 0)): B.strebe(x, y0, (0, s), .95, [(0, 4., 1.5), (4., 9.8, 1.)], D, H)
    lang(1); lang(-1)
    # Ostseite: Stirnwände und fünfseitiger Chor ohne Dach
    for a, b, o in (((xE, yS), (xE, 4.6), [(0, 0), (5., 0), (5., 12.6), (2.6, 15.4), (0, 11.4)]), ((xE, -4.2), (xE, yN), [(0, 0), (5., 0), (5., 11.4), (2.4, 14.6), (0, 12.6)])):
        E = Eb(B, np.mean([a, b], 0), np.array(b) - a); B.loch(a, b, 0, o, [oeff(2.5, 3., 1.7, 7.)], d, D); rand(E, band([(x - 2.5, z + .02) for x, z in o[2:]], .13), .13, -d - .13, 'blei'); rand(E, sa.translate(rest(1.7, 7., True), 0, 3.), -.4, -.6, H); rand(E, sa.translate(sg.Polygon(_bo(2.1, 7.22, 'g')).difference(sg.Polygon(_bo(1.7, 7., 'g'))), 0, 3.), .1, -.05, H); E.strang(-2.5, 2.5, SOCK, H); E.strang(-2.5, 2.5, KAFF, H)
    CH = [(xE - .3, 4.6), (22.6, 4.4), (25.4, 2.), (25.4, -1.8), (22.6, -4.1), (xE - .3, -4.2)]
    for i, (a, b) in enumerate(zip(CH, CH[1:])):
        l = math.dist(a, b); E = Eb(B, np.mean([a, b], 0), np.array(b) - a); B.loch(a, b, 0, [(0, 0), (l, 0), (l, 12.3), (0, 12.3)], [oeff(l / 2, 3.1, 1.8, 7.5)], .9, D); rand(E, sa.translate(rest(1.8, 7.5, True), 0, 3.1), -.35, -.55, H); rand(E, sa.translate(sg.Polygon(_bo(2.2, 7.72, 'g')).difference(sg.Polygon(_bo(1.8, 7.5, 'g'))), 0, 3.1), .1, -.05, H)
        x0, x1 = -l / 2 - (.09 if i else 0), l / 2 + (.09 if i < 4 else 0); [E.strang(x0, x1, p, H) for p in (SOCK, KAFF)]
    krone(B, [(15., 4.6)] + CH[1:-1] + [(15., -4.2)], .2, 1., 12.15, 12.45, H, xE - .25)
    for p in CH[1:-1]: B.strebe(*p, np.array(p) - [20., 0], .9, [(0, 4., 1.4), (4., 10., .9)], D, H)
    # ---- Westwand mit geschwungenen Schultern, innen Tür, Empore und Fenster zum Turm ----
    cx, cy, h = -20.4, .1, 5.7; a, b = (xW + .1, yN), (xW + .1, yS); w = yS - yN; k = 10; m = cy - yN; sh = [(m - 5.9 - 3.4 * (1 - math.sin(t)), 16. + 10.4 * (1 - math.cos(t))) for t in np.linspace(0, pi / 2, k)]
    P = [(0, 0), (w, 0), (w, 16.)] + [(2 * m - x, z) for x, z in sh if 2 * m - x < w - .05] + [(x, z) for x, z in sh[::-1] if x > .05] + [(0, 16.)]; B.loch(a, b, 0, P, [oeff(m, .02, 2.2, 3.2, 'r'), oeff(m, 6.4, 3.4, 4.6, 'b'), oeff(m, 13.4, 1.3, 2.5, 'r')], 1.2, D)
    E = Eb(B, (xW + .1, cy), (0, 1)); G = sg.Polygon([(x - m, z) for x, z in P]); rand(E, band([(x - m, z) for x, z in [(0, 16.)] + sh if x > -.01], .14).intersection(sg.box(-m, 0, 0, 27)), .14, -1.34, 'blei'); rand(E, band([(w - m, 16.)] + [(m - x, z) for x, z in sh if m - x < w - m - .05], .14).intersection(sg.box(0, 0, w - m, 27)), .14, -1.34, 'blei'); [E.strang(x0, x1, [(-.05, 15.3), (.3, 15.5), (.34, 15.7), (-.05, 15.86)], H) for x0, x1 in ((-m, -5.6), (5.6, w - m))]
    [E.strang(x0, x1, SOCK, H) for x0, x1 in ((-m, -5.6), (5.6, w - m))]; I = Eb(B, (xW + 1.3, cy), (0, -1)); rand(I, sa.translate(sg.Polygon(_bo(1.1, 2.1, 'b')), -4.6, 0), .05, -.05, 'sd'); rand(I, sg.box(-1.4, 0, 1.4, 3.5).difference(sg.box(-1.1, -.1, 1.1, 3.22)), .1, -.05, H); I.linie([(-1.7, 7.4), (1.7, 7.4)], -.4, .08, .08, 'iron'); [B.stab(I.P(x, -.35, 6.4), I.P(x, -.35, 7.4), .025, 'iron', 5) for x in np.linspace(-1.5, 1.5, 9)]
    # ---- Turm (dunkler Sandstein) ----
    E4 = lambda q: [(cx - q, cy + q), (cx + q, cy + q), (cx + q, cy - q), (cx - q, cy - q)]; Nn = ((0, 1), (1, 0), (0, -1), (-1, 0)); ring = lambda q, *S: [B.prisma([(min(x, cx + h - .1) if z0 < 20 else x, y) for x, y in E4(q + a_)], z0, z1, H if mm is None else mm, None, H) for z0, z1, a_, mm in S]
    def t1(i, l):
        m = l / 2; t = [auf(v, z, 1.3 - (j % 2) * .45, .55, 'dh') for v in (.65, l - .65) for j, z in enumerate(np.arange(1.6, 25.6, .78))]
        if i == 1: return [auf(m, 0, 2.6, 3.4, 'dark'), auf(m, 6.2, 3.8, 5., 'dark', 'b'), auf(m, 13.2, 1.6, 2.9, 'dark')]
        t += [auf(m, 11.2, 2., 5.2, 'sd', 'b'), bogen(m, 11.2, 2., 5.2, .3), auf(m, 10.8, 3., .35, H), auf(m, 16.7, .5, .7, H)] if i == 3 else [fen(m, 12., 1.1, 3.2, 'b', 2, 3, lit='off'), bogen(m, 11.9, 1.1, 3.3, .25)]
        return t + [lam(m, 20.6, 1.1, 2., 'r'), auf(m, 20.3, 1.7, .25, H)]
    [B.wand(E4(h)[i], E4(h)[(i + 1) % 4], 0, 26.4, W, t1(i, 2 * h)) for i in (0, 1, 2)]; O = pfad(2.6, 3.9, 5.2, (0.,), 8); B.wand(E4(h)[3], E4(h)[0], 0, 26.4, W, t1(3, 2 * h), [(0, 0), (2 * h, 0), (2 * h, 26.4)] + [(h + x, 26.4 - z) for x, z in O[::-1]] + [(0, 26.4)])
    ring(h, (9.3, 9.5, .2, None), (9.5, 9.66, .3, None), (18.3, 18.46, .2, None), (18.46, 18.6, .3, None), (25.9, 26.2, .15, None), (26.2, 26.6, .4, None), (26.6, 27., .7, None), (27., 27.5, .95, None), (27.5, 28.1, .4, None))
    V = Eb(B, (cx - h, cy), (0, 1)); [G_.strang(u0, u1, SOCK, H) for G_, g in ((V, ((-h - .2, -2.1), (2.1, h + .2))), (Eb(B, (cx, cy + h), (1, 0)), ((-h - .2, h),)), (Eb(B, (cx, cy - h), (-1, 0)), ((-h, h + .2),))) for u0, u1 in g]
    # Westportal: gestuftes Rundbogengewände, zweiflügelige Tür, Pilaster mit Gebälk
    trichter(V, [(.0, 2.6, 3.9, 5.2), (-.25, 2.6, 3.9, 5.2), (-.26, 2.3, 3.9, 5.05), (-.5, 2.3, 3.9, 5.05), (-.51, 2., 3.9, 4.9), (-.8, 2., 3.9, 4.9)], lambda i, j, q: 'dh', (0.,), 8); V.platte(sg.box(-1.1, 0, 1.1, 5.), -.74, 'holz'); V.kasten(-1.05, 1.05, -.78, -.62, 3.5, 3.68, 'holz'); V.linie([(0, .3), (0, 3.5)], -.74, .1, .06, 'holz'); [V.linie([(v * .5 - .3, z0), (v * .5 + .3, z0), (v * .5 + .3, z1), (v * .5 - .3, z1)], -.74, .07, .05, 'holz', True) for v in (-1, 1) for z0, z1 in ((.55, 1.4), (1.65, 3.2))]; V.kasten(.1, .16, -.74, -.62, 1.4, 1.65, 'iron')
    [V.linie([(0, 3.7), (1. * math.sin(t), 3.7 + 1.1 * math.cos(t))], -.74, .06, .05, 'holz') for t in (-1., -.5, 0, .5, 1.)]
    for v in (-1, 1): x = 1.72 * v; V.kasten(x - .36, x + .36, -.05, .3, 0, 1.1, 'dh'); V.kasten(x - .28, x + .28, -.05, .2, 1.05, 5., 'dh'); V.kasten(x - .36, x + .36, -.05, .28, 4.95, 5.25, 'dh')
    V.kasten(-2.15, 2.15, -.05, .22, 5.25, 5.65, 'dh'); V.strang(-2.35, 2.35, [(-.05, 5.65), (.3, 5.65), (.5, 5.85), (.5, 5.98), (-.05, 6.1)], H); V.kasten(-.2, .2, -.05, .24, 4.98, 5.4, H); [V.kasten(-1.9 - .3 * k, 1.9 + .3 * k, -.8, .75 + .32 * k - .32, 0, .28 - .14 * k, 'dh') for k in (0, 1)]
    q = h - .9; B.zug(E4(q), 28., 36.4, W, lambda i, l: [auf(v, 28.7, .95, 7., 'dh') for v in (.75, 2.2, l - 2.2, l - .75)] + [lam(l / 2, 30.2, 1.9, 4.5, 'b'), bogen(l / 2, 30.1, 1.9, 4.6, .3), auf(l / 2, 29.7, 2.9, .3, H), auf(l / 2, 34.85, .45, .6, H)]); ring(q, (28., 28.5, .25, None), (35.75, 36., .15, None), (36.3, 36.6, .3, None), (36.6, 36.9, .55, None), (36.9, 37.3, .75, None))
    q = h - 1.5; B.zug(E4(q), 37.2, 43.4, W, lambda i, l: [auf(v, 37.9, .8, 4.9, 'dh') for v in (.5, l - .5)] + [lam(l / 2, 37.95, .55, .6, 'r')]); ring(q, (37.2, 37.8, .2, None), (43., 43.25, .15, None), (43.25, 43.5, .45, None), (43.5, 43.8, .65, None)); B.balustrade(E4(q + .35), 43.8, 1., H, .62)
    for nn in Nn: n = (*nn, 0); G = Eb(B, (cx + nn[0] * q, cy + nn[1] * q), (nn[1], -nn[0])); rand(G, sg.Point(0, 40.7).buffer(1.75, 8), .06, -.05, 'uhrd'); G.linie([(1.72 * math.cos(t), 40.7 + 1.72 * math.sin(t)) for t in np.linspace(0, 2 * pi, 33)[:-1]], .05, .1, .07, 'gold', True); ziffern(B, G.P(0, .06, 40.7), n, 1.5)
    # ---- offene Laterne (Kupfer): Kegelfuß, acht Doppelstützen, Wendeltreppe, flache Haube mit Kreuz ----
    K = 'cu'; B.dreh(cx, cy, [(43.8, 3.75), (44.2, 3.6), (45.7, 2.95), (45.75, 3.15), (46., 3.15), (46.02, .3)], K, 8)
    for i in range(8):
        w_ = pi / 8 + i * pi / 4
        for r, g in ((2.7, .19), (2.05, .11)): x, y = cx + r * math.cos(w_), cy + r * math.sin(w_); B.stab((x, y, 45.9), (x, y, 53.4), g, K); B.dreh(x, y, [(45.95, g * 1.7), (46.35, g * 1.7), (46.45, g)], K, 8); B.dreh(x, y, [(52.8, g), (53., g * 1.7), (53.3, g * 1.7)], K, 8)
        v = w_ + pi / 4; A = [np.array([cx + 2.7 * math.cos(t), cy + 2.7 * math.sin(t)]) for t in (w_, v)]; [B.stab((*A[0], z), (*A[1], z), .04, K, 5) for z in (47.1, 46.6)]
    B.stab((cx, cy, 45.9), (cx, cy, 53.4), .14, 'iron', 8)
    for i in range(44): t = i * .42; z = 46.1 + i * .16; B.f([(cx + r * math.cos(u), cy + r * math.sin(u), z) for r, u in ((.1, t), (1.15, t), (1.15, t + .46), (.1, t + .46))], 'iron'); B.f([(cx + r * math.cos(u), cy + r * math.sin(u), z - .04) for r, u in ((.1, t), (1.15, t), (1.15, t + .46), (.1, t + .46))][::-1], 'iron'); B.stab((cx + 1.15 * math.cos(t), cy + 1.15 * math.sin(t), z + .9), (cx + 1.15 * math.cos(t + .42), cy + 1.15 * math.sin(t + .42), z + 1.06), .035, 'iron', 4) if i < 40 else 0
    B.dreh(cx, cy, [(53.2, .2), (53.21, 2.95), (53.45, 3.05), (53.6, 3.45), (53.95, 3.5), (54.1, 3.2), (54.9, 2.8), (55.7, 1.9), (56.2, .9), (56.5, .45), (57., .35), (57.3, .1)], K, 8); B.dreh(cx, cy, [(57.1, .05), (57.25, .25), (57.45, .3), (57.65, .22), (57.8, .03)], 'gold'); B.kasten(cx - .05, cy - .05, 57.6, .1, .1, 2.4, 'gold'); B.kasten(cx - .05, cy - .6, 59., .1, 1.2, .1, 'gold')
    # ---- Innenhof: Pflaster mit Schattenlinie, Altar mit Kreuz, Figur „Demut“ ----
    B.f([(xW + 1, yS - 1, .06), (xE + .2, yS - 1, .06), (xE + .2, yN + 1, .06), (xW + 1, yN + 1, .06)], 'pave'); B.f([(xE - .2, 4., .06), (22.4, 3.8, .06), (24.7, 1.8, .06), (24.7, -1.6, .06), (22.4, -3.5, .06), (xE - .2, -3.6, .06)], 'pave')
    for i in range(5): a_, b_ = XX[i] + 1.2, XX[i + 1] + 1.2; b_ = min(b_, 18.); B.leiste([(a_, -1.6, .06), (b_, 2.6, .06)], .07, .03, 'ws'); B.leiste([(b_, 2.6, .06), (b_ - .2, -1.6, .06)], .07, .03, 'ws')
    B.kasten(16., -2., 0, 2.6, 4., .3, 'st'); B.kasten(16.8, -.9, .3, .9, 1.8, 1., 'dh'); B.kasten(16.7, -1., 1.3, 1.1, 2., .14, 'dh'); B.kasten(21.6, -.08, 0, .16, .16, 4.8, 'iron'); B.kasten(21.6, -.95, 3.5, .16, 1.9, .16, 'iron'); B.kasten(21.3, -.4, 0, .76, .8, .4, 'dh')
    B.kasten(-12., -5.2, .0, .9, .9, 1.05, 'dh'); plastik(B, 'figur', -11.55, -4.75, 1.03, 2., (1, .3), 'dh')
