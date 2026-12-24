// Scenes two to nine. build() makes the paper; pose(t) and view(t) are functions of film time. C holds when each word is spoken (cues.js)
import { T, stage, sheet, put, key, rng, clamp, seg, ease, mix, step, cal, slap, popup, fall, shake, word, light, tex, scene } from './engine.js';
import { C, CUT, END } from './cues.js';
const W = (t, n) => [...Array(n).keys()].map(i => t + i), N = ['news1', 'news2', 'news3', 'news4', 'scrap0', 'scrap1', 'scrap2', 'scrap3', 'scrap4', 'black', 'red', 'back'];
const P = (n, w, x, y, z, r = 0, o = {}) => { const s = cal(put(sheet(n, w, o), x, y, z, r), x, y, z, r); if (o.flip) { s.scale.x = -1; s.traverse(m => m.material && (m.material.side = T.DoubleSide)); } return s; };
const wall = (seed, z = -.35) => { const r = rng(seed*97); [[-1.3, 2.4], [1.4, 2.6], [-1.5, .3], [1.3, .1], [-1.2, -2.3], [1.4, -2.2], [0, 1.2], [.2, -1.2], [-3.4, 1], [3.4, 1.2], [-3.4, -2], [3.4, -1.8]].forEach(([x, y], i) => P('news' + (1 + (i + seed) % 4), 2.9, x + (r() - .5)*.3, y + (r() - .5)*.3, z + (i % 8)*.012, (r() - .5)*.4, { seed: seed*10 + i, bend: .02 })); };
const thread = (l, w, col) => { const m = new T.Mesh(new T.CylinderGeometry(w/2, w/2, l, 6), new T.MeshStandardMaterial({ color: col, roughness: .8 })); m.castShadow = true; return m; };
const front = () => { P('red', 3.4, 0, 0, -.17, 0, { bend: .004, lift: 0, seed: 1 }); P('news2', 2.8, 1.55, 3.1, -.34, .16, { seed: 8 }); P('news1', 2.9, -1.95, .9, -.33, .13, { seed: 6 }); P('news3', 2.9, 1.95, -.6, -.32, -.1, { seed: 7 }); P('news4', 2.8, -1.5, -3, -.34, -.18, { seed: 9 }); P('news4', 2.8, 1.4, -4.3, -.37, .1, { seed: 16 }); P('front', 3.7, 0, -.1, -.05, 0, { seed: 10, bend: .007, lift: .016 }); };
// scraps thrown out of a tear: t0, how many, box they start in, how slowly they fall
const burst = (n, seed, t0, x0, x1, y0, y1, g = 3.6, spread = .1) => { const q = [...Array(n).keys()].map(i => { const r = rng(seed + i*13), o = sheet(['scrap2', 'black', 'scrap1', 'red'][i % 4], .07 + .13*r(), { seed: seed + i, seg: 3, bend: .12, h: .06 + .1*r() }); return { o, t: t0 + r()*spread, x: mix(x0, x1, r()), y: mix(y0, y1, r()), v: [(r() - .5)*1.9, .3 + r()*1.4, .7 + r()*1.5], w: [(r() - .5)*11, (r() - .5)*11, (r() - .5)*11] }; }); return s => q.forEach(({ o, t, x, y, v, w }) => { const d = s - t, k = g < 2 ? .35 : 1; o.visible = d > 0 && d < 5; put(o, x + v[0]*d*k, y + v[1]*d*k - g*d*d*(g < 2 ? 0 : 1) - (g < 2 ? g*Math.max(0, d)*.5 : 0), .5 + v[2]*Math.min(d, 1.2), w[2]*d*k, w[0]*d*k, w[1]*d*k); }); };
const drift = t => [.05*Math.sin(t*.7), .04*Math.sin(t*.53 + 1)];
const cam = (t, K, hits = [], roll = 0) => { const [x, y, z, ax, ay, f] = key(t, K), [a, b] = drift(t); return [x + a, y + b, z, ax, ay, f, shake(t, hits), roll + .012*Math.sin(t*.5)]; };
export const S = {};

