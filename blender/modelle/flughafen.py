# Flughafen Hannover-Langenhagen: drei sechseckige Terminals (1973), Parkhaus, Tower; Maße LGLN, Gliederung nach Luftbild und Fotos (Wikimedia Commons)
from modell import *
BLICK = -.75
def bau(B):
    R = 'zugs'; ccw = lambda P: P if not sg.LinearRing(P).is_ccw else P[::-1]
    def koerper(P, z0, z1, mat, teile=None, dach='rf', att=.8, loch=None):
        P = ccw(P); B.zug(P, z0, z1 + att, mat, teile); G = sg.Polygon(P)
        for h in loch or []: G = G.difference(sg.Polygon(h))
        for V, T, _ in felder(G): [B.f([(*V[i], z1) for i in t], dach) for t in T]
        return P
    def term(z, hell=.7):        # Terminalfassade: Betonbänder, umlaufende Verglasung
        def f(i, L):
            n = max(1, round(L / 3.)); w = L / n; t = [auf(L / 2, 0, L, .9, 'zugd'), ges(z + .4)]
            for a, h in ((1.2, 3.), (5.4, 3.4), (10.4, 3.2)):
                if a + h < z: t += [q for k in range(n) for q in fen(w * (k + .5), a, w - .18, h, 'r', 2, 1, R, 'hi' if (k * 7 + i * 3 + int(a)) % 10 < hell * 10 else 'dim')] + auf(L / 2, a + h + .15, L, .8, 'pln')
            return t
        return f
    zt = 14.6; TB = [(-94., 9.), (1., 9.), (9.5, 28.), (-38., 108.5), (-62., 108.5), (-103., 28.)]; TA = [(-234., -100.), (-207., -98.), (-160., -24.), (-168., -3.), (-259., 3.), (-273., -17.)]; TC = [(134., 3.), (262., 3.), (276., 20.), (212., 118.5), (176., 118.5), (121., 17.)]
    for P in (TA, TB, TC):
        q = koerper(P, 0, zt, 'be', term(zt)); c = np.mean(q, 0); I = [tuple(c + (np.array(p) - c) * .93) for p in q]; B.leiste([(*p, zt + .1) for p in I], .3, .25, 'zugs', None, True); B.leiste([(*p, zt + .6) for p in q], .9, .4, 'pln', None, True)
    for P, h in (([(-86., 15.), (-12., 15.), (-6., 33.), (-92., 33.)], 18.8), ([(-226., -86.), (-207., -88.), (-171., -30.), (-177., -17.)], 18.8), ([(138., 25.), (258., 25.), (251., 47.), (143., 47.)], 20.6)):
        koerper(P, zt, h, 'zugd', lambda i, L: [q for k in range(max(1, int(L / 3))) for q in fen(L / max(1, int(L / 3)) * (k + .5), zt + 1., 2.6, 2.2, 'r', 2, 1, R)], 'rf', .4)
    B.zug(ccw([(140., 12.), (256., 12.), (256., 17.), (140., 17.)]), zt, 16.4, 'glh'); B.f([(140., 17., 16.4), (256., 17., 16.4), (256., 12., 16.4), (140., 12., 16.4)], 'glh')
    for x, y in ((-50., 62.), (188., 66.), (-222., -36.)): [B.kasten(x - 6., y - 5 + 3.2 * k, zt, 13., 2., 1.7, 'zugs') for k in range(4)]; B.kasten(x - 8., y + 12., zt, 6., 5., 2.4, 'zugd')
    for x, y in ((-80., 42.), (-20., 44.), (-66., 80.), (150., 56.), (226., 58.), (206., 92.), (-246., -60.), (-236., -14.), (-196., -28.)): B.kasten(x, y, zt, 3., 2.4, 1.3, 'zugs'); B.dreh(x + 5, y, [(zt, .5), (zt + 1.4, .5), (zt + 1.6, .1)], 'zugd', 10)
    # Verbindungsbauten
    zl = 9.6; koerper([(-160., -24.), (-122., -62.), (-96., -53.), (-94., 9.)], 0, zl, 'be', term(zl), 'mil', .5); [B.leiste([(-158. + 62 * k / 14, -26. + 34 * k / 14, zl + .1), (-122. + 27 * k / 14, -61. + 9 * k / 14 + (0 if k < 14 else 0), zl + 1.6)], .3, .3, R) for k in range(15)]
    koerper([(-160., -27.), (-92., 5.), (-101., 27.), (-168., -7.)], 0, 24., 'be', lambda i, L: [t for z in np.arange(1.4, 22, 3.7) for k in range(max(1, int(L / 2.8))) for t in fen(L / max(1, int(L / 2.8)) * (k + .5), z, 2.3, 1.9, 'r', 2, 1, R)] + [ges(z) for z in (4.4, 8.1, 11.8, 15.5, 19.2, 22.9)]); koerper([(-152., -17.), (-104., 6.), (-107., 15.), (-155., -9.)], 24., 26.4, 'zugd', None, 'rf', .3)
    koerper([(1., 17.), (84., 17.), (110., -18.), (134., -2.), (124., 34.), (105., 39.), (6., 37.)], 0, zl, 'be', term(zl)); koerper([(52., 24.), (92., 24.), (92., 38.), (52., 38.)], zl, 14.4, 'zugd', lambda i, L: [t for k in range(max(1, int(L / 3))) for t in fen(L / max(1, int(L / 3)) * (k + .5), 10.6, 2.6, 2.6, 'r', 2, 1, R)])
    # ---- Vorfahrten (obere Ebene) mit Schrift ----
    def oval(x, y, a, b, w): c, s = math.cos(w), math.sin(w); return [(x + u * c - v * s, y + u * s + v * c) for u, v in ([(a + b * math.cos(t), b * math.sin(t)) for t in np.linspace(-pi / 2, pi / 2, 7)] + [(-a + b * math.cos(t), b * math.sin(t)) for t in np.linspace(pi / 2, 3 * pi / 2, 7)])]
    zv = 5.2
    for P, O in (([(-90., -56.), (0., -56.), (0., 9.), (-94., 9.)], oval(-46., -32., 20., 4.6, 0)), ([(-207., -98.), (-165., -128.), (-104., -63.), (-122., -62.), (-160., -24.)], oval(-158., -90., 18., 4.4, .95)), ([(133., -37.), (268., -37.), (262., 3.), (134., 3.)], None), ([(0., -46.), (133., -46.), (133., -34.), (0., -34.)], None)):
        P = ccw(P); B.zug(P, 4., zv + 1., 'be'); G = sg.Polygon(P)
        if O: G = G.difference(sg.Polygon(O)); O2 = O if sg.LinearRing(O).is_ccw else O[::-1]; B.zug(O2, 4., zv + 1., 'be'); [B.stab((*O[k], 0), (*O[k], zv), .35, 'be', 8) for k in range(0, 14, 2)]
        for V, T, _ in felder(G): [B.f([(*V[i], zv) for i in t], 'boden') for t in T]; 
        B.f([(*p, 4.) for p in P][::-1], 'be'); L = sg.LinearRing(P); [B.stab((q.x, q.y, 0), (q.x, q.y, 4.), .4, 'be', 8) for q in (L.interpolate(k * 9.) for k in range(int(L.length / 9.)))]; [(B.stab((q.x, q.y, zv), (q.x, q.y, zv + 8.), .09, R, 5), B.kasten(q.x - .5, q.y - .2, zv + 8., 1., .4, .2, 'lampe')) for q in (L.interpolate(k * 24. + 6) for k in range(int(L.length / 24.)))]
    for i, (x, y) in enumerate(((-78, -46), (-70, -46), (-58, -45), (-30, -46), (-18, -45), (-64, -4), (-52, -4), (-34, -4), (150, -28), (166, -28), (182, -27), (210, -28), (232, -27), (30, -43), (62, -37), (94, -43))): auto(B, x, y, zv, 0, i)
    # Schriftzüge
    B.schrift((-47., 8.7, 16.2), (0, -1), 3.4, 'TERMINAL B', 'ltr', 1., 'sans', .3); B.schrift((198., 2.7, 16.2), (0, -1), 3.4, 'TERMINAL C', 'ltr', 1., 'sans', .3); n = np.array([.844, -.536]); B.schrift((-183.2, -61.4, 16.2), n, 3.4, 'TERMINAL A', 'ltr', 1., 'sans', .3); B.schrift((40., 38.4, 10.8), (0, 1), 3., 'HANNOVER AIRPORT', 'lbl', 1., 'sans', .3)
    # ---- Parkhaus mit Solarfeldern und Spindeln ----
    PH = [(-148., -156.), (-93., -163.), (-62., -122.), (-16., -121.), (5., -76.), (0., -57.), (-88., -57.), (-107., -66.), (-160., -128.)]; zp = 17.
    koerper(PH, 0, zp, 'be', lambda i, L: [t for z in (.6, 3.9, 7.2, 10.5, 13.8) for t in auf(L / 2, z + .9, L, 1.9, 'court')] + [ges(z) for z in (3.6, 6.9, 10.2, 13.5)] + [t for u in np.arange(4., L, 8.) for t in auf(u, 0, .5, 16.6, 'be')], 'boden', 1.)
    def pv(ax, ay, w, l, b): c, s = math.cos(w), math.sin(w); P = [(ax + u * c - v * s, ay + u * s + v * c) for u, v in ((0, b), (l, b), (l, 0), (0, 0))]; z = (19.6, 19.6, 22.4, 22.4); q = [(*p, h) for p, h in zip(P, z)]; B.f(q, 'pv'); B.f([(x, y, h - .2) for x, y, h in q][::-1], 'zugs'); n = int(l / 4); [B.leiste([tuple(np.array(q[0]) + (np.array(q[1]) - q[0]) * k / n + [0, 0, .03]), tuple(np.array(q[3]) + (np.array(q[2]) - q[3]) * k / n + [0, 0, .03])], .12, .05, 'zugs') for k in range(n + 1)]; [B.stab((*(np.array(P[e]) + (np.array(P[1 - e if e < 2 else 5 - e]) - P[e]) * t), zp), (*(np.array(P[e]) + (np.array(P[1 - e if e < 2 else 5 - e]) - P[e]) * t), 19.6 if e < 2 else 22.4), .15, R, 6) for e in (0, 3) for t in np.linspace(.04, .96, 7)]
    for y in (-114., -98., -82.): pv(-68. + (y + 82) * .1, y, 0, 52., 10.)
    for k in range(3): o = np.array([-126., -148.]) + np.array([-.80, .60]) * 15.5 * (k - .15) + np.array([0, 0]); pv(*(o + [14, 4]), .93, 62., 10.)
    for i in range(26): auto(B, -140. + (i * 23) % 70, -70. - (i * 11) % 60 - (i % 2) * 6, zp, (i % 3) * .5, i) if sg.Polygon(PH).buffer(-5).contains(sg.Point(-140. + (i * 23) % 70, -70. - (i * 11) % 60 - (i % 2) * 6)) else None
    for x, y in ((-152., -147.), (3., -64.)):
        B.dreh(x, y, [(0, 11.6), (22.6, 11.6)], 'be', 40); B.dreh(x, y, [(22.6, 12.2), (23.4, 12.2), (23.5, 11.8), (23.2, 0.02)], 'pln', 40); [B.dreh(x, y, [(z, 11.65), (z + 1.5, 11.65)], 'court', 40) for z in np.arange(2.2, 21., 3.3)]; [B.stab((x + 11.7 * math.cos(a), y + 11.7 * math.sin(a), 0), (x + 11.7 * math.cos(a), y + 11.7 * math.sin(a), 22.6), .3, 'be', 6) for a in np.linspace(0, 2 * pi, 17)[:-1]]; B.schrift((x, y + 11.9, 16.), (0, 1), 3.4, 'P', 'lbl', 1., 'sans', .3)
    # ---- Hotel mit gläserner Passage ----
    zz = 22.; bog = lambda r, t: (76. + r * math.sin(t), 20. - r * math.cos(t)); T = np.linspace(-.46, .46, 13); H1 = [bog(180., t) for t in T] + [bog(163., t) for t in T[::-1]]
    hf = lambda i, L: [t for z in np.arange(1.2, 20.5, 3.4) for k in range(max(1, int(L / 3.))) for t in fen(L / max(1, int(L / 3.)) * (k + .5), z, 1.7, 1.9, 'r', 2, 1, 'ws')] + [ges(z) for z in (4.2, 21.6)]
    koerper(H1, 0, zz, 'pls', hf); koerper([(27., -98.), (125., -98.), (119., -80.), (37., -80.)], 0, zz, 'pls', hf); koerper([(26., -128.), (62., -132.), (62., -98.), (34., -98.)], 0, 9., 'pls', None, 'gras'); koerper([(90., -132.), (128., -128.), (120., -98.), (90., -98.)], 0, 9., 'pls', None, 'gras'); koerper([(62., -146.), (90., -146.), (90., -98.), (62., -98.)], 0, zz, 'pls', hf)
    y0, y1 = -160., -74.; n = 22; Q = [(76. + 6.6 * math.cos(t), zz + 1. + 5. * math.sin(t)) for t in np.linspace(pi, 0, 10)]
    for k in range(n): a, b = y0 + (y1 - y0) * k / n, y0 + (y1 - y0) * (k + 1) / n; [B.f([(p[0], b, p[1]), (q[0], b, q[1]), (q[0], a, q[1]), (p[0], a, p[1])], 'glh', .4) for p, q in zip(Q, Q[1:])]; B.leiste([(p[0], a, p[1] + .05) for p in Q], .25, .2, R, (0, 0, 1))
    B.kasten(69.4, y0, 0, 13.2, y1 - y0, zz + 1., 'glb2', 'rf'); [B.f([(x, y, zz + 1.) for x, y in ()] or [(p[0], y, p[1]) for p in Q][::s], 'glh') for y, s in ((y0, 1), (y1, -1))]; B.kasten(74., -74., zv, 4., 38., 2.8, 'glh'); [B.stab((76., y, 0), (76., y, zv), .3, 'be', 8) for y in (-66., -54.)]
    # ---- Tower ----
    x, y = -197., -148.; M, W = 'mag', 'ws'; B.dreh(x, y, [(0, 3.1), (28., 3.1)], M, 12); B.dreh(x, y, [(27., 3.1), (28., 6.), (30., 10.6), (32., 11.4)], M, 14); B.dreh(x, y, [(32., 11.2), (34.2, 11.4)], 'dark', 14); [B.leiste([(x + 11.5 * math.cos(a), y + 11.5 * math.sin(a), 32.2), (x + 11.6 * math.cos(a), y + 11.6 * math.sin(a), 34.1)], .3, .15, R, (math.cos(a), math.sin(a), 0)) for a in np.linspace(0, 2 * pi, 43)[:-1]]
    O = B.ecke(x, y, 11.25, 14)[::-1]; [B.wand(O[i], O[(i + 1) % 14], 32.1, 34.1, 'dark', fen(math.dist(O[i], O[(i + 1) % 14]) / 2, 32.3, math.dist(O[i], O[(i + 1) % 14]) - .4, 1.7, 'r', 3, 1, R, 'hi')) for i in range(14)]
    B.dreh(x, y, [(34.2, 11.5), (34.4, 11.7), (38.4, 10.2), (38.6, 9.6)], M, 14); B.dreh(x, y, [(38.5, 9.8), (38.55, 5.)], 'rf', 14); B.leiste([(x + 9.4 * math.cos(a), y + 9.4 * math.sin(a), 39.8) for a in np.linspace(0, 2 * pi, 29)], .08, .08, 'ws'); [B.stab((x + 9.4 * math.cos(a), y + 9.4 * math.sin(a), 38.6), (x + 9.4 * math.cos(a), y + 9.4 * math.sin(a), 39.8), .05, 'ws', 5) for a in np.linspace(0, 2 * pi, 29)[:-1]]; [B.stab((x + 11. * math.cos(a), y + 11. * math.sin(a), 38.), (x + 13. * math.cos(a), y + 13. * math.sin(a), 40.), .06, 'ws', 5) for a in np.linspace(0, 2 * pi, 15)[:-1]]
    B.dreh(x, y, [(38.5, 6.2), (41., 6.2)], 'zugs', 10)
    O0, O1 = B.ecke(x, y, 5.9, 10), B.ecke(x, y, 7., 10)
    for i in range(10): j = (i + 1) % 10; q = [(*O0[i], 41.), (*O0[j], 41.), (*O1[j], 44.6), (*O1[i], 44.6)]; B.f(q, 'glk', .5); B.f(q[::-1], 'glk', .5); B.leiste([q[0], q[3]], .3, .25, 'zugd', (O0[i][0] - x, O0[i][1] - y, 0))
    B.dreh(x, y, [(44.6, 7.4), (45.5, 7.4), (45.7, 6.4), (45.9, 2.)], 'zugd', 10); B.dreh(x, y, [(45.8, 1.6), (47., 1.4)], 'zugs', 12); B.dreh(x, y, [(49.9 + 3.3 * math.sin(t), 3.3 * math.cos(t)) for t in np.linspace(-1.15, pi / 2 * .98, 7)], 'pln', 11); [B.stab((x + 6.4 * math.cos(a), y + 6.4 * math.sin(a), 45.5), (x + 6.4 * math.cos(a), y + 6.4 * math.sin(a), 53.), .06, 'ws', 5) for a in (.6, 2.8, 5.)]; B.kasten(x - .25, y - .25, 53.2, .5, .5, .5, 'nav-r')
    B.schrift((x + 11.2, y, 35.4), (1, 0), 1.9, 'Fly your way', 'ws', 0., 'sans', .2, False); koerper([(x - 9, y + 4), (x + 11, y + 4), (x + 11, y + 14), (x - 9, y + 14)], 0, 4.4, 'be', None)
    # ---- Fluggastbrücken und Flugzeuge ----
    br = [((-104., 40.), (-124., 58.)), ((-78., 74.), (-98., 100.)), ((-54., 108.), (-68., 132.)), ((-42., 108.), (-36., 132.)), ((-14., 72.), (0., 100.)), ((4., 40.), (22., 64.)), ((136., 44.), (112., 62.)), ((152., 74.), (142., 96.)), ((176., 112.), (160., 138.)), ((190., 118.), (192., 144.)), ((206., 118.), (232., 146.)), ((228., 92.), (248., 118.)), ((248., 62.), (276., 84.)), ((268., 38.), (296., 44.)), ((-234., -90.), (-262., -104.)), ((-248., -62.), (-284., -54.)), ((-268., -18.), (-296., -16.)), ((-252., 2.), (-276., 20.)), ((-222., 2.), (-232., 26.)), ((-184., -2.), (-186., 20.))]
    for a, b in br:
        a, b = np.array(a), np.array(b); L = math.dist(a, b); u = (b - a) / L; n = np.array([-u[1], u[0]]); q = lambda s, v: tuple(a + u * s + n * v)
        for s0, s1, w, z in ((-2., L * .55, 1.7, 0.), (L * .5, L, 1.45, -.25)):
            for v in (1, -1): p0, p1 = q(s0, w * v), q(s1, w * v); p0, p1 = (p0, p1) if v > 0 else (p1, p0); B.wand(p0, p1, 4.6 + z, 7.4 + z, 'glb2', [lambda l: [t for i in range(max(1, int(l / 2.2))) for t in fen(l / max(1, int(l / 2.2)) * (i + .5), 5.3 + z, 1.9, 1.5, 'r', 1, 1, R, 'hi')]]); 
            B.f([(*q(s0, w), 7.4 + z), (*q(s1, w), 7.4 + z), (*q(s1, -w), 7.4 + z), (*q(s0, -w), 7.4 + z)], 'zugs'); B.f([(*q(s0, -w), 4.6 + z), (*q(s1, -w), 4.6 + z), (*q(s1, w), 4.6 + z), (*q(s0, w), 4.6 + z)], 'zugs')
        B.dreh(*q(L, 0), [(4.2, 2.3), (7.3, 2.3), (7.5, 1.9), (7.6, .02)], 'zugs', 14); [B.stab((*q(L * .8, v), .6), (*q(L * .8, v), 4.4), .28, R, 8) for v in (-1.2, 1.2)]; B.kasten(q(L * .8, 0)[0] - 1.6, q(L * .8, 0)[1] - .6, 0, 3.2, 1.2, 1.1, 'dark'); B.stab((*q(L * .1, 0), 0), (*q(L * .1, 0), 4.6), .5, 'be', 10)
    for x, y, d, f in ((-236., 40., (.35, -.94), 'fin-r'), (-136., 78., (.78, -.62), 'fin-a'), (101., 83., (.72, -.69), 'fin-c'), (136., 111., (.8, -.6), 'mag'), (192., 163., (.05, -1.), 'fin-b'), (241., 165., (-.5, -.87), 'fin-d'), (294., 96., (-.86, -.5), 'fin-r')): flieger(B, x, y, d, f)
    # Vorfeldwagen, Lichtmasten
    for i, (x, y) in enumerate(((-150., 26.), (-140., 30.), (-130., 35.), (-16., 118.), (-8., 118.), (62., 52.), (70., 52.), (78., 53.), (86., 53.), (118., 86.), (210., 142.), (258., 104.))): B.kasten(x, y, .5, 5., 2.2, 1.7, ('ws', 'gelb', 'zugs')[i % 3]); B.kasten(x + .4, y - .1, 0, 1., 2.4, .8, 'dark'); B.kasten(x + 3.6, y - .1, 0, 1., 2.4, .8, 'dark')
    for x, y in ((-200., 60.), (-104., 116.), (44., 112.), (120., 150.), (262., 140.)): B.stab((x, y, 0), (x, y, 26.), .25, R, 8); B.kasten(x - 2.4, y - .3, 26., 4.8, .6, .5, 'zugd'); [B.kasten(x - 2.2 + k * 1.2, y - .5, 25.6, .8, .5, .4, 'scheinw') for k in range(4)]
