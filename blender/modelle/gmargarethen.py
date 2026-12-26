# Margarethenkirche Gehrden (Turm 13. Jh., Langhaus gotisch, Südschiff 1909): Grundriss OSM, Höhen und Dachformen LGLN (LoD2, DOM1, Luftbild), Gliederung nach Fotos (Wikimedia Commons, gehrdener-ansichten.de)
# Ohne Foto-Beleg: Ostgiebel mit Fenster, Ostwand der Sakristei, Nordfenster östlich der Sakristei (nur halb sichtbar), oberer Teil der Turmnordseite
from modell import *
from modell import _bo
KIRCHE = 1; BLICK = 3.9
T, N, Q, P, D, K, G, S = 'rst', 'rst', 'hs', 'plg', 'tl', 'kbr', 'dh', 'sb'       # Turm, Langhaus, Südschiff, Giebelputz, Ziegel, Dachreiter, dunkler Werkstein, Gewände
X0, X1, YN, YS = -16.9, -7., -7.3, 3.9; YM = (YN + YS) / 2; ZT, ZF = 17., 24.4; ZU, ZO = 4.95, 10.3       # Friese
# ---- Helfer ----
class Eb:       # senkrechte Ebene: Mitte p, u nach rechts (von außen gesehen), n nach außen; P(x, e, z)
    def __init__(s, B, p, u): s.B = B; s.p = np.array(p, float); s.u = np.array(u, float) / np.linalg.norm(u); s.n = np.array([-s.u[1], s.u[0]]); s.N = (*s.n, 0)
    def P(s, x, e, z): return (*(s.p + s.u * x + s.n * e), z)
    def platte(s, F, e, mat): s.B.platte(s.P(0, e, 0), (*s.u, 0), (0, 0, 1), F, mat, 0., s.N)
    def linie(s, L, e, w, h, mat, zu=False): s.B.leiste([s.P(x, e, z) for x, z in L], w, h, mat, s.N, zu)
    def strang(s, x0, x1, prof, mat): A, C = [[s.P(x, e, z) for e, z in prof] for x in (x0, x1)]; koerper(s.B, A, C, mat)
    def kasten(s, x0, x1, e0, e1, z0, z1, mat): s.strang(x0, x1, [(e0, z0), (e1, z0), (e1, z1), (e0, z1)], mat)
def tafel(E, F, e0, e1, mat):       # Platte mit Dicke, beliebiger Umriss
    E.platte(F, e1, mat); g = sg.polygon.orient(F, 1.)
    for R in (g.exterior, *g.interiors):
        C = list(R.coords)
        for p, q in zip(C, C[1:]): d = np.array([q[1] - p[1], p[0] - q[0]]); V = [np.array(E.P(*t)) for t in ((p[0], e0, p[1]), (q[0], e0, q[1]), (q[0], e1, q[1]), (p[0], e1, p[1]))]; o = np.array(E.P(p[0] + d[0], e0, p[1] + d[1])) - V[0]; n = np.cross(V[1] - V[0], V[2] - V[0]); E.B.f([tuple(v) for v in (V if n @ o < 0 else V[::-1])], mat)
def rohr(E, R, e, r, mat, n=8):       # Rundstab entlang eines Bogens in der Wandebene, ohne Fugen an den Knicken
    R = [np.array(p, float) for p in R]; k = len(R); T_ = [R[min(i + 1, k - 1)] - R[max(i - 1, 0)] for i in range(k)]; Z = [[E.P(p[0] - t[1] / np.hypot(*t) * r * math.cos(a), e + r * math.sin(a), p[1] + t[0] / np.hypot(*t) * r * math.cos(a)) for a in np.arange(n) * 2 * pi / n] for p, t in zip(R, T_)]
    for A, C in zip(Z, Z[1:]): c = np.mean(A + C, 0); [fo(E.B, [A[i], C[i], C[(i + 1) % n], A[(i + 1) % n]], c, mat) for i in range(n)]
def oeffnung(u, z, w, h, art): return [{'c': 'lv', 's': [{'p': [(u + x, z + y) for x, y in _bo(w, h, art)]}]}]
def blatt(E, x, z, w, h, art, zwei):       # Türblatt in der Öffnung, Füllungen und kleine Scheiben
    e = -min(.5, w * .3) + .13; tafel(E, sg.Polygon([(x + a, z + b) for a, b in _bo(w + .04, h + .02, art)]), e - .05, e, 'holz'); k = w / 4 if zwei else 0; b = w * (.17 if zwei else .34)
    for s in ((-1, 1) if zwei else (0,)): c = x + s * k; E.kasten(c - b, c + b, e - .01, e + .03, z + .18, z + h * .46, 'hb'); E.kasten(c - b, c + b, e - .01, e + .03, z + h * .52, z + h * .72, 'hb'); [E.kasten(c + q - .06, c + q + .06, e + .02, e + .045, z + h * .55, z + h * .68, 'glh') for q in ((0,) if zwei else (-.12, .12))]
    zwei and E.kasten(x - .03, x + .03, e - .01, e + .045, z + .02, z + h * (.9 if art == 'g' else .98), 'holz')
def fo(B, F, c, mat):       # Fläche eines konvexen Körpers mit Mitte c, Vorderseite außen
    F = [np.array(p, float) for p in F]; n = sum(np.cross(F[a] - F[0], F[a + 1] - F[0]) for a in range(1, len(F) - 1)); B.f([tuple(q) for q in (F if n @ (np.mean(F, 0) - c) < 0 else F[::-1])], mat)
