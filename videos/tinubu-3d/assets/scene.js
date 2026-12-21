// The 3D Tinubu meme: Tolu walks to a Lagos rice stall, the price climbs, he screams.
// `poseAt(t)` is the only thing that moves anything; it reads nothing but `t`.
import { T, MOUTH, RISE_T, RISE_V } from "./timing.js";

export const DURATION = T.END;

const SKIN = "#7d4a2b", SKIN_DARK = "#5c351e", HAIR = "#1c1a20", INK = "#1d1d2b", SHIRT = "#f3f5fa";

function rng(seed) {
  let s = seed >>> 0;
  return () => {
    s = (s + 0x6d2b79f5) >>> 0;
    let t = s;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const clamp01 = (x) => Math.min(1, Math.max(0, x));
const smooth = (x) => { x = clamp01(x); return x * x * (3 - 2 * x); };
const lerp = (a, b, k) => a + (b - a) * k;
const lerp3 = (a, b, k) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)];
// deterministic shake from a hash of the frame index
function shake(t, amp) {
  const f = Math.floor(t * 20);
  const h = (n) => { const x = Math.sin(n * 127.1 + f * 311.7) * 43758.5453; return x - Math.floor(x) - 0.5; };
  return [h(1) * amp, h(2) * amp, h(3) * amp * 0.3];
}

