# Klosterkirche und Kloster Marienwerder (Kirche um 1200, Restaurierung 1858–61 durch C. W. Hase; Konventsgebäude 1688–1724): Umrisse OSM w262386064 (Kirche), w722912770 (West-/Südflügel, Kreuzgang), w88823173 (zweigeschossiger Ostbau)
# Lage: −y = Norden, +x = Osten. Fotos (nur angesehen): Commons „Marienwerder Kloster vorne“ (Nordseite), „…Außenansicht-NW“ (Westgiebel, Turm), „…-O“ (Apsiden), „…-S“ (Hof, Kreuzgangdach), „1112 – Hannover – Marienwerder“ (von Süden);
# kloster-marienwerder.de: Titelbild (Süd- und Westflügel, Fachwerk, Gauben), Eingang Nr. 62 und Hof (Nordfront des Ostbaus). Höhen aus Bildmaßen über die OSM-Breiten geschätzt (Traufe 10, First 16, Kreuz rund 27 m)
# Ohne Foto: Südfront und Ostende des langen Ostbaus, Hofseiten von Süd- und Ostflügel, kleiner Anbau im Hof (alle nach Art der sichtbaren Seiten, schlicht)
from modell import *
from modell import _bo
KIRCHE = 0; BLICK = 2.25; RAHMEN = (-25, -19, 10.5, 25)
W, S, D, SL, PU, HO, GR = 'ws', 'sd', 'tl', 'sl', 'hrw', 'hex:4f1f19', 'dh'
XW, XE, YN, YS, ZT, ZF, YA = -41.6, -10.7, -24.75, -15.85, 10., 16., -20.3          # Langhaus und Chor
TX0, TX1, TN, TS, XA = -25.6, -16.4, -30.35, -10.5, -21.                          # Querhaus
def rf(u, z, w, h, lit=None, nx=3): lit = lit or 'hi'; return fen(u, z, w, h, 'b', nx, max(2, round(h / .75)), 'dark', lit, .045)
def sf(u, z, w, h, nx=2, nz=4, lit=None, k=.26): return auf(u, z - .2, w + 2 * k, h + .2 + k, S) + fen(u, z, w, h, 'r', nx, nz, 'ws', lit, .06)
def bpf(w, h, k=10): return [(-w / 2, 0)] + [(-w / 2 * math.cos(pi * i / k), h - w / 2 + w / 2 * math.sin(pi * i / k)) for i in range(k + 1)] + [(w / 2, 0)]
def portal(B, p, u, n, ringe, tw, th, mat):      # gestuftes Rundbogenportal in einer dunklen Nische: ringe [(e, Weite, Scheitel)…] von außen nach innen, Tür tw × th
    p, u, n = np.array(p, float), np.array(u, float), np.array(n, float); P = lambda x, e, z: (*(p + u * x + n * e), z)
    for (e0, w0, h0), (e1, w1, h1) in zip(ringe, ringe[1:]):
        A, C = bpf(w0, h0), bpf(w1, h1)
        for i in range(len(A) - 1): B.f([P(A[i][0], e0, A[i][1]), P(A[i + 1][0], e0, A[i + 1][1]), P(A[i + 1][0], e1, A[i + 1][1]), P(A[i][0], e1, A[i][1])], mat); B.f([P(A[i][0], e1, A[i][1]), P(A[i + 1][0], e1, A[i + 1][1]), P(C[i + 1][0], e1, C[i + 1][1]), P(C[i][0], e1, C[i][1])], mat)
    e, w, h = ringe[-1]; G = sg.Polygon(bpf(w, h)); T = sg.box(-tw / 2, -.1, tw / 2, th); N = (*n, 0); a = P(0, e - .05, 0)
    B.platte(a, (*u, 0), (0, 0, 1), G.difference(T), mat, 0., N); B.platte(P(0, e - .08, 0), (*u, 0), (0, 0, 1), T, 'holz', 0., N)
    B.leiste([P(*q) for q in [(x, e - .02, z) for x, z in bpf(w, h)]], .1, .1, mat, N); B.leiste([P(-w / 2, e - .04, th + .1), P(w / 2, e - .04, th + .1)], .2, .1, mat, N); B.leiste([P(0, e - .08, .02), P(0, e - .08, th)], .05, .04, 'dark', N)
    for v in (-1, 1):
        for z in np.linspace(.3, th - .75, 3): B.leiste([P(v * tw * .25 + x, e - .075, z + y) for x, y in ((-.22, 0), (.22, 0), (.22, .5), (-.22, .5))], .05, .035, 'holz', N, True)
    for (e0, w0, h0), (e1, w1, h1) in list(zip(ringe, ringe[1:]))[:-1]:
        for v in (-1, 1): x = v * (w0 / 2 - .1); B.stab(P(x, e1 + .1, .35), P(x, e1 + .1, h0 - w0 / 2 - .15), .075, mat, 8); q = P(x, 0, 0); c = P(x, e1 + .1, 0); [B.kasten(c[0] - .12, c[1] - .12, z, .24, .24, t, mat) for z, t in ((.1, .28), (h0 - w0 / 2 - .22, .24))]
