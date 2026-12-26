# Nach Nachtfotos (Commons): Anzeigerhochhaus_nachts_Baustelle.jpg, Anzeiger_Dämmerung.jpg; ref/anzeiger/foto/anzeiger-nacht.jpg
# Kuppel gelbweiß von unten angestrahlt, elf blauweiße Leuchtlinien auf den Pfeilern der Front, gelbe Schriften, Portale goldhell aus den Laternen, Klinker sonst fast dunkel
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math
KONF = {'r': 80, 'boden': 'nass', 'stadt': 150}
AN = (.66, .78, .9)
FARBE = {'cu': (.24, .46, .36), 'kl': (.155, .078, .062), 'ltr': (1, .36, .015), 'neon': (.14, .80, 1)}
EXP = 2.5
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); GO = (1, .70, .30); GW = (1, .93, .55); CY = (.42, .86, 1)
    # Kuppel: Strahler an den Dachecken und auf der Brüstung, unten hell, zum Scheitel auslaufend
    for sx in (-1, 1):
        for sy in (-1, 1): F('SPOT', (sx * 10.3, sy * 11.1, 39.3), (sx * 5.6, sy * 5.8, 46), 3400 if sy < 0 else 2200, GW, .3, 120)
    for sx in (-1, 1):
        for sy in (-1, 1): F('SPOT', (sx * 19, sy * 20, 41), (sx * 3, sy * 3, 45.5), 9000, GW, .5, 50)
    for a in range(4): t = a * math.pi / 2; F('SPOT', (30 * math.cos(t), 30 * math.sin(t), 50), (0, 0, 48), 3000, (.86, 1, .80), .5, 34)
    # Portale: Licht der Laternen auf den Stufen und in der Tiefe
    for i in range(7):
        x = (3 - i) * 4.56; y = -12.2 if abs(i - 3) < 3 else -11.7
        F('POINT', (x, y - 1.15, 6.1), None, 210, GO, .15); F('POINT', (x, y + 1.1, 4.6), None, 130, GO, .15); F('POINT', (x, y + .9, 2.4), None, 80, GO, .15)
    # Widerschein der Leuchtlinien auf der Front
    for z in (17, 24, 31): [F('SPOT', (x, -16.5, z), (x, -12.2, z), 170, CY, .8, 130) for x in (-8, 0, 8)]
    # übrige Seiten: Straßenlicht von unten, zurückhaltend
    reihe((-16, 12.4), (16, 12.4), (0, 1), 13, 1., 11, 2300, MIL, 9., 95)
    for s in (-1, 1): reihe((s * 16.1, -12), (s * 16.1, 12), (s, 0), 13, 1., 11, 2300, MIL, 9., 95); F('SPOT', (s * 30, 2, 20), (s * 11.4, 4, 30), 2600, WWS, .5, 60)
    F('SPOT', (0, 32, 20), (0, 12.4, 30), 3000, WWS, .5, 70)
    reihe((16, -12.2), (-16, -12.2), (0, -1), 15, 1., 9, 1500, MIL, 8., 95)