export function createScene(THREE, { aspect }) {
  const scene = new THREE.Scene();
  scene.background = new THREE.Color("#9fd0f5");
  scene.fog = new THREE.Fog("#cfe6f7", 18, 42);
  const camera = new THREE.PerspectiveCamera(34, aspect, 0.05, 120);

  const mat = (color, roughness = 0.6, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness, ...extra });
  const skin = new THREE.MeshPhysicalMaterial({ color: SKIN, roughness: 0.5, clearcoat: 0.25, clearcoatRoughness: 0.6, sheen: 0.3, sheenColor: new THREE.Color("#a06a48") });
  const skinDark = mat(SKIN_DARK, 0.6);
  const hair = mat(HAIR, 0.95), hairBump = mat("#2a2730", 0.9);
  const white = mat("#ffffff", 0.25), iris = mat("#3a2214", 0.3), pupil = mat("#0d0d12", 0.2);
  const shirt = mat(SHIRT, 0.7), shirtShade = mat("#dfe4ee", 0.75);
  const trousers = mat("#24304f", 0.8), shoe = mat("#f5f7fb", 0.5), sole = mat("#2557d6", 0.6);
  const lip = mat("#4a1d1f", 0.45), mouthIn = mat("#2a0e10", 0.7), tongue = mat("#b5544f", 0.5);
  const silver = new THREE.MeshStandardMaterial({ color: "#eef4ff", metalness: 0.1, roughness: 0.15, emissive: "#55606e" });
  const water = new THREE.MeshPhysicalMaterial({ color: "#8fd3ff", roughness: 0.05, clearcoat: 1, transparent: true, opacity: 0.92 });

  let castOn = true;
  function add(parent, geometry, material, x = 0, y = 0, z = 0, sx = 1, sy = 1, sz = 1) {
    const m = new THREE.Mesh(geometry, material);
    m.position.set(x, y, z); m.scale.set(sx, sy, sz);
    m.castShadow = castOn; m.receiveShadow = true;
    parent.add(m);
    return m;
  }
  const group = (parent, x = 0, y = 0, z = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); parent.add(g); return g; };
  const sphere = (r, w = 40, h = 28) => new THREE.SphereGeometry(r, w, h);
  const capsule = (r, l) => new THREE.CapsuleGeometry(r, l, 8, 24);

  // ======================= TOLU =======================
  const tolu = group(scene);
  tolu.scale.setScalar(0.75);
  const body = group(tolu, 0, 1.0, 0);          // hips at y = 1.0 (local), legs below

  function makeLeg(side) {
    const hip = group(body, 0.24 * side, 0.05, 0);
    add(hip, capsule(0.15, 0.3), trousers, 0, -0.25, 0);
    const knee = group(hip, 0, -0.5, 0);
    add(knee, sphere(0.14), trousers);
    add(knee, capsule(0.13, 0.3), trousers, 0, -0.24, 0);
    const ankle = group(knee, 0, -0.46, 0);
    add(ankle, sphere(0.14, 24, 16), shoe, 0, -0.03, 0.08, 0.9, 0.55, 1.45);
    add(ankle, new THREE.BoxGeometry(0.24, 0.04, 0.42), sole, 0, -0.09, 0.08);
    return { hip, knee, ankle };
  }
  const legL = makeLeg(-1), legR = makeLeg(1);

  const torso = group(body, 0, 0, 0);
  add(torso, capsule(0.5, 0.5), shirt, 0, 0.72, 0, 1.25, 1, 0.75);
  const collarGeo = new THREE.BoxGeometry(0.24, 0.05, 0.2);
  const cl = add(torso, collarGeo, shirt, -0.15, 1.42, 0.3); cl.rotation.set(0.5, 0.35, -0.55);
  const cr = add(torso, collarGeo, shirt, 0.15, 1.42, 0.3); cr.rotation.set(0.5, -0.35, 0.55);
  add(torso, new THREE.ConeGeometry(0.14, 0.3, 24), skinDark, 0, 1.34, 0.33, 1, 1, 0.4).rotation.x = Math.PI;
  [1.08, 0.82, 0.56].forEach((y) => (add(torso, new THREE.CylinderGeometry(0.026, 0.026, 0.02, 16), shirtShade, 0, y, 0.38).rotation.x = Math.PI / 2));

  function makeArm(side) {
    const shoulder = group(torso, 0.68 * side, 1.2, 0);
    add(shoulder, sphere(0.19), shirt);
    add(shoulder, capsule(0.16, 0.46), shirt, 0, -0.32, 0);
    const elbow = group(shoulder, 0, -0.64, 0);
    add(elbow, sphere(0.155), shirt);
    add(elbow, capsule(0.14, 0.42), shirt, 0, -0.28, 0);
    add(elbow, new THREE.CylinderGeometry(0.15, 0.15, 0.06, 24), shirtShade, 0, -0.52, 0);
    const wrist = group(elbow, 0, -0.58, 0);
    add(wrist, sphere(0.125), skin, 0, -0.1, 0, 0.95, 1.1, 0.62);
    [-0.06, -0.02, 0.02, 0.06].forEach((fx, i) => (add(wrist, capsule(0.03, 0.1 + (i === 1 || i === 2 ? 0.03 : 0)), skin, fx, -0.24, 0).rotation.z = fx * 1.2));
    add(wrist, capsule(0.032, 0.08), skin, -0.1 * side, -0.12, 0.05).rotation.z = 0.9 * side;
    return { shoulder, elbow, wrist };
  }
  const armL = makeArm(-1), armR = makeArm(1);

  add(torso, new THREE.CylinderGeometry(0.16, 0.19, 0.4, 32), skin, 0, 1.55, 0);
  castOn = false;
  const head = group(torso, 0, 2.15, 0);
  add(head, sphere(0.56, 64, 48), skin, 0, 0, 0, 0.92, 1.12, 0.92);
  [-1, 1].forEach((s) => { add(head, sphere(0.11), skin, 0.5 * s, -0.02, -0.02, 0.5, 1, 0.8); add(head, sphere(0.028), silver, 0.53 * s, -0.12, 0.02); });
  const cap = add(head, new THREE.SphereGeometry(0.585, 64, 32, 0, Math.PI * 2, 0, Math.PI * 0.43), hair, 0, 0.03, -0.01, 0.93, 1.1, 0.95);
  cap.rotation.x = -0.32;
  const r = rng(11);
  for (let i = 0; i < 260; i++) {
    const th = r() * Math.PI * 0.4, ph = r() * Math.PI * 2;
    const v = new THREE.Vector3(Math.sin(th) * Math.cos(ph), Math.cos(th), Math.sin(th) * Math.sin(ph)).applyAxisAngle(new THREE.Vector3(1, 0, 0), -0.32);
    add(head, sphere(0.045 + r() * 0.03, 10, 8), r() > 0.5 ? hair : hairBump, v.x * 0.545, v.y * 0.645 + 0.03, v.z * 0.555 - 0.01);
  }
  const browGeo = new THREE.TorusGeometry(0.13, 0.022, 10, 32, Math.PI * 0.6);
  const brows = [-1, 1].map((s) => add(head, browGeo, hair, 0.19 * s, 0.12, 0.47));
  const eyes = [-1, 1].map((s) => {
    const g = group(head, 0.19 * s, 0.06, 0.43);
    const ball = group(g);
    add(ball, sphere(0.1), white, 0, 0, 0, 1.15, 0.85, 0.6);
    const look = group(ball);
    add(look, sphere(0.055), iris, 0.01 * s, -0.005, 0.045, 1, 1, 0.5);
    add(look, sphere(0.03), pupil, 0.01 * s, -0.005, 0.07, 1, 1, 0.4);
    add(look, sphere(0.012), new THREE.MeshBasicMaterial({ color: "#ffffff" }), 0.03 * s, 0.025, 0.085);
    const lid = add(g, new THREE.SphereGeometry(0.108, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.5), skin, 0, 0.0, 0, 1.18, 0.92, 0.68);
    const wet = add(g, new THREE.TorusGeometry(0.085, 0.012, 8, 24, Math.PI * 0.8), water, 0, -0.045, 0.045, 1.2, 0.5, 1);
    wet.rotation.z = Math.PI * 1.1;
    return { ball, look, lid, wet };
  });
  add(head, sphere(0.1), skin, 0, -0.1, 0.5, 1.35, 0.9, 0.8);
  add(head, sphere(0.065), skin, 0, -0.01, 0.5, 0.75, 1.35, 0.8);
  [-1, 1].forEach((s) => add(head, sphere(0.026), skinDark, 0.06 * s, -0.13, 0.555));
  const mus = add(head, new THREE.TorusGeometry(0.2, 0.012, 8, 32, Math.PI * 0.55), hair, 0, -0.39, 0.5, 1, 0.7, 1);
  mus.rotation.z = Math.PI * 0.225;
  const mouth = group(head, 0, -0.3, 0.49);
  const mSmile = group(mouth);
  add(mSmile, new THREE.SphereGeometry(0.17, 48, 24, 0, Math.PI * 2, Math.PI * 0.5, Math.PI * 0.5), mouthIn, 0, 0.03, -0.02, 1.1, 0.6, 0.4);
  add(mSmile, new THREE.SphereGeometry(0.15, 48, 16, 0, Math.PI * 2, Math.PI * 0.5, Math.PI * 0.16), white, 0, 0.075, 0.0, 1.12, 0.9, 0.42);
  add(mSmile, new THREE.TorusGeometry(0.18, 0.024, 12, 48, Math.PI), lip, 0, 0.04, 0, 1.05, 0.62, 0.7).rotation.z = Math.PI;
  const mFlat = group(mouth);
  add(mFlat, capsule(0.022, 0.2), lip, 0, 0.02, 0.01).rotation.z = Math.PI / 2;
  const mO = group(mouth);
  add(mO, sphere(0.09), mouthIn, 0, -0.01, -0.02, 0.85, 1.1, 0.4);
  add(mO, new THREE.TorusGeometry(0.085, 0.014, 10, 32), lip, 0, -0.01, 0.0, 0.9, 1.15, 0.5);
  const mScream = group(mouth, 0, 0.02, 0);
  add(mScream, sphere(0.17), mouthIn, 0, -0.05, -0.03, 1.0, 1.0, 0.42);
  add(mScream, new THREE.SphereGeometry(0.15, 40, 12, 0, Math.PI * 2, 0, Math.PI * 0.2), white, 0, -0.02, -0.01, 1.05, 0.9, 0.45);
  add(mScream, sphere(0.08), tongue, 0, -0.15, 0.0, 1.3, 0.5, 0.5);
  add(mScream, new THREE.TorusGeometry(0.165, 0.012, 10, 48), lip, 0, -0.05, 0.0, 1.0, 1.0, 0.5);
  const goatee = add(head, sphere(0.1, 32, 16), hair, 0, -0.5, 0.33, 0.95, 0.62, 0.42);
  goatee.rotation.x = 0.55;
  const tear = group(head, -0.29, 0.02, 0.45);
  add(tear, sphere(0.035), water, 0, 0, 0, 1, 1.25, 1);
  add(tear, new THREE.ConeGeometry(0.03, 0.06, 16), water, 0, 0.05, 0);
  castOn = true;

  // ======================= THE WORLD =======================
  const wood = mat("#8a5a36", 0.75), woodLight = mat("#a56d43", 0.7);
  function stripeTexture(scallop) {
    const c = document.createElement("canvas"); c.width = 1024; c.height = scallop ? 256 : 512;
    const g = c.getContext("2d");
    const band = scallop ? 150 : c.height;
    for (let i = 0; i < 16; i++) { g.fillStyle = i % 2 ? "#f5f7fb" : "#2557d6"; g.fillRect(i * 64, 0, 64, band); }
    if (scallop) for (let i = 0; i < 16; i++) { g.fillStyle = i % 2 ? "#f5f7fb" : "#2557d6"; g.beginPath(); g.arc(i * 64 + 32, band, 32, 0, Math.PI); g.fill(); }
    const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; return tex;
  }
  function labelTexture(text, { w = 512, h = 256, bg = "#ffffff", color = "#10131f", size = 120 } = {}) {
    const c = document.createElement("canvas"); c.width = w; c.height = h;
    const g = c.getContext("2d");
    const draw = (t, col) => {
      g.fillStyle = bg; g.fillRect(0, 0, w, h);
      g.fillStyle = col; g.font = `900 ${size}px Arial Black, Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
      g.fillText(t, w / 2, h / 2 + 6);
    };
    draw(text, color);
    const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
    return { tex, set(t, col) { draw(t, col); tex.needsUpdate = true; } };
  }

  const ground = add(scene, new THREE.PlaneGeometry(80, 80), mat("#c8a77d", 0.95));
  ground.rotation.x = -Math.PI / 2;
  const road = add(scene, new THREE.PlaneGeometry(3.4, 40), mat("#b99467", 0.95), 0, 0.005, 16);
  road.rotation.x = -Math.PI / 2;
  const pr = rng(9);
  for (let i = 0; i < 160; i++) {
    const p = add(scene, new THREE.CircleGeometry(0.03 + pr() * 0.05, 10), mat(pr() > 0.5 ? "#a8835a" : "#d9bf95", 1), (pr() - 0.5) * 3.2, 0.01, 1.5 + pr() * 22);
    p.rotation.x = -Math.PI / 2;
  }

  // the rice stall
  const stall = group(scene, 0.2, 0, 0);
  add(stall, new THREE.BoxGeometry(4, 1.1, 0.9), wood, 0, 0.55, 0);
  add(stall, new THREE.BoxGeometry(4.2, 0.1, 1.1), woodLight, 0, 1.15, 0);
  [-1.95, 1.95].forEach((x) => [-0.5, 0.5].forEach((z) => add(stall, new THREE.CylinderGeometry(0.06, 0.06, 3.2, 12), wood, x, 1.6, z)));
  add(stall, new THREE.BoxGeometry(4.4, 0.06, 1.8), new THREE.MeshStandardMaterial({ map: stripeTexture(false), roughness: 0.7 }), 0, 3.22, 0);
  const valMat = new THREE.MeshStandardMaterial({ map: stripeTexture(true), roughness: 0.7, alphaTest: 0.5, side: THREE.DoubleSide, transparent: true });
  [0.9, -0.9].forEach((z) => add(stall, new THREE.PlaneGeometry(4.4, 0.55), valMat, 0, 2.93, z));
  add(stall, new THREE.CylinderGeometry(0.42, 0.32, 0.26, 24), mat("#c98b4a", 0.8), -1.45, 1.33, 0);
  const tr = rng(5);
  for (let i = 0; i < 12; i++) add(stall, sphere(0.1, 20, 14), mat("#d9302c", 0.35), -1.45 + (tr() - 0.5) * 0.55, 1.5 + tr() * 0.12, (tr() - 0.5) * 0.45);
  // the rice sack and its double-sided price tag
  const sack = group(stall, 0.75, 1.2, 0.05);
  add(sack, capsule(0.42, 0.45), mat("#efe9db", 0.95), 0, 0.6, 0, 1, 1, 0.8);
  add(sack, new THREE.CylinderGeometry(0.18, 0.3, 0.2, 24), mat("#e2dccb", 0.95), 0, 1.32, 0);
  const band = labelTexture("RICE 50KG", { w: 512, h: 128, bg: "#e03131", color: "#ffffff", size: 72 });
  [1, -1].forEach((d) => { const b = add(sack, new THREE.PlaneGeometry(0.72, 0.18), new THREE.MeshStandardMaterial({ map: band.tex, roughness: 0.8 }), 0, 0.92, 0.345 * d); if (d < 0) b.rotation.y = Math.PI; });
  const price = labelTexture("N28,000");
  const tag = group(sack, 0, 0.52, 0);
  const tagMat = new THREE.MeshStandardMaterial({ map: price.tex, roughness: 0.6 });
  const tagFace = mat("#ffffff");
  const faces = [tagFace, tagFace, tagFace, tagFace, tagMat, tagMat];
  add(tag, new THREE.BoxGeometry(0.66, 0.32, 0.02), faces, 0, 0, 0.36);
  add(tag, new THREE.BoxGeometry(0.66, 0.32, 0.02), faces, 0, 0, -0.36);

  // the street: stalls, umbrellas, people, buildings
  const colors = ["#e03131", "#ffd166", "#2b9348", "#2557d6", "#e8590c"];
  const sr = rng(21);
  for (let i = 0; i < 12; i++) {
    const side = i % 2 ? 1 : -1, z = 3 + Math.floor(i / 2) * 3.6, x = side * (3.0 + sr() * 0.6);
    const s = group(scene, x, 0, z);
    add(s, new THREE.BoxGeometry(1.6, 0.9, 0.9), wood, 0, 0.45, 0);
    add(s, new THREE.SphereGeometry(1.1, 32, 12, 0, Math.PI * 2, 0, Math.PI / 2), mat(colors[i % 5], 0.6), 0, 2.3, 0, 1, 0.42, 1);
    add(s, new THREE.CylinderGeometry(0.04, 0.04, 2.3, 8), mat(INK), 0, 1.15, 0);
    for (let k = 0; k < 6; k++) add(s, sphere(0.1, 14, 10), mat(colors[(i + k) % 5], 0.5), (sr() - 0.5) * 1.2, 0.98, (sr() - 0.5) * 0.5);
    if (sr() > 0.35) {
      const pz = z + (sr() - 0.5) * 2, px = side * (2.1 + sr() * 0.4);
      add(scene, capsule(0.22, 0.6), mat(["#6b4a8a", "#2b9348", "#e8590c", "#2557d6"][i % 4], 0.8), px, 0.65, pz);
      add(scene, sphere(0.2), mat("#5c351e", 0.6), px, 1.32, pz);
    }
  }
  [[-7, 3.5, 12, 4, 7, 6], [7.5, 4, 10, 4, 8, 6], [-6.5, 3, 24, 5, 6, 5], [6.5, 4.5, 26, 5, 9, 5], [0, 3, 34, 8, 6, 4]].forEach(([x, y, z, w, h, d], i) =>
    add(scene, new THREE.BoxGeometry(w, h, d), mat(["#cbb594", "#d8c3a2", "#bfa580"][i % 3], 0.9), x, y, z));

  // ======================= LIGHT =======================
  scene.add(new THREE.HemisphereLight("#e6f3ff", "#b08860", 1.4));
  const key = new THREE.DirectionalLight("#ffe7c7", 2.5);
  key.position.set(-4, 9, -6);
  key.castShadow = true;
  key.shadow.mapSize.set(4096, 4096);
  Object.assign(key.shadow.camera, { left: -10, right: 10, top: 14, bottom: -14, near: 0.5, far: 40 });
  key.shadow.bias = -0.0004; key.shadow.normalBias = 0.02; key.shadow.radius = 5;
  key.target.position.set(0, 0, 6);
  scene.add(key, key.target);
  const fill = new THREE.DirectionalLight("#fff4e6", 1.0);
  fill.position.set(2, 3, -8);
  scene.add(fill);
  const front = new THREE.DirectionalLight("#fff4e6", 0.7);
  front.position.set(1, 3, 9);
  scene.add(front);

  // ======================= PERFORMANCE =======================
  const STAND_Z = 1.15, STAND_X = -0.35;
  const stepPhase = (t) => (Math.PI * (t - 0.25)) / 0.46;   // a footfall at each step time
  const walking = (t) => t < T.STOP;

  function placeTolu(t) {
    let z;
    if (t < T.WALK_END) z = lerp(10.5, 4.2, t / T.WALK_END);
    else z = lerp(4.2, STAND_Z, smooth((t - T.WALK_END) / (T.STOP - T.WALK_END)));
    tolu.position.set(STAND_X, 0, z);
    tolu.rotation.set(0, Math.PI, 0);             // facing the stall
    const ph = stepPhase(t);
    const w = walking(t) ? 1 - smooth((t - (T.STOP - 0.3)) / 0.3) : 0;
    const swing = Math.sin(ph) * 0.45 * w;
    legL.hip.rotation.set(swing, 0, 0); legR.hip.rotation.set(-swing, 0, 0);
    legL.knee.rotation.set(Math.max(0, -Math.sin(ph)) * 0.7 * w, 0, 0);
    legR.knee.rotation.set(Math.max(0, Math.sin(ph)) * 0.7 * w, 0, 0);
    body.position.y = 1.0 + Math.abs(Math.cos(ph)) * 0.05 * w;
    body.rotation.set(0, Math.sin(ph) * 0.06 * w, 0);
    return { swing };
  }

  // arm poses for the viewer-left arm: [shoulder rx, rz, elbow rx, rz]; the other arm mirrors rz
  const ARM = {
    rest: [0.05, -0.12, -0.25, 0.05],
    raise: [-0.3, -2.55, -0.2, -0.45],
    head: [-0.3, -2.75, 0, -1.11],
  };
  const blendArm = (a, b, k) => a.map((v, i) => lerp(v, b[i], k));

  function arms(t, walk) {
    let L = ARM.rest, R = ARM.rest;
    if (walking(t)) {
      L = [ARM.rest[0] - walk.swing * 0.8, ARM.rest[1], ARM.rest[2] - 0.2, ARM.rest[3]];
      R = [ARM.rest[0] + walk.swing * 0.8, ARM.rest[1], ARM.rest[2] - 0.2, ARM.rest[3]];
    }
    const k = (a) => smooth((t - a) / 0.18);
    if (t >= T.T1 && t < T.EGBA) L = blendArm(ARM.rest, ARM.raise, k(T.T1));
    if (t >= T.EGBA && t < T.T3) { const kk = k(T.EGBA); L = blendArm(ARM.raise, ARM.head, kk); R = blendArm(ARM.rest, ARM.head, kk); }
    if (t >= T.T3 && t < T.T3_END) { const kk = k(T.T3); L = blendArm(ARM.head, ARM.raise, kk); R = blendArm(ARM.head, ARM.raise, kk); }
    if (t >= T.T3_END) { const kk = k(T.T3_END); L = blendArm(ARM.raise, ARM.rest, kk); R = blendArm(ARM.raise, ARM.rest, kk); }
    armL.shoulder.rotation.set(L[0], 0, L[1]);
    armL.elbow.rotation.set(L[2], 0, L[3]);
    armR.shoulder.rotation.set(R[0], 0, -R[1]);
    armR.elbow.rotation.set(R[2], 0, -R[3]);
  }

  function face(t) {
    let eye = "open", brow = "neutral", mth = "smile", wet = false, tearK = -1, env = 0;
    const blink = [0.9, 3.1, 4.9, 6.6, 8.7, 10.35].some((b) => t >= b && t < b + 0.12);
    if (t < T.FACE) { eye = "happy"; brow = "up"; }
    if (t >= T.FACE) { eye = "wide"; mth = "flat"; brow = "neutral"; }
    if (t >= T.GASP) { mth = "o"; brow = "worried"; wet = true; }
    const during = (a, b) => t >= a && t < b;
    if (t >= T.T1 && t < T.T3_END) {
      mth = "scream";
      eye = during(T.T1, T.T1_END) || during(T.T2, T.T2_END) || during(T.T3, T.T3_END) ? "squeeze" : "wide";
      const i = Math.floor((t - T.S) * 30);
      env = MOUTH[Math.max(0, Math.min(MOUTH.length - 1, i))] || 0;
    }
    if (t >= T.T3_END) { mth = "o"; eye = "wide"; }
    if (t >= T.TEAR && t < T.TEAR + 1.4) tearK = (t - T.TEAR) / 1.4;
    if (blink && eye !== "squeeze") eye = "closed";

    const lidRot = { happy: 0.55, open: -0.3, wide: -1.0, squeeze: 1.25, closed: 1.35 }[eye];
    eyes.forEach((e) => {
      e.lid.rotation.set(lidRot, 0, 0);
      e.ball.scale.setScalar(eye === "wide" ? 1.12 : 1);
      e.look.scale.setScalar(eye === "wide" ? 0.82 : 1);
      e.wet.visible = wet;
    });
    brows.forEach((b, i) => {
      const side = i === 0 ? -1 : 1;
      let y = 0.12, rz = Math.PI * 0.2;
      if (brow === "up") y = 0.16;
      if (brow === "worried") { y = 0.15; rz += 0.32 * -side; }
      if (eye === "squeeze") { y = 0.1; rz += 0.2 * -side; }
      b.position.set(0.19 * side, y, 0.47);
      b.rotation.set(-0.2, -0.25 * side, rz);
    });
    mSmile.visible = mth === "smile"; mFlat.visible = mth === "flat"; mO.visible = mth === "o"; mScream.visible = mth === "scream";
    mScream.scale.set(0.95 + 0.15 * env, 0.55 + 0.75 * env, 1);
    mO.scale.setScalar(t >= T.GASP && t < T.GASP + 0.15 ? 1.25 : 1);
    tear.visible = tearK >= 0;
    if (tearK >= 0) {
      const out = tearK < 0.35 ? smooth(tearK / 0.35) : tearK < 0.75 ? 1 : 1 - smooth((tearK - 0.75) / 0.25);
      const wobble = tearK > 0.35 && tearK < 0.75 ? Math.sin(tearK * 40) * 0.006 : 0;
      tear.position.set(-0.29 + wobble, 0.02 - out * 0.07, 0.45 + out * 0.02);
      tear.scale.setScalar(0.4 + out * 0.6);
    }
  }

  function headMotion(t) {
    let rx = 0, rz = 0, y = 2.15;
    if (t < T.FACE) rz = 0.06 * Math.sin(stepPhase(t) * 0.5);
    [[T.T1, T.T1_END, 0], [T.T2, T.T2_END, 1], [T.T3, T.T3_END, 2]].forEach(([a, b, i]) => {
      const k = smooth((t - a) / 0.2) * (1 - smooth((t - b) / 0.25));
      rx -= k * (0.28 + i * 0.08);
      y += k * 0.04;
    });
    if (t >= T.EGBA && t < T.T3) rz += 0.12 * Math.sin((t - T.EGBA) * 15);
    if (t >= T.HAA && t < T.HAA + 0.25) y += 0.05 * Math.sin(((t - T.HAA) / 0.25) * Math.PI);
    head.position.y = y;
    head.rotation.set(rx, 0, rz);
  }

  let shownPrice = "";
  function priceAt(t) {
    let k = 0;
    if (t >= T.RISE) while (k + 1 < RISE_T.length && t - T.RISE >= RISE_T[k + 1]) k++;
    const text = "N" + RISE_V[k].toLocaleString("en-US");
    const col = k === RISE_T.length - 1 ? "#e03131" : "#10131f";
    if (text + col !== shownPrice) { price.set(text, col); shownPrice = text + col; }
    let bump = 0;
    RISE_T.slice(1).forEach((rt, i) => { const d = t - (T.RISE + rt); if (d >= 0 && d < 0.1) bump = Math.sin((d / 0.1) * Math.PI) * (0.02 + i * 0.004); });
    tag.position.y = 0.52 + bump;
    const pd = t - T.RISE_END;
    tag.scale.setScalar(pd >= 0 && pd < 0.2 ? 1 + 0.15 * Math.sin((pd / 0.2) * Math.PI) : 1);
  }

  // ======================= CAMERA =======================
  const headWorld = new THREE.Vector3();
  function cameraAt(t) {
    head.getWorldPosition(headWorld);
    const H = [headWorld.x, headWorld.y, headWorld.z];
    let pos, look, fov = 45, amp = 0;
    if (t < T.WALK_A_END) {
      // his trainers on the road, walking toward us
      const fz = tolu.position.z;
      pos = [STAND_X + 0.7, 0.55, fz - 2.9]; look = [STAND_X, 0.32, fz];
      fov = 42;
    } else if (t < T.WALK_END) {
      // walking toward us down the market street; camera tracks back ahead of him
      const k = (t - T.WALK_A_END) / (T.WALK_END - T.WALK_A_END);
      pos = [H[0] + 0.6, 1.95, H[2] - lerp(4.8, 4.3, k)]; look = [H[0] + 0.1, 1.55, H[2]];
    } else if (t < T.RICE) {
      // from behind the counter: he walks up and stops
      const k = smooth((t - T.WALK_END) / (T.RICE - T.WALK_END));
      pos = lerp3([0.55, 2.35, -4.9], [0.5, 2.3, -4.6], k); look = [0.15, 1.6, 1.0];
      fov = 42;
    } else if (t < T.FACE) {
      // his point of view: the rice and its tag
      const k = smooth((t - T.RICE) / (T.FACE - T.RICE));
      pos = lerp3([1.25, 2.25, 3.7], [1.1, 2.05, 2.8], k); look = [0.95, 1.62, 0.4];
      fov = 40;
    } else {
      // his face, from behind the counter; closer with every scream
      let d = lerp(2.7, 2.35, smooth((t - T.FACE) / (T.T1 - T.FACE))), dy = 0.0, dx = 0;
      if (t >= T.T1) { d = lerp(3.4, 3.1, smooth((t - T.T1) / (T.T2 - T.T1))); dy = -0.1; amp = 0.05; }
      if (t >= T.T2) { d = lerp(2.3, 2.05, smooth((t - T.T2) / (T.EGBA - T.T2))); dy = 0; amp = 0.06; }
      if (t >= T.EGBA) { d = lerp(4.4, 4.2, smooth((t - T.EGBA) / (T.T3 - T.EGBA))); dy = -0.25; amp = 0.03; }
      if (t >= T.T3) { d = lerp(2.2, 1.6, smooth((t - T.T3) / (T.T3_END - T.T3))); dy = 0; amp = 0.08; }
      if (t >= T.T3_END) amp = 0;
      if (t >= T.T3_END + 0.3) { d = lerp(1.55, 1.4, smooth((t - T.T3_END - 0.3) / 2)); dx = 0.2; dy = 0.0; }
      const inScream = (t >= T.T1 && t < T.T1_END) || (t >= T.T2 && t < T.T2_END) || (t >= T.T3 && t < T.T3_END);
      if (!inScream && t < T.T3_END) amp *= 0.25;
      pos = [H[0] + dx * 0.75 + 0.08, H[1] + dy + 0.05, H[2] - d]; look = [H[0] + dx * 0.75, H[1] + dy, H[2]];
    }
    const sh = shake(t, amp);
    camera.fov = fov; camera.updateProjectionMatrix();
    camera.position.set(pos[0] + sh[0], pos[1] + sh[1], pos[2]);
    camera.lookAt(look[0] + sh[0] * 0.5, look[1] + sh[1] * 0.5, look[2]);
    camera.rotateZ(sh[2]);
  }

  function poseAt(t) {
    const walk = placeTolu(t);
    arms(t, walk);
    headMotion(t);
    face(t);
    priceAt(t);
    scene.updateMatrixWorld(true);
    cameraAt(t);
    camera.updateMatrixWorld();
  }

  return { scene, camera, poseAt };
}
