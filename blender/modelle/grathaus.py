# Rathaus Gehrden (Kirchstraße 1–3): Grundriss OSM, Höhen LGLN (DOM1, Luftbild), Gliederung nach Fotos (Wikimedia Commons, Region Hannover)
# Winkelbau mit Bürgersaal; Stand vor dem Anbau im Norden (Baustelle 2026). Nordseite nach einem Foto, Westseite ohne Beleg
from modell import *
from modell import _bo
BLICK = 4.35; KIRCHE = 0
K, R, D, H = 'bkb', 'eds', 'tl', 'holz'
X0, X1, XI, Y0, Y1 = -23.3, 22.6, -10.5, -13.6, -.7; ZT, ZF = 9.2, 14.3; YF, XF = (Y0 + Y1) / 2, (X0 + XI) / 2
S1, S0 = 9.1, 13.6       # schräge Südseite des Westflügels: y bei XI und bei X0
def glas(u, z, w, h, nx, nz=2, lit=None): return fen(u, z, w, h, 'r', nx, nz, R, lit, .09)
def fassade(L, n, z0=True, tuer_=None, saat=0):       # Achsen mit Ziegelpfeilern, Fensterband unter der Traufe
    e = L / n; t = auf(L / 2, 6.95, L, .22, 'bkb')
    for i in range(n):
        u = e * (i + .5); w = min(e - .75, 3.1); q = ('hi', '', 'dim', 'hi', 'off')[(i * 3 + saat) % 5]
        t += glas(u, .25 if i != tuer_ else .05, w, 2.85 if i != tuer_ else 2.95, 4, 2, 'hi' if i == tuer_ else None) + glas(u, 3.95, w, 2.45, 4, 2, q.strip() or None) + auf(u, 3.75, w + .1, .18, 'bkb')
        t += glas(u, 7.6, e - .16, 1.25, max(3, int(e / .8)), 1, None)
    return t
def ortsgaube(B, p, n, w=3.4, h=2.5):       # dreieckiges Zwerchhaus: verglastes Dreieck, Satteldach läuft in die Dachfläche; p = Fußpunkt der Front (Mitte), n nach außen
    n = np.array(n, float); u = np.array([-n[1], n[0]]); p = np.array(p, float); Q = lambda a, e, z: (*(p[:2] + u * a - n * e), p[2] + z); st = (ZF - ZT) / 6.45; tief = h / st; a = w / 2
    B.f([Q(a, 0, 0), Q(-a, 0, 0), Q(0, 0, h)], R); f = lambda k: [(-a * k, .14), (a * k, .14), (0, .14 + (h - .34) * k)]; B.f([Q(x, -.04, z) for x, z in [(-a + .32, .16), (a - .32, .16), (0, h - .34)]], 'wn', 1.1)
    for x in (-a * .42, 0, a * .42): B.leiste([Q(x, -.07, .16), Q(x, -.07, (h - .34) * (1 - abs(x) / (a - .2)))], .08, .05, R, (*n, 0))
    for s in (1, -1): B.f([Q(s * (a + .28), -.4, -.2), Q(0, -.4, h + .16), Q(0, tief + .3, h + .16), Q(s * (a + .28), .0, -.2)], D); B.f([Q(s * (a + .28), -.4, -.3), Q(0, -.4, h + .06), Q(0, tief, h + .04), Q(s * (a + .28), .0, -.3)], H); B.leiste([Q(s * (a + .28), -.42, -.25), Q(0, -.42, h + .11)], .2, .08, R, (*n, 0)); B.f([Q(s * a, 0, 0), Q(0, 0, h), Q(0, tief, h)], H)
    B.leiste([Q(0, -.4, h + .16), Q(0, tief + .2, h + .16)], .3, .1, D)
