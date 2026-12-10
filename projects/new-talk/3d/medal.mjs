// Gold medal spins in, then splits in half and drains to grey under a red light ("they take away my gold medal")
import { fonts, ease, clamp01 } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x040406);
  const cam = new THREE.PerspectiveCamera(32, W / H, .1, 100); cam.position.set(0, .6, 12);
  scene.add(new THREE.AmbientLight(0x404050, .9));
  const key = new THREE.SpotLight(0xfff0d0, 480, 40, .55, .5); key.position.set(4, 6, 8); scene.add(key);
  const rim = new THREE.PointLight(0x6fa8ff, 40, 30); rim.position.set(-5, 2, -3); scene.add(rim);
  const red = new THREE.PointLight(0xff1a1a, 0, 30); red.position.set(0, -1, 5); scene.add(red);
  // face texture: rings + SEOUL 1988 + 100M
  const cv = document.createElement('canvas'); cv.width = cv.height = 1024; const c = cv.getContext('2d');
  const g = c.createRadialGradient(512, 512, 100, 512, 512, 512); g.addColorStop(0, '#f6d77a'); g.addColorStop(1, '#b8862b');
  c.fillStyle = g; c.fillRect(0, 0, 1024, 1024);
  c.strokeStyle = '#8a6216'; c.lineWidth = 18; for (const r of [470, 400]) { c.beginPath(); c.arc(512, 512, r, 0, 7); c.stroke(); }
  c.save(); c.translate(512,512); c.rotate(-Math.PI/2); c.translate(-512,-512); c.fillStyle = '#7a5410'; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.font = '120px MB'; c.fillText('SEOUL', 512, 420); c.font = '170px MB'; c.fillText('1988', 512, 580);
  c.font = '60px MB'; c.fillText('100 M', 512, 720); c.restore();
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
  const gold = new THREE.MeshStandardMaterial({ color: 0xffd27a, metalness: 1, roughness: .28 });
  const face = new THREE.MeshStandardMaterial({ map: tex, metalness: .85, roughness: .32 });
  const R = 2, T = .28, halves = [];
  for (const k of [0, 1]) {
    // half disc: theta from k*PI, length PI; groups: side, top, bottom
    const geo = new THREE.CylinderGeometry(R, R, T, 96, 1, false, k * Math.PI, Math.PI);
    geo.rotateX(Math.PI / 2);
    const cap = new THREE.Mesh(geo, [gold, face, face]);
    const grp = new THREE.Group(); grp.add(cap);
    // flat inner cut face
    const cut = new THREE.Mesh(new THREE.PlaneGeometry(T, 2 * R), gold); cut.rotation.y = Math.PI / 2; grp.add(cut);
    halves.push(grp); scene.add(grp);
  }
  // ribbon
  const rib = new THREE.MeshStandardMaterial({ color: 0x1d3fbf, roughness: .6 });
  const ribbon = new THREE.Group();
  for (const s of [-1, 1]) { const m = new THREE.Mesh(new THREE.BoxGeometry(.9, 4, .04), rib); m.position.set(s * .55, R + 1.7, -.05); m.rotation.z = s * .22; ribbon.add(m); }
  scene.add(ribbon);
  const col0 = new THREE.Color(0xffd27a), grey = new THREE.Color(0x4a4a4e);
  return { scene, camera: cam, bloom: { strength: .55, radius: .5, threshold: .75 },
    update(t) {
      const spin = (1 - ease(t / 1.8)) * Math.PI * 4;
      const split = ease((t - 3.0) / 1.3);
      for (const [i, h] of halves.entries()) {
        const sgn = i === 0 ? 1 : -1;          // half 0 covers +x side
        h.rotation.y = spin; h.position.set(sgn * split * 1.4, -split * (i ? .6 : .2), 0);
        h.rotation.z = sgn * -split * .35;
      }
      ribbon.rotation.y = spin * .2; ribbon.position.y = split * .8; ribbon.children.forEach(m => m.material.opacity = 1);
      const d = clamp01((t - 3.1) / 1.4); gold.color.copy(col0).lerp(grey, d); face.color.setRGB(1 - .65 * d, 1 - .65 * d, 1 - .62 * d);
      gold.roughness = .28 + .4 * d; red.intensity = 80 * clamp01((t - 3.0) / .4) * (1 + .2 * Math.sin(t * 9));
      key.intensity = 480 - 260 * d;
      cam.position.z = 12 - t * .3;
    } };
}
