# Erlöserkirche (Gospelkirche) am Allerweg, Conrad Wilhelm Hase 1878–80, Turm 1882. Grundriss OSM, Dächer Laserscan DOM1/DGM1 (LGLN); Höhen aus Fotos vermessen (Kamera aus Grundriss und Brennweite gelöst, Fehler 1–8 Bildpunkte):
# Turmspitze 47,3 m, Eckfialen 33,6, Uhr 27,75, Schallfenster 18,5–23,2, Gurte 9,0 und 11,3, Traufe 9,1, First 17,2, Querhausfirst 15,2, Sakristei 4,35/8,5. Fotos: C. Schröder (Commons, CC BY-SA 4.0), M. Durwen (kirchbau.de, CC BY 3.0).
from modell import *
from modelle.marktkirche import Eb, fo, balken, pfad, trichter, knolle, spitze
KIRCHE = 1; BLICK = 2.35
D, DK, S, DG, KL, KU, RI, HE, TI, EI = 'bk', 'bkd', 'tl', 'hex:4a3532', 'kl', 'kup', 'blei', 'rz2', 'hex:4a2016', 'hex:211d1d'; Y = math.sqrt(.95 ** 2 - .45 ** 2)
CX, A = -16.4, 3.05; YS, X0, X1 = 7.4, -13.8, 12.6; ZE, ZF, UE = 9.05, 17.2, .35; ST = (ZF - ZE) / (YS + UE)      # Turmmitte, halbe Breite; Schiff; Dach
QM, QB, QY, QF = 5., 3.9, 11.1, 15.2; SQ = (QF - ZE) / (QB + UE)       # Querhaus
def blume(B, x, y, z, h, mat):      # Kreuzblume wie am Original: schlanker Stiel, vier ausgebogene Blätter, kleine darunter, Knospe
    B.dreh(x, y, [(z - .1, h * .085), (z + h * .2, h * .06), (z + h * .24, h * .12), (z + h * .3, h * .055), (z + h * .66, h * .05), (z + h * .8, h * .085), (z + h * .92, h * .07), (z + h, .015)], mat, 8)
    for k, (q, b, g) in enumerate(((.2, .6, .1), (.13, .4, .07))):
        for i in range(4):
            a = i * pi / 2 + (0 if k == 0 else pi / 4); c, s_ = math.cos(a), math.sin(a); K = [(h * .03, z + h * (b - .1)), (h * q * .75, z + h * b), (h * q * 1.05, z + h * (b + .06)), (h * q * 1.15, z + h * (b - .01))]
            for (r0, z0), (r1, z1) in zip(K, K[1:]): B.stab((x + c * r0, y + s_ * r0, z0), (x + c * r1, y + s_ * r1, z1), h * g * .42, mat, 5)
def Ef(B, x, y, r, w): n = np.array([math.cos(w), math.sin(w)]); return Eb(B, (x + n[0] * r, y + n[1] * r), (n[1], -n[0]))      # Ebene mit Außenrichtung w
def aus(E, G, e0, e1, mat, hinten=True):      # Platte mit Dicke aus einem Vieleck (x, z), auch mit Löchern
    E.platte(G, e1, mat); hinten and E.rueck(G, e0, mat); G = sg.polygon.orient(G, 1.)
    for R in [G.exterior, *G.interiors]:
        C = list(R.coords)
        for p, q in zip(C, C[1:]): E.B.f([E.P(p[0], e1, p[1]), E.P(p[0], e0, p[1]), E.P(q[0], e0, q[1]), E.P(q[0], e1, q[1])], mat)
def dachl(E, P, e0, e1, d, mat):      # Abdeckung entlang P (x, z), Dicke d, von e0 bis e1
    for p, q in zip(P, P[1:]):
        p, q = np.array(p, float), np.array(q, float); t = (q - p) / np.linalg.norm(q - p); n = np.array([-t[1], t[0]]); n = n if n[1] > 0 else -n; V = lambda a, e: E.P(a[0], e, a[1]); o = np.array([0, 0, 0.])
        balken(E.B, V(p - t * .02, e0), V(q + t * .02, e0), np.array(E.P(n[0] * d, e0, n[1] * d)) - E.P(0, e0, 0), np.array(E.P(0, e1, 0)) - E.P(0, e0, 0), mat)
def fries(E, x0, x1, z, w=.52, h=.3):      # Rundbogenfries auf kleinen Konsolen, darunter Schatten
    n = max(1, round((x1 - x0) / w)); w = (x1 - x0) / n; E.platte(sg.box(x0, z, x1, z + h), .012, TI)
    for i in range(n):
        m = x0 + w * (i + .5); r = w / 2; E.linie([(m + r * math.cos(t), z + .02 + r * .95 * math.sin(t)) for t in np.linspace(pi, 0, 5)], 0., .1, .1, D); E.kasten(m - r - .06, m - r + .06, 0, .1, z - .1, z + .04, D)
def gitter(E, x0, x1, z0, z1, e=0., s=.34, mat=D, G=None):      # durchbrochenes Ziegelband: Rauten vor dunklem Grund
    R = G or sg.box(x0, z0, x1, z1); E.platte(R, e + .012, 'dark'); h = z1 - z0; n = int((x1 - x0 + h) / s) + 1
    for i in range(n + 1):
        for k in (1, -1):
            a = x0 - h + i * s; l = sg.LineString([(a, z0), (a + h, z1)] if k > 0 else [(a, z1), (a + h, z0)]).intersection(R)
            for g in (l.geoms if hasattr(l, 'geoms') else [l]):
                if g.geom_type == 'LineString' and g.length > .06: E.linie(list(g.coords), e, .085, .05 + .006 * k, mat)
