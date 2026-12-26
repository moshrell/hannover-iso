# Künstlerhaus (Conrad Wilhelm Hase, 1853–56, Sophienstraße 2): Grundriss OSM, Höhen LGLN, Schaufront nach Fotos (Wikimedia Commons), 26.12.2026 neu verglichen: Mittelbau, Kämme, Löwen, linkes Portal. Hof- und Rückseite ohne Foto
from modell import *
from modell import _bo
BLICK = -1.42
R, Y, H, K = 'zgr', 'zgb', 'sd', 'kst'
def kern(B, x0, x1, y0, y1, z0, z1): B.kasten(x0, y0, z0, x1 - x0, y1 - y0, z1 - z0, 'dark', 'dark', 'dark')
def krone(B, a, b, z, n, e=.62):       # Kranzgesims: Konsolen, Platte und durchbrochener Kamm aus kleinen Bögen
    a, b, n = np.array(a, float), np.array(b, float), np.array(n, float); L = math.dist(a, b); d = (b - a) / L; P = lambda u0, u1, v0, v1, z0, z1, m=H: B.prisma([tuple(a + d * u + n * v) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))], z0, z1, m, m, m)
    P(0, L, -.35, .12, z - .62, z - .46); P(0, L, -.35, .3, z - .14, z + .02); P(0, L, -.35, .4, z + .02, z + .16); k = max(2, round(L / e)); w = L / k
    for i in range(k): c = w * (i + .5); P(c - .11, c + .11, -.2, .26, z - .46, z - .12)
    kamm(B, (*(a + n * .22), z + .14), (*d, 0), (0, 0, 1), (*n, 0), L)
def kamm(B, o, t, w, n, L, e=.62, tiefe=.2):       # Reihe kleiner Bögen mit Kreuzblume, dazwischen Luft: Ursprung o, Laufrichtung t, nach oben w, nach außen n
    o, t, w, n = (np.array(q, float) for q in (o, t, w, n)); k = max(2, round(L / e)); b = L / k; T = [sg.box(0, 0, L, .13)]
    for i in range(k): c = b * (i + .5); T.append(sg.Polygon([(c + x * b / .62, y) for x, y in ((-.3, .1), (.3, .1), (.29, .3), (.21, .45), (.08, .53), (.06, .6), (.12, .67), (.06, .75), (0, .79), (-.06, .75), (-.12, .67), (-.06, .6), (-.08, .53), (-.21, .45), (-.29, .3))]))
    G = so.unary_union([q.buffer(0) for q in T])
    for i in range(k): c = b * (i + .5); G = G.difference(sg.Polygon([(c + x, .13 + y) for x, y in _bo(b * .5, .32, 'b')]))
    B.platte(o, t, w, G, H, 0., n); B.platte(o - n * tiefe, t, w, G, H, 0., -n)
    for g in (G.geoms if hasattr(G, 'geoms') else [G]):
        for R_ in [g.exterior, *g.interiors]: C = [o + t * p[0] + w * p[1] for p in R_.coords]; [B.f([tuple(p), tuple(q), tuple(q - n * tiefe), tuple(p - n * tiefe)], H) for p, q in zip(C, C[1:])]
def bild(B, art, x, y, z, h, seite=1):       # Löwe und Muse aus kuenstlerhaus_plastik.py, Blick nach +y
    d = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kuenstlerhaus.npz')); V, F_ = d['v' + art], d['f' + art]; B.net.grid([tuple(B.T((x + p[1] * h * seite, y + p[0] * h, z + p[2] * h))) for p in V], [tuple(int(i) for i in (q if seite < 0 else q[::-1])) for q in F_], H if art == 'm' else 'sb', [(float(p[1] * h), float(p[2] * h)) for p in V], 0, True)
def ring(u, z, r0, r1, n=13, a='zgr', b='zgb', t0=0.):       # Bogensteine, abwechselnd rot und hell
    T = np.linspace(pi - t0, t0, n + 1); return [{'c': a if i % 2 == 0 else b, 's': [{'p': [(u + r_ * math.cos(v), z + r_ * math.sin(v)) for r_, v in ((r0, p), (r1, p), (r1, (p + q) / 2), (r1, q), (r0, q), (r0, (p + q) / 2))]}]} for i, (p, q) in enumerate(zip(T, T[1:]))]
