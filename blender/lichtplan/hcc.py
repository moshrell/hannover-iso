"""HCC. Nach zwei Nachtfotos (nur angesehen): Luftbild vom 06.02.2018 (euroluftbild, ID 355908) und ref/hcc/foto/hcc-nacht.jpg. Belegt: Giebelfront kaltweiß und am hellsten, Vorbau innen orange, Flanken des Foyers und die Laterne auf der Kuppel grün, Umgang im gelblichen Laternenlicht, Kuppel fast dunkel. Das Violett der zweiten Aufnahme gehört zu einer Veranstaltung und ist weggelassen. Gartenseite ohne Nachtfoto: geraten."""
import math
from licht import werkzeug, NAT, HAL, KUE, WWS, MIL
KONF = {'r': 150, 'boden': 'nass', 'stadt': 250}
AN = (.52, .74, .9)
FARBE = {'cu': (.21, .36, .165), 'pl': (.46, .39, .30), 'kup': (.21, .235, .115), 'glk': (.05, .62, .30), 'rf': (.10, .072, .038), 'blei': (.15, .11, .06), 'hb': (.17, .10, .055), 'tl': (.36, .09, .042)}
EXP = 2.5
KARTE = .9
def plan(c, d):
    F, reihe = werkzeug(c, d); w = -.54; cw, sw = math.cos(w), math.sin(w); q = lambda u, v: (-6. + u * cw - v * sw, 8.4 + u * sw + v * cw)
    def S(a, za, b, zb, W, f, g=.4, k=70): F('SPOT', (*q(*a), za), (*q(*b), zb), W, f, g, k)
    W_ = (.90, .95, 1.); GR = (.10, 1, .34); O = (1, .72, .40); um = -.2
    # Giebelfront kaltweiß, Nische aus eigenen Strahlern auf dem Altan
    for u in (-14, -8.6, 8.4, 13.8): S((um + u, -122.5), .5, (um + u * .96, -110.9), 7.5, 3300, W_, .3, 88)
    for u in (-11, 11): S((um + u, -132), .6, (um + u * .35, -110.9), 16.5, 9000, W_, .4, 42)
    for u in (-2.6, 2.6): S((um + u, -112.6), 6.4, (um + u * .3, -109.6), 12.8, 420, W_, .15, 85)
    for u in (-3.9, 0, 3.9): F('POINT', (*q(um + u, -112.6), 4.75), None, 120, (1, .46, .13), .12)
    # Flanken grün
    for g in (1, -1): S((um + g * 31, -104), .6, (um + g * 17.4, -102.5), 7., 5200, GR, .4, 74); S((um + g * 31, -96), .6, (um + g * 24, -83), 9.5, 4600, GR, .4, 66)
    # Umgang: Laternen auf dem Vorplatz
    for i in range(18):
        t = math.radians(-122 + i * 244 / 17); a = -math.pi / 2 + t
        if abs(t) < .62: continue
        u, v = -.8 + 53 * math.cos(a), -51.1 + 53 * math.sin(a); ui, vi = -.8 + 39.4 * math.cos(a), -51.1 + 39.4 * math.sin(a); S((u, v), 4.4, (ui, vi), 7., 2300, O, .4, 92)
    # Trommel: schwacher Widerschein vom Dach des Umgangs, Kuppel bleibt dunkel
    for i in range(10): a = 2 * math.pi * i / 10; S((-.8 + 35.6 * math.cos(a), -51.1 + 35.6 * math.sin(a)), 21.2, (-.8 + 30.2 * math.cos(a), -51.1 + 30.2 * math.sin(a)), 26, 420, O, .4, 125)
    for a in (.6, 2.2, 3.9, 5.4): S((-.8 + 78 * math.cos(a), -51.1 + 78 * math.sin(a)), 34, (-.8, -51.1), 38, 9000, (.86, .95, 1.), 1., 46)
    # Gartensaal und Nebenflügel: zurückhaltend
    for u in range(-27, 34, 10): S((u, 31), 3.4, (u, 9), 9., 2300, O, .4, 86)
    for v in (-5, 8): S((-67, v), 3.4, (-56, v), 5.5, 1500, O, .4, 90)
    for v in (-9, 2, 13): S((77, v), 3.4, (64.6, v), 3.5, 1300, O, .4, 90)
    for u in (-44, 45, 57): S((u, 30), 3.4, (u, 16), 4.5, 1500, O, .4, 88)
    S((44, -24), 3.4, (44, -8), 5, 1300, O, .4, 88); S((-46, -20), 3.4, (-46, -4), 6, 1300, O, .4, 88)
