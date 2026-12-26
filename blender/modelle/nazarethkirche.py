# Nazarethkirche (Südstadt, 1907): neuromanisch, dunkler Bruchstein; Grundriss und Höhen aus Luftbild/Höhenmodell (LGLN), Gliederung nach Fotos (Wikimedia Commons)
# Dächer schneiden sich genau in den Kehlen, Traufen und Helme haben eine geschlossene Untersicht, unter jeder Traufe liegt ein Gesims.
from modell import *
import shapely.geometry as sg, shapely.ops as so
KIRCHE = 2; BLICK = 2.3
D, H = 'dq', 'dh'          # dunkler Bruchstein, hellerer Werkstein
_e = lambda v: np.array(v, float) / np.linalg.norm(v)
# ---- Bausteine ----
def quader(B, m, n, b0, b1, e0, e1, z0, z1, mat, oben=None):       # Quader an einer Wand: m Punkt, n nach außen, b entlang, e nach außen; ringsum zu
    n = _e(n); u = np.array([n[1], -n[0]]); m = np.array(m, float); B.prisma([tuple(m + u * b + n * e) for b, e in ((b0, e0), (b1, e0), (b1, e1), (b0, e1))], z0, z1, mat, oben, mat)
def profil(B, m, n, b0, b1, P, mat):            # Querschnitt P = [(e, z)…] über die Breite b0…b1 gezogen, mit Stirnflächen
    n = _e(n); u = np.array([n[1], -n[0]]); m = np.array(m, float); Q = lambda b, p: (*(m + u * b + n * p[0]), p[1])
    for b in (b0, b1): B.f([Q(b, p) for p in P], mat)
    for p, q in zip(P, P[1:] + P[:1]): B.f([Q(b0, p), Q(b1, p), Q(b1, q), Q(b0, q)], mat)
def strang(B, P, n, v0, v1, d0, d1, mat):       # Abdeckung/Bogenlauf als voller Körper entlang P (senkrechte Ebene mit Normale n): Tiefe v0…v1 entlang n, d0 unter und d1 über der Linie, auf Gehrung
    P = [np.array(p, float) for p in P]; n = _e((*n[:2], 0)); T = [_e(b - a) for a, b in zip(P, P[1:])]; q = [np.cross(n, t) for t in T]; k = max(q, key=lambda v: abs(v[2]))[2]; q = [v * (1 if k > 0 else -1) for v in q]
    N = [q[0]] + [(a + b) / max(.35, 1 + a @ b) for a, b in zip(q, q[1:])] + [q[-1]]; R = [[p + N_ * d + n * v for d, v in ((d0, v0), (d1, v0), (d1, v1), (d0, v1))] for p, N_ in zip(P, N)]
    for a, b in zip(R, R[1:]):
        for i in range(4): j = (i + 1) % 4; B.f([a[i], b[i], b[j], a[j]], mat)
    B.f(R[0], mat); B.f(R[-1], mat)
def sims(B, P, z, mat=D, aus=.26, hoch=.42, zu=True):      # umlaufendes Gesims über dem Grundriss P (Außenseite rechts in Laufrichtung), auf Gehrung: Unterschneidung, Platte, schräge Oberseite
    P = [np.array(p, float) for p in P]; k = len(P); T = [_e(P[(i + 1) % k] - P[i]) for i in range(k if zu else k - 1)]; N = [np.array([-t[1], t[0]]) for t in T]; R = []
    for i in range(k):
        a, b = (N[i - 1], N[i]) if zu or 0 < i < k - 1 else ((N[0],) * 2 if i == 0 else (N[-1],) * 2); q = (a + b) / max(.3, 1 + a @ b); R.append([(*(P[i] + q * e), z + y) for e, y in ((-.05, -hoch * .5), (aus * .45, -hoch * .5), (aus, -hoch * .12), (aus, hoch * .1), (-.05, hoch * .5))])
    for i in range(k if zu else k - 1):
        for j in range(5): B.f([R[i][j], R[(i + 1) % k][j], R[(i + 1) % k][(j + 1) % 5], R[i][(j + 1) % 5]], mat)
    if not zu: B.f(R[0], mat); B.f(R[-1], mat)
def pfeiler(B, m, n, b, stufen, bk=.7):      # Strebepfeiler: stufen [(z0, z1, Ausladung)…], schräge Steinabdeckungen
    for i, (z0, z1, a) in enumerate(stufen):
        nx = stufen[i + 1][2] if i + 1 < len(stufen) else 0.; quader(B, m, n, -b / 2, b / 2, -bk, a, z0, z1 + .02, D); g = b / 2 + .06; e = nx - .08; profil(B, m, n, -g, g, [(e, z1 - .13), (a + .09, z1 - .13), (a + .09, z1 + .03), (e, z1 + (a - e) * 1.1)], H)
def rund(w, h, k=8, z=0.):        # Rundbogen: offener Zug vom linken Fuß über den Scheitel zum rechten
    r = w / 2; return [(-r, z)] + [(-r * math.cos(t), z + h - r + r * math.sin(t)) for t in np.linspace(0, pi, 2 * k + 1)] + [(r, z)]
def ebene(B, m, n, e, z0, G, mat, lit=0.):      # ebene Fläche G (u, z) vor der Wand
    n = _e(n); B.platte((*(np.array(m, float) + n * e), z0), (n[1], -n[0], 0), (0, 0, 1), G, mat, lit, (*n, 0))
