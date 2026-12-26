# Nach Nachtfotos vom 25.09.2025 (Commons, nur angesehen): 01_2025-09-25_VW_Tower_farbig_beleuchtet_hell.jpg, …_blau_beleuchtet.jpg
# Unterseiten der Teller und Kern farbig, am Kern am hellsten: oben magenta, dann gelb, hellblau, dicht über der Kanzel dunkelblau; Fensterband blau; Schale und Schaft nur im Straßenlicht; ein rotes Feuer im Mast
from licht import werkzeug
import math
KONF = {'r': 80, 'boden': 'nass', 'stadt': 150}
AN = (.7, .8, .9)
FARBE = {'patd': (.075, .10, .085), 'be': (.50, .49, .40), 'hrw': (.22, .50, .95), 'plg': (.95, .56, .05), 'mem': (.92, .26, .78), 'lbl': (.02, .07, 1), 'lcy': (.02, .26, 1), 'lge': (1, .62, .12), 'dbr': (1, .03, .02)}
EXP = 2.2
KARTE = .9
def plan(c, d):
    F, reihe = werkzeug(c, d); MA, GE, CY, BL = (1, .035, .72), (1, .47, .012), (.02, .26, 1), (.02, .05, 1)
    for z0, z1, f, w in ((80.4, 83.3, BL, 250), (83.9, 90.4, CY, 560), (91.4, 97.9, GE, 400), (98.9, 105.4, MA, 480)):
        for i in range(8): t = (i + .5) * math.pi / 4 + .39; F('SPOT', (5.3 * math.cos(t), 5.3 * math.sin(t), max(z0 + 1.35, z1 - 4.4)), (2.9 * math.cos(t), 2.9 * math.sin(t), z1 - .1), w, f, .25, 150); z1 - z0 > 4 and F('SPOT', (5.6 * math.cos(t), 5.6 * math.sin(t), z0 + 1.4), (2.9 * math.cos(t), 2.9 * math.sin(t), z0 + 2.2), w * .3, f, .25, 140)
    # Schaft: mildes Straßenlicht, unten etwas heller
    for i in range(6): t = i * math.pi / 3; F('SPOT', (17 * math.cos(t), 17 * math.sin(t), 4.), (0, 0, 12), 1500, (1, .74, .40), .8, 95); F('SPOT', (34 * math.cos(t), 34 * math.sin(t), 6.), (0, 0, 54), 6200, (1, .84, .54), 1., 46); F('SPOT', (24 * math.cos(t + .5), 24 * math.sin(t + .5), 6.), (0, 0, 31), 3300, (1, .80, .48), 1., 62)
    F('POINT', (0, 0, 123.6), None, 12, (1, .04, .02), .5)
