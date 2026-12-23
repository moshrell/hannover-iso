"""Bildhauerarbeiten des Neuen Rathauses als Netze (weiche Vereinigung runder Kegel im Abstandsfeld, dann vereinfacht) → blender/modelle/neuesRathaus.npz
Aufruf: python3 blender/modelle/neuesRathaus_plastik.py   (braucht skimage und fast_simplification: pip install fast-simplification)
Maße in Metern, x = nach rechts (von vorn gesehen), y = aus der Wand heraus, z = oben. Eigene Formen nach Fotos auf Wikimedia Commons."""
import numpy as np, os, math; from skimage import measure; import fast_simplification as fs
HIER = os.path.dirname(os.path.abspath(__file__)); AUS = {}
class Ton:                 # Abstandsfeld, in das Kegel weich eingeschmolzen werden
    def __init__(s, lo, hi, h):
        s.h = h; s.lo = np.array(lo, float); N = ((np.array(hi, float) - s.lo) / h).astype(int) + 1; s.G = np.stack(np.meshgrid(*[s.lo[i] + np.arange(N[i]) * h for i in range(3)], indexing='ij'), -1).astype(np.float32); s.d = np.full(s.G.shape[:3], 9., np.float32)
    def _in(s, d, a, b, r, k, sy):   # nur im Umkreis rechnen
        a, b = np.array(a, np.float32), np.array(b, np.float32); m = r * max(1, sy) + k + .04; i0 = np.maximum(0, ((np.minimum(a, b) - m - s.lo) / s.h).astype(int)); i1 = np.minimum(s.d.shape, ((np.maximum(a, b) + m - s.lo) / s.h).astype(int) + 2); return a, b, tuple(slice(p, max(p, q)) for p, q in zip(i0, i1))
    def k(s, a, b, ra, rb=None, k=.05, sy=1., weg=False):       # runder Kegel von a nach b; sy = Streckung in die Tiefe; weg = eingraben
        rb = ra if rb is None else rb; a, b, J = s._in(s.d, a, b, max(ra, rb), k, sy); q = s.G[J].copy()
        if q.size == 0: return s
        q[..., 1] = (q[..., 1] - a[1]) / sy; A = np.array([a[0], 0, a[2]], np.float32); D = np.array([b[0] - a[0], (b[1] - a[1]) / sy, b[2] - a[2]], np.float32); t = np.clip(((q - A) @ D) / max(float(D @ D), 1e-9), 0, 1); e = np.linalg.norm(q - A - t[..., None] * D, axis=-1) - (ra + (rb - ra) * t); d = s.d[J]
        if weg: t = np.clip(.5 - .5 * (d + e) / k, 0, 1); s.d[J] = d * (1 - t) + -e * t + k * t * (1 - t)
        else: t = np.clip(.5 + .5 * (e - d) / k, 0, 1); s.d[J] = e * (1 - t) + d * t - k * t * (1 - t)
        return s
    def z(s, P, r0, r1=None, k=.03, sy=1.):       # Strang durch Punkte
        n = len(P) - 1; r1 = r0 if r1 is None else r1
        for i in range(n): s.k(P[i], P[i + 1], r0 + (r1 - r0) * i / n, r0 + (r1 - r0) * (i + 1) / n, k, sy)
        return s
    def block(s, lo, hi, r=.02):
        c, e = (np.array(lo) + hi) / 2, (np.array(hi) - lo) / 2 - r; q = np.abs(s.G - c) - e; s.d = np.minimum(s.d, np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r); return s
    def netz(s, name, ziel, hinten=None, unten=None):       # hinten/unten: dort abschneiden, Schnittfläche weglassen (steckt in der Wand)
        d = s.d.copy()
        if unten is not None: d = np.maximum(d, unten - s.G[..., 2])
        d = np.pad(d, 1, constant_values=1.) if hinten is None else np.pad(d, 1, constant_values=1.); v, f, _, _ = measure.marching_cubes(d, 0., spacing=(s.h,) * 3); v = (v + s.lo - s.h).astype(np.float32)
        if hinten is not None: f = f[(v[f][:, :, 1] > hinten).all(1)]
        f = f.astype(np.int32)
        for ag in range(2, 9):       # schrittweise schärfer vereinfachen, bis das Ziel erreicht ist
            if len(f) > ziel * 1.12: v, f = fs.simplify(v, f, target_count=ziel, agg=ag)
        u, inv = np.unique(f, return_inverse=True); AUS['v_' + name] = v[u].astype(np.float32); AUS['f_' + name] = inv.reshape(-1, 3).astype(np.int32); print(name, len(u), 'Punkte', len(f), 'Dreiecke', v.min(0).round(2), v.max(0).round(2))
