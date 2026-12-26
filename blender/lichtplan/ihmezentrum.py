"""Ihme-Zentrum: nach Nachtfotos (Commons, Kategorie "Ihme-Zentrum at night", Bilder 07, 10, Spinnereistrasse 05, Ihme Spinnereistrasse; ref/ihmezentrum/foto/ihmezentrum-nacht1/2). Kein Fassadenlicht: Straßenseite im Natriumlicht der Laternen,
Laubengang und Tiefgarage zur Ihme kühl grünweiß, Wohnhäuser im matten Widerschein der Stadt, Farbe kommt aus den Fenstern. Geraten: Innenhof zwischen den Reihen und das Südende."""
import math, numpy as np
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 300, 'boden': 'pave', 'stadt': 330}
AN = (.62, .75, .92)
FARBE = {'stamm': (.50, .50, .48), 'baum': (.060, .064, .074), 'glk': (1.0, 1.35, 1.2), 'ltr': (1, .86, .62)}
EXP = 2.4
KARTE = .8
FLUSS = [(-84, -112), (-73, -88), (-97, -60), (-77, -22), (-62, -19), (-18, -5), (32, 13), (66, 27), (104, 42)]
FLUSS2 = [(146, 70), (164, 87), (178, 106), (194, 110), (209, 140), (212, 172)]
STRASSE = [(-234, -4), (-198, 4), (-172, 3), (-141, 36), (-84, 53), (-38, 67), (-15, 75), (28, 83), (66, 100), (94, 114), (126, 138), (151, 182), (168, 202), (205, 197)]
WEST = [(-128, -164), (-171, -145), (-181, -112), (-206, -84), (-220, -45), (-236, -18)]
def plan(c, d):
    F, reihe = werkzeug(c, d); GR = (.74, 1, .86); ST = (1, .60, .36)
    def zug(P, aus, ab, z0, z1, w, f, schritt, k=110):
        for a, b in zip(P, P[1:]):
            a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.linalg.norm(b - a); n = np.array([u[1], -u[0]]) * aus; reihe(a, b, n, ab, z0, z1, w, f, schritt, k, .4)
    # Straßenlaternen
    zug(STRASSE, -1, 13, 8.5, 5., 3600, NAT, 24); zug(WEST, -1, 13, 8.5, 5., 3600, NAT, 24)
    for P, ab in ((STRASSE, 15), (WEST, 15)):       # Lichtkreise der Laternen auf der Straße
        for a, b in zip(P, P[1:]):
            a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); u = (b - a) / L; n = -np.array([u[1], -u[0]])
            for t in np.arange(12, L, 24): q = a + u * t + n * ab; F('SPOT', (*q, 9.), (*q, 0), 1500, NAT, .3, 130)
    # Laubengang zur Ihme: Leuchten unter der Decke, Garage dahinter
    zug(FLUSS, 1, 3.4, 5.2, 6.4, 420, GR, 11, 150); zug(FLUSS2, 1, 3.4, 5.2, 6.4, 420, GR, 11, 150); zug(FLUSS, 1, 16, 1., 9., 1300, GR, 22, 100); zug(FLUSS2, 1, 16, 1., 9., 1100, GR, 22, 100)
    # Innenhof: Kugelleuchten
    for i in range(8): x, y = np.array([-68., 18.]) + np.array([.966, .259]) * i * 21; F('POINT', (x, y, 14.8), None, 420, WWS, .4)
    for x, y in ((-150, -70), (-140, -95), (-120, -80), (-125, -20), (-160, -5), (-108, -118), (130, 110), (170, 150), (195, 180), (150, 125)): F('POINT', (x, y, 20.5), None, 700, WWS, .4)
    # Widerschein der Stadt auf den hohen Häusern
    for x, y, tx, ty, z, w in ((-290, 60, -215, -15, 34, 70000), (-150, 130, -110, 20, 48, 90000), (-20, 160, -20, 60, 18, 45000), (120, 190, 135, 85, 38, 60000), (230, 40, 135, 80, 38, 60000), (20, -90, 20, 20, 22, 60000), (-60, -110, -115, 20, 60, 60000), (-20, -130, -100, -70, 28, 60000), (-60, -190, -130, -140, 32, 60000), (-220, -200, -150, -130, 32, 60000), (-280, -100, -180, -70, 32, 65000), (260, 160, 185, 140, 20, 32000), (80, -70, 85, 40, 24, 45000), (-45, -110, -50, 5, 24, 45000), (-95, 155, -65, 45, 20, 38000), (70, 185, 35, 75, 20, 38000)):
        D = math.hypot(tx - x, ty - y); F('SPOT', (x, y, 14), (tx, ty, max(z, 14 + D * .3)), w * 1.9, ST, 5., 33)      # schmal und leicht nach oben: kein Lichtfleck auf Fluss und Straße
