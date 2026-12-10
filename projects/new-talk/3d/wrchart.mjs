// 3D bar chart of the 100m world record around Seoul: 9.93 Smith '83, 9.83 Johnson '87 (rescinded), 9.79 Johnson '88 (annulled), 9.92 Lewis '88
import { fonts, label, ease, clamp01 } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x05060a);
  const cam = new THREE.PerspectiveCamera(36, W / H, .1, 100);
  scene.add(new THREE.AmbientLight(0x8090b0, .9));
  const k = new THREE.DirectionalLight(0xffffff, 2.6); k.position.set(5, 9, 7); scene.add(k);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), new THREE.MeshStandardMaterial({ color: 0x0b0c12, metalness: .8, roughness: .35 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const D = [['9.93', "SMITH '83", 0x9ff3ff, null], ['9.83', "JOHNSON '87", 0xffd24a, 'RESCINDED'], ['9.79', "JOHNSON '88", 0xffd24a, 'ANNULLED'], ['9.92', "LEWIS '88", 0x9ff3ff, 'NEW RECORD']];
  const hOf = v => (10.05 - parseFloat(v)) * 15;   // faster = taller
  const bars = D.map(([v, who, col, note], i) => {
    const m = new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: .25, metalness: .4, roughness: .3 });
    const b = new THREE.Mesh(new THREE.BoxGeometry(1.5, 1, 1.5), m); b.position.x = (i - 1.5) * 2.4; scene.add(b);
    const tv = label(THREE, v, { size: 120, color: '#ffffff', h: 1.0 }); scene.add(tv);
    const tw = label(THREE, who, { size: 64, font: 'MONO', color: '#cfd6e6', h: .5 }); tw.position.set(b.position.x, -.55, 1.2); scene.add(tw);
    let tn = null; if (note) { tn = label(THREE, note, { size: 64, font: 'MB', color: note === 'NEW RECORD' ? '#7fffb0' : '#ff4040', glow: note === 'NEW RECORD' ? '#00ff88' : '#ff0000', h: .48 }); tn.material.opacity = 0; scene.add(tn); }
    return { b, m, h: hOf(v), tv, tn, i, col, cut: note && note !== 'NEW RECORD' };
  });
  const title = label(THREE, 'MEN’S 100M WORLD RECORD', { size: 80, color: '#ffffff', h: .75 }); title.position.set(0, 7.6, -1); scene.add(title);
  const red = new THREE.Color(0x5a1010);
  return { scene, camera: cam, bloom: { strength: .45, radius: .45, threshold: .85 },
    update(t) {
      for (const B of bars) {
        const g = ease((t - .3 - B.i * .45) / .9); const h = Math.max(.02, B.h * g);
        B.b.scale.y = h; B.b.position.y = h / 2; B.tv.position.set(B.b.position.x, h + .6, 0); B.tv.material.opacity = clamp01((t - .5 - B.i * .45) / .3);
        if (B.tn) { B.tn.position.set(B.b.position.x, h + 1.35, 0); B.tn.material.opacity = clamp01((t - 3.2) / .4); }
        if (B.cut) { const d = clamp01((t - 3.2) / .6); B.m.color.setHex(B.col).lerp(red, d); B.m.emissive.setHex(B.col).lerp(red, d); B.m.opacity = 1; }
      }
      cam.position.set(-2.5 + t * .55, 5.2, 19 - t * .3); cam.lookAt(0, 3.4, 0);
    } };
}
