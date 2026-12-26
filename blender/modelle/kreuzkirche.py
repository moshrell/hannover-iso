# Kreuzkirche (1333), Turmhelm 1652: Grundriss/Höhen LGLN (Luftbild, Höhenmodell), Gliederung nach Fotos (Wikimedia Commons)
# Schleppdach Nord: über dem Langhaus durchgehend, neben dem Chor eigenes Satteldach mit gemauertem Ostgiebel. Südlich am Chor die Duve-Kapelle (1655) mit Pyramidendach.
from modell import *
KIRCHE = 2; BLICK = -.7
# ---- Helfer ----
class Eb:       # senkrechte Ebene: Mitte p, u nach rechts (von außen gesehen), n nach außen; P(x, e, z)
    def __init__(s, B, p, u): s.B = B; s.p = np.array(p, float); s.u = np.array(u, float) / np.linalg.norm(u); s.n = np.array([-s.u[1], s.u[0]]); s.N = (*s.n, 0)
    def P(s, x, e, z): return (*(s.p + s.u * x + s.n * e), z)
    def platte(s, G, e, mat): s.B.platte(s.P(0, e, 0), (*s.u, 0), (0, 0, 1), G, mat, 0., s.N)
    def rueck(s, G, e, mat): s.B.platte(s.P(0, e, 0), (*s.u, 0), (0, 0, 1), G, mat, 0., (*-s.n, 0))
    def linie(s, Q, e, w, h, mat, zu=False): s.B.leiste([s.P(x, e, z) for x, z in Q], w, h, mat, s.N, zu)
    def strang(s, x0, x1, prof, mat):      # geschlossener Körper: Profil [(e, z)…] (konvex) entlang x
        A, C = [[s.P(x, e, z) for e, z in prof] for x in (x0, x1)]; c = np.mean(A + C, 0); k = len(prof); fo(s.B, A, c, mat); fo(s.B, C, c, mat); [fo(s.B, [A[i], C[i], C[(i + 1) % k], A[(i + 1) % k]], c, mat) for i in range(k)]
    def kasten(s, x0, x1, e0, e1, z0, z1, mat): s.strang(x0, x1, [(e0, z0), (e1, z0), (e1, z1), (e0, z1)], mat)
def fo(B, P, c, mat):       # Fläche eines konvexen Körpers mit Mitte c, Vorderseite außen
    Q = [np.array(p, float) for p in P]; n = sum(np.cross(Q[a] - Q[0], Q[a + 1] - Q[0]) for a in range(1, len(Q) - 1)); B.f([tuple(q) for q in (Q if n @ (np.mean(Q, 0) - c) < 0 else Q[::-1])], mat)
def balken(B, p, q, a, b, mat):       # geschlossener Balken p→q, Querschnitt a × b
    p, q, a, b = (np.array(t, float) for t in (p, q, a, b)); V = [p, p + a, p + a + b, p + b]; W = [v + q - p for v in V]; c = np.mean(V + W, 0); fo(B, V, c, mat); fo(B, W, c, mat); [fo(B, [V[i], W[i], W[(i + 1) % 4], V[(i + 1) % 4]], c, mat) for i in range(4)]
def pfad(w, zk, zs, beine=(0.,), k=6):      # Spitzbogen: Weite w, Kämpfer zk, Scheitel zs; von links unten über den Scheitel nach rechts unten
    a, s = w / 2, zs - zk; r = (a * a + s * s) / 2 / a; t = math.asin(min(1, s / r)); R = [(a - r + r * math.cos(t * i / k), zk + r * math.sin(t * i / k)) for i in range(k + 1)]; R[-1] = (0., zs); L = [(-x, z) for x, z in R]; b = [z for z in beine if z < zk - .02]
    return [(-a, z) for z in b] + L + R[::-1][1:] + [(a, z) for z in b[::-1]]
def trichter(E, ringe, mat, beine=(0.,), k=6):       # gestuftes Gewände: ringe [(e, w, zk, zs)…] von außen nach innen; mat(i, j, m) mit m = Segmentzahl
    S = [pfad(w, zk, zs, beine, k) for _, w, zk, zs in ringe]; m = len(S[0]) - 1
    for i in range(len(ringe) - 1):
        e0, e1 = ringe[i][0], ringe[i + 1][0]; A, C = S[i], S[i + 1]
        for j in range(m):
            q = mat(i, j, m); E.B.f([E.P(A[j][0], e0, A[j][1]), E.P(A[j][0], e1, A[j][1]), E.P(A[j + 1][0], e1, A[j + 1][1]), E.P(A[j + 1][0], e0, A[j + 1][1])], q)
            if math.dist(A[j], C[j]) > .01: E.B.f([E.P(A[j][0], e1, A[j][1]), E.P(C[j][0], e1, C[j][1]), E.P(C[j + 1][0], e1, C[j + 1][1]), E.P(A[j + 1][0], e1, A[j + 1][1])], q)