def gurt(E, x0, x1, z, a=.16, h=.3, mat=KL, e=0.): E.strang(x0, x1, [(e - .06, z - .1), (e + a, z - .1), (e + a, z + .03), (e - .06, z + h)], mat)
def wand(E, G, F, mat=D):       # Wandfläche G mit gestuften Spitzbogenöffnungen F = dict(m, w0 außen, zs Scheitel außen, z1 Fuß außen, w Lichte, z0 Unterkante, art, t Tiefe)
    for f in F: zk = f['zs'] - Y * f['w0']; G = G.difference(sg.Polygon([(f['m'] + x, z) for x, z in pfad(f['w0'], zk, f['zs'], (f['z1'],))]))
    E.platte(G, 0, mat)
    for f in F:
        w0, zs, z1, w, z0, art, t = (f.get(k) for k in ('w0', 'zs', 'z1', 'w', 'z0', 'art', 't')); t = t or .42; zk = zs - Y * w0; H = Eb(E.B, E.P(f['m'], 0, 0)[:2], E.u); n = f.get('n', 3)
        ro = [(-t * i / n, w0 + (w - w0) * i / n) for i in range(n + 1)] + [(-t - .02, w)]; trichter(H, [(e, v, zk, zk + Y * v) for e, v in ro], lambda i, j, q: mat if i % 2 == 0 else DK, (z1,), 5)
        zi = zk + Y * w; q = w / 2 + .12; T = {'mass': lambda: mass(q, z0, w, zi - z0, 2, 'dh' if w > 1.5 else DK, f.get('lit')), 'lanz': lambda: fen(q, z0, w, zi - z0, 'g', 1, max(2, round((zi - z0) / .7)), DK, f.get('lit')), 'blind': lambda: []}.get(art, lambda: [])()
        H.B.wand(H.P(-q, -t, 0)[:2], H.P(q, -t, 0)[:2], z1 - .1, zi + .15, mat if art != 'lam' else DK, T)
        if art == 'lam':       # Schallfenster: zwei Lanzetten mit hölzernen Läden, darüber Rundfenster
            zr = zi - w * .5; zl = zr - w * .22; b = w * .42
            for v in (-1, 1):
                x = v * w * .25; L = sg.Polygon([(x + a, c) for a, c in pfad(b, zl - Y * b, zl, (z0,))]); H.platte(L, -t + .03, 'dark'); y = z0 + .16
                while y < zl - .12:
                    g = L.intersection(sg.LineString([(-3, y), (3, y)]))
                    if g.length > .1: a, c = g.bounds[0], g.bounds[2]; H.strang(a, c, [(-t + .03, y), (-t + .15, y - .1), (-t + .17, y - .06), (-t + .05, y + .05)], 'hex:a8682a')
                    y += .24
                H.linie([(x + a, c) for a, c in pfad(b + .06, zl - Y * b, zl + .04, (z0,))], -t, .09, .16, DK)
            H.platte(sg.Point(0, zr).buffer(w * .27, 6), -t + .03, 'wn'); H.linie([(w * .29 * math.cos(a), zr + w * .29 * math.sin(a)) for a in np.linspace(0, 2 * pi, 17)[:-1]], -t, .1, .17, DK, True)
        if f.get('bank', 1): H.strang(-w0 / 2, w0 / 2, [(-t, z1 - .12), (.07, z1 - .12), (.07, z1), (-t, max(z0, z1 + .12))], KL)
def klein(m, z=1.5, h=1.6, w=.42): return dict(m=m, w0=w + .16, zs=z + h + .1, z1=z - .12, w=w, z0=z, art='lanz', t=.2, n=1)
def strebe(B, x, y, n, b, stufen, kappe=0.):      # Strebepfeiler mit dunklen Schrägen; kappe = Höhe eines kleinen Satteldachs statt der letzten Schräge
    n = np.array(n, float) / np.linalg.norm(n); E = Eb(B, (x, y), (n[1], -n[0]))
    for i, (z0, z1, a) in enumerate(stufen):
        E.kasten(-b / 2, b / 2, -.35, a, z0, z1, D)
        if i == len(stufen) - 1 and kappe: continue
        nx = stufen[i + 1][2] if i + 1 < len(stufen) else 0; zt = z1 + (a - nx) * 1.15; E.strang(-b / 2, b / 2, [(nx - .05, z1 - .02), (a, z1 - .02), (nx - .05, zt)], D); E.strang(-b / 2 - .04, b / 2 + .04, [(a + .06, z1 - .06), (a + .06, z1 + .02), (nx - .04, zt + .09), (nx - .04, zt + .01)], DG)
    if stufen[0][0] < .1: a = stufen[0][2]; E.kasten(-b / 2 - .07, b / 2 + .07, -.05, a + .08, 0, .6, D); E.strang(-b / 2 - .08, b / 2 + .08, [(-.05, .58), (a + .1, .58), (a + .1, .68), (a - .02, .84), (-.05, .84)], KL)
    if kappe: a, z = stufen[-1][2], stufen[-1][1]; aus(E, sg.Polygon([(-b / 2, z - .1), (b / 2, z - .1), (b / 2, z), (0, z + kappe), (-b / 2, z)]), -.3, a, D); dachl(E, [(-b / 2 - .03, z - .03), (0, z + kappe), (b / 2 + .03, z - .03)], -.3, a - .1, .05, DG); knolle(B, *E.P(0, a - .1, 0)[:2], z + kappe + .1, .1, DG)
    return E
