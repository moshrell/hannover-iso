"""Gehrden an die Karte anbauen: data/gehrden.json (Häuser, Straßen, Parks, Wasser, Höhe der Wahrzeichen) und data/gehrden.npz (Gelände über Bezugshöhe, Bäume aus dem Laserscan).
python3 tools/gehrden-daten.py <osm.json.gz aus tools/osm-extract.py, bbox 52.285,9.555,52.335,9.635> <Ordner für Landesdaten>
data/mitte.js bleibt unverändert (gleiche Hausnummern = gleicher Zufall in den schon fertigen Kacheln); bau.mitte() hängt die Daten beim Laden an."""
import json, math, os, shutil, subprocess, sys, tempfile, urllib.request as ur
import numpy as np, rasterio, cv2, shapely, shapely.geometry as sg
from rasterio.warp import transform
from scipy.ndimage import gaussian_filter, maximum_filter, distance_transform_edt
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); osm, lg = os.path.abspath(sys.argv[1]), sys.argv[2]; os.makedirs(lg, exist_ok=True)
KX = math.cos(math.radians(52.3710)) * 111320; AL = -0.2757948; NAMEN = ['gmargarethen', 'gbonifatius', 'gburgbergturm', 'grathaus', 'gmuehle']; BEZUG = 70.; BB = [52.290, 9.560, 52.332, 9.630]
RADIUS = {'gmargarethen': 24, 'gbonifatius': 21, 'gburgbergturm': 17, 'grathaus': 31, 'gmuehle': 10}      # ebene Fläche unter dem Modell
karte = lambda la, lo: ((lo - 9.7375) * KX * math.cos(AL) + (la - 52.3710) * 110540 * math.sin(AL), (lo - 9.7375) * KX * math.sin(AL) - (la - 52.3710) * 110540 * math.cos(AL))
def geo(x, y): c, s = math.cos(AL), math.sin(AL); a, b = x * c + y * s, -x * s + y * c; return 52.3710 - b / 110540, 9.7375 + a / KX
# ---- OSM über prep.py mit eigenem Ausschnitt ----
t = tempfile.mkdtemp(); os.makedirs(t + '/data'); os.makedirs(t + '/landmarks/meta'); shutil.copy(R + '/data/prep.py', t + '/data'); b = json.load(open(R + '/data/bbox.json')); b['all'] = BB; json.dump(b, open(t + '/data/bbox.json', 'w')); [shutil.copy(f'{R}/landmarks/meta/{n}.json', t + '/landmarks/meta') for n in NAMEN]
subprocess.run([sys.executable, 'prep.py', osm, 'g.js'], cwd=t + '/data', check=True); G = json.loads(open(t + '/data/g.js', encoding='utf8').read().split('window.MITTE=')[1].rstrip().rstrip(';'))
M = json.loads(open(R + '/data/mitte.js', encoding='utf8').read().split('window.MITTE=')[1].rstrip().rstrip(';')); LM = {n: json.load(open(f'{R}/blender/out/{n}.json')) for n in NAMEN}
P = lambda b: sg.Polygon(np.array(b[0]).reshape(-1, 2)).buffer(0); alt = [P(b) for b in M['b'] if b[0][0] < -5000 and b[0][1] > 6000]; T = shapely.STRtree(alt)
haus = [b for b in G['b'] if not any(alt[i].intersection(p).area > .3 * p.area for p in [P(b)] for i in T.query(p))]; dt = LM['gburgbergturm']; haus = [b for b in haus if P(b).distance(sg.Point(dt['cx'], dt['cy'] + 8)) > 14]; print('Häuser neu', len(haus), 'von', len(G['b']))
key = lambda l: (round(l[0]), round(l[1]), round(l[-2]), round(l[-1]), len(l)); neu = lambda a, b: [l for l in a if key(l) not in {key(q) for q in b}]
lin = lambda l: sg.LineString(np.array(l).reshape(-1, 2)); nah = lambda l: l[0] < -4500 and l[1] > 5500
alles = shapely.union_all([lin(l).buffer(2.5, quad_segs=2) for k, v in M['rd'].items() if k != 'area' for l in v if nah(l) and len(l) > 3])      # schon vorhandene Straßen nicht doppelt (sonst zwei Laternen nebeneinander)
rd = {k: [l for l in neu(v, M['rd'].get(k, [])) if k == 'area' or len(l) < 4 or lin(l).length < 1 or lin(l).intersection(alles).length < .6 * lin(l).length] for k, v in G['rd'].items()}; print('Straßen', {k: (len(G['rd'][k]), len(v)) for k, v in rd.items()}); aus = {'b': haus, 'rd': rd, 'pk': neu(G['pk'], M['pk']), 'wa': neu(G['wa'], M['wa']), 'lm': {n: {k: d[k] for k in ('phi', 'w', 'd', 'cx', 'cy')} for n, d in LM.items()}}
# ---- Gelände und Bäume (LGLN DGM1/DOM1, Kacheln 1 km) ----
def kacheln(art):
    d = {}
    for f in json.load(ur.urlopen(f'https://{art}.stac.lgln.niedersachsen.de/search?bbox={BB[1]-.01},{BB[0]-.006},{BB[3]+.01},{BB[2]+.006}&limit=100', timeout=60))['features']:
        q = f['id'].split('_'); k = (int(q[2]), int(q[3]))
        if k not in d or f['id'] > d[k][0]: d[k] = (f['id'], next(a['href'] for n, a in f['assets'].items() if n.endswith('-tif')))
    r = {}
    for k, (i, u) in d.items():
        z = f'{lg}/{i}.tif'
        if not os.path.exists(z): ur.urlretrieve(u, z)
        with rasterio.open(z) as s: r[k] = s.read(1).astype(np.float32)
    print(art, len(r), 'Kacheln'); return r
