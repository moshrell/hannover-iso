// Google Earth selbst abfliegen (Referenz zum Zeichnen, nur zum Ansehen): node tools/ge-shot.mjs name:lat,lon,Abstand_m,Blickrichtung,Neigung …
// Beispiel: node tools/ge-shot.mjs kreuz:52.37339,9.73262,190,331,54  → /tmp/ge/kreuz.jpg (≈ 50 s je Bild; nichts Schweres parallel laufen lassen). Kartenblick = 331°, 54°.
import { chromium } from 'playwright';
import { mkdirSync } from 'node:fs';
mkdirSync('/tmp/ge', { recursive: true });
const px = process.env.HTTPS_PROXY || process.env.https_proxy;
for (const a of process.argv.slice(2)) {
  const [n, r] = a.split(':'), [la, lo, d, h, t] = r.split(',');
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', proxy: px ? { server: px } : undefined, args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
  try {
    const p = await (await b.newContext({ viewport: { width: 1000, height: 700 }, locale: 'de-DE' })).newPage();
    await p.goto(`https://earth.google.com/web/@${la},${lo},78a,${d}d,35y,${h}h,${t}t,0r`, { timeout: 60000 });
    await p.waitForTimeout(30000); await p.keyboard.press('Escape');
    let last = '', i = 0;
    for (; i < 12; i++) { await p.waitForTimeout(9000); const s = (await p.screenshot({ type: 'png', clip: { x: 0, y: 260, width: 990, height: 410 }, timeout: 60000 })).toString('base64'); if (s === last && s.length > 500000) break; last = s; }
    await p.screenshot({ path: `/tmp/ge/${n}.jpg`, type: 'jpeg', quality: 86, timeout: 60000 }); console.log(n, i);
  } catch (e) { console.log(n, e.message.slice(0, 100)); }
  await b.close();
}
