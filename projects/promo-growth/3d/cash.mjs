// one stack of cash becomes three (no income figures are shown: none were given)
import * as L from './lib.mjs'; import { bill } from './bill.mjs';
export default async function (THREE, { W, H, renderer }) {
  await L.init(); const { scene, cam } = L.studio(THREE, renderer, W, H, { fov: 36, floor: -1.2, mirror: .5 }); const top = L.canvasTex(THREE, 1024, 440, bill);
  const side = L.canvasTex(THREE, 512, 64, (x) => { x.fillStyle = '#d5dccb'; x.fillRect(0, 0, 512, 64); for (let i = 0; i < 64; i += 2) { x.fillStyle = `rgba(50,80,60,${.15 + (i * 7 % 5) * .07})`; x.fillRect(0, i, 512, 1); } x.fillStyle = '#c99a3c'; x.fillRect(206, 0, 100, 64); });
  const s = new THREE.MeshStandardMaterial({ map: side, roughness: .8 }), s2 = new THREE.MeshStandardMaterial({ color: 0xb4c2a6, roughness: .8 }), t = new THREE.MeshStandardMaterial({ map: top, roughness: .7, envMapIntensity: .5 }), band = new THREE.MeshPhysicalMaterial({ color: 0xd9a441, metalness: .6, roughness: .3 });
  const g = new THREE.BoxGeometry(1.5, .2, .65), bg = new THREE.BoxGeometry(.3, .204, .656), P = [];
  for (const [c, x, z, n, t0] of [[0, 0, .25, 7, -1], [1, -1.72, -.15, 7, .35], [2, 1.72, -.15, 7, .75]]) for (let i = 0; i < n; i++) { const o = new THREE.Group(), m = new THREE.Mesh(g, [s2, s2, t, t, s, s]), b = new THREE.Mesh(bg, band); o.add(m, b); o.userData = { x: x + Math.sin(i * 9.1 + c) * .03, z: z + Math.cos(i * 5.3 + c) * .025, y: -1.2 + .1 + i * .205, r: Math.sin(i * 3.7 + c * 2) * .05, t0: t0 + i * .07 }; scene.add(o); P.push(o); }
  const a = L.glow(THREE, L.GOLD, 9, 6, .35); a.position.set(0, .4, -2.6); scene.add(a); scene.add(L.dust(THREE, 260, [8, 4, 6], .035, L.GOLD)); const k = new THREE.DirectionalLight(0xfff0d8, 1.1); k.position.set(-3, 6, 6); scene.add(k); scene.add(new THREE.AmbientLight(0xffffff, .1));
  return { scene, camera: cam, bloom: { strength: .2, radius: .7, threshold: .9 }, update(t) { P.forEach(o => { const q = o.userData, u = L.c01((t - q.t0) / .34); o.visible = u > 0; o.position.set(q.x, q.y + (1 - u * u) * 4, q.z); o.rotation.y = q.r + (1 - u) * .8; }); cam.position.set(-1.9 + t * 1.3, 2.1, 7.4 - t * .25); cam.lookAt(0, -.3, 0); } };
}
