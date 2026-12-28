# Kein Nachtfoto gefunden: Licht frei gestaltet. Vier warmweiße Bodenstrahler auf Pferd und Sockel, von hinten ein kühler Streifen
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 20, 'boden': 'nass', 'stadt': 60}
AN = (.5, .7, .9)
FARBE = {'hex:5f9c86': (.155, .335, .265)}
EXP = 2.0
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); W = (1, .91, .78)
    for x, y, w in ((7, 5.5, 1300), (7, -5.5, 1150), (-6, 6, 950), (-6, -6, 950)): F('SPOT', (x, y, .5), (.3, 0, 4.9), w, W, .25, 46)
    for x, y in ((5.6, 5.2), (5.6, -5.2), (-5.6, 5.2), (-5.6, -5.2)): F('SPOT', (x, y, .9), (x * .2, y * .16, 1.5), 260, MIL, .35, 95)
    for x, y in ((1.5, .95), (1.5, -.95), (-1.5, .95), (-1.5, -.95)): F('SPOT', (x, y, 3.62), (x * .1, 0, 4.6), 26, W, .05, 120)      # kleine Strahler auf dem Sockelrand
    F('SPOT', (-9, 2, 9), (0, 0, 5.4), 420, KUE, .5, 50)