def sockel(E, x0, x1): E.kasten(x0, x1, -.05, .1, 0, .6, D); E.strang(x0, x1, [(-.05, .58), (.12, .58), (.12, .7), (-.05, .86)], KL)
def uhrblatt(E, z, r):       # schwarzes Blatt, vergoldete römische Ziffern, laufende goldene Zeiger
    B = E.B; k = 36; aus(E, sg.Polygon([(r * 1.07 * math.sin(2 * pi * i / k), z + r * 1.07 * math.cos(2 * pi * i / k)) for i in range(k)]), -.02, .07, 'hex:23262a', False); K = lambda a, q, o=0.: (q * r * math.sin(a) + o * r * math.cos(a), z + q * r * math.cos(a) - o * r * math.sin(a)); E.linie([K(2 * pi * i / k, 1.02) for i in range(k)], .06, .05, .04, 'gold', True); E.linie([K(2 * pi * i / 24, .56) for i in range(24)], .06, .03, .025, 'gold', True)
    for i, t in enumerate(('XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI')):
        a = i * pi / 6; br = {'I': .1, 'V': .18, 'X': .18}; x = -sum(br[c] for c in t) / 2
        for c in t:
            m = x + br[c] / 2; x += br[c]
            for j, (p, q) in enumerate({'I': [((m, .64), (m, .95))], 'V': [((m - .07, .95), (m, .64)), ((m + .07, .95), (m, .64))], 'X': [((m - .07, .95), (m + .07, .64)), ((m + .07, .95), (m - .07, .64))]}[c]): E.linie([K(a, p[1], p[0]), K(a, q[1], q[0])], .06, .055 * r, .03 + .006 * j, 'gold')
    c = B.T(E.P(0, .14, z)); B.uhren += [(q, c, B.V(np.array([*E.u, 0]) * r * l), B.V(np.array([0, 0, 1.]) * r * l), 1) for q, l in (('h', .55), ('m', .86))]
