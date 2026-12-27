# Schloss Marienburg (C. W. Hase, E. Oppler, 1858–1867): Grundriss OSM (Umriss, Innenhof), Höhen aus vier Fotos eingemessen (Wikimedia Commons: Luftbilder S, SO, N, Fernblick SSO)
# z = 0 ist der Garten im Süden und Osten; Hof, Zwinger und Südterrasse liegen auf E
from modell import *
import shapely.geometry as sg, shapely.ops as so
BLICK = -1.15
E = 3.2
D, H, V, S, R, G, Z, P_ = 'stm', 'st', 'sd', 'sl', 'rot', 'holz', 'hs', 'pave'      # Bruchstein, Werkstein, glatter Werkstein für dünne Teile, Schiefer, Fensterrot, Holz, roter Bruchstein der Terrassen, Pflaster
BL, T_ = 'blei', 'sl'      # Blech und Hohlpfannen, setzt bau() (auf der Karte Ersatzfarben)
# ---- Helfer ----
def versatz(pts, d, zu=True):
    P = [np.array(p, float) for p in pts]; n = len(P); r = []
    for i in range(n):
        N = []
        for a, b in (((i - 1) % n, i), (i, (i + 1) % n)):
            if not zu and (b == 0 or a == n - 1): continue
            u = P[b] - P[a]; u /= np.linalg.norm(u); N.append(np.array([-u[1], u[0]]))
        if len(N) == 1: r.append(tuple(P[i] + N[0] * d))
        else: m = N[0] + N[1]; r.append(tuple(P[i] + m / max(m @ m, .4) * 2 * d))
    return r
def sims(B, pts, z, k=1., mat=H, zu=True, prof=None):      # umlaufendes Gesims
    prof = prof or [(-.05, -.2), (.09, -.15), (.2, .03), (.22, .14), (-.05, .26)]; Q = [versatz(pts, a * k, zu) for a, _ in prof]; n = len(pts)
    for i in range(n if zu else n - 1):
        j = (i + 1) % n
        for (A, (_, p)), (C, (_, q)) in zip(zip(Q, prof), zip(Q[1:], prof[1:])): B.f([(*A[i], z + p * k), (*A[j], z + p * k), (*C[j], z + q * k), (*C[i], z + q * k)], mat)
    if not zu:
        for e, w in ((0, 1), (n - 1, -1)): B.f([(*A[e], z + p * k) for A, (_, p) in zip(Q, prof)][::w], mat)
def zinnen(B, pts, z, zu=True, aus=.06, d=.42, s=.45, h=1.05, t=1.25, mat=H, frei=()):       # Zinnenkranz: Brüstung s, Zinnen bis h
    q = versatz(pts, aus, zu); q = q + q[:1] if zu else q
    for i, (a, b) in enumerate(zip(q, q[1:])):
        if i in frei: continue
        L = math.dist(a, b); n = max(1, round(L / t)); e = L / n; P = [(0, 0), (L, 0), (L, s)]
        for k in range(n)[::-1]: m = e * (k + .5); w = e * .3; P += [(m + w, s), (m + w, h), (m - w, h), (m - w, s)]
        B.loch(a, b, z, P + [(0, s)], [], d, mat)
def fries(z, u0, u1, w=.75, h=.5, mat=H):      # Spitzbogenfries als Band
    n = max(1, round((u1 - u0) / w)); e = (u1 - u0) / n; P = [(u1, z + h), (u0, z + h), (u0, z)]
    for i in range(n): a = u0 + e * i; P += [(a + e * .14, z), (a + e * .2, z + h * .42), (a + e * .5, z + h * .68), (a + e * .8, z + h * .42), (a + e * .86, z)]
    return [{'c': mat, 's': [{'p': P + [(u1, z)]}]}]
def konsolen(B, pts, z, h, aus, b=.34, t=.85, mat=H, zu=True):     # Kragsteine unter einem vorstehenden Geschoss
    q = list(pts) + (list(pts[:1]) if zu else [])
    for a, b_ in zip(q, q[1:]):
        a, b_ = np.array(a, float), np.array(b_, float); L = np.linalg.norm(b_ - a); u = (b_ - a) / L; n = np.array([-u[1], u[0]]); m = max(1, round(L / t))
        for i in range(m):
            c = a + u * L * (i + .5) / m; K = lambda s, e, zz: (*(c + u * s * b / 2 + n * e), zz)
            B.f([K(-1, .02, z - h), K(1, .02, z - h), K(1, aus, z - h * .35), K(-1, aus, z - h * .35)], mat); B.f([K(-1, aus, z - h * .35), K(1, aus, z - h * .35), K(1, aus, z), K(-1, aus, z)], mat)
            for s in (1, -1): B.f([K(s, -.05, z - h), K(s, .02, z - h), K(s, aus, z - h * .35), K(s, aus, z), K(s, -.05, z)], mat)
def scheibe(B, a, b, z0, P, d, mat, teile=(), rand=None, seit=True):       # Giebelscheibe: Umriss P [(u, z)…] von unten links über unten rechts, Dicke d nach innen
    a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; n = np.array([-u[1], u[0]]); zt = max(z for _, z in P); B.wand(a, b, z0, zt, mat, teile, [(x, zt - z) for x, z in P])
    B.platte((*(a - n * d), 0), (*u, 0), (0, 0, 1), sg.Polygon(P), mat); Q = lambda p, e: (*(a + u * p[0] + n * e), p[1])
    for p, q in zip(P[1:], P[2:] + P[:1]):
        if not seit and abs(p[0] - q[0]) < .01 and min(abs(p[0]), abs(p[0] - L)) < .01: continue
        B.f([Q(p, 0), Q(q, 0), Q(q, -d), Q(p, -d)], rand or mat)
def stufen(L, zt, zf, n, z0, w=None):     # Umriss eines Treppengiebels
    w = w or L * .16; e = (L - w) / 2 / n; h = (zf - zt) / n; P = [(0, z0), (L, z0)]
    r = [(L, zt)]
    for i in range(1, n + 1): r += [(L - e * i, zt + h * (i - 1)), (L - e * i, zt + h * i)]
    return P + r + [(L - x, z) for x, z in r[::-1]]
def spitz(u, z, w, h, k=6):    # Spitzbogen, von unten links über unten rechts
    return [(u + x, z + y) for x, y in _bo_(w, h, k)]
def _bo_(w, h, k=6): r = w * .95; zc = h - math.sqrt(r * r - (r - w / 2) ** 2); t = math.acos((r - w / 2) / r); A = [(-r + w / 2 + r * math.cos(t * i / k), zc + r * math.sin(t * i / k)) for i in range(k + 1)]; return [(-w / 2, 0), (w / 2, 0)] + A + [(-x, y) for x, y in A[::-1][1:]]
def torwand(B, a, b, z0, z1, mat, tore, teile=(), giebel=None):       # Wand mit offenen Spitzbogentoren, die bis z0 reichen: tore [(u, w, h)…]
    L = math.dist(a, b); o = giebel or [(0, z1), (L, z1)]; zt = max(z for _, z in o); P = [(x, zt - z) for x, z in o] + [(L, zt - z0)]
    for u, w, h in sorted(tore, reverse=True): q = _bo_(w, h); P += [(u + x, zt - z0 - y) for x, y in q[1:] + q[:1]]
    B.wand(a, b, z0, zt, mat, teile, P + [(0, zt - z0)])
def tunnel(B, a, b, z, w, h, mat, bogen=True):        # Gewölbe zwischen zwei Toren (Mitten a, b)
    a, b = np.array(a, float), np.array(b, float); d = (a - b) / math.dist(a, b); u = np.array([d[1], -d[0]]); q = _bo_(w, h); q = q[1:] + q[:1]
    for p, r in zip(q, q[1:]): B.f([(*(a + u * p[0]), z + p[1]), (*(a + u * r[0]), z + r[1]), (*(b + u * r[0]), z + r[1]), (*(b + u * p[0]), z + p[1])], mat)
    B.f([(*(a + u * q[-1][0]), z + .02), (*(a + u * q[0][0]), z + .02), (*(b + u * q[0][0]), z + .02), (*(b + u * q[-1][0]), z + .02)], P_)
    if bogen:
        for m, s in ((a, 1), (b, -1)): n = d * s; bring(B, m, m + np.array([n[1], -n[0]]), 0, z, w, h, 'g', 0., .34, 0., .1, H, 6)
def kreuz(u, z, w=1.3, h=2.45, nx=2, lit=None, tafel=False, art='r'):       # Steinkreuzfenster, wahlweise mit Maßwerktafel darüber
    if not tafel: return fen(u, z, w, h, art, nx, 2, R, lit)
    q = fen(u, z, w, h - .62, 'r', nx, 2, R, lit) + auf(u, z + h - .54, w + .2, .62, H) + auf(u, z + h - .48, w, .5, 'dq'); a, c = z + h - .48, z + h + .02
    for k in (-1, 1):
        x = u + k * w * .25; e = w * .22
        for s in (1, -1): q.append({'c': H, 's': [{'p': [(x - s * e - .05, a), (x - s * e + .05, a), (x + s * e + .05, c), (x + s * e - .05, c)]}]})
    return q
def paar(u, z, w=.62, h=1.7, e=.85, art='b', lit=None, r=R): w = max(w, .57) if w >= .5 else w; e = max(e, w + .2) if w > .5 else e; return [x for k in (-.5, .5) for x in fen(u + k * e, z, w, h, art, 1, 2, r, lit)]
def lanz(u, z, w, h, lit=None, r=R): return fen(u, z, w, h, 'g', 1, max(1, round(h / 1.1)), r, lit)
def keg(B, x, y, prof, mat=S, spitze=1.6, kugel='gold', n=0, fahne=True):      # Helm mit Knauf und Wetterfahne
    B.dreh(x, y, prof, mat, n); z = prof[-1][0]; r = max(.05, prof[-1][1]); B.dreh(x, y, [(z - .5, r + .06), (z + .1, .09), (z + .35, .05)], 'cu', 6); B.dreh(x, y, [(z + .3, .04), (z + .42, .2), (z + .56, .24), (z + .7, .2), (z + .82, .04)], kugel, 8); B.stab((x, y, z + .7), (x, y, z + .8 + spitze), .035, 'iron', 5)
    if fahne: B.kasten(x - .02, y - .5, z + .45 + spitze, .04, .62, .28, 'gold')
def nah(a, b, e): return abs((a - b + pi) % (2 * pi) - pi) < e
def hgaube(B, x, y, z, b=1.55, n=(0, 1), h=1.55, t=2.3, spitze=2.1):        # Dachhäuschen aus rotem Holz mit geschweifter Haube
    n = np.array(n, float); u = np.array([n[1], -n[0]]); Q = lambda k, e: tuple(np.array([x, y]) + u * k * b / 2 - n * e); B.wand(Q(-1, 0), Q(1, 0), z, z + h, G, [fen(b / 2, z + .3, b * .74, h - .55, 'r', 2, 1, R)])
    for p, q in ((Q(1, 0), Q(1, t)), (Q(-1, t), Q(-1, 0)), (Q(1, t), Q(-1, t))): B.f([(*p, z), (*q, z), (*q, z + h), (*p, z + h)], G)
    c = np.array([x, y]) - n * b * .5; B.system_ = None; e = b * .5; zz = z + h
    B.dreh(c[0], c[1], [(zz - .06, e - .12), (zz - .05, e + .33), (zz + .3, e * .92), (zz + spitze * .38, e * .5), (zz + spitze * .7, e * .2), (zz + spitze, .04)], S, 4, None if abs(n[0] * n[1]) < 1e-6 else math.atan2(n[1], n[0]) + pi / 4)
    for k in range(4): a = math.atan2(n[1], n[0]) + pi / 4 + k * pi / 2; f = math.sqrt(2); B.leiste([(c[0] + q * f * math.cos(a), c[1] + q * f * math.sin(a), zq + .02) for zq, q in ((zz - .03, e + .33), (zz + .3, e * .92), (zz + spitze * .38, e * .5), (zz + spitze * .7, e * .2), (zz + spitze, .04))], .11, .05, BL, (math.cos(a), math.sin(a), .8))
    B.stab((*c, zz + spitze - .1), (*c, zz + spitze + .75), .04, 'cu', 5); B.dreh(c[0], c[1], [(zz + spitze + .3, .03), (zz + spitze + .4, .13), (zz + spitze + .5, .03)], 'cu', 6)
def steingaube(B, x, y, z, n=(0, 1), b=1.7, h=2., hg=1.6, t=2.6, mat=H):        # steinernes Zwerchhaus mit spitzem Giebel
    n = np.array(n, float); u = np.array([n[1], -n[0]]); Q = lambda k, e: tuple(np.array([x, y]) + u * k * b / 2 - n * e); a, c = Q(-1, 0), Q(1, 0); scheibe(B, a, c, z, [(0, z), (b, z), (b, z + h), (b / 2, z + h + hg + .25), (0, z + h)], .22, mat, [paar(b / 2, z + .35, .5, h - .5, .66, 'r')])
    for p, q in ((Q(.96, .1), Q(.96, t)), (Q(-.96, t), Q(-.96, .1))): B.f([(*p, z), (*q, z), (*q, z + h - .1), (*p, z + h - .1)], mat)
    for k in (1, -1): B.f([(*Q(k * 1.12, .2), z + h - .2), (*Q(k * 1.12, t + 1.5), z + h - .2), (*Q(0, t + 1.5), z + h + hg), (*Q(0, .2), z + h + hg)], S)
    B.kasten(*(np.array([x, y]) - n * .11 - .14), z + h + hg + .1, .28, .28, .7, mat)
def dachluke(B, x, y, z, n, b=.75): B.gaube((x, y, z), n, b, .3, 1.1, BL, BL, [[{'c': 'wn off r:blei', 's': [{'p': [(b * .25, z + .08), (b * .75, z + .08), (b * .5, z + .5)]}]}]])
def dach(B, *pts, mat=None): B.f(list(pts), mat or T_)
# ---- Bauteile für die Nahansicht ----
_mo = __import__('modell')
def anbringen(B):       # Wandteile dürfen räumliche Stücke mitbringen ('3d': f(B, a, b)); Gesimse enden vor Öffnungen
    alt = B.wand0 = B.wand
    def wand(a, b, z0, z1, mat, teile=(), form=None):
        L = math.dist(a, b); T = []; rau = []; aus = []
        def fl(t):
            if callable(t): fl(t(L))
            elif isinstance(t, dict): T.append(t)
            else: [fl(x) for x in t]
        fl(teile); off = [sg.Polygon(t['s'][0]['p']).bounds for t in T if t['c'][:2] in ('wn', 'lv')]
        for t in T:
            if '3d' in t: rau.append(t['3d'])
            elif 'ges' in t:
                z = t['ges']; g = sg.LineString([(t['u0'], z), (t['u1'], z)])
                for x0, y0, x1, y1 in off:
                    if y0 - .2 < z < y1 + .25: g = g.difference(sg.box(x0 - .24, z - 1, x1 + .24, z + 1))
                for s in (g.geoms if hasattr(g, 'geoms') else [g]):
                    if s.length > .15: x0, _, x1, _ = s.bounds; aus += [{'c': H, 's': [{'p': [(x0, z - .05), (x1, z - .05), (x1, z + .04), (x0, z + .04)]}]}, {'c': 'dt', 'ges': 1, 's': [{'z': False, 'p': [(x0, z), (x1, z)]}]}]
            else: aus.append(t)
        r = alt(a, b, z0, z1, mat, aus, form); [f(B, a, b) for f in rau]; return r
    B.wand = wand; alt_f, alt_d = B.f, B.dreh
    def f(pts, mat, lit=0.): return alt_f(pts, mat, lit) if B.karte or mat not in ('sl', 'sf') else schiefer(B, pts, mat, alt_f)
    def dreh(x, y, prof, mat, n=0, dreh=None, lit=0.): return alt_d(x, y, prof, mat, n, dreh, lit) if B.karte or mat not in ('sl', 'sf') else kegel(B, x, y, prof, mat, n, dreh)
    B.f, B.dreh = f, dreh
KA, LG = 1.5, 1.5 / 11      # Kachel des Schieferbilds: 11 Reihen auf 1,5 m
def schiefer(B, pts, mat, alt):       # Dachfläche in Bahnen zu 5 Reihen, jede Bahn seitlich versetzt: Reihen laufen durch, das Bild wiederholt sich nicht sichtbar
    P = np.array([B.T(p) for p in pts], float); n = sum(np.cross(P[k] - P[0], P[k + 1] - P[0]) for k in range(1, len(P) - 1)); l = np.linalg.norm(n)
    if l < .5 or abs(n[2]) / l > .97 or abs(n[2]) / l < .08: return alt(pts, mat)
    n = n / l * np.sign(n[2]); T = np.array([n[1], -n[0], 0.]); T /= np.linalg.norm(T); Bi = np.cross(n, T); T, Bi = (T, Bi) if Bi[2] > 0 else (-T, -Bi); o = P[0]; G = sg.Polygon(np.stack([(P - o) @ T, (P - o) @ Bi], 1)); G = G if G.is_valid else G.buffer(0)
    x0, y0, x1, y1 = G.bounds; h = 5 * LG; rn = np.random.default_rng(int(abs(o[0] * 7 + o[1] * 13)) % 9973); nx = max(1, round((x1 - x0) / 2.6)); ex = (x1 - x0) / nx; tri_ = __import__('bau').tri
    for j in range(math.ceil((y1 - y0) / h - 1e-6)):
        ya = y0 + j * h; du, dv = rn.uniform(0, KA), LG * rn.integers(0, 11)
        for i in range(nx):
            c = x0 + ex * i; Z_ = G.intersection(sg.box(c, ya, c + ex, ya + h)); ku = du + (c - x0) % KA - c
            for g in (Z_.geoms if hasattr(Z_, 'geoms') else [Z_]):
                if g.geom_type != 'Polygon' or g.area < 2e-4: continue
                for V_, F_, _ in tri_(g):
                    for t in F_: k = [V_[q] for q in t]; ar = sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(k, k[1:] + k[:1])); k = k[::-1] if ar < 0 else k; B.net.face([o + T * p[0] + Bi * p[1] for p in k], mat, [(p[0] + ku, p[1] - ya + dv) for p in k], 0., True)
