// The other side: all-time 100 m list (super-spike era rows in cyan) -> men under 10.00 per season -> 2026 hurdles world records
import { fonts, label, ease, clamp01 } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x05060b);
  const cam = new THREE.PerspectiveCamera(34, W / H, .1, 100); scene.add(cam); cam.position.set(0, 0, 14);
  scene.add(new THREE.AmbientLight(0x8090b0, 1)); const k = new THREE.DirectionalLight(0xffffff, 2.2); k.position.set(3, 6, 9); scene.add(k);
  const hud = (txt, o, y) => { const s = label(THREE, txt, o); cam.add(s); s.position.set(0, y, -6); s.material.opacity = 0; return s; };
  const fade = (o, a) => { o.traverse(c => { if (c.material) { c.material.transparent = true; c.material.opacity = a * (c.userData.op ?? 1); } }); };
  // ---- A: all-time board ----
  const A = new THREE.Group(); scene.add(A);
  const ROWS = [['1', '9.58', 'USAIN BOLT', '2009', 0], ['2', '9.69', 'TYSON GAY', '2009', 0], ['2', '9.69', 'YOHAN BLAKE', '2012', 0], ['4', '9.72', 'ASAFA POWELL', '2008', 0],
    ['5', '9.74', 'JUSTIN GATLIN', '2015', 0], ['6', '9.75', 'KISHANE THOMPSON', '2025', 1], ['—', '9.79', 'NOAH LYLES · PARIS', '2024', 2]];
  const rows = ROWS.map(([p, v, n, y, era], i) => {
    const g = new THREE.Group(); g.position.set(0, 2.5 - i * .92, 0); A.add(g);
    const col = era ? 0x3df2ff : (i === 0 ? 0xffe500 : 0x2a3346);
    const slab = new THREE.Mesh(new THREE.BoxGeometry(8.6, .78, .2), new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: era || i === 0 ? .35 : .1, roughness: .4 })); g.add(slab);
    slab.userData.op = era || i === 0 ? .55 : .9;
    const tx = (s, x, o) => { const L = label(THREE, s, o); L.position.set(x + L.scale.x / 2, 0, .2); g.add(L); return L; };
    tx(p, -4.1, { size: 70, color: '#ffffff', h: .42 }); tx(v, -3.3, { size: 84, color: '#ffffff', h: .5 }); tx(n, -1.4, { size: 64, color: '#ffffff', h: .38 });
    const yr = label(THREE, y, { size: 56, font: 'MONO', color: '#c8d0d8', h: .34 }); yr.position.set(3.6, 0, .2); g.add(yr);
    return { g, era, i };
  });
  const tA = hud('MEN’S 100M · ALL-TIME', { size: 74, color: '#ffffff', h: .3 }, 1.62);
  const sA = hud('CYAN = SUPER-SPIKE ERA (2021–)', { size: 50, font: 'MONO', color: '#3df2ff', h: .2 }, 1.36);
  // ---- B: men under 10.00 per season ----
  const B = new THREE.Group(); scene.add(B); B.position.y = -.6;
  const YRS = [[2012, 19], [2015, 27], [2016, 25], [2017, 19], [2018, 21], [2019, 19], [2021, 24], [2022, 30], [2023, 39], [2024, 35], [2025, 38], [2026, 49]];
  const bars = YRS.map(([y, n], i) => {
    const hot = y === 2019 || y === 2026, col = y >= 2021 ? 0x3df2ff : 0x8a94a8;
    const m = new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: .3, roughness: .35 });
    const b = new THREE.Mesh(new THREE.BoxGeometry(.5, 1, .5), m); b.position.x = -4.1 + i * .745; B.add(b);
    const yl = label(THREE, "'" + String(y).slice(2), { size: 52, font: 'MONO', color: '#9aa6b8', h: .3 }); yl.position.set(b.position.x, -.35, .3); B.add(yl);
    const nl = label(THREE, String(n), { size: 70, color: '#ffffff', h: .36 }); B.add(nl);
    return { b, m, n, y, nl, i, hot };
  });
  const tB = hud('MEN UNDER 10.00 · PER SEASON', { size: 74, color: '#ffffff', h: .3 }, 1.62);
  const sB = hud('WORLD ATHLETICS SEASON LISTS', { size: 50, font: 'MONO', color: '#9aa6b8', h: .2 }, 1.36);
  const top = hud('FASTEST SINCE 2021: 9.75', { size: 64, color: '#ffe500', glow: '#ffb000', h: .28 }, -1.25);
  // ---- C: 2026 world records ----
  const C = new THREE.Group(); scene.add(C);
  const card = (v, l1, l2, y, col) => { const g = new THREE.Group(); g.position.y = y; C.add(g);
    const V = label(THREE, v, { size: 170, color: '#ffffff', glow: col, h: 1.05 }); V.position.set(-1.6, .15, 0); g.add(V);
    const a = label(THREE, l1, { size: 66, color: '#ffffff', h: .38 }); a.position.set(1.2 + a.scale.x / 2 - 1.1, .35, 0); g.add(a);
    const b = label(THREE, l2, { size: 50, font: 'MONO', color: '#b8c2d2', h: .27 }); b.position.set(1.2 + b.scale.x / 2 - 1.1, -.15, 0); g.add(b);
    const wr = label(THREE, 'WORLD RECORD', { size: 52, color: col, h: .3 }); wr.position.set(-1.6, -.65, 0); g.add(wr); return g; };
  const c1 = card('12.09', 'MASAI RUSSELL', '100M HURDLES · ZÜRICH · AUG 2026', 1.3, '#ff2bd6');
  const c2 = card('45.80', 'ALISON DOS SANTOS', '400M HURDLES · ZÜRICH · AUG 2026', -1.4, '#3df2ff');
  const tC = hud('RECORDS THAT DID FALL', { size: 74, color: '#ffffff', h: .3 }, 1.62);
  return { scene, camera: cam, bloom: { strength: .35, radius: .35, threshold: .88 },
    update(t) {
      const aA = clamp01(t / .5) * (1 - clamp01((t - 17.0) / .5)), aB = clamp01((t - 17.3) / .5) * (1 - clamp01((t - 31.4) / .5)), aC = clamp01((t - 31.8) / .5);
      A.visible = aA > 0; B.visible = aB > 0; C.visible = aC > 0;
      for (const r of rows) { const a = clamp01((t - .3 - r.i * .25) / .4) * aA; fade(r.g, a);
        const on = r.era === 1 ? clamp01((t - 8.2) / .3) : r.era === 2 ? clamp01((t - 14.0) / .3) : 0; r.g.position.x = -on * .0; r.g.scale.setScalar(1 + .06 * on * (1 + .3 * Math.sin(t * 5)) ); if (r.era) fade(r.g, a * (.45 + .55 * on)); }
      A.rotation.y = Math.sin(t * .2) * .08; tA.material.opacity = sA.material.opacity = aA;
      for (const b of bars) { const g = ease((t - 17.6 - b.i * .12) / .7); const h = Math.max(.01, b.n * .062 * g); b.b.scale.y = h; b.b.position.y = h / 2;
        b.nl.position.set(b.b.position.x, h + .3, .3);
        const hi = b.y === 2019 ? clamp01((t - 19.5) / .3) : b.y === 2026 ? clamp01((t - 22.9) / .3) : 0;
        b.m.emissiveIntensity = .3 + 1.2 * hi; b.nl.scale.set(b.nl.userData.sx || (b.nl.userData.sx = b.nl.scale.x), b.nl.userData.sy || (b.nl.userData.sy = b.nl.scale.y), 1);
        b.nl.scale.multiplyScalar(1 + .5 * hi); fade(b.b, aB); fade(b.nl, aB * (b.hot ? 1 : .6 + .4 * g)); }
      B.children.forEach(c => { if (c.isSprite && !bars.some(b => b.nl === c)) c.material.opacity = aB; });
      tB.material.opacity = sB.material.opacity = aB; top.material.opacity = aB * clamp01((t - 25.5) / .4);
      fade(c1, aC * clamp01((t - 32.6) / .4)); fade(c2, aC * clamp01((t - 36.2) / .4)); tC.material.opacity = aC;
      cam.position.set(Math.sin(t * .17) * .5, .1, 14 - .03 * (t % 17)); cam.lookAt(0, 0, 0);
    } };
}
