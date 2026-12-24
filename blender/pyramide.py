"""Aus blender/roh die Webfassung bauen: blender/web/{tiles,karten,klein}/ + data.js. Erneut aufrufbar, auch bei halbfertigem Rendern."""
import sys, os, json, glob, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import karte as k, numpy as np, cv2
WEB = os.path.join(k.ROOT, 'blender/web'); R = k.ROH; S = k.S; have = {}
# Tonwert: insgesamt etwas heller fürs Telefon, in der Übersicht zusätzlich (dort mitteln sich die Fenster weg)
_K = np.array([min(255, 255 * (1.02 * i / 255) ** .87) for i in range(256)], np.uint8)
WARM = {0: 2.6, 1: 1.5, 2: .7, 3: .25}; TIEF = {0: .78}      # Fernsicht: warmes Licht verstärken, Grund etwas dunkler
def ton(im, l):
    q = cv2.LUT(im[..., :3], _K)
    if l in TIEF: q = cv2.convertScaleAbs(q, alpha=TIEF[l])
    if l in WARM:
        w = cv2.max(cv2.subtract(cv2.add(im[..., 2], 14), im[..., 0]), 0); w = cv2.addWeighted(w, .75, cv2.GaussianBlur(w, (0, 0), 2.2), .7, 0)
        w = cv2.multiply(w, cv2.subtract(np.full_like(w, 235), im[..., 1]), scale=1 / 200); q = cv2.add(q, cv2.merge([cv2.convertScaleAbs(w, alpha=WARM[l] * a) for a in (.30, .66, 1.)]))
    return np.dstack([q, im[..., 3:]]) if im.shape[2] == 4 else q
GRUND = np.array((32, 20, 11), np.float32); _mk = None
def saum(im, l, x, y):         # Stadtrand läuft weich in den Seitengrund aus (Maske = Häuserdichte, 1 Pixel = 20 Einheiten)
    global _mk
    if _mk is None:
        import bau; P = np.array([np.array(b[0]).reshape(-1, 2).mean(0) for b in bau.mitte()['b']]); u, v = (P[:, 0] - P[:, 1]) * k.C30 - k.BX, (P[:, 0] + P[:, 1]) / 2 - k.BY; q = k.T / S[1] / 20; nx, ny = [int((max(t[i] for t in have[1]) + 2) * q) for i in (0, 1)]
        m = np.histogram2d(v / 20, u / 20, bins=(ny, nx), range=((0, ny), (0, nx)))[0].astype(np.float32); m = cv2.GaussianBlur(np.minimum(m, 1), (0, 0), 17); m = np.clip(m / .045, 0, 1)
        for z in k.zonen(): cv2.fillPoly(m, [np.int32(np.array(z.buffer(700).exterior.coords) / 20)], 1.)
        r = 26; m = cv2.GaussianBlur(m, (0, 0), 12); e = np.ones_like(m); hat = np.zeros_like(m)
        for a, b in have[1]: hat[int(b * q):int((b + 1) * q) + 1, int(a * q):int((a + 1) * q) + 1] = 1
        d = cv2.distanceTransform(np.pad(hat, 1).astype(np.uint8), cv2.DIST_L2, 5)[1:-1, 1:-1]; m *= np.clip((d - 2) / r, 0, 1); _mk = m * m * (3 - 2 * m)
    f = 1 / (S[l] * 2 * 20); M = np.float32([[f, 0, x * 1024 * f - .5], [0, f, y * 1024 * f - .5]]); a = cv2.warpAffine(_mk, M, (1024, 1024), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)[..., None]
    n = np.random.default_rng(1).random((1024, 1024, 1), np.float32); return np.clip(im[..., :3] * a + GRUND * (1 - a) + n, 0, 255).astype(np.uint8)
