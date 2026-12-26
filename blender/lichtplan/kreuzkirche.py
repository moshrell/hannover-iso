"""Kreuzkirche: kein Nachtfoto gefunden, Licht zurückhaltend geraten: warmes Flutlicht vom Kirchhof, Turm von den Dächern ringsum, Helm etwas kühler."""
import math
from licht import werkzeug, KUE
KONF = {'r': 80, 'boden': 'nass', 'stadt': 150}
AN = (.50, .74, .92)
FARBE = {'cu': (.30, .57, .44), 'st': (.60, .50, .36), 'rst': (.56, .45, .30), 'dq': (.20, .165, .125)}
EXP = 2.4
KARTE = .9
def plan(c, d):
    F, reihe = werkzeug(c, d); O = (1, .66, .34); x0, y0 = -16.9, 1.8
    reihe((-12, 8.4), (11, 8.4), (0, 1), 12, .8, 9, 3000, O, 6.); reihe((-12, -5), (4, -5), (0, -1), 11, .8, 9, 2600, O, 6.); reihe((5, -10.2), (19, -10.2), (0, -1), 10, .8, 4, 1100, O, 7.)
    for a in (-.9, -.3, .3, .9): F('SPOT', (18 + 21 * math.cos(a), 1.8 + 21 * math.sin(a), .8), (19 + 4 * math.cos(a), 1.8 + 5 * math.sin(a), 8), 3000, O, .4, 80)
    F('SPOT', (14.65, 18, .6), (14.65, 9.9, 2.8), 380, O, .2, 80)      # Duve-Kapelle
    for y in (-9, 1.8, 12.6): F('SPOT', (-38, y, .8), (-21.9, y0 + (y - y0) * .35, 12), 6200, O, .4, 75)
    for s in (-1, 1): F('SPOT', (-19, y0 + s * 21, .8), (-17, y0 + s * 5.6, 14), 5600, O, .4, 75)
    for a in range(4):      # Achteck mit Uhren von den Dächern der Nachbarhäuser
        t = math.pi / 4 + a * math.pi / 2; F('SPOT', (x0 + 34 * math.cos(t), y0 + 34 * math.sin(t), 15), (x0, y0, 32), 26000, O, .8, 34)
    for a in range(4): t = a * math.pi / 2 + .3; F('SPOT', (x0 + 30 * math.cos(t), y0 + 30 * math.sin(t), 24), (x0, y0, 58), 30000, KUE, .6, 46)
    F('POINT', (x0, y0, 46.2), None, 260, O, .25)      # Laterne
