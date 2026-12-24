"""3D-Körper für die Karten: ein Gebäude allein, von allen Seiten, Licht in Cycles vorab berechnet (Bestrahlung je Eckpunkt, Abend und Nacht), gelesen von dreid.js.
Aufruf: python3 blender/koerper.py <name,name|alle> [Strahlen]   → blender/web/pakete/k_<name>.json ({kopf, b: base64(gzip(Daten))})"""
import sys, os, json, gzip, base64, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bau import *; import bau
WEB = os.environ.get('WEB_AUS') or os.path.join(ROOT, 'blender/web'); MAXI = 6.        # Bestrahlung wird als Wurzel in 8 Bit abgelegt: Wert = (b/255)²·MAXI
# Material → (Schicht im Texturstreifen, Meter je Kachel)
SCHICHT = {**__import__('stadtbild').SCHICHT, 'st': (1, 3.), 'rs': (2, 3.), 'bk': (3, 3.), 'gb': (4, 2.), 'kl': (5, 1.9), 'pl': (6, 3.2), 'kc': (7, 2.7), 'tl': (8, 2.6), 'gr': (8, 2.6), 'sl': (9, 1.5), 'hb': (10, 3.), 'pave': (11, 2.), 'court': (12, 2.), 'rf': (13, 3.), 'gt': (13, 3.), 'ter': (13, 3.), 'boden': (12, 2.4), 'grf': (14, 2.), 'gras': (14, 2.), 'rasen': (14, 2.), 'rasen2': (14, 2.), 'cu': (15, 2.4), 'kb': (15, 2.4), 'blei': (15, 2.4), 'oc': (6, 3.2), 'or': (6, 3.2), 'kup': (15, 2.4), 'fli': (7, 5.4), 'gbh': (4, 2.), 'rz2': (3, 3.), 'plg': (6, 3.2), 'plo': (6, 3.2), 'bkb': (3, 3.), 'rst': (2, 3.6), 'zi': (8, 2.6), 'patd': (15, 2.4), 'kbr': (15, 2.4), 'pls': (1, 3.), 'bkd': (3, 3.), 'hs': (2, 3.), 'sb': (1, 3.), 'sd': (6, 3.2), 'rz': (6, 3.2), 'ws': (6, 3.2), 'sg': (1, 3.), 'dq': (2, 3.), 'dh': (2, 3.), 'rk': (2, 3.), 'be': (7, 2.7), 'sf': (9, 1.5), 'apron': (7, 5.), 'hrw': (6, 3.2), 'kie': (6, 5.), 'zwk': (6, 3.2), 'zrk': (6, 3.2), 'zgb': (4, 2.), 'zgr': (3, 3.), 'kst': (2, 3.), 'rss': (6, 3.2), 'eds': (6, 7.), 'btb': (6, 7.)}
def rahmen(d): x, y, z, r = d['rahmen']; c, s = math.cos(d['phi']), math.sin(d['phi']); return [round(x * c - y * s, 2), round(-(x * s + y * c), 2), z, r]       # Startansicht nur auf diesen Kreis (Mitte im Gebäudesystem, Radius)
def farbe(n):
    import stadtbild
    if n in SOLID: c, ro = SOLID[n][:2]; return c, ro, (.3 if n in ('kb', 'blei') else .75) if n in ('iron', 'gold', 'tm', 'schiene', 'brz', 'kb', 'blei', 'eds', 'btb') else 0., 0.
    if n.startswith('hex:'): return tuple((int(n[4 + i * 2:6 + i * 2], 16) / 255) ** 2.2 for i in range(3)), .6, 0., 0.
    if n in EMIT: c, k = EMIT[n]; return c, .6, 0., {'neon': 2., 'ltr': 1.7, 'lgr': .5, 'dbt': .4, 'glk': .25, 'dbr': .3, 'lbl': .9, 'lcy': .6, 'lge': .55, 'lpi': .6}.get(n, k)
    return {'wn': (.020, .024, .030), 'glb': (.030, .044, .058), 'gl': (.03, .085, .065), 'pv': (.012, .028, .085), 'wasser': (.006, .016, .024)}.get(n, (.2, .2, .2)), .1, 0., 0.