def koerper(B, A, C, mat): c = np.mean(A + C, 0); k = len(A); fo(B, A, c, mat); fo(B, C, c, mat); [fo(B, [A[i], C[i], C[(i + 1) % k], A[(i + 1) % k]], c, mat) for i in range(k)]      # konvexer Körper zwischen zwei gleichen Umrissen
def balken(B, p, q, a, b, mat): p, q, a, b = (np.array(t, float) for t in (p, q, a, b)); V = [p, p + a, p + a + b, p + b]; koerper(B, V, [v + q - p for v in V], mat)
def zug(B, W, prof, mat):       # Profil [(Ausladung, z)…] von unten nach oben, auf Gehrung um die Ecken geführt; W = Mauerflucht, außen rechts wie bei wand()
    W = [np.array(p, float) for p in W]; u = [(b - a) / math.dist(a, b) for a, b in zip(W, W[1:])]; n = [np.array([-t[1], t[0]]) for t in u]; n = [n[0]] + [(a + b) / (1 + a @ b) for a, b in zip(n, n[1:])] + [n[-1]]
    R = [[(*(p + m * e), z) for e, z in prof] for p, m in zip(W, n)]
    for A, C in zip(R, R[1:]): c = np.mean(A + C, 0); [fo(B, [A[i], C[i], C[i + 1], A[i + 1]], c, mat) for i in range(len(prof) - 1)]
    for A, C in ((R[0], R[1]), (R[-1], R[-2])): fo(B, A, np.mean(C, 0), mat)
def pfad(w, zk, zs, beine=(0.,), k=7):      # Spitzbogen: Weite w, Kämpfer zk, Scheitel zs
    a, s = w / 2, zs - zk; r = (a * a + s * s) / 2 / a; t = math.asin(min(1, s / r)); R = [(a - r + r * math.cos(t * i / k), zk + r * math.sin(t * i / k)) for i in range(k + 1)]; R[-1] = (0., zs); L = [(-x, z) for x, z in R]
    return [(-a, z) for z in beine] + L + R[::-1][1:] + [(a, z) for z in beine[::-1]]
def fenster(u, z, w, h, n=2, k=.42): return auf(u, z - .02, w + k, h + k * .55, S, 'g') + drei(u, z, w, h) + auf(u, z - .3, w + k + .2, .27, G)
def drei(u, z, w, h):       # drei Bahnen, die mittlere läuft bis in den Bogen
    o = sg.Polygon(_bo(w, h, 'g')); zb = lambda x: max(c[1] for c in o.intersection(sg.LineString([(x, -1), (x, h + 1)])).coords); e = w / 3; k = h * .72; S_ = []
    for s in (-1, 1):
        S_.append({'z': False, 'p': [(u + s * e / 2, z), (u + s * e / 2, z + zb(s * e / 2))]}); a = _bo(e, e, 'g')[2:]; S_.append({'z': False, 'p': [(u + s * e + x, z + k + (y - a[0][1])) for x, y in a]})
    return fen(u, z, w, h, 'g', 1, 1, S, None) + [{'c': 'mul r:sf', 'b': .045, 's': [{'z': False, 'p': [(u - w / 2, z + q), (u + w / 2, z + q)]} for q in np.arange(.8, k, .8)]}, {'c': f'mul r:{S}', 'b': .13, 's': S_}]
def paarfenster(u, z=1.6, w=.72, h=4.5, e=1.06): return [t for s in (-1, 1) for t in auf(u + s * e / 2, z, w + (.34 if s < 0 else .33), h + .17, S, 'g') + fen(u + s * e / 2, z + .02, w, h, 'g', 1, 5, 'sf', None, .05)] + auf(u, z - .28, 2 * e + .3, .25, G)      # gekuppelte Lanzetten der Nordseite
# ---- Turm ----
def zwilling(u, z=13., w=.66, h=2.15, e=1.02):       # Zwillingsfenster der Glockenstube: über der Mittelsäule durchgehend offen
    r = w / 2; k = z + h - r - .02; A = lambda c: [(c + r * math.cos(t), k + r * math.sin(t)) for t in np.linspace(0, pi, 10)]
    return [{'c': 'lv', 's': [{'p': [(u - e / 2 - r, z), (u + e / 2 + r, z)] + A(u + e / 2) + A(u - e / 2)}]}] + [{'c': 'mul r:holz', 'b': .16, 's': [{'z': False, 'p': [(u + s * e / 2 - r, z + y), (u + s * e / 2 + r, z + y)]} for s in (-1, 1) for y in (.35, .72, 1.09)]}] + auf(u, z - .2, e + w + .2, .18, G)
def saeulchen(B, E, x, z=13.):
    p = E.P(x, -.2, 0)[:2]; E.kasten(x - .15, x + .15, -.36, -.04, z, z + .14, S); B.dreh(*p, [(z + .14, .13), (z + .2, .12), (z + .24, .085), (z + 1.15, .08), (z + 1.2, .1), (z + 1.4, .17)], S, 10); E.kasten(x - .175, x + .175, -.42, -.03, z + 1.4, z + 1.95, T)
def einzel(u, z=13., w=.66, h=2.15): return lam(u, z, w, h, 'b') + auf(u, z - .2, w + .2, .18, G)
def fries(z, u0, u1, w=.6, h=.42):       # Bogenfries als eine Platte mit bogig ausgeschnittener Unterkante
    n = max(1, round((u1 - u0) / w)); w = (u1 - u0) / n; p = [(u1, z), (u1, z + h + .16), (u0, z + h + .16), (u0, z)]
    for i in range(n): c = u0 + w * (i + .5); r = w * .39; p += [(c + r * math.cos(t), z + .06 + (h - .06) * math.sin(t)) for t in np.linspace(pi, 0, 7)] + ([(c + w / 2, z)] if i < n - 1 else [])
    return [{'c': T, 's': [{'p': p}]}]
