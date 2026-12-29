"""Das steigende Sachsenross (Friedrich Wilhelm Wolff, 1876) als Netz: weiche Vereinigung runder Kegel, danach vereinfacht → blender/modelle/sachsenross.npz (steht im Modell welfenschloss.py)
Aufruf: python3 blender/modelle/sachsenross_plastik.py   Meter; x = nach vorn, y = quer, z = oben (0 = Oberkante Bronzeplatte). Umriss abgenommen von Niedersachsenross_2005-03-21_01.jpg, Einzelheiten nach …2005-03-10_11.jpeg und Niedersachsenroß.jpg (Wikimedia Commons, nur angesehen)."""
import numpy as np, os, math; from skimage import measure; import fast_simplification as fs
H = .016; LO = np.array((-2.35, -.85, -.06)); N = np.array((286, 107, 252)); G = np.stack(np.meshgrid(*[LO[i] + np.arange(N[i]) * H for i in range(3)], indexing='ij'), -1).astype(np.float32); D = np.full(N, 9., np.float32)
Q = lambda px, pz, y=0.: ((px - 605) / 182, y, (716 - pz) / 182)      # Bildpunkte der Seitenansicht → Meter (Bronzeplatte 2,64 m = 480 Punkte)
def k(a, b, ra, rb=None, w=.06, sy=1., weg=False):
    global D
    rb = ra if rb is None else rb; a, b = np.array(a, np.float32), np.array(b, np.float32); m = max(ra, rb) * max(1, sy) + w + .05; i0 = np.maximum(0, ((np.minimum(a, b) - m - LO) / H).astype(int)); i1 = np.minimum(N, ((np.maximum(a, b) + m - LO) / H).astype(int) + 2); J = tuple(slice(p, max(p, q)) for p, q in zip(i0, i1)); q = G[J].copy()
    if not q.size: return
    q[..., 1] = (q[..., 1] - a[1]) / sy; A = np.array((a[0], 0, a[2]), np.float32); d = np.array((b[0] - a[0], (b[1] - a[1]) / sy, b[2] - a[2]), np.float32); t = np.clip(((q - A) @ d) / max(float(d @ d), 1e-9), 0, 1); e = np.linalg.norm(q - A - t[..., None] * d, axis=-1) - (ra + (rb - ra) * t); o = D[J]
    if weg: t = np.clip(.5 - .5 * (o + e) / w, 0, 1); D[J] = o * (1 - t) - e * t + w * t * (1 - t)
    else: t = np.clip(.5 + .5 * (e - o) / w, 0, 1); D[J] = e * (1 - t) + o * t - w * t * (1 - t)
def zug(P, R, w=.05, sy=1.):
    for i in range(len(P) - 1): k(P[i], P[i + 1], R[i], R[i + 1], w, sy)
def furche(P, r=.02, w=.03):      # flache Rille zwischen Muskeln
    for a, b in zip(P, P[1:]): k(a, b, r, r, w, 1., True)
def ob(px, pz, s, tief=0.):      # Punkt auf der Außenhaut (Seite s) über dem Bildpunkt, tief = Versatz nach außen
    x, _, z = Q(px, pz); i, j = int(round((x - LO[0]) / H)), int(round((z - LO[2]) / H)); L = D[min(max(i, 0), N[0] - 1), :, min(max(j, 0), N[2] - 1)]; ys = np.flatnonzero(L < 0)
    return (x, s * tief if not len(ys) else float(LO[1] + H * (ys[-1] if s > 0 else ys[0])) + s * tief, z)
# Rumpf: Kruppe, Lende, Rippen, Brust; Bauch steigt nach vorn an
zug([Q(432, 418), Q(500, 402), Q(575, 388), Q(650, 358), Q(700, 330)], [.42, .425, .46, .47, .44], .10, .86)
k(Q(728, 300), Q(738, 345), .30, .27, .10, 1.05)
for s in (1, -1):
    k(Q(425, 440, s * .16), Q(452, 478, s * .20), .28, .25, .06); k(Q(398, 420, s * .15), Q(410, 468, s * .17), .20, .19, .10)      # Schenkel, Gesäß
    k(Q(655, 300, s * .20), Q(735, 345, s * .24), .17, .20, .05); k(Q(700, 372, s * .26), Q(745, 350, s * .25), .16, .15, .04)      # Schulter, Oberarm
    k(Q(738, 292, s * .14), Q(752, 318, s * .13), .17, .15, .04)      # Brustmuskeln
    k(Q(470, 366, s * .22), Q(440, 372, s * .22), .10, .10, .06)      # Hüfthöcker
