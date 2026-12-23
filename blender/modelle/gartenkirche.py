# Gartenkirche St. Marien (1891, Hillebrand): Neugotik, Sandstein; Grundriss/Höhen LGLN (Luftbild, Höhenmodell), Gliederung nach Fotos (Wikimedia Commons)
# Alle Körper sind geschlossen und stecken ineinander: Dächer schneiden sich genau in den Kehlen, unter jeder Traufe liegt ein Gesims, Pfeiler reichen in die Wand.
from modell import *
import shapely.geometry as sg
KIRCHE = 1; BLICK = -1.0
D, H, M_, S = 'dh', 'sg', 'sg', 'sl'          # Sandstein, helle Werksteinteile, Maßwerk, Schiefer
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
def knolle(B, p, r, mat=H):         # Krabbe
    p = np.array(p, float); R = [p + [r, 0, 0], p + [0, r, 0], p - [r, 0, 0], p - [0, r, 0]]; o, u = p + [0, 0, r * 1.3], p - [0, 0, r * .8]
    for a, b in zip(R, R[1:] + R[:1]): B.f([a, b, o], mat); B.f([b, a, u], mat)
def kreuzblume(B, x, y, z, s, mat=H, n=(0, 1)):
    quader(B, (x, y), n, -s * .09, s * .09, -s * .09, s * .09, z - .1, z + s, mat)
    for h, l in ((.42, .36), (.78, .22)): quader(B, (x, y), n, -s * l, s * l, -s * .1, s * .1, z + s * h - s * .1, z + s * h + s * .08, mat); quader(B, (x, y), n, -s * .1, s * .1, -s * l, s * l, z + s * h - s * .09, z + s * h + s * .09, mat)