// ---- the kingdom
S.benin = { need: ['sun', 'palace', 'head', 'tusk', 'wood', ...W('b', 5)], build() {
  const a = CUT.benin; wall(3); P('sun', 2.9, 0, .72, -.02, 0, { seed: 2 }); const pal = P('palace', 3.05, 0, -.12, .35, 0, { seed: 3 }), L = word('b', 5, .72, 0, 2.13, .57, .3, 11), floor = P('black', 4.4, 0, -3.25, .6, .02, { h: 3.2, seed: 5 }), t1 = P('tusk', 1.2, -.86, -1.22, .95, .10, { seed: 6 }), t2 = P('tusk', 1.2, .86, -1.22, .95, -.10, { seed: 6, flip: 1 }), head = P('head', 1.3, 0, -1.28, 1.2, 0, { seed: 7 }), wood = P('wood', 3.2, 0, -2.2, 1.35, 0, { seed: 8 });
  const LT = W('', 5).map((_, i) => C.benin1 - .02 + i*.06), HT = C.head2 + .02, hits = [...LT, [a + .85, 2], [HT, 4]];
  return { pose(t) { const s = step(t); popup(pal, t, a + .5, .36); L.forEach((o, i) => slap(o, t, LT[i])); const k = ease(seg(s, C.newking - .1, C.newking + .35)), u = 1 - k; put(floor, 0, -3.25 - u*2.4, .6, .02); put(wood, 0, -2.2 - u*2.2, 1.35, 0); const q = i => ease(seg(s, C.throne - .1 + i*.12, C.throne + .35 + i*.12)); put(t1, -.86 - 1.1*(1 - q(0)), -1.22 - 1.6*(1 - q(0)), .95, .10 + .9*(1 - q(0))); put(t2, .86 + 1.1*(1 - q(1)), -1.22 - 1.6*(1 - q(1)), .95, -.10 - .9*(1 - q(1))); slap(head, t, HT, 3); },
    view(t) { const v = cam(t, [[a, 0, .72, .9, 0, .72, 0], [a + .95, .3, .35, 10.6, 0, .05, .3], [C.newking, .1, .3, 10.2, 0, 0, .4], [HT + .3, -.2, .15, 9.9, 0, -.05, 1], [C.honour + .2, -.15, -.5, 8.2, 0, -.75, 1.2], [CUT.road, .25, -1.0, 6.2, 0, -1.15, 1.3]], hits); if (t < a + .95) { const k = seg(t, a, a + .95), e = 1 - (1 - k)**3; v[2] = mix(.9, 10.6, e); v[1] = mix(.72, .35, e); v[4] = mix(.72, .05, e); } return v; } }; } };

