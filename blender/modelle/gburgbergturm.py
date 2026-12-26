# Burgbergturm Gehrden (Fr. Krull, 1897/98): Achteck aus Bruchstein, Ruine der Waldwirtschaft. Lage/Höhen LGLN (Luftbild, DOM1), Gliederung nach Fotos (Wikimedia Commons, pizzatravel). x = Eingangsseite (Osten)
# Ohne Foto: Westseite des Turms, Rückseite des Schuppens, Innenseiten der Ruine (Achsen der Rückseite nach dem Bauplan). Weggelassen: waagerechter Ausleger am Turmkopf (Stange, die in der Luft endet)
from modell import *
from modell import _bo
BLICK = .55; KIRCHE = 0
S, H, Z = 'rst', 'dh', 'rk'
def okt(r): f = r / math.cos(pi / 8); return [(f * math.cos(pi + pi / 8 - i * pi / 4), f * math.sin(pi + pi / 8 - i * pi / 4)) for i in range(8)]      # Fläche i: 0 W, 2 S, 4 O, 6 N
def fenster(L, z, lit=None): u = L / 2; return auf(u, z - .1, 1.15, 1.75, H, 'g') + fen(u, z, .78, 1.42, 'g', 2, 3, 'tm', lit) + auf(u, z - .24, 1.3, .16, H)
def achse(i, r): a = pi - i * pi / 4; n = np.array([math.cos(a), math.sin(a)]); return n * r, n, np.array([n[1], -n[0]])       # Mitte, Außenrichtung und Laufrichtung (von außen gesehen nach rechts) der Achteckfläche i
def laden(B, i, z, r):       # offener Holzladen, rechts angeschlagen, steht fast senkrecht von der Wand ab
    m, n, t = achse(i, r); p = m + t * .50 - n * .02; d = n * .96 + t * .28; q = p + d * .72; o = [(x + .36, y) for x, y in _bo(.72, 1.42, 'g')]; B.loch(p, q, z, o, [], .05, 'gus')
    e = np.array([d[1], -d[0]]); [B.leiste([(*(p + d * a - e * .02), z + k), (*(p + d * b - e * .02), z + k)], .09, .06, 'gus', (*-e, 0)) for k in (.22, .95) for a, b in ((.04, .66),)]
def ring(B, prof, mat):      # Achteckprofil aus einem Stück: keine Flächen aufeinander
    for (z0, a), (z1, b) in zip(prof, prof[1:]):
        P, Q = okt(a), okt(b)
        for i in range(8): j = (i + 1) % 8; B.f([(*P[i], z0), (*P[j], z0), (*Q[j], z1), (*Q[i], z1)], mat)
