# Kein Nachtfoto gefunden: Licht plausibel und zurückhaltend. Bodenstrahler auf der Terrasse, Bruchstein nach oben auslaufend, Fensterband der Veranstaltungsräume warm
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math
KONF = {'r': 95, 'boden': 'nass', 'stadt': 170}
AN = (.5, .68, .88)
FARBE = {'plo': (.33, .265, .165), 'hb': (.075, .055, .048), 'rs': (.29, .24, .175), 'st': (.43, .37, .27), 'hex:c4502a': (.52, .10, .035)}
EXP = 2.3
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); O = (1, .70, .40)
    for i in range(12):
        t = 2 * math.pi * (i + .5) / 12; x, y = math.cos(t), math.sin(t); F('SPOT', (17.6 * x, 17.6 * y, 5.9), (11.6 * x, 11.6 * y, 17), 2600, O, .5, 78); F('SPOT', (18.6 * x, 18.6 * y, 5.9), (11.2 * x, 11.2 * y, 37), 8200, O, .5, 34)
    for i in range(8): t = 2 * math.pi * i / 8 + .2; F('SPOT', (46 * math.cos(t), 46 * math.sin(t), 7), (11 * math.cos(t), 11 * math.sin(t), 49), 26000, (1, .82, .60), 1., 24)
    for s in (-1, 1): F('SPOT', (17.5, s * 4.2, 6.), (13, s * .4, 9.), 420, (1, .74, .42), .2, 90)
    F('POINT', (13.4, 0, 9.8), None, 45, (1, .78, .48), .2)
    reihe((-22, 22), (22, 22), (0, 1), 12, 4.5, 2.5, 620, MIL, 11., 100, .6); reihe((-22, -22), (22, -22), (0, -1), 12, 4.5, 2.5, 620, MIL, 11., 100, .6); reihe((30, -20), (30, 20), (1, 0), 11, 5., 2.5, 900, MIL, 13., 100, .6); reihe((-27, -20), (-27, 20), (-1, 0), 11, 5., 2.5, 800, MIL, 13., 100, .6)
