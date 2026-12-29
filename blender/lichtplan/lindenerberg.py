# Kein Nachtfoto der Anlage gefunden, nur das Dämmerungsfoto Water_tank_Am_Lindener_Berge (kühler Himmel, rötliches Laternenlicht auf den Böschungen): Strahler plausibel und zurückhaltend, Kuppeln im kühlen Mondlicht, rote Leuchten über den Türen nach Foto
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math
KONF = {'r': 68, 'boden': 'nass', 'stadt': 150}
AN = (.45, .68, .88)
FARBE = {'rz': (.50, .155, .085), 'pave': (.20, .145, .11), 'gras': (.075, .078, .040)}
EXP = 2.55
KARTE = 1.35
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .70, .42); K = (.80, .89, 1)
    reihe((-36, 24.5), (36, 24.5), (0, 1), 6.0, .5, 5.6, 900, G, 5.4, 92, .3); reihe((36.6, 24), (36.6, -11), (1, 0), 6.0, .5, 5.6, 900, G, 5.4, 92, .3); reihe((-36.6, -11), (-36.6, 24), (-1, 0), 6.0, .5, 5.6, 900, G, 5.4, 92, .3)
    for s in (-1, 1): reihe((s * 9.5, -10.9), (s * 27, -10.9), (0, -1), 6.0, .5, 5.6, 900, G, 5.4, 92, .3)
    for x in (-4.6, 0, 5): F('SPOT', (x, -33, .6), (x, -22.8, 5.2), 1600, G, .3, 78)
    for s in (-1, 1): F('SPOT', (s * 14.5, -19, .6), (s * 6.8, -17, 5), 900, G, .3, 90); F('SPOT', (s * 11, -30, 1), (s * 6.4, -22.8, 11.5), 4200, WWS, .3, 46); F('SPOT', (s * 32, -26, .6), (s * 32, -17, 4.4), 900, G, .3, 85); F('SPOT', (s * 24, -20, .6), (s * 31, -17, 5), 620, G, .3, 85); F('SPOT', (s * 41.5, -17, .6), (s * 34, -17, 5), 620, G, .3, 85)
    for x, y in ((-10, 8.5), (0, 8), (9, 8.5), (-11, 25), (0, 26), (10, 25)): F('SPOT', (x, y, 15.5), (x * .45, 17, 12.4), 620, K, .5, 70)
    for x in (-9.6, 0, 9.6): F('SPOT', (x, 13.9, 11.0), (x * .8, 17, 10.1), 60, G, .15, 140); F('SPOT', (x, 20.2, 11.0), (x * .8, 17, 10.1), 60, G, .15, 140)       # Geländerleuchten der Terrasse
    for x, y in ((-26, 6), (26, 6), (0, -2)): F('SPOT', (x, y, 24), (x, y, 10), 1500, K, 1., 120)
