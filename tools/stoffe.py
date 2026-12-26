"""Materialtabelle fertiger Pakete auf den Stand von SCHICHT bringen, ohne neu zu backen (nur Stoffe, die bisher gar kein Bild hatten: Kachel muss 4 m teilen).
python3 tools/stoffe.py <Ordner karte-3d>  → web/pakete/k_*.json und m/*.bin"""
import glob, json, os, struct, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NEU = {'holz': (16, 2.), 'brz': (17, 2.), 'brr': (17, 2.), 'iron': (17, 1.)}      # wie in blender/koerper.py
def setze(k): a = [m for m in k['mats'] if m[0] in NEU and m[5] == 0]; [m.__setitem__(slice(5, 7), NEU[m[0]]) for m in a]; return [m[0] for m in a]
for f in sorted(glob.glob(R + '/blender/web/pakete/k_*.json')):
    j = json.load(open(f)); a = setze(j['kopf']) if 'mats' in j.get('kopf', {}) else []
    if a: json.dump(j, open(f, 'w'), separators=(',', ':'))
for f in sorted(glob.glob(sys.argv[1] + '/m/*.bin')):
    b = open(f, 'rb').read(); n = struct.unpack('<I', b[:4])[0]; k = json.loads(b[4:4 + n]); a = setze(k)
    if a: t = json.dumps(k, separators=(',', ':')).encode(); open(f, 'wb').write(struct.pack('<I', len(t)) + t + b[4 + n:]); print(os.path.basename(f)[:-4], *a)
