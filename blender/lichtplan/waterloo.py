"""Waterloosäule nach Nachtfotos (haz.de "Stadt Hannover rückt die Waterloosäule ins rechte Licht", calenberger-neustadt.de): Sockel und Schaft gleichmäßig goldgelb von unten, Kapitell noch goldgelb, Aufsatz und Viktoria kühlweiß von der Plattform aus."""
import math
from licht import werkzeug
KONF = {'r': 60, 'boden': 'nass', 'stadt': 150}
AN = (.6, .8, .92)
FARBE = {'cu': (.42, .66, .56), 'sg': (.60, .455, .245), 'st': (.55, .43, .255), 'iron': (.05, .075, .07)}
EXP = 2.3
KARTE = 1.
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .71, .30); K = (.84, 1, .95)
    for a in range(4):       # Strahler innerhalb der Einfriedung: Achsen für den Sockel, Ecken für den Schaft
        t = a * math.pi / 2; k, m = math.cos(t), math.sin(t); F('SPOT', (8.2 * k, 8.2 * m, .95), (2.4 * k, 2.4 * m, 4.6), 620, G, .4, 100)
        t += math.pi / 4; k, m = math.cos(t), math.sin(t)
        F('SPOT', (10.2 * k, 10.2 * m, 1.), (1.6 * k, 1.6 * m, 14), 3600, G, .3, 58); F('SPOT', (11.2 * k, 11.2 * m, 1.1), (1.5 * k, 1.5 * m, 28), 19500, G, .3, 28)
        F('SPOT', (3.45 * k, 3.45 * m, 36.75), (1.3 * k, 1.3 * m, 39.), 130, K, .12, 95); F('SPOT', (3.72 * k, 3.72 * m, 37.95), (.35 * k, .35 * m, 44.3), 1300, K, .1, 44)
        F('SPOT', (24 * k, 24 * m, 33), (0, 0, 44), 5200, K, .4, 13)
        F('SPOT', (17 * k, 17 * m, 4.6), (2. * k, 2. * m, 11.5), 4200, G, .4, 42)      # über das Gesims hinweg auf Kranz und Schaftfuß
    for a in range(4):       # Stufen der Terrasse: schwaches Platzlicht von außen, sonst fast schwarz
        t = a * math.pi / 2; k, m = math.cos(t), math.sin(t)
        for v in (-6, 6): F('SPOT', (17 * k - v * m, 17 * m + v * k, 5.5), (9.6 * k - v * m, 9.6 * m + v * k, .8), 330, (1, .72, .46), 1.6, 125)
