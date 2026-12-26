# Leineschloss (Niedersächsischer Landtag): Flügel an der Leine, Portikus (Laves 1830er), Plenarbau 1962/2017: Grundriss aus LoD2, Höhen aus dem Höhenmodell (LGLN), Gliederung nach Fotos (Wikimedia Commons)
from modell import *
from modell import _bo
BLICK = 1.0
RAHMEN = (30., 28., 8., 56.)       # Startansicht: Portikus, Straßenflügel und Plenarbau
# ---- Helfer dieser Datei: echte Öffnungen in der Wand (Portal mit Tiefe), geschlossene Dachschale ----
def umriss(L, H, tore=(), oben=None):       # Wandumriss für wand(form=…) mit ausgesparten Toren [(u, w, h, art)], die unten am Boden beginnen; oben = [(u, Höhe)…] von links nach rechts
    P = [(u, H - z) for u, z in (oben or [(0, H), (L, H)])] + [(L, H)]
    for u, w, h, art in sorted(tore, key=lambda t: -t[0]): o = _bo(w, h, art); P += [(u + x, H - z) for x, z in o[1:] + o[:1]]
    return P + [(0, H)]
def laibung(B, a, b, u, stufen, mat, art='b', z0=0.):       # gestufte Laibung: stufen [(w, h, Tiefe)…] von vorn nach hinten; liefert Anfang und Ende der Ebene ganz hinten
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / math.dist(a, b); n = np.array([-d[1], d[0]]); Q = lambda x, z, t: (*(a + d * (u + x) - n * t), z0 + z)
    for i, (w, h, t) in enumerate(stufen):
        o = _bo(w, h, art); k = o[1:] + o[:1]; t0 = stufen[i - 1][2] if i else -.05
        for p, q in zip(k, k[1:]): B.f([Q(*p, t0), Q(*q, t0), Q(*q, t + .02), Q(*p, t + .02)], mat)
        if i + 1 < len(stufen): w2, h2, _ = stufen[i + 1]; B.platte(Q(0, 0, t), (*d, 0), (0, 0, 1), sg.Polygon(o).difference(sg.Polygon(_bo(w2, h2, art))), mat, n=(*n, 0))
    t = stufen[-1][2]; return a - n * t, b - n * t
def blatt(B, a, b, u, w, h, mat, teile=(), art='b', z0=0.):       # Türblatt oder Füllung in der hinteren Ebene
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / math.dist(a, b); p, q = a + d * (u - w / 2 - .06), a + d * (u + w / 2 + .06); L = w + .12; o = _bo(L, h + .06, art); B.wand(p, q, z0, z0 + h + .06, mat, teile, [(L / 2 + x, h + .06 - z) for x, z in o])
def fuellungen(u, z, w, h, nx, nz, mat, r=.12):       # gerahmte Türfüllungen
    e, f = w / nx, h / nz; return [t for i in range(nx) for j in range(nz) for t in auf(u - w / 2 + e * (i + .5), z + f * j + r / 2, e - r, f - r, mat) + auf(u - w / 2 + e * (i + .5), z + f * j + r / 2 + .1, e - r - .2, f - r - .2, mat)]
def ring(u, z, w, h, k, mat, art='b'):       # Bogenrahmen (Gewände) rund um eine Öffnung
    o, i = _bo(w + 2 * k, h + k, art), _bo(w, h, art); return [{'c': mat, 's': [{'p': [(u + x, z + y) for x, y in o[1:] + o[:1] + i[:1] + i[1:][::-1]]}]}]
def schale(B, P, X, t0, t1, mat, dick=.2, rand=None, unten=None):       # Dach als geschlossene Schale: P = Querschnitt [(quer, z)…] von Traufe zu Traufe, X(längs, quer, z) → Punkt
    for (d, z), (e, y) in zip(P, P[1:]):
        B.f([X(t0, d, z), X(t1, d, z), X(t1, e, y), X(t0, e, y)], mat); B.f([X(t0, d, z - dick), X(t1, d, z - dick), X(t1, e, y - dick), X(t0, e, y - dick)], unten or mat)
        for t in (t0, t1): B.f([X(t, d, z), X(t, e, y), X(t, e, y - dick), X(t, d, z - dick)], rand or mat)
    for d, z in (P[0], P[-1]): B.f([X(t0, d, z), X(t1, d, z), X(t1, d, z - dick), X(t0, d, z - dick)], unten or mat)
def quer(prof): return [(-d, z) for d, z in prof[::-1]] + list(prof[1:] if prof[0][0] == 0 else prof)       # halber Querschnitt → ganzer
def hoehe(prof, d): return float(np.interp(abs(d), [p[0] for p in prof], [p[1] for p in prof]))
D, H, S, N = 'oc', 'sg', 'sl', 'pls'
def ranken(B, x, P):       # Blattwerk als erhabene Bänder auf der Ebene x (Blick von Osten): P = [(y, z, Halbmesser, Drehsinn)…]
    for y, z, q, k in P: B.leiste([(x, y + k * q * f * math.cos(a), z + q * f * math.sin(a)) for a, f in zip(np.linspace(-.6 * pi, 1.7 * pi, 11), np.linspace(1., .25, 11))], q * .2, .08, H, (1, 0, 0)); B.dreh(x + .02, y, [(z - q * .2, .02), (z, q * .2), (z + q * .2, .02)], H, 6)
def windgott(B, x, y, z, k):       # Bronzefigur der Windgötter (Jürgen Weber) vor der Marmorwand: waagerecht fliegend, Kopf nach Norden, Schwingen nach oben
    M = 'brz'; S = [(2.1, .02, .05), (1.6, -.02, .13), (.6, 0, .24), (-.5, .08, .3), (-1.1, .16, .17), (-1.4, .2, .16)]
    for (a, za, ra), (b, zb, rb) in zip(S, S[1:]): B.stab((x, y + a, z + za), (x, y + b, z + zb), (ra + rb) / 2, M, 8)
    B.dreh(x, y - 1.62, [(z - .08, .02), (z + .05, .2), (z + .25, .24), (z + .42, .17), (z + .5, .02)], M, 8); B.stab((x, y - 1.75, z + .15), (x, y - 2.1, z + .1), .09, M, 6)
    for i in range(6): t = .35 + i * .27; B.stab((x + .04 * i, y - .5 + i * .14, z + .2), (x + .1 + .05 * i, y - .5 + math.cos(t) * (1.5 - .1 * k), z + .25 + math.sin(t) * (1.7 - .3 * k)), .1, M, 6)
    for v in (-.4, .9): B.stab((x, y + v, z - .05), (x - 1.05, y + v, z - .5), .05, 'brd', 6)
    B.stab((x - .1, y - 1.2, z - .75), (x - .1, y + 1.2, z - .75), .05, 'brd', 6); [B.stab((x - .1, y + v, z - .75), (x - 1.05, y + v, z - .75), .04, 'brd', 5) for v in (-.8, .8)]
