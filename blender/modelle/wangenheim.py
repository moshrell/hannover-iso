# Wangenheim-Palais (Laves, 1832): Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -2.1
def versatz(pts, e, zu):       # Grundriss-Zug parallel nach außen (rechts der Laufrichtung Westen → Süden → Osten → Norden), Ecken auf Gehrung
    n = len(pts); r = []
    for i in range(n):
        N = []
        for a, b in ((i - 1, i), (i, i + 1)):
            if not zu and (a < 0 or b >= n): continue
            d = np.array(pts[b % n], float) - pts[a % n]; d /= np.linalg.norm(d); N.append(np.array([-d[1], d[0]]))
        m = N[0] if len(N) < 2 else (N[0] + N[1]) / (1 + N[0] @ N[1]); r.append(tuple(np.array(pts[i], float) + m * e))
    return r
def kranz(B, pts, prof, mat, zu=True, deckel=True):       # Gesims mit Gehrung: prof [(Ausladung, z)…] von unten nach oben; oben bis zur Wand geschlossen
    n = len(pts); R = [versatz(pts, e, zu) for e, z in prof]; k = n if zu else n - 1
    for (A, (_, za)), (C, (_, zb)) in zip(zip(R, prof), list(zip(R, prof))[1:]):
        for i in range(k): j = (i + 1) % n; B.f([(*A[i], za), (*A[j], za), (*C[j], zb), (*C[i], zb)], mat)
    if not zu:
        for i in (0, -1): B.f([(*r[i], z) for r, (_, z) in zip(R, prof)] + [(*pts[i], prof[-1][1])], mat)
def saeule_k(B, x, y, z0, z1, r, mat, ion=False, quer=False):       # kannelierte Säule: Plinthe, Wulst, Schaft mit 16 Kanneluren und Schwellung, Kapitell (dorisch oder ionisch mit Voluten)
    B.kasten(x - r * 1.35, y - r * 1.35, z0, r * 2.7, r * 2.7, r * .45, mat); B.dreh(x, y, [(z0 + r * .45, r * 1.3), (z0 + r * .7, r * 1.3), (z0 + r * .85, r * 1.1)], mat, 12); za, zb, n = z0 + r * .8, z1 - r * (1.05 if ion else .95), 16
    Z = [(za, 1.), (za + (zb - za) * .4, .98), (zb, .84)]; R = [[(x + r * f * q * math.cos(a), y + r * f * q * math.sin(a), z) for i in range(n) for a, q in ((2 * pi * i / n, 1.), (2 * pi * (i + .3) / n, .91), (2 * pi * (i + .7) / n, .91))] for z, f in Z]
    for A, C in zip(R, R[1:]):
        for i in range(3 * n): j = (i + 1) % (3 * n); B.f([A[i], A[j], C[j], C[i]], mat)
    B.dreh(x, y, [(zb - .02, r * .86), (zb + r * .15, r * .92), (zb + r * .2, r * .86), (zb + r * .5, r * (1.05 if ion else 1.3)), (z1 - r * .3, r * (1.05 if ion else 1.36))], mat, 12); B.kasten(x - r * 1.4, y - r * 1.4, z1 - r * .34, r * 2.8, r * 2.8, r * .36, mat)
    if ion:
        for k in (-1, 1): c = (0, k * r * 1.12) if quer else (k * r * 1.12, 0); e = (r * 1.1, 0) if quer else (0, r * 1.1); B.stab((x + c[0] - e[0], y + c[1] - e[1], z1 - r * .72), (x + c[0] + e[0], y + c[1] + e[1], z1 - r * .72), r * .38, mat, 10); [B.f([(x + c[0] + v * e[0] + (0 if quer else r * .38 * math.cos(a)), y + c[1] + v * e[1] + (r * .38 * math.cos(a) if quer else 0), z1 - r * .72 + r * .38 * math.sin(a)) for a in np.linspace(0, 2 * pi, 11)[:-1]], mat) for v in (-1, 1)]
