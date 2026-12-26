# Markuskirche (Hehl, 1902–06): Sandstein, neuromanisch-gotisch, Turm mit Kupferhelm; Grundriss/Höhen LGLN, Gliederung nach Fotos und Luftaufnahmen
# Kehlen enden genau in den Traufecken der Zwerchgiebel, Dächer haben geschlossene Untersichten, Gesimse laufen auf Gehrung um die Ecken.
from modell import *
import shapely.geometry as sg, shapely.ops as so
KIRCHE = 2; BLICK = -2.05
D, H, S, K = 'hs', 'sg', 'sf', 'cu'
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
def helm(B, P, z, spitze, mat, ue, rippe=True):        # Pyramidendach mit geschlossener Untersicht
    c = np.mean(P, 0); Q = [np.array(p) + _e(np.array(p) - c) * ue for p in P]; B.f([(*p, z) for p in Q], mat)
    for i in range(len(Q)):
        a, b = Q[i], Q[(i + 1) % len(Q)]; B.f([(*a, z), (*b, z), spitze], mat); B.f([(*a, z), (*b, z), (*b, z - .1), (*a, z - .1)], mat)
        if rippe: B.leiste([(*a, z), spitze], .16, .08, mat, (*(a - c), 1.))
    B.f([(*p, z - .1) for p in Q], mat)
def strebe_(B, x, y, n, b, stufen, *_): pfeiler(B, (x, y), n, b, stufen)
def ortg(B, P, n):          # Ortgang: Steingesims mit Kupferabdeckung
    strang(B, P, n, -.45, .2, -.42, -.02, H); strang(B, P, n, -.55, .36, -.04, .2, K)
_rose = rose
def rose(u, z, w, *a, **k): return auf(u, z - w / 2 - .22, w + .44, w + .44, 'sd', 'o') + _rose(u, z, w, *a, **k)         # Rosenfenster in erhabenem Steinring (ohne Sohlbank darunter)
def fluegel(B, m, n, x0, x1, z0, z1, e, mat='holz'):        # Türblatt mit Füllungen und Bändern
    quader(B, m, n, x0, x1, e - .1, e, z0, z1, mat); h = z1 - z0; x = (x0 + x1) / 2
    for a, b in ((x0 + .1, x - .06), (x + .06, x1 - .1)): [quader(B, m, n, a, b, e - .05, e + .04, z0 + h * p, z0 + h * q, mat) for p, q in ((.05, .32), (.38, .64), (.7, .95))]
    [quader(B, m, n, x0 + .04, x1 - .04, e - .05, e + .055, z0 + h * p - .035, z0 + h * p + .035, 'iron') for p in (.35, .67)]; quader(B, m, n, x - .03, x + .03, e, e + .1, z0 + h * .45, z0 + h * .5, 'gold')
def saeulchen(B, m, n, x, d, z0, z1, r=.09):
    n = _e(n); u = np.array([n[1], -n[0]]); p = np.array(m, float) + u * x + n * d; B.dreh(*p, [(z0, r * 1.7), (z0 + .16, r * 1.7), (z0 + .24, r), (z1 - .35, r * .95), (z1 - .3, r * 1.3), (z1 - .1, r * 1.9), (z1, r * 1.9)], H, 8)
def versatz(P, e):        # offener Grundrisszug um e nach außen (rechts der Laufrichtung) versetzt
    P = [np.array(p, float) for p in P]; T = [_e(b - a) for a, b in zip(P, P[1:])]; N = [np.array([-t[1], t[0]]) for t in T]; k = len(P); return [tuple(P[i] + (N[max(0, i - 1)] + N[min(i, k - 2)]) / max(.3, 1 + N[max(0, i - 1)] @ N[min(i, k - 2)]) * e) for i in range(k)]
def versatz_(P, cx, cy, f): return [(cx + (x - cx) * (1 + f), cy + (y - cy) * (1 + f)) for x, y in P]
def spitzb(a, h, z=0., k=9):        # flacher Spitzbogen: halbe Weite a, Stich h über dem Kämpfer z
    R = (a * a + h * h) / 2 / a; t = math.asin(h / R); A = [(a - R + R * math.cos(t * i / k), z + R * math.sin(t * i / k)) for i in range(k + 1)]; return [(-x, y) for x, y in A] + [(x, y) for x, y in A[::-1][1:]]
def joch(m, lit='off', unten=None):       # Fensterachse: Bogenfeld mit Rundfenster, darunter vier Rechteckfenster, im Erdgeschoss drei Rundbögen
    q = [{'c': 'sd', 's': [{'p': [(m + x, y) for x, y in spitzb(2.35, 3.45, 9.3)]}]}] + auf(m, 10.9 - 1.52, 3.04, 3.04, H, 'o') + fen(m, 10.9 - 1.33, 2.66, 2.66, 'o', 1, 1, 'ws', lit); S = []; c = 10.9
    for f in (.36, .70): S.append({'z': True, 'p': [(m + 1.33 * f * math.cos(t), c + 1.33 * f * math.sin(t)) for t in np.linspace(0, 2 * pi, 25)[:-1]]})
    for i in range(16): t = 2 * pi * i / 16; f0 = 0 if i % 4 == 0 else .36 if i % 2 == 0 else .70; S.append({'z': False, 'p': [(m + 1.33 * f0 * math.cos(t), c + 1.33 * f0 * math.sin(t)), (m + 1.33 * math.cos(t), c + 1.33 * math.sin(t))]})
    q.append({'c': 'mul r:ws', 's': S, 'b': .055})
    for k in (-1, 1): q += auf(m + k * 1.78, 9.52, .5, .5, 'dark', 'o') + lin([(m + k * 1.78 + .3 * math.cos(t), 9.77 + .3 * math.sin(t)) for t in np.linspace(0, 2 * pi, 15)[:-1]], True)
    q += auf(m, 6.85, 4.75, 2.25, H)
    for i in range(4): q += fen(m + (i - 1.5) * 1.17, 7.05, .9, 1.85, 'r', 3, 4, 'ws', lit if i != 2 or lit == 'hi' else 'off', .045)
    q += auf(m, 1.75, 3.5, 2.35, H)
    for i in range(3): q += fen(m + (i - 1) * 1.14, 1.95, .74, 1.9, 'b', 2, 4, 'ws', unten if unten and i < 2 else 'off', .045)
    return q + lin([(m - 1.95, 3.5), (m - 1.95, 4.3), (m + 1.95, 4.3), (m + 1.95, 3.5)])
