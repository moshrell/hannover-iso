# Welfenschloss (1857–66, Tramm): Rundbogenstil, heller Sandstein; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -2.02
RAHMEN = (28.5, 62., 10., 37.)       # Karte öffnet auf Hauptfront und Portal mit dem Sachsenross davor
ROSS = (27.6, 89.9, 1.2574)       # Sachsenross: x, y, Drehung
D, H, S, F = 'sg', 'st', 'sl', 'holz'
def versatz(pts, d, zu=True):       # Zug um d nach außen (Umlauf W-S-O-N), Ecken auf Gehrung
    P = [np.array(p, float) for p in pts]; n = len(P); r = []
    for i in range(n):
        N = []
        for a, b in (((i - 1) % n, i), (i, (i + 1) % n)):
            if not zu and (b == 0 or a == n - 1): continue
            u = P[b] - P[a]; u /= np.linalg.norm(u); N.append(np.array([-u[1], u[0]]))
        if len(N) == 1: r.append(tuple(P[i] + N[0] * d))
        else: m = N[0] + N[1]; r.append(tuple(P[i] + m / max(m @ m, .4) * 2 * d))
    return r
def sims(B, pts, z, prof=None, mat=H, zu=True, k=1.):      # umlaufendes Gesims mit sauberen Ecken; prof [(Auskragung, dz)…], läuft in die Wand zurück
    prof = prof or [(-.05, -.22), (.10, -.18), (.12, -.04), (.26, .04), (.28, .16), (.05, .30), (-.05, .30)]; V = [versatz(pts, a * k, zu) for a, _ in prof]; n = len(pts)
    for i in range(n if zu else n - 1):
        j = (i + 1) % n
        for (A, (_, p)), (C, (_, q)) in zip(zip(V, prof), zip(V[1:], prof[1:])): B.f([(*A[i], z + p * k), (*A[j], z + p * k), (*C[j], z + q * k), (*C[i], z + q * k)], mat)
    if not zu:
        for e, w in ((0, 1), (n - 1, -1)): B.f([(*A[e], z + p * k) for A, (_, p) in zip(V, prof)][::w], mat)
def krone(B, pts, z, zu=True, aus=.3, d=.6, h=1.05, t=.95, mat=H):       # Zinnenkranz aus einem Stück, sitzt auf dem Hauptgesims
    q = versatz(pts, aus, zu); q = q + q[:1] if zu else q
    for a, b in zip(q, q[1:]):
        L = math.dist(a, b); n = max(1, round(L / t)); e = L / n; P = [(0, 0), (L, 0)]
        for i in range(n)[::-1]: m = e * (i + .5); w = e * .27; P += [(m + w, h * .5), (m + w, h * .86), (m, h), (m - w, h * .86), (m - w, h * .5)] if L > 1.2 else [(L, h * .8), (0, h * .8)]
        P = [P[0], P[1], (L, h * .5), *P[2:], (0, h * .5)] if L > 1.2 else P; B.loch(a, b, z, P, [], d, mat)
def knauf(B, x, y, z, h=1.6, b=.42, mat=H): B.kasten(x - b, y - b, z, 2 * b, 2 * b, h * .55, mat); B.dreh(x, y, [(z + h * .55, b * 1.25), (z + h * .63, b * 1.25), (z + h * .7, b * .5), (z + h * .85, b * .75), (z + h, .03)], mat, 6)
def rund(w, h, k=7): return [(-w / 2, 0), (w / 2, 0)] + [(w / 2 * math.cos(pi * i / k), h - w / 2 + w / 2 * math.sin(pi * i / k)) for i in range(k + 1)]
def bf(u, z, w, h, nx=2, lit=None, r=F):      # Rundbogenfenster: Pfosten, Kämpfer, Sprossen
    from modell import _lit
    zk = h - w / 2; q = [{'c': f'wn{_lit() if lit is None else " " + lit} r:{r}', 's': [{'p': [(u + x, z + y) for x, y in rund(w, h, 11 if w > 2 else 7)]}]}]; s = [{'z': False, 'p': [(u - w / 2, z + y), (u + w / 2, z + y)]} for y in ((zk, zk * .5) if h > 2.2 else (zk,))]
    if nx > 1: s.append({'z': False, 'p': [(u, z), (u, z + h)]})
    return q + [{'c': f'mul r:{r}', 's': s, 'b': .09}]
def kranz(u, z, w, h, k=.42, n=8): R = w / 2 + k; zk = z + h - w / 2; return lin([(u - R - .3, zk)] + [(u - R * math.cos(pi * i / n), zk + R * math.sin(pi * i / n)) for i in range(n + 1)] + [(u + R + .3, zk)])
def fries(z, u0, u1, w=1., h=.62):      # Rundbogenfries als ein Band mit ausgeschnittenen Bögen
    n = max(1, round((u1 - u0) / w)); e = (u1 - u0) / n; P = [(u1, z + h), (u0, z + h), (u0, z)]
    for i in range(n): a = u0 + e * i; P += [(a + e * .14, z)] + [(a + e * (.5 - .36 * math.cos(pi * j / 4)), z + .08 + e * .36 * math.sin(pi * j / 4)) for j in range(5)] + [(a + e * .86, z)]
    return [{'c': H, 's': [{'p': P + [(u1, z)]}]}]
def keller(u, z=.95, h=1.45): return [x for k in (-.55, .55) for x in fen(u + k, z, .72, h, 'r', 1, 1, F)]
def mezz(us, z=17.5, w=.86, h=2.15): return [x for u in us for x in bf(u, z, w, h, 1)] + [x for a, b in zip(us, us[1:]) if b - a < 1.5 for x in auf((a + b) / 2, z - .1, .16, h - w * .45, H)]
def koerp(B, a, u, G, h0, h1, mat):       # Fläche G vor einer Wand (Punkt a, Richtung u): Vorderseite und Ränder
    u = np.array([*u, 0.]); n = np.array([-u[1], u[0], 0.]); a = np.array(a, float); B.platte(a + n * h1, u, (0, 0, 1.), G, mat, 0., n)
    for g in (G.geoms if hasattr(G, 'geoms') else [G]):
        for R in [g.exterior, *g.interiors]:
            C = [a + u * p[0] + np.array([0, 0, p[1]]) for p in R.coords]
            for p, q in zip(C, C[1:]): B.f([tuple(p + n * h0), tuple(q + n * h0), tuple(q + n * h1), tuple(p + n * h1)], mat)
def schraege(B, xl, m, xr, z, zs, y0_, y1_, d=.62):      # Giebelschräge als geschlossener Körper
    G = sg.Polygon([(xl, z), (m, zs), (xr, z), (xr, z - d), (m, zs - d), (xl, z - d)]); koerp(B, (0, 0, 0), (1., 0), G, y0_, y1_, H); B.platte((0, y0_, 0), (1, 0, 0), (0, 0, 1), G, H)
def laibung(B, x, y0, y1, P, z, mat):      # Tunnel mit Querschnitt P von y0 nach y1 (Boden inbegriffen)
    C = [(x + p, z + q) for p, q in P]
    for a, b in zip(C, C[1:] + C[:1]): B.f([(a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1])], mat)
