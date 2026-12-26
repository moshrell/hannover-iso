"""Beginenturm nach Abendfotos (hannover.de "Abendansicht des Beginenturms", "Beginenturm - Historisches Museum", "Beginenturm beleuchtet"; Commons Historisches_Museum_Hannover_Nacht_neu.jpg):
Turm von unten warmweiß angestrahlt, nach oben auslaufend, Dach dunkel; helle Lichtzeilen unter der Traufe der Zeughausmauer, Doppelfenster hell, Mauer selbst nur im Widerschein; Rückseite: Streiflicht an den Pfeilern, Loggia warm.
Haupthaus des Museums ohne Nachtfoto: nur Straßenlicht, geschätzt."""
import numpy as np, math
import bau
from licht import werkzeug, WWS, MIL
KONF = {'r': 105, 'boden': 'nass', 'stadt': 170}
AN = (.62, .8, .92)
FARBE = {'zi': (.20, .075, .05), 'grf': (.26, .085, .06), 'rst': (.52, .445, .325), 'lant': (1, .93, .70), 'rz2': (.36, .26, .165)}
EXP = 2.4
KARTE = 1.
def plan(c, d):
    F, reihe = werkzeug(c, d); T = (1, .80, .52); L = (1, .85, .55); A = (1, .62, .28)
    # Turm: Bodenstrahler im Halbkreis zur Leine
    for a in (188, 222, 256, 288):
        t = math.radians(a); k, m = math.cos(t), math.sin(t)
        F('SPOT', (13.5 * k, 13.5 * m, .7), (5 * k, 5 * m, 8.5), 3000, T, .3, 108)
    for a in (205, 270, 312): t = math.radians(a); F('SPOT', (30 * math.cos(t), 30 * math.sin(t), 3), (0, 0, 19), 7000, T, .5, 34)
    F('SPOT', (15, -3.5, 14.2), (4.5, 0, 19), 900, T, .3, 75); F('SPOT', (9.5, -11, .8), (3.5, -4.5, 5), 420, T, .5, 60)
    # Rückseite: Streiflicht an den Pfeilern, Loggia innen
    for x in (-4.3, 4.3): F('SPOT', (x, 6.6, .5), (x * .98, 4.6, 12), 3400, A, .2, 66)
    F('POINT', (0, 1.2, 21.2), None, 420, A, .3); F('SPOT', (-1.5, 9.5, 1), (-.5, 4.4, 9), 1500, A, .3, 80)
    # Widerschein der Lichtzeilen auf der Zeughausmauer
    d1 = np.array((17.6, -6.1)); d1 /= np.linalg.norm(d1); n = np.array((d1[1], -d1[0])); P = lambda u, a, z: (4.4 + d1[0] * u + n[0] * a, -2.1 + d1[1] * u + n[1] * a, z)
    for u in np.arange(3, 28, 2.4): F('SPOT', P(u, .75, 10.5), P(u, 0, 9.2), 120, L, .25, 150)
    for u in (4, 12, 20, 27): F('SPOT', P(u, 9, 1.), P(u, 0, 6), 900, A, .4, 95)
    if not bau.FEIN: return       # Karte: das Museum ist dort ein gewöhnliches OSM-Haus ohne eigenes Licht
    # Museum: Straßenlicht und Licht unter der Auskragung
    reihe((-1, 14), (.6, 61), (-1, 0), 9, 4.5, 6, 1500, MIL, 9., 105); reihe((3, 64.5), (19, 67), (-.15, 1), 9, 4.5, 6, 1500, MIL, 9., 105); reihe((19, 67), (38, 58.5), (.4, .9), 9, 4.5, 6, 1500, MIL, 9., 105); reihe((39, 57), (66, 28), (.7, .7), 9, 4.5, 6, 1500, MIL, 10., 105); reihe((65, 27), (47, -2), (.84, -.54), 9, 4.5, 6, 1300, MIL, 11., 105)
    for x, y in ((28, 24), (32, 33)): F('POINT', (x, y, 5.), None, 420, WWS, .5)       # Innenhof
    F('POINT', (14, 2.4, 9.6), None, 130, WWS, .3)
