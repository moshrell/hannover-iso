# Nach Abendfoto (Commons): Nord_LB_administration_building_Hanover_Germany.jpg (Blick vom Aegidientorplatz): das Haus leuchtet von innen, helle Büros in langen Reihen, heller Treppenkern im Turm, Läden und Eingang unter dem aufgeständerten Eck; keine Fassadenstrahler
# Hof, Bleichenstraße und Glaskrone: kein Nachtfoto, zurückhaltend geschätzt. Bei dunkler Nacht (nicht Dämmerung) fand sich kein Bild
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math, numpy as np
KONF = {'r': 118, 'boden': 'nass', 'stadt': 230}
AN = (.55, .75, .9)
FARBE = {'tm': (.24, .26, .28), 'dark': (.16, .175, .185), 'gls1': (.062, .092, .092), 'gls2': (.090, .125, .122), 'glb2': (.03, .055, .068), 'glg': (.05, .17, .165), 'fin-b': (.02, .11, .24), 'glf': (.085, .125, .145), 'glh': (.045, .075, .095), 'grf': (.30, .235, .095), 'gras': (.13, .19, .055), 'bru2': (.13, .21, .27), 'kc': (.30, .28, .25), 'zugs': (.30, .32, .34)}
EXP = 2.5
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); BU = (1, .84, .60); LA = (1, .76, .46)
    # unter dem Eck am Aegidientorplatz und unter dem Ostflügel: Deckenleuchten auf Platz, Stützen und Untersicht
    for x, y in ((50, -49), (58, -48), (67, -48), (67, -36), (67, -24), (67, -12), (67, -1)): F('SPOT', (x, y, 7.4), (x, y, 0), 420, LA, .5, 130); F('SPOT', (x, y, 1.2), (x, y, 8), 130, LA, .5, 120)
    for x, y in ((44, -51), (44, -45)): F('SPOT', (x + 1.2, y, 5), (x + 6, y, 1), 260, LA, .5, 110)
    # Läden am Friedrichswall auf den Gehweg
    for x in np.arange(-66, 44, 11.): F('SPOT', (x, -57.6, 3.6), (x, -61, 0), 190, LA, .4, 120)
    # Straßenlaternen: untere Geschosse mild, oben nur Himmel
    reihe((-70, -55), (72, -57), (0, -1), 17, 7.5, 9, 1500, MIL, 20., 95, .8); reihe((75, -52), (75, 0), (1, 0), 17, 7.5, 9, 1500, MIL, 20., 95, .8)
    reihe((-62, 53), (26, 54), (0, 1), 12, 6.5, 6, 1000, MIL, 18., 100, .8); reihe((-73, -50), (-73, 4), (-1, 0), 17, 7., 9, 1300, MIL, 20., 95, .8); reihe((29, 12), (29, 38), (1, 0), 16, 6.5, 8, 1100, MIL, 14., 95, .8)
    # Hof: Licht aus der Halle und kleine Bodenleuchten
    for x, y in ((-45, -20), (-40, 5), (-30, 33), (-5, 33), (0, 25), (20, -30), (40, -20), (50, -30), (-10, -30), (-25, 0)): F('POINT', (x, y, 4.2), None, 300, LA, .5)
    # Untersichten der Riegel und des Oberblocks: Schein aus den Etagen darunter
    for x, y, z, w in ((29, 1, 35.2, 260), (24, -8, 35.2, 260), (6, -27, 34.8, 260), (14, -21, 52.2, 200), (20, -14, 52.2, 200), (6, -26, 52.2, 160), (-5, -14, 36.4, 220), (30, 7, 25.8, 170), (4, 9, 26.2, 200)): F('POINT', (x, y, z), None, w, BU, .4)
    # Turm: weiches Flächenlicht von den Dächern, damit die Staffelung lesbar bleibt; Krone kühl von unten
    for p, q, w in (((66, -48, 28), (18, -12, 46), 9000), ((62, 22, 26), (22, 0, 46), 8000), ((-30, 30, 22), (0, -8, 52), 8000), ((-45, -45, 25), (-4, -20, 52), 8000)): F('SPOT', p, q, w, (.86, .93, 1), 2., 46)
    for p, q in (((14.5, -9.5, 67.2), (9, -6.5, 78)), ((3.5, -5.5, 67.2), (7, -7, 78)), ((-2.5, -9., 67.4), (3.6, -11.6, 74))): F('SPOT', p, q, 520, (.70, .95, 1), .3, 100)
