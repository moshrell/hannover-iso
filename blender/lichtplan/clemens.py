# St. Clemens nach Nachtfotos (Commons, "Basilica St Clemens Clemensstrasse Calenberger Neustadt Hannover Germany 01–03"): Orange und Sandstein warm angestrahlt, Tambour hell pfirsichfarben, Kupferkuppel blass, Fenster dunkel
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math
KONF = {'r': 88, 'boden': 'nass', 'stadt': 170}
AN = (.93, .985, .998)
FARBE = {'plg': (.72, .55, .36), 'or': (.70, .345, .15), 'cu': (.36, .60, .47)}
EXP = None
KARTE = .9
def plan(c, d):
    F, reihe = werkzeug(c, d); W = (1, .64, .25)
    # Flutlicht vom Platz auf die Eingangsseite, seitlich versetzt, damit die Pilaster Schatten werfen
    for y in (-15, 15): F('SPOT', (43, y, 5.5), (20, y * .22, 9), 11500, W, .4, 62)
    F('SPOT', (47, 0, 5.5), (20.4, 0, 15), 15000, W, .4, 60)
    for s in (-1, 1):
        F('SPOT', (37, s * 27, 5.5), (17, s * 8.5, 9.5), 10500, W, .4, 60)
        reihe((-15, s * 15.5), (12, s * 13), (0, s), 13, 1., 9.5, 5600, W, 8.5, 82)
    for y in (-11, 0, 11): F('SPOT', (-35, y, .8), (-18.5, y, 11.5), 4600, W, .4, 66)
    # Tambour und Kuppel von den Dächern
    for k in range(8):
        t = math.pi / 8 + k * math.pi / 4; x, y = -1.1 + 19 * math.cos(t), 19 * math.sin(t); F('SPOT', (x, y, 22.5), (-1.1 + 6 * math.cos(t), 6 * math.sin(t), 28.5), 1250, (1, .70, .38), .5, 75)
    for a in range(4):
        t = math.pi / 4 + a * math.pi / 2; F('SPOT', (-1.1 + 38 * math.cos(t), 38 * math.sin(t), 22), (-1.1, 0, 37), 56000, (1, .90, .68), .8, 32); F('SPOT', (-1.1 + 26 * math.cos(t), 26 * math.sin(t), 30), (-1.1, 0, 44.5), 8500, (1, .86, .64), .4, 26)
    # Glockengeschosse
    for s in (-1, 1): F('SPOT', (-32, s * 26, 9), (-13, s * 11, 25), 8500, W, .5, 40); F('SPOT', (4, s * 30, 9), (-12, s * 12, 25), 8500, W, .5, 40)
    F('SPOT', (22.7, 0, 1.3), (20, 0, 5.5), 170, (1, .74, .42), .15, 120)
