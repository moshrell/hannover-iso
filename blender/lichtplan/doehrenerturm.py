"""Döhrener Turm: kein Nachtfoto gefunden, Licht erfunden (belegt ist nur: der Turm wird vom 15. Oktober bis 1. März nachts angestrahlt, sonst wegen der Wasserfledermäuse nicht, de.wikipedia).
Warme Bodenstrahler rundum, nach oben auslaufend, Fachwerk und Helm im schwächeren Fernlicht."""
import math
from licht import werkzeug
KONF = {'r': 45, 'boden': 'gras', 'stadt': 100}
AN = (.3, .5, .8)
FARBE = {'bk': (.30, .105, .062), 'rz2': (.44, .20, .125), 'bkb': (.12, .05, .038), 'holz': (.055, .036, .026), 'tl': (.42, .115, .05), 'zi': (.27, .08, .042), 'grf': (.085, .125, .04), 'cu': (.34, .58, .47), 'pls': (.60, .52, .40)}
EXP = 2.35
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .74, .45); W = (1, .83, .6)
    for a in range(20, 380, 60):
        t = math.radians(a); k, m = math.cos(t), math.sin(t)
        F('SPOT', (9.5 * k, 9.5 * m, .3), (3.2 * k, 3.2 * m, 4.8), 1050, G, .6, 84); F('SPOT', (20 * k, 20 * m, .8), (1.2 * k, 1.2 * m, 17.2), 6500, W, .8, 30)
    for a in range(50, 410, 90): t = math.radians(a); k, m = math.cos(t), math.sin(t); F('SPOT', (24 * k, 24 * m, 15), (0, 0, 16.6), 4200, W, .8, 32)      # Dachfuß: gegenüberliegende Masten
