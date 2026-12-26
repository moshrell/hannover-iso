"""Nikolaikapelle. Nach dem Nachtfoto 2014-05-05 (Commons, nur angesehen): Bodenstrahler im Inneren. Die Westseite der Giebelwand warmweiß bis in die Spitze, das Grabmal rechts vom Bogen am hellsten, Chorfenster von innen gerahmt; die Außenwände bleiben im schwachen Laternenlicht. Ostseite außen ohne Nachtfoto."""
import math
from licht import werkzeug
KONF = {'r': 42, 'boden': 'ter', 'stadt': 110}
AN = (.9, .95, .98)
FARBE = {'ter': (.085, .058, .034), 'blei': (.17, .122, .070), 'hs': (.40, .335, .245), 'pl': (.42, .355, .275), 'bk': (.33, .105, .055), 'sg': (.43, .355, .25)}
EXP = 2.5
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); W = (1, .74, .44); O = (1, .60, .27); cy = .35; xg = -.35
    # Giebelwand von Westen, Strahler flach im Schotter
    for y, w in ((-3.4, 210), (3.6, 230)): F('SPOT', (xg - 1.5, cy + y, .25), (xg, cy + y * .8, 4.6), w * 1.35, W, .12, 105)
    for y in (-2.4, 2.4): F('SPOT', (xg - 4.6, cy + y, .3), (xg, cy + y * .22, 8.8), 1900, W, .15, 62)
    F('SPOT', (xg - 1.15, cy + 3.5, .2), (xg, cy + 3.5, 1.9), 70, (1, .80, .54), .08, 95)      # Grabmal rechts, am hellsten
    # Chor von innen
    F('POINT', (2.6, cy, .7), None, 210, W, .15)
    for a in range(5): t = math.radians(-90 + 45 * a); F('SPOT', (2.5 + 1.7 * math.cos(t), cy + 1.7 * math.sin(t), .3), (2.5 + 4.1 * math.cos(t), cy + 4.1 * math.sin(t), 4.6), 150, W, .1, 80)
    F('SPOT', (2.4, cy, .4), (xg + .8, cy, 9.), 700, W, .15, 70)      # Rückseite des Giebels
    # Platz: Laternenlicht von weitem, bernsteinfarben und schwach
    for a in (15, 60, 105, 150, 215, 260, 310, 345): t = math.radians(a); F('SPOT', (1 + 21 * math.cos(t), cy + 21 * math.sin(t), 5.5), (1 + 3 * math.cos(t), cy + 3 * math.sin(t), 3.), 1500, O, .5, 46)