def knauf(B, x, y, z, r=.3, h=1.5): B.kasten(x - r, y - r, z - .15, 2 * r, 2 * r, h * .5, H); B.kasten(x - r * 1.25, y - r * 1.25, z + h * .32, r * 2.5, r * 2.5, .14, H); B.dreh(x, y, [(z + h * .4, r * .8), (z + h * .55, r * 1.05), (z + h * .75, r * .75), (z + h * .88, r * .25), (z + h, r * .32), (z + h * 1.1, .02)], H, 8)
def bfen(u, z, w, h, r=.24, lit=None, nz=None, m=R): return auf(u, z - .02, w + 2 * r, h + r, m, 'b') + fen(u, z, w, h, 'b', 2 if w > .8 else 1, nz or max(2, round(h / .55)), 'tm', lit, .07) + auf(u, z - .2, w + .5, .17, H)
def kachel(u, z, s=.34): return auf(u, z - s * 1.12, s * 2.24, s * 2.24, H, 'o') + [{'c': 'ws', 's': [{'p': [(u - s, z), (u, z - s), (u + s, z), (u, z + s)]}]}] + [{'c': 'btb', 's': [{'p': [(u + a - e, z + b), (u + a, z + b - e), (u + a + e, z + b), (u + a, z + b + e)]}]} for e in (max(.105, s * .3),) for a, b in ((0, s * .5), (0, -s * .5), (s * .5, 0), (-s * .5, 0))]
def streifen(u, w, z0, z1): return [q for z in np.arange(z0, z1, .5) for q in auf(u, z, w, .13, H)]
def sfen(u, z, w, h, nz, lit=None): return auf(u, z - .02, w + .2, h - w / 2, 'zgb') + ring(u, z + h - w / 2, w / 2, w / 2 + .38, 11) + fen(u, z, w, h, 'b', 2, nz, 'tm', lit, .05) + lin([(u - w * .25, z + h * .18), (u, z + h * .32), (u + w * .25, z + h * .18), (u, z + h * .05), (u - w * .25, z + h * .18)], False)[:0]
def schmuck(L, us, z0=7.75, lit=None):       # zwei Obergeschosse: helle Felder in roten Rundbogenblenden, graue Schichten, Bogensteine im Wechsel, Fliesenband unter den oberen Fenstern
    T = [auf(L / 2, z0, L, 18.1 - z0, R)]; w = us[1] - us[0] if len(us) > 1 else 2.7; b = w - .62
    for u in us:
        T += [auf(u, z0 + .3, b, 8.9, Y, 'b'), ring(u, z0 + 9.2 - b / 2, b / 2, b / 2 + .27, 17), [q for z in (11.75, 12.25, 14.15, 14.65, 15.15) for q in auf(u, z, b, .12, 'dq')]]
        T += [[q for i in range(9) for q in auf(u - b / 2 + b * (i + .5) / 9, 12.72, b / 9 - .012, .2, 'ws' if i % 2 else 'btb')], auf(u, 12.98, b, .16, H), auf(u, z0 + .3, b, .22, H), sfen(u, 8.35, 1.36, 3.8, 7, lit), sfen(u, 13.2, .95, 2.2, 4)]
    for u in us[:-1]: T += kachel(u + w / 2, 17.25, .34)
    return T
def arkade(B, a, b, y, us, w=1.95, z0=1.55, h=5.):       # Erdgeschoss: Rundbogenarkade vor verglaster Wand, dazwischen Säulen
    L = b - a; B.loch((a, y), (b, y), 0, [(0, 0), (L, 0), (L, 7.8), (0, 7.8)], [oeff(u - a, z0, w, h, 'b') for u in us], .75, R)
    for u in us:
        for r, v, m in ((w / 2 + .16, 0, H), (w / 2 + .42, 0, H)): B.leiste([(u + r * math.cos(t), y, z0 + h - w / 2 + r * math.sin(t)) for t in np.linspace(pi, 0, 15)], .13, .08, m, (0, 1, 0))
        B.kasten(u - w / 2 - .02, y - .7, z0 - .22, w + .04, .95, .24, H); B.wand((u - w / 2 - .3, y - .72), (u + w / 2 + .3, y - .72), 0, 7.6, R, [fen(w / 2 + .3, z0, w + .1, h, 'b', 3, 4, 'tm', 'hi' if u < 0 else 'dim', .07), {'c': 'mul r:tm', 's': [{'z': False, 'p': [(w / 2 + .3 + w * .3 * math.cos(t), z0 + h - w * .62 + w * .3 * math.sin(t)) for t in np.linspace(pi, 0, 9)]}], 'b': .07}])
    P = [us[0] - (us[1] - us[0]) / 2] + [(p + q) / 2 for p, q in zip(us, us[1:])] + [us[-1] + (us[1] - us[0]) / 2]
    for x in P[1:-1] if False else P: B.kasten(x - .36, y - .1, 0, .72, .46, 1.35, K); B.dreh(x, y + .1, [(1.3, .3), (1.55, .22), (4.95, .2), (5.05, .27), (5.45, .36)], H, 10); B.kasten(x - .38, y - .1, 5.42, .76, .6, .2, H)
    for u in us: B.wand((u - .86, y + .05), (u + .86, y + .05), 0, 1.12, R, [auf(.86, .56, .62, .5, H), [q for a in range(4) for q in auf(.86 + .1 * math.cos(a * pi / 2), .74 + .1 * math.sin(a * pi / 2), .17, .17, 'dq', 'o')], fen(.86, .06, 1.1, .38, 'r', 4, 1, 'tm', 'off', .05)]); B.kasten(u - .95, y - .2, 1.1, 1.9, .3, .14, H); [B.f([(u + k * .86, y - .1, 0), (u + k * .86, y + .05, 0), (u + k * .86, y + .05, 1.12), (u + k * .86, y - .1, 1.12)], R) for k in (-1, 1)]
