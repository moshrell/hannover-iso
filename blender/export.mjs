// Zeichnung → 3D: führt die Module aus landmarks/all.js mit einem „mitschreibenden“ Kern aus und speichert echte 3D-Flächen je Gebäude (blender/out/<name>.json, Weltkoordinaten der Karte: x Ost', y Süd', z Höhe).
// Aufruf: CHROME=… node blender/export.mjs [name,name…]
import { chromium } from 'playwright';
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import path from 'node:path'; import { fileURLToPath } from 'node:url';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), out = process.env.OUT || path.join(root, 'blender/out'); mkdirSync(out, { recursive: true });
let core = readFileSync(path.join(root, 'core/iso-core.js'), 'utf8');
const sub = (a, b) => { if (!core.includes(a)) throw new Error('Kern geändert, Stelle fehlt: ' + a.slice(0, 60)); core = core.replace(a, b); };
// Projektion: jeder direkt projizierte Punkt und jeder 3D-Pfad wird gemerkt
sub("const P = (x, y, z) => { const [X, Y, ZZ] = W(x, y, mirror ? 2 * zw - z : z); return [(X - Y) * C, (X + Y) * S - ZZ]; };",
  "const P0 = (x, y, z) => { const [X, Y, ZZ] = W(x, y, z); return [(X - Y) * C, (X + Y) * S - ZZ]; }; const P = (x, y, z) => { const r = P0(x, y, z); const w3 = W(x, y, z); REC.pts.push([r[0], r[1], w3]); REC.key.set(f2(r[0]) + ' ' + f2(r[1]), w3); return r; };");
sub("const path = pts => 'M' + pts.map(p => P(...p).map(f2).join(' ')).join('L');", "const path = pts => { const d = 'M' + pts.map(p => P0(...p).map(f2).join(' ')).join('L'); REC.paths.set(d, pts.map(p => W(...p))); return d; };");
sub("const plane = (O, U, V) => {", "const plane = (O, U, V) => { const o3 = W(...O), dir = v => { const [a, b] = rotN(v[0], v[1]); return [a * s, b * s, v[2] * s]; }; REC.planes.push({ o: o3, u: dir(U), v: dir(V) }); return 'p3:' + (REC.planes.length - 1); };\n    const planeOld = (O, U, V) => {");
sub("const facing = (nx, ny, nz = 0) => { const [a, b] = rotN(nx, ny); return a + b + nz; };", "const facing = () => 1;");
sub("const wallVisible = (L, R) => { const dx = R[0] - L[0], dy = R[1] - L[1]; return facing(-dy, dx) > 1e-6; };", "const wallVisible = () => true;");
sub("window.ISO = {", `const lathe3 = (K, cx, cy, prof, cls, ribs = 0, rings = []) => { const c = K.W(cx, cy, 0); REC.lathes.push({ c: [c[0], c[1]], prof: prof.map(([z, r]) => [K.W(cx, cy, z)[2], r * K.s]), cls, ribs, rings }); return '<g data-lathe="' + (REC.lathes.length - 1) + '"/>'; };
  H.lathe = lathe3; H.round = () => '';
  window.ISO = {`);
