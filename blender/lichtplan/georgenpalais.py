"""Georgenpalais nach Dämmerungsfoto der Vorplatzseite (obletsvet.cz, "Wilhelm Busch Museum") und Nachtfoto einer Veranstaltung (indigo-events.de, 2018): die vier Laternen der Freitreppe brennen, die hohen Fenster der Mitte leuchten warm, Flügel fast dunkel.
Die orangefarbenen Strahler an den Lisenen auf dem zweiten Foto gehörten zur Veranstaltung und sind nicht übernommen. Gartenseite ohne Nachtfoto: zurückhaltend geschätzt."""
from licht import werkzeug, WWS, MIL
KONF = {'r': 92, 'boden': 'nass', 'stadt': 175}
AN = (.44, .62, .86)
FARBE = {'st': (.40, .335, .255), 'plg': (.76, .67, .47), 'tl': (.40, .12, .06), 'gru': (.014, .055, .058), 'kb': (.30, .12, .07)}
EXP = 2.6
KARTE = 1.
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .72, .40); W = (1, .78, .50)
    # Freitreppe: Laternen und ihr Schein auf Portal und Mitte
    for x in (-6.2, -3.15, 3.15, 6.2): F('POINT', (x, -12.95, 4.75), None, 330, G, .16)
    F('SPOT', (0, -14.5, 1.3), (0, -8.2, 5.6), 700, G, .3, 95); F('POINT', (0, -9.4, 4.0), None, 60, G, .12)
    # Vorplatz: weiches Licht, unten am hellsten
    reihe((16.6, -8.2), (-16.6, -8.2), (0, -1), 11, .7, 6, 1500, W, 6.7, 100); reihe((40, -7.6), (17, -7.6), (0, -1), 10, .7, 3.6, 620, W, 7.6, 100); reihe((-17, -7.6), (-40, -7.6), (0, -1), 10, .7, 3.6, 620, W, 7.6, 100)
    # Stirnseiten, Gartenseite
    F('SPOT', (-51, -1, .7), (-40.4, -1, 4), 760, W, .4, 95); F('SPOT', (57, -2, .7), (41, -2, 4.5), 760, W, .4, 100)
    reihe((-40, 5.6), (-17.5, 5.6), (0, 1), 11, 1.4, 3.6, 640, W, 7.5, 100); reihe((17.5, 5.6), (40, 5.6), (0, 1), 11, 1.4, 3.6, 640, W, 7.5, 100)
    for s in (-1, 1): F('SPOT', (s * 13.5, 17.5, 1.4), (s * 11.5, 6.2, 6), 1250, W, .4, 95); F('SPOT', (s * 5.2, 18.5, 1.6), (s * 3.6, 8, 6), 900, W, .4, 85)
    F('POINT', (0, 10.0, 3.9), None, 70, G, .15); F('SPOT', (0, 18.6, 1.4), (0, 8.7, 5), 420, G, .3, 70)
