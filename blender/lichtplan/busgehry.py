# Nach dem Abendfoto BUSSTOPS_Braunschweiger_Platz_Bischofsholer_Damm (Wikimedia Commons, nur angesehen): kühles Abendlicht auf den Tafeln, warmer Schein der Straßenlaternen an beiden Enden und unter dem Dach
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 20, 'boden': 'nass', 'stadt': 60}
AN = (.5, .7, .9)
EXP = 2.1
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); K, G = (.80, .88, 1), (1, .70, .36)
    for x in (-6, 0, 6): F('SPOT', (x, 10, 6.5), (x * .5, .8, 4.0), 560, K, .6, 72); F('SPOT', (x, -11, 6.5), (x * .5, -1, 3.4), 460, K, .6, 72)
    for s in (-1, 1): F('SPOT', (s * 10.5, 3, 5.2), (s * 4.2, .3, 2.9), 900, G, .3, 62)
    for x in (-2, 1.6): F('SPOT', (x, .3, .5), (x * .8, -.2, 4.6), 230, G, .2, 120)
    F('SPOT', (0, 4.6, .5), (0, .8, 4.2), 420, G, .3, 95); F('SPOT', (7.6, 2.5, 5), (5.9, -1.1, 1.6), 200, WWS, .3, 70)
