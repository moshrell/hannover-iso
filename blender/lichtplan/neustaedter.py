# Neustädter Hof- und Stadtkirche: kein Nachtfoto gefunden, Licht zurückhaltend geraten (Platzlaternen und mildes Flutlicht auf Saal und Turm, Saalfenster von innen warm)
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math
KONF = {'r': 100, 'boden': 'nass', 'stadt': 175}
AN = (.8, .92, .99)
FARBE = {'sg': (.66, .49, .27), 'oc': (.68, .44, .20), 'dq': (.27, .20, .13), 'kbr': (.135, .083, .06), 'cu': (.33, .57, .45)}
EXP = 2.5
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); W = (1, .67, .35); T = (1, .72, .42); x, y = -24.6, -.3       # Turmachse
    # Längsseiten schräg von unten: die Strebepfeiler werfen Schatten
    reihe((-12, 10.2), (22, 10.2), (0, 1), 9, .8, 7.5, 2500, W, 8.5, 95); reihe((22, -10.8), (-12, -10.8), (0, -1), 9, .8, 7.5, 2300, W, 8.5, 95)
    for s in (-1, 1): F('SPOT', (-17.3, s * 27, .8), (-17.3, s * 15.6, 7.5), 3000, W, .4, 85); F('SPOT', (-31, s * 24, .8), (-22, s * 12, 7), 2600, W, .4, 80)
    for k in (-8, 0, 8): F('SPOT', (42, k, .8), (29, k * .7, 10), 3000, W, .4, 85)
    # Turmschaft: vom Platz und von den Dächern
    F('SPOT', (-50, -12, 1.2), (-29.5, y, 15), 13500, T, .5, 60); F('SPOT', (-50, 12, 1.2), (-29.5, y, 15), 13500, T, .5, 60)
    for s in (-1, 1): F('SPOT', (-36, s * 42, 8), (x, s * 4, 25), 26000, T, .6, 44); F('SPOT', (-62, s * 26, 10), (x, y, 33), 34000, T, .8, 34)
    F('SPOT', (0, 0, 28), (x, y, 36), 9000, T, .5, 48)
    for k in (-1, 1): F('SPOT', (-44, y + k * 9, .8), (-29.5, y + k * 2, 5), 2300, T, .4, 70)
    for k in (-1, 1): F('SPOT', (6, k * 44, 30), (6, k * 5, 18), 9000, W, .8, 62)       # Dachflächen, schwach
    # Achteck und Helm
    for a in range(4): t = math.pi / 4 + a * math.pi / 2; F('SPOT', (x + 34 * math.cos(t), y + 34 * math.sin(t), 27), (x, y, 47), 30000, (1, .82, .58), .7, 36)
    for a in range(4): t = a * math.pi / 2; F('SPOT', (x + 24 * math.cos(t), y + 24 * math.sin(t), 44), (x, y, 60), 11000, (1, .86, .66), .5, 36)
    F('SPOT', (-31.6, y, .9), (-29.4, y, 3.4), 90, WWS, .15, 120); F('POINT', (-22.4, -13.2, 2.4), None, 60, (1, .7, .36), .12)
