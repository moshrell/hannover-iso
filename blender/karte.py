"""Karte in Blender rendern, stückweise und fortsetzbar: fertige Kacheln in blender/roh/<Stufe>/<x>_<y>.webp werden übersprungen.
Aufruf: python3 blender/karte.py <kern|nah|stadt|karten> [höchstens n Stücke]     (Raster = wie karte.js: Ursprung aus data/bbox.json → frame)
Stufen (CSS-Pixel je Einheit, Bilder doppelt so fein): 0 .09375 · 1 .1875 ganze Stadt · 2 .375 · 3 .75 · 4 1.5 Kern + Zusatzzonen · 5 3 rund um die Wahrzeichen; 0, 2, 3 werden in pyramide.py verkleinert."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bau import *; import bau, licht, modell
import cv2
S = [.09375, .1875, .375, .75, 1.5, 3]; T = 512; ROH = os.path.join(ROOT, 'blender/roh'); BB = json.load(open(os.path.join(ROOT, 'data/bbox.json'))); X0, X1, Y0, Y1 = BB['frame']
ec = [((x - y) * C30, (x + y) / 2) for x in (X0, X1) for y in (Y0, Y1)]; BX, BY = min(p[0] for p in ec), min(p[1] for p in ec) - 120
KX = math.cos(math.radians(52.371)) * 111320; AL = -.2757948
def wp(la, lo): x, y = (lo - 9.7375) * KX, -(la - 52.371) * 110540; return x * math.cos(AL) - y * math.sin(AL), x * math.sin(AL) + y * math.cos(AL)
def quad(b): return sg.Polygon([((x - y) * C30 - BX, (x + y) / 2 - BY) for x, y in (wp(b[0], b[1]), wp(b[0], b[3]), wp(b[2], b[3]), wp(b[2], b[1]))])
def lmbox(n):          # Rechteck der Zeichnung im Weltbild
    P = []
    for it in json.load(open(os.path.join(ROOT, 'blender/out', n + '.json')))['items']:
        if it['t'] == 'plane': o, u, v = (np.array(it[k]) for k in 'ouv'); P += [o + u * p[0] + v * p[1] for q in it['s'] for g in q['s'] for p in g['p'][:4]]
        elif it['t'] == 'lathe': P += [np.array([it['c'][0] + a * r, it['c'][1] + b * r, z]) for z, r in it['prof'] for a in (-1, 1) for b in (-1, 1)]
        elif it['t'] == 'poly': P += [np.array(p) for g in it['s'] for p in g['p']]
    P = np.array(P); u, v = (P[:, 0] - P[:, 1]) * C30 - BX, (P[:, 0] + P[:, 1]) / 2 - P[:, 2] - BY; return u.min(), v.min(), u.max(), v.max()
def glanz(im, k):      # zarter Lichthof um helle Stellen; im = uint8 BGR, k = Pixel je Einheit
    h = cv2.subtract(im, (150, 150, 150)); r = im
    for s, a in ((.9 * k, .38), (2.6 * k, .30)):
        if s < .5: continue
        f = 4 if s > 6 else 1; q = cv2.resize(h, None, fx=1 / f, fy=1 / f, interpolation=cv2.INTER_AREA) if f > 1 else h; b = cv2.GaussianBlur(q, (0, 0), s / f); b = cv2.resize(b, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_LINEAR) if f > 1 else b; r = cv2.addWeighted(r, 1, b, a * 1.9, 0)
    return r
def stueck(rect, ppu, spp, ziel, rand=48, abend_=1, pad=60, klein=False):       # rect im Weltbild (Einheiten)
    s = szene(); c = s.collection; x0, y0, x1, y1 = rect; m = rand / ppu; bx, by, bw, bh = x0 - m + BX, y0 - m + BY, x1 - x0 + 2 * m, y1 - y0 + 2 * m
    berg = gehrden()['berg'] * 2 if gehrden().get('berg') else 95 if gehrden() and bx - BX < 5600 and by - BY > 10500 else 0; a = [((u / C30 + 2 * v) / 2, (2 * v - u / C30) / 2) for u in (bx, bx + bw) for v in (by, by + bh + 100 + berg)]; box = (min(p[0] for p in a) - 10, min(p[1] for p in a) - pad, max(p[0] for p in a) + 10, max(p[1] for p in a) + 10)
    umgebung(c, box); R = sg.box(x0 - 60, y0 - 60, x1 + 60, y1 + 60)
    for n, b in LB.items():
        if R.intersects(sg.box(*b)):
            vor = set(bpy.data.objects); L_ = licht.lichter(n); alt_ = modell._lit
            if L_: modell._lit = licht.fensterlicht(n) or alt_       # mit Lichtplan: gleiche Strahler und Fenster wie in der 3D-Ansicht
            d, _ = wahrzeichen(n, c); modell._lit = alt_
            if L_:
                da = set(bpy.data.objects); L_(c, d); licht.kartenplus(n, c, d)
                for o in set(bpy.data.objects) - da:
                    if o.type == 'LIGHT': o.data.energy *= licht.KARTE.get(n, .4)       # die Karte ist heller belichtet als der Betrachter
            else: anstrahlen(c, d)
            for o in set(bpy.data.objects) - vor if hoch(n) else (): o.location.z += hoch(n)       # Modell und Strahler auf Geländehöhe
    blick(s, bx, by, bw, bh, ppu); out = []
    for md, f in ([(abend_, ziel)] if not isinstance(ziel, list) else [(1, ziel[0]), (0, ziel[1])]):
        modus(s, md); tmp = f'/tmp/kb_{os.getpid()}.png'; bild(s, tmp, spp); im = glanz(cv2.imread(tmp), ppu); out.append(im[rand:-rand, rand:-rand])
    return out
try: BOX = json.load(open(os.path.join(ROOT, 'blender/box.json')))['box']
except Exception: BOX = {}
LB = {n[:-5]: tuple(np.array(BOX[n[:-5]]) - [BX, BY, BX, BY]) if n[:-5] in BOX else lmbox(n[:-5]) for n in sorted(os.listdir(os.path.join(ROOT, 'blender/out')))}
def sichern(im, f, q=92): os.makedirs(os.path.dirname(f), exist_ok=True); cv2.imwrite(f + '.tmp.webp', im, [cv2.IMWRITE_WEBP_QUALITY, q]); os.replace(f + '.tmp.webp', f)
def zonen(): return [quad(BB['core'])] + [quad(b) for b in BB['extra']]
def plan(li):          # Kacheln einer Stufe
    U = T / S[li]
    if li == 4: G = so.unary_union([z.buffer(20) for z in zonen()])
    elif li == 5: G = so.unary_union([sg.box(b[0] - 14, b[1] - 14, b[2] + 14, b[3] + 14) for b in LB.values()])
    else: G = quad(BB['all']).buffer(60)
    a, b, c, d = G.bounds; return [(x, y) for x in range(int(a // U), int(c // U) + 1) for y in range(int(b // U), int(d // U) + 1) if G.intersects(sg.box(x * U, y * U, (x + 1) * U, (y + 1) * U))]
def lauf(li, spp, n):
    U = T / S[li]; P = plan(li); fehlt = [p for p in P if not os.path.exists(f'{ROH}/{li}/{p[0]}_{p[1]}.webp')]; G = {}
    q_ = 1 if li == 1 else 2; bau.KLEIN = li == 1
    for x, y in fehlt: G.setdefault((x // q_, y // q_), []).append((x, y))
    b = LB['neuesRathaus']; c = ((b[0] + b[2]) / 2 / U / q_, (b[1] + b[3]) / 2 / U / q_); K = sorted(G, key=lambda k: math.hypot(k[0] + .5 - c[0], (k[1] + .5 - c[1]) * 1.6)); print(f'Stufe {li}: {len(P)} Kacheln, offen {len(fehlt)} in {len(K)} Stücken', flush=True)
    for k in K[:n]:
        t = time.time(); L = G[k]; x0, y0, x1, y1 = min(x for x, _ in L), min(y for _, y in L), max(x for x, _ in L) + 1, max(y for _, y in L) + 1
        nah = any(sg.box(x0 * U, y0 * U, x1 * U, y1 * U).intersects(sg.box(*b)) for b in LB.values())      # ohne Wahrzeichen reichen weniger Strahlen
        im = stueck((x0 * U, y0 * U, x1 * U, y1 * U), S[li] * 2, spp if nah else min(spp, 6), None)[0]
        for x, y in L: q = im[(y - y0) * 1024:(y - y0 + 1) * 1024, (x - x0) * 1024:(x - x0 + 1) * 1024]; sichern(q, f'{ROH}/{li}/{x}_{y}.webp')
        print('fertig', li, k, len(L), '%.0f s' % (time.time() - t), flush=True)
    return len(K) - n
if __name__ == '__main__':
    was = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    if was == 'kern': r = lauf(4, 9, n)
    elif was == 'nah': r = lauf(5, 9, n)
    elif was == 'stadt': r = lauf(1, 6, n)
    else:               # Einzelbilder für die Karten: Abendlicht und Nacht, Seitenverhältnis 1:1
        L = [x for x in (['neuesRathaus', 'ihmezentrum'] + list(LB)) if not os.path.exists(f'{ROH}/karten/{x}-nacht.webp')]; L = list(dict.fromkeys(L))
        for x in L[:n]:
            b = LB[x]; w = max(b[2] - b[0], b[3] - b[1]) * 1.16 + 8; cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2; px = 1080      # Abendlicht wird in pyramide.py aus den fertigen Kacheln geschnitten (gleicher Ausschnitt)
            N_ = stueck((cx - w / 2, cy - w / 2, cx + w / 2, cy + w / 2), px / w, 12, None, abend_=0)[0]; sichern(N_, f'{ROH}/karten/{x}-nacht.webp', 88)
        r = len(L) - n
        if r <= 0 and not os.path.exists(f'{ROH}/karten/flughafen-abend.webp'):      # Zone kleiner als der Kartenausschnitt: Abendbild direkt rendern
            b = LB['flughafen']; w = max(b[2] - b[0], b[3] - b[1]) * 1.16 + 8; cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2; sichern(stueck((cx - w / 2, cy - w / 2, cx + w / 2, cy + w / 2), 1080 / w, 12, None)[0], f'{ROH}/karten/flughafen-abend.webp', 88)
    sys.exit(0 if r <= 0 else 3)