def jochbogen(B, m, n):         # Bogensteine und Überschlaggesims zur Fensterachse, Sohlbankgesims
    n = _e(n); u = np.array([n[1], -n[0]]); m = np.array(m, float); P = lambda x, y: (*(m + u * x), y); A = [P(x, y) for x, y in spitzb(2.35, 3.45, 9.3)]
    strang(B, A, n, -.1, .13, .0, .66, H); strang(B, A, n, -.1, .27, .64, .82, D); quader(B, m, n, -3.2, 3.2, -.1, .2, 9.1, 9.32, H); quader(B, m, n, -2.5, 2.5, -.1, .16, 6.68, 6.86, H)
    [quader(B, m, n, (i - 2) * 1.17 - .1, (i - 2) * 1.17 + .1, -.05, .14, 7., 9.1, H) for i in range(5)]
def tafel(u, z, w, h): return auf(u, z, w, h, 'rk') + lin([(u - w / 2 - .05, z - .05), (u + w / 2 + .05, z - .05), (u + w / 2 + .05, z + h + .05), (u - w / 2 - .05, z + h + .05)], True)          # rote Sandsteintafel mit Rahmenleiste, ohne Unterlage (verdeckte Unterlagen werden beim Einbrennen schwarz)
def knauf(B, x, y, z, g=1.):       # steinerne Giebelbekrönung statt Kreuz
    B.kasten(x - .3 * g, y - .3 * g, z - .5, .6 * g, .6 * g, .75, D, H); B.dreh(x, y, [(z + .2, .2 * g), (z + .4, .42 * g), (z + .75, .46 * g), (z + 1.05, .3 * g), (z + 1.15, .05)], D, 8)
def zweige(B, a, b, zu, w, h, saat):        # Chorfenster: unregelmäßiges Bleinetz (Glas der Nachkriegszeit) als feine Stäbe
    rn = np.random.default_rng(saat); a, b = np.array(a, float), np.array(b, float); t = _e(b - a); n = np.array([-t[1], t[0]]); m = (a + b) / 2; G = sg.Polygon([(x, y) for x, y in rund(w, h, 8)]).buffer(-.03); N = (*n, 0)
    for i in range(30):
        x, y, L = -w / 2 + w * ((i * .618) % 1), -.5 + h * .95 * ((i * .377) % 1), []; v = rn.uniform(-.3, .3)
        for _ in range(5): L.append((x, y)); y += rn.uniform(.35, .75); x += v + rn.uniform(-.25, .25)
        g = G.intersection(sg.LineString(L))
        for l in (g.geoms if hasattr(g, 'geoms') else [g]):
            if l.geom_type == 'LineString' and l.length > .3: B.leiste([(*(m + t * p[0] - n * .24), zu + p[1]) for p in l.coords], rn.uniform(.05, .11), .05, 'sd', N)
def aufsatz(B, px, py, cx, cy, zg):        # Eckaufsatz der Turmplattform: Pfeiler mit zwei abfallenden Wangen und Tierfigur
    sx, sy = np.sign(px - cx), np.sign(py - cy); x, y = px - sx * .62, py - sy * .62; B.kasten(x - .66, y - .66, zg, 1.32, 1.32, 3.1, D); B.kasten(x - .76, y - .76, zg + 3.08, 1.52, 1.52, .26, H, H, H)
    profil(B, (px - sx * .0, y), (-sx, 0), -.5, .5, [(.6, zg), (3.6, zg), (3.6, zg + .75), (1.2, zg + 3.0), (.6, zg + 3.0)], D); profil(B, (x, py), (0, -sy), -.5, .5, [(.6, zg), (3.6, zg), (3.6, zg + .75), (1.2, zg + 3.0), (.6, zg + 3.0)], D)
    for m, n in (((px, y), (-sx, 0)), ((x, py), (0, -sy))): profil(B, m, n, -.6, .6, [(3.7, zg + .72), (3.7, zg + .92), (1.2, zg + 3.22), (1.2, zg + 3.02)], H)
    plastik(B, 'loewe', x, y, zg + 3.32, 1.45, (sx, sy), 'dq')
