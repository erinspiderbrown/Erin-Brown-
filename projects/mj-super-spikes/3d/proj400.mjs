// 8b–8c: our math for the 400. 43.18 × (1 − 0.5%) = 42.96 → first ever sub-43 (WR 43.03). If no boost (study): 43.18, still faster than 2026's best 43.38
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, MAG, GREY } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts(); const C = await cues('proj400');
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const title = add(label(THREE, 'PRIME MJ · 400M IN SUPER SPIKES', { size: 62, h: .36 })); title.position.set(0, 3.05, 0);
  const math = add(label(THREE, 'OUR MATH · NOT A PREDICTION', { size: 44, font: 'MONO', color: MAG, h: .25 })); math.position.set(0, 2.62, 0);
  const XL = -2.05, XR = 2.05;
  const hA = add(label(THREE, 'SAME +0.5% AS THE 200', { size: 50, font: 'MONO', color: CYAN, h: .27 })), hB = add(label(THREE, 'IF NO BOOST (STUDY)', { size: 50, font: 'MONO', color: GREY, h: .27 }));
  const v18 = add(label(THREE, '43.18', { size: 150, color: GOLD, glow: GOLD, h: .95 })), v96 = add(label(THREE, '42.96', { size: 150, color: CYAN, glow: CYAN, h: .95 }));
  const vB = add(label(THREE, '43.18', { size: 150, color: GOLD, glow: GOLD, h: .95 }));
  const sub43 = add(label(THREE, 'FIRST EVER SUB-43', { size: 62, color: '#ffffff', glow: CYAN, h: .36 })), wr = add(label(THREE, 'WR 43.03 · VAN NIEKERK 2016', { size: 40, font: 'MONO', color: GREY, h: .22 }));
  const fast = add(label(THREE, 'STILL AHEAD OF 2026\'S', { size: 52, color: '#ffffff', glow: GOLD, h: .3 })), fast2 = add(label(THREE, 'BEST: 43.38', { size: 52, color: '#ffffff', glow: GOLD, h: .3 }));
  const div = add(bar(THREE, 0x8d9ab0, { h: 1, d: .03 }));
  return { scene, camera: cam, bloom: { strength: .5, radius: .4, threshold: .8 },
    update(t) {
      title.material.opacity = fin(t, .1); math.material.opacity = fin(t, C.q);
      hA.position.set(XL, 1.85, 0); hA.material.opacity = fin(t, C.half - .3);
      const f = ease((t - C.p96) / .9);
      v18.position.set(XL, .9 + f * .3, 0); v18.material.opacity = fin(t, C.q) * (1 - f); v96.position.set(XL, .9, 0); v96.material.opacity = f;
      sub43.position.set(XL, -.15, .1); sub43.material.opacity = fin(t, C.sub43); wr.position.set(XL, -.62, 0); wr.material.opacity = fin(t, C.sub43 + .4);
      div.scale.set(.03, 3.2, 1); div.position.set(0, .5, 0); div.material.opacity = .5 * fin(t, C.nob - .3);
      hB.position.set(XR, 1.85, 0); hB.material.opacity = fin(t, C.nob - .2);
      vB.position.set(XR, .9, 0); vB.material.opacity = fin(t, C.p18 - .2);
      fast.position.set(XR, -.15, .1); fast2.position.set(XR, -.58, .1); fast.material.opacity = fast2.material.opacity = fin(t, C.fast);
      cam.position.set(Math.sin(t * .12) * .3, .3, 12.8); cam.lookAt(0, .3, 0);
    } };
}
