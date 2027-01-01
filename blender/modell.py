"""Baukasten für eigene 3D-Modelle (blender/modelle/<name>.py mit `def bau(B)`): echte Meter, Ursprung = Mitte des Gebäudes auf der Karte (meta cx, cy), x entlang der Gebäudeachse, y quer (wie im Luftbild tools: ref/geo), z über Gelände.
Wände bekommen eine Liste von Teilen (u von links, z absolut), gezeichnet wird mit der Fensterlogik aus bau.py (Laibung, Gewände, Sohlbank, Sprossen)."""
import importlib.util, math, json, os, sys
import numpy as np, shapely.geometry as sg, shapely.ops as so
import bau
from bau import Netz, flaeche, ribbon, felder, tri, valid, kiste, relief, klass
pi = math.pi
def lade(name, coll):
    d = json.load(open(os.path.join(bau.ROOT, 'blender/out', name + '.json'))); bau.AKT = name; bau.LW = 1.
    sp = importlib.util.spec_from_file_location('m_' + name, os.path.join(bau.ROOT, 'blender/modelle', name + '.py')); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    B = Bau(name, d); B.karte = not bau.FEIN; m.bau(B); B.karte and vorfeld(name, d, B.net); d['items'] = []; d['uhren'] = B.uhren; d['punkte'] = [np.array(p) for p in {tuple(np.round(np.array(p) / 1.5) * 1.5) for p in (B.licht or B.net.v)}]; d['h'] = max(p[2] for p in B.net.v); d['kirche'] = getattr(m, 'KIRCHE', 0); d['blick'] = getattr(m, 'BLICK', None); d['satt'] = getattr(m, 'SATT', None); d['neig'] = getattr(m, 'NEIG', None); d['rahmen'] = getattr(m, 'RAHMEN', None); B.net.build(coll); return d, B.net
def vorfeld(name, d, net):         # nur Karte: Bodenflächen und Linien der Zeichnung weiterverwenden (Rollfeld)
    if name != 'flughafen': return
    for i, it in enumerate(d['items']):
        if it['t'] == 'poly' and klass(it['c'])[0] in ('apron',): bau.poly3(net, it, i)
