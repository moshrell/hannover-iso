"""Eigene Insel der Karte weit außerhalb (Schloss Marienburg, 22 km südlich): GEBIET=marienburg python3 blender/insel.py offen|probe <Datei> [px je Einheit]|rendern <4|5> [n Stücke]|bauen <Ordner karte-3d der Website>
Gelände, Wald und Straßen: data/marienburg.* (tools/marienburg-daten.py). Gerechnet werden Stufe 4 (ganze Insel) und 5 (Schloss), der Rest wird verkleinert; der Rand läuft als Ellipse in den dunklen Grund aus.
Hannover und Gehrden bleiben Byte für Byte gleich. „bauen“ trägt in daten.js „insel“ ein (Rahmen, Mitte, y-Grenze der Kacheln; karte3d.js). Modell, Texte und Bilder vorher mit tools/einsetzen.py."""
import sys, os, json; os.environ.setdefault('GEBIET', 'marienburg'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import karte as k, bau, numpy as np, cv2
from shapely.geometry import box
S, T = k.S, k.T; N = 'marienburg'; assert bau.gehrden().get('berg'), 'GEBIET=marienburg setzen'
L = bau.gehrden()['lm'][N]; HO = bau.hoch(N); MU, MV = (L['cx'] - L['cy']) * k.C30 - k.BX, (L['cx'] + L['cy']) / 2 - k.BY - HO - 6; RU, RV = 830., 540.; ZU = 21000      # Mitte und Halbachsen im Weltbild; ab ZU beginnen die Kacheln der Insel
def plan(li):
    U = T / S[li]
    if li == 5: b = k.LB[N]; G = box(b[0] - 14, b[1] - 14, b[2] + 14, b[3] + 14)
    else: G = box(-1, -1, 1, 1).centroid.buffer(1, quad_segs=32); from shapely.affinity import affine_transform as at; G = at(G, [RU, 0, 0, RV, MU, MV])
    a, b, c, d = G.bounds; return [(x, y) for x in range(int(a // U), int(c // U) + 1) for y in range(int(b // U), int(d // U) + 1) if G.intersects(box(x * U, y * U, (x + 1) * U, (y + 1) * U))]
def rand(l, x, y):       # Deckkraft: innen voll, zum Ellipsenrand weich auf null
    U = T / S[l]; g = (np.arange(1024) + .5) / 1024; u, v = np.meshgrid((x + g) * U, (y + g) * U); r = np.hypot((u - MU) / RU, (v - MV) / RV); t = np.clip((.985 - r) / .36, 0, 1); return (t * t * (3 - 2 * t)).astype(np.float32)
if __name__ == '__main__':
    k.plan = plan; was = sys.argv[1]; fehlt = lambda li: sum(not os.path.exists(f'{k.ROH}/{li}/{x}_{y}.webp') for x, y in plan(li))
    if was == 'offen': print({li: (fehlt(li), len(plan(li))) for li in (4, 5)}, 'Mitte', round(MU), round(MV))
    elif was == 'probe': q = float(sys.argv[3]) if len(sys.argv) > 3 else .8; im = k.stueck((MU - RU, MV - RV, MU + RU, MV + RV), q, 5, None)[0]; cv2.imwrite(sys.argv[2], im)
    elif was == 'rendern': li = int(sys.argv[2]); k.lauf(li, 9, int(sys.argv[3]) if len(sys.argv) > 3 else 2)
    elif was == 'bauen':
        Z = os.path.abspath(sys.argv[2]); src = open(k.ROOT + '/blender/pyramide.py', encoding='utf8').read(); g = {'__file__': k.ROOT + '/blender/pyramide.py', '__name__': 'p'}; exec(compile(src[:src.index('GRUND = ')], 'pyramide', 'exec'), g); ton0 = g['ton']
        def ton(im, l):      # wie einsatz.py: der dunkle Wald bleibt grün
            q = ton0(im, l)
            if l not in g['WARM']: return q
            kalt = cv2.convertScaleAbs(ton0(im, 5), alpha=g['TIEF'].get(l, 1)); hell = cv2.GaussianBlur(im.max(2), (0, 0), 1.2).astype(np.float32); a = np.clip((hell - 20) / 22, 0, 1)[..., None]; return (q * a + kalt * (1 - a)).astype(np.uint8)
        put = lambda im, l, x, y, q: cv2.imwrite(f'{Z}/t/{l}/{x}_{y}.webp', im, [cv2.IMWRITE_WEBP_QUALITY, q]); lies = lambda l, x, y: cv2.imread(f'{k.ROH}/{l}/{x}_{y}.webp'); zahl = {}
        for l in range(6):
            for f in os.listdir(f'{Z}/t/{l}'):
                if int(f[:-5].split('_')[1]) * T / S[l] > ZU: os.remove(f'{Z}/t/{l}/{f}')
        for x, y in plan(5): put(ton(cv2.convertScaleAbs(lies(5, x, y), alpha=1.22), 5), 5, x, y, 82); zahl[5] = zahl.get(5, 0) + 1
        A = {(x, y): lies(4, x, y) for x, y in plan(4)}
        for l in (4, 3, 2, 1, 0):
            if l < 4:
                B = {}
                for (x, y), im in A.items(): Q = B.setdefault((x // 2, y // 2), np.zeros((1024, 1024, 3), np.uint8)); i, j = x % 2 * 512, y % 2 * 512; Q[j:j + 512, i:i + 512] = cv2.resize(im, (512, 512), interpolation=cv2.INTER_AREA)
                A = B
            for (x, y), im in A.items(): assert y * T / S[l] > ZU, (l, x, y); put(np.dstack([ton(cv2.convertScaleAbs(im, alpha=1.22), l), np.uint8(rand(l, x, y) * 255 + .5)]), l, x, y, 82 if l > 3 else 86); zahl[l] = zahl.get(l, 0) + 1
        d_ = open(Z + '/daten.js', encoding='utf8').read(); D = json.loads(d_[d_.index('{'):d_.rindex('}') + 1]); b = k.LB[N]; D['insel'] = {'box': [round(MU - RU), round(MV - RV), round(MU + RU), round(MV + RV)], 'y': ZU, 'mitte': [round((b[0] + b[2]) / 2), round((b[1] + b[3]) / 2 + 12)]}; D['labels'][N] = [round(float(b[0] + b[2]) / 2, 2), round(float(b[1]) + 6, 2)]; D['t'] = [' '.join(sorted(f[:-5] for f in os.listdir(f'{Z}/t/{l}'))) for l in range(6)]
        open(Z + '/daten.js', 'w', encoding='utf8').write('window.K3D=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n'); print('Insel', zahl, D['insel']); sys.path.insert(0, k.ROOT + '/tools'); import route; route.anwenden(Z)
