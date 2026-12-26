"""Nazarethkirche: kein Nachtfoto gefunden, nur eine Aufnahme in der Dämmerung ohne Anstrahlung (Commons: Nazareth_church_Sallstrasse_Krausenstrasse_…, nur angesehen). Licht zurückhaltend geraten:
Straßenlaternen der Kreuzung Sallstraße/Krausenstraße, Portal im Laternenschein, Turm mild von den Nachbardächern, Uhren lesbar."""
import math
from licht import werkzeug, NAT, HAL, WWS
KONF = {'r': 80, 'boden': 'nass', 'stadt': 150}
AN = (.58, .8, .95)
FARBE = {'glh': (.028, .040, .052), 'dq': (.205, .165, .12), 'dh': (.36, .29, .20), 'sd': (.37, .295, .205), 'tl': (.40, .115, .055), 'uhrg': (.075, .19, .155), 'kbr': (.15, .09, .062), 'sl': (.10, .085, .07), 'blei': (.13, .115, .10), 'rk': (.30, .14, .095)}
EXP = 2.6
KARTE = 1.
def plan(c, d):
    F, reihe = werkzeug(c, d); O, T, M = (1, .64, .30), (1, .74, .44), (1, .80, .55); tx, ty = -19.1, -9.
    # Kreuzung im Westen und Norden
    for y in (-16, -3, 11): F('SPOT', (-44, y, 6.), (-23.4, y * .55, 9), 5600, O, .4, 85)
    reihe((10, -12.2), (-13, -12.2), (0, -1), 17, 6., 8.5, 4300, O, 8., 100)
    F('SPOT', (-27.5, .7, 5.), (-23.6, .7, 2.6), 330, T, .2, 110)
    # Hofseite im Süden, Osten
    reihe((-20, 9.), (11, 9.), (0, 1), 16, 6., 8, 3500, O, 9., 105)
    for a in (-.8, 0., .8): F('SPOT', (12 + 29 * math.cos(a), -1.5 + 29 * math.sin(a), 6.5), (14 + 4 * math.cos(a), -1.5 + 5 * math.sin(a), 8.5), 5000, O, .4, 85)
    # Turm: Schaft, Glockengeschoss, Steinhaube
    for p, q in (((-52, -20, 12), (-23, -9, 24)), ((-30, -42, 12), (-19, -13, 24))): F('SPOT', p, q, 13500, T, .6, 48)
    F('SPOT', (10, -18, 20), (-15, -9, 27), 9000, T, .6, 46); F('SPOT', (-5, 16, 26), (-18, -6, 28), 8000, T, .6, 38)
    for a in range(4): t = math.pi / 4 + a * math.pi / 2; F('SPOT', (tx + 27 * math.cos(t), ty + 27 * math.sin(t), 28), (tx, ty, 39), 12500, M, .6, 40)
