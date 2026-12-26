"""St. Bonifatius: kein Nachtfoto gefunden, Licht geraten und zurückhaltend: Schauseite und Turm warm vom Vorgarten, Kupferhaube kühler, Glaswände der Erweiterung leuchten von innen."""
import math
from licht import werkzeug, HAL, KUE
KONF = {'r': 60, 'boden': 'nass', 'stadt': 140}
AN = (.45, .8, .95)
FARBE = {'cu': (.30, .57, .46), 'tl': (.50, .155, .065), 'dq': (.25, .195, .135), 'patd': (.13, .20, .175)}
EXP = 2.3
KARTE = .9
def plan(c, d):
    F, reihe = werkzeug(c, d); O = (1, .70, .40); m = -.95; cx, cy = -12.55, -8.25
    for y in (-6, 5): F('SPOT', (-31, m + y, .8), (-15.1, m + y * .3, 8.5), 5200, O, .4, 62)       # Schauseite
    F('SPOT', (-23, m, .6), (-17.2, m, 2.6), 420, O, .25, 80); F('POINT', (-16.75, m, 2.6), None, 40, (1, .76, .46), .12)
    F('SPOT', (-31, -13, .8), (-14.9, cy, 10), 4600, O, .4, 52); F('SPOT', (cx + 1, -26, .8), (cx, -10.6, 10), 4600, O, .4, 58); F('SPOT', (-25, -18, .6), (-14.5, -10.2, 2.5), 1500, O, .4, 75)       # Turm Nord und Ost, Sockel
    for x, y in ((-36, -20), (-6, -32), (12, -22), (-24, 16)): F('SPOT', (x, y, 9), (cx, cy, 20.5), 11500, HAL if y < 0 else KUE, .6, 26)       # Haube
    reihe((-9, -6.85), (1.5, -6.85), (0, -1), 9, .6, 5, 900, O, 5, 66); reihe((-14, 4.95), (-7, 4.95), (0, 1), 9, .6, 5, 850, O, 5, 66)
    reihe((-5, 10.6), (6, 9.8), (0, 1), 8, .6, 3, 520, O, 5, 66); reihe((3, -8.6), (11, -8.6), (0, -1), 9, .6, 4, 800, O, 5, 66); reihe((7, 6.65), (11, 6.65), (0, 1), 10, .6, 4, 700, O, 5, 66)
    for y in (-7, 5): F('SPOT', (27, y, .6), (15.5, y * .5, 4.5), 1300, O, .4, 62)
