// Paper-collage engine. Every value is a function of time: window.renderAt(t, samples)
import * as T from '/three/three.module.js';
const Q = new URLSearchParams(location.search), W = +Q.get('w') || 540, H = Math.round(W*16/9);
const R = new T.WebGLRenderer({ preserveDrawingBuffer: true, antialias: false }); R.setSize(W, H); document.body.append(R.domElement);
R.shadowMap.enabled = true; R.shadowMap.type = T.PCFShadowMap;
const scene = new T.Scene(), cam = new T.PerspectiveCamera(30, W/H, .05, 60);
const sun = new T.DirectionalLight(0xfff6ea, 3.1); sun.castShadow = true; sun.shadow.mapSize.set(1536, 1536); Object.assign(sun.shadow.camera, { left: -4, right: 4, top: 5, bottom: -5, near: .5, far: 24 }); sun.shadow.bias = -.0009; sun.shadow.normalBias = .004;
scene.add(sun, sun.target, new T.HemisphereLight(0xdfe6ee, 0x9a8468, 1.15)); scene.background = new T.Color(0x141110);

const rng = s => () => (s = Math.imul(s ^ s >>> 15, 1 | s), s = s + Math.imul(s ^ s >>> 7, 61 | s) ^ s, ((s ^ s >>> 14) >>> 0)/4294967296);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), seg = (t, a, b) => clamp((t - a)/(b - a)), ease = x => x*x*(3 - 2*x), mix = (a, b, k) => a + (b - a)*k, step = t => Math.floor(t*15 + 1e-4)/15;
const loader = new T.TextureLoader(), tex = {};
const names = ['sheet', 'sheethole', 'piece', 'back', 'hand', 'man', 'front', 'news1', 'news2', 'news3', 'news4', 'red', 'tape', 'scrap0', 'scrap1', 'scrap2', 'scrap3', 'scrap4', ...[0, 1, 2, 3].flatMap(i => ['y' + i, 'p' + i]), ...[0, 1, 2, 3, 4, 5].map(i => 's' + i)];
await Promise.all(names.map(async n => { const x = tex[n] = await loader.loadAsync('/tex/' + n + '.png'); x.colorSpace = T.SRGBColorSpace; x.anisotropy = 4; }));
const bump = await loader.loadAsync('/tex/bump.png'); bump.wrapS = bump.wrapT = T.RepeatWrapping;

// one sheet of paper: slightly bent, bumpy, throws a shadow
function sheet(name, w, { bend = .03, lift = .05, seed = 1, seg: n = 14, back, h } = {}) {
  const im = tex[name].image, hh = h || w*im.height/im.width, g = new T.PlaneGeometry(w, hh, n, Math.round(n*1.3)), p = g.attributes.position, r = rng(seed*7919), a = r()*6, b = r()*6, k = r()*2 - 1;
  const base = new Float32Array(p.array);
  for (let i = 0; i < p.count; i++) { const x = p.getX(i)/w*2, y = p.getY(i)/hh*2; p.setZ(i, bend*w*(.5*Math.sin(x*2.1 + a) + .5*Math.sin(y*2.4 + b)) + lift*w*(Math.max(0, x*y*Math.sign(k))**3 + .4*Math.max(0, -x*y*Math.sign(k))**4)); }
  g.computeVertexNormals(); const bm = bump.clone(); bm.repeat.set(w/1.1, hh/1.1); bm.needsUpdate = true;
  const M = (map, side) => new T.MeshStandardMaterial({ map: tex[map], bumpMap: bm, bumpScale: 1.6, roughness: .93, alphaTest: .5, side, shadowSide: T.DoubleSide });
  const o = new T.Group(), f = new T.Mesh(g, M(name, back ? T.FrontSide : T.DoubleSide)); f.castShadow = f.receiveShadow = true; o.add(f);
  if (back) { const m = new T.Mesh(g, M(back, T.BackSide)); m.receiveShadow = true; o.add(m); }
  o.userData = { g, base, w, h: hh, f }; scene.add(o); return o;
}
const put = (o, x, y, z, r = 0, rx = 0, ry = 0) => { o.position.set(x, y, z); o.rotation.set(rx, ry, r); return o; };

