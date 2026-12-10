// 8 light-trail runners race down a dark 8-lane straight; 6 turn red, 2 stay white: SMITH and DA SILVA
import { fonts, label, ease, clamp01 } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x030305); scene.fog = new THREE.Fog(0x030305, 30, 120);
  const cam = new THREE.PerspectiveCamera(52, W / H, .1, 300);
  scene.add(new THREE.AmbientLight(0x202030, 1));
  const LW = 1.22, N = 8, L = 110;
  const track = new THREE.Mesh(new THREE.PlaneGeometry(N * LW + 3, L + 40), new THREE.MeshStandardMaterial({ color: 0x3a1410, roughness: .9 }));
  track.rotation.x = -Math.PI / 2; track.position.z = -L / 2 + 10; scene.add(track);
  const lineM = new THREE.MeshBasicMaterial({ color: 0x8a8a8a });
  for (let i = 0; i <= N; i++) { const l = new THREE.Mesh(new THREE.PlaneGeometry(.06, L + 40), lineM); l.rotation.x = -Math.PI / 2; l.position.set((i - N / 2) * LW, .01, -L / 2 + 10); scene.add(l); }
  const start = new THREE.Mesh(new THREE.PlaneGeometry(N * LW, .12), lineM); start.rotation.x = -Math.PI / 2; start.position.set(0, .012, 0); scene.add(start);
  const fin = start.clone(); fin.position.z = -100; scene.add(fin);
  // stadium light glows far away
  for (const x of [-30, 30]) for (let k = 0; k < 4; k++) { const s = label(THREE, '●', { size: 80, color: '#fff6dd', glow: '#fff', h: 3 }); s.position.set(x, 22 + k * 1.5, -60 - k * 18); scene.add(s); }
  const clean = new Set([2, 5]);              // which lanes stay white (illustrative)
  const names = { 2: 'SMITH', 5: 'DA SILVA' };
  const runners = [];
  for (let i = 0; i < N; i++) {
    const col = new THREE.Color(0xffffff);
    const head = new THREE.Mesh(new THREE.SphereGeometry(.26, 24, 16), new THREE.MeshBasicMaterial({ color: col.clone() }));
    const trailM = new THREE.MeshBasicMaterial({ color: col.clone(), transparent: true, opacity: .55 });
    const trail = new THREE.Mesh(new THREE.BoxGeometry(.18, .18, 1), trailM);
    scene.add(head, trail);
    const sp = 1 + (i * 37 % 11) / 100;
    let tag = null; if (names[i]) { tag = label(THREE, names[i], { size: 90, color: '#ffffff', glow: '#7fe8ff', h: .85 }); tag.material.opacity = 0; scene.add(tag); }
    runners.push({ i, head, trail, trailM, sp, tag });
  }
  const big = label(THREE, '6 OF 8', { size: 160, color: '#ff3030', glow: '#ff0000', h: 2.6 }); big.material.opacity = 0; scene.add(big);
  const sub = label(THREE, 'FINALISTS LATER TAINTED BY DOPING', { size: 70, font: 'MB', color: '#ffffff', h: .8 }); sub.material.opacity = 0; scene.add(sub);
  const red = new THREE.Color(0xff2424), white = new THREE.Color(0xffffff), cyan = new THREE.Color(0x9ff3ff);
  return { scene, camera: cam, bloom: { strength: .9, radius: .5, threshold: .6 },
    update(t) {
      const run = x => 100 * Math.min(1, x / 4.6);
      let lead = 0;
      for (const r of runners) {
        const z = -run(t * r.sp); lead = Math.min(lead, z);
        const x = (r.i - (N - 1) / 2) * LW;
        r.head.position.set(x, .6, z);
        const len = Math.max(.1, Math.min(14, -z * .5));
        r.trail.scale.z = len; r.trail.position.set(x, .6, z + len / 2);
        const turn = clamp01((t - 3.0 - r.i * .07) / .35);
        const c = clean.has(r.i) ? white.clone().lerp(cyan, turn) : white.clone().lerp(red, turn);
        r.head.material.color.copy(c); r.trailM.color.copy(c);
        if (r.tag) { r.tag.position.set(x, 1.7, z); r.tag.material.opacity = clamp01((t - 3.4) / .4); }
      }
      const fz = lead + 15;
      cam.position.set(0, 6.5, Math.min(12, fz));
      cam.lookAt(0, .2, cam.position.z - 22);
      const cz = cam.position.z - 18;
      big.position.set(0, 7.6, cz); big.material.opacity = clamp01((t - 3.6) / .4);
      sub.position.set(0, 5.9, cz); sub.material.opacity = clamp01((t - 3.9) / .4);
    } };
}
