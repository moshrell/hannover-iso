# Altes Rathaus (15. Jh., Hase 1878–82), Südflügel „Dogenpalast“ (Andreae 1845): Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -2.35
def bau(B):
    D, H, S = 'bk', 'bkd', 'tl'; zt = 11.4; zf = 22.6
    def paar(u, z, w, h):        # Zwillingsfenster mit Spitzbögen in gemeinsamem Blendbogen
        return [*bogen(u, z, w, h, .24, 's'), *bogen(u, z, w, h, .5, 's'), *[q for k in (-1, 1) for q in fen(u + k * w * .25, z, w * .42, h - .55, 'g', 1, 4, H)], *fen(u, z + h - .75, .42, .42, 'o', 1, 1, H)]
    def lang(n, tore=(), nisch=True):
        def f(L):
            e = (L - 1.) / n; t = [ges(.9), auf(L / 2, 7.05, L - .1, .75, H), ges(7.), ges(7.85), ges(zt - .25)] + [q for i in range(int(L / .8)) for q in auf(L / int(L / .8) * (i + .5), 7.2, .42, .42, D, 'o')]
            for i in range(n):
                u = .5 + e * (i + .5); t += paar(u, 8.2, min(1.7, e * .66), 2.7)
                if i % 1 == 0 and i not in tore: t += paar(u, 3.7, min(1.9, e * .7), 2.8) + ([*fen(u, .9, 1.6, 1.7, 's', 3, 2, 'dark'), *bogen(u, .9, 1.6, 1.7, .25, 's')] if i % 2 else [*auf(u, .5, 2., 2.4, 'dark', 's'), *bogen(u, .5, 2., 2.4, .25, 's')] if nisch else [])
                elif i in tore: t += [*tuer(u, .2, 2.4, 5., 'g', 'dark'), *fen(u, .3, 2., 3.6, 'r', 2, 3, 'dark', 'hi'), *[q for k in (.25, .55, .85) for q in bogen(u, .2, 2.4, 5., k, 'g')]]
            return t
        return f
    def stufen(a, b, z0, zg, stf, tiefe=.9, teile=None):        # Stufengiebel mit glasierten Pfeilern und Fialen
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]]); k = stf; w = L / (2 * k - 1); hz = [zt + 1.6 + (zg - zt - 1.6) * i / (k - 1) for i in range(k)]; hz = hz + hz[:-1][::-1]; P = [(0, 0)]; H0 = zg - z0
        o = [(0, zg - z0)]; top = [(0, H0)]
        P = []
        for i, h in enumerate(hz): P += [(w * i, H0 - (h - z0)), (w * (i + 1), H0 - (h - z0))]
        P = P + [(L, H0), (0, H0)]; T = list(teile or [])
        for i, h in enumerate(hz):
            z = zt + .5
            while z + 2.3 < h: T += [*auf(w * (i + .5), z, w * .5, min(2.4, h - z - .3), 'mos' if False else H, 'g'), *(fen(w * (i + .5), z + .3, w * .34, min(1.9, h - z - .9), 'g', 1, 2, H) if (i + int(z)) % 2 == 0 else [])]; z += 2.9
        B.wand(a, b, z0, zg, D, T, P); B.f([(*(a - m * tiefe * .5), z0), (*(b - m * tiefe * .5), z0), (*(b - m * tiefe * .5), hz[-1]), (*((a + b) / 2 - m * tiefe * .5), zg), (*(a - m * tiefe * .5), hz[0])][::-1], D)
        for i, h in enumerate(hz): p, q = a + u * w * i, a + u * w * (i + 1); B.prisma([tuple(p + m * .12), tuple(q + m * .12), tuple(q - m * tiefe * .5), tuple(p - m * tiefe * .5)], h - .25, h, H)
        for i in range(len(hz) + 1):
            h = max(hz[max(0, i - 1)], hz[min(len(hz) - 1, i)]); p = a + u * w * i; r = .3; c = p + m * .12; h += .9
            B.prisma([tuple(c + u * r), tuple(c + m * r * 1.3), tuple(c - u * r), tuple(c - m * r * 1.3)], zt + .2, h, H); [B.leiste([(*(c + u * r), z), (*(c + m * r * 1.3), z), (*(c - u * r), z)], .16, .06, D, (*m, 0)) for z in np.arange(zt + .8, h, .75)]
            B.pyramide([tuple(c + u * r * 1.2), tuple(c + m * r * 1.5), tuple(c - u * r * 1.2), tuple(c - m * r * 1.5)], h, (*c, h + 1.5), H, .05); B.dreh(*c, [(h + 1.4, .05), (h + 1.55, .16), (h + 1.7, .05)], 'gold', 6)
    def lukarne(c, n, zf_, b=3.4):       # Zwerchhaus: gestaffelte Backsteinpfeiler mit Fialen
        n = np.array(n, float); u = np.array([n[1], -n[0]]); a, b_ = np.array(c) - u * b / 2, np.array(c) + u * b / 2; a, b_ = (a, b_) if _aus(a, b_, n) else (b_, a); u = (b_ - a) / b; z0, z1 = zt - .3, 17.2
        B.wand(a, b_, z0, z1 + 3, D, [ges(zt + .4), ges(14.6), ges(17.)] + [q for k in range(3) for q in [*fen(b * (k + .5) / 3, zt + .9, .62, 2.3, 'g', 1, 3, H), *bogen(b * (k + .5) / 3, zt + .9, .62, 2.3, .13, 'g'), *auf(b * (k + .5) / 3, 15., .6, 1.8, H, 'g')]], [(0, 3.), (b * .28, 3.), (b * .28, 0), (b * .72, 0), (b * .72, 3.), (b, 3.), (b, z1 + 3 - z0), (0, z1 + 3 - z0)])
        tt = 5.4; [B.f([(*(p), z0), (*(p - n * tt), z0), (*(p - n * tt), z1), (*p, z1)][::s], D) for p in (a, b_) for s in (1, -1)]; mi = (a + b_) / 2; [B.f([(*(p - n * .3), z1 - .2), (*(mi - n * .3), z1 + 1.6), (*(mi - n * 6.4), z1 + 1.6), (*(p - n * 6.4), z1 - .2)][::s], S) for p in (a, b_) for s in (1, -1)]; B.f([(*(a - n * .35), z1 + 3), (*(b_ - n * .35), z1 + 3), (*(b_ - n * .35), z1 - 1), (*(a - n * .35), z1 - 1)][::-1], D)
        for k, h in enumerate((18.4, 21., 21., 18.4)): p = a + u * b * k / 3 + n * .1; r = .26; B.prisma([tuple(p + u * r), tuple(p + n * r * 1.4), tuple(p - u * r), tuple(p - n * r * 1.4)], zt, h, H); B.pyramide([tuple(p + u * r * 1.2), tuple(p + n * r * 1.6), tuple(p - u * r * 1.2), tuple(p - n * r * 1.6)], h, (*p, h + 1.4), H, .05); B.stab((*p, h + 1.4), (*p, h + 2.2), .03, 'gold')
        B.prisma([tuple(a + n * .15), tuple(b_ + n * .15), tuple(b_ - n * .1), tuple(a - n * .1)], zt - .5, zt - .1, H)
    # ---- Westflügel am Markt ----
    x0, x1, y0, y1 = -30.2, -16.8, -19., 17.2; xm = (x0 + x1) / 2
    B.wand((x0, y0), (x0, y1), 0, zt, D, [lang(12, (4, 5))]); B.wand((x1, y1), (x1, -7), 0, zt, D, [lang(8, (), False)]); st = (zf - zt) / (xm - x0)
    B.f([(x0 - .5, y1, zt - .5 * st), (x0 - .5, y0, zt - .5 * st), (xm, y0, zf), (xm, y1, zf)], S); B.f([(x1 + .4, y0, zt - .4 * st), (x1 + .4, y1, zt - .4 * st), (xm, y1, zf), (xm, y0, zf)], S); B.leiste([(xm, y0, zf), (xm, y1, zf)], .4, .16, S); B.leiste([(x0 - .5, y0, zt - .6), (x0 - .5, y1, zt - .6)], .17, .16, 'kb', (-1, 0, 0))
    for y in (-10.4, -.8, 8.8): lukarne((x0, y), (-1, 0), zf)
    erd = lambda L: lang(4)(L)
    stufen((x0, y1), (x1, y1), 0, 27., 5, teile=[lang(4)]); stufen((x1, y0), (x0, y0), 0, 27., 5, teile=[lang(4)])
    # Gerichtslaube an der Südwestecke
    q = [(-26.4, y1 + 4.4), (-19.4, y1 + 4.4), (-19.4, y1), (-26.4, y1)]
    for i in (0, 1, 3): a, b = q[i], q[(i + 1) % 4]; L = math.dist(a, b); B.loch(a, b, 0, [(0, 0), (L, 0), (L, 6.4), (0, 6.4)], [oeff(L / 2, 0, L - 1.7, 5., 'g')], .7, D); u = (np.array(b) - a) / L; m = np.array([-u[1], u[0]]); [B.leiste([(*(np.array(a) + u * (L / 2 + x) + m * .02), z) for x, z in _spitz(L - 1.7 + 2 * k, 5. + k)], .2, .1, H, (*m, 0)) for k in (.15, .45)]
    B.f([(*p, 5.6) for p in q][::-1], 'pl'); B.f([(*p, 6.4) for p in q], 'pave'); B.zug(q[3:] + q[:3], 6.4, 7.7, H, lambda i, L: [q_ for k in range(int(L / .8)) for q_ in auf(L / int(L / .8) * (k + .5), 6.6, .5, .85, D, 'g')], False); B.leiste([(*p, 7.7) for p in q[3:] + q[:3]], .5, .2, 'st')
    B.wand((x1 - .1, y1 - 1.6), (-13.1, y1 - 1.6), 0, 11.2, D, [ges(.9), ges(7.), ges(7.85), ges(11.), *fen(1.85, 8.2, 1.6, 2.2, 's', 2, 3, H), *tuer(1.85, .2, 2., 3.6, 's', 'holz')]); B.f([(x1 - .1, y1 - 1.6, 11.2), (-13.1, y1 - 1.6, 11.2), (-13.1, 4.4, 11.2), (x1 - .1, 4.4, 11.2)], 'rf')      # Gelenk zum Südflügel
    # Glasvorbau am Markteingang
    B.kasten(-34., -5.6, 3.9, 3.8, 8.6, .16, 'glh'); [B.kasten(x, y, 0, .18, .18, 3.9, 'zugd') for x in (-33.9, -31.) for y in (-5.5, -1.4, 2.8)]
    # ---- Nordflügel ----
    yn, yi = -19., -7.2; ym = (yn + yi) / 2; z2 = 20.6; B.wand((10.2, yn), (x1, yn), 0, zt, D, [lang(9, (6,))]); B.wand((x1, yi), (6., yi), 0, zt, D, [lang(8, (), False)]); s2 = (z2 - zt) / (ym - yn)
    B.f([(13., yn - .45, zt - .45 * s2), (xm + 3.4, yn - .45, zt - .45 * s2), (xm + 1., ym, z2), (15., ym, z2)][::1], S); B.f([(xm + 3.4, yi + .4, zt - .4 * s2), (13., yi + .4, zt - .4 * s2), (15., ym, z2), (xm + 1., ym, z2)], S); B.leiste([(xm + 1, ym, z2), (15., ym, z2)], .4, .16, S)
    for x in (-10.8, -2.4, 5.6): lukarne((x, yn), (0, -1), z2)
    B.kasten(-13.6, -23., 3.8, 8.6, 4., .16, 'glh'); [B.kasten(x, y, 0, .18, .18, 3.8, 'zugd') for x in (-13.5, -9.4, -5.2) for y in (-22.9, -19.8)]
    [B.f([(x, -8.6 - .1, 15.0 + .3), (x + 2.6, -8.7, 15.3), (x + 2.6, -10.6, 17.5 + .3), (x, -10.6, 17.8)], 'glh') for x in (-14., -10.8, 0., 3.)]
    # ---- Ostflügel, schräg zur Karmarschstraße ----
    A, C, E_, F = (10.2, -19.), (21.2, -19.), (27.6, 18.), (18.6, 18.); mN, mS = ((A[0] + C[0]) / 2, -19.), ((E_[0] + F[0]) / 2, 18.)
    B.wand(E_, C, 0, zt, D, [lang(12, (1, 4, 7, 10))]); B.f([(C[0] + .5, C[1], zt - .9), (E_[0] + .5, E_[1], zt - .9), (*mS, zf), (*mN, zf)][::-1], S); B.f([(A[0] - .4, A[1], zt - .7), (F[0] - .4, F[1], zt - .7), (*mS, zf), (*mN, zf)], S); B.leiste([(*mN, zf), (*mS, zf)], .4, .16, S)
    stufen(C, A, 0, 27., 5, teile=[lang(4, (1,))]); stufen(F, E_, 0, 27., 4, teile=[lang(3)])
    dv = np.array(E_) - np.array(C); nn = np.array([dv[1], -dv[0]]) / np.linalg.norm(dv)
    for t in (.2, .5, .8): lukarne(tuple(np.array(C) + dv * t), tuple(nn), zf)
    for t in (.15, .38, .62, .85): p = np.array(C) + dv * t; u = dv / np.linalg.norm(dv); B.f([(*(p - u * 2 + nn * .1), 3.9), (*(p + u * 2 + nn * .1), 3.9), (*(p + u * 2 + nn * 1.6), 3.2), (*(p - u * 2 + nn * 1.6), 3.2)], 'rot')
    # ---- Südflügel („Dogenpalast“): unten Sandstein mit Arkaden, oben Ziegel ----
    a, b, c, d = -13.2, 18.6, 4.4, 18.; zs = 22.6
    def dog(i, L):
        n = max(3, round(L / 4.)); e = (L - 1.6) / n; t = [auf(L / 2, 0, L, 11., 'dh'), ges(1.2), ges(6.9), ges(7.3), ges(10.6), ges(11.), ges(18.6), bogenfries(21.2, .4, L - .4, .7), ges(22.2)]
        for j in range(n): u = .8 + e * (j + .5); t += [*(fen(u, 1.8, 1.5, 4.2, 'b', 2, 4, 'dark') if j != n // 2 else tuer(u, .3, 2.4, 5.6, 'b', 'holz')), *bogen(u, 1.8 if j != n // 2 else .3, 1.5 if j != n // 2 else 2.4, 4.2 if j != n // 2 else 5.6, .3), *bogen(u, 1.8 if j != n // 2 else .3, 1.5 if j != n // 2 else 2.4, 4.2 if j != n // 2 else 5.6, .65), *[q for k in (-1.05, 0, 1.05) for q in fen(u + k, 7.8, .7, 2.2, 'b', 1, 2, 'dark') + bogen(u + k, 7.8, .7, 2.2, .14)], *fen(u, 12.6, 1.7, 4.6, 'b', 3, 5, 'dark'), *bogen(u, 12.6, 1.7, 4.6, .3), *fen(u, 19.2, .8, 1.5, 'b', 1, 2, 'dark')]
        return t
    q = [(a, d), (b, d), (b, c), (a, c)]; B.zug(q, 0, zs, D, dog); B.prisma([(a - .5, d + .5), (b + .5, d + .5), (b + .5, c - .5), (a - .5, c - .5)], zs, zs + .5, 'st'); B.f([(a, d, zs + .52), (b, d, zs + .52), (b, c, zs + .52), (a, c, zs + .52)], 'rf'); [B.dreh(x, y, [(zs + .5, .35), (zs + 1.5, .35), (zs + 1.7, .5), (zs + 2., .1)], 'st', 8) for x in (a, b) for y in (c, d)]
    B.kasten(-9, 5.6, zs + .5, 9.6, 2.4, 1.3, 'zugd'); [B.dreh(-8 + 1.5 * i, 6.8, [(zs + 1.8, .5), (zs + 2.2, .5)], 'dark', 12) for i in range(6)]; B.kasten(12., 7., zs + .5, 3., 3., 1.6, 'be')
    B.kasten(5., -7.2, 0, 10.4, 11.8, 17.6, 'be', 'rf'); B.f([(-16.8, -7.2, 11.2), (5., -7.2, 11.2), (5., 4.4, 11.2), (-16.8, 4.4, 11.2)], 'glh'); [B.leiste([(x, -7.2, 11.25), (x, 4.4, 11.25)], .12, .12, 'ws') for x in np.arange(-15.6, 5, 1.6)]; [B.leiste([(-16.8, y, 11.25), (5., y, 11.25)], .1, .1, 'ws') for y in np.arange(-6, 4.4, 1.6)]
def _aus(s, t, m): u = np.array(t) - np.array(s); return (-u[1] * m[0] + u[0] * m[1]) > 0
def _spitz(w, h):
    import modell; o = modell._bo(w, h, 'g'); return o[1:] + o[:1]