def rinne(B, p, q, z, n): B.leiste([(*p, z), (*q, z)], .18, .16, 'blei', (*n, 0))
def winkel(B):
    # Außenwände (Westen → Süden → Osten → Norden)
    B.wand((X0, Y0), (X0, S0), 0, ZT, K, [fassade(S0 - Y0, 7, saat=1)])
    L = math.dist((X0, S0), (XI, S1)); g = lambda L: [t for u, z, w, h in ((1.7, .5, 1.5, 1.6), (1.7, 3.9, 1.5, 1.6), (L / 2 - .4, .6, 1., 2.), (L / 2 - .4, 4., 1., 2.1), (L / 2 - .4, 7.6, 1., 2.1), (L - 2.3, .5, 2.2, 1.7), (L - 2.3, 3.9, 2.2, 1.7), (L - 1.95, 7.6, 3.5, 1.2)) for t in glas(u, z, w, h, 2 if w < 2 else 3 if w < 3 else 5, 2)] + glas(1.5, 7.6, 2.6, 1.2, 4, 1)
    B.giebel((X0, S0), (XI, S1), 0, ZT, ZF, K, [g]); B.wand((XI, S1), (XI, Y1), 0, ZT, K, [fassade(S1 - Y1, 3, saat=2)])
    B.wand((XI, Y1), (X1, Y1), 0, ZT, K, [lambda L: fassade(20.8, 6, tuer_=4, saat=3) + glas(21.9, .3, 1.2, 8.4, 2, 6)])
    B.giebel((X1, Y1), (X1, Y0), 0, ZT, ZF, K, [lambda L: [t for u in (L * .3, L * .7) for z in (.6, 4.) for t in glas(u, z, 1.6, 1.9, 2)] + glas(L / 2, 8., 1.4, 2.2, 2)]); B.wand((X1, Y0), (X0, Y0), 0, ZT, K, [lambda L: fassade(L, 13, saat=4)])
    # Dach
    st = (ZF - ZT) / (6.45); ue = .7; zu = ZT - ue * st + .04; C = (XF, YF, ZF + .04); q = lambda x: S0 + (S1 - S0) * (x - X0) / (XI - X0); g_ = .35; Gs = (XF, q(XF) + g_, ZF + .04); Ge = (X1 + g_, YF, ZF + .04)
    NW, NE, SE, IN, SI, SW = (X0 - ue, Y0 - ue, zu), (X1 + g_, Y0 - ue, zu), (X1 + g_, Y1 + ue, zu), (XI + ue, Y1 + ue, zu), (XI + ue, q(XI + ue) + g_, zu), (X0 - ue, q(X0 - ue) + g_, zu)
    F = [[NW, C, Gs, SW], [NE, Ge, C, NW], [IN, C, Ge, SE], [SI, Gs, C, IN]]
    for f in F: B.f(f, D); B.f([(p[0], p[1], p[2] - .16) for p in f], H)
    for a, b in ((C, Gs), (C, Ge), (NW, C)): B.leiste([a, b], .36, .12, D, (0, 0, 1) if a is C else (-1, -1, 2.))
    B.leiste([(IN[0], IN[1], zu + .03), (C[0], C[1], C[2] + .02)], .4, .05, 'blei', (1, 1, 2.))
    for a, b, n in ((NW, SW, (-1, 0)), (NE, NW, (0, -1)), (IN, SE, (0, 1)), (SI, IN, (1, 0))): B.f([a, b, (*b[:2], zu - .16), (*a[:2], zu - .16)], H); rinne(B, a[:2], b[:2], zu - .02, n)
    for a, b in ((SW, Gs), (Gs, SI), (SE, Ge), (Ge, NE)): B.f([a, b, (*b[:2], b[2] - .3), (*a[:2], a[2] - .3)], R)
    zd = lambda e: ZT + e * st; e = 1.15
    for x in (-16.4, -10.1, -3.9, 2.3, 8.5): ortsgaube(B, (x, Y0 + e, zd(e)), (0, -1))
    ortsgaube(B, (4.2, Y1 - e, zd(e)), (0, 1))
    for y in (-6.8, 3.6, 9.6): ortsgaube(B, (X0 + e, y, zd(e)), (-1, 0))
    ortsgaube(B, (XI - e, 4.6, zd(e)), (1, 0))
    # Solarmodule auf der Südseite
    nn = np.array([0, st, 1.]); P = lambda x, e_, o=.05: (x, Y1 - e_, zd(e_) + .02 + o)
    for x in (-9.2, -6.6, -4., -1.4, 7.6): B.f([P(x, 1.), P(x + 2.3, 1.), P(x + 2.3, 5.4), P(x, 5.4)] if x < 7 else [P(x, 1.), P(x + 1.2, 1.), P(x + 1.2, 5.4), P(x, 5.4)], 'pv'); w = 2.3 if x < 7 else 1.2; [B.leiste([P(x + w * i / (2 if w > 2 else 1), 1., .06), P(x + w * i / (2 if w > 2 else 1), 5.4, .06)], .05, .03, R, nn) for i in range(3 if w > 2 else 2)]; [B.leiste([P(x, 1. + 4.4 * i / 4, .06), P(x + w, 1. + 4.4 * i / 4, .06)], .05, .03, R, nn) for i in range(5)]
    for x, y in ((-13.2, -9.2), (17., -8.8)): B.kasten(x - .35, y - .35, 11.5, .7, .7, 2.9, K, 'blei')
    # Vordach am Eingang
    x = XI + 20.8 / 6 * 4.5; B.kasten(x - 1.9, Y1 - .05, 3.15, 3.8, 1.6, .1, 'glh', 'glh', 'glh'); [B.kasten(x + s * 1.85 - .04, Y1, 3.05, .08, 1.55, .12, R, R, R) for s in (-1, 1)]; B.kasten(x - 2.2, Y1, 0, 4.4, 2., .06, 'dh', 'dh')
