# Nikolaikapelle (Ruine, 13./14. Jh.): Grundriss/Höhen LGLN (Luftbild, Höhenmodell), Gliederung nach Fotos (Wikimedia Commons). Heutiger Zustand: gepflasterter Platz, kein Rasen; Grabdenkmäler an den Wänden
from modell import *
from modell import _bo
KIRCHE = 0; BLICK = -.7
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
def epitaph(E, x, z, w, h, art=0, e=0.):       # Grabdenkmal an der Wand: Rahmen, Schrifttafel, Gebälk, geschweifter Aufsatz (art 1: mit Seitenfiguren und Schutzdach)
    D, K = 'dq', 'dh'; E.kasten(x - w / 2 - .06, x + w / 2 + .06, e - .05, e + .24, z, z + h * .1, D); E.kasten(x - w / 2, x + w / 2, e - .05, e + .1, z + h * .09, z + h * .78, D); rand(E, sg.box(x - w * .3, z + h * .15, x + w * .3, z + h * .7), e + .13, e + .05, K)
    [E.linie([(x - w * .24, zz), (x + w * .24, zz)], e + .125, .02, .015, D) for zz in np.arange(z + h * .2, z + h * .67, .1)]
    for v in (-1, 1): E.kasten(x + v * w * .4 - w * .06, x + v * w * .4 + w * .06, e, e + .19, z + h * .1, z + h * .74, D)
    E.strang(x - w * .56, x + w * .56, [(e - .05, z + h * .73), (e + .2, z + h * .73), (e + .3, z + h * .78), (e + .3, z + h * .8), (e - .05, z + h * .82)], D); G = sg.Polygon([(x + a * w, z + h * b) for a, b in ((-.46, .81), (-.42, .87), (-.3, .88), (-.26, .95), (-.1, .96), (0, 1.), (.1, .96), (.26, .95), (.3, .88), (.42, .87), (.46, .81))]); rand(E, G, e + .14, e - .05, D); rand(E, sa.scale(sg.Point(x, z + h * .885).buffer(w * .14, 5), 1.25, 1.), e + .19, e + .1, K)
    if art: [plastik(E.B, 'figur', *E.P(x + v * (w * .5 + .22), e + .2, 0)[:2], z + h * .3, h * .3, E.n, D) for v in (-1, 1)]; [E.kasten(x + v * (w * .5 + .22) - .16, x + v * (w * .5 + .22) + .16, e - .05, e + .36, z + h * .27, z + h * .305, D) for v in (-1, 1)]; [fo(E.B, F, c, 'blei') for F, c in _dach(E, x, z + h * .9, w * .5 + .5, .55, e)]
def _dach(E, x, z, w, t, e):       # zwei geneigte Platten als Schutzdach
    r = []
    for v in (-1, 1):
        A = [np.array(E.P(x, e + q, z + .42 + d)) for q in (-.05, t) for d in (0, .07)]; C = [np.array(E.P(x + v * w, e + q, z + d)) for q in (-.05, t) for d in (0, .07)]; c = np.mean(A + C, 0); r += [([A[0], A[2], C[2], C[0]], c), ([A[1], A[3], C[3], C[1]], c), ([A[2], A[3], C[3], C[2]], c), ([C[0], C[1], C[3], C[2]], c), ([A[0], A[1], C[1], C[0]], c)]
    return r
def krone(B, C, a, i, z0, z1, mat, x0):       # Mauerabdeckung in einem Stück: a außen, i innen über den Mauerzug C, ab x0
    P = sg.Polygon(C); G = P.buffer(a, join_style='mitre').difference(P.buffer(-i, join_style='mitre')).intersection(sg.box(x0, -50, 90, 50)); [B.platte((0, 0, z), (1, 0, 0), (0, 1, 0), G, mat, 0., n) for z, n in ((z1, (0, 0, 1)), (z0, (0, 0, -1)))]
    for g in (G.geoms if hasattr(G, 'geoms') else [G]): R = list(sg.polygon.orient(g, 1.).exterior.coords); [B.f([(*q, z0), (*p, z0), (*p, z1), (*q, z1)], mat) for p, q in zip(R, R[1:])]
