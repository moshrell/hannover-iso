"""Neue Detailzone um ein Gebäude auf der fertigen Website-Karte, ohne die übrige Karte zu rechnen (blender/roh darf leer sein). Ergänzt teilkarte.py, das nur vorhandene Kacheln ersetzt:
NAMEN=a,b python3 tools/neuezone.py offen|rendern <4|5> [n Stücke]|bauen <Ordner karte-3d>|zonen
Vorher koerper.py und box.py. Stufe 4 = alle Kacheln bis 420 Einheiten (sonst sieht man am PC den unscharfen Rand) um das Gebäude, am Rand weich auslaufend (wie pyramide.py: weich); Stufe 5 bis 14 Einheiten.
„bauen“ legt fehlende Kacheln an und ersetzt vorhandene nur, wo sie das Gebäude (+40) berührt; „zonen“ trägt die Rechtecke in data/bbox.json → extra ein, damit ein voller Lauf von karte.py dieselbe Fläche nimmt."""
import sys, os, json; R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R + '/blender')
import karte as k, numpy as np, cv2
from shapely.geometry import box
N = os.environ['NAMEN'].split(','); S, T = k.S, k.T; Z = os.path.abspath(sys.argv[2]) if sys.argv[1] == 'bauen' else os.environ.get('ZIEL', os.path.join(R, '../kravets-site/public/vorschau/karte-3d'))
da = lambda l: {tuple(map(int, f[:-5].split('_'))) for f in os.listdir(f'{Z}/t/{l}') if f.endswith('.webp')}
roh = lambda l, p: f'{k.ROH}/{l}/{p[0]}_{p[1]}.webp'
def um(l, r):
    U = T / S[l]; Q = [box(*k.LB[n]).buffer(r, join_style=2) for n in N]; return sorted({(x, y) for q in Q for x in range(int(q.bounds[0] // U), int(q.bounds[2] // U) + 1) for y in range(int(q.bounds[1] // U), int(q.bounds[3] // U) + 1)})
def saum4():       # vorhandene Randkacheln alter Zonen im Umkreis: sie laufen weich aus und müssten an der neuen Zone sonst einen unscharfen Streifen lassen → neu rechnen, Deckkraft neu
    q = [p for p in set(um(4, 420)) & da(4) if (a := cv2.imread(f'{Z}/t/4/{p[0]}_{p[1]}.webp', cv2.IMREAD_UNCHANGED)).shape[2] == 4 and a[..., 3].min() < 250]; return set(q)
def plan(l): return um(5, 14) if l == 5 else sorted(set(um(4, 40)) | (set(um(4, 420)) - da(4)) | saum4())
def wege(f): return cv2.imread(f, cv2.IMREAD_UNCHANGED) if os.path.exists(f) else np.zeros((1024, 1024, 4), np.uint8)
def rgba(im): return im if im.shape[2] == 4 else np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
def ab(im, f, q): cv2.imwrite(f, im[..., :3] if im.shape[2] == 4 and im[..., 3].min() > 253 else im, [cv2.IMWRITE_WEBP_QUALITY, q])
if __name__ == '__main__':
    was = sys.argv[1]; k.plan = plan
    if was == 'offen': print({l: (sum(not os.path.exists(roh(l, p)) for p in plan(l)), len(plan(l))) for l in (4, 5)})
    elif was == 'rendern': li = int(sys.argv[2]); sys.exit(0 if k.lauf(li, 9, int(sys.argv[3]) if len(sys.argv) > 3 else 2) <= 0 else 3)
    elif was == 'zonen':
        f = R + '/data/bbox.json'; J = json.load(open(f)); c, s = np.cos(k.AL), np.sin(k.AL)
        for n in N:
            d = json.load(open(f'{R}/blender/out/{n}.json')); b = k.LB[n]; q = [((u + k.BX) / k.C30, (v + k.BY) * 2) for u in (b[0], b[2]) for v in (b[1], b[3])]; e = 300      # Weltmeter um die Mitte
            P = [(d['cx'] + a, d['cy'] + g) for a in (-e, e) for g in (-e, e)]; L = [(x * c + y * s, -x * s + y * c) for x, y in P]; la = [52.371 - y / 110540 for _, y in L]; lo = [9.7375 + x / k.KX for x, _ in L]; r = [*(round(float(v), 4) for v in (min(la), min(lo), max(la), max(lo)))]
            if k.quad(J['core']).contains(k.quad(r)) or r in J['extra']: continue
            J['extra'].append(r); print(n, r)
        open(f, 'w').write(json.dumps(J, ensure_ascii=False, indent=1))
    else:
        src = open(R + '/blender/pyramide.py', encoding='utf8').read(); g = {'__file__': R + '/blender/pyramide.py', '__name__': 'p'}; exec(compile(src[:src.index('GRUND = ')], 'pyramide', 'exec'), g); ton = g['ton']; zahl = {}
        P4 = plan(4); alt4 = da(4); neu4 = (set(P4) - alt4) | saum4(); F = alt4 | neu4; h = 8; q = T / S[4] / h; m = np.zeros([int((max(t[i] for t in F) + 3) * q) for i in (1, 0)], np.uint8)
        for a, b in F: m[int(round(b * q)):int(round((b + 1) * q)), int(round(a * q)):int(round((a + 1) * q))] = 1
        d = np.clip((cv2.distanceTransform(m, cv2.DIST_L2, 5) - 1.5) / 24, 0, 1); fm = (d * d * (3 - 2 * d)).astype(np.float32)
        def weich(l, x, y): f = 1 / (S[l] * 2 * h); return cv2.warpAffine(fm, np.float32([[f, 0, x * 1024 * f - .5], [0, f, y * 1024 * f - .5]]), (1024, 1024), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
        for p in plan(5): ab(ton(cv2.imread(roh(5, p)), 5), f'{Z}/t/5/{p[0]}_{p[1]}.webp', 82); zahl[5] = zahl.get(5, 0) + 1
        nah4 = set(um(4, 40)); fein = {p: cv2.imread(roh(4, p)) for p in P4}
        for p in P4:
            f = f'{Z}/t/4/{p[0]}_{p[1]}.webp'
            if p in neu4: a = np.uint8(weich(4, *p) * 255 + .5)
            else: a = rgba(wege(f))[..., 3]
            ab(np.dstack([ton(fein[p], 4), a]), f, 82); zahl[4] = zahl.get(4, 0) + 1
        for l in (3, 2, 1, 0):       # grobe Stufen: nur der Ausschnitt der gerechneten Kacheln
            v = 2 ** (4 - l); w = 1024 // v; G = {}
            for x, y in P4: G.setdefault((x // v, y // v), []).append((x, y))
            for (X, Y), L in G.items():
                f = f'{Z}/t/{l}/{X}_{Y}.webp'; im = rgba(wege(f)); a = weich(l, X, Y)
                for x, y in L:
                    r = (slice((y % v) * w, (y % v + 1) * w), slice((x % v) * w, (x % v + 1) * w)); n_ = ton(cv2.resize(fein[(x, y)], (w, w), interpolation=cv2.INTER_AREA), l)
                    if l > 1: im[r] = np.dstack([n_, np.uint8(a[r] * 255 + .5) if (x, y) in neu4 else im[r][..., 3]])
                    else: q_ = (a[r] if (x, y) in neu4 else np.ones((w, w), np.float32))[..., None]; im[r] = np.dstack([np.uint8(im[r][..., :3] * (1 - q_) + n_ * q_ + .5), im[r][..., 3]])
                ab(im, f, 84 if l > 1 else 90); zahl[l] = zahl.get(l, 0) + 1
        print('Kacheln', zahl, 'neu in Stufe 4:', len(neu4))