def lis(u, z0, z1, w=.5): return auf(u, z0, w, z1 - z0, G)
def turm(B):
    L = YS - YN; m = L / 2; l = X1 - X0; E = Eb(B, (X0, YM), (0, 1)); fr = lambda z, a, b: fries(z - .56, a, b)
    nut = [(m + x, ZT - z) for x, z in ((-1.6, 0), (-1.6, 5.95), (1.6, 5.95), (1.6, 0))]; F = [(0, 0), (L, 0), (L, ZT)] + nut[::-1] + [(0, ZT)]
    B.wand((X0, YN), (X0, YS), 0, ZT, T, [fr(ZU, .4, m - 1.6), fr(ZU, m + 1.6, L - .4), fr(ZO, .4, m), fr(ZO, m, L - .4), lis(.25, 1., ZO + .3), lis(L - .25, 1., ZO + .3), lis(m, 6., ZO + .75, .44), zwilling(m - 1.55), zwilling(m + 1.55), fen(1.75, 6.9, .16, .85, 'r', 1, 1, G, 'off'), fen(m - 1.2, 8.7, .14, .6, 'r', 1, 1, G, 'off')], F)
    for x in (-1.55, 1.55): saeulchen(B, E, x)
    B.wand((X0, YS), (X1, YS), 0, ZT, T, [fr(ZU, .4, l / 2), fr(ZO, .4, l / 2), fr(ZO, l / 2, l - .4), lis(.25, 1., ZO + .3), lis(l - .25, 1., ZO + .3), lis(l / 2, 1., ZO + .75, .44), [einzel(u) for u in (2.95, 4.17, 5.85, 7.07)], fen(l / 2 + 1., 8.2, .16, .8, 'r', 1, 1, G, 'off'),
        auf(6.35, 1.6, 2.1, 3.3, S), fen(6.35, 1.75, 1.75, 3., 'r', 2, 4, 'sf', 'hi', .05), auf(6.35, 1.42, 2.3, .2, G)])
    B.wand((X1, YS), (X1, YN), 0, ZT, T, [zwilling(L / 2 - 2.6), zwilling(L / 2 + 2.6)]); [saeulchen(B, Eb(B, (X1, YM), (0, -1)), x) for x in (-2.6, 2.6)]
    B.wand((X1, YN), (X0, YN), 0, ZT, T, [fr(ZU, .4, l / 2), fr(ZU, l / 2, l - .4), fr(ZO, .4, l / 2), fr(ZO, l / 2, l - .4), lis(.25, 1., ZO + .3), lis(l - .25, 1., ZO + .3), lis(l / 2, 1., ZO + .75, .44), zwilling(l / 2), fen(l / 2 - 1.2, 8., .16, .8, 'r', 1, 1, G, 'off')]); saeulchen(B, Eb(B, ((X0 + X1) / 2, YN), (-1, 0)), 0)
    # Kaffgesimse über den Friesen, Sockel
    ge = lambda z: [(-.05, z), (.2, z), (.24, z + .06), (.24, z + .15), (-.05, z + .42)]
    zug(B, [(X1, YN), (X0, YN), (X0, YS), (X1, YS)], ge(ZO), G); zug(B, [(X1, YN), (X0, YN), (X0, YM - 1.68)], ge(ZU), G); zug(B, [(X0, YM + 1.68), (X0, YS), (X0 + l / 2 + .22, YS)], ge(ZU), G)
    so = [(-.05, -.1), (.42, -.1), (.42, .38), (.36, .44), (.36, .66), (.26, .72), (.24, .82), (.3, .88), (.3, .98), (-.05, 1.28)]
    zug(B, [(X1 + .1, YN), (X0, YN), (X0, YM - 1.72), (X0 - .14, YM - 1.72), (X0 - .14, YM - 1.5)], so, G); zug(B, [(X0 - .14, YM + 1.5), (X0 - .14, YM + 1.72), (X0, YM + 1.72), (X0, YS), (X1, YS)], so, G)
    portal(B, E)
    # Treppengiebel, verputzt: geschlossene Körper mit Luken
    zu = 16.35; st = 1.6; b0 = .95; e = (5.72 - b0) / 5; H = [(b0 + e * i, 25.95 - st * i) for i in range(6)]; R = []
    for i in range(5, -1, -1): R += [(H[i][0], H[i + 1][1] if i < 5 else zu), (H[i][0], H[i][1])]
    U = [(-x, z) for x, z in R] + R[::-1]
    for x, r in ((X0 - .1, -1), (X1 + .1, 1)):
        a, b = ((x, YM - 5.9), (x, YM + 5.9)) if r < 0 else ((x, YM + 5.9), (x, YM - 5.9)); d = .8; lu = [(-1.85, 19.75), (1.85, 19.75)] if r < 0 else [(0, 20.6)]; E2 = Eb(B, (x, YM), (0, -r))
        B.loch(a, b, zu, [(5.9 + u, z - zu) for u, z in U], [[(5.9 + c + u, z - zu + v) for u, v in _bo(.36, 1., 'b')] for c, z in lu], d, P)
        for c, z in lu: E2.kasten(c - .3, c + .3, -.5, -.28, z - .1, z + 1.1, 'dark')
        x0, x1 = -d - .07, .07
        for i, (h, z) in enumerate(H):
            for y0, y1 in ([(-h - .08, h + .08)] if not i else [(H[i - 1][0] + .015, h + .08), (-h - .08, -H[i - 1][0] - .015)]): E2.kasten(y0, y1, x0, x1, z - .02, z + .07, 'sf')
        zug(B, [(x + r * .0, YM + r * 5.74), (x, YM - r * 5.74)], [(-.05, zu - .16), (.03, zu - .16), (.1, zu - .02), (-.05, zu + .1)], P); balken(B, (x - r * .02, YM - 5.72, zu - .1), (x - r * .02, YM + 5.72, zu - .1), (-r * .76, 0, 0), (0, 0, .14), G)
        if r < 0: B.uhr((x - .04, YM, 21.75), (-1, 0, 0), .85, 'dark', True, 'sf')
    B.sattel(X0 + .55, X1 - .55, YN, YS, ZT + .05, ZF, D, .32); s_ = (ZF - ZT - .05) / (YS - YM)
    for s, y in ((-1, YN), (1, YS)): Eb(B, ((X0 + X1) / 2, y), (s, 0)).strang(-l / 2 + .71, l / 2 - .71, [(-.05, ZT - .42), (.24, ZT - .42), (.24, ZT - .24 * s_ - .06), (-.05, ZT - .02)], 'holz')
    for x, r in ((X0 + .72, 1), (X1 - .72, -1)):       # Bleianschluss an den Giebeln
        for s in (-1, 1): B.leiste([(x + r * .06, YM + s * 5.85, ZT + .05 - .25 * s_), (x + r * .06, YM + s * 1.6, ZF - 1.6 * s_)], .2, .035, 'blei', (0, s * s_, 1))
    y = YS - 1.7; z = ZT + .05 + 1.7 * s_; B.leiste([(X0 + 5.6, y + .3, z - .3 * s_), (X0 + 5.6, y - .3, z + .3 * s_)], .55, .07, 'blei', (0, s_, 1)); B.leiste([(X0 + 5.6, y + .24, z - .24 * s_), (X0 + 5.6, y - .24, z + .24 * s_)], .42, .09, 'glh', (0, s_, 1))       # Dachfenster
    reiter(B, (X0 + X1) / 2, YM)
