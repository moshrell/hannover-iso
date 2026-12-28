# Kein Nachtfoto gefunden (nur das Abendfoto Pavilion_of_Hope_(Expo_2000)_01.jpg und Hannover_Expo-Wal-2009.jpg, Glaswand von innen warm): Licht von innen, warme Bodenstrahler an den Rippen und unter dem Dachrand, Flosse kühl angestrahlt
from licht import werkzeug, NAT, HAL, KUE, GRN, WWS, MIL
import math, importlib.util, os
KONF = {'r': 74, 'boden': 'nass', 'stadt': 170}
AN = (.22, .48, .72)
FARBE = {'hex:6d7883': (.165, .195, .23), 'hex:4b545e': (.085, .10, .12), 'hex:7b4a30': (.34, .165, .085), 'hex:5a3828': (.24, .125, .07)}
EXP = 2.2
KARTE = 1.0
def plan(c, d):
    F, reihe = werkzeug(c, d); G = (1, .72, .42); K = (.80, .90, 1); CX, CY = -7., .2
    import modell as mo; s_ = importlib.util.spec_from_file_location('m_ew', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'modelle', 'expowal.py')); m = importlib.util.module_from_spec(s_); s_.loader.exec_module(m)
    for i, w in enumerate(m.BE): r = m.R(w); c_, s = math.cos(w), math.sin(w); F('SPOT', (CX + (r + 3.4) * c_, CY + (r + 3.4) * s, .4), (CX + r * .88 * c_, CY + r * .88 * s, 6.4), 1700, G, .3, 92)
    for a, b in zip(m.BE, m.BE[1:]): w = (a + b) / 2; r = m.R(w); F('SPOT', (CX + r * .86 * math.cos(w), CY + r * .86 * math.sin(w), .5), (CX + r * .70 * math.cos(w), CY + r * .70 * math.sin(w), 8.5), 800, G, .3, 115)
    for x, y in ((-31, 5), (-31, -4), (-36, 1)): F('SPOT', (x, y, .5), (x + 3, y * .6, 9), 1100, G, .3, 120)
    for i in range(9): w = i * 2 * math.pi / 9 + .2; F('SPOT', (CX + 62 * math.cos(w), CY + 50 * math.sin(w), 26), (CX + 8 * math.cos(w), CY + 5 * math.sin(w), 11.5), 15000, K, 1.4, 40)
    F('SPOT', (33, 9, .5), (27.5, 3.5, 4), 1500, K, .3, 80); F('SPOT', (31, -3, .5), (27.5, 2.5, 4), 1500, K, .3, 80)
    F('SPOT', (24, 9, .6), (31.5, 6.2, 13), 5200, K, .4, 60); F('SPOT', (33, -5, .6), (32, 5, 13), 5200, K, .4, 60); F('SPOT', (38, 18, .6), (36, 9, 18), 7000, K, .5, 62); F('SPOT', (47, 5, .6), (37, 8.5, 18), 7000, K, .5, 62); F('SPOT', (22, 26, 8), (35, 9, 17), 9000, K, .6, 40)
