# Villa Seligmann, Hohenzollernstraße 39 (1903–06, Architekt Hermann Schaedtler), Umriss OSM w186476931, Meter im Achssystem.
# Seiten: +x (ONO) = Hohenzollernstraße mit geschweiftem Giebel und Altan; −y (NNW) = Kleine Pfahlstraße mit Runderker und Terrasse; −x (WSW) = Garten; +y (SSO) = Auffahrt mit Treppenturm und Vorhalle
# Nur angesehen (Wikimedia Commons): Hohenzollernstraße_39.JPG und Villa_Seligmann_Vorderseite (+x), …_Seitenansicht (−y), …_Rückseite (−x), …_Auffahrt (+y). Höhen aus den Fotos über die OSM-Breite geschätzt
# Flügel hinter dem Garten (y > 11,1) und Terrasse stehen auf den Fotos, fehlen aber im OSM-Umriss: Länge geschätzt. Ohne Foto: Fenster unter den Bäumen der Südostecke, Dachinneres, Rückseite des Flügels zum Teil
from modell import *
from modell import _bo
BLICK = 1.1
Z, D, SO, ZT, KU, WS = 'sg', 'sb', 'rst', 'tl', 'cu', 'ws'
ZB, ZK, ZG = 2.0, 10.9, 14.0      # Sockel, Traufe, Mansardknick
def off(P, d):       # Vieleck parallel versetzen (d > 0 nach außen), Ecken bleiben einander zugeordnet
    P = list(sg.polygon.orient(sg.Polygon(P), 1.).exterior.coords)[:-1]; n = len(P); r = []
    for i in range(n):
        a, b, c = (np.array(P[(i + k) % n], float) for k in (-1, 0, 1)); u, v = (b - a) / math.dist(a, b), (c - b) / math.dist(b, c); p, q = np.array([u[1], -u[0]]), np.array([v[1], -v[0]]); r.append(tuple(b + (p + q) * d / (1 + p @ q)))
    return r
