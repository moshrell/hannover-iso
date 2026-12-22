// GENERIERT von tools/build-landmarks.py aus landmarks/*.js – nicht von Hand ändern

;/* ===== aegidienkirche.js ===== */
/* Aegidienkirche Hannover (Kirchenruine, Mahnmal) – Modul. Lokal: x Ost, y Süd, z Höhe, Gelände z = 1. Turm im Westen (x klein), Chor im Osten.
   Grundriss aus dem OSM-Umriss (Relation 7359339, Maße in m): Turm 8,8 × 10,3, dreischiffige Halle 36 × 21 m mit 5 Jochen (Strebepfeiler im Abstand 6–7,5 m), Polygonchor 3/8 mit 6 m Tiefe.
   Höhen und Zierformen nach den Kameraflügen in ref/aegidienkirche/foto/ (Gesimse, Uhr, Kupferaufsatz von 1958 und Laterne siehe INDEX.md). Alles selbst gezeichnet.
   Ruine: kein Dach, keine Gewölbe, keine Pfeiler im Schiff; nur die Außenwände mit Fensteröffnungen und Jochgiebeln, der Chor und der Westturm stehen. Leere Fenster sind dunkle Öffnungen (.wn.off), nicht beleuchtet. */
ISO.landmark('aegidienkirche', H => {
  const { f2, hl, vl, garch, clockSVG, lathe } = H;
  const Z0 = 1, M = [], add = m => (M.push(m), m);
  const T = 1.1;                                    // Wandstärke
  const WH = 10, GR = 5.4, CH = 8.4;                // Traufhöhe Seitenschiffwand, Giebelhöhe darüber, Chorwand
  const X0 = 8, TX1 = 16.8, TY0 = 5.4, TY1 = 15.7;  // Turm (x 8 … 16,8; y 5,4 … 15,7)
  const XE = 52.4, YN = 1.2, YS = 21.3;             // Ostende der Seitenschiffe, Außenkanten Nord-/Südwand
  const BUT = [18.5, 24.6, 30.8, 37.1, 44.2, 51.7]; // Strebepfeiler (Mitten), 5 Joche dazwischen
  const shadeK = (K, nx, ny) => { const co = (K.view[0] + K.view[1]) / 2, si = (K.view[0] - K.view[1]) / 2; return ny * co + nx * si >= nx * co - ny * si ? 'fr' : 'sd'; };
  // leere Öffnung (Spitzbogen) – dunkles Loch, kein Licht
  const hole = (u, zt, w, hh, wallH) => `<path class="wn off" data-f="1" d="${garch(u - w / 2, wallH - zt, w, hh)}"/>`;
  const shade = (l, h) => `<rect class="ishade" width="${f2(l)}" height="${f2(h)}"/>`;
  // Joch-Fenster einer Seitenschiffwand (u ab x0 der Wand)
  const bayWins = (x0, wallH) => { let s = '';
    for (let i = 0; i < 5; i++) { const a = BUT[i], b = BUT[i + 1], w = i > 2 ? 3 : 2.6; s += hole((a + b) / 2 - x0, WH - .7, w, 6.4, wallH); }
    return s; };
  const buttLines = (x0, len, h) => BUT.filter(b => b > x0 + .3 && b < x0 + len - .3).map(b => vl(b - x0, 0, h)).join('');
  // Jochgiebel auf der Wandkrone (Wandkoordinaten: Fuß y = 0, nach oben negativ); sh = Schattenklasse.
  // Ruine: die Giebel sind unterschiedlich hoch erhalten (hs = Höhenfaktor je Joch), einzelne sind abgebrochen (br = Index, Spitze fehlt, ausgefranste Kante)
  const GS = [1, .94, 1, .8, .92], GN = [.96, 1, .86, 1, .9];
  const gables = (x0, sh, hs, br) => { let s = '';
    for (let i = 0; i < 5; i++) { const a = BUT[i] - x0 + .35, b = BUT[i + 1] - x0 - .35, m = (a + b) / 2, H = GR * hs[i], hw = (b - a) / 2;
      if (i === br) {
        const q = (u, v) => `${f2(m + u * hw)} ${f2(-H * v)}`;
        s += `<path class="rs ${sh}" d="M${f2(a)} 0L${q(-.34, .66)}L${q(-.2, .56)}L${q(-.05, .7)}L${q(.12, .6)}L${q(.3, .72)}L${q(.48, .5)}L${f2(b)} 0Z"/>`
          + `<path class="dt" d="M${f2(a + 1.1)} -.4L${q(-.34, .6)}M${q(.5, .44)}L${f2(b - 1.1)} -.4"/>`;
      } else {
        s += `<path class="rs ${sh}" d="M${f2(a)} 0L${f2(m)} ${f2(-H)}L${f2(b)} 0Z"/><path class="dt" d="M${f2(a + 1.1)} -.4L${f2(m)} ${f2(-H + .7)}L${f2(b - 1.1)} -.4"/>`
          + `<circle class="wn off" data-f="1" cx="${f2(m)}" cy="${f2(-H * .42)}" r=".5"/>`; } }
    return s; };

  // Strebepfeiler (außen, Südseite) mit kleiner Pyramide
  const pier = (K, cx, y0, d, zh) => {
    const a = .5; let s = K.box(cx - a, y0, Z0, 2 * a, d, zh, 'rs', {}, false);
    const c = [[cx - a, y0], [cx + a, y0], [cx + a, y0 + d], [cx - a, y0 + d]];
    for (let i = 0; i < 4; i++) s += K.face([[...c[i], Z0 + zh], [...c[(i + 1) % 4], Z0 + zh], [cx, y0 + d / 2, Z0 + zh + 1.3]], 'st');
    return s; };
  // Grundriss Polygonchor (außen): Ansatz an Ostwand des Schiffs, 3/8-Schluss
  const CP = [[XE, 7.4], [55.3, 7.4], [58.4, 10.3], [58.4, 13.3], [55.3, 16.2], [XE, 16.2]];
  const CI = [[XE, 8.5], [55.3, 8.5], [57.3, 10.7], [57.3, 12.9], [55.3, 15.1], [XE, 15.1]];

  /* ---------- Boden der Ruine (Schiff + Chor), dunkles Pflaster ---------- */
  const floorPts = [[TX1, YN + T], [51.3, YN + T], [51.3, 8.5], ...CI.slice(1, 5).map(p => p), [51.3, 15.1], [51.3, YS - T], [TX1, YS - T]];
  const ground = K => `<path class="pave" d="${K.path(floorPts.map(p => [p[0], p[1], Z0 + .05]))}Z"/><path class="grf" d="${K.path([[TX1 + 2.4, YN + T + 1.6, Z0 + .08], [50, YN + T + 1.6, Z0 + .08], [50, YS - T - 1.6, Z0 + .08], [TX1 + 2.4, YS - T - 1.6, Z0 + .08]])}Z"/>`;

  /* ---------- Nordwand (Innenseite sichtbar), Joche mit Giebeln ---------- */
  add({ id: 'aeN', o: .3, fp: [TX1, YN, XE - 1.1, YN + T], draw: K => {
    const L = XE - 1.1 - TX1;
    let s = K.box(TX1, YN, Z0, L, T, WH, 'rs', {
      S: (l, h) => shade(l, h) + hl(0, l, .5) + buttLines(TX1, l, h) + bayWins(TX1, h),
      E: (l, h) => '' }, true);
    s += K.wall([TX1, YN + T], [XE - 1.1, YN + T], Z0 + WH, Z0 + WH + .01, 'rs', () => gables(TX1, shadeK(K, 0, 1), GN, 2));
    return s; } });

  /* ---------- Westende der Seitenschiffe (stoßen an den Turm) ---------- */
  add({ id: 'aeNw', o: .35, fp: [TX1, YN, TX1 + T, TY0], draw: K =>
    K.box(TX1, YN, Z0, T, TY0 - YN, WH, 'rs', { E: (l, h) => shade(l, h) + hl(0, l, .5) }, true) });
  add({ id: 'aeSw', o: .35, fp: [TX1, TY1, TX1 + T, YS], draw: K =>
    K.box(TX1, TY1, Z0, T, YS - TY1, WH, 'rs', { E: (l, h) => shade(l, h) + hl(0, l, .5) }, true) });

  /* ---------- Ostgiebelwände der Seitenschiffe (neben dem Chor) ---------- */
  const endWall = (id, y0, y1, fpY) => add({ id, o: .4, fp: [XE - 1.1, fpY[0], XE, fpY[1]], draw: K => {
    const wl = y1 - y0;
    let s = K.box(XE - 1.1, y0, Z0, 1.1, wl, WH, 'rs', { E: (l, h) => hl(0, l, .5) + hole(l / 2, WH - .8, 2.2, 6, h), S: (l, h) => hl(0, l, .5) }, true);
    // Giebeldreieck über der Ostwand (u läuft von Süd nach Nord)
    s += K.wall([XE, y1], [XE, y0], Z0 + WH, Z0 + WH + .01, 'rs', l => `<path class="rs ${shadeK(K, 1, 0)}" d="M.3 0L${f2(l / 2)} ${f2(-GR - .6)}L${f2(l - .3)} 0Z"/><path class="dt" d="M1.2 -.4L${f2(l / 2)} ${f2(-GR + .2)}L${f2(l - 1.2)} -.4"/>`);
    return s; } });
  endWall('aeNe', YN, 7.4, [YN, 7.4]);
  endWall('aeSe', 16.2, YS, [16.2, YS]);

  /* ---------- Südwand (Außenseite sichtbar) mit Strebepfeilern ---------- */
  add({ id: 'aeS', o: .5, fp: [TX1, YS - T, XE, YS + .9], draw: K => {
    const L = XE - TX1;
    let s = K.box(TX1, YS - T, Z0, L, T, WH, 'rs', {
      S: (l, h) => hl(0, l, .5) + hl(0, l, h * .38) + bayWins(TX1, h),
      E: (l, h) => hl(0, l, .5) }, true);
    s += K.wall([TX1, YS], [XE, YS], Z0 + WH, Z0 + WH + .01, 'rs', () => gables(TX1, shadeK(K, 0, 1), GS, 3));
    BUT.forEach(b => { s += pier(K, b, YS, .9, WH + 1.6); });
    return s; } });

  /* ---------- Chor: Polygonwand, Fenster, kleiner Mittelgiebel ---------- */
  add({ id: 'aeCh', o: .45, fp: [XE, 7.4, 58.4, 16.2], draw: K => {
    const cen = [(XE + 58.4) / 2, 11.8];
    // Kante so ausrichten, dass die Wandnormale nach außen (inner = false) bzw. nach innen (inner = true) zeigt
    const edge = (A, B, inner) => {
      const nx = -(B[1] - A[1]), ny = B[0] - A[0], mx = (A[0] + B[0]) / 2 - cen[0], my = (A[1] + B[1]) / 2 - cen[1];
      return (nx * mx + ny * my > 0) === inner ? [B, A] : [A, B]; };
    const len = (A, B) => Math.hypot(B[0] - A[0], B[1] - A[1]);
    let s = '';
    // 1) Innenseite der Nordwand des Chors (blickt nach Süden, hinten)
    { const [L, R] = edge(CP[0], CP[1], true);
      s += K.wall(L, R, Z0, Z0 + CH, 'rs', (w, h) => shade(w, h) + hl(0, w, .5)); }
    // 2) Außenflächen von hinten nach vorn
    const fac = [1, 2, 3, 4].map(i => { const A = CP[i], B = CP[i + 1]; return { i, A, B, d: K.depth((A[0] + B[0]) / 2, (A[1] + B[1]) / 2) }; }).sort((p, q) => p.d - q.d);
    fac.forEach(({ i, A, B }) => {
      const [L, R] = edge(A, B, false), mid = i === 2;
      s += K.wall(L, R, Z0, Z0 + CH, 'rs', (w, h) => hl(0, w, .5) + hl(0, w, h * .5) + hole(w / 2, CH - .7, mid ? 1.5 : 1.3, 5.2, h) + (w > 2 ? vl(.4, 0, h) + vl(w - .4, 0, h) : '')); });
    // 3) Wandkrone als offenes U (der Chorbogen zum Schiff bleibt frei)
    const U = [...CP, ...CI.slice().reverse()].map(p => [p[0], p[1], Z0 + CH]);
    s += `<path class="rs tp" d="${K.path(U)}Z"/>`;
    // 4) kleiner Giebel über der Ostfläche (steht vor der Wandkrone)
    { const [L, R] = edge(CP[2], CP[3], false);
      s += K.wall(L, R, Z0 + CH, Z0 + CH + .01, 'rs', w => `<path class="rs ${shadeK(K, 1, 0)}" d="M.4 0L${f2(w / 2)} -2.8L${f2(w - .4)} 0Z"/><circle class="wn off" data-f="1" cx="${f2(w / 2)}" cy="-1.1" r=".38"/>`); }
    return s; } });

  /* ---------- Westturm: Barockfassade (1703–1711), Kupferaufsatz von 1958 ---------- */
  add({ id: 'aeTower', o: .7, fp: [X0, TY0, TX1, TY1], draw: K => {
    const cx = (X0 + TX1) / 2, cy = (TY0 + TY1) / 2, w = TX1 - X0, d = TY1 - TY0;
    const face = nx => shadeK(K, nx, 1 - nx);
    // Stufen (Höhen über Gelände): Sockel/Backstein 0–16, Sockelgesims 16–18,7, Glockengeschoss 18,7–27,5, Gesims –29,4, Uhrgeschoss –35,2, Kranzgesims –37,7
    const quoins = (len, h) => vl(.9, 0, h) + vl(len - .9, 0, h);
    const lowS = (len, h) => quoins(len, h) + hl(0, len, 2.5) + hl(0, len, 6.5) + hl(0, len, 11) + hole(len / 2, 12.6, 1.5, 4.4, h);
    const lowE = (len, h) => {
      const bk = `<rect class="bk ${shadeK(K, 1, 0)}" x="1" y=".3" width="${f2(len - 2)}" height="${f2(h - .3)}"/>`;
      return quoins(len, h) + bk + hole(len / 2, 9.4, 4.4, 9.2, h) + hole(len / 2, 14.3, 1.3, 2.8, h) + hl(1, len - 1, 3.5); };
    let s = K.box(X0, TY0, Z0, w, d, 16, 'rs', { S: lowS, E: lowE }, false);
    s += K.box(X0 - .45, TY0 - .45, Z0 + 16, w + .9, d + .9, 2.7, 'rs', {
      S: (l, h) => hl(0, l, .9) + hl(0, l, 1.8), E: (l, h) => hl(0, l, .9) + hl(0, l, 1.8) }, true);
    const belf = (len, h) => quoins(len, h) + hole(len / 2, 7.2, 2.0, 5.6, h) + vl(2.6, .4, h - .4) + vl(len - 2.6, .4, h - .4) + hl(0, len, h - 1.2);
    s += K.box(X0, TY0, Z0 + 18.7, w, d, 8.8, 'rs', { S: belf, E: belf }, false);
    s += K.box(X0 - .4, TY0 - .4, Z0 + 27.5, w + .8, d + .8, 1.9, 'rs', { S: (l, h) => hl(0, l, .6) + hl(0, l, 1.3), E: (l, h) => hl(0, l, .6) + hl(0, l, 1.3) }, true);
    const clk = (len, h) => quoins(len, h) + clockSVG(len / 2, h * .46, 1.55) + `<rect class="dt" x="${f2(len / 2 - .45)}" y="${f2(h - 2.2)}" width=".9" height=".9"/>` + hl(0, len, h - .6);
    s += K.box(X0, TY0, Z0 + 29.4, w, d, 5.8, 'rs', { S: clk, E: clk }, false);
    s += K.box(X0 - .8, TY0 - .8, Z0 + 35.2, w + 1.6, d + 1.6, 2.5, 'rs', { S: (l, h) => hl(0, l, .7) + hl(0, l, 1.6), E: (l, h) => hl(0, l, .7) + hl(0, l, 1.6) }, true);
    // Kupferaufsatz (1958): achteckiger Sockel, offene Laterne, Haube, Spitze
    const z = Z0 + 37.7;
    s += lathe(K, cx, cy, [[z, 3.5], [z + 3.3, 3.6], [z + 4.8, 2.2]], 'cu', 4, [1]);
    // Laterne: offener Rahmen, Sanduhrform (unten ausladend, Taille, oben wieder breiter); innen dunkel, darin das Glockengeschoss (schwach beleuchtet)
    s += lathe(K, cx, cy, [[z + 4.8, 2.9], [z + 5.4, 2.9]], 'cu');
    const pr = [[z + 5.4, 2.9], [z + 6.3, 2.1], [z + 9.2, 1.75], [z + 11.6, 2.0], [z + 13.6, 2.6]];
    s += lathe(K, cx, cy, pr.map(([zz, r]) => [zz, r * .92]), 'brz', 0);
    s += `<g class="lant-h" filter="url(#bloom)">${lathe(K, cx, cy, [[z + 6, .9], [z + 12.4, .9]], '')}</g>`;
    s += lathe(K, cx, cy, [[z + 6, .6], [z + 12.4, .6]], 'lant', 0);
    const posts = []; for (let i = 0; i < 8; i++) { const a = Math.PI * 2 * (i + .5) / 8; if (K.facing(Math.cos(a), Math.sin(a)) > 0) posts.push(a); }
    posts.sort((p, q) => (Math.cos(p) + Math.sin(p)) - (Math.cos(q) + Math.sin(q)));
    posts.forEach(a => { const rr = 2.05; s += K.box(cx + rr * Math.cos(a) - .18, cy + rr * Math.sin(a) - .18, z + 5.4, .36, .36, 8.2, 'cu', {}, false); });
    s += lathe(K, cx, cy, [[z + 13.0, 2.5], [z + 13.6, 2.7]], 'cu');
    // Haube: flache Kupferhaube mit aufgebogenem Rand, kurze Spitze
    s += lathe(K, cx, cy, [[z + 13.6, 2.7], [z + 14.2, 3.6], [z + 14.8, 3.7], [z + 15.5, 3.2], [z + 16.4, 2.2], [z + 17.0, 1.2], [z + 17.4, .6]], 'cu', 4, [1, 2]);
    s += `<path class="dt cu-d" d="${K.path([[cx, cy, z + 17.4], [cx, cy, z + 19.8]])}"/>`;
    return s; } });

  return { mods: M, ground, lc: [33.2, 11.1], z0: 0, top: [12.4, 10.5, 57], pin: [33.2, 11.1, 21], label: 'Aegidienkirche', h: 57, len: 50.3 };
});


;/* ===== altesRathaus.js ===== */
/* Altes Rathaus (Hannover) – Modul v2, nach Google-Earth-Kadern ref/altesRathaus/foto/v_01…v_11 (siehe ref/altesRathaus/INDEX.md).
   Lokales System = Mindestrechteck des OSM-Umrisses (w5121356), 54,4 × 35,7 m, Achsen um 49° gegen Ost gedreht:
   lokal +x = Südostende (Richtung Karmarschstraße), lokal x = 0 = Nordwestseite zum Marktplatz / zur Marktkirche; y = 0 = Nordostseite, +y = Südwestseite.
   Aufbau (Backsteingotik, Treppengiebel): Nordwestbau (x 0–22, First parallel zur Marktfront, Treppengiebel zu NO und SW) · Mittelteil mit glasüberdachtem Hof,
   NO-Flügel (rotes Dach) und SW-Flügel (graues Flachdach mit Klimageräten) · Südostbau (x 38–54,4, First parallel zur SO-Stirnseite, Mittelgiebel zur Stirnseite, Treppengiebel zur SW-Seite).
   Auf den Kadern verdeckt ein Gerüst Teile der SO-Fassade: dort Gliederung nach der Marktfront, siehe README. */
(() => {
  const Z0 = 1;
  ISO.landmark('altesRathaus', H => {
    const { f2, hl, winR, winG, wins, frieze, groupM, sgable, roofPlane } = H, M = [], add = m => (M.push(m), m);
    const LX = 54.4, LY = 35.7;          // Umriss lokal
    const EA = 14;                       // Traufe
    const GL = 8;                        // Glasdach über dem Hof
    const FL = 17;                       // Flachdach SW-Flügel
    const RG_NW = 26, RG_NO = 19.5, RG_SO = 22;   // Firsthöhen
    const XS = 38, XR = 44.5;          // Südostbau beginnt bei x = XS, sein First (parallel zur SO-Stirnwand) liegt bei x = XR
    // Schattierung wie die Wand (Normale nx, ny), für Treppengiebel
    const shade = (K, nx, ny) => (ny * K.view[0] - nx * K.view[1]) >= 0 ? 'fr' : 'sd';

    // Backsteinfassade: unten Arkade (Spitzbögen), darüber Fensterreihen zwischen Zierbändern (Wandkoordinaten: v nach unten ab Traufe)
    const brick = step => (len, h) => {
      const n = Math.max(1, Math.round(len / step)), st = len / n, arc = h - 4.3;
      let q = hl(0, len, .5) + hl(0, len, h - .8), w = '';
      for (let i = 0; i < n; i++) {
        const u = st * (i + .5);
        w += winG(u - 1.5, arc, 3, h - arc, 0, ' dim');
      }
      for (let y = 1.8, k = 0; y + 2.6 < arc - .6; y += 4.6, k++) {
        q += frieze(len, y + 2.8);
        for (let i = 0; i < n; i++) {
          const u = st * (i + .5);
          q += `<path class="dt" d="M${f2(u - 1.7)} ${f2(y - .2)}A1.9 1.2 0 0 1 ${f2(u + 1.7)} ${f2(y - .2)}"/>`;
          w += winR(u - 1.5, y, 1.3, 2.6, 2 + (k > 0 ? 0 : 1)) + winR(u + .2, y, 1.3, 2.6, 2);
        }
      }
      return groupM('bk', q + wins(w));
    };
    // Zwerchhaus der Marktfront: Wandstück über der Traufe mit zwei Fenstern
    const zw = (len, h) => groupM('bk', hl(0, len, .4) + wins(winG(len * .5 - 1.9, 1.3, 1.5, h - 1.7, 3) + winG(len * .5 + .4, 1.3, 1.5, h - 1.7, 3)));
    // Hofwand über dem Glasdach: eine Reihe hoher Rundbogenfenster
    const court = (len, h) => {
      const n = Math.max(1, Math.round(len / 3.2)), st = len / n;
      let q = hl(0, len, .5) + hl(0, len, h - .6), w = '';
      for (let i = 0; i < n; i++) w += winG(st * (i + .5) - .9, 1, 1.8, h - 1.8, 1);
      return groupM('bk', q + wins(w));
    };

    // ---------- Nordwestbau: Marktfront nach NW (hier verdeckt), Treppengiebel zur SW-Seite ----------
    add({ id: 'arNW', b: 'ar', o: .4, fp: [0, 0, 22, LY], draw: K => {
      let s = '';
      s += K.wall([0, LY], [22, LY], Z0, EA, 'bk', brick(4.4));
      s += K.wall([22, LY], [22, 0], GL, EA, 'bk', court);
      s += roofPlane(K, [[22, LY, EA], [22, 0, EA], [11, 0, RG_NW], [11, LY, RG_NW]]);
      // zwei Dachflächenfenster in der SO-Dachfläche (Kader v_06)
      const zr = x => RG_NW - (x - 11) / 11 * (RG_NW - EA);
      [[13.5, 17, 7.5, 12], [13.5, 17, 23, 27.5]].forEach(([x0, x1, y0, y1]) => { s += K.poly([[x0, y0, zr(x0)], [x0, y1, zr(x0)], [x1, y1, zr(x1)], [x1, y0, zr(x1)]], 'gl'); });
      s += K.wall([0, LY], [22, LY], EA, EA + .01, 'bk', () => groupM('bk', frieze(22, -.4) + sgable(22, (RG_NW - EA) * 1.3, 5, 'bk', shade(K, 0, 1), 4, 3)));
      // Nordostseite (Kader v_01, v_03, v_10): Arkade, zwei Fensterreihen, Treppengiebel
      s += K.wall([22, 0], [0, 0], Z0, EA, 'bk', brick(4.4));
      s += K.wall([22, 0], [0, 0], EA, EA + .01, 'bk', () => groupM('bk', frieze(22, -.4) + sgable(22, (RG_NW - EA) * 1.3, 5, 'bk', shade(K, 0, -1), 4, 3)));
      // Nordwest-Dachfläche (zur Marktkirche) und Marktfront (Kader v_07–v_09): Arkade, drei Zwerchhäuser bei ≈ 22 %, 52 %, 80 % der Breite
      s += roofPlane(K, [[0, LY, EA], [0, 0, EA], [11, 0, RG_NW], [11, LY, RG_NW]]);
      s += K.wall([0, 0], [0, LY], Z0, EA, 'bk', brick(4.46));
      [.22, .52, .8].forEach(t => {
        const y0 = t * LY - 3.2;
        s += K.wall([0, y0], [0, y0 + 6.4], EA, EA + 4.5, 'bk', zw);
        s += K.wall([0, y0], [0, y0 + 6.4], EA + 4.5, EA + 4.51, 'bk', () => groupM('bk', sgable(6.4, 6.2, 2, 'bk', shade(K, -1, 0), 1, 4)));
      });
      return s;
    } });

    // ---------- Mittelteil: NO-Flügel, Hof mit Glasdach, SW-Flügel ----------
    add({ id: 'arMid', b: 'ar', o: .4, fp: [22, 0, XS, LY], draw: K => {
      let s = '';
      // NO-Flügel: rotes Dach, First in x-Richtung
      s += K.wall([22, 9], [XS, 9], GL, EA, 'bk', court);
      s += roofPlane(K, [[22, 9, EA], [XS, 9, EA], [XS, 4.5, RG_NO], [22, 4.5, RG_NO]]);
      // zwei Gauben in der SW-Dachfläche des NO-Flügels (Kader v_04)
      const zn = y => EA + (9 - y) / 4.5 * (RG_NO - EA);
      [[27, 29.8], [33, 35.8]].forEach(([x0, x1]) => { s += K.poly([[x0, 6.8, zn(6.8)], [x0, 5.6, zn(5.6)], [x1, 5.6, zn(5.6)], [x1, 6.8, zn(6.8)]], 'gl'); });
      // NO-Wand und NO-Dachfläche des NO-Flügels (Kader v_01, v_03)
      s += K.wall([XS, 0], [22, 0], Z0, EA, 'bk', brick(4));
      s += roofPlane(K, [[XS, 0, EA], [22, 0, EA], [22, 4.5, RG_NO], [XS, 4.5, RG_NO]]);
      // Hof mit Glasdach
      s += K.poly([[22, 9, GL], [XS, 9, GL], [XS, 26, GL], [22, 26, GL]], 'gl');
      for (let y = 11; y < 26; y += 2) s += `<path class="dt" d="${K.path([[22, y, GL], [XS, y, GL]])}"/>`;
      for (let x = 25; x < XS; x += 3) s += `<path class="dt" d="${K.path([[x, 9, GL], [x, 26, GL]])}"/>`;
      // SW-Flügel: Backsteinwand, graues Flachdach mit Klimageräten
      s += K.wall([22, LY], [XS, LY], Z0, FL, 'bk', brick(4));
      s += K.wall([XS, 26], [22, 26], GL, FL, 'bk', court);       // Hofseite des SW-Flügels (sichtbar bei Blick von Nordost / Nordwest)
      s += K.wall([XS, 9], [XS, 26], GL, EA, 'bk', court);        // Hofseite des Südostbaus
      s += K.face([[22, 26, FL], [XS, 26, FL], [XS, LY, FL], [22, LY, FL]], 'sl');
      [[24.5, 28.4], [27.6, 28.4], [30.7, 28.4], [24.5, 31.4], [30.7, 31.4]].forEach(([x, y]) => { s += K.box(x, y, FL, 2.4, 1.6, 1.1, 'pl', {}, true); });
      return s;
    } });

    // ---------- Südostbau: First parallel zur SO-Stirnwand, Mittelgiebel zur Stirnseite, Treppengiebel zur SW-Seite ----------
    add({ id: 'arSE', b: 'ar', o: .4, fp: [XS, 0, LX, LY], draw: K => {
      let s = '';
      s += K.wall([XS, LY], [LX, LY], Z0, EA, 'bk', brick(4.1));
      s += K.wall([LX, LY], [LX, 0], Z0, EA, 'bk', brick(4.5));
      s += roofPlane(K, [[LX, LY, EA], [LX, 0, EA], [XR, 0, RG_SO], [XR, LY, RG_SO]]);
      s += K.wall([XS, LY], [LX, LY], EA, EA + .01, 'bk', () => groupM('bk', frieze(LX - XS, -.4) + sgable(LX - XS, (RG_SO - EA) * 1.5, 4, 'bk', shade(K, 0, 1), 3, 3)));
      // Nordostseite des Südostbaus (Kader v_01, v_03): Arkade, Fensterreihen, Treppengiebel
      s += K.wall([LX, 0], [XS, 0], Z0, EA, 'bk', brick(4.1));
      s += roofPlane(K, [[XS, 0, EA], [XS, LY, EA], [XR, LY, RG_SO], [XR, 0, RG_SO]]);
      s += K.wall([LX, 0], [XS, 0], EA, EA + .01, 'bk', () => groupM('bk', frieze(LX - XS, -.4) + sgable(LX - XS, (RG_SO - EA) * 1.5, 4, 'bk', shade(K, 0, -1), 3, 3)));
      s += K.wall([LX, 26.85], [LX, 8.85], EA, EA + .01, 'bk', () => groupM('bk', frieze(18, -.4) + sgable(18, 11, 4, 'bk', shade(K, 1, 0), 4, 3)));
      return s;
    } });

    return { mods: M, lc: [LX / 2, LY / 2], z0: 0, top: [LX, LY / 2, RG_SO], pin: [LX / 2, LY / 2, 25], label: 'Altes Rathaus', h: RG_SO, len: LX };
  });
})();


;/* ===== anzeiger.js ===== */
/* Anzeiger-Hochhaus Hannover (Fritz Höger, 1927–28) – Modul. Lokal: x ≈ Süd (lange Achse), y ≈ West, z Höhe, Gelände z = 1.
   Grundriss aus dem OSM-Umriss (way 304133007): Ostriegel x 0–32,3 × y 0–14,2 (lange Fassade zur Goseriede) und Westvorbau x 4,9–26,9 × y 14,2–23,6 (Westfassade mit der Schrift ANZEIGER).
   Dunkler Klinker mit Pfeilern, schmale Fenster dazwischen, Arkadengeschoss, oben Schlitzfenster unter dem Gesims; darüber die grüne Kupferkuppel (ehem. Planetarium).
   Im Abendlicht leuchten Schrift, Schlitzfenster und Pfeilerbänder (Vorbild: Nachtfoto in ref/anzeiger/foto/). Im festen Blickwinkel (aus Südosten) sind Ost- und Südfassade sichtbar,
   die Westfassade mit der Schrift nur in der Detailkarte (Studio). Höhen aus den Kadern geschätzt, siehe ref/anzeiger/README.md. */
(() => {
  const Z0 = 1;
  ISO.landmark('anzeiger', H => {
    const { f2, hl, winR, winG, wins, lathe, groupM } = H, M = [], add = m => (M.push(m), m);
    const PITCH = 2.3;                                    // Pfeilerabstand
    const HT = 39;                                        // Traufe (Oberkante Gesims) über Gelände: Gesamthöhe 51 m (structurae, archiweb, Aurubis) – Kuppel 12 m = 39 m bis Gesims
    const MX1 = 32.3, MY1 = 14.2, WX0 = 4.9, WX1 = 26.9, WY1 = 23.6;   // Ostriegel (y 0–MY1) / Westvorbau (y MY1–WY1)
    const DCX = MX1 / 2, DCY = WY1 / 2, DR = 10.1, DH = 12;   // Kuppelmitte, -radius (Ø ≈ 18 m ≈ 0,8 × Breite der Schriftfassade, Nachtfoto) und -höhe (12 m)

    /* ---------- Fassade (Wandkoordinaten: u entlang, y von der Oberkante nach unten) ---------- */
    const bays = len => { const a = [], n = Math.max(1, Math.round(len / PITCH)), p = len / n; for (let i = 0; i < n; i++) a.push([i * p, p]); return a; };
    const facade = (len, h, letters) => {
      let q = hl(0, len, .5) + hl(0, len, 8.4) + hl(0, len, h - 5.4), w = '', led = '';
      const rows = Math.floor((h - 8.4 - 6.4) / 3.3);
      bays(len).forEach(([u, p], i) => {
        if (i) q += `<path class="dt" d="M${f2(u - .42)} 1V${f2(h - .6)}M${f2(u + .42)} 1V${f2(h - .6)}"/>`;                       // Pfeiler (zwei Kanten)
        w += `<rect class="wn hi" data-f="4" x="${f2(u + p / 2 - .17)}" y="3.9" width=".34" height="3.6"/>`;                      // Schlitzfenster unter dem Gesims
        for (let r = 0; r < rows; r++) w += winR(u + .6, 9.3 + r * 3.3, p - 1.2, 2.2, Math.min(4, 1 + Math.floor(r / 3)));       // Fensterreihen
        w += winG(u + .55, h - 5, p - 1.1, 4.5, 0, ' off');                                                                      // Arkadengeschoss unten
        if (i) led += `<rect class="neon" x="${f2(u - .09)}" y=".6" width=".18" height="${f2(h - 6)}"/>`;               // Leuchtbänder an den Pfeilern (Nachtfoto)
      });
      let s = groupM('kl', q) + wins(w + led);
      if (letters) s += `<g class="wins"><text class="ltr" x="${f2(len * .1)}" y="3.5" font-size="3.3" font-weight="700" font-family="Arial,Helvetica,sans-serif" textLength="${f2(len * .8)}" lengthAdjust="spacing">ANZEIGER</text></g>`;
      return s;
    };
    // spitze Pfeilerköpfe auf dem Gesims
    const crown = len => { let s = ''; bays(len).forEach(([u], i) => { if (i) s += `<path class="kl fr" d="M${f2(u - .38)} 0V-1L${f2(u)} -1.9L${f2(u + .38)} -1V0Z"/>`; }); return s; };

    /* ---------- Westvorbau (hinten) und Ostriegel (vorn), beide bis zur Traufe ---------- */
    add({ id: 'azBody', fp: [0, 0, MX1, WY1], draw: K => {
      const f = l => facade(l, HT, false);
      const west = () => K.box(WX0, MY1, Z0, WX1 - WX0, WY1 - MY1, HT, 'kl', { N: f, E: f, W: f, S: l => facade(l, HT, true) }, true);   // S = Westfassade: Schrift
      const east = () => K.box(0, 0, Z0, MX1, MY1, HT, 'kl', { N: f, E: f, S: f, W: f }, true);
      let s = K.view[1] > 0 ? east() + west() : west() + east();                                                                             // je nach Blickrichtung: was weiter hinten liegt, zuerst
      s += K.wall([MX1, 0], [MX1, MY1], Z0 + HT, Z0 + HT + .01, 'kl', crown) + K.wall([MX1, MY1], [0, MY1], Z0 + HT, Z0 + HT + .01, 'kl', crown);
      return s;
    } });

    /* ---------- Kuppel: überhöhte Halbkugel (12 m hoch, Ø ≈ 18 m) mit Rippen, Fugenringen und kleiner Laterne ---------- */
    add({ id: 'azDome', fp: [0, 0, MX1, WY1], above: 'azBody', draw: K => {
      const zk = Z0 + HT, prof = []; for (let i = 0; i <= 14; i++) { const t = i / 14; prof.push([zk + DH * Math.sin(t * Math.PI / 2), DR * Math.pow(Math.cos(t * Math.PI / 2), .94) + .1]); }
      let s = lathe(K, DCX, DCY, [[zk, DR + .7], [zk + .9, DR + .7]], 'kl tp', 0) + lathe(K, DCX, DCY, prof, 'cu', 0, []) + H.round(K, DCX, DCY, prof, 7, .07);
      { let d = ''; for (let i = 0; i < 28; i++) { const a = Math.PI * 2 * i / 28; if (K.facing(Math.cos(a), Math.sin(a)) > 0) d += K.path(prof.slice(0, 13).map(([z, r]) => [DCX + r * Math.cos(a), DCY + r * Math.sin(a), z])); } s += `<path class="dt cu-d" opacity=".75" d="${d}"/>`; }
      // Fugenringe: sichtbare Hälfte, an Lücken unterbrochen (keine Sehne quer über die Kuppel)
      [2, 4, 6, 8, 10].forEach(i => {
        const [z, r] = prof[i]; let seg = [], d = '';
        for (let j = 0; j <= 72; j++) { const a = Math.PI * 2 * j / 72; if (K.facing(Math.cos(a), Math.sin(a)) > .02) seg.push([DCX + r * Math.cos(a), DCY + r * Math.sin(a), z]); else { if (seg.length > 1) d += K.path(seg); seg = []; } }
        if (seg.length > 1) d += K.path(seg);
        s += `<path class="dt cu-d" d="${d}"/>`;
      });
      s += lathe(K, DCX, DCY, [[zk + DH - .5, 3], [zk + DH, 3.1], [zk + DH + .9, .2]], 'cu', 6, [1]);   // Laterne auf dem Scheitel
      return s;
    } });

    return { mods: M, lc: [MX1 / 2, WY1 / 2], z0: 0, top: [DCX, DCY, Z0 + HT + DH + 1], label: 'Anzeiger-Hochhaus', h: 51, len: 32.3, pin: [DCX, DCY, Z0 + HT + DH + 5] };
  });
})();


;/* ===== beginenturm.js ===== */
/* Beginenturm (um 1357, Am Hohen Ufer 3, Hannover) – Modul. Einziger vollständig erhaltener Turm der mittelalterlichen Stadtbefestigung, heute Teil des Historischen Museums.
   Runder Wehrturm aus hellem Kalk-Bruchstein, unten leicht verbreitert, zwei Mauerbänder, wenige Schießscharten, Konsolkranz, zwölfseitiges Biberschwanz-Pyramidendach.
   Gesamthöhe 24 m (hannover.de); Wand ≈ 19,2 m, Kranz ≈ 0,8 m, Dach ≈ 4 m (aus den Kadern ref/beginenturm/foto/ v_01–v_04 nachgemessen).
   Lokal: x Ost, y Süd (face = echte Himmelsrichtungen), z Höhe, Gelände z = 1. Lage der Öffnungen nach den Kadern:
   Süd (v_04): Scharte oben (z ≈ 16), ausgebrochenes Loch (z ≈ 9); Nord (v_01/v_02): Scharte oben mit Wappenstein (z ≈ 17); WNW (v_03): Wappenstein oben, Scharte (z ≈ 10,5).
   Die Ostseite verdeckt der Museumsbau (nicht gezeichnet), v_05 zeigt einen anderen, quadratischen Turm. Alles selbst gezeichnet. */
(() => {
  const Z0 = 1, C = 5, R = 4.9, TAU = Math.PI * 2;
  const ZW = 19.2, ZK = 20.0, ZT = 24.0;                  // Oberkante der Wand, Oberkante des Konsolkranzes, Dachspitze (m über Gelände)
  ISO.landmark('beginenturm', H => {
    const { f2, hull, lathe, rnd, setSeed } = H, M = [];
    const vis = (K, a) => K.facing(Math.cos(a), Math.sin(a)) > 0;
    const dk = (K, a) => Math.sin(a) * K.view[0] - Math.cos(a) * K.view[1] < 0;
    const pathOf = pts => 'M' + hull(pts).map(p => p.map(f2).join(' ')).join('L') + 'Z';
    const rAt = z => z < 4.2 ? 5.35 - (5.35 - R - .1) * z / 4.2 : R + .1 - .1 * Math.min(1, (z - 4.2) / 3);   // verbreiterter Sockel, darüber fast zylindrisch
    // Fläche der sichtbaren Mantelhälfte zwischen zwei Höhen (für Anstrahlung unten / Abdunklung oben, wie wsh/wsl bei K.wall)
    const band = (K, z0, z1) => {
      const pts = []; for (let i = 0; i < 60; i++) { const a = TAU * i / 60; if (vis(K, a)) [z0, z1].forEach(z => pts.push(K.P(C + rAt(z) * Math.cos(a), C + rAt(z) * Math.sin(a), Z0 + z))); }
      return pts.length > 2 ? pathOf(pts) : '';
    };
    // sichtbare Bogenstücke eines Rings (r, z) als Teilpfade; an der Rückseite wird getrennt, damit keine Sehne entsteht
    const arcs = (K, r, z, step = 72) => { let d = '', run = []; const flush = () => { if (run.length > 1) d += K.path(run); run = []; }; for (let i = 0; i <= step; i++) { const a = TAU * i / step; if (!vis(K, a)) { flush(); continue; } run.push([C + r * Math.cos(a), C + r * Math.sin(a), Z0 + z]); } flush(); return d; };
    const at = (K, a, z, r) => K.P(C + r * Math.cos(a), C + r * Math.sin(a), Z0 + z);

    M.push({ id: 'bt', fp: [0, 0, 10, 10], draw: K => {
      const wall = [[Z0, 5.35], [Z0 + 4.2, R + .1], [Z0 + ZW, R - .05]];
      let s = lathe(K, C, C, wall, 'rs fr', 0) + H.round(K, C, C, wall);
      // Licht am Abend: Anstrahlung des Sockels, Abdunklung nach oben (Klassen wsl/wsh, Deckkraft kommt aus dem CSS)
      for (let i = 0; i < 9; i++) { const u = band(K, 0, 1 + i * 1.1), o = band(K, 7 + i * 1.3, ZW);
        if (u) s += `<path class="wsl" fill="#FFCF73" fill-opacity=".32" opacity="0" d="${u}"/>`; if (o) s += `<path class="wsh" fill="#000" fill-opacity=".4" opacity="0" d="${o}"/>`; }

      // Bruchsteinmauerwerk: unregelmäßige Lagen mit Lücken und kurzen Stoßfugen (ein Pfad, damit die Karte leicht bleibt)
      setSeed(11);
      let mas = '';
      for (let z = 1.1, k = 0; z < ZW - .5; z += .8 + rnd() * .35, k++) {
        let run = [];
        const flush = () => { if (run.length > 1) mas += K.path(run); run = []; };
        for (let i = 0; i <= 72; i++) {
          const a = TAU * i / 72;
          if (!vis(K, a) || rnd() < .3) { flush(); continue; }
          const r = rAt(z) + .02; run.push([C + r * Math.cos(a), C + r * Math.sin(a), Z0 + z]);
        }
        flush();
        for (let j = 0; j < 5; j++) { const a = Math.PI * (rnd() * 2 - .5); if (!vis(K, a)) continue; const r = rAt(z) + .02; mas += K.path([[C + r * Math.cos(a), C + r * Math.sin(a), Z0 + z], [C + r * Math.cos(a), C + r * Math.sin(a), Z0 + z + .7]]); }
      }
      s += `<path class="dt" opacity=".26" d="${mas}"/>`;

      // zwei Mauerbänder (kleine Rücksprünge): Kante und Schattenlinie darunter
      [7.2, 14.4].forEach(z => { s += `<path class="dt" stroke-width="1.1" d="${arcs(K, R + .16, z)}"/><path class="dt" opacity=".4" d="${arcs(K, R + .08, z - .3)}"/>`; });

      // Öffnungen: schmale dunkle Scharten (kein Licht), ausgebrochenes Loch im Süden, Wappenstein im Norden
      const slit = (a, z, h = 1.2) => { if (!vis(K, a)) return ''; const p = at(K, a, z, R + .02); return `<rect class="lv" x="${f2(p[0] - .16)}" y="${f2(p[1] - h / 2)}" width=".32" height="${f2(h)}"/>`; };
      s += slit(Math.PI / 2, 16.2) + slit(.2, 16.4) + slit(3.4, 10.5) + slit(3.5, 16.6) + slit(4.7, 16.8, 1.0);
      if (vis(K, 1.62)) { const p = at(K, 1.62, 9.2, R + .02); s += `<path class="lv" d="M${f2(p[0] - .22)} ${f2(p[1] - .38)}l.42 -.08l.22 .42l-.08 .46l-.46 .08l-.22 -.3z"/>`; }
      const w = at(K, 4.62, 15.8, R + .06); if (vis(K, 4.62)) s += `<path class="rs sd" d="M${f2(w[0] - .5)} ${f2(w[1] - .65)}h1v.8l-.5 .7l-.5 -.7z"/>`;

      // Konsolkranz unter dem Dach: Wulst und Konsolen
      s += lathe(K, C, C, [[Z0 + ZW, R], [Z0 + ZW + .35, R + .28], [Z0 + ZK, R + .45]], 'rs', 0);
      let cons = ''; for (let i = 0; i < 48; i++) { const a = TAU * i / 48; if (!vis(K, a)) continue; cons += K.path([[C + (R + .25) * Math.cos(a), C + (R + .25) * Math.sin(a), Z0 + ZW + .05], [C + (R + .25) * Math.cos(a), C + (R + .25) * Math.sin(a), Z0 + ZW + .65]]); }
      s += `<path class="dt" d="${cons}"/>`;

      // Dach: zwölf Flächen (Biberschwanz), Reihen parallel zur Traufe und Grate, Spitze
      const RE = R + .6, N = 12, apex = [C, C, Z0 + ZT], rim = [];
      for (let i = 0; i < N; i++) { const a = TAU * (i + .5) / N; rim.push([C + RE * Math.cos(a), C + RE * Math.sin(a), Z0 + ZK + .12]); }
      for (let i = 0; i < N; i++) {
        const p0 = rim[i], p1 = rim[(i + 1) % N]; let ex = '';
        const lerp = (p, t) => [p[0] + (apex[0] - p[0]) * t, p[1] + (apex[1] - p[1]) * t, p[2] + (apex[2] - p[2]) * t];
        for (let t = .1; t < .95; t += .085) ex += K.path([lerp(p0, t), lerp(p1, t)]);
        ex += K.path([p0, apex]);
        s += K.face([p0, p1, apex], 'tl', `<path class="dt tl-d" opacity=".6" d="${ex}"/>`);
      }
      return s;
    } });
    return { mods: M, lc: [C, C], z0: 0, top: [C, C, 25], pin: [C, C, Z0 + ZT + 1.4], label: 'Beginenturm', h: 24, len: 10 };
  });
})();


;/* ===== christuskirche.js ===== */
/* Christuskirche Hannover (Nordstadt) – Modul. Lokal: x Ost, y Süd, z Höhe, Gelände z = 1. Turm im Westen (x klein), Chor im Osten.
   Grundriss aus dem OSM-Umriss (way 7655778, um 4,9° gedreht: lange Achse = x), Höhen und Ornamente nach den Fotos in ref/christuskirche/ (Wikimedia Commons, Quellen in quellen.txt).
   Architekt Conrad Wilhelm Hase, 1859–1864, neugotischer Backsteinbau mit Sandsteinzier (Fialen, Wimperge, Maßwerk). Alles selbst gezeichnet, nichts kopiert.
   Sichtbar sind in der Karte nur Süd- und Ostseiten; West- (Portalvorhalle, Rose) und Nordseiten sind nur in groben Zügen vorhanden, siehe ref/christuskirche/README.md. */
ISO.landmark('christuskirche', H => {
  const { f2, hl, vl, wins, garch, niche, louvre, groupM, clockSVG, roofPlane } = H;
  const Z0 = 1, M = [], add = m => (M.push(m), m);
  const Zh = z => Z0 + z;                    // Höhe über Gelände -> lokales z
  const YC = 17.7;                           // Mittelachse des Schiffs
  // Höhen (m über Gelände), geschätzt aus den Fotos (Maßstab: Portalbreite / Strebepfeilerabstand aus OSM)
  const AE = 14.5, NE = 21, NR = 28.5, TE = 19.5, TR = 30, CE = 15.7, CR = 23.5, TA = 33, TB = 42.5, SP0 = 42.5, TIP = 70;

  /* ---------- Hilfen ---------- */
  const shadeK = (K, nx, ny) => { const co = (K.view[0] + K.view[1]) / 2, si = (K.view[0] - K.view[1]) / 2; return ny * co + nx * si >= nx * co - ny * si ? 'fr' : 'sd'; };
  const crs = (len, h, z0, z1, step) => { let d = ''; for (let z = z0; z < z1; z += step) d += `M0 ${f2(h - z)}H${f2(len)}`; return `<path class="dt" d="${d}"/>`; };
  const band = (sh, len, h, z, t = .3) => `<rect class="st ${sh}" x="0" y="${f2(h - z - t)}" width="${f2(len)}" height="${f2(t)}"/>`;
  const arcade = (len, h, z0, z1, pitch) => { let d = ''; for (let u = pitch * .5; u + pitch * .8 <= len; u += pitch) d += garch(u, h - z1, pitch * .72, z1 - z0); return `<path class="dt" d="${d}"/>`; };
  // Spitzbogenfenster (Rahmen aus Rollschicht + Fenster mit Pfosten, Querriegeln und Maßwerkkreis); Wandkoordinaten: u Mitte, z Höhe ab Wandfuß
  const lan = (h, u, zb, zt, w, f = 1, n = 2) => {
    const y = h - zt, hh = zt - zb, x = u - w / 2; let d = '';
    for (let k = 1; k < n; k++) d += `M${f2(x + w * k / n)} ${f2(y + w * .55)}V${f2(y + hh)}`;
    d += `M${f2(x)} ${f2(y + hh * .6)}H${f2(x + w)}M${f2(x)} ${f2(y + hh * .8)}H${f2(x + w)}`;
    return {
      fr: `<path class="dt" d="${garch(x - .35, y - .35, w + .7, hh + .35)}"/><path class="dt" d="${garch(x - .8, y - .8, w + 1.6, hh + .8)}"/>`,
      wn: `<path class="wn" data-f="${f}" d="${garch(x, y, w, hh)}"/><path class="mul" d="${d}"/><circle class="mul" cx="${f2(u)}" cy="${f2(y + w * .62)}" r="${f2(w * .17)}"/>`,
    };
  };
  const oc = (cx, cy, r, f = 3) => {
    let d = ''; for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; d += `M${f2(cx + r * .3 * Math.cos(a))} ${f2(cy + r * .3 * Math.sin(a))}L${f2(cx + r * Math.cos(a))} ${f2(cy + r * Math.sin(a))}`; }
    return {
      fr: `<circle class="dt" cx="${f2(cx)}" cy="${f2(cy)}" r="${f2(r + .3)}"/><circle class="dt" cx="${f2(cx)}" cy="${f2(cy)}" r="${f2(r + .62)}"/>`,
      wn: `<circle class="wn" data-f="${f}" cx="${f2(cx)}" cy="${f2(cy)}" r="${f2(r)}"/><path class="mul" d="${d}"/><circle class="mul" cx="${f2(cx)}" cy="${f2(cy)}" r="${f2(r * .3)}"/>`,
    };
  };
  // steiler Backsteingiebel mit Sandsteinrand, Krabben und Kreuzblume (Wandkoordinaten: Giebelfuß y = 0, nach oben negativ)
  const gab = (len, rise, sh, extra = '') => {
    const um = len / 2, L = Math.hypot(um, rise), nx = rise / L, ny = um / L; let s = `<path class="bk ${sh}" d="M0 0L${f2(um)} ${f2(-rise)}L${f2(len)} 0Z"/>`;
    s += `<path class="st ${sh}" d="M0 0L${f2(um)} ${f2(-rise)}L${f2(um)} ${f2(-rise + .95)}L.4 0ZM${f2(len)} 0L${f2(um)} ${f2(-rise)}L${f2(um)} ${f2(-rise + .95)}L${f2(len - .4)} 0Z"/>`;
    let cr = ''; for (let t = .12; t < .95; t += .95 / Math.max(3, Math.round(L / 1.1))) { const x = um * t, y = -rise * t; cr += `<circle class="st ${sh}" cx="${f2(x - nx * .32)}" cy="${f2(y - ny * .32)}" r=".2"/><circle class="st ${sh}" cx="${f2(len - x + nx * .32)}" cy="${f2(y - ny * .32)}" r=".2"/>`; }
    s += cr + `<path class="st ${sh}" d="M${f2(um - .22)} ${f2(-rise + .2)}h.44v-1.1h-.44Z"/><path class="dt" d="M${f2(um)} ${f2(-rise - 1.1)}v-.9M${f2(um - .35)} ${f2(-rise - 1.7)}h.7"/>`;
    return s + extra;
  };
  // Fiale: quadratischer Schaft + Pyramidenhelm
  const pin = (K, cx, cy, zb, zt, w, mat = 'bk', cap = 'st') => {
    const a = w / 2, ch = w * 2.6, zs = zt - ch, c = [[cx - a, cy - a], [cx + a, cy - a], [cx + a, cy + a], [cx - a, cy + a]];
    let s = K.box(cx - a, cy - a, zb, w, w, zs - zb, mat, {}, false);
    for (let i = 0; i < 4; i++) s += K.face([[...c[i], zs], [...c[(i + 1) % 4], zs], [cx, cy, zt]], cap);
    return s;
  };
  // Strebepfeiler: Stufen [Oberkante z, Einzug], Sandstein-Abdeckungen, Fialen oben
  const pier = (K, x0, y0, x1, y1, stages, top) => {
    let s = '', zp = Z0, r = [x0, y0, x1, y1];
    stages.forEach(([zt, ins], i) => {
      const q = [x0 + ins, y0 + ins, x1 - ins, y1 - ins];
      s += K.box(q[0], q[1], zp, q[2] - q[0], q[3] - q[1], zt - zp, 'bk', {}, false);
      const nq = stages[i + 1] ? [x0 + stages[i + 1][1], y0 + stages[i + 1][1], x1 - stages[i + 1][1], y1 - stages[i + 1][1]] : null;
      if (nq) {
        s += K.face([[q[0], q[3], zt], [q[2], q[3], zt], [nq[2], nq[3], zt + .5], [nq[0], nq[3], zt + .5]], 'st');
        s += K.face([[q[2], q[3], zt], [q[2], q[1], zt], [nq[2], nq[1], zt + .5], [nq[2], nq[3], zt + .5]], 'st');
        zp = zt;
      } else { zp = zt; r = q; }
    });
    if (top) s += top(K, r, zp);
    return s;
  };
  const crown = (K, r, z, zt, w = .9) => pin(K, (r[0] + r[2]) / 2, (r[1] + r[3]) / 2, z, zt, w);

  /* ---------- Turm (Westseite, 10,6 x 12 m, mit Spitzhelm) ---------- */
  const TX0 = 5.8, TX1 = 17.8, TY0 = 12.5, TY1 = 23.1, TCX = 11.8, TCY = 17.8;
  add({ id: 'tower', fp: [TX0, TY0, TX1, TY1], draw: K => {
    const A = sh => (len, h) => {
      const cl = sh === 'fr' ? clockSVG(len / 2, h - 30.9, 1.45) : '';
      return groupM('bk', crs(len, h, 14, 25.4, 1.3) + `<rect class="st ${sh}" x="0" y="${f2(h - TA)}" width=".5" height="${f2(TA - 14)}"/><rect class="st ${sh}" x="${f2(len - .5)}" y="${f2(h - TA)}" width=".5" height="${f2(TA - 14)}"/>`
        + band(sh, len, h, 25.6) + arcade(len, h, 26.3, 28.4, 1.25) + band(sh, len, h, 28.6, .25) + band(sh, len, h, TA - .6, .6) + cl);
    };
    // Glockengeschoss (schmaler): Schallluke mit Jalousien, zwei Blendnischen, Eckfialen
    const B = sh => (len, h) => {
      const c = len / 2;
      return groupM('bk', `<path class="dt" d="${garch(c - 1.15, 1.0, 2.3, 7.4)}M${f2(c - 1.6)} 1.2"/>` + `<path class="dt" d="${garch(c - 1.55, .6, 3.1, 7.8)}"/>`
        + louvre(c - .8, 1.3, 1.6, 7.0) + niche(c - 3.0, 2.4, .9, 5.6) + niche(c + 2.1, 2.4, .9, 5.6) + band(sh, len, h, 0, .45) + band(sh, len, h, h - .45, .45));
    };
    let s = K.box(TX0, TY0, Zh(0), TX1 - TX0, TY1 - TY0, TA, 'bk', { S: A('fr'), E: A('sd') }, true);
    const bx = 7.2, by = 13.2, bw = 9.2;
    s += K.box(bx, by, Zh(TA), bw, bw, TB - TA, 'bk', { S: B('fr'), E: B('sd') }, true);
    // Fialencluster auf den Ecken des Unterbaus
    [[6.5, 13.2], [17.1, 13.2], [6.5, 22.4], [17.1, 22.4]].forEach(([x, y]) => { s += pin(K, x, y, Zh(TA), Zh(TA + 5.4), .9); });
    // Spitzhelm: Achteck (Flächen zu den Himmelsrichtungen), dunkler Stein mit Bändern, Krabben an den Graten, Luken, Kreuz
    const R0 = 3.6, zb = Zh(SP0), zt = Zh(TIP), rr = z => R0 * (zt - z) / (zt - zb);
    const V = (k, z) => { const a = (22.5 + 45 * k) * Math.PI / 180; return [TCX + rr(z) * Math.cos(a), TCY + rr(z) * Math.sin(a), z]; };
    for (let k = 0; k < 8; k++) {
      let ex = ''; const a = V(k, zb), b = V((k + 1) % 8, zb);
      for (let z = zb + 2.4; z < zt - 2; z += 3.3) ex += `<path class="dt" d="${K.path([V(k, z), V((k + 1) % 8, z)])}"/>`;
      s += K.face([a, b, [TCX, TCY, zt]], 'rs', ex);
    }
    for (let k = 0; k < 8; k++) {   // Krabben (kleine Knollen) an den acht Graten
      const a = (22.5 + 45 * k) * Math.PI / 180; if (K.facing(Math.cos(a), Math.sin(a)) <= 0) continue;
      for (let z = zb + 1.7; z < zt - 1.5; z += 1.65) { const p = K.P(...V(k, z)); s += `<circle class="rs fr" cx="${f2(p[0])}" cy="${f2(p[1])}" r="${f2(.07 + .16 * (zt - z) / (zt - zb))}"/>`; }
    }
    // Dachluken (Lukarnen) auf den Flächen nach Süden und Osten
    [[Math.PI / 2, 53], [Math.PI / 2, 60.5], [0, 53], [0, 60.5]].forEach(([ang, z]) => {
      if (K.facing(Math.cos(ang), Math.sin(ang)) <= 0) return;
      const r0 = rr(z) * Math.cos(Math.PI / 8), cx = TCX + r0 * Math.cos(ang), cy = TCY + r0 * Math.sin(ang), w = .42 - (z - 53) * .012, t = ang ? [1, 0] : [0, -1];
      const p = (du, zz) => K.P(cx + t[0] * du, cy + t[1] * du, Zh(zz)).map(f2).join(' ');
      s += `<path class="lv" d="M${p(-w, z)}L${p(w, z)}L${p(w, z + 1.1)}L${p(0, z + 1.9)}L${p(-w, z + 1.1)}Z"/>`;
    });
    const tp = K.P(TCX, TCY, zt);
    s += `<path class="dt" d="M${f2(tp[0])} ${f2(tp[1])}v-2.4M${f2(tp[0] - .75)} ${f2(tp[1] - 1.6)}h1.5"/><circle class="rs fr" cx="${f2(tp[0])}" cy="${f2(tp[1] - .1)}" r=".32"/>`;
    // vier Wimperge am Glockengeschoss (Süd mit Quadrat-Vierpass, Ost entsprechend)
    const ext = (len, rise) => `<circle class="dt" cx="${f2(len / 2)}" cy="${f2(-rise * .42)}" r=".7"/><path class="dt" d="M${f2(len / 2 - .45)} ${f2(-rise * .42)}h.9M${f2(len / 2)} ${f2(-rise * .42 - .45)}v.9"/>`;
    s += K.wall([bx + 1.7, by + bw], [bx + bw - 1.7, by + bw], Zh(TB - .3), Zh(TB - .3) + .01, 'bk', len => groupM('bk', gab(len, 5.2, 'fr', ext(len, 5.2))));
    s += K.wall([bx + bw, by + bw - 1.7], [bx + bw, by + 1.7], Zh(TB - .3), Zh(TB - .3) + .01, 'bk', len => groupM('bk', gab(len, 5.2, 'sd', ext(len, 5.2))));
    // Eckfialen am Glockengeschoss
    [[bx + .6, by + .6], [bx + bw - .6, by + .6], [bx + .6, by + bw - .6], [bx + bw - .6, by + bw - .6]].forEach(([x, y]) => { s += pin(K, x, y, Zh(TB - 2), Zh(TB + 6.2), 1.1); });
    return s;
  } });

  /* ---------- Maße (m über Gelände), aus ref/christuskirche/platz.jpg (Südansicht), sued.jpg und ansicht_2.jpg abgeleitet ---------- */
  const AW = 16, AG = 5.5;                    // Seitenschiff-Wand (bis Giebelfuß), Quergiebel-Höhe
  const RN = 27.5, RT = 27.5, TW = 19.5, GT = 10.7, CW = 16, CG = 4.6, CRI = 26.5;   // Dachfirst Schiff/Querhaus, Querhauswand (Giebelfuß), Querhausgiebel, Chorwand, Chorgiebel, Chorfirst
  const SLO = (y0, z0, y1, z1) => (z1 - z0) / (y1 - y0);
  const stoneTop = (K, x, y, w, zb, zt) => pin(K, x, y, Zh(zb), Zh(zt), w);

  /* ---------- Westvorhalle (10,6 m breit, zweigeschossig-hoher Giebel, Portal nach Westen – von SO nur die Südwand zu sehen) ---------- */
  add({ id: 'porch', fp: [1.0, 12.5, 5.8, 23.1], draw: K => {
    const P = (len, h) => groupM('bk', crs(len, h, 2.4, 15.5, 1.5) + band('fr', len, h, 2.3, .3) + band('fr', len, h, 15.4, .6)
      + `<path class="dt" d="${garch(len / 2 - .9, h - 12, 1.8, 7.5)}"/>`);
    let s = K.box(1.0, 12.5, Zh(0), 4.8, 10.6, 16, 'bk', { S: P }, false);
    s += roofPlane(K, [[1.0, 23.1, Zh(16)], [5.8, 23.1, Zh(16)], [5.8, 17.8, Zh(25)], [1.0, 17.8, Zh(25)]], 'sl');
    s += pin(K, 1.5, 23.0, Zh(14), Zh(21), 1.0) + pin(K, 5.3, 23.0, Zh(16), Zh(22), 1.0);
    return s;
  } });

  /* ---------- südliches Seitenschiff: Sockel, drei Joche mit Spitzbogenfenster + Quergiebel mit Okulus, Strebepfeiler, Schieferdach ---------- */
  const AY = 28.7, BAYS = [[5.8, 8.2], [8.2, 16.5], [16.5, 24.0], [24.0, 31.3]], PIERS = [8.2, 16.5, 24.0];
  add({ id: 'aisle', fp: [5.8, 23.1, 31.3, AY], draw: K => {
    let s = '';
    // Hauptdach: eine große Schieferfläche vom Schiffsfirst (y = YC) bis zur Seitenschiffwand, im Westen nur bis zum Turm
    const zr = (y) => AW + (AY - y) * SLO(YC, RN, AY, AW) * -1;   // z auf der Dachfläche bei y
    s += roofPlane(K, [[17.8, AY, Zh(AW)], [31.3, AY, Zh(AW)], [31.3, YC, Zh(RN)], [17.8, YC, Zh(RN)]], 'sl', 2.2);
    s += roofPlane(K, [[5.8, AY, Zh(AW)], [17.8, AY, Zh(AW)], [17.8, 23.1, Zh(zr(23.1))], [5.8, 23.1, Zh(zr(23.1))]], 'sl', 2.2);
    BAYS.forEach(([x0, x1], b) => {   // Quergiebeldach (nur die nach Osten gerichtete Fläche ist sichtbar)
      if (b === 0) return; const xm = (x0 + x1) / 2, yb = AY - 3.7;
      s += K.face([[x1 - .6, AY, Zh(AW)], [xm, AY, Zh(AW + AG)], [xm, yb, Zh(AW + AG)]], 'sl');
    });
    BAYS.forEach(([x0, x1], b) => {
      const w = x1 - x0, len = w;
      const D = (l, h) => {
        let d = crs(l, h, 2.6, AW - .6, 1.5) + band('fr', l, h, 2.3, .3) + band('fr', l, h, AW - .35, .35);
        let ex = '';
        if (b > 0) { const ww = Math.min(2.6, w - 3.0), l1 = lan(h, l / 2, 5.4, 15.2, ww, 1, 2); ex = l1.fr + l1.wn; }
        else d += `<path class="dt" d="${garch(l / 2 - .5, h - 9.5, 1.0, 6.4)}"/>`;
        return groupM('bk', d + ex);
      };
      s += K.wall([x0, AY], [x1, AY], Zh(0), Zh(AW), 'bk', D);
      if (b > 0) {
        const gl = w - 1.5, ox = x0 + .75, oc1 = oc(gl / 2, -AG * .42, .62, 3);
        s += K.wall([ox, AY], [ox + gl, AY], Zh(AW), Zh(AW) + .01, 'bk', l => groupM('bk', gab(l, AG, 'fr', oc1.fr + oc1.wn)));
      }
    });
    PIERS.forEach(x => { s += pier(K, x - .7, AY, x + .7, AY + 1.2, [[8, 0], [AW - .4, .2]], (K2, r, zp) => pin(K2, (r[0] + r[2]) / 2, (r[1] + r[3]) / 2, zp, Zh(AW + 5.2), .8)); });
    return s;
  } });

  /* ---------- Querhaus (Kreuzung/Nordarm hinten, Südarm vorn mit Portal, Rose, Frieze, Stufenpfeilern) ---------- */
  const TX0b = 31.3, TX1b = 41.8, TXM = (TX0b + TX1b) / 2, TYS = 34.0;
  add({ id: 'cross', fp: [TX0b, 0.1, TX1b, 28.5], draw: K => {
    const E = (l, h) => groupM('bk', crs(l, h, 2.4, TW - 1, 1.5) + band('sd', l, h, 2.3, .3) + band('sd', l, h, TW - .5, .5));
    let s = K.box(TX0b, 0.1, Zh(0), TX1b - TX0b, 28.4, TW, 'bk', { E: E }, false);
    s += roofPlane(K, [[TX1b, .1, Zh(TW)], [TX1b, 28.5, Zh(TW)], [TXM, 28.5, Zh(RT)], [TXM, .1, Zh(RT)]], 'sl', 2.2);
    // Schiffsdach läuft bis zur Querhausfirst weiter: Dreieck der Südfläche zwischen Schiffsfirst, Querhauswand und Kehle (sonst klafft hier ein Loch im Dach)
    const yv = AY - (TW - AW) * (AY - YC) / (RN - AW);   // y, wo die Schiffsfläche die Höhe der Querhauswand erreicht
    s += K.face([[TX0b, yv, Zh(TW)], [TXM, YC, Zh(RN)], [TX0b, YC, Zh(RN)]], 'sl');
    return s;
  } });
  add({ id: 'arm', fp: [TX0b, 28.5, TX1b, TYS], parent: 'cross', side: 'S', above: 'choir', draw: K => {
    const wl = 8.2, wx0 = 32.6;
    const SD = (l, h) => {
      const w1 = lan(h, l / 2, 7.4, 15.4, 2.9, 1, 3);
      const door = `<path class="dt" d="${garch(l / 2 - 1.3, h - 4.4, 2.6, 4.4)}"/><path class="dt" d="${garch(l / 2 - 1.05, h - 4.1, 2.1, 4.1)}M${f2(l / 2)} ${f2(h - 4.1)}V${f2(h)}"/>`;
      const hood = `<path class="dt" d="${garch(l / 2 - 2.2, h - 7.6, 4.4, 7.6)}"/><path class="dt" d="${garch(l / 2 - 1.8, h - 7.0, 3.6, 7.0)}"/><path class="st fr" d="M${f2(l / 2 - 2.3)} ${f2(h - 7.5)}L${f2(l / 2)} ${f2(h - 9.6)}L${f2(l / 2 + 2.3)} ${f2(h - 7.5)}L${f2(l / 2 + 1.9)} ${f2(h - 7.5)}L${f2(l / 2)} ${f2(h - 9.6)}L${f2(l / 2 - 1.9)} ${f2(h - 7.5)}Z"/>`
        + `<rect class="st fr" x="${f2(l / 2 - 2.65)}" y="${f2(h - 5.2)}" width=".5" height="1.3"/><rect class="st fr" x="${f2(l / 2 + 2.15)}" y="${f2(h - 5.2)}" width=".5" height="1.3"/>`;
      return groupM('bk', crs(l, h, 2.4, TW - 2.1, 1.5) + band('fr', l, h, 2.3, .3) + door + hood + w1.fr + w1.wn
        + arcade(l, h, TW - 1.9, TW - .8, .6) + band('fr', l, h, TW - 2.0, .3) + band('fr', l, h, TW - .75, .3));
    };
    // Ostwand des Südarms (sichtbar, schmal): schlicht
    const E2 = (l, h) => groupM('bk', crs(l, h, 2.4, TW - 1, 1.5) + band('sd', l, h, 2.3, .3) + band('sd', l, h, TW - .5, .5));
    let s = roofPlane(K, [[TX1b, 28.5, Zh(TW)], [TX1b, TYS, Zh(TW)], [TXM, TYS, Zh(RT)], [TXM, 28.5, Zh(RT)]], 'sl', 2.2);
    s += K.box(TX0b, 28.5, Zh(0), TX1b - TX0b, TYS - 28.5, TW, 'bk', { E: E2 }, false);
    s += K.wall([wx0, TYS], [wx0 + wl, TYS], Zh(0), Zh(TW), 'bk', SD);
    const rose = oc(wl / 2, -2.0, 1.4, 3);
    s += K.wall([wx0, TYS], [wx0 + wl, TYS], Zh(TW), Zh(TW) + .01, 'bk', l => groupM('bk', gab(l, GT, 'fr', rose.fr + rose.wn)));
    [31.3, 40.8].forEach(x => { s += pier(K, x, TYS - .2, x + 1.4, TYS + 1.4, [[6, 0], [12, .15], [TW - .5, .3]], (K2, r, zp) => {
      const cx = (r[0] + r[2]) / 2, cy = (r[1] + r[3]) / 2; return pin(K2, cx, cy, zp, Zh(TW + 4.2), .9) + pin(K2, cx - .35, cy - .5, zp, Zh(TW + 6.2), .6); }); });
    return s;
  } });

  /* ---------- Chorhaus: Langjoch + Vielecks-Apsis, Fensterfacetten mit Wimpergen, Strebepfeiler, Schieferdach mit Wetterfahne ---------- */
  const PG = [[41.8, 28.5], [46.2, 28.4], [51.8, 27.6], [54.6, 24.6], [57.4, 20.5], [57.4, 14.9], [54.6, 10.8], [51.8, 7.8], [46.2, 7.0], [41.8, 6.7]];
  add({ id: 'choir', fp: [41.8, 6.7, 60.4, 28.5], draw: K => {
    const dep = (x, y) => K.depth(x, y);
    const fac = [];
    for (let i = 0; i < PG.length - 1; i++) {
      const a = PG[i], b = PG[i + 1], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy), n = [-dy / l, dx / l];
      if (K.facing(n[0], n[1]) <= 0) continue; fac.push({ a, b, l, n, c: dep((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) });
    }
    fac.sort((p, q) => p.c - q.c);
    const verts = PG.slice(1, -1).map(v => ({ v, c: dep(v[0], v[1]) })).sort((p, q) => p.c - q.c);
    let s = '';
    fac.forEach(f => {
      const sh = shadeK(K, f.n[0], f.n[1]);
      const D = (l, h) => { const w = Math.min(2.4, l - 2.4), lw = lan(h, l / 2, 5.4, 14.9, w, 1, 2);
        return groupM('bk', crs(l, h, 2.6, CW - .6, 1.5) + band(sh, l, h, 2.3, .3) + band(sh, l, h, CW - .35, .35) + lw.fr + lw.wn); };
      s += K.wall(f.a, f.b, Zh(0), Zh(CW), 'bk', D);
    });
    verts.forEach(o => { const [x, y] = o.v; s += K.box(x - .6, y - .6, Zh(0), 1.2, 1.2, CW, 'bk', {}, false); });
    // Dach: Satteldach über dem Langjoch, Walm-Fächer über der Apsis
    const yS = YC, zR = Zh(CRI), eve = Zh(CW), Ar = [51.8, YC, zR];
    const roof = [];
    roof.push({ p: [[41.8, 28.5, eve], [46.2, 28.4, eve], [46.2, YC, zR], [41.8, YC, zR]], c: dep(44, 25) });
    roof.push({ p: [[46.2, 28.4, eve], [51.8, 27.6, eve], [51.8, YC, zR], [46.2, YC, zR]], c: dep(49, 25) });
    for (let i = 2; i < PG.length - 2; i++) { const a = PG[i], b = PG[i + 1], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy);
      if (K.facing(-dy / l, dx / l) > 0) roof.push({ p: [[a[0], a[1], eve], [b[0], b[1], eve], Ar], c: dep((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) }); }
    roof.sort((p, q) => p.c - q.c).forEach(r => { s += r.p.length === 4 ? roofPlane(K, r.p, 'sl', 2.2) : K.face(r.p, 'sl'); });
    // Wimperge + Fialen
    fac.forEach(f => {
      const sh = shadeK(K, f.n[0], f.n[1]), gl = f.l - 1.1, k = .55 / f.l, ax = f.a[0] + (f.b[0] - f.a[0]) * k, ay = f.a[1] + (f.b[1] - f.a[1]) * k;
      const bx = f.a[0] + (f.b[0] - f.a[0]) * (1 - k), by = f.a[1] + (f.b[1] - f.a[1]) * (1 - k), o2 = oc(gl / 2, -CG * .45, .5, 3);
      s += K.wall([ax, ay], [bx, by], Zh(CW), Zh(CW) + .01, 'bk', l => groupM('bk', gab(l, CG, sh, o2.fr + o2.wn)));
    });
    verts.forEach(o => { const [x, y] = o.v; s += pin(K, x, y, Zh(CW - .2), Zh(CW + 5.4), .95); });
    // Wetterfahne am Ende des Dachfirsts
    const q = K.P(Ar[0], Ar[1], zR); s += `<path class="dt" d="M${f2(q[0])} ${f2(q[1])}v-3.4M${f2(q[0] - .5)} ${f2(q[1] - 2.8)}h1"/><circle class="rs fr" cx="${f2(q[0])}" cy="${f2(q[1] - 3.4)}" r=".28"/>`;
    return s;
  } });

  return { mods: M, lc: [30.15, YC], z0: 0, top: [TCX, TCY, 72], label: 'Christuskirche', h: 72, len: 60 };
});


;/* ===== clemens.js ===== */
/* Basilika St. Clemens (Hannover) – Modul v1, Fotos: ref/clemens/ (Wikimedia Commons, siehe quellen.txt).
   Lokal: x = Ost, y = Süd, z = Höhe, Gelände z = 0. Maße aus dem OSM-Umriss (way 357786647) verschoben: x = x_Ost + 20, y = 18 − y_Nord; Kirchenachse y = 18,4.
   Hauptfront (Portal) = Ostseite (+x, Platz an der Basilika); die beiden Glockentürme stehen an den Westecken, der Chor (Apsis) schließt im Westen.
   Aufbau (Giusti 1712–1718, Kuppel und Türme 1947–1957 von Otto Fiederling): Kreuzblock aus Sandstein mit Orange-Putzfeldern (Portalvorbau mit Dreiecksgiebel,
   abgeschrägte Ecken, Nischen, Rautenfries, vier Eckfiguren) · niedrigere Seitenarme mit Lisenen und Gurtbändern · Tambour mit 8 Fensterpaaren, Kupferkuppel mit Rippen,
   offene Laterne mit Glockenhaube, Kugel und Kreuz · zwei quadratische Glockentürme mit je zwei Schallarkaden pro Seite und flachem Kupferdach mit Mini-Laterne.
   Materialien (nach der Lichtpalette der Karte): pl = heller Sandstein/Putz (Front, Pfeiler, Tambour, Schilder), gb = Orange-Putz (Wandfelder, Seitenarme, Türme), cu = patiniertes Kupfer. */
(() => {
  const AY = 18.4;                       // Kirchenachse (y)
  const ZW = 14.5, ZC = 18, ZF = 13.6;   // Traufe der Seitenarme, Oberkante Kreuzblock, Hauptgesims der Front
  const DC = [22, AY];                   // Mittelpunkt von Tambour und Kuppel
  ISO.landmark('clemens', H => {
    const { f2, hl, vl, arch, garch, winA, wins, lathe, hip, roofPlane } = H, M = [], add = m => (M.push(m), m);

    /* ---------- Hilfen ---------- */
    const dist = (a, b) => Math.hypot(b[0] - a[0], b[1] - a[1]);
    const lerp = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
    const seg = (a, b, u0, u1) => { const L = dist(a, b); return [lerp(a, b, u0 / L), lerp(a, b, u1 / L)]; };
    const sw = (K, a, b, u0, u1, z0, z1, mat, deco) => { const [p, q] = seg(a, b, u0, u1); return K.wall(p, q, z0, z1, mat, deco); };
    // Dekor frei auf eine Wand legen (u entlang, y nach unten ab ztop); nur sichtbar, wenn die Wand sichtbar ist
    const onWall = (K, a, b, ztop, inner) => {
      if (!K.wallVisible(a, b)) return '';
      const L = dist(a, b);
      return K.g(K.plane([a[0], a[1], ztop], [(b[0] - a[0]) / L, (b[1] - a[1]) / L, 0], [0, 0, -1]), inner);
    };
    const line = d => `<path class="dt" d="${d}"/>`;
    // Quaderlagen (Sandstein), optional mit versetzten Stoßfugen
    const ashlar = (len, h, step = 1, joints = true) => {
      let d = '', i = 0;
      for (let y = step; y < h - .05; y += step, i++) {
        d += `M0 ${f2(y)}H${f2(len)}`;
        if (joints) for (let u = (i % 2 ? .9 : 1.7); u < len - .3; u += 1.6) d += `M${f2(u)} ${f2(y - step)}V${f2(y)}`;
      }
      return line(d);
    };
    // Eckquader im Wechsel lang/kurz (Lisene, Eckpfeiler)
    const quoin = (len, h, step = .9) => {
      let d = '', i = 0;
      for (let y = step; y < h - .05; y += step, i++) { d += `M0 ${f2(y)}H${f2(len)}`; d += `M${f2(i % 2 ? len * .34 : len * .68)} ${f2(y - step)}V${f2(y)}`; }
      return line(d);
    };
    // Rautenfries (Metopen mit Rauten) zwischen zwei Gesimslinien
    const rhombi = (len, y0, y1, step = 1.9) => {
      const yc = (y0 + y1) / 2, hh = (y1 - y0) * .36, ww = hh * 1.15, n = Math.max(1, Math.round(len / step)), st = len / n;
      let d = `M0 ${f2(y0)}H${f2(len)}M0 ${f2(y1)}H${f2(len)}`;
      for (let i = 0; i < n; i++) { const u = (i + .5) * st; d += `M${f2(u - ww)} ${f2(yc)}L${f2(u)} ${f2(yc - hh)}L${f2(u + ww)} ${f2(yc)}L${f2(u)} ${f2(yc + hh)}Z`; }
      return line(d);
    };
    const plaque = (u, y, w, h) => `<rect class="pl tp" x="${f2(u)}" y="${f2(y)}" width="${f2(w)}" height="${f2(h)}"/>${line(`M${f2(u - .22)} ${f2(y - .22)}h${f2(w + .44)}v${f2(h + .44)}h${f2(-w - .44)}Z`)}`;
    const gold = (u, y, w, h) => `<rect class="gb" x="${f2(u)}" y="${f2(y)}" width="${f2(w)}" height="${f2(h)}"/>${line(`M${f2(u - .2)} ${f2(y - .2)}h${f2(w + .4)}v${f2(h + .4)}h${f2(-w - .4)}Z`)}`;
    // Muschelnische im Rahmen
    const nicheShell = (u, y, w, h) => {
      const cx = u + w / 2, r = w / 2, yc = y + r;
      let d = `M${f2(u - .45)} ${f2(y + h + .35)}V${f2(yc)}A${f2(r + .45)} ${f2(r + .45)} 0 0 1 ${f2(u + w + .45)} ${f2(yc)}V${f2(y + h + .35)}Z`;
      d += `M${f2(u - .75)} ${f2(y + h + .35)}h${f2(w + 1.5)}`;
      for (let k = 1; k <= 4; k++) { const a = Math.PI * k / 5; d += `M${f2(cx)} ${f2(yc + .1)}L${f2(cx - r * Math.cos(a))} ${f2(yc - r * Math.sin(a))}`; }
      return line(d) + `<path class="dt" d="${garch(u, y, w, h)}"/>`;
    };
    // Fenster/Blenden im Wandsystem (data-f: Stockwerk fürs Abendlicht)
    const wA = (x, y, w, h, f, cls = '') => `<path class="dt" d="${arch(x - .35, y - .35, w + .7, h + .35)}"/>` + winA(x, y, w, h, f, cls);

    /* ---------- Kreuzblock (Kern und Portalvorbau), Sandstein + Putzfelder ---------- */
    const A_ = { sw: [13.2, AY + 9.1], se: [39.5, AY + 9.1], fs: [42.4, AY + 6.4], fn: [42.4, AY - 6.4], ne: [39.5, AY - 9.1], nw: [13.2, AY - 9.1] };
    // Feldwand mit Pfeilern: Orange-Feld mit Nische, zwei Schildern, Rautenfries und Attika. len = Wandlänge, pw = Pfeilerbreite
    const bayWall = (K, a, b, pw) => {
      const L = dist(a, b), pb = L - 2 * pw, nw = Math.min(2.1, pb - 1.1);
      const stone = (len, h) => ashlar(len, h, 1.1, false) + hl(0, len, .3) + hl(0, len, .65) + hl(0, len, ZC - ZF + .3) + rhombi(len, ZC - 12.0, ZC - 13.3 + .3, 1.9) + hl(0, len, ZC - 1.3) + hl(0, len, ZC - 1.55);
      let s = K.wall(a, b, 0, ZC, 'pl', stone);
      // Orange-Feld unten (Nische) und oben (Attika-Schild)
      s += sw(K, a, b, pw, L - pw, 1.3, 11.6, 'gb', (len, h) => plaque(len / 2 - 1.2, h - 1.1 - .2, 2.4, 1.0) + nicheShell(len / 2 - nw / 2, 2.0, nw, h - 4.6) + plaque(len / 2 - 1.2, 0.5, 2.4, .9));
      s += sw(K, a, b, pw, L - pw, ZF + .8, ZC - .5, 'gb', (len, h) => plaque(len / 2 - 1.2, h / 2 - .55, 2.4, 1.1));
      // senkrechte Quaderstreifen der Pfeiler
      s += sw(K, a, b, 0, pw, 0, ZC, 'pl', (len, h) => quoin(len, h, .85));
      s += sw(K, a, b, L - pw, L, 0, ZC, 'pl', (len, h) => quoin(len, h, .85));
      return s;
    };
    // Hauptfront (Ost): Portal mit Rundbogen, Pilasterpaare, Inschrift, Rautenfries, Gesims
    const front = K => {
      const a = A_.fs, b = A_.fn, L = 12.8, c = L / 2;
      const deco = (len, h) => {
        let q = ashlar(len, h, 1.05, true) + hl(0, len, .3) + hl(0, len, .62) + rhombi(len, 1.0 + 0, 2.35, 1.9).replace('M0 1.00H', 'M0 .9H');
        // Pilaster (vier Streifen) mit Kapitell- und Sockelmarken
        [[.0, 1.25], [1.45, 2.95], [L - 2.95, L - 1.45], [L - 1.25, L]].forEach(([u0, u1]) => { q += vl(u0, 2.4, h - 1.3) + vl(u1, 2.4, h - 1.3) + hl(u0, u1, 2.65) + hl(u0, u1, h - 1.55); });
        q += hl(0, len, h - 1.3) + hl(0, len, h - 1.05);
        // Portal: Gewändebogen mit Keilsteinen, Tür dunkel, Mittelfuge
        const ox = c - 1.8, ow = 3.6, ot = ZF - 7.6, oh = 7.6 - .8, cy = ot + ow / 2;
        q += `<path class="dt" d="${arch(c - 2.7, ot - .9, 5.4, oh + .9 + .1)}"/><path class="dt" d="${arch(c - 2.25, ot - .45, 4.5, oh + .5)}"/>`;
        let d = ''; for (let k = 0; k <= 8; k++) { const t = Math.PI * k / 8, r1 = ow / 2, r2 = ow / 2 + .9; d += `M${f2(c + r1 * Math.cos(t))} ${f2(cy - r1 * Math.sin(t))}L${f2(c + r2 * Math.cos(t))} ${f2(cy - r2 * Math.sin(t))}`; }
        q += line(d) + `<path class="lv" d="${arch(ox, ot, ow, oh)}"/>` + line(`M${f2(c)} ${f2(cy + .3)}V${f2(ot + oh)}M${f2(ox + .3)} ${f2(ot + 3.1)}H${f2(c - .15)}M${f2(c + .15)} ${f2(ot + 3.1)}H${f2(ox + ow - .3)}M${f2(ox + .3)} ${f2(ot + 5.2)}H${f2(c - .15)}M${f2(c + .15)} ${f2(ot + 5.2)}H${f2(ox + ow - .3)}`);
        q += `<circle class="gb" cx="${f2(c)}" cy="${f2(ot - .55)}" r=".28"/>`;
        // Inschriftentafel über dem Portal
        q += gold(c - 1.9, ZF - 11.3, 3.8, 1.2);
        return q;
      };
      let s = K.wall(a, b, 0, ZF, 'pl', deco);
      // Dreiecksgiebel mit Fenster, Kupferdach dahinter
      const pz = ZF, pa = ZC - .5, e0 = AY + 7.1, e1 = AY - 7.1, X = 42.4;
      const rs = [[X, e0, pz], [X, AY, pa], [X - 6.2, AY, pa], [X - 6.2, e0 - .4, pz]], rn = [[X, AY, pa], [X, e1, pz], [X - 6.2, e1 + .4, pz], [X - 6.2, AY, pa]];
      // Rückwand über dem Vorbau (x=X-6.2): Kernkörper steigt bis ZC, Giebeldächer lehnen daran; Eckzonen bekommen ein flaches Kupferdach auf ZF
      const XB = X - 6.2;
      s += K.poly([[XB, AY + 9.1, ZF], [39.5, AY + 9.1, ZF], [X, AY + 6.4, ZF], [X, e0, ZF], [XB, e0 - .4, ZF]], 'cu') + K.poly([[XB, e1 + .4, ZF], [X, e1, ZF], [X, AY - 6.4, ZF], [39.5, AY - 9.1, ZF], [XB, AY - 9.1, ZF]], 'cu');
      s += K.wall([XB, AY + 9.1], [XB, AY - 9.1], ZF, ZC, 'pl', (l, h) => ashlar(l, h, 1.1, false) + hl(0, l, .35) + hl(0, l, h - .4));
      s += K.face(rs, 'cu') + K.face(rn, 'cu');
      s += K.face([[X, e1, pz], [X, e0, pz], [X, AY, pa]], 'pl', `<path class="dt" d="${K.path([[X, e0, pz], [X, AY, pa], [X, e1, pz]])}"/><path class="dt" d="${K.path([[X, e0 - .7, pz + .35], [X, AY, pa - .6], [X, e1 + .7, pz + .35]])}"/>`);
      s += onWall(K, [X, AY + 1.3], [X, AY - 1.3], ZF + 3.7, wins(winA(0, 0, 2.6, 3.2, 3, ' dim')) + line(`M-.35 3.3h3.3`));
      // Freitreppe
      for (let k = 0; k < 4; k++) s += K.box(X, AY - 5.7, 0, (4 - k) * .95, 11.4, (k + 1) * .42, 'pl', {}, true);
      return s;
    };
    add({ id: 'cross', fp: [13.2, AY - 9.1, 42.4, AY + 9.1], draw: K => {
      const q = A_;
      let s = '';
      // Seitenwände
      s += bayWall(K, [31.4, AY + 9.1], q.se, 1.3);                                  // Südflanke des Vorbaus
      s += bayWall(K, q.ne, [31.4, AY - 9.1], 1.3);                                   // Nordflanke (verdeckt)
      s += bayWall(K, q.se, q.fs, .8);                                                // abgeschrägte Ecke SO
      s += bayWall(K, q.fn, q.ne, .8);                                                // abgeschrägte Ecke NO
      // Kernblock: obere Zone der Südwand über dem Seitenarm (Gesims, Orange-Feld, Eckpfeiler)
      const kernS = (len, h) => ashlar(len, h, 1.1, false) + hl(0, len, .3) + hl(0, len, .6) + hl(0, len, h - .5);
      s += K.wall(q.sw, [31.4, AY + 9.1], ZW - .5, ZC, 'pl', kernS);
      s += sw(K, q.sw, [31.4, AY + 9.1], 1.4, 16.8, ZW + .9, ZC - .5, 'gb', (len, h) => plaque(len / 2 - 1.8, h / 2 - .45, 3.6, .9));
      s += K.wall([13.2, AY - 9.1], [13.2, AY + 9.1], 0, ZC, 'pl', (l, h) => ashlar(l, h, 1.1, false));
      s += front(K);
      // Oberseite: flaches Kupferdach rund um den Tambour (Nähte quer)
      const ring = [[13.2, AY + 9.1, ZC], [36.2, AY + 9.1, ZC], [36.2, AY - 9.1, ZC], [13.2, AY - 9.1, ZC]];
      let seams = '';
      for (let dy = -8.5; dy <= 8.6; dy += 2.1) { const ax = Math.abs(dy), xm = 36.2; seams += K.path([[13.2, AY + dy, ZC], [xm, AY + dy, ZC]]); }
      s += K.poly(ring, 'cu') + `<path class="dt cu-d" d="${seams}"/>`;
      // hintere Eckfiguren (stehen hinter dem Tambour)
      s += statue(K, 14.4, AY + 8.2) + statue(K, 14.4, AY - 8.2);
      return s;
    } });

    // Eckfigur: Sockel, Körper, Kopf (Sandstein)
    function statue(K, x, y, z = ZC) {
      const hd = K.P(x, y, z + 2.55);
      return K.box(x - .55, y - .55, z, 1.1, 1.1, .9, 'pl', {}, true)
        + lathe(K, x, y, [[z + .9, .55], [z + 1.6, .5], [z + 2.4, .32]], 'pl fr', 0)
        + `<circle class="pl fr" cx="${f2(hd[0])}" cy="${f2(hd[1])}" r=".3"/>`;
    }

    /* ---------- Seitenarme (Süd und Nord): Orange-Putz mit Lisenen, Gurtbändern und Fenstergruppe ---------- */
    const armWall = (west, group) => (len, h) => {
      let q = hl(0, len, h - .5) + hl(0, len, h - .95) + hl(0, len, h - 1.6) + hl(0, len, h - 2.0);       // Traufgesims
      q += hl(0, len, 1.45) + hl(0, len, 1.2) + hl(0, len, h - 7.0) + hl(0, len, h - 8.2) + hl(0, len, 6.3);  // Gurtbänder, Sockel
      let w = '';
      if (group) {                                                                                           // große Bogenblende mit zwei Fenstern, nahe dem Turm
        const x0 = west + 1.2, bw = 3.5; w += `<path class="dt" d="${arch(x0 - .35, 3.0, bw + .7, 6.2)}"/>` + winA(x0 + .15, 3.5, 1.35, 5.2, 1) + winA(x0 + bw - 1.5, 3.5, 1.35, 5.2, 1);
        w += winA(x0 + 1.0 + bw + 1.2, h - 5.4, 1.1, 3.0, 0, ' dim');
      }
      return q + wins(w);
    };
    const lisene = (K, a, b, u, w) => sw(K, a, b, u, u + w, 0, ZW, 'pl', (len, h) => quoin(len, h, .85));
    add({ id: 'armS', fp: [13.2, AY + 9.1, 29.1, AY + 13.2], draw: K => {
      const a = [13.2, AY + 13.2], b = [29.1, AY + 13.2];
      let s = K.wall(a, b, 0, ZW, 'gb', armWall(0, true));
      [0, 5.25, 10.5].forEach(u => { s += lisene(K, a, b, u, 1.3); });
      s += sw(K, a, b, 15.9 - 1.3, 15.9, 0, ZW, 'pl', (len, h) => quoin(len, h, .85));
      s += K.wall(b, [29.1, AY + 11.4], 0, ZW, 'gb', (l, h) => hl(0, l, h - .5) + hl(0, l, h - .95));
      s += K.wall([29.1, AY + 11.4], [31.4, AY + 9.1], 0, ZW, 'gb', (l, h) => hl(0, l, h - .5) + hl(0, l, h - .95) + quoin(.9, h, .85));
      // Traufgesims und flaches Kupferdach, an den Kernblock anlehnend
      s += K.box(13.0, AY + 13.2, ZW - .45, 16.3, .55, .45, 'pl', {}, true);
      s += roofPlane(K, [[13.2, AY + 13.2, ZW], [29.1, AY + 13.2, ZW], [29.1, AY + 9.1, ZW + .7], [13.2, AY + 9.1, ZW + .7]], 'cu', 2.6);
      s += K.face([[29.1, AY + 11.4, ZW], [31.4, AY + 9.1, ZW], [31.4, AY + 9.1, ZW + .7], [29.1, AY + 9.1, ZW + .7]], 'cu');
      return s;
    } });
    add({ id: 'armN', fp: [13.2, AY - 13.2, 29.1, AY - 9.1], draw: K => {
      const a = [29.1, AY - 13.2], b = [13.2, AY - 13.2];
      let s = K.wall(a, b, 0, ZW, 'gb', armWall(0, true));
      s += K.wall([29.1, AY - 9.1], [29.1, AY - 13.2], 0, ZW, 'gb', (l, h) => hl(0, l, h - .5));
      s += roofPlane(K, [[13.2, AY - 13.2, ZW], [29.1, AY - 13.2, ZW], [29.1, AY - 9.1, ZW + .7], [13.2, AY - 9.1, ZW + .7]], 'cu', 2.6);
      return s;
    } });

    /* ---------- Chor (Apsis) im Westen: nur Rückseite, aus Fotos als Putzwand mit Bogenfenstern ---------- */
    add({ id: 'apse', fp: [1.4, AY - 5.6, 13.2, AY + 5.6], draw: K => {
      const w = [[13.2, AY - 5.6], [5.0, AY - 5.6], [1.4, AY - 3.4], [1.4, AY + 3.4], [5.0, AY + 5.6], [13.2, AY + 5.6]];
      let s = '';
      for (let i = 0; i < w.length - 1; i++) {
        const a = w[i + 1], b = w[i];
        s += K.wall(a, b, 0, ZW, 'gb', (len, h) => hl(0, len, h - .5) + hl(0, len, h - .95) + hl(0, len, 1.2) + wins(len > 3 ? winA(len / 2 - .7, 3.4, 1.4, 6.5, 1) : ''));
      }
      s += roofPlane(K, [[1.4, AY - 3.4, ZW], [13.2, AY - 5.6, ZW], [13.2, AY + 5.6, ZW], [1.4, AY + 3.4, ZW]], 'cu', 2.6);
      return s;
    } });

    /* ---------- Glockentürme (Südwest und Nordwest) ---------- */
    const tower = (id, y0) => add({ id, fp: [5.0, y0, 13.2, y0 + 8.8], draw: K => {
      const TZ = 21.4, x0 = 5.0, w = 8.2, d = 8.8, cx = x0 + w / 2, cy = y0 + d / 2;
      const face = len => {
        let q = '';
        for (let y = .85, i = 0; y < TZ; y += .85, i++) { q += `M0 ${f2(y)}h1.05M${f2(len - 1.05)} ${f2(y)}h1.05M${f2(i % 2 ? .5 : .9)} ${f2(y - .85)}V${f2(y)}M${f2(len - (i % 2 ? .5 : .9))} ${f2(y - .85)}V${f2(y)}`; }
        q = line(q) + hl(0, len, .45) + hl(0, len, .75);
        const yb = TZ - 15.2;                                            // Gurtgesims unter der Glockenstube
        q += hl(0, len, yb) + hl(0, len, yb - .35);
        let wn = winA(len / 2 - .55, TZ - 12.4 + 0, 1.1, 3.2, 1, ' dim');
        wn += winA(len / 2 - .55, TZ - 6.3 + 0, 1.1, 2.6, 2, ' dim');
        const lv = (u) => `<path class="dt" d="${arch(u - 1.3, 2.4, 2.6, 5.0)}"/><path class="lv" d="${arch(u - 1.0, 2.7, 2.0, 4.7)}"/>` + [0, 1, 2, 3, 4].map(k => `<path class="dt" d="M${f2(u - .9)} ${f2(3.9 + k * .75)}H${f2(u + .9)}"/>`).join('');
        return q + lv(len * .29) + lv(len * .71) + wins(wn);
      };
      let s = K.box(x0, y0, 0, w, d, TZ, 'gb', { S: (l, h) => face(l), E: (l, h) => face(l), N: (l, h) => face(l), W: (l, h) => face(l) }, false);
      // Gesims, Kupferdach mit Mini-Laterne, Kugel und Kreuz
      s += K.box(x0 - .45, y0 - .45, TZ, w + .9, d + .9, .5, 'pl', {}, true);
      s += hip(K, x0 - .4, y0 - .4, x0 + w + .4, y0 + d + .4, TZ + .5, TZ + 1.7, 'cu');
      s += lathe(K, cx, cy, [[TZ + 1.9, 1.1], [TZ + 3.1, 1.0], [TZ + 3.4, 1.15], [TZ + 4.1, .9], [TZ + 4.9, .3]], 'cu', 3, [1]);
      const bp = K.P(cx, cy, TZ + 5.15);
      s += `<circle class="cu" cx="${f2(bp[0])}" cy="${f2(bp[1])}" r=".3"/>` + line(K.path([[cx, cy, TZ + 5.3], [cx, cy, TZ + 6.6]]) + K.path([[cx - .45, cy, TZ + 6.0], [cx + .45, cy, TZ + 6.0]]));
      return s;
    } });
    tower('towerS', AY + 6.0);
    tower('towerN', AY - 14.8);
    // Mini-Häuschen am Fuß des Südturms (Foto a_2/a_3), mit Satteldach
    add({ id: 'hut', fp: [13.2, AY + 13.2, 15.2, AY + 15.0], draw: K => K.box(13.4, AY + 13.2, 0, 1.8, 1.8, 2.6, 'pl', { S: (l, h) => hl(0, l, .4) }, false)
      + K.face([[13.4, AY + 13.2, 2.6], [13.4, AY + 15.0, 2.6], [14.3, AY + 15.0, 3.5], [14.3, AY + 13.2, 3.5]], 'sl') + K.face([[15.2, AY + 13.2, 2.6], [14.3, AY + 13.2, 3.5], [14.3, AY + 15.0, 3.5], [15.2, AY + 15.0, 2.6]], 'sl')
      + K.wall([13.4, AY + 15.0], [15.2, AY + 15.0], 2.6, 2.61, 'pl', () => `<path class="pl fr" d="M0 0L.9 -.9L1.8 0Z"/>`) });

    /* ---------- Tambour, Kuppel, Laterne ---------- */
    add({ id: 'dome', above: 'cross', fp: [13.3, AY - 9.0, 31.4, AY + 9.0], draw: K => {
      const [cx, cy] = DC, R = 7.4, Z1 = ZC, Z2 = 26.0, z3 = 26.9;
      let s = lathe(K, cx, cy, [[Z1, R + .35], [Z1 + .7, R + .35], [Z1 + .9, R]], 'pl', 0) + lathe(K, cx, cy, [[Z1 + .9, R], [Z2, R]], 'pl', 0);
      // acht Fensterpaare in Bogenblenden, jeweils auf den Achsen (Foto n01: Paar mittig zur Hauptachse)
      for (let k = 0; k < 8; k++) {
        const a0 = k * Math.PI / 4, ca = Math.cos(a0), sa = Math.sin(a0);
        if (K.facing(ca, sa) <= .05) continue;
        const o = [cx + R * ca + 1.95 * sa, cy + R * sa - 1.95 * ca];       // Anfang der Blende (tangential −1,95 m)
        s += K.g(K.plane([o[0], o[1], Z2 - 1.1], [-sa, ca, 0], [0, 0, -1]),
          `<path class="dt" d="${arch(0, 0, 3.9, 5.9)}"/>` + wins(winA(.45, .55, 1.2, 4.7, 3, ' hi') + winA(2.25, .55, 1.2, 4.7, 3, ' hi')) + line('M1.95 .6V5.9'));
      }
      // Kranzgesims unter der Kuppel
      s += lathe(K, cx, cy, [[Z2, R + .5], [Z2 + .45, R + .8], [z3, R + .45]], 'pl', 0);
      // Kupferkuppel (leicht überhöht) mit dichten Rippen
      const prof = [[z3, R + .05], [z3 + .5, R - .1], [z3 + 1.5, R - .55], [z3 + 2.8, R - 1.4], [z3 + 4.2, R - 2.6], [z3 + 5.5, R - 4.2], [z3 + 6.6, R - 5.8], [z3 + 7.4, R - 7.0]];
      s += lathe(K, cx, cy, prof, 'cu', 20);
      // Laterne: Sockel, offene Arkadenlaterne (leuchtet), Gesims, geschweifte Haube, Kugel, Kreuz
      const zl = z3 + 7.3;
      s += lathe(K, cx, cy, [[zl - .1, 2.9], [zl + .3, 3.0], [zl + .8, 2.5]], 'cu', 0);
      s += `<g class="lant-h" filter="url(#bloom)">${lathe(K, cx, cy, [[zl + .8, 2.7], [zl + 4.4, 2.7]], '')}</g>`;
      s += lathe(K, cx, cy, [[zl + .8, 2.2], [zl + 4.4, 2.2]], 'lant', 8);
      s += lathe(K, cx, cy, [[zl + 4.4, 2.85], [zl + 4.75, 2.7], [zl + 5.2, 2.2], [zl + 5.9, 1.55], [zl + 6.8, 1.05], [zl + 7.9, .7], [zl + 9.1, .45], [zl + 10.3, .25]], 'cu', 4);
      const bz = zl + 10.7, bp = K.P(cx, cy, bz);
      s += `<circle class="cu" cx="${f2(bp[0])}" cy="${f2(bp[1])}" r=".55"/>` + line(K.path([[cx, cy, bz + .5], [cx, cy, bz + 3.0]]) + K.path([[cx - .6, cy, bz + 2.2], [cx + .6, cy, bz + 2.2]]));
      // vordere Eckfiguren (stehen vor dem Tambour)
      s += statue(K, 30.0, AY + 8.2) + statue(K, 30.0, AY - 8.2) + statue(K, 37.8, AY + 8.0, ZF) + statue(K, 37.8, AY - 8.0, ZF);
      return s;
    } });

    return { mods: M, lc: [21.9, AY], z0: 0, top: [22, AY, 50], label: 'Basilika St. Clemens', h: 47, len: 41 };
  });
})();


;/* ===== flughafen.js ===== */
/* Flughafen Hannover-Langenhagen – Modul in echten Koordinaten: x Ost, y Süd (Meter), Ursprung = Mitte der gezeichneten Gebäude, z = Höhe über Vorfeld.
   Umrisse und Höhen: OpenStreetMap (Terminals A, B, C, Verbindungsbauten, Airport Plaza, Parkhaus P1, Alter Tower); Gliederung, Dächer und Fluggastbrücken nach Google Earth.
   Gezeichnet wird die Vorfeldseite (Blick von Südosten). Flugzeuge: neutrale Standardmaschinen ohne Airline, Standplätze beispielhaft. */
ISO.landmark('flughafen', H => {
  const { f2, wins, lathe, round } = H, M = [], add = m => (M.push(m), m);
  const E0 = 844.8, N0 = -137.7, P = ([e, n]) => [e - E0, N0 - n], PP = L => L.map(P);      // (Ost, Nord) der Vermessung → lokal
  /* ---------- Bausteine ---------- */
  const area = p => p.reduce((s, a, i) => { const b = p[(i + 1) % p.length]; return s + a[0] * b[1] - b[0] * a[1]; }, 0) / 2;
  const cen = p => [p.reduce((s, q) => s + q[0], 0) / p.length, p.reduce((s, q) => s + q[1], 0) / p.length];
  const inset = (p, k) => { const c = cen(p); return p.map(q => [c[0] + (q[0] - c[0]) * k, c[1] + (q[1] - c[1]) * k]); };
  const prism = (K, p, z0, z1, mat, deco, top) => { const q = area(p) > 0 ? p.slice().reverse() : p; let W = [];   // Reihenfolge so, dass die Wände nach außen zeigen
    q.forEach((a, i) => { const b = q[(i + 1) % q.length]; W.push({ d: K.depth((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), s: K.wall(a, b, z0, z1, mat, deco) }); });
    return W.sort((a, b) => a.d - b.d).map(o => o.s).join('') + K.poly(q.map(a => [...a, z1]), top || mat + ' tp'); };
  const obox = (K, a, b, w, z0, z1, mat, deco, top) => { const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), nx = -dy / L * w / 2, ny = dx / L * w / 2;
    return prism(K, [[a[0] + nx, a[1] + ny], [b[0] + nx, b[1] + ny], [b[0] - nx, b[1] - ny], [a[0] - nx, a[1] - ny]], z0, z1, mat, deco, top); };
  const line = (K, pts, cls) => `<path class="${cls}" d="${K.path(pts)}"/>`;
  const lit = () => { const r = H.rnd(); return r < .3 ? ' dim' : r < .4 ? ' hi' : ''; };      // Terminal ist durchgehend beleuchtet: keine dunklen Felder
  // Fassade der Terminals: unten dunkles Vorfeldgeschoss mit einzelnen Lichtern, oben umlaufendes Glas hinter schmalen Lisenen
  const facade = (z0, zs, z1) => (len, h) => {
    let w = '', r = ''; const y0 = 1.6, y1 = h - (zs - z0), n = Math.max(1, Math.round(len / 3.1)), st = len / n;
    for (let i = 0; i < n; i++) { w += `<rect class="wn${lit()}" data-f="2" x="${f2(i * st + .28)}" y="${f2(y0)}" width="${f2(st - .56)}" height="${f2((y1 - y0) * .46)}"/><rect class="wn${lit()}" data-f="1" x="${f2(i * st + .28)}" y="${f2(y0 + (y1 - y0) * .54)}" width="${f2(st - .56)}" height="${f2((y1 - y0) * .42)}"/>`; }
    for (let u = 4; u < len - 5; u += 9 + H.rnd() * 9) w += `<rect class="wn${H.rnd() < .5 ? ' dim' : ''}" data-f="0" x="${f2(u)}" y="${f2(h - 2.9)}" width="${f2(2.4 + H.rnd() * 2)}" height="2.3"/>`;
    r = `<rect class="tmd" x="0" y="${f2(y1)}" width="${f2(len)}" height="${f2(h - y1)}"/><path class="dt sl-d" d="M0 ${f2(y1)}H${f2(len)}M0 1.1H${f2(len)}"/>`;
    return r + wins(w);
  };
  // Dach: Brüstungslinie, Oberlichter, Technikaufbau an der Landseite
  const roofLines = (K, p, z) => `<path class="dt sl-d" d="${K.path([...inset(p, .955), inset(p, .955)[0]].map(a => [...a, z]))}"/>`;
  const sky = (K, c, ang, z, nx, ny, a = 5.2, b = 4) => { const co = Math.cos(ang), si = Math.sin(ang); let s = '';
    for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) { const u = (i - (nx - 1) / 2) * (a + 1.4), v = (j - (ny - 1) / 2) * (b + 1.2), q = (x, y) => [c[0] + (u + x) * co - (v + y) * si, c[1] + (u + x) * si + (v + y) * co, z];
      s += K.poly([q(-a / 2, -b / 2), q(a / 2, -b / 2), q(a / 2, b / 2), q(-a / 2, b / 2)], 'wn' + lit()); }
    return wins(s); };

  /* ---------- Umrisse (OSM) ---------- */
  const A = PP([[684.2, -109.1], [672.3, -130.1], [664.7, -131.1], [585.2, -139.1], [571.6, -119.9], [606.9, -40.5], [631.5, -37.9]]);
  const B = PP([[753, -146.6], [739, -167.9], [742.7, -175], [778, -243.9], [801.6, -244.6], [847.8, -170.6], [845, -156.8], [842.1, -150.7]]);
  const Cc = PP([[976.2, -175], [962.1, -148.3], [971.4, -134], [1106.4, -140.3], [1114.6, -155.6], [1051.2, -255.1], [1016.7, -253.4]]);
  const AB = PP([[684.2, -109.1], [672.3, -130.1], [739, -167.9], [753, -146.6]]), BC = PP([[845, -156.8], [847.8, -170.6], [976.2, -175], [962.1, -148.3], [971.4, -134], [951.1, -121.3], [925.5, -159.8]]);
  const PLAZA = PP([[755, -102.5], [760.5, -147], [753, -146.6], [684.2, -109.1], [679.2, -101.7], [716.3, -82.9]]);
  const P1 = PP([[682.5, 20.9], [679.9, 13.5], [683.8, .3], [694.5, -11.9], [735.5, -69.1], [752.9, -78.8], [847.8, -80.3], [850.3, -63.3], [826.4, -18], [780.6, -15.7], [775.1, -12.5], [748.6, 24.8]]);
  const Z = 15, ZL = 4.6;

  /* ---------- Alter Tower ---------- */
  const tower = K => {
    const [x, y] = P([646.7, 9.6]), G = (prof, cls, n = 5) => lathe(K, x, y, prof, cls) + round(K, x, y, prof, n, .1);
    let s = G([[0, 2.9], [30, 2.9]], 'kc fr') + G([[29, 3.4], [31, 8.6], [36.4, 9.6]], 'pl fr') + lathe(K, x, y, [[36.4, 9.6], [36.9, 9.4]], 'kc tp');
    const ring = (z0, z1, r, n) => { let w = ''; for (let i = 0; i < n; i++) { const a = i / n * 2 * Math.PI, b = (i + .72) / n * 2 * Math.PI, m = (a + b) / 2; if (K.facing(Math.cos(m), Math.sin(m)) <= .12) continue;
      const q = (t, z) => [x + r * Math.cos(t), y + r * Math.sin(t), z]; w += K.poly([q(a, z0), q(b, z0), q(b, z1), q(a, z1)], 'wn' + (H.rnd() < .7 ? ' hi' : '')); } return wins(w); };
    s += ring(33, 34.8, 9.35, 26);
    s += lathe(K, x, y, [[36.9, 4.6], [42.6, 6]], 'glb') + ring(38, 41.8, 5.6, 18) + lathe(K, x, y, [[42.6, 6.4], [43.6, 6.4]], 'pl fr') + lathe(K, x, y, [[43.6, 6.2], [44.8, 2]], 'sl fr');
    const t = K.P(x, y, 52), b = K.P(x, y, 44.8);
    return s + `<path class="dt" d="M${f2(b[0])} ${f2(b[1])}L${f2(t[0])} ${f2(t[1])}"/><circle class="nav-r" cx="${f2(t[0])}" cy="${f2(t[1])}" r=".8"/>`;
  };

  /* ---------- Parkhaus P1 mit Solardach und Wendelrampen ---------- */
  const deck = z => (len, h) => { let s = ''; for (let k = 0; k < 5; k++) { const y = 2.2 + k * 3; if (y + 1.5 > h) break; s += `<rect class="tmd" x=".4" y="${f2(y)}" width="${f2(Math.max(.1, len - .8))}" height="1.5"/>`; for (let u = 2 + (k % 2) * 3; u < len - 2; u += 6.5) s += `<rect class="ltd" x="${f2(u)}" y="${f2(y + .2)}" width="2.4" height=".5"/>`; } return s; };
  const parkhaus = K => {
    let s = prism(K, P1, 0, 16, 'kc', deck(16), 'kc tp') + `<path class="dt" d="${K.path([...inset(P1, .97), inset(P1, .97)[0]].map(a => [...a, 16]))}"/>`;
    const pv = (a, d, L, w) => { const n = [d[1], -d[0]], q = (t, o) => P([a[0] + d[0] * t + n[0] * o, a[1] + d[1] * t + n[1] * o]);      // Modulreihe, leicht aufgeständert
      let g = K.poly([[...q(0, 0), 16.6], [...q(L, 0), 16.6], [...q(L, w), 18], [...q(0, w), 18]], 'pv'), l = ''; for (let t = 4; t < L; t += 4) l += line(K, [[...q(t, 0), 16.6], [...q(t, w), 18]], 'pvl'); return g + l + line(K, [[...q(0, w / 2), 17.3], [...q(L, w / 2), 17.3]], 'pvl'); };
    const d = [.583, -.812]; [[693, 4], [706, 13], [719, 22]].forEach(a => { s += pv([a[0] + 6, a[1] - 6], d, 56, -9.5); });
    [[768, -29, 60], [768, -47, 68], [768, -65, 74]].forEach(([e, n, L]) => { s += pv([e, n], [1, 0], L, -10); });
    [[686, 7, 7.4], [846, -73, 9.6]].forEach(([e, n, r]) => { const [x, y] = P([e, n]); s += lathe(K, x, y, [[0, r], [18.5, r]], 'glb', 0) + round(K, x, y, [[0, r], [18.5, r]], 5, .09);
      let w = ''; for (let z = 3; z < 17; z += 3) { const pt = []; for (let i = 0; i <= 40; i++) { const a = i / 40 * 2 * Math.PI; if (K.facing(Math.cos(a), Math.sin(a)) > 0) pt.push(i); }
        const seq = pt.length ? (() => { const g = pt.findIndex((v, i) => i && v - pt[i - 1] > 1); return g > 0 ? [...pt.slice(g), ...pt.slice(0, g)] : pt; })() : []; w += `<path class="ramp" d="${K.path(seq.map(i => [x + r * Math.cos(i / 40 * 2 * Math.PI), y + r * Math.sin(i / 40 * 2 * Math.PI), z]))}"/>`; }
      s += w + lathe(K, x, y, [[18.5, r + .4], [19.1, r + .4]], 'pl tp'); });
    return s;
  };

  /* ---------- Flugzeug: Nase bei (e, n), Richtung der Nase (de, dn) ---------- */
  const plane = (K, [e, n], [de, dn], fin = 'a', L = 38) => {
    const q = Math.hypot(de, dn), ux = de / q, uy = -dn / q, [x0, y0] = P([e, n]), k = L / 38, at = (s, o, z) => [x0 - (ux * s - -uy * o * 0 - 0) * k - uy * o * k, y0 - uy * s * k + ux * o * k, z * k];
    const disc = (s, o, z, r) => { const a = []; for (let i = 0; i < 16; i++) { const t = i / 16 * 2 * Math.PI; a.push(K.P(...at(s, o + r * Math.cos(t), z + r * Math.sin(t)))); } return a; };
    const hullP = pts => 'M' + H.hull(pts).map(p => p.map(f2).join(' ')).join('L') + 'Z';
    const body = R => R.slice(1).map((r, i) => hullP([...disc(...R[i]), ...disc(...r)])).join('');
    const F = [[0, 0, 3.3, .25], [1.2, 0, 3.4, 1.05], [4.2, 0, 3.7, 1.95], [25, 0, 3.7, 1.98], [32, 0, 4.2, 1.35], [38, 0, 4.9, .35]], low = F.map(([s, o, z, r]) => [s, o, z - r * .42, r * .72]);
    const side = g => { const pt = (s, o, z) => at(s, g * o, z), c = hullP([...disc(12.2, g * 5.7, 1.9, 1.15), ...disc(16.4, g * 5.7, 2.1, .85)]);
      return { wing: K.poly([pt(12.6, 1.5, 3), pt(20.4, 1.5, 3), pt(24.2, 17, 4.3), pt(22.6, 17.4, 4.3)], 'pln w') + `<path class="pln e" d="${c}"/>` + (() => { const a = K.P(...pt(23.2, 17.4, 4.5)); return `<circle class="${g > 0 ? 'nav-g' : 'nav-r'}" cx="${f2(a[0])}" cy="${f2(a[1])}" r=".55"/>`; })(),
        tail: K.poly([pt(33, .6, 4.9), pt(36.6, .5, 5), pt(38.4, 6.4, 5.4), pt(36.9, 6.6, 5.4)], 'pln w') }; };
    const near = K.facing(-uy, ux) > 0 ? 1 : -1, a = side(near), b = side(-near);       // o > 0 = links/rechts quer zur Achse
    const sh = K.poly([at(1, 0, 0), at(13, 1.6, 0), at(23, 17, 0), at(24.5, 17, 0), at(21, 1.8, 0), at(38, .6, 0), at(38, -.6, 0), at(21, -1.8, 0), at(24.5, -17, 0), at(23, -17, 0), at(13, -1.6, 0)], 'plsh');
    const wl = []; for (let s = 5; s < 30; s += 1.25) wl.push(K.P(...at(s, near * 1.86, 4.5)));
    const cock = K.poly([at(1.5, near * .15, 4.5), at(1.7, near * 1.05, 4.1), at(3.1, near * 1.5, 4.4), at(2.7, near * .3, 5.2)], 'plw');
    return sh + b.wing + b.tail + `<path class="pln" d="${body(F)}"/><path class="pln e" d="${body(low)}"/>` + `<path class="pln" d="${body(F.map(([s, o, z, r]) => [s, o, z + r * .25, r * .74]))}"/>` + cock
      + `<path class="plp" d="${wl.map(p => `M${f2(p[0])} ${f2(p[1])}h.01`).join('')}"/>` + a.wing + a.tail + K.poly([at(30.6, 0, 5.3), at(36.6, 0, 5.1), at(38.9, 0, 12.2), at(36.7, 0, 12.2)], 'fin-' + fin);
  };

  /* ---------- Fluggastbrücken (von der Fassade zum Flugzeug) ---------- */
  const bridge = (K, a, b) => { const p = P(a), q = P(b), L = Math.hypot(q[0] - p[0], q[1] - p[1]), t = k => [p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k], m = t(.82);
    return obox(K, [m[0] - .9, m[1]], [m[0] + .9, m[1]], 1.8, 0, 3.6, 'kc') + obox(K, p, q, 3, 3.6, 6.6, 'pl', (len, h) => len < 5 ? '' : wins(`<rect class="wn" data-f="1" x="1.4" y=".7" width="${f2(len - 2.8)}" height="1.2"/>`)) + obox(K, t(1 - 4.4 / L), t(1 + 1 / L), 4.4, 3.3, 7.2, 'kc'); };
  const BA = [[[605, -46], [582, -47]], [[594, -84], [570, -84]], [[574, -124], [553, -121]]], BA2 = [[[589, -139], [574, -153]], [[668, -131], [661, -163]]];
  const BB = [[[741, -173], [716, -198]], [[761, -210], [747, -236]], [[781, -243], [774, -270]], [[803, -243], [809, -270]], [[826, -205], [842, -231]], [[846, -174], [864, -199]]];
  const BC2 = [[[979, -180], [955, -196]], [[995, -211], [979, -233]], [[1013, -246], [1002, -272]], [[1029, -254], [1030, -282]], [[1053, -254], [1066, -278]], [[1073, -221], [1093, -241]], [[1093, -190], [1115, -209]], [[1108, -165], [1133, -172]]];

  const mast = (K, [e, n], hh = 24) => { const [x, y] = P([e, n]), b = K.P(x, y, 0), t = K.P(x, y, hh), g = K.P(x, y, 0);
    return [1, .85, .7, .55, .4, .25].map(q => `<ellipse class="lamp-w" cx="${f2(g[0])}" cy="${f2(g[1])}" rx="${f2(26 * q)}" ry="${f2(15 * q)}"/>`).join('') + `<path class="pole" d="M${f2(b[0])} ${f2(b[1])}L${f2(t[0])} ${f2(t[1])}"/><path class="spot" d="M${f2(t[0] - 1.6)} ${f2(t[1] - .5)}h3.2v1h-3.2Z"/>`; };
  const van = (K, [e, n], [de, dn], L = 8, mat = 'pl') => { const q = Math.hypot(de, dn), a = P([e, n]), b = P([e + de / q * L, n + dn / q * L]); return obox(K, a, b, 2.5, .5, 3, mat, (len, h) => len > 4 ? wins(`<rect class="wn" data-f="0" x=".5" y=".5" width="${f2(len - 1)}" height=".9"/>`) : ''); };

  /* ---------- Reihenfolge von hinten (Nordwest) nach vorn (Südost) ---------- */
  add({ id: 'land', fp: [-280, -170, 270, 0], draw: K => {
    let s = tower(K);
    s += plane(K, [579, -52], [1, .12], 'b') + BA.map(b => bridge(K, ...b)).join('');
    s += prism(K, A, 0, Z, 'tm', facade(0, ZL, Z), 'rf') + roofLines(K, A, Z) + obox(K, P([622, -55]), P([664, -112]), 5, Z, Z + 2.8, 'kc') + sky(K, P([625, -98]), .95, Z, 4, 2);
    return s;
  } });
  add({ id: 'mitte', fp: [-170, -165, 10, 40], above: 'land', draw: K => {
    let s = parkhaus(K);
    // Vorfahrt B (Parkdeck) und Airport Plaza mit hellem Dach
    s += prism(K, PP([[838.6, -150.5], [760.5, -147], [752.3, -85], [840.5, -88]]), 0, 6, 'kc', deck(6), 'kc tp');
    s += prism(K, PLAZA, 0, 10, 'pl', (len, h) => { let w = ''; for (let u = 1; u < len - 3; u += 3.4) w += `<rect class="wn${lit()}" data-f="1" x="${f2(u)}" y="1.8" width="2.8" height="5.6"/>`; return wins(w); }, 'pl tp') + sky(K, P([722, -106]), -.5, 10, 4, 3, 5, 4);
    s += prism(K, AB, 0, 13, 'tm', facade(0, ZL, 13), 'rf') + roofLines(K, AB, 13) + obox(K, P([688, -124]), P([738, -152]), 6, 13, 15.6, 'kc');
    return s;
  } });
  add({ id: 'suedA', fp: [-280, -20, -170, 45], above: 'mitte', draw: K => BA2.map(b => bridge(K, ...b)).join('') + plane(K, [656, -167], [.42, 1], 'r') + van(K, [628, -146], [1, -.1], 12, 'kc') + van(K, [612, -145], [1, -.1], 7) });
  add({ id: 'ost', fp: [0, -60, 290, 40], above: 'suedA', draw: K => {
    // Hochstraße, Parkdeck C
    let s = '';
    [858, 890, 922, 954].forEach(e => { s += obox(K, P([e, -99]), P([e + 1.6, -99]), 7, 0, 5, 'kc'); });
    s += obox(K, P([840, -98.5]), P([975, -104]), 10, 5, 6.4, 'kc');
    s += prism(K, PP([[1107.4, -101.9], [1106.2, -139.9], [974.7, -133.7], [974.8, -95.7]]), 0, 6, 'kc', deck(6), 'kc tp');
    s += prism(K, BC, 0, 10, 'tm', facade(0, 3.6, 10), 'rf') + roofLines(K, PP([[848, -160], [850, -168], [968, -172], [957, -150], [964, -136], [952, -127], [929, -163]]), 10);
    s += obox(K, P([866, -164.5]), P([916, -166.5]), 5, 10, 12.4, 'kc');
    return s;
  } });
  add({ id: 'B', fp: [-105, 12, 3, 107], above: 'ost', draw: K => prism(K, B, 0, Z, 'tm', facade(0, ZL, Z), 'rf') + roofLines(K, B, Z) + obox(K, P([768, -162]), P([832, -166]), 5, Z, Z + 2.8, 'kc') + sky(K, P([794, -196]), .02, Z, 4, 3)
    + plane(K, [712, -203], [.75, .75], 'c') + BB.slice(0, 3).map(b => bridge(K, ...b)).join('') + BB.slice(3).map(b => bridge(K, ...b)).join('') + plane(K, [845, -236], [-.5, 1], 'd') + van(K, [858, -181], [1, -.05], 11) + van(K, [876, -182], [1, -.05], 11) });
  add({ id: 'C', fp: [117, -4, 270, 118], above: 'B', draw: K => prism(K, Cc, 0, Z, 'tm', facade(0, ZL, Z), 'rf') + roofLines(K, Cc, Z) + obox(K, P([992, -160]), P([1092, -165]), 9, Z, Z + 3, 'kc') + sky(K, P([1036, -196]), .04, Z, 5, 3)
    + BC2.slice(0, 2).map(b => bridge(K, ...b)).join('') + plane(K, [976, -238], [.6, .9], 'b') + BC2.slice(2).map(b => bridge(K, ...b)).join('') + plane(K, [1069, -283], [-.42, 1], 'a') + plane(K, [1119, -212], [-.85, .75], 'r') });
  add({ id: 'licht', fp: [-290, 118, 290, 170], above: 'C', draw: K => [[668, -196], [884, -200], [1168, -204]].map(p => mast(K, p)).join('') });

  // Vorfeld mit Einrolllinien
  const ground = K => {
    const G = PP([[515, 5], [600, 30], [640, -30], [690, 40], [860, -10], [900, -80], [1120, -90], [1150, -130], [1185, -170], [1185, -330], [560, -330], [515, -260]]);
    let s = `<path class="apron ns" d="${K.path(G.map(p => [...p, 0]))}Z"/>`;
    const L = [[[579, -52], [538, -57], [530, -110], [545, -290]], [[656, -167], [635, -218], [640, -290]], [[712, -203], [684, -232], [690, -290]], [[845, -236], [866, -276], [872, -290]], [[976, -238], [948, -280], [946, -290]], [[1069, -283], [1086, -322]], [[1119, -212], [1158, -247], [1165, -290]], [[530, -290], [1180, -300]]];
    L.forEach(l => { const p = PP(l).map(q => [...q, 0]), r = p.map(q => K.P(...q)); let d = `M${f2(r[0][0])} ${f2(r[0][1])}`; for (let i = 1; i < r.length - 1; i++) { const m = [(r[i][0] + r[i + 1][0]) / 2, (r[i][1] + r[i + 1][1]) / 2]; d += `Q${f2(r[i][0])} ${f2(r[i][1])} ${f2(i === r.length - 2 ? r[i + 1][0] : m[0])} ${f2(i === r.length - 2 ? r[i + 1][1] : m[1])}`; } if (r.length === 2) d += `L${f2(r[1][0])} ${f2(r[1][1])}`; s += `<path class="stl" d="${d}"/>`; });
    return s;
  };
  const [tx, ty] = P([794, -196]);
  return { mods: M, ground, lc: [0, 0], z0: 0, top: [tx, ty, 18], pin: [tx, ty, 34], label: 'Flughafen Hannover', h: 52, len: 525.3 };
});


;/* ===== gartenkirche.js ===== */
/* Gartenkirche St. Marien (Hannover, Mitte) – Modul. Lokal: x Ost (Längsachse), y Süd, z Höhe, Gelände z = 1. Turm im Westen (x klein), Chor im Osten.
   Grundriss nach dem OSM-Umriss (way 138392040, um 4° gedreht: lange Achse = x, Ursprung = Ecke des Umrissrechtecks), Höhen und Gliederung nach den Google-Earth-Kadern in ref/gartenkirche/foto/.
   Neugotische Hallenkirche aus Deister-Sandstein (Rudolph Eberhard Hillebrand, 1887–1891); der Turmhelm (einst fast 85 m) brannte 1943 ab und wurde nicht wiederaufgebaut: heute ein Pyramidendach.
   Sichtbar sind nur Süd- und Ostseiten; Nord- und Westseiten sind in groben Zügen vorhanden, siehe ref/gartenkirche/README.md. Alles selbst gezeichnet. */
ISO.landmark('gartenkirche', H => {
  const { f2, garch, wins, hip, roofPlane, clockSVG, louvre } = H;
  const Z0 = 1, M = [], add = m => (M.push(m), m);
  const Zh = z => Z0 + z;                                   // Höhe über Gelände -> lokales z

  /* ---------- Maße (m über Gelände), aus den Kadern geschätzt (Maßstab: Querhausbreite / Strebepfeilerabstand aus OSM) ---------- */
  const EAVE = 13.5, RIDGE = 25.5, ARM = 23.8;               // Traufe der Halle, First des Hauptdachs, First der Querhausdächer
  const YN = 8.1, YC = 16.15, YS = 24.2;                      // Nordwand, Mittelachse, Südwand der Halle
  const KZ = (RIDGE - EAVE) / (YS - YC);                      // Dachsteigung (m Höhe je m Tiefe)
  const TX0 = 1.0, TX1 = 8.7, TY0 = 11.0, TY1 = 21.0, TH = 37.0;   // Turm
  const XA = 26.1, XB = 36.3;                                 // Querhaus (West-/Ostkante)
  const YF = 27.0;                                            // Südfront des Querhaus-Südarms (Portalvorbau tritt 1 m weiter vor)
  const XC = 40.7, XE = 44.9;                                 // Ende des Chorjochs / der Apsis
  const A1 = [XC, YS], A2 = [XE, 19.7], A3 = [XE, 12.6], A4 = [XC, YN];   // Apsis: drei Seiten
  const AP = [43.1, YC, RIDGE];                               // Spitze des Apsisdachs

  /* ---------- Hilfen ---------- */
  const shadeK = (K, nx, ny) => { const co = (K.view[0] + K.view[1]) / 2, si = (K.view[0] - K.view[1]) / 2; return ny * co + nx * si >= nx * co - ny * si ? 'fr' : 'sd'; };
  const hline = (len, y) => `M0 ${f2(y)}H${f2(len)}`;
  const crs = (len, h, z0, z1, step) => { let d = ''; for (let z = z0; z < z1; z += step) d += hline(len, h - z); return `<path class="dt" d="${d}"/>`; };
  const band = (sh, len, h, z, t = .3) => `<rect class="st ${sh}" x="0" y="${f2(h - z - t)}" width="${f2(len)}" height="${f2(t)}"/>`;
  // Kragsteinfries: kurze Striche unter dem Gesims
  const corbel = (len, y, step = .8) => { let d = ''; for (let u = step / 2; u < len; u += step) d += `M${f2(u)} ${f2(y)}v.55`; return `<path class="dt" d="${d}"/>`; };
  // Spitzbogenfenster: Rahmen (fr) + leuchtendes Glas mit Pfosten, Querriegel und Maßwerkkreis (wn)
  const lan = (h, u, zb, zt, w, f = 1, n = 2) => {
    const y = h - zt, hh = zt - zb, x = u - w / 2; let d = '';
    for (let k = 1; k < n; k++) d += `M${f2(x + w * k / n)} ${f2(y + w * .62)}V${f2(y + hh)}`;
    d += `M${f2(x)} ${f2(y + hh * .6)}H${f2(x + w)}M${f2(x)} ${f2(y + hh * .8)}H${f2(x + w)}`;
    return {
      fr: `<path class="dt" d="${garch(x - .3, y - .32, w + .6, hh + .32)}"/>`,
      wn: `<path class="wn" data-f="${f}" d="${garch(x, y, w, hh)}"/><path class="mul" d="${d}"/><circle class="mul" cx="${f2(u)}" cy="${f2(y + w * .5)}" r="${f2(w * .16)}"/>`,
    };
  };
  // Rosette mit Speichen (Rad-Maßwerk): Wandkoordinaten, Mitte (cx, cy), Radius r
  const rose = (cx, cy, r, f = 2) => {
    let d = '';
    for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; d += `M${f2(cx + r * .3 * Math.cos(a))} ${f2(cy + r * .3 * Math.sin(a))}L${f2(cx + r * Math.cos(a))} ${f2(cy + r * Math.sin(a))}`; }
    let pe = ''; for (let i = 0; i < 12; i++) { const a = (i + .5) * Math.PI / 6; pe += `<circle class="mul" cx="${f2(cx + r * .62 * Math.cos(a))}" cy="${f2(cy + r * .62 * Math.sin(a))}" r="${f2(r * .16)}"/>`; }
    return {
      fr: `<circle class="dt" cx="${f2(cx)}" cy="${f2(cy)}" r="${f2(r + .35)}"/><circle class="dt" cx="${f2(cx)}" cy="${f2(cy)}" r="${f2(r + .75)}"/>`,
      wn: `<circle class="wn" data-f="${f}" cx="${f2(cx)}" cy="${f2(cy)}" r="${f2(r)}"/><path class="mul" d="${d}"/>${pe}<circle class="mul" cx="${f2(cx)}" cy="${f2(cy)}" r="${f2(r * .3)}"/><circle class="mul" cx="${f2(cx)}" cy="${f2(cy)}" r="${f2(r * .85)}"/>`,
    };
  };
  // Fiale: quadratischer Schaft + Pyramidenhelm
  const pin = (K, cx, cy, zb, zt, w, mat = 'st') => {
    const a = w / 2, ch = w * 2.6, zs = zt - ch, c = [[cx - a, cy - a], [cx + a, cy - a], [cx + a, cy + a], [cx - a, cy + a]];
    let s = K.box(cx - a, cy - a, zb, w, w, zs - zb, mat, {}, false);
    for (let i = 0; i < 4; i++) s += K.face([[...c[i], zs], [...c[(i + 1) % 4], zs], [cx, cy, zt]], mat);
    return s;
  };
  // Wandfläche im Raum (Wandkoordinaten: x entlang L→R, y nach unten ab Höhe zTop) für Zierteile, die über Wand und Giebel reichen
  const overlay = (K, x0, y0, x1, y1, zTop, inner) => { const dx = x1 - x0, dy = y1 - y0, len = Math.hypot(dx, dy); return K.g(K.plane([x0, y0, zTop], [dx / len, dy / len, 0], [0, 0, -1]), inner); };
  // Vieleck-Turmschaft (n Seiten), Wände einzeln (damit Fenster auf einzelne Seiten gesetzt werden können); Winkel läuft rückwärts, damit die Normalen nach außen zeigen
  const polyWall = (K, cx, cy, r, z0, z1, n, mat, deco) => {
    let s = '';
    for (let i = 0; i < n; i++) {
      const a0 = Math.PI / 2 - 2 * Math.PI * i / n, a1 = Math.PI / 2 - 2 * Math.PI * (i + 1) / n;
      s += K.wall([cx + r * Math.cos(a0), cy + r * Math.sin(a0)], [cx + r * Math.cos(a1), cy + r * Math.sin(a1)], z0, z1, mat, deco ? deco(i) : null);
    }
    return s;
  };
  const cone = (K, cx, cy, r, ze, zt, n, mat = 'sl') => {
    let s = '';
    for (let i = 0; i < n; i++) {
      const a0 = Math.PI / 2 - 2 * Math.PI * i / n, a1 = Math.PI / 2 - 2 * Math.PI * (i + 1) / n;
      s += K.face([[cx + r * Math.cos(a0), cy + r * Math.sin(a0), ze], [cx + r * Math.cos(a1), cy + r * Math.sin(a1), ze], [cx, cy, zt]], mat);
    }
    return s;
  };
  // Strebepfeiler an einer Südwand (nach +y vorspringend): zwei Stufen, Abdeckung, kleine Fiale
  const pierS = (K, cx, y0, w = .75, d = 1.05, zt = EAVE - .5) => {
    let s = K.box(cx - w / 2, y0, Zh(0), w, d, 8.2, 'st', {}, true);
    s += K.box(cx - w / 2 + .1, y0, Zh(8.2), w - .2, d - .5, zt - 8.2, 'st', {}, false);
    s += K.face([[cx - w / 2 + .1, y0 + d - .5, Zh(zt)], [cx + w / 2 - .1, y0 + d - .5, Zh(zt)], [cx + w / 2 - .1, y0, Zh(zt + 1.3)], [cx - w / 2 + .1, y0, Zh(zt + 1.3)]], 'st');
    return s;
  };

  /* ---------- Turm (West): quadratischer Schaft aus dunklem Sandstein, Glockengeschoss mit Zwillingslanzetten, Pyramidendach ---------- */
  add({ id: 'tower', fp: [TX0, TY0, TX1, TY1], draw: K => {
    const T = sh => (len, h, south) => {
      const c = len / 2;
      let d = crs(len, h, 1.2, 23.4, 1.5);
      d += `<path class="dt" d="M.75 ${f2(h)}V0M${f2(len - .75)} ${f2(h)}V0"/>`;           // Eckpfeiler (Streifen)
      d += `<path class="dt" d="${hline(len, h - 1)}${hline(len, h - 24.2)}${hline(len, h - 24.7)}"/>`;
      [9.5, 17].forEach(z => { d += `<path class="dt" d="M0 ${f2(h - z)}h.75M${f2(len - .75)} ${f2(h - z)}h.75"/>`; });   // Rücksprünge der Eckpfeiler
      // Glockengeschoss: Blendbogen mit zwei Schallöffnungen (Jalousien), Eckpfeiler setzen sich fort
      d += `<path class="dt" d="${garch(c - 2.2, h - 35.6, 4.4, 10.6)}"/>`;
      let g = louvre(c - 1.45, h - 34.6, 1.2, 8.4) + louvre(c + .25, h - 34.6, 1.2, 8.4);
      d += `<path class="dt" d="M${f2(c - 2.4)} ${f2(h - 36.2)}H${f2(c + 2.4)}"/>` + corbel(len, h - 37.0, .7);
      if (south) {
        d += `<path class="dt" d="${garch(len * .27 - .85, h - 3.4, 1.7, 3.4)}"/>`;          // Eingang an der Südseite
        d += clockSVG(c, h - 21.4, .95);
      }
      return d + g;
    };
    // Westseite (Länge = Turmtiefe): Hauptportal mit Wimperg, darüber eine Lanzette, oben dasselbe Glockengeschoss wie im Süden; Wandkoordinaten: u wächst nach Süden
    const Wd = (len, h) => {
      const c = len / 2;
      let d = crs(len, h, 1.2, 23.4, 1.5);
      d += `<path class="dt" d="M.75 ${f2(h)}V0M${f2(len - .75)} ${f2(h)}V0`;
      d += `${hline(len, h - 1)}${hline(len, h - 24.2)}${hline(len, h - 24.7)}"/>`;
      [9.5, 17].forEach(z => { d += `<path class="dt" d="M0 ${f2(h - z)}h.75M${f2(len - .75)} ${f2(h - z)}h.75"/>`; });
      // Portal: dunkle Öffnung im gestuften Spitzbogen, Kämpferlinie und Spitzgiebel darüber
      d += `<path class="dt" d="${garch(c - 1.75, h - 6.4, 3.5, 6.4)}"/><path class="dt" d="${garch(c - 1.45, h - 5.9, 2.9, 5.9)}"/>`;
      d += `<path class="lv" d="${garch(c - 1.15, h - 5.4, 2.3, 5.4)}"/><path class="dt" d="M${f2(c)} ${f2(h - 5.4)}V${f2(h)}"/>`;
      // Lanzette über dem Portal (zwei Bahnen, Maßwerkkreis) und kleine Fensterschlitze in den Eckfeldern
      const a = lan(h, c, 9.0, 16.0, 1.9, 1, 2); d += a.fr;
      const b = lan(h, c - 3.1, 12.0, 15.2, .55, 1, 1), b2 = lan(h, c + 3.1, 12.0, 15.2, .55, 1, 1);
      d += b.fr + b2.fr;
      // Glockengeschoss
      d += `<path class="dt" d="${garch(c - 2.6, h - 35.6, 5.2, 10.6)}"/>`;
      const g = louvre(c - 1.75, h - 34.6, 1.4, 8.4) + louvre(c + .35, h - 34.6, 1.4, 8.4);
      d += `<path class="dt" d="M${f2(c - 2.8)} ${f2(h - 36.2)}H${f2(c + 2.8)}"/>` + corbel(len, h - 37.0, .7);
      return d + wins(a.wn + b.wn + b2.wn) + g;
    };
    let s = K.box(TX0, TY0, Zh(0), TX1 - TX0, TY1 - TY0, TH, 'rs', { S: (l, h) => T('fr')(l, h, true), E: (l, h) => T('sd')(l, h, false), W: Wd }, true);
    // Kranzgesims und Pyramidendach (Ziegel)
    s += K.box(TX0 - .35, TY0 - .35, Zh(TH), TX1 - TX0 + .7, TY1 - TY0 + .7, .6, 'st', {}, true);
    s += hip(K, TX0 - .35, TY0 - .35, TX1 + .35, TY1 + .35, Zh(TH + .6), Zh(TH + 4.4), 'tl');
    return s;
  } });

  /* ---------- Treppentürme am Westjoch: Südwestturm (groß) und Nordwestturm (klein), Kegeldächer aus Schiefer ---------- */
  add({ id: 'sturret', fp: [3.1, 21.5, 7.3, 25.7], draw: K => {
    const cx = 5.2, cy = 23.6, r = 2.1;
    const Wd = i => (l, h) => {
      let d = crs(l, h, 1.2, 11, 1.5) + `<path class="dt" d="${hline(l, h - 1)}${hline(l, h - 11)}${hline(l, h - 11.4)}"/>`;
      if (i === 1 || i === 2) { const w = Math.min(.8, l * .45), a = lan(h, l / 2, 3.2, 7.4, w, 1, 1), b = lan(h, l / 2, 8.2, 10.4, w * .8, 1, 1); d += a.fr + wins(a.wn) + b.fr + wins(b.wn); }
      return d;
    };
    let s = polyWall(K, cx, cy, r, Zh(0), Zh(11.4), 12, 'st', Wd);
    s += cone(K, cx, cy, r + .25, Zh(11.4), Zh(16.8), 12, 'sl');
    return s;
  } });
  add({ id: 'nturret', fp: [3.8, 5.4, 8.0, 9.8], draw: K => {
    const cx = 5.9, cy = 7.6, r = 2.0;
    return polyWall(K, cx, cy, r, Zh(0), Zh(11), 12, 'st', () => (l, h) => crs(l, h, 1.2, 10.5, 1.5)) + cone(K, cx, cy, r + .25, Zh(11), Zh(16.2), 12, 'sl');
  } });

  /* ---------- Hallenschiff: Südwand mit vier Lanzettfenstern (je zwischen zwei Strebepfeilern), steiles Schieferdach ---------- */
  const PIERS = [13.0, 17.3, 21.8, 25.5], NX0 = 8.7;
  const mainRoof = (K, x0, x1) => roofPlane(K, [[x0, YS, Zh(EAVE)], [x1, YS, Zh(EAVE)], [x1, YC, Zh(RIDGE)], [x0, YC, Zh(RIDGE)]], 'sl', 2.4);
  // kleine Dachluken (Lüftungsklappen) dicht über der Traufe, wie auf den Kadern zu sehen
  const hatch = (K, u, v) => { const z = EAVE + (YS - v) * KZ, w = .6, d = .45; return K.poly([[u - w / 2, v, Zh(z)], [u + w / 2, v, Zh(z)], [u + w / 2, v - d, Zh(z + d * KZ)], [u - w / 2, v - d, Zh(z + d * KZ)]], 'lv'); };
  add({ id: 'nave', fp: [NX0, YN, XA, YS], draw: K => {
    const W = (len, h) => {
      let d = crs(len, h, 1.2, 4.6, 1.8) + `<path class="dt" d="${hline(len, h - 1.0)}${hline(len, h - 4.9)}${hline(len, h - 5.1)}"/>`;
      let g = '';
      const cs = [10.85, 15.15, 19.55, 23.65];
      cs.forEach(c => {
        const a = lan(h, c - NX0, 5.4, 12.5, 1.9, 1, 2); d += a.fr; g += a.wn;
        d += `<path class="dt" d="M${f2(c - NX0 - .6)} ${f2(h - 4.1)}h1.2v1.2h-1.2Z"/>`;    // kleines Kellerfenster unter jeder Achse
      });
      d += band('fr', len, h, EAVE - .45, .45) + corbel(len, h - EAVE + .45, .75);
      return d + wins(g);
    };
    let s = mainRoof(K, NX0, XA) + hatch(K, 9.9, 22.7) + hatch(K, 25.1, 22.7);
    s += K.wall([NX0, YS], [XA, YS], Zh(0), Zh(EAVE), 'st', W);
    PIERS.forEach(x => { s += pierS(K, x, YS); });
    return s;
  } });

  /* ---------- Querhaus: Dach über der Vierung, Nordarm (hinten), Südarm mit Giebel, Rose und Portal ---------- */
  add({ id: 'cross', fp: [XA, YN, XB, YS], draw: K => mainRoof(K, XA, XB) });
  add({ id: 'narm', fp: [26.3, 4.4, 35.3, YN], parent: 'cross', side: 'N', draw: K => {
    const xm = 30.8, vN = 4.4, vv = YN + (ARM - EAVE) / KZ;   // Kehle auf dem Hauptdach
    let s = K.wall([35.3, YN], [35.3, vN], Zh(0), Zh(EAVE), 'st', (l, h) => crs(l, h, 1.2, EAVE - .6, 1.8));
    s += K.face([[35.3, vN, Zh(EAVE)], [xm, vN, Zh(ARM)], [xm, vv, Zh(ARM)], [35.3, YN, Zh(EAVE)]], 'sl');
    return s;
  } });
  add({ id: 'arm', fp: [XA, YS, XB, 28.0], parent: 'cross', side: 'S', draw: K => {
    const len = XB - XA, um = len / 2, xm = XA + um, rise = ARM - EAVE;
    // Dachfläche des Südarms (Ostseite) auf dem Hauptdach: Kehle vom Eckpunkt der Traufe bis zum Firstpunkt
    const vv = YS - (ARM - EAVE) / KZ;
    let s = roofPlane(K, [[XA, YF, Zh(EAVE)], [XA, YS, Zh(EAVE)], [xm, vv, Zh(ARM)], [xm, YF, Zh(ARM)]], 'sl', .9);   // Westseite (in der Karteikarte die sichtbare)
    s += roofPlane(K, [[XB, YS, Zh(EAVE)], [XB, YF, Zh(EAVE)], [xm, YF, Zh(ARM)], [xm, vv, Zh(ARM)]], 'sl', .9);
    s += K.wall([XA, YS], [XA, YF], Zh(0), Zh(EAVE), 'st', (l, h) => crs(l, h, 1.2, EAVE - .5, 1.8));
    // Ostwand des Arms (schmaler Streifen) und Südfront bis zur Traufe
    s += K.wall([XB, YF], [XB, YS], Zh(0), Zh(EAVE), 'st', (l, h) => crs(l, h, 1.2, EAVE - .5, 1.8));
    s += K.wall([XA, YF], [XB, YF], Zh(0), Zh(EAVE), 'st', (l, h) => crs(l, h, 1.2, EAVE - .6, 1.8) + `<path class="dt" d="${hline(l, h - 1.0)}"/>`);
    // Giebel + Zierteile als eine Fläche (y nach unten ab Giebelspitze ARM)
    const sh = shadeK(K, 0, 1), z = zz => ARM - zz;
    let ov = `<path class="st ${sh}" d="M0 ${f2(rise)}L${f2(um)} 0L${f2(len)} ${f2(rise)}Z"/>`;
    ov += `<path class="dt" d="M0 ${f2(rise)}L${f2(um)} 0L${f2(len)} ${f2(rise)}M.45 ${f2(rise)}L${f2(um)} .75L${f2(len - .45)} ${f2(rise)}"/>`;
    const r1 = rose(um, z(10.6), 3.0, 2);
    ov += r1.fr + wins(r1.wn);
    // drei Lanzetten im Giebel (mittlere höher)
    const gl = [[um - 1.35, 15.4, 18.9], [um, 15.2, 20.6], [um + 1.35, 15.4, 18.9]].map(([c, zb, zt]) => lan(ARM, c, zb, zt, .75, 2, 1));
    gl.forEach(a => { ov += a.fr + wins(a.wn); });
    // Gesimse unter der Rose und an der Traufe
    ov += `<path class="dt" d="${hline(len, z(4.9))}${hline(len, z(EAVE))}"/>`;
    s += overlay(K, XA, YF, XB, YF, Zh(ARM), ov);
    // Portalvorbau (5 m breit, springt 1 m vor): spitzbogiges Portal unter einem Wimperg
    const px0 = 28.8, px1 = 33.8, pm = (px0 + px1) / 2, vp = YF + 1.0;
    s += K.wall([px0, vp], [px1, vp], Zh(0), Zh(5.0), 'st', (l, h) => {
      return `<path class="dt" d="${garch(l / 2 - 1.15, h - 4.1, 2.3, 4.1)}"/><path class="lv" d="${garch(l / 2 - .95, h - 3.9, 1.9, 3.9)}"/><path class="dt" d="${hline(l, h - 1)}"/>`;
    });
    s += K.wall([px1, vp], [px1, YF], Zh(0), Zh(5.0), 'st', (l, h) => crs(l, h, 1.2, 4.6, 1.8)) + K.wall([px0, YF], [px0, vp], Zh(0), Zh(5.0), 'st', (l, h) => crs(l, h, 1.2, 4.6, 1.8));
    const pg = shadeK(K, 0, 1);
    s += overlay(K, px0, vp, px1, vp, Zh(5.0), `<path class="st ${pg}" d="M0 0L${f2(pm - px0)} -2.4L${f2(px1 - px0)} 0Z"/><path class="dt" d="M0 0L${f2(pm - px0)} -2.4L${f2(px1 - px0)} 0"/><path class="dt" d="M${f2(pm - px0 - .4)} -.9v-.9h.8v.9"/>`);
    s += K.face([[px0, YF, Zh(5.0)], [pm, YF, Zh(7.4)], [pm, vp, Zh(7.4)], [px0, vp, Zh(5.0)]], 'sl');
    s += K.face([[px1, vp, Zh(5.0)], [pm, vp, Zh(7.4)], [pm, YF, Zh(7.4)], [px1, YF, Zh(5.0)]], 'sl');
    // Eckpilaster: schlanke Streben an den beiden Enden der Front, mit Fiale
    [[XA + .05, YF - .05], [XB - 1.05, YF - .05]].forEach(([x, y]) => {
      s += K.box(x, y, Zh(0), 1.0, .85, 8.6, 'st', {}, true) + K.box(x + .1, y, Zh(8.6), .8, .6, 5.2, 'st', {}, true);
      s += pin(K, x + .5, y + .5, Zh(13.7), Zh(17.6), .7);
    });
    return s;
  } });

  /* ---------- Chorjoch und Apsis (drei Seiten), Schieferdach mit Walm, Südosttürmchen ---------- */
  add({ id: 'choir', fp: [XB, YN, XC, YS], draw: K => {
    let s = mainRoof(K, XB, XC) + hatch(K, 38.4, 22.7);
    const W = (len, h) => { const a = lan(h, len / 2, 5.4, 12.5, 1.9, 1, 2); return crs(len, h, 1.2, 4.6, 1.8) + `<path class="dt" d="${hline(len, h - 1.0)}${hline(len, h - 4.9)}"/>` + a.fr + wins(a.wn) + band('fr', len, h, EAVE - .45, .45); };
    s += K.wall([XB, YS], [XC, YS], Zh(0), Zh(EAVE), 'st', W);
    return s;
  } });
  add({ id: 'apse', fp: [XC, YN, XE, YS], draw: K => {
    const dep = (x, y) => K.depth(x, y);
    // Dachfächer: Walmflächen nach Süden/Osten/Norden und die Südschräge bis zum Ende des Chorjochs
    const R1 = [XC, YC, Zh(RIDGE)], P = [AP[0], AP[1], Zh(AP[2])], e = z => Zh(EAVE);
    let s = '';
    const roof = [
      { p: [[...A1, e()], [XC, YC, Zh(RIDGE)], P], c: dep(XC + .8, 21) },
      { p: [[...A1, e()], [...A2, e()], P], c: dep(43, 21.5) },
      { p: [[...A2, e()], [...A3, e()], P], c: dep(XE, 16) },
      { p: [[...A3, e()], [...A4, e()], P], c: dep(43, 11) },
    ];
    roof.sort((a, b) => a.c - b.c).forEach(r => { s += K.face(r.p, 'sl'); });
    // Wandflächen der drei Seiten (nur sichtbare), Fenster je Seite
    const side = (a, b, n, wide) => {
      const len = Math.hypot(b[0] - a[0], b[1] - a[1]), nx = -(b[1] - a[1]) / len, ny = (b[0] - a[0]) / len;
      const D = (l, h) => { const w = Math.min(2.3, l - 2.0), a1 = lan(h, l / 2, 5.0, 12.4, w, 1, n); return crs(l, h, 1.2, 4.4, 1.8) + `<path class="dt" d="${hline(l, h - 1.0)}${hline(l, h - 4.7)}"/>` + a1.fr + wins(a1.wn) + band(shadeK(K, nx, ny), l, h, EAVE - .45, .45); };
      return K.wall(a, b, Zh(0), Zh(EAVE), 'st', D);
    };
    s += side(A3, A4, 2) + side(A2, A3, 3) + side(A1, A2, 2);
    // Eckpfeiler mit Fialen
    [A1, A2, A3].forEach(([x, y]) => { s += K.box(x - .5, y - .5, Zh(0), 1.0, 1.0, EAVE - .4, 'st', {}, true) + pin(K, x, y, Zh(EAVE - .4), Zh(EAVE + 4.6), .8); });
    // Südosttürmchen im Winkel zwischen Chorjoch und Apsis
    const cx = 41.9, cy = 24.5, r = 1.25;
    s += polyWall(K, cx, cy, r, Zh(0), Zh(11.2), 10, 'st', i => (l, h) => crs(l, h, 1.2, 10.6, 1.5) + ((i === 1 || i === 2) ? (() => { const a = lan(h, l / 2, 4.0, 8.0, .6, 1, 1); return a.fr + wins(a.wn); })() : ''));
    s += cone(K, cx, cy, r + .22, Zh(11.2), Zh(16.0), 10, 'sl');
    return s;
  } });

  /* ---------- Nordostanbau (Sakristei/Gemeindeteil): niedriger Baukörper mit Walmdach, im Süden vom Chor verdeckt ---------- */
  add({ id: 'annex', fp: [36.3, .5, 46.1, YN], draw: K => {
    const E = (len, h) => { let d = crs(len, h, 1.0, 6.0, 1.6), g = ''; for (let u = 1.6; u < len - 1; u += 2.4) { g += `<rect class="wn" data-f="1" x="${f2(u)}" y="${f2(h - 4.8)}" width=".9" height="2.0"/>`; } return d + wins(g); };
    let s = K.box(36.3, .5, Zh(0), 9.8, YN - .5, 6.5, 'st', { E: E, S: (l, h) => crs(l, h, 1.0, 6.0, 1.6) }, false);
    s += hip(K, 36.0, .2, 46.4, YN, Zh(6.5), Zh(9.8), 'sl');
    return s;
  } });

  // pin: Punkt auf der Karte über der Mitte der Kirche (Firstmitte des Hauptdachs), nicht über dem Turm am Westrand
  return { mods: M, lc: [23.77, 13.99], z0: 0, top: [4.85, 16, 42], pin: [23.5, YC, Zh(RIDGE + .5)], label: 'Gartenkirche St. Marien', h: 42, len: 47.5 };
});


;/* ===== georgenpalais.js ===== */
/* Georgenpalais (Wallmodenpalais, Wilhelm-Busch-Museum, Georgengarten) – Modul. Lokal: x Ost (Länge 80 m), y Süd (Tiefe 12,7 m), z Höhe, Gelände z = 1.
   Nordseite (y = 0) = Hofseite mit Portal und Freitreppe, Südseite (y = 12,7) = Gartenseite. Cremefarbener Putz, zwei Geschosse, rote Walmdächer mit Gauben.
   Mitte (x 25,6–54,4) mit höherem Walmdach und 3-achsigem Mittelrisalit (x 35,2–44,8: 2,5 m nach Süden, 1,5 m nach Norden); Flügel je 8 Achsen. Achsmaß 3,2 m.
   Maße: Kontur OSM w5121415 (80 × 12,7 m); Höhen/Achsen nach ref/georgenpalais/foto (siehe INDEX.md). */
(() => {
  const Z0 = 1, L = 80, D = 12.7, WH = 9.4, WW = 6.3, P = 3.2, PW = 22.4 / 9, XA = 22.4, XB = 57.6, RX0 = 35.2, RX1 = 44.8;
  ISO.landmark('georgenpalais', H => {
    const { f2, hl, vl, winR, wins, hip, roofPlane } = H, M = [], add = m => (M.push(m), m);
    const ze = Z0 + WH, zw = Z0 + WW;
    // Wand: Achsen n ab Versatz off, zwei Fensterreihen; opt.door = Achsindex mit Tür im EG; opt.tall = hohe Fenster im OG
    const fac = (n, off = 0, opt = {}) => (len, h) => {
      let q = hl(0, len, .35) + hl(0, len, .9) + hl(0, len, h - 4.3) + hl(0, len, h - .02), w = '';
      for (let i = 0; i < n; i++) {
        const cx = off + (i + .5) * P, x = cx - .7;
        const door = opt.door === i;
        if (door) { w += `<rect class="lv" x="${f2(cx - .75)}" y="${f2(h - 3.3)}" width="1.5" height="2.3"/>` + `<path class="dt" d="M${f2(cx - 1.05)} ${f2(h - 3.5)}H${f2(cx + 1.05)}V${f2(h - .9)}M${f2(cx - 1.05)} ${f2(h - .9)}V${f2(h - 3.5)}"/>`; }
        else { w += winR(x, h - 3.7, 1.4, 2.5, 0); q += hl(x - .15, x + 1.55, h - 1.1); }
        const oh = opt.tall ? 3.0 : 2.5; w += winR(x, h - 7.45 + (opt.tall ? -.4 : 0), 1.4, oh, 1); q += hl(x - .15, x + 1.55, h - 7.45 + (opt.tall ? -.4 : 0) + oh + .15);
      }
      return q + wins(w);
    };

    // Flügelfassade (je 9 Achsen, Pilasterstreifen, mittig Rundbogentür): zwei Reihen kleiner Sprossenfenster
    const wing = arch => (len, h) => {
      const n = 9; let q = hl(0, len, .3) + hl(0, len, .8) + hl(0, len, h - .02), w = '';
      for (let i = 0; i <= n; i++) q += vl(i * PW, .8, h - .3);
      for (let i = 0; i < n; i++) {
        const cx = (i + .5) * PW;
        if (i === 4) {
          w += arch ? `<path class="lv" d="M${f2(cx - .85)} ${f2(h - .8)}V${f2(h - 3)}A.85 .85 0 0 1 ${f2(cx + .85)} ${f2(h - 3)}V${f2(h - .8)}Z"/>`
            : `<rect class="lv" x="${f2(cx - .6)}" y="${f2(h - 2.5)}" width="1.2" height="1.7"/>`;
          q += hl(cx - 1.15, cx + 1.15, h - 3.9) + vl(cx - 1.15, h - 3.9, h - .8) + vl(cx + 1.15, h - 3.9, h - .8);
        } else { w += winR(cx - .55, h - 2.5, 1.1, 1.5, 0); q += hl(cx - .7, cx + .7, h - .95); }
        if (i !== 4) w += winR(cx - .55, 1.3, 1.1, 1.45, 1);
      }
      return q + wins(w);
    };
    // Mittelbau: unten hohe Fenster mit Verdachung, oben kleine Fenster, Kranzgesims
    const mid = n => (len, h) => {
      let q = hl(0, len, .3) + hl(0, len, .8) + hl(0, len, h - .02) + hl(0, len, 1.0) + hl(0, len, h - 4.7), w = '';
      for (let i = 0; i < n; i++) {
        const cx = (i + .5) * (len / n);
        w += winR(cx - .65, h - 4.1, 1.3, 3.0, 0) + winR(cx - .55, 1.5, 1.1, 1.55, 1);
        q += hl(cx - .9, cx + .9, h - 4.3) + hl(cx - .85, cx + .85, 1.2);
      }
      return q + wins(w);
    };
    const endWall = (len, h) => { let w = '', q = hl(0, len, .3) + hl(0, len, .8) + hl(0, len, h - .02);
      for (let i = 0; i < 3; i++) { const cx = len / 2 + (i - 1) * 2.8; w += winR(cx - .55, h - 2.5, 1.1, 1.5, 0) + winR(cx - .55, 1.3, 1.1, 1.45, 1); }
      return q + wins(w); };
    const body = (id, x0, x1, deco, h = WH) => add({ id, fp: [x0, 0, x1, D], draw: K => K.box(x0, 0, Z0, x1 - x0, D, h, 'pl', deco) });
    // senkrechte Fläche mit Normale nach außen (nx, ny)
    const vface = (K, pts, nx, ny, mat) => {
      let a = 0, b = 0;
      for (let i = 0; i < pts.length; i++) { const p = pts[i], q = pts[(i + 1) % pts.length]; a += (p[1] - q[1]) * (p[2] + q[2]); b += (p[2] - q[2]) * (p[0] + q[0]); }
      return K.face(a * nx + b * ny >= 0 ? pts : pts.slice().reverse(), mat);
    };
    const dormer = (K, x, side, yEave, slope, ze = zw) => { // side +1 Südhang, −1 Nordhang; yEave = y der Traufe
      const t0 = 2.3, yf = yEave - side * t0, yb = yf - side * 1.8, zf = ze + t0 * slope - .2, zb = ze + (t0 + 1.8) * slope - .2, zT = zf + 2.1;
      let s = K.wall(side > 0 ? [x - .9, yf] : [x + .9, yf], side > 0 ? [x + .9, yf] : [x - .9, yf], zf, zT, 'pl', (len, h) => wins(winR(.3, .35, len - .6, h - .6, 1)));
      s += vface(K, [[x + .9, yf, zf], [x + .9, yb, zb], [x + .9, yb, zT], [x + .9, yf, zT]], 1, 0, 'pl');
      s += vface(K, [[x - .9, yf, zf], [x - .9, yb, zb], [x - .9, yb, zT], [x - .9, yf, zT]], -1, 0, 'pl');
      s += hip(K, x - 1.1, Math.min(yf, yb) - .2, x + 1.1, Math.max(yf, yb) + .2, zT, zT + 1.2, 'tl');
      return s;
    };
    // Nordhang ist aus Südost verdeckt (Blick über den First) → nur Süd-Gauben zeichnen
    // Gauben nur auf dem Hang, der zum Betrachter zeigt (sonst ragen sie über den First); Nord nach k03
    const dormers = (K, xs, yN, yS, slope, zE, xn = []) => (K.facing(0, 1) > 1e-6 ? xs.map(x => dormer(K, x, 1, yS, slope, zE)).join('') : '')
      + (K.facing(0, -1) > 1e-6 ? xn.map(x => dormer(K, x, -1, yN, slope, zE)).join('') : '');
    const chimney = (K, x, z) => K.box(x - .35, D / 2 - .35, z - .6, .7, .7, 2.0, 'pl', {});   // schlanke Schornsteinköpfe auf dem First (v_06), kein Turm
    const OV = .5;
    // Körper
    body('wW', 0, XA, { N: wing(false), S: wing(true), W: endWall }, WW);
    body('wC', XA, XB, { N: mid(11), S: mid(11) });
    body('wE', XB, L, { N: wing(false), S: wing(true), E: endWall }, WW);
    // Mittelrisalit (Süd 2,5 m, Nord 1,5 m) + Freitreppe nördlich
    // Südrisalit: dreiseitig (Mittelteil + zwei schräge Seiten), wie auf v_06
    add({ id: 'rS', fp: [RX0, D, RX1, D + 2.5], draw: K => {
      const c = 2.4, fr = (len, h) => hl(0, len, .3) + hl(0, len, .8) + hl(0, len, h - .02) + hl(0, len, h - 4.7)
        + wins(`<rect class="lv" x="${f2(len / 2 - .75)}" y="${f2(h - 3.4)}" width="1.5" height="2.5"/>` + winR(len / 2 - .55, 1.5, 1.1, 1.55, 1));
      const sd = (len, h) => hl(0, len, .3) + hl(0, len, .8) + hl(0, len, h - .02) + hl(0, len, h - 4.7)
        + wins(winR(len / 2 - .65, h - 4.1, 1.3, 3.0, 0) + winR(len / 2 - .55, 1.5, 1.1, 1.55, 1));
      const z1 = Z0 + WH;
      return K.wall([RX0, D], [RX0 + c, D + 2.5], Z0, z1, 'pl', sd) + K.wall([RX0 + c, D + 2.5], [RX1 - c, D + 2.5], Z0, z1, 'pl', fr)
        + K.wall([RX1 - c, D + 2.5], [RX1, D], Z0, z1, 'pl', sd)
        + K.box(RX0 + 3.6, D + 2.5, Z0, 2.4, 1.3, .55, 'st', {}) + K.box(RX0 + 3.0, D + 3.8, Z0, 3.6, .9, .3, 'st', {});
    } });
    add({ id: 'rN', fp: [RX0, -1.5, RX1, 0], draw: K => K.box(RX0, -1.5, Z0, RX1 - RX0, 1.5, WH, 'pl', { N: fac(3, 0, { door: 1, tall: true }), E: (len, h) => hl(0, len, .35) + hl(0, len, h - 4.3) }, false)
      + K.box(RX0 + 2, -3.3, Z0, 5.6, 1.8, .6, 'st', {}) + K.box(RX0 + 1.4, -4.5, Z0, 6.8, 1.2, .3, 'st', {}) });
    // Dächer: West-, Mitteltrakt, Osttrakt (hinten → vorne)
    const wz = 4.4, cz = 6.6, sw = wz / (D / 2 + OV), sc = cz / (D / 2 + OV);
    // Flügeldach: Walm nur am Außenende, innen stößt der First an den Mittelbau
    const wingRoof = (K, xo, xi, dir) => {
      const ym = D / 2, zr = zw + wz, y0 = -OV, y1 = D + OV, h = D / 2 + OV;
      const e0 = dir < 0 ? -OV : XB, e1 = dir < 0 ? XA : L + OV, r0 = dir < 0 ? -OV + h : XB, r1 = dir < 0 ? XA : L + OV - h;
      let s = roofPlane(K, [[e0, y0, zw], [e1, y0, zw], [r1, ym, zr], [r0, ym, zr]], 'tl', 2.2) + roofPlane(K, [[e1, y1, zw], [e0, y1, zw], [r0, ym, zr], [r1, ym, zr]], 'tl', 2.2);
      s += dir < 0 ? K.face([[e0, y1, zw], [e0, y0, zw], [r0, ym, zr]], 'tl') : K.face([[e1, y0, zw], [e1, y1, zw], [r1, ym, zr]], 'tl');
      return s;
    };
    add({ id: 'dW', fp: [0, 0, XA, D], above: 'wW', draw: K => wingRoof(K, 0, XA, -1) + dormers(K, [6.5, 12, 17.5], -OV, D + OV, sw, zw, [6.5, 11.7, 17.2]) + [8, 12, 17].map(x => chimney(K, x, zw + wz)).join('') });
    add({ id: 'dC', fp: [XA, 0, XB, D], above: 'wC', draw: K => {
      let s = hip(K, XA - OV, -OV, XB + OV, D + OV, ze, ze + cz, 'tl');
      // Quer-Walmdach des Risalits (Süd) und (Nord)
      const hw = (RX1 - RX0) / 2, xm = (RX0 + RX1) / 2, k = hw * 1.0;
      const yS = D + 2.5 + OV, zS = ze + 4.4;
      s += K.face([[RX0 - OV, yS, ze], [RX1 + OV, yS, ze], [xm, yS - hw - OV, zS]], 'tl');
      s += K.face([[RX1 + OV, yS, ze], [RX1 + OV, D + OV, ze], [xm, D - 4.5, zS], [xm, yS - hw - OV, zS]], 'tl');
      s += K.face([[RX0 - OV, D + OV, ze], [RX0 - OV, yS, ze], [xm, yS - hw - OV, zS], [xm, D - 4.5, zS]], 'tl');
      const yn = -1.5 - OV;
      s += K.face([[RX1 + OV, yn, ze], [RX0 - OV, yn, ze], [xm, yn + hw + OV, zS]], 'tl');
      s += K.face([[RX1 + OV, -OV, ze], [RX1 + OV, yn, ze], [xm, yn + hw + OV, zS], [xm, 4.5, zS]], 'tl');
      s += K.face([[RX0 - OV, yn, ze], [RX0 - OV, -OV, ze], [xm, 4.5, zS], [xm, yn + hw + OV, zS]], 'tl');
      s += dormers(K, [], -OV, D + OV, sc, ze, [31.5, 34.2, 45.8, 48.5]);
      return s + [31, 35.5, 40, 44.5, 49].map(x => chimney(K, x, ze + cz)).join('');
    } });
    add({ id: 'dE', fp: [XB, 0, L, D], above: 'wE', draw: K => wingRoof(K, XB, L, 1) + dormers(K, [XB + 5.2, XB + 15.7], -OV, D + OV, sw, zw, [XB + 6.9, XB + 12.1, XB + 17]) + [63, 68, 72].map(x => chimney(K, x, zw + wz)).join('') });
    // Eingeschossiger Anbau am Ostende (graues Dach, in v_06/v_07 sichtbar; nicht in der OSM-Kontur)
    add({ id: 'an', fp: [L, .5, L + 5, 6.5], parent: 'wE', side: 'E', draw: K => K.box(L, .5, Z0, 5, 6, 3.4, 'pl', { E: (len, h) => hl(0, len, .4) + wins(winR(1.3, 1, 1.3, 1.8, 0) + winR(3.6, 1, 1.3, 1.8, 0)), S: (len, h) => hl(0, len, .4) + wins(winR(1.2, 1, 1.3, 1.8, 0) + winR(3.2, 1, 1.3, 1.8, 0)) }) + hip(K, L - .3, .2, L + 5.3, 6.8, Z0 + 3.4, Z0 + 4.9, 'sl') });
    return { mods: M, lc: [L / 2, D / 2], z0: 0, top: [L / 2, D / 2, Z0 + 17], pin: [L / 2, D / 2, Z0 + 18.6], label: 'Georgenpalais', h: 17, len: L };
  });
})();


;/* ===== hauptbahnhof.js ===== */
/* Hauptbahnhof Hannover mit Ernst-August-Denkmal – Modul. Lokal: x Ost, y Süd (Front zum Ernst-August-Platz = +y), z Höhe, Gelände z = 1.
   Fotos: ref/hauptbahnhof/ (Wikimedia Commons, Quellen in quellen.txt). Zeichnung nach den Fotos, nichts kopiert; ohne Logos (DB, Läden).
   Empfangsgebäude 1876–1879 (Hubert Stier), gelber Backstein mit Sandsteingliederung: Mittelbau mit zwei Eckrisaliten (Uhren), drei großen Bogenfenstern
   mit Archivolten und Medaillons, darüber drei Arkadengruppen zu je fünf Bögen, Rundbogenfries und durchbrochene Brüstung; unten Sockel aus Naturstein
   mit drei Portalen unter Glasvordächern. Niedrige Seitenflügel (oben Bogenfenster in Dreiergruppen, unten Ladenfront), an beiden Enden dreigeschossige Eckpavillons (OSM: Gesamtlänge 168 m), Walmdächer aus Metall.
   Davor das Reiterstandbild Ernst Augusts (Albert Wolff, 1861): Pferd blickt zur Stadt (+y), Schwanz zum Bahnhof. */
ISO.landmark('hauptbahnhof', H => {
  const { f2, hl, vl, winR, winA, wins, hip, roofPlane } = H;
  const Z0 = 1, M = [], add = m => (M.push(m), m);
  // rote Backsteinbänder (dünne dunkle Linien)
  const band = (len, ys) => ys.map(y => `<path class="dt rb" d="M0 ${f2(y)}H${f2(len)}"/>`).join('');
  // Bogenfries: kleine Rundbögen im Raster (Oberkante y, Höhe 2r)
  const arcs = (u0, u1, y, pitch, r) => { let d = ''; for (let u = u0; u + pitch <= u1 + 1e-6; u += pitch) d += `M${f2(u + (pitch - 2 * r) / 2)} ${f2(y + r)}a${f2(r)} ${f2(r)} 0 0 1 ${f2(2 * r)} 0`; return `<path class="dt" d="${d}"/>`; };
  // Sandsteinring um ein Bogenfenster (Mitte u, Kämpfer spring, Innenradius r0, Außenradius r1, Unterkante bottom)
  const ring = (u, spring, r0, r1, bottom) => `<path class="st fr" fill-rule="evenodd" d="M${f2(u - r1)} ${f2(bottom)}V${f2(spring)}A${f2(r1)} ${f2(r1)} 0 0 1 ${f2(u + r1)} ${f2(spring)}V${f2(bottom)}Z`
    + `M${f2(u - r0)} ${f2(bottom)}V${f2(spring)}A${f2(r0)} ${f2(r0)} 0 0 1 ${f2(u + r0)} ${f2(spring)}V${f2(bottom)}Z"/>`;
  // großes Bogenfenster mit Strahlenrosette im Bogen (Foto: Speichenfächer), Kämpferlinie, drei Pfosten
  const bigArch = (u, apex, gw, bottom, f) => {
    const spring = apex + gw;
    let s = `<path class="wn" data-f="${f}" d="M${f2(u - gw)} ${f2(bottom)}V${f2(spring)}A${f2(gw)} ${f2(gw)} 0 0 1 ${f2(u + gw)} ${f2(spring)}V${f2(bottom)}Z"/>`;
    let d = `M${f2(u)} ${f2(apex)}V${f2(bottom)}M${f2(u - gw)} ${f2(spring)}H${f2(u + gw)}M${f2(u - gw)} ${f2(spring + (bottom - spring) * .62)}H${f2(u + gw)}M${f2(u - gw * .5)} ${f2(spring)}V${f2(bottom)}M${f2(u + gw * .5)} ${f2(spring)}V${f2(bottom)}`;
    for (let i = 1; i < 6; i++) { const a = Math.PI * i / 6; d += `M${f2(u)} ${f2(spring)}L${f2(u + gw * Math.cos(a))} ${f2(spring - gw * Math.sin(a))}`; }
    d += `M${f2(u - gw * .45)} ${f2(spring)}A${f2(gw * .45)} ${f2(gw * .45)} 0 0 1 ${f2(u + gw * .45)} ${f2(spring)}`;
    return s + `<path class="mul" d="${d}"/>`;
  };
  // Bahnsteigdächer hinter dem Empfangsgebäude (Google Earth, Blick 331° und 46°): sechs lange, flache Dächer, in der Mitte helle Glasfelder
  add({ id: 'hbHalls', o: .6, fp: [0, -84, 168, -8], draw: K => {
    let s = '';
    for (let i = 0; i < 6; i++) { const y0 = -83 + i * 12.6, y1 = y0 + 9.6, ym = (y0 + y1) / 2, a = i % 2 ? 0 : 6, e = 168 - (i % 3) * 4, zr = Z0 + 9.6, ze = Z0 + 8.4;
      s += K.wall([e, y1], [e, y0], Z0 + 7.4, ze, 'sl') + K.wall([a, y1], [e, y1], Z0 + 7.4, ze, 'sl', len => { let w = ''; for (let u = 3; u < len - 2; u += 7) w += `<rect class="wn" data-f="0" x="${f2(u)}" y=".35" width="4.2" height=".4"/>`; return wins(w); });
      s += roofPlane(K, [[a, y1, ze], [e, y1, ze], [e, ym, zr], [a, ym, zr]], 'sl', 6) + roofPlane(K, [[e, y0, ze], [a, y0, ze], [a, ym, zr], [e, ym, zr]], 'sl', 6);
      s += K.wall([e, y1], [e, y0], ze, ze + .01, 'sl', len => `<path class="sl sd" d="M0 0L${f2(len / 2)} -1.2L${f2(len)} 0Z"/>`);
      if (K.facing(0, 0, 1) > 0) { const g0 = 62 - i * 2, g1 = 106 - i * 2, k = .12, q = (x, t, sg) => { const yy = sg > 0 ? y1 + (ym - y1) * t : y0 + (ym - y0) * t; return [x, yy, ze + (zr - ze) * t + .15]; };
        [-1, 1].forEach(sg => { s += K.poly([q(g0, k, sg), q(g1, k, sg), q(g1, 1 - k, sg), q(g0, 1 - k, sg)], 'gl'); let d = ''; for (let x = g0 + 4; x < g1; x += 4) d += K.path([q(x, k, sg), q(x, 1 - k, sg)]); s += `<path class="gz" d="${d}"/>`; }); }
    }
    return s;
  } });
  // Seitenflügel (13 m): oben Bogenfenster in Dreiergruppen mit Säulchen, unten verglaste Ladenfront unter dem Vordach
  const wingF = (len, h) => {
    let q = band(len, [8.5]) + hl(0, len, .35) + hl(0, len, 2.5) + hl(0, len, 7.7) + hl(0, len, 8.0) + arcs(0, len, 1.0, 1.1, .45), w = '';
    const n = Math.max(1, Math.floor(len / 8.4)), g0 = (len - n * 8.4) / 2 + (8.4 - 5.5) / 2;
    for (let g = 0; g < n; g++) for (let i = 0; i < 3; i++) {
      const x = g0 + g * 8.4 + i * 2.1;
      w += winA(x, 3.5, 1.3, 4.0, 1);
      if (i < 2) q += vl(x + 1.3 + .4, 4.7, 7.5);
    }
    for (let u = 1; u < len - 3; u += 4) w += `<rect class="wn dim" data-f="0" x="${f2(u + .4)}" y="9" width="3.2" height="${f2(h - 9.8)}"/>`;
    return q + wins(w);
  };
  const wing = (id, x0, w) => add({ id, o: .3, fp: [x0, 1.5, x0 + w, 26], draw: K => K.box(x0, 1.5, Z0, w, 24.5, 13, 'gb', { S: wingF, N: wingF }) + K.box(x0, 1.2, Z0 + 13, w, 25.1, .7, 'st') + hip(K, x0 - 9, 1.5, x0 + w + 9, 26, Z0 + 13.7, Z0 + 17.4, 'sl') });
  wing('hbWW', 19, 39); wing('hbWE', 116, 33);
  // Eckpavillons (drei Geschosse): große Bogenfenster unten, Rundbogenpaare, oben Arkadenreihe, Eckquader, Fries, Brüstung mit Aufsätzen, Walmdach
  const pavF = (len, h) => {
    let q = band(len, [6.4, 13.4]) + hl(0, len, 2.1) + hl(0, len, 7.1) + hl(0, len, 7.5) + hl(0, len, 13.9) + hl(0, len, h - 1.6) + arcs(.3, len - .3, .3, .95, .4) + arcs(.4, len - .4, 2.4, 1.3, .48), w = '';
    q += `<rect class="st fr" x="0" y="0" width=".7" height="${f2(h)}"/><rect class="st fr" x="${f2(len - .7)}" y="0" width=".7" height="${f2(h)}"/>` + vl(1.6, 2.1, h) + vl(len - 1.6, 2.1, h);
    const n = Math.max(3, Math.round((len - 4) / 5)), st = (len - 4) / n;
    for (let i = 0; i < n; i++) { const u = 2 + st * (i + .5);
      for (let j = -1; j < 2; j++) w += winA(u + j * 1.35 - .5, 3.6, 1, 2.6, 3);
      w += winA(u - 1.5, 8.6, 1.25, 3.8, 2) + winA(u + .25, 8.6, 1.25, 3.8, 2);
      w += winA(u - 1.25, h - 7.2, 2.5, 5.4, 1); q += `<path class="dt" d="M${f2(u - 1.75)} ${f2(h - 1.8)}V${f2(h - 5.9)}A1.75 1.75 0 0 1 ${f2(u + 1.75)} ${f2(h - 5.9)}V${f2(h - 1.8)}"/>`; }
    return q + wins(w);
  };
  const pav = (id, x0) => add({ id, o: .35, fp: [x0, -1, x0 + 19, 28.5], draw: K => {
    const H0 = 22.4; let s = K.box(x0, -1, Z0, 19, 29.5, H0, 'gb', { S: pavF, E: pavF, W: pavF, N: pavF }) + K.box(x0 - .4, -1.4, Z0 + H0, 19.8, 30.3, .8, 'st');
    s += hip(K, x0 + .6, -.4, x0 + 18.4, 27.9, Z0 + H0 + .8, Z0 + H0 + 6, 'sl');
    [[x0 - .2, -1.2], [x0 + 17.8, -1.2], [x0 - .2, 27.3], [x0 + 17.8, 27.3]].forEach(([x, y]) => { s += K.box(x, y, Z0 + H0 + .8, 1.4, 1.4, 1.5, 'st'); });
    return s;
  } });
  pav('hbPW', 0); pav('hbPE', 149);
  // Portikus mit zwei Bögen vor dem südöstlichen Eckpavillon
  add({ id: 'hbPorch', o: .15, fp: [153, 28.5, 164, 33.5], parent: 'hbPE', side: 'S', draw: K => { const ar = n => (len, h) => { let w = ''; const st = len / n; for (let i = 0; i < n; i++) w += winA(st * (i + .5) - 1.5, 1.5, 3, h - 1.6, 0, ' dim'); return hl(0, len, .5) + hl(0, len, .9) + wins(w); };
    return K.box(153, 28.5, Z0, 11, 5, 8, 'gb', { S: ar(2), E: ar(1), W: ar(1) }) + K.box(152.7, 28.5, Z0 + 8, 11.6, 5.3, .5, 'st'); } });
  // Mittelbau: Natursteinsockel (4,4 m) + Backsteingeschosse bis 30 m über Gelände, flaches Dach
  add({ id: 'hbCenter', o: .4, fp: [58, -4, 116, 30], draw: K => {
    const AC = [13.4, 28, 42.6], GW = 3.9, BOT = 25.2, APEX = 14.6, SPR = APEX + GW;   // Wandkoordinaten: v nach unten ab Oberkante (z = 30)
    const plinth = (len, h) => {
      let q = hl(0, len, 1.1) + hl(0, len, 2.2) + hl(0, len, 3.3), w = '';
      AC.forEach(u => { w += winR(u - 3.2, .7, 6.4, h - .7, 0); });                           // drei Portale, abends hell
      return q + wins(w);
    };
    const front = (len, h) => {
      let q = band(len, [22.4, 23.0]) + `<path class="dt rb" d="M7 6.3H${f2(len - 7)}"/>` + hl(0, len, 11.3) + hl(0, len, 11.9) + hl(0, len, 10.5), w = '';
      // Eckrisalite: Sandstein-Eckstreifen und Lisenen, oben die Uhr
      q += `<rect class="st fr" x="0" y="0" width=".7" height="${f2(h)}"/><rect class="st fr" x="${f2(len - .7)}" y="0" width=".7" height="${f2(h)}"/>`;
      [1.5, 5.5, len - 5.5, len - 1.5].forEach(u => { q += vl(u, 7, h); });
      q += vl(7, 0, h) + vl(len - 7, 0, h);
      // drei große Bogenfenster mit Archivolten, Doppelsäulchen und Medaillons in den Zwickeln
      AC.forEach(u => {
        q += ring(u, SPR, GW + .15, GW + 1.5, BOT);
        q += `<path class="dt" d="M${f2(u - GW - 2.1)} ${f2(BOT)}V${f2(SPR)}A${f2(GW + 2.1)} ${f2(GW + 2.1)} 0 0 1 ${f2(u + GW + 2.1)} ${f2(SPR)}V${f2(BOT)}"/>`;
        [-1, 1].forEach(sg => { q += vl(u + sg * (GW + .5), SPR, BOT) + vl(u + sg * (GW + 1.0), SPR, BOT);
          q += `<circle class="dt" cx="${f2(u + sg * (GW + 1.5))}" cy="${f2(SPR - GW - 1.05)}" r=".8"/><path class="dt" d="M${f2(u + sg * (GW + 1.5) - .4)} ${f2(SPR - GW - 1.05)}l.4 -.45l.4 .45l-.4 .45Z"/>`; });
        w += bigArch(u, APEX, GW, BOT, 1);
        // Arkadengruppe darüber: fünf Bögen mit Säulchen
        for (let i = 0; i < 5; i++) { const x = u - 4.35 + i * 1.9 + .35; w += winA(x, 6.3, 1.1, 3.9, 2); if (i < 4) q += vl(x + 1.1 + .4, 7.4, 10.2); }
        q += hl(u - 4.9, u + 4.9, 5.7);
      });
      // Rundbogenfries mit kleinen Schlitzfenstern, darüber durchbrochene Brüstung und Gesims
      q += hl(0, len, 4.9) + hl(0, len, 2.1) + arcs(.4, len - .4, 2.5, 1.4, .5) + arcs(0, len, .2, .9, .4) + hl(0, len, .08);
      for (let u = 7.8; u < len - 7; u += 4.2) w += winA(u, 2.7, .6, 1.8, 3);
      return q + wins(w) + H.clockSVG(3.5, 7.4, 1.35) + H.clockSVG(len - 3.5, 7.4, 1.35);
    };
    const side = (len, h) => band(len, [5.5, 6.1]) + hl(0, len, 1.9) + arcs(0, len, .2, .9, .4) + wins([0, 1, 2, 3, 4, 5, 6].map(i => winA(4 + i * (len - 8) / 6 - .7, 6.5, 1.4, 5.5, 1)).join(''));
    let s = K.box(59, -4, Z0, 56, 34, 4.4, 'rs', { S: plinth }, false);
    s += K.box(59, -4, Z0 + 4.4, 56, 34, 25.6, 'gb', { S: front, E: side, W: side });
    s += K.box(58.6, -4.4, Z0 + 30, 56.8, 34.8, .8, 'st');                                    // Kranzgesims
    // Akroterien (Greifen) auf den Eckrisaliten
    [[59.2, 28.2], [66, 28.2], [106.4, 28.2], [113.2, 28.2], [59.2, -3.4], [113.2, -3.4]].forEach(([x, y]) => { s += K.box(x, y, Z0 + 30.8, 1.6, 1.2, 1.4, 'st') + K.box(x + .3, y + .2, Z0 + 32.2, 1.0, .8, .9, 'st'); });
    return s + hip(K, 60, -3, 114, 29, Z0 + 30.8, Z0 + 38.4, 'sl');
  } });
  // Vordächer aus grünem Glas: durchgehend vor dem Mittelbau (über den Portalen) und über den Ladenfronten der Flügel
  add({ id: 'hbCanopy', o: .1, fp: [19, 26, 149, 34], parent: 'hbCenter', side: 'S', draw: K =>
    K.box(19, 26, Z0 + 5.6, 39, 3.6, .5, 'gl') + K.box(116, 26, Z0 + 5.6, 33, 3.6, .5, 'gl') + K.box(61, 30, Z0 + 4.4, 52, 3.6, .5, 'gl') });
  // Ernst-August-Denkmal: Natursteinsockel (Fuß, Sockelkörper, Gesims, Inschriftfeld „Dem Landesvater sein treues Volk“, Platte) und Reiterfigur als Schattenriss nach dem Foto
  add({ id: 'hbStatue', o: .8, fp: [83, 52, 91, 61.5], obj: false, draw: K => {
    const lines = (len, h) => `<path class="dt" d="M${f2(len * .2)} ${f2(h * .32)}H${f2(len * .8)}M${f2(len * .4)} ${f2(h * .52)}H${f2(len * .6)}M${f2(len * .27)} ${f2(h * .72)}H${f2(len * .73)}"/>`
      + `<rect class="dt" x="${f2(len * .1)}" y="${f2(h * .12)}" width="${f2(len * .8)}" height="${f2(h * .76)}"/>`;
    const panel = (len, h) => `<rect class="dt" x="${f2(len * .2)}" y="${f2(h * .2)}" width="${f2(len * .6)}" height="${f2(h * .6)}"/><circle class="dt" cx="${f2(len / 2)}" cy="${f2(h / 2)}" r="${f2(Math.min(len, h) * .22)}"/>`;
    let s = K.box(83, 52.4, Z0, 5.2, 8.8, .5, 'rs')                                          // Fuß
      + K.box(83.4, 52.8, Z0 + .5, 4.4, 8.0, 2.6, 'rs', { E: (l, h) => hl(0, l, h * .5), S: (l, h) => hl(0, l, h * .5) })
      + K.box(83.2, 52.6, Z0 + 3.1, 4.8, 8.4, .6, 'rs')                                      // Gesims
      + K.box(83.6, 53.0, Z0 + 3.7, 4.0, 7.6, 2.8, 'rs', { E: lines, S: panel })             // Sockelkörper mit Inschrift (Ostseite = lange Seite zum Betrachter)
      + K.box(83.2, 52.6, Z0 + 6.5, 4.8, 8.4, .7, 'rs')                                      // Kranz
      + K.box(83.5, 52.9, Z0 + 7.2, 4.2, 7.8, .4, 'st');                                     // Deckplatte
    const Zt = Z0 + 7.6, k = .0112, T = ([x, y]) => [(x - 462) * k, (y - 803) * k];
    // Schattenriss (Foto-Umriss, Pixel → Meter): Pferd im Schritt, linkes Vorderbein gehoben, Reiter in Husarenuniform mit Tschako und Federbusch, Schweif nach hinten
    const OUT = [[462,437],[470,424],[486,382],[495,332],[498,306],[508,298],[520,308],[536,300],[560,291],[590,286],[608,298],[632,312],[652,322],[674,332],[686,352],
      [700,372],[708,332],[716,288],[722,262],[717,246],[719,233],[722,218],[725,200],[731,177],[728,160],[738,112],[760,68],[772,72],[776,112],[766,166],[790,172],[796,200],[793,228],
      [797,247],[826,270],[848,312],[858,360],[862,410],[860,438],[900,436],[930,436],[944,430],
      [975,424],[1018,436],[1046,478],[1070,538],[1100,608],[1123,672],[1096,654],[1068,596],[1036,540],[1004,500],[968,486],[954,520],[952,560],
      [972,610],[990,650],[993,720],[992,772],[997,794],[950,802],[958,780],[958,730],[950,690],[930,650],[912,628],
      [902,640],[880,676],[838,722],[808,744],[806,770],[812,800],[786,803],[784,770],[798,716],[824,676],[848,630],[846,606],
      [800,608],[740,610],[700,602],[668,600],[652,640],[646,700],[642,760],[648,797],[618,803],[620,770],[622,700],[626,640],[632,612],[614,606],
      [580,600],[548,606],[520,612],[500,626],[488,650],[500,690],[522,722],[540,742],[552,754],[526,760],[504,736],[484,700],[466,664],[464,636],[476,612],[510,590],[548,566],[552,530],[548,494],[528,478],[500,478],[486,470],[470,452]];
    // innere Linien (Patina): Zügel, Schabracke, Mantel, Säbel, Reiterbein, Schweifsträhne
    const DET = ['M690 388Q600 452 494 456', 'M800 452L842 522L884 604L838 572L768 540', 'M798 252Q842 320 858 440', 'M728 420L746 628', 'M736 470L652 506L668 608', 'M1018 440Q1060 520 1100 620'];
    const pt = ([x, y]) => T([x, y]).map(f2).join(' ');
    const dPath = d => d.replace(/([MLQ])([^MLQ]+)/g, (m, c, r) => { const n = r.trim().split(/[ ,]+/).map(Number), o = []; for (let i = 0; i < n.length; i += 2) o.push(pt([n[i], n[i + 1]])); return c + o.join(' '); });
    const fig = (x, cls, extra) => K.facing(1, 0) > 0 ? K.g(K.plane([x, 60.6, Zt], [0, -1, 0], [0, 0, -1]), `<path class="${cls}" d="M${OUT.map(pt).join('L')}Z"/>${extra || ''}`) : '';
    s += fig(85.25, 'iron sd');                                                              // Rückseite der Figur (Tiefe)
    s += fig(85.6, 'brz', `<path class="gz" d="${DET.map(dPath).join('')}"/>`);
    return s;
  } });
  return { mods: M, lc: [84, 13], z0: 0, top: [87, 13, 40], label: 'Hauptbahnhof', pin: [87, 13, 44], h: 39, len: 168 };
});


;/* ===== hcc.js ===== */
/* HCC / Stadthalle Hannover (Hannover Congress Centrum am Stadtpark, Kuppelsaal 1914) – Modul.
   Grundlage: OSM-Relation r17296064 (17 Gebäudeteile, building:part) in lokale Meter umgerechnet (ref/hcc/gen/gen-hcc.py, Teileliste TEILE.md)
   und Google-Earth-Kader ref/hcc/foto/. Lokal = Karten-Welt (x Ost, y Süd, gegen die Kartendrehung), Nullpunkt = Mitte des Ankerquadrats (meta.point).
   Aufbau: Ringbau (0–15 m, Dach als flacher Kegel) → Trommel (15–27 m) → grüne Kupferkuppel (27–39 m) → Laterne; davor südlich das Foyer mit
   Satteldach, östlich/nördlich Hallen und Konferenzflügel. Jeder Teil ist in konvexe Stücke zerlegt (Sortierung ohne Durchdringung); Dächer
   (Kegel, Sattel, Walm, Kuppel) entstehen aus dem Teilumriss. Fenster eines Wandstücks sind je Helligkeitsklasse EIN Pfad (leicht fürs Handy). */
(() => {
  const Z0 = 1;
  /*DATA*/const D = [[0,15.0,0,[-6.8,-19.6,-5.4,-18.8,6.6,-26.0,6.9,-40.9,4.1,-50.8],15],[0,15.0,0,[-30.0,-5.5,-22.2,-7.2,-12.1,-13.3,-11.2,-13.9,-6.8,-19.6,4.1,-50.8],15],[0,15.0,0,[-42.2,3.1,-29.9,-4.1,-30.0,-5.5],3],[0,15.0,0,[1.7,-55.4,-1.2,-59.7,-8.6,-66.8,-13.0,-69.6,-22.6,-73.4,-32.9,-74.6,-38.1,-74.2,-43.1,-73.1,-52.6,-69.0,-56.9,-66.1,-64.2,-58.7,-67.0,-54.3,-70.8,-44.8,-71.8,-39.7,-71.7,-29.4,-70.6,-24.4,-66.5,-14.9,-60.1,-6.9,-56.2,-3.5,-51.8,-0.7,-42.2,3.1,-30.0,-5.5,4.1,-50.8],5242879],[0,11.0,1,[-31.4,32.2,-5.5,16.8,-7.5,17.3],3],[0,11.0,1,[-32.6,18.6,-35.3,14.3,-40.3,17.3,-31.4,32.2],7],[0,11.0,1,[-12.2,16.5,-32.6,18.6,-31.4,32.2,-7.5,17.3],8],[0,11.0,1,[-11.5,10.4,-13.5,7.2,-32.6,18.6],3],[0,11.0,1,[27.4,-2.7,16.0,-10.3,-3.3,1.2,-1.4,4.3],6],[0,11.0,1,[27.4,-2.7,18.5,-17.6,13.4,-14.6,16.0,-10.3],7],[0,11.0,1,[27.4,-2.7,-1.4,4.3,-11.5,10.4],2],[0,11.0,1,[4.4,6.5,27.4,-2.7,-11.5,10.4,-32.6,18.6],0],[0,11.0,1,[3.0,11.1,1.6,12.5,27.4,-2.7],3],[0,11.0,1,[4.4,6.5,3.0,11.1,27.4,-2.7],1],[0,11.0,1,[-12.2,16.5,4.4,6.5,-32.6,18.6],1],[0,5.5,2,[-4.6,25.0,-7.7,18.2,-9.9,28.5,-8.0,29.5,-4.8,27.8],28],[0,5.5,2,[-27.2,39.1,-27.2,39.2,-26.6,40.2],3],[0,5.5,2,[-27.2,39.1,-26.6,40.2,-27.0,38.7],2],[0,5.5,2,[-31.4,32.2,-27.2,39.1,-27.0,38.7],1],[0,5.5,2,[-7.7,18.2,-31.4,32.2,-27.0,38.7,-9.9,28.5],5],[0,5.5,2,[27.4,-2.8,4.0,11.2,-0.9,16.2],3],[0,5.5,2,[41.7,-12.3,27.1,-3.2,27.4,-2.8],3],[0,5.5,2,[13.8,13.9,30.5,3.8,41.7,-12.3,27.4,-2.8,-0.9,16.2],1],[0,5.5,2,[48.5,2.3,49.9,1.4,41.7,-12.3],3],[0,5.5,2,[30.5,3.8,31.5,5.6,40.2,10.1,48.4,5.4,48.5,2.3,41.7,-12.3],15],[0,5.5,2,[8.1,17.4,13.5,16.5,13.8,13.9,-0.9,16.2,-7.7,18.2],10],[0,5.5,2,[8.1,17.4,10.3,18.6,13.5,16.5],3],[0,5.5,2,[-4.6,25.0,2.5,22.6,8.1,17.4,-7.7,18.2],3],[0,12.0,3,[-77.9,-77.6,-64.2,-58.7,-62.2,-60.7,-60.8,-62.6],6],[0,12.0,3,[-77.9,-77.6,-66.2,-55.7,-64.2,-58.7],3],[0,12.0,3,[-57.0,-66.1,-48.3,-95.7,-77.9,-77.6,-60.8,-62.6,-59.1,-64.0],26],[0,12.0,3,[-38.1,-74.2,-34.7,-74.5,-39.6,-82.9,-40.5,-82.3],7],[0,12.0,3,[-43.1,-73.1,-38.1,-74.2,-40.5,-82.3,-48.3,-95.7],5],[0,12.0,3,[-52.7,-69.1,-43.1,-73.1,-48.3,-95.7],1],[0,12.0,3,[-57.0,-66.1,-52.7,-69.1,-48.3,-95.7],1],[0,15.0,4,[2.7,-8.2,-5.9,-3.1,-3.4,1.1,15.9,-10.3],7],[0,15.0,4,[-2.2,-16.9,2.7,-8.2,15.9,-10.3,6.7,-26.0],5],[0,15.0,4,[6.7,-26.0,-5.4,-18.7,-2.2,-16.9],3],[0,10.0,5,[-40.2,17.6,-55.6,26.9,-44.2,45.9,-40.0,43.4],7],[0,10.0,5,[-38.5,46.0,-27.2,39.2,-40.2,17.6,-40.0,43.4],11],[0,3.8,6,[41.8,-12.3,50.0,1.4,59.1,-4.1,46.9,-24.7],7],[0,3.8,6,[26.6,-12.6,26.9,-3.5,41.8,-12.3,46.9,-24.7],10],[0,3.8,6,[26.6,-12.6,25.0,-15.3,21.2,-13.1,26.9,-3.5],7],[0,20.0,7,[-15.1,-10.7,-22.1,-7.2,-11.6,10.4,-1.5,4.3],7],[0,20.0,7,[-1.5,4.3,-12.0,-13.2,-15.1,-10.7],3],[0,7.0,8,[-23.3,-0.6,-16.1,2.9,-22.2,-7.1,-26.5,-5.9],14],[0,7.0,8,[-23.3,-0.6,-27.9,2.2,-24.4,7.9,-16.1,2.9],7],[0,13.0,9,[-7.5,17.3,-1.4,15.6,3.0,11.1,4.5,6.6,-12.2,16.4],31],[0,3.5,10,[-38.5,46.0,-40.1,43.5,-44.1,45.9,-40.9,51.3,-36.8,48.8],31],[3.8,6.0,11,[48.4,-16.2,41.8,-12.3,50.0,1.4,63.0,-6.4],7],[3.8,6.0,11,[49.2,-29.7,42.7,-25.8,48.4,-16.2,63.0,-6.4],11],[3.8,9.0,12,[48.3,-16.2,42.6,-25.8,21.2,-13.1,26.9,-3.5],15],[15.0,27.0,13,[-26.5,-5.9,-22.2,-7.2,-15.2,-10.7,-11.2,-13.9,-5.2,-22.1,-2.3,-31.8,-2.8,-41.9,-4.4,-46.7,-9.8,-55.3,-17.7,-61.5,-22.4,-63.6,-32.4,-65.2,-42.4,-63.3,-51.3,-58.3,-57.9,-50.7,-60.2,-46.1,-62.2,-36.2,-60.9,-26.2,-58.9,-21.5,-52.8,-13.5,-44.4,-7.9,-34.5,-5.5],4194303],[27.0,27.0,14,[-25.8,-12.1,-18.5,-15.5,-15.3,-18.1,-10.5,-24.7,-9.0,-28.5,-8.1,-36.5,-9.8,-44.4,-14.1,-51.2,-20.5,-56.2,-28.2,-58.8,-36.3,-58.7,-40.3,-57.6,-47.3,-53.6,-50.2,-50.8,-54.5,-43.9,-56.1,-35.9,-55.0,-27.9,-53.5,-24.2,-48.6,-17.8,-41.8,-13.3,-33.9,-11.4],2097151],[39.0,40.0,15,[-26.0,-32.3,-25.8,-38.1,-28.9,-41.5,-34.6,-41.9,-38.8,-37.9,-38.5,-32.2,-35.1,-29.0,-29.3,-29.1],255]], T = [[15.0,27.0,1,12.0,0,6.9,-40.9,6.6,-26.0,-5.4,-18.8,-6.8,-19.6,-11.2,-13.9,-12.1,-13.3,-22.2,-7.2,-30.0,-5.5,-29.9,-4.1,-42.2,3.1,-51.8,-0.7,-56.2,-3.5,-60.1,-6.9,-66.5,-14.9,-70.6,-24.4,-71.7,-29.4,-71.8,-39.7,-70.8,-44.8,-67.0,-54.3,-64.2,-58.7,-56.9,-66.1,-52.6,-69.0,-43.1,-73.1,-38.1,-74.2,-32.9,-74.6,-22.6,-73.4,-13.0,-69.6,-8.6,-66.8,-1.2,-59.7,1.7,-55.4,4.1,-50.8],[11.0,22.0,2,11.0,2,-5.5,16.8,-31.4,32.2,-40.3,17.3,-35.3,14.3,-32.6,18.6,-13.5,7.2,-11.5,10.4,-1.4,4.3,-3.3,1.2,16.0,-10.3,13.4,-14.6,18.5,-17.6,27.4,-2.7,1.6,12.5,3.0,11.1,4.4,6.5,-12.2,16.5,-7.5,17.3],[5.5,5.5,0,0,0,-8.0,29.5,-9.9,28.5,-27.0,38.7,-26.6,40.2,-27.2,39.2,-27.2,39.1,-31.4,32.2,-7.7,18.2,-0.9,16.2,4.0,11.2,27.4,-2.8,27.1,-3.2,41.7,-12.3,49.9,1.4,48.5,2.3,48.4,5.4,40.2,10.1,31.5,5.6,30.5,3.8,13.8,13.9,13.5,16.5,10.3,18.6,8.1,17.4,2.5,22.6,-4.6,25.0,-4.8,27.8],[12.0,23.0,2,11.0,1,-60.8,-62.6,-62.2,-60.7,-64.2,-58.7,-66.2,-55.7,-77.9,-77.6,-48.3,-95.7,-40.5,-82.3,-39.6,-82.9,-34.7,-74.5,-38.1,-74.2,-43.1,-73.1,-52.7,-69.1,-57.0,-66.1,-59.1,-64.0],[15.0,15.0,0,0,0,15.9,-10.3,-3.4,1.1,-5.9,-3.1,2.7,-8.2,-2.2,-16.9,-5.4,-18.7,6.7,-26.0],[10.0,10.0,0,0,0,-44.2,45.9,-55.6,26.9,-40.2,17.6,-27.2,39.2,-38.5,46.0,-40.0,43.4],[3.75,3.75,0,0,0,59.1,-4.1,50.0,1.4,41.8,-12.3,26.9,-3.5,21.2,-13.1,25.0,-15.3,26.6,-12.6,46.9,-24.7],[20.0,21.0,2,1.0,0,-11.6,10.4,-22.1,-7.2,-15.1,-10.7,-12.0,-13.2,-1.5,4.3],[7.0,7.0,0,0,0,-22.2,-7.1,-16.1,2.9,-24.4,7.9,-27.9,2.2,-23.3,-0.6,-26.5,-5.9],[13.0,13.0,0,0,0,4.5,6.6,3.0,11.1,-1.4,15.6,-7.5,17.3,-12.2,16.4],[3.5,3.5,0,0,0,-40.9,51.3,-44.1,45.9,-40.1,43.5,-38.5,46.0,-36.8,48.8],[6.0,12.0,3,6.0,0,50.0,1.4,41.8,-12.3,48.4,-16.2,42.7,-25.8,49.2,-29.7,63.0,-6.4],[9.0,12.0,2,3.0,0,21.2,-13.1,42.6,-25.8,48.3,-16.2,26.9,-3.5],[27.0,30.0,1,3.0,1,-44.4,-7.9,-52.8,-13.5,-58.9,-21.5,-60.9,-26.2,-62.2,-36.2,-60.2,-46.1,-57.9,-50.7,-51.3,-58.3,-42.4,-63.3,-32.4,-65.2,-22.4,-63.6,-17.7,-61.5,-9.8,-55.3,-4.4,-46.7,-2.8,-41.9,-2.3,-31.8,-5.2,-22.1,-11.2,-13.9,-15.2,-10.7,-22.2,-7.2,-26.5,-5.9,-34.5,-5.5],[27.0,39.0,4,12.0,1,-41.8,-13.3,-48.6,-17.8,-53.5,-24.2,-55.0,-27.9,-56.1,-35.9,-54.5,-43.9,-50.2,-50.8,-47.3,-53.6,-40.3,-57.6,-36.3,-58.7,-28.2,-58.8,-20.5,-56.2,-14.1,-51.2,-9.8,-44.4,-8.1,-36.5,-9.0,-28.5,-10.5,-24.7,-15.3,-18.1,-18.5,-15.5,-25.8,-12.1,-33.9,-11.4],[40.0,44.0,1,4.0,0,-35.1,-29.0,-38.5,-32.2,-38.8,-37.9,-34.6,-41.9,-28.9,-41.5,-25.8,-38.1,-26.0,-32.3,-29.3,-29.1]], IDS = ["w1490187483", "w526550619", "w37761436", "w37761426", "w526529263", "w37761428", "w1490187459", "w526583246", "w1490187480", "w1490187481", "w1490187479", "w526583245", "w37761434", "w526529261", "w526529262", "w526550620"];/*END*/
  ISO.landmark('hcc', H => {
    const { f2, rnd } = H;
    const P = D.map((d, n) => {
      const v = []; for (let i = 0; i < d[3].length; i += 2) v.push([d[3][i], d[3][i + 1]]);
      const cx = v.reduce((a, p) => a + p[0], 0) / v.length, cy = v.reduce((a, p) => a + p[1], 0) / v.length;
      return { n, z0: d[0], z1: d[1], part: d[2], v, m: d[4], cx, cy };
    });
    const ring = t => { const r = []; for (let i = 5; i < t.length; i += 2) r.push([t[i], t[i + 1]]); return r; };
    const PART = T.map(t => { const r = ring(t); return { zw: t[0], h: t[1], shape: t[2], rh: t[3], mc: t[4], r, minx: Math.min(...r.map(q => q[0])), maxx: Math.max(...r.map(q => q[0])), miny: Math.min(...r.map(q => q[1])), maxy: Math.max(...r.map(q => q[1])) }; });
    PART[3].shape = 5;   // Foyer (w37761426): First senkrecht zur Nordfassade, Giebel zur Platzseite
    const fp = [Math.min(...PART.map(p => p.minx)), Math.min(...PART.map(p => p.miny)), Math.max(...PART.map(p => p.maxx)), Math.max(...PART.map(p => p.maxy))];
    // Teil B steht auf Teil A (B beginnt dort, wo A endet, und beide Grundrisse überlappen) → alle Stücke von A vor allen Stücken von B
    const SP = {};   // "a>b": Teil a liegt unter Teil b
    const stackInit = () => {
      for (const A of P) for (const B of P) {
        if (A.part === B.part || SP[A.part + '>' + B.part]) continue;
        if (B.z0 >= PART[A.part].zw - 1e-6 && B.z0 > A.z0 + 1e-6 && sepSide(A.v, B.v, 1, 1) === 2) SP[A.part + '>' + B.part] = 1;
      }
    };
    const stack = (A, B) => SP[A.part + '>' + B.part] ? 1 : SP[B.part + '>' + A.part] ? -1 : 0;

    /* ---------- Sortierung: konvexe Stücke, trennende Gerade → was näher am Betrachter liegt, kommt später ---------- */
    function sepSide(A, B, vx, vy) {            // -1: A vor B zeichnen, 1: B vor A, 0: keine trennende Gerade / egal
      const test = (X, Y) => {
        for (let i = 0; i < X.length; i++) {
          const a = X[i], b = X[(i + 1) % X.length], nx = a[1] - b[1], ny = b[0] - a[0];   // Außennormale wie K.wall: (−dy, dx)
          const ref = nx * a[0] + ny * a[1];
          if (Y.every(q => nx * q[0] + ny * q[1] >= ref - 1e-6)) return [nx, ny];             // Y liegt ganz außerhalb von X
        }
        return null;
      };
      let n = test(A, B);
      if (n) return (n[0] * vx + n[1] * vy) > 1e-6 ? -1 : (n[0] * vx + n[1] * vy) < -1e-6 ? 1 : 0;   // B hinter A-Kante … s.u.
      n = test(B, A);
      if (n) return (n[0] * vx + n[1] * vy) > 1e-6 ? 1 : (n[0] * vx + n[1] * vy) < -1e-6 ? -1 : 0;
      return 2;                                   // überlappend
    }
    stackInit();
    const order = K => {
      const [vx, vy] = K.view, n = P.length, before = Array.from({ length: n }, () => new Set()), indeg = new Array(n).fill(0), sBefore = Array.from({ length: n }, () => new Set()), sIndeg = new Array(n).fill(0);
      const dep = p => p.cx * vx + p.cy * vy;
      const add = (a, b) => { if (!before[a].has(b)) { before[a].add(b); indeg[b]++; } };
      for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
        const A = P[i], B = P[j];
        if (A.part !== B.part) { const r = stack(A, B); if (r) { const [a, b] = r > 0 ? [i, j] : [j, i]; add(a, b); if (!sBefore[a].has(b)) { sBefore[a].add(b); sIndeg[b]++; } continue; } }
        if (A.z1 <= B.z0 + 1e-6 && A.z0 < B.z0) { // B steht auf A (oder höher): erst A – gilt nur, wenn sich die Grundrisse berühren
          const s = sepSide(A.v, B.v, vx, vy); if (s === 2) { add(i, j); continue; }
        }
        if (B.z1 <= A.z0 + 1e-6 && B.z0 < A.z0) { const s = sepSide(A.v, B.v, vx, vy); if (s === 2) { add(j, i); continue; } }
        const s = sepSide(A.v, B.v, vx, vy);
        if (s === -1) add(i, j); else if (s === 1) add(j, i);
        else if (s === 2) { const da = dep(A), db = dep(B); if (da < db) add(i, j); else if (db < da) add(j, i); }
      }
      const out = [], ready = [];
      for (let i = 0; i < n; i++) if (!indeg[i]) ready.push(i);
      const done = new Set();
      while (out.length < n) {
        if (!ready.length) {                       // Zyklus: das am weitesten hinten liegende Stück zuerst
          let best = -1; for (let i = 0; i < n; i++) if (!done.has(i) && sIndeg[i] <= 0 && (best < 0 || dep(P[i]) < dep(P[best]))) best = i;
          indeg[best] = 0; ready.push(best);
        }
        ready.sort((a, b) => dep(P[a]) - dep(P[b]));
        const i = ready.shift(); if (done.has(i)) continue; done.add(i); out.push(i); sBefore[i].forEach(j => sIndeg[j]--);
        before[i].forEach(j => { if (!done.has(j) && --indeg[j] <= 0 && !ready.includes(j)) ready.push(j); });
      }
      return out.map(i => P[i]);
    };


    /* ---------- Fassaden (Wandkoordinaten: u nach rechts, v nach unten ab Oberkante) ---------- */
    const rect = (x, y, w, h) => `M${f2(x)} ${f2(y)}h${f2(w)}v${f2(h)}h${f2(-w)}z`;
    function windows(len, h, o) {
      const { fh, bay, ww, wh, sill, mx } = o, acc = {}, rows = Math.floor((h - (o.top || mx)) / fh);
      if (rows < 1 || len < ww + 2 * mx) return '';
      const nb = Math.max(1, Math.floor((len - 2 * mx + (bay - ww)) / bay)), off = (len - (nb * bay - (bay - ww))) / 2;
      for (let r = 0; r < rows; r++) {
        const yb = h - r * fh - sill, f = Math.min(4, 1 + Math.floor(4 * r / rows));
        if (yb - wh < .3) continue;
        for (let b = 0; b < nb; b++) {
          const q = rnd(), c = q < o.pOff ? ' off' : q < o.pOff + o.pDim ? ' dim' : q < o.pOff + o.pDim + o.pHi ? ' hi' : '';
          const key = f + c; (acc[key] = acc[key] || []).push(rect(off + b * bay, yb - wh, ww, wh));
        }
      }
      return Object.entries(acc).map(([k, v]) => { const [f, ...c] = k.split(' '); return `<path class="wn${c.length ? ' ' + c.join(' ') : ''}" data-f="${f}" d="${v.join('')}"/>`; }).join('');
    }
    const vlines = (len, h, step) => { let d = ''; for (let u = step / 2; u < len; u += step) d += `M${f2(u)} 0V${f2(h)}`; return `<path class="dt" d="${d}"/>`; };
    const hlines = (len, ys) => ys.length ? `<path class="dt" d="${ys.map(y => `M0 ${f2(y)}H${f2(len)}`).join('')}"/>` : '';
    const LIT = { pOff: .40, pDim: .22, pHi: .08 };
    const HALL = { fh: 4.4, bay: 4.2, ww: 2.2, wh: 2.6, sill: 1.1, mx: 1.4, ...LIT };
    const RING = { fh: 7.6, bay: 4.4, ww: 2.0, wh: 4.6, sill: 1.5, mx: 1.4, ...LIT };
    const DRUM = { fh: 12, bay: 3.4, ww: 1.5, wh: 7.5, sill: 2.4, mx: 1.0, ...LIT };
    const FOY = { fh: 5.4, bay: 3.6, ww: 2.0, wh: 3.6, sill: 1.2, mx: 1.4, ...LIT };
    /* Foyer-Hauptfassade (Nordseite zum Theodor-Heuss-Platz, v_09/v_10/hcc-nacht): zwei Fensterreihen zwischen Lisenen, in der Mitte Säulenportikus
       mit Balkon. Wandkoordinaten u (L→R, Mitte = len/2), v nach unten ab Traufe. Anstrahlung abends violett (Nachtfoto), Eingang warm. */
    const foyerFront = (len, h) => {
      const c = len / 2, acc = {}, put = (k, r) => (acc[k] = acc[k] || []).push(r);
      const win = (u, y, w, hh, f) => { const q = rnd(), k = q < .1 ? 'off' : q < .3 ? 'dim' : q < .42 ? 'hi' : ''; put(f + ' ' + k, rect(u - w / 2, y, w, hh)); };
      [-13.6, -9.0, 9.0, 13.6].forEach((o, i) => { win(c + o, 1.5, 1.6, 3.9, 3); win(c + o, 6.8, 1.6, 4.2, 2); });
      [-3.6, 0, 3.6].forEach(o => win(c + o, 1.5, 1.7, 3.6, 4));              // Obergeschoss über dem Balkon
      let s = '', dt = '';
      [-15.9, -11.3, -6.7, 6.7, 11.3, 15.9].forEach(o => { dt += `M${f2(c + o)} 0V${f2(h)}`; });                    // Lisenen
      dt += `M0 1H${f2(len)}M0 5.9H${f2(len)}`;                                                                         // Gesims, Geschossband
      s += `<path class="dt" d="${dt}"/>`;
      s += `<path class="brz" d="${rect(c - 5.9, 6.5, 11.8, h - 6.5)}"/>`;                                           // Portikus: dunkle Tiefe
      const doors = [-3.8, 0, 3.8].map(o => rect(c + o - 1.2, 7.6, 2.4, h - 7.6)).join('');
      s += `<path class="wn hi" d="${doors}"/>`;                                                                       // warm beleuchteter Eingang
      s += Object.entries(acc).map(([k, v]) => { const [f, c2] = k.split(' '); return `<path class="wn${c2 ? ' ' + c2 : ''}" data-f="${f}" d="${v.join('')}"/>`; }).join('');
      s += `<path class="wn dim" d="${[-5.6, -1.9, 1.9, 5.6].map(o => rect(c + o - .5, 6.5, 1, h - 6.5)).join('')}"/>`;   // Säulen
      s += `<path class="brz" d="${rect(c - 6.4, 5.3, 12.8, 1.2)}"/>` + `<path class="dt" d="${Array.from({ length: 17 }, (_, i) => `M${f2(c - 6.2 + i * .775)} 5.3v1.2`).join('')}"/>`;   // Balkon mit Geländer
      s += [0, 1].map(() => `<rect class="wsl" fill="#7F5BE6" opacity="0" y="${f2(h * .08)}" width="${f2(len)}" height="${f2(h * .92)}"/>`).join('');
      return s;
    };
    function deco(p, a, b) {
      const pt = p.part, id = IDS[pt];
      return (len, h) => {
        if (len < 2.5 || h < 1) return '';
        if (id === 'w37761426' && len > 30 && b[0] < a[0] && Math.abs(b[1] - a[1]) < len * .7) return foyerFront(len, h);
        if (id === 'w526529261') return windows(len, h, DRUM) + vlines(len, h, 3.4);        // Trommel: Pilaster und hohe Fenster
        if (id === 'w1490187483') return windows(len, h, RING) + hlines(len, [h * .5]);      // Ringbau
        if (id === 'w37761426' || id === 'w526550619') return windows(len, h, FOY) + hlines(len, [h - 5.4]);
        if (h < 4) return hlines(len, [h - 1]);
        return windows(len, h, HALL) + hlines(len, h > 9 ? [h - 4.4] : []);
      };
    }

    /* ---------- Dächer ---------- */
    const MATS = ['sl', 'cu', 'rs'];
    function roof(K, q) {
      const { zw, h, shape, rh, mc, r } = q, z = Z0 + zw, zt = Z0 + h, mat = MATS[mc];
      const cx = r.reduce((a, p) => a + p[0], 0) / r.length, cy = r.reduce((a, p) => a + p[1], 0) / r.length;
      if (shape === 0) return K.poly(r.map(p => [p[0], p[1], zt]), 'pl tp');
      if (shape === 1) { let s = ''; for (let i = 0; i < r.length; i++) { const a = r[i], b = r[(i + 1) % r.length]; s += K.face([[a[0], a[1], z], [b[0], b[1], z], [cx, cy, zt]], mat); } return s; }
      if (shape === 4) {
        let R = 0; r.forEach(p => R += Math.hypot(p[0] - cx, p[1] - cy)); R /= r.length;
        const N = 28, KS = 6, pt = (k, i) => { const ph = k / KS * Math.PI / 2, a = i / N * 2 * Math.PI; return [cx + R * Math.cos(ph) * Math.cos(a), cy + R * Math.cos(ph) * Math.sin(a), z + rh * Math.sin(ph)]; };
        let s = '';
        for (let i = 0; i < N; i++) {       // ein Streifen je Rippe (Meridian): wenig Pfade, Rippenoptik wie beim Original
          const L = [], R2 = [];
          for (let k = 0; k <= KS; k++) { L.push(pt(k, i)); R2.push(pt(k, i + 1)); }
          s += K.face([...L, ...R2.slice(0, KS).reverse()], mat);
        }
        return s;
      }
      if (shape === 5) return gableRoof(K, q);
      // Sattel-/Walmdach auf dem Hüllrechteck (längste Kante bestimmt die Firstrichtung)
      let bi = 0, bl = 0; r.forEach((p, i) => { const n = r[(i + 1) % r.length], l = Math.hypot(n[0] - p[0], n[1] - p[1]); if (l > bl) { bl = l; bi = i; } });
      const e0 = r[bi], e1 = r[(bi + 1) % r.length], ux = (e1[0] - e0[0]) / bl, uy = (e1[1] - e0[1]) / bl, vx = -uy, vy = ux;
      let u0 = 1e9, u1 = -1e9, v0 = 1e9, v1 = -1e9;
      r.forEach(p => { const u = (p[0] - e0[0]) * ux + (p[1] - e0[1]) * uy, v = (p[0] - e0[0]) * vx + (p[1] - e0[1]) * vy; u0 = Math.min(u0, u); u1 = Math.max(u1, u); v0 = Math.min(v0, v); v1 = Math.max(v1, v); });
      const W = (u, v, zz) => [e0[0] + u * ux + v * vx, e0[1] + u * uy + v * vy, zz], vm = (v0 + v1) / 2, hw = (v1 - v0) / 2;
      const hip = shape === 3 && (u1 - u0) > 2 * hw ? hw : 0;
      const A = W(u0, v0, z), B = W(u1, v0, z), C = W(u1, v1, z), Dd = W(u0, v1, z), R0 = W(u0 + hip, vm, zt), R1 = W(u1 - hip, vm, zt);
      let s = K.face([A, B, R1, R0], mat) + K.face([C, Dd, R0, R1], mat);
      s += hip ? K.face([B, C, R1], mat) + K.face([Dd, A, R0], mat) : K.face([B, C, R1], 'pl') + K.face([Dd, A, R0], 'pl');
      return s;
    }

    // Satteldach quer: First senkrecht zur längsten Kante (Fassade), Giebel mit Relief-Medaillon zur Fassadenseite
    function gableRoof(K, q) {
      const { zw, h, mc, r } = q, z = Z0 + zw, zt = Z0 + h, mat = MATS[mc];
      let bi = 0, bl = 0; r.forEach((p, i) => { const n = r[(i + 1) % r.length], l = Math.hypot(n[0] - p[0], n[1] - p[1]); if (l > bl) { bl = l; bi = i; } });
      const e0 = r[bi], e1 = r[(bi + 1) % r.length], ux = (e1[0] - e0[0]) / bl, uy = (e1[1] - e0[1]) / bl, vx = -uy, vy = ux;
      let u0 = 1e9, u1 = -1e9, v0 = 1e9, v1 = -1e9;
      r.forEach(p => { const u = (p[0] - e0[0]) * ux + (p[1] - e0[1]) * uy, v = (p[0] - e0[0]) * vx + (p[1] - e0[1]) * vy; u0 = Math.min(u0, u); u1 = Math.max(u1, u); v0 = Math.min(v0, v); v1 = Math.max(v1, v); });
      const W = (u, v, zz) => [e0[0] + u * ux + v * vx, e0[1] + u * uy + v * vy, zz], um = (u0 + u1) / 2;
      const A = W(u0, v0, z), B = W(u1, v0, z), C = W(u1, v1, z), Dd = W(u0, v1, z), R0 = W(um, v0, zt), R1 = W(um, v1, zt);
      let s = K.face([A, Dd, R1, R0], mat) + K.face([B, C, R1, R0], mat) + K.face([A, B, R0], 'pl') + K.face([Dd, C, R1], 'pl');
      const zc = z + (zt - z) * .34, rr = 2.7, ring = Array.from({ length: 20 }, (_, i) => W(um + rr * Math.cos(i * Math.PI / 10), v0, zc + rr * 1.15 * Math.sin(i * Math.PI / 10)));
      s += K.poly(ring, 'wn dim') + K.poly([A, R0, B], 'dt') + K.poly([W(u0 + 1.6, v0, z + .6), W(u1 - 1.6, v0, z + .6)], 'dt');
      return s;
    }

    /* ---------- Zeichnen ---------- */
    const draw = K => {
      let s = '';
      const left = PART.map(() => 0); P.forEach(p => left[p.part]++);
      order(K).forEach(p => {
        if (p.z1 - p.z0 > .05) for (let i = 0; i < p.v.length; i++) if (p.m >> i & 1) s += K.wall(p.v[i], p.v[(i + 1) % p.v.length], Z0 + p.z0, Z0 + p.z1, 'pl', deco(p, p.v[i], p.v[(i + 1) % p.v.length]));
        if (--left[p.part] === 0) s += roof(K, PART[p.part]);
      });
      return s;
    };
    const M = [{ id: 'hcc', fp, draw }];
    return { mods: M, lc: [0, 0], z0: 0, top: [-32, -35, Z0 + 44], pin: [-32, -35, Z0 + 46], label: 'HCC', h: 44, len: 140 };
  });
})();


;/* ===== heinzvonheidenarena.js ===== */
/* Heinz von Heiden Arena (Stadion Hannover 96, früher HDI-Arena / Niedersachsenstadion) – Modul. Lokal: x = lange Achse (≈ Nord), y = quer (≈ Ost), z Höhe, Gelände z = 1.
   Grundriss und Kronenöffnung stammen aus dem OSM-Umriss (relation 92928, äußerer und innerer Ring, in die Hauptachse gedreht: tools-Rechnung in ref/heinzvonheidenarena/README.md),
   die zehn Treppentürme aus den kleinen OSM-Teilen (building=stadium). Höhen, Ringaufteilung des Daches, Ränge und Fassade nach den Google-Earth-Kadern in ref/heinzvonheidenarena/foto/.
   Alles selbst gezeichnet, nichts kopiert. face (meta): lokale +x-Achse zeigt auf ihre echte Richtung, damit der Umriss auf der Karte genau liegt. */
ISO.landmark('heinzvonheidenarena', H => {
  const { f2, vari, wins } = H;
  const Z0 = 1, M = [], add = m => (M.push(m), m);
  const W = 233.5, D = 203.6, C0 = [116.8, 116.4];
  // Höhen über Gelände (m): Fassade, Dachrand, Dach in der Mitte des Ringes, Dach am Rand der Öffnung, Kabelring
  const HW = 12, ZE = 14, ZM = 21, ZI = 29, ZR = 34;
  const clean = p => p.filter((q, i) => { const n = p[(i + 1) % p.length]; return Math.hypot(n[0] - q[0], n[1] - q[1]) > .05; });   // doppelte Punkte (geschlossene Ringe) entfernen
  const OUT = clean([[82.0,2.7],[73.4,4.9],[68.5,6.3],[63.5,7.7],[55.2,10.7],[50.1,12.8],[37.1,19.0],[18.5,33.3],[14.9,37.7],[6.9,49.6],[2.9,59.0],[0.0,67.6],[5.5,69.4],[7.3,70.0],[3.6,84.8],[2.1,104.7],[3.9,124.4],[8.8,143.7],[16.7,161.9],[25.2,172.8],[29.5,178.3],[47.3,190.4],[67.1,197.2],[87.6,201.5],[108.5,203.6],[129.4,203.3],[150.2,200.6],[161.5,197.9],[170.5,195.7],[190.2,188.3],[196.2,184.0],[207.5,175.8],[212.1,169.6],[219.9,159.0],[227.1,140.5],[231.5,121.0],[232.6,101.4],[230.8,84.7],[230.5,81.6],[226.4,66.9],[228.3,66.3],[233.5,64.4],[230.3,55.3],[226.2,46.4],[224.7,43.9],[220.2,37.8],[212.9,29.3],[207.0,23.8],[203.7,21.5],[196.9,17.6],[192.3,15.4],[180.6,10.4],[174.7,8.2],[171.9,7.3],[159.7,4.1],[152.0,2.3],[135.9,0.0],[122.2,-0.3],[105.1,0.0],[82.0,2.7]]);   // äußerer Ring (Dachkante/Fassade)
  const INN = clean([[98.2,68.1],[110.2,67.3],[123.5,67.1],[135.5,67.6],[147.2,69.1],[158.5,71.8],[166.9,75.8],[173.9,81.6],[179.1,89.2],[182.9,97.9],[185.2,108.3],[185.5,119.1],[183.7,130.2],[179.7,140.8],[173.2,149.6],[164.5,156.3],[148.7,161.6],[140.2,162.8],[126.1,164.1],[110.5,164.3],[96.4,163.4],[82.9,161.2],[71.8,157.6],[62.9,151.2],[56.2,142.5],[51.9,132.1],[49.1,122.8],[49.8,110.2],[51.8,99.8],[55.3,90.9],[60.3,83.2],[67.0,77.2],[75.5,72.8],[86.3,69.9],[98.2,68.1]]);   // Öffnung des Daches
  const TW = [[[69.8,3.0],[56.3,7.2],[57.6,11.5],[71.1,7.3]],[[161.9,1.6],[160.7,6.0],[174.3,9.7],[175.5,5.4]],[[220.2,33.2],[216.5,35.9],[224.8,47.4],[228.5,44.7]],[[192.5,12.4],[190.4,16.4],[202.8,23.0],[205.0,18.9]],[[39.6,14.5],[27.3,21.5],[29.5,25.5],[41.8,18.5]],[[227.7,89.3],[228.7,98.3],[235.2,97.6],[234.2,88.7]],[[222.7,142.5],[218.2,154.5],[224.0,156.9],[228.7,144.9]],[[12.5,36.2],[4.6,47.9],[8.3,50.5],[16.3,38.7]],[[50.6,190.4],[48.6,196.6],[62.4,201.3],[64.5,195.1],[53.3,191.4]],[[166.4,-5.4],[165.3,-1.9],[169.4,-0.6],[169.6,-1.3],[179.9,2.0],[181.0,-1.6],[170.7,-4.9],[170.5,-4.1]]];     // Treppentürme
  const area = p => p.reduce((s, a, i) => { const b = p[(i + 1) % p.length]; return s + a[0] * b[1] - b[0] * a[1]; }, 0);
  const outward = p => area(p) < 0 ? p : p.slice().reverse();    // Orientierung der Wandnormalen (siehe K.wall)
  const OUTW = outward(clean(OUT));
  // Strahl vom Mittelpunkt: Abstand zum Rand eines Polygons (größter Schnitt)
  const rayD = (poly, a) => {
    const dx = Math.cos(a), dy = Math.sin(a); let best = 0;
    for (let i = 0; i < poly.length; i++) {
      const p = poly[i], q = poly[(i + 1) % poly.length], ex = q[0] - p[0], ey = q[1] - p[1];
      const den = dx * ey - dy * ex; if (Math.abs(den) < 1e-9) continue;
      const t = ((p[0] - C0[0]) * ey - (p[1] - C0[1]) * ex) / den, u = ((p[0] - C0[0]) * dy - (p[1] - C0[1]) * dx) / den;
      if (t > 0 && u >= -1e-6 && u <= 1 + 1e-6 && t > best) best = t;
    }
    return best;
  };
  // Spielfeld mit Auslauf: Rechteck 110 x 75 m mit gerundeten Ecken
  const RRA = 55, RRB = 37.5, RRR = 10;
  const PR = (() => {
    const pts = [];
    const cs = [[RRA - RRR, RRB - RRR, 0], [-RRA + RRR, RRB - RRR, 90], [-RRA + RRR, -RRB + RRR, 180], [RRA - RRR, -RRB + RRR, 270]];
    cs.forEach(([cx, cy, a0]) => { for (let j = 0; j <= 6; j++) { const a = (a0 + 90 * j / 6) * Math.PI / 180; pts.push([C0[0] + cx + RRR * Math.cos(a), C0[1] + cy + RRR * Math.sin(a)]); } });
    return pts;
  })();
  // Winkel: alle Eckpunkte des Außenrings plus ein gleichmäßiges Raster (Sektoren des Daches und der Ränge)
  const ANG = (() => {
    const s = new Set();
    OUTW.forEach(p => s.add(+Math.atan2(p[1] - C0[1], p[0] - C0[0]).toFixed(5)));
    for (let a = -180; a < 180; a += 6) s.add(+(a * Math.PI / 180).toFixed(5));
    return [...s].sort((a, b) => a - b);
  })();
  const N = ANG.length;
  const ray = a => { const dx = Math.cos(a), dy = Math.sin(a), at = t => [C0[0] + dx * t, C0[1] + dy * t]; return { a, dx, dy, at, O: at(rayD(OUT, a)), I: at(rayD(INN, a)), P: at(rayD(PR, a)) }; };
  const R = ANG.map(ray);
  const BR = Array.from({ length: 72 }, (_, i) => ray((i * 5 - 180) * Math.PI / 180));   // Ränge: alle 5°
  const lerp2 = (p, q, t) => [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t];
  const pz = (p, z) => [p[0], p[1], Z0 + z];
  // Profil der Ränge: Abstand s vom Spielfeldrand (m, entlang des Strahls) → Höhe
  const PROF = [[0, 2], [9, 9], [11.5, 12.5], [32, 24]];
  const ZMID = .5;   // Anteil des grauen Außenrings an der Dachbreite

  /* ---------- Teile ---------- */
  // Spielfeld, Auslauf, Mähstreifen, Linien
  const pitch = K => {
    let s = K.poly(PR.map(p => pz(p, .3)), 'gl tp');
    const x0 = C0[0] - 52.5, x1 = C0[0] + 52.5, y0 = C0[1] - 34, y1 = C0[1] + 34, n = 14;
    for (let i = 0; i < n; i++) if (i % 2 === 0) { const a = x0 + (x1 - x0) * i / n, b = x0 + (x1 - x0) * (i + 1) / n; s += K.poly([[a, y0, Z0 + .4], [b, y0, Z0 + .4], [b, y1, Z0 + .4], [a, y1, Z0 + .4]], 'cu tp'); }
    const L = (a, b) => `M${K.P(a[0], a[1], Z0 + .5).map(f2).join(' ')}L${K.P(b[0], b[1], Z0 + .5).map(f2).join(' ')}`;
    let d = L([x0, y0], [x1, y0]) + L([x1, y0], [x1, y1]) + L([x1, y1], [x0, y1]) + L([x0, y1], [x0, y0]) + L([C0[0], y0], [C0[0], y1]);
    [[x0, 1], [x1, -1]].forEach(([xe, sg]) => { const x2 = xe + sg * 16.5, x3 = xe + sg * 5.5, ya = C0[1] - 20.2, yb = C0[1] + 20.2, yc = C0[1] - 9.2, yd = C0[1] + 9.2;
      d += L([xe, ya], [x2, ya]) + L([x2, ya], [x2, yb]) + L([x2, yb], [xe, yb]) + L([xe, yc], [x3, yc]) + L([x3, yc], [x3, yd]) + L([x3, yd], [xe, yd]); });
    let c = ''; for (let j = 0; j <= 36; j++) { const a = j / 36 * 2 * Math.PI, p = K.P(C0[0] + 9.15 * Math.cos(a), C0[1] + 9.15 * Math.sin(a), Z0 + .5); c += (j ? 'L' : 'M') + p.map(f2).join(' '); }
    // Flutlicht auf dem Rasen
    s += `<path class="spot" fill-opacity=".13" d="${K.path(PR.map(p => pz(p, .5)))}Z"/>`;
    return s + `<path class="dt" d="${d}${c}"/>`;
  };
  // Zuschauerränge: unterer Rang, Fassade/Logen, oberer Rang; Sektoren entlang der Strahlen
  const profPts = (r, k) => PROF.map(([s, z]) => [r.P[0] + r.dx * s, r.P[1] + r.dy * s, Z0 + z]);
  const bowl = K => {
    let s = '';
    for (let i = 0; i < BR.length; i++) {
      const r0 = BR[i], r1 = BR[(i + 1) % BR.length], p0 = profPts(r0), p1 = profPts(r1), mx = (r0.P[0] + r1.P[0]) / 2, my = (r0.P[1] + r1.P[1]) / 2;
      const red = my > C0[1] + 20 && mx > 55 && mx < 180;      // rote Sitze: unterer Rang der Osttribüne
      for (let k = 0; k < PROF.length - 1; k++) {
        const q = [p0[k], p1[k], p1[k + 1], p0[k + 1]];
        const mat = k === 1 ? 'pl' : (k === 0 && red ? 'tl' : 'glb');
        let extra = '';
        if (k !== 1) {
          const n = k === 0 ? 3 : 5; let d = '';
          for (let j = 1; j <= n; j++) { const t = j / (n + 1), a = [p0[k][0] + (p0[k + 1][0] - p0[k][0]) * t, p0[k][1] + (p0[k + 1][1] - p0[k][1]) * t, p0[k][2] + (p0[k + 1][2] - p0[k][2]) * t], b = [p1[k][0] + (p1[k + 1][0] - p1[k][0]) * t, p1[k][1] + (p1[k + 1][1] - p1[k][1]) * t, p1[k][2] + (p1[k + 1][2] - p1[k][2]) * t]; d += `M${K.P(...a).map(f2).join(' ')}L${K.P(...b).map(f2).join(' ')}`; }
          if (i % 3 === 0) d += `M${K.P(...p0[k]).map(f2).join(' ')}L${K.P(...p0[k + 1]).map(f2).join(' ')}`;
          extra = `<path class="dt" d="${d}"/>`;
        }
        s += K.face(q, mat, extra);
      }
    }
    // Schriftzug HEINZ VON HEIDEN: helle Sitze im unteren Rang der Westtribüne (v_07/v_08), direkt unter dem Dachrand; vom Spielfeld aus nach Westen gelesen: Süd → Nord = +x
    // (der obere Rang liegt für eine Kamera im Osten hinter dem Dachrand, sichtbar ist nur der untere Streifen)
    const sw = 1.6, sl = (PROF[1][1] - PROF[0][1]) / (PROF[1][0] - PROF[0][0]), zw = PROF[0][1] + sw * sl, yw = C0[1] - RRB - sw, k = Math.hypot(1, sl);
    if (K.facing(0, sl / k, 1 / k) > 0) s += wins(`<text class="wn" data-f="3" transform="${K.plane([C0[0] - 41, yw, Z0 + zw], [1, 0, 0], [0, 1 / k, -sl / k])}" font-family="sans-serif" font-weight="700" font-size="8" textLength="82" lengthAdjust="spacingAndGlyphs">HEINZ VON HEIDEN</text>`);
    return s;
  };
  add({ id: 'bowl', fp: [0, 0, W, D], draw: K => pitch(K) + bowl(K) });

  /* Fassade, Türme, Kabelring, Dach */
  const wallDeco = i => (len, h) => {
    // Wandkoordinaten: x entlang, y nach unten ab Oberkante (h = Wandhöhe); drei Fensterbänder auf dem Betonsockel
    let s = hl0(len, h - 3.8) + hl0(len, 1.2), w = '';
    [[4.4, 2.9, 1], [7.9, 2.9, 2]].forEach(([zb, hh, f]) => {
      const y = h - zb - hh; let u = .35;
      while (u < len - .6) { const ww = Math.min(len - u - .35, 2.2); if (ww > .7) w += `<rect class="wn${vari()}" data-f="${f}" x="${f2(u)}" y="${f2(y)}" width="${f2(ww)}" height="${f2(hh)}"/>`; u += ww + .3; }
    });
    return s + wins(w);
  };
  const hl0 = (len, y) => `<path class="dt" d="M0 ${f2(y)}H${f2(len)}"/>`;
  const faceTo = (K, q, mat, tx, ty) => {   // senkrechte Fläche, Normale soll zur Richtung (tx, ty) zeigen
    let nx = 0, ny = 0; for (let i = 0; i < q.length; i++) { const a = q[i], b = q[(i + 1) % q.length]; nx += (a[1] - b[1]) * (a[2] + b[2]); ny += (a[2] - b[2]) * (a[0] + b[0]); }
    return K.face(nx * tx + ny * ty >= 0 ? q : q.slice().reverse(), mat);
  };
  const prism = (K, pts, z0, z1, mat, deco) => { const p = outward(clean(pts)); let s = ''; for (let i = 0; i < p.length; i++) { const a = p[i], b = p[(i + 1) % p.length]; s += K.wall(a, b, Z0 + z0, Z0 + z1, mat, deco); } return s + K.poly(p.map(q => [q[0], q[1], Z0 + z1]), mat + ' tp'); };
  const towerDeco = (len, h) => `${hl0(len, 1)}` + (len > 3 ? wins(`<rect class="wn${vari()}" data-f="2" x="${f2(len * .36)}" y="2.2" width="${f2(len * .28)}" height="${f2(h - 5)}"/>`) : '');
  // Eingangsblock der Ostfassade (v_07/v_08): vorspringender Baukörper mit Glasfront und rotem «96»-Schild, in der Mitte der Ostfassade
  const ENT = [[99.0,202.65],[121.0,203.42],[120.8,208.9],[98.8,208.15]];
  const entDeco = (len, h) => {
    if (len < 12) return hl0(len, 1);
    let w = ''; const y = h - 2.2 - 5.2; let u = .6;
    while (u < len - 1) { const ww = Math.min(len - u - .6, 2.4); if (ww > .8) w += `<rect class="wn${vari()}" data-f="2" x="${f2(u)}" y="${f2(y)}" width="${f2(ww)}" height="5.2"/>`; u += ww + .35; }
    return hl0(len, h - 1.6) + `<rect class="tl" x="${f2(len * .3)}" y="1.2" width="${f2(len * .4)}" height="2.6"/>` + wins(w);
  };
  add({ id: 'fassade', fp: [0, 0, W, D], above: 'bowl', draw: K => {
    let s = '';
    for (let i = 0; i < OUTW.length; i++) { const a = OUTW[i], b = OUTW[(i + 1) % OUTW.length];
      s += K.wall(a, b, Z0, Z0 + HW, 'kc', wallDeco(i)) + K.wall(a, b, Z0 + HW, Z0 + ZE, 'pl'); }
    const tws = TW.map(p => ({ p, h: 11, deco: towerDeco, mat: 'pl' })).concat([{ p: ENT, h: 10.5, deco: entDeco, mat: 'kc' }])
      .map(t => ({ ...t, d: K.depth(t.p.reduce((q, c) => q + c[0], 0) / t.p.length, t.p.reduce((q, c) => q + c[1], 0) / t.p.length) })).sort((x, y) => x.d - y.d);
    tws.forEach(t => { s += prism(K, t.p, 0, t.h, t.mat, t.deco); });
    return s;
  } });
  add({ id: 'dach', fp: [0, 0, W, D], above: 'fassade', draw: K => {
    let s = '';
    // mittlerer Dachring: geglättet (der OSM-Umriss hat Rücksprünge, die sonst als Zacken im blauen Ring erscheinen)
    const smO = a => { let q = 0; for (let j = -6; j <= 6; j++) q += rayD(OUT, a + j * .05); return q / 13; };
    const midP = r => { const d1 = rayD(INN, r.a), d0 = smO(r.a); return r.at(d0 + (d1 - d0) * ZMID); };
    const MR = R.map(midP);
    const band = (A, za, B, zb, cls) => `<path class="${cls}" fill-rule="evenodd" d="${K.path(A.map(p => pz(p, za)))}Z${K.path(B.map(p => pz(p, zb)).reverse())}Z"/>`;
    s += band(R.map(r => r.O), ZE, MR, ZM, 'pl tp') + band(MR, ZM, R.map(r => r.I), ZI, 'glb tp');
    // Paneelfugen: radial alle 6°, grauer Ring nur außen, blauer Ring über die ganze Breite
    let seams = '';
    BR.forEach((r, i) => { if (i % 1 === 0) { const m = midP(r); seams += `M${K.P(r.O[0], r.O[1], Z0 + ZE).map(f2).join(' ')}L${K.P(m[0], m[1], Z0 + ZM).map(f2).join(' ')}L${K.P(r.I[0], r.I[1], Z0 + ZI).map(f2).join(' ')}`; } });
    s += `<path class="dt" d="${seams}"/>`;
    // Innenkante der Öffnung (von der Spielfeldseite sichtbar)
    for (let i = 0; i < BR.length; i++) { const a = BR[i], b = BR[(i + 1) % BR.length];
      s += faceTo(K, [pz(a.I, ZI), pz(b.I, ZI), pz(b.I, ZI - 1.8), pz(a.I, ZI - 1.8)], 'pl', C0[0] - (a.I[0] + b.I[0]) / 2, C0[1] - (a.I[1] + b.I[1]) / 2); }
    // Flutlichter am Innenrand des Daches
    { let g = ''; BR.forEach((r, i) => { if (i % 2) return; const p = K.P(r.I[0], r.I[1], Z0 + ZI - .9); g += `<rect class="wn hi" data-f="4" x="${f2(p[0] - 1.1)}" y="${f2(p[1] - .5)}" width="2.2" height="1"/>`; }); s += wins(g); }
    // Kabelring auf Stäben über dem Dachrand
    let posts = '', ring = '', acc = 0, nxt = 0; const per = [];
    for (let i = 0; i < OUTW.length; i++) { const a = OUTW[i], b = OUTW[(i + 1) % OUTW.length], L = Math.hypot(b[0] - a[0], b[1] - a[1]); per.push([a, b, L]); }
    const tot = per.reduce((q, e) => q + e[2], 0), step = tot / Math.round(tot / 22), tops = [];
    per.forEach(([a, b, L]) => { while (nxt <= acc + L) { const t = (nxt - acc) / L, p = [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]; tops.push(p); nxt += step; } acc += L; });
    tops.forEach((p, i) => { posts += `M${K.P(p[0], p[1], Z0 + ZE).map(f2).join(' ')}L${K.P(p[0], p[1], Z0 + ZR).map(f2).join(' ')}`; ring += (i ? 'L' : 'M') + K.P(p[0], p[1], Z0 + ZR).map(f2).join(' '); });
    return s + `<path class="dt" d="${posts}"/><path class="dt" d="${ring}Z"/>`;
  } });
  return { mods: M, lc: [W / 2, D / 2], z0: 0, top: [W / 2, D / 2, ZR], pin: [C0[0], C0[1], Z0 + ZR + 4], label: 'Heinz von Heiden Arena', h: ZR, len: W };
});


;/* ===== heizkraftwerklinden.js ===== */
/* Heizkraftwerk Linden („Drei warme Brüder“, Elisenstraße 2, an der Ihme; seit 1962, Schornsteine 1975 von 65 auf 125 m erhöht) – Modul.
   Maße aus Google-Earth-Kadern vermessen (Kamera je Kader gefittet, OSM-Passpunkte; Plan: OSM-Umriss w45336252, Rechteck 149,8 × 51,9 m):
   lokal x = Längsachse von NW nach SO, y von der Ihme-Seite (0, NO) zur Straßenseite (51,9, SW), z Höhe, Gelände z = 1.
   Von NW nach SO: Anbau (Backstein, 11 m), drei Kesselhaus-Türme 14,6 × 29 × 65,5 m (graublaue Verglasung, Backstein-Tafeln auf den breiten SO-/NW-Stirnseiten),
   dahinter an der Ihme das Maschinenhaus (22 m, dunkles Flachdach), am SO-Ende der Anbau (weiß 17 m + Backstein 13 m). Schornsteine A/B/C auf den Turmdächern.
   Abendlicht: die LED-Anstrahlung der Türme (seit 2013 rot/violett) läuft über die Klasse „wsl“ mit eigener Füllfarbe (nur abends sichtbar). */
(() => {
  const Z0 = 1, L = 149.8, W = 51.9;
  const TW = 14.6, TD = 29, TY = 22.7, TH = 65.5, XT = [42.9, 78, 113.2];                 // Turmmaße (x-Breite, y-Tiefe) und x-Beginn der drei Türme
  ISO.landmark('heizkraftwerklinden', H => {
    const { f2, hull, hl, vl, winR, wins } = H, M = [], add = m => (M.push(m), m), TAU = Math.PI * 2;
    // Zylindernormale: sichtbar / Schattenseite (Blickrichtung des Moduls = K.view)
    const vis = (K, a, m = 0) => K.facing(Math.cos(a), Math.sin(a)) > m;
    const dark = (K, a) => Math.sin(a) * K.view[0] - Math.cos(a) * K.view[1] < 0;
    const P2 = pts => 'M' + pts.map(p => p.map(f2).join(' ')).join('L') + 'Z';
    const ringPts = (K, cx, cy, z, r, n = 40) => Array.from({ length: n }, (_, i) => K.P(cx + r * Math.cos(TAU * i / n), cy + r * Math.sin(TAU * i / n), Z0 + z));
    // Drehkörper (z, r)-Profil: Hülle hell, sichtbare Schattenhälfte dunkel, optional Deckel
    const cyl = (K, cx, cy, prof, cls, cap) => {
      const all = [], dk = [];
      prof.forEach(([z, r]) => { for (let i = 0; i < 60; i++) { const a = TAU * i / 60, p = K.P(cx + r * Math.cos(a), cy + r * Math.sin(a), Z0 + z); all.push(p); if (vis(K, a) && dark(K, a)) dk.push(p); } });
      let s = `<path class="${cls} fr" d="${P2(hull(all))}"/>`;
      if (dk.length > 2) s += `<path class="${cls} sd" d="${P2(hull(dk))}"/>`;
      if (cap) { const [z, r] = prof[prof.length - 1]; s += `<path class="${cap} tp" d="${P2(ringPts(K, cx, cy, z, r))}"/>`; }
      return s;
    };
    // Fugenringe auf der sichtbaren Seite eines Zylinders
    const bands = (K, cx, cy, r, zs) => zs.map(z => { const pts = []; for (let i = 0; i <= 48; i++) { const a = TAU * i / 48; if (vis(K, a)) pts.push(K.P(cx + r * Math.cos(a), cy + r * Math.sin(a), Z0 + z)); }
      return pts.length > 1 ? `<path class="dt" d="M${pts.map(p => p.map(f2).join(' ')).join('L')}"/>` : ''; }).join('');
    // Schattenklasse einer Wand mit Normale (nx, ny) – wie K.wall (fr/sd)
    const sh = (K, nx, ny) => (ny * K.view[0] - nx * K.view[1] >= 0 ? 'fr' : 'sd');
    // Anstrahlung: drei Lagen „wsl“ (CSS setzt abends je ~.11 Deckkraft), Farbe über das Attribut fill
    const wash = (len, h, col) => [0, 1, 2].map(() => `<rect class="wsl" fill="${col}" opacity="0" y="${f2(h * .16)}" width="${f2(len)}" height="${f2(h * .84)}"/>`).join('');
    // Fassadenraster der graublauen Verglasung (Alu-Raster), leise
    const grid = (len, h) => { let q = ''; for (let v = 6.4; v < h - 1; v += 6.4) q += hl(0, len, v); for (let u = 3.7; u < len - 1; u += 3.7) q += vl(u, 0, h); return `<g opacity=".5">${q}</g>`; };

    /* --- Kesselhaus-Turm: Glasfassade, auf den Stirnseiten (±x) hochformatige Backstein-Ausfachung, Dachaufbauten, Schornstein --- */
    const LED = ['#D8284E', '#9B3FD6', '#C22B83'];                                     // Rot → Violett → Magenta (Turm 1…3)
    const tower = (i, kind) => {
      const x = XT[i], y = TY, zr = TH;
      add({ id: 'tw' + i, fp: [x, y, x + TW, y + TD], draw: K => {
        // breite Stirnseiten (E/W, Länge TD): Backstein-Tafel y≈6,4…22,8 m, z≈1,5…58,5 m
        const end = (len, h) => grid(len, h) + `<rect class="gb ${sh(K, 1, 0)}" x="${f2(len * .22)}" y="${f2(h * .107)}" width="${f2(len * .565)}" height="${f2(h * .87)}"/>`
          + wash(len, h, LED[i]);
        const side = (len, h) => grid(len, h) + wash(len, h, LED[i]);
        let s = K.box(x, y, Z0, TW, TD, zr, 'glb', { E: end, S: side, W: end, N: side }, false);
        s += `<rect class="kc tp" transform="${K.TOP(x, y, Z0 + zr)}" width="${TW}" height="${TD}"/>`;
        s += K.box(x + 2, y + 18, Z0 + zr, 4, 3.4, 1.6, 'kc', {}) + K.box(x + 8.5, y + 21, Z0 + zr, 3.4, 3, 1.1, 'kc', {});
        if (kind === 0) { // A: hoher Schornstein (r≈2,75, 124 m) + kurze Doppelstutzen
          const cx = 51.4, cy = 32.5;
          s += cyl(K, cx + 4.2, cy + 3, [[zr, 1.3], [zr + 7, 1.3]], 'kc', 'kc') + cyl(K, cx + 4.2, cy - 2.6, [[zr, 1.3], [zr + 7, 1.3]], 'kc', 'kc');
          s += cyl(K, cx, cy, [[zr, 2.7], [124, 2.8]], 'kc', 'iron') + bands(K, cx, cy, 2.8, [zr + 14, zr + 28, zr + 42, 118]);
        } else if (kind === 1) { // B: Trommel r≈3,8 (14 m) + dünnes Rohr bis 122 m
          const cx = 85.5, cy = 23.5 + 5;
          s += cyl(K, cx, cy, [[zr, 3.8], [zr + 14, 3.8]], 'kc', 'kc') + bands(K, cx, cy, 3.8, [zr + 4, zr + 10]);
          s += cyl(K, cx, cy - 5, [[zr, 1.2], [122, 0.9]], 'kc', 'iron');
        } else { // C: silberner Schornstein r≈2,7 (125 m) + zweite kurze Trommel
          const cx = 121.5, cy = 32.8;
          s += cyl(K, cx + 4.8, cy + 5, [[zr, 2.2], [zr + 9, 2.2]], 'kc', 'kc') + bands(K, cx + 4.8, cy + 5, 2.2, [zr + 5]);
          s += cyl(K, cx, cy, [[zr, 2.7], [125, 2.7]], 'iron', 'iron') + bands(K, cx, cy, 2.7, [zr + 14, zr + 28, 70, zr + 42, 118]);
        }
        return s;
      } });
    };
    [0, 1, 2].forEach(i => tower(i, i));

    /* --- Maschinenhaus an der Ihme (22 m, dunkles Flachdach) + Anbau am NW-Ende (Backstein, 11 m) --- */
    add({ id: 'hall', fp: [0, 0, 130.2, TY], draw: K => {
      const cap = (len, h) => { let d = `M0 ${f2(h * .08)}h${f2(len)}M0 ${f2(h * .9)}h${f2(len)}`; for (let u = 1.4; u < len; u += 1.4) d += `M${f2(u)} ${f2(h * .08)}V${f2(h * .9)}`; let w = ''; for (let u = 3; u < len - 4; u += 8.4) w += `<rect class="wn dim" data-f="1" x="${f2(u)}" y="${f2(h * .16)}" width="5.6" height="1.1"/>`; return `<path class="dt" opacity=".45" d="${d}"/>` + (len > 40 ? wins(w) : ''); };
      let s = K.box(0, 0, Z0, 130.2, TY, 22, 'pl', { E: cap, N: cap, S: cap, W: cap }, false) + `<rect class="sl tp" transform="${K.TOP(0, 0, Z0 + 22)}" width="130.2" height="${TY}"/>`;
      for (let x = 14; x < 124; x += 20) s += K.box(x, 7, Z0 + 22, 3.4, 3.4, .5, 'kc', {});     // runde Oberlichter (flach)
      return s;
    } });
    add({ id: 'annexNW', fp: [0, TY, 42.9, 42.4], draw: K => {
      const fac = (len, h) => { let w = ''; for (let r = 0; r < 2; r++) for (let u = 2; u < len - 3; u += 4.2) w += winR(u, 2 + r * 4, 2.2, 2.4, r); return hl(0, len, .6) + wins(w); };
      let s = K.box(0, TY, Z0, 42.9, 19.7, 11, 'gb', { S: fac, E: fac, W: fac }, false) + `<rect class="sl tp" transform="${K.TOP(0, TY, Z0 + 11)}" width="42.9" height="19.7"/>`;
      return s + cyl(K, 22, 32, [[11, 3], [17, 3]], 'kc', 'kc');
    } });

    /* --- Anbau am SO-Ende: Büro-/Werkstattflügel, weiß (17 m) und Backstein (13 m) --- */
    const ribbon = (len, h) => { let w = ''; for (let r = 0; r < Math.floor((h - 2) / 3.6); r++) for (let u = 1.6; u < len - 2.6; u += 3.2) w += winR(u, 1.8 + r * 3.6, 2.1, 1.9, Math.min(4, r)); return hl(0, len, .6) + wins(w); };
    add({ id: 'annexSEw', fp: [130.2, 0, L, 13.9], draw: K => K.box(130.2, 0, Z0, L - 130.2, 13.9, 17, 'pl', { S: ribbon, E: ribbon }, false) + `<rect class="sl tp" transform="${K.TOP(130.2, 0, Z0 + 17)}" width="${f2(L - 130.2)}" height="13.9"/>` });
    add({ id: 'annexSEb', fp: [130.2, 13.9, L, 28.8], draw: K => K.box(130.2, 13.9, Z0, L - 130.2, 14.9, 13, 'gb', { S: ribbon, E: ribbon }, false) + `<rect class="sl tp" transform="${K.TOP(130.2, 13.9, Z0 + 13)}" width="${f2(L - 130.2)}" height="14.9"/>` });

    return { mods: M, lc: [L / 2, W / 2], z0: 0, top: [85.5, 32, Z0 + 125], pin: [L / 2, 26, Z0 + 128], label: 'Heizkraftwerk Linden', h: 125, len: L };
  });
})();


;/* ===== ihmezentrum.js ===== */
/* Ihme-Zentrum (Hannover-Linden, Blumenauer Straße / Ihme-Westufer, 1971–75) – Modul.
   Grundlage: OSM-Gebäudeteile (building:part, layer 1/2, min_height 10–15 m) des Komplexes, umgerechnet in lokale Meter
   (Erzeugung: ref/ihmezentrum/gen/gen-parts.py; Teileliste: ref/ihmezentrum/gen/TEILE.md) und Google-Earth-Kader ref/ihmezentrum/foto/.
   Lokal = Karten-Welt (x Ost, y Süd, gegen die Kartendrehung), Nullpunkt = Mitte des Ankerquadrats (meta.point, 150 m).
   Aufbau: Sockel (Geschäftsebene, 10/15 m, Sichtbeton) → darauf die Wohnriegel (Flussriegel, Südriegel, Nordflügel) → Türme (Stadtwerke-Hochhaus,
   Südtürme, Nordflügel-Hochhäuser). Jeder Teil ist in konvexe Stücke zerlegt (Sortierung ohne Durchdringung); Fenster eines Wandstücks sind
   je Helligkeitsklasse und Etagengruppe EIN Pfad (leicht für das Handy). */
(() => {
  const Z0 = 1;
  /*DATA*/const D = [[0,0,10,0,[177.1,111.8,166.7,92.9,154.2,99.7],3],[0,0,10,0,[210.7,149.0,187.3,106.5,177.1,111.8],3],[0,0,10,0,[176.3,120.2,210.7,149.0,177.1,111.8,154.2,99.7],0],[0,0,10,0,[184.5,155.9,195.1,175.4,207.5,168.6,200.3,154.8],7],[0,0,10,0,[192.9,151.0,184.5,155.9,200.3,154.8,210.7,149.0],5],[0,0,10,0,[176.3,120.2,192.9,151.0,210.7,149.0],1],[0,0,10,0,[154.2,99.7,167.6,124.7,176.3,120.2],3],[0,0,10,1,[171.1,196.5,172.7,198.9,181.6,190.2,148.7,129.6,141.9,133.2],15],[0,0,10,1,[137.7,141.8,168.2,198.0,171.1,196.5,141.9,133.2],3],[0,0,10,1,[137.6,125.6,125.5,132.0,132.2,144.6,137.7,141.8,141.9,133.2],23],[0,0,10,2,[95.9,109.7,97.4,113.2,107.5,131.2,118.9,123.8,102.5,94.0],14],[0,0,10,2,[95.9,109.7,93.2,112.4,97.4,113.2],3],[0,0,10,2,[93.6,105.4,95.9,109.7,102.5,94.0],1],[0,0,10,2,[82.0,88.8,65.5,95.1,93.6,105.4,102.5,94.0],10],[0,0,10,2,[82.0,88.8,78.7,86.7,69.9,84.2,65.5,95.1],6],[0,0,10,2,[82.0,88.8,83.5,83.2,80.1,82.2,78.7,86.7],7],[0,0,10,3,[-96.6,-78.7,-92.3,-79.8,-83.0,-110.4],3],[0,0,10,3,[-73.8,-16.7,-91.8,-51.4,-94.4,-54.9,-99.0,-52.5],7],[0,0,10,3,[-93.0,-23.1,-82.7,-4.2,-73.8,-16.7,-99.0,-52.5,-103.3,-56.6],9],[0,0,10,3,[-61.2,-13.0,-60.8,-18.2,-63.3,-18.9,-64.8,-14.1],7],[0,0,10,3,[87.9,53.5,98.6,58.1,106.3,60.2,-16.6,6.0,-61.2,-13.0,-64.8,-14.1,-73.8,-16.7],34],[0,0,10,3,[-16.6,6.0,-15.2,0.7,-61.2,-13.0],3],[0,0,10,3,[34.0,25.1,35.4,20.0,-16.6,6.0],3],[0,0,10,3,[74.9,35.9,74.8,32.4,72.2,31.7,71.1,34.8],7],[0,0,10,3,[106.3,60.2,91.2,42.4,74.9,35.9,71.1,34.8,34.0,25.1],10],[0,0,10,3,[102.3,45.6,104.3,38.8,93.4,35.6,91.2,42.4],7],[0,0,10,3,[106.3,60.2,110.3,47.0,102.3,45.6],3],[0,0,10,3,[106.3,60.2,102.3,45.6,91.2,42.4],0],[0,0,10,3,[106.3,60.2,34.0,25.1,-16.6,6.0],0],[0,0,10,3,[87.9,53.5,85.7,61.2,96.6,64.4,98.6,58.1],7],[0,0,10,3,[29.9,35.2,69.9,51.5,87.9,53.5,-73.8,-16.7],2],[0,0,10,3,[29.9,35.2,28.9,39.3,69.9,51.5],3],[0,0,10,3,[-20.7,16.1,-21.6,19.9,29.9,35.2],3],[0,0,10,3,[-20.7,16.1,29.9,35.2,-73.8,-16.7],0],[0,0,10,3,[-82.7,-4.2,-20.7,16.1,-73.8,-16.7],1],[0,0,10,3,[-101.6,-27.6,-97.8,-20.7,-93.0,-23.1,-103.3,-56.6],3],[0,0,10,3,[-121.3,-35.2,-101.6,-27.6,-103.3,-56.6],1],[0,0,10,3,[-121.3,-35.2,-103.3,-56.6,-96.6,-78.7],2],[0,0,10,3,[-119.8,-40.7,-121.3,-35.2,-96.6,-78.7,-83.0,-110.4],1],[0,0,10,3,[-116.4,-60.9,-127.6,-64.5,-133.4,-45.5,-119.8,-40.7],7],[0,0,10,3,[-103.7,-89.8,-116.4,-60.9,-119.8,-40.7,-83.0,-110.4],0],[0,0,10,3,[-103.7,-89.8,-108.3,-91.0,-116.4,-60.9],3],[0,0,10,3,[-83.0,-110.4,-96.2,-114.3,-103.7,-89.8],3],[0,0,10,4,[-99.1,21.1,-88.5,24.3,-84.1,24.7,-82.9,20.3,-102.7,14.3],29],[0,0,10,4,[23.0,65.1,25.2,57.3,-84.1,24.7],3],[0,0,10,4,[48.5,81.8,53.4,65.6,34.8,60.1,32.3,67.8],7],[0,0,10,4,[48.5,81.8,32.3,67.8,23.0,65.1],2],[0,0,10,4,[43.1,80.3,48.5,81.8,23.0,65.1,-84.1,24.7],1],[0,0,10,4,[-88.5,24.3,-92.5,36.8,41.5,85.0,43.1,80.3,-84.1,24.7],5],[0,0,10,4,[-92.5,36.8,-117.2,29.4,-124.0,33.2,41.5,85.0],7],[0,0,10,5,[-142.9,18.6,-150.8,23.0,-139.9,26.4,-127.7,19.8,-133.1,13.9],13],[0,0,10,5,[-150.8,23.0,-144.1,35.4,-137.1,31.7,-139.9,26.4],7],[0,0,10,5,[-131.4,12.7,-137.1,1.8,-148.5,7.7,-142.9,18.6,-133.1,13.9],23],[0,0,15,6,[-139.7,-144.7,-151.5,-152.2,-155.2,-147.9],3],[0,0,15,6,[-121.2,-143.8,-114.1,-144.4,-125.2,-156.2,-139.7,-144.7],6],[0,0,15,6,[-121.2,-143.8,-118.1,-140.6,-114.1,-144.4],3],[0,0,15,6,[-130.0,-141.1,-127.2,-138.3,-121.2,-143.8],3],[0,0,15,6,[-130.0,-141.1,-121.2,-143.8,-139.7,-144.7],0],[0,0,15,6,[-136.7,-135.9,-130.0,-141.1,-139.7,-144.7,-155.2,-147.9],1],[0,0,15,6,[-145.3,-125.2,-142.5,-124.4,-136.7,-135.9,-155.2,-147.9],3],[0,0,15,6,[-153.6,-141.1,-146.6,-121.0,-145.3,-125.2,-155.2,-147.9],10],[0,0,15,6,[-157.5,-115.4,-153.2,-114.2,-150.7,-122.2],3],[0,0,15,6,[-169.2,-114.5,-159.0,-110.7,-157.5,-115.4],3],[0,0,15,6,[-160.9,-132.1,-169.2,-114.5,-157.5,-115.4,-150.7,-122.2],1],[0,0,15,6,[-156.7,-131.0,-160.9,-132.1,-150.7,-122.2,-146.6,-121.0],5],[0,0,15,6,[-153.6,-141.1,-156.7,-131.0,-146.6,-121.0],1],[0,0,15,7,[-171.2,-16.7,-158.6,-22.5,-140.9,-33.2,-170.0,-25.3,-189.7,-16.9,-191.8,-10.2],24],[0,0,15,7,[-193.3,-82.3,-198.5,-83.7,-201.0,-75.5,-190.9,-72.4],7],[0,0,15,7,[-177.9,-79.6,-186.7,-107.0,-193.3,-82.3,-190.9,-72.4,-168.4,-30.6],10],[0,0,15,7,[-177.9,-79.6,-171.0,-102.4,-186.7,-107.0],3],[0,0,15,7,[-155.2,-37.6,-177.9,-79.6,-168.4,-30.6],1],[0,0,15,7,[-140.9,-33.2,-155.2,-37.6,-168.4,-30.6,-170.0,-25.3],5],[0,0,15,7,[-158.6,-22.5,-145.6,-17.6,-140.9,-33.2],3],[0,0,15,7,[-171.2,-16.7,-161.4,-13.8,-158.6,-22.5],3],[0,0,15,7,[-181.6,-11.1,-171.2,-16.7,-191.8,-10.2],1],[0,0,15,7,[-184.8,-1.0,-181.6,-11.1,-191.8,-10.2],1],[0,0,15,7,[-196.1,-5.8,-184.8,-1.0,-191.8,-10.2,-220.4,-19.0],5],[0,0,15,7,[-231.7,-14.6,-235.5,-6.8,-199.5,3.4,-196.1,-5.8,-220.4,-19.0],7],[0,0,15,7,[-218.7,-24.8,-231.3,-28.6,-235.2,-15.8,-231.7,-14.6,-220.4,-19.0],23],[2,0,89.0,8,[-117.2,29.5,-92.4,37.0,-88.3,24.2,-99.1,21.0],7],[2,0,89.0,8,[-140.1,26.4,-133.6,38.3,-117.2,29.5],3],[2,0,89.0,8,[-127.8,19.7,-140.1,26.4,-117.2,29.5,-99.1,21.0],1],[2,0,89.0,8,[-128.5,18.4,-127.8,19.7,-99.1,21.0],1],[2,0,89.0,8,[-133.3,13.7,-130.3,19.3,-128.5,18.4],3],[2,0,89.0,8,[-106.0,8.1,-133.3,13.7,-128.5,18.4,-99.1,21.0],8],[2,0,89.0,8,[-106.0,8.1,-102.8,6.4,-106.6,-0.7,-133.3,13.7],7],[1,0,73.0,9,[117.8,80.2,111.8,83.0,111.3,84.4,114.9,90.9,122.5,86.7,119.1,80.6],63],[2,0,70.0,10,[146.8,80.7,150.1,79.0,144.1,68.2,135.6,72.8],7],[2,0,70.0,10,[130.1,75.9,122.5,86.7,121.6,97.3,148.0,82.9,146.8,80.7,135.6,72.8],12],[2,0,70.0,10,[122.5,86.7,117.3,89.6,121.6,97.3],3],[2,0,70.0,10,[130.1,75.9,119.7,81.6,122.5,86.7],3],[2,0,70.0,10,[134.9,71.5,129.4,74.5,130.1,75.9,135.6,72.8],11],[1,10,47.0,11,[-110.1,-58.1,-103.5,-56.1,-102.2,-60.5,-108.7,-62.7],15],[1,10,47.0,12,[-98.8,-88.2,-105.4,-90.1,-107.1,-84.4,-100.5,-82.4],15],[1,10,46.0,13,[-108.7,-62.7,-102.2,-60.5,-95.3,-81.3],3],[1,10,46.0,13,[-116.6,-60.0,-110.1,-58.1,-108.7,-62.7],3],[1,10,46.0,13,[-109.1,-85.0,-116.6,-60.0,-108.7,-62.7,-95.3,-81.3],9],[1,10,43.0,14,[-110.0,-85.2,-107.1,-84.4,-105.4,-90.1,-108.2,-91.0],15],[1,10,39.0,15,[-91.7,-43.7,-92.9,-45.9,-102.4,-40.8,-90.0,-17.8],7],[1,10,39.0,15,[-87.5,-36.1,-89.3,-45.0,-91.7,-43.7,-90.0,-17.8],2],[1,10,39.0,15,[-87.5,-36.1,-85.1,-37.4,-89.3,-45.0],3],[1,10,39.0,15,[-82.7,-27.1,-87.5,-36.1,-90.0,-17.8],1],[1,10,39.0,15,[-80.3,-28.4,-82.7,-27.1,-90.0,-17.8,-78.0,-24.2],13],[1,10,38.0,16,[98.5,57.9,106.3,60.2,110.2,47.0,103.6,45.1],7],[1,10,38.0,16,[85.8,61.1,96.6,64.3,98.5,57.9],3],[1,10,38.0,16,[102.2,45.7,88.1,53.4,85.8,61.1,98.5,57.9,103.6,45.1],18],[1,10,38.0,16,[70.4,49.8,85.2,54.1,85.6,52.7],3],[1,10,38.0,16,[28.9,39.2,69.9,51.4,70.4,49.8],3],[1,10,38.0,16,[30.1,35.1,28.9,39.2,70.4,49.8,85.6,52.7],1],[1,10,38.0,16,[-20.5,16.1,30.1,35.1,85.6,52.7,88.1,53.4],4],[1,10,38.0,16,[-20.5,16.1,-21.6,19.8,30.1,35.1],3],[1,10,38.0,16,[-71.2,-2.6,-72.2,0.8,-20.5,16.1],3],[1,10,38.0,16,[-16.8,6.0,-61.4,-12.9,-64.7,-13.9,-73.9,-16.6,-90.0,-17.8,-71.2,-2.6,-20.5,16.1,88.1,53.4],4],[1,10,38.0,16,[-90.0,-17.8,-82.6,-4.2,-80.6,-5.4],3],[1,10,38.0,16,[-90.0,-17.8,-80.6,-5.4,-71.2,-2.6],2],[1,10,38.0,16,[-73.9,-16.6,-78.0,-24.2,-90.0,-17.8],3],[1,10,38.0,16,[-61.4,-12.9,-60.2,-16.9,-60.8,-18.1,-63.2,-18.8,-64.7,-13.9],15],[1,10,38.0,16,[-16.8,6.0,-15.2,0.7,-61.4,-12.9],3],[1,10,38.0,16,[-11.7,7.5,-16.8,6.0,88.1,53.4],1],[1,10,38.0,16,[33.8,25.1,-11.3,6.2,-11.7,7.5,88.1,53.4],2],[1,10,38.0,16,[33.8,25.1,35.3,20.1,-11.3,6.2],3],[1,10,38.0,16,[38.9,26.6,33.8,25.1,88.1,53.4],1],[1,10,38.0,16,[71.3,35.0,39.3,25.5,38.9,26.6,88.1,53.4],3],[1,10,38.0,16,[74.7,36.0,74.8,32.5,72.2,31.8,71.3,35.0],7],[1,10,38.0,16,[88.7,41.7,74.7,36.0,71.3,35.0,88.1,53.4],0],[1,10,38.0,16,[88.7,41.7,89.1,40.3,74.7,36.0],3],[1,10,38.0,16,[91.4,42.5,88.7,41.7,88.1,53.4],1],[1,10,38.0,16,[104.2,38.9,93.4,35.7,91.4,42.5],3],[1,10,38.0,16,[102.2,45.7,104.2,38.9,91.4,42.5,88.1,53.4],1],[1,10,38.0,17,[-83.1,-110.3,-96.2,-114.2,-103.6,-89.6,-98.8,-88.2],7],[1,10,38.0,17,[-100.4,-82.8,-92.3,-79.9,-83.1,-110.3,-98.8,-88.2],11],[1,10,35.0,18,[-92.9,-45.9,-91.7,-43.7,-89.1,-44.7,-94.4,-54.8],7],[1,10,35.0,18,[-99.1,-52.3,-106.1,-45.7,-103.1,-40.1,-92.9,-45.9,-94.4,-54.8],22],[1,10,35.0,18,[-99.1,-52.3,-100.9,-55.8,-114.6,-59.4,-117.7,-49.1,-106.1,-45.7],15],[1,10,35.0,19,[-79.4,-28.3,-84.6,-38.0,-87.5,-36.1,-82.7,-27.1],15],[1,10,31.0,20,[187.2,106.6,173.1,114.1,196.2,157.0,210.6,149.0],15],[1,10,28.0,21,[-29.4,61.1,-30.1,63.4,-21.9,65.8,-21.3,63.8],7],[1,10,28.0,21,[-79.0,46.5,-79.7,48.8,-71.6,51.2,-70.9,48.9],7],[1,10,28.0,21,[-79.0,46.5,-70.9,48.9,-29.4,61.1],2],[1,10,28.0,21,[-86.0,30.2,-90.0,43.2,-79.0,46.5,-29.4,61.1],3],[1,10,28.0,21,[-17.7,53.1,-17.0,50.7,-86.0,30.2,-29.4,61.1,-21.3,63.8],3],[1,10,28.0,21,[-3.5,69.1,-0.2,58.3,-17.7,53.1,-21.3,63.8],11],[1,10,27.0,22,[113.2,115.7,107.5,131.1,118.8,123.8,114.1,115.2],14],[1,10,27.0,22,[96.0,109.8,92.9,111.5,93.3,112.4,95.6,113.9,97.4,113.0],15],[1,10,27.0,22,[113.2,115.7,102.5,94.1,96.0,109.8,97.4,113.0,107.5,131.1],9],[1,10,27.0,22,[70.6,96.5,70.1,98.5,93.6,105.3],3],[1,10,27.0,22,[70.0,84.3,65.5,95.0,70.6,96.5],3],[1,10,27.0,22,[81.8,88.9,78.8,86.9,70.0,84.3,70.6,96.5,93.6,105.3],2],[1,10,27.0,22,[81.8,88.9,83.5,83.3,80.2,82.3,78.8,86.9],7],[1,10,27.0,22,[102.5,94.1,81.8,88.9,93.6,105.3],1],[1,10,27.0,22,[102.5,94.1,93.6,105.3,96.0,109.8],2],[1,10,27.0,23,[-92.4,37.0,-117.2,29.5,-123.9,33.1,-90.0,43.2],7],[1,10,27.0,23,[-88.3,24.2,-92.4,37.0,-90.0,43.2,-83.0,20.3],5],[1,10,27.0,23,[-99.1,21.0,-88.3,24.2,-83.0,20.3,-102.6,14.4],13],[1,10,26.0,24,[-117.7,-49.1,-114.6,-59.4,-127.6,-64.4],3],[1,10,26.0,24,[-101.5,-27.7,-93.0,-23.3,-106.1,-45.7,-117.7,-49.1],6],[1,10,26.0,24,[-101.5,-27.7,-97.7,-20.8,-93.0,-23.3],3],[1,10,26.0,24,[-115.6,-33.5,-116.0,-32.0,-101.5,-27.7],3],[1,10,26.0,24,[-115.6,-33.5,-101.5,-27.7,-117.7,-49.1],0],[1,10,26.0,24,[-119.6,-40.7,-115.6,-33.5,-117.7,-49.1,-127.6,-64.4],0],[1,10,26.0,24,[-119.6,-40.7,-121.2,-35.2,-115.6,-33.5],3],[1,10,26.0,24,[-127.6,-64.4,-133.3,-45.5,-119.6,-40.7],3],[1,10,25.0,25,[196.2,157.0,193.0,151.2,184.6,155.9,195.0,175.3],7],[1,10,25.0,25,[207.5,168.5,200.1,154.7,196.2,157.0,195.0,175.3],11],[1,10,25.0,26,[173.1,114.1,177.1,112.0,166.7,93.0,154.3,99.7],7],[1,10,25.0,26,[167.7,124.7,176.3,119.9,173.1,114.1,154.3,99.7],11],[1,10,24.0,27,[41.5,84.9,45.5,71.9,-0.2,58.3,-3.5,69.1],7],[1,10,24.0,27,[-21.3,63.8,-21.9,65.8,41.5,84.9,-3.5,69.1],11],[1,10,19.0,28,[171.2,196.3,172.6,198.9,181.5,190.2,148.6,129.7,141.8,133.4],15],[1,10,19.0,28,[155.1,170.8,168.3,197.9,171.2,196.3,141.8,133.4],2],[1,10,19.0,28,[155.1,170.8,153.9,171.4,168.3,197.9],3],[1,10,19.0,28,[153.9,168.6,155.1,170.8,141.8,133.4],1],[1,10,19.0,28,[147.7,157.1,152.7,169.3,153.9,168.6,141.8,133.4],2],[1,10,19.0,28,[147.7,157.1,146.5,157.8,152.7,169.3],3],[1,10,19.0,28,[146.5,154.9,147.7,157.1,141.8,133.4],1],[1,10,19.0,28,[137.7,141.5,145.3,155.5,146.5,154.9,141.8,133.4],3],[1,10,19.0,28,[137.6,125.7,125.6,132.0,132.2,144.6,137.7,141.5,141.8,133.4],23],[1,10,19.0,29,[-84.3,24.8,-86.0,30.2,-75.8,33.3,-74.2,27.8],15],[1,10,19.0,30,[-66.3,36.1,-24.6,48.4,-22.9,43.0,-64.6,30.6],15],[1,10,19.0,31,[-17.0,50.7,22.8,65.1,25.1,57.3,-16.4,45.0],6],[1,10,19.0,31,[-17.0,50.7,-17.7,53.1,22.8,65.1],3],[1,10,19.0,31,[-16.4,45.0,-18.0,50.4,-17.0,50.7],3],[1,10,19.0,32,[53.3,65.7,45.5,71.9,43.0,80.2,48.4,81.8],14],[1,10,19.0,32,[53.3,65.7,34.8,60.2,32.4,68.0,45.5,71.9],7],[1,10,16.0,33,[-66.3,36.1,-64.6,30.6,-74.2,27.8,-75.8,33.3],15],[1,10,16.0,34,[-18.0,50.4,-16.4,45.0,-22.9,43.0,-24.6,48.4],15],[1,10,15.0,35,[-150.7,23.0,-144.0,35.3,-137.2,31.6,-140.1,26.4],7],[1,10,15.0,35,[-142.7,18.7,-150.7,23.0,-140.1,26.4],1],[1,10,15.0,35,[-137.2,1.9,-148.4,7.8,-142.7,18.7],3],[1,10,15.0,35,[-133.3,13.7,-137.2,1.9,-142.7,18.7,-140.1,26.4],0],[1,10,15.0,35,[-133.3,13.7,-131.5,12.7,-137.2,1.9],3],[1,10,15.0,35,[-130.3,19.3,-133.3,13.7,-140.1,26.4],1],[1,10,15.0,35,[-127.8,19.7,-128.5,18.4,-130.3,19.3,-140.1,26.4],11],[2,15,65.0,36,[-232.2,-12.7,-235.4,-6.8,-217.1,-1.4,-212.5,-16.5],6],[2,15,65.0,36,[-232.2,-12.7,-233.5,-13.1,-235.4,-6.8],3],[2,15,65.0,36,[-231.6,-14.7,-232.2,-12.7,-212.5,-16.5],1],[2,15,65.0,36,[-220.6,-18.9,-235.1,-15.8,-231.6,-14.7,-212.5,-16.5],10],[2,15,65.0,36,[-220.6,-18.9,-218.8,-24.7,-231.3,-28.5,-235.1,-15.8],7],[2,15,59.0,37,[-194.6,-11.1,-212.5,-16.5,-216.4,-3.6,-198.5,1.7],15],[2,15,53.0,38,[-155.8,-128.5,-142.6,-124.5,-136.7,-136.1],3],[2,15,53.0,38,[-152.0,-140.8,-155.8,-128.5,-136.7,-136.1,-133.0,-138.8],5],[2,15,53.0,38,[-153.5,-147.4,-155.1,-147.9,-156.1,-143.6,-155.1,-141.8,-152.0,-140.8,-133.0,-138.8],15],[2,15,53.0,38,[-134.0,-139.9,-145.3,-146.3,-150.1,-147.9,-153.1,-148.8,-153.5,-147.4,-133.0,-138.8],44],[2,15,53.0,38,[-145.3,-146.3,-144.3,-149.4,-149.0,-151.4,-150.1,-147.9],7],[2,15,53.0,38,[-134.0,-139.9,-130.8,-143.0,-134.8,-147.2,-138.0,-144.2],7],[2,15,53.0,38,[-134.0,-139.9,-138.0,-144.2,-145.3,-146.3],2],[1,15,52.0,39,[-153.1,-148.8,-150.1,-147.9,-149.1,-151.1,-151.5,-152.1],7],[1,15,52.0,39,[-154.6,-147.7,-153.5,-147.4,-153.1,-148.8],3],[1,15,52.0,39,[-153.8,-151.2,-154.6,-147.7,-153.1,-148.8,-151.5,-152.1],9],[2,15,50.0,40,[-134.8,-147.2,-129.2,-152.4,-130.1,-153.4,-138.9,-145.3,-138.0,-144.2],30],[2,15,50.0,40,[-121.1,-144.0,-114.2,-144.4,-125.2,-156.1,-129.2,-152.4],6],[2,15,50.0,40,[-121.1,-144.0,-118.1,-140.7,-114.2,-144.4],3],[2,15,50.0,40,[-130.8,-143.0,-129.9,-141.3,-127.2,-138.4,-121.1,-144.0,-129.2,-152.4],6],[2,15,50.0,40,[-130.8,-143.0,-134.0,-139.9,-133.0,-138.4,-129.9,-141.3],7],[2,15,50.0,40,[-134.8,-147.2,-130.8,-143.0,-129.2,-152.4],1],[2,15,48.0,41,[-188.3,-67.7,-189.5,-67.1,-182.5,-54.0,-167.0,-62.2],7],[2,15,48.0,41,[-190.9,-72.5,-188.3,-67.7,-167.0,-62.2],1],[2,15,48.0,41,[-198.4,-83.6,-200.9,-75.5,-190.9,-72.5],3],[2,15,48.0,41,[-193.2,-82.1,-198.4,-83.6,-190.9,-72.5,-167.0,-62.2],1],[2,15,48.0,41,[-175.4,-74.6,-190.5,-94.1,-193.2,-82.1,-167.0,-62.2],2],[2,15,48.0,41,[-178.0,-79.6,-175.0,-89.5,-190.5,-94.1],3],[2,15,48.0,41,[-175.4,-74.6,-178.0,-79.6,-190.5,-94.1],1],[2,15,48.0,41,[-167.0,-62.2,-174.0,-75.3,-175.4,-74.6],3],[2,15,45.0,42,[-163.6,-122.9,-166.3,-123.7,-169.1,-114.5,-159.0,-110.8,-157.5,-115.5],15],[2,15,45.0,42,[-155.8,-128.5,-156.7,-130.8,-160.8,-132.0,-163.6,-122.9,-157.5,-115.5],6],[2,15,45.0,42,[-155.8,-128.5,-152.0,-140.8,-153.5,-141.3,-156.7,-130.8],7],[2,15,45.0,42,[-150.8,-122.4,-146.7,-121.1,-145.4,-125.3,-155.8,-128.5],7],[2,15,45.0,42,[-153.3,-114.3,-150.8,-122.4,-155.8,-128.5,-157.5,-115.5],9],[2,15,45.0,43,[-167.0,-62.2,-182.5,-54.0,-179.1,-47.7,-163.6,-55.9],15],[2,15,42.0,44,[-145.7,-17.7,-141.0,-33.2,-155.2,-37.5],3],[2,15,42.0,44,[-163.1,-24.0,-145.7,-17.7,-155.2,-37.5,-157.8,-42.3],5],[2,15,42.0,44,[-168.2,-30.5,-170.0,-24.7,-163.4,-22.7,-163.1,-24.0,-157.8,-42.3],7],[2,15,42.0,44,[-170.8,-35.4,-168.2,-30.5,-157.8,-42.3],1],[2,15,42.0,44,[-179.1,-47.7,-172.1,-34.7,-170.8,-35.4,-157.8,-42.3],3],[2,15,42.0,44,[-163.6,-55.9,-179.1,-47.7,-157.8,-42.3,-156.6,-43.0],13],[2,15,38.0,45,[-171.1,-102.3,-186.6,-107.0,-190.5,-94.1,-175.0,-89.5],15],[1,15,31.0,46,[-191.7,-10.1,-194.7,-11.0,-196.2,-5.9,-193.9,-5.2],7],[1,15,31.0,46,[-172.6,-25.9,-189.7,-16.8,-191.7,-10.1],3],[1,15,31.0,46,[-181.8,-11.2,-171.2,-16.8,-163.4,-22.7,-172.6,-25.9,-191.7,-10.1,-193.9,-5.2],5],[1,15,31.0,46,[-161.4,-13.8,-158.7,-22.7,-163.1,-24.0,-163.4,-22.7],7],[1,15,31.0,46,[-171.2,-16.8,-161.4,-13.8,-163.4,-22.7],1],[1,15,31.0,46,[-194.3,-3.9,-184.8,-1.1,-181.8,-11.2,-193.9,-5.2],11],[1,15,20.0,47,[-216.9,-1.9,-199.5,3.3,-199.0,1.6,-216.4,-3.6],15],[1,19.0,22.0,48,[150.3,138.2,146.3,131.0,139.5,134.6,140.4,136.3],7],[1,19.0,22.0,48,[173.6,175.6,152.5,136.9,150.3,138.2],3],[1,19.0,22.0,48,[171.0,176.9,173.6,175.6,150.3,138.2,140.4,136.3],1],[1,19.0,22.0,48,[166.3,183.1,172.5,179.7,171.0,176.9,140.4,136.3],3],[1,19.0,22.0,48,[155.1,170.8,162.9,188.0,167.5,185.6,166.3,183.1,140.4,136.3],6],[1,19.0,22.0,48,[155.1,170.8,153.9,171.4,162.9,188.0],3],[1,19.0,22.0,48,[153.9,168.6,155.1,170.8,140.4,136.3],1],[1,19.0,22.0,48,[147.7,157.1,152.7,169.3,153.9,168.6,140.4,136.3],2],[1,19.0,22.0,48,[147.7,157.1,146.5,157.8,152.7,169.3],3],[1,19.0,22.0,48,[146.5,154.9,147.7,157.1,140.4,136.3],1],[1,19.0,22.0,48,[136.1,138.7,145.3,155.5,146.5,154.9,140.4,136.3],11],[1,22.0,24.0,49,[143.6,138.1,138.9,140.8,139.3,144.5,141.5,143.2],7],[1,22.0,24.0,49,[145.3,141.0,143.6,138.1,141.5,143.2,161.6,181.3],5],[1,22.0,24.0,49,[165.9,179.5,172.3,176.2,151.3,137.6,145.3,141.0,161.6,181.3],7],[1,22.0,24.0,49,[162.1,183.4,162.9,185.0,167.4,182.5,165.9,179.5,161.6,181.3],7],[1,22.0,24.0,49,[159.8,182.3,160.7,184.1,162.1,183.4,161.6,181.3],11],[1,24.0,28.0,50,[19.6,78.3,24.0,79.6,25.8,73.7,21.4,72.4],15],[1,24.0,28.0,51,[29.5,74.9,25.8,73.7,24.0,79.6,27.7,80.7],15],[1,26.0,30.0,52,[-123.6,-61.2,-122.8,-63.6,-124.9,-63.6,-129.1,-49.8],7],[1,26.0,30.0,52,[-123.0,-48.0,-119.4,-60.0,-123.6,-61.2,-129.1,-49.8],11],[1,27.0,31.0,53,[97.4,113.0,104.6,111.2,101.9,106.5,92.9,111.5,94.2,113.5],30],[1,27.0,31.0,53,[97.4,113.0,98.4,114.7,104.6,111.2],3],[1,28.0,32.0,54,[-30.1,63.4,-25.7,64.7,-23.9,59.0,-28.4,57.7],15],[1,28.0,32.0,55,[-77.9,42.8,-79.7,48.8,-76.3,49.8,-74.5,43.9],15],[1,28.0,32.0,56,[-71.6,51.2,-69.8,45.2,-74.5,43.9,-76.3,49.8],15],[1,28.0,32.0,57,[-20.1,60.1,-23.9,59.0,-25.7,64.7,-21.9,65.8],15],[1,42.0,46.0,58,[-151.8,-28.3,-159.9,-30.7,-162.0,-23.7,-153.9,-21.3],15],[1,48.0,52.0,59,[-183.7,-87.5,-190.9,-89.6,-193.2,-82.1,-186.2,-79.5],15],[1,53.0,56.0,60,[-145.8,-144.9,-151.8,-146.7,-153.5,-141.3,-147.4,-139.5],15],[1,65.0,68.0,61,[-224.1,-9.8,-221.4,-18.7,-226.3,-20.1,-229.0,-11.3],15],[1,89.0,92.0,62,[-115.4,25.2,-103.5,28.8,-102.2,24.4,-105.3,23.4],7],[1,89.0,92.0,62,[-128.2,24.7,-125.2,30.4,-115.4,25.2],3],[1,89.0,92.0,62,[-124.0,22.5,-128.2,24.7,-115.4,25.2,-105.3,23.4],1],[1,89.0,92.0,62,[-112.1,10.7,-126.3,18.2,-124.0,22.5,-105.3,23.4],11]], T = [[166.7,92.9,177.1,111.8,187.3,106.5,210.7,149.0,200.3,154.8,207.5,168.6,195.1,175.4,184.5,155.9,192.9,151.0,176.3,120.2,167.6,124.7,154.2,99.7],[148.7,129.6,181.6,190.2,172.7,198.9,171.1,196.5,168.2,198.0,137.7,141.8,132.2,144.6,125.5,132.0,137.6,125.6,141.9,133.2],[118.9,123.8,107.5,131.2,97.4,113.2,93.2,112.4,95.9,109.7,93.6,105.4,65.5,95.1,69.9,84.2,78.7,86.7,80.1,82.2,83.5,83.2,82.0,88.8,102.5,94.0],[-92.3,-79.8,-96.6,-78.7,-103.3,-56.6,-99.0,-52.5,-94.4,-54.9,-91.8,-51.4,-73.8,-16.7,-64.8,-14.1,-63.3,-18.9,-60.8,-18.2,-61.2,-13.0,-15.2,0.7,-16.6,6.0,35.4,20.0,34.0,25.1,71.1,34.8,72.2,31.7,74.8,32.4,74.9,35.9,91.2,42.4,93.4,35.6,104.3,38.8,102.3,45.6,110.3,47.0,106.3,60.2,98.6,58.1,96.6,64.4,85.7,61.2,87.9,53.5,69.9,51.5,28.9,39.3,29.9,35.2,-21.6,19.9,-20.7,16.1,-82.7,-4.2,-93.0,-23.1,-97.8,-20.7,-101.6,-27.6,-121.3,-35.2,-119.8,-40.7,-133.4,-45.5,-127.6,-64.5,-116.4,-60.9,-108.3,-91.0,-103.7,-89.8,-96.2,-114.3,-83.0,-110.4],[-82.9,20.3,-84.1,24.7,25.2,57.3,23.0,65.1,32.3,67.8,34.8,60.1,53.4,65.6,48.5,81.8,43.1,80.3,41.5,85.0,-124.0,33.2,-117.2,29.4,-92.5,36.8,-88.5,24.3,-99.1,21.1,-102.7,14.3],[-127.7,19.8,-139.9,26.4,-137.1,31.7,-144.1,35.4,-150.8,23.0,-142.9,18.6,-148.5,7.7,-137.1,1.8,-131.4,12.7,-133.1,13.9],[-151.5,-152.2,-139.7,-144.7,-125.2,-156.2,-114.1,-144.4,-118.1,-140.6,-121.2,-143.8,-127.2,-138.3,-130.0,-141.1,-136.7,-135.9,-142.5,-124.4,-145.3,-125.2,-146.6,-121.0,-150.7,-122.2,-153.2,-114.2,-157.5,-115.4,-159.0,-110.7,-169.2,-114.5,-160.9,-132.1,-156.7,-131.0,-153.6,-141.1,-155.2,-147.9],[-191.8,-10.2,-189.7,-16.9,-170.0,-25.3,-168.4,-30.6,-190.9,-72.4,-201.0,-75.5,-198.5,-83.7,-193.3,-82.3,-186.7,-107.0,-171.0,-102.4,-177.9,-79.6,-155.2,-37.6,-140.9,-33.2,-145.6,-17.6,-158.6,-22.5,-161.4,-13.8,-171.2,-16.7,-181.6,-11.1,-184.8,-1.0,-196.1,-5.8,-199.5,3.4,-235.5,-6.8,-231.7,-14.6,-235.2,-15.8,-231.3,-28.6,-218.7,-24.8,-220.4,-19.0],[-88.3,24.2,-92.4,37.0,-117.2,29.5,-133.6,38.3,-140.1,26.4,-127.8,19.7,-128.5,18.4,-130.3,19.3,-133.3,13.7,-106.6,-0.7,-102.8,6.4,-106.0,8.1,-99.1,21.0],[122.5,86.7,114.9,90.9,111.3,84.4,111.8,83.0,117.8,80.2,119.1,80.6],[144.1,68.2,150.1,79.0,146.8,80.7,148.0,82.9,121.6,97.3,117.3,89.6,122.5,86.7,119.7,81.6,130.1,75.9,129.4,74.5,134.9,71.5,135.6,72.8],[-102.2,-60.5,-103.5,-56.1,-110.1,-58.1,-108.7,-62.7],[-107.1,-84.4,-105.4,-90.1,-98.8,-88.2,-100.5,-82.4],[-102.2,-60.5,-108.7,-62.7,-110.1,-58.1,-116.6,-60.0,-109.1,-85.0,-95.3,-81.3],[-105.4,-90.1,-107.1,-84.4,-110.0,-85.2,-108.2,-91.0],[-90.0,-17.8,-102.4,-40.8,-92.9,-45.9,-91.7,-43.7,-89.3,-45.0,-85.1,-37.4,-87.5,-36.1,-82.7,-27.1,-80.3,-28.4,-78.0,-24.2],[110.2,47.0,106.3,60.2,98.5,57.9,96.6,64.3,85.8,61.1,88.1,53.4,85.6,52.7,85.2,54.1,70.4,49.8,69.9,51.4,28.9,39.2,30.1,35.1,-21.6,19.8,-20.5,16.1,-72.2,0.8,-71.2,-2.6,-80.6,-5.4,-82.6,-4.2,-90.0,-17.8,-78.0,-24.2,-73.9,-16.6,-64.7,-13.9,-63.2,-18.8,-60.8,-18.1,-60.2,-16.9,-61.4,-12.9,-15.2,0.7,-16.8,6.0,-11.7,7.5,-11.3,6.2,35.3,20.1,33.8,25.1,38.9,26.6,39.3,25.5,71.3,35.0,72.2,31.8,74.8,32.5,74.7,36.0,89.1,40.3,88.7,41.7,91.4,42.5,93.4,35.7,104.2,38.9,102.2,45.7,103.6,45.1],[-103.6,-89.6,-96.2,-114.2,-83.1,-110.3,-92.3,-79.9,-100.4,-82.8,-98.8,-88.2],[-89.1,-44.7,-91.7,-43.7,-92.9,-45.9,-103.1,-40.1,-106.1,-45.7,-117.7,-49.1,-114.6,-59.4,-100.9,-55.8,-99.1,-52.3,-94.4,-54.8],[-87.5,-36.1,-84.6,-38.0,-79.4,-28.3,-82.7,-27.1],[196.2,157.0,173.1,114.1,187.2,106.6,210.6,149.0],[-21.9,65.8,-30.1,63.4,-29.4,61.1,-70.9,48.9,-71.6,51.2,-79.7,48.8,-79.0,46.5,-90.0,43.2,-86.0,30.2,-17.0,50.7,-17.7,53.1,-0.2,58.3,-3.5,69.1,-21.3,63.8],[118.8,123.8,107.5,131.1,97.4,113.0,95.6,113.9,93.3,112.4,92.9,111.5,96.0,109.8,93.6,105.3,70.1,98.5,70.6,96.5,65.5,95.0,70.0,84.3,78.8,86.9,80.2,82.3,83.5,83.3,81.8,88.9,102.5,94.1,113.2,115.7,114.1,115.2],[-83.0,20.3,-90.0,43.2,-123.9,33.1,-117.2,29.5,-92.4,37.0,-88.3,24.2,-99.1,21.0,-102.6,14.4],[-114.6,-59.4,-117.7,-49.1,-106.1,-45.7,-93.0,-23.3,-97.7,-20.8,-101.5,-27.7,-116.0,-32.0,-115.6,-33.5,-121.2,-35.2,-119.6,-40.7,-133.3,-45.5,-127.6,-64.4],[184.6,155.9,193.0,151.2,196.2,157.0,200.1,154.7,207.5,168.5,195.0,175.3],[166.7,93.0,177.1,112.0,173.1,114.1,176.3,119.9,167.7,124.7,154.3,99.7],[-0.2,58.3,45.5,71.9,41.5,84.9,-21.9,65.8,-21.3,63.8,-3.5,69.1],[148.6,129.7,181.5,190.2,172.6,198.9,171.2,196.3,168.3,197.9,153.9,171.4,155.1,170.8,153.9,168.6,152.7,169.3,146.5,157.8,147.7,157.1,146.5,154.9,145.3,155.5,137.7,141.5,132.2,144.6,125.6,132.0,137.6,125.7,141.8,133.4],[-75.8,33.3,-86.0,30.2,-84.3,24.8,-74.2,27.8],[-22.9,43.0,-24.6,48.4,-66.3,36.1,-64.6,30.6],[25.1,57.3,22.8,65.1,-17.7,53.1,-17.0,50.7,-18.0,50.4,-16.4,45.0],[43.0,80.2,45.5,71.9,32.4,68.0,34.8,60.2,53.3,65.7,48.4,81.8],[-74.2,27.8,-64.6,30.6,-66.3,36.1,-75.8,33.3],[-22.9,43.0,-16.4,45.0,-18.0,50.4,-24.6,48.4],[-137.2,31.6,-144.0,35.3,-150.7,23.0,-142.7,18.7,-148.4,7.8,-137.2,1.9,-131.5,12.7,-133.3,13.7,-130.3,19.3,-128.5,18.4,-127.8,19.7,-140.1,26.4],[-217.1,-1.4,-235.4,-6.8,-233.5,-13.1,-232.2,-12.7,-231.6,-14.7,-235.1,-15.8,-231.3,-28.5,-218.8,-24.7,-220.6,-18.9,-212.5,-16.5],[-216.4,-3.6,-212.5,-16.5,-194.6,-11.1,-198.5,1.7],[-136.7,-136.1,-142.6,-124.5,-155.8,-128.5,-152.0,-140.8,-155.1,-141.8,-156.1,-143.6,-155.1,-147.9,-153.5,-147.4,-153.1,-148.8,-150.1,-147.9,-149.0,-151.4,-144.3,-149.4,-145.3,-146.3,-138.0,-144.2,-134.8,-147.2,-130.8,-143.0,-134.0,-139.9,-133.0,-138.8],[-149.1,-151.1,-150.1,-147.9,-153.1,-148.8,-153.5,-147.4,-154.6,-147.7,-153.8,-151.2,-151.5,-152.1],[-138.9,-145.3,-130.1,-153.4,-129.2,-152.4,-125.2,-156.1,-114.2,-144.4,-118.1,-140.7,-121.1,-144.0,-127.2,-138.4,-129.9,-141.3,-133.0,-138.4,-134.0,-139.9,-130.8,-143.0,-134.8,-147.2,-138.0,-144.2],[-182.5,-54.0,-189.5,-67.1,-188.3,-67.7,-190.9,-72.5,-200.9,-75.5,-198.4,-83.6,-193.2,-82.1,-190.5,-94.1,-175.0,-89.5,-178.0,-79.6,-175.4,-74.6,-174.0,-75.3,-167.0,-62.2],[-159.0,-110.8,-169.1,-114.5,-166.3,-123.7,-163.6,-122.9,-160.8,-132.0,-156.7,-130.8,-153.5,-141.3,-152.0,-140.8,-155.8,-128.5,-145.4,-125.3,-146.7,-121.1,-150.8,-122.4,-153.3,-114.3,-157.5,-115.5],[-179.1,-47.7,-182.5,-54.0,-167.0,-62.2,-163.6,-55.9],[-157.8,-42.3,-155.2,-37.5,-141.0,-33.2,-145.7,-17.7,-163.1,-24.0,-163.4,-22.7,-170.0,-24.7,-168.2,-30.5,-170.8,-35.4,-172.1,-34.7,-179.1,-47.7,-163.6,-55.9,-156.6,-43.0],[-190.5,-94.1,-186.6,-107.0,-171.1,-102.3,-175.0,-89.5],[-196.2,-5.9,-194.7,-11.0,-191.7,-10.1,-189.7,-16.8,-172.6,-25.9,-163.4,-22.7,-163.1,-24.0,-158.7,-22.7,-161.4,-13.8,-171.2,-16.8,-181.8,-11.2,-184.8,-1.1,-194.3,-3.9,-193.9,-5.2],[-199.0,1.6,-199.5,3.3,-216.9,-1.9,-216.4,-3.6],[139.5,134.6,146.3,131.0,150.3,138.2,152.5,136.9,173.6,175.6,171.0,176.9,172.5,179.7,166.3,183.1,167.5,185.6,162.9,188.0,153.9,171.4,155.1,170.8,153.9,168.6,152.7,169.3,146.5,157.8,147.7,157.1,146.5,154.9,145.3,155.5,136.1,138.7,140.4,136.3],[141.5,143.2,139.3,144.5,138.9,140.8,143.6,138.1,145.3,141.0,151.3,137.6,172.3,176.2,165.9,179.5,167.4,182.5,162.9,185.0,162.1,183.4,160.7,184.1,159.8,182.3,161.6,181.3],[25.8,73.7,24.0,79.6,19.6,78.3,21.4,72.4],[24.0,79.6,25.8,73.7,29.5,74.9,27.7,80.7],[-124.9,-63.6,-122.8,-63.6,-123.6,-61.2,-119.4,-60.0,-123.0,-48.0,-129.1,-49.8],[92.9,111.5,101.9,106.5,104.6,111.2,98.4,114.7,97.4,113.0,94.2,113.5],[-23.9,59.0,-25.7,64.7,-30.1,63.4,-28.4,57.7],[-76.3,49.8,-79.7,48.8,-77.9,42.8,-74.5,43.9],[-74.5,43.9,-69.8,45.2,-71.6,51.2,-76.3,49.8],[-25.7,64.7,-23.9,59.0,-20.1,60.1,-21.9,65.8],[-162.0,-23.7,-159.9,-30.7,-151.8,-28.3,-153.9,-21.3],[-193.2,-82.1,-190.9,-89.6,-183.7,-87.5,-186.2,-79.5],[-153.5,-141.3,-151.8,-146.7,-145.8,-144.9,-147.4,-139.5],[-226.3,-20.1,-221.4,-18.7,-224.1,-9.8,-229.0,-11.3],[-102.2,24.4,-103.5,28.8,-115.4,25.2,-125.2,30.4,-128.2,24.7,-124.0,22.5,-126.3,18.2,-112.1,10.7,-105.3,23.4]];/*END*/
  ISO.landmark('ihmezentrum', H => {
    const { f2, rnd } = H;
    // Stücke vorbereiten: [kind, z0, z1, id, xy…, mask] → Objekt mit Mitte und Ecken
    const P = D.map((d, n) => {
      const v = []; for (let i = 0; i < d[4].length; i += 2) v.push([d[4][i], d[4][i + 1]]);
      const cx = v.reduce((a, p) => a + p[0], 0) / v.length, cy = v.reduce((a, p) => a + p[1], 0) / v.length;
      return { n, k: d[0], z0: d[1], z1: d[2], part: d[3], v, m: d[5], cx, cy };
    });
    const fp = [Math.min(...P.flatMap(p => p.v.map(q => q[0]))), Math.min(...P.flatMap(p => p.v.map(q => q[1]))), Math.max(...P.flatMap(p => p.v.map(q => q[0]))), Math.max(...P.flatMap(p => p.v.map(q => q[1])))];

    /* ---------- Sortierung: konvexe Stücke, trennende Gerade → was näher am Betrachter liegt, kommt später ---------- */
    function sepSide(A, B, vx, vy) {            // -1: A vor B zeichnen, 1: B vor A, 0: keine trennende Gerade / egal
      const test = (X, Y) => {
        for (let i = 0; i < X.length; i++) {
          const a = X[i], b = X[(i + 1) % X.length], nx = a[1] - b[1], ny = b[0] - a[0];   // Außennormale wie K.wall: (−dy, dx)
          const ref = nx * a[0] + ny * a[1];
          if (Y.every(q => nx * q[0] + ny * q[1] >= ref - 1e-6)) return [nx, ny];             // Y liegt ganz außerhalb von X
        }
        return null;
      };
      let n = test(A, B);
      if (n) return (n[0] * vx + n[1] * vy) > 1e-6 ? -1 : (n[0] * vx + n[1] * vy) < -1e-6 ? 1 : 0;   // B hinter A-Kante … s.u.
      n = test(B, A);
      if (n) return (n[0] * vx + n[1] * vy) > 1e-6 ? 1 : (n[0] * vx + n[1] * vy) < -1e-6 ? -1 : 0;
      return 2;                                   // überlappend
    }
    const order = K => {
      const [vx, vy] = K.view, n = P.length, before = Array.from({ length: n }, () => new Set()), indeg = new Array(n).fill(0);
      const dep = p => p.cx * vx + p.cy * vy;
      const add = (a, b) => { if (!before[a].has(b)) { before[a].add(b); indeg[b]++; } };
      for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
        const A = P[i], B = P[j];
        if (A.z1 <= B.z0 + 1e-6 && A.z0 < B.z0) { // B steht auf A (oder höher): erst A – gilt nur, wenn sich die Grundrisse berühren
          const s = sepSide(A.v, B.v, vx, vy); if (s === 2) { add(i, j); continue; }
        }
        if (B.z1 <= A.z0 + 1e-6 && B.z0 < A.z0) { const s = sepSide(A.v, B.v, vx, vy); if (s === 2) { add(j, i); continue; } }
        const s = sepSide(A.v, B.v, vx, vy);
        if (s === -1) add(i, j); else if (s === 1) add(j, i);
        else if (s === 2) { const da = dep(A), db = dep(B); if (da < db) add(i, j); else if (db < da) add(j, i); }
      }
      const out = [], ready = [];
      for (let i = 0; i < n; i++) if (!indeg[i]) ready.push(i);
      const done = new Set();
      while (out.length < n) {
        if (!ready.length) {                       // Zyklus: das am weitesten hinten liegende Stück zuerst
          let best = -1; for (let i = 0; i < n; i++) if (!done.has(i) && (best < 0 || dep(P[i]) < dep(P[best]))) best = i;
          indeg[best] = 0; ready.push(best);
        }
        ready.sort((a, b) => dep(P[a]) - dep(P[b]));
        const i = ready.shift(); if (done.has(i)) continue; done.add(i); out.push(i);
        before[i].forEach(j => { if (!done.has(j) && --indeg[j] <= 0 && !ready.includes(j)) ready.push(j); });
      }
      return out.map(i => P[i]);
    };

    /* ---------- Fassaden (Wandkoordinaten: u nach rechts, v nach unten ab Oberkante) ---------- */
    const f1 = v => (Math.round(v * 10) / 10).toString();
    const rect = (x, y, w, h) => `M${f1(x)} ${f1(y)}h${f1(w)}v${f1(h)}h${f1(-w)}z`;
    const MAT = { 0: 'kc', 1: 'kc', 2: 'pl' };
    // Fensterfeld: ein Pfad je (Klasse × Etagengruppe)
    function windows(len, h, o) {
      const { fh, bay, ww, wh, sill, mx } = o, acc = {}, rows = Math.floor((h - mx) / fh);
      if (rows < 1 || len < ww + 2 * mx) return '';
      const nb = Math.max(1, Math.floor((len - 2 * mx + (bay - ww)) / bay)), off = (len - (nb * bay - (bay - ww))) / 2;
      for (let r = 0; r < rows; r++) {
        const yb = h - r * fh - sill, f = Math.min(4, 1 + Math.floor(4 * r / rows));
        if (yb - wh < .4) continue;
        for (let b = 0; b < nb; b++) {
          const q = rnd(), c = q < o.pOff ? ' off' : q < o.pOff + o.pDim ? ' dim' : q < o.pOff + o.pDim + o.pHi ? ' hi' : '';
          const key = f + c; (acc[key] = acc[key] || []).push(rect(off + b * bay, yb - wh, ww, wh));
        }
      }
      return Object.entries(acc).map(([k, v]) => { const [f, ...c] = k.split(' '); return `<path class="wn${c.length ? ' ' + c.join(' ') : ''}" data-f="${f}" d="${v.join('')}"/>`; }).join('');
    }
    const lines = (len, ys) => ys.length && len >= 6 ? `<path class="dt" d="${ys.map(y => `M0 ${f1(y)}H${f1(len)}`).join('')}"/>` : '';
    const STRIP = { fh: 3.1, bay: 3.8, ww: 2.2, wh: 1.4, sill: .9, mx: 1.2, pOff: .42, pDim: .22, pHi: .06 };
    const TOWER = { fh: 3.2, bay: 2.9, ww: 1.9, wh: 1.7, sill: .9, mx: 1.0, pOff: .44, pDim: .22, pHi: .05 };
    function deco(p) {
      return (len, h) => {
        if (len < 3) return '';
        if (p.k === 0) {                       // Sockel: Ladenzeile unten, Betonbänder darüber
          let s = '', u = 1.2, f = 0;
          while (u < len - 2.5 && h > 5) { const w = 3 + rnd() * 5, q = rnd(), c = q < .22 ? ' off' : q < .5 ? ' dim' : q < .62 ? ' hi' : ''; s += `<path class="wn${c}" data-f="1" d="${rect(u, h - 4.2, Math.min(w, len - 1.2 - u), 2.6)}"/>`; u += w + 1.1 + rnd() * 1.6; f++; }
          const ys = []; for (let y = h - 5.2; y > 1; y -= 3.2) ys.push(y);
          return s + lines(len, ys);
        }
        const o = p.k === 2 ? TOWER : STRIP;
        let s = windows(len, h, o);
        if (p.part === 9 || p.part === 10) s += `<path class="wsl" fill="#a8322c" d="${rect(len * .38, 0, 1.3, h)}"/>`;   // roter Streifen der Südtürme
        if (p.part === 8 && len > 10) s += `<path class="wn hi" data-f="4" d="${rect(len * .25, 1.2, len * .5, 2.6)}"/>`;   // enercity-Schriftzug oben
        const ys = []; for (let y = h - o.fh; y > 1; y -= o.fh) ys.push(y);
        return s + lines(len, ys);
      };
    }

    // Wand wie K.wall, aber Anstrahlungs-Streifen nur bei großen Wänden (spart ~25 % SVG)
    const wall2 = (K, L, R, z0, z1, mat, deco) => {
      const dx = R[0] - L[0], dy = R[1] - L[1], len = Math.hypot(dx, dy), nx = -dy / len, ny = dx / len;
      if (K.facing(nx, ny) <= 1e-6) return '';
      const h = z1 - z0, t = K.plane([L[0], L[1], z1], [dx / len, dy / len, 0], [0, 0, -1]);
      let sh = '';
      if (len >= 9 && h >= 9) sh = `<rect class="wsh" fill="#000" opacity="0" width="${f2(len)}" height="${f2(h * .5)}"/><rect class="wsh" fill="#000" opacity="0" width="${f2(len)}" height="${f2(h * .22)}"/><rect class="wsl" fill="#FFCF73" opacity="0" y="${f2(h * .78)}" width="${f2(len)}" height="${f2(h * .22)}"/>`;
      return `<g transform="${t}"><rect class="${mat} ${ny * K.view[0] - nx * K.view[1] >= 0 ? 'fr' : 'sd'}" width="${f2(len)}" height="${f2(h)}"/>${sh}${deco ? deco(len, h) : ''}</g>`;
    };
    /* ---------- Zeichnen ---------- */
    const draw = K => {
      let s = '';
      const topDone = new Set();
      // Deck zwischen Fluss- und Südriegel: in Wirklichkeit liegt dort kein Straßenraum, sondern die geschlossene Dachebene des Sockels (Kader 1, 19)
      s += K.poly(DECK.map(q => [q[0], q[1], Z0 + 9.6]), 'kc tp');
      order(K).forEach(p => {
        const mat = MAT[p.k], v = p.v, n = v.length;
        // Dach eines Teils als EIN Polygon (keine Nähte der Zerlegung), gezeichnet beim ersten Stück
        if (!topDone.has(p.part)) { topDone.add(p.part); const t = T[p.part]; const pts = []; for (let i = 0; i < t.length; i += 2) pts.push([t[i], t[i + 1], Z0 + p.z1]); s += K.poly(pts, mat + ' tp'); }
        for (let i = 0; i < n; i++) if (p.m >> i & 1) s += wall2(K, v[i], v[(i + 1) % n], Z0 + p.z0, Z0 + p.z1, mat, deco(p));
      });
      return s;
    };
    // konvexe Hülle der Eckpunkte beider Riegel (x −100…95 m) = Deck zwischen ihnen
    const DECK = (() => {
      const pts = P.flatMap(p => p.v).filter(q => q[0] >= -100 && q[0] <= 95 && q[1] > -10 && q[1] < 80).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
      const cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]), lo = [], up = [];
      pts.forEach(q => { while (lo.length > 1 && cr(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); });
      [...pts].reverse().forEach(q => { while (up.length > 1 && cr(up[up.length - 2], up[up.length - 1], q) <= 0) up.pop(); up.push(q); });
      return lo.slice(0, -1).concat(up.slice(0, -1));
    })();
    const M = [{ id: 'ihme', fp, draw }];
    return { mods: M, lc: [0, 0], z0: 0, top: [-140, 60, Z0 + 92], pin: [-40, 14, Z0 + 96], label: 'Ihme-Zentrum', h: 92, len: 150 };
  });
})();


;/* ===== kreuzkirche.js ===== */
/* Kreuzkirche (Schloss- und Stadtkirche St. Crucis, Hannover) – Modul v2, nach Google-Earth-Ansichten (Blick 331°, 61°, 241°) und OSM-Umriss w29348078.
   Lokal: x Ost (Längsachse), y Süd, z Höhe, Gelände z = 1. Gesamtlänge 46 m.
   Westturm aus hellem Bruchstein (≈ 9,6 × 11,6 m) mit Kupferzwickeln und achteckigem Glockengeschoss, darüber der barocke Kupferhelm: Glocke, Laterne, schlanke Spitze.
   Helles Schiff mit Strebepfeilern und roter Dachhaube, polygonaler Chorschluss, Anbau im Nordosten. Höhen aus den Ansichten geschätzt. */
ISO.landmark('kreuzkirche', H => {
  const { f2, hl, vl, winG, wins, roofPlane, garch, setSeed, rnd } = H;
  const Z0 = 1, M = [], add = m => (M.push(m), m);
  const TX = 9.6, TY0 = 0, TY1 = 11.6;                    // Turm
  const NX = 38.5, NY0 = -.7, NY1 = 12.6, NC = (NY0 + NY1) / 2, EAVE = 10.5, RIDGE = 21;   // Schiff
  const TC = [TX / 2, (TY0 + TY1) / 2];
  // Bruchstein: kurze, unregelmäßige Lagerfugen (ein Pfad)
  const rubble = (len, h, n = 1) => { let d = ''; setSeed(23); for (let y = 1; y < h - .4; y += 1.05) { let x = rnd() * 2; while (x < len - .6) { const l = .5 + rnd() * 1.1; if (rnd() < .5 * n) d += `M${f2(x)} ${f2(y)}h${f2(Math.min(l, len - x - .1))}`; x += l + .3 + rnd() * 1.2; } } return `<path class="dt" opacity=".45" d="${d}"/>`; };
  // achteckiger Körper aus einzelnen Flächen (klare Licht-/Schattenkanten)
  const oct = (K, prof, mat, deco) => {
    let s = '';
    for (let j = 0; j < prof.length - 1; j++) {
      const [z0, r0] = prof[j], [z1, r1] = prof[j + 1], fs = [];
      for (let i = 0; i < 8; i++) {
        const a0 = Math.PI * (i / 4 - .125), a1 = a0 + Math.PI / 4, p = (r, a, z) => [TC[0] + r * Math.cos(a), TC[1] + r * Math.sin(a), Z0 + z];
        fs.push([K.facing(Math.cos((a0 + a1) / 2), Math.sin((a0 + a1) / 2)), p(r0, a1, z0), p(r0, a0, z0), p(r1, a0, z1), p(r1, a1, z1), i]);
      }
      fs.sort((a, b) => a[0] - b[0]).forEach(([v, a, b, c, d, i]) => {
        if (Math.abs(r0 - r1) < .01) { if (v > .01) s += K.wall([a[0], a[1]], [b[0], b[1]], Z0 + z0, Z0 + z1, mat, deco && deco[j]); }
        else s += K.face([a, b, c, d], mat);
      });
    }
    return s;
  };
  /* ---------- Turm ---------- */
  add({ id: 'kkTower', o: .5, fp: [0, TY0, TX, TY1], draw: K => {
    const HS = 24, edge = (len, h) => { let q = ''; for (let y = .4; y < h - .4; y += 1.3) { const w = (Math.round(y / 1.3) % 2) ? 1.2 : .75; q += `<path class="dt" d="M0 ${f2(y)}H${f2(w)}V${f2(y + 1.3)}M${f2(len)} ${f2(y)}H${f2(len - w)}V${f2(y + 1.3)}"/>`; } return q; };
    const west = door => (len, h) => rubble(len, h) + edge(len, h) + hl(0, len, h - 8.2) + hl(0, len, h - 8.5) + hl(0, len, h - 1)
      + wins(winG(len / 2 - .8, 9.4, 1.6, 4.2, 2) + `<rect class="wn dim" data-f="3" x="${f2(len / 2 - .35)}" y="4" width=".7" height="1.7"/>`
      + (door ? `<path class="wn dim" data-f="0" d="${garch(len / 2 - 1.3, h - 4.8, 2.6, 4.8)}"/>` : '')) + (door ? `<path class="dt" d="${garch(len / 2 - 1.8, h - 5.5, 3.6, 5.5)}"/>` : '');
    let s = K.box(0, TY0, Z0, TX, TY1, HS, 'rs', { S: west(false), E: west(false), W: west(true), N: west(false) });
    // Glockengeschoss: Achteck aus Stein, an den vier Ecken Kupferzwickel
    const R = 5.45, bell = (len, h) => rubble(len, h, .6) + hl(0, len, .5) + `<path class="lv" d="${garch(len / 2 - .75, 1.5, 1.5, 3.6)}"/><path class="dt" d="M${f2(len / 2)} 1.7V5.1M${f2(len / 2 - .7)} 3h1.4M${f2(len / 2 - .7)} 3.9h1.4"/>`;
    const c = Math.cos(Math.PI / 8) * R, t = Math.sin(Math.PI / 8) * R, [cx, cy] = TC;
    [[0, TY0, -1, -1], [TX, TY0, 1, -1], [0, TY1, -1, 1], [TX, TY1, 1, 1]].sort((a, b) => K.facing(a[2], a[3]) - K.facing(b[2], b[3])).forEach(([x, y, sx, sy], i) => {
      const a = [cx + sx * c, cy + sy * t, Z0 + HS + 4.6], b = [cx + sx * t, cy + sy * c, Z0 + HS + 4.6], e = [x, y, Z0 + HS], ax = [cx + sx * c, y, Z0 + HS], mid = [cx + sx * (c + t) / 2, cy + sy * (c + t) / 2, Z0 + HS + 4.6];
      if (i === 3) s += '§';                                                                  // Zwickel vorn erst nach dem Achteck
      s += K.face([e, [cx + sx * c, cy - sy * 0 + sy * t, Z0 + HS], mid], 'cu') + K.face([e, [cx + sx * t, cy + sy * c, Z0 + HS], mid], 'cu');
    });
    const [back, front] = s.split('§');
    s = back + oct(K, [[HS, R], [HS + 6, R]], 'rs', [bell]) + front;
    // Kupferhelm: Traufe, geschwungene Glocke, Laterne, schlanke Spitze
    const z = HS + 6;
    s += oct(K, [[z, R + .55], [z + .9, R + .2], [z + 3, 4.3], [z + 5.4, 2.9]], 'cu');
    s += oct(K, [[z + 5.4, 3.2], [z + 5.9, 2.6]], 'cu') + oct(K, [[z + 5.9, 2.25], [z + 9.2, 2.25]], 'cu', [(len, h) => wins(`<path class="wn hi" data-f="4" d="${garch(len / 2 - .5, .5, 1, h - .8)}"/>`)]);
    s += oct(K, [[z + 9.2, 3], [z + 9.8, 2.75], [z + 12.2, 1.85], [z + 17, 1.15], [z + 26.4, .12]], 'cu');
    s += H.lathe(K, cx, cy, [[Z0 + z + 26.2, .1], [Z0 + z + 26.6, .42], [Z0 + z + 27, .1]], 'cu', 0) + `<path class="dt cu-d" d="${K.path([[cx, cy, Z0 + z + 27], [cx, cy, Z0 + z + 29.4]])}${K.path([[cx, cy - .7, Z0 + z + 28.5], [cx, cy + .7, Z0 + z + 28.5]])}"/>`;
    return s;
  } });
  /* ---------- Schiff mit Chor ---------- */
  const AP = [[NX, NY1], [NX + 4.6, NY1 - 2.4], [NX + 6.6, NC + 2.6], [NX + 6.6, NC - 2.6], [NX + 4.6, NY0 + 2.4], [NX, NY0]];
  const bayW = (len, h) => { let q = rubble(len, h, .5) + hl(0, len, .45) + hl(0, len, h - 1.1), w = ''; const n = 6, st = (len - 1) / n;
    for (let i = 0; i < n; i++) { const u = .6 + (i + .5) * st; w += winG(u - 1, 2, 2, h - 4.2, 1, i % 4 === 3 ? ' dim' : ' '); q += `<path class="dt" d="${garch(u - 1.3, 1.7, 2.6, h - 3.7)}"/>`; }
    return q + wins(w); };
  add({ id: 'kkNave', o: .2, fp: [TX, NY0, NX + 7, NY1], draw: K => {
    const Z = Z0 + EAVE, apse = [];
    let s = K.wall([NX, NY0], [TX, NY0], Z0, Z, 'pl', bayW) + K.wall([TX, NY1], [NX, NY1], Z0, Z, 'pl', bayW);
    for (let i = 0; i < 5; i++) apse.push(K.wall(AP[i], AP[i + 1], Z0, Z, 'pl', (len, h) => rubble(len, h, .5) + hl(0, len, .45) + hl(0, len, h - 1.1) + wins(winG(len / 2 - .9, 2, 1.8, h - 4.2, 1, ' hi'))));
    s += K.facing(0, 1) > 0 ? apse.reverse().join('') : apse.join('');
    // Strebepfeiler
    const st = (NX - TX - 1) / 6, but = (x, y, sy) => { const y0 = sy > 0 ? NY1 : NY0 - 1.1; return K.box(x - .45, y0, Z0, .9, 1.1, EAVE - 2.6, 'pl', {}, false) + K.face([[x - .45, y0 + (sy > 0 ? 1.1 : 0), Z0 + EAVE - 2.6], [x + .45, y0 + (sy > 0 ? 1.1 : 0), Z0 + EAVE - 2.6], [x + .45, y0 + (sy > 0 ? 0 : 1.1), Z0 + EAVE - 1.2], [x - .45, y0 + (sy > 0 ? 0 : 1.1), Z0 + EAVE - 1.2]], 'tl'); };
    const xs = []; for (let i = 1; i <= 6; i++) xs.push(TX + .6 + i * st);
    if (K.view[0] < 0) xs.reverse();
    if (K.facing(0, 1) > 0) xs.forEach(x => { s += but(x, NY1, 1); }); else xs.forEach(x => { s += but(x, NY0, -1); });
    // Dach: steiler Sattel, zum Chor abgewalmt
    const o = .45, E = [NX - 1.2, NC, Z0 + RIDGE], G = AP.map(([x, y]) => [x + (x > NX ? o : 0), y + (y > NC ? o : -o), Z]);
    s += roofPlane(K, [[NX, NY0 - o, Z], [TX, NY0 - o, Z], [TX, NC, Z0 + RIDGE], E]);
    s += K.wall([TX, NY0], [TX, NY1], Z, Z + .01, 'pl', len => `<path class="pl fr" d="M0 0L${f2(len / 2)} ${f2(EAVE - RIDGE)}L${f2(len)} 0Z"/>`);
    const hips = []; for (let i = 0; i < 5; i++) hips.push(K.face([G[i], G[i + 1], E], 'tl'));
    s += (K.facing(0, 1) > 0 ? hips.reverse() : hips).join('');
    s += roofPlane(K, [[TX, NY1 + o, Z], [NX, NY1 + o, Z], E, [TX, NC, Z0 + RIDGE]]);
    // zwei kleine Gauben
    [17, 28].forEach(x => { const t = .3, y = (NY1 + o) + (NC - NY1 - o) * t, zz = Z + (Z0 + RIDGE - Z) * t; if (K.facing(0, 1) > 0) s += K.box(x, y - 1, zz, 1.3, 1, .9, 'tl', { S: (l, h) => wins(`<rect class="wn dim" data-f="3" x=".3" y=".2" width="${f2(l - .6)}" height="${f2(h - .3)}"/>`) }, true); });
    return s;
  } });
  /* ---------- Anbau im Nordosten ---------- */
  add({ id: 'kkAnnex', o: .2, fp: [27, NY0 - 6.5, 42, NY0], parent: 'kkNave', side: 'N', draw: K => {
    const f = (len, h) => { let w = ''; for (let u = 1.6; u < len - 1.6; u += 3.2) w += winG(u - .1, 1.4, 1.4, 3, 0); return hl(0, len, .4) + wins(w); };
    return K.box(27, NY0 - 6.5, Z0, 15, 6.5, 6.4, 'pl', { N: f, E: f, W: f }, false) + K.face([[42.3, NY0 - 6.8, Z0 + 6.4], [26.7, NY0 - 6.8, Z0 + 6.4], [26.7, NY0, Z0 + 9.6], [42.3, NY0, Z0 + 9.6]], 'tl')
      + K.face([[42, NY0 - 6.5, Z0 + 6.4], [42, NY0, Z0 + 6.4], [42, NY0, Z0 + 9.6]], 'pl') + K.face([[27, NY0 - 6.5, Z0 + 6.4], [27, NY0, Z0 + 6.4], [27, NY0, Z0 + 9.6]], 'pl');
  } });
  return { mods: M, lc: [23, 5.9], z0: 0, top: [TC[0], TC[1], 60], pin: [TC[0], TC[1], 63], label: 'Kreuzkirche', h: 59, len: 46 };
});


;/* ===== kroepcke.js ===== */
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


;/* ===== landesmuseum.js ===== */
/* Niedersächsisches Landesmuseum (Hubert Stier, 1897–1902) – Modul v3 (nach Google-Earth-Kadern ref/landesmuseum/foto/: Glasoberlichter statt Schieferwalm, Rotunde im Hof, Kupfer-Gauben), Fotos: ref/landesmuseum/ (Wikimedia, siehe quellen.txt)
   Lokales System = Mindestrechteck des OSM-Umrisses (r364529), 83 × 66 m: lokal +y = Hauptfassade zur Willy-Brandt-Allee, +x nach rechts im Frontfoto.
   Grundriss (OSM): Vierflügelanlage um einen Hof – Frontflügel (rechts/links vom Mittelrisalit), zwei Seitenflügel, Rückflügel; Eckpavillons mit Segmentgiebel
   und geschweiften Dächern; Mittelrisalit (nur ≈ 3 m vorgezogen) mit drei hohen Bogenfenstern und Walmdach; Sockel mit Rustika, Bogenfenster zwischen Pilastern,
   Reliefband, Balustrade mit Vasen. Sandstein. Alle Bauteile haben getrennte Grundrisse (keine Überlappung → keine Sortierfehler). */
(() => {
  const Z0 = 1;
  ISO.landmark('landesmuseum', H => {
    const { f2, hl, vl, winA, winR, wins, lathe } = H, M = [], add = m => (M.push(m), m);
    const HW = 15.5, HP = 20.5, HR = 23.6;          // Traufe Flügel / Pavillons / Risalit

    // ---------- Fassadenhilfen (Wandkoordinaten: u nach rechts, v nach unten ab Oberkante) ----------
    // Balustrade mit Docken und Vasen über dem Kranzgesims
    const balustrade = (len, vases = 4.6) => {
      let s = hl(0, len, 1.0) + hl(0, len, 1.5) + hl(0, len, 2.0);
      for (let u = .5; u < len - .2; u += .8) s += vl(u, 1.0, 1.5);
      for (let u = 2.2; u < len - 1; u += vases) s += `<path class="dt" d="M${f2(u - .5)} 0V-.5L${f2(u - .3)} -1.1H${f2(u + .3)}L${f2(u + .5)} -.5V0"/>`;
      return s;
    };
    // Rustika-Sockel mit kleinen Kellerfenstern
    const plinth = (len, h, top, step = 4.6, f = 0) => {
      let s = hl(0, len, top), w = '';
      for (let v = top + 1.1; v < h - .4; v += 1.1) s += hl(0, len, v);
      for (let u = step / 2; u < len - step / 3; u += step) w += winR(u - .6, top + 1.7, 1.2, 1.5, f);
      return s + wins(w);
    };
    // Flügelfassade: Reliefband, Bogenfenster zwischen Pilastern, Sockel
    const wingS = (step = 4.6, lead = 0, ww = 2.4) => (len, h) => {
      let q = balustrade(len) + hl(0, len, 2.3) + hl(0, len, 4.3), w = '';
      const n = Math.max(1, Math.floor((len - 1.6) / step)), x0 = (len - (n - 1) * step) / 2;
      for (let i = 0; i < n; i++) {
        const u = x0 + i * step;
        w += winA(u - ww / 2, 5.4, ww, 5.2, 1);
        q += `<path class="dt" d="M${f2(u - ww / 2 - .3)} 2.7h${f2(ww + .6)}V4.0h-${f2(ww + .6)}Z"/>` + hl(u - ww / 2 - .4, u + ww / 2 + .4, 5.1);                  // Reliefplatte über dem Fenster
        if (i < n - 1) q += vl(u + step / 2, 2.3, 11.2);                                                           // Pilaster
      }
      q += vl(.5, 2.3, 11.2) + vl(len - .5, 2.3, 11.2) + hl(0, len, 11.2);
      return q + wins(w) + plinth(len, h, 11.7, step);
    };
    // Seiten und Rückseite (ruhiger): Bogenfenster in zwei Geschossen
    const plain = (len, h, step = 4.6) => {
      let q = balustrade(len, 5.6) + hl(0, len, 2.3), w = '';
      const n = Math.max(1, Math.floor((len - 1.6) / step)), x0 = (len - (n - 1) * step) / 2;
      for (let i = 0; i < n; i++) w += winA(x0 + i * step - 1.1, 3.6, 2.2, 5.0, 1);
      return q + hl(0, len, 9.4) + wins(w) + plinth(len, h, h - 5.6, step);
    };
    // Dächer: waagerechte Schieferreihen
    const courses = (K, p, mat, step) => {
      const dc = mat === 'tl' ? 'dt tl-d' : mat === 'cu' ? 'dt cu-d' : 'dt sl-d', iL = p.length === 4 ? 3 : 2, n = Math.max(2, Math.round(Math.hypot(p[iL][0] - p[0][0], p[iL][1] - p[0][1]) / step));
      let s = '';
      for (let i = 1; i < n; i++) { const t = i / n, A = p[0].map((q, j) => q + (p[iL][j] - q) * t), B = p[1].map((q, j) => q + (p[2][j] - q) * t); s += `<path class="${dc}" d="${K.path([A, B])}"/>`; }
      return K.face(p, mat, s);
    };
    const hipC = (K, x0, y0, x1, y1, ze, zr, mat = 'sl', step = 2) => {
      const w = x1 - x0, d = y1 - y0, alongX = w >= d, h = Math.min(w, d) / 2; let a, b;
      if (alongX) { const ym = (y0 + y1) / 2; a = [x0 + h, ym, zr]; b = [x1 - h, ym, zr]; } else { const xm = (x0 + x1) / 2; a = [xm, y0 + h, zr]; b = [xm, y1 - h, zr]; }
      const c00 = [x0, y0, ze], c10 = [x1, y0, ze], c11 = [x1, y1, ze], c01 = [x0, y1, ze];
      const pl = alongX ? [[c00, c10, b, a], [c10, c11, b], [c11, c01, a, b], [c01, c00, a]] : [[c00, c10, a], [c10, c11, b, a], [c11, c01, b], [c01, c00, a, b]];
      return pl.map(p => courses(K, p, mat, step)).join('');
    };
    // geschweiftes Pavillondach: steiler Fuß (Mansarde) + flache Haube
    const bell = (K, x0, y0, x1, y1, ze, zm, zt, ins) => {
      const a = [x0 + ins, y0 + ins], b = [x1 - ins, y1 - ins];
      const P = (x, y, z) => [x, y, z];
      const lo = [[P(x0, y0, ze), P(x1, y0, ze), P(b[0], a[1], zm), P(a[0], a[1], zm)], [P(x1, y0, ze), P(x1, y1, ze), P(b[0], b[1], zm), P(b[0], a[1], zm)],
        [P(x1, y1, ze), P(x0, y1, ze), P(a[0], b[1], zm), P(b[0], b[1], zm)], [P(x0, y1, ze), P(x0, y0, ze), P(a[0], a[1], zm), P(a[0], b[1], zm)]];
      return lo.map(p => courses(K, p, 'sl', 1.4)).join('') + hipC(K, a[0], a[1], b[0], b[1], zm, zt, 'sl', 1.6);
    };
    // flache Schieferdächer der Flügel (hinter der Balustrade nur leicht geneigt)
    const flat = (K, x0, y0, x1, y1, z) => K.face([[x0, y0, z], [x1, y0, z], [x1, y1, z], [x0, y1, z]], 'sl');
    const saddleX = (K, x0, y0, x1, y1, ze, zr) => { const ym = (y0 + y1) / 2; return courses(K, [[x0, y1, ze], [x1, y1, ze], [x1, ym, zr], [x0, ym, zr]], 'sl', 2) + courses(K, [[x1, y0, ze], [x0, y0, ze], [x0, ym, zr], [x1, ym, zr]], 'sl', 2) + K.face([[x1, y1, ze], [x1, y0, ze], [x1, ym, zr]], 'pl') + K.face([[x0, y0, ze], [x0, y1, ze], [x0, ym, zr]], 'pl'); };
    const saddleY = (K, x0, y0, x1, y1, ze, zr) => { const xm = (x0 + x1) / 2; return courses(K, [[x1, y1, ze], [x1, y0, ze], [xm, y0, zr], [xm, y1, zr]], 'sl', 2) + courses(K, [[x0, y0, ze], [x0, y1, ze], [xm, y1, zr], [xm, y0, zr]], 'sl', 2) + K.face([[x0, y1, ze], [x1, y1, ze], [xm, y1, zr]], 'pl') + K.face([[x1, y0, ze], [x0, y0, ze], [xm, y0, zr]], 'pl'); };
    // v3: Flügeldächer = flache Dachterrasse (hinter der Balustrade) + Glasoberlicht (Kader: weiße Glasbänder), nicht Schiefer-Walm
    const deck = (K, x0, y0, x1, y1) => K.face([[x0, y0, Z0 + HW], [x1, y0, Z0 + HW], [x1, y1, Z0 + HW], [x0, y1, Z0 + HW]], 'st tp');
    const sky = (K, x0, y0, x1, y1, h = 2.8) => hipC(K, x0, y0, x1, y1, Z0 + HW, Z0 + HW + h, 'pl tp', 1.6);
    // kleine grüne Kupfer-Gauben auf den Pavillondächern
    const dormer = (K, x, y, z) => lathe(K, x, y, [[z, .95], [z + .5, .95], [z + 1.1, .6], [z + 1.45, .1]], 'cu', 0);
    // Segmentgiebel mit Rundfenster auf der Front des Pavillons (wird nach dem Dach gezeichnet, steht davor)
    const gablePed = (K, x) => K.g(K.plane([x, 64.8, Z0 + HP], [1, 0, 0], [0, 0, -1]),
      `<path class="pl fr" d="M${f2(12 * .12)} 0Q6 -5.4 ${f2(12 * .88)} 0Z"/><path class="dt" d="M${f2(12 * .17)} 0Q6 -4.3 ${f2(12 * .83)} 0"/><circle class="dt" cx="6" cy="-1.5" r=".8"/><circle class="wn dim" data-f="2" cx="6" cy="-1.5" r=".55"/>`);
    // Vase/Docke auf Ecken
    const urn = (K, x, y, z) => K.box(x - .45, y - .45, z, .9, .9, .5, 'pl') + lathe(K, x, y, [[z + .5, .55], [z + 1.5, .65], [z + 2.1, .3], [z + 2.6, .1]], 'pl fr', 0);

    // ---------- Hof (dunkel; Flügel und Risalit überdecken den Rest) ----------
    const ground = K => {
      const q = (x0, y0, x1, y1) => K.poly([[x0, y0, Z0], [x1, y0, Z0], [x1, y1, Z0], [x0, y1, Z0]], 'court');
      return q(18, 19.2, 59, 34.3) + q(18, 34.3, 31, 46.4) + q(50.8, 34.3, 59, 46.4);
    };

    // ======== FLÜGEL (OSM-Grundriss, jeder Block eigener Grundriss) ========
    const sides = { S: plain, E: plain, N: plain, W: plain };
    // Frontflügel links/rechts vom Risalit: Reliefband und Bogenfenster in Pilastern
    add({ id: 'fL', fp: [12, 46.4, 31, 63.4], draw: K => K.box(12, 46.4, Z0, 19, 17, HW, 'pl', { S: wingS(3.4, 0, 2.0), E: plain, N: plain, W: plain }) + deck(K, 12, 46.4, 31, 63.4) + sky(K, 14, 50.4, 29, 59.4) });
    add({ id: 'fR', fp: [50.8, 46.4, 71, 63.4], draw: K => K.box(50.8, 46.4, Z0, 20.2, 17, HW, 'pl', { S: wingS(3.4, 0, 2.0), E: plain, N: plain, W: plain }) + deck(K, 50.8, 46.4, 71, 63.4) + sky(K, 52.8, 50.4, 68.8, 59.4) });
    // Seitenflügel und Rückflügel
    add({ id: 'sW', fp: [0, 0, 18, 46.4], draw: K => K.box(0, 0, Z0, 18, 46.4, HW, 'pl', sides) + deck(K, 0, 0, 18, 46.4) + sky(K, 4, 4, 14, 42) });
    add({ id: 'sE', fp: [59, 0, 83, 46.4], draw: K => K.box(59, 0, Z0, 24, 46.4, HW, 'pl', sides) + deck(K, 59, 0, 83, 46.4) + sky(K, 64, 4, 78, 42) });
    add({ id: 'rear', fp: [18, 0, 59, 19.2], draw: K => K.box(18, 0, Z0, 41, 19.2, HW, 'pl', sides) + deck(K, 18, 0, 59, 19.2) + sky(K, 22, 4, 34, 15.2) + sky(K, 43, 4, 55, 15.2)
      + hipC(K, 34.5, 3, 42.5, 16.2, Z0 + HW, Z0 + HW + 2.2, 'sl', 2) + hipC(K, 36, 6, 41, 13, Z0 + HW + 2.2, Z0 + HW + 4.2, 'pl tp', 1.6) });

    // ======== MITTELRISALIT: drei hohe Bogenfenster zwischen Säulen, Walmdach, Vasen ========
    add({ id: 'ris', fp: [31, 34.3, 50.8, 64.8], draw: K => {
      const f = (len, h) => {
        let q = balustrade(len, 3.6) + hl(0, len, 2.4) + hl(0, len, 3.9) + hl(0, len, 4.1), w = '';
        const c = len / 2;
        [-4.9, 0, 4.9].forEach(d => { w += winA(c + d - 1.7, 4.8, 3.4, 7.8, 2, ' hi'); q += `<path class="dt" d="M${f2(c + d - 2.4)} 4.1h4.8"/>`; });
        [-7.35, -2.45, 2.45, 7.35].forEach(d => { q += vl(c + d - .25, 4.1, 12.9) + vl(c + d + .25, 4.1, 12.9); });   // gekuppelte Säulen
        q += hl(0, len, 12.9) + hl(0, len, 13.3) + vl(1.0, 2.4, h - 1) + vl(len - 1.0, 2.4, h - 1);
        [-4.9, 4.9].forEach(d => { w += winA(c + d - 1.3, 14.4, 2.6, 5.4, 1); });
        return q + wins(w) + plinth(len, h, 14.2, 4.9);
      };
      return K.box(31, 34.3, Z0, 19.8, 30.5, HR, 'pl', { S: f, E: plain, N: plain, W: plain }) + hipC(K, 31, 34.3, 50.8, 64.8, Z0 + HR, Z0 + HR + 3.6, 'sl', 2)
        + urn(K, 31.8, 63.9, Z0 + HR) + urn(K, 50.0, 63.9, Z0 + HR);
    } });
    // ======== ROTUNDE im Hof (hinter dem Mittelrisalit): Trommel mit Fensterreihen + flache Kupferkuppel ========
    add({ id: 'rot', fp: [35.2, 27.6, 46.6, 34.3], draw: K => {
      const cx = 40.9, cy = 33.0, R = 5.6, z0 = Z0, zt = Z0 + 16.5;
      let q = lathe(K, cx, cy, [[z0, R], [zt, R], [zt + .5, R + .45], [zt + 1.0, R + .45]], 'pl', 0, [1]);
      let w = '';
      for (let k = 0; k < 14; k++) {
        const a = Math.PI * (.08 + .84 * k / 13) + Math.PI * 0;     // nur die zum Hof (−y) gewandte Hälfte
        [[Z0 + 6.2, 2.4], [Z0 + 12.0, 2.0]].forEach(([zz, hh]) => { const da = .07, r = R + .02;
          const P = (aa, z) => [cx + r * Math.cos(aa), cy - r * Math.sin(aa), z];
          const pts = [P(a - da, zz), P(a + da, zz), P(a + da, zz + hh), P(a - da, zz + hh)];
          if (K.facing(Math.cos(a), -Math.sin(a)) > 0) w += `<path class="wn dim" data-f="2" d="${K.path(pts)}Z"/>`; });
      }
      return q + w + lathe(K, cx, cy, [[zt + 1.0, R + .1], [zt + 2.3, R - 1.2], [zt + 3.0, 2.2], [zt + 3.3, .3]], 'sl', 6);
    } });
    // flacher Eingangsvorsprung (≈ 3 m) mit Portal, Rundbögen und Stufen
    add({ id: 'step', fp: [32.7, 64.8, 49.1, 66.2], parent: 'ris', side: 'S', draw: K => K.box(32.7, 64.8, Z0, 16.4, 1.4, 5.6, 'pl', {
      S: (len, h) => hl(0, len, .5) + wins(winR(len / 2 - 1.3, 1.4, 2.6, 4.0, 0)) + vl(len / 2 - 1.3, 1.4, h) + vl(len / 2 + 1.3, 1.4, h) }) + K.box(31.7, 66.2, Z0, 18.4, 1.0, .35, 'pl') });

    // ======== ECKPAVILLONS: Segmentgiebel mit Rundfenster, geschweiftes Dach, Vasen ========
    const pav = (id, x, flip) => add({ id, fp: [x, 46.4, x + 12, 64.8], draw: K => {
      const f = (len, h) => {
        let q = balustrade(len, 3.0) + hl(0, len, 2.3) + hl(0, len, 4.3), w = '';
        [3.0, len - 3.0].forEach(u => { w += winA(u - 1.15, 5.4, 2.3, 5.2, 1); q += `<path class="dt" d="M${f2(u - 1.5)} 2.7h3V4.0h-3Z"/>`; });
        q += vl(.9, 2.3, 11.2) + vl(len - .9, 2.3, 11.2) + vl(len / 2, 2.3, 11.2) + hl(0, len, 11.2);
        w += winA(len / 2 - 1.15, 5.4, 2.3, 5.2, 1);
        return q + wins(w) + plinth(len, h, 15.2, 4);
      };
      return K.box(x, 46.4, Z0, 12, 18.4, HP, 'pl', { S: f, E: plain, N: plain, W: plain }) + bell(K, x, 46.4, x + 12, 64.8, Z0 + HP, Z0 + HP + 3.4, Z0 + HP + 5.2, 2.6)
        + [[1.9, 48.4], [10.1, 48.4], [1.9, 62.8], [10.1, 62.8], [6, 62.8]].map(([a, b]) => dormer(K, x + a, b, Z0 + HP + 1.7)).join('') + (K.wallVisible([x, 64.8], [x + 12, 64.8]) ? gablePed(K, x) : '') + urn(K, x + .6, 64.2, Z0 + HP) + urn(K, x + 11.4, 64.2, Z0 + HP);
    } });
    pav('pW', 0); pav('pE', 71);
    return { mods: M, ground, lc: [41.45, 33.1], z0: 0, top: [41, 50, 28], pin: [41.5, 33.1, Z0 + 31], label: 'Landesmuseum', h: 28, len: 83 };
  });
})();


;/* ===== leineschloss.js ===== */
/* Leineschloss (Niedersächsischer Landtag) – Modul v2, nach Google-Earth-Kadern: ref/leineschloss/ (INDEX.md, README.md)
   Grundriss: OSM-Relation r1170793 (172,1 × 74,7 m), in Metern gezeichnet; Maßstab auf der Karte = 1 (len 172).
   Lokales System: x von Südwest (Leine) nach Nordost (Hannah-Arendt-Platz), y von Nordwest nach Südost, z Höhe, Gelände z = 1.
   (x = 74,7 − v, y = u der Mindest-Rechteck-Achsen des OSM-Umrisses: u-Achse Azimut 128°, v-Achse 218°.)
   Aufbau: Nordwest-Flügel („Schwanz“) · Mittelpavillon · langer Leine-Flügel (Mansarde, Loggia über dem Fluss) · Südost-Eckpavillon ·
   inneres Kranzgebäude um den Hof (flache Dächer) · Laves-Portikus (sechs Säulen) auf der Platzseite · Plenarsaal-Block (1962) mit
   dunklem Walmdach, Glasdach und Technik auf dem Dach.
   ACHTUNG Wanddeko: y läuft von der Oberkante der Wand nach UNTEN (0 = Traufe, h = Fuß). */
(() => {
  const Z0 = 1;
  ISO.landmark('leineschloss', H => {
    const { f2, hl, vl, winR, winA, wins, lathe, saddle, roofPlane, hip } = H, M = [], add = m => (M.push(m), m);

    /* ---------- Hilfen ---------- */
    // Polygon (konvex) um d nach innen versetzt
    const inset = (P, d) => {
      const n = P.length; let A = 0;
      for (let i = 0; i < n; i++) { const a = P[i], b = P[(i + 1) % n]; A += a[0] * b[1] - b[0] * a[1]; }
      const sg = A > 0 ? 1 : -1, L = [];
      for (let i = 0; i < n; i++) { const a = P[i], b = P[(i + 1) % n], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy);
        L.push([a[0] - dy / l * sg * d, a[1] + dx / l * sg * d, dx, dy]); }
      return L.map((l, i) => { const m = L[(i + n - 1) % n], det = m[2] * l[3] - m[3] * l[2], t = ((l[0] - m[0]) * l[3] - (l[1] - m[1]) * l[2]) / det; return [m[0] + m[2] * t, m[1] + m[3] * t]; });
    };
    // Rechteck in der Reihenfolge von K.box (Außennormale = (−dy, dx))
    const rectP = (x0, y0, x1, y1) => [[x1, y0], [x0, y0], [x0, y1], [x1, y1]];
    const flat = (K, P, z, mat = 'kc') => K.face(P.map(p => [p[0], p[1], z]), mat);
    // Mansarde: steile untere Schräge, flaches Plateau
    const mansard = (K, P, ze, rise, d, mat = 'sl') => {
      const I = inset(P, d); let s = '';
      for (let i = 0; i < P.length; i++) { const j = (i + 1) % P.length;
        s += roofPlane(K, [[...P[i], ze], [...P[j], ze], [...I[j], ze + rise], [...I[i], ze + rise]], mat, 3.6); }
      return s + K.face(I.map(p => [...p, ze + rise]), mat);
    };
    // Fensterachsen entlang einer Wand der Länge len (Mitten)
    const axes = (len, step) => { const n = Math.floor((len - 1.6) / step), off = (len - n * step) / 2 + step / 2; return Array.from({ length: n }, (_, i) => off + i * step); };
    // Gauben entlang einer Traufkante a→b (Außennormale (−dy, dx)), über denselben Achsen wie die Fenster
    const dormers = (K, a, b, ze, rise, d, step, skip = []) => {
      const dx = b[0] - a[0], dy = b[1] - a[1], len = Math.hypot(dx, dy), ux = dx / len, uy = dy / len, nx = -uy, ny = ux;
      const ins = d * .42, zb = ze + rise * .42;
      let s = '';
      axes(len, step).forEach(t => {
        if (skip.some(([p, q]) => t > p && t < q)) return;
        const f = [a[0] + ux * t - nx * ins, a[1] + uy * t - ny * ins];
        const L = [f[0] - ux * .8, f[1] - uy * .8], R = [f[0] + ux * .8, f[1] + uy * .8];
        if (!K.wallVisible(L, R)) return;                                  // Gauben auf abgewandten Schrägen nicht zeichnen
        s += K.wall(L, R, zb, zb + 2.3, 'pl', (l, h) => wins(winA(.28, .3, l - .56, h - .5, 3)));
        s += saddle(K, L, R, [-nx * 1.9, -ny * 1.9], zb + 2.3, zb + 3.2, 'sl');
      });
      return s;
    };
    const BASE_ = 4;
    const quoins = (len, h, k = 2) => { let q = ''; for (let v = BASE_ + .8; v < h - 1.2; v += 1.6) q += `<path class="dt" d="M0 ${f2(v)}h${k}M${f2(len - k)} ${f2(v + .8)}h${k}"/>`; return q; };

    /* Fassade des Altbaus: Rustika-Sockel mit Segmentbogenfenstern, drei Reihen Rechteckfenster, Gurte, Traufgesims */
    const old = (o = {}) => (len, h) => {
      const step = o.step || 3.9, ww = o.ww || 1.8, skip = o.skip || [], B = 4;
      let q = hl(0, len, .5) + hl(0, len, 1.3) + hl(0, len, 5.2) + hl(0, len, 9.1) + hl(0, len, h - B) + quoins(len, h);
      for (let v = h - B + 1.3; v < h - .2; v += 1.3) q += hl(0, len, v);
      let w = '';
      for (const u of axes(len, step)) {
        if (skip.some(([a, b]) => u > a && u < b)) continue;
        w += winR(u - ww / 2, 1.9, ww, 3, 3) + winR(u - ww / 2, 5.7, ww, 3.2, 2) + winR(u - ww / 2, 9.5, ww, 3.2, 1) + winA(u - ww / 2, h - B + .6, ww, B - .7, 0);
      }
      return q + wins(w);
    };
    const blank = (len, h) => hl(0, len, .5) + hl(0, len, 1.3);

    /* ---------- Hof (Boden) ---------- */
    const COURT = [[52.9, 81.1], [22, 80.3], [21.6, 101.6], [52.5, 102.4]];

    /* ---------- Nordwest-Flügel („Schwanz“, leicht schräg): Eckpavillon im Nordwesten + Körper; drei Geschosse + Mansarde ---------- */
    const WT = 16.8, WP = 17.4;
    const TB = [[27, 13], [10.2, 13], [3.3, 48.5], [17.5, 50.9]];            // Körper (Wände nach außen)
    const TP = [[29, 5.2], [12.8, 0], [10.2, 13], [27, 13]];                  // NW-Eckpavillon
    add({ id: 'tail', fp: [3.3, 13, 27, 48.2], draw: K => {
      let s = K.wall(TB[0], TB[1], Z0, Z0 + WT, 'pl', blank) + K.wall(TB[1], TB[2], Z0, Z0 + WT, 'pl', old()) + K.wall(TB[2], TB[3], Z0, Z0 + WT, 'pl', blank) + K.wall(TB[3], TB[0], Z0, Z0 + WT, 'pl', old());
      s += mansard(K, TB, Z0 + WT, 5.2, 2.4);
      return s + dormers(K, TB[1], TB[2], Z0 + WT, 5.2, 2.4, 3.9) + dormers(K, TB[3], TB[0], Z0 + WT, 5.2, 2.4, 3.9);
    } });
    add({ id: 'nwPav', fp: [10, 0, 29, 13], draw: K => {
      let s = K.wall(TP[0], TP[1], Z0, Z0 + WP, 'pl', old({ step: 3.9 })) + K.wall(TP[1], TP[2], Z0, Z0 + WP, 'pl', old({ step: 3.9 })) + K.wall(TP[2], TP[3], Z0, Z0 + WP, 'pl', blank) + K.wall(TP[3], TP[0], Z0, Z0 + WP, 'pl', old({ step: 3.9 }));
      s += mansard(K, TP, Z0 + WP, 6.4, 3);
      return s + dormers(K, TP[0], TP[1], Z0 + WP, 6.4, 3, 3.9) + dormers(K, TP[1], TP[2], Z0 + WP, 6.4, 3, 3.9) + dormers(K, TP[3], TP[0], Z0 + WP, 6.4, 3, 3.9);
    } });

    /* ---------- Mittelpavillon (springt zur Leine vor) und Südost-Eckpavillon ---------- */
    const pav = (id, x0, y0, x1, y1) => add({ id, fp: [x0, y0, x1, y1], draw: K => {
      const P = rectP(x0, y0, x1, y1), f = old({ step: 3.9, ww: 1.8 });
      let s = K.box(x0, y0, Z0, x1 - x0, y1 - y0, WP, 'pl', { W: f, S: f, E: f, N: blank }, false);
      s += mansard(K, P, Z0 + WP, 6.4, 3);
      return s + dormers(K, P[1], P[2], Z0 + WP, 6.4, 3, 3.9) + dormers(K, P[2], P[3], Z0 + WP, 6.4, 3, 3.9);
    } });
    pav('midPav', .2, 48.2, 17.5, 60.7);
    pav('endPav', 0, 123.3, 19.5, 137.5);

    /* ---------- Langer Leine-Flügel (Mansarde) + niedrige Loggia über dem Fluss ---------- */
    add({ id: 'sw', fp: [6, 60.7, 21.6, 123.3], draw: K => {
      const P = rectP(6, 60.7, 21.6, 123.3), lg = [[28, 44]];
      let s = K.box(6, 60.7, Z0, 15.6, 62.6, 17, 'pl', { W: old({ skip: lg }), E: old(), N: blank, S: blank }, false);
      s += mansard(K, P, Z0 + 17, 5.2, 2.4);
      return s + dormers(K, P[1], P[2], Z0 + 17, 5.2, 2.4, 3.9) + dormers(K, P[3], P[0], Z0 + 17, 5.2, 2.4, 3.9);
    } });
    add({ id: 'loggia', fp: [2.4, 89.7, 6, 104.3], parent: 'sw', side: 'W', draw: K => {
      const h0 = 9.4;
      const lg = (len, h) => {
        let q = hl(0, len, .5) + hl(0, len, 1.1) + `<rect class="lv" x=".8" y="1.6" width="${f2(len - 1.6)}" height="3.3"/>`;
        for (let i = 0; i <= 6; i++) q += `<rect class="pl" x="${f2(.8 + i * (len - 1.6 - .6) / 6)}" y="1.6" width=".6" height="3.3"/>`;
        q += hl(0, len, 5.2);
        for (let v = 6.4; v < h - .2; v += 1.2) q += hl(0, len, v);
        let w = ''; for (let i = 0; i < 4; i++) w += winA(1.6 + i * (len - 3.2 - 1.8) / 3, h - 3.6, 1.8, 3.3, 0);
        return q + wins(w);
      };
      return K.box(2.4, 89.7, Z0, 3.6, 14.6, h0, 'pl', { W: lg, S: blank, N: blank }, false) + flat(K, rectP(2.4, 89.7, 6, 104.3), Z0 + h0, 'kc');
    } });

    /* ---------- Inneres Kranzgebäude: Nordwest-Querflügel + Nordost-Flügel (Platzfassade), flache Dächer ---------- */
    add({ id: 'ne', fp: [21.6, 65.6, 74.3, 102.4], draw: K => {
      const WB = 15.4, WN = 16.4, FW = 15;
      // Nordwest-Querflügel (grau, flaches Dach) und Nordost-Flügel
      let s = K.box(21.6, 65.6, Z0, 52.7, 14.7, WB, 'pl', { N: old(), E: blank, S: blank, W: blank }, false) + flat(K, rectP(21.6, 65.6, 74.3, 80.3), Z0 + WB);
      s += K.box(52.9, 80.3, Z0, 21.4, 22.1, WN, 'pl', { W: old(), N: blank, S: old(), E: blank }, false) + flat(K, rectP(52.9, 80.3, 74.3, 102.4), Z0 + WN);
      // Platzfassade (Laves-Flügel) über beide Teile: Fenster sitzen auf durchgehenden Achsen
      s += K.wall([74.35, 102.2], [74.35, 65.6], Z0, Z0 + WN, 'pl', (len, h) => {
        let q = hl(0, len, .5) + hl(0, len, 1.3) + hl(0, len, 5.2) + hl(0, len, 9.1) + hl(0, len, h - 4) + quoins(len, h);
        for (let v = h - 2.7; v < h - .2; v += 1.3) q += hl(0, len, v);
        let w = '';
        for (const u of axes(len - 4.6, 3.9).map(a => a + 2.3)) {
          w += winR(u - .85, 1.9, 1.7, 3, 3) + winR(u - .85, 5.7, 1.7, 3.2, 2) + winR(u - .85, 9.4, 1.7, 3.1, 1) + winA(u - .85, h - 3.4, 1.7, 3, 0); }
        return q + wins(w);
      });
      // Haustechnik auf dem Dach
      s += K.box(60, 84, Z0 + WN, 6, 3.2, 1.4, 'kc', {}, true) + K.box(66.5, 92, Z0 + WN, 3, 4, 1.1, 'kc', {}, true) + K.box(28, 67.5, Z0 + WB, 4, 3, 1.2, 'kc', {}, true);
      return s;
    } });

    /* ---------- Foyer-Zone (Glasdach) zwischen Hof und Plenarsaal ---------- */
    const WD = 12.5;
    add({ id: 'foyer', fp: [21.6, 102.4, 67.8, 137.5], draw: K => {
      let s = K.box(21.6, 102.4, Z0, 46.2, 35.1, WD, 'kc', { E: blank, W: blank, N: blank, S: blank }, false);
      s += flat(K, rectP(21.6, 102.4, 67.8, 137.5), Z0 + WD);
      s += `<path class="kr" d="${K.path([[21.6, 102.4, Z0 + WD], [67.8, 102.4, Z0 + WD], [67.8, 137.5, Z0 + WD], [21.6, 137.5, Z0 + WD]])}Z"/>`;
      return s;
    } });
    add({ id: 'glass', fp: [36, 113, 64, 129], above: 'foyer', draw: K => {
      const z0 = Z0 + WD, x0 = 36, x1 = 64, y0 = 113, y1 = 129, i = 2.2, zt = z0 + 1.6;
      const B = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], I = [[x0 + i, y0 + i], [x1 - i, y0 + i], [x1 - i, y1 - i], [x0 + i, y1 - i]];
      let s = '';
      const lerp = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
      const planes = [[B[0], B[1], I[1], I[0]], [B[1], B[2], I[2], I[1]], [B[2], B[3], I[3], I[2]], [B[3], B[0], I[0], I[3]]];
      planes.forEach(p => { let m = ''; for (let k = 1; k < 4; k++) { const a = lerp(p[0], p[1], k / 4), b = lerp(p[3], p[2], k / 4); m += `<path class="dt" d="${K.path([[...a, z0 + .2], [...b, zt]])}"/>`; }
        s += K.face(p.map((q, j) => [...q, j < 2 ? z0 + .2 : zt]), 'glb', m); });
      s += K.face(I.map(p => [...p, zt]), 'glb');
      for (let k = 1; k < 6; k++) { const y = I[0][1] + (I[3][1] - I[0][1]) * k / 6; s += `<path class="dt" d="${K.path([[I[0][0], y, zt], [I[1][0], y, zt]])}"/>`; }
      return s;
    } });

    /* ---------- Plenarsaal-Block (weiße Fassade, tiefes Flachdach, dunkles Walmdach des Saals) ---------- */
    const WE = 14.2, HX = 15.7, HY0 = 137.5, HX1 = 67.6, HY1 = 172.1;
    add({ id: 'hall', fp: [HX, HY0, HX1, HY1], draw: K => {
      // Südostseite: fünf hohe Fenster über verglastem Sockel; Südwestseite: Fensterbänder; Nordostseite: geschlossene Betonwand
      const se = (len, h) => {
        let q = hl(0, len, .6) + hl(0, len, h - 3.7), w = '';
        const n = 5, st = (len - 4) / n;
        for (let i = 0; i < n; i++) { const u = 2 + i * st + st * .2; w += winR(u, 1.5, st * .6, 7.8, 2); q += vl(u - .35, 1.1, 9.8) + vl(u + st * .6 + .35, 1.1, 9.8); }
        for (let i = 0; i < 14; i++) w += winR(1.2 + i * (len - 2.4) / 14, h - 3.2, (len - 2.4) / 14 - .5, 2.6, 0);
        return q + wins(w);
      };
      const sw = (len, h) => {
        let q = hl(0, len, .6) + hl(0, len, h - 3.7), w = '';
        const n = Math.floor((len - 2) / 3.2);
        for (let i = 0; i < n; i++) { const u = 1.4 + i * 3.2; w += winR(u, 2, 2.2, 2.4, 2) + winR(u, 5.4, 2.2, 2.4, 1); }
        for (let i = 0; i < n; i++) w += winR(1.4 + i * 3.2, h - 3.0, 2.2, 2.4, 0);
        return q + wins(w);
      };
      const ne = (len, h) => { let q = hl(0, len, .6) + hl(0, len, h - 2.4); for (let u = 4; u < len - 1; u += 4.4) q += vl(u, .7, h - 2.4); return q; };
      let s = K.box(HX, HY0, Z0, HX1 - HX, HY1 - HY0, WE, 'kc', { S: se, W: sw, E: ne, N: blank }, false);
      const zr = Z0 + WE, R = rectP(HX, HY0, HX1, HY1);
      s += flat(K, R, zr) + `<path class="kr" d="${K.path(R.map(p => [...p, zr]))}Z"/>`;
      // Haustechnik zwischen Glasdach und Saaldach
      [[22, 139, 7, 3, 1.6], [31, 140.5, 5, 2.4, 2.2], [38.5, 139.5, 9, 2.2, 1.2], [49, 140, 6, 3.2, 1.8], [57, 139, 7, 3, 1.4], [26, 143, 12, 1.4, 1], [42, 143.4, 14, 1.4, 1]]
        .forEach(([x, y, w, d, h]) => { s += K.box(x, y, zr, w, d, h, 'kc', {}, true); });
      // dunkles Walmdach des Saals (gekappte Ecken) mit vier Oberlichtern
      const O = [[60, 151], [55, 146], [31, 146], [26, 151], [26, 163], [31, 168], [55, 168], [60, 163]];
      const Iq = O.map(p => [43 + (p[0] - 43) * .66, 157 + (p[1] - 157) * .62]), zt = zr + 5.2;
      for (let i = 0; i < O.length; i++) { const j = (i + 1) % O.length; s += roofPlane(K, [[...O[i], zr], [...O[j], zr], [...Iq[j], zt], [...Iq[i], zt]], 'sl', 3.2); }
      s += K.face(Iq.map(p => [...p, zt]), 'sl');
      [[35, 152], [35, 160], [48, 152], [48, 160]].forEach(([x, y]) => { s += K.box(x, y, zt, 3.2, 2.4, .9, 'glb', {}, true); });
      return s;
    } });

    /* ---------- Laves-Portikus (Platzseite): sechs Säulen, Gebälk, Giebel ---------- */
    add({ id: 'portico', fp: [67.8, 106, 79.7, 138], parent: 'foyer', side: 'E', draw: K => {
      let s = K.box(67.8, 107.8, Z0, 6.9, 28.4, 1.3, 'pl', { E: l => hl(0, l, .4) }, true);
      for (let i = 0; i < 5; i++) s += K.box(74.7 + i * 1.05, 106.4, Z0, 1.05, 31.2, Math.max(.06, 1.3 * (5 - i) / 5.5), 'pl');
      for (let i = 0; i < 6; i++) { const y = 110.4 + i * 4.64;
        s += lathe(K, 73.1, y, [[Z0 + 1.3, 1.05], [Z0 + 2, .86], [Z0 + 13.6, .76], [Z0 + 14.2, .98], [Z0 + 14.9, 1.2]], 'pl fr', 3, [1, 3]); }
      const zb = Z0 + 14.9;
      s += K.box(67.8, 108.2, zb, 6.9, 27.6, 1.9, 'pl', { E: l => hl(0, l, .5) + hl(0, l, 1.1) + Array.from({ length: 27 }, (_, i) => vl(.6 + i, 1.1, 1.9)).join(''), S: l => hl(0, l, .5) }, false);
      const zp = zb + 1.9;
      s += flat(K, rectP(67.8, 108.2, 74.7, 135.8), zp, 'pl');
      s += saddle(K, [74.7, 135.8], [74.7, 108.2], [-6.9, 0], zp, zp + 4.4, 'sl');
      s += K.face([[74.7, 135.8, zp], [74.7, 108.2, zp], [74.7, 122, zp + 4.4]], 'pl', `<path class="dt" d="${K.path([[74.7, 133.8, zp + .5], [74.7, 122, zp + 3.7], [74.7, 110.2, zp + .5]])}"/><path class="dt" d="${K.path([[74.7, 129, zp + .5], [74.7, 122, zp + 2.8], [74.7, 115, zp + .5]])}"/>`);
      return s;
    } });

    return { mods: M, lc: [37.33, 86.07], z0: 0, pin: [70, 72, 19], ground: K => K.poly(COURT.map(p => [p[0], p[1], Z0]), 'court'), top: [37, 86, 24], label: 'Leineschloss · Landtag', h: 24, len: 172.1 };
  });
})();


;/* ===== marktkirche.js ===== */
/* Marktkirche St. Georgii et Jacobi (Hannover, Backsteingotik, 14. Jh.) – Modul v3 nach Kadern Google Earth (ref/marktkirche/foto/v_01…v_09); v3: Westportal + Westfenster, Westgiebel des Langhauses, Nordseite (Dach, Strebepfeiler), Turmdächer in Kupfer, Sortierung für gedrehte Karte (card_phi 270)
   Lokales System = Mindestrechteck des OSM-Umrisses (w5121355), 66,3 × 31,1 m: lokal +x nach Osten (Chor), Westturm bei kleinem x, +y nach Süden.
   Grundriss (OSM): Westturm x 1,8…15,7 / y 8,1…23,5 (13,9 × 15,4 m, mittig zur Kirchenachse y = 15,65), dreischiffige Halle x 15,7…58,2 / y 2,3…29,0
   mit fünf Strebepfeilern je Langseite (Abstand ≈ 7,3 m, 6 Joche), Chor als 5-seitiger Polygonschluss der Mittelschiffbreite (bis x ≈ 64,3), die Seitenschiffe enden
   mit geraden Wänden bei x = 58,2.
   Nach den Kadern: ein riesiges, sehr steiles Satteldach (rote Ziegel) über allen drei Schiffen; im Osten läuft es als vielflächiger Walm um den Chorschluss.
   Langseiten: hohe Spitzbogenfenster zwischen Strebepfeilern mit grünen Kupferabdeckungen. Turm: dunkler Backstein, drei schmale Schallöffnungen je Seite,
   vier Giebel mit Kreuzdach, darüber ein schlanker, kupfergedeckter Spitzhelm (grün patiniert, Spitze ≈ 97,7 m). Nicht auf den Kadern erkennbar und deshalb weggelassen: Dachreiter. */
(() => {
  const Z0 = 1;
  ISO.landmark('marktkirche', H => {
    const { f2, hl, vl, winG, wins, garch, louvre, groupM, clockSVG, lathe, roofPlane } = H, M = [], add = m => (M.push(m), m);
    const bk = q => groupM('bk', q);
    // ---------- Maße (absolute Höhe: Gelände z = 1) ----------
    const HW = 17, EA = Z0 + HW;                       // Traufe der Schiffe
    const RG = Z0 + 43;                                // First (steiles Dach, ≈ 60°)
    const YM = 15.65;                                  // Kirchenachse
    const NX0 = 15.7, NX1 = 58.2, NY0 = 2.3, NY1 = 29.0;   // Halle
    const TX0 = 1.8, TX1 = 15.7, TY0 = 8.1, TY1 = 23.5;    // Turm
    const TZ = 57, GH = 14, CX = (TX0 + TX1) / 2, CY = (TY0 + TY1) / 2;   // Turmschaft (Oberkante), Giebelhöhe, Turmmitte
    const XR = 60.5;                                   // Ostende des Firstes
    const AP = [[58.2, 8.6], [61.6, 10.3], [64.3, 13.9], [64.3, 17.4], [61.6, 21.0], [58.2, 22.7]];   // Chorpolygon (A…F)

    // ---------- Turm ----------
    // Spitzbogen (gleichseitig): Fußlinie yb, Kämpfer ys, Breite w, links x
    const pointed = (x, yb, w, ys) => `M${f2(x)} ${f2(yb)}V${f2(ys)}A${f2(w)} ${f2(w)} 0 0 1 ${f2(x + w / 2)} ${f2(ys - w * .866)}A${f2(w)} ${f2(w)} 0 0 1 ${f2(x + w)} ${f2(ys)}V${f2(yb)}Z`;
    // Westportal: dreifach gestufter Spitzbogen aus Backstein, dunkle Laibung, zweiflügelige Bronzetür (Gerhard Marcks), Stufen davor (eigener Baukörper)
    const portal = (cx, h) => {
      let q = '';
      [[5.8, 4.5], [4.8, 4.0], [3.8, 3.5]].forEach(([w, ys], i) => { q += `<path class="${i === 2 ? 'lv' : 'dt'}" d="${pointed(cx - w / 2, h, w, h - ys)}"/>`; });
      q += `<path class="dt" d="${pointed(cx - 3.55, h, 7.1, h - 4.9)}"/>`;                                       // Wimperg-/Schlussring über dem Portal
      const door = `<path class="brz" d="${pointed(cx - 1.55, h, 3.1, h - 3.3)}"/><path class="dt" d="M${f2(cx)} ${f2(h)}V${f2(h - 3.3 - 1.1)}M${f2(cx - 1.55)} ${f2(h - 1.1)}H${f2(cx + 1.55)}M${f2(cx - 1.55)} ${f2(h - 2.2)}H${f2(cx + 1.55)}M${f2(cx - 1.55)} ${f2(h - 3.3)}H${f2(cx + 1.55)}"/>`;
      return { q, door };
    };
    const shaft = (sh, side) => (len, h) => {
      let q = '';
      for (let v = 0, i = 0; v < h - .5; v += 1.6, i++) { const w = i % 2 ? .7 : 1.3; q += `<rect class="st ${sh}" x="0" y="${f2(v)}" width="${w}" height="1.6"/><rect class="st ${sh}" x="${f2(len - w)}" y="${f2(v)}" width="${w}" height="1.6"/>`; }
      q += hl(0, len, h - 1.4) + hl(0, len, h - 3.2) + hl(0, len, h - 24.5) + hl(0, len, h - 38.5) + hl(0, len, h - 41.5) + hl(0, len, h - 55);   // Sockel + Gurte
      let w = '', door = '';
      // Schallgeschoss: drei schmale Öffnungen mit Jalousie, Mittelgeschoss: ein Fenster, unten ein schmaler Schlitz
      [.3, .5, .7].forEach((t, i) => { q += louvre(len * t - .85, h - 52 + (i === 1 ? 0 : .8), 1.7, 8 - (i === 1 ? 0 : .8)); });
      w += winG(len / 2 - .7, h - 34, 1.4, 6, 1, ' dim');
      if (side === 'W') {                                                                                         // Westseite: Portal, darüber hohes Spitzbogenfenster (Mittelachse)
        const p = portal(len / 2, h); q += p.q; door = p.door;
        q += `<path class="dt" d="${garch(len / 2 - 2.0, h - 25.4, 4.0, 12.6)}"/>`;
        w += winG(len / 2 - 1.5, h - 25, 3.0, 11.2, 1, ' dim');
      } else w += winG(len / 2 - .7, h - 20, 1.4, 5, 0, ' dim');
      return bk(q) + wins(w) + door;
    };
    add({ id: 'mkTower', fp: [TX0, TY0, TX1, TY1], parent: 'mkNave', side: 'W', draw: K => {
      let s = K.box(TX0, TY0, Z0, TX1 - TX0, TY1 - TY0, TZ - Z0, 'bk', { S: shaft('fr', 'S'), E: shaft('sd', 'E'), N: shaft('fr', 'N'), W: shaft('sd', 'W') }, false);
      // Strebepfeiler an Nord- und Südseite des Turms (OSM: zwei je Seite)
      [6.1, 13.1].map(x => ({ x, d: K.depth(x, TY1 + .85) })).sort((a, b) => a.d - b.d).forEach(({ x }) => {
        s += K.box(x - .8, TY1, Z0, 1.6, 1.7, 33, 'bk', { S: l => bk(hl(0, l, 9) + hl(0, l, 18)) });
        s += K.face([[x - .8, TY1, Z0 + 34.6], [x + .8, TY1, Z0 + 34.6], [x + .8, TY1 + 1.7, Z0 + 33], [x - .8, TY1 + 1.7, Z0 + 33]], 'cu');
        s += K.face([[x + .8, TY1, Z0 + 34.6], [x + .8, TY1, Z0 + 33], [x + .8, TY1 + 1.7, Z0 + 33]], 'cu');
        s += K.face([[x - .8, TY1, Z0 + 34.6], [x - .8, TY1, Z0 + 33], [x - .8, TY1 + 1.7, Z0 + 33]], 'cu');
      });
      // Giebel (Google Earth 0°/90°/180°/270°, 22.12.2026): Nord und Süd Sechsstern im Ring mit goldenem Zifferblatt, Ost umgekehrtes Pentagramm im Ring,
      // West nur das goldene Zifferblatt. Darüber überall ein gemauertes Kreuz, in Süd und Ost daneben zwei Schlitze.
      const SY = -5.1, SR = 3.3;
      const ring = (c, n) => { const p = Array.from({ length: n }, (_, i) => { const t = (n === 5 ? Math.PI / 2 : -Math.PI / 2) + i * 2 * Math.PI / n; return `${f2(c + SR * Math.cos(t))} ${f2(SY + SR * Math.sin(t))}`; });
        const d = n === 5 ? 'M' + [0, 2, 4, 1, 3].map(i => p[i]).join('L') + 'Z' : `M${p[0]}L${p[2]}L${p[4]}ZM${p[1]}L${p[3]}L${p[5]}Z`;
        return `<circle class="ink" cx="${f2(c)}" cy="${SY}" r="${SR}"/><path class="ink" d="${d}"/>`; };
      const dial = c => { let d = ''; for (let i = 0; i < 12; i++) { const t = i * Math.PI / 6, co = Math.cos(t), si = Math.sin(t), q = (r, w) => `${f2(c + r * si + w * co)} ${f2(SY - r * co + w * si)}`, w = i % 3 ? .1 : .17; d += `M${q(1.2, -w)}L${q(1.2, w)}L${q(1.8, w)}L${q(1.8, -w)}Z`; }
        return `<g class="clk"><path class="ltr" d="${d}"/><circle class="ltr" cx="${f2(c)}" cy="${SY}" r=".2"/>` + [['h', .8], ['m', 1.4]].map(([k, l]) => `<line class="hand au" data-h="${k}" data-cx="${f2(c)}" data-cy="${SY}" data-l="${l}" x1="${f2(c)}" y1="${SY}" x2="${f2(c)}" y2="${f2(SY - l)}"/>`).join('') + '</g>'; };
      const gab = (len, sh, n, clock, slits) => () => { const c = len / 2; return groupM('bk', `<path class="bk ${sh}" d="M0 0L${f2(c)} ${-GH}L${f2(len)} 0Z"/>${hl(.6, len - .6, -.5)}<path class="dt cu-d" d="M0 0L${f2(c)} ${-GH}L${f2(len)} 0"/>`
        + `<path class="ink" d="M${f2(c)} ${-GH + 1.5}V-8.9M${f2(c - .7)} ${-GH + 2.7}H${f2(c + .7)}"/>`
        + (slits ? `<path class="lv" d="${garch(c - 1.35, -10.1, .55, 1.4)}"/><path class="lv" d="${garch(c + .8, -10.1, .55, 1.4)}"/>` : '')) + (n ? ring(c, n) : '') + (clock ? dial(c) : ''); };
      const sLen = TX1 - TX0, eLen = TY1 - TY0;
      s += K.wall([TX0, TY1], [TX1, TY1], TZ, TZ + .01, 'bk', gab(sLen, 'fr', 6, true, true));      // Süd
      s += K.wall([TX1, TY1], [TX1, TY0], TZ, TZ + .01, 'bk', gab(eLen, 'sd', 5, false, true));     // Ost
      s += K.wall([TX1, TY0], [TX0, TY0], TZ, TZ + .01, 'bk', gab(sLen, 'fr', 6, true, false));     // Nord
      s += K.wall([TX0, TY0], [TX0, TY1], TZ, TZ + .01, 'bk', gab(eLen, 'sd', 0, true, false));     // West
      // Kreuzdach zwischen den vier Giebeln
      const c = [[TX0, TY0], [TX1, TY0], [TX1, TY1], [TX0, TY1]], m = [[CX, TY0], [TX1, CY], [CX, TY1], [TX0, CY]], O = [CX, CY, TZ + GH], faces = [];
      for (let i = 0; i < 4; i++) { const ci = [...c[i], TZ], mA = [...m[(i + 3) % 4], TZ + GH], mB = [...m[i], TZ + GH]; faces.push([ci, mA, O], [ci, O, mB]); }
      faces.map(f => ({ f, d: f.reduce((a, p) => a + K.depth(p[0], p[1]), 0) })).sort((a, b) => a.d - b.d).forEach(({ f }) => { s += K.face(f, 'cu'); });
      // schlanker Kupfer-Spitzhelm (achteckig durch Rippen), Spitze ≈ 97,7 m über dem Gelände
      const zq = TZ + GH;
      s += lathe(K, CX, CY, [[zq - 2, 4.6], [zq + .6, 3.1]], 'cu', 4, [1]);                                  // Fuß des Dachreiters
      s += lathe(K, CX, CY, [[zq + .6, 2.5], [zq + 5.2, 2.5]], 'cu', 4, [1]);                                // offene Laterne mit Schallöffnungen
      { const v = Math.atan2(K.view[1], K.view[0]); let w = ''; for (let i = -2; i <= 2; i++) { const a = v + i * .62, q = (aa, z) => K.P(CX + 2.55 * Math.cos(aa), CY + 2.55 * Math.sin(aa), z), p = [q(a - .19, zq + 1.3), q(a - .19, zq + 4.2), q(a, zq + 4.9), q(a + .19, zq + 4.2), q(a + .19, zq + 1.3)]; w += `<path class="wn hi" data-f="5" d="M${p.map(e => e.map(f2).join(' ')).join('L')}Z"/>`; } s += wins(w); }
      s += lathe(K, CX, CY, [[zq + 5.2, 3.3], [zq + 6, 3.1], [zq + 8.4, 2.2], [zq + 14, 1.35], [98.6, .12]], 'cu', 4, [1]);
      return s + `<path class="dt cu-d" d="${K.path([[CX, CY, 98.4], [CX, CY, 100.4]])}"/><path class="dt cu-d" d="${K.path([[CX - .5, CY, 99.6], [CX + .5, CY, 99.6]])}"/>`;
    } });

    // ---------- Halle: Langseiten mit hohen Spitzbogenfenstern, Strebepfeiler, steiles Dach ----------
    const BAYS = [3.7, 11.0, 18.4, 25.8, 33.2, 39.8];          // Fenstermitten (u ab x = 15,7)
    const side = (len, h) => {
      let q = hl(0, len, h - 1.0) + hl(0, len, h - 2.6) + hl(0, len, 1.2) + hl(0, len, 2.2), w = '';
      BAYS.forEach((u, i) => { const ww = i === 5 ? 3.0 : 3.8; w += winG(u - ww / 2, h - 15.0, ww, 11.6, 1, ' dim'); q += `<path class="dt" d="${garch(u - ww / 2 - .5, h - 15.4, ww + 1, 12.2)}"/>`; });
      return bk(q) + wins(w);
    };
    const endW = (len, h) => {                                    // Ostwand (Seitenschiffenden): je ein Fenster
      let q = hl(0, len, h - 1.0) + hl(0, len, 1.2), w = '';
      [3.0, len - 3.0].forEach(u => { w += winG(u - 1.3, h - 14.4, 2.6, 11, 1, ' dim'); });
      return bk(q) + wins(w);
    };
    const roofHip = K => {
      const R = [XR, YM, RG], P = (x, y) => [x, y, EA];
      let s = roofPlane(K, [[NX1, NY1, EA], [NX0, NY1, EA], [NX0, YM, RG], [XR, YM, RG]], 'tl', 2.8);   // Südfläche (Trapez)
      s += roofPlane(K, [[NX1, NY0, EA], [NX0, NY0, EA], [NX0, YM, RG], [XR, YM, RG]], 'tl', 2.8);      // Nordfläche (nur bei gedrehter Karte sichtbar)
      // Walmflächen um das Chorpolygon (A…F) zum Firstende R; die Randflächen an der Linie x = 58,2 liegen im Dachinneren und entfallen
      const tri = AP.slice(0, -1).map((p, i) => [P(...p), P(...AP[i + 1]), R]);
      // Eckfüllungen zwischen Walmlinie und Chorpolygon (sonst klafft von Südosten ein Loch im Dach); liegen von der Gegenseite unter der Dachfläche und werden zuerst gezeichnet
      const fill = pts => `<path class="tl sd" d="${K.path(pts)}Z"/>`;
      let hs = fill([[NX1, NY1, EA], P(...AP[5]), R]) + fill([[NX1, NY0, EA], P(...AP[0]), R]);
      tri.map(f => ({ f, d: f.reduce((a, p) => a + K.depth(p[0], p[1]), 0) })).sort((a, b) => a.d - b.d).forEach(({ f }) => { hs += K.face(f, 'tl'); });
      return hs + s;
    };
    // Strebepfeiler: Seite = 'S' (y = NY1, nach Süden) oder 'N'; von hinten nach vorn sortiert (Drehung der Karte)
    const buttress = (K, x, y0, dir, sd) => {
      const yo = y0 + dir * 1.7, ya = Math.min(y0, yo), top = Z0 + HW - 2.5;
      let s = K.box(x - .8, ya, Z0, 1.6, 1.7, HW - 2.5, 'bk', { [sd]: (l, h) => bk(hl(0, l, 4.5) + hl(0, l, 9.5)) });
      s += K.face([[x - .8, y0, Z0 + HW - .8], [x + .8, y0, Z0 + HW - .8], [x + .8, yo, top], [x - .8, yo, top]], 'cu');
      s += K.face([[x + .8, y0, Z0 + HW - .8], [x + .8, y0, top], [x + .8, yo, top]], 'cu');
      s += K.face([[x - .8, y0, Z0 + HW - .8], [x - .8, y0, top], [x - .8, yo, top]], 'cu');
      return s;
    };
    add({ id: 'mkNave', fp: [NX0, NY0, NX1, NY1], draw: K => {
      let s = K.box(NX0, NY0, Z0, NX1 - NX0, NY1 - NY0, HW, 'bk', { S: side, N: side, E: endW, W: endW }, false);
      // Westgiebel des Langhauses (links und rechts neben dem Turm sichtbar): Backsteinfläche mit Gurten
      let gl = '';
      [6, 12, 18].forEach(dz => { const t = dz / (RG - EA), a = YM - (YM - NY0) * (1 - t), b = YM + (NY1 - YM) * (1 - t); gl += `<path class="dt" d="${K.path([[NX0, a, EA + dz], [NX0, b, EA + dz]])}"/>`; });
      s += K.face([[NX0, NY1, EA], [NX0, NY0, EA], [NX0, YM, RG]], 'bk', groupM('bk', gl));
      // Strebepfeiler (OSM) mit grüner Kupferabdeckung, beide Langseiten
      const bx = [15.3, 23.15, 30.35, 37.9, 45.1, 52.7, 57.8];
      [...bx.map(x => ({ x, y: NY1, dir: 1, sd: 'S' })), ...bx.map(x => ({ x, y: NY0, dir: -1, sd: 'N' }))]
        .map(b => ({ b, d: K.depth(b.x, b.y + b.dir * .85) })).sort((a, c) => a.d - c.d).forEach(({ b }) => { s += buttress(K, b.x, b.y, b.dir, b.sd); });
      return s + roofHip(K);                                       // Dach zuletzt: verdeckt die abgewandte Seite (Nordstrebepfeiler)
    } });
    // Stufen vor dem Westportal (eigener Baukörper, damit die Sortierung bei gedrehter Karte stimmt)
    add({ id: 'mkSteps', fp: [TX0 - 2.8, CY - 5.4, TX0, CY + 5.4], parent: 'mkTower', side: 'W', draw: K => K.box(TX0 - 2.8, CY - 5.4, Z0, 1.4, 10.8, .18, 'st') + K.box(TX0 - 1.4, CY - 4.6, Z0, 1.4, 9.2, .4, 'st') });
    // ---------- Chor: fünf Seiten, hohe Fenster, Strebepfeiler an den Ecken, Walm des steilen Daches ----------
    add({ id: 'mkChoir', fp: [NX1, 8.6, 64.4, 22.7], parent: 'mkNave', side: 'E', draw: K => {
      let s = '';
      const segs = AP.slice(0, -1).map((p, i) => ({ L: AP[i + 1], R: p })).map(w => ({ ...w, d: K.depth(...w.L) + K.depth(...w.R) })).sort((a, b) => a.d - b.d);
      segs.forEach(w => { s += K.wall(w.L, w.R, Z0, EA, 'bk', (len, h) => bk(hl(0, len, h - 1.0) + hl(0, len, 1.2) + `<path class="dt" d="${garch(len / 2 - 1.55, h - 15.0, 3.1, 12.4)}"/>`) + wins(winG(len / 2 - 1.2, h - 14.6, 2.4, 11.4, 1, ' hi'))); });
      AP.slice(1, -1).map(p => ({ p, d: K.depth(p[0], p[1]) })).sort((a, b) => a.d - b.d).forEach(({ p }) => {
        const bd = (l, h) => bk(hl(0, l, 4.5) + hl(0, l, 9.5));
        s += K.box(p[0] - .65, p[1] - .65, Z0, 1.3, 1.3, HW - 2.5, 'bk', { S: bd, E: bd, N: bd, W: bd });
        s += K.face([[p[0] - .65, p[1] - .65, Z0 + HW - 2.5], [p[0] + .65, p[1] - .65, Z0 + HW - 2.5], [p[0] + .65, p[1] + .65, Z0 + HW - 2.5], [p[0] - .65, p[1] + .65, Z0 + HW - 2.5]], 'cu');
      });
      return s;
    } });
    // Punkt mittig über dem Baukörper (Mitte von Turm + Halle + Chor), knapp über dem First – nicht über der Turmspitze am Westrand
    return { mods: M, lc: [33, 15.6], z0: 0, top: [CX, CY, 99], pin: [33, 15.65, 47], label: 'Marktkirche', h: 99, len: 66.3 };
  });
})();


;/* ===== markuskirche.js ===== */
/* Markuskirche (Hannover-List, Otto Lüer, 1902–06) – Modul.
   Grundlage: OSM-Umriss w44834907 (Gesamtgrundriss ≈ 46 × 33 m) und acht Google-Earth-Kader ref/markuskirche/foto/. Der Umriss ist ein einziges Polygon,
   daher sind Teile und Höhen von Hand angesetzt (ref/markuskirche/gen/gen-mk.py, TEILE.md): Langhaus mit steilem Satteldach, drei Giebel an der NNW-Seite,
   Chor/Querbau im Osten, Südvorbau, Westturm-Ecke mit schlankem Helm (≈ 70 m). Lokal = Karten-Welt (x Ost, y Süd, gegen die Kartendrehung), Nullpunkt = Ankerpunkt.
   Jeder Teil ist in konvexe Stücke zerlegt (Sortierung ohne Durchdringung); Dächer entstehen aus dem Teilumriss. */
(() => {
  const Z0 = 1;
  /*DATA*/const D = [[0,11,0,[-10.5,18.2,-10.4,18.3,-7.1,16.0,-10.6,11.1],7],[0,11,0,[-11.8,18.0,-10.5,18.2,-10.6,11.1],1],[0,11,0,[-24.3,-0.1,-24.4,0.0,-11.8,18.0,-11.8,18.0,-10.6,11.1],7],[0,11,0,[-24.1,-1.4,-24.3,-0.1,-10.6,11.1],1],[0,11,0,[-20.9,-3.7,-24.2,-1.4,-24.1,-1.4,-10.6,11.1,-16.3,2.9],19],[0,11,0,[-4.0,-5.7,-9.8,-1.7,-10.6,-1.1,-16.3,2.9,-10.6,11.1,-2.1,5.1],21],[0,11,0,[-9.8,-1.7,-14.3,-8.3,-15.2,-7.7,-10.6,-1.1],7],[0,11,0,[6.4,-0.8,3.4,-10.9,-2.4,-6.9,-4.0,-5.7,-2.1,5.1,1.4,10.0],18],[0,11,0,[-2.4,-6.9,-7.0,-13.4,-8.6,-12.3,-4.0,-5.7],7],[0,11,0,[13.4,-5.7,3.7,-20.9,-1.2,-17.5,3.4,-10.9],6],[0,11,0,[17.1,-1.1,17.4,-1.3,3.7,-20.9],3],[0,11,0,[13.4,-5.7,16.9,-0.8,17.1,-1.1,3.7,-20.9],3],[0,11,0,[6.4,-0.8,13.4,-5.7,3.4,-10.9],1],[0,11,0,[1.4,10.0,9.8,4.1,6.4,-0.8],3],[0,11,1,[12.0,-18.9,6.0,-17.6,15.2,-4.5,18.5,-9.7,17.1,-15.6],31],[0,11,2,[-6.1,16.4,-6.1,16.4,2.0,10.8,-2.1,5.2],7],[0,11,2,[-7.1,15.9,-7.0,16.2,-6.1,16.4,-2.1,5.2],3],[0,11,2,[-2.1,5.2,-10.5,11.1,-7.1,15.9],3],[0,11,3,[9.9,4.1,10.4,4.9,16.8,0.4,17.0,-0.6,13.4,-5.7],15],[0,11,3,[13.4,-5.7,6.5,-0.8,9.9,4.1],3],[0,11,4,[-1.3,-17.4,-1.4,-17.7,-7.1,-13.7],3],[0,11,4,[-2.4,-7.0,3.3,-10.9,-1.3,-17.4,-7.1,-13.7],11],[0,11,5,[-8.6,-12.3,-8.8,-12.5,-14.5,-8.5],3],[0,11,5,[-9.7,-1.8,-4.1,-5.7,-8.6,-12.3,-14.5,-8.5],11],[0,11,6,[-15.2,-7.7,-15.3,-8.0,-21.1,-3.9],3],[0,11,6,[-16.3,2.8,-10.6,-1.2,-15.2,-7.7,-21.1,-3.9],11],[0,44,7,[8.1,5.9,2.3,10.0,6.3,15.7,12.1,11.7],15],[0,8,8,[-24.4,6.1,-17.5,15.9,-14.7,14.0,-21.6,4.1],15],[0,5,9,[6.0,-17.7,7.4,-18.0,11.2,-20.6,8.3,-24.7,3.4,-21.3],31],[0,15,10,[17.1,-1.1,16.9,0.5,17.7,1.7,19.2,2.0,20.5,1.1,20.8,-0.4,19.9,-1.7,18.4,-1.9],255],[0,14,11,[-27.3,-1.9,-27.5,-0.6,-26.7,0.5,-25.5,0.7,-24.4,-0.1,-24.2,-1.3,-24.9,-2.4,-26.2,-2.6],255],[0,14,12,[-12.8,18.8,-13.0,20.0,-12.3,21.1,-11.0,21.3,-10.0,20.6,-9.7,19.3,-10.5,18.2,-11.8,18.0],255],[0,13,13,[-7.9,16.8,-8.0,17.7,-7.5,18.5,-6.6,18.7,-5.8,18.1,-5.6,17.2,-6.2,16.4,-7.1,16.2],255],[44,44,14,[4.1,8.8,3.6,11.6,5.2,13.9,8.0,14.4,10.3,12.8,10.8,10.0,9.2,7.7,6.4,7.2],255]], T = [[11,24.5,2,13.5,0,0,-2.1,5.1,-10.6,11.1,-7.1,16.0,-10.4,18.3,-10.5,18.2,-11.8,18.0,-11.8,18.0,-24.4,0.0,-24.3,-0.1,-24.1,-1.4,-24.2,-1.4,-20.9,-3.7,-16.3,2.9,-10.6,-1.1,-15.2,-7.7,-14.3,-8.3,-9.8,-1.7,-4.0,-5.7,-8.6,-12.3,-7.0,-13.4,-2.4,-6.9,3.4,-10.9,-1.2,-17.5,3.7,-20.9,17.4,-1.3,17.1,-1.1,16.9,-0.8,13.4,-5.7,6.4,-0.8,9.8,4.1,1.4,10.0],[11,19.5,5,8.5,0,0,18.5,-9.7,15.2,-4.5,6.0,-17.6,12.0,-18.9,17.1,-15.6],[11,19.5,2,8.5,0,1,2.0,10.8,-6.1,16.4,-6.1,16.4,-7.0,16.2,-7.1,15.9,-10.5,11.1,-2.1,5.2],[11,19.5,2,8.5,0,1,17.0,-0.6,16.8,0.4,10.4,4.9,9.9,4.1,6.5,-0.8,13.4,-5.7],[11,19.5,2,8.5,0,0,-1.4,-17.7,-1.3,-17.4,3.3,-10.9,-2.4,-7.0,-7.1,-13.7],[11,19.5,2,8.5,0,0,-8.8,-12.5,-8.6,-12.3,-4.1,-5.7,-9.7,-1.8,-14.5,-8.5],[11,19.5,2,8.5,0,0,-15.3,-8.0,-15.2,-7.7,-10.6,-1.2,-16.3,2.8,-21.1,-3.9],[44,44,0,0,0,0,6.3,15.7,2.3,10.0,8.1,5.9,12.1,11.7],[8,13.5,2,5.5,0,1,-14.7,14.0,-17.5,15.9,-24.4,6.1,-21.6,4.1],[5,8,3,3,0,0,8.3,-24.7,11.2,-20.6,7.4,-18.0,6.0,-17.7,3.4,-21.3],[15,20,1,5,1,0,19.9,-1.7,20.8,-0.4,20.5,1.1,19.2,2.0,17.7,1.7,16.9,0.5,17.1,-1.1,18.4,-1.9],[14,20,1,6,0,0,-24.9,-2.4,-24.2,-1.3,-24.4,-0.1,-25.5,0.7,-26.7,0.5,-27.5,-0.6,-27.3,-1.9,-26.2,-2.6],[14,20,1,6,0,0,-10.5,18.2,-9.7,19.3,-10.0,20.6,-11.0,21.3,-12.3,21.1,-13.0,20.0,-12.8,18.8,-11.8,18.0],[13,17,1,4,0,0,-6.2,16.4,-5.6,17.2,-5.8,18.1,-6.6,18.7,-7.5,18.5,-8.0,17.7,-7.9,16.8,-7.1,16.2],[44,70,1,26,0,0,9.2,7.7,10.8,10.0,10.3,12.8,8.0,14.4,5.2,13.9,3.6,11.6,4.1,8.8,6.4,7.2]], IDS = ["hall", "apsis", "sgiebel1", "sgiebel2", "giebel3", "giebel2", "giebel1", "turm", "anbau-w", "sakristei", "erker", "eckturm2", "eckturm1", "fiale", "helm"];/*END*/
  ISO.landmark('markuskirche', H => {
    const { f2, rnd } = H;
    const P = D.map((d, n) => {
      const v = []; for (let i = 0; i < d[3].length; i += 2) v.push([d[3][i], d[3][i + 1]]);
      const cx = v.reduce((a, p) => a + p[0], 0) / v.length, cy = v.reduce((a, p) => a + p[1], 0) / v.length;
      return { n, z0: d[0], z1: d[1], part: d[2], v, m: d[4], cx, cy };
    });
    const ring = t => { const r = []; for (let i = 6; i < t.length; i += 2) r.push([t[i], t[i + 1]]); return r; };
    const PART = T.map(t => { const r = ring(t); return { zw: t[0], h: t[1], shape: t[2], rh: t[3], mc: t[4], sw: t[5], r, minx: Math.min(...r.map(q => q[0])), maxx: Math.max(...r.map(q => q[0])), miny: Math.min(...r.map(q => q[1])), maxy: Math.max(...r.map(q => q[1])) }; });
    const fp = [Math.min(...PART.map(p => p.minx)), Math.min(...PART.map(p => p.miny)), Math.max(...PART.map(p => p.maxx)), Math.max(...PART.map(p => p.maxy))];
    // Teil B steht auf Teil A (B beginnt dort, wo A endet, und beide Grundrisse überlappen) → alle Stücke von A vor allen Stücken von B
    const SP = {};   // "a>b": Teil a liegt unter Teil b
    const stackInit = () => {
      for (const A of P) for (const B of P) {
        if (A.part === B.part || SP[A.part + '>' + B.part]) continue;
        if (B.z0 >= PART[A.part].zw - 1e-6 && B.z0 > A.z0 + 1e-6 && sepSide(A.v, B.v, 1, 1) === 2) SP[A.part + '>' + B.part] = 1;
      }
    };
    const stack = (A, B) => SP[A.part + '>' + B.part] ? 1 : SP[B.part + '>' + A.part] ? -1 : 0;

    /* ---------- Sortierung: konvexe Stücke, trennende Gerade → was näher am Betrachter liegt, kommt später ---------- */
    function sepSide(A, B, vx, vy) {            // -1: A vor B zeichnen, 1: B vor A, 0: keine trennende Gerade / egal
      const test = (X, Y) => {
        for (let i = 0; i < X.length; i++) {
          const a = X[i], b = X[(i + 1) % X.length], nx = a[1] - b[1], ny = b[0] - a[0];   // Außennormale wie K.wall: (−dy, dx)
          const ref = nx * a[0] + ny * a[1];
          if (Y.every(q => nx * q[0] + ny * q[1] >= ref - 1e-6)) return [nx, ny];             // Y liegt ganz außerhalb von X
        }
        return null;
      };
      let n = test(A, B);
      if (n) return (n[0] * vx + n[1] * vy) > 1e-6 ? -1 : (n[0] * vx + n[1] * vy) < -1e-6 ? 1 : 0;   // B hinter A-Kante … s.u.
      n = test(B, A);
      if (n) return (n[0] * vx + n[1] * vy) > 1e-6 ? 1 : (n[0] * vx + n[1] * vy) < -1e-6 ? -1 : 0;
      return 2;                                   // überlappend
    }
    stackInit();
    const order = K => {
      const [vx, vy] = K.view, n = P.length, before = Array.from({ length: n }, () => new Set()), indeg = new Array(n).fill(0), sBefore = Array.from({ length: n }, () => new Set()), sIndeg = new Array(n).fill(0);
      const dep = p => p.cx * vx + p.cy * vy;
      const add = (a, b) => { if (!before[a].has(b)) { before[a].add(b); indeg[b]++; } };
      for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
        const A = P[i], B = P[j];
        if (A.part !== B.part) { const r = stack(A, B); if (r) { const [a, b] = r > 0 ? [i, j] : [j, i]; add(a, b); if (!sBefore[a].has(b)) { sBefore[a].add(b); sIndeg[b]++; } continue; } }
        if (A.z1 <= B.z0 + 1e-6 && A.z0 < B.z0) { // B steht auf A (oder höher): erst A – gilt nur, wenn sich die Grundrisse berühren
          const s = sepSide(A.v, B.v, vx, vy); if (s === 2) { add(i, j); continue; }
        }
        if (B.z1 <= A.z0 + 1e-6 && B.z0 < A.z0) { const s = sepSide(A.v, B.v, vx, vy); if (s === 2) { add(j, i); continue; } }
        const s = sepSide(A.v, B.v, vx, vy);
        if (s === -1) add(i, j); else if (s === 1) add(j, i);
        else if (s === 2) { const da = dep(A), db = dep(B); if (da < db) add(i, j); else if (db < da) add(j, i); }
      }
      const out = [], ready = [];
      for (let i = 0; i < n; i++) if (!indeg[i]) ready.push(i);
      const done = new Set();
      while (out.length < n) {
        if (!ready.length) {                       // Zyklus: das am weitesten hinten liegende Stück zuerst
          let best = -1; for (let i = 0; i < n; i++) if (!done.has(i) && sIndeg[i] <= 0 && (best < 0 || dep(P[i]) < dep(P[best]))) best = i;
          indeg[best] = 0; ready.push(best);
        }
        ready.sort((a, b) => dep(P[a]) - dep(P[b]));
        const i = ready.shift(); if (done.has(i)) continue; done.add(i); out.push(i); sBefore[i].forEach(j => sIndeg[j]--);
        before[i].forEach(j => { if (!done.has(j) && --indeg[j] <= 0 && !ready.includes(j)) ready.push(j); });
      }
      return out.map(i => P[i]);
    };


    /* ---------- Fassaden (Wandkoordinaten: u nach rechts, v nach unten ab Oberkante) ---------- */
    const rect = (x, y, w, h) => `M${f2(x)} ${f2(y)}h${f2(w)}v${f2(h)}h${f2(-w)}z`;
    const FRONT = [.57, .82], WEST = [-.82, .573];
    const archP = (x, y, w, h) => `M${f2(x)} ${f2(y + h)}V${f2(y + w / 2)}A${f2(w / 2)} ${f2(w / 2)} 0 0 1 ${f2(x + w)} ${f2(y + w / 2)}V${f2(y + h)}z`;
    const disc = (cx, cy, r) => `M${f2(cx - r)} ${f2(cy)}a${f2(r)} ${f2(r)} 0 1 0 ${f2(2 * r)} 0a${f2(r)} ${f2(r)} 0 1 0 ${f2(-2 * r)} 0z`;
    function windows(len, h, o) {
      const { fh, bay, ww, wh, sill, mx } = o, acc = {}, rows = Math.floor((h - (o.top || mx)) / fh);
      if (rows < 1 || len < ww + 2 * mx) return '';
      const nb = Math.max(1, Math.floor((len - 2 * mx + (bay - ww)) / bay)), off = (len - (nb * bay - (bay - ww))) / 2;
      for (let r = 0; r < rows; r++) {
        const yb = h - r * fh - sill, f = Math.min(4, 1 + Math.floor(4 * r / rows));
        if (yb - wh < .3) continue;
        for (let b = 0; b < nb; b++) {
          const q = rnd(), c = q < o.pOff ? ' off' : q < o.pOff + o.pDim ? ' dim' : q < o.pOff + o.pDim + o.pHi ? ' hi' : '';
          const key = f + c; (acc[key] = acc[key] || []).push((o.arch ? archP : rect)(off + b * bay, yb - wh, ww, wh));
        }
      }
      return Object.entries(acc).map(([k, v]) => { const [f, ...c] = k.split(' '); return `<path class="wn${c.length ? ' ' + c.join(' ') : ''}" data-f="${f}" d="${v.join('')}"/>`; }).join('');
    }
    const vlines = (len, h, step) => { let d = ''; for (let u = step / 2; u < len; u += step) d += `M${f2(u)} 0V${f2(h)}`; return `<path class="dt" d="${d}"/>`; };
    const hlines = (len, ys) => ys.length ? `<path class="dt" d="${ys.map(y => `M0 ${f2(y)}H${f2(len)}`).join('')}"/>` : '';
    const LIT = { pOff: .50, pDim: .26, pHi: .08 };
    const NAVE = { fh: 8.4, bay: 5.2, ww: 2.0, wh: 5.6, sill: 2.2, mx: 2.0, arch: 1, ...LIT };
    const GABL = { fh: 4.6, bay: 3.4, ww: 1.5, wh: 3.4, sill: 1.0, mx: 1.4, arch: 1, ...LIT };
    const TURM = { fh: 9, bay: 3.4, ww: 1.2, wh: 4.4, sill: 1.5, mx: 1.4, arch: 1, pOff: .55, pDim: .2, pHi: .05 };
    const SMALL = { fh: 7.4, bay: 3.6, ww: 1.6, wh: 4, sill: 1.6, mx: 1.2, arch: 1, ...LIT };
    const path = (c, d, f) => `<path class="${c}"${f ? ` data-f="${f}"` : ''} d="${d}"/>`;
    const ringDt = (cx, cy, r) => path('dt', disc(cx, cy, r));
    const spokes = (cx, cy, r) => path('dt', Array.from({ length: 6 }, (_, i) => { const a = i * Math.PI / 3 + .3; return `M${f2(cx + r * Math.cos(a))} ${f2(cy + r * Math.sin(a))}L${f2(cx - r * Math.cos(a))} ${f2(cy - r * Math.sin(a))}`; }).join(''));
    // Wandnormale (wie K.wall: (−dy, dx)); „front“ = Südseite des Turms (Portal), zur Karte hin
    const nrm = (a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy); return [-dy / l, dx / l]; };
    function deco(p, a, b) {
      const id = IDS[p.part], n = nrm(a, b), front = n[0] * FRONT[0] + n[1] * FRONT[1] > .6;
      // Bruchsteinquader: zarte Lagerfugen mit versetzten Stoßfugen
      const ashl = (len, h) => { if (len < 1.2 || h < 2) return ''; let d = '', k = 0; for (let y = 1.3; y < h - .3; y += 1.3, k++) { d += `M0 ${f2(y)}H${f2(len)}`; for (let u = (k % 2 ? 1 : 2.1); u < len - .3; u += 2.2) d += `M${f2(u)} ${f2(y - 1.3)}V${f2(y)}`; } return `<path class="dt" opacity=".28" d="${d}"/>`; };
      return (len, h) => ashl(len, h) + ((len, h) => {
        if (len < 2.2 || h < 1) return '';
        if (id === 'turm') {   // Eckpfeiler, Uhr ganz oben, darunter Schallarkaden, unten Portal + Rose (Südseite) (k04, k05)
          let s = path('dt', `M.7 ${f2(12)}V${f2(h)}M${f2(len - .7)} 12V${f2(h)}`) + hlines(len, [1.0, 12, 20, h - 15]);
          s += `<circle class="clockface" cx="${f2(len / 2)}" cy="3.2" r="1.35"/>` + ringDt(len / 2, 3.2, 1.8);
          s += path('wn' + (rnd() < .5 ? ' hi' : ''), archP(len / 2 - 2.0, 5.6, 1.3, 5.6) + archP(len / 2 + .7, 5.6, 1.3, 5.6), 4);
          if (front) s += `<path class="brz" d="${archP(len / 2 - 1.4, h - 6.6, 2.8, 6.6)}"/>` + path('wn', disc(len / 2, h - 12.6, 1.1), 3) + ringDt(len / 2, h - 12.6, 1.6);
          else s += path('wn', archP(len / 2 - .4, 14.5, .8, 3.6) + archP(len / 2 - .4, 23, .8, 3.6), 2) + path('wn dim', archP(len / 2 - .45, h - 9, .9, 4), 1);
          return s;
        }
        if (id.startsWith('sgiebel') || id.startsWith('giebel')) {   // Giebelfront: Rose mit Speichen in Bogennische, darunter Arkade (Süd) bzw. zwei Bogenfenster (Nord)
          const c = len / 2, sud = id.startsWith('s'), rr = Math.min(2.1, len / 4.2), ry = 3.6;
          let s = path('dt', `M.5 0V${f2(h)}M${f2(len - .5)} 0V${f2(h)}`) + path('dt', archP(c - rr - 1, ry - rr - .6, 2 * rr + 2, h - ry + rr - .4)) + path('wn hi', disc(c, ry + .3, rr), 4) + spokes(c, ry + .3, rr);
          const wy = ry + rr + 1.2;
          if (sud) { let d = ''; const n = 5, w = .55, g = (2 * rr + .6) / n; for (let k = 0; k < n; k++) d += archP(c - rr - .3 + k * g + (g - w) / 2, wy, w, 2.2); s += path('wn', d, 2) + hlines(len, [wy + 2.5]);
            if (h - wy > 6) s += `<path class="brz" d="${archP(c - 1.1, h - 4.2, 2.2, 4.2)}"/>`; }
          else if (h - wy > 3) s += path('wn', archP(c - 1.9, wy, 1.3, Math.min(5, h - wy - .6)) + archP(c + .6, wy, 1.3, Math.min(5, h - wy - .6)), 2);
          return s;
        }
        if (id === 'hall') {
          if (n[0] * WEST[0] + n[1] * WEST[1] > .8 && len > 6) { const c = len / 2;   // Westgiebel: großes Rundbogenfenster mit Mosaik (k06, k09)
            return path('wn dim', archP(c - 3.4, 1.2, 6.8, 9.2), 3) + path('dt', archP(c - 4.1, .5, 8.2, 10.5)) + path('dt', `M${f2(c)} 4.6V10.4M${f2(c - 3.4)} 7.6H${f2(c + 3.4)}`); }
          return windows(len, h, NAVE) + hlines(len, [h - 1.4]); }
        if (id.startsWith('eckturm') || id === 'fiale' || id === 'erker') return path('wn dim', archP(len / 2 - .25, h * .3, .5, 1.6), 1) + hlines(len, [h - 1.5]);
        if (id === 'anbau-w') return path('wn dim', archP(len / 2 - 1.2, h - 3.4, 2.4, 3.4), 1) + hlines(len, [h - 1]);
        return windows(len, h, SMALL) + hlines(len, [h - 1.2]);
      })(len, h);
    }

    /* ---------- Dächer ---------- */
    const shd = (K, nx, ny) => (ny * K.view[0] - nx * K.view[1] >= 0 ? 'fr' : 'sd');
    const vface = (K, pts, nx, ny, mat) => K.facing(nx, ny) <= 1e-6 ? '' : `<path class="${mat} ${shd(K, nx, ny)}" d="${K.path(pts)}Z"/>`;
    const MATS = ['sl', 'cu', 'rs'];
    function roof(K, q) {
      const { zw, h, shape, rh, mc, r } = q, z = Z0 + zw, zt = Z0 + h, mat = zw >= 40 ? 'hb' : MATS[mc];
      const cx = r.reduce((a, p) => a + p[0], 0) / r.length, cy = r.reduce((a, p) => a + p[1], 0) / r.length;
      const ln = (...pts) => `<path class="dt cu-d" d="${K.path(pts)}"/>`;
      if (shape === 0) {
        let t = K.poly(r.map(p => [p[0], p[1], zt]), 'rs tp');
        if (zw === 44) for (let i = 0; i < r.length; i++) {   // Turm: vier Wimperge unter dem Helm
          const a = r[i], b = r[(i + 1) % r.length], m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, zt + 4.2];
          t += vface(K, [[a[0], a[1], zt], [b[0], b[1], zt], m], -(b[1] - a[1]), b[0] - a[0], 'rs') + ln([a[0], a[1], zt], m, [b[0], b[1], zt]);
        }
        if (zw === 44) r.forEach(a => { const dx = Math.sign(cx - a[0]) * .55, dy = Math.sign(cy - a[1]) * .55, q = [[a[0], a[1]], [a[0] + dx, a[1]], [a[0] + dx, a[1] + dy], [a[0], a[1] + dy]];   // Eckfialen
          for (let i = 0; i < 4; i++) { const A = q[i], B = q[(i + 1) % 4]; t += K.face([[A[0], A[1], zt], [B[0], B[1], zt], [a[0] + dx / 2, a[1] + dy / 2, zt + 5]], 'sl'); } });
        return t;
      }
      if (shape === 1) { let s = ''; for (let i = 0; i < r.length; i++) { const a = r[i], b = r[(i + 1) % r.length]; s += K.face([[a[0], a[1], z], [b[0], b[1], z], [cx, cy, zt]], mat); } return s; }
      if (shape === 5) {   // Apsis: Zeltdach, Spitze in der Mitte der Sehne (längste Kante) auf Firsthöhe des Chors
        let bi = 0, bl = 0; r.forEach((p, i) => { const n = r[(i + 1) % r.length], l = Math.hypot(n[0] - p[0], n[1] - p[1]); if (l > bl) { bl = l; bi = i; } });
        const a0 = r[bi], a1 = r[(bi + 1) % r.length], ap = [(a0[0] + a1[0]) / 2, (a0[1] + a1[1]) / 2, zt];
        let s = ''; for (let i = 0; i < r.length; i++) { if (i === bi) continue; const a = r[i], b = r[(i + 1) % r.length]; s += K.face([[a[0], a[1], z], [b[0], b[1], z], ap], mat); }
        return s;
      }
      if (shape === 4) {
        let R = 0; r.forEach(p => R += Math.hypot(p[0] - cx, p[1] - cy)); R /= r.length;
        const N = 28, KS = 6, pt = (k, i) => { const ph = k / KS * Math.PI / 2, a = i / N * 2 * Math.PI; return [cx + R * Math.cos(ph) * Math.cos(a), cy + R * Math.cos(ph) * Math.sin(a), z + rh * Math.sin(ph)]; };
        let s = '';
        for (let i = 0; i < N; i++) {       // ein Streifen je Rippe (Meridian): wenig Pfade, Rippenoptik wie beim Original
          const L = [], R2 = [];
          for (let k = 0; k <= KS; k++) { L.push(pt(k, i)); R2.push(pt(k, i + 1)); }
          s += K.face([...L, ...R2.slice(0, KS).reverse()], mat);
        }
        return s;
      }
      // Sattel-/Walmdach auf dem Hüllrechteck: First entlang der längeren Seite (q.sw dreht um 90°)
      let bi = 0, bl = 0; r.forEach((p, i) => { const n = r[(i + 1) % r.length], l = Math.hypot(n[0] - p[0], n[1] - p[1]); if (l > bl) { bl = l; bi = i; } });
      const e0 = r[bi], e1 = r[(bi + 1) % r.length];
      let ux = (e1[0] - e0[0]) / bl, uy = (e1[1] - e0[1]) / bl;
      const ext = (ux, uy) => { let u0 = 1e9, u1 = -1e9, v0 = 1e9, v1 = -1e9; r.forEach(p => { const u = (p[0] - e0[0]) * ux + (p[1] - e0[1]) * uy, v = -(p[0] - e0[0]) * uy + (p[1] - e0[1]) * ux; u0 = Math.min(u0, u); u1 = Math.max(u1, u); v0 = Math.min(v0, v); v1 = Math.max(v1, v); }); return [u0, u1, v0, v1]; };
      let [u0, u1, v0, v1] = ext(ux, uy);
      if (u1 - u0 < v1 - v0) { [ux, uy] = [-uy, ux]; [u0, u1, v0, v1] = ext(ux, uy); }
      if (q.sw) { [ux, uy] = [-uy, ux]; [u0, u1, v0, v1] = ext(ux, uy); }
      const vx = -uy, vy = ux;
      const W = (u, v, zz) => [e0[0] + u * ux + v * vx, e0[1] + u * uy + v * vy, zz], vm = (v0 + v1) / 2, hw = (v1 - v0) / 2;
      const hip = shape === 3 && (u1 - u0) > 2 * hw ? hw : 0;
      const A = W(u0, v0, z), B = W(u1, v0, z), C = W(u1, v1, z), Dd = W(u0, v1, z), R0 = W(u0 + hip, vm, zt), R1 = W(u1 - hip, vm, zt);
      let s = K.face([A, B, R1, R0], mat) + K.face([C, Dd, R0, R1], mat);
      s += hip ? K.face([B, C, R1], mat) + K.face([Dd, A, R0], mat) : vface(K, [B, C, R1], ux, uy, 'rs') + vface(K, [Dd, A, R0], -ux, -uy, 'rs');
      if (mat === 'sl') s += ln(R0, R1);
      if (rh === 13.5) [[u0, -1], [u1, 1]].forEach(([ue, sg]) => {   // Westgiebel des Langhauses: großes Rundbogenfenster mit Mosaik im Giebelfeld (k06, k09)
        const nx = ux * sg, ny = uy * sg; if (nx * WEST[0] + ny * WEST[1] < .8 || K.facing(nx, ny) <= 1e-6) return;
        const pts = [], R = 3.2, zb = z - 6; pts.push(W(ue, vm - R, zb)); for (let k = 0; k <= 12; k++) { const a = Math.PI * k / 12; pts.push(W(ue, vm - R * Math.cos(a), z + 1.5 + R * Math.sin(a))); } pts.push(W(ue, vm + R, zb));
        s += `<path class="wn dim" data-f="3" d="${K.path(pts)}Z"/><path class="dt" d="${K.path([W(ue, vm, zb), W(ue, vm, z + 1.5 + R)])}${K.path([W(ue, vm - R, z + 1.5), W(ue, vm + R, z + 1.5)])}"/>`;
      });   // Kupferpatina am First
      if (shape === 2 && mc === 0) {   // grüne Kupferkante (Ortgang) am zugewandten Giebelende
        const e = K.facing(ux, uy) > 0 ? [B, R1, C] : K.facing(-ux, -uy) > 0 ? [Dd, R0, A] : null;
        if (e) s += `<path class="cu-d" fill="none" stroke-width="1.4" d="${K.path(e)}"/>`;
      }
      return s;
    }

    /* ---------- Zeichnen ---------- */
    const draw = K => {
      // Reihenfolge für den einen Kartenblick: Teile von hinten nach vorn (Tiefe des Teilschwerpunkts), je Teil erst Wände (hinten → vorn), dann Dach.
      // Das Satteldach des Langhauses überdeckt so die niedrigeren Nordgiebel, Südgiebel/Turm/Chor stehen davor.
      const [vx, vy] = K.view, dep = (x, y) => x * vx + y * vy;
      const info = PART.map((q, i) => { const ps = P.filter(p => p.part === i); const cx = q.r.reduce((a, p) => a + p[0], 0) / q.r.length, cy = q.r.reduce((a, p) => a + p[1], 0) / q.r.length; return { i, ps, d: dep(cx, cy), z0: Math.min(...ps.map(p => p.z0)) }; });
      info.sort((a, b) => (a.z0 - b.z0 > 20 ? 1 : b.z0 - a.z0 > 20 ? -1 : a.d - b.d));
      let s = '';
      info.forEach(({ i, ps }) => {
        ps.slice().sort((a, b) => dep(a.cx, a.cy) - dep(b.cx, b.cy)).forEach(p => {
          if (p.z1 - p.z0 > .05) for (let k = 0; k < p.v.length; k++) if (p.m >> k & 1 && Math.hypot(p.v[k][0] - p.v[(k + 1) % p.v.length][0], p.v[k][1] - p.v[(k + 1) % p.v.length][1]) > .05) s += K.wall(p.v[k], p.v[(k + 1) % p.v.length], Z0 + p.z0, Z0 + p.z1, 'rs', deco(p, p.v[k], p.v[(k + 1) % p.v.length]));
        });
        s += roof(K, PART[i]);
      });
      return s;
    };
    const M = [{ id: 'markuskirche', fp, draw }];
    return { mods: M, lc: [0, 0], z0: 0, top: [-15, -9, Z0 + 72], label: 'Markuskirche', h: 70, len: 60 };
  });
})();


;/* ===== nazarethkirche.js ===== */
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


;/* ===== neues-rathaus.js ===== */
/* Neues Rathaus Hannover (1901–1913) — Modul für die Karte. Lokal: x Ost (0…130), y Süd (0 Nordflügel … 66 Südflügel), z Höhe; Gelände z = 3. */
ISO.landmark('neuesRathaus', H => {
  const { f2, rnd, vari, arch, hl, vl, winR, winA, wins, gable, lathe, hip, saddle, roofPlane } = H;
  const Z0 = 3, EA = 25, RG = EA + 10;
  /* Grundriss nach dem OSM-Umriss (r313173), lokal: Körper x 1,5…128, y 0…62; Höfe x 12,7…34,4 und 95,3…117,4, y 12,2…50,3 */
  const X0 = 1.5, X1 = 128, YN = 12.2, YS = 50.3, YB = 62, CW0 = 12.7, CW1 = 34.4, CE0 = 95.3, CE1 = 117.4;
  const DC = [65, 35];
  /* ---------- Fassaden (Wandkoordinaten: u nach rechts, v nach unten ab Traufe) ---------- */
  function facadeMain(len, h, step = 4.3) {
    let s = hl(0, len, .6) + hl(0, len, 1.3) + hl(0, len, 7.1) + hl(0, len, 14.5) + hl(0, len, 15.1);
    for (let v = 16.5; v < h; v += 1.4) s += hl(0, len, v);
    let w = '';
    const n = Math.max(1, Math.floor((len - 2) / step)), off = (len - n * step) / 2 + step / 2;
    for (let i = 0; i < n; i++) {
      const u = off + i * step;
      w += winR(u - 1.1, 2.3, 2.2, 3.7, 2) + winA(u - 1.25, 8.2, 2.5, 5.6, 1) + winA(u - 1.1, 16.4, 2.2, 4.6, 0);
      if (i < n - 1) s += vl(u + step / 2, 1.3, 14.5) + vl(u + step / 2 + .5, 1.3, 14.5);
    }
    return s + wins(w);
  }
  function facadeCourt(len, h) {
    let s = hl(0, len, .7) + hl(0, len, 7.2) + hl(0, len, 14.6), w = '';
    for (let u = 3; u < len - 1; u += 4.2) w += winR(u - 1, 2.6, 2, 3.4, 2) + winR(u - 1, 8.8, 2, 4.4, 1) + winR(u - 1, 16, 2, 4, 0);
    return s + wins(w);
  }
  const facadeFn = (step) => (len, h) => facadeMain(len, h, step);

  // Giebeldach mit Kehlen: First läuft vom Giebel zurück bis in die Hauptdachfläche (keine offenen Rückseiten)
  function valley(K, L, R, dir, out, ze, zr) {
    const m = [(L[0] + R[0]) / 2, (L[1] + R[1]) / 2], back = out + (zr - ze) / (RG - EA) * 6.1, at = (p, d) => [p[0] + dir[0] * d, p[1] + dir[1] * d], mb = at(m, back), Le = at(L, out), Re = at(R, out);
    return K.face([[...L, ze], [...Le, ze], [...mb, zr], [...m, zr]], 'tl') + K.face([[...m, zr], [...mb, zr], [...Re, ze], [...R, ze]], 'tl');
  }
  /* ---------- Baugruppen ----------
     Jede Gruppe: fp = Grundriss zum Sortieren [x0,y0,x1,y1], draw(K), optional parent + side (Anbau an Seite S/N/E/W) oder above (steht darauf) */
  const M = [];
  const add = m => (M.push(m), m);
  const N_ = { S: [0, 1], N: [0, -1], E: [1, 0], W: [-1, 0] };

  // Flügel
  add({ id: 'north', fp: [X0, 0, X1, YN], draw: K => K.box(X0, 0, Z0, X1 - X0, YN, EA - Z0, 'st', { N: facadeFn(4.3), S: facadeCourt, E: facadeFn(4.3), W: facadeFn(4.3) })
      + hip(K, X0, 0, X1, YN, EA, RG) + roofGables(K, 'N') });
  add({ id: 'south', fp: [X0, YS, X1, YB], draw: K => K.box(X0, YS, Z0, X1 - X0, YB - YS, EA - Z0, 'st', { S: facadeFn(4.3), N: facadeCourt, E: facadeFn(4.3), W: facadeFn(4.3) })
      + hip(K, X0, YS, X1, YB, EA, RG) + roofGables(K, 'S') });
  add({ id: 'west', fp: [X0, YN, CW0, YS], draw: K => K.box(X0, YN, Z0, CW0 - X0, YS - YN, EA - Z0, 'st', { W: facadeFn(4.3), E: facadeCourt }) + hip(K, X0, YN - 3, CW0, YS + 3, EA, RG) });
  add({ id: 'east', fp: [CE1, YN, X1, YS], draw: K => K.box(CE1, YN, Z0, X1 - CE1, YS - YN, EA - Z0, 'st', { E: facadeFn(4.3), W: facadeCourt }) + hip(K, CE1, YN - 3, X1, YS + 3, EA, RG) });
  add({ id: 'center', fp: [CW1, YN, CE0, YS], draw: K => K.box(CW1, YN, Z0, CE0 - CW1, YS - YN, EA - Z0, 'st', { E: facadeCourt, W: facadeCourt }) + mansard(K, CW1, YN, CE0, YS, EA, EA + 8, 7) + glassRoof(K) });
  // Mansarddach: steile rote Flanken, oben flaches Schieferdeck (um den Kuppelturm)
  function mansard(K, x0, y0, x1, y1, ze, zt, ins) {
    const a = [x0, y0, ze], b = [x1, y0, ze], c = [x1, y1, ze], d = [x0, y1, ze];
    const a2 = [x0 + ins, y0 + ins, zt], b2 = [x1 - ins, y0 + ins, zt], c2 = [x1 - ins, y1 - ins, zt], d2 = [x0 + ins, y1 - ins, zt];
    return roofPlane(K, [a, b, b2, a2]) + roofPlane(K, [b, c, c2, b2]) + roofPlane(K, [c, d, d2, c2]) + roofPlane(K, [d, a, a2, d2]) + K.face([a2, b2, c2, d2], 'sl');
  }
  // Glasdach neben dem Kuppelfuß (Ostseite)
  function glassRoof(K) {
    const x = 78, y = 25, w = 8, d = 8, z = EA + 8;
    const a = [x, y, z], b = [x + w, y, z], c = [x + w, y + d, z], e = [x, y + d, z], t = [x + w / 2, y + d / 2, z + 4];
    return K.box(x, y, z, w, d, 1.2, 'glb', {}, false) + K.face([[x, y, z + 1.2], [x + w, y, z + 1.2], t], 'glb') + K.face([[x + w, y, z + 1.2], [x + w, y + d, z + 1.2], t], 'glb') + K.face([[x + w, y + d, z + 1.2], [x, y + d, z + 1.2], t], 'glb') + K.face([[x, y + d, z + 1.2], [x, y, z + 1.2], t], 'glb');
  }

  // Zwerchhäuser mit Volutengiebeln auf den Dächern (Süd- und Nordseite)
  function roofGables(K, side) {
    const xs = side === 'S' ? [31, 85] : [20, 34, 92, 106];
    let s = '';
    xs.forEach(x => {
      const w = 12, yF = side === 'S' ? YB : 0, back = side === 'S' ? [0, -5.5] : [0, 5.5];
      const L = side === 'S' ? [x, yF] : [x + w, yF], R = side === 'S' ? [x + w, yF] : [x, yF];
      if (!K.wallVisible(L, R)) return;
      s += valley(K, L, R, side === 'S' ? [0, -1] : [0, 1], 0, EA, EA + 9);
      s += K.wall(L, R, EA, EA + .01, 'st', (len) => gable(len, 12, wins(winA(len / 2 - 2.7, -7, 2.3, 3.8, 3) + winA(len / 2 + .4, -7, 2.3, 3.8, 3)) + `<circle class="dt" cx="${f2(len / 2)}" cy="-9.6" r=".9"/>`));
    });
    // kleine Gauben dazwischen
    const gx = side === 'S' ? [20, 24, 104, 108, 52, 60, 70, 114] : [44, 52, 78, 86];
    gx.forEach(x => {
      const y = side === 'S' ? YB - 5.5 : 2.5;
      s += K.box(x - 1.3, y, EA + 4, 2.6, 3, 3.2, 'st', side === 'S'
        ? { S: () => wins(winR(.5, .6, 1.6, 2.2, 4)) } : { N: () => wins(winR(.5, .6, 1.6, 2.2, 4)) });
      s += saddle(K, side === 'S' ? [x - 1.6, y + 3] : [x + 1.6, y], side === 'S' ? [x + 1.6, y + 3] : [x - 1.6, y], side === 'S' ? [0, -3] : [0, 3], EA + 7.2, EA + 8.8);
    });
    return s;
  }

  // Kuppelturm (Google Earth, Blick 331°): Quadrat mit breit abgeschrägten Ecken, hohe Doppelfenster, Uhren in Giebelrahmen am Kuppelfuß,
  // große Kupferkuppel, darauf zweigeschossige Steinlaterne mit Kupferhaube; Spitze 97,7 m über Gelände
  add({ id: 'dome', fp: [54, 24, 76, 46], above: 'center', draw: K => {
    const [cx, cy] = DC, A = 11.2, CH = 5.6, TZ = 61, ZB = EA - 4;
    const oct = (a, c) => [[-a + c, -a], [a - c, -a], [a, -a + c], [a, a - c], [a - c, a], [-a + c, a], [-a, a - c], [-a, -a + c]].map(([x, y]) => [cx + x, cy + y]);
    // Wände eines Achtecks, hinten zuerst; deco(i): i gerade = Hauptseite
    const prism = (a, c, z0, z1, mat, deco) => { const p = oct(a, c), w = p.map((q, i) => ({ L: p[(i + 1) % 8], R: q, i })); w.sort((u, v) => K.depth((u.L[0] + u.R[0]) / 2, (u.L[1] + u.R[1]) / 2) - K.depth((v.L[0] + v.R[0]) / 2, (v.L[1] + v.R[1]) / 2));
      return w.map(o => K.wall(o.L, o.R, z0, z1, mat, deco && deco(o.i % 2 === 0))).join('') + K.poly(p.map(q => [...q, z1]), mat + ' tp'); };
    const garland = (len, y) => hl(0, len, y) + hl(0, len, y + .5);
    const face = main => (len, h) => {
      let q = hl(0, len, .5) + garland(len, 1.3) + garland(len, 24.6) + vl(.9, 1.8, h) + vl(len - .9, 1.8, h), w = '';
      for (let v = 27; v < h; v += 1.6) q += hl(0, len, v);
      if (main) { [len / 2 - 4.1, len / 2 + .5].forEach(x => { w += winA(x, 9.4, 3.6, 14, 3, ' hi'); q += `<path class="dt" d="M${f2(x - .5)} 23.6V11.2A2.3 2.3 0 0 1 ${f2(x + 4.1)} 11.2V23.6"/>`; }); q += vl(len / 2, 4, 24); }
      else { w += winA(len / 2 - 1.3, 11, 2.6, 5.4, 4) + winA(len / 2 - 1.3, 18, 2.6, 5, 2); q += vl(len / 2 - 2.4, 4, 24) + vl(len / 2 + 2.4, 4, 24) + `<path class="dt" d="M${f2(len / 2 - 2)} 10L${f2(len / 2)} 6.4L${f2(len / 2 + 2)} 10Z"/>`; }
      return q + wins(w); };
    let s = prism(A, CH, ZB, TZ, 'st', face);
    s += prism(A + .6, CH + .2, TZ, TZ + 1.3, 'st', () => l => hl(0, l, .6));
    // Tambour, Kuppel
    const KR = 10.7, KH = 15, z0 = TZ + 1.3;
    s += lathe(K, cx, cy, [[z0, KR + .2], [z0 + 2.6, KR + .2]], 'st fr', 0, []) + H.round(K, cx, cy, [[z0, KR + .2], [z0 + 2.6, KR + .2]], 6, .08);
    const zk = z0 + 2.6, rk = t => KR * Math.pow(1 - Math.pow(t, 2.05), .6) + .2, prof = []; for (let i = 0; i <= 16; i++) { const t = i / 16 * .97; prof.push([zk + KH * t, rk(t)]); }
    s += lathe(K, cx, cy, [[zk - .5, KR + .7], [zk, KR + .7]], 'cu', 0) + lathe(K, cx, cy, prof, 'cu', 0) + H.round(K, cx, cy, prof, 7, .06);
    { let d = ''; for (let i = 0; i < 24; i++) { const a = Math.PI * 2 * (i + .5) / 24; if (K.facing(Math.cos(a), Math.sin(a)) > 0) d += K.path(prof.map(([z, r]) => [cx + r * Math.cos(a), cy + r * Math.sin(a), z])); } s += `<path class="dt cu-d" opacity=".8" d="${d}"/>`; }
    // kleine Gauben in der Kuppel
    let lk = ''; for (let i = 0; i < 12; i++) { const a = Math.PI * 2 * (i + .5) / 12; if (K.facing(Math.cos(a), Math.sin(a)) < .3) continue; const c = K.P(cx + (rk(.36) + .2) * Math.cos(a), cy + (rk(.36) + .2) * Math.sin(a), zk + KH * .36); lk += `<path class="wn" data-f="4" d="M${f2(c[0] - .7)} ${f2(c[1] + 1)}V${f2(c[1] - .3)}A.7 .7 0 0 1 ${f2(c[0] + .7)} ${f2(c[1] - .3)}V${f2(c[1] + 1)}Z"/>`; }
    s += wins(lk);
    // Uhrgiebel vor dem Kuppelfuß auf den vier Hauptseiten
    [[0, -1], [-1, 0], [1, 0], [0, 1]].forEach(([nx, ny]) => { const tx = ny, ty = -nx, h = 4.4, o = A + .3, L = [cx + nx * o - tx * h, cy + ny * o - ty * h], R = [cx + nx * o + tx * h, cy + ny * o + ty * h];
      const [l, r] = (-(R[1] - L[1]) * nx + (R[0] - L[0]) * ny) > 0 ? [L, R] : [R, L];
      s += K.wall(l, r, TZ + 1.3, TZ + 9.6, 'st', (len, hh) => hl(0, len, hh - .5) + H.clockSVG(len / 2, 4.4, 2.9) + `<path class="st fr" d="M-.4 0C.8 -.3 1.2 -1.4 ${f2(len / 2)} -3.4C${f2(len - 1.2)} -1.4 ${f2(len - .8)} -.3 ${f2(len + .4)} 0Z"/>`); });
    // Pfeiler mit Figuren auf den Schrägen
    [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => { if (K.facing(a, b) < -.5) return; const x = cx + a * (A - CH / 2 + .3), y = cy + b * (A - CH / 2 + .3); s += lathe(K, x, y, [[TZ + 1.3, 1.1], [TZ + 3.4, 1.1], [TZ + 3.6, .9], [TZ + 5, .7], [TZ + 6.4, .45], [TZ + 6.9, .1]], 'st fr', 0, [1]); });
    // Laterne: zwei Steingeschosse (unten beleuchtet), Kupferhaube, Knauf und Spitze
    const LZ = zk + KH * .97 - .2;
    s += lathe(K, cx, cy, [[LZ - .4, 4.2], [LZ + .5, 4.2]], 'st fr', 0);
    s += `<g class="lant-h" filter="url(#bloom)">${lathe(K, cx, cy, [[LZ + .5, 4.4], [LZ + 6.2, 4.4]], '')}</g>` + lathe(K, cx, cy, [[LZ + .5, 3.1], [LZ + 6, 3.1]], 'lant', 6);
    let ps = ''; for (let i = 0; i < 8; i++) { const a = Math.PI * 2 * (i + .5) / 8; if (K.facing(Math.cos(a), Math.sin(a)) > .1) ps += lathe(K, cx + 3.1 * Math.cos(a), cy + 3.1 * Math.sin(a), [[LZ + .5, .42], [LZ + 6, .42]], 'st fr', 0); }
    s += ps + lathe(K, cx, cy, [[LZ + 6, 3.9], [LZ + 6.8, 3.9], [LZ + 7.4, 2.6]], 'st fr', 0, [1]) + lathe(K, cx, cy, [[LZ + 7.4, 2.1], [LZ + 10.4, 2.1]], 'lant', 5) + lathe(K, cx, cy, [[LZ + 10.4, 2.7], [LZ + 11, 2.7]], 'st fr', 0);
    s += lathe(K, cx, cy, [[LZ + 11, 2.5], [LZ + 12.6, 2.2], [LZ + 14, 1.1], [LZ + 15, .7], [LZ + 16.2, .9], [LZ + 17, .3]], 'cu', 4, [1, 4]);
    return s + `<path class="dt cu-d" d="${K.path([[cx, cy, LZ + 17], [cx, cy, 100.7]])}"/>`;
  } });

  // Südseite: Mittelrisalit mit großem Giebel
  add({ id: 'risS', fp: [47.5, 62, 81.5, 66.5], parent: 'south', side: 'S', draw: K => {
    let s = saddle(K, [47.5, 66.5], [81.5, 66.5], [0, -14], 30, 40);
    s += `<g class="flood"><rect transform="${K.plane([45.5, 68.5, 30], [1, 0, 0], [0, 0, -1])}" width="38" height="27" fill="url(#hallglow)"/></g>`;
    s += K.box(47.5, 62, Z0, 34, 4.5, 30 - Z0, 'st', { S: () => {
      let q = hl(0, 34, .6) + hl(0, 34, 1.4) + hl(0, 34, 7.4) + hl(0, 34, 8) + hl(0, 34, 18.6) + hl(0, 34, 19.2);
      for (let v = 20.6; v < 27; v += 1.4) q += hl(0, 34, v);
      [3.4, 10.9, 17.9, 25.4, 31.6].forEach(u => { q += vl(u - .3, 8, 18.6) + vl(u + .3, 8, 18.6); });
      let w = [3.4, 9.7, 16, 22.3, 28.6].map(u => winR(u, 2.4, 2.2, 4, 2)).join('');
      w += [5, 12.5, 19.5, 27].map(u => winA(u - 1.6, 9.2, 5.6, 9, 1, ' hi')).join('');
      w += [6.2, 14.6, 23].map(u => winA(u, 19.8, 4.8, 7.2, 0)).join('');
      return q + `<path class="dt" d="M2 18.2H32M2 17H32"/>` + wins(w);
    }, E: (l) => hl(0, l, .6) + hl(0, l, 8), W: (l) => hl(0, l, .6) + hl(0, l, 8) });
    s += K.wall([47.5, 66.5], [81.5, 66.5], 30, 30.01, 'st', () => gable(34, 17, `<circle class="dt" cx="17" cy="-8.6" r="3.6"/>` + wins(`<circle class="wn hi" data-f="4" cx="17" cy="-8.6" r="2.7"/>` + winA(8.4, -6.4, 2.6, 4.4, 4) + winA(23, -6.4, 2.6, 4.4, 4) + winA(16, -15.6, 2, 3, 4))));
    return s;
  } });
  // Südseite: Freitreppe, Terrasse wird im Gelände gezeichnet
  // Seitentürme mit Kupferhauben (Südfassade)
  const sideTower = x => K => {
    let t = K.box(x, 62, Z0, 10, 5, 34 - Z0, 'st', { S: () => { let q = hl(0, 10, 9) + hl(0, 10, 16.4) + hl(0, 10, 17); for (let v = 18.4; v < 31; v += 1.4) q += hl(0, 10, v);
      return q + wins(winA(3.6, 2, 2.8, 5.5, 2) + winA(3.6, 10.2, 2.8, 5.4, 1) + winA(3.8, 23, 2.4, 4.6, 0)); } });
    const belfry = () => `${hl(0, 10, 1)}${hl(0, 10, 9.4)}${hl(0, 10, 10)}${vl(.8, 1, 22)}${vl(9.2, 1, 22)}` + wins(winA(1.6, 2.4, 2.8, 6.2, 4) + winA(5.6, 2.4, 2.8, 6.2, 4) + winA(3.4, 12, 3.2, 6, 3));
    t += K.box(x, 57.5, 34, 10, 10, 22, 'st', { S: belfry, N: belfry, E: belfry, W: belfry });
    t += K.box(x - .6, 56.9, 56, 11.2, 11.2, 1.3, 'st');
    const pyr = pf => { let q = ''; for (let j = 0; j < pf.length - 1; j++) { const [z0, r0] = pf[j], [z1, r1] = pf[j + 1]; [[-1, -1, 1, -1], [-1, 1, -1, -1], [1, -1, 1, 1], [1, 1, -1, 1]].forEach(([a, b, c, d]) => { const p = (r, u, v, z) => [x + 5 + r * u, 62.5 + r * v, z]; q += K.face([p(r0, a, b, z0), p(r0, c, d, z0), p(r1, c, d, z1), p(r1, a, b, z1)], 'cu'); }); } return q; };
    t += pyr([[57.3, 5.7], [58.6, 4.7], [61, 3.5], [64.6, 2.1]]) + K.box(x + 3.1, 60.6, 64.6, 3.8, 3.8, .5, 'cu');
    const op = (l, h) => wins(winA(.5, .5, 1.1, h - .7, 4, ' hi') + winA(l - 1.6, .5, 1.1, h - .7, 4, ' hi'));
    t += K.box(x + 3.5, 61, 65.1, 3, 3, 3, 'cu', { S: op, E: op, N: op, W: op }) + pyr([[68.1, 2.1], [69, 1.3], [71.4, .15]]);
    return t + `<path class="dt cu-d" d="${K.path([[x + 5, 62.5, 71.2], [x + 5, 62.5, 76]])}"/>`;
  };
  add({ id: 'twW', fp: [19.5, 62, 29.5, 67], parent: 'south', side: 'S', draw: sideTower(19.5) });
  add({ id: 'twE', fp: [100, 62, 110, 67], parent: 'south', side: 'S', draw: sideTower(100) });

  // Eckpavillons mit Giebeln (Süd und Nord)
  const pavilion = (x, side) => K => {
    const yF = side === 'S' ? YB : -2, y0 = side === 'S' ? YB - 4 : -2, dp = side === 'S' ? 4 : 2;
    const L = side === 'S' ? [x, yF] : [x + 14, yF], R = side === 'S' ? [x + 14, yF] : [x, yF];
    let t = valley(K, L, R, side === 'S' ? [0, -1] : [0, 1], side === 'S' ? 0 : 2, EA, EA + 9.6);
    t += K.box(x, y0, Z0, 14, dp, EA - Z0, 'st', { [side]: (l, h) => facadeMain(l, h, 4.6), E: l => hl(0, l, .6), W: l => hl(0, l, .6) });
    t += K.wall(L, R, EA, EA + .01, 'st', () => gable(14, 14, wins(winA(4.2, -8, 2.2, 4, 3) + winA(7.6, -8, 2.2, 4, 3) + winA(6, -12.4, 2, 2.4, 4))));
    return t;
  };
  add({ id: 'pSW', fp: [X0, YB - 4, X0 + 14, YB], parent: 'south', side: 'S', draw: pavilion(X0, 'S') });
  add({ id: 'pSE', fp: [X1 - 14, YB - 4, X1, YB], parent: 'south', side: 'S', draw: pavilion(X1 - 14, 'S') });
  add({ id: 'pNW', fp: [X0, -2, X0 + 14, 0], parent: 'north', side: 'N', draw: pavilion(X0, 'N') });
  add({ id: 'pNE', fp: [X1 - 14, -2, X1, 0], parent: 'north', side: 'N', draw: pavilion(X1 - 14, 'N') });

  // Ost- und Westseite: Mittelrisalite mit Giebel
  const sideRis = side => K => {
    const x = side === 'E' ? X1 : X0 - 1.5, xf = side === 'E' ? X1 + 1.5 : X0 - 1.5, y0 = 22.6, w = 17;
    const L = side === 'E' ? [xf, y0 + w] : [xf, y0], R = side === 'E' ? [xf, y0] : [xf, y0 + w];
    let t = valley(K, L, R, side === 'E' ? [-1, 0] : [1, 0], 1.5, EA, EA + 9);
    t += K.box(x, y0, Z0, 1.5, w, EA - Z0, 'st', { [side]: (l, h) => facadeMain(l, h, 4.2), N: l => hl(0, l, .6), S: l => hl(0, l, .6) });
    t += K.wall(L, R, EA, EA + .01, 'st', () => gable(w, 14, wins(winA(w / 2 - 3, -8, 2.4, 4.4, 3) + winA(w / 2 + .6, -8, 2.4, 4.4, 3)) + `<circle class="dt" cx="${f2(w / 2)}" cy="-11" r="1.3"/>`));
    return t;
  };
  add({ id: 'risE', fp: [X1, 22.6, X1 + 1.5, 39.6], parent: 'east', side: 'E', draw: sideRis('E') });
  add({ id: 'risW', fp: [X0 - 1.5, 22.6, X0, 39.6], parent: 'west', side: 'W', draw: sideRis('W') });

  // Nordseite (Trammplatz): Eingangsrisalit mit Loggia, Welscher Haube und zwei Achtecktürmen (Maße: OSM-Umriss)
  add({ id: 'risN', fp: [55, -8.6, 74.5, 0], parent: 'north', side: 'N', draw: K => {
    const RW = 19.5;
    let s = K.box(55, -8.6, Z0, RW, 8.6, 30 - Z0, 'st', { N: () => {
      let q = hl(0, RW, .6) + hl(0, RW, 1.4) + hl(0, RW, 7.6) + hl(0, RW, 8.2) + hl(0, RW, 18.4) + hl(0, RW, 19);
      for (let v = 20.4; v < 27; v += 1.4) q += hl(0, RW, v);
      // Loggia: drei Bögen zwischen vier Säulen
      let w = [4.25, 9.75, 15.25].map(u => winA(u - 1.8, 9.2, 3.6, 8.4, 1, ' hi')).join('');
      [1.5, 7, 12.5, 18].forEach(u => { q += `<rect class="st fr" x="${f2(u - .45)}" y="9" width=".9" height="9.4"/>`; });
      w += [3.2, 8.7, 14.2].map(u => winR(u, 2.4, 2.2, 4, 2)).join('');
      w += winA(6.2, 20, 7, 7, 0, ' hi') + winA(1.6, 20.8, 3.4, 6, 0) + winA(14.6, 20.8, 3.4, 6, 0);
      return q + `<path class="dt" d="M1 18H18.5M1 17.2H18.5"/>` + wins(w);
    }, E: l => hl(0, l, .6) + hl(0, l, 8.2), W: l => hl(0, l, .6) + hl(0, l, 8.2) });
    s += lathe(K, 64.8, -4.3, [[30, 9.4], [31.2, 9.5], [34, 8.2], [36.6, 5], [38.4, 3.2]], 'cu', 6, [1]);
    s += lathe(K, 64.8, -4.3, [[38.4, 1.8], [41.4, 1.8]], 'lant', 4);
    s += lathe(K, 64.8, -4.3, [[41.4, 2.2], [42.4, 1.9], [44, .7]], 'cu', 3);
    return s + `<path class="dt cu-d" d="${K.path([[64.8, -4.3, 44], [64.8, -4.3, 49]])}"/>`;
  } });
  const octo = cx => K => {
    const cy = -4, r = 4, z1 = 38;
    // Achteckwände, von hinten nach vorn
    const pts = Array.from({ length: 8 }, (_, i) => { const a = Math.PI / 8 + i * Math.PI / 4; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; });
    const walls = pts.map((p, i) => ({ L: p, R: pts[(i + 1) % 8] }));
    const depth = w => K.depth((w.L[0] + w.R[0]) / 2, (w.L[1] + w.R[1]) / 2);
    let s = '';
    walls.sort((a, b) => depth(a) - depth(b)).forEach(w => {
      s += K.wall(w.L, w.R, Z0, z1, 'st', (len) => hl(0, len, .6) + hl(0, len, 8) + hl(0, len, 14.6) + hl(0, len, 21)
        + wins(winA(len / 2 - .9, 2, 1.8, 4.4, 3) + winA(len / 2 - .9, 9.6, 1.8, 3.8, 2) + winA(len / 2 - .9, 16, 1.8, 3.8, 1) + winA(len / 2 - .8, 26, 1.6, 4, 0)));
    });
    s += lathe(K, cx, cy, [[z1, r + .3], [z1 + 1, r + .3]], 'st fr');
    s += lathe(K, cx, cy, [[z1 + 1, r], [z1 + 3, r * .95], [z1 + 5, r * .6], [z1 + 6.2, 1.2]], 'cu', 4, [1]);
    s += lathe(K, cx, cy, [[z1 + 6.2, 1], [z1 + 8.4, 1]], 'cu', 2);
    return s + `<path class="dt cu-d" d="${K.path([[cx, cy, z1 + 8.4], [cx, cy, z1 + 13]])}"/>`;
  };
  add({ id: 'octW', fp: [43, -8, 51, 0], parent: 'north', side: 'N', draw: octo(47) });
  add({ id: 'octE', fp: [78.3, -8, 86.3, 0], parent: 'north', side: 'N', draw: octo(82.3) });

  // Laternen, Bäume, Büsche als eigene Gruppen (richtig sortiert in jeder Ansicht)
  const lamp = (x, y) => add({ id: `l${x}_${y}`, fp: [x - .5, y - .5, x + .5, y + .5], obj: true, draw: K => {
    const a = K.P(x, y, Z0), b = K.P(x, y, Z0 + 5.6), c = K.P(x, y, Z0 + 6.2);
    return `<path class="pole" d="M${f2(a[0])} ${f2(a[1])}L${f2(b[0])} ${f2(b[1])}"/><circle class="lamp-g" cx="${f2(c[0])}" cy="${f2(c[1])}" r="3.4" filter="url(#bloom)"/><circle class="lamp" cx="${f2(c[0])}" cy="${f2(c[1])}" r=".85"/>`;
  } });
  [[44, 82], [86, 82], [10, 82], [120, 82], [44, -12], [86, -12], [20, -26], [110, -26], [-10, 22], [-10, 46], [140, 22], [140, 46]].forEach(([x, y]) => lamp(x, y));
  const tree = (x, y, r) => add({ id: `t${x}_${y}`, fp: [x - r * .7, y - r * .7, x + r * .7, y + r * .7], obj: true, draw: K => {
    const a = K.P(x, y, Z0), b = K.P(x, y, Z0 + r * 1.2); let t = `<path class="trunk" d="M${f2(a[0])} ${f2(a[1])}L${f2(b[0])} ${f2(b[1])}"/>`;
    [[0, 1.9, 1], [-.6, 1.4, .8], [.7, 1.5, .75], [0, 2.6, .7]].forEach(([dx, dz, s]) => { const c = K.P(x + dx * r, y - dx * r, Z0 + r * dz); t += `<circle class="tree" cx="${f2(c[0])}" cy="${f2(c[1])}" r="${f2(r * s)}"/>`; });
    return t;
  } });
  [[-22, 4, 7], [-24, 34, 8], [-22, 64, 7], [-24, 96, 7], [152, 4, 7], [154, 34, 8], [152, 66, 7.5], [154, 98, 7], [-20, -30, 7], [150, -30, 7]].forEach(a => tree(...a));
  const bush = (x, y, r) => add({ id: `b${x}_${y}`, fp: [x - r, y - r, x + r, y + r], obj: true, draw: K => {
    const c = K.P(x, y, Z0 + r * .8);
    return `<ellipse class="bush" cx="${f2(c[0])}" cy="${f2(c[1])}" rx="${f2(r * 1.25)}" ry="${f2(r * .95)}"/><path class="bush-d" d="M${f2(c[0] - r * .7)} ${f2(c[1] - r * .1)}q${f2(r * .7)} ${f2(-r * .6)} ${f2(r * 1.4)} 0"/>`;
  } });
  bush(38, 78, 5.2); bush(92, 78, 5.2);


  const ground = K => K.box(-7, -11, 0, 144, 88, Z0, 'ter', {}, true) + `<rect class="court" transform="${K.TOP(CW0, YN, Z0)}" width="${CW1 - CW0}" height="${YS - YN}"/><rect class="court" transform="${K.TOP(CE0, YN, Z0)}" width="${CE1 - CE0}" height="${YS - YN}"/>`;
  return { mods: M, lc: [65, 33], z0: 0, ground, top: [65, 35, 99], label: 'Neues Rathaus', h: 99, len: 132 };
});


;/* ===== neustaedter.js ===== */
/* Neustädter Hof- und Stadtkirche St. Johannis (Hannover, 1666–1670, Entwurf Girolamo Sartorio zugeschrieben) – Modul, v2 (Überarbeitung nach den Google-Earth-Kadern).
   Lokal: x Ost, y Süd, z Höhe, Gelände z = 1. Grundriss aus dem OSM-Umriss (way 29173386, lange Achse = x, Mindestrechteck 59,0 × 31,1 m → fit ×1,0):
   Westturm (x 0–9,4), querer Westbau mit zwei Giebelrisaliten (x 8–16,4, y 0–31,2), einschiffiger Saal (x 16,4–51,9, 21,2 m breit) mit hohem Ziegeldach,
   Krüppelwalm im Osten und Gaubenluken in drei versetzten Reihen, etwas schmalerer und niedrigerer Chor im Osten (x 51,9–59,1).
   Turm (1691–1700): vierseitiger Sandsteinschaft mit türkisen Kupferbändern, Schieferrock, steinernes Achteck mit weißem Gesims, kupferbrauner Achtecktambour mit Uhren,
   Welsche Haube, Laterne, Zwiebel und Spitze. Höhen (Turm ≈ 72 m, Traufe 10 m, First 17 m) aus Verhältnissen der Kadern geschätzt, siehe ref/neustaedter/README.md. */
(() => {
  const Z0 = 1;
  ISO.landmark('neustaedter', H => {
    const { f2, hl, vl, winA, winR, wins, lathe, saddle, roofPlane, clockSVG } = H, M = [], add = m => (M.push(m), m);
    // Maße (m über Gelände)
    const NX0 = 16.4, NX1 = 51.9, NY0 = 4.9, NY1 = 26.1, NYM = 15.5;      // Saal
    const NE = 10, NR = 17;                                               // Traufe / First Saal
    const BX0 = 8, BX1 = 16.4, BY1 = 31.2, BE = 9, BR = 14;             // Westbau (Quergiebel)
    const CX0 = 51.9, CX1 = 59.1, CY0 = 7.7, CY1 = 22.7, CE = 8.5, CR = 13.2; // Chor
    const TX0 = 0, TY0 = 10.5, TW = 8.6, TD = 9.8, TS = 40;               // Turm: Schaft bis TS
    const TCX = TX0 + TW / 2, TCY = TY0 + TD / 2;
    const NLEN = NX1 - NX0;
    const BAYS = [1.6, 6.9, 12.2, 17.5, 22.8, 28.1];                      // Mitten der sechs hohen Bogenfenster ab Saal-Westende (Kadern v_01/v_03)
    const DOOR = 2;                                                       // Portal unter dem dritten Fenster (von Westen)

    /* ---------- Westturm ---------- */
    add({ id: 'nsTower', fp: [TX0, TY0, TX0 + TW, TY0 + TD], parent: 'nsBlock', side: 'W', draw: K => {
      const wz = (u, zb, w, hh, f, cls) => winA(u, TS - zb - hh, w, hh, f, cls);          // Fenster mit Unterkante zb über Gelände
      const face = (len, withDoor) => hl(0, len, .8) + hl(0, len, 2.2)
        + wins(wz(len / 2 - 1.6 - .7, 31, 1.4, 6.4, 4) + wz(len / 2 + 1.6 - .7, 31, 1.4, 6.4, 3) + wz(len / 2 - .9, 17.5, 1.8, 6.6, 3) + wz(len / 2 - .8, 7.2, 1.6, 5.2, 2)
          + (withDoor ? wz(len / 2 - 1.2, .4, 2.4, 5.4, 1, ' off') : wz(len / 2 - .75, 1.4, 1.5, 4, 2)));
      let s = K.box(TX0, TY0, Z0, TW, TD, TS, 'rs', { S: len => face(len, false), E: len => face(len, false), N: len => face(len, false), W: len => face(len, true) });
      // türkise Kupferbänder (Gesimse) am Schaft
      [12.2, 23.4].forEach(h => { s += K.box(TX0 - .35, TY0 - .35, Z0 + h, TW + .7, TD + .7, .55, 'cu', {}, false); });
      s += K.box(TX0 - .5, TY0 - .5, Z0 + TS, TW + 1, TD + 1, .9, 'st');
      // Schieferrock über dem Schaft (Übergang ins Achteck)
      const zk = Z0 + TS + .9, zr = zk + 1.6, rh = 3.95;
      const x0 = TX0 - .5, y0 = TY0 - .5, x1 = TX0 + TW + .5, y1 = TY0 + TD + .5, qx0 = TCX - rh, qx1 = TCX + rh, qy0 = TCY - rh, qy1 = TCY + rh;
      s += K.face([[x0, y1, zk], [x1, y1, zk], [qx1, qy1, zr], [qx0, qy1, zr]], 'sl') + K.face([[x1, y1, zk], [x1, y0, zk], [qx1, qy0, zr], [qx1, qy1, zr]], 'sl')
        + K.face([[x1, y0, zk], [x0, y0, zk], [qx0, qy0, zr], [qx1, qy0, zr]], 'sl') + K.face([[x0, y0, zk], [x0, y1, zk], [qx0, qy1, zr], [qx0, qy0, zr]], 'sl');
      // regelmäßiges Achteck: Seitenflächen von Radius ra (unten) auf rb (oben); Flächenmitten zeigen in die vier Himmelsrichtungen und diagonal
      const ang = i => Math.PI / 8 + i * Math.PI / 4, ring = (r, z) => Array.from({ length: 8 }, (_, i) => [TCX + r * Math.cos(ang(i)), TCY + r * Math.sin(ang(i)), z]);
      const oct = (ra, za, rb, zb2, mat) => { const A = ring(ra, za), B = ring(rb, zb2); let o = '';
        for (let i = 0; i < 8; i++) o += K.face([A[i], A[(i + 1) % 8], B[(i + 1) % 8], B[i]], mat);
        return o + K.face(B, mat); };
      // steinernes Achteck mit hellen Bogenfenstern und weißem Gesims
      const z1 = zr, z2 = z1 + 3.0, rs1 = 4.3;
      s += oct(rs1, z1, rs1, z2, 'rs');
      let w2 = '';
      [0, 1, 2, 3].forEach(k => { const a = k * Math.PI / 2, nx = Math.cos(a), ny = Math.sin(a); if (K.facing(nx, ny) <= 1e-6) return;
        const cx = TCX + rs1 * .924 * nx, cy = TCY + rs1 * .924 * ny, tx = -ny, ty = nx, hw = .8;
        w2 += `<path class="wn" data-f="3" d="${K.path([[cx - tx * hw, cy - ty * hw, z1 + .6], [cx + tx * hw, cy + ty * hw, z1 + .6], [cx + tx * hw, cy + ty * hw, z2 - .5], [cx - tx * hw, cy - ty * hw, z2 - .5]])}Z"/>`; });
      s += wins(w2);
      s += oct(4.75, z2, 4.75, z2 + .9, 'pl');
      // Tambour (kupferbraun) mit Zifferblättern
      const z3 = z2 + .9, z4 = Z0 + 54.7, ra = 4.0, rb = 3.75;
      s += oct(ra, z3, rb, z4, 'bk');
      [0, 1, 2, 3].forEach(k => { const a = k * Math.PI / 2, nx = Math.cos(a), ny = Math.sin(a);
        if (K.facing(nx, ny) > 1e-6) { const rr = (ra + rb) / 2 * .924 + .05, p = K.P(TCX + rr * nx, TCY + rr * ny, (z3 + z4) / 2 + .2); s += clockSVG(p[0], p[1], 1.45); } });
      // Welsche Haube: Schulter, Einschnürung, Laterne, Zwiebel, Spitze
      s += lathe(K, TCX, TCY, [[z4, rb], [z4 + .6, 4.4], [z4 + 1.5, 4.2], [z4 + 3.0, 3.2], [z4 + 4.1, 2.5], [z4 + 4.5, 2.2]], 'bk', 4, [1]);
      const zl = z4 + 4.5, zlt = zl + 1.6;
      s += `<g class="lant-h" filter="url(#bloom)">${lathe(K, TCX, TCY, [[zl, 2.1], [zlt, 2.1]], '')}</g>` + lathe(K, TCX, TCY, [[zl, 1.75], [zlt, 1.75]], 'lant', 4);
      s += lathe(K, TCX, TCY, [[zlt, 2.1], [zlt + .6, 2.5], [zlt + 2.4, 2.6], [zlt + 4.0, 2.0], [zlt + 5.4, 1.3], [zlt + 5.9, 1.0]], 'bk', 4, [1]);
      s += lathe(K, TCX, TCY, [[zlt + 5.9, 1.1], [zlt + 6.6, .95], [zlt + 8.2, .55], [zlt + 11.2, .08]], 'bk', 3);
      return s;
    } });

    /* ---------- Querer Westbau: Quergiebel mit Satteldach (First Nord–Süd), Giebel nach Norden und Süden ---------- */
    add({ id: 'nsBlock', fp: [BX0, 0, BX1, BY1], parent: 'nsNave', side: 'W', draw: K => {
      const wl = len => { let w = ''; for (const u of [1.9, len - 3.1]) for (const y of [1.3, 4.1, 6.8]) w += winR(u, y, 1.2, 1.6, 1); return hl(0, len, .5) + hl(0, len, 8.4) + hl(0, len, 3.3) + hl(0, len, 6.1) + wins(w); };
      const wlong = len => hl(0, len, .5) + hl(0, len, 8.4) + wins(winA(3, 2.4, 1.6, 4.8, 1) + winA(len - 4.6, 2.4, 1.6, 4.8, 1) + winA(len / 2 - .8, 2.4, 1.6, 4.8, 1));
      let s = K.box(BX0, 0, Z0, BX1 - BX0, BY1, BE, 'pl', { S: wl, N: wl, W: wlong, E: wlong }, false);
      const zE = Z0 + BE, zR = Z0 + BR, xm = (BX0 + BX1) / 2;
      s += roofPlane(K, [[BX0, 0, zE], [BX0, BY1, zE], [xm, BY1, zR], [xm, 0, zR]]) + roofPlane(K, [[BX1, BY1, zE], [BX1, 0, zE], [xm, 0, zR], [xm, BY1, zR]]);
      s += K.face([[BX0, 0, zE], [BX1, 0, zE], [xm, 0, zR]], 'pl') + K.face([[BX1, BY1, zE], [BX0, BY1, zE], [xm, BY1, zR]], 'pl');
      return s;
    } });

    /* ---------- Saal: ockerfarbene Wand mit Lisenen und sechs Bogenfenstern, steiles Ziegeldach, versetzte Gaubenluken ---------- */
    add({ id: 'nsNave', fp: [NX0, NY0, NX1, NY1], draw: K => {
      // Wand-Dekor; rev = Nordwand (Wandkoordinate läuft von Osten nach Westen)
      const wall = rev => len => { let w = '', d = '';
        const U = BAYS.map(u => rev ? len - u : u);
        U.forEach((u, k) => { w += winA(u - .7, 1.2, 1.4, 3.8, 1 + k % 3);
          if (k === DOOR) w += winA(u - .8, 6.9, 1.6, 3.1, 1, ' off'); else w += winR(u - .5, 6.5, 1.0, 1.3, 1 + k % 3); });
        // Lisenen: zwischen den Fenstern und an den Ecken je zwei Linien
        const P = [0, ...U.slice(0, -1).map((u, k) => (u + U[k + 1]) / 2), len];
        P.sort((a, b) => a - b).forEach((p, i) => { const c = Math.min(Math.max(p, .45), len - .45); d += vl(c - .38, .6, NE) + vl(c + .38, .6, NE); });
        return hl(0, len, .5) + hl(0, len, 1.2) + hl(0, len, NE - .6) + hl(0, len, NE - .15) + d + wins(w); };
      const endW = len => hl(0, len, .5) + hl(0, len, NE - .6) + wins(winA(len / 2 - .8, 1.8, 1.6, 4.6, 1) + winR(len / 2 - .6, 7.2, 1.2, 1.6, 2));
      let s = K.box(NX0, NY0, Z0, NLEN, NY1 - NY0, NE, 'pl', { S: wall(false), N: wall(true), E: endW, W: endW }, false);
      const zE = Z0 + NE, zR = Z0 + NR, A = [NX0, NYM, zR], B = [NX1 - 4, NYM, zR];
      const NW = [NX0, NY0, zE], NEc = [NX1, NY0, zE], SE = [NX1, NY1, zE], SW = [NX0, NY1, zE];
      s += roofPlane(K, [NW, NEc, B, A], 'tl', 2.6) + roofPlane(K, [SE, SW, A, B], 'tl', 2.6) + K.face([NEc, SE, B], 'tl') + K.face([SW, NW, A], 'pl');
      // Gaubenluken: drei versetzte Reihen auf jeder Seite (v_01: Süd, v_05: Nord)
      const hatch = (x, t, south) => {
        const y = south ? NY1 - t * (NY1 - NYM) : NY0 + t * (NYM - NY0), z = zE + t * (zR - zE) - .3, hw = .6, dp = 1.2, hh = 1.05;
        const yb = south ? y - dp : y, tri = south ? [[x - hw, y, z + hh], [x + hw, y, z + hh], [x, y, z + hh + .55]] : [[x + hw, y + dp, z + hh], [x - hw, y + dp, z + hh], [x, y + dp, z + hh + .55]];
        const front = () => wins(winR(.18, .15, .75, .7, 3));
        const b = K.box(x - hw, yb, z, hw * 2, dp, hh, 'pl', south ? { S: front } : { N: front }, false);
        return b + saddle(K, [x - hw - .08, south ? y : y + dp], [x + hw + .08, south ? y : y + dp], [0, south ? -dp : dp], z + hh, z + hh + .55) + K.face(tri, 'pl');
      };
      const rowsS = [[.27, [18.2, 27.6, 37]], [.5, [22.9, 32.3, 41.7]], [.72, [27.6, 37, 46.4]]], rowsN = [[.27, [20.5, 29.9, 39.3]], [.5, [25.2, 34.6, 44]], [.72, [29.9, 39.3]]];
      if (K.facing(0, -1, .6) > 0) rowsN.forEach(([t, xs]) => xs.forEach(x => { s += hatch(x, t, false); }));
      if (K.facing(0, 1, .6) > 0) rowsS.forEach(([t, xs]) => xs.forEach(x => { s += hatch(x, t, true); }));
      // türkise Zierspitze an der Nordostecke des Daches
      s += lathe(K, NX1 - .8, NY0 + .8, [[zE - .5, .35], [zE + 1.8, .3], [zE + 3.2, .08]], 'cu', 0);
      return s;
    } });

    /* ---------- Chor: etwas schmaler und niedriger, Walmdach ---------- */
    add({ id: 'nsChancel', fp: [CX0, CY0, CX1, CY1], parent: 'nsNave', side: 'E', draw: K => {
      const side = len => hl(0, len, .5) + hl(0, len, CE - .8) + wins(winA(len / 2 - .8, 1.6, 1.6, 4.8, 1));
      const front = len => { let w = ''; for (const u of [2.6, len / 2 - .8, len - 4.4]) w += winA(u, 1.6, 1.6, 4.8, 1); return hl(0, len, .5) + hl(0, len, CE - .8) + wins(w); };
      let s = K.box(CX0, CY0, Z0, CX1 - CX0, CY1 - CY0, CE, 'pl', { S: side, N: side, E: front }, false);
      const zE = Z0 + CE, zR = Z0 + CR, ym = (CY0 + CY1) / 2, A = [CX0 + 1.5, ym, zR], B = [CX1 - 3.6, ym, zR];
      const P = [[CX0, CY0, zE], [CX1, CY0, zE], [CX1, CY1, zE], [CX0, CY1, zE]];
      s += roofPlane(K, [P[0], P[1], B, A], 'tl', 2.4) + roofPlane(K, [P[2], P[3], A, B], 'tl', 2.4) + K.face([P[1], P[2], B], 'tl') + K.face([P[3], P[0], A], 'tl');
      return s;
    } });

    return { mods: M, lc: [29.55, 15.6], z0: 0, top: [TCX, TCY, 73], pin: [29.55, 15.6, 20.5], label: 'Neustädter Hof- und Stadtkirche', h: 73, len: 59 };
  });
})();


;/* ===== nikolaikapelle.js ===== */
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


;/* ===== nordlb.js ===== */
/* NORD/LB (Norddeutsche Landesbank, Behnisch Behnisch & Partner, 2002) – Modul v2, nach Google-Earth-Kadern: ref/nordlb/ (INDEX.md, README.md)
   Grundriss: OSM-Relation r2479829 (145,3 × 109,1 m im Mindestrechteck), in Metern gezeichnet; Maßstab auf der Karte = 1 (len 145).
   Lokales System: x nach Osten (Az. 94°), y nach Süden (Az. 184°), z Höhe, Gelände z = 1. Nordseite = Friedrichswall (lange dunkelblaue Glasfassade).
   Aufbau: Randbebauung (Nord-, West-, Süd-, Südostflügel, Ostblock) mit Gründächern um einen Hof · Kern („Windrad“) mit gestapelten, gegeneinander
   verdrehten Glaskörpern (Hochhaus, 17 Geschosse) · gläserne Schrägdächer über dem Foyer · Hof mit Rasenkeilen.
   ACHTUNG Wanddeko: y läuft von der Oberkante der Wand nach UNTEN (0 = Traufe, h = Fuß). */
(() => {
  const Z0 = 1;
  ISO.landmark('nordlb', H => {
    const { f2, hl, vl, wins, vari, rnd } = H, M = [], add = m => (M.push(m), m);
    const FL = 3.75;                                           // Geschosshöhe (m)

    /* ---------- Hilfen ---------- */
    const inset = (P, d) => {                                  // konvexes Polygon um d nach innen
      const n = P.length; let A = 0;
      for (let i = 0; i < n; i++) { const a = P[i], b = P[(i + 1) % n]; A += a[0] * b[1] - b[0] * a[1]; }
      const sg = A > 0 ? 1 : -1, L = [];
      for (let i = 0; i < n; i++) { const a = P[i], b = P[(i + 1) % n], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy);
        L.push([a[0] - dy / l * sg * d, a[1] + dx / l * sg * d, dx, dy]); }
      return L.map((l, i) => { const m = L[(i + n - 1) % n], det = m[2] * l[3] - m[3] * l[2], t = ((l[0] - m[0]) * l[3] - (l[1] - m[1]) * l[2]) / det; return [m[0] + m[2] * t, m[1] + m[3] * t]; });
    };
    const rectP = (x0, y0, x1, y1) => [[x1, y0], [x0, y0], [x0, y1], [x1, y1]];     // Reihenfolge wie K.box (Außennormale (−dy, dx))
    const rotRect = (cx, cy, w, d, th) => [[w / 2, -d / 2], [-w / 2, -d / 2], [-w / 2, d / 2], [w / 2, d / 2]]
      .map(([a, b]) => [cx + a * Math.cos(th) - b * Math.sin(th), cy + a * Math.sin(th) + b * Math.cos(th)]);
    const bbox = P => [Math.min(...P.map(p => p[0])), Math.min(...P.map(p => p[1])), Math.max(...P.map(p => p[0])), Math.max(...P.map(p => p[1]))];
    const pane = (x, y, w, h, f) => `<rect class="wn${vari()}" data-f="${f}" x="${f2(x)}" y="${f2(y)}" width="${f2(w)}" height="${f2(h)}"/>`;

    /* Vorhangfassade: Geschossbänder, Pfosten, Fenster (nur ein Teil leuchtet – vari()) */
    const curtain = (o = {}) => (len, h) => {
      const top = o.top || 0, fl = o.fl || FL, n = Math.max(1, Math.round((h - top) / fl)), fh = (h - top) / n;
      const nb = Math.max(1, Math.round(len / (o.bay || 2.4))), bw = len / nb;
      let q = '', w = '';
      for (let r = 0; r < n; r++) {
        const y0 = top + r * fh, fi = n - 1 - r;
        q += hl(0, len, y0 + fh);
        if (o.gf && fi === 0) continue;                         // Erdgeschoss: nur Glasband
        for (let i = 0; i < nb; i++) if (rnd() < (o.d || .55)) w += pane(i * bw + bw * .2, y0 + fh * .2, bw * .6, fh * .5, Math.min(4, fi >> 1));
      }
      for (let i = 1; i < nb; i++) q += vl(i * bw, top, h);
      return q + wins(w);
    };
    const plainWall = (len, h) => { let q = ''; for (let v = FL; v < h - .5; v += FL) q += hl(0, len, v); return q; };

    /* Prisma über beliebigem (auch konkavem) Grundriss: Wände nach Tiefe sortiert, Dach darüber */
    const prism = (K, P, z0, z1, mat, deco, roof) => {
      const w = [];
      P.forEach((L, i) => { const R = P[(i + 1) % P.length]; if (K.wallVisible(L, R)) w.push({ L, R, d: K.depth((L[0] + R[0]) / 2, (L[1] + R[1]) / 2), i }); });
      w.sort((a, b) => a.d - b.d);
      let s = w.map(o => K.wall(o.L, o.R, z0, z1, mat, typeof deco === 'function' ? deco : deco && deco[o.i])).join('');
      if (roof !== false) s += K.poly(P.map(p => [p[0], p[1], z1]), roof || `${mat} tp`);
      return s;
    };
    // Gründach: Betonrand + Substrat
    const green = (K, P, z) => K.poly(P.map(p => [p[0], p[1], z]), 'kc tp') + K.poly(inset(P, .7).map(p => [p[0], p[1], z + .02]), 'grf');
    const tech = (K, x, y, w, d, z, h = 1.8) => K.box(x, y, z, w, d, h, 'kc', {});

    /* ---------- Randbebauung ---------- */
    const N_H = 28, W_H = 27, W2_H = 25, S_H = 23, SE_H = 27, EA_H = 24, EB_H = 20, C_H = 17;
    // Nordflügel (Friedrichswall): lange dunkelblaue Glasfassade, 7 Geschosse
    add({ id: 'nN', fp: [.7, 0, 145.3, 14.4], draw: K => {
      const P = rectP(.7, 0, 145.3, 14.4);
      return K.box(.7, 0, Z0, 144.6, 14.4, N_H, 'glb', { S: curtain({ bay: 2.4 }), E: curtain({ bay: 2.4 }), W: curtain({ bay: 2.4 }), N: curtain({ bay: 2.4 }) }, false)
        + green(K, P, Z0 + N_H) + tech(K, 22, 3, 6, 5, Z0 + N_H) + tech(K, 96, 5, 8, 4, Z0 + N_H) + tech(K, 128, 4, 5, 5, Z0 + N_H);
    } });
    // Westflügel
    add({ id: 'nW', fp: [.7, 14.4, 18.2, 62.2], draw: K => {
      const P = rectP(.7, 14.4, 18.2, 62.2);
      return K.box(.7, 14.4, Z0, 17.5, 47.8, W_H, 'gl', { E: curtain({ bay: 2.4 }), S: curtain({ bay: 2.4 }), W: plainWall }, false) + green(K, P, Z0 + W_H) + tech(K, 5, 30, 6, 5, Z0 + W_H);
    } });
    add({ id: 'nW2', fp: [10, 62.2, 18.2, 96.6], draw: K => {
      const P = rectP(10, 62.2, 18.2, 96.6);
      return K.box(10, 62.2, Z0, 8.2, 34.4, W2_H, 'gl', { E: curtain({ bay: 2.4 }), W: plainWall }, false) + green(K, P, Z0 + W2_H);
    } });
    // Südflügel zur Straße: Glasfassade mit Bändern, oben zurückgesetztes Staffelgeschoss
    add({ id: 'nS', fp: [10, 96.6, 84, 108.1], draw: K => {
      const P = rectP(10, 96.6, 84, 108.1);
      return K.box(10, 96.6, Z0, 74, 11.5, S_H, 'gl', { S: curtain({ bay: 2.4, gf: true }), E: curtain({ bay: 2.4 }), N: curtain({ bay: 2.4 }), W: plainWall }, false)
        + K.poly(P.map(p => [p[0], p[1], Z0 + S_H]), 'kc tp')
        + K.box(14, 99.4, Z0 + S_H, 66, 6.2, 3.6, 'gl', { S: curtain({ bay: 2.4 }), E: curtain({ bay: 2.4 }) }, false) + green(K, rectP(14, 99.4, 80, 105.6), Z0 + S_H + 3.6);
    } });
    // Südostflügel: dunkelblaue Glasfassade nach Osten
    add({ id: 'nSE', fp: [84, 55.2, 103.4, 109.1], draw: K => {
      const P = rectP(84, 55.2, 103.4, 109.1);
      return K.box(84, 55.2, Z0, 19.4, 53.9, SE_H, 'glb', { S: curtain({ bay: 2.4 }), E: curtain({ bay: 2.4, fl: 3.75 }), W: curtain({ bay: 2.4 }) }, false) + green(K, P, Z0 + SE_H) + tech(K, 90, 70, 6, 6, Z0 + SE_H);
    } });
    // Ostflügel und Süd-Ostblock-Flügel: schmale Flügel um den Hof (Gründächer)
    add({ id: 'nE', fp: [131, 14.4, 145.3, 55.8], draw: K => {
      const P = rectP(131, 14.4, 145.3, 55.8);
      return K.box(131, 14.4, Z0, 14.3, 41.4, EA_H, 'glb', { S: curtain({ bay: 2.4 }), E: curtain({ bay: 2.4 }), W: curtain({ bay: 2.4 }) }, false) + green(K, P, Z0 + EA_H);
    } });
    add({ id: 'nES', fp: [103.4, 41, 131, 55.8], draw: K => {
      const P = rectP(103.4, 41, 131, 55.8);
      return K.box(103.4, 41, Z0, 27.6, 14.8, EB_H, 'glb', { S: curtain({ bay: 2.4, gf: true }), N: curtain({ bay: 2.4 }), E: curtain({ bay: 2.4 }) }, false) + green(K, P, Z0 + EB_H) + tech(K, 112, 46, 6, 5, Z0 + EB_H);
    } });

    /* ---------- Kern („Windrad“): Turmfuß, drei Arme (Ost, Süd, West), Hochhaus aus gestapelten, verdrehten Körpern ---------- */
    const TOWER_FP = [50, 26, 84, 56], BASE_H = 17;
    const bar = (id, P, z0, z1, fp, o = {}) => add({ id, fp, above: o.above, draw: K => prism(K, P, Z0 + z0, Z0 + z1, o.mat || 'glb', curtain(o), false) + green(K, P, Z0 + z1) });
    // Turmfuß (Foyer unter dem Hochhaus)
    add({ id: 'tBase', fp: TOWER_FP, draw: K => prism(K, rotRect(66, 41, 28, 26, .12), Z0, Z0 + BASE_H, 'glb', curtain({ bay: 2.4, gf: true }), 'kc tp') });
    bar('barE', rotRect(108, 34, 48, 11, .15), BASE_H, BASE_H + 6.5, [84, 26, 131, 41], { bay: 2.4 });
    bar('barS', rectP(66, 52, 82, 96.6), BASE_H, BASE_H + 5.5, [66, 52, 82, 96.6], { bay: 2.4, gf: true });
    add({ id: 'barW', fp: [18.2, 42, 50, 47], draw: K => prism(K, rotRect(34, 44.5, 32, 4, -.08), Z0 + 12, Z0 + 16, 'gl', curtain({ bay: 2, fl: 4 }), 'gl tp') });
    const tier = (id, P, z0, z1, mat, above, o = {}) => add({ id, fp: TOWER_FP, above, draw: K => prism(K, P, Z0 + z0, Z0 + z1, mat, curtain(o), 'kc tp') });
    tier('tB', rotRect(66, 39, 24, 20, .12), BASE_H, 47, 'glb', 'tBase', { bay: 2.4 });
    tier('tC', rotRect(64, 37, 20, 16, .1), 47, 65, 'glb', 'tB', { bay: 2.4 });
    tier('tD', rotRect(60, 35, 10, 9, .1), 65, 70, 'gl', 'tC', { bay: 2 });
    tier('tS', rotRect(55, 42, 7, 7, .08), BASE_H, 80, 'gl', 'tBase', { bay: 1.8, fl: 4 });
    add({ id: 'tK', fp: TOWER_FP, above: 'tS', draw: K => prism(K, rotRect(55, 42, 5, 5, .08), Z0 + 80, Z0 + 83.5, 'gl', (l, h) => hl(0, l, h / 2) + vl(l / 3, 0, h) + vl(2 * l / 3, 0, h), 'gl tp') });
    // Terrassentreppe (Stufen nach Südosten, Gründächer)
    [[75, 47, 40], [77.5, 49.5, 33], [80, 52, 26]].forEach(([cx, cy, z1], i) => add({ id: 'tT' + i, fp: TOWER_FP, above: 'tB', draw: K => {
      const P = rotRect(cx, cy, 14, 11, .12);
      return prism(K, P, Z0 + BASE_H, Z0 + z1, 'glb', curtain({ bay: 2.4 }), false) + green(K, P, Z0 + z1);
    } }));
    // gläsernes Schrägdach über dem Foyer (Südwestseite des Turmfußes)
    add({ id: 'wedge', fp: [34, 28, 52, 60], draw: K => K.facing(-1, 0) > .3 ? K.face([[52, 28, Z0 + BASE_H], [54, 54, Z0 + BASE_H], [36, 60, Z0 + 1], [34, 30, Z0 + 1]], 'glb') : '' });  // aus Südost fast kantenparallel (Spitzen-Artefakt) → nur zeichnen, wenn die Schräge zum Betrachter zeigt

    /* ---------- Hof ---------- */
    const COURT = [[18.2, 14.4], [131, 14.4], [131, 41], [103.4, 41], [103.4, 55.2], [84, 55.2], [84, 96.6], [18.2, 96.6]];
    const ground = K => K.poly(COURT.map(p => [p[0], p[1], Z0]), 'pave')
      + K.poly([[22, 62, Z0 + .1], [40, 66, Z0 + .1], [34, 88, Z0 + .1], [22, 90, Z0 + .1]], 'grf')
      + K.poly([[88, 20, Z0 + .1], [126, 22, Z0 + .1], [126, 30, Z0 + .1], [90, 27, Z0 + .1]], 'grf');

    return { mods: M, lc: [72.65, 54.55], z0: 0, ground, top: [60, 36, 83], pin: [66, 46, 90], label: 'NORD/LB', h: 83, len: 145.3 };
  });
})();


;/* ===== opernhaus.js ===== */
/* Opernhaus Hannover (Laves, 1845–1852). Lokal: x Ost, y Süd, z Höhe, Gelände z = 1; Front (Portikus) zeigt nach +y.
   Grundriss nach OSM-Way 4816458 (Kreuzform): Flügelblock 81,8 × 55,6 m, Portikus-Arm 29,6 × 17 m vorn, Bühnenarm 29,6 × 11 m hinten (gesamt 83,6 m tief).
   Aufbau nach ref/oper-hbf-aegi/01–04 (Wikimedia Commons, Quellen in quellen.txt):
   · Flügel (Sandstein): Rustika-Erdgeschoss mit Rundbogenfenstern (Lünette über Rechteckfenster), Gurtgesims, Obergeschoss mit Bogenfenstern zwischen Lisenen, Fries mit Feldern, flaches Kupferdach
   · Mittelbau (heller Putz): Bogenfenster in Rahmenfeldern, Inschriftfries „ERNESTUS AUGUSTUS REX CONDIDIT ARTI ET MUSIS MDCCCXXXXV“, Zahnschnitt, Giebel mit Greifen und Figurengruppe, Dachlaterne
   · Mittelrisalit (≈ 8 m vor den Flügeln): unten fünf verglaste Bögen, oben fünf hohe Bogenfenster zwischen Halbsäulen, Triglyphenfries, Balustrade mit Vasen;
     der Mittelbau steht knapp dahinter (die Balustrade verdeckt den Fuß seiner Fenster)
   · Säulenhalle davor (≈ 9 m tief, Rest des OSM-Arms): Säulen vorn und an den Seiten, Stufen, zwei Kandelaber; auf der Terrasse Statuen vor den Pfeilern
   · Ostseite: eingeschossige Säulenhalle am Seiteneingang (Kader 01) */
ISO.landmark('opernhaus', H => {
  const { f2, hl, vl, wins, vari, arch, lathe, hip, saddle, roofPlane } = H;
  const Z0 = 1, M = [], add = m => (M.push(m), m);
  // ---------- Maße (m) ----------
  const W = 81.8, YF = 83.6, YW0 = 11, YW1 = 66.6;    // Gesamtbreite, Vorderkante Portikus, Flügelblock y von … bis …
  const CX0 = 26.2, CX1 = 55.8, CW = CX1 - CX0;       // Mittelbau (Portikus, Zuschauerhaus, Bühne)
  const HW = 17.6, RF = Z0 + HW + .8;                 // Flügelwand, Oberkante Hauptgesims
  const ZE = Z0 + 30, ZC = ZE + .7, ZR = ZC + 4.9;     // Mittelbau: Wand bis, Gesims bis, First
  const YT = YW1 + 8, YG = YT - 5.6;                   // Vorderkante Mittelrisalit (≈ 8 m vor den Flügeln, Kader 01/02), Front des Mittelbaus dahinter zurückgesetzt (Kupferterrasse, Google Earth 61°)
  const X0 = CX0 - .8, X1 = CX1 + .8;                  // Mittelrisalit etwas breiter als der Mittelbau
  const ZP = Z0 + 8.6, ZT = Z0 + 11, HT = 9.4;         // Säulenhalle: Säulen bis, Terrasse; Obergeschoss des Risalits
  const PIER = i => CX0 + i * CW / 5;                  // sechs Pfeiler / Achsen des Mittelrisalits

  // ---------- Fassadenhilfen (Wandkoordinaten: u nach rechts, v nach unten ab Oberkante) ----------
  // Rundbogenfenster mit Lünette (Fächersprossen), Kämpfer, Sprossenkreuz unten
  const fanWin = (x, y, w, h, f, cls = '') => {
    const cx = x + w / 2, sp = y + w / 2, r = w / 2;
    return `<path class="wn${cls || vari()}" data-f="${f}" d="${arch(x, y, w, h)}"/>`
      + `<path class="mul" d="M${f2(x)} ${f2(sp)}H${f2(x + w)}M${f2(cx)} ${f2(y)}V${f2(y + h)}M${f2(cx)} ${f2(sp)}L${f2(cx - r * .71)} ${f2(sp - r * .71)}M${f2(cx)} ${f2(sp)}L${f2(cx + r * .71)} ${f2(sp - r * .71)}`
      + (h - w / 2 > 3 ? `M${f2(x)} ${f2(sp + (h - w / 2) * .5)}H${f2(x + w)}` : '') + `"/>`;
  };
  // Archivolte (Bogenrahmen) und Schlussstein
  const archivolt = (x, y, w, h, o = .35) => `<path class="dt" d="M${f2(x - o)} ${f2(y + h)}V${f2(y + w / 2)}A${f2(w / 2 + o)} ${f2(w / 2 + o)} 0 0 1 ${f2(x + w + o)} ${f2(y + w / 2)}V${f2(y + h)}"/>`
    + `<path class="dt" d="M${f2(x + w / 2 - .3)} ${f2(y - o - .05)}h.6l-.12 .6h-.36Z"/>`;
  // Keilsteine um einen Rustika-Bogen
  const voussoirs = (x, y, w) => { const cx = x + w / 2, cy = y + w / 2, r0 = w / 2, r1 = w / 2 + .7; let d = '';
    for (let k = 0; k <= 6; k++) { const a = Math.PI * (1 + k / 6); d += `M${f2(cx + r0 * Math.cos(a))} ${f2(cy + r0 * Math.sin(a))}L${f2(cx + r1 * Math.cos(a))} ${f2(cy + r1 * Math.sin(a))}`; }
    return `<path class="dt" d="${d}"/><path class="dt" d="M${f2(cx - r1)} ${f2(cy)}A${f2(r1)} ${f2(r1)} 0 0 1 ${f2(cx + r1)} ${f2(cy)}"/>`; };
  const rect = (x, y, w, h) => `<path class="dt" d="M${f2(x)} ${f2(y)}h${f2(w)}v${f2(h)}h${f2(-w)}Z"/>`;
  const pil = (u, y0, y1, w = .7) => vl(u - w / 2, y0, y1) + vl(u + w / 2, y0, y1);
  // Zahnschnitt unter dem Gesims
  const dentils = (len, y, step = .55) => { let d = ''; for (let u = .3; u < len - .2; u += step) d += `M${f2(u)} ${f2(y)}v.32`; return `<path class="dt" d="${d}"/>`; };
  // Triglyphenfries
  const triglyph = (len, y0, y1, step = 1.5) => { let d = ''; for (let u = .6; u < len - .3; u += step) d += `M${f2(u)} ${f2(y0)}V${f2(y1)}M${f2(u + .3)} ${f2(y0)}V${f2(y1)}M${f2(u + .6)} ${f2(y0)}V${f2(y1)}`; return `<path class="dt" d="${d}"/>`; };
  // Balustrade: Handlauf, Docken, Postamente an den Stellen ps (Wandkoordinaten)
  const balustrade = (ps = []) => (len, h) => {
    let s = hl(0, len, .25) + hl(0, len, h - .25), d = '';
    for (let u = .35; u < len - .2; u += .42) if (!ps.some(p => Math.abs(p - u) < .55)) d += `M${f2(u)} .4V${f2(h - .4)}`;
    s += `<path class="dt" d="${d}"/>`;
    ps.forEach(p => { s += rect(p - .45, 0, .9, h); });
    return s;
  };

  // ---------- Flügel ----------
  // Fassade eines Flügels: Fenster nur in den Abschnitten rg (die Mitte verdecken Portikus bzw. Bühnenarm)
  const wingFace = (rg, step) => (len, h) => {
    let q = hl(0, len, .25) + hl(0, len, .5) + hl(0, len, 1.75) + hl(0, len, 2.1);     // Kranzgesims, Fries, Architrav
    q += hl(0, len, 9.0) + hl(0, len, 9.45) + hl(0, len, 9.9);                       // Gurtgesims über dem Erdgeschoss
    for (let v = 10.55; v < h - 1.1; v += .65) q += hl(0, len, v);                    // Rustika
    q += hl(0, len, h - 1.0) + hl(0, len, h - .45);                                    // Sockel
    let w = '';
    rg.forEach(([a, b]) => {
      const n = Math.max(1, Math.floor((b - a - 1.6) / step)), off = a + (b - a - n * step) / 2;
      // Friesfelder
      for (let u = a + .5; u < b - 1.2; u += 1.15) q += rect(u, .72, .8, .82);
      // Eckquader / Lisenen an den Abschnittsrändern
      q += pil(a + .45, 2.1, 9.0, .9) + pil(b - .45, 2.1, 9.0, .9);
      for (let i = 0; i < n; i++) {
        const u = off + step * (i + .5);
        w += fanWin(u - 1.15, 3.0, 2.3, 5.6, 2) + fanWin(u - 1.05, 11.0, 2.1, 5.0, 1);
        q += archivolt(u - 1.15, 3.0, 2.3, 5.6) + rect(u - 1.4, 8.6, 2.8, .3) + voussoirs(u - 1.05, 11.0, 2.1);
        if (i < n - 1) q += pil(off + step * (i + 1), 2.1, 9.0);
      }
    });
    return q + wins(w);
  };
  add({ id: 'opWing', o: .2, fp: [0, YW0, W, YW1], draw: K => {
    const fr = [[0, CX0], [CX1, W]], sd = len => [[0, len]];
    let s = K.box(0, YW0, Z0, W, YW1 - YW0, HW, 'st', { S: wingFace(fr, 4.4), N: wingFace(fr, 4.4), E: (l, h) => wingFace(sd(l), 4.6)(l, h), W: (l, h) => wingFace(sd(l), 4.6)(l, h) }, false);
    s += K.box(-.45, YW0 - .45, Z0 + HW, W + .9, YW1 - YW0 + .9, .8, 'st', { S: l => hl(0, l, .4), E: l => hl(0, l, .4), W: l => hl(0, l, .4), N: l => hl(0, l, .4) });
    // Flügeldächer (Google Earth, Blick 61°): umlaufende Kupferschräge, innen vertieftes dunkles Flachdach mit Oberlicht
    const rim = (x0, x1, inL, inR) => { const y0 = YW0 - .2, y1 = YW1 + .2, i = 7.5, zt = RF + 2.4, a0 = x0 + inL, a1 = x1 - inR, b0 = y0 + i, b1 = y1 - i, zi = RF + .9;
      let q = roofPlane(K, [[x1, y0, RF], [x0, y0, RF], [a0, b0, zt], [a1, b0, zt]], 'cu') + roofPlane(K, [[x0, y0, RF], [x0, y1, RF], [a0, b1, zt], [a0, b0, zt]], 'cu') + roofPlane(K, [[x1, y1, RF], [x1, y0, RF], [a1, b0, zt], [a1, b1, zt]], 'cu');
      q += K.poly([[a0, b0, zi], [a1, b0, zi], [a1, b1, zi], [a0, b1, zi]], 'sl') + K.wall([a0, b0], [a1, b0], zi, zt, 'st') + K.wall([a0, b1], [a0, b0], zi, zt, 'st') + K.wall([a1, b0], [a1, b1], zi, zt, 'st');
      const xm = (a0 + a1) / 2; q += K.box(xm - 3, b0 + 6, zi, 6, 12, .7, 'glb') + K.box(xm - 2, b1 - 12, zi, 4, 5, 1.4, 'pl');
      return q + roofPlane(K, [[x0, y1, RF], [x1, y1, RF], [a1, b1, zt], [a0, b1, zt]], 'cu'); };
    s += rim(-.2, CX0, 7.5, .01) + rim(CX1, W + .2, .01, 7.5);
    return s;
  } });
  // Säulenhalle am Seiteneingang (Ostseite, hinterer Teil; Kader 01)
  add({ id: 'opLoggia', o: .25, fp: [W, 14, W + 3.2, 31], parent: 'opWing', side: 'E', draw: K => {
    const x1 = W + 3.0, z1 = Z0 + 6.8;
    let s = K.box(W, 14, Z0, 3.2, 17, .5, 'st');
    [14.6, 20.4, 26.2, 30.4].forEach(y => { s += lathe(K, x1 - .5, y, [[Z0 + .5, .5], [Z0 + .9, .42], [z1 - .5, .38], [z1, .55]], 'st fr', 2, [1]); });
    s += K.box(W, 14, z1, 3.2, 17, 1.2, 'st', { E: l => hl(0, l, .35) + hl(0, l, .7), S: l => hl(0, l, .35), N: l => hl(0, l, .35) });
    return s;
  } });

  // ---------- Bühnenarm hinten: unten wie die Flügel, oben Putz bis zur Traufe des Mittelbaus ----------
  const plainUp = (step, y0 = 2.6, ww = 2.2, wh = 5.2) => (len, h) => {
    let q = hl(0, len, .3) + hl(0, len, .65) + dentils(len, .7) + hl(0, len, 2.1), w = '';
    const n = Math.max(1, Math.floor((len - 1.4) / step)), off = (len - n * step) / 2;
    for (let i = 0; i < n; i++) { const u = off + step * (i + .5);
      q += rect(u - ww / 2 - .6, y0 - .5, ww + 1.2, wh + 1.1); w += fanWin(u - ww / 2, y0, ww, wh, 4);
      if (i < n - 1) q += pil(off + step * (i + 1), 2.1, h - .3, .8); }
    return q + hl(0, len, h - .3) + wins(w);
  };
  add({ id: 'opRear', o: .5, fp: [CX0, 0, CX1, YW0], draw: K => {
    const lo = (len, h) => wingFace([[0, len]], 4.6)(len, h);
    let s = K.box(CX0, 0, Z0, CW, YW0, HW, 'st', { N: lo, E: lo, W: lo }, false);
    s += K.box(CX0, 0, Z0 + HW, CW, YW0, .8, 'st', { N: l => hl(0, l, .4), E: l => hl(0, l, .4), W: l => hl(0, l, .4) }, false);
    s += K.box(CX0, 0, RF, CW, YW0, ZE - RF, 'pl', { N: plainUp(4.9), E: plainUp(5.2), W: plainUp(5.2) }, false);
    return s;
  } });

  // ---------- Mittelbau (Zuschauerhaus) über dem Flügeldach: heller Putz; Front steht knapp hinter der Balustrade des Risalits ----------
  const ped = len => `<path class="pl fr" d="M0 0L${f2(len / 2)} -4.9L${f2(len)} 0Z"/><path class="dt" d="M1.2 -.45L${f2(len / 2)} -4.15L${f2(len - 1.2)} -.45Z"/><path class="dt" d="M.4 -.25H${f2(len - .4)}"/>`;
  add({ id: 'opCenter', o: .4, fp: [CX0, YW0, CX1, YG], above: 'opWing', draw: K => {
    const hC = ZE - RF;
    // Front: fünf Bogenfenster in Rahmenfeldern, Inschriftfries
    const front = (len, h) => {
      let q = hl(0, len, .3) + hl(0, len, .65) + dentils(len, .7) + hl(0, len, 1.1) + hl(0, len, 2.25), w = '';
      for (let i = 0; i < 5; i++) { const u = (i + .5) * len / 5;
        q += rect(u - 2.0, 2.7, 4.0, 7.4) + archivolt(u - 1.3, 3.3, 2.6, 6.0, .3); w += fanWin(u - 1.3, 3.3, 2.6, 6.0, 5, ' hi');
        if (i > 0) q += pil(i * len / 5, 2.25, h - .3, .9); }
      w += `<text class="wn dim" data-f="5" x="1.2" y="1.92" font-size=".82" font-family="Georgia,'Times New Roman',serif" textLength="${f2(len - 2.4)}" lengthAdjust="spacingAndGlyphs">ERNESTUS·AUGUSTUS·REX·CONDIDIT·ARTI·ET·MUSIS·MDCCCXXXXV</text>`;
      return q + wins(w);
    };
    let s = K.box(CX0, YW0, RF, CW, YG - YW0, hC, 'pl', { S: front, E: plainUp(6.2), W: plainUp(6.2) }, false);
    // Hauptgesims rundum (auch über dem Bühnenarm), Satteldach aus Kupfer, Giebel vorn und hinten
    s += K.box(CX0 - .4, -.4, ZE, CW + .8, YG + .8, .7, 'pl', { S: l => hl(0, l, .35), E: l => hl(0, l, .35), W: l => hl(0, l, .35), N: l => hl(0, l, .35) }, false);
    s += saddle(K, [CX0 - .4, YG + .4], [CX1 + .4, YG + .4], [0, -(YG + .8)], ZC, ZR, 'cu');
    s += K.wall([CX0 - .4, YG + .4], [CX1 + .4, YG + .4], ZC, ZC + .01, 'pl', ped);
    s += K.wall([CX1 + .4, -.4], [CX0 - .4, -.4], ZC, ZC + .01, 'pl', ped);
    // Schornsteine an der Traufe hinten, Dachlaterne vorn links
    const eave = dx => ZC + dx / (CW / 2 + .4) * (ZR - ZC);
    [[CX0 + 1.6, 6], [CX0 + 1.6, 18], [CX1 - 2.5, 6], [CX1 - 2.5, 18]].forEach(([x, y]) => { s += K.box(x, y, eave(1.4) - .3, .9, 1.2, 2.6, 'pl', { S: l => hl(0, l, .3), E: l => hl(0, l, .3), W: l => hl(0, l, .3), N: l => hl(0, l, .3) }); });
    const zl = eave(3.6);
    // Akrotere: Greifen an den Giebelecken, Figurengruppe (zwei Adler mit Lyra) auf Kupfersockel am First
    const at = (x, y, z, d, cls) => { const p = K.P(x, y, z); return `<path class="${cls}" transform="translate(${f2(p[0])} ${f2(p[1])})" d="${d}"/>`; };
    const griffin = 'M-1 0V-.7L-.7 -1.1-.6 -1.6-.2 -1.3 0 -1.9 .3 -1.5 .2 -1.1 .7 -.9 .9 -.4 1 0Z';
    s += at(CX0 + .2, YG + .4, ZC, griffin, 'cu fr') + at(CX1 - .2, YG + .4, ZC, griffin, 'cu fr');
    const cx = (CX0 + CX1) / 2;
    s += K.box(cx - 1.3, YG - 1.2, ZR - .6, 2.6, 1.6, 1.4, 'cu', {});
    s += at(cx, YG + .2, ZR + .8, 'M-2.4 0L-2.2 -1.1-1.7 -1.5-1.9 -2.3-1.3 -2-1 -1.2-.55 -1.3-.45 -2.5 0 -3.1 .45 -2.5 .55 -1.3 1 -1.2 1.3 -2 1.9 -2.3 1.7 -1.5 2.2 -1.1 2.4 0Z', 'cu fr');
    s += at(cx, YG + .2, ZR + 3.6, 'M0 0V-3.4', 'dt cu-d');
    return s;
  } });

  // ---------- Mittelrisalit (springt ~8 m vor die Flügel): unten Bogenhalle (Rückwand der Säulenhalle), oben fünf hohe Bogenfenster zwischen Halbsäulen ----------
  add({ id: 'opTier', o: .3, fp: [X0, YW1, X1, YT], parent: 'opCenter', side: 'S', draw: K => {
    const WT = X1 - X0, D = YT - YW1, ztop = ZT + HT, off = CX0 - X0;
    // Erdgeschoss: fünf verglaste Bögen (Eingänge) vorn, je ein Bogen an den Seiten (Kader 01)
    const arcade = (n, o = 0, ww) => (len, h) => { let q = hl(0, len, .3) + hl(0, len, h - .3), w = ''; const b = (ww || len) / n;
      for (let i = 0; i < n; i++) { const u = o + (i + .5) * b, aw = Math.min(b * .62, 4.0);
        w += fanWin(u - aw / 2, 2.6, aw, h - 2.9, 1, ' dim'); q += archivolt(u - aw / 2, 2.6, aw, h - 2.9, .3) + rect(u - aw / 2 - .5, 2.6 + aw / 2, .5, .35) + rect(u + aw / 2, 2.6 + aw / 2, .5, .35); }
      for (let v = 3.2; v < h - .5; v += .7) { /* Rustika nur auf den Pfeilern: kurze Fugen */ for (let i = 0; i <= n; i++) { const u = o + i * b; q += `<path class="dt" d="M${f2(u - .9)} ${f2(v)}H${f2(u + .9)}"/>`; } }
      return q + wins(w); };
    let s = K.box(X0, YW1, Z0 + 1.2, WT, D, ZT - Z0 - 1.2, 'st', { S: arcade(5, off, CW), E: arcade(1), W: arcade(1) }, false);
    // Obergeschoss
    const ent = l => hl(0, l, .3) + hl(0, l, .6) + dentils(l, .62) + triglyph(l, 1.0, 1.75, 1.2) + hl(0, l, 1.85) + hl(0, l, 2.15);
    const fr = (len, h) => { let q = ent(len) + hl(0, len, h - .35), w = '';
      for (let i = 0; i < 5; i++) { const u = off + (i + .5) * CW / 5;
        w += fanWin(u - 1.45, 2.9, 2.9, 6.1, 3, ' hi'); q += archivolt(u - 1.45, 2.9, 2.9, 6.1, .35) + rect(u - 1.75, 9.0, 3.5, .25); }
      for (let i = 0; i <= 5; i++) q += pil(off + i * CW / 5, 2.15, h - .35, 1.1);
      return q + wins(w); };
    const fs = (len, h) => { let q = ent(len) + hl(0, len, h - .35); const u = len / 2;
      q += archivolt(u - 1.3, 2.9, 2.6, 6.1, .35) + pil(.6, 2.15, h - .35, .9) + pil(len - .6, 2.15, h - .35, .9);
      return q + wins(fanWin(u - 1.3, 2.9, 2.6, 6.1, 3)); };
    s += K.box(X0, YW1, ZT, WT, D, HT, 'st', { S: fr, E: fs, W: fs }, false) + `<rect class="cu" transform="${K.TOP(X0, YW1, ZT + HT - .1)}" width="${f2(WT)}" height="${f2(D)}"/>`;
    // Halbsäulen vor den Pfeilern (an den Ecken gekuppelt)
    const hs = [];
    for (let i = 0; i <= 5; i++) hs.push(PIER(i));
    hs.push(PIER(0) - 1.0, PIER(5) + 1.0);
    hs.sort((a, b) => K.depth(a, YT) - K.depth(b, YT)).forEach(x => { s += lathe(K, x, YT + .25, [[ZT + .3, .5], [ZT + .7, .42], [ztop - 2.6, .38], [ztop - 2.25, .52]], 'st fr', 3, [1, 3]); });
    // Gesimsplatte nur dort, wo der Mittelbau sie nicht verdeckt (vorn und an den Seiten), Balustrade mit Postamenten und Vasen
    const lid = (x, y, w, d) => K.box(x, y, ztop, w, d, .45, 'st', { S: l => hl(0, l, .22), E: l => hl(0, l, .22), W: l => hl(0, l, .22) });
    s += lid(X0 - .3, YG, WT + .6, YT - YG + .3) + lid(X0 - .3, YW1, CX0 - X0 + .3, YG - YW1) + lid(CX1, YW1, X1 - CX1 + .3, YG - YW1);
    const zb = ztop + .45, hb = 1.3, yb = YT - .1;
    const ps = Array.from({ length: 6 }, (_, i) => PIER(i) - (X0 - .1));
    s += K.wall([X0 - .1, yb], [X1 + .1, yb], zb, zb + hb, 'st', balustrade(ps))
      + K.wall([X1 + .1, yb], [X1 + .1, YW1 + .3], zb, zb + hb, 'st', balustrade([.45, yb - YW1 - .75]))
      + K.wall([X0 - .1, YW1 + .3], [X0 - .1, yb], zb, zb + hb, 'st', balustrade([.45, yb - YW1 - .75]));
    const URN = 'M-.2 0L-.14 -.18-.42 -.42-.46 -.72-.34 -.9-.4 -1.0H.4L.34 -.9 .46 -.72 .42 -.42 .14 -.18 .2 0Z';
    const urn = (x, y) => { const p = K.P(x, y, zb + hb); return `<path class="st fr" transform="translate(${f2(p[0])} ${f2(p[1])})" d="${URN}"/><path class="dt" transform="translate(${f2(p[0])} ${f2(p[1])})" d="M-.44 -.7H.44"/>`; };
    const urns = [];
    for (let i = 0; i <= 5; i++) urns.push([PIER(i), yb]);
    urns.push([X1 + .1, YW1 + 1.0], [X0 - .1, YW1 + 1.0]);
    urns.sort((a, b) => K.depth(...a) - K.depth(...b)).forEach(([x, y]) => { s += urn(x, y); });
    return s;
  } });

  // ---------- Säulenhalle vor dem Risalit (~9 m tief): Stufen, Säulen vorn und an den Seiten, Gebälk mit Terrasse, Statuen, Kandelaber ----------
  add({ id: 'opPorch', o: .1, fp: [CX0 - 4.2, YT, CX1 + 4.2, YF + 3.2], parent: 'opTier', side: 'S', draw: K => {
    const XS0 = CX0 - 3.2, WS = CW + 6.4, XP0 = CX0 - 1.2, WP = CW + 2.4;
    let s = K.box(XS0, YF + .1, Z0, WS, 2.7, .4, 'st') + K.box(XS0 + .3, YF + .1, Z0 + .4, WS - .6, 1.8, .4, 'st') + K.box(XS0 + .6, YF + .1, Z0 + .8, WS - 1.2, .9, .4, 'st');
    s += K.box(XP0, YT, Z0, WP, YF - YT + .1, 1.2, 'st', { S: l => hl(0, l, .35), E: l => hl(0, l, .35), W: l => hl(0, l, .35) });
    // warmes Licht auf dem Boden und in der Tiefe der Säulenhalle
    s += `<path class="spot w" fill-opacity=".55" d="${K.path([[XP0, YT, Z0 + 1.25], [XP0 + WP, YT, Z0 + 1.25], [XP0 + WP, YF, Z0 + 1.25], [XP0, YF, Z0 + 1.25]])}Z"/>`;
    // Säulen: sechs vorn vor den Achsen (Ecken gekuppelt), zwei je Seite; hinten stehen sie vor den Pfeilern der Bogenhalle
    const col = (x, y) => lathe(K, x, y, [[Z0 + 1.2, .62], [Z0 + 1.6, .5], [ZP - .6, .44], [ZP - .25, .6], [ZP, .66]], 'st fr', 3, [1, 3]);
    const cols = [];
    for (let i = 0; i <= 5; i++) cols.push([PIER(i), YF - .7]);
    cols.push([PIER(0) + 1.4, YF - .7], [PIER(5) - 1.4, YF - .7]);
    [YT + 2.6, YT + 5.6].forEach(y => { cols.push([XP0 + .6, y], [XP0 + WP - .6, y]); });
    cols.sort((a, b) => K.depth(...a) - K.depth(...b)).forEach(([x, y]) => { s += col(x, y); });
    // Gebälk: Architrav, Triglyphenfries, Gesims; Oberseite = Terrasse
    const ent = l => hl(0, l, .35) + hl(0, l, .7) + triglyph(l, .85, 1.55, 1.48) + hl(0, l, 1.65) + hl(0, l, 2.05);
    s += K.box(XP0, YT, ZP, WP, YF - YT, ZT - ZP, 'st', { S: ent, E: ent, W: ent });
    // eiserne Brüstung an der Terrassenkante
    const rail = (L, R) => { const dx = R[0] - L[0], dy = R[1] - L[1], len = Math.hypot(dx, dy); let d = `M0 0H${f2(len)}M0 .9H${f2(len)}`;
      for (let u = .3; u < len; u += .6) d += `M${f2(u)} 0V.9`;
      return K.g(K.plane([L[0], L[1], ZT + .9], [dx / len, dy / len, 0], [0, 0, -1]), `<path class="dt" d="${d}"/>`); };
    s += rail([XP0 + .2, YT + .2], [XP0 + .2, YF - .2]) + rail([XP0 + WP - .2, YT + .2], [XP0 + WP - .2, YF - .2]) + rail([XP0 + .2, YF - .2], [XP0 + WP - .2, YF - .2]);
    // Statuen auf der Terrasse vor den Pfeilern des Obergeschosses (Gewandfiguren als Schattenriss auf Sockeln)
    const FIG = 'M-.42 0L-.36 -.9-.3 -1.55-.38 -1.95-.3 -2.2-.12 -2.28-.14 -2.42A.2 .2 0 1 1 .14 -2.42L.12 -2.28 .32 -2.2 .46 -1.85 .5 -1.45 .34 -1.4 .3 -1.6 .32 -.9 .44 0Z';
    const statue = (x, y) => { const p = K.P(x, y, ZT + .7);
      return K.box(x - .5, y - .5, ZT, 1.0, 1.0, .7, 'st', { S: l => hl(0, l, .2), E: l => hl(0, l, .2), W: l => hl(0, l, .2), N: l => hl(0, l, .2) })
        + `<path class="st fr" transform="translate(${f2(p[0])} ${f2(p[1])})" d="${FIG}"/>`; };
    for (let i = 0; i <= 5; i++) s += statue(PIER(i), YT + 1.3);
    // Kandelaber vor den Ecken
    [CX0 - 2.4, CX1 + 2.4].forEach(x => { const y = YF + 2.2;
      s += K.box(x - .55, y - .55, Z0 + .4, 1.1, 1.1, 1.0, 'st') + lathe(K, x, y, [[Z0 + 1.4, .2], [Z0 + 2.2, .14], [Z0 + 5.4, .1]], 'brz', 0);
      [[-.65, 0, 5.5], [.65, 0, 5.5], [0, 0, 6.2]].forEach(([dx, dy, dz]) => { const p = K.P(x + dx, y + dy, Z0 + dz); s += `<g class="wins"><circle class="wn hi" data-f="1" cx="${f2(p[0])}" cy="${f2(p[1])}" r=".42"/></g>`; }); });
    return s;
  } });

  return { mods: M, lc: [W / 2, YF / 2], z0: 0, top: [W / 2, 38, ZR + 3], pin: [W / 2, 40, ZR + 4], label: 'Opernhaus', h: 40, len: 83.6 };
});


;/* ===== telemax.js ===== */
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


;/* ===== vwtower.js ===== */
/* VW-Tower („Telemoritz“, ehem. Fernmeldeturm Hannover; Stahlbeton 1958–59, Fritz Leonhardt) – Modul, eine Datei pro Gebäude.
   Aufbau nach Google-Earth-Kadern ref/vwtower/foto/: Schaft ~66 m, breites Deck mit gerippter Brüstung (Ø 22 m, passt zum OSM-Kreis),
   dunkle Trommel, drei schmale Scheiben mit Fensterhälsen (Ø ~17 m), oben Sockel mit drei runden Logoschildern (Ø ≈ 8 m), Mast bis 141 m.
   Lokal: x Ost, y Süd, z Höhe, Gelände z = 1, Schaftachse bei (12, 12). */
(() => {
  const Z0 = 1, CX = 12, CY = 12;
  const LOGOS = true; // Kadern zeigen die Schilder; real 2024 abmontiert (siehe ref/vwtower/README.md). false = nur Sockel + Mast
  ISO.landmark('vwtower', H => {
    const { f2, hull, vari, wins } = H, M = [], TAU = Math.PI * 2;
    // Sichtbarkeit / Schattenseite einer Zylindernormale (Winkel a im lokalen System)
    const vis = (K, a, m = 0) => K.facing(Math.cos(a), Math.sin(a)) > m;
    const dark = (K, a) => Math.sin(a) * K.view[0] - Math.cos(a) * K.view[1] < 0;
    const P2 = pts => 'M' + pts.map(p => p.map(f2).join(' ')).join('L') + 'Z';
    const ringPts = (K, z, r, n = 48) => Array.from({ length: n }, (_, i) => K.P(CX + r * Math.cos(TAU * i / n), CY + r * Math.sin(TAU * i / n), Z0 + z));
    // Drehkörper aus Profil [[z, r], …]: Hülle hell (fr), sichtbare Schattenhälfte dunkel (sd), optional Deckfläche (tp)
    const solid = (K, prof, cls, cap, lit = 'fr') => {
      const all = [], dk = [];
      prof.forEach(([z, r]) => { for (let i = 0; i < 72; i++) { const a = TAU * i / 72, p = K.P(CX + r * Math.cos(a), CY + r * Math.sin(a), Z0 + z); all.push(p); if (vis(K, a) && dark(K, a)) dk.push(p); } });
      let s = `<path class="${cls} ${lit}" d="${P2(hull(all))}"/>`;
      if (dk.length > 2) s += H.round(K, CX, CY, prof.map(([z, r]) => [Z0 + z, r]));
      if (cap) { const [z, r] = prof[prof.length - 1]; s += `<path class="${cap} tp" d="${P2(ringPts(K, z, r))}"/>`; }
      return s;
    };
    // Fensterband um einen Hals: n Fenster, nur die zugewandte Seite
    const neckWins = (K, z, h, r, n, f) => {
      let w = '';
      for (let i = 0; i < n; i++) {
        const a = TAU * (i + .5) / n; if (!vis(K, a, .22)) continue;
        const d = .55 / r, q = (aa, zz) => K.P(CX + (r + .04) * Math.cos(aa), CY + (r + .04) * Math.sin(aa), Z0 + zz);
        w += `<path class="wn${vari()}" data-f="${f}" d="${P2([q(a - d, z), q(a + d, z), q(a + d, z + h), q(a - d, z + h)])}"/>`;
      }
      return wins(w);
    };
    // Fugenlinie: sichtbare Hälfte eines Rings (Klasse dt, zart)
    const arc = (K, z, r) => {
      let d = '', pen = false;
      for (let i = 0; i <= 72; i++) { const a = TAU * i / 72; if (!vis(K, a, .02)) { pen = false; continue; } const q = K.P(CX + r * Math.cos(a), CY + r * Math.sin(a), Z0 + z); d += (pen ? 'L' : 'M') + q.map(f2).join(' '); pen = true; }
      return `<path class="dt" d="${d}"/>`;
    };
    // Rippen der Brüstung (Fertigteil-Lisenen) auf der sichtbaren Hälfte
    const ribs = (K, z0, z1, r, n) => {
      let d = '';
      for (let i = 0; i < n; i++) { const a = TAU * i / n; if (!vis(K, a, .05)) continue; d += 'M' + K.P(CX + r * Math.cos(a), CY + r * Math.sin(a), Z0 + z0).map(f2).join(' ') + 'L' + K.P(CX + r * Math.cos(a), CY + r * Math.sin(a), Z0 + z1).map(f2).join(' '); }
      return `<path class="dt" d="${d}"/>`;
    };
    // rundes Logoschild (verallgemeinert: dunkle Scheibe, heller Ring, einfacher Zickzack – keine Kopie der Marke) senkrecht, Normale nach außen
    const logo = (K, a, zc, R, r) => {
      const nx = Math.cos(a), ny = Math.sin(a), t = [-Math.sin(a), Math.cos(a), 0], at = d => [CX + nx * (R + d), CY + ny * (R + d), Z0 + zc];
      let s = `<g transform="${K.plane(at(-.9), t, [0, 0, 1])}"><circle class="pl sd" r="${f2(r)}"/></g>`;
      if (vis(K, a, .08)) s += `<g transform="${K.plane(at(0), t, [0, 0, 1])}"><circle class="lant" r="${f2(r)}"/><circle fill="#14243B" r="${f2(r * .86)}"/>`
        + `<path fill="none" stroke="#E9EEF3" stroke-width=".6" stroke-linejoin="round" stroke-linecap="round" d="M-2.4 2.1L-1.2 -1.6L0 .6L1.2 -1.6L2.4 2.1"/></g>`;
      return s;
    };
    M.push({ id: 'vt', fp: [1, 1, 23, 23], draw: K => {
      let s = '';
      // Schaft (Stahlbeton, leicht verjüngt, am Fuß verbreitert)
      s += solid(K, [[0, 4.7], [3, 4.2], [14, 3.7], [66, 3.4]], 'pl');
      // Hauptdeck: Brüstung mit Rippen, dunkle verwitterte Oberseite
      s += solid(K, [[66, 11], [70.5, 11]], 'pl', 'pl sd') + ribs(K, 66.4, 70.1, 11.02, 96);
      // dunkle gewölbte Trommel über dem Deck
      // eine einzige glatte Hülle (konvex) statt gestapelter Ringe; nur zwei zarte Fugenlinien auf der sichtbaren Hälfte
      const dr = [[70.5, 7.3], [71.3, 7.95], [72.2, 8.15], [76.8, 8.15], [77.8, 7.9], [78.5, 7.5]];
      s += solid(K, dr, 'pl', 'pl', 'sd') + arc(K, 73.6, 8.15) + arc(K, 75.4, 8.15);
      // Hals 1 + Scheibe C
      s += solid(K, [[78.5, 3.4], [83.6, 3.4]], 'pl') + neckWins(K, 79.6, 2.6, 3.4, 12, 3);
      s += solid(K, [[83.6, 7.9], [84.8, 7.9]], 'pl', 'pl');
      // Hals 2 + Scheibe B
      s += solid(K, [[84.8, 3.4], [91.2, 3.4]], 'pl') + neckWins(K, 86.4, 3, 3.4, 12, 4);
      s += solid(K, [[91.2, 7.9], [92.4, 7.9]], 'pl', 'pl');
      // Hals 3 + oberste Scheibe + dunkler Sockel der Logos
      s += solid(K, [[92.4, 3.4], [99, 3.4]], 'pl') + neckWins(K, 94, 3.2, 3.4, 12, 4);
      s += solid(K, [[99, 7.9], [100.2, 7.9]], 'pl', 'pl');
      s += solid(K, [[100.2, 5.2], [101, 4.4]], 'pl', 'pl', 'sd');
      // Logos hinter dem Mast, Mast, Logos davor (Tiefe nach K.depth)
      const R = 3.8, zc = 105.6, rr = 4.1, az = [15, 135, 255].map(d => d * Math.PI / 180);
      const dm = K.depth(CX, CY), L = LOGOS ? az.map(a => ({ a, d: K.depth(CX + R * Math.cos(a), CY + R * Math.sin(a)) })) : [];
      L.filter(o => o.d < dm).forEach(o => { s += logo(K, o.a, zc, R, rr); });
      s += solid(K, [[101, .95], [112, .95]], 'pl') + solid(K, [[112, .65], [125, .65]], 'pl') + solid(K, [[125, .35], [141, .15]], 'pl') + solid(K, [[111.6, 1.3], [112.4, 1.3]], 'pl', 'pl') + solid(K, [[124.6, .9], [125.4, .9]], 'pl', 'pl');
      L.filter(o => o.d >= dm).forEach(o => { s += logo(K, o.a, zc, R, rr); });
      return s;
    } });
    return { mods: M, lc: [CX, CY], z0: 0, top: [CX, CY, Z0 + 141], label: 'VW-Tower', h: 141, len: 22, pin: [CX, CY, Z0 + 146] };
  });
})();


;/* ===== wangenheim.js ===== */
/* Wangenheimpalais (Friedrichswall 1, Laves 1829–1833; heute Wirtschaftsministerium) – Modul v2 nach Kadern Google Earth (ref/wangenheim/foto/v_01…v_10)
   Lokales System: Längsachse des Palais = x (Ost), lokal +y = Hauptfront nach Süden zum Friedrichswall (Straße), 1 Einheit ≈ 1 m.
   Maße aus dem OSM-Umriss (Relation r5162749, nur der südwestliche Teil = Palais): Hauptbau 48,7 × 19,2 m, Mittelrisalit 17,7 m breit und 1,2 m vorgezogen,
   Flügel je ≈ 15,3 m, Erker mit Kupferhaube an der Westseite (Sehne 6,7 m, Pfeil 2,4 m). Alles andere im Relationsumriss (Ostflügel, großer Block mit Hof) gehört
   zum Ministerium und ist NICHT Teil dieses Moduls.
   Nach den Kadern: heller Putz (cremeweiß), drei Fensterreihen (EG / hohes OG / 2. OG), 4 + 5 + 4 = 13 Fensterachsen an der Front, viersäuliger Portikus mit
   Balkon, davor Stufen; darüber Dreiecksgiebel mit Wappen (Querdach), Walmdach aus dunkel braungrauen Ziegeln mit Dachfenstern; Westerker mit Balkon,
   Fensterband und grüner Kupferhaube. Rück- und Westseite sind im Kartenwinkel (Blick von Südosten) verdeckt und nur schlicht gezeichnet. */
(() => {
  const Z0 = 1;
  ISO.landmark('wangenheim', H => {
    const { f2, hl, vl, winR, wins, hip, lathe } = H, M = [], add = m => (M.push(m), m);
    const X0 = 2.4, X1 = 51.1, Y1 = 19.2, YR = 20.4;              // Hauptbau x 2,4…51,1, y 0…19,2; Risalit bis y 20,4
    const HE = 13, RISE = 5.0, ZE = Z0 + HE, ZR = Z0 + HE + RISE;   // Traufe 13 m, First ≈ 18 m über Sockel
    const RX0 = 17.7, RX1 = 35.4, RC = (RX0 + RX1) / 2;             // Risalit
    const PW = 11.5, PX = RC - PW / 2, PH = 2.4;                    // Dreiecksgiebel: Breite, linke Ecke, Höhe

    // ---------- Fassadenhilfen (Wandkoordinaten: u nach rechts, v nach unten ab Oberkante) ----------
    // drei Fensterreihen: EG niedrig, OG hoch, 2. OG kleiner (z-Bereiche über dem Sockel)
    const winRows = (u, h, rows = [0, 1, 2], w = 1.5) => {
      let s = '';
      if (rows.includes(0)) s += winR(u - w / 2, h - 3.9, w, 3.0, 0);
      if (rows.includes(1)) s += winR(u - w / 2, h - 8.9, w, 3.6, 1);
      if (rows.includes(2)) s += winR(u - w / 2, h - 12.2, w, 2.3, 2);
      return s;
    };
    // waagerechte Gliederung: Sockel, zwei Gurtgesimse, Kranzgesims
    const bands = (len, h) => hl(0, len, h - .8) + hl(0, len, h - 4.7) + hl(0, len, h - 9.2) + hl(0, len, h - 12.5) + hl(0, len, h - 12.9);
    // Flügelfront: 4 Achsen je Flügel, dazwischen (u = 15,3…33,4) das Risalit, das davorsteht
    const wingFront = (len, h) => {
      let w = '';
      for (let i = 0; i < 4; i++) { w += winRows((i + .5) * 3.825, h); w += winRows(len - 15.3 + (i + .5) * 3.825, h); }
      return bands(len, h) + wins(w);
    };
    // Risalit-Front: 5 Achsen; EG: Portal in der Mitte, daneben je ein Fenster, 2 weitere an den Rändern
    const risFront = (len, h) => {
      let w = '', q = bands(len, h);
      for (let i = 0; i < 5; i++) {
        const u = (i + .5) * (len / 5);
        w += winRows(u, h, i === 2 ? [1, 2] : [0, 1, 2], 1.6);
        q += `<path class="pl fr" d="M${f2(u - 1.25)} ${f2(h - 9.1)}H${f2(u + 1.25)}L${f2(u)} ${f2(h - 9.85)}Z"/>`;   // Dreiecksverdachung über dem Hauptgeschoss-Fenster (Kader)
      }
      q += `<rect class="gl" x="${f2(len / 2 - 1.3)}" y="${f2(h - 4.1)}" width="2.6" height="3.3"/>` + vl(len / 2, h - 4.1, h - .8);
      q += vl(.45, 0, h - .8) + vl(len - .45, 0, h - .8);               // Eckpilaster
      return q + wins(w);
    };
    const endWall = (len, h) => {                                        // Ost- und Westgiebelwand, Rückseite: schlicht
      let w = '';
      const n = Math.max(2, Math.round(len / 4.2));
      for (let i = 0; i < n; i++) w += winRows((i + .5) * (len / n), h);
      return bands(len, h) + wins(w);
    };

    // ---------- Dach ----------
    const sy = y => ZE + RISE * (Y1 - y) / (Y1 / 2);                     // Höhe der Südfläche über y (Walm, Traufe y = 19,2, First y = 9,6)
    const skylight = (K, xa, xb, y1, y2) => K.face([[xa, y2, sy(y2)], [xb, y2, sy(y2)], [xb, y1, sy(y1)], [xa, y1, sy(y1)]], 'gl');
    const roof = K => {
      let s = hip(K, X0, 0, X1, Y1, ZE, ZR, 'hb');
      // Querdach über dem Risalit (gleiche Neigung): beide Flächen reichen bis zur Dachfläche des Hauptdachs
      const zg = ZE + PH, yv = Y1 - PH / (RISE / (Y1 / 2));               // Giebelfirst-Höhe; y, wo er auf das Hauptdach trifft
      s += K.face([[PX, YR, ZE], [PX, Y1, ZE], [RC, yv, zg], [RC, YR, zg]], 'hb');
      s += K.face([[RC, YR, zg], [RC, yv, zg], [PX + PW, Y1, ZE], [PX + PW, YR, ZE]], 'hb');
      // Dachfenster auf der Südfläche (Reihen in beiden Flügeln, Lage nach den Kadern)
      [9.4, 13.2, 17.0, 36.2, 40.0, 43.8].forEach(x => { s += skylight(K, x - .55, x + .55, 13.6, 14.9); });
      // Lüftungsrohr am First (Ostteil), wie im Kadern
      s += K.box(30.0, 9.15, ZR - .4, .9, .9, 1.7, 'pl');
      return s;
    };
    // Dreiecksgiebel auf der Risalitfront mit Wappenrelief (vergoldet im Foto)
    const pediment = K => K.wallVisible([PX, YR], [PX + PW, YR]) ? K.g(K.plane([PX, YR, ZE], [1, 0, 0], [0, 0, -1]),
      `<path class="pl fr" d="M0 0L${f2(PW / 2)} ${-PH}L${PW} 0Z"/><path class="dt" d="M.6 -.15L${f2(PW / 2)} ${f2(-PH + .45)}L${f2(PW - .6)} -.15"/>`
      + `<path class="dt" d="M0 0H${PW}"/><circle class="dt" cx="${f2(PW / 2)}" cy="-1.1" r=".85"/><circle class="dt" cx="${f2(PW / 2)}" cy="-1.1" r=".4"/>`) : '';

    // ======== HAUPTBAU: Flügel + Risalit + Dach + Giebel (ein Modul, damit Dach und Giebel sicher oben liegen) ========
    add({ id: 'wp', fp: [X0, 0, X1, YR], draw: K =>
      K.box(X0, 0, Z0, X1 - X0, Y1, HE, 'pl', { S: wingFront, E: endWall, N: endWall, W: endWall })
      + K.box(RX0, Y1, Z0, RX1 - RX0, YR - Y1, HE, 'pl', { S: risFront })
      + roof(K) + pediment(K) });

    // ======== PORTIKUS: vier Säulen, Gebälk, Balkon mit Geländer, Stufen ========
    add({ id: 'wpPort', fp: [21.2, YR, 31.9, 24.8], parent: 'wp', side: 'S', draw: K => {
      const x0 = 21.65, x1 = 31.45, y0 = YR, y1 = 23.6, zc = Z0 + .5, zt = Z0 + 4.4;
      let s = K.box(x0 - .5, y0, Z0, x1 - x0 + 1, y1 - y0 + 1.1, .5, 'pl');                                    // Stufe/Sockel
      for (let i = 0; i < 6; i++) s += lathe(K, x0 + .85 + i * (x1 - x0 - 1.7) / 5, y1 - .6, [[zc, .6], [zc + .35, .53], [zt - .8, .47], [zt - .3, .53], [zt, .64]], 'st fr', 2);   // sechs Säulen (Kader Google Earth, Nov. 2026; Faltblatt des Ministeriums: sechs toskanische Säulen)
      s += K.box(x0, y0, zt, x1 - x0, y1 - y0, .7, 'pl', { S: l => hl(0, l, .25) });                          // Gebälk + Balkonplatte
      const zb = zt + .7;
      s += K.wall([x0, y1 - .2], [x1, y1 - .2], zb, zb + 1.0, 'pl', l => hl(0, l, .18) + Array.from({ length: Math.floor(l / .7) }, (_, i) => vl(.35 + i * .7, .18, 1.0)).join(''));
      s += K.wall([x1, y1 - .2], [x1, y0], zb, zb + 1.0, 'pl') + K.wall([x0, y0], [x0, y1 - .2], zb, zb + 1.0, 'pl');
      return s;
    } });

    // ======== WESTERKER: gemauerter Sockel, Balkonring, Fensterband, grüne Kupferhaube ========
    add({ id: 'wpBay', fp: [0, 7.6, X0, 14.7], parent: 'wp', side: 'W', draw: K => {
      const xc = 3.54, yc = 11.15, R = 3.54, n = 6, T = 71 * Math.PI / 180;
      const ring = r => Array.from({ length: n + 1 }, (_, i) => { const t = -T + 2 * T * i / n; return [xc - r * Math.cos(t), yc + r * Math.sin(t)]; });
      const walls = (r, za, zb, mat, deco) => { const p = ring(r); let s = ''; for (let i = 0; i < n; i++) s += K.wall(p[i], p[i + 1], za, zb, mat, deco); return s; };
      const slab = (r, z, cls) => { const p = ring(r); return K.poly([...p.map(q => [q[0], q[1], z]), [X0, p[n][1], z], [X0, p[0][1], z]], cls); };
      let s = walls(R, Z0, Z0 + 4.2, 'pl', (l, h) => hl(0, l, .4) + wins(winR(l / 2 - .5, h - 3.1, 1.0, 1.9, 0)));      // Sockelgeschoss
      s += walls(R + .8, Z0 + 4.2, Z0 + 4.55, 'pl') + slab(R + .8, Z0 + 4.55, 'st tp');                              // Balkonplatte
      s += walls(R + .8, Z0 + 4.55, Z0 + 5.45, 'pl', l => hl(0, l, .15) + Array.from({ length: Math.max(1, Math.floor(l / .6)) }, (_, i) => vl(.3 + i * .6, .15, .9)).join(''));   // Geländer
      s += walls(R - .55, Z0 + 4.55, Z0 + 8.5, 'pl', (l, h) => hl(0, l, .25) + hl(0, l, h - .5) + wins(winR(l / 2 - .8, .9, 1.6, h - 1.9, 1)));      // Fensterband
      s += lathe(K, xc, yc, [[Z0 + 8.5, R - .1], [Z0 + 9.1, R - .65], [Z0 + 10.3, .9], [Z0 + 10.9, .25]], 'cu', 4, [0]);    // Kupferhaube
      return s;
    } });

    return { mods: M, lc: [27, 10], z0: 0, top: [27, 10, 19], label: 'Wangenheimpalais', h: 19, len: 52, pin: [26.8, 9.6, ZR + 4] };   // Punkt über der Mitte des Hauptbaus
  });
})();


;/* ===== waterloo.js ===== */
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


;/* ===== welfenschloss.js ===== */
/* Welfenschloss (Hauptgebäude der Leibniz Universität Hannover) – Modul v3, Fotos: ref/welfenschloss/ (Wikimedia + Kader, siehe quellen.txt, INDEX.md)
   Grundriss aus dem OSM-Umriss (relation 2743600), in die Längsachse gedreht und auf (0,0) verschoben: x = Länge (≈ Ost), y = Tiefe, Welfengarten-Front = y ≈ 91 (lokale +y).
   Aufbau: breiter Hauptbau (x 73–222, y 23–91) mit drei Innenhöfen (OSM-Löcher) und dem Lichthof (Glasdach), niedriger Westflügel, Nordost-Anbau,
   vier Ecktürme am Hauptbau (nur der vorne rechts hat einen Spitzhelm), Mittelturm vor der Südfront mit Zinnenkranz und vier Ecktürmchen, Portalvorbau (Bögen, Löwen).
   Sandstein, Zinnenkränze, flache Schieferdächer; Neugotik (Entwurf Christian Heinrich Tramm, 1857–1866). Alles selbst gezeichnet. */
(() => {
  const Z0 = 1;                                // Gelände
  ISO.landmark('welfenschloss', H => {
    const { f2, hl, vl, arch, winA, wins, lathe } = H, M = [], add = m => (M.push(m), m);
    const area = p => p.reduce((s, a, i) => { const b = p[(i + 1) % p.length]; return s + a[0] * b[1] - b[0] * a[1]; }, 0);
    const hole = p => area(p) > 0 ? p : p.slice().reverse();       // Wandnormalen zeigen in den Hof (siehe K.wall)

    // Wanddeko: y läuft von der Oberkante nach UNTEN. Alle Linien einer Wand werden zu EINEM Pfad gesammelt (leichtes SVG, wenige Knoten)
    const hD = (x0, x1, y) => `M${f2(x0)} ${f2(y)}H${f2(x1)}`, vD = (x, y0, y1) => `M${f2(x)} ${f2(y0)}V${f2(y1)}`;
    const DT = d => d ? `<path class="dt" d="${d}"/>` : '';
    const cren = len => { let d = ''; for (let u = .4; u < len - 1; u += 2.4) d += `M${f2(u)} .25h1.2v.85h-1.2Z`; return `<path class="sl" d="${d}"/>`; };
    const plinthD = (len, h, ph = 2.6) => {
      const t = h - ph, k = ph / 3; let q = hD(0, len, t) + hD(0, len, t + k) + hD(0, len, t + 2 * k);
      for (let u = .9; u < len; u += 2.1) q += vD(u, t, t + k) + vD(u + 1.05, t + k, t + 2 * k) + vD(u, t + 2 * k, h);
      return q;
    };
    const quoinsD = (len, h) => { let q = ''; for (let v = 3; v < h - 1.2; v += 2) q += `M0 ${f2(v)}h1.5M${f2(len - 1.5)} ${f2(v + 1)}h1.5`; return q; };
    // Fenster einer Wand sammeln: leuchtendes Glas einzeln (data-f / Klassen fürs Licht), Rahmen, Sprossen und Kappen je als ein gemeinsamer Pfad
    const winAcc = () => { const a = { wn: '', dt: '', mul: '' }; a.add = (x, y, w, h, f, cls = '', hoodOn = true) => {
      a.wn += `<path class="wn${cls || H.vari()}" data-f="${f}" d="${arch(x, y, w, h)}"/>`;
      a.mul += `M${f2(x + w / 2)} ${f2(y + w * .1)}V${f2(y + h)}M${f2(x)} ${f2(y + w / 2 + (h - w / 2) * .35)}H${f2(x + w)}`;
      if (hoodOn) a.dt += `${arch(x - .4, y - .4, w + .8, h + .4)}M${f2(x - .5)} ${f2(y + h + .3)}H${f2(x + w + .5)}M${f2(x + w / 2 - .35)} ${f2(y - .45)}h.7l-.15 .7h-.4Z`;
      return a; }; a.out = () => wins(a.wn) + DT(a.dt) + (a.mul ? `<path class="mul" d="${a.mul}"/>` : ''); return a; };
    const plain = (len, h) => DT(plinthD(len, h) + hD(0, len, 1.5) + quoinsD(len, h)) + cren(len);
    // Geschossfassade: Reihen Bogenfenster; step = Achsabstand
    const bays = (rows, step, ww, wh, arc) => (len, h) => {
      let d = plinthD(len, h) + hD(0, len, 1.5) + quoinsD(len, h); const A = winAcc();
      const n = Math.floor((len - 2) / step), off = (len - n * step) / 2 + step / 2;
      rows.forEach(([v, fl]) => { d += hD(0, len, v - .6); for (let i = 0; i < n; i++) A.add(off + i * step - ww / 2, v, ww, wh, fl); });
      if (arc) { const m = Math.floor((len - 2) / 2.2); for (let i = 0; i < m; i++) A.add(1.2 + i * 2.2, 1.9, 1, 1.9, 3, ' dim', false); }
      return DT(d) + cren(len) + A.out();
    };
    const roofP = (K, x0, y0, x1, y1, z) => K.poly([[x0, y0, z], [x1, y0, z], [x1, y1, z], [x0, y1, z]], 'sl tp');
    const slab = (x0, y0, x1, y1, h, deco) => K => K.box(x0, y0, Z0, x1 - x0, y1 - y0, h, 'pl', deco, false) + roofP(K, x0, y0, x1, y1, Z0 + h);

    // --- hinten: Westende, Nordost-Anbau, Westflügel (alle niedriger als der Hauptbau) ---
    add({ id: 'wsStrip', fp: [0, 0, 12, 36], draw: slab(0, 0, 12, 36, 12, { S: plain, E: plain }) });
    add({ id: 'wsNE', fp: [182, 0, 240, 23], draw: K => {
      const hp = hole([[188, 10], [188, 21], [203, 21], [203, 10]]);
      let s = K.poly(hp.map(p => [p[0], p[1], Z0]), 'court');
      hp.forEach((p, i) => { const q = hp[(i + 1) % 4]; s += K.wall([p[0], p[1]], [q[0], q[1]], Z0, Z0 + 15, 'pl', plain); });
      s += K.box(182, 0, Z0, 58, 23, 15, 'pl', { S: bays([[3, 1]], 5, 1.9, 4), E: plain }, false);
      return s + `<path class="sl tp" fill-rule="evenodd" d="${K.path([[182, 0, Z0 + 15], [240, 0, Z0 + 15], [240, 23, Z0 + 15], [182, 23, Z0 + 15]])}Z${K.path(hp.slice().reverse().map(p => [p[0], p[1], Z0 + 15]))}Z"/>`;
    } });
    add({ id: 'wsW', fp: [12, 23, 73, 38], draw: slab(12, 23, 73, 38, 14, { S: bays([[2.8, 1], [7.2, 0]], 4.6, 1.8, 3.4), E: plain }) });

    // --- Hauptbau: drei Höfe (OSM-Löcher) und Lichthof mit Glasdach ---
    const HO = [
      [[178.5, 38.1], [178.8, 60.9], [184.0, 60.9], [184.0, 59.9], [190.9, 59.8], [191.1, 67.7], [184.2, 67.8], [184.1, 66.9], [178.9, 66.9], [179.0, 72.6], [179.1, 79.2], [182.6, 79.2], [182.6, 78.3], [187.8, 78.2], [187.7, 74.7], [190.1, 71.8], [193.7, 71.7], [196.2, 74.5], [196.2, 78.1], [205.5, 77.9], [205.4, 72.2], [203.5, 72.3], [203.2, 51.2], [206.0, 51.1], [205.9, 41.9], [205.8, 37.7], [188.6, 38.0]],
      [[90.3, 38.9], [90.6, 59.3], [108.8, 59.0], [116.0, 58.9], [115.7, 41.4], [115.7, 39.0], [104.8, 39.0], [104.7, 45.0], [96.2, 45.0], [96.2, 38.9]],
      [[90.7, 71.5], [90.8, 80.5], [94.5, 80.5], [94.5, 78.7], [96.4, 77.3], [100.3, 77.3], [101.6, 78.6], [101.7, 80.3], [108.9, 80.2], [116.2, 80.1], [116.2, 75.2], [110.0, 75.3], [110.0, 71.2], [108.9, 71.2]],
    ].map(hole);
    const ZW = 11, ZC = 20;                    // Höhe der Seitenflügel / des Mittelbaus über Z0
    const GI = [126, 36, 169, 64], ZG = Z0 + ZC + 1.5, ZR = Z0 + ZC + 7.5;   // Lichthof-Öffnung, Glasdach, Rand des Ringdaches
    const wingDeco = { S: bays([[2.8, 1], [7.2, 0]], 4.8, 1.9, 3.4), E: bays([[3, 1]], 6, 1.9, 3.4) };
    const wing = (x0, x1, hs) => K => {
      let s = '';
      hs.forEach(h => {
        s += K.poly(h.map(p => [p[0], p[1], Z0]), 'court');
        h.forEach((p, i) => { const q = h[(i + 1) % h.length]; s += K.wall([p[0], p[1]], [q[0], q[1]], Z0, Z0 + ZW, 'pl', plain); });
      });
      s += K.box(x0, 23, Z0, x1 - x0, 68, ZW, 'pl', wingDeco, false);
      const ring = (pp, z) => K.path(pp.map(a => [a[0], a[1], z])) + 'Z';
      return s + `<path class="sl tp" fill-rule="evenodd" d="${ring([[x0, 23], [x1, 23], [x1, 91], [x0, 91]], Z0 + ZW)}${hs.map(h => ring(h.slice().reverse(), Z0 + ZW)).join('')}"/>`
        + `<path class="dt sl-d" d="${K.path([[x0 + 2, 30, Z0 + ZW], [x1 - 2, 30, Z0 + ZW]])}${K.path([[x0 + 2, 85, Z0 + ZW], [x1 - 2, 85, Z0 + ZW]])}"/>`;
    };
    add({ id: 'wsWL', fp: [73, 23, 116, 91], draw: wing(73, 116, [HO[1], HO[2]]) });
    // Mittelbau: hohe Fassade, Ringdach um den Lichthof (Glasdach, Backsteinschacht)
    add({ id: 'wsMid', fp: [116, 23, 179, 91], draw: K => {
      const [gx0, gy0, gx1, gy1] = GI, zt = Z0 + ZC;
      let s = K.poly([[gx0, gy0, ZG], [gx1, gy0, ZG], [gx1, gy1, ZG], [gx0, gy1, ZG]], 'glb tp');
      const nb = Math.round((gx1 - gx0) / 4), ym = (gy0 + gy1) / 2;
      s += K.face([[gx0, gy1, ZG], [gx1, gy1, ZG], [gx1, ym, ZG + 3.5], [gx0, ym, ZG + 3.5]], 'gl', Array.from({ length: nb - 1 }, (_, k) => `<path class="dt" d="${K.path([[gx0 + (k + 1) * (gx1 - gx0) / nb, gy1, ZG], [gx0 + (k + 1) * (gx1 - gx0) / nb, ym, ZG + 3.5]])}"/>`).join(''));
      s += K.face([[gx0, gy0, ZG], [gx1, gy0, ZG], [gx1, ym, ZG + 3.5], [gx0, ym, ZG + 3.5]], 'gl');
      const bw = (A, B) => K.wall(A, B, ZG, ZR, 'bk', (l, h) => { const W2 = winAcc(); for (let k = 0; k < Math.floor(l / 4.5); k++) W2.add(1.5 + k * 4.5, .6, 1.5, h - 1.2, 2, '', false); return DT(hD(0, l, h * .5)) + W2.out(); });
      s += bw([gx0, gy0], [gx1, gy0]); // Nordwand des Schachtes (nach Süden gerichtet)
      s += K.wall([gx0, gy1], [gx0, gy0], ZG, ZR, 'bk', plain);
      // Ringdach: vier flache Schrägen vom Rand (Traufe) zum Schachtrand
      const o = [[116, 23], [179, 23], [179, 91], [116, 91]], inn = [[gx0, gy0], [gx1, gy0], [gx1, gy1], [gx0, gy1]];
      const seam = (p, q) => `<path class="dt sl-d" d="${K.path([p, q])}"/>`;
      for (let i = 0; i < 4; i++) { const j = (i + 1) % 4, P = [[...o[i], zt], [...o[j], zt], [...inn[j], ZR], [...inn[i], ZR]]; const m = (u, v, t) => u.map((c, k) => c + (v[k] - c) * t); s += K.face(P, 'sl', seam(m(P[0], P[3], .5), m(P[1], P[2], .5))); }
      s += K.box(116, 23, Z0, 63, 68, ZC, 'pl', { S: bays([[5.2, 2], [10.6, 1], [15.8, 0]], 4.8, 1.9, 3.6, true), E: bays([[5.2, 1], [10.6, 0]], 6, 1.9, 3.6, true) }, false);
      return s;
    } });
    add({ id: 'wsWR', fp: [179, 23, 222, 91], draw: wing(179, 222, [HO[0]]) });

    // --- vier Ecktürme am Mittelbau (nur der rechts in der Mitte mit Spitzhelm) ---
    const tow = (id, x, y, pointed) => add({ id, fp: [x, y, x + 10, y + 10], above: 'wsMid', draw: K => {
      const f = (len, h) => { const A = winAcc().add(len / 2 - .9, 4, 1.8, 6.5, 1).add(len / 2 - .9, h * .5 + 2.4, 1.8, 5, 2); return DT(hD(0, len, 1) + hD(0, len, h * .5) + quoinsD(len, h)) + cren(len) + A.out(); };
      const hh = pointed ? 11 : 13, z0 = Z0 + ZC;
      let s = K.box(x, y, z0, 10, 10, hh, 'pl', { S: f, E: f, N: f, W: f });
      const z = z0 + hh;
      s += K.box(x - .5, y - .5, z, 11, 11, 1.6, 'pl', { S: l => cren(l), E: l => cren(l) }, !pointed);
      if (pointed) s += lathe(K, x + 5, y + 5, [[z + 1.6, 7.4], [z + 5, 6], [z + 11, 2.2], [z + 16, .5], [z + 20, .12]], 'sl', 8);
      return s;
    } });
    tow('wsTBL', 117, 23, false); tow('wsTML', 117, 50, false); tow('wsTBR', 168, 23, false); tow('wsTMR', 168, 50, true);

    // --- Portalvorbau mit drei Bögen und zwei Löwen, Mittelturm darüber ---
    add({ id: 'wsPortal', fp: [136, 91, 160, 95], above: 'wsMid', draw: K => {
      const f = (len, h) => {
        let d = hD(0, len, 1.5) + hD(0, len, .2); const A = winAcc();
        [4, 12, 20].forEach(u => A.add(u - 2, 2.8, 4, h - 2.8, 0, ' dim'));
        for (let u = .6; u < len; u += .8) d += `M${f2(u)} .2v1.3`;
        return DT(d) + A.out();
      };
      let s = K.box(136, 91, Z0, 24, 3.6, 8.6, 'pl', { S: f, E: plain, W: plain });
      [[139.4, 96], [156.6, 96]].forEach(([x, y]) => { s += K.box(x - 1.3, y - .6, Z0, 2.6, 2.4, 1.8, 'pl') + K.box(x - .9, y - .2, Z0 + 1.8, 1.8, 1.6, 1.1, 'pl') + K.box(x - .5, y + .6, Z0 + 2.4, .9, .8, .9, 'pl'); });
      return s;
    } });
    add({ id: 'wsTower', fp: [142, 80, 154, 92], above: 'wsPortal', draw: K => {
      const f = (len, h) => {
        const A = winAcc().add(len / 2 - .9, 17, 1.8, 3.4, 1).add(len / 2 - 2.6, 2.4, 1.7, 6.2, 3).add(len / 2 + .9, 2.4, 1.7, 6.2, 3).add(len / 2 - .9, 11, 1.8, 3.6, 2);
        return DT(hD(0, len, .5) + hD(0, len, 9.4) + hD(0, len, 15.8) + quoinsD(len, h)) + cren(len) + A.out();
      };
      let s = K.box(142, 80, Z0 + ZC, 12, 12, 18, 'pl', { S: f, E: f, W: f, N: f });
      const z = Z0 + ZC + 18;
      s += K.box(141.4, 79.4, z, 13.2, 13.2, 1.8, 'pl', { S: l => cren(l) + DT(hD(0, l, .3)), E: l => cren(l) + DT(hD(0, l, .3)) });
      [[141.4, 79.4], [152.8, 79.4], [141.4, 90.8], [152.8, 90.8]].forEach(([x, y]) => { s += K.box(x, y, z + 1.8, 1.8, 1.8, 2.4, 'pl') + lathe(K, x + .9, y + .9, [[z + 4.2, 1.1], [z + 5.8, .3]], 'sl', 4); });
      return s;
    } });

    // --- Bäume im Welfengarten ---
    const tree = (x, y, r) => add({ id: 'tree' + x, fp: [x - r, y - r, x + r, y + r], draw: K => {
      const c = K.P(x, y, Z0 + r * 2.1), t = K.P(x, y, Z0);
      return `<path class="dt" d="M${f2(t[0])} ${f2(t[1])}L${f2(c[0])} ${f2(c[1] + r)}"/><ellipse class="tree" cx="${f2(c[0])}" cy="${f2(c[1])}" rx="${f2(r * 1.2)}" ry="${f2(r * 1.05)}"/>`;
    } });
    [[40, 99, 3.4], [112, 99, 3.2], [190, 99, 3.4]].forEach(([x, y, r]) => tree(x, y, r));

    // pin: über der Mitte des Hauptbaus (Lichthof), knapp über den Ecktürmen – nicht über dem Westende
    return { mods: M, lc: [120, 47], z0: 0, top: [148, 86, 44], pin: [146, 56, Z0 + ZC + 20], label: 'Welfenschloss', h: 44, len: 240 };
  });
})();

