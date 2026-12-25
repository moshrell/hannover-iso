"""Vorschaubilder für geteilte Links (WhatsApp, Telegram, Facebook): je Gebäude ein Ausschnitt der Karte 1200×630 → public/works/karte/<slug>.jpg (nicht unter /vorschau/: das sperrt robots.txt, und Messenger zeigen dann kein Bild): python3 tools/teilen.py [Ordner karte-3d]
Nimmt die fertigen Kacheln, die Uhren stehen auf 20:10 Uhr. Braucht blender/out/ (Größe der Gebäude)."""
import json, math, os, sys
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [R + '/blender']; Z = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else R + '/../kravets-site/public/vorschau/karte-3d')
import karte as k
t = open(Z + '/daten.js', encoding='utf8').read(); D = json.loads(t[t.index('{'):t.rindex('}') + 1]); DA = [set(s.split()) for s in D['t']]; W, H, T = 1200, 630, D['T']; OG = os.path.dirname(os.path.dirname(Z)) + '/works/karte'; os.makedirs(OG, exist_ok=True)
FONT = ImageFont.truetype(R + '/../kravets-site/public/fonts/Geist-Medium.woff2', 17) if os.path.exists(R + '/../kravets-site/public/fonts/Geist-Medium.woff2') else ImageFont.load_default(17)
def bild(n):
    x0, y0, x1, y1 = k.LB[n]; z = max(.55, min(3.6, 430 / (y1 - y0), 760 / (x1 - x0))); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - 8 / z; X0, Y0, w, h = cx - W / 2 / z, cy - H / 2 / z, W / z, H / z
    ziel = next((i for i, s in enumerate(D['S']) if s >= z * .95), len(D['S']) - 1); B = Image.new('RGB', (W, H), '#0b1420')
    for l in range(max(0, ziel - 3), ziel + 1):                                                                   # grob zuerst, fein darüber (feine Kacheln gibt es nicht überall)
        U = T / D['S'][l]
        for y in range(math.floor(Y0 / U), math.floor((Y0 + h) / U) + 1):
            for x in range(math.floor(X0 / U), math.floor((X0 + w) / U) + 1):
                if f'{x}_{y}' not in DA[l]: continue
                a, b, c, d = [round(q) for q in ((x * U - X0) * z, (y * U - Y0) * z, ((x + 1) * U - X0) * z, ((y + 1) * U - Y0) * z)]; q = Image.open(f'{Z}/t/{l}/{x}_{y}.webp').convert('RGBA').resize((c - a, d - b), Image.LANCZOS); B.paste(q, (a, b), q)     # Ränder der feinen Stufen sind durchsichtig
    S = 4; O = Image.new('RGBA', (W * S, H * S)); g = ImageDraw.Draw(O)
    for c in D['clocks']:
        a, b, q, e, tx, ty = c['m']; p = lambda u, v: ((a * (c['x'] + u) + q * (c['y'] + v) + tx - X0) * z * S, (b * (c['x'] + u) + e * (c['y'] + v) + ty - Y0) * z * S)
        if c['l'] * z < 1.8 or not (0 < p(0, 0)[0] < W * S and 0 < p(0, 0)[1] < H * S): continue
        f = tuple(map(int, c['c'][4:-1].split(',')))
        for t_, l_, w_ in ((8 + 10 / 60) / 6 * math.pi, c['h'], c['w']), (10 / 30 * math.pi, c['l'], c['w'] * .7): g.line([p(0, 0), p(l_ * math.sin(t_), -l_ * math.cos(t_))], fill=f, width=max(2, round(w_ * z * S)))
    O = O.resize((W, H), Image.LANCZOS); B.paste(O, (0, 0), O); g = ImageDraw.Draw(B); s = '© OpenStreetMap-Mitwirkende · LGLN'; g.text((W - 16, H - 14), s, fill='#c9ccd0', font=FONT, anchor='rs', stroke_width=2, stroke_fill='#0b1420'); return B
for n, m in D['lm'].items():
    if n not in k.LB: print('ohne blender/out, altes Bild bleibt:', n); continue
    bild(n).save(f"{OG}/{m['slug']}.jpg", quality=86, subsampling=0, progressive=False)
print('Vorschaubilder', len(D['lm']), round(sum(os.path.getsize(f'{OG}/{f}') for f in os.listdir(OG)) / 1e3), 'KB')
