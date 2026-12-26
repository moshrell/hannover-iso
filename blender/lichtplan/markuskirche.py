"""Markuskirche: Nachtfoto der Kirche nicht gefunden. Belegt ist nur das Laternenlicht auf dem Vorplatz (Commons: 2024-12-24_Kinder_nach_dem_Gottesdienst_…, nur angesehen: warme Natriumlaternen, dunkler Park dahinter).
Danach zurückhaltend geraten: Laternen ringsum, Christusmosaik und Portale betont, Turm mild von den Dächern der Nachbarhäuser."""
import math
from licht import werkzeug, NAT, HAL, WWS
KONF = {'r': 85, 'boden': 'nass', 'stadt': 155}
AN = (.6, .8, .95)
FARBE = {'glh': (.028, .040, .052), 'hs': (.27, .225, .16), 'sg': (.45, .36, .235), 'sd': (.46, .375, .26), 'dq': (.12, .095, .07), 'sf': (.105, .09, .076), 'blei': (.135, .118, .10), 'cu': (.27, .50, .41), 'kbr': (.17, .115, .085), 'ws': (.62, .60, .53), 'rk': (.46, .27, .20)}
EXP = 2.55
KARTE = 1.
def plan(c, d):
    F0, _ = werkzeug(c, d); q = math.cos(-math.pi / 4), math.sin(-math.pi / 4); R = lambda p: (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0], p[2])          # Modell ist um 45° gegen die Kartenachse gedreht
    F = lambda typ, p, z, *a: F0(typ, R(p), R(z) if z else None, *a); O, T, M = (1, .62, .28), (1, .74, .44), (1, .80, .54); cx, cy = -1.6, 11.6
    # Süden (Portalseite am Turm)
    for x in (-13, 10): F('SPOT', (x, 27, 5.), (x * .85, 8.4, 8), 4300, O, .4, 95)
    F('SPOT', (cx - 6, 36, 5.), (cx, 16.4, 13), 6800, O, .5, 62); F('SPOT', (cx + 6, 36, 5.), (cx, 16.4, 13), 6800, O, .5, 62)
    F('SPOT', (cx, 21, 1.), (cx, 17, 5.), 420, T, .2, 95); F('SPOT', (cx, 28, 6.), (cx, 17, 1.), 1900, O, .4, 95)
    # Westen: Mosaik und Hauptportal
    for y in (-14, 13): F('SPOT', (-41, y, 5.), (-19, y * .45 - .5, 9), 5200, O, .4, 85)
    F('SPOT', (-30, -.7, 1.), (-19.2, -.7, 10), 2300, M, .3, 48); F('SPOT', (-24.5, -.7, 1.), (-19.4, -.7, 3.2), 260, T, .2, 95); F('POINT', (-17, 7.1, 3.6), None, 90, T, .2)
    # Norden und Osten: Straßenlaternen
    for x in (-13, -1, 11): F('SPOT', (x, -32, 6.), (x, -13.6, 8.5), 4600, O, .4, 85)
    for a in (-.75, 0., .75): F('SPOT', (16 + 27 * math.cos(a), 27 * math.sin(a), 6.), (18 + 3 * math.cos(a), 4 * math.sin(a), 8), 4600, O, .4, 85)
    # Turm: Schaft, Achteck und Uhren, Helm bis zur Spitze lesbar
    F('SPOT', (cx, cy + 34, 15), (cx, cy + 3, 26), 9000, T, .7, 42)
    for k in (-1, 1): F('SPOT', (cx + k * 27, cy + 22, 15), (cx + k * 4, cy + 1.5, 23), 9000, T, .7, 32)      # seitlich versetzt, damit die Giebel dunkel bleiben
    for a in range(4): t = math.pi / 4 + a * math.pi / 2; F('SPOT', (cx + 29 * math.cos(t), cy + 29 * math.sin(t), 22 if math.sin(t) > 0 else 34), (cx, cy, 39 if math.sin(t) > 0 else 40), 14500 if math.sin(t) > 0 else 12000, T, .7, 42 if math.sin(t) > 0 else 32); F('SPOT', (cx + 26 * math.cos(t + .4), cy + 26 * math.sin(t + .4), 32), (cx, cy, 56), 15500, M, .6, 44)
    F('SPOT', (cx, -26, 34), (cx, cy - 4.8, 29.5), 4200, T, .5, 24)      # Plattform von Norden, über den First hinweg
