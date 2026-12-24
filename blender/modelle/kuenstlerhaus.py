# Künstlerhaus (Conrad Wilhelm Hase, 1853–56, Sophienstraße 2): Grundriss OSM, Höhen LGLN, Schaufront nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -1.1
R, Y, H, K = 'zgr', 'zgb', 'sd', 'kst'
def kern(B, x0, x1, y0, y1, z0, z1): B.kasten(x0, y0, z0, x1 - x0, y1 - y0, z1 - z0, 'dark', 'dark', 'dark')
def krone(B, a, b, z, n, e=.62):       # Kranzgesims: Konsolen, Platte und durchbrochener Kamm aus kleinen Bögen
    a, b, n = np.array(a, float), np.array(b, float), np.array(n, float); L = math.dist(a, b); d = (b - a) / L; P = lambda u0, u1, v0, v1, z0, z1, m=H: B.prisma([tuple(a + d * u + n * v) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))], z0, z1, m, m, m)
    P(0, L, -.35, .12, z - .62, z - .46); P(0, L, -.35, .3, z - .14, z + .02); P(0, L, -.35, .4, z + .02, z + .16); k = max(2, round(L / e)); w = L / k
    for i in range(k):
        c = w * (i + .5); P(c - .11, c + .11, -.2, .26, z - .46, z - .12); m = a + d * c + n * .2; A = [(-w * .4, 0), (w * .4, 0), (w * .4, .3), (w * .22, .56), (0, .68), (-w * .22, .56), (-w * .4, .3)]
        F, G = ([tuple(m + d * x + n * v) + (z + .14 + h,) for x, h in A] for v in (.09, -.09)); B.f(F, H); B.f(G[::-1], H); [B.f([F[j], F[(j + 1) % 7], G[(j + 1) % 7], G[j]], H) for j in range(7)]; P(c + w * .5 - .05, c + w * .5 + .05, .13, .27, z + .14, z + .44) if i < k - 1 else None
def knauf(B, x, y, z, r=.3, h=1.5): B.kasten(x - r, y - r, z - .15, 2 * r, 2 * r, h * .5, H); B.kasten(x - r * 1.25, y - r * 1.25, z + h * .32, r * 2.5, r * 2.5, .14, H); B.dreh(x, y, [(z + h * .4, r * .8), (z + h * .55, r * 1.05), (z + h * .75, r * .75), (z + h * .88, r * .25), (z + h, r * .32), (z + h * 1.1, .02)], H, 8)
def bfen(u, z, w, h, r=.24, lit=None, nz=None, m=R): return auf(u, z - .02, w + 2 * r, h + r, m, 'b') + fen(u, z, w, h, 'b', 2 if w > .8 else 1, nz or max(2, round(h / .55)), 'tm', lit, .07) + auf(u, z - .2, w + .5, .17, H)
def kachel(u, z, s=.34): return [{'c': 'ws', 's': [{'p': [(u - s, z), (u, z - s), (u + s, z), (u, z + s)]}]}] + [{'c': 'btb', 's': [{'p': [(u + a - s * .27, z + b), (u + a, z + b - s * .27), (u + a + s * .27, z + b), (u + a, z + b + s * .27)]}]} for a, b in ((0, s * .5), (0, -s * .5), (s * .5, 0), (-s * .5, 0))]
def streifen(u, w, z0, z1): return [q for z in np.arange(z0, z1, .5) for q in auf(u, z, w, .13, H)]
def schmuck(L, us, z0=7.75):       # zwei Obergeschosse: gelbe Felder in roten Rundbogenblenden mit Fenstern
    T = [auf(L / 2, z0, L, 18.1 - z0, R)]; w = us[1] - us[0] if len(us) > 1 else 2.7
    for u in us: T += [auf(u, z0 + .3, w - .62, 8.9, Y, 'b'), streifen(u, w - .66, 13.0, 15.7), bfen(u, 8.35, 1.36, 3.8, .3), bfen(u, 13.65, .95, 2.05, .25)]
    for u in us[:-1]: T += kachel(u + w / 2, 17.25, .3)
    return T
