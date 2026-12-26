// Alt gegen neu nach dem Backen: node blender/pruef/vergleich.mjs <Port alt> <Port neu> <Bild.jpg> <name…>; 16 Ansichten je Gebäude, meldet Flecken, die deutlich dunkler oder heller geworden sind (schwarze oder fehlende Wände). Ports: http.server in einem Ordner mit drei.html, dreid.js, tex_*, pakete/
import { createRequire } from 'module'; import { writeFileSync } from 'fs'; import { execFileSync } from 'child_process'; const r = createRequire(new URL('../../tools/x.mjs', import.meta.url)); const { chromium } = r('playwright');
const [, , a, n, bild, ...N] = process.argv; const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
let K0; for (const g of N) for (const [q, po] of [['a', a], ['n', n]]) {
  const p = await b.newPage({ viewport: { width: 520, height: 420 } }); p.on('pageerror', e => console.log('ERR', g, e.message)); await p.goto(`http://127.0.0.1:${po}/drei.html?n=${g}&a=1`); await p.waitForFunction(() => document.title === 'fertig', null, { timeout: 200000 });
  if (q === 'a') K0 = await p.evaluate(() => ({ ...d.k, t: [...d.k.t] })); const L = await p.evaluate(k0 => { d.stop(); d.o.fest = 1; const R = []; for (const [z, pi] of [[.62, .16], [.8, .5]]) for (let i = 0; i < 8; i++) { d.k.yaw = d.z.yaw = i * Math.PI / 4 + .3; d.k.pit = d.z.pit = pi; d.k.d = d.z.d = k0.d * z; d.k.t = [...k0.t]; d.z.t = [...k0.t]; d.dreh = 0; d.v = [0, 0]; d.an = true; d.alt = 0; d.bild(16); d.an = false; cancelAnimationFrame(d.raf); d.raf = 0; R.push(d.cv.toDataURL('image/png')); } return R; }, K0);
  L.forEach((u, i) => writeFileSync(`/tmp/vg_${g}_${q}_${i}.png`, Buffer.from(u.split(',')[1], 'base64'))); await p.close(); }
await b.close(); execFileSync('python3', ['-c', `
import cv2,numpy as np,sys
T=[]
for g in sys.argv[2:]:
    S=[]
    for i in range(16):
        a,n=[cv2.imread(f'/tmp/vg_{g}_{q}_{i}.png') for q in 'an']; f=lambda x:cv2.GaussianBlur(x.astype(np.float32).mean(2),(0,0),2.5); D=abs(f(a)-f(n)); S.append((float(D.max()),i,int((D>18).sum()),a,n,D))
    S.sort(key=lambda t:-t[0]); print(g,'max',[(round(s[0]),'Ansicht',s[1],'Punkte',s[2]) for s in S[:4]])
    for s in S[:2]: m=s[4].copy(); m[s[5]>18]=(0,0,255); T.append(np.hstack([s[3],s[4],m]))
cv2.imwrite(sys.argv[1],np.vstack(T))`, bild, ...N], { stdio: 'inherit' });