def turm(B):
    r0, r1 = 3.55, 3.3; ZO, ZS, ZN, ZW = (5.55, 10.2, 14.75), (11.25, 15.75), (5.4, 9.75, 14.3), (7.2, 11.6)       # Fensterhöhen je Seite, sie folgen der Wendeltreppe
    def unten(i, L): return [auf(L / 2, 0, L, .5, H)] + ([auf(L / 2, .3, 1.9, 2.65, H), auf(L / 2, .4, 1.5, 2.4, 'dark')] if i == 4 else [fenster(L, 1.5, 'off')] if i == 0 else [])
    def oben(i, L):
        t = [fenster(L, z, 'dim' if z in (5.55, 11.25) else 'off') for z in {4: ZO, 2: ZS, 6: ZN, 0: ZW}.get(i, ())]
        if i % 2 == 0: t += [auf(L / 2, 18.30, .95, .95, H, 'o'), fen(L / 2, 18.45, .62, .62, 'o', 1, 1, 'tm', 'off')]
        if i == 2: t += [auf(L / 2, 6.05, 1., 1.55, 'bk', 'g')]       # vermauertes Fenster
        return t + [auf(L / 2, z, .1, .8, 'dark') for z in {4: (8.3, 12.9, 17.2), 2: (8.75,)}.get(i, ())]
    B.zug(okt(r0), 0, 5., S, unten); B.zug(okt(r1), 4.95, 19.75, S, oben)
    for z in ZO: laden(B, 4, z, r1)
    for z in ZN: laden(B, 6, z, r1)
    ring(B, [(4.88, 3.5), (4.88, 3.72), (5.04, 3.72), (5.20, 3.58), (5.24, 3.25)], H)
    ring(B, [(19.52, 3.25), (19.52, 3.40), (19.78, 3.42), (19.78, 3.33), (20.22, 3.33), (20.22, 3.62), (20.44, 3.62), (20.44, 3.72), (20.94, 3.72), (20.94, 3.2)], Z)
    P = okt(3.33)
    for a, b in zip(P, P[1:] + P[:1]):      # Konsolfries aus Ziegeln
        a, b = np.array(a), np.array(b); n = (a + b) / np.linalg.norm(a + b); L = math.dist(a, b)
        for k in range(6): p = a + (b - a) * (k + .5) / 6; d = (b - a) / L; B.prisma([tuple(p + d * s * .13 + n * e) for s, e in ((-1, -.05), (1, -.05), (1, .24), (-1, .24))], 19.86, 20.25, Z, Z, Z)
    ring(B, [(20.90, 3.3), (20.90, 3.80), (21.03, 3.80), (21.07, 3.60), (21.07, .3)], 'blei')       # Blechrand und Boden der Plattform
    # Giebelspur des abgebrochenen Hauses: steinerne Leiste schräg über Süd- und Südostseite
    c = okt(r1); c = min(c, key=lambda p: abs(p[0] - 1.37) + abs(p[1] - 3.3)); e = min(okt(r1), key=lambda p: abs(p[0] - 3.3) + abs(p[1] - 1.37)); B.leiste([(-.15, r1, 10.85), (*c, 9.55)], .16, .1, H, (0, 1, 0)); B.leiste([(*c, 9.55), (*e, 8.0)], .16, .1, H, (1, 1, 0))
    Q = okt(3.55)         # Brüstung aus Metallprofil, Aussichtsplattform
    for a, b in zip(Q, Q[1:] + Q[:1]):
        L = math.dist(a, b); B.loch(a, b, 21.05, [(0, 0), (L, 0), (L, 1.05), (0, 1.05)], [], .09, 'eds'); n = (np.array(a) + b) / np.linalg.norm(np.array(a) + b)
        for k in range(10): p = np.array(a) + (np.array(b) - a) * (k + .5) / 10; B.leiste([(*p, 21.09), (*p, 22.05)], .11, .07, 'blei', (*n, 0))
        B.leiste([(*a, 22.12), (*b, 22.12)], .16, .06, 'blei')
    G = okt(1.75); B.zug(G, 21.0, 23.35, 'blei', lambda i, L: [fen(L / 2, 21.95, L - .34, 1.05, 'r', 1, 1, 'blei', 'dim' if i in (2, 4) else 'off')]); ring(B, [(23.28, 1.7), (23.28, 2.), (23.42, 2.), (23.98, .12), (23.98, .0)], 'blei')
    B.stab((0, 0, 23.85), (0, 0, 28.15), .1, 'eds', 8)       # Funkmast mit drei Antennen
    for i in range(3):
        a = 2 * pi * i / 3 + .4; c, s = math.cos(a) * .42, math.sin(a) * .42; B.stab((0, 0, 26.15), (c, s, 26.15), .035, 'eds', 6); B.stab((0, 0, 27.65), (c, s, 27.65), .035, 'eds', 6); B.kasten(c - .14, s - .14, 25.85, .28, .28, 2.1, 'ws', 'ws', 'ws')
    # Tür: zwei offene Flügel, Stufen; Schaukasten am schrägen Mauerrest (stumpf)
    x = r0; [B.kasten(x + .02, s * .8 - (.06 if s > 0 else 0), .4, .72, .06, 2.35, 'holz', 'holz', 'holz') for s in (-1, 1)]
    for i in range(4): B.kasten(x - .1, -1.9 - .12 * i, 0, 1.1 + .36 * i, 3.8 + .24 * i, .4 - .1 * i, H, H)
