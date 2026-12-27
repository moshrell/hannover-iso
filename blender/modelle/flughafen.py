# Flughafen Hannover-Langenhagen: drei sechseckige Terminals (1973), Parkhaus, Tower; Maße LGLN, Gliederung nach Luftbild und Fotos (Wikimedia Commons)
from modell import *
BLICK = 5.4
RAHMEN = (-109., -26., 14., 105.)       # Start: Turm, Mittelbau und Terminal B; das ganze Gelände wäre auf dem Handy nur ein Strich
MASTEN = ((-200., 60.), (-104., 116.), (44., 112.), (120., 150.), (262., 140.), (-150., 88.), (-28., 142.), (212., 174.), (-292., 40.))
def bau(B):
    R = 'zugs'; ccw = lambda P: P if not sg.LinearRing(P).is_ccw else P[::-1]
    def koerper(P, z0, z1, mat, teile=None, dach='rf', att=.8, loch=None):
        P = ccw(P); B.zug(P, z0, z1 + att, mat, teile); G = sg.Polygon(P)
        for h in loch or []: G = G.difference(sg.Polygon(h))
        for V, T, _ in felder(G): [B.f([(*V[i], z1) for i in t], dach) for t in T]
        return P
    def lochwand(P, z1, mat, teile, Z, raster, w, rahmen, bank, nachbarn, att=.8, nur=None):          # Lochfassade: Rahmen, zwei Scheiben und Sohlbank je Fenster (schlank gebaut)
        P = koerper(P, 0, z1, mat, teile, 'rf', att); G0 = sg.Polygon(P); frei = [sg.Polygon(q).buffer(.3) for q in nachbarn if not sg.Polygon(q).buffer(0).equals(G0)]
        for a, b in zip(P, P[1:] + P[:1]):
            a, b = np.array(a), np.array(b); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]]); k = max(1, int(L / raster)); m = -m if G0.contains(sg.Point((a + b) / 2 + m * .1)) else m
            for c in range(k) if not nur or nur((a + b) / 2) else ():
                x = L * (c + .5) / k; v = any(g.contains(sg.Point(a + u * x + m * .4)) for g in frei)
                for z in Z:
                    if v and z < 14.7: continue
                    F = lambda x0, x1, z0, z1_, o, mt: B.net.face([B.T((*(a + u * (x + e) + m * o), h)) for e, h in ((x0, z0), (x1, z0), (x1, z1_), (x0, z1_))], mt, [(0, 0), (1, 0), (1, 1), (0, 1)], _an(x + z) if mt == 'wn' else 0.)
                    F(-w / 2, w / 2, z, z + 1.9, .05, rahmen); e = w / 4 - .02; [F(q * e - e + .06, q * e + e - .06, z + .08, z + 1.82, .09, 'wn') for q in (-1, 1)]; K_ = lambda e, o, h: B.T((*(a + u * (x + e) + m * o), h)); q = w / 2 + .1; B.net.face([K_(-q, 0, z), K_(-q, .2, z), K_(q, .2, z), K_(q, 0, z)], bank); B.net.face([K_(-q, 0, z - .12), K_(q, 0, z - .12), K_(q, .2, z), K_(-q, .2, z)], bank)
    DB, ZI, GG = 'hex:332c28', 'hex:69564a', 'hex:3a423f'      # dunkelbraunes Blech, brauner Klinker im Erdgeschoss, graugrüne Tafeln des Verbinders
    def rippen(L, z0, z1, ab=1.1): return [t for u in np.arange(ab / 2, L, ab) for t in auf(u, z0, .3, z1 - z0, 'blei')]       # Trapezblech der Dachaufbauten
    def term(z, hell=.75, teil='oben'):        # Fassade nach Fotos: Erdgeschoss aus Klinkerpfeilern und hellen Öffnungen, darüber dunkles Blech mit zwei Glasreihen, oben graues Metallband
        def f(i, L):
            if L < 2: return []
            n = max(1, round(L / 3.)); w = L / n; m = max(1, round(L / 6.)); e = L / m; t = []
            if teil != 'oben': return [q for k in range(m) for q in (fen(e * (k + .5), .3, e * .55, 2.75, 'r', 3, 1, 'dark', ('hi', '', 'dim', 'off')[(k * 5 + i * 3) % 4]) if e > 2.5 else [])]
            for a, h in ((5.1, 3.1), (9.5, 2.6)):
                if a + h < z - 1.: t += [q for k in range(n) for q in fen(w * (k + .5), a, w - .3, h, 'r', 2, 1, 'dark', 'hi' if (k * 7 + i * 3 + int(a)) % 10 < hell * 6 else '' if (k * 7 + i * 3 + int(a)) % 10 < hell * 10 else 'off')]
            return t
        return f
    def haut(P, z, zo, za, mat, oben, hell=.75, unten=None):        # drei Zonen übereinander statt aufgesetzter Streifen: nichts liegt nah aufeinander
        P = ccw(P); B.zug(P, 0, 3.95, ZI, unten or term(z, hell, 'unten')); B.zug(P, 3.95, zo, mat, oben); B.zug(P, zo, za, 'zugs')
        for V, T, _ in felder(sg.Polygon(P)): [B.f([(*V[i], z) for i in t], 'mil' if z < 10 and mat == DB else 'rf') for t in T]
        return P
    def lamellen(P, z0, z1, ab=1.5, tief=.42, mat=DB, nur=None, e=.06):        # senkrechte Blechlamellen vor dem Glas
        mat = 'iron' if mat == DB and not B.karte else mat
        P = ccw(P); G0 = sg.Polygon(P)
        for a, b in zip(P, P[1:] + P[:1]):
            a, b = np.array(a), np.array(b); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]]); m = -m if G0.contains(sg.Point((a + b) / 2 + m * .1)) else m
            if L < 6 or nur and not nur((a + b) / 2): continue
            k = round(L / ab); Q = lambda x, o, h: B.T((*(a + u * x + m * o), h))
            for c in range(1, k):
                x = L * c / k; F = lambda *q: B.net.face([Q(*t) for t in q], mat)
                for y0, y1 in ((z0, (z0 + z1) / 2), ((z0 + z1) / 2, z1)): F((x - e, tief, y0), (x + e, tief, y0), (x + e, tief, y1), (x - e, tief, y1)); [F((x + q, 0, y0), (x + q, tief, y0), (x + q, tief, y1), (x + q, 0, y1)) for q in (-e, e)]
                for h in (z0, z1): F((x - e, 0, h), (x + e, 0, h), (x + e, tief, h), (x - e, tief, h))
    zt = 14.6; TB = [(-94., 9.), (1., 9.), (9.5, 28.), (-38., 108.5), (-62., 108.5), (-103., 28.)]; TA = [(-234., -100.), (-207., -98.), (-160., -24.), (-168., -3.), (-259., 3.), (-273., -17.)]; TC = [(134., 3.), (262., 3.), (276., 20.), (212., 118.5), (176., 118.5), (121., 17.)]
    for P in (TA, TB, TC):
        q = haut(P, zt, zt - 1.3, zt + .8, DB, term(zt)); lamellen(P, 4.3, zt - 1.32); c = np.mean(q, 0); I = [tuple(c + (np.array(p) - c) * .93) for p in q]; B.leiste([(*p, zt + .1) for p in I], .3, .25, 'zugs', None, True); B.leiste([(*p, zt + .72) for p in q], .7, .3, 'zugs', None, True)
    for P, h in (([(-86., 15.), (-12., 15.), (-6., 33.), (-92., 33.)], 18.8), ([(-226., -86.), (-207., -88.), (-171., -30.), (-177., -17.)], 18.8), ([(138., 25.), (258., 25.), (251., 47.), (143., 47.)], 20.6)):
        koerper(P, zt, h, 'zugs', lambda i, L: rippen(L, zt + .1, h + .35), 'rf', .4)
    B.zug(ccw([(140., 12.), (256., 12.), (256., 17.), (140., 17.)]), zt, 16.4, 'glh'); B.f([(140., 17., 16.4), (256., 17., 16.4), (256., 12., 16.4), (140., 12., 16.4)], 'glh')
    for x, y in ((-50., 62.), (188., 66.), (-222., -36.)): [B.kasten(x - 6., y - 5 + 3.2 * k, zt, 13., 2., 1.7, 'zugs') for k in range(4)]; B.kasten(x - 8., y + 12., zt, 6., 5., 2.4, 'zugd')
    for x, y in ((-80., 42.), (-20., 44.), (-66., 80.), (150., 56.), (226., 58.), (206., 92.), (-246., -60.), (-236., -14.), (-196., -28.)): B.kasten(x, y, zt, 3., 2.4, 1.3, 'zugs'); B.dreh(x + 5, y, [(zt, .5), (zt + 1.4, .5), (zt + 1.6, .1)], 'zugd', 10)
    # Verbindungsbauten
    zl = 9.6; haut([(-160., -24.), (-122., -62.), (-96., -53.), (-94., 9.)], zl, zl - .7, zl + .5, DB, term(zl)); [B.leiste([(-158. + 62 * k / 14, -26. + 34 * k / 14, zl + .1), (-122. + 27 * k / 14, -61. + 9 * k / 14 + (0 if k < 14 else 0), zl + 1.6)], .3, .3, R) for k in range(15)]
    # Mittelbau: braune Glasfassade in zwei Blöcken mit Rücksprung, Glasgeländer der Aussichtsterrasse, graues Technikgeschoss mit Schriftzug zum Vorfeld
    MB = [(-160., -27.), (-92., 5.), (-101., 27.), (-168., -7.)]
    def hell_(q, g): z = (math.sin(q) * 4375.5) % 1; return 'hi' if z < g * .5 else '' if z < g else 'off'
    def mitte_(i, L):
        if L < 40: return [auf(L / 2, 15.6, L, 6.4, DB)]
        n = round(L / 2.75); w = L / n; t = [auf(L / 2, .05, L, 3.7, 'dark'), auf(L / 2, 14.3, L, 1.1, 'dark')]
        t += [q for k in range(round(L / 9)) for q in fen(L / round(L / 9) * (k + .5), .3, 4.2, 2.9, 'r', 3, 1, 'dark', 'hi' if k % 3 else '')]
        for a, h, g in ((5.0, 2.7, .3), (9.6, 3., .55), (17.3, 3., .5)): t += [q for k in range(n) for q in fen(w * (k + .5), a, w - .22, h, 'r', 2, 1, 'dark', hell_(k // 2 * 12.9 + a * 7.3 + i, g))]
        return t
    koerper(MB, 0, 22.1, DB, mitte_, 'rf', .1); [lamellen(MB, a, b, 2.75, .22, DB, lambda p: True) for a, b in ((3.9, 14.2), (15.6, 21.9))]
    c = np.mean(MB, 0); I = [tuple(c + (np.array(p) - c) * .99) for p in ccw(MB)]
    for a, b in zip(I, I[1:] + I[:1]):
        L = math.dist(a, b); k = round(L / 2.75); a, b = np.array(a), np.array(b); B.f([(*a, 22.2), (*b, 22.2), (*b, 23.9), (*a, 23.9)], 'glf'); B.leiste([(*a, 23.95), (*b, 23.95)], .12, .1, 'zugd'); [B.stab((*(a + (b - a) * j / k), 22.2), (*(a + (b - a) * j / k), 23.9), .05, 'zugd', 4) for j in range(k)]
    TG = [(-152., -17.), (-104., 6.), (-107., 15.), (-155., -9.)]; koerper(TG, 22.1, 26.4, 'zugs', lambda i, L: rippen(L, 22.2, 26.65), 'rf', .3)
    nv = np.array([-.447, .894]); uv = np.array([.894, .447]); B.schrift((*(np.array([-155., -9.]) + uv * 9.5), 24.45), nv, 1.6, 'Hannover', 'ltr', 1., 'sans', .45)
    o_ = np.array([-155., -9.]) + uv * 17; q_ = [tuple(o_ + uv * a + nv * b) for a, b in ((0, 0), (30, 0), (30, 2.6), (0, 2.6))]; B.prisma(q_, 25.1, 25.35, 'pln', None, 'pln')
    for i in range(22): x_, y_ = np.array([-150., -13.]) + uv * (i * 2.3) + nv * (-3. + (i * 7 % 5)); B.stab((x_, y_, 26.4), (x_, y_, 28.4 + (i * 5 % 7) * .55), .05, 'zugs', 4); i % 4 == 0 and B.kasten(x_ - .15, y_ - .15, 28., .3, .3, 1.5, 'pln')
    # Verbinder B–C: graugrüne Tafeln mit Fensterband; zur Stadt die gläserne Bahnhofshalle
    VB = ccw([(1., 17.), (84., 17.), (110., -18.), (134., -2.), (124., 34.), (105., 39.), (6., 37.)]); VT = term(zl, .7); VU = term(zl, .7, 'unten')
    halle = lambda i, L: L > 10 and (VB[i][1] + VB[(i + 1) % len(VB)][1]) / 2 < 5
    def verb(i, L):
        n = round(L / 2.); w = L / max(1, n)
        if halle(i, L): return [q for k in range(n) for q in fen(w * (k + .5), 4.75, w - .14, 3.95, 'r', 1, 2, R, 'hi' if k * 3 % 5 < 3 else '')]
        return VT(i, L)
    def verbu(i, L):
        n = round(L / 2.); w = L / max(1, n)
        return [q for k in range(n) for q in fen(w * (k + .5), .2, w - .14, 3.6, 'r', 1, 2, R, 'hi' if k * 3 % 5 < 3 else '')] if halle(i, L) else VU(i, L)
    haut(VB, zl, zl - .6, zl + .5, GG, verb, .7, verbu); lamellen(VB, 4.2, 8.3, 3., .16, GG, lambda p: p[1] > 20)
    koerper([(52., 24.), (92., 24.), (92., 38.), (52., 38.)], zl, 14.6, 'zugs', lambda i, L: rippen(L, zl + .55, 14.95), 'rf', .4)
    # ---- Vorfahrten (obere Ebene) mit Schrift ----
    def oval(x, y, a, b, w): c, s = math.cos(w), math.sin(w); return [(x + u * c - v * s, y + u * s + v * c) for u, v in ([(a + b * math.cos(t), b * math.sin(t)) for t in np.linspace(-pi / 2, pi / 2, 7)] + [(-a + b * math.cos(t), b * math.sin(t)) for t in np.linspace(pi / 2, 3 * pi / 2, 7)])]
    zv = 5.2
    VO = (([(-90., -56.), (0., -56.), (0., 9.), (-94., 9.)], oval(-46., -32., 20., 4.6, 0)), ([(-207., -98.), (-165., -128.), (-104., -63.), (-122., -62.), (-160., -24.)], oval(-158., -90., 18., 4.4, .95)), ([(133., -37.), (268., -37.), (262., 3.), (134., 3.)], None), ([(0., -46.), (133., -46.), (133., -34.), (0., -34.)], None))
    VF = [q[0] for q in VO]
    for P, O in VO:
        P = ccw(P); G = sg.Polygon(P); haus = so.unary_union([sg.Polygon(q).buffer(.6) for q in (TA, TB, TC, MB, VB)]); auto_ = [sg.Polygon(q).buffer(0).buffer(.3) for q in VF if ccw(q) != P]
        for a, b in zip(P, P[1:] + P[:1]): m_ = sg.Point((np.array(a) + b) / 2); B.wand(a, b, 4., zv - .02 if haus.contains(m_) or any(g.contains(m_) for g in auto_) else zv + 1., 'be')      # kein Bordstein vor den Fenstern und zwischen den Rampen
        if O: G = G.difference(sg.Polygon(O)); O2 = O if sg.LinearRing(O).is_ccw else O[::-1]; B.zug(O2, 4., zv + 1., 'be'); [B.stab((*O[k], 0), (*O[k], zv), .35, 'be', 8) for k in range(0, 14, 2)]
        for V, T, _ in felder(G): [B.f([(*V[i], zv) for i in t], 'rf') for t in T]; 
        B.f([(*p, 4.) for p in P][::-1], 'be' if B.karte else 'stamm'); L = sg.LinearRing(P); [B.stab((q.x, q.y, 0), (q.x, q.y, 4.), .4, 'be', 8) for q in (L.interpolate(k * 9.) for k in range(int(L.length / 9.)))]; [(B.stab((q.x, q.y, zv), (q.x, q.y, zv + 8.), .09, R, 5), B.kasten(q.x - .5, q.y - .2, zv + 8., 1., .4, .2, 'lampe')) for q in (L.interpolate(k * 24. + 6) for k in range(int(L.length / 24.)))]
    for i, (x, y) in enumerate(((-78, -46), (-70, -46), (-58, -45), (-30, -46), (-18, -45), (-64, -4), (-52, -4), (-34, -4), (150, -28), (166, -28), (182, -27), (210, -28), (232, -27), (30, -43), (62, -37), (94, -43))): auto(B, x, y, zv, 0, i)
    # Schriftzüge
    B.schrift((-47., 9., 13.72), (0, -1), 1.25, 'TERMINAL B', 'ltr', 1., 'sans', .3); B.schrift((198., 3., 13.72), (0, -1), 1.25, 'TERMINAL C', 'ltr', 1., 'sans', .3); n = np.array([.844, -.536]); B.schrift((-183.5, -61., 13.72), n, 1.25, 'TERMINAL A', 'ltr', 1., 'sans', .3); B.schrift((67., 38., 11.5), (0, 1), 2., 'Hannover', 'ltr', 1., 'sans', .45)
    # ---- Parkhaus mit Solarfeldern und Spindeln ----
    PH = [(-148., -156.), (-93., -163.), (-62., -122.), (-16., -121.), (5., -76.), (0., -57.), (-88., -57.), (-107., -66.), (-160., -128.)]; zp = 17.
    koerper(PH, 0, zp, 'be', lambda i, L: [t for z in (.6, 3.9, 7.2, 10.5, 13.8) for t in auf(L / 2, z + .9, L, 1.9, 'dark')] + [ges(z) for z in (3.6, 6.9, 10.2, 13.5)], 'rf', 1.); lamellen(PH, 0, 17.6, 8., .24, 'be', lambda p: True, .25)
    def pv(ax, ay, w, l, b): c, s = math.cos(w), math.sin(w); P = [(ax + u * c - v * s, ay + u * s + v * c) for u, v in ((0, b), (l, b), (l, 0), (0, 0))]; z = (19.6, 19.6, 22.4, 22.4); q = [(*p, h) for p, h in zip(P, z)]; B.f(q, 'pv'); B.f([(x, y, h - .2) for x, y, h in q][::-1], 'zugs'); [B.f([a, b_, (*b_[:2], b_[2] - .2), (*a[:2], a[2] - .2)], 'zugs') for a, b_ in zip(q, q[1:] + q[:1])]; n = int(l / 4); [B.leiste([tuple(np.array(q[0]) + (np.array(q[1]) - q[0]) * k / n + [0, 0, .03]), tuple(np.array(q[3]) + (np.array(q[2]) - q[3]) * k / n + [0, 0, .03])], .12, .05, 'zugs') for k in range(n + 1)]; [B.stab((*(np.array(P[e]) + (np.array(P[1 - e if e < 2 else 5 - e]) - P[e]) * t), zp), (*(np.array(P[e]) + (np.array(P[1 - e if e < 2 else 5 - e]) - P[e]) * t), 19.6 if e < 2 else 22.4), .15, R, 6) for e in (0, 3) for t in np.linspace(.04, .96, 7)]
    for y in (-114., -98., -82.): pv(-68. + (y + 82) * .1, y, 0, 52., 10.)
    for k in range(3): o = np.array([-126., -148.]) + np.array([-.80, .60]) * 15.5 * (k - .15) + np.array([0, 0]); pv(*(o + [14, 4]), .93, 62., 10.)
    for i in range(26): auto(B, -140. + (i * 23) % 70, -70. - (i * 11) % 60 - (i % 2) * 6, zp, (i % 3) * .5, i) if sg.Polygon(PH).buffer(-5).contains(sg.Point(-140. + (i * 23) % 70, -70. - (i * 11) % 60 - (i % 2) * 6)) else None
    for x, y in ((-152., -147.), (3., -64.)):
        B.dreh(x, y, [(0, 11.6), (22.6, 11.6)], 'be', 40); B.dreh(x, y, [(22.6, 12.2), (23.4, 12.2), (23.5, 11.8), (23.2, 0.02)], 'pln', 40); [B.dreh(x, y, [(z, 11.65), (z + 1.5, 11.65)], 'dark', 40) for z in np.arange(2.2, 21., 3.3)]; [B.stab((x + 11.7 * math.cos(a), y + 11.7 * math.sin(a), 0), (x + 11.7 * math.cos(a), y + 11.7 * math.sin(a), 22.6), .3, 'be', 6) for a in np.linspace(0, 2 * pi, 17)[:-1]]; B.schrift((x, y + 11.9, 16.), (0, 1), 3.4, 'P', 'lbl', 1., 'sans', .3)
    # ---- Hotel mit gläserner Passage ----
    zz = 22.; bog = lambda r, t: (76. + r * math.sin(t), 20. - r * math.cos(t)); T = np.linspace(-.46, .46, 13); H1 = [bog(180., t) for t in T] + [bog(163., t) for t in T[::-1]]
    hf = lambda i, L: [ges(z) for z in (4.2, 21.6)]
    HQ = [H1, [(27., -98.), (125., -98.), (119., -80.), (37., -80.)], [(62., -146.), (90., -146.), (90., -98.), (62., -98.)]]
    [lochwand(q, zz, 'pls', hf, np.arange(1.2, 20.5, 3.4), 3., 1.7, 'ws', 'st', HQ) for q in HQ[1:]]; lochwand(H1, zz, 'pls', hf, np.arange(1.2, 20.5, 3.4), 3., 1.7, 'ws', 'st', HQ, .8, lambda p: math.dist(p, (76., 20.)) < 168)
    def raster(a, b, z0, z1, nx, nz, saat, d0=.07):        # Spiegelglas: blaues Raster, davor die Scheiben
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; m = np.array([u[1], -u[0]]); m = m if m @ ((a + b) / 2 - [76., -140.]) > 0 else -m; F = lambda x0, x1, h0, h1, o, mt, l=0.: B.net.face([B.T((*(a + u * x + m * o), h)) for x, h in ((x0, h0), (x1, h0), (x1, h1), (x0, h1))], mt, [(0, 0), (1, 0), (1, 1), (0, 1)], l); F(0, L, z0, z1, d0, 'btb'); w, h = L / nx, (z1 - z0) / nz
        for i in range(nx):
            for j in range(nz): q = (math.sin((i + saat * 17) * 12.99 + (j // 2) * 78.2) * 43758.5) % 1; F(i * w + .09, i * w + w - .09, z0 + j * h + .08, z0 + j * h + h - .08, d0 + .07, 'wn', 0. if q < .74 else .5 if q < .84 else 1.)
    for i in range(12):
        if i not in (5, 6): raster(H1[i], H1[i + 1], 1., 21.6, 7, 12, i)
        else: raster(*((H1[5], (68.9, H1[6][1] + .15)) if i == 5 else ((83.1, H1[6][1] + .15), H1[7])), 1., 21.6, 4, 12, i)
    RO = [(76. + 8.4 * math.cos(t), -157. + 8.4 * math.sin(t)) for t in np.linspace(0, 2 * pi, 25)[:-1]]; B.prisma(RO, 0, 25., 'bru', 'rf')
    for i in range(24):
        a, b = RO[i], RO[(i + 1) % 24]
        if (a[1] + b[1]) / 2 < -154: a_, b_ = np.array(a), np.array(b); raster(a, b, .4, 24.4, 1, 13, i + 30, .05)
    B.pyramide(RO, 25., (76., -157., 28.2), 'glf', .5); B.kasten(74., -160., 24.6, 4., 6., .3, 'rf')
    koerper([(26., -128.), (62., -132.), (62., -98.), (34., -98.)], 0, 9., 'pls', None, 'gras'); koerper([(90., -132.), (128., -128.), (120., -98.), (90., -98.)], 0, 9., 'pls', None, 'gras')
    y0, y1 = -160., -74.; n = 22; Q = [(76. + 6.6 * math.cos(t), zz + 1. + 5. * math.sin(t)) for t in np.linspace(pi, 0, 10)]
    for k in range(n): a, b = y0 + (y1 - y0) * k / n, y0 + (y1 - y0) * (k + 1) / n; [B.f([(p[0], b, p[1]), (q[0], b, q[1]), (q[0], a, q[1]), (p[0], a, p[1])], 'glh', .4) for p, q in zip(Q, Q[1:])]; B.leiste([(p[0], a, p[1] + .05) for p in Q], .25, .2, R, (0, 0, 1))
    B.kasten(69.4, y0, 0, 13.2, y1 - y0, zz + 1., 'glb2', 'rf'); [B.f([(x, y, zz + 1.) for x, y in ()] or [(p[0], y, p[1]) for p in Q][::s], 'glh') for y, s in ((y0, 1), (y1, -1))]; B.kasten(74., -74., zv, 4., 38., 2.8, 'glh'); [B.stab((76., y, 0), (76., y, zv), .3, 'be', 8) for y in (-66., -54.)]
    # ---- Tower ----
    x, y = -197., -148.; M, W = 'mag', 'ws'; B.dreh(x, y, [(0, 3.1), (28., 3.1)], M, 12); B.dreh(x, y, [(27., 3.1), (28., 6.), (30., 10.6), (32., 11.4)], M, 14); B.dreh(x, y, [(32., 10.5), (34.2, 10.5)], 'dark', 14); [B.leiste([(x + 11.5 * math.cos(a), y + 11.5 * math.sin(a), 32.2), (x + 11.6 * math.cos(a), y + 11.6 * math.sin(a), 34.1)], .3, .15, R, (math.cos(a), math.sin(a), 0)) for a in np.linspace(0, 2 * pi, 43)[:-1]]
    O = B.ecke(x, y, 11.25, 14)[::-1]; [B.wand(O[i], O[(i + 1) % 14], 32.1, 34.1, 'dark', fen(math.dist(O[i], O[(i + 1) % 14]) / 2, 32.3, math.dist(O[i], O[(i + 1) % 14]) - .4, 1.7, 'r', 3, 1, R, 'hi')) for i in range(14)]
    B.dreh(x, y, [(34.2, 11.5), (34.4, 11.7), (38.4, 10.2), (38.6, 9.6)], M, 14); B.dreh(x, y, [(38.5, 9.8), (38.55, 5.)], 'rf', 14); B.leiste([(x + 9.4 * math.cos(a), y + 9.4 * math.sin(a), 39.8) for a in np.linspace(0, 2 * pi, 29)], .08, .08, 'ws'); [B.stab((x + 9.4 * math.cos(a), y + 9.4 * math.sin(a), 38.6), (x + 9.4 * math.cos(a), y + 9.4 * math.sin(a), 39.8), .05, 'ws', 5) for a in np.linspace(0, 2 * pi, 29)[:-1]]; [B.stab((x + 11. * math.cos(a), y + 11. * math.sin(a), 38.), (x + 13. * math.cos(a), y + 13. * math.sin(a), 40.), .06, 'ws', 5) for a in np.linspace(0, 2 * pi, 15)[:-1]]
    B.dreh(x, y, [(38.5, 6.2), (41., 6.2)], 'zugs', 10)
    O0, O1 = B.ecke(x, y, 5.9, 10), B.ecke(x, y, 7., 10)
    for i in range(10): j = (i + 1) % 10; q = [(*O0[i], 41.), (*O0[j], 41.), (*O1[j], 44.6), (*O1[i], 44.6)]; B.f(q, 'glk', .5); B.f(q[::-1], 'glk', .5); B.leiste([q[0], q[3]], .3, .25, 'zugd', (O0[i][0] - x, O0[i][1] - y, 0))
    B.dreh(x, y, [(44.6, 7.4), (45.5, 7.4), (45.7, 6.4), (45.9, 2.)], 'zugd', 10); B.dreh(x, y, [(45.8, 1.6), (47., 1.4)], 'zugs', 12); B.dreh(x, y, [(49.9 + 3.3 * math.sin(t), 3.3 * math.cos(t)) for t in np.linspace(-1.15, pi / 2 * .98, 7)], 'pln', 11); [B.stab((x + 6.4 * math.cos(a), y + 6.4 * math.sin(a), 45.5), (x + 6.4 * math.cos(a), y + 6.4 * math.sin(a), 53.), .06, 'ws', 5) for a in (.6, 2.8, 5.)]; B.kasten(x - .25, y - .25, 53.2, .5, .5, .5, 'nav-r')
    rundschrift(B, x, y, 'Fly your way', 1.9, 35.3, lambda z: 11.7 - (z - 34.4) * .375, 14); koerper([(x - 9, y + 4), (x + 11, y + 4), (x + 11, y + 14), (x - 9, y + 14)], 0, 4.4, 'be', None)
    # ---- Fluggastbrücken und Flugzeuge ----
    br = [((-104., 40.), (-124., 58.)), ((-78., 74.), (-98., 100.)), ((-54., 108.), (-68., 132.)), ((-42., 108.), (-36., 132.)), ((-14., 72.), (0., 100.)), ((4., 40.), (22., 64.)), ((136., 44.), (112., 62.)), ((152., 74.), (142., 96.)), ((176., 112.), (160., 138.)), ((190., 118.), (192., 144.)), ((206., 118.), (232., 146.)), ((228., 92.), (248., 118.)), ((248., 62.), (276., 84.)), ((268., 38.), (296., 44.)), ((-234., -90.), (-262., -104.)), ((-248., -62.), (-284., -54.)), ((-268., -18.), (-296., -16.)), ((-252., 2.), (-276., 20.)), ((-222., 2.), (-232., 26.)), ((-184., -2.), (-186., 20.))]
    for nr, (a, b) in enumerate(br):
        a, b = np.array(a), np.array(b); L = math.dist(a, b); u = (b - a) / L; n = np.array([-u[1], u[0]]); q = lambda s, v: tuple(a + u * s + n * v); gate = (*range(7, 21), *range(1, 7))[nr]
        B.prisma([q(1.1, -.75), q(1.1, .75), q(1.35, .75), q(1.35, -.75)], 10.9, 12.3, 'lge'); B.stab((*q(-1.5, 0), 11.6), (*q(1.15, 0), 11.6), .07, 'zugd', 5); B.schrift((*q(1.35, 0), 11.2), u, .8, str(gate), 'dark', 0., 'sans', .06)
        t_ = L * .55; K = lambda s0, s1, w, z0, z1, m: B.prisma([q(s0, -w), q(s1, -w), q(s1, w), q(s0, w)], z0, z1, m, 'zugs', 'zugs')
        for s0, s1, w, z, f0, f1 in ((-2., t_, 1.7, 0., .4, t_ - .2), (L * .45, L - .5, 1.42, -.22, t_ + .3, L - 2.5)):       # Teleskoptunnel: zwei geschlossene Kästen ineinander, verglaste Felder nur im sichtbaren Teil
            K(s0, s1, w, 4.6 + z, 7.4 + z, 'zugs'); n_ = max(1, round((f1 - f0) / 2.3)); e = (f1 - f0) / n_
            for v in (1, -1):
                for k in range(n_):
                    P = lambda x, o, zz: (*q(f0 + e * (k + x), v * (w + o)), zz + z); B.net.face([B.T(P(x, .04, zz)) for x, zz in ((.05, 5.25), (.95, 5.25), (.95, 6.95), (.05, 6.95))], 'wn', [(0, 0), (1, 0), (1, 1), (0, 1)], 1.); B.leiste([P(.05, .05, 5.25), P(.95, .05, 5.25), P(.95, .05, 6.95), P(.05, .05, 6.95)], .1, .06, R, (*(n * v), 0), True); B.leiste([P(.05, .06, 5.3), P(.95, .06, 6.9)], .06, .05, R, (*(n * v), 0))
                B.leiste([(*q(f0 - .3, v * (w + .02)), zz + z) for zz in (4.7, 7.3)], .22, .1, R, (*(n * v), 0))
        # Kopf: drehbare Kabine mit Fensterband und Faltbalg, Fahrwerk, Treppe
        o_ = q(L, 0); B.dreh(*o_, [(4.05, .02), (4.1, 2.2), (4.2, 2.3), (5.3, 2.3)], 'zugs', 16); B.dreh(*o_, [(5.3, 2.26), (6.6, 2.26)], 'dark', 16); B.dreh(*o_, [(6.6, 2.3), (7.3, 2.3), (7.5, 1.9), (7.6, .02)], 'zugs', 16); [B.leiste([(*q(L + 2.31 * math.cos(w), 2.31 * math.sin(w)), 5.25), (*q(L + 2.31 * math.cos(w), 2.31 * math.sin(w)), 6.65)], .12, .06, R, (*(u * math.cos(w) + n * math.sin(w)), 0)) for w in np.linspace(-2, 2, 9)]
        for k in range(4): K(L + 2. + k * .22, L + 2.26 + k * .22, 1.5 + (k % 2) * .1, 4.35, 7.1 + (k % 2) * .1, 'dark')
        [B.stab((*q(L * .8, v), .55), (*q(L * .8, v), 4.5), .26, R, 10) for v in (-1.2, 1.2)]; K(L * .8 - .35, L * .8 + .35, 1.5, .75, 1.25, 'zugd'); [rad(B, lambda a, b, c, v=v: (*q(L * .8 + a, v + b), c), 0, 0, .55, .55, .4) for v in (-1.75, 1.75)]
        for k in range(12): B.prisma([q(L * .62 - .3 * k, -w) for w in (2.7, 1.9)] + [q(L * .62 - .3 * k + .32, -w) for w in (1.9, 2.7)], .36 * k, .36 * k + .07, 'zugd') if L * .62 - 3.6 > 1 else None
        if L * .62 - 3.6 > 1: [(B.stab((*q(L * .62 + .2, -w), .02), (*q(L * .62 - 3.45, -w), 4.4), .06, R, 5), B.stab((*q(L * .62 + .2, -w), 1.), (*q(L * .62 - 3.45, -w), 5.4), .035, 'gelb', 5)) for w in (1.9, 2.7)]; B.prisma([q(L * .62 - 3.3, -2.75), q(L * .62 - 4.7, -2.75), q(L * .62 - 4.7, -1.5), q(L * .62 - 3.3, -1.5)], 4.35, 4.5, 'zugd'); B.stab((*q(L * .62 - 4.5, -2.6), 0), (*q(L * .62 - 4.5, -2.6), 4.4), .08, R, 6)
        B.stab((*q(L * .1 + .6, 0), 0), (*q(L * .1 + .6, 0), 4.7), .5, 'be', 12); K(L * .1 + .1, L * .1 + 1.1, 1.5, 4.25, 4.65, 'be')
    FZ = ((-246.0, 34.8, (0.968, -0.252), 'fin-r'), (-140.4, 59.8, (0.98, 0.2), 'fin-a'), (101.0, 83.0, (0.72, -0.69), 'fin-c'), (136.0, 111.0, (0.8, -0.6), 'mag'), (183.7, 158.3, (0.742, -0.671), 'fin-b'), (234.2, 162.4, (0.176, -0.984), 'fin-d'), (279.7, 100.0, (0.09, -0.996), 'fin-r'))
    for x, y, d, f in FZ: flieger(B, x, y, d, f)
    # Vorfeldwagen, Lichtmasten
    for i, (x, y) in enumerate(((-150., 26.), (-140., 30.), (-130., 35.), (-16., 118.), (-8., 118.), (62., 52.), (70., 52.), (78., 53.), (86., 53.), (118., 86.), (210., 142.), (258., 104.))): wagen(B, x, y, ('ws', 'gelb', 'zugs')[i % 3])
    for x, y in MASTEN: B.stab((x, y, 0), (x, y, 26.), .25, R, 8); B.kasten(x - 2.4, y - .3, 26., 4.8, .6, .5, 'zugd'); [B.kasten(x - 2.2 + k * 1.2, y - .5, 25.6, .8, .5, .4, 'scheinw') for k in range(4)]
    if not B.karte:       # Beton unter den fernen Masten: ab 125 m rechnet stadtbild.py den Boden nur alle 12 m, die Lichtkreise bekämen Ecken; diese Stücke (auch vor den Fassaden) kommen in die Lichtkarte; bodenglatt.py legt sie zum Boden, damit sie am Rand mit ihm verschwinden
        G = so.unary_union([sg.Point(p).buffer(52., quad_segs=6) for p in MASTEN] + [sg.Polygon(q).buffer(34., join_style=2) for q in (TA, TB, TC, MB, VB)]).buffer(14.).buffer(-14.).intersection(sg.box(-300., -20., 300., 182.)).difference(sg.Point(0, 0).buffer(116., quad_segs=16)).difference(so.unary_union([sg.Polygon(ccw(q)).buffer(0) for q in VF])).difference(so.unary_union([sg.Polygon(q).buffer(-.6) for q in (TA, TB, TC, MB, VB)])).difference(so.unary_union([sg.LineString([(x + d[0] * a, y + d[1] * a) for a in (14.8, -14.2)]).buffer(.35, cap_style=2).union(sg.LineString([(x + d[0] * 14.5 - d[1] * a, y + d[1] * 14.5 + d[0] * a) for a in (-1.8, 1.8)]).buffer(.35, cap_style=2)) for x, y, d, _ in FZ])); import bau as bm; alt = bm.FEIN; bm.FEIN = 13.
        for g in G.geoms if hasattr(G, 'geoms') else [G]:
            for V, T, _ in felder(g): [B.net.face([B.T((*V[i], .02)) for i in t], 'rf', [tuple(V[i]) for i in t]) for t in T]
        bm.FEIN = alt
    import schmal; schmal.umfaerben(B, {'zugs': 'stamm', 'be': 'stamm', 'pls': 'baum', DB: 'dark', 'blei': 'stamm'})
def auto(B, x, y, z, w, i):
    c, s = math.cos(w), math.sin(w); P = lambda u, v: (x + u * c - v * s, y + u * s + v * c); m = ('auto1', 'auto2', 'auto3', 'ws', 'blau')[i % 5]; q = lambda a, b, d: [P(-a, d), P(b, d), P(b, -d), P(-a, -d)]
    B.prisma(q(2.1, 2.1, .88), z + .3, z + .85, m); A, C = q(1.5, .9, .82), q(1.1, .4, .7); [B.f([(*A[k], z + .85), (*A[(k + 1) % 4], z + .85), (*C[(k + 1) % 4], z + 1.42), (*C[k], z + 1.42)], 'dark') for k in range(4)]; B.f([(*p, z + 1.42) for p in C], m); [rad(B, lambda a, b, h: (*P(a, b), z + h), u, v, .31, .31, .2, 8) for u in (-1.3, 1.3) for v in (-.8, .8)]
def _an(q): r = (math.sin(q * 91.7) * 4375.5) % 1; return 0. if r < .5 else .5 if r < .62 else 1. if r < .85 else 1.9
def rad(B, P, l, q, z, r, b, n=12):        # Rad mit geschlossenen Flanken und Felge; P(längs, quer, hoch) → Modellpunkt
    W = np.linspace(0, 2 * pi, n + 1)[:-1]; K = lambda w, rr, o: P(l + rr * math.cos(w), q + o, z + rr * math.sin(w))
    for i in range(n): B.net.face([B.T(p) for p in (K(W[i], r, -b / 2), K(W[(i + 1) % n], r, -b / 2), K(W[(i + 1) % n], r, b / 2), K(W[i], r, b / 2))], 'dark')
    for o in (-1, 1): B.net.face([B.T(K(w, r, o * b / 2)) for w in W], 'dark'); B.net.face([B.T(K(w, r * .5, o * (b / 2 + .08))) for w in W], 'zugs')
def wagen(B, x, y, m):        # Vorfeldlaster: Fahrgestell, Kofferaufbau, Fahrerhaus mit Scheiben, runde Räder
    B.kasten(x, y + .2, .45, 5.2, 1.8, .3, 'dark', 'dark', 'dark'); B.kasten(x, y, .75, 3.6, 2.2, 1.75, m, m, m); B.kasten(x + 3.72, y + .1, .6, 1.5, 2., .75, m, m, m)
    A = [(x + 3.76, y + .14), (x + 5.18, y + .14), (x + 5.18, y + 2.06), (x + 3.76, y + 2.06)]; C = [(x + 3.8, y + .24), (x + 4.8, y + .24), (x + 4.8, y + 1.96), (x + 3.8, y + 1.96)]
    for k in range(4): B.f([(*A[k], 1.35), (*A[(k + 1) % 4], 1.35), (*C[(k + 1) % 4], 2.1), (*C[k], 2.1)], 'dark')
    B.f([(*p, 2.1) for p in C], m); [B.f([(x + 5.23, y + v, .85), (x + 5.23, y + v + .3, .85), (x + 5.23, y + v + .3, 1.02), (x + 5.23, y + v, 1.02)], ('lant' if B.karte else 'ltr')) for v in (.25, 1.65)]; [rad(B, lambda a, b, h: (x + a, y + b, h), u, v, .42, .42, .28, 10) for u in (.95, 4.35) for v in (.2, 2.)]
def rundschrift(B, x, y, text, h, z0, rad_, n):      # Schrift liegt auf den schrägen Flächen eines n-eckigen Kegels (Mitte bei +x)
    from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties
    G = sg.Polygon()
    for p in TextPath((0, 0), text, size=100, prop=FontProperties(family='DejaVu Sans', weight='bold')).to_polygons(): G = G.symmetric_difference(sg.Polygon(p).buffer(0))
    k = h / 72.9; G = G.simplify(.4); m = (G.bounds[0] + G.bounds[2]) / 2; r0 = rad_(z0 + h / 2); w = 2 * pi / n; st = w * r0 / k; X0 = [m + st * (i + .5) for i in range(-n, n)]
    def P(u, v): z = z0 + v * k; a = -(u - m) * k / r0; a = -a; c = round(a / w) * w; r = rad_(z) / math.cos(a - c) + .09; return x + r * math.cos(a), y - r * math.sin(a), z
    for a, b in zip(X0, X0[1:]):         # an den Kanten des Kegels teilen
        for g in [G.intersection(sg.box(a + .01, -60, b - .01, 200))]:
            for V, T, _ in tri(g): [B.net.face([B.T(P(*V[i])) for i in t], 'ws') for t in T]
def flieger(B, x, y, d, fin):       # A320: 37,6 m lang, 35,8 m Spannweite; d = Bugrichtung
    d = np.array(d, float); d /= np.linalg.norm(d); r = np.array([-d[1], d[0]]); P = lambda l, q, z: (x + d[0] * l + r[0] * q, y + d[1] * l + r[1] * q, z); W = 'pln'; n = 24; ang = np.linspace(0, 2 * pi, n + 1)
    def loft(S, m, glatt=True):      # Schnitte (längs, Halbbreite, Halbhöhe, quer, hoch) zu einer glatten Haut verbinden
        V = [B.T(P(l, q + a * math.cos(w), z + b * math.sin(w))) for l, a, b, q, z in S for w in ang]; k = n + 1; B.net.grid(V, [[j * k + i, j * k + i + 1, (j + 1) * k + i + 1, (j + 1) * k + i] for j in range(len(S) - 1) for i in range(n)], m, [(w * 2, s_[0]) for s_ in S for w in ang], 0, glatt)
    def kappe(l, a, b, q, z, m): B.net.face([B.T(P(l, q + a * math.cos(w), z + b * math.sin(w))) for w in ang[:-1]], m)
    S = [(18.8, .06, 3.5), (18.68, .34, 3.52), (18.35, .72, 3.58), (17.7, 1.12, 3.68), (16.8, 1.48, 3.78), (15.6, 1.78, 3.86), (14.2, 1.94, 3.9), (12.8, 1.98, 3.9), (6., 1.98, 3.9), (0., 1.98, 3.9), (-6., 1.98, 3.9), (-8.5, 1.95, 3.94), (-11., 1.76, 4.14), (-13.6, 1.4, 4.48), (-16., .94, 4.88), (-18., .48, 5.2), (-18.8, .22, 5.32)]
    voll = lambda L: [(l, a, a, 0, z) for l, a, z in L]; heck = 13 if fin != 'fin-r' else len(S); loft(voll(S[:heck + 1]), W); heck < len(S) and loft(voll(S[heck:]), fin); kappe(-18.8, .22, .22, 0, 5.32, 'dark'); kappe(18.8, .06, .06, 0, 3.5, W)
    rl = lambda l: np.interp(-l, [-t[0] for t in S], [t[1] for t in S]); zl = lambda l: np.interp(-l, [-t[0] for t in S], [t[2] for t in S])
    H = lambda l, s, dz, o=.03: P(l, s * math.sqrt(max(.01, (rl(l) + o) ** 2 - dz ** 2)), zl(l) + dz)          # Punkt auf der Rumpfhaut, dz über der Achse
    Hw = lambda l, s, a, o=.035: P(l, s * (rl(l) + o) * math.cos(a), zl(l) + (rl(l) + o) * math.sin(a))
    fl = lambda p, m: B.net.face([B.T(t) for t in p], m)
    loft([(7.6, .3, .1, 0, 2.3), (6.4, 1.5, .8, 0, 2.7), (4.5, 1.95, 1.1, 0, 2.75), (-1.5, 1.95, 1.1, 0, 2.75), (-3.6, 1.4, .8, 0, 2.75), (-5., .3, .1, 0, 2.4)], W)
    def fluegel(SC, m):          # geschlossener Körper aus Profilen (Nase l, q, z, Tiefe c, Dicke t, Neigung w der Dickenachse)
        F = ((0, 0), (.06, .32), (.3, .55), (.65, .38), (1, .05), (1, -.05), (.6, -.3), (.25, -.42), (.05, -.28)); Q = [[P(l - c * a, q - math.sin(w) * b * t, z + math.cos(w) * b * t) for a, b in F] for l, q, z, c, t, w in SC]
        for A, C in zip(Q, Q[1:]):
            for i in range(len(F)): j = (i + 1) % len(F); fl([A[i], A[j], C[j], C[i]], m)
        for A in (Q[0], Q[-1]): fl(A, m)
    for s in (1, -1):
        fluegel([(6.4, s * 1., 2.7, 7.6, 1., 0), (3.55, s * 6.4, 3.1, 5.1, .62, 0), (.85, s * 11.7, 3.55, 3.3, .38, 0), (-1.85, s * 17., 4.02, 1.7, .2, 0)], 'zugs'); fluegel([(-1.85, s * 17., 4.02, 1.7, .2, 0), (-2.25, s * 17.4, 4.22, 1.45, .16, s * .7), (-2.8, s * 17.65, 4.8, 1.2, .13, s * 1.3), (-4., s * 17.9, 6.4, .6, .08, s * 1.45)], fin if fin != 'fin-r' else W)
        fluegel([(-14., s * .3, 5.15, 3.7, .45, 0), (-17.3, s * 6.2, 5.75, 1.4, .18, 0)], 'zugs')
        e = s * 5.75; loft([(a, b, b, e, 1.8) for a, b in ((5.72, 1.04), (5.55, 1.13), (5.2, 1.18))], 'zugs'); loft([(a, b, b, e, 1.8) for a, b in ((5.2, 1.18), (4.2, 1.2), (3.2, 1.16), (2.2, .96))], W); loft([(a, b, b, e, 1.8) for a, b in ((5.72, 1.04), (5.5, .95), (4.7, .93))], 'zugs'); kappe(4.72, .93, .93, e, 1.8, 'dark'); loft([(4.7, .3, .3, e, 1.8), (5., .22, .22, e, 1.8), (5.2, .02, .02, e, 1.8)], 'zugs')
        for w in np.linspace(0, 2 * pi, 19)[:-1]: c1, s1, c2, s2 = math.cos(w), math.sin(w), math.cos(w + .16), math.sin(w + .16); fl([P(4.76, e + .28 * c1, 1.8 + .28 * s1), P(4.76, e + .28 * c2, 1.8 + .28 * s2), P(4.8, e + .9 * math.cos(w + .28), 1.8 + .9 * math.sin(w + .28)), P(4.8, e + .9 * math.cos(w + .14), 1.8 + .9 * math.sin(w + .14))], 'zugd')
        kappe(2.24, .97, .97, e, 1.8, 'zugd'); loft([(2.24, .62, .62, e, 1.8), (1.3, .46, .46, e, 1.8), (.6, .04, .04, e, 1.8)], 'zugd')
        Fp = [(4.6, 2.85), (2.6, 3.1), (-.4, 3.02), (.4, 2.7), (2.2, 2.5)]; [fl([P(l, e + o * .16, z) for l, z in Fp], W) for o in (1, -1)]; [fl([P(a[0], e - .16, a[1]), P(a[0], e + .16, a[1]), P(b[0], e + .16, b[1]), P(b[0], e - .16, b[1])], W) for a, b in zip(Fp, Fp[1:] + Fp[:1])]
        for i in range(29):        # Kabinenfenster
            l = 12.5 - i * .8
            if l < -9.6: break
            fl([H(l + .13, s, .4), H(l - .13, s, .4), H(l - .13, s, .74), H(l + .13, s, .74)], 'lant' if B.karte else 'ltr')
        for l in (14., -10.6):     # Türen: umlaufende Fuge und Bullauge
            for a, b in ((-.44, -.39), (.39, .44)): [fl([H(l + a, s, z0), H(l + b, s, z0), H(l + b, s, z1), H(l + a, s, z1)], 'zugd') for z0, z1 in ((-.6, 0.), (0., .6), (.6, 1.2))]
            [fl([H(l - .44, s, z0), H(l + .44, s, z0), H(l + .44, s, z0 + .05), H(l - .44, s, z0 + .05)], 'zugd') for z0 in (-.6, 1.15)]; fl([H(l - .1, s, .55), H(l + .1, s, .55), H(l + .1, s, .8), H(l - .1, s, .8)], 'dark')
        for (l0, a0), (l1, a1), (l2, a2), (l3, a3) in (((17.35, 1.5), (17.15, .86), (16.3, .86), (16.45, 1.5)), ((17.1, .8), (16.85, .42), (15.9, .42), (16.2, .8)), ((16.1, .78), (15.8, .42), (15.3, .46), (15.5, .7))):     # Cockpitscheiben
            U = lambda u, v: Hw(*((np.array((l0, a0)) * (1 - u) + np.array((l1, a1)) * u) * (1 - v) + (np.array((l3, a3)) * (1 - u) + np.array((l2, a2)) * u) * v)[:1], s, ((a0 * (1 - u) + a1 * u) * (1 - v) + (a3 * (1 - u) + a2 * u) * v)); [fl([U(i / 3, j / 2), U((i + 1) / 3, j / 2), U((i + 1) / 3, (j + 1) / 2), U(i / 3, (j + 1) / 2)], 'dark') for i in range(3) for j in range(2)]
        B.stab(P(-1.8, s * 3.8, .55), P(-1.9, s * 3.6, 3.), .15, 'zugd', 8); B.stab(P(-1.8, s * 3.8, .9), P(-1.7, s * 1.9, 2.4), .08, 'zugd', 6); [rad(B, P, -1.8, s * q, .58, .58, .42, 14) for q in (3.45, 4.15)]
    fluegel([(-10.8, 0, 5.35, 6.6, .5, pi / 2), (-12.9, 0, 6.9, 5., .42, pi / 2), (-16.9, 0, 11.8, 2.3, .2, pi / 2)], fin)
    B.stab(P(12.9, 0, .4), P(13., 0, 2.4), .12, 'zugd', 8); [rad(B, P, 12.9, q, .4, .4, .24) for q in (-.26, .26)]; B.stab(P(12.9, 0, .8), P(14.2, 0, 2.3), .06, 'zugd', 6); B.dreh(*P(0, 0, 0)[:2], [(5.8, .16), (6., .14), (6.08, .02)], 'nav-r', 10)
    B.leiste([P(14.5, 0, .06), P(-14., 0, .06)], .25, .04, 'gelb'); B.leiste([P(14.5, -1.6, .06), P(14.5, 1.6, .06)], .3, .04, 'gelb')       # Rollleitlinie mit Haltebalken
