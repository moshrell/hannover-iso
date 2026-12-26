# Christuskirche (1859–64, Hase): Backstein-Neugotik; Grundriss/Höhen LGLN (Luftbild, Höhenmodell), Gliederung nach Fotos (Wikimedia Commons)
# Alle Körper sind geschlossen und stecken ineinander (keine Fugen): Wimperge liegen in der Wandfläche, Dächer beginnen in der Wand, Pfeiler reichen in die Wand.
from modell import *
import shapely.geometry as sg, shapely.ops as so
KIRCHE = 2; BLICK = -2.2          # von Südwesten wie auf dem Abendfoto: Portal, Turm, Südseite
D, H, M_, S = 'bk', 'dh', 'st', 'sl'          # Backstein, verwitterter Sandstein (Abdeckungen, Fialen), heller Stein (Maßwerk), Schiefer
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
        nx = stufen[i + 1][2] if i + 1 < len(stufen) else 0.; quader(B, m, n, -b / 2, b / 2, -bk, a, z0, z1 + .02, D); g = b / 2 + .06; e = nx - .08; profil(B, m, n, -g, g, [(e, z1 - .13), (a + .09, z1 - .13), (a + .09, z1 + .03), (e, z1 + (a - e) * 1.1)], 'blei' if z1 == 5.2 else H)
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
def giebelwand(B, a, b, z0, zt, G, mat, teile=()):       # Wand mit Wimpergen in derselben Fläche: G = [(Mitte, halbe Breite, Fuß, Spitze)…]
    L = math.dist(a, b); z1 = max([g[3] for g in G] + [zt]); F = sg.box(0, 0, L, zt - z0)
    for m, w, zf, zg in G: F = F.union(sg.Polygon([(m - w, zf - z0), (m + w, zf - z0), (m, zg - z0)]))
    B.wand(a, b, z0, z1, mat, teile, [(x, z1 - z0 - y) for x, y in list(F.exterior.coords)[:-1]])
def wimperg(B, a, b, m, w, zf, zg, zt, steig, krabben=4, dach=True, blume=.95):      # Abdeckung, Krabben, Kreuzblume und das Satteldach dahinter bis ins Hauptdach (Neigung steig, Traufe zt)
    a, b = np.array(a, float), np.array(b, float); u = _e(b - a); n = np.array([-u[1], u[0]]); P = lambda s, e, z: (*(a + u * s - n * e), z); st = (zg - zf) / w
    strang(B, [P(m - w - .05, 0, zf - .05 * st), P(m, 0, zg), P(m + w + .05, 0, zf - .05 * st)], n, -.42, .2, -.16, .16, H)
    for k in (-1, 1):
        for i in range(krabben): t = (i + .7) / (krabben + .4); knolle(B, P(m + k * (w * (1 - t) + .2), .1, zf + (zg - zf) * t + .14), .17)
    p = P(m, .1, zg); kreuzblume(B, p[0], p[1], zg + .05, blume, H, n)
    if dach:
        T = (zg - zt) / steig; w1 = (zg - zt) / st + .12
        for k in (-1, 1): B.f([P(m + k * w1, .02, zg - w1 * st), P(m, .02, zg - .02), P(m, T + .12, zg - .02), P(m + k * w1, .3, zg - w1 * st)], S)
        B.leiste([P(m, .3, zg - .02), P(m, T, zg - .02)], .26, .1, 'blei')
def pass_(x, y, r, k=4, w=0.):        # Vierpass/Sechspass als Fläche: k Kreise um die Mitte
    q = .5 if k < 5 else .56; return sg.MultiPoint([(x + r * q * math.cos(w + 2 * pi * i / k), y + r * q * math.sin(w + 2 * pi * i / k)) for i in range(k)]).buffer(r * (.42 if k < 5 else .30), 3).union(sg.Point(x, y).buffer(r * .42, 3)).simplify(r * .02)
def blatt_(w, a, b, d0, d1):          # Rosenblatt: vom Abstand a (Breite d0) bis b (Breite d1), außen rund
    c, s_ = math.cos(w), math.sin(w); P = [(a, -d0 / 2), (b - d1 / 2, -d1 / 2)] + [(b - d1 / 2 + d1 / 2 * math.sin(t), -d1 / 2 * math.cos(t)) for t in np.linspace(0, pi, 6)[1:-1]] + [(b - d1 / 2, d1 / 2), (a, d0 / 2)]; return sg.Polygon([(x * c - y * s_, x * s_ + y * c) for x, y in P])
def masswerk(B, m, n, z, G, e, tief, mat):       # durchbrochene Platte G (u, z) mit Laibungen, Vorderseite e vor der Wand
    n = _e(n); u = np.array([n[1], -n[0]]); m = np.array(m, float); ebene(B, m, n, e, z, G, mat); Q = lambda p, d: (*(m + u * p[0] + n * d), z + p[1])
    for g in (G.geoms if hasattr(G, 'geoms') else [G]):
        for R in [g.exterior, *g.interiors]: C = list(R.coords); [B.f([Q(p, e), Q(q, e), Q(q, e - tief), Q(p, e - tief)], mat) for p, q in zip(C, C[1:])]
def scheibe(B, m, n, z, r, e, blatt=8):        # Blendrose: heller Putz, davor Maßwerk aus Backstein (große Rose mit zwölf Blättern und zwölf Vierpässen, kleine als Sechspass)
    n = _e(n); m = np.array(m, float); G = sg.Point(0, 0).buffer(r * 1.1, 8)
    if r > 1: H_ = [blatt_(2 * pi * i / 12, r * .25, r * .60, .06, r * .20) for i in range(12)] + [pass_(r * .80 * math.cos(w), r * .80 * math.sin(w), r * .155, 4, w) for w in [2 * pi * (i + .5) / 12 for i in range(12)]] + [pass_(0, 0, r * .16)]
    else: H_ = [pass_(0, 0, r * .92, 6 if blatt == 6 else 5, pi / 2)]
    ebene(B, m, n, e + .045, z, so.unary_union(H_).buffer(.012, 1), 'pl')          # Putz nur in den Öffnungen: verdeckte Flächen dunkeln beim Einbrennen ab
    masswerk(B, m, n, z, G.difference(so.unary_union(H_)), e + .085, .1, D); B.leiste([(*(m + np.array([n[1], -n[0]]) * r * 1.05 * math.cos(t) + n * (e + .1)), z + r * 1.05 * math.sin(t)) for t in np.linspace(0, 2 * pi, 29)[:-1]], .12 if r > 1 else .08, .07, D, (*n, 0), True)
