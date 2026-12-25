// 6b / 6c: all-time lists (best per athlete). 100: Griffith-Joyner 10.49 (1988), Thompson-Herah 10.54 (2021), Fraser-Pryce 10.60 (2021), Jefferson-Wooden 10.61 (2025).
// 200: Griffith-Joyner 21.34 (1988), Jackson 21.41 (2023), Jefferson-Wooden 21.47 (2026, -0.6 headwind), Alfred 21.51 (2026).
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, MAG, GREY } from './lib.mjs';
export function build(mode) { return async function (THREE, { W, H }) {
  await fonts(); const C = await cues(mode); const H1 = mode === 'list100';
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const title = add(label(THREE, H1 ? 'WOMEN\'S 100M · ALL-TIME' : 'WOMEN\'S 200M · ALL-TIME', { size: 62, h: .36 })); title.position.set(0, 3.05, 0);
  const R0 = H1 ? [['FLORENCE GRIFFITH-JOYNER', '10.49', '1988', '', GOLD, .2], ['THOMPSON-HERAH', '10.54', '2021', 'SUPER SPIKES', CYAN, C.eth],
                   ['FRASER-PRYCE', '10.60', '2021', 'SUPER SPIKES', CYAN, C.closest], ['JEFFERSON-WOODEN', '10.61', '2025', 'SUPER SPIKES', CYAN, C.closest + .4]]
                : [['FLORENCE GRIFFITH-JOYNER', '21.34', '1988', '', GOLD, .2], ['SHERICKA JACKSON', '21.41', '2023', 'SUPER SPIKES', CYAN, C.sj],
                   ['JEFFERSON-WOODEN', '21.47', '2026', 'INTO A HEADWIND', CYAN, C.mjw], ['JULIEN ALFRED', '21.51', '2026', 'SUPER SPIKES', CYAN, C.ja]];
  const rows = R0.map(([n, tm, yr, tag, col, t0], i) => ({ i, t0, col, N: add(label(THREE, n, { size: 52, color: '#ffffff', h: .31 })),
    T: add(label(THREE, tm, { size: 96, color: col, glow: col, h: .55 })), Y: add(label(THREE, yr, { size: 44, font: 'MONO', color: GREY, h: .24 })),
    G: tag ? add(label(THREE, tag, { size: 38, font: 'MONO', color: col, h: .21 })) : null }));
  const hl = add(bar(THREE, 0xffc83d, { h: .82, d: .02 })); hl.scale.x = 8.3;
  const gap = add(label(THREE, H1 ? 'SUPER-SPIKE ERA BEST: 10.54' : 'CLOSEST: 0.07 BEHIND', { size: 60, color: '#ffffff', glow: MAG, h: .36 })); gap.position.set(0, -2.35, .2);
  return { scene, camera: cam, bloom: { strength: .5, radius: .4, threshold: .8 },
    update(t) {
      title.material.opacity = fin(t, .1);
      for (const R of rows) { const y = 2.2 - R.i * 1.05, o = fin(t, R.t0 - .2), dx = (1 - ease((t - R.t0 + .2) / .6)) * -.8;
        at(R.N, -4.1 + dx, y + .2); at(R.Y, -4.1 + dx, y - .21); at(R.T, .55 + dx, y); R.N.material.opacity = R.Y.material.opacity = R.T.material.opacity = o;
        if (R.G) { at(R.G, 2.6 + dx, y); R.G.material.opacity = o; }
        if (R.i === 0) { hl.position.set(0, y, -.3); hl.material.opacity = .07 * o; } }
      gap.material.opacity = fin(t, (H1 ? C.sub : C.closing) - .2);
      cam.position.set(Math.sin(t * .12) * .3, .3, 12.8); cam.lookAt(0, .3, 0);
    } };
}; }
export default build('list100');