def arkade(B, a, b, y, us, w=1.95, z0=1.55, h=5.):       # Erdgeschoss: Rundbogenarkade vor verglaster Wand, dazwischen Säulen
    L = b - a; B.loch((a, y), (b, y), 0, [(0, 0), (L, 0), (L, 7.8), (0, 7.8)], [oeff(u - a, z0, w, h, 'b') for u in us], .75, R)
    for u in us:
        for r, v, m in ((w / 2 + .16, 0, H), (w / 2 + .42, 0, H)): B.leiste([(u + r * math.cos(t), y, z0 + h - w / 2 + r * math.sin(t)) for t in np.linspace(pi, 0, 15)], .13, .08, m, (0, 1, 0))
        B.kasten(u - w / 2 - .02, y - .7, z0 - .22, w + .04, .95, .24, H); B.wand((u - w / 2 - .3, y - .72), (u + w / 2 + .3, y - .72), 0, 7.6, R, [fen(w / 2 + .3, z0, w + .1, h, 'b', 3, 4, 'tm', 'hi', .09)])
    P = [us[0] - (us[1] - us[0]) / 2] + [(p + q) / 2 for p, q in zip(us, us[1:])] + [us[-1] + (us[1] - us[0]) / 2]
    for x in P[1:-1] if False else P: B.kasten(x - .36, y - .1, 0, .72, .46, 1.35, K); B.dreh(x, y + .1, [(1.3, .3), (1.55, .22), (4.95, .2), (5.05, .27), (5.45, .36)], H, 10); B.kasten(x - .38, y - .1, 5.42, .76, .6, .2, H)
    for u in us: B.wand((u - .62, y + .06), (u + .62, y + .06), .12, 1.12, K, [fen(.62, .3, .95, .62, 'r', 3, 1, 'tm', 'off', .05)]); B.kasten(u - .7, y - .2, 1.1, 1.4, .3, .14, H); [B.f([(u + k * .62, y - .1, .12), (u + k * .62, y + .06, .12), (u + k * .62, y + .06, 1.12), (u + k * .62, y - .1, 1.12)], K) for k in (-1, 1)]
