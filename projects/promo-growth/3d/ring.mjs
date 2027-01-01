// carousel of his real TikTok covers, spinning backwards and settling
import * as L from './lib.mjs';
export default async function (THREE, { W, H, renderer }) {
  await L.init(); const { scene, cam } = L.studio(THREE, renderer, W, H, { fov: 30, floor: -1.25, mirror: 1, fog: [7, 15] });
  const T = await Promise.all(L.TTV.map(v => L.tex(THREE, v + '.jpg'))); const g = new THREE.Group(); scene.add(g); const N = 12, R = 2.9;
  for (let i = 0; i < N; i++) { const c = L.card(THREE, T[i % T.length], 1.2, 2.13, .09), a = i / N * Math.PI * 2; c.position.set(Math.sin(a) * R, 0, Math.cos(a) * R); c.rotation.y = a; g.add(c); }
  const x = L.glow(THREE, L.TT_C, 9, 6, .2), y = L.glow(THREE, L.TT_R, 9, 6, .2); x.position.set(-3, .6, -4); y.position.set(3, .2, -4); scene.add(x, y); scene.add(L.dust(THREE, 240, [9, 4, 9]));
  return { scene, camera: cam, bloom: { strength: .2, radius: .7, threshold: .86 }, update(t) { g.rotation.y = 7.2 * (1 - L.ease(t / 2.9)) + t * .07; cam.position.set(Math.sin(t * .4) * .5, .42 - t * .06, 8.5 - t * .28); cam.lookAt(0, -.06, 0); } };
}
