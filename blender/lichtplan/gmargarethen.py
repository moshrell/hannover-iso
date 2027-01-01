"""Margarethenkirche Gehrden. Nach acht Nachtfotos von Stepan (01.01.2027) und Supermond_Gehrden.jpg (Commons): der verputzte Treppengiebel steht ringsum hell im Flutlicht, der Turmschaft darunter fällt schnell ins Dunkel; das Westportal wird von zwei Bodenstrahlern steil von unten beleuchtet; Anbau und Ostteil der Südseite liegen im warmen Licht einer Wegleuchte im Südosten, die Nordseite im schwächeren Licht einer zweiten Leuchte; die Südwand mit den großen Fenstern bleibt dunkel.
Geraten: Ostgiebel."""
import math
from licht import werkzeug
KONF = {'r': 60, 'boden': 'nass', 'stadt': 130}
AN = (.35, .65, .9)
FARBE = {'rst': (.52, .405, .245), 'hs': (.44, .345, .225), 'plg': (.70, .60, .40), 'kbr': (.20, .125, .085), 'sd': (.50, .41, .30)}
EXP = 2.4
KARTE = 1.6
def plan(c, d):
    F, reihe = werkzeug(c, d); G, O, W = (1, .74, .40), (1, .70, .38), (1, .84, .60); tx, ty = -11.95, -1.7
    # Giebel West und Ost, Dachflächen, Dachreiter
    for s in (-1, 1): F('SPOT', (-46, ty + s * 13, 9), (-17, ty + s * 1.2, 21.3), 12500, G, .6, 25)
    for s in (-1, 1): F('SPOT', (tx - 4, ty + s * 34, 10), (tx, ty + s * 3, 19), 10000, G, .6, 30); F('SPOT', (tx - 18, ty + s * 26, 13), (tx, ty, 28.5), 8500, G, .5, 24)
    F('SPOT', (12, ty, 15.2), (-7, ty, 21), 4000, G, .4, 50); F('SPOT', (20, ty, 15), (tx, ty, 29), 6500, G, .5, 24)
    # Turmschaft: nur schwaches Streulicht vom Platz
    for y in (-9.5, 6.1): F('SPOT', (-31, y * 1.4, 4.2), (-17, y * .6, 5.5), 650, O, .4, 85)
    F('SPOT', (-12.5, 16, 4.), (-12, 3.9, 7), 500, O, .4, 80); F('SPOT', (-12.5, -19, 4.), (-12, -7.3, 7), 600, O, .4, 80)
    # Westportal: zwei Bodenstrahler vor den Türpfosten
    for s in (-1, 1): F('SPOT', (-17.95, ty + s * .95, .12), (-16.62, ty + s * .55, 3.6), 430, W, .08, 88)
    # Wegleuchte im Südosten: Anbau mit den zwei Türen, Südwand des Chors
    F('SPOT', (22.5, 14.5, 4.4), (13.8, 6.5, 3.6), 3400, W, .25, 62); F('SPOT', (24, 11, 4.4), (15, 4.8, 8.5), 1100, W, .25, 50)
    # Südwand: fast dunkel, nur schwaches Licht; Ostgiebel; Nordseite
    F('SPOT', (5, 30, 5), (5, 10.4, 4), 1500, O, 1., 60); F('SPOT', (-4, 16, 3.), (-4, 5, 3), 350, O, .3, 66)
    F('SPOT', (31, ty, 4.4), (15.6, ty, 6), 2400, O, .4, 60)
    F('SPOT', (16, -21, 4.4), (8, -10, 3.5), 3000, W, .3, 72); F('SPOT', (-3, -20, 4.4), (-1, -7, 4), 1000, O, .3, 70)