def foil(u, z, R, k): return [(u + R * (.56 + .36 * abs(math.cos(k * t / 2))) * math.cos(t + pi / 2), z + R * (.56 + .36 * abs(math.cos(k * t / 2))) * math.sin(t + pi / 2)) for t in np.linspace(0, 2 * pi, 6 * k + 1)[:-1]]
def mass(u, z, w, h, n=2, r='dh', lit=None, b=.13):       # Maßwerkfenster: Lanzetten, darüber Kreise mit Vier- und Sechspässen (überschreibt modell.mass)
    q = fen(u, z, w, h, 'g', 1, 1, r, lit); zc = z + h - .837 * w; S = []; K = lambda x, y, R, k: S.extend([{'z': True, 'p': [(x + R * math.cos(t), y + R * math.sin(t)) for t in np.linspace(0, 2 * pi, 17)[:-1]]}, {'z': True, 'p': foil(x, y, R, k)}])
    def kopf(x, g): o = _bog(g, g * 1.2)[2:]; S.append({'z': False, 'p': [(x + a, zc + c - g * (1.2 - .837)) for a, c in o]})
    if n > 1: S.extend({'z': False, 'p': [(u - w / 2 + w / n * i, z), (u - w / 2 + w / n * i, zc)]} for i in range(1, n)); [kopf(u - w / 2 + w / n * (i + .5), w / n) for i in range(n)]
    if n == 2: K(u, zc + .52 * w, .2 * w, 4)
    if n == 3: K(u, zc + .52 * w, .2 * w, 6); [K(u + s * .235 * w, zc + .31 * w, .085 * w, 4) for s in (-1, 1)]
    if n == 4: K(u, zc + .52 * w, .2 * w, 6); [(kopf(u + s * w / 4, w / 2), K(u + s * w / 4, zc + .26 * w, .1 * w, 4)) for s in (-1, 1)]
    y = z + 1.1
    while y < zc: S.append({'z': False, 'p': [(u - w / 2, y), (u + w / 2, y)]}); y += 1.1
    q.append({'c': f'mul r:{r}', 's': S, 'b': b}); return q
def westrose(B, m, n, z, r, e):      # Radfenster im Westen: Blätter innen, außen zwei Reihen Vierpässe, dunkler Formstein
    P = lambda k, f, w0=0.: [(r * f * math.cos(w), r * f * math.sin(w), w) for w in [2 * pi * (i + w0) / k for i in range(k)]]
    H_ = [pass_(0, 0, r * .11)] + [blatt_(w, r * .14, r * .33, .06, r * .095) for _, _, w in P(12, 1)] + [pass_(x, y, r * .075, 4, w) for x, y, w in P(12, .40, .5)] + [blatt_(w, r * .52, r * .70, r * .09, r * .115) for _, _, w in P(20, 1)] + [pass_(x, y, r * .085, 4, w) for x, y, w in P(20, .755, .5)] + [blatt_(w, r * .80, r * .945, r * .10, r * .13) for _, _, w in P(20, 1)]
    masswerk(B, m, n, z, sg.Point(0, 0).buffer(r, 10).difference(so.unary_union(H_)), e, .12, 'bkd')
    u = np.array([n[1], -n[0]]); [B.leiste([(*(np.array(m) + u * r * f * math.cos(t) + np.array(n) * e), z + r * f * math.sin(t)) for t in np.linspace(0, 2 * pi, 41)[:-1]], .1, .06, 'bkd', (*n, 0), True) for f in (.47, .985)]
