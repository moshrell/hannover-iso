"""Lichtkarte: große ebene Flächen bekommen ihr Licht als Bild (16 cm je Bildpunkt) statt je Eckpunkt, damit Lichtkegel und Schatten scharf und weich zugleich sind. teile() sucht und packt die Flächen, backen() rechnet sie in Cycles."""
import numpy as np, cv2, math, time
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
NICHT = {'wn', 'dark', 'gwin', 'wasser', 'boden', 'baum', 'stamm', 'lampe', 'glh', 'gold', 'iron', 'tm'}; GROB = {'gras': .9, 'kie': .7, 'pave': .4, 'rf': .6}
def teile(P, IX, M, CE, Nn, mats, mm=.2, breit=2048, minf=1.3, seite=None, fern=None, trenn=None):      # seite(Punkte, Normalen) → Himmelslicht auf beiden Seiten: entscheidet je Fläche, wo außen ist, und lässt Flächen im Inneren weg; fern: Dreiecke weit draußen
    t = P[IX]; n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); A = np.linalg.norm(n, axis=1) / 2; n = n / np.maximum(A[:, None] * 2, 1e-12); rn = np.round(n, 2); n = n * np.where(np.abs(rn[:, 2]) > 0, np.sign(rn[:, 2]), np.where(np.abs(rn[:, 1]) > 0, np.sign(rn[:, 1]), np.sign(rn[:, 0]) + (rn[:, 0] == 0)))[:, None]      # Vorzeichen erst einmal einheitlich
    ok = (A > .004) & (np.abs((Nn[IX] * n[:, None]).sum(2)).min(1) > .999) & ~np.isin(M[IX[:, 0]], [i for i, m in enumerate(mats) if m in NICHT]); ok &= ~fern if fern is not None else True; T = np.flatnonzero(ok); n_ = n[T]; off = (t[T].mean(1) * n_).sum(1)
    k = np.column_stack([M[IX[T, 0]], np.round(n_ * 150), np.round(off / .03), trenn[T] if trenn is not None else np.zeros(len(T))]).astype(np.int64); _, g = np.unique(k, axis=0, return_inverse=True); g = g.ravel()
    q = np.round(t[T].reshape(-1, 3) * 50).astype(np.int64); _, v = np.unique(np.column_stack([np.repeat(g, 3), q]), axis=0, return_inverse=True); v = v.ravel(); N = v.max() + 1; f = v.reshape(-1, 3)
    _, lab = connected_components(coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 0]], np.r_[f[:, 1], f[:, 2]])), shape=(N, N)), directed=False); L = lab[f[:, 0]]; fl = np.bincount(L, A[T]); gut = fl[L] > minf; T, L, n_ = T[gut], L[gut], n_[gut]
    od = np.argsort(L, kind='stable'); T, L, n_ = T[od], L[od], n_[od]; gr = np.flatnonzero(np.r_[True, L[1:] != L[:-1]]); en = np.r_[gr[1:], len(L)]; R = []
    z = np.random.default_rng(5); K = 24; pt = []; pn = []       # je Fläche 24 Zufallspunkte, nach Fläche der Dreiecke gewichtet
    for a, b in zip(gr, en): j = T[a:b][z.choice(b - a, K, p=A[T[a:b]] / A[T[a:b]].sum())]; u = z.random((K, 2)); u = np.where(u.sum(1, keepdims=True) > 1, 1 - u, u); q = t[j]; pt.append(q[:, 0] + (q[:, 1] - q[:, 0]) * u[:, :1] + (q[:, 2] - q[:, 0]) * u[:, 1:]); pn.append(n[j])
    v, h = (x.reshape(-1, K) for x in seite(np.concatenate(pt), np.concatenate(pn))); gut = np.maximum((v > .012).sum(1), (h > .012).sum(1)) >= 2; um = h.sum(1) > v.sum(1)
    sg = np.where((CE[IX].sum(1) * n).sum(1) > 0, 1, 2); streit = np.array([i for i, (a, b) in enumerate(zip(gr, en)) if min(A[T[a:b]][sg[T[a:b]] == q].sum() for q in (1, 2)) > minf], int)       # zwei Mauern in einer Ebene, die nach verschiedenen Seiten außen sind (CE zeigt je Dreieck schon nach außen): trennen
    if len(streit) and trenn is None:
        from scipy.spatial import cKDTree
        tr = np.zeros(len(IX), np.int64); J = np.concatenate([T[gr[i]:en[i]] for i in streit]); w = np.repeat(streit, en[streit] - gr[streit]); u = z.random((len(J), 12, 2)); u = np.where(u.sum(2, keepdims=True) > 1, 1 - u, u) * .94 + .02; q = t[J][:, None]       # Himmel je Dreieck an 12 Stellen messen: Ecken allein täuschen, wenn sie in anderen Steinen stecken
        a_, b_ = (x.reshape(-1, 12) for x in seite((q[:, :, 0] + (q[:, :, 1] - q[:, :, 0]) * u[..., :1] + (q[:, :, 2] - q[:, :, 0]) * u[..., 1:]).reshape(-1, 3), np.repeat(n[J], 12, 0))); a_, b_ = np.sort(a_, 1)[:, -4:].sum(1), np.sort(b_, 1)[:, -4:].sum(1); si = np.where(np.maximum(a_, b_) < .03, 0, np.where(a_ > 1.25 * b_, 1, np.where(b_ > 1.25 * a_, 2, 0)))
        for i in streit:       # Verdecktes und Unentschiedenes folgt dem nächsten entschiedenen Dreieck
            k_ = np.flatnonzero(w == i); g_ = si[k_] > 0
            if g_.any() and not g_.all(): m_ = t[J[k_]].mean(1); si[k_[~g_]] = si[k_[g_]][cKDTree(m_[g_]).query(m_[~g_])[1]]
            tr[J[k_]] = np.maximum(si[k_], 1 if not g_.any() else 0)
        print('Lichtkarte: getrennt', len(streit), 'Flächen, %.0f m²' % sum(A[T[gr[i]:en[i]]].sum() for i in streit), flush=True); return teile(P, IX, M, CE, Nn, mats, mm, breit, minf, seite, fern, tr)
    if trenn is not None: g_ = trenn[T[gr]] > 0; um[g_] = trenn[T[gr]][g_] == 2       # getrennte Stücke: Seite steht schon fest
    import os
    if os.environ.get('LKDBG'): np.savez(os.environ['LKDBG'], v=v, h=h, gr=gr, en=en, pt=np.concatenate(pt).reshape(-1, K, 3), pn=np.concatenate(pn).reshape(-1, K, 3)[:, 0], fl=np.array([A[T[a:b]].sum() for a, b in zip(gr, en)])); raise SystemExit('LKDBG')
    for a, b, g_, u_ in zip(gr, en, gut, um):
        if u_: n[T[a:b]] *= -1; n_[a:b] *= -1
        if not g_: continue
        N_ = n_[a]; hor = math.hypot(N_[0], N_[1]); U = np.array([-N_[1], N_[0], 0]) / hor if hor > .05 else np.array([1., 0, 0]); W = np.cross(N_, U); p = P[IX[T[a:b]]].reshape(-1, 3); u, w = p @ U, p @ W; s = GROB.get(mats[M[IX[T[a], 0]]], mm); w_, h_ = math.ceil((u.max() - u.min()) / s) + 1, math.ceil((w.max() - w.min()) / s) + 1
        if min(w_, h_) < 3: continue
        dreh = h_ > w_; R.append([a, b, h_ if dreh else w_, w_ if dreh else h_, dreh, U, W, u.min(), w.min(), s, 0, 0])
    R = [r for r in R if r[2] <= breit - 8]; R.sort(key=lambda r: (-r[3], -r[2])); x = y = hz = 0; pad = 4; reg = []       # Regale mit Resthöhen
    for r in R:
        for g_ in reg:
            if g_[1] + r[2] + pad <= breit and r[3] + pad <= g_[2]: r[10], r[11] = g_[1] + 2, g_[0] + 2; g_[1] += r[2] + pad; break
        else: reg.append([y, r[2] + pad, r[3] + pad]); r[10], r[11] = 2, y + 2; y += r[3] + pad
    H = int(math.ceil(y / 64) * 64); TI = []; UV = []; GI = []
    for a, b, w_, h_, dreh, U, W, u0, w0, s, X, Y in R:
        p = P[IX[T[a:b]]]; u, w = (p @ U - u0) / s + .5, (p @ W - w0) / s + .5; u, w = (w, u) if dreh else (u, w); TI.append(T[a:b]); GI.append(np.full(b - a, len(GI))); UV.append(np.stack([(X + u) / breit, (Y + w) / H], 2))
    TI = np.concatenate(TI); UV = np.concatenate(UV); print('Lichtkarte', breit, H, 'Flächen', len(R), 'Dreiecke', len(TI), 'von', len(IX), 'm²', round(A[TI].sum()), 'gefüllt %.2f' % (sum(r[2] * r[3] for r in R) / breit / H), flush=True)
    return TI, UV.astype(np.float32), n[TI], breit, H, np.concatenate(GI)
