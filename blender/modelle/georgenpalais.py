# Georgenpalais (Museum Wilhelm Busch, 1796): Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -.8
def bau(B):
    D, H, S = 'plg', 'st', 'tl'; W = 'ws'
    quad = lambda us, z1: [q for u in us for k, z in enumerate(np.arange(.5, z1 - .4, .55)) for q in auf(u, z, 1.05 - (k % 2) * .4, .42, H)]
    laden = lambda u, z, w, h: [*fen(u, z, w, h, 'r', 2, max(2, round(h / .7)), W)]
    # ---- Seitenflügel ----
    zt, zf = 6.3, 10.2; y0, y1 = -7.6, 5.6
    for s in (1, -1):
        a, b = (16.6, 40.) if s > 0 else (-40.4, -16.6); L = b - a
        def sued(l): e = (l - 1.6) / 9; return [ges(.7), ges(3.7), ges(zt - .25), *quad((.55, l - .55), zt)] + [q for i in range(9) for q in ([*laden(.8 + e * (i + .5), 1.1, 1.15, 1.95), *laden(.8 + e * (i + .5), 4.1, 1.15, 1.5)] if i != 4 else [*tuer(.8 + e * 4.5, .3, 2.1, 3.1, 'r', W), *fen(.8 + e * 4.5, 3.5, 2.1, 1.05, 'b', 4, 1, W), *bogen(.8 + e * 4.5, .3, 2.1, 4.25, .3), *auf(.8 + e * 4.5 - 1.75, .3, .6, 5.6, H), *auf(.8 + e * 4.5 + 1.75, .3, .6, 5.6, H)])]
        def nord(l): e = (l - 1.6) / 9; return [ges(.7), ges(3.7), ges(zt - .25), *quad((.55, l - .55), zt)] + [q for i in range(9) for q in ([*laden(.8 + e * (i + .5), 1.1, 1.05, 1.6)] if i != 5 else tuer(.8 + e * 5.5, .2, 1.3, 2.6, 'r', 'holz')) + laden(.8 + e * (i + .5), 4.2, 1.05, 1.3)]
        B.wand((a, y1), (b, y1), 0, zt, D, [sued]); B.wand((b, y0), (a, y0), 0, zt, D, [nord]); x = b if s > 0 else a; p, q = ((x, y1), (x, y0)) if s > 0 else ((x, y0), (x, y1)); B.wand(p, q, 0, zt, D, [lambda l: [ges(.7), ges(3.7), ges(zt - .25), *quad((.55, l - .55), zt), *[t for i in range(3) for t in laden(2.6 + i * 4., 1.1, 1.15, 1.95) + laden(2.6 + i * 4., 4.1, 1.15, 1.5)]]])
        B.sattel(a, b, y0, y1, zt, zf, S, .5, True, (0, 5.4) if s > 0 else (5.4, 0)); st = (zf - zt) / ((y1 - y0) / 2)
        for x in ((a + 5.4, a + 12.4) if s > 0 else (b - 5.4, b - 12.4)):
            for v, n in ((y1, 1), (y0, -1)): t = .30; B.gaube((x, v - n * 6.6 * t, zt + 6.6 * t * st - .2), (0, n), 1.9, 1.35, 2.4, W, S, [fen(.95, zt + 6.6 * t * st + .0, 1.1, 1.05, 'b', 2, 2, W)])
        for x in ((a + 9, a + 16.5) if s > 0 else (b - 9., b - 16.5)): B.kasten(x - .45, -1.2, zf - .5, .9, .9, 1.7, 'pl', 'kb')
    # ---- Mittelbau ----
    X, m0, m1 = 16.8, -8.2, 6.2; zh, zr = 10.6, 16.4
    def grp(us, hoch=True): return [t for u in us for t in [*laden(u, .9, 1.3, 3.3), *auf(u, 4.4, 1.9, .28, H), *auf(u - .82, .8, .2, 3.6, H), *auf(u + .82, .8, .2, 3.6, H), *feld(u, 5.3, 1.3, .5, 'pl', H), *laden(u, 6.9, 1.25, 1.75), *auf(u, 6.6, 1.7, .2, H)]]
    def sm(l): return [ges(.7), ges(5.9), ges(zh - .9), ges(zh - .25), *quad((.6, l - .6), zh), *grp([2.4 + i * 2.75 for i in range(4)] )]
    B.wand((-X, m1), (-4.6, m1), 0, zh, D, [sm]); B.wand((4.6, m1), (X, m1), 0, zh, D, [lambda l: [ges(.7), ges(5.9), ges(zh - .9), ges(zh - .25), *quad((.6, l - .6), zh), *grp([l - 2.4 - i * 2.75 for i in range(4)])]])
    def nm(l): c = l / 2; return [ges(.7), ges(5.9), ges(zh - .9), ges(zh - .25), *quad((.6, l - .6), zh), *grp([c + k * 3.2 for k in (-4.4, -3.4, -2.4, 2.4, 3.4, 4.4)]), *[t for k in (-3.1, 0, 3.1) for t in [*(tuer(c + k, .8, 1.7, 3.6, 'r', W) if k == 0 else laden(c + k, .9, 1.5, 3.5)), *laden(c + k, 6.9, 1.25, 1.75)]]]
    B.wand((X, m0), (-X, m0), 0, zh, D, [nm]); [B.wand(p, q, 0, zh, D, [lambda l: [ges(zh - .9), ges(zh - .25), *quad((.6, l - .6), zh), *laden(3.2, 7.6, 1.1, 1.6), *laden(l - 3.2, 7.6, 1.1, 1.6)]]) for p, q in (((X, m1), (X, m0)), ((-X, m0), (-X, m1)))]
    B.sattel(-X, X, m0, m1, zh, zr, S, .7, True, (7.6, 7.6)); [B.leiste([(p[0], p[1], zh - .05), (q[0], q[1], zh - .05)], .35, .5, H, n) for p, q, n in (((-X, m1), (X, m1), (0, 1, 0)), ((X, m0), (-X, m0), (0, -1, 0)), ((X, m1), (X, m0), (1, 0, 0)), ((-X, m0), (-X, m1), (-1, 0, 0)))]
    # dreiseitiger Gartenrisalit
    q = [(-4.6, m1), (-2.6, 8.7), (2.6, 8.7), (4.6, m1)]
    def ris(i, l): u = l / 2; return [ges(.7), ges(5.9), ges(zh - .9), ges(zh - .25)] + ([*tuer(u, .5, 1.9, 3.8, 'r', W), *fen(u, .6, 1.7, 3.5, 'r', 2, 5, W, 'hi'), *auf(u, 4.5, 2.6, .3, H), *auf(u - 1.6, .5, .55, 4.6, H), *auf(u + 1.6, .5, .55, 4.6, H), *laden(u, 6.9, 1.4, 1.9), *auf(u, 9., 2.2, .25, H)] if i == 1 else [*laden(u, .9, 1.2, 3.3), *laden(u, 6.9, 1.15, 1.75)])
    B.zug(q, 0, zh, D, ris, False); o = [(-5.2, m1 + .4), (-2.9, 9.4), (2.9, 9.4), (5.2, m1 + .4)]; sp = (0, 3., 14.8); [B.f([(*o[i], zh - .05), (*o[i + 1], zh - .05), sp], S) for i in range(3)]; [B.leiste([(*p, zh), sp], .3, .1, S, (0, 1, 1)) for p in o[1:3]]; B.leiste([(*p, zh - .1) for p in o], .3, .3, H)
    [B.kasten(-2.4 + .4 * i, 8.7, 0 + .17 * i, 4.8 - .8 * i, 1.6 - .5 * i, .17, 'st') for i in range(3)]
    # Nordportikus mit Freitreppe und Löwen
    B.prisma([(-9.4, m0), (9.4, m0), (7.6, -11.6), (3.4, -12.8), (-3.4, -12.8), (-7.6, -11.6)], 0, .75, 'st', 'pave'); [B.kasten(-3. - .0, -13.4 - .35 * i, 0, 6., .7 + .0, .6 - .19 * i, 'st') for i in range(4)]
    for x in (-3.3, -1.25, 1.25, 3.3): B.saeule(x, -11.6, .75, 5.2, .34, H); B.saeule(x, -9., .75, 5.2, .3, H)
    B.kasten(-3.9, -12.2, 5.2, 7.8, 4., .75, H); B.balustrade([(-3.7, m0), (-3.7, -12.), (3.7, -12.), (3.7, m0)], 5.95, .95, H, .4, False)
    for s in (-1, 1):
        for y in (-12.6, -14.): B.kasten(s * 3.9 - .5, y - .5, 0, 1., 1.2, 1.3, 'dh'); B.dreh(s * 3.9, y, [(1.3, .4), (1.6, .42), (1.9, .3), (2.2, .34), (2.5, .22), (2.65, .05)], 'dh', 8)
    # Kamine und Fahne
    for x in (-10.4, -4., 4., 10.4): B.kasten(x - .55, -1.6, zr - 1.6 - (abs(x) > 9) * .6, 1.1, 1.1, 2.9, 'pl'); B.kasten(x - .7, -1.75, zr + 1.2 - (abs(x) > 9) * .6, 1.4, 1.4, .22, H); [B.dreh(x + k, -1.05, [(zr + 1.4 - (abs(x) > 9) * .6, .17), (zr + 1.9 - (abs(x) > 9) * .6, .15)], 'kb', 8) for k in (-.28, .28)]
    B.stab((0, -1, zr), (0, -1, zr + 9), .07, 'ws')
    for x in (-13., -7., 7., 13.): t = .32; B.gaube((x, m0 + 7.2 * t, zh + 5.8 * t - .2), (0, -1), 1.8, 1.3, 2.6, W, S, [fen(.9, zh + 5.8 * t, 1., 1., 'b', 2, 2, W)])
    # Hecken und Brunnen im Gartenparterre
    for s in (-1, 1): [B.kasten(min(s * a, s * b), y, 0, abs(b - a), .9, 1.1, 'grf') for a, b, y in ((6.4, 25., 8.4), (28.5, 39., 8.4))]; [B.kasten(s * x - .45, 9.3, 0, .9, 9.2, 1.1, 'grf') for x in (6.4, 24.6, 29., 38.6)]
    B.dreh(0, 14.6, [(0, 1.9), (.5, 1.95), (.55, 1.6), (.35, 1.5)], 'st', 24); B.dreh(0, 14.6, [(.3, 1.55), (.31, .02)], 'glh'); B.dreh(0, 14.6, [(.3, .3), (1.2, .18), (1.5, .8), (1.65, .85), (1.7, .1), (2.2, .08)], 'st', 16)
