"""Materialbilder (Poly Haven, CC0) → zwei Streifen für die 3D-Karte: web/tex_d.webp (Farbabweichung vom Mittel, ×2) und web/tex_n.webp (Normale xy, Rauheit). Reihenfolge = SCHICHT in koerper.py."""
import cv2, numpy as np, os
H = os.path.dirname(os.path.abspath(__file__)); T = 512
L = ['', 'sandstone_blocks_08', 'sandstone_blocks_05', 'brick_wall_006', 'yellow_brick', 'brick_wall_10', 'plastered_wall_04', 'concrete_wall_008', 'clay_roof_tiles_03', 'grey_roof_tiles_02', 'roof_slates_02', 'pavement_03', 'cobblestone_floor_08', 'asphalt_02', 'leafy_grass', 'cu', 'medieval_wood', 'rust_coarse_01']
KRAFT = {'plastered_wall_04': 1.6, 'concrete_wall_008': 2.2, 'sandstone_blocks_08': 1.7, 'medieval_wood': .8, 'rust_coarse_01': .7}
def lese(n, a): return cv2.resize(cv2.imread(f'{H}/tex/{n}_{a}.jpg'), (T, T), interpolation=cv2.INTER_AREA)
D, N = [], []
rg = np.random.default_rng(3)
def rausch(sx, sy):        # kachelbares Rauschen
    f = np.fft.fft2(rg.standard_normal((T, T))); y = np.fft.fftfreq(T)[:, None] * T; x = np.fft.fftfreq(T)[None] * T; g = np.real(np.fft.ifft2(f * np.exp(-(x / sx) ** 2 - (y / sy) ** 2))); return (g - g.mean()) / g.std()
for n in L:
    if n == '': d = np.full((T, T, 3), .5, np.float32); nn = np.full((T, T, 3), 128, np.uint8); nn[..., 0] = 200
    elif n == 'cu':        # Kupferblech: Stehfalze alle 0,6 m (Kachel 2,4 m), Laufspuren
        x = np.arange(T) / T * 4 % 1; hgt = np.exp(-((x - .5) / .035) ** 2) * 1.; hgt = np.tile(hgt, (T, 1)); s = rausch(60, 5) * .5 + rausch(14, 10) * .5
        q = (np.arange(T) // (T // 2))[:, None]; hgt = hgt + .25 * np.exp(-(((np.arange(T) / T * 2 % 1) - .5) / .02) ** 2)[:, None]
        d = np.stack([.5 * np.exp(s * a) for a in (.10, .13, .20)], -1).astype(np.float32) * (1 - .22 * np.tile(np.exp(-((x - .57) / .05) ** 2), (T, 1)))[..., None]
        gx = np.roll(hgt, -1, 1) - np.roll(hgt, 1, 1); gy = np.roll(hgt, -1, 0) - np.roll(hgt, 1, 0); m = np.stack([-gx * 5, gy * 5, np.ones_like(gx)], -1); m /= np.linalg.norm(m, axis=-1, keepdims=True); nn = np.zeros((T, T, 3), np.uint8); nn[..., 2] = m[..., 0] * 127 + 128; nn[..., 1] = m[..., 1] * 127 + 128; nn[..., 0] = np.clip(150 + s * 20, 0, 255)
    else:
        s = (lese(n, 'd') / 255.) ** 2.2; s = s.mean(-1, keepdims=True) * .7 + s * .3 if n == 'rust_coarse_01' else s; d = (s / s.mean((0, 1)) * .5).astype(np.float32); k = KRAFT.get(n, 1); d = .5 * np.power(np.maximum(d * 2, .02), k); nn = lese(n, 'n'); r = lese(n, 'r')[..., 0]; nn = np.dstack([r, nn[..., 1], nn[..., 2]])
    D.append(np.uint8(np.clip(d, 0, 1) ** (1 / 2.2) * 255 + .5)); N.append(nn)
os.makedirs(f'{H}/web', exist_ok=True)
cv2.imwrite(f'{H}/web/tex_d.webp', np.vstack(D), [cv2.IMWRITE_WEBP_QUALITY, 80]); cv2.imwrite(f'{H}/web/tex_n.webp', np.vstack(N), [cv2.IMWRITE_WEBP_QUALITY, 86])
print([os.path.getsize(f'{H}/web/{a}') // 1024 for a in ('tex_d.webp', 'tex_n.webp')], 'KB')
