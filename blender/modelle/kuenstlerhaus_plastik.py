"""Bauplastik am Künstlerhaus als Netze (eigener Entwurf nach Lage und Haltung auf den Fotos, keine Kopie): liegender Löwe (Länge 1, x nach vorn) und sitzende Muse als Hochrelief (x aus der Wand, y zur Seite, z oben, Höhe 1) → kuenstlerhaus.npz.   python3 blender/modelle/kuenstlerhaus_plastik.py"""
import numpy as np, os
from skimage import measure; import fast_simplification
def feld(lo, hi, h): lo, hi = np.array(lo, float), np.array(hi, float); N = ((hi - lo) / h).astype(int) + 1; return lo, np.stack(np.meshgrid(*[lo[i] + np.arange(N[i]) * h for i in range(3)], indexing='ij'), -1).astype(np.float32)
def kegel(G, a, b, ra, rb):
    a, b = np.array(a, float), np.array(b, float); ab = b - a; t = np.clip(((G - a) @ ab) / max(ab @ ab, 1e-9), 0, 1); return np.linalg.norm(G - a - t[..., None] * ab, axis=-1) - (ra + (rb - ra) * t)
def weich(L, k):
    d = L[0]
    for e in L[1:]: t = np.clip(.5 + .5 * (e - d) / k, 0, 1); d = e * (1 - t) + d * t - k * t * (1 - t)
    return d
def netz(d, lo, h, ziel):
    v, f, _, _ = measure.marching_cubes(d, 0., spacing=(h,) * 3); v, f = fast_simplification.simplify((v + lo).astype(np.float32), f.astype(np.int32), target_reduction=max(0., 1 - ziel / len(f))); return v.astype(np.float32), f.astype(np.int32)
# Löwe, liegend, Vorderpranken nach vorn, Kopf erhoben
h = .011; lo, G = feld((-.62, -.26, -.02), (.56, .26, .66), h); K = lambda *a: kegel(G, *a)
d = weich([K((-.36, 0, .17), (-.05, 0, .19), .155, .15), K((-.05, 0, .19), (.14, 0, .25), .15, .165)] + [K((-.38, s * .10, .14), (-.24, s * .16, .11), .125, .10) for s in (1, -1)], .05)
d = weich([d] + [K((-.26, s * .19, .045), (-.06, s * .20, .035), .045, .038) for s in (1, -1)] + [K((.08, s * .11, .20), (.16, s * .13, .07), .085, .055) for s in (1, -1)] + [K((.14, s * .13, .05), (.42, s * .12, .042), .05, .045) for s in (1, -1)] + [K((.42, s * .12, .04), (.47, s * .12, .035), .052, .046) for s in (1, -1)], .03)
m = weich([K((.10, 0, .30), (.17, 0, .44), .17, .15), K((.19, 0, .26), (.22, 0, .40), .11, .11)] + [K((.17 + .04 * np.cos(a), .105 * np.sin(a), .43 + .10 * np.cos(a)), (.08, .16 * np.sin(a), .38 + .15 * np.cos(a)), .042, .05) for a in np.linspace(0, 2 * np.pi, 12)[:-1]], .025)
k = weich([K((.21, 0, .475), (.27, 0, .465), .088, .08), K((.30, 0, .445), (.355, 0, .435), .055, .047), K((.29, 0, .39), (.335, 0, .382), .038, .032)] + [K((.18, s * .072, .55), (.165, s * .088, .572), .026, .017) for s in (1, -1)], .02)
d = weich([d, m], .03); d = weich([d, k], .013); d = weich([d, K((-.50, 0, .08), (-.50, .17, .04), .026, .024), K((-.50, .17, .04), (-.30, .23, .035), .024, .034)], .02); d = np.maximum(d, -G[..., 2])
VL, FL = netz(d, lo, h, 3000)
# Muse, sitzend, Oberkörper zur Mitte gelehnt, Knie zur Seite, Leier im Arm; Rückseite steckt in der Wand
h = .011; lo, G = feld((-.10, -.56, -.02), (.30, .62, 1.08), h); K = lambda *a: kegel(G, *a)
d = weich([K((.06, -.06, .30), (.07, -.02, .52), .125, .095), K((.07, -.02, .52), (.07, .02, .66), .10, .105), K((.06, -.09, .68), (.06, .13, .68), .05, .05)], .05)      # Rumpf
d = weich([d, K((.08, -.04, .27), (.15, .28, .30), .115, .095), K((.06, -.08, .22), (.10, .22, .22), .12, .10), K((.15, .28, .29), (.12, .36, .06), .085, .065), K((.10, .22, .22), (.10, .24, .04), .085, .07)] + [K((.10, .12 + i * .07, .22), (.08, .10 + i * .09, .02), .035, .05) for i in range(-3, 4)], .035)      # Beine und Gewandfalten
d = weich([d, K((.06, .12, .66), (.11, .25, .53), .043, .036), K((.11, .25, .53), (.15, .15, .60), .035, .028), K((.06, -.10, .66), (.09, -.24, .56), .043, .036), K((.09, -.24, .56), (.13, -.27, .72), .034, .026)], .02)      # Arme
d = np.minimum(d, weich([K((.07, .02, .76), (.075, .03, .80), .036, .034), K((.085, .035, .87), (.09, .04, .90), .060, .062), K((.05, .0, .90), (.05, .06, .93), .058, .05)], .018))      # Kopf
d = weich([d] + [K((.12, -.33 + .10 * np.cos(a) - .02, .72 + .15 * np.sin(a)), (.12, -.33 + .10 * np.cos(a + .55) - .02, .72 + .15 * np.sin(a + .55)), .022, .022) for a in np.arange(-3.6, .5, .55)] + [K((.11, -.35 + i * .045, .60), (.11, -.35 + i * .045, .86), .008, .008) for i in (-1, 0, 1)], .012)      # Leier
d = weich([d, K((.03, -.25, .08), (.03, .45, .06), .09, .07)], .04)      # Sitz
ran = [(-.42, .22, .07), (-.46, .38, .055), (-.36, .10, .08), (.44, .22, .06), (.50, .12, .07), (.40, .34, .045), (-.46, .52, .04)]; d = weich([d] + [K((.02, y + .5 * r, z), (.05, y - .5 * r, z + r), r * .55, r * .4) for y, z, r in ran], .02)
VM, FM = netz(d, lo, h, 2200)
np.savez_compressed(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kuenstlerhaus.npz'), vl=VL, fl=FL, vm=VM, fm=FM); print(len(FL), len(FM), VL.max(0), VM.max(0))
