# Kein Nachtfoto gefunden: Licht frei gestaltet. Warme Streiflichter zwischen den Achsen, Kuppel von der Dachkante aus angestrahlt, Laterne leuchtet von innen, Säulenhalle golden
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 62, 'boden': 'nass', 'stadt': 130}
AN = (.45, .68, .9)
FARBE = {'bk': (.34, .115, .062), 'bkb': (.215, .070, .042), 'tl': (.46, .125, .05), 'cu': (.27, .52, .40), 'hex:c3a07e': (.52, .36, .22), 'sl': (.10, .085, .075), 'holz': (.17, .10, .055)}
EXP = 2.35
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .71, .42); W = (1, .84, .62)
    for s in (-1, 1):
        for i in range(5): F('SPOT', (s * (8.6 + 3.76 * i), -18.2, .3), (s * (8.6 + 3.76 * i), -15.6, 7.5), 420, G, .15, 76)
        F('SPOT', (s * 26.8, -21.5, .4), (s * 26.8, -15.8, 10), 1500, G, .3, 62); F('SPOT', (s * 26.8, -18.2, .3), (s * 26.8, -15.8, 4), 300, G, .2, 100)
        F('SPOT', (s * 5.7, -20.5, .4), (s * 5.7, -16.5, 9), 900, G, .2, 60); F('SPOT', (s * 2, -24, .5), (s * 1.5, -16.6, 11), 1500, W, .3, 50)
        for y in (-12, -5.5, .5, 7, 13): F('SPOT', (s * 32.8, y, .3), (s * 30.1, y, 7.2), 420, G, .15, 80)
        for x in (-7.4, 7.4): F('SPOT', (x, -10.6 + s * 6.6, 13.6), (x * .35, -10.6 + s * 2, 17.4), 620, W, .3, 80)
        F('SPOT', (s * 1.8, -17.6, 13.95), (s * 1.2, -14, 17.2), 320, W, .2, 95)
    for x in (-2.65, 0, 2.65): F('SPOT', (x, -15.2, 4.7), (x, -14.6, 0), 130, G, .15, 140); F('SPOT', (x, -17.6, 6.4), (x, -16.5, 10.5), 110, W, .12, 90)
    F('SPOT', (0, -10.55, 20.4), (0, -10.55, 23), 130, G, .2, 160)
    for k in ((2.6, 0), (-2.6, 0), (0, 2.6), (0, -2.6)): F('SPOT', (k[0], -10.55 + k[1], 19.9), (k[0] * .2, -10.55 + k[1] * .2, 23.8), 150, WWS, .1, 70)
    for x in (-28, -22, -16, -10, -5, 1, 7, 13, 19, 25): F('SPOT', (x, 18.6, .3), (x, 15.8, 7.5), 380, G, .15, 80)
