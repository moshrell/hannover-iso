"""Blender-Szene der Hannover-Karte: Wahrzeichen aus blender/out/*.json (export.mjs), Umgebung aus data/mitte.js.
Koordinaten: Karte (x Ost', y Süd', z) → Blender (x, −y, z). Kamera = exakt die Projektion der Karte (Bild-x = (x−y)·cos30, Bild-y = (x+y)/2 − z)."""
import bpy, json, math, os, random, sys, time
import numpy as np
import shapely, shapely.geometry as sg, shapely.ops as so
import mapbox_earcut as earcut
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
C30 = math.cos(math.pi / 6)
CAM = np.array([1, 1, 1]) / math.sqrt(3)          # Richtung zur Kamera (Kartenkoordinaten)

# ---------------------------------------------------------------- Netz-Sammler
class Netz:
    def __init__(s, name): s.name, s.v, s.f, s.m, s.uv, s.lit, s.sm, s.mats, s.z, s.zz = name, [], [], [], [], [], [], {}, [], 0.
    def mat(s, n): return s.mats.setdefault(n, len(s.mats))
    def face(s, pts, mat, uv=None, lit=0., smooth=False):
        i = len(s.v); s.v.extend(pts); s.f.append(range(i, i + len(pts))); s.m.append(s.mat(mat)); s.uv.extend(uv if uv is not None else [(0., 0.)] * len(pts)); s.lit.append(lit); s.sm.append(smooth); s.z.append(s.zz)
    def grid(s, V, F, mat, UV, lit=0., smooth=False):       # gemeinsame Ecken (glatte Schattierung)
        i = len(s.v); s.v.extend(V); k = s.mat(mat)
        for f in F: s.f.append([i + a for a in f]); s.m.append(k); s.uv.extend([UV[a] for a in f]); s.lit.append(lit); s.sm.append(smooth); s.z.append(s.zz)
    def build(s, coll):
        if not s.f: return None
        if s.name in ('boden', 'staemme'): anheben(s)
        me = bpy.data.meshes.new(s.name); V = np.array(s.v, dtype=np.float32).reshape(-1, 3); V[:, 1] *= -1
        ln = np.fromiter((len(f) for f in s.f), dtype=np.int32); idx = np.fromiter((a for f in s.f for a in f), dtype=np.int32, count=int(ln.sum()))
        me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(len(idx)); me.loops.foreach_set('vertex_index', idx)
        me.polygons.add(len(ln)); me.polygons.foreach_set('loop_start', np.concatenate([[0], np.cumsum(ln)[:-1]]).astype(np.int32)); me.polygons.foreach_set('loop_total', ln)
        for n in s.mats: me.materials.append(material(n))
        me.polygons.foreach_set('material_index', np.array(s.m, dtype=np.int32)); me.polygons.foreach_set('use_smooth', np.array(s.sm, dtype=bool))
        me.uv_layers.new(name='UV').data.foreach_set('uv', np.array(s.uv, dtype=np.float32).ravel())
        a = me.attributes.new('lit', 'FLOAT', 'FACE'); a.data.foreach_set('value', np.array(s.lit, dtype=np.float32))
        a = me.attributes.new('zuf', 'FLOAT', 'FACE'); a.data.foreach_set('value', np.array(s.z, dtype=np.float32))
        me.update(calc_edges=True); me.validate(); o = bpy.data.objects.new(s.name, me); coll.objects.link(o); return o

# ---------------------------------------------------------------- Gelände (nur Gehrden: data/gehrden.npz, sonst überall 0; mit GEBIET=marienburg stattdessen data/marienburg.*)
_ge = None
def gehrden():
    global _ge
    if _ge is None:
        f = os.path.join(ROOT, 'data', os.environ.get('GEBIET', 'gehrden') + '.json')
        if not os.path.exists(f): _ge = {}
        else: q = np.load(f[:-4] + 'npz'); _ge = {**json.load(open(f)), 'z': q['z'].astype(np.float32) / 20, 'o': q['o'], 't': q['t'] / 10, 'h': q['h'] / 5}
        if _ge: freie_sicht(_ge)
    return _ge
def freie_sicht(g):        # Bäume, die im Bild vor einem Wahrzeichen stehen, weglassen (sonst verschwinden Turm und Mühle im Wald)
    try: K = json.load(open(os.path.join(ROOT, 'blender/box.json')))['box']
    except Exception: return
    x, y = g['t'].T; h = g['h']; z = gelaende(x, y); u, oben, unten = (x - y) * C30, (x + y) / 2 - z - h, (x + y) / 2 - z; weg = np.zeros(len(x), bool)
    for n, l in g['lm'].items():
        if n not in K: continue
        a, b, c, d = K[n]; r = 4 + h * .1; weg |= (u > a - r) & (u < c + r) & (x + y > l['cx'] + l['cy'] - 12) & (oben < d - 2) & (unten > b); weg |= (np.hypot(x - l['cx'], y - l['cy']) < max(l['w'], l['d']) / 2 + 7)
    g['t'], g['h'] = g['t'][~weg], h[~weg]; print('freie Sicht: Bäume weg', int(weg.sum()))
def gelaende(x, y):        # Höhe über der Karte in m (bilinear)
    g = gehrden(); x, y = np.asarray(x, float), np.asarray(y, float)
    if not g: return np.zeros(x.shape)
    z, (x0, y0, s) = g['z'], g['o']; u, v = (x - x0) / s, (y - y0) / s; h, w = z.shape; ok = (u > 0) & (v > 0) & (u < w - 1.001) & (v < h - 1.001); u, v = np.where(ok, u, 0), np.where(ok, v, 0); i, j = v.astype(int), u.astype(int); a, b = v - i, u - j
    return np.where(ok, (z[i, j] * (1 - b) + z[i, j + 1] * b) * (1 - a) + (z[i + 1, j] * (1 - b) + z[i + 1, j + 1] * b) * a, 0)
def hoch(n): return gehrden().get('hoch', {}).get(n, 0.)          # Fußhöhe eines Wahrzeichens
def anheben(s):            # Boden, Straßen, Laternen, Autos dem Gelände folgen lassen; große Flächen vorher teilen
    g = gehrden()
    if not g or not s.v: return
    V = np.array(s.v, float); x0, y0, q = g['o']; hh, ww = g['z'].shape; A, B, C, D = x0, y0, x0 + ww * q, y0 + hh * q
    if V[:, 0].max() < A or V[:, 0].min() > C or V[:, 1].max() < B or V[:, 1].min() > D: return
    if s.name == 'boden':
        mx = (24. if KLEIN else 12.) ** 2; nv, nf, nm, nuv, nl, ns, nz = [], [], [], [], [], [], []; off = 0; hmax = g['z']; zell = maxhoehe()
        for f, m, l, sm, zz in zip(s.f, s.m, s.lit, s.sm, s.z):
            P = V[list(f)]; U = np.array(s.uv[off:off + len(f)], float); off += len(f); T = [(P[[0, i, i + 1]], U[[0, i, i + 1]]) for i in range(1, len(P) - 1)] if zell(P) and len(P) > 3 and ((P.max(0) - P.min(0))[:2] ** 2).sum() > mx else [(P, U)]
            while T:
                p, u = T.pop(); e = [((p[k] - p[(k + 1) % 3])[:2] ** 2).sum() for k in range(3)] if len(p) == 3 else [0]
                if len(p) == 3 and max(e) > mx and zell(p): k = int(np.argmax(e)); a, b, c = k, (k + 1) % 3, (k + 2) % 3; mp, mu = (p[a] + p[b]) / 2, (u[a] + u[b]) / 2; T.append((np.array([p[a], mp, p[c]]), np.array([u[a], mu, u[c]]))); T.append((np.array([mp, p[b], p[c]]), np.array([mu, u[b], u[c]]))); continue
                i = len(nv); nv.extend(map(tuple, p)); nf.append(range(i, i + len(p))); nm.append(m); nuv.extend(map(tuple, u)); nl.append(l); ns.append(sm); nz.append(zz)
        s.v, s.f, s.m, s.uv, s.lit, s.sm, s.z = nv, nf, nm, nuv, nl, ns, nz; V = np.array(nv, float)
    h = gelaende(V[:, 0], V[:, 1]); flach = V[:, 2] < .35; V[:, 2] = np.where(h > .05, np.where(flach, V[:, 2] * (1 + 7 * np.minimum(h, 1)), V[:, 2]) + h, V[:, 2]); s.v = [tuple(p) for p in V]
