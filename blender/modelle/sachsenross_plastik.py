"""Das steigende Sachsenross (Friedrich Wilhelm Wolff, 1876) als Netz: weiche Vereinigung runder Kegel, danach vereinfacht → blender/modelle/sachsenross.npz
Aufruf: python3 blender/modelle/sachsenross_plastik.py   Meter; x = nach vorn, y = quer, z = oben (0 = Oberkante Bronzeplatte). Haltung nach Fotos auf Wikimedia Commons."""
import numpy as np, os, math; from skimage import measure; import fast_simplification as fs
H = .022; LO = np.array((-1.45, -.75, -.06)); N = np.array((175, 69, 180)); G = np.stack(np.meshgrid(*[LO[i] + np.arange(N[i]) * H for i in range(3)], indexing='ij'), -1).astype(np.float32); D = np.full(N, 9., np.float32)
Q = lambda px, pz, y=0.: ((px - 590) / 176, y, (786 - pz) / 176)      # Bildpunkte der Seitenansicht → Meter
def k(a, b, ra, rb=None, w=.06, sy=1., weg=False):
    global D
    rb = ra if rb is None else rb; a, b = np.array(a, np.float32), np.array(b, np.float32); m = max(ra, rb) * max(1, sy) + w + .05; i0 = np.maximum(0, ((np.minimum(a, b) - m - LO) / H).astype(int)); i1 = np.minimum(N, ((np.maximum(a, b) + m - LO) / H).astype(int) + 2); J = tuple(slice(p, max(p, q)) for p, q in zip(i0, i1)); q = G[J].copy()
    if not q.size: return
    q[..., 1] = (q[..., 1] - a[1]) / sy; A = np.array((a[0], 0, a[2]), np.float32); d = np.array((b[0] - a[0], (b[1] - a[1]) / sy, b[2] - a[2]), np.float32); t = np.clip(((q - A) @ d) / max(float(d @ d), 1e-9), 0, 1); e = np.linalg.norm(q - A - t[..., None] * d, axis=-1) - (ra + (rb - ra) * t); o = D[J]
    if weg: t = np.clip(.5 - .5 * (o + e) / w, 0, 1); D[J] = o * (1 - t) - e * t + w * t * (1 - t)
    else: t = np.clip(.5 + .5 * (e - o) / w, 0, 1); D[J] = e * (1 - t) + o * t - w * t * (1 - t)
def zug(P, R, w=.05, sy=1.):
    for i in range(len(P) - 1): k(P[i], P[i + 1], R[i], R[i + 1], w, sy)
