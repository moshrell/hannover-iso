# Nach dem Abendfoto (hannover-living.de, Location Ballhof): warme Wandlaternen an der Quadermauer mit Lichtkegeln, goldene Leuchtschrift, warmes Foyer mit roten Vorhängen, Saalfenster dunkel, Dach nur vom Himmel
# Erfunden: schwaches Licht an Hof- und Rückseiten sowie am Straßenende des Flügels (kein Foto)
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 72, 'boden': 'nass', 'stadt': 140}
AN = (.35, .6, .88)
FARBE = {'gr': (.33, .11, .06), 'rst': (.42, .335, .225), 'cu': (.17, .36, .33), 'st': (.43, .35, .24), 'hex:3a2318': (.085, .045, .03), 'ws': (.70, .67, .60)}
EXP = 2.35
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .66, .30); W = (1, .80, .55)
    for y in (-.4, -4.35, -8.4, -12.6):      # Saal, Platzseite
        F('SPOT', (7.1, y, 2.75), (8.5, y, .2), 340, G, .12, 120); F('SPOT', (7.1, y, 3.5), (8.5, y, 5.), 200, G, .12, 125)
    F('SPOT', (1.5, -2, .4), (8.2, -2, 6.2), 900, W, .4, 100); F('SPOT', (-4, 4, .5), (12, -4, 13), 6500, W, .5, 60); F('SPOT', (2.5, 14, .5), (11, 7.6, 6.5), 700, W, .3, 60)
    for x in (-22.5, -15.3, -7.2, 1.2):      # Flügel
        F('SPOT', (x, -14.1, 2.7), (x, -15.4, .2), 150, G, .12, 120); F('SPOT', (x, -14.1, 3.3), (x, -15.3, 5.), 100, G, .12, 125)
    for x in (-25, -16, -7, 1): F('SPOT', (x, -9, .4), (x, -15.4, 6), 520, W, .35, 95)
    F('SPOT', (-14, -2, .5), (-14, -18, 9.5), 3200, W, .5, 75); F('SPOT', (-14, -42, .5), (-14, -25, 9.5), 3000, W, .5, 75); F('SPOT', (6, 30, .5), (16.5, 5, 12), 4200, W, .5, 45)
    for y in (9, 12, 15.5, 19, 21, 25, 29): F('SPOT', (8.6, y, 2.8), (8.9, y, 0), 90, G, .15, 140)
    for y in (17, 19.6, 22.2): F('SPOT', (8.2, y, 3.35), (9.2, y, 3.3), 22, G, .2, 150)
    F('SPOT', (4, 24, .5), (13, 20, 5.5), 700, W, .4, 90)
    for y in (-7, 2): F('SPOT', (40, y, .6), (25, y, 7), 1500, W, .5, 40)
    F('SPOT', (29, -18, 4.4), (25, -18, 6.8), 260, W, .3, 130); F('SPOT', (29, -25, 4.4), (25, -25, 6.8), 260, W, .3, 130); F('SPOT', (50, -14, .6), (33, -19, 4.5), 1500, W, .6, 26)
    F('SPOT', (46, -6, .6), (21, -8, 13), 9000, W, .6, 44)
    for x in (11.5, 16.5, 21.5): F('SPOT', (x, -35.5, .4), (x, -31, 5.5), 480, W, .3, 95)
    F('SPOT', (16.5, -43, .5), (16.5, -26, 12), 5000, W, .5, 50); F('SPOT', (19.5, 13, 4.3), (18, 7.5, 6.5), 260, W, .3, 130)
    for x in (-27, -19, -11, -3): F('SPOT', (x, -34, .4), (x, -27.5, 5), 420, W, .3, 95)
    for y in (-18, -23.5): F('SPOT', (-37, y, .4), (-31.5, y, 5), 380, W, .3, 95)
    for x in (13, 20): F('SPOT', (x, 44, .6), (x, 30.5, 4), 900, W, .5, 30)
    F('SPOT', (42, 22, .6), (24.5, 18, 4.5), 1500, W, .6, 28)
    # Hofseite und Anbauten: schwaches Straßenlicht, erfunden
    for x, y, tx, ty in ((37, -27, 32.4, -27), (38, -18, 33.1, -18), (31, -5, 26.4, -5), (32.5, 6, 27.6, 7), (30.5, 14, 25.5, 14), (28, 21, 23.5, 20), (17, 35, 16, 30)): F('SPOT', (x, y, 4.8), (tx, ty, 1.2), 420, (1, .74, .46), .4, 125)
