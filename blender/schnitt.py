"""Flächen, die in derselben Ebene übereinanderliegen, flimmern in der Bewegung: die Grafikkarte zeigt mal die eine, mal die andere. schneide(net) lässt von jeder Stelle nur eine Fläche übrig
(gleicher Vorrang wie rang() in dreid.js, sonst die größere) und setzt Nachbarecken auf gemeinsame Kanten, damit keine Haarrisse bleiben. Fenster (wn, gwin) schneiden, werden aber nicht geschnitten. Große dunkle Flächen sind Kerne im Inneren und weichen der Mauer."""
import re, numpy as np, shapely, shapely.geometry as sg, mapbox_earcut as ec
EPS = .0015       # so nah gilt als gleiche Ebene (m)
def rang(m): return 2.2 if m == 'dark' else 2.6 if m in ('wn', 'gwin') else 4 if re.match(r'z[wr]k$', m) else 1 if re.match(r'(st|sg|sb|hs|sd|dq|bk|be|pl|pls|plg|rz|gb|kl)', m) else 3 if re.match(r'(pave|ter|rasen|dh|blei|rf|oc|kc|sf)', m) else 2
def dreiecke(p):
    p = sg.polygon.orient(p); R = [np.array(r.coords)[:-1] for r in (p.exterior, *p.interiors)]; V = np.concatenate(R); T = ec.triangulate_float64(V, np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1, 3); return V, T
def teile(g): return [p for p in (g.geoms if hasattr(g, 'geoms') else [g]) if p.geom_type == 'Polygon' and p.area > 2e-6 and not p.buffer(-.0004).is_empty]
def nahtecken(p, K, B):       # Ecken der Nachbarn, die auf einer Kante von p liegen, in p einsetzen
    def ring(r):
        C = np.array(r.coords)[:, :2]; aus = []
        for a, b in zip(C, C[1:]):
            aus.append(a); d = b - a; l = np.hypot(*d)
            if l < 1e-6: continue
            q = K[B.query(sg.box(*np.minimum(a, b) - .001, *np.maximum(a, b) + .001))]
            if len(q): t = (q - a) @ d / l; s = np.abs((q - a) @ [-d[1], d[0]]) / l; q, t = q[(s < .0006) & (t > .002) & (t < l - .002)], t[(s < .0006) & (t > .002) & (t < l - .002)]; q = q[np.argsort(t)]; t = np.sort(t); aus += [v for i, v in enumerate(q) if i == 0 or t[i] - t[i - 1] > .001]
        return aus
    return ring(p.exterior), [ring(r) for r in p.interiors]
