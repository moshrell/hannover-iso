"""Struckmeyersche Mühle: kein Abend- oder Nachtfoto gefunden, Licht geschätzt. Dorfrand unter Bäumen: niedrige warme Bodenstrahler im Gras rings um den Turm, unten hell und zum Mauerkranz auslaufend, Haube nur vom Himmel und einem schwachen Schimmer, Tür und einzelne Fenster von innen warm."""
import math
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 45, 'boden': 'gras', 'stadt': 110}
AN = (.3, .6, .9)
EXP = 2.3
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); w = (1, .72, .42); T = -math.radians(85); P = lambda a, r: (r * math.cos(a), r * math.sin(a))
    for i in range(9):       # Bodenstrahler im Gras, breit und flach
        a = T + math.pi / 9 + i * 2 * math.pi / 9; F('SPOT', (*P(a, 9.6), .5), (*P(a, 4.4), 3.7), 430, w, .3, 82)
    for i in range(5):       # zweiter Ring weiter weg: Mauerkranz und Untersicht der Haube
        a = T + math.pi / 5 + i * 2 * math.pi / 5; F('SPOT', (*P(a, 14), .5), (*P(a, 3.4), 7.8), 800, w, .4, 48)
    for i in range(4):       # schwacher Schimmer auf der Haube
        a = T + math.pi / 4 + i * math.pi / 2; F('SPOT', (*P(a, 22), 6.), (0, 0, 11.4), 3600, WWS, .8, 24)