class Bau:
    def __init__(s, name, d):
        s.net = Netz(name); s.d = d; s.uhren = []; s.licht = None; s.k = 0; s.u0 = 0.; s.system()
    def system(s, ox=0., oy=0., w=0.):    # örtliches System: Ursprung (ox, oy) und Drehung w gegenüber der Gebäudeachse (ohne Werte: zurück)
        d = s.d; c, q = math.cos(d['phi']), math.sin(d['phi']); s.w = w; s.c, s.s = math.cos(d['phi'] + w), math.sin(d['phi'] + w); s.o = np.array([d['cx'] + ox * c - oy * q, d['cy'] + ox * q + oy * c, 0.])
    def T(s, p):
        x, y, z = p; return s.o + [x * s.c - y * s.s, x * s.s + y * s.c, z]
    def V(s, p): x, y, z = p; return np.array([x * s.c - y * s.s, x * s.s + y * s.c, z])
    # ---- Flächen ----
    def f(s, pts, mat, lit=0.):          # ebenes Vieleck im Raum, in Felder geteilt
        P = np.array([s.T(p) for p in pts], float); n = sum(np.cross(P[a] - P[0], P[a + 1] - P[0]) for a in range(1, len(P) - 1)); l = np.linalg.norm(n)
        if l < 1e-7: return
        n /= l; e1 = np.cross([0, 0, 1.], n); q = np.linalg.norm(e1); e1 = e1 / q if q > 1e-3 else np.array([1., 0, 0]); e2 = np.cross(n, e1); Q = np.stack([(P - P[0]) @ e1, (P - P[0]) @ e2], 1); G = valid(Q)
        if mat == 'wn': lo, hi = Q.min(0), Q.max(0); dd = np.maximum(hi - lo, 1e-6)
        s.net.zz = (s.net.zz * 7.31 + .618) % 1
        for V, T, _ in (tri(G) if mat == 'wn' else felder(G)):
            if (V[T[0][1]][0] - V[T[0][0]][0]) * (V[T[0][2]][1] - V[T[0][0]][1]) - (V[T[0][1]][1] - V[T[0][0]][1]) * (V[T[0][2]][0] - V[T[0][0]][0]) < 0: T = [t[::-1] for t in T]
            for t in T: s.net.face([P[0] + e1 * V[a][0] + e2 * V[a][1] for a in t], mat, [tuple((V[a] - lo) / dd) if mat == 'wn' else tuple(V[a]) for a in t], lit)
    def wand(s, a, b, z0, z1, mat, teile=(), form=None):      # von a nach b, Außenseite rechts in Laufrichtung (Umriss gegen den Uhrzeigersinn im Luftbild mit y nach unten: Westen → Süden → Osten → Norden)
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; H = z1 - z0; it = {'t': 'plane', 'o': s.T((*a, z1)), 'u': s.V((*u, 0)), 'v': np.array([0, 0, -1.]), '_wand': 1}
        P = form or [(0, 0), (L, 0), (L, H), (0, H)]; it['s'] = [{'c': mat, 's': [{'z': True, 'p': [(x, y) for x, y in P]}]}]
        def flach(t):
            if callable(t): yield from flach(t(L))
            elif isinstance(t, dict): yield t
            else:
                for x in t: yield from flach(x)
        def passend(q):       # Gesimse enden am Umriss (Giebel)
            if not (form and q.get('ges')): return [q]
            G = sg.Polygon(form).buffer(-.05); r = []
            for g in q['s']:
                c = G.intersection(sg.LineString([(x, z1 - z) for x, z in g['p']]))
                r += [{**q, 's': [{**g, 'p': [(x, z1 - y) for x, y in l.coords]}]} for l in (c.geoms if hasattr(c, 'geoms') else [c]) if l.geom_type == 'LineString' and l.length > .3]
            return r
        for q in (p for t in flach(teile) for p in passend(t)): it['s'].append({**q, 's': [{'z': g.get('z', True), 'p': [(x, z1 - z) for x, z in g['p']]} for g in q['s']]})
        n0, l0 = len(s.net.f), len(s.net.uv); flaeche(s.net, it)
        if s.u0:           # Muster läuft über aneinanderstoßende Wände weiter
            wn = s.net.mats.get('wn'); k = l0
            for i in range(n0, len(s.net.f)):
                m = len(s.net.f[i])
                if s.net.m[i] != wn: s.net.uv[k:k + m] = [(p[0] + s.u0, p[1]) for p in s.net.uv[k:k + m]]
                k += m
        return L
    def loch(s, a, b, z0, P, H, d, mat, innen=None):      # freistehende Mauer mit echten Öffnungen: Umriss P und Löcher H als [(u, z über z0)…], Dicke d nach innen
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; n = np.array([-u[1], u[0]]); G = sg.Polygon(P).buffer(0)
        for h in H: G = G.difference(sg.Polygon(h).buffer(0))
        Q = lambda x, z, e: (*(a + u * x - n * e), z0 + z); M = innen or mat
        for g in (G.geoms if hasattr(G, 'geoms') else [G]):
            for V, T, _ in felder(g):
                for t in T:
                    k = [V[i] for i in t]; cr = (k[1][0] - k[0][0]) * (k[2][1] - k[0][1]) - (k[1][1] - k[0][1]) * (k[2][0] - k[0][0]); k = k[::-1] if cr > 0 else k
                    s.net.face([s.T(Q(*p, 0)) for p in k], mat, [tuple(p) for p in k]); s.net.face([s.T(Q(*p, d)) for p in k[::-1]], M, [tuple(p) for p in k[::-1]])
            g = sg.polygon.orient(g, 1.)
            for R in [g.exterior, *g.interiors]:
                C = list(R.coords)
                for p, q in zip(C, C[1:]): s.f([Q(*q, 0), Q(*p, 0), Q(*p, d), Q(*q, d)], mat)
        return L
    def platte(s, a, u, w, G, mat, lit=0., n=None):      # ebene Fläche aus shapely-Vieleck (auch mit Löchern): Punkt a, Achsen u und w im örtlichen System
        a, u, w = (np.array(q, float) for q in (a, u, w)); um = -1 if n is not None and np.cross(u, w) @ np.array(n, float) < 0 else 1
        for V, T, _ in felder(G):
            for t in T:
                k = [V[i] for i in t]; cr = (k[1][0] - k[0][0]) * (k[2][1] - k[0][1]) - (k[1][1] - k[0][1]) * (k[2][0] - k[0][0]); k = k[::-1] if cr * um < 0 else k; s.net.face([s.T(a + u * p[0] + w * p[1]) for p in k], mat, [tuple(p) for p in k], lit)
    def schrift(s, m, n, h, text, mat='gold', lit=0., art='serif', auf_=.12, fett=True):      # Schrift: Mitte der Grundlinie m, Außenrichtung n, Höhe der Großbuchstaben h
        from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties
        P = TextPath((0, 0), text, size=100, prop=FontProperties(family='DejaVu Serif' if art == 'serif' else 'DejaVu Sans', weight='bold' if fett else 'normal')).to_polygons(); G = sg.Polygon()
        for p in P: G = G.symmetric_difference(sg.Polygon(p).buffer(0))
        k = h / 72.9; b = (G.bounds[0] + G.bounds[2]) / 2; import shapely.affinity as sa; G = sa.affine_transform(G.simplify(.4), [k, 0, 0, k, -b * k, 0]); n = np.array([n[0], n[1], 0.]); n /= np.linalg.norm(n); u = np.array([n[1], -n[0], 0.]) * 1.; 
        for g in (G.geoms if hasattr(G, 'geoms') else [G]):
            s.platte(np.array(m) + n * auf_, u, (0, 0, 1), g, mat, lit, n)
            for R in [g.exterior, *g.interiors]:
                C = [np.array(m) + u * p[0] + np.array([0, 0, p[1]]) for p in R.coords]
                for p, q in zip(C, C[1:]): s.f([tuple(p), tuple(q), tuple(q + n * auf_), tuple(p + n * auf_)], mat if not lit else 'dark')
    def giebel(s, a, b, z0, zt, zf, mat, teile=(), mitte=.5):  # Wand mit dreieckigem Giebel: Traufe zt, First zf
        L = math.dist(a, b); s.wand(a, b, z0, zf, mat, teile, [(0, zf - zt), (L * mitte, 0), (L, zf - zt), (L, zf - z0), (0, zf - z0)])
    def zug(s, pts, z0, z1, mat, teile=None, zu=True):         # Mauerzug; teile(i, L) → Teileliste
        n = len(pts)
        for i in range(n if zu else n - 1): a, b = pts[i], pts[(i + 1) % n]; L = math.dist(a, b); s.wand(a, b, z0, z1, mat, teile(i, L) if teile else ())
    def prisma(s, pts, z0, z1, mat, oben=None, unten=None):    # Körper über Grundriss (Reihenfolge egal)
        P = sg.Polygon(pts); P = sg.polygon.orient(P, 1.); q = list(P.exterior.coords)[:-1][::-1]
        for i in range(len(q)): a, b = q[i], q[(i + 1) % len(q)]; s.f([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], mat)
        s.f([(*p, z1) for p in q], oben or mat)
        if unten: s.f([(*p, z0) for p in q], unten)
    def kasten(s, x, y, z, w, d, h, mat, oben=None, unten=None): s.prisma([(x, y), (x + w, y), (x + w, y + d), (x, y + d)], z, z + h, mat, oben, unten)
    def leiste(s, pts, w, h, mat, n=None, zu=False):
        P = [s.T(p) for p in pts]; N = s.V(n) if n is not None else np.array([0, 0, 1.]); ribbon(s.net, P, N / np.linalg.norm(N), w, h, mat, zu)
    def stab(s, a, b, r, mat, n=8):                           # Rundstab zwischen zwei Punkten
        A, B_ = s.T(a), s.T(b); d = B_ - A; L = np.linalg.norm(d); d /= L; e = np.cross(d, [0, 0, 1.] if abs(d[2]) < .9 else [1., 0, 0]); e /= np.linalg.norm(e); g = np.cross(d, e); k = max(1, round(L / 5)) if bau.FEIN else 1
        V = [tuple(A + d * L * j / k + (e * math.cos(t) + g * math.sin(t)) * r) for j in range(k + 1) for t in np.linspace(0, 2 * pi, n + 1)]
        s.net.grid(V, [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in range(k) for i in range(n)], mat, [(i / n * 2 * pi * r, j * L / k) for j in range(k + 1) for i in range(n + 1)], 0, True)
    def dreh(s, x, y, prof, mat, n=0, dreh=None, lit=0.):      # Drehkörper; n = Eckenzahl (8 = Achteck mit Kanten), prof [(z, r)…]; r = Flächenmitte
        c = s.T((x, y, 0)); a0 = s.d['phi'] + s.w + (dreh if dreh is not None else (pi / n if n else 0))
        if not n: bau.dreh(s.net, {'cls': mat, 'c': [c[0], c[1]], 'prof': prof}); return
        f = 1 / math.cos(pi / n); R = lambda i, q: (c[0] + q[1] * f * math.cos(a0 + 2 * pi * i / n), c[1] + q[1] * f * math.sin(a0 + 2 * pi * i / n), q[0])
        for p, q in zip(prof, prof[1:]):
            k = max(1, round(math.dist(p, q) / bau.FEIN)) if bau.FEIN else 1
            for j in range(k):
                a, b = [np.array(p) + (np.array(q) - np.array(p)) * t / k for t in (j, j + 1)]
                for i in range(n):
                    F = [R(i, a), R(i + 1, a), R(i + 1, b), R(i, b)]; F = F[:3] if b[1] < 1e-3 else F
                    s.net.face(F, mat, [(0, 0)] * len(F), lit)
        if prof[-1][1] > .02: s.net.face([R(i, prof[-1]) for i in range(n)], mat)
    def ecke(s, x, y, r, n=8, dreh=None): a0 = dreh if dreh is not None else pi / n; f = 1 / math.cos(pi / n); return [(x + r * f * math.cos(a0 + 2 * pi * i / n), y + r * f * math.sin(a0 + 2 * pi * i / n)) for i in range(n)]      # im Uhrzeigersinn im Bild = Außenseite rechts … siehe wand()
    # ---- Dächer ----
    def sattel(s, x0, x1, y0, y1, zt, zf, mat, ue=.45, laengs=True, walm=(0, 0), trauf=True):   # First entlang x (laengs) oder y; ue = Überstand; walm = Länge der Abwalmung an beiden Enden
        X = lambda a, b, z: (a, b, z) if laengs else (b, a, z)
        a0, a1, b0, b1 = (x0, x1, y0, y1) if laengs else (y0, y1, x0, x1); m = (b0 + b1) / 2; st = (zf - zt) / (m - b0); zu = zt - ue * st; w0, w1 = walm; e0, e1 = a0 - (ue if w0 else .25), a1 + (ue if w1 else .25)
        A, Bq = X(a0 + w0 if w0 else e0, m, zf), X(a1 - w1 if w1 else e1, m, zf); P = [X(e0, b0 - ue, zu), X(e1, b0 - ue, zu), X(e1, b1 + ue, zu), X(e0, b1 + ue, zu)]
        s.f([P[0], P[1], Bq, A], mat); s.f([P[2], P[3], A, Bq], mat); s.leiste([A, Bq], .36, .12, mat)
        if w1: s.f([P[1], P[2], Bq], mat); s.leiste([P[1], Bq], .3, .1, mat, X(1, -.5, 1)); s.leiste([P[2], Bq], .3, .1, mat, X(1, .5, 1))
        if w0: s.f([P[3], P[0], A], mat); s.leiste([P[0], A], .3, .1, mat, X(-1, -.5, 1)); s.leiste([P[3], A], .3, .1, mat, X(-1, .5, 1))
        if trauf:
            for p, q, n in ((P[0], P[1], X(0, -1, 0)), (P[3], P[2], X(0, 1, 0))): s.leiste([tuple(np.array(p) - [0, 0, .08]), tuple(np.array(q) - [0, 0, .08])], .17, .16, 'kb' if mat in ('tl', 'pfa') else 'blei', n)
        return P
    def pyramide(s, pts, z, spitze, mat, ue=0.):
        c = np.mean(pts, 0); Q = [tuple(np.array(p) + (np.array(p) - c) / math.dist(p, c) * ue) for p in pts]
        for i in range(len(Q)): a, b = Q[i], Q[(i + 1) % len(Q)]; s.f([(*a, z), (*b, z), spitze], mat); s.leiste([(*a, z), spitze], .2, .08, mat, (*(np.array(a) - c), 1.))
    # ---- Einzelteile ----
    def balustrade(s, pts, z, h, mat, ab=.34, zu=True, fuss=True):
        q = list(pts) + ([pts[0]] if zu else [])
        for a, b in zip(q, q[1:]):
            L = math.dist(a, b); s.leiste([(*a, z + h - .1), (*b, z + h - .1)], .32, .14, mat); s.leiste([(*a, z), (*b, z)], .3, .12, mat); n = max(2, int(L / ab)); u = (np.array(b) - a) / L
            for i in range(n): p = np.array(a) + u * L * (i + .5) / n; s.dreh(p[0], p[1], [(z + .1, .05), (z + h * .35, .1), (z + h * .6, .055), (z + h - .1, .06)], mat, 6)
            s.kasten(a[0] - .2, a[1] - .2, z, .4, .4, h + .12, mat)
    def saeule(s, x, y, z0, z1, r, mat): h = z1 - z0; s.kasten(x - r * 1.35, y - r * 1.35, z0, r * 2.7, r * 2.7, r * .5, mat); s.dreh(x, y, [(z0 + r * .5, r * 1.25), (z0 + r * .8, r * 1.2), (z0 + r, r), (z0 + h * .5, r * .97), (z1 - r * 1.1, r * .86), (z1 - r * .8, r * 1.02), (z1 - r * .35, r * 1.25)], mat); s.kasten(x - r * 1.4, y - r * 1.4, z1 - r * .35, r * 2.8, r * 2.8, r * .35, mat)
    def strebe(s, x, y, n, b, stufen, mat, abd='st'):          # Strebepfeiler: Wandpunkt, Richtung n nach außen, Breite b, stufen [(z0, z1, Ausladung)…] von unten
        n = np.array(n, float); n /= np.linalg.norm(n); t = np.array([-n[1], n[0]])
        for i, (z0, z1, a) in enumerate(stufen):
            nx = stufen[i + 1][2] if i + 1 < len(stufen) else 0; P = lambda k, e: tuple(np.array([x, y]) + t * k * b / 2 + n * e); A, B_, C, D = P(-1, -.35), P(1, -.35), P(1, a), P(-1, a); s.f([(*B_, z0), (*A, z0), (*A, z1 + a * 1.1), (*B_, z1 + a * 1.1)], mat)      # Rückseite geschlossen: der Pfeiler darf über die Mauerecke stehen
            for p, q in ((D, C), (C, B_), (A, D)): s.f([(*p, z0), (*q, z0), (*q, z1), (*p, z1)], mat)
            zz = z1 + (a - nx) * 1.1; e = .07; Q = lambda k, q: tuple(np.array([x, y]) + t * k * (b / 2 + e) + n * q); s.f([(*Q(-1, a + e), z1), (*Q(1, a + e), z1), (*Q(1, nx), zz), (*Q(-1, nx), zz)], abd); nb = nx if nx else -.35; [s.f([(*Q(k, a + e), z1), (*Q(k, nx), zz), *([(*Q(k, nb), zz)] if nb != nx else []), (*Q(k, nb), z1)], mat) for k in (1, -1)]
    def uhr(s, p, n, r, blatt='clock', gold=True, ring='gold'):       # Zifferblatt mit Rand, 12 Marken, laufenden Zeigern
        n = np.array(n, float); n /= np.linalg.norm(n); w = np.array([0, 0, 1.]); w = w - n * n[2]; w /= np.linalg.norm(w); u = np.cross(n, w);       # u = nach rechts, von vorn gesehen (y zeigt im Bild nach unten)
        p = np.array(p, float); K = lambda a, q, h=0: tuple(p + n * h + (u * math.sin(a) + w * math.cos(a)) * q); k = 40
        s.net.face([s.T(K(2 * pi * i / k, r, .05)) for i in range(k)], blatt, None, 1.)
        for i in range(k): a, b = 2 * pi * i / k, 2 * pi * (i + 1) / k; s.net.face([s.T(q) for q in (K(a, r, .1), K(b, r, .1), K(b, r * 1.1, .1), K(a, r * 1.1, .1))], ring); s.net.face([s.T(q) for q in (K(a, r * 1.1, .1), K(b, r * 1.1, .1), K(b, r * 1.1, -.05), K(a, r * 1.1, -.05))], ring)
        m = 'gold' if gold and blatt != 'clock' else 'dark'
        for i in range(12): a = i * pi / 6; g = .72 if i % 3 else .64; e = .035 if i % 3 else .06; L = lambda q, o: tuple(p + n * .075 + (u * math.sin(a) + w * math.cos(a)) * q * r + (u * math.cos(a) - w * math.sin(a)) * o * r); s.net.face([s.T(q) for q in (L(g, -e), L(g, e), L(.93, e), L(.93, -e))], m)
        c = s.T(p + n * .13); s.uhren += [(q, c, s.V(u * r * l), s.V(w * r * l), int(m == 'gold')) for q, l in (('h', .55), ('m', .86))]
    def fahne(s, x, y, z, h, mat='gold', kreuz=False):
        s.stab((x, y, z), (x, y, z + h), .05, 'iron', 6); s.dreh(x, y, [(z, .02), (z + .12, .22), (z + .3, .28), (z + .48, .2), (z + .6, .03)], mat)
        if kreuz: s.kasten(x - .07, y - .05, z + h - .2, .14, .1, 1.5, mat); s.kasten(x - .5, y - .05, z + h + .55, 1., .1, .14, mat)
        else: s.kasten(x - .02, y - .55, z + h - .5, .04, .9, .34, mat)
    def gaube(s, p, n, b, h, t, mat, dach, teile=None, spitz=True):  # Dachgaube: Fußpunkt der Vorderseite, Richtung n nach außen
        n = np.array(n, float); u = np.array([-n[1], n[0]]); p = np.array(p, float); Q = lambda k, e, z: (*(p[:2] + u * k * b / 2 - n * e), p[2] + z); hf = h + b * .5 if spitz else h
        a, c = Q(1, 0, 0), Q(-1, 0, 0); s.wand(a[:2], c[:2], p[2], p[2] + hf, mat, teile or [fen(b / 2, p[2] + .25, b * .55, h - .4)], [(0, hf - h), (b / 2, 0), (b, hf - h), (b, hf), (0, hf)] if spitz else None)
        for k in (1, -1): s.f([Q(k, 0, 0), Q(k, t, 0), Q(k, t, h), Q(k, 0, h)], mat)
        if spitz:
            for k in (1, -1): s.f([Q(k * 1.15, -.12, h - .08), Q(k * 1.15, t, h - .08), Q(0, t, hf + .06), Q(0, -.12, hf + .06)], dach)
        else: s.f([Q(1.15, -.15, h + .05), Q(-1.15, -.15, h + .05), Q(-1.15, t, h + .35), Q(1.15, t, h + .35)], dach)
