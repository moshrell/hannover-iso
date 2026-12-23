# Altes Rathaus (15. Jh., Karmarschflügel Hase 1878–82), Südflügel „Dogenpalast“ (Andreae 1845): Grundriss und Höhen aus LoD2/Höhenmodell (LGLN), Gliederung nach Fotos (Wikimedia Commons)
from modell import *
from modell import _bo
BLICK = -2.35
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
D, H, S, G, K, R = 'bk', 'bkd', 'tl', 'hex:4b5440', 'sf', 'hex:59422f'          # Ziegel, Formziegel, Dachpfanne, grün glasierte Schichten, dunkle Klinkerschrägen
def _n(a, b): u = (np.array(b, float) - a) / math.dist(a, b); return u, np.array([-u[1], u[0]])      # Laufrichtung und Außenrichtung wie bei wand()
def lanz(u, z, w, h, art='s', lit=None, nz=3, c=None):        # schmale Fensterbahn ohne eigenes Gewände (sitzt in einer Gruppe)
    k = w / 2; o = {'s': [(-k, 0), (k, 0), (k, h - w * .3), (k * .55, h - w * .06), (0, h), (-k * .55, h - w * .06), (-k, h - w * .3)], 'n': [(-k, 0), (k, 0), (k, h - w * .75), (k * .55, h - w * .5), (k * .45, h - w * .25), (0, h), (-k * .45, h - w * .25), (-k * .55, h - w * .5), (-k, h - w * .75)]}[art]
    q = [{'c': c or f'wn{modell_lit() if lit is None else " " + lit} r:dark', 's': [{'p': [(u + x, z + y) for x, y in o]}]}]
    return q + ([{'c': 'mul r:dark', 's': [{'z': False, 'p': [(u - k, z + h * i / nz), (u + k, z + h * i / nz)]} for i in range(1, nz)], 'b': .05}] if nz > 1 else [])
def modell_lit():
    import modell; return modell._lit()
def stichring(u, z, w, h, k, mat, n=6):       # Stichbogenrahmen als ein Stück
    def o(w, h): zc = h - w * .2; R = (w * w / 4 + (h - zc) ** 2) / 2 / (h - zc); t = math.asin(min(1, w / 2 / R)); return [(R * math.sin(t - 2 * t * i / n), h - R + R * math.cos(t - 2 * t * i / n)) for i in range(n + 1)]
    A, I = o(w + 2 * k, h + k), o(w, h); return [{'c': mat, 's': [{'p': [(u + x, z + y) for x, y in [(w / 2 + k, 0)] + A + [(-w / 2 - k, 0), (-w / 2, 0)] + I[::-1] + [(w / 2, 0)]]}]}]
def stern(u, z, r):        # rundes Maßwerk: Ring mit sechszackigem Durchblick
    return [{'c': H, 's': [{'p': [(u + (r + .07) * math.cos(t), z + (r + .07) * math.sin(t)) for t in np.arange(10) * pi / 5]}]}, {'c': 'wn off r:dark', 's': [{'p': [(u + (r if i % 2 else r * .5) * math.sin(i * pi / 6), z + (r if i % 2 else r * .5) * math.cos(i * pi / 6)) for i in range(12)]}]}]
def gruppe(u, z, h, n=2, w=.5, stab=.16, rund=True, nz=4, lit=None):      # Fenstergruppe: n Bahnen, darüber runde Sterne, gemeinsamer Stichbogen aus Formziegeln
    W_ = n * w + (n - 1) * stab; e = w + stab; r = min(.24, w * .44); hl = h - (2 * r + .32 if rund else .22); t = stichring(u, z - .05, W_ + .16, h + .1, .13, H) + stichring(u, z - .05, W_ + .42, h + .23, .1, R) + auf(u, z - .22, W_ + .7, .17, H)
    for i in range(n):
        x = u + (i - (n - 1) / 2) * e; t += lanz(x, z, w, hl, 's', lit, nz)
        if rund: t += stern(x, z + hl + r + .13, r)
    return t
def raute(z, h, L, u0=0., mat=H):         # Rautenfries aus gekreuzten Formziegeln vor dunklem Grund
    n = max(2, round((L - 2 * u0) / .5)); e = (L - 2 * u0) / n; Z = lambda s: [(u0 + e * i, z + (.04 if (i + s) % 2 else h - .04)) for i in range(n + 1)]
    return auf(L / 2, z, L - 2 * u0 - .2, h, 'dark') + lin(Z(0)) + lin(Z(1)) + ges(z + h + .12, u0 + .04)(L) + ges(z - .12, u0 + .04)(L)
def terra(z, h, L, u0=.05, e=1.25):          # Terrakottafries: Band mit Wappenschilden und Rundfeldern zwischen Leisten
    n = max(1, int((L - 2 * u0) / e)); e = (L - 2 * u0) / n; t = auf(L / 2, z, L - 2 * u0, h, 'rk') + ges(z - .07, u0)(L) + ges(z + h + .05, u0)(L); r = h * .4; m = z + h / 2
    for i in range(n):
        x = u0 + e * (i + .5); t += [{'c': 'rz2', 's': [{'p': [(x + a * r, m + b * r) for a, b in (((-.8, .9), (-.8, -.2), (0, -1), (.8, -.2), (.8, .9)) if i % 2 else [(math.cos(q), math.sin(q)) for q in np.arange(8) * pi / 4])]}]}] + auf(x, m - r * .35, r * .7, r * .7, 'rk')
        t += [{'c': 'rz2', 's': [{'p': [(x + e / 2 + a, m + b) for a, b in ((-.2, 0), (0, -r * .75), (.2, 0), (0, r * .75))]}]}] if i < n - 1 else []
    return t
def blende(u, z, w, h, rauch=False):       # zwei schmale Spitzbogenblenden, darüber glasierte Felder
    t = []; hb = h * .56
    for s in (-1, 1): t += lanz(u + s * w * .24, z + .12, w * .34, hb, 'n', None, 1, 'lv' if not rauch else 'wn off r:dark') + [x for k in (-1, 1) for x in auf(u + s * w * .24 + k * w * .09, z + hb + .28, w * .12, h - hb - .52, G)]
    return t + auf(u, z + .06, .07, hb - .1, H)