const mitte = readFileSync(path.join(root, 'data/mitte.js'), 'utf8').split('window.MITTE=')[1].replace(/;\s*$/, ''), M = JSON.parse(mitte);
const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {}), p = await b.newPage();
p.on('pageerror', e => console.error('pageerror', e.message));
await p.goto('about:blank');
await p.evaluate(() => { window.REC = { pts: [], paths: new Map(), key: new Map(), planes: [], lathes: [], lofts: [] }; });
// Module, die runde Körper als Umriss im Bildraum zeichnen, bekommen hier echte Drehkörper bzw. Hüllen aus Ringen
let lm = readFileSync(path.join(root, 'landmarks/all.js'), 'utf8');
const lsub = (a, b) => { if (!lm.includes(a)) throw new Error('Modul geändert: ' + a.slice(0, 70)); lm = lm.replace(a, b); };
lsub("const solid = (K, prof, cls, cap, lit = 'fr') => {", "const solid = (K, prof, cls, cap, lit = 'fr') => { return H.lathe(K, CX, CY, prof.map(([z, r]) => [Z0 + z, r]), cls + ' ' + lit);");
lsub("const cyl = (K, cx, cy, prof, cls, cap) => {", "const cyl = (K, cx, cy, prof, cls, cap) => { return H.lathe(K, cx, cy, prof.map(([z, r]) => [Z0 + z, r]), cls + ' fr');");
lsub("const body = R => R.slice(1).map((r, i) => hullP([...disc(...R[i]), ...disc(...r)])).join('');", "const ring3 = (s, o, z, r) => Array.from({ length: 16 }, (_, i) => { const t = i / 16 * 2 * Math.PI, q = at(s, o + r * Math.cos(t), z + r * Math.sin(t)); return K.W(...q); }), loft = R => { REC.lofts.push(R.map(q => ring3(...q))); return 'LOFT' + (REC.lofts.length - 1); }, body = loft;");
lsub("c = hullP([...disc(12.2, g * 5.7, 1.9, 1.15), ...disc(16.4, g * 5.7, 2.1, .85)]);", "c = loft([[12.2, g * 5.7, 1.9, 1.15], [16.4, g * 5.7, 2.1, .85]]);");
await p.addScriptTag({ content: core }); await p.addScriptTag({ content: lm });
const names = process.argv[2] ? process.argv[2].split(',') : Object.keys(M.lm);
for (const n of names) {
  const r = await p.evaluate(({ n, L }) => {
    const f2 = v => (+v).toFixed(2);
    window.REC.pts = []; REC.key.clear(); REC.lofts = []; REC.paths.clear(); REC.planes = []; REC.lathes = [];
    const def0 = ISO.LM[n](ISO.H), fit = Math.min(1.4, Math.max(.85, Math.max(L.w, L.d) / def0.len));
    REC.pts = []; REC.key.clear(); REC.lofts = []; REC.paths.clear(); REC.planes = []; REC.lathes = [];
    const { svg } = ISO.drawLandmark(n, { cx: L.cx, cy: L.cy, phi: L.phi, s: fit });
    const doc = new DOMParser().parseFromString('<svg xmlns="http://www.w3.org/2000/svg">' + svg + '</svg>', 'image/svg+xml'), err = doc.querySelector('parsererror');
    if (err) return { error: err.textContent.slice(0, 200) };
    const probe = document.createElementNS('http://www.w3.org/2000/svg', 'path');
    // Pfad → Liste von Polylinien [[x,y]…], geschlossen?
    function flat(d) {
      const T = d.match(/[a-zA-Z]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?/g) || [], res = []; let i = 0, c = '', x = 0, y = 0, sx = 0, sy = 0, cur = null;
      const num = () => +T[i++], isn = () => i < T.length && !/^[a-zA-Z]$/.test(T[i]), curve = (seg, k) => { probe.setAttribute('d', `M${x} ${y}${seg}`); const l = probe.getTotalLength(); for (let j = 1; j <= k; j++) { const q = probe.getPointAtLength(l * j / k); cur.p.push([q.x, q.y]); } const q = cur.p[cur.p.length - 1]; x = q[0]; y = q[1]; };
      while (i < T.length) {
        if (!isn()) c = T[i++]; const rel = c === c.toLowerCase(), C = c.toUpperCase();
        if (C === 'Z') { if (cur) { cur.z = true; x = sx; y = sy; const p0 = cur.p[0]; cur = null; } continue; }
        if (C === 'M') { x = num() + (rel ? x : 0); y = num() + (rel ? y : 0); sx = x; sy = y; cur = { p: [[x, y]], z: false }; res.push(cur); c = rel ? 'l' : 'L'; continue; }
        if (!cur) { cur = { p: [[x, y]], z: false }; res.push(cur); sx = x; sy = y; }
        if (C === 'L') { x = num() + (rel ? x : 0); y = num() + (rel ? y : 0); cur.p.push([x, y]); }
        else if (C === 'H') { x = num() + (rel ? x : 0); cur.p.push([x, y]); }
        else if (C === 'V') { y = num() + (rel ? y : 0); cur.p.push([x, y]); }
        else if (C === 'A') { const a = [num(), num(), num(), num(), num()], X = num() + (rel ? x : 0), Y = num() + (rel ? y : 0); curve(`A${a.join(' ')} ${X} ${Y}`, Math.max(5, Math.min(14, Math.round(Math.hypot(X - x, Y - y) * 3)))); }
        else if (C === 'C' || C === 'Q' || C === 'S' || C === 'T') { const k = { C: 6, Q: 4, S: 4, T: 2 }[C], a = []; for (let j = 0; j < k; j += 2) a.push(num() + (rel ? x : 0), num() + (rel ? y : 0)); curve(C + a.join(' '), 7); }
        else return res;
      }
      return res;
    }
    const mul = (A, B) => [A[0] * B[0] + A[2] * B[1], A[1] * B[0] + A[3] * B[1], A[0] * B[2] + A[2] * B[3], A[1] * B[2] + A[3] * B[3], A[0] * B[4] + A[2] * B[5] + A[4], A[1] * B[4] + A[3] * B[5] + A[5]];
    const tf = t => { let M = [1, 0, 0, 1, 0, 0]; (t.match(/\w+\([^)]*\)/g) || []).forEach(q => { const [, f, a] = q.match(/(\w+)\(([^)]*)\)/), v = a.split(/[\s,]+/).filter(Boolean).map(Number); let N = [1, 0, 0, 1, 0, 0];
      if (f === 'translate') N = [1, 0, 0, 1, v[0], v[1] || 0]; else if (f === 'scale') N = [v[0], 0, 0, v[1] ?? v[0], 0, 0]; else if (f === 'matrix') N = v; else if (f === 'rotate') { const r = v[0] * Math.PI / 180, c = Math.cos(r), s = Math.sin(r); N = [c, s, -s, c, 0, 0]; if (v.length > 2) N = mul(mul([1, 0, 0, 1, v[1], v[2]], N), [1, 0, 0, 1, -v[1], -v[2]]); } M = mul(M, N); }); return M; };
    const shape = e => { const a = k => +(e.getAttribute(k) || 0), t = e.tagName;
      if (t === 'rect') { const x = a('x'), y = a('y'), w = a('width'), h = a('height'); return [{ p: [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], z: true }]; }
      if (t === 'circle' || t === 'ellipse') { const rx = a('r') || a('rx'), ry = a('r') || a('ry'), k = 20; return [{ p: Array.from({ length: k }, (_, i) => [a('cx') + rx * Math.cos(i / k * 2 * Math.PI), a('cy') + ry * Math.sin(i / k * 2 * Math.PI)]), z: true }]; }
      if (t === 'line') return [{ p: [[a('x1'), a('y1')], [a('x2'), a('y2')]], z: false }];
      if (t === 'path') return flat(e.getAttribute('d') || ''); return []; };
    const items = [], groups = new Map(); let ord = 0, miss = 0, bill = 0;
    const C30 = Math.cos(Math.PI / 6);
    const walk = (e, pl, M, inh) => {
      for (const c of e.children) {
        let cls = c.getAttribute('class') || inh || ''; const fi = c.getAttribute('fill'), sk = c.getAttribute('stroke'); if (/^wsl/.test(cls) && /a8322c/i.test(fi || '')) cls = 'hex:' + fi.slice(1); if (!cls && /^#/.test(fi || '')) cls = 'hex:' + fi.slice(1); if (!cls && /^#/.test(sk || '')) cls = 'dt';
        if (c.dataset && c.dataset.lathe || c.getAttribute('data-lathe') != null) { items.push({ t: 'lathe', ...REC.lathes[+c.getAttribute('data-lathe')], glow: inh === 'lant-h' }); continue; }
        let p2 = pl, M2 = M; const t = c.getAttribute('transform');
        if (t) { const m = t.match(/^p3:(\d+)\s*(.*)$/); if (m) { p2 = +m[1]; M2 = tf(m[2] || ''); } else M2 = mul(M, tf(t)); }
        if (c.tagName === 'g') { walk(c, p2, M2, /^(part|wins|clk|on-)/.test(cls) ? '' : cls); continue; }
        if (['defs', 'clipPath', 'filter', 'mask', 'text'].includes(c.tagName)) continue;
        const data = c.getAttribute('data-h');
        if (p2 != null) {
          const S = shape(c).map(q => ({ z: q.z, p: q.p.map(([x, y]) => [M2[0] * x + M2[2] * y + M2[4], M2[1] * x + M2[3] * y + M2[5]].map(v => +v.toFixed(3))) })).filter(q => q.p.length > 1);
          if (!S.length) continue;
          if (!groups.has(p2)) { const g = { t: 'plane', ...REC.planes[p2], s: [] }; groups.set(p2, g); items.push(g); }
          const o = { c: cls, s: S }; if (data) { o.h = data; o.l = +c.getAttribute('data-l'); } groups.get(p2).s.push(o); ord++;
        } else if (c.tagName === 'path') {
          const lo = (c.getAttribute('d') || '').match(/^LOFT(\d+)/); if (lo) { items.push({ t: 'loft', c: cls, r: REC.lofts[+lo[1]] }); continue; }
          const d = c.getAttribute('d') || '', subs = d.split(/(?=M)/).map(q => q.trim()).filter(Boolean), L3 = []; let rest = '';
          subs.forEach(q => { const z = /Z$/i.test(q), k = q.replace(/Z$/i, ''); let w = REC.paths.get(k); if (!w && /^M-?[\d.]+ -?[\d.]+(L-?[\d.]+ -?[\d.]+)*$/.test(k)) { const v = k.slice(1).split('L').map(t => REC.key.get(t)); if (v.every(Boolean)) w = v; } if (w) L3.push({ z, p: w }); else rest += q; });
          if (L3.length) items.push({ t: 'poly', c: cls, s: L3 });
          if (rest) billboard(cls, flat(rest));
        } else billboard(cls, shape(c));
      }
    };
    // Flache Zeichnung im Bildraum: in die Tiefe des nächsten direkt projizierten Punkts legen (gleicher Blickwinkel wie auf der Karte)
    function billboard(cls, S) {
      S = S.filter(q => q.p.length > 1); if (!S.length) return; const f = S[0].p; let mx = 0, my = 0; f.forEach(q => { mx += q[0] / f.length; my += q[1] / f.length; });
      let best = null, bd = 1e9; for (const q of REC.pts) { const d = Math.hypot(q[0] - mx, q[1] - my); if (d < bd) { bd = d; best = q; } }
      if (!best || bd > 12) { miss++; return; } bill++;
      // Bildebene: rechts = (1,−1,0)/(2·cos30), oben = Lot dazu in der Blickebene
      const [X, Y, Z] = best[2]; items.push({ t: 'bill', c: cls, s: S.map(q => ({ z: q.z, p: q.p.map(([a, b]) => { const dx = a - best[0], dy = b - best[1], k = 1 / (2 * C30); return [X + dx * k + dy / 3 + .15, Y - dx * k + dy / 3 + .15, Z - dy * 2 / 3 + .15]; }) })) });
    }
    const root = doc.documentElement; walk(root, null, [1, 0, 0, 1, 0, 0], '');
    return { items, miss, bill, h: def0.h };
  }, { n, L: M.lm[n] });
  if (r.error) { console.error(n, r.error); continue; }
  const s = JSON.stringify({ name: n, ...M.lm[n], h: r.h, items: r.items }, (k, v) => typeof v === 'number' ? +v.toFixed(3) : v); writeFileSync(path.join(out, n + '.json'), s);
  const c = {}; r.items.forEach(i => { c[i.t] = (c[i.t] || 0) + 1; }); console.log(n, (s.length / 1e6).toFixed(2) + ' MB', JSON.stringify(c), 'ohne Tiefe', r.miss);
}
await b.close();