_mh = None
def maxhoehe():            # schneller Test: liegt im Rechteck einer Fläche Gelände über 5 cm? (Summentafel)
    global _mh
    if _mh is None: _mh = np.pad((gehrden()['z'] > .05).astype(np.int32).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    S_ = _mh; x0, y0, q = gehrden()['o']; hh, ww = gehrden()['z'].shape
    def f(P):
        a, b = int(max(0, min(ww, (P[:, 0].min() - x0) // q))), int(max(0, min(ww, (P[:, 0].max() - x0) // q + 2))); c, d = int(max(0, min(hh, (P[:, 1].min() - y0) // q))), int(max(0, min(hh, (P[:, 1].max() - y0) // q + 2))); return b > a and d > c and S_[d, b] - S_[c, b] - S_[d, a] + S_[c, a] > 0
    return f
# ---------------------------------------------------------------- Materialien
_M = {}
def nodes(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes.get('Principled BSDF'); return m, nt, b
def N(nt, t, **k):
    n = nt.nodes.new(t)
    for a, v in k.items():
        if a[0] == '_': n.inputs[a[1:].replace('_', ' ')].default_value = v
        else: setattr(n, a, v)
    return n
def math_(nt, op, a, b=None, c=None, clamp=False):
    n = nt.nodes.new('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: nt.links.new(v, n.inputs[i])
    return n.outputs[0]
def mix(nt, f, a, b):
    n = nt.nodes.new('ShaderNodeMix'); n.data_type = 'RGBA'; L = nt.links
    for k, v in ((0, f), (6, a), (7, b)):
        if isinstance(v, (tuple, list)): n.inputs[k].default_value = (*v, 1) if len(v) == 3 else v
        elif isinstance(v, (int, float)): n.inputs[k].default_value = v
        else: L.new(v, n.inputs[k])
    return n.outputs[2]
# Schalter Nacht ↔ Abendlicht: ein Wert für alle Materialien (Datenblock-Eigenschaft der Szene)
def abend(nt):
    n = N(nt, 'ShaderNodeAttribute', attribute_type='VIEW_LAYER', attribute_name='abend'); return n.outputs['Fac']
SOLID = {   # Grundfarbe, Rauheit, Fleckigkeit, Relief: Quaderbreite, -höhe, Stärke
    'st': ((.50, .405, .285), .85, .45, 1.15, .46, .25), 'rs': ((.30, .245, .185), .9, .55, .8, .36, .5), 'bk': ((.36, .125, .070), .85, .35, .5, .16, .12),
    'gb': ((.56, .33, .145), .82, .35, .5, .16, .12), 'kl': ((.13, .055, .045), .6, .4, .5, .16, .15), 'pl': ((.62, .555, .435), .85, .25, 0, 0, 0),
    'kc': ((.40, .385, .355), .85, .45, 2.6, 2.6, .06), 'iron': ((.045, .10, .08), .45, .3, 0, 0, 0), 'brz': ((.10, .13, .09), .4, .5, 0, 0, 0), 'brr': ((.10, .122, .10), .38, .3, 0, 0, 0),
    'cu': ((.155, .335, .265), .6, .5, 0, 0, 0), 'sl': ((.075, .09, .11), .42, .35, .5, .3, .12), 'hb': ((.17, .105, .072), .7, .4, .32, .3, .25),
    'tl': ((.40, .092, .040), .72, .42, .30, .36, .45), 'grf': ((.055, .10, .035), .95, .6, 0, 0, 0), 'tm': ((.045, .05, .056), .35, .2, 0, 0, 0),
    'rf': ((.075, .083, .092), .75, .3, 0, 0, 0), 'pln': ((.80, .79, .75), .3, .08, 0, 0, 0), 'ter': ((.12, .13, .115), .9, .3, 0, 0, 0), 'pave': ((.115, .112, .105), .55, .3, .9, .9, .1),
    'auto1': ((.30, .30, .31), .25, 0, 0, 0, 0), 'auto2': ((.03, .035, .045), .25, 0, 0, 0, 0), 'auto3': ((.16, .02, .02), .25, 0, 0, 0, 0), 'dark': ((.012, .012, .014), .5, 0, 0, 0, 0), 'court': ((.03, .03, .03), .8, 0, 0, 0, 0), 'gold': ((.80, .52, .12), .3, .1, 0, 0, 0), 'ink': ((.05, .02, .015), .7, 0, 0, 0, 0),
    'gt': ((.060, .064, .068), .9, .35, 0, 0, 0), 'gr': ((.20, .062, .036), .8, .4, .30, .36, .3), 'schotter': ((.105, .085, .070), .95, .35, 0, 0, 0), 'schiene': ((.34, .33, .33), .3, .1, 0, 0, 0), 'zug1': ((.45, .03, .025), .35, .1, 0, 0, 0), 'zug2': ((.62, .62, .60), .35, .1, 0, 0, 0), 'zugd': ((.17, .175, .18), .6, .2, 0, 0, 0), 'rasen': ((.035, .11, .025), .95, .15, 0, 0, 0), 'rasen2': ((.055, .15, .035), .95, .15, 0, 0, 0), 'gras': ((.030, .052, .022), .95, .6, 0, 0, 0), 'boden': ((.050, .052, .050), .75, .45, 0, 0, 0),
    'baum': ((.032, .050, .022), .95, .5, 0, 0, 0), 'stamm': ((.06, .045, .03), .95, .3, 0, 0, 0), 'apron': ((.085, .088, .088), .7, .35, 6, 6, .05),
    'oc': ((.60, .415, .20), .85, .3, 0, 0, 0), 'sg': ((.56, .44, .27), .85, .45, 1.15, .46, .25), 'dq': ((.205, .155, .105), .9, .6, .8, .36, .5), 'dh': ((.36, .285, .19), .9, .5, .8, .36, .4), 'kb': ((.155, .075, .050), .5, .4, 0, 0, 0),
    'ws': ((.72, .70, .64), .5, .05, 0, 0, 0), 'be': ((.55, .55, .53), .8, .35, 2.6, 2.6, .06), 'sf': ((.060, .064, .074), .55, .3, .5, .3, .12), 'gelb': ((.62, .36, .04), .6, .1, 0, 0, 0), 'rot': ((.42, .045, .045), .6, .1, 0, 0, 0), 'blau': ((.16, .28, .50), .6, .1, 0, 0, 0), 'rosa': ((.55, .36, .40), .6, .1, 0, 0, 0), 'holz': ((.10, .050, .026), .6, .3, 0, 0, 0), 'blei': ((.16, .17, .18), .5, .3, 0, 0, 0),
    'rk': ((.30, .125, .085), .85, .45, 0, 0, 0), 'uhrg': ((.06, .15, .12), .5, .2, 0, 0, 0), 'or': ((.64, .40, .215), .85, .25, 0, 0, 0), 'rz': ((.50, .20, .11), .85, .25, 0, 0, 0), 'glh': ((.05, .085, .10), .12, .1, 0, 0, 0), 'sb': ((.47, .375, .275), .88, .3, 0, 0, 0), 'sd': ((.36, .27, .19), .9, .3, 0, 0, 0), 'kbr': ((.155, .095, .065), .5, .4, 0, 0, 0), 'mos': ((.34, .25, .12), .6, .7, 0, 0, 0), 'mil': ((.74, .78, .80), .35, .05, 0, 0, 0), 'gru': ((.12, .30, .27), .5, .1, 0, 0, 0), 'pls': ((.60, .52, .38), .85, .3, 1.15, .46, .1), 'rst': ((.47, .385, .265), .92, .6, .8, .36, .5), 'stm': ((.47, .385, .265), .92, .6, .8, .36, .5), 'zi': ((.24, .075, .045), .72, .42, .30, .36, .45), 'patd': ((.10, .16, .14), .6, .4, 0, 0, 0), 'plg': ((.66, .57, .38), .85, .2, 0, 0, 0), 'plo': ((.62, .39, .145), .85, .2, 0, 0, 0), 'bkb': ((.088, .047, .038), .88, .4, .5, .16, .12), 'gls1': ((.055, .10, .15), .12, .15, 0, 0, 0), 'gls2': ((.10, .16, .21), .12, .15, 0, 0, 0), 'gbh': ((.60, .37, .17), .82, .3, .5, .16, .12), 'gr2': ((.32, .20, .16), .5, .3, 0, 0, 0), 'brd': ((.035, .04, .04), .35, .3, 0, 0, 0), 'glg': ((.04, .13, .09), .15, .1, 0, 0, 0), 'sgr': ((.02, .22, .09), .5, .15, 0, 0, 0), 'sg2': ((.03, .30, .12), .5, .15, 0, 0, 0), 'sgd': ((.015, .10, .05), .5, .15, 0, 0, 0), 'scw': ((.03, .035, .04), .5, .15, 0, 0, 0), 'mem': ((.62, .63, .62), .5, .12, 0, 0, 0), 'glm': ((.20, .27, .33), .25, .1, 0, 0, 0), 'mag': ((.42, .012, .12), .45, .1, 0, 0, 0), 'gus': ((.018, .062, .055), .38, .2, 0, 0, 0), 'rz2': ((.34, .20, .13), .92, .5, .8, .36, .4), 'sof': ((.62, .53, .42), .6, .1, 0, 0, 0), 'bru': ((.035, .13, .27), .35, .1, 0, 0, 0), 'bru2': ((.22, .30, .36), .35, .1, 0, 0, 0), 'glb2': ((.045, .075, .10), .25, .1, 0, 0, 0), 'glf': ((.14, .19, .22), .18, .2, 0, 0, 0), 'fli': ((.13, .185, .205), .35, .3, .5, .25, .1), 'zugs': ((.34, .36, .38), .4, .2, 0, 0, 0), 'kup': ((.115, .165, .145), .55, .45, 0, 0, 0), 'bkd': ((.24, .085, .05), .88, .3, 0, 0, 0), 'hs': ((.42, .34, .235), .92, .55, .8, .36, .5), 'uhrd': ((.022, .020, .020), .4, 0, 0, 0, 0), 'hrw': ((.74, .675, .53), .85, .12, 0, 0, 0), 'kie': ((.255, .225, .175), .95, .3, 0, 0, 0), 'hrd': ((.50, .44, .335), .9, .1, 0, 0, 0), 'zwk': ((.66, .64, .58), .8, .1, 0, 0, 0), 'zrk': ((.42, .24, .16), .9, .2, 0, 0, 0), 'zgb': ((.52, .33, .19), .85, .35, .5, .16, .12), 'zgr': ((.40, .115, .055), .85, .35, .5, .16, .12), 'eds': ((.42, .43, .44), .28, .22, 0, 0, 0), 'btb': ((.02, .10, .33), .35, .15, 0, 0, 0), 'kst': ((.66, .61, .51), .9, .5, .8, .36, .5), 'rss': ((.40, .185, .125), .88, .35, .8, .36, .3),
    'pfa': ((.40, .092, .040), .72, .42, .20, .34, .55), 'bre': ((.165, .052, .027), .55, .25, 0, 0, 0), 'brs': ((.085, .030, .018), .55, .25, 0, 0, 0),      # Hohlpfannen; Türbretter und dunkles Schnitzwerk
    'fin-a': ((.05, .16, .36), .35, 0, 0, 0, 0), 'fin-b': ((.04, .08, .25), .35, 0, 0, 0, 0), 'fin-c': ((.08, .42, .72), .35, 0, 0, 0, 0), 'fin-d': ((.05, .32, .2), .35, 0, 0, 0, 0), 'fin-r': ((.6, .06, .04), .35, 0, 0, 0, 0)}
EMIT = {'wsl': ((.12, .36, .42), .55), 'wsg': ((.62, .36, .11), .6), 'dbt': ((.35, .03, .06), 2.), 'glk': ((.35, .62, .75), .8), 'dbr': ((1, .02, .02), 3.), 'lgr': ((.12, .9, .12), 2.6), 'lbl': ((.01, .05, 1), 2.6), 'lcy': ((.02, .42, 1), 2.6), 'lge': ((1, .48, .01), 2.6), 'lpi': ((1, .04, .42), 2.6), 'clock': ((1, .84, .58), 1.1), 'ltr': ((1, .62, .18), 3.), 'neon': ((.35, .92, 1), 7.), 'spot': ((1, .84, .55), 22.), 'lampe': ((1, .74, .38), 26.), 'nav-r': ((1, .08, .05), 25.), 'nav-g': ((.1, 1, .35), 18.), 'lant': ((1, .74, .38), 2.3), 'scheinw': ((1, .95, .85), 14.), 'rueckl': ((1, .04, .02), 9.), 'blau': ((.12, .3, 1), 25.), 'rwb': ((1, .92, .75), 22.)}
def material(n):
    if n in _M: return _M[n]
    if n.startswith('hex:'): SOLID.setdefault(n, (tuple((int(n[4 + i * 2:6 + i * 2], 16) / 255) ** 2.2 for i in range(3)), .6, .1, 0, 0, 0))
    m, nt, b = nodes(n); L = nt.links; I = b.inputs; _M[n] = m
    if n in SOLID:
        col, ro, fl, bw, bh, st = SOLID[n]; geo = N(nt, 'ShaderNodeNewGeometry')
        n1 = N(nt, 'ShaderNodeTexNoise', _Scale=.16, _Detail=5., _Roughness=.65); n2 = N(nt, 'ShaderNodeTexNoise', _Scale=1.7, _Detail=3.)
        L.new(geo.outputs['Position'], n1.inputs['Vector']); L.new(geo.outputs['Position'], n2.inputs['Vector'])
        dark = tuple(c * (1 - fl) for c in col); hell = tuple(min(1, c * (1 + fl * .45)) for c in col)
        f = math_(nt, 'ADD', math_(nt, 'MULTIPLY', n1.outputs[0], .72), math_(nt, 'MULTIPLY', n2.outputs[0], .28)); f = math_(nt, 'MULTIPLY_ADD', f, 2.2, -.6, True)
        c = mix(nt, f, dark, hell)
        if n == 'gt':     # Flachdächer: Ton je Haus (Attribut lit)
            at = N(nt, 'ShaderNodeAttribute', attribute_name='lit'); c = mix(nt, at.outputs['Fac'], c, (.150, .145, .135))
        if n == 'cu':     # Patina: helle Schlieren und dunkle Stellen
            w = N(nt, 'ShaderNodeTexNoise', _Scale=.7, _Detail=4.); mp = N(nt, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.6, 1.6, .22); L.new(geo.outputs['Position'], mp.inputs['Vector']); L.new(mp.outputs[0], w.inputs['Vector'])
            c = mix(nt, math_(nt, 'MULTIPLY_ADD', w.outputs[0], 2.4, -.95, True), c, (.30, .47, .38))
        if bw:
            uv = N(nt, 'ShaderNodeUVMap', uv_map='UV'); br = N(nt, 'ShaderNodeTexBrick', _Scale=1., _Mortar_Size=.03 * min(1, bh * 2), _Brick_Width=bw, _Row_Height=bh); br.inputs['Color1'].default_value = (1, 1, 1, 1); br.inputs['Color2'].default_value = (.72, .72, .72, 1); br.inputs['Mortar'].default_value = (.35, .35, .35, 1); L.new(uv.outputs[0], br.inputs['Vector'])
            mu = nt.nodes.new('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs[0].default_value = min(.85, .35 + st); L.new(c, mu.inputs[6]); L.new(br.outputs[0], mu.inputs[7]); c = mu.outputs[2]
            bp = N(nt, 'ShaderNodeBump', _Strength=st, _Distance=.08); L.new(br.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], I['Normal'])
        L.new(c, I['Base Color']); I['Roughness'].default_value = ro
        if n in ('iron', 'gold', 'tm', 'schiene'): I['Metallic'].default_value = .75
        if n in ('pave', 'boden', 'apron'):   # leicht feuchter Boden: Pfützenflecken spiegeln
            L.new(math_(nt, 'MULTIPLY_ADD', n1.outputs[0], 1.9, -.45, True), I['Roughness'])
    elif n in EMIT:
        col, k = EMIT[n]; I['Base Color'].default_value = (*[c * .4 for c in col], 1); I['Emission Color'].default_value = (*col, 1)
        a = abend(nt); base = .25 if n in ('lampe', 'spot') else .0
        L.new(math_(nt, 'MULTIPLY', math_(nt, 'MAXIMUM', a, 1. if n in ('lampe', 'scheinw', 'rueckl', 'nav-r', 'nav-g', 'blau', 'rwb') else base), k), I['Emission Strength'])
    elif n in ('wn', 'glb', 'gl', 'pv'):
        if n == 'pv': I['Base Color'].default_value = (.012, .028, .085, 1); I['Roughness'].default_value = .12; return m
        g = {'wn': (.020, .024, .030), 'glb': (.030, .060, .090), 'gl': (.03, .085, .065)}[n]; I['Base Color'].default_value = (*g, 1); I['Roughness'].default_value = .07 if n == 'wn' else .14; I['Specular IOR Level'].default_value = .7
        if n == 'wn':
            r = N(nt, 'ShaderNodeAttribute', attribute_name='zuf').outputs['Fac']; at = N(nt, 'ShaderNodeAttribute', attribute_name='lit'); uv = N(nt, 'ShaderNodeUVMap', uv_map='UV'); sp = N(nt, 'ShaderNodeSeparateXYZ'); L.new(uv.outputs[0], sp.inputs[0])
            ramp = N(nt, 'ShaderNodeValToRGB'); e = ramp.color_ramp.elements; e[0].color = (1, .50, .17, 1); e[1].color = (1, .80, .50, 1); q = ramp.color_ramp.elements.new(.55); q.color = (1, .62, .27, 1); L.new(r, ramp.inputs[0])
            # Raumlicht: oben heller (Deckenlampe), am Rand etwas dunkler (Vorhang)
            y = sp.outputs[1]; x = sp.outputs[0]; vor = math_(nt, 'SUBTRACT', 1., math_(nt, 'MULTIPLY', math_(nt, 'POWER', math_(nt, 'ABSOLUTE', math_(nt, 'MULTIPLY_ADD', x, 2., -1.)), 5.), .55))
            hel = math_(nt, 'MULTIPLY', math_(nt, 'MULTIPLY_ADD', y, .75, .45), vor); st = math_(nt, 'MULTIPLY', math_(nt, 'MULTIPLY', at.outputs['Fac'], math_(nt, 'MULTIPLY_ADD', r, .7, .65)), hel)
            # Nacht: nur einzelne Fenster an
            a = abend(nt); wach = math_(nt, 'MULTIPLY', math_(nt, 'LESS_THAN', r, .07), .55); L.new(ramp.outputs[0], I['Emission Color']); L.new(math_(nt, 'MULTIPLY', math_(nt, 'MULTIPLY', st, math_(nt, 'MAXIMUM', a, wach)), 1.05), I['Emission Strength'])
        else: I['Emission Color'].default_value = (1, .72, .40, 1); L.new(math_(nt, 'MULTIPLY', abend(nt), .05), I['Emission Strength'])
    elif n.startswith('gw'):          # Grundbebauung: Fensterraster aus den UV (Meter)
        b_ = n == 'gwb'; uv = N(nt, 'ShaderNodeUVMap', uv_map='UV'); sp = N(nt, 'ShaderNodeSeparateXYZ'); L.new(uv.outputs[0], sp.inputs[0]); zuf = N(nt, 'ShaderNodeAttribute', attribute_name='zuf').outputs['Fac']
        U = math_(nt, 'DIVIDE', sp.outputs[0], 2.9); V = math_(nt, 'DIVIDE', sp.outputs[1], 3.3); fu, fv = math_(nt, 'FRACT', U), math_(nt, 'FRACT', V)
        inn = lambda t, lo, hi: math_(nt, 'MULTIPLY', math_(nt, 'GREATER_THAN', t, lo), math_(nt, 'LESS_THAN', t, hi))
        at = N(nt, 'ShaderNodeAttribute', attribute_name='lit'); mask = math_(nt, 'MULTIPLY', math_(nt, 'MULTIPLY', inn(fu, .29, .71), inn(fv, .27, .77)), at.outputs['Fac'])
        cmb = N(nt, 'ShaderNodeCombineXYZ'); L.new(math_(nt, 'FLOOR', U), cmb.inputs[0]); L.new(math_(nt, 'FLOOR', V), cmb.inputs[1]); L.new(math_(nt, 'MULTIPLY', zuf, 97.), cmb.inputs[2]); wn = N(nt, 'ShaderNodeTexWhiteNoise', noise_dimensions='3D'); L.new(cmb.outputs[0], wn.inputs[0]); r = wn.outputs[0]
        ramp = N(nt, 'ShaderNodeValToRGB'); e = ramp.color_ramp.elements; e[0].color = (.115, .105, .092, 1); e[1].color = (.21, .185, .145, 1)
        if b_: e[0].color = (.12, .055, .04, 1); e[1].color = (.20, .10, .065, 1)
        L.new(zuf, ramp.inputs[0]); L.new(mix(nt, mask, ramp.outputs[0], (.012, .014, .018)), I['Base Color']); L.new(math_(nt, 'MULTIPLY_ADD', mask, -.72, .86), I['Roughness'])
        an = math_(nt, 'LESS_THAN', r, .40); r2 = math_(nt, 'FRACT', math_(nt, 'MULTIPLY', r, 37.7)); cr = N(nt, 'ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = (1, .46, .15, 1); e[1].color = (1, .78, .48, 1); L.new(r2, cr.inputs[0]); L.new(cr.outputs[0], I['Emission Color'])
        a = math_(nt, 'MULTIPLY_ADD', abend(nt), .72, .28); L.new(math_(nt, 'MULTIPLY', math_(nt, 'MULTIPLY', math_(nt, 'MULTIPLY', mask, an), math_(nt, 'MULTIPLY_ADD', r2, .50, .16)), a), I['Emission Strength'])
    elif n == 'kegel':              # Lichtkegel der Scheinwerfer auf der Straße
        nt.nodes.remove(b); uv = N(nt, 'ShaderNodeUVMap', uv_map='UV'); sp = N(nt, 'ShaderNodeSeparateXYZ'); L.new(uv.outputs[0], sp.inputs[0]); q = math_(nt, 'MULTIPLY_ADD', sp.outputs[1], 2., -1.)
        k = math_(nt, 'MULTIPLY', math_(nt, 'POWER', math_(nt, 'SUBTRACT', 1., sp.outputs[0]), 1.6), math_(nt, 'SUBTRACT', 1., math_(nt, 'MULTIPLY', q, q)), None, True)
        e = N(nt, 'ShaderNodeEmission'); e.inputs[0].default_value = (1, .90, .72, 1); L.new(math_(nt, 'MULTIPLY', k, .16), e.inputs[1]); tr = N(nt, 'ShaderNodeBsdfTransparent'); ad = N(nt, 'ShaderNodeAddShader'); L.new(e.outputs[0], ad.inputs[0]); L.new(tr.outputs[0], ad.inputs[1]); L.new(ad.outputs[0], nt.nodes['Material Output'].inputs[0])
    elif n == 'schein':             # Lichtfleck der Laterne auf Boden
        nt.nodes.remove(b); uv = N(nt, 'ShaderNodeUVMap', uv_map='UV'); sp = N(nt, 'ShaderNodeSeparateXYZ'); L.new(uv.outputs[0], sp.inputs[0]); q = lambda o: math_(nt, 'POWER', math_(nt, 'MULTIPLY_ADD', o, 2., -1.), 2.)
        d = math_(nt, 'SQRT', math_(nt, 'ADD', math_(nt, 'POWER', math_(nt, 'ABSOLUTE', math_(nt, 'MULTIPLY_ADD', sp.outputs[0], 2., -1.)), 2.), math_(nt, 'POWER', math_(nt, 'ABSOLUTE', math_(nt, 'MULTIPLY_ADD', sp.outputs[1], 2., -1.)), 2.))); k = math_(nt, 'POWER', math_(nt, 'SUBTRACT', 1., d, None, True), 2.1)
        e = N(nt, 'ShaderNodeEmission'); e.inputs[0].default_value = (1, .56, .24, 1); L.new(math_(nt, 'MULTIPLY', k, .085), e.inputs[1]); tr = N(nt, 'ShaderNodeBsdfTransparent'); ad = N(nt, 'ShaderNodeAddShader'); L.new(e.outputs[0], ad.inputs[0]); L.new(tr.outputs[0], ad.inputs[1]); L.new(ad.outputs[0], nt.nodes['Material Output'].inputs[0])
    elif n == 'wasser':
        I['Base Color'].default_value = (.006, .016, .024, 1); I['Roughness'].default_value = .06; geo = N(nt, 'ShaderNodeNewGeometry'); no = N(nt, 'ShaderNodeTexNoise', _Scale=.55, _Detail=3.); L.new(geo.outputs['Position'], no.inputs['Vector']); bp = N(nt, 'ShaderNodeBump', _Strength=.22, _Distance=.25); L.new(no.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], I['Normal'])
    elif n.startswith('rd'):          # Straße mit Laternenkegeln aus den UV (u = Meter entlang, v = −1…1 quer)
        geo = N(nt, 'ShaderNodeNewGeometry'); no = N(nt, 'ShaderNodeTexNoise', _Scale=.13, _Detail=4.); L.new(geo.outputs['Position'], no.inputs['Vector']); I['Base Color'].default_value = (.048, .049, .050, 1) if n != 'rdf' else (.075, .072, .064, 1); L.new(math_(nt, 'MULTIPLY_ADD', no.outputs[0], 1.5, -.28, True), I['Roughness'])
    else: print('Material fehlt', n); I['Base Color'].default_value = (.2, .2, .2, 1)
    return m

# ---------------------------------------------------------------- Klassen der Zeichnung → Material
SKIP = {'wsh', 'wsl', 'ishade', 'plsh', 'flood', 'lamp-w', 'lamp-g', 'lamp-r', 'lgt', 'refl', 'rip', 'tree', 'trunk', 'bush', 'bush-d', 'rlh', 'rl', 'star', 'rh', 'lant-h', 'jet'}
LINE = {'cu-d', 'sl-d', 'tl-d', 'dt', 'gz', 'ink', 'kz', 'kr', 'mul', 'pave-d', 'stl', 'pvl', 'plp', 'ramp', 'pole', 'rail'}
ALIAS = {'clockface': 'clock', 'lamp': 'lampe', 'ltd': 'ltr', 'tmd': 'dark', 'lv': 'dark', 'plw': 'dark', 'gt': 'gt', 'gw': 'pl', 'gr': 'tl', 'road': 'boden', 'area': 'pave', 'park': 'gras', 'water': 'wasser', 'gwin': 'wn'}
LIT = {'hi': 1.9, 'dim': .5, 'off': 0.}
ZEIGER = False   # Zeiger zeichnet karte.js live
LW = 1.          # Linienstärke-Faktor je Gebäude (kleine Bauten feiner)
def klass(c):
    t = c.split(); return (t[0] if t else ''), t[1:]
def lit_of(rest):
    for r in rest:
        if r in LIT: return LIT[r]
    return 1.
def ribbon(net, P, n, w, h, mat, closed=False):
    w *= LW; h *= LW       # Leiste entlang P (3D), Normale n, Breite w, Auftrag h
    P = [np.asarray(p, float) for p in P]; k = len(P)
    for i in range(k if closed else k - 1):
        a, b = P[i], P[(i + 1) % k]; d = b - a; L = np.linalg.norm(d)
        if L < 1e-4: continue
        d /= L; s = np.cross(n, d); l = np.linalg.norm(s)
        if l < 1e-6: continue
        s = s / l * w / 2; o = n * h; e = d * w * .5 * (1 if k > 2 else 0); a1, b1 = a - e, b + e; u = [(0, 0), (L, 0), (L, w), (0, w)]
        t_ = max(1, round(L / FEIN)) if FEIN else 1
        if t_ > 1:
            q = [a1 + (b1 - a1) * j / t_ for j in range(t_ + 1)]
            for a1, b1 in zip(q, q[1:]): net.face([a1 - s + o, b1 - s + o, b1 + s + o, a1 + s + o], mat, u); net.face([a1 - s, b1 - s, b1 - s + o, a1 - s + o], mat, u); net.face([a1 + s + o, b1 + s + o, b1 + s, a1 + s], mat, u)
            continue
        net.face([a1 - s + o, b1 - s + o, b1 + s + o, a1 + s + o], mat, u); net.face([a1 - s, b1 - s, b1 - s + o, a1 - s + o], mat, u); net.face([a1 + s + o, b1 + s + o, b1 + s, a1 + s], mat, u)
FEIN = 0.        # > 0: Flächen in Felder dieser Kantenlänge (m) teilen, damit das eingebrannte Licht je Eckpunkt weich verläuft (koerper.py)
def felder(poly, m=1.):      # m = Meter je Einheit
    if poly.is_empty: return
    st = FEIN / m; a, b, c, d = poly.bounds
    if not FEIN or (c - a <= st * 1.25 and d - b <= st * 1.25): yield from tri(poly); return
    nx, ny = max(1, round((c - a) / st)), max(1, round((d - b) / st)); X, Y = np.linspace(a, c, nx + 1), np.linspace(b, d, ny + 1); B = shapely.box(np.repeat(X[:-1], ny), np.tile(Y[:-1], nx), np.repeat(X[1:], ny), np.tile(Y[1:], nx)); shapely.prepare(poly); inn = shapely.contains(poly, B); sch = shapely.intersects(poly, B) & ~inn
    for g in list(B[inn]) + list(shapely.intersection(poly, B[sch])):
        for V, T, R in tri(g):       # einheitlicher Umlauf
            t = T[0]; k = (V[t[1]][0] - V[t[0]][0]) * (V[t[2]][1] - V[t[0]][1]) - (V[t[1]][1] - V[t[0]][1]) * (V[t[2]][0] - V[t[0]][0]); yield V, ([q[::-1] for q in T] if k < 0 else T), R
def tri(poly):
    if poly.is_empty: return
    for g in (poly.geoms if hasattr(poly, 'geoms') else [poly]):
        if g.geom_type != 'Polygon' or g.area < 1e-5: continue
        rings = [np.array(g.exterior.coords)[:-1]] + [np.array(r.coords)[:-1] for r in g.interiors]; V = np.concatenate(rings).astype(np.float64); ends = np.cumsum([len(r) for r in rings]).astype(np.uint32)
        if len(rings) == 1 and len(V) <= 4 and g.convex_hull.area - g.area < 1e-4: yield V, [list(range(len(V)))], rings; continue
        T = earcut.triangulate_float64(V, ends).reshape(-1, 3); yield V, T.tolist(), rings
def relief(net, at, uvw, P, h0, h1, m, s=1., innen=True, teil=5.):       # Fläche P in Wandkoordinaten als Auftrag von h0 bis h1
    for V, T, _ in felder(P, s * FEIN / teil if FEIN else s):
        for t in T: net.face([at(V[a], h1) for a in t], m, [uvw(V[a]) for a in t])
    for g in (P.geoms if hasattr(P, 'geoms') else [P]):
        if g.geom_type != 'Polygon': continue
        for r in ([g.exterior, *g.interiors] if innen else [g.exterior]):
            q = np.array(r.coords)
            for a, b in zip(q, q[1:]):
                L = math.dist(a, b) * s
                if L < 1e-3: continue
                k = max(1, round(L / teil)) if FEIN else 1
                for j in range(k): c, d = a + (b - a) * j / k, a + (b - a) * (j + 1) / k; net.face([at(c, h0), at(d, h0), at(d, h1), at(c, h1)], m, [uvw(c), uvw(d), uvw(d), uvw(c)])
# Bauteile, die in der Zeichnung nur Linien waren: Gewände, Sohlbänke, profilierte Gesimse, Firste und Traufen (je Gebäude abschaltbar)
BAUTEILE = True
OHNE = {'ihmezentrum', 'nordlb', 'telemax', 'vwtower', 'heinzvonheidenarena', 'heizkraftwerklinden', 'flughafen', 'kroepcke', 'anzeiger', 'nikolaikapelle', 'waterloo', 'beginenturm', 'hcc'}
GEWAENDE = {'st': 'st', 'rs': 'st', 'pl': 'st', 'gb': 'st', 'bk': 'bk', 'sg': 'st', 'oc': 'sg', 'or': 'st', 'sb': 'st', 'hs': 'st', 'plg': 'st', 'gbh': 'st', 'rst': 'st', 'stm': 'st', 'pls': 'st', 'bk': 'bk', 'rz': 'st', 'dq': 'dh', 'dh': 'dh', 'kl': 'kl', 'hrw': 'hrw', 'kst': 'dh', 'zgb': 'zgr', 'zgr': 'zgr'}
AKT = ''
def valid(p):
    try: p = sg.Polygon(p)
    except Exception: return sg.Polygon()
    return p if p.is_valid else p.buffer(0)
def comp(S):          # mehrere geschlossene Züge = gerade/ungerade
    r = sg.Polygon()
    for q in S:
        if len(q['p']) < 3: continue
        p = valid(q['p']); r = p if r.is_empty else r.symmetric_difference(p)
    return r

def deckung(items):         # liegt eine spätere Wand in derselben Ebene, verdeckt sie die frühere: dort wird die frühere ausgeschnitten
    G = {}
    for i, it in enumerate(items):
        if it['t'] != 'plane': continue
        o, u, v = (np.array(it[k], float) for k in 'ouv'); n = np.cross(u, v); l = np.linalg.norm(n)
        if l < 1e-9: continue
        n /= l; it['_n'] = n; it['_d'] = n @ o; G.setdefault(tuple(np.round(n, 2)), []).append(it)
    for L in G.values():
        for a, A in enumerate(L):
            for B in L[a + 1:]:
                if abs(A['_d'] - B['_d']) > .06: continue
                Q = [comp(q['s']) for q in B['s'] if klass(ALIAS.get(klass(q['c'])[0], klass(q['c'])[0]))[0] in SOLID or klass(q['c'])[0] in ('glb', 'gl')]
                Q = [q for q in Q if not q.is_empty]
                if not Q: continue
                o, u, v = (np.array(A[k], float) for k in 'ouv'); uu, vv = u @ u, v @ v; bo, bu, bv = (np.array(B[k], float) for k in 'ouv')
                M = [bu @ u / uu, bv @ u / uu, bu @ v / vv, bv @ v / vv, (bo - o) @ u / uu, (bo - o) @ v / vv]
                from shapely.affinity import affine_transform
                q = affine_transform(so.unary_union(Q), M)
                if q.area > .02: A.setdefault('_cut', []).append(q)
def fenster_umhaengen(items):   # Fenster, die in einer reinen Zeichenebene über einer anderen Wand liegen, gehören in diese Wand (sonst säßen sie hinter ihr)
    from shapely.affinity import affine_transform
    G = {}
    for it in items:
        if it.get('_n') is not None and abs(it['_n'][2]) < .7: G.setdefault(tuple(np.round(it['_n'], 2)), []).append(it)
    for L in G.values():
        for b, B in enumerate(L):
            W = [q for q in B['s'] if klass(q['c'])[0] in ('wn', 'lv')]
            if not W or b == 0: continue
            S = so.unary_union([comp(q['s']) for q in B['s'] if ALIAS.get(klass(q['c'])[0], klass(q['c'])[0]) in SOLID and klass(q['c'])[0] != 'lv'] or [sg.Polygon()])
            for q in W:
                P = comp(q['s'])
                if P.is_empty or S.buffer(.02).contains(P.representative_point()): continue
                for A in reversed(L[:b]):
                    if abs(A['_d'] - B['_d']) > .06: continue
                    o, u, v = (np.array(A[k], float) for k in 'ouv'); uu, vv = u @ u, v @ v; bo, bu, bv = (np.array(B[k], float) for k in 'ouv'); f = lambda p: ((bo + bu * p[0] + bv * p[1] - o) @ u / uu, (bo + bu * p[0] + bv * p[1] - o) @ v / vv)
                    if '_sol' not in A: A['_sol'] = so.unary_union([comp(x['s']) for x in A['s'] if ALIAS.get(klass(x['c'])[0], klass(x['c'])[0]) in SOLID and klass(x['c'])[0] != 'lv'] or [sg.Polygon()])
                    if A['_sol'].contains(sg.Point(*f(P.representative_point().coords[0]))): A['s'].append({'c': q['c'], 's': [{'z': g['z'], 'p': [f(p) for p in g['p']]} for g in q['s']]}); q['c'] = ''; break
def flaeche(net, it):       # Wand-/Deckfläche mit Zeichnung in Wandkoordinaten
    o, u, v = (np.array(it[k], float) for k in 'ouv'); s = np.linalg.norm(u) or 1; n = np.cross(u, v); n /= (np.linalg.norm(n) or 1); up = abs(n[2]) > .7
    at = lambda p, h=0.: o + u * p[0] + v * p[1] + n * h
    uvw = lambda p: (p[0] * s, -p[1] * s + (o[2] if not up else 0))
    sol, win, lin = [], [], []; RAH = {}; cut = so.unary_union(it['_cut']) if it.get('_cut') else None
    for i, q in enumerate(it['s']):
        k, rest = klass(q['c'])
        if k in SKIP or not k: continue
        if q.get('h'):
            if ZEIGER: lin.append((i, 'hand', q))
            continue
        if k in LINE or k == 'hand': lin.append((i, k, q)); continue
        P = comp(q['s'])
        if cut is not None and not P.is_empty: P = P.difference(cut)
        if P.is_empty or P.area * s * s < 4e-4: continue
        if k in ('wn', 'lv', 'gwin'): win.append((i, k, lit_of(rest), P)); RAH[i] = next((t[2:] for t in rest if t.startswith('r:')), None)
        else: sol.append((i, ALIAS.get(k, k), P))
    base = sol[0][1] if sol else 'st'
    h0 = 0. if up or any(klass(q['c'])[0] == 'wsh' for q in it['s']) or it.get('_wand') else .05
    if h0: o = o + n * h0
    if up:      # Dach/Boden: nichts ausschneiden, nur leicht anheben
        h = .02
        for i, m, P in sol:
            for V, T, _ in felder(P, s):
                for t in T: net.face([at(V[a], h) for a in t], m, [uvw(V[a]) for a in t])
            h += .03
        for i, k, l, P in win:
            net.zz = (net.zz * 7.31 + .6180339) % 1
            for V, T, _ in tri(P):
                lo, hi = V.min(0), V.max(0); d = np.maximum(hi - lo, 1e-6)
                for t in T: net.face([at(V[a], h + .05) for a in t], 'wn' if k == 'wn' else 'dark', [tuple((V[a] - lo) / d) for a in t], l * .8)
    else:
        lay = []
        for j, (i, m, P) in enumerate(sol):
            h = 0. if j == 0 else .05 + max([h2 for (_, m2, P2, h2) in lay[1:] if P2.intersects(P) and P2.intersection(P).area > .02], default=0.)
            lay.append((i, m, P, h))
        allw = [(i, P) for i, _, _, P in win]
        tree = shapely.STRtree([P for _, P in allw]) if allw else None
        for i, m, P, h in lay:
            Q = P
            if tree is not None:
                c = [allw[a][1] for a in tree.query(P) if allw[a][0] > i]
                if c: Q = P.difference(so.unary_union(c))
            e = m in EMIT
            if FEIN:
                for V, T, _ in felder(Q, s):
                    for t in T: net.face([at(V[a], h) for a in t], m, [uvw(V[a]) for a in t])
            for V, T, rings in tri(Q):
                if not FEIN:
                    for t in T: net.face([at(V[a], h) for a in t], m, [uvw(V[a]) for a in t])
                if h > 0 and not e:
                    for r in rings:
                        for a in range(len(r)):
                            p, q = r[a], r[(a + 1) % len(r)]; net.face([at(p, 0), at(q, 0), at(q, h), at(p, h)], m, [uvw(p), uvw(q), uvw(q), uvw(p)])
        for i, k, l, P in win:
            for g in (P.geoms if hasattr(P, 'geoms') else [P]):
                if g.geom_type != 'Polygon' or g.area < 1e-5: continue
                lo, hi = np.array(g.bounds[:2]), np.array(g.bounds[2:]); d = np.maximum(hi - lo, 1e-6); w = min(d) * s; dep = min(.36 if k == 'wn' else .5, w * .3)
                m = next((m2 for (i2, m2, P2, h2) in reversed(lay) if i2 < i and P2.buffer(.01).contains(g.representative_point())), base)
                h = next((h2 for (i2, m2, P2, h2) in reversed(lay) if i2 < i and P2.buffer(.01).contains(g.representative_point())), 0.)
                r = np.array(g.exterior.coords)[:-1]; gew = BAUTEILE and AKT not in OHNE and m in GEWAENDE and k == 'wn' and w > .55 and g.area * s * s > .7; h_ = h + .055 if gew else h
                for a in range(len(r)):
                    p, q = r[a], r[(a + 1) % len(r)]; net.face([at(p, h_), at(q, h_), at(q, -dep), at(p, -dep)], m, [uvw(p), uvw(q), uvw(q), uvw(p)])
                net.zz = (net.zz * 7.31 + .6180339 + abs(lo[0]) * .137) % 1
                for V, T, _ in tri(g):
                    for t in T: net.face([at(V[a], -dep) for a in t], 'wn' if k == 'wn' else 'dark', [((V[a][0] - lo[0]) / d[0], 1 - (V[a][1] - lo[1]) / d[1]) for a in t], l)
                if gew:
                    gm = GEWAENDE[m]; b_ = min(.17, w * .14) / s; ring = g.buffer(b_, join_style='mitre').difference(g); relief(net, at, uvw, ring, h, h + .055, gm, s, False)
                    y1 = hi[1]; sb = sg.box(lo[0] - b_ * 1.7, y1, hi[0] + b_ * 1.7, y1 + .13 / s); relief(net, at, uvw, sb, h, h + .17, gm, s, False, 9.)
                if k == 'wn' and w > .5: ribbon(net, [at(p, -dep + .02) for p in r], n, min(.16, w * .12), .05, RAH.get(i) or ('dark' if m in ('kc', 'tm', 'glb') else m), True)
    # Linien = Gesimse, Lisenen, Sprossen
    for i, k, q in lin:
        c = q['c']
        if k == 'hand' and q.get('h'):
            p = q['s'][0]['p'][0]; t = {'h': 10 + 9 / 60, 'm': 9}[q['h']] / (12 if q['h'] == 'h' else 60) * 2 * math.pi; e = [p[0] + q['l'] * math.sin(t), p[1] - q['l'] * math.cos(t)]
            ribbon(net, [at(p, .14), at(e, .14)], n, max(.05, q['l'] * s * (.16 if q['h'] == 'h' else .1)), .05, 'gold' if 'au' in c else 'dark'); continue
        for g in q['s']:
            P = g['p']
            if cut is not None and cut.contains(sg.LineString(P).interpolate(.5, True)): continue
            L = sum(math.dist(P[a], P[a + 1]) for a in range(len(P) - 1)) * s
            if L < .12: continue
            if k == 'mul': ribbon(net, [at(p, -.26) for p in P], n, q.get('b', .11), .06, next((t[2:] for t in c.split() if t.startswith('r:')), None) or 'dark' if any(t.startswith('r:') for t in c.split()) or base in ('kc', 'tm', 'glb', 'kl') else base, g['z']); continue
            if k in ('pave-d', 'stl', 'pvl'): continue
            m = 'gold' if k == 'hand' else 'ink' if k == 'ink' else 'iron' if k in ('gz',) and base in ('iron',) else 'cu' if 'cu-d' in c else 'sl' if 'sl-d' in c else 'tl' if 'tl-d' in c else ('bk' if 'rb' in c.split() else base)
            hor = len(P) == 2 and abs(P[0][1] - P[1][1]) < .02 and (L > 5 or q.get('ges')) and not up
            if m == base: m = next((b2 for i2, b2, _ in reversed(sol) if i2 < i), 'st' if sol else base)
            if m in EMIT or m in ('dark', 'glb', 'gl', 'holz', 'ws'): m = base if it.get('_wand') else 'kc' if m not in ('holz', 'ws') else m
            if hor and BAUTEILE and AKT not in OHNE and m in ('st', 'pl', 'rs', 'bk', 'gb', 'sg', 'oc', 'or', 'sb', 'dq', 'dh', 'kl') and (L > 5 or q.get('ges')):     # Gesims mit Profil: Wulst, Platte, Kehle
                y = P[0][1]; xa, xb = sorted((P[0][0], P[1][0])); gross = 1.5 if y * s < 1.3 else 1.
                for y0, y1, hh in ((-.10, .02, .24), (.02, .11, .17), (.11, .21, .09)): relief(net, at, uvw, sg.box(xa, y + y0 * gross / s, xb, y + y1 * gross / s), 0, hh * gross, m, s, False)
                continue
            ribbon(net, [at(p, .01) for p in P], n, .20 if hor else .13, .13 if hor else .07, m, g['z'])

def loft(net, it):          # Hülle aus Ringen (Flugzeugrumpf, Triebwerk)
    R = it['r']; k = len(R[0]); m = 'pln'; V = [tuple(p) for r in R for p in r]
    net.grid(V, [[j * k + a, j * k + (a + 1) % k, (j + 1) * k + (a + 1) % k, (j + 1) * k + a] for j in range(len(R) - 1) for a in range(k)], m, [(0, 0)] * len(V), 0, True)
    for r in (R[0], R[-1]): net.face([tuple(p) for p in r], m)
def poly3(net, it, k0):     # freie 3D-Flächen und -Linien
    k, rest = klass(it['c'])
    if k in SKIP or not k or (k == 'spot' and len(it['s'][0]['p']) > 12): return
    off = CAM * (.0015 * (k0 % 40) + (1.3 * min(1, LW * 1.5) if it['t'] == 'bill' and k in ('clockface', 'hand') else 0))
    S = it['s']
    if k not in LINE and len(S) == 2 and len(S[0]['p']) == len(S[1]['p']) > 20:      # Dachring aus zwei gleich langen Zügen (der zweite läuft rückwärts): Streifen statt zwei Deckeln
        A, B, m = np.array(S[0]['p'], float), np.array(S[1]['p'][::-1], float), ALIAS.get(k, k); c = len(A)
        for a in range(c): b = (a + 1) % c; net.face([A[a], A[b], B[b], B[a]], m, [(a, 0), (a + 1, 0), (a + 1, 6), (a, 6)])
        return
    if k not in LINE and k not in ('wn', 'gwin') and len(S) > 1:                    # Fläche mit Löchern (Innenhöfe)
        z = S[0]['p'][0][2]
        if all(abs(p[2] - z) < .05 for g in S for p in g['p']):
            G = comp([{'p': [p[:2] for p in g['p']]} for g in S])
            for V, T, _ in felder(G):
                for t in T: net.face([(V[a][0], V[a][1], z) for a in t], ALIAS.get(k, k), [tuple(V[a]) for a in t])
            return
    for g in S:
        P = np.array(g['p'], float)
        if k in LINE:
            if k in ('pave-d', 'stl', 'pvl', 'plp', 'mul'): continue
            m = 'cu' if 'cu-d' in it['c'] else 'sl' if 'sl-d' in it['c'] else 'tl' if 'tl-d' in it['c'] else 'st' if k == 'dt' else 'iron'
            if m == 'tl': continue       # Ziegelreihen macht das Material
            ribbon(net, P + CAM * .03, CAM, .13, .06, m, g['z']); continue
        if len(P) < 3: continue
        n = np.zeros(3)
        for a in range(len(P)): n += np.cross(P[a], P[(a + 1) % len(P)])
        l = np.linalg.norm(n)
        if l < 1e-5: continue
        n /= l
        if n[2] < -1e-6 or (abs(n[2]) < 1e-6 and n @ CAM < 0): n = -n
        e1 = np.cross([0, 0, 1.], n); l = np.linalg.norm(e1); e1 = e1 / l if l > 1e-3 else np.array([1., 0, 0]); e2 = np.cross(n, e1); O = P[0]
        q = np.stack([(P - O) @ e1, (P - O) @ e2], 1); w = k in ('wn', 'gwin'); m = 'wn' if w else ALIAS.get(k, k); G = valid(q)
        gr = m in ('pave', 'apron', 'court', 'gras', 'boden') and abs(n[2]) > .99
        if gr: net.bo = getattr(net, 'bo', 0) + 1; hoehe = .102 + .003 * min(net.bo, 14)       # jede Bodenfläche auf eigener Höhe: gleich hohe Flächen verschatten sich gegenseitig (schwarz)
        for V, T, _ in (tri(G) if w else felder(G)):
            lo, hi = V.min(0), V.max(0); d = np.maximum(hi - lo, 1e-6); z = np.array([0, 0, hoehe]) if gr else off + (CAM * .05 if w else 0)
            for t in T: net.face([O + e1 * V[a][0] + e2 * V[a][1] + z for a in t], m, [tuple((V[a] - lo) / d) if w else (V[a][0], V[a][1]) for a in t], lit_of(rest) if w else 0)

def dreh(net, it):          # Drehkörper
    k, rest = klass(it['cls'])
    if it.get('glow') or not k or k in SKIP: return
    cx, cy = it['c']; pr = it['prof']; m = ALIAS.get(k, k); R = max(r for _, r in pr); seg = 72 if R > 6 else 48 if R > 2 else 24 if R > .6 else 12
    pr = sorted(pr, key=lambda q: 0) ; bands = []; cur = [pr[0]]
    for i in range(1, len(pr)):
        cur.append(pr[i])
        if i < len(pr) - 1:
            a0 = math.atan2(pr[i][1] - pr[i - 1][1], pr[i][0] - pr[i - 1][0]); a1 = math.atan2(pr[i + 1][1] - pr[i][1], pr[i + 1][0] - pr[i][0])
            if abs((a1 - a0 + math.pi) % (2 * math.pi) - math.pi) > .5: bands.append(cur); cur = [pr[i]]
    bands.append(cur)
    if FEIN: bands = [[tuple(np.array(B[j]) + (np.array(B[j + 1]) - np.array(B[j])) * q / k) for j in range(len(B) - 1) for k in [max(1, round(math.dist(B[j], B[j + 1]) / FEIN))] for q in range(k)] + [B[-1]] for B in bands]
    for B in bands:
        V, UV, F = [], [], []; s = 0.
        for j, (z, r) in enumerate(B):
            if j: s += math.dist(B[j], B[j - 1])
            for a in range(seg + 1): t = 2 * math.pi * a / seg; V.append((cx + r * math.cos(t), cy + r * math.sin(t), z)); UV.append((t * R, s + B[0][0]))
        for j in range(len(B) - 1):
            for a in range(seg): i = j * (seg + 1) + a; F.append([i, i + 1, i + seg + 2, i + seg + 1])
        net.grid(V, F, m, UV, 1., True)
    for z, r in (pr[0], pr[-1]):
        if r > .05: net.face([(cx + r * math.cos(2 * math.pi * a / seg), cy + r * math.sin(2 * math.pi * a / seg), z) for a in range(seg)], m, [(0, 0)] * seg)
    for i in range((it.get('ribs') or 0) * 2):
        t = math.pi * (i + .5) / it['ribs']; n = np.array([math.cos(t), math.sin(t), 0]); ribbon(net, [(cx + r * n[0], cy + r * n[1], z) for z, r in pr], n, min(.22, R * .05), min(.14, R * .03), 'st' if m == 'lant' else m)
    for i in (it.get('rings') or []):
        z, r = pr[i]; w = min(.16, R * .05); V = [(z - w, r), (z - w, r + w), (z + w, r + w), (z + w, r)]
        for (z0, r0), (z1, r1) in zip(V, V[1:]):
            net.grid([(cx + rr * math.cos(2 * math.pi * a / seg), cy + rr * math.sin(2 * math.pi * a / seg), zz) for zz, rr in ((z0, r0), (z1, r1)) for a in range(seg + 1)], [[a, a + 1, a + seg + 2, a + seg + 1] for a in range(seg)], 'st' if m == 'lant' else m, [(0, 0)] * (2 * seg + 2), 0, True)

def wahrzeichen(name, coll):
    global LW, AKT
    AKT = name
    if os.path.exists(os.path.join(ROOT, 'blender/modelle', name + '.py')): import modell; return modell.lade(name, coll)
    d = json.load(open(os.path.join(ROOT, 'blender/out', name + '.json'))); LW = max(.08, min(1., max(d['w'], d['d']) / 45))
    if name == 'heinzvonheidenarena':
        pass
    if name == 'heinzvonheidenarena':          # Rasen: in der Zeichnung mit Glas-/Kupferklassen gelöst
        for it in d['items']:
            if it['t'] == 'poly' and it['c'] in ('gl tp', 'cu tp') and max(p[2] for p in it['s'][0]['p']) < 6: it['c'] = 'rasen' if it['c'][0] == 'g' else 'rasen2'
    net = Netz(name); deckung(d['items']); fenster_umhaengen(d['items'])
    for i, it in enumerate(d['items']):
        t = it['t']
        try: flaeche(net, it) if t == 'plane' else dreh(net, it) if t == 'lathe' else loft(net, it) if t == 'loft' else poly3(net, it, i)
        except Exception as e: print('!!', name, i, t, type(e).__name__, str(e)[:120])
    if BAUTEILE and name not in OHNE: firste(net, d['items'])
    try: import zusatz; zusatz.bauen(name, d, net)
    except ImportError: pass
    net.build(coll); return d, net
def firste(net, items):        # Firstziegel und Grate dort, wo zwei Dachflächen aneinanderstoßen; Dachrinne an waagerechten Traufen
    K = {}
    for it in items:
        if it['t'] != 'poly' or klass(it['c'])[0] not in ('tl', 'sl', 'cu', 'hb') or klass(it['c'])[0] in LINE: continue
        m = klass(it['c'])[0]
        for g in it['s']:
            P = np.array(g['p'], float)
            if len(P) < 3: continue
            n = sum(np.cross(P[a] - P[0], P[a + 1] - P[0]) for a in range(1, len(P) - 1)); l = np.linalg.norm(n)
            if l < 2: continue
            n = n / l * (1 if n[2] >= 0 else -1)
            if n[2] < .12 or n[2] > .985: continue
            for a in range(len(P)):
                p, q = P[a], P[(a + 1) % len(P)]
                if math.dist(p, q) < .8: continue
                k = tuple(sorted((tuple(np.round(p, 1)), tuple(np.round(q, 1))))); K.setdefault(k, []).append((p, q, n, m, P))
    for L in K.values():
        p, q, n, m, P = L[0]; h = abs(p[2] - q[2]) < .06
        if len(L) >= 2:
            nn = L[0][2] + L[1][2]; nn /= np.linalg.norm(nn); mid = (p + q) / 2; konvex = (L[1][4].mean(0) - mid) @ L[0][2] < -.02
            if konvex: ribbon(net, [p, q], nn, .34, .11, m)
        elif h and p[2] < P[:, 2].min() + .1 and math.dist(p, q) > 2.5:
            a = np.array([n[0], n[1], 0]); a /= (np.linalg.norm(a) or 1); ribbon(net, [p + a * .02 - [0, 0, .06], q + a * .02 - [0, 0, .06]], a, .16, .17, 'cu' if m in ('tl', 'cu', 'hb') else 'sl')
# ---------------------------------------------------------------- Umgebung aus OSM
_mi = None
LATERNEN = False
def mitte():
    global _mi
    if _mi is None: _mi = json.loads(open(os.path.join(ROOT, 'data/mitte.js'), encoding='utf8').read().split('window.MITTE=')[1].rstrip().rstrip(';')); g = gehrden(); g and gehrden_anhaengen(_mi, g)
    return _mi
def gehrden_anhaengen(D, g):       # hinten anhängen: Nummern der alten Häuser und Straßen bleiben
    for i, (h, rf) in g.get('ueber', {}).items(): b = D['b'][int(i)]; D['b'][int(i)] = [b[0], h, b[2]] + ([rf] if rf else [])
    D['b'] += g['b']; [D['rd'].setdefault(k, []).extend(v) for k, v in g['rd'].items()]; D['pk'] += g['pk']; D['wa'] += g['wa']; D['lm'].update(g['lm'])
KLEIN = False      # ganze Stadt aus der Ferne: ohne Dachaufbauten, Autos, Masten, Stämme, Schienen (alles unter einem Bildpunkt), spart Speicher
BAUMFREI = {'herrenhausen': [(-70, 66, 70, 213), (-38, -84, 38, -42)], 'gartentheater': [(-23, -30, 23, 49)]}
def umgebung(coll, box, frei=()):
    #     # box = (x0, y0, x1, y1) Kartenmeter
    D = mitte(); x0, y0, x1, y1 = box; ins = lambda x, y, r=0: x0 - r < x < x1 + r and y0 - r < y < y1 + r; rnd = random.Random(5)
    net = Netz('haeuser'); nb = 0
    try: WEG = set(json.load(open(os.path.join(ROOT, 'blender/box.json')))['weg'])       # Häuser, die im eigenen Modell stecken
    except Exception: WEG = set()
    for i, b in enumerate(D['b']):
        if i in WEG: continue
        p = np.array(b[0]).reshape(-1, 2)
        if not ins(*p.mean(0), 30): continue
        rnd = random.Random(i * 7919 + 3); net.zz = rnd.random(); nb += 1; v0 = len(net.v); gz = gelaende(p[:, 0], p[:, 1]); h = b[1]; rf = b[3] if len(b) > 3 else None; he = rf[1] if rf else h; ar = np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]); P = p if ar > 0 else p[::-1]; mat = 'gwb' if b[2] == 'b' else 'gw'; k = len(P)
        per = np.concatenate([[0], np.cumsum(np.linalg.norm(np.roll(P, -1, 0) - P, axis=1))]); V, UV, F, ok = [], [], [], he >= 4.5
        for a in range(k):      # Wände mit gemeinsamer Insel (Zufall je Haus)
            L = per[a + 1] - per[a]; m = (L % 2.9) / 2; q = P[(a + 1) % k]; V += [(*P[a], 0), (*q, 0), (*q, he), (*P[a], he)]; o = a * 400.
            UV += [(o - m + 2.9, .55), (o - m + 2.9 + L, .55), (o - m + 2.9 + L, he + .55), (o - m + 2.9, he + .55)]; F.append([4 * a, 4 * a + 1, 4 * a + 2, 4 * a + 3])
        for a, f in enumerate(F): net.face([V[j] for j in f], mat, [UV[j] for j in f], 1. if ok and per[a + 1] - per[a] > 3 else 0.)
        ton = rnd.random() ** 1.6
        if not rf:
            for v, T, _ in tri(valid(P)):
                for t in T: net.face([(v[a][0], v[a][1], h) for a in t], 'gt', None, ton)
            if not KLEIN and ok and ar * .5 * (1 if ar > 0 else -1) > 160 and rnd.random() < .7:       # Dachaufbau
                c = P.mean(0)
                if valid(P).contains(sg.Point(c).buffer(3)): kiste(net, c[0] - 2, c[1] - 1.5, h, 4, 3, 2.2, 'gt')
                if ar * .5 * (1 if ar > 0 else -1) > 500:
                    for _ in range(rnd.randrange(2, 6)):
                        q = P.mean(0) + np.array([rnd.uniform(-14, 14), rnd.uniform(-14, 14)])
                        if valid(P).contains(sg.Point(q).buffer(2.5)): kiste(net, q[0], q[1], h, rnd.uniform(1, 2.6), rnd.uniform(1, 2.6), rnd.uniform(.6, 1.5), 'gt')
            for a in range(k): q = P[(a + 1) % k]; ribbon(net, [(*P[a], h), (*q, h)], np.array([0, 0, 1.]), .5, .35, 'gt') if h > 6 and not KLEIN else None
        else:
            kd, he, rh, cx, cy, th, w, d = rf; co, si = math.cos(th), math.sin(th); pt = lambda u, v, z: (cx + u * co - v * si, cy + u * si + v * co, z); ov = .35; a, c, top = w / 2 + (ov if kd == 2 else 0), d / 2 + ov, he + rh; r = max(0, w / 2 - d / 2) if kd == 2 else w / 2; sl = math.hypot(d / 2, rh)
            g = [pt(-a, -c, he - .1), pt(a, -c, he - .1), pt(a, c, he - .1), pt(-a, c, he - .1)]; r0, r1 = pt(-r, 0, top), pt(r, 0, top)
            net.face([g[0], g[1], r1, r0], 'gr', [(0, 0), (w, 0), (w, sl), (0, sl)]); net.face([g[2], g[3], r0, r1], 'gr', [(0, 0), (w, 0), (w, sl), (0, sl)])
            if kd == 2: net.face([g[1], g[2], r1], 'gr', [(0, 0), (d, 0), (d / 2, sl)]); net.face([g[3], g[0], r0], 'gr', [(0, 0), (d, 0), (d / 2, sl)])
            else: net.face([g[1], g[2], r1], mat, [(0, 0)] * 3); net.face([g[3], g[0], r0], mat, [(0, 0)] * 3)
        if gz.max() > .05: dz, tu = float(gz.mean()), float(gz.min()) - 1.; net.v[v0:] = [(a_, b_, c_ + dz) if c_ > 0 else (a_, b_, tu) for a_, b_, c_ in net.v[v0:]]       # Haus steht waagerecht am Hang, Wände reichen bis in den Boden
    net.build(coll)
    # Boden, Park, Wasser, Straßen
    net = Netz('boden'); net.face([(x0 - 60, y0 - 60, 0), (x1 + 60, y0 - 60, 0), (x1 + 60, y1 + 60, 0), (x0 - 60, y1 + 60, 0)], 'boden')
    B = sg.box(x0 - 40, y0 - 40, x1 + 40, y1 + 40)
    def fl(L, m, z):
        G = []
        for r in L:
            p = np.array(r).reshape(-1, 2)
            if p[:, 0].max() < x0 - 40 or p[:, 0].min() > x1 + 40 or p[:, 1].max() < y0 - 40 or p[:, 1].min() > y1 + 40: continue
            G.append(valid(p).intersection(B))
        U = so.unary_union(G) if G else sg.Polygon()
        for V, T, _ in tri(U):
            for t in T: net.face([(V[a][0], V[a][1], z) for a in t], m, [tuple(V[a]) for a in t])
    fl(D['pk'], 'gras', .03); fl(D['wa'], 'wasser', .045); fl(D['rd'].get('area', []), 'pave', .05); fl(D.get('ap', []), 'apron', .054)
    lam = []; W = {'a': 12, 'b': 9, 'c': 6.5, 'd': 4, 'p': 6, 'f': 1.8}
    for zi, k in enumerate('fdpcba'):
        U = []
        for l in D['rd'].get(k, []):
            p = np.array(l).reshape(-1, 2)
            if len(p) < 2 or p[:, 0].max() < x0 - 30 or p[:, 0].min() > x1 + 30 or p[:, 1].max() < y0 - 30 or p[:, 1].min() > y1 + 30: continue
            t = np.diff(p, axis=0); L = np.linalg.norm(t, axis=1); ok = L > .05
            if not ok.all(): p = np.concatenate([p[:1], p[1:][ok]]); t = np.diff(p, axis=0); L = np.linalg.norm(t, axis=1)
            if len(p) < 2: continue
            t /= L[:, None]; nm = np.stack([-t[:, 1], t[:, 0]], 1); s = np.concatenate([[0], np.cumsum(L)]); w = W[k] / 2; tot = s[-1]; ph = (tot % 30) / 2; U.append(sg.LineString(p).buffer(w, quad_segs=3))
            if k in 'abcp' and not gehrden().get('dunkel'):      # Landstraßen im Wald haben keine Laternen
                u = 15 + ph
                while u < tot:
                    i = min(len(L) - 1, int(np.searchsorted(s, u)) - 1); c = p[i] + t[i] * (u - s[i]); sd = 1 if int(u / 30) % 2 else -1; q = c + nm[i] * (w + .4) * (sd if k != 'a' else 0)
                    if ins(*q): lam.append((q[0], q[1], c[0], c[1]))
                    u += 30
        if U:
            for v, T, _ in tri(so.unary_union(U).intersection(B)):
                for t in T: net.face([(v[a][0], v[a][1], .06 + .008 * zi) for a in t], 'rd' + k)
    for x, y, a, b in lam:
        cx, cy = (x + a) / 2, (y + b) / 2; z = .16 + .02 * ((int(cx * 7) * 31 + int(cy * 7) * 17) % 97) / 97; R = 13.
        net.face([(cx + R * math.cos(q), cy + R * math.sin(q), z) for q in np.linspace(0, 2 * math.pi, 13)[:-1]], 'schein', [(.5 + .5 * math.cos(q), .5 + .5 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 13)[:-1]])
    if LATERNEN and not KLEIN:
        for x, y, a, b in lam: lampe(coll, 'POINT', ((x + a) / 2, (y + b) / 2, 6.8), None, 210, (1, .60, .28), .3, abend_=False)
    for k, ab in (() if KLEIN else (('a', 75), ('b', 130))):         # Autos (Rechtsverkehr), Scheinwerfer und Rücklichter
        for li, l in enumerate(D['rd'].get(k, [])):
            p = np.array(l).reshape(-1, 2)
            if p[:, 0].max() < x0 or p[:, 0].min() > x1 or p[:, 1].max() < y0 or p[:, 1].min() > y1: continue
            r3 = random.Random(li * 31 + ord(k)); t = np.diff(p, axis=0); L = np.linalg.norm(t, axis=1); u = r3.uniform(0, ab * 2)
            for i in range(len(L)):
                while u < L[i]:
                    d = t[i] / L[i]; q = p[i] + d * u; dr = r3.choice((1, -1)); mi = r3.choice(('auto1', 'auto2', 'auto3')); u += r3.uniform(.3, 1.8) * ab
                    if not ins(*q): continue
                    d = d * dr; n_ = np.array([-d[1], d[0]]); c = q + n_ * (2.7 if k == 'a' else 2.)          # y zeigt nach Süden: rechts = (−dy, dx)
                    e = lambda a, b, z: (c[0] + d[0] * a + n_[0] * b, c[1] + d[1] * a + n_[1] * b, z)
                    def qu(a0, a1, b, z0, z1, m):
                        A = [(a0, -b), (a1, -b), (a1, b), (a0, b)]
                        for j in range(4): net.face([e(*A[j], z0), e(*A[(j + 1) % 4], z0), e(*A[(j + 1) % 4], z1), e(*A[j], z1)], m)
                        net.face([e(*a, z1) for a in A], m)
                    m = mi; qu(-2.15, 2.15, .9, .3, .95, m); qu(-1.5, .7, .78, .95, 1.45, 'dark')
                    for b in (-.6, .6): net.face([e(2.17, b - .22, .55), e(2.17, b + .22, .55), e(2.17, b + .22, .85), e(2.17, b - .22, .85)], 'scheinw'); net.face([e(-2.17, b - .24, .6), e(-2.17, b + .24, .6), e(-2.17, b + .24, .85), e(-2.17, b - .24, .85)], 'rueckl')
                    net.face([e(2.4, -1.1, .13), e(2.4, 1.1, .13), e(13, 2.5, .13), e(13, -2.5, .13)], 'kegel', [(0, 0), (0, 1), (1, 1), (1, 0)])
                u -= L[i]
    for x, y, _, _ in ([] if KLEIN else lam):          # Mast und Leuchte
        kiste(net, x - .06, y - .06, 0, .12, .12, 6.2, 'iron'); kiste(net, x - .22, y - .22, 6.2, .44, .44, .35, 'lampe')
    gleise(net, ins, B)
    tw = [np.array(l).reshape(-1, 2) for l in D.get('tw', [])]; tw = [sg.LineString(p).buffer(12, quad_segs=4) for p in tw if len(p) > 1 and p[:, 0].max() > x0 - 40 and p[:, 0].min() < x1 + 40 and p[:, 1].max() > y0 - 40 and p[:, 1].min() < y1 + 40]
    if tw:                     # Rollwege als eine Fläche (Kreuzungen wären sonst doppelt = schwarz)
        for v, T, _ in tri(so.unary_union(tw).intersection(B)):
            for t in T: net.face([(v[a][0], v[a][1], .057) for a in t], 'rdd')
    for xa, ya, xb, yb, w in D.get('rw', []):
        if ins((xa + xb) / 2, (ya + yb) / 2, 3000): band(net, np.array([[xa, ya], [xb, yb]]), w, .06, 'rdd')
    net.build(coll)
    # Bäume: wenige Formen, viele Instanzen
    T = np.array(D['tr']).reshape(-1, 2); T = [t for t in T if ins(*t)]; forms = []
    for n, R in BAUMFREI.items():       # hier stehen im Modell eigene kleine Eiben oder Büsche statt großer Bäume
        l = D['lm'][n]; c_, s_ = math.cos(l['phi']), math.sin(l['phi']); loc = lambda t: ((t[0] - l['cx']) * c_ + (t[1] - l['cy']) * s_, -(t[0] - l['cx']) * s_ + (t[1] - l['cy']) * c_); T = [t for t in T if not any(a < loc(t)[0] < c and b < loc(t)[1] < d for a, b, c, d in R)]
    for f in range(4):
        r = random.Random(f); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1 if KLEIN else 3, radius=1); o = bpy.context.object; me = o.data; bpy.data.objects.remove(o)
        for v in me.vertices: k = 1 + .16 * math.sin(v.co.x * 5 + f) * math.sin(v.co.y * 5 + 2 * f) + .13 * math.sin(v.co.z * 7 + f) + r.uniform(-.10, .10); v.co = (v.co.x * 3.3 * k, v.co.y * 3.3 * k, v.co.z * 3.9 * k + 6.4)
        me.materials.append(material('baum')); me.materials.append(material('stamm')); bm = Netz('st'); forms.append(me)
        for p in me.polygons: p.use_smooth = False
    st = Netz('staemme')
    for x, y in T:
        rnd = random.Random(int(x * 10) * 73856093 ^ int(y * 10) * 19349663); s = rnd.uniform(.75, 1.25); o = bpy.data.objects.new('b', forms[rnd.randrange(4)]); o.location = (x, -y, 0); o.scale = (s, s, s * rnd.uniform(.9, 1.15)); o.rotation_euler = (0, 0, rnd.uniform(0, 6.28)); coll.objects.link(o)
        if not KLEIN: kiste(st, x - .16, y - .16, 0, .32, .32, 4.2 * s, 'stamm')
    g = gehrden()
    if g:                      # Bäume am Gehrdener Berg: Lage und Höhe aus dem Laserscan
        m_ = (g['t'][:, 0] > x0) & (g['t'][:, 0] < x1) & (g['t'][:, 1] > y0) & (g['t'][:, 1] < y1)
        for (x, y), h_, gz in zip(g['t'][m_], g['h'][m_], gelaende(g['t'][m_][:, 0], g['t'][m_][:, 1])):
            rnd = random.Random(int(x * 10) * 73856093 ^ int(y * 10) * 19349663); s = h_ / 10.3; b_ = min(1.45, max(.6, s * .85)) * rnd.uniform(.9, 1.1); o = bpy.data.objects.new('b', forms[rnd.randrange(4)]); o.location = (x, -y, float(gz) - .2); o.scale = (b_, b_, s); o.rotation_euler = (0, 0, rnd.uniform(0, 6.28)); coll.objects.link(o)
            if not KLEIN: kiste(st, x - .2, y - .2, 0, .4, .4, 4.2 * s, 'stamm')
        T = T + [None] * int(m_.sum())
    st.build(coll); print('Umgebung: Häuser', nb, 'Bäume', len(T), 'Laternen', len(lam)); return lam
_gl = None
def gleise(net, ins, B):        # Schotterbett, Schienen, einige Züge mit hellen Fenstern (data/gleise.json)
    global _gl
    if _gl is None: _gl = json.load(open(os.path.join(ROOT, 'data/gleise.json')))
    bett = []; x0, y0, x1, y1 = B.bounds
    for i, voll, l in _gl:
        p = np.array(l).reshape(-1, 2)
        if p[:, 0].max() < x0 or p[:, 0].min() > x1 or p[:, 1].max() < y0 or p[:, 1].min() > y1: continue
        t = np.diff(p, axis=0); L = np.linalg.norm(t, axis=1); ok = L > .05
        if not ok.all(): p = np.concatenate([p[:1], p[1:][ok]]); t = np.diff(p, axis=0); L = np.linalg.norm(t, axis=1)
        if len(p) < 2: continue
        t = t / L[:, None]; nm = np.stack([-t[:, 1], t[:, 0]], 1); nv = np.concatenate([nm[:1], (nm[1:] + nm[:-1]), nm[-1:]]); nv /= np.maximum(np.linalg.norm(nv, axis=1), .4)[:, None]
        if voll: bett.append(sg.LineString(p).buffer(1.9, quad_segs=2, cap_style='flat'))
        for o in (() if KLEIN else (-.75, .75)): band(net, p + nv * o, .24, .24, 'schiene')
        rr = random.Random(i); tot = L.sum(); s = np.concatenate([[0], np.cumsum(L)])
        if voll and tot > 150 and rr.random() < .16:
            n = min(rr.randrange(3, 8), int((tot - 20) // 26)); u = rr.uniform(8, max(9, tot - n * 26 - 6)); rot = rr.random() < .6
            at = lambda q: (lambda j: (p[j] + t[j] * (q - s[j]), t[j]))(min(len(L) - 1, max(0, int(np.searchsorted(s, q)) - 1)))
            for w in range(n):
                a, _ = at(u + w * 26); b, _ = at(u + w * 26 + 25.2); d = b - a; q = np.linalg.norm(d)
                if q < 5 or not ins(*a, 40): continue
                d /= q; m = np.array([-d[1], d[0]]) * 1.45; K = [a - m, b - m, b + m, a + m]; net.zz = .3
                for e in range(4):
                    c, f = K[e], K[(e + 1) % 4]; lang = e in (0, 2)
                    for z0, z1, mt in ((.5, 2.0, 'zug1' if rot else 'zug2'), (2.0, 2.95, 'wn' if lang else 'dark'), (2.95, 3.9, 'zug1' if rot else 'zug2')): net.face([(*c, z0), (*f, z0), (*f, z1), (*c, z1)], mt, [(.5, .5)] * 4, .75)
                net.face([(*k, 3.9) for k in K], 'zugd')
    if bett:
        for v, T, _ in tri(so.unary_union(bett).intersection(B)):
            for t in T: net.face([(v[a][0], v[a][1], .15) for a in t], 'schotter')
def band(net, p, w, z, m):
    t = np.diff(p, axis=0); L = np.linalg.norm(t, axis=1); t = t / np.maximum(L, 1e-6)[:, None]; nm = np.stack([-t[:, 1], t[:, 0]], 1); nv = np.concatenate([nm[:1], (nm[1:] + nm[:-1]), nm[-1:]]); nv /= np.maximum(np.linalg.norm(nv, axis=1), .4)[:, None]
    net.grid([(*(p[i] + nv[i] * w / 2 * q), z) for i in range(len(p)) for q in (-1, 1)], [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(len(p) - 1)], m, [(0, 0)] * (2 * len(p)))
def kiste(net, x, y, z, w, d, h, m):
    a, b, c, e = (x, y), (x + w, y), (x + w, y + d), (x, y + d)
    for p, q in ((a, b), (b, c), (c, e), (e, a)): net.face([(*p, z), (*q, z), (*q, z + h), (*p, z + h)], m)
    net.face([(*p, z + h) for p in (a, b, c, e)], m)

# ---------------------------------------------------------------- Licht
def lampe(coll, typ, pos, ziel=None, watt=100, farbe=(1, .72, .42), groesse=1., kegel=60, abend_=True):
    l = bpy.data.lights.new('l', typ); l.energy = watt; l.color = farbe
    if typ == 'SPOT': l.spot_size = math.radians(kegel); l.spot_blend = .8; l.shadow_soft_size = groesse
    elif typ == 'AREA': l.size = groesse
    elif typ == 'POINT': l.shadow_soft_size = groesse
    o = bpy.data.objects.new('l', l); p = np.array([pos[0], -pos[1], pos[2]]); o.location = p
    if ziel is not None:
        from mathutils import Vector
        o.rotation_euler = (Vector((ziel[0], -ziel[1], ziel[2])) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    coll.objects.link(o); o['abend'] = abend_; o['watt'] = watt; return o
def anstrahlen(coll, d, kraft=1.):
    if d['name'] == 'nikolaikapelle': lampe(coll, 'POINT', (d['cx'] + 3, d['cy'] - .6, 1.6), None, 260, groesse=.4)
    if d['name'] == 'nazarethkirche':           # Turm steht vor hohen Häusern: eigenes Licht, damit er sich abhebt
        c_, s_ = math.cos(d['phi']), math.sin(d['phi']); X, Y = d['cx'] - 19.5 * c_ + 9 * s_, d['cy'] - 19.5 * s_ - 9 * c_
        for a, b in ((26, 10), (8, 27)): lampe(coll, 'SPOT', (X + a, Y + b, 20), (X, Y, 38), 9000, (1, .80, .52), kegel=42, groesse=1.)
    if d['name'] == 'heinzvonheidenarena':      # Flutlicht unter dem Dachrand
        q = [np.array(p) for it in d['items'] if it['t'] == 'poly' and it['c'] == 'gl tp' or it.get('c') == 'rasen' for p in it['s'][0]['p']] or [np.array([d['cx'] + 1.5 * math.cos(d['phi']) - 11.5 * math.sin(d['phi']), d['cy'] + 1.5 * math.sin(d['phi']) + 11.5 * math.cos(d['phi']), 0.])]; c = np.mean(q, 0)
        for a in range(8): w = a * math.pi / 4; lampe(coll, 'SPOT', (c[0] + 46 * math.cos(w), c[1] + 46 * math.sin(w), 21), (c[0] + 8 * math.cos(w), c[1] + 8 * math.sin(w), 0), 9000, (1, .95, .86), kegel=110, groesse=1.)
    if d['name'] == 'heizkraftwerklinden':      # „Drei warme Brüder“: rote Breitseiten, violette Schmalseiten, weißes Licht auf die Schornsteine (wie nachts in echt); Bodenstrahler nur schwach
        c_, s_ = math.cos(d['phi']), math.sin(d['phi']); W_ = lambda x, y, z: (d['cx'] + x * c_ - y * s_, d['cy'] + x * s_ + y * c_, z); ROT, VIO, WEI = (1, .02, .012), (.42, .03, 1), (.86, .93, 1); kraft *= .14
        for i, x in enumerate((-24.3, 11.5, 47.2)):
            for k in (-1, 1):
                for y in (4., 17.): [lampe(coll, 'SPOT', W_(x + k * 17., y, 22.), W_(x + k * 6.7, y, zz), p_, ROT, kegel=kg, groesse=1.) for zz, p_, kg in ((30, 2600, 90), (46, 6500, 60), (62, 11000, 40))]
            lampe(coll, 'SPOT', W_(x, 40., 1.5), W_(x, 26., 26), 30000, VIO, kegel=80, groesse=1.); lampe(coll, 'SPOT', W_(x, 54., 1.5), W_(x, 26., 50), 90000, VIO, kegel=36, groesse=1.); lampe(coll, 'SPOT', W_(x, -18., 25.5), W_(x, -4., 50), 26000, VIO, kegel=85, groesse=1.)
            for a, b in ((5.6, 15.), (-5.6, 15.), (0, -3.2)): lampe(coll, 'SPOT', W_(x + a, b, 67.4), W_(x, 6.8, 88), 9000, WEI, kegel=50, groesse=.5)
    if d['name'] == 'flughafen':
        for e, n in ((-130, 90), (20, 110), (170, 105), (-230, 20), (240, 60)): lampe(coll, 'AREA', (d['cx'] + e, d['cy'] + n + 40, 42), (d['cx'] + e, d['cy'] + n - 20, 0), 26000, (1, .86, .66), 6.)
    #       # Bodenstrahler rund ums Gebäude, dazu Strahler auf die Türme
    base, top, fuss = [], [], 99.
    for it in d['items']:
        if it['t'] == 'plane':
            o = np.array(it['o']); u = np.array(it['u']); v = np.array(it['v'])
            if abs(np.cross(u, v)[2]) > .5: continue
            for q in it['s'][:1]:
                if klass(q['c'])[0] not in ('st', 'rs', 'bk', 'gb', 'kl', 'pl', 'kc', 'tm'): continue
                hh = max(p[1] for g in q['s'] for p in g['p']) - min(p[1] for g in q['s'] for p in g['p'])
                if hh < 3.5: continue
                for g in q['s']:
                    for p in g['p']:
                        P = o + u * p[0] + v * p[1]; (base if P[2] < 5 else top).append(P)
                        fuss = min(fuss, P[2])
        elif it['t'] == 'lathe':
            for z, r in it['prof']:
                if z < 5 and r > 1.5: base += [np.array([it['c'][0] + r * math.cos(a), it['c'][1] + r * math.sin(a), z]) for a in np.linspace(0, 6.28, 13)]; fuss = min(fuss, z)
                else: top.append(np.array([*it['c'], z]))
    if d.get('punkte') is not None: base = [p for p in d['punkte'] if p[2] < 5]; top = [p for p in d['punkte'] if p[2] >= 5]; fuss = 0.
    if len(base) < 3: base = top
    H = sg.MultiPoint([tuple(p[:2]) for p in base]).convex_hull; F = so.unary_union([sg.Point(p[:2]).buffer(2.5) for p in base]).union(H.buffer(.5)) if H.area < 60 else sg.MultiPoint([tuple(p[:2]) for p in base]).buffer(11).buffer(-8)
    hgt = max(p[2] for p in top) if top else 10; n = 0
    for g in (F.geoms if hasattr(F, 'geoms') else [F]):
        if g.is_empty or not hasattr(g, 'exterior') or g.exterior.length < 4: continue
        L = g.exterior; k = max(4, int(L.length / 11)); 
        for i in range(k):
            p = L.interpolate(i / k, True); q = L.interpolate((i / k + .004) % 1, True); t = np.array([q.x - p.x, q.y - p.y]); t /= (np.linalg.norm(t) or 1); nn = np.array([t[1], -t[0]])
            if g.contains(sg.Point(p.x + nn[0], p.y + nn[1])): nn = -nn
            z = min(17, fuss + hgt * .5); a = (p.x + nn[0] * 3.2, p.y + nn[1] * 3.2, max(.4, fuss + .5)); lampe(coll, 'SPOT', a, (p.x - nn[0] * 4, p.y - nn[1] * 4, z * .8), 2300 * kraft * min(1.6, max(.25, z / 9)), kegel=150, groesse=.6); n += 1
    ts = [p for p in top if p[2] > hgt * .62]
    if hgt > 24 and ts:
        c = np.mean(ts, 0)
        for dx, dy, w in ((34, 6, 1.), (6, 36, 1.), (26, 26, .5)): lampe(coll, 'SPOT', (c[0] + dx, c[1] + dy, hgt * .36), (c[0], c[1], hgt * .80), 17000 * kraft * (hgt / 70) ** 1.2 * w, kegel=34, groesse=1.5)
    return n

# ---------------------------------------------------------------- Kamera, Welt, Bild
def szene():
    _M.clear()
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.use_light_tree = True
    c.transparent_max_bounces = 16; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 0; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 12; c.caustics_reflective = c.caustics_refractive = False; c.use_adaptive_sampling = True; c.adaptive_threshold = .03
    s.render.use_persistent_data = True; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.render.image_settings.file_format = 'PNG'; s.render.film_transparent = False; s.view_settings.exposure = .8
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.085, .150, .330, 1); bg.inputs[1].default_value = .62
    l = bpy.data.lights.new('mond', 'SUN'); l.energy = .60; l.color = (.50, .66, 1); l.angle = math.radians(3); o = bpy.data.objects.new('mond', l); o.rotation_euler = (math.radians(48), 0, math.radians(-68)); s.collection.objects.link(o)
    cd = bpy.data.cameras.new('k'); cd.type = 'ORTHO'; cd.clip_end = 20000; k = bpy.data.objects.new('k', cd); s.collection.objects.link(k); s.camera = k
    from mathutils import Vector
    k.rotation_euler = Vector((-1, 1, -1)).to_track_quat('-Z', 'Y').to_euler(); return s
def blick(s, bx, by, bw, bh, ppu):       # Ausschnitt in Bildeinheiten der Karte (links oben bx, by), Pixel je Einheit
    r = s.render; r.resolution_x, r.resolution_y = round(bw * ppu), round(bh * ppu); r.resolution_percentage = 100; cd = s.camera.data; cd.sensor_fit = 'HORIZONTAL'; cd.ortho_scale = bw / 1.2247449
    mx, my = bx + bw / 2, by + bh / 2; a = mx / C30; x, y = (a + 2 * my) / 2, (2 * my - a) / 2; k = 5000 / math.sqrt(3); s.camera.location = (x + k, -(y + k), k)
def modus(s, a):
    s.view_layers[0]['abend'] = float(a); s['abend'] = float(a)
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.get('abend'): o.hide_render = a < .5
def bild(s, f, spp): s.cycles.samples = spp; s.render.filepath = f; t = time.time(); bpy.ops.render.render(write_still=True); print('Bild', f, s.render.resolution_x, s.render.resolution_y, spp, 'spp %.0f s' % (time.time() - t), flush=True)
proj = lambda x, y, z=0: ((x - y) * C30, (x + y) / 2 - z)