def boden(net, d, V):       # runde Platte: Pflaster unter dem Gebäude, läuft im Betrachter weich aus
    H = sg.MultiPoint(V[V[:, 2] < 6][:, :2] if (V[:, 2] < 6).sum() > 3 else V[:, :2]).convex_hull; c = H.centroid; R = max(math.dist((c.x, c.y), p) for p in H.exterior.coords) if hasattr(H, 'exterior') else 5; R = R * 1.22 + 3; n = min(60, max(6, int(R / 3.))); k = int(min(160, max(48, 6.28 * R / 8)))
    P = lambda i, a: (c.x + R * (i / n) ** .9 * math.cos(a / k * 2 * math.pi), c.y + R * (i / n) ** .9 * math.sin(a / k * 2 * math.pi), -.03)
    for i in range(n):
        for a in range(k): net.face([P(i, a), P(i, a + 1), P(i + 1, a + 1), P(i + 1, a)] if i else [P(0, 0), P(1, a + 1), P(1, a)], 'boden')
    return c.x, c.y, R
def flicken(P, Nn, L1, L0, r=2.6):      # schwarze Stellen (Fühler steckt in einem Gesims, Reste hinter Profilen) nehmen das Licht der Umgebung mit gleicher Richtung an
    from scipy.spatial import cKDTree
    s1 = L1.sum(1); dk = np.flatnonzero(s1 < .07); gt = np.flatnonzero(s1 > .12)
    if not len(dk) or len(gt) < 50: return L1, L0
    F = lambda i: np.concatenate([P[i], Nn[i] * 3.], 1); T = cKDTree(F(gt)); L1, L0 = L1.copy(), L0.copy()
    for a in range(0, len(dk), 20000):
        d = dk[a:a + 20000]; w, j = T.query(F(d), k=10, distance_upper_bound=r); ok = np.isfinite(w); n = ok.sum(1); m = n >= 5; j = np.where(ok, j, 0); g = gt[j]; W = np.where(ok, 1 / (w + .25), 0)[..., None]; f_ = W.sum(1); f_[f_ == 0] = 1
        L1[d[m]] = np.maximum(L1[d], (L1[g] * W).sum(1) / f_ * .8)[m]; L0[d[m]] = np.maximum(L0[d], (L0[g] * W).sum(1) / f_ * .8)[m]
    return L1, L0
def nachbarhaus(P, Nn, namen, L1, L0):      # Häuser ringsum: Rauschen auf den Wänden mitteln, Fensterrahmen (von der Scheibe verdeckt gemessen) nehmen das Licht der Wand dahinter
    from scipy.spatial import cKDTree
    wand = np.flatnonzero(np.isin(namen, ('hwa', 'hwb', 'hwc', 'hwz'))); ra = np.flatnonzero(namen == 'hrm')
    if not len(wand): return L1, L0
    F = lambda i, s=1: np.concatenate([P[i], Nn[i] * 9. * s], 1); T = cKDTree(F(wand)); L1, L0 = L1.copy(), L0.copy()
    nz = L0[wand].sum(1); dk = wand[nz < .012]; he = wand[nz > .03]       # ganze Wände ohne Licht (Seite falsch erkannt): Himmels- und Straßenlicht gleich gerichteter Wände in der Nähe
    if len(dk) and len(he) > 40:
        T2 = cKDTree(F(he)); w, j = T2.query(F(dk, 1), k=24); w2, j2 = T2.query(F(dk, -1), k=24); nm_ = np.where((w2.mean(1) < w.mean(1))[:, None], j2, j)
        for L in (L1, L0): L[dk] = np.median(L[he[nm_]], 1)
        print('Nachbarwände ohne Licht', len(dk), 'von', len(wand))
    A, B = L1[wand], L0[wand]
    for z, k, weit, si in ((wand, 14, 5.5, 1), (ra, 6, 4., 1), (ra, 6, 4., -1)):      # Rahmen, deren Seite falsch erkannt wurde, stehen verkehrt herum
        if not len(z): continue
        w, j = T.query(F(z, si), k=k, distance_upper_bound=weit); ok = np.isfinite(w); g = np.where(ok, np.exp(-np.where(ok, w, 0) ** 2 / 8), 0)[..., None]; j = np.where(ok, j, 0); s = g.sum(1); m = s[:, 0] > 0
        for L, Q in ((L1, A), (L0, B)): v = np.sort((np.minimum(Q[j], np.median(Q[j], 1, keepdims=True) * 4 + .02) * g), 1).sum(1) / np.maximum(s, 1e-6); L[z[m]] = v[m]
    fl = np.flatnonzero(np.isin(namen, ('pave', 'kie')) & (P[:, 2] > 4.4) & (P[:, 2] < 5.5))       # Bahnsteige und Gleisbett: Lichtpunkte der Dachleuchten weich verteilen
    if len(fl) > 200:
        w, j = cKDTree(P[fl]).query(P[fl], k=40, distance_upper_bound=7.); ok = np.isfinite(w); g = np.where(ok, np.exp(-np.where(ok, w, 0) ** 2 / 14), 0)[..., None]; j = np.where(ok, j, 0)
        for L in (L1, L0): Q = L[fl]; L[fl] = (np.minimum(Q[j], np.median(Q[j], 1, keepdims=True) * 3 + .03) * g).sum(1) / g.sum(1)
    return L1, L0