def objekt(c, P, IX, TI, UV, n, B, H):
    import bpy
    p = P[IX[TI]] + n[:, None] * .02; p = p * [1, -1, 1]; N = len(TI); q = p[:, ::-1].reshape(-1, 3).astype(np.float32); uv = UV[:, ::-1].reshape(-1, 2)
    t = p; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); soll = n * [1, -1, 1]; dreh = (nn * soll).sum(1) > 0; q = q.reshape(-1, 3, 3); uv = uv.reshape(-1, 3, 2).copy(); q[dreh] = q[dreh][:, ::-1]; uv[dreh] = uv[dreh][:, ::-1]; q = q.reshape(-1, 3); uv = uv.reshape(-1, 2)
    me = bpy.data.meshes.new('lk'); me.vertices.add(3 * N); me.vertices.foreach_set('co', q.ravel()); me.loops.add(3 * N); me.loops.foreach_set('vertex_index', np.arange(3 * N, dtype=np.int32)); me.polygons.add(N); me.polygons.foreach_set('loop_start', np.arange(N, dtype=np.int32) * 3); me.polygons.foreach_set('loop_total', np.full(N, 3, np.int32)); me.update(calc_edges=True); u = me.uv_layers.new(name='UV'); u.data.foreach_set('uv', uv.astype(np.float32).ravel())
    im = bpy.data.images.new('lk', B, H, alpha=False, float_buffer=True); m = bpy.data.materials.new('lk'); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes['Principled BSDF']; bs.inputs['Base Color'].default_value = (.5, .5, .5, 1); bs.inputs['Specular IOR Level'].default_value = 0; tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = im; nt.nodes.active = tx; tx.select = True; me.materials.append(m)
    o = bpy.data.objects.new('lk', me); c.objects.link(o); [setattr(o, a, False) for a in ('visible_diffuse', 'visible_glossy', 'visible_shadow', 'visible_transmission', 'visible_camera')]; return o, im
