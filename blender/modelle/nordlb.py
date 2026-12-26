# Norddeutsche Landesbank (Behnisch, Behnisch & Partner, 2002). Rand: Grundriss/Höhen LGLN. Turm und Arme 26.12.2026 neu: Punkte aus fünf Google-Earth-Bildern (ref/nordlb/foto v_07, 08, 10, 13, 15) zurückgerechnet, Kameras an den bekannten Ecken eingepasst, Streuung rund 1 bis 2 m
# Gliederung der Fassaden, Glasschacht und Unterschnitt am Aegidientorplatz nach Fotos (Wikimedia Commons). Hallenfalten im Hof bleiben vereinfacht
from modell import *
BLICK = 1.02
R, SED = 'zugs', 'grf'
def bau(B):
    from shapely.prepared import prep
    BL, VOL = [], []
    def merke(P, z0, z1): VOL.append((prep(sg.Polygon(P).buffer(-.05)), z0, z1))
    def verdeckt(p, za, zb): q = sg.Point(p); return any(a - .1 <= za and zb <= b + .1 and P.contains(q) for P, a, b in VOL)      # Feld liegt in einem anderen Baukörper
    def um(P): P = [tuple(p) for p in P]; return P[::-1] if sg.LinearRing(P).is_ccw else P       # Umlauf W-S-O-N
    def stange(p, q, z0, z, ab=4.6): p, q = np.array(p, float), np.array(q, float); L = math.dist(p, q); n = max(1, round(L / ab)); B.stab((*p, z), (*q, z), .035, R, 4); [B.stab((*(p + (q - p) * k / n), z0), (*(p + (q - p) * k / n), z), .025, R, 4) for k in range(n)]
    def glas(z0, z1, h=3.5, art=''):         # Glasband je Geschoss: schmale Deckenkante, durchlaufende Scheiben mit Pfosten, abends zusammenhängende helle Büros; art: 'w' helle Bänder, 'l' Lamellen, 'k' Treppenkern in der Mitte hell
        def f(L, a, b):
            if L < .5: return []
            a, b = np.array(a, float), np.array(b, float); u_ = (b - a) / L; m_ = np.array([-u_[1], u_[0]]); k = max(1, round((z1 - z0) / h)); g = (z1 - z0) / k; n = max(1, round(L / 1.35)); w = L / n; t = []; s0 = a[0] * .13 + a[1] * .07
            for j in range(k):
                z = z0 + g * j; t += auf(L / 2, z, L, .4, 'mem' if 'w' in art and j in (1, 2) else R); y0, y1 = z + .4, z + g
                def zu(i):
                    if verdeckt(a + u_ * w * (i + .5) + m_ * .25, y0 + .1, y1 - .1): return None
                    if 'k' in art and abs(w * (i + .5) - L * .5) < 1.4: return 3
                    q = math.sin(i * .23 + j * 3.7 + s0 + z0) + .8 * math.sin(i * .57 + j * 1.9 + 2 * s0) + .5 * math.sin(i * 1.31 + j * 5.3); return 2 if q > .8 else 1 if q > .5 else 0
                S = [zu(i) for i in range(n)]; i = 0
                while i < n:
                    e = i
                    while e < n and S[e] == S[i] and (S[i] in (0, None) or e - i < 3): e += 1
                    c, br = w * (i + e) / 2, w * (e - i)
                    if S[i] == 0: t += auf(c, y0, br, y1 - y0, 'gls1' if (i * 3 + j) % 4 else 'gls2') + auf(c, y0 + .85, br, .06, 'tm')
                    elif S[i] is not None: t += fen(c, y0 + .025, br - .08, y1 - y0 - .05, 'r', e - i, 1, R, {1: 'dim', 2: '', 3: 'hi'}[S[i]], .05)
                    i = e
                t += [q for i in range(1, n) if S[i] == 0 and S[i - 1] == 0 for q in auf(w * i, y0, .07, y1 - y0, 'tm')]       # Pfosten in 'tm': kommt nicht in die Lichtkarte (sonst wird sie höher als 4096), Farbe im Lichtplan
                if 'l' in art: t += [q for v in np.arange(.75, g - .2, .42) for q in auf(L / 2, z + v, L - .1, .1, 'zugd')]
            return t
        return f
    def block(P, z0, z1, *k, **kw): P = um(P); BL.append((P, z0, z1, k, kw)); merke(P, z0, z1)
    def block_(P, z0, z1, dach=SED, unten='sof', h=3.5, att=.45, art='', gel=True, seiten=None):
        c = np.mean(P, 0); B.zug(P, z0, z1, 'dark', lambda i, L: glas(z0, z1, h, (seiten or {}).get(i, art))(L, P[i], P[(i + 1) % len(P)])); B.zug(P, z1, z1 + att, 'bru2'); G = sg.Polygon(P)
        B.platte((0, 0, z1 + att - .01), (1, 0, 0), (0, 1, 0), G, 'kc' if dach != 'glh' else 'glh', 0., (0, 0, 1))
        if dach == SED: I = G.buffer(-.9, join_style='mitre'); I.is_empty or B.platte((0, 0, z1 + att + .06), (1, 0, 0), (0, 1, 0), I, SED, 0., (0, 0, 1))
        if unten: B.platte((0, 0, z0), (1, 0, 0), (0, 1, 0), G, unten, 0., (0, 0, -1))
        elif z0 > 1: B.zug(P, z0 - .7, z0, 'bru2'); 22.9 < z0 < 23.1 or B.platte((0, 0, z0 - .7), (1, 0, 0), (0, 1, 0), G, 'sof', 0., (0, 0, -1))
        for a, b in zip(P, P[1:] + P[:1]) if gel else (): stange(a, b, z1 + att - .1, z1 + att + .7)
    def riegel(E, N, w, z0, z1, *k, **kw): E, N = np.array(E, float), np.array(N, float); d = (N - E) / math.dist(E, N); m = np.array((d[1], -d[0])); block([E, N, N + m * w, E + m * w], z0, z1, *k, **kw)       # E Ostecke, N Nordecke, w Tiefe nach Südwesten
    def dreh_(cx, cy, l, b, w): c, s = math.cos(w), math.sin(w); return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in ((-l / 2, b / 2), (l / 2, b / 2), (l / 2, -b / 2), (-l / 2, -b / 2))]
    # ---- Blockrand: vier Bürogeschosse über zwei niedrigeren; am Aegidientorplatz und unter dem Ostflügel offen auf Stützen ----
    P = um([(-73., 6.), (-66., 6.), (-66., 38.), (-54., 38.), (-54., -40.), (60., -41.), (60., 2.), (74.5, 2.), (74.5, -56.), (-73., -54.)]); offen = sg.box(46, -60, 80, 6); PU = um(list(sg.Polygon(P).difference(offen).exterior.coords)[:-1]); zu = 7.8
    S1 = um([(-63.95, 45.9), (27.95, 46.5), (28., 53.6), (-64., 52.8)]); S2 = um([(-64., 38.), (28., 39.6), (28., 46.9), (-64., 46.3)]); WI = um([(-54.2, -33.), (-50.6, -33.), (-48.2, 12.2), (-54.2, 13.4)])
    for Q, a, b in ((P, zu, 22.6), (PU, 0, zu), (S1, 0, 15.4), (S2, 0, 20.2), (WI, 3.6, 14.6)): merke(Q, a, b)
    def laden(i, L, Q):       # Erdgeschoss: hohe Schaufenster, zur Friedrichswallseite hell
        a, b = Q[i], Q[(i + 1) % len(Q)]; n = max(1, round(L / 4.05)); w = L / n; nord = a[1] < -50 and b[1] < -50; t = auf(L / 2, 3.75, L, .4, R)
        for j in range(n):
            if verdeckt(np.array(a) + (np.array(b) - a) * (j + .5) / n + np.array((-(b[1] - a[1]), b[0] - a[0])) / L * .25, .2, 3.4): continue
            t += fen(w * (j + .5), .25, w - .3, 3.35, 'r', 3, 1, 'blei', 'hi' if nord and j % 5 < 3 or a[0] > 40 and b[0] > 40 else 'dim' if j % 4 == 1 else 'off', .07)
        return t
    def rand_():
        A = {}
        for i in range(len(P)): (ax, ay), (bx, by) = P[i], P[(i + 1) % len(P)]; A[i] = 'w' if (ay < -50 and by < -50) or (ax > 70 and bx > 70) or (ax < -70 and bx < -70) else ''
        B.zug(P, zu, 22.6, 'dark', lambda i, L: glas(zu, 22.6, 3.7, A[i])(L, P[i], P[(i + 1) % len(P)])); B.zug(PU, 0, zu, 'dark', lambda i, L: laden(i, L, PU) + glas(4.15, zu, 3.65)(L, PU[i], PU[(i + 1) % len(PU)]))
        B.zug(P, 22.6, 23.3, 'mem'); B.platte((0, 0, 23.29), (1, 0, 0), (0, 1, 0), sg.Polygon(P), 'kc', 0., (0, 0, 1)); B.platte((0, 0, zu), (1, 0, 0), (0, 1, 0), sg.Polygon(P).intersection(offen), 'sof', 0., (0, 0, -1))
        for x, y in [(x, y) for x in (48.6, 54., 59.4, 64.8, 72.9) for y in (-54.4, -42.6)] + [(x, y) for x in (61.6, 72.9) for y in (-34., -26., -18., -10., -.4)]: B.stab((x, y, 0), (x, y, zu), .3, 'be', 10)
        for Q, z in ((S1, 15.4), (S2, 20.2)):
            B.zug(Q, 4.15, z, 'dark', lambda i, L: glas(4.15, z, 3.75)(L, Q[i], Q[(i + 1) % 4])); B.zug(Q, 0, 4.15, 'dark', lambda i, L: laden(i, L, Q)); B.zug(Q, z, z + .5, 'bru2'); B.platte((0, 0, z + .49), (1, 0, 0), (0, 1, 0), sg.Polygon(Q), 'kc', 0., (0, 0, 1))
        B.platte((0, 0, 20.76), (1, 0, 0), (0, 1, 0), sg.Polygon(S2).buffer(-.9, join_style='mitre'), SED, 0., (0, 0, 1))
        B.zug(WI, 3.6, 14.6, 'dark', lambda i, L: glas(3.6, 14.6, 3.65)(L, WI[i], WI[(i + 1) % 4])); B.zug(WI, 14.6, 15.05, 'bru2'); B.platte((0, 0, 15.04), (1, 0, 0), (0, 1, 0), sg.Polygon(WI), SED, 0., (0, 0, 1)); B.platte((0, 0, 3.6), (1, 0, 0), (0, 1, 0), sg.Polygon(WI), 'sof', 0., (0, 0, -1)); [B.stab((x, y, 0), (x, y, 3.6), .22, 'be', 8) for x, y in ((-51.6, -30.), (-51., -18.), (-50.4, -6.), (-49.8, 5.), (-49.4, 11.))]
    # vorgesetzte Glasscheibe zu Friedrichswall und Aegidientorplatz: Pfosten, Riegel, oben Lamellen
    for a, b, z0 in (((75.4, -57.3), (-73.6, -55.3), 7.4), ((75.4, 2.4), (75.4, -57.3), 7.4)):
        a, b = np.array(a), np.array(b); L = math.dist(a, b); u = (b - a) / L; n = int(L / 5.4); m = np.array([-u[1], u[0]])
        for z in (7.6, 11.4, 15.1, 18.8, 22.5, 24.9): B.stab((*a, z), (*b, z), .05, R, 4)
        for k in range(n + 1): p = a + u * L * k / n; B.stab((*p, z0), (*p, 24.9), .055, R, 5); [B.stab((*p, z), (*(p - m * .95), z), .03, R, 4) for z in (11.4, 18.8, 22.5)]; B.stab((*p, 24.9), (*(p - m * 1.5), 25.2), .035, R, 4)
        for e in (.35, .75, 1.15): B.stab((*(a - m * e), 24.95 + e * .2), (*(b - m * e), 24.95 + e * .2), .03, R, 4)
    for z in (4.2, 7.9, 11.7, 15.2):       # Wartungsstege an der Bleichenstraße
        a, b = np.array((-64., 53.4)), np.array((28.2, 54.2)); B.stab((*a, z), (*b, z), .05, R, 4); [B.stab((*(a + (b - a) * k / 17), z), (*(a + (b - a) * k / 17 - (0, .7)), z), .03, R, 4) for k in range(18)]
    # Dachgeschosse des Rands, zurückgesetzt
    block([(16., -42.), (71., -43.), (71., -52.), (16., -51.4)], 23., 26.4, SED, None); block([(-65., -41.6), (4., -41.2), (4., -50.8), (-65., -50.4)], 23., 24.2, SED, None, 1.4, gel=False); block([(61.4, 1.), (71., 1.), (71., -42.9), (61.4, -42.8)], 23., 26.4, SED, None); block([(-71.6, 5.), (-61.5, 5.), (-61.5, -41.6), (-71.6, -41.6)], 23., 24.2, SED, None, 1.4, gel=False)
    for x, y, w, l, h, z, m in ((-40., -48., 2.4, 3., 1.5, 24.7, 'zugd'), (-16., -47., 5., 2.4, 1.2, 24.7, 'mem'), (30., -48., 6., 2.2, 1.6, 26.9, 'zugd'), (52., -47.6, 5., 3., 1.4, 26.9, 'mem'), (64., -14., 3., 4., 1.6, 26.9, 'zugd'), (-68., -30., 3., 3., 1.8, 24.7, 'zugd'), (-68., -14., 4., 7., 1.2, 24.7, 'mem'), (-30., 40.5, 6., 3., 1.6, 20.6, 'mem'), (-16., 41., 5., 3., 1.6, 20.6, 'zugd'), (8., 41., 3., 3., 1.6, 20.6, 'zugd')): B.kasten(x, y, z - .1, w, l, h + .1, m, m)
    for a, b in (((-62., -46.), (0., -46.6)), ((20., -46.8), (66., -47.4)), ((66., -44.), (66., -2.)), ((-66.5, -38.), (-66.5, 2.))):       # Laufstege
        a, b = np.array(a), np.array(b); u = (b - a) / math.dist(a, b); m = np.array([-u[1], u[0]]) * .55; z = 24.86 if a[0] < 10 else 27.06; [B.leiste([(*(a + m * k), z), (*(b + m * k), z)], .1, .08, 'zugd') for k in (-1, 1)]; n = int(math.dist(a, b) / 2.2); [B.leiste([(*(a + (b - a) * k / n - m), z), (*(a + (b - a) * k / n + m), z)], .08, .06, 'zugd') for k in range(n + 1)]
    # ---- Hof: Platten, Wasser, schräg ansteigende Rasenflächen mit gläsernem Einschnitt ----
    B.f([(-54., -40., .06), (46., -41., .06), (74., -56., .06), (74., 2., .06), (28.6, 8., .06), (28., 39.6, .06), (-54., 38., .06)][::-1], 'pave'); B.f([(-46., 36.5, .12), (6., 37.5, .12), (6., 29., .12), (-20., 30., .12), (-44., 24., .12)][::-1], 'glh')
    KW, KT, KO, M1, M2 = (-42.6, 18.6, 4.2), (-7.6, 6.8, 11.6), (-2.8, 22.6, 4.), (-20.6, 26.4, 3.4), (-16.6, 26.2, 3.4)
    for a, b in ((KW, M1), (M2, KO)):
        B.f([a, b, KT], 'gras')
        for p, q in ((a, b), (b, KT), (KT, a)): B.f([(p[0], p[1], .06), (q[0], q[1], .06), q, p], 'glb2'); B.leiste([p, q], .3, .14, 'mem')
    B.f([M1, M2, KT], 'glf'); [B.stab(tuple(np.array(M1) + (np.array(KT) - M1) * t), tuple(np.array(M2) + (np.array(KT) - M2) * t), .06, R, 4) for t in np.linspace(0, .9, 9)]; B.f([(*M1[:2], .06), (*M2[:2], .06), M2, M1], 'glb2')
    B.f([(-48., -34., .1), (-30., -36., .1), (-24., -26., .1), (-47., -30., .1)][::-1], 'gras')
    # ---- Arme vom Rand zum Turm ----
    block([(24., 4.), (29.2, 7.9), (60.5, 2.), (60.5, -22.), (56., -20.)], 8., 26.4); block([(28., 7.2), (64.9, -4.2), (62.7, -13.5), (27., -2.5)], 27.2, 30.8)
    block([(10., 39.8), (28.4, 39.8), (29.2, 8.), (10., 12.)], 6., 21.4, 'kc'); block([(11., 38.6), (25.4, 38.6), (26.2, 11.), (11., 13.)], 21.8, 25.3, SED, None); block([(15.9, 41.4), (24.9, 38.6), (16.4, 11.6), (7.6, 14.8)], 25.9, 29.4)
    block([(-18.6, -2.), (-2., 1.), (0., -10.), (-14.6, -17.6)], 9., 19.6); block([(-7.8, 13.6), (22., 11.5), (22., 1.), (-4., 6.)], 27.2, 34.2); block([(-5., 8.), (24., 8.), (14., -9.), (-4., -13.)], 28., 36.6, 'glh', gel=False); [B.leiste([(-4.4 + 3. * k, 7.5, 37.), (-3.6 + 2. * k, -11.5 + .25 * k, 37.)], .1, .1, R) for k in range(9)]
    # ---- Turm ----
    w1 = .80; block([(5., -8.), (12.6, -.6), (20., -8.6), (12., -16.4)], 0, 36., 'kc', None, 3.6, gel=False)       # Fuß und Kern
    riegel((31., 4.5), (9., -26.), 10., 27.6, 34.4, 'kc'); block([(8., -6.), (22., 3.), (26., -4.), (6., -24.), (0., -18.)], 34.6, 36.7, 'kc', None, 2.1, gel=False)
    for E, N, z in (((36.6, 7.8), (5.7, -34.3), 36.9), ((32.9, 2.1), (1.7, -32.8), 40.45), ((29.9, -1.4), (-1.6, -31.8), 44.), ((25.5, -3.3), (-6.1, -28.8), 47.55)): riegel(E, N, 9., z, z + 3.45, 'kc', att=.1, art='k')      # vier Riegel, jeder weiter gedreht und versetzt; freie Enden sind Terrassen
    riegel((21., -10.), (1., -25.), 9., 51.1, 53.8, 'kc', None, 2.7, gel=False); riegel((25.7, -10.9), (1., -29.2), 13., 53.8, 63.3, 'kc', 'sof', 3.17, art='k'); riegel((23., -10.6), (4., -24.6), 9.5, 63.6, 66.4, 'kc', None, 2.8)
    block([(-3.2, -22.2), (-10.8, -19.), (4.3, -5.4), (11.9, -8.6)], 38.2, 66.6, 'kc', 'sof', 3.55, seiten={i: 'l' for i in range(4)}); block([(3.8, -6.6), (9., -1.2), (13.2, -5.2), (8., -10.6)], 36.8, 66.2, 'kc', None, 3.55, gel=False)
    for (x, y), z in (((32.6, 8.6), 40.75), ((29.6, 4.), 44.3), ((26.2, .6), 47.8)): B.dreh(x, y, [(z - .3, 1.5), (z - .08, 1.5), (z - .08, 1.3), (z + .06, 1.24), (z + .06, .02)], SED, 14); B.dreh(x, y, [(z - .3, 1.7), (z + .02, 1.7), (z + .02, 1.48), (z - .1, 1.48)], 'mem', 18)      # runde Pflanzbeete
    # Glasschacht mit weißer Südwestwand, darüber die abgestufte Glaskrone
    def kaefig(Q, z0, z1, mat, dz=2.45, deckel=True, feld=1.35, offen_=()):
        Q = um(Q)
        for i in range(4):
            a, b = np.array(Q[i], float), np.array(Q[(i + 1) % 4], float); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]]); n = max(1, round(L / feld)); k = max(1, round((z1 - z0) / dz))
            if i not in offen_: B.f([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], mat)
            for j in range(k + 1): z = z0 + (z1 - z0) * j / k; B.leiste([(*(a + m * .02), z), (*(b + m * .02), z)], .12, .09, R, (*m, 0))
            for j in range(n + 1): p = a + u * L * j / n + m * .02; B.leiste([(*p, z0), (*p, z1)], .1 if j in (0, n) else .05, .07, R, (*m, 0))
        if deckel: B.f([(*p, z1 - .1) for p in Q], 'kc')
    Q = [(12.8, 3.6), (18.2, -1.6), (13., -6.8), (7.6, -1.6)]; kaefig(Q, 36.8, 65.8, 'glg', 3.55); a, b = np.array(Q[3]), np.array(Q[0]); u = (b - a) / math.dist(a, b); m = np.array([-u[1], u[0]]); B.prisma([tuple(a + u * v + m * e) for v, e in ((.2, -.3), (7.2, -.3), (7.2, .28), (.2, .28))], 36.8, 67.6, 'mem', 'mem')
    kaefig([(12.6, -5.9), (8.8, -2.3), (5., -6.3), (8.8, -9.9)], 66.2, 82.4, 'glg'); kaefig([(12.5, -6.), (9.9, -3.5), (7.4, -6.2), (10., -8.7)], 82.4, 86., 'fin-b', 3.6); kaefig(dreh_(3.6, -11.6, 6.4, 6.4, w1), 66.9, 79.6, 'glg', 2.5); kaefig(dreh_(-1.2, -16., 7.4, 6.6, w1), 66.9, 74.2, 'gls2', .9, feld=3.4)
    T = dreh_(15.2, -15.5, 4.2, 4.2, w1 - .15); B.prisma(T, 66.4, 73.4, 'zugd', 'mem'); [B.leiste([(*p, z), (*q, z)], .1, .06, R) for z in np.arange(67.2, 73.2, 1.) for p, q in zip(T, T[1:] + T[:1])]; [B.kasten(9.6 + 1.5 * k, -20.4 + 1.1 * k, 66.7, 1.1, 1.1, .7, 'zugd') for k in range(3)]
    B.stab((11., -6., 86.), (11., -6., 89.), .05, R, 6); B.kasten(10.88, -6.12, 89., .24, .24, .24, 'nav-r')
    # Stützen
    for x, y, z in ((33., 6.5, 27.6), (27.6, 11., 27.2), (-4., 11.6, 27.2), (4., 11.4, 27.2), (-14., -12., 9.), (-15., -5., 9.), (-1., -17., 38.2), (-7., -16.6, 38.2), (6., -29., 36.9), (11., -25., 27.6), (40., 3., 8.), (52., 0., 8.), (24., 30., 6.), (13., 30., 6.), (24., 18., 6.)): B.stab((x, y, 0), (x, y, z), .5 if z > 20 else .3, 'be', 14)
    B.prisma(dreh_(-1.4, -8., 3.6, 3., w1), 0, 28., 'fin-b')
    # ---- Glasfalten der Halle ----
    def falte(P, n=9, m='glf', wand=True):       # Glasfläche als Regelfläche mit Stabwerk, darunter eingerückte Glaswand bis zum Boden
        P = [np.array(p, float) for p in P]; k = max(4, n // 2); F = lambda s, t: (P[0] * (1 - s) + P[1] * s) * (1 - t) + (P[3] * (1 - s) + P[2] * s) * t; S_, T_ = np.linspace(0, 1, n), np.linspace(0, 1, k)
        for a, b in zip(S_, S_[1:]):
            for c, d in zip(T_, T_[1:]): q = [tuple(F(*x)) for x in ((a, c), (b, c), (b, d), (a, d))]; B.f(q[:3], m); B.f([q[0], q[2], q[3]], m)
        for a in S_: B.stab(tuple(F(a, 0)), tuple(F(a, 1)), .085, R, 4)
        for c in T_: B.stab(tuple(F(0, c)), tuple(F(1, c)), .075, R, 4)
        if not wand: return
        D = [F(*q) for q in ((.13, .13), (.87, .13), (.87, .87), (.13, .87))]; O_ = [(d[0], d[1], max(.1, d[2] - .45)) for d in D]; [B.f([(*O_[i][:2], 0), (*O_[(i + 1) % 4][:2], 0), O_[(i + 1) % 4], O_[i]], 'dark') for i in range(4)]; B.f(O_[:3], 'dark'); B.f([O_[0], O_[2], O_[3]], 'dark')       # dunkler Kern gegen Durchblick
        E = [(.05, .05), (.95, .05), (.95, .95), (.05, .95)]
        for a, b in zip(E, E[1:] + E[:1]):
            for i in range(6):
                p, q = [F(*(np.array(a) + (np.array(b) - a) * v / 6)) for v in (i, i + 1)]; z = min(p[2], q[2]) - .12
                if z < 1.6: B.f([(p[0], p[1], 0), (q[0], q[1], 0), (*q[:2], q[2] - .12), (*p[:2], p[2] - .12)], 'glb2'); continue
                L = math.dist(p[:2], q[:2]); w_ = np.array([q[0] - p[0], q[1] - p[1]]) / L; o_ = np.array([-w_[1], w_[0]]); mi = F(.5, .5)[:2]; p2, q2 = (p, q) if o_ @ (p[:2] - mi) > 0 else (q, p); L_ = math.dist(p2[:2], q2[:2]); B.wand(p2[:2], q2[:2], 0, z, 'glb2', [fen(L_ / 2, .1, L_ - .16, min(z - .2, 3.6), 'r', max(1, round(L_ / 1.5)), 1, R, 'hi' if i % 3 else '', .06)]); B.f([(*p[:2], z), (*q[:2], z), (*q[:2], q[2] - .1), (*p[:2], p[2] - .1)], 'glb2')
    falte([(-34., -30., .6), (-46., -14., .6), (-16., -8., 8.8), (-10., -22., 9.8)], 9); falte([(12., -39., 1.), (40., -34., 5.), (32., -8., 9.), (18., -16., 9.6)], 12); falte([(40., -34., 5.), (59., -38., 1.), (57., -18., 7.6), (32., -8., 9.)], 9); falte([(-14., -39.6, 10.), (-6., -39.6, 10.), (2., -30., 10.4), (-4., -26., 10.4)], 5, 'glf', False)
    falte([(50., -52., .3), (71., -46., .3), (67., -24., 7.2), (52., -40., 7.2)], 9)
    # Glasröhre als Brücke
    a, b, z = np.array((-50.4, -4.4)), np.array((-17.4, -11.)), 9.2; L = math.dist(a, b); B.stab((*a, z + 1.4), (*b, z + 1.4), 1.45, 'glf', 14); u = (b - a) / L; m = np.array([-u[1], u[0]]); [B.leiste([(*(a + u * L * k / 12 + m * 1.52 * math.cos(t)), z + 1.4 + 1.52 * math.sin(t)) for t in np.linspace(0, 2 * pi, 13)], .1, .08, R, (*u, 0)) for k in range(13)]; [B.stab((*(a + u * L * t), 0), (*(a + u * L * t), z), .22, 'be', 10) for t in (.3, .7)]
    rand_(); [block_(P_, a, b, *k, **kw) for P_, a, b, k, kw in BL]
    B.kasten(-28.6, -54.95, 4.4, 1.3, .3, 15.4, 'glk')       # senkrechtes Lichtband an der Friedrichswallfassade (Lichtkunst, nur als Farbstreifen)