def bau(B):
    x0, x1, y0, y1 = -4.6, 58.6, -25., 44.4; zt = 22.6; xm = 26.7; xa, xb = 12.4, 41.; yv = y1 + 1.; yo = y1 - 1.2
    # ---- Hauptbau: Vierflügelanlage mit Glasdach-Lichthof ----
    def risalit(L):         # Seitenrisalit der Front: Kellerfenster, Rundbogenfenster, Obergeschoss mit Überfangbogen, Arkadengeschoss; Mitte für den Erker frei
        t = [fries(20.6, .3, L - .3)]
        for u in (3.55, L / 2, L - 3.55): t += [keller(u), bf(u, 4.5, 1.6, 3.2), kranz(u, 4.5, 1.6, 3.2)]
        for u in (3.55, L - 3.55): t += [bf(u, 11.2, 1.8, 3.5), kranz(u, 11.2, 1.8, 3.5, .65)]
        return t + [mezz([1.2 + 1.18 * i for i in range(5)]), mezz([L - 1.2 - 1.18 * i for i in range(5)][::-1])]
    for a, b in ((x0, xa), (xb, x1)):
        B.wand((a, y1), (b, y1), 0, zt, D, [risalit]); m = (a + b) / 2; e = [(m - 1.55, y1 - .1), (m - .95, y1 + 1.15), (m + .95, y1 + 1.15), (m + 1.55, y1 - .1)]       # Erker auf Konsole
        for i in range(3): L = math.dist(e[i], e[i + 1]); w = .62; us = [L / 2 - .45, L / 2 + .45] if i == 1 else [L / 2]; B.wand(e[i], e[i + 1], 10.2, zt + .5, D, [[x for u in us for x in bf(u, 11.1, w, 2.4, 1)], auf(L / 2, 14.2, L - .3, 1.9, H), lin([(L * .18, 14.4), (L * .82, 15.9)]), lin([(L * .82, 14.4), (L * .18, 15.9)]), mezz(us, 17.5, w), fries(20.6, .1, L - .1, .6, .5)])
        for z, k in ((10.4, .8), (16.6, .8), (21.5, .9)): sims(B, e, z, zu=False, k=k)
        for (z, f), (w, g) in zip(((10.2, 1.), (9.7, .8), (9.2, .45), (8.7, .1)), ((9.7, .8), (9.2, .45), (8.7, .1), (8.6, .02))):
            P, Q = ([(m + (p[0] - m) * k, y1 - .1 + (p[1] - y1 + .1) * k) for p in e] for k in (f, g)); [B.f([(*P[i], z), (*P[i + 1], z), (*Q[i + 1], w), (*Q[i], w)], H) for i in range(3)]
        krone(B, e, zt + .3, False, .16, .4, .95); B.f([(*p, zt + .5) for p in e], 'blei')
    us = [1.6, 5.1, 8.7]; B.wand((xa - .3, yo), (xm - 3.6, yo), 9.8, zt, D, [[x for u in us for x in bf(u, 11.4, 1.65, 3.2) + kranz(u, 11.4, 1.65, 3.2, .5)], mezz([1. + 1.12 * i for i in range(9)]), fries(20.6, .3, 10.8), [x for u in (3.35, 6.9) for x in auf(u, 10.6, .22, 6.1, H)]])
    B.wand((xm + 3.6, yo), (xb + .3, yo), 9.8, zt, D, [lambda L: [[x for u in us for x in bf(L - u, 11.4, 1.65, 3.2) + kranz(L - u, 11.4, 1.65, 3.2, .5)], mezz([L - 1. - 1.12 * i for i in range(9)][::-1]), fries(20.6, L - 10.8, L - .3), [x for u in (3.35, 6.9) for x in auf(L - u, 10.6, .22, 6.1, H)]]])
    M = [(xm - 3.6, yo - .5), (xm - 3.6, yo + .75), (xm + 3.6, yo + .75), (xm + 3.6, yo - .5)]; B.f([(*p, zt) for p in M], H); B.zug(M, 9.8, zt, D, lambda i, L: [bf(L / 2, 11.4, 2.3, 3.8), kranz(L / 2, 11.4, 2.3, 3.8, .6), mezz([L / 2 - 1.15, L / 2, L / 2 + 1.15]), fries(20.6, .3, L - .3), auf(.4, 9.8, .8, 11.6, H), auf(L - .4, 9.8, .8, 11.6, H)] if i == 1 else [], False)
    # ---- Vorhalle: drei tiefe Portale, Pfeiler mit Standbildern, Altan ----
    zg = 10.1; ax = [xm - 9.1, xm, xm + 9.1]; ST = [(5.5, 8.35, 0.), (5.05, 8.12, .32), (4.6, 7.9, .64), (4.15, 7.67, .96), (3.8, 7.5, 1.25)]; zs = [.12, .9, .12]
    G = sg.box(xa - .2, 0, xb + .2, zg)
    for x, z in zip(ax, zs): G = G.difference(sg.Polygon([(x + p, z + q if q else 0) for p, q in rund(*ST[0][:2], 16)]))
    B.platte((0, yv, 0), (1, 0, 0), (0, 0, 1), G, D, 0., (0, 1, 0)); B.wand((xa, y1 - .6), (xa, yv), 0, zg, D); B.wand((xb, yv), (xb, y1 - .6), 0, zg, D)
    for x, z in zip(ax, zs):
        for (w, h, d), (w2, h2, d2) in zip(ST, ST[1:]):      # gestufte Laibung mit Rundstäben
            A, C = rund(w, h, 16), rund(w2, h2, 16); laibung(B, x, yv - d, yv - d2, A, z, D); B.platte((x, yv - d2, z), (1, 0, 0), (0, 0, 1), sg.Polygon(A).difference(sg.Polygon(C)), H if d2 > 1 else D, 0., (0, 1, 0)); zk = h2 - w2 / 2; B.leiste([(x + p, yv - d2 + .02, z + q) for p, q in [C[1], *C[2:], C[0]]], .16, .12, H, (0, 1, 0))
            for s in (1, -1): B.kasten(x + s * w2 / 2 - (.02 if s > 0 else .24), yv - d2 - .02, z + zk - .35, .26, .24, .42, H)
        R = sg.Polygon([(p, q) for p, q in rund(6.9, 9.05, 18)]).difference(sg.Polygon(rund(5.5, 8.35, 18)).buffer(.03)).intersection(sg.box(-4, 5.45, 4, 10)); koerp(B, (x, yv, z), (1., 0), R, -.05, .12, H)
        B.kasten(x - .42, yv - .1, z + 8.5, .84, .42, 1.05, H); B.dreh(x, yv + .16, [(z + 9.5, .34), (z + 9.7, .38), (z + 9.85, .12)], H, 6)       # Wappenstein
    for x in (ax[0], ax[2]):       # Seitenportale: Durchgang mit Glaswand
        w, h, d = ST[-1]; P = rund(w, h, 16); laibung(B, x, yv - d, yv - 3.4, P, .12, 'pl'); B.wand((x - w / 2, yv - 3.38), (x + w / 2, yv - 3.38), .12, .12 + h, 'dark', [bf(w / 2, 3.95, w - .5, h - 4.1, 2, 'hi', 'dark'), [{'c': 'mul r:dark', 's': [{'z': False, 'p': [(w / 2 + k, 4.), (w / 2 + k, 7.)]} for k in (-.85, .85)], 'b': .09}], *[fen(w / 2 + k, .2, .9, 2.3, 'r', 1, 1, 'dark', 'hi') for k in (-1., 0, 1.)]], [(p + w / 2, h - q) for p, q in P]); B.schrift((x, yv - 3.36, 3.0), (0, 1), .26, 'Passage', 'ws', 0., 'sans', .03, False)
    [B.kasten(x - 2.75, yv - 3.4, 0, 5.5, 3.7, .15, H) for x in (ax[0], ax[2])]
    w, h, d = ST[-1]; P = rund(w, h, 16); laibung(B, xm, yv - d, yv - 7.6, P, .9, 'pl'); n = 15       # Mittelportal: Treppe zur Eingangstür
    for i in range(n): B.f([(xm - w / 2, yv - 1.9 - .3 * i, .9 + .165 * i), (xm + w / 2, yv - 1.9 - .3 * i, .9 + .165 * i), (xm + w / 2, yv - 1.9 - .3 * i, 1.065 + .165 * i), (xm - w / 2, yv - 1.9 - .3 * i, 1.065 + .165 * i)], 'dh'); B.f([(xm - w / 2, yv - 1.9 - .3 * i, 1.065 + .165 * i), (xm + w / 2, yv - 1.9 - .3 * i, 1.065 + .165 * i), (xm + w / 2, yv - 2.2 - .3 * i - (1.3 if i == n - 1 else 0), 1.065 + .165 * i), (xm - w / 2, yv - 2.2 - .3 * i - (1.3 if i == n - 1 else 0), 1.065 + .165 * i)], H)
    B.wand((xm - w / 2, yv - 7.58), (xm + w / 2, yv - 7.58), .9, .9 + h, D, [bf(w / 2, 3.4, 2.7, 3.7, 2, 'hi', 'dark'), kranz(w / 2, 3.4, 2.6, 3.6, .3), [{'c': 'mul r:dark', 's': [{'z': False, 'p': [(w / 2 - 1.3, 5.5), (w / 2 + 1.3, 5.5)]}], 'b': .3}]], [(p + w / 2, h - q) for p, q in P])
    for s in (1, -1): B.stab((xm + s * 1.72, yv - 1.9, 1.9), (xm + s * 1.72, yv - 6.4, 4.4), .04, 'iron', 6); [B.stab((xm + s * 1.72, yv - 1.9 - 1.5 * i, .9 + .82 * i), (xm + s * 1.72, yv - 1.9 - 1.5 * i, 1.9 + .82 * i), .03, 'iron', 6) for i in range(4)]
    for i in range(5): B.kasten(xm - 5.2, yv - .02, 0, 10.4, 3.4 - .36 * i, .18 * (i + 1), H)       # Freitreppe
    for s in (1, -1):
        px = xm + s * 4.55; B.kasten(px - 1.05, yv - .1, 0, 2.1, 1.05, 3.9, D); sims(B, [(px - 1.05, yv - .1), (px - 1.05, yv + .95), (px + 1.05, yv + .95), (px + 1.05, yv - .1)], 3.9, zu=False, k=.8)      # Pfeiler mit Lisenen
        B.f([(px - 1.05, yv - .1, 4.05), (px + 1.05, yv - .1, 4.05), (px + 1.05, yv + .95, 4.05), (px - 1.05, yv + .95, 4.05)], H); B.kasten(px - .8, yv - .1, 3.9, 1.6, .85, .8, H); B.kasten(px - .62, yv - .1, 4.6, 1.24, .72, 4.8, D)
        for k in (-.42, 0, .42): B.stab((px + k, yv + .62, 4.7), (px + k, yv + .62, 9.1), .12, H, 8)
        B.kasten(px - .75, yv - .1, 9.1, 1.5, .86, .35, H); B.kasten(px - .62, yv - .1, 9.4, 1.24, .74, 1.9, D); B.kasten(px - .75, yv - .2, 11.2, 1.5, .95, .22, H); plastik(B, 'figur', px, yv + .26, 11.4, 2.55, (0, 1), H)
        lx = xm + s * 6.5; ly = yv + 2.35; B.kasten(lx - 1.3, ly - 1.35, 0, 2.6, 2.7, .55, H); B.kasten(lx - 1.12, ly - 1.17, .5, 2.24, 2.34, 1., D); B.kasten(lx - 1.25, ly - 1.3, 1.45, 2.5, 2.6, .2, H); B.kasten(lx - .95, ly - 1.1, 1.63, 1.9, 2.25, .1, 'cu'); plastik(B, 'loewe', lx, ly, 1.7, 1.75, (0, 1), 'cu')
        lx = xm + s * 3.3; ly = yv + 1.1; B.dreh(lx, ly, [(.88, .2), (1.3, .17), (1.4, .07), (3.7, .05)], 'iron', 8); B.stab((lx - .42, ly, 3.75), (lx + .42, ly, 3.75), .035, 'iron', 6); [B.dreh(lx + k, ly, [(3.78 + v, .02), (3.9 + v, .16), (4.02 + v, .19), (4.14 + v, .16), (4.24 + v, .02)], 'lant') for k, v in ((-.42, 0), (0, .3), (.42, 0))]; B.stab((lx, ly, 3.6), (lx, ly, 4.1), .035, 'iron', 6)
    for px in (xa + .5, xb - .5): B.kasten(px - .5, yv - .1, 0, 1., .5, 9.4, D); B.kasten(px - .6, yv - .1, 0, 1.2, .62, 3.9, D); B.kasten(px - .55, yv - .2, 9.4, 1.1, .7, 1.85, D); knauf(B, px, yv + .1, 11.2, 1.3)
    Vh = [(xa, y1 - .3), (xa, yv), (xb, yv), (xb, y1 - .3)]; sims(B, Vh, 9.95, zu=False); B.wand((xa, yv + .04), (xb, yv + .04), 9.05, 9.8, H, [fries(9.1, 0, xb - xa, .5, .6)]); B.f([(xa - .2, yo - .4, zg), (xb + .2, yo - .4, zg), (xb + .2, yv, zg), (xa - .2, yv, zg)], 'blei')
    for a, b in ((xa + 1., xm - 5.2), (xm - 3.9, xm + 3.9), (xm + 5.2, xb - 1.)): B.balustrade([(a, yv - .12), (b, yv - .12)], 10.15, 1., H, .42, False)
    # Seiten und Rückfront: Fenster nur dort, wo kein Turm oder Flügel davorsteht
    def seite(n, zu_, front=0):
        def f(L):
            t = [fries(20.6, .3, L - .3)]; e = L / n
            for i in range(n):
                u = e * (i + .5); frei = lambda a, z: not any(p - .35 < u + k and u - k < q + .35 and z < h for k in [a] for p, q, h in zu_)
                if frei(1.2, .9): t += keller(u)
                if frei(1.4, 4.4): t += bf(u, 4.5, 1.7, 3.2) + kranz(u, 4.5, 1.7, 3.2)
                if frei(1.5, 11.): t += bf(u, 11.2, 1.8, 3.5) + kranz(u, 11.2, 1.8, 3.5, .55)
                if frei(1.8, 17.): t += mezz([u - 1.2, u, u + 1.2])
            return t
        return f
    B.wand((x1, y1), (x1, y0), 0, zt, D, [seite(12, [(1.4, 10.2, 10.6), (25.4, 30.2, 20.8), (54.2, 61.4, 99), (55, 70, 15)])]); B.wand((x1, y0), (x0, y0), 0, zt, D, [seite(11, [(0, 11.4, 99), (25.4, 38.6, 99), (52., 64, 99)])]); B.wand((x0, y0), (x0, y1), 0, zt, D, [seite(12, [(0, 16, 21), (9., 16.2, 99), (35.6, 49., 13.4), (47., 54.4, 99), (59.2, 68., 10.6)])])
    U = [(x0, y1), (xa, y1), (xa, yo), (xb, yo), (xb, y1), (x1, y1), (x1, y0), (x0, y0)]
    for P in ([(xa, yo), (xa, y1), (x0, y1), (x0, y0), (x1, y0), (x1, y1), (xb, y1), (xb, yo)][::-1],): sims(B, P, 21.5, zu=False)
    for P in ([(x0, y0 + 8.3), (x0, y1), (xa, y1), (xa, yo)], [(xb, yo), (xb, y1), (x1, y1), (x1, y0 + 8.3)], [(47.3, y0), (6.3, y0)]): krone(B, P, zt - .75, False, .3, .7, 1.75)
    for a, b in ((xa - .3, xm - 3.6), (xm + 3.6, xb + .3)): sims(B, [(a, yo), (b, yo)], 21.5, zu=False); krone(B, [(a, yo), (b, yo)], zt - .75, False, .3, .7, 1.75); sims(B, [(a, yo), (b, yo)], 16.8, zu=False, k=.7)
    B.wand((xa, y1), (xa, yo - .1), 9.8, zt, D); B.wand((xb, yo - .1), (xb, y1), 9.8, zt, D)
    sims(B, M, 21.5, zu=False); sims(B, M, 16.8, zu=False, k=.7)
    for P in ([(xa, yv), (xa, y1), (x0, y1), (x0, y0), (x1, y0), (x1, y1), (xb, y1), (xb, yv)][::-1],): sims(B, P, 3.6, zu=False); sims(B, P, .55, [(-.05, -.6), (.16, -.6), (.16, .05), (.02, .2), (-.05, .2)], zu=False); sims(B, P[1:-1], 9.95, zu=False); sims(B, P[1:-1], 16.8, zu=False, k=.7)
    for x, y in ((x0, y1), (xa, y1), (xb, y1), (x1, y1)): knauf(B, x + (.1 if x > 30 else -.1), y, zt + .6, 1.9)
    ix0, ix1, iy0, iy1 = 11., 43., -8.6, 24.8; zf = 26.4; R0 = [(x0 - .1, y0 - .1), (x1 + .1, y0 - .1), (x1 + .1, y1 + .1), (x0 - .1, y1 + .1)]; R1 = [(ix0, iy0), (ix1, iy0), (ix1, iy1), (ix0, iy1)]; RM = [tuple((np.array(a) + b) / 2) for a, b in zip(R0, R1)]
    ue = [(ix0 + .15, iy0 + .15), (ix1 - .15, iy0 + .15), (ix1 - .15, iy1 - .15), (ix0 + .15, iy1 - .15)]
    C = [(x0 - .1, y0 - .1), (x1 + .1, y0 - .1), (x1 + .1, y1 + .1), (xb - .1, y1 + .1), (xb - .1, yo + .1), (xa + .1, yo + .1), (xa + .1, y1 + .1), (x0 - .1, y1 + .1)]
    for i in range(4):
        j = (i + 1) % 4; z_ = lambda y: zt + (zf - zt) * (y1 + .1 - y) / (R0[2][1] - RM[2][1]); B.f([(*R0[i], zt), (*R0[j], zt), (*RM[j], zf), (*RM[i], zf)] if i != 2 else [(R0[2][0], y1 + .1, zt), (xb - .1, y1 + .1, zt), (xb - .1, yo + .1, z_(yo + .1)), (xa + .1, yo + .1, z_(yo + .1)), (xa + .1, y1 + .1, zt), (*R0[3], zt), (*RM[3], zf), (*RM[2], zf)], S)
        B.f([(*RM[i], zf), (*RM[j], zf), (*ue[j], 22.9), (*ue[i], 22.9)], S); B.leiste([(*RM[i], zf), (*RM[j], zf)], .4, .15, 'blei'); B.leiste([(*R0[i], zt + .02), (*RM[i], zf + .02)], .3, .1, 'blei'); B.leiste([(*ue[i], 22.85), (*ue[j], 22.85)], .22, .2, 'blei')
        B.wand(R1[j], R1[i], 17.5, 23.05, 'bk', [lambda L: [x for k in range(9) for x in bf(1. + (L - 2.) * (k + .5) / 9, 18.7, 1.4, 2.7)]])
    B.f([(xa - .2, yo + .08, zt - .7), (xb + .2, yo + .08, zt - .7), (xb + .2, yo + .08, z_(yo + .1)), (xa - .2, yo + .08, z_(yo + .1))], D); [B.f([(x, y1 + .1, zt - .6), (x, y1 + .1, zt), (x, yo, z_(yo)), (x, yo, zt - .6)], D) for x in (xa + .08, xb - .08)]
    B.f([(*p, 18.) for p in R1], 'rf'); g0 = [(15.4, -4.), (38., -4.), (38., 20.4), (15.4, 20.4)]; B.zug(g0[::-1], 17.9, 19.45, 'blei'); gm = (26.7, 5., 23.4), (26.7, 11.4, 23.4)
    for P in ((g0[0], g0[1], gm[0]), (g0[1], g0[2], gm[1], gm[0]), (g0[2], g0[3], gm[1]), (g0[3], g0[0], gm[0], gm[1])): B.f([(*p[:2], p[2] if len(p) > 2 else 19.4) for p in P], 'glh')
    for t in np.linspace(0, 1, 15)[1:-1]:       # Sprossen senkrecht zur Traufe, enden an Grat oder First
        a = 15.4 + 22.6 * t; h = 1 - abs(a - 26.7) / 11.3; [B.leiste([(a, yy, 19.42), (a, yy + k * 9 * h, 19.42 + 4 * h)], .1, .08, 'ws', (0, -k, 2)) for yy, k in ((-4., 1), (20.4, -1))]
        b = -4 + 24.4 * t; h = min(1., (b + 4) / 9, (20.4 - b) / 9); [B.leiste([(xx, b, 19.42), (xx + k * 11.3 * h, b, 19.42 + 4 * h)], .1, .08, 'ws', (-k, 0, 2)) for xx, k in ((15.4, 1), (38., -1))]
    [B.leiste([p, q], .16, .12, 'ws') for p, q in (((15.4, -4., 19.42), (26.7, 5., 23.44)), ((38., -4., 19.42), (26.7, 5., 23.44)), ((38., 20.4, 19.42), (26.7, 11.4, 23.44)), ((15.4, 20.4, 19.42), (26.7, 11.4, 23.44)), ((26.7, 5., 23.44), (26.7, 11.4, 23.44)))]
    # Nordseite: zwei Eckpavillons mit Giebel und Apsis
    for a, b in ((-4.8, 6.2), (47.4, 58.8)):
        q = [(b, y0 + .2), (b, y0 - 7.4), (a, y0 - 7.4), (a, y0 + .2)]; m = (a + b) / 2; zg_ = 25.1; b_ = b == 58.8
        for i in (0, 2): B.wand(q[i], q[i + 1], 0, zt, D, [] if b_ and i == 0 else [lambda L: [bf(L / 2, 4.5, 1.7, 3.2), kranz(L / 2, 4.5, 1.7, 3.2), bf(L / 2, 11.2, 1.7, 3.4), kranz(L / 2, 11.2, 1.7, 3.4), mezz([L / 2 - 1.2, L / 2, L / 2 + 1.2]), fries(20.6, .3, L - .5)]])
        w_ = b - a; mu = w_ / 2; gz = lambda x: zt + (zg_ - zt) * (1 - abs(x - mu) / mu)
        steig = [t for k in range(-4, 5) for x in [mu + k * 1.02] for t in auf(x, 20.75, .16, gz(x) - 21.45, H) + ([] if k == 4 else auf(x + .51, 20.75, .62, max(.5, min(gz(x), gz(x + 1.02)) - 21.75), 'dq', 'b'))]       # Blendarkade, steigt mit dem Giebel
        gross = [*auf(mu, 11., 5.5, 7.6, H, 'b'), *auf(mu, 11., 4.7, 7.2, D, 'b'), *[t for k in (-1.12, 0, 1.12) for t in fen(mu + k, 11.3, .92, 4.3 if k else 4.75, 'b', 1, 4, F, 'dim')], *fen(mu, 16.35, 1.1, 1.1, 'o', 2, 2, F, 'dim'), *kranz(mu, 11., 4.7, 7.2, .35, 12)]
        B.giebel(q[1], q[2], 0, zt, zg_, D, [lambda L: [gross, steig, [t for u in (1.35, L - 1.35) for t in keller(u) + bf(u, 5.1, .95, 2.4, 1) + kranz(u, 5.1, .95, 2.4, .25)], lin([(0, 20.4), (L, 20.4)])]])
        v = [(m + 2.35, y0 - 7.35), (m + 1.35, y0 - 8.95), (m - 1.35, y0 - 8.95), (m - 2.35, y0 - 7.35)]; B.zug(v, 0, 9.6, D, lambda i, L: [bf(L / 2, 4.6, 1.5 if i == 1 else 1.05, 3.4), kranz(L / 2, 4.6, 1.5 if i == 1 else 1.05, 3.4, .22), fen(L / 2, .95, .85, 1.45, 'r', 1, 1, F)], False); [sims(B, v, z, zu=False, k=k) for z, k in ((3.6, .9), (9.35, 1.1))]; sims(B, v, .55, [(-.05, -.6), (.16, -.6), (.16, .05), (.02, .2), (-.05, .2)], zu=False); B.f([(*p, 9.68) for p in v], 'pave'); B.balustrade(versatz(v, .02, False), 9.68, .95, H, .4, False)
        B.sattel(a, b, y0 - 7.3, y0 + 7.8, zt, zg_, S, .3, False, (0, 0), False); schraege(B, a - .4, m, b + .4, zt + .22, zg_ + .3, y0 - 7.85, y0 - 7.2); B.f([(a - .3, y0 + 8.05, zt - .3), (b + .3, y0 + 8.05, zt - .3), (m, y0 + 8.05, zg_ - .02)], S); [sims(B, q, z, zu=False, k=k) for z, k in ((3.6, 1), (9.95, 1), (16.8, .7), (21.5, 1.))]
        for x in (a, b): B.kasten(x - .5, y0 - 7.9, 21.2, 1., 1., 2.2, H); knauf(B, x, y0 - 7.4, 23.3, 1.6)
        knauf(B, m, y0 - 7.5, zg_ - .1, 1.6)
    ap = [(xm + 6. * math.cos(t), y0 + .2 - 5.2 * math.sin(t)) for t in np.linspace(0, pi, 6)]; B.zug(ap, 0, zt - 1, D, lambda i, L: [auf(L / 2, .3, 2.35, 7.6, H, 'b'), bf(L / 2, .45, 1.85, 7.1, 2, 'dim', 'dark'), auf(L / 2, 3.2, 1.85, .22, 'dark'), kranz(L / 2, .45, 2.3, 7.4, .2, 10), bf(L / 2, 11.2, 1.5, 3.4), kranz(L / 2, 11.2, 1.5, 3.4, .35), mezz([L / 2 - .6, L / 2 + .6]), fries(20., .1, L - .1, .7, .5)], False); [sims(B, ap, z, zu=False, k=k) for z, k in ((9.95, 1), (16.8, .7), (20.9, 1.))]; krone(B, ap, zt - 1.6, False, .28, .6, 1.6); B.f([(*p, zt - 1) for p in ap], S)
    # ---- Hauptturm über dem Eingang: abgeschrägte Ecken, auskragendes Obergeschoss, Zinnenkranz ----
    tx, ty = xm, 40.2
    def acht(h, c): return [(tx + x, ty + y) for x, y in ((-h, h - c), (-h + c, h), (h - c, h), (h, h - c), (h, -h + c), (h - c, -h), (-h + c, -h), (-h, -h + c))]
    E = [(tx - 3.6, ty + 3.6), (tx + 3.6, ty + 3.6), (tx + 3.6, ty - 3.6), (tx - 3.6, ty - 3.6)]; B.zug(E, 21., 24.6, D, lambda i, L: bf(L / 2, 22.95, 1., 1.3, 1) if i == 0 else []); sims(B, E, 24.5); B.f([(*p, 24.7) for p in E], H)
    for x, y in E: x, y = tx + (x - tx) * .9, ty + (y - ty) * .9; B.kasten(x - .4, y - .4, 24.6, .8, .8, .9, H); plastik(B, 'figur', x, y, 25.4, 1.75, (x - tx, y - ty), H)
    B.zug(acht(3.15, 1.2), 24.5, 33.8, D, lambda i, L: [bf(L / 2 - .47, 26.9, .72, 3.3, 1), bf(L / 2 + .47, 26.9, .72, 3.3, 1), kranz(L / 2, 26.9, 1.75, 4.2, .3), fen(L / 2, 30.5, .55, .55, 'o', 1, 1, F), fries(32.6, .1, L - .1, .6, .7)] if L > 2 else [fries(32.6, .1, L - .1, .6, .7)])
    B.leiste([(tx - 1.2, ty + 3.2, 26.7), (tx + 1.2, ty + 3.2, 26.7)], .25, .3, H, (0, 1, 0)); O = acht(3.45, 1.3); [B.f([(*a, z), (*b, z), (*c, w), (*d, w)], H) for (P, z), (Q, w) in (((acht(3.1, 1.19), 33.3), (O, 33.9)),) for a, b, c, d in zip(P, P[1:] + P[:1], Q[1:] + Q[:1], Q)]
    B.zug(O, 33.9, 38.2, D, lambda i, L: [[x for k in range(4) for x in fen(L / 2 + (k - 1.5) * .82, 35.7, .5, 1.25, 'r', 1, 1, F)], fries(37., .1, L - .1, .55, .6)] if L > 2 else [fen(L / 2, 35.7, .5, 1.25, 'r', 1, 1, F), fries(37., .1, L - .1, .55, .6)]); sims(B, O, 34.); sims(B, O, 35.2, k=.6); sims(B, O, 38.); B.f([(*p, 38.6) for p in O], 'rf'); krone(B, O, 38.1, True, .28, .5, 1.9, .75); [knauf(B, *p, 38.9, 1.9, .26) for p in versatz(O, .12)]; B.stab((tx, ty, 38.5), (tx, ty, 45.5), .06, 'iron')
    # ---- Achtecktürme ----
    for i, (x, y) in enumerate(((-7.3, -12.4), (-6.8, 25.6), (60.8, -13.4), (66.4, 16.6))):
        r = 3.; O = B.ecke(x, y, r)[::-1]; O2 = B.ecke(x, y, 3.3)[::-1]; wo = lambda j: math.atan2(*[(O[j][k] + O[(j + 1) % 8][k]) / 2 - (x, y)[k] for k in (1, 0)]); aussen = lambda j: math.cos(wo(j)) * (-1 if i < 2 else 1) > (-.2 if i != 3 else -2)
        B.zug(O, 0, 30.4, D, lambda j, L: [bf(L / 2, 25., .95, 3.6, 1), kranz(L / 2, 25., .95, 3.6, .2, 6), fen(L / 2, 22.3, .55, 1.2, 'r', 1, 1, F), fries(29.3, .1, L - .1, .6, .7)] + ([bf(L / 2, z, .8, 2.2, 1) for z in (5., 11.6, 17.4)] if aussen(j) and j % 2 else []))
        [sims(B, O, z, k=k) for z, k in ((.55, 1), (3.6, 1), (9.95, 1), (16.8, .8), (21.5, 1))]; P = B.ecke(x, y, 2.95)[::-1]; [B.f([(*P[j], 29.9), (*P[(j + 1) % 8], 29.9), (*O2[(j + 1) % 8], 30.5), (*O2[j], 30.5)], H) for j in range(8)]
        B.zug(O2, 30.5, 34.4, D, lambda j, L: [[x_ for k in (-.42, .42) for x_ in fen(L / 2 + k, 31.7, .5, 1.4, 'r', 1, 1, F)], fries(33.3, .1, L - .1, .55, .6)]); sims(B, O2, 30.6); sims(B, O2, 34.2); B.f([(*p, 34.7) for p in O2], 'rf'); krone(B, O2, 34.3, True, .28, .5, 1.6, .75); [knauf(B, *p, 35., 1.6, .24) for p in versatz(O2, .12)]
        if i == 3: B.dreh(x, y, [(34.6, 2.75), (35.2, 2.7), (36.2, 2.2), (37.3, 1.55), (38.3, 1.1), (38.5, 1.2), (38.7, 1.2)], S, 8); B.dreh(x, y, [(38.6, .72), (40., .72)], 'dark', 8); [B.stab((*p, 38.6), (*p, 40.05), .09, 'blei', 6) for p in B.ecke(x, y, .8)]; B.dreh(x, y, [(39.9, 1.15), (40.1, 1.15), (40.7, .55), (42.4, .05)], S, 8); B.fahne(x, y, 42.2, 1.8, 'gold', True)
        elif i == 2: B.pyramide(B.ecke(x, y, 2.75), 34.9, (x, y, 37.4), S)
        else: B.dreh(x, y, [(34.6, 1.1), (35.3, 1.1)], 'blei', 8)
    B.kasten(-7.4, -13.9, 0, 3.2, 3., 22., D, S); B.kasten(-7., 24.1, 0, 2.8, 3., 22., D, S)       # Anschlüsse der Türme an den Bau
    B.zug([(58.2, 18.6), (64., 18.6), (64., 14.6), (58.2, 14.6)], 0, 20., D, lambda i, L: [bf(2.2, z, 1.2, 2.6) for z in (5., 11.6)] if i in (0, 2) else []); B.f([(58.2, 18.8, 20.), (64.3, 18.8, 20.), (64.3, 14.4, 20.), (58.2, 14.4, 20.)], S); [sims(B, [(58.2, y), (64., y)][::k], z, zu=False) for y, k in ((18.6, 1), (14.6, -1)) for z in (3.6, 9.95, 19.7)]
    # ---- Seitenflügel ----
    def fl(n, z, k=True): return lambda L: [fries(z - 1.3, .2, L - .2)] + [t for i in range(n) for u in [.6 + (L - 1.2) * (i + .5) / n] for t in (keller(u) if k else []) + bf(u, 4.5, 1.7, 3.2) + kranz(u, 4.5, 1.7, 3.2) + bf(u, 11.1, 1.6, 3.) + kranz(u, 11.1, 1.6, 3.)]
    def fluegel(a, b, c, d, zt_, zf_, no, nw, cd=0., mw=D, mo=D):       # Längsflügel nach Süden mit dreiteiliger Kopffront: Erkervorbau mit Altan, erhöhter Giebel
        m = (a + b) / 2; P = [(a, c), (a, d), (b, d), (b, c)]; B.wand(P[0], P[1], 0, zt_, mw, [nw]); B.wand(P[2], P[3], 0, zt_, mo, [no]); B.wand(P[3], P[0], 0, zt_, D); us = [2.55, b - a - 2.55]
        B.wand(P[1], P[2], 0, zt_, D, [[x for u in us for x in keller(u) + bf(u, 4.5, 1.7, 3.2) + kranz(u, 4.5, 1.7, 3.2) + bf(u, 11.1, 1.5, 2.9) + kranz(u, 11.1, 1.5, 2.9)], fries(zt_ - 1.3, .2, 5.), fries(zt_ - 1.3, b - a - 5., b - a - .2)]); [sims(B, P, z, zu=False, k=k) for z, k in ((3.6, 1), (9.95, 1), (zt_ - .35, 1.3))]; sims(B, P, .55, [(-.05, -.6), (.16, -.6), (.16, .05), (.02, .2), (-.05, .2)], zu=False)
        B.sattel(a, b, c - cd, d - .32, zt_, zf_, 'blei', .45, False, (0, 6.)); B.f([(a, c, zt_ - .1), (b, c, zt_ - .1), (m, c, zf_ - .05)], D)
        w = 3.; q = [(m - w, d - 5.), (m - w, d + .4), (m + w, d + .4), (m + w, d - 5.)]; zs_, zg_ = zt_ + 1.7, zt_ + 3.5; B.wand(q[0], q[1], 0, zs_, D); B.wand(q[2], q[3], 0, zs_, D); B.giebel(q[1], q[2], 0, zs_, zg_, D, [bf(w, 10.9, 2.5, 4.3, 2, 'hi'), kranz(w, 10.9, 2.5, 4.3, .5), auf(.4, 10.2, .8, zs_ - 11., H), auf(2 * w - .4, 10.2, .8, zs_ - 11., H)]); B.giebel(q[3], q[0], zt_ - 1, zs_, zg_, D)
        B.sattel(m - w, m + w, d - 7., d + .3, zs_, zg_, S, .25, False, (0, 0), False); schraege(B, m - w - .35, m, m + w + .35, zs_ + .12, zg_ + .26, d + .1, d + .72); sims(B, q, .55, [(-.05, -.6), (.16, -.6), (.16, .05), (.02, .2), (-.05, .2)], zu=False)
        for x in (m - w, m + w): B.kasten(x - .4, d - .3, zs_ - 1., .8, .85, 1.9, H); knauf(B, x, d + .12, zs_ + .8, 1.5, .3)
        knauf(B, m, d + .3, zg_ - .1, 1.2, .25); [knauf(B, x, d, zt_, 1.4, .34) for x in (a, b)]
        v = [(m - 2.5, d + .3), (m - 1.45, d + 1.9), (m + 1.45, d + 1.9), (m + 2.5, d + .3)]; B.zug(v, 0, 9.9, D, lambda i, L: [bf(L / 2, 4.5, 1.35 if i == 1 else 1.05, 3.2), kranz(L / 2, 4.5, 1.35 if i == 1 else 1.05, 3.2, .25), fen(L / 2, .95, .85, 1.45, 'r', 1, 1, F), fries(8.8, .1, L - .1, .6, .6)], False); [sims(B, v, z, zu=False, k=k) for z, k in ((3.6, 1), (9.7, 1.2))]; sims(B, v, .55, [(-.05, -.6), (.16, -.6), (.16, .05), (.02, .2), (-.05, .2)], zu=False); B.f([(*p, 10.) for p in v], 'pave'); B.balustrade(versatz(v, .02, False), 10., .95, H, .4, False)
    aus = lambda n, z, zu_: (lambda L: [fries(z - 1.3, .2, L - .2)] + [t for i in range(n) for u in [.6 + (L - 1.2) * (i + .5) / n] for t in ((keller(u) + bf(u, 4.5, 1.7, 3.2) + kranz(u, 4.5, 1.7, 3.2)) if not any(p < u + 1.3 and u - 1.3 < q and h > 4 for p, q, h in zu_) else []) + (bf(u, 11.1, 1.6, 3.) + kranz(u, 11.1, 1.6, 3.) if not any(p < u + 1.3 and u - 1.3 < q and h > 10.7 for p, q, h in zu_) else [])])
    fluegel(-46.4, -30.6, -11., 43.6, 16.8, 20.4, aus(11, 16.8, [(.4, 9.6, 10.6), (19.6, 33., 13.2), (52.6, 55, 20)]), aus(11, 16.8, [(0, 2.5, 20)]), 5.6, mo='bk'); fluegel(83.6, 99.6, -13., 43.2, 16.8, 20.2, aus(11, 16.8, [(53, 57, 20)]), aus(11, 16.8, [(0, 3., 15), (47.4, 57., 10.6)]), mw='bk')
    # Westflügel am Park: Ziegelbau mit Eckbau, daran der niedrigere Verbindungstrakt aus Sandstein
    def lang(a, b, m, n, wd, ra, rb):
        y_, w_, zt_, zf_ = -9.6, -24.2, 17.2, 20.6; zi = lambda k: lambda L: [fries(zt_ - 1.3, .2, L - .2)] + [t for i in range(k) for u in [.8 + (L - 1.6) * (i + .5) / k] for z in (1.6, 6.8, 12.) for t in bf(u, z, 1.5, 2.8) + kranz(u, z, 1.5, 2.8, .3)]
        B.wand((a, y_), (b, y_), 0, zt_, m, [zi(n)]); B.wand((b, w_), (a, w_), 0, zt_, m, [zi(n)]); wd and B.wand((a, w_), (a, y_), 0, zt_, m, [zi(4)]); [B.f([(x, y_, zt_ - .05), (x, w_, zt_ - .05), (x, (y_ + w_) / 2, zf_ - .05)], m) for x in (a, b)]; B.sattel(ra, rb, w_, y_, zt_, zf_, S, .35, True)
        P = [(b, w_), (a, w_), (a, y_), (b, y_)] if wd else None; [sims(B, q, z, zu=False) for q in ([P] if P else [[(a, y_), (b, y_)], [(b, w_), (a, w_)]]) for z in (.6, 5.6, 10.8, 16.8)]
    lang(-100., -62., 'bk', 10, True, -100., -58.4); lang(-47., -4.4, D, 9, False, -50.6, -4.4); T = [(-62.5, -8.8), (-46.6, -8.8), (-46.6, -24.8), (-62.5, -24.8)]
    B.zug(T, 0, 18.2, 'bk', lambda i, L: [fries(16.9, .2, L - .2)] + [t for k in ((0, 1, 2, 3) if i in (0, 2) else ()) for u in [1. + (L - 2) * (k + .5) / 4] for z in (1.6, 6.8, 12.) if not (i == 0 and u > L - 1.2) for t in bf(u, z, 1.6, 2.9) + kranz(u, z, 1.6, 2.9, .3)]); [sims(B, T, z) for z in (.6, 5.6, 10.8, 17.9)]; [B.kasten(x - .45, y - .45, 0, .9, .9, 18.1, D) for x, y in T]; B.pyramide([(-62.8, -8.5), (-46.3, -8.5), (-46.3, -25.1), (-62.8, -25.1)], 18.15, (-54.5, -16.8, 23.4), S, .35)
    # Verbindungsbauten mit Arkadenfenstern zur Front
    def ark(L, tu=(2, 6)):
        n = 9; e = (L - 1.6) / n; t = []
        for i in range(n):
            u = .8 + e * (i + .5); t += bf(u, 4.5, 1.9, 3.3) + kranz(u, 4.5, 1.9, 3.3, .22)
            t += [auf(u, .3, 1.9, 2.75, H), [{'c': 'holz', 's': [{'p': [(u - .7, .35), (u + .7, .35), (u + .7, 2.75), (u - .7, 2.75)]}]}], *[auf(u + k, z, .5, h_, 'holz') for k in (-.34, .34) for z, h_ in ((.5, .75), (1.4, 1.2))]] if i in tu else keller(u)
        return t + [fries(8.7, .4, L - .4, .7, .5)] + [x for i in range(1, n) for x in auf(.8 + e * i, 4.4, .3, 2.3, H)]
    for a, b in ((-31., -4.2), (58.2, 84.)):
        B.wand((a, 42.6), (b, 42.6), 0, 9.6, D, [ark]); B.wand((b, 34.6), (a, 34.6), 0, 9.6, D, [lambda L: [x for i in range(9) for u in [.8 + (L - 1.6) * (i + .5) / 9] for x in bf(u, 4.5, 1.7, 3.2)]]); B.f([(a, 43., 9.75), (b, 43., 9.75), (b, 38.4, 10.5), (a, 38.4, 10.5)], S); B.f([(a, 34.2, 9.75), (b, 34.2, 9.75), (b, 38.4, 10.5), (a, 38.4, 10.5)], S)
        for y, k in ((42.6, 1), (34.6, -1)): q = [(a, y), (b, y)][::k]; [sims(B, q, z, zu=False) for z in (3.6, 9.45)]; sims(B, q, .55, [(-.05, -.6), (.16, -.6), (.16, .05), (.02, .2), (-.05, .2)], zu=False)
        for i in (2, 6):          # Haustüren mit kleinem Altan
            u = a + .8 + (b - a - 1.6) / 9 * (i + .5); B.kasten(u - 1.35, 42.5, 3.15, 2.7, 1.05, .3, H, None, H); [B.kasten(u + k - .15, 42.5, 2.45, .3, .8, .72, H, None, H) for k in (-1.05, 1.05)]; B.balustrade([(u - 1.2, 42.7), (u - 1.2, 43.4), (u + 1.2, 43.4), (u + 1.2, 42.7)], 3.44, .75, H, .4, False); [B.kasten(u - 1.2, 42.5, 0, 2.4, .95 - .35 * k, .16 * (k + 1), H) for k in (0, 1)]
    B.zug([(-31., 23.6), (-4.2, 23.6), (-4.2, 11.), (-31., 11.)], 0, 12.6, D, lambda i, L: [t for k in range(8) for u in [1.5 + (L - 5.) * (k + .5) / 8] for z in (1.6, 7.4) if u < L - 5.4 or i == 2 for t in fen(u, z, 1.5, 2.6, 'r', 2, 2, F)] if i in (0, 2) else []); [sims(B, q, z, zu=False) for q in ([(-31., 23.6), (-4.2, 23.6)], [(-4.2, 11.), (-31., 11.)]) for z in (6., 12.3)]; B.f([(-31., 23.9, 12.7), (-4.2, 23.9, 12.7), (-4.2, 10.7, 12.7), (-31., 10.7, 12.7)], S)
    # jüngere Anbauten im Nordosten: Lehrsaalbau mit Ziegelbrüstungen, heller Hörsaalblock
    Q = [(85., -17.6), (117., -15.6), (118.6, -38.), (100., -41.6), (85., -41.)]; Pg = sg.box(58.2, -47., 97., -11.).difference(sg.Polygon(Q).buffer(-.4)); Pg = max(Pg.geoms, key=lambda g: g.area) if hasattr(Pg, 'geoms') else Pg; Hof = sg.box(68., -40., 82., -22.)
    def lehr(i, L): n = max(1, int(L / 3.2)); return [ges(14.)] + ([t for z in (.5, 4.6, 8.6) for t in auf(L / 2, z, L - .5, .95, 'bk')] + [t for z in (1.6, 5.7, 9.7) for t in reihe(n, z, min(2.5, L / n - .4), 2.2, 'r', .4, nx=2, nz=1, r='ws')(L)] if L > 2 else [])
    Ps = list(sg.polygon.orient(Pg, 1.).exterior.coords)[:-1][::-1]; B.zug(Ps, 0, 14.2, 'be', lehr); B.zug(Ps, 14.2, 14.6, 'blei'); [B.f([(*V[i], 14.25) for i in t], 'rf') for V, T, _ in felder(Pg.difference(Hof)) for t in T]
    B.zug([(68., -40.), (82., -40.), (82., -22.), (68., -22.)], 3.6, 14.25, 'be', lambda i, L: [t for z in (4.6, 8.6) for t in auf(L / 2, z, L - .5, .95, 'bk')] + [t for z in (5.7, 9.7) for t in reihe(int(L / 3.2), z, 2.4, 2.2, 'r', .6, nx=2, nz=1, r='ws')(L)]); B.f([(68., -40., 3.8), (82., -40., 3.8), (82., -22., 3.8), (68., -22., 3.8)], 'rf')
    B.zug(Q if not sg.LinearRing(Q).is_ccw else Q[::-1], 0, 21.4, 'oc', lambda i, L: [ges(21.)] + [t for z in (2., 7., 12., 17.) for t in reihe(max(1, int(L / 4.2)), z, 2.2, 2., 'r', 1., nx=2, nz=1)(L)] if L > 12 else [ges(21.)]); B.f([(*p, 21.2) for p in Q], 'rf'); sims(B, Q if not sg.LinearRing(Q).is_ccw else Q[::-1], 21.4, [(-.1, -.3), (.15, -.3), (.15, .1), (-.35, .1), (-.35, -.3)], 'blei')
    # ---- Sachsenross (1876, Friedrich Wilhelm Wolff) auf der Wiese vor dem Portal: gehört zur Karte des Schlosses wie das Ernst-August-Denkmal zum Bahnhof. Lage aus zwei Rundumfotos (Commons), Netz aus sachsenross_plastik.py
    rx, ry, rw = ROSS; c_, s_ = math.cos(rw), math.sin(rw); W = lambda u, v, z: (rx + u * c_ - v * s_, ry + u * s_ + v * c_, z)
    def block(prof, L, Q, mat):       # Rechteckprofil [(z, Überstand)…]; L, Q = halbe Länge und Breite
        R = [[W(-L - e, Q + e, z), W(L + e, Q + e, z), W(L + e, -Q - e, z), W(-L - e, -Q - e, z)] for z, e in prof]
        for A, C in zip(R, R[1:]): [B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], mat) for i in range(4)]
        B.f(R[-1], mat)
    block([(0, 0), (.2, 0)], 3.35, 2.95, 'dq'); block([(.2, 0), (.4, 0)], 2.65, 2.25, 'dq')
    block([(.4, .22), (.86, .22), (.9, .17), (.98, .13), (1.02, .06), (1.1, .03), (1.12, 0), (2.92, -.05), (2.95, .0), (3.02, .03), (3.08, .13), (3.14, .2), (3.27, .22), (3.3, .19)], 1.45, 1.02, D)
    block([(3.3, 0), (3.36, 0), (3.38, -.03), (3.45, -.03), (3.47, -.06), (3.5, -.06)], 1.32, .78, 'cu')
    r = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sachsenross.npz')); k = '0' if B.karte else ''; B.net.grid([tuple(B.T(W(p[0], -p[1], 3.5 + p[2]))) for p in r['v' + k]], [tuple(int(i) for i in t) for t in r['f' + k]], 'cu', [(float(p[0]), float(p[2])) for p in r['v' + k]], 0, True)
