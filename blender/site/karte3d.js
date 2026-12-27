/* karte3d.js — Karte von Hannover bei Nacht: fertige Kacheln auf einer Leinwand, 41 Gebäude als drehbares 3D-Modell (dreid.js).
   Quelle: hannover-iso/blender/site (abgeleitet aus blender/app.js), kopiert von tools/site.py. Daten: window.K3D (daten.js). */
{
  const D = window.K3D, $ = i => document.getElementById(i), map = $('map'), cv = $('cv'), cx = cv.getContext('2d', { alpha: false }), S = D.S, T = D.T;
  const v = { x: 0, y: 0, z: 1 }; let W = 0, H = 0, R = 1, raf = 0, nr = 0, zMin = .02; const zMax = 5;
  // Schloss Marienburg liegt 22 km südlich: eigene Insel mit eigenem Rahmen (daten.js → insel: box, y = ab hier Kacheln der Insel), dazwischen ist nichts gerechnet
  const INSEL = D.insel || { box: null, y: 1e9 }; let BOX = D.box; const rahmen = (x, y) => (y > INSEL.y ? INSEL.box : D.box);
  const ROOT = map.dataset.base, V = '?v=' + D.v, da = D.t.map(s => new Set(s.split(' ')));
  /* ---- Kacheln ---- */
  const bm = new Map(); let offen = 0, summe = 0;
  const balken = () => { const b = $('k3-laedt'); if (!offen) summe = 0; b.style.opacity = offen ? 1 : 0; b.style.transform = `scaleX(${summe ? Math.max(.06, 1 - offen / summe) : 1})`; };
  const hol = async (p, takt) => { const r = await fetch(ROOT + p + V); if (!r.ok) throw new Error(p + ' ' + r.status); if (!takt || !r.body) return r.arrayBuffer(); const n = +r.headers.get('content-length') || 0, L = r.body.getReader(), T = []; let g = 0; for (;;) { const { done, value } = await L.read(); if (done) break; T.push(value); g += value.length; if (n) takt(Math.min(1, g / n)); } return new Blob(T).arrayBuffer(); };
  function kachel(l, k) {
    if (!da[l].has(k)) return null; const id = l + '/' + k; let t = bm.get(id); if (t) { t.u = nr; return t.b ? t : null; }
    t = { b: null, u: nr, t0: 0 }; bm.set(id, t); offen++; summe++; balken();
    hol('t/' + id + '.webp').then(b => createImageBitmap(new Blob([b], { type: 'image/webp' }))).then(b => { t.b = b; t.t0 = performance.now(); male(); }).catch(e => { console.error('karte3d: Kachel', id, e.message); setTimeout(() => bm.delete(id), 4000); }).finally(() => { offen--; balken(); });
    return null;
  }
  const male = () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; bild(); }); };
  function bild() {
    nr++; const now = performance.now(); let weiter = false; cx.setTransform(1, 0, 0, 1, 0, 0); cx.globalAlpha = 1; cx.fillStyle = '#0b1420'; cx.fillRect(0, 0, cv.width, cv.height); cx.imageSmoothingQuality = 'high';
    let L = S.length - 1; for (let i = 0; i < S.length; i++) if (S[i] * 2 >= v.z * R * .92) { L = i; break; }
    for (let l = 0; l <= L; l++) {
      if (l > 1 && l < L - 2) continue; const u = T / S[l] * v.z, x0 = Math.max(0, Math.floor(-v.x / u)), y0 = Math.max(0, Math.floor(-v.y / u)), x1 = Math.floor((W - v.x) / u), y1 = Math.floor((H - v.y) / u);
      for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { if ((y * T / S[l] > INSEL.y) !== (BOX !== D.box)) continue; const t = kachel(l, x + '_' + y); if (!t) continue; const a = Math.min(1, (now - t.t0) / 260); if (a < 1) weiter = true; const X = Math.floor((v.x + x * u) * R), Y = Math.floor((v.y + y * u) * R); cx.globalAlpha = a; cx.drawImage(t.b, X, Y, Math.ceil((v.x + (x + 1) * u) * R) - X, Math.ceil((v.y + (y + 1) * u) * R) - Y); }
    }
    cx.globalAlpha = 1; zeiger();
    if (bm.size > 90) [...bm].filter(([, t]) => t.b && t.u < nr - 40).sort((a, b) => a[1].u - b[1].u).slice(0, bm.size - 70).forEach(([k, t]) => { t.b.close(); bm.delete(k); });
    const zs = []; pins.forEach(p => { const x = v.x + p.x * v.z, y = v.y + p.y * v.z - 14, ok = rahmen(p.x, p.y) === BOX && x > -10 && x < W + 10 && y > -10 && y < H + 10 && !zs.some(q => Math.hypot(q[0] - x, q[1] - y) < 40); if (ok) zs.push([x, y]); p.e.style.transform = `translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0)`; p.e.classList.toggle('aus', !ok); });
    ortWahl(); if (weiter) male();
  }
  /* ---- Turmuhren zeigen die echte Zeit ---- */
  let min = -1;
  function zeiger() {
    const d = new Date(), m = d.getMinutes(); min = m;
    D.clocks.forEach(c => { if (c.l * v.z < 1.8) return; const [a, b, q, e, tx, ty] = c.m, X = v.x + (a * c.x + q * c.y + tx) * v.z, Y = v.y + (b * c.x + e * c.y + ty) * v.z; if (X < -40 || Y < -40 || X > W + 40 || Y > H + 40) return; const k = R * v.z; cx.setTransform(k * a, k * b, k * q, k * e, R * X, R * Y); cx.strokeStyle = c.c; cx.lineCap = 'round';
      [[(d.getHours() % 12 + m / 60) / 6 * Math.PI, c.h, c.w], [m / 30 * Math.PI, c.l, c.w * .7]].forEach(([t, l, w]) => { cx.lineWidth = w; cx.beginPath(); cx.moveTo(0, 0); cx.lineTo(l * Math.sin(t), -l * Math.cos(t)); cx.stroke(); }); });
    cx.setTransform(1, 0, 0, 1, 0, 0);
  }
  setInterval(() => { if (document.hidden || new Date().getMinutes() === min) return; male(); }, 3000);
  /* ---- Ansicht ---- */
  const grenze = () => { v.z = Math.min(zMax, Math.max(zMin, v.z)); const [a, b, c, d] = BOX; v.x = Math.min(W * .6 - a * v.z, Math.max(W * .4 - c * v.z, v.x)); v.y = Math.min(H * .6 - b * v.z, Math.max(H * .4 - d * v.z, v.y)); };
  const zoom = (f, px, py) => { const z = v.z; v.z = Math.min(zMax, Math.max(zMin, z * f)); const k = v.z / z; v.x = px - (px - v.x) * k; v.y = py - (py - v.y) * k; grenze(); male(); };
  let flug = 0;
  /* ---- Ort wählen: Hannover, Gehrden oder Marienburg; der Knopf folgt auch dem Ziehen von Hand ---- */
  const ORT = { hannover: () => [...mitteVon('neuesRathaus'), Math.max(.9, Math.min(1.9, W / 330))], gehrden: () => W < 700 ? [3790, 12420, W / 1420] : [3950, 12430, Math.min(.72, W / 1720)], marienburg: () => [...INSEL.mitte, Math.max(1, Math.min(2.1, W / 560))] };
  const orte = [...map.querySelectorAll('[data-ort]')]; let ort = '';
  function ortWahl() { const g = BOX !== D.box ? 'marienburg' : (W / 2 - v.x) / v.z < 5600 && (H / 2 - v.y) / v.z > 10600 ? 'gehrden' : 'hannover'; if (g === ort) return; ort = g; orte.forEach(b => b.setAttribute('aria-pressed', b.dataset.ort === g)); }
  orte.forEach(b => { b.onclick = () => { const [x, y, z] = ORT[b.dataset.ort](); vx = vy = 0; hin(x, y, z, 1900); }; });
  // anderer Rahmen: kurz abblenden statt über 10 km leere Karte zu fliegen
  const grenzen = () => { zMin = Math.min(W / (BOX[2] - BOX[0]), H / (BOX[3] - BOX[1])) * .95; };
  let blende = 0;
  function springe(wx, wy, z) { cancelAnimationFrame(flug); clearTimeout(blende); map.classList.add('blende'); blende = setTimeout(() => { BOX = rahmen(wx, wy); grenzen(); v.z = z; v.x = W / 2 - wx * z; v.y = H / 2 - wy * z; grenze(); bild(); map.classList.remove('blende'); }, 260); }
  function hin(wx, wy, z, ms = 900) { if (rahmen(wx, wy) !== BOX) { springe(wx, wy, z); return; } cancelAnimationFrame(flug); const a = { ...v }, t0 = performance.now(), ca = [(W / 2 - a.x) / a.z, (H / 2 - a.y) / a.z]; if (matchMedia('(prefers-reduced-motion:reduce)').matches) ms = 1;
    const s = n => { const t = Math.min(1, (n - t0) / ms), e = t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; v.z = a.z * Math.pow(z / a.z, e); const g = Math.abs(z - a.z) < 1e-3 ? e : (1 / a.z - 1 / v.z) / (1 / a.z - 1 / z), X = ca[0] + (wx - ca[0]) * g, Y = ca[1] + (wy - ca[1]) * g; v.x = W / 2 - X * v.z; v.y = H / 2 - Y * v.z; bild(); if (t < 1) flug = requestAnimationFrame(s); else { grenze(); male(); } }; flug = requestAnimationFrame(s); }
  function groesse() { const w = W, h = H; W = map.clientWidth; H = map.clientHeight; R = Math.min(2, devicePixelRatio || 1); cv.width = Math.round(W * R); cv.height = Math.round(H * R); grenzen(); if (w) { v.x += (W - w) / 2; v.y += (H - h) / 2; grenze(); bild(); } }
  /* ---- Finger und Maus ---- */
  const P = new Map(); let last = null, weg = 0, rest = null, tipp = null, vx = 0, vy = 0, tl = 0;
  const lage = () => { const r = map.getBoundingClientRect(), a = [...P.values()]; return a.length > 1 ? { x: (a[0][0] + a[1][0]) / 2 - r.left, y: (a[0][1] + a[1][1]) / 2 - r.top, d: Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]), n: 2 } : { x: a[0][0] - r.left, y: a[0][1] - r.top, d: 0, n: 1 }; };
  map.addEventListener('pointerdown', e => { const p = e.target.closest('.k3-pin'); if (e.target.closest('button,a') && !p) return; cancelAnimationFrame(flug); if (!P.size) { tipp = p; weg = 0; } else tipp = null; map.setPointerCapture(e.pointerId); P.set(e.pointerId, [e.clientX, e.clientY]); last = lage(); vx = vy = 0; rest = null; map.classList.add('zieht'); });
  map.addEventListener('pointermove', e => { if (!P.has(e.pointerId)) return; P.set(e.pointerId, [e.clientX, e.clientY]); const c = lage(), n = performance.now(); if (rest) { if (Math.hypot(c.x - rest[0], c.y - rest[1]) < 24) { last = c; return; } rest = null; } if (last && last.n === c.n) { const dx = c.x - last.x, dy = c.y - last.y, dt = Math.max(1, n - tl); v.x += dx; v.y += dy; weg += Math.abs(dx) + Math.abs(dy); vx = .7 * vx + .3 * dx / dt; vy = .7 * vy + .3 * dy / dt; if (c.n === 2 && last.d) zoom(c.d / last.d, c.x, c.y); else { grenze(); male(); } } last = c; tl = n; });
  const ende = e => { if (!P.delete(e.pointerId)) return; last = P.size ? lage() : null; if (P.size) { vx = vy = 0; rest = [last.x, last.y]; return; } if (rest) { rest = null; vx = vy = 0; } map.classList.remove('zieht'); if (e.type === 'pointerup' && tipp && weg < 9) { oeffne(tipp.dataset.n); return; }
    if (Math.hypot(vx, vy) > .12 && performance.now() - tl < 60) { let n0 = performance.now(); const s = n => { const dt = n - n0; n0 = n; v.x += vx * dt; v.y += vy * dt; const q = Math.exp(-dt / 240); vx *= q; vy *= q; grenze(); bild(); if (Math.hypot(vx, vy) > .015) flug = requestAnimationFrame(s); }; flug = requestAnimationFrame(s); } };
  map.addEventListener('pointerup', ende); map.addEventListener('pointercancel', ende);
  map.addEventListener('wheel', e => { e.preventDefault(); e.stopPropagation(); cancelAnimationFrame(flug); const r = map.getBoundingClientRect(); zoom(Math.exp(-e.deltaY * .0015), e.clientX - r.left, e.clientY - r.top); }, { passive: false });
  map.addEventListener('dblclick', e => { if (e.target.closest('button,a')) return; const r = map.getBoundingClientRect(); zoom(1.8, e.clientX - r.left, e.clientY - r.top); });
  $('zin').onclick = () => hin((W / 2 - v.x) / v.z, (H / 2 - v.y) / v.z, Math.min(zMax, v.z * 1.7), 320); $('zout').onclick = () => hin((W / 2 - v.x) / v.z, (H / 2 - v.y) / v.z, Math.max(zMin, v.z / 1.7), 320);
  /* ---- Punkte und Auswahl (die Liste steht fertig im HTML) ---- */
  // Reihenfolge = Spaziergang aus landmarks/route.json (das nächste Haus ist ein Nachbar); nur die Punkte gehen nach Wichtigkeit, damit bei Platzmangel die großen bleiben
  const namen = Object.keys(D.lm).filter(n => D.labels[n]);
  const pins = [...namen].sort((a, b) => (D.lm[a].rank ?? 50) - (D.lm[b].rank ?? 50)).map(n => { const [x, y] = D.labels[n], e = document.createElement('button'); e.type = 'button'; e.className = 'k3-pin'; e.dataset.n = n; e.dataset.t = D.lm[n].title; e.setAttribute('aria-label', D.lm[n].title + ' in 3D ansehen'); e.append(document.createElement('i')); e.addEventListener('keydown', k => { if (k.key === 'Enter' || k.key === ' ') { k.preventDefault(); oeffne(n); } }); $('k3-pins').append(e); return { n, x, y, e }; });
  const mitteVon = n => { const [x, y] = D.labels[n]; return [x, y + 70]; };
  let art = ''; const reihe = () => { const L = art ? namen.filter(n => D.lm[n].kat === art) : namen; return L.includes(akt) ? L : namen; };
  const liste = $('list'), chips = $('chips');
  liste.querySelectorAll('[data-lm]').forEach(li => li.querySelector('button').addEventListener('click', () => oeffne(li.dataset.lm)));
  { const K = [...new Set(namen.map(n => D.lm[n].kat || 'Weitere'))], B = [['', 'Alle', namen.length], ...K.map(k => [k, k, namen.filter(n => (D.lm[n].kat || 'Weitere') === k).length])].map(([k, t, z]) => { const b = document.createElement('button'), s = document.createElement('small'); b.type = 'button'; b.className = 'km-chip'; b.setAttribute('aria-pressed', k === ''); s.textContent = z; b.append(t, s); b.onclick = () => { art = k; B.forEach(q => q.setAttribute('aria-pressed', q === b)); liste.querySelectorAll('[data-lm]').forEach(li => { li.hidden = !!k && li.dataset.kat !== k; }); liste.querySelectorAll('[data-kopf]').forEach(h => { h.hidden = !namen.some(n => D.lm[n].ort === h.dataset.kopf && (!k || D.lm[n].kat === k)); }); }; chips.append(b); return b; }); }
  /* ---- Gebäudeansicht ---- */
  const dlg = $('k3-dlg'), wurzel = document.documentElement; maus = matchMedia('(pointer:fine)').matches; let akt = null, abend = true, d3 = null, beruehrt = false, danach = null;
  const text = an => { if (an) $('k3-hin').classList.add('weg'); $('k3-txt').classList.toggle('auf', an); if (an) $('k3-txt').scrollTop = 0; $('k3-info').setAttribute('aria-expanded', an); };
  const bildUrl = () => ROOT + 'g/' + akt + (abend ? '-abend' : '-nacht') + '.webp' + V;
  const licht = a => { abend = a; $('k3-licht').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', (b.dataset.l === 'a') === a)); if (d3) d3.licht(a ? 1 : 0); if ($('k3-img').classList.contains('da')) $('k3-img').src = bildUrl(); };
  function steckbrief(m) { const F = $('k3-dl'); F.textContent = ''; [['Baujahr', m.year], ['Architektur', m.arch], ['Adresse', m.addr]].forEach(([k, w]) => { if (!w) return; const d = document.createElement('div'), t = document.createElement('dt'), e = document.createElement('dd'); t.textContent = k; if (k === 'Adresse') { const a = document.createElement('a'); a.href = 'https://www.openstreetmap.org/search?query=' + encodeURIComponent(w); a.target = '_blank'; a.rel = 'noopener'; a.textContent = w; e.append(a); } else e.textContent = w; d.append(t, e); F.append(d); }); }
  // wo man gerade ist: „Gehrden · 2 von 5“, bei gewählter Art „Kirchen · 3 von 13“; die Pfeile nennen das nächste Haus
  function standort(n) { const R = reihe(), gefiltert = R !== namen, L = gefiltert ? R : namen.filter(q => D.lm[q].ort === D.lm[n].ort), t = L.length < 2 ? 'Region Hannover' : `${gefiltert ? art : D.lm[n].ort} · ${L.indexOf(n) + 1} von ${L.length}`; document.querySelectorAll('.k3-wo').forEach(e => { e.textContent = t; }); const i = R.indexOf(n), q = d => D.lm[R[(i + d + R.length) % R.length]].title; $('k3-vor').setAttribute('aria-label', 'Zurück: ' + q(-1)); $('k3-nach').setAttribute('aria-label', 'Weiter: ' + q(1)); $('k3-vor').title = q(-1); $('k3-nach').title = q(1); }
  /* ---- Eigene Adresse je Gebäude: /hannover-karte/<slug>/ steht in der Adresszeile, solange das Haus offen ist; „Teilen“ gibt sie weiter ---- */
  const KARTE = map.dataset.karte || '/hannover-karte/', adresse = n => KARTE + D.lm[n].slug + '/'; let meldung = 0;
  const sage = t => { const e = $('k3-meld'); e.textContent = t; e.classList.add('an'); clearTimeout(meldung); meldung = setTimeout(() => e.classList.remove('an'), 2600); };
  $('k3-teil').onclick = async () => {
    const m = D.lm[akt], url = new URL(adresse(akt), location.origin).href;
    if (navigator.share && matchMedia('(pointer:coarse)').matches) { try { await navigator.share({ title: m.title, url }); return; } catch (e) { if (e.name === 'AbortError') return; console.warn('karte3d: Teilen', e.message); } }
    try { await navigator.clipboard.writeText(url); sage('Link kopiert'); } catch (e) { console.error('karte3d: Link kopieren', e); sage(url.replace('https://', '')); }
  };
  const zustand = () => (history.state && typeof history.state === 'object' ? history.state : {});
  async function oeffne(n) {
    akt = n; $('k3-txt').scrollTop = 0; const m = D.lm[n], c = $('k3-cv'), im = $('k3-img'), lad = $('k3-lad'); $('k3-hin').textContent = maus ? 'Ziehen dreht · Mausrad zoomt · Shift + Ziehen verschiebt' : 'Ein Finger dreht, zwei zoomen'; $('k3-dt').textContent = $('k3-dn').textContent = m.title; $('k3-dj').textContent = m.fact || ''; const lang = m.seo || m.studio || ''; $('k3-ds').textContent = lang === m.fact ? '' : lang; steckbrief(m); standort(n); $('k3-txt').scrollTop = 0;
    c.classList.remove('da'); im.classList.remove('fest'); im.src = bildUrl(); im.classList.add('da'); lad.firstChild.style.transform = 'scaleX(.04)'; lad.classList.add('an'); $('k3-hin').classList.toggle('weg', beruehrt);
    if (!dlg.open) { const sb = innerWidth - wurzel.clientWidth; wurzel.classList.add('k3-zu'); if (sb > 0) wurzel.style.paddingRight = sb + 'px'; dlg.showModal(); history.pushState({ ...zustand(), k3: 1 }, '', adresse(n)); } else if (zustand().k3) history.replaceState(history.state, '', adresse(n));
    try {
      // am Rechner bleibt der Hinweis nach dem ersten Ziehen noch kurz stehen: Shift probiert man erst danach
      if (!d3) { d3 = new Drei(c, { tex: [ROOT + 'tex_d.webp' + V, ROOT + 'tex_n.webp' + V], anders: a => $('k3-zh').classList.toggle('aus', !a) }); c.addEventListener('pointerdown', () => { setTimeout(() => $('k3-hin').classList.add('weg'), maus && !beruehrt ? 6000 : 0); beruehrt = true; text(false); }); }
      const b = await hol('m/' + n + '.bin', q => { if (akt === n) lad.firstChild.style.transform = `scaleX(${Math.max(.04, q)})`; }); if (akt !== n || !dlg.open) return; const l = new DataView(b).getUint32(0, true), kopf = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, l)));
      const roh = await new Response(new Blob([new Uint8Array(b, 4 + l, ...(kopf.teile ? [kopf.teile[0]] : []))]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); if (akt !== n || !dlg.open) return; const T = kopf.teile, bild = (a, w) => new Blob([new Uint8Array(b, 4 + l + a, w)], { type: 'image/webp' }); await d3.lade(kopf, roh, T && [bild(T[0], T[1]), bild(T[0] + T[1], T[2])]); if (akt !== n || !dlg.open) return; d3.abend = d3.ziel = abend ? 1 : 0; d3.start(); c.classList.add('da'); im.classList.remove('da');
    } catch (e) { console.error('karte3d: 3D-Ansicht', n, e); if (akt === n) { im.classList.add('fest'); $('k3-hin').classList.add('weg'); } }
    if (akt === n) lad.classList.remove('an');
  }
  // Schließen immer über den Verlauf: „Zurück“ am Telefon schließt das Haus, nicht die Seite
  const schliesse = nach => { danach = nach || null; if (zustand().k3) history.back(); else dlg.close(); };
  dlg.addEventListener('cancel', e => { e.preventDefault(); schliesse(); });
  dlg.addEventListener('close', () => { text(false); if (d3) d3.stop(); wurzel.classList.remove('k3-zu'); wurzel.style.paddingRight = ''; if (zustand().k3) history.back(); male(); const f = danach; danach = null; if (f) setTimeout(f, 60); });
  const mitte3 = f => { if (d3) { d3.dreh = 0; const c = $('k3-cv'); d3.zoom(f, c.clientWidth / 2, c.clientHeight / 2); } }; $('k3-zp').onclick = () => mitte3(1.6); $('k3-zm').onclick = () => mitte3(1 / 1.6); $('k3-zh').onclick = () => d3 && d3.heim();
  $('k3-licht').onclick = e => { const b = e.target.closest('button'); if (b) licht(b.dataset.l === 'a'); };
  const nachbar = d => { const L = reihe(); oeffne(L[(L.indexOf(akt) + d + L.length) % L.length]); }; $('k3-vor').onclick = () => nachbar(-1); $('k3-nach').onclick = () => nachbar(1); $('k3-zu').onclick = () => schliesse();
  $('k3-info').onclick = () => text($('k3-info').getAttribute('aria-expanded') !== 'true');
  dlg.addEventListener('click', e => { if (e.target === dlg) schliesse(); }); dlg.addEventListener('wheel', e => e.stopPropagation(), { passive: true });
  dlg.addEventListener('keydown', e => { if (document.activeElement === $('k3-cv') && d3 && e.key.startsWith('Arrow')) { d3.dreh = 0; d3.dreheUm({ ArrowLeft: -.2, ArrowRight: .2 }[e.key] || 0, { ArrowUp: .12, ArrowDown: -.12 }[e.key] || 0); d3.wach(); e.preventDefault(); return; } if (e.key === 'ArrowLeft') nachbar(-1); if (e.key === 'ArrowRight') nachbar(1); });
  $('k3-zeig').onclick = () => { const n = akt; schliesse(() => { if (!voll) { const r = map.getBoundingClientRect(); if (r.top < 0 || r.bottom > innerHeight) map.scrollIntoView({ block: 'center', behavior: 'smooth' }); } hin(...mitteVon(n), Math.max(1.3, Math.min(2.4, W / 260)), 1500); }); };
  /* ---- Vollbild: gleicher Knopf, Esc oder „Zurück“ beendet; die Seite dahinter springt nicht ---- */
  let voll = false, sy = 0; const fsE = () => document.fullscreenElement || document.webkitFullscreenElement;
  function setzVoll(an, zurueck) {
    if (an === voll) return; voll = an; if (an) { sy = scrollY; map.parentElement.style.minHeight = map.offsetHeight + 'px'; } map.classList.toggle('voll', an); wurzel.classList.toggle('k3-zu', an); $('zfull').setAttribute('aria-pressed', an); $('zfull').setAttribute('aria-label', an ? 'Vollbild beenden' : 'Karte im Vollbild'); groesse();
    if (an) { history.pushState({ k3v: 1 }, ''); const q = wurzel.requestFullscreen || wurzel.webkitRequestFullscreen; if (q) try { const p = q.call(wurzel, { navigationUI: 'hide' }); if (p && p.catch) p.catch(e => console.warn('karte3d: Vollbild', e.message)); } catch (e) { console.warn('karte3d: Vollbild', e.message); } }
    else { map.parentElement.style.minHeight = ''; if (fsE()) (document.exitFullscreen || document.webkitExitFullscreen).call(document); if (!zurueck && zustand().k3v) history.back(); const b = () => scrollTo({ top: sy, behavior: 'instant' }); b(); setTimeout(b, 60); setTimeout(b, 350); }
  }
  $('zfull').onclick = () => setzVoll(!voll); ['fullscreenchange', 'webkitfullscreenchange'].forEach(t => document.addEventListener(t, () => { if (!fsE() && voll && !dlg.open) setzVoll(false); }));
  addEventListener('popstate', () => { if (dlg.open && !zustand().k3) { dlg.close(); if (voll) wurzel.classList.add('k3-zu'); } else if (voll && !zustand().k3v) setzVoll(false, true); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && voll && !dlg.open) setzVoll(false); });
  if (zustand().k3 || zustand().k3v) history.replaceState(null, '');
  /* ---- Start: Neues Rathaus groß oder das Haus aus der Adresse ---- */
  { const h = D.lm[map.dataset.haus] ? map.dataset.haus : '', [x, y] = mitteVon(h || 'neuesRathaus'); BOX = rahmen(x, y); groesse(); const z = BOX === D.box ? Math.max(.9, Math.min(1.9, W / 330)) : ORT.marienburg()[2]; v.z = z; v.x = W / 2 - x * z; v.y = H / 2 - (y - 10) * z; grenze(); bild(); map.classList.add('da');
    if (h) { history.replaceState(null, '', KARTE); oeffne(h); } }      // geteilter Link: Haus sofort offen, darunter die Karte an dieser Stelle; Schließen führt auf die ganze Karte
  new ResizeObserver(groesse).observe(map); addEventListener('pageshow', male); document.addEventListener('visibilitychange', () => { if (!document.hidden) male(); });
}
