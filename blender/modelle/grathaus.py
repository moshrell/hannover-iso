# Rathaus Gehrden (Kirchstraße 1–3): Grundriss OSM, Höhen LGLN (DOM1, Luftbild), Gliederung nach Fotos (Wikimedia Commons, Region Hannover)
# Winkelbau mit Bürgersaal; Stand vor dem Anbau im Norden (Baustelle 2026). Achsen der Nordseite aus dem Baustellenfoto vom August 2026 zurückgerechnet, Westseite ohne Beleg (Fenster wie an Hof- und Nordseite dieses Flügels)
from modell import *
from modell import _bo
BLICK = 4.35; KIRCHE = 0
K, R, D, H, Z, G_ = 'bkd', 'hex:857d6c', 'tl', 'holz', 'bkd', 'hex:5a554a'       # roter Klinker, Fensterrahmen graubraun, Pfannen, Holz, Rollschicht, Stahl der Treppe
X0, X1, XI, Y0, Y1 = -23.3, 22.6, -10.5, -13.6, -.7; ZT, ZF = 9.2, 14.3; YF, XF = (Y0 + Y1) / 2, (X0 + XI) / 2
S1, S0 = 9.1, 13.6       # schräge Südseite des Westflügels: y bei XI und bei X0
def glas(u, z, w, h, nx, nz=2, lit=None): return fen(u, z, w, h, 'r', nx, nz, R, lit, .09)
def fassade(L, n, z0=True, tuer_=None, saat=0):       # Achsen mit Ziegelpfeilern, Fensterband unter der Traufe
    e = L / n; t = auf(L / 2, 7.3, L - .02, .24, Z)
    for i in range(n):
        u = e * (i + .5); w = min(e - .75, 3.1); q = ''
        t += glas(u, .25 if i != tuer_ else .05, w, 2.85 if i != tuer_ else 2.95, 4, 2, 'hi' if i == tuer_ else None) + glas(u, 3.95, w, 2.45, 4, 2, q.strip() or None) + auf(u, 3.72, w + .1, .2, Z)
        t += glas(u, 7.6, e - .16, 1.25, max(3, int(e / .8)), 1, None)
    return t
def klein(L, n, saat=0, von=0.):       # Büroachsen des Westflügels und der Nordseite: Brüstungsfenster 2,2 m breit, Band unter der Traufe
    e = (L - von) / n; t = auf((L + von) / 2, 7.3, L - von - .02, .24, Z)
    for i in range(n):
        u = von + e * (i + .5); q = ''
        for z, l in ((.8, None), (4., q.strip() or None)): t += glas(u, z, 2.2, 1.8, 4, 1, l) + auf(u, z + 1.82, 2.5, .24, Z) + auf(u, z - .13, 2.3, .09, R)
        t += glas(u, 7.6, e - .16, 1.25, 4, 1, None)
    return t
def nord(L):       # von Osten: Ziegelfeld, schmale Fenster (für den Anbau zugemauert), Treppenhaus aus Glas, breites Fenster, zehn Büroachsen; im Obergeschoss ein Doppelfenster
    t = [q for z, h in ((.8, 1.8), (4., 1.8), (7.5, 1.3)) for q in glas(4.05, z, 1.3, h, 2, 1)] + glas(6.45, .12, 2.6, 8.75, 2, 9, '') + glas(10., .8, 2.6, 1.8, 3, 1) + glas(10., 4., 2.6, 1.8, 3, 1) + glas(10., 7.6, 3.2, 1.25, 4, 1)
    a = 11.95; t += klein(L, 10, 2, a); e = (L - a) / 10; return t + glas(a + e * 2, 4., 1.02, 1.8, 2, 1, 'hi')