DG, DO = kacheln('dgm'), kacheln('dom'); ex, ny = min(k[0] for k in DG), max(k[1] for k in DG) + 1; W, H = max(k[0] for k in DG) + 1 - ex, ny - min(k[1] for k in DG); A, O = (np.full((H * 1000, W * 1000), np.nan, np.float32) for _ in 'ab')
for S_, Q in ((A, DG), (O, DO)):
    for (e, n), v in Q.items():
        if n < ny - H or n >= ny or e < ex or e >= ex + W: continue
        S_[(ny - n - 1) * 1000:(ny - n) * 1000, (e - ex) * 1000:(e - ex + 1) * 1000] = v[:1000, :1000]
for S_ in (A, O): S_[S_ < -50] = np.nan
fehl = np.isnan(A); print('ohne Höhe %.1f %%' % (fehl.mean() * 100))
if fehl.any(): i = distance_transform_edt(fehl, return_distances=False, return_indices=True); A = A[tuple(i)]
O = np.where(np.isnan(O), A, O); ck = np.maximum(O - A, 0)
ec = [karte(la, lo) for la in (BB[0], BB[2]) for lo in (BB[1], BB[3])]; X0, X1, Y0, Y1 = (int(round(v / 10) * 10) for v in (min(p[0] for p in ec), max(p[0] for p in ec), min(p[1] for p in ec), max(p[1] for p in ec)))
def hol(F, X, Y): la, lo = geo(X, Y); e, n = transform('EPSG:4326', 'EPSG:25832', np.ravel(lo).tolist(), np.ravel(la).tolist()); u = np.array(e, np.float64) - ex * 1000 - .5; v = ny * 1000 - np.array(n, np.float64) - .5; ok = (u > 0) & (v > 0) & (u < F.shape[1] - 1) & (v < F.shape[0] - 1); i, j = np.clip(v.round().astype(int), 0, F.shape[0] - 1), np.clip(u.round().astype(int), 0, F.shape[1] - 1); return F[i, j].reshape(np.shape(X)), ok.reshape(np.shape(X)), i.reshape(np.shape(X)), j.reshape(np.shape(X))
xs, ys = np.arange(X0, X1 + 1, 10.), np.arange(Y0, Y1 + 1, 10.); X, Y = np.meshgrid(xs, ys); Z, ok, _, _ = hol(gaussian_filter(A, 7), X, Y)
la, lo = geo(X, Y); r = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1); s = lambda t: t * t * (3 - 2 * t)
rand = s(r(lo, BB[1], BB[1] + .004)) * s(r(la, BB[0], BB[0] + .0025)) * s(1 - r(la, 52.3225, 52.3275)) * s(1 - r(lo, 9.6085, 9.6165)) * ok; Z = np.maximum(Z - BEZUG, 0) * rand
hoch = {}
for n, d in LM.items():       # unter den Modellen eben, Übergang 22 m
    q = np.hypot(X - d['cx'], Y - d['cy']); 
    if n == 'gburgbergturm': cx, cy = d['cx'] + 0 * 1., d['cy'] + 9.; q = np.hypot(X - cx, Y - cy)      # Turm und Ruine
    h = float(np.median(Z[q < RADIUS[n] * .7])) if n != 'gburgbergturm' else float(Z[q < RADIUS[n]].max()) - 1.; w = s(1 - r(q, RADIUS[n], RADIUS[n] + 22)); Z = Z * (1 - w) + h * w; hoch[n] = round(h, 2)
