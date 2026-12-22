/* Flughafen Hannover-Langenhagen – Modul in echten Koordinaten: x Ost, y Süd (Meter), Ursprung = Mitte der gezeichneten Gebäude, z = Höhe über Vorfeld.
   Umrisse und Höhen: OpenStreetMap (Terminals A, B, C, Verbindungsbauten, Airport Plaza, Parkhaus P1, Alter Tower); Gliederung, Dächer und Fluggastbrücken nach Google Earth.
   Gezeichnet wird die Vorfeldseite (Blick von Südosten). Flugzeuge: neutrale Standardmaschinen ohne Airline, Standplätze beispielhaft. */
ISO.landmark('flughafen', H => {
  const { f2, wins, lathe, round } = H, M = [], add = m => (M.push(m), m);
  const E0 = 844.8, N0 = -137.7, P = ([e, n]) => [e - E0, N0 - n], PP = L => L.map(P);      // (Ost, Nord) der Vermessung → lokal
  /* ---------- Bausteine ---------- */
  const area = p => p.reduce((s, a, i) => { const b = p[(i + 1) % p.length]; return s + a[0] * b[1] - b[0] * a[1]; }, 0) / 2;
  const cen = p => [p.reduce((s, q) => s + q[0], 0) / p.length, p.reduce((s, q) => s + q[1], 0) / p.length];
  const inset = (p, k) => { const c = cen(p); return p.map(q => [c[0] + (q[0] - c[0]) * k, c[1] + (q[1] - c[1]) * k]); };
  const prism = (K, p, z0, z1, mat, deco, top) => { const q = area(p) > 0 ? p.slice().reverse() : p; let W = [];   // Reihenfolge so, dass die Wände nach außen zeigen
    q.forEach((a, i) => { const b = q[(i + 1) % q.length]; W.push({ d: K.depth((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), s: K.wall(a, b, z0, z1, mat, deco) }); });
    return W.sort((a, b) => a.d - b.d).map(o => o.s).join('') + K.poly(q.map(a => [...a, z1]), top || mat + ' tp'); };
  const obox = (K, a, b, w, z0, z1, mat, deco, top) => { const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), nx = -dy / L * w / 2, ny = dx / L * w / 2;
    return prism(K, [[a[0] + nx, a[1] + ny], [b[0] + nx, b[1] + ny], [b[0] - nx, b[1] - ny], [a[0] - nx, a[1] - ny]], z0, z1, mat, deco, top); };
  const line = (K, pts, cls) => `<path class="${cls}" d="${K.path(pts)}"/>`;
  const lit = () => { const r = H.rnd(); return r < .3 ? ' dim' : r < .4 ? ' hi' : ''; };      // Terminal ist durchgehend beleuchtet: keine dunklen Felder
  // Fassade der Terminals: unten dunkles Vorfeldgeschoss mit einzelnen Lichtern, oben umlaufendes Glas hinter schmalen Lisenen
  const facade = (z0, zs, z1) => (len, h) => {
    let w = '', r = ''; const y0 = 1.6, y1 = h - (zs - z0), n = Math.max(1, Math.round(len / 3.1)), st = len / n;
    for (let i = 0; i < n; i++) { w += `<rect class="wn${lit()}" data-f="2" x="${f2(i * st + .28)}" y="${f2(y0)}" width="${f2(st - .56)}" height="${f2((y1 - y0) * .46)}"/><rect class="wn${lit()}" data-f="1" x="${f2(i * st + .28)}" y="${f2(y0 + (y1 - y0) * .54)}" width="${f2(st - .56)}" height="${f2((y1 - y0) * .42)}"/>`; }
    for (let u = 4; u < len - 5; u += 9 + H.rnd() * 9) w += `<rect class="wn${H.rnd() < .5 ? ' dim' : ''}" data-f="0" x="${f2(u)}" y="${f2(h - 2.9)}" width="${f2(2.4 + H.rnd() * 2)}" height="2.3"/>`;
    r = `<rect class="tmd" x="0" y="${f2(y1)}" width="${f2(len)}" height="${f2(h - y1)}"/><path class="dt sl-d" d="M0 ${f2(y1)}H${f2(len)}M0 1.1H${f2(len)}"/>`;
    return r + wins(w);
  };
  // Dach: Brüstungslinie, Oberlichter, Technikaufbau an der Landseite
  const roofLines = (K, p, z) => `<path class="dt sl-d" d="${K.path([...inset(p, .955), inset(p, .955)[0]].map(a => [...a, z]))}"/>`;
  const sky = (K, c, ang, z, nx, ny, a = 5.2, b = 4) => { const co = Math.cos(ang), si = Math.sin(ang); let s = '';
    for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) { const u = (i - (nx - 1) / 2) * (a + 1.4), v = (j - (ny - 1) / 2) * (b + 1.2), q = (x, y) => [c[0] + (u + x) * co - (v + y) * si, c[1] + (u + x) * si + (v + y) * co, z];
      s += K.poly([q(-a / 2, -b / 2), q(a / 2, -b / 2), q(a / 2, b / 2), q(-a / 2, b / 2)], 'wn' + lit()); }
    return wins(s); };

  /* ---------- Umrisse (OSM) ---------- */
  const A = PP([[684.2, -109.1], [672.3, -130.1], [664.7, -131.1], [585.2, -139.1], [571.6, -119.9], [606.9, -40.5], [631.5, -37.9]]);
  const B = PP([[753, -146.6], [739, -167.9], [742.7, -175], [778, -243.9], [801.6, -244.6], [847.8, -170.6], [845, -156.8], [842.1, -150.7]]);
  const Cc = PP([[976.2, -175], [962.1, -148.3], [971.4, -134], [1106.4, -140.3], [1114.6, -155.6], [1051.2, -255.1], [1016.7, -253.4]]);
  const AB = PP([[684.2, -109.1], [672.3, -130.1], [739, -167.9], [753, -146.6]]), BC = PP([[845, -156.8], [847.8, -170.6], [976.2, -175], [962.1, -148.3], [971.4, -134], [951.1, -121.3], [925.5, -159.8]]);
  const PLAZA = PP([[755, -102.5], [760.5, -147], [753, -146.6], [684.2, -109.1], [679.2, -101.7], [716.3, -82.9]]);
  const P1 = PP([[682.5, 20.9], [679.9, 13.5], [683.8, .3], [694.5, -11.9], [735.5, -69.1], [752.9, -78.8], [847.8, -80.3], [850.3, -63.3], [826.4, -18], [780.6, -15.7], [775.1, -12.5], [748.6, 24.8]]);
  const Z = 15, ZL = 4.6;

  /* ---------- Alter Tower ---------- */
  const tower = K => {
    const [x, y] = P([646.7, 9.6]), G = (prof, cls, n = 5) => lathe(K, x, y, prof, cls) + round(K, x, y, prof, n, .1);
    let s = G([[0, 2.9], [30, 2.9]], 'kc fr') + G([[29, 3.4], [31, 8.6], [36.4, 9.6]], 'pl fr') + lathe(K, x, y, [[36.4, 9.6], [36.9, 9.4]], 'kc tp');
    const ring = (z0, z1, r, n) => { let w = ''; for (let i = 0; i < n; i++) { const a = i / n * 2 * Math.PI, b = (i + .72) / n * 2 * Math.PI, m = (a + b) / 2; if (K.facing(Math.cos(m), Math.sin(m)) <= .12) continue;
      const q = (t, z) => [x + r * Math.cos(t), y + r * Math.sin(t), z]; w += K.poly([q(a, z0), q(b, z0), q(b, z1), q(a, z1)], 'wn' + (H.rnd() < .7 ? ' hi' : '')); } return wins(w); };
    s += ring(33, 34.8, 9.35, 26);
    s += lathe(K, x, y, [[36.9, 4.6], [42.6, 6]], 'glb') + ring(38, 41.8, 5.6, 18) + lathe(K, x, y, [[42.6, 6.4], [43.6, 6.4]], 'pl fr') + lathe(K, x, y, [[43.6, 6.2], [44.8, 2]], 'sl fr');
    const t = K.P(x, y, 52), b = K.P(x, y, 44.8);
    return s + `<path class="dt" d="M${f2(b[0])} ${f2(b[1])}L${f2(t[0])} ${f2(t[1])}"/><circle class="nav-r" cx="${f2(t[0])}" cy="${f2(t[1])}" r=".8"/>`;
  };

  /* ---------- Parkhaus P1 mit Solardach und Wendelrampen ---------- */
  const deck = z => (len, h) => { let s = ''; for (let k = 0; k < 5; k++) { const y = 2.2 + k * 3; if (y + 1.5 > h) break; s += `<rect class="tmd" x=".4" y="${f2(y)}" width="${f2(Math.max(.1, len - .8))}" height="1.5"/>`; for (let u = 2 + (k % 2) * 3; u < len - 2; u += 6.5) s += `<rect class="ltd" x="${f2(u)}" y="${f2(y + .2)}" width="2.4" height=".5"/>`; } return s; };
  const parkhaus = K => {
    let s = prism(K, P1, 0, 16, 'kc', deck(16), 'kc tp') + `<path class="dt" d="${K.path([...inset(P1, .97), inset(P1, .97)[0]].map(a => [...a, 16]))}"/>`;
    const pv = (a, d, L, w) => { const n = [d[1], -d[0]], q = (t, o) => P([a[0] + d[0] * t + n[0] * o, a[1] + d[1] * t + n[1] * o]);      // Modulreihe, leicht aufgeständert
      let g = K.poly([[...q(0, 0), 16.6], [...q(L, 0), 16.6], [...q(L, w), 18], [...q(0, w), 18]], 'pv'), l = ''; for (let t = 4; t < L; t += 4) l += line(K, [[...q(t, 0), 16.6], [...q(t, w), 18]], 'pvl'); return g + l + line(K, [[...q(0, w / 2), 17.3], [...q(L, w / 2), 17.3]], 'pvl'); };
    const d = [.583, -.812]; [[693, 4], [706, 13], [719, 22]].forEach(a => { s += pv([a[0] + 6, a[1] - 6], d, 56, -9.5); });
    [[768, -29, 60], [768, -47, 68], [768, -65, 74]].forEach(([e, n, L]) => { s += pv([e, n], [1, 0], L, -10); });
    [[686, 7, 7.4], [846, -73, 9.6]].forEach(([e, n, r]) => { const [x, y] = P([e, n]); s += lathe(K, x, y, [[0, r], [18.5, r]], 'glb', 0) + round(K, x, y, [[0, r], [18.5, r]], 5, .09);
      let w = ''; for (let z = 3; z < 17; z += 3) { const pt = []; for (let i = 0; i <= 40; i++) { const a = i / 40 * 2 * Math.PI; if (K.facing(Math.cos(a), Math.sin(a)) > 0) pt.push(i); }
        const seq = pt.length ? (() => { const g = pt.findIndex((v, i) => i && v - pt[i - 1] > 1); return g > 0 ? [...pt.slice(g), ...pt.slice(0, g)] : pt; })() : []; w += `<path class="ramp" d="${K.path(seq.map(i => [x + r * Math.cos(i / 40 * 2 * Math.PI), y + r * Math.sin(i / 40 * 2 * Math.PI), z]))}"/>`; }
      s += w + lathe(K, x, y, [[18.5, r + .4], [19.1, r + .4]], 'pl tp'); });
    return s;
  };

  /* ---------- Flugzeug: Nase bei (e, n), Richtung der Nase (de, dn) ---------- */
  const plane = (K, [e, n], [de, dn], fin = 'a', L = 38) => {
    const q = Math.hypot(de, dn), ux = de / q, uy = -dn / q, [x0, y0] = P([e, n]), k = L / 38, at = (s, o, z) => [x0 - (ux * s - -uy * o * 0 - 0) * k - uy * o * k, y0 - uy * s * k + ux * o * k, z * k];
    const disc = (s, o, z, r) => { const a = []; for (let i = 0; i < 16; i++) { const t = i / 16 * 2 * Math.PI; a.push(K.P(...at(s, o + r * Math.cos(t), z + r * Math.sin(t)))); } return a; };
    const hullP = pts => 'M' + H.hull(pts).map(p => p.map(f2).join(' ')).join('L') + 'Z';
    const body = R => R.slice(1).map((r, i) => hullP([...disc(...R[i]), ...disc(...r)])).join('');
    const F = [[0, 0, 3.3, .25], [1.2, 0, 3.4, 1.05], [4.2, 0, 3.7, 1.95], [25, 0, 3.7, 1.98], [32, 0, 4.2, 1.35], [38, 0, 4.9, .35]], low = F.map(([s, o, z, r]) => [s, o, z - r * .42, r * .72]);
    const side = g => { const pt = (s, o, z) => at(s, g * o, z), c = hullP([...disc(12.2, g * 5.7, 1.9, 1.15), ...disc(16.4, g * 5.7, 2.1, .85)]);
      return { wing: K.poly([pt(12.6, 1.5, 3), pt(20.4, 1.5, 3), pt(24.2, 17, 4.3), pt(22.6, 17.4, 4.3)], 'pln w') + `<path class="pln e" d="${c}"/>` + (() => { const a = K.P(...pt(23.2, 17.4, 4.5)); return `<circle class="${g > 0 ? 'nav-g' : 'nav-r'}" cx="${f2(a[0])}" cy="${f2(a[1])}" r=".55"/>`; })(),
        tail: K.poly([pt(33, .6, 4.9), pt(36.6, .5, 5), pt(38.4, 6.4, 5.4), pt(36.9, 6.6, 5.4)], 'pln w') }; };
    const near = K.facing(-uy, ux) > 0 ? 1 : -1, a = side(near), b = side(-near);       // o > 0 = links/rechts quer zur Achse
    const sh = K.poly([at(1, 0, 0), at(13, 1.6, 0), at(23, 17, 0), at(24.5, 17, 0), at(21, 1.8, 0), at(38, .6, 0), at(38, -.6, 0), at(21, -1.8, 0), at(24.5, -17, 0), at(23, -17, 0), at(13, -1.6, 0)], 'plsh');
    const wl = []; for (let s = 5; s < 30; s += 1.25) wl.push(K.P(...at(s, near * 1.86, 4.5)));
    const cock = K.poly([at(1.5, near * .15, 4.5), at(1.7, near * 1.05, 4.1), at(3.1, near * 1.5, 4.4), at(2.7, near * .3, 5.2)], 'plw');
    return sh + b.wing + b.tail + `<path class="pln" d="${body(F)}"/><path class="pln e" d="${body(low)}"/>` + `<path class="pln" d="${body(F.map(([s, o, z, r]) => [s, o, z + r * .25, r * .74]))}"/>` + cock
      + `<path class="plp" d="${wl.map(p => `M${f2(p[0])} ${f2(p[1])}h.01`).join('')}"/>` + a.wing + a.tail + K.poly([at(30.6, 0, 5.3), at(36.6, 0, 5.1), at(38.9, 0, 12.2), at(36.7, 0, 12.2)], 'fin-' + fin);
  };

  /* ---------- Fluggastbrücken (von der Fassade zum Flugzeug) ---------- */
  const bridge = (K, a, b) => { const p = P(a), q = P(b), L = Math.hypot(q[0] - p[0], q[1] - p[1]), t = k => [p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k], m = t(.82);
    return obox(K, [m[0] - .9, m[1]], [m[0] + .9, m[1]], 1.8, 0, 3.6, 'kc') + obox(K, p, q, 3, 3.6, 6.6, 'pl', (len, h) => len < 5 ? '' : wins(`<rect class="wn" data-f="1" x="1.4" y=".7" width="${f2(len - 2.8)}" height="1.2"/>`)) + obox(K, t(1 - 4.4 / L), t(1 + 1 / L), 4.4, 3.3, 7.2, 'kc'); };
  const BA = [[[605, -46], [582, -47]], [[594, -84], [570, -84]], [[574, -124], [553, -121]]], BA2 = [[[589, -139], [574, -153]], [[668, -131], [661, -163]]];
  const BB = [[[741, -173], [716, -198]], [[761, -210], [747, -236]], [[781, -243], [774, -270]], [[803, -243], [809, -270]], [[826, -205], [842, -231]], [[846, -174], [864, -199]]];
  const BC2 = [[[979, -180], [955, -196]], [[995, -211], [979, -233]], [[1013, -246], [1002, -272]], [[1029, -254], [1030, -282]], [[1053, -254], [1066, -278]], [[1073, -221], [1093, -241]], [[1093, -190], [1115, -209]], [[1108, -165], [1133, -172]]];

  const mast = (K, [e, n], hh = 24) => { const [x, y] = P([e, n]), b = K.P(x, y, 0), t = K.P(x, y, hh), g = K.P(x, y, 0);
    return [1, .85, .7, .55, .4, .25].map(q => `<ellipse class="lamp-w" cx="${f2(g[0])}" cy="${f2(g[1])}" rx="${f2(26 * q)}" ry="${f2(15 * q)}"/>`).join('') + `<path class="pole" d="M${f2(b[0])} ${f2(b[1])}L${f2(t[0])} ${f2(t[1])}"/><path class="spot" d="M${f2(t[0] - 1.6)} ${f2(t[1] - .5)}h3.2v1h-3.2Z"/>`; };
  const van = (K, [e, n], [de, dn], L = 8, mat = 'pl') => { const q = Math.hypot(de, dn), a = P([e, n]), b = P([e + de / q * L, n + dn / q * L]); return obox(K, a, b, 2.5, .5, 3, mat, (len, h) => len > 4 ? wins(`<rect class="wn" data-f="0" x=".5" y=".5" width="${f2(len - 1)}" height=".9"/>`) : ''); };

  /* ---------- Reihenfolge von hinten (Nordwest) nach vorn (Südost) ---------- */
  add({ id: 'land', fp: [-280, -170, 270, 0], draw: K => {
    let s = tower(K);
    s += plane(K, [579, -52], [1, .12], 'b') + BA.map(b => bridge(K, ...b)).join('');
    s += prism(K, A, 0, Z, 'tm', facade(0, ZL, Z), 'rf') + roofLines(K, A, Z) + obox(K, P([622, -55]), P([664, -112]), 5, Z, Z + 2.8, 'kc') + sky(K, P([625, -98]), .95, Z, 4, 2);
    return s;
  } });
  add({ id: 'mitte', fp: [-170, -165, 10, 40], above: 'land', draw: K => {
    let s = parkhaus(K);
    // Vorfahrt B (Parkdeck) und Airport Plaza mit hellem Dach
    s += prism(K, PP([[838.6, -150.5], [760.5, -147], [752.3, -85], [840.5, -88]]), 0, 6, 'kc', deck(6), 'kc tp');
    s += prism(K, PLAZA, 0, 10, 'pl', (len, h) => { let w = ''; for (let u = 1; u < len - 3; u += 3.4) w += `<rect class="wn${lit()}" data-f="1" x="${f2(u)}" y="1.8" width="2.8" height="5.6"/>`; return wins(w); }, 'pl tp') + sky(K, P([722, -106]), -.5, 10, 4, 3, 5, 4);
    s += prism(K, AB, 0, 13, 'tm', facade(0, ZL, 13), 'rf') + roofLines(K, AB, 13) + obox(K, P([688, -124]), P([738, -152]), 6, 13, 15.6, 'kc');
    return s;
  } });
  add({ id: 'suedA', fp: [-280, -20, -170, 45], above: 'mitte', draw: K => BA2.map(b => bridge(K, ...b)).join('') + plane(K, [656, -167], [.42, 1], 'r') + van(K, [628, -146], [1, -.1], 12, 'kc') + van(K, [612, -145], [1, -.1], 7) });
  add({ id: 'ost', fp: [0, -60, 290, 40], above: 'suedA', draw: K => {
    // Hochstraße, Parkdeck C
    let s = '';
    [858, 890, 922, 954].forEach(e => { s += obox(K, P([e, -99]), P([e + 1.6, -99]), 7, 0, 5, 'kc'); });
    s += obox(K, P([840, -98.5]), P([975, -104]), 10, 5, 6.4, 'kc');
    s += prism(K, PP([[1107.4, -101.9], [1106.2, -139.9], [974.7, -133.7], [974.8, -95.7]]), 0, 6, 'kc', deck(6), 'kc tp');
    s += prism(K, BC, 0, 10, 'tm', facade(0, 3.6, 10), 'rf') + roofLines(K, PP([[848, -160], [850, -168], [968, -172], [957, -150], [964, -136], [952, -127], [929, -163]]), 10);
    s += obox(K, P([866, -164.5]), P([916, -166.5]), 5, 10, 12.4, 'kc');
    return s;
  } });
  add({ id: 'B', fp: [-105, 12, 3, 107], above: 'ost', draw: K => prism(K, B, 0, Z, 'tm', facade(0, ZL, Z), 'rf') + roofLines(K, B, Z) + obox(K, P([768, -162]), P([832, -166]), 5, Z, Z + 2.8, 'kc') + sky(K, P([794, -196]), .02, Z, 4, 3)
    + plane(K, [712, -203], [.75, .75], 'c') + BB.slice(0, 3).map(b => bridge(K, ...b)).join('') + BB.slice(3).map(b => bridge(K, ...b)).join('') + plane(K, [845, -236], [-.5, 1], 'd') + van(K, [858, -181], [1, -.05], 11) + van(K, [876, -182], [1, -.05], 11) });
  add({ id: 'C', fp: [117, -4, 270, 118], above: 'B', draw: K => prism(K, Cc, 0, Z, 'tm', facade(0, ZL, Z), 'rf') + roofLines(K, Cc, Z) + obox(K, P([992, -160]), P([1092, -165]), 9, Z, Z + 3, 'kc') + sky(K, P([1036, -196]), .04, Z, 5, 3)
    + BC2.slice(0, 2).map(b => bridge(K, ...b)).join('') + plane(K, [976, -238], [.6, .9], 'b') + BC2.slice(2).map(b => bridge(K, ...b)).join('') + plane(K, [1069, -283], [-.42, 1], 'a') + plane(K, [1119, -212], [-.85, .75], 'r') });
  add({ id: 'licht', fp: [-290, 118, 290, 170], above: 'C', draw: K => [[668, -196], [884, -200], [1140, -230]].map(p => mast(K, p)).join('') });

  // Vorfeld mit Einrolllinien
  const ground = K => {
    const G = PP([[515, 5], [600, 30], [640, -30], [690, 40], [860, -10], [900, -80], [1120, -90], [1150, -130], [1185, -170], [1185, -330], [560, -330], [515, -260]]);
    let s = `<path class="apron ns" d="${K.path(G.map(p => [...p, 0]))}Z"/>`;
    const L = [[[579, -52], [538, -57], [530, -110], [545, -290]], [[656, -167], [635, -218], [640, -290]], [[712, -203], [684, -232], [690, -290]], [[845, -236], [866, -276], [872, -290]], [[976, -238], [948, -280], [946, -290]], [[1069, -283], [1086, -322]], [[1119, -212], [1158, -247], [1165, -290]], [[530, -290], [1180, -300]]];
    L.forEach(l => { const p = PP(l).map(q => [...q, 0]), r = p.map(q => K.P(...q)); let d = `M${f2(r[0][0])} ${f2(r[0][1])}`; for (let i = 1; i < r.length - 1; i++) { const m = [(r[i][0] + r[i + 1][0]) / 2, (r[i][1] + r[i + 1][1]) / 2]; d += `Q${f2(r[i][0])} ${f2(r[i][1])} ${f2(i === r.length - 2 ? r[i + 1][0] : m[0])} ${f2(i === r.length - 2 ? r[i + 1][1] : m[1])}`; } if (r.length === 2) d += `L${f2(r[1][0])} ${f2(r[1][1])}`; s += `<path class="stl" d="${d}"/>`; });
    return s;
  };
  const [tx, ty] = P([794, -196]);
  return { mods: M, ground, lc: [0, 0], z0: 0, top: [tx, ty, 18], pin: [tx, ty, 34], label: 'Flughafen Hannover', h: 52, len: 525.3 };
});