# Hals und Kopf
zug([Q(690, 285), Q(668, 215), Q(655, 160), Q(652, 112)], [.45, .37, .30, .23], .08, .60)
k(Q(655, 78), Q(676, 96), .165, .185, .05, .72); zug([Q(672, 74), Q(715, 80), Q(752, 82)], [.140, .112, .082], .04, .70); k(Q(690, 106), Q(742, 104), .110, .058, .035, .62); k(Q(752, 80), Q(768, 82), .085, .072, .03, .85); k(Q(738, 108), Q(760, 114), .052, .044, .025, .95)      # Schädel, Nasenrücken, Unterkiefer, Nüstern, Kinn
k(Q(788, 101), Q(750, 98), .040, .012, .012, 2.6, True)      # offenes Maul
for s in (1, -1):
    k(Q(684, 108, s * .085), Q(694, 104, s * .085), .100, .075, .035); k(Q(672, 62, s * .075), Q(700, 66, s * .070), .060, .045, .03)      # Ganasche, Stirnrand
for s in (1, -1):
    n = ob(770, 76, s, -.004); k(n, (n[0] + .02, n[1], n[2] - .012), .024, .018, .012, 1, True); q = ob(766, 70, s, -.008); k(q, (q[0] + .05, q[1] - s * .012, q[2] - .012), .016, .012, .012)      # Nüster mit Rand
    e = ob(688, 68, s, .0); k(e, e, .034, None, .012, 1, True); e = ob(688, 68, s, .014); k(e, e, .026, None, .003); a_, b_, c_ = ob(676, 65, s, .012), ob(688, 60, s, .016), ob(701, 67, s, .010); k(a_, b_, .011, .014, .01); k(b_, c_, .014, .010, .01)      # Auge mit Oberlid
    furche([ob(704, 84, s, .004), ob(742, 88, s, .004)], .010, .02); furche([ob(712, 100, s, .006), ob(700, 122, s, .006), ob(676, 128, s, .006)], .012, .03)      # Jochleiste, Ganaschenrand
    furche([ob(700, 158, s, .012), ob(716, 208, s, .014), ob(732, 250, s, .014)], .024, .06)      # Drosselrinne
[(k(Q(642, 64, s * .08), Q(626, 53, s * .115), .046, .040, .02), k(Q(626, 53, s * .115), Q(604, 45, s * .125), .040, .009, .012), k(Q(634, 55, s * .155), Q(614, 47, s * .150), .016, .008, .012, 1, True)) for s in (1, -1)]      # Ohren, angelegt
# Beine
def bein(P, R, gel): zug(P, R, .045); [k(P[i], P[i], r, None, .035) for i, r in gel]
def huf(f, z, w, r=.072):      # Fessel f → Kronrand z, Huf als Kegelstumpf in Richtung w, unten gerade abgeschnitten
    f, z, w = (np.array(q, float) for q in (f, z, w)); w = w / np.linalg.norm(w); k(f, z, .058, .060, .03); k(z, z + w * .13, r, r * 1.34, .010); n = w; e = z + w * .125
    global D
    i0 = np.maximum(0, ((z - .3 - LO) / H).astype(int)); i1 = np.minimum(N, ((z + .3 - LO) / H).astype(int) + 1); J = tuple(slice(a, b) for a, b in zip(i0, i1)); q = G[J]; D[J] = np.where((np.linalg.norm(q - e, axis=-1) < .2) & ((q - z) @ n > .02), np.maximum(D[J], (q - e) @ n), D[J])
    k(z - w * .005, z - w * .004, r * 1.10, None, .012)
bein([Q(432, 470, .22), Q(425, 530, .25), Q(378, 588, .25), Q(402, 632, .25), Q(428, 678, .25)], [.25, .185, .086, .054, .056], [(2, .088), (4, .066)]); k(Q(446, 486, .24), Q(414, 556, .25), .22, .105, .08); k(Q(372, 582, .25), Q(364, 578, .25), .055, .035, .03); zug([Q(368, 584, .25), Q(398, 560, .25)], [.034, .05], .02); k(Q(428, 678, .25), Q(444, 690, .25), .058, .064, .03); k(Q(447, 695, .25), Q(476, 709, .25), .080, .085, .010); k(Q(442, 703, .25), Q(478, 712, .25), .075, .088, .012)
bein([Q(515, 455, -.20), Q(516, 520, -.24), Q(490, 594, -.24), Q(545, 618, -.24), Q(600, 640, -.24)], [.25, .180, .084, .052, .056], [(2, .086), (4, .068)]); k(Q(484, 602, -.24), Q(478, 608, -.24), .050, .030, .03); huf(Q(600, 640, -.24), Q(610, 660, -.24), (.18, 0, -1)); k(Q(604, 712, -.24), Q(608, 694, -.24), .235, .10, .04)      # Huf auf dem kleinen Hügel
bein([Q(752, 352, .27), Q(790, 320, .29), Q(852, 266, .29), Q(884, 296, .28), Q(908, 326, .28)], [.20, .150, .090, .054, .058], [(2, .094), (4, .068)]); huf(Q(908, 326, .28), Q(914, 345, .28), (.32, 0, -1))
bein([Q(745, 380, -.25), Q(800, 396, -.28), Q(900, 396, -.28), Q(930, 436, -.27), Q(952, 476, -.27)], [.20, .150, .090, .054, .058], [(2, .094), (4, .068)]); huf(Q(952, 476, -.27), Q(960, 494, -.27), (.38, 0, -1))
for s, P in ((1, [Q(800, 300, .36), Q(845, 262, .35)]), (-1, [Q(810, 385, -.36), Q(885, 388, -.345)]), (1, [Q(396, 600, .315), Q(420, 660, .308)]), (-1, [Q(510, 606, -.30), Q(585, 636, -.30)])): furche(P, .010, .02)      # Sehnen
# Muskelgrenzen an Schulter, Flanke, Schenkel, Bauch
for s in (1, -1):
    furche([ob(636, 290, s, .016), ob(662, 335, s, .016), ob(684, 392, s, .016)], .022, .09); furche([ob(516, 385, s, .018), ob(503, 425, s, .018), ob(506, 460, s, .016)], .024, .10); furche([ob(690, 300, s, .018), ob(722, 330, s, .020)], .018, .07); furche([ob(396, 440, s, .012), ob(412, 500, s, .012)], .014, .06)
    for i in range(5): x = 545 + 24 * i; furche([ob(x, 380 - 8 * i, s, .014), ob(x + 10, 426 - 9 * i, s, .016)], .004, .07)      # Rippen nur angedeutet
