# Basilika St. Clemens (1712–18, Tommaso Giusti): venezianischer Barock; Grundriss aus LoD2, Höhen aus dem Höhenmodell (LGLN), Gliederung nach Fotos (Wikimedia Commons)
from modell import *
from modell import _bo
KIRCHE = 2; BLICK = -.1       # Eingangsfassade im Osten, leicht von Südosten wie auf den Nachtfotos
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
D, H, K, PL, Q2, HP = 'or', 'st', 'cu', 'st', 'sb', 'plg'       # HP = heller Putz (Tambour, Unterbau)
def gurt(*zs): return lambda L: [t for z in zs for t in auf(L / 2, z - .15, L, .3, H)]       # flache helle Putzbänder
def tafel(u, z, w, h, tief=H): return auf(u, z, w, h, H) + auf(u, z + .14, w - .28, h - .28, Q2) + auf(u, z + .19, w - .38, h - .38, tief)      # Steintafel: Rahmen, Schattenfuge, Spiegel
def jalousie(u, z, w, h): return [{**q, 'c': q['c'].replace('holz', 'kc')} for q in lam(u, z, w, h)]
def nische(B, a, b, u, z0, w, h, mat, tief=.62):       # halbrunde Nische mit Muschelkalotte, leicht abgeflacht
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / math.dist(a, b); n = np.array([-d[1], d[0]]); r = w / 2; zk = h - r; N = 10
    Q = lambda x, t, z: (*(a + d * (u + x) - n * t), z0 + z); A = [pi * i / N for i in range(N + 1)]; g = lambda t, k, z: Q(-r * math.cos(t) * k, tief * math.sin(t) * k - .05 * (k == 1 and 0), z)
    for t, v in zip(A, A[1:]):
        m = 6
        for j in range(m): y, q = zk * j / m, zk * (j + 1) / m; B.f([g(t, 1, y), g(v, 1, y), g(v, 1, q - .03), g(t, 1, q - .03)], mat); B.f([g(t, 1, q - .03), g(v, 1, q - .03), g(v, 1, q), g(t, 1, q)], Q2)
        for j in range(5):
            e, f = pi / 2 * j / 5, pi / 2 * (j + 1) / 5; P = [g(t, math.cos(e), zk + r * math.sin(e)), g(v, math.cos(e), zk + r * math.sin(e)), g(v, math.cos(f), zk + r * math.sin(f)), g(t, math.cos(f), zk + r * math.sin(f))]; B.f(P[:2] + ([P[2]] if j == 4 else P[2:]), mat)
    B.f([g(t, 1, 0) for t in A], mat)
    o = _bo(w, h, 'b'); k = o[1:] + o[:1]
    for p, q in zip(k + k[:1], k[1:] + k[:1]): B.f([Q(p[0], -.05, p[1]), Q(q[0], -.05, q[1]), Q(q[0], .03, q[1]), Q(p[0], .03, p[1])], mat)

def quader(u, z0, z1, w=.95):           # Ecklisene aus abwechselnd hellen und vorstehenden Quadern
    n = round((z1 - z0) / .84); e = (z1 - z0) / n; return auf(u, z0, w, z1 - z0, H) + [t for i in range(n) for t in auf(u, z0 + e * i, w + .14, e * .5, H) + auf(u, z0 + e * (i + .5) + .03, w - .28, e * .5 - .06, Q2)]
def rustika(u, z0, z1, w):              # Pilaster aus Bossenquadern mit Fugen
    n = round((z1 - z0) / .6); e = (z1 - z0) / n; return auf(u, z0, w, z1 - z0, H) + [t for i in range(n) for t in auf(u, z0 + e * i + .035, w, e - .07, H)]
def relief2(u, z, w, h, n):             # Bronzefeld mit kleinen Figuren
    t = auf(u, z, w, h, 'brr'); e = (w - .2) / n; k = h * .74
    for i in range(n):
        x = u - w / 2 + .1 + e * (i + .5); s = (i % 2 - .5) * .12
        t += [{'c': 'brz', 's': [{'p': [(x + a * k, z + h * .1 + b * k) for a, b in ((-.2, 0), (.2, 0), (.13 + s, .5), (.24, .62), (.08, .8), (-.08, .8), (-.22 + s, .55), (-.12, .4))]}]}] + auf(x, z + h * .1 + k * .82, k * .17, k * .2, 'brz', 'o')
    return t