# ---- Teile für Wände: u = Mitte, z = Unterkante über Gelände ----
def _bo(w, h, art):        # Umriss, Ursprung unten Mitte
    if art == 'r': return [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)]
    if art == 'o': return [(w / 2 * math.cos(2 * pi * i / 20), h / 2 + h / 2 * math.sin(2 * pi * i / 20)) for i in range(20)]
    if art == 's': k = 7; zc = h - w * .5 * .42; R = (w * w / 4 + (h - zc) ** 2) / 2 / (h - zc); m = h - R; t = math.asin(min(1, w / 2 / R)); return [(-w / 2, 0), (w / 2, 0)] + [(R * math.sin(t - 2 * t * i / k), m + R * math.cos(t - 2 * t * i / k)) for i in range(k + 1)]
    if art == 'g': r = w * .95; zc = h - math.sqrt(r * r - (r - w / 2) ** 2); t = math.acos((r - w / 2) / r); k = 5; A = [(-r + w / 2 + r * math.cos(t * i / k), zc + r * math.sin(t * i / k)) for i in range(k + 1)]; return [(-w / 2, 0), (w / 2, 0)] + A + [(-x, z) for x, z in A[::-1][1:]]
    k = 9; return [(-w / 2, 0), (w / 2, 0)] + [(w / 2 * math.cos(pi * i / k), h - w / 2 + w / 2 * math.sin(pi * i / k)) for i in range(k + 1)]
