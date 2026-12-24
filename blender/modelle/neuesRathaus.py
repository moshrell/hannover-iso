# Neues Rathaus (Eggert/Halmhuber, 1901–13): Grundriss und Höhen aus Höhenmodell/Luftbild (LGLN, z = 0 ist der Platz im Norden), Gliederung nach Fotos aller Seiten (Wikimedia Commons)
# Bildhauerarbeiten (Löwen, Friese, Wappen …) kommen als Netze aus neuesRathaus.npz, erzeugt von neuesRathaus_plastik.py
from modell import *
import bau as BA
import modell as MO
_z = [11]
def _lit():       # am Abend sind die meisten Büros dunkel, nur einzelne Fenster an (wie auf den Nachtfotos)
    _z[0] = (_z[0] * 16807) % 2147483647; q = _z[0] / 2147483647; return ' off' if q < .76 else ' dim' if q < .86 else '' if q < .96 else ' hi'
BLICK = -1.1
D, H, S, K, R = 'sg', 'st', 'tl', 'cu', 'patd'          # Quader, Werkstein, Ziegel, Kupfer, Fensterrahmen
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
            k = max(1, round(L / teil)) if BA.FEIN else 1
        for j in range(1, k + 1):
            t = j / k; p, q = (pa + (a - pa) * t, pb + (b - pb) * t) if i else (a, b); s += L / k if i else 0; V += [B.T(p), B.T(q)]; uv += [(s, 0.), (s, float(np.linalg.norm(q - p)))]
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
    if BA.FEIN: q = [pr[0]]; [q.extend(tuple(np.array(a) + (np.array(b) - a) * j / k) for j in range(1, k + 1)) for a, b in zip(pr, pr[1:]) for k in [max(1, round(math.dist(a, b) / 2.6))]]; pr = q
    for l in laeufe(pr, False):
        V, uv = [], []
        for i in l: V += [B.T((x + pr[i][0] * f * math.cos(a0 + bog * 2 * pi * a / seg), y + pr[i][0] * f * math.sin(a0 + bog * 2 * pi * a / seg), pr[i][1])) for a in range(seg + 1)]; uv += [(2 * pi * r * a / seg, pr[i][1]) for a in range(seg + 1)]
        B.net.grid([tuple(v) for v in V], [[j * (seg + 1) + a, j * (seg + 1) + a + 1, (j + 1) * (seg + 1) + a + 1, (j + 1) * (seg + 1) + a] for j in range(len(l) - 1) for a in range(seg)], mat, uv, lit, True)
    if deckel and pr[-1][0] > .03: B.net.face([B.T((x + pr[-1][0] * f * math.cos(a0 + bog * 2 * pi * a / seg), y + pr[-1][0] * f * math.sin(a0 + bog * 2 * pi * a / seg), pr[-1][1])) for a in range(seg)], mat, None, lit)
def kugel(B, x, y, z, r, mat=H, hals=True): dr(B, x, y, ([(z - r * .3, r * .5), (z, r * .42)] if hals else [(z, r * .1)]) + [(z + r * (1 - math.cos(t)), r * math.sin(t)) for t in np.linspace(.42, pi - .12, 6)], mat, 10, deckel=False)
def saeul(B, x, y, z0, z1, r, mat=H, kap=True, basis=True):      # Säule mit attischer Basis, Schwellung und Blattkapitell
    hk = r * 1.75 if kap else 0; b = [(z0 + r * .35, r * 1.36), (z0 + r * .55, r * 1.36), (z0 + r * .7, r * 1.1), (z0 + r * .9, r * 1.2), (z0 + r * 1.05, r)] if basis else [(z0, r)]
    if basis: B.kasten(x - r * 1.45, y - r * 1.45, z0, r * 2.9, r * 2.9, r * .35, mat)
    dr(B, x, y, b + [(z0 + (z1 - z0) * .45, r * .98), (z1 - hk - r * .2, r * .84), (z1 - hk - r * .1, r * .96), (z1 - hk, r * .88)], mat, 12 if r < .6 else 16, deckel=False)
    if kap and r < .2: dr(B, x, y, [(z1 - hk, r * .9), (z1 - hk * .35, r * 1.3), (z1 - hk * .3, r * 1.5), (z1, r * 1.5)], mat, 8)
    elif kap: setz(B, 'kapitell', (x, y, z1 - hk), (1, 0), r * .86, hk / 1.62)
_np = {}
def setz(B, name, o, u, k=1., kz=None, spiegel=False, mat=H, n=None, ky=None):        # Plastik setzen: Ursprung o, Richtung u = nach rechts von vorn gesehen
    if not _np: _np.update(np.load(os.path.join(BA.ROOT, 'blender/modelle/neuesRathaus.npz')))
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
                    m = max(1, round(abs(h1 - h0) / 2.6)) if BA.FEIN else 1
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
    def kiel(s, x, z, b, hh, mat=H):       # Kielbogen mit Kreuzblume, Zwickel gefüllt
        l = kon((x + b / 2, z), (x, z + hh), .17, 6); l2 = [(2 * x - p, q) for p, q in l[::-1]]; s.ext(P2(l + l2[1:]).buffer(0).intersection(rk(x - b, z, x + b, z + hh)), 0, .07, mat); s.zug(l + l2[1:], [(-.10, .07), (-.10, .24), (.05, .24), (.12, 0)], mat); s.setz('maske', x, z + hh * .30, .05, b * .19); q = s.p(x, 0, .14)
        dr(s.B, q[0], q[1], [(z + hh - .1, .10), (z + hh + .15, .12), (z + hh + .22, .24), (z + hh + .36, .24), (z + hh + .44, .10), (z + hh + .6, .2), (z + hh + .78, .18), (z + hh + .95, .03)], mat, 8)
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
def obel(B, x, y, z, h, b=.7): B.kasten(x - b * .72, y - b * .72, z, b * 1.44, b * 1.44, h * .16, H); B.kasten(x - b * .85, y - b * .85, z + h * .16, b * 1.7, b * 1.7, h * .035, H, H, H); q = [(x - b / 2, y + b / 2), (x + b / 2, y + b / 2), (x + b / 2, y - b / 2), (x - b / 2, y - b / 2)]; t = [(x + (a - x) * .45, y + (c - y) * .45) for a, c in q]; [B.f([(*q[i], z + h * .19), (*q[(i + 1) % 4], z + h * .19), (*t[(i + 1) % 4], z + h * .9), (*t[i], z + h * .9)], H) for i in range(4)]; B.pyramide(t, z + h * .9, (x, y, z + h), H, 0)
def rohr(B, x, y, z0, z1, kopf=(0, 0)):      # Fallrohr mit Rinnenkessel und Schellen
    B.stab((x, y, z0), (x, y, z1 - .7), .075, 'patd', 6); dr(B, x, y, [(z1 - .75, .08), (z1 - .55, .13), (z1 - .3, .24), (z1, .26)], 'patd', 8); [dr(B, x, y, [(z, .08), (z + .02, .11), (z + .10, .11), (z + .12, .08)], 'patd', 6, deckel=False) for z in np.arange(z0 + 1.6, z1 - 1.5, 3.2)]
def bossen(B, x, y, z0, z1, b=1.5, h=.58, v=.16):    # Eckquader mit Fase, abwechselnd lang und kurz (Kasten um die Mauerecke)
    k = max(1, round((z1 - z0) / h)); h = (z1 - z0) / k
    for i in range(k):
        q = b / 2 + (0 if i % 2 else -.16); f = .07; z = z0 + h * i; Q = lambda e: [(x - e, y + e), (x + e, y + e), (x + e, y - e), (x - e, y - e)]; r = [(q - f, z + .02), (q, z + .02 + f), (q, z + h - .02 - f), (q - f, z + h - .02)]
        for (e0, a), (e1, c) in zip(r, r[1:]): [B.f([(*Q(e0)[j], a), (*Q(e0)[(j + 1) % 4], a), (*Q(e1)[(j + 1) % 4], c), (*Q(e1)[j], c)], H) for j in range(4)]
    B.kasten(x - b / 2 + .24, y - b / 2 + .24, z0, b - .48, b - .48, z1 - z0, H)
