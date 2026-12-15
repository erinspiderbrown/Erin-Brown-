// 4a–4c: US Olympic Trials, Indianapolis, 16 Jul 1988, wind readings (m/s): her QF1 0.0, QF2 0.0, QF3 +5.0; men's triple jump on the
// next runway at about the same time +4.3 / +5.2. Mureika's wind/altitude model: ~10.72 (estimate, not official).
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, MAG, GREY } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts(); const C = await cues('wind');
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const title = add(label(THREE, 'WIND GAUGE · 16 JUL 1988 · M/S', { size: 62, h: .36 })); title.position.set(0, 3.05, 0);
  const sub = add(label(THREE, 'US OLYMPIC TRIALS · LEGAL LIMIT +2.0', { size: 42, font: 'MONO', color: GREY, h: .23 })); sub.position.set(0, 2.62, 0);
  const X0 = -1.2, SC = .58;                      // x = X0 + ms * SC
  const lim = add(bar(THREE, 0xff2bd6, { h: 4.2, d: .02 })); lim.scale.x = .03; lim.position.set(X0 + 2 * SC, -.2, -.2);
  const limL = add(label(THREE, '+2.0', { size: 40, font: 'MONO', color: MAG, h: .22 })); limL.position.set(X0 + 2 * SC, -2.45, 0);
  const ROWS = [['HER QUARTERFINAL', 0, '0.0', C.zero - .6, true], ['NEXT RACE', 0, '0.0', C.qf2], ['RACE AFTER', 5.0, '+5.0', C.plus5], ['TRIPLE JUMP · SAME TIME', 5.2, '+4.3 / +5.2', C.ff]]
    .map(([n, v, s, t0, me], i) => { const y = 1.65 - i * 1.0, b = add(bar(THREE, me ? 0xffc83d : v > 2 ? 0x3df2ff : 0x8d9ab0, { h: .42 }));
      return { y, v, t0, b, N: add(label(THREE, n, { size: 46, color: me ? GOLD : '#ffffff', h: .27 })), V: add(label(THREE, s, { size: 74, color: me ? GOLD : '#ffffff', glow: v > 2 ? CYAN : null, h: .44 })) }; });
  const q = add(label(THREE, 'GAUGE BROKEN?', { size: 80, color: '#ffffff', glow: MAG, h: .48 })); q.position.set(0, -2.0, .3);
  const est = add(label(THREE, 'MODEL ESTIMATE · NORMAL WIND ≈ 10.72', { size: 56, color: GOLD, glow: GOLD, h: .33 })); est.position.set(0, -2.0, .3);
  const who = add(label(THREE, 'PHYSICIST J. MUREIKA · NOT OFFICIAL', { size: 38, font: 'MONO', color: GREY, h: .21 })); who.position.set(0, -2.55, .3);
  return { scene, camera: cam, bloom: { strength: .5, radius: .4, threshold: .8 },
    update(t) {
      title.material.opacity = sub.material.opacity = fin(t, .1); lim.material.opacity = .7 * fin(t, .4); limL.material.opacity = fin(t, .4);
      for (const R of ROWS) { const o = fin(t, R.t0 - .2), g = ease((t - R.t0) / 1.0), len = Math.max(.06, R.v * SC * g);
        at(R.N, -4.15, R.y); R.N.material.opacity = o; R.b.scale.x = len; R.b.position.set(X0 + len / 2, R.y, 0); R.b.material.opacity = o;
        at(R.V, X0 + len + .15, R.y, .2); R.V.material.opacity = fin(t, R.t0 + .4); }
      q.material.opacity = win(t, C.broke - .2, C.m72 - .5); est.material.opacity = who.material.opacity = fin(t, C.m72 - .2);
      cam.position.set(Math.sin(t * .12) * .3, .3, 12.8); cam.lookAt(0, .3, 0);
    } };
}