def kegel(B, x, y, prof, mat, n=0, dreh=None):       # Helm: je Bahn eine ganze Zahl von Kacheln rundum, die Platten bleiben bis zur Spitze gleich groß
    if n:
        a0 = dreh if dreh is not None else pi / n; f = 1 / math.cos(pi / n); R_ = lambda i, q: (x + q[1] * f * math.cos(a0 + 2 * pi * i / n), y + q[1] * f * math.sin(a0 + 2 * pi * i / n), q[0]); [B.f([R_(i, p), R_(i + 1, p), R_(i + 1, q), R_(i, q)], mat) for p, q in zip(prof, prof[1:]) for i in range(n)]; return
    ro = max(r for _, r in prof); rn = np.random.default_rng(int(abs(x * 31 + y * 17 + prof[0][0] * 5)) % 9973); seg = 48 if ro > 4.5 else 36 if ro > 2.6 else 24; W = [2 * pi * a / seg for a in range(seg + 1)]
    for p, q in zip(prof, prof[1:]):
        p, q = np.array(p, float), np.array(q, float); K = max(1, round(np.linalg.norm(q - p) / (9 * LG))); L = np.linalg.norm(q - p) / K
        for k in range(K):
            a, b = p + (q - p) * k / K, p + (q - p) * (k + 1) / K; m = max(1, round(2 * pi * max(a[1], b[1]) * .85 / KA)); dv = LG * rn.integers(0, 11); du = rn.uniform(0, KA)
            B.net.grid([tuple(B.T((x + r * math.cos(w), y + r * math.sin(w), z))) for z, r in (a, b) for w in W], [[i, i + 1, i + seg + 2, i + seg + 1] for i in range(seg)], mat, [(i / seg * m * KA + du, v + dv) for v in (0., L) for i in range(seg + 1)], 0., True)
def ges(z, u0=0., u1=None): return lambda L: [{'c': 'dt', 'ges': z, 'u0': u0, 'u1': L - u0 if u1 is None else u1}]       # profiliertes Werksteingesims
def lage(a, b): a, b = np.array(a, float), np.array(b, float); u = (b - a) / math.dist(a, b); return a, u, np.array([-u[1], u[0]])
def extr(B, a, b, G, h0, h1, mat, hinten=False, netz=0):       # Fläche G (u, z) vor/hinter der Wand a→b als Körper von h0 bis h1
    a, u, n = lage(a, b); Q = lambda p, e: (*(a + u * p[0] + n * e), p[1]); netz = 0 if B.karte else netz
    if netz:       # kleine Felder: gleichmäßiges Licht je Eckpunkt statt langer Fächerdreiecke
        x0, y0, x1, y1 = G.bounds; nx, ny = max(1, round((x1 - x0) / netz)), max(1, round((y1 - y0) / netz))
        for i in range(nx):
            for j in range(ny):
                t = G.intersection(sg.box(x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny, x0 + (x1 - x0) * (i + 1) / nx, y0 + (y1 - y0) * (j + 1) / ny)); [B.platte((*(a + n * h1), 0), (*u, 0), (0, 0, 1), g, mat, 0., (*n, 0)) for g in (t.geoms if hasattr(t, 'geoms') else [t]) if g.geom_type == 'Polygon' and g.area > 1e-4]
    for g in (G.geoms if hasattr(G, 'geoms') else [G]):
        if g.geom_type != 'Polygon' or g.area < 1e-4: continue
        netz or B.platte((*(a + n * h1), 0), (*u, 0), (0, 0, 1), g, mat, 0., (*n, 0)); hinten and B.platte((*(a + n * h0), 0), (*u, 0), (0, 0, 1), g, mat, 0., (*-n, 0))
        for R_ in [g.exterior, *g.interiors]:
            C = list(R_.coords); [B.f([Q(p, h0), Q(q, h0), Q(q, h1), Q(p, h1)], mat) for p, q in zip(C, C[1:])]
def schieb(G, x, y): return __import__('shapely.affinity', fromlist=['x']).translate(G, x, y)
def form_(w, h, art='g', k=8): return sg.Polygon(_bo_(w, h, k) if art == 'g' else _mo._bo(w, h, art)).buffer(0)
def pfad_(w, h, art, seg=8): P = [tuple(q) for q in (_bo_(w, h, seg) if art == 'g' else _mo._bo(w, h, art))]; P = P if art == 'o' else P[1:] + P[:1]; return [q for k, q in enumerate(P) if not k or math.dist(q, P[k - 1]) > .004]
def bring(B, a, b, u, z, w, h, art, k0, k1, h0, h1, mat=H, seg=8):       # Bogenring auf Gehrung: ebene Vorderseite aus Vierecken, glatte Innen- und Außenkante
    a, U, n = lage(a, b); p = pfad_(w, h, art, seg); zu = art == 'o'; A, C = versatz(p, -k0, zu), versatz(p, -k1, zu); Q = lambda q, e: (*(a + U * (u + q[0]) + n * e), z + q[1]); m = len(p); mix = lambda x, y, t: (x[0] + (y[0] - x[0]) * t, x[1] + (y[1] - x[1]) * t)
    for i in range(m if zu else m - 1):
        j = (i + 1) % m; K = max(1, round(math.dist(p[i], p[j]) / 1.5))
        for k in range(K):
            a0, a1, c0, c1 = mix(A[i], A[j], k / K), mix(A[i], A[j], (k + 1) / K), mix(C[i], C[j], k / K), mix(C[i], C[j], (k + 1) / K); B.f([Q(a0, h1), Q(c0, h1), Q(c1, h1), Q(a1, h1)], mat); B.f([Q(c0, h0), Q(c1, h0), Q(c1, h1), Q(c0, h1)], mat); B.f([Q(a1, h0), Q(a0, h0), Q(a0, h1), Q(a1, h1)], mat)
    if not zu:
        for x, y in ((A[0], C[0]), (C[-1], A[-1])): B.f([Q(x, h0), Q(y, h0), Q(y, h1), Q(x, h1)], mat)
def ringf(u, z, w, h, art, k0, k1, mat=H, h0=-.02, h1=.065): return [{'c': '', '3d': lambda B, a, b: bring(B, a, b, u, z, w, h, art, k0, k1, h0, h1, mat)}]
def bogen(u, z, w, h, k=.3, art='b', mat=H, doppelt=True): return ringf(u, z, w, h, art, max(k - .08, .02), k + (0 if doppelt else .1), mat) + (ringf(u, z, w, h, art, k, k + .1, mat, -.02, .13) if doppelt else [])
def oeffn(u, z, w, h, art='r'): return [{'c': 'lv', 's': [{'p': [(u + x, z + y) for x, y in list(form_(w, h, art).exterior.coords)[:-1]]}]}]
def schlitz(u, z, h=1.2): k = h * .36; return [{'c': 'lv', 's': [{'p': [(u + x, z + y) for x, y in ((-.09, 0), (.09, 0), (.09, h * .45), (k, h * .45), (k, h * .45 + .18), (.09, h * .45 + .18), (.09, h), (-.09, h), (-.09, h * .45 + .18), (-k, h * .45 + .18), (-k, h * .45), (-.09, h * .45))]}]}]
def rueck(B, a, b, u, z, w, h, t, mat): a, U, n = lage(a, b); K = max(1, round(h / 1.4)); Q = lambda x, y: (*(a + U * (u + x) - n * t), z + y); [B.f([Q(-w / 2 - .01, h * k / K), Q(w / 2 + .01, h * k / K), Q(w / 2 + .01, h * (k + 1) / K), Q(-w / 2 - .01, h * (k + 1) / K)], mat) for k in range(K)]
def nische(u, z, w, h, art='g', t=.16, mat=V, zier=None):       # vertieftes Blendfeld
    t = min(t, w * .3 - .03); q = oeffn(u, z, w, h, art) + [{'c': '', '3d': lambda B, a, b: rueck(B, a, b, u, z, w, h, t, 'dq' if zier and mat == V else mat)}]
    if zier: q.append({'c': '', '3d': lambda B, a, b: extr(B, a, b, schieb(zier, u, z), -t, -t + .07, V, False, .5)})
    return q
def pass_(x, y, r, k, n=3): return so.unary_union([sg.Point(x + r * .52 * math.sin(2 * pi * i / k), y + r * .52 * math.cos(2 * pi * i / k)).buffer(r * .46, n) for i in range(k)] + [sg.Point(x, y).buffer(r * .4, 2)])       # Drei-, Vier-, Sechspass
def masswerk_(w, h, n):      # Steinplatte mit Lanzetten, Pässen und Zwickeln
    P = form_(w, h, 'g', 9); t = min(.1, w * .06); e = w / n; zc = h - math.sqrt((w * .95) ** 2 - (w * .45) ** 2); L = [schieb(form_(e - t, zc + w * (.13 if n == 2 else .03), 'g', 5), -w / 2 + e * (i + .5), 0) for i in range(n)]
    K = [(0, zc + w * .37, w * .26, 6)] if n == 2 else [(-w * .215, zc + w * .235, w * .165, 4), (w * .215, zc + w * .235, w * .165, 4), (0, zc + w * .54, w * .14, 4)]
    ein = P.buffer(-t * .55); O = [p.intersection(ein) for p in L] + [pass_(*k) for k in K]; rest = P.buffer(-t).difference(so.unary_union([p.buffer(t, 3) for p in L] + [sg.Point(x, y).buffer(r + t * .8, 6) for x, y, r, _ in K])).buffer(-.012)
    return P.buffer(.015, join_style=2).difference(so.unary_union(O + [g for g in (rest.geoms if hasattr(rest, 'geoms') else [rest]) if g.area > .012 and g.bounds[1] > zc - w * .3])).simplify(.011)
def mass(u, z, w, h, n=2, r=V, lit=None):       # Maßwerkfenster mit räumlichem Stabwerk
    q = fen(u, z, w, h, 'g', 1, 1, V, lit); d = min(.36, w * .3); S_ = []; y = 1.15
    while y < h - w: S_.append({'z': False, 'p': [(u - w / 2, z + y), (u + w / 2, z + y)]}); y += 1.15
    if S_: q.append({'c': 'mul r:iron', 's': S_, 'b': .045})
    if n > 1: G_ = schieb(masswerk_(w, h, n), u, z); q.append({'c': '', '3d': lambda B, a, b: extr(B, a, b, G_, -d + .03, -d + .21, V)})
    return q
def rose(u, z, w, n=8, r=V, lit='hi'):       # Rosenfenster aus Stein
    P = sg.Point(0, 0).buffer(w / 2, 12); K = [(w * .345 * math.sin(2 * pi * i / n), w * .345 * math.cos(2 * pi * i / n)) for i in range(n)]; rk = min(w * .115, w * .345 * math.sin(pi / n) - .04); t = w * .028
    rest = P.buffer(-t).difference(so.unary_union([sg.Point(p).buffer(rk + t, 5) for p in K] + [sg.Point(0, 0).buffer(w * .2 + t, 8)])).buffer(-.012); G_ = schieb(P.buffer(.015).difference(so.unary_union([pass_(*p, rk, 4, 3) for p in K] + [pass_(0, 0, w * .2, 6)] + [g for g in (rest.geoms if hasattr(rest, 'geoms') else [rest]) if g.area > .01])).simplify(.01), u, z)
    return fen(u, z - w / 2, w, w, 'o', 1, 1, V, lit) + [{'c': '', '3d': lambda B, a, b: extr(B, a, b, G_, -.3, -.12, V)}]
def tafel(u, z, w, h, n=2):       # Brüstungsfeld mit Vierpässen
    G_ = sg.box(-w / 2, 0, w / 2, h); e = w / n; G_ = G_.difference(so.unary_union([pass_(-w / 2 + e * (i + .5), h / 2, min(e, h) * .42, 4, 3) for i in range(n)])); return auf(u, z, w, h, 'dq') + [{'c': '', '3d': lambda B, a, b: extr(B, a, b, schieb(G_, u, z), .03, .13, V)}]
def tuerblatt(B, p, u, n, z, w, h, art='r', typ='b', mat='holz', lit='dim'):       # Türblatt: 'b' Bretter mit Bändern, 'p' Füllungen, 'f' verglast
    p, u, n = (np.array(q, float) for q in (p, u, n)); A = form_(w, h, art); A = schieb(A, w / 2, z); T = []
    def add(G_, c, rand=.05):
        g = G_.intersection(A.buffer(-rand)); T.extend({'c': c, 's': [{'p': list(k.exterior.coords)[:-1]}]} for k in (g.geoms if hasattr(g, 'geoms') else [g]) if k.geom_type == 'Polygon' and k.area > .006)
    fl = 2 if w > 1.15 else 1; lw = w / fl
    for i in range(fl):
        x0, x1 = lw * i + .05, lw * (i + 1) - .05
        if typ == 'b':
            m = max(2, round((x1 - x0) / .23)); e = (x1 - x0) / m; [add(sg.box(x0 + e * j + .011, z, x0 + e * (j + 1) - .011, z + h), mat, .06) for j in range(m)]
        else:
            zz = [z + .12, z + .72] if typ == 'f' else [z + .12, z + h * .36, z + h * .66, z + h - .1]
            for a, b in zip(zz, zz[1:]): add(sg.box(x0 + .05, a, x1 - .05, b - .1), mat); add(sg.box(x0 + .11, a + .07, x1 - .11, b - .17), mat)
            if typ == 'f':
                cs = max(1, round(lw / .45)); rs = max(2, round((h - .85) / .7)); ew, eh = (x1 - x0) / cs, (h - .84) / rs; [add(sg.box(x0 + ew * j + .035, z + .78 + eh * k + .03, x0 + ew * (j + 1) - .035, z + .78 + eh * (k + 1) - .03), f'wn {lit} r:{mat}', .07) for j in range(cs) for k in range(rs)]
    a, b = p, p + u * w; zt = A.bounds[3]; B.wand0(a, b, z, zt, mat, T, [(x, zt - y) for x, y in list(sg.polygon.orient(A, 1.).exterior.coords)[:-1]])
    if fl > 1: extr(B, a, b, sg.box(w / 2 - .035, z + .02, w / 2 + .035, z + h * .985 - (.0 if art == 'r' else .06)), 0., .085, mat)
    if typ == 'b':
        for i in range(fl):
            for y in (.45, h * .55): x0, x1 = (0.05, lw - .09) if i == 0 else (w - lw + .09, w - .05); s = 1 if i == 0 else -1; y0 = z + y; x = x0 if s > 0 else x1; l = x1 - x0; extr(B, a, b, sg.Polygon([(x, y0 - .05), (x + s * l * .8, y0 - .03), (x + s * l * .86, y0 - .1), (x + s * l, y0), (x + s * l * .86, y0 + .1), (x + s * l * .8, y0 + .03), (x, y0 + .05)]).buffer(0), .04, .08, 'iron')
    for s in ((-1, 1) if fl > 1 else (1,)): x = w / 2 + s * .1 if fl > 1 else w - .14; extr(B, a, b, sg.box(x - .025, z + .98, x + .025, z + 1.2), .04, .09, 'iron'); q = p + u * x + n * .11; B.dreh(*q, [(z + 1.04, .01), (z + 1.07, .035), (z + 1.11, .035), (z + 1.14, .01)], 'gold', 6)
def tuer(u, z, w, h, art='b', mat='holz', typ=None, lit='dim'):       # Tür in gestufter Laibung mit Schwelle
    typ = typ or ('f' if mat == R else 'b'); e = min(.26, .3 * w - (.15 if typ == 'f' else .05))
    def raum(B, a, b):
        a, U, n = lage(a, b); tuerblatt(B, a + U * (u - w / 2) - n * e, U, n, z, w, h, art, typ, 'holz', lit); q = lambda x, y: tuple(a + U * x + n * y); B.prisma([q(u - w / 2 - .12, -e - .02), q(u + w / 2 + .12, -e - .02), q(u + w / 2 + .12, .2), q(u - w / 2 - .12, .2)], z - .14, z + .03, H)
        O = form_(w, h, art, 8); I = O.buffer(-.09, join_style=2); R_ = O.buffer(.012, join_style=2).difference(I.union(sg.box(-w / 2 + .09, -1, w / 2 - .09, h * .4))); extr(B, a, a + U, schieb(R_, u, z), -e, -e * .45, V)      # innere Stufe des Gewändes
    return ringf(u, z, w, h, art, .11, .22) + ringf(u, z, w, h, art, .0, .11, H, -.02, .12) + oeffn(u, z, w, h, art) + [{'c': '', '3d': raum}]
def tor(B, m, n, z, w, h, mat=None): n = np.array(n, float); n /= np.linalg.norm(n); u = np.array([n[1], -n[0]]); tuerblatt(B, np.array(m) - u * w / 2, u, n, z, w, h, 'g', 'b')
def fial(B, x, y, z, b, h, mat=V, w=0.):       # Fiale: Schaft, Kranz, Helm mit Krabben, Kreuzblume
    s = h * .36; f = pi / 4 + w; B.dreh(x, y, [(z, b / 2), (z + s, b / 2)], mat, 4, f); B.dreh(x, y, [(z + s - .1, b * .42), (z + s - .06, b * .62), (z + s + .03, b * .62), (z + s + .06, b * .46), (z + h - .2, .045)], mat, 4, f); zt = z + h; B.dreh(x, y, [(zt - .24, .045), (zt - .16, min(.14, b * .36)), (zt - .1, min(.14, b * .36)), (zt - .04, .04), (zt + .04, .08), (zt + .12, .015)], mat, 4, w)
    if b >= .39 and not B.karte:
        for t in (.28, .62):
            r = (b * .46 + (.045 - b * .46) * t) * 1.38; zz = z + s + .06 + (h - s - .26) * t
            for k in range(4): a = B_ = f + k * pi / 2; c, q = math.cos(a), math.sin(a); g = .055 + b * .05; P = [(x + c * (r - .05) - q * g / 2, y + q * (r - .05) + c * g / 2), (x + c * (r - .05) + q * g / 2, y + q * (r - .05) - c * g / 2), (x + c * (r + g) , y + q * (r + g))]; B.prisma(P, zz, zz + g, mat, None, mat)