def pfeiler(B, c, n, r, z0, z1, zs, fahne=True, spitz=True, frei=None):     # übereck gestellter Pfeiler mit grün glasierten Schichten, Wasserschlägen, Helm und Kreuzblume
    c = np.array(c, float); n = np.array(n, float); u = np.array([n[1], -n[0]]); P = lambda k: [tuple(c + u * k), tuple(c + n * k), tuple(c - u * k), tuple(c - n * k)]; Q = P(r); e = .36; m = max(1, round((z1 - z0) / e)); e = (z1 - z0) / m
    F = [(0, 1), (1, 2)]; frei = z0 if frei is None else frei
    for i in range(m):
        a = z0 + e * i; b = a + e; k = a + e * .6; W_ = F + ([(2, 3), (3, 0)] if b > frei - .2 else [])
        for i0, i1 in W_: B.f([(*Q[i0], a), (*Q[i1], a), (*Q[i1], k), (*Q[i0], k)], D); B.f([(*Q[i0], k), (*Q[i1], k), (*Q[i1], b), (*Q[i0], b)], G)
    if spitz: B.f([(*Q[0], z0), (*Q[1], z0), (*(c + n * .02), z0 - .6)], D); B.f([(*Q[1], z0), (*Q[2], z0), (*(c + n * .02), z0 - .6)], D)
    else: B.f([(*p, z0) for p in Q], D)
    for z in zs: B.prisma(P(r + .07), z - .06, z + .07, K, None, K)
    q = P(r + .1); B.prisma(q, z1 - .02, z1 + .09, K, None, K); [B.f([(*q[i], z1 + .09), (*q[(i + 1) % 4], z1 + .09), (*c, z1 + 1.)], K) for i in range(4)]
    B.dreh(*c, [(z1 + .82, .09), (z1 + .98, .05), (z1 + 1.06, .17), (z1 + 1.14, .06), (z1 + 1.24, .13), (z1 + 1.32, .05), (z1 + 1.42, .02)], H, 6)
    if fahne: B.stab((*c, z1 + 1.35), (*c, z1 + 2.15), .022, 'cu', 4); d = u * .3; B.f([(*(c + u * .02), z1 + 1.85), (*(c + d), z1 + 1.8), (*(c + d * 1.25), z1 + 1.93), (*(c + d), z1 + 2.06), (*(c + u * .02), z1 + 2.0)], 'cu')
def netz(B, a, b, z, h, d):           # durchbrochenes Dreieck zwischen zwei Pfeilern: Körper mit dunklem Grund, Rautengitter, Klinkerschräge
    u, n = _n(a, b); a, b = np.array(a, float), np.array(b, float); m = (a + b) / 2; L = math.dist(a, b); q = lambda p, t, zz: (*(p + n * t), zz)
    B.f([q(a, 0, z), q(b, 0, z), q(m, 0, z + h)], 'dark'); B.f([q(a, -d, z), q(b, -d, z), q(m, -d, z + h)], D)
    for p, r in ((a, m), (m, b)): zp, zr = (z, z + h) if p is a else (z + h, z); B.f([q(p, .1, zp), q(r, .1, zr), q(r, -d - .06, zr), q(p, -d - .06, zp)], K); B.f([q(p, .1, zp), q(r, .1, zr), q(r, .1, zr - .14), q(p, .1, zp - .14)], K); B.f([q(p, .1, zp - .14), q(r, .1, zr - .14), q(r, -.02, zr - .14), q(p, -.02, zp - .14)], K); B.f([q(p, -d - .06, zp), q(r, -d - .06, zr), q(r, -d, zr - .14), q(p, -d, zp - .14)], K)
    T = sg.Polygon([(0, 0), (L, 0), (L / 2, h - .1)])
    for i in range(-2, 5):
        for s in (-1, 1):
            g = sg.LineString([(L * i / 3, 0), (L * i / 3 + s * h * 1.2, h * 1.2)]).intersection(T)
            if g.geom_type == 'LineString' and g.length > .12: c = [q(a + u * x, 0, z + y) for x, y in g.coords]; B.leiste(c, .09, .05, D, (*n, 0))
def ziergiebel(B, a, b, zb, tops, stufen, inhalt, zp, d=.55, spitz=True, r=.27, netze=True):    # Staffelgiebel: je Feld ein geschlossener Körper, dazwischen Pfeiler; tops = Feldoberkanten, stufen = Gesimshöhen, zp = Fuß der Pfeiler
    u, n = _n(a, b); a = np.array(a, float); L = math.dist(a, b); m = len(tops); w = L / m; P = lambda i, t=0.: a + u * w * i + n * t
    for i, zt in enumerate(tops):
        p, q = P(i), P(i + 1); B.wand(p, q, zb, zt, D, [inhalt(i, w)] + [ges(z, .02) for z in stufen if z < zt - .3])
        B.f([(*P(i + 1, -d), zb), (*P(i, -d), zb), (*P(i, -d), zt), (*P(i + 1, -d), zt)], D); B.f([(*p, zt), (*q, zt), (*P(i + 1, -d), zt), (*P(i, -d), zt)], K)
        for j, k in ((i, tops[i - 1] if i else zb), (i + 1, tops[i + 1] if i + 1 < m else zb)):
            if zt > k: B.f([(*P(j), k - .02), (*P(j, -d), k - .02), (*P(j, -d), zt), (*P(j), zt)], D)
        if netze: netz(B, p, q, zt, w * .62, d)
        B.leiste([(*P(i, .0), zt - .03), (*P(i + 1, .0), zt - .03)], .14, .11, K, (*n, 0))
    for j in range(m + 1): h = max(tops[max(0, j - 1)], tops[min(m - 1, j)]); pfeiler(B, P(j, -.04), n, r + .05, zp, h + 1.25, [z for z in stufen if z < h - .3 and z > zp + .4] + [h], True, spitz, min(tops[j - 1], tops[j]) if 0 < j < m else None)