def portal(B, m, n, z0, w, h, k, db, dh, dt, e, mat, tief=.12):      # gestufte Laibung; gibt Breite, Höhe und Ebene der Tür zurück
    n = _e(n); u = np.array([n[1], -n[0]]); m = np.array(m, float); O = [rund(w - 2 * db * i, h - dh * i, 8) for i in range(k + 1)]; Q = lambda p, d: (*(m + u * p[0] + n * d), z0 + p[1])
    for i in range(k + 1):
        e1 = e - dt if i < k else e - tief
        for p, q in zip(O[i], O[i][1:]): B.f([Q(p, e), Q(q, e), Q(q, e1), Q(p, e1)], mat[i % len(mat)])
        e = e1
        if i < k: ebene(B, m, n, e, z0, sg.Polygon(O[i]).difference(sg.Polygon(O[i + 1])), mat[i % len(mat)])
    return w - 2 * db * k, h - dh * k, e
def tuerblatt(B, m, n, z0, w, h, ht, e, feld_, holz='holz'):          # zweiflügelige Tür mit Füllungen und Bändern, Sturz, Bogenfeld
    G = sg.Polygon(rund(w, h, 8)); ebene(B, m, n, e, z0, G.intersection(sg.box(-w, 0, w, ht)), holz); T = G.intersection(sg.box(-w, ht, w, h + 1))
    if feld_ == 'wn': n_ = _e(n); u = np.array([n_[1], -n_[0]]); B.f([(*(np.array(m, float) + u * x + n_ * e), z0 + y) for x, y in list(T.exterior.coords)[:-1]], 'wn', .9)
    else: ebene(B, m, n, e, z0, T, feld_)
    quader(B, m, n, -w / 2 - .02, w / 2 + .02, e - .05, e + .1, z0 + ht - .1, z0 + ht + .14, H); quader(B, m, n, -.04, .04, e - .02, e + .06, z0, z0 + ht - .1, holz); b = w / 2
    for s in (-1, 1):
        for a, c in ((.05, .32), (.37, .64), (.69, .95)): x0, x1 = sorted((s * .1, s * (b - .1))); quader(B, m, n, x0, x1, e - .02, e + .035, z0 + ht * a, z0 + ht * c, holz)
        for c in (.345, .665): x0, x1 = sorted((s * .16, s * b)); quader(B, m, n, x0, x1, e - .02, e + .05, z0 + ht * c - .035, z0 + ht * c + .035, 'iron')
        quader(B, m, n, s * .1 - .03, s * .1 + .03, e, e + .11, z0 + ht * .43, z0 + ht * .47, 'gold')
def grossfenster(u, z, w, h, lit=None):        # großes Rundbogenfenster: drei Bahnen mit zwei Steinpfosten, Kämpfer, breite gestufte Laibung
    t = auf(u, z - .1, w + 1., h + .6, 'sd', 'b') + auf(u, z - .1, w + .5, h + .35, H, 'b') + fen(u, z, w, h, 'b', 1, 1, H, lit); f = lambda x: z + h - w / 2 + math.sqrt(max(0., w * w / 4 - x * x))
    fein = [{'z': False, 'p': [(u + x, z), (u + x, f(x) - .05)]} for x in (-w / 3, 0, w / 3)] + [{'z': False, 'p': [(u - math.sqrt(max(.05, w * w / 4 - max(0, y - h + w / 2) ** 2)) + .03, z + y), (u + math.sqrt(max(.05, w * w / 4 - max(0, y - h + w / 2) ** 2)) - .03, z + y)]} for y in np.arange(.7, h - .5, .75)]
    return t + [{'c': 'mul r:dark', 's': fein, 'b': .05}]
def pfosten(B, a, b, U, z, w, h):        # Steinpfosten und Kämpfer der großen Fenster als Körper in der Laibung
    a, b = np.array(a, float), np.array(b, float); t = _e(b - a); n = np.array([-t[1], t[0]])
    for u in U: p = a + t * u; [quader(B, p + t * k * w / 6, n, -.13, .13, -.45, -.08, z - .02, z + h - .12, H) for k in (-1, 1)]; quader(B, p, n, -w / 2 - .05, w / 2 + .05, -.45, -.03, z + h * .4 - .14, z + h * .4 + .14, H)
def rundfenster(u, z, w, h, nz=2, **k): return bogen(u, z, w, h, .26) + fen(u, z, w, h, 'b', 2, nz, **k)
def friesband(B, a, b, u0, u1, z, m, hoch=.75, vor=.2, mat=H):        # Rundbogenfries als vorstehendes Band auf Kragsteinen, m Bögen
    a, b = np.array(a, float), np.array(b, float); t = _e(b - a); n = np.array([-t[1], t[0]]); w = (u1 - u0) / m; s = w * .16; r = w / 2 - s
    P = [(u0, hoch), (u0, 0)] + [(u0 + w * j + x, y) for j in range(m) for x, y in [(s, 0), (s, .12)] + [(w / 2 - r * math.cos(v), .12 + r * math.sin(v)) for v in np.linspace(0, pi, 7)[1:-1]] + [(w - s, .12), (w - s, 0)]] + [(u1, 0), (u1, hoch)]
    F = sg.Polygon(P).buffer(0); B.platte((*(a + n * vor), z), (*t, 0), (0, 0, 1), F, mat, 0., (*n, 0)); R = list(F.exterior.coords); Q = lambda p, e: (*(a + t * p[0] + n * e), z + p[1])
    for p, q in zip(R, R[1:]): B.f([Q(p, vor), Q(q, vor), Q(q, -.04), Q(p, -.04)], mat)
