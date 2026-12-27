"""Schloss Marienburg: kein Nachtfoto gefunden, Licht geraten. Grundlage sind Tages- und Abendlichtfotos (Commons): warmes, zurückhaltendes Flutlicht aus dem Garten, der Bergfried als heller Mittelpunkt, der Hof im Laternenlicht."""
import math
from licht import werkzeug, WWS, MIL
KONF = {'r': 125, 'boden': 'gras', 'stadt': 330}
AN = (.58, .78, .92)
FARBE = {'rst': (.68, .58, .42), 'st': (.70, .60, .44), 'dh': (.43, .35, .24), 'sl': (.135, .122, .108), 'rot': (.26, .035, .032), 'rk': (.33, .125, .08), 'rz2': (.40, .245, .175), 'blei': (.24, .245, .25), 'cu': (.24, .50, .40), 'schotter': (.30, .27, .22)}
EXP = 2.3
KARTE = 1.
def plan(c, d):
    F, reihe = werkzeug(c, d); W, O, G = (1, .76, .46), (1, .66, .34), (1, .60, .25); E = 3.2; k = 66
    # Südfront von der Terrasse, Rundturm und Achteckturm aus dem Garten
    for x, y, z, u in ((-20.5, 34.5, .8, -20.5), (-12.6, 34.6, E + .4, -12.6), (10.6, 34.6, E + .4, 11.), (19.5, 38., .8, 17.5)): F('SPOT', (x, y, z), (u, 24.4, 9.), 2300, W, .4, 76)
    for x, u in ((-9.6, -4.4), (7.4, 2.4)): F('SPOT', (x, 38.4, E + .4), (u, 29., 14.5), 2500, W, .4, 56)
    for a, b, u, v in ((-27., 45., -14.5, 35.5), (-1., 56., -1., 42.3), (22., 47., 11.5, 37.3)): F('SPOT', (a, b, .6), (u, v, 3.6), 1100, O, .4, 40)       # Terrassenmauer
    for x, y in ((-52., 32.), (-40., 45.), (-24., 45.)): F('SPOT', (x, y, .8), (-31.2, 22.2, 15.), 7000, O, .5, 52)
    F('SPOT', (31., 47., .8), (24., 25.9, 14.), 6500, O, .5, 50); F('SPOT', (47., 37., .8), (30., 23., 12.), 5200, O, .5, 56)
    for x, y in ((-60., 52.), (6., 66.), (58., 50.)): F('SPOT', (x, y, 1.), ((-31.2, 22.2, 29.) if x < 0 else (24., 25.9, 27.) if x > 50 else (-.4, 26., 21.)), 15000 if x < 50 else 17000, W, .6, 24)
    # Ostseite, Kapelle
    reihe((33.6, 20.), (33.6, 5.), (1, 0), 13, .7, 8., 3000, O, 7.5, k)
    for a in (-.75, 0., .75): F('SPOT', (36. + 20 * math.cos(a), -.5 + 20 * math.sin(a), .7), (37., -.5 + 3 * math.sin(a), 10.), 4600, W, .4, 60)
    F('SPOT', (62., -8., 1.), (34., -.4, 26.), 9000, WWS, .5, 22)
    # Nordosttor mit Brücke
    F('SPOT', (42., -24., .7), (26., -21., 11.), 4200, O, .4, 60); F('SPOT', (29., -46., .7), (23., -25., 11.), 4200, O, .4, 60); F('SPOT', (50., -52., 1.), (21.5, -20.2, 20.), 13000, W, .6, 26)
    # Nordseite: Rotunde, Marstall, Türme am Nordwesttor
    for a in (.3, .95, 1.57, 2.2): F('SPOT', (-.6 + 24 * math.cos(a), -52 - 24 * math.sin(a), .6), (-.6 + 12.5 * math.cos(a), -52 - 12.5 * math.sin(a), 6.4), 1500, O, .4, 52)
    for x in (-9.2, 7.1): F('SPOT', (x, -51.5, 10.2), (x, -42.3, 13.), 900, W, .3, 84)
    for x, y in ((-46., -45.), (-52., -24.), (-34., -52.)): F('SPOT', (x, y, .7), (-28., -24.5, 10.), 5200, O, .5, 54)
    F('POINT', (-1., -37., E + 3.6), None, 420, MIL, .3); F('POINT', (-19., -42., E + 3.6), None, 260, MIL, .3); F('POINT', (17., -37., E + 3.6), None, 260, MIL, .3)
    for x in (-13., 0., 13.): F('POINT', (x, 39.5 if abs(x) < 5 else 34., E + 3.2), None, 240, MIL, .3)       # Laternen auf der Südterrasse
    # Westseite
    reihe((-33.7, -14.), (-33.7, 14.), (-1, 0), 14, .7, 8., 3100, O, 9., k)
    # Bergfried: Strahler auf den Dächern und Fernstrahler, oben am hellsten
    for a in range(4): t = math.pi / 4 + a * math.pi / 2; F('SPOT', (-.4 + 5.6 * math.cos(t), 7.4 + 5.8 * math.sin(t), 29.3), (-.4 + 3.8 * math.cos(t), 7.4 + 3.8 * math.sin(t), 41.), 330, WWS, .5, 100)
    for x, y, w in ((-42., 60., 1), (44., 58., 1), (46., -48., .9), (-46., -46., .9)): F('SPOT', (x, y, 5.), (-.4, 7.4, 33.), 46000 * w, W, .8, 20)
    for x in (-15., 14.): F('SPOT', (x, 17., 23.6), (-.4, 13., 28.), 1100, W, .3, 80)
    # Hof: Laternen, Durchfahrten golden, Uhrgiebel
    for x, y in ((-15., -14.), (12., -13.), (-15., 3.), (14., 2.), (-1., -9.)): F('POINT', (x, y, E + 4.), None, 520, MIL, .35)
    F('SPOT', (-1., -8., E + .4), (-1., -20.5, 12.5), 1100, W, .3, 70); F('SPOT', (-.4, -12., E + .4), (-.4, .4, 15.), 2200, W, .3, 64); F('SPOT', (11., -.5, E + .4), (22.9, -.45, 13.), 1000, W, .3, 70)
    for x, y in ((-.9, -25.5), (21.2, -20.), (-24.6, -21.)): F('POINT', (x, y, E + 3.4), None, 150, G, .2)
    for x in (-11., 10.): F('POINT', (x, -22., 10.6), None, 110, G, .2)
