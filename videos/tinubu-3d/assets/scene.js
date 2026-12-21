// Tolu in 3D at a Lagos rice stall — look test.
// `poseAt(t)` is the only thing that moves anything; it reads nothing but `t`.

export const DURATION = 3;

const SKIN = "#7d4a2b";
const SKIN_DARK = "#5c351e";
const HAIR = "#1c1a20";
const INK = "#1d1d2b";
const SHIRT = "#f3f5fa";

// small seeded PRNG so the hair texture is the same on every page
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

function textTexture(THREE, lines, { w = 512, h = 256, bg = "#ffffff", color = "#10131f", font = "900 120px 'Archivo Black', Arial" } = {}) {
  const c = document.createElement("canvas");
  c.width = w; c.height = h;
  const g = c.getContext("2d");
  g.fillStyle = bg; g.fillRect(0, 0, w, h);
  g.fillStyle = color; g.font = font; g.textAlign = "center"; g.textBaseline = "middle";
  lines.forEach((l, i) => g.fillText(l, w / 2, h / 2 + (i - (lines.length - 1) / 2) * h * 0.42));
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 4;
  return tex;
}

export function createScene(THREE, { aspect }) {
  const scene = new THREE.Scene();
  scene.background = new THREE.Color("#9fd0f5");
  scene.fog = new THREE.Fog("#cfe6f7", 14, 34);

  const camera = new THREE.PerspectiveCamera(32, aspect, 0.1, 100);

  const mat = (color, roughness = 0.6, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness, ...extra });
  const skin = new THREE.MeshPhysicalMaterial({ color: SKIN, roughness: 0.5, clearcoat: 0.25, clearcoatRoughness: 0.6, sheen: 0.3, sheenColor: new THREE.Color("#a06a48") });
  const skinDark = mat(SKIN_DARK, 0.6);
  const hair = mat(HAIR, 0.95);
  const hairBump = mat("#2a2730", 0.9);
  const white = mat("#ffffff", 0.25);
  const iris = mat("#3a2214", 0.3);
  const pupil = mat("#0d0d12", 0.2);
  const shirt = mat(SHIRT, 0.7);
  const shirtShade = mat("#dfe4ee", 0.75);
  const lip = mat("#4a1d1f", 0.45);
  const mouthIn = mat("#2a0e10", 0.7);
  const silver = new THREE.MeshStandardMaterial({ color: "#e9f3ff", metalness: 1, roughness: 0.15 });

  let castOn = true;
  function add(parent, geometry, material, x = 0, y = 0, z = 0, sx = 1, sy = 1, sz = 1) {
    const m = new THREE.Mesh(geometry, material);
    m.position.set(x, y, z);
    m.scale.set(sx, sy, sz);
    m.castShadow = castOn;
    m.receiveShadow = true;
    parent.add(m);
    return m;
  }
  const sphere = (r, w = 48, h = 32) => new THREE.SphereGeometry(r, w, h);
  const capsule = (r, l) => new THREE.CapsuleGeometry(r, l, 8, 24);

  // ---------------- Tolu ----------------
  const tolu = new THREE.Group();
  scene.add(tolu);

  // torso: a rounded white shirt
  const torso = new THREE.Group();
  tolu.add(torso);
  add(torso, capsule(0.62, 0.9), shirt, 0, 0.55, 0, 1.18, 1, 0.72);
  // collar points and the open neck
  const collarGeo = new THREE.BoxGeometry(0.26, 0.05, 0.22);
  const cl = add(torso, collarGeo, shirt, -0.17, 1.42, 0.36); cl.rotation.set(0.5, 0.35, -0.55);
  const cr = add(torso, collarGeo, shirt, 0.17, 1.42, 0.36); cr.rotation.set(0.5, -0.35, 0.55);
  add(torso, new THREE.ConeGeometry(0.16, 0.34, 24), skinDark, 0, 1.33, 0.38, 1, 1, 0.4).rotation.x = Math.PI;
  [1.08, 0.78, 0.48].forEach((y) => add(torso, new THREE.CylinderGeometry(0.028, 0.028, 0.02, 16), shirtShade, 0, y, 0.45).rotation.x = Math.PI / 2);

  // arms with real shoulders, elbows and wrists (upper arm, forearm, hand)
  function makeArm(side) {
    const shoulder = new THREE.Group();
    shoulder.position.set(0.7 * side, 1.18, 0);
    torso.add(shoulder);
    add(shoulder, sphere(0.2), shirt);
    add(shoulder, capsule(0.17, 0.5), shirt, 0, -0.34, 0);
    const elbow = new THREE.Group();
    elbow.position.set(0, -0.68, 0);
    shoulder.add(elbow);
    add(elbow, sphere(0.165), shirt);
    add(elbow, capsule(0.15, 0.46), shirt, 0, -0.3, 0);
    add(elbow, new THREE.CylinderGeometry(0.16, 0.16, 0.06, 24), shirtShade, 0, -0.56, 0);
    const wrist = new THREE.Group();
    wrist.position.set(0, -0.62, 0);
    elbow.add(wrist);
    const hand = add(wrist, sphere(0.13), skin, 0, -0.1, 0, 0.9, 1.1, 0.6);
    [-0.06, -0.02, 0.02, 0.06].forEach((fx, i) => {
      const f = add(wrist, capsule(0.03, 0.1 + (i === 1 || i === 2 ? 0.03 : 0)), skin, fx, -0.24, 0);
      f.rotation.z = fx * 1.2;
    });
    const thumb = add(wrist, capsule(0.032, 0.08), skin, 0.1 * side * -1, -0.12, 0.05);
    thumb.rotation.z = 0.9 * side;
    return { shoulder, elbow, wrist, hand };
  }
  const armL = makeArm(-1); // viewer's left
  const armR = makeArm(1);

  // neck and head
  add(tolu, new THREE.CylinderGeometry(0.17, 0.2, 0.42, 32), skin, 0, 1.55, 0);
  castOn = false; // face details: no hard shadows across the face
  const head = new THREE.Group();
  head.position.set(0, 2.18, 0);
  tolu.add(head);
  add(head, sphere(0.56, 64, 48), skin, 0, 0, 0, 0.92, 1.12, 0.92);
  // ears + studs
  [-1, 1].forEach((s) => {
    add(head, sphere(0.11), skin, 0.5 * s, -0.02, -0.02, 0.5, 1, 0.8);
    add(head, sphere(0.028), silver, 0.53 * s, -0.12, 0.02);
  });
  // hair: a short cap with a straight hairline, covered in small curls
  const cap = add(head, new THREE.SphereGeometry(0.585, 64, 32, 0, Math.PI * 2, 0, Math.PI * 0.43), hair, 0, 0.03, -0.01, 0.93, 1.1, 0.95);
  cap.rotation.x = -0.32;
  const r = rng(11);
  for (let i = 0; i < 260; i++) {
    const th = r() * Math.PI * 0.4;
    const ph = r() * Math.PI * 2;
    const v = new THREE.Vector3(Math.sin(th) * Math.cos(ph), Math.cos(th), Math.sin(th) * Math.sin(ph));
    v.applyAxisAngle(new THREE.Vector3(1, 0, 0), -0.32);
    add(head, sphere(0.045 + r() * 0.03, 10, 8), r() > 0.5 ? hair : hairBump, v.x * 0.545, v.y * 0.645 + 0.03, v.z * 0.555 - 0.01);
  }
  // brows
  const browGeo = new THREE.TorusGeometry(0.13, 0.022, 10, 32, Math.PI * 0.6);
  const browL = add(head, browGeo, hair, -0.19, 0.12, 0.47); browL.rotation.set(-0.2, 0.25, Math.PI * 0.2);
  const browR = add(head, browGeo, hair, 0.19, 0.12, 0.47); browR.rotation.set(-0.2, -0.25, Math.PI * 0.2);
  // eyes
  const eyes = [-1, 1].map((s) => {
    const g = new THREE.Group();
    g.position.set(0.19 * s, 0.06, 0.43);
    head.add(g);
    add(g, sphere(0.1), white, 0, 0, 0, 1.15, 0.85, 0.6);
    add(g, sphere(0.055), iris, 0.01 * s, -0.005, 0.045, 1, 1, 0.5);
    add(g, sphere(0.03), pupil, 0.01 * s, -0.005, 0.07, 1, 1, 0.4);
    add(g, sphere(0.012), new THREE.MeshBasicMaterial({ color: "#ffffff" }), 0.03 * s, 0.025, 0.085);
    const lid = add(g, new THREE.SphereGeometry(0.105, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.42), skin, 0, 0.005, 0, 1.18, 0.9, 0.65);
    lid.rotation.x = -0.25;
    return { g, lid };
  });
  // nose: broad and rounded
  add(head, sphere(0.1), skin, 0, -0.1, 0.5, 1.45, 0.95, 0.85);
  add(head, sphere(0.07), skin, 0, 0.0, 0.5, 0.8, 1.4, 0.8);
  [-1, 1].forEach((s) => add(head, sphere(0.028), skinDark, 0.065 * s, -0.135, 0.56));
  // thin mustache
  const mus = add(head, new THREE.TorusGeometry(0.2, 0.012, 8, 32, Math.PI * 0.55), hair, 0, -0.39, 0.5, 1, 0.7, 1); mus.rotation.z = Math.PI * 0.225;
  // mouth: a wide smile with teeth (look test)
  const mouth = new THREE.Group();
  mouth.position.set(0, -0.3, 0.49);
  head.add(mouth);
  const smileIn = add(mouth, new THREE.SphereGeometry(0.17, 48, 24, 0, Math.PI * 2, Math.PI * 0.5, Math.PI * 0.5), mouthIn, 0, 0.03, -0.02, 1.1, 0.6, 0.4);
  const teeth = add(mouth, new THREE.SphereGeometry(0.15, 48, 16, 0, Math.PI * 2, Math.PI * 0.5, Math.PI * 0.16), white, 0, 0.075, 0.0, 1.12, 0.9, 0.42);
  const lipLow = add(mouth, new THREE.TorusGeometry(0.18, 0.024, 12, 48, Math.PI), lip, 0, 0.04, 0.0, 1.05, 0.62, 0.7); lipLow.rotation.z = Math.PI;
  // short goatee
  const goatee = add(head, sphere(0.1, 32, 16), hair, 0, -0.5, 0.33, 0.95, 0.62, 0.42); goatee.rotation.x = 0.55;

  // ---------------- the stall ----------------
  const wood = mat("#8a5a36", 0.75);
  const woodLight = mat("#a56d43", 0.7);
  const counter = add(scene, new THREE.BoxGeometry(6, 1.1, 1.1), wood, 0, 0.55, 1.15);
  add(scene, new THREE.BoxGeometry(6.2, 0.1, 1.3), woodLight, 0, 1.15, 1.15);
  // poles and striped canopy
  [-2.6, 2.6].forEach((x) => add(scene, new THREE.CylinderGeometry(0.07, 0.07, 4.2, 16), wood, x, 2.1, 0.7));
  for (let i = 0; i < 12; i++) {
    const strip = add(scene, new THREE.BoxGeometry(0.5, 0.08, 2.2), mat(i % 2 ? "#f5f7fb" : "#2557d6", 0.6), -2.75 + i * 0.5, 4.15, 0.5);
    strip.rotation.x = 0.18;
    add(scene, new THREE.CylinderGeometry(0.25, 0.25, 0.08, 24, 1, false, 0, Math.PI), strip.material, -2.75 + i * 0.5, 3.92, 1.6).rotation.set(Math.PI / 2, 0, 0);
  }
  // rice sack with its tag
  const sack = new THREE.Group();
  sack.position.set(1.55, 1.2, 1.2);
  scene.add(sack);
  add(sack, capsule(0.46, 0.5), mat("#efe9db", 0.95), 0, 0.62, 0, 1, 1, 0.8);
  add(sack, new THREE.CylinderGeometry(0.2, 0.32, 0.22, 24), mat("#e2dccb", 0.95), 0, 1.38, 0);
  const band = add(sack, new THREE.PlaneGeometry(0.78, 0.2), new THREE.MeshStandardMaterial({ map: textTexture(THREE, ["RICE 50KG"], { w: 512, h: 128, bg: "#e03131", color: "#ffffff", font: "900 78px 'Archivo Black', Arial" }), roughness: 0.8 }), 0, 0.95, 0.375);
  band.castShadow = false;
  const priceTex = textTexture(THREE, ["N28,000"]);
  const tag = add(sack, new THREE.BoxGeometry(0.7, 0.34, 0.02), [mat("#ffffff"), mat("#ffffff"), mat("#ffffff"), mat("#ffffff"), new THREE.MeshStandardMaterial({ map: priceTex, roughness: 0.6 }), mat("#ffffff")], 0, 0.55, 0.39);
  tag.rotation.z = -0.06;

  // tomatoes on the shelf behind
  const tomato = mat("#d9302c", 0.35, {});
  const rr = rng(5);
  for (let i = 0; i < 14; i++) add(scene, sphere(0.11, 24, 16), tomato, -2.1 + (i % 5) * 0.2 + rr() * 0.05, 1.55 + Math.floor(i / 5) * 0.16, -0.9 + rr() * 0.1);
  add(scene, new THREE.BoxGeometry(1.2, 0.3, 0.5), mat("#c98b4a", 0.8), -1.7, 1.38, -0.9);
  add(scene, new THREE.BoxGeometry(6, 0.08, 0.6), wood, 0, 1.22, -0.9);

  // background: market umbrellas and buildings
  const umbrellaColors = ["#e03131", "#ffd166", "#2b9348", "#2557d6", "#e8590c"];
  for (let i = 0; i < 7; i++) {
    const x = -6 + i * 2;
    add(scene, new THREE.SphereGeometry(0.9, 32, 12, 0, Math.PI * 2, 0, Math.PI / 2), mat(umbrellaColors[i % 5], 0.6), x, 2.4, -5, 1, 0.45, 1);
    add(scene, new THREE.CylinderGeometry(0.04, 0.04, 2.4, 8), mat(INK), x, 1.2, -5);
  }
  [[-5, 3, -9, 2.4, 6, 2], [4.5, 3.5, -10, 3, 7, 2], [0, 2.5, -12, 3.5, 5, 2]].forEach(([x, y, z, w, h, d]) => add(scene, new THREE.BoxGeometry(w, h, d), mat("#cbb594", 0.9), x, y, z));
  const ground = add(scene, new THREE.PlaneGeometry(60, 60), mat("#c8a77d", 0.95), 0, 0, 0);
  ground.rotation.x = -Math.PI / 2;

  // ---------------- light ----------------
  scene.add(new THREE.HemisphereLight("#e6f3ff", "#b08860", 1.5));
  const fill = new THREE.DirectionalLight("#fff4e6", 1.1);
  fill.position.set(1, 2.5, 8);
  scene.add(fill);
  const key = new THREE.DirectionalLight("#ffe7c7", 2.4);
  key.position.set(-2.5, 7, 7);
  key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048);
  key.shadow.camera.left = -5; key.shadow.camera.right = 5; key.shadow.camera.top = 6; key.shadow.camera.bottom = -2;
  key.shadow.bias = -0.0004;
  key.shadow.radius = 6;
  key.shadow.normalBias = 0.02;
  scene.add(key);
  const rim = new THREE.DirectionalLight("#bcd2ff", 1.3);
  rim.position.set(4, 4, -5);
  scene.add(rim);

  // ---------------- pose ----------------
  tolu.position.set(-0.7, 0.35, 0.1);
  armL.shoulder.rotation.set(0, 0, -0.18);
  armL.elbow.rotation.set(-0.9, 0, 0.2);
  armR.shoulder.rotation.set(0, 0, 0.18);
  armR.elbow.rotation.set(-0.9, 0, -0.2);

  function poseAt(t) {
    const p = Math.min(Math.max(t / DURATION, 0), 1);
    const e = p * p * (3 - 2 * p);
    // look test: wide shot of the stall, then dolly in to his face
    const from = { pos: [0.4, 2.6, 11.5], look: [0.35, 1.85, 0.6] };
    const to = { pos: [-0.55, 2.55, 3.1], look: [-0.7, 2.45, 0.1] };
    camera.position.set(...from.pos.map((v, i) => v + (to.pos[i] - v) * e));
    camera.lookAt(...from.look.map((v, i) => v + (to.look[i] - v) * e));
    head.rotation.set(0.04 * Math.sin(t * 2.2), 0.1 * Math.sin(t * 1.3), 0.03 * Math.sin(t * 1.7));
    camera.updateMatrixWorld();
    scene.updateMatrixWorld(true);
  }

  return { scene, camera, poseAt };
}
