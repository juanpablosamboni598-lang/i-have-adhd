// Motor gráfico en navegador: cuadro a cuadro, determinista. 1080x1920 a 30 fps. Canvas 2D + WebGL (three.js y sombreadores).
import * as THREE from '/nm/three/build/three.module.js';
export const W = 1080, H = 1920, FPS = 30;
export const lz = (w = W, h = H) => { const k = document.createElement('canvas'); k.width = w; k.height = h; return k; };
export const cv = lz(), c = cv.getContext('2d');
const B = lz(), b = B.getContext('2d'), Q = lz(W / 4, H / 4), q = Q.getContext('2d');
c.imageSmoothingQuality = b.imageSmoothingQuality = 'high';

// ---------- números ----------
export const cl = (x, a = 0, z = 1) => Math.min(z, Math.max(a, x));
export const mix = (a, z, u) => a + (z - a) * u;
export const pr = (t, a, z) => cl((t - a) / (z - a));
export const oe = u => u >= 1 ? 1 : 1 - Math.pow(2, -10 * cl(u));            // salida exponencial
export const oc = u => 1 - Math.pow(1 - cl(u), 3);
export const ic = u => Math.pow(cl(u), 3);
export const io = u => { u = cl(u); return u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; };
export const ob = (u, s = 1.6) => { u = cl(u) - 1; return 1 + (s + 1) * u * u * u + s * u * u; };   // rebote
export const rnd = s => { let x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
export const ruido = (t, s = 0) => { const i = Math.floor(t), f = t - i, u = f * f * (3 - 2 * f); return mix(rnd(i + s * 57), rnd(i + 1 + s * 57), u) * 2 - 1; };

// ---------- imágenes y clips ----------
const CI = new Map();
export async function img(src) {
  if (CI.has(src)) return CI.get(src);
  const r = await fetch(src); if (!r.ok) throw new Error('no está ' + src);
  const m = await createImageBitmap(await r.blob());
  if (CI.size > 90) { const k = CI.keys().next().value; CI.get(k).close(); CI.delete(k); }
  CI.set(src, m); return m;
}
export let CLIPS = {};
export async function carga(h) { CLIPS = await (await fetch(`/h/${h}/clips.json`)).json(); }
/** Cuadro del clip «k» a los u segundos de su inicio. */
export async function clip(k, u) { const n = CLIPS[k].n; const i = Math.min(n, Math.max(1, Math.floor(u * FPS + 1.001))); return img(`${CLIPS[k].dir}/${String(i).padStart(4, '0')}.jpg`); }
/** Dibuja cubriendo el lienzo, con zoom z, centro (fx,fy) y desplazamiento. */
export function cubre(m, z = 1, dx = 0, dy = 0, rot = 0, g = c, w = W, h = H) {
  const s = Math.max(w / m.width, h / m.height) * z; g.save(); g.translate(w / 2 + dx, h / 2 + dy); g.rotate(rot); g.drawImage(m, -m.width * s / 2, -m.height * s / 2, m.width * s, m.height * s); g.restore();
}
export const fondo = (col, g = c) => { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.fillStyle = col; g.fillRect(0, 0, W, H); g.restore(); };
export const velo = (col, a, modo = 'source-over') => { c.save(); c.globalAlpha = a; c.globalCompositeOperation = modo; c.fillStyle = col; c.fillRect(0, 0, W, H); c.restore(); };
export function banda(y, alto, a = .7, col = '0,0,0') { const g = c.createLinearGradient(0, y - alto, 0, y + alto); g.addColorStop(0, `rgba(${col},0)`); g.addColorStop(.5, `rgba(${col},${a})`); g.addColorStop(1, `rgba(${col},0)`); c.fillStyle = g; c.fillRect(0, y - alto, W, alto * 2); }
export function rad(x, y, r, paradas, modo = 'source-over', a = 1, g = c) { g.save(); g.globalAlpha = a; g.globalCompositeOperation = modo; const d = g.createRadialGradient(x, y, 0, x, y, r); paradas.forEach(([p, k]) => d.addColorStop(p, k)); g.fillStyle = d; g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }

// ---------- texto ----------
export const F = {
  P: s => `800 ${s}px Poppins`, p: s => `600 ${s}px Poppins`, l: s => `300 ${s}px Poppins`, I: s => `800 ${s}px "Inter Tight"`, i: s => `600 ${s}px "Inter Tight"`,
  S: s => `italic 400 ${s}px "Instrument Serif"`, R: s => `400 ${s}px "Instrument Serif"`, D: s => `italic 700 ${s}px "Playfair Display"`, M: s => `400 ${s}px VT323`,
};
const LS = { P: -.04, p: -.03, l: -.02, I: -.05, i: -.035, S: -.015, R: -.015, D: -.02, M: 0 };
export function pon(e, s, g = c) { g.font = F[e](s); g.letterSpacing = (LS[e] * s).toFixed(2) + 'px'; }
export function ancho(t, e, s) { pon(e, s); return c.measureText(t).width - LS[e] * s; }
/** Letra suelta con brillo, sombra, desenfoque… */
export function letra(t, x, y, e, s, col = '#fff', o = {}, g = c) {
  g.save(); g.translate(x, y); if (o.rot) g.rotate(o.rot); if (o.sx || o.sy) g.scale(o.sx ?? 1, o.sy ?? 1); if (o.esc) g.scale(o.esc, o.esc);
  pon(e, s, g); g.textAlign = 'left'; g.textBaseline = 'alphabetic'; g.globalAlpha = o.a ?? 1; if (o.modo) g.globalCompositeOperation = o.modo;
  const w = g.measureText(t).width - LS[e] * s, x0 = o.al === 'i' ? 0 : o.al === 'd' ? -w : -w / 2, y0 = s * (e === 'S' || e === 'R' ? .25 : e === 'M' ? .27 : .355);
  if (o.blur > .3) g.filter = `blur(${o.blur.toFixed(1)}px)`;
  if (o.sombra) { g.shadowColor = `rgba(0,0,0,${o.sombra})`; g.shadowBlur = s * .32; g.shadowOffsetY = s * .04; }
  if (o.brillo) { g.shadowColor = o.bcol || col; g.shadowBlur = o.brillo; g.shadowOffsetY = 0; }
  if (o.borde) { g.strokeStyle = col; g.lineWidth = o.borde; g.lineJoin = 'round'; g.strokeText(t, x0, y0); } else { g.fillStyle = col; g.fillText(t, x0, y0); if (o.brillo) g.fillText(t, x0, y0); }
  g.restore(); return w;
}
/** Bloque armado palabra a palabra. L = líneas de [texto, tiempo, estilo, tamaño, color, opciones]. o: x,y,sombra,inter,al ('c','i','d'), max */
export function bloque(t, L, o = {}) {
  const { x = 540, y = 960, sombra = .55, inter = 1.0, max = 734, al = 'c', modo } = o;
  const esp = q => q[3] * (q[2] === 'S' || q[2] === 'R' || q[2] === 'D' ? .24 : .26);
  const an = L.map(l => l.reduce((a, q, i) => a + ancho(q[0], q[2], q[3]) + (i ? esp(q) : 0), 0)), k = Math.min(1, max / Math.max(...an));
  const al_ = L.map(l => Math.max(...l.map(q => q[3] * (q[2] === 'S' || q[2] === 'R' ? .97 : q[2] === 'D' ? 1.05 : 1.0))) * k * inter); let Y = y - al_.reduce((a, z) => a + z, 0) / 2;
  L.forEach((l, i) => {
    let X = al === 'i' ? x : al === 'd' ? x - an[i] * k : x - an[i] * k / 2; const cy = Y + al_[i] / 2;
    l.forEach((p, j) => {
      const [s, t0, e, tam, col = '#fff', r = {}] = p, w = ancho(s, e, tam * k); if (j) X += esp(p) * k;
      if (t >= t0 - .001) {
        const u = pr(t, t0 - 1 / FPS, t0 + (r.d ?? .26)), g = oe(u), grande = e === 'P' || e === 'I';
        const f = r.ent === 'golpe' ? { esc: mix(1.9, 1, oe(pr(t, t0 - 1 / FPS, t0 + .2))), blur: 22 * (1 - oe(pr(t, t0 - 1 / FPS, t0 + .14))) } : r.ent === 'seco' ? {} : { esc: grande ? mix(1.18, 1, g) : 1, blur: 16 * (1 - g) };
        const dy = r.ent ? 0 : 30 * (1 - g); letra(s, X + w / 2 + (r.dx || 0), cy + dy + (r.dy || 0), e, tam * k, col, { a: Math.min(1, u * 3) * (r.a ?? 1), sombra: r.brillo ? 0 : sombra, modo, ...f, ...r, blur: (f.blur || 0) + (r.blur || 0), a: Math.min(1, u * 3) * (r.a ?? 1) });
      }
      X += w;
    }); Y += al_[i];
  });
}
/** Texto en arco: centro (x,y), radio r, ángulo medio a (rad, -PI/2 = arriba). p = parte visible. */
export function arco(s, x, y, r, a, e, tam, col, p = 1, o = {}) {
  pon(e, tam); const w = [...s].map(k => c.measureText(k).width), T = w.reduce((m, n) => m + n, 0); let ang = a - T / r / 2; const n = Math.ceil(s.length * p);
  [...s].forEach((k, i) => { const m = w[i] / r; if (i < n) { c.save(); c.translate(x + Math.cos(ang + m / 2) * r, y + Math.sin(ang + m / 2) * r); c.rotate(ang + m / 2 + Math.PI / 2); letra(k, 0, 0, e, tam, col, { ...o, a: (o.a ?? 1) * cl(s.length * p - i) }); c.restore(); } ang += m; });
}

// ---------- efectos sobre el cuadro ----------
export const copia = () => { b.save(); b.setTransform(1, 0, 0, 1, 0, 0); b.globalCompositeOperation = 'copy'; b.filter = 'none'; b.globalAlpha = 1; b.drawImage(cv, 0, 0); b.restore(); return B; };
export function barrido(L, ox = 0, vert = false) {          // desenfoque de movimiento
  copia(); c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; const n = Math.max(2, Math.min(18, Math.ceil(Math.abs(L) / 22)));
  for (let i = 0; i < n; i++) { c.globalAlpha = 1 / (i + 1); let d = ox + L * (i / (n - 1) - .5); const M = vert ? H : W; d = ((d % M) + M) % M; if (vert) { c.drawImage(B, 0, d); c.drawImage(B, 0, d - H); } else { c.drawImage(B, d, 0); c.drawImage(B, d - W, 0); } } c.restore();
}
export function zum(k, x = W / 2, y = H * .46) { if (Math.abs(k) < .004) return; copia(); c.save(); c.setTransform(1, 0, 0, 1, 0, 0); const n = 9; for (let i = 0; i < n; i++) { const s = 1 + Math.abs(k) * i / n; c.globalAlpha = 1 / (i + 1); c.drawImage(B, x - x * s, y - y * s, W * s, H * s); } c.restore(); }
export function sacude(a, t) { if (a < .3) return; copia(); const s = 1 + a / 420; c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.drawImage(B, W / 2 - W * s / 2 + ruido(t * 17, 1) * a, H / 2 - H * s / 2 + ruido(t * 19, 2) * a, W * s, H * s); c.restore(); }
const RG = lz(), rg = RG.getContext('2d');
export function croma(d, dy = 0) { if (Math.abs(d) < .6) return; copia(); c.save(); c.setTransform(1, 0, 0, 1, 0, 0); fondo('#000'); c.globalCompositeOperation = 'lighter';
  [['#f00', -d], ['#0f0', 0], ['#00f', d]].forEach(([k, o]) => { rg.globalCompositeOperation = 'copy'; rg.drawImage(B, 0, 0); rg.globalCompositeOperation = 'multiply'; rg.fillStyle = k; rg.fillRect(0, 0, W, H); c.drawImage(RG, o, o * dy); }); c.restore(); }
export function florece(a = .35, r = 14, corte = 1.5) { q.globalCompositeOperation = 'copy'; q.filter = `contrast(${corte}) brightness(.8) blur(${r}px)`; q.drawImage(cv, 0, 0, W / 4, H / 4); q.filter = 'none'; c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'screen'; c.globalAlpha = a; c.drawImage(Q, 0, 0, W, H); c.restore(); }
export function niega() { velo('#fff', 1, 'difference'); }
export function gris(a) { velo('#808080', a, 'saturation'); }
export function rebanadas(a, t, n = 14) { copia(); for (let i = 0; i < n; i++) { const s = Math.floor(t * 24) * 31 + i, y = rnd(s) * H, h = 14 + rnd(s + 9) * 130, d = (rnd(s + 4) - .5) * 2 * a; c.drawImage(B, 0, y, W, h, d, y, W, h); } }
/** Quemado de película: p va de 0 a 1 y a 0. */
export function quema(p, s = 0, t = 0) {
  if (p <= 0) return; c.save(); c.globalCompositeOperation = 'screen';
  for (let i = 0; i < 6; i++) { const x = (rnd(i + s) * 1.6 - .3 + ruido(t * 5, i + s) * .25) * W, y = (rnd(i * 3 + s + 7) + ruido(t * 4, i + s + 9) * .2) * H, r = (500 + rnd(i + s + 2) * 900) * (.5 + p * .8); rad(x, y, r, [[0, `rgba(255,${190 + 50 * rnd(i)},${70 + 90 * rnd(i + 3)},${p})`], [.35, `rgba(255,96,10,${.8 * p})`], [1, 'rgba(120,0,0,0)']], 'screen'); }
  c.globalAlpha = p * p; c.fillStyle = '#ffb53a'; const y0 = (t * 9000) % 960; for (let k = -1; k < 3; k++) { c.fillRect(70, y0 + k * 960, 90, 420); c.fillRect(W - 160, y0 + k * 960, 90, 420); } c.restore();
  if (p > .75) velo('#fff2c8', (p - .75) * 3.2);
}
const NO = []; for (let k = 0; k < 5; k++) { const n = lz(W / 2, H / 2), g = n.getContext('2d'), d = g.createImageData(W / 2, H / 2); let s = 1234 + k * 977; for (let i = 0; i < d.data.length; i += 4) { s = (Math.imul(s, 1103515245) + 12345) & 0x7fffffff; const v = 128 + ((s >> 16) & 255) / 255 * 90 - 45; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } g.putImageData(d, 0, 0); NO.push(n); }
export function grano(a, i) { c.save(); c.globalCompositeOperation = 'overlay'; c.globalAlpha = a; c.imageSmoothingEnabled = false; c.drawImage(NO[i % 5], 0, 0, W, H); c.restore(); }
export function vineta(a = .5) { rad(W / 2, H / 2, 1180, [[0, 'rgba(0,0,0,0)'], [.5, 'rgba(0,0,0,0)'], [1, `rgba(0,0,0,${a})`]]); }
export function esquinas(x0, y0, x1, y1, col = '#fff', l = 60, g = 7) { c.save(); c.strokeStyle = col; c.lineWidth = g; c.beginPath(); [[x0, y0, 1, 1], [x1, y0, -1, 1], [x0, y1, 1, -1], [x1, y1, -1, -1]].forEach(([x, y, a, d]) => { c.moveTo(x + a * l, y); c.lineTo(x, y); c.lineTo(x, y + d * l); }); c.stroke(); c.restore(); }
export function destello(x, y, r, col = '255,255,255', a = 1) { rad(x, y, r, [[0, `rgba(${col},${a})`], [.12, `rgba(${col},${.55 * a})`], [1, `rgba(${col},0)`]], 'screen'); }
/** Recorte por luz: deja solo lo oscuro (silueta) de la imagen; sirve para poner texto detrás. */
const SI = lz(W / 2, H / 2), si = SI.getContext('2d', { willReadFrequently: true });
export function silueta(dibuja, corte = 60, suave = 30, claro = false) { si.save(); si.setTransform(.5, 0, 0, .5, 0, 0); dibuja(si); si.restore(); const d = si.getImageData(0, 0, W / 2, H / 2), a = d.data; for (let i = 0; i < a.length; i += 4) { const v = a[i] * .3 + a[i + 1] * .59 + a[i + 2] * .11; a[i + 3] = 255 * cl(claro ? (v - corte) / suave : (corte + suave - v) / suave); } si.putImageData(d, 0, 0); return SI; }

// ---------- sombreadores (tubo, agua) ----------
const GC = lz(), gl = GC.getContext('webgl', { preserveDrawingBuffer: true, premultipliedAlpha: false }), PG = {};
const VS = 'attribute vec2 p;varying vec2 v;void main(){v=p*.5+.5;v.y=1.-v.y;gl_Position=vec4(p,0,1);}';
const FS = {
  tubo: `precision highp float;varying vec2 v;uniform sampler2D s;uniform float t,k;void main(){vec2 u=v*2.-1.;u*=1.+k*.09*dot(u.yx,u.yx)*vec2(1.,.55);vec2 w=u*.5+.5;if(w.x<0.||w.x>1.||w.y<0.||w.y>1.){gl_FragColor=vec4(0,0,0,1);return;}
   w.x+=k*.0016*sin(w.y*90.+t*40.);vec3 c=vec3(texture2D(s,w+vec2(.0022*k,0)).r,texture2D(s,w).g,texture2D(s,w-vec2(.0022*k,0)).b);
   c+=.35*k*texture2D(s,w+vec2(.004,0)).rgb*.5;float l=.80+.20*sin(w.y*1920.*1.05);c*=mix(1.,l,k);c*=1.+k*.10*sin(w.y*7.-t*9.);float e=smoothstep(0.,.05,w.x)*smoothstep(0.,.05,1.-w.x)*smoothstep(0.,.03,w.y)*smoothstep(0.,.03,1.-w.y);gl_FragColor=vec4(c*mix(1.,e,k),1);}`,
  agua: `precision highp float;varying vec2 v;uniform sampler2D s;uniform float t,k;void main(){vec2 w=v;w.x+=k*(.012*sin(v.y*22.+t*3.1)+.006*sin(v.y*51.-t*4.3));w.y+=k*(.006*sin(v.x*18.+t*2.3));gl_FragColor=vec4(texture2D(s,w).rgb,1);}`,
  trama: `precision highp float;varying vec2 v;uniform sampler2D s;uniform float t,k;uniform vec3 ca,cb;void main(){vec2 R=vec2(1080.,1920.);mat2 m=mat2(.8660,-.5,.5,.8660);vec2 g=m*(v*R)/k,i=floor(g)+.5;float e=0.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 q=i+vec2(x,y),p=(q*m)*k/R;vec2 pp=vec2(dot(q,vec2(m[0][0],m[0][1])),dot(q,vec2(m[1][0],m[1][1])))*k/R;float l=dot(texture2D(s,pp).rgb,vec3(.3,.59,.11));float r=sqrt(clamp(1.-l,0.,1.))*.80;e=max(e,smoothstep(r+.09,r-.09,length(g-q)));}gl_FragColor=vec4(mix(cb,ca,e),1);}`,
};
gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1); const tx = gl.createTexture();
export function filtro(n, k, t, o = {}) {
  if (k <= .01) return; if (!PG[n]) { const m = gl.createProgram(); [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS[n]]].forEach(([y, s]) => { const h = gl.createShader(y); gl.shaderSource(h, s); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(h)); gl.attachShader(m, h); }); gl.linkProgram(m); PG[n] = m; }
  const m = PG[n]; gl.useProgram(m); const f = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, f); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); const p = gl.getAttribLocation(m, 'p'); gl.enableVertexAttribArray(p); gl.vertexAttribPointer(p, 2, gl.FLOAT, false, 0, 0);
  gl.bindTexture(gl.TEXTURE_2D, tx); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, cv); [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR]].forEach(([a, z]) => gl.texParameteri(gl.TEXTURE_2D, a, z));
  gl.uniform1f(gl.getUniformLocation(m, 't'), t); gl.uniform1f(gl.getUniformLocation(m, 'k'), k); if (o.a) { gl.uniform3f(gl.getUniformLocation(m, 'ca'), ...o.a); gl.uniform3f(gl.getUniformLocation(m, 'cb'), ...o.b); } gl.viewport(0, 0, W, H); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.deleteBuffer(f);
  c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'copy'; c.drawImage(GC, 0, 0); c.restore();
}