_r = [7]
def _lit():
    _r[0] = (_r[0] * 16807) % 2147483647; q = _r[0] / 2147483647; return '' if q < .5 else ' off' if q < .66 else ' dim' if q < .84 else ' hi'
def fen(u, z, w, h, art='r', nx=2, nz=0, r='dark', lit=None, b=.08):  # Fenster: art r = Rechteck, b = Rundbogen, g = Spitzbogen, s = Stichbogen, o = rund; nx × nz Sprossenfelder; r = Rahmenmaterial
    o = _bo(w, h, art); nz = nz or max(1, round(h / .8)); X = [(-w / 2 + w * i / nx) for i in range(1, nx)]; zt = (lambda x: h if art in 'r' else max((c[1] for c in sg.Polygon(o).intersection(sg.LineString([(x, -1), (x, h + 1)])).coords), default=0) if not sg.Polygon(o).intersection(sg.LineString([(x, -1), (x, h + 1)])).is_empty else 0); z0 = (lambda x: 0 if art != 'o' else h - zt(x))
    q = [{'c': f'wn{_lit() if lit is None else " " + lit} r:{r}', 's': [{'p': [(u + x, z + y) for x, y in o]}]}]
    P = sg.Polygon(o); S = [{'z': False, 'p': [(u + x, z + z0(x)), (u + x, z + zt(x))]} for x in X]
    for i in range(1, nz):
        g = P.intersection(sg.LineString([(-w, h * i / nz), (w, h * i / nz)]))
        if g.geom_type == 'LineString' and not g.is_empty: S.append({'z': False, 'p': [(u + x, z + y) for x, y in g.coords]})
    if S: q.append({'c': f'mul r:{r}', 's': S, 'b': b})
    return q