def saal(B):       # Bürgersaal auf Pfeilern, Zeltdach mit Glaslaterne
    B.system(16.3, 3.05, .142); a = 6.75; zu, zo, zd, zf = 3.05, 8.9, 10.75, 16.2
    hoch = lambda u, w=1.6: auf(u, 3.78, w + .22, 5.12, R) + glas(u, 3.9, w, 4.95, 2, 4, 'hi')
    B.wand((-a, -a), (-a, a), zu, zo, K, [lambda L: hoch(3.3)]); B.wand((-a, a), (a, a), zu, zo, K, [lambda L: hoch(L * .53)]); B.wand((a, a), (a, -a), zu, zo, K, [lambda L: hoch(L / 2)]); B.wand((a, -a), (-a, -a), zu, zo, K)
    Q = [(-a, -a), (-a, a), (a, a), (a, -a)]; B.f([(*p, zu) for p in Q], 'pl'); b = a - .3; V = [(-b, -b), (-b, b), (b, b), (b, -b)]; B.f([(*p, zo) for p in Q], 'blei'); B.zug(V, zo, zd + .35, R, lambda i, L: glas(L / 2, zo + .1, L - .3, 1.6, 14, 1, 'hi'))
    B.leiste([(*p, zo + .03) for p in Q], .3, .1, 'bkb', None, True)
    # Erdgeschoss: zurückgesetzte Glaswände, Ziegelpfeiler
    c0, c1 = -a + 2.6, a - 2.; g = [(c0 - 2.4, -a + .1), (c0 - 2.4, a - 4.2), (c0, a - 4.2), (c0, a - 2.2), (c1, a - 2.2), (c1, -a + .1)]
    B.zug(g, 0, zu + .02, K, lambda i, L: glas(L / 2, .15, L - .5, 2.7, max(2, int(L / 1.1)), 2, 'hi') if i in (2, 3, 4) else [], False)
    for x in (-a, -a + 3.25, -.45, a - 4.15, a - .9): B.kasten(x, a - .9, 0, .9, .9, zu, K)
    for y in (-a + .1, -1.6, 2.4): B.kasten(a - .9, y, 0, .9, .9, zu, K)
    B.kasten(-a, a - 4.2, 0, .9, 3.4, zu, K)
    B.kasten(-a - .3, -a, 0, 2 * a + .6, 2 * a + .35, .1, 'dh', 'dh')
    # Zeltdach mit weitem Überstand
    ue = 1.2; r = 1.75; st = (zf - zd) / (a - r); z0 = zd - ue * st * .55; E = [(s * (a + ue), t * (a + ue)) for s, t in ((-1, -1), (-1, 1), (1, 1), (1, -1))]; I = [(s * r, t * r) for s, t in ((-1, -1), (-1, 1), (1, 1), (1, -1))]
    for i in range(4):
        p, q, u, v = E[i], E[(i + 1) % 4], I[(i + 1) % 4], I[i]; B.f([(*p, z0), (*q, z0), (*u, zf), (*v, zf)], D); B.f([(*p, z0 - .18), (*q, z0 - .18), (*u, zd + .3), (*v, zd + .3)], H); B.f([(*p, z0 - .18), (*q, z0 - .18), (*q, z0), (*p, z0)], H); n = np.array(p) + q; n = n / np.linalg.norm(n); rinne(B, p, q, z0, n); B.leiste([(*p, z0 - .06), (*v, zf - .06)], .4, .12, D, (*p, 14.))
        B.wand(v, u, zf - .3, zf + .75, R, [q_ for k in range(4) for q_ in auf(r, zf + .02 + k * .18, 2 * r - .1, .08, 'dark')])
    J = [(p[0] * 1.12, p[1] * 1.12) for p in I]; B.prisma(J, zf + .72, zf + .82, R, R, R); B.pyramide(J, zf + .8, (0, 0, zf + 1.75), 'glh')
    # Westseite: Schriftzug, Wappen, Freitreppe
    n = (-1, 0, 0); B.schrift((-a, 3.6, 4.05), n, .5, 'RATHAUS', 'ws', .5, 'sans', .1); W = [(-.62, .75), (.62, .75), (.62, -.05), (.45, -.55), (0, -.9), (-.45, -.55), (-.62, -.05)]; f = lambda u, z, e: (-a - e, 3.6 + u, 6.2 + z)
    B.loch((-a - .22, 3.6 - 1.), (-a - .22, 3.6 + 1.), 0, [(1. + u * 1.15, 6.2 + z * 1.15) for u, z in W], [], .24, 'st'); B.f([f(0, .5, .26), f(.42, .1, .26), f(0, -.6, .26), f(-.42, .1, .26)], 'dh'); [B.leiste([f(0, -.55, .28), f(.32 * math.cos(t), .1 + .5 * math.sin(t), .28)], .06, .05, 'st', n) for t in np.linspace(.2, pi - .2, 5)]
    m = 17; y0, y1 = 2.3, -4.4
    for i in range(m): y = y0 + (y1 - y0) * i / m; z = 3.7 * (i + 1) / m; B.kasten(-a - 1.75, y + (y1 - y0) / m, z - .09, 1.5, .44, .09, 'dh', 'dh', 'dh')
    for x in (-a - 1.8, -a - .25): B.f([(x, y0 + .2, 0), (x, y0 - .3, 0), (x, y1, 3.35), (x, y1, 3.75), (x, y0 + .2, .2)], 'iron'); B.f([(x + .06, y0 + .2, 0), (x + .06, y0 - .3, 0), (x + .06, y1, 3.35), (x + .06, y1, 3.75), (x + .06, y0 + .2, .2)], 'iron'); B.stab((x + .03, y0, 1.15), (x + .03, y1, 4.7), .035, H, 6); [B.stab((x + .03, y0 + (y1 - y0) * k / 8, .1 + 3.55 * k / 8), (x + .03, y0 + (y1 - y0) * k / 8, 1.15 + 3.55 * k / 8), .025, 'iron', 5) for k in range(9)]
    B.kasten(-a - 1.8, y1 - 1.7, 3.55, 1.85, 1.75, .16, 'dh', 'dh', 'dh'); B.f([(-a - .06, y1 - 1.5, 3.72), (-a - .06, y1 - .4, 3.72), (-a - .06, y1 - .4, 5.9), (-a - .06, y1 - 1.5, 5.9)], R); B.f([(-a - .09, y1 - 1.4, 3.8), (-a - .09, y1 - .5, 3.8), (-a - .09, y1 - .5, 5.8), (-a - .09, y1 - 1.4, 5.8)], 'wn', 1.)
    B.kasten(-a - 1.7, y1 - 1.6, 0, .18, .18, 3.6, 'iron'); B.system()