// ---- the wall
put(sheet('red', 3.4, { bend: .004, lift: 0, seed: 1 }), 0, 0, -.17);
put(sheet('scrap4', 2.2, { seed: 2 }), -1.75, 2.5, -0.41, .5); put(sheet('scrap0', 2.6, { seed: 3 }), 1.75, 2.35, -0.39, -.3); put(sheet('scrap3', 1.7, { seed: 4 }), -1.8, -2.2, -0.39, .4); put(sheet('scrap1', 2.4, { seed: 5 }), 1.6, -2.6, -0.41, .2);
put(sheet('news1', 2.9, { seed: 6, bend: .02 }), -1.95, .9, -0.33, .13); put(sheet('news3', 2.9, { seed: 7, bend: .02 }), 1.95, -.6, -0.32, -.10); put(sheet('news2', 2.8, { seed: 8, bend: .02 }), 1.55, 3.1, -0.34, .16); put(sheet('news4', 2.8, { seed: 9, bend: .02 }), -1.5, -3.0, -0.34, -.18); put(sheet('news2', 2.8, { seed: 19, bend: .02 }), 3.4, 1.8, -0.37, -.2); put(sheet('news3', 2.8, { seed: 18, bend: .02 }), -3.6, -1.4, -0.37, .2); put(sheet('news1', 2.8, { seed: 17, bend: .02 }), .6, 4.6, -0.37, -.1); put(sheet('news4', 2.8, { seed: 16, bend: .02 }), 1.4, -4.3, -0.37, .1);
put(sheet('front', 3.7, { seed: 10, bend: .007, lift: .016, seg: 24 }), 0, -.10, -.05, 0);
put(sheet('scrap2', .9, { seed: 12, lift: .1 }), -1.42, -1.55, .02, .7); put(sheet('scrap0', .75, { seed: 13, lift: .1 }), 1.42, 1.35, .02, -.5); put(sheet('scrap1', .7, { seed: 14, lift: .1 }), -1.45, 1.05, .03, 1.2);

// ---- things that move
const PW = 2.3, PH = PW*1640/1252;
const whole = sheet('sheet', PW, { seed: 20, bend: .003, lift: .012, seg: 20 }), hole = sheet('sheethole', PW, { seed: 20, bend: .003, lift: .012, seg: 20 }), piece = sheet('piece', PW, { seed: 20, bend: 0, lift: 0, seg: 54, back: 'back' });
const tapes = [[-.98, 1.42, .75], [1.0, 1.44, -.72]].map(([x, y, r], i) => { const o = sheet('tape', .62, { seed: 30 + i, lift: .02 }); o.userData.r = [x, y, r]; o.userData.f.material.transparent = true; return o; });
const man = sheet('man', .72, { seed: 40, bend: .02 });
const HS = 1.75, hand = new T.Group(), hm = sheet('hand', HS, { seed: 41, bend: .02 }); hand.add(hm); scene.add(hand);
{ const px = HS/1260, gx = 850, gy = 205; hm.position.set((630 - gx)*px, (gy - 900)*px, 0); const cuff = sheet('scrap2', 1.0, { seed: 42, h: .62 }), sl = sheet('scrap1', 1.9, { seed: 43, h: 1.25 }), dx = (150 - gx)*px, dy = (gy - 1560)*px; hand.add(cuff, sl); put(cuff, dx + .02, dy + .02, .03, -.92); put(sl, dx - .62, dy - .80, .07, .92); }
const word = (tag, n, w, y, gap, x0, seed) => [...Array(n).keys()].map(i => { const o = sheet(tag + i, w, { seed: seed + i, lift: .035, bend: .015 }), r = rng(seed*31 + i*7); o.userData.home = [x0 + i*gap, y + (r() - .5)*.12, .10 + .035*(i % 2), (r() - .5)*.26]; return o; });
const year = word('y', 4, .82, 1.93, .56, -.92, 50), price = word('p', 4, .84, -1.95, .55, -1.20, 60), gone = word('s', 6, .70, -1.96, .455, -1.14, 70);
const YT = [1.02, 1.16, 1.50, 1.64], PT = [7.42, 5.52, 6.62, 6.90], ST = [12.54, 12.60, 12.66, 12.72, 12.78, 12.84];
const T_SHEET = 8.78, PULL = [10.42, 10.74, 11.06, 11.36], T_FLY = 11.62, DIVE = 13.55;
const bits = [...Array(22).keys()].map(i => { const r = rng(900 + i*13), o = sheet(['scrap2', 'back', 'scrap1', 'back'][i % 4], .10 + .13*r(), { seed: 80 + i, seg: 3, bend: .12 }); const k = i % 4; o.userData.b = { t: PULL[k] + .03 + r()*.08, x: mix(.72, -.62, (k + r())/4), y: mix(1.15, -.95, (k + r())/4), vx: (r() - .5)*1.7, vy: .4 + r()*1.3, vz: .8 + r()*1.7, w: [(r() - .5)*13, (r() - .5)*13, (r() - .5)*13] }; return o; });