def silhouette(B, x, y, z, P, d, mat, u=(1, 0)):       # flache Plastik aus Umriss: Mitte (x, y), Fuß z, Dicke d, Richtung u
    u = np.array(u, float); m = np.array([-u[1], u[0]]); c = np.array([x, y]) + m * d / 2; B.loch(c - u * 5, c + u * 5, z, [(5 + a, b) for a, b in P], [], d, mat)
def kern(B, x0, x1, y0, y1, z0, z1):       # lichtdichter Kern hinter den Fenstern: sonst leuchten ihre Rückseiten die Wände von innen an und das Einbrennen hält die Innenseite für außen (dunkle Felder)
    Q = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]
    for i in range(4): a, b = Q[i], Q[(i + 1) % 4]; B.net.face([B.T(p) for p in ((*a, z0), (*b, z0), (*b, z1), (*a, z1))], 'dark')
    for z in (z0, z1): B.net.face([B.T((*p, z)) for p in Q], 'dark')
def palmetten(B, P, z, ab=.36, pf=2.1):       # Geländer: dunkles Gusseisen mit vergoldeten Palmetten zwischen Pfosten
    BL = [(-.15, .05), (.15, .05), (.17, .12), (.05, .2), (.04, .3)] + [(r * math.cos(a) * .92, .5 + r * math.sin(a) * 1.12) for i in range(15) for a in [-.45 + (pi + .9) * i / 14] for r in [(.175 if i % 2 else .115) + .05 * math.sin(max(0, a))]] + [(-.04, .3), (-.05, .2), (-.17, .12)]
    pf_ = lambda x, y: (B.kasten(x - .07, y - .07, z - .02, .14, .14, 1.02, 'brd'), B.dreh(x, y, [(z + .98, .02), (z + .99, .1), (z + 1.04, .1), (z + 1.16, .001)], 'brd', 4)); weg = 1e9
    for i, (a, b) in enumerate(zip(P, P[1:])):
        L = math.dist(a, b); a, b = np.array(a, float), np.array(b, float); u = (b - a) / L; n = np.array([-u[1], u[0]]); k = max(1, round(L / ab))
        for v, h in ((.03, .05), (.84, .04), (.95, .07)): B.leiste([(*a, z + v), (*b, z + v)], .08, h, 'brd')
        if weg + L > pf: pf_(*a); weg = 0.
        weg += L; m = round(L / pf)
        for j in range(1, m): pf_(*(a + u * L * j / m))
        for j in range(k):
            c = a + u * L * (j + .5) / k; B.platte((*(c + n * .02), z + .05), (*u, 0), (0, 0, 1), sg.Polygon(BL), 'gold', n=(*n, 0)); B.platte((*(c - n * .02), z + .05), (*u, 0), (0, 0, 1), sg.Polygon(BL), 'gold', n=(*-n, 0)); e = a + u * L * j / k; B.stab((*e, z), (*e, z + .95), .016, 'brd', 4)
    pf_(*P[-1])
def spitze(B, a, m, b, w, h, mat, n):       # Giebelleiste aus zwei Stücken, am First überlappend mit 2 cm Versatz (keine deckungsgleichen Flächen)
    for i, q in enumerate((a, b)): q, k = np.array(q, float), np.array(m, float); d = (k - q) / np.linalg.norm(k - q); B.leiste([tuple(q), tuple(k + d * w * .5 * abs(d[2]) / abs(d[0]))], w, h - .02 * i, mat, n)