def fluegel(B, s):       # vorspringender Eckbau mit drei hohen Blenden und Standbild
    x0, x1, y0, y1 = 17.05, 25.2, 8.4, 18.45; X = lambda a, b: (a, b) if s > 0 else (-b, -a); xa, xb = X(x0, x1); L = x1 - x0; m = L / 2; T = [auf(m, 0, L, 1.5, K), auf(m, 1.5, L, .16, H), auf(m, 7.7, L, .26, H), auf(m, 7.96, L, 10.2, R)]
    for k in (-1, 0, 1): T += auf(m + k * 2.15, 8.3, 1.75, 7.6 + (.55 if k == 0 else 0), Y, 'b')
    for k in (-1, 0, 1): T += ring(m + k * 2.15, 8.3 + 7.6 + (.55 if k == 0 else 0) - .875, .875, 1.12, 13, t0=.18)
    T += auf(.36, 1.7, .72, 6., R) + auf(L - .28, 1.7, .56, 6., R)
    if s < 0: T += [q for t in (fen(m, .1, 1.95, 2.9, 'b', 3, 1, 'tm', 'dim', .1), [{'c': 'mul r:tm', 's': [{'z': False, 'p': [(m - .97, 2.05), (m + .97, 2.05)]}], 'b': .1}]) for q in t]
    T += kachel(m - 1.08, 17.0, .3) + kachel(m + 1.08, 17.0, .3); B.wand((xa, y1), (xb, y1), 0, 18.55, R, [T]); c = (xa + xb) / 2
    for k in (-1, 1): B.stab((c + k * 1.075, y1 + .08, 8.3), (c + k * 1.075, y1 + .08, 14.5), .11, R, 8); B.dreh(c + k * 1.075, y1 + .08, [(14.45, .12), (14.6, .16), (14.95, .27), (15.15, .27)], H, 8); B.kasten(c + k * 1.075 - .16, y1 - .1, 8.2, .32, .34, .22, H)
    B.dreh(c, y1 + .1, [(10.1, .04), (10.5, .2), (10.9, .42), (11.05, .46), (11.2, .46), (11.2, .02)], H, 8); plastik(B, 'figur', c, y1 + .28, 11.2, 2.35, (0, 1), 'dq'); B.prisma([(c - .55, y1 - .1), (c + .55, y1 - .1), (c + .55, y1 + .3), (c + .3, y1 + .72), (c - .3, y1 + .72), (c - .55, y1 + .3)], 13.95, 14.25, H, H, H); [B.kasten(c + x - .12, y1 + y, 14.2, .24, .24, .35, H) for x, y in ((-.42, .05), (.42, .05), (-.2, .42), (.2, .42))]
    if s < 0:       # Portal des Kommunalen Kinos
        G = [(0, 0), (3.6, 0), (3.6, 4.05), (0, 4.05)]; B.loch((c - 1.8, y1 + .17), (c + 1.8, y1 + .17), 0, G, [oeff(1.8, -.1, 2.1, 3.12, 'b')], .27, 'sb')       # bündiger Steinrahmen
        [B.leiste([(c + r * math.cos(t), y1 + .17, 1.95 + r * math.sin(t)) for t in np.linspace(pi, 0, 17)], b, .07, 'sb', (0, 1, 0)) for r, b in ((1.16, .13), (1.42, .16))]; B.leiste([(c - 1.68, y1 + .17, 1.7), (c - 1.68, y1 + .17, 3.93), (c + 1.68, y1 + .17, 3.93), (c + 1.68, y1 + .17, 1.7)], .2, .08, H, (0, 1, 0))
        for i in range(7): B.leiste([(c - 1.2 + .4 * i + .15 * math.cos(t), y1 + .17, 3.52 + .15 * math.sin(t)) for t in np.linspace(pi, 0, 8)], .06, .06, H, (0, 1, 0)); i < 6 and B.kasten(c - 1.04 + .4 * i, y1 + .1, 3.4, .08, .15, .12, H)
        B.kasten(c - 1.8, y1 - .1, 1.55, .72, .36, .16, H); B.kasten(c + 1.08, y1 - .1, 1.55, .72, .36, .16, H); B.kasten(c - 1.05, y1 - .1, 0, 2.1, .62, .1, H); B.kasten(c + 2.1, y1 - .02, 2.6, .2, .14, .75, 'lampe')
    else: B.wand((c - 2.9, y1 + .1), (c - 1.7, y1 + .1), 2.2, 4.6, H, [auf(.6, 2.35, .85, 1.95, 'sb', 'b'), auf(.6, 2.7, .55, .8, 'dq')]); [B.f([(c + v, y1 - .1, 2.2), (c + v, y1 + .1, 2.2), (c + v, y1 + .1, 4.6), (c + v, y1 - .1, 4.6)], H) for v in (-2.9, -1.7)]; B.kasten(c - 3., y1 - .1, 4.55, 1.4, .35, .14, H)
    # Seiten des Eckbaus
    def innen(l): return [auf(l / 2, 0, l, 1.5, K), auf(l / 2, 1.5, l, .16, H), auf(l / 2, 7.7, l, .26, H), auf(l / 2, 7.96, l, 10.2, R)]
    p, q = ((xa, y0), (xa, y1)); B.wand(p, q, 0, 18.55, R, [innen]) if s > 0 else None; B.wand((xb, y1), (xb, y0), 0, 18.55, R, [innen]) if s < 0 else None
    p, q = ((xb, y1), (xb, y0)) if s > 0 else ((xa, y0), (xa, y1)); B.wand(p, q, 0, 18.55, R, [lambda l: [innen(l), schmuck(l, [l / 2 - 2.75, l / 2, l / 2 + 2.75])[1:], [t for u in (l / 2 - 2.7, l / 2 + 2.7) for t in bfen(u, 2.6, 1.3, 3.2, .28)]]])
    xw = 24.4 * s; a, b = ((xb, y0), (xw, y0)) if s > 0 else ((xw, y0), (xa, y0)); B.wand(a, b, 0, 18.55, R, []); zr = 18.5; B.f([(xa + .3, y0 - 2, zr), (xb - .3, y0 - 2, zr), ((xa + xb) / 2, y0 - 2, 20.9)], R)
    for a, b, n in (((xa, y1), (xb, y1), (0, 1)), ((xb, y1), (xb, y0), (1, 0)), ((xa, y0), (xa, y1), (-1, 0))): krone(B, a, b, 18.55, n)
    for x in (xa, xb): knauf(B, x, y1, 18.7); knauf(B, x, y0, 18.7)
    B.sattel(xa + .3, xb - .3, y0 - 2, y1 - .3, 18.5, 20.9, 'hb', .0, False, (0 if s < 0 else 0, 4.1), False)
    kern(B, xa + .8, xb - .8, y0 - 1, y1 - .8, .2, 18.4); B.f([(xa, y0, 18.52), (xb, y0, 18.52), (xb, y1, 18.52), (xa, y1, 18.52)], 'blei')
