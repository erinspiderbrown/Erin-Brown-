// 2b–2d: two 200 m world records in five weeks: 19.66 (trials, June 1996) -> 19.32 (Olympics, Aug 1996), -0.34; second 100 m 9.20; gold spikes ~3 oz; hamstring -> missed 4x400
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, GREY } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts(); const C = await cues('wr200');
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const title = add(label(THREE, '200M WORLD RECORD · 1996', { size: 64, color: '#ffffff', h: .36 })); title.position.set(0, 3.0, 0);
  const sub = add(label(THREE, 'TWICE IN FIVE WEEKS · SAME TRACK', { size: 50, font: 'MONO', color: GREY, h: .27 })); sub.position.set(0, 2.6, 0);
  // two bars, length ∝ time above 18.8 s
  const X0 = -3.9, SC = 7.0, base = 18.8;
  const rows = [[19.66, 'US TRIALS · JUNE 1996', 0x9aa6b8, C.trials, 1.4], [19.32, 'OLYMPIC FINAL · AUG 1996', 0xffc83d, C.oly, .1]].map(([v, l, col, t0, y]) => {
    const b = bar(THREE, col, { h: .6 }); scene.add(b);
    const V = add(label(THREE, v.toFixed(2), { size: 110, color: col === 0x9aa6b8 ? '#ffffff' : GOLD, glow: col === 0x9aa6b8 ? null : '#ff9a00', h: .62 }));
    const L = add(label(THREE, l, { size: 50, font: 'MONO', color: '#ffffff', h: .27 })); return { v, b, V, L, t0, y };
  });
  const diff = add(label(THREE, '−0.34', { size: 150, color: GOLD, glow: '#ff9a00', h: .95 }));
  const diffL = add(label(THREE, 'OFF HIS OWN WORLD RECORD', { size: 50, font: 'MONO', color: '#ffffff', h: .27 }));
  // split card
  const s1 = add(label(THREE, '9.20', { size: 300, color: GOLD, glow: '#ff9a00', h: 2.0 })); const s1L = add(label(THREE, 'HIS SECOND 100M · ATLANTA FINAL', { size: 54, font: 'MONO', color: '#ffffff', h: .3 }));
  const g1 = add(label(THREE, 'GOLD NIKE SPIKES', { size: 90, color: GOLD, glow: '#ff9a00', h: .6 })); const g2 = add(label(THREE, '≈ 3 OZ EACH (NIKE’S CLAIM)', { size: 54, font: 'MONO', color: '#ffffff', h: .3 }));
  const h1 = add(label(THREE, 'HAMSTRING INJURY', { size: 80, color: '#ff4d4d', h: .5 })); const h2 = add(label(THREE, 'OUT OF THE 4×400', { size: 54, font: 'MONO', color: '#ffffff', h: .3 }));
  return { scene, camera: cam, bloom: { strength: .5, radius: .45, threshold: .8 },
    update(t) {
      const A = win(t, 0, C.second - .5);
      title.material.opacity = sub.material.opacity = A * fin(t, C.twice - .6);
      for (const R of rows) {
        const g = ease((t - R.t0 + .3) / 1.0), len = (R.v - base) * SC * g;
        R.b.scale.x = Math.max(.01, len); R.b.position.set(X0 + len / 2, R.y, 0); R.b.material.opacity = A * fin(t, R.t0 - .3);
        at(R.V, X0 + len + .15, R.y, .3); R.V.material.opacity = A * fin(t, R.t0 + .4); at(R.L, X0, R.y - .6); R.L.material.opacity = A * fin(t, R.t0 - .1);
      }
      diff.position.set(1.6, -1.35, .4); diffL.position.set(1.6, -2.05, .4); diff.material.opacity = A * fin(t, C.third - .1); diffL.material.opacity = A * fin(t, C.third + .2);
      const B = win(t, C.second - .3, C.gold - .4); s1.material.opacity = B * fin(t, C.split - .3); s1L.material.opacity = B; s1.position.set(0, .7, 0); s1L.position.set(0, -.75, 0);
      const s = 1 + .08 * Math.max(0, 1 - Math.abs(t - C.split) / .3); s1.scale.set(2.0 * s * s1.userData.ar, 2.0 * s, 1);
      const G = fin(t, C.gold - .3); g1.material.opacity = G; g2.material.opacity = G * fin(t, C.gold + .2); g1.position.set(0, 1.5, 0); g2.position.set(0, .85, 0);
      h1.material.opacity = h2.material.opacity = fin(t, C.ham - .2); h1.position.set(0, -.3, 0); h2.position.set(0, -.9, 0);
      cam.position.set(Math.sin(t * .17) * .4, .3, 12.8 - .01 * t); cam.lookAt(0, .2, 0);
    } };
}