def portal(B, E):       # vorgezogenes Portalfeld, spitzbogiges Stufengewände mit je einer Säule, Bogenfeld mit segnendem Christus, darüber Rundfenster
    zk = 2.8; zo, ro = 5.52, .5; zf = 6.05; b = 1.7; kr = lambda r: [(r * math.cos(t), zo + r * math.sin(t)) for t in np.linspace(0, 2 * pi, 25)[:-1]]
    E.platte(sg.Polygon([(-b, 0), (b, 0), (b, zf), (-b, zf)]).difference(sg.Polygon(pfad(3., zk, 4.62, (-.1,)))).difference(sg.Polygon(kr(ro))), .14, T)
    for s in (-1, 1): fo(B, [E.P(s * b, -.05, 0), E.P(s * b, .14, 0), E.P(s * b, .14, zf), E.P(s * b, -.05, zf)], np.array(E.P(0, 0, 3.)), T)
    E.strang(-b - .06, b + .06, [(-.05, zf - .06), (.2, zf - .06), (.26, zf), (.26, zf + .08), (-.05, zf + .42)], G)
    # Rundfenster: Trichter, Glas, Speichen
    A, C = kr(ro), kr(ro - .1)
    for i in range(24): j = (i + 1) % 24; c = E.P(0, .0, zo); q = [E.P(A[i][0], .14, A[i][1]), E.P(A[j][0], .14, A[j][1]), E.P(C[j][0], -.3, C[j][1]), E.P(C[i][0], -.3, C[i][1])]; n = np.cross(np.array(q[1]) - q[0], np.array(q[3]) - q[0]); B.f(q if n @ (np.array(E.P(A[i][0], 0, A[i][1])) - c) > 0 else q[::-1], S)
    E.platte(sg.Polygon(kr(ro)), -.28, 'glh'); E.linie(kr(.2), -.28, .04, .04, 'iron', True); [E.linie([(.2 * math.cos(t), zo + .2 * math.sin(t)), (.42 * math.cos(t), zo + .42 * math.sin(t))], -.28, .035, .03, 'iron') for t in np.arange(8) * pi / 4]
    # Gewände
    ringe = [(.14, 3., 4.62), (-.12, 2.72, 4.45), (-.42, 2.1, 4.07), (-.72, 1.76, 3.93)]; bl = (0., 1.02); PF = [pfad(w, zk, zs, bl) for _, w, zs in ringe]; mt = (G, S, S)
    for i in range(3):
        e0, e1, M, V = ringe[i][0], ringe[i + 1][0], PF[i], PF[i + 1]
        for j in range(len(M) - 1):
            mat = G if j == 0 or j == len(M) - 2 else mt[i]; B.f([E.P(M[j][0], e0, M[j][1]), E.P(M[j][0], e1, M[j][1]), E.P(M[j + 1][0], e1, M[j + 1][1]), E.P(M[j + 1][0], e0, M[j + 1][1])], mat)
        E.platte(sg.Polygon(M).difference(sg.Polygon([(x, z - .5 if z == 0 else z) for x, z in V])), e1, mt[i])
    tafel(E, sg.Polygon(pfad(3.46, zk, 4.86, (1.25,))).difference(sg.Polygon(pfad(3., zk, 4.62, (1.,)))).union(sg.Polygon(kr(ro + .16)).difference(sg.Polygon(kr(ro)))).intersection(sg.box(-1.68, 1.2, 1.68, 6.)), .12, .2, G)       # dunkler äußerer Bogen und Ring
    R = pfad(2.38, zk, 4.21, ()); rohr(E, R, -.26, .11, S)
    for s in (-1, 1):       # Säulen auf hohem Sockel, Laubkapitelle
        x = s * 1.2; p = E.P(x, -.25, 0)[:2]; E.kasten(x - .19, x + .19, -.43, -.05, 0, .82, G)
        B.dreh(*p, [(.82, .19), (.9, .19), (.96, .15), (1.02, .16), (1.08, .12), (2.36, .11), (2.4, .15), (2.45, .12), (2.62, .16), (2.74, .22), (2.76, .22)], S, 12); E.kasten(x - .22, x + .22, -.46, -.03, 2.76, 2.9, S)
        [B.dreh(*(np.array(p) + .16 * np.array([math.cos(t), math.sin(t)])), [(2.48, .01), (2.58, .05), (2.7, .06), (2.75, .01)], S, 5) for t in np.arange(8) * pi / 4]
        E.kasten(*sorted((s * .86, s * 1.06)), -.74, -.38, 2.74, 2.88, S)
    B.loch(E.P(-1.05, -.7, 0)[:2], E.P(1.05, -.7, 0)[:2], 0, [(0, 0), (2.1, 0), (2.1, 4.2), (0, 4.2)], [[(.3, -.1), (1.8, -.1), (1.8, zk - .02), (.3, zk - .02)]], .5, S)       # Türwand mit Bogenfeld
    # Tür: zwei Flügel, Rahmen, Spitzbogenfenster mit Gitter
    e = -.98; E.kasten(-.8, .8, e - .1, e, 0, 2.9, 'holz'); E.kasten(-.05, .05, e - .02, e + .07, .06, 2.76, 'hb')
    for s in (-1, 1):
        f = s * .4; E.kasten(f - .33, f + .33, e - .02, e + .03, .1, 2.5, 'hb'); E.kasten(f - .33, f + .33, e - .02, e + .03, 2.53, 2.74, 'hb'); E.kasten(f - .24, f + .24, e - .01, e + .05, .3, 1.36, 'holz')
        o = [(f + x, z) for x, z in pfad(.36, 1.95, 2.3, (1.62,), 4)]; E.platte(sg.Polygon(o), e + .045, 'glh'); E.linie(o, e + .03, .07, .045, 'hb', True); [E.linie([(f - .17, 1.68 + .12 * i), (f + .17, 1.8 + .12 * i)], e + .045, .015, .015, 'iron') for i in range(3)]; [E.linie([(f + .17, 1.68 + .12 * i), (f - .17, 1.8 + .12 * i)], e + .045, .015, .022, 'iron') for i in range(3)]
        [E.kasten(f + x - .05, f + x + .05, e + .02, e + .045, 2.36, 2.46, 'holz') for x in (-.2, .2)]
    B.dreh(*E.P(.13, e + .1, 0)[:2], [(1.2, .015), (1.24, .04), (1.3, .015)], 'brz', 8); E.kasten(-1.45, 1.45, -1.05, .5, -.1, .07, G)
    # Bogenfeld: zwei Laubranken, Thron mit Christus, Rosetten
    e = -.7; E.kasten(-.86, .86, e - .02, e + .05, zk, zk + .06, S); pl = plastik; pl(B, 'figur', *E.P(0, e + .02, 0)[:2], zk + .05, .98, E.n, S)
    for w, zs, r, k in ((1.56, 3.83, .055, 9), (1.22, 3.62, .05, 7)):
        R = pfad(w, zk + .06, zs, (), 12); E.linie(R, e - .005, .05, .035, S)
        for j in range(0, len(R)): x, z = R[j]; abs(x) > .12 and B.dreh(*E.P(x, e + .01, 0)[:2], [(z - r, .012), (z - r * .3, r), (z + r * .3, r), (z + r, .012)], S, 6)
    for s in (-1, 1):
        E.kasten(*sorted((s * .25, s * .3)), e - .02, e + .06, zk + .06, zk + .58, S); x = s * .44; B.dreh(*E.P(x, e, 0)[:2], [(3.06, .01), (3.09, .06), (3.14, .075), (3.19, .06), (3.22, .01)], S, 8)