def auto(B, x, y, z, w, i):
    c, s = math.cos(w), math.sin(w); P = lambda u, v: (x + u * c - v * s, y + u * s + v * c); m = ('auto1', 'auto2', 'auto3', 'ws', 'blau')[i % 5]; q = lambda a, b, d: [P(-a, d), P(b, d), P(b, -d), P(-a, -d)]
    B.prisma(q(2.1, 2.1, .88), z + .3, z + .85, m); A, C = q(1.5, .9, .82), q(1.1, .4, .7); [B.f([(*A[k], z + .85), (*A[(k + 1) % 4], z + .85), (*C[(k + 1) % 4], z + 1.42), (*C[k], z + 1.42)], 'dark') for k in range(4)]; B.f([(*p, z + 1.42) for p in C], m); [B.kasten(P(u, v)[0] - .3, P(u, v)[1] - .3, z, .6, .6, .6, 'dark') for u in (-1.3, 1.3) for v in (-.75, .75)]
def flieger(B, x, y, d, fin):       # A320: 37,6 m lang, 35,8 m Spannweite; d = Bugrichtung
    d = np.array(d, float); d /= np.linalg.norm(d); r = np.array([-d[1], d[0]]); P = lambda l, q, z: (x + d[0] * l + r[0] * q, y + d[1] * l + r[1] * q, z); W = 'pln'; n = 18; zc = 3.9
    S = [(18.8, .05, 3.5), (18.3, .75, 3.6), (17.2, 1.35, 3.75), (15.4, 1.8, 3.88), (13., 1.98, zc), (4., 1.98, zc), (-6., 1.98, zc), (-10., 1.9, 4.), (-14., 1.35, 4.5), (-17.4, .65, 5.1), (-18.8, .2, 5.35)]
    for (l0, r0, z0), (l1, r1, z1) in zip(S, S[1:]):
        for i in range(n): a, b = 2 * pi * i / n, 2 * pi * (i + 1) / n; f = [P(l0, r0 * math.cos(a), z0 + r0 * math.sin(a)), P(l0, r0 * math.cos(b), z0 + r0 * math.sin(b)), P(l1, r1 * math.cos(b), z1 + r1 * math.sin(b)), P(l1, r1 * math.cos(a), z1 + r1 * math.sin(a))]; B.f(f[::-1], fin if l1 < -13.9 and fin != 'fin-r' else W)
    for s in (1, -1):
        def fl(q): B.f(q if s < 0 else q[::-1], 'zugs')
        for dz, k in ((.18, 1), (-.18, -1)): g = [P(5.4, s * 1.6, 2.9 + dz), P(-1.6, s * 1.6, 2.9 + dz), P(-3.6, s * 6.4, 3.25 + dz * .7), P(-6.6, s * 17., 4.1 + dz * .3), P(-5.2, s * 17., 4.1 + dz * .3)]; fl(g if k > 0 else g[::-1])
        for k in (1, -1): B.f([P(-5.2, s * 17., 4.1), P(-6.6, s * 17., 4.1), P(-7.6, s * 17.7, 6.3), P(-7., s * 17.7, 6.3)][::k], fin); B.f([P(-14.4, s * .5, 5.4), P(-17., s * .5, 5.4), P(-18.8, s * 6.2, 5.9), P(-17.4, s * 6.2, 5.9)][::k], 'zugs')
        for (a, b, ra, rb, m) in ((5.6, 4.6, 1.08, 1.2, 'zugs'), (4.6, 2.2, 1.2, 1.15, W), (2.2, .6, 1.15, .7, 'zugd')):
            for i in range(14): t, u = 2 * pi * i / 14, 2 * pi * (i + 1) / 14; B.f([P(a, s * 5.75 + ra * math.cos(t), 1.75 + ra * math.sin(t)), P(a, s * 5.75 + ra * math.cos(u), 1.75 + ra * math.sin(u)), P(b, s * 5.75 + rb * math.cos(u), 1.75 + rb * math.sin(u)), P(b, s * 5.75 + rb * math.cos(t), 1.75 + rb * math.sin(t))][::-1], m)
        B.f([P(5.5, s * 5.75 + 1.05 * math.cos(t), 1.75 + 1.05 * math.sin(t)) for t in np.linspace(0, 2 * pi, 15)[:-1]], 'dark'); B.f([P(5.5, s * 5.75 + 1.05 * math.cos(t), 1.75 + 1.05 * math.sin(t)) for t in np.linspace(0, 2 * pi, 15)[:-1]][::-1], 'dark')
        for i in range(30):        # Kabinenfenster
            l = 12.8 - i * .82; e = 2.0; f = [P(l + .16, s * e, 4.2), P(l - .16, s * e, 4.2), P(l - .16, s * e * .985, 4.62), P(l + .16, s * e * .985, 4.62)]
            if l > -10: B.f(f, 'lant'); B.f(f[::-1], 'lant')
        B.stab(P(-1.8, s * 3.8, .5), P(-1.8, s * 3.6, 2.8), .16, 'zugd', 6); B.stab(P(-1.8, s * 3.4, .58), P(-1.8, s * 4.3, .58), .58, 'dark', 10); g = [P(17.1, s * .55, 4.75), P(16.2, s * 1.3, 4.6), P(15.9, s * 1.25, 5.1), P(16.7, s * .5, 5.2)]; B.f(g, 'dark'); B.f(g[::-1], 'dark')
    for k in (1, -1): g = [P(-12.4, k * .16, 5.7), P(-16.8, k * .16, 5.9), P(-19.4, k * .06, 11.8), P(-17.4, k * .06, 11.8)]; B.f(g, fin); B.f(g[::-1], fin)
    B.stab(P(13., 0, .4), P(13., 0, 2.4), .13, 'zugd', 6); B.stab(P(13., -.35, .4), P(13., .35, .4), .4, 'dark', 9); B.kasten(P(0, 0, 0)[0] - .15, P(0, 0, 0)[1] - .15, 5.9, .3, .3, .25, 'nav-r')
