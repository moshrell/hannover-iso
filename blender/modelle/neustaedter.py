# Neustädter Hof- und Stadtkirche St. Johannis: Maße aus Luftbild 10 cm und Höhenmodell (LGLN), Gliederung nach Fotos (Wikimedia Commons)
from modell import *
from modell import _bo
KIRCHE = 2; BLICK = -1.6       # von Südwesten: Turm vorn, Längsseite mit Portal dahinter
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
KUP = 'kbr'            # Turmhelm: seit der Sanierung dunkelbraunes Kupfer (ältere Fotos zeigen noch Grün)
ROEM = ('XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI')
def zifferblatt(B, p, n, r):       # vergoldete römische Ziffern und Zeiger unmittelbar auf dem Kupfer
    n = np.array(n, float); w = np.array([0, 0, 1.]); u = np.cross(n, w); p = np.array(p, float); K = lambda x, y, h: tuple(p + n * h + u * x + w * y); k = 32
    B.f([K(r * 1.1 * math.cos(2 * pi * i / k), r * 1.1 * math.sin(2 * pi * i / k), .0) for i in range(k)], KUP)
    for q0, q1 in ((1.0, 1.045), (.6, .63)):
        for i in range(k): a, b = 2 * pi * i / k, 2 * pi * (i + 1) / k; B.f([K(q * r * math.cos(t), q * r * math.sin(t), .05) for q, t in ((q0, a), (q0, b), (q1, b), (q1, a))], 'gold')
    for i, z in enumerate(ROEM):
        a = i * pi / 6; b = {'I': .075, 'V': .15, 'X': .15}; L = sum(b[c] for c in z); x = -L / 2; pt = lambda x_, y_: K(r * (math.sin(a) * y_ + math.cos(a) * x_), r * (math.cos(a) * y_ - math.sin(a) * x_), .055)
        def strich(x0, x1, d): B.f([pt(x0 - d, .67), pt(x0 + d, .67), pt(x1 + d, .955), pt(x1 - d, .955)], 'gold')
        for c in z:
            m = x + b[c] / 2; e = b[c] / 2 - .02; x += b[c]
            if c == 'I': strich(m, m, .02)
            elif c == 'V': strich(m, m - e, .024); strich(m, m + e, .014)
            else: strich(m - e, m + e, .024); strich(m + e, m - e, .014)
    c = B.T(p + n * .13); B.uhren += [(q, c, B.V(u * r * l), B.V(w * r * l), 1) for q, l in (('h', .55), ('m', .86))]