def lam(u, z, w, h, art='b'):    # Schallöffnung mit Lamellen
    o = _bo(w, h, art); P = sg.Polygon(o); S = []; y = .35
    while y < h - .2:
        g = P.intersection(sg.LineString([(-w, y), (w, y)]))
        if g.geom_type == 'LineString' and not g.is_empty: S.append({'z': False, 'p': [(u + x, z + yy) for x, yy in g.coords]})
        y += .42
    return [{'c': 'lv', 's': [{'p': [(u + x, z + yy) for x, yy in o]}]}, {'c': 'mul r:holz', 's': S, 'b': .2}]
def tuer(u, z, w, h, art='b', mat='holz'): o = _bo(w, h, art); return [{'c': mat, 's': [{'p': [(u + x, z + y) for x, y in o]}]}, {'c': 'dt', 's': [{'z': False, 'p': [(u, z), (u, z + h * .75)]}]}]
def auf(u, z, w, h, mat, art='r'): return [{'c': mat, 's': [{'p': [(u + x, z + y) for x, y in _bo(w, h, art)]}]}]        # aufgesetzte Fläche (5 cm), z. B. Lisene, Feld
def ges(z, u0=0., u1=None):      # Gesims über die Wandlänge
    return lambda L: [{'c': 'dt', 'ges': 1, 's': [{'z': False, 'p': [(u0, z), (u1 if u1 is not None else L - u0, z)]}]}]
