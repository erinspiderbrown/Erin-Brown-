// Contenders (World Athletics results): Alfred 10.72 Paris 2024 gold (St Lucia's first Olympic medal); Jefferson-Wooden 10.61 Tokyo 2025
// world champion (100/200/4x100), 10.62 Budapest 2026; Richardson Paris 2024 silver 10.87; Olympic record 10.61 Thompson-Herah, Tokyo 2021.
// cue times from section 10 start (238.9 s)
import { fonts, label, ease, clamp01, stage, block, hudOn, txt, fadeIn, PINK, CYAN, GOLD } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const { scene, cam } = stage(THREE, W, H, { fog: [20, 70] });
  const CARDS = [   // name, country, time, sub, z-row, appear, time-appear, colour
    ['JULIEN ALFRED', 'ST LUCIA', '10.72', 'PARIS 2024 · OLYMPIC GOLD', 2.6, 4.1, 0xffc83d, '#ffc83d'],
    ['MELISSA JEFFERSON-WOODEN', 'USA', '10.61', 'TOKYO 2025 · WORLD CHAMPION', 8.8, 10.7, 0x4fe8ff, '#4fe8ff'],
    ["SHA'CARRI RICHARDSON", 'USA', '10.87', 'PARIS 2024 · OLYMPIC SILVER', 18.8, 20.3, 0xff4f9a, '#ff4f9a']];
  const cards = CARDS.map(([n, c, tm, sub, t0, t1, col, css], i) => {
    const y = 4.6 - i * 2.05;
    const slab = new THREE.Mesh(new THREE.BoxGeometry(11.4, 1.7, .3), new THREE.MeshStandardMaterial({ color: 0x0c1220, emissive: col, emissiveIntensity: .08, roughness: .35, metalness: .5, transparent: true, opacity: 0 }));
    slab.position.set(0, y, 0); scene.add(slab);
    const bar = new THREE.Mesh(new THREE.BoxGeometry(.18, 1.7, .34), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0 })); bar.position.set(-5.6, y, 0); scene.add(bar);
    const nl = txt(THREE, scene, n, { size: 72, color: '#ffffff', h: .5 }, [-5.2, y + .32, .3]); nl.center.set(0, .5);
    const cl = txt(THREE, scene, c + ' · ' + sub, { size: 52, font: 'MONO', color: '#aab6c4', h: .3 }, [-5.2, y - .34, .3]); cl.center.set(0, .5);
    const tl = txt(THREE, scene, tm, { size: 120, color: css, glow: css, h: .95 }, [4.2, y, .3]); tl.userData.base = tl.scale.clone();
    return { slab, bar, nl, cl, tl, t0, t1, y }; });
  // 10.62 (2026) chip on MJW
  const c26 = txt(THREE, scene, '10.62 · 2026', { size: 54, font: 'MONO', color: '#c9f6ff', h: .32 }, [4.2, 4.6 - 2.05 - .62, .3]);
  // Olympic record line
  const orBar = new THREE.Mesh(new THREE.BoxGeometry(12.4, .06, .06), new THREE.MeshBasicMaterial({ color: 0xffc83d, transparent: true, opacity: 0 })); orBar.position.set(0, 6.05, .2); scene.add(orBar);
  const orL = txt(THREE, scene, 'OLYMPIC RECORD 10.61 · THOMPSON-HERAH · TOKYO 2021', { size: 56, font: 'MONO', color: '#ffe08a', glow: '#ffc83d', h: .34 }, [0, 6.4, .2]);
  const eq = txt(THREE, scene, '= OR', { size: 70, color: '#ffe08a', glow: '#ffc83d', h: .45 }, [5.6, 4.6 - 2.05 + .55, .4]);
  const src = hudOn(THREE, cam, 'WORLD ATHLETICS RESULTS', { size: 40, font: 'MONO', color: '#7c8a99', h: .1 }, -1.95);
  return { scene, camera: cam, bloom: { strength: .55, radius: .5, threshold: .55 },
    update(t) {
      const a = t / 36; cam.position.set(-.8 + 1.6 * a, 3.6 - .3 * a, 18.5 - 1.2 * a); cam.lookAt(0, 3.4, 0);
      for (const c of cards) { const o = fadeIn(t, c.t0), u = ease((t - c.t0) / .45);
        c.slab.material.opacity = .92 * o; c.bar.material.opacity = o; c.slab.position.x = (1 - u) * -6; c.bar.position.x = -5.6 + (1 - u) * -6;
        c.nl.material.opacity = fadeIn(t, c.t0 + .2); c.cl.material.opacity = fadeIn(t, c.t0 + .35);
        const v = fadeIn(t, c.t1, .25); c.tl.material.opacity = v; c.tl.scale.copy(c.tl.userData.base).multiplyScalar(1 + (1 - ease((t - c.t1) / .3)) * .4); }
      c26.material.opacity = fadeIn(t, 16.8);
      orBar.material.opacity = fadeIn(t, 24.3); orL.material.opacity = fadeIn(t, 24.6);
      eq.material.opacity = fadeIn(t, 29.4) * (.7 + .3 * Math.sin(t * 5));
      src.material.opacity = fadeIn(t, 1) * .9;
    } };
}
