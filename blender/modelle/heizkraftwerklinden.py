# Heizkraftwerk Linden („Drei warme Brüder“, 1961–63): Grundriss/Höhen LGLN; Gliederung und Licht nach Fotos (Wikimedia Commons: Linden_power_plant_Elisenstrasse_…_01 Tag, …_02 Abend, Heizkraftwerk_Linden_farbig_angestrahlt, Grünfläche_am_Heizkraftwerk_Linden) und Google Earth. −y = Ihme (Nordost)
from modell import *
BLICK = .42; SATT = 1.5      # SATT wirkt nur ohne Lichtplan; die Nachtfarben stehen in lichtplan/heizkraftwerklinden.py (gbh = Ziegelfelder, glm = Schmalseiten)
def bau(B):
    BL, OR, S, G = 'fli', 'gb', 'zugs', 'zugd'; hw, y0, y1, ht = 6.7, -4., 26., 66.
    def raster(a, b, z0, z1, nu, dz, mat=S, w=.09, h=.05, frei=()):       # Sprossennetz der Glashaut; frei = [(u0, u1, z1)…] ohne Sprossen (Ziegelfeld)
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; m = (-u[1], u[0], 0)
        for k in range(nu + 1):
            s = min(max(L * k / nu, .06), L - .06); zu = max([z for p, q, z in frei if p < s < q], default=z0); B.leiste([(*(a + u * s), zu), (*(a + u * s), z1)], w, h, mat, m)
        for z in np.arange(z0 + dz, z1 - .3, dz):
            t = [0.]; [t.extend((p, q)) for p, q, zz in sorted(frei) if z < zz]; t.append(L)
            for p, q in zip(t[::2], t[1::2]): B.leiste([(*(a + u * p), z), (*(a + u * q), z)], w, h * .8, mat, m)
    # ---- drei Kesselhäuser: Glashaut im Raster, auf den Breitseiten ein vorgesetztes Ziegelfeld und daneben der Schlitz des Treppenhauses ----
    for i, cx in enumerate((-24.3, 11.5, 47.2)):
        pa, pb, sa_, zp = 2.4 + 1.9, 21.4, 2.4, 57.4; E = [(cx - hw, y1), (cx + hw, y1), (cx + hw, y0), (cx - hw, y0)]
        for j in range(4):
            a, b = E[j], E[(j + 1) % 4]; L = math.dist(a, b)
            if j % 2 == 0: B.wand(a, b, 0, ht, 'glm'); raster(a, b, .3, ht - .7, 7, 2.55); continue
            U = lambda y: y1 - y if j == 1 else y - y0; u0, u1 = sorted((U(sa_), U(pb))); um = U((sa_ + pa) / 2); s = 1 if j == 1 else -1
            B.wand(a, b, 0, ht, BL, [auf(um, 2., 1.8, zp - 2.2, 'dark')] + [q for k in range(20) for q in fen(um, 3. + 2.7 * k, 1.05, 2.3, 'r', 1, 5, G, ('hi', '', 'hi', 'dim', 'off')[(k * 2 + i + j) % 5])]); raster(a, b, .3, ht - .7, 12, 2.55, frei=[(u0, u1, zp)])
            x = cx + s * hw; B.kasten(min(x - s * .2, x + s * 1.1), pa, 0, 1.3, pb - pa, zp, 'gbh', 'blei')
        attika(B, E, ht - .75, ht + .35, 'blei', .16, .5); B.f([(*p, ht) for p in E], 'rf')
        for p, q in zip(E, E[1:] + E[:1]):
            for z in (.95, 1.4): B.leiste([(*p, ht + z), (*q, ht + z)], .07, .06, S)
            k_ = 14 if p[0] == q[0] else 6; [B.stab((p[0] + (q[0] - p[0]) * k / k_, p[1] + (q[1] - p[1]) * k / k_, ht + .3), (p[0] + (q[0] - p[0]) * k / k_, p[1] + (q[1] - p[1]) * k / k_, ht + 1.4), .035, S, 5) for k in range(k_)]
        # ovale Haube mit schräg geschnittenem Rand, zur Ihme hin; Rand oben offen
        ey, ax, ay = 1.35, 2.85, 4.55; n = 40; W = np.linspace(0, 2 * pi, n + 1); P = lambda w, k=1.: (cx + ax * k * math.cos(w), ey + ay * k * math.sin(w)); zo = lambda w: ht + 10.1 - 1.35 * math.cos(w)
        for v, w in zip(W, W[1:]):
            V = [ht, ht + 3.6, ht + 7.2]; [B.net.face([B.T(q) for q in ((*P(v), a), (*P(w), a), (*P(w), b), (*P(v), b))], S, None, 0., False) for a, b in zip(V, V[1:])]
            B.net.face([B.T(q) for q in ((*P(v), V[-1]), (*P(w), V[-1]), (*P(w), zo(w)), (*P(v), zo(v)))], S, None, 0., False); B.f([(*P(v), zo(v)), (*P(w), zo(w)), (*P(w, .95), zo(w)), (*P(v, .95), zo(v))], S); B.f([(*P(v, .95), zo(v)), (*P(w, .95), zo(w)), (*P(w, .95), zo(w) - 1.4), (*P(v, .95), zo(v) - 1.4)], S); B.f([(*P(v, .95), zo(v) - 1.4), (*P(w, .95), zo(w) - 1.4), (cx, ey, ht + 8.7)], 'dark')
        for z in (3.6, 7.2): B.leiste([(*P(w, 1.002), ht + z) for w in W], .05, .02, G, (0, 0, 1))
        top = 120.6
        if i != 1:       # zwei Stahlschornsteine neben der Haube, mit Umgang am Fuß
            c, r = 8.15, 2.1; B.dreh(cx, c, [(ht, 1.95), (ht + 7.3, 1.95), (ht + 7.4, r), (ht + 25, r), (ht + 40, r), (top, r)], S); B.dreh(cx, c, [(top - 1.7, r + .02), (top - 1.65, r + .14), (top, r + .14), (top + .05, r - .1)], 'blei'); B.dreh(cx, c, [(top + .02, r - .05), (top - .1, .02)], 'dark')
            [B.dreh(cx, c, [(z - .06, r), (z - .04, r + .06), (z + .04, r + .06), (z + .06, r)], S) for z in np.arange(ht + 11, top - 3, 2.6)]
            B.dreh(cx, c, [(ht + 6.6, 1.9), (ht + 7., 2.9), (ht + 7.15, 2.95), (ht + 7.2, 2.1)], S, 20); [B.leiste([(cx + 2.9 * math.cos(w), c + 2.9 * math.sin(w), ht + 7.2 + v) for w in np.linspace(0, 2 * pi, 31)], .06, .06, S) for v in (.55, 1.1)]; [B.stab((cx + 2.9 * math.cos(w), c + 2.9 * math.sin(w), ht + 7.1), (cx + 2.9 * math.cos(w), c + 2.9 * math.sin(w), ht + 8.3), .035, S, 4) for w in np.linspace(0, 2 * pi, 17)[:-1]]
            B.stab((cx + 2.3, c, ht + 8.3), (cx + 2.3, c, top - 2), .06, S, 5)
        else:            # der mittlere: schlankes geripptes Rohr, steigt aus der Haube
            c, r = .6, .98; B.dreh(cx, c, [(ht + 8., r), (ht + 25, r), (ht + 40, r), (top, r)], S); [B.dreh(cx, c, [(z - .1, r), (z - .07, r + .08), (z + .07, r + .08), (z + .1, r)], G) for z in np.arange(ht + 10.6, top - 1.6, 1.45)]; B.dreh(cx, c, [(top - 1.3, r + .02), (top - 1.28, r + .1), (top, r + .1), (top + .03, r - .1)], 'blei'); B.dreh(cx, c, [(top + .01, r - .05), (top - .1, .02)], 'dark')
        for x, y, a, b, h in ((cx - 4., 17.4, 3., 3., 1.4), (cx + 1.6, 14.4, 2., 2., 2.2), (cx + .6, 20.6, 3.4, 3., 1.2)): B.kasten(x, y, ht, a, b, h, G)
        B.dreh(cx - 1., 15.6, [(ht, .8), (ht + 1.4, .8), (ht + 1.5, .5)], 'dark', 14)
    # ---- Maschinenhaus: Ziegelsockel zurückgesetzt, darüber geschlossene Plattenwand mit einem schmalen Fensterband ----
    a, b, ya, zm, zs = -73., 57., -26.6, 24., 3.9; HF = [(a, ya + 1.1), (b, ya + 1.1)]
    def platten(p, q, nv, luft=0., lit=None):
        L = math.dist(p, q); w = L / nv; t = [] if luft is None else [x for k in range(nv) for j in range(2) for x in fen(w * (k + .25 + .5 * j), 7.7, w / 2 - .34, 1.35, 'r', 3, 2, G, ('dim', 'dim', '', 'dim', 'off')[(k * 3 + j) % 5] if lit is None else lit)]
        B.wand(p, q, zs, zm, 'be', t); p, q = np.array(p), np.array(q); u = (q - p) / L; m = (-u[1], u[0], 0)
        for k in range(nv + 1): s = min(max(w * k, .05), L - .05); [B.leiste([(*(p + u * s), z0), (*(p + u * s), z1)], .08, .03, 'blei', m) for z0, z1 in ((zs + .1, 7.5), (9.25, zm - .5))]
        for z in (5.2, 6.4, 7.5, 9.25, *np.arange(10.55, zm - .8, 1.32)): B.leiste([(*p, z), (*q, z)], .05, .025, 'blei', m)
    platten((b, ya), (a, ya), 30); platten((a, ya), (a, -1.), 6); B.wand((a, -1.), (b, -1.), 0, zm, 'be'); B.wand((b, -1.), (b, ya), 0, zm, 'be')
    B.wand((b, ya + 1.1), (a + 1.1, ya + 1.1), 0, zs, OR); B.wand((a + 1.1, ya + 1.1), (a + 1.1, -1.), 0, zs, OR); B.f([(a, ya, zs), (b, ya, zs), (b, ya + 1.2, zs), (a, ya + 1.2, zs)], G); B.f([(a, ya + 1.15, zs), (a + 1.2, ya + 1.15, zs), (a + 1.2, -1., zs), (a, -1., zs)], G)
    for k in range(14): B.kasten(b - 6.2 - 9. * k, ya + .85, 3.3, .9, .3, .28, G, None, 'lant')       # Leuchten unter der Kante
    B.f([(a, -1, zm), (b, -1, zm), (b, ya, zm), (a, ya, zm)], 'rf'); attika(B, [(a, -1.), (b, -1.), (b, ya), (a, ya)], zm - .3, zm + .45, S)
    for i in range(9): B.kasten(-66 + i * 13.4, -20 + (i * 5) % 9, zm, 1.6, 1.6, 1.1, G)
    B.kasten(-70., -8., zm, 9., 5.5, 2.6, S); B.dreh(-66., -11.6, [(zm, 1.3), (zm + 2.4, 1.3), (zm + 2.8, .8), (zm + 2.85, .02)], S, 16)
    # ---- Bürobau am Südostende: zur Straße drei Fensterbänder über heller Plattenwand, zur Ihme Ziegel ----
    x1, x2, yb, zb = b - .3, b + 15., -26., 20.; Ek = [(x1, -.6), (x2, -.6), (x2, yb), (x1, yb)]; Lb = yb * -1 - .6; rei = (8.9, 12.3, 15.7)
    B.wand(Ek[0], Ek[1], 0, zb, OR, [reihe(4, z, 2.4, 1.7, 'r', 1.4, nx=2, nz=1, r=G) for z in rei[1:]])
    B.wand(Ek[1], Ek[2], 0, zb, OR, [auf(Lb / 2, .3, Lb - 2.2, 17.35, 'be')] + [q for r_, z in enumerate(rei) for k in range(9) for q in fen(1.1 + (Lb - 2.2) * (k + .5) / 9, z, 2.2, 1.75, 'r', 2, 1, G, ('off', 'off', 'dim', 'off', 'off', 'hi', 'off')[(k * 2 + r_ * 3) % 7])])
    for k in range(10): y = -.6 - 1.1 - (Lb - 2.2) * k / 9; B.leiste([(x2 + .05, y, .4), (x2 + .05, y, 8.7)], .08, .03, 'blei', (1, 0, 0))
    for z in (1.9, 3.6, 5.3, 7.): B.leiste([(x2 + .05, -1.8, z), (x2 + .05, yb + 1.2, z)], .08, .03, 'blei', (1, 0, 0))
    B.wand(Ek[2], Ek[3], 0, zb, OR, [q for r_, z in enumerate(rei) for k in range(4) for q in fen(7.4 + 1.85 * k, z, 1.75, 1.6, 'r', 1, 1, G, 'hi' if (r_, k) == (2, 0) else ('off', 'dim', 'off')[(k + r_) % 3])]); B.wand(Ek[3], Ek[0], 0, zb, OR)
    B.f([(*p, zb) for p in Ek], 'rf'); attika(B, Ek, zb - .35, zb + .45, 'mem')
    # Zwischenbauten
    def zw(x0, x1, y, h, mat='be', glas=True): B.wand((x0, y), (x1, y), 0, h, mat, [ges(h - .5), *([reihe(max(1, int((x1 - x0) / 3.)), z, 2.6, 2.8, 'r', .4, nx=3, nz=3, r=G) for z in np.arange(3.6, h - 3.4, 4.)] if glas else []), *[q for u in np.arange(3., x1 - x0 - 1.5, 5.4) for q in tuer(u, .1, 3., 3.2, 'r', G)]]); B.f([(x0, y, h), (x1, y, h), (x1, -1.1, h), (x0, -1.1, h)], 'rf'); attika(B, [(x0, y), (x1, y), (x1, -1.3), (x0, -1.3)], h - .3, h + .45, G, .12, .45); [B.wand(p, q, 0, h, mat) for p, q in (((x1, y), (x1, -1.1)), ((x0, -1.1), (x0, y)))]
    zw(-17.4, 4.6, 18.4, 21.); zw(18.4, 40.3, 16.4, 18.); zw(-46.9, -31.2, 16.6, 15., OR); zw(-72.8, -47., 16.8, 9., OR); zw(54.1, 71.7, 7.2, 17.4, OR)
    B.wand((54.2, 17.), (76., 17.), 0, 5.2, OR, [reihe(6, 1.4, 2.6, 2., 'r', .6, nx=2, nz=1, r=G)]); B.wand((76., 17.), (76., 6.9), 0, 5.2, OR, [reihe(3, 1.4, 2.4, 2., 'r', .6, nx=2, nz=1, r=G)]); B.wand((76., 6.9), (71.5, 6.9), 0, 5.2, OR); B.wand((54.2, 6.9), (54.2, 17.), 0, 5.2, OR); B.f([(54.2, 17., 5.2), (76., 17., 5.2), (76., 6.9, 5.2), (54.2, 6.9, 5.2)], 'rf'); attika(B, [(54.2, 17.), (76., 17.), (76., 6.9), (54.2, 6.9)], 4.9, 5.6, 'mem')
    for x, y, w_, d in ((57., 9., 4., 2.), (64., 11., 3., 3.)): B.kasten(x, y, 5.2, w_, d, 1.2, G)
    B.kasten(57.5, .8, 17.4, 5., 3., 1.6, S); B.kasten(65., 1.4, 17.4, 3., 3., 1.2, G)
    for x in (-60., 27.): h = 9. if x < 0 else 18.; B.kasten(x, 6., h, 9., 5., 3.4, S); [B.stab((x + 1 + 2 * k, 6.2, h + 2), (x + 1 + 2 * k, -.8, h + 2.8), .4, S) for k in range(4)]
    B.stab((-13., .2, 22.6), (3.6, .2, 22.6), .9, S, 10); B.stab((19.2, .2, 19.6), (39.6, .2, 19.6), .9, S, 10)
    for k in range(6): B.dreh(58 + (k % 6) * 3.1, 21.5, [(0, 1.35), (7.4, 1.35), (8.4, .9), (8.7, .1)], 'ws')
def attika(B, P, z0, z1, mat, aus=.14, dick=.5):        # umlaufende Attika als geschlossener Körper: vorn, unten, oben und hinten zu
    G = sg.Polygon(P); A, I = G.buffer(aus, join_style=2), G.buffer(aus - dick, join_style=2); g = A.difference(I)
    for z, n in ((z1, 1), (z0, -1)): B.platte((0, 0, z), (1, 0, 0), (0, 1, 0), g, mat, 0., (0, 0, n))
    for r in (A.exterior, I.exterior): q = list(r.coords); [B.f([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], mat) for a, b in zip(q, q[1:])]