W = 'ws'; YM = 15.3; ZE = 12.                                   # Mittelachse, Traufhöhe (rundum gleich)
SAAL = [(0, 24.2), (6.2, 15.75), (8.5, 13.4), (11., ZE)]       # Dachquerschnitte aus dem Höhenmodell: (Abstand vom First, Höhe), unten geschweift
CHOR = [(0, 24.2), (1.5, 22.), (3.5, 18.5), (5.2, 15.2), (6.1, 13.85), (7., 12.9), (8., ZE)]
QUER = [(0, 17.), (1.3, 15.7), (2.6, 14.1), (3.8, 13.), (5.2, ZE)]
def bau(B):
    q = lambda x, y: (x - 29.55, y - 15.6); e = lambda x, y, z: (*q(x, y), z)
    xa, xb, xc = 16.6, 51.6, 58.7; y0, y1 = 4.9, 25.7; c0, c1 = YM - 7.4, YM + 7.4; ax = 5.72
    fuss = [ges(.5), ges(4.2)]
    def box(x0, x1, ya, yb, za, zb, m, oben=None, unten=None): B.kasten(*q(x0, ya), za, x1 - x0, yb - ya, zb - za, m, oben, unten)
    def pfeiler(x, y, n, b=1.25, t=.8, zo=11.35, platte=0):          # Strebepfeiler: geputzter Schaft, zwei umlaufende Bänder, schräge Kupferkappe; platte = Grabplatte davor
        s = -1 if n[0] + n[1] < 0 else 1; al = n[0] == 0; za = zo - .95
        def K(u0, u1, t1, z0, z1, m): (box(x + u0, x + u1, *sorted((y - s * .3, y + s * t1)), z0, z1, m, None, m) if al else box(*sorted((x - s * .3, x + s * t1)), y + u0, y + u1, z0, z1, m, None, m))
        K(-b / 2, b / 2, t, 0, za, 'oc'); [K(-b / 2 - .06, b / 2 + .06, t + .07, z - .08, z + .08, 'dh') for z in (4.2, 7.7)]; K(-b / 2 - .05, b / 2 + .05, t + .06, 0, .42, 'sg')
        P = lambda u, t_, z: e(x + u, y + s * t_, z) if al else e(x + s * t_, y + u, z)
        k = b / 2 + .07; v = t + .1; B.f([P(-k, v, za), P(k, v, za), P(k, -.1, zo), P(-k, -.1, zo)], 'cu'); B.f([P(-k, v, za), P(k, v, za), P(k, v, za - .1), P(-k, v, za - .1)], 'cu'); B.f([P(-k, v, za - .1), P(k, v, za - .1), P(k, -.1, za - .1), P(-k, -.1, za - .1)], 'cu')
        for u in (-k, k): B.f([P(u, v, za - .1), P(u, v, za), P(u, -.1, zo), P(u, -.1, za - .1)], 'cu')
        if platte:
            o, h_ = ('b', 2.75) if platte == 2 else ('r', 2.6); a, b_ = P(-.46, t + .13, 0), P(.46, t + .13, 0); B.f([P(-.46, t + .02, .3), P(.46, t + .02, .3), P(.46, t + .13, .3), P(-.46, t + .13, .3)], 'st')
            Q = [(u, z + .3) for u, z in _bo(.92, h_, o)]; B.f([P(u, t + .13, z) for u, z in Q], 'st'); [B.f([P(u, t + .13, z), P(u2, t + .13, z2), P(u2, t - .02, z2), P(u, t - .02, z)], 'st') for (u, z), (u2, z2) in zip(Q, Q[1:] + Q[:1])]
            for r, h2 in ((.3, .04), (.2, .08), (.09, .12)): B.f([P(r * math.cos(w), t + .13 + h2, 2.3 + r * 1.15 * math.sin(w)) for w in np.linspace(0, 2 * pi, 13)[:-1]], 'st'); [B.f([P(r * math.cos(w), t + .13 + h2, 2.3 + r * 1.15 * math.sin(w)), P(r * math.cos(w2), t + .13 + h2, 2.3 + r * 1.15 * math.sin(w2)), P(r * math.cos(w2), t + .1, 2.3 + r * 1.15 * math.sin(w2)), P(r * math.cos(w), t + .1, 2.3 + r * 1.15 * math.sin(w))], 'st') for w, w2 in zip(np.linspace(0, 2 * pi, 13), np.linspace(0, 2 * pi, 13)[1:])]
            for i in range(3): B.leiste([P(-.32, t + .13, 1.65 - .28 * i), P(.32, t + .13, 1.65 - .28 * i)], .06, .03, 'st', (n[0], n[1], 0))
    def traufe(p, r, n, zo=11.97):          # Hauptgesims mit Konsolen und Dachrinne; p → r Wandflucht in Aufmaßkoordinaten
        al = n[0] == 0; s = n[1] if al else n[0]; u0, u1 = sorted((p[0], r[0]) if al else (p[1], r[1])); w0 = p[1] if al else p[0]
        K = lambda a, b, t0, t1, z0, z1, m: box(a, b, *sorted((w0 + s * t0, w0 + s * t1)), z0, z1, m, None, m) if al else box(*sorted((w0 + s * t0, w0 + s * t1)), a, b, z0, z1, m, None, m)
        K(u0, u1, -.15, .16, 11.3, 11.46, 'sg'); K(u0, u1, -.15, .44, 11.68, zo, 'st'); m = max(1, round((u1 - u0) / .78)); [K(u0 + (u1 - u0) * (i + .5) / m - .09, u0 + (u1 - u0) * (i + .5) / m + .09, -.05, .36, 11.46, 11.7, 'st') for i in range(m)]
    def rinne(a, b):          # Dachrinne, an beiden Enden geschlossen
        B.stab(a, b, .085, 'kb', 8); k = 0 if abs(a[0] - b[0]) > abs(a[1] - b[1]) else 1
        for p in (a, b): B.f([(p[0], p[1] + .086 * math.cos(w), p[2] + .086 * math.sin(w)) if k == 0 else (p[0] + .086 * math.cos(w), p[1], p[2] + .086 * math.sin(w)) for w in np.arange(8) * pi / 4], 'kb')
    # ---- Saal ----
    ba = [xa + ax * (i + .5) for i in range(6)]; H = ZE + .15; tw, th = 2., 3.3
    def lang(sued):
        U = lambda x: (x - xa) if sued else (xb - x); L = xb - xa; t = list(fuss); T = []
        for i, x in enumerate(ba):
            t.append(fen(U(x), 5.5, 1.9, 4.9, 'b', 4, 9, W, ''))
            if i == 2 and sued: T.append((U(x), tw, th, 'b'))
            else: t += [fen(U(x) + s * .5, 2.1, .8, 1.5, 's', 2, 3, W, 'dim' if (i + sued) % 3 else 'off') for s in (-1, 1)]
        return t, umriss(L, H, T)
    for su, p, r, y, n in ((1, (xa, y1), (xb, y1), y1, (0, 1)), (0, (xb, y0), (xa, y0), y0, (0, -1))):
        t, F = lang(su); B.wand(q(*p), q(*r), 0, H, 'sg', t, F)
        for i in range(1, 7): pfeiler(xa + ax * i - (.05 if i == 6 else 0), y, n, platte=1 + i % 2)
        traufe((xa - .3, y), (xb + .3, y), n)
        for i in ((0, 1, 3, 4) if su else (1, 2, 4)):          # Grabplatten zwischen den Fenstern an der Wand
            x = ba[i] + (1.62 if i % 2 else -1.62); s = n[1]; box(x - .5, x + .5, *sorted((y - s * .05, y + s * .14)), .25, 2.5, 'st'); box(x - .32, x + .32, *sorted((y, y + s * .19)), 1.45, 2.2, 'st')
    # Südportal: Bogenöffnung mit Tiefe, Säulen auf Sockeln, verkröpftes Gebälk, Wappen und Vasen
    px, py = ba[2], y1; A, C = q(px - 3, py), q(px + 3, py); hA, hC = laibung(B, A, C, 3., [(tw, th, .22), (tw - .24, th - .12, .55)], 'st'); w_ = tw - .24; zk = 2.3
    blatt(B, hA, hC, 3., w_, th - .12, W, [fuellungen(w_ / 2 + .06 + s * w_ / 4, .12, w_ / 2 - .04, 2.1, 2, 4, W, .1) for s in (-1, 1)] + [fen(w_ / 2 + .06, zk + .02, w_ - .14, .83, 'b', 1, 1, W, 'hi')] + [lin([(w_ / 2 + .06, .05), (w_ / 2 + .06, 2.25)]), lin([(.05, 2.25), (w_ + .07, 2.25)]), auf(w_ / 2 - .1, 1.05, .05, .22, 'gold')])
    n_ = np.array([0, 1.]); D = np.array(q(px, py)); PT = lambda u, t, z: (D[0] + u, D[1] + t, z)
    for i in range(-3, 4):       # Rautengitter im Oberlicht
        for s in (-1, 1):
            u0 = i * .27; L_ = sg.LineString([(u0 - s * .9, zk - .2), (u0 + s * .9, zk + 1.)]).intersection(sg.Polygon([(x, z) for x, z in _bo(w_ - .12, th - .17, 'b')]).intersection(sg.box(-2, zk, 2, 9)))
            if not L_.is_empty and L_.length > .15: g = list(L_.coords); B.leiste([PT(g[0][0], -.62, g[0][1]), PT(g[-1][0], -.62, g[-1][1])], .035, .03, W, (0, 1, 0))
    O, I = _bo(tw + .62, th + .31, 'b'), _bo(tw, th, 'b')       # Archivolte
    B.platte(PT(0, .1, 0), (1, 0, 0), (0, 0, 1), sg.Polygon(O).difference(sg.Polygon(I)), 'st', n=(0, 1, 0)); B.platte(PT(0, .16, 0), (1, 0, 0), (0, 0, 1), sg.Polygon(_bo(tw + .62, th + .31, 'b')).difference(sg.Polygon(_bo(tw + .36, th + .18, 'b'))), 'st', n=(0, 1, 0))
    for o_, t0, t1 in ((O, -.02, .16), (I, -.06, .1), (_bo(tw + .36, th + .18, 'b'), .1, .16)): k_ = o_[1:] + o_[:1]; [B.f([PT(p[0], t0, p[1]), PT(r[0], t0, r[1]), PT(r[0], t1, r[1]), PT(p[0], t1, p[1])], 'st') for p, r in zip(k_, k_[1:])]
    for s in (-1, 1): K_ = lambda u, t, z, w, h, m='st': B.kasten(D[0] + u - w / 2, D[1] - .1, z, w, t + .1, h, m, None, m); K_(s * (tw / 2 + .155), .24, 2.16, .42, .16); c = s * 1.6; K_(c, .62, 0, .56, .14); K_(c, .56, .14, .48, .62); K_(c, .62, .76, .56, .12); B.saeule(D[0] + c, D[1] + .3, .88, 3.5, .155, 'st'); K_(c, .54, 3.5, .5, .5); K_(c, .64, 3.62, .6, .06); K_(c, .74, 4., .72, .22); B.dreh(D[0] + c, D[1] + .38, [(4.2, .17), (4.32, .15), (4.38, .07), (4.5, .19), (4.7, .23), (4.82, .13), (4.9, .15), (5.05, .07), (5.15, .02)], 'st', 8); K_(s * 2.35, .1, 2.35, .16, .34, 'iron'); K_(s * 2.35, .3, 2.7, .3, .07, 'iron'); B.dreh(D[0] + s * 2.35, D[1] + .2, [(2.4, .06), (2.45, .1), (2.7, .13)], 'lampe', 6)
    K_ = lambda u, t, z, w, h, m='st': B.kasten(D[0] + u - w / 2, D[1] - .1, z, w, t + .1, h, m, None, m); K_(0, .24, 3.66, 3.1, .34); K_(0, .44, 4., 3.4, .2); K_(0, .3, 3.2, .34, .5); K_(0, .36, 3.3, .22, .3)
    for r_, h_, dz in ((.62, .16, 0), (.42, .24, .02), (.22, .32, .1)): pp = [(r_ * 1.05 * math.cos(w), 4.82 + dz + r_ * .95 * math.sin(w)) for w in np.linspace(0, 2 * pi, 17)[:-1]]; B.f([PT(u, h_, z) for u, z in pp], 'st'); [B.f([PT(p[0], h_, p[1]), PT(r[0], h_, r[1]), PT(r[0], -.05, r[1]), PT(p[0], -.05, p[1])], 'st') for p, r in zip(pp, pp[1:] + pp[:1])]
    for s in (-1, 1): P_ = [(s * (.62 + .30 * math.cos(w) * (1 - w / 9)), 4.62 + .34 * math.sin(w) * (1 - w / 9)) for w in np.linspace(-1.5, 4.4, 12)]; B.leiste([PT(u, .0, z) for u, z in P_], .13, .2, 'st', (0, 1, 0)); B.leiste([PT(s * .2, 0, 5.38), PT(s * .55, 0, 5.3), PT(s * .8, 0, 5.05), PT(s * .72, 0, 4.9)], .12, .18, 'st', (0, 1, 0))
    B.kasten(D[0] - 1.35, D[1] - .5, 0, 2.7, 1.5, .1, 'st')
    # ---- Dächer: geschlossene Schalen mit geschweiftem Fuß ----
    X = lambda t, d, z: e(t, YM + d, z); Y = lambda t, d, z: e(12.25 + d, t, z)
    schale(B, quer(SAAL), X, 8.35, xb + .22, 'tl', rand='sg', unten='st'); schale(B, quer(CHOR), X, xb - 1.5, xc + .22, 'tl', rand='sg', unten='st')
    B.leiste([X(9.5, 0, 24.2), X(xc + .2, 0, 24.2)], .24, .1, 'tl'); B.f([X(8.35, d, z - .1) for d, z in quer(SAAL)], 'sg')
    for s in (-1, 1): rinne(X(17.3, s * 11.06, ZE - .1), X(xb + .25, s * 11.06, ZE - .1)); rinne(X(xb + .1, s * 8.06, ZE - .1), X(xc + .25, s * 8.06, ZE - .1))
    for i in (1, 4): x = xa + ax * i + .68; [B.stab(X(x, s * 10.52, .2), X(x, s * 10.52, 11.4), .06, 'kb', 6) or B.stab(X(x, s * 10.52, 11.4), X(x, s * 11.02, 11.85), .06, 'kb', 6) for s in (-1, 1)]
    for s in (-1, 1):
        for t, xs in ((2.6, (29, 38.6)), (5., (24.2, 33.8, 43.3)), (7.6, (19.4, 29, 38.6, 48.2))):
            for x in xs: B.gaube(X(x, s * t, hoehe(SAAL, t) - .12), (0, s), 1.05, .85, 1.7, 'ws', 'blei', [fen(.5, hoehe(SAAL, t) + .08, .56, .56, 'r', 2, 1, W, 'off')])
    # ---- Chor: gleicher First, schmaler, Ostgiebel mit geschweiftem Umriss ----
    So = lambda pr, L, ab: [(d + L / 2, z - .1) for d, z in quer([(0, pr[0][1])] + [p for p in pr[1:] if p[0] < L / 2 - .02] + [(L / 2, hoehe(pr, L / 2))])]
    LS = y1 - y0; B.wand(q(xb, y1), q(xb, y0), 0, 24.2, 'oc', [ges(.5), ges(4.2)], umriss(LS, 24.2, (), So(SAAL, LS, 0)))
    LC = c1 - c0; r3 = [(2.35, 1.6), (5.85, 1.6), (8.95, 1.6)]
    def ost():
        t = [ges(.5), ges(4.2), ges(7.7)]
        for u in (LC / 2 - 4.5, LC / 2, LC / 2 + 4.5):
            t += [fen(u + s * .42, z, .72, h, 'r', 2, 3, W) for z, h in r3 for s in (-1, 1)]
            for z in (4.62, 8.12): t += feld(u, z - .02, 1.5, .52, 'sg') + auf(u, z + .02, .44, .44, 'st', 'o') + auf(u, z + .12, .2, .24, 'st', 'o') + [x for s in (-1, 1) for x in lin([(u + s * .28, z + .1), (u + s * .5, z + .34), (u + s * .66, z + .14)])]
        t += [ges(12.35), *[fen(LC / 2 + s * 2.9, 13.2, 1.15, 1.35, 'r', 2, 3, W) for s in (-1, 0, 1)], *[fen(LC / 2 + s * 1.5, 16.3, 1.15, 1.35, 'r', 2, 3, W) for s in (-1, 1)], fen(LC / 2, 19.6, 1., 1.25, 'r', 2, 3, W)]; return t
    B.wand(q(xc, c1), q(xc, c0), 0, 24.2, 'sg', ost(), umriss(LC, 24.2, (), So(CHOR, LC, 0)))
    for y in (c0 + .62, YM - 2.25, YM + 2.25, c1 - .62): pfeiler(xc, y, (1, 0), 1.2, .55)
    traufe((xc, c0 - .3), (xc, c1 + .3), (1, 0), 11.9); B.f([e(xc - .1, c0 - .55, 12.3), e(xc - .1, c1 + .55, 12.3), e(xc + .62, c1 + .55, 11.95), e(xc + .62, c0 - .55, 11.95)], 'tl'); B.f([e(xc - .1, c0 - .55, 11.84), e(xc - .1, c1 + .55, 11.84), e(xc + .62, c1 + .55, 11.84), e(xc + .62, c0 - .55, 11.84)], 'st'); B.f([e(xc + .62, c0 - .55, 11.95), e(xc + .62, c1 + .55, 11.95), e(xc + .62, c1 + .55, 11.84), e(xc + .62, c0 - .55, 11.84)], 'kb'); [B.f([e(xc - .1, y, 12.3), e(xc + .62, y, 11.95), e(xc + .62, y, 11.84), e(xc - .1, y, 11.84)], 'tl') for y in (c0 - .55, c1 + .55)]
    for s in (-1, 1): box(xc - .35, xc + .22, *sorted((YM + s * 7.1, YM + s * 7.96)), 11.82, 12.03, 'tl', None, 'st')
    for s in (-1, 1):
        y = YM + 7.4 * s; a, b = (q(xb, y), q(xc, y)) if s > 0 else (q(xc, y), q(xb, y)); L = xc - xb; U = 3.4 if s > 0 else L - 3.4
        B.wand(a, b, 0, H, 'sg', [ges(.5), ges(4.2), ges(7.7)] + [fen(U + k * .45, z, .78, h, 'r', 2, 3, W) for z, h in r3[1:] for k in (-1, 1)] + ring(U, .45, 1.15, 2.35, .16, 'st', 'r'), umriss(L, H, [(U, 1.15, 2.8, 'r')])); p, r = laibung(B, a, b, U, [(1.15, 2.8, .3)], 'st', 'r'); blatt(B, p, r, U, 1.15, 2.8, W, [fuellungen(.635, .5, 1.05, 2.2, 2, 3, W, .1), auf(.2, 1.4, .05, .2, 'gold')], 'r')
        for i in range(3): box(xb + 3.4 - .9, xb + 3.4 + .9, *sorted((y - s * .5, y + s * (.95 - i * .3))), 0 if i == 0 else i * .15, .15 * (i + 1), 'st')
        pfeiler(xc - .62, y, (0, s), 1.2, .7, platte=2); pfeiler(xb + .5, y, (0, s), 1.1, .7); traufe((xb, y), (xc + .3, y), (0, s))
    # Dachreiter mit Kupferhaube
    x, y = q(57.3, YM); zf = 24.2; B.dreh(x, y, [(zf - 1.6, .95), (zf - .1, .92), (zf + .9, .78), (zf + 1., .95), (zf + 1.15, .95), (zf + 1.2, .8)], 'cu', 8)
    O_ = B.ecke(x, y, .68)[::-1]
    for i in range(8): p, r = O_[i], O_[(i + 1) % 8]; L = math.dist(p, r); B.loch(p, r, zf + 1.15, [(0, 0), (L, 0), (L, 1.75), (0, 1.75)], [[(L / 2 + u, z) for u, z in _bo(L * .62, 1.5, 'b')]], .12, 'cu')
    B.dreh(x, y, [(zf + 2.86, .0), (zf + 2.86, .8), (zf + 2.95, 1.), (zf + 3.1, 1.02), (zf + 3.2, .86), (zf + 3.6, .82), (zf + 3.95, .6), (zf + 4.2, .3), (zf + 4.5, .12), (zf + 4.9, .07)], 'cu', 8); B.dreh(x, y, [(zf + 4.85, .03), (zf + 4.95, .15), (zf + 5.08, .19), (zf + 5.22, .14), (zf + 5.32, .02)], 'cu')
    # ---- Westbau: Querriegel mit Giebeln ----
    a, b, ys, yn = 7.9, 16.6, 31.3, -.1; L = b - a
    seite = [ges(.5), ges(4.2), ges(7.7)]; F3 = lambda u: [fen(u + s * .42, z, .74, h, 'r', 2, 3, W) for z, h in r3 for s in (-1, 1)]
    for p, r, y, s in ((q(a, ys), q(b, ys), ys, 1), (q(b, yn), q(a, yn), yn, -1)):
        B.wand(p, r, 0, 17., 'sg', seite + F3(L / 2) + [{'c': 'oc', 's': [{'p': [(u, z - .03) for u, z in So(QUER, L, 0) if z > 12.75] + [(L - .5, 12.5), (.5, 12.5)]}]}] + [fen(L / 2 + k * .4, 13.05, .7, 1.45, 'r', 2, 3, W) for k in (-1, 1)], umriss(L, 17., (), So(QUER, L, 0)))
        traufe((a - .3, y), (b + .3, y), (0, s), 11.9); G = lambda x, t, z: e(x, y + s * t, z); F = [G(7.05, .62, ZE), G(17.45, .62, ZE), G(16.75, -.02, 12.72), G(7.75, -.02, 12.72)]; U_ = [G(7.05, .62, ZE - .16), G(17.45, .62, ZE - .16), G(17.45, -.1, ZE - .16), G(7.05, -.1, ZE - .16)]
        B.f(F, 'tl'); B.f(U_, 'st'); B.f([F[0], F[1], U_[1], U_[0]], 'st'); B.f([F[0], F[3], G(7.05, -.1, ZE), U_[3], U_[0]][:3], 'tl'); B.f([F[1], F[2], G(17.45, -.1, ZE)], 'tl'); [B.f([G(x, .62, ZE), G(x, -.3, ZE), G(x, -.3, ZE - .16), G(x, .62, ZE - .16)], 'st') for x in (7.05, 17.45)]; rinne(G(7., .66, ZE - .1), G(17.5, .66, ZE - .1))
        for x in (a + .56, b - .56): pfeiler(x, y, (0, s), 1.24, .35)
    B.wand(q(b, ys), q(b, y1 - .3), 0, H, 'sg', seite); B.wand(q(b, y0 + .3), q(b, yn), 0, H, 'sg', seite)
    def zier(u): return [x for z in (4.62, 8.12, 10.76) for x in feld(u, z, 1.62, .46, 'dh', 'dh') + auf(u, z + .06, .34, .34, 'dh', 'o') + [y_ for k in (-1, 1) for y_ in auf(u + k * .34, z + .1, .2, .2, 'dh', 'o') + lin([(u + k * .5, z + .08), (u + k * .72, z + .22), (u + k * .56, z + .38)])]]
    UT = 2.75; wa, wb = q(a, yn), q(a, 10.8); B.wand(wa, wb, 0, H, 'sg', [ges(.5, 0, UT - 1.05), ges(.5, UT + 1.05), ges(4.2), ges(7.7)] + zier(8.3) + F3(8.3) + ring(UT, 0, 1.7, 2.65, .24, 'st', 's'), umriss(10.8 - yn, H, [(UT, 1.7, 2.65, 's')]))
    p, r = laibung(B, wa, wb, UT, [(1.7, 2.65, .38)], 'st', 's'); blatt(B, p, r, UT, 1.7, 2.65, W, [lin([(.91, .05), (.91, 2.6)])] + [lin([(.91 + k * .17 * j, .1), (.91 + k * .17 * j, 2.3)]) for k in (-1, 1) for j in (1, 2, 3, 4)] + [auf(1.05, 1.05, .05, .2, 'iron')], 's'); box(a - .5, a + .3, yn + UT - 1.1, yn + UT + 1.1, 0, .12, 'st')
    x_, y_ = q(a - .22, yn + UT - 1.3); B.kasten(x_ - .05, y_ - .04, 2.62, .3, .08, .06, 'iron'); B.dreh(x_, y_, [(2.32, .05), (2.36, .09), (2.55, .11), (2.62, .05)], 'lampe', 6)
    B.stab(e(a - .12, 4.12, .2), e(a - .12, 4.12, 11.75), .06, 'kb', 6)
    B.wand(q(a, 20.2), q(a, ys), 0, H, 'sg', seite + zier(2.6) + F3(2.6))
    for x, n, Y_ in ((a, -1, (ys - .56, yn + .56, 25.7, 4.9)), (b, 1, (ys - .56, yn + .56))):
        for y in Y_: pfeiler(x, y, (n, 0), 1.24, .35, platte=int(n < 0 and y == yn + .56))
    traufe((a, 20.), (a, ys + .3), (-1, 0), 12.12); traufe((a, yn - .3), (a, 10.9), (-1, 0), 12.12); traufe((b, y1), (b, ys + .3), (1, 0), 12.12); traufe((b, yn - .3), (b, y0), (1, 0), 12.12)
    for ya, yb in ((20.3, ys + .16), (yn - .16, 10.3)): schale(B, quer(QUER), Y, ya, yb, 'tl', rand='dh', unten='st')
    B.leiste([Y(ys + .18, 0, 17.), Y(21, 0, 17.)], .24, .1, 'tl'); B.leiste([Y(yn - .18, 0, 17.), Y(9.6, 0, 17.)], .24, .1, 'tl')
    for ya, yb in ((20.3, ys + .3), (yn - .3, 10.3)): rinne(e(6.99, ya, ZE - .1), e(6.99, yb, ZE - .1))
    rinne(e(17.51, 26.3, ZE - .1), e(17.51, ys + .3, ZE - .1)); rinne(e(17.51, yn - .3, ZE - .1), e(17.51, 4.3, ZE - .1))
    for s in (-1, 1):          # Volutengiebel zwischen Turm und Querriegel
        V = [(4.6, 11.8), (4.6, 18.1), (5.3, 18.1), (5.4, 17.5), (5.75, 16.9), (6.3, 16.55), (7.05, 16.5), (7.1, 16.1), (7.5, 16.), (8., 15.6), (8.3, 15.), (8.35, 14.4), (8.15, 13.9), (8.3, 13.4), (9.4, 13.1), (9.4, 11.8)]
        PV = lambda d, x, z: e(x, YM + s * d, z); [B.f([PV(d, x_, z) for d, z in V], 'dq') for x_ in (7.72, 8.5)]; [B.f([PV(p[0], 7.66, p[1]), PV(r[0], 7.66, r[1]), PV(r[0], 8.56, r[1]), PV(p[0], 8.56, p[1])], 'cu' if 4 < i < 14 else 'dh') for i, (p, r) in enumerate(zip(V[1:], V[2:]))]
        B.leiste([PV(d, 7.72, z) for d, z in ((7.95, 14.0), (8.12, 14.5), (7.95, 15.1), (7.45, 15.35), (7.05, 15.), (7.1, 14.5), (7.45, 14.4), (7.6, 14.7))], .16, .1, 'dh', (-1, 0, 0))
        for d, z, h in ((5., 18.1, 1.5), (6.72, 16.5, 1.)): yy = YM + s * d; box(7.8, 8.4, yy - .26, yy + .26, z - .05, z + .25, 'dh'); B.dreh(*q(8.1, yy), [(z + .2, .1), (z + h * .3, .09), (z + h * .42, .24), (z + h * .6, .29), (z + h * .78, .22), (z + h * .88, .05), (z + h, .02)], 'dh')
    turm(B, q)
