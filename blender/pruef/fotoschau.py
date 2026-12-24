"""Gebäude aus dem Standpunkt eines Fotos in Cycles rechnen (Licht und Material gegen die Wirklichkeit prüfen): python3 blender/pruef/fotoschau.py neuesRathaus [spp] [Breite] [aus.png]
KAM: Augpunkt x, y (Süden), z im Gebäudesystem, Brennweite und Bildmitte in Pixeln, Fotogröße; aus 8–10 Punkten berechnet (foto.py bzw. eigene Rechnung mit verschobenem Bildausschnitt)."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bau import *; import bau, licht
KAM = {'neuesRathaus': (-.94, 286.4, 1.6, 1434, 475.3, 526.3, 960, 694)}
name = sys.argv[1]; spp = int(sys.argv[2]) if len(sys.argv) > 2 else 24; B = int(sys.argv[3]) if len(sys.argv) > 3 else 960; aus = sys.argv[4] if len(sys.argv) > 4 else '/tmp/fs.png'
s = szene(); bau.FEIN = 0.; c = s.collection; d, net = wahrzeichen(name, c); L = licht.lichter(name); L(c, d) if L else anstrahlen(c, d, .75)
g = Netz('platte'); cx, cy = d['cx'], d['cy']; g.face([(cx - 400, cy - 300, -.05), (cx + 400, cy - 300, -.05), (cx + 400, cy + 92, -.05), (cx - 400, cy + 92, -.05)], 'gras'); g.face([(cx - 400, cy + 92, -1.2), (cx + 400, cy + 92, -1.2), (cx + 400, cy + 330, -1.2), (cx - 400, cy + 330, -1.2)], 'wasser'); g.build(c)
x, y, z, f, u, v, w, h = KAM[name]; k = bpy.data.cameras.new('foto'); k.sensor_fit = 'HORIZONTAL'; k.sensor_width = 36; k.lens = f / w * 36; k.shift_x = (w / 2 - u) / w; k.shift_y = (v - h / 2) / w; k.clip_end = 5000
o = bpy.data.objects.new('foto', k); o.location = (cx + x, -(cy + y), z); o.rotation_euler = (math.pi / 2, 0, 0); c.objects.link(o); s.camera = o
if hasattr(licht, 'welt'): licht.welt(s)
r = s.render; r.resolution_x, r.resolution_y = B, round(B * h / w); r.resolution_percentage = 100; modus(s, 1); s.cycles.samples = spp; r.filepath = aus; bpy.ops.render.render(write_still=True)
