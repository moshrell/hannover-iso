"""Lichtplan einzelner Gebäude nach Nachtfotos (statt anstrahlen() aus bau.py): lichter(name)(coll, d); welt(s) = blaue Stunde. Farben: Natrium warm, Halogen, Metalldampf kühl."""
import math, numpy as np
from bau import lampe
NAT, HAL, KUE, GRN, BER = (1, .58, .22), (1, .69, .37), (.90, 1., .86), (1, .93, .50), (1, .50, .10)
def rathaus(c, d):
    W = lambda x, y, z: (d['cx'] + x, d['cy'] + y, z); F = lambda typ, p, q, w, f, g=1., k=60: lampe(c, typ, W(*p), W(*q) if q else None, w, f, g, k)
    # Fassaden: Strahler im Rasen, unten hell, nach oben auslaufend
    for x in (-60, -48, -36, -25, 25, 36, 48, 60): F('SPOT', (x, 33.5 + 19, 1.), (x, 31, 12), 11000, HAL, .5, 95)               # Süd
    for x in (-15.5, -5.3, 5.3, 15.5): F('SPOT', (x, 60, 1.4), (x, 41, 13), 3000, HAL, .5, 90)
    for x in np.arange(-60, 61, 12): F('SPOT', (x, -33.4 - 19, 1.), (x, -33, 12), 11000, HAL, .5, 95)                          # Nord
    for s in (-1, 1):
        for y in (-26, -13, 0, 13, 26): F('SPOT', (s * 84, y, 1.), (s * 65, y, 12), 11000, HAL, .5, 95)                         # Ost und West
    for x in (-10.9, -.3, 10.3):                  # Loggien des Festsaals: Leuchten hinter der Brüstung
        for k in (-1.9, 1.9): F('SPOT', (x + k, 43.4, 7.8), (x + k * .4, 38.5, 13.5), 620, GRN, .15, 120)
        F('POINT', (x, 40.2, 5.2), None, 130, GRN, .3)
    # Kuppelbau: kühle Strahler auf den Dächern ringsum, unten auf den Schaft, oben auf die Kuppel
    for a in range(8):
        t = math.pi / 8 + a * math.pi / 4; F('SPOT', (27 * math.cos(t), 25 * math.sin(t), 32.5), (3 * math.cos(t), 3 * math.sin(t), 48), 13000, KUE, .8, 70); F('SPOT', (31 * math.cos(t), 29 * math.sin(t), 33), (0, 0, 66), 62000, KUE, .8, 34)
    for a in range(4): t = math.pi / 4 + a * math.pi / 2; F('SPOT', (9 * math.cos(t), 9 * math.sin(t), 69), (0, 0, 82), 2600, HAL, .3, 60)
    F('POINT', (0, 0, 80.5), None, 900, BER, .3)
    # Ecktürme: Fernstrahler auf Schaft und Haube, Leuchten am Umgang; Dächer daneben im Orange der Natriumlampen
    for s in (-1, 1):
        F('SPOT', (s * 41, 78, 6), (s * 41, 31, 38), 52000, HAL, 1., 32); F('SPOT', (s * 41, -5, 33), (s * 41, 31, 44), 9000, HAL, .6, 40); F('SPOT', (s * 74, 40, 24), (s * 41, 31, 42), 9000, HAL, .6, 40)
        F('SPOT', (s * 34., 33.5, 38.8), (s * 22, 27, 27), 9500, NAT, .3, 125); F('SPOT', (s * 48, 30, 37), (s * 57, 22, 25), 6500, NAT, .3, 125)
