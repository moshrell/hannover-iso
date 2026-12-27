"""Gebäude der Website-Karte in die Reihenfolge aus landmarks/route.json bringen und den Ort dazuschreiben: python3 tools/route.py [Ordner karte-3d]
Ändert daten.js und lm.json (Reihenfolge der Schlüssel in lm = Reihenfolge auf der Seite). Wird von site.py und blender/einsatz.py am Ende aufgerufen."""
import glob, hashlib, json, math, os, re, shutil, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def ordnen(lm, pos):
    W = {o: list(L) for o, L in json.load(open(R + '/landmarks/route.json', encoding='utf8')).items() if o != '_'}; da = {n for L in W.values() for n in L}
    for n in lm:
        if n in da: continue
        o, i = min(((o, i) for o, L in W.items() for i, q in enumerate(L) if q in pos), key=lambda t: math.dist(pos[W[t[0]][t[1]]], pos[n])); W[o].insert(i + 1, n); print('nicht in route.json, einsortiert hinter', W[o][i], ':', n)
    return {n: {**lm[n], 'ort': o} for o, L in W.items() for n in L if n in lm}
def adressen(lm):
    """Adresse je Gebäude (/hannover-karte/<slug>/). Einmal vergeben, bleibt sie in landmarks/slugs.json, damit geteilte Links weiter gehen, auch wenn sich der Titel ändert."""
    p = R + '/landmarks/slugs.json'; A = json.load(open(p, encoding='utf8')) if os.path.exists(p) else {}
    for n, m in lm.items():
        if n not in A:
            s = re.sub(r'\(.*?\)', '', m['title']).lower().translate(str.maketrans({'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'ß': 'ss'})); s = re.sub(r'[^a-z0-9]+', '-', s).strip('-'); assert s and s not in A.values(), (n, s); A[n] = s
    json.dump(A, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=1); return {n: {**m, 'slug': A[n]} for n, m in lm.items()}
def anwenden(Z):
    [shutil.copy(f'{R}/blender/site/{f}', Z) for f in ('karte3d.js', 'karte3d.css')]
    t = open(Z + '/daten.js', encoding='utf8').read(); D = json.loads(t[t.index('{'):t.rindex('}') + 1]); D['lm'] = adressen(ordnen(D['lm'], D['labels'])); H = hashlib.md5()
    for f in sorted(glob.glob(Z + '/**/*', recursive=True)):
        if os.path.isfile(f) and os.path.basename(f) not in ('daten.js', 'lm.json'): H.update(open(f, 'rb').read())
    H.update(json.dumps([D['lm'], D['labels'], D['clocks']]).encode()); D['v'] = H.hexdigest()[:8]
    open(Z + '/daten.js', 'w', encoding='utf8').write('window.K3D=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n'); json.dump({'v': D['v'], 'lm': D['lm']}, open(Z + '/lm.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':')); print('Reihenfolge', D['v'], {o: sum(m['ort'] == o for m in D['lm'].values()) for o in ('Hannover', 'Gehrden', 'Marienburg')})
if __name__ == '__main__': anwenden(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else R + '/../kravets-site/public/vorschau/karte-3d'))