def nadel(B, x, y, z0, z1, b, h, n=(0, 1), schaft=D, krabben=True):     # Fiale: Schaft z0…z1, vier Giebelchen, Steinspitze mit Krabben und Kreuzblume
    n = _e(n); u = np.array([n[1], -n[0]]); m = np.array([x, y]); K = lambda k, z: [(*(m + u * i * k + n * j * k), z) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; q = b / 2
    quader(B, m, n, -q, q, -q, q, z0, z1, schaft); k = q + .07; hg = b * 1.25; quader(B, m, n, -k, k, -k, k, z1 - .12, z1 + .1, H); z = z1 + .1
    for a in range(4):
        d = [n, u, -n, -u][a]; t = np.array([-d[1], d[0]]); L, R, O, I = (*(m + d * k - t * k), z), (*(m + d * k + t * k), z), (*(m + d * k), z + hg), (*m, z + hg); B.f([L, R, O], H); B.f([L, O, I], H); B.f([R, O, I], H)
    t = (x, y, z + h); F = K(k * .8, z + .02)
    for a, c in zip(F, F[1:] + F[:1]): B.f([a, c, t], H)
    if krabben:
        for a in F:
            for w in (.42, .6, .77): p = np.array(a) + (np.array(t) - a) * w; knolle(B, p, .07 + b * .07 * (1.2 - w))
    kreuzblume(B, x, y, z + h - .25, .35 + b * .55, H, n)
def pfeiler(B, m, n, b, stufen, spitze=None, bk=.7):      # Strebepfeiler: stufen [(z0, z1, Ausladung)…], schräge Steinabdeckungen; spitze (Abstand, Breite, Schaftende, Helmhöhe)
    for i, (z0, z1, a) in enumerate(stufen):
        nx = stufen[i + 1][2] if i + 1 < len(stufen) else 0.; quader(B, m, n, -b / 2, b / 2, -bk, a, z0, z1 + .02, D); g = b / 2 + .06; e = nx - .08; profil(B, m, n, -g, g, [(e, z1 - .13), (a + .09, z1 - .13), (a + .09, z1 + .03), (e, z1 + (a - e) * 1.1)], H)
    if spitze: e, w, zs, h = spitze; p = np.array(m, float) + _e(n) * e; nadel(B, *p, stufen[-1][1] - .3, zs, w, h, n)
def spitz(w, h, k=8, z=0.):        # Spitzbogen: offener Zug vom linken Fuß über den Scheitel zum rechten
    r = w * .95; zc = h - math.sqrt(r * r - (r - w / 2) ** 2); t = math.acos((r - w / 2) / r); A = [(w / 2 - r + r * math.cos(t * i / k), zc + r * math.sin(t * i / k)) for i in range(k + 1)]; R = [(w / 2, 0)] + A; return [(-x, z + y) for x, y in R] + [(x, z + y) for x, y in R[::-1][1:]]
def ebene(B, m, n, e, z0, G, mat, lit=0.):      # ebene Fläche G (u, z) vor der Wand
    n = _e(n); B.platte((*(np.array(m, float) + n * e), z0), (n[1], -n[0], 0), (0, 0, 1), G, mat, lit, (*n, 0))
def portal(B, m, n, z0, w, h, k, db, dh, dt, e, mat, tief=.12):      # gestufte Laibung; gibt Breite, Höhe und Ebene der Tür zurück
    n = _e(n); u = np.array([n[1], -n[0]]); m = np.array(m, float); O = [spitz(w - 2 * db * i, h - dh * i, 8) for i in range(k + 1)]; Q = lambda p, d: (*(m + u * p[0] + n * d), z0 + p[1])
    for i in range(k + 1):
        e1 = e - dt if i < k else e - tief
        for p, q in zip(O[i], O[i][1:]): B.f([Q(p, e), Q(q, e), Q(q, e1), Q(p, e1)], mat[i % len(mat)])
        e = e1
        if i < k: ebene(B, m, n, e, z0, sg.Polygon(O[i]).difference(sg.Polygon(O[i + 1])), mat[i % len(mat)])
    return w - 2 * db * k, h - dh * k, e
def tuerblatt(B, m, n, z0, w, h, ht, e, feld_, holz='holz'):          # zweiflügelige Tür mit Füllungen und Bändern, Sturz, Bogenfeld
    G = sg.Polygon(spitz(w, h, 8)); ebene(B, m, n, e, z0, G.intersection(sg.box(-w, 0, w, ht)), holz); T = G.intersection(sg.box(-w, ht, w, h + 1))
    if feld_ == 'wn': n_ = _e(n); u = np.array([n_[1], -n_[0]]); B.f([(*(np.array(m, float) + u * x + n_ * e), z0 + y) for x, y in list(T.exterior.coords)[:-1]], 'wn', .9)
    else: ebene(B, m, n, e, z0, T, feld_)
    quader(B, m, n, -w / 2 - .02, w / 2 + .02, e - .05, e + .1, z0 + ht - .1, z0 + ht + .14, H); quader(B, m, n, -.04, .04, e - .02, e + .06, z0, z0 + ht - .1, holz); b = w / 2
    for s in (-1, 1):
        for a, c in ((.05, .32), (.37, .64), (.69, .95)): x0, x1 = sorted((s * .1, s * (b - .1))); quader(B, m, n, x0, x1, e - .02, e + .035, z0 + ht * a, z0 + ht * c, holz)
        for c in (.345, .665): x0, x1 = sorted((s * .16, s * b)); quader(B, m, n, x0, x1, e - .02, e + .05, z0 + ht * c - .035, z0 + ht * c + .035, 'iron')
        quader(B, m, n, s * .1 - .03, s * .1 + .03, e, e + .11, z0 + ht * .43, z0 + ht * .47, 'gold')
def versatz(P, e, zu=False):        # Grundrisszug P um e nach außen (rechts der Laufrichtung) auf Gehrung versetzt
    P = [np.array(p, float) for p in P]; k = len(P); T = [_e(P[(i + 1) % k] - P[i]) for i in range(k if zu else k - 1)]; N = [np.array([-t[1], t[0]]) for t in T]; R = []
    for i in range(k): a, b = (N[i - 1], N[i]) if zu or 0 < i < k - 1 else ((N[0],) * 2 if i == 0 else (N[-1],) * 2); R.append(tuple(P[i] + (a + b) / max(.3, 1 + a @ b) * e))
    return R
_rose = rose
def rose(u, z, w, *a, **k): return auf(u, z - w / 2 - .28, w + .56, w + .56, 'sd', 'o') + _rose(u, z, w, *a, **k)         # Rosenfenster in erhabenem Steinring (ohne Sohlbank darunter)
def rinne(B, P): B.leiste(P, .17, .15, 'blei', (0, 0, 1)); [B.leiste([p, q], .15, .12, 'blei', (-(q[1] - p[1]), q[0] - p[0], 0)) for p, q in zip(P, P[1:])]
def giebelportal(B, m, n, w, h, b, fuss, first, e, stufen, ht, seiten=True):       # vorgezogenes Portal: gestufte Laibung, Steingiebel, Kreuzblume, seitliche Fialen
    n = _e(n); u = np.array([n[1], -n[0]]); m = np.array(m, float); P = lambda x, d, z: (*(m + u * x + n * d), z); z0 = .35
    V = sg.Polygon([(-b, 0), (b, 0), (b, fuss - z0), (0, first - z0), (-b, fuss - z0)]).difference(sg.Polygon(spitz(w, h, 9))); ebene(B, m, n, e, z0, V, D)
    for k in (-1, 1): B.f([P(k * b, -.5, 0), P(k * b, e, 0), P(k * b, e, fuss), P(k * b, -.5, fuss)], D)
    st = (first - fuss) / b
    for k in (-1, 1): B.f([P(k * (b + .15), -.4, fuss - .15 * st + .06), P(k * (b + .15), e + .1, fuss - .15 * st + .06), P(0, e + .1, first + .06), P(0, -.4, first + .06)], H)
    quader(B, m, n, -b, b, -.3, e - .02, 0, z0, H); [quader(B, m, n, -b - .3 - .3 * i, b + .3 + .3 * i, -.3, e + .35 * (i + 1), 0, z0 - .12 * (i + 1), H) for i in range(2)]
    w1, h1, e1 = portal(B, m, n, z0, w, h, stufen, .17, .23, .2, e, [D, H], .12); tuerblatt(B, m, n, z0, w1, h1, ht, e1, H); T = sg.Polygon(spitz(w1, h1, 8)).buffer(-.16).intersection(sg.box(-9, ht + .28, 9, 99))
    if T.area > .15: ebene(B, m, n, e1 + .05, z0, T, D); r = (h1 - ht) * .2; B.leiste([P(r * math.cos(a), e1 + .05, z0 + ht + .3 + r * 1.2 + r * math.sin(a)) for a in np.linspace(0, 2 * pi, 13)[:-1]], .09, .08, H, (*n, 0), True)
    strang(B, [P(-b - .15, 0, fuss - .15 * st), P(0, 0, first), P(b + .15, 0, fuss - .15 * st)], n, e - .45, e + .16, -.16, .16, H); q = P(0, e - .1, 0); kreuzblume(B, q[0], q[1], first + .1, .95, H, n)
    strang(B, [P(x, 0, z) for x, z in spitz(w + .5, h + .35, 9, z0)], n, e - .1, e + .1, -.1, .1, H)
    for k in (-1, 1):
        for i in range(4): t = (i + .7) / 4.4; knolle(B, P(k * (b * (1 - t) + .2), e, fuss + (first - fuss) * t + .14), .13)
        if seiten: p = P(k * (b + .28), e - .15, 0)[:2]; quader(B, p, n, -.32, .32, -e, .32, 0, 1.2, D); nadel(B, *p, 1.1, fuss + .1, .5, 2.3, n, D)
def bau(B):
    ym = 1.7; zf = 23.; st = 1.12; zS = lambda y: zf - abs(y - ym) * st; yS = 10.4; zt = zS(yS); ych = 8.35; zc = zS(ych); xt = 7.35
    # ---- Grundrisszüge (Außenseite rechts) ----
    Y = lambda y, s: y if s > 0 else 2 * ym - y; dreh_ = lambda P, s: P if s > 0 else P[::-1]
    CH = [(10.5, ych), (17., ych), (21.4, 4.6), (21.4, -1.2), (17., Y(ych, -1)), (10.5, Y(ych, -1))]; tr = {1: (2.1, 12.8, 13.), -1: (2.6, 12.2, -9.2)}
    for s in (1, -1):
        x0, x1, y1 = tr[s]; n = (0, s); LH = dreh_([(-20.3, Y(5., s)), (-20.3, Y(10.4, s)), (-19.2, Y(12.2, s)), (-16.8, Y(12.2, s)), (-15.7, Y(10.4, s)), (x0 + .3, Y(10.4, s))], s)
        def teile(i, L):
            i = i if s > 0 else 4 - i
            if i == 0: v = L - 2.4 if s > 0 else 2.4; return fen(v, 6.6, 1., 3.2, 'g', 2, 3, H) + bogen(v, 6.6, 1., 3.2, .22, 'g')
            if i in (1, 3): return fen(L / 2, 7.4, .5, 2.4, 'g', 1, 2, H)
            if i == 2: return fen(L / 2, 7.4, .55, 2.5, 'g', 1, 2, H) + fen(L / 2, 2.4, .5, 1.8, 'g', 1, 2, H)
            f = (lambda x: x + 15.7) if s > 0 else (lambda x: x0 + .3 - x); q = []
            for x in (-13., -8.4, -3.85, .45): q += mass(f(x), 5.55, 1.75, 6.5, 2, H, None) + bogen(f(x), 5.55, 1.75, 6.5, .27, 'g')
            q += fen(f(-13.), 2.1, 1.5, 1.6, 'r', 3, 2, H)
            for x in (-8.4, -3.85): q += auf(f(x), 1.9, 1.1, 1.9, 'sg', 'g') + auf(f(x), 2.2, .75, 1.3, D, 'g')          # Epitaphien
            return q
        for i in range(5): B.wand(LH[i], LH[i + 1], 0, zt - .05, D, teile(i, math.dist(LH[i], LH[i + 1])))
        QH = [(x0, Y(9., s)), (x0, y1), (x1, y1), (x1, Y(7.5, s))] if s > 0 else [(x1, Y(7.5, s)), (x1, y1), (x0, y1), (x0, Y(9., s))]
        ring = LH[:5] + [(x0, Y(10.4, s))] + QH[1:] if s > 0 else QH[:-1] + [(x0, Y(10.4, s))] + LH[1:]
        for z, a in ((1.1, .2), (4.95, .2)): sims(B, ring, z, H, a, .4, False)
        sims(B, LH, zt - .42, H, .42, .55, False)
        for i in range(26): x = -15. + 17. * (i + .5) / 26; B.kasten(x - .13, Y(10.4, s) - (.0 if s > 0 else .3), zt - 1.05, .26, .3, .42, H, unten=H) if x < x0 - .2 else None      # Kragsteine unter der Traufe
        # Strebepfeiler des Langhauses, Wasserspeier
        for x in (-10.7, -6.1, -1.7): y = Y(10.4, s); pfeiler(B, (x, y), n, .95, [(0, 4.95, 1.5), (4.95, 9.2, 1.1), (9.2, 11.2, .7)]); profil(B, (x, y), n, -.13, .13, [(0, 11.7), (1.5, 11.95), (1.6, 12.25), (0, 12.15)], H)
        # Dach: Hauptfläche mit dem höheren Chor aus einem Stück
        P3 = lambda x, y: (x, Y(y, s), zS(y)); B.f([P3(-15.35, 10.9), P3(xt, 10.9), P3(xt, 8.75), P3(17.16, 8.75), P3(15.5, ym), P3(-15.2, ym), P3(-15.2, 5.8), P3(-18., 6.88)], S); zr = zS(6.88)
        B.f([(-18., Y(6.88, s), zr), (-15.2, Y(5.8, s), zS(5.8)), (-18., Y(5., s), zr)], 'blei'); B.f([(-15.2, Y(5.8, s), zS(5.8)), (-15.2, Y(5., s), zS(5.8)), (-18., Y(5., s), zr)], 'blei')
        W = [(-20.75, Y(5., s)), (-20.75, Y(10.55, s)), (-19.45, Y(12.65, s)), (-16.55, Y(12.65, s)), (-15.3, Y(10.65, s))]; ze_ = zS(10.9); ap = (-18., Y(9.9, s), zr)
        B.f([(*W[0], ze_), (*W[1], ze_), ap, (-18., Y(5., s), zr)], S); [B.f([(*W[i], ze_), (*W[i + 1], ze_), ap], S) for i in (1, 2, 3)]; B.f([(*W[4], ze_), (-15.3, Y(10.95, s), ze_), (-18., Y(6.88, s), zr), ap], S)
        [B.leiste([(*W[i], ze_), ap], .2, .09, 'blei', (*(np.array(W[i]) - ap[:2]), 2.)) for i in (1, 2, 3)]; B.leiste([(-18., Y(6.8, s), zr), ap], .24, .1, 'blei'); B.stab(ap, (*ap[:2], zr + 1.3), .04, 'iron', 6); B.dreh(*ap[:2], [(zr + .3, .04), (zr + .45, .15), (zr + .6, .04)], 'blei', 8)
        rinne(B, [(*p, ze_ - .04) for p in W[:4]] + [(-15.2, Y(10.95, s), ze_ - .04), (x0 - .1, Y(10.95, s), ze_ - .04)])
        # kleines Portal an der Westseite des Treppenhauses
        giebelportal(B, (-20.3, Y(8., s)), (-1, 0), 1.5, 2.9, .95, 3., 4.75, .55, 1, 2.05, False)
        # ---- Querhaus ----
        xm = (x0 + x1) / 2; m = (x1 - x0) / 2; L = 2 * m; ze = 13.6; zq = 22.3 if s > 0 else 21.6; dy = (zq - ze) / m; a, b = ((x0, y1), (x1, y1)) if s > 0 else ((x1, y1), (x0, y1))
        T = [rose(m, 10.35, 5.1, 8, H), *[lin([(m + r * math.cos(t), 10.35 + r * math.sin(t)) for t in np.linspace(0, 2 * pi, 41)[:-1]], True) for r in (3.05,)], ges(14.5), *[fen(m + k, 15.3 + (.0 if k else .25), .72, 2.7 + (0 if k else 1.3), 'g', 1, 3, H) + bogen(m + k, 15.3 + (.0 if k else .25), .72, 2.7 + (0 if k else 1.3), .17, 'g') for k in (-1.25, 0, 1.25)]] + ([fen(m + k * 3.75, 2., .75, 2., 'g', 1, 2, H) for k in (-1, 1)])
        B.giebel(a, b, 0, ze, zq, D, T)
        for i in (0, 2): B.wand(QH[i], QH[i + 1], 0, ze, D, [])
        for k, x in ((-1, x0), (1, x1)): p, q = ((x, y1), (x, Y(9., s))); sims(B, dreh_([q, p], s) if k < 0 else dreh_([p, q], s), ze - .42, H, .42, .5, False)
        for k in (-1, 1):
            X = lambda z: xm + k * (zq - z) / dy; za = ze - .4 * dy; yk = lambda z: Y(ym + (zf - z) / st, s); e = y1 - s * .1
            if k < 0: B.f([(X(za), e, za), (X(za), yk(za), za), (xm, yk(zq), zq), (xm, e, zq)], S)
            else: B.f([(X(za), e, za), (X(za), Y(8.2, s), za), (X(zS(8.2)), Y(8.2, s), zS(8.2)), (xm, yk(zq), zq), (xm, e, zq)], S)
            B.leiste([(X(za), e, za - .04), (X(za), Y(10.8 if k < 0 else 8.3, s), za - .04)], .17, .15, 'blei')
            B.leiste([(X(max(za, zS(8.2)) if k > 0 else ze + .3), Y(8.2, s) if k > 0 else yk(ze + .3), zS(8.2) if k > 0 else ze + .3), (xm, yk(zq), zq)], .3, .05, 'blei', (-k * .5, s * .5, 1))        # Kehle
        B.leiste([(xm, e, zq), (xm, yk(zq), zq)], .3, .1, 'blei'); strang(B, [(x0 - .25, y1, ze - .25 * dy), (xm, y1, zq + .1), (x1 + .25, y1, ze - .25 * dy)], n, -.45, .16, -.2, .22, H); kreuzblume(B, xm, y1 - s * .12, zq + .25, 1.5, H, n)
        for k in (-1, 1):
            for i in range(8): t = (i + .7) / 8.6; knolle(B, (xm + k * (m * (1 - t) + .2), y1 - s * .1, ze + (zq - ze) * t + .28), .14)
            x = xm + k * (m - .5); pfeiler(B, (x, y1), n, 1.05, [(0, 4.95, 1.5), (4.95, 9.4, 1.1), (9.4, 11.6, .8)], (.35, .72, 13.1, 2.2)); pfeiler(B, (xm + k * m, y1 - s * .55), (k, 0), 1.05, [(0, 4.95, 1.2), (4.95, 9.4, .9), (9.4, 12., .6)])
        giebelportal(B, (xm, y1), n, 2.9, 4.6, 1.85, 4.3, 8.1, 1.15, 4, 2.7)
    B.leiste([(-15.2, ym, zf), (15.5, ym, zf)], .34, .14, 'blei')
    # ---- Chor: fünf Seiten, höhere Traufe ----
    B.zug(CH, 0, zc - .05, D, lambda i, L: mass(L / 2, 5.7, 2.2, 8.3, 3, H, 'hi') + bogen(L / 2, 5.7, 2.2, 8.3, .3, 'g') if i in (1, 2, 3) else [], False); [sims(B, CH, z, H, a, h, False) for z, a, h in ((1.1, .2, .4), (4.95, .2, .4), (zc - .42, .42, .55))]
    Q = versatz(CH, .4); z_ = zS(ych + .4); sp = (15.5, ym, zf); Q3 = [(*p, z_) for p in Q]
    for i in (1, 2, 3): B.f([Q3[i], Q3[i + 1], sp], S)
    for i in (1, 2, 3, 4): B.leiste([Q3[i], sp], .26, .11, 'blei', (*(np.array(Q[i]) - sp[:2]), 4.))
    rinne(B, [(x, y, z - .04) for x, y, z in Q3]); B.dreh(*sp[:2], [(zf - .1, .12), (zf + .3, .1), (zf + .5, .2), (zf + .7, .05)], 'blei', 8); B.stab((*sp[:2], zf + .5), (*sp[:2], zf + 1.9), .04, 'iron', 6)
    for i in (2, 3, 4): p = np.array(CH[i]); n = _e(_e(p - CH[i - 1]) - _e(np.array(CH[i + 1]) - p)); pfeiler(B, p, n, .95, [(0, 4.95, 1.5), (4.95, 9.6, 1.1), (9.6, 12.8, .7)], None, .9)
    # südliche Chornische mit Treppentürmchen
    B.wand((12.5, 11.), (16.6, 11.), 0, 10.2, D, [*fen(2.1, 5.7, 1., 3., 'g', 2, 3, H), *bogen(2.1, 5.7, 1., 3., .22, 'g')]); B.wand((16.6, 11.), (16.6, 8.), 0, 10.2, D, []); [sims(B, [(12.5, 11.), (16.4, 11.)], z, H, .2 if z < 9 else .34, .4, False) for z in (1.1, 4.95, 9.95)]; B.f([(12.5, 11.4, 9.95), (16.8, 11.4, 9.95), (16.8, 8.3, 13.6), (12.5, 8.3, 13.6)], S); B.f([(16.6, 11., 10.1), (16.6, 8., 10.1), (16.6, 8., 13.6), (16.6, 8.3, 13.55)], D); rinne(B, [(12.5, 11.4, 9.9), (16.8, 11.4, 9.9)])
    q = (17.4, 9.7); O = B.ecke(*q, 1.6)[::-1]; B.zug(O, 0, 12.4, D, lambda i, L: fen(L / 2, 6.2 + (i % 4) * 1.1, .42, 1.6, 'g', 1, 1, H) if i % 2 else []); [sims(B, O, z, H, a, .36) for z, a in ((1.1, .18), (4.95, .18), (12.2, .3))]; O = B.ecke(*q, 1.95)[::-1]
    for i in range(8): B.f([(*O[i], 12.35), (*O[(i + 1) % 8], 12.35), (*q, 14.3)], 'blei'); B.leiste([(*O[i], 12.35), (*q, 14.3)], .1, .06, 'blei', (*(np.array(O[i]) - q), 1.5))
    B.f([(*p, 12.35) for p in O], 'blei')
    # ---- Turm ----
    x0, x1, y0, y1 = -23.2, -15.1, -2.7, 5.9; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; zg = 24.6
    def tw(i, L):
        m = L / 2; schlitz = [q for z in (7.4, 11.2, 15., 18.8) for q in auf(m + 2.3, z, .22, .95, 'dark')]
        if i == 3: return mass(m, 10.2, 2.5, 5.6, 2, H, 'hi') + [q for r in (.35, .65) for q in bogen(m, 10.2, 2.5, 5.6, r, 'g')] + mass(m, 18.2, 1.6, 4.2, 2, H) + bogen(m, 18.2, 1.6, 4.2, .3, 'g')
        if i == 0: return schlitz + auf(m + .6, 21.7, 1.9, 1.9, 'pl')
        return schlitz if i == 2 else []
    B.zug(E, 0, zg, D, tw); [sims(B, E, z, H, .2, .42) for z in (1.1, 5.2)]
    u = cx + .6; K = [(u + .72 * math.cos(t), y1 + .08, 22.65 + .72 * math.sin(t)) for t in np.linspace(0, 2 * pi, 25)[:-1]]; B.leiste(K, .14, .06, 'blau', (0, 1, 0), True)        # Kugel auf hellem Feld (Südseite)
    for t in np.linspace(0, 2 * pi, 13)[:-1]: B.leiste([(u + .82 * math.cos(t), y1 + .07, 22.65 + .82 * math.sin(t)), (u + .92 * math.cos(t), y1 + .07, 22.65 + .92 * math.sin(t))], .07, .05, 'blau', (0, 1, 0))
    for a0, a1 in ((0, .5), (.5, 1.), (1., pi / 2)):
        for t0 in np.linspace(0, 2 * pi, 13)[:-1]: B.f([(u + .4 * math.cos(a) * math.cos(t), y1 + .05 + .4 * math.sin(a), 22.65 + .4 * math.cos(a) * math.sin(t)) for a, t in ((a0, t0), (a0, t0 + pi / 6), (a1, t0 + pi / 6), (a1, t0))][:4 if a1 < 1.5 else 3], 'gold')
    giebelportal(B, (x0, cy), (-1, 0), 3.6, 5.3, 2.3, 4.9, 9.4, 1.45, 5, 2.9)
    R = lambda e: [(x0 - e, y1 + e), (x1 + e, y1 + e), (x1 + e, y0 - e), (x0 - e, y0 - e)]; A, C = R(.3), R(-.5); B.prisma(A, zg - .28, zg + .02, H, None, H); [B.f([(*A[i], zg), (*A[(i + 1) % 4], zg), (*C[(i + 1) % 4], zg + 1.3), (*C[i], zg + 1.3)], H) for i in range(4)]
    d = .45; G = R(-d); zo = 37.4
    B.zug(G, zg, zo, D, lambda i, L: [q for k in (-1, 1) for q in lam(L / 2 + k * 1.4, 26.7, 1.45, 8.4, 'g') + bogen(L / 2 + k * 1.4, 26.7, 1.45, 8.4, .2, 'g') + bogen(L / 2 + k * 1.4, 26.7, 1.45, 8.4, .42, 'g')]); sims(B, G, zo - 1.75, H, .16, .3)
    for i in range(4):         # Bogenfries auf Kragsteinen unter dem Kranzgesims
        a, b = np.array(G[i]), np.array(G[(i + 1) % 4]); L = math.dist(a, b); t = (b - a) / L; n = np.array([-t[1], t[0]]); N_ = 9; w = (L + .5) / N_
        P_ = [(-.25, 1.55), (-.25, .1)] + [(-.25 + w * j + dx, z) for j in range(N_) for dx, z in [(.17, .1), (.17, .55)] + [(w / 2 - (w / 2 - .17) * math.cos(v), .55 + (w / 2 - .17) * 1.3 * math.sin(v)) for v in np.linspace(0, pi, 7)[1:-1]] + [(w - .17, .55), (w - .17, .1)]] + [(L + .25, .1), (L + .25, 1.55)]
        F = sg.Polygon(P_).buffer(0); B.platte((*(a + n * .3), zo - 1.55), (*t, 0), (0, 0, 1), F, H, 0., (*n, 0)); r = list(F.exterior.coords); [B.f([(*(a + t * p[0] + n * .3), zo - 1.55 + p[1]), (*(a + t * q[0] + n * .3), zo - 1.55 + q[1]), (*(a + t * q[0] - n * .05), zo - 1.55 + q[1]), (*(a + t * p[0] - n * .05), zo - 1.55 + p[1])], H) for p, q in zip(r, r[1:])]
    for px, py in G:
        ux, uy = np.sign(px - cx), np.sign(py - cy)
        for n in ((ux, 0), (0, uy)): pfeiler(B, (px - (n[1] != 0) * ux * .55, py - (n[0] != 0) * uy * .55), n, 1., [(zg - .1, 30.4, .72), (30.4, 34.7, .5)], None, .5)
    B.prisma(R(-.1), zo - .05, zo + .3, H, None, H); O = R(.5); B.prisma(R(.35), zo + .25, zo + .55, H, None, H); B.prisma(O, zo + .5, zo + .8, 'blei', None, 'blei')
    for px, py in E: v = _e((np.sign(px - cx), np.sign(py - cy))); p = np.array([px, py]) - v * .3; quader(B, p, v, -.16, .16, -.2, 1.7, zo + .02, zo + .36, H); knolle(B, (*(p + v * 1.75), zo + .2), .22)
    I = R(.05); ry = 1.6; A, C = (cx, cy - ry, 41.6), (cx, cy + ry, 41.6); I = [(*p, zo + .78) for p in I]; B.f([I[0], I[1], C], 'hb'); B.f([I[1], I[2], A, C], 'hb'); B.f([I[2], I[3], A], 'hb'); B.f([I[3], I[0], C, A], 'hb'); B.leiste([A, C], .3, .12, 'kb'); [B.leiste([p, q], .24, .09, 'kb', (p[0] - cx, p[1] - cy, 5.)) for p, q in zip(I, (C, C, A, A))]
    for a, b in zip(O, O[1:] + O[:1]):          # Geländer um das Turmdach
        for h in (.45, .95): B.leiste([(*a, zo + .8 + h), (*b, zo + .8 + h)], .05, .05, 'iron')
        for t in np.linspace(0, 1, 6)[:-1]: p = np.array(a) + (np.array(b) - a) * t; B.stab((*p, zo + .75), (*p, zo + 1.78), .03, 'iron', 4)
    # ---- Sakristei im Norden, Schornsteintürmchen ----
    SA = [(12.6, -4.4), (21., -4.4), (21., -12.6), (12.05, -12.6), (12.05, -8.6)]; B.zug(SA, 0, 4.7, D, lambda i, L: reihe(max(1, int(L / 2.8)), 1.7, 1., 2., 's', .6)(L) if i in (1, 2) else [], False); sims(B, [(16.5, -4.4)] + SA[1:], 1.1, H, .18, .36, False); sims(B, [(16.5, -4.4)] + SA[1:], 4.4, H, .3, .4, False)
    B.sattel(12.05, 21., -12.6, -4.4, 4.75, 8.4, S, .35, True, (2.6, 2.6)); O = B.ecke(17.6, -6.9, .6)[::-1]; B.zug(O, 5., 12.6, D, None); sims(B, O, 12.3, H, .22, .5); sims(B, O, 9., H, .14, .3); [B.f([(*O[i], 12.6), (*O[(i + 1) % 8], 12.6), (17.6, -6.9, 14.6)], H) for i in range(8)]