def werkzeug(c, d):       # Lampen im Gebäudesystem: F(Art, Ort, Ziel, Watt, Farbe, Größe, Kegel); reihe = Strahler vor einer Wand von a nach b, Abstand ab nach außen (rechts der Laufrichtung a→b im Plan mit y nach Süden)
    co, si = math.cos(d['phi']), math.sin(d['phi']); W = lambda p: (d['cx'] + p[0] * co - p[1] * si, d['cy'] + p[0] * si + p[1] * co, p[2])
    F = lambda typ, p, q, w, f, g=1., k=60: lampe(c, typ, W(p), W(q) if q else None, w, f, g, k)
    def reihe(a, b, n, ab, z0, z1, w, f, schritt=9., k=95, g=.4):
        a, b, n = np.array(a, float), np.array(b, float), np.array(n, float); L = np.linalg.norm(b - a); m = max(1, round(L / schritt))
        for i in range(m): p = a + (b - a) * (i + .5) / m; q = p + n * ab; F('SPOT', (*q, z0), (*p, z1), w, f, g, k)
    return F, reihe
WWS, MIL = (1, .80, .56), (1, .63, .30)       # warmweiß, mildes Natrium
def oper(c, d):       # nach Nachtfotos (Commons): Unterbau gelb, Giebel darüber warmweiß, Decken der Vorhallen hell
    F, reihe = werkzeug(c, d); G = (1, .66, .26)
    for s in (-1, 1): reihe((s * 17, 27), (s * 44, 27), (0, 1), 15, 1., 9, 6800, G); reihe((s * 17, -31), (s * 44, -31), (0, -1), 15, 1., 9, 5200, G); reihe((s * 44, -31), (s * 44, 27), (s, 0), 15, 1., 9, 5200, G)
    reihe((-16, 47), (16, 47), (0, 1), 13, 1., 9, 3000, G, 8.); reihe((-15, -45), (15, -45), (0, -1), 13, 1., 10, 4200, G)
    for x in np.arange(-13, 13.1, 5.2): F('SPOT', (x, 42.4, 1.), (x, 41., 8.5), 420, (1, .74, .36), .2, 130); F('SPOT', (x, 39.6, 9.4), (x, 37.6, 17), 900, (1, .74, .36), .2, 100)       # Vorhalle unten, Altan oben
    for x in np.arange(-14, 14.1, 5.6): F('SPOT', (x, 34.6, 20.6), (x, 27, 29), 2100, WWS, .3, 105)       # Giebel vom Dach der Vorhalle aus
    for s in (-1, 1): [F('SPOT', (s * 25, y, 22.4), (s * 17, y, 28.5), 2300, WWS, .3, 105) for y in np.arange(-27, 25, 7.)]
    for x in (-11, 0, 11): F('SPOT', (x, -37, 20.6), (x, -31, 29), 1500, WWS, .3, 105)
def markt(c, d):       # nach Nachtfotos (nur angesehen): das Licht sammelt sich in den Giebeln und der Glockenstube, der Schaft wird nach unten dunkler, Schiff und Chor nur im Laternenlicht, Helm grünlich kühl, Portal innen golden
    F, reihe = werkzeug(c, d); O = (1, .60, .24); G = (1, .70, .40)
    for s in (-1, 1): reihe((-15, s * 13), (24, s * 13), (0, s), 13, .9, 11, 2300, O, 6.5, 100)
    for a in (-.9, -.3, .3, .9): F('SPOT', (22 + 26 * math.cos(a), 26 * math.sin(a), .9), (24 + 4 * math.cos(a), 6 * math.sin(a), 11), 3000, O, .4, 85)
    for y in (-13, -5, 5, 13): F('SPOT', (-52, y, .9), (-35, y * .5, 14), 4600, O, .4, 80)
    for y in (-14, 14): F('SPOT', (-66, y * 1.5, 16), (-34, y * .1, 50), 46000, G, .8, 34)       # Turm West
    for s in (-1, 1): F('SPOT', (-25, s * 46, 14), (-25, s * 9.5, 48), 50000, G, .8, 36); F('SPOT', (-12, s * 11.5, 24.5), (-20, s * 9, 48), 5200, G, .4, 70); F('SPOT', (-32, s * 26, .9), (-26, s * 9, 15), 5200, O, .4, 80)
    F('SPOT', (4, 0, 41.5), (-16, 0, 56), 15000, G, .5, 56)
    for a in range(4): t = math.pi / 4 + a * math.pi / 2; F('SPOT', (-25 + 7.5 * math.cos(t), 7.5 * math.sin(t), 57), (-25, 0, 80), 24000, KUE, .4, 50)
    F('SPOT', (-33.3, 0, 1.1), (-33.0, 0, 5), 800, (1, .66, .24), .3, 165); F('SPOT', (-33.4, 0, 5.4), (-31.1, 0, 2.4), 60, (.80, .93, 1), .15, 95)       # Trichter von unten golden, Bronzetür kühl von oben
