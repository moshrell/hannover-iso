"""Gleise aus dem BBBike-Auszug → data/gleise.json (Kartenmeter): python3 blender/gleise.py Hannover.osm.pbf"""
import osmium, json, math, sys, os
KX = math.cos(math.radians(52.371)) * 111320; A = -.2757948; C, S = math.cos(A), math.sin(A); out = []
class H(osmium.SimpleHandler):
    def way(s, w):
        t = w.tags; r = t.get('railway')
        if r not in ('rail', 'light_rail', 'tram') or t.get('tunnel') in ('yes', 'building_passage') or t.get('layer', '0').startswith('-'): return
        try: P = [((n.location.lon - 9.7375) * KX, -(n.location.lat - 52.371) * 110540) for n in w.nodes if 52.30 < n.location.lat < 52.48 and 9.60 < n.location.lon < 9.92]
        except osmium.InvalidLocationError: return
        if len(P) > 1: out.append([w.id, 1 if r == 'rail' else 0, [round(v, 1) for x, y in P for v in (x * C - y * S, x * S + y * C)]])
h = H(); h.apply_file(sys.argv[1], locations=True); json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data/gleise.json'), 'w'), separators=(',', ':')); print(len(out))