def helm(B, P, z, spitze, mat, ue, rippe=True):        # Pyramidendach mit geschlossener Untersicht
    c = np.mean(P, 0); Q = [np.array(p) + _e(np.array(p) - c) * ue for p in P]; B.f([(*p, z) for p in Q], mat)
    for i in range(len(Q)):
        a, b = Q[i], Q[(i + 1) % len(Q)]; B.f([(*a, z), (*b, z), spitze], mat); B.f([(*a, z), (*b, z), (*b, z - .1), (*a, z - .1)], mat)
        if rippe: B.leiste([(*a, z), spitze], .16, .08, mat, (*(a - c), 1.))
    B.f([(*p, z - .1) for p in Q], mat)
def bau(B):
    W0, X1 = -23.3, 11.8; YS, YN = 6.7, -12.; zf = 24.; st = 1.12; ZS = lambda y: zf - abs(y) * st; zS = ZS(YS); zN = ZS(YN)
    # ---- Schiff ----
    B.wand((-13.9, YS), (X1, YS), 0, zS - .03, D, [t for i in range(5) for t in grossfenster(2.85 + i * 5.05, 5.55, 3., 5.9)] + [t for i in range(3) for t in rundfenster(2.85 + i * 5.05, 1.9, .9, 1.6)]); pfosten(B, (-13.9, YS), (X1, YS), [2.85 + i * 5.05 for i in range(5)], 5.55, 3., 5.9); sims(B, [(-13.9, YS), (X1, YS)], zS - .5, H, .32, .5, False)
    for i in range(6): pfeiler(B, (-13.55 + i * 5.05 + (.35 if i == 0 else -.1 if i == 5 else 0), YS), (0, 1), .95, [(0, 4.6, 1.25), (4.6, 11.6, .8)])
    B.wand((X1, YS), (X1, YN), 0, zf, D, [], [(0, zf - zS), (YS, 0), (YS - YN, zf - zN), (YS - YN, zf), (0, zf)]); strang(B, [(X1, YS + .5, ZS(YS + .5)), (X1, 0, zf + .06), (X1, YN - .45, ZS(YN - .45))], (1, 0), -.5, .22, -.22, .2, H)
    # ---- Nordseite: zwei Quergiebel mit je zwei großen Fenstern ----
    zt, zg, b, ng = 13.4, 22., 4.75, YN - .1; dg = (zg - zt) / b; G1, G2 = -9.35, .75
    for xm, links, rechts in ((G2, 0., .35), (G1, .35, .95)):
        L = links + 2 * b + rechts; bl = b + links; t = [q for v in (bl - 2.12, bl + 2.12) for q in grossfenster(v, 5.55, 2.9, 5.9) + rundfenster(v, 1.9, .85, 1.6)]
        P_ = [(0, bl * dg), (bl, 0), (L, (b + rechts) * dg), (L, zg), (0, zg)]; B.wand((xm + bl, ng), (xm + bl - L, ng), 0, zg, D, t, P_); pfosten(B, (xm + bl, ng), (xm + bl - L, ng), (bl - 2.12, bl + 2.12), 5.55, 2.9, 5.9); sims(B, [(xm + b, ng), (xm - b, ng)], zt - .15, H, .24, .42, False)
        quader(B, (xm, ng), (0, -1), -.17, .17, -.1, .2, 15.2, zg - .9, H); profil(B, (xm, ng), (0, -1), -.17, .17, [(-.05, 14.6), (.2, 15.25), (-.05, 15.25)], H)          # Steinrippe im Giebelfeld
        oa, ob = (.35, .5) if xm == G2 else (.5, .35); strang(B, [(xm - b - oa, ng, zt - oa * dg + .05), (xm, ng, zg + .05), (xm + b + ob, ng, zt - ob * dg + .05)], (0, -1), -.5, .28, -.12, .26, 'cu')
        for x in ((-4.3, xm, xm + b - .15) if xm == G2 else (xm - b + .1, xm)): pfeiler(B, (x, ng), (0, -1), .95, [(0, 4.6, 1.3), (4.6, 11.4, .85)])
    B.wand((G2 + b, YN + 2.6), (G2 + b, ng), 0, zt, D, [])
    B.wand((X1, YN), (G2 + b - .1, YN), 0, zN - .03, D, rundfenster(3.4, 5.4, 1., 3., 3)); sims(B, [(X1, YN), (G2 + b, YN)], zN - .5, H, .3, .5, False)
    quader(B, (-4.3, ng), (0, -1), -.42, .42, -.3, .36, 12.4, 13.6, 'cu', 'cu'); B.stab((-4.6, ng - .2, 12.5), (-5.05, ng - .16, 11.9), .07, 'cu', 6)          # Rinnenkasten in der Kehle
    for x in (-4.3 - .75, 6.45): z1 = 11.95 if x < 0 else 9.6; B.stab((x, ng - .16 if x < 0 else YN - .18, .3), (x, ng - .16 if x < 0 else YN - .18, z1), .07, 'cu', 6)         # Fallrohre
    # ---- Dächer: alle Kehlen ausgerechnet ----
    X_ = -18.55; zq = 23.5; ze = 16.8; dq = (zq - ze) / 4.75; oe = 5.15; yv = lambda z: (zf - z) / st; za = zq - oe * dq; e1 = X1 - .3; ys = 9.9; xw = W0 - .05
    M = lambda x, y: (x, y, ZS(y)); Vq = lambda o: (X_ + o, yv(zq - abs(o) * dq), zq - abs(o) * dq)
    B.f([M(X_, 0), Vq(0), Vq(oe), M(X_ + oe, YS + .45), M(e1, YS + .45), M(e1, 0)], 'tl'); ow = X_ - xw; B.f([M(xw, 0), Vq(-ow), Vq(0), M(X_, 0)], 'tl')
    B.f([(X_, ys - .1, zq), Vq(0), Vq(oe), (X_ + oe, ys - .1, za)], 'tl'); B.f([(X_, ys - .1, zq), Vq(0), Vq(-ow), (X_ - ow, YS, zq - ow * dq), (X_ - ow, YS + .02, zq - ow * dq), (X_ - oe, YS + .02, za), (X_ - oe, ys - .1, za)], 'tl')
    nv = lambda xm, o: (xm + o, -yv(zg - abs(o) * dg), zg - abs(o) * dg); yt = -5.05; ot = (zq - ZS(yt)) / dq; wq = lambda o: (X_ + o, -yv(zq - abs(o) * dq), zq - abs(o) * dq)
    B.f([M(X_, 0), M(e1, 0), M(e1, YN - .4), M(G2 + b - .1, YN - .4), nv(G2, b - .1), nv(G2, 0), nv(G2, -5.05), nv(G1, 0), nv(G1, -5.75), (-15.1, yt, ZS(yt)), wq(ot), wq(0)], 'tl')
    B.f([M(xw, 0), M(X_, 0), wq(0), wq(-ot), (xw, yt, ZS(yt))], 'tl'); [B.f([wq(0), (X_, yt, zq), wq(k * ot)], 'tl') for k in (-1, 1)]
    for xm, l, r in ((G2, 5.05, b + .35), (G1, 5.75, 5.05)):
        for k, o in ((-1, l), (1, r)): B.f([(xm, ng + .1, zg), (xm + k * o, ng + .1, zg - o * dg), nv(xm, k * o), nv(xm, 0)], 'tl')
        B.leiste([(xm, ng + .3, zg), nv(xm, 0)], .34, .13, 'tl'); [B.leiste([nv(xm, k * o), nv(xm, 0)], .3, .05, 'blei', (k * .6, -.5, 1)) for k, o in ((-1, l), (1, r))]
    B.f([(G1 + 5.05 - .35, ng + .1, 13.55), (G1 + 5.05 + .35, ng + .1, 13.55), (G1 + 5.05 + .35, -9.3, 13.55), (G1 + 5.05 - .35, -9.3, 13.55)], 'blei')              # Bleirinne zwischen den Giebeln
    B.leiste([(xw, 0, zf), (e1, 0, zf)], .4, .15, 'tl'); B.leiste([(X_, ys - .3, zq), Vq(0)], .36, .13, 'tl'); B.leiste([(X_, yt, zq), wq(0)], .36, .13, 'tl'); [B.leiste([Vq(o), Vq(0)], .3, .05, 'blei', (np.sign(o) * .5, .5, 1)) for o in (oe, -ow)]
    [B.leiste([wq(k * ot), wq(0)], .3, .05, 'blei', (k * .5, -.5, 1)) for k in (-1, 1)]; B.leiste([(X_ + oe, YS + .45, ZS(YS + .45) - .06), (X1 - .2, YS + .45, ZS(YS + .45) - .06)], .18, .17, 'blei', (0, 1, 0)); B.leiste([(G2 + b + .1, YN - .4, ZS(YN - .4) - .06), (X1 - .2, YN - .4, ZS(YN - .4) - .06)], .18, .17, 'blei', (0, -1, 0))
    # ---- Westfront ----
    xf = W0 - .15; a, b_ = (xf, -5.), (xf, YS + .1); L = 11.8; mu = 5.; uf = 5.7; acht = so.unary_union([sg.Point(.74 * math.cos(q), .74 * math.sin(q)).buffer(.4, 5) for q in np.linspace(0, 2 * pi, 9)[:-1]] + [sg.Point(0, 0).buffer(.8, 6)]); O8 = [(uf + x, 10.6 + y) for x, y in acht.exterior.coords][:-1]
    T = [auf(L - .5, 0, 1., 15.2, H), auf(.62, 0, 1.24, 15.2, H), auf(uf, 9., 3.2, 3.2, 'sd', 'o'), auf(uf, 9.2, 2.8, 2.8, H, 'o'), auf(uf, 9.35, 2.5, 2.5, 'sd', 'o'), {'c': 'wn hi r:dark', 's': [{'p': O8}]}, {'c': 'mul r:dark', 'b': .07, 's': [{'z': False, 'p': [(uf, 10.6), (uf + 1.08 * math.cos(q), 10.6 + 1.08 * math.sin(q))]} for q in np.linspace(0, 2 * pi, 9)[:-1]] + [{'z': True, 'p': [(uf + .5 * math.cos(q), 10.6 + .5 * math.sin(q)) for q in np.linspace(0, 2 * pi, 13)[:-1]]}]},
         [rundfenster(uf + k * .95, 15.75, .66, 1.75, 2) for k in (-1, 0, 1)], [bogen(v, 2., 1.7, 2.75, .28) + fen(v, 2.1, .95, 2.1, 'b', 2, 3, H) for v in (2.35, 9.35)], auf(5., 20.3, .55, 1.25, 'dark', 'b'), bogen(5., 20.3, .55, 1.25, .22),
         [auf(u0 + (u1 - u0) * .5, 13.55, u1 - u0, 1.1, 'sd') for u0, u1 in ((1.45, 2.65), (3.35, 8.05), (8.75, 10.65))], [auf(u0 + (u1 - u0) * (i + .5) / n, 13.72, (u1 - u0) / n * .74, .76, 'rk') for u0, u1, n in ((1.45, 2.65, 2), (3.35, 8.05, 7), (8.75, 10.65, 3)) for i in range(n)]]
    B.wand(a, b_, 0, zf, D, T, [(0, 5 * st), (mu, 0), (L, 6.8 * st), (L, zf), (0, zf)]); friesband(B, a, b_, 2.7, 7.6, 18.25, 7, .6, .2)
    B.f([(xf, b_[1], 0), (W0 + .3, b_[1], 0), (W0 + .3, b_[1], zS), (xf, b_[1], zS)], D); B.f([(xf, -5., 0), (W0 + .4, -5., 0), (W0 + .4, -5., ZS(5.)), (xf, -5., ZS(5.))], D)
    strang(B, [(xf, -5.3, ZS(5.3)), (xf, 0, zf + .1), (xf, YS + .45, ZS(YS + .45))], (-1, 0), -.5, .3, -.22, .24, H)
    for u in (3., 8.4):          # Halbsäulen mit Kragstein und Kapitell, darüber Lisene
        y = -5. + u; B.dreh(xf, y, [(7.2, .02), (7.7, .26), (7.95, .28), (8.05, .17), (12.9, .16), (13., .24), (13.35, .3), (13.5, .3)], H, 8); quader(B, (xf, y), (-1, 0), -.34, .34, -.1, .3, 13.45, 13.65, H); quader(B, (xf, y), (-1, 0), -.26, .26, -.1, .2, 13.6, 15.2, H)
    sims(B, [(xf, -4.9), b_], 15.35, H, .3, .5, False); sims(B, [(xf, -4.9), b_], 7.05, H, .18, .34, False)
    # Portal: gestufte Rundbogenlaibung, Bogenfeld, Säulen, steiler Giebel
    mp = (xf, uf - 5.); n = (-1, 0); e = 1.; P = lambda x, d, z: (xf - d, mp[1] + x, z); z0 = .3; bp = 1.95; fu, fi = 4.5, 7.6
    V = sg.Polygon([(-bp, 0), (bp, 0), (bp, fu - z0), (0, fi - z0), (-bp, fu - z0)]).difference(sg.Polygon(rund(2.7, 4.35, 10))); ebene(B, mp, n, e, z0, V, D); [B.f([P(k * bp, -.4, 0), P(k * bp, e, 0), P(k * bp, e, fu), P(k * bp, -.4, fu)], D) for k in (-1, 1)]; sp = (fi - fu) / bp
    for k in (-1, 1): B.f([P(k * (bp + .2), -.3, fu - .2 * sp + .05), P(k * (bp + .2), e + .15, fu - .2 * sp + .05), P(0, e + .15, fi + .05), P(0, -.3, fi + .05)], H)
    quader(B, mp, n, -bp, bp, -.3, e - .02, 0, z0, H); [quader(B, mp, n, -bp - .25 - .3 * i, bp + .25 + .3 * i, -.3, e + .35 * (i + 1), 0, z0 - .13 * (i + 1), H) for i in range(2)]
    w1, h1, e_ = portal(B, mp, n, z0, 2.7, 4.35, 3, .17, .17, .2, e, [H, D], .14); tuerblatt(B, mp, n, z0, w1, h1, 2.62, e_, 'sd', 'hex:2f4d5c'); r = w1 / 2 - .14; ebene(B, mp, n, e_ + .05, z0 + 2.9, sg.Polygon([(r * math.cos(q), r * .86 * math.sin(q)) for q in np.linspace(0, pi, 12)]), H); strang(B, [P(-w1 / 2 + .1, 0, z0 + 2.86), P(0, 0, z0 + 3.12), P(w1 / 2 - .1, 0, z0 + 2.86)], n, e_ - .05, e_ + .13, -.05, .05, H)
    strang(B, [P(x, 0, z) for x, z in rund(2.95, 4.5, 12, z0)], n, e - .15, e + .1, -.02, .22, H); strang(B, [P(-bp - .2, 0, fu - .2 * sp), P(0, 0, fi), P(bp + .2, 0, fu - .2 * sp)], n, e - .5, e + .2, -.16, .16, H)
    for k in (-1, 1): p = P(k * 1.66, e + .24, 0)[:2]; quader(B, p, n, -.27, .27, -.4, .27, 0, .75, H); B.dreh(*p, [(.7, .2), (.85, .15), (2.55, .14), (2.65, .2), (2.9, .25), (3., .25)], H, 8); quader(B, p, n, -.3, .3, -.45, .3, 2.95, 3.35, H)
    # ---- südlicher Querbau ----
    x0, x1 = W0, -13.8; xg = (x0 + x1) / 2; hz = zq + .0
    B.wand((x0, YS - .2), (x0, ys), 0, ze, D, rundfenster(1.75, 2.2, .85, 2., 2) + rundfenster(1.75, 11.6, .65, 1.7, 2)); B.wand((x1, ys), (x1, YS - .2), 0, ze, D, rundfenster(1.5, 6., .85, 3., 3))
    B.giebel((x0, ys), (x1, ys), 0, ze, zq, D, [auf(.45, 0, .9, ze - .5, H), auf(9.05, 0, .9, ze - .5, H),          # nach Foto von Südwesten (Commons: NazarethkircheHannover.jpg)
        [auf(u, 12.9, .42, 7.2 if abs(u - 4.75) < 1.7 else 3., H) for u in (3.2, 6.3)], [rundfenster(u, 13.7, .72, 1.35, 2) for u in (1.9, 4.75, 7.6)], [rundfenster(u, 10.7, .7, 1.7, 2) for u in (6.05, 7.45)],
        [auf(2.75, y - .18, .95, h_ + .36, H) + fen(2.75, y, .5, h_, 'r', 1, 2, H) for y, h_ in ((10., 1.2), (7., 1.25))], auf(7.12, 1.35, 4.05, 6.05, 'sd'), [bogen(u, y, .82, 7. - y, .2) + fen(u, y, .82, 7. - y, 'b', 2, round((7. - y) / .75), H) + auf(u, 5.45, .82, .22, H) for u, y in ((5.75, 1.8), (7.12, 2.7), (8.49, 3.6))],
        rundfenster(4.75, 17.75, 0.01, 0.01) if 0 else [], auf(4.75, 17.55, 1.7, 1.7, 'sd', 'o'), fen(4.75, 17.8, 1.2, 1.2, 'o', 2, 2, H), auf(4.75, 20.75, .5, 1.1, 'dark', 'b'), bogen(4.75, 20.75, .5, 1.1, .2)])
    for a_, b_, m_ in ((.95, 3.0, 4), (3.4, 6.1, 5), (6.5, 8.55, 4)): friesband(B, (x0, ys), (x1, ys), a_, b_, 15.55, m_, .6, .16)
    friesband(B, (x0, ys), (x1, ys), 3.0, 6.5, 19.65, 6, .55, .16); quader(B, (xg, ys), (0, 1), -4.7, 4.7, -.1, .18, 12.72, 12.95, H); quader(B, (xg, ys), (0, 1), -4.7, .4, -.1, .18, 5.4, 5.62, H); quader(B, (xg, ys), (0, 1), .3, 4.45, -.1, .18, 7.45, 7.65, H); quader(B, (xg, ys), (0, 1), .3, .5, -.1, .18, 5.4, 7.6, H)
    for u, y in ((5.75, 1.8), (7.12, 2.7), (8.49, 3.6)): quader(B, (x0 + u, ys), (0, 1), -.62, .62, -.05, .22, y - .3, y - .1, H)
    mt = (x0 + 2.85, ys); nt = (0, 1); w1, h1, e1 = portal(B, mt, nt, .12, 1.75, 2.9, 2, .15, .15, .16, .6, [H, D], .1); ebene(B, mt, nt, .6, .12, sg.Polygon(rund(2.35, 3.25, 8)).difference(sg.Polygon(rund(1.75, 2.9, 8))), H); O_ = rund(2.35, 3.25, 8); tuerblatt(B, mt, nt, .12, w1, h1, 1.95, e1, 'sd')
    for p_, q_ in zip(O_, O_[1:]): B.f([(mt[0] + p_[0], ys + .6, .12 + p_[1]), (mt[0] + q_[0], ys + .6, .12 + q_[1]), (mt[0] + q_[0], ys - .1, .12 + q_[1]), (mt[0] + p_[0], ys - .1, .12 + p_[1])], H)
    quader(B, mt, nt, -1.25, 1.25, -.1, 1., 0, .12, H)
    R2 = [(x0, YS + .1), (x0, ys), (x1, ys), (x1, YS + .1)]; sims(B, R2, ze - .32, H, .3, .5, False); strang(B, [(X_ - oe, ys, za + .02), (X_, ys, zq + .06), (X_ + oe, ys, za + .02)], (0, 1), -.5, .26, -.2, .2, H)
    # Sockel und Gurt rund um den Bau
    sims(B, [(xf, -4.9), (xf, YS + .1)], 1.1, H, .2, .4, False); sims(B, [(xf, -4.9), (xf, YS + .1)], 5.5, H, .18, .34, False)
    for z in (1.1, 4.6):
        for R in ([(x1, ys - .3), (x1, YS), (X1, YS), (X1, 4.)], [(x0, YS + .1), (x0, ys), (x0 + 1.55, ys)] if z < 2 else [(x0, YS + .1), (x0, ys - .1)], [(X1, -3.9), (X1, YN), (G2 + b, YN), (G2 + b, ng), (-15.1, ng)]): sims(B, R, z, H, .2, .4, False)
    # ---- Turm ----
    tx, ty, h = -19.1, -9., 4.15; E = [(tx - h, ty + h), (tx + h, ty + h), (tx + h, ty - h), (tx - h, ty - h)]
    def seite(i, L):
        m = L / 2; t = [auf(.55, 0, 1.1, 34.7, H), auf(L - .55, 0, 1.1, 34.7, H), auf(m, 14.6, .8, 13., H)]
        for s in (-1, 1):
            v = m + s * 1.55; t += [lam(v, 19., 1.35, 7.6), bogen(v, 19., 1.35, 7.6, .2), bogen(v, 19., 1.35, 7.6, .42), fen(v, 15.2, .55, 1.5, 'b', 1, 2, H), bogen(v, 15.2, .55, 1.5, .18), auf(v, 30.3, 2.3, 4.1, D, 'b'), bogen(v, 30.3, 2.3, 4.1, .2), lam(v - .52, 30.4, .78, 2.9), lam(v + .52, 30.4, .78, 2.9)]
        for v in (m,): t += [auf(v, 9.3, 1.5, 2.7, 'sd', 'b'), bogen(v, 9.3, 1.5, 2.7, .14), auf(v, 9.45, 1.1, 1.75, D)] if 0 else [auf(v, 9.3, 1.5, 2.7, 'sd', 'b'), bogen(v, 9.3, 1.5, 2.7, .14), fen(v - .34, 9.45, .46, 1.7, 'b', 1, 2, H), fen(v + .34, 9.45, .46, 1.7, 'b', 1, 2, H)]
        return t + bogen(m, 3.1, 1.2, 2.7, .3) + fen(m, 3.2, 1.2, 2.6, 'b', 2, 3, H) + [auf(1.4 + (L - 2.8) * (j + .5) / 7, 28.2, (L - 2.8) / 7 * .74, .8, 'rk') for j in range(7)]
    B.zug(E, 0, 35., D, seite); [sims(B, E, z, H, a_, .42) for z, a_ in ((1.1, .22), (8., .22), (13.4, .22), (27.6, .24), (29.7, .24))]; B.prisma([(tx - h - .28, ty - h - .28), (tx + h + .28, ty - h - .28), (tx + h + .28, ty + h + .28), (tx - h - .28, ty + h + .28)], 34.85, 35.25, H, H, H)
    for i in range(4):
        c, s = [(0, 1), (1, 0), (0, -1), (-1, 0)][i]; m = np.array([tx + c * h, ty + s * h]); u = np.array([s, -c])
        for k in (-1, 1): p = m + u * k * 1.55; B.dreh(*(p + np.array([c, s]) * .12), [(30.3, .2), (30.5, .13), (32.6, .12), (32.7, .2), (32.95, .2)], H, 8)          # Säulchen in den Glockenöffnungen
    z0, z1, g, w = 35.25, 43.4, 3.35, 2.15                    # vier geneigte Steintrapeze, Ecken in Kupfer
    for i in range(4):
        c, s = [(0, 1), (1, 0), (0, -1), (-1, 0)][i]; R = lambda a, e, z: (tx + c * e + s * a, ty + s * e - c * a, z); B.f([R(-h, h, z0), R(h, h, z0), R(w, g, z1), R(-w, g, z1)], D); n = np.array([c, s, (h - g) / (z1 - z0)]); Mz = lambda z: h - (h - g) * (z - z0) / (z1 - z0)
        for a in (-1, 1): B.leiste([R(a * h, h, z0), R(a * w, g, z1)], .34, .12, 'kbr', n)
        zu = 37.05; K = [R(x, Mz(zu + y) + .1, zu + y) for x, y in ((-1.45, -1.45), (1.45, -1.45), (1.45, 1.45), (-1.45, 1.45))]; B.f(K, 'uhrg'); [B.f([p, q, tuple(np.array(q) - n * .15), tuple(np.array(p) - n * .15)], 'uhrg') for p, q in zip(K, K[1:] + K[:1])]
        B.uhr(R(0, Mz(zu) + .16, zu), n, 1.25, 'uhrg', True, 'uhrg'); N3 = _e(n)
        for a in (-1, 1): B.leiste([R(a * 1.85, Mz(43.1), 43.1), R(a * .1, Mz(39.35), 39.35)], .24, .26, 'holz', n)         # dunkle Streben über der Uhr
        B.leiste([R(-.32, Mz(39.2), 39.2), R(.32, Mz(39.2), 39.2)], .46, .36, 'holz', n); q_ = R(0, Mz(41.2), 41.2)
        for a, y, hh in ((0, 40.5, 1.5), (-2.25, 36.2, 1.1), (2.25, 36.2, 1.1), (-1.72, 39.3, 1.), (1.72, 39.3, 1.)):       # kleine Bogennischen
            bb = .42 if a else .34; O = [(x, y + z) for x, z in rund(bb, hh, 5)]; B.f([R(a + x, Mz(z) + .05, z) for x, z in O], 'dark'); B.leiste([R(a + x, Mz(z), z) for x, z in O], .12, .12, H, n)
        c2, s2 = [(1, 0), (0, -1), (-1, 0), (0, 1)][i]; R2 = lambda a, e, z: (tx + c2 * e + s2 * a, ty + s2 * e - c2 * a, z); ec = R(h, h, z0); B.f([ec, R(w, g, z1), R2(-w, g, z1)], 'kbr')
        for t in (.25, .5, .75): p1, p2 = np.array(R(w, g, z1)), np.array(R2(-w, g, z1)); B.leiste([ec, tuple(p1 + (p2 - p1) * t)], .08, .06, 'kbr', (c + c2, s + s2, .2))
    O = []
    for c, s in ((0, 1), (1, 0), (0, -1), (-1, 0)): O += [(tx + c * (g + .35) - s * -(w + .15), ty + s * (g + .35) + c * -(w + .15)), (tx + c * (g + .35) - s * (w + .15), ty + s * (g + .35) + c * (w + .15))]
    H_ = list(sg.MultiPoint(O).convex_hull.exterior.coords)[:-1]; B.prisma(H_, z1 - .15, z1 + .15, 'kbr', 'kbr', 'kbr'); helm(B, H_, z1 + .2, (tx, ty, 46.4), 'gr', .1)
    B.dreh(tx, ty, [(46.2, .12), (46.45, .08), (46.6, .3), (46.85, .38), (47.1, .3), (47.25, .05)], 'gold', 10); B.stab((tx, ty, 47.1), (tx, ty, 50.6), .045, 'iron', 6); [B.stab((tx - .62, ty, 49.3 - k * .42), (tx + .62, ty, 49.3 + k * .42), .045, 'iron', 6) for k in (-1, 1)]
    B.platte((tx, ty + .02, 50.55), (1, 0, 0), (0, 0, 1), sg.Polygon([(-.1, 0), (.12, 0), (.34, .2), (.62, .62), (.36, .55), (.12, .42), (-.12, .5), (-.2, .74), (-.36, .7), (-.46, .56), (-.36, .52), (-.34, .3)]), 'gold', 0., (0, 1, 0)); B.platte((tx, ty - .02, 50.55), (1, 0, 0), (0, 0, 1), sg.Polygon([(-.1, 0), (.12, 0), (.34, .2), (.62, .62), (.36, .55), (.12, .42), (-.12, .5), (-.2, .74), (-.36, .7), (-.46, .56), (-.36, .52), (-.34, .3)]), 'gold', 0., (0, -1, 0))        # Wetterhahn
    # ---- Osten: Apsis, Sakristei, Treppenturm mit Schieferhelm ----
    ap = [(X1 - .4, 4.25)] + [(X1 + 4.3 * math.sin(t), 0.1 - 4.1 * math.cos(t)) for t in np.linspace(0, pi, 10)][::-1] + [(X1 - .4, -4.05)]
    B.zug(ap, 0, 11.7, D, lambda i, L: rundfenster(L / 2, 6.4, .8, 3.2, 3) if i in (2, 4, 6, 8) else [], False); [sims(B, ap, z, H, a, .42, False) for z, a in ((1.1, .2), (11.25, .34))]; [friesband(B, ap[i], ap[i + 1], 0, math.dist(ap[i], ap[i + 1]), 10.35, 3, .6, .12) for i in range(1, 10)]
    KU = lambda k, q: (X1 + 4.6 * math.sin(k) * math.cos(q), .1 - 4.4 * math.cos(k) * math.cos(q), 11.6 + 4.6 * math.sin(q)); KN = np.linspace(0, pi, 10)
    for k0, k1 in zip(KN, KN[1:]):
        for j in range(5): a, b1 = j / 5 * pi / 2, (j + 1) / 5 * pi / 2; F = [KU(k0, a), KU(k1, a), KU(k1, b1), KU(k0, b1)]; B.f(F[:3] if j == 4 else F, 'blei')
        B.f([KU(k0, 0), KU(k1, 0), (X1, .1, 11.6)], 'blei')
    S = [(15.2, 6.), (20.6, 5.7), (21.4, .2), (20.6, -2.9), (15.6, -3.)]; B.zug(S, 0, 5.8, D, lambda i, L: reihe(max(1, int(L / 2)), 2., .9, 2.1, 'b', .6)(L) if i != 4 else []); [sims(B, S, z, H, a, .4) for z, a in ((1.1, .2), (5.45, .3))]; helm(B, S, 5.75, (18.2, 1.6, 9.6), 'hb', .45)
    B.prisma([(X1 - .3, 2.6), (15.8, 2.6), (15.8, 5.75), (X1 - .3, 5.75)], 0, 4.7, D, 'blei', None)        # niedriger Verbindungsgang zwischen Schiff und Sakristei
    q = (13., -10.2); O = B.ecke(*q, 1.75)[::-1]; B.zug(O, 0, 15.3, D, lambda i, L: (fen(L / 2, 5 + (i % 4) * 1.6, .4, 1.3, 'b', 1, 1, H) if i % 2 else []) + lam(L / 2, 12.6, .6, 1.8) + bogen(L / 2, 12.6, .6, 1.8, .17)); [sims(B, O, z, H, a, .4) for z, a in ((1.1, .2), (4.6, .2), (12., .2), (15.1, .3))]; P8 = B.ecke(*q, 1.75); helm(B, P8, 15.25, (*q, 27.2), 'sl', .3)
    for i in range(8):          # Giebelchen am Fuß des Helms
        a, b1 = np.array(O[i]), np.array(O[(i + 1) % 8]); m = (a + b1) / 2; n = _e(m - q); m = np.array(q) + n * 1.98; u = _e(b1 - a); l = .66; F = [(*(m - u * l), 15.2), (*(m + u * l), 15.2), (*m, 17.)]; I = (*(np.array(q) + n * 1.2), 17.); B.f(F, D); [B.f([F[k], F[2], I, (*(np.array(q) + n * 1.2 + u * (l if k else -l) * .4), 15.2)], 'sl') for k in (0, 1)]; strang(B, [F[0], F[2], F[1]], n, -.1, .07, -.02, .12, H)
    helm(B, B.ecke(*q, .24), 25.75, (*q, 27.9), 'cu', .05, False); B.stab((*q, 27.7), (*q, 28.9), .05, 'cu')
    q = (16.2, -10.2); B.dreh(*q, [(0, 1.8), (6.85, 1.8)], D, 12); B.dreh(*q, [(6.8, 1.6), (6.8, 2.05), (6.95, 2.05), (9.4, .02)], 'blei', 12); sims(B, B.ecke(*q, 1.8, 12)[::-1], 1.1, H, .18, .36)
    B.prisma([(1.9, YS - .3), (7.6, YS - .3), (7.6, 8.6), (1.9, 8.6)], 0, 4.2, D, 'blei'); K = [(1.9, YS), (1.9, 8.6), (7.6, 8.6), (7.6, YS)]; [sims(B, K, z, H, a, .36, False) for z, a in ((1.1, .18), (3.98, .26))]; B.wand((2.2, 8.64), (7.3, 8.64), 1.35, 3.7, D, [rundfenster(1.2, 1.7, .8, 1.5), rundfenster(3.2, 1.7, .8, 1.5)])
    q = (9.4, 7.7); O = B.ecke(*q, 1.9)[::-1]; B.zug(O, 0, 5.6, D, lambda i, L: fen(L / 2, 2., .7, 2., 'b', 1, 2, H)); [sims(B, O, z, H, a, .36) for z, a in ((1.1, .18), (5.35, .28))]; helm(B, B.ecke(*q, 1.9), 5.6, (*q, 8.), 'blei', .35)
_bau = bau
def bau(B):          # unbeleuchtete Fenster als dunkles Glas: das Fenstermaterial spiegelt im Betrachter sonst hellen Himmel, auf den Abendfotos sind sie fast schwarz
    _bau(B); N = B.net; w, g = N.mats.get('wn'), N.mat('glh'); N.m = [g if m == w and l == 0. else m for m, l in zip(N.m, N.lit)]
