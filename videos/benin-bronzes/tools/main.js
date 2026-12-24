// The whole film: picks the scene for the moment, and throws a newspaper past the lens at the cuts
import { T, scene, cam, load, sheet, put, start, on, light, seg } from './engine.js';
import * as one from './film.js';
import { S, common } from './scenes.js';
import { CUT, WIPE } from './cues.js';
const L = [['one', 0, { need: one.need, build: one.build }], ...Object.entries(S).map(([k, s]) => [k, CUT[k], s])].sort((a, b) => a[1] - b[1]), built = {}; let cur, paper;
const pick = t => { let k = 0; while (k < L.length - 1 && t >= L[k + 1][1] - 1e-4) k++; return L[k]; };
window.before = async t => {
  if (!paper) { await load(common); const g = new T.Group(); scene.add(g, cam); on(g); paper = [sheet('news2', 3.6, { seed: 500, bend: .05 }), sheet('news3', 3.6, { seed: 501, bend: .05 })]; paper.forEach(p => cam.add(p)); }
  const [n, , s] = pick(t); if (built[n]) return; await load([...common, ...s.need]); const g = new T.Group(); scene.add(g); on(g); built[n] = { g, ...s.build() };
};
start(t => { cur = pick(t)[0]; for (const k in built) built[k].g.visible = k === cur; light(); built[cur].pose(t); }, t => built[cur].view(t),
  t => paper.forEach((p, i) => { const w = WIPE.find(w => Math.abs(t - w) < .24); p.visible = w !== undefined && (Math.round(w*10) % 2) === i; if (p.visible) { const k = (t - w)/.24, d = i ? 1 : -1; put(p, d*k*3.9, -k*.5, -6.2 + .3*Math.abs(k), d*(.12 - .3*k), 0, d*.5*k); } }));