def bau(B):
    zt = 14.6; zk = 18.6; zf = 20.4
    def kr(P, e, z0, z1, m, oben=None): R = sg.Polygon(P).buffer(e, join_style='mitre') if not hasattr(P, 'buffer') else P.buffer(e, join_style='mitre'); B.prisma(list(R.exterior.coords)[:-1], z0, z1, m, oben, m)      # umlaufende, rundum geschlossene Platte
    def achse(u, w=1.5, r='ws'):     # EG Rundbogen mit Schlussstein, zwei Obergeschosse
        return [*ring(u, 1.4, w, 2.4, .3, H), *auf(u, 3.7, .34, .55, H), *fen(u, 1.4, w, 2.4, 'b', 2, 3, r), *auf(u, 5.5, w + .6, 3.35, H), *fen(u, 5.8, w, 2.8, 'r', 2, 4, r), *auf(u, 8.85, w + .9, .2, H), *auf(u, 10., w + .6, 2.95, H, 's'), *fen(u, 10.2, w, 2.4, 's', 2, 4, r), *auf(u, 12.75, .4, .45, H)]
    def quader(L, us): return auf(L / 2, .02, L, 4.66, H) + fugen((1.5, 2.1, 2.7, 3.3, 3.9), L, [(u, 2.14) for u in us])
    def achse_s(u, w=1.6): return [*ring(u, 1.4, w, 2.4, .3, H), *fen(u, 1.4, w, 2.4, 'b', 2, 3, 'ws'), *[t for z, h in ((5.75, 2.95), (10.15, 2.75)) for t in auf(u, z - .25, w + .5, h + .5, H) + fen(u, z, w, h, 'r', 2, 4, 'ws')]]
    def gem(L): return [ges(.9)(L), ges(4.7)(L), ges(5.1)(L), ges(9.5)(L), ges(zt - .75)(L)]
    def fass(us, ax=None): return lambda L: quader(L, us(L) if callable(us) else us) + gem(L) + [q for v in (.55, L - .55) for k, z in enumerate(np.arange(1.05, 13.6, .62)) for q in auf(v, z, 1. - (k % 2) * .24, .56, H)] + [q for u in (us(L) if callable(us) else us) for q in (ax or achse)(u)]
    gl = lambda n, rand=1.6: lambda L: [rand + (L - 2 * rand) * (i + .5) / n for i in range(n)]
    def nische(a, e, m, z0, z1, t, mat):          # Seiten und Decke hinter einer vorgesetzten Fensterwand
        for p in (a, e): B.f([(*p, z0), (*(p - m * t), z0), (*(p - m * t), z1), (*p, z1)], mat)
        for z in (z0, z1): B.f([(*a, z), (*e, z), (*(e - m * t), z), (*(a - m * t), z)], mat)
    def gaupe(q, m, z, b=1.3, h=2., t=1.9):      # Dachfenster: geschlossener Kasten mit Kappe, Stichbogenfenster
        q, m = np.array(q, float), np.array(m, float); u = np.array([m[1], -m[0]]); u = u if np.cross([*u, 0], [0, 0, 1.]) @ [*m, 0] < 0 else -u; a, e = q - u * b / 2, q + u * b / 2
        if np.array([-(e - a)[1], (e - a)[0]]) @ m < 0: a, e = e, a
        B.wand(a, e, z, z + h, 'blei', fen(b / 2, z + .2, b - .36, h - .4, 's', 2, 3, 'ws')); nische(a, e, m, z - .3, z + h, .42, 'blei'); B.prisma([tuple(a - m * .4), tuple(e - m * .4), tuple(e - m * t), tuple(a - m * t)], z - .3, z + h, 'blei'); B.f([(*a, z - .3), (*e, z - .3), (*e, z), (*a, z)], 'blei')
        g = .12; w = (e - a) / b; B.prisma([tuple(a - w * g + m * g), tuple(e + w * g + m * g), tuple(e + w * g - m * (t + .5)), tuple(a - w * g - m * (t + .5))], z + h - .03, z + h + .1, 'blei', None, 'blei')
    def mansarde(P, z0, z1, zd, fenster):     # Mansarddach über Viereck (Eckenfolge W-S-O-N); fenster(i, L) → Lagen der Dachfenster
        P = [np.array(p, float) for p in P]; rein = lambda e: [P[i] + ((P[(i - 1) % 4] - P[i]) / math.dist(P[(i - 1) % 4], P[i]) + (P[(i + 1) % 4] - P[i]) / math.dist(P[(i + 1) % 4], P[i])) * e for i in range(4)]
        A, C = rein(-.3), rein(1.25); Q = [tuple(p) for p in P]; kr(Q, .14, z0 - .62, z0 - .36, H); kr(Q, .34, z0 - .38, z0 - .16, H); kr(Q, .52, z0 - .18, z0 + .04, H, 'blei')
        for i in range(4):
            j = (i + 1) % 4; B.f([(*A[i], z0), (*A[j], z0), (*C[j], z1), (*C[i], z1)], S); L = math.dist(P[i], P[j]); u = (P[j] - P[i]) / L; m = np.array([-u[1], u[0]])
            for k in fenster(i, L): gaupe(P[i] + u * k + m * .12, m, z0 + 1.15)
        kr([tuple(c) for c in C], .14, z1 - .14, z1 + .06, 'blei')
        e = min(math.dist(P[0], P[1]), math.dist(P[1], P[2])) / 2; lang = math.dist(P[0], P[1]) > math.dist(P[1], P[2]); q = [(P[1] + P[2]) / 2, (P[3] + P[0]) / 2] if lang else [(P[0] + P[1]) / 2, (P[2] + P[3]) / 2]; v = (q[1] - q[0]) / math.dist(*q); q = [q[0] + v * e, q[1] - v * e]; r = [(*x, zd) for x in q]
        for i in range(4):
            j = (i + 1) % 4; a, b = (*C[i], z1), (*C[j], z1); s = min(r, key=lambda x: math.dist(x[:2], C[i])); t = min(r, key=lambda x: math.dist(x[:2], C[j]))
            for T in ([[a, b, t]] if s == t else [[a, b, t], [a, t, s]]): B.f(T, S)
        B.leiste(r, .35, .12, 'blei')
    # ---- Flügel an der Leine: rundum geschlossen, Fenster nur wo er frei steht ----
    xa, xb = -31.2, -19.8; P = [(xa, 40.6), (xb, 40.6), (xb, -28.), (xa, -28.)]
    WW = [28 - 25.6 + 2.6 + d for d in (0, 5.2, 10.4, 15.6)] + [28 + 15.4 + 2.2 + d for d in (0, 5.2, 10.4, 15.6)]       # vier Achsen je Seite der Loggia
    B.wand(P[0], P[1], 0, zt, D); B.wand(P[2], P[3], 0, zt, D); B.wand(P[1], P[2], 0, zt, D, [gem]); B.wand(P[3], P[0], 0, zt, D, [lambda L: quader(L, WW), gem] + [achse(u) for u in WW] + [[*auf(28 + 5.9 + d, 10., 2.1, 2.95, H, 's'), *fen(28 + 5.9 + d, 10.5, 1.5, 2.1, 's', 2, 3, 'ws')] for d in (-6., 0, 6.)])
    mansarde(P, zt, zk, zf, lambda i, L: [] if i % 2 == 0 else [u for u in np.arange(6., 62, 4.35)] if i == 3 else [u for u in np.arange(25.6, 60.6, 4.35)])
    # Loggia (Laves) auf Rundbogensockel, verglast zwischen den Säulen, Vasen auf dem Dach
    xl = -36.4; q = [(xa + .1, -3.6), (xl, -3.6), (xl, 15.4), (xa + .1, 15.4)]; K = [(xa + .4, -3.6), (xl, -3.6), (xl, 15.4), (xa + .4, 15.4)]
    B.zug(q, 0, 5.1, H, lambda i, L: [ges(.9), ges(4.6)] + [t for k in range(7 if L > 9 else 1) for u in [(L - 1.) * (k + .5) / (7 if L > 9 else 1) + .5] for t in ring(u, 1.2, 1.6, 2.7, .32, H) + fen(u, 1.2, 1.6, 2.7, 'b', 2, 3, 'ws') + auf(u, 3.85, .34, .5, H)], False); kr(K, .12, 5., 5.35, H, 'pave')
    i_ = [(xa + .1, -3.0), (-35.8, -3.0), (-35.8, 14.8), (xa + .1, 14.8)]; B.zug(i_, 5.3, 12., N, lambda i, L: [t for k in range(7 if L > 9 else 1) for u in [(L - (.9 if L > 9 else 2.)) * (k + .5) / (7 if L > 9 else 1) + (.45 if L > 9 else 1.)] for t in fen(u, 5.5, 2.2 if L > 9 else 2.7, 6.1, 'r', 2 if L > 9 else 3, 3, 'ws', 'hi')], False)
    for y in np.linspace(-3.15, 14.95, 8): B.saeule(-36., y, 5.35, 11.9, .3, N)
    for y in (-3.15, 14.95): [B.saeule(x, y, 5.35, 11.9, .3, N) for x in (-34.5, -31.8)]
    kr(K, .06, 11.88, 12.35, H); kr(K, .0, 12.33, 12.95, H); kr(K, .3, 12.9, 13.2, H, 'rf')
    for y in np.linspace(-2.4, 14.2, 4):
        for d in ((-.55, .55)): B.kasten(-36.25, y + d - .24, 13.15, .48, .48, .22, 'dh'); B.dreh(-36., y + d, [(13.35, .17), (13.5, .1), (13.6, .13), (13.85, .34), (14.15, .36), (14.25, .27), (14.45, .27), (14.6, .4), (14.68, .38), (14.68, .02)], 'dh', 10)
    # Südpavillon, leicht gedreht
    P = [(-37.2, 50.8), (-18., 53.4), (-16.6, 40.), (-35.8, 36.6)]
    for i in range(4): a, b = P[i], P[(i + 1) % 4]; B.wand(a, b, 0, zt + .8, D, [fass([4.2, 9.2, 14.2], achse_s) if i == 0 else fass(gl(3, 2.2) if i == 3 else [])])
    mansarde(P, zt + .8, zk + .9, zf + .5, lambda i, L: [4.2, 9.2, 14.2] if i == 0 else [3.6, 7.2, 10.8] if i == 3 else [4., 9.4] if i == 1 else [])
    # mittlerer Pavillon und schräger Nordflügel
    P = [(-36.4, -25.6), (-21.6, -25.6), (-21.6, -39.), (-36.4, -39.)]
    for i in range(4): a, b = P[i], P[(i + 1) % 4]; B.wand(a, b, 0, zt + .4, D, [fass([2.6] if i == 0 else gl(3, 1.6) if i == 3 else [])])
    mansarde(P, zt + .4, zk + .4, zf + .3, lambda i, L: [3.4, 6.7, 10.] if i == 3 else [2.6] if i == 0 else [])
    w = np.array([11., -48.]); w /= np.linalg.norm(w); m = np.array([-w[1], w[0]]); o = np.array([-28.4, -34.]); q = lambda u, v: tuple(o + w * u + m * v); P = [q(0, -7.), q(0, 7.), q(50., 7.), q(50., -7.)]; P = P if sg.LinearRing(P).is_ccw is False else P[::-1]
    for i in range(4):
        a, b = P[i], P[(i + 1) % 4]; L = math.dist(a, b); us = [] if min(a[1], b[1]) > -36 else [u for u in gl(12 if L > 20 else 3)(L) if L < 20 or (np.array(a) + (np.array(b) - a) * u / L)[1] < -41.5]
        B.wand(a, b, 0, zt, D, [fass(us)])
    mansarde(P, zt, zk, zf, lambda i, L: [] if min(P[i][1], P[(i + 1) % 4][1]) > -36 else [u for u in gl(12 if L > 20 else 3)(L) if L < 20 or (np.array(P[i]) + (np.array(P[(i + 1) % 4]) - P[i]) * u / L)[1] < -42.5])
    # ---- Hoftrakt: Nordseite gelb verputzt, Hof hell, zur Leinstraße Sandstein ----
    Z = 14.; ZS = 16.9; hof = [(-15., 13.4), (-15., -5.6), (15.6, -5.6), (15.6, 13.4)]; BX = sg.Polygon([(-20.2, -21), (37., -21), (37., 17), (30.6, 17), (30.6, 58.), (-20.2, 58.)])
    def nord(L): return [ges(.9), ges(4.7), ges(5.1), ges(9.5)] + [q for u in np.arange(L - 37.2 + 2.3, L - 1, 3.42) for q in (achse(u, 1.35) if u < 10.5 or u > 27. else [*auf(u, 5.5, 1.95, 3.35, H), *fen(u, 5.8, 1.35, 2.8, 'r', 2, 4, 'ws'), *auf(u, 8.85, 2.25, .2, H), *auf(u, 10., 1.95, 2.95, H, 's'), *fen(u, 10.2, 1.35, 2.4, 's', 2, 4, 'ws')])]
    B.wand((17.4, -21.), (-19.8, -21.), 0, Z, D, [nord]); kr([(17.4, -21.), (-19.8, -21.), (-19.8, -20.), (17.4, -20.)], .4, Z - .5, Z - .02, H, 'blei')
    def hell(n, rand=1.2): return lambda L: [ges(.9), ges(4.7), ges(9.6), ges(Z - .75)] + [t for i in range(n) for u in [rand + (L - 2 * rand) * (i + .5) / n] for t in [*fen(u, 1.5, 1.5, 2.6, 'r', 2, 3, 'ws'), *fen(u, 6.2, 1.5, 2.9, 'r', 2, 4, 'ws'), *auf(u, 9.25, 2.3, .2, H), *fen(u, 10.4, 1.4, 2.2, 'r', 2, 3, 'ws')]]
    for i in range(4): B.wand(hof[i], hof[(i + 1) % 4], 0, Z, N, [hell(5 if i % 2 == 0 else 8)])
    G = BX.difference(sg.Polygon(hof)); [B.f([(*V[i], Z) for i in t], 'rf') for V, T, _ in felder(G) for t in T]; B.f([(*p, .1) for p in hof], 'pave'); [B.kasten(min(a[0], b[0]) - .15, min(a[1], b[1]) - .15, Z - .1, abs(a[0] - b[0]) + .3, abs(a[1] - b[1]) + .3, .5, 'blei', None, 'blei') for a, b in zip(hof, hof[1:] + hof[:1])]
    # Straßenflügel mit Eckbau und Attika
    W1 = sg.box(29., -21.2, 36.8, 17.).union(sg.box(17., -21.2, 36.8, -14.)).union(sg.box(24., 6., 31.4, 22.)).simplify(.01); R = list(sg.polygon.orient(W1, -1.).exterior.coords)
    def giebelfen(u, w=1.6): return [*fen(u, 1.6, w, 2.1, 'r', 2, 2, 'ws'), *auf(u, 5.7, w + .56, 3.6, H), *fen(u, 5.9, w, 3.1, 'r', 2, 4, 'ws'), *auf(u, 9.2, w + .9, .22, H), *auf(u, 11.1, w + .56, 3., H), *fen(u, 11.2, w, 2.7, 'r', 2, 3, 'ws'), *auf(u, 14.1, w + .95, .2, H), {'c': H, 's': [{'p': [(u - w / 2 - .55, 14.3), (u + w / 2 + .55, 14.3), (u, 14.95)]}]}]
    def eck(L, us): return [ges(.9), ges(4.6), ges(5.3), ges(10.4), *fugen([1.5 + .56 * k for k in range(6)], L, [(u, 2.3) for u in us]), *[t for u in us for t in giebelfen(u)]]
    for a, b in zip(R, R[1:]):
        L = math.dist(a, b); us = []
        if abs(a[0] - 36.8) < .1 and abs(b[0] - 36.8) < .1: us = [2.6 + 4.05 * k for k in range(7)]
        elif abs(a[1] + 21.2) < .1 and abs(b[1] + 21.2) < .1: us = [3.6, L / 2, L - 3.6]
        if abs(a[0] - 31.4) < .1 and abs(b[0] - 31.4) < .1:       # Bogennische zwischen Portikus und Straßenflügel, darüber Relief und Fenster
            m_ = abs(a[1] - 19.); w3 = 2.3; B.wand(a, b, 0, ZS, N, [ges(6.3), ges(8.9), *ring(m_, 0, w3, 4.7, .34, H), *relief_(m_, 7.3, 2.2, .95), *auf(m_, 9.5, 2.3, 3.3, H), *fen(m_, 9.8, 1.6, 2.6, 'r', 2, 3, 'ws'), {'c': H, 's': [{'p': [(m_ - 1.35, 12.95), (m_ + 1.35, 12.95), (m_, 13.65)]}]}], umriss(L, ZS, [(m_, w3, 4.7, 'b')])); p_, q_ = laibung(B, a, b, m_, [(w3, 4.7, .45)], H); blatt(B, p_, q_, m_, w3, 4.7, N)
            for k_, t_ in enumerate(('Einigkeit', 'und Recht', 'und Freiheit')): B.schrift((30.95, 19., 3.3 - .42 * k_), (1, 0), .2, t_, 'dark', 0., 'sans', .03, True)
            continue
        B.wand(a, b, 0, ZS, N, [lambda L, us=us: eck(L, us)] if us else [ges(10.4)])
    def konsolen(P, z, e):         # Konsolen unter dem Hauptgesims
        q = list(sg.polygon.orient(P, -1.).exterior.coords)
        for a, b in zip(q, q[1:]):
            a, b = np.array(a), np.array(b); L = math.dist(a, b); d = (b - a) / L; n = np.array([-d[1], d[0]]); k = max(1, round(L / .85))
            for j in range(k): o = a + d * L * (j + .5) / k; B.prisma([tuple(o - d * .16 - n * .05), tuple(o + d * .16 - n * .05), tuple(o + d * .16 + n * e), tuple(o - d * .16 + n * e)], z, z + .3, H, None, H)
    kr(W1, .08, ZS - 1.6, ZS - 1.35, H); kr(W1, .2, ZS - .95, ZS - .78, H); konsolen(W1, ZS - .8, .5); kr(W1, .62, ZS - .52, ZS - .2, H); kr(W1, .78, ZS - .22, ZS, H, 'blei')
    AT = sg.box(17.2, -21., 36.6, -17.6).union(sg.box(33.2, -21., 36.6, -9.)); kr(AT, 0, ZS - .05, 19., N); kr(AT, .12, 18.55, 18.75, H); kr(AT, .34, 18.75, 19.05, H, 'blei')
    nische(np.array([37.2, -13.75]), np.array([37.2, -20.85]), np.array([1., 0]), 4.2, 14.95, .45, N); B.kasten(36.7, -20.95, 0, .5, 7.3, 4.4, N, None, N); B.kasten(36.7, -20.95, 14.8, .55, 7.3, .2, H, None, H)         # Eckachse tritt leicht vor, großes Fenster
    B.wand((37.2, -13.75), (37.2, -20.85), 4.4, 14.8, N, [ges(5.3), ges(10.4), *auf(3.55, 5.6, 2.9, 3.6, H), *fen(3.55, 5.8, 2.3, 3.2, 'r', 3, 4, 'ws'), *[t for s in (-1, 1) for t in auf(3.55 + s * 2.1, 5.5, .5, 4.2, H) + auf(3.55 + s * 2.1, 9.5, .7, .25, H)], *auf(3.55, 11.1, 2.9, 3., H), *fen(3.55, 11.2, 2.3, 2.7, 'r', 3, 3, 'ws'), *auf(3.55, 14.05, 3.3, .2, H), {'c': H, 's': [{'p': [(1.85, 14.25), (5.25, 14.25), (3.55, 14.78)]}]}])
    # Säulenvorhalle um die Ecke
    V1 = sg.box(17.6, -24., 39.2, -21.).union(sg.box(36.6, -24., 39.2, -13.4)); kr(V1, 0, 3.7, 4.1, H); kr(V1, .14, 4.08, 4.32, H, 'blei'); kr(V1, .0, 0, .12, 'pave')
    for x, y in [(x, -23.7) for x in np.linspace(18., 38.8, 9)] + [(38.8, y) for y in (-21.2, -18.6, -16., -13.9)]: B.kasten(x - .36, y - .36, .1, .72, .72, .16, H); B.dreh(x, y, [(.25, .34), (.4, .32), (1.6, .31), (3.2, .26), (3.3, .32), (3.5, .38)], H, 14); B.kasten(x - .4, y - .4, 3.48, .8, .8, .24, H, None, H)
    # Altan im Vorhof: Arkaden mit eisernem Geländer
    B.kasten(-8.7, -25.8, -.1, 14.4, 5., .14, 'pave')
    V2 = [(-8.8, -20.9), (-8.8, -25.9), (5.8, -25.9), (5.8, -20.9)]; V2 = V2[::-1]
    for i in range(3):
        a, b = V2[i], V2[i + 1]; L = math.dist(a, b); k = 5 if L > 9 else 1; e = (L - .7) / k; w_ = 2.05 if k > 1 else 3.5; h = 3. if k > 1 else 2.95
        o = [oeff(.35 + e * (j + .5), 0, w_, h, 'b') if k > 1 else [(.35 + e / 2 + x, z) for x, z in [(-w_ / 2, 0), (w_ / 2, 0)] + [(w_ / 2 * math.cos(t), 1.75 + 1.2 * math.sin(t)) for t in np.linspace(0, pi, 12)]] for j in range(k)]; B.loch(a, b, 0, [(0, 0), (L, 0), (L, 3.7), (0, 3.7)], o, .55, H); d = (np.array(b) - a) / L; n = np.array([-d[1], d[0]])
        for j in range(k + 1): c = np.array(a) + d * (.35 + e * j if k > 1 else (.45 if j == 0 else L - .45)); B.prisma([tuple(c - d * .2 - n * .1), tuple(c + d * .2 - n * .1), tuple(c + d * .2 + n * .09), tuple(c - d * .2 + n * .09)], 0, 3.6, H)
        for z in (4.05, 4.85): B.leiste([(*(np.array(a) - n * .1), z), (*(np.array(b) - n * .1), z)], .07, .05, 'brd')
        for j in range(int(L / .3) + 1): c = np.array(a) + d * L * j / int(L / .3) - n * .1; B.stab((*c, 3.9), (*c, 4.88), .018, 'brd', 4)
    kr(V2, .22, 3.6, 3.92, H, 'pave')
    B.zug([(27.6, -8.), (33., -8.), (33., -13.4), (27.6, -13.4)], ZS - 3., ZS + 1.2, 'zugd'); B.f([(27.6, -8., ZS + 1.2), (33., -8., ZS + 1.2), (33., -13.4, ZS + 1.2), (27.6, -13.4, ZS + 1.2)], 'rf')
    # ---- Portikus zur Leinstraße: sechs korinthische Säulen vor tiefer Vorhalle ----
    x0, xi, xs, xp, y0, y1 = 22.4, 32.4, 37.9, 39., 21., 49.6; ym = (y0 + y1) / 2; zs = 2.6; za = 14.7; ze = 16.9; zg = 20.45; W = y1 - y0; sl = (zg - ze) / (W / 2 + .9)
    FR = sg.box(x0, y0, xp, y1)
    tw, tz = 2.5, zs + 4.25
    def innen(L):       # drei tiefe Türen, außen zwei Fenster, darüber fünf Halbkreisfenster
        t = [ges(8.6), ges(9.15), ges(za - .4)]
        for k in range(-2, 3):
            u = L / 2 + k * 4.95; t += [*ring(u, 9.35, 3.1, 1.6, .36, H), *fen(u, 9.35, 3.1, 1.6, 'b', 4, 1, 'dark', None)]
            t += [*auf(u - tw / 2 - .2, zs, .4, 4.25, H), *auf(u + tw / 2 + .2, zs, .4, 4.25, H), *auf(u, tz, tw + .8, .42, H)] if abs(k) < 2 else [*auf(u, zs + 1.2, 2.5, 4.35, H), *fen(u, zs + 1.45, 2., 3.85, 'r', 1, 1, 'dark', 'hi' if k > 0 else 'dim')]
        for k in range(6): t += pil(L / 2 + (k - 2.5) * 4.95, zs, za, .95, H) if 0 < k < 5 else []
        return t
    B.wand((xi, y1), (xi, y0), 0, za + .3, N, [innen], umriss(W, za + .3, [(W / 2 + k * 4.95, tw, tz, 'r') for k in (-1, 0, 1)])); B.wand((x0, y0), (x0, y1), Z - .3, ze, N)
    for k in (-1, 0, 1): p_, q_ = laibung(B, (xi, y1), (xi, y0), W / 2 + k * 4.95, [(tw, tz, .7)], H, 'r'); blatt(B, p_, q_, W / 2 + k * 4.95, tw, tz, 'dark', [*fen(tw / 2 + .06, zs + .08, tw - .12, 2.75, 'r', 2, 1, 'brd', 'hi'), *fen(tw / 2 + .06, zs + 2.95, tw - .12, 1.2, 'r', 2, 1, 'brd', 'hi'), *auf(tw / 2 - .06, zs + 1., .05, .9, 'eds'), *auf(tw / 2 + .18, zs + 1., .05, .9, 'eds')], 'r'); B.kasten(xi - .75, ym - k * 4.95 - tw / 2, zs - .2, .9, tw, .24, H)
    B.schrift((xi, ym, tz + .62), (1, 0), .115, 'NIEDERSÄCHSISCHER LANDTAG', 'dark', 0., 'serif', .05)
    for y, s in ((y0, -1), (y1, 1)):          # Seitenwände bis zur Antenstirn
        yy = sorted((y, y - s * 1.)); B.kasten(x0, yy[0], 0, xi - x0 + 1.3, 1., za + .3, N, None, N); B.kasten(xi + .5, min(y - s * 1.1, y + s * .1), zs, .9, 1.2, .5, H); B.kasten(xi + .5, min(y - s * 1.08, y + s * .08), za - 1.3, .88, 1.16, 1.2, H)
    B.kasten(x0 + .1, y0 + .3, 0, xp - x0 + .4, W - .6, zs, H, 'pave')
    st = 7.9       # Treppe zwischen zweiter und fünfter Säule, nach unten seitlich breiter werdend; Wangen aus Quadern mit Geländer
    for i in range(12): e = 13 - i; B.kasten(xp - .5, ym - st - .24 * e, 0 if i == 0 else .2 * i - .05, .5 + .42 * e, 2 * (st + .24 * e), .2 if i == 0 else .25, H)
    for s in (-1, 1):
        ya, yb = sorted((ym + s * (st - .1), ym + s * (W / 2))); B.kasten(xp - .4, ya, 0, 1.5, yb - ya, zs - .25, H); B.kasten(xp - .4, ya - .08, zs - .27, 1.62, yb - ya + .16, .29, H, None, H)
        for z in (.05, .82, 1.6):       # Bossen
            k = 5 if z != .82 else 6; e = (yb - ya) / k
            for i in range(k): B.kasten(xp + 1.05, ya + e * i + .05, z, .13, e - .1, .68, H, None, H)
            B.kasten(xp - .3, yb - .05 if s > 0 else ya - .08, z, 1.32, .13, .68, H, None, H)
        for z in (.12, .95): B.leiste([(xp + .95, ya + .1, zs + z), (xp + .95, yb - .1, zs + z)], .05, .05, 'brd')
        for i in range(int((yb - ya) / .16)): B.stab((xp + .95, ya + .1 + .16 * i, zs), (xp + .95, ya + .1 + .16 * i, zs + (1. if i % 12 == 0 else .95)), .035 if i % 12 == 0 else .011, 'brd', 4)
        y = ym + s * (st + .5); [B.stab((xp + a_, y, z0_), (xp + a_, y, z0_ + .95 + (.02 if a_ < 1.5 else 0)), .028, 'brd', 6) for a_, z0_ in ((1.05, zs - .1), (3., 1.22), (4.95, .3))]; B.stab((xp + 1.05, y, zs + .87), (xp + 4.95, y, 1.25), .03, 'brd', 6)
    def kor(x, y):          # korinthische Säule mit Kanneluren und zwei Blattkränzen
        B.kasten(x - 1., y - 1., zs - .02, 2., 2., .36, H); B.dreh(x, y, [(zs + .32, .98), (zs + .6, .98), (zs + .72, .82), (zs + .86, .9), (zs + 1., .8)], H, 20); B.dreh(x, y, [(zs + .98, .75), (9., .71), (za - 2., .63)], H, 20)
        [B.leiste([(x + r * math.cos(a), y + r * math.sin(a), z) for z, r in ((zs + 1., .73), (9., .69), (za - 2., .61))], .11, .09, H, (math.cos(a), math.sin(a), 0)) for a in np.linspace(0, 2 * pi, 21)[:-1]]
        B.dreh(x, y, [(za - 2.05, .72), (za - 1.92, .72), (za - 1.9, .6), (za - .9, .64), (za - .35, .84), (za - .22, .84)], H, 12)
        for z, h, r, k0 in ((za - 1.9, .72, .62, 0.), (za - 1.5, .85, .66, .5)):
            for i in range(8): w = (i + k0) * pi / 4; e, f = np.array([math.cos(w), math.sin(w)]), np.array([-math.sin(w), math.cos(w)]); p_ = lambda d, k, zz: (*(np.array([x, y]) + e * d + f * k), zz); B.f([p_(r - .02, -.2, z), p_(r - .02, .2, z), p_(r + .14, .17, z + h * .75), p_(r + .14, -.17, z + h * .75)], H); B.f([p_(r + .14, -.17, z + h * .75), p_(r + .14, .17, z + h * .75), p_(r + .3, .08, z + h), p_(r + .3, -.08, z + h)], H); [B.f([p_(r - .02, k * .2, z), p_(r + .14, k * .17, z + h * .75), p_(r + .3, k * .08, z + h), p_(r - .02, k * .06, z + h)], H) for k in (-1, 1)]; B.f([p_(r - .02, -.06, z + h), p_(r - .02, .06, z + h), p_(r + .3, .08, z + h), p_(r + .3, -.08, z + h)], H)
        for w in np.arange(4) * pi / 2 + pi / 4: c = np.array([x, y]) + np.array([math.cos(w), math.sin(w)]) * 1.02; B.dreh(c[0], c[1], [(za - .62, .04), (za - .56, .17), (za - .3, .19), (za - .22, .1)], H, 7)
        B.kasten(x - .98, y - .98, za - .26, 1.96, 1.96, .27, H, None, H)
    for y in np.linspace(y0 + 1., y1 - 1., 6): kor(xs, y)
    # Gebälk, Decke, Giebel, Dach
    kr(FR, 0, za, za + .5, H); kr(FR, .05, za + .48, za + 1.02, H); kr(FR, .13, za + 1., za + 1.12, H); kr(FR, .0, za + 1.1, ze - .3, N); kr(FR, .16, ze - .62, ze - .5, H)
    for a, b in (((xp, y1), (xp, y0)), ((x0, y1), (xp, y1)), ((xp, y0), (x0, y0))):         # Zahnschnitt und Rankenfries
        a, b = np.array(a), np.array(b); L = math.dist(a, b); d = (b - a) / L; n = np.array([-d[1], d[0]]); k = round(L / .62)
        for j in range(k): c = a + d * L * (j + .5) / k; B.prisma([tuple(c - d * .15 - n * .05), tuple(c + d * .15 - n * .05), tuple(c + d * .15 + n * .5), tuple(c - d * .15 + n * .5)], ze - .52, ze - .3, H, None, H)
        k = round(L / 1.1)
        for j in range(k): c = a + d * L * (j + .5) / k; r_ = lambda u, z: (*(c + d * u + n * .06), za + 1.36 + z); B.f([r_(-.34, 0), r_(0, -.15), r_(.34, 0), r_(0, .15)], H); [B.f([r_(s * .55 - .1, -.12), r_(s * .55 + .1, -.12), r_(s * .55 + .16, .06), r_(s * .55, .17), r_(s * .55 - .16, .06)], H) for s in ((-1, 1) if j == 0 else (1,))]
    kr(FR, .62, ze - .32, ze - .08, H); kr(FR, .8, ze - .1, ze + .04, H)
    for xg, dir_ in ((xp, 1), (x0, -1)):         # Giebelfelder
        a, b = ((xg, y1), (xg, y0)) if dir_ > 0 else ((xg, y0), (xg, y1)); h = sl * W / 2; B.wand(a, b, ze, ze + h + .3, N, [], [(0, h - .0), (W / 2, 0), (W, h), (W, h + .3), (0, h + .3)])
    kz = lambda y: ze + (W / 2 + .9 - abs(y - ym)) * sl
    for s in (-1, 1):
        ya = ym + s * (W / 2 + .9)
        for t0, t1, u0, u1, mt in ((.0, .17, x0 - .8, xp + .85, 'kbr'), (-.2, .02, x0 - .7, xp + .66, H), (-.62, -.18, x0 - .1, xp + .2, H)):          # Dachplatte und steigendes Gesims: durchgehende Körper
            Q_ = [(u, *p) for u in (u0, u1) for p in ((ya, ze + t0), (ya, ze + t1), (ym, zg + t1), (ym, zg + t0))]; F = [Q_[:4], Q_[4:]] + [[Q_[i], Q_[(i + 1) % 4], Q_[(i + 1) % 4 + 4], Q_[i + 4]] for i in range(4)]; [B.f(f, mt) for f in F]
        for j in range(20): y = ym + s * (W / 2) * (j + .5) / 20; z = kz(y) - .42; B.prisma([(xp + .1, y - .15), (xp + .52, y - .15), (xp + .52, y + .15), (xp + .1, y + .15)], z, z + .3, H, None, H)
    plastik(B, 'loewe', xp + .3, ym + 1.95, ze + .04, 2.1, (0, -1), H); plastik(B, 'loewe', xp + .3, ym - 1.95, ze + .04, 2.1, (0, 1), H)      # Wappen zwischen zwei Schildhaltern
    for r_, t in ((.95, .22), (.72, .32)): o = [(ym + r_ * .8 * math.cos(w), ze + 1.15 + r_ * math.sin(w)) for w in np.linspace(0, 2 * pi, 17)[:-1]]; B.f([(xp + t, *p) for p in o], H); [B.f([(xp + t, *p), (xp + t, *k), (xp - .05, *k), (xp - .05, *p)], H) for p, k in zip(o, o[1:] + o[:1])]
    B.kasten(xp - .1, ym - .5, ze + 2.05, .42, 1., .22, H); [B.kasten(xp - .1, ym + k * .34 - .1, ze + 2.25, .38, .2, .3, H) for k in (-1, 0, 1)]
    for s in (-1, 1):       # Rankenwerk und Trophäen neben dem Wappen
        ranken(B, xp + .02, [(ym + s * 3.75, ze + 1.0, .72, s), (ym + s * 5.3, ze + .85, .6, -s), (ym + s * 6.65, ze + .7, .48, s), (ym + s * 7.8, ze + .58, .38, -s), (ym + s * 8.75, ze + .48, .28, s)])
        for a_, l_ in ((.95, 2.1), (1.2, 2.45), (1.42, 2.6)): B.stab((xp + .12, ym + s * .5, ze + .7), (xp + .12, ym + s * (.5 + l_ * math.cos(a_)), ze + .7 + l_ * math.sin(a_)), .06, H, 6)
    # Zwischenbau südlich des Portikus
    B.kasten(24., 49., 0, 6.8, 10., ZS, N, 'rf'); nische(np.array([31.25, 58.95]), np.array([31.25, 49.6]), np.array([1., 0]), 0, ZS - .35, .5, N); B.wand((31.25, 58.95), (31.25, 49.6), 0, ZS - .35, N, [ges(6.3), ges(8.9), *ring(4.6, 0, 3., 5.2, .42, H), *relief_(4.6, 7.3, 2.6, .95), *auf(4.6, 9.5, 2.5, 3.3, H), *fen(4.6, 9.8, 1.7, 2.6, 'r', 2, 4, 'ws'), *[t for u in (.5, 8.85) for t in auf(u, 0, .9, ZS - 1.4, H)]], umriss(9.35, ZS - .35, [(4.6, 3., 5.2, 'b')])); p_, q_ = laibung(B, (31.25, 58.95), (31.25, 49.6), 4.6, [(3., 5.2, .25), (2.7, 5.05, .42)], H); blatt(B, p_, q_, 4.6, 2.7, 5.05, 'holz', fuellungen(1.41, .15, 2.5, 3.5, 4, 3, 'holz') + lin([(1.41, .05), (1.41, 5.)])); kr(sg.box(24., 49., 31.25, 59.), .45, ZS - .4, ZS + .02, H, 'blei')
    # ---- Plenarbau Süd: fensterlose Natursteinhülle über verglastem Erdgeschoss ----
    a, b, c, d = -20.4, 31., 57.6, 86.; zp = 14.6; zu = 2.35; MA = 'be'; FX = (.118, .27, .424, .576, .722, .875)
    def plen(i, L):       # Marmorplatten; Süden sechs hohe Fensterschlitze, Leinstraße geschlossen, Leineseite vier kleine Fenster
        us = [L * f for f in FX] if i == 0 else []; n = round(L / 2.6); xs_ = [L * k / n for k in range(1, n)]
        t = [q for z in np.arange(zu + 2.45, zp - .5, 2.45) for x0_, x1_ in zip([.03] + [u + 1.4 for u in us], [u - 1.4 for u in us] + [L - .03]) for q in auf((x0_ + x1_) / 2, z, x1_ - x0_, .03, 'eds')] + [q for x in xs_ if all(abs(x - u) > 1.6 for u in us) for q in auf(x, zu + .03, .03, zp - zu - .2, 'eds')]
        t += [q for u in us for q in auf(u, 2.95, 2.7, 11.4, 'dark') + fen(u, 3.05, 2.45, 11.1, 'r', 1, 5, 'dark', 'dim')]
        if i == 3: t += [q for k in range(4) for q in fen(L * .52 + k * 2.2, 4.9, 1.6, 2.6, 'r', 1, 1, 'dark', 'hi')]
        return t
    E = [(a, d), (b, d), (b, c), (a, c)]; B.zug(E, zu, zp, MA, plen); B.f([(*p, zu) for p in E], MA); B.f([(*p, zu) for p in E][::-1], MA); kr(E, .1, zp - .12, zp + .1, 'kbr', 'rf')
    g_ = .7; E2 = [(a + g_, d - g_), (b - g_, d - g_), (b - g_, c + g_), (a + g_, c + g_)]; B.zug(E2, 0, zu + .1, 'dark', lambda i, L: [q for j_ in range(int(L / 2.6)) for q in fen(L / int(L / 2.6) * (j_ + .5), .12, 2.35, 2.1, 'r', 1, 1, 'dark', None)] if i in (0, 1) else []); B.f([(*p, .02) for p in [(a - .3, d + .3), (b + .3, d + .3), (b + .3, c), (a - .3, c)]], 'pave')
    B.kasten(a + (b - a) * .55, d - 1.2, 0, (b - a) * .45, 1.2, zu + .05, MA); B.kasten(a, d - 1.2, 0, (b - a) * .14, 1.2, zu + .05, MA); B.kasten(a, c, 0, 1.2, d - c, zu + .05, MA)
    for y, z, k in ((79.5, 11.4, 0), (72.6, 10.2, 1), (65.8, 9.2, 2)): windgott(B, b + 1.05, y, z, k)
    B.kasten(a - 1.3, c + (d - c) * .52 - 1.4, 4.35, 1.4, 9.6, .22, H, 'pave', H); yb = c + (d - c) * .52 - 1.35
    [B.stab((a - 1.24, yb + 9.5 * k / 24, 4.5), (a - 1.24, yb + 9.5 * k / 24, 5.45), .02, 'brd', 4) for k in range(25)]; B.leiste([(a - 1.24, yb, 5.45), (a - 1.24, yb + 9.5, 5.45)], .07, .05, 'brd'); [B.stab((a - 1.24, y, 5.45), (a, y, 5.45), .025, 'brd', 4) for y in (yb, yb + 9.5)]
    # Saaldach: gestrecktes Achteck mit flachem First und vier Luken (Luftbild)
    u0, u1, v0, v1, f_ = -12.6, 22.6, 60.6, 78., 4.6; T = [(u0, v1 - f_), (u0 + f_, v1), (u1 - f_, v1), (u1, v1 - f_), (u1, v0 + f_), (u1 - f_, v0), (u0 + f_, v0), (u0, v0 + f_)]; vm = (v0 + v1) / 2; q0, q1 = (u0 + 5.5, vm, 19.1), (u1 - 5.5, vm, 19.1); B.zug(T, zp - .3, 17.3, 'kbr', lambda i, L: [t for k in range(1, int(L / .9)) for t in lin([(L * k / int(L / .9), zp), (L * k / int(L / .9), 17.1)])]); T = list(sg.Polygon(T).buffer(.35, join_style='mitre').exterior.coords)[:-1]; kr(T, 0, 17.1, 17.32, 'kbr')
    T = [p for p in T] if sg.LinearRing(T).is_ccw is False else T[::-1]
    for A_, C_ in zip(T, T[1:] + T[:1]): k0, k1 = (q0 if p[0] < 5 else q1 for p in (A_, C_)); fl = [(*A_, 17.32), (*C_, 17.32), k1] + ([k0] if k0 != k1 else []); B.f(fl, 'kbr')
    for x in (2.2, 7.8):
        for y in (67.2, 71.4): B.kasten(x - .8, y - .6, 17.6, 1.6, 1.2, 1.62, 'kbr', 'zugd')
    B.kasten(-6., 26.6, Z - .1, 25., 15., 1., 'zugd'); B.kasten(-5.6, 27., Z + .8, 24.2, 14.2, .2, 'glh'); [B.leiste([(x, 27., Z + 1.02), (x, 41.2, Z + 1.02)], .14, .1, 'ws') for x in np.linspace(-5.6, 18.6, 9)]; [B.leiste([(-5.6, y, Z + 1.02), (18.6, y, Z + 1.02)], .12, .1, 'ws') for y in np.linspace(27, 41.2, 6)]
    for x, y, w_, l_, h in ((-10., 46.4, 7., 3., 2.6), (0., 45., 12., 2.4, 2.), (14., 47., 5., 5., 2.8), (-10.6, 30., 2.2, 14., 1.6), (21., 32., 1.2, 14., 1.6), (-8., 52., 16., 2.6, 2.)): B.kasten(x, y, Z - .1, w_, l_, h, 'zugs')
    for K_ in ([(-12., 58.6), (20., 58.6)], [(-12., 57.), (8., 57.)], [(-12.4, 58.6), (-12.4, 45.)], [(20.6, 58.6), (20.6, 46.)], [(-3., 57.), (-3., 48.)], [(8., 57.), (8., 47.)], [(13., 58.6), (13., 50.)]): B.stab((*K_[0], Z + 1.5), (*K_[1], Z + 1.5), .55, 'zugs', 8); [B.kasten(x - .6, y - .6, Z - .1, 1.2, 1.2, 2.25, 'zugs') for x, y in K_]
    B.kasten(-20.2, 50., 0, 6., 8., Z - .02, N); B.kasten(-22.2, 16.4, Z - .6, 6., 11.4, 5.4, D, 'rf'); kr(sg.box(-22.2, 16.4, -16.2, 27.8), .2, 18.5, 18.85, H, 'rf')
