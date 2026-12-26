# Nach Abendfoto (Commons): 2021-10-07_An_der_Börse_2_(Hannover).JPG: Fassade ohne Strahler, das Licht kommt golden aus dem Treppenaufgang (vier Wandleuchten nach oben und unten, leuchtender Handlauf)
# Laternen vor dem Haus: Kandelaber auf den Tagfotos zu sehen; Stärke und Seitenlicht geschätzt, ein echtes Nachtfoto des ganzen Hauses fand sich nicht
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math
KONF = {'r': 75, 'boden': 'nass', 'stadt': 150}
AN = (.6, .76, .92)
FARBE = {'gold': (.80, .47, .08), 'sg': (.47, .385, .27), 'st': (.44, .37, .275), 'plg': (.58, .50, .345), 'blei': (.125, .12, .115), 'btb': (.02, .07, .20)}
EXP = 2.7
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); GO = (1, .56, .17)
    # Treppenaufgang
    for y in (13., 12.2, 11.4, 10.6): F('SPOT', (-.80, y, 3.56), (-.93, y, 4.9), 34, GO, .04, 100); F('SPOT', (-.80, y, 3.16), (-.93, y, 1.6), 46, GO, .04, 100)
    F('POINT', (.2, 11.2, 4.1), None, 42, GO, .25); F('POINT', (.1, 12.9, 3.6), None, 26, GO, .2); F('SPOT', (0, 13.3, 3.8), (0, 16.4, 0), 90, GO, .2, 110)
    # Vorplatz: zwei Kandelaber (auf den Tagfotos etwa bei der zweiten und sechsten Achse), Rest Straßenlicht
    for x in (-6.4, 6.6): F('SPOT', (x, 23, 4.6), (x * .95, 14.4, 4.2), 1250, MIL, .5, 125)
    reihe((-16, 14.4), (16, 14.4), (0, 1), 24, 6., 7., 1050, MIL, 11., 80, .8)
    for s in (-1, 1): F('SPOT', (s * 1.75, 19, 12.6), (s * .4, 14.5, 14.8), 150, WWS, .3, 60)
    for s in (-1, 1): F('SPOT', (s * 25, 25, 5), (s * 16.8, 14.6, 9), 1500, MIL, .6, 50)
    # Seiten und Rückseite: Hoflicht
    for s in (-1, 1): reihe((s * 16.5, -10), (s * 16.5, 14), (s, 0), 14, 5., 5., 800, MIL, 8.5, 100, .6)
    reihe((-16, -11.5), (16, -11.5), (0, -1), 15, 5., 5., 800, MIL, 11., 100, .6)
