// Graduation cap tumbling through a spotlight with drifting dust
export default async function (THREE, { W, H }) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x030303);
  const cam = new THREE.PerspectiveCamera(32, W / H, .1, 100); cam.position.set(0, -.2, 9); cam.lookAt(0, 0, 0);
  scene.add(new THREE.AmbientLight(0x202030, .8));
  const spot = new THREE.SpotLight(0xffffff, 1400, 30, .45, .5); spot.position.set(2, 9, 4); scene.add(spot);
  const rim = new THREE.DirectionalLight(0x3df2ff, 2.5); rim.position.set(-5, 2, -4); scene.add(rim); const fill = new THREE.DirectionalLight(0xffe6c0, 1.2); fill.position.set(2, 1, 8); scene.add(fill);
  const cap = new THREE.Group(); scene.add(cap);
  const cloth = new THREE.MeshStandardMaterial({ color: 0x0b0b0e, roughness: .35, metalness: .2 });
  const board = new THREE.Mesh(new THREE.BoxGeometry(3.2, .1, 3.2), cloth); cap.add(board);
  const skull = new THREE.Mesh(new THREE.CylinderGeometry(1.15, 1.25, .9, 48, 1, true), cloth); skull.position.y = -.5; cap.add(skull);
  const gold = new THREE.MeshStandardMaterial({ color: 0xffc83d, metalness: .8, roughness: .3, emissive: 0x3a2500 });
  const btn = new THREE.Mesh(new THREE.CylinderGeometry(.12, .12, .08, 24), gold); btn.position.y = .09; cap.add(btn);
  const cord = new THREE.Mesh(new THREE.CylinderGeometry(.025, .025, 1.6, 8), gold); cord.position.set(.81, .07, .45); cord.rotation.z = Math.PI / 2; cord.rotation.y = -Math.atan2(.9, 1.62); cap.add(cord);
  const tassel = new THREE.Group(); tassel.position.set(1.62, .05, .9); cap.add(tassel);
  for (let i = 0; i < 40; i++) { const s = new THREE.Mesh(new THREE.CylinderGeometry(.012, .012, 1.1, 4), gold); s.position.set((Math.random() - .5) * .14, -.6, (Math.random() - .5) * .14); tassel.add(s); }
  const D = 900, dp = new Float32Array(D * 3); for (let i = 0; i < D * 3; i++) dp[i] = (Math.random() - .5) * 12;
  const dg = new THREE.BufferGeometry(); dg.setAttribute('position', new THREE.BufferAttribute(dp, 3));
  const dust = new THREE.Points(dg, new THREE.PointsMaterial({ color: 0xffe9c0, size: .025, transparent: true, opacity: .7 })); scene.add(dust);
  return { scene, camera: cam, bloom: { strength: .6, radius: .5, threshold: .5 },
    update(t) {
      cap.position.y = .9 - t * .3; cap.rotation.set(.18 + Math.sin(t * .9) * .12, t * .7, Math.sin(t * .6) * .15);
      tassel.rotation.z = Math.sin(t * 2.2) * .35; dust.rotation.y = t * .05; dust.position.y = -t * .1;
      cam.position.z = 9 - t * .4;
    } };
}
