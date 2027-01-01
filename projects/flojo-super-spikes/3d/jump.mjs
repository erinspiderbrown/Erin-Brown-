// 2c–2c2 / 3b2–3c: Flo-Jo's season bests, 1987 -> 1988. 100: 10.96 -> 10.49 (0.0 wind) ; 200: 21.96 -> 21.34 (+1.3, legal)
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, MAG, GREY } from './lib.mjs';
export function build(mode) { return async function (THREE, { W, H }) {
  await fonts(); const C = await cues(mode); const H1 = mode === 'jump100';
  const [ev, a, b, d] = H1 ? ['100M', '10.96', '10.49', '−0.47'] : ['200M', '21.96', '21.34', '−0.62'];
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const title = add(label(THREE, `FLO-JO · ${ev} · SEASON BEST`, { size: 62, h: .36 })); title.position.set(0, 3.05, 0);
  const yA = add(label(THREE, '1987', { size: 54, font: 'MONO', color: GREY, h: .3 })), yB = add(label(THREE, '1988', { size: 54, font: 'MONO', color: GOLD, h: .3 }));
  const vA = add(label(THREE, a, { size: 140, color: '#d5dbe6', h: .9 })), vB = add(label(THREE, b, { size: 170, color: GOLD, glow: GOLD, h: 1.1 }));
  const arrow = add(bar(THREE, 0x3df2ff, { h: .07, d: .05 }));
  const dl = add(label(THREE, d + ' SEC', { size: 110, color: '#ffffff', glow: MAG, h: .7 })); dl.position.set(0, -1.55, .2);
  const ctx = add(label(THREE, H1 ? 'IN ONE YEAR · IN THE 100' : 'IN ONE YEAR', { size: 46, font: 'MONO', color: GREY, h: .25 })); ctx.position.set(0, -2.35, .2);
  const wind = H1 ? null : add(label(THREE, 'WIND +1.3 · LEGAL', { size: 70, color: CYAN, glow: CYAN, h: .42 }));
  return { scene, camera: cam, bloom: { strength: .5, radius: .4, threshold: .8 },
    update(t) {
      title.material.opacity = fin(t, .1);
      const oA = fin(t, (H1 ? C.b96 : C.b96) - .3), oB = fin(t, (H1 ? C.b49 : C.b96 + 1.2) - .2);
      yA.position.set(-2.4, 1.75, 0); vA.position.set(-2.4, .7, 0); yA.material.opacity = vA.material.opacity = oA;
      const dx = (1 - ease((t - (H1 ? C.b49 : C.b96 + 1.2) + .2) / .6)) * .8;
      yB.position.set(2.3 + dx, 1.75, 0); vB.position.set(2.3 + dx, .7, 0); yB.material.opacity = vB.material.opacity = oB;
      const g = ease((t - (H1 ? C.b49 : C.b96 + 1.2) + .4) / .6); arrow.scale.x = Math.max(.01, 1.1 * g); arrow.position.set(-.55 + .55 * g, .7, 0); arrow.material.opacity = oB;
      const td = H1 ? C.half : C.six; dl.material.opacity = ctx.material.opacity = fin(t, td - .2) * (wind ? 1 - fin(t, C.legal - .5) : 1);
      if (wind) { wind.position.set(0, -1.6, .2); wind.material.opacity = fin(t, C.legal - .1); }
      cam.position.set(Math.sin(t * .13) * .35, .3, 12.8); cam.lookAt(0, .3, 0);
    } };
}; }
export default build('jump100');
