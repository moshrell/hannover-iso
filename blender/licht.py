"""Lichtplan einzelner Gebäude nach Nachtfotos (statt anstrahlen() aus bau.py): lichter(name)(coll, d); welt(s) = blaue Stunde. Farben: Natrium warm, Halogen, Metalldampf kühl."""
import math, numpy as np
from bau import lampe
NAT, HAL, KUE, GRN, BER = (1, .58, .22), (1, .69, .37), (.90, 1., .86), (1, .93, .50), (1, .50, .10)
def rathaus(c, d):
    W = lambda x, y, z: (d['cx'] + x, d['cy'] + y, z); F = lambda typ, p, q, w, f, g=1., k=60: lampe(c, typ, W(*p), W(*q) if q else None, w, f, g, k)
    # Fassaden: Strahler im Rasen, unten hell, nach oben auslaufend
    for x in (-60, -48, -36, -25, 25, 36, 48, 60): F('SPOT', (x, 33.5 + 19, 1.), (x, 31, 12), 11000, HAL, .5, 95)               # Süd
    for x in (-15.5, -5.3, 5.3, 15.5): F('SPOT', (x, 60, 1.4), (x, 41, 13), 3000, HAL, .5, 90)
    for x in np.arange(-60, 61, 12): F('SPOT', (x, -33.4 - 19, 1.), (x, -33, 12), 11000, HAL, .5, 95)                          # Nord
    for s in (-1, 1):
        for y in (-26, -13, 0, 13, 26): F('SPOT', (s * 84, y, 1.), (s * 65, y, 12), 11000, HAL, .5, 95)                         # Ost und West
    for x in (-10.9, -.3, 10.3):                  # Loggien des Festsaals: Leuchten hinter der Brüstung
        for k in (-1.9, 1.9): F('SPOT', (x + k, 43.4, 7.8), (x + k * .4, 38.5, 13.5), 620, GRN, .15, 120)
        F('POINT', (x, 40.2, 5.2), None, 130, GRN, .3)
    # Kuppelbau: kühle Strahler auf den Dächern ringsum, unten auf den Schaft, oben auf die Kuppel
    for a in range(8):
        t = math.pi / 8 + a * math.pi / 4; F('SPOT', (27 * math.cos(t), 25 * math.sin(t), 32.5), (3 * math.cos(t), 3 * math.sin(t), 48), 13000, KUE, .8, 70); F('SPOT', (31 * math.cos(t), 29 * math.sin(t), 33), (0, 0, 66), 62000, KUE, .8, 34)
    for a in range(4): t = math.pi / 4 + a * math.pi / 2; F('SPOT', (9 * math.cos(t), 9 * math.sin(t), 69), (0, 0, 82), 2600, HAL, .3, 60)
    F('POINT', (0, 0, 80.5), None, 900, BER, .3)
    # Ecktürme: Fernstrahler auf Schaft und Haube, Leuchten am Umgang; Dächer daneben im Orange der Natriumlampen
    for s in (-1, 1):
        F('SPOT', (s * 41, 78, 6), (s * 41, 31, 38), 52000, HAL, 1., 32); F('SPOT', (s * 41, -5, 33), (s * 41, 31, 44), 9000, HAL, .6, 40); F('SPOT', (s * 74, 40, 24), (s * 41, 31, 42), 9000, HAL, .6, 40)
        F('SPOT', (s * 34., 33.5, 38.8), (s * 22, 27, 27), 9500, NAT, .3, 125); F('SPOT', (s * 48, 30, 37), (s * 57, 22, 25), 6500, NAT, .3, 125)
def lichter(name): return {'neuesRathaus': rathaus}.get(name)
FARBE = {'neuesRathaus': {'cu': (.32, .60, .46), 'st': (.60, .445, .275), 'sg': (.66, .47, .26), 'dh': (.42, .31, .185), 'tl': (.46, .115, .045)}}       # nur im Betrachter: Kupfer und Ziegel wirken im kühlen und im orangen Licht heller
def himmel(z):       # Farbe nach Höhe z = sin(Winkel): oben tiefblau, zum Horizont heller und violetter; dieselben Werte in dreid.js (himmel)
    q = max(0., min(1., z / .9)) ** .55; a, b = np.array((.070, .096, .240)), np.array((.012, .044, .225)); return a + (b - a) * q
def welt(s):
    nt = s.world.node_tree; n, l = nt.nodes, nt.links; g = n.new('ShaderNodeNewGeometry'); sp = n.new('ShaderNodeSeparateXYZ'); tc = n.new('ShaderNodeTexCoord'); l.new(tc.outputs['Generated'], sp.inputs[0]); r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    for i, z in enumerate((0., .06, .15, .3, .55, 1.)): q = e[0] if i == 0 else e[1] if i == 5 else e.new(z); q.position = z; q.color = (*himmel(z), 1)
    l.new(sp.outputs[2], r.inputs[0]); l.new(r.outputs[0], n['Background'].inputs[0]); gt = n.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = -.05; l.new(sp.outputs[2], gt.inputs[0]); l.new(gt.outputs[0], n['Background'].inputs[1])      # unter dem Horizont schwarz: sonst leuchtet der Himmel von unten in das hohle Haus