def mauer(B, a, b, h, loecher=(), d=.55, zacken=0, blend=(), ziegel=()):       # Ruinenmauer mit unruhiger Krone; blend = zugemauerte Bogenöffnungen als Nischen, ziegel = Flickstellen
    L = math.dist(a, b); rn = np.random.default_rng(int(abs(a[0] * 31 + b[1] * 17)) + 5); k = max(2, int(L / 1.1)); top = [(L * i / k, h + (rn.uniform(-zacken, zacken * .4) if 0 < i < k else 0)) for i in range(k + 1)]
    bo = lambda w, q: [(w / 2 * math.cos(t), q - w * .42 + w * .42 * math.sin(t)) for t in np.linspace(0, pi, 13)]; um = lambda w, q: [(-w / 2, 0), (w / 2, 0)] + bo(w, q)
    B.loch(a, b, 0, [(0, 0), (L, 0)] + top[::-1], [oeff(u, z, w, q, 'r') for u, z, w, q in loecher] + [[(u + x, z + y) for x, y in um(w, q)] for u, z, w, q in blend], d, S)
    a, b = np.array(a, float), np.array(b, float); e = (b - a) / L; n = np.array([-e[1], e[0]])
    for u, z, w, q in blend:
        F = lambda x, y, o: (*(a + e * (u + x) + n * o), z + y); g = sg.Polygon(um(w + .1, q + .05)); m = a + e * u
        for o, v in ((-.13, 1), (-d + .1, -1)): B.platte((*(m + n * o), z), (*e, 0), (0, 0, 1), g, 'kc', 0., (*(n * v), 0))
        B.leiste([F(x, y, 0) for x, y in [(w / 2 + .15, 0)] + [(x * (w + .3) / w, y + .15 * max(0, y - q + w * .42) / (w * .42)) for x, y in bo(w, q)] + [(-w / 2 - .15, 0)]], .3, .07, H, (*n, 0))
        B.leiste([(*(a + e * (u - w / 2 - .34)), z - .09), (*(a + e * (u + w / 2 + .34)), z - .09)], .19, .17, H, (*n, 0))
    for u, z, w, q in ziegel: B.platte((*(a + e * u + n * .025), z), (*e, 0), (0, 0, 1), sg.Polygon([(-w / 2, 0), (w / 2, .06), (w * .42, q), (-w * .5, q * .93)]), 'bk', 0., (*n, 0))
    B.leiste([(*(a + e * x - n * d / 2), z + .012) for x, z in top], d + .1, .07, 'dq')
def ruine(B):       # Achsen nach dem Bauplan von 1898 (Commons, Grundriss) und den Fotos der Ostseite; alle Öffnungen zugemauert. Seitenmauern enden in der Dicke der durchlaufenden Mauer
    x0, x1, y0, y1, d, k = -8.9, 6.8, 13.1, 23.6, .55, .5; e = .45
    mauer(B, (4.4, 13.3), (4.4, 3.95), 3.6, (), .5, .08, [(4.6, .35, 1.6, 2.6), (7.6, .35, 1.6, 2.6)], [(3.34, .9, .42, .8), (5.82, .7, .36, 1.1), (6.38, .5, .36, 1.), (8.84, 1.1, .38, .7)])
    mauer(B, (-6.3, 1.9 + e), (-6.3, 13.3), 3.6, (), .5, .2, [(1.9, .9, 1.1, 1.9), (6.3, .9, 1.1, 1.9), (8.9, .9, 1.1, 1.9)]); mauer(B, (-3.2, 1.9), (-6.3, 1.9), 3.6, (), .5, .08)
    mauer(B, (x1, y1 - k), (x1, y0), 5.5, (), d, .08, [(3.1 - k, .95, 1.7, 2.65), (7.5 - k, .95, 1.7, 2.65)], [(6.2 - k, 1.5, .42, .9)])
    mauer(B, (x0, y1), (x1, y1), 5.5, (), d, .12, [(5.9, .95, 1.7, 2.65), (9.6, .95, 1.7, 2.65)])
    mauer(B, (x0, y0), (x0, y1 - k), 5.5, (), d, .25, [(2.6, .95, 1.7, 2.65), (6.9, .95, 1.7, 2.65)]); mauer(B, (x1 - k, y0), (x0 + k, y0), 4.9, [(4.1, .1, 1.3, 2.4), (9.1, .1, 1.3, 2.4)], d, .2)
    B.kasten(2.75, 11.95, 0, 1., .85, 4.65, 'rk', 'rk'); B.kasten(2.65, 11.85, 4.6, 1.2, 1.05, .16, 'dq', 'dq', 'dq')       # Schornsteinrest an der Saalwand (Foto 2015)
    for x in (-4.6, -1., 3.1): B.kasten(x - .11, y0 + .3, 4.35, .22, y1 - y0 - .6, .24, 'holz', 'holz', 'holz')      # freiliegende Deckenbalken, beide Enden im Mauerwerk
    for y in (5.6, 8.1, 10.6): B.kasten(-6.05, y, 3.05, 10.2, .2, .22, 'holz', 'holz', 'holz')
    B.f([(x0 + .2, y0 + .2, .06), (x1 - .2, y0 + .2, .06), (x1 - .2, y1 - .2, .06), (x0 + .2, y1 - .2, .06)], 'grf'); B.f([(-6.1, 2.1, .05), (4.2, 2.1, .05), (4.2, 13.2, .05), (-6.1, 13.2, .05)], 'grf')