// ---- the road, and the ambush on it
S.road = { need: ['party', 'palace', 'gash', ...W('n', 4), ...W('w', 4)], build() {
  wall(4); P('news3', 4.8, -.4, -.25, -.05, .10, { h: 2.6, crop: 1, seed: 2 }); P('palace', .95, .98, 1.28, 0, .03, { seed: 3 }); P('news1', 5.0, .3, -1.25, .22, -.07, { h: 2.5, crop: 1, seed: 4 }); P('news4', 5.2, 0, -2.75, .62, .06, { h: 2.4, crop: 1, seed: 5 }); P('black', 5.2, 0, -3.62, 1.0, -.05, { h: 2.4, seed: 6 });
  const party = sheet('party', 2.85, { seed: 7 }), Y = word('n', 4, .56, -.72, 2.2, .40, .15, 12), A = word('w', 4, .92, 0, .42, .70, .6, 14), gash = P('gash', 4.3, .05, -.02, .5, -.62, { seed: 8, bend: .01 }), X = C.ambush, bits = burst(38, 900, X, -1.5, 1.5, -1, 1.1), ash = burst(30, 1700, X + .7, -1.6, 1.6, 1.2, 3.4, .9, 3);
  const YT = W('', 4).map((_, i) => C.y1897 + i*.1), WT = W('', 4).map((_, i) => C.wait - .04 + i*.07), GO = C.kept, hits = [...YT, ...WT.map(q => [q, 2]), [X, 7], [X + .12, 4]];
  return { pose(t) { const s = step(t); Y.forEach((o, i) => slap(o, t, YT[i])); A.forEach((o, i) => { slap(o, t, WT[i], 2.4); fall(o, t, GO + .16 + i*.09, i); });
      // they walk, stop for a breath at the word, and walk on
      const w1 = seg(s, CUT.road, C.wait + .05), w2 = seg(s, GO - .05, X), x = -3.0 + 2.75*w1 + .75*w2, mv = (s < C.wait + .05 || (s > GO - .05 && s < X)) ? 1 : 0, d = Math.max(0, s - X); party.visible = d < .8; put(party, x + .3*d, -1.17 + mv*.045*Math.abs(Math.sin(s*9)) - 3.4*d*d, .45 - d*.05, .02 + mv*.022*Math.sin(s*9) - d*.55, -d*.5);
      const k = seg(s, X - .02, X + .2); gash.visible = s >= X - .02; gash.scale.set(.55 + .45*k, Math.max(.03, 1 - (1 - k)**2), 1); bits(s); ash(s); },
    view(t) { return cam(t, [[CUT.road, -.9, .5, 9.6, -.5, .25, .4], [C.wait, .1, .1, 10.4, 0, 0, .5], [GO, .1, .1, 10.0, 0, 0, .5], [X, -.1, 0, 10.4, 0, 0, .5], [CUT.army - .28, 0, .0, 9.3, 0, 0, .5], [CUT.army, 0, 0, 8.9, 0, 0, .5]], hits); } }; } };

// ---- twelve hundred men
S.army = { need: ['soldiers', 'soldiersred', 'palace', ...W('m', 5)], build() {
  wall(6); const a = CUT.army, pal = P('palace', 1.5, 0, 1.12, -.02, 0, { seed: 3 }), L = word('m', 5, .74, 0, 2.15, .55, .2, 16), NT = W('', 5).map((_, i) => C.twelve + i*.07), R = [], F = C.captured + .22;
  for (let i = 0; i < 8; i++) { const k = i/7, w = mix(1.35, 3.9, k**1.25), y = mix(.55, -2.35, k**1.12), n = Math.ceil(4.6/w/.93); for (let j = 0; j < n; j++) R.push({ o: P(i === 5 ? 'soldiersred' : 'soldiers', w, (j - (n - 1)/2)*w*.905 + (i % 2)*w*.075, y, .1 + i*.17, 0, { seed: 7, bend: .006, lift: 0 }), i, w, t: a + .12 + (7 - i)*.17 }); }
  const hits = [...NT, ...W('', 8).map((_, i) => [a + .4 + i*.17, 1.2]), [F, 5], [F + .3, 4]];
  return { pose(t) { const s = step(t); popup(pal, t, a - 1, .1, F); L.forEach((o, i) => slap(o, t, NT[i])); R.forEach(({ o, i, w, t: t0 }) => { popup(o, t, t0, .24); const m = seg(s, t0 + .3, t0 + .6), beat = (s - a)*2*Math.PI/.48; o.position.y += m*w*.012*Math.abs(Math.sin(beat/2 + i*.0)) ; o.rotation.z = m*.012*Math.sin(beat/2 + i*Math.PI); const go = ease(seg(s, C.captured - .15, C.captured + .5)); o.position.y += go*.34*(1 - i/9); o.position.z -= go*.05; }); },
    view(t) { return cam(t, [[a, .5, 1.0, 9.0, 0, .55, .3], [C.twelve + .3, 0, .3, 10.4, 0, 0, .6], [C.captured, -.1, .4, 9.8, 0, .15, .5], [CUT.empty, 0, 1.0, 7.6, 0, .85, .2]], hits); } }; } };