def reiter(B, x, y):       # Dachreiter, braunes Metall: je zwei Bogenöffnungen, geschweifter Helm, Kugel und Hahn
    r = 1.12; z0, z1, zt = 22.4, 28.4, 26.25; C = [(x - r, y - r), (x - r, y + r), (x + r, y + r), (x + r, y - r)]
    for i, (a, b) in enumerate(zip(C, C[1:] + C[:1])):
        E = Eb(B, np.mean([a, b], 0), np.array(b) - a); o = [[(u + v, zt + z) for v, z in _bo(.6, 1.55, 'b')] for u in (-.47, .47)]; g = sg.Polygon([(-r, z0), (r, z0), (r, z1), (-r, z1)]); h = g
        for q in o: g = g.difference(sg.Polygon(q))
        E.platte(g, 0, K); d = .14; gi = sg.box(-r + d, z0, r - d, z1)
        for q in o: gi = gi.difference(sg.Polygon(q))
        B.platte(E.P(0, -d, 0), (*E.u, 0), (0, 0, 1), gi, K, 0., (*-E.n, 0))
        for q, u in zip(o, (-.47, .47)):
            for a_, b_ in zip(q, q[1:] + q[:1]): c = np.array(E.P(u, -.07, zt + .8)); F = [E.P(a_[0], 0, a_[1]), E.P(b_[0], 0, b_[1]), E.P(b_[0], -d, b_[1]), E.P(a_[0], -d, a_[1])]; F_ = [np.array(t) for t in F]; n = np.cross(F_[1] - F_[0], F_[2] - F_[0]); B.f(F if n @ (np.mean(F_, 0) - c) > 0 else F[::-1], K)
            E.kasten(u - .36, u + .36, -.02, .07, zt - .08, zt, K)
        for q in (-.85, -.47, 0, .47, .85): zz = [(z0, zt - .1)] + ([(zt + .0, z1 - .15)] if abs(q) in (0, .85) else [(zt + 1.58, z1 - .15)]); [E.linie([(q, a_), (q, b_)], -.005, .04, .045, K) for a_, b_ in zz]      # Stehfalze
    zug(B, C[1:] + C[:2], [(-.05, z1 - .18), (.06, z1 - .18), (.1, z1 - .1), (.1, z1 - .05), (-.05, z1 - .05)], K)
    B.kasten(x - r + .1, y - r + .1, zt - .3, 2 * r - .2, 2 * r - .2, .08, K, K, K)
    B.dreh(x, y, [(zt + .35, .42), (zt + .5, .4), (zt + .9, .27), (zt + 1.1, .2), (zt + 1.2, .05)], 'brz', 14); B.stab((x, y, zt + 1.15), (x, y, z1 - .05), .04, 'iron', 6)       # Uhrglocke, hängt am Helmboden
    prof = [(z1, r + .28), (z1 + .35, .93), (z1 + .75, .7), (z1 + 1.3, .53), (z1 + 4.4, .05)]; R = lambda q, i: (x + q * (-1, -1, 1, 1)[i % 4], y + q * (-1, 1, 1, -1)[i % 4])
    for (za, ra), (zb, rb) in zip(prof, prof[1:]):
        for i in range(4): a, b, c, d = R(ra, i), R(ra, i + 1), R(rb, i + 1), R(rb, i); B.f([(*a, za), (*b, za), (*c, zb), (*d, zb)], K); B.leiste([(*a, za), (*d, zb)], .07, .05, K, (a[0] - x, a[1] - y, .5))
    B.kasten(x - r - .28, y - r - .28, z1 - .02, 2 * r + .56, 2 * r + .56, .03, K, K, K); z = z1 + 4.35
    B.dreh(x, y, [(z, .06), (z + .1, .1), (z + .18, .2), (z + .35, .24), (z + .52, .18), (z + .6, .03)], 'gold', 12); B.stab((x, y, z + .5), (x, y, z + 1.3), .03, 'gold', 6)
    H = [(-.42, .28), (-.5, .55), (-.3, .62), (-.16, .4), (.08, .38), (.18, .62), (.3, .68), (.38, .56), (.46, .5), (.34, .46), (.28, .2), (.06, .06), (-.2, .1)]; V = [[(x + a, y + s * .035, z + 1.15 + b) for a, b in H] for s in (1, -1)]
    F = sg.Polygon(H).buffer(0); B.platte((x, y + .035, z + 1.15), (1, 0, 0), (0, 0, 1), F, 'gold', 0., (0, 1, 0)); B.platte((x, y - .035, z + 1.15), (1, 0, 0), (0, 0, 1), F, 'gold', 0., (0, -1, 0)); [B.f([V[0][i], V[0][(i + 1) % 13], V[1][(i + 1) % 13], V[1][i]], 'gold') for i in range(13)]