def lin(P, zu=False): return [{'c': 'dt', 's': [{'z': zu, 'p': P}]}]
def reihe(n, z, w, h, art='r', rand=1.2, **k):      # n Fenster gleichmäßig über die Wand
    return lambda L: [q for i in range(n) for q in fen(rand + (L - 2 * rand) * (i + .5) / n, z, w, h, art, **k)]
def mass(u, z, w, h, n=2, r='dh', lit=None, b=.13, art='g'):       # Maßwerkfenster: n Lanzetten mit Spitzbögen, darüber Kreis
    q = fen(u, z, w, h, art, 1, 1, r, lit); S = []; e = w / n; zk = h - w * (.95 if n > 1 else .5)
    for i in range(1, n): S.append({'z': False, 'p': [(u - w / 2 + e * i, z), (u - w / 2 + e * i, z + zk)]})
    for i in range(n):
        m = u - w / 2 + e * (i + .5); o = _bo(e, e, 'g')[2:]; S.append({'z': False, 'p': [(m + x, z + zk - e * .25 + y - (o[0][1])) for x, y in o]})
    if n > 1: c = z + zk + w * .42; k = w * .235; S.append({'z': True, 'p': [(u + k * math.cos(t), c + k * math.sin(t)) for t in np.linspace(0, 2 * pi, 15)[:-1]]}); S += [{'z': False, 'p': [(u, c), (u + k * math.cos(t), c + k * math.sin(t))]} for t in (pi / 2, pi * 7 / 6, pi * 11 / 6)]
    y = 1.1
    while y < zk: S.append({'z': False, 'p': [(u - w / 2, z + y), (u + w / 2, z + y)]}); y += 1.1
    q.append({'c': f'mul r:{r}', 's': S, 'b': b}); return q