def ranke(B, x, y, z, w, h):       # Relieffeld mit Ranken vor der Wand (y = Vorderfläche)
    pt = lambda P: B.leiste([(a, y, b) for a, b in P], .055, .05, 'st', (0, 1, 0))
    B.leiste([(x - w / 2, y, z), (x + w / 2, y, z), (x + w / 2, y, z + h), (x - w / 2, y, z + h)], .07, .05, 'st', (0, 1, 0), True)
    for s in (-1, 1):
        for k, q in ((.3, 1), (.72, -1)): pt([(x + s * (w * .5 * k + r * math.cos(a) * h * .34), z + h / 2 + q * r * math.sin(a) * h * .36) for a, r in zip(np.linspace(0, 2.9 * pi, 13), np.linspace(1., .15, 13))])
    B.dreh(x, y + .01, [(z + h * .2, .02), (z + h * .32, .09), (z + h * .6, .11), (z + h * .8, .03)], 'st', 8)
def muscheln(B, a, b, y, z, h):       # Fries am Mittelbau: Muscheln und Ranken im Wechsel
    n = 25; e = (b - a) / n; L = lambda P, w=.05: B.leiste([(*p[:1], y, p[1]) for p in P], w, .06, 'st', (0, 1, 0))
    for i in range(n):
        u = a + e * (i + .5)
        if i % 2: L([(u + e * .4 * math.cos(t), z + .06 + (h - .1) * math.sin(t) ** .8) for t in np.linspace(0, pi, 9)], .07); [L([(u + .04 * math.cos(t), z + .06), (u + e * .34 * math.cos(t), z + .06 + (h - .16) * math.sin(t))]) for t in np.linspace(.3, pi - .3, 6)]; L([(u - e * .36, z + .04), (u + e * .36, z + .04)], .08)
        else: L([(u, z + .02), (u, z + h)]); [L([(u + s * (e * .2 + r * e * .17 * math.cos(t)), z + h * v + r * h * .2 * math.sin(t)) for t, r in zip(np.linspace(pi, 3.6 * pi, 8), np.linspace(1, .3, 8))]) for s in (-1, 1) for v in (.27, .74)]
