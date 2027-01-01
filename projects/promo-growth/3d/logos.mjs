import * as L from './lib.mjs';
export default async function (THREE, { W, H, renderer }) {   // 3.6 s: both platforms, his real handles and audiences
  await L.init(); const { scene, cam } = L.studio(THREE, renderer, W, H, { fov: 32, floor: null });
  const a = L.tiktok(THREE, 2.25), b = L.youtube(THREE, 2.7); a.position.y = 2.35; b.position.y = -.15; scene.add(a, b);
  const ga = L.glow(THREE, L.TT_C, 8, 7, .16), gb = L.glow(THREE, L.YT, 9, 7, .3); ga.position.set(-.6, 2.1, -2); gb.position.set(0, -.15, -2); scene.add(ga, gb); const gc = L.glow(THREE, L.TT_R, 8, 7, .16); gc.position.set(1.2, 2, -2); scene.add(gc);
  const d = L.dust(THREE, 320, [9, 9, 9]); scene.add(d);
  const k = new THREE.DirectionalLight(0xffffff, 2); k.position.set(3, 6, 6); scene.add(k);
  return { scene, camera: cam, bloom: { strength: .28, radius: .7, threshold: .8 }, update(t) {
    const u = L.back(t / .75), v = L.back((t - 2.25) / .6);
    a.scale.setScalar(Math.max(.001, u)); a.rotation.y = (1 - L.ease(t / 1.3)) * -4 + Math.sin(t * 1.1) * .3 - .15;
    b.scale.setScalar(Math.max(.001, v)); b.rotation.y = (1 - L.ease((t - 2.25) / 1.0)) * 4 + Math.sin(t * 1.1 + 2) * .28;
    ga.material.opacity = gc.material.opacity = .2 * L.c01(u); gb.material.opacity = .34 * L.c01(v);
    const m = L.io(t / 3.3); cam.position.set(L.lerp(1.5, -1.1, m), L.lerp(1.5, .7, m), L.lerp(11.6, 13.8, m)); cam.lookAt(0, L.lerp(1.5, .25, L.io((t - 1.3) / 1.5)), 0); d.rotation.y = t * .08; } };
}