# ---- Schiff ----
def strebe2(B, x, y, n, a, h0, h1, b=.9, mat=N, sockel=True):       # Strebepfeiler aus einem Stück mit langer schräger Abdeckplatte: Ausladung a, Vorderkante h0, Ansatz an der Wand h1
    n = np.array(n, float) / np.linalg.norm(n); E = Eb(B, (x, y), (n[1], -n[0])); E.strang(-b / 2, b / 2, [(-.45, 0), (a, 0), (a, h0), (.05, h1), (-.45, h1)], mat); s = (h1 - h0) / (a - .05); k = math.hypot(1, s); d = .13
    p0, p1 = (a + .12, h0 - .12 * s - .03), (-.05, h1 + .1 * s - .03); o = (d / k * s, d / k); E.strang(-b / 2 - .07, b / 2 + .07, [p0, (p0[0] + o[0], p0[1] + o[1]), (p1[0] + o[0], p1[1] + o[1]), p1], G)
    if sockel: E.strang(-b / 2 - .08, b / 2 + .08, [(-.3, -.1), (a + .08, -.1), (a + .08, .42), (a - .02, .55), (-.3, .55)], G)
SO = [(-.05, -.1), (.09, -.1), (.09, .4), (-.05, .56)]
def kasten_traufe(B, W, zt, st, ue=.33): zug(B, W, [(-.05, zt - .62), (ue, zt - .62), (ue, zt - ue * st - .05), (-.05, zt - .02)], 'holz')      # dunkler Traufkasten
def schiff(B):
    x0, x1, yn, ys, zt, zf = X1 - .1, 15.6, -7., 4.8, 7.9, 14.; m = (yn + ys) / 2; st = (zf - zt) / (m - yn); xs = lambda x: x - x0
    B.wand((x0, ys), (x1, ys), 0, zt, N, [auf(xs(-3.35), 4.75, 1.7, 1.7, S, 'o'), rose(xs(-3.35), 5.6, 1.1, 6, 'sf', 'hi'), auf(xs(14.35), 2.75, 1.25, 2.05, S), fen(xs(14.35), 2.88, .98, 1.78, 'r', 2, 3, 'sf', 'hi', .05), auf(xs(14.35), 1.6, .9, .5, G)])
    B.giebel((x1, ys), (x1, yn), 0, zt - .03, zf - .08, N, [fenster((ys - yn) / 2, 2.6, 2.5, 5.6, 3)])
    B.wand((x1, yn), (x0, yn), 0, zt, N, [paarfenster(x1 - x) for x in (12.9, 1.4, -3.95)])
    zug(B, [(12., ys), (x1, ys), (x1, yn), (10.5, yn)], SO, G); zug(B, [(3.4, yn), (X1, yn)], SO, G)
    B.sattel(x0 + .1, x1 - .1, yn, ys, zt, zf, D, .4); kasten_traufe(B, [(12.3, ys), (x1 + .02, ys)], zt, st); kasten_traufe(B, [(x0, ys), (-1.4, ys)], zt, st); kasten_traufe(B, [(x1 + .02, yn), (X1 - .02, yn)], zt, st)
    for s in (-1, 1): a, b = np.array([x1 - .05, m + s * (ys - m + .3), zt - .3 * st - .06]), np.array([x1 - .05, m, zf - .06]); balken(B, a, b, (.17, 0, 0), (0, 0, -.3), 'holz')      # Ortgangbrett unter den Ziegeln
    B.wand((x0 + .02, YS - .3), (x0 + .02, ys), 0, 9.05, N, [], [(0, 0), (ys - YS + .3, 1.2), (ys - YS + .3, 9.05), (0, 9.05)])
    for s, y in ((1, YS), (-1, YN)):      # Bleianschluss am Turm
        a = 4.8 + .3 if s > 0 else 7.25; B.leiste([(X1 + .07, m + s * (ys - m + .3), zt - .3 * st + .01), (X1 + .07, m + s * .3, zf - .3 * st + .01)], .16, .04, 'blei', (0, s * st, 1))
    strebe2(B, X1 + .62, yn, (0, -1), 1.75, 3.1, 4.6); strebe2(B, -1.25, yn, (0, -1), .8, 3., 3.7, .8); strebe2(B, x1 - .12, yn + .12, (1, -1), 1.35, 3.5, 4.9); strebe2(B, x1 - .12, ys - .12, (1, 1), 1.35, 3.5, 4.9)
    # Mauerrest am Turm, Vorbau am Südeingang
    B.kasten(X1 - .15, ys - .2, 0, .95, .95, 4.95, N); B.kasten(X1 - .2, ys - .25, 4.92, 1.06, 1.06, .19, G, G, G)
    a, b, y1 = -6.05, -1.35, 6.75; L = b - a; Y = 2.95; zo = 4.42; s_ = (zo - Y) / (y1 - ys)
    B.wand((a, y1), (b, y1), 0, Y, N, [auf(L * .56, .1, 1.72, 2.52, S, 'g'), oeffnung(L * .56, .1, 1.35, 2.3, 'g'), [t for u in (.9, L - .52) for t in auf(u, 1.2, .5, 1.05, S) + fen(u, 1.3, .28, .8, 'r', 1, 2, 'sf', 'dim')]])
    E = Eb(B, (a + L * .56, y1), (1, 0)); blatt(E, 0, .1, 1.35, 2.3, 'g', True); E.kasten(-.9, .9, -.3, .45, -.1, .1, G); zug(B, [(a, ys), (a, y1), (a + L * .56 - .88, y1)], SO, G); zug(B, [(a + L * .56 + .88, y1), (b, y1)], SO, G)
    B.wand((a, ys - .1), (a, y1), 0, zo, N, [], [(0, 0), (y1 - ys + .1, zo - Y), (y1 - ys + .1, zo), (0, zo)])
    pult(B, Eb(B, ((a + b) / 2, ys), (1, 0)), -L / 2 - .2, L / 2 + .04, y1 - ys, Y, zo)
    # Anbau in der Ostecke des Südschiffs: steiles Pultdach, Tür und Schlitzfenster nach Osten
    xa, xb, ya = 12.05, 13.5, 9.1; Y, zo = 4.5, 7.15
    B.wand((xa, ya), (xb, ya), 0, zo, Q, [], [(0, 0), (xb - xa, zo - Y), (xb - xa, zo), (0, zo)]); B.wand((xb, ya), (xb, ys - .1), 0, Y, Q, [auf(2.75, .1, 1.3, 2.4, S), oeffnung(2.75, .12, .95, 2.15, 'r'), auf(1.15, 2.4, .5, 1.25, S), fen(1.15, 2.5, .26, 1.05, 'r', 1, 2, 'sf', 'dim')])
    blatt(Eb(B, (xb, ya - 2.75), (0, -1)), 0, .12, .95, 2.15, 'r', False)
    E = Eb(B, (xa + .02, (ya + ys) / 2), (0, -1)); pult(B, E, -(ya - ys) / 2 - .12, (ya - ys) / 2 - .02, xb - xa, Y, zo, .22); B.kasten(xb - .2, ya - 3.45, -.1, .85, 1.4, .2, G)
    zug(B, [(xa, ya), (xb, ya), (xb, ya - 3.4)], SO, G)
