# Leibnizhaus (Fassade 1652, Wiederaufbau am Holzmarkt 1981–83): Grundriss und Höhe OSM (w10677757), Gliederung nach Foto Leibniz_Haus_2008.jpg (Wikimedia Commons, nur angesehen)
# +y = Schaufront zum Holzmarkt. Rückseite und Brandwände: kein Foto, schlicht gehalten. Reliefs: eigene, vereinfachte Zeichnung
from modell import *
from modell import _bo
BLICK = .72
S, W, R = 'sb', 'pls', 'gr'       # Sandstein, Quaderputz, Dach
X0, X1, YF, YB = -5.7, 5.7, 8.7, -8.65
ST = [0, 4.75, 8.55, 12.1, 15.0, 17.75, 20.35, 22.7, 24.75]       # Gurte der Geschosse
HW = {4: 5.7, 5: 4.45, 6: 3.2, 7: 2.05, 8: 1.05}       # halbe Breite der Giebelstufen über dem jeweiligen Gurt
G0 = -.35       # Giebelmitte leicht links
def bau(B):
    Y = lambda u, z, e=0.: (u, YF + e, z)
    # ---- Hauptwand bis Traufe, Giebelstufen ----
    def paar(u, z, h, b=.86, n=2, a='r', lit=None):       # gekuppelte Fenster mit Steinrahmen
        t = []
        for i in range(n): c = u + (i - (n - 1) / 2) * (b + .24); t += auf(c, z - .1, b + .3, h + .24, S) + fen(c, z, b, h, a, 2, max(2, round(h / .62)), 'tm', lit, .035)
        return t
    def front(k): return lambda L: k
    x = lambda u: u - X0       # Wandkoordinate: Wand läuft von links (x-) nach rechts
    ZW = [(5.75, 2.25), (9.4, 2.15), (12.95, 1.45)]
    T = []
    for (z, h), F in zip(ZW, ([(-3.83, 2), (-1.4, 2)], [(-3.83, 2), (-1.4, 2)], [(-3.83, 2), (-1.4, 2), (4.95, 1)])):
        for u, n in F: T += paar(x(u), z, h, .86 if n > 1 else .8, n)
    T += paar(x(-4.05), 1.5, 2.3, .8)
    for i, z in enumerate(ST[1:5]): T += [ges(z), ges(z + .42)] + auf(5.7, z + .1, 11.3, .26, S)
    for z0, z1 in zip([.5] + [q + .55 for q in ST[1:4]], [q - .15 for q in ST[1:5]]):       # Eckpfeiler mit Reliefs und Zwischenpfeiler
        for u in (.33, 11.07): T += auf(u, z0, .62, z1 - z0, S) + lin([(u - .2, z0 + .25), (u + .2, z0 + .25), (u + .2, z1 - .25), (u - .2, z1 - .25)], True)
        T += auf(3.08, z0, .2, z1 - z0, S) if z0 > 1 else []
    for u in np.arange(1.2, 10.8, .85): T += [q for z in ST[1:5] for q in auf(u, z + .13, .34, .2, W)]       # Zahnfries der Gurte
    T += lin([(0, .5), (11.4, .5)]) + auf(5.7, .02, 11.4, .46, S)
    B.wand((X0, YF), (X1, YF), 0, ST[4], W, T)
    for i in range(4, 8):
        z0, z1, h = ST[i], ST[i + 1], HW[i] - .02; h2 = HW[i + 1]; F = {4: [(-3.3, 1), (-1.25, 2), (1.75, 2)], 5: [(-1.25, 2), (1.05, 1)], 6: [(G0 + .1, 1)], 7: []}[i]; a = G0 * (0 if i == 4 else 1); t = []
        h = HW[i + 1] if i > 4 else 4.55       # Wandbreite der Stufe
        for u, n in F: t += paar(u - (a - h), z0 + .78, 1.35 if i < 6 else 1.0, .8, n)
        t += [ges(z0 + .3), ges(z1 - .06)]
        for e in (.22, 2 * h - .22): t += auf(e, z0 + .42, .36, z1 - z0 - .6, S)
        if i in (5, 6): t += auf(h * .32, z0 + .5, .2, z1 - z0 - .7, S) + auf(h * 1.7, z0 + .5, .2, z1 - z0 - .7, S)
        if i == 7: t += auf(h, z0 + .5, .9, 1.25, S) + lin([(h + .4 * math.cos(q), z0 + 1.1 + .5 * math.sin(q)) for q in np.linspace(0, 2 * pi, 17)[:-1]], True)
        B.wand((a - h, YF), (a + h, YF), z0, z1, W, t); B.f([(a + h, YF - .02, z0), (a - h, YF - .02, z0), (a - h, YF - .5, z0), (a + h, YF - .5, z0)], S)
        for s in (-1, 1): B.f([(a + s * h, YF, z0), (a + s * h, YF - .55, z0), (a + s * h, YF - .55, z1), (a + s * h, YF, z1)], W)
        B.f([(a - h, YF - .55, z0), (a + h, YF - .55, z0), (a + h, YF - .55, z1), (a - h, YF - .55, z1)], W)
        B.kasten(a - h - .16, YF - .62, z1 - .1, 2 * h + .32, .82, .2, S, None, S)
        # Voluten und Obelisken auf der Stufe darunter
        hu = 5.7 if i == 4 else (HW[i] if i > 5 else 4.55); au = 0 if i <= 5 else G0
        for s in (-1, 1):
            e0 = a + s * h; e1 = au + s * (hu - .28); b = abs(e1 - e0); H_ = (z1 - z0) * .92
            q = [(0, 0), (b * .98, 0), (b * 1.0, H_ * .16), (b * .82, H_ * .30), (b * .56, H_ * .33), (b * .42, H_ * .45), (b * .46, H_ * .62), (b * .34, H_ * .8), (b * .12, H_ * .92), (0, H_)]
            for y, m in ((YF + .06, 1), (YF - .36, -1)): P = [(e0 + s * p, y, z0 + .06 + z) for p, z in q]; B.f(P if s * m < 0 else P[::-1], S)
            for p, r in zip(q[1:], q[2:]): B.f([(e0 + s * p[0], YF + .06, z0 + .06 + p[1]), (e0 + s * r[0], YF + .06, z0 + .06 + r[1]), (e0 + s * r[0], YF - .36, z0 + .06 + r[1]), (e0 + s * p[0], YF - .36, z0 + .06 + p[1])], S)
            for r, (cu, cz) in ((.36, (b * .66, H_ * .19)), (.25, (b * .2, H_ * .7))):       # eingerollte Schnecken
                for w in np.linspace(0, 2.2 * 2 * pi, 27)[:-1]: rr = lambda w: r * min(1, b) * (1 - w / 16.); g = lambda w: (e0 + s * (cu + rr(w) * math.cos(w)), YF + .1, z0 + .06 + cz + rr(w) * math.sin(w)); B.leiste([g(w), g(w + .53)], .07, .06, S, (0, 1, 0))
            ox = au + s * (hu - .2); B.kasten(ox - .17, YF - .32, z0 + .1, .34, .34, .42, S); B.dreh(ox, YF - .15, [(z0 + .52, .12), (z0 + .62, .17), (z0 + .74, .1), (z0 + 1.75, .035), (z0 + 1.8, .09), (z0 + 1.93, .09), (z0 + 2.0, .01)], S, 6)
    # Bekrönung: Muschelgiebel und Standfigur
    a, z = G0, ST[8]; h = 1.0; Q = [(a - h * 1.05, z)] + [(a - h * math.cos(t), z + .2 + .95 * math.sin(t)) for t in np.linspace(0, pi, 15)] + [(a + h * 1.05, z)]
    for y, m in ((YF, 1), (YF - .5, -1)): B.f([(u, y, w) for u, w in Q[::-m]], S)
    for p, q in zip(Q, Q[1:]): B.f([(p[0], YF, p[1]), (q[0], YF, q[1]), (q[0], YF - .5, q[1]), (p[0], YF - .5, p[1])], S)
    [B.leiste([(a, YF + .02, z + .2), (a - .88 * math.cos(t), YF + .02, z + .2 + .84 * math.sin(t))], .09, .07, S, (0, 1, 0)) for t in np.linspace(.12, pi - .12, 11)]; B.leiste([(u, YF, w) for u, w in Q[1:-1]], .16, .12, S, (0, 1, 0))
    B.kasten(a - .25, YF - .5, z + 1.1, .5, .5, .35, S); plastik(B, 'figur', a, YF - .25, z + 1.42, 1.5, (0, 1), S)
    for s in (-1, 1): B.dreh(a + s * .98, YF - .25, [(z, .1), (z + .1, .15), (z + .25, .07), (z + .8, .03), (z + .88, .08), (z + 1., .01)], S, 6)
    # ---- Auslucht (Standerker) rechts neben dem Portal ----
    u0, u1, t_ = .15, 4.75, 1.15; y = YF + t_; GE = [0, 4.75, 8.55, 12.1]
    for g, (z0, z1) in enumerate(zip(GE, GE[1:])):
        zf, hf = (1.72, 2.45) if g == 0 else (z0 + 1.05, 2.1); lt = (1.6, .55, .3)[g]
        def w(L, n):
            t = auf(L / 2, z0 + .02, L, .3, S) + relief_(L / 2, z0 + .36, L - .5, zf - z0 - .52, S)
            for i in range(n): t += fen(L * (i + .5) / n, zf, L / n - .5, hf, 'r', 2, 4, 'tm', None if (g + i) % 2 else 'hi', .04)
            return t + [ges(z1 - .5)]
        B.wand((u0, y), (u1, y), z0, z1, S, w(u1 - u0, 3)); B.wand((u1, y), (u1, YF - .1), z0, z1, S, w(t_ + .1, 1)); B.wand((u0, YF - .1), (u0, y), z0, z1, S, w(t_ + .1, 1))
        for u in np.linspace(u0 + .13, u1 - .13, 4): B.saeule(u, y + .12, zf - .08, zf + hf + .12, .115, S); B.kasten(u - .17, y, z0 + .32, .34, .3, zf - z0 - .4, S); B.kasten(u - .17, y, zf + hf + .1, .34, .3, z1 - zf - hf - .3, S)
        B.kasten(u0 - .14, YF - .1, z1 - .22, u1 - u0 + .28, t_ + .42, .24, S, None, S)
        B.kasten(u0 + .35, YF - .3, z0 + .1, u1 - u0 - .7, t_ - .35, z1 - z0 - .4, 'dark')
    z = GE[-1] + .02; a = (u0 + u1) / 2; B.f([(u0 - .1, y + .3, z), (u1 + .1, y + .3, z), (u1 + .1, YF, z + .5), (u0 - .1, YF, z + .5)], 'blei'); [B.f([(u, y + .3, z), (u, YF, z + .5), (u, YF, z)], S) for u in (u0 - .1, u1 + .1)]
    # Aufsatz der Auslucht: Wappentafel mit Rollwerk
    q = [(-1.75, 0), (1.75, 0), (1.62, .35), (1.25, .5), (1.12, .95), (.9, 1.3), (.95, 1.75), (.62, 1.95), (.5, 2.3), (.22, 2.45), (0, 2.75), (-.22, 2.45), (-.5, 2.3), (-.62, 1.95), (-.95, 1.75), (-.9, 1.3), (-1.12, .95), (-1.25, .5), (-1.62, .35)]
    yy = y + .05
    B.f([(a + u, yy, z + w) for u, w in q], S); B.f([(a + u, yy - .3, z + w) for u, w in q[::-1]], S); [B.f([(a + p[0], yy, z + p[1]), (a + r[0], yy, z + r[1]), (a + r[0], yy - .3, z + r[1]), (a + p[0], yy - .3, z + p[1])], S) for p, r in zip(q, q[1:] + q[:1])]
    B.kasten(a - .55, yy, z + .3, 1.1, .1, 1.25, S); B.leiste([(a + .4 * math.cos(t), yy + .1, z + .95 + .5 * math.sin(t)) for t in np.linspace(0, 2 * pi, 15)[:-1]], .09, .06, S, (0, 1, 0), True)
    for s in (-1, 1):
        for r, cu, cz in ((.34, 1.2, .42), (.24, .72, 1.6)): [B.leiste([(a + s * (cu + r * (1 - v / 15) * math.cos(v)), yy + .04, z + cz + r * (1 - v / 15) * math.sin(v)), (a + s * (cu + r * (1 - (v + .6) / 15) * math.cos(v + .6)), yy + .04, z + cz + r * (1 - (v + .6) / 15) * math.sin(v + .6))], .07, .06, S, (0, 1, 0)) for v in np.arange(0, 11, .6)]
        plastik(B, 'figur', a + s * 2.0, y - .1, z + .05, 1.35, (0, 1), S)
    B.dreh(a, yy - .15, [(z + 2.7, .1), (z + 2.85, .17), (z + 3., .08), (z + 3.3, .02)], S, 6)
    # ---- Portal ----
    u = -1.55; O = [(0, 0), (2.7, 0), (2.7, 4.3), (0, 4.3)]; o = [(1.35 + p, max(q, .01)) for p, q in _bo(1.75, 3.35, 'b')]; B.loch((u - 1.35, YF + .42), (u + 1.35, YF + .42), .02, O, [o], .95, S)
    for i in range(9): t = pi * (i + .5) / 9; c = lambda r, d: (u + r * math.cos(t + d), YF + .45, 2.5 + r * math.sin(t + d)); B.f([c(.92, .15), c(.92, -.15), c(1.28, -.14), c(1.28, .14)], W if i % 2 else S)
    B.kasten(u - 1.5, YF, 4.3, 3., .72, .3, S, None, S); [B.saeule(u + s * 1.12, YF + .6, .9, 4.25, .15, S) for s in (-1, 1)]; [B.kasten(u + s * 1.12 - .24, YF + .36, .02, .48, .5, .9, S) for s in (-1, 1)]
    q = _bo(1.8, 3.4, 'b'); B.f([(u + p, YF - .1 + .22, .02 + z) for p, z in q], 'holz'); B.leiste([(u + p, YF + .16, z) for p, z in ((-.82, 2.42), (.82, 2.42))], .16, .07, 'holz', (0, 1, 0)); B.leiste([(u, YF + .14, .1), (u, YF + .14, 2.4)], .1, .06, 'holz', (0, 1, 0))
    for s in (-1, 1):
        for z0, z1 in ((.25, 1.05), (1.2, 2.25)): B.leiste([(u + s * .16, YF + .13, z0), (u + s * .74, YF + .13, z0), (u + s * .74, YF + .13, z1), (u + s * .16, YF + .13, z1)], .06, .05, 'holz', (0, 1, 0), True)
    B.net.face([B.T((u + p, YF + .15, .02 + z)) for p, z in _bo(1.7, 3.3, 'b') if z > 2.45], 'wn', None, 1.2); [B.leiste([(u, YF + .17, 2.5), (u + .84 * math.cos(t), YF + .17, 2.5 + .84 * math.sin(t))], .04, .04, 'iron', (0, 1, 0)) for t in np.linspace(.25, pi - .25, 8)]
    for i in range(3): B.kasten(u - 1.35 - .3 * i, YF + .3, 0, 2.7 + .6 * i, 1.0 + .34 * i, .02 + .16 * (3 - i) - .16 * 0 - .3 + .14, S) if .02 + .16 * (3 - i) - .16 > 0 and i < 2 else None
    B.stab((u + 1.55, YF + .5, 1.), (u + 1.55, YF + 1.9, .85), .03, 'iron', 6); B.stab((u + 1.55, YF + 1.9, 0), (u + 1.55, YF + 1.9, .85), .03, 'iron', 6)
    # ---- Dach und übrige Wände ----
    z = ST[4]; f = 23.6; gi = [(0, f - z + .0), (5.7, 0), (11.4, f - z), (11.4, f), (0, f)]
    B.wand((X1, YF - .02), (X1, YB), 0, z, 'pl'); B.wand((X0, YB), (X0, YF - .02), 0, z, 'pl')
    TB = [w for g, h0 in enumerate((1.4, 5.6, 9.2, 12.6)) for i in range(4) for w in fen(1.7 + 2.67 * i, h0, 1.1, 1.75, 'r', 2, 2, 'ws')] + fen(4.3, 16.4, 1., 1.5, 'r', 2, 2, 'ws') + fen(7.1, 16.4, 1., 1.5, 'r', 2, 2, 'ws') + fen(5.7, 19.6, .9, 1.2, 'r', 2, 2, 'ws')
    B.wand((X1, YB), (X0, YB), 0, f, 'pl', TB, gi)
    B.sattel(X0, X1, YB + .02, YF - .56, z, f, R, .3, False); B.f([(X0, YF - .3, z), (X1, YF - .3, z), (0, YF - .3, f - .05)][::-1], W)
    B.f([(X0 + .1, YF - .75, .05), (X1 - .1, YF - .75, .05), (X1 - .1, YF - .75, z), (X0 + .1, YF - .75, z)], 'dark')
    for y_, s in ((1.5, -1), (-3.2, -1), (1.5, 1), (-3.2, 1)): B.gaube((s * 4.2, y_, z + 1.65), (s, 0), 1.25, 1.35, 2.2, 'blei', R, None, True)
    for x_, y_ in ((-1.1, -5.4), (1.2, 2.2)): B.kasten(x_ - .45, y_ - .7, f - 2.4, .9, 1.4, 4.1, 'zi', 'blei'); B.kasten(x_ - .55, y_ - .8, f + 1.4, 1.1, 1.6, .18, S)
    B.kasten(X0 + .4, YB + .5, .1, 10.6, 15.6, z - .6, 'dark', 'dark')
    # ---- Oscar-Winter-Brunnen davor (Kunstschmiede, 1896), vereinfacht ----
    B.system(-6.3, YF + 6.4, 0); B.dreh(0, 0, [(0, 2.25), (.18, 2.25), (.18, 1.95), (.75, 1.95), (.75, 2.05), (.95, 2.05), (.95, 1.72), (.55, 1.7)], S, 8); B.dreh(0, 0, [(.55, 1.7), (.56, .01)], 'wasser', 8); B.dreh(0, 0, [(0, .42), (1.3, .34), (1.45, .5), (1.6, .3), (2.5, .16), (2.7, .3), (2.85, .12), (3.7, .09)], S, 8)
    for i in range(16): t = 2 * pi * i / 16; B.stab((1.95 * math.cos(t), 1.95 * math.sin(t), .95), (1.95 * math.cos(t), 1.95 * math.sin(t), 1.95), .03, 'iron', 5); B.dreh(1.95 * math.cos(t), 1.95 * math.sin(t), [(1.93, .03), (2., .07), (2.12, .01)], 'gold', 6)
    for z_ in (1.1, 1.75): [B.stab((1.95 * math.cos(q), 1.95 * math.sin(q), z_), (1.95 * math.cos(q + pi / 8), 1.95 * math.sin(q + pi / 8), z_), .025, 'iron', 5) for q in np.arange(16) * pi / 8]
    for i in range(4):
        t = pi / 4 + i * pi / 2; c, s = math.cos(t), math.sin(t); P = [(1.5, .9), (1.45, 2.6), (1.35, 3.5), (1.0, 4.1), (.5, 4.4), (.12, 4.9)]; [B.stab((p[0] * c, p[0] * s, p[1]), (r[0] * c, r[0] * s, r[1]), .055, 'iron', 6) for p, r in zip(P, P[1:])]
        for v in np.arange(0, 8, .7): g = lambda v: (1.05 + .3 * (1 - v / 11) * math.cos(v), 3.55 + .3 * (1 - v / 11) * math.sin(v)); p, r = g(v), g(v + .7); B.stab((p[0] * c, p[0] * s, p[1]), (r[0] * c, r[0] * s, r[1]), .025, 'gold', 4)
    B.dreh(0, 0, [(4.2, .7), (4.3, .85), (4.45, .8), (4.5, .5)], 'gold', 8); B.dreh(0, 0, [(4.5, .2), (4.9, .28), (5.2, .12), (5.7, .16), (6., .05), (6.7, .02)], 'gold', 8); B.system()
