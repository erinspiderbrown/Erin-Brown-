// Men vs women 100 m at LA28: two glowing day columns (SAT 15 JULY, SUN 16 JULY). Women's rounds all stack on Saturday;
// men's semi + final land on Sunday. Source: LA28 / World Athletics session allocation (12 Nov 2025), as reported by
// Marathon Handbook (preliminary round only for athletes without the standard; most top sprinters run three rounds).
import { fonts, label, ease, clamp01 } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const T = +(globalThis.SCENE_T || 0);
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x05070d); scene.fog = new THREE.Fog(0x05070d, 30, 90);
  const cam = new THREE.PerspectiveCamera(38, W / H, .1, 300); scene.add(cam);
  scene.add(new THREE.AmbientLight(0x404a60, 1.3)); const dl = new THREE.DirectionalLight(0xffffff, 1.6); dl.position.set(6, 14, 10); scene.add(dl);
  const grid = new THREE.GridHelper(120, 60, 0x1d3a4a, 0x0f1c26); grid.position.y = -.01; scene.add(grid);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(200, 200), new THREE.MeshStandardMaterial({ color: 0x070a10, roughness: .6, metalness: .3 })); floor.rotation.x = -Math.PI / 2; floor.position.y = -.02; scene.add(floor);
  const PINK = 0xff4f9a, CYAN = 0x4fe8ff;
  const days = [['SAT 15 JULY', -3.6], ['SUN 16 JULY', 3.6]];
  const lane = (t, x, c) => { const s = label(THREE, t, { size: 70, font: 'MB', color: c, h: .4 }); s.position.set(x, 3.55, 0); s.material.depthTest = false; s.material.opacity = 0; scene.add(s); return s; };
  const lanes = [lane('WOMEN', -5.0, '#ff4f9a'), lane('MEN', -2.2, '#4fe8ff'), lane('MEN', 3.6, '#4fe8ff')];
  const dayL = days.map(([t, x]) => { const s = label(THREE, t, { size: 80, font: 'MONO', color: '#c9d3de', h: .62 }); s.position.set(x, .35, 3.6); s.material.opacity = 0; scene.add(s);
    const pad = new THREE.Mesh(new THREE.BoxGeometry(6.4, .12, 5.6), new THREE.MeshStandardMaterial({ color: 0x101826, emissive: 0x0a1a28, roughness: .4, metalness: .4 })); pad.position.set(x, .06, 0); scene.add(pad); return s; });
  // blocks: [label, day x, z (women front=-?), colour, stack index, appear time]
  const B = [
    ['ROUND 1', -5.0, 0, PINK, 0, 2.0], ['SEMI', -5.0, 0, PINK, 1, 3.0], ['FINAL', -5.0, 0, PINK, 2, 4.0],
    ['ROUND 1', -2.2, 0, CYAN, 0, 6.2], ['SEMI', 3.6, 0, CYAN, 0, 7.4], ['FINAL', 3.6, 0, CYAN, 1, 8.4]];
  const blocks = B.map(([t, x, z, c, k, t0]) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(2.5, .9, 2.0), new THREE.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: .55, roughness: .35, metalness: .2, transparent: true, opacity: .92 }));
    m.position.set(x, .55 + k * 1.02, z); scene.add(m);
    const l = label(THREE, t, { size: 70, color: '#ffffff', h: .42 }); l.material.depthTest = false; l.renderOrder = 5; l.position.set(x, .55 + k * 1.02, z + 1.15); scene.add(l);
    return { m, l, y: .55 + k * 1.02, t0 }; });
  const hud = (t, o, y) => { const s = label(THREE, t, o); s.material.opacity = 0; cam.add(s); s.position.set(0, y, -6); return s; };
  const h1 = hud("WOMEN: 3 ROUNDS · 1 DAY", { size: 110, color: '#ff4f9a', glow: '#ff4f9a', h: .36 }, 1.55);
  const h2 = hud('MEN: 3 ROUNDS · 2 DAYS', { size: 110, color: '#4fe8ff', glow: '#4fe8ff', h: .36 }, 1.15);
  const src = hud('LA28 SESSION PLAN · WORLD ATHLETICS, NOV 2025 · DETAILED TIMETABLE TBC', { size: 44, font: 'MONO', color: '#7c8a99', h: .11 }, -1.95);
  return { scene, camera: cam, bloom: { strength: .5, radius: .5, threshold: .6 },
    update(t) {
      t += T;
      const a = ease(t / 12);
      cam.position.set(-2.4 + a * 2, 7.8 - a * 1.5, 19 - a * 2.5); cam.lookAt(-.7, 1.6, 0);
      lanes.forEach((s, i) => s.material.opacity = clamp01((t - [1.6, 5.8, 7.0][i]) / .4));
      dayL.forEach(s => s.material.opacity = clamp01((t - .4) / .5));
      for (const b of blocks) { const u = ease((t - b.t0) / .45); b.m.position.y = b.y + (1 - u) * 4; b.m.material.opacity = .92 * clamp01((t - b.t0) / .25); b.l.material.opacity = clamp01((t - b.t0 - .3) / .3); b.l.position.y = b.m.position.y; }
      h1.material.opacity = clamp01((t - 4.6) / .5); h2.material.opacity = clamp01((t - 9.0) / .5); src.material.opacity = clamp01((t - 1) / .5) * .9;
    } };
}
