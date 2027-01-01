// YouTube watch time per month, hours (YouTube Analytics, Sep-Dec 2026)
import * as L from './lib.mjs';
export default async function (THREE, { W, H, renderer }) {
  await L.init(); const { scene, cam } = L.studio(THREE, renderer, W, H, { fov: 39, floor: -1.35, mirror: 1 });
  const V = [['SEP', 1336135], ['OCT', 1018403], ['NOV', 3843518], ['DEC', 6341376]].map(([m, v]) => [m, v / 60]), mx = V[3][1], B = [];
  V.forEach(([m, v], i) => { const g = new THREE.Group(), h = 2.35 * v / mx, hot = i === 3, geo = new L.RoundedBoxGeometry(.86, 1, .86, 4, .05); geo.translate(0, .5, 0);
    const b = new THREE.Mesh(geo, new THREE.MeshPhysicalMaterial({ color: hot ? L.YT : 0xb9bcc4, metalness: hot ? .1 : .9, roughness: .2, clearcoat: 1, emissive: hot ? L.YT : 0xffffff, emissiveIntensity: hot ? .45 : .03 })); g.add(b);
    const n = L.text(THREE, '0', hot ? .27 : .2, { w: 640 }), l = L.text(THREE, m, .15, { font: 'B', color: '#c9cbd2' }); l.position.set(0, .17, .46); g.add(n, l); g.position.set((i - 1.5) * 1.13, -1.35, 0); scene.add(g); B.push({ g, b, n, h, v, hot }); });
  const t1 = L.text(THREE, 'YOUTUBE WATCH TIME', .17, { align: 'l' }), t2 = L.text(THREE, 'HOURS PER MONTH', .115, { font: 'B', color: '#aeb1ba', align: 'l' }); t1.position.set(-2.15, 1.72, 0); t2.position.set(-2.15, 1.46, 0); scene.add(t1, t2);
  const rg = L.glow(THREE, L.YT, 7, 6, .3); rg.position.set(1.9, .2, -2); scene.add(rg); scene.add(L.dust(THREE, 200, [8, 4, 7])); const k = new THREE.DirectionalLight(0xffffff, 2); k.position.set(3, 6, 6); scene.add(k);
  return { scene, camera: cam, bloom: { strength: .22, radius: .7, threshold: .85 }, update(t) { B.forEach((o, i) => { const u = L.ease((t - .1 - i * .2) / .65); o.b.scale.y = Math.max(.001, o.h * u); o.n.position.set(0, o.h * u + .24, .1); o.n.userData.set((o.v * u / 1000).toFixed(1) + 'K'); o.n.material.opacity = L.c01(u * 3); }); rg.material.opacity = .34 * L.ease((t - .7) / .6); const m = L.io(t / 2.9); cam.position.set(L.lerp(-1.2, .5, m), L.lerp(.2, .55, m), L.lerp(7.1, 6.7, m)); cam.lookAt(0, .2, 0); } };
}
