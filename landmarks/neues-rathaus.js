/* Neues Rathaus Hannover (1901–1913) — Modul für die Karte. Lokal: x Ost (0…130), y Süd (0 Nordflügel … 66 Südflügel), z Höhe; Gelände z = 3. */
ISO.landmark('neuesRathaus', H => {
  const { f2, rnd, vari, arch, hl, vl, winR, winA, wins, gable, lathe, hip, saddle, roofPlane } = H;
  const Z0 = 3, EA = 25, RG = EA + 10;
  /* Grundriss nach dem OSM-Umriss (r313173), lokal: Körper x 1,5…128, y 0…62; Höfe x 12,7…34,4 und 95,3…117,4, y 12,2…50,3 */
  const X0 = 1.5, X1 = 128, YN = 12.2, YS = 50.3, YB = 62, CW0 = 12.7, CW1 = 34.4, CE0 = 95.3, CE1 = 117.4;
  const DC = [65, 35];
  /* ---------- Fassaden (Wandkoordinaten: u nach rechts, v nach unten ab Traufe) ---------- */
  function facadeMain(len, h, step = 4.3) {
    let s = hl(0, len, .6) + hl(0, len, 1.3) + hl(0, len, 7.1) + hl(0, len, 14.5) + hl(0, len, 15.1);
    for (let v = 16.5; v < h; v += 1.4) s += hl(0, len, v);
    let w = '';
    const n = Math.max(1, Math.floor((len - 2) / step)), off = (len - n * step) / 2 + step / 2;
    for (let i = 0; i < n; i++) {
      const u = off + i * step;
      w += winR(u - 1.1, 2.3, 2.2, 3.7, 2) + winA(u - 1.25, 8.2, 2.5, 5.6, 1) + winA(u - 1.1, 16.4, 2.2, 4.6, 0);
      if (i < n - 1) s += vl(u + step / 2, 1.3, 14.5) + vl(u + step / 2 + .5, 1.3, 14.5);
    }
    return s + wins(w);
  }
  function facadeCourt(len, h) {
    let s = hl(0, len, .7) + hl(0, len, 7.2) + hl(0, len, 14.6), w = '';
    for (let u = 3; u < len - 1; u += 4.2) w += winR(u - 1, 2.6, 2, 3.4, 2) + winR(u - 1, 8.8, 2, 4.4, 1) + winR(u - 1, 16, 2, 4, 0);
    return s + wins(w);
  }
  const facadeFn = (step) => (len, h) => facadeMain(len, h, step);

  // Giebeldach mit Kehlen: First läuft vom Giebel zurück bis in die Hauptdachfläche (keine offenen Rückseiten)
  function valley(K, L, R, dir, out, ze, zr) {
    const m = [(L[0] + R[0]) / 2, (L[1] + R[1]) / 2], back = out + (zr - ze) / (RG - EA) * 6.1, at = (p, d) => [p[0] + dir[0] * d, p[1] + dir[1] * d], mb = at(m, back), Le = at(L, out), Re = at(R, out);
    return K.face([[...L, ze], [...Le, ze], [...mb, zr], [...m, zr]], 'tl') + K.face([[...m, zr], [...mb, zr], [...Re, ze], [...R, ze]], 'tl');
  }
  /* ---------- Baugruppen ----------
     Jede Gruppe: fp = Grundriss zum Sortieren [x0,y0,x1,y1], draw(K), optional parent + side (Anbau an Seite S/N/E/W) oder above (steht darauf) */
  const M = [];
  const add = m => (M.push(m), m);
  const N_ = { S: [0, 1], N: [0, -1], E: [1, 0], W: [-1, 0] };

  // Flügel
  add({ id: 'north', fp: [X0, 0, X1, YN], draw: K => K.box(X0, 0, Z0, X1 - X0, YN, EA - Z0, 'st', { N: facadeFn(4.3), S: facadeCourt, E: facadeFn(4.3), W: facadeFn(4.3) })
      + hip(K, X0, 0, X1, YN, EA, RG) + roofGables(K, 'N') });
  add({ id: 'south', fp: [X0, YS, X1, YB], draw: K => K.box(X0, YS, Z0, X1 - X0, YB - YS, EA - Z0, 'st', { S: facadeFn(4.3), N: facadeCourt, E: facadeFn(4.3), W: facadeFn(4.3) })
      + hip(K, X0, YS, X1, YB, EA, RG) + roofGables(K, 'S') });
  add({ id: 'west', fp: [X0, YN, CW0, YS], draw: K => K.box(X0, YN, Z0, CW0 - X0, YS - YN, EA - Z0, 'st', { W: facadeFn(4.3), E: facadeCourt }) + hip(K, X0, YN - 3, CW0, YS + 3, EA, RG) });
  add({ id: 'east', fp: [CE1, YN, X1, YS], draw: K => K.box(CE1, YN, Z0, X1 - CE1, YS - YN, EA - Z0, 'st', { E: facadeFn(4.3), W: facadeCourt }) + hip(K, CE1, YN - 3, X1, YS + 3, EA, RG) });
  add({ id: 'center', fp: [CW1, YN, CE0, YS], draw: K => K.box(CW1, YN, Z0, CE0 - CW1, YS - YN, EA - Z0, 'st', { E: facadeCourt, W: facadeCourt }) + mansard(K, CW1, YN, CE0, YS, EA, EA + 8, 7) + glassRoof(K) });
  // Mansarddach: steile rote Flanken, oben flaches Schieferdeck (um den Kuppelturm)
  function mansard(K, x0, y0, x1, y1, ze, zt, ins) {
    const a = [x0, y0, ze], b = [x1, y0, ze], c = [x1, y1, ze], d = [x0, y1, ze];
    const a2 = [x0 + ins, y0 + ins, zt], b2 = [x1 - ins, y0 + ins, zt], c2 = [x1 - ins, y1 - ins, zt], d2 = [x0 + ins, y1 - ins, zt];
    return roofPlane(K, [a, b, b2, a2]) + roofPlane(K, [b, c, c2, b2]) + roofPlane(K, [c, d, d2, c2]) + roofPlane(K, [d, a, a2, d2]) + K.face([a2, b2, c2, d2], 'sl');
  }
  // Glasdach neben dem Kuppelfuß (Ostseite)
  function glassRoof(K) {
    const x = 78, y = 25, w = 8, d = 8, z = EA + 8;
    const a = [x, y, z], b = [x + w, y, z], c = [x + w, y + d, z], e = [x, y + d, z], t = [x + w / 2, y + d / 2, z + 4];
    return K.box(x, y, z, w, d, 1.2, 'glb', {}, false) + K.face([[x, y, z + 1.2], [x + w, y, z + 1.2], t], 'glb') + K.face([[x + w, y, z + 1.2], [x + w, y + d, z + 1.2], t], 'glb') + K.face([[x + w, y + d, z + 1.2], [x, y + d, z + 1.2], t], 'glb') + K.face([[x, y + d, z + 1.2], [x, y, z + 1.2], t], 'glb');
  }

  // Zwerchhäuser mit Volutengiebeln auf den Dächern (Süd- und Nordseite)
  function roofGables(K, side) {
    const xs = side === 'S' ? [31, 85] : [20, 34, 92, 106];
    let s = '';
    xs.forEach(x => {
      const w = 12, yF = side === 'S' ? YB : 0, back = side === 'S' ? [0, -5.5] : [0, 5.5];
      const L = side === 'S' ? [x, yF] : [x + w, yF], R = side === 'S' ? [x + w, yF] : [x, yF];
      if (!K.wallVisible(L, R)) return;
      s += valley(K, L, R, side === 'S' ? [0, -1] : [0, 1], 0, EA, EA + 9);
      s += K.wall(L, R, EA, EA + .01, 'st', (len) => gable(len, 12, wins(winA(len / 2 - 2.7, -7, 2.3, 3.8, 3) + winA(len / 2 + .4, -7, 2.3, 3.8, 3)) + `<circle class="dt" cx="${f2(len / 2)}" cy="-9.6" r=".9"/>`));
    });
    // kleine Gauben dazwischen
    const gx = side === 'S' ? [20, 24, 104, 108, 52, 60, 70, 114] : [44, 52, 78, 86];
    gx.forEach(x => {
      const y = side === 'S' ? YB - 5.5 : 2.5;
      s += K.box(x - 1.3, y, EA + 4, 2.6, 3, 3.2, 'st', side === 'S'
        ? { S: () => wins(winR(.5, .6, 1.6, 2.2, 4)) } : { N: () => wins(winR(.5, .6, 1.6, 2.2, 4)) });
      s += saddle(K, side === 'S' ? [x - 1.6, y + 3] : [x + 1.6, y], side === 'S' ? [x + 1.6, y + 3] : [x - 1.6, y], side === 'S' ? [0, -3] : [0, 3], EA + 7.2, EA + 8.8);
    });
    return s;
  }

  // Kuppelturm (Google Earth, Blick 331°): Quadrat mit breit abgeschrägten Ecken, hohe Doppelfenster, Uhren in Giebelrahmen am Kuppelfuß,
  // große Kupferkuppel, darauf zweigeschossige Steinlaterne mit Kupferhaube; Spitze 97,7 m über Gelände
  add({ id: 'dome', fp: [54, 24, 76, 46], above: 'center', draw: K => {
    const [cx, cy] = DC, A = 11.2, CH = 5.6, TZ = 61, ZB = EA - 4;
    const oct = (a, c) => [[-a + c, -a], [a - c, -a], [a, -a + c], [a, a - c], [a - c, a], [-a + c, a], [-a, a - c], [-a, -a + c]].map(([x, y]) => [cx + x, cy + y]);
    // Wände eines Achtecks, hinten zuerst; deco(i): i gerade = Hauptseite
    const prism = (a, c, z0, z1, mat, deco) => { const p = oct(a, c), w = p.map((q, i) => ({ L: p[(i + 1) % 8], R: q, i })); w.sort((u, v) => K.depth((u.L[0] + u.R[0]) / 2, (u.L[1] + u.R[1]) / 2) - K.depth((v.L[0] + v.R[0]) / 2, (v.L[1] + v.R[1]) / 2));
      return w.map(o => K.wall(o.L, o.R, z0, z1, mat, deco && deco(o.i % 2 === 0))).join('') + K.poly(p.map(q => [...q, z1]), mat + ' tp'); };
    const garland = (len, y) => hl(0, len, y) + hl(0, len, y + .5);
    const face = main => (len, h) => {
      let q = hl(0, len, .5) + garland(len, 1.3) + garland(len, 24.6) + vl(.9, 1.8, h) + vl(len - .9, 1.8, h), w = '';
      for (let v = 27; v < h; v += 1.6) q += hl(0, len, v);
      if (main) { [len / 2 - 4.1, len / 2 + .5].forEach(x => { w += winA(x, 9.4, 3.6, 14, 3, ' hi'); q += `<path class="dt" d="M${f2(x - .5)} 23.6V11.2A2.3 2.3 0 0 1 ${f2(x + 4.1)} 11.2V23.6"/>`; }); q += vl(len / 2, 4, 24); }
      else { w += winA(len / 2 - 1.3, 11, 2.6, 5.4, 4) + winA(len / 2 - 1.3, 18, 2.6, 5, 2); q += vl(len / 2 - 2.4, 4, 24) + vl(len / 2 + 2.4, 4, 24) + `<path class="dt" d="M${f2(len / 2 - 2)} 10L${f2(len / 2)} 6.4L${f2(len / 2 + 2)} 10Z"/>`; }
      return q + wins(w); };
    let s = prism(A, CH, ZB, TZ, 'st', face);
    s += prism(A + .6, CH + .2, TZ, TZ + 1.3, 'st', () => l => hl(0, l, .6));
    // Tambour, Kuppel
    const KR = 10.7, KH = 15, z0 = TZ + 1.3;
    s += lathe(K, cx, cy, [[z0, KR + .2], [z0 + 2.6, KR + .2]], 'st fr', 0, []) + H.round(K, cx, cy, [[z0, KR + .2], [z0 + 2.6, KR + .2]], 6, .08);
    const zk = z0 + 2.6, rk = t => KR * Math.pow(1 - Math.pow(t, 2.05), .6) + .2, prof = []; for (let i = 0; i <= 16; i++) { const t = i / 16 * .97; prof.push([zk + KH * t, rk(t)]); }
    s += lathe(K, cx, cy, [[zk - .5, KR + .7], [zk, KR + .7]], 'cu', 0) + lathe(K, cx, cy, prof, 'cu', 0) + H.round(K, cx, cy, prof, 7, .06);
    { let d = ''; for (let i = 0; i < 24; i++) { const a = Math.PI * 2 * (i + .5) / 24; if (K.facing(Math.cos(a), Math.sin(a)) > 0) d += K.path(prof.map(([z, r]) => [cx + r * Math.cos(a), cy + r * Math.sin(a), z])); } s += `<path class="dt cu-d" opacity=".8" d="${d}"/>`; }
    // kleine Gauben in der Kuppel
    let lk = ''; for (let i = 0; i < 12; i++) { const a = Math.PI * 2 * (i + .5) / 12; if (K.facing(Math.cos(a), Math.sin(a)) < .3) continue; const c = K.P(cx + (rk(.36) + .2) * Math.cos(a), cy + (rk(.36) + .2) * Math.sin(a), zk + KH * .36); lk += `<path class="wn" data-f="4" d="M${f2(c[0] - .7)} ${f2(c[1] + 1)}V${f2(c[1] - .3)}A.7 .7 0 0 1 ${f2(c[0] + .7)} ${f2(c[1] - .3)}V${f2(c[1] + 1)}Z"/>`; }
    s += wins(lk);
    // Uhrgiebel vor dem Kuppelfuß auf den vier Hauptseiten
    [[0, -1], [-1, 0], [1, 0], [0, 1]].forEach(([nx, ny]) => { const tx = ny, ty = -nx, h = 4.4, o = A + .3, L = [cx + nx * o - tx * h, cy + ny * o - ty * h], R = [cx + nx * o + tx * h, cy + ny * o + ty * h];
      const [l, r] = (-(R[1] - L[1]) * nx + (R[0] - L[0]) * ny) > 0 ? [L, R] : [R, L];
      s += K.wall(l, r, TZ + 1.3, TZ + 9.6, 'st', (len, hh) => hl(0, len, hh - .5) + H.clockSVG(len / 2, 4.4, 2.9) + `<path class="st fr" d="M-.4 0C.8 -.3 1.2 -1.4 ${f2(len / 2)} -3.4C${f2(len - 1.2)} -1.4 ${f2(len - .8)} -.3 ${f2(len + .4)} 0Z"/>`); });
    // Pfeiler mit Figuren auf den Schrägen
    [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => { if (K.facing(a, b) < -.5) return; const x = cx + a * (A - CH / 2 + .3), y = cy + b * (A - CH / 2 + .3); s += lathe(K, x, y, [[TZ + 1.3, 1.1], [TZ + 3.4, 1.1], [TZ + 3.6, .9], [TZ + 5, .7], [TZ + 6.4, .45], [TZ + 6.9, .1]], 'st fr', 0, [1]); });
    // Laterne: zwei Steingeschosse (unten beleuchtet), Kupferhaube, Knauf und Spitze
    const LZ = zk + KH * .97 - .2;
    s += lathe(K, cx, cy, [[LZ - .4, 4.2], [LZ + .5, 4.2]], 'st fr', 0);
    s += `<g class="lant-h" filter="url(#bloom)">${lathe(K, cx, cy, [[LZ + .5, 4.4], [LZ + 6.2, 4.4]], '')}</g>` + lathe(K, cx, cy, [[LZ + .5, 3.1], [LZ + 6, 3.1]], 'lant', 6);
    let ps = ''; for (let i = 0; i < 8; i++) { const a = Math.PI * 2 * (i + .5) / 8; if (K.facing(Math.cos(a), Math.sin(a)) > .1) ps += lathe(K, cx + 3.1 * Math.cos(a), cy + 3.1 * Math.sin(a), [[LZ + .5, .42], [LZ + 6, .42]], 'st fr', 0); }
    s += ps + lathe(K, cx, cy, [[LZ + 6, 3.9], [LZ + 6.8, 3.9], [LZ + 7.4, 2.6]], 'st fr', 0, [1]) + lathe(K, cx, cy, [[LZ + 7.4, 2.1], [LZ + 10.4, 2.1]], 'lant', 5) + lathe(K, cx, cy, [[LZ + 10.4, 2.7], [LZ + 11, 2.7]], 'st fr', 0);
    s += lathe(K, cx, cy, [[LZ + 11, 2.5], [LZ + 12.6, 2.2], [LZ + 14, 1.1], [LZ + 15, .7], [LZ + 16.2, .9], [LZ + 17, .3]], 'cu', 4, [1, 4]);
    return s + `<path class="dt cu-d" d="${K.path([[cx, cy, LZ + 17], [cx, cy, 100.7]])}"/>`;
  } });

  // Südseite: Mittelrisalit mit großem Giebel
  add({ id: 'risS', fp: [47.5, 62, 81.5, 66.5], parent: 'south', side: 'S', draw: K => {
    let s = saddle(K, [47.5, 66.5], [81.5, 66.5], [0, -14], 30, 40);
    s += `<g class="flood"><rect transform="${K.plane([45.5, 68.5, 30], [1, 0, 0], [0, 0, -1])}" width="38" height="27" fill="url(#hallglow)"/></g>`;
    s += K.box(47.5, 62, Z0, 34, 4.5, 30 - Z0, 'st', { S: () => {
      let q = hl(0, 34, .6) + hl(0, 34, 1.4) + hl(0, 34, 7.4) + hl(0, 34, 8) + hl(0, 34, 18.6) + hl(0, 34, 19.2);
      for (let v = 20.6; v < 27; v += 1.4) q += hl(0, 34, v);
      [3.4, 10.9, 17.9, 25.4, 31.6].forEach(u => { q += vl(u - .3, 8, 18.6) + vl(u + .3, 8, 18.6); });
      let w = [3.4, 9.7, 16, 22.3, 28.6].map(u => winR(u, 2.4, 2.2, 4, 2)).join('');
      w += [5, 12.5, 19.5, 27].map(u => winA(u - 1.6, 9.2, 5.6, 9, 1, ' hi')).join('');
      w += [6.2, 14.6, 23].map(u => winA(u, 19.8, 4.8, 7.2, 0)).join('');
      return q + `<path class="dt" d="M2 18.2H32M2 17H32"/>` + wins(w);
    }, E: (l) => hl(0, l, .6) + hl(0, l, 8), W: (l) => hl(0, l, .6) + hl(0, l, 8) });
    s += K.wall([47.5, 66.5], [81.5, 66.5], 30, 30.01, 'st', () => gable(34, 17, `<circle class="dt" cx="17" cy="-8.6" r="3.6"/>` + wins(`<circle class="wn hi" data-f="4" cx="17" cy="-8.6" r="2.7"/>` + winA(8.4, -6.4, 2.6, 4.4, 4) + winA(23, -6.4, 2.6, 4.4, 4) + winA(16, -15.6, 2, 3, 4))));
    return s;
  } });
  // Südseite: Freitreppe, Terrasse wird im Gelände gezeichnet
  // Seitentürme mit Kupferhauben (Südfassade)
  const sideTower = x => K => {
    let t = K.box(x, 62, Z0, 10, 5, 34 - Z0, 'st', { S: () => { let q = hl(0, 10, 9) + hl(0, 10, 16.4) + hl(0, 10, 17); for (let v = 18.4; v < 31; v += 1.4) q += hl(0, 10, v);
      return q + wins(winA(3.6, 2, 2.8, 5.5, 2) + winA(3.6, 10.2, 2.8, 5.4, 1) + winA(3.8, 23, 2.4, 4.6, 0)); } });
    const belfry = () => `${hl(0, 10, 1)}${hl(0, 10, 9.4)}${hl(0, 10, 10)}${vl(.8, 1, 22)}${vl(9.2, 1, 22)}` + wins(winA(1.6, 2.4, 2.8, 6.2, 4) + winA(5.6, 2.4, 2.8, 6.2, 4) + winA(3.4, 12, 3.2, 6, 3));
    t += K.box(x, 57.5, 34, 10, 10, 22, 'st', { S: belfry, N: belfry, E: belfry, W: belfry });
    t += K.box(x - .6, 56.9, 56, 11.2, 11.2, 1.3, 'st');
    const pyr = pf => { let q = ''; for (let j = 0; j < pf.length - 1; j++) { const [z0, r0] = pf[j], [z1, r1] = pf[j + 1]; [[-1, -1, 1, -1], [-1, 1, -1, -1], [1, -1, 1, 1], [1, 1, -1, 1]].forEach(([a, b, c, d]) => { const p = (r, u, v, z) => [x + 5 + r * u, 62.5 + r * v, z]; q += K.face([p(r0, a, b, z0), p(r0, c, d, z0), p(r1, c, d, z1), p(r1, a, b, z1)], 'cu'); }); } return q; };
    t += pyr([[57.3, 5.7], [58.6, 4.7], [61, 3.5], [64.6, 2.1]]) + K.box(x + 3.1, 60.6, 64.6, 3.8, 3.8, .5, 'cu');
    const op = (l, h) => wins(winA(.5, .5, 1.1, h - .7, 4, ' hi') + winA(l - 1.6, .5, 1.1, h - .7, 4, ' hi'));
    t += K.box(x + 3.5, 61, 65.1, 3, 3, 3, 'cu', { S: op, E: op, N: op, W: op }) + pyr([[68.1, 2.1], [69, 1.3], [71.4, .15]]);
    return t + `<path class="dt cu-d" d="${K.path([[x + 5, 62.5, 71.2], [x + 5, 62.5, 76]])}"/>`;
  };
  add({ id: 'twW', fp: [19.5, 62, 29.5, 67], parent: 'south', side: 'S', draw: sideTower(19.5) });
  add({ id: 'twE', fp: [100, 62, 110, 67], parent: 'south', side: 'S', draw: sideTower(100) });

  // Eckpavillons mit Giebeln (Süd und Nord)
  const pavilion = (x, side) => K => {
    const yF = side === 'S' ? YB : -2, y0 = side === 'S' ? YB - 4 : -2, dp = side === 'S' ? 4 : 2;
    const L = side === 'S' ? [x, yF] : [x + 14, yF], R = side === 'S' ? [x + 14, yF] : [x, yF];
    let t = valley(K, L, R, side === 'S' ? [0, -1] : [0, 1], side === 'S' ? 0 : 2, EA, EA + 9.6);
    t += K.box(x, y0, Z0, 14, dp, EA - Z0, 'st', { [side]: (l, h) => facadeMain(l, h, 4.6), E: l => hl(0, l, .6), W: l => hl(0, l, .6) });
    t += K.wall(L, R, EA, EA + .01, 'st', () => gable(14, 14, wins(winA(4.2, -8, 2.2, 4, 3) + winA(7.6, -8, 2.2, 4, 3) + winA(6, -12.4, 2, 2.4, 4))));
    return t;
  };
  add({ id: 'pSW', fp: [X0, YB - 4, X0 + 14, YB], parent: 'south', side: 'S', draw: pavilion(X0, 'S') });
  add({ id: 'pSE', fp: [X1 - 14, YB - 4, X1, YB], parent: 'south', side: 'S', draw: pavilion(X1 - 14, 'S') });
  add({ id: 'pNW', fp: [X0, -2, X0 + 14, 0], parent: 'north', side: 'N', draw: pavilion(X0, 'N') });
  add({ id: 'pNE', fp: [X1 - 14, -2, X1, 0], parent: 'north', side: 'N', draw: pavilion(X1 - 14, 'N') });

  // Ost- und Westseite: Mittelrisalite mit Giebel
  const sideRis = side => K => {
    const x = side === 'E' ? X1 : X0 - 1.5, xf = side === 'E' ? X1 + 1.5 : X0 - 1.5, y0 = 22.6, w = 17;
    const L = side === 'E' ? [xf, y0 + w] : [xf, y0], R = side === 'E' ? [xf, y0] : [xf, y0 + w];
    let t = valley(K, L, R, side === 'E' ? [-1, 0] : [1, 0], 1.5, EA, EA + 9);
    t += K.box(x, y0, Z0, 1.5, w, EA - Z0, 'st', { [side]: (l, h) => facadeMain(l, h, 4.2), N: l => hl(0, l, .6), S: l => hl(0, l, .6) });
    t += K.wall(L, R, EA, EA + .01, 'st', () => gable(w, 14, wins(winA(w / 2 - 3, -8, 2.4, 4.4, 3) + winA(w / 2 + .6, -8, 2.4, 4.4, 3)) + `<circle class="dt" cx="${f2(w / 2)}" cy="-11" r="1.3"/>`));
    return t;
  };
  add({ id: 'risE', fp: [X1, 22.6, X1 + 1.5, 39.6], parent: 'east', side: 'E', draw: sideRis('E') });
  add({ id: 'risW', fp: [X0 - 1.5, 22.6, X0, 39.6], parent: 'west', side: 'W', draw: sideRis('W') });

  // Nordseite (Trammplatz): Eingangsrisalit mit Loggia, Welscher Haube und zwei Achtecktürmen (Maße: OSM-Umriss)
  add({ id: 'risN', fp: [55, -8.6, 74.5, 0], parent: 'north', side: 'N', draw: K => {
    const RW = 19.5;
    let s = K.box(55, -8.6, Z0, RW, 8.6, 30 - Z0, 'st', { N: () => {
      let q = hl(0, RW, .6) + hl(0, RW, 1.4) + hl(0, RW, 7.6) + hl(0, RW, 8.2) + hl(0, RW, 18.4) + hl(0, RW, 19);
      for (let v = 20.4; v < 27; v += 1.4) q += hl(0, RW, v);
      // Loggia: drei Bögen zwischen vier Säulen
      let w = [4.25, 9.75, 15.25].map(u => winA(u - 1.8, 9.2, 3.6, 8.4, 1, ' hi')).join('');
      [1.5, 7, 12.5, 18].forEach(u => { q += `<rect class="st fr" x="${f2(u - .45)}" y="9" width=".9" height="9.4"/>`; });
      w += [3.2, 8.7, 14.2].map(u => winR(u, 2.4, 2.2, 4, 2)).join('');
      w += winA(6.2, 20, 7, 7, 0, ' hi') + winA(1.6, 20.8, 3.4, 6, 0) + winA(14.6, 20.8, 3.4, 6, 0);
      return q + `<path class="dt" d="M1 18H18.5M1 17.2H18.5"/>` + wins(w);
    }, E: l => hl(0, l, .6) + hl(0, l, 8.2), W: l => hl(0, l, .6) + hl(0, l, 8.2) });
    s += lathe(K, 64.8, -4.3, [[30, 9.4], [31.2, 9.5], [34, 8.2], [36.6, 5], [38.4, 3.2]], 'cu', 6, [1]);
    s += lathe(K, 64.8, -4.3, [[38.4, 1.8], [41.4, 1.8]], 'lant', 4);
    s += lathe(K, 64.8, -4.3, [[41.4, 2.2], [42.4, 1.9], [44, .7]], 'cu', 3);
    return s + `<path class="dt cu-d" d="${K.path([[64.8, -4.3, 44], [64.8, -4.3, 49]])}"/>`;
  } });
  const octo = cx => K => {
    const cy = -4, r = 4, z1 = 38;
    // Achteckwände, von hinten nach vorn
    const pts = Array.from({ length: 8 }, (_, i) => { const a = Math.PI / 8 + i * Math.PI / 4; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; });
    const walls = pts.map((p, i) => ({ L: p, R: pts[(i + 1) % 8] }));
    const depth = w => K.depth((w.L[0] + w.R[0]) / 2, (w.L[1] + w.R[1]) / 2);
    let s = '';
    walls.sort((a, b) => depth(a) - depth(b)).forEach(w => {
      s += K.wall(w.L, w.R, Z0, z1, 'st', (len) => hl(0, len, .6) + hl(0, len, 8) + hl(0, len, 14.6) + hl(0, len, 21)
        + wins(winA(len / 2 - .9, 2, 1.8, 4.4, 3) + winA(len / 2 - .9, 9.6, 1.8, 3.8, 2) + winA(len / 2 - .9, 16, 1.8, 3.8, 1) + winA(len / 2 - .8, 26, 1.6, 4, 0)));
    });
    s += lathe(K, cx, cy, [[z1, r + .3], [z1 + 1, r + .3]], 'st fr');
    s += lathe(K, cx, cy, [[z1 + 1, r], [z1 + 3, r * .95], [z1 + 5, r * .6], [z1 + 6.2, 1.2]], 'cu', 4, [1]);
    s += lathe(K, cx, cy, [[z1 + 6.2, 1], [z1 + 8.4, 1]], 'cu', 2);
    return s + `<path class="dt cu-d" d="${K.path([[cx, cy, z1 + 8.4], [cx, cy, z1 + 13]])}"/>`;
  };
  add({ id: 'octW', fp: [43, -8, 51, 0], parent: 'north', side: 'N', draw: octo(47) });
  add({ id: 'octE', fp: [78.3, -8, 86.3, 0], parent: 'north', side: 'N', draw: octo(82.3) });

  // Laternen, Bäume, Büsche als eigene Gruppen (richtig sortiert in jeder Ansicht)
  const lamp = (x, y) => add({ id: `l${x}_${y}`, fp: [x - .5, y - .5, x + .5, y + .5], obj: true, draw: K => {
    const a = K.P(x, y, Z0), b = K.P(x, y, Z0 + 5.6), c = K.P(x, y, Z0 + 6.2);
    return `<path class="pole" d="M${f2(a[0])} ${f2(a[1])}L${f2(b[0])} ${f2(b[1])}"/><circle class="lamp-g" cx="${f2(c[0])}" cy="${f2(c[1])}" r="3.4" filter="url(#bloom)"/><circle class="lamp" cx="${f2(c[0])}" cy="${f2(c[1])}" r=".85"/>`;
  } });
  [[44, 82], [86, 82], [10, 82], [120, 82], [44, -12], [86, -12], [20, -26], [110, -26], [-10, 22], [-10, 46], [140, 22], [140, 46]].forEach(([x, y]) => lamp(x, y));
  const tree = (x, y, r) => add({ id: `t${x}_${y}`, fp: [x - r * .7, y - r * .7, x + r * .7, y + r * .7], obj: true, draw: K => {
    const a = K.P(x, y, Z0), b = K.P(x, y, Z0 + r * 1.2); let t = `<path class="trunk" d="M${f2(a[0])} ${f2(a[1])}L${f2(b[0])} ${f2(b[1])}"/>`;
    [[0, 1.9, 1], [-.6, 1.4, .8], [.7, 1.5, .75], [0, 2.6, .7]].forEach(([dx, dz, s]) => { const c = K.P(x + dx * r, y - dx * r, Z0 + r * dz); t += `<circle class="tree" cx="${f2(c[0])}" cy="${f2(c[1])}" r="${f2(r * s)}"/>`; });
    return t;
  } });
  [[-22, 4, 7], [-24, 34, 8], [-22, 64, 7], [-24, 96, 7], [152, 4, 7], [154, 34, 8], [152, 66, 7.5], [154, 98, 7], [-20, -30, 7], [150, -30, 7]].forEach(a => tree(...a));
  const bush = (x, y, r) => add({ id: `b${x}_${y}`, fp: [x - r, y - r, x + r, y + r], obj: true, draw: K => {
    const c = K.P(x, y, Z0 + r * .8);
    return `<ellipse class="bush" cx="${f2(c[0])}" cy="${f2(c[1])}" rx="${f2(r * 1.25)}" ry="${f2(r * .95)}"/><path class="bush-d" d="M${f2(c[0] - r * .7)} ${f2(c[1] - r * .1)}q${f2(r * .7)} ${f2(-r * .6)} ${f2(r * 1.4)} 0"/>`;
  } });
  bush(38, 78, 5.2); bush(92, 78, 5.2);


  const ground = K => K.box(-7, -11, 0, 144, 88, Z0, 'ter', {}, true) + `<rect class="court" transform="${K.TOP(CW0, YN, Z0)}" width="${CW1 - CW0}" height="${YS - YN}"/><rect class="court" transform="${K.TOP(CE0, YN, Z0)}" width="${CE1 - CE0}" height="${YS - YN}"/>`;
  return { mods: M, lc: [65, 33], z0: 0, ground, top: [65, 35, 99], label: 'Neues Rathaus', h: 99, len: 132 };
});