def pfeiler(B, x, y, n, b, stufen, mat, abd=V):       # Strebepfeiler, jede Stufe mit Tropfkante und Wasserschlag in Pfeilerbreite
    n = np.array(n, float); n /= np.linalg.norm(n); t = np.array([-n[1], n[0]]); P = lambda k, e, f=0.: tuple(np.array([x, y]) + t * k * (b / 2 + f) + n * e)
    for i, (z0, z1, a) in enumerate(stufen):
        nx = stufen[i + 1][2] if i + 1 < len(stufen) else -.1; zz = z1 + (a - nx) * .95; B.prisma([P(-1, -.35), P(1, -.35), P(1, a), P(-1, a)], z0, z1, mat); c = .045; B.prisma([P(-1, -.35, c), P(1, -.35, c), P(1, a + c, c), P(-1, a + c, c)], z1 - .1, z1 + .02, abd, None, abd)
        q = z1 + .02; B.f([(*P(-1, a + c, c), q), (*P(1, a + c, c), q), (*P(1, nx, c), zz), (*P(-1, nx, c), zz)], abd); [B.f([(*P(k, a + c, c), q), (*P(k, nx, c), zz), (*P(k, nx - .25, c), zz), (*P(k, nx - .25, c), q)], abd) for k in (1, -1)]; B.f([(*P(1, nx - .25, c), zz), (*P(-1, nx - .25, c), zz), (*P(-1, nx, c), zz), (*P(1, nx, c), zz)], abd)
def kragen(B, x, y, prof, mat=H):       # Ring um einen Rundkörper: läuft waagerecht in die Wand, damit die Kante nicht wellt
    p = [tuple(q) for q in prof]
    if len(p) > 2 and p[1][1] - .35 < p[0][1] < p[1][1] and p[0][1] > p[1][1] * .55: p[0] = (p[1][0] - .012, p[0][1] - .14)
    if len(p) > 2 and p[-2][1] - .5 < p[-1][1] < p[-2][1] and p[-1][1] > p[-2][1] * .55: p[-1] = (p[-2][0] + .012, p[-1][1] - .14)
    B.dreh(x, y, p, mat)
def rundturm(B, x, y, r, z0, z1, n, mat, teile=None, dreh=0., fein=3, mitte=None):       # Rundturm: Fensterfelder eben, dazwischen echte Rundung mit durchlaufendem Muster
    ec = r / math.cos(pi / n); W = [dreh + 2 * pi * i / n for i in range(n)][::-1]; P = [(x + ec * math.cos(a), y + ec * math.sin(a)) for a in W]; voll = lambda t: any(voll(q) for q in t) if isinstance(t, (list, tuple)) else bool(t); fein = 1 if B.karte else 2 if r < 2 else fein; kv = max(1, round((z1 - z0) / 2.9))
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]; m = (np.array(a) + b) / 2; w = math.atan2(m[1] - y, m[0] - x); L = math.dist(a, b); t = teile(i, w, L) if teile else []
        if voll(t) or fein < 2: B.wand(a, b, z0, z1, mat, t); continue
        g = [W[i] - 2 * pi / n * j / fein for j in range(fein + 1)]; V_ = [tuple(B.T((x + ec * math.cos(q), y + ec * math.sin(q), z0 + (z1 - z0) * k / kv))) for k in range(kv + 1) for q in g]; U_ = [(-q * r, z0 + (z1 - z0) * k / kv) for k in range(kv + 1) for q in g]; e = fein + 1
        B.net.grid(V_, [[k * e + j, (k + 1) * e + j, (k + 1) * e + j + 1, k * e + j + 1] for k in range(kv) for j in range(fein)], mat, U_, 0., True); mitte and mitte(i, w)
    return P
def scharte(B, x, y, r, w, z, h=.9): c, s = math.cos(w), math.sin(w); q = lambda e, k: (x + c * (r + e) - s * k, y + s * (r + e) + c * k); B.prisma([q(-.1, -.17), q(-.1, .17), q(.1, .17), q(.1, -.17)], z - .1, z + h + .1, H, H, H); B.prisma([q(0, -.06), q(0, .06), q(.112, .06), q(.112, -.06)], z, z + h, 'dark', 'dark', 'dark')
def band(B, x, y, r, linie, b=.24, t=.17, mat=H):       # Werksteinband auf einem Rundturm, linie [(Winkel, z)…]
    p = [(a * r, z) for a, z in linie]; q = [p[0]]
    for c, d in zip(p, p[1:]): k = max(1, math.ceil(math.dist(c, d) / .4)); q += [tuple(np.array(c) + (np.array(d) - c) * j / k) for j in range(1, k + 1)]
    A, C = versatz(q, b / 2, False), versatz(q, -b / 2, False); K = lambda s, e: (x + (r + e) * math.cos(s[0] / r), y + (r + e) * math.sin(s[0] / r), s[1])
    for i in range(len(q) - 1):
        for o, u, e0, e1 in ((A, A, -.04, t), (C, C, -.04, t), (A, C, t, t)): B.f([K(o[i], e0), K(o[i + 1], e0), K(u[i + 1], e1), K(u[i], e1)], mat)
def kreis(x, y, r, n): return [(x + r * math.cos(2 * pi * i / n), y + r * math.sin(2 * pi * i / n)) for i in range(n)][::-1]
def kamin(B, x, y, z0, z1, b=.9, t=.55, mat=H):       # Schornstein: Schaft, Kehle, Kopf mit Zuglöchern
    k = lambda e, a, c, m: B.kasten(x - b / 2 - e, y - t / 2 - e, a, b + 2 * e, t + 2 * e, c, m, None, m); k(0, z0, z1 - .5 - z0, mat); k(.07, z1 - .62, .14, H); k(.14, z1 - .5, .12, H); k(-.02, z1 - .4, .55, mat); k(.09, z1 + .13, .14, H); m = max(2, round(b / .42))
    for i in range(m):
        u = x + b * ((i + .5) / m - .5)
        for s in (1, -1): B.kasten(u - .08, y + s * (t / 2 - .02) - (.02 if s > 0 else -.0) - .0, z1 - .3, .16, .035, .34, 'dark')
        B.kasten(u - .13, y - .13, z1 + .25, .26, .26, .2, Z); B.kasten(u - .08, y - .08, z1 + .43, .16, .16, .03, 'dark')
def leuchte(B, x, y, z, k=1.):       # Laternenkopf: Glas in Eisenrahmen
    B.dreh(x, y, [(z, .1 * k), (z + .04, .13 * k), (z + .46 * k, .2 * k), (z + .48 * k, .2 * k)], 'lant', 6); P = lambda i, r: (x + r * k * math.cos(i * pi / 3 + pi / 6) / .866, y + r * k * math.sin(i * pi / 3 + pi / 6) / .866)
    for i in range(6): B.stab((*P(i, .135), z), (*P(i, .212), z + .47 * k), .014, 'dark', 4)
    B.dreh(x, y, [(z - .1, .03), (z - .03, .15 * k), (z + .03, .15 * k)], 'dark', 6); B.dreh(x, y, [(z + .45 * k, .23 * k), (z + .5 * k, .27 * k), (z + .68 * k, .1 * k), (z + .72 * k, .12 * k), (z + .8 * k, .03), (z + .9 * k, .02)], 'dark', 6)
def laterne(B, x, y, z, n):       # Wandlampe: Eisenplatte an der Wand, Ausleger mit Strebe, Lampe hängt davor
    n = np.array(n, float); w = np.array([x, y]); u = np.array([-n[1], n[0]]); c = w + n * .42; P = lambda e, k: tuple(w + n * e + u * k); B.prisma([P(-.06, -.075), P(-.06, .075), P(.045, .075), P(.045, -.075)], z - .2, z + .42, 'dark', None, 'dark')
    B.stab((*P(-.04, 0), z + .32), (*c, z + .32), .028, 'dark', 6); B.stab((*P(-.04, 0), z - .1), (*P(.34, 0), z + .3), .022, 'dark', 6); B.stab((*c, z + .1), (*c, z + .345), .02, 'dark', 6); leuchte(B, *c, z - .62)
def kandelaber(B, x, y, z, h=3.3): B.dreh(x, y, [(z - .05, .2), (z + .25, .2), (z + .32, .13), (z + .8, .09), (z + .86, .12), (z + .92, .06), (z + h - .5, .045), (z + h - .42, .09), (z + h - .3, .04), (z + h, .04)], 'dark', 8); leuchte(B, x, y, z + h, 1.25)
def kuebel(B, x, y, z, r=.42, form='kugel'):       # Buchs im Steinkübel
    B.dreh(x, y, [(z - .08, r * .62), (z + .1, r * .66), (z + .55, r * .92), (z + .57, r * 1.06), (z + .68, r * 1.06), (z + .69, r * .8)], V); rn = np.random.default_rng(int(abs(x * 13 + y * 7)) + 1); nw, nh = 10, 7; hh = 1.05 * r * 2 if form == 'kugel' else 1.9
    def pt(i, j): t = pi * j / nh; f = 1 + rn.uniform(-.07, .07); rr = (r * 1.15 * math.sin(t) if form == 'kugel' else r * .95 * (1 - j / nh) ** .8 * (1 if j else .8)) * f; a = 2 * pi * i / nw; return tuple(B.T((x + rr * math.cos(a), y + rr * math.sin(a), z + .62 + (hh * (1 - math.cos(t)) / 2 if form == 'kugel' else hh * j / nh))))
    Vv = [pt(i, j) for j in range(nh + 1) for i in range(nw)]; B.net.grid(Vv, [[j * nw + i, j * nw + (i + 1) % nw, (j + 1) * nw + (i + 1) % nw, (j + 1) * nw + i] for j in range(nh) for i in range(nw)], 'baum', [(p[0], p[2]) for p in Vv], 0., True)
def bank(B, x, y, z, n, l=1.8):       # Holzbank mit Eisenfüßen, Lehne hinten
    n = np.array(n, float); u = np.array([n[1], -n[0]]); q = lambda k, e: tuple(np.array([x, y]) + u * k + n * e); lat = lambda e, zz, d, h: B.prisma([q(-l / 2, e), q(l / 2, e), q(l / 2, e + d), q(-l / 2, e + d)], zz, zz + h, 'holz', None, 'holz'); [lat(-.2 + .13 * i, z + .43, .1, .04) for i in range(4)]; [lat(-.27, z + .6 + .15 * i, .04, .11) for i in range(3)]
    for k in (-l / 2 + .2, l / 2 - .2): B.stab((*q(k, -.24), z - .04), (*q(k, -.25), z + .98), .03, 'dark', 5); B.stab((*q(k, .22), z - .04), (*q(k, .2), z + .43), .03, 'dark', 5); B.stab((*q(k, -.24), z + .42), (*q(k, .22), z + .42), .025, 'dark', 5)
# ---- Hauptturm ----
def hauptturm(B):
    x0, x1, y0, y1 = -6.7, 5.9, .4, 14.; zk = 25.; Q = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; mx = (x0 + x1) / 2
    nis = [(3.0, 2.5), (6.3, 2.9), (9.6, 2.5)]       # drei Spitzbogennischen zum Hof
    def nord(L): return [[x for u, _ in nis for x in lanz(u, 17.3, .95, 3.7)], [schlitz(u, 15.9 if u in (4.65, 7.95) else 21.6) for u in (2.0, 4.65, 7.95, 10.6)]]
    # Nordwand mit echten Nischen
    a, b = Q[2], Q[3]; L = x1 - x0; W = sg.box(0, E, L, zk)
    for u, w in nis: W = W.difference(sg.Polygon(spitz(u, 5.4 if u != 6.3 else E, w, 8.3 if u != 6.3 else 10.7, 8)))
    W = [g for g in ([W] if W.geom_type == 'Polygon' else W.geoms)][0]; B.wand(a, b, 0, E, D)
    torwand_ = [(x, zk - z) for x, z in list(W.exterior.coords)[:-1]]; loecher = [sg.Polygon(r) for r in W.interiors]
    # Wand mit Seitennischen: dunkler Rücksprung als eigener Körper, darum drei Streifen
    zc = 16.; B.wand(a, b, zc, zk, D, [nord]); B.platte((*a, 0), ((b[0] - a[0]) / L, 0, 0), (0, 0, 1), W.intersection(sg.box(0, E, L, zc)), D, 0., (0, -1, 0))
    for u, w in nis:
        zb, h = (5.4, 8.3) if u != 6.3 else (E, 10.7); q = spitz(u, zb, w, h, 8); t = .75 if u != 6.3 else 1.1; X = lambda p, e: (a[0] - p[0], a[1] + e, p[1])
        for p, r in zip(q, q[1:] + q[:1]): B.f([X(p, 0), X(r, 0), X(r, t), X(p, t)], H)
        bring(B, a, b, u, zb, w, h, 'g', 0., .3, -.03, .11)
        if u != 6.3: extr(B, a, b, sg.box(u - w / 2 - .34, zb - .2, u + w / 2 + .34, zb), -.02, .16, H)
        pa, pb = (a[0] - u + w / 2 + .02, a[1] + t), (a[0] - u - w / 2 - .02, a[1] + t); k = w / 2 + .02
        B.wand(pa, pb, zb, zb + h, D, [lanz(k, 9.2, .6, 3., 'off')] if u != 6.3 else [mass(k, 7.9, 2.1, 5., 2, V, 'hi'), auf(k, 7.2, w - .3, .4, H)], [(x - u + k, zb + h - z) for x, z in spitz(u, zb, w, h, 8)])
        if u == 6.3:      # Portal mit gestuftem Gewände, Freitreppe
            m = a[0] - u; B.kasten(m - 1.45, a[1] - .2, E - .15, 2.9, 1.25, .9, H); [B.kasten(m - 1.7 - .3 * i, a[1] - .55 - .35 * i, E - .12 - .03 * i, 3.4 + .6 * i, .52 + .35 * i, .68 - .16 * i, H) for i in range(3)]
            for w2, h2, y, k_ in ((2.65, 3.8, .58, .16), (2.33, 3.62, .74, .18), (2.02, 3.42, .9, .18)): bring(B, (m, a[1] + y), (m - 1, a[1] + y), 0, E + .75, w2, h2, 'g', 0., k_, -.22, 0., V); [B.stab((m + s_ * (w2 / 2 + .015), a[1] + y - .015, E + .74), (m + s_ * (w2 / 2 + .015), a[1] + y - .015, E + .75 + h2 * .42), .05, V, 8) for s_ in (1, -1)]
            extr(B, (m + 2, a[1] + 1.1), (m - 2, a[1] + 1.1), schieb(sg.box(-1.5, -.1, 1.5, 3.75).difference(form_(1.8, 3.2)), 2., E + .75), -.05, .1, D); tuerblatt(B, (m + .9, a[1] + 1.12), (-1, 0), (0, -1), E + .75, 1.8, 3.2, 'g', 'b')
    seite = lambda L: [[x for u in (2.7, 6.8, 10.9) for x in lanz(u, 18.4, .8, 3.7)], [schlitz(u, 15.4) for u in (4.75, 8.85)]]
    hof = lambda f: lambda L: [seite(L)] + [x for u in ((L - 2.7, L - 7.) if f else (2.7, 7.)) for x in ringf(u, 5.4, 2.1, 8.2, 'g', .02, .24) + nische(u, 5.4, 2.1, 8.2, 'g', .4, D) + [{'c': '', '3d': lambda B, a, b, u=u: B.wand0(*(tuple(lage(a, b)[0] + lage(a, b)[1] * (u + k) - lage(a, b)[2] * .37) for k in (-.6, .6)), 8.7, 12.6, D, [lanz(.6, 9., .65, 3., 'off')])}]]
    B.wand(Q[0], Q[1], 13., zk, D, [lambda L: [x for u in (3.3, 9.3) for x in lanz(u, 19.4, .7, 2.2)]]); B.wand(Q[1], Q[2], 0, zk, D, [hof(True)]); B.wand(Q[3], Q[0], 0, zk, D, [hof(False)])
    [B.kasten(x - .3, y - .3, z, .6, .6, .01, H) for x, y, z in ()]
    B.zug(Q, zk, zk + .95, D); O = versatz(Q, .5); konsolen(B, Q, zk + .9, 1.3, .5, .42, 1.05); B.f([(*p, zk + .88) for p in O[::-1]], H); zo = 28.5
    B.zug(O, zk + .9, zo, D, lambda i, L: [[x for k in range(5) for x in fen(2.4 + (L - 4.8) * k / 4, 26.9, .55, .7, 'r', 1, 1, V)]]); sims(B, O, zk + 1., .8); zinnen(B, O, zo, True, .0, .5, .5, 1.25, 1.5)
    B.f([(*p, zo + .05) for p in O], BL)
    # vier Ecktürmchen
    for x, y in O:
        x, y = x + (.35 if x < 0 else -.35), y + (.35 if y < 5 else -.35); r = 1.5
        kragen(B, x, y, [(22.6, .08), (22.9, .3), (23.3, .75), (23.4, .95), (23.9, 1.25), (24., 1.5), (24.5, 1.58), (24.6, r)], H)
        rundturm(B, x, y, r, 24.5, 31.7, 12, H, lambda i, w, L: fen(L / 2, 29.6, .46, 1.35, 'r', 1, 1, V, 'dim') if i % 3 == 0 else fen(L / 2, 26.2, .36, .75, 'r', 1, 1, V, 'off') if i % 3 == 1 and i % 2 else [])
        for z in (26., 29., 31.4): kragen(B, x, y, [(z - .16, r - .05), (z - .08, r + .12), (z + .1, r + .14), (z + .18, r - .05)])
        keg(B, x, y, [(31.62, r - .1), (31.6, 1.99), (31.75, 1.98), (32.2, 1.55), (33., .98), (34.2, .56), (36.6, .1)], S, 2.)
    # achteckiger Schaft
    sx, sy, r = -.4, 7.4, 4.35; A = B.ecke(sx, sy, r)[::-1]; zs = 41.85
    B.zug(A, zo, zs, H, lambda i, L: [[x for k in (-.55, .55) for x in lanz(L / 2 + k, 29.4, .62, 2.1, None, V)] if i % 2 else [], lanz(L / 2, 38., .42, 1.5, 'dim', V), schlitz(L / 2, 34.4) if not i % 2 else [], [nische(L * (k + .5) / 4, 40.2, L * .19, 1.15, 'g', .15, H) for k in range(4)] if not B.karte else []])
    sims(B, A, 30.0 - 1.3, .7); sims(B, A, 41.7, 1.1); A2 = versatz(A, .32); B.zug(A2, 41.75, 43.3, H); B.f([(*p, 41.75) for p in A2[::-1]], H); sims(B, A2, 43.2, .6); zinnen(B, A2, 43.3, True, .0, .45, .35, 1.4, 1.25)
    B.f([(*p, 43.45) for p in A2], BL)
    for x, y in versatz(A2, .02):      # Eckfialen
        kragen(B, x, y, [(41.2, .08), (41.7, .34), (42., .36), (44.6, .34), (44.75, .42), (44.9, .3)], H); B.dreh(x, y, [(44.9, .3), (45.3, .24), (46.6, .05)], V, 6); B.dreh(x, y, [(46.5, .04), (46.62, .13), (46.75, .04)], 'cu', 6)
    g = [(sx + 2.6 * math.cos(pi / 8 + k * pi / 4), sy + 2.6 * math.sin(pi / 8 + k * pi / 4)) for k in range(8)]; B.dreh(sx, sy, [(43.4, 2.75), (44., 2.75), (44., 2.7)], BL, 8)
    for p, q in zip(g, g[1:] + g[:1]): [B.stab((*p, z), (*q, z), .035, 'iron', 5) for z in (44.6, 45.1)]; B.stab((*p, 43.95), (*p, 45.12), .04, 'iron', 5)
    B.stab((sx, sy, 43.9), (sx, sy, 51.6), .07, 'ws', 6); B.dreh(sx, sy, [(51.5, .05), (51.6, .16), (51.75, .05)], 'gold', 6)
    for j, m in enumerate(('gelb', 'ws')):      # Welfenflagge gelb-weiß, leicht gewellt
        X = [(sx + .08 + .42 * i, sy + .16 * math.sin(i * 1.1)) for i in range(6)]
        for p, q in zip(X, X[1:]): B.f([(*p, 50.6 - .8 * j), (*q, 50.6 - .8 * j - .04), (*q, 51.4 - .8 * j - .04), (*p, 51.4 - .8 * j)], m)
