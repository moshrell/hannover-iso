# Döhrener Turm (1382, 1488 wiederhergestellt, Fachwerkgeschoss und Helm 1888), Hildesheimer Straße 194: Umriss OSM w174745877 = Außenmaß des achteckigen Fachwerkgeschosses (7,5 m), Schaft 6,6 m (innen 4 m + 2 × 1,3 m Mauer)
# Fotos (Wikimedia Commons, nur angesehen): Hannover_Döhrener_Turm_2006-09-17 (Westen: Tür, Inschriftstein), Döhrener_Turm_Hannover_IMG_2926 (Südsüdwest: Schlitze, Schornstein, Weinlaub rechts), 2020-10-19_…_01/_03 (Südost, von der Waldhausenstraße)
# Winkel t im Grundriss: 0 = Ostnordost, 45 = Südost (Gleis), 90 = Südsüdwest, 135 = West, 237 = Nord. Tür bei 175 (Nordwest). Höhen aus der Schaftbreite geschätzt
# Ohne Foto: Nord- und Nordostseite (t 190…340): schlichte Mauer, Fachwerk wie rundum; das Relief des Knappen (1888, Nordseite) ist nur aus dem Text bekannt und weggelassen
from modell import *
BLICK = 3.5
Z, GF, HO, ZT, ST = 'bk', 'rz2', 'holz', 'tl', 'dh'
RU, RO, ZS, ZA = 3.36, 3.27, 7.6, 11.45      # Halbmesser unten / oben, Höhe des Rücksprungs, Unterkante des Vorsprungs
def bau(B):
    P = lambda r, t, z=None: (r * math.cos(math.radians(t)), r * math.sin(math.radians(t))) + (() if z is None else (z,))
    # ---- Schaft: 32 Seiten, Schlitze der Wendeltreppe, Tür ----
    n = 32; e = 360 / n
    S = {116: ((9.75, .30, .72, 'b'), (8.55, .11, .42, 'r')), 106: ((6.45, .30, .66, 's'), (5.55, .11, .42, 'r')), 99: ((4.35, .17, .62, 'r'),), 27: ((9.6, .30, .66, 'b'), (8.3, .11, .42, 'r')), 8: ((6.3, .17, .62, 'r'),), 178: ((5.75, .11, .45, 'r'),)}
    H = {}
    for t, q in S.items(): H.setdefault(int(t // e), []).extend(q)
    def mauer(r, z0, z1):
        L = 2 * r * math.sin(math.pi / n)
        for i in range(n):
            t = [q for z, w, h, a in H.get(i, ()) if z0 < z < z1 for q in fen(L / 2, z, w, h, a, 1, 1, 'dark', 'off')]
            B.u0 = (n - i) * L; B.wand(P(r, (i + 1) * e), P(r, i * e), z0, z1, Z, t); B.u0 = 0.
    mauer(RU, 0, ZS); mauer(RO, ZS - .05, ZA + .3)
    q = [(ZS - .06, RU - .03), (ZS - .04, RU + .02), (ZS, RU + .02), (ZS + .06, RO - .05)]
    for (za, ra), (zo, ro) in zip(q, q[1:]): [B.f([P(ra, (i + 1) * e, za), P(ra, i * e, za), P(ro, i * e, zo), P(ro, (i + 1) * e, zo)], Z) for i in range(n)]
    # Sandsteinsockel, setzt an der Tür aus (Türschwelle davor)
    TU = 174.4; a0, a1 = TU + 15, TU + 345; k = 28; A = np.linspace(a0, a1, k + 1); r1 = RU + .07
    for a, b in zip(A, A[1:]): B.f([P(r1, b, 0), P(r1, a, 0), P(r1, a, .36), P(r1, b, .36)], ST); B.f([P(r1, b, .36), P(r1, a, .36), P(RU - .1, a, .44), P(RU - .1, b, .44)], ST)
    for a in (a0, a1): B.f([P(r1, a, 0), P(RU - .1, a, 0), P(RU - .1, a, .44), P(r1, a, .36)], ST)
    # Tür: Stichbogen aus Backstein, dunkle Brettertür, eingetiefte Wirkung durch vorstehendes Gewände
    c = np.array(P(1, TU)); u = np.array([-c[1], c[0]]); Q = lambda x, d, z: (*(c * d + u * x), z); N = (c[0], c[1], 0); d0 = RU + .02
    bo = [(.56, .14), (.56, 2.18)] + [(.56 * math.cos(w), 2.18 + .30 * math.sin(w)) for w in np.linspace(0, pi, 11)][1:-1] + [(-.56, 2.18), (-.56, .14)]
    ho = [(.71, 0), (.71, 2.2)] + [(.71 * math.cos(w), 2.2 + .44 * math.sin(w)) for w in np.linspace(0, pi, 11)][1:-1] + [(-.71, 2.2), (-.71, 0)]      # Türfeld folgt dem Bogen, seitlich in die Mauer geschlossen
    B.f([Q(x, d0, z) for x, z in ho], Z); [B.f([Q(p[0], d0, p[1]), Q(q[0], d0, q[1]), Q(q[0], RU - .4, q[1]), Q(p[0], RU - .4, p[1])], Z) for p, q in zip(ho, ho[1:])]
    B.f([Q(x, d0 + .02, z) for x, z in bo], 'holz')
    for x in (-.37, -.185, 0, .185, .37): B.leiste([Q(x, d0 + .021, .16), Q(x, d0 + .021, 2.2)], .022, .012, 'dark', N)
    for z in (.55, 1.85): B.leiste([Q(-.52, d0 + .034, z), Q(.36, d0 + .034, z)], .06, .014, 'iron', N)
    B.leiste([Q(.42, d0 + .034, 1.12), Q(.42, d0 + .034, 1.3)], .05, .05, 'iron', N)
    B.leiste([Q(x * 1.12, d0, z) for x, z in bo[:2]] + [Q(x * 1.12, d0, z + .07) for x, z in bo[2:-2]] + [Q(x * 1.12, d0, z) for x, z in bo[-2:]], .15, .07, 'bkb', N)
    B.prisma([tuple(c * q + u * x) for x, q in ((-.95, RU - .3), (.95, RU - .3), (.95, RU + .5), (-.95, RU + .5))], 0, .13, ST)
    # Inschriftstein von 1488 mit kleinem Wappen darüber
    B.prisma([tuple(c * q + u * x) for x, q in ((-.30, RU - .3), (.30, RU - .3), (.30, RU + .07), (-.30, RU + .07))], 3.62, 4.22, 'pls')
    for i in range(4): B.leiste([Q(-.23, RU + .07, 4.08 - .125 * i), Q(.23 - .05 * (i == 3), RU + .07, 4.08 - .125 * i)], .035, .012, 'dq', N)
    B.f([Q(x, RU + .05, z) for x, z in ((-.13, 4.52), (-.13, 4.38), (0, 4.29), (.13, 4.38), (.13, 4.52))], 'rot'); B.prisma([tuple(c * q + u * x) for x, q in ((-.17, RU - .3), (.17, RU - .3), (.17, RU + .03), (-.17, RU + .03))], 4.27, 4.56, 'pls')
    # ---- Vorsprung und Fachwerkgeschoss, Achteck mit den Flächen bei 0, 45, 90 … ----
    zb, zs, zt = 11.86, 12.72, 14.5; ap = 3.72
    B.dreh(0, 0, [(ZA - .02, 3.0), (ZA, 3.42), (ZA + .20, 3.46), (ZA + .21, 3.66), (zb - .02, 3.80), (zb + .16, 3.80), (zb + .17, 3.6)], HO, 8)
    f = 1 / math.cos(pi / 8); s = 2 * ap * math.tan(pi / 8)
    for i in range(8):
        t = 45 * i; c = np.array(P(1, t)); u = np.array([-c[1], c[0]]); N = (c[0], c[1], 0); Q = lambda x, d, z: (*(c * d + u * x), z); z0 = zb + .1
        B.wand(Q(s / 2, ap, 0)[:2], Q(-s / 2, ap, 0)[:2], z0, zt + .25, GF, fen(s / 2, zs + .10, .78, 1.22, 'r', 2, 3, 'ws', 'hi' if i in (1, 3, 4, 6) else 'off', .055))
        sen = lambda x, za, zo, w, h=.06: B.leiste([Q(x, ap, za), Q(x, ap, zo)], w, h, HO, N); wag = lambda z, xa, xb, w, h: B.leiste([Q(xa, ap, z), Q(xb, ap, z)], w, h, HO, N)
        for x in (-.52, .52): sen(x, z0, zt, .20)
        for k_ in (-1, 1): sen(k_ * (s / 2 - .09), z0, zt, .24, .075)
        wag(zs, -s / 2 + .02, s / 2 - .02, .17, .085); wag(zt - .06, -s / 2 + .02, s / 2 - .02, .24, .095); wag(zs + 1.40, -.44, .44, .12, .05)
        for x in (-.52, .52, -(s / 2 - .1), s / 2 - .1):      # Fußwinkelhölzer: dunkle Dreiecke unter der Brüstung
            for g in (-1, 1):
                if abs(x + g * .4) > s / 2 or (abs(x) > 1 and g * x > 0): continue
                w = .40 if abs(x) > 1 or g * x > 0 else .30; T = [(x + g * .08, zb + .17), (x + g * (w + .08), zb + .17), (x + g * .08, zs - .10)]; B.f([Q(p, ap + .045, z) for p, z in T], HO); B.f([Q(T[1][0], ap + .045, T[1][1]), Q(T[2][0], ap + .045, T[2][1]), Q(T[2][0], ap - .02, T[2][1]), Q(T[1][0], ap - .02, T[1][1])], HO)
        for k_ in (-1, 1):       # Ziermauerwerk: Zickzack in jedem zweiten Feld, sonst ein Kreuzzeichen aus dunklen Köpfen
            m = k_ * (s / 2 + .62 - .21) / 2; b = .26
            if (i + (k_ > 0)) % 2:
                for j in range(6): z = zs + .22 + .235 * j; B.leiste([Q(m - b, ap, z), Q(m - b / 2, ap, z + .13), Q(m, ap, z), Q(m + b / 2, ap, z + .13), Q(m + b, ap, z)], .03, .012, 'pls', N)
            else:
                for p, q in (((-.13, .62), (.13, .92)), ((.13, .62), (-.13, .92))): B.leiste([Q(m + p[0], ap, zs + p[1]), Q(m + q[0], ap, zs + q[1])], .07, .015 if p[0] < 0 else .022, 'bkb', N)
                B.leiste([Q(m, ap, zs + .55), Q(m, ap, zs + 1.0)], .06, .03, 'bkb', N)
    # ---- Helm: achtseitig, unten geschweift ausladend ----
    zz = 14.42; D = [(zz, 4.14), (zz + .42, 3.62), (zz + 1.06, 2.93), (zz + 2.25, 2.02), (zz + 3.6, 1.34), (zz + 4.6, .96), (zz + 5.4, .69), (zz + 5.95, .50), (zz + 6.33, .372)]      # Ziegel enden sichtbar unter dem Kupferkegel
    ec = lambda r, i, z: P(r * f, 22.5 + 45 * i, z)
    for i in range(8):
        for (za, ra), (zo, ro) in zip(D, D[1:]): B.f([ec(ra, i + 1, za), ec(ra, i, za), ec(ro, i, zo), ec(ro, i + 1, zo)][::-1], ZT)
        c = P(1, 22.5 + 45 * i); B.leiste([ec(r + .015, i, z) for z, r in D], .24, .07, 'zi', (c[0], c[1], .8))
        B.f([ec(4.14, i, zz), ec(4.14, i + 1, zz), ec(4.10, i + 1, zz - .10), ec(4.10, i, zz - .10)], HO); B.f([ec(4.10, i, zz - .10), ec(4.10, i + 1, zz - .10), ec(3.6, i + 1, zz - .02), ec(3.6, i, zz - .02)], HO)
    zk = zz + 6.7; B.dreh(0, 0, [(zk - .37, .30), (zk - .37, .50), (zk - .32, .50), (zk - .24, .40), (zk + .12, .25), (zk + .55, .13), (zk + 1.0, .055), (zk + 1.22, .05), (zk + 1.27, .10), (zk + 1.34, .10), (zk + 1.38, .05)], 'cu', 10)
    B.dreh(0, 0, [(zk + 1.37, .05), (zk + 1.47, .20), (zk + 1.56, .235), (zk + 1.64, .20), (zk + 1.71, .06), (zk + 1.73, .01)], 'iron', 12)
    # Schornstein auf der Südostseite des Helms mit Bleieinfassung
    t = 58; c = np.array(P(1, t)); u = np.array([-c[1], c[0]]); m = c * 2.42; q = lambda w: [tuple(m + c * a * w + u * b * w) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    B.prisma(q(.44), zz + .4, zz + 4.0, Z); B.prisma(q(.49), zz + 4.0, zz + 4.12, 'bkb'); B.prisma(q(.55), zz + 4.12, zz + 4.2, 'dark')
    # ---- Wilder Wein auf der Südost- und Ostseite: unregelmäßige Laubschicht, am Rand in die Mauer gezogen ----
    rn = np.random.default_rng(11); nt, nz = 62, 40; T = np.linspace(-52, 92, nt + 1); ZZ = np.linspace(-.05, 8.3, nz + 1); top = [0.] * (nt + 1)
    for j, t in enumerate(T): x = (t + 52) / 144; top[j] = 7.7 * min(1, (math.sin(pi * min(1, max(0, x * 1.02))) * 1.35)) ** .8 * (.9 + .12 * math.sin(t * .19) + .07 * math.sin(t * .53 + 1)) + rn.uniform(-.22, .22)
    V = []
    for j, t in enumerate(T):
        for z in ZZ: g = min(1., max(-1., (top[j] - z) * .75)); g = -1. if j in (0, nt) else g; r = (RU if z < ZS else RO) + (.05 + .10 * rn.random() if g > .45 else -.12 + .3 * max(0, g)) + (.13 if z < .5 and g > 0 else 0); V.append(B.T(P(r, t + rn.uniform(-.9, .9), z + (rn.uniform(-.06, .06) if 0 < z else 0))))
    F = [(j * (nz + 1) + a, (j + 1) * (nz + 1) + a, (j + 1) * (nz + 1) + a + 1, j * (nz + 1) + a + 1) for j in range(nt) for a in range(nz) if min(top[j], top[j + 1]) + 1.4 > ZZ[a]]
    B.net.grid([tuple(v) for v in V], [tuple(q) for q in F], 'grf', [(T[i // (nz + 1)] * .058, ZZ[i % (nz + 1)]) for i in range(len(V))], 0, False)