def mitte(B):       # Mittelbau: große Bogennische mit Marmorarchitektur, darüber Giebel; unten drei offene Bögen und Freitreppe
    y, w = 15.75, 4.9; gz = 18.7; ap = 22.5; L = 2 * w; S = 'sb'; zb, r0, r1 = 16.15, 3.4, 4.02; yn = y - .42; bz = [np.array(q) for q in ()]
    arc = lambda x, z, r, n=17: [(x + r * math.cos(t), z + r * math.sin(t)) for t in np.linspace(pi, 0, n)]
    B.loch((-w, y), (w, y), 7.7, [(0, 0), (L, 0), (L, gz - 7.7), (w, ap - 7.7), (0, gz - 7.7)], [[(w - r1, .05), (w + r1, .05)] + [(w + u, z - 7.7) for u, z in arc(0, zb, r1, 25)[::-1]]], .5, R)
    # Bogenband aus hellen Quadern, bündig, innen Wulst
    for k in range(17):
        a, b = pi - pi * k / 17, pi - pi * (k + 1) / 17; B.platte((0, y + .03, zb), (1, 0, 0), (0, 0, 1), sg.Polygon([(q * math.cos(t), q * math.sin(t)) for q, t in ((r0, a), (r1 + .02, a), (r1 + .02, (a + b) / 2), (r1 + .02, b), (r0, b), (r0, (a + b) / 2))]), S if k % 3 else 'st', 0., (0, 1, 0))
    for s in (-1, 1): B.kasten(s * (r0 + r1 + .02) / 2 - (r1 + .02 - r0) / 2, y - .45, 7.7, r1 + .02 - r0, .48, zb - 7.7, S, S); B.kasten(-r1, yn - .2, 7.6, 2 * r1, .35, .45, S, S); B.kasten(s * (r0 + r1) / 2 - .4, y - .45, zb - .12, .8, .56, .22, H, H, H); B.kasten(s * (r0 + r1) / 2 - .4, y - .45, 7.95, .8, .58, .5, H, H, H)
    B.f([(x, y + .03, z) for x, z in ()], S) if False else None; C = arc(0, zb, r0, 25); [B.f([(p[0], y + .03, p[1]), (q[0], y + .03, q[1]), (q[0], yn - .1, q[1]), (p[0], yn - .1, p[1])], S) for p, q in zip(C, C[1:])]
    B.leiste([(x, y + .03, z) for x, z in arc(0, zb, r0 + .1, 25)], .2, .09, H, (0, 1, 0)); B.leiste([(x, y - .1, z) for x, z in arc(0, zb, r0 - .03, 25)], .1, .12, S, (0, 1, 0))
    # zurückliegende Steinwand mit echten Öffnungen
    U = [(0, 1.62), (-2.2, 1.4), (2.2, 1.4)]; LO = [oeff(4. + u, 8.45 - 7.9, b, 3.65, 'b') for u, b in U]; LZ = [(-.5, .8, 4.35), (.5, .8, 4.35)] + [(s * 2.2 + k * .39, .58, 1.95) for s in (-1, 1) for k in (-1, 1)]; LO += [oeff(4. + u, 13.72 - 7.9, b, h, 'b') for u, b, h in LZ]
    for u, r_, z in ((0, .42, 17.8), (-2.2, .26, 15.55), (2.2, .26, 15.55)): LO.append([(4. + u + r_ * .55 * math.cos(t), z - 7.9 + r_ * .55 * math.sin(t) + r_ * .75) for t in np.linspace(0, 2 * pi, 11)[:-1]]) if u == 0 else None
    B.loch((-4., yn), (4., yn), 7.9, [(.5, 0), (7.5, 0), (7.5, zb - 7.9)] + [(4. + x, z - 7.9) for x, z in arc(0, zb, 3.5, 25)[::-1]] + [(.5, zb - 7.9)], LO, .3, S)
    B.wand((-3.5, yn - .28), (3.5, yn - .28), 8., 13.2, S, [fen(3.5 + u, 8.35, b + .16, 3.85, 'b', 3, 5, 'tm', 'hi', .05) for u, b in U])
    B.f([(-3.3, yn - .27, 13.3), (3.3, yn - .27, 13.3), (3.3, yn - .27, 16.4), (1.4, yn - .27, 19.2), (-1.4, yn - .27, 19.2), (-3.3, yn - .27, 16.4)], 'wsl')       # Glasfläche der Festetage, abends türkis (Foto)
    for u, b, h in LZ:       # Eisensprossen
        for q in (-.17, .17) if b > .7 else (0,): B.stab((u + q * b * 1.2, yn - .2, 13.7), (u + q * b * 1.2, yn - .2, 13.72 + h), .018, 'tm', 4)
        for z in np.arange(14.3, 13.6 + h, .62): B.stab((u - b / 2, yn - .2, z), (u + b / 2, yn - .2, z), .02 if round((z - 14.3) / .62) % 2 else .034, 'tm', 4)
    for x in (-3.22, -1.13, 1.13, 3.22):       # hohe Säulchen durch beide Geschosse
        zt = 15.55; B.dreh(x, yn + .13, [(8.05, .2), (8.4, .2), (8.45, .12), (zt - .3, .11), (zt - .25, .15), (zt, .23)], S, 10); B.kasten(x - .25, yn - .05, zt, .5, .42, .16, H, H, H)
        for k in (-1, 1): abs(x + k * .3) < 3.3 and B.dreh(x + k * .27, yn + .08, [(8.05, .13), (8.35, .13), (8.4, .075), (10.95, .07), (11., .1), (11.2, .15)], S, 8)
    for u, b in U: B.leiste([(x, yn, z) for x, z in arc(u, 12.1 - b / 2, b / 2 + .1)], .12, .07, S, (0, 1, 0)); B.leiste([(x, yn, z) for x, z in arc(u, 12.1 - b / 2, b / 2 + .27)], .1, .12, H, (0, 1, 0))
    for x0, x1 in ((-3.0, -1.36), (-.9, .9), (1.36, 3.0)):       # Rautenfelder zwischen den Geschossen
        G = sg.box(x0, 12.62, x1, 13.42); B.leiste([(x0, yn, 12.58), (x1, yn, 12.58), (x1, yn, 13.44), (x0, yn, 13.44)], .07, .06, H, (0, 1, 0), True)
        for k in (-1, 1):
            for c in np.arange(-3, 3, .27):
                g = G.intersection(sg.LineString([((x0 + x1) / 2 + c - k * 1.2, 13.02 - 1.2), ((x0 + x1) / 2 + c + k * 1.2, 13.02 + 1.2)]))
                if g.geom_type == 'LineString' and g.length > .1: B.leiste([(p[0], yn, p[1]) for p in g.coords], .05, .035 + .012 * k, H, (0, 1, 0))
    B.kasten(-3.35, yn - .05, 13.5, 6.7, .24, .17, H, H, H)
    for u, r_, z in ((0, 1.16, 17.55), (-2.2, 1.02, 15.72), (2.2, 1.02, 15.72)):       # Überfangbögen
        for q, b, e in ((r_, .16, .16), (r_ - .16, .1, .08)): B.leiste([(u - q, yn, 15.71)] * (z > 16) + [(x, yn, v) for x, v in arc(u, z, q)] + [(u + q, yn, 15.71)] * (z > 16), b, e, S, (0, 1, 0))
    for u, z0, z1, r_ in ((0, 13.67, 17.55, .06), (-2.2, 13.67, 15.3, .05), (2.2, 13.67, 15.3, .05)): B.dreh(u, yn + .06, [(z0, r_ * 1.8), (z0 + .2, r_ * 1.8), (z0 + .24, r_), (z1 - .3, r_), (z1 - .25, r_ * 1.5), (z1, r_ * 2.4)], S, 8)
    for u, b, h in LZ: B.leiste([(x, yn, v) for x, v in arc(u, 13.72 + h - b / 2, b / 2 + .07, 11)], .09, .06, H, (0, 1, 0))
    for s in (-1, 1): bild(B, 'm', s * 2.05, yn - .06, 16.86, 1.5, s)       # Musen in den Zwickeln
    T = [auf(w, 7.72, L, .3, H), kachel(w, 21.15, .36)]; B.kasten(-w, y - .3, 7.55, L, .5, .3, H)
    B.wand((-.45, y + .02), (.45, y + .02), 20.75, 21.6, R, [kachel(.45, 21.17, .33)])
    # Kamm auf den Giebelschrägen
    for k in (-1, 1):
        A, E = np.array((k * w, gz)), np.array((0, ap)); n = 9; d = (E - A) / n; B.prisma([(0, 0)], 0, 0, H) if False else None
        o, t = np.array([d[0], d[1]]) / np.linalg.norm(d), None; q = np.array([-o[1], o[0]]) * (1 if k < 0 else -1); q = q if q[1] > 0 else -q
        F = lambda p, v: (p[0], v, p[1])
        P0, P1 = A - o * .1, E + o * .05; Z = [(P0 + q * a, P1 + q * a) for a in (-.35, .06, .2)]
        for (a0, a1), (b0, b1), v in ((Z[0], Z[1], .2), (Z[1], Z[2], .42)): B.f([F(a0, y + v), F(a1, y + v), F(b1, y + v), F(b0, y + v)], H); B.f([F(b0, y + v), F(b1, y + v), F(b1, y - .5), F(b0, y - .5)], H); B.f([F(a0, y + v), F(a1, y + v), F(a1, y - .1), F(a0, y - .1)], H)
        B.f([F(Z[0][0], y - .5), F(Z[0][1], y - .5), F(Z[2][1], y - .5), F(Z[2][0], y - .5)], H)
        l = np.linalg.norm(E - A); u_ = o if k < 0 else -o; s0 = A if k < 0 else E; kamm(B, (*(s0 + q * .18)[:1], y + .3, (s0 + q * .18)[1]), (u_[0], 0, u_[1]), (q[0], 0, q[1]), (0, 1, 0), l)
        for i in range(int(l / .3)): m = A + (E - A) * (i + .5) / int(l / .3) - q * .43; C = [m + o * v + q * e for v, e in ((-.07, -.09), (.07, -.09), (.07, .09), (-.07, .09))]; B.f([F(c, y + .13) for c in C], H); [B.f([F(C[g], y + .13), F(C[(g + 1) % 4], y + .13), F(C[(g + 1) % 4], y - .02), F(C[g], y - .02)], H) for g in range(4)]
    knauf(B, 0, y + .05, ap + .3, .2, 1.45)
    for k in (-1, 1):       # Rundpfeiler mit Figuren
        x = k * 5.45; B.dreh(x, y + .35, [(0, .85), (1.5, .85), (1.7, .7), (7.6, .7), (7.75, .85), (8., .85), (8.1, .55), (17.6, .55), (17.8, .62), (18.2, .85), (18.5, .88)], R, 14); B.dreh(x, y + .35, [(0, .88), (1.55, .88), (1.72, .74), (1.72, .5)], K, 14); [B.dreh(x, y + .35, [(z, .5), (z, e), (z + h, e), (z + h, .5)], H, 14) for z, h, e in ((7.6, .3, .92), (13.0, .22, .66), (17.7, .85, .92))]; B.dreh(x, y + .35, [(18.45, .86), (18.5, .92), (18.7, .92), (18.76, .6), (19.7, .58), (19.76, .76), (19.95, .76), (20.02, .52), (20.3, .4), (20.42, .18), (20.6, .22), (20.75, .16), (20.85, .02)], H, 12)
        B.dreh(x, y + 1.05, [(8., .1), (8.5, .36), (8.75, .42), (8.75, .02)], H, 8); plastik(B, 'figur', x, y + 1.05, 8.75, 2.3, (0, 1), 'dq'); B.dreh(x, y + 1., [(11.4, .02), (11.4, .5), (11.65, .5), (12.3, .06)], H, 6); B.kasten(x - .14, y + .5, 11.35, .28, .5, .3, H)
        B.kasten(min(k * 4.7, k * 6.), 14.3, 0, 1.3, 1.25, 18.5, R, 'blei'); B.f([(k * w, y - 1., 0), (k * w, y + .1, 0), (k * w, y + .1, gz), (k * w, y - 1., gz)], R)
    # Portal: drei Bogentüren im Licht, Säulen, Inschrift, Freitreppe zwischen Löwen
    B.loch((-w, y), (w, y), 0, [(0, 0), (L, 0), (L, 7.6), (0, 7.6)], [oeff(w + k * 2.35, 1.85, 1.8, 4.75, 'b') for k in (-1, 0, 1)], .8, S)
    for k in (-1, 0, 1): c = k * 2.35; [B.leiste([(c + r * math.cos(t), y, 5.7 + r * math.sin(t)) for t in np.linspace(pi, 0, 13)], .13, .08, H, (0, 1, 0)) for r in (1.0, 1.24)]; B.wand((c - 1.1, y - .78), (c + 1.1, y - .78), 1.5, 7.2, S, [fen(1.1, 1.87, 1.9, 4.75, 'b', 2, 1, 'tm', 'hi', .1), {'c': 'mul r:tm', 's': [{'z': False, 'p': [(.15, 4.55), (2.05, 4.55)]}], 'b': .1}])
    for x in (-3.55, -1.175, 1.175, 3.55): B.kasten(x - .28, y - .1, 1.85, .56, .5, .3, H); B.dreh(x, y + .14, [(2.1, .24), (2.3, .18), (5.05, .17), (5.15, .23), (5.5, .32)], H, 10); B.kasten(x - .34, y - .1, 5.48, .68, .56, .18, H)
    B.schrift((0, y + .01, 7.02), (0, 1), .3, 'KUENSTLERHAUS · DER · STADT · HANNOVER', 'gold', 0., 'sans', .05, False)
    n = 11; B.kasten(-3.7, y - .1, 0, 7.4, 1.15, 1.85, 'dh', 'st'); [B.kasten(-3.74, y + 1.03 + .3 * i, 0, 7.48, .32, 1.85 - 1.85 / (n + 1) * (i + 1), 'dh', 'st') for i in range(n)]
    for k in (-1, 1): x = k * 4.3; B.kasten(x - .6, y - .1, 0, 1.2, 3.3, 2.25, K); B.kasten(x - .7, y - .1, 2.2, 1.4, 3.4, .2, H); bild(B, 'l', x, y + 1.62, 2.38, 2.35)
    [B.kasten(k * w - .15, -.45, 18.5, .3, 11.5, .42, 'blei', 'blei', 'blei') for k in (-1, 1)]; B.sattel(-w + .1, w - .1, -.4, y - .52, gz + .1, 22.3, 'hb', .0, False, (0, 0), False); B.giebel((w, -.3), (-w, -.3), 15.5, gz, 22.34, R, [[t for u in (w - 1.4, w + 1.4) for t in bfen(u, 17., 1., 2.2, .2)]]); [B.wand(p, q, 15.8, gz + .15, R, []) for p, q in (((w, 11.), (w, -.3)), ((-w, -.3), (-w, 11.)))]; kern(B, -w + .9, w - .9, .3, y - 1.7, .2, 18.6)
