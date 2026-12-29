"""Welfenschloss nach Abend- und Nachtfotos: Front (Adobe Stock, blaue Stunde): Sockel und Erdgeschoss hell warmweiß, nach oben auslaufend, die drei Portale goldgelb von innen, einzelne Fenster hell, Türme nur im Restlicht;
Nordseite (Flickr, Korona Photography): gleichmäßig bernsteinfarben von den Parklaternen. Seitenflügel zum Park, Höfe und Neubauten ohne Nachtfoto geschätzt."""
import numpy as np, math
from licht import werkzeug, WWS, MIL
KONF = {'r': 160, 'boden': 'nass', 'stadt': 230}
AN = (.60, .77, .9)
FARBE = {'glh': (.22, .56, .50), 'blei': (.17, .18, .19), 'sl': (.075, .073, .080), 'cu': (.24, .52, .42), 'bk': (.40, .15, .085)}
EXP = 2.4
KARTE = 1.
def plan(c, d):
    F, reihe = werkzeug(c, d); W = (1, .76, .44); G = (1, .62, .24); A = (1, .60, .25); y1 = 44.4; xm = 26.7
    # Front: helle Bodenstrahler
    reihe((-4.6, y1), (12.4, y1), (0, 1), 7, .7, 6, 2300, W, 5.7, 108); reihe((41, y1), (58.6, y1), (0, 1), 7, .7, 6, 2300, W, 5.7, 108); reihe((-30, 42.6), (-5, 42.6), (0, 1), 6.5, .7, 4.5, 1500, W, 6.3, 108); reihe((59, 42.6), (83, 42.6), (0, 1), 6.5, .7, 4.5, 1500, W, 6., 108)
    for x in (-38.5, 91.6): reihe((x - 8, 44.5), (x + 8, 44.5), (0, 1), 9, .7, 7, 2300, W, 8., 105)
    for x in (4, 49.5): F('SPOT', (x, 68, 1.2), (x, y1, 15), 6000, W, .5, 52)
    F('SPOT', (17.5, 70, 1.2), (19, y1, 16), 5200, W, .5, 48); F('SPOT', (36, 70, 1.2), (34.5, y1, 16), 5200, W, .5, 48)
    # Portale von innen, Laternen auf der Freitreppe, Altan
    for x in (17.6, 35.8): F('POINT', (x, 43.4, 4.8), None, 420, G, .3)
    F('POINT', (xm, 42.2, 6.), None, 760, G, .35); F('POINT', (xm, 38.9, 6.4), None, 260, G, .25)
    for x in (22.1, 31.3): F('POINT', (x, 51., 5.), None, 260, (1, .72, .38), .2)
    for x in (15, 20.8, 32.6, 38.4): F('SPOT', (x, 45., 10.5), (x, 43.2, 16), 230, W, .2, 125)
    # Türme: schwaches Licht von den Dächern, Krone lesbar
    for s in (-1, 1): F('SPOT', (xm + s * 11, 41.5, 23.6), (xm + s * 1.5, 40.2, 33), 2300, W, .3, 62)
    F('SPOT', (xm, 62, 2), (xm, 43.5, 33), 6500, W, .5, 28); F('SPOT', (xm, 26, 26), (xm, 37, 34), 1500, W, .3, 60)
    for x, y in ((-7.3, -12.4), (-6.8, 25.6), (60.8, -13.4), (66.4, 16.6)):
        for a in (.6, 2.7, 4.7): F('SPOT', (x + 17 * math.cos(a), y + 17 * math.sin(a), 23.5), (x, y, 31), 2500, W, .4, 48)
    # Lichthof: das Glasdach schimmert
    F('POINT', (xm, 8, 21.6), None, 900, (.80, 1, .92), 1.)
    for x, y, q in ((12.7, 8, (11, 8, 20.5)), (41.3, 8, (43, 8, 20.5)), (xm, -6.8, (xm, -8.6, 20.5)), (xm, 23.1, (xm, 24.8, 20.5))):       # Backsteinwände über dem Glasdach
        for v in (-9, 0, 9): e = (0, v) if abs(x - xm) > 1 else (v, 0); F('SPOT', (2 * x - q[0] + e[0], 2 * y - q[1] + e[1], 18.6), (q[0] + e[0], q[1] + e[1], 21), 260, MIL, .4, 140)
    # Nordseite: Bernsteinlicht der Parklaternen
    reihe((47, -25), (6.5, -25), (0, -1), 12, 3., 9, 3600, A, 6.8, 105)
    for x in (.7, 53.1): F('SPOT', (x, -49, 3), (x, -32.4, 11), 5200, A, .4, 75)
    F('SPOT', (xm, -52, 3), (xm, -28, 13), 8000, A, .5, 60)
    # Park- und Straßenseiten
    reihe((-46.4, -9), (-46.4, 43), (-1, 0), 10, 3., 7, 1900, A, 8.7, 105); reihe((99.6, 42), (99.6, -12), (1, 0), 10, 3., 7, 1900, A, 9., 105)
    reihe((-4.6, -24.4), (-100, -24.4), (0, -1), 10, 3., 7, 1900, A, 9.6, 105); reihe((-100, -9.6), (-63, -9.6), (0, 1), 10, 3., 7, 1900, A, 9.2, 105); F('SPOT', (-114, -17, 3), (-100, -17, 8), 2200, A, .4, 90)
    # Höfe
    for x, y in ((-18, 6), (-18, 24), (73, -2), (75, 24)): F('POINT', (x, y, 5.), None, 700, MIL, .5)
    reihe((97, -47), (58, -47), (0, -1), 10, 3., 6, 1300, WWS, 9.7, 105); F('POINT', (75, -31, 8), None, 420, WWS, .5); F('SPOT', (132, -28, 3), (118, -27, 10), 2300, WWS, .5, 90); F('SPOT', (102, -2, 3), (101, -16.5, 10), 2300, WWS, .5, 95); F('SPOT', (110, -54, 3), (109, -40, 10), 2000, WWS, .5, 95)
    # Sachsenross: vier warmweiße Bodenstrahler, Streiflicht auf den Sockel (kein Nachtfoto, frei gestaltet)
    rx, ry, rw = 27.6, 89.9, 1.2574; co, si = math.cos(rw), math.sin(rw); R = lambda u, v, z: (rx + u * co - v * si, ry + u * si + v * co, z); K = (1, .91, .78)
    for u, v, w in ((7, 5.5, 1300), (7, -5.5, 1150), (-6, 6, 950), (-6, -6, 950)): F('SPOT', R(u, v, .5), R(.3, 0, 5.1), w, K, .25, 46)
    for u, v in ((5.6, 5.2), (5.6, -5.2), (-5.6, 5.2), (-5.6, -5.2)): F('SPOT', R(u, v, .9), R(u * .2, v * .16, 1.5), 260, MIL, .35, 95)