// ---- the palace emptied
S.empty = { need: ['photo', 'plaque1', 'plaque2', 'hen', 'staff', 'coil', 'tusk', 'head', 'tape', ...['plaque1', 'plaque2', 'staff', 'tusk', 'hen', 'coil', 'head'].map(a => a + 'H')], build() {
  wall(7); const a = CUT.empty, photo = P('photo', 2.95, 0, 1.42, .05, -.02, { seed: 3 }), tp = [P('tape', .6, -1.2, 2.38, .1, .7, { seed: 4 }), P('tape', .6, 1.2, 2.36, .1, -.7, { seed: 5 })];
  const I = [['plaque1', 1.05, -.95, -.55, .05], ['plaque2', .80, 1.12, -.58, .06], ['staff', .42, -1.25, -1.95, .1], ['hen', .58, -.62, -1.98, -.05], ['tusk', 1.0, .22, -2.02, 0], ['coil', .5, 1.12, -1.98, .08], ['head', .92, .15, -.62, -.03]].map(([n, w, x, y, r], i) => ({ hole: P(n + 'H', w, x, y, .02 + i*.004, r, { seed: i + 20, bend: .01, lift: .02 }), o: P(n, w*(n === 'head' ? 1.02 : 1.0), x, y, .09, r, { seed: i + 40 }), t: C.thousands + i*(C.gone - C.thousands)/6 - (i < 6 ? .02 : 0), i }));
  const PT = a + .22, hits = [[PT, 3], ...I.map(q => [q.t, q.i === 6 ? 6 : 2.5])], b = I.map((q, i) => burst(5, 3000 + i*200, q.t, q.o.userData.home[0] - .3, q.o.userData.home[0] + .3, q.o.userData.home[1] - .3, q.o.userData.home[1] + .3));
  return { pose(t) { const s = step(t); slap(photo, t, PT, 2.6); tp.forEach((o, i) => slap(o, t, PT + .22 + i*.14, 1)); I.forEach(({ hole, o, t: t0, i }) => { hole.visible = s >= t0; const [x, y, z, r] = o.userData.home, d = Math.max(0, s - t0), e = d*d; o.visible = d < .85; const j = s > t0 - .12 && d === 0 ? .03*Math.sin(s*90) : 0; put(o, x + (i % 2 ? 1 : -1)*(.6*d + 1.6*e) + j, y + 1.6*d + .6*e, z + 2.2*d + 9*e, r + (i % 2 ? -1 : 1)*2.2*d, -1.5*d, (i % 2 ? 1 : -1)*1.6*d); }); b.forEach(f => f(s)); },
    view(t) { return cam(t, [[a, .3, .9, 8.4, 0, 1.0, .1], [C.thousands - .1, 0, .1, 10.0, 0, .0, .1], [C.gone + .1, 0, 0, 10.4, 0, 0, .1], [CUT.sold, .1, -.2, 9.6, 0, -.1, .1]], hits); } }; } };

