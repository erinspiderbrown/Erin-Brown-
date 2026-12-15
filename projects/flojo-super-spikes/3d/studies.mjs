// 7a–7b: Mason et al., PeerJ 2023, season bests 2016–19 vs 2022. Women 100 top-100 0.90 %, top-20 1.10 %; women 200 top-100 0.88 %, top-20 1.17 %;
// men 200 top-100 0.40–0.54 % (from the MJ fact sheet). Observational study.
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, MAG, GREY } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts(); const C = await cues('studies');
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const X0 = -3.6, SC = 6.0 / 1.25;
  const title = add(label(THREE, 'HOW MUCH FASTER SINCE SUPER SPIKES', { size: 62, h: .34 })); title.position.set(0, 3.0, 0);
  const src = add(label(THREE, 'MASON ET AL. · PEERJ 2023 · SEASON BESTS BEFORE VS AFTER', { size: 42, font: 'MONO', color: GREY, h: .23 })); src.position.set(0, 2.6, 0);
  const ticks = [0, .25, .5, .75, 1.0, 1.25].map(p => { const T = add(label(THREE, p.toFixed(2) + '%', { size: 40, font: 'MONO', color: '#5f6d84', h: .22 })); T.position.set(X0 + p * SC, -2.75, 0); return T; });
  const rows = [['WOMEN · 100M · TOP 100', 0, .90, 0xff2bd6, C.w100 - .2, '0.90%'], ['WOMEN · 200M · TOP 100', 0, .88, 0xff2bd6, C.w200 - .2, '0.88%'],
                ['WOMEN · TOP 20', 1.10, 1.17, 0xffc83d, C.top20, '1.10–1.17%'], ['MEN · 200M · TOP 100', .40, .54, 0x3df2ff, C.men - .3, '0.40–0.54%']]
    .map(([lab, lo, hi, col, t0, txt], i) => { const y = 1.55 - i * 1.15, b = add(bar(THREE, col, { h: .45 }));
      return { y, hi, b, t0, L: add(label(THREE, lab, { size: 50, color: '#ffffff', h: .28 })), V: add(label(THREE, txt, { size: 74, color: '#ffffff', glow: '#' + col.toString(16).padStart(6, '0'), h: .44 })) }; });
  return { scene, camera: cam, bloom: { strength: .45, radius: .4, threshold: .82 },
    update(t) {
      title.material.opacity = src.material.opacity = fin(t, .1); for (const T of ticks) T.material.opacity = .9 * fin(t, .3);
      for (const R of rows) { const g = ease((t - R.t0) / 1.0), len = Math.max(.02, R.hi * SC * g);
        R.b.scale.x = len; R.b.position.set(X0 + len / 2, R.y, 0); R.b.material.opacity = fin(t, R.t0 - .2);
        at(R.L, X0, R.y + .45); R.L.material.opacity = fin(t, R.t0 - .4);
        at(R.V, Math.min(X0 + len + .2, 4.2 - R.V.scale.x), R.y, .3); R.V.material.opacity = fin(t, R.t0 + .6); }
      cam.position.set(Math.sin(t * .13) * .35, .3, 12.8); cam.lookAt(0, .3, 0);
    } };
}