def spirale(cx, cz, r, um, a0, sinn=1, y=.05, n=16, ende=.18): return [(cx + r * (1 - (1 - ende) * t) * math.cos(a0 + sinn * um * t * 2 * math.pi), y + .05 * t, cz + r * (1 - (1 - ende) * t) * math.sin(a0 + sinn * um * t * 2 * math.pi)) for t in np.linspace(0, 1, n)]
def ranke(T, cx, cz, r, sinn, a0=-1.6, y=.04):        # Akanthusranke: Schnecke mit Blättern
    P = spirale(cx, cz, r, 1.25, a0, sinn, y); T.z(P, r * .15, r * .11, .03); T.k(P[-1], P[-1], r * .2)
    for i in range(1, 9, 1):
        p = np.array(P[i]); a = a0 + sinn * 1.25 * i / 15 * 2 * math.pi; q = p + [r * .42 * math.cos(a + sinn * .75), .02, r * .42 * math.sin(a + sinn * .75)]; T.k(p, q, r * .13, r * .05, .025)
def blatt(T, x, z, a, l, y=.03, n=5):       # gefächertes Blatt: Rippe mit Lappen
    c, q = math.cos(a), math.sin(a); T.k((x, y, z), (x + c * l, y + .06, z + q * l), l * .13, l * .06, .03)
    for i in range(n):
        t = (i + .6) / n
        for v in (-1, 1): b = a + v * (1.15 - .5 * t); m = l * (.55 - .30 * t); T.k((x + c * l * t * .8, y + .02, z + q * l * t * .8), (x + c * l * t * .8 + math.cos(b) * m, y + .05, z + q * l * t * .8 + math.sin(b) * m), l * .11, l * .05, .025)
def kopf(T, x, y, z, r, blick=0., hut=None, bart=False):       # Kopf; blick −1…1 = zur Seite gedreht
    T.k((x - blick * r * .2, y - r * .3, z - r * 1.5), (x, y - r * .1, z), r * .55, r * .6, .03); T.k((x, y, z), (x + blick * r * .1, y + r * .1, z + r * .35), r * .86, r * .92, .02); T.k((x + blick * r * .55, y + r * .75, z - r * .15), (x + blick * r * .55, y + r * .62, z - r * .55), r * .32, r * .3, .02); T.k((x + blick * r * .55, y + r * .95, z + r * .28), (x + blick * r * .65, y + r * 1.12, z - r * .02), r * .09, r * .13, .01); T.k((x + blick * r * .55 - r * .16, y + r * .98, z - r * .30), (x + blick * r * .55 + r * .16, y + r * .98, z - r * .30), r * .07, None, .01); T.k((x + blick * r * .5 - r * .4, y + r * .88, z + r * .38), (x + blick * r * .5 + r * .4, y + r * .88, z + r * .38), r * .1, None, .02)
    for s_ in (-1, 1): T.k((x + s_ * r * .36 + blick * r * .5, y + r * .92, z + r * .22), (x + s_ * r * .36 + blick * r * .5, y + r * .92, z + r * .18), r * .12, None, .015, 1, True)
    if bart: T.k((x + blick * r * .5, y + r * .55, z - r * .6), (x + blick * r * .6, y + r * .6, z - r * 1.35), r * .5, r * .2, .02)
    if hut == 'krempe': T.k((x - r * 1.05, y + r * .2, z + r * .62), (x + r * 1.05, y + r * .2, z + r * .62), r * .3, None, .02); T.k((x, y, z + r * .8), (x, y, z + r * 1.25), r * .7, r * .5, .02)
    elif hut == 'helm': T.k((x, y, z + r * .55), (x, y, z + r * 1.05), r * .98, r * .6, .01); T.k((x, y - r * .4, z + r * 1.1), (x, y + r * .7, z + r * 1.35), r * .22, None, .02)
    elif hut == 'haube': T.k((x - blick * r * .3, y - r * .2, z + r * .2), (x - blick * r * .5, y - r * .2, z - r * .8), r * 1.08, r * .7, .02)
    else:
        for a in np.linspace(-.3, 3.44, 8): T.k((x + r * .85 * math.cos(a), y + r * .3, z + r * (.35 + .75 * math.sin(a))), (x + r * .85 * math.cos(a), y - r * .3, z + r * (.25 + .75 * math.sin(a))), r * .36, None, .02)