// ---------- globo 3D (texturas NASA de three-globe) ----------
let R3, ES, CA, EA, AT, UN;
export async function globoListo() {
  R3 = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, alpha: true }); R3.setSize(W, H, false); R3.setClearColor(0, 0); ES = new THREE.Scene(); CA = new THREE.PerspectiveCamera(32, W / H, .01, 100);
  const L = new THREE.TextureLoader(), T = async n => { const x = await L.loadAsync('/nm/three-globe/example/img/' + n); x.anisotropy = 8; return x; };
  const [d, n, r, a] = await Promise.all(['earth-blue-marble.jpg', 'earth-night.jpg', 'earth-topology.png', 'earth-water.png'].map(T));
  UN = { d: { value: d }, n1: { value: n }, r: { value: r }, a: { value: a }, sol: { value: new THREE.Vector3(1, .3, .6) }, noche: { value: 0 }, tinte: { value: new THREE.Color(0, 0, 0) }, lum: { value: 1 } };
  EA = new THREE.Mesh(new THREE.SphereGeometry(1, 128, 96), new THREE.ShaderMaterial({
    uniforms: UN, vertexShader: 'varying vec2 u;varying vec3 n,w;void main(){u=uv;n=normalize(position);w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',
    fragmentShader: `varying vec2 u;varying vec3 n,w;uniform sampler2D d,n1,r,a;uniform vec3 sol,tinte;uniform float noche,lum;
    void main(){vec3 N=normalize(n);float e=1./2048.;float h0=texture2D(r,u).r,hx=texture2D(r,u+vec2(e,0)).r-h0,hy=texture2D(r,u+vec2(0,e)).r-h0;vec3 E=normalize(cross(vec3(0,1,0),N)),U=cross(N,E);vec3 M=normalize(N-(E*hx+U*hy)*5.);
    vec3 V=normalize(cameraPosition-w);float l=dot(M,normalize(sol)),dia=smoothstep(-.15,.35,dot(N,normalize(sol)))*(1.-noche);vec3 cd=texture2D(d,u).rgb*(.18+1.25*max(l,0.));float ag=texture2D(a,u).r;
    vec3 Hh=normalize(V+normalize(sol));cd+=ag*pow(max(dot(N,Hh),0.),90.)*.13*vec3(1.,.93,.8);vec3 k=texture2D(n1,u).rgb;vec3 cn=pow(k,vec3(1.5))*vec3(.55,.75,1.05)*1.15+vec3(.008,.016,.034);cn+=max(k.r-.62*k.b-.02,0.)*vec3(1.,.70,.34)*5.;
    vec3 col=mix(cn,cd,dia);float f=pow(1.-max(dot(N,V),0.),3.);col+=f*mix(vec3(.10,.20,.42),vec3(.30,.55,1.),dia);col=mix(col,col*.35+tinte*(.09+f*1.5+dot(col,vec3(.55))),step(.001,length(tinte)));gl_FragColor=vec4(pow(col*lum,vec3(1./1.15)),1.);}`,
  })); ES.add(EA);
  AT = new THREE.Mesh(new THREE.SphereGeometry(1.16, 96, 64), new THREE.ShaderMaterial({ side: THREE.BackSide, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { col: { value: new THREE.Color(.3, .55, 1) }, f: { value: 1 } }, vertexShader: 'varying vec3 n,w;void main(){n=normalize(normalMatrix*normal);w=(modelViewMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*vec4(w,1.);}', fragmentShader: 'varying vec3 n,w;uniform vec3 col;uniform float f;void main(){float i=pow(max(0.,dot(normalize(n),normalize(w))-.02),3.2);gl_FragColor=vec4(col*i*5.*f,i*f);}' })); ES.add(AT);
}
const xyz = (lo, la, r = 1) => { const p = (90 - la) * Math.PI / 180, t = (lo + 180) * Math.PI / 180; return new THREE.Vector3(-r * Math.sin(p) * Math.cos(t), r * Math.cos(p), r * Math.sin(p) * Math.sin(t)); };
/** Dibuja el globo mirando a (lon,lat) desde dist radios. o: noche 0..1, sol [lon,lat], tinte [r,g,b], cx/cy (centro 0..1), rot */
export function globo(lon, lat, dist, o = {}) {
  CA.position.copy(xyz(lon, lat, dist)); CA.up.set(0, 1, 0); CA.lookAt(0, 0, 0); if (o.rot) CA.rotateZ(o.rot); CA.setViewOffset(W, H, (.5 - (o.cx ?? .5)) * W, (.5 - (o.cy ?? .5)) * H, W, H); CA.updateMatrixWorld(); CA.updateProjectionMatrix();
  UN.noche.value = o.noche ?? 0; const s = o.sol ? xyz(o.sol[0], o.sol[1]) : CA.position.clone().normalize().add(new THREE.Vector3(.5, .6, 0)); UN.sol.value.copy(s); UN.tinte.value.setRGB(...(o.tinte || [0, 0, 0]), THREE.LinearSRGBColorSpace); UN.lum.value = o.lum ?? 1; AT.material.uniforms.col.value.setRGB(...(o.aire || [.28, .5, 1]), THREE.LinearSRGBColorSpace); AT.material.uniforms.f.value = o.halo ?? 1;
  R3.render(ES, CA); c.drawImage(R3.domElement, 0, 0);
}
export function proy(lo, la, alt = 0) { const p = xyz(lo, la, 1 + alt), o = CA.position, d = p.clone().sub(o), L = d.length(); d.normalize(); const B_ = o.dot(d), C = o.dot(o) - 1, D = B_ * B_ - C, k = -B_ - Math.sqrt(Math.max(D, 0)), oculto = D > 0 && k > 0 && k < L - 1e-3; const v = p.project(CA); return { x: (v.x * .5 + .5) * W, y: (-v.y * .5 + .5) * H, ve: !oculto }; }
/** Trayectoria sobre el globo de A a Z; p0..p1 = tramo visible; alt = altura máxima. */
export function ruta(A, Z, p0, p1, alt, col, g = 5, o = {}) {
  const a = xyz(...A), z = xyz(...Z), w = a.angleTo(z), n = o.n || 90, P = []; for (let i = 0; i <= n; i++) { const u = mix(p0, p1, i / n), v = a.clone().multiplyScalar(Math.sin((1 - u) * w) / Math.sin(w)).add(z.clone().multiplyScalar(Math.sin(u * w) / Math.sin(w))).normalize(); const la = 90 - Math.acos(cl(v.y, -1, 1)) * 180 / Math.PI, lo = Math.atan2(v.z, -v.x) * 180 / Math.PI - 180; P.push(proy(lo, la, alt * Math.sin(Math.PI * u) + (o.base || .002))); }
  c.save(); c.globalCompositeOperation = o.modo || 'lighter'; c.lineCap = 'round'; for (const [an, al] of (o.fino ? [[g, 1]] : [[g * 5, .10], [g * 2.4, .28], [g, 1]])) { c.lineWidth = an; for (let i = 0; i < n; i++) if (P[i].ve && P[i + 1].ve && !(o.raya && i % 6 > 3)) { c.globalAlpha = al * (o.cola ? cl(i / n * 1.15) : 1); c.strokeStyle = col; c.beginPath(); c.moveTo(P[i].x, P[i].y); c.lineTo(P[i + 1].x, P[i + 1].y); c.stroke(); } } c.restore(); return P[n];
}