_fm = None
def weich(l, x, y):            # Deckkraft der feinen Stufen: am Rand des Kerns und der Zusatzzonen weich auf die ferne Stadt (1 Pixel = 8 Einheiten); None = voll
    global _fm; h = 8; q = k.T / S[4] / h
    if _fm is None:
        F = liste(4); m = np.zeros([int((max(t[i] for t in F) + 3) * q) for i in (1, 0)], np.uint8)
        for a, b in F: m[int(round(b * q)):int(round((b + 1) * q)), int(round(a * q)):int(round((a + 1) * q))] = 1
        d = np.clip((cv2.distanceTransform(m, cv2.DIST_L2, 5) - 1.5) / 24, 0, 1); _fm = d * d * (3 - 2 * d)
    f = 1 / (S[l] * 2 * h); a = cv2.warpAffine(_fm.astype(np.float32), np.float32([[f, 0, x * 1024 * f - .5], [0, f, y * 1024 * f - .5]]), (1024, 1024), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP); return None if a.min() > .996 else a
def mitrand(im, l, x, y):
    a = weich(l, x, y); return im[..., :3] if a is None else np.dstack([im[..., :3], np.uint8(a * 255 + .5)])
def liste(l): return {tuple(map(int, os.path.basename(f)[:-5].split('_'))) for f in glob.glob(f'{R}/{l}/*_*.webp') if 'tmp' not in f}
def put(im, f, q): os.makedirs(os.path.dirname(f), exist_ok=True); cv2.imwrite(f, im, [cv2.IMWRITE_WEBP_QUALITY, q])
def lies(l, x, y): return cv2.cvtColor(cv2.imread(f'{R}/{l}/{x}_{y}.webp'), cv2.COLOR_BGR2BGRA)
for l in (1, 4, 5):
    have[l] = liste(l)
    for x, y in have[l]:
        f = f'{WEB}/tiles/{l}/{x}_{y}.webp'; s = f'{R}/{l}/{x}_{y}.webp'
        if l != 1 and (not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(s)): t_ = ton(cv2.imread(s), l); put(mitrand(t_, 4, x, y) if l == 4 else t_, f, 82)
