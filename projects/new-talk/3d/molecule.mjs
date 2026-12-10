// Stanozolol ball-and-stick (illustrative layout of the steroid core + fused pyrazole), slow rotation, label
import { fonts, label, ease, clamp01 } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x05060a);
  const cam = new THREE.PerspectiveCamera(34, W / H, .1, 100); cam.position.set(0, 0, 17);
  scene.add(new THREE.AmbientLight(0x6070a0, .8));
  const k = new THREE.DirectionalLight(0xffffff, 3); k.position.set(4, 6, 8); scene.add(k);
  const rl = new THREE.PointLight(0xff3344, 40, 40); rl.position.set(-6, -3, 4); scene.add(rl);
  // 2D layout of fused hexagons/pentagons
  const s = 1.0, hx = (cx, cy) => [...Array(6)].map((_, i) => [cx + s * Math.cos(Math.PI / 6 + i * Math.PI / 3), cy + s * Math.sin(Math.PI / 6 + i * Math.PI / 3)]);
  const dx = s * Math.sqrt(3);
  const A = hx(0, 0), B = hx(dx, 0), C = hx(dx * 1.5, 1.5 * s), D0 = hx(dx * 2.5, 1.5 * s);
  const atoms = [], bonds = [];
  const key = p => p.map(v => v.toFixed(2)).join(',');
  const idx = new Map();
  const add = (p, el = 'C') => { const k2 = key(p); if (!idx.has(k2)) { idx.set(k2, atoms.length); atoms.push({ p: [...p, 0], el }); } return idx.get(k2); };
  const ring = (pts, n) => { const ids = pts.slice(0, n).map(p => add(p)); for (let i = 0; i < n; i++) bonds.push([ids[i], ids[(i + 1) % n]]); return ids; };
  ring(A, 6); ring(B, 6); ring(C, 6);
  // ring D: pentagon fused on C's right edge
  const e1 = C[0], e2 = C[5];
  const mid = [(e1[0] + e2[0]) / 2, (e1[1] + e2[1]) / 2];
  const pent = [e2, e1, [mid[0] + .95, e1[1] + .3], [mid[0] + 1.35, mid[1]], [mid[0] + .95, e2[1] - .3]];
  const pid = pent.map(p => add(p)); for (let i = 0; i < 5; i++) bonds.push([pid[i], pid[(i + 1) % 5]]);
  // pyrazole fused on ring A's left edge (2 N)
  const a1 = A[2], a2 = A[3];
  const pm = [(a1[0] + a2[0]) / 2, (a1[1] + a2[1]) / 2];
  const pyr = [a1, a2, [pm[0] - .95, a2[1] - .3], [pm[0] - 1.35, pm[1]], [pm[0] - .95, a1[1] + .3]];
  const yid = [add(pyr[0]), add(pyr[1]), add(pyr[2]), add(pyr[3], 'N'), add(pyr[4], 'N')];
  for (let i = 0; i < 5; i++) bonds.push([yid[i], yid[(i + 1) % 5]]);
  // OH and methyls on ring D, methyl groups at ring junctions
  const sub = (from, dxy, el) => { const p = atoms[from].p; const id = add([p[0] + dxy[0], p[1] + dxy[1]], el); atoms[id].p[2] = dxy[2] || 0; bonds.push([from, id]); return id; };
  sub(pid[2], [.6, .9, .4], 'O'); sub(pid[2], [.9, -.3, -.6], 'C');
  sub(idx.get(key(C[5])), [.1, -.2, 1.1], 'C'); sub(idx.get(key(B[1])), [0, .2, 1.1], 'C');
  // center + slight z pucker
  let cx = 0, cy = 0; atoms.forEach(a => { cx += a.p[0]; cy += a.p[1]; }); cx /= atoms.length; cy /= atoms.length;
  atoms.forEach((a, i) => { a.p[0] -= cx; a.p[1] -= cy; if (!a.p[2]) a.p[2] = ((i * 7) % 3 - 1) * .18; });
  const grp = new THREE.Group(); scene.add(grp);
  const mats = { C: new THREE.MeshStandardMaterial({ color: 0x8a8f99, metalness: .3, roughness: .35 }), N: new THREE.MeshStandardMaterial({ color: 0x3a6dff, emissive: 0x112266, roughness: .3 }), O: new THREE.MeshStandardMaterial({ color: 0xff3030, emissive: 0x440000, roughness: .3 }) };
  const balls = atoms.map(a => { const m = new THREE.Mesh(new THREE.SphereGeometry(a.el === 'C' ? .26 : .32, 32, 24), mats[a.el]); m.position.set(...a.p); grp.add(m); return m; });
  const bm = new THREE.MeshStandardMaterial({ color: 0xc9ced8, roughness: .4 });
  const sticks = bonds.map(([i, j]) => {
    const a = new THREE.Vector3(...atoms[i].p), b = new THREE.Vector3(...atoms[j].p);
    const m = new THREE.Mesh(new THREE.CylinderGeometry(.07, .07, a.distanceTo(b), 12), bm);
    m.position.copy(a).add(b).multiplyScalar(.5); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize()); grp.add(m); return m;
  });
  const t1 = label(THREE, 'STANOZOLOL', { size: 130, color: '#ffffff', glow: '#ff3b3b', h: 1.5 }); t1.position.set(0, 3.5, 0); scene.add(t1);
  const t2 = label(THREE, 'THE STEROID IN HIS SAMPLE', { size: 60, font: 'MONO', color: '#ffb3b3', h: .62 }); t2.position.set(0, 2.6, 0); scene.add(t2);
  return { scene, camera: cam, bloom: { strength: .5, radius: .45, threshold: .85 },
    update(t) {
      const g = ease(t / 1.2); grp.scale.setScalar(.6 + .4 * g);
      grp.rotation.set(.15 + Math.sin(t * .6) * .12, Math.sin(t * .55 - .6) * .55, .05);
      grp.position.y = -1.6;
      t1.material.opacity = clamp01((t - .5) / .4); t2.material.opacity = clamp01((t - .9) / .4);
      cam.position.z = 17 - t * .5;
    } };
}