def halbfigur(T, x, z, h, blick, arm, hut=None, bart=False, werk=None, y=.02):      # Halbfigur eines Handwerkers im Fries, h = sichtbare Höhe
    r = h * .115; T.k((x, y, z), (x + blick * h * .04, y + .03, z + h * .52), h * .25, h * .18, .06, .8); T.k((x - h * .19, y + .03, z + h * .58), (x + h * .19 + blick * h * .02, y + .03, z + h * .58), h * .105, None, .05, .9); kopf(T, x + blick * h * .08, y + h * .06, z + h * .80, r, blick, hut, bart)
    for s_, (dx, dz, ex, ez) in zip((-1, 1), arm):
        S = (x + s_ * h * .23, y + .05, z + h * .56); E = (x + s_ * h * .23 + dx * h, y + .11, z + h * .56 + dz * h); H = (E[0] + ex * h, y + .16, E[2] + ez * h); T.k(S, E, h * .085, h * .07, .03); T.k(E, H, h * .07, h * .05, .03); T.k(H, H, h * .065, None, .02)
        if werk and s_ == (1 if blick >= 0 else -1): T.k((H[0] - werk[0] * h, y + .15, H[2] - werk[1] * h), (H[0] + werk[0] * h, y + .15, H[2] + werk[1] * h), h * .03, h * werk[2] * .6, .02)
    for q in (-.1, 0, .1): T.k((x + q * h, y + h * .15, z + h * .05), (x + q * h * .6, y + h * .14, z + h * .42), h * .045, h * .03, .02)