def halb(src, dst, hol):       # vier Kacheln → eine; fehlende Viertel bleiben durchsichtig
    out = {}
    for x, y in {(a // 2, b // 2) for a, b in src}:
        q = np.zeros((2048, 2048, 4), np.uint8)
        for i in (0, 1):
            for j in (0, 1):
                if (2 * x + i, 2 * y + j) in src: q[j * 1024:(j + 1) * 1024, i * 1024:(i + 1) * 1024] = hol(2 * x + i, 2 * y + j)
        im = cv2.resize(q, (1024, 1024), interpolation=cv2.INTER_AREA); out[(x, y)] = im; im = ton(im, dst); im = saum(im, 0, x, y) if dst == 0 else im; im = mitrand(im, dst, x, y) if dst in (2, 3) else im; put(im if im.shape[2] == 4 and im[..., 3].min() < 255 else im[..., :3], f'{WEB}/tiles/{dst}/{x}_{y}.webp', 84)
    return out
a = halb(have[4], 3, lambda x, y: lies(4, x, y)); have[3] = set(a); b = halb(have[3], 2, lambda x, y: a[(x, y)]); have[2] = set(b); 
eins = {}                      # Stufe 1: ferne Stadt, darüber der fein gerenderte Kern (verkleinert), damit beim Zoomen nichts umspringt
fein = halb(have[2], 1, lambda x, y: b[(x, y)]) if have[2] else {}
for p in have[1]:
    im = lies(1, *p)
    if p in fein: o = fein[p]; a = weich(1, *p); im = o if a is None else np.dstack([np.uint8(im[..., :3] * (1 - a[..., None]) + o[..., :3] * a[..., None] + .5), im[..., 3:]])
    eins[p] = im; put(saum(ton(im, 1), 1, *p), f'{WEB}/tiles/1/{p[0]}_{p[1]}.webp', 84)
c = halb(have[1], 0, lambda x, y: eins[(x, y)]) if have[1] else {}; have[0] = set(c)
def schnitt(b, px):            # Ausschnitt [x0,y0,x1,y1] im Weltbild aus der feinsten vorhandenen Stufe
    w = b[2] - b[0]; im = None
    for l in (4, 5):
        s = S[l] * 2; W = int(round(w * s)); Hh = int(round((b[3] - b[1]) * s)); q = np.zeros((Hh, W, 4), np.uint8) if im is None else cv2.resize(im, (W, Hh), interpolation=cv2.INTER_CUBIC)
        for x in range(int(b[0] * s // 1024), int(b[2] * s // 1024) + 1):
            for y in range(int(b[1] * s // 1024), int(b[3] * s // 1024) + 1):
                if (x, y) not in have[l]: continue
                t = lies(l, x, y); X, Y = int(round(x * 1024 - b[0] * s)), int(round(y * 1024 - b[1] * s)); x0, y0, x1, y1 = max(0, X), max(0, Y), min(W, X + 1024), min(Hh, Y + 1024)
                if x1 > x0 and y1 > y0: q[y0:y1, x0:x1] = t[y0 - Y:y1 - Y, x0 - X:x1 - X]
        im = q
        if W >= px * 1.2: break
    return cv2.resize(im, (px, px), interpolation=cv2.INTER_AREA if im.shape[1] > px else cv2.INTER_CUBIC)
karten = []; schn = {}
for n, b in k.LB.items():
    w = max(b[2] - b[0], b[3] - b[1]) * 1.16 + 8; cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2; im = schnitt((cx - w / 2, cy - w / 2, cx + w / 2, cy + w / 2), 1080)
    if os.path.exists(f'{R}/karten/{n}-abend.webp'): im = cv2.cvtColor(cv2.imread(f'{R}/karten/{n}-abend.webp'), cv2.COLOR_BGR2BGRA)
    b3 = f'{k.ROOT}/blender/bilder/{n}'       # Bilder aus dem 3D-Betrachter (Ersatz ohne WebGL2 und Vorschau in der Liste)
    if os.path.exists(b3 + '-abend.webp'):
        i3 = cv2.imread(b3 + '-abend.webp'); put(i3, f'{WEB}/karten/{n}-abend.webp', 84); put(cv2.resize(i3, (260, 260), interpolation=cv2.INTER_AREA), f'{WEB}/klein/{n}.webp', 80); put(cv2.imread(b3 + '-nacht.webp'), f'{WEB}/karten/{n}-nacht.webp', 82); karten.append([n, 1]); schn[n] = [round(cx - w / 2, 2), round(cy - w / 2, 2), round(w, 2)]; continue
    if im[..., 3].min() < 255: print('noch nicht vollständig', n); continue
    im = ton(im, 5); put(im[..., :3], f'{WEB}/karten/{n}-abend.webp', 84); put(cv2.resize(im[..., :3], (260, 260), interpolation=cv2.INTER_AREA), f'{WEB}/klein/{n}.webp', 80); nn = f'{R}/karten/{n}-nacht.webp'
    if os.path.exists(nn): put(ton(cv2.imread(nn), 5), f'{WEB}/karten/{n}-nacht.webp', 82)
    karten.append([n, int(os.path.exists(nn))])
    schn[n] = [round(cx - w / 2, 2), round(cy - w / 2, 2), round(w, 2)]
M = json.load(open(os.path.join(k.ROOT, 'tiles/meta.json'))); da = {l['name'] for l in M['labels']}
for n in k.LB:       # Bauten ohne gezeichnetes Modul: Schild über der Gebäudemitte
    if n not in da: d = json.load(open(f'{k.ROOT}/blender/out/{n}.json')); m = json.load(open(f'{k.ROOT}/landmarks/meta/{n}.json')); sx, sy = m.get('schild', (0, 0)); c_, s_ = np.cos(d['phi']), np.sin(d['phi']); d['cx'] += sx * c_ - sy * s_; d['cy'] += sx * s_ + sy * c_; M['labels'].append({'name': n, 'label': m['title'], 'x': round((d['cx'] - d['cy']) * k.C30 - k.BX, 2), 'y': round((d['cx'] + d['cy']) / 2 - m['h'] - k.BY, 2)})
core = [round(v, 1) for v in k.quad(k.BB['core']).bounds]
LM = {n: {q: m.get(q) for q in ('title', 'fact', 'kat', 'year', 'arch', 'addr', 'rank')} for n, m in ((n, json.load(open(os.path.join(k.ROOT, 'landmarks/meta', n + '.json')))) for n in k.LB)}
UB = json.load(open(os.path.join(k.ROOT, 'blender/box.json')))['uhren']; UHR = [{**u, 'm': [*u['m'][:4], round(u['m'][4] - k.BX, 2), round(u['m'][5] - k.BY, 2)]} for u in UB]
D = {'S': S, 'T': k.T, 'box': M['box'] if have[1] else core, 'zonen': [[round(v, 1) for v in z.bounds] for z in k.zonen()], 'tiles': [sorted(f'{x}_{y}' for x, y in have[l]) for l in range(6)], 'labels': M['labels'], 'clocks': UHR, 'uhrz': M['clocks'], 'lm': LM, 'karten': dict(karten), 'schn': schn, 'ru': json.load(open(os.path.join(k.ROOT, 'blender/ru.json')))}
open(f'{WEB}/data.js', 'w').write('window.D=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n')
print({l: len(v) for l, v in have.items()}, 'Karten', len(karten), 'MB %.1f' % (sum(os.path.getsize(f) for f in glob.glob(WEB + '/**/*.*', recursive=True)) / 1e6))
# ---- Pakete: viele Kacheln je Datei (base64), damit das Artefakt aus wenigen Dateien besteht ----
import base64
P = f'{WEB}/pakete'; os.makedirs(P, exist_ok=True); [os.remove(f) for f in glob.glob(P + '/*.json') if not os.path.basename(f).startswith('k_')]; idx = {}
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
def paket(name, L): json.dump(L, open(f'{P}/{name}.json', 'w'), separators=(',', ':'))
def packe(layer, l, pfad, menge, block):
    G = {}
    for x, y in menge: G.setdefault((x // block, y // block), []).append((x, y))
    for (a, b), L in G.items():
        n = f'{layer}{l}_{a}_{b}'; paket(n, {f'{x}_{y}': b64(pfad(x, y)) for x, y in L}); idx.setdefault(f'{layer}{l}', {}).update({f'{x}_{y}': n for x, y in L})
for l, bl in ((0, 8), (1, 4), (2, 4), (3, 3), (4, 3), (5, 4)): packe('b', l, lambda x, y: f'{WEB}/tiles/{l}/{x}_{y}.webp', have[l], bl)
paket('klein', {n: b64(f'{WEB}/klein/{n}.webp') for n, _ in karten})
for n, nacht in karten: paket('karte_' + n, {'a': b64(f'{WEB}/karten/{n}-abend.webp'), **({'n': b64(f'{WEB}/karten/{n}-nacht.webp')} if nacht else {})})
# bisherige Zeichnung zum Vergleich: gleiche Raster, Stufen 1 und 3 (nur Kern)
def alt(sl, s0, l):        # Quelle: tiles/<sl> mit Maßstab s0 (256er Raster, 512 px)
    f = s0 / S[l]; U = 512 * f / 256; m = {}
    ziel = have[l]; os.makedirs(f'{WEB}/alt/{l}', exist_ok=True)
    for x, y in ziel:
        fn = f'{WEB}/alt/{l}/{x}_{y}.webp'; m[(x, y)] = fn
        if os.path.exists(fn): continue
        n = int(U); q = np.zeros((n * 512, n * 512, 3), np.uint8); q[:] = (12, 14, 10)
        for i in range(n):
            for j in range(n):
                p = os.path.join(k.ROOT, f'tiles/{sl}/{x * n + i}_{y * n + j}.webp')
                if os.path.exists(p): q[j * 512:(j + 1) * 512, i * 512:(i + 1) * 512] = cv2.imread(p)
        put(cv2.resize(q, (1024, 1024), interpolation=cv2.INTER_AREA) if n != 2 else q, fn, 74)
    return m
for l, sl, s0, bl in ((1, 1, .375, 5), (3, 2, .75, 5), (4, 3, 1.5, 4)):
    if have[l]: m = alt(sl, s0, l); packe('z', l, lambda x, y: m[(x, y)], have[l], bl)
D['pk'] = idx; del D['tiles']; open(f'{WEB}/data.js', 'w').write('window.D=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n')
F = glob.glob(P + '/*.json'); print('Pakete', len(F), 'MB %.1f' % (sum(map(os.path.getsize, F)) / 1e6), 'größtes MB %.1f' % (max(map(os.path.getsize, F)) / 1e6))