def bau(B):
    dach = lambda P, m=S: B.f(P, m)
    # ---- Schiff: vier Joche je Seite ----
    PF = [-12.1, -8.7, -5.3, -1.85]; FE = [-10.4, -7., -3.55, -.35]; KRANZ = [(-.05, 8.72), (.08, 8.72), (.22, 8.88), (.22, 9.02), (-.05, 9.1)]
    for s in (1, -1):
        m = (X0 + 1.1) / 2; E = Eb(B, (m, s * YS), (s, 0)); f = lambda x: (x - m) * s; L = 1.1 - X0; F = [dict(m=f(x), w0=1.95, zs=7.5, z1=3.95, w=1.3, z0=4.3, art='mass') for x in FE]
        for i, x in enumerate(FE):
            if i == 3 and s > 0: continue
            F += [klein(f(x) + v) for v in (-.46, .46)]; gitter(E, f(x) - .82, f(x) + .82, 3.38, 3.78)
        wand(E, sg.box(-L / 2, 0, L / 2, 9.2), F); fries(E, -L / 2, L / 2, 8.3); E.strang(-L / 2, L / 2, KRANZ, DG); sockel(E, -L / 2, L / 2)
        for x in PF: strebe(B, x, s * YS, (0, s), .78, [(0, 3.2, 1.02), (3.2, 5.75, .66), (5.75, 7.75, .36)])
        # Westwand neben dem Turm mit dunkler Giebelschräge, Eckpfeilerchen
        E = Eb(B, (X0, 0), (0, 1)); z_ = lambda y: ZF + .3 - ST * abs(y); E.platte(sg.Polygon([(s * 2.9, 0), (s * YS, 0), (s * YS, z_(YS)), (s * 2.9, z_(2.9))]), 0, D); dachl(E, sorted([(s * 2.9, z_(2.9) - .05), (s * (YS + .1), z_(YS + .1) - .05)]), -.35, .1, .13, DG)
        H = Eb(B, (X0 + .35, s * (YS - .1)), (s, 0)); H.kasten(-.42, .42, -.4, .36, 7.9, 9.9, D); aus(H, sg.Polygon([(-.42, 9.88), (.42, 9.88), (0, 10.55)]), -.4, .36, D); dachl(H, [(-.5, 9.8), (0, 10.55), (.5, 9.8)], -.45, .42, .07, DG); knolle(B, *H.P(0, .25, 0)[:2], 10.72, .11, DG)
        # ---- Querhaus ----
        for x, u in ((QM - QB, -1), (QM + QB, 1)): H = Eb(B, (x, s * (YS + QY) / 2), (0, -u)); l = (QY - YS) / 2; H.platte(sg.box(-l, 0, l, 9.45), 0, D); fries(H, -l, l, 8.3); H.strang(-l, l, KRANZ, DG); sockel(H, -l, l); strebe(B, x, s * (QY - .72), (u, 0), .85, [(0, 3.9, 1.0), (3.9, 7.1, .78)], .75)
        E = Eb(B, (QM, s * QY), (s, 0)); g = lambda x: QF + .32 - SQ * abs(x); G = sg.Polygon([(-QB, 0), (QB, 0), (QB, 10.35), (3.25, 10.35), (3.25, g(3.25)), (.62, g(.62)), (.62, 15.55), (-.62, 15.55), (-.62, g(.62)), (-3.25, g(3.25)), (-3.25, 10.35), (-QB, 10.35)])
        F = [dict(m=0, w0=2.95, zs=8.6, z1=4.2, w=2.2, z0=4.65, art='mass', t=.5, n=4), dict(m=0, w0=1.3, zs=13.15, z1=9.95, w=.86, z0=10.2, art='mass', t=.32), klein(-.75), klein(.75)]; R = sg.Point(0, 14.25).buffer(.4, 6); wand(E, G.difference(R), F); H = Eb(B, E.P(0, 0, 0)[:2], E.u); E.platte(R, -.14, TI); E.linie([(.4 * math.cos(a), 14.25 + .4 * math.sin(a)) for a in np.linspace(0, 2 * pi, 17)[:-1]], -.02, .12, .1, D, True); [E.linie([(.17 * math.cos(a) + .13 * math.cos(b), 14.25 + .17 * math.sin(a) + .13 * math.sin(b)) for b in np.linspace(0, 2 * pi, 8)[:-1]], -.14, .05, .1, D, True) for a in (0, pi / 2, pi, pi * 1.5)]
        sockel(E, -QB, QB); E.strang(-1.5, 1.5, [(-.05, 9.5), (.12, 9.5), (.12, 9.62), (-.05, 9.85)], KL); [E.strang(a, b, [(-.05, 9.0), (.12, 9.0), (.12, 9.12), (-.05, 9.35)], KL) for a, b in ((-QB, -1.5), (1.5, QB))]; gitter(E, -1.05, 1.05, 3.5, 3.95)
        for v in (-1, 1):
            dachl(E, sorted([(v * 3.25, g(3.25) - .03), (v * .62, g(.62) - .03)]), -.38, .1, .13, DG); x0, x1 = sorted((v * 3.1, v * 3.98)); xm = (x0 + x1) / 2; E.kasten(x0, x1, -.5, .08, 9.3, 10.75, D); aus(E, sg.Polygon([(x0, 10.73), (x1, 10.73), (xm, 11.35)]), -.5, .08, D); dachl(E, [(x0 - .07, 10.66), (xm, 11.35), (x1 + .07, 10.66)], -.55, .14, .07, DG); knolle(B, *E.P(xm, 0, 0)[:2], 11.5, .1, DG)
            E.platte(sg.Polygon([(xm + a, c) for a, c in pfad(.4, 10.25, 10.62, (9.45,))]), .092, DK); E.linie([(xm + a, c) for a, c in pfad(.5, 10.25, 10.69, (9.45,))], .08, .08, .05, D)
            strebe(B, QM + v * 3.35, s * QY, (0, s), .85, [(0, 3.9, 1.0), (3.9, 7.1, .78)], .75)
            dachl(E, sorted([(v * .7, 15.05), (v * .36, 15.75)]), -.5, .1, .08, DG)
        E.kasten(-.62, .62, -.5, .05, 14.2, 15.2, D); aus(E, sg.Polygon([(-.62, 15.15), (.62, 15.15), (.34, 15.7), (.34, 16.2), (0, 16.8), (-.34, 16.2), (-.34, 15.7)]), -.5, .05, D); dachl(E, [(-.42, 16.12), (0, 16.8), (.42, 16.12)], -.55, .11, .07, DG); knolle(B, *E.P(0, -.2, 0)[:2], 16.98, .12, DG); E.platte(sg.Polygon(pfad(.22, 15.85, 16.05, (15.35,))), .065, DK)
        yv = (ZF - QF) / ST; q0, q1 = QM - QB - UE, QM + QB + UE; yo = YS + UE; F_ = (QM, s * (QY - .3), QF); K_ = (QM, s * yv, QF)
        for x in (q0, q1): dach([(x, s * (QY - .3), ZE), (x, s * yo, ZE), K_, F_]); B.leiste([(x, s * yo, ZE), K_], .34, .05, KU, (0, 0, 1)); H = 1 if x > QM else -1; B.leiste([(x, s * (QY - .3), ZE - .07), (x, s * yo, ZE - .07)], .17, .15, RI, (H, 0, 0))
        B.leiste([F_, K_], .32, .12, S)
        # ---- Hauptdach mit Walm nach Osten, Chordach ----
        xw = X0 - .02; FO = (8.6, 0, ZF); EC = (X1 + UE, s * yo, ZE); IN = (X1 + UE, s * 4.381, ZE); C1 = (15.65, s * 2.481, ZE); KN = (12., 0, ZF); dach([(xw, s * yo, ZE), (q0, s * yo, ZE), K_, (q1, s * yo, ZE), EC, FO, (xw, 0, ZF)]); dach([EC, IN, FO]); dach([IN, KN, FO]); dach([IN, C1, KN])
        B.leiste([EC, FO], .3, .1, S, (.6, s * .5, 1)); B.leiste([C1, KN], .3, .1, S, (.7, s * .5, 1)); B.leiste([IN, FO], .32, .05, KU, (.5, 0, 1)); [B.leiste([(*a[:2], ZE - .07), (*b[:2], ZE - .07)], .17, .15, RI, n) for a, b, n in (((xw, s * yo), (q0, s * yo), (0, s, 0)), ((q1, s * yo), EC, (0, s, 0)), (EC, IN, (1, 0, 0)), (IN, C1, (.576, s * .818, 0)))]
    dach([(15.65, 2.481, ZE), (15.65, -2.481, ZE), (12., 0, ZF)]); B.leiste([(15.65, 2.481, ZE - .07), (15.65, -2.481, ZE - .07)], .17, .15, RI, (1, 0, 0)); B.leiste([(X0, 0, ZF), (12., 0, ZF)], .34, .12, S); spitze(B, 12., 0, ZF - .05, 1.35); B.kasten(4.65, -9.9, 14.6, .7, .55, 1.75, D, DG)
    CH = [(8.9, 7.4), (12.6, 7.4), (12.6, 4.2), (15.3, 2.3), (15.3, -2.3), (12.6, -4.2), (12.6, -7.4), (8.9, -7.4)]
    for i, (a, b) in enumerate(zip(CH, CH[1:])):
        l = math.dist(a, b); E = Eb(B, np.mean([a, b], 0), np.array(b) - a); w = {1: 2.1, 5: 2.1, 2: 1.95, 4: 1.95}.get(i); wand(E, sg.box(-l / 2, 0, l / 2, 9.2), [dict(m=0, w0=w, zs=7.8, z1=2.45, w=w - .55, z0=2.9, art='blind', t=.36)] if w else []); fries(E, -l / 2, l / 2, 8.3); E.strang(-l / 2, l / 2, KRANZ, DG); sockel(E, -l / 2, l / 2)
    for s in (1, -1): strebe(B, 12.5, s * 7.3, (1, s), .8, [(0, 3.3, 1.25), (3.3, 5.9, .85), (5.9, 7.6, .5)]); strebe(B, 15.25, s * 2.3, (.79, s * .61), .75, [(0, 3.3, 1.0), (3.3, 5.9, .7), (5.9, 8., .4)])
    # ---- Sakristei am Chorscheitel ----
    P = [(14.35, 2.95), (17.1, 3.1), (19.8, 1.65), (19.8, -1.65), (17.1, -3.1), (14.35, -2.95)]; zt, za = 4.35, 8.5
    for i, (a, b) in enumerate(zip(P, P[1:])):
        l = math.dist(a, b); E = Eb(B, np.mean([a, b], 0), np.array(b) - a); m = .5 if i == 0 else -.5 if i == 4 else 0; wand(E, sg.box(-l / 2, 0, l / 2, zt), [{**klein(m + v, 1.75, 1.25), 'bank': 1} for v in (-.47, .47)]); fries(E, -l / 2, l / 2, 3.72, .46, .26); E.strang(-l / 2, l / 2, [(-.05, 4.05), (.08, 4.05), (.2, 4.2), (.2, 4.3), (-.05, 4.35)], DG); sockel(E, -l / 2, l / 2)
    for x, y, n in ((17.1, 3.1, (.22, 1)), (19.8, 1.65, (1, .6)), (19.8, -1.65, (1, -.6)), (17.1, -3.1, (.22, -1))): strebe(B, x, y, n, .5, [(0, 1.7, .72), (1.7, 3.1, .36)])
    c = np.array([16.6, 0]); Q = [(*(np.array(p) + (np.array(p) - c) / math.dist(p, c) * .33), zt - .02) for p in P]; Q[0], Q[5] = (14.35, 3.28, zt - .02), (14.35, -3.28, zt - .02); sp = (17.2, 0, za)
    for i, (a, b) in enumerate(zip(Q, Q[1:])): dach([a, b, sp] if 0 < i < 4 else [a, b, sp, (14.35, 0, za)][::1 if i == 0 else 1] if i == 0 else [a, b, (14.35, 0, za), sp]); B.leiste([(*a[:2], zt - .08), (*b[:2], zt - .08)], .15, .13, RI, (*(np.mean([a[:2], b[:2]], 0) - c), 0))
    [B.leiste([q, sp], .26, .09, S, (*(np.array(q[:2]) - c), 2.)) for q in Q[1:5]]; B.leiste([(14.35, 0, za), sp], .28, .1, S); spitze(B, 17.2, 0, za - .05, .85)
    # ---- Treppenhäuser beiderseits des Turms ----
    for s in (1, -1):
        x, y, r = -14.5, s * 4.9, 1.9
        for k in range(8):
            w = k * pi / 4; n = np.array([math.cos(w), math.sin(w)]); E = Ef(B, x, y, r, w); l = r * math.tan(pi / 8)
            if n[0] > .5 or n[1] * s < -.5: E.platte(sg.box(-l, 0, l, 7.6), 0, D); continue
            tuer_ = (s < 0 and abs(w - pi) < .1) or (s > 0 and abs(w - 3 * pi / 4) < .1); F = [dict(m=0, w0=.72, zs=6.8, z1=5.45, w=.5, z0=5.6, art='lanz', t=.22, n=1)]; tuer_ or F.append(klein(0, 1.3, 1.25, .36)); wand(E, sg.box(-l, 0, l, 7.6), F); fries(E, -l, l, 6.98, .39, .24); gurt(E, -l - .06, l + .06, 4.75, .15, .45); E.strang(-l - .08, l + .08, [(-.05, 7.32), (.08, 7.32), (.2, 7.46), (.2, 7.58), (-.05, 7.64)], DG); sockel(E, -l - .04, l + .04)
            if tuer_:
                G = sg.Polygon([(-.78, 0), (.78, 0), (.78, 3.55), (0, 5.25), (-.78, 3.55)]); O = sg.Polygon(pfad(1.16, 2.75, 3.75, (-.1,))); aus(E, G.difference(O), 0, .24, D, False); dachl(E, [(-.9, 3.35), (0, 5.27), (.9, 3.35)], -.02, .32, .08, DG); trichter(E, [(.24, 1.16, 2.75, 3.75), (.14, 1.16, 2.75, 3.75), (.14, .98, 2.75, 3.6), (.03, .98, 2.75, 3.6)], lambda i, j, q: DK, (0.,), 5); E.platte(sg.Polygon([(-.47, .1), (.47, .1), (.47, 2.2), (0, 2.34), (-.47, 2.2)]), .06, 'holz'); E.linie([(-.52, 2.2), (0, 2.38), (.52, 2.2)], .04, .12, .1, D); [E.linie([(-.45, z), (.1, z), (.24, z + .1)], .06, .05, .03, EI) for z in (.55, 1.75)]; [E.linie([(q, .1), (q, 2.2)], .06, .02, .012, 'dark') for q in (-.24, 0, .24)]; E.kasten(-.6, .6, 0, .55, 0, .1, 'dq'); E.kasten(-.07, .07, .24, .42, 3.9, 4.1, 'lampe')
        P_ = B.ecke(x, y, r + .24); B.pyramide(P_, 7.58, (x, y, 10.95), S); [B.leiste([(*P_[i], 7.52), (*P_[(i + 1) % 8], 7.52)], .15, .13, RI, (*(np.mean([P_[i], P_[(i + 1) % 8]], 0) - (x, y)), 0)) for i in range(8)]; spitze(B, x, y, 10.85, .95); dach([(X0 + .1, s * 3.0, 9.3), (X0 + .1, s * 6.3, 7.62), (-15.2, s * 6.3, 7.62), (-15.2, s * 3.0, 9.3)])
    x, y, r = -16.55, 3.75, .95        # schlankes Treppentürmchen an der Südseite
    for k in range(8):
        E = Ef(B, x, y, r, k * pi / 4); l = r * math.tan(pi / 8); a = k in (2, 3, 4); wand(E, sg.box(-l, 0, l, 11.05), [dict(m=0, w0=.36, zs=10.6, z1=9.35, w=.26, z0=9.45, art='lanz', t=.14, n=1)] + ([dict(m=0, w0=.3, zs=6.9, z1=5.7, w=.2, z0=5.8, art='lanz', t=.14, n=1)] if k == 3 else [])); gurt(E, -l - .05, l + .05, 4.75, .13, .35); gurt(E, -l - .05, l + .05, 8.95, .12, .3); E.strang(-l - .07, l + .07, [(-.05, 10.72), (.06, 10.72), (.17, 10.86), (.17, 11.), (-.05, 11.06)], DG); sockel(E, -l - .04, l + .04)
    B.pyramide(B.ecke(x, y, r + .2), 11.0, (x, y, 13.15), S); spitze(B, x, y, 13.05, .9)
    # ---- Südvorhalle im vierten Joch ----
    E = Eb(B, (-.15, YS), (1, 0)); G = sg.Polygon([(-1.2, 0), (1.2, 0), (1.2, 3.7), (0, 5.85), (-1.2, 3.7)]); O = sg.Polygon(pfad(1.55, 2.6, 4.35, (-.1,))); aus(E, G.difference(O), 0, .88, D, False); dachl(E, [(-1.34, 3.45), (0, 5.88), (1.34, 3.45)], -.02, .98, .09, DG); trichter(E, [(.88, 1.55, 2.6, 4.35), (.72, 1.55, 2.6, 4.35), (.72, 1.3, 2.6, 4.12), (.5, 1.3, 2.6, 4.12)], lambda i, j, q: DK, (0.,), 5); E.platte(sg.Polygon(pfad(1.32, 2.6, 4.14, (0.,))), .5, D); E.platte(sg.Polygon([(-.55, .1), (.55, .1), (.55, 2.3), (0, 2.5), (-.55, 2.3)]), .53, 'holz'); E.linie([(-.6, 2.3), (0, 2.54), (.6, 2.3)], .51, .12, .1, D); E.linie([(0, .1), (0, 2.45)], .53, .03, .02, 'dark'); E.strang(-1.24, 1.24, [(.8, 0), (.96, 0), (.96, .6), (.86, .74), (.8, .74)], KL) if 0 else None; E.kasten(-.8, .8, .5, 1.3, 0, .1, 'dq')
    turm(B)