def pult(B, E, u0, u1, t, za, zi, ue=.3):       # Pultdach als Platte: Tiefe t, Wandhöhe außen za, innen zi
    s = (zi - za) / t; k = math.hypot(1, s); q = lambda e, h: (e + h * s / k, zi - e * s + h / k); E.strang(u0, u1, [q(-.03, .03), q(t + ue, .03), q(t + ue, .12), q(-.03, .12)], D); E.strang(u0 + .03, u1 - .03, [q(.0, -.1), q(t + ue - .05, -.1), q(t + ue - .05, .015), q(.0, .015)], 'holz')
    p = q(t + ue + .07, .0); E.strang(u0, u1, [(p[0] - .07, p[1] - .08), (p[0] + .05, p[1] - .08), (p[0] + .07, p[1] + .04), (p[0] - .07, p[1] + .04)], 'blei'); p = q(.0, .1); E.strang(u0, u1, [(-.03, p[1]), (.14, p[1] - .14 * s), (.14, p[1] - .14 * s + .06), (-.03, p[1] + .16)], 'blei')
def suedschiff(B):       # Querbau von 1909: zwei Walmdächer nebeneinander, dazwischen ein Glasdach
    x0, x1, y0, y1, zt, zf = -1.3, 12.1, 4., 10.4, 7.9, 13.2; m = (x0 + x1) / 2; h = (x1 - x0) / 2; L = x1 - x0
    B.wand((x0, y0), (x0, y1), 0, zt, Q); B.wand((x0, y1), (x1, y1), 0, zt, Q, [fenster(L * .255, 1.6, 2.2, 5.3, 3, .5), fenster(L * .71, 1.6, 2.2, 5.3, 3, .5)]); B.wand((x1, y1), (x1, y0), 0, zt, Q)
    zug(B, [(x0, 6.7), (x0, y1), (x1, y1), (x1, 9.)], SO, G); st = (zf - zt) / (h / 2); w = 3.; sw = (zf - zt) / w; ue = .36; uf = ue * st / sw; zu = zt - ue * st; ya = -.1
    zug(B, [(x0, 4.9), (x0, y1), (x1, y1), (x1, 4.9)], [(-.05, zt - .72), (.28, zt - .72), (.28, zu + .04), (-.05, zt - .02)], 'holz')
    for i, s in ((0, -1), (1, 1)):
        c = m + s * h / 2; xo = m + s * h; A = (c, y1 - w, zf); A0 = (c, ya, zf); I = (m, y1, zt); I2 = (m, y1 + uf, zu); O = (xo + s * ue, y1 + uf, zu); O0 = (xo + s * ue, ya, zu); g = lambda *F: fo(B, F, np.array([c, 5., 5.]), D)
        g(A0, A, O, O0); g((c, ya, zf), A, I, (m, ya, zt)); g(A, I, I2, O)
        B.stab(A0, A, .11, D, 6); B.stab(A, O, .1, D, 6); B.stab(A, I, .1, D, 6); B.dreh(c, y1 - w, [(zf - .05, .16), (zf + .2, .13), (zf + .35, .18), (zf + .55, .03)], D, 8); B.leiste([(O0[0], 5., zu - .07), (O[0], O[1], zu - .07)], .13, .13, 'blei', (s, 0, 0))
    B.leiste([(x0 - ue - .1, y1 + uf, zu - .07), (x1 + ue + .1, y1 + uf, zu - .07)], .13, .13, 'blei', (0, 1, 0))
    g = lambda z: (z - zt) / st; yb, zo, zv = 1.4, 11.55, 8.35; B.f([(m, 9.7, zv + .02), (m + g(zo) + .1, yb, zo), (m - g(zo) - .1, yb, zo)], 'glh')
    for t in np.linspace(-.8, .8, 7): B.leiste([(m + t * g(zo), yb, zo + .02), (m + t * g(zo) * abs(t), 9.7 - (9.7 - yb) * abs(t), zv + (zo - zv) * abs(t) + .03)], .06, .05, 'blei', (0, .4, 1))
    c = m + h / 2; B.kasten(c + .3, 4.6, 11.1, .8, .6, 3.1, 'sf'); B.kasten(c + .24, 4.54, 14.17, .92, .72, .12, 'sf', 'sf', 'sf')       # Schornstein am östlichen First
    strebe2(B, m - .15, y1, (0, 1), .95, 5.2, 6.7, .9, Q); strebe2(B, x0 + .12, y1 - .12, (-1, 1), 1.35, 4.6, 6.8, .95, Q); strebe2(B, x1 - .12, y1 - .12, (1, 1), 1.35, 4.9, 7.05, .95, Q)
