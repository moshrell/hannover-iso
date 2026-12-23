"""Ernst-August-Reiterstandbild als Plastik: weiche Vereinigung runder Kegel (Abstandsfeld) → Netz → blender/modelle/reiter.npz. Maße nach Fotos (Wikimedia Commons), 1 Einheit = 1 m, x = vorwärts, y = links, z = oben, Ursprung = Plinthe Mitte."""
import numpy as np, os, sys; from skimage import measure
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'modelle/reiter.npz'); h = .032
lo, hi = np.array([-2.9, -1.05, -.05]), np.array([2.1, 1.05, 5.25]); N = ((hi - lo) / h).astype(int) + 1; G = np.stack(np.meshgrid(*[lo[i] + np.arange(N[i]) * h for i in range(3)], indexing='ij'), -1).astype(np.float32)
P = lambda px, py, y=0.: np.array([(1465 - px) / 62.5, y, (487 - py) / 62.5])       # Bildpunkt des Seitenfotos → m
def kegel(a, b, ra, rb, sy=1.):      # runder Kegel; sy = Stauchung quer
    a, b = np.array(a, float), np.array(b, float); q = G.copy(); q[..., 1] = (q[..., 1] - a[1]) / sy + a[1]; bb = b.copy(); bb[1] = (b[1] - a[1]) / sy + a[1]; ab = bb - a; t = np.clip(((q - a) @ ab) / max(ab @ ab, 1e-9), 0, 1); return np.linalg.norm(q - a - t[..., None] * ab, axis=-1) - (ra + (rb - ra) * t)
def weich(L, k):
    d = L[0]
    for e in L[1:]: t = np.clip(.5 + .5 * (e - d) / k, 0, 1); d = e * (1 - t) + d * t - k * t * (1 - t)
    return d
def kette(pts, r, y=None, sy=1.): return [kegel(pts[i], pts[i + 1], r[i], r[i + 1], sy) for i in range(len(pts) - 1)]
# ---- Pferd ----
rumpf = kette([P(1405, 372), P(1440, 368), P(1490, 372), P(1535, 362)], [.50, .56, .54, .52], sy=.84) + [kegel(P(1552, 352), P(1558, 372), .40, .34, .95), kegel(P(1392, 372), P(1400, 352), .36, .38, .85)]
hals = kette([P(1415, 350), P(1397, 312), P(1384, 285)], [.44, .33, .24], sy=.62)
kopf = kette([P(1381, 288), P(1366, 306), P(1353, 328)], [.215, .175, .115], sy=.66) + [kegel(P(1379, 300), P(1375, 308), .17, .13, .6), kegel(P(1352, 331), P(1355, 336), .10, .085, .8)]
bein = []
def vorn(y, K): bein.extend(kette([np.array([*p[:1], y * f, p[2]]) for p, f in zip(K, (1, 1.02, 1., 1., 1.))], [.215, .115, .078, .095, .115][:len(K)]))
vorn(.23, [P(1408, 390), P(1417, 430), P(1419, 468), P(1420, 476), P(1417, 486)])           # Standbein vorn
vorn(-.23, [P(1396, 388), P(1357, 408), P(1367, 442), P(1366, 449), P(1373, 462)])          # erhobenes Vorderbein
for y, K in ((-.24, [P(1528, 378), P(1512, 398), P(1533, 424), P(1503, 460), P(1498, 470), P(1491, 485)]), (.24, [P(1548, 376), P(1546, 398), P(1566, 424), P(1566, 460), P(1566, 470), P(1572, 485)])):
    bein += kette([np.array([p[0], y, p[2]]) for p in K], [.33, .20, .115, .078, .095, .115])