def rauschfrei(a):
    import pyoidn as p
    a = np.ascontiguousarray(a.astype(np.float32)); r = np.zeros_like(a)
    with p.Device() as d:
        d.commit()
        with p.Filter(d, p.OIDN_FILTER_TYPE_RT_LIGHTMAP) as f: f.set_image(p.OIDN_IMAGE_COLOR, a, p.OIDN_FORMAT_FLOAT3); f.set_image(p.OIDN_IMAGE_OUTPUT, r, p.OIDN_FORMAT_FLOAT3); f.commit(); f.execute()
        e = d.get_error()
        if e: raise RuntimeError(f'Entrauschen: {e}')
    return r
def rechnen(s, o, im, spp):
    import bpy
    t0 = time.time(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; b = s.render.bake; b.target = 'IMAGE_TEXTURES'; b.margin = 3; b.use_clear = True; alt = s.cycles.samples; s.cycles.samples = spp
    bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, target='IMAGE_TEXTURES', margin=3, use_clear=True); s.cycles.samples = alt; a = np.empty(im.size[0] * im.size[1] * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(im.size[1], im.size[0], 4)[..., :3].copy()
    a = rauschfrei(a); print('gerechnet %.0f s' % (time.time() - t0), 'mittel', a.reshape(-1, 3).mean(0).round(3), 'max', a.max(), flush=True); b.target = 'VERTEX_COLORS'; return np.maximum(a, 0)
def bild(a, maxi, g=96):       # untere Zeile zuerst (v = 0 unten), Wurzel in 8 Bit
    return cv2.imencode('.webp', np.round(np.sqrt(np.clip(a, 0, maxi) / maxi) * 255).astype(np.uint8)[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, g])[1].tobytes()
