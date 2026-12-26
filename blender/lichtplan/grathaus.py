"""Rathaus Gehrden: kein Abend- oder Nachtfoto gefunden, Licht geschätzt. Belegt sind auf Tagfotos nur dunkle Mastleuchten auf dem Vorplatz (Commons: Rathaus_Gehrden_2020.jpg, Gehrden_Rathaus_Bürgersaal_Fahne.jpg).
Annahme: Platzlicht warmweiß von Masthöhe, Bürgersaal und Glasband von innen hell, Leuchten unter dem Saal und dem Vordach, ein Strahler auf Wappen und Schriftzug, Rückseite nur Straßenlicht."""
import math
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 60, 'boden': 'nass', 'stadt': 130}
AN = (.6, .76, .92)
FARBE = {'bkd': (.20, .082, .066)}
EXP = 2.4
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); w = (1, .86, .66); co, si = math.cos(.142), math.sin(.142); S = lambda x, y, z: (16.3 + x * co - y * si, 3.05 + x * si + y * co, z)      # S = System des Bürgersaals
    reihe((-9.5, -.7), (9, -.7), (0, 1), 10., 4.4, 4.6, 900, w, 6., 105, .3)      # Hof: Hauptflügel
    reihe((-10.5, 0), (-10.5, 9), (1, 0), 9., 4.4, 4.6, 700, w, 5., 100, .3); reihe((-23, 13.6), (-11, 9.4), (.33, .94), 9.5, 4.4, 6., 1000, w, 6.5, 105, .3)      # Westflügel innen und Südgiebel
    F('SPOT', S(-15.5, 4.7, 4.4), S(-6.8, 4.4, 5.4), 900, w, .3, 82); F('SPOT', S(-14.5, .5, 4.4), S(-6.8, .2, 5.2), 480, w, .3, 85)      # Saal: Wappen, Schrift, Treppe
    for x in (-4, 4): F('SPOT', S(x, 16.5, 4.4), S(x, 6.8, 5.6), 950, w, .3, 95)
    for y in (-3, 4): F('SPOT', S(16.5, y, 4.4), S(6.8, y, 5.4), 750, w, .3, 95)
    for x in (-4.6, -1.2, 2.2, 5.2): F('POINT', S(x, 5.2, 2.75), None, 26, WWS, .12)      # Leuchten unter dem Saal
    F('POINT', S(5.7, .4, 2.75), None, 22, WWS, .12); F('POINT', (3.85, .5, 2.9), None, 26, WWS, .12)      # Ostgang, Eingang unter dem Vordach
    reihe((22.6, -12), (22.6, -2), (1, 0), 9., 4.4, 5.5, 620, MIL, 6., 100, .3)
    reihe((-22, -13.6), (22, -13.6), (0, -1), 9.5, 4.4, 5., 620, MIL, 8.5, 110, .3); reihe((-23.3, -12), (-23.3, 12.5), (-1, 0), 9.5, 4.4, 5., 620, MIL, 8., 110, .3)
    for x, y, q in ((-2, 22, (1, -7, 12)), (-36, 0, (-17, 0, 12)), (4, -36, (2, -8, 12)), (36, 24, S(0, 0, 13))): F('SPOT', (x, y, 9), q, 1500, WWS, .8, 62)      # Dächer: schwacher Schimmer