def fluegel(B, s):       # vorspringender Eckbau mit drei hohen Blenden und Standbild
    x0, x1, y0, y1 = 17.05, 25.2, 8.4, 18.45; X = lambda a, b: (a, b) if s > 0 else (-b, -a); xa, xb = X(x0, x1); L = x1 - x0; m = L / 2; T = [auf(m, 0, L, 1.5, K), auf(m, 1.5, L, .16, H), auf(m, 7.7, L, .26, H), auf(m, 7.96, L, 10.2, R)]
    for k in (-1, 0, 1): T += auf(m + k * 2.15, 8.3, 1.75, 7.6 + (.55 if k == 0 else 0), Y, 'b')
    T += kachel(m - 1.08, 17.0, .28) + kachel(m + 1.08, 17.0, .28); B.wand((xa, y1), (xb, y1), 0, 18.55, R, [T]); c = (xa + xb) / 2
    for k in (-1, 0, 1): r = .98; zb = 8.3 + 7.6 + (.55 if k == 0 else 0) - .875; B.leiste([(c + k * 2.15 + r * math.cos(t), y1, zb + r * math.sin(t)) for t in np.linspace(pi, 0, 13)], .22, .09, H, (0, 1, 0))
    for k in (-1, 1): B.stab((c + k * 1.075, y1 + .08, 8.3), (c + k * 1.075, y1 + .08, 14.5), .11, R, 8); B.dreh(c + k * 1.075, y1 + .08, [(14.45, .12), (14.6, .16), (14.95, .27), (15.15, .27)], H, 8); B.kasten(c + k * 1.075 - .16, y1 - .1, 8.2, .32, .34, .22, H)
    B.dreh(c, y1 + .1, [(10.1, .04), (10.5, .2), (10.9, .42), (11.05, .46), (11.2, .46), (11.2, .02)], H, 8); plastik(B, 'figur', c, y1 + .28, 11.2, 2.35, (0, 1), 'dq'); B.prisma([(c - .55, y1 - .1), (c + .55, y1 - .1), (c + .55, y1 + .3), (c + .3, y1 + .72), (c - .3, y1 + .72), (c - .55, y1 + .3)], 13.95, 14.25, H, H, H); [B.kasten(c + x - .12, y1 + y, 14.2, .24, .24, .35, H) for x, y in ((-.42, .05), (.42, .05), (-.2, .42), (.2, .42))]
    if s < 0:       # Portal des Kommunalen Kinos
        B.loch((c - 1.9, y1 + .55), (c + 1.9, y1 + .55), 0, [(0, 0), (3.8, 0), (3.8, 4.5), (0, 4.5)], [oeff(1.9, .15, 1.95, 3.3, 'b')], .6, 'sb'); B.kasten(c - 2., y1 - .1, 4.45, 4., .8, .2, H); [B.leiste([(c + r * math.cos(t), y1 + .55, 2.475 + r * math.sin(t)) for t in np.linspace(pi, 0, 15)], .16, .09, H, (0, 1, 0)) for r in (1.12, 1.42)]; [B.dreh(c + k * 1.12, y1 + .65, [(.15, .16), (.4, .11), (2.1, .11), (2.3, .17), (2.5, .2)], H, 8) for k in (-1, 1)]; B.wand((c - 1.2, y1 + .45), (c + 1.2, y1 + .45), 0, 4., R, [fen(1.2, .2, 1.95, 3.2, 'b', 2, 3, 'holz', 'hi', .12)]); B.kasten(c - 1.3, y1 + .1, 0, 2.6, 1.2, .15, H); [B.kasten(c + k * 1.9 - .02, y1 - .1, 0, .06, .63, 4.5, 'sb') for k in (-1, 1)]
    else: B.wand((c - 2.9, y1 + .1), (c - 1.7, y1 + .1), 2.2, 4.6, H, [auf(.6, 2.35, .85, 1.95, 'sb', 'b'), auf(.6, 2.7, .55, .8, 'dq')]); [B.f([(c + v, y1 - .1, 2.2), (c + v, y1 + .1, 2.2), (c + v, y1 + .1, 4.6), (c + v, y1 - .1, 4.6)], H) for v in (-2.9, -1.7)]; B.kasten(c - 3., y1 - .1, 4.55, 1.4, .35, .14, H)
    # Seiten des Eckbaus
    def innen(l): return [auf(l / 2, 0, l, 1.5, K), auf(l / 2, 1.5, l, .16, H), auf(l / 2, 7.7, l, .26, H), auf(l / 2, 7.96, l, 10.2, R)]
    p, q = ((xa, y0), (xa, y1)); B.wand(p, q, 0, 18.55, R, [innen]) if s > 0 else None; B.wand((xb, y1), (xb, y0), 0, 18.55, R, [innen]) if s < 0 else None
    p, q = ((xb, y1), (xb, y0)) if s > 0 else ((xa, y0), (xa, y1)); B.wand(p, q, 0, 18.55, R, [lambda l: [innen(l), schmuck(l, [l / 2 - 2.75, l / 2, l / 2 + 2.75])[1:], [t for u in (l / 2 - 2.7, l / 2 + 2.7) for t in bfen(u, 2.6, 1.3, 3.2, .28)]]])
    xw = 24.4 * s; a, b = ((xb, y0), (xw, y0)) if s > 0 else ((xw, y0), (xa, y0)); B.wand(a, b, 0, 18.55, R, []); zr = 18.5; B.f([(xa + .3, y0 - 2, zr), (xb - .3, y0 - 2, zr), ((xa + xb) / 2, y0 - 2, 20.9)], R)
    for a, b, n in (((xa, y1), (xb, y1), (0, 1)), ((xb, y1), (xb, y0), (1, 0)), ((xa, y0), (xa, y1), (-1, 0))): krone(B, a, b, 18.55, n)
    for x in (xa, xb): knauf(B, x, y1, 18.7); knauf(B, x, y0, 18.7)
    B.sattel(xa + .3, xb - .3, y0 - 2, y1 - .3, 18.5, 20.9, 'hb', .0, False, (0 if s < 0 else 0, 4.1), False)
    kern(B, xa + .8, xb - .8, y0 - 1, y1 - .8, .2, 18.4); B.f([(xa, y0, 18.52), (xb, y0, 18.52), (xb, y1, 18.52), (xa, y1, 18.52)], 'blei')
