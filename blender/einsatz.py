"""Gehrden in die fertige Karte einsetzen, ohne Hannover neu zu rechnen: python3 blender/einsatz.py <offen|rendern <4|5|1> [n Stücke]|bauen <Ordner karte-3d der Website>>
Rohkacheln landen wie sonst in blender/roh. „bauen“ schreibt nur die Kacheln von Gehrden nach t/; die Kacheln von Hannover bleiben Byte für Byte gleich."""
import sys, os, json, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import karte as k, bau, numpy as np, cv2, math
from shapely.geometry import box
S, T = k.S, k.T; GZ = next(i for i, e in enumerate(k.BB['extra']) if e[1] < 9.6); ZONE = k.quad(k.BB['extra'][GZ]); NEU = [n for n in k.LB if n in bau.gehrden()['hoch']]; EINS = [(0, 4), (1, 4), (0, 5), (1, 5)]
def plan(li):
    if li == 1: return EINS
    U = T / S[li]; G = ZONE.buffer(20) if li == 4 else k.so.unary_union([box(b[0] - 14, b[1] - 14, b[2] + 14, b[3] + 14) for b in (k.LB[n] for n in NEU)]); a, b, c, d = G.bounds
    return [(x, y) for x in range(int(a // U), int(c // U) + 1) for y in range(int(b // U), int(d // U) + 1) if G.intersects(box(x * U, y * U, (x + 1) * U, (y + 1) * U))]
if __name__ == '__main__':
    k.plan = plan; was = sys.argv[1]; fehlt = lambda li: sum(not os.path.exists(f'{k.ROH}/{li}/{x}_{y}.webp') for x, y in plan(li))
    if was == 'offen': print({li: (fehlt(li), len(plan(li))) for li in (4, 5, 1)}, NEU)
    elif was == 'rendern': li = int(sys.argv[2]); k.lauf(li, {4: 9, 5: 9, 1: 6}[li], int(sys.argv[3]) if len(sys.argv) > 3 else 2)
    elif was == 'bauen':
        Z = sys.argv[2]; src = open(os.path.join(k.ROOT, 'blender/pyramide.py'), encoding='utf8').read(); kopf_ = src[:src.index("os.makedirs(WEB, exist_ok=True)")] if "os.makedirs(WEB, exist_ok=True)" in src else src[:src.index("GRUND = ")]
        g = {'__file__': os.path.join(k.ROOT, 'blender/pyramide.py'), '__name__': 'p'}; exec(compile(kopf_, 'pyramide', 'exec'), g); ton0 = g['ton']; GRUND = np.array((32, 20, 11), np.float32)
        lies = lambda l, x, y: cv2.imread(f'{k.ROH}/{l}/{x}_{y}.webp'); put = lambda im, l, x, y, q: cv2.imwrite(f'{Z}/t/{l}/{x}_{y}.webp', im, [cv2.IMWRITE_WEBP_QUALITY, q])
        d_ = open(Z + '/daten.js', encoding='utf8').read(); D = json.loads(d_[d_.index('{'):d_.rindex('}') + 1]); alt1 = {tuple(map(int, s.split('_'))) for s in D['t'][1].split()}
        def ton(im, l):      # wie in pyramide.py, aber der dunkle Wald bleibt grün: die Verstärkung des warmen Lichts gilt nur für helle Stellen
            q = ton0(im, l)
            if l not in g['WARM']: return q
            kalt = ton0(im, 5); kalt = cv2.convertScaleAbs(kalt, alpha=g['TIEF'].get(l, 1)); hell = cv2.GaussianBlur(cv2.max(cv2.max(im[..., 0], im[..., 1]), im[..., 2]), (0, 0), 1.2).astype(np.float32); a = np.clip((hell - 20) / 22, 0, 1)[..., None]; r = q[..., :3] * a + kalt[..., :3] * (1 - a)
            return np.dstack([r.astype(np.uint8), q[..., 3:]]) if q.shape[2] == 4 else r.astype(np.uint8)
        # Übergang der feinen Stufen auf die ferne Stadt (wie weich() in pyramide.py, nur für diese Zone)
        F = plan(4); h = 8; q = T / S[4] / h; m = np.zeros([int((max(t[i] for t in F) + 3) * q) for i in (1, 0)], np.uint8)
        for a, b in F: m[int(round(b * q)):int(round((b + 1) * q)), int(round(a * q)):int(round((a + 1) * q))] = 1
        dd = np.clip((cv2.distanceTransform(m, cv2.DIST_L2, 5) - 1.5) / 24, 0, 1); fm = (dd * dd * (3 - 2 * dd)).astype(np.float32)
        def weich(l, x, y): f = 1 / (S[l] * 2 * h); return cv2.warpAffine(fm, np.float32([[f, 0, x * 1024 * f - .5 + f / 2], [0, f, y * 1024 * f - .5 + f / 2]]), (1024, 1024), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
        def rand(im, l, x, y):
            a = weich(l, x, y); a = a * (im[..., 3] / 255. if im.shape[2] == 4 else 1); return im[..., :3] if a.min() > .996 else np.dstack([im[..., :3], np.uint8(np.clip(a * 255 + .5, 0, 255))])
        def halb(src, hol):
            out = {}
            for x, y in {(a // 2, b // 2) for a, b in src}:
                Q = np.zeros((2048, 2048, 4), np.uint8)
                for i in (0, 1):
                    for j in (0, 1):
                        if (2 * x + i, 2 * y + j) in src: c = hol(2 * x + i, 2 * y + j); Q[j * 1024:(j + 1) * 1024, i * 1024:(i + 1) * 1024] = c if c.shape[2] == 4 else np.dstack([c, np.full((1024, 1024), 255, np.uint8)])
                out[(x, y)] = cv2.resize(Q, (1024, 1024), interpolation=cv2.INTER_AREA)
            return out
        neu = {l: set() for l in range(6)}; alt = {l: set(D['t'][l].split()) for l in range(6)}
        for x, y in plan(5): put(ton(lies(5, x, y), 5), 5, x, y, 82); neu[5].add((x, y))
        for x, y in F: put(rand(ton(lies(4, x, y), 4), 4, x, y), 4, x, y, 82); neu[4].add((x, y))
        a3 = halb(set(F), lambda x, y: lies(4, x, y)); a2 = halb(set(a3), lambda x, y: a3[(x, y)]); a1 = halb(set(a2), lambda x, y: a2[(x, y)])
        for l, A in ((3, a3), (2, a2)):
            for (x, y), im in A.items(): assert f'{x}_{y}' not in alt[l] or os.environ.get('NOCHMAL'), 'Kachel gehört zu Hannover'; put(rand(ton(im, l), l, x, y), l, x, y, 84); neu[l].add((x, y))
        # Stufe 1 und 0: Maske des Stadtrands alt (nur Hannover) und neu (mit Gehrden), östlich davon alt, damit die Nachbarkacheln anschließen
        M = bau.mitte(); nn = len(bau.gehrden()['b']); zo = [k.quad(b) for b in [k.BB['core']] + [e for i, e in enumerate(k.BB['extra']) if i != GZ]]
        def maske(H, hat_, zonen):
            P = np.array([np.array(b[0]).reshape(-1, 2).mean(0) for b in H]); u, v = (P[:, 0] - P[:, 1]) * k.C30 - k.BX, (P[:, 0] + P[:, 1]) / 2 - k.BY; q = T / S[1] / 20; nx, ny = [int((max(t[i] for t in hat_) + 2) * q) for i in (0, 1)]
            m = np.histogram2d(v / 20, u / 20, bins=(ny, nx), range=((0, ny), (0, nx)))[0].astype(np.float32); m = cv2.GaussianBlur(np.minimum(m, 1), (0, 0), 17); m = np.clip(m / .045, 0, 1)
            for z, r_ in zonen: cv2.fillPoly(m, [np.int32(np.array(z.buffer(r_).exterior.coords) / 20)], 1.)
            m = cv2.GaussianBlur(m, (0, 0), 12); hat = np.zeros_like(m)
            for a, b in hat_: hat[int(b * q):int((b + 1) * q) + 1, int(a * q):int((a + 1) * q) + 1] = 1
            d = cv2.distanceTransform(np.pad(hat, 1).astype(np.uint8), cv2.DIST_L2, 5)[1:-1, 1:-1]; m *= np.clip((d - 2) / 26, 0, 1); return m * m * (3 - 2 * m)
        ma = maske(M['b'][:-nn], alt1, [(z, 700) for z in zo]); mn = maske(M['b'], alt1 | set(EINS), [(z, 700) for z in zo] + [(ZONE, 520)]); u = np.arange(ma.shape[1]) * 20.; w = np.clip((u - 4950) / 460, 0, 1); w = w * w * (3 - 2 * w); mk = mn * (1 - w) + ma * w
        def saum(im, l, x, y): f = 1 / (S[l] * 2 * 20); a = cv2.warpAffine(mk.astype(np.float32), np.float32([[f, 0, x * 1024 * f - .5], [0, f, y * 1024 * f - .5]]), (1024, 1024), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)[..., None]; return np.clip(im[..., :3] * a + GRUND * (1 - a) + np.random.default_rng(1).random((1024, 1024, 1), np.float32), 0, 255).astype(np.uint8)
        eins = {}
        for x, y in EINS:
            im = lies(1, x, y)
            if (x, y) in a1: o = a1[(x, y)]; a = (weich(1, x, y) * (o[..., 3] / 255.))[..., None]; im = np.uint8(im * (1 - a) + o[..., :3] * a + .5)
            eins[(x, y)] = im; put(saum(ton(im, 1), 1, x, y), 1, x, y, 84); neu[1].add((x, y))
        for (x, y), im in halb(set(EINS), lambda x, y: eins[(x, y)]).items(): put(saum(ton(im, 0), 0, x, y), 0, x, y, 84); neu[0].add((x, y))
        print('geschrieben', {l: len(v) for l, v in neu.items()}, 'davon ersetzt', {l: len({f'{x}_{y}' for x, y in v} & alt[l]) for l, v in neu.items()})
        # Rest der Website-Fassung: Modelle, Standbilder, Skript, daten.js, lm.json
        import base64, struct, shutil, hashlib
        for n in NEU:
            j = json.load(open(f'{k.ROOT}/blender/web/pakete/k_{n}.json')); h_ = json.dumps(j['kopf'], separators=(',', ':')).encode(); open(f'{Z}/m/{n}.bin', 'wb').write(struct.pack('<I', len(h_)) + h_ + base64.b64decode(j['b']))
            for a in ('abend', 'nacht'): cv2.imwrite(f'{Z}/g/{n}-{a}.webp', cv2.imread(f'{k.ROOT}/blender/bilder/{n}-{a}.png'), [cv2.IMWRITE_WEBP_QUALITY, 84])
        for f in ('karte3d.js', 'karte3d.css'): shutil.copy(f'{k.ROOT}/blender/site/{f}', Z)
        lm = json.load(open(Z + '/lm.json', encoding='utf8'))['lm']
        for n in NEU:
            m = json.load(open(f'{k.ROOT}/landmarks/meta/{n}.json')); lm[n] = {q: m[q] for q in ('title', 'fact', 'kat', 'year', 'arch', 'addr', 'seo', 'studio', 'rank') if q in m}; b = k.LB[n]; d = json.load(open(f'{k.ROOT}/blender/out/{n}.json')); D['labels'][n] = [round((b[0] + b[2]) / 2 if n != 'gburgbergturm' else (d['cx'] - d['cy']) * k.C30 - k.BX, 2), round(b[1], 2)]
        D['box'][0] = min(D['box'][0], 1750.); D['t'] = [' '.join(sorted(f[:-5] for f in os.listdir(f'{Z}/t/{l}'))) for l in range(6)]; H = hashlib.md5(); [H.update(open(f, 'rb').read()) for f in sorted(glob.glob(Z + '/**/*', recursive=True)) if os.path.isfile(f) and os.path.basename(f) not in ('daten.js', 'lm.json')]; H.update(json.dumps([lm, D['labels'], D['clocks']], sort_keys=True).encode()); D['v'] = H.hexdigest()[:8]; D['lm'] = lm
        open(Z + '/daten.js', 'w', encoding='utf8').write('window.K3D=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n'); json.dump({'v': D['v'], 'lm': lm}, open(Z + '/lm.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':')); print('Website', D['v'], len(lm), 'Bauten')
        sys.path.insert(0, k.ROOT + '/tools'); import route; route.anwenden(Z)
