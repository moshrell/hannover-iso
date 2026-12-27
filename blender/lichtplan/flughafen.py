"""Flughafen: nach Nachtfotos (nur angesehen): airliners.de "LED-Vorfeldbeleuchtung am Flughafen Hannover", aerotelegraph.com Vorfeld bei Gate 18, Commons "Terminal B am Abend". Das Licht kommt von den Vorfeldmasten (LED, kaltweiß),
die Glasreihen der Terminals sind warm und hell, im Erdgeschoss kleine Strahler vor dem Klinker, Fassaden selbst fast schwarz, Turmkopf angestrahlt. Geraten: Stadtseite, Parkhaus, Hotel."""
import math, numpy as np, os, importlib.util
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
KONF = {'r': 335, 'boden': 'apron', 'stadt': 365}
AN = (.5, .66, .88)
FARBE = {'rf': (.084, .087, .088), 'hex:332c28': (.072, .056, .046), 'iron': (.095, .075, .062), 'stamm': (.36, .37, .38), 'baum': (.50, .455, .38), 'ltr': (1, .94, .84), 'pls': (.50, .455, .38), 'glk': (1.1, 1.2, 1.1), 'lge': (1.6, .95, .06)}
EXP = 2.3
KARTE = .8
MASTEN = ((-200., 60.), (-104., 116.), (44., 112.), (120., 150.), (262., 140.), (-150., 88.), (-28., 142.), (212., 174.), (-292., 40.))       # wie in modelle/flughafen.py
TA = [(-207, -98), (-234, -100), (-273, -17), (-259, 3), (-168, -3)]; TB = [(-103, 28), (-62, 108.5), (-38, 108.5), (9.5, 28)]; TC = [(121, 17), (176, 118.5), (212, 118.5), (276, 20), (262, 3)]
HOEFE = [(x, y - .3, 25.6, .84, .94, 1., 5.) for x, y in MASTEN]       # Lichthof im Betrachter (bodenglatt.py): nur die Masten, nicht jedes Kabinenfenster
def plan(c, d):
    F, reihe = werkzeug(c, d); LED = (.84, .94, 1); WA = (1, .78, .50)
    for x, y in MASTEN:       # Masten: Lichtkreis auf dem Beton, Rest zum Gebäude hin
        F('SPOT', (x, y - .3, 25.3), (x, y - 6, 0), 26000, LED, .8, 125)
        for w in (-1.05, 0, 1.05): F('SPOT', (x, y - .6, 25.4), (x + 38 * math.sin(w), y - 38 * math.cos(w), 2), 15000, LED, .8, 85)
    for P in (TA, TB, TC):       # Strahler unter dem Vordach im Erdgeschoss
        for a, b in zip(P, P[1:]):
            a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); u = (b - a) / L; m = np.array([-u[1], u[0]]); mi = np.mean(P, 0); m = m if m @ ((a + b) / 2 - mi) > 0 else -m; k = max(1, round(L / 9))
            for i in range(k): q = a + u * L * (i + .5) / k + m * .9; F('SPOT', (*q, 3.9), (*(q + m * .2), 0), 420, WA, .2, 140)
    for i in range(12): F('SPOT', (12 + i * 8, 38.9, 3.9), (12 + i * 8, 39.4, 0), 380, WA, .2, 140)
    u, m = np.array([.891, .454]), np.array([-.454, .891])       # Mittelbau
    for i in range(8): q = np.array([-164., -5.]) + u * (5 + i * 8.4) + m * 1.3; F('SPOT', (*q, 3.8), (*(q + m * .3), 0), 420, WA, .2, 140)
    # Vorfahrten: Laternen auf der oberen Ebene
    for x, y in ((-80, -45), (-46, -45), (-12, -45), (-80, -8), (-46, -8), (-12, -8), (-140, -70), (-165, -50), (-175, -100), (-120, -58), (30, -40), (66, -40), (102, -40), (145, -20), (175, -20), (205, -20), (235, -20), (260, -20), (105, -10)): F('SPOT', (x, y, 13), (x, y, 5), 2300, WWS, .4, 140)
    # Turm: Strahler auf den Auslegern über der Kanzel und unter dem Kragen
    x, y = -197., -148.
    for i in range(7): t = i * 2 * math.pi / 7; F('SPOT', (x + 14.5 * math.cos(t), y + 14.5 * math.sin(t), 41.), (x + 10.5 * math.cos(t), y + 10.5 * math.sin(t), 35.), 1500, (1, .95, .90), .2, 120)
    for i in range(4): t = .6 + i * math.pi / 2; F('SPOT', (x + 8 * math.cos(t), y + 8 * math.sin(t), 26.), (x + 2 * math.cos(t), y + 2 * math.sin(t), 13), 2600, (1, .95, .90), .2, 75); F('SPOT', (x + 26 * math.cos(t), y + 26 * math.sin(t), 2.), (x, y, 31), 4200, WWS, .4, 42); F('SPOT', (x + 9 * math.cos(t), y + 9 * math.sin(t), 40.), (x, y, 50), 1500, LED, .2, 60)
    # Hotel und Parkhaus: Straßenlicht, zurückhaltend
    for t in np.linspace(-.42, .42, 7): F('SPOT', (76 + 197 * math.sin(t), 20 - 197 * math.cos(t), 6.), (76 + 180 * math.sin(t), 20 - 180 * math.cos(t), 7), 1800, WWS, .5, 100)
    for x, y, tx, ty in ((15, -110, 35, -89), (140, -110, 118, -89), (50, -70, 60, -80), (105, -70, 95, -80), (45, -115, 62, -115), (107, -115, 90, -115)): F('SPOT', (x, y, 6), (tx, ty, 8), 3200, WWS, .5, 100)
    for x, y, tx, ty in ((-120, -178, -120, -160), (-75, -150, -78, -143), (-40, -136, -40, -121), (14, -106, -5, -98), (-175, -140, -158, -138), (-45, -44, -45, -57)): F('SPOT', (x, y, 7), (tx, ty, 8), min(3600, 14 * math.dist((x, y), (tx, ty)) ** 2), WWS, .5, 105)
    for x, y in ((-110, -125), (-60, -105), (-90, -85), (-30, -85), (-135, -135)): F('POINT', (x, y, 19.), None, 700, LED, .4)       # Leuchten unter den Solardächern