def rose(u, z, w, n=8, r='dh', lit='hi'):       # Rosenfenster, Mitte bei z
    q = fen(u, z - w / 2, w, w, 'o', 1, 1, r, lit); S = [{'z': True, 'p': [(u + w * .17 * math.cos(t), z + w * .17 * math.sin(t)) for t in np.linspace(0, 2 * pi, 13)[:-1]]}]
    for i in range(n):
        a = 2 * pi * i / n; S.append({'z': False, 'p': [(u + w * .17 * math.cos(a), z + w * .17 * math.sin(a)), (u + w * .5 * math.cos(a), z + w * .5 * math.sin(a))]}); m = a + pi / n; k = w * .33; S.append({'z': True, 'p': [(u + k * math.cos(m) + w * .1 * math.cos(t), z + k * math.sin(m) + w * .1 * math.sin(t)) for t in np.linspace(0, 2 * pi, 10)[:-1]]})
    q.append({'c': f'mul r:{r}', 's': S, 'b': .1}); return q
def bogen(u, z, w, h, k=.3, art='b'):       # Bogenrahmen als erhabene Linie
    o = _bo(w + 2 * k, h + k, art); return lin([(u + x, z + y) for x, y in o[1:] + o[:1]])
def bogenfries(z, u0, u1, w=1.1): n = max(1, round((u1 - u0) / w)); w = (u1 - u0) / n; return [q for i in range(n) for q in lin([(u0 + w * (i + .5) + w / 2 * math.cos(t), z + w / 2 * math.sin(t)) for t in np.linspace(pi, 0, 6)])]
def oeff(u, z, w, h, art='g'): return [(u + x, z + y) for x, y in _bo(w, h, art)]     # Umriss einer Öffnung für loch()
def fugen(zs, L, lo):        # Quaderfugen zwischen den Öffnungen; lo = [(Mitte, Breite)…]
    t = []; g = [0.] + [v for u, w in sorted(lo) for v in (u - w / 2, u + w / 2)] + [L]
    return [q for z in zs for a, b in zip(g[::2], g[1::2]) if b - a > .3 for q in lin([(a, z), (b, z)])]
