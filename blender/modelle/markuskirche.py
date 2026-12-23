# Markuskirche (Hehl, 1902–06): Sandstein, neuromanisch-gotisch, Turm mit Kupferhelm; Grundriss/Höhen LGLN, Gliederung nach Fotos und Luftaufnahmen
# Kehlen enden genau in den Traufecken der Zwerchgiebel, Dächer haben geschlossene Untersichten, Gesimse laufen auf Gehrung um die Ecken.
from modell import *
import shapely.geometry as sg
KIRCHE = 1; BLICK = -2.05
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
def versatz_(P, cx, cy, f): return [(cx + (x - cx) * (1 + f), cy + (y - cy) * (1 + f)) for x, y in P]
def bau(B):
    B.system(0, 0, -pi / 4); u0, u1, vS, vN, zf = -14.8, 12.8, 8.2, -13.6, 27.4
    gross = lambda m, z, w, h: [*mass(m, z, w, h, 3, H, 'hi', .16, 'b'), *bogen(m, z, w, h, .35), *bogen(m, z, w, h, .62)]
    # Hauptdach und Giebel
    zS, zN = 16.2, 14.6; g_ = 21.8; sS = (zf - zS) / vS; vi = (zf - g_) / sS; GI = ((u0, -5.2), (5., u1)); L = vS - vN
    B.f([(u0, 0, zf), (u1, 0, zf), (u1, vS, zS), ((5. + u1) / 2, vi, g_), (5., vS, zS), (-5.2, vS, zS), ((u0 - 5.2) / 2, vi, g_), (u0, vS, zS)], S); B.f([(u1, vN - .45, zN - .42), (u0, vN - .45, zN - .42), (u0, 0, zf), (u1, 0, zf)], S); B.leiste([(u0, 0, zf), (u1, 0, zf)], .4, .16, S)
    B.wand((3., vS), (5.3, vS), 0, zS, D); B.leiste([(3., vS + .08, zS), (5., vS + .08, zS)], .2, .18, K, (0, 1, 0))          # Wandstück zwischen Turm und Ostgiebel
    B.wand((u0, vN), (u0, vS), 0, zf, D, [], [(0, zf - zN), (-vN, 0), (L, zf - zS), (L, zf), (0, zf)]); B.wand((u1, vS), (u1, vN), 0, zf, D, [], [(0, zf - zS), (vS, 0), (L, zf - zN), (L, zf), (0, zf)])
    for u, s in ((u0, -1), (u1, 1)): ortg(B, [(u, vS + .15, zS - .15 * sS), (u, 0, zf + .1), (u, vN - .5, zN - .46)], (s, 0))
    B.fahne(u1, 0, zf + .3, 2.2, 'iron', True); B.fahne(u0, 0, zf + .3, 1.6, 'iron', True)
    # Nordseite: drei Joche mit abgewalmten Zwerchdächern
    e = (u1 - u0) / 3; B.wand((u1, vN), (u0, vN), 0, zN, D, [*[t for i in range(3) for t in gross(e * (i + .5), 6.8, 5.2, 5.95) + [q for k in (-1.7, 0, 1.7) for q in fen(e * (i + .5) + k, 2., 1., 2.6, 'b', 1, 3, H) + bogen(e * (i + .5) + k, 2., 1., 2.6, .16)]], bogenfries(zN - 1.1, .3, u1 - u0 - .3, .8)]); sims(B, [(u1, vN), (u0, vN)], zN - .55, H, .36, .5, False)
    for i in range(3):
        c = u0 + e * (i + .5); a, b = c - e / 2, c + e / 2; g = 21.6; vk = -(zf - g) / ((zf - zN) / -vN); w = -9.2; B.f([(a, vN - .45, zN - .4), (c, w, g), (c, vk, g)], S); B.f([(b, vN - .45, zN - .4), (c, vk, g), (c, w, g)], S); B.f([(b, vN - .45, zN - .4), (a, vN - .45, zN - .4), (c, w, g)], S); B.leiste([(c, w, g), (c, vk, g)], .3, .12, S); [B.leiste([(x, vN - .45, zN - .4), (c, w, g)], .24, .1, S, (0, -1, 1)) for x in (a, b)]; B.gaube((c, -12.3, 17.), (0, -1), 1.1, 1., 1.4, 'holz', S); B.leiste([(b, vN - .45, zN - .46), (a, vN - .45, zN - .46)], .18, .16, 'blei', (0, -1, 0))
    for i in range(4): strebe_(B, u0 + e * i + (.7 if i == 0 else -.7 if i == 3 else 0), vN, (0, -1), 1.3, [(0, 6., 1.7), (6., 11.6, 1.1)], D, H)
    # Südseite: zwei Zwerchgiebel, dazwischen der Turm
    for a, b in GI:
        c = (a + b) / 2; l = b - a; g = g_; zz = zS; B.giebel((a, vS), (b, vS), 0, zz, g, D, [*[q for k in (-2.4, -.8, .8, 2.4) for q in fen(l / 2 + k * .85, 6.8, .95, 3.4, 'b', 1, 3, H, 'hi') + bogen(l / 2 + k * .85, 6.8, .95, 3.4, .14)], *rose(l / 2, 13.6, 3.7, 10, H), *bogen(l / 2, 6.6, 4.6, 9.7, .3), *fen(l / 2 - 1.2, 2.2, 1., 2.4, 'b', 1, 2, H), *fen(l / 2 + 1.2, 2.2, 1., 2.4, 'b', 1, 2, H), *auf(l / 2, 18.4, .6, 1.4, 'dark', 'b')])
        [B.f([(x, vS, zz), (c, vS, g), (c, vi, g)], S) for x in (a, b)]; B.leiste([(c, vS, g), (c, vi, g)], .3, .12, S); [B.leiste([(x, vS, zz), (c, vi, g)], .28, .05, 'blei', (k * .5, .5, 1)) for x, k in ((a, 1), (b, -1))]; ortg(B, [(a - .1, vS, zz - .12), (c, vS, g + .1), (b + .1, vS, zz - .12)], (0, 1))
    for x in (u0 + .56, 5.56): pfeiler(B, (x, vS), (0, 1), 1.1, [(0, 6., 1.5), (6., 11.6, 1.)])
    # ---- Westbau mit Hauptportal ----
    a, b, x = -6.4, 5., -19.2; m = (a + b) / 2; l = b - a; B.giebel((x, a), (x, b), 0, 14.4, 22.4, D, [*[q for v in (-2.75, 2.75) for q in auf(l / 2 + v, 6.9, .55, 3.4, H)], ges(6.6, l / 2 - 3.2, l / 2 + 3.2), *[ges(10.3, *q) for q in ((1.1, l / 2 - 3.1), (l / 2 + 3.1, l - 1.1))], *[q for k in (-3.35, 3.35) for q in fen(l / 2 + k, 1.9, 1.25, 2.8, 'b', 3, 5, H) + bogen(l / 2 + k, 1.9, 1.25, 2.8, .3)], *fen(l / 2, 17.6, .75, 1.7, 'b', 1, 2, H), *bogen(l / 2, 17.6, .75, 1.7, .2), *[q for k in (-1.9, 1.9) for q in auf(l / 2 + k, 16., .24, 1.2, 'dark')]])
    B.wand((u0 + .1, a), (x, a), 0, 14.4, D); B.wand((x, b), (u0 + .1, b), 0, 14.4, D, tuer(2.2, .2, 1.6, 3.1, 'b', 'holz')); sims(B, [(u0, a), (x + .1, a)], 13.95, H, .3, .5, False); sims(B, [(x + .1, b), (u0, b)], 13.95, H, .3, .5, False)
    for z in (1.2, 6.): R = [(u1, -6.6), (u1, vN), (u0, vN), (u0, a), (x, a), (x, b), (u0, b), (u0, vS), (-6., vS)]; [sims(B, q, z, H, .22, .44, False) for q in ([R[:6], R[7:]] if z < 2 else [R])]; sims(B, [(3.1, vS), (u1, vS), (u1, 6.6)], z, H, .22, .44, False)
    sw = 8. / (l / 2); [B.f([(x + .05, m + k * (l / 2 + .3), 14.4 - .3 * sw), (x + .05, m, 22.4), (u0, m, 22.4), (u0, m + k * (l / 2 + .3), 14.4 - .3 * sw)], S) for k in (-1, 1)]; ortg(B, [(x, a - .4, 14.4 - .4 * sw), (x, m, 22.5), (x, b + .4, 14.4 - .4 * sw)], (-1, 0)); B.leiste([(x, m, 22.4), (u0, m, 22.4)], .3, .12, S); B.fahne(x, m, 22.6, 1.4, 'iron', True)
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
    O = B.ecke(-19.4, -11.2, 2.3)[::-1]; B.zug(O, 0, 7.6, D, lambda i, q: fen(q / 2, 2.6, .8, 3., 'b', 1, 3, H)); [sims(B, O, z, H, a_, .4) for z, a_ in ((1., .2), (7.2, .32))]; helm(B, B.ecke(-19.4, -11.2, 2.3), 7.55, (-19.4, -11.2, 13.), S, .42); B.kasten(-19.4, -12.4, 0, 4.8, 3.4, 6.2, D); B.f([(-19.4, -12.75, 6.1), (-14.6, -12.75, 6.1), (-14.6, -9., 9.2), (-19.4, -9., 9.2)], S); B.f([(-19.4, -12.75, 6.1), (-14.6, -12.75, 6.1), (-14.6, -9., 6.1), (-19.4, -9., 6.1)], H); [B.f([(u_, -12.75, 6.1), (u_, -9., 9.2), (u_, -9., 6.1)], D) for u_ in (-19.35, -14.62)]; B.kasten(-19.4, -9.05, 0, 4.8, .3, 9.2, D)
    # offene Bogenhalle neben dem Hauptportal
    q = [(-19.4, 5.), (-19.4, 9.3), (-14.7, 9.3)]; [B.loch(q[i], q[i + 1], 0, [(0, 0), (w_, 0), (w_, 5.2), (0, 5.2)], [oeff(w_ / 2, 0, 2.7, 4., 'b')], .5, D) for i, w_ in ((0, 4.3), (1, 4.7))]; B.kasten(-15.2, 8.05, 0, .5, 1.25, 5.2, D); B.kasten(-19.7, 4.9, 0, 5.1, 4.7, .16, 'pave'); Q = [(-19.4, 9.3), (-14.7, 9.3), (-14.7, 4.9), (-19.4, 4.9)]; helm(B, Q, 5.15, (-17.1, 7.1, 10.2), S, .5); sims(B, [(-19.4, 4.9), (-19.4, 9.3), (-14.7, 9.3)], 4.85, H, .26, .36, False)
    for p_, u_ in (((-19.4, 7.15), (0, 1)), ((-17.05, 9.3), (1, 0))): strang(B, [(p_[0] + u_[0] * h_, p_[1] + u_[1] * h_, z_) for h_, z_ in rund(3., 4.15, 9)], (-u_[1], u_[0]), -.2, .1, -.02, .2, H)
    # ---- Chor ----
    CH = [(u1, 6.6), (17., 6.6), (21., 3.), (21., -3.), (17., -6.6), (u1, -6.6)]; zc = 14.4; B.zug(CH, 0, zc, D, lambda i, q: [bogenfries(zc - 1., .2, q - .2, .7), *mass(q / 2, 6.4, 2.1, 6., 2, H, 'hi', .13, 'b'), *bogen(q / 2, 6.4, 2.1, 6., .35), *fen(q / 2, 2.4, .8, 2., 'b', 1, 2, H)], False); [sims(B, CH, z, H, a_, .42, False) for z, a_ in ((1.2, .2), (5.5, .2), (zc - .5, .34))]
    sp = (15.4, 0, 22.4); Q = [(*(np.array(p) + (np.array(p) - [15.4, 0]) / math.dist(p, (15.4, 0)) * .45), zc - .3) for p in CH]; B.f([(*p[:2], zc - .38) for p in Q], H); Q[0], Q[-1] = (u1, 7.1, zc - .3), (u1, -7.1, zc - .3); [B.f(q, S) for q in ([Q[0], Q[1], sp], [Q[0], sp, (u1, 0, 22.4)], [Q[4], Q[5], sp], [Q[5], (u1, 0, 22.4), sp])]; [B.f([Q[i], Q[i + 1], sp], S) for i in (1, 2, 3)]; [B.leiste([Q[i], sp], .26, .1, S, (1, 0, 1)) for i in range(1, 5)]
    for p in CH[1:-1]: strebe_(B, *p, np.array(p) - [15., 0], .95, [(0, 5.6, 1.4), (5.6, 10.6, .95)], D, H)
    O = B.ecke(20.4, 7.6, 3.4)[::-1]; B.zug(O, 0, 4.8, D, lambda i, q: fen(q / 2, 1.8, .9, 2., 'b', 2, 2, H) + bogen(q / 2, 1.8, .9, 2., .2)); [sims(B, O, z, H, a_, .4) for z, a_ in ((1., .2), (4.45, .32))]; helm(B, B.ecke(20.4, 7.6, 3.4), 4.8, (20.4, 7.6, 7.8), S, .42)
    SK = [(24.6, -6.), (25.4, -9.), (24., -12.4), (16., -12.6), (13., -12.6), (13., -6.), (17, -5.4)]; B.zug(SK, 0, 5.8, D, lambda i, q: [*([t for t in reihe(max(1, int(q / 2.6)), 1.9, 1., 2.4, 'b', .6, nx=2, nz=3, r=H)(q)])] if i < 4 else []); [sims(B, SK, z, H, a_, .4) for z, a_ in ((1., .2), (5.3, .3))]; c = (19., -9.2, 9.2); P = [(24.9, -5.8, 5.6), (25.9, -9., 5.6), (24.3, -12.9, 5.6), (13., -13., 5.6), (13., -5.8, 5.6)]; B.f([(*p[:2], 5.5) for p in P], H); B.f([P[0], c, P[1]], S); B.f([P[1], c, P[2]], S); B.f([P[2], c, (15., -9.2, 9.2), P[3]], S); B.f([P[3], (15., -9.2, 9.2), P[4]], S); B.f([P[4], (15., -9.2, 9.2), c, P[0]], S)
    t0 = (12.95, 9.45); B.dreh(*t0, [(0, 1.5), (1., 1.5), (1.1, 1.35), (10.2, 1.35), (10.4, 1.6), (10.8, 1.6)], D); B.dreh(*t0, [(10.75, 1.3), (10.75, 1.7), (11.6, 1.3), (12.6, .8), (13.8, .04)], K)
    for z, w in ((3., 1.), (6., 1.6), (8., .6)): n_ = (math.cos(w), math.sin(w)); p = np.array(t0) + np.array(n_) * 1.35; quader(B, p, n_, -.26, .26, -.3, .07, z - .12, z + 1.5, H); quader(B, p, n_, -.13, .13, -.3, .1, z, z + 1.35, 'dark')          # Schlitzfenster
    # ---- Turm ----
    cx, cy, h = -1.6, 11.6, 4.8; E = lambda q: [(cx - q, cy + q), (cx + q, cy + q), (cx + q, cy - q), (cx - q, cy - q)]; zg = 29.6
    def tw(i, l):
        m = l / 2; t = [bogenfries(zg - 1.3, .2, l - .2, .8)] + [q for k in (-1.1, 1.1) for q in fen(m + k, 24.2, 1., 3.2, 'b', 1, 3, H, 'dim') + bogen(m + k, 24.2, 1., 3.2, .2)] + fen(m, 18.2, .8, 3., 'b', 1, 3, H) + bogen(m, 18.2, .8, 3., .2)
        return t + ([q for j in range(6) for q in auf(m + (j - 2.5) * 1.05, 13.5, .72, .85, 'sd') + auf(m + (j - 2.5) * 1.05, 13.6, .5, .65, 'rk')] if i == 0 else [*fen(m, 8., 1., 4., 'b', 1, 4, H), *bogen(m, 8., 1., 4., .25)])
    B.zug(E(h), 0, zg, D, tw); [sims(B, E(h), z, H, a_, .44) for z, a_ in ((1.2, .22), (6., .22), (15., .24), (22.6, .24), (zg - .3, .3))]
    # Südportal am Turm: gestufter Rundbogen mit Bogenfeld und zwei Türen, darüber Figur unter Baldachin
    mp = (cx, cy + h); n = (0, 1); e = 1.15; z0 = .3; b = 3.5; zo = 7.7; P = lambda q, d, z: (cx + q, cy + h + d, z)
    ebene(B, mp, n, e, z0, sg.box(-b, 0, b, zo - z0).difference(sg.Polygon(rund(5.8, 6.5, 12))), D); [B.f([P(k * b, -.1, 0), P(k * b, e, 0), P(k * b, e, zo), P(k * b, -.1, zo)], D) for k in (-1, 1)]; quader(B, mp, n, -b, b, -.2, e, zo - .02, zo + .1, H); profil(B, mp, n, -b - .1, b + .1, [(-.1, zo - .1), (e + .22, zo - .1), (e + .22, zo + .14), (-.1, zo + .75)], H)
    quader(B, mp, n, -b, b, -.3, e - .02, 0, z0, H); [quader(B, mp, n, -b, b, -.3, e + .35 * (i + 1), 0, z0 - .13 * (i + 1), H) for i in range(2)]; w1, h1, e1 = portal(B, mp, n, z0, 5.8, 6.5, 4, .24, .24, .2, e, [H, D], .12)
    ebene(B, mp, n, e1, z0, sg.Polygon(rund(w1, h1, 10)), 'sd'); quader(B, mp, n, -w1 / 2 - .02, w1 / 2 + .02, e1 - .02, e1 + .16, z0 + 2.95, z0 + 3.35, H); quader(B, mp, n, -.24, .24, e1 - .02, e1 + .14, z0, z0 + 2.95, H); [fluegel(B, mp, n, k - .7, k + .7, z0, z0 + 2.9, e1 + .1) for k in (-1.05, 1.05)]
    strang(B, [P(p, 0, z) for p, z in rund(6.05, 6.63, 12, z0)], n, e - .15, e + .1, -.02, .2, H)
    for k in (-1, 1): [saeulchen(B, mp, n, k * (2.9 - .24 * i + .12), e - .2 * i + .1, z0, 3.75, .1) for i in (1, 2, 3)]
    for k, hh in ((0, 1.75), (-.95, 1.15), (.95, 1.15)): plastik(B, 'figur', *P(k, e1 + .06, 0)[:2], z0 + 3.33, hh, n, 'sd')          # Relief im Bogenfeld
    quader(B, mp, n, -.55, .55, -.1, .62, 8.75, 9.05, H); profil(B, mp, n, -.4, .4, [(-.05, 8.), (.1, 8.), (.55, 8.76), (-.05, 8.76)], H); plastik(B, 'figur', *P(0, .33, 0)[:2], 9.03, 2.4, n, 'sd'); quader(B, mp, n, -.55, .55, -.1, .68, 11.65, 12., H); B.f([P(0, .3, 13.1), P(-.55, .68, 12.), P(.55, .68, 12.)], H); [B.f([P(0, .3, 13.1), P(k * .55, .68, 12.), P(k * .55, -.1, 12.)], H) for k in (-1, 1)]
    for px, py in E(h):
        for n in ((np.sign(px - cx), 0), (0, np.sign(py - cy))): strebe_(B, px - (n[1] != 0) * np.sign(px - cx) * .65, py - (n[0] != 0) * np.sign(py - cy) * .65, n, 1.2, [(0, 6., 1.7), (6., 15., 1.2), (15., 23.6, .7)], D, H)
        fiale(B, px - np.sign(px - cx) * .6, py - np.sign(py - cy) * .6, zg, 1.3, 5.2, H)
    B.prisma(E(h + .35), zg, zg + .5, H, H, H); r = 3.75; z1 = 44.4
    O = B.ecke(cx, cy, r)[::-1]; B.zug(O, zg, z1, D, lambda i, l: [*lam(l / 2, 32., 1.5, 4.9, 'b'), *bogen(l / 2, 32., 1.5, 4.9, .25), *auf(.14, 31.4, .3, 12.8, H), *auf(l - .14, 31.4, .3, 12.8, H), *([*lam(l / 2, 39., .7, 2.6, 'b')] if i % 2 else [])]); [sims(B, O, z, H, a_, .4) for z, a_ in ((31.2, .14), (37.7, .22))]
    for i in range(8): w = pi / 8 + i * pi / 4; f_ = 1 / math.cos(pi / 8) * (r + .1); B.dreh(cx + f_ * math.cos(w), cy + f_ * math.sin(w), [(zg + .3, .44), (31.3, .44), (31.5, .4), (36.4, .36), (36.7, .5), (37.2, .5)], H, 8)
    for i in range(8):          # Giebelkranz, in den Hauptrichtungen Uhr
        w = i * pi / 4; n = np.array([math.cos(w), math.sin(w)]); t = np.array([-n[1], n[0]]); c = np.array([cx, cy]) + n * (r + .12); b = 1.612; g0, g1 = c - t * b, c + t * b; g0, g1 = (g0, g1) if np.cross(np.array([*(g1 - g0), 0]), [0, 0, 1.])[:2] @ n < 0 else (g1, g0)
        g0, g1 = (g1, g0) if (-(g1 - g0)[1] * n[0] + (g1 - g0)[0] * n[1]) < 0 else (g0, g1); B.wand(g0, g1, z1 - 3.2, z1 + 2.6, D, auf(b, 4.1 + z1 - 3.2, .3, 1., 'dark', 'b') + ([] if i % 2 == 0 else [q for p in (-.5, .5) for z in (0, 1) for q in auf(b + p, z1 - 2.15 + z * .98, .84, .84, 'rk')]), [(0, 2.6), (b, 0), (2 * b, 2.6), (2 * b, 5.8), (0, 5.8)]); strang(B, [(*g0, z1 - .05), (*c, z1 + 2.7), (*g1, z1 - .05)], n, -.3, .24, -.06, .16, K); [B.f([(*(c + t * k * b), z1), (*c, z1 + 2.7), (*(c - n * 2.6), z1 + 2.7), (*(c + t * k * b * .5 - n * 1.6), z1)][::q], 'hb') for k in (-1, 1) for q in (1,)]
        if i % 2 == 0: quader(B, c, n, -1.32, 1.32, -.1, .1, z1 - 2.6, z1, 'uhrg'); B.uhr((*(c + n * .1), z1 - 1.3), (*n, 0), 1.12, 'uhrg', True, 'uhrg')
        else: pass
    sims(B, versatz_(O, cx, cy, .12 / r), z1 - 2.95, H, .2, .36)
    B.dreh(cx, cy, [(z1, r + .25), (z1 + .4, r + .2), (z1 + 6, 2.75), (69.2, .12)], 'kbr', 8); [B.leiste([(cx + q * math.cos(pi / 8 + i * pi / 4) / math.cos(pi / 8), cy + q * math.sin(pi / 8 + i * pi / 4) / math.cos(pi / 8), z) for z, q in ((z1 + .4, r + .2), (z1 + 6, 2.75), (69.2, .12))], .16, .12, 'kbr', (math.cos(pi / 8 + i * pi / 4), math.sin(pi / 8 + i * pi / 4), .2)) for i in range(8)]
    B.fahne(cx, cy, 69., 2.6, 'gold', True); B.system()
