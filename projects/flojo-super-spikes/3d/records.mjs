// 1b: both world records set in 1988, standing 38 years (10.49 Indianapolis 16 Jul 1988; 21.34 Seoul 29 Sep 1988)
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, MAG, GREY } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts(); const C = await cues('records');
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const title = add(label(THREE, 'WOMEN\'S WORLD RECORDS', { size: 62, h: .36 })); title.position.set(0, 3.05, 0);
  const yrs = add(label(THREE, '38 YEARS', { size: 160, color: GOLD, glow: GOLD, h: 1.05 })); yrs.position.set(0, 1.75, 0);
  const since = add(label(THREE, 'SET IN 1988 · STILL STANDING', { size: 44, font: 'MONO', color: GREY, h: .24 })); since.position.set(0, .95, 0);
  const cards = [['100M', '10.49', 'INDIANAPOLIS · 16 JUL 1988', -2.05, C.r100], ['200M', '21.34', 'SEOUL · 29 SEP 1988', 2.05, C.r200]].map(([e, v, s, x, t0]) => {
    const b = add(bar(THREE, 0x16202e, { h: 2.1, d: .1 })); b.scale.x = 3.7;
    return { x, t0, b, E: add(label(THREE, e, { size: 56, color: CYAN, h: .32 })), V: add(label(THREE, v, { size: 150, color: '#ffffff', glow: CYAN, h: .95 })), S: add(label(THREE, s, { size: 34, font: 'MONO', color: GREY, h: .19 })) };
  });
  const nob = add(label(THREE, 'NOBODY HAS RUN FASTER', { size: 66, color: '#ffffff', glow: MAG, h: .38 })); nob.position.set(0, -2.75, .2);
  return { scene, camera: cam, bloom: { strength: .5, radius: .4, threshold: .8 },
    update(t) {
      title.material.opacity = fin(t, .1); yrs.material.opacity = fin(t, C.years - .2); since.material.opacity = fin(t, C.years + .3);
      const s = 1 + .15 * (1 - ease((t - C.years + .2) / .5)); yrs.scale.set(yrs.userData.ar * 1.05 * s, 1.05 * s, 1);
      for (const K of cards) { const o = fin(t, K.t0 - .2), dy = (1 - ease((t - K.t0 + .2) / .6)) * -.6;
        K.b.position.set(K.x, -.75 + dy, -.2); K.b.material.opacity = .9 * o; K.E.position.set(K.x, .0 + dy, 0); K.V.position.set(K.x, -.75 + dy, 0); K.S.position.set(K.x, -1.5 + dy, 0);
        K.E.material.opacity = K.V.material.opacity = K.S.material.opacity = o; }
      nob.material.opacity = fin(t, C.nobody - .1);
      cam.position.set(Math.sin(t * .15) * .35, .3, 12.8); cam.lookAt(0, .3, 0);
    } };
}
