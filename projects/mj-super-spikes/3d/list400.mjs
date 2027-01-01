// 7b–8a: 400 m all-time list. Super spikes since ~2020 (6 seasons). Ogazi 43.38 (NCAA 2026), Kebinatshipi 43.39 (Budapest 2026), Johnson 43.18 (1999), Reynolds 43.29 (1988), van Niekerk 43.03 (Rio 2016, before super spikes)
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, MAG, GREY } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts(); const C = await cues('list400');
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const era = add(label(THREE, 'SUPER SPIKES · SINCE ~2020', { size: 70, color: '#ffffff', glow: CYAN, h: .46 })); era.position.set(0, 1.4, 0);
  const six = add(label(THREE, '6 SEASONS', { size: 150, color: CYAN, glow: CYAN, h: 1.0 })); six.position.set(0, .2, 0);
  const title = add(label(THREE, '400M · ALL-TIME FASTEST', { size: 62, h: .36 })); title.position.set(0, 3.05, 0);
  const ROWS = [ // name, time, year, tag, colour, appear cue
    ['VAN NIEKERK', '43.03', '2016', 'BEFORE SUPER SPIKES', GREY, C.wvn, 'wvn'],
    ['MICHAEL JOHNSON', '43.18', '1999', 'GOLD SPIKES', GOLD, C.mj, 'mj'],
    ['BUTCH REYNOLDS', '43.29', '1988', '', GREY, C.mj + .5, ''],
    ['SAMUEL OGAZI', '43.38', '2026', 'SUPER SPIKES', CYAN, C.o38, ''],
    ['KEBINATSHIPI', '43.39', '2026', 'SUPER SPIKES', CYAN, C.k39, ''],
  ].map(([n, tm, yr, tag, col, t0, id]) => ({ id, t0, col,
    N: add(label(THREE, n, { size: 56, color: col === GREY ? '#d5dbe6' : '#ffffff', h: .33 })),
    T: add(label(THREE, tm, { size: 96, color: col, glow: col === GREY ? null : col, h: .55 })),
    Y: add(label(THREE, yr, { size: 44, font: 'MONO', color: GREY, h: .24 })),
    G: tag ? add(label(THREE, tag, { size: 40, font: 'MONO', color: col === GREY ? MAG : col, h: .22 })) : null }));
  const hl = add(bar(THREE, 0xffc83d, { h: .78, d: .02 }));
  const gap = add(label(THREE, '0.2 BEHIND MJ', { size: 60, color: '#ffffff', glow: MAG, h: .34 }));
  return { scene, camera: cam, bloom: { strength: .5, radius: .4, threshold: .8 },
    update(t) {
      const pre = 1 - fin(t, C.mj - .6); era.material.opacity = fin(t, C.since - .3) * pre; six.material.opacity = fin(t, C.six - .2) * pre;
      title.material.opacity = fin(t, C.mj - .4);
      const sh = ease((t - C.wvn + .2) / .8);   // rows slide down one slot when van Niekerk enters at the top
      ROWS.forEach((R, i) => {
        const slot = R.id === 'wvn' ? 0 : i - 1 + sh, y = 2.25 - slot * .95, o = fin(t, R.t0 - .2), dx = (1 - ease((t - R.t0 + .2) / .6)) * -.8;
        at(R.N, -4.05 + dx, y + .2); at(R.Y, -4.05 + dx, y - .2); R.N.material.opacity = R.Y.material.opacity = o;
        at(R.T, -.35 + dx, y); R.T.material.opacity = o;
        if (R.G) { at(R.G, 1.6 + dx, y); R.G.material.opacity = R.id === 'wvn' ? fin(t, C.pre) : o; }
        if (R.id === 'mj') { hl.scale.x = 8.3; hl.position.set(0, y, -.3); hl.material.opacity = .06 * o; }
      });
      at(gap, 4.1, 2.25 - (3.5 + sh) * .95 - .05, .2, 'r');
      gap.material.opacity = win(t, C.tenths, C.wvn - .4);
      cam.position.set(Math.sin(t * .12) * .3, .3, 12.8); cam.lookAt(0, .3, 0);
    } };
}