# Rumpf: Kruppe, Bauch, Brust
zug([Q(468, 545), Q(520, 520), Q(590, 480), Q(650, 425), Q(690, 395)], [.31, .36, .39, .40, .35], .10, 1.04)
for s in (1, -1): k(Q(478, 555, s * .13), Q(515, 590, s * .17), .25, .22, .09); k(Q(700, 400, s * .13), Q(672, 440, s * .20), .24, .19, .09)      # Schenkel, Schultern
k(Q(722, 395), Q(735, 430), .24, .20, .1)
# Hals und Kopf
zug([Q(690, 365), Q(668, 310), Q(648, 262), Q(636, 222)], [.31, .245, .20, .165], .08, .85)
k(Q(630, 196), Q(652, 206), .155, .15, .05, .82); zug([Q(640, 192), Q(668, 188), Q(692, 186)], [.135, .098, .072], .04, .78); k(Q(648, 222), Q(681, 220), .092, .050, .035, .7)      # Schädel, Nase, Unterkiefer
k(Q(697, 204), Q(674, 206), .034, .022, .015, 2.2, True)      # offenes Maul
for s in (1, -1): k(Q(694, 180, s * .045), Q(697, 179, s * .055), .017, .015, .012, 1, True); k(Q(655, 185, s * .098), Q(656, 185, s * .10), .024, .024, .014); k(Q(622, 180, s * .075), Q(601 if s > 0 else 612, 184 if s > 0 else 160, s * .12), .045, .012, .03)
# Beine: hinten rechts weiter zurück, hinten links vorgesetzt auf dem kleinen Hügel
def bein(P, R): zug(P, R, .045)
bein([Q(505, 590, .20), Q(478, 640, .23), Q(432, 692, .24), Q(441, 735, .24), Q(456, 768, .24)], [.20, .125, .072, .050, .062]); k(Q(452, 766, .24), Q(474, 776, .24), .078, .092, .012)
bein([Q(550, 590, -.18), Q(578, 630, -.22), Q(566, 688, -.23), Q(618, 708, -.23), Q(637, 722, -.23)], [.20, .13, .076, .052, .060]); k(Q(638, 722, -.23), Q(645, 740, -.23), .072, .092, .012)
k(Q(644, 772, -.23), Q(644, 756, -.23), .26, .10, .05)
bein([Q(678, 440, .25), Q(690, 412, .28), Q(730, 348, .28), Q(757, 392, .27), Q(761, 412, .27)], [.17, .125, .088, .058, .062]); k(Q(761, 412, .27), Q(764, 436, .27), .062, .096, .012)
bein([Q(715, 450, -.24), Q(745, 470, -.27), Q(848, 458, -.27), Q(884, 515, -.26), Q(888, 530, -.26)], [.19, .13, .086, .056, .062]); k(Q(888, 530, -.26), Q(899, 556, -.26), .062, .096, .012)
# Schweif: Strähnen, die nach oben ansetzen und tief fallen
rn = np.random.default_rng(3)
for i in range(13):
    y = (i % 5 - 2) * .05; dx = rn.uniform(-10, 14); l = rn.uniform(-45, 12)
    zug([Q(446, 536, y * .5), Q(408, 530, y), Q(388 + dx * .5, 566, y * 1.2), Q(385 + dx, 630, y * 1.3), Q(394 + dx * 1.4, 690 + l * .6, y * 1.4), Q(378 + dx * 1.5, 722 + l, y * 1.5)], [.055, .058, .054, .046, .036, .008], .012)
# Mähne: Locken an der rechten Halsseite, Schopf zwischen den Ohren
for i in range(17):
    t = i / 16; px, pz = 618 + 34 * t ** 1.5 - 20 * math.sin(t * 3), 188 + 150 * t; s = 1 if i % 3 else -1
    zug([Q(px + 12, pz, .02 * s), Q(px - 9, pz + 14, .05 * s), Q(px - 16 - 8 * (i % 2), pz + 40, .10 * s), Q(px - 7, pz + 62, .13 * s), Q(px - 18, pz + 80, .12 * s)], [.07, .066, .052, .036, .010], .02)
zug([Q(628, 180), Q(622, 164), Q(615, 154)], [.05, .035, .010], .02); zug([Q(632, 178, .03), Q(640, 168, .04), Q(633, 158, .02)], [.04, .03, .008], .02)
# Länge: das Foto zeigt das Pferd schräg, darum hier 1,18-fach gestreckt; quer gespiegelt, denn das Foto zeigt die rechte Seite
d = np.maximum(D, -G[..., 2] - .02); v, f, _, _ = measure.marching_cubes(np.pad(d, 1, constant_values=1.), 0., spacing=(H,) * 3); v = (v + LO - H).astype(np.float32); f = f.astype(np.int32); print('roh', len(f))
def leicht(v, f, ziel):
    for ag in range(2, 9):
        if len(f) > ziel * 1.12: v, f = fs.simplify(v, f, target_count=ziel, agg=ag)
    u, j = np.unique(f, return_inverse=True); return v[u].astype(np.float32), j.reshape(-1, 3).astype(np.int32)
v = v * np.array((1.18, -1, 1), np.float32); f = f[:, ::-1].copy(); V, F = leicht(v, f, 26000); v0, f0 = leicht(v, f, 6000); np.savez_compressed(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sachsenross.npz'), v=V, f=F, v0=v0, f0=f0); print(len(F), len(f0), V.min(0).round(2), V.max(0).round(2))
