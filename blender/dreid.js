/* Drei: ein Gebäude in echtem 3D (WebGL2, ohne Bibliothek). Licht kommt fertig berechnet aus Blender (koerper.py), hier nur Material, Fenster mit Räumen dahinter, Glanz, Lichthof.
   const d = new Drei(canvas, { tex: [urlFarbe, urlNormale] }); await d.lade(kopf, bytes); d.licht(0…1); d.start(); d.stop(); */
class Drei {
  constructor(cv, o) {
    this.cv = cv; this.o = o; const gl = this.gl = cv.getContext('webgl2', { antialias: false, alpha: false, powerPreference: 'high-performance' }); if (!gl) throw new Error('WebGL2 fehlt');
    this.k = { yaw: -.8, pit: .42, d: 100, t: [0, 0, 10] }; this.z = { ...this.k, t: [0, 0, 10] }; this.abend = 1; this.ziel = 1; this.dreh = 0; this.v = [0, 0]; this.raf = 0; this.zeiger = new Map(); this.alt = 0;
    this.bau(); this.griffe(); this.tex = this.texturen();
    cv.addEventListener('webglcontextlost', e => { e.preventDefault(); this.weg = true; });
  }
  bau() {
    const gl = this.gl, P = (v, f) => { const p = gl.createProgram(); [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]].forEach(([t, s]) => { const h = gl.createShader(t); gl.shaderSource(h, '#version 300 es\nprecision highp float;precision highp int;\n' + s); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) throw new Error('Shader: ' + gl.getShaderInfoLog(h)); gl.attachShader(p, h); }); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p)); const u = {}; for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) { const a = gl.getActiveUniform(p, i).name.replace('[0]', ''); u[a] = gl.getUniformLocation(p, a); } return { p, u }; };
    this.haupt = P(`layout(location=0) in vec3 aP;layout(location=1) in vec3 aN;layout(location=2) in vec2 aU;layout(location=3) in vec3 aE;layout(location=4) in vec3 aD;layout(location=5) in vec3 aM;
uniform mat4 uV;uniform vec3 uLo;uniform float uSk,uA,uMax;uniform vec4 uC[40],uQ[40];uniform float uRg[40];uniform float uNa;
out vec3 vP,vN,vE;out vec2 vU;flat out vec4 fC,fQ;flat out vec2 fL;flat out int fI;
void main(){vP=uLo+aP*uSk;vN=aN;vU=aU;vec3 e=mix(aD*aD,aE*aE,uA)*uMax;vE=e;int i=int(aM.x*255.+.5);fI=i;fC=uC[i];fQ=uQ[i];fL=aM.yz;gl_Position=uV*vec4(vP,1.);gl_Position.z-=uRg[i]*uNa*6e-6*gl_Position.w;}`,
`in vec3 vP,vN,vE;in vec2 vU;flat in vec4 fC,fQ;flat in vec2 fL;flat in int fI;out vec4 o;
uniform vec3 uAuge,uB,uBg;uniform float uA,uPhi,uExp,uSat;uniform int uFe,uKi,uBo,uFA;uniform highp sampler2DArray uT,uM;uniform float uMs[16];
float h1(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
vec3 himmel(vec3 r){float z=r.z;vec3 n=mix(vec3(.030,.034,.050),vec3(.010,.020,.052),smoothstep(-.05,.6,z));n+=vec3(.16,.085,.035)*exp(-abs(z-.02)*7.)*.55;return z<-.02?mix(n,vec3(.03,.024,.02),smoothstep(-.02,-.2,z)):n;}
vec3 ton(vec3 c){c*=uExp;c=max(c-.0015,0.);mat3 a=mat3(.8566,.1373,.1119,.0951,.7612,.0768,.0483,.1014,.8113);c=a*c;c=clamp((log2(max(c,1e-6))+12.47393)/(4.026069+12.47393),0.,1.);vec3 x2=c*c,x4=x2*x2;c=15.5*x4*x2-40.14*x4*c+31.96*x4-6.868*x2*c+.4298*x2+.1191*c-.00232;float l=dot(c,vec3(.2126,.7152,.0722));c=pow(max(c,0.),vec3(1.22));c=l+(c-l)*uSat;return clamp(c,0.,1.);}
void main(){
 vec3 N=normalize(vN),V=normalize(uAuge-vP);if(dot(N,V)<0.)N=-N;float hl=length(N.xy);vec3 T=hl>.05?normalize(vec3(-N.y,N.x,0.)):vec3(cos(uPhi),-sin(uPhi),0.),B=hl>.05?normalize(vec3(0.,0.,1.)-N*N.z):cross(N,T);
 vec3 E=vE,al=fC.rgb,c,Np=N;float ro=fC.a,me=fQ.z,gw=0.;int L=int(fQ.x+.5);
 if(fI==uFe){                                   // Fenster: Glas, dahinter ein Raum
  vec3 d=-V;float an=fL.x*2.;float zu=fL.y;vec3 k=vec3(dot(d,T),dot(d,B),dot(d,-N));k.z=max(k.z,.08);
  vec2 w=vec2(dot(vP,T),dot(vP,vec3(0.,0.,1.)));vec3 R=uKi>0?vec3(7.,9.,6.):vec3(3.3,3.4,3.6);
  vec2 ce=floor(w/R.xy);vec2 f=(w/R.xy-ce)*2.-1.;vec3 ro_=vec3(f,-1.),rd=k/(R*.5);vec3 iv=1./rd;vec3 tt=abs(iv)-ro_*iv;float t=min(min(tt.x,tt.y),tt.z);vec3 q=ro_+rd*t;
  float h=h1(ce+floor(vec2(uB.z)));vec3 wand=mix(vec3(.75,.62,.45),vec3(.62,.60,.55),h);if(tt.y<tt.x&&tt.y<tt.z)wand=q.y>0.?vec3(.85,.8,.7):vec3(.30,.20,.12);
  float li=.55/(.35+dot(q-vec3(0.,.8,.1),q-vec3(0.,.8,.1)));if(tt.z<tt.x&&tt.z<tt.y){vec2 g=fract(q.xy*vec2(1.5,1.)+h*7.)-.5;if(abs(g.x)<.22&&abs(g.y)<.26&&h>.35)wand*=vec3(.45,.4,.42);}
  vec3 tint=mix(vec3(1.,.36,.10),vec3(1.,.60,.27),smoothstep(0.,1.,zu));float wach=step(zu,.07)*.6;float s=an*max(uA,wach)*(.65+.6*zu);
  vec3 ra=wand*tint*li*s*1.7;
  if(uKi==2){vec2 zl=floor(vec2(w.x*2.2,vP.z*1.25));ra=tint*s*(.55+.25*h1(zl))*(.6+.4*li);}else if(uKi==1){vec2 g=vU*1.;vec2 bl=abs(fract(vec2(vP.z*1.4+w.x*1.4,vP.z*1.4-w.x*1.4))-.5);float blei=smoothstep(.47,.5,max(bl.x,bl.y));vec2 zl=floor(vec2(vP.z*1.4+w.x*1.4,vP.z*1.4-w.x*1.4));float hh=h1(zl);vec3 gc=hh<.07?vec3(.62,.05,.02):hh<.14?vec3(.05,.13,.62):hh<.19?vec3(.05,.34,.10):mix(vec3(1.,.55,.2),vec3(1.,.74,.42),fract(hh*17.));ra=gc*s*(.62+.5*hh)*(.55+.45*li)*1.25;ra*=1.-blei*.85;}
  else{float vo=smoothstep(.62,.95,abs(vU.x*2.-1.));if(h1(ce+3.7)>.45)ra*=1.-vo*.55;}
  float F=.04+.96*pow(1.-max(dot(N,V),0.),5.);vec3 r=reflect(-V,normalize(N+vec3(0.,0.,(h1(ce*1.7)-.5)*.03)));ra*=2.4;float mx=max(ra.r,max(ra.g,ra.b))+1e-4;ra*=(1.-exp(-mx*1.7))/mx*.60;c=ra*(1.-F)+himmel(r)*(F*1.6+.10)+E*.02;gw=clamp(dot(ra,vec3(.4))*.9,0.,1.);
 }else{
  if(L>0){vec2 uv=vU/fQ.y;vec4 t=texture(uT,vec3(uv,float(L)));vec3 n=texture(uM,vec3(uv,float(L))).xyz;al*=t.rgb*2.;vec2 g=n.xy*2.-1.;Np=normalize(N+(T*g.x+B*g.y)*1.15);ro=mix(ro,n.z,.55);float gr=h1(floor(vP.xy*.13)+floor(vP.z*.13));}
  float fl=texture(uT,vec3(vP.xy*.021+vP.z*.017,6.)).g*2.;al*=mix(1.,fl,.55);                      // große Flecken gegen Gleichförmigkeit
  float wa=smoothstep(.35,.05,abs(N.z));vec3 Da=normalize(N*.55+vec3(0.,0.,-.85*wa+.6*(1.-wa))),Dn=normalize(N*.4+vec3(.25,-.2,.9));vec3 dN=Np-N;float mo=1.+dot(dN,mix(Dn,Da,uA*wa))*1.7;mo=clamp(mo,.25,2.1);
  c=al*E*mo;vec3 r=reflect(-V,Np);float F=pow(1.-max(dot(Np,V),0.),5.);float gz=(1.-ro)*(1.-ro);
  c+=himmel(r)*mix(vec3((.03+.5*F)*gz*1.5),al*3.*(1.-ro*.7),me)*(.4+min(dot(E,vec3(.6)),1.));
  float hi=pow(max(dot(r,Da),0.),mix(6.,60.,gz))*gz;c+=E*hi*mix(vec3(.12),al*2.,me);
  if(fI<40&&fQ.w>0.){float dau=fQ.w>13.||fQ.w==0.?1.:uA;c+=fC.rgb*min(fQ.w,5.)*max(dau,.0)*.8;gw=.8*dau;}
 }
 if(fI==uBo){float q=length(vP.xy-uB.xy)/uB.z;c*=.8;float a=smoothstep(1.,.62,q);vec3 t=ton(c);o=vec4(mix(uBg,t,a),0.);return;}
 o=vec4(ton(c),gw);}`);
    this.nach = P(`out vec2 u;void main(){u=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(u*2.-1.,0.,1.);}`, `in vec2 u;out vec4 o;uniform sampler2D a,b,c;uniform int m;uniform vec2 s;uniform vec3 uBg;
void main(){if(m==0){vec4 t=vec4(0.);for(int i=0;i<4;i++){vec2 d=vec2(i&1,i>>1)*2.-1.;vec4 q=texture(a,u+d*s);t+=vec4(q.rgb*(q.a+smoothstep(.72,1.,max(q.r,q.g))*.5),1.);}o=vec4(t.rgb/4.,1.);}
 else if(m==1){vec4 t=texture(a,u)*.227;t+=(texture(a,u+s*1.385)+texture(a,u-s*1.385))*.316;t+=(texture(a,u+s*3.231)+texture(a,u-s*3.231))*.0703;o=t;}
 else{vec3 x=texture(a,u).rgb,g=texture(b,u).rgb*.42+texture(c,u).rgb*.55;x=1.-(1.-x)*(1.-min(g,1.)*.8);vec2 q=u-.5;x*=1.-dot(q,q)*.35;float n=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453);o=vec4(x+(n-.5)/255.,1.);}}`);
    this.uz = P(`layout(location=0) in vec3 aP;uniform mat4 uV;uniform float uNa;void main(){gl_Position=uV*vec4(aP,1.);gl_Position.z-=.00012*uNa*gl_Position.w;}`, `out vec4 o;uniform vec3 uF;void main(){o=vec4(uF,0.);}`);
    this.leer = gl.createVertexArray();
  }
  async texturen() {
    const gl = this.gl, A = await Promise.all(this.o.tex.map(async u => createImageBitmap(await (await fetch(u)).blob(), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' })));
    this.T = A.map((im, i) => { const w = im.width, n = im.height / w, t = gl.createTexture(), cv = new OffscreenCanvas(w, w), x = cv.getContext('2d', { willReadFrequently: true }); gl.bindTexture(gl.TEXTURE_2D_ARRAY, t); gl.texStorage3D(gl.TEXTURE_2D_ARRAY, Math.log2(w) + 1, i ? gl.RGBA8 : gl.SRGB8_ALPHA8, w, w, n);
      for (let l = 0; l < n; l++) { x.drawImage(im, 0, -l * w); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true); gl.texSubImage3D(gl.TEXTURE_2D_ARRAY, 0, 0, 0, l, w, w, 1, gl.RGBA, gl.UNSIGNED_BYTE, cv); } gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); im.close();
      gl.generateMipmap(gl.TEXTURE_2D_ARRAY); gl.texParameteri(gl.TEXTURE_2D_ARRAY, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); const e = gl.getExtension('EXT_texture_filter_anisotropic'); if (e) gl.texParameterf(gl.TEXTURE_2D_ARRAY, e.TEXTURE_MAX_ANISOTROPY_EXT, 8); return t; });
  }
  async lade(kopf, buf) {
    await this.tex; const q_ = kopf.sperre, sp = q_ && { ...q_, F: new Uint8Array(await new Response(new Blob([Uint8Array.from(atob(q_.b), c => c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()) }; const gl = this.gl, n = kopf.n; if (this.m) { this.m.b.forEach(b => gl.deleteBuffer(b)); gl.deleteVertexArray(this.m.v); if (this.m.uv) gl.deleteVertexArray(this.m.uv); }
    const v = gl.createVertexArray(), bs = []; gl.bindVertexArray(v); let o = 0; const at = (i, typ, g, k, bytes) => { const b = gl.createBuffer(); bs.push(b); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Uint8Array(buf, o, n * bytes), gl.STATIC_DRAW); o += n * bytes; gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, k, typ, g, 0, 0); };
    at(0, gl.UNSIGNED_SHORT, true, 3, 6); at(1, gl.BYTE, true, 3, 3); at(2, gl.HALF_FLOAT, false, 2, 4); at(3, gl.UNSIGNED_BYTE, true, 3, 3); at(4, gl.UNSIGNED_BYTE, true, 3, 3); at(5, gl.UNSIGNED_BYTE, true, 3, 3);
    const ib = gl.createBuffer(); bs.push(ib); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint8Array(buf, o, kopf.i * 4), gl.STATIC_DRAW); gl.bindVertexArray(null);
    this.m = { v, sp, b: bs, k: kopf, i: kopf.i, P: new Uint16Array(buf, 0, n * 3), M: new Uint8Array(buf, n * 19, n * 3), I: new Uint32Array(buf.slice(o, o + kopf.i * 4)) }; const C = new Float32Array(160), Q = new Float32Array(160); kopf.mats.forEach((m, i) => { C.set([...m[1], m[2]], i * 4); Q.set([m[5], m[6], m[3], m[4]], i * 4); });
    // fester Vorrang bei Flächen in derselben Ebene (sonst flimmern sie): Boden unter Stein unter Pflaster und Dach
    const rang = m => m === 'boden' ? 0 : /^z[wr]k$/.test(m) ? 4 : /^(st|sg|sb|hs|sd|dq|bk|be|pl|pls|plg|rz|gb|kl)/.test(m) ? 1 : /^(pave|ter|rasen|dh|blei|rf|oc|kc|sf)/.test(m) ? 3 : 2, Rg = new Float32Array(40); kopf.mats.map((m, i) => [rang(m[0]), i]).sort((a, b) => a[0] - b[0] || a[1] - b[1]).forEach(([, i], j) => { Rg[i] = j / Math.max(1, kopf.mats.length - 1) * 12; });
    Object.assign(this.m, { Rg, C, Q, fe: kopf.mats.findIndex(m => m[0] === 'wn'), bo: kopf.mats.findIndex(m => m[0] === 'boden') }); this.min = -1; this.heim(true);
  }
  heim(sofort) {             // Ausschnitt aus den echten Punkten: beim ersten Blick formatfüllend, beim Drehen bleibt fast alles im Bild
    this.sicher = null;
    const m = this.m, k = m.k, W = this.cv.clientWidth || 1, H = this.cv.clientHeight || 1, p = .34, tv = Math.tan(.26) * .92, th = tv * W / H, y0 = k.blick ?? -.8, bo = m.bo, S = [], q = k.sk / 65535; this.R = k.r;
    for (let i = 0, st = Math.max(1, Math.floor(k.n / 900)); i < k.n; i += st) if (m.M[i * 3] !== bo) { const v = [0, 1, 2].map(a => k.lo[a] + m.P[i * 3 + a] * q); if (!k.rahmen || Math.hypot(v[0] - k.rahmen[0], v[1] - k.rahmen[1]) < k.rahmen[3]) S.push(v); }
    const pass = (a, c) => { let d = 0, l = 1e9, r = -1e9, u0 = 1e9, u1 = -1e9; for (const v of S) { const x = v[0] - c[0], y = v[1] - c[1], z = v[2] - c[2], h = -Math.sin(a) * x + Math.cos(a) * y, f = Math.cos(a) * x + Math.sin(a) * y, u = z * Math.cos(p) - f * Math.sin(p), t = f * Math.cos(p) + z * Math.sin(p); d = Math.max(d, t + Math.abs(h) / th, t + Math.abs(u) / tv); l = Math.min(l, h); r = Math.max(r, h); u0 = Math.min(u0, u); u1 = Math.max(u1, u); } return [d, (l + r) / 2, (u0 + u1) / 2]; };
    const c = (k.rahmen || k.mitte).slice(0, 3); for (let i = 0; i < 2; i++) c[2] += pass(y0, c)[2] / Math.cos(p) * .9; const d0 = pass(y0, c)[0]; let dm = 0; for (let a = 0; a < 6.3; a += .35) dm = Math.max(dm, pass(a, c)[0]); const d = d0 * .7 + dm * .3; c[2] = Math.max(.5, c[2]);
    Object.assign(this.z, { pit: p, d, yaw: y0, t: c }); this.d0 = d; this.t0 = [...c]; this.dreh = matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 1; if (sofort) { Object.assign(this.k, this.z, { t: [...c] }); } this.wach();
  }
  licht(a) { this.ziel = a; this.wach(); }
  start() { this.an = true; this.wach(); } stop() { this.an = false; cancelAnimationFrame(this.raf); this.raf = 0; }
  wach() { if (this.an && !this.raf && !this.weg) this.raf = requestAnimationFrame(t => { this.raf = 0; this.bild(t); }); }
  griffe() {
    const c = this.cv, Z = this.zeiger; c.style.touchAction = 'none'; let tipp = 0, tx = 0, ty = 0, weit = 0, rest = null;
    c.addEventListener('pointerdown', e => { c.setPointerCapture(e.pointerId); Z.set(e.pointerId, [e.clientX, e.clientY]); this.dreh = 0; this.v = [0, 0]; weit = 0; rest = null; });
    c.addEventListener('pointermove', e => { const a = Z.get(e.pointerId); if (!a) return; const dx = e.clientX - a[0], dy = e.clientY - a[1], q = [...Z.values()]; weit += Math.hypot(dx, dy); if (rest) { a[0] = e.clientX; a[1] = e.clientY; if (Math.hypot(e.clientX - rest[0], e.clientY - rest[1]) < 24) return; rest = null; return; }
      if (Z.size === 1 && !(e.buttons & 2) && !e.shiftKey) { const s = 3.4 / Math.min(c.clientWidth, c.clientHeight); this.v = this.dreheUm(-dx * s, dy * s) ? [-dx * s, dy * s] : [0, 0]; this.k.yaw = this.z.yaw; this.k.pit = this.z.pit; }
      else if (Z.size === 1) this.schieb(dx, dy);
      else if (Z.size === 2) { const r = c.getBoundingClientRect(), b = [...Z].find(([i]) => i !== e.pointerId)[1], d0 = Math.hypot(a[0] - b[0], a[1] - b[1]), d1 = Math.hypot(e.clientX - b[0], e.clientY - b[1]); this.schieb(dx / 2, dy / 2); if (d0 > 8) this.zoom(d1 / d0, (e.clientX + b[0]) / 2 - r.left, (e.clientY + b[1]) / 2 - r.top, true); }
      a[0] = e.clientX; a[1] = e.clientY; this.wach(); });
    const auf = e => { const war = Z.size; Z.delete(e.pointerId); if (war === 1 && weit < 8 && e.type === 'pointerup') { const t = e.timeStamp, r = c.getBoundingClientRect(); if (t - tipp < 320 && Math.hypot(e.clientX - tx, e.clientY - ty) < 30) { this.zoom(this.z.d < this.R * 1.1 ? .35 : 2.4, e.clientX - r.left, e.clientY - r.top); tipp = 0; } else { tipp = t; tx = e.clientX; ty = e.clientY; } } if (Z.size) { this.v = [0, 0]; rest = [...[...Z.values()][0]]; } else if (rest) { rest = null; this.v = [0, 0]; } this.wach(); };
    c.addEventListener('pointerup', auf); c.addEventListener('pointercancel', auf); c.addEventListener('contextmenu', e => e.preventDefault());
    c.addEventListener('wheel', e => { e.preventDefault(); this.dreh = 0; const r = c.getBoundingClientRect(); this.zoom(Math.exp(-e.deltaY * (e.ctrlKey ? .01 : .0014)), e.clientX - r.left, e.clientY - r.top); }, { passive: false });
  }
  // Mauern halten die Kamera auf: grobes Raster aus sperre.py (Mauern und alles, was von außen nicht erreichbar ist)
  punkt(k, d) { const { f } = this.achsen(k), e = k.t.map((v, i) => v - f[i] * (d || k.d)); e[2] = Math.max(.6, e[2]); return e; }
  zu(k, d) { const s = this.m && this.m.sp; if (!s) return false; const i = this.punkt(k, d).map((v, a) => Math.floor((v - s.lo[a]) / s.c)); if (i.some((v, a) => v < 0 || v >= s.n[a])) return false; const j = (i[0] * s.n[1] + i[1]) * s.n[2] + i[2]; return !!(s.F[j >> 3] >> (j & 7) & 1); }
  // Die Zielstellung ist nie in der Mauer: sonst zurück auf die letzte freie
  frei() { const z = this.z; if (!this.zu(z)) { this.sicher = { ...z, t: [...z.t] }; return true; } const s = this.sicher; if (s) Object.assign(z, s, { t: [...s.t] }); else for (let i = 0; i < 80 && this.zu(z); i++) z.d *= 1.08; return false; }
  dreheUm(y, p) { this.frei(); const z = this.z, y0 = z.yaw, p0 = z.pit, P = Math.max(.02, Math.min(1.5, p0 + p)) - p0, c = this.m.sp ? this.m.sp.c : 1, n = Math.max(1, Math.ceil(Math.hypot(y, P) * z.d / c)); let g = false;
    for (let i = 0; i < n; i++) { let ok = false; for (const [a, b] of [[y / n, P / n], [y / n, 0], [0, P / n]]) if ((a || b) && !this.zu({ ...z, yaw: z.yaw + a, pit: z.pit + b })) { z.yaw += a; z.pit += b; ok = g = true; break; } if (!ok) break; }
    this.frei(); return g && (z.yaw !== y0 || z.pit !== p0); }
  // Augpunkt fürs Bild: während der Bewegung notfalls vor die Mauer zurück; nahe Bildebene immer kürzer als der Abstand zur Mauer
  auge() { const k = this.k, s = this.m.sp; let kd = k.d; for (let i = 0; i < 90 && this.zu(k, kd); i++) kd *= 1.05; const e = this.punkt(k, kd); let nah = Math.max(.1, kd * .02); if (s) { const w = Math.hypot(...e.map((v, a) => Math.max(0, s.lo[a] - v, v - s.lo[a] - s.n[a] * s.c))); nah = Math.max(.1, Math.min(nah, s.c * .7 + w * .7)); } return { e, kd, nah }; }
  achsen(k) { const a = k.yaw, p = k.pit, f = [-Math.cos(a) * Math.cos(p), -Math.sin(a) * Math.cos(p), -Math.sin(p)], r = [-Math.sin(a), Math.cos(a), 0], u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]].map(v => v); return { f, r, u }; }
  begrenze() { const k = this.m.k, z = this.z, q = this.R; z.t[0] = Math.max(k.mitte[0] - q, Math.min(k.mitte[0] + q, z.t[0])); z.t[1] = Math.max(k.mitte[1] - q, Math.min(k.mitte[1] + q, z.t[1])); z.t[2] = Math.max(0, Math.min(k.h, z.t[2])); const W = this.cv.clientWidth, H = this.cv.clientHeight; z.d = Math.max(Math.max(1.6, Math.min(7, q * .12)), Math.min((this.d0 || q * 3) * 1.7, z.d)); }
  schieb(dx, dy) { this.frei(); const { r, u } = this.achsen(this.k), s = this.k.d * 2 * Math.tan(.26) / this.cv.clientHeight, d0 = this.z.d, a = [...this.z.t], n = Math.max(1, Math.ceil(Math.hypot(dx, dy) * s / (this.m.sp ? this.m.sp.c : 1))); let ab = false; for (const [x, y] of [[dx, dy], [dx, 0], [0, dy]]) { ab = false; for (let q = 1; q <= n && !ab; q++) { for (let i = 0; i < 3; i++) this.z.t[i] = a[i] + (-x * r[i] + y * u[i]) * s * q / n; this.begrenze(); ab = this.zu(this.z); } if (!ab) break; } if (ab) { this.z.t = a; this.z.d = d0; } this.frei(); this.k.t = [...this.z.t]; }
  // Zielpunkt auf die Oberfläche unter dem Finger holen (Kamera bleibt stehen): so fährt man heran, ohne durch Wände zu geraten
  greif(x, y) {
    const { f, r, u } = this.achsen(this.k), k = this.k, W = this.cv.clientWidth, H = this.cv.clientHeight, t = Math.tan(.26), a = (x / W * 2 - 1) * t * W / H, b = -(y / H * 2 - 1) * t, e = k.t.map((v, i) => v - f[i] * k.d), m = this.m, K = m.k, q = K.sk / 65535; let D = f.map((v, i) => v + r[i] * a + u[i] * b), o = e.map((v, i) => (v - K.lo[i]) / q), best = 1e9; const [dx, dy, dz] = D.map(v => v / q), [ox, oy, oz] = o, P = m.P, I = m.I;
    for (let i = 0; i < I.length; i += 3) { const A = I[i] * 3, B = I[i + 1] * 3, C = I[i + 2] * 3, ax = P[A], ay = P[A + 1], az = P[A + 2], x1 = P[B] - ax, y1 = P[B + 1] - ay, z1 = P[B + 2] - az, x2 = P[C] - ax, y2 = P[C + 1] - ay, z2 = P[C + 2] - az, px = dy * z2 - dz * y2, py = dz * x2 - dx * z2, pz = dx * y2 - dy * x2, det = x1 * px + y1 * py + z1 * pz; if (det < 1e-7 && det > -1e-7) continue; const inv = 1 / det, sx = ox - ax, sy = oy - ay, sz = oz - az, U = (sx * px + sy * py + sz * pz) * inv; if (U < 0 || U > 1) continue; const qx = sy * z1 - sz * y1, qy = sz * x1 - sx * z1, qz = sx * y1 - sy * x1, Vv = (dx * qx + dy * qy + dz * qz) * inv; if (Vv < 0 || U + Vv > 1) continue; const T = (x2 * qx + y2 * qy + z2 * qz) * inv; if (T > .05 && T < best) best = T; }
    if (best < 1e8 && best > .5 && !this.zu(k)) { k.d = this.z.d = best; k.t = e.map((v, i) => v + f[i] * best); this.z.t = [...k.t]; }
  }
  zoom(f, x, y, sofort) { this.frei(); const jetzt = performance.now(); if (f > 1 && (jetzt - (this.gz || 0) > 350 || Math.hypot(x - this.gx, y - this.gy) > 40)) { if (Math.abs(this.z.d - this.k.d) < this.k.d * .05) this.greif(x, y); this.gx = x; this.gy = y; } this.gz = jetzt; this.frei(); const z = this.z, d0 = z.d; z.d /= f; const alt = [...z.t]; this.begrenze(); f = d0 / z.d; const { r, u } = this.achsen(z), s = d0 * 2 * Math.tan(.26) / this.cv.clientHeight, dx = (x - this.cv.clientWidth / 2) * s, dy = -(y - this.cv.clientHeight / 2) * s; for (let i = 0; i < 3; i++) z.t[i] = alt[i] + (r[i] * dx + u[i] * dy) * (1 - 1 / f); if (f < 1) { const q = Math.min(1, Math.max(0, (z.d / this.R - .8) / 2)) * (1 - f) * 1.6, M = this.m.k.mitte; z.t = z.t.map((v, i) => v + (M[i] - v) * Math.min(1, q)); } this.begrenze();
    if (z.d < d0) { const T = [...z.t], D = z.d; const N = Math.max(12, Math.ceil((d0 - D) / (this.m.sp ? this.m.sp.c : 1))); let g = 0; for (let i = 1; i <= N; i++) { const q = i / N, p = { ...z, d: d0 + (D - d0) * q, t: alt.map((v, j) => v + (T[j] - v) * q) }; if (this.zu(p)) break; g = q; } z.d = d0 + (D - d0) * g; z.t = alt.map((v, j) => v + (T[j] - v) * g); }      // heranfahren: vor der Mauer stehen bleiben
    else for (let i = 0; i < 60 && this.zu(z); i++) z.d *= 1.08;      // zurückfahren: über die Mauer hinweg ins Freie
    this.frei(); if (sofort) { this.k.d = z.d; this.k.t = [...z.t]; } this.wach(); }
  puffer(W, H) {
    const gl = this.gl; if (this.F && this.F.W === W && this.F.H === H) return; if (this.F) { this.F.x.forEach(f => f()); }
    const x = [], T = (w, h) => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA8, w, h); [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(([a, b]) => gl.texParameteri(gl.TEXTURE_2D, a, b)); const f = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0); x.push(() => { gl.deleteTexture(t); gl.deleteFramebuffer(f); }); return { t, f, w, h }; };
    const ms = gl.createFramebuffer(), rc = gl.createRenderbuffer(), rd = gl.createRenderbuffer(), S = Math.min(4, gl.getParameter(gl.MAX_SAMPLES)); gl.bindFramebuffer(gl.FRAMEBUFFER, ms); gl.bindRenderbuffer(gl.RENDERBUFFER, rc); gl.renderbufferStorageMultisample(gl.RENDERBUFFER, S, gl.RGBA8, W, H); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.RENDERBUFFER, rc); gl.bindRenderbuffer(gl.RENDERBUFFER, rd); gl.renderbufferStorageMultisample(gl.RENDERBUFFER, S, gl.DEPTH_COMPONENT24, W, H); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, rd);
    x.push(() => { gl.deleteFramebuffer(ms); gl.deleteRenderbuffer(rc); gl.deleteRenderbuffer(rd); }); const w = n => Math.max(1, W / n | 0), h = n => Math.max(1, H / n | 0); this.F = { W, H, x, ms, voll: T(W, H), a: T(w(4), h(4)), a2: T(w(4), h(4)), b: T(w(16), h(16)), b2: T(w(16), h(16)) };
  }
  uhr() {
    const gl = this.gl, k = this.m.k, d = new Date(), m = d.getMinutes(); if (!k.uhr.length) return; if (this.min !== m) { this.min = m; const G = [[], []]; k.uhr.forEach(([art, c, u, w, gold]) => { const A = G[gold ? 1 : 0]; const t = (art === 'h' ? (d.getHours() % 12 + m / 60) / 12 : m / 60) * 2 * Math.PI, s = Math.sin(t), q = Math.cos(t), b = art === 'h' ? .085 : .055, P = (a, l) => [0, 1, 2].forEach(i => A.push(c[i] + (u[i] * s + w[i] * q) * l + (u[i] * q - w[i] * s) * a)); [[-b, -.18], [b, -.18], [b * .5, 1], [-b, -.18], [b * .5, 1], [-b * .5, 1]].forEach(p => P(...p)); });
      if (!this.m.uv) { this.m.uv = gl.createVertexArray(); this.m.ub = gl.createBuffer(); this.m.b.push(this.m.ub); } gl.bindVertexArray(this.m.uv); gl.bindBuffer(gl.ARRAY_BUFFER, this.m.ub); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(G.flat()), gl.DYNAMIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0); this.m.un = G.map(q => q.length / 3); }
    gl.useProgram(this.uz.p); gl.uniformMatrix4fv(this.uz.u.uV, false, this.V); gl.uniform1f(this.uz.u.uNa, this.nahf || 1); gl.bindVertexArray(this.m.uv); gl.disable(gl.CULL_FACE); const [a, b] = this.m.un, h = this.abend; if (a) { gl.uniform3f(this.uz.u.uF, .035, .03, .03); gl.drawArrays(gl.TRIANGLES, 0, a); } if (b) { gl.uniform3f(this.uz.u.uF, .30 + .60 * h, .26 + .45 * h, .18 + .22 * h); gl.drawArrays(gl.TRIANGLES, a, b); }
  }
  bild(t) {
    if (!this.m || !this.T || !this.an) return; const gl = this.gl, dt = Math.min(50, t - (this.alt || t)) / 1000; this.alt = t; const k = this.k, z = this.z; let weiter = false;
    if (this.dreh) { z.yaw += dt * .16 * this.dreh; k.yaw = z.yaw; weiter = true; }
    else if (!this.zeiger.size && Math.hypot(...this.v) > .0004) { if (!this.dreheUm(...this.v)) this.v = [0, 0]; k.yaw = z.yaw; k.pit = z.pit; const q = Math.pow(.02, dt || .016); this.v = this.v.map(v => v * q); weiter = true; }
    const g = 1 - Math.pow(.0008, dt || .016); for (const n of ['d', 'yaw', 'pit']) { const e = z[n] - k[n]; if (Math.abs(e) > 1e-4 * (n === 'd' ? k.d : 1)) { k[n] += e * g; weiter = true; } } k.t = k.t.map((v, i) => { const e = z.t[i] - v; if (Math.abs(e) > .002) weiter = true; return v + e * g; });
    if (Math.abs(this.ziel - this.abend) > .004) { this.abend += (this.ziel - this.abend) * (1 - Math.pow(.02, dt || .016)); weiter = true; } else this.abend = this.ziel;
    const dpr = Math.min(this.o.dpr || 2, devicePixelRatio || 1), W = Math.max(2, Math.round(this.cv.clientWidth * dpr)), H = Math.max(2, Math.round(this.cv.clientHeight * dpr)); if (this.cv.width !== W || this.cv.height !== H) { this.cv.width = W; this.cv.height = H; } this.puffer(W, H); const F = this.F, K = this.m.k;
    const { f, r, u } = this.achsen(k), { e, kd, nah } = this.auge(), fern = kd + K.r * 6 + 50, c = 1 / Math.tan(.26), as = W / H; const dot = a => -(a[0] * e[0] + a[1] * e[1] + a[2] * e[2]), A = (fern + nah) / (nah - fern), Bf = 2 * fern * nah / (nah - fern);
    this.V = new Float32Array([r[0] * c / as, u[0] * c, -f[0] * A, f[0], r[1] * c / as, u[1] * c, -f[1] * A, f[1], r[2] * c / as, u[2] * c, -f[2] * A, f[2], dot(r) * c / as, dot(u) * c, -dot(f) * A + Bf, dot(f)]);
    gl.bindFramebuffer(gl.FRAMEBUFFER, F.ms); gl.viewport(0, 0, W, H); const bg = [.043, .078, .125]; gl.clearColor(...bg, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.enable(gl.DEPTH_TEST); gl.disable(gl.BLEND);
    const h = this.haupt, U = h.u; gl.useProgram(h.p); gl.uniformMatrix4fv(U.uV, false, this.V); gl.uniform3fv(U.uLo, K.lo); gl.uniform1f(U.uSk, K.sk); gl.uniform1f(U.uA, this.abend); gl.uniform1f(U.uMax, K.maxi); gl.uniform4fv(U.uC, this.m.C); gl.uniform4fv(U.uQ, this.m.Q); gl.uniform1fv(U.uRg, this.m.Rg); gl.uniform1f(U.uNa, this.nahf = nah / Math.max(.1, kd * .02)); gl.uniform3fv(U.uAuge, e); gl.uniform3fv(U.uB, K.boden); gl.uniform3fv(U.uBg, bg); gl.uniform1f(U.uPhi, K.phi); gl.uniform1f(U.uSat, K.satt ? 1.18 + (K.satt - 1.18) * this.abend : 1.18); gl.uniform1f(U.uExp, 1.62 + (1 - this.abend) * 1.4); gl.uniform1i(U.uFe, this.m.fe); gl.uniform1i(U.uBo, this.m.bo); gl.uniform1i(U.uKi, K.kirche || 0);
    this.T.forEach((x, i) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D_ARRAY, x); }); gl.uniform1i(U.uT, 0); gl.uniform1i(U.uM, 1); gl.bindVertexArray(this.m.v); gl.drawElements(gl.TRIANGLES, this.m.i, gl.UNSIGNED_INT, 0); this.uhr();
    gl.bindFramebuffer(gl.READ_FRAMEBUFFER, F.ms); gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, F.voll.f); gl.blitFramebuffer(0, 0, W, H, 0, 0, W, H, gl.COLOR_BUFFER_BIT, gl.NEAREST); gl.disable(gl.DEPTH_TEST);
    const n = this.nach; gl.useProgram(n.p); gl.bindVertexArray(this.leer); gl.uniform1i(n.u.a, 0); gl.uniform1i(n.u.b, 1); gl.uniform1i(n.u.c, 2); const pass = (o, i, m, sx, sy) => { gl.bindFramebuffer(gl.FRAMEBUFFER, o ? o.f : null); gl.viewport(0, 0, o ? o.w : W, o ? o.h : H); i.forEach((q, j) => { gl.activeTexture(gl.TEXTURE0 + j); gl.bindTexture(gl.TEXTURE_2D, q.t); }); gl.uniform1i(n.u.m, m); gl.uniform2f(n.u.s, sx, sy); gl.drawArrays(gl.TRIANGLES, 0, 3); };
    [1, 2].forEach(j => { gl.activeTexture(gl.TEXTURE0 + j); gl.bindTexture(gl.TEXTURE_2D, null); }); pass(F.a, [F.voll], 0, 1 / W, 1 / H); pass(F.a2, [F.a], 1, 1 / F.a.w, 0); pass(F.a, [F.a2], 1, 0, 1 / F.a.h); pass(F.b, [F.a], 1, 2 / F.a.w, 0); pass(F.b2, [F.b], 1, 1 / F.b.w, 0); pass(F.b, [F.b2], 1, 0, 1 / F.b.h); pass(F.b2, [F.b], 1, 2 / F.b.w, 0); pass(F.b, [F.b2], 1, 0, 2 / F.b.h); pass(null, [F.voll, F.a, F.b], 2, 0, 0);
    if (this.o.anders) { const a = z.d < this.d0 * .94 || Math.hypot(...z.t.map((v, i) => v - this.t0[i])) > K.r * .06; if (a !== this.war) this.o.anders(this.war = a); }
    if (weiter) this.wach(); else if (!this.takt) this.takt = setInterval(() => { if (this.an && !document.hidden && this.m && this.m.k.uhr.length && new Date().getMinutes() !== this.min) this.wach(); }, 4000);
  }
}
window.Drei = Drei;
