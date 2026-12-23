# Neues Rathaus (Eggert/Halmhuber, 1901–13): Grundriss und Höhen aus Höhenmodell/Luftbild (LGLN, z = 0 ist der Platz im Norden), Gliederung nach Fotos aller Seiten (Wikimedia Commons)
# Bildhauerarbeiten (Löwen, Friese, Wappen …) kommen als Netze aus neuesRathaus.npz, erzeugt von neuesRathaus_plastik.py
from modell import *
BLICK = -1.1
D, H, S, K, R, DU = 'sg', 'st', 'tl', 'cu', 'zugd', 'dark'          # Quader, Werkstein, Ziegel, Kupfer, Fensterrahmen
LICHT = {'': 1., ' off': 0., ' dim': .5, ' hi': 1.9}
P2 = sg.Polygon
def _aus(s, t, m): u = np.array(t) - np.array(s); return (-u[1] * m[0] + u[0] * m[1]) > 0
def _o(w, h, art='b'): return bo(w, h, art)
def bo(w, h, art): import modell; return modell._bo(w, h, art)
def rk(x0, z0, x1, z1): return sg.box(min(x0, x1), min(z0, z1), max(x0, x1), max(z0, z1))
def kreis(x, z, r, n=14): return P2([(x + r * math.cos(2 * pi * i / n), z + r * math.sin(2 * pi * i / n)) for i in range(n)])
def boeg(x, z, w, h, art='b'): return P2([(x + a, z + b) for a, b in bo(w, h, art)]).buffer(0)
def linie(P, b, rund=False): return sg.LineString(P).buffer(b / 2, cap_style=1 if rund else 2, join_style=2, mitre_limit=2., quad_segs=2)
def kon(p, q, k, n=5): # geschwungene Linie von p nach q; k = Bauch (links der Richtung)
    p, q = np.array(p, float), np.array(q, float); d = q - p; c = (p + q) / 2 + np.array([-d[1], d[0]]) * k * 2; return [tuple((1 - t) ** 2 * p + 2 * t * (1 - t) * c + t * t * q) for t in np.linspace(0, 1, n + 1)]
def schnecke(x, z, r, a0, um, n=13, ende=.25): return [(x + r * (1 - (1 - ende) * t) * math.cos(a0 + um * 2 * pi * t), z + r * (1 - (1 - ende) * t) * math.sin(a0 + um * 2 * pi * t)) for t in np.linspace(0, 1, n)]
def keile(x, z, r, r1, r2, n, a0=0., a1=pi):          # Keilsteine eines Bogens, abwechselnd lang und kurz
    G = [];
    for i in range(n): a, b = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n; q = r2 if i % 2 == 0 else r1; G.append(P2([(x + s * math.cos(t), z + s * math.sin(t)) for s, t in ((r, a), (q, a), (q, b), (r, b), (r, (a + b) / 2))]))
    return so.unary_union([g.buffer(.004, join_style=2) for g in G])
# ---- Profile: (Ausladung, Höhe) von unten nach oben ----
HG = [(0, -.62), (.10, -.56), (.10, -.40), (.34, -.32), (.44, -.14), (.52, -.12), (.52, 0.), (0, .10)]
GG = [(0, -.16), (.13, -.08), (.20, .0), (.20, .08), (0, .17)]
KG = [(0, -.12), (.14, -.02), (.14, .06), (0, .12)]
SO = [(0, -.05), (.16, .02), (.0, .22)]
KANTE = math.radians(33)
def laeufe(T, zu):     # Knickstellen eines Zuges: Listen von Punktnummern, innerhalb derer weich schattiert wird
    n = len(T); L = []; cur = [0]
    for i in range(1, n if not zu else n + 1):
        cur.append(i % n)
        if i % n != (n - 1 if not zu else 0) or zu and i < n:
            a, b, c = T[(i - 1) % n], T[i % n], T[(i + 1) % n]; d, e = np.subtract(b, a), np.subtract(c, b); w = np.linalg.norm(d) * np.linalg.norm(e)
            if w > 0 and (d @ e) / w < math.cos(KANTE): L.append(cur); cur = [i % n]
    if len(cur) > 1: L.append(cur)
    return L
