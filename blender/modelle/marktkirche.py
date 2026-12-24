# Marktkirche St. Georgii et Jacobi (14. Jh.): Backsteinhalle; Grundriss/Höhen LGLN (Luftbild, Höhenmodell), Gliederung nach Fotos (Wikimedia Commons)
# Giebel am Turm: Süd und Nord Hexagramm mit Uhr, Ost umgekehrtes Pentagramm ohne Uhr, West nur Uhr. Westportal: Wimperg mit Pentagramm im Kreis, Backsteintrichter, Bronzetür (Original Gerhard Marcks 1959, geschützt: Schmuck hier eigener Entwurf).
from modell import *
KIRCHE = 2; BLICK = -.75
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
def knolle(B, x, y, z, r, mat): B.dreh(x, y, [(z - r, .02), (z - r * .4, r * .9), (z + r * .4, r), (z + r, .02)], mat, 5)
def blume(B, x, y, z, h, mat):      # Kreuzblume
    B.dreh(x, y, [(z - .1, h * .07), (z + h * .3, h * .06), (z + h * .34, h * .13), (z + h * .38, h * .06), (z + h * .8, h * .05), (z + h * .84, h * .11), (z + h * .92, h * .1), (z + h, .02)], mat, 6)
    for i in range(4): a = i * pi / 2 + .4; knolle(B, x + h * .17 * math.cos(a), y + h * .17 * math.sin(a), z + h * .57, h * .13, mat)
def ziffern(B, p, n, r):       # vergoldete römische Ziffern, Sonne, laufende Zeiger, ohne Rand (wie am Turm)
    n = np.array(n, float); w = np.array([0, 0, 1.]); u = np.cross(n, w); p = np.array(p, float)
    for i, t in enumerate(('XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI')):
        a = i * pi / 6; R = u * math.sin(a) + w * math.cos(a); Q = u * math.cos(a) - w * math.sin(a); br = {'I': .105, 'V': .2, 'X': .2}; x = -sum(br[c] for c in t) / 2; K = lambda o, q: tuple(p + (R * q + Q * o) * r)
        for c in t:
            m = x + br[c] / 2; x += br[c]; s = {'I': [((m, .68), (m, 1.))], 'V': [((m - .075, 1.), (m, .68)), ((m + .075, 1.), (m, .68))], 'X': [((m - .075, 1.), (m + .075, .68)), ((m + .075, 1.), (m - .075, .68))]}[c]
            for k, (g, h) in enumerate(s): B.leiste([K(*g), K(*h)], .055 * r, .11 + .015 * k, 'gold', tuple(n))
    S = sg.Polygon([((.27 if i % 2 else .13) * r * math.sin(pi * i / 14), (.27 if i % 2 else .13) * r * math.cos(pi * i / 14)) for i in range(28)]); B.platte(tuple(p + n * .12), tuple(u), (0, 0, 1), S, 'gold', 0., tuple(n)); c = B.T(p + n * .2)
    B.uhren += [(q, c, B.V(u * r * l), B.V(w * r * l), 1) for q, l in (('h', .55), ('m', .86))]
