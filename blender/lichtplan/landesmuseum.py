# Kein Nachtfoto gefunden: zurückhaltend geraten nach dem Muster der anderen Sandsteinbauten (warmes Flutlicht von unten, Mittelbau heller, Rückseite schwächer)
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math
KONF = {'r': 110, 'boden': 'nass', 'stadt': 190}
AN = (.62, .78, .92)
FARBE = {'cu': (.30, .57, .44), 'sl': (.105, .098, .095)}
EXP = None
KARTE = .9
def plan(c, d):
    F, reihe = werkzeug(c, d); S = (1, .72, .38)
    # Straßenfront: Leuchten vor jeder Achse, Pavillons und Mittelbau
    reihe((-31.6, 31.2), (-11.4, 31.2), (0, 1), 8, .6, 9, 1500, S, 4.1, 105); reihe((10, 31.2), (31.4, 31.2), (0, 1), 8, .6, 9, 1500, S, 4.1, 105)
    for x in (-36.7, 36): F('SPOT', (x, 45, .6), (x, 32, 11), 4200, S, .4, 75)
    for x in (-9.5, -3.4, 2, 8.1): F('SPOT', (x, 52, .6), (x, 34.5, 12), 5200, S, .4, 62)
    for x in (-6.2, -.7, 4.8): F('SPOT', (x, 33.7, 11.7), (x, 33.05, 18), 520, WWS, .2, 120); F('POINT', (x, 33.7, 6.2), None, 150, (1, .80, .52), .2)       # Loggia oben, Tiefe der Portalbögen
    for s in (-1, 1): F('SPOT', (-.7 + s * 24, 30, 21.5), (-.7 + s * 9, 25, 25), 2600, WWS, .4, 60)
    # Seiten und Rückseite schwächer
    for s, x in ((-1, -41.6), (1, 40.6)): reihe((x, -30), (x, 31), (s, 0), 13, .8, 10, 3300, S, 9., 95)
    reihe((-41, -31), (40, -31), (0, -1), 14, .8, 10, 3300, S, 9., 95)
    # Hof: Licht aus Rotunde und Glasgang
    for x in (-18, 17): F('POINT', (x, -2, 4.5), None, 420, WWS, .4)
    F('POINT', (-.7, -4.5, 6.8), None, 380, WWS, .4)
    # Dachlaternen und Kuppeldach im Streulicht
    for sx in (-1, 1): F('SPOT', (-.7 + sx * 15, 8, 27), (-.7, 20, 28.5), 1500, KUE, .5, 60)