def frei3(B, M, n, P, z0, kern=D, dick=.8, rand=.17, vor=.14, bau_=None, mat=H):      # freistehender Giebel: M Mitte im Grundriss, n nach außen, P halber Umriss [(x, z)…] von der Traufe zur Spitze; bau_(w, m) schmückt die Vorderseite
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
    else: w(c(r * 1.14).difference(c(r * 1.0)), .13, 'gold'); w(c(r * .57).difference(c(r * .52)), .10, 'gold'); w(so.unary_union([sg.LineString([(r * .54 * math.cos(a), r * .54 * math.sin(a)), (r * .98 * math.cos(a), r * .98 * math.sin(a))]).buffer(r * .012) for a in np.arange(12) * pi / 6 + pi / 12]), .09, 'gold')
    q0, q1 = (.66, .95) if art == 'sued' else (.61, .91); ZI = {1: 'I', 2: 'II', 3: 'III', 4: 'IIII', 5: 'V', 6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X', 11: 'XI', 12: 'XII'}; b = r * (.036 if art == 'sued' else .026)
    for i, t in ZI.items():
        a = i * pi / 6; e = np.array([math.sin(a), math.cos(a)]); q = np.array([math.cos(a), -math.sin(a)]); br = [{'I': .075, 'V': .13, 'X': .13}[k] * r for k in t]; x = -sum(br) / 2; L = []
        for k, v in zip(t, br):
            m = x + v / 2; d = v * .36; x += v; L += [sg.LineString([e * r * q0 + q * A, e * r * q1 + q * C]).buffer(b / 2 * f, cap_style=2) for A, C, f in ({'I': [(m, m, 1.)], 'V': [(m, m - d, 1.1), (m, m + d, .7)], 'X': [(m + d, m - d, 1.1), (m - d, m + d, .7)]}[k])]
        w(so.unary_union(L), .10, 'gold')
    for i in range(48): A, C = [2 * pi * j / 48 for j in (i, i + 1)]; f = r * (1.14 if art != 'sued' else 1.03); B.net.face([B.T(p + n * h + (u * math.cos(t) + np.array([0, 0, 1.]) * math.sin(t)) * f) for t, h in ((A, -.06), (C, -.06), (C, .13), (A, .13))], 'gold')
    c_ = B.T(p + n * .17); B.uhren += [(q, c_, B.V(u * r * l), B.V(np.array([0, 0, 1.]) * r * l), 1) for q, l in (('h', .55), ('m', .86))]
def bau(B):
    alt = MO._lit; MO._lit = _lit; _z[0] = 11
    try: bau__(B)
    finally: MO._lit = alt
def bau__(B):
    # ---- Bausteine mit feinerer Fassung austauschen; Plastiken merken sich ihre Stelle und werden nach der Wand gesetzt ----
    B.balustrade = lambda P, z, h, mat, ab=.34, zu=True, fuss=True: bal(B, P, z, h, mat, ab, zu); B.saeule = lambda x, y, z0, z1, r, mat: saeul(B, x, y, z0, z1, r, mat)
    def flach(t, L):
        if callable(t): yield from flach(t(L), L)
        elif isinstance(t, dict): yield t
        else:
            for x in t: yield from flach(x, L)
    def wand(a, b, z0, z1, mat, teile=(), form=None):      # wie B.wand, aber mit echten Öffnungen, geschwungenen Gesimsen und Plastiken aus Wd
        a, b = np.array(a, float), np.array(b, float); W = Wd(B, a, b, mat); L = W.L; it = [q for t in teile for q in flach(t, L)]; t = [q['mk'] for q in it if 'mk' in q]; it = [q for q in it if 'mk' not in q]; P = [(x, z1 - y) for x, y in form] if form else [(0, z0), (L, z0), (L, z1), (0, z1)]; G = P2(P).buffer(0); [f(W) for f in t]; X = so.unary_union(W.loecher) if W.loecher else None; rest = [{'c': mat, 'g': G}]
        for q in it:
            if q.get('ges'):
                z = q['s'][0]['p'][0][1]; c = (G.buffer(-.04) if X is None else G.buffer(-.04).difference(X.buffer(.12))).intersection(sg.LineString([(q['s'][0]['p'][0][0] - .1, z), (q['s'][0]['p'][1][0] + .1, z)]))
                for l in (c.geoms if hasattr(c, 'geoms') else [c]):
                    if l.length > .3: W.sims(z, SO if z < .3 else GG, l.bounds[0] - .04, l.bounds[2] + .04, H if mat in (D, H) else mat, 1.3 if z < .3 else 1.)
            elif q['s'][0].get('z', True) and len(q['s']) == 1 and klass(q['c'])[0] in ('st', 'sg', 'dh', 'dark', 'gold', 'holz', 'tl'): rest.append({**q, 'g': P2(q['s'][0]['p']).buffer(0)})
            else: rest.append(q)
        S = []
        for q in rest:
            if 'g' not in q: S.append({**q, 's': [{'z': g.get('z', True), 'p': [(x, z1 - z) for x, z in g['p']]} for g in q['s']]}); continue
            g = q['g'] if X is None else q['g'].difference(X)
            for p in (g.geoms if hasattr(g, 'geoms') else [g]):
                if p.geom_type == 'Polygon' and p.area > 1e-3:
                    ring = [{'z': True, 'p': [(x, z1 - z) for x, z in R.coords[:-1]]} for R in [p.exterior, *p.interiors]]; (S[0]['s'].extend(ring) if q is rest[0] and S else S.append({'c': q['c'], 's': ring}))
        if S: BA.flaeche(B.net, {'t': 'plane', 'o': B.T((*a, z1)), 'u': B.V((*W.u, 0)), 'v': np.array([0, 0, -1.]), '_wand': 1, 's': S})
        return L
    B.wand = wand
    def relief_(u, z, w, h, mat='st', fig='st', saat=1):      # Friesfeld: Grund mit Rahmen in der Wand, Figuren als Netz davor
        nr = int(abs(u) * 1.7 + z) % 3 if w > 2.4 else 3 + int(abs(u) * 5 + saat) % 2; mk = [{'mk': lambda W: W.setz(('fries%d' % nr) if nr < 3 else 'feld%d' % (nr - 3), u, z + .03, .05, w / (3.75 if nr < 3 else 1.62), kz=(h - .04) / 1.15, ky=1.1, spiegel=bool(int(abs(u) * 3) % 2))}]; return mk + auf(u, z, w, h, 'dh') + lin([(u - w / 2, z), (u + w / 2, z), (u + w / 2, z + h), (u - w / 2, z + h)], True)
    zt, zW, zN, zS = 18.4, 29.2, 28.2, 31.; T0 = .9          # Traufe; Firste der Seiten-, Nord- und Südflügel; Höhe von Terrasse und Altanboden
    # ---- Einzelteile ----
    def fe(u, z, w, h, art='b', nx=2, lit=None, quad=True, r=R, kreuz=None):       # Fenster mit tiefer Laibung, Steinkreuz, verzahnter Einfassung und Schlussstein
        k_ = kreuz if kreuz is not None else 0 if w < 1.25 or z < 2. or art == 's' else 2 if nx > 2 or w > 2. else 1; gi = z < 2. and w < 1.8
        def f(W):
            W.fe(u, z, w, h, art, k_, quad, None if lit is None else ' ' + lit, r)
            if gi: W.gitter(boeg(u, z, w, h, art), -.16, [u + d * w for d in (-.36, -.18, 0, .18, .36)], [z + h * .3, z + h * .7], .035, 'iron', 0)
        return [{'mk': f}]
    def kreuz(u, z, w, h, nx=2): return [{'mk': lambda W: (W.fe(u, z, w, h, 'r', 2, False, None, R), W.box(u - w / 2 - .4, u + w / 2 + .4, z + h + .24, z + h + .4, .18))}]
    def zier(u, z, w): return [{'mk': lambda W: W.kiel(u, z, w, w * .72)}]
    def fug(L, lo=(), z1=6.9): return fugen(np.arange(1.9, z1, .62), L, lo)
    ban = [ges(.15), ges(2.6), ges(7.1), ges(7.5), ges(11.5), ges(13.1), ges(zt - .8), ges(zt - .15), {'mk': lambda W: W.zahn(zt - .34, ab=.85, ho=.22, t=.2)}]
    def achse(u, gross, balk=True):       # eine Fensterachse der Flügel: Keller, Erdgeschoss, zwei Obergeschosse
        w = 2.2 if gross else 1.6; t = [*fe(u, .5, 1.5, 1.45, 's', 2, None, False), *fe(u, 3.4, 1.9, 3., 'b', 2), *fe(u, 8.1, w, 2.95, 'b', 3 if gross else 2), *fe(u, 13.6, w, 2.75, 'b', 3 if gross else 2)]
        if gross: t += relief_(u, 11.75, 3.7, 1.15, 'dh', H) + [q for k in (-1, 1) for q in auf(u + k * 1.95, 13.1, .34, 4.4, H) + auf(u + k * 1.95, 17.1, .55, .4, H)] + (auf(u, 7.05, 3.3, .85, H) + [q for k in range(5) for q in auf(u + (k - 2) * .55, 7.2, .34, .5, 'dh')] if balk else [])
        return t
    def wand_(n, rand=0., start=True): return lambda L: [*ban, *fug(L, [(rand + (L - 2 * rand) * (i + .5) / n, 2.8) for i in range(n)])] + [q for i in range(n) for q in achse(rand + (L - 2 * rand) * (i + .5) / n, (i % 2 == 0) == start)]
    dreh_ = B.dreh
    def dreh(x, y, prof, mat, n=0, dreh=None, lit=0.):
        if n != 6 and n < 11 and max(p[1] for p in prof) < 1.: dr(B, x, y, prof, mat, 0, 0., lit)
        else: dreh_(x, y, prof, mat, n, dreh, lit)
    B.dreh = dreh
    def frei(M, n, P, z0, kern=D, teile=(), rand=H, dick=.8, kopf=True):      # freistehender Giebel: M Mitte im Grundriss, n nach außen, P halber Umriss [(x, z)…] von der Traufe zur Spitze
        M, n = np.array(M, float), np.array(n, float); br = max(p[0] for p in P); u = np.array([n[1], -n[0]]); a, b = M - u * br, M + u * br
        if not _aus(a, b, n): u = -u; a, b = b, a
        zm, zu = max(p[1] for p in P), min(p[1] for p in P); U = [(br - x, z) for x, z in P] + [(br + x, z) for x, z in P[::-1]]; q = [U[0]]
        for p in U[1:]:
            if math.dist(p, q[-1]) > 1e-3: q.append(p)
        B.wand(a, b, z0, zm, kern, teile, [(x, zm - z) for x, z in q] + [(2 * br, zm - z0), (0, zm - z0)]); w = Wd(B, a, b, kern); C = P2(q + [(2 * br, zu - 3), (0, zu - 3)]).buffer(0); oben = rk(-2, zu, 2 * br + 2, 999)
        w.fl(C.intersection(rk(-1, zu - .5, 2 * br + 1, 999)), -dick, kern); w.ext(C.buffer(.10, join_style=2, mitre_limit=1.5).difference(C.buffer(-.17, join_style=2, mitre_limit=1.5)).intersection(oben), -dick - .12, .13, rand, True)
        w.ext(C.buffer(.17, join_style=2, mitre_limit=1.5).difference(C.buffer(.0)).intersection(oben), -dick - .2, .21, rand, True)
        if kopf: c = M - n * dick / 2; dr(B, *c, [(zm, .26), (zm + .3, .22), (zm + .38, .42), (zm + .5, .42), (zm + .6, .24), (zm + .8, .36), (zm + 1.05, .40), (zm + 1.3, .28), (zm + 1.6, .08), (zm + 1.75, .03)], rand, 10)
        return a, b, u
    def tor(u, z, w, h, tief=1.1, gold=False):       # Portalbogen: tiefe Laibung mit Profilen, Gitter oder verglaste Türflügel, Strahlenfeld
        def f(W):
            P = boeg(u, z, w, h); zk = z + h - w / 2; W.loch(P, tief, H, 'dark'); W.bogen(u, z, w, h, [(0, 0), (0, .12), (.18, .16), (.30, .08), (.42, .08), (.5, 0)]); e = -tief + .1; Q = P.intersection(rk(0, zk, 999, 99)); W.glas(P, e - .06, ' hi')
            st = [sg.LineString([(u + .3 * w / 2 * math.cos(a), zk + .3 * w / 2 * math.sin(a)), (u + w / 2 * math.cos(a), zk + w / 2 * math.sin(a))]).buffer(.025, cap_style=2) for a in np.linspace(0, pi, 13)[1:-1]] + [boeg(u, zk - 1, w * t + .06, 1 + w * t / 2 + .03).difference(boeg(u, zk - 1, w * t, 1 + w * t / 2)) for t in (.3, .66)]
            W.gitter(Q, e, [], [], .05, 'iron', .08, st); G = P.difference(Q); b = min(1.25, w * .3); W.gitter(G, e, [u + s_ * x for s_ in (-1, 1) for x in np.arange(b + .3, w / 2, .3)], [z + .9, z + 1.7, z + 2.5], .035, 'iron', .08); m = 'gold' if gold else 'holz'
            T = rk(u - b, z, u + b, zk); W.ext(T.difference(so.unary_union([rk(u + s_ * .06, z + .12, u + s_ * (b - .1), zk - .75) for s_ in (-1, 1)] + [rk(u - b + .1, zk - .62, u + b - .1, zk - .1)])), e - .02, e + .1, m); [W.ext(T_, e + .1, e + .17, 'gold') for s_ in (-1, 1) for T_ in [rk(u + s_ * .12, z + .8, u + s_ * .17, z + 1.7)]]
            if not gold: [W.ext(rk(u + s_ * .16, z + .22, u + s_ * (b - .2), z + .95), e - .02, e + .05, m) for s_ in (-1, 1)]
            W.box(u - w / 2, u + w / 2, zk - .1, zk + .1, e + .16, H, e - .05)
        return [{'mk': f}]
    def saal(u):       # großes Festsaalfenster: Mittelbogen, Seitenbahnen, Kranz aus neun Rundöffnungen
        def f(W):
            P = boeg(u, 8.8, 5.3, 7.3); s_ = 13.45; W.loch(P, .75); W.glas(P, -.7, ' off'); O = [boeg(u, 8.8, 2.9, s_ - 8.8 + 1.45)] + [rk(u + k * 1.68, z0, u + k * 2.52, z1) for k in (-1, 1) for z0, z1 in ((8.8, 10.4), (10.65, 13.2))] + [kreis(u + 2.08 * math.cos(t), s_ + 2.08 * math.sin(t), .345, 14) for t in np.linspace(.18, pi - .18, 9)]
            W.ext(P.difference(so.unary_union(O)), -.55, -.2, H); W.gitter(O[0], -.6, [u - .48, u + .48], np.arange(9.9, 14.8, 1.05), .06, R, .08); [W.gitter(o, -.6, [], [11.9], .05, R, .06) for o in O[1:5]]; W.bogen(u, 8.8, 2.9, s_ - 8.8 + 1.45, [(0, -.2), (0, -.1), (.13, -.1), (.17, -.2)]); W.bogen(u, 8.8, 5.3, 7.3, [(0, 0), (0, .13), (.24, .2), (.36, .1), (.62, .1), (.75, 0)])
            for k in (-1, 1): q = W.p(u + k * 1.55, 0, -.16); saeul(B, q[0], q[1], 8.85, 13.4, .15)
        return [{'mk': f}]
    def corbel(P, z0, stufen, mat=H):        # Kragstein: Grundriss P schrumpft nach unten zur Wandmitte
        m = (np.array(P[0]) + P[-1]) / 2; R_ = [([tuple(m + (np.array(p) - m) * k) for p in P], z0 - t) for t, k in stufen]; [B.f([(*p0[i], a), (*p0[i + 1], a), (*p1[i + 1], c), (*p1[i], c)], mat) for (p0, a), (p1, c) in zip(R_, R_[1:]) for i in range(len(P) - 1)]
    f_roh = B.f; gesehen = set()
    def f1(pts, mat, lit=0.):          # jede Fläche nur einmal: Rückseiten auf derselben Ebene flimmern
        k = frozenset(tuple(np.round(B.T(p), 2)) for p in pts)
        if k not in gesehen: gesehen.add(k); f_roh(pts, mat, lit)
    B.f = f1
    obelisk = lambda *a: obel(B, *a)
    def dach2(M, n, w, z0, zf, tief, zv=None):       # Querdach hinter einem Giebel
        M, n = np.array(M, float), np.array(n, float); u = np.array([n[1], -n[0]]); zv = zf if zv is None else zv
        for k in (-1, 1): f = [(*(M + u * k * w - n * .3), z0), (*(M - n * .3), zf), (*(M - n * tief), zf), (*(M + u * k * w - n * tief), z0)]; B.f(f, S); B.f(f[::-1], S)
        B.leiste([(*(M - n * .4), zf), (*(M - n * tief), zf)], .32, .12, S)
    def steingaube(p, n, z=zt - .1, b=3., tief=5.6):       # Zwerchhaus: Quaderrahmen, Bogenfenster, geschweifter Aufsatz, Voluten
        P = [(b / 2, z), (b / 2, z + 2.9), (b / 2 + .12, z + 2.95), (b / 2 + .12, z + 3.2), (b * .36, z + 3.4), (b * .27, z + 4.1), (b * .25, z + 4.9), (b * .31, z + 5.), (b * .31, z + 5.25), (b * .16, z + 5.7), (0, z + 6.3)]
        a, c, u = frei(p, n, P, z, D, [*fe(b / 2, z + .5, 1.35, 2.1, 'b', 2, None, True), {'mk': lambda W: W.setz('gaube', b / 2, z + 3.42, .04, .88)}, *auf(.2, z, .36, 2.9, H), *auf(b - .2, z, .36, 2.9, H), ges(z + 3.05)], H, .5); n = np.array(n, float); p = np.array(p, float)
        for q, k in ((a, -1), (c, 1)):
            f = [(*q, z), (*(q - n * tief), z), (*(q - n * tief), z + 2.9), (*q, z + 2.9)]; B.f(f, D); B.f(f[::-1], D); v = np.array(q) + u * k * .32; B.dreh(*v, [(z, .42), (z + .5, .46), (z + 1.1, .3), (z + 1.5, .34), (z + 1.8, .1)], H, 7)
        dach2(p, n, b / 2 + .2, z + 2.75, z + 4.7, tief)
    def holzgaube(p, n, z=zt + .15, b=2.6, tief=4.6):       # Holzgaube mit drei Fenstern, Ziegeldach und Kupferspitze
        n = np.array(n, float); p = np.array(p, float) - n * .25; u = np.array([n[1], -n[0]]); a, c = p - u * b / 2, p + u * b / 2; a, c = (a, c) if _aus(a, c, n) else (c, a)
        B.wand(a, c, z, z + 3., 'dach' if False else 'holz', [q for i in range(3) for q in fen(b * (i + .5) / 3, z + .25, b / 3 - .22, 1.25, 'r', 1, 2, 'ws')] + lin([(b * .5, z + 2.3), (b * .3, z + 1.8)]) + lin([(b * .5, z + 2.3), (b * .7, z + 1.8)]), [(0, 1.3), (b / 2, 0), (b, 1.3), (b, 3.), (0, 3.)])
        for q in (a, c): f = [(*q, z), (*(q - n * tief), z), (*(q - n * tief), z + 1.7), (*q, z + 1.7)]; B.f(f, 'holz'); B.f(f[::-1], 'holz')
        dach2(p + n * .5, n, b / 2 + .35, z + 1.5, z + 3.15, tief); B.dreh(*(p + n * .1), [(z + 3.1, .2), (z + 3.4, .28), (z + 3.7, .1), (z + 5.4, .02)], K, 6)
    def reiter(x, y, z, r=.9, h=5.):        # Dachreiter aus Kupfer
        O = B.ecke(x, y, r)[::-1]; B.zug(O, z, z + h * .3, K, lambda i, L: lam(L / 2, z + .3, L * .6, h * .2, 'b')); B.dreh(x, y, [(z + h * .3, r * 1.3), (z + h * .36, r * 1.25), (z + h * .5, r * .75), (z + h * .56, r * .4), (z + h * .7, r * .16), (z + h, .03)], K, 8)
    def krone(x, y, z, r=.55): B.dreh(x, y, [(z, r), (z + .3, r * 1.15), (z + .5, r * .7), (z + 1., r * .95), (z + 1.4, r * .8), (z + 1.8, r * .2), (z + 2.2, .04)], H, 8)
    # ================= Seitenflügel West und Ost =================
    xo, xi, yA, yB = 64.4, 51.2, -33.8, 32.; xf = 57.6; yR = (-8.6, 6.6)
    for s in (-1, 1):
        X = lambda v: s * v; kant = lambda p, q: (p, q) if s < 0 else (q, p)
        for a, b in ((yA + 13., yR[0]), (yR[1], yB - 13.)): B.wand(*kant((X(xo), a), (X(xo), b)), 0, zt, D, [wand_(3, .3)])
        # Risalit mit Zwillingsgiebel
        xr = xo + 1.1; m = sum(yR) / 2; l = yR[1] - yR[0]; B.wand(*kant((X(xr), yR[0]), (X(xr), yR[1])), 0, zt + .6, D, [lambda L: [*ban, *fug(L, [(L * k, 3.2) for k in (.17, .5, .83)]), *[q for k in (.17, .83) for q in achse(L * k, True)], *tor(L / 2, .2, 2.4, 5., .9), *[q for k in (.3, .7) for q in bogen(L / 2, .2, 2.4, 5., k)], *zier(L / 2, 5.3, 3.), *[q for k in (-1.15, 1.15) for z, h in ((8.1, 3.), (13.4, 3.1)) for q in fe(L / 2 + k, z, 1.5, h, 'b', 2, 'hi')]]]); [B.wand(*((p, q) if (v == yR[0]) == (s < 0) else (q, p)), 0, zt + .6, D, [ges(.15), ges(7.1), ges(7.5), ges(zt - .15)]) for v in yR for p, q in (((X(xo - .3), v), (X(xr), v)),)]
        for k in (-1, 1):
            y = m + k * l / 4; w = l / 4; frei((X(xr), y), (s, 0), [(w, zt + .5), (w, zt + 2.), (w * .86, zt + 2.2), (w * .74, zt + 4.2), (w * .5, zt + 6.6), (w * .42, zt + 8.4), (w * .5, zt + 8.6), (w * .5, zt + 9.), (w * .26, zt + 10.4), (0, zt + 11.2)], zt + .4, D, [*[q for v in (-.9, .9) for q in fe(w + v, zt + 1.7, 1.2, 2.5, 'b', 2)], *fe(w, zt + 6., .9, 1.7, 'b', 1, None, False), ges(zt + 5.2), ges(zt + 1.2)]); dach2((X(xr), y), (s, 0), w, zt + 1.4, zt + 9., 9.)
        for y in (yR[0], m, yR[1]): B.kasten(X(xr) - .7 if s > 0 else X(xr) - .5, y - .6, 0 if y != m else zt - .9, 1.2, 1.2, zt + .5 if y != m else 1.4, H); obelisk(X(xr) + (-.1 if s > 0 else .1), y, zt + .5, 5.2)
        for y in (yA + 13., yB - 13.): B.kasten(X(xo) - .35, y - .3, 0, .7, .6, zt - .1, H)
        for y in (-18.6, -12.2, 10.2, 16.4): steingaube((X(xo), y), (s, 0))
        for y in (-15.4, 13.3): holzgaube((X(xo), y), (s, 0))
        B.wand(*kant((X(xi), yB), (X(xi), yA))[::1], 0, zt, 'plg'); B.sattel(min(X(xo), X(xi)), max(X(xo), X(xi)), yA + .6, yB - .6, zt, zW, S, .45, False)
        # ---- Eckpavillons: Giebel nach Norden und Süden, dreiseitiger Erker ----
        for y, sy in ((yA, -1), (yB, 1)):
            w = (xo - xi) / 2 + .1; M = (X((xo + xi) / 2), y); n = (0, sy); L = 2 * w
            te = [*ban, *fug(L, [(L / 2, 6.8)]), *[q for k in (-1.7, 1.7) for q in fe(w + k, .5, 1.6, 1.45, 's', 2, None, False) + fe(w + k, 3.3, 1.9, 3.1, 'b', 3)], *[q for k in (-5.3, 5.3) for q in relief_(w + k, 11.8, 1.5, 1.1, 'dh', H) + auf(w + k * 1.13, 7.6, .5, 10.7, H)], *fe(w, zt + 1.9, 1.9, 2.9, 'b', 3), *zier(w, zt + 5.1, 3.4), *[q for k in (-1.55, 1.55) for q in auf(w + k, zt + 1.6, .4, 3.8, H) + auf(w + k, zt + 5.2, .6, .4, H)], ges(zt + 1.3), ges(zt + 9.)]
            frei(M, n, [(w, zt), (w, zt + 2.), (w * .9, zt + 2.1), (w * .82, zt + 3.2), (w * .66, zt + 5.4), (w * .5, zt + 7.6), (w * .4, zt + 9.8), (w * .4, zt + 10.3), (w * .48, zt + 10.4), (w * .48, zt + 10.8), (w * .3, zt + 10.9), (w * .27, zt + 12.6), (w * .34, zt + 12.7), (w * .34, zt + 13.), (w * .14, zt + 13.6), (0, zt + 14.2)], 0, D, te); B.dreh(M[0], y + sy * .1, [(zt + 11.1, .02), (zt + 11.12, .5), (zt + 11.5, .55), (zt + 12.1, .3), (zt + 12.4, .05)], 'brz', 8)
            for k in (-1, 1): obelisk(M[0] + k * w * .86, y - sy * .4, zt + 2., 5.6); bossen(B, M[0] + k * (w - .15), y - sy * .1, .1, zt - .9, 1.36); B.kasten(M[0] + k * (w - .1) - .6, y - sy * .1 - .6, zt - .9, 1.2, 1.2, 2.8, H)
            for k in (-1, 1): a, b = (M[0] + k * w, y), (M[0] + k * w, y - sy * 13.); f = (a, b) if (sy > 0) == (k > 0) else (b, a); B.wand(f[0], f[1], 0, zt + .1, D, [wand_(3, .4)] if k == s else [ges(zt - .15)])
            E = [(M[0] - 3.4, y), (M[0] - 1.9, y + sy * 1.5), (M[0] + 1.9, y + sy * 1.5), (M[0] + 3.4, y)]; E = E if sy > 0 else E[::-1]
            B.zug(E, 7.4, zt + .2, D, lambda i, q: [ges(8.), ges(11.5), ges(13.1), ges(zt - .7), *(kreuz(q / 2, 8.5, 2.4, 2.7, 3) + relief_(q / 2, 11.75, 3.2, 1.15, 'dh', H) + fe(q / 2, 13.7, 2.4, 2.8, 'b', 3, 'hi', False) if q > 3 else kreuz(q / 2, 8.5, 1., 2.7, 1) + relief_(q / 2, 11.75, 1.7, 1.1, 'dh', H) + fe(q / 2, 13.7, 1.1, 2.6, 'b', 1, None, False))], False)
            B.f([(*p, zt + .2) for p in E], 'rf'); B.balustrade(E, zt + .2, 1., H, .4, False); corbel(E, 7.45, [(0, 1.), (.35, .93), (.42, .80), (.8, .72), (1.15, .5), (1.5, .24), (1.62, .24), (1.9, .10), (2.2, .02)]); B.leiste([(*p, 7.5) for p in E], .5, .4, H)
    [reiter(x, y, z, .9, 6.) for x, y, z in ((-57.6, -1., zW + .4), (57.4, -1., zW + .4), (-56.8, 20.6, zW - .6), (54.4, 23., 26.), (-28.4, 27.8, zS - .6), (-28., -23.8, zN - .6), (27.8, -23.4, zN - .6), (47.2, -23.4, zN - .6))]
    # ================= Nordflügel =================
    yn, yni = -32.3, -19.4
    for s in (-1, 1):
        a, b = sorted((s * 20.9, s * xi)); B.wand((b, yn), (a, yn), 0, zt, D, [wand_(7, .25)]); e = (b - a - .5) / 7
        for i in range(7): x = b - .25 - e * (i + .5); (steingaube if i % 2 == 0 else holzgaube)((x, yn), (0, -1))
        B.sattel(min(s * 13.8, s * xf), max(s * 13.8, s * xf), yn, yni, zt, zN, S, .45)
    # ---- Mittelbau: Wand zwischen den Rundtürmen, großer Giebel ----
    yg = -35.2; XG = 14.2; zc = 17.6
    def mitte_n(L):
        m = L / 2; t = [ges(7.1), ges(7.5), ges(11.5), ges(13.1), ges(zc - .7), ges(zc), ges(.15, 0, m - 10.6), ges(.15, m + 10.6, L), *fug(L, [(m - 12.3, 3.2), (m, 21.), (m + 12.3, 3.2)])]
        for k in (-12.2, -7., 7., 12.2): t += (fe(m + k, 3.2, 2.3, 3.4, 'b', 3) + fe(m + k, .5, 1.4, 1.2, 'r', 2, None, False) if abs(k) > 9 else []) + fe(m + k, 8.6, 2.2, 2.7, 'b', 3) + relief_(m + k, 11.75, 4., 1.15, 'dh', H) + fe(m + k, 13.8, 2.2, 2.7, 'b', 3)
        t += [*fe(m, 8.6, 4.2, 4.6, 'b', 4, 'hi', True), *[q for k in (-4.45, 4.45, -9.6, 9.6) for q in auf(m + k, 7.6, .6, 10., H)], *tor(m, T0, 3.9, 5.1, 1.1, True), *tor(m - 6.9, T0, 2.8, 4.8), *tor(m + 6.9, T0, 2.8, 4.8)]
        return t
    B.wand((XG, yg), (-XG, yg), 0, zc + .3, D, [mitte_n]); [B.wand(p, q, 0, zc + .3, D) for p, q in (((XG, yn + 1.), (XG, yg)), ((-XG, yg), (-XG, yn + 1.)))]
    B.sattel(-XG, XG, yg + .4, yni, zc + .3, 31., S, .5); [B.f([(k * XG, yg + .4, zc + .3), (k * XG, yni, zc + .3), (k * XG, (yg + .4 + yni) / 2, 31.)][::k], D) for k in (-1, 1)]
    GP = [(8.7, zc), (8.7, 21.7), (8.1, 22.3), (7.2, 23.7), (6.3, 25.3), (5.5, 27.1), (4.9, 28.9), (4.6, 30.1), (4.4, 30.2), (4.4, 33.9), (4.9, 34.), (4.9, 34.5), (3.7, 34.6), (3.6, 36.4), (3., 36.9), (2.7, 38.), (2.7, 39.3), (3.1, 39.4), (3.1, 39.8), (1.9, 40.), (1.7, 41.3), (1., 41.9), (0, 43.)]
    w = 8.7; gt = [ges(20.5, 0, 2 * w), ges(28.7), ges(34.), {'mk': lambda W: (W.setz('loewenfeld', w - 5.75, 18.05, .02, .92), W.setz('ross', w + 5.75, 18.05, .02, .92, spiegel=True))}, *[q for k in (-3.1, 3.1) for z in np.arange(20.7, 25., .62) for q in auf(w + k, z, 1. if int(z * 2) % 2 else .8, .5, H)],
        *fen(w, 20.8, 2., 3.9, 'b', 2, 4, H, 'hi', .16), *[q for k in (-1.95, 1.95) for q in fen(w + k, 20.8, 1.3, 3.2, 'b', 1, 3, H, 'hi', .16) + bogen(w + k, 20.8, 1.3, 3.2, .3)], *bogen(w, 20.8, 2., 3.9, .32), *bogen(w, 20.8, 2., 3.9, .65), *auf(w, 25., .7, 1.1, H, 'o'), *[q for k in (-1.7, 1.7) for q in auf(w + k, 28.0, .9, .8, H)], *auf(w, 27.7, 4., .4, H),
        *[q for k in (-1, 1) for z in (24.4, 27.) for q in fen(w + k * 2.9, z, .28, 1., 'r', 1, 1, H, 'off')], *[q for k in (-3.3, 3.3) for q in auf(w + k, 29.3, 1.7, 4., 'dh', 'b')], {'c': 'dark', 's': [{'p': [(w + x, 34.9 + y) for x, y in _o(2., 3.4)]}]}, *bogen(w, 34.9, 2., 3.4, .3), ges(38.8), {'mk': lambda W: W.setz('kartusche', w, 39.6, .04, .95)}]
    frei((0, yg - .1), (0, -1), GP, zc - .1, D, gt, H, 1.2, False); f_ = [(9., 23.4), (0, 35.9)]
    for k in (-1, 1):
        for (xa, za_), (xb, zb_) in zip([(8.75, 21.3), (4.7, 29.7)], [(4.7, 29.7), (0, 35.9)]): f = [(k * xa, yg + .3, za_), (k * xb, yg + .3, zb_), (k * xb, yni - 3., zb_), (k * xa, yni - 3., za_)]; B.f(f, S); B.f(f[::-1], S)
    B.leiste([(0, yg + 1., 35.9), (0, yni - 3., 35.9)], .36, .14, S); [B.f([(-8.75, yni - 3., 21.3), (8.75, yni - 3., 21.3), (4.7, yni - 3., 29.7), (0, yni - 3., 35.9), (-4.7, yni - 3., 29.7)][::k], S) for k in (1, -1)]
    uhr(B, (0, yg - .3, 31.35), (0, -1), 1.75, 'nord'); B.leiste([(2.22 * math.cos(q), yg - .2, 31.35 + 2.22 * math.sin(q)) for q in np.linspace(0, 2 * pi, 41)[:-1]], .24, .2, H, (0, -1, 0), True)
    B.dreh(0, yg - .25, [(35.5, .72), (35.7, .66), (36.2, .5), (36.8, .4), (37.1, .1)], 'brz', 14); B.kasten(-1.3, yg - .7, 34.5, 2.6, .7, .3, H); [B.saeule(k * 1.75, yg - .35, 34.6, 38.7, .22, H) for k in (-1, 1)]
    for k in (-1, 1):
        plastik(B, 'figur', k * 3.3, yg - .45, 29.3, 3.1, (0, -1), H); B.kasten(k * 3.3 - .55, yg - .8, 28.9, 1.1, .8, .4, H); plastik(B, 'figur', k * 2.6, yg - .4, 34.6, 2.5, (0, -1), H); obelisk(k * 4.5, yg + .4, 34.6, 2.6, .5); obelisk(k * 2.9, yg + .4, 39.8, 2.4, .45); krone(k * 6.3, yg + .3, 25.3, .5)
        B.balustrade([(k * 1.95 + .75, yg - .6), (k * 1.95 - .75, yg - .6)], 20.6, .95, H, .3, False)
        x = k * 9.6; B.kasten(x - 1.15, yg - .55, zc - 1.2, 2.3, 2.3, 7.9, D, H); [B.leiste([(x - 1.15, yg - .55, z), (x + 1.15, yg - .55, z), (x + 1.15, yg + 1.75, z), (x - 1.15, yg + 1.75, z)], .3, .22, H, None, True) for z in (zc + .1, 21.6, 24.2)]      # Ecktürmchen mit Kupferhaube
        for n, p in (((0, -1), (x, yg - .56)), ((k, 0), (x + k * 1.16, yg + .6))): u = np.array([n[1], -n[0]]); q = [(*(np.array(p) + np.array(n) * .03 + u * a), z) for a, z in ((-.42, 22.), (.42, 22.), (.42, 23.8), (-.42, 23.8))]; B.f(q, 'dark'); B.f(q[::-1], 'dark')
        for (z0, r0), (z1, r1) in zip([(24.3, 1.55), (24.7, 1.35), (25.5, .75), (26.6, .32), (30.8, .03)], [(24.7, 1.35), (25.5, .75), (26.6, .32), (30.8, .03)]): A, C = [[(x - r, yg + .6 + r, z), (x + r, yg + .6 + r, z), (x + r, yg + .6 - r, z), (x - r, yg + .6 - r, z)] for r, z in ((r0, z0), (r1, z1))]; [B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], K) for i in range(4)]
        [B.dreh(x + a * 1.35, yg + .6 + b * 1.35, [(24.5, .16), (25.2, .12), (25.9, .02)], K, 6) for a in (-1, 1) for b in (-1, 1)]
    setz(B, 'koenig', (0, yg + .5, 42.7), (-1, 0), .8, n=(0, -1))
    # ---- Altan: drei Bögen auf fünf Stufen, Balkon, Baldachin mit Kupferhaube ----
    XA, yb = 10.4, -40.2; za = 8.3; tief = yg - yb; o = lambda u, w, h: [(u + x, z) for x, z in _o(w, h)]; BG = ((-6.9, 3.5, 5.3), (0, 4.7, 5.6), (6.9, 3.5, 5.3))
    for i in range(6): e = .36 * i; B.prisma([(-XA - 1. - e, yg + .2), (XA + 1. + e, yg + .2), (XA + 1. + e, yb - 1.1 - e), (-XA - 1. - e, yb - 1.1 - e)], 0, T0 - .15 * i, H, 'pave' if i == 0 else H)
    B.loch((XA, yb), (-XA, yb), T0, [(0, 0), (2 * XA, 0), (2 * XA, za - T0), (0, za - T0)], [o(XA - k, w, h) for k, w, h in BG], 1.3, D)
    for p, q in (((XA, yg), (XA, yb)), ((-XA, yb), (-XA, yg))): B.loch(p, q, T0, [(0, 0), (tief, 0), (tief, za - T0), (0, za - T0)], [o(tief / 2, 2.9, 5.)], 1.2, D)
    for k, w, h in BG:
        for g, br in ((.14, .24), (.55, .5)): P = _o(w + 2 * g, h + g); B.leiste([(k + x, yb - .04, T0 + z) for x, z in P[1:] + P[:1]], br, .14 if g < .3 else .2, H, (0, -1, 0))
        if k: B.kasten(k - .34, yb - .4, T0 + h - .1, .68, .4, 1.05, H); setz(B, 'maske', (k, yb - .4, T0 + h + .02), (-1, 0), 1.05, n=(0, -1))
        else: setz(B, 'laub', (0, yb - .02, 6.95), (-1, 0), .92, n=(0, -1), kz=.80)
        B.dreh(k, yb + tief * .55, [(6., .05), (5.9, .32), (5.2, .4), (4.9, .1)], 'lampe', 8); B.stab((k, yb + tief * .55, 6.), (k, yb + tief * .55, 7.4), .03, 'iron', 5)
    for x in (-10., -4.4, 4.4, 10.): B.kasten(x - .7, yb - .45, T0, 1.4, .5, za - T0, H); [B.leiste([(x - .72, yb - .47, T0 + z), (x + .72, yb - .47, T0 + z)], .05, .04, 'dh', (0, -1, 0)) for z in np.arange(.6, 7., .6)]; B.kasten(x - .85, yb - .6, 4.9, 1.7, .65, .3, H); dr(B, x, yb - .3, [(9.4, .42), (9.55, .42), (9.6, .26), (9.75, .26), (9.85, .44), (10.1, .56), (10.35, .5), (10.6, .26), (10.75, .1), (10.85, .03)], H, 12)
    B.f([(XA, yg, 7.5), (XA, yb, 7.5), (-XA, yb, 7.5), (-XA, yg, 7.5)], 'pl'); [B.leiste([(x, yb, 7.4), (x, yg, 7.4)], .8, .5, H, (0, 0, -1)) for x in (-4.4, 4.4)]; B.prisma([(-XA - .35, yg), (XA + .35, yg), (XA + .35, yb - .55), (-XA - .35, yb - .55)], za - .35, za, H, 'pave')
    [B.balustrade(q, za, 1., H, .34, False) for q in ([(XA + .1, yg), (XA + .1, yb - .3), (4.9, yb - .3)], [(-4.9, yb - .3), (-XA - .1, yb - .3), (-XA - .1, yg)], [(3.7, yb - .55), (-3.7, yb - .55)])]; B.prisma([(-3.9, yb), (3.9, yb), (3.9, yb - .8), (-3.9, yb - .8)], za - .5, za, H)
    for x in (-3.3, 3.3): Wd(B, (4., yb), (-4., yb), H).kons(4. - x, 6.75, 7.85, .5, .7)
    for k in (-1, 1):         # Standfiguren auf Säulen, Löwen auf den Treppenwangen
        x = k * (XA + .5); B.kasten(x - .8, yb - .9, T0, 1.6, 1.6, 3.1, H); B.saeule(x, yb - .1, T0 + 3.1, 11.4, .5, H); plastik(B, 'figur', x, yb - .1, 11.4, 3.4, (k * .25, -1), H); x = k * (XA + 1.35); B.prisma([(x - k * 1.45, yb - 2.45), (x + k * .85, yb - 2.45), (x + k * .85, yb + 1.9), (x - k * 1.45, yb + 1.9)], .05, 1.25, H); B.prisma([(x - k * 1.55, yb - 2.55), (x + k * .95, yb - 2.55), (x + k * .95, yb + 2.), (x - k * 1.55, yb + 2.)], 1.25, 1.42, H, H, H); setz(B, 'portalloewe', (x, yb - .95, 1.42), (k, 0), 1., n=(0, -1))
    yf, yh = yb + .15, yg; ze = 14.; bw = 4.15
    for x in (-bw, bw): B.kasten(x - .5, yf - .5, za, 1., 1., ze - za, D); B.kasten(x - .65, yf - .65, za, 1.3, 1.3, 1.1, H); B.kasten(x - .62, yf - .62, ze - .7, 1.24, 1.24, .7, H); B.kasten(x - .4, yh - .5, za, .8, .6, ze - za, D)
    for x in (-2.15, 2.15): B.kasten(x - .5, yf - .5, za, 1., 1., 1., H); B.saeule(x, yf, za + 1., ze, .36, H)
    B.zug([(bw + .55, yh), (bw + .55, yf - .55), (-bw - .55, yf - .55), (-bw - .55, yh)], ze, 16.4, H, lambda i, L: [ges(ze + .35), ges(ze + .7), ges(16.2), *(relief_(1.15, ze + .85, 1.5, 1.15, 'dh', H, 2) + relief_(L - 1.15, ze + .85, 1.5, 1.15, 'dh', H, 4) if L > 7 else relief_(L / 2, ze + .85, 2.6, 1.15, 'dh', H, 6))], False); B.f([(bw + .5, yh, ze), (bw + .5, yf - .5, ze), (-bw - .5, yf - .5, ze), (-bw - .5, yh, ze)], 'pl')
    P = [(2.7, ze + .5), (2.7, 16.1), (2.9, 16.2), (2.75, 16.7), (2.1, 17.5), (1.3, 18.2), (.6, 18.9), (0, 20.)]; frei((0, (yf + yh) / 2 - .1 - ((yh - yf) / 2 + .7) * 1.12 - .12), (0, -1), P, ze + .4, H, [{'mk': lambda W: W.setz('wappen', 2.9, ze + .7, .04, 1.08)}], H, 1.5, True)
    yc = (yf + yh) / 2 - .1; ry = (yh - yf) / 2 + .7; pr = [(1.12, 16.35), (1.08, 16.55), (1.0, 17.3), (.92, 18.2), (.80, 19.1), (.62, 19.9), (.40, 20.5), (.22, 21.2), (.11, 22.1), (.08, 22.8)]
    for (r0, z0), (r1, z1) in zip(pr, pr[1:]): A, C = [[(-(bw + .55) * r, yc + ry * r, z), ((bw + .55) * r, yc + ry * r, z), ((bw + .55) * r, yc - ry * r, z), (-(bw + .55) * r, yc - ry * r, z)] for r, z in ((r0, z0), (r1, z1))]; [B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], K) for i in range(4)]; [B.leiste([A[i], C[i]], .22, .13, K, (A[i][0], A[i][1] - yc, 4)) for i in range(4)]; [B.leiste([tuple(np.array(A[i]) + (np.array(A[(i + 1) % 4]) - A[i]) * v), tuple(np.array(C[i]) + (np.array(C[(i + 1) % 4]) - C[i]) * v)], .07, .06, K, (*(np.array(A[i][:2]) + A[(i + 1) % 4][:2] - [0, 2 * yc]), 6)) for i in range(4) for v in (.2, .4, .6, .8)]
    B.leiste([(-(bw + .55) * 1.12, yc + ry * 1.12, 16.35), ((bw + .55) * 1.12, yc + ry * 1.12, 16.35), ((bw + .55) * 1.12, yc - ry * 1.12, 16.35), (-(bw + .55) * 1.12, yc - ry * 1.12, 16.35)], .3, .3, K, None, True); B.dreh(0, yc, [(22.7, .5), (22.9, .62), (23.1, .4), (23.3, .34), (23.7, .52), (24.2, .56), (24.7, .42), (25.1, .08)], K, 9)
    for x in (-22.6, 22.5, -13.4, 13.4): rohr(B, x, (yn if abs(x) > 20 else yg) - .16, .1, 17.6)
    # ---- Rundtürme ----
    for cx, s in ((-17.7, -1), (17.6, 1)):
        cy = -34.; r = 3.75; O = B.ecke(cx, cy, r, 16)[::-1]; f16 = 2 * r * math.tan(pi / 16)
        B.zug(O, 0, 20.3, D, lambda i, L: [ges(.15), ges(2.6), ges(6.9), ges(11.4), ges(13.1), ges(17.4), ges(17.7), *fugen(np.arange(1.2, 6.8, .62), L, [(L / 2, 1.3)] if i % 2 == 0 else []), *relief_(L / 2, 11.65, L * .96, 1.25, 'dh', H, i), *([*fen(L / 2, 3.6, .8, 2., 'b', 1, 2, R), *bogen(L / 2, 3.6, .8, 2., .2), *kreuz(L / 2, 8.2, 1., 2.6, 2), *fe(L / 2, 13.6, 1.05, 2.7, 'b', 2, None, False), *auf(L / 2, .5, .8, 1., 'dark')] if i % 2 == 0 else [*auf(.1, 7.4, .24, 9.9, H), *auf(L - .1, 7.4, .24, 9.9, H), *auf(L / 2, 18.4, .5, .9, H, 'o')])])
        B.dreh(cx, cy, [(6.9, r), (7.2, r + .55), (7.4, r + .6), (7.5, r + .1)], H, 16); B.dreh(cx, cy, [(17.3, r), (17.7, r + .45), (17.9, r + .45), (18., r + .02)], H, 16); B.dreh(cx, cy, [(19.9, r + .02), (20.2, r + .3), (20.4, r + .3), (20.45, 0)], H, 16)
        q = B.ecke(cx, cy, r + .42, 16); B.balustrade([p for p in q if (p[1] - cy) < -2.2], 7.45, .85, H, .32, False)
        rk_ = 2.75; B.dreh(cx, cy, [(20.4, rk_), (24.3, rk_)], 'dh', 8); A8 = [(cx + (r - .45) * math.cos(pi / 8 + i * pi / 4) / math.cos(pi / 8), cy + (r - .45) * math.sin(pi / 8 + i * pi / 4) / math.cos(pi / 8)) for i in range(8)][::-1]      # offene Laube mit Maßwerkbögen
        for i in range(8):
            a, b = A8[i], A8[(i + 1) % 8]; L = math.dist(a, b); B.loch(a, b, 20.45, [(0, 0), (L, 0), (L, 4.1), (0, 4.1)], [o(L / 2, L - .95, 3.5)], .5, D); B.saeule(*(np.array(a) * 1.0), 20.45, 23.1, .3, H); m_ = (np.array(a) + b) / 2; n = m_ - [cx, cy]; n /= np.linalg.norm(n); u = (np.array(b) - a) / L; B.balustrade([tuple(np.array(a) + u * .5), tuple(np.array(b) - u * .5)], 20.45, .75, H, .3, False); P = lambda x, z: (*(m_ + u * x + n * .02), z)
            [B.leiste([P(.38 * math.cos(t) + c, zz + .38 * math.sin(t)) for t in np.linspace(0, 2 * pi, 11)[:-1]], .12, .1, H, (*n, 0), True) for c, zz in ((-.42, 23.), (.42, 23.), (0, 23.5))]; B.leiste([P(-.9, 22.55), P(.9, 22.55)], .12, .1, H, (*n, 0)); w_ = L - .95 + .3; z_ = _o(w_, 3.65); B.leiste([P(x, 20.45 + z) for x, z in z_[1:] + z_[:1] if z > .8], .26, .14, H, (*n, 0))
        B.dreh(cx, cy, [(24.4, r - .4), (24.6, r), (24.9, r + .45), (25.2, r + .5)], H, 16); pf = [(25.1, r + .75), (25.5, r + .3), (26.4, 3.35), (27.6, 2.85), (29.2, 2.4), (30.8, 2.1)]; B.dreh(cx, cy, pf, K, 8); rp = lambda pf, b=.2: [B.leiste([(cx + a / math.cos(pi / 8) * math.cos(pi / 8 + i * pi / 4), cy + a / math.cos(pi / 8) * math.sin(pi / 8 + i * pi / 4), z) for z, a in pf], b, .13, K, (math.cos(pi / 8 + i * pi / 4), math.sin(pi / 8 + i * pi / 4), .5)) for i in range(8)]; rp(pf)
        [B.leiste([(cx + a * math.cos(q) - a * math.tan(pi / 8) * v * math.sin(q), cy + a * math.sin(q) + a * math.tan(pi / 8) * v * math.cos(q), z) for z, a in pf], .07, .06, K, (math.cos(q), math.sin(q), .5)) for i in range(8) for q in (i * pi / 4,) for v in (-.5, 0, .5)]
        for i in range(4): q = i * pi / 2 + pi / 4; B.gaube((cx + 2.75 * math.cos(q), cy + 2.75 * math.sin(q), 28.), (math.cos(q), math.sin(q)), .8, .7, 1., K, K, [lam(.4, 28.1, .45, .55, 'b')])
        B.dreh(cx, cy, [(30.7, 2.1), (30.9, 2.45), (31.1, 2.45), (31.15, 0)], H, 8); G8 = [(cx + 2.4 * math.cos(pi / 8 + i * pi / 4), cy + 2.4 * math.sin(pi / 8 + i * pi / 4)) for i in range(8)]; [B.leiste([(*p, z) for p in G8], .07, .06, 'iron', None, True) for z in (31.6, 32.1)]; [B.stab((*p, 31.1), (*p, 32.15), .04, 'iron', 5) for p in G8]
        B.zug(B.ecke(cx, cy, 1.65)[::-1], 31.1, 34., D, lambda i, L: [ges(33.8), *auf(.12, 31.1, .22, 2.7, H), *auf(L - .12, 31.1, .22, 2.7, H), *(auf(L / 2, 31.2, .7, 2., 'dark', 'r') if i % 2 else [])]); B.dreh(cx, cy, [(33.9, 1.7), (34.1, 2.05), (34.3, 2.05)], H, 8); pf = [(34.3, 2.15), (34.6, 1.95), (35.3, 1.65), (36.1, 1.05), (36.7, .5), (37.4, .26), (39., .14), (43.4, .04)]; B.dreh(cx, cy, pf, K, 8); rp(pf[:5], .12); B.dreh(cx, cy, [(41.2, .05), (41.4, .3), (41.7, .34), (42., .1)], 'gold', 8); B.fahne(cx, cy, 43.1, 1.1)
        q = math.atan2(-1, s * .75); n = np.array([math.cos(q), math.sin(q)]); p = np.array([cx, cy]) + n * (r + .5); u = np.array([n[1], -n[0]]); P = [(1.25, 0), (1.25, 3.2), (1., 3.9), (.4, 4.6), (0, 5.9)]; a, b, _u = frei(p, n, P, 0, H, [*tuer(1.25, .2, 1.1, 2.6, 'g', 'holz'), *bogen(1.25, .2, 1.1, 2.6, .18, 'g'), *zier(1.25, 2.9, 1.8)], H, .9, True); [B.f([(*e, 0), (*(e - n * 1.2), 0), (*(e - n * 1.2), 3.2), (*e, 3.2)][::k], H) for e in (a, b) for k in (1, -1)]      # Seitenpförtchen
    # ================= Südfront =================
    ys, yM, cX = 38., 41.5, -.3; XM = 18.4; zm = 22.8
    def seit(L): return [ges(.15), ges(2.6), ges(6.8), ges(7.6), ges(zt - .8), ges(zt - .15), *fug(L, [(L * (i + .5) / 3, 4.2) for i in range(3)], 6.6)] + [q for i in range(3) for u in [L * (i + .5) / 3] for q in [*fen(u - .7, .5, 1.1, 1.4, 'r', 2, 1, R), *fen(u + .7, .5, 1.1, 1.4, 'r', 2, 1, R), *auf(u, 1.95, 3., .2, H), *fe(u, 3.2, 3.2, 2.9, 'b', 4), *auf(u, 6.75, 4.3, .95, H), *[v for k in range(6) for v in auf(u + (k - 2.5) * .6, 6.95, .36, .55, 'dh')], *[v for k in (-1, 1) for v in auf(u + k * 1.8, 6.1, .4, .7, H)],
        *auf(u, 8., 4.3, 6.1, H, 'b'), *[v for k in (-.88, .88) for v in fen(u + k, 8.1, 1.5, 3.4, 'b', 2, 4, R, 'hi') + bogen(u + k, 8.1, 1.5, 3.4, .12)], *_luen(u, 11.75, 3.3, R), *[v for g in (.12, .4, .75) for v in bogen(u, 8.1, 3.5, 5.6, g)], *zier(u, 14., 3.6)]]
    for s in (-1, 1): a, b = sorted((s * XM + cX, s * 36.3)); B.wand((a, ys), (b, ys), 0, zt, D, [seit]); e = (b - a) / 3; B.wand(*(((s * 36.3, 34.), (s * 36.3, ys)) if s < 0 else ((s * 36.3, ys), (s * 36.3, 34.))), 0, zt, D, [ges(.15), ges(6.8), ges(7.6), ges(zt - .8)]); [steingaube((a + e * (i + .5), ys), (0, 1), zt - .1, 3.1, 6.) for i in range(3)]; [B.balustrade([(a + e * i + .2, ys - .2), (a + e * i + e / 2 - 1.7, ys - .2)], zt, .8, H, .5, False) for i in range(1, 3)]
    def mitte(L):
        us = [L / 2 + k * 10.6 for k in (-1, 0, 1)]; t = [ges(.15), ges(7.3), ges(8.2), ges(18.5), ges(18.95), ges(zm - .8), ges(zm - .1), *fug(L, [(u, 7.) for u in us], 6.8), *[q for u in us for s in (-1, 1) for k, z in enumerate(np.arange(8.6, 13.4, .62)) for q in auf(u + s * 3.25, z, 1.15 if k % 2 else .8, .42, H)]]
        for u in us:
            t += [*auf(u, T0 - .1, 6.6, 6.1, H, 'b'), *tor(u, T0, 5.2, 5.4, 1.3, True), *bogen(u, T0, 5.2, 5.4, .8), {'mk': lambda W, u=u: W.setz('maske', u, T0 + 5.35, .06, 1.35)}]
            t += [*saal(u), *bogen(u, 8.8, 5.3, 7.3, 1.), *zier(u, 16.2, 4.)]
            t += [q for k in (-2.5, 0, 2.5) for q in fen(u + k, 19.35, 1.6, 2.1, 'r', 2, 2, R) + auf(u + k - 1.25, 19.1, .55, 2.7, H)] + auf(u + 3.75, 19.1, .55, 2.7, H) + auf(u, 19.05, 8., .2, H) + auf(u, 21.6, 8., .3, H)
        return t + [q for v in (.9, L / 2 - 5.3, L / 2 + 5.3, L - .9) for q in auf(v, 0, 1.7, 7.2, H) + auf(v, 18.9, 1.3, 3.6, H)]
    B.wand((-XM + cX, yM), (XM + cX, yM), 0, zm, D, [mitte]); [B.wand(p, q, 0, zm, D, [lambda L: [ges(.15), ges(7.3), ges(8.2), ges(18.5), ges(zm - .8), ges(zm - .1)]]) for p, q in (((-XM + cX, ys - 6.), (-XM + cX, yM)), ((XM + cX, yM), (XM + cX, ys - 6.)))]
    for i, x in enumerate((-XM + .9, -5.3, 5.3, XM - .9)):         # Wandsäulen mit Standbildern unter Baldachinen
        x += cX; B.kasten(x - .9, yM, 0, 1.8, 1., 7.6, H); B.kasten(x - 1.02, yM, 0, 2.04, 1.14, 1.5, H); [B.kasten(x - .97, yM, z, 1.94, 1.08, .5, H, H, H) for z in np.arange(1.7, 4.2, .6)]; B.kasten(x - 1.05, yM, 4.4, 2.1, 1.2, .35, H, H, H); B.kasten(x - 1.05, yM, 7.1, 2.1, 1.2, .5, H, H, H); B.kasten(x - .75, yM, 7.6, 1.5, 1., 1.1, H); B.saeule(x, yM + .5, 8.7, 13.9, .46, H); plastik(B, 'figur', x, yM + .5, 13.9, 2.9, (0, 1), H); B.dreh(x, yM + .45, [(17., .3), (17.2, .65), (17.7, .62), (17.8, .4), (18.4, .1)], H, 8); krone(x, yM - .3, 25.2, .42); B.kasten(x - .75, yM - .7, zm, 1.5, .8, 2.4, H)
    for k in (-1, 0, 1):        # Balkone vor den großen Fenstern, Giebel mit Figurennische
        u = cX + k * 10.6; B.prisma([(u - 4., yM), (u + 4., yM), (u + 4., yM + 1.), (u - 4., yM + 1.)], 7.55, 7.9, H); B.balustrade([(u - 4., yM + .85), (u - 1.9, yM + .85)], 7.9, .85, H, .9, False); B.balustrade([(u - 1.9, yM + .85), (u + 1.9, yM + .85)], 7.9, .85, H, .32, False); B.balustrade([(u + 1.9, yM + .85), (u + 4., yM + .85)], 7.9, .85, H, .9, False)
        for q in (-3.6, -1.5, 1.5, 3.6): B.f([(u + q - .22, yM + .85, 7.55), (u + q + .22, yM + .85, 7.55), (u + q + .22, yM + .05, 6.2), (u + q - .22, yM + .05, 6.2)][::-1], H); [B.f([(u + q + v * .22, yM, 7.55), (u + q + v * .22, yM + .85, 7.55), (u + q + v * .22, yM + .05, 6.2)][::w], H) for v in (-1, 1) for w in (-1, 1)]
        P = [(5.25, zm), (5.25, 25.), (4.6, 25.3), (3.95, 26.4), (3.35, 27.8), (2.9, 29.4), (2.6, 30.6), (2.3, 30.7), (2.3, 31.5), (2.6, 31.6), (2.6, 31.95), (1.8, 32.), (1.75, 33.), (1.1, 33.5), (.45, 34.), (0, 34.7)]; g = 5.25
        frei((u, yM - .05), (0, 1), P, zm - .1, D, [*auf(g, 23.3, 3.6, 4.9, H, 'b'), *auf(g, 23.7, 1.5, 3.4, 'dh', 'b'), *[q for i in range(9) for a in [pi * (i + .5) / 9] for q in auf(g + 1.35 * math.cos(a), 26.35 + 1.35 * math.sin(a) - .25, .42, .5, H, 'o')], *[q for v in (-1.35, 1.35) for q in auf(g + v, 23.9, .5, 2.2, H, 'o')], *auf(g, 29., 2.8, 1.6, H), *auf(g, 29.2, 2.3, 1.2, 'dh'), ges(30.9), *bogen(g, 32., 2., 1.3, .1, 'b'), *[q for v in (-3.3, 3.3) for q in fen(g + v, 24.6, .22, 1.1, 'r', 1, 1, H, 'off')]], H, .8, True)
        plastik(B, 'figur', u, yM + .25, 23.7, 2.7, (0, 1), H) if k < 1 else None; B.kasten(u - .7, yM - .05, 23.2, 1.4, .7, .5, H); dach2((u, yM), (0, 1), 5.1, zm + .2, 33., 10.)
        for v in (-1, 1): B.dreh(u + v * 2.75, yM - .4, [(31.9, .02), (30.75, .02), (30.8, .3), (31.2, .34), (31.5, .1)], H, 7); B.dreh(u + v * 4.9, yM - .4, [(25., .4), (25.4, .34), (25.8, .44), (26.1, .1)], H, 7)
    yF = 31.5; zF = 34.6
    for q in ([(-XM + cX, yM + .4, zm - .4), (XM + cX, yM + .4, zm - .4), (XM + cX, yF, zF), (-XM + cX, yF, zF)], [(XM + cX, 17.6, 21.), (-XM + cX, 17.6, 21.), (-XM + cX, yF, zF), (XM + cX, yF, zF)]): B.f(q, S)
    B.leiste([(-XM + cX, yF, zF), (XM + cX, yF, zF)], .4, .14, S); B.leiste([(-XM + cX, yM + .4, zm - .4), (XM + cX, yM + .4, zm - .4)], .2, .2, K, (0, 1, 0))
    for s in (-1, 1):           # gestaffelte Schildgiebel mit Voluten und Kupfertürmchen
        x = cX + s * XM; a = yM; pr = [(yM, zm), (yM, 25.2), (39.9, 25.4), (39., 27.4), (38.3, 27.5), (38.2, 29.), (37., 29.3), (36., 31.4), (35.2, 31.5), (35.1, 33.), (34., 33.3), (33.2, 35.6), (yF + .9, 35.8), (yF - .9, 35.8), (29.8, 35.6), (28.4, 33.3), (26.6, 32.9), (25., 30.), (23.4, 29.6), (21.4, 26.8), (19.6, 26.2), (17.6, 22.6), (17.6, 21.)]
        for e, w in ((x + s * .35, s), (x - s * .35, -s)): n_ = [(e, y, z) for y, z in pr] + [(e, 17.6, 17.), (e, yM, 17.)]; B.platte((e, 0, 0), (0, 1, 0), (0, 0, 1), sg.Polygon([(y, z) for _, y, z in n_]).buffer(0), D, 0., (w, 0, 0))
        [B.f([(x + .35, *p), (x + .35, *q), (x - .35, *q), (x - .35, *p)][::k], H) for p, q in zip(pr, pr[1:]) for k in (1, -1)]; B.leiste([(x, y, z + .05) for y, z in pr], .95, .16, H); [B.dreh(x, y, [(z, .4), (z + .5, .3), (z + .9, .42), (z + 1.3, .3), (z + 1.6, .05)], H, 7) for y, z in ((40.8, 25.2), (38.4, 28.6), (35.4, 32.6), (28.6, 33.2), (24.4, 29.8))]; B.f([(x, 17.6, 0), (x, ys - 5.9, 0), (x, ys - 5.9, 18.), (x, 17.6, 18.)], D)
        O = B.ecke(x, yF, 1.05)[::-1]; B.zug(O, 34., 38.4, H, lambda i, L: [ges(38.2), *(auf(L / 2, 36.2, .45, 1.5, 'dark', 'b') if i % 2 else [])]); B.dreh(x, yF, [(38.4, 1.3), (38.7, 1.25), (39.4, .95), (40.2, .4), (40.7, .16), (43.4, .03)], K, 8)
        b0, b1 = sorted((x, s * 36.6)); B.sattel(b0, b1, 17.5, ys, zt, zS, S, .45); b0, b1 = sorted((s * 36., s * xf)); B.sattel(b0, b1, 17.5, 31.2, zt, 28., S, .45); [B.f([(e, 17.5, zt), (e, ys, zt), (e, (17.5 + ys) / 2, zS)][::k], D) for e in (s * 36.5,) for k in (1, -1)]
        b0, b1 = sorted((s * 45.8, s * xi)); B.wand((b0, 31.2), (b1, 31.2), 0, zt, D, [wand_(1)])
    # Terrasse mit Freitreppe und geschwungener Brüstung
    TE = [(-37.6, 37.), (-37.6, 45.6), (-24.8, 45.6), (-23.6, 48.2), (-20.2, 49.8), (-12.6, 49.8), (11., 49.8), (19., 49.8), (22.2, 48.4), (23.8, 45.8), (36.4, 45.8), (36.4, 37.)]; P_ = sg.Polygon(TE); B.zug(TE[::-1] if P_.exterior.is_ccw else TE, 0, T0, 'dh') if False else [B.f([(*a, 0), (*b, 0), (*b, T0), (*a, T0)], 'dh') for a, b in zip(TE, TE[1:])]
    for V, T, _ in felder(P_): [B.f([(*V[i], T0) for i in t], 'pave') for t in T]
    B.balustrade(TE[1:6], T0, 1., H, .5, False); B.balustrade(TE[6:11], T0, 1., H, .5, False); [B.kasten(-12.4, 49.75 + .42 * i, 0, 23.2, .44, T0 - .15 * (i + 1), H) for i in range(5)]; [B.kasten(x - .6, 49.3, 0, 1.2, 3., 1.4, H) for x in (-13., 11.4)]
    # ================= Höfe und Mitteldeck =================
    def hf(u, z, w, h): return [{'mk': lambda W: (W.loch(boeg(u, z, w, h), .3), W.glas(boeg(u, z, w, h), -.27), W.gitter(boeg(u, z, w, h), -.22, [u], [z + h - w / 2], .07, R, 0), W.box(u - w / 2 - .2, u + w / 2 + .2, z - .18, z, .14))}]
    hw = lambda n: (lambda L: [ges(7.2), ges(12.8), ges(zt - .3), *[q for i in range(n) for u in [L * (i + .5) / n] for z, w, h in ((2., 1.6, 3.8), (8.2, 1.6, 3.4), (13.6, 1.5, 2.8)) for q in hf(u, z, w, h)]])
    zd = 20.9
    for s in (-1, 1):
        E = [(s * 32., 17.5), (s * xi, 17.5), (s * xi, yni), (s * 32., yni)]; E = E if s < 0 else E[::-1]; E = [E[i] for i in (0, 1, 2, 3)]
        for i in range(4): a, b = E[i], E[(i + 1) % 4]; B.wand(a, b, 0, zt if abs(a[0] - b[0]) > 1 or abs(a[0]) > 40 else zd + .4, 'plg', [hw(4 if abs(a[0] - b[0]) > 1 else 8)])
        B.f([(-s * -xi, 17.5, .05), (s * 32., 17.5, .05), (s * 32., yni, .05), (s * xi, yni, .05)], 'pave')
        t = -s; [B.f([(s * 50.8, y, 17.), (s * 55., y, 17.), (s * 55., y, 21.4), (s * 50.8, y, 21.4)][::k], 'plg') for y in (8.6, -10.8) for k in (1, -1)]; q = [(s * xi, 8.6), (s * 46.6, 8.6), (s * 46.6, -10.8), (s * xi, -10.8)]; q = q if t > 0 else q[::-1]; B.zug(q, 0, 21.4, 'plg', lambda i, L: [*hw(4 if L > 8 else 1)(L), *([hf(.8 + (L - 1.6) * (i + .5) / 4, 17.6, 1.5, 2.6) for i in range(4)] if L > 8 else [])], False); m = -1.1
        for v in (1, -1): y = m + v * 10.; [B.f([(s * 57., y, 21.3), (s * 46.2, y, 21.3), (s * 49.6, m, 31.4), (s * 57., m, 31.4)][::k], S) for k in (1, -1)]
        [B.f([(s * 46.2, m + 10., 21.3), (s * 46.2, m - 10., 21.3), (s * 49.6, m, 31.4)][::k], S) for k in (1, -1)]; [B.f([(s * 57., m + 10., 21.3), (s * 57., m - 10., 21.3), (s * 57., m, 31.4)][::k], S) for k in (1, -1)]
        for y in (-9.4, 7.2): O = B.ecke(s * 47.2, y, 2.)[::-1]; B.zug(O, 0, 21.6, 'plg', lambda i, L: [ges(7.2), ges(12.8), ges(21.4), *[q for z in (3., 9., 14.6) for q in hf(L / 2, z, .8, 2.6)]]); B.dreh(s * 47.2, y, [(21.6, 2.3), (22., 2.45), (22.6, 2.4), (24.2, 1.7), (25.2, .7), (26., .3), (28.4, .03)], K, 8)
        O = B.ecke(s * 41., -19.6, 2.8)[::-1]; B.zug(O, 0, 20.4, 'plg', lambda i, L: [ges(7.2), ges(12.8), *[q for z in (3., 9., 14.6) for q in hf(L / 2, z, 1., 2.6)]]); B.pyramide(B.ecke(s * 41., -19.6, 2.8), 20.4, (s * 41., -20.4, 26.4), S, .4)
        B.sattel(min(s * 32.2, s * 29.), max(s * 32.2, s * 29.), yni, 17.5, zd, 23.6, S, .3, False)
    B.f([(-32., 18.2, zd), (32., 18.2, zd), (32., yni - .4, zd), (-32., yni - .4, zd)], 'rf'); [B.wand(p, q, 15., zd + .5, 'plg') for p, q in (((-32., 17.8), (32., 17.8)),)]
    B.f([(-32., 17.6, 12.), (32., 17.6, 12.), (32., 17.6, 21.2), (-32., 17.6, 21.2)][::-1], D)
    # Glaspyramide (Ostdeck), Technik
    gx0, gx1, gy0, gy1 = 18.6, 27.4, -7.4, 5.6; gx, gz = (gx0 + gx1) / 2, 24.6; B.zug([(gx0, gy1), (gx1, gy1), (gx1, gy0), (gx0, gy0)], zd, zd + .9, 'zugd'); r0, r1 = gy0 + 4.4, gy1 - 4.4
    for q in ([(gx0, gy1), (gx1, gy1), (gx, r1)], [(gx1, gy1), (gx1, gy0), (gx, r0), (gx, r1)], [(gx1, gy0), (gx0, gy0), (gx, r0)], [(gx0, gy0), (gx0, gy1), (gx, r1), (gx, r0)]): B.f([(*p, zd + .9 if p[0] != gx else gz) for p in q], 'glh', .4)
    for y in np.linspace(gy0, gy1, 10): t = min(max(y, r0), r1); [B.leiste([(x, y, zd + .95), (gx, t, gz + .05)], .1, .08, 'ws', (x - gx, 0, 4)) for x in (gx0, gx1)]
    B.kasten(16., -18.8, zd, 5., 4.4, 3.4, 'zugs', 'rf'); [B.kasten(15.4 + 3.6 * i, y, zd, 2.6, 2.2, 1.3, 'zugd') for i in range(2) for y in (9.4, 13.)]; B.kasten(-27.4, 10.6, zd, 11.6, 6.6, .4, 'be'); [B.stab((-27., y, zd + 1.2), (-16.4, y, zd + 1.2), .28, 'zugs', 8) for y in (11.6, 13.2, 14.8)]; [B.kasten(-16. , -2.6 + 2.3 * i, zd, 1.7, 1.9, 1., 'zugs') for i in range(4)]
    # rote Dächer zwischen Kuppelturm und Flügeln
    for sy, y0, y1 in ((-1, -12.2, yni + .4), (1, 12.2, 17.8)):
        for k in (-1, 1): [B.f(q[::w], c) for w in (1, -1) for q, c in (([(k * 5.4, y0, zd), (k * 5.4, y1, zd), (k * 5.4, y1, 27.6), (k * 5.4, y0, 27.6)], D), ([(k * 5.6, y0, 34.), (k * 5.6, y1, 27.8), (k * 10., y0, 25.4)], S), ([(k * 5.6, y1, 27.8), (k * 8.2, y1 - sy * 1., 25.), (k * 10., y0, 25.4)], S))]
        q = [(-5.6, y0, 34.), (5.6, y0, 34.), (5.6, y1, 27.8), (-5.6, y1, 27.8)]; B.f(q, S); B.f(q[::-1], S); q = [(-5.5, y1, zd), (5.5, y1, zd), (5.5, y1, 27.8), (-5.5, y1, 27.8)]; B.f(q, D); B.f(q[::-1], D)
    for sy, y0, y1 in ((-1, -12.2, yni + .4), (1, 12.2, 17.8)):       # Wände unter den Walmflächen bis aufs Flachdach
        for k in (-1, 1): Z = [(k * 5.3, y1, 27.75), (k * 8.2, y1 - sy, 24.95), (k * 10., y0, 25.35), (k * 10., 0, 25.35)]; [B.f([(p[0], p[1], zd - .3), (q[0], q[1], zd - .3), q, p], D) for p, q in zip(Z, Z[1:3])]
    for s in (-1, 1): B.f([(s * 36.03, 17.5, zt), (s * 36.03, 31.2, zt), (s * 36.03, 24.35, 28.)], D)
    # ================= Südtürme (quadratisch) =================
    for cx in (-41., 40.6):
        cy, h = 31.6, 5.; E = lambda e: [(cx - e, cy + e), (cx + e, cy + e), (cx + e, cy - e), (cx - e, cy - e)]; ez = [q for v in (.6,) for q in ()]
        def tw(i, L): return [*ban, ges(36.), ges(35.3), *fug(L, [(L / 2, 3.2)]), *[q for u in (.62, L - .62) for k, z in enumerate(np.arange(9., 35., .72)) for q in auf(u, z, 1.2 - (k % 2) * .4, .5, H)], *fe(L / 2, 2.4, 2., 4.6, 'b', 2), *fe(L / 2, 10.4, 2.4, 4.4, 'b', 3), *[q for k in (-1.5, 0, 1.5) for q in fen(L / 2 + k, 17., 1.1, 2.6, 'r', 1, 3, R)], *fen(L / 2, 23.4, .6, 2., 'r', 1, 2, 'dark'), *fen(L / 2, 27.6, .6, 2., 'r', 1, 2, 'dark'), *[q for k in (-.6, .6) for q in fen(L / 2 + k, 31.6, .8, 1.6, 'r', 1, 2, R)], *zier(L / 2, 33.3, 2.4), *bogenfries(34.4, .3, L - .3, .9)]
        B.zug(E(h), 0, 36.4, D, tw); B.prisma(E(h + .4), 36.4, 36.8, H); B.prisma(E(h + .75), 36.8, 37.3, H); g = E(h + .55)
        for i in range(4): a, b = np.array(g[i]), np.array(g[(i + 1) % 4]); u = (b - a) / math.dist(a, b); L = math.dist(a, b); B.balustrade([tuple(a), tuple(a + u * L * .3)], 37.3, 1., H, .45, False); B.balustrade([tuple(b - u * L * .3), tuple(b)], 37.3, 1., H, .45, False)
        for p in g: B.kasten(p[0] - .6, p[1] - .6, 37.3, 1.2, 1.2, 1.5, H); setz(B, 'greif', (*p, 38.8), (-(p[1] - cy), p[0] - cx), 1.05, n=((p[0] - cx) / 7.85, (p[1] - cy) / 7.85))
        e = 4.1; hp = [(4.75, 42.15), (4.35, 42.6), (3.75, 43.7), (3.05, 45.4), (2.45, 47.4), (2.05, 49.3)]
        for i in range(4):
            w = Wd(B, E(e)[i], E(e)[(i + 1) % 4]); m = e; l = kon((m + 2.2, 42.3), (m, 46.2), .12, 6); l = l + [(2 * m - x, z) for x, z in l[::-1][1:]]; G = P2([(0, 37.2), (2 * m, 37.2), (2 * m, 42.35), *l, (0, 42.35)]).buffer(0)
            for k in (-.85, .85): P = boeg(m + k, 38.3, 1.3, 3.7); w.loch(P, .7, H, 'dark'); w.gitter(P, -.4, [], np.arange(38.7, 42, .42), .2, 'holz', 0); w.bogen(m + k, 38.3, 1.3, 3.7, [(0, 0), (0, .1), (.16, .1), (.2, 0)])
            P = so.unary_union([kreis(m + .48 * math.cos(q), 43.2 + .48 * math.sin(q), .3, 8) for q in np.arange(8) * pi / 4] + [kreis(m, 43.2, .5)]); w.loch(P, .3, H, 'dark'); q = w.p(m, 0, .06); saeul(B, q[0], q[1], 38.35, 41.4, .13); w.box(m - 1.9, m + 1.9, 38.05, 38.3, .22); w.fertig(G)
            [w.box(x0, x1, 37.3, 41.7, .1) for x0, x1 in ((0, .75), (2 * m - .75, 2 * m))]; w.zug(l, [(.12, 0), (.12, .28), (-.2, .28), (-.26, 0)]); streifen(B, [w.p(x, z, .1) for x, z in l], [w.p(x, z, -2.6) for x, z in l], K); q = w.p(m, 0, .1); dr(B, q[0], q[1], [(46., .16), (46.3, .14), (46.4, .3), (46.6, .3), (46.7, .14), (46.95, .22), (47.2, .05)], H, 8)
            w.sims(41.75, KG, 0., m - 2.); w.sims(41.75, KG, m + 2., 2 * m); A_, C_ = [[(*E(r_)[j], z) for r_, z in hp] for j in (i, (i + 1) % 4)]; [B.f([A_[j], C_[j], C_[j + 1], A_[j + 1]], K) for j in range(2, 5)]
            for v in (-1, 1):       # Traufzone nur neben dem Giebel, dahinter geschlossen
                Z = [[w.p(m + v * x, z, r_ - e) for x in (r_, 2.05)] for r_, z in hp[:3]]; [B.f([Z[j][0], Z[j][1], Z[j + 1][1], Z[j + 1][0]], K) for j in (0, 1)]; B.f([*[q[1] for q in Z], w.p(m + v * 2.05, 42.15, 3.75 - e)], K)
            B.f([w.p(m - 2.1, 42., 3.75 - e), w.p(m + 2.1, 42., 3.75 - e), w.p(m + 2.1, 43.72, 3.75 - e), w.p(m - 2.1, 43.72, 3.75 - e)], K); nn = np.array(E(1.)[i]) - [cx, cy]; [B.leiste([A_[j], A_[j + 1]], .22, .14, K, (*nn, 1.)) for j in range(5)]
            nq = np.array(w.n); [B.leiste([tuple(np.array(A_[j]) + (np.array(C_[j]) - A_[j]) * t), tuple(np.array(A_[j + 1]) + (np.array(C_[j + 1]) - A_[j + 1]) * t)], .06, .06, K, (*nq, .5)) for t in (.16, .3, .43, .57, .7, .84) for j in range(2 if .28 < t < .72 else 0, 5)]
        B.prisma(E(2.25), 49.2, 49.55, H, H, H); B.prisma(E(1.95), 49.5, 50.4, H); sims(B, E(1.95), 50.35, GG, H, True)
        for i in range(4):
            w = Wd(B, E(1.75)[i], E(1.75)[(i + 1) % 4], H); m = w.L / 2; w.loch(boeg(m, 50.6, 1.7, 2.1), .45); w.bogen(m, 50.6, 1.7, 2.1, [(0, 0), (0, .08), (.16, .08), (.2, 0)]); G = rk(0, 50.3, w.L, 53.3); w.fertig(G); w.fl(G.difference(w.loecher[0]), -.45, H); p = E(2.05)[i]; dr(B, *p, [(50.4, .26), (50.9, .26), (51., .16), (51.2, .28), (51.5, .24), (51.8, .05)], H, 8); p = E(1.95)[i]; dr(B, *p, [(53.35, .3), (53.8, .2), (54.6, .1), (56., .03)], K, 8); kugel(B, *p, 55.95, .12, 'gold')
        dr(B, cx, cy, [(50.9, .72), (51.05, .62), (51.5, .46), (51.9, .40), (52.05, .2), (52.2, .06), (53.2, .05)], 'brz', 14); sims(B, E(1.75), 53.25, HG, H, True, .7); B.prisma(E(2.1), 53.25, 53.35, H, H, H)
        dreh_(cx, cy, [(53.3, 2.2), (53.6, 1.95), (54.3, 1.7), (55., 1.25), (55.5, .8), (56.1, .42), (57., .2), (60.6, .05)], K, 4, pi / 4); B.fahne(cx, cy, 60.4, 1.4)
    kuppelturm(B)