def bau(B):
    B.system(0, -.1, -.027); za, zk = 13., 19.; xf = 20.4        # Kirche steht gut 1,5 Grad gegen das Raster der Karte
    sp = lambda q: q + [(x, -y) for x, y in q[::-1]]
    KO = [(-8.9, 12.9), (6.4, 12.9), (10.1, 9.2), (15.2, 9.2), (15.2, 10.3), (16.5, 10.3), (xf, 6.3)]; AP = [(-8.9, -7.2), (-17.9, -7.2), (-20.2, -3.7), (-20.2, 3.7), (-17.9, 7.2), (-8.9, 7.2)]
    G = sg.Polygon(sp(KO)).union(sg.Polygon(AP)); tu = lambda s, a: (sg.box(-13. - a, s * 11.2 - a, -13. + a, s * 11.2 + a)); lang_ = [sg.box(-7.2, min(s * 12., s * 13.45), 5.9, max(s * 12., s * 13.45)) for s in (-1, 1)]
    def platte_(P, e, z0, z1, m, oben=None): R = P.buffer(e, join_style='mitre'); B.prisma(list(R.exterior.coords)[:-1], z0, z1, m, oben, m)
    alles = so.unary_union([G, tu(1, 4.2), tu(-1, 4.2), *lang_]); platte_(alles, .14, 0, 1.15, H); platte_(alles, .06, 1.1, 1.3, H)
    band = [gurt(3.75, 11.8, 13.15), ges(18.7)]
    def bogenf(u, z, w, h, nz=6): return ring(u, z, w, h, .24, H) + fen(u, z, w, h, 'b', 2, nz, 'dark')
    # ---- Zentralbau: Lisenen aus Quadern, oben Thermenfenster ----
    def thermen(u): return ring(u, 13.75, 6.2, 3.1, .34, H) + fen(u, 13.75, 6.2, 3.1, 'b', 6, 4, 'dark')
    def wd(i, L):
        if i == 0: return band + thermen(L - 7.6) + [quader(L - .6, 1.2, zk)]
        if i == 1: return band + [quader(.6, 1.2, zk), quader(L - .6, 1.2, zk)]
        if i == 2: return band + [quader(.55, 1.2, zk), bogenf(L / 2 + .3, 5., 1.3, 4.6), bogenf(L / 2 + .3, 13.8, 1.3, 3.2, 4)]
        return []
    P = sp(KO); n = len(P)
    def spiegeln(f):       # Teile für die Nordseite: gleiche Wand, umgekehrt durchlaufen
        def g(L):
            def fl(t):
                if callable(t): yield from fl(t(L))
                elif isinstance(t, dict): yield t
                else:
                    for x in t: yield from fl(x)
            return [{**t, 's': [{**q, 'p': [(L - x, z) for x, z in q['p']]} for q in t['s']]} for t in fl(f(L))]
        return g
    for i in range(3): a, b = P[i], P[i + 1]; B.wand(a, b, 1.1, zk + .1, D, wd(i, math.dist(a, b))); a, b = P[n - 2 - i], P[n - 1 - i]; B.wand(a, b, 1.1, zk + .1, D, [spiegeln(lambda L, i=i: wd(i, L))])
    for s in (-1, 1):
        for x in (-2.2, .1): B.kasten(x - .19, min(s * 12.5, s * 13.02), 13.7, .38, .52, 2.98, H)       # steinerne Pfosten im Thermenfenster
        y = 13.45 * s; a, b = ((-7.2, y), (5.9, y)) if s > 0 else ((5.9, y), (-7.2, y)); B.wand(a, b, 1.1, 11.4, D, [gurt(3.75)]); B.kasten(-7.2, min(s * 12.6, y - s * .02), 1.1, 13.1, .83, 10.3, D); F = lambda t, z: [(x, s * t, z) for x in (-7.3, 6.)]
        B.f(F(13.6, 11.45) + F(12.7, 12.15)[::-1], 'blei'); B.f(F(13.6, 11.3) + F(12.7, 11.3)[::-1], H); B.f(F(13.6, 11.3) + F(13.6, 11.45)[::-1], H); [B.f([(x, s * 13.6, 11.3), (x, s * 13.6, 11.45), (x, s * 12.7, 12.15), (x, s * 12.7, 11.3)], H) for x in (-7.3, 6.)]
        for x in (-6.6, -2.65, .6, 5.1):      # Strebepfeiler aus Quadern
            B.kasten(x - .5, min(s * 13.3, s * 14.2), 0, 1., .9, 11.5, H); [(B.kasten(x - .56, min(s * 13.3, s * 14.26), 1.2 + .84 * k, 1.12, .96, .42, H, None, H), B.kasten(x - .32, min(s * 13.3, s * 14.24), 1.65 + .84 * k, .64, .94, .36, Q2, None, Q2), B.kasten(x - .54, min(s * 13.55, s * 14.05), 1.65 + .84 * k, 1.08, .5, .36, Q2, None, Q2)) for k in range(12)]; B.kasten(x - .62, min(s * 13.3, s * 14.34), 0, 1.24, 1.04, 1.2, H)
            V = [(s * 14.32, 11.45), (s * 13., 12.3)]; B.f([(x - .6, *V[0]), (x + .6, *V[0]), (x + .6, *V[1]), (x - .6, *V[1])], 'blei'); B.f([(x - .6, V[0][0], 11.35), (x + .6, V[0][0], 11.35), (x + .6, *V[0]), (x - .6, *V[0])], H); B.f([(x - .6, V[0][0], 11.35), (x + .6, V[0][0], 11.35), (x + .6, s * 13., 11.35), (x - .6, s * 13., 11.35)], H); [B.f([(k, V[0][0], 11.35), (k, *V[0]), (k, *V[1]), (k, s * 13., 11.35)], H) for k in (x - .6, x + .6)]
        d = np.array([1., 1.]) / 2 ** .5; c = np.array([8.25, 11.05]) + d * .16; B.stab((c[0], s * c[1], .2), (c[0], s * c[1], 18.9), .07, K, 6); B.dreh(c[0], s * c[1], [(18.3, .07), (18.5, .2), (18.9, .22)], K, 6)
    # Seitenportale zwischen den Strebepfeilern: Süden Bronzetür mit Figuren, Norden Kryptatür mit zwei Holzflügeln unter Kupferdeckel
    def tor(s, x, w, h, rahmen, mat, teile):
        y0, y1 = s * 13.4, s * 14.02; Y = lambda a, b: (min(a, b), abs(a - b)); q, e = Y(y0, y1)
        for k in (-1, 1): B.kasten(x + k * (w / 2 + rahmen / 2) - rahmen / 2, q, 0, rahmen, e, h + .02, H); B.kasten(x + k * (w / 2 + rahmen / 2) - rahmen / 2 - .05, Y(y0, s * 14.08)[0], 0, rahmen + .1, .68, .35, H)
        B.kasten(x - w / 2 - rahmen, q, h, w + 2 * rahmen, e, .42, H, None, H); B.kasten(x - w / 2 - rahmen - .12, Y(y0, s * 14.16)[0], h + .4, w + 2 * rahmen + .24, .76, .1, H, None, H); B.kasten(x - w / 2 - rahmen - .18, Y(y0, s * 14.22)[0], h + .49, w + 2 * rahmen + .36, .82, .06, K, None, K)
        a, b = ((x - w / 2 - .03, s * 13.72), (x + w / 2 + .03, s * 13.72)); a, b = (a, b) if s > 0 else (b, a); B.wand(a, b, 0, h + .05, mat, teile(w / 2 + .03)); B.kasten(x - w / 2 - rahmen, Y(y0, s * 14.5)[0], 0, w + 2 * rahmen, 1.1, .12, H)
    tor(1, -1.02, 1.3, 2.75, .46, 'brr', lambda c: [t for k in range(4) for t in relief2(c, .2 + .62 * k, 1.1, .56, 6)] + [auf(c + .52, 1.15, .05, .2, 'gold')])
    tor(-1, 2.85, 1.7, 2.7, .3, 'patd', lambda c: [lin([(c, .1), (c, 2.65)])] + [x for k in (-1, 1) for z in (.2, 1.42) for x in [auf(c + k * .42, z, .72, 1.12, 'patd')] + [lin([(c + k * .1, z + .1 + .2 * i), (c + k * .74, z + .3 + .2 * i)]) for i in range(4)] + [auf(c + k * .42, z + .42, .36, .24, 'dark', 'o')]])
    x0, x1, y0, y1, zt, zf = -9.0, -7.0, 13.2, 17.2, 2.35, 3.35; hm = (x0 + x1) / 2      # kleines Giebelhäuschen vor dem Südturm: Blendbogen im Giebel, Holztür zur Fassade hin
    B.wand((x0, y0), (x0, y1), 0, zt, H); B.wand((x1, y1), (x1, y0), 0, zt, H, [auf(1.5, .1, 1.2, 1.95, 'dark'), auf(1.5, .1, 1.1, 1.9, 'holz'), lin([(1.5, .1), (1.5, 2.)])]); B.wand((x0, y1), (x1, y1), 0, zf, H, [ring(1., .35, 1.05, 2.05, .16, H), auf(1., .35, 1.05, 2.05, Q2, 'b')], [(0, zf - zt), (1., 0), (2., zf - zt), (2., zf), (0, zf)])
    schale(B, [(-1.2, zt - .16), (0, zf + .06), (1.2, zt - .16)], lambda t, q, z: (hm + q, t, z), 13.1, y1 + .14, 'sl', .1)
    # ---- Fassade (Osten): Sandstein, Doppelpilaster, Bronzeportal, Dreiecksgiebel mit Thermenfenster ----
    def fluegel(L):
        m = L / 2; w = L - 2.5; return [auf(m, 1.2, L, 2.55, H), auf(m, 3.7, .6, .4, H), auf(m, 4., w, .5, D), {'c': D, 's': [{'p': [(m - w / 2, 4.5), (m - .75, 4.5)] + [(m + x, 4.75 + z) for x, z in (_bo(1.5, 4., 'b')[1:] + _bo(1.5, 4., 'b')[:1])[::-1]] + [(m + .75, 4.5), (m + w / 2, 4.5), (m + w / 2, 12.9), (m - w / 2, 12.9)]}]}, rustika(.62, 3.9, 12.6, 1.05), rustika(L - .62, 3.9, 12.6, 1.05), auf(.62, 12.5, 1.25, .4, H), auf(L - .62, 12.5, 1.25, .4, H), auf(m, 1.35, w, 2.1, D), tafel(m, 1.65, w - .5, 1.5), ring(m, 4.75, 1.5, 4., .34, H), auf(m, 4.45, 2.4, .32, H), auf(m, 4.3, .5, .2, H), auf(m, 9.1, 2.3, .22, H), auf(m, 8.72, .34, .42, H), [auf(m + k * .95, 7.75, .56, .2, H) for k in (-1, 1)], tafel(m, 10.2, w - .4, 1.9), auf(m, 14.5, L, 4.4, H), auf(m, 14.9, w + .1, 3.3, D), tafel(m, 15.6, w - .5, 1.8)]
    for i in (3, 9): a, b = P[i], P[i + 1]; L = math.dist(a, b); (B.wand(a, b, 1.1, zk + .1, H, [ges(3.75)]))
    for i in (4, 8): a, b = P[i], P[i + 1]; L = math.dist(a, b); (B.wand(a, b, 1.1, zk + .1, H, [ges(3.75), rustika(L / 2, 3.9, 12.6, L - .16)] if L < 2 else [ges(3.75)]))
    for i in range(3, n - 4):
        a, b = P[i], P[i + 1]; L = math.dist(a, b)
        if abs(a[0] - b[0]) > 2 and abs(a[1] - b[1]) > 2: m = L / 2; o = _bo(1.5, 4., 'b'); hh = zk - 1.; e = 4.75 - 1.1; B.wand(a, b, 1.1, zk + .1, H, [fluegel], [(0, 0), (L, 0), (L, hh), (m + .01, hh), (m + .01, hh - e)] + [(m + x, hh - e - z) for x, z in o[1:] + o[:1]] + [(m - .01, hh - e), (m - .01, hh), (0, hh)]); o_ = np.array([(b[1] - a[1]) / -L, (b[0] - a[0]) / L]) * -.06; B.wand(np.array(a) + o_, np.array(b) + o_, 3.58, 3.95, H, [ges(3.75)]); nische(B, a, b, m, 4.75, 1.5, 4., H)
    a, b = (xf, 6.3), (xf, -6.3); L = 12.6; m = L / 2; z0 = 1.15; tw, th = 3.3, 6.85
    def mitte(L):
        t = [ges(3.75, 0, m - 2.4), ges(3.75, m + 2.4, L), rustika(.7, 3.9, 12.6, 1.05), rustika(L - .7, 3.9, 12.6, 1.05), auf(.7, 12.5, 1.25, .4, H), auf(L - .7, 12.5, 1.25, .4, H), ring(m, z0, tw, th, .7, H), auf(m, 9.1, 6.3, 3.3, Q2), auf(m, 9.4, 5.1, 2.6, H), auf(m, 9.72, 4.4, 1.96, Q2), auf(m, 9.8, 4.24, 1.8, H), auf(m, 9.88, 4.08, 1.64, 'hs'), {'c': Q2, 's': [{'p': [(m - 5., 14.6), (m + 5., 14.6), (m, 17.9)]}]}, ring(m, 14.75, 5., 2.5, .3, H), fen(m, 14.75, 2.3, 2.1, 'r', 5, 4, 'dark'), auf(m - 1.35, 14.75, .3, 2.05, H), auf(m + 1.35, 14.75, .3, 2.05, H)]
        k = 13       # Fugen der Bogenquader
        t += [lin([(m + (tw / 2 + r) * math.cos(w), z0 + th - tw / 2 + (tw / 2 + r) * math.sin(w)) for r in (.06, .64)]) for w in np.linspace(0, pi, k)] + [auf(m + s * (tw / 2 + .36), z0 + .1 + .62 * i, .6, .5, H) for s in (-1, 1) for i in range(8)] + [auf(m + s * (tw / 2 + .36), z0 + th - tw / 2 - .16, .86, .24, H) for s in (-1, 1)]
        return t
    B.wand(a, b, z0, zk + .1, H, [mitte], umriss(L, zk + .1 - z0, [(m, tw, th, 'b')])); p, r = laibung(B, a, b, m, [(tw, th, .3), (tw - .16, th - .08, .85)], H, 'b', z0); w = tw - .16; c = w / 2 + .06
    blatt(B, p, r, m, w, th - .08, 'brr', [lin([(c, z0 + .05), (c, z0 + 5.)]), lin([(.1, z0 + 5.1), (w, z0 + 5.1)])] + [x for s in (-1, 1) for z, h, k in ((.3, 1.2, 4), (1.75, 1.6, 2), (3.6, 1.25, 4)) for x in relief2(c + s * w / 4, z0 + z, 1.2, h, k)] + [auf(c, z0 + 5.3, 1., 1., 'brz', 'o'), auf(c, z0 + 5.45, .7, .7, 'brr', 'o')] + relief2(c - .95, z0 + 5.22, .75, .62, 2) + relief2(c + .95, z0 + 5.22, .75, .62, 2) + [auf(c + s * .12, z0 + 1.55, .05, .24, 'gold') for s in (-1, 1)], 'b', z0)
    KB = lambda y, w, z, h, x1, mt=H: B.kasten(xf - .3, y - w / 2, z, x1 - xf + .3, w, h, mt, None, mt)
    for z, h, x in ((11.27, .13, 'APOC. XXI. C. III'), (11.02, .135, 'ECCE TABERNACVLVM DEI CVM HOMINIBVS'), (10.78, .135, 'ET HABITABIT CVM EIS'), (10.54, .135, 'ET IPSI POPVLVS EIVS ERVNT'), (10.3, .135, 'ET IPSE DEVS CVM EIS ERIT EORVM DEVS'), (10.05, .14, 'ANNO MDCCXVIII')): B.schrift((xf, 0, z), (1, 0), h, x, 'gold', 0., 'sans', .3, False)
    KB(0, 5.3, 8.95, .1, xf + .16); KB(0, 5.5, 9.03, .12, xf + .24)
    KB(0, .7, 8.05, 1.1, xf + .3); KB(0, .9, 9.1, .18, xf + .42); [B.prisma([(xf + .2, q), (xf + .2, -q), (xf + d, -q), (xf + d, q)], 8.36 + e, 8.92 - e, m_, None, m_) for q, d, e, m_ in ((.21, .36, 0, 'brz'), (.15, .4, .07, 'gold'), (.07, .43, .16, 'rz'))]      # Schlussstein mit Wappen
    # Gebälk um die ganze Front
    FP = sg.Polygon([(14.9, 10.3), (16.5, 10.3), (xf, 6.3), (xf, -6.3), (16.5, -10.3), (14.9, -10.3)]); platte_(FP, .14, 12.9, 13.3, H); platte_(FP, .08, 13.28, 13.95, H); platte_(FP, .3, 13.9, 14.08, H); platte_(FP, .62, 14.06, 14.36, H, 'blei')
    C = list(FP.exterior.coords)[1:6]
    for a, b in zip(C, C[1:]):         # Triglyphen, Rauten und Konsolen
        a, b = np.array(a), np.array(b); l = math.dist(a, b); d = (b - a) / l; q = np.array([d[1], -d[0]]); q = q if q @ (a - [14, 0]) > 0 else -q; k = round(l / 1.05)
        for j in range(k):
            o = a + d * l * (j + .5) / k + q * .08
            for e in (-.16, 0, .16): B.prisma([tuple(o + d * (e - .055) - q * .1), tuple(o + d * (e + .055) - q * .1), tuple(o + d * (e + .055) + q * .07), tuple(o + d * (e - .055) + q * .07)], 13.32, 13.88, H)
            B.prisma([tuple(o - d * .2 - q * .1), tuple(o + d * .2 - q * .1), tuple(o + d * .2 + q * .42), tuple(o - d * .2 + q * .42)], 13.9, 14.08, H, None, H)
    for s in (-1, 1):             # vorgezogene Pilaster mit Sockel, verkröpftem Gebälk und Aufsatz
        y = s * 4.; KB(y, 1.95, 0, 3.55, xf + .95); KB(y, 2.15, 3.5, .3, xf + 1.05); KB(y, 1.6, 3.8, .35, xf + .82); KB(y, 1.35, 4.1, 8.5, xf + .66); [KB(y, 1.41, 4.2 + .6 * k, .52, xf + .7) for k in range(14)]
        KB(y, 1.55, 12.55, .16, xf + .78); KB(y, 1.75, 12.7, .22, xf + .88); KB(y, 1.6, 12.9, .4, xf + .85); KB(y, 1.5, 13.28, .7, xf + .8); KB(y, 1.9, 13.9, .18, xf + 1.05); KB(y, 2.2, 14.06, .32, xf + 1.35)
        [KB(y + e, .1, 13.36, .5, xf + .87) for e in (-.5, -.34, .34, .5)]; B.f([(xf + .84, y + u, 13.62 + z) for u, z in ((-.2, 0), (0, -.24), (.2, 0), (0, .24))], PL)
        KB(y, 1.4, 14.36, 1.1, xf + .85); KB(y, 1.65, 15.42, .2, xf + 1.); B.f([(xf + .88, y + u, 14.9 + z) for u, z in ((-.3, 0), (0, -.36), (.3, 0), (0, .36))], PL)
        for dz, h, x1 in ((0, .3, 1.3), (-.28, .3, 1.), (-.58, .4, .55)):       # steigende Gesimse des Giebels
            A0, A1 = (s * 6.75, 14.5 + dz), (0, 18.85 + dz); R = [[(x, *A0), (x, *A1), (x, A1[0], A1[1] - h), (x, A0[0], A0[1] - h)] for x in (xf - .2, xf + x1)]; B.f(R[1], H); [B.f([R[0][i], R[0][(i + 1) % 4], R[1][(i + 1) % 4], R[1][i]], K if i == 0 and dz == 0 else H) for i in range(4)]
    for i in range(7): B.kasten(xf - .1, -5.2 - i * .35, 0, 1.55 + i * .34, 10.4 + i * .7, 1.17 - i * .167, H)
    for s in (-1, 1): B.stab((xf + 1.5, s * 2.6, 1.15), (xf + 1.5, s * 2.6, 2.05), .03, 'iron', 6); B.stab((xf + 3.5, s * 2.6, .1), (xf + 3.5, s * 2.6, 1.), .03, 'iron', 6); B.stab((xf + 1.45, s * 2.6, 2.05), (xf + 3.55, s * 2.6, .98), .03, 'iron', 6)
    # Dachkante, Standbilder
    platte_(G, .16, zk - .1, zk + .2, H); platte_(G, .3, zk + .18, zk + .42, H); platte_(G, .2, zk + .4, zk + .55, 'blei', 'patd')
    for x, y, nn in ((xf - .55, 5.5, (1, .1)), (xf - .55, -5.5, (1, -.1)), (15.9, 9.6, (.6, .8)), (15.9, -9.6, (.6, -.8))): B.kasten(x - .55, y - .55, zk + .4, 1.1, 1.1, .7, H); B.kasten(x - .65, y - .65, zk + 1.05, 1.3, 1.3, .16, H, None, H); plastik(B, 'figur', x, y, zk + 1.18, 2.5, nn, H)
    # ---- Unterbau, Tambour mit Fensterpaaren, Kuppel ----
    cx = -1.1; O8 = B.ecke(cx, 0, 9.5, 8)[::-1]; B.zug(O8, zk + .4, 22., HP, lambda i, L: [ges(19.9)]); B.prisma(B.ecke(cx, 0, 9.72, 8), 21.8, 22.1, H, None, H); B.prisma(B.ecke(cx, 0, 9.6, 8), 22.08, 22.22, 'blei', 'patd')
    R = 7.8; W = [math.radians(w) for k in range(8) for w in (45 * k, 45 * k + 19, 45 * k + 26)]; T = [(cx + R * math.cos(w), R * math.sin(w)) for w in W][::-1]
    def tam(i, L): return [] + ([ring(L / 2, 23.5, 1.5, 5.2, .26, H), auf(L / 2, 23.28, 2.1, .22, H), fen(L / 2, 23.5, 1.5, 5.2, 'b', 3, 6, 'dark')] if L > 1.5 else [])
    B.zug(T, 22., 31.3, HP, tam); B.dreh(cx, 0, [(22.1, R + .32), (22.45, R + .3), (22.5, R - .1)], H, 48)
    B.dreh(cx, 0, [(30.75, R - .1), (30.8, R + .16), (31.1, R + .2), (31.12, R + .3), (31.45, R + .34), (31.5, R + .92), (31.8, R + .98), (31.85, R + .86), (32.05, R + .3), (32.3, R)], H, 48)
    for i in range(48): w = (i + .5) * pi / 24; e, f = np.array([math.cos(w), math.sin(w)]), np.array([-math.sin(w), math.cos(w)]); o = np.array([cx, 0]); B.prisma([tuple(o + e * r_ + f * k) for r_, k in ((R + .1, -.17), (R + .8, -.17), (R + .8, .17), (R + .1, .17))], 31.2, 31.52, H, None, H)
    for w in (math.radians(22.5 + 90 * k) for k in range(4)): B.stab((cx + (R + .02) * math.cos(w), (R + .02) * math.sin(w), 22.4), (cx + (R + .02) * math.cos(w), (R + .02) * math.sin(w), 31.2), .06, K, 6)
    B.dreh(cx, 0, [(31.9, R + .72), (32.05, R + .7), (32.2, R + .16), (32.35, R + .12)], K, 48); kuppel(B, cx, 0, 32.2, R + .12, 8.3, K, 32)
    # Laterne: acht offene Bögen
    B.dreh(cx, 0, [(39.7, 2.7), (40.2, 2.25), (40.6, 2.1), (40.75, 2.45), (40.95, 2.45)], K, 8); B.balustrade(B.ecke(cx, 0, 2.15), 40.95, .7, K, .4); LA = B.ecke(cx, 0, 1.6)[::-1]
    for i in range(8): p, r = LA[i], LA[(i + 1) % 8]; l = math.dist(p, r); B.loch(p, r, 40.85, [(0, 0), (l, 0), (l, 3.5), (0, 3.5)], [[(l / 2 + u, z) for u, z in _bo(l * .6, 2.95, 'b')]], .28, K)
    for w in np.arange(8) * pi / 4 + pi / 8: B.dreh(cx + 1.74 * math.cos(w), 1.74 * math.sin(w), [(40.9, .17), (41.1, .13), (43.6, .11), (43.8, .18), (44.25, .2)], K, 6)
    B.dreh(cx, 0, [(44.15, .0), (44.15, 1.9), (44.3, 2.1), (44.55, 2.25), (44.75, 1.95), (45.3, 1.5), (46., .95), (46.8, .55), (47.6, .34), (48.4, .24), (48.45, .4), (48.6, .42), (48.7, .22), (48.9, .42), (49.2, .55), (49.5, .5), (49.75, .25), (49.9, .06)], K, 8); B.kasten(cx - .05, -.07, 49.8, .1, .14, 1.5, K); B.kasten(cx - .05, -.45, 50.55, .1, .9, .14, K)
    # ---- Westtürme ----
    for s in (-1, 1):
        x, y, a, b = -13., s * 11.2, 4.1, 3.55; E = [(x - a, y + a), (x + a, y + a), (x + a, y - a), (x - a, y - a)]; B.zug(E, 1.1, 20., D, lambda i, L: [gurt(3.75, 11.8, 13.15), quader(.62, 1.2, 19.1, 1.05), quader(L - .62, 1.2, 19.1, 1.05)] + ([bogenf(L / 2, 5., 1.3, 4.2), bogenf(L / 2, 14., 1.3, 3., 4)] if i == 3 else []))
        for z0_, z1, e, mt in ((19.1, 19.4, .16, H), (19.38, 19.62, .3, H), (19.6, 19.8, .12, 'blei')): platte_(sg.box(x - a, y - a, x + a, y + a), e, z0_, z1, mt)
        E = [(x - b, y + b), (x + b, y + b), (x + b, y - b), (x - b, y - b)]; B.zug(E, 19.6, 28.4, D, lambda i, L: [ges(20.15), gurt(20.9)] + [q for k in (-1, 1) for q in ring(L / 2 + k * 1.22, 21.4, 1.6, 4.9, .4, H) + jalousie(L / 2 + k * 1.22, 21.4, 1.6, 4.9)])
        for z0_, z1, e, mt in ((27.7, 28.1, .1, H), (28.08, 28.4, .3, H), (28.38, 28.6, .5, H)): platte_(sg.box(x - b, y - b, x + b, y + b), e, z0_, z1, mt)
        c = b + .56; B.pyramide([(x - c, y + c), (x + c, y + c), (x + c, y - c), (x - c, y - c)], 28.58, (x, y, 30.4), K)
        for i in range(4):          # Zierknäufe auf der Traufe
            for k in range(6): t = -c + 2 * c * (k + .5) / 6; o = [(t, c), (c, t), (t, -c), (-c, t)][i]; B.dreh(x + o[0] * .985, y + o[1] * .985, [(28.55, .09), (28.72, .13), (28.88, .03)], K, 5)
        B.dreh(x, y, [(29.9, .5), (30.4, .42), (31.3, .4), (31.4, .62), (31.55, .62), (31.8, .5), (32.05, .2), (32.2, .1), (32.35, .2), (32.5, .05)], K, 8); B.kasten(x - .04, y - .05, 32.4, .08, .1, 1.5, K); B.kasten(x - .04, y - .4, 33.2, .08, .8, .11, K)
    # ---- Chor ----
    C = [(-17., -7.2), (-17.9, -7.2), (-20.2, -3.7), (-20.2, 3.7), (-17.9, 7.2), (-17., 7.2)]; B.zug(C, 1.1, zk + .1, D, lambda i, L: band + ([quader(.6, 1.2, zk), quader(L - .6, 1.2, zk)] if L > 2 else []) + ([bogenf(L / 2, 5., 1.5, 4.8), bogenf(L / 2, 13.8, 1.5, 3.4, 4)] if i == 2 else []), False)
    B.system()
