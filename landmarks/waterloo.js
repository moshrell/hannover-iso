/* Waterloosäule (Georg Ludwig Friedrich Laves, 1826–1832) – Modul v2 nach Fotos (Wikimedia Commons, ref/mitte2/, ref/waterloo/).
   Lokal: x Ost, y Süd, z Höhe, Gelände z = 1. Gesamthöhe ≈ 46 m; Maße aus Foto waterloo_2 abgenommen (Sockel 6,6 m breit, Schaft Ø 4 m).
   Stufen, geböschter Sockelfuß, Postament mit Bronzetür, Inschrift und Nischen mit Kanonenrohren, kannelierter dorischer Schaft, Plattform mit Gitter, Zylinder, Kugel und Viktoria mit Kranz. */
ISO.landmark('waterloo', H => {
  const { f2, hl, lathe } = H, Z0 = 1, C = 5, M = [];
  const b = (K, r, z, h, m, d = {}, top = true) => K.box(C - r, C - r, Z0 + z, 2 * r, 2 * r, h, m, d, top);
  const all = f => ({ S: f, E: f, N: f, W: f });
  const frus = (K, r0, r1, z0, z1, m) => [[-1, -1, 1, -1], [1, -1, 1, 1], [1, 1, -1, 1], [-1, 1, -1, -1]].map(([a, c, d, e]) => K.face([[C + a * r0, C + c * r0, Z0 + z0], [C + d * r0, C + e * r0, Z0 + z0], [C + d * r1, C + e * r1, Z0 + z1], [C + a * r1, C + c * r1, Z0 + z1]], m)).join('');
  M.push({ id: 'ws', fp: [0, 0, 10, 10], draw: K => {
    const door = (len, h) => {
      const m = len / 2, n = x => `<path class="lv" d="M${f2(x - .42)} 4.3V1.6A.42 .42 0 0 1 ${f2(x + .42)} 1.6V4.3Z"/><path class="brz" d="M${f2(x - .16)} 4.2L${f2(x - .1)} 1.7H${f2(x + .1)}L${f2(x + .16)} 4.2Z"/>`;
      return `<rect class="dt" x="${f2(m - 1.35)}" y=".5" width="2.7" height="1.3"/><path class="dt" d="M${f2(m - 1.1)} .85H${f2(m + 1.1)}M${f2(m - .8)} 1.2H${f2(m + .8)}M${f2(m - 1.2)} 2.15H${f2(m + 1.2)}"/>`
        + `<rect class="glb fr" x="${f2(m - .72)}" y="2.5" width="1.44" height="${f2(h - 2.5)}"/><path class="dt" d="M${f2(m)} 2.5V${f2(h)}M${f2(m - .72)} 3.6h1.44"/>` + n(.95) + n(len - .95);
    };
    let s = b(K, 4.9, 0, .28, 'rs') + b(K, 4.45, .28, .28, 'rs') + b(K, 4, .56, .28, 'rs');
    s += frus(K, 3.55, 3.15, .84, 1.9, 'rs') + b(K, 3, 1.9, 4.7, 'st', all(door)) + b(K, 3.15, 6.6, .35, 'st') + b(K, 3.45, 6.95, .3, 'st') + b(K, 3.1, 7.25, .5, 'st');
    // Säulenfuß und kannelierter Schaft: linke/rechte Hälfte heller/dunkler, Kanneluren zum Rand hin dichter
    s += lathe(K, C, C, [[Z0 + 7.75, 2.5], [Z0 + 8.3, 2.55], [Z0 + 8.7, 2.2]], 'st fr', 0);
    const zb = Z0 + 8.7, zt = Z0 + 34.8, r0 = 2.05, r1 = 1.75;
    s += lathe(K, C, C, [[zb, r0], [zt, r1]], 'st fr', 0);
    const side = (a0, a1, cls, op) => { const p = []; for (let i = 0; i <= 10; i++) { const a = a0 + (a1 - a0) * i / 10; p.push([C + r0 * Math.cos(a), C + r0 * Math.sin(a), zb]); } for (let i = 10; i >= 0; i--) { const a = a0 + (a1 - a0) * i / 10; p.push([C + r1 * Math.cos(a), C + r1 * Math.sin(a), zt]); } return `<path class="${cls}" stroke="none" opacity="${op}" d="${K.path(p)}Z"/>`; };
    const v = Math.atan2(K.view[1], K.view[0]);
    s += side(v - 1.5, v - .35, 'st sd', .55) + side(v - 1.5, v - .85, 'st sd', .6);
    let fl = ''; for (let i = 0; i < 20; i++) { const a = v - Math.PI / 2 + Math.PI * (i + .5) / 20; fl += K.path([[C + r0 * Math.cos(a), C + r0 * Math.sin(a), zb + .5], [C + r1 * Math.cos(a), C + r1 * Math.sin(a), zt - .5]]); }
    s += `<path class="dt" opacity=".7" d="${fl}"/>`;
    // Trommelfugen
    let dr = ''; for (let z = zb + 2.6; z < zt - 1; z += 2.6) { const r = r0 + (r1 - r0) * (z - zb) / (zt - zb), p = []; for (let j = 0; j <= 16; j++) { const a = v - 1.55 + 3.1 * j / 16; p.push([C + r * Math.cos(a), C + r * Math.sin(a), z]); } dr += K.path(p); }
    s += `<path class="dt" opacity=".3" d="${dr}"/>`;
    // Kapitell mit Eierstab, Plattform, Gitter
    s += lathe(K, C, C, [[zt, 1.8], [zt + .35, 1.95], [zt + .5, 1.8], [zt + 1.5, 2.6]], 'st fr', 10, [1]);
    s += b(K, 2.75, 35.3, .7, 'st', all(l => hl(0, l, .3)));
    const rail = (len, h) => { let d = `M0 .05H${f2(len)}M0 ${f2(h * .35)}H${f2(len)}`; for (let u = 0; u <= len + .01; u += len / 9) d += `M${f2(u)} .05V${f2(h)}`; return `<path class="dt" d="${d}"/>`; };
    const zR = Z0 + 36, w = (L, R, front) => { const nx = -(R[1] - L[1]), ny = R[0] - L[0]; return (K.facing(nx, ny) > 0) === front ? K.g(K.plane([L[0], L[1], zR + 1.1], [(R[0] - L[0]) / 5.3, (R[1] - L[1]) / 5.3, 0], [0, 0, -1]), rail(5.3, 1.1)) : ''; };
    const q = 2.65, cs = [[C - q, C - q], [C - q, C + q], [C + q, C + q], [C + q, C - q]], ring = fr => cs.map((c, i) => w(c, cs[(i + 1) % 4], fr)).join('');
    s += ring(false) + lathe(K, C, C, [[Z0 + 36, 1.65], [Z0 + 38.4, 1.6]], 'st fr', 0) + side2(K) + lathe(K, C, C, [[Z0 + 38.4, 1.8], [Z0 + 38.75, 1.8], [Z0 + 39.5, .95], [Z0 + 39.7, .75]], 'st fr', 0) + ring(true);
    s += lathe(K, C, C, [[Z0 + 39.6, .2], [Z0 + 39.9, .62], [Z0 + 40.3, .72], [Z0 + 40.7, .55], [Z0 + 40.95, .15]], 'cu', 0);
    // Viktoria: Gewand, ausgebreitete Flügel, erhobener Arm mit Lorbeerkranz
    const p = K.P(C, C, Z0 + 40.8), k = K.s;
    s += `<g transform="matrix(${f2(k)} 0 0 ${f2(k)} ${f2(p[0])} ${f2(p[1])})">`
      + `<path class="cu sd" d="M.25 -3.3C1 -4.6 1.9 -5.2 2.5 -5.3C2.3 -4.4 2.1 -3.4 1.3 -2.6C1 -2.3 .6 -2.2 .3 -2.4Z"/><path class="cu sd" d="M-.1 -3.2C-.7 -4.3 -1.3 -4.7 -1.9 -4.8C-1.8 -4 -1.5 -3 -.9 -2.5C-.6 -2.3 -.3 -2.3 -.1 -2.4Z"/>`
      + `<path class="cu" d="M-.75 .1C-.7 -.7 -.45 -1.5 -.35 -2.1C-.5 -2.6 -.4 -3.2 -.15 -3.4C-.35 -3.7 -.25 -4.15 .05 -4.15C.38 -4.15 .45 -3.75 .25 -3.45C.55 -3.2 .55 -2.6 .4 -2.1C.6 -1.4 .95 -.7 .95 .1Z"/>`
      + `<path class="cu" d="M-.3 -3.15C-.75 -3.5 -.95 -4.2 -.85 -4.95L-.62 -4.9C-.65 -4.3 -.4 -3.75 0 -3.4Z"/><circle class="dt cu-d" cx="-.72" cy="-5.35" r=".48" stroke-width="1.4"/>`
      + `<path class="dt cu-d" d="M0 -2.1C-.1 -1.4 -.3 -.7 -.35 0M.25 -2.1C.35 -1.4 .5 -.6 .55 0M.5 -3.2C1.1 -3.9 1.8 -4.5 2.2 -4.7M.6 -2.8C1.2 -3.2 1.6 -3.6 1.9 -4"/></g>`;
    return s;
  } });
  // kleine Schattenseite des oberen Zylinders
  function side2(K) { const v = Math.atan2(K.view[1], K.view[0]), p = []; for (const [z, r, dir] of [[36, 1.65, 1], [38.4, 1.6, -1]]) for (let i = 0; i <= 6; i++) { const t = dir > 0 ? i / 6 : 1 - i / 6, a = v - 1.5 + 1.1 * t; p.push([C + r * Math.cos(a), C + r * Math.sin(a), Z0 + z]); } return `<path class="st sd" stroke="none" opacity=".7" d="${K.path(p)}Z"/>`; }
  return { mods: M, lc: [C, C], z0: 0, top: [C, C, 47], pin: [C, C, 50], label: 'Waterloosäule', h: 47, len: 6.8 };
});
