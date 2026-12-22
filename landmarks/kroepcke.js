/* Kröpcke-Uhr (Nachbau 1977 der Uhr von 1885) – Modul v2 nach Fotos (Wikimedia Commons, ref/mitte2/kroepcke_*, ref/kroepcke/).
   Lokal: x Ost, y Süd, z Höhe, Gelände z = 1. Maße aus dem Foto geschätzt (Sockelplatte 4,2 m, Tisch 3 m, Schaft 2 m, Gesamthöhe ≈ 7,6 m).
   Steinplatte · vier Balusterfüße · profilierter Tisch · Schaft mit Ecksäulchen und hinterleuchteten Glasfeldern · Uhrengeschoss mit Rundgiebeln · gerippte Haube · Kugel und Zierspitze. */
ISO.landmark('kroepcke', H => {
  const { f2, lathe, wins } = H, Z0 = 1, C = 2.1, M = [];
  const all = f => ({ S: f, E: f, N: f, W: f });
  const b = (K, r, z, h, d = {}, m = 'iron') => K.box(C - r, C - r, Z0 + z, 2 * r, 2 * r, h, m, d);
  const quad = (K, r0, r1, z0, z1, seams = 0) => [[-1, -1, 1, -1], [1, -1, 1, 1], [1, 1, -1, 1], [-1, 1, -1, -1]].map(([a, c, d, e]) => {
    const p = (r, t, z) => [C + r * (a + (d - a) * t), C + r * (c + (e - c) * t), Z0 + z];
    let x = ''; for (let i = 1; i < seams; i++) x += K.path([p(r0, i / seams, z0), p(r1, i / seams, z1)]);
    return K.face([p(r0, 0, z0), p(r0, 1, z0), p(r1, 1, z1), p(r1, 0, z1)], 'iron', x ? `<path class="gz" d="${x}"/>` : '');
  }).join('');
  M.push({ id: 'ku', fp: [0, 0, 2 * C, 2 * C], draw: K => {
    let s = b(K, 2.1, 0, .22, {}, 'rs') + b(K, 1.45, .22, .16);
    // vier Balusterfüße, hinten zuerst
    [[-1, -1], [1, -1], [-1, 1], [1, 1]].sort((p, q) => K.depth(...p) - K.depth(...q)).forEach(([x, y]) => {
      s += lathe(K, C + x, C + y, [[Z0 + .38, .36], [Z0 + .5, .36], [Z0 + .56, .2], [Z0 + .72, .3], [Z0 + .86, .2], [Z0 + .95, .34], [Z0 + 1.05, .36]], 'iron', 2, [1, 4]); });
    s += b(K, 1.35, 1.02, .1) + b(K, 1.5, 1.12, .14) + b(K, 1.28, 1.26, .14) + quad(K, 1.2, 1.02, 1.4, 1.62);
    // Schaft: hinterleuchtetes Glasfeld mit Plakat, Ecksäulchen
    const shaft = (len, h) => `<rect class="iron sd" x=".3" y=".2" width="${f2(len - .6)}" height="${f2(h - .4)}"/>` + wins(`<rect class="wn hi" data-f="0" x=".42" y=".32" width="${f2(len - .84)}" height="${f2(h - .64)}"/>`)
      + `<path class="mul" d="M${f2(len / 2)} .32V${f2(h - .32)}M.42 ${f2(h * .5)}H${f2(len - .42)}"/><path class="gz" d="M.1 .1V${f2(h - .1)}M.2 .1V${f2(h - .1)}M${f2(len - .1)} .1V${f2(h - .1)}M${f2(len - .2)} .1V${f2(h - .1)}M.02 ${f2(h * .3)}h.26M.02 ${f2(h * .7)}h.26M${f2(len - .28)} ${f2(h * .3)}h.26M${f2(len - .28)} ${f2(h * .7)}h.26"/>`;
    s += b(K, .92, 1.62, 2.35, all(shaft)) + b(K, 1.06, 3.97, .12) + b(K, 1.14, 4.09, .1);
    // Uhrengeschoss: vier Zifferblätter, Rundgiebel über jedem Blatt
    const cl = (len, h) => { const m = len / 2, y = .66; let t = ''; for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; t += `M${f2(m + .42 * Math.sin(a))} ${f2(y - .42 * Math.cos(a))}L${f2(m + .52 * Math.sin(a))} ${f2(y - .52 * Math.cos(a))}`; }
      return `<path class="gz" d="M.08 .1V${f2(h)}M${f2(len - .08)} .1V${f2(h)}"/><g class="clk"><circle class="iron sd" cx="${f2(m)}" cy="${y}" r=".7"/><circle class="clockface" cx="${f2(m)}" cy="${y}" r=".57"/><path class="mul" d="${t}"/>`
        + [['h', .3], ['m', .46]].map(([k, l]) => `<line class="hand" data-h="${k}" data-cx="${f2(m)}" data-cy="${y}" data-l="${l}" x1="${f2(m)}" y1="${y}" x2="${f2(m)}" y2="${f2(y - l)}"/>`).join('') + '</g>'; };
    s += b(K, .95, 4.19, 1.3, all(cl));
    const g = (len) => `<path class="iron fr" d="M-.12 .1H.1A${f2(len / 2 - .1)} ${f2(len / 2 - .22)} 0 0 1 ${f2(len - .1)} .1H${f2(len + .12)}V-.06H${f2(len - .02)}A${f2(len / 2 + .02)} ${f2(len / 2 - .02)} 0 0 0 .02 -.06H-.12Z"/>`;
    // Haube hinter den Giebeln, dann die Giebel
    s += quad(K, 1.02, .98, 5.49, 5.85) + b(K, 1.08, 5.85, .1) + quad(K, .98, .9, 5.95, 6.2, 5) + quad(K, .9, .66, 6.2, 6.45, 5) + quad(K, .66, .3, 6.45, 6.6, 5);
    [[-1, -1, -1, 1], [-1, 1, 1, 1], [1, 1, 1, -1], [1, -1, -1, -1]].forEach(([a, c, d, e]) => { s += K.wall([C + a, C + c], [C + d, C + e], Z0 + 5.08, Z0 + 5.081, 'iron', g); });
    // Vasen an den Ecken, Kugel, Zierspitze
    s += lathe(K, C, C, [[Z0 + 6.6, .3], [Z0 + 6.72, .14], [Z0 + 6.8, .12]], 'iron', 0) + lathe(K, C, C, [[Z0 + 6.78, .1], [Z0 + 6.86, .24], [Z0 + 6.98, .29], [Z0 + 7.1, .24], [Z0 + 7.18, .1]], 'iron', 3, [2]);
    const p = K.P(C, C, Z0 + 7.16), k = K.s;
    s += `<g transform="matrix(${f2(k)} 0 0 ${f2(k)} ${f2(p[0])} ${f2(p[1])})"><path class="gz" stroke-width="1" d="M0 0V-1.1M-.22 -.42H.22M-.15 -.27L.15 -.57M.15 -.27L-.15 -.57"/><circle class="lant" cx="0" cy="-.42" r=".09"/></g>`;
    return s;
  } });
  return { mods: M, lc: [C, C], z0: 0, top: [C, C, 9], pin: [C, C, 10.6], label: 'Kröpcke-Uhr', h: 8.2, len: 4.2 };
});
