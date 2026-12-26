# Nach Nachtfotos (Commons): Künstlerhaus_Hannover_nachts_2012.jpg, KünstlerhausHannover.jpg und Kuenstlerhaus_building_Sophienstrasse_2_Mitte_Hannover_Germany.jpg (Dämmerung)
# Keine Fassadenstrahler: oranges Straßenlicht und der große Kronleuchter über der Sophienstraße (Kunstwerk von Stephan Huber, hier nur sein Licht) hellen den Mittelbau auf; Halle, erstes Obergeschoss und Portal leuchten von innen, Festetage türkis
# Seiten und Hof: kein Nachtfoto, geschätzt
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math
KONF = {'r': 88, 'boden': 'nass', 'stadt': 165}
AN = (.6, .76, .92)
FARBE = {'gold': (.85, .50, .09), 'kst': (.40, .36, .29), 'zgr': (.33, .082, .042), 'zgb': (.55, .36, .22), 'sd': (.27, .215, .155), 'hb': (.10, .075, .06), 'blei': (.12, .118, .115)}
EXP = 2.5
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); LE = (1, .80, .50); GO = (1, .72, .30); OR = (1, .56, .22)
    # Kronleuchter vor der Mitte
    F('SPOT', (0, 31, 9.5), (0, 15.5, 12), 5200, LE, 1., 88); F('SPOT', (0, 29, 8.6), (0, 24, 0), 900, LE, .8, 120)
    # Straßenlaternen auf der ganzen Schauseite
    for x in (-21, -11, 11, 21): F('SPOT', (x, 33, 7.5), (x * .97, 16.5, 9), 3300, OR, .8, 84)
    # Portal: Licht aus der Halle in den Bögen und auf der Treppe, kleine Leuchten am Pfeilerfuß
    for x in (-2.35, 0, 2.35): F('POINT', (x, 15.35, 4.6), None, 42, GO, .2); F('SPOT', (x, 15.5, 5.2), (x, 18.5, .8), 120, GO, .3, 110)
    for x in (-3.55, -1.175, 1.175, 3.55): F('SPOT', (x, 16.35, 2.0), (x, 15.9, 5), 14, GO, .05, 100)
    # Arkaden: Schein der Säle auf Laibung und Säulen
    for s in (-1, 1): [F('SPOT', (s * (7.35 + 2.62 * i), 14.5, 5.3), (s * (7.35 + 2.62 * i), 17.5, 1.), 60, GO, .3, 125) for i in range(4)]
    F('POINT', (-19.2, 19.05, 3.), None, 26, LE, .15); F('SPOT', (-21.1, 18.9, 2.7), (-21.1, 21, 0), 60, GO, .2, 120)
    # Seitenstraßen und Hof
    for s in (-1, 1): reihe((s * 25, -16 if s > 0 else -8), (s * 25, 17), (s, 0), 15, 6., 8, 1900, OR, 9., 92, .7)
    reihe((-24, -10), (14, -10), (0, -1), 16, 6., 9, 3000, MIL, 9., 98, .8); F('SPOT', (20, -34, 6), (20, -18.5, 9), 3000, MIL, .8, 95); F('SPOT', (1, -17, 6), (14.8, -14, 10), 1900, MIL, .8, 95)
    # Dachhöfe: schwacher Schein aus Oberlichtern, sonst stehen die rückwärtigen Giebel im Schwarzen
    for x in (-9, 9): F('SPOT', (x, 2, 19.2), (x * .5, 9, 20.5), 420, WWS, .5, 130); F('SPOT', (x, -4, 19.2), (0, 0, 19.5), 420, WWS, .5, 130)
    F('SPOT', (-3, 4, 19.4), (14.8, 2, 17.5), 500, WWS, .5, 100); F('SPOT', (3, 4, 19.4), (-14.6, 2, 17.), 500, WWS, .5, 100)
