"""Heinz von Heiden Arena. Nach dem Nachtluftbild vom 06.02.2018 (euroluftbild, ID 356041, nur angesehen): Flutlicht am Innenrand des Daches taucht Rasen und Ränge in kaltes Weiß, der Folienring schimmert grau, das äußere Dach bleibt schwarz, unter der Dachkante läuft ein heller Streifen aus dem Inneren, Ostfassade mit einzelnen hellen Fenstern, Eingang grünlich weiß, Schrift auf dem Dach leuchtet. Schriftfarbe rot nach Fotos ab 2022 (nachts so angenommen)."""
import math
from licht import werkzeug
KONF = {'r': 185, 'boden': 'nass', 'stadt': 300}
AN = (.5, .7, .88)
FARBE = {'mem': (.27, .225, .155), 'glm': (.33, .37, .38), 'dark': (.026, .028, .030), 'be': (.44, .42, .38), 'dbr': (1, .03, .02), 'scw': (.022, .024, .026)}
EXP = 2.1
KARTE = .8
def plan(c, d):
    F, reihe = werkzeug(c, d); W = (.90, .96, 1.); N = (1, .93, .80); cx, cy = 1.5, 11.5
    def P(a, b, t, n=2.25): k, s = math.cos(t), math.sin(t); return cx + a * math.copysign(abs(k) ** (2 / n), k), cy + b * math.copysign(abs(s) ** (2 / n), s)
    # Flutlicht vom Innenrand des Daches: auf den Rasen und auf die gegenüberliegenden Ränge
    for i in range(20):
        t = 2 * math.pi * (i + .5) / 20; x, y = P(66., 46.6, t, 2.8); h = 25.2 + 3 * abs(math.sin(t)) ** 1.5; ex, ey = P(25, 16, t); F('SPOT', (x, y, h), (ex, ey, 0), 15000, W, .5, 82)
        rx, ry = P(88, 71, t, 2.6); F('SPOT', (cx + (x - cx) * .74, cy + (y - cy) * .74, 24.5), (rx, ry, 11.5), 8500, W, .6, 84)
    # Folienring von oben gestreift, damit er wie von innen beleuchtet wirkt
    for i in range(56): t = 2 * math.pi * (i + .5) / 56; x, y = P(75., 56.5, t, 2.7); rx, ry = P(77.5, 59.3, t, 2.6); F('SPOT', (x, y, 40.5 + 2.6 * abs(math.sin(t)) ** 1.5), (rx, ry, 27), 1150, W, 1.6, 92)
    # Lichtstreifen unter der Dachkante und Umgang darunter
    for i in range(44):
        t = 2 * math.pi * (i + .5) / 44; x, y = P(106., 89., t); ix, iy = P(96., 79., t); F('SPOT', (x, y, 21.7), (ix, iy, 5.), 900, N, .4, 100)
        if not (13 <= (t / (2 * math.pi) * 96) <= 35): x, y = P(105., 88., t); F('POINT', (x, y, 5.6), None, 190, N, .25); F('POINT', (x, y, 10.4), None, 170, N, .25)
    # Ostseite: Vorplatz und Eingang
    for x in (-62, -44, -26, 26, 44, 62): yy = P(118, 101, math.acos(max(-1, min(1, x / 118))))[1]; F('SPOT', (cx + x, yy + 12, 5.), (cx + x * .97, yy - 7, 9), 1500, N, .4, 92)
    for x in (-7, 0, 7): F('SPOT', (cx + x, cy + 112, 5.), (cx + x, cy + 101, 8.5), 1000, (.88, 1, .86), .3, 86); F('POINT', (cx + x, cy + 103.2, 5.2), None, 170, (.86, 1, .84), .2)
    # übrige Außenseite: Wegelaternen
    for i in range(18):
        t = math.pi + math.pi * (i + .5) / 18 * 1.0; x, y = P(134, 117, t); tx, ty = P(111, 94, t); F('SPOT', (x, y, 5.), (tx, ty, 8), 1300, (1, .74, .44), .4, 90)