_rose = rose
def rose(u, z, w, *a, **k): e = .1 if w < 2 else .2; return auf(u, z - w / 2 - e, w + 2 * e, w + 2 * e, 'bkd', 'o') + _rose(u, z, w, *a, **k)         # Rosenfenster in dunklem Formsteinring (ohne Sohlbank darunter)
def bau(B):
    ym = -.5; h = 10.1; yS, yN = ym + h, ym - h; zf = 29.5; st = 1.2; zt = zf - h * st; xW, xE = -23., 16.6; zw = zt + .35; mx = np.array([18.2, ym]); Bl = lambda i: 'blei'
    # ---- Schiff: Wand und Wimperge aus einem Stück ----
    pf = [(0, 5.2, 1.7), (5.2, 11.6, 1.3), (11.6, 15.6, .95)]; WG = 3.1; zg = zt + 5.3
    for s, y in ((1, yS), (-1, yN)):
        a, b = ((xW, y), (xE, y)) if s > 0 else ((xE, y), (xW, y)); f = lambda x: (x - xW) if s > 0 else (xE - x)
        J = [(-18.5, WG, 2.6, 3), (-10.9, WG, 2.6, 3), (-3.25, WG, 2.6, 3), (13.9, 2.5, 2.1, 2)]; G = [(f(x), w, zt - .1, zg if w > 3 else zt + 4.5) for x, w, _, _ in J]
        t = [q for x, w, b_, k in J for q in mass(f(x), 5.75, b_, 8.7, k, M_, 'hi' if s < 0 and x == -18.5 else 'off') + bogen(f(x), 5.75, b_, 8.7, .3, 'g') + bogen(f(x), 5.75, b_, 8.7, .62, 'g') + rose(f(x), zt + 1.35, 1.3, 6, D, 'off')]
        giebelwand(B, a, b, 0, zw, G, D, t)
        for g in G: wimperg(B, a, b, *g, zt, st)
        for p, q in ((xW, J[0][0] - WG), (J[0][0] + WG, J[1][0] - WG), (J[1][0] + WG, J[2][0] - WG), (J[2][0] + WG, 1.2), (10.8, J[3][0] - 2.5), (J[3][0] + 2.5, xE)): strang(B, [(p, y, zw), (q, y, zw)], (0, s), -.42, .16, -.1, .1, H)
        for x in (-14.7, -7.1): pfeiler(B, (x, y), (0, s), 1.05, pf, (.42, .85, 19.6, 3.4))
        pfeiler(B, (xW + .55, y), (0, s), 1.1, pf, (.42, .95, 20.4, 3.8)); pfeiler(B, (xW, y - s * .55), (-1, 0), 1.1, pf); pfeiler(B, (xE - .05, y - s * .05), (.42, s), 1.05, pf, (.42, .85, 19.6, 3.4), .9)
        for x in (-14.7, -7.1): B.stab((x + .72, y + s * .14, 5.4), (x + .72, y + s * .14, zt - .1), .075, 'blei', 6)       # Fallrohre
    B.wand((xW, yN), (xW, yS), 0, zf + .3, D, [], [(0, zf - zt), (h, 0), (2 * h, zf - zt), (2 * h, zf + .3), (0, zf + .3)]); strang(B, [(xW, yN, zt + .25), (xW, ym, zf + .25), (xW, yS, zt + .25)], (-1, 0), -.45, .18, -.2, .15, H)
    # Dächer: Hauptdach, Nebenapsiden (Fächer) und Hauptapsis teilen sich die Kanten
    V = [(xE, yS), (18.6, 7.6), (18.6, 4.9), (21.7, 3.9), (23., 1.5)]; V = V + [(x, 2 * ym - y) for x, y in V[::-1]]; TOP = (*mx, zf)
    for s in (1, -1):
        W_ = V[:5] if s > 0 else V[::-1][:5]; y = W_[0][1]; aS = (13.7, ym + s * 5.7, zf - 5.7 * st); E_ = [(*p, zt) for p in W_]
        B.f([(xW + .1, y, zt), E_[0], aS, TOP, (xW + .1, ym, zf)], S); B.f([E_[0], E_[1], aS], S); B.f([E_[1], E_[2], aS], S); B.f([E_[2], TOP, aS], S); B.f([E_[2], E_[3], TOP], S); B.f([E_[3], E_[4], TOP], S)
        for p, q in ((E_[1], aS), (E_[0], aS), (E_[3], TOP), (E_[4], TOP)): B.leiste([p, q], .24, .1, 'blei', (.6, s * .4, 1))
    B.f([(*V[4], zt), (*V[5], zt), TOP], S); B.leiste([(xW, ym, zf), TOP], .36, .16, 'blei'); B.dreh(*mx, [(zf - .3, .25), (zf + .35, .2), (zf + .5, .3), (zf + .8, .3), (zf + .95, .06)], 'gold', 8); B.stab((*mx, zf + .8), (*mx, zf + 2.9), .05, 'iron', 6); B.kasten(mx[0] - .03, ym - .55, zf + 2.2, .06, 1.1, .5, 'gold', unten='gold')
    # ---- Chor: Nebenapsiden und Hauptapsis ----
    for i in range(9):
        a, b = V[i], V[i + 1]; L = math.dist(a, b); m = L / 2; w = min(1.75, m - .35); zg_ = zt - .1 + w * 1.75; ap = (13.7, ym + 5.7) if i < 2 else (13.7, ym - 5.7) if i > 6 else tuple(mx); az = zf - 5.7 * st if i < 2 or i > 6 else zf; ln = sg.LineString([a, b]); u = _e(np.array(b) - a); dv = np.array(ap) - a; dist = abs(u[0] * dv[1] - u[1] * dv[0]); bw = min(1.75, L - 1.5); unt = 5.75 if i in (0, 8) else 11.6
        giebelwand(B, a, b, 0, zw, [(m, w, zt - .1, zg_)], D, mass(m, unt, bw, 15.9 - unt, 2 if bw > 1.3 else 1, M_, 'dim' if i in (3, 4, 5) else 'off') + bogen(m, unt, bw, 15.9 - unt, .26, 'g') + fen(m, zt + .68, .68, .68, 'o', 1, 1, D, 'off'))
        wimperg(B, a, b, m, w, zt - .1, zg_, zt, (az - zt) / dist, 3, True, .8)
        for p, q in ((0, m - w), (m + w, L)): strang(B, [(*(np.array(a) + u * p), zw), (*(np.array(a) + u * q), zw)], (-u[1], u[0]), -.42, .16, -.1, .1, H)
    for i in range(1, 9):       # Wandvorlagen an den Ecken, darüber Fialen
        n = _e(_e(np.array(V[i]) - V[i - 1]) - _e(np.array(V[i + 1]) - V[i])) if i < 9 else 0; quader(B, V[i], n, -.38, .38, -.6, .3, 0 if i in (1, 8) else 6., 16.3, D); nadel(B, *(np.array(V[i]) - n * .08), 16., 19., .66, 2.3, n)
    zk, zr = 8.4, 10.9; Pf = [(18.9, 8.9), (23.4, 7.2), (27.3, 2.9)]; Pf = Pf + [(x, 2 * ym - y) for x, y in Pf[::-1]]; Vi = [V[1], V[3], V[4], V[5], V[6], V[8]]
    for i in range(5):       # Kapellenkranz: geschlossener Ring, je Kapelle Stirnwand mit Wimperg
        p, q = np.array(Pf[i]), np.array(Pf[i + 1]); L = math.dist(p, q); u = (q - p) / L; n = np.array([-u[1], u[0]]); fl, fr = p + u * .95 + n * 1.3, q - u * .95 + n * 1.3; W = L - 1.9; m = W / 2; mi = (fl + fr) / 2; g = m - .1; zg_ = zk + g * 1.5; ci, cj = np.array(Vi[i]), np.array(Vi[i + 1]); tief = [2.6, 4.4, 5.6, 4.4, 2.6][i]
        giebelwand(B, tuple(fl), tuple(fr), 0, zk + .15, [(m, g, zk, zg_)], D, mass(m, 5.5, min(1.8, W - 1.6), 2.8, 2, M_, 'dim' if i == 2 else 'off') + bogen(m, 5.5, min(1.8, W - 1.6), 2.8, .24, 'g') + (rose(m, zk + 1.15 + g * .22, .95, 6, D, 'off') if W > 3.5 else [])); wimperg(B, fl, fr, m, g, zk, zg_, zk, 1., 3, False, .75)
        giebelwand(B, tuple(fr), tuple(fl), zk - .3, zk + .15, [(m, g, zk, zg_)], D) if 0 else B.f([(*(fl - n * .3 + u * .1), zk - .2), (*(fr - n * .3 - u * .1), zk - .2), (*(mi - n * .3), zg_ - .1)], D)
        for a, b in ((p, fl), (fr, q)): B.wand(tuple(a), tuple(b), 0, zk + .15, D); d = _e(b - a); strang(B, [(*a, zk + .15), (*b, zk + .15)], (-d[1], d[0]), -.35, .16, -.1, .1, H)
        R1 = (*(mi - n * 2.), zr); C = (*((ci + cj) / 2), zr); e = [(*x, zk) for x in (ci, p, fl, fr, q, cj)]
        for t in ((e[0], e[1], R1), (e[0], R1, C), (e[1], e[2], R1), (e[2], e[3], R1), (e[3], e[4], R1), (e[4], e[5], R1), (e[5], C, R1)): B.f(t, S)
        B.leiste([R1, C], .26, .1, 'blei')
        for x in (e[2], e[3]): B.leiste([x, R1], .22, .09, 'blei', (*(np.array(x[:2]) - R1[:2]), 2.))
        if i in (0, 4): seitentuer(B, mi, n)
    for a, b in ((V[1], Pf[0]), (Pf[5], V[8])): B.wand(a, b, 0, zk + .15, D); d = _e(np.array(b) - a); strang(B, [(*a, zk + .15), (*b, zk + .15)], (-d[1], d[0]), -.35, .16, -.1, .1, H)
    for i, (p, v) in enumerate(zip(Pf, Vi)):         # Pfeiler zwischen den Kapellen, Strebebögen zum Hochchor
        p, v = np.array(p), np.array(v); r = _e(p - v); pfeiler(B, p, r, .95, [(0, 5.2, 1.35), (5.2, 9.2, .95)], (.1, .9, 12.4, 2.9), 1.1); l = math.dist(p, v)
        if 0 < i < 5: k = l + .3; Bg = [(x, 10.6 + 3.6 * math.sin(x / k * pi / 2)) for x in np.linspace(0, k, 7)]; profil(B, p, -r, -.26, .26, [(-.1, 11.)] + Bg + [(k, 15.4), (-.1, 12.)], D); profil(B, p, -r, -.36, .36, [(-.1, 11.9), (k, 15.3), (k, 15.6), (-.1, 12.2)], H); quader(B, v, r, -.45, .45, -.7, .3, 7., 16.2, D); profil(B, v, r, -.5, .5, [(-.3, 16.1), (.38, 16.1), (.38, 16.22), (-.3, 17.)], H)
    ring = [(xW, yS), (.9, yS), (.9, 16.2), (11.1, 16.2), (11.1, yS), V[0], V[1]]
    for i in range(5): p, q = np.array(Pf[i]), np.array(Pf[i + 1]); u = _e(q - p); n = np.array([-u[1], u[0]]); ring += [tuple(p), tuple(p + u * .95 + n * 1.3), tuple(q - u * .95 + n * 1.3)]
    ring += [Pf[5], V[8], V[9], (11.1, yN), (11.1, -16.9), (.9, -16.9), (.9, yN), (xW, yN)]; sims(B, ring, .7, D, .24, .5); sims(B, ring, 5.2, 'blei', .24, .42)
    # ---- Querhaus ----
    for s, ye in ((1, 16.2), (-1, -16.9)):
        x0, x1 = .9, 11.1; xm = 6.; L = x1 - x0; m = L / 2; zq = 27.; ze = 17.6; a, b = ((x0, ye), (x1, ye)) if s > 0 else ((x1, ye), (x0, ye)); y0 = yS if s > 0 else yN; dy = (zq - ze) / m; n = (0, s)
        T = [ges(ze - .15), ges(ze + 1.5), mass(m, 6.6, 3.6, 9.4, 4, M_, 'off'), bogen(m, 6.6, 3.6, 9.4, .3, 'g'), bogen(m, 6.6, 3.6, 9.4, .62, 'g'), rose(m, 21.6, 2.9, 12, D, 'off'), lin([(m + 1.75 * math.cos(t), 21.6 + 1.75 * math.sin(t)) for t in np.linspace(0, 2 * pi, 25)[:-1]], True)] + [auf(1.05 + (L - 2.1) * (i + .5) / 15, ze + .2, .36, .98, 'pl', 'g') for i in range(15)]
        giebelwand(B, a, b, 0, ze + .3, [(m, m, ze, zq)], D, T); wimperg(B, a, b, m, m, ze, zq, zq - .1, 1., 9, False, 1.9)
        for x, k in ((x0, -1), (x1, 1)): p, q = ((x, y0), (x, ye)) if (s > 0) == (k < 0) else ((x, ye), (x, y0)); B.wand(p, q, 0, ze + .3, D); strang(B, [(*p, ze + .3), (*q, ze + .3)], (k, 0), -.42, .16, -.1, .1, H)
        for k in (-1, 1): xx = xm + k * m; B.f([(xx, ye - s * .02, ze), (xx, ym + s * ((zf - ze) / st - .1), ze), (xm, ym + s * ((zf - zq) / st - .1), zq - .03), (xm, ye - s * .02, zq - .03)], S)
        B.leiste([(xm, ye - s * .3, zq - .03), (xm, ym + s * (zf - zq) / st, zq - .03)], .32, .12, 'blei')
        for x, k in ((x0, -1), (x1, 1)):       # Eckpfeiler mit Fialenbündel
            pfeiler(B, (x - k * .75, ye), n, 1.5, [(0, 5.2, 1.55), (5.2, 12.6, 1.25), (12.6, 16.2, .95)], (.5, .62, 18.6, 2.3)); pfeiler(B, (x, ye - s * .75), (k, 0), 1.5, [(0, 5.2, 1.55), (5.2, 12.6, 1.25), (12.6, 16.2, .95)], (.5, .62, 18.6, 2.3)); nadel(B, x - k * .55, ye - s * .55, ze - 3., 21.4, 1.35, 4.2, n)
        querportal(B, (xm, ye), n)
    # ---- Westturm: Quadrat mit Uhren, darüber achteckige Glockenstube ----
    x0, x1, y0, y1 = -23.6, -14.2, -5.2, 4.2; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; m = (x1 - x0) / 2; zg = 31.; zo = 44.
    def tw(i, L):
        t = [auf(m + k * d, 25., .62, 2.9, 'bkd', 'g') for k in (-1, 1) for d in (1.95, 2.85)] + ([] if i == 1 else [auf(m + d, 25., .62, 1.55, 'bkd', 'g') for d in (-.85, 0, .85)] + auf(m, 27.35, 2.9, 2.9, 'uhrd'))          # Ostseite: Schiffsdach reicht bis 29,5 m, dort keine Uhr
        if i == 3: t += auf(m, 19.4 - 2.05, 4.1, 4.1, 'bkd', 'o') + fen(m, 19.4 - 1.95, 3.9, 3.9, 'o', 1, 1, D, 'dim') + lin([(m + 2.95 * math.cos(q), 19.4 + 2.95 * math.sin(q)) for q in np.linspace(0, 2 * pi, 41)[:-1]], True) + lin([(m + 3.2 * math.cos(q), 19.4 + 3.2 * math.sin(q)) for q in np.linspace(0, 2 * pi, 41)[:-1]], True)
        return t
    B.zug(E, 0, zg, D, tw); [sims(B, E, z, g_) for z, g_ in ((15.2, D), (24.4, D), (30.65, H))]; B.prisma([(x0 - .15, y0 - .15), (x1 + .15, y0 - .15), (x1 + .15, y1 + .15), (x0 - .15, y1 + .15)], zg - .15, zg + .15, H, 'blei', H)
    for i in range(40):       # weißer Strahlenkranz um die Westrose
        t0, t1 = 2 * pi * (i + .13) / 40, 2 * pi * (i + .87) / 40; yy = (y0 + y1) / 2; ebene(B, (x0, yy), (-1, 0), .035, 19.4, sg.Polygon([(q * math.cos(t), q * math.sin(t)) for q, t in ((2.12, t0), (2.78, t0), (2.84, (t0 + t1) / 2), (2.78, t1), (2.12, t1))]), 'pl')
    westrose(B, (x0, (y0 + y1) / 2), (-1, 0), 19.4, 1.97, .07)
    for n in ((0, 1), (0, -1), (-1, 0)): B.uhr((cx + n[0] * (m + .05), cy + n[1] * (m + .05), 28.8), (*n, 0), 1.22, 'uhrd', True, 'gold')
    for i, (px, py) in enumerate(E):
        ux, uy = np.sign(px - cx), np.sign(py - cy); sw = ux < 0 and uy > 0; hoch = [(0, 5.2, 1.7), (5.2, 14.6, 1.35), (14.6, 21.6, 1.05), (21.6, 28.6, .6)]
        pfeiler(B, (px - ux * .72, py), (0, uy), 1.35, hoch[2:] if sw else hoch, (.16, .66, 31.6, 2.6)); pfeiler(B, (px, py - uy * .72), (ux, 0), 1.35, hoch, (.16, .66, 31.6, 2.6)); nadel(B, px - ux * .95, py - uy * .95, zg - .5, 34.6, 1.45, 4.6)
    r = 3.95; O = B.ecke(cx, cy, r)[::-1]; ls = 2 * r * math.tan(pi / 8)
    for i in range(8):
        a, b = O[i], O[(i + 1) % 8]; hm = (np.array(a) + b) / 2 - [cx, cy]; haupt = min(abs(hm)) < .1; w = ls / 2 - .22; ft = 32.6 if haupt else 35.2; wb = 1.75 if haupt else 1.4
        gz = 41.9; sp_ = 47.6 if haupt else 47.; k = 1.; o_ = _bog(wb, gz - ft)
        lz = [{'c': 'lv', 's': [{'p': [(ls / 2 + x, ft + y) for x, y in o_]}]}]; sch = sg.Polygon(o_); S_ = [sch.intersection(sg.LineString([(-2, y), (2, y)])) for y in np.arange(.4, gz - ft - .3, .5)]
        t = lz + [{'c': 'mul r:kl', 's': [{'z': False, 'p': [(ls / 2 + x, ft + y) for x, y in g.coords]} for g in S_ if g.geom_type == 'LineString' and not g.is_empty], 'b': .17}] + [{'c': f'mul r:{M_}', 'b': .16, 's': [{'z': False, 'p': [(ls / 2, ft), (ls / 2, ft + (gz - ft) * .8)]}, {'z': False, 'p': [(ls / 2 - wb / 2, ft + 3.9), (ls / 2 + wb / 2, ft + 3.9)]}, {'z': True, 'p': [(ls / 2 + x, ft + y) for x, y in o_]}] + [{'z': False, 'p': [(ls / 2 + q * wb / 4 + x, ft + z_ + y) for x, y in spitz(wb / 2, .75, 3)]} for q in (-1, 1) for z_ in (3.1, (gz - ft) * .8 - .7)]}]
        giebelwand(B, a, b, zg, zo, [(ls / 2, w, 41.4, sp_)], D, t + bogen(ls / 2, ft, wb, gz - ft, .2, 'g') + auf(ls / 2, 44.35, .4, .7, 'pl', 'g'))
        wimperg(B, a, b, ls / 2, w, 41.4, sp_, 41.4, 1., 5, False, .9); n = hm / np.linalg.norm(hm); mi = np.array([cx, cy]) + hm; ebene(B, mi, n, .03, 43.55, so.unary_union([pass_(.2 * math.cos(q), .2 * math.sin(q), .13, 4, 0) for q in (0, pi / 2, pi, 3 * pi / 2)]).buffer(.01, 1), 'pl'); masswerk(B, mi, n, 43.55, sg.Point(0, 0).buffer(.46, 5).difference(so.unary_union([pass_(.2 * math.cos(q), .2 * math.sin(q), .13, 4, 0) for q in (0, pi / 2, pi, 3 * pi / 2)])), .07, .08, D)
        t_ = np.array([-n[1], n[0]]); [B.f([(*(mi + t_ * k * w), 41.4), (*mi, sp_ - .03), (*(mi - n * 1.6), sp_ - .03), (*(mi + t_ * k * w * .75 - n * 1.6), 41.4)], S) for k in (-1, 1)]; B.f([(*(mi + t_ * w * .8 - n * .4), 42.2), (*(mi - t_ * w * .8 - n * .4), 42.2), (*(mi - n * .4), sp_ - .2)], D)
        q = np.array(a) - [cx, cy]; nq = q / np.linalg.norm(q); p = np.array([cx, cy]) + q * 1.03; quader(B, p, nq, -.36, .36, -.5, .32, zg, 41.2, D); profil(B, p, nq, -.42, .42, [(-.4, 41.1), (.4, 41.1), (.4, 41.25), (-.4, 42.)], H); profil(B, p, nq, -.42, .42, [(.3, 36.9), (.5, 36.9), (.5, 37.05), (.3, 37.3)], H); nadel(B, *(p - nq * .1), 41., 45.4, .56, 2.6, nq)
    sims(B, O, zg + 1.1, H)
    B.prisma(B.ecke(cx, cy, r + .12), zo - .2, zo + .1, H, 'blei', H)
    r0 = 3.7; zt_ = 69.2; ho = zt_ - zo; R = lambda z: r0 * (zt_ + .4 - z) / (ho + .4); B.dreh(cx, cy, [(zo - .1, R(zo - .1)), (zt_, R(zt_))], 'kl', 8)
    for i in range(8):          # Helm: Steinrippen mit Krabben, umlaufende Bänder, Luken
        a = pi / 8 + i * pi / 4; f = 1 / math.cos(pi / 8); P = lambda z, d=0.: (cx + (R(z) * f + d) * math.cos(a), cy + (R(z) * f + d) * math.sin(a), z); B.leiste([P(zo, -.06), P(zt_, -.03)], .26, .17, H, (math.cos(a), math.sin(a), .15))
        for z in np.arange(zo + 3.2, zt_ - .7, 1.35): knolle(B, P(z, .17), .15 if z < 60 else .12)
        if i % 2 == 0: a2 = i * pi / 4; n = (math.cos(a2), math.sin(a2)); z = 53.2; p = np.array([cx, cy]) + np.array(n) * R(z); quader(B, p, n, -.42, .42, -.6, .1, z, z + 1., D); [B.f([(*(p + np.array([-n[1], n[0]]) * k * .5 + np.array(n) * .16), z + .95), (*(p + np.array(n) * .16), z + 1.75), (*(p - np.array(n) * .7), z + 1.75), (*(p + np.array([-n[1], n[0]]) * k * .5 - np.array(n) * .6), z + .95)], H) for k in (-1, 1)]; ebene(B, p, n, .1, z + .95, sg.Polygon([(-.42, 0), (.42, 0), (0, .72)]), D); ebene(B, p, n, .135, z + .12, sg.Polygon(spitz(.42, 1., 4)), 'dark')
    for z in (47.8, 49.6, 51.4, 53.2 - .3, 55.6, 57.6, 60.): B.dreh(cx, cy, [(z, R(z) - .1), (z, R(z) + .1), (z + .22, R(z + .22) + .1), (z + .32, R(z + .32) - .1)], H, 8)
    B.dreh(cx, cy, [(zt_ - .6, .1), (zt_ - .45, .34), (zt_ - .2, .34), (zt_, .14)], H, 8); kreuzblume(B, cx, cy, zt_ - .1, 1.5)
    # Treppentürmchen in der Ecke zum Südschiff
    q = (-24.1, 5.45); O = B.ecke(*q, 1.3)[::-1]; B.zug(O, 0, 15.6, D, lambda i, L: auf(L / 2 - .2, 14., .24, 1., 'dark', 'g') + auf(L / 2 + .2, 14., .24, 1., 'dark', 'g') + (auf(L / 2, 3. + 3.4 * ((i * 3) % 4), .22, .9, 'dark') if i % 2 else [])); [sims(B, O, z, g_, .2, .36) for z, g_ in ((.7, D), (5.2, 'blei'), (13.4, D))]; B.prisma(B.ecke(*q, 1.45), 15.5, 15.7, H, H, H); O = B.ecke(*q, 1.42); [B.f([(*O[i], 15.7), (*O[(i + 1) % 8], 15.7), (*q, 18.6)], D) for i in range(8)]
    vorhalle(B, x0)