# ---- Südflügel mit Mittelrisalit ----
WA, OA = (-23., -19.4, -15.8, -12.2, -8.7), (6.75, 10.2, 13.6, 17., 20.3)
def suedfluegel(B):
    yv, yh, xa, xb = 24.4, 10., -26.5, 23.; zt = 14.; rx0, rx1, ry = -7.3, 5., 29.
    def front(x0, ax, tuer_=None):
        def f(L):
            t = [ges(E + .75), ges(8.6), ges(13.7)]
            for x in ax:
                u = x - x0; t.append(kreuz(u, 9.7, 1.3, 2.5, 2, None, True))
                if x == tuer_: t += [tuer(u, E + .55, 1.35, 2.75, 'r', R), fen(u, 6.95, 1.3, .62, 'r', 3, 1, R, 'hi')]
                else: t.append(kreuz(u, 4.55, 1.3, 2.5, 2, None, True))
                if x < 15: t += fen(u, E + .12, 1.1, .5, 'r', 3, 1, 'iron', 'off') if x != tuer_ else []
                else: t += paar(u, 1.1, .32, 1.25, .75, 'r', 'off')
            return t
        return f
    B.wand((xa, yv), (rx0, yv), 0, zt, D, [front(xa, WA)]); B.wand((rx1, yv), (xb, yv), 0, zt, D, [front(rx1, OA, 13.6)])
    for a, b in ((xa, rx0), (rx1, xb)): zinnen(B, [(a, yv), (b, yv)], zt, False, .05, .4, .4, 1.1, 1.2); sims(B, [(a, yv), (b, yv)], E + .1, .7, H, False, [(-.05, -.5), (.14, -.5), (.14, .1), (-.05, .3)])
    for s in (-1, 1): laterne(B, 13.6 + s * 1.62, yv, 6.75, (0, 1))
    B.kasten(12.3, yv - .1, E, 2.6, 1.7, .5, H); B.kasten(12.3, yv - .1, E, 2.6, 2.1, .25, H)
    # Hofseite: unten Spitzbogenfenster, oben Rechteckfenster
    zh = 12.8
    def hof(ax, x0): return lambda L: [ges(E + .9), ges(7.6), ges(zh - .25), [q for x in ax for q in lanz(x0 - x, E + 1.4, 1.15, 2.6) + kreuz(x0 - x, 8.7, 1.25, 2.0)]]
    B.wand((-6.5, yh), (-26, yh), 0, zh, D, [hof((-21.4, -18.5, -15.6, -12.7, -9.8), -6.5)]); B.wand((24.5, yh), (5.7, yh), 0, zh, D, [hof((8.6, 11.7, 14.8, 17.9), 24.5)])
    # Dach: First y = 17, im Westen abgewalmt
    f, zf = 17., 22.1; y0, zv = yv - .35, 14.15; hw = -20.6
    dach(B, (xa, y0, zv), (xb - .3, y0, zv), (xb - .3, f, zf), (hw, f, zf)); dach(B, (xb - .3, yh - .4, zh - .25), (xa, yh - .4, zh - .25), (hw, f, zf), (xb - .3, f, zf)); dach(B, (xa, yh - .4, zh - .25), (xa, y0, zv), (hw, f, zf)); B.leiste([(hw, f, zf), (xb - .3, f, zf)], .4, .14, BL); B.leiste([(xa, y0, zv), (hw, f, zf)], .3, .1, BL, (-1, 1, 1.4))
    B.leiste([(-6.7, yh - .42, zh - .3), (-20.6, yh - .42, zh - .3)], .2, .16, BL, (0, -1, 0)); B.leiste([(5.9, yh - .42, zh - .3), (xb, yh - .42, zh - .3)], .2, .16, BL, (0, -1, 0))
    d_ = lambda y: zv + (y0 - y) * (zf - zv) / (y0 - f); h_ = lambda y: zh - .25 + (y - yh + .4) * (zf - zh + .25) / (f - yh + .4)
    for x in WA + OA: hgaube(B, x, 23.3, d_(23.3) - .1)
    for x in (-21.2, -17.6, -14., -10.4, 8.5, 11.9, 15.3): dachluke(B, x, 21.2, d_(21.2), (0, 1))
    for x in (-21., -17.4, -13.8, -10.2, 8.4, 11.8, 15.4): rotgaube(B, x, 13.2, h_(13.2) - .1, (0, -1))
    for x in (-18.5, -12.4, 9.8, 16.6): steingaube(B, x, yh - .05, zh - .5, (0, -1), 1.6, 1.7, 1.5)
    kamin(B, -14.2, 17.1, 21.2, 24.2, 1.5, .8); kamin(B, 10.4, 16.7, 21.2, 23.8, 1.3, .7); kamin(B, 17.6, 16.7, 21., 23.4, .9, .6); kamin(B, -23.3, 14.4, 17., 21.8, .9)
    # Treppengiebel am Ostende
    P = [(0, 0)]; L = yv - .2 - yh; scheibe(B, (xb, yv - .2), (xb, yh), 6., [(0, 6.), (L, 6.), (L, 15.4), (L - 1.6, 15.4), (L - 1.6, 17.5), (L - 3.2, 17.5), (L - 3.2, 19.7), (L - 4.9, 19.7), (L - 4.9, 21.4), (L - 6., 21.4), (L - 6., 23.8), (L - 8.2, 23.8), (L - 8.2, 21.4), (L - 9.4, 21.4), (L - 9.4, 19.7), (L - 11.2, 19.7), (L - 11.2, 17.8), (L - 12.7, 17.8), (L - 12.7, 16.1), (0, 16.1)], .6, D, [lanz(L - 7.1, 20.2, .5, 1.6, 'off', V)])
    # Mittelrisalit
    w = rx1 - rx0; m = (rx0 + rx1) / 2; zs, zg = 14.4, 22.9
    def giebel(L):
        u = L / 2; t = [ges(E + .75), bogen(u, 15.95, 1.75, 4.1, .22, 'g'), tuer(u, 11.55, 1.5, 2.95, 'r', R, None, 'hi'), kreuz(u, 16.25, 1.1, 1.35, 2), fen(u, 18.35, 1.05, 1.05, 'o', 1, 1, V, 'dim'), {'c': '', '3d': lambda B, a, b: extr(B, a, b, schieb(sg.Point(0, 0).buffer(.52, 7).difference(pass_(0, 0, .47, 4)), u, 18.875), -.25, -.1, V)}]
        for s in (-1, 1): t += [tafel(u + s * 2.75, 13.35, 1.75, .62, 3), auf(u + s * 2.75, 13.18, 1.95, .17, H), auf(u + s * 2.75, 13.97, 1.95, .17, H), ringf(u + s * 2.75, 14.14, 1.35, 1.95, 'g', .0, .2), nische(u + s * 2.75, 14.14, 1.35, 1.95, 'g', .3, V, form_(1.35, 1.95).buffer(-.08).difference(so.unary_union([pass_(0, 1.12, .36, 3), schieb(form_(.42, .75), -.28, .1), schieb(form_(.42, .75), .28, .1)])))]
        return t + [kreuz(1.35, 4.6, .8, 2., 1), kreuz(L - 1.35, 4.6, .8, 2., 1)]
    scheibe(B, (rx0, ry), (rx1, ry), 0, [(0, 0), (w, 0), (w, zs), (w / 2, zg), (0, zs)], .5, D, [giebel], None, False)
    B.wand((rx0, yv - .2), (rx0, ry), 0, zs, D, [lambda L: [ges(E + .75), ges(13.7), kreuz(L / 2, 10.4, 1.05, 2.3, 2), mass(L / 2, 5., 1.7, 4.4, 2, V, 'hi')]]); B.wand((rx1, ry), (rx1, yv - .2), 0, zs, D, [lambda L: [ges(E + .75), ges(13.7), kreuz(L / 2, 10.4, 1.05, 2.3, 2), mass(L / 2, 5., 1.7, 4.4, 2, V, 'hi')]])
    for x, y, a, b in ((rx0, ry, (rx0, yv), (rx0, ry - .9)), (rx1, ry, (rx1, ry - .9), (rx1, yv))): zinnen(B, [a, b], zs, False, .05, .4, .4, 1.1, 1.15)
    k = (zg - zs) / (w / 2)      # Schräge mit aufgesetzten Steinpfeilern und Maßwerkfeldern
    for s in (-1, 1):
        B.leiste([(m + s * w / 2, ry - .25, zs + .1), (m, ry - .25, zg + .1)], .7, .12, V, (s * k, 0, 1)); xs = [4.3, 2.95, 1.6, .45]
        for i in range(3):
            x = m + s * xs[i]; xi = m + s * xs[i + 1]; zz = zg - xs[i] * k; zi = zg - xs[i + 1] * k; zo = zi + .75; B.kasten(x - .2, ry - .5, zz - .5, .4, .68, zo + .55 - zz + .5 if i < 2 else 2.9, V); zk = zz - .5 + (zo + .55 - zz + .5 if i < 2 else 2.9); B.kasten(x - .27, ry - .57, zk, .54, .82, .12, V); B.pyramide([(x - .2, ry + .18), (x + .2, ry + .18), (x + .2, ry - .5), (x - .2, ry - .5)], zk + .12, (x, ry - .16, zk + .55), V, .02)
            a_, e_ = (xi + s * .1, zi + .05), (x - s * .1, zz + .2); h_ = .85; X = lambda t, q: (a_[0] + (e_[0] - a_[0]) * t, a_[1] + (e_[1] - a_[1]) * t + q); F_ = sg.Polygon([X(0, 0), X(1, 0), X(1, h_), X(0, h_)]).buffer(0)
            for c_ in (.29, .71): F_ = F_.difference(sg.Polygon([X(c_ - .15, .12), X(c_ + .15, .12), X(c_ + .15, .5), X(c_, .74), X(c_ - .15, .5)]).buffer(0))
            F_ = __import__('shapely.affinity', fromlist=['x']).translate(F_, -m + 20., 0); extr(B, (m - 20., ry - .1), (m + 20., ry - .1), F_, -.24, 0., V, True); extr(B, (m - 20., ry - .1), (m + 20., ry - .1), F_.convex_hull.buffer(-.03), -.16, -.12, 'dq', True); B.leiste([(*X(0, h_)[:1], ry - .22, X(0, h_)[1]), (*X(1, h_)[:1], ry - .22, X(1, h_)[1])], .42, .1, V, (s * k, 0, 1))
    O = B.ecke(m, ry - .2, .62)[::-1]; kragen(B, m, ry - .2, [(21., .05), (21.6, .5), (22., .66), (22.2, .62)], V); B.zug(O, 22.1, 24.7, V, lambda i, L: oeffn(L / 2, 22.9, L * .5, 1.35, 'g')); sims(B, O, 24.6, .7, V); keg(B, m, ry - .2, [(24.7, .85), (25.1, .5), (27.6, .05)], BL, .9, n=8, fahne=False)
    for x in (rx0 + .15, rx1 - .15):       # Eckerkertürmchen
        O = B.ecke(x, ry - .15, .78)[::-1]; kragen(B, x, ry - .15, [(13.3, .05), (13.8, .45), (14.2, .85), (14.5, .92), (14.7, .78)], V); B.zug(O, 14.6, 18.6, V, lambda i, L: nische(L / 2, 15.5, L * .55, 2.2, 'g', .1) if O[i][1] + O[(i + 1) % 8][1] > 2 * ry - .5 else []); sims(B, O, 18.5, .7, V); keg(B, x, ry - .15, [(18.6, 1.02), (19., .72), (23., .07)], BL, 1.3, n=8)
    ye = 14.05; zz = zs - .15
    for s in (-1, 1): x = m + s * (w / 2 - .3); dach(B, (x, ry - .4, zz + .1), (x, ye, zz + .1), (m, ye, 23.4 - .5 + .1), (m, ry - .4, 23.4 - .5 + .1))
    B.leiste([(m, ry - .4, 23.), (m, ye, 23.)], .4, .14, BL); kamin(B, m - 1.6, 26., 20., 24.2, .9)
    # Fünfseitiger Erker mit Altan
    e = [(m - 3.75, ry - .1), (m - 3.75, ry + .9), (m - 1.65, ry + 3.6), (m + 1.65, ry + 3.6), (m + 3.75, ry + .9), (m + 3.75, ry - .1)]
    def erk(i, L):
        if L < 2: return [ges(E + .7), ges(7.1), ges(11.1)]
        w2 = min(2.3, L - .9); return [ges(E + .7), ges(7.1), ges(10.95), mass(L / 2, 7.4, w2, 3.4, 3, V, 'hi'), fen(L / 2, 4.05, w2 - .3, 2.1, 's', 3, 2, R, 'dim')]
    B.zug(e, 0, 11.3, H, erk, False); sims(B, e, 11.2, 1., V, False); B.f([(*p, 11.42) for p in e], 'rf'); masswerkbruestung(B, versatz(e, -.05, False), 11.45, 1.)
    for i, r_ in ((.3, .15), (.6, .3)): B.prisma(versatz(e, .95 - i - .0, False), E - .1, E + r_, H)
    for x, y in e[1:5]:
        n = np.array([x - m, y - ry - .6]); n /= np.linalg.norm(n); pfeiler(B, x, y, n, .46, [(E, 6.8, .62), (6.8, 9.9, .42)], H); q = np.array([x, y]) + n * .2; fial(B, *q, 9.9, .4, 3.1, V, math.atan2(n[1], n[0]))
def masswerkbruestung(B, pts, z, h, mat=V, t=.55):      # durchbrochene Brüstung
    for a, b in zip(pts, pts[1:]):
        L = math.dist(a, b); n = max(1, round((L - .3) / t)); e = (L - .3) / n; B.loch(a, b, z, [(0, 0), (L, 0), (L, h), (0, h)], [[(.15 + e * (i + .5) + x, .16 + y) for x, y in _bo_(e * .66, h - .36, 3)] for i in range(n)], .2, mat)
def rotgaube(B, x, y, z, n, b=1.05, h=1.15): B.gaube((x, y, z), n, b, h, 1.9, G, S, [fen(b / 2, z + .2, b * .6, h - .2, 'r', 2, 1, 'ws')])
# ---- Südwestlicher Rundturm mit Treppenturm ----
def suedwestturm(B):
    x, y, r = -31.2, 22.2, 6.5; n = 20; fw = [pi / 2 + k * pi / 5 for k in range(-2, 4)]
    teile = lambda i, a, L: [tuer(L / 2, E + .15, 1.4, 3.1, 'g', R, 'f', 'dim'), mass(L / 2, 9.75, 1.62, 4.3, 2, R), bogen(L / 2, 18.2, 1.25, 2.95, .2, 'g', H, False), kreuz(L / 2, 18.2, 1.25, 2.1, 2)] if any(nah(a, q, .1) for q in fw) else []
    rundturm(B, x, y, r, 0, 22.4, n, D, teile, pi / 20, 3, lambda i, a: scharte(B, x, y, r, a, 15.4) if any(nah(a, q + pi / 10, .09) or nah(a, q - pi / 10, .09) for q in fw) else None)
    for z in (E + .14, 9.1, 16.9): kragen(B, x, y, [(z - .2, r - .05), (z - .1, r + .14), (z + .12, r + .16), (z + .28, r - .05)])
    bo = [(q[0], q[1]) for q in (_bo_(2.5, 2.75, 6)[2:] + _bo_(2.5, 2.75, 6)[:1])][::-1]; bo = [(-1.25, 0.)] + [q for q in bo if q[1] > .05] + [(1.25, 0.)]; ln = [(fw[0] - .33, 12.55)]
    for a in fw: ln += [(a + q / r, 12.55 + z_) for q, z_ in bo]
    band(B, x, y, r + .03, ln + [(fw[-1] + .33, 12.55)])
    for k in range(34): a = 2 * pi * k / 34; c, s = math.cos(a), math.sin(a); B.kasten(x + c * (r + .22) - .2, y + s * (r + .22) - .2, 22.3, .4, .4, .85, V)
    kragen(B, x, y, [(22.05, r - .05), (22.25, r + .12), (22.4, r - .02)]); kragen(B, x, y, [(23.05, r - .1), (23.1, r + .5), (24.3, r + .5), (24.35, r + .62), (24.5, r + .62), (24.5, r - .4)], V)
    for k in range(30): a = 2 * pi * k / 30; c, s = math.cos(a), math.sin(a); q = (x + c * (r + .515), y + s * (r + .515)); u = np.array([-s, c]); B.f([(*(np.array(q) - u * .33), 23.45), (*(np.array(q) + u * .33), 23.45), (*(np.array(q) + u * .33), 24.02), (*(np.array(q) - u * .33), 24.02)], 'dark')
    B.dreh(x, y, [(24.4, r + .95), (24.52, r + .97), (25.7, 5.25)], S); B.dreh(x, y, [(25.62, 5.38), (25.85, 5.36), (25.9, 5.1)], BL); keg(B, x, y, [(25.8, 5.2), (27.6, 3.95), (30., 2.3), (33.7, .16)], S, 2.6)
    # Treppenturm mit Zinnen und Glaskuppel
    x, y, r = -25.2, 15.6, 2.35; P = rundturm(B, x, y, r, 8., 21.95, 16, D, lambda i, a, L: fen(L / 2, 18.2, .4, 1.1, 'r', 1, 1, V) if i % 4 == 1 else []); konsolen(B, P, 21.9, .8, .32, .26, .9); P2 = kreis(x, y, r + .36, 20); B.zug(P2, 21.85, 22.9, H); B.f([(*p, 21.86) for p in P2[::-1]], H); B.f([(*p, 22.95) for p in P2], BL); sims(B, P2, 22.8, .5); zinnen(B, P2, 22.9, True, 0, .32, .3, .85, 1.3); B.dreh(x, y, [(22.9, 1.35), (23.2, 1.35), (23.55, 1.), (23.75, .5), (23.8, .02)], 'glm')