def okt(h, c): return [(-c, h), (c, h), (h, c), (h, -c), (c, -h), (-c, -h), (-h, -c), (-h, c)]
def kuppelturm(B):       # Maße: Kranz 54 m, Kuppelfuß der Laterne 70 m, Spitze 97 m (Höhenmodell); Uhr nur im Süden, sonst Rosenfenster
    h, c, zb, zk = 12.4, 9.1, 20.6, 54.2; P8 = okt(h, c); A = 4.9; vor = .45
    for i in range(8):
        a, b = P8[i], P8[(i + 1) % 8]; w = Wd(B, a, b); L = w.L; m = L / 2; breit = i % 2 == 0
        if breit:
            G = rk(0, zb, m - A, zk).union(rk(m + A, zb, L, zk))
            for s in (-1, 1):       # Laube: zwei Bögen mit Säulchen und Brüstung
                x = m + s * 7.05
                for e in (-.82, .82): P = boeg(x + e, 48.25, 1.36, 3.25, 'b'); w.loch(P, 1.1, H, 'dark'); w.bogen(x + e, 48.25, 1.36, 3.25, [(.0, 0), (.0, .09), (.2, .09), (.26, 0)])
                q = w.p(x, 0, -.3); saeul(B, q[0], q[1], 48.3, 50.75, .17); bal(B, [w.p(x - 1.5, 0, -.12)[:2], w.p(x + 1.5, 0, -.12)[:2]], 48.25, .95, H, .3, False, False); w.box(x - 1.75, x + 1.75, 47.95, 48.25, .16); [w.kons(x + e, 47.3, 47.95, .22, .16) for e in (-1.5, 1.5)]
                w.box(x - .45, x + .45, 53.05, 53.75, .1); w.setz('feld0', x, 53.1, .06, .5, kz=.5, ky=.4); w.ext(rk(x - .09, 45., x + .09, 46.2), .0, .02, 'dark'); [w.ext(rk(x + s * 1.75 - .28, 24. + .62 * k, x + s * 1.75 + (.34 if k % 2 else .1) * -s + (.28 if s < 0 else -.28) * 0, 24. + .62 * k + .6).intersection(rk(0, 0, L, 99)), 0, .07, H) for k in range(38)]
            mitte_turm(B, i, a, b, A, vor, zb, zk)
        else:
            G = rk(0, zb, L, zk); P = boeg(m, 48.25, 1.5, 3.3); w.loch(P, 1.1, H, 'dark'); w.bogen(m, 48.25, 1.5, 3.3, [(0, 0), (0, .1), (.22, .1), (.3, 0)]); bal(B, [w.p(m - .8, 0, -.12)[:2], w.p(m + .8, 0, -.12)[:2]], 48.25, .95, H, .3, False, False); w.box(m - 1.1, m + 1.1, 47.95, 48.25, .16)
            [w.ext(rk(x0, zb + .62 * k, x0 + s * (1.0 if k % 2 else .7), zb + .62 * k + .6), 0, .07, H) for x0, s in ((0, 1), (L, -1)) for k in range(54)]
        w.fertig(G)
    for k in range(4):
      P = [_dr2(p, k) for p in ((A - .3, h), (c, h), (h, c), (h, A - .3))][::-1]
      for z, pr in ((24., GG), (40.2, GG), (47.6, GG), (52.75, KG)): sims(B, P, z, pr, H)
      sims(B, P, 52.6, [(0, -.5), (.12, -.42), (.12, -.25), (.42, -.10), (.55, .08), (.55, .2), (0, .32)], H); [zahn(B, P[i], P[i + 1], 52.42, .7, .26, .2, .3) for i in range(3)]
      sims(B, P, zk - .15, [(0, -.2), (.2, -.05), (.32, .05), (.32, .25), (-.7, .25), (-.7, -.2)], H)
    B.f([(*p, zk - .2) for p in okt(h - .3, c - .15)], 'blei')
    for k in range(4):       # Ecken: Kielbogengiebelchen, Zinnenblock dahinter, runde Treppentürme mit Steinhaube
        w0 = pi / 4 + k * pi / 2; n = (math.cos(w0), math.sin(w0)); e = (h + c) / 2; M = (n[0] * e * math.sqrt(2) + n[0] * .3, n[1] * e * math.sqrt(2) + n[1] * .3)
        def bau_(w, m): [w.loch(boeg(m + q, 53.5, .42, v), .5, H, 'dark') for q, v in ((-.6, .95), (0, 1.35), (.6, .95))]; w.bogen(m, 53.45, 1.9, 1.85, [(0, 0), (0, .08), (.14, .08), (.2, 0)]); w.setz('maske', m, 55.4, .0, .7)
        frei3(B, M, n, [(1.95, 53.1), (1.95, 53.5), (1.55, 54.2), (1.1, 54.75), (.65, 55.35), (.3, 56.1), (0, 57.)], 52.7, D, 1.1, .16, .14, bau_); [kugel(B, M[0] + s * 2.15 * -n[1] - n[0] * .3, M[1] + s * 2.15 * n[0] - n[1] * .3, 54.4, .34) for s in (-1, 1)]
        B.system(0, 0, w0); r0 = e * math.sqrt(2); B.kasten(r0 - 1.55, -1.75, zk - .6, 1.0, 3.5, 3.4, H, 'blei'); B.kasten(r0 - 1.7, -1.9, zk + 2.6, 1.3, 3.8, .25, H, H, H); [B.kasten(r0 - 1.55, y - .32, zk + 2.8, 1.0, .64, .7, H) for y in (-1.43, 0, 1.43)]; B.system()
        tx, ty = [11.75 * (1 if q > 0 else -1) for q in n]; O = B.ecke(tx, ty, 1.95, 12)[::-1]
        for i in range(12):
            w = Wd(B, O[i], O[(i + 1) % 12]); m = w.L / 2
            if i % 2: [w.loch(boeg(m, z, .5, v), .45, H, 'dark') for z, v in ((29., 1.7), (38.1, 1.65))]; w.bogen(m, 38.1, .5, 1.65, [(0, 0), (0, .07), (.13, .07), (.17, 0)])
            w.fertig(rk(0, zb, w.L, 41.9)); (w.setz('kartusche', m, 40.72, .02, .62, kz=.72, ky=.6) if i % 4 == 0 else None)
        for z, pr in ((24., GG), (34., GG), (37.6, KG), (40.5, GG)): sims(B, O, z, pr, H, True)
        sims(B, O, 41.95, HG, H, True, .8); dr(B, tx, ty, [(41.9, 2.1), (42.4, 2.18), (43.2, 2.1), (44.1, 1.75), (44.8, 1.2), (45.3, .72), (45.9, .42), (46.35, .34), (46.45, .58), (46.6, .62), (46.75, .36), (46.95, .30), (47.15, .42), (47.4, .42), (47.65, .22), (47.8, .06)], H, 20); [kugel(B, tx + 2.12 * math.cos(q), ty + 2.12 * math.sin(q), 42.75, .24, H, False) for q in np.arange(8) * pi / 4]
        [B.leiste([(tx + r * math.cos(q), ty + r * math.sin(q), z) for z, r in ((42.4, 2.2), (43.2, 2.12), (44.1, 1.77), (44.8, 1.22), (45.3, .74))], .12, .06, H, (math.cos(q), math.sin(q), .6)) for q in np.arange(8) * pi / 4 + pi / 8]
    # ---- Kupferkuppel: vier geknickte Hauptflächen, schmale Eckstreifen zwischen Graten, senkrechte Stehfalze ----
    pr = [(zk - .3, 10.62), (55.6, 10.58), (57.2, 10.42), (58.8, 10.14), (60.4, 9.72), (62., 9.14), (63.5, 8.42), (65., 7.55), (66.3, 6.65), (67.5, 5.65), (68.6, 4.6), (69.4, 3.7)]
    C = lambda r: r - (.85 + 1.0 * (r - 4.3) / 6.85)
    for k in range(4):
        B.system(0, 0, k * pi / 2)          # Fläche zeigt nach +x
        for s in (-1, 1):
            g = lambda t: [(r + .16 * (1 - t), s * C(r) * t, z) for z, r in pr]
            for t0, t1 in ((0, .34), (.34, .67), (.67, 1.)): V = [B.T(p) for t in (t0, t1) for p in g(t)]; n_ = len(pr); B.net.grid([tuple(v) for v in V], [[j, j + 1, n_ + j + 1, n_ + j] for j in range(n_ - 1)], K, [(t * 9, z) for t in (t0, t1) for z, _ in pr], 0., True)
            for y in np.arange(1, 15) * .62:
                Q = [(r + .16 * (1 - y / C(r)), s * y, z) for z, r in pr if C(r) > y + .12]
                if len(Q) > 1: grat(B, Q, .055, .075)
            grat(B, [(r, s * C(r), z) for z, r in pr], .30, .22)
        grat(B, [(r + .16, 0, z) for z, r in pr], .10, .10); q = [(r, C(r), z) for z, r in pr]; q2 = [(C(r), r, z) for z, r in pr]; streifen(B, q, q2, K); [grat(B, [tuple(np.array(a) + (np.array(b) - a) * t) for a, b in zip(q, q2)], .05, .07) for t in (.33, .67)]
        for s in (-1, 1):       # Luken
            luke(B, 6.45, s * 2.3, 66.4, .62); luke(B, 10.35, s * 7.0, 56.8, .62) if k == 1 else B.f([(9.63, s * 5.9 - .5, 61.0), (9.63, s * 5.9 + .5, 61.0), (9.24, s * 5.9 + .5, 62.1), (9.24, s * 5.9 - .5, 62.1)], 'patd')
        B.system()
    laterne(B)