if __name__ == '__main__':
    # ---- Friese: breite Felder (3,7 × 1,15) und schmale (1,5 × 1,1), Mitte unten = Ursprung ----
    F = [[(-.72, -.6, ((.06, -.28, .26, .10), (.10, -.26, .22, .16)), 'krempe', False, (.10, .34, .09)), (.0, .3, ((-.05, -.28, .20, .02), (.05, -.27, .16, .26)), None, True, (.26, .10, .05)), (.74, -.7, ((-.05, -.25, -.22, .12), (.02, -.30, -.26, .06)), 'haube', False, None)],
         [(-.62, .8, ((-.02, -.30, .26, .04), (.14, -.18, .20, .20)), None, True, (.05, .40, .04)), (.62, -.8, ((-.12, -.20, -.20, .20), (.04, -.28, -.28, .06)), 'krempe', False, (.05, .40, .07))],
         [(-.95, .5, ((-.03, -.28, .24, .08), (.08, -.28, .20, .10)), 'haube', False, None), (-.18, .1, ((-.14, .02, .02, .26), (.12, -.22, .16, .20)), None, False, (.02, .30, .10)), (.78, -.6, ((.02, -.30, -.24, .10), (.0, -.28, -.26, .16)), 'helm', True, (.02, .42, .03))]]
    for i, L in enumerate(F):
        T = Ton((-1.86, -.06, -.02), (1.86, .42, 1.17), .024)
        for x, b, arm, hut, bart, wk in L: halbfigur(T, x, .05, 1.0, b, arm, hut, bart, wk)
        for s_ in (-1, 1): ranke(T, s_ * 1.42, .60, .36, -s_, -1.57 + (.4 if i % 2 else 0)); T.z([(s_ * 1.72, .04, .06), (s_ * 1.2, .05, .10), (s_ * .95, .04, .3)], .07, .03)
        T.z([(-1.8, .0, .03), (1.8, .0, .03)], .05, None, .04); [blatt(T, u, z, a, .30) for u, z, a in {0: ((-.36, .35, 1.7), (.40, .10, 1.5), (-1.05, .72, 1.9), (1.08, .75, 1.2)), 1: ((-1.05, .3, 1.4), (0, .08, 1.57), (0, .55, 1.57), (-.28, .75, 2.2), (.28, .75, .9), (1.06, .3, 1.8)), 2: ((-.56, .12, 1.6), (.30, .10, 1.5), (.28, .62, 1.1), (1.16, .72, 1.5), (-1.32, .95, .4))}[i]]; T.netz(f'fries{i}', 1900, .004)
    N_ = [(.1, .6, ((-.04, -.28, .22, .1), (.12, -.2, .14, .24)), 'krempe', False, (.03, .40, .08)), (-.08, -.7, ((-.12, -.18, -.12, .24), (.02, -.3, -.28, .04)), None, True, (.03, .36, .05))]
    for i, (x, b, arm, hut, bart, wk) in enumerate(N_):
        T = Ton((-.80, -.06, -.02), (.80, .42, 1.17), .022); halbfigur(T, x, .05, 1.0, b, arm, hut, bart, wk); ranke(T, -.52 * (1 if b > 0 else -1), .62, .27, 1 if b > 0 else -1); ranke(T, .56 * (1 if b > 0 else -1), .30, .2, -1 if b > 0 else 1); T.z([(-.75, .0, .03), (.75, .0, .03)], .05, None, .04); blatt(T, .52 * (1 if b > 0 else -1), .52, 1.5, .34); T.netz(f'feld{i}', 950, .004)
    # ---- Kartusche mit Rollwerk und Fratze (1,3 breit, 1,5 hoch) ----
    T = Ton((-.80, -.06, -.05), (.80, .40, 1.62), .024); T.k((0, .02, .50), (0, .02, .86), .30, .33, .04, .55)
    for s_ in (-1, 1): T.z(spirale(s_ * .47, 1.02, .20, 1.1, math.pi * (1 if s_ > 0 else 0), s_, .05), .06, .05); T.z(spirale(s_ * .44, .34, .19, 1.1, math.pi * (1 if s_ > 0 else 0), -s_, .05), .06, .05); T.z([(s_ * .60, .05, .95), (s_ * .50, .07, .68), (s_ * .58, .05, .40)], .06, .06); T.z([(s_ * .1, .05, .1), (s_ * .3, .06, .16)], .06, .05)
    kopf(T, 0, .10, 1.30, .15, 0, None, False); T.z([(0, .05, .02), (0, .08, .16)], .06, .09); [blatt(T, s_ * .30, 1.22, 1.57 - s_ * .9, .26) for s_ in (-1, 1)]; T.k((0, .10, .56), (0, .10, .84), .16, .18, .03, .8); T.netz('kartusche', 1000, .004)
    # ---- Schlussstein mit Kopf ----
    T = Ton((-.36, -.05, -.10), (.36, .50, .78), .02); T.k((0, .06, .0), (0, .10, .22), .14, .19, .03); kopf(T, 0, .14, .40, .185, 0, None, True); T.netz('maske', 900, .004)
    # ---- Giebelrelief der Dachhäuser: hockende Figur vor Ranken (1,9 breit, 1,75 hoch) ----
    T = Ton((-1.0, -.06, -.02), (1.0, .55, 1.80), .026); T.k((0, .08, .42), (.03, .12, .92), .20, .22, .05, .8); T.k((-.2, .12, 1.0), (.24, .12, 1.0), .11, None, .05); kopf(T, .0, .16, 1.30, .155, -.5)
    T.k((-.05, .15, .42), (-.36, .30, .60), .14, .11, .04).k((-.36, .30, .60), (-.26, .24, .16), .10, .07, .03).k((.06, .15, .40), (.40, .28, .42), .14, .11, .04).k((.40, .28, .42), (.10, .30, .20), .10, .07, .03)
    T.k((-.24, .14, 1.0), (-.36, .24, .78), .085, .07, .03).k((-.36, .24, .78), (-.12, .34, 1.10), .07, .05, .03).k((.28, .14, 1.0), (.42, .22, .78), .085, .07, .03).k((.42, .22, .78), (.10, .36, 1.02), .07, .05, .03).k((-.36, .36, 1.12), (.32, .36, .98), .035, .035, .02)
    for s_ in (-1, 1): ranke(T, s_ * .62, .36, .27, s_, 1.2); T.z([(s_ * .36, .02, 1.2), (s_ * .62, .03, .98), (s_ * .70, .03, .72)], .06, .05)
    [blatt(T, s_ * .52, .82, 1.57 - s_ * .5, .30) for s_ in (-1, 1)]; T.netz('gaube', 1300, .004)
    # ---- Wappenfeld über dem Baldachin: Stadttor mit Löwe, Helm, zwei Hellebardiere (3,1 breit, 2,9 hoch) ----
    T = Ton((-1.62, -.06, -.02), (1.62, .60, 3.10), .034); T.block((-.55, -.05, .10), (.55, .16, .85), .04)
    for x in (-.38, .38): T.block((x - .17, -.05, .10), (x + .17, .24, 1.22), .03); [T.block((x + q - .05, -.05, 1.20), (x + q + .05, .24, 1.36), .02) for q in (-.12, 0, .12)]
    T.k((0, .24, .10), (0, .24, .40), .14, .12, .02, 1, True); T.k((0, .10, 1.05), (.0, .16, 1.22), .13, .12, .03).k((-.02, .2, 1.36), (.02, .24, 1.4), .11, .10, .03); T.z([(-.55, .06, 1.42), (-.42, .10, 1.62), (0, .14, 1.72), (.42, .10, 1.62), (.55, .06, 1.42)], .08, .08)
    T.k((0, .12, 1.80), (0, .16, 2.04), .19, .20, .04); T.k((0, .30, 1.96), (0, .36, 1.88), .10, .06, .03)
    for s_ in (-1, 1): T.z([(s_ * .10, .10, 2.16), (s_ * .34, .12, 2.28), (s_ * .44, .10, 2.52)], .09, .035); T.z(spirale(s_ * .46, 1.98, .19, 1.0, math.pi * .5, s_, .05), .06, .05)
    T.k((0, .10, 2.2), (0, .12, 2.55), .09, .05, .03)
    for s_ in (-1, 1):
        x = s_ * 1.02
        for q in (-.11, .13): T.k((x + q, .10, .08), (x + q * .8, .14, .52), .085, .10, .03).k((x + q * .8, .14, .52), (x + q * .5, .12, 1.0), .10, .14, .04).k((x + q, .10, .06), (x + q + .02, .24, .05), .07, .05, .03)
        T.k((x, .12, .95), (x, .14, 1.45), .20, .20, .05).k((x - .2, .13, 1.55), (x + .2, .13, 1.55), .11, None, .05); kopf(T, x, .16, 1.88, .15, -s_ * .4, 'helm', s_ > 0); T.k((x + s_ * .25, .14, 1.55), (x + s_ * .40, .20, 1.22), .085, .07, .03).k((x + s_ * .40, .20, 1.22), (x + s_ * .34, .26, 1.45), .07, .05, .03).k((x - s_ * .25, .14, 1.55), (x - s_ * .30, .24, 1.20), .085, .07, .03).k((x - s_ * .30, .24, 1.2), (x - s_ * .12, .28, 1.05), .07, .05, .03); T.k((x + s_ * .36, .26, .05), (x + s_ * .36, .26, 2.42), .035, .03, .01).k((x + s_ * .30, .26, 2.10), (x + s_ * .44, .26, 2.20), .09, .06, .02)
    [blatt(T, s_ * .52, 1.62, 1.57 - s_ * .35, .42) for s_ in (-1, 1)]; [blatt(T, s_ * .60, .95, 1.57 - s_ * .1, .36) for s_ in (-1, 1)]; [T.k((s_ * 1.02 + q, .16, .92), (s_ * 1.02 + q * 1.15, .16, .62), .15, .13, .04) for s_ in (-1, 1) for q in (-.12, .12)]; T.netz('wappen', 3600, .004)
    # ---- Laubgehänge mit Schild über dem mittleren Bogen (4,2 breit, 1,45 hoch) ----
    T = Ton((-2.2, -.06, -.75), (2.2, .50, .85), .034); rg = np.random.default_rng(5); T.k((-.55, .04, .30), (.55, .04, .30), .36, .36, .04, .5)
    for s_ in (-1, 1):
        T.z(spirale(s_ * 1.02, .42, .22, 1.1, math.pi * (1 if s_ > 0 else 0), s_, .08), .07, .06); T.z([(-.95 * s_, .08, .70), (0, .12, .74), (.95 * s_, .08, .70)], .07, .07); T.z([(s_ * .9, .06, .0), (s_ * .5, .10, -.10), (0, .10, -.08)], .06, .07)
        for t in np.linspace(0, 1, 11): blatt(T, s_ * (1.05 + .72 * t + rg.uniform(-.12, .12)), .34 - 1.0 * t * t, rg.uniform(.2, 2.9) if s_ > 0 else rg.uniform(.2, 2.9), .34, .05)
        for t in np.linspace(0, 1, 26):
            a = .1 + t * 1.1; x = s_ * (1.15 + .75 * t + rg.uniform(-.2, .2)); z = .50 - 1.1 * t * t + rg.uniform(-.16, .16); y = .06 + rg.uniform(0, .13); w = rg.uniform(0, 6.28); r = rg.uniform(.06, .10); T.k((x, y, z), (x + math.cos(w) * .13, y + .03, z + math.sin(w) * .13), r, r * .5, .02)
    T.netz('laub', 2300, .004)
    # ---- Löwe und Ross in den Zwickeln des Nordgiebels (rund 3,8 × 2,7), nach rechts gewandt ----
    T = Ton((-2.1, -.08, -.05), (2.1, .80, 2.85), .042); T.k((-.95, .10, 1.05), (.35, .20, 1.45), .40, .44, .12, .8); T.k((.45, .20, 1.45), (.85, .26, 1.95), .52, .46, .1, .8); T.k((.98, .36, 2.12), (1.22, .42, 2.08), .27, .22, .06, .9).k((1.32, .44, 2.00), (1.50, .46, 1.94), .13, .10, .04)
    for a in np.linspace(.9, 5.1, 15): T.k((.80 + .30 * math.cos(a), .36, 2.02 + .32 * math.sin(a)), (.74 + .62 * math.cos(a), .22, 1.92 + .62 * math.sin(a)), .13, .06, .04)
    T.k((-1.0, .12, 1.0), (-.72, .26, .55), .36, .20, .08).k((-.72, .26, .55), (-1.05, .26, .22), .17, .11, .05).k((-1.05, .26, .20), (-.72, .30, .10), .11, .10, .04); T.k((-1.15, .06, .95), (-1.35, .10, .55), .26, .16, .08).k((-1.35, .10, .55), (-1.62, .12, .16), .14, .10, .05).k((-1.62, .12, .12), (-1.32, .14, .08), .10, .09, .04)
    T.k((.62, .28, 1.2), (.80, .36, .62), .24, .15, .06).k((.80, .36, .62), (.72, .36, .14), .14, .11, .04).k((.72, .36, .12), (.98, .40, .08), .11, .10, .04); T.k((.80, .20, 1.35), (1.35, .28, 1.12), .20, .13, .06).k((1.35, .28, 1.12), (1.62, .30, 1.38), .12, .10, .04).k((1.62, .30, 1.38), (1.78, .32, 1.36), .11, .08, .04)
    T.z([(-1.3, .10, 1.15), (-1.75, .12, 1.35), (-1.80, .12, 1.95), (-1.35, .12, 2.05), (-1.25, .12, 1.75), (-1.50, .12, 1.70)], .085, .05, .03); T.k((-1.50, .12, 1.70), (-1.56, .12, 1.78), .10, .08); T.netz('loewenfeld', 1700, .004)
    T = Ton((-2.1, -.08, -.05), (2.1, .80, 2.95), .042); T.k((-.85, .12, .95), (.30, .20, 1.45), .42, .40, .12, .8); T.k((.35, .20, 1.45), (.95, .30, 2.10), .36, .23, .10, .8); T.k((1.0, .34, 2.25), (1.50, .40, 1.92), .20, .12, .05); T.k((1.55, .40, 1.88), (1.60, .40, 1.84), .12, .10, .03); [T.k((.92, .3 + q, 2.42), (.95, .3 + q, 2.60), .06, .025, .02) for q in (-.06, .10)]
    for t in np.linspace(0, 1, 11): x, z = .98 - .75 * t, 2.46 - .75 * t; T.k((x, .26, z), (x - .34, .22 + .05 * math.sin(9 * t), z + .10 - .1 * t), .10, .045, .04)
    T.k((-.95, .14, .95), (-.55, .28, .55), .34, .19, .08).k((-.55, .28, .55), (-.95, .28, .28), .14, .085, .04).k((-.95, .28, .28), (-.80, .30, .06), .08, .10, .03); T.k((-1.10, .06, .92), (-1.10, .12, .48), .28, .15, .08).k((-1.10, .12, .48), (-1.52, .14, .26), .12, .08, .04).k((-1.52, .14, .26), (-1.42, .16, .05), .08, .10, .03)
    T.k((.50, .28, 1.35), (1.10, .36, 1.35), .21, .13, .06).k((1.10, .36, 1.35), (1.02, .38, .92), .11, .08, .04).k((1.02, .38, .92), (1.14, .40, .80), .08, .10, .03); T.k((.55, .20, 1.55), (1.32, .26, 1.60), .19, .12, .06).k((1.32, .26, 1.60), (1.50, .28, 1.20), .10, .075, .04).k((1.5, .28, 1.2), (1.62, .30, 1.10), .075, .095, .03)
    T.z([(-1.2, .10, 1.15), (-1.55, .12, 1.45), (-1.85, .12, 1.30), (-1.95, .12, .85)], .16, .07, .05); T.z([(-1.25, .14, 1.10), (-1.70, .16, 1.20), (-1.78, .16, .7)], .12, .05, .05); T.netz('ross', 1700, .004)
    # ---- Portallöwe: liegt um den Sockel, Kopf nach vorn, Maul offen. Ursprung = Sockelecke unten; +y = nach vorn (Platz), +x = nach außen; Leib steckt im Sockel ----
    T = Ton((-1.35, -2.75, -.02), (.95, 1.30, 2.62), .042); m = -.35
    T.k((m, -.15, 1.05), (m, .30, 1.45), .50, .48, .12); T.k((m, .20, 1.0), (m, .36, 1.35), .42, .42, .1)
    for s_ in (-1, 1): T.k((m + s_ * .30, .28, 1.05), (m + s_ * .36, .62, .50), .27, .17, .07).k((m + s_ * .36, .62, .50), (m + s_ * .36, .80, .16), .165, .13, .05).k((m + s_ * .36, .82, .12), (m + s_ * .37, 1.06, .10), .15, .13, .04); [T.k((m + s_ * .36 + q, 1.10, .09), (m + s_ * .36 + q, 1.20, .07), .065, .05, .02) for q in (-.09, 0, .09)]
    K = np.array([m, .62, 1.86])          # Kopf: Schädel, Schnauze, offenes Maul, Ohren
    T.k(K, K + [0, .10, .06], .34, .33, .06).k(K + [0, .28, .02], K + [0, .52, -.02], .20, .165, .05).k(K + [0, .22, -.34], K + [0, .42, -.36], .15, .11, .03).k(K + [0, .60, .05], K + [0, .62, .03], .075, .07, .02)
    for s_ in (-1, 1): T.k(K + [s_ * .10, .50, -.06], K + [s_ * .17, .34, -.12], .10, .09, .03).k(K + [s_ * .16, .36, .13], K + [s_ * .05, .42, .16], .06, .05, .03).k(K + [s_ * .15, .40, .07], K + [s_ * .15, .41, .07], .045, None, .02, 1, True).k(K + [s_ * .32, -.02, .28], K + [s_ * .36, .02, .36], .10, .07, .03)
    T.k(K + [0, .50, -.20], K + [0, .28, -.20], .085, .09, .02, 1, True); [T.k(K + [s_ * .08, .50, -.12], K + [s_ * .08, .50, -.20], .028, .015, .01) for s_ in (-1, 1)]; rg = np.random.default_rng(2)
    for ring, (rr, l, tief) in enumerate(((.36, .34, .06), (.42, .52, -.10), (.44, .66, -.28))):       # Mähne in drei Kränzen
        for a in np.linspace(-2.75, 2.75, 19 - ring) + (.08 if ring % 2 else 0): c, s_ = math.sin(a), math.cos(a); p = K + [rr * c, tief, rr * s_ * .95 - .02]; q = p + [c * l * .45, -.10 - .05 * ring, (s_ * .45 - .55) * l]; T.k(p, (p + q) / 2 + [c * .05, .05, 0], .12, .10, .03).k((p + q) / 2 + [c * .05, .05, 0], q, .10, .035, .03)
    for x in (-.24, -.08, .08, .24): T.k((m + x, .72, 1.42), (m + x * .7, .66, .92), .11, .035, .03)
    T.k((.28, -1.95, .55), (.30, -1.55, .72), .42, .34, .10, 1).k((.36, -1.62, .70), (.48, -1.30, .28), .27, .16, .07).k((.48, -1.34, .16), (.50, -.82, .13), .15, .13, .05); [T.k((.50 + q, -.78, .11), (.50 + q, -.66, .08), .06, .05, .02) for q in (-.08, 0, .08)]     # Hinterlauf an der Außenseite
    T.z([(.0, -2.40, .5), (.38, -2.45, .22), (.62, -2.1, .12), (.66, -1.5, .13), (.62, -1.05, .30), (.68, -.70, .16), (.66, -.35, .10)], .085, .06, .03); T.k((.66, -.40, .10), (.60, -.05, .09), .11, .05, .03); T.netz('portalloewe', 4600, None, .0)
    # ---- hockende Greifen für die Turmecken (1,7 hoch) und bekrönte Büste (Giebelspitze) ----
    T = Ton((-.75, -.85, -.02), (.75, .75, 1.80), .036); T.k((0, -.25, .35), (0, .15, .95), .30, .25, .08); T.k((0, .22, 1.1), (0, .30, 1.38), .21, .19, .05).k((0, .42, 1.40), (0, .62, 1.30), .12, .05, .03)
    for s_ in (-1, 1): T.k((s_ * .16, .22, .85), (s_ * .20, .36, .12), .12, .08, .04).k((s_ * .20, .38, .08), (s_ * .20, .56, .07), .09, .07, .03).k((s_ * .28, -.25, .30), (s_ * .32, .10, .14), .22, .12, .05); T.k((s_ * .20, .0, .95), (s_ * .42, -.25, 1.45), .17, .12, .05); [T.k((s_ * (.26 + .06 * j), -.08 - .06 * j, 1.0 + .10 * j), (s_ * (.40 + .05 * j), -.55, 1.05 + .16 * j), .10, .05, .04) for j in range(4)]; T.k((s_ * .1, .22, 1.52), (s_ * .13, .18, 1.66), .05, .03, .02)
    T.netz('greif', 800, None, .0)
    T = Ton((-.95, -.45, -.02), (.95, .60, 2.25), .036); T.k((0, 0, .1), (0, .05, .75), .42, .36, .08, .8); T.k((-.36, .04, .85), (.36, .04, .85), .17, None, .08); kopf(T, 0, .10, 1.38, .29, 0, None, True); T.z([(.30 * math.cos(a), .10 + .30 * math.sin(a), 1.72) for a in np.linspace(0, 6.28, 13)], .07, .07); [T.k((.30 * math.cos(a), .10 + .30 * math.sin(a), 1.75), (.35 * math.cos(a), .10 + .35 * math.sin(a), 2.02), .07, .05, .02) for a in np.linspace(0, 6.28, 9)[:-1]]
    T.k((0, .30, 1.15), (0, .36, .75), .20, .10, .04)
    for s_ in (-1, 1): T.k((s_ * .42, .0, .15), (s_ * .50, .02, .85), .30, .20, .10, .8); T.z([(s_ * .50, .0, .9), (s_ * .74, -.02, 1.22), (s_ * .80, -.02, 1.55)], .16, .07, .05); [T.k((s_ * q, .28, .10), (s_ * q * .8, .22, .80), .06, .04, .03) for q in (.12, .30, .48)]
    T.netz('koenig', 1900, None, .0)
    # ---- Kapitell (Radius 1 am Schaft, Höhe 1,6): zwei Blattkränze, Eckvoluten ----
    T = Ton((-1.75, -1.75, -.05), (1.75, 1.75, 1.72), .07); T.k((0, 0, 0), (0, 0, 1.3), .92, 1.1, .05)
    for a in np.arange(8) * math.pi / 4: T.k((1.0 * math.cos(a), 1.0 * math.sin(a), .1), (1.12 * math.cos(a), 1.12 * math.sin(a), .62), .24, .20, .05).k((1.12 * math.cos(a), 1.12 * math.sin(a), .62), (1.35 * math.cos(a), 1.35 * math.sin(a), .66), .18, .12, .04)
    for a in np.arange(4) * math.pi / 2 + math.pi / 4: T.k((1.05 * math.cos(a), 1.05 * math.sin(a), .8), (1.45 * math.cos(a), 1.45 * math.sin(a), 1.28), .22, .22, .06)
    T.block((-1.28, -1.28, 1.38), (1.28, 1.28, 1.62), .06); T.netz('kapitell', 560, None, .0)
    np.savez_compressed(os.path.join(HIER, 'neuesRathaus.npz'), **AUS); print('gesamt', sum(len(v) for k, v in AUS.items() if k[0] == 'v'), os.path.getsize(os.path.join(HIER, 'neuesRathaus.npz')) // 1024, 'KB')
