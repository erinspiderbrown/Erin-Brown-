// 4a–4c: 19.32 stood 12 years (1996 -> Bolt 19.30, 2008, by 0.02); same Games: 400 m 43.49 Olympic record; 2000: 300 m 30.85 world best; speed + strength
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, GREY } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts(); const C = await cues('span');
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const line = bar(THREE, 0xffc83d, { h: .07, d: .07 }); scene.add(line);
  const a = add(label(THREE, '19.32', { size: 150, color: GOLD, glow: '#ff9a00', h: .9 })), aL = add(label(THREE, 'JOHNSON · 1996', { size: 50, font: 'MONO', color: '#ffffff', h: .27 }));
  const b = add(label(THREE, '19.30', { size: 150, color: CYAN, glow: CYAN, h: .9 })), bL = add(label(THREE, 'BOLT · 2008', { size: 50, font: 'MONO', color: '#ffffff', h: .27 }));
  const yrs = add(label(THREE, 'STOOD 12 YEARS', { size: 80, color: '#ffffff', h: .48 })), d2 = add(label(THREE, 'BEAT BY 0.02', { size: 60, color: CYAN, h: .36 }));
  const title = add(label(THREE, '200M WORLD RECORD', { size: 60, color: '#ffffff', h: .34 }));
  const cards = [['43.49', '400M · OLYMPIC RECORD · ATLANTA 1996', C.r400, 1.0], ['30.85', '300M · WORLD BEST AT THE TIME · 2000', C.r300, -.9]].map(([v, l, t0, y]) => ({
    V: add(label(THREE, v, { size: 170, color: GOLD, glow: '#ff9a00', h: 1.05 })), L: add(label(THREE, l, { size: 50, font: 'MONO', color: '#ffffff', h: .27 })), t0, y }));
  const sp = add(label(THREE, 'SPEED', { size: 120, color: CYAN, glow: CYAN, h: .75 })), st = add(label(THREE, '+ STRENGTH', { size: 120, color: GOLD, glow: '#ff9a00', h: .75 }));
  return { scene, camera: cam, bloom: { strength: .5, radius: .45, threshold: .8 },
    update(t) {
      const A = win(t, 0, C.r400 - .6);
      title.material.opacity = A * fin(t, .2); title.position.set(0, 2.9, 0);
      a.material.opacity = aL.material.opacity = A * fin(t, C.stood - .3); at(a, -4.0, 1.5); at(aL, -4.0, .85);
      const g = ease((t - C.twelve + .3) / 2.2); line.scale.x = Math.max(.01, 7.6 * g); line.position.set(-3.8 + 3.8 * g, .2, 0); line.material.opacity = A * fin(t, C.twelve - .3);
      yrs.material.opacity = A * fin(t, C.twelve); yrs.position.set(0, -.45, 0);
      b.material.opacity = bL.material.opacity = A * fin(t, C.bolt - .2); at(b, 4.0, 1.5, 0, 'r'); at(bL, 4.0, .85, 0, 'r');
      d2.material.opacity = A * fin(t, C.two); d2.position.set(0, -1.2, 0);
      const B = win(t, C.r400 - .4, C.speed - .5);
      for (const c of cards) { const o = B * fin(t, c.t0 - .3); c.V.material.opacity = c.L.material.opacity = o; c.V.position.set(0, c.y + .45 + .2 * (1 - ease((t - c.t0 + .3) / .5)), 0); c.L.position.set(0, c.y - .35, 0); }
      sp.material.opacity = fin(t, C.speed - .2); st.material.opacity = fin(t, C.strength - .2); sp.position.set(0, 1.1, 0); st.position.set(0, -.2, 0);
      cam.position.set(Math.sin(t * .15) * .4, .3, 12.8 - .01 * t); cam.lookAt(0, .2, 0);
    } };
}
