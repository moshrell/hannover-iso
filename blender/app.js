/* Просмотр карты: плитки лежат пакетами (json, base64), рисуются на одном холсте. Координаты и масштаб те же, что у карты на сайте. */
{
  const D = window.D, $ = i => document.getElementById(i), map = $('map'), cv = $('cv'), cx = cv.getContext('2d', { alpha: false }), S = D.S, T = D.T;
  const v = { x: 0, y: 0, z: 1 }; let W = 0, H = 0, R = 1, stil = 'b', raf = 0, nr = 0, zMin = .02; const zMax = 5;
  /* ---- Пакеты и картинки ---- */
  const pk = new Map(), bm = new Map(); let offen = 0, summe = 0;
  const lade = n => { let p = pk.get(n); if (!p) { offen++; summe++; balken(); p = fetch('pakete/' + n + '.json').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).catch(e => { console.error('карта: пакет', n, e.message); pk.delete(n); return null; }).finally(() => { offen--; balken(); }); pk.set(n, p); } return p; };
  const balken = () => { const b = $('laedt'); if (!offen) summe = 0; b.style.opacity = offen ? 1 : 0; b.style.transform = `scaleX(${summe ? Math.max(.06, 1 - offen / summe) : 1})`; };
  const roh = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
  function kachel(l, k) {
    const e = D.pk[stil + l], n = e && e[k]; if (!n) return null; const id = stil + l + '/' + k; let t = bm.get(id); if (t) { t.u = nr; return t.b ? t : null; }
    t = { b: null, u: nr, t0: 0 }; bm.set(id, t);
    lade(n).then(p => p && p[k] ? createImageBitmap(new Blob([roh(p[k])], { type: 'image/webp' })) : null).then(b => { if (!b) { bm.delete(id); return; } t.b = b; t.t0 = performance.now(); male(); }).catch(e => { console.error('карта: плитка', id, e.message); bm.delete(id); });
    return null;
  }
  const male = () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; bild(); }); };
  function bild() {
    nr++; const now = performance.now(); let weiter = false; cx.setTransform(1, 0, 0, 1, 0, 0); cx.globalAlpha = 1; cx.fillStyle = '#0b1420'; cx.fillRect(0, 0, cv.width, cv.height); cx.imageSmoothingQuality = 'high';
    let L = S.length - 1; for (let i = 0; i < S.length; i++) if (S[i] * 2 >= v.z * R * .92) { L = i; break; }
    for (let l = 0; l <= L; l++) {
      if (!D.pk[stil + l] || (l > 1 && l < L - 2)) continue; const u = T / S[l] * v.z, x0 = Math.max(0, Math.floor(-v.x / u)), y0 = Math.max(0, Math.floor(-v.y / u)), x1 = Math.floor((W - v.x) / u), y1 = Math.floor((H - v.y) / u);
      for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { const t = kachel(l, x + '_' + y); if (!t) continue; const a = Math.min(1, (now - t.t0) / 260); if (a < 1) weiter = true; const X = Math.floor((v.x + x * u) * R), Y = Math.floor((v.y + y * u) * R); cx.globalAlpha = a; cx.drawImage(t.b, X, Y, Math.ceil((v.x + (x + 1) * u) * R) - X, Math.ceil((v.y + (y + 1) * u) * R) - Y); }
    }
    cx.globalAlpha = 1; zeiger();
    if (bm.size > 48) [...bm].filter(([, t]) => t.b && t.u < nr - 40).sort((a, b) => a[1].u - b[1].u).slice(0, bm.size - 38).forEach(([k, t]) => { t.b.close(); bm.delete(k); });
    const da = []; pins.forEach(p => { const x = v.x + p.x * v.z, y = v.y + p.y * v.z - 14, ok = x > -10 && x < W + 10 && y > -10 && y < H + 10 && !da.some(q => Math.hypot(q[0] - x, q[1] - y) < 40); if (ok) da.push([x, y]); p.e.style.transform = `translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0)`; p.e.classList.toggle('aus', !ok); });
    if (weiter) male();
  }
  /* ---- Часы на башнях идут по-настоящему ---- */
  let min = -1;
  function zeiger() {
    const d = new Date(), m = d.getMinutes(); min = m; if (stil !== 'b' && stil !== 'z') return;
    (stil === 'z' ? D.uhrz || D.clocks : D.clocks).forEach(c => { if (c.l * v.z < 1.8) return; const [a, b, q, e, tx, ty] = c.m, X = v.x + (a * c.x + q * c.y + tx) * v.z, Y = v.y + (b * c.x + e * c.y + ty) * v.z; if (X < -40 || Y < -40 || X > W + 40 || Y > H + 40) return; const k = R * v.z; cx.setTransform(k * a, k * b, k * q, k * e, R * X, R * Y); cx.strokeStyle = c.c; cx.lineCap = 'round';
      [[(d.getHours() % 12 + m / 60) / 6 * Math.PI, c.h, c.w], [m / 30 * Math.PI, c.l, c.w * .7]].forEach(([t, l, w]) => { cx.lineWidth = w; cx.beginPath(); cx.moveTo(0, 0); cx.lineTo(l * Math.sin(t), -l * Math.cos(t)); cx.stroke(); }); });
    cx.setTransform(1, 0, 0, 1, 0, 0);
  }
  setInterval(() => { if (document.hidden || new Date().getMinutes() === min) return; male(); }, 3000);
  /* ---- Вид ---- */
  const grenze = () => { v.z = Math.min(zMax, Math.max(zMin, v.z)); const [a, b, c, d] = D.box; v.x = Math.min(W * .6 - a * v.z, Math.max(W * .4 - c * v.z, v.x)); v.y = Math.min(H * .6 - b * v.z, Math.max(H * .4 - d * v.z, v.y)); };
  const zoom = (f, px, py) => { const z = v.z; v.z = Math.min(zMax, Math.max(zMin, z * f)); const k = v.z / z; v.x = px - (px - v.x) * k; v.y = py - (py - v.y) * k; grenze(); male(); };
  let flug = 0;
  function hin(wx, wy, z, ms = 900) { cancelAnimationFrame(flug); const a = { ...v }, t0 = performance.now(), ca = [(W / 2 - a.x) / a.z, (H / 2 - a.y) / a.z]; if (matchMedia('(prefers-reduced-motion:reduce)').matches) ms = 1;
    const s = n => { const t = Math.min(1, (n - t0) / ms), e = t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; v.z = a.z * Math.pow(z / a.z, e); const g = Math.abs(z - a.z) < 1e-3 ? e : (1 / a.z - 1 / v.z) / (1 / a.z - 1 / z), X = ca[0] + (wx - ca[0]) * g, Y = ca[1] + (wy - ca[1]) * g; v.x = W / 2 - X * v.z; v.y = H / 2 - Y * v.z; bild(); if (t < 1) flug = requestAnimationFrame(s); else { grenze(); male(); } }; flug = requestAnimationFrame(s); }
  function groesse() { const w = W, h = H; W = map.clientWidth; H = map.clientHeight; R = Math.min(2, devicePixelRatio || 1); cv.width = Math.round(W * R); cv.height = Math.round(H * R); zMin = Math.min(W / (D.box[2] - D.box[0]), H / (D.box[3] - D.box[1])) * .95; if (w) { v.x += (W - w) / 2; v.y += (H - h) / 2; grenze(); bild(); } }
  /* ---- Пальцы и мышь ---- */
  const P = new Map(); let last = null, weg = 0, rest = null, tipp = null, vx = 0, vy = 0, tl = 0;
  const lage = () => { const r = map.getBoundingClientRect(), a = [...P.values()]; return a.length > 1 ? { x: (a[0][0] + a[1][0]) / 2 - r.left, y: (a[0][1] + a[1][1]) / 2 - r.top, d: Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]), n: 2 } : { x: a[0][0] - r.left, y: a[0][1] - r.top, d: 0, n: 1 }; };
  map.addEventListener('pointerdown', e => { const p = e.target.closest('.pin'); if (e.target.closest('button,a') && !p) return; cancelAnimationFrame(flug); if (!P.size) { tipp = p; weg = 0; } else tipp = null; map.setPointerCapture(e.pointerId); P.set(e.pointerId, [e.clientX, e.clientY]); last = lage(); vx = vy = 0; rest = null; map.classList.add('zieht'); });
  map.addEventListener('pointermove', e => { if (!P.has(e.pointerId)) return; P.set(e.pointerId, [e.clientX, e.clientY]); const c = lage(), n = performance.now(); if (rest) { if (Math.hypot(c.x - rest[0], c.y - rest[1]) < 24) { last = c; return; } rest = null; } if (last && last.n === c.n) { const dx = c.x - last.x, dy = c.y - last.y, dt = Math.max(1, n - tl); v.x += dx; v.y += dy; weg += Math.abs(dx) + Math.abs(dy); vx = .7 * vx + .3 * dx / dt; vy = .7 * vy + .3 * dy / dt; if (c.n === 2 && last.d) zoom(c.d / last.d, c.x, c.y); else { grenze(); male(); } } last = c; tl = n; });
  const ende = e => { if (!P.delete(e.pointerId)) return; last = P.size ? lage() : null; if (P.size) { vx = vy = 0; rest = [last.x, last.y]; return; } if (rest) { rest = null; vx = vy = 0; } map.classList.remove('zieht'); if (e.type === 'pointerup' && tipp && weg < 9) { oeffne(tipp.dataset.n); return; }
    if (Math.hypot(vx, vy) > .12 && performance.now() - tl < 60) { let n0 = performance.now(); const s = n => { const dt = n - n0; n0 = n; v.x += vx * dt; v.y += vy * dt; const q = Math.exp(-dt / 240); vx *= q; vy *= q; grenze(); bild(); if (Math.hypot(vx, vy) > .015) flug = requestAnimationFrame(s); }; flug = requestAnimationFrame(s); } };
  map.addEventListener('pointerup', ende); map.addEventListener('pointercancel', ende);
  map.addEventListener('wheel', e => { e.preventDefault(); cancelAnimationFrame(flug); const r = map.getBoundingClientRect(); zoom(Math.exp(-e.deltaY * .0015), e.clientX - r.left, e.clientY - r.top); }, { passive: false });
  map.addEventListener('dblclick', e => { if (e.target.closest('button,a')) return; const r = map.getBoundingClientRect(); zoom(1.8, e.clientX - r.left, e.clientY - r.top); });
  $('zp').onclick = () => hin((W / 2 - v.x) / v.z, (H / 2 - v.y) / v.z, Math.min(zMax, v.z * 1.7), 320); $('zm').onclick = () => hin((W / 2 - v.x) / v.z, (H / 2 - v.y) / v.z, Math.max(zMin, v.z / 1.7), 320);
  /* ---- Точки и список ---- */
  const namen = Object.keys(D.karten).sort((a, b) => (D.lm[a].rank ?? 50) - (D.lm[b].rank ?? 50) || D.lm[a].title.localeCompare(D.lm[b].title));
  const pins = namen.map(n => { const l = D.labels.find(q => q.name === n), e = document.createElement('button'); e.type = 'button'; e.className = 'pin'; e.dataset.n = n; e.setAttribute('aria-label', D.lm[n].title); e.append(document.createElement('i')); e.addEventListener('keydown', k => { if (k.key === 'Enter' || k.key === ' ') { k.preventDefault(); oeffne(n); } }); $('pins').append(e); return { n, x: l.x, y: l.y, e }; });
  const url = s => URL.createObjectURL(new Blob([roh(s)], { type: 'image/webp' }));
  const knopf = {}; namen.forEach(n => { const b = document.createElement('button'), i = new Image(), s = document.createElement('span'); b.type = 'button'; i.alt = ''; s.textContent = D.lm[n].title; b.append(i, s); b.onclick = () => oeffne(n); $('liste').append(b); knopf[n] = b; });
  lade('klein').then(p => p && namen.forEach(n => { knopf[n].firstChild.src = url(p[n]); }));
  const mitteVon = n => { const p = pins.find(q => q.n === n); return [p.x, p.y + 70]; };
  /* ---- Карточка ---- */
  const dlg = $('dlg'); let akt = null;
  const licht = a => { abend = a; $('licht').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', (b.dataset.l === 'a') === a)); if (d3) d3.licht(a ? 1 : 0); };
  let abend = true, d3 = null, beruehrt = false; const auspacken = async s => new Response(new Blob([roh(s)]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  async function oeffne(n) {
    akt = n; const m = D.lm[n], c = $('d3'); $('hinw').textContent = matchMedia('(pointer:fine)').matches ? 'Тяните мышью, колесо приближает' : 'Крутите пальцем, приближайте двумя'; $('dt').textContent = $('dn').textContent = m.title; $('dj').textContent = (D.ru && D.ru[n]) || m.fact || ''; $('dj').lang = D.ru && D.ru[n] ? 'ru' : 'de'; c.classList.remove('da'); $('lad').classList.add('an'); $('iA').style.opacity = 0; $('hinw').style.opacity = beruehrt ? 0 : 1; if (!dlg.open) dlg.showModal();
    Object.entries(knopf).forEach(([k, b]) => b.setAttribute('aria-current', k === n));
    try {
      if (!d3) { d3 = new Drei(c, { tex: ['tex_d.webp', 'tex_n.webp'], anders: a => $('zh3').classList.toggle('aus', !a) }); c.addEventListener('pointerdown', () => { beruehrt = true; $('hinw').style.opacity = 0; text(false); }); }
      const p = await lade('k_' + n); if (!p) throw new Error('Paket k_' + n); const b = await auspacken(p.b); if (akt !== n || !dlg.open) return; pk.delete('k_' + n); await d3.lade(p.kopf, b, p.l && p.l.map(x => new Blob([roh(x)], { type: 'image/webp' }))); if (akt !== n) return; d3.abend = d3.ziel = abend ? 1 : 0; d3.start(); c.classList.add('da');
    } catch (e) { console.error('3D', e); const p = await lade('karte_' + n); if (p && akt === n) { $('iA').src = url(p.a); $('iA').style.opacity = 1; } }
    if (akt === n) $('lad').classList.remove('an');
  }
  dlg.addEventListener('close', () => { text(false); if (d3) d3.stop(); }); const mitte3 = f => { if (d3) { d3.dreh = 0; const c = $('d3'); d3.zoom(f, c.clientWidth / 2, c.clientHeight / 2); } }; $('zp3').onclick = () => mitte3(1.6); $('zm3').onclick = () => mitte3(1 / 1.6); $('zh3').onclick = () => d3 && d3.heim();
  $('licht').onclick = e => { const b = e.target.closest('button'); if (b) licht(b.dataset.l === 'a'); };
  const nachbar = d => oeffne(namen[(namen.indexOf(akt) + d + namen.length) % namen.length]); $('vor').onclick = () => nachbar(-1); $('nach').onclick = () => nachbar(1); $('zu').onclick = () => dlg.close();
  const text = an => { if (an) $('hinw').style.opacity = 0; $('txt').classList.toggle('auf', an); $('info').setAttribute('aria-expanded', an); }; $('info').onclick = () => text($('info').getAttribute('aria-expanded') !== 'true');
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); }); dlg.addEventListener('keydown', e => { if (document.activeElement === $('d3') && d3 && e.key.startsWith('Arrow')) { d3.dreh = 0; d3.z.yaw += { ArrowLeft: -.2, ArrowRight: .2 }[e.key] || 0; d3.z.pit = Math.max(.02, Math.min(1.5, d3.z.pit + ({ ArrowUp: .12, ArrowDown: -.12 }[e.key] || 0))); d3.wach(); e.preventDefault(); return; } if (e.key === 'ArrowLeft') nachbar(-1); if (e.key === 'ArrowRight') nachbar(1); });
  $('zeig').onclick = () => { const n = akt; dlg.close(); knopf[n].scrollIntoView({ block: 'nearest', inline: 'center' }); hin(...mitteVon(n), Math.max(1.3, Math.min(2.4, W / 260)), 1500); };
  $('stil').onclick = e => { const b = e.target.closest('button'); if (!b) return; stil = b.dataset.s; $('stil').querySelectorAll('button').forEach(q => q.setAttribute('aria-pressed', q === b)); bild(); };
  /* ---- Старт: ратуша крупно ---- */
  $('stand').textContent = `Зданий: ${namen.length}. Нажмите на точку`;
  groesse(); { const [x, y] = mitteVon(D.karten.neuesRathaus != null ? 'neuesRathaus' : namen[0]), z = Math.max(.9, Math.min(1.9, W / 330)); v.z = z; v.x = W / 2 - x * z; v.y = H / 2 - (y - 10) * z; grenze(); bild(); }
  new ResizeObserver(groesse).observe(map);
}