schweif = kette([P(1558, 336), P(1576, 326), P(1594, 334), P(1607, 362), P(1618, 398), P(1630, 432)], [.10, .15, .19, .20, .15, .03], sy=.75)
pferd = weich(rumpf + hals + schweif[:1], .16); pferd = weich([pferd, weich(kopf, .07)], .09); pferd = weich([pferd] + bein, .085); pferd = weich([pferd] + schweif[1:], .06)
maehne = [kegel(P(1378 + 11 * i, 272 + (i * i) * 1.5), P(1392 + 9.4 * i, 281 + i * i * 1.6 + 7), .085, .035, .8) for i in range(6)] + [kegel(P(1373, 276), P(1360, 292), .06, .03)]
ohr = [kegel(P(1380, 279, s * .09), P(1377, 262, s * .12), .055, .012) for s in (1, -1)]; pferd = weich([pferd] + maehne + ohr, .045)
# Hufe klar absetzen, Zaumzeug
band = [kegel(P(1356, 322, s * .13), P(1381, 292, s * .16), .022, .022) for s in (1, -1)] + [kegel(P(1356, 333, s * .1), P(1443, 303, s * .12), .02, .02) for s in (1, -1)] + [kegel(P(1366, 309, -.14), P(1366, 309, .14), .05, .05)] + [kegel(P(1388, 385, s * .3), P(1430, 352, s * .47), .03, .03) for s in (1, -1)] + [kegel(P(1388, 385, -.3), P(1388, 385, .3), .035, .035)]
# ---- Reiter ----
torso = kette([P(1463, 330), P(1467, 300), P(1470, 268)], [.33, .27, .34], sy=.82) + [kegel(P(1472, 262, -.27), P(1472, 262, .27), .15, .15)]
kopf_ = [kegel(P(1469, 250), P(1467, 240), .10, .12), kegel(P(1466, 238), P(1466, 230), .155, .16), kegel(P(1457, 236), P(1455, 233), .05, .045), kegel(P(1459, 241, -.1), P(1459, 241, .1), .035, .035)]
muetze = [kegel(P(1469, 224), P(1470, 208), .20, .235), kegel(P(1466, 226), P(1473, 226), .21, .21, .95), kegel(P(1478, 208, .1), P(1484, 226, .25), .10, .05)]
stutz = kette([P(1470, 206), P(1471, 190), P(1470, 170)], [.05, .075, .11], sy=.7)
arme = []
for s, e, ha in ((1, P(1470, 296, .47), P(1445, 301, .16)), (-1, P(1474, 296, -.50), P(1448, 308, -.22))): arme += [kegel(P(1474, 262, s * .33), e, .135, .105), kegel(e, ha, .10, .07), kegel(ha, ha + [.07, 0, 0], .075, .07)]
beine = []
for s in (1, -1): beine += [kegel(P(1462, 328, s * .20), P(1438, 346, s * .50), .22, .165), kegel(P(1438, 346, s * .50), P(1439, 392, s * .52), .145, .095), kegel(P(1441, 398, s * .52), P(1424, 404, s * .54), .085, .06)]
reiter = weich(torso + arme + beine, .06); reiter = np.minimum(reiter, weich(kopf_, .04)); reiter = weich([reiter, weich(muetze, .06)], .03); reiter = np.minimum(reiter, weich(stutz, .03))
# Pelz/Mantel hinten, Schabracke, Säbel, Sporn
mantel = weich([kegel(P(1487, 262, y), P(1505 + abs(y) * 14, 338, y * 1.45), .10, .055) for y in (-.32, -.19, -.06, .07, .2, .33)] + [kegel(P(1478, 258, -.3), P(1478, 258, .3), .13, .13)], .07)
def platte(s, pts, y0, y1, d):      # ebene Decke an der Flanke: Vieleck in x/z, unten weiter außen als oben
    X, Z = G[..., 0], G[..., 2]; q = [P(*p) for p in pts]; m = np.full(X.shape, -9., np.float32); c = np.mean(q, 0)
    for a_, b_ in zip(q, q[1:] + q[:1]):
        e = b_ - a_; n = np.array([e[2], -e[0]]); n /= np.linalg.norm(n); n = -n if (c[0] - a_[0]) * n[0] + (c[2] - a_[2]) * n[1] > 0 else n; m = np.maximum(m, (X - a_[0]) * n[0] + (Z - a_[2]) * n[1])
    zt, zb = q[0][2], min(p[2] for p in q); t = np.clip((zt - Z) / (zt - zb), 0, 1); return np.maximum(m, np.abs(G[..., 1] - s * (y0 + (y1 - y0) * np.sin(t * 1.4))) - d)
schab = np.min([platte(s, [(1447, 338), (1514, 338), (1522, 366), (1534, 394), (1508, 386), (1450, 380)], .40, .60, .035) for s in (1, -1)] + [kegel(P(1455, 344), P(1500, 344), .42, .43, 1.02)], 0)
saum = np.min([kegel(P(1450, 380, s * .60), P(1508, 386, s * .60), .03, .03) for s in (1, -1)] + [kegel(P(1508, 386, s * .60), P(1534, 394, s * .59), .03, .03) for s in (1, -1)] + [kegel(P(1522, 366, s * .56), P(1534, 394, s * .59), .03, .03) for s in (1, -1)], 0); schab = np.minimum(schab, saum)
saebel = np.minimum(weich(kette([P(1470, 335, .56), P(1482, 372, .62), P(1486, 412, .60)], [.035, .035, .025]), .02), kegel(P(1466, 336, .52), P(1460, 330, .5), .06, .05))
d = weich([pferd, weich([schab, reiter], .035)], .03); d = np.minimum(d, np.minimum(mantel, saebel)); d = np.minimum(d, np.min(band, 0))
v, f, n, _ = measure.marching_cubes(d, 0., spacing=(h,) * 3); v = v + lo; print('roh', len(v), len(f))
import bpy
me = bpy.data.meshes.new('r'); me.from_pydata(v.tolist(), [], f.tolist()); o = bpy.data.objects.new('r', me); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.objects.active = o; m = o.modifiers.new('d', 'DECIMATE'); m.ratio = float(sys.argv[1]) if len(sys.argv) > 1 else .16; dg = bpy.context.evaluated_depsgraph_get(); q = o.evaluated_get(dg).to_mesh()
V = np.array([p.co for p in q.vertices], np.float32); q.calc_loop_triangles(); F = np.array([t.vertices for t in q.loop_triangles], np.int32)
c = V[F]; vol = float((c[:, 0] * np.cross(c[:, 1], c[:, 2])).sum() / 6); F = F if vol > 0 else F[:, ::-1]; V[:, 2] -= .02; np.savez_compressed(O, v=V.astype(np.float32), f=F); print('fertig', len(V), len(F), 'Volumen', vol, V.min(0), V.max(0))
