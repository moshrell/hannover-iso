# Kein Nachtfoto gefunden: Licht plausibel. Warm unter den Vordächern, Turm von unten je Dachkranz, Quan Âm hell im Teich, Klosterflügel zurückhaltend
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math
KONF = {'r': 95, 'boden': 'nass', 'stadt': 170}
AN = (.5, .7, .9)
FARBE = {'plg': (.56, .44, .25), 'plo': (.60, .33, .11), 'kbr': (.085, .055, .045), 'blau': (.17, .23, .33), 'gb': (.42, .27, .12), 'tl': (.24, .06, .035)}
EXP = 2.2
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .70, .36); xm, yn = .8, -19.7
    for x in (-9, -5, 5, 9): F('SPOT', (xm + x, yn - 5.6, 2.6), (xm + x * .8, yn, 9.5), 640, G, .3, 95)
    F('SPOT', (xm, yn - 5.8, 2.7), (xm, yn, 13.5), 1100, G, .3, 70)
    for x in (-2.2, 0, 2.2): F('POINT', (xm + x, yn + 1., 7.9), None, 115, (1, .62, .28), .2)
    for s in (-1, 1): F('POINT', (xm + s * 6.6, yn - 1.2, 7.4), None, 70, G, .15)
    for x in (-6, 0, 6): F('POINT', (xm + x, yn - 3.4, 1.3), None, 60, (1, .45, .25), .2)
    # Turm: vom Boden und auf jedem Dachkranz
    tx, ty, w = -15.3, -26.4, math.radians(-29.8)
    for i in range(8):
        t = w + i * math.pi / 4 + math.pi / 8 * 0; c_, s_ = math.cos(t), math.sin(t)
        F('SPOT', (tx + 8.5 * c_, ty + 8.5 * s_, .5), (tx + 2.7 * c_, ty + 2.7 * s_, 5.5), 620, G, .3, 80)
        for z, r, p in ((8.6, 4.0, 230), (14.9, 3.7, 210), (19.6, 3.35, 130)): F('SPOT', (tx + r * c_, ty + r * s_, z), (tx + 2.2 * c_, ty + 2.2 * s_, z + 3.2), p, G, .15, 120)
        if i % 2: F('SPOT', (tx + 17 * c_, ty + 17 * s_, 9), (tx, ty, 21.8), 2600, (1, .80, .55), .5, 26)
    # Quan Âm
    for a in (-2.4, -.75, .75, 2.4): F('SPOT', (-1.8 + 4.3 * math.sin(a), yn - 13.6 - 4.3 * math.cos(a), 1.), (-1.8, yn - 13.6, 4.2), 210, (1, .93, .80), .2, 60)
    # Hof und Flügel
    for x, y in ((14, -30), (-6, -44), (12, -44), (-26, -34)): F('SPOT', (x, y, 5.5), (x * .8, y * .85, 0), 620, MIL, .5, 120)
    reihe((-30, -14), (-7, 26), (-.87, .5), 11, 5.5, 5, 950, MIL, 11., 100, .6); reihe((-2, 25), (29, 8), (.48, .88), 11, 5.5, 5, 950, MIL, 11., 100, .6)
    for y in (-14, -6): F('SPOT', (26, y, 5.5), (13.5, y, 4), 800, MIL, .5, 90)