def fiale(B, x, y, z, b, h, mat): B.kasten(x - b / 2, y - b / 2, z, b, b, h * .45, mat); B.pyramide([(x - b / 2, y + b / 2), (x + b / 2, y + b / 2), (x + b / 2, y - b / 2), (x - b / 2, y - b / 2)], z + h * .45, (x, y, z + h), mat, .08)
def konsole(B, pts, z, spitze, mat):       # Kragstein unter einem auskragenden Türmchen (sonst sieht man von unten hinein)
    for i in range(len(pts)): B.f([(*pts[i], z), spitze, (*pts[(i + 1) % len(pts)], z)], mat)
def ortgang(B, a, m, b, w, h, mat, n): B.leiste([a, m, b], w, h, mat, n)
def pil(u, z0, z1, w, mat='st'):       # Pilaster mit Basis und Kapitell
    return auf(u, z0, w * 1.25, .5, mat) + auf(u, z0 + .5, w, z1 - z0 - 1.4, mat) + auf(u, z1 - .9, w * 1.12, .2, mat) + auf(u, z1 - .7, w * 1.35, .7, mat)
def feld(u, z, w, h, mat, rand='st', art='r'):      # gerahmtes Putzfeld
    return auf(u, z - .18, w + .36, h + .36, rand, art) + auf(u, z, w, h, mat, art)
def figur(B, x, y, z, h, mat='st'):    # Standfigur auf Sockel, vereinfacht
    B.kasten(x - h * .17, y - h * .17, z, h * .34, h * .34, h * .14, mat); B.dreh(x, y, [(z + h * .14, h * .15), (z + h * .3, h * .13), (z + h * .55, h * .115), (z + h * .7, h * .15), (z + h * .78, h * .12), (z + h * .82, h * .05), (z + h * .86, h * .07), (z + h * .93, h * .075), (z + h, .02)], mat, 7)
_pl = {}
def plastik(B, art, x, y, z, h, n, mat='st'):        # Bildhauerarbeit aus blender/plastik.py: art 'figur' | 'loewe', Höhe h, Blickrichtung n
    if not _pl: _pl.update(np.load(os.path.join(bau.ROOT, 'blender/modelle/plastik.npz')))
    k = 'l' if art == 'loewe' else '0' if B.karte else '1'; V, F = _pl['v' + k], _pl['f' + k]; n = np.array(n, float)[:2]; n /= np.linalg.norm(n); B.net.grid([tuple(B.T((x + (p[0] * n[0] - p[1] * n[1]) * h, y + (p[0] * n[1] + p[1] * n[0]) * h, z + p[2] * h))) for p in V], [tuple(int(i) for i in t) for t in F], mat, [(float(p[1] * h), float(p[2] * h)) for p in V], 0, True)
def relief_(u, z, w, h, mat='st', fig='st', saat=1):      # figürliches Friesfeld: gerahmtes Feld mit einer dichten Reihe flacher Gewandfiguren, gleicher Stein (wirkt nur über Licht und Schatten)
    rn = np.random.default_rng(int(abs(u) * 97 + z * 13) + saat); t = auf(u, z, w, h, 'st') + lin([(u - w / 2, z), (u + w / 2, z), (u + w / 2, z + h), (u - w / 2, z + h)], True); n = max(3, int(w / (h * .36))); e = w * .94 / n
    for i in range(n):
        c = u - w * .47 + e * (i + .5) + rn.uniform(-.1, .1) * e; k = h * rn.uniform(.6, .72); b = e * rn.uniform(.7, .95); s_ = rn.uniform(-.18, .18) * e; f = z + h * .06
        t += [{'c': 'st', 's': [{'p': [(c - b * .5, f), (c + b * .5, f), (c + b * .30 + s_, f + k * .55), (c + b * .36 + s_, f + k * .86), (c + s_, f + k), (c - b * .36 + s_, f + k * .86), (c - b * .28 + s_, f + k * .55)]}]}] + auf(c + s_ * 1.2, f + k * .98, h * .15, h * .19, 'st', 'o')
        if rn.random() < .55: q = rn.choice((-1, 1)); t += lin([(c + s_ + q * b * .3, f + k * .78), (c + q * e * .62, f + k * rn.uniform(.45, .7)), (c + q * e * .8, f + k * rn.uniform(.7, 1.05))])
    return t
def kuppel(B, x, y, z, r, hoehe, mat, rippen=24, n=0, unten=0.):
    P = [(z + unten, r)] + [(z + unten + hoehe * math.sin(t), r * math.cos(t)) for t in np.linspace(0, pi / 2 * .97, 14)][1:]; B.dreh(x, y, P, mat, n)
    for i in range(rippen): a = 2 * pi * i / rippen; Q = [(x + q * math.cos(a), y + q * math.sin(a), zz) for zz, q in P[:-1]]; [B.leiste([p, s_], .16, .09, mat, (math.cos(a) * .7, math.sin(a) * .7, .7)) for p, s_ in zip(Q, Q[1:])]
