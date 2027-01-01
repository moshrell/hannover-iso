"""Thronender Christus im Bogenfeld des Westportals (Höhe 1, x = nach vorn, z = oben), nach Foto von Stepan (01.01.2027): frontal sitzend, rechte Hand segnend, linke mit Buch, Gewandfalten zwischen den Knien, unten auseinanderlaufender Saum → gmargarethen.npz"""
import numpy as np, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import bpy; from skimage import measure
h = .0085; lo = np.array([-.10, -.34, -.01]); N = (np.array([.30, .34, 1.03]) - lo) / h; N = N.astype(int) + 1
G = lo + np.stack(np.meshgrid(*[np.arange(n) * h for n in N], indexing='ij'), -1).astype(np.float32)
def K(a, b, ra, rb, f=1.):       # Kegel mit runden Enden; f < 1 = in der Tiefe flacher
    a, b = np.array(a, float), np.array(b, float); q = G * [1 / f, 1, 1]; a = a * [1 / f, 1, 1]; b = b * [1 / f, 1, 1]; d = b - a; t = np.clip(((q - a) @ d) / max(d @ d, 1e-9), 0, 1); return np.linalg.norm(q - a - t[..., None] * d, axis=-1) - (ra + (rb - ra) * t)
def W(L, k):
    d = L[0]
    for e in L[1:]: t = np.clip(.5 + .5 * (e - d) / k, 0, 1); d = e * (1 - t) + d * t - k * t * (1 - t)
    return d
koerp = W([K((.0, 0, .46), (.0, 0, .70), .125, .135, .7), K((.0, -.12, .74), (.0, .12, .74), .06, .06), K((.0, -.07, .44), (.15, -.155, .40), .085, .075), K((.0, .07, .44), (.15, .155, .40), .085, .075)], .05)
unten = [K((.15, s * .155, .40), (.10, s * .135, .10), .072, .055) for s in (-1, 1)] + [K((.05, 0, .38), (.05, 0, .10), .13, .09, .7)]
saum = [K((.07, s * .10, .12), (.07, s * .24, .05), .05, .035, .7) for s in (-1, 1)] + [K((.07, 0, .13), (.07, 0, .07), .05, .04)]
d = W([koerp] + unten + saum, .035)
arm = [K((.02, -.15, .73), (.05, -.20, .58), .048, .042), K((.05, -.20, .58), (.15, -.13, .66), .040, .028), K((.02, .15, .73), (.05, .205, .56), .048, .042), K((.05, .205, .56), (.15, .11, .56), .040, .030)]
d = W([d] + arm, .02)
falten = [K((.135, y, .50 - abs(y) * .2), (.125, y * .35, .30 - .05 * i), .013, .010) for i, y in enumerate((-.13, .13, -.08, .08))] + [K((.17, s * .155, .385), (.115, s * (.02 + .045 * i), .11), .014, .011) for s in (-1, 1) for i in range(4)] + [K((.10, s * (.03 + .045 * i), .115), (.11, s * (.05 + .06 * i), .03), .013, .016) for s in (-1, 1) for i in range(4)] + [K((.085, -.11 + .045 * i, .76), (.10, -.06 + .035 * i, .56), .011, .010) for i in range(5)]
for f in falten: d = W([d, f], .012)
hand = [K((.155, -.125, .665), (.165, -.12, .71), .026, .020), K((.168, -.128, .71), (.172, -.13, .765), .010, .008), K((.168, -.112, .71), (.172, -.11, .765), .010, .008)]
d = np.minimum(d, W(hand, .012))
q = np.abs(G - [.165, .075, .615]) - [.022, .055, .072]; d = np.minimum(d, np.max(q, -1))       # Buch
kopf = W([K((.04, 0, .80), (.05, 0, .84), .042, .042), K((.055, 0, .885), (.06, 0, .925), .060, .062), K((.10, 0, .865), (.095, 0, .835), .032, .024), K((.03, -.05, .93), (.03, -.065, .80), .034, .026), K((.03, .05, .93), (.03, .065, .80), .034, .026), K((.118, 0, .915), (.126, 0, .888), .010, .013)], .014)
d = np.minimum(d, kopf)
for s in (-1, 1): d = np.maximum(d, -K((.125, s * .024, .915), (.125, s * .026, .915), .011, .011))
d = np.minimum(d, W([K((.10, s * .055, .025), (.17, s * .075, .015), .026, .022) for s in (-1, 1)], .01))
q = np.abs(G - [-.02, 0, .22]) - [.055, .205, .20]; d = np.minimum(d, np.max(q, -1)); d = np.maximum(d, -(G[..., 2])); d = np.maximum(d, -(G[..., 0] + .09))       # Thronbank
d = np.pad(d, 1, constant_values=1.); v, f, _, _ = measure.marching_cubes(d, 0., spacing=(h,) * 3); v = v + lo - h
def netz(ziel):
    me = bpy.data.meshes.new('r'); me.from_pydata(v.tolist(), [], f.tolist()); o = bpy.data.objects.new('r', me); bpy.context.scene.collection.objects.link(o); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = ziel / len(f); dg = bpy.context.evaluated_depsgraph_get(); dg.update(); q = o.evaluated_get(dg).to_mesh(); q.calc_loop_triangles(); V = np.array([p.co for p in q.vertices], np.float32); F = np.array([t.vertices for t in q.loop_triangles], np.int32); a, b, c = (V[F[:, i]] for i in range(3)); vol = np.einsum('ij,ij->i', a, np.cross(b, c)).sum(); return V, F if vol > 0 else F[:, ::-1]
V1, F1 = netz(5200); V0, F0 = netz(300); np.savez_compressed(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gmargarethen.npz'), v1=V1, f1=F1, v0=V0, f0=F0); print(len(f), len(F1), len(F0), V1.min(0), V1.max(0))
