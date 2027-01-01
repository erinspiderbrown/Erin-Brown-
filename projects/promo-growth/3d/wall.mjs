// flight through a tunnel of his real YouTube videos
import * as L from './lib.mjs';
export default async function (THREE, { W, H, renderer }) {
  await L.init(); const { scene, cam } = L.studio(THREE, renderer, W, H, { fov: 62, floor: null, fog: [3, 17] });
  const T = await Promise.all(L.YTV.map(v => L.tex(THREE, v + '.jpg'))); const R = 2.3, N = 6;
  for (let r = 0; r < 26; r++) for (let k = 0; k < N; k++) {
    const a = (k + (r % 2) * .5) / N * Math.PI * 2, g = new THREE.Group(), c = L.card(THREE, T[(r * 5 + k * 3) % T.length], 2.05, 1.153, .07); c.rotation.x = -Math.PI / 2; c.rotation.z = 0;
    const p = new THREE.Group(); p.add(c); c.rotation.set(0, 0, 0); p.position.set(Math.cos(a) * R, Math.sin(a) * R, -r * 1.35); p.lookAt(0, 0, -r * 1.35 + 3.4); scene.add(p); }
  const d = L.dust(THREE, 500, [4, 4, 40], .03); d.position.z = -16; scene.add(d);
  const red = L.glow(THREE, 0xffffff, 9, 9, 0); red.position.z = -40; scene.add(red);
  return { scene, camera: cam, bloom: { strength: .22, radius: .7, threshold: .86 }, update(t) { const z = 1 - t * 4.2 - 1.2 * Math.sin(t * 1.2); cam.position.set(Math.sin(t * .9) * .35, Math.cos(t * .7) * .25, z); cam.lookAt(Math.sin(t * .9 + .5) * .3, 0, z - 6); cam.rotation.z += t * .16; red.position.z = z - 26; } };
}
