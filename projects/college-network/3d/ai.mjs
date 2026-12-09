// AI chip: glowing processor with pulses racing along circuit traces
export default async function (THREE, { W, H }) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x01030a); scene.fog = new THREE.Fog(0x01030a, 10, 30);
  const cam = new THREE.PerspectiveCamera(36, W / H, .1, 100);
  scene.add(new THREE.AmbientLight(0x223355, .8)); const l = new THREE.DirectionalLight(0xffffff, 2); l.position.set(3, 8, 5); scene.add(l);
  const pcb = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshStandardMaterial({ color: 0x04121a, metalness: .6, roughness: .4 }));
  pcb.rotation.x = -Math.PI / 2; scene.add(pcb);
  const chip = new THREE.Mesh(new THREE.BoxGeometry(3, .35, 3), new THREE.MeshStandardMaterial({ color: 0x15171c, metalness: .7, roughness: .25 })); chip.position.y = .18; scene.add(chip);
  const lid = new THREE.Mesh(new THREE.BoxGeometry(2.2, .06, 2.2), new THREE.MeshStandardMaterial({ color: 0x9aa3b0, metalness: 1, roughness: .2 })); lid.position.y = .38; scene.add(lid);
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 512; const c = cv.getContext('2d');
  c.fillStyle = '#000'; c.fillRect(0, 0, 512, 512); c.fillStyle = '#3df2ff'; c.font = 'bold 230px Arial'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('AI', 256, 270);
  const t2 = new THREE.CanvasTexture(cv);
  const label = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 1.6), new THREE.MeshBasicMaterial({ map: t2, transparent: true, blending: THREE.AdditiveBlending }));
  label.rotation.x = -Math.PI / 2; label.position.y = .42; scene.add(label);
  // traces
  let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const pulses = [];
  for (let i = 0; i < 64; i++) {
    const sideN = i % 4, k = (Math.floor(i / 4) / 16 - .5) * 2.6; let p = new THREE.Vector3();
    const dir = [[1, 0], [-1, 0], [0, 1], [0, -1]][sideN]; p.set(dir[0] ? dir[0] * 1.55 : k, .02, dir[1] ? dir[1] * 1.55 : k);
    const pts = [p.clone()]; let d = new THREE.Vector3(dir[0], 0, dir[1]);
    for (let s = 0; s < 4; s++) { const len = 1 + rnd() * 3; p = p.clone().add(d.clone().multiplyScalar(len)); pts.push(p.clone());
      if (rnd() < .6) d = new THREE.Vector3(d.x + (d.z ? (rnd() < .5 ? 1 : -1) : 0), 0, d.z + (d.x ? (rnd() < .5 ? 1 : -1) : 0)).normalize(); }
    const curve = new THREE.CatmullRomCurve3(pts, false, 'catmullrom', 0);
    scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(curve.getPoints(80)), new THREE.LineBasicMaterial({ color: 0x0f5a66 })));
    const dot = new THREE.Mesh(new THREE.SphereGeometry(.06, 10, 10), new THREE.MeshBasicMaterial({ color: 0x9ff8ff })); scene.add(dot);
    pulses.push({ curve, dot, off: rnd(), sp: .25 + rnd() * .35 });
  }
  return { scene, camera: cam, bloom: { strength: 1.4, radius: .6, threshold: .2 },
    update(t) {
      for (const q of pulses) { const u = (q.off + t * q.sp) % 1; q.dot.position.copy(q.curve.getPoint(u)); q.dot.position.y = .05; }
      const a = .4 + t * .12; cam.position.set(Math.sin(a) * 9, 6.5 - t * .5, Math.cos(a) * 9); cam.lookAt(0, 0, 0);
      label.material.opacity = .6 + .4 * Math.abs(Math.sin(t * 2));
    } };
}
