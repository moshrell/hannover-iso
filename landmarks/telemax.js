/* Telemax (Fernmeldeturm Hannover-Buchholz, 1992, 282 m) – Modul. Lokal: x Ost, y Süd, z Höhe, Gelände z = 1 (Z0).
   Quadratischer, leicht verjüngter weißer Betonschaft (Mitte bei 22/22), unten pyramidenförmiger grauer Sockel; der Schaft reicht
   bis unter die unterste Plattform, bei ≈ 118–135 m sitzt an ihm die helle Betriebskabine (nach Osten versetzt); darüber 7 gestapelte quadratische Plattformen
   (unten ≈ 32 m breit, oben ≈ 22 m) mit weißen Technikräumen und Untersicht; weißer Kopf mit Öffnungen, oben der rot-weiß gebänderte Antennenmast.
   Plattformzahl und Kabine nach Kadern v_03/v_05 und de.wikipedia (sieben Plattformen, 20-m-Kabine asymmetrisch). Maße geschätzt (siehe README). */
(() => {
  const Z0 = 1, C0 = 22;
  ISO.landmark('telemax', H => {
    const { f2, hl, winR, wins, lathe } = H, M = [], add = m => (M.push(m), m);
    const seam = (len, h) => hl(0, len, .2);
    const brace = (len, h) => { let d = ''; const n = Math.max(2, Math.round(len / 2.6)), st = len / n;
      for (let i = 0; i < n; i++) d += `M${f2(i * st)} 0L${f2(i * st + st / 2)} ${f2(h)}L${f2((i + 1) * st)} 0`; return `<path class="dt sl-d" d="${d}"/>`; };
    const slabDeco = (len, h) => hl(0, len, h * .5);
    const panel = (len, h) => `<path class="dt" d="M${f2(len * .12)} ${f2(h * .1)}H${f2(len * .88)}V${f2(h * .9)}H${f2(len * .12)}Z"/>` + hl(len * .12, len * .88, h * .5) + `<path class="dt" d="M${f2(len / 2)} ${f2(h * .1)}V${f2(h * .9)}"/>`;
    const cabinPanels = (len, h) => { let d = ''; for (let i = 1; i < 6; i++) d += `M${f2(len * i / 6)} ${f2(h * .05)}V${f2(h * .95)}`; for (let j = 1; j < 7; j++) d += `M${f2(len * .03)} ${f2(h * j / 7)}H${f2(len * .97)}`; return `<path class="dt" d="${d}"/>`; };
    const head = (len, h) => { let w = ''; for (let r = 0; r < 3; r++) for (let i = 0; i < 3; i++) w += `<rect class="wn${H.vari()}" data-f="3" x="${f2(len * (.14 + i * .29))}" y="${f2(h * (.12 + r * .29))}" width="${f2(len * .2)}" height="${f2(h * .2)}"/>`; return wins(w); };
    const cabin = (len, h) => wins(winR(len * .18, h * .3, len * .64, h * .42, 2));
    const box = (K, hw, z, h, mat, deco = {}) => K.box(C0 - hw, C0 - hw, Z0 + z, 2 * hw, 2 * hw, h, mat, deco);
    const all4 = d => ({ S: d, E: d, N: d, W: d });
    add({ id: 'tw', fp: [0, 0, 44, 44], draw: K => {
      let s = '';
      // Sockel: niedrige graue Pyramide (≈ 2,4 × Schaftbreite)
      const b = 9.6, t = 4.2, z1 = Z0, z2 = Z0 + 12, c = C0;
      [[[c - b, c - b], [c + b, c - b], [c + t, c - t], [c - t, c - t]], [[c + b, c - b], [c + b, c + b], [c + t, c + t], [c + t, c - t]],
        [[c + b, c + b], [c - b, c + b], [c - t, c + t], [c + t, c + t]], [[c - b, c + b], [c - b, c - b], [c - t, c - t], [c - t, c + t]]]
        .forEach(q => { s += K.face([[...q[0], z1], [...q[1], z1], [...q[2], z2], [...q[3], z2]], 'sl'); });
      // Schaft läuft ohne Lücke bis unter die unterste Plattform (Google Earth 331°, Neigung 75°: links neben der Kabine ist er bis oben zu sehen)
      const segs = 10, zs = 11, ze = 138, dz = (ze - zs) / segs, HW = z => 5.9 - (z - zs) * .005;
      for (let i = 0; i < segs; i++) { const z = zs + i * dz; s += box(K, HW(z), z, dz + .05, 'pl', all4(seam)); if (i === 6) s += box(K, HW(z) + 1.1, z + dz - .6, .8, 'pl'); }
      // Betriebskabine: heller Würfel mit Paneelraster, sitzt fest am Schaft (nach Osten versetzt, vorn 1,7 m vorstehend) und stößt oben an die Plattform
      s += K.box(C0 - 1.4, C0 - 7.5, Z0 + 118, 15.2, 15, 17.4, 'pl', all4(cabinPanels));
      // Auskragung unter der untersten Plattform
      s += K.box(C0 - 5.6, C0 - 7.8, Z0 + 135.4, 19.8, 15.6, 3, 'sl', all4(brace));
      // 7 Plattformen: unten die breite Antennenplattform, darüber sechs schmalere; je weißer Technikraum, Unterzüge, Platte mit Geländer
      const P0 = 138, PITCH = 10.6;
      for (let i = 0; i < 7; i++) {
        const zb = P0 + i * PITCH, hp = i ? 11.6 - i * .5 : 16;
        s += box(K, 5.4 - i * .1, zb, 7.2, 'pl', all4(cabin));
        s += box(K, hp * .8, zb + 7.2, 1.6, 'sl', all4(brace));
        s += box(K, hp, zb + 8.8, 1.8, 'pl', all4(slabDeco));
        if (!i) s += box(K, 9, zb + 10.6, .8, 'pl');
      }
      // weißer Kopf mit Öffnungen
      s += box(K, 4.9, P0 + 7 * PITCH, 14, 'pl', all4(head));
      // Antennenmast: rot-weiß gebändert, oben dünner (Fotos Telemax 01/02), insgesamt 282 m
      const zk = P0 + 7 * PITCH + 14, ST = (ze0, ze1, r0, r1, n) => { let q = ''; for (let i = 0; i < n; i++) { const a = ze0 + (ze1 - ze0) * i / n, b = ze0 + (ze1 - ze0) * (i + 1) / n, r = t => r0 + (r1 - r0) * t; const pf = [[Z0 + a, r(i / n)], [Z0 + b, r((i + 1) / n)]]; q += lathe(K, C0, C0, pf, i % 2 ? 'pl' : 'tl', 0, []) + H.round(K, C0, C0, pf, 3, .13); } return q; };
      s += lathe(K, C0, C0, [[Z0 + zk, 2.4], [Z0 + zk + 2, 2.2]], 'pl', 0, []) + ST(zk + 2, zk + 34, 2, 1.7, 7) + ST(zk + 34, 279, 1.05, .7, 6);
      s += `<path class="dt" d="${K.path([[C0, C0, Z0 + 279], [C0, C0, Z0 + 281]])}"/>`;
      // Flugsicherungslichter
      [[zk + 34, 1.6], [279.5, 1.6]].forEach(([z, r]) => { const p = K.P(C0, C0, Z0 + z); s += `<g class="wins"><circle class="wn hi" data-f="4" cx="${f2(p[0])}" cy="${f2(p[1])}" r="${r}"/></g>`; });
      return s;
    } });
    return { mods: M, lc: [C0, C0], z0: 0, top: [C0, C0, Z0 + 281], pin: [C0, C0, Z0 + 286], label: 'Telemax', h: 282, len: 44 };
  });
})();
