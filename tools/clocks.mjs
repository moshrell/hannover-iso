// Nur die Lage der Turmuhren neu berechnen (tiles/meta.json und meta.js), ohne Kacheln zu rendern: node tools/clocks.mjs
import { chromium } from 'playwright';
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path'; import { fileURLToPath } from 'node:url';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {}), p = await b.newPage({ viewport: { width: 1024, height: 1024 } });
p.on('console', m => /^Uhr/.test(m.text()) && console.log(m.text()));
await p.goto('file://' + path.join(root, 'tools/render.html')); await p.waitForFunction(() => window.SCENE && SCENE.ready, null, { timeout: 120000 });
const f = path.join(root, 'tiles/meta.json'), m = JSON.parse(readFileSync(f, 'utf8')); m.clocks = await p.evaluate(() => SCENE.clocks()); await b.close();
writeFileSync(f, JSON.stringify(m)); writeFileSync(path.join(root, 'tiles/meta.js'), 'window.TILES=' + JSON.stringify(m) + ';\n');
console.log('Uhren', m.clocks.length, [...new Set(m.clocks.map(c => c.n))].join(' '));
