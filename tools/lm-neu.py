"""Neues 3D-Wahrzeichen ohne gezeichnetes Modul anlegen: Lage, Achse und Maße aus dem OSM-Umriss → data/mitte.js (lm) und blender/out/<name>.json.
python3 tools/lm-neu.py name=w123[,w456][@Winkel in Grad] …     (OSM-Wege; Mitte = Mitte des gedrehten Rechtecks)"""
import json, gzip, math, sys, os
import shapely.geometry as sg, shapely.affinity as sa
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); KX = math.cos(math.radians(52.3710)) * 111320; AL = -0.2757948
W = {e['id']: e for e in json.load(gzip.open(R + '/data/osm.json.gz'))['elements'] if e['type'] == 'way' and 'geometry' in e}
f = R + '/data/mitte.js'; t = open(f, encoding='utf8').read(); i = t.index('window.MITTE=') + 13; D = json.loads(t[i:].rstrip().rstrip(';'))
def karte(p): x, y = (p['lon'] - 9.7375) * KX, -(p['lat'] - 52.3710) * 110540; return x * math.cos(AL) - y * math.sin(AL), x * math.sin(AL) + y * math.cos(AL)
for a in sys.argv[1:]:
    n, r = a.split('='); r, _, w = r.partition('@'); G = sg.MultiPolygon([sg.Polygon([karte(p) for p in W[int(k[1:])]['geometry']]).buffer(0) for k in r.split(',')]); m = G.minimum_rotated_rectangle; c = list(m.exterior.coords)[:4]
    e = max(((math.dist(c[k], c[(k + 1) % 4]), math.atan2(c[(k + 1) % 4][1] - c[k][1], c[(k + 1) % 4][0] - c[k][0])) for k in range(4)))
    phi = math.radians(float(w)) if w else (e[1] + math.pi / 2) % math.pi - math.pi / 2; q = sa.rotate(G, -phi, (0, 0), use_radians=True).bounds; u, v = (q[0] + q[2]) / 2, (q[1] + q[3]) / 2; cx, cy = u * math.cos(phi) - v * math.sin(phi), u * math.sin(phi) + v * math.cos(phi)
    D['lm'][n] = {'cx': round(cx, 1), 'cy': round(cy, 1), 'w': round(q[2] - q[0], 1), 'd': round(q[3] - q[1], 1), 'phi': round(phi, 4)}; g = f'{R}/blender/out/{n}.json'
    json.dump({'name': n, **D['lm'][n], 'h': 20, 'items': []}, open(g, 'w')); print(n, D['lm'][n])
    L = sa.translate(sa.rotate(G, -phi, (0, 0), use_radians=True), -u, -v); print('  Umriss lokal:', [[(round(x, 1), round(y, 1)) for x, y in p.exterior.coords[:-1]] for p in L.geoms])
open(f, 'w', encoding='utf8').write(t[:i] + json.dumps(D, separators=(',', ':')) + ';\n')
