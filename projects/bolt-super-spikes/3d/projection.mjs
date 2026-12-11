// The projection: 9.58 real -> ~9.51-9.54 (studies' 0.4-0.7 % applied to 9.58, our arithmetic) -> 9.42 (UMass model, PUMA-funded preprint)
import { fonts, label, ease, clamp01 } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x05060b);
  const cam = new THREE.PerspectiveCamera(36, W / H, .1, 100); scene.add(cam);
  scene.add(new THREE.AmbientLight(0x8090b0, 1)); const k = new THREE.DirectionalLight(0xffffff, 2.2); k.position.set(3, 8, 8); scene.add(k);
  const yOf = v => (v - 9.50) * 28;            // 9.40 -> -4, 9.60 -> +4  (faster = lower)
  const axis = new THREE.Mesh(new THREE.BoxGeometry(.06, 6.0, .06), new THREE.MeshBasicMaterial({ color: 0x3a4458 })); axis.position.x = -1.2; scene.add(axis);
  for (let v = 9.40; v <= 9.601; v += .02) {
    const tk = new THREE.Mesh(new THREE.BoxGeometry(.3, .03, .03), new THREE.MeshBasicMaterial({ color: 0x3a4458 })); tk.position.set(-1.2, yOf(v), 0); scene.add(tk);
    const tl = label(THREE, v.toFixed(2), { size: 50, font: 'MONO', color: '#6f7d93', h: .3 }); tl.position.set(-2.0, yOf(v), 0); scene.add(tl);
  }
  const mk = (v, col, glow, lab, sub, t0, range) => {
    const g = new THREE.Group(); scene.add(g);
    const m = new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: .6, transparent: true, opacity: 0 });
    const bar = new THREE.Mesh(new THREE.BoxGeometry(1.6, range ? Math.abs(yOf(range[0]) - yOf(range[1])) : .14, .3), m); g.add(bar);
    g.position.set(-.1, range ? (yOf(range[0]) + yOf(range[1])) / 2 : yOf(v), 0);
    const T = label(THREE, lab, { size: 110, color: '#ffffff', glow, h: .78 }); T.position.set(1.7 + T.scale.x / 2, .16, 0); g.add(T);
    const S = label(THREE, sub, { size: 46, font: 'MONO', color: '#b8c2d2', h: .3 }); S.position.set(1.7 + S.scale.x / 2, -.5, 0); g.add(S);
    T.material.opacity = S.material.opacity = 0;
    return { g, m, T, S, t0 };
  };
  const real = mk(9.58, 0xffffff, '#ffffff', '9.58', 'BOLT · BERLIN 2009 · REAL', 2.6);
  const stud = mk(9.525, 0x3df2ff, '#3df2ff', '≈9.51–9.54', 'STUDIES’ 0.4–0.7% APPLIED (OUR MATH)', 9.2, [9.51, 9.54]);
  const model = mk(9.42, 0xff2bd6, '#ff2bd6', '9.42', 'UMASS MODEL · PUMA-FUNDED', 29.2);
  const pre = label(THREE, 'PREPRINT · NOT PEER-REVIEWED', { size: 52, font: 'MONO', color: '#ffe500', h: .27 }); pre.material.opacity = 0; model.g.add(pre); pre.position.set(1.7 + pre.scale.x / 2, -.92, 0);
  const bar95 = new THREE.Mesh(new THREE.BoxGeometry(9, .03, .03), new THREE.MeshBasicMaterial({ color: 0xffe500, transparent: true, opacity: 0 })); bar95.position.set(2, yOf(9.50), -.2); scene.add(bar95);
  const t95 = label(THREE, '9.50', { size: 60, color: '#ffe500', h: .34 }); t95.material.opacity = 0; t95.position.set(5.9, yOf(9.50) + .3, 0); scene.add(t95);
  const title = label(THREE, 'PRIME BOLT IN SUPER SPIKES?', { size: 70, color: '#ffffff', h: .3 }); cam.add(title); title.position.set(0, 1.62, -6);
  const tsub = label(THREE, 'ESTIMATES, NOT RESULTS', { size: 50, font: 'MONO', color: '#9aa6b8', h: .2 }); cam.add(tsub); tsub.position.set(0, 1.37, -6);
  const drop = new THREE.Mesh(new THREE.BoxGeometry(.05, 1, .05), new THREE.MeshBasicMaterial({ color: 0xff2bd6, transparent: true, opacity: 0 })); scene.add(drop);
  return { scene, camera: cam, bloom: { strength: .45, radius: .4, threshold: .85 },
    update(t) {
      for (const M of [real, stud, model]) { const a = clamp01((t - M.t0) / .5); M.m.opacity = a; M.T.material.opacity = a; M.S.material.opacity = clamp01((t - M.t0 - .3) / .4); M.g.scale.setScalar(.9 + .1 * ease((t - M.t0) / .5)); }
      pre.material.opacity = clamp01((t - 32.4) / .4);
      const d = ease((t - 29.0) / 1.0); drop.scale.y = Math.max(.01, (yOf(9.58) - yOf(9.42)) * d); drop.position.set(-1.0, yOf(9.58) - drop.scale.y / 2, .1); drop.material.opacity = .8 * clamp01((t - 29) / .3);
      const b = clamp01((t - 43.5) / .5); bar95.material.opacity = .9 * b; t95.material.opacity = b;
      // camera drifts to follow the newest marker
      cam.position.set(2.2 + Math.sin(t * .12) * .25, -.6, 17.5 - Math.min(t, 46) * .02); cam.lookAt(2.2, -.6, 0);
    } };
}