def ortsgaube(B, p, n, w=4., h=2.75):       # dreieckiges Zwerchhaus: verglastes Dreieck, Satteldach läuft in die Dachfläche; p = Fußpunkt der Front (Mitte), n nach außen
    n = np.array(n, float); u = np.array([-n[1], n[0]]); p = np.array(p, float); Q = lambda a, e, z: (*(p[:2] + u * a - n * e), p[2] + z); st = (ZF - ZT) / 6.45; tief = h / st; a = w / 2
    B.f([Q(a, 0, 0), Q(-a, 0, 0), Q(0, 0, h)], R); B.f([Q(x, -.04, z) for x, z in [(-a + .62, .2), (a - .62, .2), (0, h - .62)]], 'wn', .8)
    for x in (-a * .42, -a * .16, a * .16, a * .42): B.leiste([Q(x, -.06, .2), Q(x, -.06, .2 + (h - .82) * (1 - abs(x) / (a - .62)))], .09, .05, R, (*n, 0))
    for s in (1, -1): B.f([Q(s * (a + .28), -.4, -.2), Q(0, -.4, h + .16), Q(0, tief + .3, h + .16), Q(s * (a + .28), .0, -.2)], D); B.f([Q(s * (a + .28), -.4, -.3), Q(0, -.4, h + .06), Q(0, tief, h + .04), Q(s * (a + .28), .0, -.3)], H); B.leiste([Q(s * (a + .28), -.385, -.25), Q(0, -.385, h + .08)], .3, .08, R, (*n, 0)); B.f([Q(s * a, 0, 0), Q(0, 0, h), Q(0, tief, h)], H)
    B.leiste([Q(0, -.4, h + .16), Q(0, tief + .2, h + .16)], .3, .1, D); [B.f([Q(x, -.41, z) for x, z in ((-.15, h + .02), (.15, h + .02), (.15, h + .26), (-.15, h + .26))][::v], D) for v in (1, -1)]
def rinne(B, p, q, z, n):       # Kastenrinne, rundum geschlossen, 3 cm unter die Pfannen geschoben
    n = np.array(n, float); n /= np.linalg.norm(n); C = [(-.03, -.1), (.15, -.1), (.15, .05), (-.03, .05)]; T = lambda k, c: (k[0] + n[0] * c[0], k[1] + n[1] * c[0], z + c[1])
    for v in (1, -1): B.f([T(p, c) for c in C][::v], 'blei'); B.f([T(q, c) for c in C][::v], 'blei')
    u = np.array(q, float) - p; v = 1 if u[0] * n[1] - u[1] * n[0] < 0 else -1
    for a, b in zip(C, C[1:] + C[:1]): B.f([T(p, a), T(q, a), T(q, b), T(p, b)][::v], 'blei'); B.f([T(p, a), T(q, a), T(q, b), T(p, b)][::-v], 'blei')
