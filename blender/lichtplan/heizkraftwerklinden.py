# Nach Nachtfotos (Commons, nur angesehen): Linden_power_plant_…_02.jpg, Linden_power_plant_night_illumination_Spinnereistrasse.jpg, Heizkraftwerk_Linden_farbig_angestrahlt.jpg, Heizkraftwerk_von_der_Seite.jpg
# Ziegelfelder der Breitseiten rot, Schmalseiten violett mit einzelnen roten Flecken; Hauben und Schornsteine weiß vom Dach aus, nach oben auslaufend; Maschinenhaus dunkel mit Lampenreihe am Ziegelsockel. Die Seite zum Hof (Südwest) ist auf keinem Nachtfoto zu sehen: wie die Ihmeseite angenommen
from licht import werkzeug
import math, bau
KONF = {'r': 135, 'boden': 'nass', 'stadt': 200}
AN = (.55, .8, .93)
FARBE = {'lant': (1, .80, .42), 'glf': (.17, .085, .115), 'gbh': (.92, .020, .020), 'glm': (.60, .030, .76), 'zugs': (.34, .34, .35)}
EXP = 2.3
KARTE = .9
def plan(c, d):
    F, reihe = werkzeug(c, d); R, V, W = (1, .012, .012), (.50, .015, 1), (1, .95, .88)
    for i, cx in enumerate((-24.3, 11.5, 47.2)):
        for s in (-1, 1):       # Breitseiten: zwei Kegel auf das Ziegelfeld
            fz = {(0, -1): 9.8, (0, 1): 22.5, (1, -1): 22.5, (1, 1): 19.5, (2, -1): 19.5, (2, 1): 6.2}[(i, s)]
            for y in (8.4, 17.4): F('SPOT', (cx + s * 16.5, y, fz), (cx + s * 7.8, y, 34 if fz < 12 else 42), 11000 if fz < 12 else 7500, R, .5, 96); F('SPOT', (cx + s * 16.5, y, fz), (cx + s * 7.8, y, 57), 15000 if fz < 12 else 8000, R, .5, 34)
        for s, y in ((-1, -4.), (1, 26.)):       # Schmalseiten
            z = 25. if s < 0 else 1.2; ab = 10. if s < 0 else 17.
            for k in (-3.6, 3.6): F('SPOT', (cx + k, y + s * ab, z), (cx + k * .7, y, 45 if s < 0 else 32), 12500 if s < 0 else 17000, V, .5, 104)
            F('SPOT', (cx, y + s * (ab + 4), z), (cx, y, 55), 15000, V, .6, 30)
            F('SPOT', (cx + (3.4, -2.2, 1.5)[i], y + s * 9, (52, 30, 44)[i]), (cx + (3.4, -2.2, 1.5)[i], y, (56, 33, 46)[i]), 1300, R, .8, 62)
        # Dach: Haube und Schornstein weiß
        yc = .6 if i == 1 else 8.15
        for x, y in ((-5.6, -2.6), (5.6, -2.6), (-5.6, 6.), (5.6, 6.)): F('SPOT', (cx + x, y, 66.9), (cx, 1.4, 73.5), 1500, W, .25, 100)
        for t in (.5, 2.1, 3.7, 5.3): p = (cx + 3.4 * math.cos(t), yc + 3.4 * math.sin(t), 74.6) if i != 1 else (cx + 4.4 * math.cos(t), yc + 5.6 * math.sin(t), 75.); F('SPOT', p, (cx, yc, 86.), 3600, W, .2, 60); F('SPOT', p, (cx, yc, 112.), 17000, W, .2, 22)
        F('SPOT', (cx, 13.5, 66.9), (cx, yc, 70), 420, W, .2, 90) if i != 1 else None
    for k in range(14): F('SPOT', (50.8 - 9. * k + .45, -25.9, 3.15), (50.8 - 9. * k + .45, -25.5, .8), 260, (1, .74, .34), .1, 150)
    if not bau.FEIN:       # nur auf der Karte: dort verdeckt der Nachbarbau die unteren Strahler, das Rot käme nicht oben an
        for i, cx in enumerate((-24.3, 11.5, 47.2)): [F('SPOT', (cx + 19., y, 27.), (cx + 7.8, y, 36.), 21000, R, .6, 112) for y in (8.4, 17.4)]
    # Straßenlicht, sehr zurückhaltend
    reihe((57, -26.6), (-73, -26.6), (0, -1), 24, 4., 15, 900, (1, .80, .60), 22., 95); F('SPOT', (-98, -14, 4), (-73, -14, 14), 4200, (1, .80, .60), .5, 85); F('SPOT', (96, -13, 4), (72, -13, 11), 3600, (1, .76, .50), .5, 85); F('SPOT', (92, 14, 4), (72, 10, 8), 1800, (1, .76, .50), .5, 85)
    for x in (-60, -39, -7, 29, 66): F('POINT', (x, 23.5, 4.6), None, 260, (1, .74, .44), .3)
