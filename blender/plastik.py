"""Kleine Bauplastik als Netze (weiche Vereinigung runder Kegel wie reiter.py): stehende Gewandfigur (Höhe 1), sitzender Löwe (Höhe 1) → blender/modelle/plastik.npz"""
import numpy as np, os; from skimage import measure; import bpy
def feld(lo, hi, h):
    lo, hi = np.array(lo, float), np.array(hi, float); N = ((hi - lo) / h).astype(int) + 1; return lo, np.stack(np.meshgrid(*[lo[i] + np.arange(N[i]) * h for i in range(3)], indexing='ij'), -1).astype(np.float32)
def kegel(G, a, b, ra, rb, sy=1.):
    a, b = np.array(a, float), np.array(b, float); q = G.copy(); q[..., 1] = (q[..., 1] - a[1]) / sy + a[1]; bb = b.copy(); bb[1] = (b[1] - a[1]) / sy + a[1]; ab = bb - a; t = np.clip(((q - a) @ ab) / max(ab @ ab, 1e-9), 0, 1); return np.linalg.norm(q - a - t[..., None] * ab, axis=-1) - (ra + (rb - ra) * t)
def weich(L, k):
    d = L[0]
    for e in L[1:]: t = np.clip(.5 + .5 * (e - d) / k, 0, 1); d = e * (1 - t) + d * t - k * t * (1 - t)
    return d
def netz(d, lo, h, ziel):
    v, f, _, _ = measure.marching_cubes(d, 0., spacing=(h,) * 3); v = v + lo; me = bpy.data.meshes.new('r'); me.from_pydata(v.tolist(), [], f.tolist()); o = bpy.data.objects.new('r', me); bpy.context.scene.collection.objects.link(o); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = ziel / len(f); dg = bpy.context.evaluated_depsgraph_get(); dg.update(); q = o.evaluated_get(dg).to_mesh(); V = np.array([p.co for p in q.vertices], np.float32); q.calc_loop_triangles(); F = np.array([t.vertices for t in q.loop_triangles], np.int32); return V, F
# Figur: x = nach vorn, z oben
h = .011; lo, G = feld((-.26, -.27, -.02), (.26, .27, 1.04), h); K = lambda *a, **k: kegel(G, *a, **k)
rock = [K((0, y, .05), (0, y * .62, .5), .085, .07) for y in (-.09, 0, .09)] + [K((.05, y, .05), (.03, y * .6, .48), .05, .045) for y in (-.12, -.05, .04, .11)] + [K((-.05, y, .05), (-.03, y * .7, .55), .06, .05) for y in (-.1, 0, .1)]
leib = [K((0, 0, .46), (0, 0, .66), .105, .115), K((0, -.09, .74), (0, .09, .74), .062, .062), K((-.04, 0, .5), (-.05, 0, .74), .10, .085)]
arm = [K((0, .125, .73), (.03, .165, .56), .042, .036), K((.03, .165, .56), (.12, .07, .56), .036, .028), K((0, -.125, .73), (.0, -.17, .55), .042, .036), K((0, -.17, .55), (.09, -.18, .47), .036, .028)]
kopf = [K((.0, 0, .80), (.01, 0, .84), .035, .035), K((.012, 0, .885), (.018, 0, .915), .056, .058), K((.05, 0, .865), (.05, 0, .845), .03, .022), K((-.02, 0, .93), (.02, 0, .945), .058, .05)]
d = weich(rock, .05); d = weich([d] + leib, .06); d = weich([d] + arm, .025); d = np.minimum(d, weich(kopf, .02)); d = weich([d, K((.10, .075, .60), (.10, .06, .43), .032, .026)], .015); d = np.minimum(d, K((.10, -.185, .02), (.09, -.18, .78), .012, .012)); d = np.maximum(d, -(G[..., 2]))
V1, F1 = netz(d, lo, h, 900); V0, F0 = netz(d, lo, h, 260)
# Löwe, sitzend, Blick nach vorn
h = .016; lo, G = feld((-.62, -.3, -.02), (.42, .3, 1.06), h)
d = weich([K((-.30, 0, .24), (-.02, 0, .46), .20, .19), K((-.02, 0, .46), (.10, 0, .60), .19, .20), K((-.30, .13, .16), (-.22, .15, .13), .15, .12), K((-.30, -.13, .16), (-.22, -.15, .13), .15, .12), K((-.20, .16, .05), (.02, .17, .04), .055, .05), K((-.20, -.16, .05), (.02, -.17, .04), .055, .05)], .07)
d = weich([d] + [K((.08, s * .11, .48), (.13, s * .12, .10), .085, .055) for s in (1, -1)] + [K((.13, s * .12, .05), (.20, s * .12, .045), .055, .05) for s in (1, -1)], .04)
m = weich([K((.02, 0, .58), (.05, 0, .78), .20, .17), K((.08, 0, .50), (.10, 0, .66), .13, .13), K((-.03, 0, .78), (.03, 0, .90), .12, .09)] + [K((.10 + .06 * np.cos(a), .14 * np.sin(a), .77 + .13 * np.cos(a)), (.0, .20 * np.sin(a), .72 + .21 * np.cos(a)), .045, .03) for a in np.linspace(-2.6, 2.6, 13)], .035)
k = weich([K((.17, 0, .83), (.24, 0, .81), .125, .11), K((.28, 0, .785), (.355, 0, .775), .078, .066), K((.26, 0, .70), (.33, 0, .685), .055, .046)] + [K((.14, s * .10, .93), (.12, s * .125, .965), .038, .024) for s in (1, -1)], .03)
d = weich([d, m], .04); d = weich([d, k], .02); d = weich([d, K((-.44, 0, .10), (-.42, .20, .05), .035, .03), K((-.42, .20, .05), (-.20, .26, .05), .03, .045)], .03); d = np.maximum(d, -(G[..., 2]))
V2, F2 = netz(d, lo, h, 2600)
np.savez_compressed(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'modelle/plastik.npz'), v1=V1, f1=F1, v0=V0, f0=F0, vl=V2, fl=F2); print(len(F1), len(F0), len(F2))
