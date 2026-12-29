# Kein eigenes Nachtfoto als Vorlage: Licht frei gestaltet. Jede goldene Figur hat einen warmen Strahler, grünes Streiflicht zwischen den Heckenkulissen, der Kies bleibt gedämpft
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 62, 'boden': 'gras', 'stadt': 130}
AN = (.5, .7, .9)
FARBE = {'tm': (.028, .028, .030), 'gold': (.95, .50, .055), 'hex:35522a': (.055, .115, .032), 'hex:3d5e2f': (.070, .140, .040), 'hex:2d4724': (.042, .092, .026), 'hex:22381f': (.030, .070, .026), 'hex:294226': (.038, .085, .032), 'hex:1c2f1a': (.023, .056, .020), 'hex:48682f': (.085, .15, .040), 'hex:557a38': (.105, .18, .05), 'hex:3c5828': (.065, .118, .031), 'hex:8d8068': (.40, .325, .23), 'hex:9fc4d6': (.55, .72, .82)}
EXP = 2.4
KARTE = 1.2
def plan(c, d):
    import modell; F, reihe = werkzeug(c, d); G = (1, .74, .42); W = (1, .82, .56); L = (.92, 1, .62)
    Z = lambda y: 1. + 1.45 * min(1, max(0, (y + 6) / 51))
    for i, (y, w) in enumerate([(-1.2, 5.9), (6.9, 5.2), (14.5, 4.55), (22.2, 3.95), (30.2, 3.3), (38., 2.7)]):
        y1 = y + 3.55; w1 = 5.85 - (y1 + 1.2) * .0815 + .75
        for s in (-1, 1): F('SPOT', (s * (w1 - 2.1), y1 - 1.0, Z(y1) + .25), (s * w1, y1, Z(y1) + 2.3), 300, W, .12, 62); F('SPOT', (s * (w - 1.6), y - 1.3, Z(y) + .2), (s * w, y, Z(y) + 1.2), 42, L, .15, 80)
    for s in (-1, 1):
        F('SPOT', (s * 8, -9.9, .9), (s * 8, -5.4, 3.3), 900, W, .15, 55); F('SPOT', (s * 5, -4, 1.3), (s * 8, -5.4, 3.2), 260, W, .12, 60); F('SPOT', (s * 14, -9.9, .9), (s * 15.6, -4.8, 2.6), 260, W, .15, 60)
        F('SPOT', (s * 2.6, 42.4, 2.6), (s * .95, 44.75, 4.4), 150, W, .12, 60); F('SPOT', (s * 4, 52, .3), (s * 2, 45, 1.6), 520, G, .3, 95); F('SPOT', (s * 11, 50, .4), (s * 7, 46, 1.4), 300, G, .3, 90)
        for i in range(12): y = -1.1 + 3.85 * i; w = 5.85 - (y + 1.2) * .0815 + 3.3; F('SPOT', (s * w, y, Z(y) + .2), (s * (w + 3.5), y + 1.2, Z(y) + 2.6), 95, L, .2, 130); F('SPOT', (s * (w - .9), y + 1.6, Z(y) + .3), (s * (w - .4), y + 1.9, Z(y) + 4.6), 55, (.9, 1, .6), .2, 100)
        for y in (-18, -11): F('SPOT', (s * 17.2, y, 1.6), (s * 20.4, y, 1.8), 160, L, .25, 130)
    for x in (-9, 0, 9): F('SPOT', (x, -10.5, 2.6), (x, -7, .5), 130, L, .5, 100); F('SPOT', (x, -14, 10), (x, -24, 0), 1000, G, .8, 110)
    import math
    for j in range(11): t = math.pi + math.pi * (j + .5) / 11; F('SPOT', (17.6 * math.cos(t), -21 + 17.6 * math.sin(t), 1.5), (19.75 * math.cos(t), -21 + 19.75 * math.sin(t), 6), 120, L, .2, 70); F('SPOT', (9.2 * math.cos(t), -21 + 9.2 * math.sin(t), 1.6), (12.8 * math.cos(t), -21 + 12.8 * math.sin(t), .6), 70, G, .25, 120)
    [F('SPOT', (0, y, 13), (0, y, 1.5), 560, G, 1., 75) for y in (2, 15, 28, 40)]
    F('SPOT', (0, 46.6, 1.9), (0, 45.9, 3.), 30, KUE, .1, 100)
