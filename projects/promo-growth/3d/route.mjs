// long videos fly to YouTube, one-minute videos fly to TikTok
import * as L from './lib.mjs';
export default async function (THREE, { W, H, renderer }) {
  await L.init(); const { scene, cam } = L.studio(THREE, renderer, W, H, { fov: 33, floor: -1.35, mirror: 1 }); const yt = L.youtube(THREE, 1.15), tt = L.tiktok(THREE, 1.1); yt.position.set(-1.25, .62, -.6); tt.position.set(1.25, .66, -.6); scene.add(yt, tt);
  const q = (s, x, c) => { const a = L.text(THREE, s, .17, {}), b = L.text(THREE, c, .1, { font: 'B', color: '#b9bbc2' }); a.position.set(x, -.28, .2); b.position.set(x, -.55, .2); scene.add(a, b); }; q('5+ MIN', -1.25, 'LONG VIDEOS'); q('1 MIN', 1.25, 'SHORT VIDEOS');
  const A = [], B = []; for (let i = 0; i < 6; i++) { const a = L.card(THREE, await L.tex(THREE, L.YTV[i] + '.jpg'), .96, .54, .04), b = L.card(THREE, await L.tex(THREE, L.TTV[i] + '.jpg'), .42, .747, .04); scene.add(a, b); A.push(a); B.push(b); }
  const a = L.glow(THREE, L.YT, 5, 5, .35), b = L.glow(THREE, L.TT_C, 5, 5, .3); a.position.set(-1.6, .6, -2); b.position.set(1.7, .6, -2); scene.add(a, b); scene.add(L.dust(THREE, 200, [8, 4, 7])); const k = new THREE.DirectionalLight(0xffffff, 2); k.position.set(2, 5, 6); scene.add(k);
  const fly = (g, i, t, sx) => { const u = ((t * .62 + i / 6) % 1 + 1) % 1, e = u * u * (3 - 2 * u); g.position.set(L.lerp(sx * .62 + Math.sin(i * 2.1) * .3, sx * 1.25, e), L.lerp(1.05, .66, e) + Math.sin(e * 3.14) * .25, L.lerp(3.6, -.5, e)); g.rotation.set(.4 * (1 - e), (1 - e) * sx * .6, Math.sin(i * 3) * .25 * (1 - e)); g.scale.setScalar(Math.max(.01, 1 - Math.pow(e, 6))); };
  return { scene, camera: cam, bloom: { strength: .22, radius: .7, threshold: .88 }, update(t) { A.forEach((g, i) => fly(g, i, t, -1)); B.forEach((g, i) => fly(g, i, t + .8, 1)); yt.rotation.y = .25 + Math.sin(t * 1.4) * .15; tt.rotation.y = -.25 + Math.sin(t * 1.4 + 1) * .15; cam.position.set(Math.sin(t * .6) * .4, .35, 7.2 - t * .1); cam.lookAt(0, .05, 0); } };
}