def masswerk2(u, z, w, h, r=V, lit=None):      # zwei Lichter, darüber Rundfenster
    return fen(u, z, w, h - 1.5, 'r', 2, 3, R, lit) + fen(u, z + h - 1.35, 1.2, 1.2, 'o', 1, 1, R, lit) + auf(u, z + (h - 1.5) * .52, w, .16, H)
# ---- Westflügel und Nordwesttor ----
def westfluegel(B):
    xa, xb, y0, y1 = -33.7, -24.4, -11., 17.5; zt = 12.6; f = -29.; zf = 19.2
    B.wand((xa, -19.5), (xa, y1), 0, zt, D, [lambda L: [ges(E + .7), ges(8.2), ges(zt - .25), [q for i in range(8) for u in [2.2 + 3.55 * i] if not 24. < u < 28. for q in kreuz(u, 4.6, 1.15, 2.3) + kreuz(u, 9.1, 1.15, 2.1)]]])
    B.wand((xb, 10.2), (xb, -13.5), 0, zt, D, [lambda L: [ges(E + .7), ges(8.), ges(zt - .25), [q for i in range(7) for u in [3.2 + 3. * i] for q in lanz(u, E + 1.4, 1.05, 2.5) + kreuz(u, 9., 1.15, 2.1)]]])
    dach(B, (xa - .35, y0, zt - .25), (xa - .35, y1, zt - .25), (f, y1, zf), (f, y0, zf)); dach(B, (xb + .35, y0, zt - .25), (xb + .35, y1, zt - .25), (f, y1, zf), (f, y0, zf)); B.leiste([(f, y0, zf), (f, y1, zf)], .4, .14, BL); B.f([(xa, y1, 8.), (xb, y1, 8.), (xb, y1, zt), (f, y1, zf - .1), (xa, y1, zt)], D)
    for x in (xa - .37, xb + .37): B.leiste([(x, y0, zt - .3), (x, y1 - (0 if x < f else 11.3), zt - .3)], .2, .16, BL, (np.sign(x - f), 0, 0))
    w = xb - xa; scheibe(B, (xb, y0), (xa, y0), 8., [(0, 8.), (w, 8.), (w, zt), (w / 2, zf + .45), (0, zt)], .45, D, [paar(w / 2, 14.6, .5, 1.5, .8, 'b')], H, False)
    s_ = (zf - zt + .25) / (f - xa + .35); hx = lambda x: zf - abs(x - f) * s_
    for y in (-6.5, -1.5, 3.5): steingaube(B, xb + .03, y, zt - .5, (1, 0), 1.6, 1.7, 1.5)
    for y in (-8., -2.5, 11.): rotgaube(B, -31.4, y, hx(-31.4) - .1, (-1, 0))
    for y in (-4., 1.): dachluke(B, -26.6, y, hx(-26.6), (1, 0))
    kamin(B, -28.6, -7.5, 18.3, 21.2); kamin(B, -28.6, 1., 18.3, 21.4, 1.2, .7); kamin(B, -28.4, 9., 18., 21.6)
    # Zinnenbau an der Westseite
    a, y2, y3 = -35.1, 4.6, 8.7; q = [(xa + .2, y2), (a, y2), (a, y3), (xa + .2, y3)]; B.zug(q, 0, 14.6, D, lambda i, L: [ges(E + .7), ges(8.2)] + ([kreuz(L / 2, 4.6, 1.6, 2.3, 3), kreuz(L / 2, 9.1, 1.6, 2.4, 3), fen(L / 2, 12.6, .8, .8, 'o', 1, 1, V)] if i == 1 else []), False); sims(B, q, 14.4, .8, H, False); zinnen(B, q, 14.6, False, .06, .36, .4, 1., 1.1); B.sattel(a + .3, -30., y2 + .1, y3 - .1, 14.5, 17., S, .0, True, (0, 0), False); B.f([(a + .32, y2 + .1, 14.4), (a + .32, y3 - .1, 14.4), (a + .32, (y2 + y3) / 2, 17.)], D)
    # Eckerker im Hof (Südwestecke)
    q = [(-24.6, 6.4), (-22.8, 7.2), (-21.7, 8.4), (-20.9, 10.2)][::-1]; B.zug(q, 0, 13.4, H, lambda i, L: [lanz(L / 2, E + 1.4, .75, 2.6), kreuz(L / 2, 8.8, .95, 2.3, 1), kreuz(L / 2, 11.5, .95, 1.1, 1)], False); [sims(B, q, z, zu=False, k=.8) for z in (7.7, 13.1)]; m = np.array([-22.4, 7.7]); n = np.array([.72, -.69]); u = np.array([n[1], -n[0]]); pa, pb = m - u * 1.9 + n * .1, m + u * 1.9 + n * .1
    scheibe(B, pa, pb, 13.3, [(0, 13.3), (3.8, 13.3), (3.8, 14.1), (1.9, 17.2), (0, 14.1)], .4, H, [paar(1.9, 13.9, .5, 1.4, .7, 'b')]); c = np.array([-27., 12.3]); [dach(B, (*(m + s * u * 2. - n * .1), 13.95), (*(c + s * u * 2.), 13.95), (*c, 17.), (*(m - n * .1), 17.)) for s in (1, -1)]; B.f([(*p, 13.42) for p in q] + [(-25, 10.4, 13.42)], H)
    # Verbindungsbau zum Tor: niedriger, Treppengiebel nach Westen
    ya, yb = -20., y0; zt2 = 11.6; m = (ya + yb) / 2; L = yb - ya; scheibe(B, (xa - .12, ya), (xa - .12, yb), 0, stufen(L, zt2, 17.2, 4, 0, 1.6), .5, D, [ges(E + .7), kreuz(L * .3, 4.6, 1.1, 2.3), kreuz(L * .7, 4.6, 1.1, 2.3), kreuz(L * .3, 8.7, 1.1, 2.), kreuz(L * .7, 8.7, 1.1, 2.), paar(L / 2, 12.6, .55, 1.7, .85)]); B.sattel(xa + .3, -24.5, ya, yb, zt2, 16., S, .2, True, (0, 0), False); B.wand((-28.4, ya), (xa, ya), 0, zt2, D)
def nordwesttor(B):
    B.system(-24.6, -21.3, -.82); xa, xb, ya, yb = -3.2, 3.8, -4.6, 4.7; m = .3; zt = 12.6; L = xb - xa
    fr = lambda L: [fries(11.7, .1, L - .1), [q for k in (-.95, 0, .95) for q in kreuz(L / 2 + k, 8.6 if k else 8.6, .7, 1.9 if k else 2.4, 1)], auf(L / 2, 8.2, 3.2, .25, H), rose(L / 2, 14.1, 1.8, 6, V, 'dim')]
    torwand(B, (xa, yb), (xb, yb), E, zt, D, [(m - xa, 3.2, 4.35)], [fr], [(0, zt), (L * .1, zt), (L / 2, 17.9), (L * .9, zt), (L, zt)][0:0] or [(L * 0, zt), (L / 2, 17.9), (L, zt)]); B.wand((xa, yb), (xb, yb), 0, E, D)
    B.f([(xa, yb - .4, zt), (xb, yb - .4, zt), ((xa + xb) / 2, yb - .4, 17.9)], D); [B.leiste([((xa + xb) / 2 + s * L / 2, yb - .2, zt + .02), ((xa + xb) / 2, yb - .2, 17.95)], .56, .14, H) for s in (1, -1)]
    for s, z in ((-.55, 15.4), (.55, 15.4), (0, 17.6)): B.kasten((xa + xb) / 2 + s * L * .42 - .25, yb - .5, z - .2, .5, .6, 1.3, H)
    torwand(B, (xb, ya), (xa, ya), E, 11.2, D, [(xb - m, 3.2, 4.35)], [lambda L: [ringf(L / 2, 8.5, 1.3, 1.3, 'r', .0, .2), nische(L / 2, 8.5, 1.3, 1.3, 'r', .2, V, sg.box(-.65, 0, .65, 1.3).buffer(-.06).difference(pass_(0, .65, .5, 4))), ges(8.1), ges(10.4)]]); B.wand((xb, ya), (xa, ya), 0, E, D); zinnen(B, [(xb, ya), (xa, ya)], 11.2, False, .06, .4, .4, 1., 1.15)
    tunnel(B, (m, yb), (m, ya), E, 3.2, 4.35, 'pl'); tor(B, (m, ya + .8), (0, -1), E, 3.2, 4.35)
    B.sattel(xa - .1, xb + .1, ya + .4, yb - .35, 11.3, 17.4, S, 0., False, (2.6, 0), False)
    for x in (xa, xb): B.f([(x, ya, 0), (x, yb, 0), (x, yb, zt), (x, ya, 11.3)], D)
    # Rampe vor dem Tor
    B.f([(m - 2.4, ya + .1, E), (m + 2.4, ya + .1, E), (m + 2.4, ya - 3., E), (m - 2.4, ya - 3., E)], P_); B.f([(m - 2.4, ya - 3., E), (m + 2.4, ya - 3., E), (m + 2.4, ya - 17., .06), (m - 2.4, ya - 17., .06)], P_)
    for s in (-1, 1): x = m + s * 2.4; B.f([(x, ya + .1, 0), (x, ya - 17., 0), (x, ya - 17., .06), (x, ya - 3., E), (x, ya + .1, E)], 'dq'); B.leiste([(x, ya + .1, E + .14), (x, ya - 3., E + .14), (x, ya - 17., .2)], .5, .3, H)
    B.system()
    # Rundtürme beiderseits
    for x, y, r, za, a0, tief in ((-24.1, -28.5, 4.05, 12.4, -pi / 2, 0), (-32., -21.4, 3.8, 13., -pi * .875, 1)):
        P = rundturm(B, x, y, r, 0, za - .4, 16, D, lambda i, a, L: paar(L / 2, 9., .5, 1.9, .66, 'g') if any(nah(a, a0 + k * pi / 4 / .7, .1) for k in (-1.4, 0, 1.4)) else kreuz(L / 2, 4.6, .95, 1.5, 1) if any(nah(a, a0 + k * pi / 4 / .7, .1) for k in (-.7, .7)) else [], pi / 16)
        for z in (E + .14, 8.1): kragen(B, x, y, [(z - .2, r - .05), (z - .1, r + .12), (z + .1, r + .14), (z + .24, r - .05)])
        for i in range(24): a = 2 * pi * i / 24; B.kasten(x + math.cos(a) * (r + .1) - .17, y + math.sin(a) * (r + .1) - .17, za - .95, .34, .34, .6, H)
        kragen(B, x, y, [(za - .45, r - .05), (za - .4, r + .32), (za + .02, r + .32), (za + .05, r - .3)]); B.dreh(x, y, [(za - .02, r + .4), (za + .02, r + .62), (za + .12, r + .62), (za + 1.4, r * .62), (za + 2.3, r * .47)], S); B.dreh(x, y, [(za + 2.25, r * .5), (za + 2.42, r * .49), (za + 2.45, r * .4)], BL); keg(B, x, y, [(za + 2.35, r * .46), (za + 4.6, r * .27), (za + 8.4, .12)], S, 1.9)
    # Treppentürmchen am Hof mit steigenden Fensterbändern
    for x, y in ((-18.4, -21.8), (-23.6, -14.9)):
        r = 1.75; P = rundturm(B, x, y, r, 0, 15.3, 12, H, lambda i, a, L: [fen(L / 2, z + .22 * ((i * 5) % 12 % 6), .56, 1.35, 'r', 1, 1, V) for z in (4.4, 6.9, 9.4)] + fen(L / 2, 13.1, .4, 1.05, 'b', 1, 1, V) if nah(a, -.05 + .2, 1.75) else [])
        for z in (4., 11.7, 12.7): kragen(B, x, y, [(z - .16, r - .05), (z - .08, r + .1), (z + .08, r + .12), (z + .2, r - .05)])
        kragen(B, x, y, [(14.7, r - .05), (15.2, r + .22), (15.45, r + .22), (15.5, r - .4)]); zinnen(B, kreis(x, y, r + .2, 14), 15.4, True, 0, .25, .22, .6, 1.); keg(B, x, y, [(15.6, r - .05), (16.1, 1.1), (16.9, .55), (18.6, .08)], S, .5, 'cu', 8, False)
