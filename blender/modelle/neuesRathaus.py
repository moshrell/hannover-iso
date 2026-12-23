# Neues Rathaus (Eggert/Halmhuber, 1901–13): Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -1.1
def bau(B):
    D, H, S, K, R = 'sg', 'st', 'tl', 'cu', 'gru'
    GI = [(1, 0), (1, .1), (.93, .13), (.8, .22), (.66, .38), (.56, .54), (.5, .66), (.5, .72), (.42, .75), (.36, .84), (.24, .93), (.1, .98), (0, 1)]
    def fe(u, z, w, h, art='b', nx=2, lit=None, quad=True, r=R):       # Fenster mit verzahnter Werksteinrahmung
        return [*fen(u, z, w, h, art, nx, max(2, round(h / .95)), r, lit), *bogen(u, z, w, h, .2, art), *([q for s in (-1, 1) for k in range(int((h - w * .4) / .62)) for q in auf(u + s * (w / 2 + (.42 if k % 2 else .3)), z + .62 * k, .84 if k % 2 else .6, .4, H)] if quad else []), *auf(u, z - .28, w + .9, .26, H)]
    def zier(u, z, w):      # Kielbogen mit Kreuzblume
        return lin([(u - w / 2, z), (u - w * .3, z + w * .3), (u - w * .1, z + w * .42), (u, z + w * .8), (u + w * .1, z + w * .42), (u + w * .3, z + w * .3), (u + w / 2, z)]) + auf(u, z + w * .72, .4, .5, H, 'o')
    gem = lambda z: [ges(.9), *[ges(v) for v in (8., 8.6)], ges(z - .9), ges(z - .2)]
    def fug(L, lo=()): return fugen((1.6, 2.3, 3., 3.7, 4.4, 5.1, 5.8, 6.5, 7.2), L, lo)
    def giebel_(a, b, z0, zt, zf, teile=(), kern=D, tiefe=6., dach=True, spitze=True, rand=H, P=None):      # geschweifter Giebel mit Abdeckung und Querdach dahinter
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]]); w = L / 2; h = zf - zt; G = P or GI; pr = [(w + s * x * w, zf - (zt + y * h)) for s, liste in ((-1, G), (1, G[::-1][1:])) for x, y in liste]; B.wand(a, b, z0, zf, kern, teile, pr + [(L, zf - z0), (0, zf - z0)])
        c = [(*(a + u * p[0] - m * .15), zf - p[1] + .12) for p in pr]; B.leiste(c, .75, .22, rand, None); B.leiste([(*(a + u * p[0] + m * .06), zf - p[1] - .12) for p in pr], .26, .18, rand, (*m, 0)); B.wand(b - m * .7, a - m * .7, zt - .3, zf, kern, [], [(L - p[0], p[1]) for p in pr[::-1]] + [(L, zf - zt + .3), (0, zf - zt + .3)])
        if spitze:
            M = (a + b) / 2 - m * .15; B.dreh(*M, [(zf, .5), (zf + .5, .42), (zf + .9, .7), (zf + 1.3, .62), (zf + 1.7, .2), (zf + 2.5, .05)], rand, 8)
            for p in (a + u * .3, b - u * .3): q = p - m * .15; B.kasten(q[0] - .35, q[1] - .35, zt, .7, .7, h * .16, rand); B.pyramide([(q[0] - .35, q[1] + .35), (q[0] + .35, q[1] + .35), (q[0] + .35, q[1] - .35), (q[0] - .35, q[1] - .35)], zt + h * .16, (*q, zt + h * .16 + 1.9), rand, .08)
        if dach:
            zr = zt + h * .72; M = (a + b) / 2
            for p, k in ((a, 1), (b, -1)): f = [(*(p - m * .3), zt), (*(M - m * .3), zr), (*(M - m * tiefe), zr), (*(p - m * tiefe), zt)]; B.f(f[::-1] if k > 0 else f, S)
            B.leiste([(*(M - m * .4), zr), (*(M - m * tiefe), zr)], .35, .14, S)
    def gaube_(p, n, z, b=2.3, h=2.2, sp=1.5, t=4.2):       # steinerne Dachgaube mit Ziergiebel
        n = np.array(n, float); u = np.array([n[1], -n[0]]); a, c = np.array(p) - u * b / 2, np.array(p) + u * b / 2; a, c = (a, c) if _aus(a, c, n) else (c, a); G = [(1, 0), (1, .2), (.8, .3), (.55, .62), (.3, .8), (.14, .95), (0, 1)]; giebel_(a, c, z, z + h, z + h + sp + .8, [*fe(b / 2, z + .35, b * .42, h - .1, 'b', 2, None, False), *auf(.2, z, .3, h, H), *auf(b - .2, z, .3, h, H)], D, t * .9, True, False, H, G)
        for q in (a, c): B.f([(*q, z), (*(q - n * t), z), (*(q - n * t), z + h), (*q, z + h)], D); B.f([(*q, z + h), (*(q - n * t), z + h), (*(q - n * t), z), (*q, z)], D)
        M = np.array(p) - n * .15; B.dreh(*M, [(z + h + sp + .8, .2), (z + h + sp + 1.2, .3), (z + h + sp + 1.9, .04)], H, 7)
    def reiter(x, y, z, r=.9, h=5.):        # Dachreiter aus Kupfer
        O = B.ecke(x, y, r)[::-1]; B.zug(O, z, z + h * .3, K, lambda i, L: lam(L / 2, z + .3, L * .6, h * .2, 'b')); B.dreh(x, y, [(z + h * .3, r * 1.3), (z + h * .36, r * 1.25), (z + h * .5, r * .75), (z + h * .56, r * .4), (z + h * .7, r * .16), (z + h, .03)], K, 8)
    x0, x1, y0, y1 = -65., 64.2, -33.2, 32.6; zt, zf = 21.4, 30.6; t = 13.4
    # ================= Flügel =================
    def wand4(n, og=3): return lambda L: [*gem(zt), ges(15.6), *fug(L, [((L) * (i + .5) / n, 3.2) for i in range(n)])] + [q for i in range(n) for u in [L * (i + .5) / n] for q in [*fe(u, 1.6, 1.7, 1.6, 's', 2, None, False), *fe(u, 4.2, 1.8, 3.1, 'b', 2), *fe(u, 10., 1.8, 3.6, 'b', 2), *fe(u, 16.4, 1.6, 2.8, 'b', 2)]]
    # Nord-, Ost-, Westflügel
    B.wand((-21.6, y0 + 1.4), (x0 + 13., y0 + 1.4), 0, zt, D, [wand4(8)]); B.wand((x1 - 13., y0 + 1.4), (21.4, y0 + 1.4), 0, zt, D, [wand4(8)])
    for x, s in ((x0, -1), (x1, 1)):
        for a, b in ((y0 + 11.6, -6.), (6., y1 - 11.6)): p, q = ((x - s * 1., a), (x - s * 1., b)) if s < 0 else ((x - s * 1., b), (x - s * 1., a)); B.wand(p, q, 0, zt, D, [wand4(4)])
        # Mittelrisalit mit Zwillingsgiebel
        p, q = ((x, -6.4), (x, 6.4)) if s < 0 else ((x, 6.4), (x, -6.4)); giebel_(p, q, 0, zt + 1.4, 38.6, [*gem(zt), ges(15.6), *fug(12.8, [(2.9, 3.4), (6.4, 3.4), (9.9, 3.4)]), *[v for u in (2.9, 6.4, 9.9) for v in [*fe(u, 1.6, 1.7, 1.6, 's', 2, None, False), *fe(u, 4.2, 1.8, 3.1, 'b', 2), *fe(u, 10., 1.8, 4.2, 'b', 2), *zier(u, 14.3, 2.6), *fe(u, 16.4, 1.6, 2.8, 'b', 2)]], *[v for u in (4.6, 8.2) for v in fe(u, 24., 1.5, 3., 'b', 2)], *fe(6.4, 29., 1.3, 2.6, 'b', 2), ges(28.), ges(33.)], D, 14.)
        for y in (-6.2, 6.2): B.kasten(x - 1.1 + (0 if s < 0 else -0.), y - .7, 0, 2.2, 1.4, zt + 1.2, H)
        for y in (-18., -13.6, -9.6, 9.6, 13.6, 18.): gaube_((x - s * 1.2, y), (s, 0), zt - .2)
    for s in (-1, 1): [gaube_((s * xx, y0 + 1.6), (0, -1), zt - .2) for xx in (25., 30.2, 35.4, 40.6, 45.8)]
    # Dächer der Flügel (Sattel), Ecken als Kehlen
    yn, ys = (y0 + 1.4 - 0, y0 + 1.4 + t), (y1 - t - .4, y1 - .4); xw, xe = (x0 + 1., x0 + 1. + t), (x1 - 1. - t, x1 - 1.)
    B.sattel(xw[0] + 2, xe[1] - 2, yn[0], yn[1], zt, zf, S, .5); B.sattel(xw[0] + 2, xe[1] - 2, ys[0], ys[1], zt, zf, S, .5); B.sattel(xw[0], xw[1], y0 + 3, y1 - 3, zt, zf, S, .5, False); B.sattel(xe[0], xe[1], y0 + 3, y1 - 3, zt, zf, S, .5, False)
    # Eckpavillons mit geschweiften Giebeln an beiden Seiten
    for sx, xa, xb in ((-1, x0, x0 + 13.), (1, x1 - 13., x1)):
        for sy, ya, yb in ((-1, y0, y0 + 12.), (1, y1 - 12., y1)):
            te = lambda L: [*gem(zt), ges(15.6), *fug(L, [(L * .27, 3.4), (L * .73, 3.4)]), *[v for u in (L * .27, L * .73) for v in [*fe(u, 1.6, 1.7, 1.6, 's', 2, None, False), *fe(u, 4.2, 1.8, 3.1, 'b', 2), *fe(u, 10., 1.8, 3.6, 'b', 2)]], *[v for u in (L * .22, L * .5, L * .78) for v in fe(u, 16.4, 1.5, 2.8, 'b', 2)], *fe(L / 2, 22.6, 1.5, 2.8, 'b', 2), *zier(L / 2, 25.3, 2.6), *auf(L / 2, 29.4, 1., 1.6, H, 'b'), ges(28.4)]
            y = ya if sy < 0 else yb; p, q = ((xb, y), (xa, y)) if sy < 0 else ((xa, y), (xb, y)); giebel_(p, q, 0, zt + .3, 33.6, [te], D, 11.5)
            x = xa if sx < 0 else xb; p, q = ((x, ya), (x, yb)) if sx < 0 else ((x, yb), (x, ya)); giebel_(p, q, 0, zt + .3, 33., [te], D, 11.5)
            xi = xb if sx < 0 else xa; yi = yb if sy < 0 else ya; p, q = ((xi, yb), (xi, ya)); p, q = (p, q) if sx < 0 else (q, p); B.wand(p, q, 0, zt, D); p, q = ((xa, yi), (xb, yi)); p, q = (p, q) if sy < 0 else (q, p); B.wand(p, q, 0, zt, D)
            B.kasten(x - .65, y - .65, 0, 1.3, 1.3, zt + .4, H); B.pyramide([(x - .5, y + .5), (x + .5, y + .5), (x + .5, y - .5), (x - .5, y - .5)], zt + .4, (x, y, zt + 5.4), H, .1)
    # Höfe
    hw = lambda n: (lambda L: [ges(8.), ges(15.6), ges(zt - .3), *[q for i in range(n) for u in [L * (i + .5) / n] for q in [*fen(u, 2., 1.6, 4., 'b', 2, 4, R), *bogen(u, 2., 1.6, 4., .2), *fen(u, 9.4, 1.6, 4.2, 'b', 2, 4, R), *bogen(u, 9.4, 1.6, 4.2, .2), *fen(u, 16.4, 1.5, 2.8, 'b', 2, 3, R)]]])
    for xa, xb in ((xw[1], -32.), (32., xe[0])):
        E = [(xb, ys[0]), (xa, ys[0]), (xa, yn[1]), (xb, yn[1])]; [B.wand(E[i], E[(i + 1) % 4], 0, zt, 'plg', [hw(5 if i % 2 == 0 else 8)]) for i in range(4)]; B.f([(xa, ys[0], .05), (xb, ys[0], .05), (xb, yn[1], .05), (xa, yn[1], .05)], 'pave')
        xi = xa if xa < 0 else xb; s = 1 if xa < 0 else -1; q = [(xi, 7.), (xi + s * 5., 7.), (xi + s * 5., -7.), (xi, -7.)]; q = q if s > 0 else q[::-1]; B.zug(q, 0, zt, 'plg', lambda i, L: hw(4 if L > 8 else 1)(L), False); [B.f([(xi, v * 7.3, zt - .2), (xi + s * 5.4, v * 7.3, zt - .2), (xi + s * 1.4, 0, 28.6), (xi - s * 6., 0, 28.6)][::1 if (v * s) > 0 else -1], S) for v in (1, -1)]; B.f([(xi + s * 5.4, 7.3, zt - .2), (xi + s * 5.4, -7.3, zt - .2), (xi + s * 1.4, 0, 28.6)][::s], S)
        for y in (-9.4, 9.4): O = B.ecke(xi + s * 1.6, y, 1.9)[::-1]; B.zug(O, 0, 22.6, 'plg', lambda i, L: [ges(8.), ges(15.6), ges(22.4), *[q for z in (3., 10., 17.) for q in fen(L / 2, z, .8, 2.6, 'b', 1, 3, R)]]); B.dreh(xi + s * 1.6, y, [(22.6, 2.3), (23., 2.3), (23.6, 2.35), (25.2, 1.7), (26.2, .7), (27., .3), (29.4, .03)], K, 8)
    # Mittelbau: Zwischentrakte zum Turm, Glasdächer
    for s in (-1, 1): B.wand(*[((s * 32., ys[0]), (s * 32., yn[1])), ((s * 32., yn[1]), (s * 32., ys[0]))][s < 0], 0, zt, 'plg', [hw(8)])
    B.f([(-32., ys[0], zt - .4), (32., ys[0], zt - .4), (32., yn[1], zt - .4), (-32., yn[1], zt - .4)], 'rf')
    for xa, xb in ((-32., -26.), (26., 32.)): B.sattel(xa, xb, yn[1] - 2, ys[0] + 2, zt - .3, 25.4, S, .3, False)
    B.zug([(-25., 16.), (-15.4, 16.), (-15.4, -14.), (-25., -14.)], zt - .4, zt + .8, 'zugd'); [B.f([(a, 16.2, zt + .8), (-20.2, 16.2, zt + 3.4), (-20.2, -14.2, zt + 3.4), (a, -14.2, zt + .8)][::k], 'glh', .4) for a, k in ((-25.2, -1), (-15.2, 1))]; [B.leiste([(-25.2, y, zt + .85), (-20.2, y, zt + 3.45), (-15.2, y, zt + .85)], .1, .1, 'ws') for y in np.linspace(-14, 16, 13)]
    B.kasten(16., -12., zt - .4, 8.6, 9., 2.4, 'zugd', 'rf'); B.kasten(17., 2., zt - .4, 6., 10., 1.6, 'zugs', 'rf'); [B.dreh(18.4 + (k % 3) * 1.9, 4. + (k // 3) * 2.6, [(zt + 1.2, .7), (zt + 1.8, .7)], 'dark', 12) for k in range(9)]
    # ================= Südfront (Maschpark) =================
    ym = 41.; XM = 19.; zm = 24.8
    def seit(L): return [*gem(zt), *fug(L, [(L * (i + .5) / 3, 3.4) for i in range(3)])] + [q for i in range(3) for u in [L * (i + .5) / 3] for q in [*fe(u, 1.6, 2., 4.8, 'b', 2), *auf(u, 9.6, 4.4, 8.6, H, 'b'), *[v for k in (-.95, .95) for v in fen(u + k, 10., 1.6, 4.6, 'b', 2, 4, R, 'hi') + bogen(u + k, 10., 1.6, 4.6, .15)], *fen(u, 14.9, 1.5, 1.5, 'o', 2, 2, R, 'hi'), *bogen(u, 9.8, 3.8, 7.4, .3), *bogen(u, 9.8, 3.8, 7.4, .65), *zier(u, 17.2, 3.4)]]
    B.wand((-36., y1 + .6), (-XM, y1 + .6), 0, zt, D, [seit]); B.wand((XM, y1 + .6), (35.6, y1 + .6), 0, zt, D, [seit]); [gaube_((s * x, y1 + .4), (0, 1), zt - .2, 2.6, 2.6, 2.) for s in (-1, 1) for x in (21.8, 27.4, 33.)]
    for p, q in (((-52., y1 + .6), (-45.8, y1 + .6)), ((45.4, y1 + .6), (51.4, y1 + .6))): B.wand(p, q, 0, zt, D, [wand4(2)])
    def mitte(L):
        us = [L / 2 + k * 11.4 for k in (-1, 0, 1)]; t = [ges(.9), ges(8.6), ges(9.2), ges(20.4), ges(21.2), ges(zm - .3), *fug(L, [(u, 7.6) for u in us])]
        for u in us:
            t += [*auf(u, .2, 6.2, 7.6, H, 'b'), *tuer(u, .3, 4.4, 6.6, 'b', 'dark'), *fen(u, .4, 3.8, 3.4, 'r', 4, 2, 'holz', 'hi'), *[q for k in (.3, .7, 1.1) for q in bogen(u, .3, 4.4, 6.6, k)]]
            t += [*auf(u, 9.8, 8., 9.8, H, 'b'), *fen(u, 10.2, 5., 4.4, 'r', 4, 4, R, 'hi'), *fen(u, 14.75, 5., 2.5, 'b', 6, 2, R, 'hi'), *[q for i in range(9) for q in fen(u + 3.05 * math.cos(pi * (i + .5) / 9), 14.8 + 3.05 * math.sin(pi * (i + .5) / 9) - .4, .8, .8, 'o', 1, 1, R, 'hi')], *[q for k in (.2, 1.15, 1.5) for q in bogen(u, 10.2, 5., 7.05, k)], *zier(u, 18.6, 3.2)]
            t += [q for k in (-2.4, 0, 2.4) for q in fen(u + k, 21.9, 1.9, 2.2, 'r', 2, 3, R) + auf(u + k - 1.2, 21.6, .4, 2.8, H)] + auf(u + 3.6, 21.6, .4, 2.8, H)
        for v in (1.1, L / 2 - 5.7, L / 2 + 5.7, L - 1.1): t += auf(v, 0, 1.7, zm - .4, H)
        return t
    B.wand((-XM, ym), (XM, ym), 0, zm, D, [mitte]); [B.wand(p, q, 0, zm, D, [lambda L: [*gem(zm), ges(20.4), *fe(L / 2, 10.4, 2., 5., 'b', 2), *fe(L / 2, 2., 1.8, 4., 'b', 2), *fen(L / 2, 21.9, 1.9, 2.2, 'r', 2, 3, R)]]) for p, q in (((-XM, y1 - 1), (-XM, ym)), ((XM, ym), (XM, y1 - 1)))]
    for x in (-XM + 1.1, -5.7, 5.7, XM - 1.1):
        B.kasten(x - .95, ym, 0, 1.9, 1.1, 9.2, H); B.saeule(x, ym + .55, 9.2, 15.6, .5, H); figur(B, x, ym + .55, 15.6, 3.4, 'dh'); B.kasten(x - .6, ym, 19.4, 1.2, .9, 5.4, H); B.dreh(x, ym + .3, [(zm, .5), (zm + .8, .42), (zm + 1.2, .6), (zm + 1.9, .2), (zm + 3., .05)], H, 8)
    B.sattel(-XM, XM, ys[0], ym, zm, 36.4, S, .5); 
    for s in (-1, 1): B.giebel(*[((s * XM, ym), (s * XM, ys[0])), ((s * XM, ys[0]), (s * XM, ym))][s < 0], zt - 2, zm, 36.4, D, [fe(11., 28., 1.6, 3., 'b', 2)]); yq = (ys[0] + ym) / 2; B.leiste([(s * (XM + .1), ys[0] - .3, zm), (s * (XM + .1), yq, 36.9), (s * (XM + .1), ym + .3, zm)], .7, .4, H, (s, 0, 0)); O = B.ecke(s * XM, yq, .9)[::-1]; B.zug(O, 33., 39.6, H); B.dreh(s * XM, yq, [(39.6, 1.1), (40., 1.1), (40.6, 1.), (41.6, .5), (42.2, .16), (44.6, .03)], K, 8)
    for u in (-11.4, 0, 11.4): giebel_((u - 5.4, ym - .1), (u + 5.4, ym - .1), zm - .2, zm + 1.4, 37., [*auf(5.4, 27., 3.4, 5.2, H, 'b'), *auf(5.4, 27.3, 2.3, 4.2, 'dh', 'b'), *bogen(5.4, 27., 3.4, 5.2, .3), ges(26.8), ges(33.2)], D, 9.); figur(B, u, ym + .3, 27.2, 3.2, 'dh'); B.kasten(u - 1.2, ym - .1, 26.6, 2.4, .8, .6, H); B.dreh(u, ym - .3, [(35., 1.2), (36., 1.3), (37.4, .9), (37.8, .4), (38.4, .1)], H, 10)
    # Terrasse mit Freitreppe
    B.prisma([(-46., y1), (46., y1), (40., 40.), (24., 44.), (17., 49.), (-17., 49.), (-24., 44.), (-40., 40.)], 0, 1.3, 'dh', 'pave'); B.balustrade([(-40., 40.), (-24., 44.), (-17., 49.), (-9., 49.)], 1.3, 1., H, .6, False); B.balustrade([(9., 49.), (17., 49.), (24., 44.), (40., 40.)], 1.3, 1., H, .6, False); [B.kasten(-9., 48.6 + .4 * i, 0, 18., .5, 1.3 - .16 * i, H) for i in range(8)]
    # ================= Südtürme (quadratisch) =================
    for cx in (-41., 40.6):
        cy, h = 31.6, 5.; E = lambda e: [(cx - e, cy + e), (cx + e, cy + e), (cx + e, cy - e), (cx - e, cy - e)]; ez = [q for v in (.6,) for q in ()]
        def tw(i, L): return [*gem(zt), ges(36.), ges(35.3), *fug(L, [(L / 2, 3.)]), *[q for u in (.62, L - .62) for k, z in enumerate(np.arange(9., 35., .72)) for q in auf(u, z, 1.2 - (k % 2) * .4, .5, H)], *fe(L / 2, 2.4, 2., 4.6, 'b', 2), *fe(L / 2, 10.4, 2.4, 4.4, 'b', 3), *[q for k in (-1.5, 0, 1.5) for q in fen(L / 2 + k, 17., 1.1, 2.6, 'r', 1, 3, R)], *fen(L / 2, 23.4, .6, 2., 'r', 1, 2, 'dark'), *fen(L / 2, 27.6, .6, 2., 'r', 1, 2, 'dark'), *[q for k in (-.6, .6) for q in fen(L / 2 + k, 31.6, .8, 1.6, 'r', 1, 2, R)], *zier(L / 2, 33.3, 2.4), *bogenfries(34.4, .3, L - .3, .9)]
        B.zug(E(h), 0, 36.4, D, tw); B.prisma(E(h + .4), 36.4, 36.8, H); B.prisma(E(h + .75), 36.8, 37.3, H); g = E(h + .55)
        for i in range(4): a, b = np.array(g[i]), np.array(g[(i + 1) % 4]); u = (b - a) / math.dist(a, b); L = math.dist(a, b); B.balustrade([tuple(a), tuple(a + u * L * .3)], 37.3, 1., H, .45, False); B.balustrade([tuple(b - u * L * .3), tuple(b)], 37.3, 1., H, .45, False)
        for p in g: B.kasten(p[0] - .6, p[1] - .6, 37.3, 1.2, 1.2, 1.5, H); B.dreh(*p, [(38.8, .6), (39.4, .75), (40., .5), (40.5, .15)], 'dh', 8)
        e = 4.1; B.zug(E(e), 37.2, 42.4, D, lambda i, L: [*[q for k in (-.95, .95) for q in lam(L / 2 + k, 38., 1.4, 3., 'b') + bogen(L / 2 + k, 38., 1.4, 3., .18)], *lam(L / 2, 41., 1.3, 1.3, 'o'), *bogen(L / 2, 37.8, 3.8, 4.4, .25), *[q for u in (.4, L - .4) for q in auf(u, 37.3, .8, 5., H)]])
        for i in range(4):      # Kupferhelm mit Giebelchen
            p, q = E(e + .45)[i], E(e + .45)[(i + 1) % 4]; a, b = E(3.1)[i], E(3.1)[(i + 1) % 4]; c, d = E(1.9)[i], E(1.9)[(i + 1) % 4]; B.f([(*p, 42.3), (*q, 42.3), (*b, 45.2), (*a, 45.2)], K); B.f([(*a, 45.2), (*b, 45.2), (*d, 49.4), (*c, 49.4)], K); [B.leiste([(*p, 42.3), (*a, 45.2), (*c, 49.4)], .24, .14, K, (p[0] - cx, p[1] - cy, 2)) for _ in (0,)]; M = (np.array(E(e)[i]) + E(e)[(i + 1) % 4]) / 2; n = (M - [cx, cy]) / e; u = np.array([n[1], -n[0]]); B.f([(*(M - u * 2.3 + n * .1), 42.3), (*(M + u * 2.3 + n * .1), 42.3), (*(M + n * .1), 45.6)], D); B.f([(*(M + u * 2.3 + n * .1), 42.3), (*(M - u * 2.3 + n * .1), 42.3), (*(M + n * .1), 45.6)], D); B.leiste([(*(M - u * 2.5 + n * .1), 42.1), (*(M + n * .1), 45.9), (*(M + u * 2.5 + n * .1), 42.1)], .5, .3, H, (*n, 0)); [B.f([(*(M + u * k * 2.4), 42.3), (*M, 45.7), (*(M - n * 2.2), 45.7)][::q], K) for k in (-1, 1) for q in (1, -1)]
        B.prisma(E(2.2), 49.4, 49.8, H); O = B.ecke(cx, cy, 1.7)[::-1]; [B.stab((*p, 49.8), (*p, 53.), .26, H, 8) for p in O]; B.dreh(cx, cy, [(49.8, .9), (53., .9)], 'dh', 8); B.dreh(cx, cy, [(52.8, 1.8), (53., 2.2), (53.4, 2.2)], H, 8); B.dreh(cx, cy, [(53.4, 2.1), (54.2, 2.), (55.2, 1.4), (55.8, .5), (56.4, .22), (60.6, .05)], K, 8); B.fahne(cx, cy, 60.4, 1.4)
    [reiter(x, y, zf - .6, .9, 6.) for x, y in ((-28., 25.4), (-50.4, 25.4), (50.4, 25.4), (-58.4, -16.), (57.6, -16.), (-44., -25.4), (43., -25.4), (28., 25.4))]
    # ================= Nordfront (Trammplatz) =================
    yg = y0 - 1.4; XG = 13.4
    def gross(L):
        m = L / 2; return [*gem(zt), ges(15.6), *fug(L, [(m + k, 3.) for k in (-9.4, 0, 9.4)]), *[q for k in (-9.6, 9.6) for q in fe(m + k, 2., 2.4, 5., 'b', 3)], *[q for k in (-10.2, -6., 6., 10.2) for q in fe(m + k, 9.8, 2., 3.6, 'b', 2) + fe(m + k, 16.4, 2., 3., 'b', 2) + auf(m + k, 14.1, 3., 1.3, 'dh')], *[q for k in (-2.6, 0, 2.6) for q in fe(m + k, 9.8, 2., 5., 'b', 2, 'hi')], *[q for k in (-3.2, 0, 3.2) for q in [*fen(m + k, 23., 2.2, 4. if k else 4.8, 'b', 2, 4, R, 'hi'), *bogen(m + k, 23., 2.2, 4. if k else 4.8, .3), *auf(m + k, 22.6, 2.8, .4, H)]], ges(22.2), ges(29.6), *[q for k in (-6.8, 6.8) for q in auf(m + k, 23., 2.6, 3., 'dh', 'b') + bogen(m + k, 23., 2.6, 3., .2)], *[q for k in (-1.3, 1.3) for q in lam(m + k * 3.2, 30.4, .8, 1.8, 'b')]]
    G2 = [(1, 0), (1, .08), (.9, .1), (.74, .28), (.6, .46), (.48, .62), (.4, .72), (.36, .78), (.36, .84), (.24, .86), (.24, .97), (.12, .98), (0, 1)]
    giebel_((XG, yg), (-XG, yg), 0, zt, 40.4, [gross], D, 16., True, False, H, G2); [B.wand(p, q, 0, zt, D) for p, q in (((XG, y0 + 4.), (XG, yg)), ((-XG, yg), (-XG, y0 + 4.)))]
    B.uhr((0, yg - .12, 32.8), (0, -1, 0), 1.9, 'uhrg', True, 'gold'); B.leiste([(2.5 * math.cos(w), yg - .05, 32.8 + 2.5 * math.sin(w)) for w in np.linspace(0, 2 * pi, 33)[:-1]], .5, .2, H, (0, -1, 0), True)
    [B.stab((x, yg - .5, 36.6), (x, yg - .5, 39.6), .24, H, 8) for x in (-1.5, 1.5)]; B.kasten(-2.1, yg - 1., 36., 4.2, 1.6, .5, H); B.wand((1.9, yg - .9), (-1.9, yg - .9), 39.6, 42.2, H, [], [(0, 2.6), (1.9, 0), (3.8, 2.6)]); B.kasten(-2., yg - .9, 39.4, 4., 1.4, .4, H); B.dreh(0, yg - .5, [(37.2, .55), (37.7, .5), (38.2, .3), (38.4, .08)], 'brz', 12); figur(B, 0, yg - .4, 42., 2.6, 'dh')
    for k, z in ((-9.6, 26.2), (9.6, 26.2), (-6.6, 31.4), (6.6, 31.4), (-4.4, 36.), (4.4, 36.)): figur(B, k, yg - .3, z - .4, 2.3, 'dh')
    # Altan: drei Bögen, Balkon, Kupferbaldachin
    ya, yb = yg, -42.; XA = 14.4; q = [(XA, yb), (-XA, yb)]; bg = lambda u, w, h: [(u + x, z) for x, z in _o(w, h)]
    B.loch((XA, yb), (-XA, yb), 0, [(0, 0), (2 * XA, 0), (2 * XA, 8.6), (0, 8.6)], [bg(XA + k, w, h) for k, w, h in ((-9.4, 4.4, 6.2), (0, 5., 6.8), (9.4, 4.4, 6.2))], 1.5, D); [B.loch(p, r, 0, [(0, 0), (yg - yb - 0, 0), (yg - yb, 8.6), (0, 8.6)], [bg((yg - yb) / 2, 3.8, 6.)], 1.3, D) for p, r in (((XA, yg), (XA, yb)), ((-XA, yb), (-XA, yg)))]
    for k, w, h in ((-9.4, 4.4, 6.2), (0, 5., 6.8), (9.4, 4.4, 6.2)): [B.leiste([(-k + x, yb - .02, z) for x, z in _o(w + 2 * g, h + g)[1:] + _o(w + 2 * g, h + g)[:1]], .3, .16, H, (0, -1, 0)) for g in (.2, .6)]
    for x in (-XA + .8, -4.7, 4.7, XA - .8): B.kasten(x - .8, yb - .6, 0, 1.6, .7, 8.6, H)
    B.f([(XA, yg, 7.6), (XA, yb, 7.6), (-XA, yb, 7.6), (-XA, yg, 7.6)], 'pl'); B.prisma([(-XA - .5, yg), (XA + .5, yg), (XA + .5, yb - .9), (-XA - .5, yb - .9)], 8.6, 9., H); B.balustrade([(XA, yg), (XA, yb - .4), (-XA, yb - .4), (-XA, yg)], 9., 1.15, H, .42, False); [B.dreh(x, yb + 3.4, [(4.6, .1), (4.7, .4), (5.5, .45), (5.6, .1)], 'lampe', 8) for x in (-9.4, 0, 9.4)]
    for x in (-5., -2.4, 2.4, 5.): B.kasten(x - .5, yb - .5, 9., 1., 1., 1.2, H); B.saeule(x, yb, 10.2, 15.4, .38, H); B.saeule(x, yg - .7, 9., 15.4, .4, H) if abs(x) > 3 else None
    B.zug([(5.8, yg), (5.8, yb - .6), (-5.8, yb - .6), (-5.8, yg)], 15.4, 16.6, H, None, False); B.f([(5.8, yg, 15.4), (5.8, yb - .6, 15.4), (-5.8, yb - .6, 15.4), (-5.8, yg, 15.4)], 'pl'); B.wand((4., yb - .7), (-4., yb - .7), 16.4, 19.6, H, [auf(4., 16.8, 3.6, 1.7, 'dh', 'b')], [(0, 3.2), (.6, 2.2), (2.2, 1.2), (4., 0), (5.8, 1.2), (7.4, 2.2), (8., 3.2)])
    pr = [(6.2, 16.6), (5.6, 17.2), (4., 17.9), (2.4, 19.), (1.3, 20.4), (.5, 21.6)]; yc = (yg + yb) / 2 - .2
    for (r0, z0), (r1, z1) in zip(pr, pr[1:]): A, C = [[(-r, yc + r * .62, z), (r, yc + r * .62, z), (r, yc - r * .62, z), (-r, yc - r * .62, z)] for r, z in ((r0, z0), (r1, z1))]; [B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], K) for i in range(4)]; [B.leiste([A[i], C[i]], .2, .12, K, (A[i][0], A[i][1] - yc, 4)) for i in range(4)]
    B.dreh(0, yc, [(21.5, .5), (22., .6), (22.6, .5), (23., .2), (24.2, .04)], K, 8)
    [B.kasten(-15. - .5 * i, yb - 1. - .45 * i, 0, 30. + i, .5 + .1, 1.0 - .18 * i, 'dh') for i in range(5)]
    for x in (-XA + .8, XA - .8): B.kasten(x - .9, yb - 2.8, 0, 1.8, 2.2, 1.4, H); B.dreh(x, yb - 1.9, [(1.4, .6), (1.9, .75), (2.6, .6), (3.1, .8), (3.7, .75), (4.1, .3), (4.2, .05)], 'dh', 9)
    # Rundtürme
    for cx in (-17.6, 17.4):
        cy = -34.; r = 4.5; O = B.ecke(cx, cy, r, 16)[::-1]
        B.zug(O, 0, 20.4, D, lambda i, L: [ges(.9), ges(8.), ges(8.6), ges(15.6), ges(20.2), *fugen((1.6, 2.3, 3., 3.7, 4.4, 5.1, 5.8, 6.5, 7.2), L, [(L / 2, 1.2)] if i % 2 else []), *([q for z, h in ((2.6, 3.4), (10., 3.2), (16.2, 2.8)) for q in fen(L / 2, z, 1., h, 'b', 1, 3, R) + bogen(L / 2, z, 1., h, .16)] if i % 2 else []), *auf(L / 2, 13.9, L, 1.3, 'dh')])
        B.dreh(cx, cy, [(20.4, r + .1), (20.7, r + .6), (21.1, r + .6)], H, 16); q8 = B.ecke(cx, cy, r - .1, 8)
        B.zug(B.ecke(cx, cy, r - .7, 8)[::-1], 21., 25., D, lambda i, L: [*lam(L / 2, 21.8, 1.7, 2.7, 'b'), *bogen(L / 2, 21.8, 1.7, 2.7, .2)]); [B.saeule(*p, 21.1, 24.8, .3, H) for p in q8]; B.balustrade(B.ecke(cx, cy, r + .1, 8)[::-1], 21.1, .8, H, .5); B.dreh(cx, cy, [(24.8, r), (25.1, r + .7), (25.5, r + .7)], H, 16)
        pf = [(25.4, r + .7), (26., r + .2), (27.4, 3.2), (29.4, 2.4), (31.4, 1.95)]; B.dreh(cx, cy, pf, K, 8); [B.leiste([(cx + a / math.cos(pi / 8) * math.cos(pi / 8 + i * pi / 4), cy + a / math.cos(pi / 8) * math.sin(pi / 8 + i * pi / 4), z) for z, a in pf], .2, .13, K, (math.cos(pi / 8 + i * pi / 4), math.sin(pi / 8 + i * pi / 4), .5)) for i in range(8)]
        B.dreh(cx, cy, [(31.4, 2.3), (31.8, 2.3), (31.9, 1.5)], H, 8); [B.stab((*p, 31.8), (*p, 34.6), .2, H, 7) for p in B.ecke(cx, cy, 1.6)]; B.dreh(cx, cy, [(31.8, .8), (34.6, .8)], 'dh', 8); B.dreh(cx, cy, [(34.5, 1.9), (34.9, 1.9), (35.4, 1.75), (36.2, 1.1), (36.8, .35), (38., .16), (41., .04)], K, 8); B.fahne(cx, cy, 40.8, 1.2)
    # ================= Kuppelturm =================
    h, c = 12.9, 7.4; P8 = [(-c, h), (c, h), (h, c), (h, -c), (c, -h), (-c, -h), (-h, -c), (-h, c)]; zk = 61.4
    def turm(i, L):
        m = L / 2; t = [ges(24.), ges(43.6), ges(44.3), ges(56.), ges(zk - .8), ges(zk - .2)]
        if L > 10:
            t += [*auf(m, 27., 7.6, 14.6, H, 'b'), *fen(m, 27.6, 5.6, 8., 'r', 4, 7, R, 'hi'), *fen(m, 35.8, 5.6, 2.8, 'b', 6, 2, R, 'hi'), *[q for k in (.2, .6, 1.) for q in bogen(m, 27.6, 5.6, 11., k)]]
            t += [*auf(m, 46.6, 6.8, 9.6, H), *[q for k in (-2., 0, 2.) for q in lam(m + k, 47., 1.6, 5., 'b') + bogen(m + k, 47., 1.6, 5., .16)], *[q for k in (-1., 1.) for q in lam(m + k, 52.6, 1.5, 1.5, 'o')], *lam(m, 54.2, 1.2, 1.2, 'o')]
            t += [q for s in (-1, 1) for q in auf(m + s * 5.4, 57., 3.3, 3.8, H) + [v for k in (-.75, .75) for v in fen(m + s * 5.4 + k, 57.6, 1.1, 2.6, 'b', 1, 3, 'dark') + bogen(m + s * 5.4 + k, 57.6, 1.1, 2.6, .15)]] + [q for s in (-1, 1) for k, z in enumerate(np.arange(24.6, 56., .75)) for q in auf(m + s * (m - .55), z, 1.1 - (k % 2) * .4, .5, H)] + [q for s in (-1, 1) for q in auf(m + s * 3.7, 44.6, .7, 16.6, H)]
        else: t += [*[q for z, hh in ((28., 6.), (47., 5.)) for q in fe(m, z, 1.5, hh, 'b', 2)], *fen(m, 57.4, 1.6, 3., 'b', 2, 3, 'dark'), *bogen(m, 57.4, 1.6, 3., .2), *bogenfries(55., .2, L - .2, .8)]
        return t
    B.zug(P8, zt - .6, zk, D, turm); Q8 = lambda e: [(x * (1 + e / h), y * (1 + e / h)) for x, y in P8]; B.prisma(Q8(.4), zk, zk + .4, H); B.prisma(Q8(.8), zk + .4, zk + .8, H)
    for j, n in enumerate(((0, 1), (1, 0), (0, -1), (-1, 0))):       # Uhrengiebel
        n = np.array(n, float); u = np.array([-n[1], n[0]]); a, b = n * (h + 1.15) - u * 4.2, n * (h + 1.15) + u * 4.2; a, b = (a, b) if _aus(a, b, n) else (b, a); B.wand(a, b, 56.4, 68.4, H, [*auf(4.2, 56.8, 7., 8., D)], [(0, 3.6), (4.2, 0), (8.4, 3.6), (8.4, 12.), (0, 12.)]); [B.f([(*(p), 56.4), (*(p - n * 4.2), 56.4), (*(p - n * 4.2), 64.8), (*p, 64.8)][::q], D) for p in (a, b) for q in (1, -1)]; M = n * (h + 1.15)
        B.leiste([(*(M - u * 4.7), 64.4), (*M, 68.9), (*(M + u * 4.7), 64.4)], .7, .5, H, (*n, 0)); [B.f([(*(M + u * k * 4.5), 64.8), (*M, 68.6), (*(M - n * 6.5), 68.6), (*(M + u * k * 4.5 - n * 4.), 64.8)][::q], K) for k in (-1, 1) for q in (1, -1)]
        B.leiste([(*(M + n * .05 + u * 3.55 * math.cos(w)), 60.6 + 3.55 * math.sin(w)) for w in np.linspace(0, 2 * pi, 37)[:-1]], .5, .28, H, (*n, 0), True); B.uhr((*(M + n * .16), 60.6), (*n, 0), 2.9, 'uhrg', True, 'gold'); B.dreh(*(M - n * .3), [(68.6, .5), (69.2, .7), (69.8, .5), (71.2, .06)], H, 8)
        [B.f([(*(M + n * .3 + u * 2.3 * math.sin(w)), 60.6 + 2.3 * math.cos(w)), ] and [(*(M + n * .24 + u * (r * math.sin(w) + s * .3 * math.cos(w))), 60.6 + r * math.cos(w) - s * .3 * math.sin(w)) for r, s in ((2.05, -1), (2.05, 1), (2.75, 1), (2.75, -1))][::q], 'gold') for w in np.linspace(0, 2 * pi, 13)[:-1] for q in (1, -1)]
    for sx in (-1, 1):
        for sy in (-1, 1):      # Ecktürmchen und Giebel der Schrägseiten, runde Treppentürme
            q = np.array([sx, sy]) * (h + c) / 2; n = np.array([sx, sy]) / math.sqrt(2); u = np.array([-n[1], n[0]]); a, b = q + n * .3 - u * 2.5, q + n * .3 + u * 2.5; a, b = (a, b) if _aus(a, b, n) else (b, a); giebel_(a, b, 60.8, zk + 1., 67.6, [*fen(2.5, 62.2, 1.1, 2.4, 'b', 1, 3, 'dark')], D, 3., False, True, H)
            for s in (-1, 1): p = q + u * s * (h - c) / math.sqrt(2); B.kasten(p[0] - .7, p[1] - .7, zk + .6, 1.4, 1.4, 4.4, H); B.pyramide([(p[0] - .7, p[1] + .7), (p[0] + .7, p[1] + .7), (p[0] + .7, p[1] - .7), (p[0] - .7, p[1] - .7)], zk + 5., (*p, zk + 9.4), H, .1)
            p = np.array([sx * 12.9, sy * 12.9]); O = B.ecke(*p, 2.4, 10)[::-1]; B.zug(O, zt - .6, 45.6, D, lambda i, L: [ges(24.), ges(34.), ges(43.6), *([v for z in (26., 31., 37.) for v in fen(L / 2, z, .5, 1.8, 'b', 1, 2, 'dark')] if i % 2 else []), *lam(L / 2, 44., .8, 1.2, 'b')]); B.dreh(*p, [(45.6, 2.7), (46., 2.7), (46.2, 2.5), (47.6, 2.4), (49., 1.8), (49.8, .9), (50.2, .5), (50.8, .55), (51.6, .1)], H, 10)
    # Kuppel mit Rippen und Luken
    R0 = 11.6; pr = [(zk + .8, R0)] + [(zk + 1.4 + 15.2 * math.sin(w) ** .94, R0 * math.cos(w) ** .82) for w in np.linspace(.05, 1.26, 13)]; f8 = 1 / math.cos(pi / 8); B.dreh(0, 0, pr, K, 8)
    for i in range(8):
        w = i * pi / 4 + pi / 8; B.leiste([(r * f8 * math.cos(w), r * f8 * math.sin(w), z) for z, r in pr], .55, .28, K, (math.cos(w), math.sin(w), .4)); n = np.array([math.cos(w - pi / 8), math.sin(w - pi / 8)]); u = np.array([-n[1], n[0]])
        for k in np.linspace(-.8, .8, 9): B.leiste([(*(n * r + u * r * math.tan(pi / 8) * k), z) for z, r in pr], .12, .09, K, (*n, .4))
        z, r = pr[9]; B.gaube((*(n * (r + .5)), z - .8), n, 1., 1., 1.4, K, K, [lam(.5, z - .6, .6, .8, 'b')])
    # Laterne in drei Geschossen
    zl, rl = pr[-1]; B.dreh(0, 0, [(zl - .3, rl + .2), (zl, rl + .8), (zl + .5, rl + .8)], H, 8); E = lambda r: B.ecke(0, 0, r)[::-1]; z = zl + .5
    B.zug(E(rl - .1), z, z + 4., D, lambda i, L: [*[q for k in (-.6, .6) for q in lam(L / 2 + k * L * .33, z + .8, L * .24, 2.2, 'r')], ges(z + .4), ges(z + 3.7)]); B.dreh(0, 0, [(z + 3.9, rl), (z + 4.1, rl + .6), (z + 4.5, rl + .6)], H, 8); B.balustrade(E(rl + .3), z + 4.5, .9, H, .5); z += 4.5; r = rl - 1.
    [B.stab((*p, z), (*p, z + 5.2), .32, H, 8) for p in E(r)]; B.dreh(0, 0, [(z, 1.2), (z + 5.2, 1.2)], 'dh', 8); [B.dreh(*p, [(z + .9, .3), (z + 1.5, .35), (z + 2.6, .06)], H, 7) for p in E(rl + .3)]
    for a, b in zip(E(r), E(r)[1:] + E(r)[:1]): a, b = np.array(a), np.array(b); B.leiste([(*(a + (b - a) * j / 8), z + 3.6 + 1.2 * math.sin(pi * j / 8) ** .6) for j in range(9)], .35, .4, H, (*(a + b), 0))
    B.dreh(0, 0, [(z + 5., r + .2), (z + 5.2, r + .7), (z + 5.7, r + .7)], H, 8); z += 5.7; B.dreh(0, 0, [(z, r + .3), (z + .6, r + .2), (z + 1.6, r - .5), (z + 2.4, 1.), (z + 3., .55), (z + 5., .35)], K, 8); [B.dreh(*p, [(z, .16), (z + 1., .14), (z + 3., .03)], K, 6) for p in E(r + .4)]
    B.dreh(0, 0, [(z + 5., .3), (z + 5.4, .62), (z + 6., .7), (z + 6.6, .5), (z + 7., .15)], 'gold'); B.stab((0, 0, z + 7.), (0, 0, 98.6), .06, 'iron')
def _aus(s, t, m): u = np.array(t) - np.array(s); return (-u[1] * m[0] + u[0] * m[1]) > 0
def _o(w, h):
    import modell; return modell._bo(w, h, 'b')