def altrat(c, d):       # Backsteingiebel und Marktseite warm angestrahlt, Karmarschflügel zurückhaltend
    F, reihe = werkzeug(c, d); O = (1, .60, .21)       # nach Nachtfotos: bernsteinfarben und gleichmäßig, Dächer dunkel
    reihe((-31, -17), (18, -17), (0, -1), 12, .9, 10, 4600, O, 6.); reihe((-32, -17), (-32, 18), (-1, 0), 13, .9, 10, 5200, O, 6.)
    reihe((-31, 19), (24, 19), (0, 1), 11, .9, 11, 3300, O, 7.); reihe((19, -17), (25.5, 18), (1, 0), 12, .9, 10, 3900, O, 6.)
    for y in (-9.5, 11): F('SPOT', (-52, y, 5), (-31, y, 22), 21000, O, .4, 36)
    for x in (-24.5, 16): F('SPOT', (x, -38, 5), (x, -17, 22), 21000, O, .4, 36); F('SPOT', (x, 37, 5), (x, 18, 22), 17000, O, .4, 36)
def schloss(c, d):       # nach Abendfotos: Fassaden zurückhaltend warmweiß, golden leuchten Freitreppe, Kaskade und Figuren
    F, reihe = werkzeug(c, d); w = (1, .78, .50)
    reihe((-30, -14.6), (30, -14.6), (0, 1), 5.5, .6, 8, 520, w, 5.4, 110, .2); reihe((-34, -31), (34, -31), (0, -1), 5.5, .6, 8, 520, w, 5.4, 110, .2)
    for x in (-7, 0, 7): F('SPOT', (x, 6, .8), (x, -14.6, 11.5), 2600, w, .3, 45); F('SPOT', (x, -48, .8), (x, -31, 12), 4600, w, .3, 45)
    for s in (-1, 1): reihe((s * 27, -10), (s * 29, 34), (-s, 0), 3.2, .5, 3.4, 170, w, 5., 125, .15); reihe((s * 37, -10), (s * 38.5, 34), (s, 0), 3.2, .5, 3.4, 170, w, 5., 125, .15); F('SPOT', (s * 33, 46, .6), (s * 33, 39, 4), 420, w, .2, 110)
    for x in (-62, -50, 45, 60): F('SPOT', (x, 47, .5), (x, 34, 3), 900, (1, .70, .38), .2, 90)
    for x in np.arange(-33, 34, 11): F('SPOT', (x, 26 if abs(x) < 25 else 42, .4), (x, 38, 3), 260, (1, .70, .38), .2, 100)
    for y in np.arange(80, 215, 22): [F('POINT', (x, y, 2.4), None, 260, (1, .66, .34), .15) for x in (-82, -30, 30, 82)]
    g = (1, .58, .20)
    for s in (-1, 1): F('POINT', (s * 4.2, -8.6, .5), None, 330, g, .15); F('POINT', (s * 8.2, -11.2, .5), None, 260, g, .15); F('POINT', (s * 2.2, -12.6, 2.6), None, 130, g, .1)
    for i in range(9): x = 43.4 + 16.2 * (i + .5) / 9; F('SPOT', (x, 33.4, .3), (x, 31, 3.4), 330 if i % 2 else 210, g, .12, 95)