# ---- Nordflügel: Hofarkaden, Galerien, Uhrgiebel ----
def nordfluegel(B):
    yh, yn = -21., -30.5; f = -25.8; zf = 17.8; ze = 11.4; zg = 8.1; xw, xo = -18., 17.; m = -.9; u0, u1 = -5.3, 3.5
    bogen_ = ((-14.2, 2.6, 3.4), (-10.6, 2.6, 3.4), (-7.2, 2.2, 3.4)); bo = ((5.45, 2.6, 3.5), (8.8, 2.6, 3.5), (12.15, 2.6, 3.5))
    for a, b, bg in ((xw, u0 + .1, bogen_), (u1 - .1, xo, bo)):
        L = b - a; torwand(B, (a, yh), (b, yh), E, zg, D, [(x - a, w, h) for x, w, h in bg])
        for x, w, h in bg: tunnel(B, (x, yh), (x, yh - 2.6), E, w, h, 'pl'); B.wand((x - w / 2 - .1, yh - 2.58), (x + w / 2 + .1, yh - 2.58), E, E + h + .1, 'dq', [lanz(w / 2 + .1, E + .15, 1.5, 2.6, 'hi')])
        # Galerie im Obergeschoss
        B.f([(a, yh + .25, zg), (b, yh + .25, zg), (b, yh - 2.1, zg), (a, yh - 2.1, zg)], 'holz'); B.f([(a, yh + .25, zg - .22), (b, yh + .25, zg - .22), (b, yh + .25, zg), (a, yh + .25, zg)], G); B.f([(a, yh + .25, zg - .22), (b, yh + .25, zg - .22), (b, yh, zg - .22), (a, yh, zg - .22)], G); n = 4; e = L / n
        B.wand((a, yh - 2.), (b, yh - 2.), zg, ze + 1.6, G, [[q for i in range(n) for q in fen(e * (i + .5), zg + .5, 1.3, 1.9, 's', 3, 2, 'ws', 'hi' if i % 2 else 'dim')]]); B.f([(a, yh + .3, ze - .1), (b, yh + .3, ze - .1), (b, yh - 2.05, ze + .3), (a, yh - 2.05, ze + .3)], 'holz')
        for i in range(int(L / .42)): x = a + L * (i + .5) / int(L / .42); B.kasten(x - .12, yh + .08, zg + .12, .24, .07, .72, G)
        for z, h in ((zg + .02, .12), (zg + .84, .14)): B.kasten(a, yh + .02, z, L, .2, h, G)
        for i in range(n + 1):
            x = min(max(a + e * i, a + .12), b - .12); B.kasten(x - .11, yh + .0, zg, .22, .22, ze - zg - .05, G)
            for s in (-1, 1):
                if a < x + s * .9 < b: B.leiste([(x, yh + .11, ze - 1.15), (x + s * .4, yh + .11, ze - .5), (x + s * .95, yh + .11, ze - .22)], .16, .1, G, (0, 1, 0)); B.leiste([(x, yh + .09, ze - 1.15), (x + s * .4, yh + .09, ze - .5), (x + s * .95, yh + .09, ze - .22)], .16, .1, G, (0, -1, 0))
        for i in range(int(L / .3)): x = a + .3 * i; B.f([(x, yh + .62, ze - .5), (x + .15, yh + .62, ze - .68), (x + .3, yh + .62, ze - .5), (x + .3, yh + .62, ze - .22), (x, yh + .62, ze - .22)], G); B.f([(x, yh + .57, ze - .22), (x + .3, yh + .57, ze - .22), (x + .3, yh + .57, ze - .5), (x + .15, yh + .57, ze - .68), (x, yh + .57, ze - .5)], G)       # ausgeschnittenes Traufbrett
        nk = round(L / 1.05); [(B.kasten(x - .09, yh - .1, zg - .42, .18, .33, .24, G, None, G), B.kasten(x - .07, yh - .1, zg - .8, .14, .2, .42, G, None, G)) for x in [a + L * (i + .5) / nk for i in range(nk)]]
    ys = yh + .6; h_ = lambda y: ze - .25 + (ys - y) * (zf - ze + .25) / (ys - f); yt = yn - .35; n_ = lambda y: ze - .25 + (y - yt) * (zf - ze + .25) / (f - yt)
    dach(B, (xw - .4, ys, ze - .25), (xo + 2.6, ys, ze - .25), (xo + 2.6, f, zf), (xw - 2., f, zf), (xw - 2., -22.7, h_(-22.7)), (xw - 1.4, -22.5, h_(-22.5))); dach(B, (xw - 2., yt, ze - .25), (xo + 2.6, yt, ze - .25), (xo + 2.6, f, zf), (xw - 2., f, zf)); B.leiste([(xw - 2., f, zf), (xo + 2.6, f, zf)], .4, .14, BL)
    for x in (xw - 2.2, xo + 2.8): scheibe(B, (x, yh - .2) if x > 0 else (x, yn), (x, yn) if x > 0 else (x, yh - .2), E, [(0, E), (9.3, E), (9.3, 11.4), (9.3 - 4.6, 18.4), (4.7, 18.4), (0, 11.4)], .45, D, (), H)
    # Nordwand zum Zwinger
    L = xo + 3 - 11.4; B.wand((xo + 3., yn), (11.2, yn), 0, ze, D, [lambda L: [ges(7.7), ges(ze - .3), [q for u in (2.2, 6.) for q in paar(u, 8.4, .6, 1.8, .85) + lanz(u, 4.4, .9, 1.9)]]]); B.wand((-13.4, yn), (xw - 2.4, yn), 0, ze, D, [lambda L: [ges(7.7), ges(ze - .3), [q for u in (2.1, 5.) for q in paar(u, 8.4, .6, 1.8, .85) + lanz(u, 4.2, .9, 2.4)]]])
    a, b = 2.9, -4.9; torwand(B, (a, yn), (b, yn), E, ze, D, [(a - m, 3.1, 4.25)], [lambda L: [fries(7.3, .05, L - .05), paar(a - m, 8.5, .62, 1.9, .8, 'r'), ges(ze - .3), [q for u in (1.05, L - 1.05) for q in paar(u, 8.5, .5, 1.7, .66)], lanz(.95, 4., .8, 1.7, 'hi'), tuer(L - .98, 5., 1., 2.1, 'g')]])
    # Zwerchhaus über der Durchfahrt mit geschweiftem Helm
    q = [(m + 1.75, yn - .12), (m - 1.75, yn - .12), (m - 1.75, f), (m + 1.75, f)]; B.zug(q, ze - .3, 13.2, D, lambda i, L: [tuer(L / 2, 11.6, .95, 1.4, 'g')] + [x for k in (-1.2, 1.2) for x in fen(L / 2 + k, 11.8, .3, .9, 'r', 1, 1, V, 'off')] if i == 0 else []); sims(B, q, 11.3, .6); B.dreh(m, yn + 1.65, [(13.05, 1.8), (13.1, 2.15), (13.6, 1.5), (14.5, .85), (15.7, .35), (17., .06)], S, 4); B.stab((m, yn + 1.65, 16.8), (m, yn + 1.65, 17.7), .04, 'cu', 5); B.dreh(m, yn + 1.65, [(17.6, .03), (17.75, .15), (17.9, .03)], 'cu', 6)
    tunnel(B, (m, yh + .8), (m, yn), E, 3.1, 4.25, 'pl')
    # Uhrgiebel
    yv = yh + .8; L = u1 - u0; c = m - u0; P = [(0, 11.7), (.9, 11.7), (c - 2.2, 14.2), (c - 2.2, 16.9), (c - 1.35, 16.9), (c - 1.35, 17.9), (c - .7, 17.9), (c - .7, 19.6), (c + .7, 19.6), (c + .7, 17.9), (c + 1.35, 17.9), (c + 1.35, 16.9), (c + 2.2, 16.9), (c + 2.2, 14.2), (L - .9, 11.7), (L, 11.7)]
    def uhrw(L):
        t = [ges(7.75, .1, c - 1.7), ges(7.75, c + 1.7, L - .1), paar(1.25, 8.6, .55, 1.8, .75, 'g'), paar(L - 1.25, 8.6, .55, 1.8, .75, 'g'), paar(c, 17.6, .34, 1.1, .6, 'g', 'off', V), ringf(c, 8.12, 2.15, 2.75, 'b', .0, .28), streifen(c, 8.12, 1.5, 2.42, .3), tuer(c, 8.12, 1.5, 2.42, 'b', R, 'f', 'hi')[2:]]
        for u in (1.25, L - 1.25): t += [q for v in [1.55 if u < 2 else L - 1.55] for q in ringf(v, 6.1, .6, .6, 'o', .02, .2, V) + nische(v, 6.1, .6, .6, 'o', .12, Z) + ringf(v, 3.95, 1.05, 1.75, 'b', .0, .13) + nische(v, 3.95, 1.05, 1.75, 'b', .28, D)]
        for k in (-1., -.5, 0, .5, 1.): t += nische(c + k, 11.55, .36, 1.5, 'g', .1, V)
        return t
    torwand(B, (u0, yv), (u1, yv), E, 0, D, [(c, 3.1, 4.25)], [uhrw], P); zt = 19.6
    for x, s in ((u0, 1), (u1, -1)): B.f([(x, yv, E), (x, yh - 2.2, E), (x, yh - 2.2, 11.6), (x, yv, 11.7)], D)
    B.platte((u0, yv - .55, 0), (1, 0, 0), (0, 0, 1), sg.Polygon(P[::-1] + [(0, 11.4), (L, 11.4)]).buffer(0), D)
    for p, q in zip(P, P[1:]): B.f([(u0 + p[0], yv, p[1]), (u0 + q[0], yv, q[1]), (u0 + q[0], yv - .55, q[1]), (u0 + p[0], yv - .55, p[1])], H)
    B.f([(u0, yv - .5, 11.68), (u1, yv - .5, 11.68), (u1, yh - 2., 13.6), (u0, yh - 2., 13.6)], S); B.f([(m - 2.1, yv - .5, 11.5), (m - 2.1, f, 11.5), (m - 2.1, f, 17.6), (m - 2.1, yv - .5, 16.)], G); B.f([(m + 2.1, yv - .5, 11.5), (m + 2.1, f, 11.5), (m + 2.1, f, 17.6), (m + 2.1, yv - .5, 16.)], G); B.f([(m - 2.1, yv - .5, 16.), (m + 2.1, yv - .5, 16.), (m + 2.1, f, 17.6), (m - 2.1, f, 17.6)], S)
    B.kasten(m - 1.6, yv - .05, 7.85, 3.2, .75, .22, H); masswerkbruestung(B, [(m - 1.55, yv + .66), (m + 1.55, yv + .66)], 8.05, .65); konsolen(B, [(m - 1.6, yv), (m + 1.6, yv)], 7.87, .8, .6, .3, .75, H, False)
    B.uhr((m, yv + .1, 13.95), (0, 1, 0), .85, 'dark', True, 'gold')
    for s in (-1, 1): x = m + s * 1.55; B.kasten(x - .2, yv - .05, 7.9, .4, .36, 6.6, V); fial(B, x, yv + .13, 14.4, .4, 2.6); B.kasten(u0 + .02 if s < 0 else u1 - .72, yv - .3, E, .7, .62, 9.4, H); x = u0 + .37 if s < 0 else u1 - .37; steh = [(x - .42, yv + .38), (x + .42, yv + .38), (x + .42, yv - .4), (x - .42, yv - .4)]; B.pyramide(steh, 12.6, (x, yv, 13.8), H, .05); B.kasten(u0 + 1.55 - .45 if s < 0 else u1 - 1.55 - .45, yv - .25, E + .5, .9, .55, .28, H); plastik(B, 'figur', u0 + 1.55 if s < 0 else u1 - 1.55, yv + .0, E + .78, 1.45, (0, 1), V)
    B.leiste([(m - 1.5, yv + .14, 14.6), (m, yv + .14, 16.7), (m + 1.5, yv + .14, 14.6)], .24, .2, V, (0, 1, 0)); fial(B, m, yv + .2, 16.4, .3, 1.8)
    # Dachreiter mit Glocke, Gauben, Schornsteine
    x, y = 2.4, f; B.kasten(x - .75, y - .75, 16.6, 1.5, 1.5, 1.9, S); [B.kasten(x + a * .52 - .1, y + b * .52 - .1, 18.4, .2, .2, 1.5, G) for a in (-1, 1) for b in (-1, 1)]; B.dreh(x, y, [(18.75, .3), (18.9, .28), (19.3, .16), (19.45, .05)], 'brz', 8); B.kasten(x - .7, y - .7, 19.8, 1.4, 1.4, .16, G); keg(B, x, y, [(19.9, .95), (20.3, .55), (21.8, .06)], S, .9, n=4)
    for x in (-13.6, -10.9, -8.2): rotgaube(B, x, -22.4, h_(-22.4) - .1, (0, 1), 1.2, 1.35)
    for x in (7.6, 12.2): hgaube(B, x, -22.3, h_(-22.3) - .1, 1., (0, 1), .95, 1.8, 1.5)
    rotgaube(B, -16.3, -28.7, n_(-28.7) - .1, (0, -1), 1.3, 1.4)
    for x in (-15.5, -5.5, 6.2, 14.5): B.kasten(x - .35, f - .35, 17.2, .7, .7, 1.35, 'dq'); B.kasten(x - .45, f - .45, 18.55, .9, .9, .14, H)
def streifen(u, z, w, h, d, n=11):       # Bogen aus roten und hellen Steinen im Wechsel
    zk = h - w / 2; q = []
    for i in range(n): a0, a1 = pi * i / n, pi * (i + 1) / n; K = lambda r, a: (u + r * math.cos(a), z + zk + r * math.sin(a)); q.append({'c': 'rz' if i % 2 else V, 's': [{'p': [K(w / 2 + .01, a0), K(w / 2 + d, a0), K(w / 2 + d, a1), K(w / 2 + .01, a1)]}]})
    for s in (-1, 1): q += [{'c': 'rz' if j % 2 else V, 's': [{'p': [(u + s * (w / 2 + .01), z + zk * j / 4), (u + s * (w / 2 + d), z + zk * j / 4), (u + s * (w / 2 + d), z + zk * (j + 1) / 4), (u + s * (w / 2 + .01), z + zk * (j + 1) / 4)]}]} for j in range(4)]
    return q
def rundb(w, h, k=9): return [(-w / 2, 0), (w / 2, 0)] + [(w / 2 * math.cos(pi * i / k), h - w / 2 + w / 2 * math.sin(pi * i / k)) for i in range(k + 1)]
# ---- Marstallflügel, Zwinger, Rotunde ----
def zwinger(B):
    for x0, x1, s in ((-13.5, -4.8, 1), (2.8, 11.4, -1)):
        yn, ys = -42.2, -29.5; L = x1 - x0; zt = 10.4; m = (x0 + x1) / 2; zf = 16.6
        lang = lambda L: [ges(7.6), ges(zt - .35), [q for i in range(5) for u in [1.6 + 2.35 * i] for q in fen(u, 8.1, .85, 1.75, 'b', 1, 2, R) + ringf(u, 8.1, 1.25, 2.05, 'b', .0, .16) + (lanz(u, 4.4, .7, 1.7) if i % 2 == 0 else [])]]
        B.wand((x0, yn), (x0, ys), 0, zt, D, [lang]); B.wand((x1, ys), (x1, yn), 0, zt, D, [lang])
        gie = lambda L: [ges(7.5), [q for k in (-1, 0, 1) for q in lanz(L / 2 + k * 1.45 + (.5 if s > 0 else -.5), 4.6, .75, 1.7)], tuer((L - 1.4) if s < 0 else 1.4, E, 1.3, 2.6, 'g', 'holz') , [q for k in (-1, 1) for q in fen(L / 2 + k * 1.55, 8., .85, 1.5, 'b', 1, 2, R)], paar(L / 2, 11.5, .62, 1.9, .9, 'g'), schlitz(L / 2, 14., 1.15), [schlitz(L / 2 + k * 2.2, 12.1, .85) for k in (-1, 1)], bogen(L / 2, 11.5, 1.75, 2.2, .2, 'g')]
        scheibe(B, (x1 + .12, yn - .1), (x0 - .12, yn - .1), 0, stufen(L + .24, 11.8, 17.3, 5, 0, 1.3), .55, D, [gie], H); B.sattel(x0, x1, yn + .4, -26., zt, zf, T_, .3, False, (0, 0), True); kamin(B, m + 1.2 * s, -38.5, 15., 18.2, .8)
        for y in (-39.5, -36.5, -33.8): dachluke(B, m - s * 1.9, y, zf - 1.9 * (zf - zt) / (L / 2), (-s, 0))
        if s > 0: rotgaube(B, m - 2.2, -37.5, zf - 2.2 * (zf - zt) / (L / 2) - .1, (-1, 0), 1.5, 1.2)
    # Rotunde (heute Gastraum): Halbrund mit Zinnen und gefaltetem Metalldach
    cx, cy, r = -.6, -52., 12.7; W = [(cx + r * math.cos(a), cy - r * math.sin(a)) for a in np.linspace(0, pi, 25)]; Q = [(cx + r, -49.5)] + W + [(cx - r, -49.5)]
    B.zug(Q, 0, 7.6, D, lambda i, L: paar(L / 2, 5.1, .42, .95, .62, 'g') if 1 <= i < 25 and i % 2 else [], False); sims(B, Q, 2.1, 1., 'dq', False, [(-.05, -2.1), (.3, -2.1), (.26, 0.), (-.05, .35)])
    q = versatz(Q, .3, False)      # Bogenfries aus flachen Segmentbögen, darüber vorkragende Zinnenmauer
    for i, (a, b) in enumerate(zip(q, q[1:])):
        L = math.dist(a, b); B.loch(a, b, 6.2, [(0, 0), (L * .06, 0), *[(L * (.5 - .44 * math.cos(pi * k / 6)), .62 * math.sin(pi * k / 6)) for k in range(1, 6)], (L * .94, 0), (L, 0), (L, 1.7), (0, 1.7)], [], .32, H)
    zinnen(B, Q, 7.9, False, .3, .5, .15, .9, 1.65)
    f = lambda *p: B.f(list(p), BL); A = (cx, -50.6, 9.3); N_ = (cx, cy - r + .4, 8.); rr = r - .2; Rm = [(cx + rr * math.cos(a), cy - rr * math.sin(a)) for a in np.linspace(0, pi, 25)]
    for s in (1, -1):
        tal0 = (cx + s * 6., -50.6, 6.5); i0 = 8 if s > 0 else 16; tal1 = (*Rm[i0], 7.5); [f(A, p_, q_) for K_ in [[tal0] + [(*Rm[i0 + st_ * j], 7.5 + .1 * j) for st_ in [1 if s > 0 else -1] for j in range(5)]] for p_, q_ in zip(K_, K_[1:])]; I = range(0, 8) if s > 0 else range(24, 16, -1); st = 1 if s > 0 else -1
        K = [(cx + s * rr, -50.6, 7.7)] + [(*Rm[i], 7.75) for i in list(I)] ; [f(tal0, p, q_) for p, q_ in zip(K, K[1:] + [tal1])]
        for i in list(I) + [i0]: B.leiste([tal0, (*Rm[i], 7.76 if i != i0 else 7.52)], .08, .07, BL)
        for j in (1, 2, 3): i = i0 + (j if s > 0 else -j); B.leiste([(A[0], A[1], A[2] + .02), (*Rm[i], 7.52 + .1 * j)], .08, .07, BL)
        g = [(cx + s * rr, -50.7), (cx + s * 6., -50.7), (cx, -50.7)]
        for (a, za), (b, zb) in zip(zip(g, (7.6, 6.4, 9.2)), zip(g[1:], (6.4, 9.2))): lo, hi = ((a, za), (b, zb)) if a[0] < b[0] else ((b, zb), (a, za)); L = math.dist(a, b); zm = max(za, zb); B.wand(lo[0], hi[0], E, zm, 'holz', [[x for i_ in range(3) for x in fen(L * (i_ + .5) / 3, E + .5, L / 3 - .5, 2.1, 'r', 2, 1, R, 'hi')]], [(0, zm - lo[1]), (L, zm - hi[1]), (L, zm - E), (0, zm - E)])
    B.leiste([A, (*Rm[12], 7.92)], .3, .12, BL)
    for x, y in ((12.6, -47.6), (-13.8, -47.6)):       # Türmchen an der Rotunde
        rt = 1.75; P = rundturm(B, x, y, rt, 0, 9.85, 12, D, lambda i, a, L: fen(L / 2, 6.3, .3, 1.2, 'r', 1, 1, V, 'off') if i % 4 == 0 else []); konsolen(B, P, 9.8, .7, .28, .26, .9); P2 = kreis(x, y, rt + .32, 16); B.zug(P2, 9.75, 10.6, H); B.f([(*p, 9.76) for p in P2[::-1]], H); B.f([(*p, 10.4) for p in P2], 'rf'); zinnen(B, P2, 10.6, True, 0, .34, .25, .8, 1.05)
    # Hofflächen und Mauern: Zwinger auf Hofhöhe
    pl = [(-25.4, -31.), (-25.4, -49.8), (-14., -49.8), (-13.2, -51.), (12., -51.), (13.4, -48.6), (19.5, -45.), (24., -38.), (24.6, -30.), (24.3, -25.3), (20., -22.)]; B.f([(*p, E - .015) for p in pl], P_)
    mz = E + 1.25; t0 = -19.4; torwand(B, (-14.6, -49.8), (-25.4, -49.8), 0 + E, 8.2, D, [(-14.6 - t0, 3.6, 4.1)], [ges(7.9)][:0] or (), [(0, 7.), (2., 7.), (2., 8.2), (7.6, 8.2), (7.6, 6.2), (10.8, 6.2)]); B.wand((-14.6, -49.8), (-25.4, -49.8), 0, E, 'dq'); L = 10.8
    B.platte((-14.6, -49.1, 0), (-1, 0, 0), (0, 0, 1), sg.Polygon([(0, E), (0, 7.), (2., 7.), (2., 8.2), (7.6, 8.2), (7.6, 6.2), (10.8, 6.2), (10.8, E)]).difference(sg.Polygon([(-14.6 - t0 + x, E - .1 + y) for x, y in _bo_(3.6, 4.2)])), D); B.f([(-25.4, -49.8, E), (-25.4, -49.1, E), (-25.4, -49.1, 6.2), (-25.4, -49.8, 6.2)], D)
    tunnel(B, (t0, -49.8), (t0, -49.1), E, 3.6, 4.1, H); tor(B, (t0, -49.35), (0, -1), E, 3.6, 4.1)
    for (a, b, z) in ((-14.6, -16.6, 7.), (-16.6, -22.2, 8.2), (-22.2, -25.4, 6.2)): B.f([(a, -49.8, z), (b, -49.8, z), (b, -49.1, z), (a, -49.1, z)], H); zinnen(B, [(a, -49.8), (b, -49.8)], z - .02, False, .06, .8, .25, .85, 1.1)
    for a, z0_, z1_ in ((-16.6, 7., 8.2), (-22.2, 6.2, 8.2)): B.f([(a, -49.8, z0_), (a, -49.1, z0_), (a, -49.1, z1_), (a, -49.8, z1_)], D)
    B.f([(t0 - 2.4, -49.7, E), (t0 + 2.4, -49.7, E), (t0 + 2.4, -52., E), (t0 - 2.4, -52., E)], P_); B.f([(t0 - 2.4, -52., E), (t0 + 2.4, -52., E), (t0 + 2.4, -64., .06), (t0 - 2.4, -64., .06)], P_)
    for s in (-1, 1): x = t0 + s * 2.4; B.f([(x, -49.7, 0), (x, -64., 0), (x, -64., .06), (x, -52., E), (x, -49.7, E)], 'dq'); B.leiste([(x, -49.7, E + .12), (x, -52., E + .12), (x, -64., .18)], .45, .28, H)
    mauer(B, [(-25.33, -49.3), (-25.33, -31.6)], 5.6, D); mauer(B, [(24.3, -25.3), (24.6, -30.), (24., -38.), (19.5, -45.), (13.6, -48.4)], 4.7, 'dq')
    # Schuppen im Zwinger
    B.zug([(-25., -39.), (-25., -31.6), (-21.4, -31.6), (-21.4, -39.)][0:0] or [(-24.9, -47.8), (-24.9, -38.6), (-21.2, -38.6), (-21.2, -47.8)], E - .1, 6.2, 'hb', lambda i, L: [q for u in (1.6, 4.6, 7.6) for q in fen(u, 4.4, 1., 1.1, 'r', 2, 1, 'ws')] if i == 2 else []); B.sattel(-24.9, -21.2, -47.8, -38.6, 6.2, 8.9, 'sf', .3, False, (0, 0), False); [B.f([(-24.9, y, 6.1), (-21.2, y, 6.1), (-23.05, y, 8.85)], 'hb') for y in (-47.8, -38.6)]
