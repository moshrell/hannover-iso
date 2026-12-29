# Kein Nachtfoto gefunden: Licht erfunden. Vier warme Bodenstrahler je Seite, Fachwerkgeschoss und Helm von unten gestreift, Fenster dunkel (im Foto geschlossene Luken)
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 45, 'boden': 'gras', 'stadt': 100}
AN = (.6, .8, .95)
FARBE = {'bk': (.36, .13, .07), 'tl': (.42, .115, .05), 'hex:8b7f70': (.36, .30, .235), 'rst': (.44, .36, .25)}
EXP = 2.2
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .72, .44); W = (1, .85, .64)
    for n, u in (((1, 0), (0, 1)), ((0, 1), (1, 0)), ((-1, 0), (0, 1)), ((0, -1), (1, 0))):
        P = lambda a, b, z: (n[0] * a + u[0] * b, n[1] * a + u[1] * b, z); k = 1.25 if n == (1, 0) else 1.
        for s in (-1, 1): F('SPOT', P(5.6, s * 1.9, .25), P(2.1, s * .4, 4.6), 520 * k, G, .25, 95)
        F('SPOT', P(9.5, 0, .3), P(2.2, 0, 10.6), 2600 * k, W, .3, 44)
        F('SPOT', P(13, 2.5, .3), P(.8, 0, 15.4), 8500 * k, W, .35, 30)
        for s in (-1, 1): F('SPOT', P(4.2, s * 1.2, 1.6), P(2.15, s * .9, .1), 110 * k, G, .3, 120)      # Mauerfuß
