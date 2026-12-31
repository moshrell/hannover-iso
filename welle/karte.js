/* karte.js — die Leinewelle lebt auf der Nachtkarte: Schaum, Licht, Surfer, Wartende. Zeichnet in die Leinwand der Karte (Einheiten = Weltbild von karte3d.js).
   const w = new WelleKarte('figuren.webp'); w.mal(cx, v, R, sekunden);   v = { x, y, z } wie in karte3d.js */
class WelleKarte {
  constructor(url) {
    this.x = 17569.6; this.y = 11751; this.b = 13.4;      // Mitte und Breite des Flusses an der Treppe zur Leinewelle (OSM w1168204673)
    this.im = new Image(); this.im.src = url; const n = 128, N = this.N = new Float32Array(n * n); let z = 11; const zu = () => (z = (z * 16807) % 2147483647) / 2147483647;
    for (let f = 8, am = .55; f <= 64; f *= 2, am *= .55) { const g = Float32Array.from({ length: f * f }, zu); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const u = x / n * f, v = y / n * f, i = u | 0, j = v | 0, e = q => q * q * (3 - 2 * q), a = e(u - i), b = e(v - j), i2 = (i + 1) % f, j2 = (j + 1) % f; N[y * n + x] += am * ((g[j * f + i] * (1 - a) + g[j * f + i2] * a) * (1 - b) + (g[j2 * f + i] * (1 - a) + g[j2 * f + i2] * a) * b); } }
    this.k = 6; this.o = 34; this.u = 7; this.s = document.createElement('canvas'); this.s.width = Math.round(this.b * this.k); this.s.height = (this.o + this.u) * this.k; this.c = this.s.getContext('2d'); this.d = this.c.createImageData(this.s.width, this.s.height); this.tz = -1;
    this.leute = [[-9.3, -7.0, 6], [-8.6, -3.4, 7], [-9.6, .4, 8], [-11.6, 3.6, 10], [8.9, -12.2, 9], [9.4, -8.6, 11], [8.7, -5.2, 10], [9.3, -1.4, 9], [8.8, 2.4, 11], [-10.4, -11, 9]];
  }
  probe(x, y) { const n = 128; x = ((x % n) + n) % n; y = ((y % n) + n) % n; const i = x | 0, j = y | 0, a = x - i, b = y - j, N = this.N, i2 = (i + 1) & 127, j2 = (j + 1) & 127; return (N[j * n + i] * (1 - a) + N[j * n + i2] * a) * (1 - b) + (N[j2 * n + i] * (1 - a) + N[j2 * n + i2] * a) * b; }
  schaum(t, sx) {
    const W = this.s.width, H = this.s.height, D = this.d.data, k = this.k, ss = (a, b, v) => { v = Math.min(1, Math.max(0, (v - a) / (b - a))); return v * v * (3 - 2 * v); };
    for (let j = 0; j < H; j++) { const y = this.o - j / k; for (let i = 0; i < W; i++) {        // y = Meter flussabwärts vom Kamm (auf der Karte nach oben)
      const x = i / k - this.b / 2, r = Math.abs(x) / (this.b / 2), n = this.probe(x * 5 + 20, (y - t * 5) * 2.6) * .6 + this.probe(x * 10, (y - t * 6.5) * 5 + 40) * .45, kamm = Math.sin(x * .8 + t * .9) * .35;
      let m = ss(-.5, .8, y + kamm) * (.66 + .55 * Math.exp(-Math.max(0, y) / 4)) * Math.exp(-Math.max(0, y - 9) / 14) * (1 - ss(this.o - 9, this.o, y)); const dx = (x - sx) / (.7 + Math.max(0, y + 2) * .16); if (y > -2.4) m = Math.max(m, .95 * Math.exp(-dx * dx) * Math.exp(-Math.max(0, y + 2) / 5));
      const rand = 1 - ss(.86, 1, r + (n - .5) * .12), f = ss(.98 - m * .80, 1.20 - m * .80, n) * rand, g = ss(-4.8, -.8, y) * (1 - ss(-.2, 1.4, y)) * rand * (.62 + .5 * this.probe(x * 9, (y - t * 7) * .9)), hell = .60 + .40 * n + .25 * Math.exp(-Math.abs(y) / 3), q = 4 * (j * W + i), a = Math.min(1, f * .95 + g * .72 + .16 * rand * ss(-7, -4, y) * (1 - ss(2, 14, y))), w = f / Math.max(.001, f + g * .75);
      D[q] = (232 * hell - 22) * w + 26 * (1 - w); D[q + 1] = (224 * hell - 18) * w + 150 * (1 - w); D[q + 2] = (208 * hell - 6) * w + 140 * (1 - w); D[q + 3] = 255 * a; } }
    this.c.putImageData(this.d, 0, 0);
  }
  mal(cx, v, R, t) {
    if (v.z < .7) return; const P = 13, lauf = t % P, sturz = lauf > 10.4, ein = Math.min(1, lauf / 1.1), S = Math.sin, bahn = u => S(u * 1.25) * 3.1 + S(u * .53 + 1) * 1.1, sx = bahn(Math.min(t, t - lauf + 10.4)), vx = (bahn(t + .05) - bahn(t - .05)) * 10, da = lauf < 11.2;
    if (Math.abs(t - this.tz) > .045) { this.schaum(t, da ? sx * ein - 6 * (1 - ein) : -99); this.tz = t; }
    const f = R * v.z; cx.save(); cx.setTransform(f, 0, 0, f, R * (v.x + this.x * v.z), R * (v.y + this.y * v.z)); cx.globalAlpha = Math.min(1, (v.z - .7) / .5); const al = cx.globalAlpha;
    cx.globalCompositeOperation = 'lighter';
    const licht = (x, y, r, s, sy) => { cx.save(); cx.translate(x, y); cx.scale(1, sy); const g = cx.createRadialGradient(0, 0, 0, 0, 0, r); g.addColorStop(0, `rgba(255,176,92,${s})`); g.addColorStop(.45, `rgba(255,160,78,${s * .38})`); g.addColorStop(1, 'rgba(255,150,70,0)'); cx.fillStyle = g; cx.fillRect(-r, -r, 2 * r, 2 * r); cx.restore(); }; licht(-9.5, -1, 12, .34, .8); licht(9, -5, 11, .30, 1); for (const [x, y] of [[-12.6, -9], [-12.8, 5], [11.6, -15], [11.4, 1]]) { licht(x, y, 9, .42, .6); licht(x, y - 6.2, 1.5, 1, 1); }
    cx.globalCompositeOperation = 'source-over'; cx.imageSmoothingEnabled = true; cx.imageSmoothingQuality = 'high'; cx.drawImage(this.s, -this.b / 2, -this.o, this.b, this.o + this.u);
    cx.globalCompositeOperation = 'lighter'; licht(0, -1.5, 11, .16, .7); cx.globalCompositeOperation = 'source-over';
    const fig = (i, x, y, g, d = 0) => { if (!this.im.complete || !this.im.naturalWidth) return; cx.save(); cx.translate(x, y); if (d) cx.rotate(d); cx.drawImage(this.im, i * 128, 0, 128, 128, -g / 2, -g * .84, g, g); cx.restore(); }, schatten = (x, y, a) => { cx.fillStyle = `rgba(4,10,18,${a})`; cx.beginPath(); cx.ellipse(x, y, 1.5, .6, 0, 0, 7); cx.fill(); };
    const L = this.leute.map(([x, y, i], n) => ({ y, m: () => { schatten(x, y, .4); fig(i, x, y - Math.max(0, S(t * 5 + n * 2)) * (sturz || i === 9 ? .5 : .08), 7.4); } }));
    if (da) L.push({ y: -1.5, m: () => { if (sturz) { const u = (lauf - 10.4) / .8; cx.globalAlpha = al * Math.max(0, 1 - Math.pow(u, 3)); fig(5, sx, -1.4 - S(u * 3) * 1.6 - u * 1.5, 9.6, u * 1.7); cx.globalAlpha = al; } else { const x = sx * ein - 6.4 * (1 - ein), q = Math.max(-1, Math.min(1, vx / 4.2)); fig(Math.max(0, Math.min(4, Math.round((q + 1) * 2))), x, -.9 - S(ein * Math.PI) * 2.4 + S(t * 5) * .10, 9.6, q * .06); } } });
    for (const [x, y] of [[-12.6, -9], [-12.8, 5], [11.6, -15], [11.4, 1]]) L.push({ y, m: () => { cx.fillStyle = '#10151c'; cx.fillRect(x - .11, y - 6, .22, 6); cx.fillStyle = '#fff1cf'; cx.beginPath(); cx.arc(x, y - 6.2, .42, 0, 7); cx.fill(); } }); L.sort((a, b) => a.y - b.y).forEach(q => q.m());
    if (sturz) { cx.fillStyle = 'rgba(240,238,228,.85)'; const u = (lauf - 10.7) / 1.3; if (u > 0 && u < 1) for (let i = 0; i < 22; i++) { const w = i * 2.4, r = u * (1.2 + (i * 7 % 5) * .55); cx.globalAlpha = al * (1 - u); cx.beginPath(); cx.arc(sx + Math.cos(w) * r, -2.2 - Math.abs(S(w)) * r * 1.5 - u * 2.4 + u * u * 5, .24 + (i % 3) * .1, 0, 7); cx.fill(); } cx.globalAlpha = al; }
    cx.restore();
  }
}
