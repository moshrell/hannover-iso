"""Bethlehemkirche. Kein Nachtfoto gefunden: Licht geraten und zurückhaltend. Belegt ist nur die Leuchte im Bogenfeld des Portals (Tagesfoto 2015, Commons). Sonst: Laternen am Bethlehemplatz von unten, Turm mild bis in die Glockenzone, Helme kühl aus der Ferne, Schiff und Chor dunkler."""
import math
from licht import werkzeug, KUE
KONF = {'r': 80, 'boden': 'nass', 'stadt': 150}
AN = (.40, .72, .92)
FARBE = {'kup': (.245, .30, .185), 'rst': (.45, .355, .225), 'sg': (.53, .405, .235), 'kst': (.50, .46, .385), 'rss': (.33, .135, .09), 'dh': (.33, .27, .19), 'sf': (.085, .068, .052), 'tl': (.33, .085, .042)}
EXP = 2.5
KARTE = .9
def plan(c, d):
    F, reihe = werkzeug(c, d); O = (1, .67, .36); P = (1, .74, .42); x0, cy = -16., .65
    # Westfront vom Platz aus, Portal aus der eigenen Leuchte
    for y in (-13, -4.5, 6, 14.5): F('SPOT', (-47, y, 4.), (-19.4, cy + (y - cy) * .45, 9), 6800, O, .5, 62)
    for y in (-16, 17): F('SPOT', (-60, y, 9), (-19, cy + (y - cy) * .15, 29), 15000, O, .7, 36)
    F('POINT', (-20.35, cy, 6.55), None, 95, P, .1); F('SPOT', (-24.2, cy, .5), (-20.5, cy, 4.2), 420, P, .15, 95)
    for s in (-1, 1): F('SPOT', (-23.4, cy + s * 6.95, .5), (-19.4, cy + s * 6.95, 5.6), 330, P, .15, 85)
    # Turmseiten und Rückseite über dem Dach
    for s in (-1, 1): F('SPOT', (x0, cy + s * 40, 1.), (x0, cy + s * 9.6, 17), 10500, O, .6, 48); F('SPOT', (x0 + 3, cy + s * 42, 12), (x0, cy + s * 6, 32), 9000, O, .6, 30)
    F('SPOT', (4, cy, 24.4), (-12.7, cy, 29.), 5200, O, .5, 82)
    # Helme: kühl und weich, damit die Spitzen lesbar bleiben
    for a in range(4): t = math.pi / 4 + a * math.pi / 2; F('SPOT', (x0 + 46 * math.cos(t), cy + 46 * math.sin(t), 26), (x0, cy, 52), 30000, KUE, .8, 44)
    # Schiff, Querhaus, Chor
    for s, y in ((1, 10.1), (-1, -8.7)): reihe((-11, y), (1, y), (0, s), 10, 3.6, 6, 1700, O, 6.)
    for s, y in ((1, 13.), (-1, -11.4)): F('SPOT', (7.2, y + s * 15, 3.6), (7.2, y, 9), 4300, O, .4, 74)
    for y in (-8, cy, 9.5): F('SPOT', (37, y * 1.35, 3.6), (18.5, y * .75, 9), 4300, O, .4, 72)
    for s in (-1, 1): F('SPOT', (26, cy + s * 24, 3.6), (15.5, cy + s * 11.5, 4.), 1800, O, .4, 80)
