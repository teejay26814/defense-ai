// Paper-collage engine. Every value is a function of time: window.renderAt(t, samples)
import * as T from '/three/three.module.js';
const Q = new URLSearchParams(location.search), W = +Q.get('w') || 540, H = Math.round(W*16/9);
const R = new T.WebGLRenderer({ preserveDrawingBuffer: true, antialias: false }); R.setSize(W, H); document.body.append(R.domElement);
R.shadowMap.enabled = true; R.shadowMap.type = T.PCFShadowMap;
export const scene = new T.Scene(), cam = new T.PerspectiveCamera(30, W/H, .05, 160);
const sun = new T.DirectionalLight(0xfff6ea, 3.1); sun.castShadow = true; sun.shadow.mapSize.set(1536, 1536); Object.assign(sun.shadow.camera, { left: -4, right: 4, top: 5, bottom: -5, near: .5, far: 24 }); sun.shadow.bias = -.0009; sun.shadow.normalBias = .004;
scene.add(sun, sun.target, new T.HemisphereLight(0xdfe6ee, 0x9a8468, 1.15)); scene.background = new T.Color(0x141110);

export const rng = s => () => (s = Math.imul(s ^ s >>> 15, 1 | s), s = s + Math.imul(s ^ s >>> 7, 61 | s) ^ s, ((s ^ s >>> 14) >>> 0)/4294967296);
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), seg = (t, a, b) => clamp((t - a)/(b - a)), ease = x => x*x*(3 - 2*x), mix = (a, b, k) => a + (b - a)*k, step = t => Math.floor(t*15 + 1e-4)/15;
const loader = new T.TextureLoader(); export const tex = {};
export const load = ns => Promise.all(ns.filter(n => !tex[n]).map(async n => { const x = tex[n] = await loader.loadAsync('/tex/' + n + '.png'); x.colorSpace = T.SRGBColorSpace; x.anisotropy = 4; }));
export let stage = scene; export const on = g => { stage = g; };
const bump = await loader.loadAsync('/tex/bump.png'); bump.wrapS = bump.wrapT = T.RepeatWrapping;

// one sheet of paper: slightly bent, bumpy, throws a shadow
export function sheet(name, w, { bend = .03, lift = .05, seed = 1, seg: n = 14, back, h, crop } = {}) {
  const im = tex[name].image, hh = h || w*im.height/im.width, g = new T.PlaneGeometry(w, hh, n, Math.round(n*1.3)), p = g.attributes.position, r = rng(seed*7919), a = r()*6, b = r()*6, k = r()*2 - 1;
  if (crop) { const uv = g.attributes.uv, k = hh/(w*im.height/im.width); for (let i = 0; i < uv.count; i++) uv.setY(i, 1 - (1 - uv.getY(i))*k); }
  const base = new Float32Array(p.array);
  for (let i = 0; i < p.count; i++) { const x = p.getX(i)/w*2, y = p.getY(i)/hh*2; p.setZ(i, bend*w*(.5*Math.sin(x*2.1 + a) + .5*Math.sin(y*2.4 + b)) + lift*w*(Math.max(0, x*y*Math.sign(k))**3 + .4*Math.max(0, -x*y*Math.sign(k))**4)); }
  g.computeVertexNormals(); const bm = bump.clone(); bm.repeat.set(w/1.1, hh/1.1); bm.needsUpdate = true;
  const M = (map, side) => new T.MeshStandardMaterial({ map: tex[map], bumpMap: bm, bumpScale: 1.6, roughness: .93, alphaTest: .5, side, shadowSide: T.DoubleSide });
  const o = new T.Group(), f = new T.Mesh(g, M(name, back ? T.FrontSide : T.DoubleSide)); f.receiveShadow = true; f.castShadow = !/H$|gash/.test(name); o.add(f);
  if (back) { const m = new T.Mesh(g, M(back, T.BackSide)); m.receiveShadow = true; o.add(m); }
  o.userData = { g, base, w, h: hh, f }; stage.add(o); return o;
}
export const put = (o, x, y, z, r = 0, rx = 0, ry = 0) => { o.position.set(x, y, z); o.rotation.set(rx, ry, r); return o; };