def spitze(B, x, y, z, h): B.stab((x, y, z), (x, y, z + h), .05, 'kup', 6); B.dreh(x, y, [(z + h * .8, .03), (z + h * .84, .17), (z + h * .92, .21), (z + h, .15), (z + h * 1.06, .02)], 'kup', 8)      # Stange mit Kugel auf dem Giebel
def bau(B):
    D, S, K, DK = 'bk', 'tl', 'kup', 'hex:6e6354'; Y = math.sqrt(.95 ** 2 - .45 ** 2)       # Bogenstich wie _bo(…, 'g')
    zt, zf, yq = 20., 39.6, 13.2; xW, xE = -17.3, 21.2; st = (zf - zt) / yq; zu = zt - .5 * st; z1 = 3.6      # z1 = Kaffgesims
    SOCK = [(-.05, 1.35), (.24, 1.35), (.24, 1.5), (-.05, 1.78)]; KAFF = [(-.05, z1 - .12), (.2, z1 - .12), (.2, z1 - .02), (-.05, z1 + .2)]
    def zone(E, L, F, oben=zt - .02, sockel=(), traufe=True):        # Mauer mit gestuften Fensternischen; F = [(Mitte, Weite, Brüstung, Scheitel, Bahnen, Licht)…], sockel = Bereiche ohne Sockel (Portale)
        A, C = E.P(-L / 2, 0, 0)[:2], E.P(L / 2, 0, 0)[:2]; H = oben - z1; P = [(0, H)]
        for m, w, z0, zs, n, l in F: zk = zs - Y * w; w0 = w + (.9 if w > 1.5 else .7); P += [(L / 2 + x, oben - z) for x, z in [(m + a, z) for a, z in pfad(w0, zk, zk + Y * w0, (z1,))]]
        B.wand(A, C, z1, oben, D, [bogenfries(zt - 1.55, .3, L - .3, .9)] if L > 2.2 else [], P + [(L, H), (L, 0), (0, 0)])
        g = [-L / 2] + [v for q in sorted(sockel) for v in q] + [L / 2]
        for a, b in zip(g[::2], g[1::2]): B.wand(E.P(a, 0, 0)[:2], E.P(b, 0, 0)[:2], 0, z1, D); E.kasten(a - (.12 if a == g[0] else 0), b + (.12 if b == g[-1] else 0), -.05, .12, 0, 1.4, 'dq'); E.strang(a - (.2 if a == g[0] else 0), b + (.2 if b == g[-1] else 0), SOCK, 'dq'); E.strang(a - (.14 if a == g[0] else 0), b + (.14 if b == g[-1] else 0), KAFF, 'cu')
        for m, w, z0, zs, n, l in F:
            G = Eb(B, E.P(m, 0, 0)[:2], E.u); zk = zs - Y * w; k = .9 if w > 1.5 else .7; ro = [(0., w + k), (-.2, w + k * .72), (-.4, w + k * .44), (-.6, w + k * .16), (-.76, w + k * .16)]
            trichter(G, [(e, v, zk, zk + Y * v) for e, v in ro], lambda i, j, q: D if i % 2 == 0 else 'bkd', (z1 if z0 < 5 else z0 - 1.2,)); q = w / 2 + .3; zo = zs + .6
            B.wand(G.P(-q, -.7, 0)[:2], G.P(q, -.7, 0)[:2], z0 - .6, zo, D, mass(q, z0, w, zs - z0, n, 'patd', l))
            if z0 < 5: G.strang(-w / 2 - k / 2 - .02, w / 2 + k / 2 + .02, [(-.75, z1 - .1), (.21, z1 - .1), (.21, z1 + .03), (-.75, z0 + .05)], 'cu')
        if traufe: E.strang(-L / 2 - (.1 if traufe == 1 else 0), L / 2 + .1, [(-.1, zt - 1.), (.16, zt - 1.), (.44, zt - .82), (.44, zt - .7), (-.1, zt - .05)], D)
    def fluegel(E, w, z0, zk, zs, e, mat='patd'):        # zweiflügelige Metalltür mit Kämpfer, Griffen und Lampe im Scheitel
        G = sg.Polygon(pfad(w + .06, zk, zs + .03, (z0 - .1,))); E.platte(G, e, mat); E.linie([(0, z0), (0, zs - .05)], e, .07, .06, 'cu'); E.linie([(-w / 2, zk), (w / 2, zk)], e, .07, .05, 'cu'); E.linie([(-w / 2 + .04, z0 + .04), (w / 2 - .04, z0 + .04)], e, .09, .05, 'cu'); E.linie(pfad(w - .06, zk, zs - .04, (z0,)), e, .08, .05, 'cu')
        for x in (-.16, .16): E.kasten(x - .06, x + .06, e, e + .045, z0 + 1.0, z0 + 1.36, 'dark'); E.kasten(x - .025, x + .025, e + .04, e + .09, z0 + 1.05, z0 + 1.31, 'mil')
        E.kasten(-.09, .09, e, e + .3, zs - .3, zs - .02, 'iron'); E.kasten(-.07, .07, e + .04, e + .26, zs - .36, zs - .29, 'lampe')
    def seitportal(E, W0, W1, stufen, art):        # Portal vor der Schiffswand: gestufter Trichter in einem flachen Vorbau
        e0 = .5; h = 5.7; zb = stufen * .16; w0, w = (3.8, 1.85) if art == 'bk' else (3.3, 1.9); zk = zb + (2.75 if stufen < 3 else 2.4); zo = zk + (2.5 if stufen < 3 else 2.4) if art == 'bk' else zk + 2.45; zi = zk + 1.4 if art == 'bk' else zk + 1.75; n = 7 if art == 'bk' else 5
        ro = [(e0 - 1.25 * i / n, w0 + (w - w0) * i / n, zk, zo + (zi - zo) * i / n) for i in range(n + 1)] + [(-.85, w, zk, zi)]; G = sg.box(W0, 0, W1, h).difference(sg.Polygon(pfad(w0, zk, zo, (-.1,)))); M = D if art == 'bk' else 'sd'; E.platte(G, e0, M)
        bl = (0., .95, 1.45, 1.95, 2.45); m_ = (lambda i, j, q: 'dq' if min(j, q - 1 - j) == 0 else ('kl' if i == 0 or (i + min(j, q - 1 - j)) % 2 else D)) if art == 'bk' else (lambda i, j, q: 'dq' if min(j, q - 1 - j) == 0 else 'sb' if i == 0 else 'sd')
        trichter(E, ro, m_, bl, 6); fluegel(E, w, zb, zk, zi, -.84, 'patd')
        for x, v in ((W0, -1), (W1, 1)): fo(B, [E.P(x, -.1, 0), E.P(x, e0, 0), E.P(x, e0, h), E.P(x, -.1, h)], np.array(E.P(x - v, .2, 3.)), M)
        E.strang(W0 - .06, W1 + .06, [(-.05, h - .06), (e0 + .14, h - .06), (e0 + .14, h + .05), (-.05, h + .52)], 'cu'); E.strang(-1.8, 1.8, [(-.76, h), (.2, h), (.2, h + .36), (-.76, h + 1.)], 'cu')
        for a, b in ((W0, -w0 / 2), (w0 / 2, W1)): E.kasten(a, b, e0 - .1, e0 + .12, 0, 1.4, 'dq'); E.strang(a, b, [(e0 + p - .02, z) for p, z in SOCK], 'dq')
        for i in range(stufen): t = .36 * (stufen - 1 - i); q = w / 2 + .35 + .36 * (stufen - 1 - i); E.kasten(-q, q, -.8, e0 + .18 + t, 0 if i == 0 else .16 * i - .02, .16 * (i + 1), 'sb')
        if art == 'bk':       # Klinkersäulchen mit Kreuzblumen, Vierpässe in den Zwickeln
            for v in (-1, 1):
                x = v * (w0 / 2 + .16); q = E.P(x, e0 + .06, 0); B.stab((*q[:2], 1.5), (*q[:2], h + .1), .11, 'kl', 6); B.stab((*q[:2], h), (*q[:2], h + .85), .09, 'dq', 6); blume(B, *q[:2], h + .75, .85, 'sd'); c = v * (w0 / 2 - .3); zz = h - .52
                E.platte(sg.Polygon([(c + .52 * math.cos(t), zz + .4 * math.sin(t)) for t in np.linspace(0, 2 * pi, 13)[:-1]]).difference(sg.Polygon(pfad(w0 + .1, zk, zo + .06, (-.1,)))), e0 + .04, 'bkd')
                E.linie([(c + .36 * math.cos(t), zz + .36 * math.sin(t)) for t in np.linspace(0, 2 * pi, 13)[:-1]], e0 + .03, .08, .07, 'sb', True); [E.linie([(c + .17 * math.cos(t) + .14 * math.cos(t + v_), zz + .17 * math.sin(t) + .14 * math.sin(t + v_)) for v_ in np.linspace(-2.2, 2.2, 7)], e0 + .03, .05, .06, 'sb') for t in (0, pi / 2, pi, 3 * pi / 2)]
            E.linie(pfad(w0 + .16, zk, zo + .09, (.95,)), e0 - .01, .16, .08, 'kl')
        else: E.linie(pfad(w0 + .2, zk, zo + .13, (.95,)), e0 - .01, .22, .1, 'sb')
    # ---- Halle ----
    PF = [-10.3, -2.8, 4.5, 11.8, 18.75]; FE = [-13.85, -6.55, .85, 8.15, 15.1]; mx = (xW + xE) / 2; L = xE - xW
    for s in (1, -1):
        E = Eb(B, (mx, s * yq), (s, 0)); f = lambda x: (x - mx) * s; po = (0,) if s > 0 else (0, 4); F = [(f(x), 2.7 if i else 2.5, 6.62 if i in po else 4.35, 17.7, 3, None) for i, x in enumerate(FE)]; zone(E, L, F, sockel=[tuple(sorted((f(FE[i]) - 1.75, f(FE[i]) + 1.75))) for i in po], traufe=2)
        for i in po: x = FE[i]; seitportal(Eb(B, (x, s * yq), (s, 0)), *sorted(((-2.9 if i == 0 else -1.92) * s, (3.1 if i == 0 else 1.92) * s)), 2 if s > 0 or i else 4, 'bk' if i == 0 else 'st')
        for x in PF: B.strebe(x, s * yq, (0, s), 1.15, [(0, z1, 2.1), (z1, 12.4, 1.65), (12.4, 17., 1.1)], D, 'cu'); G = Eb(B, (x, s * yq), (s, 0)); G.kasten(-.68, .68, -.05, 2.2, 0, 1.4, 'dq'); G.strang(-.74, .74, [(1.9, 1.35), (2.3, 1.35), (2.3, 1.5), (1.9, 1.7)], 'dq')
        B.strebe(xW + .4, s * (yq - .4), (-1, s), 1.15, [(0, z1, 2.9), (z1, 12.4, 2.4), (12.4, 16.6, 1.8)], D, 'cu'); G = Eb(B, (xW, s * yq), (s, s * s) if s > 0 else (-1, 1)); G.kasten(-.68, .68, -.05, 2.5, 0, 1.4, 'dq'); G.strang(-.74, .74, [(2.2, 1.35), (2.6, 1.35), (2.6, 1.5), (2.2, 1.7)], 'dq')
        # Westwand neben dem Turm
        a, b = ((xW, 8.), (xW, yq)) if s > 0 else ((xW, -yq), (xW, -8.)); l = yq - 8.; zz = zf - 8. * st; q = [(0, 0), (l, zz - zt)] if s > 0 else [(0, zz - zt), (l, 0)]; B.wand(a, b, 0, zz, D, [], q + [(l, zz), (0, zz)]); G = Eb(B, (xW, s * 10.6), (0, 1)); G.kasten(-2.8, 2.8, -.05, .12, 0, 1.4, 'dq'); G.strang(-2.8, 2.8, SOCK, 'dq'); G.strang(-2.8, 2.8, KAFF, 'cu')
        d_ = np.array([0, -s * 13.7, zf - zu]); d_ /= np.linalg.norm(d_); o = np.array([0, d_[2] * s, abs(d_[1])]); p = np.array([xW - .32, s * 13.75, zu - .02]) + o * .05; e = np.array([xW - .32, s * 7.9, zu + (13.7 - 7.9) * st]) + o * .05; balken(B, p, e, -o * .4, (.5, 0, 0), 'cu')
    # ---- Chor: Haupt- und zwei Nebenapsiden (Luftbild) ----
    HA = [(xE, yq), (23.4, 12.4), (25.1, 10.1), (25.4, 6.9), (28.4, 5.7), (31., 2.4)]; CH = HA + [(x, -y) for x, y in HA[::-1]]
    WW = {1: 1.05, 2: 1.3, 3: 1.3, 4: 2., 5: 2.6}
    for i, (a, b) in enumerate(zip(CH, CH[1:])):
        j = i if i < 6 else 10 - i; l = math.dist(a, b); E = Eb(B, np.mean([a, b], 0), np.array(b) - a); w = WW.get(j); D_ = abs((np.array([xE if j < 3 else 24.6, 0.]) - E.p) @ E.n) + .5; ob = zu + .5 * (zf - zu) / D_ - .06; zone(E, l, [(0, w, 4.35, 17.7 if w > 1.5 else 16.6, 3 if w > 2.2 else 2, 'hi')] if w else [], ob)
        if j == 5:      # vermauerte Nische unter dem Achsfenster
            E.kasten(-1.15, 1.15, -.05, .2, 1.7, 3.3, D); E.platte(sg.box(-.8, 1.95, .8, 3.0), .22, 'dq'); E.linie([(-.8, 1.95), (.8, 1.95), (.8, 3.), (-.8, 3.)], .19, .14, .1, 'sd', True)
        if i == 4: E.kasten(.35, 1.45, -.05, .14, 1.75, 3.35, 'dq'); plastik(B, 'figur', *E.P(.9, .16, 0)[:2], 1.8, 1.45, E.n, 'sd')       # Epitaph
    for i, p in enumerate(CH):
        x, y = p; s = np.sign(y); c = (24.6, 0.) if abs(y) < 6 else (21.4, s * 7.6)
        if i in (0, 3, 8, 11): continue
        n = np.array(p) - c; n /= np.linalg.norm(n); B.strebe(x, y, n, .95, [(0, z1, 1.7), (z1, 12.4, 1.3), (12.4, 16.8, .85)], D, 'cu'); G = Eb(B, p, (n[1], -n[0])); G.kasten(-.58, .58, -.05, 1.8, 0, 1.4, 'dq'); G.strang(-.64, .64, [(1.5, 1.35), (1.9, 1.35), (1.9, 1.5), (1.5, 1.7)], 'dq')
    # Dach: Satteldach bis zum Chor, First läuft durch bis zum Zeltdach der Hauptapsis
    KE = [(xW, yq)] + CH + [(xW, -yq)]; nn = [np.array([-(b[1] - a[1]), b[0] - a[0]]) / math.dist(a, b) for a, b in zip(KE, KE[1:])]; Q = [(*(np.array(p) + (n + m) / (1 + n @ m) * .5), zu) for p, n, m in zip(CH, nn, nn[1:])]
    A, Z = (xE, 0, zf), (24.6, 0, zf); r0 = xW - .3
    for s in (1, -1):
        q = Q[:6] if s > 0 else Q[::-1][:6]; g = lambda *P: B.f(list(P)[::s], S); g((r0, s * 13.7, zu), q[0], A, (r0, 0, zf)); [g(q[i], q[i + 1], A) for i in (0, 1, 2)]; g(q[3], Z, A); [g(q[i], q[i + 1], Z) for i in (3, 4)]
        [B.leiste([q[i], sp], .3, .1, S, (.7, s * .5, 1)) for i, sp in ((0, A), (1, A), (2, A), (4, Z), (5, Z))]; B.leiste([(r0, s * 13.7, zu - .09), (q[0][0], q[0][1], zu - .09)], .17, .14, 'kb', (0, s, 0))
        for a, b in zip(q, q[1:]): u = np.array(b[:2]) - a[:2]; u = u / np.linalg.norm(u); a, b = np.array(a[:2]) - u * .07, np.array(b[:2]) + u * .07; n = np.array([-u[1], u[0]]) * s; B.leiste([(*a, zu - .09), (*b, zu - .09)], .17, .14, 'kb', (*(n / np.linalg.norm(n)), 0))
    B.f([Q[5], Q[6], Z], S); B.leiste([(*Q[5][:2], zu - .09), (*Q[6][:2], zu - .09)], .17, .14, 'kb', (1, 0, 0)); B.leiste([(xW, 0, zf), Z], .36, .12, S); knolle(B, 24.6, 0, zf + .02, .3, S)
    for s in (1, -1):       # Treppentürmchen am Chor mit steinernem Helm
        x, y = 20.4, s * (yq + .35); T = B.ecke(x, y, 1.25)[::-1]; B.zug(T, 0, 21.4, D, lambda i, l: (fen(l / 2, 8., .3, 1.4, 'r', 1, 1, lit='off') if i % 4 == 0 else fen(l / 2, 14., .3, 1.4, 'r', 1, 1, lit='off') if i % 4 == 2 else []) + [*auf(l / 2, 18.7, .55, 2., 'sd', 'g')])
        [B.prisma(B.ecke(x, y, q_), z, z + h_, D, None, D) for z, h_, q_ in ((3.45, .2, 1.34), (12.3, .2, 1.34), (20.95, .18, 1.32), (21.12, .2, 1.4))]; B.prisma(B.ecke(x, y, 1.4), 0, 1.4, 'dq'); B.prisma(B.ecke(x, y, 1.45), 21.3, 21.5, 'dq', None, 'dq'); B.pyramide(B.ecke(x, y, 1.3), 21.48, (x, y, 26.2), 'dq', .1); blume(B, x, y, 25.9, 1.7, 'dq')
    # ---- Turm ----
    cx, a = -24.1, 8.3; zg, zs = 47.6, 67.2; L = 2 * a; m = a; zW = 14.7
    E4 = [(cx - a, a), (cx + a, a), (cx + a, -a), (cx - a, -a)]; N = [(0, 1, 0), (1, 0, 0), (0, -1, 0), (-1, 0, 0)]
    def turm(i):
        t = [] if i == 1 else [ges(30.6), ges(22.4)]; t += [ges(37.4), ges(zg - .1), ges(51.6)]
        for k in (-3., 0, 3.): t += [lam(m + k, 38.6, 1.45, 6.2, 'g'), bogen(m + k, 38.5, 1.45, 6.3, .2, 'g'), bogen(m + k, 38.5, 1.45, 6.3, .42, 'g')]
        if i in (0, 2): t += [q for z, h in ((32., 3.7), (24.2, 4.2)) for q in (lam(m, z, 1.35, h, 'g'), bogen(m, z - .1, 1.35, h + .1, .2, 'g'), bogen(m, z - .1, 1.35, h + .1, .42, 'g'))] + [lam(m, 48.9, .8, 1.5, 'b'), bogen(m, 48.8, .8, 1.6, .16), lam(m, 50.8, .4, .4, 'o')]
        t += [auf(m, 60.35, .36, 4.5, 'bkd'), auf(m - .6, 63.4, .84, .36, 'bkd'), auf(m + .6, 63.4, .84, .36, 'bkd'), lam(m, 65.35, .4, .4, 'o')] + [lam(m + k, z, .45, .55, 'r') for k, z in {3: ((-6., 49.3), (-3.7, 49.3), (3.7, 49.3), (6., 49.3)), 1: ((-3.6, 49.2), (3.6, 49.2))}.get(i, ((-3., 49.2), (3.3, 49.2)))]
        if i != 3: t += [q for k in (-1.2, 1.2) for q in (lam(m + k, 60.5, .55, 1.3, 'b'), bogen(m + k, 60.4, .55, 1.4, .12))]
        return t + [auf(u, z, 1.1 - (k % 2) * .4, .55, 'rs') for u in (.55, L - .55) for k, z in enumerate(np.arange(4.95 if i != 3 else 14.95, 46.6, .75))]
    for i in range(4):
        p, q = E4[i], E4[(i + 1) % 4]; n = np.array(N[i], float); u = np.array([(q[0] - p[0]) / L, (q[1] - p[1]) / L, 0]); M = np.array([cx, 0, 0]) + n * a; E = Eb(B, M[:2], u[:2]); zc, r = 55.95, 3.95
        if i != 3:
            B.giebel(p, q, 0, zg, zs, D, turm(i))
            if i != 1: E.kasten(-a - .12, a + .12, -.05, .12, 0, 4.6, 'dq'); E.strang(-a - .22, a + .22, [(-.05, 4.5), (.24, 4.5), (.24, 4.62), (-.05, 4.9)], 'blei'); B.strebe(-26.5, n[1] * a, n[:2], 1.3, [(0, 4.7, 1.8), (4.7, 12., 1.4), (12., 19.4, 1.)], D, 'blei'); G = Eb(B, (-26.5, n[1] * a), u[:2]); G.strang(-.72, .72, [(-.05, 0), (1.9, 0), (1.9, 4.5), (1.75, 4.72), (-.05, 4.72)], 'dq')
        else: w0 = 2.5; zk = 18.1; B.wand(p, q, zW, zs, D, turm(3), [(0, zs - zg), (m, 0), (L, zs - zg), (L, zs - zW)] + [(m + x, zs - z) for x, z in pfad(w0, zk, zk + Y * w0, (zW,))[::-1]] + [(0, zs - zW)])
        for k in (-1, 1): d = np.array([*(-u[:2] * k * (a + .3)), zs - zg + .7]); d /= np.linalg.norm(d); o = u * k * d[2] + np.array([0, 0, (a + .3) / math.hypot(a + .3, zs - zg + .7)]); P = M + u * k * (a + .3) + [0, 0, zg - .7] + o * .05 - n * .1; balken(B, P - d * .25, M + [0, 0, zs] + o * .05 - n * .1 + d * .1, -o * .42, n * .5, K)
        Z = lambda P, zu=True: E.linie(P, -.02, .2, .13, 'bkd', zu); R = lambda q, w: (q * math.sin(w), zc + q * math.cos(w))
        if i != 3: Z([R(r, w) for w in np.linspace(0, 2 * pi, 49)[:-1]])
        if i in (0, 2): Z([R((r - .08) if k % 2 == 0 else (r - .08) / math.sqrt(3), pi * k / 6) for k in range(12)])       # Hexagramm nur als Umriss, die Uhr sitzt frei darin
        elif i == 1: Z([R(r - .08, pi + 4 * pi * k / 5) for k in range(5)])          # umgekehrtes Pentagramm
        if i != 1: ziffern(B, tuple(M + n * .01 + [0, 0, zc]), n, 2.0)
        spitze(B, *(np.array([cx, 0]) + n[:2] * (a + .05)), zs + .05, 2.6)
        # Kreuzdach
        n2, v2 = n[:2], u[:2]; C = np.array([cx, 0.])
        for k in (-1, 1): B.f([(*(C + n2 * (a + .3) + v2 * k * (a + .3)), zg - .7), (*(C + n2 * (a + .3)), zs), (*C, zs)][::k], K)
        B.leiste([(*(C + n2 * (a + .3)), zs), (*C, zs)], .4, .12, K)
    # ---- Westportal ----
    E = Eb(B, (cx - a, 0), (0, 1)); V = pfad(5.0, 3.9, 8.1, (0.,)); B.wand(E4[3], E4[0], 0, zW, D, [auf(u, z, 1.1 - (k % 2) * .4, .55, 'rs') for u in (.55, L - .55) for k, z in enumerate(np.arange(4.95, 14.2, .75))], [(0, 0), (L, 0), (L, zW)] + [(m + x, zW - z) for x, z in V[::-1]] + [(0, zW)])
    for x0, x1 in ((-a - .12, -4.6), (4.6, a + .12)): E.kasten(x0, x1, -.05, .12, 0, 4.6, 'dq'); E.strang(x0 - .1 if x0 < 0 else x0, x1 if x0 < 0 else x1 + .1, [(-.05, 4.5), (.24, 4.5), (.24, 4.62), (-.05, 4.9)], 'blei')
    # Fenster über dem Portal
    zk = 18.1; w = 1.6; trichter(E, [(-e_, v, zk, zk + Y * v) for e_, v in ((0., 2.5), (.3, 2.2), (.6, 1.9), (.9, 1.75), (.95, 1.75))], lambda i, j, q: D, (zW,)); B.wand(E.P(-1.1, -.92, 0)[:2], E.P(1.1, -.92, 0)[:2], 14.4, 20.2, D, mass(1.1, 15.3, w, zk + Y * w - 15.3, 2, 'dark', 'dim')); E.strang(-1.27, 1.27, [(-.95, zW - .3), (.3, zW - .3), (.3, zW - .05), (-.95, zW + .62)], 'blei')
    zp = lambda x: 16.3 - abs(x) * 11.7 / 3.2; zpx = lambda z: (16.3 - z) * 3.2 / 11.7; O0 = (5.6, 3.9, 8.15); G = sg.Polygon([(-3.1, 0), (3.1, 0), (3.1, zp(3.1)), (0, 16.3), (-3.1, zp(3.1))]); E.platte(G.difference(sg.Polygon(pfad(*O0, (-.1,)))), 1.3, 'sd'); E.rueck(sg.Polygon([(-2., zp(2.)), (2., zp(2.)), (0, 16.3)]), .95, 'dq')
    E.platte(sg.box(-3.3, 0, 3.3, 9.).difference(sg.Polygon(pfad(5.3, 3.9, 7.95, (-.1,)))), 1., 'dq'); B.f([E.P(-3.4, 1., 8.98), E.P(3.4, 1., 8.98), E.P(3.4, -.02, zW), E.P(-3.4, -.02, zW)], 'dq')
    ro = [(1.3, *O0), (1.12, 5.2, 3.9, 7.85), (.94, 4.8, 3.9, 7.6)]; k = 14; ro += [(.78 - 3.7 * i / k, 4.45 - 1.85 * i / k, 3.9 - .6 * i / k, 7.35 - 2.2 * i / k) for i in range(k + 1)] + [(-3.0, 2.6, 3.3, 5.15)]; trichter(E, ro, lambda i, j, q: ('dq' if min(j, q - 1 - j) == 0 else 'sd') if i < 3 else D, (0., 1.5, 2.6), 7)
    E.linie(pfad(5.75, 3.9, 8.24, (1.5,), 7), 1.28, .16, .14, 'sd')
    for v in (-1, 1):
        o = np.array([11.7 * v, 3.2]) / math.hypot(11.7, 3.2); A_, C_ = np.array([3.2 * v, zp(3.2)]) + o * .06, np.array([0, 16.3]) + o * .06; Pz = lambda q, e: np.array(E.P(q[0], e, q[1])); balken(B, Pz(A_, .9), Pz(C_ + [0, .1], .9), Pz(-o * .36, 0) - np.array([*E.p, 0]), (*(E.n * .62), 0), DK)
        for i in range(8): q = A_ + (C_ - A_) * (.12 + i * .108) + o * .1; t = E.P(q[0], 1.2, 0); knolle(B, t[0], t[1], q[1], .2, DK); knolle(B, *E.P(q[0] + v * .16, 1.2, 0)[:2], q[1] + .14, .13, DK)
        # Strebepfeiler mit Figur unter Baldachin und Fiale
        s0, s1 = sorted((2.95 * v, 4.75 * v)); E.strang(s0, s1, [(-.1, 0), (1.35, 0), (1.35, 11.6), (.8, 12.5), (-.1, 12.5)], 'dq'); E.kasten(s0 - .1, s1 + .1, -.05, 1.5, 0, 1.4, 'dq'); E.strang(s0 - .1, s1 + .1, [(1.2, 1.4), (1.5, 1.4), (1.35, 1.75), (1.2, 1.75)], 'dq'); E.strang(s0 - .08, s1 + .08, [(-.05, 4.5), (1.45, 4.5), (1.45, 4.62), (1.3, 4.9), (-.05, 4.9)], 'dq'); E.strang(s0 - .08, s1 + .08, [(.72, 12.42), (1.45, 11.5), (1.45, 11.62), (.72, 12.66)], 'blei')
        s0, s1 = sorted((3.25 * v, 4.5 * v)); E.strang(s0, s1, [(-.1, 12.), (.9, 12.), (.9, 19.3), (-.1, 20.3)], 'dq'); E.strang(s0 - .07, s1 + .07, [(-.05, 20.27), (1., 19.17), (1., 19.3), (-.05, 20.45)], 'blei'); xm = 3.75 * v
        E.strang(xm - .62, xm + .62, [(1.3, 0), (1.95, 0), (1.95, 5.75), (1.3, 5.75)], 'dq'); E.strang(xm - .75, xm + .75, [(1.3, 5.7), (1.85, 5.7), (2.15, 6.05), (2.15, 6.25), (1.3, 6.25)], 'sd')
        t = E.P(xm - .1 * v, 1.78, 0)[:2]; plastik(B, 'figur', *t, 6.2, 2.75, E.n + E.u * -.25 * v, 'pls'); t = E.P(xm + .32 * v, 1.66, 0)[:2]; plastik(B, 'figur', *t, 6.2, 2.15 if v > 0 else 1.5, E.n - E.u * .5 * v, 'pls')
        E.kasten(xm - .5, xm + .5, 1.3, 2.1, 9.35, 11.5, DK); q = [E.P(xm + x_, 1.7 + y_, 0)[:2] for x_, y_ in ((-.45, .45), (.45, .45), (.45, -.45), (-.45, -.45))]; tp = E.P(xm, 1.7, 0)
        for x_, e_, uu in ((0, 2.1, E.u), (.5, 1.7, -E.n), (-.5, 1.7, E.n)): H = Eb(B, E.P(xm + x_, e_, 0)[:2], uu); H.strang(-.42, .42, [(-.2, 9.3), (.06, 9.3), (.06, 9.5), (-.2, 9.5)], DK); H.linie([(-.36, 9.5), (-.36, 10.6), (0, 11.3), (.36, 10.6), (.36, 9.5)], .0, .1, .06, 'sb'); H.platte(sg.Polygon([(-.55, 11.3), (.55, 11.3), (0, 12.6)]), .04, DK); H.linie([(-.52, 11.35), (0, 12.65), (.52, 11.35)], .02, .12, .09, DK)
        B.pyramide(q, 11.45, (*tp[:2], 16.6), DK, .1); [knolle(B, *(np.array(tp[:2]) + (np.array(g) - tp[:2]) * (1 - h_) * 1.02), 11.45 + 5.15 * h_, .12, DK) for g in q for h_ in (.35, .55, .75)]; blume(B, *tp[:2], 16.2, 2., DK)
        # Handlauf
        E.B.stab(E.P(2.02 * v, .5, .95), E.P(1.62 * v, -.6, 1.6), .025, 'iron', 6); [E.B.stab(E.P(x_ * v, e_, z_), E.P((x_ + .3) * v, e_, z_ - .05), .02, 'iron', 6) for x_, e_, z_ in ((1.98, .4, 1.), (1.66, -.5, 1.54))]
    t = E.P(0, 1.2, 0)[:2]; B.dreh(*t, [(16.1, .3), (16.7, .2), (17.6, .17), (17.7, .42), (17.85, .42), (17.95, .2)], DK, 8); blume(B, *t, 17.7, 2.7, DK)
    zr, r = 10.05, 1.22; R = lambda q, w: (q * math.sin(w), zr + q * math.cos(w)); E.linie([R(r, w) for w in np.linspace(0, 2 * pi, 29)[:-1]], 1.28, .15, .16, 'pls', True)       # Rose: Pentagramm im Kreis
    for k in range(5): a_, b_ = 4 * pi * k / 5, 4 * pi * (k + 1) / 5; p, q = np.array(R(r - .05, a_)), np.array(R(r - .05, b_)); c = (p + q) / 2; o = np.array([0, zr]) - c; E.linie([tuple(p), tuple((p * 2 + q) / 3 + o * .16), tuple((p + q * 2) / 3 + o * .16), tuple(q)], 1.28, .1, .12, 'pls')
    for k in range(5): w_ = pi / 5 + 2 * pi * k / 5; E.linie([(R(.8, w_)[0] + .2 * math.cos(t), R(.8, w_)[1] + .2 * math.sin(t)) for t in np.linspace(0, 2 * pi, 9)[:-1]], 1.28, .05, .07, 'pls', True)
    for v in (-1, 1): E.linie([(x * v, z) for x, z in ((1.62, 8.3), (1.42, 8.75), (1.3, 9.1), (1.42, 9.3))], 1.28, .07, .08, 'pls'); E.linie([((zpx(z) - .62) * v, z) for z in np.linspace(11.7, 14., 5)], 1.28, .08, .08, 'pls')
    for i in range(5): E.kasten(-(2.42 - i * .17), 2.42 - i * .17, -3.05, .8 - i * .34, 0 if i == 0 else .15 * i - .02, .15 * (i + 1), 'sb')
    # Bronzetür: Aufteilung wie vor Ort (zwei Flügel, Bogenfeld), der Schmuck ist ein eigener Entwurf: die echten Reliefs von Gerhard Marcks (1959) sind geschützt und werden nicht nachgebildet
    e = -2.96; z0 = .75; w = 2.6; E.platte(sg.Polygon(pfad(w + .1, 3.3, 5.2, (.6,))), e, 'brz'); J = lambda P, b=.05, zu=False, m_='patd': E.linie(P, e - .01, b, .06, m_, zu); J(pfad(w - .08, 3.3, 5.1, (z0,)), .1); J([(-1.27, 3.3), (1.27, 3.3)], .11); J([(0, z0), (0, 3.3)], .07); J([(-1.27, z0 + .04), (1.27, z0 + .04)], .09)
    def lin(p, q, b, h=.07, m_='patd'):       # Blattform mit Grat
        p, q = np.array(p, float), np.array(q, float); d = q - p; n = np.array([-d[1], d[0]]) / np.linalg.norm(d) * b / 2; X = lambda v, t: E.P(v[0], e + t, v[1]); K = [p, p + d * .3 + n * .9, p + d * .62 + n * .75, q, p + d * .62 - n * .75, p + d * .3 - n * .9]; G = [p + d * .3, p + d * .62]
        for i, j, g in ((0, 1, 0), (5, 0, 0), (2, 3, 1), (3, 4, 1)): B.f([X(K[i], .005), X(K[j], .005), X(G[g], h)], m_)
        for i, j in ((1, 2), (5, 4)): B.f([X(K[i], .005), X(K[j], .005), X(G[1], h), X(G[0], h)], m_)
    def bluete(x, z, r, n, dr=0.):
        for i in range(n): a_ = 2 * pi * i / n + dr; lin((x + r * .2 * math.sin(a_), z + r * .2 * math.cos(a_)), (x + r * math.sin(a_), z + r * math.cos(a_)), r * 2.3 / n + .02)
        J([(x + r * .13 * math.cos(t), z + r * .13 * math.sin(t)) for t in np.linspace(0, 2 * pi, 9)[:-1]], .04, True)
    def aehre(x, z, h, v):
        lin((x, z), (x + .02 * v, z + h * .98), .035, .05)
        for i in range(5):
            y = z + h * (.3 + i * .12)
            for s_ in (-1, 1): lin((x, y), (x + s_ * h * .2, y + h * .19), .06)
    def ranke(x, z, h, v):
        P = [(x + v * .13 * math.sin(k * 1.05), z + h * k / 7) for k in range(8)]; J(P, .028)
        for k in range(1, 7): s_ = 1 if k % 2 else -1; lin(P[k], (P[k][0] + s_ * v * .2, P[k][1] + .13), .1)
    for v in (-1, 1):
        for i, (za, zb_) in enumerate(((.84, 1.4), (1.46, 2.02), (2.08, 2.64), (2.70, 3.22))):
            for j, (xa, xb) in enumerate(((.07, .62), (.68, 1.2))):
                xm_, zm = (xa + xb) / 2 * v, (za + zb_) / 2; J([(xa * v, za), (xb * v, za), (xb * v, zb_), (xa * v, zb_)], .035, True); k = (i + j) % 3
                if k == 0: bluete(xm_, zm, .2, 8, .2 * i)
                elif k == 1: aehre(xm_, za + .06, zb_ - za - .1, v)
                else: ranke(xm_, za + .06, zb_ - za - .12, v)
        q = E.P(.13 * v, e, 2.05); B.stab(q, E.P(.13 * v, e + .1, 2.05), .05, 'gold', 8); E.platte(sg.Point(.13 * v, 2.05).buffer(.06, 3), e + .1, 'gold')
    for i in range(16): a_ = pi * i / 8; r0, r1 = .2, (.62 if i % 4 == 0 else .5 if i % 2 == 0 else .36); lin((r0 * math.sin(a_), 4.02 + r0 * math.cos(a_)), (r1 * math.sin(a_), 4.02 + r1 * math.cos(a_)), .1)      # Bogenfeld: strahlender Stern
    for r_ in (.16, .74): J([(r_ * math.cos(t), 4.02 + r_ * math.sin(t)) for t in np.linspace(0, 2 * pi, 25)[:-1]], .035, True)
    E.kasten(-.1, .1, e, e + .3, 4.93, 5.1, 'iron'); E.kasten(-.08, .08, e + .04, e + .26, 4.86, 4.94, 'lampe')
    # Epitaph Heise rechts vom Portal
    E.kasten(5.75, 7.35, .05, .3, 2.6, 5.6, 'sd'); E.strang(5.6, 7.5, [(.05, 4.95), (.45, 4.95), (.5, 5.12), (.05, 5.2)], 'dq'); E.strang(5.65, 7.45, [(.05, 2.5), (.42, 2.6), (.42, 2.75), (.05, 2.75)], 'dq'); E.platte(sg.box(6., 2.95, 7.1, 4.75), .33, 'dq'); [B.stab(E.P(x, .36, 2.75), E.P(x, .36, 4.95), .09, 'dq', 8) for x in (5.87, 7.23)]; E.strang(6., 7.1, [(.05, 5.15), (.34, 5.15), (.34, 5.75), (.05, 5.95)], 'sd'); plastik(B, 'figur', *E.P(6.55, .4, 0)[:2], 3., 1.5, E.n, 'sd')
    # ---- Laterne und Helm (Kupfer) ----
    Q = lambda r: [(cx - r, r), (cx + r, r), (cx + r, -r), (cx - r, -r)]
    B.zug(Q(2.75), 57., 69.2, K, lambda i, l: [auf(l / 2 + k * .76, 60, .09, 9.1, K) for k in range(-3, 4)]); B.dreh(cx, 0, [(68.9, 2.74), (69.1, 2.8), (70.3, 3.3), (70.45, 3.3), (70.46, 2.6)], K, 4); [B.leiste([(cx + 2.8 * i, 2.8 * j, 69.1), (cx + 3.3 * i, 3.3 * j, 70.35)], .12, .08, K, (i, j, .3)) for i in (1, -1) for j in (1, -1)]
    B.zug(Q(2.8), 70.4, 74.3, K, lambda i, l: [auf(l / 2, 71.3, l, .12, K)] + [q for k in (.95, 1.95, 3.65, 4.65) for q in lam(k, 71.6, .68, 1.9, 'b') + bogen(k, 71.5, .68, 2., .1)]); B.dreh(cx, 0, [(74., 2.79), (74.25, 3.1), (74.5, 3.12), (74.52, 2.6)], K, 4)
    zb, zh = 74.45, 79.4
    for i in range(4):
        n = np.array(N[i], float); u = np.array([n[1], -n[0], 0]); C = np.array([cx, 0, 0.]); W = C + n * 2.8; B.wand((W - u * 2.8)[:2], (W + u * 2.8)[:2], zb, zh, K, [auf(2.8 + k, zb + .1, .09, (1 - abs(k) / 2.8) * (zh - zb) - .35, K) for k in (-1.8, -.9, 0, .9, 1.8)], [(2.8, 0), (5.6, zh - zb), (0, zh - zb)])
        for k in (-1, 1):
            p = W + n * .15 + u * k * 3.05 + [0, 0, zb - .25]; q = W + n * .15 + [0, 0, zh + .2]; B.f([tuple(p), tuple(q), tuple(C + [0, 0, zh + .2])][::k], K); d = (q - p) / np.linalg.norm(q - p); o = u * k * d[2] + np.array([0, 0, 3.05 / np.linalg.norm(q - p)]); balken(B, p - n * .25 + o * .04 + d * .22, q - n * .25 + o * .04 + d * .06, -o * .3, n * .3, K)
        spitze(B, *(cx + n[0] * 2.85, n[1] * 2.85), zh + .1, 1.7)
    B.dreh(cx, 0, [(74.6, 2.75), (79., 2.15), (84., 1.4), (90., .62), (95.6, .1)], K, 8)
    for i in range(8): w = pi / 8 + i * pi / 4; f = 1 / math.cos(pi / 8); B.leiste([(cx + r * f * math.cos(w), r * f * math.sin(w), z) for z, r in ((79., 2.15), (84., 1.4), (90., .62), (95.6, .1))], .14, .1, K, (math.cos(w), math.sin(w), .2))
    B.dreh(cx, 0, [(89.7, .7), (89.8, .75), (90., .72), (90.1, .62)], K, 8); B.dreh(cx, 0, [(95.4, .1), (95.8, .5), (96.3, .62), (96.8, .5), (97.2, .1)], 'gold'); B.stab((cx, 0, 97), (cx, 0, 99.6), .06, 'iron')
    for P in ([(-.55, 98.75), (-.2, 98.55), (.25, 98.55), (.5, 98.9), (.75, 98.95), (.62, 99.2), (.38, 99.3), (.15, 98.95), (-.15, 98.95), (-.35, 99.35), (-.65, 99.3), (-.75, 99.)],): G = sg.Polygon(P); H = Eb(B, (cx, 0), (0, 1)); H.platte(G, .03, 'gold'); H.rueck(G, -.03, 'gold')       # Wetterhahn
