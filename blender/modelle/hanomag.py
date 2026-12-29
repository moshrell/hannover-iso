# Hanomag-Direktionsgebäude, Hanomagstraße 9 (1903, Architekt Georg Phillips): Umriss OSM w1057229756; Straßenfront −y, Westecke x = −30
# Front, Westseite und Kuppel nach Directorate_building_Hanomag_…_01/02, Rückseite nach …_03 (Wikimedia Commons, nur angesehen). Höhen aus der Fensterteilung geschätzt
# Ohne Foto: Ostseite (gespiegelt), Dachflächen im Inneren, rückwärtiger Anbau links (vereinfacht). Fahnen und Schilder der Mieterfirma weggelassen
from modell import *
from modell import _bo
BLICK = 2.7; RAHMEN = (0, -2, 9.5, 37)
Z, HE_, SO, KU, ZT = 'bk', 'hex:c3a07e', 'bkb', 'cu', 'tl'
X0, X1, Y0, Y1 = -30., 30., -15.8, 15.8
def bau(B):
    ZR = []
    def merk(u, z, w, h, k=.22, art='b', b=.2): ZR.append(('b', u, z, w, h, k, art, b)); return []
    def wand(a, b, z0, z1, teile, form=None, baender=()):      # Wand, danach Bögen, Lisenen und Bänder als eigene Leisten davor
        ZR.clear(); L = math.dist(a, b); t = teile(L) if callable(teile) else teile; B.wand(a, b, z0, z1, Z, t, form); a, b = np.array(a, float), np.array(b, float); u = (b - a) / L; g = lambda x, z: (*(a + u * x), z); N = (-u[1], u[0], 0)
        for r in list(ZR):
            if r[0] == 'b': _, x, z, w, h, k, art, br = r; o = _bo(w + 2 * k, h + k, art); o = [q for q in o if q[1] > (0 if k > .3 else h - w / 2 - .01)]; B.leiste([g(x + p, z + q) for p, q in o], br, .07, SO, N)
            else: _, x, za, zb, w = r; B.leiste([g(x, za), g(x, zb)], w, .16, Z, N)
        for z, h, e, m in baender: B.leiste([g(.02, z), g(L - .02, z)], h, e, m, N)
    lis = lambda x, za, zb, w=.5: ZR.append(('l', x, za, zb, w)) or []
    def achse(u, w=1.0, zg=1.85, zo=6.0, ho=2.45, keller=True, hell=True):      # zwei Fenster je Geschoss, oben unter einem großen Rundbogen
        t = []
        for s in (-.62, .62): t += fen(u + s, zg, w, 2.6, 'r', 1, 3, 'ws', None, .07) + fen(u + s, zo, w, ho, 's' if hell else 'b', 1, 3, 'ws', None, .07)
        t += auf(u, zo + ho + .12, 1.0, .75, HE_, 'o') if hell else auf(u, zo + ho + .05, 2.1, .85, HE_, 's')
        if keller:
            for s in (-.62, .62): t += fen(u + s, .42, .85, .5, 's', 2, 1, 'iron', 'off', .04)
        return t + merk(u, zo - .1, 2.55, ho + 1.35, .12)
    BA = ((1.45, .16, .12, SO), (5.35, .18, .10, SO), (11.15, .34, .20, SO))
    # ---- Front: Eckgiebel, je vier Achsen, schmale Felder neben dem Mittelbau ----
    yf = Y0 + .55
    for s in (-1, 1):
        q = lambda x: (s * x, yf); a, b = (q(23.6), q(8.55)); a, b = (a, b) if s > 0 else (b, a); L = 15.05
        wand(a, b, 0, 11.6, lambda L: [achse(L * (i + .5) / 4) for i in range(4)] + [lis(L * i / 4, 1.5, 10.9) for i in (1, 2, 3)], None, BA)
        # Eckblock mit steilem Giebel
        a, b = (s * 30, Y0), (s * 23.6, Y0); a, b = (a, b) if s > 0 else (b, a); L = 6.4; m = L / 2
        def gt(L):
            t = []
            for d in (-1.35, 0, 1.35): t += fen(m + d, 1.85, .95, 2.6, 'r', 1, 3, 'ws', None, .07) + fen(m + d, 6.0, .95, 2.75 + (.45 if d == 0 else 0), 'b', 1, 3, 'ws', None, .07)
            for d in (-1.2, 1.2): t += fen(m + d, .42, 1.0, .5, 's', 2, 1, 'iron', 'off', .04)
            t += auf(m, 9.35, 3.3, .75, HE_, 's') + merk(m, 5.9, 4.3, 4.35, .14)
            for d in (-.55, .55): t += fen(m + d, 11.75, .72, 1.95, 'b', 1, 2, 'ws', None, .06)
            t += merk(m, 11.6, 2.1, 2.9, .13); [t.extend(auf(m + k * (2.35 - .42 * i), 11.5 + .82 * i, .55, .62, HE_)) for i in range(4) for k in (-1, 1)]
            return t + auf(m, 14.75, .95, .8, HE_)
        zt, zf = 11.2, 17.0; wand(a, b, 0, zf, gt, [(0, zf - zt), (m, 0), (L, zf - zt), (L, zf), (0, zf)], BA[:2] + ((11.0, .3, .16, SO),))
        for p, r in (((0, zt), (m, zf)), ((L, zt), (m, zf))): e = (np.array(b) - a) / L; B.leiste([(*(np.array(a) + e * p[0]), p[1]), (*(np.array(a) + e * r[0]), r[1])], .34, .14, SO, (0, -1, 0))
        # Satteldach hinter dem Giebel
        xa, xb, xm = s * 30, s * 23.6, s * 26.8; yh = Y0 + 8.4
        for x in (xa, xb): B.f([(x, Y0 + .1, zt), (x, yh, zt), (xm, yh, zf - .12), (xm, Y0 + .1, zf - .12)], ZT)
        B.f([(xa, yh, zt), (xb, yh, zt), (xm, yh, zf - .12)], Z); B.leiste([(xm, Y0 + .1, zf - .08), (xm, yh, zf - .08)], .32, .14, SO)
        for x, y in ((s * 29.45, Y0 + .5), (s * 24.15, Y0 + .5)):      # Ecktürmchen mit Kupferspitze
            B.kasten(x - .62, y - .62, 10.9, 1.24, 1.24, 2.5, Z); [B.kasten(x - .3, y + d, 11.5, .6, .06, 1.4, HE_) for d in (-.66, .6)]; [B.kasten(x + d, y - .3, 11.5, .06, .6, 1.4, HE_) for d in (-.66, .6)]; B.kasten(x - .74, y - .74, 13.4, 1.48, 1.48, .18, SO)
            B.dreh(x, y, [(13.58, .80), (13.68, .78), (14.0, .50), (14.5, .27), (15.2, .15), (15.35, .13), (15.45, .22), (15.6, .20), (15.72, .02)], KU, 8)
        # Seitenwange des vorgezogenen Eckblocks und des Mittelbaus
        a, b = (s * 23.6, Y0), (s * 23.6, yf); a, b = (a, b) if s > 0 else (b, a); B.wand(a, b, 0, 11.6, Z)
        # schmales Feld neben dem Mittelbau mit Zinnen
        a, b = (s * 8.55, Y0 + .25), (s * 5.65, Y0 + .25); a, b = (a, b) if s > 0 else (b, a)
        wand(a, b, 0, 12.6, lambda L: fen(L / 2, 1.85, 1.3, 2.6, 'r', 2, 3, 'ws', None, .07) + fen(L / 2, 6., 1.25, 2.6, 'b', 2, 3, 'ws', None, .07) + fen(L / 2, .42, 1.1, .5, 's', 2, 1, 'iron', 'off', .04) + auf(L / 2, 10.75, .5, 1.3, HE_, 'b') + auf(L / 2 - .85, 10.0, .42, 1.6, HE_) + auf(L / 2 + .85, 10.0, .42, 1.6, HE_) + merk(L / 2, 5.9, 1.9, 3.6, .13), None, BA[:2] + ((9.85, .16, .1, SO), (12.5, .2, .14, SO)))
        x = s * 7.1; B.kasten(x - 1.45, Y0 + .25, 12.6, 2.9, .5, .02, Z); [B.kasten(x + d - .36, Y0 + .25, 12.6, .72, .5, .85, Z, SO) for d in (-1.09, 0, 1.09)]
        B.wand(*[(p[0], p[1]) for p in (((s * 8.55, Y0 + .25), (s * 8.55, yf)) if s > 0 else ((s * 8.55, yf), (s * 8.55, Y0 + .25)))], 0, 12.6, Z)
    # ---- Mittelbau mit Säulenhalle, Balkon und Schriftzug ----
    w = 5.65; ym = Y0 - .75; L = 2 * w
    B.loch((w, ym), (-w, ym), 0, [(0, 0), (L, 0), (L, 5.0), (0, 5.0)], [oeff(L / 2 + d, .32, 2.15, 4.0, 'b') for d in (-2.65, 0, 2.65)], .9, Z); B.wand((w, ym + .9), (-w, ym + .9), 5, 5.1, Z)
    B.f([(w, ym + 3.1, 0), (-w, ym + 3.1, 0), (-w, ym + 3.1, 5), (w, ym + 3.1, 5)], HE_); B.f([(-w, ym + .9, 5.0), (w, ym + .9, 5.0), (w, ym + 2.6, 5.0), (-w, ym + 2.6, 5.0)], HE_); B.f([(-w, ym - .1, .3), (w, ym - .1, .3), (w, ym + 3.1, .3), (-w, ym + 3.1, .3)], 'kc'); B.kasten(-w + .2, ym - .55, 0, L - .4, .6, .16, 'kc')
    B.f([(w, ym + 2.5, 4.4), (-w, ym + 2.5, 4.4), (-w, ym + 2.5, 5), (w, ym + 2.5, 5)], HE_); [B.f([(x0, ym + 2.5, .3), (x1, ym + 2.5, .3), (x1, ym + 2.5, 4.4), (x0, ym + 2.5, 4.4)], HE_) for x0, x1 in ((-w, -3.7), (-1.6, -1.05), (1.05, 1.6), (3.7, w))]
    for d in (-2.65, 0, 2.65): B.wand((d + 1.05, ym + 2.5), (d - 1.05, ym + 2.5), .3, 4.4, 'dh', fen(1.05, 1.0, 1.5, 3.1, 'b', 2, 3, 'dark', 'hi', .09)); B.leiste([(d + 1.2 * math.cos(t), ym - .001, 3.245 + 1.2 * math.sin(t)) for t in np.linspace(0, pi, 11)], .26, .07, SO, (0, -1, 0))
    for d in (-1.325, 1.325): B.saeule(d, ym + .02, .32, 3.25, .27, 'zugs')
    for s in (-1, 1): B.dreh(s * (w - .55), ym - .4, [(3.0, .04), (3.05, .20), (3.55, .24), (3.6, .28), (3.85, .05)], 'lampe', 6, None, 1.)
    B.wand((w, ym), (-w, ym), 5.0, 13.6, Z, [q for d in (-2.95, 0, 2.95) for q in fen(L / 2 + d, 6.05, 1.55, 3.5, 'b', 2, 4, 'ws', 'hi', .08) + fen(L / 2 + d, 10.15, .62, .62, 'o', 1, 1, 'dark', 'off') + auf(L / 2 + d - .85, 10.2, .5, .5, HE_, 'o') + auf(L / 2 + d + .85, 10.2, .5, .5, HE_, 'o')])
    for d in (-2.95, 0, 2.95): B.leiste([(d + x, ym - .001, 5.95 + z) for x, z in _bo(2.45, 5.2, 'b')[1:] + _bo(2.45, 5.2, 'b')[:1]][:-1], .2, .1, SO, (0, -1, 0))
    k = 16; e = L / k
    for i in range(k): B.leiste([(-w + e * (i + .5) + e * .46 * math.cos(t), ym - .001, 11.45 + e * .46 * math.sin(t)) for t in np.linspace(pi, 0, 6)], .11, .1, HE_, (0, -1, 0))
    for z, h, a in ((11.95, .16, .14), (13.45, .26, .2)): B.leiste([(-w, ym - .001, z), (w, ym - .001, z)], h, a, SO, (0, -1, 0))
    B.schrift((0, ym, 12.32), (0, -1), .78, 'HANOMAG', 'pln', .55, 'sans', .14)
    B.kasten(-w, ym, 13.58, L, .55, .02, Z); [B.kasten(-w + .6 + x, ym, 13.6, 1.35, .55, h, Z, SO) for x, h in ((.35, .35), (2.1, .6), (4.4, .85), (6.7, .6), (8.4, .35))]
    for s in (-1, 1):       # Eckpfeiler und Seitenwangen
        a, b = ((s * w, Y0 + .25), (s * w, ym)); a, b = (b, a) if s > 0 else (a, b); a, b = (a, b) if s < 0 else (a, b); B.f([(s * w, ym, 0), (s * w, Y0 + .3, 0), (s * w, Y0 + .3, 13.6), (s * w, ym, 13.6)], Z)
        B.kasten(s * (w + .02) - .48, ym - .28, 0, .96, .96, 14.1, Z, SO); [B.kasten(s * (w + .02) - .2, ym - .33, z, .4, .06, h, HE_) for z, h in ((12.0, 1.5), (8.4, 1.0))]; [B.kasten(s * (w + .02) - .56, ym - .36, z, 1.12, 1.12, .2, SO) for z in (1.4, 5.1, 11.4, 14.1)]
    # Huldigungsbalkon auf Konsolen
    B.kasten(-4.5, ym - 1.35, 4.95, 9., 1.36, .24, 'zugs'); [B.kasten(x - .22, ym - 1.05, 4.2, .44, 1.06, .75, 'zugs') for x in (-3.98, -1.325, 1.325, 3.98)]
    for a, b in (((-4.5, ym - 1.3), (4.5, ym - 1.3)), ((-4.45, ym - 1.3), (-4.45, ym)), ((4.45, ym - 1.3), (4.45, ym))):
        a, b = np.array(a), np.array(b); l = math.dist(a, b); m = max(1, round(l / 1.5)); hor = abs(b[0] - a[0]) > 1
        for i in range(m): p = a + (b - a) * (i + .5) / m; dx, dy = (l / m / 2 - .12, .07) if hor else (.07, l / m / 2 - .06); B.kasten(p[0] - dx, p[1] - dy, 5.19, 2 * dx, 2 * dy, .8, 'zugs' if i % 2 else Z)
        for i in range(m + 1): p = a + (b - a) * i / m; B.kasten(p[0] - .13, p[1] - .1, 5.19, .26, .2, .86, Z)
        B.kasten(min(a[0], b[0]) - .16, min(a[1], b[1]) - .16, 6.03, abs(b[0] - a[0]) + .32, abs(b[1] - a[1]) + .32, .13, 'kc')
    # ---- Kuppel: vierseitiges Klostergewölbe mit Kupfergraten, Plattform und Laterne ----
    cx, cy, z0 = 0., ym + 6.0, 13.9; B.kasten(-5.35, cy - 5.35, 10.5, 10.7, 10.7, z0 - 10.5, Z, SO); [B.kasten(-5.5, cy - 5.5, z0 - .22, 11., 11., .24, KU, KU)]
    T = np.linspace(0, 1.36, 13); P = [(z0 + 5.55 * math.sin(t) / math.sin(1.36), 1.95 + 3.3 * math.cos(t) - 3.3 * math.cos(1.36) * (t / 1.36)) for t in T]
    for (za, a), (zb, b) in zip(P, P[1:]):
        for w_ in range(4): c, s = (1, 0, -1, 0)[w_], (0, 1, 0, -1)[w_]; R = lambda x, y, z: (cx + x * c - y * s, cy + x * s + y * c, z); B.f([R(-a, -a, za), R(a, -a, za), R(b, -b, zb), R(-b, -b, zb)][::-1], ZT); B.leiste([R(a - .02, -a + .02, za), R(b - .02, -b + .02, zb)], .62, .10, KU, (*(np.array(R(1, -1, 0)[:2]) - [cx, cy]), .8))
    for w_ in range(4):
        c, s = (1, 0, -1, 0)[w_], (0, 1, 0, -1)[w_]; R = lambda x, y, z: (cx + x * c - y * s, cy + x * s + y * c, z); B.leiste([R(-5.2, -5.24, z0 + .12), R(5.2, -5.24, z0 + .12)], .3, .12, KU, (*(np.array(R(0, -1, 0)[:2]) - [cx, cy]), .4)); B.dreh(*R(5.3, -5.3, 0)[:2], [(z0, .5), (z0 + .3, .5), (z0 + .5, .28), (z0 + 1.1, .10), (z0 + 1.2, .16), (z0 + 1.35, .02)], KU, 8)
    zp = P[-1][0]; B.kasten(cx - 2.2, cy - 2.2, zp - .05, 4.4, 4.4, .28, KU, KU); z = zp + .23
    for w_ in range(4):       # Gitter der Plattform
        c, s = (1, 0, -1, 0)[w_], (0, 1, 0, -1)[w_]; R = lambda x, h: (cx + x * c + 2.1 * s, cy + x * s - 2.1 * c, z + h)
        [B.stab(R(-2.1, h), R(2.1, h), .035, 'holz', 5) for h in (.1, .98)]; [B.stab(R(x, 0), R(x, 1.05), .05, 'holz', 5) for x in (-2.1, -.7, .7)]
        for x in (-1.4, 0, 1.4): B.leiste([(*R(x + .42 * math.cos(t), .54 + .36 * math.sin(t)),) for t in np.linspace(0, 2 * pi, 15)], .05, .04, 'ws', (s, -c, 0)); B.stab(R(x - .62, .14), R(x + .62, .94), .02, 'ws', 4); B.stab(R(x - .62, .94), R(x + .62, .14), .02, 'ws', 4)
    for i in range(8):
        t = pi / 8 + i * pi / 4; p = lambda r, h: (cx + r * math.cos(t), cy + r * math.sin(t), z + h); B.stab(p(1.35, 0), p(1.02, 2.3), .11, 'holz', 6); q = t + pi / 4
        B.leiste([(cx + 1.06 * ((1 - v) * math.cos(t) + v * math.cos(q)), cy + 1.06 * ((1 - v) * math.sin(t) + v * math.sin(q)), z + 1.65 + .5 * math.sin(pi * v)) for v in np.linspace(0, 1, 7)], .14, .08, 'holz', (math.cos(t + pi / 8), math.sin(t + pi / 8), 0))
    B.dreh(cx, cy, [(z, .55), (z + .25, .5), (z + .3, .1)], 'holz', 8); B.dreh(cx, cy, [(z + 2.28, .9), (z + 2.3, 1.12), (z + 2.5, 1.15), (z + 2.55, 1.62), (z + 2.68, 1.66), (z + 2.95, 1.28), (z + 3.3, 1.10), (z + 3.75, .92), (z + 4.15, .55), (z + 4.45, .27), (z + 4.8, .15), (z + 4.9, .22), (z + 5.0, .14)], KU, 8)
    B.dreh(cx, cy, [(z + 4.98, .10), (z + 5.1, .30), (z + 5.32, .40), (z + 5.54, .30), (z + 5.66, .08), (z + 6.3, .03), (z + 6.45, .09), (z + 6.55, .01)], KU)
    for i in range(8): t = pi / 8 + i * pi / 4; B.stab((cx + 1.62 * math.cos(t), cy + 1.62 * math.sin(t), z + 2.6), (cx + 1.86 * math.cos(t), cy + 1.86 * math.sin(t), z + 3.05), .05, KU, 5)
    # ---- Dächer der Flügel, Innenbereich ----
    yd = Y0 + 9.2
    for s in (-1, 1):
        a, b = sorted((s * 23.6, s * 8.55)); B.kasten(min(s * 5.5, s * 8.5), Y0 + .76, 10, 3.0, 8.4, 2.62, Z, 'rf'); B.f([(s * 8.56, yf - .25, 11.55), (s * 8.56, yf + 3.6, 14.6), (s * 8.56, yd, 13.2), (s * 8.56, yd, 11.5)], Z); B.f([(a, yf - .25, 11.55), (b, yf - .25, 11.55), (b, yf + 3.6, 14.6), (a, yf + 3.6, 14.6)], 'sl'); B.f([(a, yf + 3.6, 14.6), (b, yf + 3.6, 14.6), (b, yd, 13.2), (a, yd, 13.2)], 'sl'); B.leiste([(a, yf - .3, 11.5), (b, yf - .3, 11.5)], .2, .2, 'blei', (0, -1, 0)); B.leiste([(a, yf + 3.6, 14.62), (b, yf + 3.6, 14.62)], .3, .1, 'blei')
        for i in range(4):       # Dachfenster
            x = s * (10.4 + 3.76 * i); g = 3.05 / 3.85; Q = lambda u, v, h: (x + u, yf - .25 + v, 11.55 + v * g + h); B.f([Q(-.95, 1.2, .12), Q(.95, 1.2, .12), Q(.95, 2.6, .12), Q(-.95, 2.6, .12)], 'wn', .5 if i % 2 else .15); [B.leiste([Q(p, 1.15, .12), Q(p, 2.65, .12)], .1, .06, 'blei', (0, -.6, .8)) for p in (-1, 0, 1)]; [B.leiste([Q(-1, v, .12), Q(1, v, .12)], .1, .06, 'blei', (0, -.6, .8)) for v in (1.15, 2.65)]
    B.prisma([(-29, Y0 + 8.2), (29, Y0 + 8.2), (29, Y1 - 1), (-29, Y1 - 1)], 9, 13.2, Z, 'rf'); B.f([(-12, -4, 13.26), (12, -4, 13.26), (12, 9, 13.26), (-12, 9, 13.26)], 'rf')
    for x in (-19, 19): B.kasten(x - 5, -1, 13.2, 10, 6, .5, 'zugs', 'tm')
    # ---- Seiten: Eckachse, vier Bogenachsen, Backsteingeschoss mit schmalen Fenstern ----
    for s in (-1, 1):
        def seite(L):
            f = (lambda u: u) if s > 0 else (lambda u: L - u); f = (lambda u: L - u) if s > 0 else (lambda u: u); t = achse(f(4.0), 1., 1.85, 6.0, 2.75, True, False) + achse(f(9.6), .95, 1.85 if s > 0 else 1.85, 6.0, 2.45, False)
            for i in range(4): t += achse(f(14.0 + 4.2 * i), .95)
            return t + [lis(f(q), 1.5, 10.8) for q in (7.6, 11.8, 16.0, 20.2, 24.4, 28.6)]
        a, b = (s * 30, Y1), (s * 30, Y0); a, b = (a, b) if s > 0 else (b, a); wand(a, b, 0, 11.4, seite, None, BA)
        a, b = (s * 30, Y1), (s * 30, Y0 + 7.8); a, b = (a, b) if s > 0 else (b, a); B.wand(a, b, 11.4, 14.4, Z, reihe(10, 12.1, .72, 1.5, 'r', 1., r='ws', nx=1, nz=2)); B.leiste([(s * 30, Y1, 14.35), (s * 30, Y0 + 7.8, 14.35)], .22, .14, SO, (s, 0, 0)); B.kasten((28.9 if s > 0 else -29.4), Y0 + 7.8, 11.4, .5, Y1 - Y0 - 7.8, 3.0, Z, SO); B.f([(s * 30, Y0 + 7.8, 14.4), (s * 29.3, Y0 + 7.8, 14.4), (s * 29.3, Y1, 14.4), (s * 30, Y1, 14.4)], SO)
        B.f([(s * 30, Y0 + 7.8, 11.4), (s * 23.6, Y0 + 7.8, 11.4), (s * 23.6, Y0 + 7.8, 14.4), (s * 30, Y0 + 7.8, 14.4)], Z)
    # ---- Rückseite: elf Achsen, Treppenhaus mit Steildach, gestufte Giebelfelder; links der schlichtere Anbau ----
    r0 = -14.2; wx = lambda px: 30 - (1250 - px) / 26.1
    wand((r0, Y1), (30, Y1), 0, 13.3, lambda L: [achse(wx(p) - r0, 1.0, 2.0, 6.2, 2.3, True, True) for p in (146, 235, 335, 440, 623, 733, 836, 925, 1027, 1115)] + [lis(wx(p) - r0, 1.5, 10.0) for p in (190, 285, 390, 678, 784, 880, 975, 1071, 1165)] + [q for p, w_ in ((152, .85), (226, .85), (316, .75), (355, .75), (444, .85), (623, .9), (714, .75), (752, .75), (843, .9), (919, .9), (1006, .9), (1044, .9), (1094, .9), (1132, .9), (1199, .9)) for q in fen(wx(p) - r0, 10.75, w_, 1.55, 's', 1, 2, 'ws', None, .06)] + [q for p in (190, 806, 962, 880, 420, 650) for q in auf(wx(p) - r0, 12.0, .5, .8, HE_)], None, ((1.45, .16, .12, SO), (10.2, .3, .16, SO), (13.15, .24, .16, SO)))
    for p0, p1 in ((110, 270), (400, 500), (575, 667), (805, 965), (965, 1235)): B.kasten(wx(p0), Y1 - .5, 13.3, wx(p1) - wx(p0), .5, .5, Z, SO)
    xt = wx(535); wand((xt - 1.8, Y1 + .9), (xt + 1.8, Y1 + .9), 0, 13.4, lambda L: tuer(L / 2, .3, 1.5, 2.9, 'b', 'dh') + fen(L / 2, 4.6, 1.45, 2.3, 's', 2, 3, 'ws') + fen(L / 2, 8.75, 1.45, 1.6, 's', 2, 2, 'ws') + merk(L / 2, .3, 1.5, 2.9, .2) + merk(L / 2, 8.6, 2.2, 2.6, .1), None, ((7.95, .3, .14, SO), (11.6, .2, .12, SO)))
    for s in (-1, 1): B.f([(xt + s * 1.8, Y1, 0), (xt + s * 1.8, Y1 + .9, 0), (xt + s * 1.8, Y1 + .9, 13.4), (xt + s * 1.8, Y1, 13.4)], Z); B.dreh(xt + s * 1.55, Y1 + .7, [(13.4, .32), (13.7, .3), (14.0, .14), (14.5, .03)], KU, 8)
    B.kasten(xt - 1.8, Y1 - 2.6, 13.2, 3.6, 3.5, .25, Z, SO); q = [(xt - 1.7, Y1 + .8), (xt + 1.7, Y1 + .8), (xt + 1.7, Y1 - 2.5), (xt - 1.7, Y1 - 2.5)]; o = [(xt - .85, Y1 - .05), (xt + .85, Y1 - .05), (xt + .85, Y1 - 1.65), (xt - .85, Y1 - 1.65)]
    for i in range(4): j = (i + 1) % 4; B.f([(*q[i], 13.45), (*q[j], 13.45), (*o[j], 16.2), (*o[i], 16.2)], 'sl')
    B.kasten(xt - .95, Y1 - 1.75, 16.15, 1.9, 1.8, .3, KU, KU); [B.stab((*o[i], 16.4), (*o[(i + 1) % 4], 16.4 + 0), .03, 'iron', 4) for i in range(4)]; [B.stab((*o[i], 16.4), (*o[i], 17.2), .03, 'iron', 4) for i in range(4)]; [B.stab((*o[i], 17.15), (*o[(i + 1) % 4], 17.15), .03, 'iron', 4) for i in range(4)]
    wand((-30, Y1), (r0, Y1), 0, 14.4, lambda L: [q for i in range(4) for q in fen(2. + 3.9 * i, 6.4, 1.9, 2.6, 'r', 2, 3, 'ws') + fen(2. + 3.9 * i, 10.4, 1.9, 2.6, 'r', 2, 3, 'ws') + fen(2. + 3.9 * i, 1.9, 1.9, 2.6, 'r', 2, 3, 'ws')], None, ((14.2, .3, .14, SO),)); B.f([(r0, Y1, 13.3), (r0, Y1 - 6, 13.3), (r0, Y1 - 6, 14.4), (r0, Y1, 14.4)], Z); B.kasten(-29.4, Y1 - 6, 13.2, r0 + 29.4, 5.35, 1.15, Z, 'rf'); B.f([(-30, Y1 - .7, 14.4), (r0, Y1 - .7, 14.4), (r0, Y1, 14.4), (-30, Y1, 14.4)], SO)
    # Granitsockel ringsum
    for a, b in (((-30, Y1 + .06), (30, Y1 + .06)),): B.leiste([(*a, .18), (*b, .18)], .36, .05, 'kc', (0, 1, 0))
