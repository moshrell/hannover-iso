/* tools/scene.js — baut die ganze Karte als SVG (Abend, alles an). Nur zum Vorrendern der Kacheln (tools/render-tiles.mjs), nicht für die Website. */
(() => {
  'use strict';
  const { C, S, f2 } = ISO, D = window.MITTE;
  const FACTS = {
    neuesRathaus: 'Erbaut 1901–1913 am Maschteich, Kuppel 97,73 m, Bogenaufzug bis zur Aussicht.',
    marktkirche: 'Backsteingotik aus dem 14. Jahrhundert, Turm 97 m – Wahrzeichen der Altstadt.',
    altesRathaus: 'Ältestes Profangebäude der Stadt (ab 1410), Treppengiebel mit glasierten Friesen.',
    leineschloss: 'Ehemaliges Residenzschloss an der Leine, seit 1962 Sitz des Niedersächsischen Landtags.',
  };
  const LM_OFF = { leineschloss: 0, altesRathaus: .35, marktkirche: .7, neuesRathaus: 1.0 };

  /* ---------- Rahmen ---------- */
  const [X0, X1, Y0, Y1] = D.ext;
  const pr = (x, y, z = 0) => [(x - y) * C, (x + y) * S - z];
  let bx0 = 1e9, bx1 = -1e9, by0 = 1e9, by1 = -1e9;
  const [F0, F1, G0, G1] = D.frame || D.ext;            // fester Ursprung des Kachelrasters (data/bbox.json → frame)
  [[F0, G0], [F1, G0], [F0, G1], [F1, G1]].forEach(([x, y]) => { const [a, b] = pr(x, y); bx0 = Math.min(bx0, a); bx1 = Math.max(bx1, a); by0 = Math.min(by0, b); by1 = Math.max(by1, b); });
  by0 -= 120;
  const VW = bx1 - bx0, VH = by1 - by0;
  const toV = ([a, b]) => [a - bx0, b - by0];             // Bild → Pixel in der Welt-Ebene
  const pth = (flat, z = 0, close = true) => { let d = ''; for (let i = 0; i < flat.length; i += 2) { const [a, b] = pr(flat[i], flat[i + 1], z); d += (i ? 'L' : 'M') + f2(a) + ' ' + f2(b); } return d + (close ? 'Z' : ''); };

  /* ---------- Fenstermuster für die Grundbebauung (4 Varianten, beleuchtete Fenster) ---------- */
  function patterns() {
    let s = ''; ISO.setSeed(21);
    for (let v = 0; v < 4; v++) {
      s += `<pattern id="wp${v}" patternUnits="userSpaceOnUse" width="16" height="9.9">`;
      for (let r = 0; r < 3; r++) for (let c = 0; c < 5; c++) {
        const q = ISO.rnd(); if (q < .38) continue;
        s += `<rect x="${f2(c * 3.2 + .95)}" y="${f2(r * 3.3 + .8)}" width="1.3" height="1.75" fill="${q > .9 ? '#FFF2C8' : q > .62 ? '#FFE7A3' : '#E3BF78'}" opacity="${q > .5 ? .95 : .7}"/>`;
      }
      s += '</pattern>';
    }
    return s;
  }

  /* ---------- Gebäude aus OSM als Prismen ---------- */
  const CENTER = [-40, 160];
  function building(i) {
    const [p, h, m, rf] = D.b[i], n = p.length / 2;
    const he = rf ? rf[1] : h;                       // Traufhöhe (bei Dach) bzw. Gesamthöhe
    let area = 0; for (let k = 0; k < n; k++) { const j = (k + 1) % n; area += p[2 * k] * p[2 * j + 1] - p[2 * j] * p[2 * k + 1]; }
    let s = '', cx = 0, cy = 0;
    for (let k = 0; k < n; k++) {
      const j = (k + 1) % n;
      // Außennormale: bei positiver Fläche (y nach Süden) zeigt (dy, −dx) nach außen → Wand von R nach L zeichnen
      const [Lx, Ly, Rx, Ry] = area > 0 ? [p[2 * j], p[2 * j + 1], p[2 * k], p[2 * k + 1]] : [p[2 * k], p[2 * k + 1], p[2 * j], p[2 * j + 1]];
      cx += p[2 * k]; cy += p[2 * k + 1];
      const dx = Rx - Lx, dy = Ry - Ly, len = Math.hypot(dx, dy); if (len < .3) continue;
      const nx = -dy / len, ny = dx / len; if (nx + ny <= 1e-6) continue;
      const ux = dx / len, uy = dy / len, o = pr(Lx, Ly, he);
      const t = `matrix(${f2((ux - uy) * C)} ${f2((ux + uy) * S)} 0 1 ${f2(o[0])} ${f2(o[1])})`;
      s += `<rect class="gw ${ny >= nx ? 'fr' : 'sd'}" transform="${t}" width="${f2(len)}" height="${f2(he)}"/>`;
      if (he >= 5 && len >= 3) s += `<rect class="gwin" transform="${t}" width="${f2(len)}" height="${f2(he - 2.4)}" fill="url(#wp${i % 4})"/>`;
    }
    cx /= n; cy /= n;
    const dist = Math.hypot(cx - CENTER[0], cy - CENTER[1]);
    return `<g class="hb${m === 'b' ? ' b' : ''}" data-w="${f2(dist)}">${s}${rf ? roof(rf) : `<path class="gt" d="${pth(p, h)}"/>`}</g>`;
  }
  // Sattel- (1) und Walmdach (2) über dem kleinsten umschließenden Rechteck; First entlang der Längsseite
  function roof([kind, he, rh, cx, cy, th, w, d]) {
    const co = Math.cos(th), si = Math.sin(th), Pt = (u, v, z) => [cx + u * co - v * si, cy + u * si + v * co, z];
    const a = w / 2, b = d / 2, top = he + rh, r = kind === 2 ? Math.max(0, a - b) : a;
    const c = [Pt(-a, -b, he), Pt(a, -b, he), Pt(a, b, he), Pt(-a, b, he)], r0 = Pt(-r, 0, top), r1 = Pt(r, 0, top);
    const faces = kind === 2
      ? [[c[0], c[1], r1, r0, 'gr'], [c[1], c[2], r1, 'gr'], [c[2], c[3], r0, r1, 'gr'], [c[3], c[0], r0, 'gr']]
      : [[c[0], c[1], r1, r0, 'gr'], [c[2], c[3], r0, r1, 'gr'], [c[1], c[2], r1, 'gw'], [c[3], c[0], r0, 'gw']];
    let out = '';
    faces.map(f => { const cls = f.pop(); let nx = 0, ny = 0, nz = 0;
      for (let k = 0; k < f.length; k++) { const A = f[k], B = f[(k + 1) % f.length]; nx += (A[1] - B[1]) * (A[2] + B[2]); ny += (A[2] - B[2]) * (A[0] + B[0]); nz += (A[0] - B[0]) * (A[1] + B[1]); }
      if (nz < 0) { nx = -nx; ny = -ny; nz = -nz; }
      return { f, cls, vis: nx + ny + nz > 1e-6, sh: ny >= nx ? 'fr' : 'sd', dep: f.reduce((q, P) => q + P[0] + P[1], 0) / f.length }; })
      .filter(o => o.vis && !(o.f.length === 3 && Math.abs(r) < 1e-6 && kind === 1)).sort((x, y) => x.dep - y.dep)
      .forEach(o => { out += `<path class="${o.cls} ${o.sh}" d="M${o.f.map(P => pr(...P).map(f2).join(' ')).join('L')}Z"/>`; });
    return out;
  }
  const tree = i => { const x = D.tr[2 * i], y = D.tr[2 * i + 1], a = pr(x, y, 0), b = pr(x, y, 4.5), c = pr(x, y, 7.6);
    return `<path class="tk" d="M${f2(a[0])} ${f2(a[1])}L${f2(b[0])} ${f2(b[1])}"/><circle class="tc" cx="${f2(c[0])}" cy="${f2(c[1])}" r="3.6"/>`; };

  /* ---------- Wahrzeichen an ihren Platz ---------- */
  const LMS = {};
  function landmark(name) {
    const L = D.lm[name], def = ISO.LM[name](ISO.H);
    const fit = Math.min(1.4, Math.max(.85, Math.max(L.w, L.d) / def.len));
    const r = ISO.drawLandmark(name, { cx: L.cx, cy: L.cy, phi: L.phi, s: fit });
    LMS[name] = { K: r.K, def: r.def };
    return `<g class="lm" data-b="${name}" data-o="${LM_OFF[name] || 0}">${r.svg}</g>`;
  }

  /* ---------- Szene: alle Teile vorab als Text mit Rechteck (Weltbild-Pixel); aufgebaut wird bereichsweise (ganze Stadt = sehr viele Teile) ---------- */
  const bbOf = (flat, zt = 0) => { let a0 = 1e9, a1 = -1e9, b0 = 1e9, b1 = -1e9;
    for (let i = 0; i < flat.length; i += 2) { const a = (flat[i] - flat[i + 1]) * C, b = (flat[i] + flat[i + 1]) * S; if (a < a0) a0 = a; if (a > a1) a1 = a; if (b < b0) b0 = b; if (b > b1) b1 = b; }
    return [a0 - bx0 - 2, b0 - zt - by0 - 2, a1 - bx0 + 2, b1 - by0 + 2]; };
  const DEFS = `<defs>
      <filter id="wglow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.1" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
      <filter id="bloom" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
      <linearGradient id="hallglow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE7A3" stop-opacity="0"/><stop offset=".5" stop-color="#FFE7A3" stop-opacity=".35"/><stop offset="1" stop-color="#FFE7A3" stop-opacity="0"/></linearGradient>
      ${patterns()}
    </defs>`;
  const GND = `<path class="gnd" d="${pth([X0, Y0, X1, Y0, X1, Y1, X0, Y1])}"/>`;
  const PK = D.pk.map(r => ({ s: `<path class="park" d="${pth(r)}"/>`, q: bbOf(r) }));
  const WA = D.wa.map(r => ({ s: `<path class="water" d="${pth(r)}"/>`, q: bbOf(r) }));
  const AR = (D.rd.area || []).map(r => ({ s: `<path class="area" d="${pth(r)}"/>`, q: bbOf(r) }));
  /* Flughafen: Vorfelder, Rollwege (blaue Lichter), Startbahnen (weiße Randlichter, Mittellinie, Schwelle grün / Ende rot) */
  const off = (l, o) => { const r = []; for (let i = 0; i < l.length; i += 2) { const a = Math.max(0, i - 2), b = Math.min(l.length - 2, i + 2), dx = l[b] - l[a], dy = l[b + 1] - l[a + 1], n = Math.hypot(dx, dy) || 1; r.push(l[i] - dy / n * o, l[i + 1] + dx / n * o); } return r; };
  const AW = [...(D.ap || []).map(r => ({ s: `<path class="apron" d="${pth(r)}"/>`, q: bbOf(r) })), ...(D.tw || []).map(l => ({ s: `<path class="twy" d="${pth(l, 0, false)}"/>`, q: bbOf(l, 20) })),
    ...(D.tw || []).map(l => ({ s: `<path class="twl" d="${pth(l, 0, false)}"/><path class="twb" d="${pth(off(l, 13), 0, false)}"/><path class="twb" d="${pth(off(l, -13), 0, false)}"/>`, q: bbOf(l, 20) })),
    ...(D.rw || []).map(([x0, y0, x1, y1, w]) => {
      const L = Math.hypot(x1 - x0, y1 - y0), ux = (x1 - x0) / L, uy = (y1 - y0) / L, h = w / 2, at = (t, o) => [x0 + ux * t - uy * o, y0 + uy * t + ux * o];
      let s = `<path class="rwy" d="${pth([...at(0, -h), ...at(L, -h), ...at(L, h), ...at(0, h)])}"/>`;
      [-h * .92, h * .92].forEach(o => { s += `<path class="rwe" d="${pth([...at(0, o), ...at(L, o)], 0, false)}"/>`; });
      let c = '', z = ''; for (let t = 80; t < L - 80; t += 60) c += pth([...at(t, 0), ...at(t + 30, 0)], 0, false);
      const bar = (t, d) => { for (let o = -h + 3; o <= h - 3; o += w > 30 ? 3.6 : 3) z += pth([...at(t, o), ...at(t + d * 28, o)], 0, false); };
      if (w > 30) { bar(8, 1); bar(L - 8, -1); }
      s += `<path class="rwc" d="${c}"/><path class="rwz" d="${z}"/>`;
      s += `<path class="rwg" d="${pth([...at(-2, -h), ...at(-2, h)], 0, false)}"/><path class="rwr" d="${pth([...at(L + 2, -h), ...at(L + 2, h)], 0, false)}"/>`;
      s += [-h, h].map(o => `<path class="rwh" d="${pth([...at(0, o * 1.06), ...at(L, o * 1.06)], 0, false)}"/><path class="rwb" d="${pth([...at(0, o * 1.06), ...at(L, o * 1.06)], 0, false)}"/>`).join('');
      return { s, q: bbOf([...at(-20, -40), ...at(L + 20, -40), ...at(L + 20, 40), ...at(-20, 40)]) };
    })];
  const RD = {}; ['f', 'd', 'p', 'c', 'b', 'a'].forEach(k => { RD[k] = (D.rd[k] || []).map(l => ({ d: pth(l, 0, false), q: bbOf(l) })); });
  const SEQ = D.seq.map(v => {
    if (typeof v === 'string') { const n = v.slice(2), L = D.lm[n], r = (L.w + L.d) * .9;   // Wahrzeichen: großzügiges Rechteck (Türme bis 300 m)
      return { s: landmark(n), q: bbOf([L.cx - r, L.cy - r, L.cx + r, L.cy - r, L.cx + r, L.cy + r, L.cx - r, L.cy + r], 320) }; }
    if (v >= 0) { const [p, h, , rf] = D.b[v]; return { s: building(v), q: bbOf(p, (rf ? rf[1] + rf[2] : h) + 2) }; }
    const i = -1 - v, x = D.tr[2 * i], y = D.tr[2 * i + 1]; return { s: tree(i), q: bbOf([x - 4, y - 4, x + 4, y + 4], 12) };
  });
  function render(r) {
    const hit = o => !r || !(o.q[2] < r[0] || o.q[0] > r[2] || o.q[3] < r[1] || o.q[1] > r[3]);
    let s = DEFS + `<g transform="translate(${f2(-bx0)} ${f2(-by0)})">` + GND;
    PK.forEach(o => { if (hit(o)) s += o.s; }); WA.forEach(o => { if (hit(o)) s += o.s; }); AR.forEach(o => { if (hit(o)) s += o.s; });
    AW.forEach(o => { if (hit(o)) s += o.s; });
    const dk = {}; Object.keys(RD).forEach(k => { dk[k] = RD[k].filter(hit).map(o => o.d).join(''); });
    ['f', 'd', 'p', 'c', 'b', 'a'].forEach(k => { if (dk[k]) s += `<path class="rd r-${k}" d="${dk[k]}"/>`; });
    // Straßenlaternen: Lichtpunkte entlang der Straßen
    ['c', 'b', 'a', 'p'].forEach((k, i) => { if (dk[k]) s += `<path class="rlh" data-d="${f2(i * .25)}" d="${dk[k]}"/><path class="rl" data-d="${f2(i * .25)}" d="${dk[k]}"/>`; });
    SEQ.forEach(o => { if (hit(o)) s += o.s; });
    return s + '</g>';
  }
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.setAttribute('viewBox', `0 0 ${f2(VW)} ${f2(VH)}`);
  svg.setAttribute('width', f2(VW)); svg.setAttribute('height', f2(VH));
  svg.setAttribute('role', 'img'); svg.setAttribute('aria-label', 'Isometrische Karte von Hannover am Abend');

  /* ---------- Rendermodus: ganze Szene, Ansicht von außen steuerbar ---------- */
  const stage = document.getElementById('stage');
  svg.setAttribute('class', 'rh lamps win lit crown instant');
  stage.appendChild(svg);
  const region = r => { svg.innerHTML = render(r); ISO.clock(svg); };
  /* Punkt für die Karte: höchster Punkt der gezeichneten Form (nicht die von Hand gesetzte Spitze `top`, die oft daneben liegt) */
  const pinOf = (name, K, def) => {
    if (def.pin) return toV(K.P(...def.pin));   // Modul legt den Punkt selbst fest: return { …, pin: [x, y, z] } in lokalen Metern (Mitte über dem Gebäude)
    const o = SEQ.find(q => typeof q.s === 'string' && q.s.startsWith(`<g class="lm" data-b="${name}"`));
    if (o) {
      const t = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); t.setAttribute('width', 10); t.setAttribute('height', 10);
      t.style.cssText = 'position:absolute;left:0;top:0;overflow:visible;visibility:hidden'; stage.appendChild(t); t.innerHTML = o.s;
      let best = null; const o0 = t.getBoundingClientRect();
      t.querySelectorAll('path,polygon,polyline,rect,circle,ellipse,line').forEach(e => {
        if (e.closest('defs,clipPath,mask,filter,pattern,symbol,marker')) return;
        const r = e.getBoundingClientRect(), b = { x: r.left - o0.left, y: r.top - o0.top, width: r.width, height: r.height };
        if (!(b.width > 0 || b.height > 0) || b.width > 120 || b.height > 400) return;   // große Boden-/Schattenflächen zählen nicht
        if (!best || b.y < best.y) best = { x: b.x + b.width / 2, y: b.y };
      });
      t.remove();
      if (best) return [best.x - bx0, best.y - by0];
    }
    return toV(K.P(...def.top));
  };
  const labels = Object.entries(LMS).map(([name, { K, def }]) => { const [x, y] = pinOf(name, K, def); return { name, label: def.label, x: +f2(x), y: +f2(y) }; });
  /* Uhren: Lage jeder sichtbaren Uhr (Matrix Wand → Weltbild). Die Kacheln zeigen leere Zifferblätter, die Zeiger zeichnet karte.js live. */
  function clocks() {
    const out = [];
    Object.keys(LMS).forEach(name => {
      const o = SEQ.find(q => q.s.startsWith(`<g class="lm" data-b="${name}"`)); if (!o || !o.s.includes('data-h="m"')) return;
      region(o.q);
      svg.querySelectorAll(`.lm[data-b="${name}"] .clk`).forEach(g => {
        const h = g.querySelector('[data-h="h"]'), m = g.querySelector('[data-h="m"]'); if (!h || !m) return;
        const M = svg.getScreenCTM().inverse().multiply(m.getScreenCTM()), x = +m.dataset.cx, y = +m.dataset.cy, X = M.a * x + M.c * y + M.e, Y = M.b * x + M.d * y + M.f, l = +m.dataset.l;
        svg.style.transform = `translate(${-X * 4 + 400}px, ${-Y * 4 + 400}px) scale(4)`;
        const hit = [[0, 0], [.4, 0], [-.4, 0], [0, .4], [0, -.4]].filter(([a, b]) => { const u = a * l, v = b * l, e = document.elementFromPoint(400 + (M.a * u + M.c * v) * 4, 400 + (M.b * u + M.d * v) * 4); return e && (e.closest('.clk') === g || (e.closest('.part') && e.closest('.part') === g.closest('.part') && !e.closest('.clk'))); }).length;   // offene Zifferblätter (Marktkirche): dahinter liegt die Wand desselben Bauteils
        svg.style.transform = '';
        if (hit < 4) { console.log('Uhr verdeckt', name, hit); return; }
        const cs = getComputedStyle(m); out.push({ n: name, m: [M.a, M.b, M.c, M.d, M.e, M.f].map(v => +v.toFixed(4)), x, y, h: +h.dataset.l, l, w: +Math.min(parseFloat(cs.strokeWidth), l * .24).toFixed(3), c: cs.stroke });
      });
    });
    return out;
  }
  window.SCENE = {
    VW, VH, labels, clocks,
    region,   // Bereich [x0, y0, x1, y1] in Weltbild-Pixeln aufbauen (nur Teile, die hineinragen)
    view(x, y, s) { svg.style.transform = `translate(${-x * s}px, ${-y * s}px) scale(${s})`; },
    ready: true,
  };
})();