def bahnhof(c, d):       # nach Nachtfotos: Ziegel im milden Platzlicht, die drei großen Fenster leuchten, Läden kühlweiß
    F, reihe = werkzeug(c, d)
    reihe((-17, 15.4), (17, 15.4), (0, 1), 17, 3., 13, 6200, MIL, 8.5, 80)
    for s in (-1, 1): reihe((s * 18, 12), (s * 67, 12), (0, 1), 15, 3., 9, 3600, MIL, 9., 85); reihe((s * 68, 16), (s * 86, 16), (0, 1), 15, 1., 12, 5200, MIL, 9., 80); reihe((s * 87, -13), (s * 87, 15), (s, 0), 13, 1., 12, 4600, MIL, 9., 80); reihe((s * 18, -14.6), (s * 85, -14.6), (0, -1), 9, 5.5, 11, 1400, (1, .82, .60), 11., 110)
    for x in (-10.6, 0, 10.6): F('SPOT', (x, 20.5, 5.6), (x, 15.2, 14.5), 1500, (1, .72, .38), .3, 100); F('POINT', (x, 18.4, 3.6), None, 240, (1, .84, .62), .3)
    for x in np.arange(-64, 65, 8.): F('POINT', (x, 17.6, 3.4), None, 150, (.96, 1, .92), .3) if abs(x) > 18 else None
    F('SPOT', (-6, 40, .5), (0, 32, 5), 1500, WWS, .2, 60); F('SPOT', (6, 40, .5), (0, 32, 5), 1500, WWS, .2, 60)
def erloeser(c, d):       # Backstein im warmen Flutlicht, Turm von allen Seiten bis in den Helm; plausibel, kein Nachtfoto gefunden
    F, reihe = werkzeug(c, d); O = (1, .60, .28); O2 = (1, .66, .36)
    for s in (-1, 1):
        reihe((-12, s * 7.4), (1, s * 7.4), (0, s), 8.5, .6, 6, 1500, O, 4.4, 100); F('SPOT', (5, s * 22, .6), (5, s * 11, 8), 3600, O, .4, 75); F('SPOT', (-24, s * 14, .6), (-15, s * 5.5, 6), 2600, O, .4, 80)
        F('SPOT', (-16.4, s * 34, 1.), (-16.4, s * 3, 21), 21000, O, .7, 44); F('SPOT', (-16.4, s * 40, 9), (-16.4, 0, 33), 15000, O2, .7, 32)
    F('SPOT', (-46, -5, 1.), (-19.4, 0, 19), 19000, O, .7, 46); F('SPOT', (-46, 5, 1.), (-19.4, 0, 19), 9000, O, .7, 46); F('SPOT', (-52, 0, 9), (-16.4, 0, 33), 15000, O2, .7, 32); F('SPOT', (-31, 0, .5), (-20, 0, 5), 1500, O, .3, 70)
    F('SPOT', (1, 0, 18.6), (-13.4, 0, 22), 2600, O2, .3, 90); F('SPOT', (4, 0, 18.4), (-16.4, 0, 33), 7000, O2, .4, 50)
    for y in (-11, 0, 11): F('SPOT', (31, y, .6), (15, y * .5, 6), 3600, O, .4, 75)
    F('SPOT', (-20.9, 0, 4.2), (-17.6, 0, 1.2), 120, (1, .78, .48), .12, 130)
def lichter(name): return PLAN.get(name) or {'neuesRathaus': rathaus, 'opernhaus': oper, 'marktkirche': markt, 'altesRathaus': altrat, 'herrenhausen': schloss, 'hauptbahnhof': bahnhof, 'erloeserkirche': erloeser}.get(name)
AN = {'altesRathaus': (.46, .66, .86), 'opernhaus': (.35, .6, .85), 'herrenhausen': (.55, .75, .9)}       # Anteil dunkler, gedimmter, normaler Fenster (Rest hell)
def fensterlicht(name):       # ersetzt modell._lit für Karten mit Lichtplan: abends sind die meisten Fenster dunkel
    if name not in AN: return None
    z = [31]; a, b, c = AN[name]
    def f(): z[0] = z[0] * 16807 % 2147483647; q = z[0] / 2147483647; return ' off' if q < a else ' dim' if q < b else '' if q < c else ' hi'
    return f