def mitte(B):       # Mittelbau mit Stufengiebel, Portal und großer Fensterrose
    y, w = 15.75, 4.9; gz = 18.7; ap = 23.6; L = 2 * w; S = 'sb'
    T = [auf(w, 7.8, 7.6, 14.1, S, 'b')]
    for r in (0, .28): T += lin([(w + (3.8 - r) * math.cos(t), 18.1 + (3.8 - r) * math.sin(t)) for t in np.linspace(pi, 0, 21)])
    T += streifen(w, 7., 13.1, 13.4)
    for k in (-1, 0, 1): T += auf(w + k * 2.2, 8.2, 1.95, 4.6, H, 'b') + fen(w + k * 2.2, 8.4, 1.4, 4., 'b', 2, 6, 'tm', None, .07)
    for u, z, b_, h, n in ((w, 13.9, 1.05, 6.6, 1), (w - 1.12, 13.9, .85, 5.2, 1), (w + 1.12, 13.9, .85, 5.2, 1), (w - 2.35, 13.9, .85, 2.7, 1), (w + 2.35, 13.9, .85, 2.7, 1)): T += auf(u, z - .1, b_ + .3, h + .28, H, 'b') + fen(u, z, b_, h, 'b', 2, max(3, round(h / .6)), 'tm', 'hi', .06)
    for k in (-1, 1): T += auf(w + k * 2.45, 17.2, 1.15, 1.15, H, 'o') + auf(w + k * 2.45, 17.38, .8, .8, S, 'o') + [q for i in range(6) for q in auf(w + k * 2.45 + .24 * math.cos(i * pi / 3), 17.78 - .11 + .24 * math.sin(i * pi / 3), .22, .22, H, 'o')]
    T += kachel(w, 22.35, .34); B.giebel((-w, y), (w, y), 7.7, gz, ap, R, [T]); B.kasten(-w, y - .3, 7.55, L, .5, .22, H); B.kasten(-3.9, y - .1, 13.05, 7.8, .3, .2, H)
    for u in (-3.35, -1.1, 1.1, 3.35): B.dreh(u, y + .12, [(8.1, .2), (8.35, .13), (11.35, .12), (11.5, .18), (11.75, .22)], H, 8)
    for u in (-.56, .56, -1.72, 1.72): B.dreh(u, y + .1, [(13.75, .13), (13.95, .08), (16.2 if abs(u) > 1 else 18.2, .07), (16.35 if abs(u) > 1 else 18.35, .12), (16.5 if abs(u) > 1 else 18.5, .14)], H, 7)
    # Kamm auf den Giebelschrägen
    for k in (-1, 1):
        A, E = np.array((k * w, gz)), np.array((0, ap)); n = 9; d = (E - A) / n; B.prisma([(0, 0)], 0, 0, H) if False else None
        o, t = np.array([d[0], d[1]]) / np.linalg.norm(d), None; q = np.array([-o[1], o[0]]) * (1 if k < 0 else -1); q = q if q[1] > 0 else -q
        F = lambda p, v: (p[0], v, p[1])
        P0, P1 = A - o * .1, E + o * .05; Z = [(P0 + q * a, P1 + q * a) for a in (-.35, .12, .3)]
        for (a0, a1), (b0, b1), v in ((Z[0], Z[1], .2), (Z[1], Z[2], .42)): B.f([F(a0, y + v), F(a1, y + v), F(b1, y + v), F(b0, y + v)], H); B.f([F(b0, y + v), F(b1, y + v), F(b1, y - .5), F(b0, y - .5)], H); B.f([F(a0, y + v), F(a1, y + v), F(a1, y - .1), F(a0, y - .1)], H)
        B.f([F(Z[0][0], y - .5), F(Z[0][1], y - .5), F(Z[2][1], y - .5), F(Z[2][0], y - .5)], H)
        for i in range(n): m = A + d * (i + .5) + q * .28; h = np.array((0, 1.)); C = [m - o * .22, m + o * .22, m + o * .22 + h * .32, m + o * .02 + h * .62, m - o * .22 + h * .32]; [B.f([F(p, y + v) for p in C], H) for v in (.32, .08)]; [B.f([F(C[j], y + .32), F(C[(j + 1) % 5], y + .32), F(C[(j + 1) % 5], y + .08), F(C[j], y + .08)], H) for j in range(5)]
    knauf(B, 0, y + .05, ap + .15, .26, 1.9)
    for k in (-1, 1):       # Rundpfeiler mit Figuren
        x = k * 5.45; B.dreh(x, y + .35, [(0, .85), (1.5, .85), (1.7, .7), (7.6, .7), (7.75, .85), (8., .85), (8.1, .55), (17.6, .55), (17.8, .62), (18.2, .85), (18.5, .88)], R, 14); B.dreh(x, y + .35, [(0, .88), (1.55, .88), (1.72, .74), (1.72, .5)], K, 14); [B.dreh(x, y + .35, [(z, .5), (z, e), (z + h, e), (z + h, .5)], H, 14) for z, h, e in ((7.6, .3, .92), (13.0, .22, .66), (17.7, .85, .92))]; B.dreh(x, y + .35, [(18.5, .9), (18.75, .75), (19.5, .5), (19.7, .62), (20., .5), (20.35, .1)], H, 10)
        B.dreh(x, y + 1.05, [(8., .1), (8.5, .36), (8.75, .42), (8.75, .02)], H, 8); plastik(B, 'figur', x, y + 1.05, 8.75, 2.3, (0, 1), 'dq'); B.dreh(x, y + 1., [(11.4, .02), (11.4, .5), (11.65, .5), (12.3, .06)], H, 6); B.kasten(x - .14, y + .5, 11.35, .28, .5, .3, H)
        B.kasten(min(k * 4.7, k * 6.), 14.3, 0, 1.3, 1.25, 18.5, R, 'blei'); B.f([(k * w, y - 1., 0), (k * w, y + .1, 0), (k * w, y + .1, gz), (k * w, y - 1., gz)], R)
    # Portal: drei Bogentüren im Licht, Säulen, Inschrift, Freitreppe zwischen Löwen
    B.loch((-w, y), (w, y), 0, [(0, 0), (L, 0), (L, 7.6), (0, 7.6)], [oeff(w + k * 2.35, 1.85, 1.8, 4.75, 'b') for k in (-1, 0, 1)], .8, S)
    for k in (-1, 0, 1): c = k * 2.35; [B.leiste([(c + r * math.cos(t), y, 5.7 + r * math.sin(t)) for t in np.linspace(pi, 0, 13)], .13, .08, H, (0, 1, 0)) for r in (1.0, 1.24)]; B.wand((c - 1.1, y - .78), (c + 1.1, y - .78), 1.5, 7.2, S, [fen(1.1, 1.87, 1.75, 4.65, 'b', 2, 1, 'tm', 'hi', .12), lin([(.25, 4.2), (1.95, 4.2)])])
    for x in (-3.55, -1.175, 1.175, 3.55): B.kasten(x - .28, y - .1, 1.85, .56, .5, .3, H); B.dreh(x, y + .14, [(2.1, .24), (2.3, .18), (5.05, .17), (5.15, .23), (5.5, .32)], H, 10); B.kasten(x - .34, y - .1, 5.48, .68, .56, .18, H)
    B.schrift((0, y + .01, 7.02), (0, 1), .3, 'KÜNSTLERHAUS DER STADT HANNOVER', 'ink', 0., 'sans', .05)
    n = 11; B.kasten(-3.7, y - .1, 0, 7.4, 1.15, 1.85, 'dh', 'st'); [B.kasten(-3.58, y + 1.03 + .3 * i, 0, 7.16, .32, 1.85 - 1.85 / (n + 1) * (i + 1), 'dh', 'st') for i in range(n)]
    for k in (-1, 1): x = k * 4.3; B.kasten(x - .6, y - .1, 0, 1.2, 3.3, 2.25, K); B.kasten(x - .7, y - .1, 2.2, 1.4, 3.4, .2, H); plastik(B, 'loewe', x, y + 1.9, 2.4, 1.35, (0, 1), H)
    [B.kasten(k * w - .15, -.45, 18.5, .3, 11.5, .42, 'blei', 'blei', 'blei') for k in (-1, 1)]; B.sattel(-w + .1, w - .1, -.4, y - .25, gz + .1, 23.3, 'hb', .0, False, (0, 0), False); B.giebel((w, -.3), (-w, -.3), 15.5, gz, 23.25, R, [[t for u in (w - 1.4, w + 1.4) for t in bfen(u, 17., 1., 2.2, .2)]]); [B.wand(p, q, 15.8, gz + .15, R, []) for p, q in (((w, 11.), (w, -.3)), ((-w, -.3), (-w, 11.)))]; kern(B, -w + .9, w - .9, .3, y - 1.7, .2, 18.6)
