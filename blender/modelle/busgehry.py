# Busstop Braunschweiger Platz (1994, Frank O. Gehry): gewölbtes Schuppendach aus Edelstahltafeln auf schrägen Rohrstützen, dahinter eine gebogene Glaswand
# Maße aus Personen- und Plakatgröße geschätzt; Fotos BUSSTOP_Braunschweiger_Platz_Bult…, BUSSTOPS_Braunschweiger_Platz_Bischofsholer_Damm… (Wikimedia Commons, nur angesehen)
from modell import *
BLICK = -.75
ST = 'hex:4a5053'       # gestrichener Stahl
TF = ['hex:b9b4ae', 'hex:8b8588', 'hex:5f5a60', 'hex:a39d99', 'hex:46444b', 'hex:7d8f86', 'hex:c9c4bd', 'hex:6c6468']       # Anlauffarben der Tafeln
XL = 5.1
def glocke(u): return ((1 + math.cos(pi * min(1, abs(u)))) / 2) ** .8
def tiefe(u): return .34 + .66 * (1 - abs(u) ** 2.4) ** .8       # die Schale läuft an den Enden zusammen
def P(u, v):       # u längs −1…1, v quer −1 (Rückseite, Glaswand) … 1 (Straße)
    g = glocke(u); t = tiefe(u); ab = (1.05 if v > 0 else 2.15) * abs(v) ** 2.1 * (.16 + .84 * g)
    y = (1.75 if v > 0 else 2.15) * v * t - .1; flare = .32 * max(0, abs(u) - .72) / .28
    return np.array([XL * u, y, 2.72 + 2.72 * g - ab + flare * .55])
