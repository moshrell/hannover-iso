"""Burgbergturm: kein Nachtfoto gefunden, Licht geraten und zurückhaltend: ein Turm im Wald, warme Strahler am Boden, nach oben auslaufend, Ruine nur gestreift."""
import math
from licht import werkzeug, HAL
KONF = {'r': 50, 'boden': 'gras', 'stadt': 110}
AN = (.6, .9, .98)
FARBE = {'rst': (.60, .45, .235), 'dh': (.42, .335, .215), 'dq': (.17, .155, .115), 'grf': (.045, .062, .030), 'gus': (.05, .105, .095), 'kc': (.29, .26, .21), 'bk': (.29, .13, .08)}
EXP = 2.4
KARTE = .9
def plan(c, d):
    F, reihe = werkzeug(c, d); O = (1, .66, .34)
    for a, w in ((.35, 7000), (-.75, 5200), (-2.0, 4600), (2.75, 5200)): x, y = math.cos(a), math.sin(a); F('SPOT', (17 * x, 17 * y, .6), (3 * x, 3 * y, 11.5), w, O, .4, 66)
    F('SPOT', (15, 6.5, .6), (3, 1, 17.5), 9000, HAL, .4, 40); F('SPOT', (-14, -9, .6), (-2.5, -1.5, 17.5), 7000, HAL, .4, 40)       # Kopf mit Ziegelkranz
    F('SPOT', (4.5, 12, 4.5), (1.2, 3, 12), 1500, O, .3, 70)       # Südseite aus der Ruine heraus
    reihe((4.4, 12), (4.4, 4), (1, 0), 6, .5, 2.4, 380, O, 4.5, 110, .25); reihe((6.8, 23), (6.8, 14), (1, 0), 6.5, .5, 3., 620, O, 4.5, 110, .25)
    reihe((-8, 23.6), (6, 23.6), (0, 1), 7, .5, 3., 480, O, 7., 110, .25); reihe((-8.9, 14), (-8.9, 23), (-1, 0), 7, .5, 3., 420, O, 5., 110, .25); reihe((-6.3, 3), (-6.3, 12), (-1, 0), 6, .5, 2.4, 300, O, 5., 110, .25)
    F('SPOT', (14, -5, .6), (3.3, -2, 2.5), 1300, O, .4, 80); F('SPOT', (-13, -6, .6), (-5, -2, 2), 700, O, .4, 80)       # Sockel und Schuppen
    F('POINT', (5.2, 0, 2.9), None, 110, (1, .74, .42), .12)       # Eingang
