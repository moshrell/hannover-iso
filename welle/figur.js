/* figur.js — Figuren der Leinewelle als weiche Formen (SDF), im Pixel-Shader berechnet: Surfer, Wartende, Zuschauer, Ente, Ast, Licht.
   Gelenke kommen aus JS (pose()), das Brett liegt im selben Modell. Genutzt vom Spiel (spiel.js) und für die kleinen Bilder auf der Karte (figuren.webp). */
const FIG_VS = `layout(location=0) in vec2 aQ;uniform mat4 uV;uniform vec3 uC,uRe,uOb;uniform float uR;out vec3 vW;void main(){vW=uC+(uRe*aQ.x+uOb*aQ.y)*uR;gl_Position=uV*vec4(vW,1.);}`;
const FIG_FS = `in vec3 vW;out vec4 o;uniform mat4 uV;uniform mat3 uM;uniform vec3 uC,uP,uAuge,uJ[15],uAnz,uAkz,uBr,uHaut,uHaar,uRich;uniform float uR,uTyp,uBm,uOrt,uT,uHell;
float sk(vec3 p,vec3 a,vec3 b,float r,float s){vec3 q=p-a,d=b-a;float h=clamp(dot(q,d)/dot(d,d),0.,1.);return length(q-d*h)-mix(r,s,h);}
float sm(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float el(vec3 p,vec3 r){float k=length(p/r),l=length(p/(r*r));return k*(k-1.)/max(l,1e-4);}
float brett(vec3 p){float x=p.x/.92;float w=.265*pow(max(1.-pow(abs(x),x>0.?2.1:3.4),0.),.55);p.z-=.13*x*x*(x>0.?1.2:.45);vec2 q=vec2(abs(p.y)-w,abs(p.z)-.016);float e=max(abs(p.x)-.92,0.);return (length(vec3(max(q,0.),e))+min(max(q.x,q.y),0.)-.014)*.8;}
vec3 bp(vec3 p){return uBm>1.5?vec3(p.z-.98,p.y*.96-p.x*.1-.05,p.x-.36):p-vec3(0.,0.,.03);}
vec2 mi(vec2 a,vec2 b){return a.x<b.x?a:b;}
vec2 mensch(vec3 p){
 float dick=uBm==1.?.030:0.;float d=sk(p,uJ[0]-vec3(0.,0.,dick*3.),uJ[1],.118+dick,.140+dick);d=sm(d,sk(p,uJ[2],uJ[3],.062,.062),.09);
 d=sm(d,sk(p,uJ[0],uJ[8],.098,.072),.05);d=min(d,sk(p,uJ[8],uJ[10],.070,.044));d=sm(d,sk(p,uJ[0],uJ[9],.098,.072),.05);d=min(d,sk(p,uJ[9],uJ[11],.070,.044));
 float a=min(min(sk(p,uJ[2],uJ[4],.056+dick*.6,.044+dick*.6),sk(p,uJ[4],uJ[6],.044+dick*.6,.032+dick*.4)),min(sk(p,uJ[3],uJ[5],.056+dick*.6,.044+dick*.6),sk(p,uJ[5],uJ[7],.044+dick*.6,.032+dick*.4)));d=sm(d,a,.04);
 vec3 k=p-uJ[12];float s=min(el(k,vec3(.086,.092,.116)),sk(p,uJ[1],uJ[12],.052,.046));
 s=min(s,min(sk(p,uJ[6],uJ[6]+normalize(uJ[6]-uJ[4])*.07,.036,.026),sk(p,uJ[7],uJ[7]+normalize(uJ[7]-uJ[5])*.07,.036,.026)));
 float f=min(sk(p,uJ[10],uJ[13],.040,.030),sk(p,uJ[11],uJ[14],.040,.030));
 vec3 hq=k-vec3(-.012,-.022,.022);float h=max(el(hq,vec3(.100,.104,.118)),k.y*.80-k.z*.50-.012);
 return mi(mi(vec2(d,1.),vec2(s,2.)),mi(vec2(f,uBm<.5?1.:5.),vec2(h,3.)));}
vec2 karte(vec3 p){
 if(uTyp<.5){vec2 r=mensch(p);if(uBm!=1.)r=mi(r,vec2(brett(bp(p)),4.));return r;}
 if(uTyp<1.5){float d=el(p-vec3(-.02,0.,.10),vec3(.27,.19,.15));d=sm(d,el(p-vec3(-.27,0.,.20),vec3(.10,.07,.06)),.08);d=sm(d,length(p-vec3(.17,0.,.34))-.115,.07);float s=el(p-vec3(.30,0.,.32),vec3(.075,.052,.022));vec3 q=vec3(p.x,abs(p.y),p.z);float e=length(q-vec3(.245,.062,.375))-.018;return mi(vec2(d,6.),mi(vec2(s,7.),vec2(e,8.)));}
 if(uTyp<2.5){float d=sk(p,vec3(-.62,0.,.03),vec3(.62,.04,.05),.085,.055);d=sm(d,sk(p,vec3(.12,0.,.05),vec3(.42,.20,.36),.035,.014),.05);d=sm(d,sk(p,vec3(-.22,0.,.05),vec3(-.40,-.18,.32),.035,.012),.05);d=min(d,el(p-vec3(.44,.22,.40),vec3(.10,.05,.05)));return vec2(d+.008*sin(p.x*40.)*sin(p.y*50.+p.z*37.),9.);}
 float w=atan(p.z,p.x),r=length(p.xz);float s=.17+.055*cos(w*5.-1.5708*5.);return vec2((max(r-s,abs(p.y)-.045*(1.-r/.30)-.012))*.55,10.);}
vec3 norm(vec3 p){vec2 e=vec2(1.,-1.)*.0016;return normalize(e.xyy*karte(p+e.xyy).x+e.yyx*karte(p+e.yyx).x+e.yxy*karte(p+e.yxy).x+e.xxx*karte(p+e.xxx).x);}
void main(){
 vec3 rw=uOrt>.5?uRich:normalize(vW-uAuge),ow=vW-rw*uR;vec3 r=rw*uM,p=(ow-uP)*uM;float t=0.;vec2 h=vec2(1.);bool ok=false;float nah=1.;
 for(int i=0;i<56;i++){h=karte(p+r*t);if(h.x<.0025){ok=true;break;}nah=min(nah,h.x);t+=h.x*.92;if(t>uR*2.4)break;}
 if(!ok){if(uTyp>2.5){float g=exp(-nah*13.)*smoothstep(1.,.45,length(vW-uC)/uR);o=vec4(vec3(1.,.72,.26)*g*.75,0.);gl_FragDepth=gl_FragCoord.z;if(g<.004)discard;return;}discard;}
 vec3 q=p+r*t,n=norm(q),N=uM*n,V=-rw;vec3 a=vec3(.02),e=vec3(0.);float gl=.35,m=h.y;
 if(m<1.5){a=uAnz;vec3 k=q-uJ[1];if(uBm==1.){a=mix(uAnz,vec3(.028,.034,.050),smoothstep(.86,.83,q.z));gl=.12;}else{float st=smoothstep(.02,.0,abs(q.z-uJ[1].z+.02+k.x*.2)-.055);a=mix(a,uAkz,st*step(length(k.xy),.34));gl=.8;}}
 else if(m<2.5)a=uHaut;else if(m<3.5)a=uHaar;
 else if(m<4.5){vec3 b=bp(q);a=uBr;float s=smoothstep(.012,.0,abs(b.y)-.012);a=mix(a,vec3(.03,.05,.06),s);a=mix(a,vec3(.86,.22,.07),smoothstep(.02,.0,abs(abs(b.x-.32)-.10)-.03));a=mix(a,vec3(.05),step(b.x,-.42)*step(.0,b.z));gl=.9;}
 else if(m<5.5)a=vec3(.03);else if(m<6.5)a=vec3(1.,.62,.05);else if(m<7.5)a=vec3(.95,.22,.03);else if(m<8.5)a=vec3(.01);else if(m<9.5){a=vec3(.13,.075,.04)*(.7+.5*sin(q.x*60.+q.y*20.));if(q.z>.33)a=vec3(.10,.20,.05);}else{a=vec3(1.,.70,.22);e=vec3(1.4,.86,.28)*(.8+.5*max(n.z,0.));}
 vec3 L1=normalize(vec3(-.55,-.62,.62)),L2=normalize(vec3(.75,.35,.55)),L3=normalize(vec3(.1,.9,.35));
 float ao=clamp(.35+karte(q+n*.10).x*6.5,0.,1.);
 vec3 c=a*(vec3(2.3,1.62,.95)*max(dot(N,L1),0.)+vec3(1.25,.72,.32)*max(dot(N,L2),0.)*.9+mix(vec3(.10,.16,.18),vec3(.10,.15,.30),N.z*.5+.5))*ao;
 float F=pow(1.-max(dot(N,V),0.),4.);c+=vec3(.34,.50,.74)*F*(.35+.65*max(dot(N,L3),0.))*ao*.8;
 vec3 H1=normalize(L1+V),H2=normalize(L2+V);c+=(vec3(1.,.78,.5)*pow(max(dot(N,H1),0.),38.)*.55+vec3(1.,.6,.3)*pow(max(dot(N,H2),0.),26.)*.25)*gl*ao;c=c*uHell+e;
 c=1.-exp(-c*1.5);o=vec4(pow(c,vec3(1./2.2)),1.);vec4 g=uV*vec4(ow+rw*t,1.);gl_FragDepth=clamp(g.z/g.w*.5+.5,0.,1.);}`;

