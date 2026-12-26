# Nach Nachtfoto 2021-12-16_Kröpcke_weihnachtlich.jpg und Abendfoto Kroepcke_square_Hanover_Germany_a.jpg (Commons, nur angesehen)
# Zifferblätter leuchten kaltweiß von innen, das Gusseisen steht fast schwarzgrün im Licht der Schaufenster; keine eigene Anstrahlung. Leuchtsäule im Schrein: Stand 2013
from licht import werkzeug
import math
KONF = {'r': 80, 'boden': 'nass', 'stadt': 150}
FARBE = {'gus': (.017, .046, .037), 'clock': (.92, .96, 1), 'dq': (.30, .28, .25), 'lbl': (.05, .12, 1), 'patd': (.16, .20, .18)}
EXP = 2.3
KARTE = 1.
def plan(c, d):
    F, reihe = werkzeug(c, d); LA = (1, .80, .56); KW = (.92, .97, 1)
    for i, (w, f) in enumerate(((620, LA), (520, KW), (700, LA), (460, LA), (620, KW), (520, LA))): t = i * math.pi / 3 + .35; F('SPOT', (9 * math.cos(t), 9 * math.sin(t), 4.2), (0, 0, 3.6), w * 1.5, f, .6, 75)
    for i in range(4): t = i * math.pi / 2 + .8; F('SPOT', (7 * math.cos(t), 7 * math.sin(t), 9.5), (0, 0, 7.6), 420, KW, .5, 50)
    for nx, ny in ((0, 1), (1, 0), (0, -1), (-1, 0)): F('SPOT', (nx * 1.9, ny * 1.9, 5.4), (nx, ny, 5.4), 5, KW, .3, 150)