def winkel(B):
    # Außenwände (Westen → Süden → Osten → Norden)
    B.wand((X0, Y0), (X0, S0), 0, ZT, K, [klein(S0 - Y0, 7, 1)])
    L = math.dist((X0, S0), (XI, S1)); g = lambda L: [t for u, z, w, h in ((1.7, .5, 1.5, 1.6), (1.7, 3.9, 1.5, 1.6), (L / 2 - .4, .6, 1., 2.), (L / 2 - .4, 4., 1., 2.1), (L / 2 - .4, 7.6, 1., 2.1), (L - 2.3, .5, 2.2, 1.7), (L - 2.3, 3.9, 2.2, 1.7), (L - 1.95, 7.6, 3.5, 1.2)) for t in glas(u, z, w, h, 2 if w < 2 else 3 if w < 3 else 5, 2)] + glas(1.5, 7.6, 2.6, 1.2, 4, 1)
    B.giebel((X0, S0), (XI, S1), 0, ZT, ZF, K, [g]); B.wand((XI, S1), (XI, Y1), 0, ZT, K, [klein(S1 - Y1, 3, 2)])
    B.wand((XI, Y1), (X1, Y1), 0, ZT, K, [lambda L: fassade(19.1, 6, tuer_=4, saat=3) + glas(19.85, .3, 1., 8.55, 2, 7, '')])
    B.giebel((X1, Y1), (X1, Y0), 0, ZT, ZF, K, [lambda L: [t for u in (L * .3, L * .7) for z in (.6, 4.) for t in glas(u, z, 1.6, 1.9, 2)] + glas(L / 2, 8., 1.4, 2.2, 2)]); B.wand((X1, Y0), (X0, Y0), 0, ZT, K, [nord])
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
    ortsgaube(B, (3.9, Y1 - e, zd(e)), (0, 1))
    for y in (-6.8, 3.6, 9.6): ortsgaube(B, (X0 + e, y, zd(e)), (-1, 0))
    ortsgaube(B, (XI - e, 6.1, zd(e)), (1, 0))
    # Solarmodule auf der Südseite
    nn = np.array([0, st, 1.]); P = lambda x, e_, o=.05: (x, Y1 - e_, zd(e_) + .02 + o)
    for x, w in ((-7.15, 2.3), (-4.6, 2.3), (-2.05, 2.3), (.5, 1.2), (7.6, 1.2)):
        m = 2 if w > 2 else 1; B.f([P(x, .9), P(x + w, .9), P(x + w, 5.7), P(x, 5.7)], 'pv')
        for i in range(m + 1): B.leiste([P(x + w * i / m, .9, .07), P(x + w * i / m, 5.7, .07)], .05, .04, 'eds', nn)
        for i in range(5): B.leiste([P(x, .9 + 4.8 * i / 4, .085), P(x + w, .9 + 4.8 * i / 4, .085)], .05, .04, 'eds', nn)
    B.kasten(-9.7, -7.75, 13.6, .9, .6, 1.35, 'kc', 'blei')       # heller Lüfter am First
    for x, y in ((17., -8.8),): B.kasten(x - .35, y - .35, 11.5, .7, .7, 2.9, K, 'blei')
    # Vordach am Eingang
    x = XI + 19.1 / 6 * 4.5; V = lambda u, e, z: (x + u, Y1 + e, z)       # geneigtes Glasdach auf Stahlrippen
    for v in (1, -1): B.f([V(-1.85, .02, 3.58), V(1.85, .02, 3.58), V(1.85, 1.5, 3.2), V(-1.85, 1.5, 3.2)][::v], 'glf')
    for u in np.linspace(-1.85, 1.85, 6): B.stab(V(u, -.05, 3.55), V(u, 1.52, 3.155), .035, G_, 6)
    B.stab(V(-1.88, 1.5, 3.16), V(1.88, 1.5, 3.16), .045, G_, 6); B.stab(V(-1.88, .03, 3.54), V(1.88, .03, 3.54), .045, G_, 6)
    B.kasten(x - 2.1, Y1, 0, 4.2, 2., .06, 'dh', 'dh'); B.kasten(7.2, Y1 - .02, 0, 3.2, 4.4, .04, 'dh', 'dh')       # Platten am Eingang und unter der Treppe