// ---------- línea de tiempo ----------
export const PL = [];
/** plano(a,b,dibuja,{ent:[k,n],sal:[k,n],aj,claro}) — tiempos en segundos; dibuja(t,u,d) con u = segundos dentro del plano. */
export function plano(a, z, f, o = {}) { PL.push({ a, b: z, f, ...o }); }
function hoja(q_, sal) {                              // tapa de abajo hacia arriba y sigue de largo
  const y0 = sal ? H * (1 - q_) * 1.08 - 90 : -200, y1 = sal ? H + 200 : H * q_ * 1.08; c.save(); c.shadowColor = 'rgba(0,0,0,.55)'; c.shadowBlur = 60; c.fillStyle = '#efe7d6'; c.beginPath(); for (let i = 0; i <= 54; i++) { const x = i * 20.4 - 10; c.lineTo(x, y0 + (rnd(i) - .5) * 46 + (rnd(i * 3) - .5) * 18); } for (let i = 54; i >= 0; i--) { const x = i * 20.4 - 10; c.lineTo(x, y1 + (rnd(i + 90) - .5) * 46); } c.closePath(); c.fill(); if (AJ.hoja) { c.shadowColor = 'transparent'; c.clip(); const d = sal ? y0 : y1 - H; c.translate(540, 900 + d); c.rotate(-.06); c.scale(1.5, 1.5); c.globalAlpha = .9; c.drawImage(AJ.hoja, -500, -760); } c.restore();
}
function trans(k, q_, t, sal) {                        // q_: 1 en el corte, 0 lejos de él
  const e = sal ? q_ * q_ : Math.pow(q_, 1.6), s = sal ? -1 : 1;
  if (k === 'izq') barrido(720 * e, s * 520 * e); else if (k === 'der') barrido(720 * e, -s * 520 * e); else if (k === 'sube') barrido(1100 * e, s * 800 * e, true); else if (k === 'baja') barrido(1100 * e, -s * 800 * e, true);
  else if (k === 'zoom') zum(.55 * e); else if (k === 'luz') velo('#fff', e); else if (k === 'negro') velo('#000', e); else if (k === 'quema') quema(Math.pow(q_, .7), 3, t); else if (k === 'falla') { rebanadas(220 * e, t); croma(26 * e); } else if (k === 'hoja') hoja(q_, sal); else if (k === 'neg') { if (q_ > .4) niega(); } else if (k === 'golpe') { zum(.16 * e); sacude(34 * e, t); croma(12 * e); }
}
export const AJ = { grano: .16, vineta: .45, florece: .22, marca: '@juavxf' };
export async function cuadro(i) {
  const t = i / FPS + 1e-6, p = PL.find(p => t >= p.a - 1e-4 && t < p.b - 1e-4) || PL[PL.length - 1], u = t - p.a, d = p.b - p.a;
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.filter = 'none'; fondo('#000');
  await p.f(t, u, d); c.setTransform(1, 0, 0, 1, 0, 0);
  const a = { ...AJ, ...(p.aj || {}) }; if (a.florece) florece(a.florece); if (a.vineta) vineta(a.vineta);
  if (p.ent) { const n = p.ent[1] || 6, k = u * FPS; if (k < n) trans(p.ent[0], 1 - k / n, t, false); }
  if (p.sal) { const n = p.sal[1] || 4, k = (p.b - t) * FPS; if (k <= n) trans(p.sal[0], 1 - (k - 1) / n, t, true); }
  if (a.encima) a.encima(t);
  if (a.marca) letra(a.marca, 540, 262, 'i', 25, (typeof p.claro === 'function' ? p.claro(t) : p.claro) ? '#111' : '#fff', { a: .5 });
  if (a.grano) grano(a.grano, i);
}
export async function letras() { await Promise.all([['Poppins', 'poppins/files/poppins-latin-800-normal', 800], ['Poppins', 'poppins/files/poppins-latin-600-normal', 600], ['Poppins', 'poppins/files/poppins-latin-300-normal', 300], ['Inter Tight', 'inter-tight/files/inter-tight-latin-800-normal', 800], ['Inter Tight', 'inter-tight/files/inter-tight-latin-600-normal', 600], ['Instrument Serif', 'instrument-serif/files/instrument-serif-latin-400-italic', 400, 'italic'], ['Instrument Serif', 'instrument-serif/files/instrument-serif-latin-400-normal', 400], ['Playfair Display', 'playfair-display/files/playfair-display-latin-700-italic', 700, 'italic'], ['VT323', 'vt323/files/vt323-latin-400-normal', 400], ['InterCir', 'inter-tight/files/inter-tight-cyrillic-800-normal', 800]].map(async ([n, f, w, s = 'normal']) => { const k = new FontFace(n, `url(/nm/@fontsource/${f}.woff2)`, { weight: String(w), style: s }); document.fonts.add(await k.load()); })); }