def bau(B):
    class Wand:        # Wand mit Bauteilen in Wandmaßen: u von links, z, Ausladung e
        def __init__(s, a, b): s.a = np.array(a, float); s.L = math.dist(a, b); s.u = (np.array(b, float) - s.a) / s.L; s.n = np.array([-s.u[1], s.u[0]]); s.b = b
        def p(s, u, z, e=0.): return (*(s.a + s.u * u + s.n * e), z)
        def block(s, u0, u1, z0, z1, e, mat, tief=.12): B.prisma([s.p(u0, 0, -tief)[:2], s.p(u1, 0, -tief)[:2], s.p(u1, 0, e)[:2], s.p(u0, 0, e)[:2]], z0, z1, mat, None, mat)
        def linie(s, P, w, h, mat=D, zu=False): B.leiste([s.p(u, z) for u, z in P], w, h, mat, (*s.n, 0), zu)
        def pilaster(s, u, w=.85, z0=ZB + .1, z1=ZK - .85, kap=True):
            s.block(u - w / 2, u + w / 2, z0 + .9, z1 - .1, .14, D); s.block(u - w / 2 - .06, u + w / 2 + .06, z0 - .02, z0 + .92, .19, D)
            if kap:
                s.block(u - w / 2 - .05, u + w / 2 + .05, z1 - .55, z1 - .08, .20, D); s.block(u - w / 2 - .14, u + w / 2 + .14, z1 - .1, z1 + .03, .28, D)
                for k in (-1, 1): B.stab(s.p(u + k * w * .46, z1 - .32, .05), s.p(u + k * w * .46, z1 - .32, .30), .17, D, 10)
        def rahmen(s, u, z, w, h, k=.18, art='r', e=.07):      # Gewände und Sohlbank
            o = [q for q in _bo(w + k, h + k / 2, art)]; o = [o[1], *o[2:], o[0]]; s.linie([(u + x, z + y) for x, y in o], k, e); s.block(u - w / 2 - .3, u + w / 2 + .3, z - .16, z - .01, .16, D)
        def haube(s, u, z, w):        # geschweifte Verdachung mit Maske
            P = [(u + x * w / 2, z + y) for x, y in ((-1.18, -.28), (-1.1, .02), (-.72, .08), (-.55, .30), (-.28, .45), (0, .50), (.28, .45), (.55, .30), (.72, .08), (1.1, .02), (1.18, -.28))]; s.linie(P, .15, .20)
            x, y, zz = s.p(u, z + .1, .10); B.dreh(x, y, [(zz - .30, .03), (zz - .18, .14), (zz, .19), (zz + .16, .17), (zz + .28, .05)], D, 8)
        def achse(s, u, oben=True, unten=True, w=1.1, reich=True):
            t = []
            if unten:
                t += fen(u, 3.15, w, 2.3, 'r', 2, 3, WS, None, .08); s.rahmen(u, 3.15, w, 2.3)
                if reich: s.haube(u, 5.72, w + .35); t += auf(u, 2.32, 1.3, .52, D) + [q for k in (-.4, 0, .4) for q in auf(u + k, 2.38, .25, .40, 'dq', 'o')]
            if oben:
                t += fen(u, 7.45, w, 2.05, 'r', 2, 3, WS, None, .08); s.rahmen(u, 7.45, w, 2.05); s.block(u - .2, u + .2, 9.52, 9.86, .16, D); reich and t.extend(auf(u, 6.45, 1.35, .55, D))
            return t
        def sockel(s, us=(), w=1.05, ext=(.12, .12), z1=ZB - .05, tueren=()):
            q = lambda x: s.p(x, 0, .12)[:2]; L = s.L + ext[0] + ext[1]; B.wand(q(-ext[0]), q(s.L + ext[1]), 0, z1, SO, [t for u in us for t in fen(u + ext[0], .55, w, .95, 's', 3, 1, 'iron', None, .05)] + [t for z in (.42, 1.0, 1.55) for t in ges(z)(L) if not us or z < .5])
            for u in us: s.block(u - .11, u + .11, 1.48, 1.85, .20, SO)
        def mauer(s, z0, z1, teile, mat=Z, form=None): B.wand(tuple(s.a), tuple(s.b), z0, z1, mat, teile, form)
    def ring(P, z0, z1, e, mat, oben=None): B.prisma(off(P, e), z0, z1, mat, oben, mat)
    def zahn(W, z, u0=0., u1=None, e=.26, step=.42):       # Zahnschnitt
        L = (u1 if u1 is not None else W.L) - u0; n = int(L / step)
        for i in range(n): u = u0 + L * (i + .5) / n; W.block(u - .10, u + .10, z, z + .19, e, D, 0.02)
    def vase(x, y, z, h, mat=D): B.kasten(x - .27, y - .27, z - .1, .54, .54, .1 + h * .16, mat); B.dreh(x, y, [(z + h * a, h * r) for a, r in ((.15, .13), (.2, .08), (.27, .07), (.36, .15), (.5, .20), (.62, .17), (.68, .10), (.72, .15), (.76, .15), (.82, .08), (.9, .09), (1., .01))], mat, 10)
    def kurve(L, zt, zs, zp, k=.6, n=12):       # Giebelumriss: hohl ansteigende Flanken, Segmentbogen
        m = L / 2; a = m * k; h = zp - zs; R = (a * a + h * h) / 2 / h; fl = [(m * (1 - k) * i / 6, zt + (zs - zt) * (i / 6) ** 2) for i in range(7)]; bg = [(m - a + 2 * a * i / n, zp - R + math.sqrt(max(0, R * R - (a - 2 * a * i / n) ** 2))) for i in range(1, n)]
        return fl + bg + [(L - u, z) for u, z in fl[::-1]]
    def giebel(W, z0, P, teile, t, tiefe=.3, dach=ZT):       # Giebelwand mit Kurvendach dahinter
        zp = max(z for _, z in P); H = zp - z0; W.mauer(z0, zp, teile, Z, [(u, zp - z) for u, z in P] + [(W.L, H), (0, H)])
        for (u, z), (v, y) in zip(P, P[1:]): B.f([W.p(u, z), W.p(v, y), W.p(v, y, -.5), W.p(u, z, -.5)], D); B.f([W.p(u, z - .1, -.45), W.p(v, y - .1, -.45), W.p(v, y - .1, -t), W.p(u, z - .1, -t)], dach)
        B.f(([W.p(u, z, -.5) for u, z in P] + [W.p(W.L, z0, -.5), W.p(0, z0, -.5)])[::-1], Z); B.f(([W.p(u, z - .1, -t) for u, z in P] + [W.p(W.L, z0, -t), W.p(0, z0, -t)])[::-1], dach)
        W.linie([(u, z - .17) for u, z in P], .30, tiefe); W.linie([(u, z - .40) for u, z in P if z - .4 > z0 + .1], .13, tiefe * .5)
    def gaupe(x, y, n, z=11.4, w=1.4, h=2.05, rund=False, t=2.2):    # Kupfergaube mit Bogenfenster
        n = np.array(n, float); u = np.array([n[1], -n[0]]); a, b = np.array([x, y]) - u * w / 2, np.array([x, y]) + u * w / 2; W = Wand(a, b) if (Wand(a, b).n @ n) > 0 else Wand(b, a); o = _bo(w, h, 'b'); P = o[2:][::-1]; P = [(p + w / 2, z + q) for p, q in P]
        W.mauer(z, z + h, fen(w / 2, z + .3, w - .5, h - .55, 'b', 2, 2, WS, None, .06) if not rund else fen(w / 2, z + .35, w - .45, w - .45, 'o', 2, 2, WS, None, .06), KU, [(p, z + h - q) for p, q in P] + [(w, h), (0, h)])
        S = [(0, z), *P, (w, z)]
        for p, q in zip(S, S[1:]): B.f([W.p(*p), W.p(*q), W.p(*q, -t), W.p(*p, -t)], KU)
        W.linie([(p + (p - w / 2) * .06, q + .04) for p, q in [(-.1, z + h - w / 2 - .25), *P, (w + .1, z + h - w / 2 - .25)]], .16, .2, KU); W.block(-.14, w + .14, z - .12, z + .05, .16, KU); c = W.p(w / 2, z + h, .02); B.dreh(c[0], c[1], [(c[2], .10), (c[2] + .12, .13), (c[2] + .3, .05), (c[2] + .42, .01)], KU, 6)
    def bruestung(P, z, zu=False, mat=D, h=1.05):       # Altanbrüstung: Pfosten, durchbrochene Felder mit Ovalen
        for a, b in zip(P, P[1:] + ([P[0]] if zu else [])):
            L = math.dist(a, b); r = min(.55, L * .2); n = max(1, round((L - 2 * r) / .42)); e = (L - 2 * r) / n; B.loch(a, b, z, [(0, 0), (L, 0), (L, h - .12), (0, h - .12)], [[(r + e * (i + .5) + e * .36 * math.cos(t), h * .44 + .27 * math.sin(t)) for t in np.linspace(0, 2 * pi, 11)[:-1]] for i in range(n)], .2, mat)
        for a, b in zip(P, P[1:] + ([P[0]] if zu else [])): W = Wand(a, b); W.block(-.03, W.L + .03, z + h - .13, z + h, .06, mat, .27); W.block(-.02, W.L + .02, z - .02, z + .1, .04, mat, .25)
    # ================= Hauptkörper =================
    M = [(-9.4, -9), (11.5, -9), (11.5, -2), (13, -2), (13, 8.3), (-3.1, 8.3), (-3.1, 11.1), (-9.4, 11.1)]
    E1, E2, NO, WE, S2, S1, ES = Wand((13, 8.3), (13, -2)), Wand((11.5, -2), (11.5, -9)), Wand((11.5, -9), (-9.4, -9)), Wand((-9.4, -9), (-9.4, 11.1)), Wand((4.9, 8.3), (13, 8.3)), Wand((-9.4, 11.1), (-3.1, 11.1)), Wand((13, -2), (11.5, -2))
    E1.mauer(ZB - .1, ZK, [E1.achse(u) for u in (2.0, 5.1, 8.2)]); [E1.pilaster(u) for u in (.5, 3.55, 6.65, 9.8)]; E1.sockel((2.0, 5.1, 8.2)); zahn(E1, 10.36)
    E2.mauer(ZB - .1, ZK, [E2.achse(u, True, False) for u in (1.75, 4.25)]); E2.pilaster(6.4, .8); E2.sockel(); zahn(E2, 10.36); ES.mauer(ZB - .1, ZK, []); ES.sockel(ext=(.12, -.12))
    ax = lambda x: 11.5 - x
    NO.mauer(ZB - .1, ZK, [NO.achse(ax(x)) for x in (6.7, 9.2, -4.45, -6.95)]); [NO.pilaster(ax(x), .8) for x in (10.95, -8.85)]; NO.sockel([ax(x) for x in (6.7, 9.2, -4.45, -6.95)]); zahn(NO, 10.36, 0, 6.2); zahn(NO, 10.36, 14.6)
    WE.mauer(ZB - .1, ZK, [WE.achse(9 - 4.4, True, False, .95, False)] + [WE.achse(9 + y) for y in (3.75, 6.3, 8.95)] + fen(9 + 2.25, 7.9, .32, 1.1, 'r', 1, 1, WS)); WE.pilaster(9 + 10.65, .75); WE.sockel([9 + y for y in (3.75, 6.3, 8.95)]); zahn(WE, 10.36, 0, 6); zahn(WE, 10.36, 10.9)
    S2.mauer(ZB - .1, ZK, [S2.achse(u, True, False) for u in (2.6, 5.7)] + fen(.85, 7.9, .32, 1.1, 'r', 1, 1, WS)); S2.sockel(); S2.pilaster(7.6, .75, 6.0); zahn(S2, 10.36); S1.mauer(ZB - .1, ZK, []); S1.sockel(); zahn(S1, 10.36)
    B.prisma(off(M, .2), ZB - .08, ZB + .1, D, None, D); ring(M, 2.98, 3.08, .07, D); ring(M, 10.0, 10.12, .12, D); ring(M, 10.55, 10.72, .34, D); ring(M, 10.72, ZK, .48, D)
    # Mansarddach
    A, I = off(M, .42), off(M, -1.9); A = [(12.9, y) if x > 13 else (x, y) for x, y in A]      # Straßengiebel steht vor der Dachfläche
    for i in range(len(A)): j = (i + 1) % len(A); B.f([(*A[i], ZK - .02), (*A[j], ZK - .02), (*I[j], ZG), (*I[i], ZG)], ZT)
    for i in range(len(A)): j = (i + 1) % len(A); (A[i][0] > 12.8 and A[j][0] > 12.8) or B.leiste([(*A[i], ZK + .04), (*A[j], ZK + .04)], .16, .16, KU); k = np.array(A[i]) - I[i]; B.leiste([(*A[i], ZK), (*I[i], ZG)], .22, .07, KU, (*(k / 3), 1.))
    ring(I, ZG - .12, ZG + .02, .13, KU); ring(I, ZG + .02, ZG + .2, .24, KU)
    def walm(x0, x1, y0, y1, z, st=.56, laengs=True, mat=ZT):
        h = min(x1 - x0, y1 - y0) / 2; q = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]; zf = z + h * st
        if laengs: a, b = (x0 + h, (y0 + y1) / 2, zf), (x1 - h, (y0 + y1) / 2, zf); F = [(q[0], q[1], b, a), (q[1], q[2], b), (q[2], q[3], a, b), (q[3], q[0], a)]; G = [(q[0], a), (q[3], a), (q[1], b), (q[2], b)]
        else: a, b = ((x0 + x1) / 2, y0 + h, zf), ((x0 + x1) / 2, y1 - h, zf); F = [(q[0], q[1], a), (q[1], q[2], b, a), (q[2], q[3], b), (q[3], q[0], a, b)]; G = [(q[0], a), (q[1], a), (q[2], b), (q[3], b)]
        for f in F: B.f(list(f), mat)
        for g in G + ([(a, b)] if math.dist(a, b) > .1 else []): B.leiste([g[0], g[1]], .26, .09, mat)
        return zf
    zf = walm(-7.62, 9.72, -7.22, 6.52, ZG + .19); walm(1, 11.2, -.2, 6.46, ZG + .18); walm(-7.56, -4.9, 1, 9.3, ZG + .17, laengs=False)
    for x, y, h in ((.1, 1.2, 1.55), (2.1, -3., 1.9)): z = zf - 2.6; B.kasten(x - .85, y - .62, z, 1.7, 1.24, 2.6 + h - .55, D); B.kasten(x - .98, y - .75, zf + h - .62, 1.96, 1.5, .2, D); B.kasten(x - .8, y - .57, zf + h - .42, 1.6, 1.14, .24, SO, 'dark')
    for x, y, n in ((8.0, -8.75, (0, -1)), (-6.1, -8.75, (0, -1)), (11.25, -5.5, (1, 0)), (-9.15, -5.4, (-1, 0)), (-9.15, 5.0, (-1, 0)), (-9.15, 8.0, (-1, 0)), (8.6, 8.05, (0, 1)), (-6.25, 10.85, (0, 1))): gaupe(x + n[0] * .2, y + n[1] * .2, n)
    W = Wand((-.3, -5.1), (-2.5, -5.1)); P = [(1.1 + 1.1 * math.cos(t), 15.3 + .62 * math.sin(t)) for t in np.linspace(pi, 0, 11)]; W.mauer(15.3, 15.92, fen(1.1, 15.36, 1.3, .42, 's', 3, 1, WS), ZT, [(u, 15.92 - z) for u, z in P] + [(2.2, .62), (0, .62)]); [B.f([W.p(*p, .1), W.p(*q, .1), W.p(q[0], q[1] + .1, -1.3), W.p(p[0], p[1] + .1, -1.3)], ZT) for p, q in zip(P, P[1:])]      # Fledermausgaube
    # ================= Straßengiebel (+x) =================
    G1 = Wand((12.96, 8.3), (12.96, -2)); P = kurve(10.3, 11.15, 12.65, 14.25)
    giebel(G1, ZK - .1, P, fen(5.15, 11.45, 1.9, 1.75, 'o', 3, 2, WS, 'hi', .08) + auf(2.75, 11.2, .75, .85, D) + auf(7.55, 11.2, .75, .85, D), 3.2); G1.linie([(5.15 + 1.12 * math.cos(t), 12.33 + 1.02 * math.sin(t)) for t in np.linspace(0, 2 * pi, 21)[:-1]], .22, .12, D, True)
    for u in (3.55, 6.75): G1.block(u - .22, u + .22, ZK - .05, 12.85, .16, D); G1.block(u - .3, u + .3, 12.4, 12.75, .24, D)
    vase(12.75, 3.15, 14.2, 1.65); vase(12.8, 7.95, 11.1, 1.5); vase(12.8, -1.65, 11.1, 1.5); B.kasten(12.45, 7.6, ZK, .7, .7, .2, D); B.kasten(12.45, -2.0, ZK, .7, .7, .2, D)
    # ================= Altan (+x) =================
    EB = [(11.2, -8.2), (14.45, -8.2), (14.45, -1.96), (11.2, -1.96)]; ea, eb, ec = Wand((14.45, -1.96), (14.45, -8.2)), Wand((14.45, -8.2), (11.2, -8.2)), Wand((11.2, -1.96), (14.45, -1.96))
    def stark(W, u, w, h, z=3.2, nx=3):       # großes Rundbogenfenster mit Schlussstein und Maßwerkbrüstung
        t = fen(u, z, w, h, 'b' if w < 2 else 's', nx, 3, WS, 'hi', .09); W.rahmen(u, z, w, h, .22, 'b' if w < 2 else 's'); W.block(u - .2, u + .2, z + h, z + h + .5, .22, D); return t
    def korb(W, u, w, h, z, nx=3):       # Korbbogenfenster
        o = [(-w / 2, 0), (w / 2, 0)] + [(w / 2 * math.cos(pi * i / 14), h - w * .42 + w * .42 * math.sin(pi * i / 14)) for i in range(15)]; g = sg.Polygon(o); S = []
        for i in range(1, nx): x = -w / 2 + w * i / nx; S.append({'z': False, 'p': [(u + x, z), (u + x, z + (g.intersection(sg.LineString([(x, 0), (x, h + 1)])).bounds[3]))]})
        for zz in (.8, h - w * .42): S.append({'z': False, 'p': [(u - w / 2, z + zz), (u + w / 2, z + zz)]})
        W.linie([(u + x * (1 + .2 / w), z + (y + .09 if y else 0)) for x, y in o[1:] + o[:1]], .24, .09); W.block(u - .24, u + .24, z + h - .02, z + h + .55, .24, D); W.block(u - w / 2 - .3, u + w / 2 + .3, z - .14, z - .005, .16, D); x, y, zz = W.p(u, z + h + .28, .22); B.dreh(x, y, [(zz - .28, .04), (zz, .2), (zz + .25, .06)], D, 8)
        return [{'c': 'wn hi r:ws', 's': [{'p': [(u + x, z + y) for x, y in o]}]}, {'c': 'mul r:ws', 's': S, 'b': .1}]
    pan = lambda u, w: auf(u, 2.3, w, .56, D) + [q for i in range(int(w / .36)) for q in auf(u - w / 2 + w * (i + .5) / int(w / .36), 2.36, .23, .44, 'dq', 'o')]
    ea.mauer(ZB - .1, 6.6, korb(ea, 3.12, 2.7, 2.6, 3.2) + pan(3.12, 2.7)); eb.mauer(ZB - .1, 6.6, korb(eb, 1.65, 1.5, 2.5, 3.2, 2) + pan(1.65, 1.6)); ec.mauer(ZB - .1, 6.6, [])
    ea.sockel((1.9, 4.35)); eb.sockel((1.65,), .9); ec.sockel(); [ea.block(u - .28, u + .28, ZB, 6.5, .09, D) for u in (.32, 5.92)]; eb.block(.04, .55, ZB, 6.5, .09, D)
    ring(EB, ZB - .06, ZB + .12, .22, D); ring(EB, 2.99, 3.09, .08, D); ring(EB, 6.45, 6.62, .14, D); ring(EB, 6.62, 6.82, .34, D); ring(EB, 6.82, 7.0, .46, KU)
    bruestung([(12.9, -2.12), (14.3, -2.12), (14.3, -8.05), (11.5, -8.05)], 6.98)
    # ================= Gartenerker (−x) =================
    WB = [(-9.2, -8.92), (-12.8, -8.92), (-14.5, -7.4), (-14.5, -4.4), (-12.8, -2.66), (-9.2, -2.66)]; K = [Wand(WB[i], WB[i + 1]) for i in range(5)]
    for i, (W, w) in enumerate(zip(K, (2.1, 1.15, 1.45, 1.15, .7))): u = 2.0 if i == 0 else W.L / 2; W.mauer(ZB - .1, 6.6, (korb(W, u, w, 2.55, 3.2, 3 if w > 2 else 2) + pan(u, w)) if i < 4 else []); W.sockel((u,) if i < 4 else (), .8, (0.05, .05)); i in (1, 2, 3) and [W.block(q - .14, q + .14, ZB, 6.5, .08, D) for q in (.16, W.L - .16)]
    ring(WB, ZB - .05, ZB + .13, .22, D); ring(WB, 3.0, 3.1, .08, D); ring(WB, 6.46, 6.63, .14, D); ring(WB, 6.63, 6.83, .34, D); ring(WB, 6.83, 7.01, .46, D)
    bruestung([(-9.5, -8.75), (-12.73, -8.75), (-14.33, -7.32), (-14.33, -4.47), (-12.73, -2.93), (-11.3, -2.93)], 6.99)
    # ================= Gartenrisalit (−x) mit Segmentgiebel =================
    R = Wand((-11.2, -2.72), (-11.2, 1.7)); m = R.L / 2; P = [(0, 11.5), (.5, 11.5), (.62, 12.1), *[(m + (m - .62) * math.cos(t), 12.1 + 1.25 * math.sin(t)) for t in np.linspace(pi, 0, 13)[1:-1]], (R.L - .62, 12.1), (R.L - .5, 11.5), (R.L, 11.5)]
    t = fen(m, 3.15, 1.35, 2.5, 'r', 2, 3, WS, 'hi', .08) + pan(m, 1.5) + fen(m, 7.3, 1.35, 2.35, 'b', 2, 3, WS, None, .08) + [q for k in (-.42, .42) for q in fen(m + k, 11.2, .62, 1.3, 'b', 1, 2, WS)] + auf(m, 10.05, 1.9, .5, D)
    giebel(R, ZB - .1, P, t, 4.2, .26); R.rahmen(m, 3.15, 1.35, 2.5); R.haube(m, 5.95, 1.7); R.rahmen(m, 7.3, 1.35, 2.35, .2, 'b'); R.linie([(m + 1.15 * math.cos(t), 9.1 + 1.0 * math.sin(t)) for t in np.linspace(pi, 0, 11)], .2, .16); R.sockel((m,)); [R.pilaster(u, .62) for u in (.42, R.L - .42)]
    for y, s_ in ((-2.72, -1), (1.7, 1)): a, b = ((-9.3, y), (-11.2, y)) if s_ < 0 else ((-11.2, y), (-9.3, y)); W = Wand(a, b); W.mauer(ZB - .1, 11.45, []); W.sockel(ext=(0, .1) if s_ < 0 else (.1, 0))
    B.f([(-11.2, -2.72, 11.45), (-7.2, -2.72, 11.45), (-7.2, 1.7, 11.45), (-11.2, 1.7, 11.45)], KU); [B.f([(-9.3, y, 10.8), (-7.2, y, 10.8), (-7.2, y, 11.45), (-9.3, y, 11.45)], Z) for y in (-2.72, 1.7)]
    RP = [(-11.2, -2.72), (-9, -2.72), (-9, 1.7), (-11.2, 1.7)]; ring(RP, ZB - .04, ZB + .11, .21, D); ring(RP, 10.57, 10.73, .26, D); ring(RP, 10.73, 10.88, .4, D); ring(RP, 2.97, 3.09, .06, D)
    for i in range(9): B.kasten(-12.9 - 0, .75 + .3 * i, 0, 1.55, .32, 1.85 - .2 * i, SO)      # kleine Gartentreppe, vereinfacht
    # ================= Erkerseite (−y): Risalit mit geschweiftem Giebel =================
    N1 = Wand((5.2, -9.5), (-3, -9.5)); P = kurve(8.2, 10.95, 12.55, 14.0, .62); c = 4.1
    giebel(N1, ZB - .1, P, [q for k in (-.78, .78) for q in fen(c + k, 11.15, .78, 1.35, 'r', 2, 2, WS, None, .07)] + auf(c, 12.72, 2.2, .35, D), 3.4); N1.block(c - .2, c + .2, 11.0, 12.7, .18, D); [N1.pilaster(u, .8) for u in (.55, 7.65)]; [N1.pilaster(u, .5) for u in (1.35, 6.85)]; N1.sockel()
    for x, s_ in ((5.2, 1), (-3., -1)): a, b = ((x, -8.8), (x, -9.5)) if s_ > 0 else ((x, -9.5), (x, -8.8)); W = Wand(a, b); W.mauer(ZB - .1, 10.95, []); W.sockel(ext=(0, .1) if s_ > 0 else (.1, 0)); B.f([(x, -9.5, 10.85), (x, -6.6, 10.85), (x, -6.6, 11.0), (x, -9.5, 11.0)], Z)
    for u0, u1 in ((0, 1.65), (6.55, 8.2)):
        for z0, z1, e in ((10.0, 10.12, .22), (10.55, 10.72, .36), (10.72, 10.96, .5)): N1.block(u0 - (.12 if u0 == 0 else 0), u1 + (.12 if u1 > 8 else 0), z0 + .005, z1 + .005, e, D, .5)
    vase(1.1, -9.25, 13.95, 1.75)
    # Runderker: zwei Geschosse, Kupferhaube
    BO = [(3.9, -9.3), (3.9, -10.1), (2.3, -11.6), (-.1, -11.6), (-1.7, -10.05), (-1.7, -9.3)]; K = [Wand(BO[i], BO[i + 1]) for i in range(5)]
    for i, W in enumerate(K):
        u = W.L / 2; W.mauer(ZB - .1, 6.7, (fen(u, 2.15, 1.32, 3.85, 'b', 2, 5, WS, 'hi', .08)) if 0 < i < 4 else []); W.sockel(ext=(.04, .04))
        if 0 < i < 4: W.linie([(u + x, 2.15 + y) for x, y in _bo(1.5, 3.95, 'b')[1:] + _bo(1.5, 3.95, 'b')[:1]], .16, .08); W.block(u - .16, u + .16, 5.95, 6.45, .2, D)
    for x, y in BO[1:5]: B.dreh(x, y, [(2.1, .27), (2.3, .27), (2.4, .2)] + [(2.4 + .29 * i, .235 if i % 2 else .19) for i in range(1, 13)] + [(6.0, .2), (6.15, .3), (6.4, .3)], D, 8)
    q = [(3.9, -9.2)] + BO[1:5] + [(-1.7, -9.2)]; ring(q, 6.4, 6.62, .2, D); ring(q, 6.62, 6.85, .42, D); O = [(3.5, -9.2), (3.5, -9.95), (2.12, -11.2), (.08, -11.2), (-1.3, -9.9), (-1.3, -9.2)]; A2 = off(q, .42); O2 = off(O, 0.); A2, O2 = (sorted(v, key=lambda p: math.atan2(p[1] + 9.2, p[0] - 1.1)) for v in (A2, O2)); [B.f([(*A2[i], 6.84), (*A2[i + 1], 6.84), (*O2[i + 1], 7.3), (*O2[i], 7.3)], 'blei') for i in range(5)]
    for i in range(5):
        W = Wand(O[i], O[i + 1]); u = W.L / 2; W.mauer(6.8, 9.2, fen(u, 7.55, 1.2, 1.2, 'o', 2, 2, WS, 'hi', .07) if 0 < i < 4 else [])
        if 0 < i < 4: W.linie([(u + .7 * math.cos(t), 8.15 + .7 * math.sin(t)) for t in np.linspace(0, 2 * pi, 17)[:-1]], .16, .08, D, True)
    for x, y in O[1:5]: B.dreh(x, y, [(7.2, .18), (7.5, .2), (7.9, .14), (8.3, .2), (8.7, .14), (9.0, .22), (9.15, .22)], D, 8)
    ring(O, 9.08, 9.28, .16, D); ring(O, 9.26, 9.42, .38, KU); c0 = np.array([1.1, -9.3]); pr = [(9.42, 1.14), (9.75, 1.10), (9.95, .98), (10.3, .86), (10.8, .66), (11.05, .40), (11.15, .0)]; RZ = [[(*(c0 + (np.array(p) - c0) * r), z) for p in O2] for z, r in pr]
    for a, b in zip(RZ, RZ[1:]): [B.f([a[i], a[i + 1], b[i + 1], b[i]], KU) for i in range(5)]; [B.leiste([a[i], b[i]], .12, .06, KU, (*(np.array(O2[i]) - c0), 1.5)) for i in range(1, 5) if math.dist(a[i], b[i]) > .05]
    # Terrasse mit Balustrade und zwei Treppenläufen
    x0, x1, y0 = -3.3, 5.5, -14.0; B.kasten(x0, y0, 0, x1 - x0, 4.6, 1.78, SO, 'kc'); B.kasten(x0 - .1, y0 - .1, 1.78, x1 - x0 + .2, 4.72, .15, D, 'kc'); [B.kasten(x - .55, y0 - .03, .5, 1.1, .1, .75, 'dark') for x in (-1.5, 1.1, 3.7)]
    B.balustrade([(x0 + .15, y0 + .12), (x1 - .15, y0 + .12)], 1.93, .95, D, .3, False); [B.balustrade([(x, y0 + 2.1), (x, -9.9)], 1.93, .95, D, .3, False) for x in (x0 + .15, x1 - .15)]
    for s_, x in ((-1, x0), (1, x1)):
        for i in range(10): h = 1.76 - .176 * i; B.kasten(min(x + s_ * .3 * i, x + s_ * .3 * (i + 1)), y0 + .25, 0, .3, 1.6, h, D, 'kc')
        for y in (y0 + .02, y0 + 1.83): B.f([(x, y, 1.9), (x + s_ * 3.05, y, .1), (x + s_ * 3.05, y, .0), (x, y, 0)], SO); B.f([(x, y + .22, 1.9), (x + s_ * 3.05, y + .22, .1), (x + s_ * 3.05, y + .22, 0), (x, y + .22, 0)], SO); B.leiste([(x, y + .11, 2.75), (x + s_ * 3.0, y + .11, .95)], .28, .14, D); B.leiste([(x, y + .11, 1.86), (x + s_ * 3.0, y + .11, .1)], .26, .12, D); [B.stab((x + s_ * (.2 + .3 * i), y + .11, 1.8 - .177 * i), (x + s_ * (.2 + .3 * i), y + .11, 2.62 - .18 * i), .07, D, 6) for i in range(9)]; B.kasten(x + s_ * 3.05 - .2, y - .1, 0, .4, .42, 1.15, D)
    # ================= Treppenturm (+y) =================
    TP = [(-3.1, 5), (4.9, 5), (4.9, 11.6), (-3.1, 11.6)]; TS, TE, TW = Wand((-3.1, 11.6), (4.9, 11.6)), Wand((4.9, 11.6), (4.9, 5)), Wand((-3.1, 5), (-3.1, 11.6)); ZT_ = 12.75
    att = lambda us: [q for u in us for q in fen(u, 11.15, .85, 1.0, 'r', 2, 2, WS)]
    TS.mauer(ZB - .1, ZT_, fen(4.95, 2.95, 1.75, 2.75, 'b', 3, 4, WS, 'hi', .08) + fen(1.55, 5.7, .95, 2.2, 'r', 2, 3, WS) + fen(2.1, 3.4, .35, .8, 'r', 1, 1, WS) + [q for k in (-.52, .52) for q in fen(4.95 + k, 7.3, .8, 2.3, 'r', 2, 3, WS)] + att((1.55, 3.2, 4.95, 6.6)))
    TS.rahmen(4.95, 2.95, 1.75, 2.75, .26, 'b'); TS.block(4.72, 5.18, 5.72, 6.2, .2, D); TS.rahmen(1.55, 5.7, .95, 2.2); TS.rahmen(4.95, 7.3, 1.84, 2.3); TS.sockel((5.2, 2.4)); TE.mauer(ZB - .1, ZT_, att((1.5,))); TE.sockel(); TW.mauer(ZB - .1, ZT_, att((5.3,))); TS.block(.02, .6, ZB, 10.3, .07, D); TS.block(7.1, 7.98, ZB, 10.3, .07, D); TE.block(.02, .7, ZB, 10.3, .07, D)
    [TS.block(u - .22, u + .22, 10.85, 12.4, .07, D) for u in (.3, 2.4, 4.05, 5.8, 7.7)]; [TE.block(u - .2, u + .2, 10.85, 12.4, .07, D) for u in (.3, 2.75)]
    ring(TP, ZB - .07, ZB + .11, .21, D); ring(TP, 10.45, 10.66, .13, D); ring(TP, 10.66, 10.84, .27, D); ring(TP, 12.4, 12.58, .16, D); ring(TP, 12.58, ZT_ + .02, .36, D)
    A, I = off(TP, .32), off(TP, -1.35)
    for i in range(4): j = (i + 1) % 4; B.f([(*A[i], ZT_), (*A[j], ZT_), (*I[j], 15.5), (*I[i], 15.5)], ZT); k = np.array(A[i]) - I[i]; B.leiste([(*A[i], ZT_), (*I[i], 15.5)], .22, .08, ZT, (*(k / 2), 1.)); B.leiste([(*A[i], ZT_ + .06), (*A[j], ZT_ + .06)], .14, .14, KU)
    ring(I, 15.42, 15.58, .12, KU); ring(I, 15.58, 15.74, .24, KU); z = walm(-1.85, 3.65, 6.25, 10.35, 15.73, .72); B.dreh(.9, 8.3, [(z - .35, .62), (z - .1, .5), (z + .1, .3), (z + .3, .26), (z + .35, .4), (z + .5, .42), (z + .75, .24), (z + 1.0, .22), (z + 1.08, .32), (z + 1.3, .2), (z + 1.6, .06), (z + 1.9, .05), (z + 2.0, .14), (z + 2.12, .13), (z + 2.2, .02)], KU, 8); zmax = z
    gaupe(.9, 11.27, (0, 1), 14.0, 1.5, 1.75, True, 1.9); gaupe(4.57, 8.3, (1, 0), 14.0, 1.5, 1.75, True, 1.9); gaupe(-2.77, 8.3, (-1, 0), 14.0, 1.5, 1.75, True, 1.9)
    # ================= Vorhalle an der Auffahrt (+y) =================
    zb = .8; zd = 5.15; L = 6.8; PH = [(4.8, 8.2), (11.7, 8.2), (11.7, 11.3), (4.8, 11.3)]
    B.loch((4.9, 11.3), (11.7, 11.3), 0, [(0, 0), (L, 0), (L, zd), (0, zd)], [oeff(4.75, zb, 1.95, 3.5, 'b'), oeff(1.75, 2.55, 1.6, 1.95, 'b')], .5, Z); B.loch((11.7, 11.3), (11.7, 8.3), 0, [(0, 0), (3, 0), (3, zd), (0, zd)], [oeff(1.5, zb, 1.8, 3.5, 'b')], .5, Z)
    W = Wand((4.9, 11.3), (11.7, 11.3)); V = Wand((11.7, 11.3), (11.7, 8.3)); B.wand((5.6, 10.98), (7.7, 10.98), 2.3, 4.8, D, fen(1.05, .25 + 2.3, 1.75, 2.1, 'b', 4, 5, 'iron', 'dim', .05)); B.kasten(8.0, 8.3, 0, .25, 2.75, zd, Z); B.kasten(8.1, 8.25, 0, 3.55, 3.0, zb, SO, 'kc'); B.kasten(4.9, 8.25, 4.9, 6.75, 2.95, .3, Z)
    B.wand((8.25, 8.95), (11.25, 8.95), zb - .05, 4.95, D, fen(1.45, zb + .02, 1.65, 3.25, 'b', 2, 4, 'holz', 'hi', .1)); B.leiste([(9.7 + x, 8.96, zb + y) for x, y in _bo(1.95, 3.4, 'b')[1:] + _bo(1.95, 3.4, 'b')[:1]], .22, .14, D, (0, 1, 0)); B.dreh(9.7, 9.9, [(4.05, .04), (4.1, .16), (4.4, .2), (4.55, .16), (4.65, .03)], 'lampe', 6, None, 1.); B.stab((9.7, 9.9, 4.6), (9.7, 9.9, 4.95), .02, 'iron', 4)
    for w_, u, z, w, h in ((W, 4.75, zb, 1.95, 3.5), (V, 1.5, zb, 1.8, 3.5), (W, 1.75, 2.55, 1.6, 1.95)): o = _bo(w + .28, h + .14, 'b'); w_.linie([(u + x, z + y) for x, y in o[1:] + o[:1]], .24, .08); w_.block(u - .19, u + .19, z + h, z + h + .5, .17, D)
    W.block(.8, 2.7, 2.35, 2.52, .14, D); [W.block(a, b, 0, 4.7, .07, D) for a, b in ((3.0, 3.4), (6.15, 6.78))]; [V.block(a, b, 0, 4.7, .07, D) for a, b in ((.02, .35), (2.65, 2.98))]
    for i in range(4): e = .32 * (4 - i); B.kasten(9.65 - 1.35 - e * .5, 11.25, 0, 2.7 + e, .1 + e, .2 * (i + 1) - .015, D, 'kc'); B.kasten(11.65, 9.8 - 1.0 - .1 * (4 - i), 0, .1 + e, 2.0 + .2 * (4 - i), .2 * (i + 1) - .02, D, 'kc')
    ring(PH, 4.7, 4.86, .12, D); ring(PH, 5.02, 5.2, .3, D); A = [(4.95, 11.62), (12.02, 11.62), (12.02, 8.35)]; I = [(4.95, 10.7), (11.1, 10.7), (11.1, 8.35)]; [B.f([(*A[i], 5.2), (*A[i + 1], 5.2), (*I[i + 1], 5.9), (*I[i], 5.9)], ZT) for i in (0, 1)]; B.f([(4.95, 8.25, 5.89), (11.1, 8.25, 5.89), (11.1, 10.7, 5.89), (4.95, 10.7, 5.89)], 'kc'); B.leiste([(*A[0], 5.24), (*A[1], 5.24), (*A[2], 5.24)], .14, .14, KU); B.leiste([(*A[1], 5.22), (*I[1], 5.92)], .2, .07, ZT, (.6, .6, 1)); B.f([(12.02, 8.35, 5.2), (11.1, 8.35, 5.9), (11.1, 8.35, 5.2)], ZT)
    for a, b in zip(I, I[1:]):
        L_ = math.dist(a, b); n = int(L_ / .16); [B.stab((*a, h), (*b, h), .03, KU, 5) for h in (6.0, 6.85)]
        for i in range(n + 1): p = np.array(a) + (np.array(b) - a) * i / n; B.stab((*p, 5.88), (*p, 6.85), .035 if i % 8 == 0 else .014, KU, 4)
    # ================= Gartenflügel (y > 11,1), eingeschossig =================
    y1 = 17.2; FP = [(-9.4, 10.9), (-3.1, 10.9), (-3.1, y1), (-9.4, y1)]; FW, FS, FE = Wand((-9.4, 10.9), (-9.4, y1)), Wand((-9.4, y1), (-3.1, y1)), Wand((-3.1, y1), (-3.1, 10.9)); zw = 6.75
    FW.mauer(ZB - .1, zw, [FW.achse(u, False) for u in (2.0, 4.5)]); FW.sockel((2.0, 4.5)); FS.mauer(ZB - .1, zw, [FS.achse(u, False, reich=False) for u in (2.0, 4.3)]); FS.sockel((2.0, 4.3)); FE.mauer(ZB - .1, zw, tuer(4.6, 2.02, 1.05, 2.5, 'r', 'holz')); FE.sockel()
    [w_.block(a, b, ZB, 6.3, .08, D) for w_, a, b in ((FW, 5.55, 6.28), (FS, .02, .75), (FS, 5.55, 6.28), (FE, .02, .75))]; FE.linie([(4.0, 2.05), (4.0, 4.62), (5.2, 4.62), (5.2, 2.05)], .16, .08)
    ring(FP, ZB - .055, ZB + .125, .2, D); ring(FP, 6.3, 6.42, .1, D); ring(FP, 6.52, zw + .02, .36, D); A, I = off(FP, .32), [(-7.9, 10.9), (-4.6, 10.9), (-4.6, y1 - 1.5), (-7.9, y1 - 1.5)]; A, I = sorted(A), sorted(I); o = (0, 1, 3, 2)
    for i in range(4): a, b = o[i], o[(i + 1) % 4]; B.f([(*A[a], zw), (*A[b], zw), (*I[b], 8.35), (*I[a], 8.35)], ZT); B.leiste([(*A[a], zw + .06), (*A[b], zw + .06)], .14, .14, KU)
    ring(I and [I[k] for k in o], 8.28, 8.42, .1, 'blei'); walm(-7.95, -4.55, 10.8, y1 - 1.45, 8.41, .2, False, 'blei')
    GF = Wand((-8.75, y1 + .27), (-3.75, y1 + .27)); m = 2.5; giebel(GF, zw, [(m + 2.5 * math.cos(t), 7.15 + 2.0 * math.sin(t)) for t in np.linspace(pi, 0, 15)], [q for k, h in ((-.72, 1.1), (0, 1.45), (.72, 1.1)) for q in fen(m + k, 7.05, .55, h, 'r' if k else 'b', 1, 2, WS)], 2.9, .16, 'blei')
    # Seitentür mit Kupferdach und Freitreppe
    B.kasten(-3.15, 11.72, 0, 1.75, 1.75, 1.92, SO, 'kc'); [B.kasten(-3.0, 13.47 + .3 * i, 0, 1.45, .31, 1.92 - .19 * (i + 1), D, 'kc') for i in range(9)]
    for z in (2.0, 2.85): B.stab((-1.5, 11.75, z), (-1.5, 13.45, z), .025, 'iron', 5); B.stab((-1.62, 13.45, z), (-1.62, 16.1, z - 1.72), .025, 'iron', 5)
    [B.stab((-1.5, 11.8 + .2 * i, 1.9), (-1.5, 11.8 + .2 * i, 2.85), .014, 'iron', 4) for i in range(9)]; [B.stab((-1.62, 13.5 + .26 * i, 1.75 - .169 * i), (-1.62, 13.5 + .26 * i, 2.82 - .169 * i), .014, 'iron', 4) for i in range(11)]
    q = [(-3.15, 11.65), (-1.2, 11.65), (-1.2, 13.65), (-3.15, 13.65)]; B.prisma(q, 4.95, 5.12, KU, None, KU); [B.f([(*q[i], 5.1), (*q[(i + 1) % 4], 5.1), (-2.9, 12.1, 5.75)], KU) for i in range(4)]; [B.stab((-1.3, y, 1.9), (-1.3, y, 4.97), .045, 'iron', 6) for y in (13.5,)]; B.stab((-3.1, 13.5, 4.0), (-1.4, 13.5, 4.95), .035, 'iron', 5)