def ziffern(B, p, n, r):       # vergoldete römische Ziffern, Sonne, laufende Zeiger, ohne Rand (wie am Turm)
    n = np.array(n, float); w = np.array([0, 0, 1.]); u = np.cross(n, w); p = np.array(p, float)
    for i, t in enumerate(('XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI')):
        a = i * pi / 6; R = u * math.sin(a) + w * math.cos(a); Q = u * math.cos(a) - w * math.sin(a); br = {'I': .105, 'V': .2, 'X': .2}; x = -sum(br[c] for c in t) / 2; K = lambda o, q: tuple(p + (R * q + Q * o) * r)
        for c in t:
            m = x + br[c] / 2; x += br[c]; s = {'I': [((m, .68), (m, 1.))], 'V': [((m - .075, 1.), (m, .68)), ((m + .075, 1.), (m, .68))], 'X': [((m - .075, 1.), (m + .075, .68)), ((m + .075, 1.), (m - .075, .68))]}[c]
            for k, (g, h) in enumerate(s): B.leiste([K(*g), K(*h)], .055 * r, .11 + .015 * k, 'gold', tuple(n))
    S = sg.Polygon([((.27 if i % 2 else .13) * r * math.sin(pi * i / 14), (.27 if i % 2 else .13) * r * math.cos(pi * i / 14)) for i in range(28)]); B.platte(tuple(p + n * .12), tuple(u), (0, 0, 1), S, 'gold', 0., tuple(n)); c = B.T(p + n * .2)
    B.uhren += [(q, c, B.V(u * r * l), B.V(w * r * l), 1) for q, l in (('h', .55), ('m', .86))]
def rand(E, G, e0, e1, mat):       # ausgeschnittene Platte mit Dicke (e0 vorn, e1 hinten)
    G = sg.polygon.orient(G, 1.); E.platte(G, e0, mat); E.rueck(G, e1, mat); C = list(G.exterior.coords); [E.B.f([E.P(p[0], e1, p[1]), E.P(q[0], e1, q[1]), E.P(q[0], e0, q[1]), E.P(p[0], e0, p[1])], mat) for p, q in zip(C, C[1:])]