def streifen(B, X, Y, mat, teil=2.6):    # Band zwischen zwei gleich langen Punktzügen, lange Stücke geteilt
    V, uv, F = [], [], []; s = 0.
    for i in range(len(X)):
        a, b = np.array(X[i], float), np.array(Y[i], float); k = 1
        if i:
            pa, pb = np.array(X[i - 1], float), np.array(Y[i - 1], float); L = max(np.linalg.norm(a - pa), np.linalg.norm(b - pb))
            if L < 1e-5: continue
            k = max(1, round(L / teil)) if bau.FEIN else 1
        for j in range(1, k + 1):
            t = j / k; p, q = (pa + (a - pa) * t, pb + (b - pb) * t) if i else (a, b); s += L / k if i else 0; q_ = max(1, round(np.linalg.norm(q0 - p0) / teil)) if False else 1; V += [B.T(p), B.T(q)]; uv += [(s, 0.), (s, float(np.linalg.norm(q - p)))]
    for i in range(len(V) // 2 - 1): F.append([2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1])
    if F: B.net.grid([tuple(v) for v in V], F, mat, uv, 0., True)
def gehr(P, zu):         # Gehrungsrichtungen im Grundriss (Außenseite rechts in Laufrichtung, wie wand())
    n = len(P); M = []
    for i in range(n):
        a = np.subtract(P[i], P[i - 1]) if i or zu else None; b = np.subtract(P[(i + 1) % n], P[i]) if i < n - 1 or zu else None; a = b if a is None else a; b = a if b is None else b; na, nb = [np.array([-v[1], v[0]]) / np.linalg.norm(v) for v in (a, b)]; m = na + nb; M.append(m / max(.35, (m @ na)))
    return M
def sims(B, P, z, prof, mat=H, zu=False, k=1.):   # profiliertes Gesims um einen Grundrisszug
    P = [tuple(map(float, p[:2])) for p in P]; M = gehr(P, zu); L = laeufe(P, zu)
    for (h0, z0), (h1, z1) in zip(prof, prof[1:]):
        for l in L: streifen(B, [(*(np.array(P[i]) + M[i] * h0 * k), z + z0 * k) for i in l], [(*(np.array(P[i]) + M[i] * h1 * k), z + z1 * k) for i in l], mat)
    if not zu:
        for i in (0, -1): B.f([(*(np.array(P[i]) + M[i] * h * k), z + q * k) for h, q in prof], mat)
def zahn(B, a, b, z, ab=.62, br=.26, ho=.24, t=.26, mat=H, rand=.2, h0=0.):     # Reihe kleiner Konsolen unter einem Gesims
    a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; n = np.array([-u[1], u[0]]); k = max(1, int((L - 2 * rand) / ab))
    for i in range(k):
        m = a + u * (rand + (L - 2 * rand) * (i + .5) / k); Q = lambda s, h, y: (*(m + u * s * br / 2 + n * h), y); t_ = h0 + t; B.f([Q(-1, t_, z - ho), Q(1, t_, z - ho), Q(1, t_, z), Q(-1, t_, z)], mat); B.f([Q(-1, h0, z - ho * 1.25), Q(1, h0, z - ho * 1.25), Q(1, t_, z - ho), Q(-1, t_, z - ho)], mat)
        for s in (-1, 1): B.f([Q(s, h0, z - ho * 1.25), Q(s, t_, z - ho), Q(s, t_, z), Q(s, h0, z)], mat)
def dr(B, x, y, prof, mat, seg=0, z=0., lit=0., deckel=True, a0=0., bog=1.):          # Drehkörper, weich schattiert, Kanten nur an Profilknicken; bog = Teil des Kreises
    r = max(p[1] for p in prof); seg = seg or (6 if r < .09 else 8 if r < .3 else 12 if r < .8 else 16 if r < 1.6 else 24 if r < 3 else 36); pr = [(b, a + z) for a, b in prof]; f = 1 / math.cos(pi / seg) ** .5
    if bau.FEIN: q = [pr[0]]; [q.extend(tuple(np.array(a) + (np.array(b) - a) * j / k) for j in range(1, k + 1)) for a, b in zip(pr, pr[1:]) for k in [max(1, round(math.dist(a, b) / 2.6))]]; pr = q
    for l in laeufe(pr, False):
        V, uv = [], []
        for i in l: V += [B.T((x + pr[i][0] * f * math.cos(a0 + bog * 2 * pi * a / seg), y + pr[i][0] * f * math.sin(a0 + bog * 2 * pi * a / seg), pr[i][1])) for a in range(seg + 1)]; uv += [(2 * pi * r * a / seg, pr[i][1]) for a in range(seg + 1)]
        B.net.grid([tuple(v) for v in V], [[j * (seg + 1) + a, j * (seg + 1) + a + 1, (j + 1) * (seg + 1) + a + 1, (j + 1) * (seg + 1) + a] for j in range(len(l) - 1) for a in range(seg)], mat, uv, lit, True)
    if deckel and pr[-1][0] > .03: B.net.face([B.T((x + pr[-1][0] * f * math.cos(a0 + bog * 2 * pi * a / seg), y + pr[-1][0] * f * math.sin(a0 + bog * 2 * pi * a / seg), pr[-1][1])) for a in range(seg)], mat, None, lit)
def kugel(B, x, y, z, r, mat=H, hals=True): dr(B, x, y, ([(z - r * .3, r * .5), (z, r * .42)] if hals else [(z, r * .1)]) + [(z + r * (1 - math.cos(t)), r * math.sin(t)) for t in np.linspace(.42, pi - .12, 6)], mat, 10, deckel=False)
def saeule(B, x, y, z0, z1, r, mat=H, kap=True, basis=True):      # Säule mit attischer Basis, Schwellung und Blattkapitell
    hk = r * 1.75 if kap else 0; b = [(z0 + r * .35, r * 1.36), (z0 + r * .55, r * 1.36), (z0 + r * .7, r * 1.1), (z0 + r * .9, r * 1.2), (z0 + r * 1.05, r)] if basis else [(z0, r)]
    if basis: B.kasten(x - r * 1.45, y - r * 1.45, z0, r * 2.9, r * 2.9, r * .35, mat)
    dr(B, x, y, b + [(z0 + (z1 - z0) * .45, r * .98), (z1 - hk - r * .2, r * .84), (z1 - hk - r * .1, r * .96), (z1 - hk, r * .88)], mat, 12 if r < .6 else 16, deckel=False)
    if kap: setz(B, 'kapitell', (x, y, z1 - hk), (1, 0), r * .86, r * hk / (r * 1.62) if False else hk / 1.62)
_np = {}
def setz(B, name, o, u, k=1., kz=None, spiegel=False, mat=H, n=None, ky=None):        # Plastik setzen: Ursprung o, Richtung u = nach rechts von vorn gesehen
    if not _np: _np.update(np.load(os.path.join(bau.ROOT, 'blender/modelle/neuesRathaus.npz')))
    V, F = _np['v_' + name], _np['f_' + name]; u = np.array(u, float)[:2]; u /= np.linalg.norm(u); n = np.array([-u[1], u[0]]) if n is None else np.array(n, float); kz = k if kz is None else kz; ky = k if ky is None else ky; m = -1 if spiegel else 1
    B.net.grid([tuple(B.T((o[0] + u[0] * p[0] * k * m + n[0] * p[1] * ky, o[1] + u[1] * p[0] * k * m + n[1] * p[1] * ky, o[2] + p[2] * kz))) for p in V], [tuple(int(i) for i in (t[::-1] if spiegel else t)) for t in F], mat, [(float(p[0] * k), float(p[2] * kz)) for p in V], 0, True)
class Wd:          # eigene Wand: Außenseite rechts in Laufrichtung (Westen → Süden → Osten → Norden); x entlang, z absolut, h = vor der Wand
    def __init__(s, B, a, b, mat=D):
        s.B = B; s.a, b = np.array(a, float)[:2], np.array(b, float)[:2]; s.L = math.dist(s.a, b); s.u = (b - s.a) / s.L; s.n = np.array([-s.u[1], s.u[0]]); s.mat = mat; s.loecher = []
    def p(s, x, z, h=0.): return (*(s.a + s.u * x + s.n * h), z)
    def fl(s, G, h, mat, lit=0.):
        if not G.is_empty: s.B.platte((*(s.a + s.n * h), 0), (*s.u, 0), (0, 0, 1), G, mat, lit, (*s.n, 0))
    def ext(s, G, h0, h1, mat, hinten=False, vorn=True, innen=True):      # Fläche als Körper von h0 bis h1
        if G.is_empty: return
        if vorn: s.fl(G, h1, mat)
        if hinten: s.fl(G, h0, mat)
        for g in (G.geoms if hasattr(G, 'geoms') else [G]):
            if g.geom_type != 'Polygon': continue
            for r in [g.exterior, *(g.interiors if innen else [])]:
                C = [tuple(q) for q in r.coords][:-1]; C = [q for i, q in enumerate(C) if math.dist(q, C[i - 1]) > 1e-3]
                if len(C) < 3: continue
                for l in laeufe(C, True):
                    m = max(1, round(abs(h1 - h0) / 2.6)) if bau.FEIN else 1
                    for j in range(m): e0, e1 = h0 + (h1 - h0) * j / m, h0 + (h1 - h0) * (j + 1) / m; streifen(s.B, [s.p(*C[i], e0) for i in l], [s.p(*C[i], e1) for i in l], mat)
    def box(s, x0, x1, z0, z1, h, mat=H, h0=0.): s.ext(rk(x0, z0, x1, z1), h0, h, mat)
    def zug(s, P, prof, mat=H, zu=False):        # Profil (quer, vor) entlang eines Zuges in der Wandebene; quer > 0 liegt links der Laufrichtung
        P = [q for i, q in enumerate(P) if not i or math.dist(q, P[i - 1]) > 1e-3]; M = gehr(P, zu)
        for (w0, h0), (w1, h1) in zip(prof, prof[1:]):
            for l in laeufe(P, zu): streifen(s.B, [s.p(*(np.array(P[i]) + M[i] * w0), h0) for i in l], [s.p(*(np.array(P[i]) + M[i] * w1), h1) for i in l], mat)
    def sims(s, z, prof, x0=0., x1=None, mat=H, k=1.): sims(s.B, [s.a + s.u * x0, s.a + s.u * (s.L if x1 is None else x1)], z, prof, mat, False, k)
    def zahn(s, z, x0=0., x1=None, **k): zahn(s.B, s.a + s.u * x0, s.a + s.u * (s.L if x1 is None else x1), z, **k)
    def setz(s, name, x, z, h=0., k=1., **kw): setz(s.B, name, s.p(x, z, h), s.u, k, **kw)
    def kons(s, x, z0, z1, b, t, mat=H, h0=0.):       # geschwungene Konsole
        d = z1 - z0; Q = [(0, z0), (t * .12, z0), (t * .22, z0 + d * .12), (t * .20, z0 + d * .38), (t * .42, z0 + d * .62), (t * .92, z0 + d * .76), (t, z0 + d * .86), (t, z1), (0, z1)]
        streifen(s.B, [s.p(x - b / 2, z, h0 + h) for h, z in Q[:-1]], [s.p(x + b / 2, z, h0 + h) for h, z in Q[:-1]], mat); [s.B.f([s.p(x + v * b / 2, z, h0 + h) for h, z in Q], mat) for v in (-1, 1)]
    def bogen(s, x, z, w, h, prof, mat=H, art='b', fuss=True):      # Profil um einen Bogen (innen → außen)
        P = [(x + a, z + b) for a, b in bo(w, h, art)]; P = P[1:] + P[:1] if fuss else P[2:]; s.zug(P, [(-a, b) for a, b in prof], mat)
    def fertig(s, G):
        if s.loecher: G = G.difference(so.unary_union(s.loecher))
        s.fl(G, 0., s.mat)
    # ---- Fenster: tiefe Laibung, Glas, Holzrahmen, Steinkreuz, verzahnte Einfassung, Sohlbank ----
    def loch(s, P, tief, mat=H, rueck=None):
        s.loecher.append(P); s.ext(P, -tief, 0, mat, False, False)
        if rueck: s.fl(P, -tief, rueck)
    def glas(s, P, h, lit=None):
        for g in (P.geoms if hasattr(P, 'geoms') else [P]): s.B.f([s.p(*q, h) for q in list(g.exterior.coords)[:-1]], 'wn', LICHT[_lit() if lit is None else lit])
    def gitter(s, P, h, xs, zs, b, mat, rand=.07, mehr=()):       # flache Sprossen
        L = [sg.LineString([(x, P.bounds[1] - 1), (x, P.bounds[3] + 1)]).buffer(b / 2, cap_style=2) for x in xs] + [sg.LineString([(P.bounds[0] - 1, z), (P.bounds[2] + 1, z)]).buffer(b / 2, cap_style=2) for z in zs] + list(mehr); G = so.unary_union(L + ([P.difference(P.buffer(-rand, join_style=2))] if rand else [])).intersection(P); s.fl(G, h, mat)
    def fe(s, x, z, w, h, art='b', kreuz=0, quad=True, lit=None, r=R, tief=.42, sohl=True, rahm=True, nx=2, stein=H):       # kreuz: 0 = Holzfenster, 1 = steinerner Kämpfer, 2 = Steinkreuz
        P = boeg(x, z, w, h, art); s.loch(P, tief, stein if rahm else s.mat); s.glas(P, -tief + .03, lit); zk = z + (h - w * .5 if art == 'b' else h - w * .3 if art == 's' else h * .62)
        X = [x - w / 2 + w * i / nx for i in range(1, nx)] + ([x - w / 4, x + w / 4] if kreuz == 2 and nx == 2 and w > 1.4 else []); s.gitter(P, -tief + .075, X, [zk] + ([(z + zk) / 2 + .1] if h > 2.4 else []) + ([zk + w * .24] if art == 'b' and w > 1.4 else []), .055, r, .085)
        if kreuz: G = [rk(x - w / 2 - .01, zk - .09, x + w / 2 + .01, zk + .10)] + ([rk(x - .10, z, x + .10, z + h)] if kreuz == 2 else []); s.ext(so.unary_union(G).intersection(P), -tief + .1, -.12, stein)
        if rahm:
            G = [P.buffer(.24, join_style=2, mitre_limit=1.5)]
            if quad: G += [rk(x + v * w * .4, z + .46 * k, x + v * (w / 2 + (.62 if k % 2 else .38)), z + .46 * (k + 1)) for v in (-1, 1) for k in range(max(1, int((zk - z) / .46)))]
            if art == 'b' and quad: G += [keile(x, zk, w / 2, w / 2 + .3, w / 2 + .42, 7)]
            s.ext(so.unary_union(G).difference(P).intersection(rk(x - w, z, x + w, z + h * 2)).simplify(.004), 0, .08, stein, innen=False)
            if art == 'b': s.ext(P2([(x - .13, z + h - .04), (x + .13, z + h - .04), (x + .20, z + h + .5), (x - .20, z + h + .5)]), .02, .17, stein)
        if sohl: s.ext(rk(x - w / 2 - .34, z - .24, x + w / 2 + .34, z), 0, .2, stein)
    def fries(s, x, z, w=3.7, nr=0, h=1.15, rahm=True):           # figürliches Friesfeld
        k = w / 3.7 if nr < 3 else w / 1.6; s.fl(rk(x - w / 2, z, x + w / 2, z + h), .035, 'dh'); s.setz(('fries%d' % nr) if nr < 3 else 'feld%d' % (nr - 3), x, z + .03, .03, k, kz=(h - .03) / 1.15, ky=1., spiegel=(int(abs(x) * 7) % 2 == 1))
        if rahm: s.ext(rk(x - w / 2 - .12, z - .02, x + w / 2 + .12, z + h + .06).difference(rk(x - w / 2, z + .05, x + w / 2, z + h)), 0, .16, H)
    def balkon(s, x, z, w, t, h=.62, kon_=True):        # kleiner Balkon mit durchbrochener Brüstung auf Konsolen
        G = rk(x - w / 2, z, x + w / 2, z + h); O = [g for i in range(3) for g in [kreis(x + (i - 1) * w * .27, z + h * .5, h * .27, 10)]]; s.ext(G.difference(so.unary_union(O)), t - .14, t, H); s.fl(rk(x - w / 2, z, x + w / 2, z + h), t - .16, 'dh'); s.box(x - w / 2 - .08, x + w / 2 + .08, z - .2, z, t + .08); s.box(x - w / 2 - .06, x + w / 2 + .06, z + h, z + h + .12, t + .06, H, 0.); [s.B.f([s.p(x + v * w / 2, z, 0), s.p(x + v * w / 2, z, t), s.p(x + v * w / 2, z + h, t), s.p(x + v * w / 2, z + h, 0)], H) for v in (-1, 1)]
        if kon_: [s.kons(x + v * w * .38, z - 1., z - .18, .3, t * .85) for v in (-1, 1)]
def bal(B, P, z, h=1., mat=H, ab=.36, zu=False, pf=True):      # Balustrade: Sockel- und Deckplatte, gedrehte Docken, Pfosten
    q = list(P) + ([P[0]] if zu else [])
    for a, b in zip(q, q[1:]):
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; w = Wd(B, a, b)
        for z0, z1, t in ((z, z + .16, .16), (z + h - .16, z + h, .19)): c = [(-t, z0), (t, z0), (t, z1), (-t, z1)]; [streifen(B, [(*(a + w.n * c[i][0]), c[i][1]), (*(b + w.n * c[i][0]), c[i][1])], [(*(a + w.n * c[(i + 1) % 4][0]), c[(i + 1) % 4][1]), (*(b + w.n * c[(i + 1) % 4][0]), c[(i + 1) % 4][1])], mat) for i in range(4)]
        n = max(2, int((L - .3) / ab)); [dr(B, *(a + u * (.15 + (L - .3) * (i + .5) / n)), [(z + .15, .075), (z + h * .30, .125), (z + h * .52, .06), (z + h * .70, .06), (z + h - .15, .095)], mat, 6, deckel=False) for i in range(n)]
    if pf:
        for a in P: B.kasten(a[0] - .22, a[1] - .22, z, .44, .44, h + .1, mat)
def obelisk(B, x, y, z, h, b=.7): B.kasten(x - b * .72, y - b * .72, z, b * 1.44, b * 1.44, h * .16, H); B.kasten(x - b * .85, y - b * .85, z + h * .16, b * 1.7, b * 1.7, h * .035, H, H, H); q = [(x - b / 2, y + b / 2), (x + b / 2, y + b / 2), (x + b / 2, y - b / 2), (x - b / 2, y - b / 2)]; t = [(x + (a - x) * .45, y + (c - y) * .45) for a, c in q]; [B.f([(*q[i], z + h * .19), (*q[(i + 1) % 4], z + h * .19), (*t[(i + 1) % 4], z + h * .9), (*t[i], z + h * .9)], H) for i in range(4)]; B.pyramide(t, z + h * .9, (x, y, z + h), H, 0)
def rohr(B, x, y, z0, z1, kopf=(0, 0)):      # Fallrohr mit Rinnenkessel und Schellen
    B.stab((x, y, z0), (x, y, z1 - .7), .075, 'patd', 6); dr(B, x, y, [(z1 - .75, .08), (z1 - .55, .13), (z1 - .3, .24), (z1, .26)], 'patd', 8); [dr(B, x, y, [(z, .08), (z + .02, .11), (z + .10, .11), (z + .12, .08)], 'patd', 6, deckel=False) for z in np.arange(z0 + 1.6, z1 - 1.5, 3.2)]
def bossen(B, x, y, z0, z1, b=1.5, h=.58, v=.16):    # Eckquader mit Fase, abwechselnd lang und kurz (Kasten um die Mauerecke)
    k = max(1, round((z1 - z0) / h)); h = (z1 - z0) / k
    for i in range(k):
        q = b / 2 + (0 if i % 2 else -.16); f = .07; z = z0 + h * i; Q = lambda e: [(x - e, y + e), (x + e, y + e), (x + e, y - e), (x - e, y - e)]; r = [(q - f, z + .02), (q, z + .02 + f), (q, z + h - .02 - f), (q - f, z + h - .02)]
        for (e0, a), (e1, c) in zip(r, r[1:]): [B.f([(*Q(e0)[j], a), (*Q(e0)[(j + 1) % 4], a), (*Q(e1)[(j + 1) % 4], c), (*Q(e1)[j], c)], H) for j in range(4)]
    B.kasten(x - b / 2 + .24, y - b / 2 + .24, z0, b - .48, b - .48, z1 - z0, H)
def frei(B, M, n, P, z0, kern=D, dick=.8, rand=.17, vor=.14, bau_=None, mat=H):      # freistehender Giebel: M Mitte im Grundriss, n nach außen, P halber Umriss [(x, z)…] von der Traufe zur Spitze; bau_(w, m) schmückt die Vorderseite
    M, n = np.array(M, float), np.array(n, float); br = max(p[0] for p in P); u = np.array([n[1], -n[0]]); a, b = M - u * br, M + u * br
    if not _aus(a, b, n): a, b = b, a
    w = Wd(B, a, b, kern); zu = min(p[1] for p in P); U = [(br - x, z) for x, z in P] + [(br + x, z) for x, z in P[::-1]]; G = P2(U + [(2 * br, z0), (0, z0)]).buffer(0)
    if bau_: bau_(w, br)
    w.fertig(G); w.fl(G.intersection(rk(-1, zu - .5, 2 * br + 1, 999)), -dick, kern); C = P2(U + [(2 * br, zu - 3), (0, zu - 3)]).buffer(0)
    A = C.buffer(rand * .6, join_style=2, mitre_limit=1.6).difference(C.buffer(-rand, join_style=2, mitre_limit=1.6)).intersection(rk(-2, zu, 2 * br + 2, 999)); w.ext(A, -dick - vor, vor, mat, True); return w
def uhr(B, p, n, r, art):        # Zifferblatt mit römischen Ziffern; art 'nord' (Goldring, helle Felder) oder 'sued' (schwarzer Kranz, dunkle Mitte)
    n = np.array([*n, 0.]); n /= np.linalg.norm(n); u = np.array([n[1], -n[0], 0.]); u = np.cross(n, [0, 0, 1.]); p = np.array(p, float); o = tuple(p); w = lambda G, h, m, l=0.: B.platte(p + n * h, u, (0, 0, 1), G, m, l, n)
    c = lambda q, k=40: P2([(q * math.cos(2 * pi * i / k), q * math.sin(2 * pi * i / k)) for i in range(k)]); w(c(r), .05, 'dark' if art == 'sued' else 'uhrd', 0 if art == 'sued' else 1.)
    if art == 'sued': w(c(r * .60), .09, 'uhrg'); w(c(r * .63).difference(c(r * .59)), .13, 'gold'); w(c(r * 1.03).difference(c(r * .97)), .13, 'gold')
    else: w(c(r * 1.16).difference(c(r * .95)), .13, 'gold'); w(c(r * .57).difference(c(r * .52)), .10, 'gold'); w(so.unary_union([sg.LineString([(r * .54 * math.cos(a), r * .54 * math.sin(a)), (r * .98 * math.cos(a), r * .98 * math.sin(a))]).buffer(r * .012) for a in np.arange(12) * pi / 6 + pi / 12]), .09, 'gold')
    q0, q1 = (.66, .95) if art == 'sued' else (.61, .91); ZI = {1: 'I', 2: 'II', 3: 'III', 4: 'IIII', 5: 'V', 6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X', 11: 'XI', 12: 'XII'}; b = r * (.036 if art == 'sued' else .026)
    for i, t in ZI.items():
        a = i * pi / 6; e = np.array([math.sin(a), math.cos(a)]); q = np.array([math.cos(a), -math.sin(a)]); br = [{'I': .075, 'V': .13, 'X': .13}[k] * r for k in t]; x = -sum(br) / 2; L = []
        for k, v in zip(t, br):
            m = x + v / 2; d = v * .36; x += v; L += [sg.LineString([e * r * q0 + q * A, e * r * q1 + q * C]).buffer(b / 2 * f, cap_style=2) for A, C, f in ({'I': [(m, m, 1.)], 'V': [(m, m - d, 1.1), (m, m + d, .7)], 'X': [(m + d, m - d, 1.1), (m - d, m + d, .7)]}[k])]
        w(so.unary_union(L), .10, 'gold')
    for i in range(48): A, C = [2 * pi * j / 48 for j in (i, i + 1)]; f = r * (1.16 if art != 'sued' else 1.03); B.net.face([B.T(p + n * h + (u * math.cos(t) + np.array([0, 0, 1.]) * math.sin(t)) * f) for t, h in ((A, -.06), (C, -.06), (C, .13), (A, .13))], 'gold')
    c_ = B.T(p + n * .17); B.uhren += [(q, c_, B.V(u * r * l), B.V(np.array([0, 0, 1.]) * r * l), 1) for q, l in (('h', .55), ('m', .86))]
