# Nach Nachtfotos vom 25.09.2025 (Commons, nur angesehen): 01_2025-09-25_VW_Tower_farbig_beleuchtet_hell.jpg, …_blau_beleuchtet.jpg
# Unterseiten der Teller und Kern farbig, am Kern am hellsten: oben magenta, dann gelb, hellblau, dicht über der Kanzel dunkelblau; Fensterband blau; Schale und Schaft nur im Straßenlicht; ein rotes Feuer im Mast
from licht import werkzeug
import math
KONF = {'r': 80, 'boden': 'nass', 'stadt': 150}
AN = (.7, .8, .9)
FARBE = {'patd': (.075, .10, .085), 'be': (.50, .49, .40), 'ws': (.80, .80, .80), 'lbl': (.02, .07, 1), 'lcy': (.02, .26, 1), 'lant': (1, .82, .35), 'dbr': (1, .03, .02)}
EXP = 2.2
KARTE = .9
def plan(c, d):
    F, reihe = werkzeug(c, d); MA, GE, CY, BL = (1, .06, .80), (1, .60, .04), (.03, .30, 1), (.03, .06, 1)
    for z0, z1, f, w in ((80.4, 83.3, BL, 330), (83.9, 90.4, CY, 780), (91.4, 97.9, GE, 520), (98.9, 105.4, MA, 640)):
        for i in range(8): t = (i + .5) * math.pi / 4 + .39; F('SPOT', (5.3 * math.cos(t), 5.3 * math.sin(t), max(z0 + 1.35, z1 - 4.4)), (2.9 * math.cos(t), 2.9 * math.sin(t), z1 - .1), w, f, .25, 150)
    # Schaft: mildes Straßenlicht, unten etwas heller
    for i in range(6): t = i * math.pi / 3; F('SPOT', (17 * math.cos(t), 17 * math.sin(t), 4.), (0, 0, 12), 1500, (1, .74, .40), .8, 95); F('SPOT', (34 * math.cos(t), 34 * math.sin(t), 6.), (0, 0, 52), 7800, (1, .84, .54), 1., 46)
    F('POINT', (0, 0, 123.6), None, 120, (1, .04, .02), .5)