def bau(B):
    D, H, S, K = 'rst', 'st', 'tl', 'cu'; ym = 1.8; Y = math.sqrt(.95 ** 2 - .45 ** 2); TE = 'hex:2b8f8a'
    SOCK = [(-.05, 1.), (.2, 1.), (.2, 1.12), (-.05, 1.4)]; z1 = 2.7; KAFF = [(-.05, z1 - .12), (.17, z1 - .12), (.17, z1), (-.05, z1 + .18)]
    def zone(E, L, F, oben, luecke=(), tor=None):        # Mauer mit schrägen Fenstergewänden über dem Kaffgesims; F = [(Mitte, Weite, Scheitel, Bahnen, Licht)…]
        A, C = E.P(-L / 2, 0, 0)[:2], E.P(L / 2, 0, 0)[:2]; P = [(0, oben - z1)]; k = .7
        for m, w, zs, n, l in F: zk = zs - Y * w; P += [(L / 2 + x + m, oben - z) for x, z in pfad(w + k, zk, zk + Y * (w + k), (z1,))]
        P = P + [(L, oben - z1), (L, 0), (0, 0)]
        if tor: P = list(sg.Polygon(P).difference(sg.Polygon([(L / 2 + tor[0] + x, oben - z) for x, z in tor[1]])).exterior.coords)[:-1]
        B.wand(A, C, z1, oben, D, [], P); g = [-L / 2] + [v for q in luecke for v in q] + [L / 2]
        for a, b in zip(g[::2], g[1::2]): B.wand(E.P(a, 0, 0)[:2], E.P(b, 0, 0)[:2], 0, z1, D); E.strang(a, b, SOCK, H); E.strang(a, b, KAFF, H)
        for m, w, zs, n, l in F:
            G = Eb(B, E.P(m, 0, 0)[:2], E.u); zk = zs - Y * w; trichter(G, [(e, v, zk, zk + Y * v) for e, v in ((0., w + k), (-.12, w + k), (-.13, w + k * .6), (-.3, w + k * .6), (-.31, w + .1), (-.62, w + .1))], lambda i, j, q: H if i < 2 else D, (z1,)); q = w / 2 + .3
            B.wand(G.P(-q, -.55, 0)[:2], G.P(q, -.55, 0)[:2], z1 - .3, zs + .5, D, mass(q, z1 + .55, w, zs - z1 - .55, n, H, l)); G.strang(-w / 2 - k / 2, w / 2 + k / 2, [(-.6, z1 - .08), (.18, z1 - .08), (.18, z1 + .02), (-.6, z1 + .6)], H)
    def rohr(x, y, z0, z1_, n): B.stab((x + n[0] * .12, y + n[1] * .12, z0), (x + n[0] * .12, y + n[1] * .12, z1_), .065, 'blei', 6)
    # ---- Schiff ----
    yS, yN, zt, zf = 8.4, -5., 10.6, 20.; xW, xE = -12.7, 12.; mx, L = (xW + xE) / 2, xE - xW; st = (zf - zt) / (yS - ym); PF = [-7.2, -1.1, 4.7, 11.3]
    E = Eb(B, (mx, yS), (1, 0)); zone(E, L, [(x - mx, w, 8.9 if x > -9 else 9., n, None) for x, w, n in ((-4.15, 1.8, 3), (1.8, 1.8, 3), (7.95, 1.9, 3))], zt - .06, [(-10.9 - mx, -8.9 - mx)], (-9.9 - mx, pfad(1.9, 2.35, 4., (0.,))))
    G = Eb(B, (-9.9, yS), (1, 0)); trichter(G, [(.06, 1.9, 2.35, 4.), (-.14, 1.9, 2.35, 4.), (-.15, 1.6, 2.35, 3.78), (-.32, 1.6, 2.35, 3.78), (-.33, 1.34, 2.35, 3.55), (-.55, 1.34, 2.35, 3.55)], lambda i, j, q: H, (0.,)); G.platte(sg.box(-1., 0, 1., z1 + 1.6).difference(sg.Polygon(pfad(1.9, 2.35, 4., (-.1,)))), .05, D)
    G.platte(sg.Polygon(pfad(1.4, 2.35, 3.58, (0.,))), -.5, 'holz'); [G.linie([(x, .3), (x, 3.4 - abs(x) * 1.4)], -.5, .04, .04, 'holz') for x in (-.45, -.22, 0, .22, .45)]; [G.linie([(v * .62, z), (v * .12, z)], -.48, .07, .05, 'iron') for v in (-1, 1) for z in (.75, 2.)]; G.linie(pfad(2.1, 2.35, 4.14, (.3,)), .03, .16, .1, H); G.kasten(-1.05, 1.05, -.6, .3, 0, .15, H); [G.kasten(v * 1. - .03, v * 1. + .03, -.05, .06, 0, z1 + 1.6, D) for v in (-1, 1)]
    E = Eb(B, (mx, yN), (-1, 0)); zone(E, L, [(-(x - mx), 1.7, 8.8, 3, None) for x in (-9.9, -4.15, 1.8)], zt - .06)
    for x in PF[:3]:
        B.strebe(x, yS, (0, 1), 1., [(0, 4.4, 1.55), (4.4, 8.9, 1.05)], D, H)
        if x < 4: B.strebe(x, yN, (0, -1), .95, [(0, 4.4, 1.2), (4.4, 8.9, .8)], D, H)
    B.strebe(PF[3], yS, (0, 1), 1.1, [(0, 8.6, 1.35)], D, H)
    B.giebel((xE, yS), (xE, yN), 0, zt - .07, zf - .07, D, []); B.giebel((xW, yN), (xW, yS), 0, zt - .07, zf - .07, D, []); r0, r1 = xW - .25, xE + .25; zu = zt - .4 * st
    B.f([(r0, yS + .4, zu), (r1, yS + .4, zu), (r1, ym, zf), (r0, ym, zf)], S); B.f([(r1, yN - .4, zu), (r0, yN - .4, zu), (r0, ym, zf), (r1, ym, zf)], S); B.leiste([(r0, ym, zf), (r1, ym, zf)], .36, .12, S)
    for s, y, x0_, x1_ in ((1, yS + .4, r0, r1), (-1, yN - .4, r0, 4.7)): B.leiste([(x0_, y, zu - .1), (x1_, y, zu - .1)], .17, .16, 'blei', (0, s, 0)); B.f([(x0_, y, zu), (x1_, y, zu), (x1_, y - s * .45, zu - .04), (x0_, y - s * .45, zu - .04)], H)
    for x in (r0, r1):        # Ortgang als geschlossener Balken
        for s in (1, -1): p, q = np.array([x, ym + s * (yS - ym + .4), zu + .05]), np.array([x, ym, zf + .05]); u = (q - p) / np.linalg.norm(q - p); balken(B, p, q, (.3 if x < 0 else -.3, 0, 0), np.cross(u, (1, 0, 0)) * (.3 if np.cross(u, (1, 0, 0))[2] < 0 else -.3), S)
    h0, h1, h2 = (r1 - .02, yS + .42, zu + .06), (r1 + 2.1, 7.32, 9.78), (r1 - .02, ym + .1, zf + .04); B.f([h0, h1, h2], S); B.f([h0, (r1 - .02, 6.8, 9.7), (r1 + 2.1, 6.8, 9.7), h1], H); B.leiste([h0, h2], .3, .12, S, (.5, .4, .8)); B.leiste([tuple(np.array(h0) - [0, 0, .1]), tuple(np.array(h1) - [0, 0, .1])], .17, .16, 'blei', (.57, .82, 0))
    # ---- Chor ----
    a, b = 6.9, -3.2; zc, zk = 10.1, 19.8; ch = [(xE - .1, a), (19.4, a), (23.2, 4.), (23.2, -.3), (19.4, b), (xE - .1, b)]
    for i, (p, q) in enumerate(zip(ch, ch[1:])):
        l = math.dist(p, q); E = Eb(B, np.mean([p, q], 0), np.array(q) - p); zone(E, l, [(14.45 - E.p[0], 1.4, 8.7, 2, 'dim'), (17.85 - E.p[0], 1.4, 8.7, 2, 'dim')] if i == 0 else [] if i == 4 else [(0, 1.9, 8.9, 3, 'dim')] if i == 2 else [(0, 1.4, 8.7, 2, 'dim')], zc)
    c = np.array([17.2, ym]); sp = (18.3, ym, zk); Q = [(*(np.array(p) + (np.array(p) - c) / math.dist(p, c) * .5), zc - .4) for p in ch]; Q[0] = (xE - .2, a + .4, zc - .4); Q[-1] = (xE - .2, b - .4, zc - .4); fi = (xE - .2, ym, zk)
    Q[1] = (Q[1][0], a + .4, zc - .4); Q[4] = (Q[4][0], b - .4, zc - .4); B.f([Q[0], Q[1], sp, fi], S); B.f([Q[4], Q[5], fi, sp], S); [B.f([Q[i], Q[i + 1], sp], S) for i in (1, 2, 3)]; B.leiste([fi, sp], .36, .12, S); [B.leiste([Q[i], sp], .3, .1, S, (.8, (Q[i][1] - ym) * .2, 1)) for i in (1, 2, 3, 4)]
    B.dreh(sp[0], ym, [(zk - .2, .22), (zk + .15, .2), (zk + .25, .05)], S, 6)
    for i, (p, q) in enumerate(zip(Q, Q[1:])): p, q = np.array(p), np.array(q); u = (q - p) / np.linalg.norm(q - p); n = np.array([-u[1], u[0], 0]); d = np.array([0, 0, .1]); B.leiste([tuple(p - u * .06 * (i > 0) - d), tuple(q + u * .06 * (i < 4) - d)], .17, .16, 'blei', tuple(n)); g = [np.array([*ch[k], zc - .42]) - n * .05 for k in (i, i + 1)]; B.f([tuple(p), tuple(q), tuple(g[1]), tuple(g[0])], H)
    B.strebe(16.2, a, (0, 1), .8, [(0, 4.4, 1.1), (4.4, 8.4, .75)], D, H)
    for p in ch[1:4]: B.strebe(*p, np.array(p) - c, .85, [(0, 4.4, 1.2), (4.4, 8.4, .8)], D, H)
    B.strebe(19.5, b + .42, (1, 0), .7, [(0, 4.4, .95), (4.4, 8.4, .65)], D, H)
    for q in ((16.9, a), (-6.4, yS), (5.5, yS)): rohr(*q, 0, zc - .3 if q[0] > 12 else zu - .1, (0, 1))
    rohr(-6.5, yN, 0, zu - .1, (0, -1)); G = Eb(B, np.mean([ch[1], ch[2]], 0), np.array(ch[2]) - ch[1]); rand(G, sg.box(-.5, 1.2, .5, 2.4), .12, -.05, 'sd'); G = Eb(B, (23.2, 1.85), (0, -1)); rand(G, sg.box(-.7, 1.2, .7, 2.45), .12, -.05, 'sd')        # Grabplatten am Chor
    # ---- Sakristei Nord mit Schleppdach ----
    ya, yf, wx, ex = -10.2, -6.4, 4.9, 19.3; za, zg, zb = 4.6, 8.78, 6.75; m = (zg - za) / (yf - ya)
    B.wand((ex, ya), (wx, ya), 0, za - .06, D, [reihe(4, 1.7, 1.1, 2., 's', 1., nx=2, nz=3, r='ws')])
    Lw = yN + .2 - ya; hw = 10.35; d_ = .07; B.wand((wx, ya), (wx, yN + .2), 0, hw, D, [*fen(1.7, 1.7, 1., 1.9, 's', 2, 3, 'ws'), *bogen(1.7, 1.7, 1., 1.9, .15, 's')], [(0, hw - za + d_), (yf - ya, hw - zg + d_), (Lw, d_), (Lw, hw), (0, hw)])
    lo = b + .15 - ya; B.wand((ex, b + .15), (ex, ya), 0, zg, D, [*auf(lo - 3.95, 3.4, 1.9, 4., 'sd', 'g'), *lam(lo - 3.95, 5.4, .34, .8, 'r'), *bogen(lo - 3.95, 3.4, 1.9, 4., .2, 'g'), *lin([(lo - 5.05, 3.35), (lo - 2.85, 3.35)]), *auf(1.2, 2.2, 1.1, .7, 'dh')], [(0, zg - zb + d_), (lo - (yf - ya), d_), (lo, zg - za + d_), (lo, zg), (0, zg)])
    B.wand((xE + .02, yN + .15), (xE + .02, yf), 0, hw, D, [], [(0, 0), (yN + .15 - yf, hw - zg), (yN + .15 - yf, hw), (0, hw)])
    for G_, l_ in ((Eb(B, ((wx + ex) / 2, ya), (-1, 0)), ex - wx), (Eb(B, (ex, (ya + b) / 2), (0, -1)), b - ya), (Eb(B, (wx, (ya + yN) / 2), (0, 1)), yN - ya)): G_.strang(-l_ / 2 - .2, l_ / 2 + .2, SOCK, H)
    tr = ya - .4; zq_ = za - .4 * m; w0, w1 = wx - .25, ex + .25; yk = yN + .1; zk_ = zt - .4 * st + .4 * st + .1 * st - .06      # oben unter die Ziegel des Langhauses
    B.f([(w1, tr, zq_), (w0, tr, zq_), (w0, yf, zg), (w1, yf, zg)], S); B.f([(xE + .3, yf, zg), (w0, yf, zg), (w0, yk, zk_), (xE + .3, yk, zk_)], S); B.f([(xE, yf, zg), (w1, yf, zg), (w1, b + .1, zb), (xE, b + .1, zb)][::-1], S)
    B.leiste([(xE + .3, yf, zg), (w1, yf, zg)], .34, .12, S); B.leiste([(w0, tr, zq_ - .1), (w1, tr, zq_ - .1)], .17, .16, 'blei', (0, -1, 0)); B.f([(w0, tr, zq_), (w1, tr, zq_), (w1, ya + .05, zq_ - .04), (w0, ya + .05, zq_ - .04)], H)
    for x, v, Z_ in ((w0, .3, [(tr, zq_), (yf, zg), (yk, zk_)]), (w1, -.3, [(tr, zq_), (yf, zg), (b + .1, zb)]), (xE + .3, -.35, [(yf, zg), (yk, zk_)])):
        for p, q in zip(Z_, Z_[1:]): balken(B, (x, p[0], p[1] - .32), (x, q[0], q[1] - .32), (v, 0, 0), (0, 0, .37), S)
    rohr(ex + .02, b - .15, 0, zb, (1, 0)); rohr(wx + .5, ya, 0, zq_ - .1, (0, -1))
    # ---- Duve-Kapelle (1655): Pilaster, Muschelnischen, Rollwerkgiebel, Pyramidendach ----
    U = 'sb'; q = 5.8e-3; cxk = 14.65; hb = 2.72; yv = 9.9; zg_ = 3.5
    B.prisma([(cxk - hb, 6.6), (cxk + hb, 6.6), (cxk + hb, yv - .85), (cxk - hb, yv - .85)], 0, zg_, U)
    F = Eb(B, (cxk, yv), (1, 0)); O = Eb(B, (cxk + hb, (a + yv) / 2), (0, -1)); W_ = Eb(B, (cxk - hb, 9.2), (0, 1)); lO = yv - a
    B.wand(F.P(-hb, 0, 0)[:2], F.P(hb, 0, 0)[:2], 0, zg_, U, [q_ for v in (-1, 1) for q_ in fen(hb + v * 1.72, 2.2, .5, .5, 'o', 3, 3, TE, 'dim', .03)], [(0, 0), (2 * hb, 0), (2 * hb, zg_)] + [(hb + x, zg_ - z) for x, z in [(.64, 0), (.64, 1.8)] + [(.64 * math.cos(t), 1.8 + .64 * math.sin(t)) for t in np.linspace(0, pi, 11)] + [(-.64, 0)]] + [(0, zg_)])
    bo = [(.64, 0), (.64, 1.8)] + [(.64 * math.cos(t), 1.8 + .64 * math.sin(t)) for t in np.linspace(0, pi, 11)[1:]] + [(-.64, 0)]; [B.f([F.P(p[0], 0, p[1]), F.P(r[0], 0, r[1]), F.P(r[0], -.4, r[1]), F.P(p[0], -.4, p[1])], U) for p, r in zip(bo, bo[1:])]
    B.wand(F.P(-.75, -.38, 0)[:2], F.P(.75, -.38, 0)[:2], 0, 2.6, U, fen(.75, 1.7, 1.2, .74, 'b', 4, 2, TE, 'dim', .05)); F.platte(sg.box(-.7, 0, .7, 1.8).union(sg.Point(0, 1.8).buffer(.68)).difference(sg.Point(0, 1.84).buffer(.53).intersection(sg.box(-1, 1.84, 1, 3))), -.3, TE)
    for v in (-1, 1): x_ = sorted((v * hb, v * (hb - .3))); F.kasten(*x_, -.9, -.012, 0, zg_, U)
    F.linie([(-.62, 1.78), (.62, 1.78)], -.3, .1, .08, TE); F.linie([(0, .15), (0, 1.75)], -.3, .05, .05, TE); [F.linie([(x, .3), (x, 1.68)], -.3, .035, .03, TE) for x in (-.5, -.37, -.25, -.12, .12, .25, .37, .5)]; F.kasten(.08, .14, -.3, -.2, 1., 1.06, 'dark'); F.kasten(.08, .24, -.23, -.19, 1.02, 1.05, 'dark'); F.kasten(-.75, .75, -.4, .3, 0, .13, 'dh')
    F.linie([(.78 * math.cos(t), 1.82 + .78 * math.sin(t)) for t in np.linspace(pi, 0, 13)], .0, .2, .1, U); F.kasten(-.12, .12, 0, .2, 2.45, 2.75, U)
    for v in (-1, 1): F.kasten(v * .8 - .12, v * .8 + .12, -.02, .08, .15, 1.74, U); F.kasten(v * .8 - .17, v * .8 + .17, -.02, .13, 1.72, 1.84, U)
    def glied(E, x0, x1, pil_):       # Sockel, Pilaster mit Engelsköpfen, Gebälk
        for u0, u1 in (((x0, -.95), (.95, x1)) if E is F else ((x0, x1),)): E.strang(u0, u1, [(-.05, 0), (.17, 0), (.17, .16), (.08, .26), (-.05, .26)], U); E.strang(u0, u1, [(-.05, .86), (.1, .86), (.15, .93), (.15, .98), (.03, 1.04), (-.05, 1.04)], U)
        E.strang(x0, x1, [(-.05, 2.86), (.08, 2.86), (.08, 2.98), (-.05, 3.02)], U); E.strang(x0 - .14, x1 + .14, [(-.05, 3.2), (.1, 3.2), (.3, 3.4), (.32, 3.5), (-.05, 3.56)], U)
        for x in pil_: E.kasten(x - .2, x + .2, -.02, .11, .2, .9, U); E.kasten(x - .17, x + .17, -.02, .09, 1., 2.9, U); E.kasten(x - .21, x + .21, -.02, .14, 1., 1.12, U); E.kasten(x - .21, x + .21, -.02, .15, 2.72, 2.84, U); E.kasten(x - .2, x + .2, -.02, .13, 2.95, 3.25, U); t = E.P(x, .1, 0); B.dreh(t[0], t[1], [(2.46, .02), (2.52, .1), (2.6, .11), (2.68, .02)], U, 6); E.linie([(x - .19, 2.62), (x - .1, 2.54), (x, 2.5), (x + .1, 2.54), (x + .19, 2.62)], .08, .07, .05, U)
    def muschel(E, x, z, w, h):
        rand(E, sg.box(x - w / 2, z, x + w / 2, z + h - w / 2), .05, -.03, 'sd'); [E.linie([(x, z + h - w / 2), (x + w * .5 * math.cos(t), z + h - w / 2 + w * .5 * math.sin(t))], .0, .035, .06, U) for t in np.linspace(.1, pi - .1, 9)]; E.linie([(x + w * .55 * math.cos(t), z + h - w / 2 + w * .55 * math.sin(t)) for t in np.linspace(0, pi, 9)], .0, .06, .07, U); E.kasten(x - w * .62, x + w * .62, -.02, .1, z + h - w / 2 - .06, z + h - w / 2, U); E.kasten(x - w * .6, x + w * .6, -.02, .13, z - .08, z, U); [E.linie([(x - w * .38, zz), (x + w * .38, zz)], .045, .02, .015, U) for zz in np.arange(z + .12, z + h - w / 2 - .12, .1)]
    def rollgiebel(E, w, h, ov):       # geschweifter Giebel mit Schriftoval, Wappen, Voluten
        P = [(1., 0), (1.02, .13), (.9, .22), (.84, .3), (.72, .42), (.6, .57), (.5, .72), (.4, .75), (.33, .86), (.3, 1.), (.22, 1.08), (.12, 1.2), (.05, 1.32)]; G = sg.Polygon([(x * w, zg_ + z * h) for x, z in P] + [(-x * w, zg_ + z * h) for x, z in P[::-1]]).buffer(0); rand(E, G, .0, -.24, U); ow, oh = ov; zo = zg_ + h * .5
        El = lambda a_, b_: [(a_ * math.cos(t), zo + b_ * math.sin(t)) for t in np.linspace(0, 2 * pi, 25)[:-1]]; rand(E, sg.Polygon(El(ow, oh)), .07, -.02, 'sd'); E.linie(El(ow + .04, oh + .04), .0, .1, .12, U, True); [E.linie([(-ow * math.sqrt(1 - (d / oh) ** 2) * .85, zo + d), (ow * math.sqrt(1 - (d / oh) ** 2) * .85, zo + d)], .065, .022, .015, U) for d in np.linspace(-oh * .72, oh * .72, 7)]
        for v in (-1, 1):
            E.linie([(v * x * w * .985, zg_ + z * h) for x, z in P[2:9]], -.02, .1, .13, U)
            for x, z, r in ((.93, .1, .13), (.47, .74, .1), (.31, .93, .09)): E.linie([(v * x * w + r * (1 - i / 14) * math.cos(i * .75), zg_ + z * h + r * (1 - i / 14) * math.sin(i * .75)) for i in range(12)], -.01, .05, .12, U)
            if w > 2: E.kasten(v * .62 * w - .13, v * .62 * w + .13, -.02, .1, zg_ + .12, zg_ + .5, U); E.linie([(v * .62 * w + .22 * math.cos(t), zg_ + .32 + .26 * math.sin(t)) for t in np.linspace(0, 2 * pi, 9)[:-1]], -.01, .07, .1, U, True)
        t = E.P(0, -.12, 0)[:2]; B.dreh(*t, [(zg_ + h * 1.28, .14), (zg_ + h * 1.34, .16), (zg_ + h * 1.36, .08), (zg_ + h * 1.46, .1), (zg_ + h * 1.58, .02)], U, 6); B.dreh(*E.P(0, .02, 0)[:2], [(zg_ + h * 1.06, .02), (zg_ + h * 1.1, .12), (zg_ + h * 1.18, .13), (zg_ + h * 1.24, .02)], U, 6)
    glied(F, -hb, hb, (-2.4, -1.17, 1.17, 2.4)); glied(O, -lO / 2, lO / 2, (-lO / 2 + .28, lO / 2 - .28)); glied(W_, -.7, .7, (.42,)); [muschel(F, v * 1.78, 1.12, .52, .98) for v in (-1, 1)]; muschel(O, 0, 1.12, 1.1, 1.62); F.linie([(-.5, 3.1), (.5, 3.1)], .0, .1, .02, 'sd')
    rollgiebel(F, 2.45, 1.25, (.78, .5)); rollgiebel(O, 1.4, 1.12, (.62, .42)); B.f([(cxk - hb - .2, 6.7, zg_ + .05), (cxk + hb + .2, 6.7, zg_ + .05), (cxk + hb + .2, yv + .2, zg_ + .05), (cxk - hb - .2, yv + .2, zg_ + .05)], 'blei')
    for x, y in ((cxk - hb + .05, yv - .15), (cxk + hb - .2, yv - .05), (cxk + hb - .05, yv - .3)): B.kasten(x - .11, y - .11, zg_, .22, .22, .28, U); B.dreh(x, y, [(zg_ + .26, .13), (zg_ + .34, .13), (zg_ + .36, .09), (zg_ + 1.05, .025), (zg_ + 1.06, .05), (zg_ + 1.14, .05), (zg_ + 1.18, .01)], U, 4)
    yc = 8.25; B.dreh(cxk, yc, [(zg_, 1.32), (zg_ + 2.75, .1)], 'kbr', 8); [B.leiste([(cxk + 1.32 / math.cos(pi / 8) * math.cos(w), yc + 1.32 / math.cos(pi / 8) * math.sin(w), zg_), (cxk, yc, zg_ + 2.8)], .07, .05, 'kbr', (math.cos(w), math.sin(w), .5)) for w in pi / 8 + np.arange(8) * pi / 4]
    B.dreh(cxk, yc, [(zg_ + 2.6, .16), (zg_ + 2.9, .1), (zg_ + 3.6, .05), (zg_ + 3.65, .12), (zg_ + 3.78, .16), (zg_ + 3.9, .12), (zg_ + 3.96, .04), (zg_ + 4.3, .01)], K, 8)
    # ---- Turm ----
    x0, x1, y0, y1 = -21.9, -11.9, -3.8, 7.4; cx, cy = -16.9, ym; E4 = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; zq = 20.6; zh = 27.2; R = 'dq'; TU = 'st'; AE = 'rs'
    def tw(i, L):
        u = L / 2; t = []
        t += [lam(u, 14.4, 1.7, 4.6, 'g'), bogen(u, 14.3, 1.7, 4.7, .3, 'g'), bogen(u, 14.3, 1.7, 4.7, .6, 'g')] if i != 1 else []
        if i == 3: t += [lam(u, 9.6, .4, 1.4, 'b'), bogen(u, 9.5, .4, 1.5, .18)]
        elif i != 1: t += [lam(u, 9., .4, 1.4, 'b'), bogen(u, 8.9, .4, 1.5, .18)]
        return t + [auf(v, z, 1.15 - (k % 2) * .4, .5, H) for v in (.58, L - .58) for k, z in enumerate(np.arange(1.75, 20., .72)) if i != 3 or z > 7.3]
    B.zug(E4[:3], 0, zq, TU, tw, False); B.zug([E4[2], E4[3]], 0, zq, TU, lambda i, L: tw(2, L), False); lw = y1 - y0; zn = 3.05; ni = pfad(1.7, zn, 4.05, (.9,))
    V = Eb(B, (x0, (y0 + y1) / 2), (0, 1)); hu = lw / 2; B.wand(E4[3], E4[0], 7., zq, TU, tw(3, lw)); B.wand(E4[3], (x0, V.p[1] - 1.4), 0, 7., TU, [auf(.58, z, 1.15 - (k % 2) * .4, .5, H) for k, z in enumerate(np.arange(1.75, 6.6, .72))]); B.wand((x0, V.p[1] + 1.4), E4[0], 0, 7., TU, [auf(hu - 1.4 - .58, z, 1.15 - (k % 2) * .4, .5, H) for k, z in enumerate(np.arange(1.75, 6.6, .72))])
    V.platte(sg.box(-1.4, 0, 1.4, 7.).difference(sg.Polygon(ni)), 0., TU); trichter(V, [(0., 1.7, zn, 4.05), (-.2, 1.7, zn, 4.05), (-.21, 1.4, zn, 3.85), (-.75, 1.4, zn, 3.85)], lambda i, j, k: H, (.9,)); V.platte(sg.box(-.95, .7, .95, 4.3), -.74, 'dh'); V.kasten(-.95, .95, -.76, .16, .72, .92, H); V.linie(pfad(1.85, zn, 4.15, (.92,)), -.01, .16, .1, H); V.strang(-1.25, 1.25, [(-.05, 4.55), (.22, 4.6), (.26, 4.75), (-.05, 4.9)], H)
    V.kasten(-.45, .45, -.7, -.05, .9, 1.15, H); plastik(B, 'figur', *V.P(0, -.4, 0)[:2], 1.14, 2.2, V.n, 'sd'); V.kasten(-.24, .24, -.02, .1, 5.05, 5.2, H); rand(V, sg.box(-.22, 5.2, .22, 6.7), .03, -.05, 'dark'); V.linie([(-.32, 5.2), (-.32, 6.55), (0, 6.95), (.32, 6.55), (.32, 5.2)], .0, .18, .09, H)
    for z, q_ in ((7.15, .2), (13.5, .2), (zq - .28, .3)): B.prisma([(x0 - q_, y0 - q_), (x1 + .05, y0 - q_), (x1 + .05, y1 + q_), (x0 - q_, y1 + q_)], z, z + .16, H, None, H)
    for G_, l_, g in ((V, lw, [(-lw / 2 - .2, -.95), (.95, lw / 2 + .2)]), (Eb(B, (cx, y1), (1, 0)), 10., [(-5.2, 5.)]), (Eb(B, (cx, y0), (-1, 0)), 10., [(-5., 5.2)])):
        for u0, u1 in g: G_.strang(u0, u1, SOCK, H)
    # Achteckgeschoss: dunkler Sandstein, Mauerwerk schräg auf die Turmecken, Kupferzwickel
    O = B.ecke(cx, cy, 5.05, 8); ro = 5.05 / math.cos(pi / 8); zo = 38.2; P8 = O[::-1]; ACHS = 0 if abs(abs((P8[0][0] + P8[1][0]) / 2 - cx) * abs((P8[0][1] + P8[1][1]) / 2 - cy)) < .5 else 1
    def achteck(j, L):
        u = L / 2; k_ = j % 2 == ACHS; t = []
        if k_: t += [auf(u, 21.9, 3., 6.6, AE, 'g'), auf(u, 22.15, 2.3, 5.9, H, 'g'), *[q_ for v in (-.55, .55) for q_ in (*lam(u + v, 22.6, .8, 4.1, 'b'),)]]
        else: t += [*auf(u, 31.4, 1.6, 4., H, 'b'), *lam(u, 31.6, .95, 3.4, 'b'), *auf(u, 31.2, 1.7, .28, H)]
        return t + [auf(v, z, .62 - (k % 2) * .2, .5, AE) for v in (.32, L - .32) for k, z in enumerate(np.arange(zq + 7.4, 37.4, .72)) if abs(z - 29.4) > .5]
    B.zug(P8, zq, zo, R, achteck); B.prisma([(x0 - .12, y0 - .12), (x1 + .12, y0 - .12), (x1 + .12, y1 + .12), (x0 - .12, y1 + .12)], zq - .3, zq + .06, H, K)
    for z, q_ in ((29.5, .16), (zo - .4, .16), (zo - .24, .3)): B.prisma(B.ecke(cx, cy, 5.05 + q_, 8), z, z + .17, AE, None, AE)
    for px, py in E4:
        sx, sy = np.sign(px - cx), np.sign(py - cy); C1, S1 = ro * math.cos(pi / 8), ro * math.sin(pi / 8); a_, b_ = np.array([cx + sx * C1, cy + sy * S1]), np.array([cx + sx * S1, cy + sy * C1]); p = np.array([px + sx * .04, py + sy * .04]); zz = zq - .05
        for g in (a_, b_): B.f([(*p, zz), (*(g + (g - [cx, cy]) * .012), zz), (*(g + (g - [cx, cy]) * .012), zh)], R); g1, g2 = g + (g - [cx, cy]) * .012, g - (g - [cx, cy]) * .1; B.f([(*g1, zz), (*g2, zz), (*g2, zh), (*g1, zh)], R)
        a2, b2 = [g + (g - [cx, cy]) * .02 for g in (a_, b_)]; pp = p + [sx * .06, sy * .06]; B.f([(*pp, zz), (*a2, zh), (*b2, zh)], K); [B.f([(*pp, zz), (*(g + (g - [cx, cy]) * .02), zh), (*(g - (g - [cx, cy]) * .05), zh), (*(p - [sx * .2, sy * .2]), zz)], K) for g in (a_, b_)]; [B.leiste([(*pp, zz), (*g, zh)], .16, .07, K, (sx, sy, .8)) for g in (a2, b2)]; B.leiste([(*a2, zh), (*b2, zh)], .2, .1, K, (sx, sy, .8))
    for n in ((0, 1, 0), (1, 0, 0), (0, -1, 0), (-1, 0, 0)):
        t_ = np.array([-n[1], n[0], 0.]); m_ = np.array([cx, cy, 33.9]) + np.array(n) * 5.12; q = [tuple(m_ + t_ * a_ * 1.75 + [0, 0, b_ * 1.75]) for a_, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; B.f(q, 'uhrd'); G = Eb(B, m_[:2], (n[1], -n[0])); G.kasten(-1.8, 1.8, -.2, -.012, 32.1, 35.7, 'st'); B.leiste(q, .22, .1, 'st', n, True); ziffern(B, tuple(m_), n, 1.5)
    B.dreh(cx, cy, [(zo - .1, 5.1), (zo + .15, 5.55), (zo + .5, 5.6), (zo + .55, 5.)], 'st', 8)
    # Haube (Glocke über flachem Fuß), offene Laterne mit Brüstung, bauchiger Fuß der Nadel (Kupfer), Umriss nach Foto vom 24.7.2022
    P = [(38.7, 5.55), (39.1, 5.2), (39.75, 4.78), (40.4, 4.8), (41.1, 4.66), (41.9, 4.25), (42.7, 3.7), (43.5, 3.3)]; B.dreh(cx, cy, P, K, 8); We = [pi / 8 + i * pi / 4 for i in range(8)]; f8 = 1 / math.cos(pi / 8)
    rip = lambda P: [B.leiste([(cx + r * f8 * math.cos(w), cy + r * f8 * math.sin(w), z) for z, r in P], .16, .11, K, (math.cos(w), math.sin(w), .3)) for w in We]; rip(P)
    for i in range(4):
        w = i * pi / 2 + pi / 4; n = np.array([math.cos(w), math.sin(w)]); p = np.array([cx, cy]) + n * 5.; B.gaube((*p, 39.5), n, 1.15, 1.3, 1.6, K, K, [lam(.575, 39.75, .75, .95, 'r')]); q = p - n * .35
        B.dreh(*q, [(41.2, .3), (41.55, .12), (41.8, .05), (41.85, .16), (42., .23), (42.15, .16), (42.22, .02)], K, 8)
    B.dreh(cx, cy, [(43.4, 3.25), (43.55, 3.55), (43.85, 3.6), (43.95, 3.3), (44., .02)], K, 8); E8 = B.ecke(cx, cy, 2.95, 8)
    for i in range(8):
        w, v = We[i], We[i] + pi / 4; a, b = [np.array([cx + 2.85 * f8 * math.cos(q), cy + 2.85 * f8 * math.sin(q)]) for q in (w, v)]; m_ = (w + v) / 2; G = Eb(B, (a + b) / 2, (math.sin(m_), -math.cos(m_))); l2 = math.dist(a, b) / 2
        bo_ = pfad(1.5, 46.9, 47.75, (45.3,)); A_ = sg.box(-l2, 45.15, l2, 48.25).difference(sg.Polygon([(x, z) for x, z in [(-.75, 45.3)] + [(-.75, 46.95)] + [(.75 * math.cos(t), 46.95 + .75 * math.sin(t)) for t in np.linspace(pi, 0, 11)] + [(.75, 45.3)]])); rand_ = sg.polygon.orient(A_, 1.)
        G.platte(rand_, .0, K); G.rueck(rand_, -.3, K); C = list(rand_.interiors[0].coords); [B.f([G.P(p[0], 0, p[1]), G.P(p[0], -.3, p[1]), G.P(q[0], -.3, q[1]), G.P(q[0], 0, q[1])], K) for p, q in zip(C, C[1:])]
        G.kasten(-l2, l2, -.22, -.05, 43.95, 45.2, K); G.kasten(-l2 - .06, l2 + .06, -.3, .1, 45.1, 45.28, K); [G.linie([(x, 44.15), (x + d_, 45.05)], -.05, .05, .05, K) for x in np.arange(-.8, .81, .4) for d_ in (.2, -.2)]
        B.stab((*a, 43.9), (*a, 48.3), .24, K, 8)
    P = [(48.15, .02), (48.16, 3.1), (48.3, 3.55), (48.5, 3.6), (48.8, 3.35), (49.4, 2.85), (49.8, 2.85), (50.3, 3.1), (50.9, 3.2), (51.6, 3.05), (52.6, 2.65), (53.8, 2.35), (56., 2.05), (73.2, .12)]; B.dreh(cx, cy, P, K, 8); rip(P[3:])
    for z, r in ((54.4, 2.22), (60.5, 1.5)): [B.gaube((cx + (r + .12) * math.cos(w), cy + (r + .12) * math.sin(w), z), (math.cos(w), math.sin(w)), .5, .55, .8, K, K, [lam(.25, z + .1, .28, .4, 'b')]) for w in (0, pi / 2, pi, 3 * pi / 2)]
    B.dreh(cx, cy, [(73., .1), (73.3, .42), (73.7, .5), (74.1, .4), (74.4, .1)], 'gold'); B.stab((cx, cy, 74.4), (cx, cy, 76.6), .05, 'iron'); B.kasten(cx - .03, cy - .1, 75.5, .06, 1., .45, 'gold')