def grat(B, Q, b, t):           # Falz: Steg über einer Dachfläche, weich schattiert (Dach fällt in +x des örtlichen Systems)
    Q = np.array(Q, float); d = np.gradient(Q, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); r = Q * [1, 1, 0]; r /= np.linalg.norm(r, axis=1, keepdims=True); r = r - d * (r * d).sum(1, keepdims=True); r /= np.linalg.norm(r, axis=1, keepdims=True); s = np.cross(d, r); u, v = Q - s * b / 2 - r * .04, Q + s * b / 2 - r * .04; o = r * (t + .04); streifen(B, u, u + o, K, 99); streifen(B, u + o, v + o, K, 99); streifen(B, v + o, v, K, 99)
def luke(B, x, y, z, b):          # kleine Kupfergaube, Vorderseite nach +x
    P = [(x + .45, y - b / 2, z - .3), (x + .45, y + b / 2, z - .3), (x + .45, y + b / 2, z + .62), (x + .45, y, z + 1.05), (x + .45, y - b / 2, z + .62)]; B.f(P, K); B.f([(x + .48, y - b * .3, z + .1), (x + .48, y + b * .3, z + .1), (x + .48, y + b * .3, z + .6), (x + .48, y - b * .3, z + .6)], 'dark')
    for s in (-1, 1): B.f([(x + .45, y + s * b / 2, z), (x - 1.4, y + s * b / 2, z), (x - 1.4, y + s * b / 2, z + .62), (x + .45, y + s * b / 2, z + .62)], K); B.f([(x + .56, y + s * b * .66, z + .5), (x - 1.8, y + s * b * .66, z + .5), (x - 1.8, y, z + 1.14), (x + .56, y, z + 1.14)], K); B.f([(x + .56, y + s * b * .66, z + .5), (x + .56, y, z + 1.14), (x + .56, y, z + 1.02), (x + .56, y + s * b * .66, z + .38)], K)
