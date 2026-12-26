"""Einzelne Gebäude in die fertige Website-Karte einsetzen, alles andere (auch Gehrden) bleibt Byte für Byte gleich:
python3 tools/einsetzen.py <Ordner karte-3d> modelle|kacheln <Name> [<Name> …]
modelle: web/pakete/k_<Name>.json → m/, Standbilder blender/bilder/ → g/, Betrachter dreid.js. kacheln: vorher karte.py und pyramide.py laufen lassen; übernommen werden nur Kacheln, die ein genanntes Gebäude berührt."""
import base64, json, math, os, shutil, struct, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [R + '/blender', R + '/tools']; W = R + '/blender/web'
def paket(f, ziel):      # 4 Byte Länge + Kopf + gzip-Netz + Lichtkarten Abend und Nacht (webp), Längen in kopf.teile
    j = json.load(open(f)); z = base64.b64decode(j['b']); L = [base64.b64decode(x) for x in j.get('l', [])]
    k = json.dumps({**j['kopf'], **({'teile': [len(z), *map(len, L)]} if L else {})}, separators=(',', ':')).encode(); open(ziel, 'wb').write(struct.pack('<I', len(k)) + k + z + b''.join(L))
if __name__ == '__main__':
    Z, was, N = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3:]
    if was == 'modelle':
        import cv2
        schwer = [n for n in N if (h := json.load(open(f'{W}/pakete/k_{n}.json'))['kopf'])['i'] > 1.2e6 and 'lod' not in h]      # über 400 000 Dreiecke ruckelt es auf dem Handy: gröbere Fassung für die Ferne dazulegen
        if schwer: import subprocess; subprocess.run(['node', R + '/tools/leicht.mjs', *schwer], check=True)
        for n in N:
            paket(f'{W}/pakete/k_{n}.json', f'{Z}/m/{n}.bin')
            for a, q in (('abend', 84), ('nacht', 82)): cv2.imwrite(f'{Z}/g/{n}-{a}.webp', cv2.imread(f'{R}/blender/bilder/{n}-{a}.png'), [cv2.IMWRITE_WEBP_QUALITY, q])
        shutil.copy(R + '/blender/dreid.js', Z); [shutil.copy(f'{W}/{f}', Z) for f in ('tex_d.webp', 'tex_n.webp')]
    else:
        import karte as k, shapely.geometry as sg
        for l in range(6):
            U = k.T / k.S[l]; neu = []; rand = 40 if l < 5 else 14
            for f in sorted(os.listdir(f'{W}/tiles/{l}')):
                x, y = map(int, f[:-5].split('_')); q = sg.box(x * U, y * U, (x + 1) * U, (y + 1) * U); a, b = f'{W}/tiles/{l}/{f}', f'{Z}/t/{l}/{f}'
                if any(q.intersects(sg.box(*k.LB[n]).buffer(rand)) for n in N) and (not os.path.exists(b) or open(a, 'rb').read() != open(b, 'rb').read()): shutil.copy(a, b); neu.append(f[:-5])
            print('Stufe', l, len(neu), *neu)
    t = open(Z + '/daten.js', encoding='utf8').read(); D = json.loads(t[t.index('{'):t.rindex('}') + 1]); mt = open(R + '/landmarks/meta.js', encoding='utf8').read(); LM = json.loads(mt[mt.index('window.LMETA=') + 13:].rstrip().rstrip(';'))
    import karte as k
    for n in N:       # Texte, Schild, Zeiger der genannten Gebäude (auch ganz neuer) und Kachelliste
        if n not in LM and n in D['lm']: continue      # Gehrden: Texte stehen schon auf der Website, nicht in landmarks/meta.js
        d = json.load(open(f'{R}/blender/out/{n}.json')); m = json.load(open(f'{R}/landmarks/meta/{n}.json')); D['lm'][n] = {q: LM[n][q] for q in ('title', 'fact', 'kat', 'year', 'arch', 'addr', 'seo', 'studio', 'rank') if q in LM[n]}
        if n not in D['labels']: sx, sy = m.get('schild', (0, 0)); c, s = math.cos(d['phi']), math.sin(d['phi']); x, y = d['cx'] + sx * c - sy * s, d['cy'] + sx * s + sy * c; D['labels'][n] = [round((x - y) * k.C30 - k.BX, 2), round((x + y) / 2 - m['h'] - k.BY, 2)]
    U = json.load(open(R + '/blender/box.json'))['uhren']; vor = {c['n'] for c in D['clocks']}; D['clocks'] += [{**u, 'm': [*u['m'][:4], round(u['m'][4] - k.BX, 2), round(u['m'][5] - k.BY, 2)]} for u in U if u['n'] in N and u['n'] not in vor]
    D['t'] = [' '.join(sorted(f[:-5] for f in os.listdir(f'{Z}/t/{l}'))) for l in range(6)]; open(Z + '/daten.js', 'w', encoding='utf8').write('window.K3D=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n')
    import route; route.anwenden(Z)