def schneide(net):
    A = np.array(net.v, float); nam = {i: n for n, i in net.mats.items()}; E = {}
    for fi, (f, m, sm) in enumerate(zip(net.f, net.m, net.sm)):
        if sm: continue
        q = A[list(f)]; n = np.sum([np.cross(q[i] - q[0], q[i + 1] - q[0]) for i in range(1, len(q) - 1)], 0); l = np.linalg.norm(n)
        if l < 1e-7: continue
        n = n / l; n = -n if tuple(np.round(n, 3)) < (0, 0, 0) else n
        if np.abs((q - q[0]) @ n).max() > .002: continue
        E.setdefault(tuple(np.round(n, 3) + 0.), []).append((float(n @ q.mean(0)), fi, n))
    weg, neu, flaeche, zahl, kern = set(), [], 0., 0, 0.
    # Kerne, die nur Millimeter hinter (oder vor) einer leicht schrägen Mauer liegen: dort ausschneiden
    DU, HE = [], []
    for L in E.values():
        for t in L: q = A[list(net.f[t[1]])]; (DU if nam[net.m[t[1]]] == 'dark' and .5 * np.linalg.norm(np.sum([np.cross(q[i] - q[0], q[i + 1] - q[0]) for i in range(1, len(q) - 1)], 0)) > 2 else HE).append((t[1], t[2]))
    if DU and HE:
        hn = np.array([h[1] for h in HE]); hq = [A[list(net.f[h[0]])] for h in HE]; lo = np.array([q.min(0) for q in hq]) - .01; hi = np.array([q.max(0) for q in hq]) + .01
        for f, n in DU:
            q = A[list(net.f[f])]; k = np.flatnonzero((np.abs(hn @ n) > .9995) & (lo < q.max(0)).all(1) & (hi > q.min(0)).all(1)); k = [i for i in k if np.abs((hq[i] - q[0]) @ n).max() < .02 and nam[net.m[HE[i][0]]] != 'dark']
            if not k: continue
            u = np.cross(n, [0, 0, 1.] if abs(n[2]) < .9 else [1., 0, 0]); u /= np.linalg.norm(u); M = np.stack([u, np.cross(n, u)], 1); p = sg.Polygon(q @ M).buffer(0); r = p.difference(shapely.union_all([sg.Polygon(hq[i] @ M).buffer(.002) for i in k]))
            if p.area - r.area < .01: continue
            kern += p.area - r.area; zahl += 1; flaeche += p.area - r.area; weg.add(f); dn = n * (n @ q[0])
            for t in teile(r): V, D = dreiecke(t); V3 = V @ M.T + dn; neu += [([tuple(V3[i]) for i in d_], 'dark', net.lit[f], net.z[f]) for d_ in D]
    for k in E: E[k] = [t for t in E[k] if t[1] not in weg]
    for L in E.values():
        L.sort(key=lambda t: t[0]); i = 0
        while i < len(L):
            j = i + 1
            while j < len(L) and L[j][0] - L[j - 1][0] < EPS: j += 1
            G = L[i:j]; i = j
            if len(G) < 2: continue
            n = G[0][2]; u = np.cross(n, [0, 0, 1.] if abs(n[2]) < .9 else [1., 0, 0]); u /= np.linalg.norm(u); w = np.cross(n, u); M = np.stack([u, w], 1); ids = [g[1] for g in G]
            P = [shapely.make_valid(sg.Polygon(A[list(net.f[k])] @ M)) for k in ids]; T = shapely.STRtree(P); a, b = T.query(P, predicate='intersects'); k_ = a < b; a, b = a[k_], b[k_]
            if not len(a): continue
            fl = shapely.area(shapely.intersection([P[x] for x in a], [P[y] for y in b])); k_ = fl > 4e-6; a, b, fl = a[k_], b[k_], fl[k_]
            if not len(a): continue
            ma = [nam[net.m[k]] for k in ids]; ar = shapely.area(P); rg = [(.5 if m == 'dark' and ar[z] > 2 else rang(m)) + .001 * net.m[k] for z, (m, k) in enumerate(zip(ma, ids))]; vor = lambda x: (-rg[x], -ar[x], x); N = {}
            for x, y in zip(a, b): h, t = (x, y) if vor(x) < vor(y) else (y, x); N.setdefault(t, []).append(h)
            N = {t: h for t, h in N.items() if ma[t] not in ('wn', 'gwin')}; S = {}
            if not N: continue
            for t in sorted(N, key=vor): S[t] = teile(shapely.difference(P[t], shapely.union_all([P[h] for h in N[t]]))); d = ar[t] - sum(p.area for p in S[t]); flaeche += d; zahl += 1; kern += d if ma[t] == 'dark' and ar[t] > 2 and any(ma[h] != 'dark' and rang(ma[h]) < 2.2 for h in N[t]) else 0
            hoch = {h for t in N for h in N[t]} - set(S); S.update({h: teile(P[h]) for h in hoch if ma[h] not in ('wn', 'gwin')})
            K = np.unique(np.round(np.concatenate([np.array(r.coords)[:, :2] for p in [q for v in S.values() for q in v] + [P[h] for h in hoch if P[h].geom_type == 'Polygon'] for r in (p.exterior, *p.interiors)] or [np.zeros((0, 2))]), 5), axis=0); B = shapely.STRtree(shapely.points(K))
            for t, ps in S.items():
                f = ids[t]; q0 = A[net.f[f][0]]; dn = n * (n @ q0); weg.add(f); alt = A[list(net.f[f])]; na = np.sum([np.cross(alt[i_] - alt[0], alt[i_ + 1] - alt[0]) for i_ in range(1, len(alt) - 1)], 0) @ n
                for p in ps:
                    r, lo = nahtecken(p, K, B); p2 = sg.Polygon(r, lo) if len(r) > 2 else p; V, D = dreiecke(p2); V3 = V @ M.T + dn
                    for d_ in D:
                        x, y, z = V3[d_]; nn = np.cross(y - x, z - x)
                        if np.linalg.norm(nn) < 2e-8: continue
                        neu.append(([tuple(x), tuple(y), tuple(z)] if (nn @ n) * na > 0 else [tuple(x), tuple(z), tuple(y)], ma[t], net.lit[f], net.z[f]))
    if not weg: return 0, 0., 0.
    off = np.concatenate([[0], np.cumsum([len(f) for f in net.f])]); be = [k for k in range(len(net.f)) if k not in weg]; uv = [net.uv[off[k]:off[k + 1]] for k in be]
    net.f, net.m, net.lit, net.sm, net.z = ([L[k] for k in be] for L in (net.f, net.m, net.lit, net.sm, net.z)); net.uv = [q for x in uv for q in x]
    for pts, m, li, z in neu: net.zz = z; net.face(pts, m, None, li)
    net.zz = 0.; return zahl, flaeche, kern
