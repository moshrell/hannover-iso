# Opernhaus (Laves, 1845–52): Sandstein, Altan mit Dichterfiguren, hoher Bühnen- und Saalbau; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -1.2
def versatz(pts, e, zu):       # Grundriss-Zug parallel nach außen (rechts der Laufrichtung Westen → Süden → Osten → Norden), Ecken auf Gehrung
    n = len(pts); r = []
    for i in range(n):
        N = []
        for a, b in ((i - 1, i), (i, i + 1)):
            if not zu and (a < 0 or b >= n): continue
            d = np.array(pts[b % n], float) - pts[a % n]; d /= np.linalg.norm(d); N.append(np.array([-d[1], d[0]]))
        m = N[0] if len(N) < 2 else (N[0] + N[1]) / (1 + N[0] @ N[1]); r.append(tuple(np.array(pts[i], float) + m * e))
    return r
def kranz(B, pts, prof, mat, zu=True, deckel=True):       # Gesims mit Gehrung: prof [(Ausladung, z)…] von unten nach oben; oben bis zur Wand geschlossen
    n = len(pts); R = [versatz(pts, e, zu) for e, z in prof]; k = n if zu else n - 1
    for (A, (_, za)), (C, (_, zb)) in zip(zip(R, prof), list(zip(R, prof))[1:]):
        for i in range(k): j = (i + 1) % n; B.f([(*A[i], za), (*A[j], za), (*C[j], zb), (*C[i], zb)], mat)
    if not zu:
        for i in (0, -1): B.f([(*r[i], z) for r, (_, z) in zip(R, prof)] + [(*pts[i], prof[-1][1])], mat)
def saeule_k(B, x, y, z0, z1, r, mat, ion=False, quer=False):       # kannelierte Säule: Plinthe, Wulst, Schaft mit 16 Kanneluren und Schwellung, Kapitell (dorisch oder ionisch mit Voluten)
    B.kasten(x - r * 1.35, y - r * 1.35, z0, r * 2.7, r * 2.7, r * .45, mat); B.dreh(x, y, [(z0 + r * .45, r * 1.3), (z0 + r * .7, r * 1.3), (z0 + r * .85, r * 1.1)], mat, 12); za, zb, n = z0 + r * .8, z1 - r * (1.05 if ion else .95), 16
    Z = [(za, 1.), (za + (zb - za) * .4, .98), (zb, .84)]; R = [[(x + r * f * q * math.cos(a), y + r * f * q * math.sin(a), z) for i in range(n) for a, q in ((2 * pi * i / n, 1.), (2 * pi * (i + .3) / n, .91), (2 * pi * (i + .7) / n, .91))] for z, f in Z]
    for A, C in zip(R, R[1:]):
        for i in range(3 * n): j = (i + 1) % (3 * n); B.f([A[i], A[j], C[j], C[i]], mat)
    B.dreh(x, y, [(zb - .02, r * .86), (zb + r * .15, r * .92), (zb + r * .2, r * .86), (zb + r * .5, r * (1.05 if ion else 1.3)), (z1 - r * .3, r * (1.05 if ion else 1.36))], mat, 12); B.kasten(x - r * 1.4, y - r * 1.4, z1 - r * .34, r * 2.8, r * 2.8, r * .36, mat)
    if ion:
        for k in (-1, 1): c = (0, k * r * 1.12) if quer else (k * r * 1.12, 0); e = (r * 1.1, 0) if quer else (0, r * 1.1); B.stab((x + c[0] - e[0], y + c[1] - e[1], z1 - r * .72), (x + c[0] + e[0], y + c[1] + e[1], z1 - r * .72), r * .38, mat, 10); [B.f([(x + c[0] + v * e[0] + (0 if quer else r * .38 * math.cos(a)), y + c[1] + v * e[1] + (r * .38 * math.cos(a) if quer else 0), z1 - r * .72 + r * .38 * math.sin(a)) for a in np.linspace(0, 2 * pi, 11)[:-1]], mat) for v in (-1, 1)]