def saal(B):       # Bürgersaal auf Pfeilern, Zeltdach mit Glaslaterne
    B.system(16.3, 3.05, .142); a = 6.75; zu, zo, zd, zf = 3.05, 8.9, 10.75, 16.2
    def mauer(p, q, um, w):       # Ziegelwand in zwei Scheiben, dazwischen das hohe Fenster 35 cm zurück; es läuft oben in das Glasband
        p, q = np.array(p, float), np.array(q, float); L = math.dist(p, q); u = (q - p) / L; n = np.array([-u[1], u[0]]); P = lambda x, e: tuple(p + u * x - n * e); x0, x1 = um - w / 2, um + w / 2; zs = 3.85; d = .35
        k = lambda l: auf(l / 2, zo - .27, l - .02, .24, Z); B.wand(p, P(x0, 0), zu, zo, K, [k(x0)]); B.wand(P(x1, 0), q, zu, zo, K, [k(L - x1)]); B.wand(P(x0, 0), P(x1, 0), zu, zs, K)
        for x, v in ((x0, 1), (x1, -1)): B.f([(*P(x, 0), zs), (*P(x, d), zs), (*P(x, d), zo), (*P(x, 0), zo)][::v], K); B.f([(*P(x, d), zs), (*P(x, 0), zs), (*P(x, 0), zo), (*P(x, d), zo)][::v], K)
        B.f([(*P(x0, -.04), zs), (*P(x1, -.04), zs), (*P(x1, d), zs + .03), (*P(x0, d), zs + .03)], R); B.f([(*P(x0, -.04), zs - .06), (*P(x1, -.04), zs - .06), (*P(x1, -.04), zs), (*P(x0, -.04), zs)], R)
        B.wand(P(x0, d), P(x1, d), zs - .05, zo + .1, R, [glas(w / 4 + .02, zs + .08, w / 2 - .12, zo - zs - .1, 2, 5, 'hi') + glas(w * 3 / 4 - .02, zs + .08, w / 2 - .12, zo - zs - .1, 2, 5, 'hi')])
    mauer((-a, -a), (-a, a), 7.15, 1.8); mauer((-a, a), (a, a), a, 2.2); mauer((a, a), (a, -a), a, 1.8); B.wand((a, -a), (-a, -a), zu, zo, K)
    Q = [(-a, -a), (-a, a), (a, a), (a, -a)]; B.f([(*p, zu) for p in Q], 'pl'); b = a - .3; V = [(-b, -b), (-b, b), (b, b), (b, -b)]; B.f([(*p, zo) for p in Q], 'blei'); B.zug(V, zo, zd + .35, R, lambda i, L: glas(L / 2, zo + .1, L - .3, 1.6, 14, 1, 'hi'))
    [B.stab((x, y, zo), (x, y, zd + .3), .09, R, 8) for t in (-a + .16, -a / 2, 0, a / 2, a - .16) for x, y in ((t, a - .14), (-a + .14, t), (a - .14, t))]
    # Erdgeschoss: zurückgesetzte Glaswände, Ziegelpfeiler
    c0, c1 = -a + 2.6, a - 2.; g = [(c0 - 2.4, -a + .1), (c0 - 2.4, a - 4.2), (c0, a - 4.2), (c0, a - 2.2), (c1, a - 2.2), (c1, -a + .1)]
    B.zug(g, 0, zu + .02, K, lambda i, L: glas(L / 2, .15, L - .5, 2.7, max(2, int(L / 1.1)), 2, 'hi') if i in (2, 3, 4) else [], False)
    for x in (-a + .02, -a + 3.25, -.45, a - 4.15, a - .92): B.kasten(x, a - .92, 0, .9, .9, zu + .06, K)
    for y in (-a + .1, -1.6, 2.4): B.kasten(a - .92, y, 0, .9, .9, zu + .06, K)
    B.kasten(-a + .04, a - 4.1, 0, .8, .9, zu + .06, K); B.kasten(-a + .06, -a + .06, 0, .5, 9.5, zu + .06, K)
    B.kasten(-a - .3, -a, 0, 2 * a + .6, 2 * a + .35, .1, 'dh', 'dh')
    # Zeltdach mit weitem Überstand
    ue = 1.2; r = 1.75; st = (zf - zd) / (a - r); z0 = zd - ue * st * .55; E = [(s * (a + ue), t * (a + ue)) for s, t in ((-1, -1), (-1, 1), (1, 1), (1, -1))]; I = [(s * r, t * r) for s, t in ((-1, -1), (-1, 1), (1, 1), (1, -1))]
    for i in range(4):
        p, q, u, v = E[i], E[(i + 1) % 4], I[(i + 1) % 4], I[i]; B.f([(*p, z0), (*q, z0), (*u, zf), (*v, zf)], D); B.f([(*p, z0 - .18), (*q, z0 - .18), (*u, zd + .3), (*v, zd + .3)], H); B.f([(*p, z0 - .18), (*q, z0 - .18), (*q, z0), (*p, z0)], H); n = np.array(p) + q; n = n / np.linalg.norm(n); rinne(B, p, q, z0, n); B.leiste([(*p, z0 - .13), (*v, zf - .13)], .4, .2, D, (*p, 14.))
        B.wand(v, u, zf - .3, zf + .75, R, [q_ for k in range(4) for q_ in auf(r, zf + .02 + k * .18, 2 * r - .1, .08, 'dark')])
    J = [(p[0] * 1.12, p[1] * 1.12) for p in I]; B.prisma(J, zf + .72, zf + .82, R, R, R); B.pyramide(J, zf + .8, (0, 0, zf + 1.75), 'glh')
    # Westseite: Schriftzug, Wappen, Freitreppe
    n = (-1, 0, 0); B.schrift((-a, 4.7, 4.02), n, .42, 'RATHAUS', 'ws', 0., 'sans', .08); W = [(-.62, .75), (.62, .75), (.62, -.05), (.45, -.55), (0, -.9), (-.45, -.55), (-.62, -.05)]; f = lambda u, z, e: (-a - e, 4.7 + u, 6. + z)
    B.loch((-a - .22, 4.7 - 1.), (-a - .22, 4.7 + 1.), 0, [(1. + u * 1.15, 6. + z * 1.15) for u, z in W], [], .24, 'st'); e0 = .22       # Sandsteinwappen: Burg mit drei Türmen über gekreuzten Balken
    for g_, d in (([(-.5, .02), (.5, .02), (.5, .3), (.3, .3), (.3, .42), (.16, .42), (.16, .66), (-.16, .66), (-.16, .42), (-.3, .42), (-.3, .3), (-.5, .3)], .07), ([(-.42, -.02), (-.3, -.02), (.3, -.5), (.18, -.55)], .05), ([(.42, -.02), (.3, -.02), (-.3, -.5), (-.18, -.55)], .055)): B.loch((-a - .22 - d, 4.7 - 1.), (-a - .22 - d, 4.7 + 1.), 0, [(1. + u, 6. + z) for u, z in g_], [], d + .02, 'sg')
    B.f([f(-.09, .1, .3), f(.09, .1, .3), f(.09, .28, .3), f(-.09, .28, .3)], 'dh')
    m = 17; y0, y1 = 2.9, -1.1
    for i in range(m): y = y0 + (y1 - y0) * i / m; z = 3.7 * (i + 1) / m; B.kasten(-a - 1.75, y + (y1 - y0) / m, z - .07, 1.5, .29, .07, 'dh', 'dh', 'dh')
    for x in (-a - 1.8, -a - .25): B.f([(x, y0 + .2, 0), (x, y0 - .3, 0), (x, y1, 3.35), (x, y1, 3.75), (x, y0 + .2, .2)], G_); B.f([(x + .06, y0 + .2, 0), (x + .06, y0 - .3, 0), (x + .06, y1, 3.35), (x + .06, y1, 3.75), (x + .06, y0 + .2, .2)], G_); B.stab((x + .03, y0, 1.15), (x + .03, y1, 4.7), .035, H, 6); [B.stab((x + .03, y0 + (y1 - y0) * k / 8, .1 + 3.55 * k / 8), (x + .03, y0 + (y1 - y0) * k / 8, 1.15 + 3.55 * k / 8), .025, G_, 5) for k in range(9)]
    B.kasten(-a - 1.8, y1 - 1.5, 3.55, 1.85, 1.52, .16, 'dh', 'dh', 'dh'); B.f([(-a - .06, y1 - 1.5, 3.72), (-a - .06, y1 - .4, 3.72), (-a - .06, y1 - .4, 5.9), (-a - .06, y1 - 1.5, 5.9)], R); B.f([(-a - .09, y1 - 1.4, 3.8), (-a - .09, y1 - .5, 3.8), (-a - .09, y1 - .5, 5.8), (-a - .09, y1 - 1.4, 5.8)], 'wn', .6)
    xl = -a - 1.76; ye = y1 - 1.46; E_ = [(xl, y1, 3.7), (xl, (y1 + ye) / 2, 3.7), (xl, ye, 3.7), (-a - .9, ye, 3.7), (-a - .06, ye, 3.7)]       # Geländer des Podests, schließt an den Handlauf an
    for p in E_: B.stab(p, (p[0], p[1], 4.72), .025, G_, 5)
    for p, q in zip(E_, E_[1:]): B.stab((p[0], p[1], 4.72), (q[0], q[1], 4.72), .035, H, 6); B.stab((p[0], p[1], 4.2), (q[0], q[1], 4.2), .018, G_, 5)
    B.kasten(-a - 1.7, y1 - 1.6, 0, .18, .18, 3.6, G_); B.system()