def turm(B, q):
    tx, ty = q(4.95, YM); h = 4.95; D = 'dq'; E = [(tx - h, ty + h), (tx + h, ty + h), (tx + h, ty - h), (tx - h, ty - h)]; zs = 28.4; L = 2 * h; m = L / 2
    def masswerk(z, w, hh, lit='off'):          # zweibahniges Fenster mit weißem Sprossenwerk, steinernem Pfosten und Fächer im Bogen
        t = ring(m, z, w, hh, .3, 'dh') + auf(m, z - .22, w + .9, .22, 'dh') + fen(m, z, w, hh, 'b', 1, 1, 'dh', lit); zk = hh - w / 2 - .1; S = []
        for s in (-1, 1):
            for u in (.17, .33): S.append({'z': False, 'p': [(m + s * w * u, z), (m + s * w * u, z + zk)]})
        k = round(zk / .5); S += [{'z': False, 'p': [(m - w / 2, z + zk * i / k), (m + w / 2, z + zk * i / k)]} for i in range(1, k)]; t.append({'c': f'mul r:{W}', 's': S, 'b': .055})
        G = [{'z': False, 'p': [(m, z), (m, z + zk + .1)]}, {'z': False, 'p': [(m - w / 2, z + zk), (m + w / 2, z + zk)]}] + [{'z': False, 'p': [(m, z + zk), (m + w * .48 * math.cos(a), z + zk + w * .5 * math.sin(a))]} for a in np.linspace(0, pi, 7)[1:-1]] + [{'z': False, 'p': [(m + s * w / 4 + w / 4 * math.cos(a), z + zk - .1 + w / 4 * math.sin(a)) for a in np.linspace(0, pi, 7)]} for s in (-1, 1)]
        t.append({'c': 'mul r:dh', 's': G, 'b': .13}); return t
    spiegel = lambda z0, z1, w: lin([(m - w / 2, z0), (m - w / 2, z1), (m + w / 2, z1), (m + w / 2, z0)]) + lin([(m - w / 2 + .2, z0), (m - w / 2 + .2, z1 - .2), (m + w / 2 - .2, z1 - .2), (m + w / 2 - .2, z0)])
    ecken = lambda z0, z1: [t for u in (.62, L - .62) for t in auf(u, z0, 1.16, z1 - z0, D)]
    def seite_(i, L):
        t = [ges(1.), ges(11.7), ges(16.4), ges(17.), ges(27.75)] + ecken(1.3, 11.35) + ecken(17.3, 27.4)
        if i != 1: t += spiegel(5.95 if i == 3 else 3.7, 11.2, 4.6) + masswerk(6.3 if i == 3 else 4.6, 2.5, 4.3 if i == 3 else 5.8) + spiegel(18.4, 27.2, 4.4) + masswerk(19.5, 2.4, 6.9)
        else: t += fen(m, 24.9, 1.5, 1.5, 'o', 2, 2, 'dh', 'off')
        if i == 3: t += ring(m, 13.2, 1.1, 2.1, .22, 'dh') + fen(m, 13.2, 1.1, 2.1, 'b', 2, 3, W, 'off')
        if i in (0, 2): t += feld(m, 1.2, 1.5, 1.9, 'sg', 'dh')
        return t
    for i in range(4): a, b = E[i], E[(i + 1) % 4]; B.wand(a, b, 0, zs, D, seite_(i, L), umriss(L, zs, [(m, 1.9, 3.4, 'b')]) if i == 3 else None)
    # Westportal: Bogentür in tiefer Laibung, Pilaster, Dreiecksgiebel mit Kupferdeckung
    a, b = E[3], E[0]; p, r = laibung(B, a, b, m, [(1.9, 3.4, .25), (1.6, 3.2, .6)], 'st'); blatt(B, p, r, m, 1.6, 3.2, W, [fuellungen(.86 + s * .4, .1, .76, 2.2, 1, 3, W, .1) for s in (-1, 1)] + [fen(.86, 2.42, 1.46, .74, 'b', 4, 1, W, ''), auf(.86, .06, .07, 2.3, W), auf(.75, 1.05, .05, .2, 'gold')])
    x0 = tx - h; K = lambda y, w, z, hh, t, m_='st': B.kasten(x0 - t, ty + y - w / 2, z, t + .1, w, hh, m_, None, m_)
    B.platte((x0 - .12, ty, 0), (0, 1, 0), (0, 0, 1), sg.Polygon(_bo(2.5, 3.7, 'b')).difference(sg.Polygon(_bo(1.9, 3.4, 'b'))), 'st', n=(-1, 0, 0))
    for o in (_bo(2.5, 3.7, 'b'), _bo(1.9, 3.4, 'b')): k = o[1:] + o[:1]; [B.f([(x0 - .12, ty + p_[0], p_[1]), (x0 - .12, ty + r_[0], r_[1]), (x0 + .06, ty + r_[0], r_[1]), (x0 + .06, ty + p_[0], p_[1])], 'st') for p_, r_ in zip(k, k[1:])]
    for s in (-1, 1): K(s * 1.55, .62, 0, .7, .5); K(s * 1.55, .7, .7, .12, .56); K(s * 1.55, .46, .82, 3.1, .34); K(s * 1.55, .6, 3.92, .22, .46); K(s * 1.12, .3, 2.35, .16, .2)
    K(0, 3.8, 4.14, .4, .42); K(0, 4.2, 4.54, .18, .66); K(0, .34, 3.35, .8, .34)
    G = [(-2.1, 4.72), (2.1, 4.72), (0, 5.95)]; B.f([(x0 - .5, ty + u, z) for u, z in G], 'st'); B.leiste([(x0 - .45, ty - 1.85, 4.76), (x0 - .45, ty, 5.82), (x0 - .45, ty + 1.85, 4.76)], .2, .14, 'st', (-1, 0, 0))
    for s in (-1, 1): B.f([(x0 - .74, ty + s * 2.25, 4.72), (x0 + .1, ty + s * 2.25, 4.72), (x0 + .1, ty, 6.08), (x0 - .74, ty, 6.08)], 'cu'); B.f([(x0 - .74, ty + s * 2.25, 4.62), (x0 + .1, ty + s * 2.25, 4.62), (x0 + .1, ty, 5.96), (x0 - .74, ty, 5.96)], 'st'); B.f([(x0 - .74, ty + s * 2.25, 4.62), (x0 - .74, ty + s * 2.25, 4.72), (x0 - .74, ty, 6.08), (x0 - .74, ty, 5.96)], 'cu'); B.f([(x0 - .74, ty + s * 2.25, 4.62), (x0 + .1, ty + s * 2.25, 4.62), (x0 + .1, ty + s * 2.25, 4.72), (x0 - .74, ty + s * 2.25, 4.72)], 'cu')
    B.dreh(x0 - .5, ty, [(5.3, .1), (5.32, .3), (5.36, .02)], 'st', 8); B.kasten(x0 - 1.1, ty - 1.9, 0, 1.6, 3.8, .12, 'st'); B.kasten(x0 - .8, ty - 1.6, .12, 1.3, 3.2, .12, 'st')
    for k in (-1, 1): B.kasten(x0 - .16, ty + k * 2.95 - .42, 1.05, .2, .84, 1.25, 'dark'); B.kasten(x0 - .19, ty + k * 2.95 - .34, 1.13, .1, .68, 1.09, 'gr2'); B.kasten(x0 - .2, ty + k * 2.95 - .26, 1.58, .1, .24, .52, 'bru2'); B.kasten(x0 - .2, ty + k * 2.95 + .04, 1.66, .1, .22, .44, 'oc'); B.kasten(x0 - .2, ty + k * 2.95 - .2, 1.2, .1, .4, .28, 'rz'); B.f([(x0 - .52, ty + k * .95 - .5, 4.86), (x0 - .52, ty + k * .95 + .5, 4.86), (x0 - .52, ty + k * .55, 5.3)], 'st')
    for z in (11.86, 16.56, 17.16): B.kasten(tx - h - .3, ty - h - .3, z, L + .6, L + .6, .05, 'cu', None, 'cu')       # Kupferabdeckung der Gurtgesimse
    # Kranzgesims und vier Dreiecksgiebel
    for t, z0, z1 in ((.28, zs - .3, zs + .02), (.5, zs, zs + .28), (.7, zs + .26, zs + .5)): B.kasten(tx - h - t, ty - h - t, z0, L + 2 * t, L + 2 * t, z1 - z0, 'dh', None, 'dh')
    g = h + .66; C = [(tx - g, ty + g), (tx + g, ty + g), (tx + g, ty - g), (tx - g, ty - g)]; zg, zt = zs + .48, zs + 3.1
    for i in range(4):
        a, b = np.array(C[i]), np.array(C[(i + 1) % 4]); d = (b - a) / math.dist(a, b); n = np.array([-d[1], d[0]]); mm = (a + b) / 2; In = lambda p, t, z: (*(np.array(p) - n * t), z)
        B.f([In(a + d * .3, .35, zg), In(b - d * .3, .35, zg), In(mm, .35, zt - .1)], D); B.f([(*a, zg), (*mm, zt), (*(mm - n * g), zt)], KUP); B.f([(*mm, zt), (*b, zg), (*(mm - n * g), zt)], KUP)
        for p, r in ((a, mm), (mm, b)): z_ = lambda v: zg if v is not mm else zt; P = [[(*(np.array(v) - n * t), z_(v) + dz) for v in (p, r)] for t, dz in ((0, 0), (0, -.34), (.4, -.34))]; B.f([P[0][0], P[0][1], P[1][1], P[1][0]], 'dh'); B.f([P[1][0], P[1][1], P[2][1], P[2][0]], 'dh')
        B.f([In(a + d * .02, .02, zg + .02), In(b - d * .02, .02, zg + .02), In(b, .45, zg + .02), In(a, .45, zg + .02)], 'dh')
    # Achteck mit weißen Schallläden und Blendnischen im Wechsel
    z1, z2 = zs + .6, 40.6; R = 4.35; O = B.ecke(tx, ty, R)[::-1]
    def acht(i, L):
        c = L / 2; t = [ges(z1 + 2.55), ges(z2 - 1.35)] + auf(.27, z1, .54, z2 - z1 - 1.4, D) + auf(L - .27, z1, .54, z2 - z1 - 1.4, D) + ring(c, z1 + 3.5, 1.5, 3.9, .26, 'dh') + auf(c, z1 + 3.3, 2.3, .22, 'dh')
        a0, b0 = np.array(O[i]), np.array(O[(i + 1) % 8]); mi = (a0 + b0) / 2 - [tx, ty]
        if min(abs(mi)) < .3:
            t += auf(c, z1 + 3.5, 1.5, 3.12, W) + [x for s in (-1, 1) for k in range(12) for x in auf(c + s * .36, z1 + 3.6 + .25 * k, .58, .1, 'hs')] + fen(c, z1 + 6.66, 1.42, .72, 'b', 6, 1, W, 'off')
        else: t += auf(c, z1 + 3.5, 1.5, 3.9, D, 'b')
        return t
    B.zug(O, z1, z2, D, acht)
    B.dreh(tx, ty, [(z2 - .75, R - .05), (z2 - .7, R + .12), (z2 - .5, R + .35), (z2 - .2, R + .4), (z2, R + .7), (z2 + .2, R + .7)], 'dh', 8); OB = B.ecke(tx, ty, R + .4); B.balustrade(OB, z2 + .2, 1.15, 'sb')
    for x, y in OB: B.dreh(x, y, [(z2 + 1.45, .05), (z2 + 1.52, .16), (z2 + 1.6, .07), (z2 + 1.72, .17), (z2 + 1.86, .2), (z2 + 2., .15), (z2 + 2.12, .03)], 'sb', 8)
    # Kupferhelm
    k = KUP; r0, r1 = 3.45, 3.15; z3, z4 = z2 + .2, 48.4
    B.dreh(tx, ty, [(z3, r0 + .2), (z3 + .5, r0 + .15), (z3 + .55, r0), (z4 - .5, r1), (z4 - .3, r1 + .35), (z4, r1 + .75), (z4 + .25, r1 + .7)], k, 8)
    for i in range(8): a0 = pi / 8 + i * pi / 4; f = 1 / math.cos(pi / 8); B.leiste([(tx + (r * f - .09) * math.cos(a0), ty + (r * f - .09) * math.sin(a0), z) for z, r in ((z3 + .45, r0 + .01), (z4 - .42, r1))], .26, .2, k, (math.cos(a0), math.sin(a0), 0))
    for i in range(4):
        a0 = i * pi / 2; c, s = round(math.cos(a0)), round(math.sin(a0)); rr = (r0 + r1) / 2 + .09; zifferblatt(B, (tx + (rr + .02) * c, ty + (rr + .02) * s, 45.1), (c, s, 0), 1.22); B.stab((tx + 2.9 * c, ty + 2.9 * s, 45.1), (tx + (rr + .02) * c, ty + (rr + .02) * s, 45.1), 1.335, k, 32)
        if c: B.platte((tx + 3.44 * c, ty, z3 + .6), (0, 1, 0), (0, 0, 1), sg.box(-.42, 0, .42, 1.75), k, n=(c, 0, 0)); [B.leiste([(tx + 3.3 * c, ty - .42, z3 + .6 + z), (tx + 3.3 * c, ty + .42, z3 + .6 + z)], .1, .18, k, (c, 0, 0)) for z in (.05, .9, 1.7)]; [B.f([(tx + 3.44 * c, ty + v, z3 + .5), (tx + 3.2 * c, ty + v, z3 + .5), (tx + 3.2 * c, ty + v, z3 + 2.35), (tx + 3.44 * c, ty + v, z3 + 2.35)], k) for v in (-.42, .42)]; B.f([(tx + 3.44 * c, ty - .42, z3 + 2.35), (tx + 3.44 * c, ty + .42, z3 + 2.35), (tx + 3.2 * c, ty + .42, z3 + 2.35), (tx + 3.2 * c, ty - .42, z3 + 2.35)], k)
    for i in range(8):       # Stehfalze des Kupfers
        a0 = i * pi / 4; ca, sa = math.cos(a0), math.sin(a0)
        for v in (-.72, 0, .72) if i % 2 else (-1.12, 1.12): B.leiste([(tx + (rr_ + .0) * ca - v * sa, ty + rr_ * sa + v * ca, z_) for z_, rr_ in ((z3 + .5, r0 + .0), (z4 - .5, r1 + .0))], .05, .05, k, (ca, sa, 0))
    z5 = 52.4; B.dreh(tx, ty, [(z4 + .25, r1 + .7), (z4 + .9, 3.1), (z4 + 1.8, 2.6), (z4 + 2.8, 2.3), (z5 - .5, 2.15), (z5 - .35, 2.45), (z5, 2.45)], k, 8); B.balustrade(B.ecke(tx, ty, 2.25), z5, .8, k, .4)
    LA = B.ecke(tx, ty, 1.98)[::-1]          # offene Laterne: acht Bögen mit echter Wandstärke, man sieht hindurch
    for i in range(8): p, r = LA[i], LA[(i + 1) % 8]; l = math.dist(p, r); B.loch(p, r, z5 - .05, [(0, 0), (l, 0), (l, 3.75), (0, 3.75)], [[(l / 2 + u, z) for u, z in _bo(l * .68, 3.15, 'b')]], .3, k)
    z6 = z5 + 3.6; B.dreh(tx, ty, [(z6 + .02, .0), (z6 + .02, 2.1), (z6 + .2, 2.6), (z6 + .45, 2.65), (z6 + .7, 2.35), (z6 + 1.5, 2.3), (z6 + 2.2, 2.), (z6 + 2.8, 1.35), (z6 + 3.2, .95), (z6 + 3.9, .85), (z6 + 4.2, 1.25), (z6 + 4.4, 1.3), (z6 + 5., 1.38), (z6 + 5.8, 1.15), (z6 + 7., .7), (z6 + 9., .32), (z6 + 11.2, .08)], k, 8)
    zk = z6 + 11.1; B.dreh(tx, ty, [(zk, .06), (zk + .15, .3), (zk + .5, .42), (zk + .85, .38), (zk + 1.05, .16), (zk + 1.15, .1)], 'cu'); B.stab((tx, ty, zk + 1.1), (tx, ty, zk + 1.6), .05, 'gold', 6); B.kasten(tx - .06, ty - .06, zk + 1.5, .12, .12, 1.7, 'gold'); B.kasten(tx - .06, ty - .5, zk + 2.45, .12, 1., .13, 'gold')
