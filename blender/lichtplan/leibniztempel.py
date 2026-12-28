# Kein Nachtfoto gefunden: Licht frei gestaltet. Strahler am Fuß jeder Säule, warmes Licht in der Innenkuppel, die Büste etwas heller, Kuppel nur zart
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math
KONF = {'r': 26, 'boden': 'nass', 'stadt': 70}
AN = (.5, .7, .9)
EXP = 2.5
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .72, .40)
    for i in range(12):
        t = 2 * math.pi * (i + .5) / 12; F('SPOT', (4.72 * math.cos(t), 4.72 * math.sin(t), .85), (4.1 * math.cos(t), 4.1 * math.sin(t), 5.5), 105, G, .08, 70)
        t = 2 * math.pi * i / 12; F('SPOT', (2.7 * math.cos(t), 2.7 * math.sin(t), .85), (2.2 * math.cos(t), 2.2 * math.sin(t), 8), 62, G, .1, 100)
    for i in range(6): t = 2 * math.pi * i / 6; F('SPOT', (12 * math.cos(t), 12 * math.sin(t), 5), (1.5 * math.cos(t), 1.5 * math.sin(t), 9.4), 520, WWS, .5, 48)
    for x in (-1.1, 1.1): F('SPOT', (x, 2.1, .9), (0, .1, 2.4), 70, WWS, .1, 50)