def seitentuer(B, m, n):      # kleine Pforte an der Südkapelle
    n = _e(n); V = sg.Polygon([(-1.05, 0), (1.05, 0), (1.05, 2.9), (0, 4.6), (-1.05, 2.9)]).difference(sg.Polygon(spitz(1.6, 3.2, 8))); ebene(B, m, n, .5, .2, V, D); u = np.array([n[1], -n[0]])
    for k in (-1, 1): p = np.array(m) + u * k * 1.05; B.f([(*(p - n * .3), 0), (*(p + n * .5), 0), (*(p + n * .5), 3.1), (*(p - n * .3), 3.1)], D); quader(B, p + n * .2, n, -.16, .16, -.4, .42, 0, 2.95, H)
    w, h, e = portal(B, m, n, .2, 1.6, 3.2, 2, .1, .14, .14, .5, [D, H], .1); tuerblatt(B, m, n, .2, w, h, h - .02 - w * .8, e, 'holz'); quader(B, m, n, -1.05, 1.05, -.2, .5, 0, .22, H); quader(B, m, n, -1.2, 1.2, -.2, .85, 0, .12, H)
    P = lambda x, z: (*(np.array(m) + u * x), z); strang(B, [P(-1.2, 2.9), P(0, 4.85), P(1.2, 2.9)], n, -.3, .62, -.1, .14, H); kreuzblume(B, m[0] + n[0] * .5, m[1] + n[1] * .5, 4.95, .6, H, n)
