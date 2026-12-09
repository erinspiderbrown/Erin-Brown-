// Hourglass running out (working until the day you die)
export default async function (THREE, { W, H }) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x040302);
  const cam = new THREE.PerspectiveCamera(30, W / H, .1, 100); cam.position.set(0, .3, 11);
  scene.add(new THREE.AmbientLight(0x302418, 1)); const k = new THREE.SpotLight(0xffd7a0, 500, 30, .4, .6); k.position.set(4, 8, 6); scene.add(k);
  const rim = new THREE.DirectionalLight(0x6fb8ff, 2); rim.position.set(-6, 3, -5); scene.add(rim);
  const wood = new THREE.MeshStandardMaterial({ color: 0x3a2412, roughness: .5, metalness: .2 });
  const hg = new THREE.Group(); scene.add(hg);
  for (const y of [2.3, -2.3]) { const d = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.6, .3, 48), wood); d.position.y = y; hg.add(d); }
  for (let i = 0; i < 3; i++) { const a = i * Math.PI * 2 / 3; const p = new THREE.Mesh(new THREE.CylinderGeometry(.08, .08, 4.4, 12), wood); p.position.set(Math.cos(a) * 1.35, 0, Math.sin(a) * 1.35); hg.add(p); }
  const prof = []; for (let i = 0; i <= 40; i++) { const y = -2.1 + i * 4.2 / 40; const r = .12 + 1.05 * Math.pow(Math.abs(y) / 2.1, .8); prof.push(new THREE.Vector2(r, y)); }
  const glass = new THREE.Mesh(new THREE.LatheGeometry(prof, 64), new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: .05, metalness: 0, transparent: true, opacity: .18, side: 2, clearcoat: 1 })); hg.add(glass);
  const sandMat = new THREE.MeshStandardMaterial({ color: 0xe0b56a, roughness: .9, emissive: 0x2a1a05 });
  const top = new THREE.Mesh(new THREE.ConeGeometry(.95, 1.4, 48), sandMat); top.rotation.x = Math.PI; hg.add(top);
  const bot = new THREE.Mesh(new THREE.ConeGeometry(1.0, 1, 48), sandMat); hg.add(bot);
  const stream = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, 2, 8), new THREE.MeshBasicMaterial({ color: 0xffd28a })); hg.add(stream);
  const ease = x => Math.min(1, Math.max(0, x));
  return { scene, camera: cam, bloom: { strength: .5, radius: .5, threshold: .6 },
    update(t) {
      const u = ease(.35 + t / 7); const s1 = Math.max(.02, 1 - u);
      top.scale.set(s1, s1, s1); top.position.y = .2 + .7 * s1;
      const s2 = Math.max(.05, u); bot.scale.set(s2, s2, s2); bot.position.y = -2.1 + .5 * s2;
      stream.position.y = -.9; stream.scale.y = 1.05;
      hg.rotation.y = t * .25; cam.position.z = 11 - t * .5; cam.position.y = .3 + t * .05; cam.lookAt(0, 0, 0);
    } };
}