// ---- sold
S.sold = { need: ['plaque1', 'plaque2', 'staff', 'hen', 'coil', 'tusk', ...W('tag', 5), 'wood'], build() {
  wall(8); const a = CUT.sold; P('black', 5.4, 0, .1, -.05, .03, { h: 4.2, seed: 2 }); P('wood', 4.0, 0, 2.2, .95, .01, { seed: 3 });
  const I = [['plaque1', 1.12, -.86, .75, 0], ['staff', .52, .12, .72, 1], ['plaque2', .92, .98, .62, 2], ['coil', .60, -1.05, -1.25, 3], ['hen', .74, 0, -1.42, 4], ['tusk', .95, .92, -1.42, 0]].map(([n, w, x, y, k], i) => { const g = new T.Group(); stage.add(g); const l = 2.35 - y, z = i < 3 ? .55 : .85, o = P(n, w, 0, -l, 0, (i % 2 ? 1 : -1)*.05, { seed: 10 + i }), h = thread(l, .014, 0xd8ccb0); h.position.set(0, -l/2, -.06); g.add(o, h); const tag = P('tag' + k, .62, (x > .8 ? -.05 : .16), -l - (i < 3 ? .62 : .50), .26, -.25 + (i % 2 ? .15 : -.15), { seed: 20 + i, lift: .04 }); g.add(tag); return { g, tag, x, z, i, t: a + .02 + [0, 2, 1, 4, 3, 5][i]*.10, k: C.sold + [0, 3, 1, 4, 2, 5][i]*.17 }; });
  const hits = I.map(q => [q.k, 1.5]);
  return { pose(t) { const s = step(t); I.forEach(({ g, tag, x, z, i, t: t0, k }) => { const q = 1 - (1 - seg(s, t0, t0 + .38))**2, e = Math.exp(-Math.max(0, s - t0)*.75), hit = s > k ? .07*Math.exp(-(s - k)*2.2)*Math.sin((s - k)*8) : 0; put(g, x, 2.35 + 5*(1 - q), z, (i % 2 ? 1 : -1)*.17*e*Math.cos((s - t0)*4.2 + i*.4) + hit, .05*e*Math.sin(s*5 + i)); slap(tag, t, k, 1.4); }); },
    view(t) { return cam(t, [[a, -.5, .3, 9.6, -.1, .15, .6], [CUT.king, .35, .0, 10.2, 0, 0, .8]], hits); } }; } };

// ---- the king
S.king = { need: ['king', 'palace'], build() {
  wall(9); const a = CUT.king; P('black', 6.4, .1, -.25, -.02, -.03, { h: 5.0, seed: 2, bend: .004, lift: 0 }); P('scrap2', 2.6, -.5, -2.55, .35, .1, { seed: 5 }); const pal = P('palace', 2.5, .1, .2, .25, 0, { seed: 3 }), king = P('king', 1.72, -.42, -.98, .6, -.02, { seed: 4 }), KT = C.theking, A = C.away - .25;
  return { pose(t) { const s = step(t); slap(king, t, KT, 2); const k = ease(seg(s, A, A + 1.5)), w = mix(1, .37, k); put(pal, mix(.25, .92, k), mix(.55, 1.78, k), .16, mix(0, .05, k)); pal.scale.set(w, w, 1); },
    view(t) { return cam(t, [[a, .25, .1, 9.6, .05, .05, .5], [A, .1, 0, 9.8, 0, 0, .5], [A + 1.6, 0, 0, 10.4, 0, 0, .6], [CUT.college, -.25, -.35, 8.0, -.18, -.38, .6]], [[KT, 3]]); } }; } };

// ---- sixty-four years
S.college = { need: ['college', 'head', ...W('yr', 6)], build() {
  wall(10); const a = CUT.college, col = P('college', 3.0, .08, .55, .3, 0, { seed: 3 }); P('black', 5, 0, -3.0, .5, -.02, { h: 2.6, seed: 4 }); const head = P('head', .98, .62, -.98, .9, .02, { seed: 5 }), H = C.bronze + .03;
  const Y = [['yr0', -.95, -2.25, .5, -.12], ['yr1', -.72, -1.98, .62, .10], ['yr2', -1.02, -1.70, .75, -.05], ['yr3', -.76, -1.42, .88, .13], ['yr4', -.98, -1.12, 1.0, -.1], ['yr5', -.62, -.62, 1.15, .14]].map(([n, x, y, z, r], i) => ({ o: P(n, 1.05, x + .14, y, z + .2, r, { seed: 30 + i, lift: .05 }), t: i < 5 ? mix(C.sixty, C.college1, i/4) : C.y2021 }));
  return { pose(t) { popup(col, t, a + .02, .34); slap(head, t, H, 2.4); Y.forEach(({ o, t: k }, i) => slap(o, t, k, i === 5 ? 2.6 : 1.8)); },
    view(t) { return cam(t, [[a, .4, .5, 9.4, .05, .35, .4], [C.college1, 0, .1, 10.4, 0, 0, .8], [C.y2021 - .2, .1, .0, 10.1, 0, -.05, .9], [CUT.back, 0, -.3, 8.6, .02, -.42, 1.2]], [[H, 3], ...Y.map((q, i) => [q.t, i === 5 ? 5 : 1.5])]); } }; } };

