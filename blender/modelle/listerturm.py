# Lister Turm (Freizeitheim), Walderseestraße 100 (1896–98, Architekt Hermann Schaedtler): Umriss OSM w188736310, Dachgliederung nach Luftbild (Esri World Imagery, nur angesehen)
# −y = Nordwest = Walderseestraße (Turm links bei x = +15, zwei Zwerchgiebel, großer Giebel bei x = −5), −x = Südwest (Freitreppe mit Laube, Kupferkuppel, Haupteingang), +y = Südost = Biergarten (Veranda), +x = Nordost
# NW nach Freizeitheim_Lister_Turm_(Hannover)_IMG_9791, SW nach …_IMG_9812, Lister_Turm_Hannover_08 und …_gesamt, SO nach Lister_Turm_Biergarten_Hannover_028-vah (Wikimedia Commons, nur angesehen)
# Ohne Foto: Nordostseite und nordöstlicher Gartenflügel (nach dem südwestlichen ergänzt). Höhen aus Stufenzahl, Fenstern und OSM-Breite geschätzt
from modell import *
from modell import _bo
BLICK = 2.9
PU, GR, WE, SO, BK, ZT, CU = 'pl', 'hex:35695f', 'ws', 'hex:80584c', 'bk', 'tl', 'cu'
Z1, Z2, Z3 = 2.2, 6.1, 10.1                       # Sockelband, Schwelle Fachwerk, Traufe
XW, XE, YR, ZR = -19., 19.2, 1.3, 18.5            # Hauptbau: Giebelwände, First
class Seite:                                       # Wand von a nach b mit Zubehör in Weltkoordinaten der Wandachse
    def __init__(s, B, a, b):
        s.B = B; s.a, s.b = np.array(a, float), np.array(b, float); s.L = math.dist(a, b); s.u = (s.b - s.a) / s.L; s.N = (-s.u[1], s.u[0], 0.); s.k = 0 if abs(s.u[0]) > .5 else 1; s.T = []; s.R = []
    def U(s, c): return (c - s.a[s.k]) / s.u[s.k]
    def g(s, u, z, h=0.): return (*(s.a + s.u * u + np.array(s.N[:2]) * h), z)
    def bal(s, u0, z0, u1, z1, w=.2, h=.07, mat=GR): s.B.leiste([s.g(u0, z0), s.g(u1, z1)], w, h, mat, s.N)
    def zug(s, P, w, h, mat, zu=False): s.B.leiste([s.g(*p) for p in P], w, h, mat, s.N, zu)
    def fe(s, u, z, w, h, art='r', nx=2, nz=0, r='ws', lit=None, stein=.2, mat=SO):
        s.T += fen(u, z, w, h, art, nx, nz, r, lit, .07)
        if stein: o = _bo(w + stein, h + stein, art); s.R.append(([(u + x, z - stein / 2 + y) for x, y in o], stein, .085, mat, True))
    def bau(s, z0, z1, mat, form=None):
        s.B.wand(s.a, s.b, z0, z1, mat, s.T, form); [s.zug(*r) for r in s.R]; s.T, s.R = [], []; return s
    def band(s, z, h=.24, t=.12, mat=SO, e=.0): s.B.leiste([s.g(e, z), s.g(s.L - e, z)], h, t, mat, s.N)
    def quader(s, u, z0, z1, r=1):                 # Eckquader, abwechselnd lang und kurz
        z, i = z0, 0
        while z < z1 - .2: b = .75 if i % 2 else .45; s.B.leiste([s.g(u + r * .01, z + .19), s.g(u + r * b, z + .19)], .36, .05, SO, s.N); z += .4; i += 1
    def gitter(s, u0, u1, z0, z1, n=0):            # Feld aus Andreaskreuzen
        n = n or max(1, round((u1 - u0) / (z1 - z0))); e = (u1 - u0) / n
        for i in range(n):
            p = u0 + e * i; s.bal(p, z0, p + e, z1, .13, .045); s.bal(p, z1, p + e, z0, .13, .052)
            if i: s.bal(p, z0, p, z1, .14, .062)
    def schwelle(s, z, u0=0., u1=None, zahn=True):      # vorkragende Schwelle auf Balkenköpfen
        u1 = s.L if u1 is None else u1; s.B.leiste([s.g(u0, z), s.g(u1, z)], .3, .2, GR, s.N); n = max(2, round((u1 - u0) / .75))
        if zahn: [s.B.leiste([s.g(u0 + (u1 - u0) * (i + .5) / n, z - .36), s.g(u0 + (u1 - u0) * (i + .5) / n, z - .14)], .22, .17, GR, s.N) for i in range(n)]
def rosette(s, u, z, r=.36, mat='hex:b98f4e'):     # Fächerrosette über den Schwellen
    s.B.platte(s.g(u, z, .03), (*s.u, 0), (0, 0, 1), sg.Polygon([(r * math.cos(t), r * math.sin(t)) for t in np.linspace(0, pi, 9)]), mat, 0., s.N)
def dach(B, xr, ha, y0, zt, zf, ye, yf, mat=ZT, laengs=False):      # Querdach: First entlang y bei xr, halbe Breite ha, vorn y0, hinten Traufe ye, First yf
    for s in (-1, 1): B.f([(xr + s * ha, y0, zt), (xr + s * ha, ye, zt), (xr, yf, zf), (xr, y0, zf)], mat); B.f([(xr + s * (ha - .05), y0 + (.03 if y0 < ye else -.03), zt - .14), (xr + s * (ha - .05), ye, zt - .14), (xr, yf, zf - .14), (xr, y0 + (.03 if y0 < ye else -.03), zf - .14)], GR)
    n = (0, -1 if y0 < ye else 1, 0); B.leiste([(xr, y0, zf + .02), (xr, yf, zf + .02)], .3, .1, mat)
    for s in (-1, 1): B.leiste([(xr + s * ha, y0, zt - .05), (xr, y0, zf - .05)], .34, .1, GR, n); B.leiste([(xr + s * ha, y0, zt - .08), (xr + s * ha, ye, zt - .08)], .16, .1, 'blei', (s, 0, 0))
