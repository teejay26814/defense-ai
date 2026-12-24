// Shot one: 1957, the auction, the price, the head, the rip
import { T, stage, sheet, put, key, rng, clamp, seg, ease, mix, step, cal, slap as hit, popup, fall, word as letters } from './engine.js';
export const need = ['auctioneer', 'crowd', 'wood', ...[0, 1, 2, 3, 4, 5].map(i => 'l' + i), 'sheet', 'sheethole', 'piece', 'back', 'hand', 'man', 'front', 'news1', 'news2', 'news3', 'news4', 'red', 'tape', 'scrap0', 'scrap1', 'scrap2', 'scrap3', 'scrap4', ...[0, 1, 2, 3].flatMap(i => ['y' + i, 'p' + i]), ...[0, 1, 2, 3, 4, 5].map(i => 's' + i)];
export function build() {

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
const HS = 1.75, hand = new T.Group(), hm = sheet('hand', HS, { seed: 41, bend: .02 }); hand.add(hm); stage.add(hand);
{ const px = HS/1260, gx = 850, gy = 205; hm.position.set((630 - gx)*px, (gy - 900)*px, 0); const cuff = sheet('scrap2', 1.0, { seed: 42, h: .62 }), sl = sheet('scrap1', 1.9, { seed: 43, h: 1.25 }), dx = (150 - gx)*px, dy = (gy - 1560)*px; hand.add(cuff, sl); put(cuff, dx + .02, dy + .02, .03, -.92); put(sl, dx - .62, dy - .80, .07, .92); }
const word = (tag, n, w, y, gap, x0, seed) => [...Array(n).keys()].map(i => { const o = sheet(tag + i, w, { seed: seed + i, lift: .035, bend: .015 }), r = rng(seed*31 + i*7); o.userData.home = [x0 + i*gap, y + (r() - .5)*.12, .10 + .035*(i % 2), (r() - .5)*.26]; return o; });
const A0 = 2.12, SOLD = 3.28, OFF = 4.82, LT = [0, 1, 2, 3, 4, 5].map(i => 3.64 + .05*i), auct = cal(sheet('auctioneer', 2.05, { seed: 3 }), .02, -.02, .35), desk = sheet('wood', 3.6, { seed: 4 }), crowd = sheet('crowd', 3.5, { seed: 6 }), lon = letters('l', 6, .56, 0, -1.02, .47, .64, 5);
const year = word('y', 4, .82, 1.93, .56, -.92, 50), price = word('p', 4, .80, -1.95, .53, -.98, 60), gone = word('s', 6, .70, -1.96, .455, -1.14, 70);
const YT = [1.02, 1.16, 1.50, 1.64], PT = [6.70, 5.28, 5.95, 6.14], ST = [12.54, 12.60, 12.66, 12.72, 12.78, 12.84];
const T_SHEET = 8.84, PULL = [10.42, 10.74, 11.06, 11.36], T_FLY = 11.62, DIVE = 13.55;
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
  // the auction
  auct.visible = s >= A0 && s < OFF + 1; popup(auct, t, A0, .3); if (s > A0 + .3) { const sw = seg(s, SOLD - .22, SOLD - .05), dn = seg(s, SOLD - .05, SOLD + .02); auct.rotation.z = .07*ease(sw) - .13*dn + .06*seg(s, SOLD + .2, SOLD + .5); } fall(auct, t, OFF, 1);
  desk.visible = s >= A0 - .1; put(desk, 0, -1.02 - 2.6*(1 - ease(seg(s, A0 - .1, A0 + .2))), .55, .01); fall(desk, t, OFF + .06, 2);
  crowd.visible = s >= A0 + .15; put(crowd, .06, -2.02 - 1.6*(1 - ease(seg(s, A0 + .15, A0 + .5))) + .03*Math.sin(s*9), 1.0, .012*Math.sin(s*7)); const cd = seg(s, OFF - .05, OFF + .3); crowd.position.y -= 2.2*cd*cd; if (cd === 1) crowd.visible = false;
  lon.forEach((o, i) => { hit(o, t, LT[i], 1.2); fall(o, t, OFF + .02*i, i); });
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
  const mi = ease(seg(s, 7.0, 7.8)), hop = Math.max(0, Math.sin(seg(s, T_SHEET + .02, T_SHEET + .34)*Math.PI))*.16, out = seg(s, 11.05, 11.5); man.visible = s < 11.55; put(man, 1.17 + (1 - mi)*1.4 + out*out*1.7, -1.72 + hop + .25*Math.sin(out*3.1), .55, -.03 + .03*Math.sin(s*2.2) - out*.7 + hop*.5);
  bits.forEach(o => { const b = o.userData.b, d = s - b.t; o.visible = d > 0 && d < 1.7; put(o, b.x + b.vx*d, b.y + b.vy*d - 3.6*d*d, .2 + b.vz*d, b.w[2]*d, b.w[0]*d, b.w[1]*d); });
}
// time, x, y, z of the camera, x, y it looks at, focus depth (z of the sharp plane)
const CAM = [[0, 1.25, -1.35, 4.6, .15, -.25, 0], [2.7, .10, .10, 10.4, 0, .02, 0], [8.5, -.18, .02, 9.9, 0, 0, 0], [10.2, -.05, .16, 9.0, 0, .16, .05], [11.7, .10, .0, 10.6, 0, 0, .1], [DIVE, 0, 0, 10.3, 0, 0, 0], [14.4, 0, .05, .9, 0, .05, -.3]];
function view(t) {
  let [x, y, z, ax, ay, f] = key(t, CAM); if (t > DIVE) { const k = seg(t, DIVE, 14.4); z = mix(10.3, .9, k*k); }
  let sh = 0; [...YT, ...PT, SOLD, SOLD, SOLD, LT[0], ...ST.slice(0, 1)].forEach(a => { if (t > a) sh += .010*Math.exp(-(t - a)*13)*Math.cos((t - a)*62); }); if (t > T_SHEET) sh += .045*Math.exp(-(t - T_SHEET)*10)*Math.cos((t - T_SHEET)*52); PULL.forEach(a => { if (t > a) sh += .018*Math.exp(-(t - a)*11)*Math.cos((t - a)*47); });
  return [x, y, z, ax, ay, f, sh, .02*Math.sin(t*.5) + (t < 2.7 ? .10*(1 - ease(t/2.7)) : 0)];
}
return { pose, view };
}
