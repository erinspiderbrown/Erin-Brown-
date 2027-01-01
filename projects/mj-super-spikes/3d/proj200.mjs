// 6a–6c: our math. 19.32 × (1 − 0.5%) = 19.22 ; × (1 − 0.95%) = 19.14. All-time refs: Lyles 19.31, Blake 19.26, Bolt 19.19 (WR)
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, MAG, GREY } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts(); const C = await cues('proj200');
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const X = v => -3.9 + (19.40 - v) / 0.30 * 7.8, LY = -.55;          // faster = right
  const title = add(label(THREE, 'PRIME MJ + SUPER SPIKE BOOST', { size: 62, h: .36 })); title.position.set(0, 3.05, 0);
  const sub = add(label(THREE, 'OUR MATH · 19.32 MINUS THE STUDY\'S BOOST', { size: 42, font: 'MONO', color: GREY, h: .23 })); sub.position.set(0, 2.65, 0);
  const line = add(bar(THREE, 0x8d9ab0, { h: .05, d: .05 })); line.scale.x = 8.0; line.position.set(0, LY, 0);
  const ends = [['19.40', 19.40], ['19.10', 19.10]].map(([s, v]) => { const L = add(label(THREE, s, { size: 40, font: 'MONO', color: '#5f6d84', h: .22 })); L.position.set(X(v), LY - .32, 0); return L; });
  const refs = [['LYLES 19.31', 19.31, -1.15, C.lyles], ['BLAKE 19.26', 19.26, -1.7, C.lyles + .4], ['BOLT 19.19 · WR', 19.19, -1.15, C.bolt]].map(([s, v, y, t0]) => {
    const tk = add(bar(THREE, 0xffffff, { h: 1, d: .04 })); tk.scale.set(.04, Math.abs(y - LY) - .15, 1); tk.position.set(X(v), (y + LY) / 2 + .05, 0);
    const L = add(label(THREE, s, { size: 46, color: '#ffffff', h: .28 })); L.position.set(X(v), y - .12, 0); return { tk, L, t0, hot: s.startsWith('BOLT') ? C.bolt : C.lyles };
  });
  const ghost = add(label(THREE, '19.32 · 1996', { size: 46, font: 'MONO', color: GREY, h: .26 })); ghost.position.set(X(19.32), LY + .45, 0);
  const vals = ['19.32', '19.22', '19.14'].map(s => add(label(THREE, s, { size: 130, color: GOLD, glow: GOLD, h: .82 })));
  const tags = [['', 0], ['+0.5% → 19.22', C.half], ['+0.95% (TOP 20) → 19.14', C.top20]].map(([s, t0]) => s && add(label(THREE, s, { size: 50, font: 'MONO', color: CYAN, h: .27 })));
  const stem = add(bar(THREE, 0xffc83d, { h: 1, d: .06 })); const dot = add(new THREE.Mesh(new THREE.SphereGeometry(.13, 24, 16), new THREE.MeshStandardMaterial({ color: 0xffc83d, emissive: 0xffc83d, emissiveIntensity: 1.2, transparent: true, opacity: 0 })));
  const callL = add(label(THREE, 'FASTER THAN LYLES', { size: 52, color: '#ffffff', glow: CYAN, h: .3 })), callB = add(label(THREE, 'UNDER BOLT\'S 19.19', { size: 52, color: '#ffffff', glow: MAG, h: .3 }));
  const math = add(label(THREE, 'OUR MATH · NOT A PREDICTION', { size: 60, color: MAG, glow: MAG, h: .36 })); math.position.set(0, 2.65, .2);
  return { scene, camera: cam, bloom: { strength: .5, radius: .4, threshold: .8 },
    update(t) {
      title.material.opacity = fin(t, .1); sub.material.opacity = fin(t, .3) * (1 - fin(t, C.math - .3)); math.material.opacity = fin(t, C.math);
      line.material.opacity = fin(t, .2); for (const E of ends) E.material.opacity = .9 * fin(t, .4);
      for (const R of refs) { const o = fin(t, R.t0 - .3); R.tk.material.opacity = .6 * o; R.L.material.opacity = o; }
      const v = 19.32 - .10 * ease((t - C.p22) / 1.1) - .08 * ease((t - C.p14) / 1.1), x = X(v), ok = fin(t, C.took - .3);
      ghost.material.opacity = .8 * fin(t, C.p22 + .2);
      const k = t < C.p22 + .55 ? 0 : t < C.p14 + .55 ? 1 : 2;
      vals.forEach((V, i) => { V.position.set(x, 1.55, .1); V.material.opacity = ok * (i === k ? 1 : 0); });
      tags.forEach((T, i) => { if (!T) return; T.position.set(Math.min(x, 4.1 - T.scale.x / 2), .9, .1); T.material.opacity = i === 1 ? win(t, C.half, C.top20 - .4) : fin(t, C.top20); });
      stem.scale.set(.05, .95, 1); stem.position.set(x, LY + .5, 0); stem.material.opacity = ok; dot.position.set(x, LY, .05); dot.material.opacity = ok;
      callL.position.set(-1.0, 2.2, .1); callL.material.opacity = win(t, C.lyles, C.top20 - .2);
      callB.position.set(-1.0, 2.2, .1); callB.scale.multiplyScalar(1); callB.material.opacity = win(t, C.bolt, C.math - .3);
      cam.position.set(Math.sin(t * .12) * .3, .3, 12.8); cam.lookAt(0, .3, 0);
    } };
}
