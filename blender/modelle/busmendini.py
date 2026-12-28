# Busstop Steintor (1994, Alessandro Mendini): zwei gleiche Wartehallen zu beiden Seiten der Fahrbahn, Schachbrett aus Tafeln, Kegel auf den Türmen
# Maß: Länge rund 20 m (hannover.de), Tafel 0,6 m aus dem Größenvergleich mit Personen; Fotos Busstop_Steintor.jpg und BUSSTOPS_Steintor_Alessandro_Mendini_Kurt-Schumacher-Strasse (Wikimedia Commons, nur angesehen)
from modell import *
BLICK = -.62
G, K, S, T = 'hex:f0c400', 'hex:1b1b1d', 'hex:cfc07c', .6
def block(B, x, y, z, nx, ny, nz, weg=()):       # Quader aus Tafeln mit schmaler Fuge; Farbe hängt nur an der Lage im Raum
    f = .008; w = lambda i, j, k: (x + i * T, y + j * T, z + k * T); a0, b0, c0 = (round(q / T) for q in (x, y, z)); far = lambda i, j, k: G if (a0 + b0 + c0 + i + j + k) % 2 else K
    B.kasten(x + .07, y + .07, z + .07, nx * T - .14, ny * T - .14, nz * T - .14, 'dark', 'dark', 'dark')
    for i in range(nx):
        for k in range(nz):
            for j, s in ((0, -1), (ny, 1)):
                if ('y-' if s < 0 else 'y+') in weg: continue
                P = [(x + i * T + f, y + j * T, z + k * T + f), (x + (i + 1) * T - f, y + j * T, z + k * T + f), (x + (i + 1) * T - f, y + j * T, z + (k + 1) * T - f), (x + i * T + f, y + j * T, z + (k + 1) * T - f)]; B.f(P if s > 0 else P[::-1], far(i, min(j, ny - 1), k))
    for j in range(ny):
        for k in range(nz):
            for i, s in ((0, -1), (nx, 1)):
                P = [(x + i * T, y + j * T + f, z + k * T + f), (x + i * T, y + (j + 1) * T - f, z + k * T + f), (x + i * T, y + (j + 1) * T - f, z + (k + 1) * T - f), (x + i * T, y + j * T + f, z + (k + 1) * T - f)]; B.f(P if s < 0 else P[::-1], far(min(i, nx - 1), j, k))
    for i in range(nx):
        for j in range(ny):
            for k, s in ((0, -1), (nz, 1)):
                if (k == 0 and z < .2): continue
                P = [(x + i * T + f, y + j * T + f, z + k * T), (x + (i + 1) * T - f, y + j * T + f, z + k * T), (x + (i + 1) * T - f, y + (j + 1) * T - f, z + k * T), (x + i * T + f, y + (j + 1) * T - f, z + k * T)]; B.f(P if s < 0 else P[::-1], far(i, j, min(k, nz - 1)))
def halle(B):       # eigenes System: x längs, −y zur Straße, +y zum Gleis
    X = 16.5 * T; X = 9.6
    B.prisma([(-X - 1.6, -1.5), (X + 1.6, -1.5), (X + 1.6, 2.4), (-X - 1.6, 2.4)], -.02, .14, 'pave', 'pave')
    for i in range(int((2 * X + 3.2) / .4)):       # Pflasterstreifen im Schachbrett an den Enden
        x = -X - 1.6 + .4 * i
        if abs(x + .2) < X + .1: continue
        for j in range(9):
            if (i + j) % 2: B.f([(x, -1.4 + .4 * j, .156), (x + .4, -1.4 + .4 * j, .156), (x + .4, -1. + .4 * j, .156), (x, -1. + .4 * j, .156)][::-1], 'hex:b9b5aa')
    z = .15
    for s in (-1, 1):
        x0 = -X if s < 0 else X - 6 * T
        block(B, x0, -1.2, z, 6, 2, 8)       # Turmscheibe an der Straße, volle Höhe
        block(B, x0 + (T if s < 0 else 0), .006, z, 5, 2, 5)       # Rücksprung zum Gleis
        block(B, x0 + (0 if s < 0 else 2 * T), .006, z + 5 * T + .006, 4, 3, 2)       # Auskragung in Höhe des Balkens
        B.dreh(x0 + 3 * T, -.6, [(z + 8 * T, .56), (z + 8 * T + .02, .56), *[(z + 8 * T + .02 + 3.33 * q, .56 - .548 * q) for q in (.1, .2, .3, .4, .5, .6, .7, .8, .9, 1.)]], S, 28)
    L = round((2 * X - 12 * T) / T); block(B, -X + 6 * T + .006 * 0, -1.2, z + 5 * T, L, 2, 2); block(B, -X + 6 * T, .006, z + 5 * T, L, 1, 2)
    # Decke unter dem Balken mit Leuchten, gläserne Rückwand, Bank, Werbevitrine
    for x in np.arange(-4.5, 4.6, 1.5): B.f([(x - .5, -.75, z + 5 * T - .02), (x + .5, -.75, z + 5 * T - .02), (x + .5, -.55, z + 5 * T - .02), (x - .5, -.55, z + 5 * T - .02)], 'clock', 1.)
    for x in np.arange(-3.6, 3.7, 1.2):
        B.stab((x, -.95, z), (x, -.95, 2.55), .03, 'iron', 6)
    B.stab((-3.6, -.95, 2.55), (3.6, -.95, 2.55), .03, 'iron', 6)
    for a, b in zip(np.arange(-3.6, 3.6, 1.2), np.arange(-2.4, 3.7, 1.2)): B.leiste([(a, -.95, 1.9), (b, -.95, 1.9)], .06, .012, 'iron', (0, 1, 0))
    B.kasten(-3.5, -.85, z, 2.6, .5, .45, 'be'); B.kasten(1.1, -.85, z, 2.4, .5, .45, 'be')
    B.kasten(-.72, -.72, z, 1.44, .3, 2.2, 'iron')
    for s in (-1, 1): P = [(-.6, -.57 + s * .16, z + .3), (.6, -.57 + s * .16, z + .3), (.6, -.57 + s * .16, z + 2.05), (-.6, -.57 + s * .16, z + 2.05)]; B.f(P if s > 0 else P[::-1], 'clock', 1.)
    B.stab((-X - .9, 1.7, z), (-X - .9, 1.7, 2.9), .035, 'iron', 8); [B.f([(-X - .9 + r * .3 * math.sin(a), 1.7 + e, 3.15 + .42 * math.cos(a)) for a in np.linspace(0, 2 * pi, 17)[:-1]][::r], 'sgr') for r, e in ((1, .02), (-1, -.02))]
def bau(B):
    B.system(0, -7.1); halle(B); B.system(0, 7.1, pi); halle(B); B.system()
    if not B.karte:
        for y in (-3.6, -2.165, .7, 2.135): B.kasten(-15, y, -.02, 30, .07, .045, 'schiene')