def querportal(B, m, n):        # Portal des Querhauses: vorgezogen, gestufte Laibung, Wimperg, Standfiguren unter Baldachinen
    n = _e(n); u = np.array([n[1], -n[0]]); e = .95; b = 1.75; m = np.array(m, float); P = lambda x, d, z: (*(m + u * x + n * d), z); z0 = .35
    V = sg.Polygon([(-b, 0), (b, 0), (b, 4.4), (0, 7.4), (-b, 4.4)]).difference(sg.Polygon(spitz(2.9, 4.9, 8))); ebene(B, m, n, e, z0, V, D)
    for k in (-1, 1): B.f([P(k * b, -.3, 0), P(k * b, e, 0), P(k * b, e, 4.9), P(k * b, -.3, 4.9)], D); B.f([P(k * (b + .12), -.2, 4.55), P(k * (b + .12), e, 4.55), P(0, e, 7.75), P(0, -.2, 7.75)], H)
    quader(B, m, n, -b, b, -.2, e, 0, z0, H); [quader(B, m, n, -b - .3 - .3 * i, b + .3 + .3 * i, -.2, e + .35 * (i + 1), 0, z0 - .12 * (i + 1), H) for i in range(2)]
    w, h, e1 = portal(B, m, n, z0, 2.9, 4.9, 3, .17, .24, .2, e, [D, H, D], .12); tuerblatt(B, m, n, z0, w, h, 2.75, e1, 'pl'); scheibe(B, m, n, 3.95, .36, e1, 5); scheibe(B, m, n, 6.15, .42, e, 6)
    strang(B, [P(-b - .1, 0, 4.6), P(0, 0, 7.85), P(b + .1, 0, 4.6)], n, .3, e + .2, -.14, .14, H); kreuzblume(B, *P(0, e, 0)[:2], 7.95, 1.1, H, n)
    for k in (-1, 1):
        for i in range(4): t = (i + .7) / 4.4; knolle(B, P(k * ((b + .1) * (1 - t) + .2), e, 4.6 + 3.25 * t + .14), .15)
        p = P(k * (b + .42), .62, 0)[:2]; B.dreh(*p, [(0, .32), (.5, .32), (.6, .22), (3.4, .2), (3.6, .36), (3.8, .36)], M_, 8); plastik(B, 'figur', *p, 3.8, 1.7, n, M_); quader(B, m + u * k * (b + .42), n, -.34, .34, -.2, .95, 5.7, 5.95, H); nadel(B, *p, 5.85, 6.3, .55, 1.5, n, H, False); quader(B, m + u * k * (b + .42), n, -.3, .3, -.2, .3, 3.2, 5.8, D)
