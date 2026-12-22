/* Kreuzkirche (Schloss- und Stadtkirche St. Crucis, Hannover) – Modul v2, nach Google-Earth-Ansichten (Blick 331°, 61°, 241°) und OSM-Umriss w29348078.
   Lokal: x Ost (Längsachse), y Süd, z Höhe, Gelände z = 1. Gesamtlänge 46 m.
   Westturm aus hellem Bruchstein (≈ 9,6 × 11,6 m) mit Kupferzwickeln und achteckigem Glockengeschoss, darüber der barocke Kupferhelm: Glocke, Laterne, schlanke Spitze.
   Helles Schiff mit Strebepfeilern und roter Dachhaube, polygonaler Chorschluss, Anbau im Nordosten. Höhen aus den Ansichten geschätzt. */
ISO.landmark('kreuzkirche', H => {
  const { f2, hl, vl, winG, wins, roofPlane, garch, setSeed, rnd } = H;
  const Z0 = 1, M = [], add = m => (M.push(m), m);
  const TX = 9.6, TY0 = 0, TY1 = 11.6;                    // Turm
  const NX = 38.5, NY0 = -.7, NY1 = 12.6, NC = (NY0 + NY1) / 2, EAVE = 10.5, RIDGE = 21;   // Schiff
  const TC = [TX / 2, (TY0 + TY1) / 2];
  // Bruchstein: kurze, unregelmäßige Lagerfugen (ein Pfad)
  const rubble = (len, h, n = 1) => { let d = ''; setSeed(23); for (let y = 1; y < h - .4; y += 1.05) { let x = rnd() * 2; while (x < len - .6) { const l = .5 + rnd() * 1.1; if (rnd() < .5 * n) d += `M${f2(x)} ${f2(y)}h${f2(Math.min(l, len - x - .1))}`; x += l + .3 + rnd() * 1.2; } } return `<path class="dt" opacity=".45" d="${d}"/>`; };
  // achteckiger Körper aus einzelnen Flächen (klare Licht-/Schattenkanten)
  const oct = (K, prof, mat, deco) => {
    let s = '';
    for (let j = 0; j < prof.length - 1; j++) {
      const [z0, r0] = prof[j], [z1, r1] = prof[j + 1], fs = [];
      for (let i = 0; i < 8; i++) {
        const a0 = Math.PI * (i / 4 - .125), a1 = a0 + Math.PI / 4, p = (r, a, z) => [TC[0] + r * Math.cos(a), TC[1] + r * Math.sin(a), Z0 + z];
        fs.push([K.facing(Math.cos((a0 + a1) / 2), Math.sin((a0 + a1) / 2)), p(r0, a1, z0), p(r0, a0, z0), p(r1, a0, z1), p(r1, a1, z1), i]);
      }
      fs.sort((a, b) => a[0] - b[0]).forEach(([v, a, b, c, d, i]) => {
        if (Math.abs(r0 - r1) < .01) { if (v > .01) s += K.wall([a[0], a[1]], [b[0], b[1]], Z0 + z0, Z0 + z1, mat, deco && deco[j]); }
        else s += K.face([a, b, c, d], mat);
      });
    }
    return s;
  };
  /* ---------- Turm ---------- */
  add({ id: 'kkTower', o: .5, fp: [0, TY0, TX, TY1], draw: K => {
    const HS = 24, edge = (len, h) => { let q = ''; for (let y = .4; y < h - .4; y += 1.3) { const w = (Math.round(y / 1.3) % 2) ? 1.2 : .75; q += `<path class="dt" d="M0 ${f2(y)}H${f2(w)}V${f2(y + 1.3)}M${f2(len)} ${f2(y)}H${f2(len - w)}V${f2(y + 1.3)}"/>`; } return q; };
    const west = door => (len, h) => rubble(len, h) + edge(len, h) + hl(0, len, h - 8.2) + hl(0, len, h - 8.5) + hl(0, len, h - 1)
      + wins(winG(len / 2 - .8, 9.4, 1.6, 4.2, 2) + `<rect class="wn dim" data-f="3" x="${f2(len / 2 - .35)}" y="4" width=".7" height="1.7"/>`
      + (door ? `<path class="wn dim" data-f="0" d="${garch(len / 2 - 1.3, h - 4.8, 2.6, 4.8)}"/>` : '')) + (door ? `<path class="dt" d="${garch(len / 2 - 1.8, h - 5.5, 3.6, 5.5)}"/>` : '');
    let s = K.box(0, TY0, Z0, TX, TY1, HS, 'rs', { S: west(false), E: west(false), W: west(true), N: west(false) });
    // Glockengeschoss: Achteck aus Stein, an den vier Ecken Kupferzwickel
    const R = 5.45, bell = (len, h) => rubble(len, h, .6) + hl(0, len, .5) + `<path class="lv" d="${garch(len / 2 - .75, 1.5, 1.5, 3.6)}"/><path class="dt" d="M${f2(len / 2)} 1.7V5.1M${f2(len / 2 - .7)} 3h1.4M${f2(len / 2 - .7)} 3.9h1.4"/>`;
    const c = Math.cos(Math.PI / 8) * R, t = Math.sin(Math.PI / 8) * R, [cx, cy] = TC;
    [[0, TY0, -1, -1], [TX, TY0, 1, -1], [0, TY1, -1, 1], [TX, TY1, 1, 1]].sort((a, b) => K.facing(a[2], a[3]) - K.facing(b[2], b[3])).forEach(([x, y, sx, sy], i) => {
      const a = [cx + sx * c, cy + sy * t, Z0 + HS + 4.6], b = [cx + sx * t, cy + sy * c, Z0 + HS + 4.6], e = [x, y, Z0 + HS], ax = [cx + sx * c, y, Z0 + HS], mid = [cx + sx * (c + t) / 2, cy + sy * (c + t) / 2, Z0 + HS + 4.6];
      if (i === 3) s += '§';                                                                  // Zwickel vorn erst nach dem Achteck
      s += K.face([e, [cx + sx * c, cy - sy * 0 + sy * t, Z0 + HS], mid], 'cu') + K.face([e, [cx + sx * t, cy + sy * c, Z0 + HS], mid], 'cu');
    });
    const [back, front] = s.split('§');
    s = back + oct(K, [[HS, R], [HS + 6, R]], 'rs', [bell]) + front;
    // Kupferhelm: Traufe, geschwungene Glocke, Laterne, schlanke Spitze
    const z = HS + 6;
    s += oct(K, [[z, R + .55], [z + .9, R + .2], [z + 3, 4.3], [z + 5.4, 2.9]], 'cu');
    s += oct(K, [[z + 5.4, 3.2], [z + 5.9, 2.6]], 'cu') + oct(K, [[z + 5.9, 2.25], [z + 9.2, 2.25]], 'cu', [(len, h) => wins(`<path class="wn hi" data-f="4" d="${garch(len / 2 - .5, .5, 1, h - .8)}"/>`)]);
    s += oct(K, [[z + 9.2, 3], [z + 9.8, 2.75], [z + 12.2, 1.85], [z + 17, 1.15], [z + 26.4, .12]], 'cu');
    s += H.lathe(K, cx, cy, [[Z0 + z + 26.2, .1], [Z0 + z + 26.6, .42], [Z0 + z + 27, .1]], 'cu', 0) + `<path class="dt cu-d" d="${K.path([[cx, cy, Z0 + z + 27], [cx, cy, Z0 + z + 29.4]])}${K.path([[cx, cy - .7, Z0 + z + 28.5], [cx, cy + .7, Z0 + z + 28.5]])}"/>`;
    return s;
  } });
  /* ---------- Schiff mit Chor ---------- */
  const AP = [[NX, NY1], [NX + 4.6, NY1 - 2.4], [NX + 6.6, NC + 2.6], [NX + 6.6, NC - 2.6], [NX + 4.6, NY0 + 2.4], [NX, NY0]];
  const bayW = (len, h) => { let q = rubble(len, h, .5) + hl(0, len, .45) + hl(0, len, h - 1.1), w = ''; const n = 6, st = (len - 1) / n;
    for (let i = 0; i < n; i++) { const u = .6 + (i + .5) * st; w += winG(u - 1, 2, 2, h - 4.2, 1, i % 4 === 3 ? ' dim' : ' '); q += `<path class="dt" d="${garch(u - 1.3, 1.7, 2.6, h - 3.7)}"/>`; }
    return q + wins(w); };
  add({ id: 'kkNave', o: .2, fp: [TX, NY0, NX + 7, NY1], draw: K => {
    const Z = Z0 + EAVE, apse = [];
    let s = K.wall([NX, NY0], [TX, NY0], Z0, Z, 'pl', bayW) + K.wall([TX, NY1], [NX, NY1], Z0, Z, 'pl', bayW);
    for (let i = 0; i < 5; i++) apse.push(K.wall(AP[i], AP[i + 1], Z0, Z, 'pl', (len, h) => rubble(len, h, .5) + hl(0, len, .45) + hl(0, len, h - 1.1) + wins(winG(len / 2 - .9, 2, 1.8, h - 4.2, 1, ' hi'))));
    s += K.facing(0, 1) > 0 ? apse.reverse().join('') : apse.join('');
    // Strebepfeiler
    const st = (NX - TX - 1) / 6, but = (x, y, sy) => { const y0 = sy > 0 ? NY1 : NY0 - 1.1; return K.box(x - .45, y0, Z0, .9, 1.1, EAVE - 2.6, 'pl', {}, false) + K.face([[x - .45, y0 + (sy > 0 ? 1.1 : 0), Z0 + EAVE - 2.6], [x + .45, y0 + (sy > 0 ? 1.1 : 0), Z0 + EAVE - 2.6], [x + .45, y0 + (sy > 0 ? 0 : 1.1), Z0 + EAVE - 1.2], [x - .45, y0 + (sy > 0 ? 0 : 1.1), Z0 + EAVE - 1.2]], 'tl'); };
    const xs = []; for (let i = 1; i <= 6; i++) xs.push(TX + .6 + i * st);
    if (K.view[0] < 0) xs.reverse();
    if (K.facing(0, 1) > 0) xs.forEach(x => { s += but(x, NY1, 1); }); else xs.forEach(x => { s += but(x, NY0, -1); });
    // Dach: steiler Sattel, zum Chor abgewalmt
    const o = .45, E = [NX - 1.2, NC, Z0 + RIDGE], G = AP.map(([x, y]) => [x + (x > NX ? o : 0), y + (y > NC ? o : -o), Z]);
    s += roofPlane(K, [[NX, NY0 - o, Z], [TX, NY0 - o, Z], [TX, NC, Z0 + RIDGE], E]);
    s += K.wall([TX, NY0], [TX, NY1], Z, Z + .01, 'pl', len => `<path class="pl fr" d="M0 0L${f2(len / 2)} ${f2(EAVE - RIDGE)}L${f2(len)} 0Z"/>`);
    const hips = []; for (let i = 0; i < 5; i++) hips.push(K.face([G[i], G[i + 1], E], 'tl'));
    s += (K.facing(0, 1) > 0 ? hips.reverse() : hips).join('');
    s += roofPlane(K, [[TX, NY1 + o, Z], [NX, NY1 + o, Z], E, [TX, NC, Z0 + RIDGE]]);
    // zwei kleine Gauben
    [17, 28].forEach(x => { const t = .3, y = (NY1 + o) + (NC - NY1 - o) * t, zz = Z + (Z0 + RIDGE - Z) * t; if (K.facing(0, 1) > 0) s += K.box(x, y - 1, zz, 1.3, 1, .9, 'tl', { S: (l, h) => wins(`<rect class="wn dim" data-f="3" x=".3" y=".2" width="${f2(l - .6)}" height="${f2(h - .3)}"/>`) }, true); });
    return s;
  } });
  /* ---------- Anbau im Nordosten ---------- */
  add({ id: 'kkAnnex', o: .2, fp: [27, NY0 - 6.5, 42, NY0], parent: 'kkNave', side: 'N', draw: K => {
    const f = (len, h) => { let w = ''; for (let u = 1.6; u < len - 1.6; u += 3.2) w += winG(u - .1, 1.4, 1.4, 3, 0); return hl(0, len, .4) + wins(w); };
    return K.box(27, NY0 - 6.5, Z0, 15, 6.5, 6.4, 'pl', { N: f, E: f, W: f }, false) + K.face([[42.3, NY0 - 6.8, Z0 + 6.4], [26.7, NY0 - 6.8, Z0 + 6.4], [26.7, NY0, Z0 + 9.6], [42.3, NY0, Z0 + 9.6]], 'tl')
      + K.face([[42, NY0 - 6.5, Z0 + 6.4], [42, NY0, Z0 + 6.4], [42, NY0, Z0 + 9.6]], 'pl') + K.face([[27, NY0 - 6.5, Z0 + 6.4], [27, NY0, Z0 + 6.4], [27, NY0, Z0 + 9.6]], 'pl');
  } });
  return { mods: M, lc: [23, 5.9], z0: 0, top: [TC[0], TC[1], 60], pin: [TC[0], TC[1], 63], label: 'Kreuzkirche', h: 59, len: 46 };
});
