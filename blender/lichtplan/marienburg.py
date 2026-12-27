"""Schloss Marienburg: kein Nachtfoto gefunden, Licht geraten. Grundlage sind Tages- und Abendlichtfotos (Commons): warmes, zurückhaltendes Flutlicht aus dem Garten, der Bergfried als heller Mittelpunkt, der Hof im Laternenlicht."""
import math
from licht import werkzeug, WWS, MIL
KONF = {'r': 125, 'boden': 'gras', 'stadt': 330}
AN = (.58, .78, .92)
FARBE = {'stm': (.68, .58, .42), 'st': (.70, .60, .44), 'sd': (.66, .555, .40), 'dq': (.42, .345, .245), 'sl': (.128, .124, .117), 'sf': (.128, .124, .117), 'iron': (.05, .056, .058), 'rot': (.26, .035, .032), 'holz': (.27, .072, .040), 'hs': (.52, .33, .235), 'rz': (.50, .235, .165), 'kbr': (.40, .385, .355), 'blei': (.21, .195, .175), 'cu': (.24, .50, .40),
         'ter': (.52, .47, .385), 'kie': (.45, .40, .32), 'court': (.27, .235, .19), 'pave': (.25, .215, .17), 'baum': (.075, .125, .045)}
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
    for x, y in ((-60., 52.), (6., 66.), (58., 50.)): F('SPOT', (x, y, 1. if x == 6. else 20.), ((-31.2, 22.2, 29.) if x < 0 else (24., 25.9, 27.) if x > 50 else (-.4, 26., 21.)), 15000 if x < 50 else 17000, W, .6 if x == 6. else 3., 24)
    # Ostseite, Kapelle
    reihe((33.6, 20.), (33.6, 5.), (1, 0), 13, .7, 8., 3000, O, 7.5, k)
    for a in (-.75, 0., .75): F('SPOT', (36. + 20 * math.cos(a), -.5 + 20 * math.sin(a), .7), (37., -.5 + 3 * math.sin(a), 10.), 4600, W, .4, 60)
    F('SPOT', (62., -8., 1.), (34., -.4, 26.), 9000, WWS, .5, 22)
    # Nordosttor mit Brücke
    F('SPOT', (42., -24., .7), (26., -21., 11.), 4200, O, .4, 60); F('SPOT', (29., -46., .7), (23., -25., 11.), 4200, O, .4, 60); F('SPOT', (50., -52., 1.), (21.5, -20.2, 20.), 13000, W, .6, 26)
    c_, s_ = math.cos(.863), math.sin(.863); N = lambda x, y, z: (21.5 + x * c_ - y * s_, -20.2 + x * s_ + y * c_, z)       # System des Tors
    for x in (-1.68, 2.68): F('POINT', N(x + (.5 if x < 0 else -.5), -15.6, E + 3.3), None, 210, WWS, .15)      # Laternen auf den Brückenpfeilern
    F('SPOT', N(.5, -14.5, E + .5), N(.5, -5., E + 5.5), 900, W, .3, 74); F('POINT', N(.5, -.4, E + 3.7), None, 260, G, .25); F('SPOT', N(9.5, -13., .6), N(2.9, -11., 2.4), 420, O, .3, 70); F('SPOT', N(-8.5, -13., .6), N(-1.9, -11., 2.4), 420, O, .3, 70)
    # Nordseite: Rotunde, Marstall, Türme am Nordwesttor
    for a in (.3, .95, 1.57, 2.2): F('SPOT', (-.6 + 24 * math.cos(a), -52 - 24 * math.sin(a), .6), (-.6 + 12.5 * math.cos(a), -52 - 12.5 * math.sin(a), 6.4), 1500, O, .4, 52)
    for x in (-9.2, 7.1): F('SPOT', (x, -51.5, 10.2), (x, -42.3, 13.), 900, W, .3, 84)
    for x, y in ((-46., -45.), (-52., -24.), (-34., -52.)): F('SPOT', (x, y, .7), (-28., -24.5, 10.), 5200, O, .5, 54)
    for x, y in ((-1., -47.6), (-18.8, -39.), (15.6, -37.)): F('POINT', (x + .4, y + .3, E + 3.5), None, 330, MIL, .2)      # Laternen im Zwinger
    F('POINT', (-1., -37., E + 4.2), None, 200, MIL, .3)
    for x, y in ((-13., 32.6), (12.6, 32.2), (-1., 39.6)): F('POINT', (x, y - .45, E + 3.1), None, 260, MIL, .2)       # Laternen auf der Südterrasse
    # Westseite
    reihe((-33.7, -14.), (-33.7, 14.), (-1, 0), 14, .7, 8., 3100, O, 9., k)
    # Bergfried: Strahler auf den Dächern und Fernstrahler, oben am hellsten
    for a in range(4): t = a * math.pi / 2; F('SPOT', (-.4 + 5.9 * math.cos(t), 7.3 + 6. * math.sin(t), 29.), (-.4 + 4.3 * math.cos(t), 7.4 + 4.3 * math.sin(t), 46.), 210, WWS, 1.6, 150)
    for x, y, w in ((-42., 60., 1), (44., 58., 1), (46., -48., .9), (-46., -46., .9)): F('SPOT', (x, y, 5.), (-.4, 7.4, 33.), 46000 * w, W, .8, 20)
    for x in (-15., 14.): F('SPOT', (x, 17., 23.6), (-.4, 13., 28.), 1100, W, .3, 80)
    # Hof: Laternen, Durchfahrten golden, Uhrgiebel
    for x, y in ((-14., -12.5), (11.5, -12.), (-14.5, 2.5), (13.5, 2.5)): F('POINT', (x + .4, y + .3, E + 3.9), None, 560, MIL, .25)
    F('SPOT', (-1., -8., E + .4), (-1., -20.5, 12.5), 1100, W, .3, 70); F('SPOT', (-.4, -12., E + .4), (-.4, .4, 15.), 2200, W, .3, 64); F('SPOT', (11., -.5, E + .4), (22.9, -.45, 13.), 1000, W, .3, 70)
    for x, y in ((-.9, -25.5), (21.2, -20.), (-24.6, -21.)): F('POINT', (x, y, E + 3.4), None, 150, G, .2)
    for x in (-11., 10.): F('POINT', (x, -22., 10.6), None, 110, G, .2)
    # Wiese ringsum: sanftes, breites Licht wie von Weglaternen im Park, hoch und groß, damit keine Flecken entstehen
    for i in range(10): a = 2 * math.pi * (i + .5) / 10; F('POINT', (74 * math.cos(a), 80 * math.sin(a) - 4, 15.), None, 3600, (1, .74, .46), 4.)