def knauf(B, x, y, z, h=1.): B.dreh(x, y, [(z - .2, .1), (z + h * .3, .05), (z + h * .5, .06), (z + h * .6, .17), (z + h * .75, .18), (z + h * .86, .06), (z + h, .01)], CU, 8)
def bau(B):
    ob = lambda y: ZR - (y - YR) * 8.45 / 7.45 if y > YR else ZR - (YR - y)       # Höhe der Hauptdachfläche
    # ================= Nordwestfront =================
    s = Seite(B, (XE, -12.2), (-1.3, -12.2)); X = s.U
    for x, w in ((8.7, 3.0), (3.95, 1.95), (1.0, 1.95)): s.fe(X(x), 3.15, w, 1.9, 'r', 4 if w > 2 else 3, 3, 'ws')
    for x in (8.4, 3.6, .7): s.fe(X(x), .25, 1.7, 1.45, 'b', 2, 2, 'ws')
    s.bau(0, 7., PU); s.band(Z1); s.schwelle(Z2 + .1, X(11.2)); s.band(6.93, .2, .1, GR)
    a, b = X(11.6), s.L - .05; n = 14; [s.bal(a + (b - a) * i / n, 6.2, a + (b - a) * i / n, 6.9, .17, .06) for i in range(n + 1)]; [s.bal(a + (b - a) * (i + (i % 2)) / n, 6.25, a + (b - a) * (i + 1 - (i % 2)) / n, 6.88, .13, .045) for i in range(n)]
    for x in (6.35,): s.bal(X(x), .1, X(x), 6., .11, .1, 'blei')
    # Hauptdach
    x0, x1 = XW - .35, XE + .35
    B.f([(x0, -7.15, ob(-7.15)), (x1, -7.15, ob(-7.15)), (x1, YR, ZR), (x0, YR, ZR)], ZT); B.f([(-1.4, -12.65, 6.83), (x1, -12.65, 6.83), (x1, -7.15, ob(-7.15)), (-1.4, -7.15, ob(-7.15))], ZT); B.f([(x0, 8.95, ob(8.95)), (x1, 8.95, ob(8.95)), (x1, YR, ZR), (x0, YR, ZR)], ZT)
    B.leiste([(x0, YR, ZR + .02), (x1, YR, ZR + .02)], .36, .12, ZT); B.leiste([(-1.4, -12.68, 6.78), (x1, -12.68, 6.78)], .18, .12, 'blei', (0, -1, 0)); B.leiste([(x0, -7.2, 9.98), (-9.5, -7.2, 9.98)], .18, .12, 'blei', (0, -1, 0)); B.leiste([(x0, 9., 9.72), (x1, 9., 9.72)], .18, .12, 'blei', (0, 1, 0))
    B.f([(-1.4, -12.6, 6.72), (x1, -12.6, 6.72), (x1, -12.1, 6.95), (-1.4, -12.1, 6.95)], GR); B.f([(x0, 8.9, 9.7), (x1, 8.9, 9.7), (x1, 8.5, 10.05), (x0, 8.5, 10.05)], GR)
    for x, n in ((x0, (-1, 0, 0)), (x1, (1, 0, 0))):
        P = [(-7.15, ob(-7.15)), (YR, ZR), (8.95, ob(8.95))]; P = P if x < 0 else [(-12.65, 6.83)] + P; B.leiste([(x, y, z - .1) for y, z in P], .36, .1, GR, n); m = x - n[0] * .4
        for p, q in zip(P, P[1:]): B.f([(x - n[0] * .02, p[0], p[1] - .2), (x - n[0] * .02, q[0], q[1] - .2), (m, q[0], q[1] - .2), (m, p[0], p[1] - .2)], GR)
    # zwei Zwerchhäuser
    for x, yv in ((9.2, 0), (2.9, 0)):
        h = 1.85; yf = -12.42; zt, zf = 9.75, 13.5; a, b = (x + h, yf), (x - h, yf); s = Seite(B, a, b); L = s.L; m = L / 2; k = zf - .2
        for d in (-.47, .47): s.fe(m + d, 7.35, .82, 1.45, 'r', 2, 3, 'ws', None, .1, GR); s.fe(m + d * .9, 10.55, .72, 1., 'r', 2, 2, 'ws', None, .1, GR)
        s.bau(Z2 - .05, k, WE, [(0, k - zt), (m, 0), (L, k - zt), (L, k - Z2 + .05), (0, k - Z2 + .05)]); s.schwelle(Z2 + .1); s.schwelle(9.72, 0, None)
        for z in (7.18, 8.98): s.bal(0, z, L, z, .2, .08)
        for u in (.1, m - 1.0, m + 1.0, L - .1): s.bal(u, Z2, u, 9.7, .2, .07)
        s.gitter(.1, L - .1, 6.4, 7.1, 5); s.gitter(.1, L - .1, 9.05, 9.6, 6); s.gitter(.55, L - .55, 9.95, 10.42, 5); s.bal(.45, 10.46, L - .45, 10.46, .15, .08); s.bal(1.0, 11.72, L - 1.0, 11.72, .16, .08); s.bal(m, 11.8, m, 13.0, .15, .06); [s.bal(m + q * .92, 10.4, m + q * .92, 11.7, .15, .065) for q in (-1, 1)]; rosette(s, m, 12.0, .3)
        for q in (-1, 1): B.f([(x + q * h, yf, Z2 - .05), (x + q * h, -7., Z2 - .05), (x + q * h, -7., zt), (x + q * h, yf, zt)], WE); [B.leiste([(x + q * h, y, 6.9), (x + q * h, y, 9.7)], .2, .06, GR, (q, 0, 0)) for y in (yf + .1, yf + 1.5)]; B.leiste([(x + q * h, yf, 8.2), (x + q * h, -8.6, 8.2)], .18, .07, GR, (q, 0, 0)); B.leiste([(x + q * h, yf + .1, 9.6), (x + q * h, -7.4, 9.6)], .2, .08, GR, (q, 0, 0))
        dach(B, x, h + .38, yf - .5, 9.4, zf, -8.0, -3.7); knauf(B, x, yf - .42, zf, .5)
    # ================= großer Nordwestflügel =================
    xa, xb, xm, yv, zf = -9.3, -1.3, -5.3, -14.9, 15.9; s = Seite(B, (xb, yv), (xa, yv)); L = s.L; m = L / 2
    s.fe(m, 3.05, 2.75, 1.95, 'r', 4, 3, 'ws'); s.fe(m, .25, 1.6, 1.5, 'b', 2, 2, 'ws'); s.bau(0, Z2, PU); s.band(Z1); s.quader(0, 0, 6.); s.quader(L, 0, 6., -1)
    s = Seite(B, (xb, yv - .12), (xa, yv - .12)); k = zf - .15; [s.fe(m + d, 7.5, .78, 1.55, 'r', 2, 3, 'ws', None, .1, GR) for d in (-1.35, -.45, .45, 1.35)]; [s.fe(m + d, 11.05, .85, 1.25, 'r', 2, 3, 'ws', None, .1, GR) for d in (-.47, .47)]
    s.T += auf(m, 13.55, 1.0, .95, GR); s.bau(Z2 - .05, k, WE, [(0, k - 10.0), (m, 0), (L, k - 10.0), (L, k - Z2 + .05), (0, k - Z2 + .05)]); s.schwelle(Z2 + .1); s.schwelle(10.1)
    for z in (7.32, 9.2): s.bal(0, z, L, z, .2, .08)
    for u in (.1, 1.15, m - 1.85, m + 1.85, L - 1.15, L - .1): s.bal(u, Z2, u, 10., .2, .07)
    s.gitter(1.15, L - 1.15, 6.4, 7.24, 7); [rosette(s, m + d, 9.32, .36, CU if abs(d) > 1 else 'hex:b98f4e') for d in (-1.35, -.45, .45, 1.35)]
    for q in (0, L): e = 1 if q == 0 else -1; s.bal(q + e * .15, 9.9, q + e * 1.1, 7.4, .17, .055); s.bal(q + e * .15, 6.4, q + e * 1.1, 7.2, .15, .055); s.bal(q + e * 2.05, 7.4, q + e * 1.2, 9.1, .15, .055)
    s.gitter(m - 1.6, m + 1.6, 10.35, 10.85, 5); s.bal(.75, 10.92, L - .75, 10.92, .18, .08); s.bal(1.85, 12.45, L - 1.85, 12.45, .18, .08); s.bal(m - 1., 14.55, m + 1., 14.55, .14, .08); s.bal(m, 12.5, m, 13.5, .16, .06)
    for q in (-1, 1): s.bal(m + q * 1.05, 10.3, m + q * 1.05, 12.45, .17, .07); s.bal(m + q * 2.3, 10.3, m + q * 2.0, 12.3, .16, .06); s.bal(m + q * 3.0, 10.35, m + q * 1.15, 12.3, .14, .05); s.bal(m + q * .75, 12.5, m + q * .75, 14.5, .15, .062); s.bal(m + q * 1.6, 12.5, m + q * .8, 13.6, .13, .05)
    dach(B, xm, 4.45, yv - .75, 9.95, zf + .1, -7.0, -1.4); knauf(B, xm, yv - .65, zf + .1, .9)
    for q in (xa, xb): B.kasten(q - .13, yv - .15, Z2 - .1, .26, .3, 4.1, GR)      # Eckständer
    # Seiten des Flügels
    for x, a, b in ((xb, (xb, -7.), (xb, yv)), (xa, (xa, yv), (xa, -7.))):
        s = Seite(B, a, b); L = s.L
        s.bau(0, Z2, PU); s.quader(0 if x == xa else L, 0, 6., 1 if x == xa else -1); s.band(Z1); q = -1 if x == xa else 1; s = Seite(B, (a[0] + q * .1, a[1] - (.12 if x == xa else 0)), (b[0] + q * .1, b[1] - (0 if x == xa else .12))); L = s.L; s.bau(Z2 - .05, 10.15, WE); s.schwelle(Z2 + .1); s.schwelle(9.95, 0, None, False)
        n = 5; e = L / n
        for i in range(n + 1): s.bal(min(max(i * e, .1), L - .1), Z2, min(max(i * e, .1), L - .1), 9.9, .2, .07)
        s.bal(0, 9.05, L, 9.05, .18, .08); s.bal(0, 6.95, L, 6.95, .16, .075)
        for i in range(n): p0, p1 = (i * e + .1, (i + 1) * e - .1); p0, p1 = (p0, p1) if i % 2 == 0 else (p1, p0); s.zug([(p0, 7.05), (p0 + (p1 - p0) * .35, 7.9), (p0 + (p1 - p0) * .7, 8.55), (p1, 8.98)], .17, .055, GR); rosette(s, (i + .5) * e, 6.28, .4, CU if i % 2 else 'hex:b98f4e')
    for y in (-12.2, -9.2):      # Schleppgauben
        B.gaube((xa + .55, y, 11.05), (-1, 0), 1.25, .75, 1.6, GR, ZT, fen(.625, 11.2, .85, .45, 'r', 2, 1, 'ws'), False)
    # ================= Turm =================
    tx, ty, r = 15.2, -11.3, 3.5; B.dreh(tx, ty, [(0, r + .12), (.9, r + .12), (1.0, r), (9, r), (17.9, r), (18.1, r + .15)], BK)
    P8 = lambda a: B.ecke(tx, ty, a)[::-1]; B.dreh(tx, ty, [(17.75, r - .1), (18.05, 3.75), (18.2, 3.95), (18.35, 3.95), (18.36, 3.6)], GR, 8); q = P8(3.72)
    for i in range(8):
        a, b = q[i], q[(i + 1) % 8]; s = Seite(B, a, b); L = s.L; m = L / 2; mi = (np.array(a) + b) / 2 - [tx, ty]; axial = min(abs(mi)) < .3
        if axial: [s.fe(m + d, 20.35, .98, 2.2, 'r', 2, 3, 'ws', 'hi' if d < 0 else None, .1, GR) for d in (-.62, .62)]
        s.bau(18.3, 23.95, BK)
        for z, w in ((18.5, .26), (20.05, .22), (22.72, .2), (23.75, .3)): s.bal(0, z, L, z, w, .1)
        for u in (.08, L - .08): s.bal(u, 18.3, u, 23.9, .26, .085)
        s.gitter(.2, L - .2, 18.65, 19.93, 3 if axial else 2)
        for d in (-.62, .62): rosette(s, m + d, 22.9, .5, 'hex:c08a4e' if (i + (d > 0)) % 2 else 'hex:b9c4b4')
        if not axial: s.bal(m, 20.1, m, 22.7, .2, .07); [s.bal(m + k * .12, 22.6, m + k * (m - .2), 20.15, .18, .06) for k in (-1, 1)]
    B.dreh(tx, ty, [(23.75, 3.7), (23.8, 4.4), (23.95, 4.48)], GR, 8); B.dreh(tx, ty, [(23.93, 4.5), (24.6, 3.55), (25.5, 2.85), (26.9, 2.05), (28.6, 1.08), (30.3, .16)], ZT, 8)
    for x, y in B.ecke(tx, ty, 4.42): u = (np.array([x, y]) - [tx, ty]) / math.dist((x, y), (tx, ty)); B.stab((x - u[0] * .3, y - u[1] * .3, 23.9), (x + u[0] * .75, y + u[1] * .75, 24.1), .05, GR, 5); B.stab((x - u[0] * 1.25, y - u[1] * 1.25, 22.2), (x - u[0] * .15, y - u[1] * .15, 23.8), .07, GR, 5)
    B.dreh(tx, ty, [(30.1, .3), (30.5, .26), (31.6, .1), (31.75, .22), (32.05, .24), (32.25, .1), (33.0, .03)], CU, 8); B.fahne(tx, ty, 32.5, 1.6, CU)
    for w in range(4):       # Helmgauben mit Luken
        n = ((0, -1), (-1, 0), (0, 1), (1, 0))[w]; p = (tx + n[0] * 3.05, ty + n[1] * 3.05, 25.0); B.gaube(p, n, 1.5, 1.75, 2.4, GR, ZT, auf(.75, 25.15, 1.1, 1.75, 'hex:4f8478') + lin([(.75, 25.2), (.75, 26.85)]), True); knauf(B, p[0], p[1], 27.6, .6)
    # Schornstein an der Turmflanke
    cx, cy = tx + 3.75, ty + 1.2; o = [(cx - .85, cy - .65), (cx + .6, cy - .65), (cx + .6, cy + .65), (cx - .85, cy + .65)]; B.prisma(o, 16.2, 26.9, BK, BK); B.kasten(cx - .93, cy - .73, 26.6, 1.61, 1.46, .2, BK); [B.f([(*o[i], 16.2), (*o[(i + 1) % 4], 16.2), (tx + 3., ty + .95, 13.8)], BK) for i in range(4)]
    def rund(t, z, w, h, art, mat='wn', rand=SO, lit=.5, r=r):      # Öffnung in der Rundwand; t = Winkel gegen −y
        n = (math.sin(t), -math.cos(t), 0); u = (n[1], -n[0], 0); o = _bo(w, h, art); c = np.array([tx + n[0] * (r + .03), ty + n[1] * (r + .03), z]); B.platte(c, u, (0, 0, 1), sg.Polygon(o), mat, lit, n); g = [tuple(c + np.array(u) * x - np.array(n) * .03 + np.array([0, 0, y])) for x, y in o]; B.leiste(g, .13, .09, rand, n, True); return c, np.array(u), np.array(n)
    for z in (16.3, 13.0, 11.3): rund(0, z, .34, .75, 'r', lit=.35)
    for t in (-.72, .72): rund(t, 8.6, .36, 1.05, 'r', lit=.35); rund(t, 3.6, .55, 1.45, 'g'); rund(t, .7, .5, 1.25, 'g')
    for t in (2.2, 3.1, -1.6): rund(t, 12.2, .36, 1., 'r', lit=.35)
    c, u, n = rund(0, .15, 1.75, 2.35, 'b', 'holz', SO, 0., r + .13); G = lambda x, z, e: tuple(np.array([tx + x, ty - r - e, z])); [B.stab(G(x, .3, .17), G(x, 2.2, .17), .03, 'iron', 4) for x in (-.4, .4)]; B.leiste([G(x, .13 + y, .0) for x, y in _bo(2.2, 2.6, 'b')[1:] + _bo(2.2, 2.6, 'b')[:1]], .3, .24, SO, (0, -1, 0)); [B.f([G(x0, .13, .14), G(x1, .13, .14), G(x1, 1.6, .14), G(x0, 1.6, .14)], 'holz') for x0, x1 in ((-.95, 0), (0, .95))][:0]
    B.kasten(tx - 1.05, ty - r - .06, 2.98, 2.1, .4, .55, 'holz'); B.schrift((tx, ty - r - .06, 3.12), (0, -1), .26, 'Turmstübchen', 'gold', .3, 'serif', .03)
    A = [G(-2.05, 3.75, 1.15), G(2.05, 3.75, 1.15), G(1.75, 4.95, -.95), G(-1.75, 4.95, -.95)]; B.f(A, ZT); B.f([tuple(np.array(p) - [0, 0, .12]) for p in A], GR); B.leiste([A[0], A[1]], .2, .1, GR, (0, -1, 0)); [B.stab(G(k * 1.7, 2.7, -.45), G(k * 1.7, 3.7, 1.0), .07, GR, 6) for k in (-1, 1)]; [B.f([A[i], A[j], tuple(np.array(A[j]) - [0, 0, .5]), tuple(np.array(A[i]) - [0, 0, .12])], GR) for i, j in ((0, 3), (1, 2))]
    F = sg.Polygon([(-.62, .35), (0, 0), (.62, .35), (.72, 1.2), (.4, 2.2), (0, 2.7), (-.4, 2.2), (-.72, 1.2)]); B.platte((tx, ty - r - .1, 7.8), (1, 0, 0), (0, 0, 1), F, 'st', 0., (0, -1, 0)); B.leiste([(tx + x, ty - r, 7.8 + z) for x, z in list(F.exterior.coords)[:-1]], .16, .14, 'st', (0, -1, 0), True); plastik(B, 'figur', tx, ty - r - .1, 8.1, 1.95, (0, -1))
    # ================= Südwestseite =================
    s = Seite(B, (XW, -6.8), (XW, 8.7)); Y = s.U; k = ZR - .15; q0 = ob(-6.8) - .15; q1 = ob(8.7) - .15
    s.fe(Y(-2.8), 2.95, 2.0, 2.45, 's', 3, 3, 'ws', None, .3); s.fe(Y(-2.8), .2, 1.7, 1.5, 'b', 2, 2, 'ws'); s.fe(Y(-3.2), 7.2, 1.7, 1.8, 'r', 3, 3, 'ws'); s.fe(Y(1.6), 7.5, 1.3, 1.5, 'r', 2, 3, 'ws'); s.fe(Y(4.8), 7.5, 1.3, 1.5, 'r', 2, 3, 'ws')
    s.bau(0, 10.2, PU, [(0, 10.2 - q0), (.35, 0), (s.L - .5, 0), (s.L, 10.2 - q1), (s.L, 10.2), (0, 10.2)]); s.band(Z1); s.band(6.15, .2, .08); s.quader(0, 6.3, 9.8)
    s = Seite(B, (XW - .12, -6.8), (XW - .12, 8.7)); m = Y(YR)
    [s.fe(m + d, 11.0, .78, 1.45, 'r', 2, 3, 'ws', None, .1, GR) for d in (-3.2, -2.3, -.9, 0, .9, 2.3, 3.2)]; [s.fe(m + d, 14.3, .62, 1.15, 'b', 2, 2, 'ws', None, .1, GR) for d in (-1.6, -.42, .42, 1.6)]; s.fe(m, 16.35, .6, .75, 'r', 2, 1, 'ws', None, .1, GR)
    s.bau(10.0, k, WE, [(0.15, k - 10.0), (m, 0), (s.L - .25, k - 10.0)]); s.schwelle(10.15, .3, s.L - .5); s.schwelle(13.45, m - 4.0, m + 3.7); s.schwelle(15.9, m - 1.9, m + 1.75)
    for z, a, b in ((10.85, 7.2, 6.3), (12.62, 5.45, 4.8), (14.1, 3.95, 3.5)): s.bal(m - a, z, m + b, z, .17, .08)
    for d in (-3.72, -2.75, -1.8, -1.37, 1.37, 1.8, 2.75, 3.72): s.bal(m + d, 10.2, m + d, min(13.4, k - abs(d) * 1.15 - .25), .17, .07)
    s.gitter(m - 3.7, m + 3.7, 10.3, 10.78, 11); [s.bal(m + d, 13.5, m + d, 15.8 if abs(d) < 1.5 else 15.4, .16, .07) for d in (-2.1, -1.0, 1.0, 2.1)]; [s.bal(m + e * 4.9, 10.3, m + e * 3.8, 12.5, .16, .055) for e in (-1, 1)]; s.bal(m, 17.2, m, 18.0, .14, .06)
    knauf(B, XW - .3, YR, ZR, 1.1)
    # Eingangsrisalit mit Kupfervordach
    ex = XW - .55; s = Seite(B, (ex, .2), (ex, 6.7)); L = s.L; m = L / 2; s.fe(m - 2.25, 3.2, .7, 1.7, 'b', 1, 3, 'ws'); s.fe(m + 2.25, 3.2, .7, 1.7, 'b', 1, 3, 'ws'); s.T += tuer(m, .5, 1.9, 2.5, 'r', 'dh') + fen(m, 3.1, 1.9, 1.15, 'b', 3, 1, 'dh', 'hi') + fen(m - .47, 1.35, .6, 1.4, 'r', 1, 2, 'dh', 'hi') + fen(m + .47, 1.35, .6, 1.4, 'r', 1, 2, 'dh', 'hi')
    s.bau(0, 6.1, PU); s.quader(0, 0, 6.); s.quader(L, 0, 6., -1); s.band(Z1 + 0, .24, .1, SO) if 0 else [B.leiste([s.g(a, Z1), s.g(b, Z1)], .24, .1, SO, s.N) for a, b in ((0, m - 1.35), (m + 1.35, L))]; s.zug([(m + x, .5 + y) for x, y in _bo(2.3, 3.95, 'b')[1:] + _bo(2.3, 3.95, 'b')[:1]], .36, .14, SO)
    for y, n in ((.2, -1), (6.7, 1)): B.f([(ex, y, 0), (XW + .1, y, 0), (XW + .1, y, 6.1), (ex, y, 6.1)], PU)
    B.kasten(ex - .15, .05, 6.05, .85, 6.8, .22, SO, CU); [B.kasten(ex - 1.5 + .35 * i, 3.45 - 1.9 + .2 * i, 0, 1.6 - .35 * i, 3.8 - .4 * i, .17 * (i + 1), SO) for i in range(3)]
    K = [(3.45 + 1.95 * math.cos(t), 4.45 + .95 * math.sin(t)) for t in np.linspace(0, pi, 11)]
    for (y0, z0), (y1, z1) in zip(K, K[1:]): B.f([(ex - 2.1, y0, z0), (ex - 2.1, y1, z1), (ex + .1, y1, z1 + .25), (ex + .1, y0, z0 + .25)], CU); B.f([(ex - 2.05, y0, z0 - .1), (ex - 2.05, y1, z1 - .1), (ex + .1, y1, z1 + .1), (ex + .1, y0, z0 + .1)], GR)
    B.leiste([(ex - 2.1, y, z - .04) for y, z in K], .22, .08, GR, (-1, 0, 0)); [B.stab((ex + .05, y, 3.0), (ex - 1.8, y, 4.35), .09, GR, 6) for y in (1.65, 5.25)]; [B.stab((ex + .05, y, 4.38), (ex - 2., y, 4.38), .08, GR, 6) for y in (1.65, 5.25)]; B.dreh(ex - .9, 3.45, [(4.3, .03), (4.45, .16), (4.7, .17), (4.8, .03)], 'lampe', 6, None, 1.)
    # ---- Kuppelbau an der Westecke ----
    bx0, bx1, by0, by1 = -19.4, -9.2, -10.9, -6.7
    s = Seite(B, (bx1, by0), (bx0, by0)); s.T += tuer(s.U(-10.4), 2.3, 1.15, 2.35, 'r', 'holz'); s.bau(0, 6.25, PU); B.leiste([s.g(s.U(-12.3), Z1), s.g(s.L, Z1)], .24, .12, SO, s.N); s.quader(s.L, 0, 6., -1); s.schwelle(6.3)
    s = Seite(B, (bx0, by0), (bx0, by1)); s.fe(s.U(-8.5), 2.95, 2.1, 2.45, 's', 3, 3, 'ws', None, .3); s.fe(s.U(-8.5), .2, 1.8, 1.5, 'b', 2, 2, 'ws'); s.bau(0, 6.25, PU); s.band(Z1); s.quader(0, 0, 6.); s.schwelle(6.3)
    B.f([(bx0, by1, 0), (XW + .2, by1, 0), (XW + .2, by1, 6.3), (bx0, by1, 6.3)], PU); B.prisma([(bx0 - .2, by0 - .2), (bx1 - .1, by0 - .2), (bx1 - .1, by1 + .1), (bx0 - .2, by1 + .1)], 6.22, 6.46, GR, 'blei', GR)
    s = Seite(B, (-9.2, -7.), (XW, -7.)); s.fe(1.6, 7.0, 1.2, 2., 'r', 2, 3, 'ws', None, .1, GR); s.fe(3.6, 7.0, 1.2, 2., 'r', 2, 3, 'ws', None, .1, GR); s.bau(6., 10.15, WE); s.bal(0, 6.75, s.L, 6.75, .2, .08); s.bal(0, 9.3, s.L, 9.3, .2, .08); s.bal(0, 10., s.L, 10., .22, .1); [s.bal(u, 6.4, u, 9.95, .2, .07) for u in (.2, .85, 2.6, 4.35, 9.6)]
    tx2, ty2, a8 = -16.65, -8.25, 2.55; q = B.ecke(tx2, ty2, a8)[::-1]
    for i in range(8):
        a, b = q[i], q[(i + 1) % 8]; s = Seite(B, a, b); L = s.L; m = L / 2; mi = (np.array(a) + b) / 2 - [tx2, ty2]; axial = min(abs(mi)) < .3
        if mi[1] > 1.: s.bau(6.4, 10.3, WE); continue
        if axial: [s.fe(m + d, 7.55, .62, 1.75, 'b', 2, 4, 'ws', 'hi' if d < 0 else None, .1, GR) for d in (-.4, .4)]
        s.bau(6.4, 10.3, WE); [s.bal(u, 6.4, u, 10.2, .22, .075) for u in (.08, L - .08)]; [s.bal(0, z, L, z, .16, .085) for z in (6.55, 7.4, 9.42, 10.12)]; s.gitter(.18, L - .18, 6.62, 7.33, 3); s.gitter(.18, L - .18, 9.5, 10.05, 4)
        if not axial: s.bal(0, 8.6, L, 8.6, .15, .06); s.bal(m, 8.6, m, 9.4, .15, .055)
    B.dreh(tx2, ty2, [(10.15, a8 - .05), (10.3, 3.0), (10.48, 3.05)], GR, 8); B.dreh(tx2, ty2, [(10.46, 3.08), (10.6, 2.85), (11.1, 2.8), (11.75, 2.6), (12.35, 2.15), (12.85, 1.45), (13.15, .85), (13.5, .45), (14.1, .2), (15.2, .07)], CU, 8); B.dreh(tx2, ty2, [(15.1, .07), (15.2, .22), (15.42, .29), (15.65, .2), (15.75, .05), (16.8, .03)], CU, 8); B.fahne(tx2, ty2, 16.2, 1.1, 'iron')
    for i in range(8): t = pi / 8 + i * pi / 4; f = 1 / math.cos(pi / 8); Q = [(tx2 + p * f * math.cos(t), ty2 + p * f * math.sin(t), z) for z, p in ((10.6, 2.85), (11.1, 2.8), (11.75, 2.6), (12.35, 2.15), (12.85, 1.45), (13.15, .85))]; B.leiste(Q, .12, .06, CU, (math.cos(t), math.sin(t), .5))
    c = (bx0 - .15, by0 - .15); t = a8 * math.tan(pi / 8); p, q_ = (tx2 - a8, ty2 - t), (tx2 - t, ty2 - a8); top = ((p[0] + q_[0]) / 2, (p[1] + q_[1]) / 2, 7.25); B.f([(c[0], p[1], 6.47), (*c, 6.47), top], CU); B.f([(*c, 6.47), (q_[0], c[1], 6.47), top], CU); B.f([(c[0], p[1], 6.47), top, (*p, 6.6)], CU); B.f([(q_[0], c[1], 6.47), (*q_, 6.6), top], CU)
    # Balkon über der Freitreppe
    def gel(p, q, z, h=.95, mat=GR, e=.28):
        L = math.dist(p, q); n = max(2, round(L / e)); [B.stab((*p, z + v), (*q, z + v), .05, mat, 5) for v in (.12, h)]; [B.stab((*(np.array(p) + (np.array(q) - p) * i / n), z), (*(np.array(p) + (np.array(q) - p) * i / n), z + h + (.12 if i in (0, n) else 0)), .07 if i in (0, n) else .035, mat, 5) for i in range(n + 1)]
    gel((-9.45, by0 - .02), (-15.5, by0 - .02), 6.45)
    # Laube mit Freitreppe
    lx, ly = -12.25, -13.5; B.prisma([(lx, ly + .4), (-9.2, ly + .4), (-9.2, by0 + .1), (lx, by0 + .1)], 0, 2.2, PU, SO); B.f([(lx, ly, 0), (lx, ly + .45, 0), (lx, ly + .45, 2.2), (lx, ly, 2.2)], PU); s = Seite(B, (-9.25, ly), (lx, ly)); s.fe(s.L / 2, .75, .85, 1.0, 'r', 2, 2, 'ws'); s.bau(0, 2.1, PU); B.prisma([(lx - .12, ly - .14), (-9.25, ly - .14), (-9.25, by0 + .1), (lx - .12, by0 + .1)], 2.02, 2.32, SO)
    for x, y in ((lx + .2, ly + .15), (lx + 1.5, ly + .15), (lx + .2, by0 - .35)): B.saeule(x, y, 3.2, 4.75, .15, SO); B.kasten(x - .2, y - .2, 2.3, .4, .4, .92, SO)
    B.balustrade([(lx + .2, ly + .15), (-9.45, ly + .15)], 2.32, .85, SO, .3, False)
    oh = [(-9.25, ly), (lx, ly)], [(lx, ly), (lx, by0 + .05)]
    for a, b in oh: L = math.dist(a, b); B.loch(a, b, 4.7, [(0, 0), (L, 0), (L, 1.15), (0, 1.15)], [[(u0, -.01), (u1, -.01)] + [(u0 + (u1 - u0) * (.5 + .5 * math.cos(t)), .82 * math.sin(t)) for t in np.linspace(.03, pi - .03, 9)] for u0, u1 in (((.15, 1.42), (1.7, L - .35)) if L > 2.8 else ((.4, L - .45),))], .3, SO)
    B.prisma([(lx - .18, ly - .18), (-9.25, ly - .18), (-9.25, by0 + .05), (lx - .18, by0 + .05)], 5.8, 5.95, SO, CU, SO); B.f([(lx - .2, ly - .2, 5.96), (-9.3, ly - .2, 5.96), (-9.3, by0, 6.2), (lx + .9, by0, 6.2)], CU); B.f([(lx - .2, ly - .2, 5.96), (lx + .9, by0, 6.2), (lx - .2, by0, 5.96)], CU)
    n = 13; w = 3.7
    for i in range(n): B.kasten(lx - w * (i + 1) / n - .02, by0 - 1.5, 0, w / n + .04, 1.52, 2.2 * (n - i) / (n + 1), 'st', 'st')
    for y in (by0 - 1.72,): B.f([(lx, y, 0), (lx - w - .3, y, 0), (lx - w - .3, y, .75), (lx, y, 3.05)][::-1], PU); B.f([(lx, y + .24, 0), (lx - w - .3, y + .24, 0), (lx - w - .3, y + .24, .75), (lx, y + .24, 3.05)], PU); B.leiste([(lx, y + .12, 3.05), (lx - w - .3, y + .12, .75)], .4, .16, SO); B.kasten(lx - w - .75, y - .1, 0, .5, .45, .95, SO)
    # ================= Gartenflügel (SW nach Foto, NO gespiegelt angenommen) =================
    for xa, xb, tq in ((-19.4, -9.4, 1), (10.6, 19.2, 0)):
        xm = (xa + xb) / 2; yv = 13.6; h = (xb - xa) / 2; zf = 10.0 + h * 1.24; s = Seite(B, (xa, yv), (xb, yv)); L = s.L; m = L / 2; X = s.U
        W = (m - 2.2,) if tq else (m - 2.1, m + 2.1)
        for u in W: s.fe(u, 3.0, 1.7, 1.9, 'r', 3, 3, 'ws'); s.fe(u, .2, 1.7, 1.45, 'b', 2, 2, 'ws')
        s.bau(0, Z2, PU); s.band(Z1); s.quader(0, 0, 6.); s.quader(L, 0, 6., -1)
        s = Seite(B, (xa, yv + .12), (xb, yv + .12)); k = zf - .15; za = 10.0
        for d in ((-3.1, -2.2) if tq else (-2.2, -1.2, 1.2, 2.2)): s.fe(m + d, 7.5, .78, 1.5, 'r', 2, 3, 'ws', None, .1, GR)
        for d in ((-1.5, -.5, .5) if tq else (-1.4, -.47, .47, 1.4)): s.fe(m + d, 11.0, .75, 1.2, 'r', 2, 3, 'ws', None, .1, GR)
        s.T += auf(m, zf - 2.0, .95, .8, GR); s.bau(Z2 - .05, k, WE, [(0, k - za), (m, 0), (L, k - za), (L, k - Z2 + .05), (0, k - Z2 + .05)]); s.schwelle(Z2 + .1); s.schwelle(10.1); z = zf - 3.2; e = (zf - z) / 1.24; s.schwelle(z, m - e + .35, m + e - .35)
        for z in (7.3, 9.15): s.bal(0, z, L, z, .2, .08)
        n = 8
        for i in range(n + 1): u = min(max(L * i / n, .1), L - .1); (s.bal(u, Z2, u, 10., .19, .07) if tq == 0 and i in (0, 1, 4, 7, 8) or tq and i in (0, 3, 4, 5, 6, 7, 8) else None)
        [rosette(s, L * (i + .5) / n, 6.27, .4, CU if i % 2 else 'hex:b98f4e') for i in range(n)]; s.bal(.8, 10.85, L - .8, 10.85, .17, .08); s.bal(2., 12.35, L - 2., 12.35, .17, .08)
        for q in (-1, 1): s.bal(m + q * 2.0, 10.3, m + q * 2.0, 12.35, .17, .07); s.bal(m + q * 3.4, 10.35, m + q * 2.1, 12.2, .15, .055); s.bal(m + q * .65, zf - 3.1, m + q * .65, zf - .95, .15, .062); s.bal(m + q * (h - .2), 9.0, m + q * (h - 1.1), 7.4, .15, .055)
        if tq: B.uhr((xm, yv + .12, zf - 2.62), (0, 1, 0), .36, 'clock', False, GR)
        dach(B, xm, h + .42, yv + .8, 9.6, zf + .1, 8.6, YR + (ZR - zf - .1) / 1.134); knauf(B, xm, yv + .7, zf + .1, .9)
        for x, a, b in (((xa, (xa, 8.5), (xa, yv)),) if tq else ()) + (((xb, (xb, yv), (xb, 8.5)),)) + (() if tq else ((xa, (xa, 8.5), (xa, yv)),)):      # Flügelseiten
            aus = abs(x) > 15; s = Seite(B, a, b); L = s.L; q = -1 if x == xa else 1
            if aus: s.fe(L / 2 if not tq else s.U(9.9), 2.95, 1.9, 2.4, 's', 3, 3, 'ws', None, .3); s.fe(L / 2 if not tq else s.U(9.9), .2, 1.6, 1.45, 'b', 2, 2, 'ws')
            if aus and tq: s.fe(s.U(12.75), 3.1, .75, 2.1, 'b', 2, 3, 'ws')
            s.bau(0, Z2, PU); s.band(Z1) if aus else None; aus and s.quader(L if x == xa else 0, 0, 6., -1 if x == xa else 1); s = Seite(B, (x + q * .1, a[1] + (.12 if x == xb else 0)), (x + q * .1, b[1] + (.12 if x == xa else 0))); L = s.L
            if aus: [s.fe(L / 2 + d, 7.5, .8, 1.5, 'r', 2, 3, 'ws', None, .1, GR) for d in (-.45, .45)]
            s.bau(Z2 - .05, 10.05, WE); s.schwelle(Z2 + .1); s.bal(0, 9.7, L, 9.7, .2, .1); [s.bal(0, z, L, z, .18, .08) for z in (7.3, 9.15)]; [s.bal(u, Z2, u, 9.7, .2, .07) for u in (.1, L * .28, L * .72, L - .1)]; s.bal(.2, 7.4, L * .26, 9.05, .15, .055); s.bal(L - .2, 7.4, L * .74, 9.05, .15, .055); s.gitter(.2, L - .2, 6.4, 7.22, 6)
    for q in (-19.4, -9.4, 10.6, 19.2): B.kasten(q - .13, 13.6 - .15, Z2 - .1, .26, .3, 4.1, GR)
    B.f([(-19.4, 8.52, 0), (-18.8, 8.52, 0), (-18.8, 8.52, 10.), (-19.4, 8.52, 10.)], PU)
    # Zwerchgiebel über der Südwestseite des Gartenflügels
    s = Seite(B, (-19.62, 8.0), (-19.62, 12.0)); s.fe(1.55, 10.45, .75, 1.2, 'r', 2, 3, 'ws', None, .1, GR); s.fe(2.45, 10.45, .75, 1.2, 'r', 2, 3, 'ws', None, .1, GR); s.bau(9.5, 13.45, WE, [(0, 2.95), (2, 0), (4, 2.95), (4, 3.95), (0, 3.95)]); s.schwelle(9.75); s.bal(.3, 10.38, 3.7, 10.38, .16, .08); s.bal(1.0, 11.85, 3.0, 11.85, .16, .08); s.bal(2, 11.9, 2, 13.1, .15, .06); [s.bal(u, 9.8, u, 11.8, .16, .07) for u in (1.05, 2.95)]
    for y0, k in ((8.0, -1), (12.0, 1)): B.f([(-19.62, y0, 9.5), (-16.5, y0, 9.5), (-16.5, y0, 10.6), (-19.62, y0, 10.6)], WE); y = y0 + k * .3; B.f([(-20.1, y, 10.15), (-18.6, y, 10.15), (-15.8, 10., 13.6), (-20.1, 10., 13.6)], ZT); B.f([(-20.08, y, 10.03), (-18.6, y, 10.03), (-15.8, 10., 13.48), (-20.08, 10., 13.48)], GR); B.leiste([(-20.1, y, 10.1), (-20.1, 10., 13.55)], .3, .09, GR, (-1, 0, 0))
    # Treppenturm mit Erker am Gartenflügel
    ax, bx, ty3 = -12.9, -9.2, 14.95; s = Seite(B, (ax, ty3), (bx, ty3)); L = s.L; m = L / 2; s.T += tuer(m, .35, 1.2, 2.3, 's', 'holz'); s.fe(m, 3.55, 1.3, .85, 'r', 3, 2, 'ws'); s.fe(m, 5.15, .85, 1.1, 'r', 2, 2, 'ws'); s.bau(0, 6.7, PU); s.quader(0, 0, 6.6); s.quader(L, 0, 6.6, -1); s.zug([(m + x, .35 + y) for x, y in _bo(1.5, 2.45, 's')[1:] + _bo(1.5, 2.45, 's')[:1]], .24, .1, SO); s.band(6.65, .26, .16, GR)
    for x, a, b in ((ax, (ax, 13.5), (ax, ty3)), (bx, (bx, ty3), (bx, 13.0))): s = Seite(B, a, b); s.bau(0, 6.7, PU); s.band(6.65, .26, .16, GR)
    B.f([(ax - .2, ty3 + .75, 4.75), (bx + .2, ty3 + .75, 4.75), (bx + .1, ty3 - .02, 5.0), (ax - .1, ty3 - .02, 5.0)], CU); B.f([(ax - .2, ty3 + .75, 4.65), (bx + .2, ty3 + .75, 4.65), (bx + .1, ty3 - .02, 4.68), (ax - .1, ty3 - .02, 4.68)], GR); B.leiste([(ax - .2, ty3 + .75, 4.7), (bx + .2, ty3 + .75, 4.7)], .14, .06, GR, (0, 1, 0)); [B.stab((x, ty3, 3.9), (x, ty3 + .65, 4.6), .07, GR, 5) for x in (ax + .2, bx - .2)]; B.kasten(ax + .9, ty3 - .02, 0, 1.9, .9, .18, SO); B.kasten(ax + 1.1, ty3 - .02, 0, 1.5, .5, .35, SO)
    B.prisma([(ax - .1, 13.0), (bx + .1, 13.0), (bx + .1, ty3 + .1), (ax - .1, ty3 + .1)], 6.68, 6.8, GR, CU, GR); ox, oy, a8 = -11.05, 13.35, 1.72; q = B.ecke(ox, oy, a8)[::-1]
    for i in range(8):
        a, b = q[i], q[(i + 1) % 8]; s = Seite(B, a, b); L = s.L; m = L / 2; mi = (np.array(a) + b) / 2 - [ox, oy]
        if mi[1] < -.5: s.bau(6.75, 11.1, WE); continue
        s.fe(m, 7.1, .85, 1.25, 'r', 2, 3, 'ws', None, .1, GR); s.fe(m, 9.6, .85, 1.0, 'r', 2, 2, 'ws', None, .1, GR); s.bau(6.75, 11.1, WE); [s.bal(u, 6.75, u, 11., .2, .075) for u in (.06, L - .06)]; [s.bal(0, z, L, z, .15, .085) for z in (6.9, 8.55, 9.4, 10.95)]; rosette(s, m, 8.75, .45)
    B.dreh(ox, oy, [(10.9, a8), (11.02, 2.2), (11.15, 2.25)], GR, 8); B.dreh(ox, oy, [(11.13, 2.28), (11.5, 1.75), (12.3, 1.0), (13.2, .1)], ZT, 8)
    # ================= Gartenseite: Veranda, Obergeschoss, Zwerchgiebel =================
    ga, gb = -9.3, 10.6; vy = 11.6; ax5 = [ga + (gb - ga) * (i + .5) / 5 for i in range(5)]
    s = Seite(B, (ga, vy), (gb, vy)); L = s.L; [s.fe(s.U(x), .15, 2.3, 1.7, 's', 4, 2, 'ws', 'hi' if i in (0, 3) else None, .22) for i, x in enumerate(ax5)]
    s.bau(0, Z1, PU); s.band(Z1 - .05); s = Seite(B, (ga, vy - .05), (gb, vy - .05))
    for i, x in enumerate(ax5): s.fe(s.U(x), 2.4 if i == 2 else 3.05, 3.2, 3.05 if i == 2 else 2.4, 's', 4, 4, 'ws', 'hi' if i in (1, 2) else '', .12, GR)
    s.bau(Z1, 6.1, GR); s.band(2.95, .12, .1, GR); s.band(5.95, .24, .16, GR)
    for i in range(6): u = min(max(L * i / 5, .22), L - .22); [B.leiste([s.g(u + d, 2.3), s.g(u + d, 5.8)], .2, .12, 'hex:4f8478', s.N) for d in ((-.2, .2) if 0 < i < 5 else (0,))]
    n = 60; [s.bal(L * (i + .5) / n, 2.3, L * (i + .5) / n, 2.9, .1, .06) for i in range(n) if abs(L * (i + .5) / n - L / 2) > 1.7]
    B.f([(ga - .1, vy + .45, 6.02), (gb + .1, vy + .45, 6.02), (gb + .1, 8.6, 6.55), (ga - .1, 8.6, 6.55)], 'rf'); B.f([(ga - .1, vy + .42, 5.9), (gb + .1, vy + .42, 5.9), (gb + .1, vy - .1, 5.98), (ga - .1, vy - .1, 5.98)], GR); B.leiste([(ga - .1, vy + .45, 5.96), (gb + .1, vy + .45, 5.96)], .2, .08, 'blei', (0, 1, 0))
    s = Seite(B, (XW, 8.7), (XE, 8.7)); X = s.U; [s.fe(X(x), 6.85, 2.35, 1.95, 'b', 3, 2, 'ws', None, .34) for x in ax5]; s.bau(6., 10.0, PU); s.B.leiste([s.g(X(ga), 9.6), s.g(X(gb), 9.6)], .3, .16, GR, s.N)
    for i in range(6): x = min(max(ga + (gb - ga) * i / 5, ga + .3), gb - .3); B.leiste([s.g(X(x), 7.9), s.g(X(x), 9.5)], .26, .16, GR, s.N); [s.zug([(X(x) + k * .1, 8.5), (X(x) + k * .5, 9.1), (X(x) + k * 1.15, 9.42)], .2, .12, GR) for k in ((-1, 1) if 0 < i < 5 else (1,) if i == 0 else (-1,))]
    x = ax5[2]; h = 2.1; yf = 9.35; s = Seite(B, (x - h, yf), (x + h, yf)); L = s.L; m = L / 2; k = 13.55; [s.fe(m + d, 10.75, .7, 1.05, 'b', 2, 2, 'ws', None, .12, GR) for d in (-.46, .46)]; s.bau(9.5, k, WE, [(0, k - 10.), (m, 0), (L, k - 10.), (L, k - 9.5), (0, k - 9.5)]); s.schwelle(9.7); s.bal(.2, 10.62, L - .2, 10.62, .15, .08); s.gitter(.6, L - .6, 9.88, 10.55, 5); s.bal(1.15, 12.0, L - 1.15, 12.0, .15, .08); s.bal(m, 12., m, 13.3, .15, .06); [s.bal(m + q * .98, 10.6, m + q * .98, 12., .15, .065) for q in (-1, 1)]
    B.f([(x - h, 8.6, 9.5), (x + h, 8.6, 9.5), (x + h, yf, 9.5), (x - h, yf, 9.5)], GR)
    for q in (-1, 1): B.f([(x + q * h, yf, 9.5), (x + q * h, 8., 9.5), (x + q * h, 8., 10.2), (x + q * h, yf, 10.2)], WE); B.leiste([(x + q * (h - .2), 8.75, 8.0), (x + q * (h - .2), 9.2, 9.5)], .24, .1, GR, (0, 1, 0)); B.leiste([(x - q * .28, yf + .62, 13.3), (x + q * .55, yf + .62, 14.5)], .2, .1, GR, (0, 1, 0))
    dach(B, x, h + .45, yf + .55, 9.75, 13.7, 8.9, YR + (ZR - 13.7) / 1.134)
    # Terrasse mit Treppen
    t0, t1, ty4 = x - 2.9, x + 2.9, 14.4; B.kasten(t0, vy + .02, 1.88, t1 - t0, ty4 - vy, .27, GR, 'holz', GR); [B.kasten(p - .1, ty4 - .25, 0, .2, .2, 1.9, GR) for p in (t0 + .15, x, t1 - .15)]; B.kasten(t0 + .1, vy + .01, 0, t1 - t0 - .2, ty4 - vy - .5, 1.87, PU); gel((t0, ty4 - .06), (t1, ty4 - .06), 2.14, .95, GR, .22)
    for q, p in ((-1, t0), (1, t1)):
        for i in range(10): B.kasten(min(p + q * .27 * i, p + q * .27 * (i + 1)), ty4 - 1.5, 0, .27, 1.4, 1.95 * (1 - i / 10), GR, 'holz')
        for y in (ty4 - 1.5, ty4 - .1): [B.stab((p, y, 2.1 + v), (p + q * 2.7, y, .2 + v), .05, GR, 5) for v in (.35, .95)]; B.stab((p + q * 2.7, y, 0), (p + q * 2.7, y, 1.2), .06, GR, 5)
        gel((p, vy + .1), (p, ty4 - 1.55), 2.14, .95, GR, .22); B.stab((p - q * .1, ty4 - .1, 2.1), (p - q * .1, ty4 - .1, 4.2), .05, GR, 6); B.dreh(p - q * .1, ty4 - .1, [(4.15, .05), (4.22, .17), (4.4, .22), (4.58, .17), (4.65, .03)], 'lampe', 8, None, 1.)
    # ================= Nordostseite (ohne Foto) =================
    s = Seite(B, (XE, 8.7), (XE, -12.2)); Y = s.U; k = ZR - .15; [s.fe(Y(y), 3.0, 1.9, 2.1, 'r', 3, 3, 'ws') for y in (-4.6, -.6, 3.2, 6.6)]; [s.fe(Y(y), .2, 1.6, 1.45, 'b', 2, 2, 'ws') for y in (-4.6, -.6, 3.2, 6.6)]; s.bau(0, Z2, PU); s.band(Z1)
    s = Seite(B, (XE + .1, 8.7), (XE + .1, -12.2)); L = s.L; m = Y(YR); [s.fe(m + d, 7.4, .85, 1.5, 'r', 2, 3, 'ws', None, .1, GR) for d in (-4.9, -2.45, 0, 2.45, 4.9)]; [s.fe(m + d, 11.1, .8, 1.35, 'r', 2, 3, 'ws', None, .1, GR) for d in (-1.8, -.6, .6, 1.8)]; s.fe(m, 14.7, .8, 1.1, 'r', 2, 2, 'ws', None, .1, GR)
    s.bau(Z2 - .05, k, WE, [(0, k - q1), (m, 0), (Y(-7.), k - ob(-7.) + .15), (L, k - 6.85), (L, k - Z2 + .05), (0, k - Z2 + .05)]); s.schwelle(Z2 + .1); s.schwelle(10.1, .4, m + 8.1); s.schwelle(13.6, m - 3.9, m + 4.4)
    for z, a, b in ((7.2, 7.3, 13.), (9.1, 7.3, 9.4), (10.95, 6.25, 7.1), (12.6, 4.8, 5.45), (15.9, 1.9, 2.15)): s.bal(m - a, z, m + b, z, .18, .08)
    for d in (-6.1, -3.7, -1.2, 1.2, 3.7, 6.1, 7.9): s.bal(m + d, Z2, m + d, 10., .19, .07)
    for d in (-3.6, -2.4, -1.2, 0, 1.2, 2.4, 3.6): s.bal(m + d, 10.2, m + d, 13.5, .17, .07)
    [s.bal(m + d, 7.3, m + d + e, 9., .16, .055) for d, e in ((-7.2, 1.), (7.8, -1.6), (9.6, -1.6))]; [s.bal(m + d, 13.7, m + d, 17.6 if d == 99 else 15.8, .16, .07) for d in (-1.3, 1.3)]; [s.bal(m + e * 5.4, 10.4, m + e * 3.7, 12.5, .16, .055) for e in (-1, 1)]; s.gitter(m - 6., m + 6., 6.4, 7.1, 14); knauf(B, XE + .3, YR, ZR, 1.1)
    # ================= Gauben, Schornsteine =================
    for x in (11.5, 6.3, 1.2): B.gaube((x, -5.4, ob(-5.4) - .15), (0, -1), 1.3, .12, 1.4, GR, ZT, lin([(.65, ob(-5.4)), (.65, ob(-5.4) + .5)]), True)
    B.gaube((-14.5, -4.6, ob(-4.6) - .1), (0, -1), 1.5, .8, 1.6, GR, ZT, fen(.75, ob(-4.6) + .1, 1.05, .5, 'r', 3, 1, 'ws'), False)
    for x in (-6.8, -3.2, 4.4, 8.): B.gaube((x, 7.6, ob(7.6) - .1), (0, 1), 1.3, .8, 1.5, GR, ZT, fen(.65, ob(7.6) + .1, .9, .5, 'r', 2, 1, 'ws'), False)
    for x in (-4.9, 6.2): B.gaube((x, 4.6, ob(4.6) - .12), (0, 1), 1.5, .15, 1.4, GR, ZT, lin([(.75, ob(4.6) + .05), (.75, ob(4.6) + .6)]), True)
    for x, y, w, d, z0, z1 in ((-15.2, -.6, 1.6, .9, 14, 20.), (-10.1, 4.2, 1.0, 1.5, 12, 18.6), (-8.6, 1.6, .9, .9, 16, 19.9)): B.kasten(x - w / 2, y - d / 2, z0, w, d, z1 - z0, BK); B.kasten(x - w / 2 - .08, y - d / 2 - .08, z1 - .35, w + .16, d + .16, .22, BK)