def schraege(B, a, b, z0, z1, ein, mat=K):         # schräge Klinkerbank zwischen Mauer und zurückgesetztem Giebel, seitlich und oben geschlossen
    u, n = _n(a, b); a, b = np.array(a, float), np.array(b, float); q = lambda p, t, z: (*(p + n * t), z); B.f([q(a, .1, z0), q(b, .1, z0), q(b, -ein, z1), q(a, -ein, z1)], mat); B.f([q(a, .1, z0 - .1), q(b, .1, z0 - .1), q(b, .1, z0), q(a, .1, z0)], mat); B.f([q(a, .1, z0 - .1), q(b, .1, z0 - .1), q(b, -.1, z0 - .1), q(a, -.1, z0 - .1)], mat)
    for p in (a, b): B.f([q(p, .1, z0 - .1), q(p, .1, z0), q(p, -ein, z1), q(p, -ein - .3, z1), q(p, -ein - .3, z0 - .1)], D)
def ritter(u, z, h):          # Terrakottafigur im Stichbogenfeld
    return stichring(u, z, h * .42, h, .06, H) + auf(u, z + .02, h * .3, h * .08, D) + [{'c': 'rk', 's': [{'p': [(u + x * h, z + y * h) for x, y in ((-.10, .1), (-.03, .1), (0, .42), (.03, .1), (.10, .1), (.09, .45), (.13, .52), (.14, .7), (.06, .78), (.06, .9), (0, .95), (-.06, .9), (-.06, .78), (-.14, .7), (-.13, .5), (-.09, .45))]}]}] + auf(u + h * .17, z + h * .12, .035, h * .78, 'rk')
def lukarne(B, c, n, z0, neig, ritterlich=True, gross=False, b=3.2):    # Zwerchhäuschen: drei Pfeiler, zwei Felder; z0 = Traufe, neig = Dachneigung (Höhe je Meter)
    n = np.array(n, float); u = np.array([n[1], -n[0]]); c = np.array(c, float); a, e = c - u * b / 2, c + u * b / 2
    if (_n(a, e)[1] @ n) < 0: a, e = e, a
    u = (e - a) / b; Z = lambda z: z0 + z; z1, z2 = Z(2.35), Z(4.25)
    B.wand(a - u * .1 + n * .14, e + u * .1 + n * .14, Z(-.85), Z(-.02), D, [raute(Z(-.68), .42, b + .2)]); q = [a - u * .1, e + u * .1]
    B.f([(*(q[0] + n * .14), Z(-.02)), (*(q[1] + n * .14), Z(-.02)), (*(q[1] - n * .3), Z(.42)), (*(q[0] - n * .3), Z(.42))], K); [B.f([(*(p + n * .14), Z(-.85)), (*(p + n * .14), Z(-.02)), (*(p - n * .3), Z(.42)), (*(p - n * .3), Z(-.85))], D) for p in q]; B.f([(*(q[0] + n * .14), Z(-.85)), (*(q[1] + n * .14), Z(-.85)), (*(q[1] - n * .3), Z(-.85)), (*(q[0] - n * .3), Z(-.85))], D)
    def inh(i, w):
        m = w / 2 + (.08 if i == 0 else -.08); fw = .86
        t = (fen(m, Z(.5), fw, 1.5, 's', 2, 2, 'dark') if gross else [x for s in (-1, 1) for x in lanz(m + s * .24, Z(.5), .36, 1.25, 'n', 'off', 2)] + auf(m, Z(.42), .1, 1.2, H))
        return t + [x for k in (-.33, -.11, .11, .33) for x in auf(m + k, Z(2.02 if gross else 1.86), .13, .22 if gross else .34, 'dh' if not gross else G)] + (ritter(m, z1 + .16, 1.55) if ritterlich else [])
    ga, ge = a - n * .12, e - n * .12; ziergiebel(B, ga, ge, Z(-.3), [z2, z2], [z1], inh, Z(.42), .5, True, .25)
    p0, p1 = ga - n * .3, ge - n * .3; t1 = (z1 - z0) / neig + 1.6; zm = z1 + .85; tm = (zm - z0) / neig + 1.6       # Körper bis ins Dach hinein, kleines Satteldach
    for p in (p0, p1): B.f([(*p, Z(-.6)), (*(p - n * t1), Z(-.6)), (*(p - n * t1), z1 - .2), (*p, z1 - .2)], D)
    m = (p0 + p1) / 2
    for p, s in ((p0, -1), (p1, 1)):
        o = p + u * s * .22; B.f([(*o, z1 - .34), (*m, zm), (*(m - n * tm), zm), (*(o - n * t1), z1 - .34)], S); B.f([(*o, z1 - .46), (*p, z1 - .46), (*(p - n * t1), z1 - .46), (*(o - n * t1), z1 - .46)], D); B.f([(*o, z1 - .34), (*(o - n * t1), z1 - .34), (*(o - n * t1), z1 - .46), (*o, z1 - .46)], S); B.f([(*o, z1 - .46), (*o, z1 - .34), (*m, zm), (*p, z1 - .46)], D)
def dach(B, *pts, mat=S, ab=.16, ohne=()):        # Dachfläche (Umlauf Traufe → First) mit Unterseite und Stirn; windschiefe Vierecke werden geteilt
    P = [np.array(t, float) for t in pts]; m = len(P); no = np.cross(P[1] - P[0], P[2] - P[0]); no /= np.linalg.norm(no); schief = m == 4 and abs((P[3] - P[0]) @ no) > .01
    for dz in (0, ab):
        for T in ([P[:3], [P[0], P[2], P[3]]] if schief else [P]): B.f([tuple(t - [0, 0, dz]) for t in T], mat)
    for i in range(m):
        if i not in ohne: p, q = P[i], P[(i + 1) % m]; B.f([tuple(p), tuple(q), tuple(q - [0, 0, ab]), tuple(p - [0, 0, ab])], mat)
def rinne(B, a, b): B.stab(a, b, .08, 'kbr', 6); [B.dreh(p[0], p[1], [(p[2] - .09, .0), (p[2] - .085, .1), (p[2] + .085, .1), (p[2] + .09, 0.)], 'kbr', 6) for p in (a, b)]
def spitzbogen(u, z, w, h, k, mat):         # Portalrahmen Spitzbogen
    o, i = _bo(w + 2 * k, h + k, 'g'), _bo(w, h, 'g'); return [{'c': mat, 's': [{'p': [(u + x, z + y) for x, y in o[1:] + o[:1] + i[:1] + i[1:][::-1]]}]}]