def vorhalle(B, xt):         # offene Vorhalle: Spitzbogen, tiefe Halle mit gewölbter Decke, hinten das gestufte Hauptportal mit Figuren
    xv, y0, y1 = -30., -5., 4.; m = (xv, (y0 + y1) / 2); n = (-1, 0); ym = m[1]; w, h, z0 = 5.3, 8.5, .3; b = 4.5; ze = 10.2; sp_ = 17.4; dk = .9
    F = sg.box(0, 0, 2 * b, ze).union(sg.Polygon([(b - 3.75, 8.1), (b + 3.75, 8.1), (b, sp_)])); B.loch((xv, y0), (xv, y1), 0, list(F.exterior.coords)[:-1], [[(b + x, y - .02 if y < .01 else y) for x, y in spitz(w, h, 12, z0)] + [(b + w / 2, -.1), (b - w / 2, -.1)]], dk, D)
    P = lambda x, d, z: (xv - d, ym + x, z); A = [P(-3.75, 0, 8.1), P(0, 0, sp_), P(3.75, 0, 8.1)]; strang(B, A, n, -dk - .1, .3, -.2, .2, H); kreuzblume(B, xv - .1, ym, sp_ + .15, 1.7, H, n)
    for k in (-1, 1):
        for i in range(9): t = (i + .6) / 9.4; knolle(B, P(k * (3.75 * (1 - t) + .26), .05, 8.1 + 9.3 * t + .12), .22)
    for r, d in ((.0, .12), (.34, .07)): strang(B, [P(x, 0, z) for x, z in spitz(w + 2 * r, h + r * 1.2, 12, z0)], n, -.2, d, -.02, .2 - r * .2, H if not r else D)
    scheibe(B, m, n, 11.35, 1.35, .0, 12); scheibe(B, (xv, ym), n, 14., .5, .0, 6); [scheibe(B, (xv, ym + k * 1.95), n, 9.35, .42, 0., 6) for k in (-1, 1)]
    B.wand((xv, y1), (xt + .3, y1), 0, ze, D, [q for i in range(9) for q in auf(1.9 + .5 * i, 9., .26, .95, 'dark', 'b')]); B.wand((xt + .3, y0), (xv, y0), 0, ze, D, [q for i in range(9) for q in auf(.75 + .5 * i, 9., .26, .95, 'dark', 'b')])
    for y, s in ((y1, 1), (y0, -1)): strang(B, [(xv, y, ze), (xt + .3, y, ze)], (0, s), -.42, .16, -.1, .1, H)
    for k in (-1, 1): strang(B, [P(k * 3.2, 0, ze), P(k * b, 0, ze)], n, -dk - .1, .16, -.1, .1, H)
    for t in ([(-2.35, 9.95), (-1.62, 9.75), (-1.95, 11.05)], [(-3.3, 8.75), (-2.62, 8.62), (-2.75, 9.35)], [(-.3, 13.0), (.3, 13.0), (0, 13.42)]):       # weiße Putzzwickel neben den Rosen
        for k in ((-1, 1) if t[0][0] < -1 else (1,)): ebene(B, m, n, .03, 0, sg.Polygon([(x * k, z) for x, z in t]), 'pl')
    for k, xa, xe in ((-1, xv + dk + .1, -23.3), (1, -23.3, xv + dk + .1)): B.f([(xa, ym + k * 3.5, 0), (xe, ym + k * 3.5, 0), (xe, ym + k * 3.5, 9.2), (xa, ym + k * 3.5, 9.2)], D)          # geschlossene Schale hinter Gewölbe und Laibung
    B.f([(-23.62, ym - 3.5, 0), (-23.62, ym + 3.5, 0), (-23.62, ym + 3.5, 9.2), (-23.62, ym - 3.5, 9.2)], D)
    zr = 16.; B.giebel((xv + .56, y0 + .02), (xv + .56, y1 - .02), 9., 9.6, zr, D); [B.f([(xv + .56, ym + k * (b - .02), 9.6), (xt + .3, ym + k * (b - .02), 9.6), (xt + .3, ym, zr), (xv + .56, ym, zr)], S) for k in (-1, 1)]; B.leiste([(xv + .6, ym, zr), (xt, ym, zr)], .3, .12, 'blei')
    xb = -25.3; T = spitz(w + .8, h + .3, 12, z0); T = [(x, max(0., z)) for x, z in T]
    for p, q in zip(T, T[1:]): B.f([(xv + dk - .05, ym + p[0], p[1]), (xv + dk - .05, ym + q[0], q[1]), (xb, ym + q[0], q[1]), (xb, ym + p[0], p[1])], D)
    for x in (xv + dk + .35, xv + 2.6, xb - .35): strang(B, [(x, ym + a, z) for a, z in T], n, -.14, .14, -.3, .06, D)          # Gurtbögen und Rippen
    B.kasten(xv - .55, ym - 2.63, 0, xb - xv + 1., 5.26, z0, 'pave'); B.kasten(xv + dk - .1, ym - 3.1, 0, xb - xv - dk + 1.6, 6.2, z0 - .015, 'pave'); B.kasten(xv - .95, ym - 2.63, 0, 1., 5.26, z0 / 2, M_)
    for y, s, a, b_ in ((y1, 1, xv, xt), (y0, -1, xt, xv)): [sims(B, [(a, y), (b_, y)], z, g_, .24, .42, False) for z, g_ in ((.7, D), (5.2, 'blei'), (8.6, D))]
    mb = (xb, ym); ebene(B, mb, n, 0, z0, sg.Polygon(spitz(w + .9, h + .4, 12)).difference(sg.Polygon(spitz(5.5, 8., 8))), D); w1, h1, e1 = portal(B, mb, n, z0, 5.5, 8., 6, .2, .34, .2, 0., [D, 'bkd', D], .15); tuerblatt(B, mb, n, z0, w1, h1, 3.05, e1, 'wn'); N = (*n, 0)
    n_ = np.array(n); G = sg.Polygon(spitz(w1, h1, 8)).intersection(sg.box(-9, 3.2, 9, 20))          # Rautengitter im Bogenfeld
    for k in (-1, 1):
        for c in np.arange(-6, 9, .62):
            g = G.intersection(sg.LineString([(-4, c + k * -4 * 1.3 + 3), (4, c + k * 4 * 1.3 + 3)]))
            if g.geom_type == 'LineString' and g.length > .2: B.leiste([(xb - e1 - .02, ym + x, z0 + z) for x, z in g.coords], .05, .04, 'dark', N)
    for k in (-1, 1):
        for x, y, n2 in ((xb - .75, ym + k * 2.3, (-.75, -k * .66)), (xb - 1.95, ym + k * 2.5, (-.6, -k * .8))): B.kasten(x - .3, y - .3 if k < 0 else y - .3, 0, .6, .6, 1.15, D, H); B.dreh(x, y, [(1.1, .16), (1.75, .14), (1.95, .3), (2.15, .3)], M_, 8); plastik(B, 'figur', x, y, 2.13, 1.9, n2, M_); nadel(B, x + .1, y + k * .1, 4.25, 4.75, .62, .9, n2, M_, False); B.kasten(x - .1, y if k > 0 else y - .5, 1., .22, .5, 3.4, D, H)
    for y, k in ((y0, -1), (y1, 1)):           # Eckpfeiler mit Fialen
        q = (xv + .25, y - k * .15); O = B.ecke(*q, 1.18)[::-1]; B.zug(O, 0, 8.6, D); B.prisma(B.ecke(*q, 1.42), 0, 5.1, D, D); sims(B, B.ecke(*q, 1.42)[::-1], .55, D, .16, .4); B.dreh(*q, [(5., 1.3), (5., 1.52), (5.15, 1.52), (5.55, 1.15)], 'blei', 8); B.dreh(*q, [(8.45, 1.), (8.45, 1.3), (8.6, 1.3), (8.95, .8)], H, 8); B.prisma(B.ecke(*q, 1.1), 8.5, 8.8, H)
        nadel(B, q[0] - .62, q[1] + k * .2, 8.5, 11.4, .5, 1.9, n, D, False); nadel(B, q[0] + .1, q[1] + k * .68, 8.5, 11.4, .5, 1.9, n, D, False); nadel(B, q[0] + .15, q[1] - k * .1, 8.5, 13.6, .85, 3.2, n)
def _bog(w, h):
    import modell; return modell._bo(w, h, 'g')
_bau = bau
def bau(B):          # unbeleuchtete Fenster als dunkles Glas: das Fenstermaterial spiegelt im Betrachter sonst hellen Himmel, auf den Abendfotos sind sie fast schwarz
    _bau(B); N = B.net; w, g = N.mats.get('wn'), N.mat('glh'); N.m = [g if m == w and l == 0. else m for m, l in zip(N.m, N.lit)]
