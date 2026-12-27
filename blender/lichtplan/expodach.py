# Dämmerungsfoto Expo_2000_Dach_Holzkonstruktion.jpg (Wikimedia Commons, nur angesehen): je Kragträger eine helle Leuchte nahe am Stützenkopf, Gitterschalen warm vom Licht darunter, Stahlköpfe dunkel. Hermesturm nachts: kein Foto, zurückhaltend
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math
KONF = {'r': 150, 'boden': 'nass', 'stadt': 250}
AN = (.45, .65, .88)
FARBE = {'hex:7a4f2e': (.30, .165, .075), 'hex:a9774a': (.46, .27, .125), 'hex:5c3a22': (.20, .105, .05), 'ws': (.55, .55, .53), 'rot': (.36, .06, .035)}
EXP = 2.1
KARTE = 1.0
M_ = [(x, y) for x in (-39.85, 0.) for y in (-59.75, -19.9, 19.95, 59.8)] + [(39.85, -59.75), (39.85, -19.9)]
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .76, .46)
    for x, y in M_:
        for a in range(4):
            t = math.pi / 4 + a * math.pi / 2; cx, cy = math.cos(t), math.sin(t); F('SPOT', (x + 5.2 * cx, y + 5.2 * cy, 9.2), (x + 14 * cx, y + 14 * cy, 24), 1500, G, .5, 118); F('SPOT', (x + 14 * cx, y + 14 * cy, 9.4), (x + 15.5 * cx, y + 15.5 * cy, 24), 3000, G, .6, 142)       # Unterseite der Schalen
            t = a * math.pi / 2; cx, cy = math.cos(t), math.sin(t); F('SPOT', (x + 6.2 * cx, y + 6.2 * cy, .5), (x + 1.8 * cx, y + 1.8 * cy, 10), 620, G, .3, 78); F('POINT', (x + 5.9 * cx, y + 5.9 * cy, 20.6), None, 70, (1, .90, .72), .15)
    hx, hy = -100.2, -4.4
    for a in range(6): t = a * math.pi / 3; F('SPOT', (hx + 13 * math.cos(t), hy + 13 * math.sin(t), .6), (hx, hy, 26), 9000, (1, .93, .82), .5, 34); F('SPOT', (hx + 5.6 * math.cos(t), hy + 5.6 * math.sin(t), 64.7), (hx + 2.5 * math.cos(t), hy + 2.5 * math.sin(t), 68.4), 160, (1, .93, .82), .2, 120)
    F('SPOT', (hx + 30, hy + 16, 9), (hx, hy, 52), 26000, (1, .93, .82), .8, 26); F('SPOT', (hx - 22, hy + 26, 9), (hx, hy, 52), 26000, (1, .93, .82), .8, 26)
    for x, y in ((-90, 40), (-90, -50), (-62, 60), (45, 30), (60, 40), (30, 88), (-70, 0), (-66, -40), (75, -30), (75, -66)): F('SPOT', (x, y, 8), (x, y, 0), 1500, MIL, .6, 130)