print('Höhe über Karte', hoch, 'höchster Punkt', round(float(Z.max()), 1)); aus['hoch'] = hoch
# Häuser: Höhe und Dach aus dem Laserscan (in OSM fehlen sie hier fast immer)
def dach(p):
    g = sg.Polygon(np.array(p).reshape(-1, 2)).buffer(0); i_ = g.buffer(-.8)
    if i_.is_empty or g.area < 12: return None
    a, b_, c_, d_ = i_.bounds; X_, Y_ = np.meshgrid(np.arange(a, c_ + .1, .8), np.arange(b_, d_ + .1, .8)); m_ = shapely.contains_xy(i_, X_, Y_)
    if m_.sum() < 6: return None
    v = hol(ck, X_[m_], Y_[m_])[0]; v = v[v > 1.8]
    if len(v) < 5: return None
    f, tr_ = float(np.percentile(v, 93)), float(np.percentile(v, 12)); r_ = g.minimum_rotated_rectangle; c = list(r_.exterior.coords)
    if f > 45 or f < 2.2: return None
    e = [(math.dist(c[k], c[k + 1]), math.atan2(c[k + 1][1] - c[k][1], c[k + 1][0] - c[k][0])) for k in (0, 1)]; (w, th), (d, _) = max(e), min(e)
    if f - tr_ > 1.3 and g.area / r_.area > .72 and 4 < d < 22 and g.area < 900:       # Satteldach; First längs oder quer: was besser zu den Höhen passt
        q = shapely.affinity.rotate(sg.MultiPoint(list(zip(X_[m_], Y_[m_]))), -th, (0, 0), use_radians=True); K = np.array([(p_.x, p_.y) for p_ in q.geoms]); z_ = hol(ck, X_[m_], Y_[m_])[0]; K -= (K.max(0) + K.min(0)) / 2
        laengs = np.corrcoef(np.abs(K[:, 1]), z_)[0, 1] if K[:, 1].std() > .1 else 0; quer = np.corrcoef(np.abs(K[:, 0]), z_)[0, 1] if K[:, 0].std() > .1 else 0
        if quer < laengs - .15: th += math.pi / 2; w, d = d, w
        rh = min(max(1.6, (f - tr_) * 1.25), d * .62); he = max(2.4, f - rh + .3); ce = r_.centroid; return [round(he + rh, 1), [1, round(he, 1), round(rh, 1), round(ce.x, 1), round(ce.y, 1), round(th, 4), round(w, 1), round(d, 1)]]
    return [round(max(2.6, float(np.median(v))), 1), None]
import shapely.affinity
z1 = 0
for b in haus:
    q = dach(b[0])
    if q: b[1] = q[0]; b[3:] = [q[1]] if q[1] else []; z1 += 1
