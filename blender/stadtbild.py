"""Grund für die Karte eines einzelnen Gebäudes: nur eine Fläche, die nach außen in die dunkle Stadt übergeht. Keine Nachbarhäuser und Bäume (Stepan, 25.12.2026: sie stören beim Betrachten); die Fassung mit Stadt ringsum steht in der Git-Geschichte (Commit vom 24.12.2026)."""
import math, numpy as np, shapely.geometry as sg, shapely.ops as so
import umwelt as U
from bau import Netz, SOLID
SOLID.setdefault('nass', SOLID['pave']); SCHICHT = {'nass': (11, 2.), 'stm': (2, 2.1)}      # stm = Bruchstein in kleinen Lagen (Marienburg): gleiche Kachel wie rst, aber 2,1 statt 3,6 m
# r: Halbmesser der Fläche (ab drei Vierteln verschwindet sie), stadt: ab hier die Straßenlichter
KONF = {'marktkirche': dict(r=95, boden='nass', stadt=170), 'altesRathaus': dict(r=95, boden='nass', stadt=170), 'opernhaus': dict(r=115, boden='nass', stadt=200), 'hauptbahnhof': dict(r=165, boden='nass', stadt=260), 'erloeserkirche': dict(r=85, boden='nass', stadt=150), 'herrenhausen': dict(r=310, boden='gras', stadt=330)}
KONF.update(__import__('licht').KONF)        # Gebäude mit eigener Datei in lichtplan/
def fussabdruck(net, z=1.):       # Umriss des Gebäudes aus seinen Flächen über z
    V = np.array(net.v); G = []
    for f in net.f:
        p = V[list(f)]
        if len(p) < 3 or p[:, 2].max() < z: continue
        g = sg.MultiPoint(p[:, :2]).convex_hull
        if g.area > .3: G.append(g)
    return so.unary_union(G)
def grund(name, d, eigen):
    K = KONF[name]; cx, cy = d['cx'], d['cy']; net = Netz('umwelt'); k = sg.Point(cx, cy).buffer(K['r'], quad_segs=32); innen = fussabdruck(eigen).buffer(-1.2); nah = sg.Point(cx, cy).buffer(120)      # unter dem Haus kein Boden: sonst sieht man ihn durch Fugen spiegeln
    F = k.difference(innen); U.flaeche(net, F.intersection(nah), -.02, K['boden'], 3.4)
    if K['r'] > 120: U.flaeche(net, F.difference(nah), -.02, K['boden'], 12.)
    return net, [], []