def arkade(B, a, b, u, w, h, t=.75, glas=True, kampf=None):       # Spitzbogenöffnung mit Tiefe, dahinter verglaste Ladenfront
    p, q = laibung(B, a, b, u, [(w, h, t * .45), (w - .24, h - .12, t)], D, 'g'); w2 = w - .24
    blatt(B, p, q, u, w2, h - .12, 'dark', [fen(w2 / 2 + .06, .35, w2 - .2, h * .52, 'r', 3, 1, 'dark', 'hi'), *lanz(w2 / 2 + .06, h * .52 + .5, w2 * .62, h * .3, 'n', 'hi', 1)] if glas else [fuellungen(w2 / 2 + .06 + s * w2 / 4, .1, w2 / 2 - .06, h * .55, 1, 3, 'holz') for s in (-1, 1)], 'g')
def bau(B):
    zt, zf = 10.7, 20.9; x0, x1, y0, y1 = -29., -16., -18.6, 17.; xm = (x0 + x1) / 2; st = (zf - zt) / (xm - x0)
    px = lambda x: 171.4 * math.log((38.8 + .005834 * (x - 28)) / 38.8) * (y1 - y0) / 36.47        # Lage der Achsen aus der Frontalaufnahme vom Markt (Fluchtung herausgerechnet)
    fr = lambda L: terra(4.95, .55, L)
    # ---- Marktflügel ----
    def markt(L):
        t = [ges(.35), fr(L), ges(10.28)]
        for x in (110, 186, 263, 343, 427, 510, 597, 705, 815, 908, 1005, 1105, 1208, 1311, 1415): t += gruppe(px(x), 6.15, 3.1, 3 if x == 705 else 2)
        for x in (137, 282, 440, 960, 1070, 1217, 1340, 1480): t += gruppe(px(x), 2.45, 2.05, 3, .46, .13, False, 3)
        for x in (1142, 1385, 905): t += stichring(px(x), .15, 1.2, 1.1, .1, R) + lanz(px(x) - .3, .2, .5, .85, 's', 'off', 1) + lanz(px(x) + .3, .2, .5, .85, 's', 'off', 1)
        return t
    A, C = (x0, y0), (x0, y1); L = y1 - y0; nis = [(px(135), 1.9, 1.75, 's'), (px(285), 1.9, 1.75, 's'), (px(440), 1.9, 1.75, 's'), (px(1012), 2.1, 1.8, 's'), (px(1275), 2.1, 1.8, 's'), (px(1490), 1.9, 1.75, 's')]; tor = [(px(600), 1.7, 4.1, 's'), (px(800), 1.7, 4.1, 's')]
    B.wand(A, C, 0, zt, D, [markt] + [stichring(u, 0, w, h, .14, R) for u, w, h, _ in nis + tor], umriss(L, zt, nis + tor))
    for u, w, h, _ in nis: p, q = laibung(B, A, C, u, [(w, h, .7)], D, 's'); blatt(B, p, q, u, w, h, D, [x for s in (-1, 1) for x in stichring(w / 2 + .06 + s * w * .25, .5, .6, .85, .05, H) + lanz(w / 2 + .06 + s * w * .25, .5, .54, .8, 's', 'off', 1)], 's')
    for u, w, h, _ in tor: p, q = laibung(B, A, C, u, [(w, h, .3), (w - .2, h - .1, .6)], D, 's'); blatt(B, p, q, u, w - .2, h - .1, 'dark', [fen(w / 2 - .04 + s * .38, .15, .68, 2.5, 'r', 1, 1, 'dark', 'hi') for s in (-1, 1)] + [fen(w / 2 - .04, 2.8, 1.4, .8, 'r', 3, 1, 'dark', 'hi')], 's'); B.stab((x0 + .52, y0 + u - .06, .9), (x0 + .52, y0 + u - .06, 1.9), .025, 'mil', 6)
    B.wand((x1, y1), (x1, y0), 0, zt, D, [ges(5.2), ges(10.28)] + [gruppe(u, z, h, 2, .5, .16, False) for u in np.arange(12.5, 24, 2.6) for z, h in ((2.2, 2.2), (6.2, 2.8))])
    for s, xe in ((-1, x0), (1, x1)): dach(B, (xe + s * .42, y1 - .62, zt - .42 * st), (xe + s * .42, y0 + .62, zt - .42 * st), (xm, y0 + .62, zf), (xm, y1 - .62, zf)); rinne(B, (xe + s * .46, y1 - .4, zt - .5 * st), (xe + s * .46, y0 + .4, zt - .5 * st))
    B.leiste([(xm, y0 + .62, zf - .04), (xm, y1 - .62, zf - .04)], .3, .13, S)
    for x in (317, 737, 1223): lukarne(B, (x0, y0 + px(x)), (-1, 0), zt, st)
    for x in (375, 1140): y = y0 + px(x); B.stab((x0 - .12, y, .2), (x0 - .12, y, zt - .75), .055, 'kbr', 6)
    # Staffelgiebel Süd und Nord: neun Felder, zehn Pfeiler
    T5 = [2.5 * k for k in (1, 2, 3, 4, 5, 4, 3, 2, 1)]; zg = 11.
    def giebel5(a, b, unten, form=None):
        u, n = _n(a, b); a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); B.wand(a, b, 0, zt, D, unten, form); schraege(B, a, b, zt, zg + .15, .32)
        ziergiebel(B, a - n * .3, b - n * .3, zt - .1, [zg + h for h in T5], [zg + 2.5 * k for k in (1, 2, 3, 4)], lambda i, w: [blende(w / 2, zg + 2.5 * k + .1, w - .42, 2.4) for k in range(round(T5[i] / 2.5))], zg + .2)
    fg = lambda n, L: [ges(.35), fr(L), raute(9.75, .5, L)] + [gruppe(L * (i + .5) / n, 6.1, 2.95) for i in range(n)]
    L = x1 - x0; laube = [(3.4, 1.7, 3., 's')]
    giebel5((x0, y1), (x1, y1), fg(5, L) + [gruppe(5.2 + 2.6, 2.45, 2.05, 3, .46, .13, False, 3), gruppe(10.9, 2.45, 2.05, 3, .46, .13, False, 3)] + [stichring(3.4, 0, 1.7, 3., .14, R)] + [stichring(8.6, .15, 1.2, 1.1, .1, R), lanz(8.3, .2, .5, .85, 's', 'off', 1), lanz(8.9, .2, .5, .85, 's', 'off', 1)], umriss(L, zt, laube))
    p, q = laibung(B, (x0, y1), (x1, y1), 3.4, [(1.7, 3., .25), (1.5, 2.9, .55)], D, 's'); blatt(B, p, q, 3.4, 1.5, 2.9, 'dark', [fuellungen(.81 + s * .38, .1, .7, 2.3, 1, 4, 'holz', .1) for s in (-1, 1)], 's')
    tn = [(L - 5.1, 2.3, 4.5, 'g'), (L - 2., 1.7, 3., 's'), (2.2, 1.7, 3., 's')]; giebel5((x1, y0), (x0, y0), fg(4, L) + [spitzbogen(L - 5.1, 0, 2.3, 4.5, .16, R)] + [stichring(u, 0, 1.7, 3., .14, R) for u in (L - 2., 2.2)] + [gruppe(4.9, 2.45, 2.05, 2, .5, .16, False, 3)], umriss(L, zt, tn)); arkade(B, (x1, y0), (x0, y0), L - 5.1, 2.3, 4.5)
    for u in (L - 2., 2.2): p, q = laibung(B, (x1, y0), (x0, y0), u, [(1.7, 3., .5)], D, 's'); blatt(B, p, q, u, 1.7, 3., 'dark', [fuellungen(.91 + s * .42, .1, .78, 2.4, 1, 3, 'holz', .1) for s in (-1, 1)], 's')
    # Gerichtslaube vor der Südwestecke: zwei tiefe Spitzbögen, Brüstung mit Terrakottafeldern
    a_, b_, c_ = -27.9, -23.8, y1 + 2.9; q = [(a_, y1 - .1), (a_, c_), (b_, c_), (b_, y1 - .1)]; zl = 6.15
    for i in range(3):
        a, b = q[i], q[i + 1]; u, n = _n(a, b); L = math.dist(a, b); w = L - 1.25 if i == 1 else L - 1.1; m = L / 2 + (0 if i == 1 else (.12 if i == 0 else -.12)); h = 3.9 if i == 1 else 3.75
        B.loch(a, b, 0, [(0, 0), (L, 0), (L, zl), (0, zl)], [oeff(m, 0, w, h, 'g')], .62, D); o1, o2 = _bo(w + .5, h + .25, 'g'), _bo(w + .02, h + .01, 'g'); B.platte((*(np.array(a) + u * m + n * .05), 0), (*u, 0), (0, 0, 1), sg.Polygon(o1).difference(sg.Polygon(o2)), H, n=(*n, 0))
        for o in (o1, o2): k = o[1:] + o[:1]; [B.f([(*(np.array(a) + u * (m + v[0]) + n * t), v[1]) for v, t in ((e, .05), (f, .05), (f, -.02), (e, -.02))], H) for e, f in zip(k, k[1:])]
        k = 4 if i == 1 else 3; e = (L - .5) / k; aa, bb = np.array(a) + n * .03, np.array(b) + n * .03
        B.wand(aa, bb, 4.35, zl, D, [ges(4.5), auf(L / 2, 5.78, L - .06, .24, 'rk')] + [x for j in range(k) for x in auf(.25 + e * (j + .5), 4.72, e * .72, .92, H) + auf(.25 + e * (j + .5), 4.78, e * .56, .8, 'dark') + [y for s in (-1, 1) for y in auf(.25 + e * (j + .5) + s * e * .13, 4.82, e * .14, .72, 'rk')] + [y for z in (4.95, 5.17, 5.39) for y in auf(.25 + e * (j + .5), z, e * .42, .09, 'rk')]]); B.f([(*aa, 4.35), (*bb, 4.35), (*b, 4.35), (*a, 4.35)], D)
    B.kasten(a_ - .14, y1 - .1, zl - .02, b_ - a_ + .28, 3.14, .14, 'blei', 'blei', 'blei'); B.kasten(a_ + .3, y1 - .1, 4.25, b_ - a_ - .6, 2.7, .1, 'pl', None, 'pl'); [B.kasten(x - .36, c_ - .66, 0, .72, .72, .42, 'st') for x in (a_ + .3, b_ - .3)]
    # Glasdach am Markteingang
    def glasdach(P, n, z, t, stuetzen=3):          # P = Wandpunkte links/rechts, n nach außen
        a, b = (np.array(p, float) for p in P); n = np.array(n, float); u = (b - a) / math.dist(a, b); L = math.dist(a, b); q = lambda s, v, zz: (*(a + u * s + n * v), zz)
        B.f([q(0, .05, z + .12), q(L, .05, z + .12), q(L, t, z + .3), q(0, t, z + .3)], 'glh'); B.f([q(0, .05, z + .09), q(L, .05, z + .09), q(L, t, z + .27), q(0, t, z + .27)], 'glh'); k = round(L / 1.25)
        for i in range(k + 1): B.leiste([q(L * i / k, .0, z + .02), q(L * i / k, t, z + .2)], .07, .14, 'zugd')
        for v, dz in ((.12, 0), (t - .1, .17), (t * .55, .09)): B.stab(q(-.05, v, z + dz), q(L + .05, v, z + dz), .07, 'zugd', 6)
        for i in range(stuetzen): s = .3 + (L - .6) * i / (stuetzen - 1); B.stab(q(s, t - .35, 0), q(s, t - .35, z + .15), .09, 'zugd', 10); B.kasten(*(a + u * s + n * (t - .35) - .16), 0, .32, .32, .05, 'zugd')
    glasdach([(x0, y0 + px(443)), (x0, y0 + px(860))], (-1, 0), 4.65, 3.6)
    # ---- Flügel an der Schmiedestraße ----
    ya, yb, xe = -18.3, -6.1, 10.; ym = (ya + yb) / 2; zn = 19.1; sn = (zn - zt) / (ym - ya); L = xe - x1; U = lambda x: xe - x        # u läuft von Ost nach West
    arc = [(2.0 + 2.55 * i, 1.9, 3.7, 'g') for i in range(4)] + [(14.6, 2.1, 4.1, 'g'), (20.2, 1.9, 3.7, 'g')]
    def nord(L): return [ges(.35), fr(L), ges(10.28)] + [gruppe(1.1 + (L - 2.2) * (i + .5) / 11, 6.15, 3.1) for i in range(11)] + [gruppe(u, 2.3, 2.2, 2, .5, .16, False, 3) for u in (12.1, 17.4, 23.4)] + [spitzbogen(u, 0, w, h, .15, R) for u, w, h, _ in arc]
    a, b = (xe, ya), (x1, ya); B.wand(a, b, 0, zt, D, [nord], umriss(L, zt, arc)); [arkade(B, a, b, u, w, h, glas=i != 5) for i, (u, w, h, _) in enumerate(arc)]
    B.wand((x1, yb), (12., yb), 0, zt, D, [ges(5.2), ges(10.28)] + [gruppe(u, 6.2, 2.8, 2, .5, .16, False) for u in np.arange(2, 19, 2.6)])
    for y, s in ((ya, -1), (yb, 1)): dach(B, (xm + 1.5, y + s * .42, zt - .42 * sn), (9.35 if s < 0 else 11.7, y + s * .42, zt - .42 * sn), (10.9, ym, zn), (xm + 1., ym, zn)); rinne(B, (x1 + .55 if s > 0 else x1 + .1, y + s * .46, zt - .5 * sn), (9.3 if s < 0 else 11.6, y + s * .46, zt - .5 * sn))
    B.leiste([(xm + 1, ym, zn - .04), (10.8, ym, zn - .04)], .3, .13, S)
    for x in (-11.6, -3.4, 5.4): lukarne(B, (x, ya), (0, -1), zt, sn)
    glasdach([(-4.6, ya), (-13.2, ya)], (0, -1), 4.65, 3.4)
    for x, y in ((-14., -9.2), (-10.6, -9.2), (0., -9.2), (3.2, -9.2)):       # Dachfenster zum Hof
        z = lambda v: zt + (yb - v) * sn + .1; F = [(x, y, z(y)), (x + 2.2, y, z(y)), (x + 2.2, y - 1.5, z(y - 1.5)), (x, y - 1.5, z(y - 1.5))]; B.f(F, 'glh'); [B.leiste([F[i], F[(i + 1) % 4]], .14, .08, 'zugd', (0, sn, 1)) for i in range(4)]; [B.f([F[i], F[(i + 1) % 4], tuple(np.array(F[(i + 1) % 4]) - [0, 0, .2]), tuple(np.array(F[i]) - [0, 0, .2])], 'zugd') for i in range(4)]
    # ---- Hase-Flügel an der Karmarschstraße: drei Geschosse, Mittelgiebel ----
    A, C, E, F = (9.4, -18.5), (19.5, -18.6), (25.8, 18.2), (16.2, 17.9); ze, zh = 15., 22.1; uo, no = _n(E, C); M0, M1 = tuple(np.array(C) - no * 4.9), tuple(np.array(E) - no * 4.9 + uo * 1.75); L = math.dist(E, C); fx = lambda x: (x - 57) * L / 565
    # Achsen aus der Frontalaufnahme (von links = Süd)
    bg = [(fx(x), 2.05, 4.35, 'g') for x in (93, 138, 182, 224, 295, 338, 380, 451, 493, 537, 579)]; g0, g1 = fx(258), fx(417)
    def ost(L):
        t = [ges(.35), fr(L), [ges(z)(L) for z in (4.8,)], raute(9.3, .42, L)]
        for x in (98, 138, 180, 221, 453, 495, 537, 578): t += gruppe(fx(x), 5.95, 2.75, 3, .5, .14, False, 3) + gruppe(fx(x), 10.05, 3.1, 3, .5, .14)
        for x in (295, 338, 380): t += gruppe(fx(x), 5.95, 2.75, 3, .5, .14, False, 3)
        for p, q in ((.05, g0 - .35), (g1 + .35, L - .05)): n = round((q - p) / .62); e = (q - p) / n; t += auf((p + q) / 2, 13.55, q - p, .62, H) + [x for i in range(n) for x in auf(p + e * (i + .5), 13.74, .34, .1, 'dark') + auf(p + e * (i + .5), 13.62, .1, .34, 'dark')] + ges(14.45, p, q)(L)
        return t + [x for u, w, h, _ in bg for x in spitzbogen(u, 0, w, h, .16, R) + spitzbogen(u, 0, w + .5, h + .25, .1, H)]
    B.wand(E, C, 0, ze, D, [ost], umriss(L, ze, bg, [(0, ze), (g0 + .1, ze), (g0 + .1, 9.9), (g1 - .1, 9.9), (g1 - .1, ze), (L, ze)])); [arkade(B, E, C, u, w, h) for u, w, h, _ in bg]
    P = lambda s, t, z: (*(np.array(E) + uo * s + no * t), z); sE = (zh - ze) / 4.9
    for x in (0, 1):
        p, q = (E, C) if x else (F, A); k = no if x else -np.array(no); k = k / np.linalg.norm(k); f = lambda v, z: (*(np.array(v) + k * .42), z); w_ = np.array(p, float) + (np.array(q) - p) * .024; w2 = np.array(q, float) + (np.array(p, float) - q) * .024
        TR, FI = (np.array(f(w_, ze - .42 * sE)), np.array(f(w2, ze - .42 * sE))), (np.array([*M1, zh]), np.array([*M0, zh])); pt = lambda i, v: tuple((TR[0] + (TR[1] - TR[0]) * i) * (1 - v) + (FI[0] + (FI[1] - FI[0]) * i) * v)
        dach(B, *([pt(0, 0), pt(g0 / L, 0), pt(g0 / L, .16), pt(g1 / L, .16), pt(g1 / L, 0), pt(1, 0), pt(1, 1), pt(0, 1)] if x else [pt(0, 0), pt(1, 0), pt(1, 1), pt(0, 1)]))      # am Mittelgiebel bleibt die Traufe frei
        g = lambda v: (*(np.array(v) + k * .46), ze - .5 * sE)
        if x: rinne(B, g(w_), g(np.array(E) + uo * (g0 - .4))); rinne(B, g(np.array(E) + uo * (g1 + .4)), g(w2))
        else: rinne(B, g(np.array(F) + (np.array(A) - F) * .28), g(w2))
    um = _n(M1, M0)[0]; B.leiste([(*(np.array(M1) + um * .1), zh - .04), (*(np.array(M0) - um * .55), zh - .04)], .3, .13, S)
    B.wand(A, F, 0, ze, D, [ges(5.2), ges(14.45)] + [gruppe(u, z, 2.7, 2, .6, .16, False) for u in np.arange(13.4, 25.5, 2.9) for z in (11.4,)])
    for x in (120, 204, 474, 553): lukarne(B, P(fx(x), 0, 0)[:2], no, ze, sE, True, True)
    T4 = [7.2, 9.55, 11.9, 14.25, 11.9, 9.55, 7.2]; z9 = 10.; stu = [z9 + h for h in (4.3, 7.2, 9.55, 11.9)]
    # Mittelgiebel, 25 cm vor der Front
    def mitte(i, w):
        t = [raute(14.02 - .5, .3, w, .22)] if 0 < i < 6 else []; hoch = T4[i]
        if 0 < i < 6: t += fen(w / 2, 10.15, 1.0, 3.05, 's', 2, 3, 'dark') + fen(w / 2, 14.55, 1.0, 2.2, 's', 2, 2, 'dark')
        else: t += ritter(w / 2, 11.9, 2.) + blende(w / 2, 10.05, w - .4, 1.7) + ritter(w / 2, 14.5, 1.9)
        return t + [blende(w / 2, z9 + h + .08, w - .42, 2.25) for h in (7.2, 9.55, 11.9) if h < hoch - 1]
    a, b = np.array(E) + uo * g0 + no * .25, np.array(E) + uo * g1 + no * .25; schraege(B, a, b, 9.95, 10.03, .1); ziergiebel(B, a, b, 9.7, [z9 + h for h in T4], stu, mitte, z9 + .25, .75, True, .26, False)
    B.f([(*(np.array(a) - no * .4), 9.72), (*(np.array(b) - no * .4), 9.72), (*b, 9.72), (*a, 9.72)], D); mi = (g0 + g1) / 2; hw = (g1 - g0) / 2       # Zwerchdach dahinter
    for s in (-1, 1):
        ra = P(mi + s * hw, -.3, ze - .4); rb = P(mi + s * hw, -4.9, ze - .4); f0, f1 = P(mi, -.3, zh - .02), P(mi, -5.2, zh - .02); dach(B, ra, rb, f1, f0); B.f([P(mi + s * (hw - .05), -.3, 13.), P(mi + s * (hw - .05), -5., 13.), P(mi + s * (hw - .05), -5., ze - .3), P(mi + s * (hw - .05), -.3, ze - .3)], D)
    pl = P(mi - 6.2, 0, 0)[:2]; pr = P(mi + 6.2, 0, 0)[:2]; glasdach([pr, pl], no, 4.65, 3.6, 4)
    # Seitengiebel des Hase-Flügels: ab dem zweiten Obergeschoss gestaffelt
    def ende(a, b, n1):
        u, n = _n(a, b); a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); tb = [(L * .3, 2.6, 4.3, 'g'), (L * .74, 2.1, 4.1, 'g')]
        B.wand(a, b, 0, z9 - .2, D, [ges(.35), fr(L), raute(9.2, .42, L)] + [gruppe(L * (i + .5) / 3, 5.95, 2.75, 3, .5, .14, False, 3) for i in range(3)] + [spitzbogen(v, 0, w, h, .16, R) for v, w, h, _ in tb], umriss(L, z9 - .2, tb)); [arkade(B, a, b, v, w, h) for v, w, h, _ in tb]; schraege(B, a, b, z9 - .2, z9 + .1, .22)
        def inh(i, w):
            t = []; k = 0
            for z, h in ((z9 + .1, 2.3), (z9 + 2.4, 2.4), (z9 + 4.85, 2.3), (z9 + 7.25, 2.25), (z9 + 9.6, 2.25), (z9 + 11.95, 2.25)):
                if z + 2. > z9 + T4[i]: break
                t += (fen(w / 2, z + .1, .74, 2.05, 's', 1, 2, 'dark') if k in (0, 2) and i in (1, 3, 5) else blende(w / 2, z, w - .42, h)); k += 1
            return t
        ziergiebel(B, a - n * .2, b - n * .2, z9 - .4, [z9 + h for h in T4], [z9 + 2.4, z9 + 4.8] + stu[1:], inh, z9 + .3, .6, True, .27, True)
    ende(C, A, 1); ende(F, E, 0)
    # ---- Südflügel an der Köbelinger Straße („Dogenpalast“): unten Sandstein mit Rundbögen, oben Ziegel ----
    a, b, c, d = -12.1, 16.2, 8.5, 17.9; zs = 22.4
    def rb(u, z, w, h, k, mat): return ring(u, z, w, h, k, mat)
    def dog(i, L):
        if i == 2: return [ges(18.4), ges(21.9)] + [q for u in np.arange(16.6, L - 1, 2.6) for q in fen(u, 12.4, 1.5, 4.2, 'b', 2, 4, 'dark')]       # Hofseite
        n = 7 if i == 0 else 2; e = (L - 1.2) / n; t = [[{'c': 'dh', 's': [{'p': [(x, 11. - y) for x, y in umriss(L, 11., tb if i == 0 else ())]}]}], ges(.6), ges(6.7), ges(7.2), ges(10.5), ges(11.), ges(18.4), ges(20.95), ges(22.1)]
        if i == 1: return [ges(18.4), ges(22.1), ges(20.95)]
        for j in range(n):
            u = .6 + e * (j + .5); tor = i == 0 and j in (0, 3)
            if not tor: t += rb(u, 1.5, 1.7, 4.4, .3, 'dh') + fen(u, 1.5, 1.7, 4.4, 'b', 2, 4, 'dark')
            else: t += rb(u, 0, 2.2, 5.6, .32, 'dh')
            for k in (-1.05, 0, 1.05): t += rb(u + k, 7.65, .74, 2.3, .13, 'st') + [{'c': 'wn' + modell_lit() + ' r:dark', 's': [{'p': [(u + k + x, 7.65 + y) for x, y in _bo(.74, 2.3, 'b')[::1]]}]}]
            t += rb(u, 12.3, 1.8, 4.9, .26, H) + fen(u, 12.3, 1.8, 4.9, 'b', 3, 5, 'dark') + rb(u, 19., .8, 1.5, .16, H) + fen(u, 19., .8, 1.5, 'b', 1, 2, 'dark')
        m = round(L / .72); g = (L - .3) / m; return t + [x for k in range(m) for x in auf(.15 + g * (k + .5), 21.25, .42, .62, 'dark', 's')]
    q = [(a, d), (b, d), (b, c), (a, c)]; LD = b - a; e = (LD - 1.2) / 7; tb = [(.6 + e * (j + .5), 2.2, 5.6, 'b') for j in (0, 3)]
    for i in range(4): p, r = q[i], q[(i + 1) % 4]; l = math.dist(p, r); B.wand(p, r, 0, zs, D, dog(i, l), umriss(l, zs, tb) if i == 0 else None)
    for u, w, h, _ in tb: p, r = laibung(B, q[0], q[1], u, [(w, h, .3), (w - .36, h - .18, .7)], 'dh'); blatt(B, p, r, u, w - .36, h - .18, 'gru', [fuellungen(w / 2 - .12 + s * .46, .1, .84, 3.6, 1, 4, 'gru', .12) for s in (-1, 1)] + [fen(w / 2 - .12, 4.45, 1.6, .82, 'b', 3, 1, 'dark', 'hi')])
    B.kasten(a - .22, c - .22, zs - .12, b - a + .44, d - c + .44, .3, 'dh', None, 'dh'); B.kasten(a - .4, c - .4, zs + .16, b - a + .8, d - c + .8, .28, 'st', 'rf', 'st')
    for x in (a, b):
        for y in (c, d): s, t = (1 if x == a else -1), (1 if y == c else -1); B.kasten(x + s * .15 - .45, y + t * .15 - .45, zs + .4, .9, .9, 1., 'st'); B.kasten(x + s * .15 - .55, y + t * .15 - .55, zs + 1.36, 1.1, 1.1, .16, 'st', None, 'st'); B.pyramide([(x + s * .15 + k * .5, y + t * .15 + l * .5) for k, l in ((-1, 1), (1, 1), (1, -1), (-1, -1))], zs + 1.5, (x + s * .15, y + t * .15, zs + 1.95), 'st')
    B.kasten(-8.5, 10.4, zs + .4, 9.6, 2.4, 1.2, 'zugd'); [B.dreh(-7.5 + 1.5 * i, 11.6, [(zs + 1.55, .5), (zs + 1.95, .5)], 'dark', 10) for i in range(6)]
    # Gelenk zwischen Marktflügel und Südflügel, Hofbauten, Glasdach über dem Hof
    a, b = (x1 - .1, 16.6), (-12., 16.6); L = 4.; B.wand(a, b, 0, 9.1, D, [ges(5.2), ges(8.75), gruppe(2.05, 6., 2.2, 2, .5, .16, False), stichring(2.05, 0, 1.8, 3., .14, R)], umriss(math.dist(a, b), 9.1, [(2.05, 1.8, 3., 's')])); p, q = laibung(B, a, b, 2.05, [(1.8, 3., .5)], D, 's'); blatt(B, p, q, 2.05, 1.8, 3., 'gru', [fuellungen(.96 + s * .45, .1, .84, 2.4, 1, 3, 'gru', .1) for s in (-1, 1)], 's')
    B.prisma([(x1 - .2, 16.9), (-11.9, 16.9), (-11.9, 8.4), (x1 - .2, 8.4)], 9.05, 9.3, 'blei', 'rf', 'blei'); B.kasten(4.6, -6.2, 0, 7.2, 14.8, 18.1, 'be', 'rf'); B.kasten(4.55, 5.7, 9., 9.4, 3.2, 14.7, 'be', 'rf')
    B.prisma([(11.7, -6.2), (12.2, -6.2), (14.6, 8.6), (11.7, 8.6)], 0, 11., 'be', 'rf'); X0, X1, Y0, Y1 = x1 - .1, 4.7, yb - .1, 8.6; zc, zd = 10.1, 11.2; xh = (X0 + X1) / 2
    B.kasten(X0, 8.3, 8.9, 4.3, .45, 1.4, D)
    for s, xe_ in ((1, X0), (-1, X1)): B.f([(xe_, Y0, zc), (xe_, Y1, zc), (xh, Y1, zd), (xh, Y0, zd)], 'glh'); [B.leiste([(xe_, y, zc + .02), (xh, y, zd + .02)], .1, .1, 'ws') for y in np.arange(Y0 + .8, Y1, 1.65)]; [B.leiste([(xe_ + (xh - xe_) * k / 5, Y0, zc + (zd - zc) * k / 5 + .02), (xe_ + (xh - xe_) * k / 5, Y1, zc + (zd - zc) * k / 5 + .02)], .09, .09, 'ws') for k in range(6)]
    [B.f([(X0, y, zc), (X1, y, zc), (xh, y, zd)], 'glh') for y in (Y0, Y1)]; B.kasten(X0, Y0 - .1, zc - .3, X1 - X0, .25, .36, 'ws', None, 'ws')
    for x, y, dx, dy in ((x0, y0, 1, 1), (x0, y1, 1, -1), (*C, -1, 1), (*E, -1, -1)):        # Gesimse laufen um die Hausecken
        for z, h, o in ((.2, .34, .3), (4.76, .24, .2), (5.44, .24, .2)): B.kasten(min(x - dx * o, x + dx * .12), min(y - dy * o, y + dy * .12), z, o + .12, o + .12, h, D, None, D)