def bau(B):
    rn = np.random.default_rng(11); e = 1e-3
    def N(u, v): a = P(min(1, u + e), v) - P(max(-1, u - e), v); b = P(u, min(1, v + e)) - P(u, max(-1, v - e)); n = np.cross(a, b); n /= np.linalg.norm(n); return n if n[2] > 0 else -n
    # Schuppen: 21 Reihen längs, jede liegt über der nächsttieferen, Stöße versetzt, Tafeln leicht verkantet
    R = 21; T = 17
    for r in range(R):
        v0, v1 = -1 + 2 * r / R, -1 + 2 * (r + 1) / R; m = (v0 + v1) / 2; tief, hoch = (v0, v1) if m < 0 else (v1, v0)       # untere und obere Längskante
        gr = np.linspace(-1, 1, T + 1) + (r % 2) * (1. / T); gr = [q for q in gr if -1 <= q <= 1]; gr = ([-1.] if gr[0] > -.99 else []) + list(gr) + ([1.] if gr[-1] < .99 else [])
        for a, b in zip(gr, gr[1:]):
            c = (a + b) / 2; n = N(c, m); k = rn.uniform(-.012, .012); lo, hu = .055 + k, .018 + k; g = .0025 / XL * 2; ex = (1 if a > -.97 else 1.05 + rn.uniform(0, .05), 1 if b < .97 else 1.05 + rn.uniform(0, .05)); ub = .32 / R
            tt = tief + (ub if m >= 0 else -ub) if abs(tief) < 1 else tief * (1 + rn.uniform(0, .05))
            q = [P(a + g, 0) * 0 + P(max(-1, a + g), max(-1, min(1, tt))) + n * lo, P(min(1, b - g), max(-1, min(1, tt))) + n * lo, P(min(1, b - g), hoch) + n * hu, P(max(-1, a + g), hoch) + n * hu]
            if ex[0] > 1: d = (q[0] - q[1]) * (ex[0] - 1) * 2.4; q[0] = q[0] + d + [0, 0, .05]; q[3] = q[3] + d + [0, 0, .05]
            if ex[1] > 1: d = (q[1] - q[0]) * (ex[1] - 1) * 2.4; q[1] = q[1] + d + [0, 0, .05]; q[2] = q[2] + d + [0, 0, .05]
            w = TF[int(rn.integers(len(TF)))]; di = -n * .022
            def tri(p, s, r_, mat):
                f = np.cross(s - p, r_ - p); B.f([tuple(p), tuple(s), tuple(r_)], mat)
            o = q if np.cross(q[1] - q[0], q[2] - q[0]) @ n < 0 else [q[1], q[0], q[3], q[2]]
            for i in ((0, 1, 2), (0, 2, 3)): B.f([tuple(o[j]) for j in i], w); B.f([tuple(o[j] + di) for j in i[::-1]], w)
            for i, j in ((0, 1), (1, 2), (3, 0)): B.f([tuple(o[i]), tuple(o[i] + di), tuple(o[j] + di), tuple(o[j])], w)
    # Unterseite: Wellblech zwischen den Bindern, Randrohre, Querbinder
    U = np.linspace(-.86, .86, 27); VV = np.linspace(-.86, .86, 9)
    for i, (a, b) in enumerate(zip(U, U[1:])):
        for c, d in zip(VV, VV[1:]):
            q = [P(p, s) - N(p, s) * .10 for p, s in ((a, c), (b, c), (b, d), (a, d))]; [B.f([tuple(q[j]) for j in f], 'hex:8d8a5e' if i % 2 else 'hex:77754f') for f in ((0, 1, 2), (0, 2, 3))]
    for v in (-.80, 0, .80): L = [tuple(P(u, v) - N(u, v) * .21) for u in np.linspace(-.88, .88, 25)]; [B.stab(p, q, .045, ST, 8) for p, q in zip(L, L[1:])]
    L = [tuple(P(u, .80) - N(u, .8) * .21 - np.array([0, 0, .34 * glocke(u) + .05])) for u in np.linspace(-.8, .8, 21)]; [B.stab(p, q, .045, ST, 8) for p, q in zip(L, L[1:])]
    for u in np.linspace(-.78, .78, 9):
        L = [tuple(P(u, v) - N(u, v) * .17) for v in np.linspace(-.86, .86, 9)]; [B.stab(p, q, .032, ST, 6) for p, q in zip(L, L[1:])]
    for u0, u1 in ((-.5, -.42), (-.25, -.17), (.17, .25), (.42, .5)): B.stab(tuple(P(u0, .8) - N(u0, .8) * .5), tuple(P(u1, .8) - N(u1, .8) * .2), .025, ST, 6)
    # Glaswand hinten: gebogener Grundriss, Pfosten bis unter das Dach
    W = lambda u: (3.75 * u, -1.62 * (1 - abs(u) ** 2.6 * .30)); K = np.linspace(-1, 1, 11)
    def dach(x, y): u = x / XL; v = (y + .1) / ((1.75 if y > -.1 else 2.15) * tiefe(u)); return float(P(u, max(-1, min(1, v)))[2]) - .24
    for u in K: x, y = W(u); B.kasten(x - .035, y - .06, 0, .07, .12, dach(x, y), ST, ST)
    for a, b in zip(K, K[1:]):
        p, q = W(a), W(b); z0, z1 = min(dach(*p), 2.62), min(dach(*q), 2.62)
        for z in (.12, None): B.stab((*p, z or z0), (*q, z or z1), .016, 'zugs', 5)
    # Bank, Vitrine, schräge Stützen in Bündeln
    B.kasten(-3.1, -1.22, .44, 5.4, .38, .05, 'hex:6d4a30', None, 'hex:6d4a30'); [B.kasten(x, -1.16, 0, .06, .26, .44, ST) for x in (-2.9, -.4, 2.1)]
    B.system(-3.62, -.35, pi / 2 - .12); B.kasten(-.72, -.13, .45, 1.44, .26, 2.05, ST, ST, ST); [B.f([(s * -.62, s * .14, .55), (s * .62, s * .14, .55), (s * .62, s * .14, 2.4), (s * -.62, s * .14, 2.4)], 'clock', 1.) for s in (-1, 1)]; [B.kasten(x, -.05, 0, .1, .1, .5, ST) for x in (-.62, .52)]; B.system()
    def fuss(x, y, *z):
        for dx, dy, u, v in z: q = P(u, v) - N(u, v) * .22; B.stab((x + dx, y + dy, 0), tuple(q), .05, ST, 8); B.dreh(x + dx, y + dy, [(0, .1), (.02, .1), (.025, .05)], ST, 8)
    fuss(-3.55, 1.2, (-.35, 0, -.60, .72), (-.1, .22, -.56, .8), (.45, -.1, -.56, .55), (.95, 0, -.68, .8))
    fuss(-.2, 1.25, (-.75, .05, -.05, .8), (.75, .05, -.02, .8))
    fuss(2.3, 1.25, (-.2, .05, .52, .8), (-.05, .2, .64, .72), (1.35, 0, .56, .8), (1.6, .2, .70, .75), (1.95, -.2, .66, .5))
    B.dreh(5.9, -1.1, [(0, .62), (.25, .62), (.26, .58)], 'be', 24); B.dreh(5.9, -1.1, [(.26, .58), (2.9, .58), (2.95, .66), (3.05, .62), (3.1, .05)], 'hex:c9c2b2', 24)       # Litfaßsäule
    for a, z, h, m in ((.35, .9, 1.0, 'hex:8e2f2a'), (1.35, .7, 1.5, 'hex:c98a3a'), (2.6, .8, 1.2, 'hex:4d6a78'), (4.1, .7, 1.4, 'hex:a8a294')):
        A = np.linspace(a, a + .85, 6); [B.f([(5.9 + .592 * math.cos(p), -1.1 + .592 * math.sin(p), z), (5.9 + .592 * math.cos(p), -1.1 + .592 * math.sin(p), z + h), (5.9 + .592 * math.cos(q), -1.1 + .592 * math.sin(q), z + h), (5.9 + .592 * math.cos(q), -1.1 + .592 * math.sin(q), z)], m) for p, q in zip(A, A[1:])]