def mauer(B, pts, z, mat, d=.6):      # Mauer mit Zinnen, innen offen sichtbar
    q = versatz(pts, -d, False)
    for a, b, c, e in zip(pts, pts[1:], q, q[1:]): B.wand(a, b, 0, z, mat); B.f([(*e, E - .1), (*c, E - .1), (*c, z), (*e, z)], mat); B.f([(*a, z), (*b, z), (*e, z), (*c, z)], mat)
    for k in (0, -1): B.f([(*pts[k], 0), (*q[k], 0), (*q[k], z), (*pts[k], z)], mat)
    zinnen(B, pts, z - .04, False, .04, d + .05, .1, .62, 1.5, mat)
# ---- Nordosttor mit Doppelhelm und Brücke ----
def nordosttor(B):
    B.system(21.5, -20.2, .863); a, ya, yb = 4.2, -5.1, 4.3; zt = 16.5
    innen = lambda L: [paar(L / 2 - 2.3, E + 1.3, .5, 1.9, .72, 'r'), fries(9.4, .2, L - .2), auf(L / 2, 7.9, 3., .22, H), kreuz(L / 2 - .1, 8.5, 2.2, 1.9, 3), auf(L / 2, 12., 3.8, 2.4, H, 's'), [q for k in range(4) for q in lanz(L / 2 - 1.2 + .8 * k, 12.2, .55, 1.9 if k in (1, 2) else 1.6)]]
    B.wand((-a, yb), (a, yb), 0, E, D); torwand(B, (-a, yb), (a, yb), E, zt, D, [(a + .5, 3.3, 4.7)], [innen])
    aussen = lambda L: [auf(L / 2 - .5, 8.6, 4.2, .75, H), ges(9.9), [q for k in range(4) for q in kreuz(L / 2 - 2. + 1. * k, 10., .55, 2.2, 1)], [q for k in (-1, 1) for q in paar(L / 2 + k * 1.8, 13.9, .5, 1.5, .7, 'g')], ges(15.9)]
    B.wand((a, ya), (-a, ya), 0, E, 'dq'); torwand(B, (a, ya), (-a, ya), E, zt, D, [(a - .5, 3.3, 4.7)], [aussen]); tunnel(B, (.5, yb), (.5, ya), E, 3.3, 4.7, 'pl')
    for s in (1, -1): laterne(B, .5 + s * 2.35, ya, 6.9, (0, -1)); laterne(B, .5 + s * 2.2, yb, 6.9, (0, 1))
    B.wand((a, yb), (a, ya), 0, zt, D, [lambda L: [ges(15.9), fries(11.4, .2, L - .2), [q for k in (.3, .7) for q in paar(L * k, 13., .5, 1.6, .7, 'g')]]]); B.wand((-a, ya), (-a, yb), 0, zt, D, [lambda L: [ges(15.9), fries(11.4, .2, L - .2), [q for k in (.3, .7) for q in paar(L * k, 13., .5, 1.6, .7, 'g')]]])
    e = .45; z0 = zt - .15; f = lambda *p: B.f(list(p), S); X = a + e
    for s in (1, -1): f((s * X, ya - e, z0), (s * X, yb + e, z0), (0, yb - 2.6, 20.6), (0, ya + 2.6, 20.6))
    for ym, yr, yi in ((2.9 - .4, yb + e, .3), (-2.9 - .4, ya - e, -1.1)):
        c = (0, ym, 24.6); q = [(-X, yr), (X, yr), (X, yi), (-X, yi)]; m = [(p[0] * .52, ym + (p[1] - ym) * .52) for p in q]; zm = 18.7
        for i in range(4): p, r = q[i], q[(i + 1) % 4]; o, t = m[i], m[(i + 1) % 4]; f((*p, z0), (*r, z0), (*t, zm), (*o, zm)); f((*o, zm), (*t, zm), c); B.leiste([(*p, z0 + .02), (*o, zm + .02), (0, ym, 24.6)], .22, .08, BL, (p[0], p[1] - ym, 3.))
        B.dreh(0, ym, [(24.2, .1), (24.6, .08), (24.75, .22), (24.95, .26), (25.15, .22), (25.3, .05)], 'gold', 8); B.stab((0, ym, 25.2), (0, ym, 27.2), .04, 'iron', 5); B.kasten(-.02, ym - .5, 26.6, .04, .75, .34, 'gold')
    B.f([(-X, ya - e, z0), (X, ya - e, z0), (X, yb + e, z0), (-X, yb + e, z0)], 'holz'); [B.kasten(x - .3, -.75, 19.6, .6, .5, 2.1, Z) for x in (-.55, .55)]
    # Brücke mit zwei Bögen über den Graben, danach Rampe
    x0, x1 = -1.9, 2.9; yb0, y1 = ya + .1, ya - 11.; L = yb0 - y1; loe = [[(u + x, y) for x, y in rundb(3.4, 2.35)] for u in (3.2, 7.7)]
    for x, p, q in ((x1, (x1, yb0), (x1, y1)), (x0, (x0, yb0), (x0, y1))):
        G_ = sg.box(0, 0, L, E + .85); [None for _ in ()]; g = G_
        for h in loe: g = g.difference(sg.Polygon([(max(0, min(L, u)), v - .01) for u, v in h]))
        for k in (0, -.45): B.platte((x + k * (1 if x == x1 else -1), yb0, 0), (0, -1, 0), (0, 0, 1), g, D)
        B.leiste([(x - (.22 if x == x1 else -.22), yb0, E + .87), (x - (.22 if x == x1 else -.22), y1, E + .87)], .62, .16, H)
    for h in loe:
        for p, q in zip(h[1:], h[2:] + h[:1]): B.f([(x0, yb0 - p[0], p[1]), (x0, yb0 - q[0], q[1]), (x1, yb0 - q[0], q[1]), (x1, yb0 - p[0], p[1])], 'dq')
    B.f([(x0 + .4, yb0, E), (x1 - .4, yb0, E), (x1 - .4, y1, E), (x0 + .4, y1, E)], P_); y2 = y1 - 12.
    B.f([(x0, y1, E), (x1, y1, E), (x1, y2, .06), (x0, y2, .06)], P_); [B.f([(x, y1, 0), (x, y2, 0), (x, y2, .06), (x, y1, E + (.85 if False else 0))], 'dq') for x in (x0, x1)]
    for x in (x0 + .22, x1 - .22): B.kasten(x - .42, y1 - .42, 0, .84, .84, E + 1.5, D); B.pyramide([(x - .5, y1 + .5), (x + .5, y1 + .5), (x + .5, y1 - .5), (x - .5, y1 - .5)], E + 1.5, (x, y1, E + 2.1), H); B.f([(x - .45, y1 - .01, E + .001), (x + .45, y1 - .01, E + .001), (x + .45, y1 - .01, E + 1.), (x - .45, y1 - .01, E + 1.)], D); B.leiste([(x, y1 - .3, E + .1), (x, y2, .16)], .45, .28, H)
    B.system()
    # Rundtürmchen beiderseits, Verbindungsbau zur Kapelle
    for x, y, zt_, zs in ((29.3, -19.1, 13.2, 19.2), (21.7, -28.05, 12., 18.)):
        r = 1.75; P = rundturm(B, x, y, r, 0, zt_, 12, D, lambda i, a, L: fen(L / 2, 6. + (i % 3) * 1.2, .34, 1.1, 'r', 1, 1, V) if i % 3 == 1 else fen(L / 2, zt_ - 1.2, .42, .75, 'b', 1, 1, R, 'dim' if i % 2 else 'off')); kragen(B, x, y, [(zt_ - 1.6, r - .05), (zt_ - 1.45, r + .1), (zt_ - 1.3, r - .05)]); kragen(B, x, y, [(zt_ - .3, r - .05), (zt_ - .1, r + .2), (zt_ + .05, r + .2), (zt_ + .06, r - .2)]); keg(B, x, y, [(zt_, r + .1), (zt_ + .02, r + .24), (zt_ + .12, r + .24), (zt_ + .9, 1.35), (zt_ + 2.4, .72), (zs, .08)], S, 1.1, 'cu', fahne=False)
    B.prisma([(28., -20.1), (29.6, -18.8), (29., -16.5), (26.5, -18.5)], 0, 11.9, D, S); B.prisma([(22.4, -26.5), (21.4, -28.6), (19.6, -27.), (20.8, -25.)], 0, 11.3, D, S)
    q = [(24.4, -4.5), (33.7, -4.5), (33.7, -12.7), (30.4, -17.), (24., -13.)]
    B.wand(q[0], q[4], 0, 0 + 11.6, D) if False else None; B.wand(q[1], q[2], 0, 12., D, [lambda L: [ges(4.2), ges(11.7), [x for u in (2., 5.6) for x in kreuz(u, 5.2, 1., 2.1) + kreuz(u, 8.8, 1., 2.)]]]); B.wand(q[2], q[3], 0, 12., D, [lambda L: [ges(4.2), ges(11.7), kreuz(L / 2, 5.2, 1.1, 2.1), kreuz(L / 2, 8.8, 1.1, 2.)]]); B.wand((30.4, -17.), (27., -20.), 0, 12., D); B.wand((24.4, -14.6), (24.4, -4.6), 0, 12., D, [lambda L: [ges(7.8), ges(11.7), [x for u in (2.2, 5.6) for x in lanz(u, E + 1.3, .95, 2.4) + paar(u, 8.6, .6, 2., .8, 'r')]]])
    sp = (28.7, -9.5, 17.6); r_ = [(24.05, -4.6), (34.05, -4.6), (34.05, -12.8), (30.6, -17.3), (27.1, -20.3), (24.05, -14.8)]; fi = (28.7, -4., 17.6); g = lambda *p: B.f(list(p), S); zz = 11.85
    g((*r_[0], zz), fi, sp, (*r_[5], zz)); g((*r_[1], zz), fi, sp, (*r_[2], zz)); g((*r_[2], zz), sp, (*r_[3], zz)); g((*r_[3], zz), sp, (*r_[4], zz)); g((*r_[4], zz), sp, (*r_[5], zz)); B.leiste([fi, sp], .36, .12, BL); [B.leiste([(*p, zz + .02), sp], .24, .08, BL, (p[0] - 28.7, p[1] + 9.5, 6)) for p in r_[2:4]]; kamin(B, 28.2, -7.5, 16., 19.2); kamin(B, 31.2, -10.5, 14.6, 18.4)
# ---- Kapelle ----
def kapelle(B):
    ym, xw, xo = -.45, 22.9, 33.8; w = 4.55; zt, zf = 13.9, 21.6; ya, yb = ym - w, ym + w
    # Hofgiebel mit Rosenfenster
    L = 2 * w; gi = lambda L: [ges(8.4), auf(L / 2, 12., 4.4, 4.4, H, 'o'), rose(L / 2, 14.2, 3.6, 8), [q for k in (-1, 0, 1) for q in mass(L / 2 + k * 2., 9., 1.2, 2.4 if k else 2.6, 1, V, 'hi')], lanz(L / 2, 18., .5, 1.5, 'off', V), bogen(L / 2, E, 1.7, 3., .4, 'g'), bogen(L / 2, E, 2.5, 3.5, .3, 'g'), tuer(L / 2, E, 1.7, 3., 'g')]
    B.wand((xw, ya), (xw, yb), 0, .1, D); scheibe(B, (xw, ya), (xw, yb), 0, [(0, 0), (L, 0), (L, zt), (L / 2, zf + .5), (0, zt)], .5, D, [gi], H, False)
    for s in (-1, 1):
        B.leiste([(xw + .25, ym + s * w, zt + .1), (xw + .25, ym, zf + .6)], .7, .2, H); [fial(B, xw - .02, ym + s * w * (1 - k), zt + (zf - zt) * k - .3, .5, 2.7 - k) for k in (.02, .36, .68)]; B.kasten(xw - .35, ym + s * (w - .1) - .4, 0, .8, .8, 13.7, H)
    fial(B, xw + .1, ym, zf + .3, .55, 2.4)
    B.wand((xo + .2, ya), (xw, ya), 0, zt, D, [lambda L: [ges(4.6), ges(zt - .3)]]); B.wand((xw, yb), (xo, yb), 0, zt, D)
    dach(B, (xw + .45, ya - .35, zt - .3), (xo + .2, ya - .35, zt - .3), (xo + .2, ym, zf), (xw + .45, ym, zf)); dach(B, (xw + .45, yb + .35, zt - .3), (xo + .2, yb + .35, zt - .3), (xo + .2, ym, zf), (xw + .45, ym, zf)); B.leiste([(xw + .4, ym, zf + .02), (xo + .2, ym, zf + .02)], .4, .14, BL)
    for i in range(24): x = xw + .8 + (xo - xw - 1.) * i / 23; B.kasten(x - .07, ym - .04, zf + .12, .14, .08, .34, BL)       # Firstkamm
    # Chor aus fünf Seiten mit Wimpergen
    A = [(33.7, 4.1), (37.4, 4.), (39.9, 1.3), (39.9, -2.2), (37.4, -4.9), (33.7, -5.)]; c = np.array([33.9, ym]); n = len(A)
    def chor(i, L): m = L / 2; return [ges(4.6), auf(m, .7, L - 1., 3.1, H, 's'), fen(m, .8, L - 1.3, 2.7, 's', 4, 1, V, 'dim'), auf(m, 5.8, 2.3, .3, H), mass(m, 6.3, 1.75, 6.9, 3, V, 'hi'), bogen(m, 6.3, 1.75, 6.9, .26, 'g'), ges(5.6), nische(m, 14.4, .8, .8, 'o', .15, V, sg.Point(0, .4).buffer(.38, 6).difference(pass_(0, .4, .34, 4)))]
    for i in range(n - 1):
        a, b = np.array(A[i]), np.array(A[i + 1]); L = math.dist(a, b); zg = 17.2; B.giebel(a, b, 0, zt, zg, D, [chor(i, L)]); m = (a + b) / 2; S_ = (*c, zf); nn = (m - c) / np.linalg.norm(m - c)
        for p, q in ((a, m), (m, b)): z = {id(a): zt, id(m): zg, id(b): zt}; P, Q = (*p, z[id(p)]), (*q, z[id(q)]); B.f([P, Q, S_], S); B.leiste([(*(p + nn * .05), P[2] + .1), (*(q + nn * .05), Q[2] + .1)], .5, .18, H, (nn[0] * .2, nn[1] * .2, 1))
        B.leiste([(*m, zg + .05), S_], .26, .1, BL); B.leiste([(*a, zt + .06), S_], .34, .1, BL) if i else None; fial(B, *(m + nn * .05), zg - .1, .3, 1.2)
    for i, (x, y) in enumerate(A):
        n_ = np.array([x, y]) - [35.4, ym]; n_ /= np.linalg.norm(n_)
        if i in (0, 5): n_ = np.array([.35 if i else .35, 1. if i == 0 else -1.]); n_ /= np.linalg.norm(n_)
        w_ = math.atan2(n_[1], n_[0]); pfeiler(B, x, y, n_, .85, [(0, 4.6, 1.75), (4.6, 9.2, 1.25), (9.2, 12.4, .75)], D, H); fial(B, *(np.array([x, y]) + n_ * .36), 12.35, .62, 4.4, V, w_); fial(B, *(np.array([x, y]) + n_ * 1.), 9.1, .4, 2.7, V, w_)
    # Dachreiter: Maßwerklaterne, kupferner Helm
    x, y = 34., ym; O = B.ecke(x, y, .72)[::-1]; B.dreh(x, y, [(20.2, 1.25), (21.6, .8), (22., .74)], BL, 8); B.dreh(x, y, [(21.8, .4), (24.7, .4)], 'dark', 8)
    for p in O: B.kasten(p[0] - .1, p[1] - .1, 21.8, .2, .2, 2.7, BL); fial(B, p[0], p[1], 24.1, .2, 1.4, BL)
    for z in (22., 24.5): B.dreh(x, y, [(z - .1, .5), (z - .05, .92), (z + .1, .92), (z + .15, .5)], BL, 8)
    for a, b in zip(O, O[1:] + O[:1]): m = (np.array(a) + b) / 2 + (np.array(a) + b - 2 * np.array([x, y])) * .06; B.leiste([(*a, 24.5), (*m, 25.5), (*b, 24.5)], .1, .1, BL, (*(m - [x, y]), 0))
    B.dreh(x, y, [(24.5, .72), (25.3, .55), (31.2, .07)], 'cu', 8); B.dreh(x, y, [(31., .06), (31.15, .24), (31.35, .3), (31.55, .24), (31.7, .05)], 'gold', 8); B.stab((x, y, 31.5), (x, y, 33.7), .045, 'gold', 6); B.stab((x - .45, y, 32.9), (x + .45, y, 32.9), .045, 'gold', 6)