const V3 = { ab: (a, b) => a.map((v, i) => v - b[i]), zu: (a, b) => a.map((v, i) => v + b[i]), mal: (a, s) => a.map(v => v * s), x: (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], n: a => { const l = Math.hypot(...a) || 1; return a.map(v => v / l); }, p: (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2] };
/* Haltung: h Hocke 0…1, a Arme hoch −1…1, n Neigung des Oberkörpers, d Drehung der Schultern; steh = aufrecht am Ufer */
function pose({ h = .5, a = 0, n = 0, d = .35, steh = 0, jubel = 0, s = 0 } = {}) {
  const J = [], z = V3.zu;
  if (steh) {
    const b = [0, 0, .90], c = [0, .015, 1.33]; J[0] = b; J[1] = c; J[2] = [.17, .01, 1.42]; J[3] = [-.17, .01, 1.42]; J[10] = [.10, 0, .07]; J[11] = [-.10, .02, .07]; J[13] = [.13, .15, .035]; J[14] = [-.13, .17, .035]; J[8] = [.10, .05, .49]; J[9] = [-.11, .06, .49]; J[12] = [0, .03, 1.62];
    const w = Math.sin(s) * .06;
    if (jubel > .5) { J[4] = [.30, .05, 1.60]; J[6] = [.26 + w, .06, 1.88]; } else { J[4] = [.25, -.02, 1.17]; J[6] = [.30, .10, .95]; }
    if (jubel > 1.5) { J[5] = [-.30, .05, 1.60]; J[7] = [-.25 + w, .06, 1.88]; } else { J[5] = [-.25, .0, 1.16]; J[7] = jubel < 0 ? [-.06, .20, 1.22] : [-.26, .10, .93]; }
    return J;
  }
  const hz = .86 - .34 * h, b = [-.05, -.10 * h - .02, hz], c = [.04 + n * .1, .08 + .10 * h, hz + .44 - .06 * h]; J[0] = b; J[1] = c;
  const cs = Math.cos(d), sn = Math.sin(d); J[2] = z(c, [.18 * cs, .18 * sn, .07 + n * .05]); J[3] = z(c, [-.18 * cs, -.18 * sn, .07 - n * .05]);
  J[6] = z(J[2], [.44, .16, .02 + a * .22 + n * .10]); J[7] = z(J[3], [-.42, .02, .12 + a * .24 - n * .12]);
  J[4] = z(V3.mal(z(J[2], J[6]), .5), [0, .05, -.09]); J[5] = z(V3.mal(z(J[3], J[7]), .5), [0, .05, -.09]);
  J[10] = [.37, -.02, .10]; J[11] = [-.42, -.02, .10]; J[13] = [.41, .13, .075]; J[14] = [-.40, .14, .075];
  J[8] = z(V3.mal(z(b, J[10]), .5), [.09, .10 + .17 * h, .04]); J[9] = z(V3.mal(z(b, J[11]), .5), [-.03, .10 + .19 * h, .03]);
  J[12] = z(c, [.07, .05, .30]); return J;
}
/* Achsen: Nase des Bretts nach −y (zum Betrachter), dann Gier, Roll, Nick */
function lage(gier, roll, nick) {
  const cg = Math.cos(gier), sg = Math.sin(gier), cn = Math.cos(nick), sn = Math.sin(nick), X = [sg * cn, -cg * cn, sn], S = V3.n(V3.x([0, 0, 1], X)), U = V3.x(X, S), cr = Math.cos(roll), sr = Math.sin(roll);
  const Y = S.map((v, i) => v * cr + U[i] * sr), Z = U.map((v, i) => v * cr - S[i] * sr); return [...X, ...Y, ...Z];
}
class Figur {
  constructor(gl, prog) { this.gl = gl; this.p = prog(FIG_VS, FIG_FS); this.vao = gl.createVertexArray(); gl.bindVertexArray(this.vao); const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); gl.bindVertexArray(null); }
  /* k = Kamera { V, auge, re, ob, vor, ort } ; f = Figur */
  mal(k, f) {
    const gl = this.gl, { p, u } = this.p, r = f.r || 1.25, c = f.mitte || V3.zu(f.pos, [0, 0, f.typ ? .15 : .85]); gl.useProgram(p); gl.bindVertexArray(this.vao);
    gl.uniformMatrix4fv(u.uV, false, k.V); gl.uniformMatrix3fv(u.uM, false, f.m); gl.uniform3fv(u.uC, c); gl.uniform3fv(u.uP, f.pos); gl.uniform3fv(u.uAuge, k.auge); gl.uniform3fv(u.uRe, k.re); gl.uniform3fv(u.uOb, k.ob); gl.uniform3fv(u.uRich, k.vor); gl.uniform1f(u.uOrt, k.ort ? 1 : 0);
    gl.uniform1f(u.uR, r); gl.uniform1f(u.uTyp, f.typ || 0); gl.uniform1f(u.uBm, f.bm ?? 0); gl.uniform1f(u.uHell, f.hell ?? 1);
    gl.uniform3fv(u.uJ, (f.j || LEER).flat()); gl.uniform3fv(u.uAnz, f.anz || [.018, .022, .028]); gl.uniform3fv(u.uAkz, f.akz || [.03, .42, .40]); gl.uniform3fv(u.uBr, f.br || [.92, .78, .48]); gl.uniform3fv(u.uHaut, f.haut || [.62, .36, .23]); gl.uniform3fv(u.uHaar, f.haar || [.09, .05, .025]);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); gl.bindVertexArray(null);
  }
}
const LEER = pose({ steh: 1 });
const LEUTE = [ // Wartende mit Brett, Zuschauer mit Jacken
  { bm: 2, j: pose({ steh: 1 }), br: [.95, .80, .50] }, { bm: 2, j: pose({ steh: 1, jubel: 1 }), br: [.20, .62, .66], akz: [.75, .20, .06], haar: [.35, .20, .08] }, { bm: 2, j: pose({ steh: 1, jubel: -1 }), br: [.90, .34, .16], akz: [.7, .5, .08], haut: [.36, .19, .11] },
  { bm: 1, j: pose({ steh: 1, jubel: 2 }), anz: [.34, .055, .04], akz: [.42, .07, .05] }, { bm: 1, j: pose({ steh: 1 }), anz: [.05, .09, .18], akz: [.05, .12, .26], haar: [.30, .17, .07] }, { bm: 1, j: pose({ steh: 1, jubel: 1 }), anz: [.30, .26, .20], akz: [.30, .26, .20], haut: [.36, .19, .11], haar: [.02, .02, .02] },
  { bm: 1, j: pose({ steh: 1, jubel: -1 }), anz: [.10, .20, .13], akz: [.10, .20, .13] }, { bm: 1, j: pose({ steh: 1, jubel: 2, s: 1.6 }), anz: [.12, .13, .15], akz: [.36, .36, .40], haar: [.42, .28, .12] } ];
