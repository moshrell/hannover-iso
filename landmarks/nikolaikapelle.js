/* Nikolaikapelle (Ruine an der Goseriede) – Modul in echten Koordinaten: x Ost, y Süd, Ursprung = Mitte des OSM-Umrisses (way 159584523), z = Höhe über Pflaster.
   Vorhanden: vieleckiger Chor (um 1325) mit offenen Spitzbogenfenstern und Strebepfeilern, Giebelwand mit Chorbogen, zwei Mauerreste des Schiffs. Höhen aus Google Earth geschätzt. */
ISO.landmark('nikolaikapelle', H => {
  const { f2, garch } = H, M = [], add = m => (M.push(m), m), Z = 6.2;
  // Bruchstein: unregelmäßige Fugen
  const stones = (len, h) => { let d = ''; for (let y = .5, r = 0; y < h; y += .55, r++) { d += `M0 ${f2(y)}H${f2(len)}`; for (let u = .3 + H.rnd() * .6; u < len; u += .7 + H.rnd() * .7) d += `M${f2(u)} ${f2(y)}v${f2(Math.min(.55, h - y))}`; } return `<path class="dt" opacity=".5" d="${d}"/>`; };
  const hole = (u, y, w, h) => `<path class="st fr" d="${garch(u - w / 2 - .2, y - .25, w + .4, h + .25)}"/><path class="lv" d="${garch(u - w / 2, y, w, h)}"/><path class="lgt" d="${garch(u - w / 2, y, w, h)}"/>`;
  /* Mauerstück mit Dicke: außen A → B, innen a → b (Punkte), Krone leicht ausgebrochen */
  const seg = (K, A, B, a, b, z, deco, inner) => {
    const n = 5, jag = [0, .25, -.15, .2, -.05, .1], P = (p, q, t) => [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t];
    let s = K.wall(a, b, 0, z, 'rs', inner || deco) + K.wall(B, A, 0, z, 'rs', deco) + K.wall(A, a, 0, z, 'rs') + K.wall(b, B, 0, z, 'rs');
    const T = []; for (let i = 0; i <= n; i++) T.push([...P(A, B, i / n), z + jag[i] * .5]); for (let i = n; i >= 0; i--) T.push([...P(a, b, i / n), z + jag[i] * .5]);
    return s + K.poly(T, 'rs tp');
  };
  const O = [[-2.6, -3.5], [1.3, -3.5], [3.6, -1.75], [3.6, 1.75], [1.3, 3.5], [-2.6, 3.5]], I = [[-2.6, -2.55], [.95, -2.55], [2.65, -1.25], [2.65, 1.25], [.95, 2.55], [-2.6, 2.55]];
  const win = (len, h) => stones(len, h) + hole(len / 2, h - 5.1, Math.min(1.45, len * .45), 3.4);
  const but = (K, i, dx, dy) => { const [x, y] = O[i], L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, w = .38, l = 1.05, p = (t, o) => [x + ux * t - uy * o, y + uy * t + ux * o], z = 4.7;
    const q = [p(-.1, -w), p(l, -w), p(l, w), p(-.1, w)]; let s = '';
    for (let k = 0; k < 4; k++) s += K.wall(q[(k + 1) % 4], q[k], 0, k === 1 ? z - .9 : z - .9, 'rs', stones);
    s += K.face([[...q[0], z + .5], [...q[1], z - .9], [...q[2], z - .9], [...q[3], z + .5]], 'st');
    [[0, 1, uy, -ux], [3, 2, -uy, ux]].forEach(([i0, i1, nx, ny]) => { if (K.facing(nx, ny) > 0) s += K.poly([[...q[i0], z - .9], [...q[i1], z - .9], [...q[i0], z + .5]], 'rs ' + (K.wall(q[i0], q[i1], 0, 1, 'rs').includes(' fr') || K.wall(q[i1], q[i0], 0, 1, 'rs').includes(' fr') ? 'fr' : 'sd')); });
    return s; };
  const B = [[1, .45, -1], [2, 1, -.45], [3, 1, .45], [4, .45, 1]];
  add({ id: 'chor', fp: [-2.6, -4.6, 4.7, 4.6], draw: K => {
    const L = [];
    for (let i = 0; i < 5; i++) L.push({ d: K.depth((O[i][0] + O[i + 1][0]) / 2, (O[i][1] + O[i + 1][1]) / 2), f: () => seg(K, O[i], O[i + 1], I[i], I[i + 1], Z, i === 4 || i === 0 ? (l, h) => stones(l, h) + hole(l * .52, h - 5, 1.25, 3.2) : win) });
    B.forEach(([i, dx, dy]) => L.push({ d: K.depth(O[i][0] + dx * .9, O[i][1] + dy * .9), f: () => but(K, i, dx, dy) }));
    const fl = `<path class="pave" d="${K.path(I.map(p => [...p, 0]))}Z"/>` + glow(K, .2, 0, 3.2);
    return fl + L.sort((a, b) => a.d - b.d).map(o => o.f()).join('');
  } });
  const glow = (K, x, y, r) => { const [a, b] = K.P(x, y, .1); return [1, .88, .76, .64, .52, .4, .28].map(q => `<ellipse class="lamp-w" cx="${f2(a)}" cy="${f2(b)}" rx="${f2(r * q * 1.22)}" ry="${f2(r * q * .7)}"/>`).join(''); };
  // Giebelwand mit Chorbogen
  add({ id: 'giebel', fp: [-3.5, -4.1, -2.6, 4.1], draw: K => {
    const x0 = -3.5, x1 = -2.6, y = 4.05, ze = 5.4, zr = 9.4;
    const d = (w, hh) => `M0 ${f2(hh)}V${f2(zr - ze)}L${f2(w / 2 - .35)} .25L${f2(w / 2 + .1)} 0L${f2(w / 2 + .5)} .4L${f2(w)} ${f2(zr - ze)}V${f2(hh)}Z`;
    const side = (L, R) => { if (!K.wallVisible(L, R)) return ''; const dy = Math.sign(R[1] - L[1]), w = 2 * y, sh = K.wall(L, R, 0, 1, 'rs').includes(' sd"') ? 'sd' : 'fr';
      return K.g(K.plane([L[0], L[1], zr], [0, dy, 0], [0, 0, -1]), `<path class="rs ${sh}" d="${d(w, zr)}"/><g clip-path="none">${`<g transform="translate(0 ${f2(zr - ze)})">${stones(w, ze)}</g>`}</g>${hole(w / 2, zr - 5.7, 3.3, 5.7)}<rect class="lv" x="${f2(w / 2 - .3)}" y="1.7" width=".6" height=".8"/>`); };
    return K.wall([x1, y], [x1, -y], 0, .01, 'rs') + side([x0, -y], [x0, y]) + side([x1, y], [x1, -y]) + K.wall([x0, y], [x1, y], 0, ze, 'rs', stones) + K.wall([x1, -y], [x0, -y], 0, ze, 'rs', stones)
      + K.face([[x0, y, ze], [x1, y, ze], [x1, .1, zr], [x0, .1, zr]], 'st') + K.face([[x0, -y, ze], [x1, -y, ze], [x1, -.1, zr], [x0, -.1, zr]], 'st');
  } });
  // Mauerreste des Schiffs
  add({ id: 'nord', fp: [-9.7, -4.7, -3.5, -3.5], draw: K => seg(K, [-9.6, -4.6], [-3.5, -4.3], [-9.6, -3.7], [-3.5, -3.5], 3.7, (l, h) => stones(l, h) + hole(l * .45, h - 3, 1.2, 1.9)) });
  add({ id: 'sued', fp: [-5.9, 3.5, -3.5, 5.1], draw: K => seg(K, [-5.8, 4.1], [-3.5, 4.1], [-5.8, 5.0], [-3.5, 5.0], 3.1, stones) });
  // alte Grabplatten an der Südseite
  [[-7.6, 5.2], [-9, 5.2], [-10.4, 5.3]].forEach(([x, y], i) => add({ id: 'g' + i, fp: [x, y, x + .8, y + .2], draw: K => K.box(x, y, 0, .85, .2, 1.5 + (i % 2) * .3, 'st', { S: (l, h) => `<path class="dt" d="${garch(.15, .2, l - .3, h - .5)}"/>` }) }));
  const ground = K => {
    const R = [[-13.5, -5.2], [-2.6, -5.2], [-2.6, -4.7], [-13.5, -4.7]], q = (x0, y0, x1, y1, c) => `<path class="${c}" d="${K.path([[x0, y0, 0], [x1, y0, 0], [x1, y1, 0], [x0, y1, 0]])}Z"/>`;
    let s = q(-15, -6.2, 7, 6.4, 'pave ns'), d = '';
    for (let x = -13; x < 7; x += 2) d += 'M' + K.path([[x, -6.2, 0], [x, 6.4, 0]]).slice(1); for (let y = -4.2; y < 6.4; y += 2) d += 'M' + K.path([[-15, y, 0], [7, y, 0]]).slice(1);
    s += `<path class="pave-d" d="${d}"/>` + q(-13.6, -4.6, -9.7, -3.7, 'court') + q(-13.6, 3.7, -6, 4.6, 'court') + q(-13.6, -3.7, -12.7, 3.7, 'court');
    return s + glow(K, 5.6, 1.6, 2.6) + glow(K, 1.2, 5.4, 2.6) + glow(K, -4.8, 1.5, 2.4) + `<g>${[[5.6, 1.6], [1.2, 5.4], [-4.8, 1.5]].map(([x, y]) => { const [a, b] = K.P(x, y, .1); return `<ellipse class="spot w" cx="${f2(a)}" cy="${f2(b)}" rx=".28" ry=".16"/>`; }).join('')}</g>`;
  };
  return { mods: M, ground, lc: [-2.62, .12], z0: 0, top: [-3, 0, 9.4], label: 'Nikolaikapelle', h: 10, len: 14.6 };
});