# ---- Südostbau mit Achteckturm ----
def suedostbau(B):
    xo, ys = 33.6, 24.4; zt = 13.8; yk = 10.8
    def ost(us, z=None): return lambda L: [ges(3.6), ges(8.7), [q for u in us for q in kreuz(u, 4.9, 1.05, 2.4) + kreuz(u, 9.8, 1.15, 2.4)], [q for u in us for q in fen(u, .9, .8, 1.6, 's', 1, 1, V, 'off')]]
    L = ys - yk; B.wand((xo, ys), (xo, yk), 0, zt, D, [ost((8.2, 12.3)), lambda L: [tuer(2.6, .1, 1.1, 2.3, 's')]]); B.wand((xo - .25, yk + .2), (xo - .25, 3.8), 0, zt, D, [ost((2.6, 5.6))]); B.kasten(xo - .9, yk - .3, 0, 1.05, .75, zt + 1.6, H); B.f([(xo - .24, yk - .3, zt), (xo + .01, yk - .3, zt), (xo + .01, yk - .3, 0), (xo - .24, yk - .3, 0)], D)
    def sued(L):
        u = 5.9; t = [ges(3.4), ges(8.5), fen(u, .9, 2.4, 1.5, 's', 3, 1, V, 'off'), auf(u, 4.5, 4.2, .28, H)]
        for k in range(5): t += lanz(u + (k - 2) * .78, 6.15 if False else 4.85, .58, 2.8 if k in (1, 2, 3) else 2.5, None, R)
        for s in (-1, 1): t += [auf(u + s * 1.62, 9.1, 2.75, 3.75, H, 'g'), fen(u + s * 1.62, 9.6, 2.2, 3., 'b', 3, 2, R, 'hi'), auf(u + s * 1.62, 9., 2.7, .5, V)]
        return t
    x0 = 23.8; B.wand((x0, ys), (xo, ys), 0, zt, D, [sued]); Q = [(x0, ys), (xo, ys), (xo, yk)]; sims(B, Q, zt - .1, .9, H, False); zinnen(B, Q, zt + .1, False, .1, .4, .3, .95, 1.1); konsolen(B, [(x0 + 2.5, ys), (xo, ys)], 8.95, .6, .45, .24, .6, V, False); B.kasten(27.4, ys - .1, 8.95, 6.1, .6, .16, V); masswerkbruestung(B, [(27.4, ys + .5), (33.5, ys + .5)], 9.1, .75)
    n = np.array([1., 1.]) / 2 ** .5; pfeiler(B, xo, ys, n, 1.1, [(0, 3.4, 1.9), (3.4, 7.6, 1.35), (7.6, 12., .7)], D, H); fial(B, *(np.array([xo, ys]) + n * .25), 12.1, .6, 3.7, V, pi / 4)
    O = B.ecke(xo + .02, 19.4, .42)[::-1]; kragen(B, xo + .02, 19.4, [(6.4, .05), (7.2, .4), (7.6, .5), (7.8, .4)]); B.zug(O, 7.7, 16.6, V); sims(B, O, 12.6, .6, V); sims(B, O, 16.5, .7, V); B.dreh(xo + .02, 19.4, [(16.6, .5), (17.1, .36), (19.2, .05)], V, 8)      # gewundene Säule als Schornstein
    # Dächer: Flachdach vorn, Walmdach, Quergiebel zur Kapelle
    y1 = 19.8; B.f([(23., y1 - .5, zt), (xo, y1 - .5, zt), (xo, ys, zt), (23., ys, zt)], 'rf'); xm = 28.4; zf = 18.6; xe = xo - .4; xw = 23.4; f = lambda *p: B.f(list(p), T_); zz = zt + .05
    f((xe, y1, zz), (xe, yk - .4, zz), (xm, yk - .4, zf), (xm, 16.4, zf)); f((xw, y1, zz), (xw, yk - .4, zz), (xm, yk - .4, zf), (xm, 16.4, zf)); f((xw, y1, zz), (xe, y1, zz), (xm, 16.4, zf)); B.leiste([(xm, 16.4, zf), (xm, yk, zf)], .36, .12, BL); [B.leiste([(x, y1, zz + .02), (xm, 16.4, zf + .02)], .28, .1, BL, (np.sign(x - xm), 1, 1.5)) for x in (xe, xw)]
    L = xo - xw + .2; scheibe(B, (xw, yk), (xo - .1, yk), 9., [(0, 9.), (L - .3, 9.), (L - .3, zt + .2), (L / 2 + .1, 20.9), (0, zt + .2)], .45, D, [lanz(L / 2 + .1, 18.9, .45, 1.2, 'off', V)], H); xq = xw + L / 2 + .1; zq = 20.2
    f((xo + .05, yk - .3, zt - .15), (xo + .05, 1., zt - .15), (xq, 1., zq), (xq, yk - .3, zq)); f((xw - .3, yk - .3, zt - .15), (xw - .3, 1., zt - .15), (xq, 1., zq), (xq, yk - .3, zq)); B.leiste([(xq, yk - .3, zq), (xq, 1., zq)], .36, .12, BL); B.leiste([(xo + .08, yk - .3, zt - .2), (xo + .08, 4.4, zt - .2)], .2, .16, BL, (1, 0, 0))
    B.f([(xw - .3, 1., zt - .17), (24.7, 1., zt - .17), (24.7, yk - .3, zt - .17), (xw - .3, yk - .3, zt - .17)], 'holz')
    steingaube(B, xo - .3, 6., zt - .4, (1, 0), 1.5, 1.6, 1.3); kamin(B, 30., 13., 16.2, 20.4, .8, 1.3); kamin(B, 27.2, 6.2, 18., 22.2, .9, 1.2); [B.kasten(x - .3, y - .4, z - .15, .6, .8, .3, 'glm') for x, y, z in ((31.4, 8.6, 16.5), (31.2, 3.8, 16.7), (30.9, 14.6, 16.4))]
    B.f([(22.7, 9.9, zt - .02), (23.7, 9.9, zt - .02), (23.7, 20.2, zt - .02), (22.7, 20.2, zt - .02)], BL)
    # Runder Treppenbau in der Hofecke
    x, y, r = 22.9, 8.2, 3.; P = rundturm(B, x, y, r, 0, 12.6, 16, H, lambda i, a, L: [lanz(L / 2, 4.3, .75, 2.2), kreuz(L / 2, 7.6, .8, 1.5, 1), kreuz(L / 2, 10.1, .8, 1.5, 1)] if nah(a, -2.4, 1.3) else [])
    for z in (7.1, 9.6, 12.3): kragen(B, x, y, [(z - .16, r - .05), (z - .08, r + .12), (z + .1, r + .15), (z + .2, r - .05)])
    keg(B, x, y, [(12.55, r + .1), (12.6, r + .4), (12.75, r + .4), (14.2, 1.7), (15.4, .8), (17., .07)], S, .7, 'cu', fahne=False); B.f([(24.5, 3.9, 0), (24.5, 12., 0), (24.5, 12., 13.7), (24.5, 3.9, 13.7)], D)
    # Achteckturm
    x, y = 24., 25.9; r = 2.95; O = B.ecke(x, y, r)[::-1]; Ou = B.ecke(x, y, r + .28)[::-1]; vis = lambda i, P: P[i][1] + P[(i + 1) % 8][1] > 2 * 24.3
    B.zug(Ou, 0, 4.2, D, lambda i, L: fen(L / 2, 1.3, .34, 1.4, 'r', 1, 1, V, 'off') if vis(i, Ou) else []); [B.f([(*Ou[i], 4.2), (*Ou[(i + 1) % 8], 4.2), (*O[(i + 1) % 8], 4.7), (*O[i], 4.7)], H) for i in range(8)]
    B.zug(O, 4., 9., H, lambda i, L: kreuz(L / 2, 5., .95, 2.4, 2) if vis(i, O) else [])
    B.zug(O, 9., 18.95, H, lambda i, L: [bogen(L / 2, 10.3, .95, 3.5, .24, 'g', H, False), kreuz(L / 2, 10.3, .95, 2.3, 2), nische(L / 2, 12.85, .62, .62, 'o', .12, V, sg.Point(0, .31).buffer(.3, 6).difference(pass_(0, .31, .27, 4))), kreuz(L / 2, 15.3, .95, 1.5, 2), [nische(L * (k + .5) / 3, 17.35, L * .22, .95, 'g', .1, H) for k in range(3)]] if vis(i, O) else [])
    sims(B, O, 14.45, .8); Ob = versatz(O, .85); fr = [i for i in range(8) if vis(i, O) or (O[i][1] + O[(i + 1) % 8][1]) / 2 > 24.2]
    for (P, z), (Q_, w) in (((versatz(O, -.05), 8.1), (versatz(O, .35), 8.6)), ((versatz(O, .35), 8.6), (Ob, 9.1))): [B.f([(*P[i], z), (*P[(i + 1) % 8], z), (*Q_[(i + 1) % 8], w), (*Q_[i], w)], H) for i in range(8)]
    B.f([(*p, 9.1) for p in Ob[::-1]], V); B.zug(Ob, 9.09, 9.28, H); B.f([(*p, 9.28) for p in Ob], H); [masswerkbruestung(B, [versatz(Ob, -.02)[i], versatz(Ob, -.02)[(i + 1) % 8]], 9.28, .85, V, .5) for i in range(8) if (Ob[i][1] + Ob[(i + 1) % 8][1]) / 2 > 24.4]
    Oo = versatz(O, .3); konsolen(B, O, 18.9, .7, .3, .24, .62); B.zug(Oo, 18.85, 19.4, H); B.f([(*p, 18.86) for p in Oo[::-1]], H); keg(B, x, y, [(19.35, r + .3), (19.35, r + .72), (19.5, r + .72), (20.4, r + .2), (34.6, .1)], S, 2.8, n=8)
    for k in range(8): a = pi / 8 + k * pi / 4; q = 1 / math.cos(pi / 8); B.leiste([(x + rr * q * math.cos(a), y + rr * q * math.sin(a), z) for rr, z in ((r + .72, 19.52), (r + .2, 20.42), (.1, 34.6))], .2, .07, BL, (math.cos(a), math.sin(a), .3))
# ---- Terrassen ----
def terrassen(B):
    T = sg.Polygon([(-24.3, 20.), (-24.3, 26.6), (-17.3, 26.6), (-17.1, 32.8), (-7.9, 42.5), (6.4, 42.2), (16.1, 32.6), (16.2, 20.)]); K = sg.Point(-31.2, 22.2).buffer(8.9, 10); U = T.union(K).simplify(.05)
    B.platte((0, 0, E), (1, 0, 0), (0, 1, 0), U, 'asp' if False else P_); C = list(sg.polygon.orient(U, -1.).exterior.coords)[:-1]; haus = sg.box(-33.4, 0, 40, 24.35); n = len(C); lauf = []
    kante = [not haus.contains(sg.Point((C[i][0] + C[(i + 1) % n][0]) / 2, (C[i][1] + C[(i + 1) % n][1]) / 2)) for i in range(n)]; i0 = next(i for i in range(n) if kante[i] and not kante[i - 1]); i = i0
    while kante[i % n]: lauf.append(C[i % n]); i += 1
    lauf.append(C[i % n]); q = versatz(lauf, -.5, False); mz = E + .5
    for j, (a, b, c, d) in enumerate(zip(lauf, lauf[1:], q, q[1:])):
        L = math.dist(a, b); B.wand(a, b, 0, mz, Z, [[x for u in (2., 5.2) for x in ringf(u, .05, 2.1, 2.3, 'b', .0, .25) + oeffn(u, .05, 2.1, 2.3, 'b')]] if abs(a[1] - 26.6) < .1 and abs(b[1] - 26.6) < .1 else ()); B.f([(*d, E), (*c, E), (*c, mz), (*d, mz)], Z); B.f([(*a, mz), (*b, mz), (*d, mz), (*c, mz)], H)
    sims(B, lauf, E - .1, .6, H, False); BA = ((-17.2, 32.7), (-7.9, 42.4), (6.4, 42.1), (16., 32.6)); frei = sg.LineString(lauf).difference(so.unary_union([sg.Point(q).buffer(1.78) for q in BA])); [zinnen(B, list(g.coords), mz - .04, False, .03, .55, .06, .62, 1.3, H) for g in (frei.geoms if hasattr(frei, 'geoms') else [frei]) if g.length > .9]
    for x, y in BA:
        rundturm(B, x, y, 1.6, 0, E + .9, 12, Z); P = kreis(x, y, 1.62, 18); B.f([(*p, E + .55) for p in P], P_); kragen(B, x, y, [(E - .1, 1.55), (E - .02, 1.74), (E + .16, 1.76), (E + .24, 1.55)]); zinnen(B, P, E + .88, True, .1, .38, .1, .7, .85)
def kies(B, x0, y0, x1, y1, z):       # körniger Kies: rissfreier Ausschnitt des Asphaltbilds, gespiegelt aneinandergesetzt (nahtlos)
    if B.karte: return B.f([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], 'kie')
    U, V_, g = (.18 * 3, .52 * 3), (.06 * 3, .94 * 3), 1.5; w, h = (U[1] - U[0]) * g, (V_[1] - V_[0]) * g; nx, ny = math.ceil((x1 - x0) / w), math.ceil((y1 - y0) / h)
    for i in range(nx):
        for j in range(ny):
            X, Y = (x0 + w * i, min(x1, x0 + w * (i + 1))), (y0 + h * j, min(y1, y0 + h * (j + 1))); fu = lambda x: U[0] + (x - X[0]) / g if i % 2 == 0 else U[1] - (x - X[0]) / g; fv = lambda y: V_[0] + (y - Y[0]) / g if j % 2 == 0 else V_[1] - (y - Y[0]) / g; q = [(X[0], Y[1]), (X[1], Y[1]), (X[1], Y[0]), (X[0], Y[0])]; B.net.face([B.T((*p, z)) for p in q], 'ter', [(fu(p[0]), fv(p[1])) for p in q], 0., True)
def blumenkasten(B, x, y, z, l):       # Kasten mit Grün auf der Brüstung
    B.kasten(x - l / 2, y - .02, z, l, .22, .2, G, None, G); rn = np.random.default_rng(int(abs(x) * 10)); k = round(l / .3)
    for i in range(k):
        c = x - l / 2 + l * (i + .5) / k; r = rn.uniform(.15, .21); V_ = [tuple(B.T((c + r * f * math.sin(t) * math.cos(a), y + .09 + r * f * .9 * math.sin(t) * math.sin(a), z + .22 + r * .8 * math.cos(t)))) for t in np.linspace(0, pi * .75, 4) for a in np.linspace(0, 2 * pi, 7)[:-1] for f in [rn.uniform(.85, 1.15)]]; B.net.grid(V_, [[j * 6 + q, j * 6 + (q + 1) % 6, (j + 1) * 6 + (q + 1) % 6, (j + 1) * 6 + q] for j in range(3) for q in range(6)], 'baum', [(p[0], p[2]) for p in V_], 0., True)
def hofausstattung(B):
    z = E - .02; hof = sg.Polygon([(-24.4, -13.), (-20.2, -17.6), (-17.5, -21.), (18., -21.), (22., -16.), (24.4, -13.), (24.4, 10.), (-24.4, 10.)]); turm = sg.box(-6.7, .4, 5.9, 14.); rand = hof.difference(hof.buffer(-1.5, join_style=2)).union(turm.buffer(1.5, join_style=2)).difference(turm).intersection(hof); B.platte((0, 0, z), (1, 0, 0), (0, 1, 0), rand, 'court')
    ein = hof.buffer(-1.5, join_style=2).difference(turm.buffer(1.5, join_style=2))
    for g in (ein.geoms if hasattr(ein, 'geoms') else [ein]):
        C = list(g.exterior.coords); [B.leiste([(*p, z), (*q, z)], .16, .06, H) for p, q in zip(C, C[1:])]
    for x, y in LAMPEN_HOF: kandelaber(B, x, y, E)
    for x, y in LAMPEN_TERR: kandelaber(B, x, y, E, 2.9)
    for x, y in ((-3.4, -.5), (2.4, -.5), (12., 26.6), (15.3, 26.6), ): kuebel(B, x, y, E)
    for x, y in ((-22.6, 9.1), (-11.3, 9.1), (10.1, 9.1), (-9.7, 26.), (7.4, 26.)): kuebel(B, x, y, E, .5, 'kegel')
    for x, y in ((-16.4, -20.2), (-12.4, -20.2), (7.1, -20.2), (10.5, -20.2), (-23.4, -.2), (23.4, -7.6), (-7.6, 7.6)): kuebel(B, x, y, E, .38)
    if not B.karte: [blumenkasten(B, x, y, z, l) for x, y, z, l in ((-14.8, -20.94, 8.98, 1.5), (-9.4, -20.94, 8.98, 1.5), (6.6, -20.94, 8.98, 1.5), (12.4, -20.94, 8.98, 1.5), (-.9, -19.62, 8.72, 1.8))]
    for x, y, n in ((-17., 9.2, (0, -1)), (13.2, 9.2, (0, -1)), (-23.6, -4., (1, 0)), (-12.2, 34., (-.7, -.7)), (9.8, 34.6, (.7, -.7))): bank(B, x, y, E, np.array(n) / np.linalg.norm(n))
def bruecke_lampe(B, k): B.system(21.5, -20.2, .863); x = (-1.68, 2.68)[k]; B.dreh(x, -16., [(E + 2., .16), (E + 2.12, .16), (E + 2.2, .06), (E + 2.55, .05)], 'dark', 8); leuchte(B, x, -16., E + 2.55, 1.3); B.system()
LAMPEN_HOF = ((-14., -12.5), (11.5, -12.), (-14.5, 2.5), (13.5, 2.5)); LAMPEN_TERR = ((-13., 32.6), (12.6, 32.2), (-1., 39.6)); LAMPEN_ZW = ((-1., -47.6), (-18.8, -39.), (15.6, -37.))
def bau(B):
    global BL, T_
    BL, T_ = ('blei', 'sl') if B.karte else ('kbr', 'sf'); anbringen(B)
    kies(B, -25., -23.5, 25., 10.6, E - .05)
    hauptturm(B); suedfluegel(B); suedwestturm(B); westfluegel(B); nordwesttor(B); nordfluegel(B); zwinger(B); nordosttor(B); kapelle(B); suedostbau(B); terrassen(B); hofausstattung(B); [kandelaber(B, x, y, E) for x, y in LAMPEN_ZW]; [bruecke_lampe(B, k) for k in (0, 1)]