def sakristei(B):       # Nordseite nach Foto: Tür und Stichbogenfenster, Schleppdach
    x0, x1, y0, y1 = 3.5, 10.3, -11., -6.9; za, zo = 3.45, 7.1; t = y1 - y0; L = x1 - x0; X = lambda x: x1 - x
    B.wand((x1, y0), (x0, y0), 0, za, N, [auf(X(8.6), .1, 1.45, 2.35, S), oeffnung(X(8.6), .12, 1., 2.1, 'r'), auf(X(6.35), 1.1, 1.65, 1.65, S, 's'), fen(X(6.35), 1.28, 1.2, 1.3, 's', 4, 4, 'sf', 'dim', .04)])
    B.wand((x1, y1), (x1, y0), 0, zo, N, [], [(0, 0), (t, zo - za), (t, zo), (0, zo)]); B.wand((x0, y0), (x0, y1), 0, zo, N, [], [(0, zo - za), (t, 0), (t, zo), (0, zo)])
    E = Eb(B, (8.6, y0), (-1, 0)); blatt(E, 0, .12, 1., 2.1, 'r', False); E.kasten(-.8, .8, -.2, .5, -.1, .12, G)
    E = Eb(B, ((x0 + x1) / 2, y1), (-1, 0)); pult(B, E, -L / 2 - .25, L / 2 + .25, t, za, zo); s = (zo - za) / t; k = math.hypot(1, s); q = lambda e, h: (e + h * s / k, zo - e * s + h / k); c = -.6
    E.strang(c - .35, c + .35, [q(1.35, .1), q(1.95, .1), q(1.95, .17), q(1.35, .17)], 'blei'); E.strang(c - .28, c + .28, [q(1.42, .11), q(1.88, .11), q(1.88, .19), q(1.42, .19)], 'glh')
    zug(B, [(x1, y1), (x1, y0), (9.45, y0)], SO, G); zug(B, [(7.75, y0), (x0, y0), (x0, y1)], SO, G)
    strebe2(B, x0 + .1, y0 + .1, (-1, -1), 1.1, 2., 2.9, .75); strebe2(B, x1 - .1, y0 + .1, (1, -1), 1.1, 2., 2.9, .75)
def bau(B): turm(B); schiff(B); suedschiff(B); sakristei(B)