// ---------- iconos (Tabler, MIT) ----------
const IC = {};
export async function iconos(l) { await Promise.all(l.map(async n => { const s = await (await fetch(`/nm/@tabler/icons/icons/${n.includes('/') ? n : 'outline/' + n}.svg`)).text(); IC[n] = [...s.matchAll(/<path[^>]*\sd="([^"]+)"/g)].map(m => m[1]).filter(d => !d.startsWith('M0 0h24')).map(d => { const e = document.createElementNS('http://www.w3.org/2000/svg', 'path'); e.setAttribute('d', d); return { p: new Path2D(d), l: e.getTotalLength() }; }); })); }
/** Icono de línea de lado s con brillo; p = trazo dibujado 0..1 */
export function icono(n, x, y, s, col = '#fff', o = {}) { c.save(); c.translate(x, y); c.rotate(o.rot || 0); c.scale(s / 24, s / 24); c.translate(-12, -12); c.globalAlpha = o.a ?? 1; c.lineCap = c.lineJoin = 'round'; c.lineWidth = o.g || 1.6; c.strokeStyle = c.fillStyle = col; if (o.brillo) { c.shadowColor = o.bcol || col; c.shadowBlur = o.brillo; }
  for (const k of IC[n]) { if ((o.p ?? 1) < 1) c.setLineDash([k.l * cl(o.p), 999]); if (o.lleno) c.fill(k.p); else { c.stroke(k.p); if (o.brillo) c.stroke(k.p); } } c.restore(); }

// ---------- fronteras de países sobre el globo (Natural Earth, dominio público) ----------
let FRO = [];
export async function mapaListo(res = '50m') {
  const T = await (await fetch(`/nm/world-atlas/countries-${res}.json`)).json(), { scale: [sx, sy], translate: [tx_, ty] } = T.transform;
  FRO = T.arcs.map(a => { let x = 0, y = 0; return a.map(([p, q_]) => { x += p; y += q_; const v = xyz(x * sx + tx_, y * sy + ty, 1.0015); return [v.x, v.y, v.z]; }); });
}
/** Dibuja las costas y fronteras del lado visible con la cámara del último globo(). */
export function fronteras(col, g = 2, a = 1) {
  const m = new THREE.Matrix4().multiplyMatrices(CA.projectionMatrix, CA.matrixWorldInverse).elements, o = CA.position, L = o.length(), cu = 1 / L; c.save(); c.globalAlpha = a; c.strokeStyle = col; c.lineWidth = g; c.lineJoin = 'round'; c.beginPath();
  for (const s of FRO) { let ab = false; for (const [x, y, z] of s) { if ((x * o.x + y * o.y + z * o.z) / L < cu * 1.002) { ab = false; continue; } const w = m[3] * x + m[7] * y + m[11] * z + m[15], X = ((m[0] * x + m[4] * y + m[8] * z + m[12]) / w * .5 + .5) * W, Y = (-(m[1] * x + m[5] * y + m[9] * z + m[13]) / w * .5 + .5) * H; if (ab) c.lineTo(X, Y); else c.moveTo(X, Y); ab = true; } } c.stroke(); c.restore();
}
/** Punto con ondas en un lugar del globo. */
export function marca(lo, la, t, col = '255,43,32', r = 16) { const p = proy(lo, la, .003); if (!p.ve) return p; for (let k = 0; k < 3; k++) { const u = ((t * .9 + k / 3) % 1); c.save(); c.globalAlpha = (1 - u) * .9; c.strokeStyle = `rgb(${col})`; c.lineWidth = 4; c.beginPath(); c.arc(p.x, p.y, r + u * r * 6, 0, 7); c.stroke(); c.restore(); } destello(p.x, p.y, r * 5, col, .9); c.fillStyle = '#fff'; c.beginPath(); c.arc(p.x, p.y, r * .6, 0, 7); c.fill(); return p; }
/** Estrellas y polvo en suspensión. */
export function estrellas(n = 220, t = 0, a = .9, s = 5) { c.save(); c.fillStyle = '#fff'; for (let i = 0; i < n; i++) { c.globalAlpha = a * (.25 + .75 * rnd(i + s)) * (.75 + .25 * Math.sin(t * 3 + i)); const r = .7 + 2 * Math.pow(rnd(i * 3 + s), 4); c.beginPath(); c.arc(rnd(i * 7 + s) * W, rnd(i * 13 + s) * H, r, 0, 7); c.fill(); } c.restore(); }
export function polvo(t, n = 46, col = '255,255,255', a = .5, vy = -26) { for (let i = 0; i < n; i++) { const z = .3 + rnd(i + 3) * 1.6, x = ((rnd(i) * W + t * 22 * z * (rnd(i + 8) - .5) * 2 + ruido(t * .4, i) * 40) % W + W) % W, y = ((rnd(i * 5) * H + t * vy * z) % H + H) % H; rad(x, y, 3 + 9 * z * rnd(i + 2), [[0, `rgba(${col},${a * (.3 + .7 * rnd(i + 5))})`], [1, `rgba(${col},0)`]], 'screen'); } }
/** Camino de esquinas redondeadas. */
export function caja(x, y, w, h, r, col, g) { c.beginPath(); c.roundRect(x, y, w, h, r); if (g) { c.strokeStyle = col; c.lineWidth = g; c.stroke(); } else { c.fillStyle = col; c.fill(); } }
/** Subtítulo de apoyo: frase corta en una línea, palabra a palabra. P = [[texto,tiempo],...] */
export function sub(t, P, y, o = {}) { bloque(t, [P.map(([s, a, k]) => [s, a, o.e || 'i', o.tam || 58, k || o.col || '#fff'])], { y, sombra: o.sombra ?? .75, max: o.max || 734 }); }