function slap(o, t, t0, from = 1.9) { // drops on, hits, settles
  const [x, y, z, r] = o.userData.home, s = step(t), k = seg(s, t0 - .20, t0); o.visible = s >= t0 - .20; const u = 1 - k*k, q = s > t0 ? .06*Math.exp(-(s - t0)*14)*Math.cos((s - t0)*30) : 0;
  put(o, x + u*.35, y + u*.55, z + u*from, r + u*.55 + q, u*.55, -u*.35);
}
// peel: the paper past the tear rolls round a cylinder and lifts, showing its white back
const UX = -.62, UY = -.785;
function peelAt(x, y, F, rad) { const s = x*UX + y*UY, k = F - s; if (k <= 0) return [x, y, 0]; const m = 2.45, th = Math.min(k/rad, m), ex = Math.max(0, k - m*rad), ns = F - rad*Math.sin(th) - ex*Math.cos(m), z = rad*(1 - Math.cos(th)) + ex*Math.sin(m), d = ns - s; return [x + d*UX, y + d*UY, z]; }
function peel(F, rad) { const { g, base, f } = piece.userData, p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = base[3*i], y = base[3*i + 1], [a, b, c] = peelAt(x, y, F, rad); p.setXYZ(i, a, b, c + .010*Math.sin(x*5 + y*3)*clamp(c*4)); } p.needsUpdate = true; g.computeVertexNormals(); }

