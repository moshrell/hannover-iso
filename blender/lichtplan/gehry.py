# Nach Nachtfoto (Commons): Gehry-Tower_Hannover_Blaue_Stunde.jpg (die glatte Seite über dem Nachbardach blau angestrahlt, oben an der Hofkante am hellsten, Fenster dunkel) und Gehry_tower_office_building_Hanover_Germany.jpg (Abend: Erdgeschoss und unterstes Büro warm)
# Straßenseiten sonst nur im Laternenlicht. Hofseite: kein Foto, geraten
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math
KONF = {'r': 62, 'boden': 'nass', 'stadt': 150}
AN = (.6, .74, .9)
FARBE = {'blei': (.15, .17, .185), 'schiene': (.185, .215, .235), 'eds': (.235, .27, .295), 'glh': (.010, .020, .022), 'fin-b': (.012, .055, .22)}
EXP = 2.5
KARTE = 1.5
def plan(c, d):
    F, reihe = werkzeug(c, d); BL = (.03, .14, 1.)
    # Brandwand (+y): Strahler vom Nachbardach nach oben, zur Hofkante stärker
    for x, w in ((-8, 4300), (-3, 7000), (2, 10500)): F('SPOT', (x, 31, 5), (x * .8 - 1, 10.6, 25), w, BL, 1.2, 88)
    F('SPOT', (3, 24, 13), (-.5, 10.8, 31), 3600, BL, .8, 66)
    # Goethestraße (-x) und Reuterstraße (-y): Laternen, warm von unten, nach oben ins Himmelsblau auslaufend
    for y in (-6, 0, 6, 12): F('SPOT', (-31, y, 7.5), (-10, y * .8, 6), 4200, (1, .58, .24), .8, 66)
    for x in (-9, -3, 3): F('SPOT', (x, -24, 7), (x * .8, -4, 6), 4000, (1, .58, .24), .8, 66)
    for y in (-1, 8): F('SPOT', (-42, y, 6), (-11, y, 24), 5200, WWS, .8, 48)
    F('SPOT', (-3, -38, 6), (-1, -5, 24), 4600, WWS, .8, 48)
    # Schaufenster werfen Licht auf den Gehweg
    for y in (-.6, 3.6, 7.6): F('SPOT', (-10.2, y, 3.), (-13, y, 0), 55, (1, .74, .44), .3, 140)
    for x in (-7, -2.6, 1.6): F('SPOT', (x, -3.9, 3.), (x, -7, 0), 50, (1, .74, .44), .3, 140)
    # Hof: zurückhaltend
    F('SPOT', (22, 6, 8), (4, 6, 17), 2600, MIL, .8, 70)
    for y in (-1, 9): F('SPOT', (26, y, 19), (3, y * .8, 27), 5200, WWS, .8, 56)       # vom Dach des Nachbarn: diese Seite zeigt die Karte