def bau(B):
    y = 14.95; us = [7.35 + 2.62 * i for i in range(4)]
    for s in (1, -1):
        U = [s * u for u in us][::s]; a, b = (5.9, 17.05) if s > 0 else (-17.05, -5.9); arkade(B, a, b, y, U); B.wand((a, y), (b, y), 7.6, 18.55, R, [schmuck(b - a, [u - a for u in U], lit='hi')]); B.kasten(a, y - .2, 7.62, b - a, .42, .26, H); krone(B, (a, y), (b, y), 18.55, (0, 1)); [B.dreh(s * (u + 1.31), y + .1, [(8.1, .16), (8.4, .11), (15.4, .11), (15.55, .17), (15.85, .24)], R, 8) for u in us[:-1]]
    B.sattel(-24.8, 24.8, 9.6, y - .2, 18.45, 20.7, 'hb', 0., True, (0, 0), False); kern(B, -17.6, 17.6, 9.9, y - 1.6, .2, 18.4); B.f([(-24.8, 9.4, 18.42), (24.8, 9.4, 18.42), (24.8, y, 18.42), (-24.8, y, 18.42)], 'blei')
    mitte(B); [fluegel(B, s) for s in (1, -1)]
    # rückwärtige Bauteile
    def ziegel(n, og=True): return lambda L: [auf(L / 2, 0, L, 1.2, K), auf(L / 2, 7.7, L, .2, H)] + [t for i in range(n) for u in [L * (i + .5) / n] for t in bfen(u, 2.4, 1.25, 3.2, .24) + (bfen(u, 9., 1.25, 3.2, .24) + bfen(u, 14., 1., 2., .2) if og else [])]
    B.sattel(14.75, 24.65, -18.25, 12.4, 18.45, 21., 'hb', .0, False, (0, 0), False); x = 24.6; B.wand((x, 8.5), (x, -18.5), 0, 18.5, R, [ziegel(9)]); B.giebel((x, -18.5), (14.8, -18.5), 0, 18.5, 21., R, [ziegel(3)]); B.wand((14.8, -18.5), (14.8, 10.), 0, 18.5, R, [ziegel(8)]); krone(B, (x, 8.5), (x, -18.5), 18.5, (1, 0)); B.f([(14.8, -18.5, 18.42), (x, -18.5, 18.42), (x, 9., 18.42), (14.8, 9., 18.42)], 'blei'); kern(B, 15.6, x - .8, -17.7, 9., .2, 18.3); B.kasten(14.5, -18.5, 18.36, .4, 28., .2, H); [B.kasten(19.7 + a - .5, b - .5, 19., 1., 1., 2.8, 'bk', H) for a, b in ((2.4, -1.), (-2.6, -9.), (1., 7.))]
    B.wand((-24.7, -9.3), (-24.7, 8.5), 0, 18.1, R, [ziegel(6)]); B.wand((-14.6, -9.3), (-24.7, -9.3), 0, 18.1, R, [ziegel(3)]); B.wand((-14.6, 9.), (-14.6, -9.3), 13., 18.1, R, []); krone(B, (-24.7, -9.3), (-24.7, 8.5), 18.1, (-1, 0)); kern(B, -23.9, -15.4, -8.5, 9., .2, 17.8); B.f([(-24.7, -9.3, 18.05), (-14.6, -9.3, 18.05), (-14.6, 9.6, 18.05), (-24.7, 9.6, 18.05)], 'blei')
    def glas(x0, x1, y0, y1, z0, z1, längs=False):       # Glasdach mit Sprossen
        m = (x0 + x1) / 2; P = [((x0, z0), (m, z1)), ((m, z1), (x1, z0))]
        for (a, za), (b, zb) in P: B.f([(a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za)], 'glm', .3); n = int((y1 - y0) / 1.1); [B.leiste([(a, y0 + (y1 - y0) * i / n, za + .02), (b, y0 + (y1 - y0) * i / n, zb + .02)], .07, .06, 'tm', (za - zb, 0, abs(b - a)) if b > a else (0, 0, 1)) for i in range(n + 1)]; [B.leiste([(a + (b - a) * f, y0, za + (zb - za) * f + .03), (a + (b - a) * f, y1, za + (zb - za) * f + .03)], .06, .06, 'tm') for f in (.33, .66)]
        for v in (y0, y1): B.f([(x0, v, z0), (x1, v, z0), (m, v, z1)], 'glm')
        B.leiste([(m, y0, z1 + .02), (m, y1, z1 + .02)], .25, .1, 'blei')
    glas(-23.6, -16.2, -8., 8.2, 18.1, 19.1)
    B.wand((14.8, -9.3), (-14.6, -9.3), 0, 13.7, R, [ziegel(9, False), lambda L: [t for i in range(9) for t in bfen(L * (i + .5) / 9, 9., 1.25, 3., .24)]]); kern(B, -14.2, 14.4, -8.7, .5, .2, 13.4)
    B.f([(-14.6, -9.3, 13.72), (14.8, -9.3, 13.72), (14.8, -8.6, 13.72), (-14.6, -8.6, 13.72)], 'blei'); B.kasten(-14.7, -9.45, 13.45, 29.6, .9, .3, 'blei', 'blei', 'blei'); B.f([(-14.6, -8.6, 13.7), (14.8, -8.6, 13.7), (14.8, -.2, 15.9), (-14.6, -.2, 15.9)], 'glm', .3); [B.leiste([(-14.6 + 29.4 * i / 20, -8.6, 13.72), (-14.6 + 29.4 * i / 20, -.2, 15.92)], .08, .07, 'tm', (0, -.25, 1)) for i in range(21)]; [B.leiste([(-14.6, -8.6 + 8.4 * f, 13.72 + 2.2 * f), (14.8, -8.6 + 8.4 * f, 13.72 + 2.2 * f)], .07, .07, 'tm', (0, -.25, 1)) for f in (0, .33, .66, 1)]
    B.f([(-14.7, -.3, 15.9), (14.9, -.3, 15.9), (14.9, 10., 16.4), (-14.7, 10., 16.4)], 'rf'); B.wand((17., 9.5), (-17., 9.5), 15.8, 18.5, R, []); kern(B, -14.2, 14.4, .4, 9.2, .2, 15.7)
    for a in (-13.4, 8.4): glas(a, a + 4., 1., 8.4, 16.6, 17.8); B.kasten(a - .1, .9, 15.8, 4.2, 7.6, .85, 'blei')
    B.prisma([(-24.7, -18.1), (-14.6, -18.1), (-14.6, -9.), (-24.7, -9.)], 8., 8.4, H, 'rf', H); q = [(-14.6, -9.1), (-14.6, -18.1), (-24.7, -18.1), (-24.7, -9.1)]; B.zug(q, 0, 8.1, R, lambda i, L: [auf(L / 2, 0, L, 1.2, K), [t for j in range(3) for t in bfen(L * (j + .5) / 3, 2.4, 1.25, 3.2, .24)]], False); kern(B, -24., -15.3, -17.4, -9.8, .2, 7.9)
    B.f([(-17., 15.1, .03), (17., 15.1, .03), (17., 20.4, .03), (-17., 20.4, .03)], 'pave')