def bogenloch(c, r, z0, zs, n=14): return [(c - r, z0)] + [(c - r * math.cos(a), zs + r * math.sin(a)) for a in np.linspace(0, pi, n + 1)] + [(c + r, z0)]
def vase(B, x, y, z, h, mat): B.dreh(x, y, [(z, h * .2), (z + h * .08, h * .2), (z + h * .14, h * .09), (z + h * .28, h * .08), (z + h * .38, h * .2), (z + h * .55, h * .36), (z + h * .78, h * .37), (z + h * .84, h * .33), (z + h * .92, h * .42), (z + h, h * .44), (z + h, h * .34), (z + h * .85, .02)], mat, 14)
def silhouette(B, x, y, z, P, d, mat, u=(1, 0)):       # flache Plastik aus Umriss: Mitte (x, y), Fuß z, Dicke d, Richtung u
    u = np.array(u, float); m = np.array([-u[1], u[0]]); c = np.array([x, y]) + m * d / 2; B.loch(c - u * 5, c + u * 5, z, [(5 + a, b) for a, b in P], [], d, mat)
def leuchter(B, x, y, z):       # gusseiserner Kandelaber mit drei Laternen
    G = 'patd'; B.dreh(x, y, [(z, .42), (z + .12, .42), (z + .2, .3), (z + .5, .2), (z + .62, .26), (z + .75, .14), (z + 1.1, .11), (z + 1.2, .15), (z + 1.3, .08), (z + 3.1, .06), (z + 3.2, .13), (z + 3.35, .07), (z + 4.1, .05)], G, 10)
    for i in range(3): a = 2 * pi * i / 3 + .5; c, q = x + .75 * math.cos(a), y + .75 * math.sin(a); B.leiste([(x, y, z + 3.25), (x + .4 * math.cos(a), y + .4 * math.sin(a), z + 3.1), (c, q, z + 3.4)], .07, .07, G); B.dreh(c, q, [(z + 3.38, .12), (z + 3.45, .16)], G, 8); B.dreh(c, q, [(z + 3.45, .15), (z + 3.75, .27), (z + 3.95, .27)], 'lant', 8); B.dreh(c, q, [(z + 3.93, .32), (z + 4.05, .24), (z + 4.2, .08), (z + 4.35, .02)], G, 8)
def kern(B, x0, x1, y0, y1, z0, z1):       # lichtdichter Kern hinter den Fenstern: sonst leuchten ihre Rückseiten die Wände von innen an und das Einbrennen hält die Innenseite für außen (dunkle Felder)
    Q = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]
    for i in range(4): a, b = Q[i], Q[(i + 1) % 4]; B.net.face([B.T(p) for p in ((*a, z0), (*b, z0), (*b, z1), (*a, z1))], 'dark')
    for z in (z0, z1): B.net.face([B.T((*p, z)) for p in Q], 'dark')
