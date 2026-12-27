# Nach den Nachtfotos der Lichtinszenierung vom 31.05.2025 („#Expo2000revisited“, hylive.de/baudokumentation, Drohne 175 und 203, nur angesehen): Erdgeschoss weiß, 1. OG bernstein, 2. OG rot, Waldgeschoss hellgrün, oben eisblau
# Es war eine Inszenierung für das Jubiläum; ob das Haus heute jede Nacht so leuchtet, ist nicht belegt
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math
KONF = {'r': 85, 'boden': 'nass', 'stadt': 160}
AN = (.5, .72, .9)
FARBE = {'rot': (.34, .028, .022), 'gelb': (.60, .33, .02), 'be': (.50, .50, .48), 'ws': (.68, .68, .66), 'grf': (.10, .14, .07), 'tm': (.055, .062, .066)}
EXP = 2.1
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); cx = -3.35; W, A, R, L, B = (1, .90, .76), (1, .50, .05), (1, .035, .03), (.42, 1., .06), (.16, .62, 1.)
    P = [(cx + x, y) for x in (-12.4, -4.2, 4.2, 12.4) for y in (-12.8, -4.3, 4.3, 12.8) if abs(x) > 5 or abs(y) > 5]
    for x, y in P:
        F('POINT', (x, y, .9), None, 260, W, .3); F('POINT', (x, y, 7.9), None, 330, A, .3); F('POINT', (x, y, 11.6), None, 520, R, .3)
        for z in (29.2, 33.1): F('POINT', (x, y, z + 2.2), None, 420, B, .3)
    for x, y in ((-15.6, -12.4), (-15.4, -2.8), (-15.6, 5.8), (-15.2, 13), (-5.6, -13.4), (4.8, -13.2), (8.8, -6.4), (-7, 1.4), (-4.4, 13.1), (3.6, 13.2), (-1, -5), (-10, 8)): F('SPOT', (x - .9, y - .9, 16.6), (x + .3, y + .3, 26.5), 1500, L, .3, 120)
    for x, y in ((-10, -9), (-10, 9), (3, -9), (0, 0)): F('POINT', (x, y, 19.), None, 620, L, .5)
    for y in (-10, 0, 10): F('SPOT', (-34, y, 6), (-20, y, .2), 520, MIL, .5, 110)
    for x in (-14, 0, 14): F('SPOT', (x, -31, 6), (x, -17, .4), 480, MIL, .5, 110); F('SPOT', (x, 31, 6), (x, 17, .4), 480, MIL, .5, 110)
    reihe((19.5, -2), (19.5, 16), (1, 0), 13, 5.5, 9, 1300, MIL, 9., 95, .6)
