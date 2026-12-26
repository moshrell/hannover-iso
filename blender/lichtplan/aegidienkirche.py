"""Aegidienkirche nach Nachtfotos (Commons: Aegidienkirche_(Hannover).jpg; Hannover_-_Ruine_der_Aegidienkirche_-_54772305782.jpg; Aegidienkirche_memorial_Breite_Strasse_…_01.jpg):
das offene Schiff leuchtet von innen durch die Fenster, Schallgeschoss innen gelb, Kupferlaterne hell grüngelb, Turmschaft fast dunkel mit gestreiften Gesimsen, Nordseite golden, Süd- und Ostseite nur im Straßenlicht."""
import math
from licht import werkzeug
KONF = {'r': 80, 'boden': 'nass', 'stadt': 150}
AN = (.7, .85, .97)
FARBE = {'rz2': (.33, .225, .155), 'cu': (.30, .57, .44), 'dq': (.215, .17, .125), 'rst': (.52, .43, .30)}
EXP = 2.6
KARTE = 1.
def plan(c, d):
    F, reihe = werkzeug(c, d); G, O, L = (1, .72, .36), (1, .64, .30), (1, .90, .56); x0, y0 = -20.4, .1
    # Schiff und Chor von innen: Strahler am Boden vor den Wänden
    for x in (-11.6, -5.2, 1., 7.7, 14.9):
        for s in (-1, 1): F('SPOT', (x, s * 3.6, .5), (x, s * 9, 7.5), 2600, G, .3, 110)
    for y in (-4.5, 4.5): F('SPOT', (-7.5, y, .5), (-14, y * .6, 13), 4200, G, .3, 80)
    for y in (-2.2, 2.4): F('SPOT', (18.5, y, .5), (24.5, y, 6.5), 1700, G, .3, 115)
    # außen: Nordseite golden aus dem Pflaster, Süd und Ost mildes Straßenlicht
    reihe((-14, -9.2), (18, -9.2), (0, -1), 9, .5, 7, 2100, O, 6.5, 105); reihe((-14, 9.6), (18, 9.6), (0, 1), 13, 5., 6, 1900, O, 8., 100)
    for a in (-.8, 0., .8): F('SPOT', (19 + 21 * math.cos(a), 21 * math.sin(a), 5.), (21 + 4 * math.cos(a), 4 * math.sin(a), 6), 1900, O, .4, 80)
    # Turm: unten schwach, oben von den Dächern ringsum
    for p, q, w in (((-42, 0, .6), (-26, 0, 11), 6500), ((-22, 25, .6), (-20.4, 6, 12), 5200), ((-22, -25, .6), (-20.4, -6, 12), 5200)): F('SPOT', p, q, w, O, .4, 75)
    for a in range(4): t = math.pi / 4 + a * math.pi / 2; F('SPOT', (x0 + 36 * math.cos(t), y0 + 36 * math.sin(t), 16), (x0, y0, 36), 17000, G, .8, 38)
    for a in range(4):
        t = a * math.pi / 2; k, m = math.cos(t), math.sin(t)
        for v in (-2.6, 2.6): F('SPOT', (x0 + 5.6 * k - v * m, y0 + 5.6 * m + v * k, 28.4), (x0 + 5. * k - v * m, y0 + 5. * m + v * k, 36), 260, G, .15, 100)      # Gesims über dem Schallgeschoss
        F('SPOT', (x0 + 3.75 * k - .4 * m, y0 + 3.75 * m + .4 * k, 44.2), (x0 + 1.9 * k, y0 + 1.9 * m, 53), 1200, L, .2, 80)      # Laterne von der Galerie aus
    F('POINT', (x0, y0, 32.), None, 620, (1, .78, .36), .3); F('POINT', (x0, y0, 47.6), None, 650, L, .25); F('POINT', (x0, y0, 52.6), None, 600, L, .25)
