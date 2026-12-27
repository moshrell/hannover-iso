# Kein Nachtfoto gefunden: Licht plausibel und zurückhaltend. Warme Strahler vom Platz, der Giebel bleibt lesbar, die Brandwände nur im Laternenlicht
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 55, 'boden': 'nass', 'stadt': 130}
AN = (.42, .62, .86)
FARBE = {'sb': (.35, .275, .195), 'pls': (.47, .385, .265), 'gr': (.13, .045, .03), 'pl': (.36, .32, .25)}
EXP = 2.3
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .74, .45)
    for x in (-4.6, -1.6, 2.4, 5.2): F('SPOT', (x * 1.2, 19.5, .7), (x, 8.7, 8), 1050, G, .3, 82)
    for x in (-9, 0, 9): F('SPOT', (x, 29, 5.), (x * .12, 8.4, 21.5), 5200, G, .5, 32)
    F('SPOT', (-1.55, 12.6, 3.9), (-1.55, 9., 1.4), 120, (1, .76, .44), .15, 95); F('POINT', (-6.3, 15.1, 5.6), None, 60, (1, .78, .5), .15); F('SPOT', (-6.3, 18.4, .5), (-6.3, 15.1, 3.6), 180, G, .2, 80)
    reihe((-6, -8.6), (6, -8.6), (0, -1), 11, 5.5, 6, 900, MIL, 6., 95, .6)
    for s in (-1, 1): reihe((s * 5.7, -8), (s * 5.7, 8), (s, 0), 13, 5.5, 8, 820, MIL, 8., 95, .6)
    for s in (-1, 1): F('SPOT', (s * 20, -2, 14), (s * 3, -1, 20), 2600, (.86, .92, 1), 1., 60)