def stumpf(B):       # hoher Mauerrest mit Spitzbogenschlitz an der Südostecke des Turms
    a, b = (4.4, 4.1), (3.3, 1.35); L = math.dist(a, b); P = [(0, 0), (L, 0), (L, 7.5), (2.3, 7.35), (2.2, 7.9), (1.6, 8.), (1.35, 7.5), (.95, 7.2), (.85, 6.), (.45, 5.5), (.35, 4.7), (0, 4.4)]; B.loch(a, b, 0, P, [oeff(1.65, 5.3, .42, 1.55, 'g')], .6, S)
    B.f([(*(np.array(a) + (np.array(b) - a) * u / L + np.array([-.2, .08])), z) for u, z in ((1.4, 5.2), (1.9, 5.2), (1.9, 6.95), (1.4, 6.95))], 'dark')
    a, e = np.array(a), (np.array(b) - a) / L; n = np.array([-e[1], e[0]]); K = lambda o, u, z: (*(a + e * u + n * o), z)       # Schaukasten
    for o, u0, u1, z0, z1, m in ((.09, .55, 1.65, 1.2, 2.6, 'holz'), (.11, .65, 1.55, 1.3, 2.5, 'ws')):
        B.f([K(o, u0, z0), K(o, u1, z0), K(o, u1, z1), K(o, u0, z1)], m); q = [(u0, z0), (u1, z0), (u1, z1), (u0, z1)]; [B.f([K(-.05, *c), K(-.05, *g), K(o, *g), K(o, *c)], m) for c, g in zip(q, q[1:] + q[:1])]
def schuppen(B):       # niedriger Anbau im Norden, in Wirklichkeit grün gestrichen, auf Wunsch neutral, flaches Pultdach
    P = [(-5.7, 1.7), (-3., 1.7), (2.95, -1.6), (2.95, -5.7), (-2.2, -6.1), (-5.7, -2.8)]; zt = lambda p: 4.1 - .16 * max(0, math.hypot(*p) - 3.3)
    U = [(-5.7, -2.8), (-5.7, 1.7), (-3., 1.7)]
    for a, b in ((P[5], P[0]), (P[0], P[1]), (P[3], P[4]), (P[4], P[5])): B.f([(*a, 0), (*b, 0), (*b, zt(b)), (*a, zt(a))], 'hex:77705f')
    a, b = P[2], P[3]; B.f([(*b, 0), (*a, 0), (*a, zt(a)), (*b, zt(b))], 'hex:77705f'); B.kasten(2.8, -4.6, 0, .19, 1.3, 2.25, 'blei'); B.kasten(2.84, -4.5, .06, .21, 1.1, 2.09, 'holz')
    c = (-.8, -2.6); z0 = 4.05; R = [(p[0] + (p[0] - c[0]) * .06, p[1] + (p[1] - c[1]) * .06) for p in P]
    for i in range(6): a, b, p, q = R[i], R[(i + 1) % 6], P[i], P[(i + 1) % 6]; B.f([(*a, zt(p) + .02), (*b, zt(q) + .02), (*c, z0 + .06)], 'rf'); B.f([(*a, zt(p) - .1), (*b, zt(q) - .1), (*b, zt(q) + .02), (*a, zt(p) + .02)], 'holz'); B.f([(*a, zt(p) - .1), (*b, zt(q) - .1), (*c, z0 - .06)], 'holz')
def bau(B):
    turm(B); ruine(B); stumpf(B); schuppen(B)
