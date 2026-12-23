# Norddeutsche Landesbank (Behnisch, 2002): Blockrand und verdrehter Turm; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -.55
def bau(B):
    R = 'zugs'; BL = []; VOL = []; from shapely.prepared import prep
    def koerper_(P, z0, z1): VOL.append((prep(sg.Polygon(P).buffer(-.05)), z0, z1))
    def verdeckt(p, za, zb): q = sg.Point(p); return any(a - .1 <= za and zb <= b + .1 and P.contains(q) for P, a, b in VOL)      # Feld liegt in einem anderen Baukörper
    def gelaender(p, q, z0, z): p, q = np.array(p, float), np.array(q, float); L = math.dist(p, q); n = max(1, round(L / 3.4)); B.stab((*p, z), (*q, z), .035, R, 4); [B.stab((*(p + (q - p) * k / n), z0), (*(p + (q - p) * k / n), z), .03, R, 4) for k in range(n)]
    def glas(z0, z1, h=3.45, sockel=False, e=1.5, aus=.3):         # Glasfassade: Geschosse, blaue Brüstungsbänder, Öffnungsflügel
        def f(L, a, b):
            u_ = (np.array(b, float) - a) / L; m_ = np.array([-u_[1], u_[0]]); w_ = lambda x: np.array(a) + u_ * x + m_ * .25
            k = max(1, round((z1 - z0) / h)); g = (z1 - z0) / k; n = max(1, round(L / e)); w = L / n; t = []
            for j in range(k):
                z = z0 + g * j; t += auf(L / 2, z, L, .42, 'bru' if (j + int(z0)) % 2 else 'bru2') + lin([(0, z + .44), (L, z + .44)])
                for i in range(n):
                    if verdeckt(w_(w * (i + .5)), z + .5, z + g - .1): continue
                    q = math.sin(i * 1.7 + j * 5.1 + z0 * 2.3 + L) + math.sin(i * .37 + j * 2.9 + z0)
                    t += fen(w * (i + .5), z + .5, w - .07, g - .62, 'r', 1, 1, R, '' if q > 1.1 else 'dim') if q > .55 else auf(w * (i + .5), z + .5, w - .09, g - .62, 'gls1' if (i * 5 + j * 3) % 4 else 'gls2')
                t += [q for i in range(n) if (i * 7 + j * 3) % 5 == 0 and not verdeckt(w_(w * (i + .5)), z + .5, z + g - .1) for q in lin([(w * (i + .3), z + .5), (w * (i + .3), z + g - .1)])]
            return t
        return f
    def block(P, z0, z1, *k, **kw): BL.append((P, z0, z1, k, kw)); koerper_(P, z0, z1)
    def block_(P, z0, z1, dach='rf', unten='sof', h=3.45, att=.5, mat='glb2'):       # P im Umlauf W-S-O-N
        if sg.LinearRing(P).is_ccw: P = P[::-1]
        B.zug(P, z0, z1, mat, lambda i, L: glas(z0, z1, h)(L, P[i], P[(i + 1) % len(P)])); B.zug([tuple(p) for p in P], z1, z1 + att, 'bru2'); B.f([(*p, z1 + att * .4) for p in P], dach)
        if unten: B.f([(*p, z0) for p in P][::-1], unten)
        elif z0 > 1: B.zug(P, z0 - .7, z0, 'bru2')       # Sockel bis unter die Dachfläche darunter
        for a, b in zip(P, P[1:] + P[:1]): gelaender(a, b, z1 + att - .1, z1 + att + .6)
    def dreh_(cx, cy, l, b, w): c, s = math.cos(w), math.sin(w); return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in ((-l / 2, b / 2), (l / 2, b / 2), (l / 2, -b / 2), (-l / 2, -b / 2))]
    # ---- Blockrand ----
    A = sg.Polygon([(-73., -54.), (74.5, -56.), (74.5, 2.), (60., 2.), (60., -41.), (-54., -40.), (-54., 36.), (-49.6, 40.), (10., 39.), (10., 53.), (-64., 52.6), (-64., 38.), (-66., 38.), (-66., 6.), (-73., 6.)])
    ring_ = [((-73., 6.), (-66., 6.), (-66., 38.), (-54., 38.), (-54., -40.), (60., -41.), (60., 2.), (74.5, 2.), (74.5, -56.), (-73., -54.))]; P = list(ring_[0]); P = P if not sg.LinearRing(P).is_ccw else P[::-1]
    S = [(-64., 52.8), (28., 53.6), (28., 40.), (-64., 38.)]; RING = (P, S); koerper_(P, 0, 22.6); koerper_(S, 0, 19.6)
    def rand_():
     B.zug(P, 3.6, 22.6, 'glb2', lambda i, L: glas(3.6, 22.6, 3.8)(L, P[i], P[(i + 1) % len(P)])); B.zug(P, 0, 3.6, 'be', lambda i, L: [t for k in range(max(1, int(L / 4.2))) for t in fen(L / max(1, int(L / 4.2)) * (k + .5), .4, 3.6, 2.8, 'r', 2, 1, 'zugd', 'hi' if k % 3 == 0 else None)]); G = sg.Polygon(P); [B.f([(*V[i], 22.6) for i in t], 'ter') for V, T, _ in felder(G) for t in T]; B.zug(P, 22.6, 23.4, 'zugs')
     B.zug(S, 3.6, 19.6, 'glb2', lambda i, L: glas(3.6, 19.6, 4.)(L, S[i], S[(i + 1) % 4])); B.zug(S, 0, 3.6, 'be', lambda i, L: [t for k in range(max(1, int(L / 4.2))) for t in fen(L / max(1, int(L / 4.2)) * (k + .5), .4, 3.6, 2.8, 'r', 2, 1, 'zugd', 'hi' if k % 3 == 0 else None)]); B.f([(*p, 19.6) for p in S], 'ter'); B.zug(S, 19.6, 20.3, 'zugs')
    for a, b in (((74.9, -56.4), (-73., -54.4)), ((-73.4, -54.), (-73.4, 6.)), ((-64., 53.4), (28., 54.2))):       # vorgesetzte Glasscheibe zur Straße
        a, b = np.array(a), np.array(b); L = math.dist(a, b); u = (b - a) / L; n = int(L / 5.4); [B.stab((*a, z), (*b, z), .055, R, 4) for z in (7.4, 11.2, 15., 18.8, 23.6)]; [B.stab((*(a + u * L * k / n), 4.), (*(a + u * L * k / n), 24.2), .06, R, 6) for k in range(n + 1)]; m = np.array([-u[1], u[0]]); [B.stab((*(a + u * L * k / n), z), (*(a + u * L * k / n - m * .75), z), .035, R, 4) for k in range(n + 1) for z in ((7.4, 15., 23.2) if a[1] < 50 else (7.4, 15.))]
    block([(20., -42.4), (69., -43.), (69., -51.), (20., -50.6)], 23., 26.8, 'ter', None); block([(-65., -42.), (18., -41.6), (18., -50.4), (-65., -50.)], 23., 24.2, 'ter', None, 1.4); block([(61., 1.), (69., 1.), (69., -42.), (61., -42.)], 23., 26.8, 'ter', None)
    for x, y, w, l, h in ((-40., -48., 2.4, 3., 1.6), (-16., -47., 5., 2.4, 1.4), (6., -47., 6., 2.2, 1.6), (40., -48., 6., 3., 1.6), (-62., -30., 3., 3., 1.8), (-62., -18., 4., 7., 1.5), (-61., 2., 2.4, 9., 1.4)): B.kasten(x, y, 24.2 if x > 19 else 24.4 if y < -40 else 22.8, w, l, h + (2.8 if x > 19 else 0), 'zugd')
    for x, w in ((-30., 3.), (-20., 7.), (2., 3.)): B.kasten(x, 45., 19.8, w, 3., 1.6, 'zugd')
    B.f([(-54., -40., .06), (60., -41., .06), (60., 2., .06), (28., 6., .06), (28., 40., .06), (-54., 38., .06)][::-1], 'pave')
    # Wasserbecken und Pflanzflächen im Hof
    B.f([(-46., 37., .1), (6., 37.5, .1), (6., 20., .1), (-20., 34., .1), (-40., 24., .1)][::-1], 'glh'); B.f([(-48., -34., .1), (-30., -36., .1), (-24., -26., .1), (-47., -30., .1)][::-1], 'gras'); [B.kasten(-47. + 4 * k, -33.4, .1, 3., 1.2, .5, 'grf') for k in range(4)]
    # ---- Arme vom Rand zum Turm ----
    block([(24., 4.), (32., 7.), (61., 2.), (61., -22.), (56., -20.)], 8., 26.6, 'ter'); block([(28., 5.6), (65., -4.), (62., -14.), (27., -3.)], 27., 33.6, 'ter')
    block([(10., 40.), (28., 40.), (28., 10.), (10., 12.)], 6., 26.8, 'ter'); block([(16.6, 42.), (25.4, 38.4), (19., 10.), (9.4, 13.)], 27.2, 30.6, 'ter', 'sof', 3.4)
    # ---- Turm: verdrehte, auskragende Kuben ----
    w1 = .885; K = dreh_(10., -9., 16., 13., w1); block(K, 0, 66., 'rf', None, 3.55)
    block([(-18.6, -2.), (-2., 1.), (0., -10.), (-14.6, -17.6)], 9., 19.6, 'rf'); block([(-7.4, 17.6), (24.6, 9.), (22., 1.), (-4., 6.)], 20.4, 34., 'ter')
    block([(-4., 7.), (24., 8.), (14., -9.), (-2.6, -12.)], 28., 37., 'glh'); [B.leiste([(-3. + 3. * k, 6.6, 37.6), (-2. + 2.2 * k, -10., 37.6)], .1, .1, R) for k in range(9)]
    block(dreh_(24.4, 1., 27., 11., w1 + .02), 35.6, 39.8, 'pave'); block(dreh_(22.6, -2.4, 29., 11.6, w1 - .03), 40.2, 46.8, 'pave')
    block(dreh_(6., -19.6, 33., 14., w1 + .13), 43.8, 51.2, 'rf'); block(dreh_(3.4, -17.4, 25., 19., w1 - .14), 55.6, 62.4, 'rf'); block(dreh_(6.4, -13., 26., 21., w1 + .06), 62.8, 66.2, 'rf')
    block(dreh_(4., -22., 12., 20., w1 + .34), 51.6, 55.2, 'rf')
    for k in range(4): block(dreh_(20.4 + (k % 2) * .9, -14.6 - (k % 2) * .8, 7.4, 6.4, w1 + (-.18 if k % 2 else .16)), 47.6 + k * 3.7, 51. + k * 3.7, 'rf', 'sof', 3.4)      # Stapel verdrehter Erker
    # Stützen, blauer Schacht, Fachwerk
    for x, y, z in ((31., 8., 35.6), (27.6, 11., 35.6), (-5., 14., 20.4), (4., 15., 20.4), (-14., -12., 9.), (-15., -5., 9.), (0., -32., 43.8), (-6., -26., 43.8), (30., 1., 35.6)): B.stab((x, y, 0), (x, y, z), .55, 'be', 14)
    B.prisma(dreh_(-1.6, -8., 3.6, 3., w1), 0, 35., 'fin-b'); [B.stab((-12. + 2 * k, -18. - k, 0), (-6. + 2 * k, -24. - k, 43.8), .16, R, 6) for k in (0, 1)]
    # Technikaufbau
    Q = dreh_(9.6, -11., 15., 9., w1); block(Q, 66.6, 70.2, 'rf', None, 3.6); Q2 = dreh_(13.4, -7.6, 5., 4.4, w1); B.zug(Q2 if not sg.LinearRing(Q2).is_ccw else Q2[::-1], 66.6, 80., 'zugs', lambda i, L: [q for z in np.arange(68., 79.6, 1.1) for q in lin([(0, z), (L, z)])]); B.prisma(Q2, 80., 80.4, 'zugd')
    T = dreh_(4.6, -15.6, 15., 13., w1)
    for i in range(4): a, b = np.array(T[i]), np.array(T[(i + 1) % 4]); [B.leiste([(*a, z), (*b, z)], .28, .1, R) for z in np.arange(67.2, 72.8, .62)]; [B.stab((*(a + (b - a) * k / 5), 66.4), (*(a + (b - a) * k / 5), 73.2), .1, R, 6) for k in range(5)]
    for k in range(6): B.kasten(2. + (k % 3) * 2.2, -19. + (k // 3) * 2.4, 66.6, 1.7, 1.8, 1.8, 'zugd')
    for x, y, z in ((13., -8., 80.4), (0., -21., 73.2)): B.stab((x, y, z), (x, y, z + 3.6), .06, R, 6); B.kasten(x - .15, y - .15, z + 3.6, .3, .3, .3, 'nav-r')
    # ---- Glasfalten der Halle ----
    def falte(P, n=9, m='glf', wand=True):       # Glasfläche als Regelfläche mit Stabwerk, darunter eingerückte Glaswand bis zum Boden
        P = [np.array(p, float) for p in P]; k = max(4, n // 2); F = lambda s, t: (P[0] * (1 - s) + P[1] * s) * (1 - t) + (P[3] * (1 - s) + P[2] * s) * t; S_, T_ = np.linspace(0, 1, n), np.linspace(0, 1, k)
        for a, b in zip(S_, S_[1:]):
            for c, d in zip(T_, T_[1:]): q = [tuple(F(*x)) for x in ((a, c), (b, c), (b, d), (a, d))]; B.f(q[:3], m); B.f([q[0], q[2], q[3]], m)
        for a in S_: B.stab(tuple(F(a, 0)), tuple(F(a, 1)), .085, R, 4)
        for c in T_: B.stab(tuple(F(0, c)), tuple(F(1, c)), .075, R, 4)
        if not wand: return
        E = [(.05, .05), (.95, .05), (.95, .95), (.05, .95)]
        for a, b in zip(E, E[1:] + E[:1]):
            for i in range(6):
                p, q = [F(*(np.array(a) + (np.array(b) - a) * v / 6)) for v in (i, i + 1)]; z = min(p[2], q[2])
                B.f([(p[0], p[1], 0), (q[0], q[1], 0), tuple(q), tuple(p)], 'glb2'); B.stab((p[0], p[1], 0), tuple(p), .06, R, 4)
                if z > 3.4: B.stab((p[0], p[1], 3.), (q[0], q[1], 3.), .05, R, 4)
    falte([(-40., 21., 1.4), (-20., 31., 1.4), (-2., 6., 9.4), (-10., -3., 9.4)], 12); falte([(-20., 31., 1.4), (4., 34., .6), (8., 14., 7.), (-2., 6., 9.4)], 10);
    falte([(-34., -30., .6), (-46., -14., .6), (-16., -8., 9.), (-10., -22., 10.)], 9); falte([(12., -39., 1.), (40., -34., 5.), (32., -8., 9.), (18., -16., 9.6)], 12); falte([(40., -34., 5.), (59., -30., 1.), (56., -18., 8.), (32., -8., 9.)], 9); falte([(-14., -39.6, 10.), (-6., -39.6, 10.), (2., -30., 10.4), (-4., -26., 10.4)], 5, 'glf', False)
    # Glasröhre als Brücke
    for a, b, z in (((-54.6, -2.), (5., -9.6), 5.6), ((-54., 30.), (-54.1, 30.), 5.6)):
        a, b = np.array(a), np.array(b); L = math.dist(a, b)
        if L < 1: continue
        B.stab((*a, z + 1.4), (*b, z + 1.4), 1.45, 'glf', 14); u = (b - a) / L; m = np.array([-u[1], u[0]]); [B.leiste([(*(a + u * L * k / 20 + m * 1.52 * math.cos(t)), z + 1.4 + 1.52 * math.sin(t)) for t in np.linspace(0, 2 * pi, 13)], .1, .08, R, (*u, 0)) for k in range(21)]; [B.stab((*(a + u * L * t), 0), (*(a + u * L * t), z), .3, 'be', 10) for t in (.18, .36, .54)]
    rand_(); [block_(P_, a, b, *k, **kw) for P_, a, b, k, kw in BL]
    B.schrift((-20., 53.7, 16.6), (0, 1), 1.5, 'NORD/LB', 'lbl', 1., 'sans', .15); B.schrift((20., -56.4, 19.4), (0, -1), 1.8, 'NORD/LB', 'lbl', 1., 'sans', .15)
