# Niederländischer Pavillon der Expo 2000 (MVRDV), Umbau zu „hylive“ (Glasfassade April 2025): Grundriss OSM (w25743379); Geschosshöhen, Treppen und Farben aus den Fotos der Baudokumentation auf hylive.de (Drohne 26.08.2024 und 31.05.2025, nur angesehen)
# -x = Westseite zum Boulevard der EU, +x = Osten mit Erschließungskern. Ostseite: kaum Fotos. Bäume und Waldpavillon im 3. OG (Einbau März 2026) fehlen: kein Bild davon
from modell import *
BLICK = 3.6
CX, HX, HY = -3.35, 16.05, 16.5
SEI = [(pi / 2, HX, HY, 'W'), (pi, HY, HX, 'N'), (0., HY, HX, 'S'), (-pi / 2, HX, HY, 'O')]       # Drehung, Abstand nach außen, halbe Breite; örtlich: +y nach außen, +x nach rechts
E1, E2, E3, WA, DK, GB, GM, DA = 6.7, 10.2, 14.4, 16.2, 26.8, 28.4, 32.4, 36.9
GEL, ROT, BET = 'gelb', 'rot', 'be'
def bau(B):
    if not B.karte: B.platte((0, 0, -.035), (1, 0, 0), (0, 1, 0), sg.box(-22, -19, 15, 24).difference(sg.box(-19, -16, 12.4, 16)), 'nass', 0., (0, 0, 1))       # Boden unter dem Überhang (stadtbild.py schneidet ihn dort aus)
    def platte(z0, z1, m, u=0., o=None, unt=None): B.kasten(CX - HX - u, -HY - u, z0, 2 * (HX + u), 2 * (HY + u), z1 - z0, m, o or m, unt or m)
    platte(-.02, .3, 'be', .1, 'be')
    platte(E1, E1 + .55, 'ws', 0, BET, BET); platte(E2, E2 + .55, GEL, 0, BET, BET); platte(E3 + .9, WA, ROT, -.35, 'grf', BET); platte(DK, GB, 'ws', .05, BET, 'ws'); platte(DA - .55, DA, 'ws', 0, 'kie', 'ws'); B.kasten(CX - HX + 1.2, -HY + 1.2, GM - .3, 2 * HX - 2.4, 2 * HY - 2.4, .3, BET, BET, 'ws')
    def glas(s, z0, z1, d, h, n, q=(.5,), a=None, b=None):       # Pfosten-Riegel-Fassade ohne Scheiben, man sieht hinein
        a = -h if a is None else a; b = h if b is None else b
        for i in range(n + 1): x = a + (b - a) * i / n; B.kasten(x - .035, d - .2, z0, .07, .16, z1 - z0, 'tm')
        for z in [z0 + .04] + [z0 + (z1 - z0) * k for k in q] + [z1 - .06]: B.kasten(a, d - .17, z - .035, b - a, .1, .07, 'tm')
    for w, d, h, s in SEI:
        B.system(CX, 0, w); ost = s == 'O'
        glas(s, .3, E1, d, h, 20, (.36, .72)); glas(s, E1 + .55, E2, d, h, 20, (.72,)); glas(s, GB, GM - .2, d, h, 13, (.12,)); glas(s, GM - .2, DA - .55, d, h, 13, (.88,)); B.kasten(-h, d - .24, GM - .32, 2 * h, .2, .24, 'tm')
        # rotes Geschoss: Schürze mit schrägen Ausschnitten, dahinter Glas
        z0, H = E2 + .55, WA - E2 - .55; X = lambda f: 2 * h * f; o = [[(.045, .02), (.30, .02), (.335, H - 1.6), (.045, H - 1.6)], [(.375, .02), (.66, .02), (.64, H - 1.7), (.41, H - 1.25)], [(.735, .02), (.90, .02), (.865, H - 1.6), (.76, H - 1.6)]]
        if s in 'NO': o = [[(1 - u, z) for u, z in q][::-1] for q in o]
        B.loch((-h, d), (h, d), z0, [(0, 0), (2 * h, 0), (2 * h, H), (0, H)], [[(X(u), z) for u, z in q] for q in o], .3, ROT)
        for q in o: u0, u1 = X(min(p[0] for p in q)) - h, X(max(p[0] for p in q)) - h; glas(s, z0, z0 + H - 1.2, d - .32, h, max(2, round((u1 - u0) / 1.6)), (.7,), u0, u1)
        # Geländer: Wald und Dach
        for z, m in ((WA, 1.1), (DA, 1.05)):
            a = h if z == WA else h - .3; e = d - .1 if z == WA else d - .35
            B.stab((-a, e, z + m), (a, e, z + m), .03, 'tm', 5); [B.stab((x, e, z), (x, e, z + m), .02, 'tm', 4) for x in np.linspace(-a, a, 23)]
        # Tragwerk der oberen Glasgeschosse: Streben als umlaufende W-Reihe
        n = 6; q = 2 * (h - 1.6) / n
        for i in range(n):
            x0 = -h + 1.6 + q * i
            for z0_, z1_ in ((GB, GM - .3), (GM, DA - .55)): B.stab((x0 + q * .5, d - 1.6, z1_ + .1), (x0 + .15, d - 1.6, z0_ - .1), .17, 'ws', 8); B.stab((x0 + q * .5, d - 1.6, z1_ + .1), (x0 + q - .15, d - 1.6, z0_ - .1), .17, 'ws', 8)
        # Innere Schichten: Erdgeschoss Schrägstützen der „Dünen“, gelb Rundstützen, rot schräge Stützen
        for x0, x1 in ((-13.5, -9.5), (-5.6, -9.0), (-3.2, 1.4), (7.6, 11.6), (5.4, 1.8)): B.stab((x0, d - 2.2, .2), (x1, d - 2.2, E1 + .1), .3, 'ws', 10)
        for i in range(6): B.stab((-h + 1.7 + (2 * h - 3.4) * i / 5, d - 1.7, E1 + .5), (-h + 1.7 + (2 * h - 3.4) * i / 5, d - 1.7, E2 + .1), .22, 'ws', 10)
        for x0, x1 in ((-14.4, -14.1), (-9.6, -9.2), (.1, .2), (2.1, 3.0), (6.4, 5.9), (11.6, 10.9)): B.stab((x1, d - 1.8, E2 + .5), (x0, d - 1.8, E3 + 1.), .16, 'ws', 8)
        # ---- Außentreppen: jede Seite fällt nach rechts ----
        if not ost:
            y0, y1 = d + .15, d + 1.75
            def podest(a, b, z): B.kasten(a, y0, z - .16, b - a, y1 - y0, .16, 'tm', None, 'tm'); [(B.stab((a, y, z + 1.05), (b, y, z + 1.05), .03, 'tm', 5), [B.stab((x, y, z), (x, y, z + 1.05), .016, 'tm', 4) for x in np.arange(a, b + .01, .45)]) for y in (y1 - .04,)]
            def lauf(xa, za, xb, zb):
                n = max(3, round((za - zb) / .19)); dx, dz = (xb - xa) / n, (zb - za) / n
                for i in range(n): B.kasten(xa + dx * i, y0 + .06, za + dz * (i + 1) - .04, dx + .03, y1 - y0 - .12, .05, 'zugd', None, 'tm')
                for y in (y0, y1 - .08): B.f([(xa, y, za), (xb, y, zb), (xb, y, zb - .42), (xa, y, za - .42)], 'tm'); B.f([(xa, y + .08, za), (xa, y + .08, za - .42), (xb, y + .08, zb - .42), (xb, y + .08, zb)], 'tm'); B.f([(xa, y, za - .42), (xb, y, zb - .42), (xb, y + .08, zb - .42), (xa, y + .08, za - .42)], 'tm'); B.f([(xa, y, za), (xa, y + .08, za), (xb, y + .08, zb), (xb, y, zb)], 'tm'); B.stab((xa, y + .04, za + 1.05), (xb, y + .04, zb + 1.05), .03, 'tm', 5); [B.stab((xa + (xb - xa) * f, y + .04, za + (zb - za) * f), (xa + (xb - xa) * f, y + .04, za + (zb - za) * f + 1.05), .014, 'tm', 4) for f in np.linspace(0, 1, max(4, int((xb - xa) / .42)))]
            k = h / 16.5; T1 = [(-h - 1.4, -11.9 * k, 28.75), (-6.1, -3.3, 24.9), (9.2, 12.4, 18.2)]; T2 = [(-h - 1.75, -h + .2, WA + .02), (-6.1, -3.3, 10.75), (9.2, h + .1, 3.8)]
            for T in (T1, T2):
                for a, b, z in T: podest(a, b, z)
                for (a, b, z), (c, e, y) in zip(T, T[1:]): lauf(b, z, c, y)
            lauf(12.4, 18.2, h - .3, WA + .02); podest(h - .3, h + 1.75, WA + .02)
            for x, zt in ((-6.0, 25.), (1.2, 21.7), (8.6, 18.4)): B.stab((x, d + .15, WA - .4), (x, d - .3, DK + .2), .1, 'tm', 6)
            for x0, z in ((-h - 1.0, WA - .1), (h + 1., WA - .1)): B.stab((x0, d + 1.0, z), (x0 * .86, d - .3, z - 3.4), .07, 'tm', 5)
            if s == 'W': lauf(h + .1, 3.8, h + 6.6, .1)
    B.system()
    # ---- Waldgeschoss: schräge und senkrechte Betonstützen, Kern mit kleinen Fenstern ----
    fu = [(-15.5, -12.2), (-15.2, -2.6), (-15.4, 6.0), (-15.0, 12.8), (-5.4, -13.2), (4.6, -13.), (8.6, -6.2), (-6.8, 1.2), (-4.2, 12.9), (3.4, 13.0)]
    for i, (x, y) in enumerate(fu):
        a = i * 2.4; e = (2.1, 2.1, .3, 2.6, 1.9)[i % 5]; B.stab((x, y, WA - .1), (x + e * math.cos(a), y + e * math.sin(a), DK + .1), .36, 'ws', 14)
        if i % 5 != 2: B.stab((x + .5, y + .3, WA - .1), (x - e * .9 * math.cos(a), y - e * .9 * math.sin(a), DK + .1), .32, 'ws', 14)
        B.dreh(x + e * math.cos(a), y + e * math.sin(a), [(DK - .55, .4), (DK - .12, .85), (DK + .05, .85)], 'ws', 14)
    B.f([(CX - HX + .3, -HY + .3, WA + .03), (CX + HX - .3, -HY + .3, WA + .03), (CX + HX - .3, HY - .3, WA + .03), (CX - HX + .3, HY - .3, WA + .03)], 'be')
    k0, k1, l0, l1 = 1.2, 8.4, 2.6, 9.6       # innerer Kern durch alle Geschosse
    fk = [q for z in (18.2, 20.6, 23.) for x in (1.7, 2.7, 4.6, 5.6) for q in fen(x, z, .62, 1.15, 'r', 1, 1, 'dark', 'off')]
    B.wand((k0, l0), (k0, l1), .3, DA, BET, fk); B.wand((k0, l1), (k1, l1), .3, DA, BET, []); B.wand((k1, l0), (k0, l0), .3, DA, BET, []); B.wand((k1, l1), (k1, l0), .3, DA, BET, [])
    # ---- Erschließungskern im Osten ----
    x0, x1, y0, y1, H = 12.7, 19.4, -1.7, 16.5, 40.2
    lf = lambda L: [q for z in np.arange(2.2, 36, 3.55) for u in (L * .2, L * .5, L * .8) for q in fen(u, z, 1.1, 1.5, 'r', 1, 1, 'tm', 'off' if u != L * .5 else None)]
    B.wand((x1, y1), (x1, y0), 0, H, BET, lf(y1 - y0)); B.wand((x0, y1 + .03), (x1, y1 + .03), 0, H, BET, []); B.wand((x1, y0), (x0, y0), 0, H, BET, []); B.wand((x0, y0), (x0, y1), DA, H, BET, []); B.wand((x0 - .02, y0), (x0 - .02, y1), WA, DK, BET, fen(5, 17.3, 2.2, 2.5, 'r', 2, 1, 'tm', 'dim') + fen(12, 17.3, 2.2, 2.5, 'r', 2, 1, 'tm', 'dim')); B.f([(x0, y0, H - .4), (x1, y0, H - .4), (x1, y1, H - .4), (x0, y1, H - .4)], 'kie')
    for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))): B.leiste([(*a, H), (*b, H)], .4, .1, 'blei')
    # Dachaufbau
    B.kasten(k0 - .4, l0 + .4, DA, 6.5, 6., 2.9, 'ws', 'mem'); B.kasten(-9, -6, DA, 4, 2.2, 1.2, 'pln', 'mem'); B.kasten(-12, 6, DA, 3, 2.2, 1., 'pln', 'mem')
    # Eingang und Ziegelsockel im Norden
    B.system(CX, 0, pi / 2); B.kasten(-1.35, HX - .1, .3, 2.7, .14, 2.6, 'ws'); B.net.face([B.T(p) for p in ((-1.2, HX + .06, .35), (1.2, HX + .06, .35), (1.2, HX + .06, 2.75), (-1.2, HX + .06, 2.75))], 'wn', None, 1.6); B.leiste([(0, HX + .08, .35), (0, HX + .08, 2.75)], .08, .05, 'tm', (0, 1, 0))
    B.system(CX, 0, pi); B.loch((-HX, HY + .04), (HX, HY + .04), 0, [(0, 0), (2 * HX, 0), (2 * HX, 2.1), (0, 2.1)], [[(u - .5, .7), (u + .5, .7), (u + .5, 1.8), (u - .5, 1.8)] for u in np.arange(3, 31, 5.2)], .3, 'bk'); B.system()
