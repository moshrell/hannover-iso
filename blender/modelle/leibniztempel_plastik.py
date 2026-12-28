"""Schlichte klassizistische Büste mit langem Haar für den Leibniztempel, eigener vereinfachter Entwurf → leibniztempel.npz (x = Blickrichtung, z oben, Höhe rund 0,8 m)"""
import os, sys; HIER = os.path.dirname(os.path.abspath(__file__)); q = open(HIER + '/neuesRathaus_plastik.py', encoding='utf8').read(); q = q[:q.index('def spirale')]; exec(compile(q, "ton", "exec"), globals())
T = Ton((-.3, -.36, -.02), (.32, .36, .86), .012)
T.k((0, 0, 0), (0, 0, .1), .12, .1, .03).k((-.02, -.19, .2), (-.02, .19, .2), .125, None, .06).k((.04, -.1, .17), (.04, .1, .17), .12, None, .06).k((0, 0, .22), (.0, 0, .46), .10, .085, .05)
T.k((.0, 0, .60), (.02, 0, .64), .125, .12, .04, .88).k((.06, 0, .50), (.055, 0, .55), .062, .075, .04).k((.115, 0, .60), (.145, 0, .565), .022, .028, .02).k((.09, -.03, .635), (.09, .03, .635), .035, None, .02)
for s in (1, -1): T.z([(-.02, s * .06, .72), (-.03, s * .13, .62), (-.03, s * .15, .5), (.0, s * .15, .4), (.02, s * .14, .32)], .06, .035, .03)
for y in (-.07, 0, .07): T.z([(-.04, y, .72), (-.12, y, .6), (-.13, y, .42), (-.12, y, .3)], .06, .045, .04)
T.netz('b', 5200, unten=0); V, F = AUS['v_b'], AUS['f_b']; np.savez_compressed(HIER + '/leibniztempel.npz', v=V, f=F)
