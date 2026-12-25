// MODELLED ghost finish: last 40 m at an even pace (illustration). Gap at the line = time gap x speed.
// 400: Koch 47.60 vs McLaughlin-Levrone 47.78, v ~ 8.0 m/s over the last 40 m -> ~1.4 m.  800: Kratochvilova 1:53.28 vs Werro 1:53.70, v ~ 7.1 m/s -> ~3.0 m.
import { fonts, cues, label, ease, fin, stage, GOLD, CYAN, GREY } from './lib.mjs';
const CFG = {
  ghost400: { title: "400 M · THE LAST 40 METRES", dist: 40, v: 8.0, gap: .18, A: ['KOCH', '47.60 · 1985'], B: ['McLAUGHLIN-LEVRONE', '47.78 · 2025'], tag: '0.18 S ≈ 1.4 M' },
  ghost800: { title: "800 M · THE LAST 25 METRES", dist: 25, v: 7.1, gap: .42, A: ['KRATOCHVÍLOVÁ', '1:53.28 · 1983'], B: ['WERRO', '1:53.70 · 2026'], tag: '0.42 S ≈ 3 M' },
};
export function build(mode) { return async function (THREE, { W, H }) {
  await fonts(); const C = await cues(mode), P = CFG[mode];
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const VW = 6.6, Z = VW / (W / H) / 2 / Math.tan(17 * Math.PI / 180);
  const DI = P.dist, Y0 = -4.2, Y1 = 2.6, M = (Y1 - Y0) / DI;           // 40 m of track on screen
  const title = add(label(THREE, P.title, { size: 66, h: .46 })); title.position.set(0, 4.75, 0);
  const sub = add(label(THREE, 'MODELLED · EVEN PACE · NOT RACE FOOTAGE', { size: 40, font: 'MONO', color: GREY, h: .26 })); sub.position.set(0, 4.25, 0);
  for (const s of [title, sub]) if (s.scale.x > 6.2) s.scale.multiplyScalar(6.2 / s.scale.x);
  const lane = (x, col) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(2.2, Y1 - Y0 + 1.2), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0 })); m.position.set(x, (Y0 + Y1) / 2 - .3, -.05); return add(m); };
  const lanes = [lane(-1.25, 0x1a2433), lane(1.25, 0x1a2433)];
  const line = (y, col, w = 5.2, h = .06) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0 })); m.position.set(0, y, 0); return add(m); };
  const fin_ = line(Y1, 0xffffff, 5.2, .09), lines = [line(Y1, 0x2c3a50, .05, Y1 - Y0 + 1.2)]; lines[0].position.set(0, (Y0 + Y1) / 2 - .3, -.04);
  const ftxt = add(label(THREE, 'FINISH', { size: 40, font: 'MONO', color: '#ffffff', h: .24 })); ftxt.position.set(0, Y1 + .28, 0);
  const dot = col => { const g = new THREE.Mesh(new THREE.SphereGeometry(.26, 32, 16), new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: 1.4, transparent: true, opacity: 0 })); return add(g); };
  const RA = { x: -1.25, d: dot(0x8d9ab0), n: add(label(THREE, P.A[0], { size: 54, color: '#c9d3e3', h: .36 })), t: add(label(THREE, P.A[1], { size: 44, font: 'MONO', color: '#8d9ab0', h: .28 })), lag: 0 };
  const RB = { x: 1.25, d: dot(0xffc83d), n: add(label(THREE, P.B[0], { size: 54, color: GOLD, glow: GOLD, h: .36 })), t: add(label(THREE, P.B[1], { size: 44, font: 'MONO', color: GOLD, h: .28 })), lag: P.gap };
  for (const r of [RA, RB]) for (const s of [r.n, r.t]) if (s.scale.x > 2.6) s.scale.multiplyScalar(2.6 / s.scale.x);
  const tag = add(label(THREE, P.tag, { size: 90, color: '#ffffff', glow: CYAN, h: .62 })); if (tag.scale.x > 6) tag.scale.multiplyScalar(6 / tag.scale.x);
  const br = line(0, 0x3df2ff, 2.2, .05), br2 = line(0, 0x3df2ff, 2.2, .05);
  const T = DI / P.v;                                          // seconds for the leader to cover 40 m
  return { scene, camera: cam, bloom: { strength: .7, radius: .4, threshold: .7 },
    update(t) {
      const o = fin(t, .1); title.material.opacity = sub.material.opacity = o;
      for (const m of [...lanes, ...lines]) m.material.opacity = o; fin_.material.opacity = ftxt.material.opacity = o;
      const tt = t - C.go;
      for (const r of [RA, RB]) {
        const dd = r.lag ? Math.min(DI, Math.max(0, tt * P.v - P.gap * P.v)) : Math.min(DI, Math.max(0, tt * P.v));
        const y = Y0 + dd * M; r.d.position.set(r.x, y, .2); r.d.material.opacity = o;
        r.n.position.set(r.x, Y0 - .65, 0); r.t.position.set(r.x, Y0 - 1.05, 0); r.n.material.opacity = r.t.material.opacity = o;
      }
      const atLine = fin(tt, T, .25);                          // leader on the line: show the gap
      br.position.set(1.25, Y1, .1); br2.position.set(1.25, Y0 + (DI - P.gap * P.v) * M, .1); br.material.opacity = br2.material.opacity = atLine;
      tag.position.set(0, -1.0 + (1 - ease((tt - T) / .5)) * -.3, .4); tag.material.opacity = atLine;
      cam.position.set(Math.sin(t * .13) * .25, .3, Z); cam.lookAt(0, .3, 0);
    } };
}; }
