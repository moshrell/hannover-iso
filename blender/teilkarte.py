"""Einzelne Gebäude auf der fertigen Website-Karte erneuern, ohne die übrige Karte zu rechnen (blender/roh darf leer sein):
python3 blender/teilkarte.py offen|rendern <4|5> [n Stücke]|bauen <Ordner karte-3d>   (Namen in NAMEN="a,b,c")
Vorher koerper.py und box.py. „bauen“ ersetzt nur Kacheln, die ein genanntes Gebäude berührt; in den groben Stufen nur den Ausschnitt der neu gerechneten Kacheln."""
import sys, os, json, glob; R_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, R_)
import karte as k, numpy as np, cv2
from shapely.geometry import box
N = os.environ['NAMEN'].split(','); S, T = k.S, k.T
def plan(li):
    U = T / S[li]; r = {4: 40, 5: 14}[li]; G = k.so.unary_union([box(*k.LB[n]).buffer(r) for n in N]); a, b, c, d = G.bounds
    return [(x, y) for x in range(int(a // U), int(c // U) + 1) for y in range(int(b // U), int(d // U) + 1) if G.intersects(box(x * U, y * U, (x + 1) * U, (y + 1) * U))]
if __name__ == '__main__':
    was = sys.argv[1]; k.plan = plan; roh = lambda l, x, y: f'{k.ROH}/{l}/{x}_{y}.webp'
    if was == 'offen': print({l: (sum(not os.path.exists(roh(l, *p)) for p in plan(l)), len(plan(l))) for l in (4, 5)})
    elif was == 'rendern': li = int(sys.argv[2]); sys.exit(0 if k.lauf(li, 9, int(sys.argv[3]) if len(sys.argv) > 3 else 2) <= 0 else 3)
    else:
        Z = os.path.abspath(sys.argv[2]); src = open(R_ + '/pyramide.py', encoding='utf8').read(); g = {'__file__': R_ + '/pyramide.py', '__name__': 'p'}; exec(compile(src[:src.index('GRUND = ')], 'pyramide', 'exec'), g); ton = g['ton']; neu = {}; import bau; GEH = all(n in bau.gehrden().get('hoch', {}) for n in N)
        if GEH:          # Gehrden: wie in einsatz.py, der dunkle Wald bleibt grün (warmes Licht nur an hellen Stellen verstärken)
            ton0 = ton
            def ton(im, l):
                q = ton0(im, l)
                if l not in g['WARM']: return q
                kalt = cv2.convertScaleAbs(ton0(im, 5), alpha=g['TIEF'].get(l, 1)); hell = cv2.GaussianBlur(im.max(2), (0, 0), 1.2).astype(np.float32); a = np.clip((hell - 20) / 22, 0, 1)[..., None]; return (q * a + kalt * (1 - a)).astype(np.uint8)
        def rand_(alt, im, l, X, Y, w):      # Stadtrand der groben Stufen: Abdunklung aus der alten Kachel übernehmen (alt = im·a + Grund·(1 − a)), nur rund um die Gebäude einsetzen
            G_ = np.array((32, 20, 11), np.float32); s_ = S[l] * 2; m = np.zeros((w, w), np.float32)
            for n in N: b = k.LB[n]; cv2.rectangle(m, (int(b[0] * s_) - X - 3, int(b[1] * s_) - Y - 3), (int(b[2] * s_) - X + 3, int(b[3] * s_) - Y + 3), 1., -1)
            fr = m < .5; d, e = im.astype(np.float32) - G_, alt.astype(np.float32) - G_; a_ = float(np.clip((d[fr] * e[fr]).sum() / max(1., (d[fr] ** 2).sum()), 0, 1)) if fr.sum() > 50 else 1.; m = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5))), (0, 0), 1.5)[..., None]; print('  Stufe', l, 'Rand', round(a_, 2)); return np.clip(alt * (1 - m) + (d * a_ + G_) * m + .5, 0, 255).astype(np.uint8)
        for l in (5, 4):
            for x, y in plan(l):
                f = f'{Z}/t/{l}/{x}_{y}.webp'
                if not os.path.exists(f): print('!! Kachel fehlt auf der Website', l, x, y); continue
                alt = cv2.imread(f, cv2.IMREAD_UNCHANGED); im = ton(cv2.imread(roh(l, x, y)), l)
                if alt.shape[2] == 4: im = np.dstack([im, alt[..., 3]])
                cv2.imwrite(f, im, [cv2.IMWRITE_WEBP_QUALITY, 82]); neu.setdefault(l, []).append((x, y))
        for l in (3, 2, 1, 0):          # grobe Stufen: neu gerechneten Ausschnitt verkleinern und einsetzen
            q = 2 ** (4 - l); w = 1024 // q; G = {}
            for x, y in plan(4): G.setdefault((x // q, y // q), []).append((x, y))
            for (X, Y), L in G.items():
                f = f'{Z}/t/{l}/{X}_{Y}.webp'
                if not os.path.exists(f): print('!! Kachel fehlt', l, X, Y); continue
                a = cv2.imread(f, cv2.IMREAD_UNCHANGED)
                for x, y in L:
                    r = (slice((y % q) * w, (y % q + 1) * w), slice((x % q) * w, (x % q + 1) * w), slice(0, 3)); im = ton(cv2.resize(cv2.imread(roh(4, x, y)), (w, w), interpolation=cv2.INTER_AREA), l)
                    a[r] = rand_(a[r], im, l, x * w, y * w, w) if GEH and l < 2 else im
                cv2.imwrite(f, a, [cv2.IMWRITE_WEBP_QUALITY, 90]); neu.setdefault(l, []).append((X, Y))
        # Zeiger auf der Karte: Uhren der genannten Gebäude neu
        d_ = open(Z + '/daten.js', encoding='utf8').read(); i, j = d_.index('{'), d_.rindex('}') + 1; D = json.loads(d_[i:j]); UB = json.load(open(R_ + '/box.json'))['uhren']
        D['clocks'] = [u for u in D['clocks'] if u['n'] not in N] + [{**u, 'm': [*u['m'][:4], round(u['m'][4] - k.BX, 2), round(u['m'][5] - k.BY, 2)]} for u in UB if u['n'] in N]
        open(Z + '/daten.js', 'w', encoding='utf8').write(d_[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + d_[j:]); print({l: len(v) for l, v in neu.items()}, 'Uhren', len(D['clocks']))
        sys.path.insert(0, os.path.join(R_, '../tools')); import route; route.anwenden(Z)
