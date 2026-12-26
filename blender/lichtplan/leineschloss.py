"""Leineschloss: nach Nachtfotos (Commons: "Hannover Landtag-2014", "Leineschloss parliament building Leine river Mitte Hannover Germany"): Portikus und Giebel goldgelb angestrahlt, Türen und Säle hell, Leineseite mild gelb, Loggia weißgrün von innen. Plenarbau, Vorhof und Straßenflügel ohne Nachtfoto geschätzt."""
import numpy as np
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 130, 'boden': 'nass', 'stadt': 200}
AN = (.58, .76, .9)
FARBE = {'kbr': (.13, .10, .092)}      # Blechdächer im Betrachter graubraun statt rot
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .66, .28); L = (1, .72, .38)
    # Portikus zur Leinstraße
    reihe((39, 22), (39, 48.6), (1, 0), 15, .9, 11, 6200, G, 6.7, 85)
    for y in (25, 35.3, 45.6): F('SPOT', (66, y, 7), (39, y, 19), 10500, G, .6, 34)
    for y in np.arange(25.4, 46, 4.95): F('SPOT', (36.2, y, 2.9), (32.6, y, 10.5), 820, G, .25, 115)
    for y in (30.35, 35.3, 40.25): F('POINT', (33.6, y, 6.2), None, 120, (1, .86, .62), .3)
    for y in (19., 54.3): F('SPOT', (42, y, .8), (31.4, y, 9), 1700, G, .3, 70)       # Zwischenbauten
    # Straßenflügel und Eckbau
    reihe((36.8, -20), (36.8, 16), (1, 0), 12, .8, 10, 1800, L, 7.2, 90); reihe((17.5, -21.2), (36.5, -21.2), (0, -1), 12, .8, 10, 1900, L, 6.4, 90)
    for x in (20.6, 25.8, 31): F('POINT', (x, -22.4, 3.2), None, 90, (1, .76, .44), .2)
    # Vorhof
    reihe((16, -21), (-18, -21), (0, -1), 13, .8, 8, 2300, L, 8.5, 90); F('POINT', (-1.5, -23.4, 3.1), None, 170, (1, .76, .44), .2)
    # Leineseite
    reihe((-31.2, -26), (-31.2, -5), (-1, 0), 15, .8, 8, 3300, L, 7., 88); reihe((-31.2, 17), (-31.2, 37), (-1, 0), 15, .8, 8, 3300, L, 6.7, 88); reihe((-36.4, -3), (-36.4, 15), (-1, 0), 13, .8, 6, 2100, L, 6., 88)
    for y in np.arange(-1.9, 15, 2.6): F('POINT', (-36.15, y, 11.3), None, 26, GRN, .1)
    reihe((-36.4, -38), (-36.4, -26), (-1, 0), 14, .8, 8, 3000, L, 6., 88)
    reihe((-35.8, 37.5), (-37.2, 50), (-1, 0), 14, .8, 9, 3300, L, 6., 88); reihe((-36.5, 51), (-22, 53), (-.13, 1), 13, .8, 9, 3300, L, 7., 88)
    w, m = np.array((.2234, -.9747)), np.array((.9747, .2234)); o = np.array((-28.4, -34.))
    P = lambda u, v: tuple(o + w * u + m * v)
    reihe(P(6, -7), P(50, -7), tuple(-m), 14, .8, 8, 2900, L, 7.4, 88); reihe(P(50, -7), P(50, 7), tuple(w), 13, .8, 9, 2600, L, 7., 88); reihe(P(9, 7), P(50, 7), tuple(m), 13, .8, 8, 2300, L, 8.2, 90)
    # Plenarbau: heller Marmor, neutralweiß und schwächer
    reihe((31, 59), (31, 85), (1, 0), 12, .7, 8.5, 1500, WWS, 8.6, 90); reihe((-19, 86), (30, 86), (0, 1), 12, .7, 8.5, 1500, WWS, 8.2, 90); reihe((-20.4, 60), (-20.4, 85), (-1, 0), 11, .7, 8, 1200, WWS, 8., 90)
    for x in (-8, 8): F('POINT', (x, 4, 3), None, 420, L, .4)       # Innenhof
    for x in (0, 13): F('POINT', (x, 34, 17.5), None, 160, (.80, .95, 1), .5)      # Glasdach
