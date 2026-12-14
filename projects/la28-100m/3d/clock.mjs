// NBC schedule (subject to change): women's 100 m semis 8:43 pm ET, final 10:45 pm ET = 7:45 pm in LA, Sat 15 July 2028.
// cue times from section 6 start (126.9 s)
import { fonts, label, ease, clamp01, stage, hudOn, txt, fadeIn } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const { scene, cam } = stage(THREE, W, H, { fog: [20, 60] });
  const mkClock = (x, col) => {
    const g = new THREE.Group(); g.position.set(x, 3.2, 0); scene.add(g);
    const face = new THREE.Mesh(new THREE.CylinderGeometry(2.4, 2.4, .3, 64), new THREE.MeshStandardMaterial({ color: 0x0c1220, roughness: .3, metalness: .6 })); face.rotation.x = Math.PI / 2; g.add(face);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(2.45, .09, 12, 96), new THREE.MeshBasicMaterial({ color: col })); g.add(ring);
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, m = new THREE.Mesh(new THREE.BoxGeometry(.08, i % 3 ? .25 : .45, .05), new THREE.MeshBasicMaterial({ color: 0xdfe8f2 }));
      m.position.set(Math.sin(a) * 2.05, Math.cos(a) * 2.05, .18); m.rotation.z = -a; g.add(m); }
    const hand = (len, w, c) => { const p = new THREE.Group(); const m = new THREE.Mesh(new THREE.BoxGeometry(w, len, .06), new THREE.MeshBasicMaterial({ color: c })); m.position.y = len / 2; p.add(m); p.position.z = .22; g.add(p); return p; };
    const hh = hand(1.25, .16, 0xffffff), mh = hand(1.85, .09, col);
    const hub = new THREE.Mesh(new THREE.CylinderGeometry(.14, .14, .1, 16), new THREE.MeshBasicMaterial({ color: col })); hub.rotation.x = Math.PI / 2; hub.position.z = .26; g.add(hub);
    g.scale.setScalar(.001); return { g, hh, mh, set(mins) { this.mh.rotation.z = -mins / 60 * Math.PI * 2; this.hh.rotation.z = -mins / 720 * Math.PI * 2; } }; };
  const LA = mkClock(-3.1, 0xff4f9a), ET = mkClock(3.1, 0x4fe8ff);
  const lLA = txt(THREE, scene, 'LOS ANGELES', { size: 64, font: 'MONO', color: '#ffd0e4', h: .42 }, [-3.1, .45, 0]);
  const lET = txt(THREE, scene, 'EAST COAST', { size: 64, font: 'MONO', color: '#c9f6ff', h: .42 }, [3.1, .45, 0]);
  const vLA = txt(THREE, scene, '7:45 PM', { size: 100, color: '#ff4f9a', glow: '#ff4f9a', h: .62 }, [-3.1, -.25, .3]);
  const vET = txt(THREE, scene, '10:45 PM', { size: 100, color: '#4fe8ff', glow: '#4fe8ff', h: .62 }, [3.1, -.25, .3]);
  const sET = txt(THREE, scene, 'SEMIS ~8:40 PM', { size: 70, font: 'MONO', color: '#c9f6ff', h: .42 }, [3.1, 6.3, 0]);
  const fin = hudOn(THREE, cam, 'FINAL', { size: 90, color: '#ffffff', h: .26 }, 1.7);
  const pt = hudOn(THREE, cam, 'SAT 15 JULY · PRIME TIME', { size: 96, color: '#ffe08a', glow: '#ffc83d', h: .3 }, -1.55);
  const src = hudOn(THREE, cam, 'NBC OLYMPICS SCHEDULE · TIMES SUBJECT TO CHANGE', { size: 40, font: 'MONO', color: '#7c8a99', h: .1 }, -1.95);
  const lerpM = (t, t0, d, a, b) => a + (b - a) * ease((t - t0) / d);
  return { scene, camera: cam, bloom: { strength: .6, radius: .5, threshold: .5 },
    update(t) {
      const a = t / 24; cam.position.set(-1.2 + 2.4 * a, 4.0, 19.5 - 1.5 * a); cam.lookAt(0, 2.9, 0);
      LA.g.scale.setScalar(ease((t - .3) / .5) || .001); ET.g.scale.setScalar(ease((t - 4.9) / .5) || .001);
      // LA clock spins to 7:45 on "7:45" (+2.2); ET to 10:45 on "11 o'clock" (+5.2); ET back to 8:43 on "semis" (+12.2), then to 10:45 on "final" (+15.4)
      LA.set(lerpM(t, .5, 1.8, 12 * 60, 19 * 60 + 45));
      let m = lerpM(t, 5.0, 1.4, 12 * 60, 22 * 60 + 45);
      if (t > 12.0) m = lerpM(t, 12.0, 1.0, 22 * 60 + 45, 20 * 60 + 43);
      if (t > 15.2) m = lerpM(t, 15.2, 1.0, 20 * 60 + 43, 22 * 60 + 45);
      ET.set(m);
      lLA.material.opacity = fadeIn(t, .6); vLA.material.opacity = fadeIn(t, 2.2);
      lET.material.opacity = fadeIn(t, 5.0); vET.material.opacity = fadeIn(t, 5.6) * (t < 12 || t > 15.6 ? 1 : .25);
      sET.material.opacity = fadeIn(t, 12.6) * (1 - fadeIn(t, 15.4));
      fin.material.opacity = fadeIn(t, .4) * (1 - fadeIn(t, 12, .3)) + fadeIn(t, 15.6) * (t > 12 ? 1 : 0);
      pt.material.opacity = fadeIn(t, 21.4); src.material.opacity = fadeIn(t, 17.5) * .95;
    } };
}