def bau(B):
    D, H, P, K = 'sg', 'st', 'pls', 'cu'
    def zahn(pts, z, n, mat=H, a=.62, h=.32, t=.42):       # Zahnschnitt/Konsolen unter dem Hauptgesims
        for p, q in zip(pts, pts[1:]):
            L = math.dist(p, q); k = max(1, round(L / a)); u = (np.array(q) - p) / L; m = np.array([-u[1], u[0]])
            for i in range(k): c = np.array(p) + u * L * (i + .5) / k; e = u * a * .24; B.prisma([tuple(c - e), tuple(c + e), tuple(c + e + m * t), tuple(c - e + m * t)], z, z + h, mat)
    def sims(pts, z, mat=H, a=.75, t=.42):       # Hauptgesims über den Konsolen, auf Gehrung, nach hinten geschlossen
        z0 = z - .3; kranz(B, pts, [(0, z0), (t + .12, z0), (t + .12, z0 + .14), (a, z0 + .38), (a, z0 + .66), (a - .1, z0 + .78), (-.7, z0 + .86), (-.7, z0)], mat, False)
    def rund(u, z, w, h, k=.42): return bogen(u, z, w, h, .22) + bogen(u, z, w, h, k + .1) + auf(u - w / 2 - k / 2 - .05, z + h - w / 2 - .3, k + .2, .28, H) + auf(u + w / 2 + k / 2 + .05, z + h - w / 2 - .3, k + .2, .28, H)
    def flug(n, z1=19.):          # Flügelwand: gequadertes EG mit Rundbögen, OG mit Fenster und Lünette
        def f(L):
            e = (L - 1.6) / n; t = fugen((1.9, 2.9, 3.9, 4.9, 5.9), L, [(.8 + e * (i + .5), min(2.3, e * .5) + 1.1) for i in range(n)]) + [ges(.9), ges(8.7), ges(9.6), ges(14.9), ges(z1 - 1.5)]
            for i in range(n):
                u = .8 + e * (i + .5); w = min(2.3, e * .5); t += [*fen(u, 1.1, w, 3.7, 'r', 3, 4, 'dark'), *fen(u, 4.8, w, w / 2, 'b', 4, 1, 'dark'), *rund(u, 1.1, w, 3.7 + w / 2)]
                t += [*fen(u, 10.4, w * .9, 4., 'r', 3, 4, 'dark'), *fen(u, 14.75, w * .9, w * .45, 'b', 4, 1, 'dark'), *rund(u, 10.4, w * .9, 4.35 + w * .45), auf(u, 10., w * 1.35, .28, H)]
            return t
        return f
    x0, x1, y0, y1, X = -42., 42., -31., 25.4, 15.6; zt = 19.
    pw = [(x0, y0), (x0, y1), (-X, y1)]; pe = [(X, y1), (x1, y1), (x1, y0)]
    B.wand((x0, y0), (x0, y1), 0, zt, D, [flug(9)]); B.wand((x0, y1), (-X, y1), 0, zt, D, [flug(4)]); B.wand((X, y1), (x1, y1), 0, zt, D, [flug(4)]); B.wand((x1, y1), (x1, y0), 0, zt, D, [flug(9)]); B.wand((x1, y0), (X, y0), 0, zt, D, [flug(4)]); B.wand((-X, y0), (x0, y0), 0, zt, D, [flug(4)])
    # Mittelrisalit mit Vorhalle an den Längsseiten
    for s in (1, -1):
        xx = x1 if s > 0 else x0; xv = xx + s * 2.2; F = lambda v, e: (xv + s * e, -2.8 - s * v); L = 8.8       # v = quer (von links), e = nach außen
        q = [(xx, 1.6), (xv, 1.6), (xv, -7.2), (xx, -7.2)]; q = q if s > 0 else q[::-1]; [B.wand(q[a], q[a + 1], 0, 8.4, D, [ges(.9)]) for a in (0, 2)]
        B.loch(F(-L / 2, 0), F(L / 2, 0), 0, [(0, 0), (L, 0), (L, 8.4), (0, 8.4)], [bogenloch(L / 2, 1.55, -.3, 4.9)], 1.1, D); B.wand(F(-2.2, -1.05), F(2.2, -1.05), 0, 7., H, [lambda l: [*auf(l / 2, .5, 2.3, 3.9, 'holz'), *[a for k in (-.57, .57) for z, h in ((.75, 1.), (2., 2.1)) for a in auf(l / 2 + k, z, .8, h, 'holz')], *fen(l / 2, 4.85, 2.3, 1.15, 'b', 4, 1, 'dark', 'hi')]]); B.kasten(min(xx, xv) - .0, -4.6, 0, 2.2, 3.6, .48, H)
        B.leiste([(*F(-1.75 * math.cos(a), 0), 4.9 + 1.75 * math.sin(a)) for a in np.linspace(0, pi, 15)], .34, .1, H, (s, 0, 0))
        for v in (-3.55, -2.35, 2.35, 3.55): c = F(v, .06); B.kasten(c[0] - .16, c[1] - .32, .0, .32, .64, 7.3, H); B.kasten(c[0] - .24, c[1] - .4, 7.0, .48, .8, .4, H); B.kasten(c[0] - .22, c[1] - .38, 0, .44, .76, .95, H)
        for i in range(3): e = .35 * (3 - i); B.kasten(min(xv - s * .3, xv + s * e), -4.9 - .3 * (3 - i) + .3, 0, .3 + e, 4.2 + .6 * (2 - i), .16 * (i + 1), H)
        kranz(B, q, [(0, 7.35), (.28, 7.4), (.28, 8.2), (.4, 8.3), (.4, 8.42), (.75, 8.66), (.75, 8.9), (.65, 9.), (-1.1, 9.15)], H, False); B.f([(*p, 9.05) for p in q], K)
    for p in (pw, pe, [(x1, y0), (X, y0)], [(-X, y0), (x0, y0)]): zahn(p, zt - .75, 0); sims(p, zt - .15)
    # Dächer der Flügel: Kupferschräge außen, flache Mitte, Höfe
    for s in (1, -1):
        F = lambda x, y, z: (s * x, y, z); q = [F(X, y1 + .5, zt + .3), F(42.5, y1 + .5, zt + .3), F(42.5, y0 - .5, zt + .3), F(X, y0 - .5, zt + .3)]; r = [F(X, y1 - 6, 21.7), F(36., y1 - 6, 21.7), F(36., y0 + 6, 21.7), F(X, y0 + 6, 21.7)]
        for i in range(3): f = [q[i], q[i + 1], r[i + 1], r[i]]; B.f(f if s > 0 else f[::-1], K)
        for i in (1, 2): B.leiste([q[i], r[i]], .3, .12, K, (s, .5 if i == 1 else -.5, 1))
        h = [(24., -4., 32., 4., 10.)] if s > 0 else [(-34., -22., -26., -11.6, 16.), (-33.4, -4.4, -26.6, 4., 10.)]; G = sg.box(min(X * s, 36 * s), y0 + 6, max(X * s, 36 * s), y1 - 6)
        for a, b, c, d, zz in h: G = G.difference(sg.box(a, b, c, d)); B.zug([(a, b), (c, b), (c, d), (a, d)], zz, 21.7, P, lambda i, L: [t for z in ((11.5, 16.5) if zz < 12 else (17.6,)) for t in reihe(3, z, 1.2, 2.4, nx=2)(L)]); B.f([(a, b, zz), (c, b, zz), (c, d, zz), (a, d, zz)], 'court')
        for V, T, _ in felder(G): [B.f([(*V[i], 21.7) for i in t], 'rf') for t in T]
        for i in range(5): B.kasten(s * (19 + (i * 7) % 11) - 1, -24 + i * 8.7, 21.7, 2.2, 1.6, 1.1, 'zugd')
        B.kasten(s * 20 - .4, 6, 21.7, .8, 11., .9, 'zugd')
    # ---- Vorderer Trakt (Foyer): tiefe Rundbogentore, darüber Bogenfenster zwischen ionischen Säulen ----
    y2 = 34.2; zf = 18.4; AX = [-10.8, -5.4, 0, 5.4, 10.8]; z0 = .9; SX = (-15.05, -13.55, -8.1, -2.7, 2.7, 8.1, 13.55, 15.05)
    for a, b, us, S in (((-X, y2), (X, y2), [v + X for v in AX], [v + X for v in SX]), ((-X, y1), (-X, y2), [4.4], [1., 2.3, 6.6, 7.9]), ((X, y2), (X, y1), [4.4], [.9, 2.2, 6.5, 7.8])):
        L = math.dist(a, b); a, b = np.array(a), np.array(b); u = (b - a) / L; m = np.array([-u[1], u[0]]); Pk = lambda v, e, z: (*(a + u * v + m * e), z); n3 = (*m, 0); tief = .75
        B.loch(a, b, 0, [(0, 0), (L, 0), (L, zf), (0, zf)], [h for v in us for h in (bogenloch(v, 1.62, z0, 5.25), bogenloch(v, 1.42, 10.3, 14.1))], tief, D)
        B.wand(Pk(tief - .05, -tief + .04, 0)[:2],Pk(L - tief + .05, -tief + .04, 0)[:2], 0, zf - .3, H, [lambda l: [q for v in us for w in [v - tief + .05] for q in [*fen(w, 1., 2.7, 4.1, 'r', 4, 4, 'dark', 'hi'), *fen(w, 5.25, 2.7, 1.35, 'b', 4, 1, 'dark', 'hi'), *fen(w, 10.4, 2.36, 3.55, 'r', 4, 4, 'dark', 'hi'), *fen(w, 14.1, 2.36, 1.18, 'b', 4, 1, 'dark', 'hi')]]])
        for v in us:
            for rr, zs in ((1.62, 5.25), (1.42, 14.1)): [B.leiste([Pk(v - (rr + e) * math.cos(t), 0, zs + (rr + e) * math.sin(t)) for t in np.linspace(0, pi, 17)], w, h, H, n3) for e, w, h in ((.17, .3, .1), (.42, .16, .16))]
            B.leiste([Pk(v - 1.75, 0, 10.18),Pk(v + 1.75, 0, 10.18)], .22, .16, H, n3)
        g = [0.] + [x for v in us for x in (v - 1, v + 1)] + [L]
        for i, (p, q) in enumerate(zip(g[::2], g[1::2])):       # Kämpfer zwischen den Bögen
            for rr, zs in ((1.62, 5.25), (1.42, 14.1)): e, f = p + (rr - 1 if i else 0), q - (rr - 1 if i < len(us) else 0); [B.leiste([Pk(e, 0, z),Pk(f, 0, z)], w, h, H, n3) for z, w, h in ((zs - .1, .16, .18), (zs - .3, .12, .1))]
        for v in S:       # Pilaster im Erdgeschoss, Säulen oben
            c = a + u * v; w = (c - u * .42 - m * .1, c + u * .42 - m * .1, c + u * .42 + m * .2, c - u * .42 + m * .2); B.prisma([tuple(x) for x in w], z0, 7.5, H); [B.prisma([tuple(c + (np.array(x) - c) * k) for x in w], z, z + h, H) for z, h, k in ((z0, .4, 1.25), (6.95, .3, 1.2))]
            saeule_k(B, *(c + m * .5), 9.62, 17.05, .42, H, True, abs(u[1]) > .5); w = (c - u * .4 - m * .1, c + u * .4 - m * .1, c + u * .4 + m * .1, c - u * .4 + m * .1); B.prisma([tuple(x) for x in w], 9.62, 17.05, H)
    k = [(-X, y1), (-X, y2), (X, y2), (X, y1)]; ka = versatz(k, 1., False); ka[0] = (-X - 1., y1); ka[3] = (X + 1., y1)
    kranz(B, k, [(0, 8.55), (.9, 8.6), (1.02, 8.8), (1.02, 9.5), (.95, 9.62), (0, 9.63)], H, False); kranz(B, k, [(0, 17.05), (.95, 17.05), (.95, 17.35), (1., 17.4), (1., 18.4), (0, 18.4)], H, False)
    zahn(ka, 17.78, 0, a=.9, h=.5, t=.5); sims(ka, 18.56, t=.5); B.f([(*p, 18.98) for p in ka], K)
    kb = versatz(k, .75, False); kb[0] = (-X - .75, y1); kb[3] = (X + .75, y1); B.balustrade(kb, 19.05, 1.15, H, .42, False)
    for x, y in [(v, y2 + .75) for v in (-X - .75, -14., -8.1, -2.7, 2.7, 8.1, 14., X + .75)] + [(s * (X + .75), y) for s in (1, -1) for y in (y2 - .85, y1 + 1.6)]: B.kasten(x - .42, y - .42, 19., .84, .84, 1.4, H); B.kasten(x - .5, y - .5, 20.3, 1., 1., .16, H); vase(B, x, y, 20.45, 1.35, 'dh')
    # ---- Altan: dorische Säulenhalle auf Terrasse, zwölf Dichter und Musiker ----
    ya = 42.4; cz = 7.4; V = [(-X - .7, y2), (-X - .7, ya), (X + .7, ya), (X + .7, y2)]; cx = X - .2
    for x in (-cx, -13.9, -8.1, -2.7, 2.7, 8.1, 13.9, cx): saeule_k(B, x, ya - .75, z0, cz, .56, H)
    for s in (1, -1): [saeule_k(B, s * cx, y, z0, cz, .56, H) for y in (ya - 2.35, y2 + 1.05)]
    B.zug(V, cz, 8.5, H, lambda i, L: [ges(cz + .32)], False); B.f([(*p, cz) for p in V], H);
    kranz(B, V, [(0, 8.2), (.14, 8.24), (.14, 8.36), (.5, 8.56), (.5, 8.78), (.42, 8.88), (-.8, 8.95), (-.8, 8.6)], H, False); B.f([(*p, 8.86) for p in V], 'pave')
    [B.kasten(min(s * (X - .1), s * (X + .7)), y2 - .12, cz, .8, .2, 1.5, H) for s in (1, -1)]
    for x, y, n in [(x, ya - .55, (0, 1)) for x in (-15.75, -14.2, -8.1, -2.7, 2.7, 8.1, 14.2, 15.75)] + [(s * 15.75, y, (s, 0)) for s in (1, -1) for y in (ya - 2.1, y2 + 2.6)]: B.kasten(x - .4, y - .4, 8.8, .8, .8, .5, H); plastik(B, 'figur', x, y, 9.3, 2.35, n, 'dh')
    for x in AX: B.dreh(x, 38.4, [(5.7, .1), (5.8, .3), (6.5, .36), (6.6, .12)], 'clock', 8); B.stab((x, 38.4, 6.55), (x, 38.4, 7.4), .03, 'iron')
    B.kasten(-X - 1.6, y1 + .5, 0, 2 * X + 3.2, 44.2 - y1 - .5, z0, H, 'pave'); [B.kasten(-12.2, 44.1, 0, 24.4, .1 + .34 * (i + 1), z0 - .15 * (i + 1), H) for i in range(5)]
    for s in (1, -1):
        c = s * 14.2; B.kasten(c - 2.1, 44.1, 0, 4.2, 3.1, z0 - .06, H); [B.kasten(c - 1.3 + .3 * i, 44.4 + .3 * i, .8, 2.6 - .6 * i, 2.6 - .6 * i, .2 + .18 * i, H) for i in range(3)]; leuchter(B, c, 45.7, 1.36)
        [B.kasten(min(s * (X + 1.5), s * (X + 1.6 + .34 * (i + 1))), 36.2, 0, .1 + .34 * (i + 1), 5., z0 - .15 * (i + 1), H) for i in range(5)]       # Seitentreppen
    # ---- Rückseite ----
    q = [(X, y0), (X, -40.4), (-X, -40.4), (-X, y0)]; B.zug(q, 0, 19.6, D, lambda i, L: flug(5 if L > 20 else 2, 19.6)(L), False); zahn(q, 18.9, 0); sims(q, 19.5); B.f([(*p, 19.8) for p in q], K); B.kasten(-30, -37.6, 0, 14.4, 6.6, 8., D, 'rf')
    # ---- Hoher Saal- und Bühnenbau ----
    zh, zr = 30.4, 35.6
    def hoch(n): return lambda L: [ges(21.8), ges(29.)] + [t for i in range(n) for u in [1.6 + (L - 3.2) * (i + .5) / n] for t in [*fen(u, 22.9, 2.2, 4.6, 'b', 3, 5, 'dark'), *rund(u, 22.9, 2.2, 4.6, .35), auf(u - (L - 3.2) / n / 2, 21.9, .5, 7., 'pl')]]
    B.wand((X, y1), (X, y0), 19., zh, P, [hoch(11)]); B.wand((-X, y0), (-X, y1), 19., zh, P, [hoch(11)]); E = [(X, y1), (X, y0)], [(-X, y0), (-X, y1)]
    for s, y in ((1, y1), (-1, y0)):
        a, b = ((-X, y), (X, y)) if s > 0 else ((X, y), (-X, y)); L = 2 * X; B.giebel(a, b, 18.6, zh, zr, P, [ges(21.8), ges(28.25), *[t for v in AX for t in [*fen(v + X, 22.6, 2.4, 4.8, 'b', 4, 5, 'dark'), *rund(v + X, 22.6, 2.4, 4.8, .4)]], *lin([(1.6, zh + .5), (X, zr - 1.0), (L - 1.6, zh + .5)], True)])
        n = (0, s, 0); zahn([a, b], zh - .75, 0, a=.8, h=.4, t=.55); B.leiste([(*a, zh - .1), (*b, zh - .1)], .5, .8, H, n); B.leiste([(-X - .7, y - s * .1, zh + .05), (0, y - s * .1, zr + .3), (X + .7, y - s * .1, zh + .05)], .85, .95, H, n); B.leiste([(-X - .42, y + s * .4, zh + .63), (0, y + s * .4, zr + .8), (X + .42, y + s * .4, zh + .63)], .9, .1, K)
        for x in (-X, X):       # Palmetten auf den Giebelecken
            e = np.sign(x); B.kasten(min(x - e * .6, x + e * .77), min(y - s * .6, y + s * .52), zh - .36, 1.37, 1.12, .7, H)       # Eckstück: hier stoßen Giebel- und Traufgesims zusammen, sonst sieht man ins Hohle
            pal = [(-.75, 0), (.75, 0), (.95, .3), (.75, .55), (.85, .95), (.55, 1.1), (.45, 1.5), (.15, 1.55), (0, 1.95), (-.15, 1.55), (-.45, 1.5), (-.55, 1.1), (-.85, .95), (-.75, .55), (-.95, .3)]
            B.kasten(x + e * .1 - .7, y + s * .1 - .7, zh + .3, 1.4, 1.4, .75, H); silhouette(B, x + e * .1, y + s * .45, zh + 1., pal, .3, 'dh'); silhouette(B, x + e * .45, y + s * .1, zh + 1., pal, .3, 'dh', (0, 1))
        # Lyra zwischen zwei Greifen
        yy = y - s * .2; B.kasten(-3.1, yy - .5, zr + .3, 6.2, 1., .85, K); B.kasten(-.7, yy - .4, zr + 1.1, 1.4, .8, .4, K)
        for k in (-1, 1):
            A = [(.12, 1.5), (.5, 1.75), (.78, 2.2), (.7, 2.7), (.5, 3.1), (.62, 3.55), (.85, 3.75)]; [B.stab((k * p[0], yy, zr + p[1]), (k * q[0], yy, zr + q[1]), .1, K, 8) for p, q in zip(A, A[1:])]
            g = [(-.55, 0), (1.35, 0), (1.5, .25), (1.25, .75), (1.1, 1.), (1.5, 1.35), (2.1, 1.9), (2.15, 2.3), (1.5, 2.1), (.75, 1.65), (.35, 1.45), (.3, 1.75), (.12, 2.05), (-.2, 2.15), (-.62, 1.85), (-.4, 1.7), (-.32, 1.4), (-.42, .95), (-.35, .5), (-.6, .15)]; silhouette(B, k * 1.55, yy, zr + 1.12, [(k * a_, b_) for a_, b_ in g], .42, K)
        B.stab((-.7, yy, zr + 3.4), (.7, yy, zr + 3.4), .08, K, 8); [B.stab((k * .2, yy, zr + 1.45), (k * .2, yy, zr + 3.4), .03, K, 6) for k in (-1, 0, 1)]
    B.schrift((0, y1, 28.95), (0, 1), .5, 'ERNESTUS·AUGUSTUS·I·REX·CONDIDIT·ARTI·ET·MUSIS·MDCCCXXXXV')
    for p in E: zahn(p, zh - .75, 0, a=.8, h=.4, t=.55); sims(p, zh - .15, a=.8, t=.55)
    for s in (1, -1): f = [(s * (X + .9), y1 + .6, zh + .4), (s * (X + .9), y0 - .6, zh + .4), (0, y0 - .6, zr + .75), (0, y1 + .6, zr + .75)]; B.f(f if s > 0 else f[::-1], K); [B.leiste([(s * (X + .8), y, zh + .5), (0, y, zr + .8)], .1, .08, K, (s * .3, 0, 1)) for y in np.arange(y0 + 1.5, y1, 2.4)]
    B.leiste([(0, y0 - .6, zr + .75), (0, y1 + .6, zr + .75)], .5, .16, K)
    for x, y, a, b in ((-7, -18, 4., 7.), (5, -14, 5., 3.), (-10, 10, 2.4, 2.4), (8, 14, 2.4, 2.4), (6, -26, 4., 2.)): z = zr - abs(x) / X * (zr - zh); B.kasten(x - a / 2, y - b / 2, z - .8, a, b, 1.9, K)
    B.stab((0, y1 - .5, zr + 3), (0, y1 - .5, zr + 9), .06, 'ws')
    for q in [(-15, 15, -30.4, 24.8, 0.3, 30), (16.2, 23.4, -30.4, 24.8, 0.3, 18.6), (32.6, 41.4, -30.4, 24.8, 0.3, 18.6), (-41.4, -34.6, -30.4, 24.8, 0.3, 18.6), (-21.4, -16.2, -30.4, 24.8, 0.3, 18.6), (-14.4, 14.4, 25.9, 32.9, 0.3, 18), (-15, 15, -39.8, -31.4, 0.3, 19)]: kern(B, *q)