FARBE = {'neuesRathaus': {'cu': (.32, .60, .46), 'st': (.60, .445, .275), 'sg': (.66, .47, .26), 'dh': (.42, .31, .185), 'tl': (.46, .115, .045)}, 'marktkirche': {'brz': (.23, .145, .075), 'cu': (.30, .57, .44)}, 'erloeserkirche': {'rz2': (.27, .15, .095), 'cu': (.30, .55, .42)}, 'opernhaus': {'cu': (.36, .55, .36)}, 'herrenhausen': {'hrw': (.95, .84, .66), 'hrd': (.80, .69, .53)}}
EXP = {'erloeserkirche': 2.6, 'herrenhausen': 2.7, 'marktkirche': 2.6}       # Belichtung im Betrachter, sonst 2,05       # nur im Betrachter: Kupfer und Ziegel wirken im kühlen und im orangen Licht heller
KARTE = {'erloeserkirche': .85, 'neuesRathaus': .34, 'marktkirche': .85, 'opernhaus': .75, 'altesRathaus': .85, 'herrenhausen': 1.8, 'hauptbahnhof': 1.0}       # Stärke der Strahler auf der Karte (karte.py), sonst 0,4
def kartenplus(name, c, d):       # nur auf der Karte: das vergoldete Zifferblatt am Südgiebel, aus der Ferne sonst dunkel
    if name == 'marktkirche': F, _ = werkzeug(c, d); F('SPOT', (-17, 34, 40), (-25, 9, 53), 22000, (1, .74, .44), 1.2, 30)
def himmel(z):       # Farbe nach Höhe z = sin(Winkel): oben tiefblau, zum Horizont heller und violetter; dieselben Werte in dreid.js (himmel)
    q = max(0., min(1., z / .9)) ** .55; a, b = np.array((.070, .096, .240)), np.array((.012, .044, .225)); return a + (b - a) * q
def welt(s):
    nt = s.world.node_tree; n, l = nt.nodes, nt.links; g = n.new('ShaderNodeNewGeometry'); sp = n.new('ShaderNodeSeparateXYZ'); tc = n.new('ShaderNodeTexCoord'); l.new(tc.outputs['Generated'], sp.inputs[0]); r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    for i, z in enumerate((0., .06, .15, .3, .55, 1.)): q = e[0] if i == 0 else e[1] if i == 5 else e.new(z); q.position = z; q.color = (*himmel(z), 1)
    l.new(sp.outputs[2], r.inputs[0]); l.new(r.outputs[0], n['Background'].inputs[0]); gt = n.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = -.05; l.new(sp.outputs[2], gt.inputs[0]); l.new(gt.outputs[0], n['Background'].inputs[1])      # unter dem Horizont schwarz: sonst leuchtet der Himmel von unten in das hohle Haus
# ---- eigene Datei je Gebäude: blender/lichtplan/<name>.py mit plan(c, d) und wahlweise AN, FARBE, EXP, KARTE, KONF ----
PLAN, KONF = {}, {}
def plaene():
    import importlib.util, os, glob
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lichtplan', '*.py'))):
        n = os.path.basename(f)[:-3]; sp = importlib.util.spec_from_file_location('lp_' + n, f); m = importlib.util.module_from_spec(sp)
        try: sp.loader.exec_module(m)
        except Exception as e: print('!! lichtplan', n, type(e).__name__, e); continue
        PLAN[n] = m.plan; KONF[n] = {'r': 95, 'boden': 'nass', 'stadt': 170, **getattr(m, 'KONF', {})}
        for k, z in (('AN', AN), ('FARBE', FARBE), ('EXP', EXP), ('KARTE', KARTE)):
            if getattr(m, k, None) is not None: z[n] = getattr(m, k)
plaene()