def mitte_turm(B, i, a, b, A, vor, zb, zk):      # vorgezogenes Mittelfeld einer Turmseite mit dem durchbrochenen Riesenfenster und seinem Giebel
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / math.dist(a, b); n = np.array([-u[1], u[0]]); M = (a + b) / 2 + n * vor; sued = i == 0; zu = 53.4; R0 = 3.35
    def feld_(w, m):
        O = rk(m - R0, 40.55, m + R0, zu).union(kreis(m, zu, R0, 36)); w.loch(O, 1.25, H, 'dark'); w.zug([(m + R0, 40.55), *[(m + R0 * math.cos(t), zu + R0 * math.sin(t)) for t in np.linspace(0, pi, 25)], (m - R0, 40.55)], [(0, 0), (0, .12), (-.22, .20), (-.30, .10), (-.46, .10), (-.56, 0)])
        w.box(m - R0 - .7, m + R0 + .7, 40.2, 40.55, .24); T = O.buffer(.02)
        ar = [boeg(m + s * 2.38, 40.7, 1.55, 4.0) for s in (-1, 1)] + [boeg(m, 40.7, 2.35, 4.5)] + [boeg(m + s * 2.38, 45.75, 1.55, 1.75) for s in (-1, 1)] + [boeg(m, 45.95, 2.35, 1.6)] + [boeg(m + s * 2.38, 48.25, 1.5, 1.75) for s in (-1, 1)] + [boeg(m, 48.25, 2.25, 2.)]
        if sued: ar.append(kreis(m, zu, 2.95, 36))
        else: ar += [kreis(m, zu, 1.62, 28)] + [kreis(m + 2.46 * math.cos(q), zu + 2.46 * math.sin(q), .50, 12) for q in np.arange(12) * pi / 6 + pi / 12] + [kreis(m + 3.05 * math.cos(q), zu + 3.05 * math.sin(q), .14, 6) for q in np.arange(12) * pi / 6]
        w.ext(T.difference(so.unary_union(ar)), -.72, -.40, H)
        for x, z, v, k in ((m - 2.38, 40.7, 1.55, 4.), (m + 2.38, 40.7, 1.55, 4.), (m, 40.7, 2.35, 4.5), (m - 2.38, 48.25, 1.5, 1.75), (m + 2.38, 48.25, 1.5, 1.75), (m, 48.25, 2.25, 2.)): w.zug([(x + p, z + q) for p, q in bo(v, k, 'b')[1:]], [(-.02, -.40), (-.02, -.33), (-.12, -.33), (-.14, -.40)])
        for x, v in ((m - 2.38, 1.55), (m + 2.38, 1.55), (m, 2.35)):
            w.fl(rk(x - .05, 45.7, x + .05, 47.6), -.6, H); q0, q1 = w.p(x - v / 2 + .05, 0, -.52)[:2], w.p(x + v / 2 - .05, 0, -.52)[:2]; bal(B, [q0, q1], 48.2, .9, H, .26, False, False); [B.f([w.p(x - v / 2, z, -.62), w.p(x + v / 2, z, -.62), w.p(x + v / 2, z + .16, -.62), w.p(x - v / 2, z + .16, -.62)], H) for z in (43.1,)]; [dr(B, *w.p(x + v * t, 0, -.62)[:2], [(42.2, .05), (42.6, .09), (43.1, .05)], H, 6, deckel=False) for t in (-.36, -.18, 0, .18, .36)]; w.box(x - v / 2, x + v / 2, 42.05, 42.2, -.55, H, -.7)
        for s in (-1, 1):       # Säulchen vor den Pfosten, Pfeiler mit Giebelchen
            q = w.p(m + s * 1.39, 0, -.36); saeul(B, q[0], q[1], 40.6, 43.4, .16); x = m + s * (A - .5); w.box(x - .5, x + .5, zb, 52.3, .28, H, -.6); w.ext(P2([(x - .62, 45.4), (x + .62, 45.4), (x, 46.7)]), 0, .46, H); w.box(x - .58, x + .58, 45.1, 45.4, .44); w.box(x - .58, x + .58, 52.1, 52.6, .5); w.box(x - .68, x + .68, 52.6, 52.85, .66); w.box(x - .5, x + .5, 52.85, 57.0 if not sued else 57.9, .28, H, -.9)
        [w.box(m - 2.2 + .55 * k, m - 1.95 + .55 * k, 47.62, 47.9, -.2, H, -.4) for k in range(9)]; w.box(m - R0, m + R0, 47.9, 48.15, -.1, H, -.45)
        if i in (2, 6):       # Ost und West: das große Bogenfenster über den Dächern
            P = boeg(m, 21.5, 7.6, 13.6); w.loch(P, .75); w.glas(P, -.7, ' hi'); w.gitter(P, -.55, [m + x for x in np.arange(-3.3, 3.4, .55)], [24., 26.5, 29., 31.3], .08, R); w.ext(so.unary_union([rk(m + s * 1.45 - .13, 21.5, m + s * 1.45 + .13, 35.2) for s in (-1, 1)] + [rk(m - 4, 30.9, m + 4, 31.2), boeg(m, 29, 4.6, 5.6).difference(boeg(m, 29, 4.1, 5.35))]).intersection(P), -.5, -.2, H); w.bogen(m, 21.5, 7.6, 13.6, [(0, 0), (0, .14), (.28, .2), (.4, .1), (.75, .1), (.85, 0)]); w.setz('maske', m, 34.9, .08, 1.3)
        else: w.sims(24., GG)
        w.setz('laub', m, 38.6, .02, .9)
        if sued: w.box(m - 5.0, m + 5.0, 57.9, 58.2, .42, H, -.9); w.zahn(57.9, .4, w.L - .4, ab=.6, h0=.0); w.ext(P2([(m - 3.6, 58.55), (m + 3.6, 58.55), (m, 60.2)]), 0, .1, D)
        else:
            w.zug([(m + 1.55, 51.0), *[(m + 1.55 - .0, 51.3)], *kon((m + 1.4, 51.5), (m, 53.3), .16, 5), *kon((m, 53.3), (m - 1.4, 51.5), .16, 5)[1:], (m - 1.55, 51.0)], [(.0, -.4), (.0, -.12), (-.24, -.12), (-.24, -.4)]); q = w.p(m, 0, -.25); dr(B, q[0], q[1], [(53., .22), (53.2, .2), (53.3, .38), (53.5, .38), (53.6, .18), (53.8, .3), (54.1, .34), (54.4, .2), (54.6, .05)], H, 10); w.setz('maske', m, 57.2, .02, 1.1); w.setz('kartusche', m, 58.6, .0, .95); w.box(m - .95, m + .95, 60.35, 60.6, .22)
    Q = [(A + .15, 58.2), (0, 60.9)] if sued else [(A, 54.6), (4.35, 55.2), (3.95, 56.1), (3.5, 57.0), (2.95, 57.9), (2.4, 58.7), (1.95, 59.5), (1.75, 60.4), (1.95, 60.5), (1.95, 60.9), (1.45, 61.05), (1.35, 61.8), (.85, 62.3), (.35, 62.8), (0, 63.4)]
    w = frei3(B, M, n, Q, zb, D, 1.3 if not sued else 1.0, .2, .22 if not sued else .42, feld_); T = lambda s, d: tuple(M + u * s - n * d)
    if sued:         # Satteldach hinter dem Dreiecksgiebel, Flanken geschlossen
        for s in (-1, 1): f = [(*T(s * (A + .5), -.35), 58.2), (*T(0, -.35), 61.25), (*T(0, 5.4), 61.25), (*T(s * (A + .5), 3.), 58.2)]; B.f(f, K); B.f([(*T(s * A, .0), 53.), (*T(s * A, 3.4), 53.), (*T(s * A, 3.4), 58.3), (*T(s * A, .0), 58.3)], D)
        uhr(B, (*(M - n * .30), zu), n, 2.95, 'sued'); kugel(B, *T(0, .3), 61.1, .25)
    else:
        for s in (-1, 1):
            q = T(s * (A - .5), .3); obel(B, *q, 57., 6.2, .78); [kugel(B, *T(s * x, .5), z, .26) for x, z in ((3.55, 57.3), (2.2, 59.55))]; w.zug([(A + s * 1.6 + p, 61.2 + r) for p, r in schnecke(s * .35, 0, .42, 0 if s > 0 else pi, s * 1.1)], [(-.1, .0), (-.1, .24), (.1, .24), (.1, 0)]); f = [(*T(s * A, 0), 53.), (*T(s * A, 2.6), 53.), (*T(s * A, 2.6), 55.), (*T(s * A, 0), 55.)]; B.f(f, D)
        for s in (-1, 1): B.f([(*T(s * 4.4, .9), 55.), (*T(0, .9), 60.4), (*T(0, 4.6), 60.4), (*T(s * 4.4, 2.6), 55.)], K)      # Kupferanschluss an die Kuppel
        dr(B, *T(0, .65), [(63.1, .5), (63.35, .55), (63.5, .3), (63.75, .26), (64., .42), (64.3, .4), (64.6, .16), (64.7, .03)], H, 10)
