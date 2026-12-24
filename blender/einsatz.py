"""Gehrden in die fertige Karte einsetzen, ohne Hannover neu zu rechnen: python3 blender/einsatz.py <offen|rendern <4|5|1> [n Stücke]|bauen <Ordner karte-3d der Website>>
Rohkacheln landen wie sonst in blender/roh. „bauen“ schreibt nur die Kacheln von Gehrden nach t/; die Kacheln von Hannover bleiben Byte für Byte gleich."""
import sys, os, json, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import karte as k, bau, numpy as np, cv2, math
from shapely.geometry import box
S, T = k.S, k.T; ZONE = k.quad(k.BB['extra'][-1]); NEU = [n for n in k.LB if n in bau.gehrden()['hoch']]; EINS = [(0, 4), (1, 4), (0, 5), (1, 5)]
def plan(li):
    if li == 1: return EINS
    U = T / S[li]; G = ZONE.buffer(20) if li == 4 else k.so.unary_union([box(b[0] - 14, b[1] - 14, b[2] + 14, b[3] + 14) for b in (k.LB[n] for n in NEU)]); a, b, c, d = G.bounds
    return [(x, y) for x in range(int(a // U), int(c // U) + 1) for y in range(int(b // U), int(d // U) + 1) if G.intersects(box(x * U, y * U, (x + 1) * U, (y + 1) * U))]
if __name__ == '__main__':
    k.plan = plan; was = sys.argv[1]; fehlt = lambda li: sum(not os.path.exists(f'{k.ROH}/{li}/{x}_{y}.webp') for x, y in plan(li))
    if was == 'offen': print({li: (fehlt(li), len(plan(li))) for li in (4, 5, 1)}, NEU)
    elif was == 'rendern': li = int(sys.argv[2]); k.lauf(li, {4: 9, 5: 9, 1: 6}[li], int(sys.argv[3]) if len(sys.argv) > 3 else 2)
