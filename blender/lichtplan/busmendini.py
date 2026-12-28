# Nach dem Abendfoto BUSSTOPS_Steintor_Alessandro_Mendini (Wikimedia Commons, nur angesehen): keine eigene Anstrahlung, weiches Straßenlicht von beiden Seiten, unter dem Balken heller, Vitrinen leuchten
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 26, 'boden': 'nass', 'stadt': 70}
AN = (.5, .7, .9)
EXP = 2.6
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .78, .50)
    for s in (-1, 1):
        for x in (-11, -4, 4, 11): F('SPOT', (x, s * 15.5, 6.5), (x * .85, s * 7.4, 2.4), 900, G, .5, 88)
        for x in (-8, 0, 8): F('SPOT', (x, s * .4, 6.8), (x, s * 6.2, 2.2), 480, G, .5, 95)
        for x in (-3.8, 0, 3.8): F('POINT', (x, s * 7.0, 2.8), None, 46, (1, .86, .64), .12)
        F('SPOT', (s * 19, 7.2, 6.5), (s * 9.6, 8.2, 2.8), 560, G, .5, 70); F('SPOT', (s * 19, -7.2, 6.5), (s * 9.6, -8.2, 2.8), 560, G, .5, 70)