// ---- home
S.back = { need: ['sheethole', 'piece', 'tape', 'hand', 'front', ...W('t', 4)], build() {
  front(); P('scrap2', .9, -1.42, -1.55, .02, .7, { seed: 12, lift: .1 }); P('sheethole', 2.3, 0, .15, .06, 0, { seed: 20, bend: .003, lift: .012 }); P('tape', .5, -.98, 1.57, .2, .75, { seed: 30 }); P('tape', .5, 1, 1.59, .2, -.72, { seed: 31 });
  const a = CUT.back, piece = sheet('piece', 2.3, { seed: 20, bend: .006, lift: .02, back: 'back' }), g = new T.Group(); stage.add(g); const px = 1.6/1260, h = P('hand', 1.6, (630 - 850)*px, (205 - 900)*px, 0, 0, { seed: 41 }); g.add(h); const px2 = px, cuff = sheet('scrap2', 1.0, { seed: 42, h: .62 }), sl = sheet('scrap1', 1.9, { seed: 43, h: 1.25 }), dx = (150 - 850)*px2, dy = (205 - 1560)*px2; g.add(cuff, sl); put(cuff, dx + .02, dy + .02, .03, -.92); put(sl, dx - .62, dy - .80, .07, .92);
  const tp = [P('tape', .5, -.74, -.72, .22, .1, { seed: 32 }), P('tape', .5, .76, -.66, .22, -.12, { seed: 33 })], L = word('t', 4, .86, 0, -1.98, .62, .15, 18), B = C.back, LT = W('', 4).map((_, i) => a + .12 + i*.07), TT = [B + .55, B + .8];
  return { pose(t) { const s = step(t), k = ease(seg(s, a + .15, B)), u = 1 - k, x = .035 + u*2.6, y = .19 - u*1.3, z = .13 + u*2.6; piece.visible = s > a + .1; put(piece, x, y, z, -.035 - u*.75, u*.35, -u*.5); const off = ease(seg(s, B + .3, B + .85)); g.visible = s > a + .1 && off < 1; put(g, x + .75 + off*2.4, y + .43 - off*1.6, z + .19 + off*.8, 1.25 - u*.75 + off*.3); tp.forEach((o, i) => slap(o, t, TT[i], 1)); L.forEach((o, i) => slap(o, t, LT[i])); },
    view(t) { return cam(t, [[a, .3, -.2, 10.2, 0, -.1, .1], [B + .2, 0, 0, 10.4, 0, 0, .1], [CUT.wall, -.12, .22, 6.3, 0, .28, .15]], [...LT, [B, 4], ...TT]); } }; } };