function pose(t) {
  const s = step(t);
  year.forEach((o, i) => slap(o, t, YT[i])); price.forEach((o, i) => { slap(o, t, PT[i]); const f = s - T_SHEET - .02*i; if (f > 0) { o.position.y -= 5.2*f*f - 1.1*f; o.position.z += .9*f; o.position.x += (i - 1.5)*.35*f; o.rotation.z += (i - 1.4)*2.2*f; o.rotation.x += 3*f; } }); gone.forEach((o, i) => slap(o, t, ST[i], 1.6));
  // the sheet lands
  const k = seg(s, T_SHEET - .27, T_SHEET), u = 1 - k*k, rip = s >= PULL[0]; whole.visible = s >= T_SHEET - .27 && !rip; hole.visible = rip; piece.visible = rip && s < 12.6; const Y = .0;
  put(whole, u*.5, Y + u*1.2, .06 + u*3.4, u*.32, u*.7, -u*.3); put(hole, 0, Y, .06);
  tapes.forEach((o, i) => { const [x, y, r] = o.userData.r, a = T_SHEET + .28 + i*.2; o.userData.home = [x, Y + y, .10, r]; slap(o, t, a, 1.2); });
  // the rip
  let P = 0; const hold = [.16, .40, .66, 1.0]; PULL.forEach((a, i) => { const q = seg(s, a, a + .17); P += ((hold[i]) - (i ? hold[i - 1] : 0))*(1 - (1 - q)**2); });
  const F = mix(-1.55, 1.95, P), rad = .17 + .10*P, fly = seg(s, T_FLY, T_FLY + .62), fe = fly*fly; if (piece.visible) peel(F, rad);
  put(piece, 0 - fe*.9, Y + .35*fe, .075 + fe*9.6, fe*.8, -fe*.7, fe*.5);
  const [gx, gy, gz] = peelAt(.60, .98, F, rad), reach = 1 - ease(seg(s, PULL[0] - .5, PULL[0] - .06)); hand.visible = s >= PULL[0] - .5 && s < 12.6;
  put(hand, gx + reach*2.4 - fe*.9, Y + gy - reach*1.7 + .3*fe, .16 + gz + reach*.8 + fe*9.6, 1.36 - .22*P + reach*.3 + fe*.5, 0, 0);
  // the man looking at it
  const mi = ease(seg(s, .9, 1.7)), hop = Math.max(0, Math.sin(seg(s, T_SHEET + .02, T_SHEET + .34)*Math.PI))*.16, out = seg(s, 11.05, 11.5); man.visible = s < 11.55; put(man, 1.17 + (1 - mi)*1.4 + out*out*1.7, -1.72 + hop + .25*Math.sin(out*3.1), .55, -.03 + .03*Math.sin(s*2.2) - out*.7 + hop*.5);
  bits.forEach(o => { const b = o.userData.b, d = s - b.t; o.visible = d > 0 && d < 1.7; put(o, b.x + b.vx*d, b.y + b.vy*d - 3.6*d*d, .2 + b.vz*d, b.w[2]*d, b.w[0]*d, b.w[1]*d); });
}
const key = (t, K) => { let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const [a, b] = [K[i], K[i + 1]], k = ease(seg(t, a[0], b[0])); return a.slice(1).map((v, j) => mix(v, b[j + 1], k)); };
// time, x, y, z of the camera, x, y it looks at, focus depth (z of the sharp plane)
const CAM = [[0, 1.25, -1.35, 4.6, .15, -.25, 0], [2.7, .10, .10, 10.4, 0, .02, 0], [8.5, -.18, .02, 9.9, 0, 0, 0], [10.2, -.05, .16, 9.0, 0, .16, .05], [11.7, .10, .0, 10.6, 0, 0, .1], [DIVE, 0, 0, 10.3, 0, 0, 0], [14.4, 0, .05, .9, 0, .05, -.3]];
const v = new T.Vector3();
function setcam(t, lx, ly, jx, jy) {
  let [x, y, z, ax, ay, f] = key(t, CAM); if (t > DIVE) { const k = seg(t, DIVE, 14.4); z = mix(10.3, .9, k*k); }
  let sh = 0; [...YT, ...PT, ...ST.slice(0, 1)].forEach(a => { if (t > a) sh += .010*Math.exp(-(t - a)*13)*Math.cos((t - a)*62); }); if (t > T_SHEET) sh += .045*Math.exp(-(t - T_SHEET)*10)*Math.cos((t - T_SHEET)*52); PULL.forEach(a => { if (t > a) sh += .018*Math.exp(-(t - a)*11)*Math.cos((t - a)*47); });
  cam.position.set(x + sh*.6, y + sh, z); cam.up.set(.02*Math.sin(t*.5) + (t < 2.7 ? .10*(1 - ease(t/2.7)) : 0), 1, 0); cam.lookAt(ax + sh*.6, ay + sh, 0); cam.updateMatrixWorld(); const d = Math.max(.3, v.set(ax, ay, f).applyMatrix4(cam.matrixWorldInverse.copy(cam.matrixWorld).invert()).z*-1);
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
    sun.position.set(-3.6 + .62*q*Math.cos(b), 4.9 + .62*q*Math.sin(b), 7.2); R.setRenderTarget(one); R.setClearColor(0x141110, 1); R.clear(); R.render(scene, cam);
    mesh.material = add; add.uniforms.k.value = 1/n; R.setRenderTarget(sum); R.render(quad, qc);
  }
  mesh.material = fin; fin.uniforms.s.value = (Math.round(t*30)*7.31) % 100; R.setRenderTarget(null); R.render(quad, qc);
};
window.grab = (q = .96) => R.domElement.toDataURL('image/jpeg', q).split(',')[1];
window.ready = true;
