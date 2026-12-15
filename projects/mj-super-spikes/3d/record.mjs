// 1c–1d: the 19.32 American record (1996) -> 26 years -> Lyles' clock shows 19.32, flips to 19.31 (Eugene 2022), MJ on the BBC mic
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, GREY } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts(); const C = await cues('record');
  const { scene, cam } = stage(THREE, W, H);
  const add = s => (scene.add(s), s);
  const mj = add(label(THREE, '19.32', { size: 260, color: GOLD, glow: '#ff9a00', h: 1.9 })); mj.position.set(0, .9, 0);
  const mjL = add(label(THREE, 'MICHAEL JOHNSON · 200M · ATLANTA 1996', { size: 54, font: 'MONO', color: '#ffffff', h: .3 })); mjL.position.set(0, -.35, 0);
  const tag = add(label(THREE, 'AMERICAN RECORD', { size: 60, color: GOLD, h: .34 })); tag.position.set(0, 2.35, 0);
  // timeline 1996 ---- 26 YEARS ---- 2022
  const line = bar(THREE, 0x3df2ff, { h: .06, d: .06 }); scene.add(line);
  const y96 = add(label(THREE, '1996', { size: 70, color: GOLD, h: .38 })); const y22 = add(label(THREE, '2022', { size: 70, color: CYAN, h: .38 }));
  const yrs = add(label(THREE, '26 YEARS', { size: 90, color: '#ffffff', glow: CYAN, h: .55 }));
  // the 2022 clock
  const clk = add(label(THREE, '19.32', { size: 260, color: '#ffffff', glow: CYAN, h: 1.9 }));
  const clk2 = add(label(THREE, '19.31', { size: 260, color: CYAN, glow: CYAN, h: 1.9 }));
  const cL = add(label(THREE, 'NOAH LYLES · WORLDS · EUGENE 2022', { size: 54, font: 'MONO', color: '#ffffff', h: .3 }));
  const cS = add(label(THREE, 'BEAT IT BY 0.01', { size: 70, color: CYAN, h: .4 }));
  const bbc = add(label(THREE, 'ON THE MIC: MICHAEL JOHNSON · BBC', { size: 58, color: GOLD, h: .34 }));
  const flash = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), new THREE.MeshBasicMaterial({ color: 0x3df2ff, transparent: true, opacity: 0, depthWrite: false, depthTest: false })); cam.add(flash); flash.position.z = -5;
  return { scene, camera: cam, bloom: { strength: .55, radius: .45, threshold: .8 },
    update(t) {
      const A = win(t, 0, C.clock32 - .6);                      // phase A: MJ record + 26-year line
      mj.material.opacity = A * fin(t, C.run - .3); mjL.material.opacity = A * fin(t, C.run); tag.material.opacity = A * fin(t, C.run + .3);
      mj.scale.set(1.9 * 2.62 * (.9 + .1 * ease((t - C.run + .3) / .5)), 1.9 * (.9 + .1 * ease((t - C.run + .3) / .5)), 1);
      const g = ease((t - C.years + .2) / 1.4); line.scale.x = Math.max(.01, 7 * g); line.position.set(-3.5 + 3.5 * g, -1.6, 0);
      line.material.opacity = A * fin(t, C.years - .2);
      at(y96, -3.9, -2.15); at(y22, 3.9, -2.15, 0, 'r'); yrs.position.set(0, -1.05, .2);
      y96.material.opacity = A * fin(t, C.years - .2); y22.material.opacity = A * fin(t, C.years + 1.0); yrs.material.opacity = A * fin(t, C.years + .4);
      // phase B: the clock
      const B = fin(t, C.clock32 - .4);
      const f = ease((t - C.flip + .05) / .25);                 // flip: old digits fold away, new fold in
      clk.material.opacity = B * (1 - f); clk.scale.y = 1.9 * (1 - f); clk.position.set(0, .9, 0);
      clk2.material.opacity = B * f; clk2.scale.y = 1.9 * Math.max(.01, f); clk2.position.set(0, .9, 0);
      cL.material.opacity = B * fin(t, C.clock32 - .2); cL.position.set(0, -.35, 0);
      cS.material.opacity = B * fin(t, C.flip + .5); cS.position.set(0, -1.1, 0);
      flash.material.opacity = .35 * Math.max(0, 1 - Math.abs(t - C.flip) / .18);
      bbc.material.opacity = fin(t, C.bbc - .2); bbc.position.set(0, -2.2, .3);
      cam.position.set(Math.sin(t * .2) * .35, .3 + Math.sin(t * .13) * .1, 12.6 - .015 * t); cam.lookAt(0, 0, 0);
    } };
}
