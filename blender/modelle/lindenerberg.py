# Wasserhochbehälter Lindener Berg (1878) mit Volkssternwarte: Umriss OSM (w105885762, Häuschen w1094591521/…522), Höhe knapp 10 m (hannover.de)
# Böschungsmauern, Pfeiler, Bogenfries, Schieberhaus und Häuschen nach den Fotos Water_tank_Am_Lindener_Berge…, Water_tank_Hanover_Germany, Wasserbehaelter_Linden, …panoramio (1), Kuppeln nach Terrasse_mit_Kuppeln…, …RaBoe_003 (Wikimedia Commons, nur angesehen)
# Ohne Foto: Stirnseite des Schieberhauses (−y), Dachfläche, genaue Lage der Kuppeln
from modell import *
from modell import _bo
BLICK = .4
NEIG = .30        # erster Blick etwas von oben: Dach mit Sternwarte und Mauern zugleich
X0, X1, Y0, Y1 = -36.3, 36.3, -10.9, 24.1; PU, ZG, DK, NS = 'rz', 'bk', 'bkb', 'dq'
SE = [((X0, Y1), (1, 0), (0, -1), X1 - X0), ((X1, Y1), (0, -1), (-1, 0), Y1 - Y0), ((X1, Y0), (-1, 0), (0, 1), X1 - X0), ((X0, Y0), (0, 1), (1, 0), Y1 - Y0)]
BO = [(.60, 1.5), (1.15, 3.2), (1.72, 5.1), (2.28, 6.9), (3.0, 8.5)]
def bau(B):
    rand = lambda e: [(X0 - e, Y0 - e), (X1 + e, Y0 - e), (X1 + e, Y1 + e), (X0 - e, Y1 + e)]
    B.prisma(rand(.75), 0, .62, NS, NS); B.prisma(rand(.12), .6, 1.5, NS, NS); B.prisma(rand(-3.5), 1., 9.3, 'dark', 'dark')
    for k, (A, U, N, L) in enumerate(SE):
        A, U, N = (np.array(q, float) for q in (A, U, N)); W = lambda u, e, z: (*(A + U * u + N * e), z); frei = lambda u, r=0: not (k == 2 and 28.6 - r < u < 43.4 + r)
        for (e0, z0), (e1, z1) in zip(BO, BO[1:]): B.f([W(e0, e0, z0), W(L - e0, e0, z0), W(L - e1, e1, z1), W(e1, e1, z1)], PU)
        n = round(L / 3.88); w = L / n; o = 2.0; a, b = W(o, o, 0)[:2], W(L - o, o, 0)[:2]; z0 = 6.35; H = []
        for i in range(n):
            for s in (-1, 1):
                u = w * (i + .5) + s * .64 - o
                if .7 < u < L - 2 * o - .7 and frei(u + o): H.append(oeff(u, -.2, .96, 2.45, 'b')); T = np.linspace(0, pi, 7); B.leiste([W(u + o + .60 * math.cos(t), o - .001, z0 + 1.77 + .60 * math.sin(t)) for t in T], .2, .035, 'zi', (*(-N), 0))
        B.loch(a, b, z0, [(0, 0), (L - 2 * o, 0), (L - 2 * o, 3.2), (0, 3.2)], H, .55, ZG); B.f([W(3.02, 3.02, 8.3), W(L - 3.02, 3.02, 8.3), W(L - 3.02, 3.02, 9.4), W(3.02, 3.02, 9.4)], ZG)
        for i in range(int((L - 2 * o) / .42)): u = o + .21 + .42 * i; B.f([W(u - .1, o - .09, 9.14), W(u + .1, o - .09, 9.14), W(u + .1, o - .09, 9.4), W(u - .1, o - .09, 9.4)], 'zi'); B.f([W(u - .1, o, 9.14), W(u + .1, o, 9.14), W(u + .1, o - .09, 9.14), W(u - .1, o - .09, 9.14)], 'zi'); [B.f([W(u + s * .1, o, 9.14), W(u + s * .1, o - .09, 9.14), W(u + s * .1, o - .09, 9.4), W(u + s * .1, o, 9.4)], 'zi') for s in (-1, 1)]
        for e, za, zb, m in ((1.86, 9.40, 9.58, 'zi'), (1.62, 9.58, 9.86, NS)): B.f([W(e, e, za), W(L - e, e, za), W(L - e, e, zb), W(e, e, zb)], m); B.f([W(e, e, za), W(L - e, e, za), W(L - 2.1, 2.1, za), W(2.1, 2.1, za)][::-1], m)
        B.f([W(1.62, 1.62, 9.86), W(L - 1.62, 1.62, 9.86), W(L - 2.9, 2.9, 10.02), W(2.9, 2.9, 10.02)], NS)
        for i in range(1, n):       # Strebepfeiler mit Backsteinkappe
            u = w * i
            if not frei(u, .6): continue
            PR = [(-.08, 1.5), (.0, 2.5), (.72, 5.95)]; b = .56
            for (e0, za), (e1, zb) in zip(PR, PR[1:]):
                B.f([W(u - b, e0, za), W(u + b, e0, za), W(u + b, e1, zb), W(u - b, e1, zb)], PU)
                for s in (-1, 1): B.f([W(u + s * b, e0, za), W(u + s * b, 3.1, za), W(u + s * b, 3.1, zb), W(u + s * b, e1, zb)][::s], PU)
            c, t, e0, e1 = .66, .43, .62, .80; B.f([W(u - c, e0, 5.95), W(u + c, e0, 5.95), W(u + t, e1, 7.2), W(u - t, e1, 7.2)], 'zi'); B.f([W(u - c, e0, 5.95), W(u - c, 2.1, 5.95), W(u + c, 2.1, 5.95), W(u + c, e0, 5.95)], 'zi')
            for s in (-1, 1): B.f([W(u + s * c, e0, 5.95), W(u + s * c, 2.02, 5.95), W(u + s * t, 2.02, 8.35), W(u + s * t, e1, 7.2)][::s], 'zi')
            B.f([W(u - t, e1, 7.2), W(u + t, e1, 7.2), W(u + t, 2.02, 8.35), W(u - t, 2.02, 8.35)], 'zi'); q = [(.62, 7.16), (.62, 7.38), (1.12, 7.72), (1.12, 7.5)]; g = .54
            B.f([W(u - g, *q[0]), W(u + g, *q[0]), W(u + g, *q[1]), W(u - g, *q[1])], NS); B.f([W(u - g, *q[1]), W(u + g, *q[1]), W(u + g, *q[2]), W(u - g, *q[2])], NS); B.f([W(u + g, *q[2]), W(u + g, *q[3]), W(u - g, *q[3]), W(u - g, *q[2])], NS); [B.f([W(u + s * g, *p) for p in q], NS) for s in (-1, 1)]
    B.f([(X0 + 2.9, Y0 + 2.9, 10.02), (X1 - 2.9, Y0 + 2.9, 10.02), (X1 - 2.9, Y1 - 2.9, 10.02), (X0 + 2.9, Y1 - 2.9, 10.02)], 'gras')
    for x in np.arange(-28, 29, 9.3): [B.stab((x, y, 9.9), (x, y, 11.5), .018, 'zugs', 4) for y in (Y0 + 2.4, Y1 - 2.4)]
    # ---- Sternwarte auf dem Dach ----
    B.kasten(-10.5, 13.2, 10.0, 21., 7.6, .12, 'be', 'pave'); z = 10.12       # Terrasse mit rötlichbraunen Platten (Volkssternwarte_Hannover_Eingang_zwei_Kuppeln.jpg)
    P = [(-10.3, 13.4), (10.3, 13.4), (10.3, 20.6), (-10.3, 20.6)]
    for a, b in zip(P, P[1:] + P[:1]):
        [B.stab((*a, z + h), (*b, z + h), r, 'zugs', 5) for h, r in ((1.05, .03), (.15, .018), (.45, .012), (.75, .012))]; m = round(math.dist(a, b) / 1.6); [B.stab((*(np.array(a) + (np.array(b) - a) * i / m), z), (*(np.array(a) + (np.array(b) - a) * i / m), z + 1.05), .025, 'zugs', 5) for i in range(m)]
    for x, y, r, h, m, wd in ((-4.6, 17., 2.85, 2.25, 'zugs', 1.9), (3.9, 17., 1.95, 2.3, 'mil', 2.6)):
        k = 44; B.dreh(x, y, [(z, r - .12), (z + h, r - .12)], 'zugs', k); [B.leiste([(x + (r - .10) * math.cos(t), y + (r - .10) * math.sin(t), z + .05), (x + (r - .10) * math.cos(t), y + (r - .10) * math.sin(t), z + h - .1)], .11, .05, 'zugs', (math.cos(t), math.sin(t), 0)) for t in np.arange(k) * 2 * pi / k]
        B.dreh(x, y, [(z + h - .02, r - .1), (z + h, r + .12), (z + h + .3, r + .12), (z + h + .34, r)], m, 0); G = [(z + h + .34 + r * math.sin(t), max(.01, r * math.cos(t))) for t in np.linspace(0, pi / 2, 13)]; B.dreh(x, y, G, m, 0)
        for t in np.arange(12) * pi / 6:       # Nähte der Kuppel
            L = [(x + (q + .005) * math.cos(t), y + (q + .005) * math.sin(t), g) for g, q in G[:-1]]; [B.leiste([p, s], .04, .025, m, (math.cos(t), math.sin(t), .6)) for p, s in zip(L, L[1:])]
        q = np.array([math.cos(wd), math.sin(wd)]); s_ = np.array([-q[1], q[0]]); br = r * .27; T = np.linspace(.03, pi / 2 + .32, 13); S = lambda t, e, d: (*(np.array([x, y]) + q * (r + d) * math.cos(t) + s_ * e), z + h + .34 + (r + d) * math.sin(t))       # Spaltschieber
        for a, b in zip(T, T[1:]): f = [S(a, -br, .10), S(a, br, .10), S(b, br, .10), S(b, -br, .10)]; B.f(f, m); [B.f([S(a, e, .10), S(b, e, .10), S(b, e, -.18), S(a, e, -.18)], 'zugs') for e in (-br, br)]
        B.f([S(T[0], -br, .1), S(T[0], br, .1), S(T[0], br, -.15), S(T[0], -br, -.15)], 'zugs'); B.f([S(T[-1], -br, .1), S(T[-1], br, .1), S(T[-1], br, -.18), S(T[-1], -br, -.18)], 'zugs')
        w = wd - pi if False else -pi / 2; q = np.array([math.cos(w), math.sin(w)]); s_ = np.array([-q[1], q[0]]); K = lambda e, d, g: (*(np.array([x, y]) + q * (r + d) + s_ * e), z + g); B.f([K(-.45, .04, .15), K(.45, .04, .15), K(.45, .04, 2.1), K(-.45, .04, 2.1)], 'hex:5f7fa3'); [B.f([K(e, .04, .15), K(e, -.35, .15), K(e, -.35, 2.1), K(e, .04, 2.1)], 'zugs') for e in (-.45, .45)]; B.f([K(-.45, .04, 2.1), K(.45, .04, 2.1), K(.45, -.35, 2.1), K(-.45, -.35, 2.1)], 'zugs'); B.f([K(-.5, .09, 2.13), K(.5, .09, 2.13), K(.5, .09, 2.21), K(-.5, .09, 2.21)], 'dbr')
    B.kasten(-.7, 15.6, z, 1.3, 1.3, .95, 'rf', 'zugs')
    # ---- Schieberhaus ----
    a0, a1, yv, yh, zp = -6.45, 6.95, -22.7, -7.6, 7.7
    ZR = []
    def merk(u, z, w, h, k, art='b'): o = _bo(w + 2 * k, h + k, art); ZR.append([(u + x, z + y) for x, y in o[1:] + o[:1]]); return []       # Bogenrahmen später als eigene Leisten: in die Wand geschnitten blieben dort Ecken ohne Licht
    def zier(a, b, L):       # gemerkte Rahmen und Bogenfries vor die Wand setzen
        a, b = np.array(a, float), np.array(b, float); u = (b - a) / L; n = np.array([u[1], -u[0]]) * -1.; k = round((L - .2) / .52); w = (L - .2) / k; g = lambda q: [(*(a + u * x), z) for x, z in q]
        for q in ZR: B.leiste(g(q), .1, .05, ZG, (*n, 0))
        for i in range(k): B.leiste(g([(.1 + w * (i + .5) + w / 2 * math.cos(v), 6.75 + w / 2 * math.sin(v)) for v in np.linspace(pi, 0, 6)]), .1, .06, ZG, (*n, 0))
        for z in (7.12,): B.leiste(g([(.02, z), (L - .02, z)]), .12, .07, ZG, (*n, 0))
        ZR.clear()
    def paar(u, z, h=1.55): return fen(u - .42, z, .5, h, 'b', 1, 3, 'dark', None, .04) + fen(u + .42, z, .5, h, 'b', 1, 3, 'dark', None, .04) + merk(u - .42, z, .5, h, .1) + merk(u + .42, z, .5, h, .1)
    def fries(L): return [] 
    def seite(L, um):
        t = fries(L); f = (lambda u: L - u) if um else (lambda u: u); t += tuer(f(2.9), .75, 1.4, 2.35) + merk(f(2.9), .75, 1.4, 2.35, .18) + paar(f(2.9), 4.5) + paar(f(5.9), 4.5) + paar(f(5.9), 1.7) + paar(f(8.2), 4.5, 1.2) + paar(f(8.2), 1.7)
        return t
    L = yh - yv; [B.wand(p, q, 6.3, zp - .37, ZG) for p, q in (((a1, yh), (a1, yv)), ((a1, yv), (a0, yv)), ((a0, yv), (a0, yh)))]; B.wand((a1, yh), (a1, yv), 0, 6.3, ZG, seite(L, True)); zier((a1, yh), (a1, yv), L); B.wand((a0, yv), (a0, yh), 0, 6.3, ZG, seite(L, False)); zier((a0, yv), (a0, yh), L); L = a1 - a0; m = L / 2
    B.wand((a1, yv), (a0, yv), 0, 6.3, ZG, fries(L) + tuer(m, .8, 1.9, 2.9, 'g') + merk(m, .8, 1.9, 2.9, .25, 'g') + paar(m - 3.1, 1.7) + paar(m + 3.1, 1.7) + [q for u in (-3.1, 0, 3.1) for q in paar(m + u, 4.5)]); zier((a1, yv), (a0, yv), L)
    for y in (yv + 4.35, yv + 7.1) if False else (yh - (yh - yv - 4.35), yh - (yh - yv - 7.1)): [B.kasten(x, y - .25, .8, .13, .5, 5.5, ZG) for x in (a1 - .02, a0 - .11)]
    for x in (a0 + m - 1.75, a0 + m + 1.75): B.kasten(x - .2, yv - .11, .8, .4, .13, 5.5, ZG)
    for z, h, e, mt in ((0, .82, .13, NS), (4.15, .13, .05, DK), (6.35, .14, .05, DK)):       # Sockel und dunkle Bänder als eigene Leisten
        [B.kasten(x, yv + 1.2, z, e + .02, yh - yv - 1.2, h, mt) for x in (a1 - .02, a0 - e)]
        xs = [a0 + 1.6, a0 + m - 1.25, a0 + m + 1.25, a1 - 1.6] if z < 1 else [a0 + 1.6, a1 - 1.6]
        [B.kasten(p, yv - e, z, q - p, e + .02, h, mt) for p, q in zip(xs[::2], xs[1::2])]
    B.kasten(a0 + .3, yv + .3, .1, a1 - a0 - .6, 12, zp - .5, 'dark', 'dark'); B.f([(a0, yv, zp - .35), (a1, yv, zp - .35), (a1, yh + 1, zp - .35), (a0, yh + 1, zp - .35)], 'rf')
    for p, q in (((a1, yh), (a1, yv)), ((a1, yv), (a0, yv)), ((a0, yv), (a0, yh))):       # Zinnenkranz
        p, q = np.array(p, float), np.array(q, float); l = math.dist(p, q); u = (q - p) / l; n = np.array([-u[1], u[0]]); k = round(l / .62)
        B.f([(*(p + n * .32), zp), (*(q + n * .32), zp), (*(q + n * .32), zp - .35), (*(p + n * .32), zp - .35)], ZG); B.f([(*p, zp), (*q, zp), (*(q + n * .32), zp), (*(p + n * .32), zp)], NS)
        for i in range(k): c = p + u * l * (i + .5) / k; g = [c - u * .18 - n * .03, c + u * .18 - n * .03, c + u * .18 + n * .3, c - u * .18 + n * .3]; B.prisma([tuple(v) for v in g], zp + .005, zp + .3, ZG, NS)
    def achteck(x, y, r, z0, z1, teile=None, d=0.):
        q = B.ecke(x, y, r, 8, d + pi / 8); B.zug(q, z0, z1, ZG, teile); s = 2 * r * math.tan(pi / 8)
        for i, p in enumerate(q): v = (np.array(p) - [x, y]); v /= np.linalg.norm(v); [B.leiste([(p[0], p[1], a), (p[0], p[1], b)], .22, .05, DK, (*v, 0)) for a, b in zip(np.arange(z0 + .85, z1, .001 + (z1 - z0 - .85) / 6)[:6], np.arange(z0 + .85, z1 + .1, .001 + (z1 - z0 - .85) / 6)[1:7])]
        return q, s
    def haube(x, y, r, z0, z1, ue, laterne):
        B.dreh(x, y, [(z0 - .5, r + .02), (z0 - .38, r + .12), (z0 - .2, r + .14), (z0 - .1, r + ue * .7), (z0, r + ue * .7)], DK, 8); B.dreh(x, y, [(z0, r + ue), (z0 + .08, r + ue), (z0 + (z1 - z0) * .5, (r + ue) * .56), (z1, .32)], 'sl', 8)
        q = B.ecke(x, y, r + ue, 8, pi / 8); [B.leiste([(*p, z0 + .08), (x + (p[0] - x) * .56, y + (p[1] - y) * .56, z0 + (z1 - z0) * .5), (x + (p[0] - x) * .32 / (r + ue), y + (p[1] - y) * .32 / (r + ue), z1)], .13, .04, 'blei', (p[0] - x, p[1] - y, r)) for p in q]
        if laterne: B.dreh(x, y, [(z1 - .05, .42), (z1 + .1, .46), (z1 + .2, .34), (z1 + .85, .34), (z1 + .95, .52), (z1 + 1.05, .50), (z1 + 3.1, .05), (z1 + 3.2, .12), (z1 + 3.4, .02)], 'cu', 8); [B.f([(x + .36 * math.cos(t - .22), y + .36 * math.sin(t - .22), z1 + .3), (x + .36 * math.cos(t + .22), y + .36 * math.sin(t + .22), z1 + .3), (x + .36 * math.cos(t + .22), y + .36 * math.sin(t + .22), z1 + .75), (x + .36 * math.cos(t - .22), y + .36 * math.sin(t - .22), z1 + .75)], 'dark') for t in np.arange(8) * pi / 4]
        else: B.dreh(x, y, [(z1 - .05, .36), (z1 + .05, .4), (z1 + .15, .24), (z1 + .6, .24), (z1 + .68, .34), (z1 + .95, .16), (z1 + 1.25, .03), (z1 + 1.3, .09), (z1 + 1.42, .01)], 'cu', 8)
    for x in (a0 + .35, a1 - .35):
        y = yv - .1; achteck(x, y, 1.42, 0, 8.75, lambda i, l: auf(l / 2, .02, l, .8, NS) + auf(l / 2, 4.15, l, .13, DK) + auf(l / 2, 6.35, l, .14, DK) + ([] if i % 2 else fen(l / 2, 4.9, .3, 1.1, 'b', 1, 1, 'dark', 'off', .04)) + bogenfries(7.75, .06, l - .06, .5)); haube(x, y, 1.42, 8.75, 13.0, .22, True)
    for x, y in ((31.98, -16.55), (-31.6, -16.7)):
        def t(i, l):
            q = auf(l / 2, .02, l, .55, NS) + auf(l / 2, 2.05, l, .12, DK) + bogenfries(4.35, .08, l - .08, .42)
            if i == T0: return q + auf(l / 2, .5, 1.7, 3.35, DK, 'g') + tuer(l / 2, .55, 1.2, 1.75, 's') + auf(l / 2, 2.45, .95, .95, 'zi', 'o') + lin([(l / 2 + .3 * math.cos(v) + .12 * math.cos(3 * v), 2.92 + .3 * math.sin(v) + .0 * v) for v in np.linspace(0, 2 * pi, 19)[:-1]], True) + bogen(l / 2, .5, 1.45, 3.1, .12, 'g')
            return q + (fen(l / 2 - .32, 2.4, .36, 1.35, 'g', 1, 2, 'dark', None, .04) + fen(l / 2 + .32, 2.4, .36, 1.35, 'g', 1, 2, 'dark', None, .04) + bogen(l / 2 - .32, 2.4, .36, 1.35, .09, 'g') + bogen(l / 2 + .32, 2.4, .36, 1.35, .09, 'g') if i % 2 == T0 % 2 else [])
        q = B.ecke(x, y, 2.98, 8, pi / 8 * 2); T0 = min(range(8), key=lambda i: q[i][1] + q[(i + 1) % 8][1]); achteck(x, y, 2.98, 0, 4.95, t); haube(x, y, 2.98, 4.95, 10.1, .42, False); B.dreh(x, y, [(.1, 2.6), (4.8, 2.6)], 'dark', 8)
    # Gartenmauer mit Pfosten und Gittern vor dem Hof
    for s, xa, xb in ((1, 7.8, 28.2), (-1, -28., -7.6)):
        xs = np.linspace(xa, xb, 7)
        for x in xs: B.kasten(x - .27, -22.9, 0, .54, .54, 1.55, ZG); B.pyramide([(x - .33, -22.3), (x + .33, -22.3), (x + .33, -22.96), (x - .33, -22.96)], 1.55, (x, -22.63, 1.95), NS)
        for p, q in zip(xs, xs[1:]): [B.stab((p + .27, -22.63, h), (q - .27, -22.63, h), .022, 'iron', 5) for h in (.3, 1.25)]; [B.stab((x, -22.63, .12), (x, -22.63, 1.42), .014, 'iron', 4) for x in np.arange(p + .45, q - .3, .2)]
