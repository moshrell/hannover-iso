"""Einzelne Gebäude in die fertige Website-Karte einsetzen, alles andere (auch Gehrden) bleibt Byte für Byte gleich:
python3 tools/einsetzen.py <Ordner karte-3d> modelle|kacheln <Name> [<Name> …]
modelle: web/pakete/k_<Name>.json → m/, Standbilder blender/bilder/ → g/, Betrachter dreid.js. kacheln: vorher karte.py und pyramide.py laufen lassen; übernommen werden nur Kacheln, die ein genanntes Gebäude berührt."""
import base64, json, os, shutil, struct, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [R + '/blender', R + '/tools']; W = R + '/blender/web'
def paket(f, ziel):      # 4 Byte Länge + Kopf + gzip-Netz + Lichtkarten Abend und Nacht (webp), Längen in kopf.teile
    j = json.load(open(f)); z = base64.b64decode(j['b']); L = [base64.b64decode(x) for x in j.get('l', [])]
    k = json.dumps({**j['kopf'], **({'teile': [len(z), *map(len, L)]} if L else {})}, separators=(',', ':')).encode(); open(ziel, 'wb').write(struct.pack('<I', len(k)) + k + z + b''.join(L))
if __name__ == '__main__':
    Z, was, N = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3:]
    if was == 'modelle':
        import cv2
        for n in N:
            paket(f'{W}/pakete/k_{n}.json', f'{Z}/m/{n}.bin')
            for a, q in (('abend', 84), ('nacht', 82)): cv2.imwrite(f'{Z}/g/{n}-{a}.webp', cv2.imread(f'{R}/blender/bilder/{n}-{a}.png'), [cv2.IMWRITE_WEBP_QUALITY, q])
        shutil.copy(R + '/blender/dreid.js', Z)
    else:
        import karte as k, shapely.geometry as sg
        for l in range(6):
            U = k.T / k.S[l]; neu = []; rand = 40 if l < 5 else 14
            for f in sorted(os.listdir(f'{W}/tiles/{l}')):
                x, y = map(int, f[:-5].split('_')); q = sg.box(x * U, y * U, (x + 1) * U, (y + 1) * U); a, b = f'{W}/tiles/{l}/{f}', f'{Z}/t/{l}/{f}'
                if any(q.intersects(sg.box(*k.LB[n]).buffer(rand)) for n in N) and open(a, 'rb').read() != open(b, 'rb').read(): shutil.copy(a, b); neu.append(f[:-5])
            print('Stufe', l, len(neu), *neu)
    import route; route.anwenden(Z)
