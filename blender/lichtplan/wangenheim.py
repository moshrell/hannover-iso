"""Wangenheimpalais: kein Nachtfoto gefunden, Licht geschätzt: zurückhaltende warmweiße Strahler vor der hellen Putzfassade, Vorhalle und Wintergarten von innen warm, Rückseite nur Hoflicht."""
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 75, 'boden': 'nass', 'stadt': 170}
AN = (.55, .75, .9)
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); w = (1, .75, .46)
    for a, b in ((-25, -10), (9.6, 24.6)): reihe((a, 9), (b, 9), (0, 1), 6.5, .5, 8.5, 1150, w, 4.9, 105, .25)      # Flügel zum Friedrichswall
    reihe((-9, 11.5), (8.6, 11.5), (0, 1), 9., .5, 8.5, 1700, w, 4.4, 100, .4)
    for x in (-6.7, -3.4, 0., 3.2, 6.3): F('POINT', (x, 10.3, 4.95), None, 60, (1, .72, .40), .2)      # Vorhalle
    for x in (-6.8, -2.4, 2., 6.4): F('SPOT', (x, 11., 6.8), (x, 9.3, 14.5), 520, WWS, .2, 100)      # Giebel und Fries vom Balkon aus
    for x in (-2.4, 2.): F('SPOT', (x, 17.5, 7.), (-.2, 9.3, 18.2), 1700, WWS, .3, 36)
    for y in (-14.5, -5, 4.5, 14): F('SPOT', (-49., y * 1.2, 4.), (-29., y * .35, 9.), 4200, w, .8, 60)      # Wintergarten
    reihe((25.4, -9), (25.4, 9), (1, 0), 7, .5, 9, 1150, w, 5., 105, .25)
    for a, b in ((-25, -8), (8, 25)): reihe((a, -9.4), (b, -9.4), (0, -1), 7., .5, 9, 850, MIL, 5.8, 105, .25)
    for x in (-10, 8): F('SPOT', (x, -21, .6), (x * .35, -10.4, 12), 1900, MIL, .3, 65)
