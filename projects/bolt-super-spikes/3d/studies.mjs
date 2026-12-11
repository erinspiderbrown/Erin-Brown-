// What the studies measured: % faster since super spikes (range bars), then the controlled 30 m lab test
import { fonts, label, ease, clamp01 } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x05070c);
  const cam = new THREE.PerspectiveCamera(34, W / H, .1, 100); scene.add(cam);
  scene.add(new THREE.AmbientLight(0x8090b0, 1.0)); const k = new THREE.DirectionalLight(0xffffff, 2.4); k.position.set(4, 8, 9); scene.add(k);
  const X0 = -3.7, SC = 6.4;                       // x = X0 + pct*SC  (0..1.2 %)
  const grid = new THREE.Group(); scene.add(grid);
  for (const p of [0, .2, .4, .6, .8, 1.0, 1.2]) {
    const l = new THREE.Mesh(new THREE.PlaneGeometry(.02, 5.6), new THREE.MeshBasicMaterial({ color: 0x2a3446 })); l.position.set(X0 + p * SC, .2, -.3); grid.add(l);
    const t = label(THREE, p.toFixed(1) + '%', { size: 56, font: 'MONO', color: '#7f8ea6', h: .3 }); t.position.set(X0 + p * SC, -2.85, -.3); grid.add(t);
  }
  const ROWS = [   // [label, source, lo, hi, color, appear t]
    ['MEN · 100M', 'MASON ET AL. · PEERJ 2023', .40, .50, 0x3df2ff, 11.6],
    ['MEN · SPRINTS', 'WILLWACHER ET AL. · 2024', .40, .70, 0x3df2ff, 19.6],
    ['WOMEN · SPRINTS', 'WILLWACHER ET AL. · 2024', .60, 1.10, 0xff2bd6, 24.4]];
  const rows = ROWS.map(([lab, src, lo, hi, col, t0], i) => {
    const y = 1.6 - i * 1.75;
    const m = new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: .45, roughness: .3, metalness: .3, transparent: true });
    const b = new THREE.Mesh(new THREE.BoxGeometry(1, .62, .5), m); scene.add(b);
    const L = label(THREE, lab, { size: 66, color: '#ffffff', h: .36 }); const Sx = label(THREE, src, { size: 46, font: 'MONO', color: '#9aa6b8', h: .26 });
    const V = label(THREE, `${lo.toFixed(1)}–${hi.toFixed(1)}%`, { size: 80, color: '#ffffff', glow: '#' + col.toString(16).padStart(6, '0'), h: .5 });
    for (const s of [L, Sx, V]) { s.material.opacity = 0; scene.add(s); }
    return { y, lo, hi, b, m, L, Sx, V, t0 };
  });
  const title = label(THREE, 'HOW MUCH FASTER SINCE SUPER SPIKES', { size: 70, color: '#ffffff', h: .3 }); cam.add(title); title.position.set(0, 1.62, -6);
  const sub = label(THREE, 'TOP-100 SEASON BESTS, BEFORE VS AFTER', { size: 50, font: 'MONO', color: '#9aa6b8', h: .2 }); cam.add(sub); sub.position.set(0, 1.36, -6);
  // lab test card
  const lab1 = label(THREE, '−0.02 S', { size: 170, color: '#ffe500', glow: '#ffb000', h: .8 }); const lab2 = label(THREE, 'SAME SPRINTERS · 30M · NIKE SUPER SPIKES VS OWN SPIKES', { size: 46, font: 'MONO', color: '#ffffff', h: .19 });
  const lab3 = label(THREE, 'BERNUZ ET AL. · 2024 · 4.81 → 4.79 S', { size: 46, font: 'MONO', color: '#9aa6b8', h: .19 });
  for (const [s, y] of [[lab1, .2], [lab2, -.45], [lab3, -.7]]) { s.material.opacity = 0; cam.add(s); s.position.set(0, y, -6); }
  const scrim = new THREE.Mesh(new THREE.PlaneGeometry(20, 20), new THREE.MeshBasicMaterial({ color: 0x05070c, transparent: true, opacity: 0 })); cam.add(scrim); scrim.position.set(0, 0, -6.5);
  return { scene, camera: cam, bloom: { strength: .4, radius: .4, threshold: .86 },
    update(t) {
      const LL = clamp01((t - 31.6) / .5); grid.children.forEach(c => { c.material.transparent = true; c.material.opacity = 1 - LL; });
      for (const R of rows) {
        const g = ease((t - R.t0) / 1.1), x0 = X0 + R.lo * SC, x1 = X0 + R.hi * SC;
        const w = Math.max(.01, (x1 - x0) * g + (x0 - X0) * 0), len = (x1 - X0) * g;
        // full bar from 0 to lo (dim) + range segment lo..hi (bright): draw as one bar to hi, range highlighted by value label
        R.b.scale.x = Math.max(.01, len); R.b.position.set(X0 + len / 2, R.y, 0);
        R.m.opacity = (.35 + .65 * g) * (1 - LL);
        const a = clamp01((t - R.t0) / .4);
        R.L.position.set(X0 + .1 + R.L.scale.x / 2, R.y + .62, 0); R.Sx.position.set(X0 + .1 + R.Sx.scale.x / 2, R.y - .55, 0);
        R.V.position.set(Math.min(x1 - R.V.scale.x / 2, 4.2 - R.V.scale.x / 2), R.y + .62, .4);
        R.L.material.opacity = Math.max(.35, a) * (t > .8 ? 1 : 0); R.Sx.material.opacity = a; R.V.material.opacity = clamp01((t - R.t0 - .8) / .4);
        R.L.material.opacity = clamp01((t - .8) / .5) * (a > 0 ? 1 : .45) * (1 - LL); R.Sx.material.opacity *= 1 - LL; R.V.material.opacity *= 1 - LL;
      }
      cam.position.set(.25 + Math.sin(t * .15) * .3, .4, 13.2); cam.lookAt(.25, -.1, 0);
      const L = clamp01((t - 31.6) / .5); scrim.material.opacity = .88 * L;
      lab1.material.opacity = L; lab2.material.opacity = clamp01((t - 32.2) / .4); lab3.material.opacity = clamp01((t - 32.6) / .4);
      title.material.opacity = sub.material.opacity = 1 - L * .9;
    } };
}
