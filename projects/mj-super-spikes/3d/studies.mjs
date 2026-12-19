// 5b–5c and 7a–7a2: Mason et al., PeerJ 2023: season-best change since super spikes. men 200 top-100 0.40–0.54 %, top-20 0.95 %; men 400: no significant change
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, MAG, GREY } from './lib.mjs';
export function build(mode) { return async function (THREE, { W, H }) {
  await fonts(); const C = await cues(mode);
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const S = mode === 'studies', MAX = S ? 1.0 : 1.5, X0 = -3.6, SC = (S ? 6.4 : 5.0) / MAX;   // x = X0 + pct * SC
  const title = add(label(THREE, 'HOW MUCH FASTER SINCE SUPER SPIKES', { size: 62, color: '#ffffff', h: .34 })); title.position.set(0, 3.0, 0);
  const src = add(label(THREE, 'MASON ET AL. · PEERJ 2023 · SEASON BESTS BEFORE VS AFTER', { size: 42, font: 'MONO', color: GREY, h: .23 })); src.position.set(0, 2.6, 0);
  const ticks = (S ? [0, .25, .5, .75, 1.0] : [0, .5, 1.0, 1.5]).map(p => { const T = add(label(THREE, p.toFixed(2) + '%', { size: 44, font: 'MONO', color: '#5f6d84', h: .24 })); T.position.set(X0 + p * SC, -2.3, 0); return T; });
  const ROWS = S ? [['MEN · 200M · TOP 100', .40, .54, 0x3df2ff, C.top100 + 6.5, '0.40–0.54%'], ['MEN · 200M · TOP 20', 0, .95, 0x3df2ff, C.top20, '0.95%']]
                 : [['MEN · 200M', .40, .54, 0x3df2ff, C.r200, '0.4–0.5%'], ['WOMEN · SPRINTS', .6, 1.5, 0xff2bd6, C.women, 'UP TO 1.5%'], ['MEN · 400M', 0, 0, 0xffc83d, C.m400, 'NO REAL CHANGE']];
  const rows = ROWS.map(([lab, lo, hi, col, t0, txt], i) => {
    const y = 1.5 - i * 1.45, b = bar(THREE, col, { h: .55 }); scene.add(b);
    const L = add(label(THREE, lab, { size: 58, color: '#ffffff', h: .32 })), V = add(label(THREE, txt, { size: 80, color: '#ffffff', glow: '#' + col.toString(16).padStart(6, '0'), h: .48 }));
    return { y, lo, hi, b, L, V, t0, zero: hi === 0 };
  });
  return { scene, camera: cam, bloom: { strength: .45, radius: .4, threshold: .82 },
    update(t) {
      title.material.opacity = src.material.opacity = fin(t, .1); for (const T of ticks) T.material.opacity = .9 * fin(t, .3);
      for (const R of rows) {
        const g = ease((t - R.t0) / 1.0), len = Math.max(.02, R.hi * SC * g);
        R.b.scale.x = R.zero ? .06 : len; R.b.position.set(X0 + (R.zero ? .03 : len / 2), R.y, 0); R.b.material.opacity = fin(t, R.t0 - .2);
        at(R.L, X0, R.y + .52); R.L.material.opacity = fin(t, R.t0 - .4);
        at(R.V, R.zero ? X0 + .3 : Math.min(X0 + len + .2, 4.2 - R.V.scale.x), R.y, .3); R.V.material.opacity = fin(t, R.t0 + .6);
      }
      cam.position.set(Math.sin(t * .13) * .35, .3, 12.8); cam.lookAt(0, .3, 0);
    } };
}; }
export default build('studies');
