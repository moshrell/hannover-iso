# Nach dem Nachtfoto Busstop_Königsw_Platz_nachts.jpg (Wikimedia Commons, nur angesehen): kühle Strahler auf dem Sockel, weiße Dachunterseite hell, Gitter gelbgrün, Sockel im warmen Straßenlicht
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 20, 'boden': 'nass', 'stadt': 60}
AN = (.5, .7, .9)
EXP = 2.0
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); W = (.88, 1, .74)
    for x, y in [(s * 4.55, y) for s in (-1, 1) for y in (-2.4, 0, 2.9)] + [(-1.6, -2.75), (1.6, -2.75)]: F('SPOT', (x, y, 1.26), (x * .72, y * .72, 3.6), 135, W, .06, 135)
    for x in (-2, 2): F('POINT', (x, .4, 2.7), None, 70, W, .25)
    for x, y in ((-9, 9), (8, 10), (12, -4), (-12, -6), (0, -11)): F('SPOT', (x, y, 6), (x * .3, y * .3, .8), 640, MIL, .5, 80)