def spinne(B, p, n, h, farbe, dreh=0.):       # grüne Spinne der Installation am Bürgersaal: gerippter Leib, roter Kopf, acht Beine, die an der Wand enden
    n = np.array(n, float); u = np.array([-n[1], n[0]]); c, s = math.cos(dreh), math.sin(dreh); P = lambda a, b, e: (p[0] + u[0] * (a * c - b * s) + n[0] * e, p[1] + u[1] * (a * c - b * s) + n[1] * e, p[2] + a * s + b * c); r = h * .42; e0 = r * .9; k = 7
    for i in range(k):       # Rippen als kurze Trommeln entlang der Körperachse
        b0, b1 = -h / 2 + h * i / k, -h / 2 + h * (i + 1) / k; R = lambda b: r * math.sqrt(max(.05, 1 - (2 * b / h) ** 2 * .93)); q = [(b0, R(b0) * .86), (b0 + h / k * .25, R((b0 + b1) / 2) * 1.02), (b0 + h / k * .75, R((b0 + b1) / 2) * 1.02), (b1, R(b1) * .86)]
        for (ba, ra), (bb, rb) in zip(q, q[1:]):
            for j in range(14): t0, t1 = 2 * pi * j / 14, 2 * pi * (j + 1) / 14; B.f([P(ra * math.cos(t0), ba, e0 + ra * math.sin(t0)), P(ra * math.cos(t1), ba, e0 + ra * math.sin(t1)), P(rb * math.cos(t1), bb, e0 + rb * math.sin(t1)), P(rb * math.cos(t0), bb, e0 + rb * math.sin(t0))], farbe)
    for b, v in ((-h / 2, -1), (h / 2, 1)): B.f([P(r * .24 * math.cos(t), b, e0 + r * .24 * math.sin(t)) for t in np.linspace(0, 2 * pi, 15)[:-1]], farbe)
    m = 8; g = h * .15
    for i in range(m):
        for j in range(m): a0, a1, t0, t1 = -pi / 2 + pi * i / m, -pi / 2 + pi * (i + 1) / m, 2 * pi * j / m, 2 * pi * (j + 1) / m; F = lambda a, t: P(g * math.cos(a) * math.cos(t), h * .56 + g * math.sin(a), e0 + g * math.cos(a) * math.sin(t)); B.f([F(a0, t0), F(a0, t1), F(a1, t1), F(a1, t0)], 'hex:c2401c')
    for v in (-1, 1):
        for a, b, ka, kb in ((.95, 1.25, .42, .95), (1.25, .75, .7, .72), (1.2, .1, .75, .35), (.95, -.55, .62, .05)): Q = [P(v * r * .3, h * .42, e0), P(v * ka * h, kb * h, e0 + h * .42), P(v * a * h, b * h, -.02)]; [B.stab(x, y, .014, 'hex:8f8a45', 6) for x, y in zip(Q, Q[1:])]
def spinnen(B):       # Lage und Größe nach den Fotos von 2020 und 2021: Leib etwa 45 cm
    B.system(16.3, 3.05, .142); a = 6.75; spinne(B, (-a, a - 1.35, 7.35), (-1, 0), .52, 'hex:7fd42a', .12); spinne(B, (-a, a - .68, 5.95), (-1, 0), .52, 'hex:22a83c', -.1); spinne(B, (-a + .72, a, 4.75), (0, 1), .52, 'hex:22a83c', -.2); B.system()
def bau(B): winkel(B); saal(B); spinnen(B)