def spinne(B, p, n, h, farbe, dreh=0.):       # grüne Spinne der Installation am Bürgersaal: gerippter Leib, roter Kopf, acht Beine, die an der Wand enden
    n = np.array(n, float); u = np.array([-n[1], n[0]]); c, s = math.cos(dreh), math.sin(dreh); P = lambda a, b, e: (p[0] + u[0] * (a * c - b * s) + n[0] * e, p[1] + u[1] * (a * c - b * s) + n[1] * e, p[2] + a * s + b * c); r = h * .36; e0 = r * .9; k = 7
    for i in range(k):       # Rippen als kurze Trommeln entlang der Körperachse
        b0, b1 = -h / 2 + h * i / k, -h / 2 + h * (i + 1) / k; R = lambda b: r * math.sqrt(max(.05, 1 - (2 * b / h) ** 2 * .93)); q = [(b0, R(b0) * .86), (b0 + h / k * .25, R((b0 + b1) / 2) * 1.02), (b0 + h / k * .75, R((b0 + b1) / 2) * 1.02), (b1, R(b1) * .86)]
        for (ba, ra), (bb, rb) in zip(q, q[1:]):
            for j in range(14): t0, t1 = 2 * pi * j / 14, 2 * pi * (j + 1) / 14; B.f([P(ra * math.cos(t0), ba, e0 + ra * math.sin(t0)), P(ra * math.cos(t1), ba, e0 + ra * math.sin(t1)), P(rb * math.cos(t1), bb, e0 + rb * math.sin(t1)), P(rb * math.cos(t0), bb, e0 + rb * math.sin(t0))], farbe)
    for b, v in ((-h / 2, -1), (h / 2, 1)): B.f([P(r * .24 * math.cos(t), b, e0 + r * .24 * math.sin(t)) for t in np.linspace(0, 2 * pi, 15)[:-1]], farbe)
    m = 8; g = h * .15
    for i in range(m):
        for j in range(m): a0, a1, t0, t1 = -pi / 2 + pi * i / m, -pi / 2 + pi * (i + 1) / m, 2 * pi * j / m, 2 * pi * (j + 1) / m; F = lambda a, t: P(g * math.cos(a) * math.cos(t), h * .56 + g * math.sin(a), e0 + g * math.cos(a) * math.sin(t)); B.f([F(a0, t0), F(a0, t1), F(a1, t1), F(a1, t0)], 'hex:c2401c')
    for v in (-1, 1):
        for a, b, ka, kb in ((.95, 1.25, .42, .95), (1.25, .75, .7, .72), (1.2, .1, .75, .35), (.95, -.55, .62, .05)): Q = [P(v * r * .3, h * .42, e0), P(v * ka * h, kb * h, e0 + h * .42), P(v * a * h, b * h, -.02)]; [B.stab(x, y, .022, 'hex:8f8a45', 6) for x, y in zip(Q, Q[1:])]
def spinnen(B):
    B.system(16.3, 3.05, .142); a = 6.75; spinne(B, (-a, a - 1.75, 7.5), (-1, 0), 1., 'hex:7fd42a', .12); spinne(B, (-a, a - 1.36, 5.3), (-1, 0), 1., 'hex:22a83c', -.1); spinne(B, (-a + 1.4, a, 4.9), (0, 1), 1., 'hex:22a83c', -.2); B.system()
def bau(B): winkel(B); saal(B); spinnen(B)