def turm(B):
    W4 = (pi / 2, 0., -pi / 2, pi)       # Süd, Ost, Nord, West
    for w in W4:
        n = np.array([round(math.cos(w)), round(math.sin(w))]); E = Ef(B, CX, 0, A, w); west, ost = n[0] < 0, n[0] > 0; G = sg.box(-A, 0, A, 24.6)
        if west: G = G.difference(sg.Polygon(pfad(3.9, 3.2, 5.7, (-.1,))))
        F = [dict(m=0, w0=2.1, zs=23.35, z1=18.0, w=1.42, z0=18.45, art='lam', t=.5, n=4)]
        if not ost: F.append(dict(m=0, w0=1.85, zs=16.6, z1=11.5, w=1.2, z0=12.1, art='mass', t=.5, n=4))
        if west: F += [dict(m=x, w0=.42, zs=11.02, z1=9.45, w=.36, z0=9.5, art='blind', t=.3, n=1, bank=0) for x in np.linspace(-1.4, 1.4, 5)]
        elif not ost: F.append(dict(m=-1.1 * n[1] * 0 + (1.15 if n[1] > 0 else -1.15), w0=.34, zs=7.9, z1=6.0, w=.22, z0=6.1, art='lanz', t=.2, n=1))
        wand(E, G, F); sockel(E, -A, A) if not west else None
        for z in (8.9, 11.2): (gurt(E, -A, A, z, .2, .32) if not ost else None)
        for z in (16.95, 23.5): E.strang(-A, A, [(-.05, z - .12), (.1, z - .12), (.1, z), (-.05, z + .06)], KL)
        gitter(E, -1.75, 1.75, 17.02, 17.82, .01); E.strang(-1.75, 1.75, [(-.05, 17.84), (.16, 17.84), (.16, 17.94), (-.05, 18.1)], KL); gitter(E, -1.75, 1.75, 23.6, 24.22, .01); E.strang(-1.8, 1.8, [(-.3, 24.24), (.2, 24.24), (.2, 24.36), (-.3, 24.75)], KL)
        # Uhrgeschoss mit Staffelgiebel
        k = 8; xs = lambda i: 1.36 - 1.2 * i / k; zs_ = lambda i: 27.95 + 2.35 * i / k; R = [(1.72, 24.6), (1.72, 27.35), (1.36, 27.75)] + [q for i in range(k) for q in ((xs(i), zs_(i + 1)), (xs(i + 1), zs_(i + 1)))] + [(.16, 30.45)]; G = sg.Polygon(R + [(-x, z) for x, z in R[::-1]]); H = Ef(B, CX, 0, A - .14, w); O = sg.Polygon(pfad(1.3, 25.45, 26.5, (24.85,))); aus(H, G.difference(O), -.5, 0, D); H.platte(sg.box(-.7, 24.7, .7, 26.55), -.22, 'dark'); H.kasten(-.075, .075, -.21, -.06, 24.8, 26.42, 'sb'); H.kasten(-.55, .55, -.21, -.07, 25.55, 25.7, 'sb'); H.linie(pfad(1.42, 25.45, 26.6, (24.85,)), -.02, .13, .1, DK)
        for i in range(k + 1):
            for v in (-1, 1): a, b = sorted((v * (xs(i) - (.17 if i < k else .16)), v * (xs(i) + .05))); H.kasten(a, b, -.55, .07, zs_(i) + (.0 if i else -.02), zs_(i) + .1, DG)
        uhrblatt(H, 27.72, .84)
        # kleine Luke im Helm
        rz = 2.62 - (32.4 - 26.3) * .1105; H = Ef(B, CX, 0, rz + .06, w); aus(H, sg.Polygon([(-.3, 31.6), (.3, 31.6), (.3, 32.75), (0, 33.2), (-.3, 32.75)]), -.5, .04, D); H.platte(sg.Polygon(pfad(.32, 32.5, 32.85, (31.75,))), .055, 'dark')
        if not west: continue
        # ---- Westportal ----
        V0 = (3.75, 3.2, 5.53); e0 = 1.02; zw = lambda x: 8.6 - abs(x) * 3.95 / 2.05; G = sg.Polygon([(-2.08, 0), (2.08, 0), (2.08, zw(2.08)), (0, 8.6), (-2.08, zw(2.08))]).difference(sg.Polygon(pfad(*V0, (-.1,)))); E.platte(G, e0, D); dachl(E, [(-2.2, zw(2.2)), (0, 8.62), (2.2, zw(2.2))], -.02, e0 + .1, .11, DG); knolle(B, *E.P(0, .9, 0)[:2], 8.85, .13, DG)
        k = 9; ro = [(e0 - 1.95 * i / k, 3.75 - 1.75 * i / k, 3.2 - .2 * i / k, 5.53 - .58 * i / k) for i in range(k + 1)] + [(-1.0, 2.0, 3.0, 4.95)]; trichter(E, ro, lambda i, j, q: KL if min(j, q - 1 - j) == 0 else D if i % 2 else DK, (0., .8), 7); [E.linie(pfad(v - .05, zk, zs - .04, (.8,), 7), e - .1, .07, .09, D) for e, v, zk, zs in ro[1:-2:2]]; E.linie(pfad(3.9, 3.2, 5.64, (.8,), 7), e0 - .01, .14, .07, DK)
        e = -.95; T = sg.Polygon(pfad(2.04, 3., 4.98, (2.4,))); E.platte(T, e, D); al = [(.52 * math.sin(t) * (1 - .22 * abs(math.cos(t))), 3.87 + .82 * math.cos(t)) for t in np.linspace(0, 2 * pi, 21)[:-1]]; E.linie(al, e, .1, .09, D, True); E.platte(sg.Polygon(al), e + .012, TI); [E.linie([(v * .72 + .2 * math.cos(t), 3.28 + .2 * math.sin(t)) for t in np.linspace(0, 2 * pi, 13)[:-1]], e, .08, .08, D, True) for v in (-1, 1)]
        lm = [(-.27, 3.42), (-.22, 3.42), (-.2, 3.6), (.06, 3.6), (.08, 3.42), (.13, 3.42), (.15, 3.66), (.2, 3.78), (.31, 3.8), (.32, 3.88), (.2, 3.97), (.1, 3.93), (.04, 3.83), (-.2, 3.84), (-.29, 3.76), (-.33, 3.6), (-.28, 3.62)]; aus(E, sg.Polygon(lm).buffer(.012), e, e + .09, D, False)      # Lamm mit Kreuzfahne, vereinfacht
        E.linie([(-.1, 3.5), (.04, 4.5)], e, .035, .11, D); E.linie([(-.06, 4.37), (.1, 4.35)], e, .035, .115, D); aus(E, sg.Polygon([(-.01, 4.28), (-.3, 4.24), (-.24, 4.14), (-.32, 4.04), (-.04, 4.06)]), e, e + .07, D, False)
        bo = [(1.0 * math.cos(t) , 2.45 + .32 * math.sin(t)) for t in np.linspace(pi, 0, 9)]; E.platte(sg.Polygon([(-.95, .1), (.95, .1)] + [(x * .95, z) for x, z in bo[::-1]]), e + .03, 'holz'); E.linie(bo, e, .16, .12, D); E.linie([(0, .1), (0, 2.77)], e + .03, .05, .03, 'dark')
        for v in (-1, 1):       # schmiedeeiserne Bänder mit Ranken
            for z in (.55, 1.45, 2.3):
                E.linie([(v * .92, z), (v * .16, z)], e + .03, .055, .03, EI)
                for q in (-1, 1): E.linie([(v * (.62 - .22 * math.sin(t) * (1 - t / 9)), z + q * (.2 - .2 * math.cos(t) * (1 - t / 9)) * .9) for t in np.linspace(0, 4.6, 9)], e + .03, .035, .028, EI)
            E.kasten(v * .1 - .03, v * .1 + .03, e + .03, e + .1, 1.1, 1.35, 'brz')
        E.kasten(-1.75, 1.75, -1., e0 + .35, 0, .1, 'dq'); r = .62; zr = 6.6; E.linie([(r * math.cos(t), zr + r * math.sin(t)) for t in np.linspace(0, 2 * pi, 25)[:-1]], e0 - .02, .14, .1, D, True); E.platte(sg.Point(0, zr).buffer(r, 6), e0 + .012, TI); [E.linie([(.38 * math.cos(a) + .13 * math.cos(b), zr + .38 * math.sin(a) + .13 * math.sin(b)) for b in np.linspace(0, 2 * pi, 9)[:-1]], e0, .05, .07, D, True) for a in np.arange(8) * pi / 4]; E.linie([(.17 * math.cos(b), zr + .17 * math.sin(b)) for b in np.linspace(0, 2 * pi, 9)[:-1]], e0, .05, .07, D, True)
        gitter(E, -2.05, 2.05, 7.0, 8.78, .01, .4, D, sg.box(-2.05, 7., 2.05, 8.78).difference(sg.Polygon([(-2.2, zw(2.2)), (2.2, zw(2.2)), (0, 8.7)]))); E.kasten(-.08, .08, -.9, -.6, 4.62, 4.84, 'iron'); E.kasten(-.065, .065, -.88, -.64, 4.5, 4.63, 'lampe')
    B.kasten(CX - 2.9, -2.9, 24.3, 5.8, 5.8, .32, KL)
    # ---- Strebepfeiler und Ecktürmchen ----
    def pfeiler(x, y, n, ganz):
        if ganz:
            E = strebe(B, x, y, n, .98, [(0, 5.0, 1.04), (5.0, 8.75, .95), (8.75, 11.05, .86), (11.05, 14.55, .78)], .85)
            for z, a in ((8.78, .98), (11.08, .9)): gurt(E, -.56, .56, z + .1, .0, .34, KL, a)
        E = strebe(B, x, y, n, .62, [(13.8, 20.1, .52), (20.1, 23.4, .34)])
    for s in (1, -1):
        for v in (1, -1): pfeiler(CX + v * 2.36, s * A, (0, s), True); pfeiler(CX + v * A, s * 2.5, (v, 0), v < 0)
        for v in (1, -1):
            x, y = CX + v * 2.42, s * 2.42; r = .82; P = B.ecke(x, y, r); B.prisma(P, 15.7, 24.4, D); konsole(B, P, 15.7, (x - v * .2, y - s * .2, 14.2), D); [B.dreh(x, y, [(z - .1, r), (z - .1, r + .09), (z + .04, r + .09), (z + .2, r)], KL, 8) for z in (15.8, 17.1, 17.75)]; B.dreh(x, y, [(24.1, r), (24.15, r + .12), (24.32, r + .12), (24.65, .74)], KL, 8)
            H = Ef(B, x, y, r, math.atan2(s, v)); [(H.platte(sg.Polygon(pfad(.22, z + .9, z + 1.12, (z,))), .015, 'dark'), H.linie(pfad(.32, z + .9, z + 1.2, (z,)), 0., .08, .05, DK)) for z in (18.9, 21.6)]
            r = .73; B.prisma(B.ecke(x, y, r), 24.5, 26.8, D)
            for k in range(8): H = Ef(B, x, y, r, k * pi / 4); H.platte(sg.Polygon(pfad(.3, 26.05, 26.38, (24.9,))), .012, 'hex:3a1a12'); H.linie(pfad(.36, 26.05, 26.44, (24.85,)), 0., .07, .06, D)
            B.dreh(x, y, [(26.55, r), (26.7, r + .1), (26.86, r + .19), (26.98, r + .19), (27.1, r + .06)], KL, 8); B.dreh(x, y, [(27.05, r + .1), (30.95, .235)], 'sb' if (s, v) == (1, 1) else DK, 8); k_ = 'sb' if (s, v) == (1, 1) else KU
            for k in range(8): w = pi / 8 + k * pi / 4; f_ = 1 / math.cos(pi / 8); B.leiste([(x + q * f_ * math.cos(w), y + q * f_ * math.sin(w), z) for z, q in ((27.08, r + .1), (30.95, .235))], .1, .05, D if k_ == KU else 'sb', (math.cos(w), math.sin(w), .2))
            B.dreh(x, y, [(30.9, .25), (30.98, .27), (31.05, .24), (32.5, .1)], k_, 8); blume(B, x, y, 32.4, 1.2, k_)
    # ---- Backsteinhelm ----
    q = lambda z: 2.62 - (z - 26.3) * .1105; B.dreh(CX, 0, [(24.6, 2.62), (26.3, 2.62), (40.55, q(40.55))], HE, 8); f_ = 1 / math.cos(pi / 8)
    for k in range(8):
        w = pi / 8 + k * pi / 4; [B.leiste([(CX + r_(z) * f_ * math.cos(w), r_(z) * f_ * math.sin(w), z) for z in Z], b, h, D, (math.cos(w), math.sin(w), .11)) for r_, Z, b, h in ((q, (26.3, 40.6), .3, .1), (q, (42.2, 44.7), .13, .05))]
        H = Ef(B, CX, 0, 1.13, k * pi / 4); H.linie(pfad(.5, 41.35, 41.8, (40.95,)), .0, .09, .07, D); H.platte(sg.Polygon(pfad(.42, 41.35, 41.72, (40.95,))), .012, 'hex:3a1a12'); H.kasten(-.3, .3, -.05, .1, 40.82, 40.95, D)
    B.dreh(CX, 0, [(40.5, q(40.5)), (40.62, 1.13), (41.95, 1.13), (42.02, 1.2), (42.14, 1.2), (42.26, q(42.26)), (44.7, q(44.7))], D, 8); B.dreh(CX, 0, [(44.62, q(44.7) + .03), (44.72, q(44.7) + .05), (46.0, .27), (46.1, .32), (46.2, .24)], 'cu', 8); blume(B, CX, 0, 45.95, 1.4, KU)