alt_ = {}
for i, b in enumerate(M['b']):       # Häuser am Ostrand Gehrdens stehen schon in mitte.js: nur Höhe und Dach überschreiben
    if b[0][0] < -5000 and b[0][1] > 6000:
        la_, lo_ = geo(b[0][0], b[0][1])
        if lo_ < 9.6165 and la_ < 52.326: q = dach(b[0]); q and alt_.update({i: q})
aus['ueber'] = alt_
def kappen(P_, h_, rf):       # kleine Bauten unter Baumkronen: Höhe nach Grundfläche begrenzen
    A_ = P([P_]).area; m_ = 3.4 if A_ < 30 else 5. if A_ < 65 else 9.5 if A_ < 110 else 12.5 if A_ < 170 else 99
    return (h_, rf) if h_ <= m_ * 1.12 else (m_, [rf[0], round(m_ - min(rf[2], m_ * .4), 1), round(min(rf[2], m_ * .4), 1), *rf[3:]] if rf else None)
for b in haus: h_, rf = kappen(b[0], b[1], b[3] if len(b) > 3 else None); b[1] = h_; b[3:] = [rf] if rf else []
for i in alt_: alt_[i] = list(kappen(M['b'][i][0], *alt_[i]))
print('Höhen aus dem Scan', z1, 'von', len(haus), '+', len(alt_), 'ältere; mit Satteldach', sum(len(b) > 3 for b in haus), 'Median', np.median([b[1] for b in haus]))
# Bäume: Gipfel im Kronenmodell, mindestens 5 m, Abstand etwa 7 m, nicht auf Häusern
c = gaussian_filter(ck, 1.); g = (maximum_filter(c, 7) == c) & (c > 5) & (c < 42); vi, vj = np.nonzero(g); lo_, la_ = transform('EPSG:25832', 'EPSG:4326', (vj + .5 + ex * 1000).tolist(), (ny * 1000 - vi - .5).tolist()); q = np.array([karte(a, b) for a, b in zip(la_, lo_)]); h = c[vi, vj]
dr = (q[:, 0] > X0) & (q[:, 0] < X1) & (q[:, 1] > Y0) & (q[:, 1] < Y1) & (np.array(lo_) < 9.6155) & (np.array(la_) < 52.3275); q, h = q[dr], h[dr]
hs = [P(b).buffer(1.2) for b in G['b']] + alt + [sg.Point(d['cx'], d['cy']).buffer(RADIUS[n] * .8) for n, d in LM.items()]; TT = shapely.STRtree(hs); tr = np.unique(TT.query(shapely.points(q), predicate='within')[0]); m = np.ones(len(q), bool); m[tr] = False; q, h = q[m], h[m]; print('Bäume', len(q))
np.savez_compressed(R + '/data/gehrden.npz', z=np.round(Z * 20).astype(np.uint16), o=np.array([X0, Y0, 10]), t=np.round(q * 10).astype(np.int32), h=np.round(h * 5).astype(np.uint8)); json.dump(aus, open(R + '/data/gehrden.json', 'w'), separators=(',', ':'))
print({f: os.path.getsize(f'{R}/data/{f}') // 1024 for f in ('gehrden.npz', 'gehrden.json')}, 'KB'); im = cv2.applyColorMap(np.clip(Z * 2.8, 0, 255).astype(np.uint8), cv2.COLORMAP_TURBO)
for x, y in q[::3]: cv2.circle(im, (int((x - X0) / 10), int((y - Y0) / 10)), 0, (0, 90, 0), -1)
for b in haus: cv2.circle(im, (int((b[0][0] - X0) / 10), int((b[0][1] - Y0) / 10)), 0, (255, 255, 255), -1)
for d in LM.values(): cv2.circle(im, (int((d['cx'] - X0) / 10), int((d['cy'] - Y0) / 10)), 5, (255, 0, 255), 2)
cv2.imwrite('/tmp/g/gel.png', cv2.resize(im, None, fx=2, fy=2, interpolation=0))