def bau(B):
    y = 14.95; us = [7.35 + 2.62 * i for i in range(4)]
    for s in (1, -1):
        U = [s * u for u in us][::s]; a, b = (5.9, 17.05) if s > 0 else (-17.05, -5.9); arkade(B, a, b, y, U); B.wand((a, y), (b, y), 7.6, 18.55, R, [schmuck(b - a, [u - a for u in U])]); B.kasten(a, y - .2, 7.62, b - a, .42, .26, H); krone(B, (a, y), (b, y), 18.55, (0, 1)); [B.dreh(s * (u + 1.31), y + .1, [(8.1, .16), (8.4, .11), (15.4, .11), (15.55, .17), (15.85, .24)], R, 8) for u in us[:-1]]
    B.sattel(-24.8, 24.8, 9.6, y - .2, 18.45, 20.7, 'hb', 0., True, (0, 0), False); kern(B, -17.6, 17.6, 9.9, y - 1.6, .2, 18.4); B.f([(-24.8, 9.4, 18.42), (24.8, 9.4, 18.42), (24.8, y, 18.42), (-24.8, y, 18.42)], 'blei')
    mitte(B); [fluegel(B, s) for s in (1, -1)]
    # rückwärtige Bauteile
    def ziegel(n, og=True): return lambda L: [auf(L / 2, 0, L, 1.2, K), auf(L / 2, 7.7, L, .2, H)] + [t for i in range(n) for u in [L * (i + .5) / n] for t in bfen(u, 2.4, 1.25, 3.2, .24) + (bfen(u, 9., 1.25, 3.2, .24) + bfen(u, 14., 1., 2., .2) if og else [])]
    B.sattel(14.75, 24.65, -18.25, 12.4, 18.45, 21., 'hb', .0, False, (0, 0), False); x = 24.6; B.wand((x, 8.5), (x, -18.5), 0, 18.5, R, [ziegel(9)]); B.giebel((x, -18.5), (14.8, -18.5), 0, 18.5, 21., R, [ziegel(3)]); B.wand((14.8, -18.5), (14.8, 10.), 0, 18.5, R, [ziegel(8)]); krone(B, (x, 8.5), (x, -18.5), 18.5, (1, 0)); B.f([(14.8, -18.5, 18.42), (x, -18.5, 18.42), (x, 9., 18.42), (14.8, 9., 18.42)], 'blei'); kern(B, 15.6, x - .8, -17.7, 9., .2, 18.3); B.kasten(14.5, -18.5, 18.36, .4, 28., .2, H); [B.kasten(19.7 + a - .5, b - .5, 19., 1., 1., 2.8, 'bk', H) for a, b in ((2.4, -1.), (-2.6, -9.), (1., 7.))]
    B.wand((-24.7, -9.3), (-24.7, 8.5), 0, 18.1, R, [ziegel(6)]); B.wand((-14.6, -9.3), (-24.7, -9.3), 0, 18.1, R, [ziegel(3)]); B.wand((-14.6, 9.), (-14.6, -9.3), 13., 18.1, R, []); krone(B, (-24.7, -9.3), (-24.7, 8.5), 18.1, (-1, 0)); kern(B, -23.9, -15.4, -8.5, 9., .2, 17.8); B.f([(-24.7, -9.3, 18.05), (-14.6, -9.3, 18.05), (-14.6, 9.6, 18.05), (-24.7, 9.6, 18.05)], 'blei')
    def glas(x0, x1, y0, y1, z0, z1, längs=False):       # Glasdach mit Sprossen
        m = (x0 + x1) / 2; P = [((x0, z0), (m, z1)), ((m, z1), (x1, z0))]
        for (a, za), (b, zb) in P: B.f([(a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za)], 'glm', .3); n = int((y1 - y0) / 1.1); [B.leiste([(a, y0 + (y1 - y0) * i / n, za + .02), (b, y0 + (y1 - y0) * i / n, zb + .02)], .07, .06, 'tm', (za - zb, 0, abs(b - a)) if b > a else (0, 0, 1)) for i in range(n + 1)]; [B.leiste([(a + (b - a) * f, y0, za + (zb - za) * f + .03), (a + (b - a) * f, y1, za + (zb - za) * f + .03)], .06, .06, 'tm') for f in (.33, .66)]
        for v in (y0, y1): B.f([(x0, v, z0), (x1, v, z0), (m, v, z1)], 'glm')
        B.leiste([(m, y0, z1 + .02), (m, y1, z1 + .02)], .25, .1, 'blei')
    glas(-23.6, -16.2, -8., 8.2, 18.1, 19.1)
    B.wand((14.8, -9.3), (-14.6, -9.3), 0, 13.7, R, [ziegel(9, False), lambda L: [t for i in range(9) for t in bfen(L * (i + .5) / 9, 9., 1.25, 3., .24)]]); kern(B, -14.2, 14.4, -8.7, .5, .2, 13.4)
    B.f([(-14.6, -9.3, 13.72), (14.8, -9.3, 13.72), (14.8, -8.6, 13.72), (-14.6, -8.6, 13.72)], 'blei'); B.kasten(-14.7, -9.45, 13.45, 29.6, .9, .3, 'blei', 'blei', 'blei'); B.f([(-14.6, -8.6, 13.7), (14.8, -8.6, 13.7), (14.8, -.2, 15.9), (-14.6, -.2, 15.9)], 'glm', .3); [B.leiste([(-14.6 + 29.4 * i / 20, -8.6, 13.72), (-14.6 + 29.4 * i / 20, -.2, 15.92)], .08, .07, 'tm', (0, -.25, 1)) for i in range(21)]; [B.leiste([(-14.6, -8.6 + 8.4 * f, 13.72 + 2.2 * f), (14.8, -8.6 + 8.4 * f, 13.72 + 2.2 * f)], .07, .07, 'tm', (0, -.25, 1)) for f in (0, .33, .66, 1)]
    B.f([(-14.7, -.3, 15.9), (14.9, -.3, 15.9), (14.9, 10., 16.4), (-14.7, 10., 16.4)], 'rf'); B.wand((17., 9.5), (-17., 9.5), 15.8, 18.5, R, []); kern(B, -14.2, 14.4, .4, 9.2, .2, 15.7)
    for a in (-13.4, 8.4): glas(a, a + 4., 1., 8.4, 16.6, 17.8); B.kasten(a - .1, .9, 15.8, 4.2, 7.6, .85, 'blei')
    B.prisma([(-24.7, -18.1), (-14.6, -18.1), (-14.6, -9.), (-24.7, -9.)], 8., 8.4, H, 'rf', H); q = [(-14.6, -9.1), (-14.6, -18.1), (-24.7, -18.1), (-24.7, -9.1)]; B.zug(q, 0, 8.1, R, lambda i, L: [auf(L / 2, 0, L, 1.2, K), [t for j in range(3) for t in bfen(L * (j + .5) / 3, 2.4, 1.25, 3.2, .24)]], False); kern(B, -24., -15.3, -17.4, -9.8, .2, 7.9)
    B.f([(-17., 15.1, .03), (17., 15.1, .03), (17., 20.4, .03), (-17., 20.4, .03)], 'pave')