def apsis(B, cx, cy, r, tiefe, ze, zs, wi, bw, fs):       # Halbrund mit Kegeldach: wi Eckwinkel, fs {Feld: Fensterteile}
    K = [(cx + tiefe * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in wi]; K = K[::-1]      # Außenseite rechts: Süden → Osten → Norden
    K = [(cx - .3, K[0][1])] + K + [(cx - .3, K[-1][1])]; n = len(K); B.u0 = 0
    for i in range(n - 1):
        a, b = K[i], K[i + 1]; L = math.dist(a, b); f = fs.get(i - 1); B.wand(a, b, 0, ze + .1, W, f(L / 2) if f else ()); B.u0 += L
    B.u0 = 0.; Q = lambda e, z: [(cx + (tiefe + e) * math.cos(t), cy + (r + e) * math.sin(t), z) for t in np.linspace(pi / 2, -pi / 2, 17)]
    A, U = Q(.38, ze - .12), Q(-.05, ze - .12); s = (cx, cy, zs); A = [(cx - .2, A[0][1], A[0][2])] + A + [(cx - .2, A[-1][1], A[-1][2])]; U = [(cx - .2, U[0][1], U[0][2])] + U + [(cx - .2, U[-1][1], U[-1][2])]
    for i in range(len(A) - 1): B.f([A[i], A[i + 1], (cx - .2, cy, zs + .05)], SL); B.f([A[i], U[i], U[i + 1], A[i + 1]], GR)
    B.leiste([tuple(np.array(q) - [0, 0, .06]) for q in A], .16, .1, 'blei', (1, 0, .2)); q = Q(.03, .35); B.leiste(q, .7, .1, GR, (1, 0, .01)); B.leiste(Q(.03, ze - .32), .2, .12, GR, (1, 0, .01))
def dachL(B, C, sx, sy, d, la, lb, ze, zf, wa, wb, mat, ue=.45):      # L-förmiges Walmdach: Außenecke C, Schenkel la in Richtung x·sx und lb in Richtung y·sy, Tiefe d; wa, wb = Walmlänge am Ende (0 = stumpf)
    st = (zf - ze) / (d / 2); zu = ze - ue * st; h = d / 2; P = lambda a, b, z: (C[0] + sx * a, C[1] + sy * b, z); i = d + ue; ea, eb = la + (ue if wa else 0), lb + (ue if wb else 0)
    R0, R1, R2 = P(h, h, zf), P(la - wa, h, zf), P(h, lb - wb, zf); c, V = P(-ue, -ue, zu), P(i, i, zu); a0, a1, b0, b1 = P(ea, -ue, zu), P(ea, i, zu), P(-ue, eb, zu), P(i, eb, zu)
    F = [[c, a0, R1, R0], [c, R0, R2, b0], [a1, V, R0, R1], [V, b1, R2, R0]] + ([[a0, a1, R1]] if wa else []) + ([[b1, b0, R2]] if wb else [])
    for f in F: B.f(f if sx * sy > 0 else f[::-1], mat)
    for p, q, n in ((c, R0, (-sx, -sy, 1)), (R0, R1, None), (R0, R2, None)) + (((a0, R1, (sx, -sy, 1)), (a1, R1, (sx, sy, 1))) if wa else ()) + (((b0, R2, (-sx, sy, 1)), (b1, R2, (sx, sy, 1))) if wb else ()): B.leiste([p, q], .32, .11, mat, n)
    for p, q, n in ((c, a0, (0, -sy, 0)), (c, b0, (-sx, 0, 0)), (V, a1, (0, sy, 0)), (V, b1, (sx, 0, 0))) + (((a0, a1, (sx, 0, 0)),) if wa else ()) + (((b0, b1, (0, sy, 0)),) if wb else ()): B.leiste([tuple(np.array(p) - [0, 0, .07]), tuple(np.array(q) - [0, 0, .07])], .17, .15, 'blei', n)
    return st
def fach(L, z0, z1, ax, w, fz, fh, paar=True, tuer_=None):      # Fachwerkwand: Schwelle, Rähm, Riegel, Ständer an den Fenstern, einige Streben
    t = auf(L / 2, z0, L - .04, .22, HO) + auf(L / 2, z1 - .24, L - .04, .22, HO); zr = [fz - .16, fz + fh + .02]; us = set()
    for u in ax: us |= {round(u - w / 2 - .1, 2), round(u + w / 2 + .1, 2)}
    us |= {.12, round(L - .12, 2)}; Us = sorted(us); Us += [round((a + b) / 2, 2) for a, b in zip(Us, Us[1:]) if b - a > w + .5]; Us = sorted(Us); hz = z1 - z0 - .46
    for a, b in zip(Us, Us[1:]):
        frei = not any(abs((a + b) / 2 - u) < .2 for u in ax)
        for z in ([fz + fh * .45] if frei else []) + [fz - .16]: t += auf((a + b) / 2, z, b - a - .16, .15, HO)
    for u in Us: t += auf(u, z0 + .22, .18, hz, HO)
    n = [(a, b) for a, b in zip(Us, Us[1:]) if not any(abs((a + b) / 2 - u) < .2 for u in ax) and b - a > .7]
    for j, (a, b) in enumerate(n[::4] + n[-1:]): s = j % 2; x0, x1 = (a + .1, b - .1) if s else (b - .1, a + .1); t += [{'c': HO, 's': [{'p': [(x0 - .08, fz + fh * .45), (x0 + .08, fz + fh * .45), (x1 + .08, z0 + .22), (x1 - .08, z0 + .22)]}]}]
    for u in ax:
        if tuer_ == u: t += tuer(u, z0 + .02, w * .75, 2.25, 'r', 'gru')
        else: t += fen(u, fz, w, fh, 'r', 4 if paar else 2, 3, 'ws', None, .07)
    return t
def gaube(B, p, n, b, h, t, mat, dach, teile=None):      # Gaube mit Ortgangbrett (schließt die Fuge zwischen Giebel und Dach)
    B.gaube(p, n, b, h, t, mat, dach, teile); u = np.array([-n[1], n[0]], float); q = np.array(p[:2], float) + np.array(n, float) * .03
    B.leiste([(*(q + u * k * b * .56), p[2] + z) for k, z in ((-1, h - .1), (0, h + b * .5 - .02), (1, h - .1))], .15, .08, mat, (*n, 0))
def schornstein(B, x, y, z0, z1, b=.8): B.kasten(x - b / 2, y - b / 2, z0, b, b, z1 - z0, 'bk'); B.kasten(x - b / 2 - .08, y - b / 2 - .08, z1 - .28, b + .16, b + .16, .16, 'bk'); B.kasten(x - b / 2 + .12, y - b / 2 + .12, z1, b - .24, b - .24, .05, 'dark')
def kreuz(B, x, y, z, h, laengs, mat=GR): B.kasten(x - .22, y - .22, z - .5, .44, .44, .75, mat); B.kasten(x - .08, y - .08, z + .2, .16, .16, h, mat); a, b = (.4, .075) if laengs else (.075, .4); B.kasten(x - a, y - b, z + .2 + h * .58, 2 * a, 2 * b, .16, mat)
def sockel(B, a, b, n, h=.75): B.leiste([(*a, h / 2), (*b, h / 2)], h, .13, GR, (*n, 0)); B.leiste([(*a, h + .04), (*b, h + .04)], .12, .2, GR, (*n, 0))
def kirche(B):
    st = (ZF - ZT) / (YA - YN)
    # Langhaus Nord (Osten → Westen), Chor Nord und Süd
    L = TX0 - XW; u = lambda x: TX0 - x; po = u(-30.4)
    t = [q for x in (-26.75, -28.6, -35.6, -37.5) for q in rf(u(x), 6.95, .85, 2.05, None, 2)] + [q for x in (-27.6, -34.9, -39.2) for q in rf(u(x), 1.55, .8, 1.75, None, 2)] + auf(po, 0, 2.7, 3.75, S, 'b') + [{'c': 'lv', 's': [{'p': oeff(po, 0, 2.2, 3.45, 'b')}]}]
    B.wand((TX0, YN), (XW, YN), 0, ZT, W, t); portal(B, (-30.4, YN), (-1, 0), (0, -1), [(.05, 2.2, 3.45), (-.15, 1.85, 3.25), (-.3, 1.5, 3.05)], 1.3, 2.2, S)
    B.wand((XE, YN), (TX1, YN), 0, ZT, W, rf(2.6, 5.1, 1.25, 3.5)); B.wand((TX1, YS), (XE, YS), 0, ZT, W, rf(3.1, 5.1, 1.25, 3.5))
    B.wand((XW, YS), (TX0, YS), 5, ZT, W)
    B.giebel((XE, YS), (XE, YN), 0, ZT, ZF, W)
    # Querhaus
    Lq = TX1 - TX0; m = Lq / 2
    t = auf(m, 0, 3.1, 4.4, S, 'b') + [{'c': 'lv', 's': [{'p': oeff(m, 0, 2.6, 4.12, 'b')}]}] + rf(m, 5.95, 1.45, 3.75, 'hi', 4) + auf(m, 12.05, 1.15, 1.15, 'rk') + fen(m, 12.24, .76, .76, 'o', 2, 2, 'dark', 'off', .05)
    B.giebel((TX1, TN), (TX0, TN), 0, ZT, ZF, W, t); portal(B, (XA, TN), (-1, 0), (0, -1), [(.05, 2.6, 4.12), (-.14, 2.2, 3.9), (-.26, 1.85, 3.7), (-.36, 1.6, 3.55)], 1.5, 2.5, S)
    B.giebel((TX0, TS), (TX1, TS), 0, ZT, ZF, 'rst')
    B.wand((TX0, TN), (TX0, YN), 0, ZT, W, rf(2.95, 5.2, 1.2, 3.6) + rf(3., .95, .8, 1.75, None, 2)); B.wand((TX1, YN), (TX1, TN), 0, ZT, W, rf(2.8, 6.75, 1., 2.3))
    B.wand((TX1, TS), (TX1, YS), 0, ZT, W, rf(2.7, 6.75, 1., 2.3)); B.wand((TX0, YS), (TX0, TS), 3, ZT, 'rst')
    # Apsiden
    f = lambda x: rf(x, 1.6, 1.15, 4.05, 'hi', 3); s_ = lambda x: rf(x, 1.65, .72, 1.6, None, 2)
    apsis(B, XE, -20.45, 3.65, 3.7, 6.7, 11.3, [-90, -76, -62, -32, -23, -15, 15, 23, 32, 62, 76, 90], 0, {2: f, 5: f, 8: f})
    apsis(B, TX1, -27.72, 2.42, 2.85, 4.4, 6.5, [-90, -70, -50, -30, -12, 14, 32, 50, 70, 90], 0, {4: s_}); apsis(B, TX1, -13.2, 2.32, 2.85, 4.4, 6.5, [-90, -72, -55, -27, -9, 9, 27, 55, 72, 90], 0, {2: s_, 6: s_})
    # Dächer: Langhaus und Querhaus durchdringen sich, First gleich hoch
    B.sattel(XW + .55, XE - .02, YN, YS, ZT, ZF, D); B.sattel(TX0, TX1, TN + .55, TS - .02, ZT, ZF - .03, D, laengs=False)
    ov = .3; zv = ZT - ov * st
    # Giebelabdeckungen aus Sandstein: Nordgiebel mit Kreuz, Südgiebel mit Schornstein, Ostgiebel
    for y, s in ((TN, -1), (TS, 1)): B.leiste([(TX0 - ov, y - s * .22, zv), (XA, y - s * .22, ZF - .04), (TX1 + ov, y - s * .22, zv)], .6, .26, GR, (0, 0, 1)); [B.kasten(x - .3, y - s * .22 - .32, ZT - 1., .6, .64, .72, GR) for x in (TX0 - .02, TX1 + .02)]
    B.leiste([(XE - .1, YN - ov, zv), (XE - .1, YA, ZF - .04), (XE - .1, YS + ov, zv)], .5, .16, GR, (0, 0, 1)); kreuz(B, XA, TN + .22, ZF + .4, 1.05, True); schornstein(B, XA, TS - .5, 15., 17.4, .75)
    # Sockel, Fallrohre
    for a, b, n in (((TX0 - .1, TN), (XA - 1.6, TN), (0, -1)), ((XA + 1.6, TN), (TX1 + .1, TN), (0, -1)), ((TX0, TN - .1), (TX0, YN), (-1, 0)), ((TX0, YN), (-31.8, YN), (0, -1)), ((-29., YN), (TX0, YN), (0, -1))): 
        if n[0] or a[0] < b[0]: sockel(B, a, b, n)
    sockel(B, (XW, YN), (-31.8, YN), (0, -1)); sockel(B, (TX1 + 2.6, YN), (XE, YN), (0, -1), .4); [B.stab((x, YN - .14, .1), (x, YN - .14, 9.5), .06, 'blei', 6) for x in (TX0 - .35, XW + .75, TX1 + .4)]
    B.strebe(XW + .25, YN + .25, (-1, -1), 1.7, [(0, 4.5, 2.4), (4.5, 7., 1.6)], GR, GR); B.kasten(XW - .04, YN - .33, ZT - 1.05, .66, .62, .78, GR)
    # Westwand und Turmsockel in einer Fläche: Giebel, darin aufwachsend der quadratische Unterbau
    q = 2.15; ys, zs, zp = 16.6, 16.6, 17.9; LW = YS - YN; c = YA - YN; zg = lambda y: ZT + (y if y < c else LW - y) * st; H = zp; ax = c
    P = [(0, H - ZT), (c - q, H - zg(c - q)), (c - q, H - zs), (c, 0), (c + q, H - zs), (c + q, H - zg(c + q)), (LW, H - ZT), (LW, H), (0, H)]
    fries = lambda m, z: [q_ for i in range(4) for q_ in lin([(m - 1.5 + 1. * i + .5 * math.cos(t), z + .5 * math.sin(t)) for t in np.linspace(pi, 0, 7)])] + [q_ for i in range(5) for q_ in auf(m - 1.5 - .5 + 1. * i, z - .42, .24, .42, S)]
    t = rf(ax - .95, 5.9, .95, 2.75, None, 2) + rf(ax + .95, 5.9, .95, 2.75, None, 2) + rf(ax - .95, 1.5, .8, 1.75, None, 2) + fries(ax, 15.75)
    B.wand((XW, YN), (XW, YS), 0, H, W, t, P); B.leiste([(XW, YN + .1, ZT + .05), (XW, YA - 2.6, ZT + .05)], .14, .1, S, (-1, 0, 0)); B.leiste([(XW, YA + 2.6, ZT + .05), (XW, YS - .1, ZT + .05)], .14, .1, S, (-1, 0, 0))
    for v in (-1, 1): B.leiste([(XW + .3, YA + v * (4.45 + ov), zv), (XW + .3, YA + v * (q + .05), ZF - (q + .05) * st - .05)], .72, .26, GR, (0, v * .8, .6))
    B.uhr((XW - .06, YA, 13.1), (-1, 0, 0), .56, 'dark', True, 'gold')
    x0, x1 = XW, XW + 2 * q; xm = XW + q; G = [(0, zp - zs), (q, 0), (2 * q, zp - zs), (2 * q, zp - 11), (0, zp - 11)]
    for a, b in (((x0, YA + q), (x1, YA + q)), ((x1, YA + q), (x1, YA - q)), ((x1, YA - q), (x0, YA - q))): B.wand(a, b, 11, zp, W, fries(q, 15.75) if a[1] == b[1] else (), G)
    ec = [(x0, YA - q), (x0, YA + q), (x1, YA + q), (x1, YA - q)]; mi = (xm, YA, zp + .02); o = .16
    for i in range(4):
        a, b = np.array(ec[i]), np.array(ec[(i + 1) % 4]); m_ = (a + b) / 2; n = m_ - [xm, YA]; n /= np.linalg.norm(n); da = (a - [xm, YA]) / q * o; db = (b - [xm, YA]) / q * o; g = (*(m_ + n * o), zp + .06)
        A, C = (*(a + da), zs - .12), (*(b + db), zs - .12); B.f([A, g, mi], 'blei'); B.f([g, C, mi], 'blei'); B.leiste([tuple(np.array(A) - [*(n * .1), 0]), tuple(np.array(g) - [*(n * .1), 0]), tuple(np.array(C) - [*(n * .1), 0])], .2, .16, GR, (*n, 0))
    # Achteckiger Glockenturm: Schallarkaden, acht Giebelchen, Faltdach, Kreuze
    r = 1.68; E = B.ecke(xm, YA, r); T_ = 'patd'; zv_, zg_ = 21.7, 22.55; s = (xm, YA, 24.7); n8 = len(E); vor = sum(E[i][0] * E[(i + 1) % n8][1] - E[(i + 1) % n8][0] * E[i][1] for i in range(n8)) > 0
    if vor: E = E[::-1]
    for i in range(n8):
        a, b = E[i], E[(i + 1) % n8]; L = math.dist(a, b); m_ = (np.array(a) + b) / 2; n = m_ - [xm, YA]; n /= np.linalg.norm(n)
        B.wand(a, b, 16.7, zg_, T_, lam(L / 2, 18.25, .72, 2.95), [(0, zg_ - zv_), (L / 2, 0), (L, zg_ - zv_), (L, zg_ - 16.7), (0, zg_ - 16.7)]); k = lambda p, e, z: (*(np.array(p) + (np.array(p) - [xm, YA]) / r * e), z)
        A, C, g = k(a, .1, zv_ - .05), k(b, .1, zv_ - .05), (*(m_ + n * .12), zg_ + .06); B.f([A, g, s], 'cu'); B.f([g, C, s], 'cu'); B.leiste([A, g, C], .13, .1, 'cu', (*n, 0)); B.leiste([g, s], .09, .06, 'cu', (*n, 1.))
        B.leiste([(*a, 16.8), (*a, zv_)], .14, .06, T_, (*(np.array(a) - [xm, YA]), 0)); B.stab((*(m_ + n * .06), zg_), (*(m_ + n * .06), zg_ + .75), .025, 'iron', 4); d = np.array([-n[1], n[0]]) * .13; B.stab((*(m_ + n * .06 - d), zg_ + .52), (*(m_ + n * .06 + d), zg_ + .52), .022, 'iron', 4)
    B.dreh(xm, YA, [(24.0, .34), (24.6, .17), (25.3, .09), (25.42, .2), (25.58, .24), (25.74, .19), (25.86, .05)], 'cu', 8); B.stab((xm, YA, 25.8), (xm, YA, 27.), .045, 'gold', 6); B.kasten(xm - .04, YA - .32, 26.5, .08, .64, .08, 'gold')
def kreuzgang(B):      # südliches Seitenschiff mit Kreuzgang unter einem Schleppdach; Verbindungsbau mit Fachwerk
    ya, ze, xo = -8.1, 3.3, -25.3; za = ZT + .02; k = (za - ze) / (ya - YS)
    B.wand((XW, YS), (XW, ya), 0, za, W, (), [(0, 0), (ya - YS, za - ze), (ya - YS, za), (0, za)]); B.wand((-41., ya), (xo, ya), 0, ze, PU, lambda L: [q for i in range(5) for q in sf(1.9 + (L - 3.4) * i / 4, 1., 1.05, 1.6, 2, 3)])
    o = .4
    B.f([(XW - .1, YS - .3, za + .3 * k), (xo + .1, YS - .3, za + .3 * k), (xo + .1, ya + o, ze - o * k), (XW - .1, ya + o, ze - o * k)][::-1], D); B.leiste([(-40.6, ya + o, ze - o * k - .06), (xo + .1, ya + o, ze - o * k - .06)], .17, .15, 'blei', (0, 1, 0)); B.leiste([(XW, YS, za + .04), (XW, ya, ze + .04)], .4, .16, GR, (0, .7, .7))
    gaube(B, (-27.4, -11.9, 6.5), (0, 1), 1.7, 1.75, 2.6, 'bk', D)
    # Verbindungsbau zwischen Querhaus und Ostbau
    x0, x1, y0, y1, zt, zf = -25.3, -9.3, -9.7, -5., 5.2, 8.3; ym = (y0 + y1) / 2; g = 2.45
    B.wand((x1, y0), (TX1 - .4, y0), 0, g + .02, PU); B.wand((x1, y0 - .04), (TX1 - .4, y0 - .04), g, zt, 'zwk', lambda L: fach(L, g, zt, [], 1.1, g + .8, 1.2))
    B.wand((x0, y1), (x1, y1), 0, g + .02, PU, lambda L: [q for u in (2.2, 5.2, 8.2, 12.) for q in sf(u, .7, 1., 1.5, 2, 3)]); B.wand((x0, y1 + .04), (x1, y1 + .04), g, zt, 'zwk', lambda L: fach(L, g, zt, [1.6, 3.5, 5.6, 7.7, 11.5], 1.4, g + .85, 1.45))
    B.wand((x0, TS - .2), (x0, y1), 0, zf, PU, (), [(0, .06), (ym - TS + .2, 0), (y1 - TS + .2, zf - zt), (y1 - TS + .2, zf), (0, zf)]); B.wand((TX1 - .02, ym), (TX1 - .02, TS - .2), 4, zf, D)
    B.leiste([(x0, y1 + .3, zt - .3), (x0, ym, zf + .04), (x0, TS - .2, zf + .02)], .34, .14, HO, (0, 0, 1)); B.sattel(x0 + .3, x1, y0, y1, zt, zf, D, ue=.35); B.f([(x0 - .2, TS - .1, zf - .02), (TX1, TS - .1, zf - .02), (TX1, ym, zf + .03), (x0 - .2, ym, zf + .03)], D)
def fluegel(B):       # eingeschossiger West- und Südflügel
    X0, Y1, d, YO, zt, zf = -50.4, 30.35, 9.6, -17.1, 3.75, 9.25; xi, yi = X0 + d, Y1 - d; la, lb = -9.6 - X0, Y1 - YO
    st = dachL(B, (X0, Y1), 1, -1, d, la, lb, zt, zf, 0, 4.9, D)
    xe, m, z7 = -9.6, Y1 - d / 2, 6.6; w7 = (zf - z7) / st; B.f([(xe, m - w7, z7), (xe + 2.6, m - w7, z7), (xe + 2.6, m, zf), (xe, m, zf)], D); B.f([(xe + 2.6, m + w7, z7), (xe, m + w7, z7), (xe, m, zf), (xe + 2.6, m, zf)], D); B.leiste([(xe, m, zf), (xe + 2.6, m, zf)], .32, .11, D)      # First läuft in das höhere Dach des Ostbaus
    B.wand((X0, YO), (X0, Y1), 0, zt, PU, lambda L: [q for i in range(14) for q in sf(2. + (L - 4.) * i / 13, 1.05, 1., 1.85, 2, 3)])
    B.wand((xi, YO), (X0, YO), 0, zt, PU, lambda L: sf(L - 2.1, 1.05, 1., 1.85, 2, 3) + auf(3.4, 0, 1.75, 2.95, S) + tuer(3.4, .02, 1.15, 2.4, 'r', 'ws'))
    B.wand((X0, Y1), (-9.62, Y1), 0, .55, 'rs'); B.wand((X0, Y1 - .03), (-9.62, Y1 - .03), .5, zt, 'zwk', lambda L: fach(L, .5, zt, [1.7 + 2.72 * i for i in range(14)], 1.75, 1.3, 1.85, True, 1.7 + 2.72 * 9))
    B.wand((xi, Y1 - 4), (xi, -9.), 0, zt, PU, lambda L: [q for i in range(8) for q in sf(7.6 + 3.4 * i, 1.05, 1., 1.75, 2, 3)]); B.wand((-9.3, yi), (xi, yi), 0, zt, PU, lambda L: [q for i in range(9) for q in sf(2.1 + 3.3 * i, 1.05, 1., 1.75, 2, 3)])
    e = .75; zg = zt + e * st - .1
    for i in range(12): gaube(B, (X0 + e, Y1 - 5.2 - 3.35 * i, zg), (-1, 0), 1.45, 1.5, 2.6, HO, D, fen(.725, zg + .3, .85, 1.1, 'r', 2, 2, 'ws', None, .06))
    for i in range(9): gaube(B, (X0 + 5.6 + 3.7 * i, Y1 - e, zg), (0, 1), 1.45, 1.5, 2.6, HO, D, fen(.725, zg + .3, .85, 1.1, 'r', 2, 2, 'ws', None, .06))
    for y in (2.5, 11.5): B.gaube((xi - 1.3, y, zt + 1.3 * st - .1), (1, 0), 1.5, 1.05, 2.2, HO, D, fen(.75, zt + 1.3 * st + .15, .95, .7, 'r', 2, 1, 'ws', None, .06), False); a = zt + 1.3 * st - .1; [B.f([(xi - 1.3, y + v, a + 1.05), (xi - 3.5, y + v, a + 1.05), (xi - 3.5, y + v, a + 1.4)], HO) for v in (-.75, .75)]
    schornstein(B, X0 + 23, Y1 - 5.6, 8., 10.6, 1.); schornstein(B, X0 + 4.8, 4., 8.4, 10.2, .7)
def ostbau(B):        # zweigeschossiger Ostbau: langer Trakt nach Osten, kurzer nach Süden, Walmdächer
    X0, X1, Y0, d, Y2, zt, zf = -9.6, 50.35, -10.7, 14.1, 30.4, 7.6, 15.1; xi, yi = X0 + d, Y0 + d
    dachL(B, (X0, Y0), 1, 1, d, X1 - X0, Y2 - Y0, zt, zf, 5.6, 5.6, D, .5)
    ach = lambda us, tu=(), w=1.12: [q for u in us for q in (sf(u, 5., w, 1.95, 2, 4) + (sf(u, 1.45, w, 1.95, 2, 4) if u not in tu else auf(u, 0, 1.95, 3.6, S) + tuer(u, .5, 1.4, 2.3, 'r', 'holz') + fen(u, 3.02, 1.4, .34, 'r', 4, 1, 'dark', 'dim', .05)))]
    def quad(L):      # Eckquader
        t = []
        for i in range(12):
            b = .62 if i % 2 else .42; t += auf(b / 2 + .02, .35 + i * .59, b, .5, S) + auf(L - b / 2 - .02, .35 + i * .59, b, .5, S)
        return t
    LN = X1 - X0; N = [LN - 2.1, LN - 4.75, LN - 7.8] + [LN - 7.8 - 3.27 * i for i in range(1, 16)]
    B.wand((X1, Y0), (X0, Y0), 0, zt, PU, ach(N, (N[1],)) + quad(LN)); B.wand((X0, Y0), (X0, Y2), 0, zt, PU, lambda L: ach([12.2, 15.6, 19., 22.4, 25.8, 29.2]) + quad(L))
    B.wand((X0, Y2), (xi, Y2), 0, zt, PU, lambda L: ach([L * (i + .5) / 4 for i in range(4)]) + quad(L)); B.wand((xi, Y2), (xi, yi), 0, zt, PU, lambda L: ach([L * (i + .5) / 8 for i in range(8)]))
    B.wand((xi, yi), (X1, yi), 0, zt, PU, lambda L: ach([L * (i + .5) / 13 for i in range(13)])); B.wand((X1, yi), (X1, Y0), 0, zt, PU, lambda L: ach([L * (i + .5) / 4 for i in range(4)]) + quad(L))
    B.leiste([(X1, Y0, .3), (X0, Y0, .3)], .6, .08, GR, (0, -1, 0)); xt = X0 + 4.75; [B.kasten(xt - 1.4 - .3 * i, Y0 - 1.1 - .32 * i, 0, 2.8 + .6 * i, 1.2 + .32 * i, .5 - .16 * i, GR) for i in range(3)]
    for x, y in ((-2.5, 6.), (-2.9, 14.), (6., -3.3), (17., -3.9), (34., -3.4)): schornstein(B, x, y, 13.4, 16.3, .85)
    B.wand((-13.6, -.75), (-13.6, 1.9), 0, 3.4, PU, sf(1.32, 1.1, .9, 1.5, 2, 3)); B.wand((-13.6, 1.9), (X0, 1.9), 0, 3.9, PU); B.wand((X0, -.75), (-13.6, -.75), 0, 3.9, PU); B.f([(-13.8, -.95, 3.35), (-13.8, 2.1, 3.35), (X0, 2.1, 4.6), (X0, -.95, 4.6)][::-1], D); [B.f([(-13.6, y, 3.4), (X0, y, 3.85), (X0, y, 4.6)], PU) for y in (-.75, 1.9)]
def bau(B): kirche(B); kreuzgang(B); fluegel(B); ostbau(B)
