"""Lichtplan schnell in Cycles ansehen: python3 blender/pruef/lichtschau.py name yaw,pit,abstand,zielhöhe[;…] aus.png [spp] [Breite]  (yaw/pit wie im Betrachter)"""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bau import *; import bau, licht, umwelt, modell
from mathutils import Vector
name, V, aus = sys.argv[1:4]; spp = int(sys.argv[4]) if len(sys.argv) > 4 else 16; B = int(sys.argv[5]) if len(sys.argv) > 5 else 700
s = szene(); bau.FEIN = 0.; c = s.collection; alt = modell._lit; modell._lit = licht.fensterlicht(name) or alt; d, net = wahrzeichen(name, c); licht.lichter(name)(c, d); g, gl, lat = umwelt.umwelt(name, d, net); g.build(c); licht.welt(s); bpy.data.lights['mond'].energy = .18
for p in lat: lampe(c, 'POINT', p, None, 900, (1, .62, .30), .08)
k = bpy.data.cameras.new('foto'); k.lens = 18 / math.tan(.26) * .8; k.clip_end = 5000; o = bpy.data.objects.new('foto', k); c.objects.link(o); s.camera = o; modus(s, 1); s.cycles.samples = spp; r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage = B, round(B * .7), 100
for i, v in enumerate(V.split(';')):
    a, p, D, z = map(float, v.split(',')); t = Vector((d['cx'], -d['cy'], z)); e = Vector((math.cos(a) * math.cos(p), math.sin(a) * math.cos(p), math.sin(p))) * D + t; o.location = e; o.rotation_euler = (t - e).to_track_quat('-Z', 'Y').to_euler(); k.clip_start = 1.; r.filepath = aus.replace('.png', f'_{i}.png'); bpy.ops.render.render(write_still=True)
