"""Mosaik über dem Hauptportal der Markuskirche als Steinchen: Foto entzerren, auf wenige Farben reduzieren, gleichfarbige Nachbarn einer Reihe zusammenfassen → blender/modelle/mosaik.npz.
Vorlage: Misburg3014, „Hannover - Markuskirche - Mosaik.JPG“, Wikimedia Commons, CC BY-SA 3.0 (Bearbeitung unter gleicher Lizenz). Aufruf: python3 blender/mosaik.py <foto.jpg>"""
import sys, os, numpy as np, cv2
im = cv2.imread(sys.argv[1]); f = im.shape[1] / 640; q = lambda x, y: (x * f, y * f); W, H = 116, 150; n = 8; zs_ = 64.6 / H
M = cv2.getPerspectiveTransform(np.float32([q(134, 541), q(495, 543), q(481, 352), q(149, 350)]), np.float32([(0, H * n), (W * n, H * n), (W * n, H * n * (1 - zs_)), (0, H * n * (1 - zs_))])); g = cv2.warpPerspective(im, M, (W * n, H * n)); cv2.imwrite('/tmp/g/mos_e.jpg', g)
g = cv2.bilateralFilter(g, 9, 40, 5); h_, w_ = g.shape[:2]; y0 = int(h_ - .33 * w_); fl = g[:, ::-1]      # Schatten unten links und Portalgiebel: rechte Seite gespiegelt
m = np.zeros((h_, w_), np.float32); cv2.fillPoly(m, [np.int32([(0, y0), (.16 * w_, y0), (.38 * w_, h_), (0, h_)])], 1.); m = cv2.GaussianBlur(m, (0, 0), 9)[..., None]; g = np.uint8(g * (1 - m) + fl * m)
k_ = (np.arange(w_) % int(.20 * w_)) + int(.735 * w_); m = np.zeros((h_, w_), np.uint8); cv2.fillPoly(m, [np.int32([(.29 * w_, h_), (.505 * w_, h_ - .22 * w_), (.72 * w_, h_)])], 1); m = cv2.dilate(m, np.ones((9, 9))); q_ = g[:, k_]; g = np.where(m[..., None] > 0, q_, g); g[int(h_ - .055 * w_):] = np.where(m[int(h_ - .055 * w_):, :, None] > 0, g[int(h_ - .055 * w_):, k_], g[int(h_ - .055 * w_):]); cv2.imwrite('/tmp/g/mos_f.jpg', g)
UM = np.array([(0, .5), (.59, .5), (.70, .486), (.81, .464), (.916, .429), (1.0, .386), (1.10, .313), (1.185, .217), (1.262, 0), (2, 0)])      # halbe Breite über der Höhe (Spitzbogen des Rahmens)
def bogen(w, h, e=0.):       # Bogenfeld, um e nach innen versetzt (1 = Feldbreite)
    X, Y = np.meshgrid((np.arange(w) + .5) / w - .5, (h - np.arange(h) - .5) / w); return (np.abs(X) < np.interp(Y + e * .8, UM[:, 0], UM[:, 1]) - e) & (Y > e)
rd = (~bogen(w_, h_, .052)) & (np.arange(w_)[None] < w_ / 2); g[rd] = g[:, ::-1][rd]      # linke Bordüre liegt im Schatten
g[int(h_ - .56 * w_):int(h_ - .42 * w_), :int(.05 * w_)] = g[int(h_ - .40 * w_):int(h_ - .40 * w_) + int(h_ - .42 * w_) - int(h_ - .56 * w_), :int(.05 * w_)]; g[int(h_ - .56 * w_):int(h_ - .42 * w_), -int(.05 * w_):] = g[int(h_ - .40 * w_):int(h_ - .40 * w_) + int(h_ - .42 * w_) - int(h_ - .56 * w_), -int(.05 * w_):]
s = cv2.resize(g, (W, H), interpolation=cv2.INTER_AREA); s = cv2.addWeighted(s, 1.45, cv2.GaussianBlur(s, (0, 0), 1.6), -.45, 0); innen = bogen(W, H); hoch = 1.262
lab = cv2.cvtColor(s, cv2.COLOR_BGR2LAB).astype(np.float32); lab[..., 1:] = (lab[..., 1:] - 128) * 1.9 + 128; K = 19;  _, L, C = cv2.kmeans(lab[innen], K, None, (3, 60, .1), 6, cv2.KMEANS_PP_CENTERS); C[:, 1:] = (C[:, 1:] - 128) / 1.9 * 1.25 + 128; F = cv2.cvtColor(np.clip(C, 0, 255).astype(np.uint8)[None], cv2.COLOR_LAB2BGR)[0][:, ::-1]; idx = np.full((H, W), -1); idx[innen] = L[:, 0]
R = []
for j in range(H):
    i = 0
    while i < W:
        k = i
        while k + 1 < W and idx[j, k + 1] == idx[j, i]: k += 1
        if idx[j, i] >= 0: R.append((i / W - .5, (k + 1) / W - .5, (H - 1 - j) / W, (H - j) / W, idx[j, i]))
        i = k + 1
np.savez_compressed(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'modelle/mosaik.npz'), u=UM[:-1], r=np.array(R, np.float32), f=F, h=hoch); print(len(R), 'Felder', [('%02x%02x%02x' % tuple(c)) for c in F])
v = np.full((H, W, 3), 40, np.uint8); v[innen] = F[L[:, 0]][:, ::-1]; cv2.imwrite('/tmp/g/mos_q.png', cv2.resize(v, None, fx=8, fy=8, interpolation=cv2.INTER_NEAREST))