export const key = (t, K) => { let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const [a, b] = [K[i], K[i + 1]], k = ease(seg(t, a[0], b[0])); return a.slice(1).map((v, j) => mix(v, b[j + 1], k)); };
const v = new T.Vector3();
let view = () => [0, 0, 10.3, 0, 0, 0], pose = () => {};
// view(t) gives camera x y z, the point it looks at, the depth that is sharp, a shake and a tilt
export const start = (p, w, e) => { pose = p; view = w; each = e || each; window.ready = true; };
let each = () => {}; const aim = [0, 0, 1];
// the light follows the picture: x, y, and how many times wider than normal its shadows reach
export const light = (x = 0, y = 0, k = 1) => { if (aim[2] !== k) { const c = sun.shadow.camera; Object.assign(c, { left: -4*k, right: 4*k, top: 5*k, bottom: -5*k, near: .5*k, far: 24*k }); c.updateProjectionMatrix(); sun.shadow.normalBias = .004*k; } aim[0] = x; aim[1] = y; aim[2] = k; };
function setcam(t, lx, ly, jx, jy) {
  const [x, y, z, ax, ay, f, sh = 0, roll = 0] = view(t);
  cam.position.set(x + sh*.6, y + sh, z); cam.up.set(roll, 1, 0); cam.lookAt(ax + sh*.6, ay + sh, 0); cam.updateMatrixWorld(); const d = Math.max(.3, v.set(ax, ay, f).applyMatrix4(cam.matrixWorldInverse.copy(cam.matrixWorld).invert()).z*-1);
  cam.translateX(lx); cam.translateY(ly); cam.updateMatrixWorld(); cam.updateProjectionMatrix(); const e = cam.projectionMatrix.elements; e[8] = -e[0]*lx/d + jx*2/W; e[9] = -e[5]*ly/d + jy*2/H; cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
}
// ---- average many renders
const opt = { type: T.HalfFloatType, minFilter: T.NearestFilter, magFilter: T.NearestFilter }, one = new T.WebGLRenderTarget(W, H, opt), sum = new T.WebGLRenderTarget(W, H, { ...opt, depthBuffer: false });
const quad = new T.Scene(), qc = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1), vs = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', add = new T.ShaderMaterial({ uniforms: { m: { value: one.texture }, k: { value: 1 } }, vertexShader: vs, fragmentShader: 'uniform sampler2D m;uniform float k;varying vec2 u;void main(){gl_FragColor=vec4(min(texture2D(m,u).rgb,vec3(4.))*k,1.);}', blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneFactor, depthTest: false, depthWrite: false });
const fin = new T.ShaderMaterial({ uniforms: { m: { value: sum.texture }, s: { value: 0 }, f: { value: 1 } }, vertexShader: vs, fragmentShader: `uniform sampler2D m;uniform float s,f;varying vec2 u;float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23))+s)*43758.54);}
 void main(){vec3 c=texture2D(m,u).rgb*f;vec2 q=u-.5;c*=1.-.62*pow(length(q*vec2(.92,.80))*1.36,2.6);c=c*(1.+c*.10)/(1.+c*.24);c=pow(clamp(c,0.,1.),vec3(1./2.2));c=mix(c,c*c*(3.-2.*c),.42);c*=vec3(1.02,1.,.965);c+=(h(gl_FragCoord.xy)-.5)*.035;gl_FragColor=vec4(c,1.);}`, depthTest: false });
