"""Christuskirche nach Abend- und Nachtfotos (Commons: Christuskirche_church_…_southwestern_side_illumination_A bis D, …_illumination_01 und _02, nur angesehen):
unten Natriumlicht der Platzlaternen, das bis zur Traufe ausläuft; Achteck und Fuß des Helms warmweiß angestrahlt, Spitze dunkel, aber lesbar; Fenster fast alle dunkel, nur das westliche der Nordseite hell."""
import math
from licht import werkzeug, NAT, HAL, WWS
KONF = {'r': 95, 'boden': 'nass', 'stadt': 170}
AN = (.8, .92, .97)
FARBE = {'glh': (.028, .040, .052), 'kl': (.115, .068, .045), 'sl': (.088, .070, .056), 'bk': (.315, .108, .052), 'bkd': (.215, .072, .038), 'dh': (.27, .235, .165), 'blei': (.135, .118, .10)}
EXP = 2.45
KARTE = .5
def plan(c, d):
    F, reihe = werkzeug(c, d); O, N, T = (1, .56, .20), (1, .64, .32), (1, .80, .54); x0, y0 = -18.9, -.5
    # Platzlaternen im Süden und Westen: unten hell, nach oben auslaufend
    reihe((-24, 9.6), (1, 9.6), (0, 1), 13, 4.6, 5.5, 2900, O, 8.4, 125); reihe((2, 16.4), (17, 16.4), (0, 1), 12, 4.6, 5.5, 2700, O, 7.5, 125)
    for y in (-13, 0, 13): F('SPOT', (-44, y - .5, 4.6), (-29, y * .4 - .5, 8), 3400, O, .4, 100)
    F('SPOT', (-37, 21, 4.6), (-25, 8, 7), 2600, O, .4, 105)
    # Straße im Norden: etwas neutraler und gleichmäßiger, Osten vom Klagesmarkt
    reihe((17, -13), (-24, -13), (0, -1), 17, 7.5, 9, 4300, N, 10., 115)
    for a in (-.9, 0., .9): F('SPOT', (18 + 27 * math.cos(a), -.5 + 27 * math.sin(a), 7.), (20 + 4 * math.cos(a), -.5 + 5 * math.sin(a), 9), 7000, N, .4, 95)
    # Turm: Schaft von den Dächern und vom Platz, Achteck und Helmfuß warmweiß
    F('SPOT', (-46, -9, 5), (-24, y0, 23), 8500, N, .5, 48); F('SPOT', (-46, 8, 5), (-24, y0, 23), 8500, N, .5, 48)
    for s in (-1, 1): F('SPOT', (x0 - 3, y0 + s * 31, 14), (x0, y0 + s * 4, 27), 7000, N, .5, 44)
    for a in range(4): t = math.pi / 4 + a * math.pi / 2; F('SPOT', (x0 + 25 * math.cos(t), y0 + 25 * math.sin(t), 27), (x0, y0, 42), 13000, T, .6, 44)
    for a in range(4): t = a * math.pi / 2 + .2; F('SPOT', (x0 + 21 * math.cos(t), y0 + 21 * math.sin(t), 34), (x0, y0, 55), 17000, (1, .87, .64), .5, 44)
    # Vorhalle: eine Hängeleuchte
    F('POINT', (-27.4, y0, 6.4), None, 150, (1, .72, .40), .2)