def koerper(name, spp=96):
    t0 = time.time(); s = szene(); bau.FEIN = 2.6; c = s.collection; import licht, modell; alt_ = modell._lit; modell._lit = (licht.fensterlicht(name) if licht.lichter(name) else None) or alt_; d, net = wahrzeichen(name, c); modell._lit = alt_; V = np.array(net.v); mx, my = d['cx'], d['cy']
    import umwelt as um_, lichtkarte as lk; plan = licht.lichter(name); glanz = None; NETZE = [net]
    if plan:         # eigener Lichtplan nach Nachtfotos, Umgebung statt runder Platte, Lichtkarte für große Flächen
        plan(c, d); licht.welt(s); gx, gy, gr = mx, my, 90.; g, glanz, lat = um_.umwelt(name, d, net); g.build(c); NETZE.append(g); bpy.data.lights['mond'].energy = .18; [lampe(c, 'POINT', p_[:3], None, 900 if len(p_) < 4 else 420, (1, .62, .30) if len(p_) < 4 else (.94, 1, .95), .08) for p_ in lat]
    else:
        g = Netz('platte'); gx, gy, gr = boden(g, d, V); g.build(c); NETZE.append(g); anstrahlen(c, d, .75)
        hh = float(V[:, 2].max()); rr = gr * 1.25; k_ = 7      # gleichmäßiges Grundlicht: große weiche Leuchten im Kreis
        for i in range(k_): a = (i + .35) / k_ * 2 * math.pi; q_ = math.hypot(rr, hh * .5); lampe(c, 'AREA', (gx + rr * math.cos(a), gy + rr * math.sin(a), max(2.5, hh * .22)), (gx, gy, hh * .52), {'heizkraftwerklinden': .22, 'herrenhausen': 2.8, 'neuesRathaus': .95}.get(name, 1.7) * q_ * q_ * (.8 + .4 * ((i * 5) % 3) / 2), (1, .70, .40), rr * .22)
    # ---- Eckpunkte: Lage, Normale, Muster-Koordinaten, Material ----
    P, Nn, UV, M, Lt, Z, IX, W, CE, MI = [], [], [], [], [], [], [], [], [], []; FI = []; mats = []; ph = d['phi']; ax = np.array([math.cos(ph), math.sin(ph), 0]); key = {}
    NR = []
    for ni, N_ in enumerate(NETZE):
        A = np.array(N_.v, float); nam = {i: n for n, i in N_.mats.items()}; gl = {}
        FN = []
        for f, sm in zip(N_.f, N_.sm):
            q = A[list(f)]; n = np.cross(q[1] - q[0], q[2] - q[0]) if len(q) == 3 else np.sum([np.cross(q[i] - q[0], q[i + 1] - q[0]) for i in range(1, len(q) - 1)], 0); l = np.linalg.norm(n); n = n / l if l > 1e-10 else None
            FN.append(n)
            if sm and n is not None:
                for v in f: gl.setdefault(v, np.zeros(3)); gl[v] += n * l
        cc = np.array([mx, my, V[:, 2].mean()])
        off = 0
        for fi, (f, mi, li, sm, zz) in enumerate(zip(N_.f, N_.m, N_.lit, N_.sm, N_.z)):
            f = list(f); uv0 = N_.uv[off:off + len(f)]; off += len(f); n = FN[fi]
            if n is None: continue
            nm = nam[mi]
            if nm not in ('wn', 'gwin') and not (ni and nm[:2] == 'hw'): li = zz = 0.
            if nm not in mats: mats.append(nm)
            m = mats.index(nm); q = A[f]; mid = q.mean(0); h = np.array([n[1], -n[0], 0]); lh = np.linalg.norm(h); T = h / lh if lh > .05 else ax; Bi = np.cross(n, T); Bi = -Bi if Bi[2] < -1e-6 else Bi
            idx = []
            for j, v in enumerate(f):
                nn = n if not sm else gl[v] / (np.linalg.norm(gl[v]) or 1)
                if nm in ('wn', 'gwin'): uv = uv0[j]
                elif sm: uv = uv0[j]
                else: uv = (A[v] @ T - cc @ T, A[v] @ Bi - (cc @ Bi if lh <= .05 else cc[:2] @ Bi[:2])); ka = SCHICHT.get(nm, (0, 1.))[1] * 4; uv = (uv[0] - round((mid @ T - cc @ T) / ka) * ka, uv[1] - round((mid @ Bi - (cc @ Bi if lh <= .05 else cc[:2] @ Bi[:2])) / ka) * ka)      # kleine Zahlen: halbe Genauigkeit reicht nur nahe null
                k = (round(A[v][0], 3), round(A[v][1], 3), round(A[v][2], 3), round(nn[0], 2), round(nn[1], 2), round(nn[2], 2), m, round(uv[0], 2), round(uv[1], 2), round(li, 2), round(zz, 3), ni)
                i = key.get(k)
                if i is None:
                    i = key[k] = len(P); NR.append(ni); P.append(A[v]); Nn.append(nn); UV.append(uv); M.append(m); Lt.append(li); Z.append(zz); e = mid - A[v]; le = np.linalg.norm(e); W.append(A[v] + (e / le * min(.5, le * .35) if le > 1e-6 else 0)); CE.append(n); MI.append(mid)
                idx.append(i)
            for a in range(1, len(idx) - 1): IX.append((idx[0], idx[a], idx[a + 1])); FI.append(fi if ni else -1)
    P, Nn, UV, M, Lt, Z, IX, W, CE, MI = (np.array(x) for x in (P, Nn, UV, M, Lt, Z, IX, W, CE, MI)); n = len(P); NR = np.array(NR); FI = np.array(FI); teile = getattr(NETZE[1], 'teile', []); eckig = getattr(NETZE[1], 'eckig', (0, 0)); LKU = np.zeros((n, 2), np.float32); LKF = np.zeros(n, bool); karten = None
    if spp == 0: L1 = np.clip(.42 + .20 * (Nn @ [.5, .62, .3]), .05, 1)[:, None] * [1, .9, .75] * .8; L0 = L1 * .1 * [.6, .8, 1.5]; karten = (np.full((8, 8, 3), .3),) * 2 if plan else None; return ablegen(locals())
    # ---- Fühler: je Eckpunkt ein winziges Dreieck knapp über der Fläche; darauf wird gebacken. Zwei Seiten: Flächen dürfen verkehrt herum liegen ----
    rz = np.random.default_rng(3).random((n, 3))
    def fuehler(CE, W=W, rz=rz):
        n = len(CE)
        T1 = np.cross(CE, np.where(np.abs(CE[:, 2:3]) < .9, [[0, 0, 1.]], [[1., 0, 0]])); T1 /= np.linalg.norm(T1, axis=1, keepdims=True); T2 = np.cross(CE, T1)
        O = W + CE * (.012 + .006 * rz[:, 2:]) + T1 * (rz[:, :1] - .5) * .07 + T2 * (rz[:, 1:2] - .5) * .07; e = .004;       # leicht versetzt, damit sich Fühler deckungsgleicher Flächen nicht gegenseitig beschatten
        Q = np.stack([O - T1 * e - T2 * e, O + T1 * e - T2 * e, O + T2 * e], 1)
        Q = Q.reshape(-1, 3).astype(np.float32); Q[:, 1] *= -1; Q = Q.reshape(-1, 3, 3)[:, ::-1].reshape(-1, 3).copy()     # Spiegelung y dreht den Umlauf
        me = bpy.data.meshes.new('f'); me.vertices.add(3 * n); me.vertices.foreach_set('co', Q.ravel()); me.loops.add(3 * n); me.loops.foreach_set('vertex_index', np.arange(3 * n, dtype=np.int32)); me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(n, dtype=np.int32) * 3); me.polygons.foreach_set('loop_total', np.full(n, 3, np.int32)); me.update(calc_edges=True)
        ca = me.color_attributes.new('licht', 'FLOAT_COLOR', 'POINT'); me.color_attributes.active_color = ca; m_, nt, b = nodes('fuehl'); b.inputs['Base Color'].default_value = (.5, .5, .5, 1); b.inputs['Specular IOR Level'].default_value = 0; me.materials.append(m_); o = bpy.data.objects.new('f', me); c.objects.link(o); return o
    s.cycles.samples = spp; s.cycles.use_denoising = False; s.cycles.diffuse_bounces = 3; s.cycles.max_bounces = 3; s.cycles.use_adaptive_sampling = False; s.cycles.sample_clamp_direct = 0; s.cycles.sample_clamp_indirect = 4
    s.render.bake.target = 'VERTEX_COLORS'; s.render.bake.use_pass_color = False; s.render.bake.use_clear = True
    def backen(o, N_):
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, target='VERTEX_COLORS', use_clear=True); a = np.zeros(3 * N_ * 4, np.float32); o.data.color_attributes['licht'].data.foreach_get('color', a); return a.reshape(-1, 3, 4)[..., :3].mean(1)
    # Außenseite: beide Seiten kurz bei Nacht (Himmelslicht) messen, die mit mehr Himmelsblau gilt (warmes Licht aus Fenstern im Inneren zählt kaum)
    import hashlib; ha = f'/tmp/koerper_{name}_{hashlib.md5(np.round(P, 2).tobytes() + IX.tobytes() + (b'himmel2' if plan else b'')).hexdigest()[:12]}.npz'       # Seitenprüfung hängt nur an der Form: bei reinen Lichtänderungen wiederverwenden
    if os.path.exists(ha): b_ = list(np.load(ha)['b'])
    else:
        modus(s, 0); s.cycles.samples = 8 if plan else 12; b_ = []; weg = [o_ for o_ in s.objects if o_.type == 'LIGHT' and plan]
        for o_ in weg: o_.hide_render = True       # nur Himmel: warme Strahler verfälschen die Seitenprüfung
        for si in (1, -1): o = fuehler(CE * si); q_ = backen(o, n); b_.append(np.maximum(q_[:, 2] - .3 * q_[:, 0], 0) + .02 * q_.sum(1)); bpy.data.objects.remove(o)
        for t_ in (.3, .55, 1.):         # Ecken, die in anderen Steinen stecken, sagen nichts über die Seite: weiter innen auf der Fläche messen
            d_ = np.where(np.maximum(*b_) < .012)[0]
            if not len(d_): break
            for j_, si in enumerate((1, -1)):
                o = fuehler(CE[d_] * si, P[d_] + (MI[d_] - P[d_]) * t_, rz[d_]); q_ = backen(o, len(d_)); bpy.data.objects.remove(o); b_[j_][d_] = np.maximum(q_[:, 2] - .3 * q_[:, 0], 0) + .02 * q_.sum(1)
        for o_ in weg: o_.hide_render = False
        np.savez(ha, b=np.stack(b_).astype(np.float32))
    um = np.zeros(n, bool); um[IX[b_[1][IX].sum(1) > b_[0][IX].sum(1) * 1.08].ravel()] = True; um[(NR == 1) & np.isin(np.array(mats)[M], ('hwa', 'hwb', 'hwc', 'hwz', 'hrm'))] = False;      # Nachbarhäuser zeigen immer nach außen
    Nn = np.where(um[:, None], -Nn, Nn); CE = np.where(um[:, None], -CE, CE); s.cycles.samples = spp
    if plan:         # große ebene Flächen: eigene Eckpunkte mit Bildkoordinaten, Licht als Bild
        def seite(p_, n_):
            weg = [o_ for o_ in s.objects if o_.type == 'LIGHT']; modus(s, 0); st_ = [o_.hide_render for o_ in weg]; s.cycles.samples = 16; bo_ = s.cycles.max_bounces; s.cycles.max_bounces = 0; r_ = []; z_ = np.random.default_rng(8).random((len(p_), 3))
            for o_ in weg: o_.hide_render = True
            for si in (1, -1): o = fuehler(n_ * si, p_, z_); q_ = backen(o, len(p_)); r_.append(np.maximum(q_[:, 2] - .3 * q_[:, 0], 0) + .02 * q_.sum(1)); bpy.data.objects.remove(o)
            for o_, h_ in zip(weg, st_): o_.hide_render = h_
            s.cycles.samples = spp; s.cycles.max_bounces = bo_; return r_
        TI, TU, TN, LB_, LH_, GI = lk.teile(P, IX, M, CE, Nn, mats, seite=seite, fern=(np.hypot(*(P[IX].mean(1)[:, :2] - [mx, my]).T) > 125) | (FI >= (teile[0][0] if teile else 1 << 40)) | ((FI >= eckig[0]) & (FI < eckig[1])))      # eckig: Bahnsteige bekommen Licht je Eckpunkt, sonst wird das Bild zu groß
        alt_ = IX[TI].ravel(); u_ = TU.reshape(-1, 2); _, eins, inv = np.unique(np.column_stack([alt_, np.round(u_ * [LB_ * 8, LH_ * 8]).astype(np.int64)]), axis=0, return_index=True, return_inverse=True); nv = alt_[eins]; IX = IX.copy(); IX[TI] = (n + inv.ravel()).reshape(-1, 3)
        P, Nn, UV, M, Lt, Z, W, CE, MI, NR, rz = (np.concatenate([x, x[nv]]) for x in (P, Nn, UV, M, Lt, Z, W, CE, MI, NR, rz)); Nn[-len(nv):] = CE[-len(nv):] = np.repeat(TN, 3, 0)[eins]; LKU = np.concatenate([LKU, u_[eins]]); g_ = np.repeat(GI, 3)[eins]; pe = np.array([SCHICHT.get(m_, (0, 1.))[1] for m_ in mats])[M[-len(nv):]]; zl = np.maximum(np.bincount(g_), 1); mi_ = np.stack([np.bincount(g_, UV[-len(nv):, k_]) / zl for k_ in (0, 1)], 1)[g_]; UV[-len(nv):] -= np.round(mi_ / pe[:, None]) * pe[:, None]; LKF = np.concatenate([LKF, np.ones(len(nv), bool)]); be = np.unique(IX); w_ = np.zeros(len(P), np.int64); w_[be] = np.arange(len(be)); IX = w_[IX]
        P, Nn, UV, M, Lt, Z, W, CE, MI, NR, rz, LKU, LKF = (x[be] for x in (P, Nn, UV, M, Lt, Z, W, CE, MI, NR, rz, LKU, LKF)); n = len(P); o, im = lk.objekt(c, P, IX, TI, TU, TN, LB_, LH_); lsp = int(os.environ.get('LSPP', spp * 4)); modus(s, 1); K1 = lk.rechnen(s, o, im, lsp); modus(s, 0); K0 = lk.rechnen(s, o, im, max(16, lsp // 2)); bpy.data.objects.remove(o); karten = (K1, K0)
        L1, L0 = np.zeros((n, 3)), np.zeros((n, 3)); fr = np.flatnonzero(~LKF); xy = np.clip(np.round(LKU * [LB_, LH_] - .5).astype(int), 0, [LB_ - 1, LH_ - 1]); L1[LKF], L0[LKF] = K1[xy[LKF, 1], xy[LKF, 0]], K0[xy[LKF, 1], xy[LKF, 0]]; o = fuehler(CE[fr], W[fr], rz[fr]); modus(s, 1); L1[fr] = backen(o, len(fr)); modus(s, 0); L0[fr] = backen(o, len(fr))
    else: o = fuehler(CE); modus(s, 1); L1 = backen(o, n); modus(s, 0); L0 = backen(o, n)
    # Ecken unter anstoßenden Steinen sind schwarz, obwohl die Fläche frei liegt: dort in der Flächenmitte nachmessen
    g0, g1 = (.02, .05) if plan else (.09, .16); d_ = np.where((L0.sum(1) < g0) | (L1.sum(1) < g1))[0]
    for t_ in (.3, .55, 1.) if len(d_) else ():       # auf dem Weg von der Ecke zur Flächenmitte, bis es hell wird
        d_ = d_[(L0[d_].sum(1) < g0) | (L1[d_].sum(1) < g1)]
        if not len(d_): break
        bpy.data.objects.remove(o); o = fuehler(CE[d_], P[d_] + (MI[d_] - P[d_]) * t_, rz[d_]); m0 = backen(o, len(d_)); modus(s, 1); m1 = backen(o, len(d_)); modus(s, 0)
        w0 = L0[d_].sum(1) < .45 * m0.sum(1); w1 = L1[d_].sum(1) < .45 * m1.sum(1); L0[d_[w0]] = m0[w0] * .75; L1[d_[w1]] = m1[w1] * .75; print('dunkle Ecken', t_, len(d_), 'ersetzt', w0.sum(), w1.sum())
    # Eckpunkte, die in einem anderen Bauteil stecken, sehen nichts (schwarz): Licht der Nachbarn übernehmen
    for _ in range(2):
        gut = L0.sum(1) > .006; S = np.zeros((n, 7)); 
        for a in range(3):
            for b in range(3):
                if a != b: v = gut[IX[:, b]]; np.add.at(S, IX[v, a], np.concatenate([L1[IX[v, b]], L0[IX[v, b]], np.ones((v.sum(), 1))], 1))
        f_ = ~gut & (S[:, 6] > 0); L1[f_] = S[f_, :3] / S[f_, 6:]; L0[f_] = S[f_, 3:6] / S[f_, 6:]
    S = np.zeros((n, 7))              # einzelne Ecken im Eigenschatten eines anstoßenden Bauteils nicht ganz absaufen lassen
    for a in range(3):
        for b in range(3):
            if a != b: np.add.at(S, IX[:, a], np.concatenate([L1[IX[:, b]], L0[IX[:, b]], np.ones((len(IX), 1))], 1))
    k_ = np.maximum(S[:, 6:], 1); L1 = np.maximum(L1, S[:, :3] / k_ * .42); L0 = np.maximum(L0, S[:, 3:6] / k_ * .5)
    bo = np.isin(M, [i for i, m_ in enumerate(mats) if m_ in ('boden', 'rasen', 'rasen2', 'glm', 'mem', 'court', 'pave')]); I2 = IX[bo[IX[:, 0]]]              # Bodenplatte, Rasen, Membrandach: Rauschen glätten
    for _ in range(9 if name == 'heinzvonheidenarena' else 4):
        S = np.zeros((n, 7))
        for a in range(3):
            for b in range(3):
                if a != b: np.add.at(S, I2[:, a], np.concatenate([L1[I2[:, b]], L0[I2[:, b]], np.ones((len(I2), 1))], 1))
        k_ = np.maximum(S[:, 6:], 1); g_ = bo & (S[:, 6] > 0); L1[g_] = .4 * L1[g_] + .6 * (S[:, :3] / k_)[g_]; L0[g_] = .4 * L0[g_] + .6 * (S[:, 3:6] / k_)[g_]
    L1, L0 = flicken(P, Nn, L1, L0); L1, L0 = nachbarhaus(P, Nn, np.array(mats)[M], L1, L0) if teile else (L1, L0); return ablegen(locals())
def ablegen(x):
    import lichtkarte as lk, umwelt as um_
    P, Nn, UV, M, Lt, Z, IX, L1, L0, V, mx, my, gx, gy, gr, d, mats, name, n, t0 = (x[k] for k in 'P Nn UV M Lt Z IX L1 L0 V mx my gx gy gr d mats name n t0'.split()); NR, LKU, LKF, karten, glanz = (x[k] for k in 'NR LKU LKF karten glanz'.split()); FI, teile = x['FI'], x['teile']; maxi = 4. if karten else MAXI; um = None
    # ---- ablegen ----
    P = P - [mx, my, 0]; P[:, 1] *= -1; Nn = Nn * [1, -1, 1]
    enc = lambda L: np.round(np.sqrt(np.clip(L, 0, maxi) / maxi) * 255).astype(np.uint8); E1, E0 = enc(L1), enc(L0)
    if LKF.any(): q_ = np.round(LKU[LKF] * 65535).astype(np.int64); E1[LKF] = np.stack([q_[:, 0] >> 8, q_[:, 0] & 255, q_[:, 1] >> 8], 1); E0[LKF] = np.stack([q_[:, 1] & 255, np.full(len(q_), 255), np.zeros(len(q_))], 1)       # Bildkoordinaten statt Farben; die Kennung steht im Material-Byte
    MB = np.stack([M, np.clip(Lt / 2 * 255, 0, 255), Z % 1 * 255], 1).astype(np.uint8); MB[LKF, 0] |= 128
    if karten:        # Umgebung als zweites Netz mit eigenem Maß
        ua = NR == 1; ti = ua[IX[:, 0]]; P2, I2 = P[ua], IX[ti]; w_ = np.cumsum(ua) - 1; lo2 = P2.min(0); sk2 = float((P2.max(0) - lo2).max()); hl = lambda s_, p_, l_, k_, i_: [np.round((p_ - l_) / k_ * 65535).astype(np.uint16).tobytes(), np.round(Nn[s_] * 127).astype(np.int8).tobytes(), UV[s_].astype(np.float16).tobytes(), E1[s_].tobytes(), E0[s_].tobytes(), MB[s_].tobytes(), i_.astype(np.uint32).tobytes()]
        um = {'n': int(ua.sum()), 'i': int(ti.sum() * 3), 'lo': [round(float(v), 3) for v in lo2], 'sk': round(sk2, 4)}; ubuf = hl(ua, P2, lo2, sk2, w_[I2]); fu = FI[ti]; stuecke = [[int(np.searchsorted(fu, a)) * 3, int(np.searchsorted(fu, b)) * 3, round(px, 1), round(py, 1), round(h_, 1), round(r_, 1)] for a, b, px, py, h_, r_ in teile]; na = ~ua; w_ = np.cumsum(na) - 1; IX = w_[IX[~ti]]; P, Nn, UV, E1, E0, MB = (v[na] for v in (P, Nn, UV, E1, E0, MB)); n = len(P)
    lo, hi = P.min(0), P.max(0); sk = float((hi - lo).max()); q16 = np.round((P - lo) / sk * 65535).astype(np.uint16)
    nb = np.round(Nn * 127).astype(np.int8); uvh = UV.astype(np.float16)
    buf = [q16.tobytes(), nb.tobytes(), uvh.tobytes(), E1.tobytes(), E0.tobytes(), MB.tobytes(), IX.astype(np.uint32).tobytes()]
    uhr = [[a_, *[[round(float(q[0]), 3), round(float(-q[1]), 3), round(float(q[2]), 3)] for q in (np.array(c_) - [mx, my, 0], u_, w_)], g_] for a_, c_, u_, w_, g_ in d.get('uhren', [])]                 # Zeiger zeichnet der Betrachter nach der Uhrzeit: Mitte, Richtungen u (rechts), w (oben), Längen
    for it in d['items']:
        for q in it.get('s', []) if it['t'] == 'plane' else []:
            if not q.get('h'): continue
            o_, u_, v_ = (np.array(it[k], float) for k in 'ouv'); p_ = q['s'][0]['p'][0]; nn = np.cross(u_, v_); nn /= np.linalg.norm(nn); c_ = o_ + u_ * p_[0] + v_ * p_[1] - [mx, my, 0] + (nn if nn @ (o_ + u_ * p_[0] + v_ * p_[1] - [mx, my, o_[2]]) > 0 else -nn) * .16; f3 = lambda a: [round(float(a[0]), 3), round(float(-a[1]), 3), round(float(a[2]), 3)]
            uhr.append([q['h'], f3(c_), f3(u_ * q['l']), f3(-v_ * q['l']), 1 if 'au' in q['c'].split() else 0])
    H = V[:, 2]; ks = []
    import licht
    for m in mats: a, b, c_, e = farbe(m); a = licht.FARBE.get(name, {}).get(m, a); sc = SCHICHT.get(m, (0, 1.)); ks.append([m, [round(x, 4) for x in a], b, c_, e, sc[0], sc[1]])
    kopf = {'n': n, 'i': len(IX) * 3, 'lo': [round(float(x), 3) for x in lo], 'sk': round(sk, 4), 'mats': ks, 'boden': [round(gx - mx, 2), round(-(gy - my), 2), round(gr, 2)], 'h': round(float(H.max()), 2), 'bb': [round(float(V[:, 0].max() - mx), 2), round(float(-(V[:, 1].min() - my)), 2), round(float(H.max()), 2)], 'lob': [round(float(V[:, 0].min() - mx), 2), round(float(-(V[:, 1].max() - my)), 2), 0], 'mitte': [round(float((V[:, 0].min() + V[:, 0].max()) / 2 - mx), 2), round(float(-((V[:, 1].min() + V[:, 1].max()) / 2 - my)), 2), round(float((max(0, H.min()) + H.max()) / 2), 2)], 'r': round(float(np.linalg.norm(V.max(0) - V.min(0)) / 2), 2), 'phi': d['phi'], 'uhr': uhr, 'kirche': d.get('kirche', 0), **({'satt': d['satt']} if d.get('satt') else {}), **({'blick': d['blick']} if d.get('blick') is not None else {}), **({'rahmen': rahmen(d)} if d.get('rahmen') else {}), 'maxi': maxi, **({'um': um, 'glanz': [[round(v, 2) for v in (g_[0], -g_[1], *g_[2:])] for g_ in glanz] + (um_.leuchten(P[np.isin(np.array(mats)[MB[:, 0] & 127], ('lant', 'lampe'))]) if teile else []), 'lk': 1, **({'exp': licht.EXP[name]} if name in licht.EXP else {}), **({'teile_um': stuecke, 'weit': 600 if name != 'herrenhausen' else 500} if teile else {}), 'stadt': um_.stadtlichter(name, d)} if karten else {})}
    buf += ubuf if karten else []; z = gzip.compress(b''.join(buf), 9); os.makedirs(WEB + '/pakete', exist_ok=True); json.dump({'kopf': kopf, 'b': base64.b64encode(z).decode(), **({'l': [base64.b64encode(lk.bild(k_, maxi)).decode() for k_ in karten]} if karten else {})}, open(f'{WEB}/pakete/k_{name}.json', 'w'), separators=(',', ':'))
    import sperre; sperre.schreibe(name)
    print('KÖRPER', name, 'Punkte', n, 'Dreiecke', len(IX), 'MB %.2f' % (len(z) * 4 / 3 / 1e6), '%.0f s' % (time.time() - t0), 'Licht max', round(float(L1.max()), 2), 'mittel', L1.mean(0).round(3), L0.mean(0).round(3), flush=True)
if __name__ == '__main__':
    L = sorted(f[:-5] for f in os.listdir(os.path.join(ROOT, 'blender/out'))) if sys.argv[1] == 'alle' else sys.argv[1].split(',')
    for n in L: koerper(n, int(sys.argv[2]) if len(sys.argv) > 2 else 96)