const mesh = new T.Mesh(new T.PlaneGeometry(2, 2), add); mesh.frustumCulled = false; quad.add(mesh); R.autoClear = false;
const hal = (i, b) => { let f = 1, r = 0; while (i > 0) { f /= b; r += f*(i % b); i = Math.floor(i/b); } return r; };
window.renderAt = (t, n = 8) => {
  R.setRenderTarget(sum); R.setClearColor(0, 0); R.clear(); pose(t); const a0 = hal(Math.round(t*30) + 1, 2)*6.28;
  for (let i = 0; i < n; i++) {
    const r = Math.sqrt((i + .5)/n), a = a0 + i*2.39996, tt = t + ((i*5 % n) + .5)/n*.5/30, b = a0 + i*2.39996*1.7, q = Math.sqrt((i*3 % n + .5)/n);
    setcam(tt, Math.cos(a)*r*.085, Math.sin(a)*r*.085, hal(i + 1, 2) - .5, hal(i + 1, 3) - .5);
    each(tt); sun.target.position.set(aim[0], aim[1], 0); sun.position.set(aim[0] + (-3.6 + .62*q*Math.cos(b))*aim[2], aim[1] + (4.9 + .62*q*Math.sin(b))*aim[2], 7.2*aim[2]); R.setRenderTarget(one); R.setClearColor(0x141110, 1); R.clear(); R.render(scene, cam);
    mesh.material = add; add.uniforms.k.value = 1/n; R.setRenderTarget(sum); R.render(quad, qc);
  }
  mesh.material = fin; fin.uniforms.s.value = (Math.round(t*30)*7.31) % 100; R.setRenderTarget(null); R.render(quad, qc);
};
window.grab = (q = .96) => R.domElement.toDataURL('image/jpeg', q).split(',')[1];
// ---- ways for paper to arrive
export const cal = (o, x, y, z, r = 0) => { o.userData.home = [x, y, z, r]; return o; };
export function slap(o, t, t0, from = 1.9) { const [x, y, z, r] = o.userData.home, s = step(t), k = seg(s, t0 - .20, t0); o.visible = s >= t0 - .20; const u = 1 - k*k, q = s > t0 ? .06*Math.exp(-(s - t0)*14)*Math.cos((s - t0)*30) : 0; return put(o, x + u*.35, y + u*.55, z + u*from, r + u*.55 + q, u*.55, -u*.35); }
// stands up like a pop-up book, hinged at its foot; down = the time it is knocked flat again
export function popup(o, t, t0, d = .34, down = 1e9) { const [x, y, z, r] = o.userData.home, h = o.userData.h/2, s = step(t), k = seg(s, t0, t0 + d), q = s > t0 + d ? .16*Math.exp(-(s - t0 - d)*7)*Math.cos((s - t0 - d)*17) - 0 : 0; let a = 1.5*(1 - ease(k)) + (k === 1 ? q - .16*Math.exp(-(s - t0 - d)*7)*.0 : 0); const f = seg(s, down, down + .34); a -= f*f*1.5; o.visible = s >= t0 && s < down + .5; return put(o, x, y - h + h*Math.cos(a), z + h*Math.sin(a), r, a); }
export function fall(o, t, t0, i = 0) { const f = step(t) - t0; if (f <= 0) return; o.position.y -= 5.2*f*f - 1.1*f; o.position.z += .9*f; o.position.x += Math.sin(i*2.4)*.45*f; o.rotation.z += Math.sin(i*1.7 + 1)*2.2*f; o.rotation.x += 3*f; if (f > 1.6) o.visible = false; }
export const shake = (t, hits, g = 1) => hits.reduce((a, h) => { const [q, b] = Array.isArray(h) ? h : [h, 1]; return t > q ? a + g*b*.010*Math.exp(-(t - q)*12)*Math.cos((t - q)*58) : a; }, 0);
export const word = (tag, n, w, x0, y, gap, z, seed) => { const r = rng(seed*31); return [...Array(n).keys()].map(i => cal(sheet(tag + i, w, { seed: seed + i, lift: .035, bend: .015 }), x0 + (i - (n - 1)/2)*gap, y + (r() - .5)*.13, z + .035*(i % 2), (r() - .5)*.24)); };
export { T };