def _dr2(p, k): c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[k]; return (p[0] * c - p[1] * s, p[0] * s + p[1] * c)
def laterne(B):          # steinerne Laterne: Sockel mit Eckpfeilern, Fenstergeschoss, runder Umgang, Säulenrund, Kupferhaube mit vier Fialen
    z = 69.2; P = okt(3.75, 2.9); B.prisma(P, z - .6, 71.35, H, 'blei'); sims(B, P, 69.9, GG, H, True); sims(B, P, 71.3, KG, H, True); O = okt(2.85, 2.15)
    for i in range(8):
        w = Wd(B, O[i], O[(i + 1) % 8], H); m = w.L / 2
        if i % 2 == 0:
            q = rk(m - .42, 71.75, m + .42, 72.45); w.loch(q, .5, H, 'dark'); w.box(m - .6, m + .6, 72.45, 72.62, .1)
            for x in (-1.3, 0, 1.3): P = rk(m + x - .45, 73.25, m + x + .45, 74.65); w.loch(P, .6, H, 'dark'); w.gitter(P.intersection(rk(0, 0, 9, 73.8)), -.2, [m + x + d for d in (-.3, -.15, 0, .15, .3)], [73.72], .03, 'iron', 0); w.box(m + x - .55, m + x + .55, 73.08, 73.25, .1)
            [w.kons(m + x, 74.2, 75.2, .26, .3) for x in (-1.95, -.65, .65, 1.95)]
        w.fertig(rk(0, 71.3, w.L, 75.4))
    dr(B, 0, 0, [(75.1, 2.75), (75.3, 3.05), (75.45, 3.05), (75.5, 3.2), (76.3, 3.2), (76.35, 3.3), (76.5, 3.3), (76.55, 1.5)], H, 40); dr(B, 0, 0, [(76.4, 1.85), (77.6, 1.85), (77.65, 2.05), (77.85, 2.05), (77.9, 1.0)], H, 32); dr(B, 0, 0, [(77.8, .75), (80.6, .75)], 'dh', 12); [dr(B, 0, 0, [(q, 1.5), (q + .05, 1.5)], 'iron', 24, deckel=False) for q in (78.2, 78.75)]
    for k in range(4):
        B.system(0, 0, k * pi / 2); w = Wd(B, (1.9, .6), (1.9, -.6), H); w.bogen(.6, 76.6, .6, .75, [(0, 0), (0, .12), (.16, .12), (.2, 0)]); w.fl(boeg(.6, 76.6, .6, .75), .03, 'dark')
        [saeul(B, 1.62 * math.cos(q), 1.62 * math.sin(q), 77.9, 80.35, .15) for q in (-.5, -.17 * 0 + .5)]
        B.system(0, 0, k * pi / 2 + pi / 4)      # Diagonale: Pfeiler, Strebe mit Volute, Fiale
        B.kasten(3.55, -.55, z - 1.4, 1.1, 1.1, 5.2, H); B.kasten(3.45, -.65, 72.95, 1.3, 1.3, .22, H, H, H); [B.f([(3.6, y, 71.6), (2.5, y, 71.6), (2.5, y, 74.2), (3.6, y, 72.95)], H) for y in (-.3, .3)]; B.f([(3.7, -.3, 72.9), (3.7, .3, 72.9), (2.5, .3, 74.2), (2.5, -.3, 74.2)], H); dr(B, 4.1, 0, [(73.15, .3), (73.3, .2), (73.45, .36), (73.75, .46), (74.1, .42), (74.4, .26), (74.55, .05)], H, 10)
        B.kasten(2.45, -.32, 71.3, .95, .64, 4.6, H); v = Wd(B, (3.5, .28), (1.9, .28), H); G = P2([(0, 75.7), (.35, 75.9), (.42, 76.6), (.2, 77.1), (.45, 77.5), (.8, 77.6), (1.6, 78.3), (1.6, 75.7)]); v.ext(G, -.56, 0, H, True); [v.zug([(.33 + p, 77.15 + q) for p, q in schnecke(0, 0, .30, 1.2, s_, 11)], [(-.05, 0), (-.05, .07), (.05, .07), (.05, 0)]) for s_ in (1,)]
        dr(B, 2.95, 0, [(77.4, .34), (77.55, .36), (77.6, .2), (77.8, .2), (77.95, .32), (78.1, .2), (78.25, .3), (78.6, .28), (78.95, .12), (79.15, .03)], H, 8); B.kasten(1.45, -.24, 76.5, .72, .48, 4., H); B.kasten(1.5, -.3, 79.75, 1.0, .6, .5, H)
        dr(B, 2.2, 0, [(81.25, .55), (81.6, .36), (82.4, .2), (84., .12), (85.6, .05)], K, 8); kugel(B, 2.2, 0, 85.5, .17, 'gold'); dr(B, 2.2, 0, [(84.7, .06), (84.75, .17), (84.82, .06)], 'gold', 6)
    B.system(); dr(B, 0, 0, [(80.3, 1.2), (80.35, 1.95), (80.6, 1.95), (80.65, 2.1), (80.9, 2.1), (81.1, 2.45), (81.25, 2.7), (81.35, 2.7)], H, 32); pr = [(81.3, 2.75), (81.45, 2.45), (81.8, 2.0), (82.5, 1.72), (83.2, 1.42), (83.9, 1.02), (84.6, .68), (85.4, .48), (88.2, .22)]; dr(B, 0, 0, pr, K, 32); [grat(B, [(r * math.cos(q), r * math.sin(q), z_) for z_, r in pr[1:8]], .05, .05) for q in np.arange(16) * pi / 8]
    dr(B, 0, 0, [(88., .24), (88.1, .62), (88.35, .66), (88.45, .3), (88.9, .24), (89.05, .5), (89.2, .22), (89.3, .5), (89.65, .72), (90.0, .72), (90.06, .8), (90.14, .8), (90.2, .68), (90.6, .5), (90.85, .2), (91., .05)], 'gold', 16); B.stab((0, 0, 90.9), (0, 0, 97.), .05, 'iron', 6)