def bau(B):
    B.system(0, 0, -pi / 4); u0, u1, vS, vN, zf = -14.8, 12.8, 8.2, -13.6, 27.4
    # Hauptdach und Giebel
    zS, zN = 16.2, 14.6; g_ = 21.8; sS = (zf - zS) / vS; vi = (zf - g_) / sS; GI = ((u0, -5.2), (5., u1)); L = vS - vN
    B.f([(u0, 0, zf), (u1, 0, zf), (u1, vS, zS), ((5. + u1) / 2, vi, g_), (5., vS, zS), (-5.2, vS, zS), ((u0 - 5.2) / 2, vi, g_), (u0, vS, zS)], S); B.f([(u1, vN - .45, zN - .42), (u0, vN - .45, zN - .42), (u0, 0, zf), (u1, 0, zf)], S); B.leiste([(u0, 0, zf), (u1, 0, zf)], .4, .16, S)
    B.wand((3., vS), (5.3, vS), 0, zS, D); B.leiste([(3., vS + .08, zS), (5., vS + .08, zS)], .2, .18, K, (0, 1, 0))          # Wandstück zwischen Turm und Ostgiebel
    B.wand((u0, vN), (u0, vS), 0, zf, D, [], [(0, zf - zN), (-vN, 0), (L, zf - zS), (L, zf), (0, zf)]); B.wand((u1, vS), (u1, vN), 0, zf, D, [], [(0, zf - zS), (vS, 0), (L, zf - zN), (L, zf), (0, zf)])
    for u, s in ((u0, -1), (u1, 1)): ortg(B, [(u, vS + .15, zS - .15 * sS), (u, 0, zf + .1), (u, vN - .5, zN - .46)], (s, 0))
    knauf(B, u1, 0, zf + .35, 1.15); knauf(B, u0, 0, zf + .35)
    # Nordseite: drei Joche mit abgewalmten Zwerchdächern
    e = (u1 - u0) / 3; um = (u0 + u1) / 2; NJ = [um + k * 8.4 for k in (1, 0, -1)]; B.wand((u1, vN), (u0, vN), 0, zN, D, [t for x, l_, un in zip(NJ, ('dim', 'hi', 'off'), (None, 'hi', None)) for t in joch(u1 - x, l_, un)]); sims(B, [(u1, vN), (u0, vN)], zN - .4, H, .36, .5, False)
    for x in NJ: jochbogen(B, (x, vN), (0, -1))
    for i in range(3):
        c = u0 + e * (i + .5); a, b = c - e / 2, c + e / 2; g = 21.6; vk = -(zf - g) / ((zf - zN) / -vN); w = -9.2; B.f([(a, vN - .45, zN - .4), (c, w, g), (c, vk, g)], S); B.f([(b, vN - .45, zN - .4), (c, vk, g), (c, w, g)], S); B.f([(b, vN - .45, zN - .4), (a, vN - .45, zN - .4), (c, w, g)], S); B.leiste([(c, w, g), (c, vk, g)], .3, .12, S); [B.leiste([(x, vN - .45, zN - .4), (c, w, g)], .24, .1, S, (0, -1, 1)) for x in (a, b)]; B.gaube((c, -12.3, 17.), (0, -1), 1.1, 1., 1.4, 'sf', S); B.leiste([(b, vN - .45, zN - .46), (a, vN - .45, zN - .46)], .18, .16, 'blei', (0, -1, 0))
    for i in range(4): strebe_(B, (u0 + .7, um - 4.2, um + 4.2, u1 - .7)[i], vN, (0, -1), 1.2, [(0, 5.4, 1.75), (5.4, 9.6, 1.25), (9.6, 12.9, .8)], D, H)
    # Südseite: zwei Zwerchgiebel, dazwischen der Turm
    for a, b in GI:
        c = (a + b) / 2; l = b - a; g = g_; zz = zS; B.giebel((a, vS), (b, vS), 0, zz, g, D, [*joch(l / 2, 'hi' if a < 0 else 'dim', 'hi'), *[q for k in (-1.05, 1.05) for q in auf(l / 2 + k, 15.1, .3, 1.15, 'dark')], *auf(l / 2, 17.95, 1.35, 1.35, H, 'o'), *fen(l / 2, 18.25, .75, .75, 'o', 2, 2, H, 'off')]); jochbogen(B, (c, vS), (0, 1))
        [B.f([(x, vS, zz), (c, vS, g), (c, vi, g)], S) for x in (a, b)]; B.leiste([(c, vS, g), (c, vi, g)], .3, .12, S); [B.leiste([(x, vS, zz), (c, vi, g)], .28, .05, 'blei', (k * .5, .5, 1)) for x, k in ((a, 1), (b, -1))]; ortg(B, [(a - .1, vS, zz - .12), (c, vS, g + .1), (b + .1, vS, zz - .12)], (0, 1))
    for x in (u0 + .56, 5.36): pfeiler(B, (x, vS), (0, 1), 1.05, [(0, 6., 1.5), (6., 11.6, 1.)])
    # ---- Westbau mit Hauptportal ----
    a, b, x = -6.4, 5., -19.2; m = (a + b) / 2; l = b - a; B.giebel((x, a), (x, b), 0, 14.4, 22.4, D, [*[q for v in (-2.75, 2.75) for q in auf(l / 2 + v, 6.9, .55, 3.4, H)], ges(6.6, l / 2 - 3.2, l / 2 + 3.2), *[ges(10.3, *q) for q in ((1.1, l / 2 - 3.1), (l / 2 + 3.1, l - 1.1))], *[q for k in (-3.35, 3.35) for q in fen(l / 2 + k, 1.9, 1.25, 2.8, 'b', 3, 5, H) + bogen(l / 2 + k, 1.9, 1.25, 2.8, .3)], *fen(l / 2, 17.6, .75, 1.7, 'b', 1, 2, H), *bogen(l / 2, 17.6, .75, 1.7, .2), *[q for k in (-1.9, 1.9) for q in auf(l / 2 + k, 16., .24, 1.2, 'dark')]])
    B.wand((u0 + .1, a), (x, a), 0, 14.4, D); B.wand((x, b), (u0 + .1, b), 0, 14.4, D, tuer(2.2, .2, 1.6, 3.1, 'b', 'holz')); sims(B, [(u0, a), (x + .1, a)], 13.95, H, .3, .5, False); sims(B, [(x + .1, b), (u0, b)], 13.95, H, .3, .5, False)
    for z in (1.2, 6.): R = [(u1, -6.6), (u1, vN), (u0, vN), (u0, a), (x, a), (x, b), (u0, b), (u0, vS), (-6., vS)]; [sims(B, q, z, H, .22, .44, False) for q in ([R[:6], R[7:]] if z < 2 else [R])]; sims(B, [(3.1, vS), (u1, vS), (u1, 6.6)], z, H, .22, .44, False)
    sw = 8. / (l / 2); [B.f([(x + .05, m + k * (l / 2 + .3), 14.4 - .3 * sw), (x + .05, m, 22.4), (u0, m, 22.4), (u0, m + k * (l / 2 + .3), 14.4 - .3 * sw)], S) for k in (-1, 1)]; ortg(B, [(x, a - .4, 14.4 - .4 * sw), (x, m, 22.5), (x, b + .4, 14.4 - .4 * sw)], (-1, 0)); B.leiste([(x, m, 22.4), (u0, m, 22.4)], .3, .12, S); knauf(B, x, m, 22.65)
    for v in (a + .56, b - .56): strebe_(B, x, v, (-1, 0), 1.1, [(0, 6., 1.5), (6., 11., 1.)], D, H)
    # Christusmosaik über dem Portal (blender/mosaik.py), Rahmen aus hellem Werkstein, darunter der kleine Portalgiebel
    mo = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mosaik.npz')); br, zm = 4.7, 7.1; hx = ['hex:%02x%02x%02x' % tuple(c) for c in mo['f']]; O_ = [(-h_, z_) for z_, h_ in mo['u']] + [(h_, z_) for z_, h_ in mo['u'][::-1][1:]]
    for r0, r1, z0, z1, k in mo['r']: B.f([(x - .07, m + r0 * br, zm + z0 * br), (x - .07, m + r1 * br, zm + z0 * br), (x - .07, m + r1 * br, zm + z1 * br), (x - .07, m + r0 * br, zm + z1 * br)], hx[int(k)])
    B.f([(x - .055, m + p * br, zm + z * br) for p, z in O_], hx[4]); A = lambda e: [(x - .02, m + p * (br + 2 * e), zm + z * (br + e)) for p, z in O_]; B.leiste(A(.2), .42, .32, H, (-1, 0, 0)); B.leiste(A(.55), .34, .5, D, (-1, 0, 0)); B.leiste([(x - .02, m - br / 2 - .5, zm - .16), (x - .02, m + br / 2 + .5, zm - .16)], .32, .4, H, (-1, 0, 0))
    # Hauptportal: vorgezogener Giebelbau mit gestufter Laibung, Säulen und Bogenfeld
    mp = (x, m); n = (-1, 0); e = 1.1; P = lambda q, d, z: (x - d, m + q, z); z0 = .3; bp = 2.1; fu, fi = 5.3, 8.; sp_ = (fi - fu) / bp
    ebene(B, mp, n, e, z0, sg.Polygon([(-bp, 0), (bp, 0), (bp, fu - z0), (0, fi - z0), (-bp, fu - z0)]).difference(sg.Polygon(rund(3.1, 4.9, 10))), D); [B.f([P(k * bp, -.4, 0), P(k * bp, e, 0), P(k * bp, e, fu), P(k * bp, -.4, fu)], D) for k in (-1, 1)]
    [B.f([P(k * (bp + .2), -.05, fu - .2 * sp_ + .05), P(k * (bp + .2), e + .12, fu - .2 * sp_ + .05), P(0, e + .12, fi + .05), P(0, -.05, fi + .05)], S) for k in (-1, 1)]; quader(B, mp, n, -bp, bp, -.3, e - .02, 0, z0, H); [quader(B, mp, n, -bp - .25 - .3 * i, bp + .25 + .3 * i, -.3, e + .35 * (i + 1), 0, z0 - .13 * (i + 1), H) for i in range(2)]
    w1, h1, e1 = portal(B, mp, n, z0, 3.1, 4.9, 3, .2, .2, .2, e, [H, D], .14); tuerblatt(B, mp, n, z0, w1, h1, 2.85, e1, 'sd'); q = .42; ebene(B, mp, n, e1 + .06, z0 + 3.05, sg.Polygon([(-q * .6, 0), (q * .6, 0), (q, .4), (q, .9), (-q, .9), (-q, .4)]), H)
    strang(B, [P(-bp - .2, 0, fu - .2 * sp_), P(0, 0, fi), P(bp + .2, 0, fu - .2 * sp_)], n, e - .45, e + .2, -.16, .16, H); strang(B, [P(p, 0, z) for p, z in rund(3.34, 5.05, 10, z0)], n, e - .15, e + .1, -.02, .2, H)
    for k in (-1, 1): [saeulchen(B, mp, n, k * (1.55 - .2 * i + .1), e - .2 * i + .1, z0, 3.35) for i in (1, 2)]; quader(B, mp, n, k * 1.78 - .3, k * 1.78 + .3, -.2, e + .14, 3.3, 3.6, H)
    B.kasten(-17.6, -9.4, 0, 3., 3., 18.8, D); helm(B, [(-17.6, -6.4), (-14.6, -6.4), (-14.6, -9.4), (-17.6, -9.4)], 18.8, (-16.1, -7.9, 24.6), S, .45); [sims(B, [(-14.6, -9.4), (-17.6, -9.4), (-17.6, -6.4), (-14.6, -6.4)], z, H, a_, .4) for z, a_ in ((14.2, .18), (18.4, .3))]
    q8 = (-18.6, -11.3); O = B.ecke(*q8, 3.05)[::-1]; B.zug(O, 0, 9.1, D, lambda i, q: [t for k in (-.42, .42) for t in fen(q / 2 + k, 6., .5, 1.5, 'r', 1, 2, H, 'hi' if i == 2 else 'off')] + ([] if i != 3 else [])); [sims(B, O, z, H, a_, .4) for z, a_ in ((1., .2), (8.75, .34))]
    for i in range(8):          # schräger Absatz zwischen den Geschossen
        a_, b_ = np.array(O[i]), np.array(O[(i + 1) % 8]); f0, f1 = [np.array(q8) + (p - q8) * 1.13 for p in (a_, b_)]; B.f([(*f0, 0), (*f1, 0), (*f1, 4.), (*f0, 4.)], D); B.f([(*f0, 4.), (*f1, 4.), (*b_, 5.2), (*a_, 5.2)], 'sf')
    sims(B, [tuple(np.array(q8) + (np.array(p) - q8) * 1.13) for p in O], 3.98, H, .12, .24)
    helm(B, B.ecke(*q8, 3.05), 9.1, (*q8, 13.2), S, .45); nt = _e((-1, -1)); mt = np.array(q8) + nt * 3.05 * 1.13
    w1, h1, e1 = portal(B, mt, nt, .1, 1.75, 2.95, 1, .16, .16, .15, .3, [H, D], .12); ebene(B, mt, nt, .3, .1, sg.box(-1.25, -.1, 1.25, 3.3).difference(sg.Polygon(rund(1.75, 2.95, 8))), D); tuerblatt(B, mt, nt, .1, w1, h1, 2.15, e1, 'holz'); quader(B, mt, nt, -1.25, -1.2, -.3, .3, 0, 3.3, D); quader(B, mt, nt, 1.2, 1.25, -.3, .3, 0, 3.3, D)
    ut = np.array([nt[1], -nt[0]]); K_ = [(1.4 * math.cos(t), 2.75 + 1.0 * math.sin(t)) for t in np.linspace(0, pi, 11)]; strang(B, [(*(mt + ut * x), z) for x, z in K_], nt, -.1, 1.15, -.04, .05, 'blei')          # Blechtonne über der Tür
    B.kasten(-19.4, -12.4, 0, 4.8, 3.4, 6.2, D); B.f([(-19.4, -12.75, 6.1), (-14.6, -12.75, 6.1), (-14.6, -9., 9.2), (-19.4, -9., 9.2)], S); B.f([(-19.4, -12.75, 6.1), (-14.6, -12.75, 6.1), (-14.6, -9., 6.1), (-19.4, -9., 6.1)], H); [B.f([(u_, -12.75, 6.1), (u_, -9., 9.2), (u_, -9., 6.1)], D) for u_ in (-19.35, -14.62)]; B.kasten(-19.4, -9.05, 0, 4.8, .3, 9.2, D)
    # offene Bogenhalle neben dem Hauptportal
    q = [(-19.4, 5.), (-19.4, 9.3), (-14.7, 9.3)]; [B.loch(q[i], q[i + 1], 0, [(0, 0), (w_, 0), (w_, 5.2), (0, 5.2)], [oeff(w_ / 2, 0, 2.7, 4., 'b')], .5, D) for i, w_ in ((0, 4.3), (1, 4.7))]; B.kasten(-15.2, 8.05, 0, .5, 1.25, 5.2, D); B.kasten(-19.7, 4.9, 0, 5.1, 4.7, .16, 'pave'); Q = [(-19.4, 9.3), (-14.7, 9.3), (-14.7, 4.9), (-19.4, 4.9)]; helm(B, Q, 5.15, (-17.1, 7.1, 10.2), S, .5); sims(B, [(-19.4, 4.9), (-19.4, 9.3), (-14.7, 9.3)], 4.85, H, .26, .36, False)
    for p_, u_ in (((-19.4, 7.15), (0, 1)), ((-17.05, 9.3), (1, 0))): strang(B, [(p_[0] + u_[0] * h_, p_[1] + u_[1] * h_, z_) for h_, z_ in rund(3., 4.15, 9)], (-u_[1], u_[0]), -.2, .1, -.02, .2, H)
    q8 = (-7.35, 9.75); B.dreh(*q8, [(0, 1.45), (1., 1.45), (1.1, 1.3), (8.5, 1.3), (8.7, 1.5), (9., 1.5)], D); B.dreh(*q8, [(8.95, 1.2), (8.95, 1.62), (12.6, .04)], S)
    for z, w in ((3.2, 2.6), (6.2, 2.2)): n_ = (math.cos(w), math.sin(w)); p = np.array(q8) + np.array(n_) * 1.3; quader(B, p, n_, -.24, .24, -.3, .07, z - .1, z + 1.3, H); quader(B, p, n_, -.12, .12, -.3, .1, z, z + 1.15, 'dark')
    # ---- Chor ----
    CH = [(u1, 6.6), (17., 6.6), (21., 3.), (21., -3.), (17., -6.6), (u1, -6.6)]; zc = 14.4; B.zug(CH, 0, zc, D, lambda i, q: [bogenfries(zc - 1., .2, q - .2, .7), *fen(q / 2, 7.1, 2.3 if q > 4.5 else 2.1, 5.6, 'b', 1, 1, H, 'hi' if i == 2 else 'dim'), *bogen(q / 2, 7.1, 2.3 if q > 4.5 else 2.1, 5.6, .2), *bogen(q / 2, 7.1, 2.3 if q > 4.5 else 2.1, 5.6, .48)], False); [sims(B, CH, z, H, a_, .42, False) for z, a_ in ((zc - .5, .34),)]; [zweige(B, CH[i], CH[i + 1], 7.1, 2.3 if math.dist(CH[i], CH[i + 1]) > 4.5 else 2.1, 5.6, 11 + i) for i in range(5)]
    sp = (15.4, 0, 22.4); Q = [(*(np.array(p) + (np.array(p) - [15.4, 0]) / math.dist(p, (15.4, 0)) * .45), zc - .3) for p in CH]; B.f([(*p[:2], zc - .38) for p in Q], H); Q[0], Q[-1] = (u1, 7.1, zc - .3), (u1, -7.1, zc - .3); [B.f(q, S) for q in ([Q[0], Q[1], sp], [Q[0], sp, (u1, 0, 22.4)], [Q[4], Q[5], sp], [Q[5], (u1, 0, 22.4), sp])]; [B.f([Q[i], Q[i + 1], sp], S) for i in (1, 2, 3)]; [B.leiste([Q[i], sp], .26, .1, S, (1, 0, 1)) for i in range(1, 5)]
    for p in CH[1:-1]: strebe_(B, *p, np.array(p) - [15., 0], .95, [(0, 5.6, 1.4), (5.6, 10.6, .95)], D, H)
    UM = versatz([(13.6, 6.6), (17., 6.6), (21., 3.), (21., -3.), (19.4, -4.44)], 3.05); UI = [(13.6, 6.6), (17., 6.6), (21., 3.), (21., -3.), (19.4, -4.44)]          # niedriger Umgang mit Pultdächern um die Apsis (Foto von Osten)
    def umgang(i, q):
        if i == 2: return [t for k in (-1.45, 1.45) for t in fen(q / 2 + k, 1.7, .7, 1.4, 'r', 1, 2, H, 'off')] + auf(q / 2, 2.95, .8, .8, 'sd', 'o')
        return [t for k in ((-1.4, 1.4) if q > 5 else (0,)) for t in fen(q / 2 + k, 1.6, .85, 2., 'b', 2, 3, H, 'dim' if i == 1 else 'off') + bogen(q / 2 + k, 1.6, .85, 2., .22)]
    B.wand((13.6, 6.), UM[0], 0, 4.7, D); B.zug(UM, 0, 4.7, D, umgang, False); [sims(B, UM, z, H, a_, .4, False) for z, a_ in ((1., .2), (4.4, .3))]; UA = versatz([(13.6, 6.6), (17., 6.6), (21., 3.), (21., -3.), (19.4, -4.44)], 3.4)
    for i in range(4): B.f([(*UA[i], 4.6), (*UA[i + 1], 4.6), (*UI[i + 1], 6.7), (*UI[i], 6.7)], S); B.f([(*UA[i], 4.55), (*UA[i + 1], 4.55), (*UI[i + 1], 4.55), (*UI[i], 4.55)], H)
    a_, b_ = np.array(UM[2]), np.array(UM[3]); mo_ = (a_ + b_) / 2; no = _e((-(b_ - a_)[1], (b_ - a_)[0])); quader(B, mo_, no, -.78, .78, -.1, .3, 0, 2.75, H); quader(B, mo_, no, -.55, .55, .2, .33, .15, 2.45, 'holz'); quader(B, mo_, no, -.78, .78, .2, .75, 0, .15, H); [quader(B, mo_, no, k * .27 - .2, k * .27 + .2, .3, .36, z_, z_ + .85, 'holz') for k in (-1, 1) for z_ in (.35, 1.4)]
    for i in (1, 2, 3): B.leiste([(*UA[i], 4.6), (*UI[i], 6.7)], .24, .1, 'blei', (*(np.array(UA[i]) - UI[i]), 3.))
    B.f([(13.6, 6.6, 0), (13.6, 9.65, 0), (13.6, 9.65, 4.7), (13.6, 6.6, 6.6)], D)
    SK = [(24.6, -6.), (25.4, -9.), (24., -12.4), (16., -12.6), (13., -12.6), (13., -6.), (17, -5.4)]; B.zug(SK, 0, 5.8, D, lambda i, q: [*([t for t in reihe(max(1, int(q / 2.6)), 1.9, 1., 2.4, 'b', .6, nx=2, nz=3, r=H)(q)])] if i < 4 else []); [sims(B, SK, z, H, a_, .4) for z, a_ in ((1., .2), (5.3, .3))]; c = (19., -9.2, 9.2); P = [(24.9, -5.8, 5.6), (25.9, -9., 5.6), (24.3, -12.9, 5.6), (13., -13., 5.6), (13., -5.8, 5.6)]; B.f([(*p[:2], 5.5) for p in P], H); B.f([P[0], c, P[1]], S); B.f([P[1], c, P[2]], S); B.f([P[2], c, (15., -9.2, 9.2), P[3]], S); B.f([P[3], (15., -9.2, 9.2), P[4]], S); B.f([P[4], (15., -9.2, 9.2), c, P[0]], S)
    # nordöstlicher Treppenvorbau mit Pforte und Schornsteinsäule (Foto von Norden)
    B.kasten(u1 - .3, -13.25, 0, 3.7, 7.4, 10.4, D, 'blei'); nn = (0, -1); mn = (14.5, -13.25); sims(B, [(16.2, -5.9), (16.2, -13.25), (u1 - .3, -13.25)], 10.2, H, .28, .44, False); sims(B, [(16.2, -5.9), (16.2, -13.25), (u1 - .3, -13.25)], 1., H, .2, .4, False)
    w1, h1, e1 = portal(B, (14.6, -13.25), nn, .15, 1.7, 3., 2, .13, .13, .14, .42, [H, D], .12); ebene(B, (14.6, -13.25), nn, .42, .15, sg.Polygon([(-1.2, -.15), (1.2, -.15), (1.2, 3.), (0, 4.2), (-1.2, 3.)]).difference(sg.Polygon(rund(1.7, 3., 8))), D); tuerblatt(B, (14.6, -13.25), nn, .15, w1, h1, 2.2, e1, 'holz'); [quader(B, (14.6, -13.25), nn, k * 1.2 - .03, k * 1.2 + .03, -.1, .42, 0, 3.2, D) for k in (-1, 1)]; strang(B, [(13.3, -13.25, 3.), (14.6, -13.25, 4.35), (15.9, -13.25, 3.)], nn, -.1, .55, -.05, .16, H)
    for k in (-.5, .5): quader(B, mn, nn, k - .33, k + .33, -.1, .06, 6., 8.3, H); quader(B, mn, nn, k - .22, k + .22, -.1, .09, 6.15, 8.1, 'dark')
    B.kasten(15.35, -13.15, 10.3, .85, .85, 1.7, D, H); B.dreh(15.78, -12.72, [(11.9, .42), (12.1, .3), (14., .3), (14.1, .42), (14.6, .42), (14.7, .3)], D, 10)
    t0 = (12.95, 9.45); B.dreh(*t0, [(0, 1.5), (1., 1.5), (1.1, 1.35), (10.2, 1.35), (10.4, 1.6), (10.8, 1.6)], D); B.dreh(*t0, [(10.75, 1.3), (10.75, 1.7), (11.6, 1.3), (12.6, .8), (13.8, .04)], K)
    for z, w in ((3., 1.), (6., 1.6), (8., .6)): n_ = (math.cos(w), math.sin(w)); p = np.array(t0) + np.array(n_) * 1.35; quader(B, p, n_, -.26, .26, -.3, .07, z - .12, z + 1.5, H); quader(B, p, n_, -.13, .13, -.3, .1, z, z + 1.35, 'dark')          # Schlitzfenster
    # ---- Turm ----
    cx, cy, h = -1.6, 11.6, 4.8; E = lambda q: [(cx - q, cy + q), (cx + q, cy + q), (cx + q, cy - q), (cx - q, cy - q)]; zg = 29.6
    def tw(i, l):
        m = l / 2; t = [bogenfries(zg - 1.3, .9, l - .9, .95)] + [q for k in (-1.15, 1.15) for q in fen(m + k, 24.7, .6, 2.1, 'b', 1, 2, H, 'off') + bogen(m + k, 24.7, .6, 2.1, .2)] + [q for j in range(6) for q in tafel(m + (j - 2.5) * 1.05, 15.86, .54, .64)]
        if i == 0: return t + [q for k in (-1.95, 1.95) for q in auf(m + k, 8.0, 2.7, .72, H) + auf(m + k, 8.1, 2.5, .52, 'sd')]
        return t + ([*fen(m, 8.6, .5, 2.5, 'b', 1, 3, H, 'off'), *bogen(m, 8.6, .5, 2.5, .2), *fen(m, 2., .9, 1.9, 'b', 2, 3, H, 'off'), *bogen(m, 2., .9, 1.9, .2)] if i == 1 else [])
    B.zug(E(h), 0, zg, D, tw); [sims(B, E(h), z, H, a_, .44) for z, a_ in ((1.2, .22), (6., .22), (17.1, .28), (zg - .3, .34))]
    # Südportal am Turm: gestufter Rundbogen mit Bogenfeld und zwei Türen, darüber Figur unter Baldachin
    mp = (cx, cy + h); n = (0, 1); e = 1.15; z0 = .3; b = 3.5; zo = 7.7; P = lambda q, d, z: (cx + q, cy + h + d, z)
    ebene(B, mp, n, e, z0, sg.box(-b, 0, b, zo - z0).difference(sg.Polygon(rund(5.8, 6.5, 12))), D); [B.f([P(k * b, -.1, 0), P(k * b, e, 0), P(k * b, e, zo), P(k * b, -.1, zo)], D) for k in (-1, 1)]; quader(B, mp, n, -b, b, -.2, e, zo - .02, zo + .1, H); profil(B, mp, n, -b - .1, b + .1, [(-.1, zo - .1), (e + .22, zo - .1), (e + .22, zo + .14), (-.1, zo + .75)], H)
    quader(B, mp, n, -b, b, -.3, e - .02, 0, z0, H); [quader(B, mp, n, -b, b, -.3, e + .35 * (i + 1), 0, z0 - .13 * (i + 1), H) for i in range(2)]; w1, h1, e1 = portal(B, mp, n, z0, 5.8, 6.5, 4, .24, .24, .2, e, [H, D], .12)
    ebene(B, mp, n, e1, z0, sg.Polygon(rund(w1, h1, 10)), 'sd'); quader(B, mp, n, -w1 / 2 - .02, w1 / 2 + .02, e1 - .02, e1 + .16, z0 + 2.95, z0 + 3.35, H); quader(B, mp, n, -.24, .24, e1 - .02, e1 + .14, z0, z0 + 2.95, H); [fluegel(B, mp, n, k - .7, k + .7, z0, z0 + 2.9, e1 + .1) for k in (-1.05, 1.05)]
    strang(B, [P(p, 0, z) for p, z in rund(6.05, 6.63, 12, z0)], n, e - .15, e + .1, -.02, .2, H)
    for k in (-1, 1): [saeulchen(B, mp, n, k * (2.9 - .24 * i + .12), e - .2 * i + .1, z0, 3.75, .1) for i in (1, 2, 3)]
    for k, hh in ((0, 1.75), (-.95, 1.15), (.95, 1.15)): plastik(B, 'figur', *P(k, e1 + .06, 0)[:2], z0 + 3.33, hh, n, 'sd')          # Relief im Bogenfeld
    quader(B, mp, n, -.55, .55, -.1, .62, 8.75, 9.05, H); quader(B, mp, n, -.6, .6, -.1, .1, 9.05, 12., 'dq'); profil(B, mp, n, -.4, .4, [(-.05, 8.), (.1, 8.), (.55, 8.76), (-.05, 8.76)], H); plastik(B, 'figur', *P(0, .33, 0)[:2], 9.03, 2.4, n, 'sd'); quader(B, mp, n, -.55, .55, -.1, .68, 11.65, 12., H); B.f([P(0, .3, 13.1), P(-.55, .68, 12.), P(.55, .68, 12.)], H); [B.f([P(0, .3, 13.1), P(k * .55, .68, 12.), P(k * .55, -.1, 12.)], H) for k in (-1, 1)]
    for px, py in E(h):
        for n in ((np.sign(px - cx), 0), (0, np.sign(py - cy))): strebe_(B, px - (n[1] != 0) * np.sign(px - cx) * .65, py - (n[0] != 0) * np.sign(py - cy) * .65, n, 1.2, [(0, 6., 1.75), (6., 12.4, 1.2), (12.4, 27.2, .34)], D, H)
        aufsatz(B, px, py, cx, cy, zg + .48)
    B.prisma(E(h + .35), zg, zg + .5, H, H, H); r = 4.05; z1 = 44.2; O = B.ecke(cx, cy, r)[::-1]; ls = 2 * r * math.tan(pi / 8)
    B.zug(O, zg + .3, z1, D, lambda i, l: [*lam(l / 2, 31.9, 1.35, 6.2, 'b'), *bogen(l / 2, 31.9, 1.35, 6.2, .2), *bogen(l / 2, 31.9, 1.35, 6.2, .46), *auf(.16, 30.4, .32, 6.6, D), *auf(l - .16, 30.4, .32, 6.6, D)] + ([] if i % 2 else [q for p in (-.62, .62) for z in (0, 1) for q in tafel(l / 2 + p, 40.52 + z * 1.26, .92, .94)]))
    for i in range(8):         # Kämpferband zwischen den Bögen
        a_, b_ = np.array(O[i]), np.array(O[(i + 1) % 8]); t = _e(b_ - a_); n = np.array([-t[1], t[0]]); [quader(B, (a_ + b_) / 2, n, *sorted((k * 1.0, k * (ls / 2 + .04))), -.1, .13, 36.95, 37.25, H) for k in (-1, 1)]
    [sims(B, O, z, H, a_, h_) for z, a_, h_ in ((39.6, .26, .46), (43.55, .34, .5))]
    for i in range(8):          # Giebelkranz am Helmfuß, in den Hauptrichtungen Uhren darunter
        w = i * pi / 4; n = np.array([math.cos(w), math.sin(w)]); t = np.array([-n[1], n[0]]); c = np.array([cx, cy]) + n * (r + .06); b = ls / 2 + .02; g0, g1 = c - t * b, c + t * b
        g0, g1 = (g1, g0) if (-(g1 - g0)[1] * n[0] + (g1 - g0)[0] * n[1]) < 0 else (g0, g1); za = z1 + 3.9; B.wand(g0, g1, z1 - .5, za, D, auf(b, z1 + .35, .26, 2.1, 'dark') + [q for k in (-.5, .5) for q in auf(b + k, z1 + .35, .22, 1.1, 'dark')], [(0, 3.9), (b, 0), (2 * b, 3.9), (2 * b, 4.4), (0, 4.4)]); strang(B, [(*g0, z1 - .02), (*c, za + .02), (*g1, z1 - .02)], n, -.3, .2, -.06, .16, H); [B.f([(*(c + t * k * b), z1), (*c, za), (*(c - n * 2.5), za), (*(c + t * k * b * .5 - n * 1.6), z1)], 'kbr') for k in (-1, 1)]
        if i % 2 == 0: c = np.array([cx, cy]) + n * r; quader(B, c, n, -1.36, 1.36, -.1, .12, 40.3, 43.02, 'uhrg'); B.uhr((*(c + n * .12), 41.66), (*n, 0), 1.16, 'uhrg', True, 'uhrg')
    hf_ = lambda z: 4.0 * (69.3 - z) / (69.3 - z1) + .06; B.dreh(cx, cy, [(z1, hf_(z1)), (69.2, hf_(69.2))], 'kbr', 8); [B.leiste([(cx + q * math.cos(pi / 8 + i * pi / 4) / math.cos(pi / 8), cy + q * math.sin(pi / 8 + i * pi / 4) / math.cos(pi / 8), z) for z, q in ((z1, hf_(z1)), (69.2, hf_(69.2)))], .16, .12, 'kbr', (math.cos(pi / 8 + i * pi / 4), math.sin(pi / 8 + i * pi / 4), .16)) for i in range(8)]
    for i in range(8):          # Stehfalze der Kupferhaut
        w = i * pi / 4; n = np.array([math.cos(w), math.sin(w)]); t = np.array([-n[1], n[0]])
        for k in (-.5, 0, .5): B.leiste([(*(np.array([cx, cy]) + n * hf_(z) + t * k * hf_(z) * math.tan(pi / 8)), z) for z in (z1 + 2.5, 66.)], .06, .05, 'kbr', (*n, .16))
    B.fahne(cx, cy, 69., 2.6, 'gold', True); B.system()
_bau = bau
def bau(B):          # unbeleuchtete Fenster als dunkles Glas: das Fenstermaterial spiegelt im Betrachter sonst hellen Himmel, auf den Abendfotos sind sie fast schwarz
    _bau(B); N = B.net; w, g = N.mats.get('wn'), N.mat('glh'); N.m = [g if m == w and l == 0. else m for m, l in zip(N.m, N.lit)]
