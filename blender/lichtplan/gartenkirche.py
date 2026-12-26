"""Gartenkirche nach dem Nachtfoto von Nordwesten (Commons: Gartenkirche_church_nocturnal_view_Marienstrasse_Suedstadt_Hannover_Germany.jpg, nur angesehen):
kein Flutlicht; Stein grau im Streulicht der Straße, Hauptportal golden aus zwei Laternen, Schiff- und Treppenhausfenster warm, Turmfenster kühl blau. Süd- und Ostseite: Straßenlicht der Marienstraße, geraten."""
import math
from licht import werkzeug, NAT, HAL, WWS
KONF = {'r': 80, 'boden': 'nass', 'stadt': 150}
AN = (.6, .8, .95)
FARBE = {'glh': (.028, .040, .052), 'dh': (.275, .225, .165), 'sg': (.47, .385, .265), 'sd': (.34, .275, .20), 'sl': (.098, .083, .07), 'blei': (.135, .118, .10), 'hb': (.20, .085, .062)}
EXP = 2.6
KARTE = 1.
def plan(c, d):
    F, reihe = werkzeug(c, d); S, G, L = (1, .76, .52), (1, .66, .28), (1, .84, .64); x0, cy = -23.2, 1.6; cx = -19.15
    # Hauptportal: Laternen an beiden Pfeilern und Licht in der Laibung
    for k in (-1, 1): F('POINT', (x0 - 2.2, cy + k * 2.6, 3.7), None, 210, G, .15)
    F('POINT', (x0 - 1.7, cy, 3.4), None, 150, G, .2)
    for s in (-1, 1): F('POINT', (-21.6, cy + .1 + s * 6.3, 2.3), None, 45, (1, .74, .42), .12)      # kleine Pforten der Treppenhäuser
    # Marienstraße im Süden, Friedhof im Norden und Westen: Laternen in 6 bis 8 m Höhe
    reihe((-20, 10.4), (2, 10.4), (0, 1), 15, 7., 8.5, 3300, S, 8., 110); reihe((2, 13), (18, 13), (0, 1), 14, 7., 9, 3300, S, 8., 110)
    reihe((20, -9.), (-20, -9.), (0, -1), 19, 6., 8.5, 3000, S, 10., 110)
    for a in (-.8, 0., .8): F('SPOT', (17 + 28 * math.cos(a), 1.7 + 28 * math.sin(a), 6.), (18 + 4 * math.cos(a), 1.7 + 5 * math.sin(a), 9), 4200, S, .4, 90)
    for y in (-12, 15): F('SPOT', (-49, y, 5.), (x0, cy + (y - cy) * .12, 13), 7600, S, .5, 62)
    # Turm: Streulicht der Stadt aus der Höhe, Glockengeschoss gut lesbar
    for a in range(4): t = math.pi / 4 + a * math.pi / 2; F('SPOT', (cx + 33 * math.cos(t), cy + 33 * math.sin(t), 14), (cx, cy, 30), 13500, L, .8, 44)
    F('SPOT', (4, cy, 24.5), (cx + 4, cy, 32), 3600, L, .5, 60)