def _luen(u, z, w, r):       # Halbkreisfenster mit Strahlensprossen
    q = fen(u, z, w, w / 2 + .02, 'b', 1, 1, r, 'hi'); q.append({'c': f'mul r:{r}', 'b': .1, 's': [{'z': False, 'p': [(u, z), (u + w / 2 * math.cos(a), z + w / 2 * math.sin(a))]} for a in np.linspace(0, pi, 7)[1:-1]] + [{'z': False, 'p': [(u + w * .24 * math.cos(a), z + w * .24 * math.sin(a)) for a in np.linspace(0, pi, 9)]}]}); return q
def _mass(u, z, w, h, r):        # großes Saalfenster: Mittelbogen, Seitenbahnen, Kranz aus Rundöffnungen
    s = z + h - w / 2; a = w * .3; S = []
    for k in (-1, 1): S += [{'z': False, 'p': [(u + k * a, z), (u + k * a, s)]}, {'z': False, 'p': [(u + k * a, s), (u + k * w / 2, s)]}, {'z': False, 'p': [(u + k * a, z + 1.5), (u + k * w / 2, z + 1.5)]}]
    S.append({'z': False, 'p': [(u + a * math.cos(t), s + a * math.sin(t)) for t in np.linspace(pi, 0, 13)]}); R = (a + w / 2) / 2; c = (w / 2 - a) * .46
    S += [{'z': True, 'p': [(u + R * math.cos(t) + c * math.cos(v), s + R * math.sin(t) + c * math.sin(v)) for v in np.linspace(0, 2 * pi, 11)[:-1]]} for t in np.linspace(.17, pi - .17, 9)]
    fein = [{'z': False, 'p': [(u + x, z), (u + x, s + math.sqrt(a * a - x * x))]} for x in (-a / 3, a / 3)] + [{'z': False, 'p': [(u - a, z + y), (u + a, z + y)]} for y in np.arange(1.1, s - z + .2, 1.1)]
    return [{'c': f'mul r:{r}', 's': S, 'b': .2}, {'c': 'mul r:gru', 's': fein, 'b': .07}]