furche([Q(748, 270), Q(765, 330)], .022, .05)
# Schweif: hoch angesetzt, viele gewellte Strähnen, die spitz auslaufen
rn = np.random.default_rng(3); zug([Q(372, 392), Q(345, 378), Q(305, 368)], [.10, .085, .10], .04)
for i in range(30):
    y = ((i % 6) - 2.5) * .036; d_ = rn.uniform(-15, 15); l = rn.uniform(-60, 0) if i % 3 else rn.uniform(-25, 0); f = rn.uniform(0, 6.3); T = np.linspace(0, 1, 9); A = [(346, 380), (300, 366), (262, 392), (248, 440), (242, 495), (236, 545), (222, 585), (208, 614)]; P = []
    for t in T: u = t * 7; j = min(6, int(u)); g = u - j; P.append(Q(A[j][0] + (A[j + 1][0] - A[j][0]) * g + d_ * t ** .7 * 1.5 + 5 * math.sin(f + t * 13) * t, A[j][1] + (A[j + 1][1] - A[j][1]) * g + l * t ** 2 + (abs(d_) * .7 if t > .2 else 0), y * (1 + 1.1 * t) + .014 * math.sin(f + t * 11)))
    zug(P, [.042, .046, .045, .042, .038, .033, .026, .017, .005], .010)
# Mähne: Kamm und gelockte Strähnen, die auf der rechten Halsseite aufliegen; links kürzer; Schopf zwischen den Ohren
K_ = [(628 - 34 * math.sin(t * 2.5) + 10 * t, 62 + 188 * t) for t in np.linspace(0, 1, 60)]; alt = D.copy()
for a_, b_ in zip(K_[::4], K_[4::4]): k(Q(*a_), Q(*b_), .055, .055, .02)
S_ = []
for i in range(58):
    t = i / 57; px, pz = K_[int(t * 59)]; s = 1 if i % 4 else -1; f = rn.uniform(0, 6.3); l = (52 + 46 * math.sin(t * 2.2)) * rn.uniform(.7, 1.15) * (1 if s > 0 else .55); P = []
    for u in np.linspace(0, 1, 9):
        x, z = px + 6 + l * (u * .92) + 6 * math.sin(f + u * 9) * u, pz + l * (u * .62 + .12 * math.sin(u * 5 + f)) + 6 * math.cos(f + u * 8) * u; P.append(ob(x, z, s, .012 + .016 * math.sin(f + u * 10) * (1 - u * .4)))
    S_.append(P)
for P in S_: zug(P, [.034, .038, .037, .035, .031, .026, .021, .014, .005], .006)
for f, dx in ((0, 0), (1.5, 9), (3., -8)): zug([Q(648 + dx * .3, 56, dx * .003), Q(650 + dx, 40, dx * .004), Q(645 + dx * 1.3, 28, dx * .005), Q(654 + dx, 19, 0)], [.040, .032, .020, .005], .010)
d = np.maximum(D, -G[..., 2] - .02); v, f, _, _ = measure.marching_cubes(np.pad(d, 1, constant_values=1.), 0., spacing=(H,) * 3); v = (v + LO - H).astype(np.float32); f = f.astype(np.int32); print('roh', len(f))
def leicht(v, f, ziel):
    for ag in range(2, 9):
        if len(f) > ziel * 1.12: v, f = fs.simplify(v, f, target_count=ziel, agg=ag)
    u, j = np.unique(f, return_inverse=True); return v[u].astype(np.float32), j.reshape(-1, 3).astype(np.int32)
v = v * np.array((1., -1, 1), np.float32); f = f[:, ::-1].copy(); V, F = leicht(v, f, 64000); v0, f0 = leicht(v, f, 9000); np.savez_compressed(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sachsenross.npz'), v=V, f=F, v0=v0, f0=f0); print(len(F), len(f0), V.min(0).round(2), V.max(0).round(2))
