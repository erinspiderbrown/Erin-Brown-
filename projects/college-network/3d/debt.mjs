// Towers of cash rising out of a dark glossy floor, red warning light (student debt)
export default async function (THREE, { W, H }) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x050505); scene.fog = new THREE.Fog(0x050505, 14, 42);
  const cam = new THREE.PerspectiveCamera(38, W / H, .1, 200);
  scene.add(new THREE.AmbientLight(0x404040, .6));
  const key = new THREE.SpotLight(0xffe2b0, 300, 60, .5, .6); key.position.set(6, 14, 8); scene.add(key);
  const red = new THREE.PointLight(0xff2a2a, 70, 40); red.position.set(-6, 3, -6); scene.add(red);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(200, 200), new THREE.MeshStandardMaterial({ color: 0x0a0a0a, metalness: .9, roughness: .25 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  // a bill texture
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 220; const c = cv.getContext('2d');
  c.fillStyle = '#7e9a7a'; c.fillRect(0, 0, 512, 220); c.strokeStyle = '#3d5a3c'; c.lineWidth = 10; c.strokeRect(14, 14, 484, 192);
  c.fillStyle = '#2f4a2e'; c.font = 'bold 90px serif'; c.fillText('100', 30, 110); c.fillText('100', 340, 190);
  c.beginPath(); c.arc(256, 110, 62, 0, 7); c.fillStyle = '#9db597'; c.fill(); c.stroke();
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
  const sv = document.createElement('canvas'); sv.width = 64; sv.height = 256; const sc = sv.getContext('2d');
  for (let y = 0; y < 256; y += 4) { sc.fillStyle = (y / 4) % 2 ? '#a9b79c' : '#d9e2cf'; sc.fillRect(0, y, 64, 4); }
  const stex = new THREE.CanvasTexture(sv); stex.colorSpace = THREE.SRGBColorSpace; stex.wrapT = THREE.RepeatWrapping;
  const side = new THREE.MeshStandardMaterial({ map: stex, roughness: .8 });
  const top = new THREE.MeshStandardMaterial({ map: tex, roughness: .6 });
  const mats = [side, side, top, side, side, side];
  let seed = 3; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const towers = [];
  for (let x = -6; x <= 6; x++) for (let z = -10; z <= 2; z++) {
    if (rnd() < .35) continue; const hMax = 1 + rnd() * 7 + (z < -4 ? 3 : 0);
    const sm = side.clone(); sm.map = stex.clone(); sm.map.needsUpdate = true; sm.map.repeat.set(1, hMax * .35); const m = new THREE.Mesh(new THREE.BoxGeometry(1.56, 1, .68), [sm, sm, top, sm, sm, sm]); m.position.set(x * 1.8 + (rnd() - .5) * .2, 0, z * 1.2);
    m.rotation.y = (rnd() - .5) * .12; scene.add(m); towers.push({ m, hMax, d: rnd() * 1.2 + Math.abs(x) * .05 });
  }
  const ease = x => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);
  return { scene, camera: cam, bloom: { strength: .45, radius: .5, threshold: .7 },
    update(t) {
      for (const T of towers) { const h = .05 + T.hMax * ease((t - T.d) / 2.6); T.m.scale.y = h; T.m.position.y = h / 2; }
      cam.position.set(-11 + t * .9, 5 + t * .5, 15 - t * .6); cam.lookAt(0, 2.5, -5);
      red.intensity = 60 + Math.sin(t * 5) * 20;
    } };
}
