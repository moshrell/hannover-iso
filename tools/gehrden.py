"""Gehrden: Lage, Achse und Umriss der Wahrzeichen aus der OSM-API → blender/out/<name>.json (ohne data/mitte.js anzufassen; das macht am Ende der Einbau in die Karte).
python3 tools/gehrden.py <karte.json der OSM-API, bbox 9.580,52.305,9.612,52.318> [name …]"""
import json, math, os, sys
import shapely.geometry as sg, shapely.affinity as sa
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); KX = math.cos(math.radians(52.3710)) * 111320; AL = -0.2757948
# name: (OSM-Weg, Winkel der Längsachse gegen Ost in Grad, gegen den Uhrzeigersinn)
G = {'gmargarethen': (262843619, 5.2), 'gbonifatius': (262843621, None), 'gburgbergturm': (229798634, None), 'grathaus': (268069126, None), 'gmuehle': (310132137, None)}
E = json.load(open(sys.argv[1]))['elements']; N = {e['id']: e for e in E if e['type'] == 'node'}; W = {e['id']: e for e in E if e['type'] == 'way'}
def karte(p): x, y = (p['lon'] - 9.7375) * KX, -(p['lat'] - 52.3710) * 110540; return x * math.cos(AL) - y * math.sin(AL), x * math.sin(AL) + y * math.cos(AL)
os.makedirs(R + '/blender/out', exist_ok=True)
for n in sys.argv[2:] or G:
    w, a = G[n]; P = sg.Polygon([karte(N[i]) for i in W[w]['nodes']]).buffer(0)
    if a is None: c = list(P.minimum_rotated_rectangle.exterior.coords); L, phi = max((math.dist(p, q), math.atan2(q[1] - p[1], q[0] - p[0])) for p, q in zip(c, c[1:])); phi = (phi + math.pi / 2) % math.pi - math.pi / 2
    else: phi = AL - math.radians(a)
    q = sa.rotate(P, -phi, (0, 0), use_radians=True); b = q.bounds; u, v = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2; k = {'cx': round(u * math.cos(phi) - v * math.sin(phi), 1), 'cy': round(u * math.sin(phi) + v * math.cos(phi), 1), 'w': round(b[2] - b[0], 1), 'd': round(b[3] - b[1], 1), 'phi': round(phi, 4)}
    json.dump({'name': n, **k, 'h': 20, 'items': []}, open(f'{R}/blender/out/{n}.json', 'w')); print(n, k, 'Achse gegen Ost %.1f°' % math.degrees(AL - phi)); print('  ', [(round(x - u, 1), round(y - v, 1)) for x, y in q.exterior.coords[:-1]])
