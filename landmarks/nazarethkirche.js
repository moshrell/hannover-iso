/* Nazarethkirche (Südstadt) – Modul. Lokal: x = Längsachse nach Ostnordost, y = Südseite, Ursprung = Mitte des OSM-Umrisses (way 155037878), z = Höhe über Gelände.
   Grundriss aus OSM, Höhen und Gliederung nach Google Earth (4 Seiten) und Fotos auf Wikimedia Commons; Turmhöhe geschätzt (ca. 50 m, der alte Helm reichte bis 70 m). */
ISO.landmark('nazarethkirche', H => {
  const { f2, arch, wins, roofPlane } = H;
  const M = [], add = m => (M.push(m), m), MAT = 'rs';
  const U0 = -21, U1 = -12.4, U2 = 13.7, VN = -8.1, VS = 13.3, VR = 2.6;      // Westbau, Schiff
  const EV = 12, RG = 23, KZ = (RG - EV) / (VS - VR), EW = 14.6, GW = 23.6;    // Traufe/First Schiff, Traufe/Giebel Westbau
  /* ---------- Wandhilfen (u nach rechts, z über Gelände; top = Höhe der Wandoberkante) ---------- */
  const win = (top, u, zb, zt, w, f, cls = '') => { const y = top - zt, h = zt - zb, x = u - w / 2;
    return { fr: `<path class="dt" d="${arch(x - .28, y - .28, w + .56, h + .28)}"/>`, wn: `<path class="wn${cls || H.vari()}" data-f="${f}" d="${arch(x, y, w, h)}"/>` }; };
  const put = L => L.map(o => o.fr).join('') + wins(L.map(o => o.wn).join(''));
  const crs = (len, top, z0, z1, st = 1.5) => { let d = ''; for (let z = z0; z < z1; z += st) d += `M0 ${f2(top - z)}H${f2(len)}`; return `<path class="dt" opacity=".45" d="${d}"/>`; };
  const band = (len, top, z, x0 = 0) => `<path class="dt" d="M${f2(x0)} ${f2(top - z)}H${f2(len)}M${f2(x0)} ${f2(top - z + .45)}H${f2(len)}"/>`;
  // Rundbogenfries
  const fries = (len, top, z, n) => { const w = len / n; let d = ''; for (let i = 0; i < n; i++) d += `M${f2(i * w)} ${f2(top - z)}a${f2(w / 2)} ${f2(w / 2)} 0 0 1 ${f2(w)} 0`; return `<path class="dt" d="${d}"/>`; };
  // Giebelwand L → R (von außen gesehen links nach rechts): Fläche bis zum First, Ortgang als heller Rand, Zeichnung in Koordinaten ab First
  const gwall = (K, L, R, z0, ze, zr, deco) => {
    if (!K.wallVisible(L, R)) return '';
    const m = [(L[0] + R[0]) / 2, (L[1] + R[1]) / 2], dx = R[0] - L[0], dy = R[1] - L[1], len = Math.hypot(dx, dy), hg = zr - ze;
    let s = K.wall(L, R, z0, ze, MAT);
    const t = K.plane([L[0], L[1], zr], [dx / len, dy / len, 0], [0, 0, -1]), sh = K.facing(-dy, dx) && s.includes(' sd"') ? 'sd' : 'fr';
    s += K.g(t, `<path class="${MAT} ${sh}" d="M0 ${f2(hg)}L${f2(len / 2)} 0L${f2(len)} ${f2(hg)}Z"/><rect class="${MAT} ${sh}" style="" stroke="none" x=".3" y="${f2(hg - .6)}" width="${f2(len - .6)}" height="1.2"/>`.replace(' style=""', '')
      + `<path class="st fr" d="M-.35 ${f2(hg + .5)}L${f2(len / 2)} -.55L${f2(len + .35)} ${f2(hg + .5)}L${f2(len + .35)} ${f2(hg + 1)}L${f2(len / 2)} .25L-.35 ${f2(hg + 1)}Z"/>` + deco(len, zr));
    return s;
  };
  const box = (K, x0, y0, x1, y1, z0, z1, d = {}, top = true, mat = MAT) => K.box(x0, y0, z0, x1 - x0, y1 - y0, z1 - z0, mat, d, top);

  /* ---------- Langhaus: Hauptdach, Südwand mit fünf Drillingsfenstern, Nordwand mit zwei Giebeln ---------- */
  const NG = [[-12.2, -1.5], [-1.5, 9.2]], NZ = 21;                            // Nordgiebel (Breite), Firsthöhe
  add({ id: 'nave', fp: [U1, VN, U2, VS], draw: K => {
    let s = '', pier = '';
    for (let i = 0; i <= 5; i++) pier += box(K, U1 + .1 + i * 5.05, VS, U1 + .95 + i * 5.05, VS + .95, 0, 9.6, {}, true);
    const south = K.facing(0, 1) > 0; if (!south) s += pier;
    // Nordseite
    const vN = VN + (NZ - EV) / KZ;
    s += roofPlane(K, [[U2, VN, EV], [U1, VN, EV], [U1, VR, RG], [U2, VR, RG]], 'tl', 2.2);
    NG.forEach(([a, b]) => { const m = (a + b) / 2; s += K.face([[a, VN, EV], [m, VN, NZ], [m, vN, NZ]], 'tl') + K.face([[b, VN, EV], [m, VN, NZ], [m, vN, NZ]], 'tl'); });
    s += box(K, U1, VN, U2, VS, 0, EV, { S: (len, h) => {
      const L = []; let p = '';
      for (let i = 0; i < 5; i++) { const c = 2.9 + i * 5.05; [-1.25, 0, 1.25].forEach((o, k) => L.push(win(h, c + o, 4.6, k === 1 ? 9.9 : 9.2, .95, 1))); p += `<path class="dt" d="${arch(c - 2.15, h - 10.9, 4.3, 6.6)}"/>`; }
      return crs(len, h, 1.2, 11.4) + band(len, h, 3.8) + fries(len, h, 11, 26) + p + put(L);
    }, N: (len, h) => crs(len, h, 1.2, 11.4) }, false);
    NG.forEach(([a, b]) => { s += gwall(K, [b, VN - .15], [a, VN - .15], 0, EV, NZ, (len, top) => {
      const L = []; [.27, .73].forEach(q => [-.95, .95].forEach(o => L.push(win(top, len * q + o, 4.4, 10.4, 1.35, 1))));
      const g = [-1.1, 0, 1.1].map(o => win(top, len / 2 + o, 13.4, o ? 15 : 15.8, .7, 3, ' dim'));
      return crs(len, top, 1.2, 12) + band(len, top, 3.7) + band(len, top, 12) + [.27, .73].map(q => `<path class="dt" d="${arch(len * q - 2.1, top - 11.6, 4.2, 7.4)}"/>`).join('') + put([...L, ...g]) + `<path class="dt" d="M${f2(len / 2)} ${f2(top - 12)}V${f2(top - 3.7)}"/>`;
    }); });
    // Südseite: Strebepfeiler, Dach
    if (south) s += pier;
    const xv = U1, yv = VS - (EW - EV) / KZ, xr = -16.3;
    s += roofPlane(K, [[U1, VS + .5, EV - .5], [U2, VS + .5, EV - .5], [U2, VR, RG], [U1, VR, RG]], 'tl', 2.2) + K.face([[xv, yv, EW], [xv, VR, RG], [xr, VR, RG]], 'tl');
    // Ostgiebel
    s += gwall(K, [U2, VS], [U2, VN], 0, EV, RG, (len, top) => crs(len, top, 1.2, 12) + band(len, top, 12) + put([win(top, len / 2, 17.4, 19.8, .9, 3, ' dim')]));
    s += `<path class="tl" d="${K.path([[U1, VR, RG], [U2, VR, RG]])}"/>`;
    return s;
  } });
  // kleine Anbauten an der Südwand
  add({ id: 'bay', fp: [6.6, VS, 10.6, VS + 2.6], parent: 'nave', side: 'S', draw: K => {
    const c = [[6.8, VS], [7.4, VS + 2.1], [9.8, VS + 2.1], [10.4, VS]]; let s = '';
    for (let i = 0; i < 3; i++) s += K.wall(c[i], c[i + 1], 0, 4.2, MAT, (l, h) => put([win(h, l / 2, 1.6, 3.4, .7, 0)]));
    for (let i = 0; i < 3; i++) s += K.face([[...c[i], 4.2], [...c[i + 1], 4.2], [8.6, VS, 7]], 'sl');
    return s;
  } });

  /* ---------- Westbau: Südgiebel, Schaugiebel mit Rose und Portal zur Sallstraße ---------- */
  const UM = (U0 + U1) / 2, FW = [-2.3, 9.7], FA = 22.4, FE = 13.4;            // Schaugiebel: Breite, First, Traufe
  add({ id: 'west', fp: [U0, -2.3, U1, VS], draw: K => {
    let s = K.wall([U1, VS], [U1, -2.3], 0, EW, MAT);
    s += K.wall([U1, -2.3], [U0, -2.3], 0, EW, MAT, (len, h) => crs(len, h, 1.2, 14));
    s += roofPlane(K, [[U1, VS, EW], [U1, -2.3, EW], [UM, -2.3, GW], [UM, VS, GW]], 'tl', 2.2) + roofPlane(K, [[U0, -2.3, EW], [U0, VS, EW], [UM, VS, GW], [UM, -2.3, GW]], 'tl', 2.2);
    s += K.wall([U0, -2.3], [U0, VS], 0, EW, MAT, (len, h) => crs(len, h, 1.2, 14.4) + band(len, h, 5.6) + band(len, h, 14.1) + put([win(h, 13.9, 1.6, 4.2, 1.1, 0), win(h, 13.9, 10.4, 12.2, .8, 2, ' dim')]));
    s += gwall(K, [U0, VS], [U1, VS], 0, EW, GW, (len, top) => {
      const L = [-1.35, 0, 1.35].map(o => win(top, len / 2 + 1.7 + o, 2.4, o ? 7.6 : 8.4, .95, 1));
      L.push(win(top, 1.9, 5.2, 6.8, .6, 1, ' dim'), win(top, 1.9, 8.6, 10.2, .6, 1, ' dim'), win(top, 5.1, 10, 11.6, .75, 2), win(top, 6.3, 10, 11.6, .75, 2));
      [2, len / 2, len - 2].forEach(u => L.push(win(top, u, 12.6, 14, .75, 3)));
      return crs(len, top, 1.2, 15) + band(len, top, 9.2) + fries(len, top, 15, 9) + `<circle class="dt" cx="${f2(len / 2)}" cy="${f2(top - 17.4)}" r="1"/>` + wins(`<circle class="wn dim" data-f="3" cx="${f2(len / 2)}" cy="${f2(top - 17.4)}" r=".7"/>`)
        + put([...L, win(top, len / 2, 19.6, 20.8, .55, 3, ' dim')]) + `<path class="lv" d="${arch(1.2, top - 3, 1.5, 3)}"/>`;
    });
    // Schaugiebel (tritt 0,6 m vor)
    const xf = U0 - .6, m = (FW[0] + FW[1]) / 2;
    s += K.wall([xf, FW[1]], [U0, FW[1]], 0, FE, MAT) + K.wall([U0, FW[0]], [xf, FW[0]], 0, FE, MAT);
    const xb = z => U0 + (z - EW) * (UM - U0) / (GW - EW);
    s += K.face([[xf, FW[0], FE], [xf, m, FA], [xb(FA), m, FA], [U0, FW[0], FE]], 'tl') + K.face([[xf, FW[1], FE], [xf, m, FA], [xb(FA), m, FA], [U0, FW[1], FE]], 'tl');
    s += gwall(K, [xf, FW[0]], [xf, FW[1]], 0, FE, FA, (len, top) => {
      const c = len / 2; let r = ''; for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; r += `M${f2(c)} ${f2(top - 9.4)}l${f2(1.35 * Math.cos(a))} ${f2(1.35 * Math.sin(a))}`; }
      return crs(len, top, 1.2, 13.4) + band(len, top, 13.1) + band(len, top, 12.2) + `<path class="dt" d="M${f2(c - 3)} ${f2(top - 13)}V${f2(top - 6.4)}M${f2(c + 3)} ${f2(top - 13)}V${f2(top - 6.4)}M${f2(c - 3)} ${f2(top - 13.4)}V${f2(top - 17.4)}M${f2(c + 3)} ${f2(top - 13.4)}V${f2(top - 17.4)}"/>`
        + `<g transform="translate(${f2(c - 3)} 0)">${fries(6, top, 17.2, 8)}</g>`
        + `<circle class="dt" cx="${f2(c)}" cy="${f2(top - 9.4)}" r="1.9"/>` + wins(`<circle class="wn hi" data-f="2" cx="${f2(c)}" cy="${f2(top - 9.4)}" r="1.45"/>`) + `<path class="mul" d="${r}"/>`
        // Portal mit Wimperg, je ein Fenster daneben
        + `<path class="st fr" d="M${f2(c - 2.3)} ${f2(top)}V${f2(top - 4.4)}L${f2(c)} ${f2(top - 7)}L${f2(c + 2.3)} ${f2(top - 4.4)}V${f2(top)}Z"/><path class="dt" d="${arch(c - 1.6, top - 4.9, 3.2, 4.9)}"/><path class="wn hi" data-f="0" d="M${f2(c - 1.15)} ${f2(top - 3.1)}A1.15 1.15 0 0 1 ${f2(c + 1.15)} ${f2(top - 3.1)}Z"/><rect class="lv" x="${f2(c - 1)}" y="${f2(top - 2.9)}" width="2" height="2.9"/>`
        + put([win(top, 1.9, 1.5, 4, 1, 0), win(top, len - 1.9, 1.5, 4, 1, 0), win(top, c - 1.05, 14.6, 16.4, .75, 3), win(top, c, 14.6, 16.7, .75, 3), win(top, c + 1.05, 14.6, 16.4, .75, 3)]) + `<path class="dt" d="M${f2(c)} ${f2(top - 18.4)}v-1.8M${f2(c - .6)} ${f2(top - 19.4)}h1.2"/>`;
    });
    return s;
  } });

  /* ---------- Turm (Nordwestecke): Schaft, gekuppelte Schallöffnungen, abgeschrägtes Uhrgeschoss, flache Haube ---------- */
  const T = [-20.2, -9.4, -12.8, -2.0], TS = 39.6, TC = 47.2, TT = 50.4;
  add({ id: 'tower', fp: T, draw: K => {
    const [x0, y0, x1, y1] = T, cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, a = (x1 - x0) / 2;
    const D = (len, h) => {
      const c = len / 2, L = []; let d = crs(len, h, 1.2, 39, 1.5);
      d += `<path class="dt" d="M.8 ${f2(h)}V0M${f2(len - .8)} ${f2(h)}V0"/>` + band(len, h, 5.6) + band(len, h, 15.4) + band(len, h, 18) + band(len, h, 32) + band(len, h, 39.4);
      [-1.45, 1.45].forEach(o => { d += `<path class="dt" d="${arch(c + o - 1.05, h - 30.6, 2.1, 10.6)}"/><path class="lv" d="${arch(c + o - .65, h - 30, 1.3, 9.6)}"/>`; for (let z = 20.8; z < 29; z += .9) d += `<path class="dt" d="M${f2(c + o - .6)} ${f2(h - z)}h1.2"/>`; });
      for (let r = 0; r < 2; r++) for (let i = 0; i < 9; i++) if ((i + r) % 2) d += `<rect class="tl fr ns" x="${f2(.95 + i * (len - 1.9) / 9)}" y="${f2(h - 33.7 + r * .75)}" width="${f2((len - 1.9) / 9)}" height=".75"/>`;
      [-1.5, 1.5].forEach(o => { d += `<path class="dt" d="${arch(c + o - 1.3, h - 38.8, 2.6, 4)}"/>`; [-.5, .5].forEach(q => L.push(win(h, c + o + q, 34.9, 37.8, .8, 4))); });
      L.push(win(h, c, 9.4, 11.6, .9, 1, ' dim'), win(h, c - 1.2, 15.9, 17.4, .6, 2, ' off'), win(h, c + 1.2, 15.9, 17.4, .6, 2, ' off'));
      return d + put(L);
    };
    let s = box(K, x0, y0, x1, y1, 0, TS, { N: D, S: D, W: D, E: D }, false);
    s += box(K, x0 - .3, y0 - .3, x1 + .3, y1 + .3, TS, TS + .5, {}, true, 'st');
    // Uhrgeschoss: Quadrat unten, Achteck oben; die Ecken sind mit Metall verkleidet
    const zb = TS + .5, k = .8, q = .44, B = [[-a, -a], [a, -a], [a, a], [-a, a]];
    const top = i => { const [p, r] = [B[i], B[(i + 1) % 4]], g = v => [v[0] * k, v[1] * k], m = (u, v, t) => [u[0] + (v[0] - u[0]) * t, u[1] + (v[1] - u[1]) * t]; const G = g(p), R = g(r); return [m(G, R, .5 - q / 1.55), m(G, R, .5 + q / 1.55)]; };
    const O = []; for (let i = 0; i < 4; i++) O.push(...top(i));
    const at = (p, z) => [cx + p[0], cy + p[1], z];
    const F = [];
    for (let i = 0; i < 4; i++) {
      const p = B[i], r = B[(i + 1) % 4], [u, v] = top(i), n = [(p[0] + r[0]) / 2, (p[1] + r[1]) / 2];
      F.push({ n, f: () => {
        const vis = K.facing(n[0], n[1]) > 1e-6; if (!vis) return '';
        const len = 2 * a, L = [r[0], r[1]], ux = (p[0] - r[0]) / len, uy = (p[1] - r[1]) / len, e = 1 - k;          // Wand kippt nach innen
        const nn = [n[0] / a, n[1] / a], hh = TC - zb, O0 = at(L, zb), V = [nn[0] * a * e / hh, nn[1] * a * e / hh, -1];
        const t = K.plane([O0[0] - V[0] * hh, O0[1] - V[1] * hh, TC], [ux, uy, 0], V);
        const c = len / 2;
        return K.face([at(p, zb), at(r, zb), at(v, TC), at(u, TC)], MAT) + K.g(t, crsT(hh, c) + dial(c, hh - 2.7, 1.45) + `<path class="lv" d="${arch(c - .45, hh - 6.4, .9, 1.3)}"/>`);
      } });
      const w = B[(i + 1) % 4], O1 = top(i)[1], O2 = top((i + 1) % 4)[0];
      F.push({ n: w, f: () => K.face([at(w, zb), at(O1, TC), at(O2, TC)], 'hb') });
    }
    F.sort((p, r) => K.facing(p.n[0], p.n[1]) - K.facing(r.n[0], r.n[1])).forEach(o => { s += o.f(); });
    const E = O.map(p => [p[0] * 1.06, p[1] * 1.06]);
    const H8 = E.map((p, i) => { const r = E[(i + 1) % 8]; return { d: K.facing((p[0] + r[0]) / 2, (p[1] + r[1]) / 2), f: K.face([at(p, TC), at(r, TC), [cx, cy, TT]], 'hb') }; }).sort((p, r) => p.d - r.d);
    s += H8.map(o => o.f).join('');
    const b = K.P(cx, cy, TT), t = K.P(cx, cy, TT + 5);
    s += `<path class="dt" d="M${f2(b[0])} ${f2(b[1])}L${f2(t[0])} ${f2(t[1])}M${f2(t[0] - .9)} ${f2(t[1] + 1.4)}h1.8"/><circle class="brz" cx="${f2(b[0])}" cy="${f2(b[1] - .5)}" r=".45"/><circle class="brz" cx="${f2(t[0])}" cy="${f2(t[1])}" r=".4"/>`;
    return s;
  } });
  // Uhr: quadratische grünspanfarbene Tafel mit goldenen Strichen und Zeigern
  function dial(cx, cy, r) { let d = ''; for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; d += `M${f2(cx + r * .72 * Math.sin(a))} ${f2(cy - r * .72 * Math.cos(a))}L${f2(cx + r * .92 * Math.sin(a))} ${f2(cy - r * .92 * Math.cos(a))}`; }
    const hd = (k, l) => `<line class="hand au" data-h="${k}" data-cx="${f2(cx)}" data-cy="${f2(cy)}" data-l="${f2(l)}" x1="${f2(cx)}" y1="${f2(cy)}" x2="${f2(cx)}" y2="${f2(cy - l)}"/>`;
    return `<g class="clk"><rect class="cu fr" x="${f2(cx - r)}" y="${f2(cy - r)}" width="${f2(2 * r)}" height="${f2(2 * r)}"/><path class="hand au" fill="none" d="${d}"/>` + hd('h', r * .5) + hd('m', r * .8) + '</g>'; }
  function crsT(hh, c) { let d = ''; for (let y = 1; y < hh; y += 1.1) { const w = c * (.52 + .48 * y / hh); d += `M${f2(c - w)} ${f2(y)}H${f2(c + w)}`; } return `<path class="dt" opacity=".45" d="${d}"/>`; }

  /* ---------- Chor im Osten: Apsis mit Halbkuppel aus Metall, Treppenturm mit Schieferhelm, Sakristei ---------- */
  add({ id: 'apse', fp: [U2, -2, 21.6, 9.8], parent: 'nave', side: 'E', draw: K => {
    const cx = 15.4, cy = 3.9, r = 5.8, n = 10, ze = 10.6, P = [[U2, cy + r]]; let s = '';
    for (let i = 0; i <= n; i++) { const a = Math.PI / 2 - Math.PI * i / n; P.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]); } P.push([U2, cy - r]);
    for (let i = 0; i < P.length - 1; i++) s += K.wall(P[i], P[i + 1], 0, ze, MAT, (l, h) => crs(l, h, 1.2, 10) + (i % 2 === 0 && i > 0 && i < n ? put([win(h, l / 2, 4.8, 8.6, .85, 1)]) : ''));
    const Z = [[1, ze], [.93, 12.6], [.76, 14.3], [.5, 15.6], [.2, 16.2]], q = (j, k) => { const p = P[j]; return [U2 + (p[0] - U2) * Z[k][0], cy + (p[1] - cy) * Z[k][0], Z[k][1]]; };
    for (let k = 0; k < 4; k++) for (let j = 0; j < P.length - 1; j++) s += K.face([q(j, k), q(j + 1, k), q(j + 1, k + 1), q(j, k + 1)], 'sl');
    return s;
  } });
  add({ id: 'stair', fp: [U2 + .1, -7.9, 20, -2.1], parent: 'nave', side: 'E', draw: K => {
    let s = box(K, U2, -7.9, 19.9, -2.1, 0, 7.4, { N: (l, h) => crs(l, h, 1.2, 7) + put([win(h, 1.6, 3.4, 5.6, .8, 0), win(h, 3.4, 3.4, 5.6, .8, 0)]), E: (l, h) => crs(l, h, 1.2, 7) + put([win(h, 1.8, 3.4, 5.6, .8, 0), win(h, 3.8, 3.4, 5.6, .8, 0)]) }, false);
    s += roofPlane(K, [[19.9, -2.1, 7.4], [19.9, -7.9, 7.4], [U2, -7.9, 10.4], [U2, -2.1, 10.4]], 'tl', 2)
      + (K.facing(0, -1) > 0 ? K.poly([[U2, -7.9, 7.4], [19.9, -7.9, 7.4], [U2, -7.9, 10.4]], MAT + ' fr') : '') + (K.facing(0, 1) > 0 ? K.poly([[19.9, -2.1, 7.4], [U2, -2.1, 7.4], [U2, -2.1, 10.4]], MAT + ' fr') : '');
    const cx = 15.9, cy = -5.2, r = 1.85, Q = i => { const a = Math.PI / 2 - Math.PI * 2 * (i + .5) / 8; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; };
    for (let i = 0; i < 8; i++) s += K.wall(Q(i), Q(i + 1), 8, 15.4, MAT, l => put([win(15.4, l / 2, 12.2, 14.4, .7, 3)]));
    for (let i = 0; i < 8; i++) { const a = Q(i), b = Q(i + 1); s += K.face([[...a, 15.4], [...b, 15.4], [cx, cy, 27]], 'sl'); }
    return s;
  } });
  add({ id: 'sakristei', fp: [21.6, 3.9, 24.7, 9.9], draw: K => box(K, 17.4, 5.6, 24.7, 11.6, 0, 4.2, { S: (l, h) => put([1.4, 3.6, 5.8].map(u => win(h, u, 1.3, 3.2, .9, 0))), E: (l, h) => put([1.7, 4.3].map(u => win(h, u, 1.3, 3.2, .9, 0))) }, false) + H.hip(K, 17, 5.2, 25.1, 12, 4.2, 7.6, 'hb') });

  return { mods: M, lc: [1.84, 1.98], z0: 0, top: [-16.5, -5.7, 50.4], label: 'Nazarethkirche', h: 56, len: 45.7 };
});