def bau(B):
    D, H, G = 'hrw', 'st', 'sd'; X, y0, y1 = 25.4, -9.4, 9.; zt, zf = 16.4, 21.2; x0 = -25.8; F = 'ws'; c = -.2; p0, p1 = c - 8.75, c + 8.75; yp = y1 + .35; yr, r0, r1 = -10.4, -7., 6.6
    # Erdgeschoss ohne Gewände in gefugtem Putz, Hauptgeschoss mit Sandsteinrahmen und gerader Verdachung, darüber glatte Fenster mit Sohlbank (Foto 2005)
    eg = lambda u, w=1.6, l=None: fen(u, 2.14, w, 2.6, 'r', 2, 3, F, l)
    og = lambda u, w=1.6, ver=True: [*auf(u, 6.95, w + .74, 3.5, H), *fen(u, 7.1, w, 2.95, 'r', 2, 4, F), *(auf(u, 10.42, w + 1.0, .22, H) if ver else [])]
    zo = lambda u, w=1.5: [*fen(u, 12.1, w, 2.1, 'r', 2, 3, F), *auf(u, 11.86, w + .4, .22, H)]
    fug = lambda L, lo: fugen((2.62, 3.12, 3.62, 4.12, 4.62), L, [(u, w + .04) for u, w in lo])
    def fluegel(us): return lambda L: fug(L, [(u, 1.6) for u in us]) + [q for u in us for g in (eg, og, zo) for q in g(u)]
    AX = [2.55 + i * 4.05 for i in range(4)]; mi = [8.75 + k * 3.25 for k in (-2, -1, 0, 1, 2)]; tb, th = 1.95, 4.4
    B.wand((x0, y1), (p0, y1), 0, zt, D, [fluegel(AX)]); LO = X - p1; B.wand((p1, y1), (X, y1), 0, zt, D, [fluegel([LO - u for u in AX])]); B.wand((p0, y1 - .1), (p0, yp), 0, zt, D); B.wand((p1, yp), (p1, y1 - .1), 0, zt, D)
    W = [(0, 0), (17.5, 0), (17.5, zt)] + [(8.75 + x, zt - z) for x, z in ((tb / 2, 0), (tb / 2, th), (-tb / 2, th), (-tb / 2, 0))] + [(0, zt)]
    B.wand((p0, yp), (p1, yp), 0, zt, D, [q for u in mi for q in og(u, 1.55, False) + zo(u, 1.45)] + [q for u in mi if abs(u - 8.75) > 1 for q in auf(u, 1.9, 2.15, 3.12, H) + eg(u, 1.55, 'hi')] + [q for s in (-1, 1) for q in auf(8.75 + s * (tb / 2 + .19), .5, .38, th - .1, H)] + auf(8.75, th, tb + .76, .42, H) + auf(8.75, th + .42, tb + 1., .16, H), W)
    # Portal: tiefe Laibung, zweiflüglige Eichentür mit Rosettenfüllungen, Oberlicht
    yt = yp - .7
    for s in (-1, 1): x = c + s * tb / 2; B.f([(x, yp + .05, 0), (x, yt - .05, 0), (x, yt - .05, th), (x, yp + .05, th)][::s], H)
    B.f([(c - tb / 2, yp + .05, th), (c + tb / 2, yp + .05, th), (c + tb / 2, yt - .05, th), (c - tb / 2, yt - .05, th)], H); m = tb / 2 + .1; t = []
    for s in (-1, 1):
        for z, h in ((.88, .62), (1.62, .98), (2.72, .62)): u = m + s * .47; t += auf(u, z, .72, h, 'holz') + auf(u, z + .1, .52, h - .2, 'holz') + auf(u, z + h / 2 - .15, .3, .3, 'holz', 'o') + lin([(u - .3, z + .06), (u + .3, z + .06), (u + .3, z + h - .06), (u - .3, z + h - .06)], True)
        t += auf(m + s * .1, 1.9, .07, .16, 'gold', 'o')
    B.wand((c - m, yt), (c + m, yt), 0, th + .1, 'holz', lin([(m, .7), (m, 3.42)]) + t + auf(m, 3.44, tb, .14, 'holz') + fen(m, 3.64, tb - .16, .7, 'r', 4, 1, 'holz', 'hi')); B.kasten(c - tb / 2 - .02, yt - .1, .5, tb + .04, .85, .2, H)
    # Rückseite: Ostflügel vier, Westflügel fünf Achsen, Mittelbau mit großem Treppenhausfenster
    B.wand((X, y0), (r1, y0), 0, zt, D, [fluegel([2.5 + 4.2 * i for i in range(4)])]); B.wand((r0, y0), (x0, y0), 0, zt, D, [fluegel([1.75 + 3.72 * i for i in range(5)])])
    B.wand((r1, yr), (r0, yr), 0, zt, D, [lambda L: fug(L, [(L / 2 - 4.7, 1.5), (L / 2 + 4.7, 1.5)]) + [q for u in (L / 2 - 4.7, L / 2 + 4.7) for q in eg(u, 1.5) + og(u, 1.5) + zo(u, 1.4)] + auf(L / 2, 8.1, 4.1, 5.95, H) + fen(L / 2, 8.35, 3.5, 5.45, 'r', 5, 5, 'dark', 'hi')]); [B.wand(p, q, 0, zt, D) for p, q in (((r1, y0 + .1), (r1, yr)), ((r0, yr), (r0, y0 + .1)))]
    B.wand((X, y1), (X, y0), 0, zt, D, [fluegel([3. + i * 4.13 for i in range(4)])])
    B.wand((x0, y0), (x0, y1), 0, zt, D, [lambda L: fug(L, [(1.75, 1.5), (L / 2, 8.8), (L - 1.75, 1.5)]) + [q for u in (1.75, L - 1.75) for q in eg(u, 1.5) + og(u, 1.45)] + [q for u in (3.1, L / 2, L - 3.1) for q in zo(u)]])
    # umlaufend mit Gehrung: Sandsteinsockel, breites Geschossband, Friesstreifen, Hauptgesims
    E = [(x0, y1), (p0, y1), (p0, yp), (p1, yp), (p1, y1), (X, y1), (X, y0), (r1, y0), (r1, yr), (r0, yr), (r0, y0), (x0, y0)]
    tq = tb / 2 + .37; S = [(c + tq, yp)] + E[3:] + E[:3] + [(c - tq, yp)]; kranz(B, S, [(.16, -.02), (.16, .5), (.1, .54), (.1, 1.84), (.17, 1.88), (.17, 2.04), (0, 2.1)], H, False)
    kranz(B, E, [(0, 5.12), (.07, 5.16), (.07, 5.9), (.17, 5.98), (.25, 6.06), (.25, 6.24), (.07, 6.32), (.07, 6.82), (0, 6.9)], H)
    kranz(B, E, [(0, 14.6), (.12, 14.66), (.12, 14.8), (.05, 14.84), (.05, zt - .8), (.14, zt - .78), (.14, zt - .72)], H)
    kranz(B, E, [(0, zt - .78), (.16, zt - .74), (.16, zt - .6), (.26, zt - .56), (.26, zt - .16), (.82, zt - .16), (.82, zt - .02), (.95, zt + .02), (.95, zt + .06), (-.6, zt + .42)], G)
    for a, b in zip(E, E[1:] + E[:1]):
        a, b = np.array(a), np.array(b); L = math.dist(a, b); u = (b - a) / L; n = np.array([-u[1], u[0]]); k = int(L / .62)
        for j in range(k): q = a + u * L * (j + .5) / k + n * .2; B.prisma([tuple(q - u * .13), tuple(q + u * .13), tuple(q + u * .13 + n * .55), tuple(q - u * .13 + n * .55)], zt - .42, zt - .14, G, G, G)
    muscheln(B, p0 + .1, p1 - .1, yp + .05, 14.86, .7)
    for u in AX:      # Kellerfenster mit Gittern im Sockel
        for a, n in (((x0 + u, y1), 1), ((X - u, y1), 1), ((X - u, y0), -1), ((x0 + u, y0), -1)): x, y = a; y += n * .13; d = .62 * n; B.wand((x - d, y), (x + d, y), .62, 1.22, H, auf(.62, .7, 1., .44, 'dark') + [q for v in np.linspace(.2, 1.04, 7) for q in auf(v, .7, .035, .44, 'brd')])
    for x, y, n in ((x0 + .3, y1, 1), (p0 - .25, y1, 1), (p1 + .25, y1, 1), (X - .3, y1, 1), (r0 - .3, y0, -1), (r1 + .3, y0, -1)): B.stab((x, y + n * .33, 0), (x, y + n * .33, zt - .14), .07, 'kb', 8); [B.kasten(x - .1, y + (n * .1 if n > 0 else -.42), z, .2, .32, .07, 'kb', None, 'kb') for z in (3.4, 8.6, 13.)]
    B.sattel(x0, X, y0, y1, zt + .5, zf + .1, 'hb', 1., True, (9.6, 9.6)); [B.kasten(x - .17, y - .17, zt - .24, .34, .34, .3, 'blei', None, 'blei') for x in (x0 - .9, X + .9) for y in (y0 - .9, y1 + .9)]
    # Dreiecksgiebel vorn und hinten
    for s, y, w, h, cx in ((1, yp, 8.75, 3.4, c), (-1, yr, 6.8, 2.7, (r0 + r1) / 2)):
        a, b = (cx - s * w, y), (cx + s * w, y); n = (0, s, 0); B.wand(a, b, zt, zt + h + .3, D, [], [(0, h + .3), (w, .05), (2 * w, h + .3)]); e = w + .9; fz = h / w; ap = zt + .3 + h
        spitze(B, (cx - e, y - s * .05, ap - fz * e), (cx, y - s * .05, ap), (cx + e, y - s * .05, ap - fz * e), .62, .85, G, n); spitze(B, (cx - e, y, ap - fz * e + .26), (cx, y, ap + .26), (cx + e, y, ap - fz * e + .26), .2, .98, G, n)
        tief = (h + .4) / ((zf - zt - .4) / 9.2) + 1.6; [B.f([(cx + k * (e + .05), y + s * 1., ap - fz * e + .38), (cx, y + s * 1., ap + .4), (cx, y - s * tief, ap + .4), (cx + k * (e + .05), y - s * .6, ap - fz * e + .38)], 'hb') for k in (-1, 1)]; B.leiste([(cx, y + s * 1., ap + .4), (cx, y - s * tief, ap + .4)], .34, .1, 'hb')
        B.f([(cx + s * a, y + s * .99, ap + b) for a, b in ((-1.2, .16 - fz * 1.2), (0, .16), (1.2, .16 - fz * 1.2), (1.2, .4 - fz * 1.2), (0, .41), (-1.2, .4 - fz * 1.2))], G); B.kasten(cx - .18, y + (.8 if s > 0 else -1.02), ap + .22, .36, .22, .34, 'hb', 'hb', G); [B.kasten(cx + v * (e + .12) - .22, (y1 + .62 if s > 0 else y0 - 1.02), zt - .1, .44, .4, .22, 'blei', None, 'blei') for v in (-1, 1)]; k = int(2 * w / .62)
        for i in range(1, k): x = cx - w + 2 * w * i / k; z = ap - fz * abs(x - cx) - .33; B.kasten(x - .12, y - .05 if s > 0 else y - .5, z - .2, .24, .55, .3, G, G, G)
        if s > 0:      # Stadtwappen von der Brückmühle: zwei goldene Löwen, Torburg auf rotem Schild, Helm mit Zier (Foto)
            z = zt + .42; yw = y + .32; B.kasten(cx - 1.75, y - .1, z - .1, 3.5, .85, .3, 'or'); z += .2
            for k in (-1, 1): plastik(B, 'loewe', cx + k * 1.0, yw + .05, z, 1.75, (-k, .25), 'gold')
            sch = lambda q, l: B.loch((cx - 5, y + l), (cx + 5, y + l), z, [(5 + a, b_) for a, b_ in q], [], l, q_[0])
            q_ = ['rz']; sch([(-.52, .12), (-.3, .0), (.3, .0), (.52, .12), (.44, 1.15), (-.44, 1.15)], .5)
            q_ = ['mem']; sch([(-.44, .12), (.44, .12), (.36, .72), (.36, 1.02), (.12, 1.02), (.12, .8), (-.12, .8), (-.12, 1.02), (-.36, 1.02), (-.36, .72)], .6); q_ = ['dark']; sch([(-.12, .16), (.12, .16), (.12, .42), (.06, .52), (-.06, .52), (-.12, .42)], .63)
            B.dreh(cx, yw, [(z + 1.1, .3), (z + 1.25, .2), (z + 1.35, .19), (z + 1.6, .2), (z + 1.75, .1), (z + 1.78, .02)], 'mem', 10); q_ = ['sg2']; sch([(-.1, 1.74), (.1, 1.74), (.3, 2.12), (.1, 2.02), (0, 2.12), (-.1, 2.02), (-.3, 2.12)], .4)
    for u in mi:      # Dreiecksverdachungen der fünf mittleren Fenster
        x = p0 + u; B.prisma([(x - 1.28, yp - .05), (x + 1.28, yp - .05), (x + 1.28, yp + .32), (x - 1.28, yp + .32)], 10.42, 10.6, H, H, H); P = [(x - 1.34, 10.58), (x + 1.34, 10.58), (x, 11.2)]; B.f([(a, yp + .2, b) for a, b in P], H); spitze(B, (x - 1.34, yp, 10.6), (x, yp, 11.22), (x + 1.34, yp, 10.6), .14, .38, H, (0, 1, 0))
    # Dachflächenfenster, Schornstein
    nd = (zf + .1 - zt - .5) / 9.2
    for x, y in [(x, -7.6) for x in (-17.6, -14.2, -10.8, -8.2, 8.4, 10.6, 14.2, 16.4)] + [(x, 7.2) for x in (-15.5, -11.9, -8.4)]:
        s = 1 if y > 0 else -1; P = [(x + v, y + s * w, zt + .5 + nd * ((y1 - y - w) if s > 0 else (y - w - y0)) + .16) for v, w in ((-.5, .6), (.5, .6), (.5, -.6), (-.5, -.6))]; B.f(P if s > 0 else P[::-1], 'glh'); B.leiste([(p[0], p[1], p[2] - .12) for p in P], .14, .16, 'blei', (0, s * nd, 1), True)
    B.kasten(7.2, -1.3, zf - 1.2, 1., 1., 2., 'pl', 'kb')
    # ---- Säulenvorhalle mit Balkon ----
    ya = yp + 2.1
    for v in (-8.45, -4.9, -1.65, 1.65, 4.9, 8.45): saeule_k(B, c + v, ya - .42, .55, 5.5, .4, H)
    for v in (-8.38, 8.38): B.kasten(c + v - .36, yp - .1, .55, .72, .5, 4.95, H); B.kasten(c + v - .44, yp - .1, 5.2, .88, .6, .32, H, None, H); B.kasten(c + v - .44, yp - .1, .55, .88, .6, .3, H)
    B.kasten(c - 9.3, yp - .1, -.02, 18.6, 2.6, .57, H, 'pave'); B.kasten(c - 9.7, yp - .1, -.02, 19.4, 3.05, .3, H)
    for u in mi:       # Relieffelder unter den Fenstern der Vorhalle
        if abs(u - 8.75) > 1: x = p0 + u; ranke(B, x, yp + .1, .86, 1.75, .82)
    q = [(c - 9., yp - .1), (c - 9., ya + .1), (c + 9., ya + .1), (c + 9., yp - .1)]; B.prisma(q, 5.5, 5.56, H, None, H); kranz(B, q, [(0, 5.5), (0, 5.72), (.05, 5.75), (.05, 5.82), (0, 5.85), (0, 6.12), (.12, 6.17), (.35, 6.3), (.35, 6.42), (-.6, 6.47)], H, False); B.f([(*p, 6.44) for p in q], 'pave')
    for i in range(27): x = c - 8.7 + 17.4 * i / 26; B.kasten(x - .1, ya, 5.98, .2, .32, .16, H, H, H)
    for v in np.linspace(-8.4, 8.4, 24): B.platte((c + v, ya + .13, 5.97), (1, 0, 0), (0, 0, 1), sg.Polygon([(.13 * (1 if i % 2 else .62) * math.cos(pi * i / 8), .13 * (1 if i % 2 else .62) * math.sin(pi * i / 8)) for i in range(16)]), H, n=(0, 1, 0))
    g = versatz(q, .22, False); g[0] = (c - 9.22, yp + .1); g[3] = (c + 9.22, yp + .1); palmetten(B, g, 6.45)
    # ---- Runder Wintergarten nach Westen: gefugtes Untergeschoss, Balkon auf Volutenkonsolen, Säulenkranz, Kupferdach ----
    cy = -.2; kreis = lambda r, T: [(x0 - r * math.sin(t), cy - r * math.cos(t)) for t in T]; T0 = np.linspace(0, pi, 8); U = kreis(4.6, T0); R = kreis(6.4, np.linspace(0, pi, 19))
    B.prisma(kreis(6.7, np.linspace(0, pi, 19)), -.1, .02, 'pave')
    B.zug(U, 0, 5.95, D, lambda i, L: fen(L / 2, 2.14, 1.3, 2.6, 'r', 2, 3, F), False); kranz(B, U, [(.16, -.02), (.16, .5), (.1, .54), (.1, 1.84), (.17, 1.88), (.17, 2.04), (0, 2.1)], H, False); kranz(B, U, [(0, 5.0), (.07, 5.04), (.07, 5.95)], H, False)
    B.f([(*p, 5.9) for p in R][::-1], H); kranz(B, R, [(0, 5.9), (.02, 6.12), (.12, 6.16), (.12, 6.42), (-.3, 6.46)], H, False); B.f([(*p, 6.45) for p in R], 'pave'); palmetten(B, kreis(6.4, np.linspace(.03, pi - .03, 19)), 6.45)
    VO = [(-.2, .0), (.12, .02), (.3, .2), (.5, .55), (.85, .82), (1.15, .78), (1.3, .62), (1.5, .62), (1.62, .8), (1.58, 1.05), (1.4, 1.14), (1.4, 1.4), (-.2, 1.4)]
    for t in (.2, .62, 1.06, 1.36, 1.78, 2.08, 2.52, pi - .2): u = np.array([-math.sin(t), -math.cos(t)]); m = np.array([-u[1], u[0]]); p = np.array([x0, cy]) + u * 4.6; silhouette(B, *(p - m * .2), 4.52, VO, .4, H, u); [B.stab((*(p + u * 1.38 - m * .27), 5.34), (*(p + u * 1.38 + m * .27), 5.34), .2, H, 10), [B.f([(*(p + u * (1.38 + .2 * math.cos(a)) + m * v), 5.34 + .2 * math.sin(a)) for a in np.linspace(0, 2 * pi, 11)[:-1]], H) for v in (-.27, .27)]]
    br, sm = 26 * pi / 180, 12.5 * pi / 180; T1 = [0.]
    for i in range(9): T1.append(T1[-1] + (br if i % 2 == 0 else sm))
    A = kreis(4.6, T1); B.zug(A, 6.4, 11.2, H, lambda i, L: fen(L / 2, 6.95, L - .3, 3.15, 'r', 2 if L > 1.5 else 1, 2, F, 'hi'), False)
    for t in T1[1:-1]: x, y = kreis(4.68, [t])[0]; B.dreh(x, y, [(6.44, .22), (6.6, .22), (6.66, .16), (9.75, .135), (9.8, .15), (9.95, .15), (10.12, .24), (10.2, .24)], H, 12)
    O = kreis(4.6, np.linspace(0, pi, 19)); kranz(B, O, [(-.4, 10.18), (.22, 10.18), (.22, 10.36), (.28, 10.4), (.22, 10.46), (.22, 10.98)], H, False); kranz(B, O, [(.22, 10.96), (.3, 11.0), (.3, 11.1), (.55, 11.22), (.62, 11.3), (.62, 11.38), (-.2, 11.4)], G, False)
    K = kreis(5.18, np.linspace(0, pi, 37)); [B.f([(*K[i], 11.39), (*K[i + 1], 11.39), (x0 + .05, cy, 11.8)], 'cu') for i in range(36)]
    for x, y in K[1:-1]: u = np.array([x - x0, y - cy]); u /= np.linalg.norm(u); B.leiste([(x, y, 11.4), (*(np.array([x0, cy]) + u * .9), 11.74)], .07, .07, 'cu'); B.dreh(x, y, [(11.36, .13), (11.5, .15), (11.6, .1), (11.66, .02)], 'cu', 6)
    # Verbindungsbau Nord (gekürzt)
    q = [(-5.2, -10.3), (-5.2, -18.), (3.2, -18.), (3.2, -10.3)][::-1]; B.zug(q, 0, 7.2, D, lambda i, L: [ges(.9), ges(3.8), *[t for z in (1.4, 4.5) for t in reihe(3, z, 1.2, 1.8, r=F)(L)]], False); kranz(B, q, [(0, 6.85), (.1, 6.9), (.3, 7.1), (.3, 7.3), (-.4, 7.35)], H, False); B.f([(*p, 7.3) for p in q], 'rf')
    kern(B, -25, 24.7, -8.6, 8.3, .3, 16.2)
