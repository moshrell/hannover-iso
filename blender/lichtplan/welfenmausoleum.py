"""Welfenmausoleum: kein Nachtfoto gefunden, Licht erfunden: Portikus von innen warm, die Quadermauer in ruhigem Streiflicht, Kupferdach schwach vom Park her; Bogenfenster gedimmt."""
import math
from licht import werkzeug
KONF = {'r': 38, 'boden': 'gras', 'stadt': 90}
AN = (.2, .9, .97)
FARBE = {'sb': (.25, .195, .125), 'pls': (.56, .47, .34), 'hex:c9bda4': (.60, .53, .41), 'cu': (.29, .53, .44), 'patd': (.085, .135, .105)}
EXP = 2.3
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .75, .46); W = (1, .84, .62)
    # Portikus: Leuchten hinter dem Gebälk, Bodenstrahler vor den Säulen, Giebel aus der Allee
    for y in (-2.8, 0, 2.8): F('SPOT', (11.5, y, 5.2), (10.2, y, 1.2), 150, G, .15, 120)
    for y in (-5.6, -2.7, 0, 2.7, 5.6): F('SPOT', (17.6, y, .3), (13, y * .9, 3.6), 420, G, .2, 80)
    F('SPOT', (27, -6, .6), (13, -1.5, 7), 2300, W, .4, 34); F('SPOT', (27, 6, .6), (13, 1.5, 7), 2300, W, .4, 34)
    for s in (-1, 1):
        for x in (-7.6, -3.1, 1.4): F('SPOT', (x, s * 10.6, .3), (x, s * 6.5, 4.5), 640, G, .6, 108)
        F('SPOT', (7.2, s * 9.6, .3), (7.2, s * 4.5, 3.2), 430, G, .25, 100); F('SPOT', (5.6, s * 9.3, .4), (3.4, s * 5.6, 8), 480, G, .25, 70)
        F('SPOT', (-3.1, s * 27, 13), (-3.1, s * 2, 12), 8500, W, .8, 40)
        F('SPOT', (-13.2, s * 8.2, .3), (-9.8, s * 5.2, 4.8), 480, G, .6, 104); F('SPOT', (-15.6, s * 5.4, .3), (-12.2, s * 2.4, 3.6), 420, G, .25, 95)
    F('SPOT', (-18.6, 0, .3), (-13, 0, 4), 480, G, .25, 95); F('SPOT', (-30, 0, 13), (-6, 0, 12), 8500, W, .8, 40); F('SPOT', (25, 0, 14), (-1, 0, 12.2), 7500, W, .8, 36)
