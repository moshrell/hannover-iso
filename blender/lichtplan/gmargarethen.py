"""Margarethenkirche Gehrden. Belegt durch ein Nachtfoto (Commons: Supermond_Gehrden.jpg, Blick von Westen): der verputzte Treppengiebel und der Dachreiter stehen gleichmäßig im warmgelben Flutlicht, das Zifferblatt bleibt dunkel.
Geraten: Turmschaft (nach unten schwächer), Portal, Langhaus und Südschiff im milden Laternenlicht."""
import math
from licht import werkzeug
KONF = {'r': 60, 'boden': 'nass', 'stadt': 130}
AN = (.35, .65, .9)
FARBE = {'rst': (.52, .405, .245), 'hs': (.40, .305, .20), 'plg': (.66, .53, .30), 'kbr': (.20, .125, .085)}
EXP = 2.4
KARTE = 1.6
def plan(c, d):
    F, reihe = werkzeug(c, d); G, O, W = (1, .66, .26), (1, .64, .30), (1, .78, .48); tx, ty = -11.95, -1.7
    # Giebel West und Ost, Dachflächen, Dachreiter: Fernstrahler von den Häusern am Markt
    for s in (-1, 1): F('SPOT', (-46, ty + s * 13, 9), (-17, ty + s * 1.2, 20.5), 12500, G, .6, 30)
    for s in (-1, 1): F('SPOT', (tx - 4, ty + s * 34, 10), (tx, ty + s * 3, 19), 12000, G, .6, 34); F('SPOT', (tx - 18, ty + s * 26, 13), (tx, ty, 28.5), 8500, G, .5, 24)
    F('SPOT', (12, ty, 15.2), (-7, ty, 20.5), 3600, G, .4, 56); F('SPOT', (20, ty, 15), (tx, ty, 29), 6500, G, .5, 24)
    # Turmschaft aus dem Rasen
    for y in (-6.5, 3.1): F('SPOT', (-28, y * 1.4, .6), (-17, y * .8, 8), 2300, O, .4, 85)
    for s, y in ((-1, -7.3), (1, 3.9)): F('SPOT', (-12.5, y + s * 11, .6), (-12, y, 8.5), 2300, O, .4, 85)
    F('SPOT', (-22.5, ty, .5), (-17, ty, 3.4), 420, W, .2, 85)
    # Langhaus, Südschiff, Chor: enge Kegel, sonst liegen Lichtkeile auf dem Pflaster
    reihe((-1, 10.4), (12, 10.4), (0, 1), 10, .6, 5, 1500, O, 5., 66); F('SPOT', (-4, 16, .5), (-4, 5, 4), 750, O, .3, 66); F('SPOT', (19, 13, .6), (13.8, 5, 4.5), 1000, O, .3, 60)
    for y in (-6, 3.5): F('SPOT', (28, y, .6), (15.6, y * .5, 6.5), 1700, O, .4, 64)
    reihe((-6, -7), (3, -7), (0, -1), 10, .6, 5, 1200, O, 5., 66); reihe((4, -11), (15, -11), (0, -1), 9, .6, 4, 1100, O, 5., 66)
