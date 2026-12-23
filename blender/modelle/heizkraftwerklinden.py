# Heizkraftwerk Linden („Drei warme Brüder“, 1961–63): Grundriss/Höhen LGLN, Gliederung nach Luftaufnahmen
from modell import *
BLICK = -.95; SATT = 2.05
def bau(B):
    BL, OR = 'fli', 'gb'; hw, y0, y1, ht = 6.7, -4., 26., 66.
    # ---- drei Kesselhäuser ----
    for i, cx in enumerate((-24.3, 11.5, 47.2)):
        def breit(L):
            t = [ges(62.4), auf(L / 2, 3.4, 18.6, 54., OR)]; t += [q for z in np.arange(5.4, 56., 3.) for q in lin([(L / 2 - 9.2, z), (L / 2 + 9.2, z)])]; t += [q for u in (L / 2 - 9.3, L / 2 + 9.3) for q in lin([(u, 3.4), (u, 57.4)])] + lin([(L / 2 - 9.3, 57.4), (L / 2 + 9.3, 57.4)])
            return t + [q for k in (-1, 1) for z in np.arange(4., 62., 3.1) for q in fen(L / 2 + k * 12.2, z, 1.1, 1.2, 'r', 1, 1, 'zugd', 'off' if z % 2 > .6 else 'hi')]
        def schmal(L): return [ges(62.4)] + [q for z in np.arange(4., 61., 3.1) for q in lam(L / 2, z, 1.5, 2.1, 'r')] + [q for u in (L / 2 - 1.2, L / 2 + 1.2) for q in lin([(u, 1.), (u, 62.)])] + [q for z in np.arange(3., 62., 4.) for q in lin([(.2, z), (L / 2 - 1.3, z)]) + lin([(L / 2 + 1.3, z), (L - .2, z)])] + tuer(L / 4, .1, 2.6, 3.4, 'r', 'zugd') + tuer(L * .75, .1, 2.6, 3.4, 'r', 'zugd')
        E = [(cx - hw, y1), (cx + hw, y1), (cx + hw, y0), (cx - hw, y0)]
        for j in range(4): B.wand(E[j], E[(j + 1) % 4], 0, ht, BL, [breit if j % 2 else schmal])
        attika(B, E, ht - .7, ht + .5, 'zugd', .2, .6); B.f([(*p, ht) for p in E], 'rf')
        for p, q in zip(E, E[1:] + E[:1]): B.leiste([(*p, ht + 1.5), (*q, ht + 1.5)], .06, .06, 'iron'); [B.stab((p[0] + (q[0] - p[0]) * k / 8, p[1] + (q[1] - p[1]) * k / 8, ht + .4), (p[0] + (q[0] - p[0]) * k / 8, p[1] + (q[1] - p[1]) * k / 8, ht + 1.5), .03, 'iron', 5) for k in range(8)]
        # Schornsteine: abgesetzte Stahlrohre auf ovalem Sockel
        c = 7.6; B.dreh(cx, 1.6, [(ht, 2.7), (ht + 11., 2.7), (ht + 11.2, 2.3)], 'zugd', 12); [B.dreh(cx + k, 1.6, [(ht + 11., .7), (ht + 13.6, .7), (ht + 13.7, .5)], 'zugd') for k in (-1., 1.)]
        r = 2.1 if i != 1 else 1.05; top = 120.6
        if i != 1:
            B.dreh(cx, c, [(ht, 2.9), (ht + 7., 2.9), (ht + 7.4, 2.5), (ht + 13.5, 2.5), (ht + 14., r), (top, r)], 'zugs'); B.dreh(cx, c, [(top - 5.4, r + .06), (top + .1, r + .06)], 'zugd'); B.dreh(cx, c, [(top + .12, r), (top + .1, .02)], 'dark'); [B.dreh(cx, c, [(z, r + .12), (z + .3, r + .12)], 'zugd') for z in np.arange(ht + 18, top - 6, 6.)]
        else: B.dreh(cx, 6.4, [(ht, 2.4), (ht + 9., 2.4), (ht + 9.6, 1.9), (ht + 17., 1.9), (ht + 17.4, r), (top, r)], 'zugs'); B.dreh(cx, 6.4, [(top - 9, r + .06), (top + .1, r + .06)], 'zugd'); [B.dreh(cx, 6.4, [(z, r + .1), (z + .25, r + .1)], 'zugd') for z in np.arange(ht + 20, top - 9, 5.)]
        yy = c if i != 1 else 6.4; B.stab((cx + r + .35, yy, ht + 14), (cx + r + .35, yy, top), .05, 'iron', 5)
        for z in (top - .4, 96.): [B.kasten(cx + (r + .2) * math.cos(a) - .22, yy + (r + .2) * math.sin(a) - .22, z, .44, .44, .44, 'nav-r') for a in (pi / 4, 3 * pi / 4, 5 * pi / 4, 7 * pi / 4)]
        for x, y, a, b, h in ((cx - 4., 17.4, 3., 3., 1.4), (cx + 1.6, 12.4, 2., 2., 2.2), (cx + .6, 20.6, 3.4, 3., 1.2)): B.kasten(x, y, ht, a, b, h, 'zugd')
        B.dreh(cx - 1., 14.6, [(ht, .8), (ht + 1.4, .8), (ht + 1.5, .5)], 'dark', 14)
    # ---- Maschinenhaus ----
    a, b = -73., 57.; zm = 24.
    halle = lambda i, L: [ges(1.), ges(zm - .8), *([q for z, h in ((3., 6.), (14.6, 6.4)) for k in range(int(L / 3.1)) for q in fen(L / int(L / 3.1) * (k + .5), z, 2.7, h, 'r', 3, 5, 'zugd')] if L > 40 else [q for k in range(int(L / 4.)) for q in fen(L / int(L / 4.) * (k + .5), 14.6, 3.2, 6., 'r', 3, 5, 'zugd')])]
    B.zug([(a, -1.), (b, -1.), (b, -26.6), (a, -26.6)], 0, zm, 'be', halle); B.f([(a, -1, zm), (b, -1, zm), (b, -26.6, zm), (a, -26.6, zm)], 'rf'); attika(B, [(a, -1.), (b, -1.), (b, -26.6), (a, -26.6)], zm - .35, zm + .5, 'zugd')
    for x in (-55., -20., 16.): [B.kasten(x + k * 3.4, -23.6, zm, 3., 1.8, .5, 'zugd', 'glh') for k in range(5)]
    for i in range(9): B.kasten(-66 + i * 13.4, -20 + (i * 5) % 9, zm, 1.6, 1.6, 1.2, 'zugd')
    Ek = [(b - .3, -.6), (b + 15., -.6), (b + 15., -26.), (b - .3, -26.)]; B.zug(Ek, 0, 20., OR, lambda i, L: [] if i == 3 else [ges(.8)] + [reihe(7 if L > 20 else 4, z, 2.5, 1.9, 'r', .8, nx=3, nz=2, r='ws') for z in ((12.9, 16.6) if i == 0 else (1.5, 5.3, 9.1, 12.9, 16.6))]); B.f([(*p, 20.) for p in Ek], 'rf'); attika(B, Ek, 19.6, 20.5, 'zugd')      # Bürobau
    # Zwischenbauten
    def zw(x0, x1, y, h, mat='be', glas=True): B.wand((x0, y), (x1, y), 0, h, mat, [ges(h - .5), *([reihe(max(1, int((x1 - x0) / 3.)), z, 2.6, 2.8, 'r', .4, nx=3, nz=3, r='zugd') for z in np.arange(3.6, h - 3.4, 4.)] if glas else []), *[q for u in np.arange(3., x1 - x0 - 1.5, 5.4) for q in tuer(u, .1, 3., 3.2, 'r', 'zugd')]]); B.f([(x0, y, h), (x1, y, h), (x1, -1, h), (x0, -1, h)], 'rf'); attika(B, [(x0, y), (x1, y), (x1, -1.3), (x0, -1.3)], h - .3, h + .45, 'zugd', .12, .45); [B.wand(p, q, 0, h, mat) for p, q in (((x1, y), (x1, -1.)), ((x0, -1.), (x0, y)))]
    zw(-17.6, 4.8, 18.4, 21.); zw(18.2, 40.5, 16.4, 18.); zw(-47., -31., 16.6, 15., OR); zw(-73., -47., 16.6, 9., OR); zw(53.8, 71.9, 16.6, 9., OR)
    for x in (-60., 27.): B.kasten(x, 6., 9. if x < 0 else 18., 9., 5., 3.4, 'zugs'); [B.stab((x + 1 + 2 * k, 6., 11. if x < 0 else 20), (x + 1 + 2 * k, -1., 13. if x < 0 else 21.4), .4, 'zugs') for k in range(4)]
    B.stab((-13., -2., 23.), (4., -2., 23.), .9, 'zugs', 10); B.stab((19., -2., 23.), (40., -2., 23.), .9, 'zugs', 10)
    for k in range(6): B.dreh(62 + (k % 3) * 3.4, 22 + (k // 3) * 3.6, [(0, 1.4), (7.4, 1.4), (8.4, .9), (8.7, .1)], 'ws')
def attika(B, P, z0, z1, mat, aus=.14, dick=.5):        # umlaufende Attika als geschlossener Körper: vorn, unten, oben und hinten zu
    G = sg.Polygon(P); A, I = G.buffer(aus, join_style=2), G.buffer(aus - dick, join_style=2); g = A.difference(I)
    for z, n in ((z1, 1), (z0, -1)): B.platte((0, 0, z), (1, 0, 0), (0, 1, 0), g, mat, 0., (0, 0, n))
    for r in (A.exterior, I.exterior): q = list(r.coords); [B.f([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], mat) for a, b in zip(q, q[1:])]
