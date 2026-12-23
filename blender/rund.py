"""Ein Gebäude allein von vier Seiten, hell ausgeleuchtet, zur Kontrolle der Form: python3 blender/rund.py <name,name> [Bildbreite] [Winkel,…] → /tmp/r/<name>.jpg"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bau import *; import bau, cv2
from mathutils import Vector
def rund(name, B=560, W=(45, 135, 225, 315), hoch=24, spp=6, zoom=1.):
    s = szene(); c = s.collection; d, net = wahrzeichen(name, c); V = np.array(net.v); V = V[np.isfinite(V).all(1)]; lo, hi = V.min(0), V.max(0); m = (lo + hi) / 2; r = 700
    g = Netz('g'); g.face([(m[0] - r, m[1] - r, -.02), (m[0] + r, m[1] - r, -.02), (m[0] + r, m[1] + r, -.02), (m[0] - r, m[1] + r, -.02)], 'boden'); g.build(c)
    bg = s.world.node_tree.nodes['Background']; bg.inputs[0].default_value = (.75, .85, 1, 1); bg.inputs[1].default_value = .9; l = bpy.data.objects['mond']; l.data.energy = 3.2; l.data.color = (1, .95, .85)
    k = s.camera; k.data.type = 'PERSP'; k.data.lens = 60; s.render.resolution_x = B; s.render.resolution_y = int(B * .8); s.view_settings.exposure = -.3; modus(s, 0); R = np.linalg.norm(hi - lo) / 2; out = []
    for w in W:     # 45° = Blick aus Südost (wie Karte), dann im Uhrzeigersinn um das Gebäude
        a = math.radians(w); e = math.radians(hoch); D = R * 3.3 / zoom; p = Vector((m[0] + D * math.cos(a) * math.cos(e), -(m[1] + D * math.sin(a) * math.cos(e)), m[2] + D * math.sin(e))); k.location = p; k.rotation_euler = (Vector((m[0], -m[1], m[2])) - p).to_track_quat('-Z', 'Y').to_euler()
        l.rotation_euler = (math.radians(50), 0, math.radians(-w - 45 + 90 - 40)); bild(s, '/tmp/r/x.png', spp); out.append(cv2.imread('/tmp/r/x.png'))
    n = 2 if len(out) > 1 else 1; Z = [np.hstack(out[i:i + n]) for i in range(0, len(out), n)]; cv2.imwrite(f'/tmp/r/{name}.jpg', np.vstack(Z), [1, 88])
if __name__ == '__main__':
    for n in sys.argv[1].split(','): rund(n, int(sys.argv[2]) if len(sys.argv) > 2 else 560, tuple(map(float, sys.argv[3].split(','))) if len(sys.argv) > 3 else (45, 135, 225, 315), zoom=float(sys.argv[4]) if len(sys.argv) > 4 else 1.); print(n, flush=True)
