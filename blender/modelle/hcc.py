# HCC / Stadthalle (1914, Bonatz & Scholer): Kuppelsaal mit Umgang, Gartensaalflügel; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -1.3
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
def sims(B, pts, z, prof=None, mat='st', zu=True):      # umlaufendes Gesims mit sauberen Ecken; prof [(Auskragung, dz)…]
    prof = prof or [(-.05, -.2), (.10, -.16), (.12, -.04), (.28, .04), (.30, .2), (-.05, .26)]; V = [versatz(pts, a, zu) for a, _ in prof]; n = len(pts)
    for i in range(n if zu else n - 1):
        j = (i + 1) % n
        for (A, (_, p)), (C, (_, q)) in zip(zip(V, prof), zip(V[1:], prof[1:])): B.f([(*A[i], z + p), (*A[j], z + p), (*C[j], z + q), (*C[i], z + q)], mat)
    if not zu: [B.f([(*A[e], z + p) for A, (_, p) in zip(V, prof)][::w], mat) for e, w in ((0, 1), (n - 1, -1))]
def bau(B):
    D, H, K = 'sb', 'st', 'cu'; cx, cy = -33., -35.; n = 48; R1 = 39.4; zt = 14.2; zf = 23.; a, b = -33., 33.5
    w = -.54; c, s_ = math.cos(w), math.sin(w); o = np.array([-6., 8.4]); q = lambda u, v: (o[0] + u * c - v * s_, o[1] + u * s_ + v * c); e = lambda u, v, z: (*q(u, v), z)
    nS = np.array([-s_, c]); nO = np.array([c, s_]); ecken = lambda u0, u1, v0, v1: [q(u0, v1), q(u1, v1), q(u1, v0), q(u0, v0)]
    K_ = {'ring': (sg.Polygon(B.ecke(cx, cy, R1, n)), 18.4), 'v1': (sg.Polygon(ecken(-33.2, -19., -29., -8.)), 17.4), 'v2': (sg.Polygon(ecken(-7., 4., -26., -8.)), 21.8), 'v3': (sg.Polygon(ecken(3.8, 21., -29., -8.)), 16.6), 'saal': (sg.Polygon(ecken(a, b, -8.6, 8.6)), zt), 'west': (sg.Polygon(ecken(-56., a + .2, -4., 20.)), 10.4), 'ost': (sg.Polygon(ecken(b - .3, 61., -9.5, 3.9)), 9.6), 'ost2': (sg.Polygon(ecken(50.5, 65.1, -14.5, 17.5)), 7.), 'gart': (sg.Polygon(ecken(a - 1., b + 3., 8.4, 17.)), 6.7)}
    def frei(name, p, r, z): g = sg.Point(p).buffer(r); return not any(k != name and z < h and P.intersects(g) for k, (P, h) in K_.items())      # steht dort ein anderer Bauteil davor?
    def rahmen(u, z, w, h, *k, **kw): return auf(u, z - .2, w + .5, h + .45, H) + fen(u, z, w, h, *k, **kw)
    def fw(name, p0, p1, L, z, w, h, m, nx=2, nz=0, rand=1.2):       # m Fenster über die Wand, verdeckte entfallen
        p0, p1 = np.array(p0), np.array(p1); t = []
        for i in range(m):
            u = rand + (L - 2 * rand) * (i + .5) / m; p = p0 + (p1 - p0) * u / L; d = (p1 - p0) / L; p = p + np.array([-d[1], d[0]]) * .4
            if frei(name, p, w / 2 + .35, z): t += rahmen(u, z, w, h, 'r', nx, nz, 'ws')
        return t
    def rgaube(p, n_, b_, h, t, flach=False, mat='blei', uz=.42):         # Gaube mit rundem Kopf: Front mit Fenster, Mantel bis in die Dachfläche
        n_ = np.array(n_, float); g = np.array([-n_[1], n_[0]]) * -1; p = np.array(p, float); P = [(-b_ / 2, 0), (b_ / 2, 0)] + [(b_ / 2 * math.cos(v), h + b_ * .36 * math.sin(v)) for v in np.linspace(0, pi, 8)]; P = [(-b_ / 2, 0), (b_ / 2, 0), (b_ / 2, h + b_ * .36), (-b_ / 2, h + b_ * .36)] if flach else P; X = lambda x, z, d: (*(p[:2] + g * x - n_ * d), p[2] + z); ht = h + b_ * .36
        B.wand(X(-b_ / 2, 0, 0)[:2], X(b_ / 2, 0, 0)[:2], p[2], p[2] + ht, mat, [fen(b_ / 2, p[2] + uz, b_ * .56, h - uz + .07, 'r', 2, 2, 'ws')], [(x + b_ / 2, ht - z) for x, z in P])
        for u_1, v_1 in zip(P[1:], P[2:] + P[:1]): B.f([X(*u_1, -.1), X(*v_1, -.1), X(*v_1, t), X(*u_1, t)], mat)
        if flach: ox = h + b_ * .36; B.leiste([X(-b_ / 2 - .1, ox, .05), X(b_ / 2 + .1, ox, .05)], .35, .1, 'blei', (0, 0, 1)); B.f([X(-b_ / 2 - .12, ox + .06, -.2), X(b_ / 2 + .12, ox + .06, -.2), X(b_ / 2 + .12, ox + .06, t), X(-b_ / 2 - .12, ox + .06, t)], 'blei')
    # ---- Umgang: Halbsäulen, Portale mit Vordächern, Gebälk, Attika mit ovalen Fenstern ----
    O = B.ecke(cx, cy, R1, n)[::-1]; vorn = lambda p: (np.array(p) - [cx, cy]) @ -nS / R1; mi = [(np.array(O[i]) + O[(i + 1) % n]) / 2 for i in range(n)]
    def u_(i, L):
        m = L / 2; p = np.array([cx, cy]) + (mi[i] - [cx, cy]) * 1.012; t = []; f = lambda z: frei('ring', p, 1.4, z)
        if f(1.): t += (auf(m, .5, 3., 4.6, H) + fen(m, 3.75, 2.2, 1.15, 'b', 4, 1, 'ws', 'hi') + auf(m, .6, 2.2, 3., 'ws') + [x for k in (-.55, .55) for z in (.85, 1.75, 2.65) for x in auf(m + k, z, .62, .62, 'sd') + auf(m + k, z + .16, .3, .3, 'ws')] + lin([(m, .62), (m, 3.55)])) if i % 2 and vorn(mi[i]) > .1 else rahmen(m, 1.5, 1.7, 4., 'r', 3, 5, 'ws')
        if f(8.): t += rahmen(m, 7.7, 1.7, 2.7, 'r', 3, 4, 'ws')
        if f(15.): t += auf(m, 14.1, 1.75, 2.75, H, 'o') + fen(m, 14.25, 1.45, 2.45, 'o', 3, 4, 'ws')
        return t
    B.zug(O, 0, 18.4, D, u_)
    for i in range(n):
        p = np.array(O[i]); r = p - [cx, cy]; r /= np.linalg.norm(r)
        if frei('ring', p + r * .5, .7, 5.): B.dreh(*p, [(.4, .8), (1.15, .8), (1.3, .68), (1.5, .6), (6., .58), (10.7, .5), (10.85, .6), (11.1, .66), (11.7, .66)], H, 10)
        m_ = mi[i]; r = (m_ - [cx, cy]) / np.linalg.norm(m_ - [cx, cy]); t = np.array([-r[1], r[0]])
        if i % 2 and vorn(m_) > .1 and frei('ring', m_ + r * .5, 1.4, 1.): P = [tuple(m_ + t * k * 1.7 + r * d) for k, d in ((-1, -.1), (1, -.1), (1, 1.15), (-1, 1.15))]; B.prisma(P, 5.05, 5.22, 'zi', None, 'ws'); [B.f([(*(m_ + t * k * 1.5 + r * .02), 4.3), (*(m_ + t * k * 1.5 + r * .9), 5.06), (*(m_ + t * k * 1.5 + r * .02), 5.06)], 'iron') for k in (1, -1)]
    R = lambda P, m, k=n: B.dreh(cx, cy, P, m, k)
    R([(0, R1 + .25), (.9, R1 + .25), (1.05, R1 - .05)], H); R([(11.6, R1 - .05), (11.6, R1 + .72), (12.2, R1 + .72), (12.3, R1 + .85), (12.55, R1 + .95), (12.75, R1 + .95)], H); R([(12.75, R1 + 1.02), (12.95, R1 + 1.02), (13.2, R1 - .05)], 'blei')
    R([(17.5, R1 - .05), (17.6, R1 + .3), (17.9, R1 + .35), (18.4, R1 + .6)], H); R([(18.4, R1 + .68), (18.65, R1 + .68), (18.75, R1 - .3), (20.6, 30.)], 'blei')
    W_ = np.linspace(-1.42, 1.42, 25); a0 = math.atan2(-nS[1], -nS[0])       # Freitreppe zum Theodor-Heuss-Platz
    for k in range(4):
        ra = R1 + 4.4 - .42 * k; z = .14 * (k + 1); V = [(cx + ra * math.cos(a0 + t), cy + ra * math.sin(a0 + t)) for t in W_]; U = [(cx + (R1 - .4) * math.cos(a0 + t), cy + (R1 - .4) * math.sin(a0 + t)) for t in W_]
        for i in range(24): B.f([(*V[i], z), (*V[i + 1], z), (*U[i + 1], z), (*U[i], z)], 'dh'); B.f([(*V[i], 0), (*V[i + 1], 0), (*V[i + 1], z), (*V[i], z)], 'dh')
        for i in (0, -1): B.f([(*V[i], 0), (*U[i], 0), (*U[i], z), (*V[i], z)], 'dh')
    # ---- Trommel: Putzfelder mit flachen Bögen, kupferne Fallrohre ----
    R2 = 30.2; n2 = 24; O2 = B.ecke(cx, cy, R2, n2)[::-1]
    def tr(i, L): x0, x1 = .75, L - .75; return [{'c': D, 's': [{'p': [(0, 19.6), (L, 19.6), (L, 29.8), (0, 29.8)]}, {'p': [(x0, 21.), (x1, 21.), (x1, 28.2), (x0, 28.2)]}]}, *auf(L / 2, 21., 4.9, 2.45, D, 'b'), *bogen(L / 2, 21., 4.9, 2.45, .02)]
    B.zug(O2, 19.6, 30., 'sd', tr)
    for i in range(n2): p = np.array(O2[i]); r = (p - [cx, cy]) / np.linalg.norm(p - [cx, cy]); g = p + r * .12; B.stab((*g, 19.8), (*g, 29.6), .11, 'cu', 6); B.dreh(*g, [(29.0, .12), (29.35, .26), (29.6, .26)], 'cu', 6)
    R([(28.75, R2 - .1), (28.8, R2 + .42), (29.1, R2 + .45), (29.15, R2 + .3), (29.7, R2 + .3), (29.75, R2 + .85), (30.35, R2 + 1.)], H); R([(30.35, R2 + 1.08), (30.6, R2 + 1.08), (30.75, R2 + .3)], 'blei')
    for i in range(192): t = 2 * pi * i / 192; r = np.array([math.cos(t), math.sin(t)]); g = np.array([-r[1], r[0]]); p = np.array([cx, cy]) + r * (R2 + .5); B.prisma([tuple(p - g * .2 - r * .35), tuple(p + g * .2 - r * .35), tuple(p + g * .2 + r * .22), tuple(p - g * .2 + r * .22)], 29.3, 29.76, H, None, H)
    P = [(30.7, 30.6), (31.9, 27.2), (32.25, 26.1)] + [(17.4 + math.sqrt(906 - v * v), v) for v in 30.1 * np.sin(np.linspace(math.asin(26 / 30.1), math.asin(7.2 / 30.1), 13))]; B.dreh(cx, cy, P, K)
    for i in range(56): t = 2 * pi * i / 56; Q = [(cx + q_ * math.cos(t), cy + q_ * math.sin(t), z) for z, q_ in P[2:]]; [B.leiste([p, s], .16, .1, K, (math.cos(t) * .6, math.sin(t) * .6, .8)) for p, s in zip(Q, Q[1:])]
    for i in range(20): t = 2 * pi * (i + .5) / 20; r = np.array([math.cos(t), math.sin(t)]); rgaube((*(np.array([cx, cy]) + r * 26.9), 31.4), r, 1.25, 1.3, 2.4, True, 'kup', .75)      # Luken am Kuppelfuß
    B.dreh(cx, cy, [(46., 7.4), (47., 7.4), (47.1, 7.9), (47.4, 7.9), (49.2, .4)], 'blei', 32); B.stab((cx, cy, 49), (cx, cy, 51.5), .08, 'iron')
    # ---- Verbindungsbauten zur Kuppel ----
    def haus(name, u0, u1, v0, v1, zt_, f, dach, att=.4):
        E = ecken(u0, u1, v0, v1); B.zug(E, 0, zt_ + att, D, lambda i, L: f(E[i], E[(i + 1) % 4], L)); sims(B, E, zt_ - .1); sims(B, E, zt_ + att, [(-.3, -.05), (.12, -.05), (.12, .06), (-.3, .06), (-.3, -.5)], 'blei')
        if dach: B.f([(*p, zt_) for p in E], dach)
    for name, u0, u1, z in (('v1', -33.2, -19., 17.4), ('v3', 3.8, 21., 16.6)): haus(name, u0, u1, -29., -8., z, lambda p, r, L, name=name: [fw(name, p, r, L, 9.4, 1.4, 2.8, 5, 2, 4), fw(name, p, r, L, 2.4, 1.4, 3.6, 5, 2, 5)], 'rf')
    haus('v2', -7., 4., -26., -8., 21.8, lambda p, r, L: fw('v2', p, r, L, 18., 1.4, 2., 4), 'rf')
    # ---- Gartensaal: rotes Walmdach mit runden Gauben, Mittelteil als flacher Bogen vorgewölbt ----
    E = ecken(a, b, -8.6, 8.6); m0 = .25; hb_ = 7.2; pf = 1.7; Rb = (hb_ ** 2 + pf ** 2) / 2 / pf; vc = 8.6 + pf - Rb; tb = math.asin(hb_ / Rb); BO = [(m0 + Rb * math.sin(t), vc + Rb * math.cos(t)) for t in np.linspace(-tb, tb, 8)]; Bq = [q(*p) for p in BO]
    def fg(i, L):
        p, r = E[i], E[(i + 1) % 4]
        if i == 0: return [x for k in range(17) for u in [1.8 + (L - 3.6) * (k + .5) / 17] if abs(u + a - m0) > hb_ + .9 for x in rahmen(u, 8.4, 1.55, 3.9, 'r', 3, 5, 'ws')]
        if i == 2: return [fw('saal', p, r, L, 8.4, 1.55, 3.9, 17, 3, 5, 1.8), fw('saal', p, r, L, 2.4, 1.5, 3.6, 17, 3, 4, 1.8)]
        return [fw('saal', p, r, L, 8.4, 1.5, 3.9, 4, 3, 5), fw('saal', p, r, L, 2.4, 1.5, 3.4, 4, 3, 4)]
    B.zug(E, 0, zt, D, fg); sims(B, E, 7.3); sims(B, E, zt - .35); sims(B, E, .9, [(-.05, -.9), (.15, -.9), (.15, 0), (-.05, .12)])
    for i in range(7): B.wand(Bq[i], Bq[i + 1], 0, zt + .3, D, rahmen(math.dist(Bq[i], Bq[i + 1]) / 2, 8.4, 1.45, 3.9, 'r', 3, 5, 'ws', 'hi') if i in (1, 3, 5) else [])
    sims(B, Bq, 7.3, zu=False); sims(B, Bq, zt - .1, [(-.05, -.25), (.15, -.2), (.35, .1), (.7, .75), (.8, 1.5), (.8, 1.65), (-2., 1.75)], H, zu=False)       # ausladende Attika über dem Bogen
    V0 = versatz(Bq, -1.9, False); B.f([(*p, zt + 1.64) for p in V0] + [e(m0 + hb_ - .3, 6.4, zt + 1.64), e(m0 - hb_ + .3, 6.4, zt + 1.64)], 'blei'); V1 = versatz(Bq, .8, False)
    for p, g in ((V1[0], -1), (V1[-1], 1)): ii = 0 if g < 0 else -1; B.f([(*Bq[ii], zt - .35), e(m0 + g * (hb_ + .3), 6.4, zt - .35), e(m0 + g * (hb_ + .3), 6.4, zt + 1.6), (*p, zt + 1.6), (*versatz(Bq, .7, False)[ii], zt + .65), (*versatz(Bq, .35, False)[ii], zt)], H); B.f([(*p, zt + 1.6), e(m0 + g * (hb_ + .3), 6.4, zt + 1.6), e(m0 + g * (hb_ - .6), 6.4, zt + 1.66), (*V0[0 if g < 0 else -1], zt + 1.66)], 'blei')
    A, C = e(a + 7.5, 0, zf), e(b - 7.5, 0, zf); W = [e(a - .5, 9.2, zt - .1), e(b + .5, 9.2, zt - .1), e(b + .5, -9.2, zt - .1), e(a - .5, -9.2, zt - .1)]
    for F in ([W[0], W[1], C, A], [W[1], W[2], C], [W[2], W[3], A, C], [W[3], W[0], A]): B.f(F, 'tl')
    B.f([(*p[:2], p[2] - .12) for p in W], D)
    for p, r in ((A, C), (W[0], A), (W[3], A), (W[1], C), (W[2], C)): B.leiste([p, r], .36, .12, 'tl')
    for p, r, m in ((W[0], W[1], nS), (W[1], W[2], nO), (W[2], W[3], -nS), (W[3], W[0], -nO)): B.leiste([(*p[:2], p[2] - .03), (*r[:2], r[2] - .03)], .2, .18, 'kb', (*m, 0))
    st = (zf - zt + .1) / 9.2
    for sg_ in (1, -1):
        for k in range(18):
            u = -26.2 + k * 3.1; v = 7.7
            if sg_ > 0 and abs(u - m0) < hb_ + 1.6 or sg_ < 0 and not (-18. < u < -8. or 22. < u < 27.): continue
            rgaube(e(u, sg_ * v, zt - .1 + st * (9.2 - v) - .35), nS * sg_, 1.6, 1.15, 2.1)
    for g, u0 in ((-1, a), (1, b)):
        for k in (-1, 0, 1): rgaube(e(u0 - g * 1.1, k * 3.6, zt - .1 + (zf - zt + .1) / 8. * 1.6 - .35), nO * g, 1.5, 1.1, 2.1)
    # ---- Glasvorbau zum Garten: weiße Pfosten, flaches Dach ----
    Tq = [(a - .5, 8.3), (a - .5, 17.), (-9, 17.), (-6, 19.6), (6, 19.6), (9, 17.), (b + 3, 17.), (b + 3, 8.3)]; T_ = [q(*p) for p in Tq]
    def gl(i, L): m = max(1, round(L / 2.6)); return [x for k in range(m) for x in fen((k + .5) * L / m, .55, L / m - .32, 3.6, 'r', 2, 1, 'ws', 'hi' if (k * 3 + i) % 4 else None) + fen((k + .5) * L / m, 4.4, L / m - .32, 1.25, 'r', 2, 1, 'ws', 'hi')] if 0 < L < 60 and i != 7 else []
    B.zug(T_, 0, 6.5, 'ws', gl); sims(B, T_, 6.3, [(-.05, -.1), (.5, -.06), (.5, .3), (-.2, .38), (-.2, .15)], 'ws'); B.f([(*p, 6.6) for p in T_], 'rf'); sims(B, T_, .35, [(-.05, -.35), (.1, -.35), (.1, 0), (-.05, .06)], H)
    # ---- Ostflügel (Restaurant), niedrig mit braunem Dach ----
    def niedrig(name, u0, u1, v0, v1, z, walm): E_ = ecken(u0, u1, v0, v1); B.zug(E_, 0, z, D, lambda i, L: fw(name, E_[i], E_[(i + 1) % 4], L, 1.4, 1.5, 3.4, int(L / 2.6), 3, 4, .6)); sims(B, E_, z - .3); sims(B, E_, .8, [(-.05, -.8), (.12, -.8), (.12, 0), (-.05, .1)])
    niedrig('ost', b - .3, 61., -9., 3.4, 6.4, 0); W2 = [e(b - .3, 3.9, 6.3), e(61.5, 3.9, 6.3), e(61.5, -9.5, 6.3), e(b - .3, -9.5, 6.3)]; A2, C2 = e(b - .3, -2.8, 12.), e(56, -2.8, 12.); [B.f(F, 'hb') for F in ([W2[0], W2[1], C2, A2], [W2[1], W2[2], C2], [W2[2], W2[3], A2, C2])]; B.leiste([A2, C2], .34, .12, 'hb'); [B.leiste([p, r], .2, .16, 'kb', (*m, 0)) for p, r, m in ((W2[0], W2[1], nS), (W2[3], W2[2], -nS))]
    niedrig('ost2', 51., 64.6, -14., 17., 6.2, 1); W3 = [e(50.5, 17.5, 6.1), e(65.1, 17.5, 6.1), e(65.1, -14.5, 6.1), e(50.5, -14.5, 6.1)]; A3, C3 = e(57.8, 11., 12.2), e(57.8, -8., 12.2); [B.f(F, 'hb') for F in ([W3[0], W3[1], A3], [W3[1], W3[2], C3, A3], [W3[2], W3[3], C3], [W3[3], W3[0], A3, C3])]
    for p, r in ((A3, C3), (W3[0], A3), (W3[1], A3), (W3[2], C3), (W3[3], C3)): B.leiste([p, r], .34, .12, 'hb')
    for i, m in enumerate((nS, nO, -nS, -nO)): p, r = W3[i], W3[(i + 1) % 4]; B.leiste([p, r], .2, .16, 'kb', (*m, 0))
    for k in range(7): t = .25; rgaube(e(65.1 - 7.3 * t, -9 + k * 3.7, 6.1 + 6.1 * t - .3), nO, 1.3, .8, 1.7, True, 'ws', .4)
    # ---- Westlicher Zwischenbau mit begrüntem Dach, schließt an den Saal an ----
    haus('west', -56., a + .2, -4., 20., 10.4, lambda p, r, L: [ges(5.2), fw('west', p, r, L, 6., 2., 2.8, int(L / 3)), fw('west', p, r, L, 1., 2., 3.4, int(L / 3))], 'grf')
