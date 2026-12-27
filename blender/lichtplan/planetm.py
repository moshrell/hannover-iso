# Zur Expo 2000 wurde der Körper farbig und wechselnd angestrahlt (Lichtentwurf James Turrell; world-architects.com, neonext.de). Kein Nachtfoto des heutigen Zustands: ob die Farbanlage noch läuft, ist nicht belegt
# Hier als Erinnerung an 2000: Blau, das unten ins Violett läuft; Platz und Hochschule normal warm
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math
KONF = {'r': 115, 'boden': 'nass', 'stadt': 210}
AN = (.42, .6, .85)
FARBE = {'zugs': (.27, .265, .26), 'zugd': (.10, .095, .09), 'schiene': (.40, .40, .41), 'hex:8f4a2c': (.27, .085, .04), 'mil': (1.4, 1.25, .95)}
EXP = 2.2
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); BL, VI = (.06, .22, 1.), (.50, .10, 1.); cx, cy = -.2, -11.
    for i in range(12):
        t = 2 * math.pi * (i + .5) / 12; x, y = math.cos(t), math.sin(t)
        if y > .3: continue
        F('SPOT', (cx + 37 * x, cy + 38 * y, .8), (cx + 18 * x, cy + 20 * y, 15), 11500, VI, .8, 50); F('SPOT', (cx + 45 * x, cy + 46 * y, 7), (cx + 12 * x, cy + 14 * y, 24), 22000, BL, .8, 36)
    for x in (-16, -6, 4, 14): F('SPOT', (x, 16.2, 20.4), (cx + x * .8, cy + 14, 21.5), 4600, BL, .5, 80); F('SPOT', (x, 15.2, 7.5), (cx + x * .9, cy + 14, 13.), 2300, VI, .5, 70)
    for i in range(6): t = math.pi * (i + .5) / 3; F('SPOT', (cx + 11 * math.cos(t), cy + 11 * math.sin(t), .4), (cx + 11 * math.cos(t), cy + 11 * math.sin(t), 8), 750, (.62, .75, 1), .5, 130)
    for x in (-3, 0): F('POINT', (x, 11, 12.7), None, 90, (1, .86, .62), .2)
    reihe((-24, 33), (24, 33), (0, 1), 13, 6.5, 9, 1900, MIL, 12., 95, .8); reihe((-25, 16), (-25, 32), (-1, 0), 14, 6.5, 9, 1900, MIL, 9., 95, .8); reihe((25, 16), (25, 32), (1, 0), 14, 6.5, 9, 1900, MIL, 9., 95, .8); reihe((-24, 15.6), (24, 15.6), (0, -1), 7, .8, 9, 800, WWS, 10., 105, .5)
    for x, y in ((29.5, 6), (30.5, -9), (28, -24), (-27, 2), (-28, -14), (-21, -28)): F('POINT', (x * 1.02, y * 1.02, 9.), None, 420, (1, .90, .70), .3)
