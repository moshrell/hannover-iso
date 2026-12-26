# Nach Nachtfotos (Commons, nur angesehen): Hannover_-_Fernsehturm_Spitze.jpg, Hannover_-_Fernsehturm.jpg, Telemax_Daemmerung.jpg
# Oberer Schaft zwischen den Plattformen reinweiß angestrahlt, Luken dunkel; Gittermast unten weiß; Kabine dunkel mit neun weißen Punkten je Seite; Schaft vom Boden her hell, nach oben auslaufend; rote Punkte an Plattformecken und Spitze
from licht import werkzeug
import math, numpy as np
KONF = {'r': 80, 'boden': 'nass', 'stadt': 150}
AN = (.82, .9, .96)
FARBE = {'zugs': (.33, .32, .29), 'zugd': (.17, .16, .145), 'glf': (.05, .06, .07), 'dbr': (1, .03, .02)}
EXP = 2.2
KARTE = .8
def plan(c, d):
    F, reihe = werkzeug(c, d); W = (.95, 1, .97); WA = (1, .95, .80); cx, cy = 1., 2.4
    S = [(cx, 8.2, 0, 1), (6.4, cy, 1, 0), (cx, -3.4, 0, -1), (-4.4, cy, -1, 0)]
    for x, y, nx, ny in S:       # Schaft vom Boden: Fluter auf dem Sockeldach
        for k in (-1, 1): F('SPOT', (x + nx * 13 + ny * k * 5, y + ny * 13 + nx * k * 5, 5.2), (x, y, 27), 21000, WA, .5, 72)
        F('SPOT', (x + nx * 26, y + ny * 26, 3), (x, y, 76), 80000, WA, .8, 34)
    Z = [128.4, 139.6, 148.8, 158., 167.2, 176.4, 185.6]
    for i, z in enumerate(Z):       # je Plattform Fluter am Rand auf die weißen Wände darüber
        for x, y, nx, ny in S:
            for k in (-1, 1): F('SPOT', (x + nx * 4.6 + ny * k * 3., y + ny * 4.6 + nx * k * 3., z + .5), (x + ny * k * 1.5, y + nx * k * 1.5, z + 5.4), 620 if i < 6 else 900, W, .3, 120)
    for a in range(4): t = math.pi / 4 + a * math.pi / 2; F('SPOT', (cx + 4.6 * math.cos(t), cy - 1 + 4.6 * math.sin(t), 202.4), (cx, cy - 1, 220), 9000, W, .3, 60); F('SPOT', (cx + 4.8 * math.cos(t), cy - 1 + 4.8 * math.sin(t), 202.4), (cx, cy - 1, 262), 24000, W, .4, 22)
    F('POINT', (cx, cy - 1, 283.2), None, 160, (1, .05, .02), .3)
    reihe((-17, 17), (16, 17), (0, 1), 9, .8, 3, 260, (1, .72, .42), 9., 110); reihe((-17, -15), (16, -15), (0, -1), 9, .8, 3, 260, (1, .72, .42), 9., 110)
    for s, x in ((-1, -17), (1, 16)): reihe((x, -15), (x, 17), (s, 0), 9, .8, 3, 260, (1, .72, .42), 9., 110)
    F('POINT', (7.7, 20.6, 2.9), None, 70, (1, .82, .58), .2)