// ---- the wall: one hole for every object, more than nine hundred of them
S.wall = { need: ['headH', 'head', ...W('h', 4)], build() {
  const CO = 25, RO = 41, DX = 1.16, DY = 1.33, rnd = rng(5), a = CUT.wall, at = (i, j) => [(j - 12)*DX, (20 - i)*DY], m = new T.Matrix4(), q = new T.Quaternion(), ax = new T.Vector3(0, 0, 1), one = new T.Vector3(1, 1, 1);
  const inst = (name, w, list, cast) => { const im = tex[name].image, o = new T.InstancedMesh(new T.PlaneGeometry(w, w*im.height/im.width), new T.MeshStandardMaterial({ map: tex[name], alphaTest: .5, roughness: .93, side: T.DoubleSide }), list.length); list.forEach(([x, y, z, r], i) => o.setMatrixAt(i, m.compose(new T.Vector3(x, y, z), q.setFromAxisAngle(ax, r), one))); o.castShadow = cast; o.receiveShadow = true; o.frustumCulled = false; stage.add(o); };
  const ns = [[], []]; for (let i = -9; i <= 9; i++) for (let j = -7; j <= 7; j++) ns[(i + j + 80) % 2].push([j*2.2 + (rnd() - .5)*.5, i*3.1 + (rnd() - .5)*.5, -.4 + rnd()*.14, (rnd() - .5)*.35]); ns.forEach((l, i) => inst('news' + (i + 2), 3.2, l, true));
  const full = [[20, 12, -9], [19, 13, 0], [21, 11, 1], [20, 14, 2], [18, 11, 3], [22, 13, 4], [17, 14, 5], [23, 10, 6], [14, 7, 7], [27, 18, 8], [9, 17, 9], [31, 5, 10], [6, 9, 11], [35, 15, 12]], isf = new Set(full.map(f => f[0]*100 + f[1])), holes = [], hp = {};
  for (let i = 0; i < RO; i++) for (let j = 0; j < CO; j++) { const [x, y] = at(i, j), p = [x + (rnd() - .5)*.1, y + (rnd() - .5)*.08, -.18 + rnd()*.02, (rnd() - .5)*.12]; holes.push(p); hp[i*100 + j] = p; } inst('headH', .94, holes, false); window.holes = holes.length - full.length;
  const H = full.map(([i, j, k]) => { const p = hp[i*100 + j]; return { o: P('head', .90, p[0], p[1], -.08, p[3], { seed: 60 + k + 10 }), t: k < 0 ? -9 : mix(C.since, C.home2 + .2, Math.min(k, 7)/7) - (k > 7 ? .3 : 0) }; });
  H.forEach(({ o }) => { const f = o.userData.f.material; f.emissive = new T.Color(0xffc56a); f.emissiveMap = f.map; f.emissiveIntensity = 0; });
  const L = word('h', 4, 1.7, 0, -1.7, 1.42, 1.0, 21), LT = W('', 4).map((_, i) => C.nine - .02 + i*.08), OFF = C.some - .15, E = C.left;
  const vz = t => { const K = [[a, 3.4], [C.since + .1, 4.2], [C.home2 + .35, 9.0], [C.nine, 19.5], [OFF + .1, 21.5], [E + .1, 46], [END - .5, 92], [END + 3, 93]]; let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const k = seg(t, K[i][0], K[i + 1][0]); return Math.exp(mix(Math.log(K[i][1]), Math.log(K[i + 1][1]), i === 4 ? k**1.9 : i === 5 ? 1 - (1 - k)**2.1 : ease(k))); };
  return { pose(t) { H.forEach(({ o, t: k }) => { slap(o, t, k, 1.6); if (k < 0) put(o, ...o.userData.home); o.visible = k < 0 || step(t) >= k - .2; }); L.forEach((o, i) => { slap(o, t, LT[i], 4); fall(o, t, OFF + i*.05, i); o.position.y -= Math.max(0, step(t) - OFF)*4; }); const far = clamp((vz(t) - 20)/50); H.forEach(({ o }) => { o.userData.f.material.emissiveIntensity = .9*far; const w = 1 + .22*far; o.scale.set(w, w, 1); }); light(0, 0, clamp(vz(t)/10.4*1.15, 1, 11)); },
    view(t) { const z = vz(t), k = clamp((z - 3.4)/16), [dx, dy] = drift(t); return [dx*z/10, dy*z/10, z, 0, 0, 0, shake(t, [...H.slice(1, 8).map(h => [h.t, 1.4]), ...LT.map(q => [q, 5])], Math.max(1, z/12)), .04*(1 - k)]; } }; } };
export const common = N;