def bau(B):
    D, H, U = 'hs', 'sg', 'dq'; d = .8; r = 4.2; cx, cy = 2.5, .35; k = r * math.tan(pi / 8); xg = -.35; hz = 6.6
    SO = [(-.05, 0), (.22, 0), (.22, .5), (.1, .62), (-.05, .62)]; WA = [(-.05, 1.72), (.16, 1.74), (.18, 1.86), (-.05, 2.12)]
    # ---- Chor: fünf Seiten des Achtecks, offen, mit Fensterhöhlen ----
    C = [(xg + .1, cy + r), (cx + k, cy + r), (cx + r, cy + k), (cx + r, cy - k), (cx + k, cy - r), (xg + .1, cy - r)]
    for i, (a, b) in enumerate(zip(C, C[1:])):
        L = math.dist(a, b); E = Eb(B, np.mean([a, b], 0), np.array(b) - a); m = L * .13 if i == 0 else -L * .13 if i == 4 else 0; w, h = 1.6, 3.95; z = 2.15
        B.loch(a, b, 0, [(0, 0), (L, 0), (L, hz), (0, hz)], [oeff(L / 2 + m, z, w, h)], d, D); T = lambda G: sa.translate(G, m, z)
        rand(E, T(rest(w, h, False)), -.22, -.4, H); rand(E, T(sg.Polygon(_bo(w + .5, h + .28, 'g')).difference(sg.Polygon(_bo(w, h, 'g')))).intersection(sg.box(-9, z, 9, 9)), .07, -.05, H); rand(E, T(sg.Polygon(_bo(w + .5, h + .28, 'g')).difference(sg.Polygon(_bo(w, h, 'g')))).intersection(sg.box(-9, z, 9, 9)), -d + .02, -d - .06, 'rz2')
        x0, x1 = -L / 2 - (.09 if i else 0), L / 2 + (.09 if i < 4 else 0); E.strang(x0, x1, SO, U); E.strang(x0, x1, WA, H)
        E.strang(m - w / 2 - .1, m + w / 2 + .1, [(-d + .05, z - .12), (.14, z - .12), (.14, z - .04), (-d + .05, z + .08)], H)
    E = Eb(B, (C[2][0], (C[2][1] + C[3][1]) / 2), np.array(C[3]) - C[2]); E.kasten(-1.42, -.98, -.05, .05, 2.5, 3.05, 'dq'); E.kasten(-1.39, -1.01, 0., .065, 2.53, 3.02, 'ws')
    krone(B, [(-3., cy + r)] + C[1:-1] + [(-3., cy - r)], .13, d + .1, hz - .08, hz + .09, 'blei', xg + d - .05)
    for i, p in enumerate(C[1:-1]):
        n = np.array(p) - [cx, cy]; n /= np.linalg.norm(n); B.strebe(*p, n, .8, [(0, 2., 1.05), (2., 4.4, .8), (4.4, 5.7, .6)], D, H); G = Eb(B, p, (n[1], -n[0])); G.strang(-.5, .5, [(-.3, 0), (1.2, 0), (1.2, .5), (1.08, .62), (-.3, .62)], U); rand(G, sg.Polygon([(-.22, 3.), (.22, 3.), (.22, 3.9), (0, 4.2), (-.22, 3.9)]), .83, .7, 'dq' if i != 1 else 'dh')
        if i == 1: epitaph(G, 0, 2.55, .85, 1.75, 0, .8)
    # ---- Triumphbogenwand mit steilem Giebel ----
    q = 5.2; E = Eb(B, (xg, cy), (0, 1)); ga = [(-q, 5.), (-.2, 11.6), (.2, 11.6), (q, 5.)]; B.loch(E.P(-q, 0, 0)[:2], E.P(q, 0, 0)[:2], 0, [(0, 0), (2 * q, 0), (2 * q, 5.)] + [(q + x, z) for x, z in ga[::-1][1:3]] + [(0, 5.)], [oeff(q, 0, 4.1, 6.6), oeff(q, 8.5, .8, 1.9, 'r')], d, D)
    rand(E, band(ga, .1), .1, -d - .12, 'blei'); rand(E, sg.Polygon(_bo(4.0, 6.54, 'g')).difference(sg.Polygon(_bo(3.56, 6.28, 'g'))), .045, -d - .045, 'bk')
    BO = sg.Polygon(_bo(4.1, 6.6, 'g')); zahn = so.unary_union([sg.box(v * 2.05 if v > 0 else -2.05 - w_, z_, 2.05 + w_ if v > 0 else -2.05, z_ + .3) for v in (-1, 1) for i in range(14) for z_, w_ in [(.32 * i + .02 * (i == 0), (.26, .42, .3, .5)[(i * 3 + (v > 0)) % 4])]]); [rand(E, zahn.buffer(.012, join_style='mitre').difference(BO.buffer(.004)), e0, e1, 'bk') for e0, e1 in ((.03, -.05), (-d + .05, -d - .03))]      # Ziegelpfeiler, in das Bruchsteinmauerwerk verzahnt
    rand(E, sg.Polygon([(-2.85, 4.62), (-2.62, 5.5), (-2.7, 5.75), (-2.3, 6.2), (-1.75, 6.95), (-1.5, 7.05), (-.95, 7.7), (-.3, 8.15), (.45, 8.1), (.8, 7.75), (1.5, 7.2), (1.62, 6.95), (2.2, 6.45), (2.3, 6.1), (2.66, 5.6), (2.55, 5.2), (2.8, 4.62)]).difference(BO.buffer(.02)), .022, -.05, 'pl')       # glattes Putzfeld um den Bogen (nur Westseite)
    rand(E, sg.box(-.44, 9.75, .44, 10.44).difference(so.unary_union([sg.Point(x, z).buffer(.15, 4) for x, z in ((-.12, 9.98), (.12, 9.98), (0, 10.18))])), -.2, -.4, 'dq')
    t = E.P(0, -d / 2, 0)[:2]; B.dreh(*t, [(11.6, .22), (12.05, .16), (12.1, .1), (12.9, .07)], H, 6); B.kasten(t[0] - .06, t[1] - .24, 12.5, .12, .48, .12, H)
    epitaph(E, -3.35, .3, 1.05, 2.9); epitaph(E, 3.5, .3, 1.2, 2.8)
    # ---- Reste des Langhauses: Nordwand mit Fenster, Südwand als Stumpf ----
    yn = cy - q; E = Eb(B, (-3.2, yn), (-1, 0)); l = 2.9; W = [(0, 0), (5.8, 0), (5.95, .9), (5.75, 1.9), (5.9, 3.), (5.7, 4.1), (5.75, 4.75), (4.9, 4.9), (3.4, 4.85), (1.6, 4.95), (0, 5.)]; B.loch((-.3, yn), (-6.1, yn), 0, W, [oeff(3.6, 1.6, 1.3, 2.7, 's')], .85, D)
    f = 3.6 - l; rand(E, band([(x - l, z) for x, z in W[6:][::-1]], .07), .08, -.93, 'blei'); G = sg.Polygon(_bo(1.8, 2.95, 's')).difference(sg.Polygon(_bo(1.3, 2.7, 's'))).intersection(sg.box(-2, 0, 2, 4)); rand(E, sa.translate(G, f, 1.6), .07, -.05, 'dh'); rand(E, sa.translate(G, f, 1.6), -.82, -.9, 'rz2'); E.strang(f - .95, f + .95, [(-.9, 1.45), (.14, 1.45), (.14, 1.55), (-.9, 1.66)], 'dh'); E.strang(-l + .1, l, [(-.05, 0), (.16, 0), (.16, .4), (-.05, .55)], U)
    rand(E, sg.Polygon([(f + .66, 1.62), (f + .08, 1.62), (f + .12, 2.3), (f + .02, 2.9), (f + .1, 3.5), (f + .06, 4.4), (f + .66, 4.4)]).intersection(sa.translate(sg.Polygon(_bo(1.32, 2.72, 's')), f, 1.6)), -.28, -.62, 'bk')
    epitaph(E, f - 1.75, .8, 1., 2.6); epitaph(E, f + 1.55, 1.3, .95, 2.4); ys = cy + q; E = Eb(B, (-1.55, ys), (1, 0)); W = [(0, 0), (2.5, 0), (2.5, 5.), (1.4, 4.9), (.55, 4.7), (.3, 3.9), (.42, 2.6), (.05, 1.4), (.12, .7)]; B.loch((-2.8, ys), (-.3, ys), 0, W, [], .85, D); rand(E, band([(x - 1.25, z) for x, z in W[2:5]], .07), .08, -.93, 'blei'); epitaph(E, .1, .5, 1.35, 3.5, 1)
    # ---- Boden: Schotter in der Kapelle, Schwelle zum Platz ----
    B.f([(-6., yn + .4, .05), (-2.6, ys - .4, .05), (cx + 1.5, cy + 3.7, .05), (cx + 3.7, cy + 1.5, .05), (cx + 3.7, cy - 1.5, .05), (cx + 1.5, cy - 3.7, .05), (-.2, cy - 4.4, .05)], 'schotter'); balken(B, (-6.15, yn + .2, 0), (-2.75, ys - .1, 0), (.32, -.12, 0), (0, 0, .2), 'dh'); B.kasten(xg - .35, cy - 1.75, 0, .4, 3.5, .16, 'dh')
