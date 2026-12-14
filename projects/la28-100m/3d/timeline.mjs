// Every Olympic women's 100 m, 1928-2024 (23 editions; none in 1940/44), was spread over at least two days (Olympedia).
// LA28: all rounds on day 1, Sat 15 July 2028 (World Athletics, 12 Nov 2025).
import { fonts, label, ease, clamp01, stage, block, hudOn, txt, fadeIn, PINK, CYAN } from './lib.mjs';
const YRS = [1928, 1932, 1936, 1948, 1952, 1956, 1960, 1964, 1968, 1972, 1976, 1980, 1984, 1988, 1992, 1996, 2000, 2004, 2008, 2012, 2016, 2021, 2024];
export default async function (THREE, { W, H }) {
  await fonts();
  const P = globalThis.TL || {};
  const A = P.appear || [5.4, 11.6], S = P.hud1 ?? 12.3, L = P.la ?? 16.3, H2 = P.hud2 ?? 17.4, CAM = P.cam || [[0, -21], [5.4, -21], [11.6, 19], [14.8, 19], [16.0, 25.5]];
  const { scene, cam } = stage(THREE, W, H, { fog: [20, 70] });
  const X = i => -24 + i * 2.1;
  const cols = YRS.map((y, i) => {
    const d1 = block(THREE, scene, 1.3, 1.0, 1.3, CYAN, .85), d2 = block(THREE, scene, 1.3, 1.0, 1.3, CYAN, .85);
    d1.position.set(X(i), .55, 0); d2.position.set(X(i), 1.75, 0);
    const yl = txt(THREE, scene, String(y), { size: 64, font: 'MONO', color: '#e6edf5', h: .55 }, [X(i), .1, 1.6]);
    return { d1, d2, yl, t0: A[0] + (A[1] - A[0]) * i / (YRS.length - 1) }; });
  const xl = X(YRS.length) + 1.2;
  const la = block(THREE, scene, 1.9, 3.3, 1.9, PINK, .95); la.position.set(xl, 1.7, 0);
  const rings = [0, 1, 2].map(k => { const r = new THREE.Mesh(new THREE.TorusGeometry(1.45, .06, 8, 48), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0 }));
    r.rotation.x = Math.PI / 2; r.position.set(xl, .7 + k * 1.05, 0); scene.add(r); return r; });
  const lal = txt(THREE, scene, '2028', { size: 90, color: '#ff4f9a', glow: '#ff4f9a', h: .6 }, [xl, .1, 1.9]);
  const k1 = txt(THREE, scene, '2 DAYS', { size: 70, font: 'MONO', color: '#4fe8ff', h: .38 }, [X(0) - 2.2, 1.15, 0]);
  const h1 = hudOn(THREE, cam, P.t1 || '1928 → 2024 · EVERY OLYMPICS', { size: 96, color: '#ffffff', h: .3 }, 1.62);
  const h1b = hudOn(THREE, cam, P.t1b || "WOMEN'S 100M = 2 DAYS", { size: 96, color: '#4fe8ff', glow: '#4fe8ff', h: .3 }, 1.28);
  const h2 = hudOn(THREE, cam, P.t2 || 'LA28 · ALL 3 ROUNDS · 1 DAY', { size: 100, color: '#ff4f9a', glow: '#ff4f9a', h: .32 }, P.y2 ?? -1.5);
  const src = hudOn(THREE, cam, 'OLYMPEDIA · WORLD ATHLETICS', { size: 40, font: 'MONO', color: '#7c8a99', h: .1 }, -1.95);
  const camX = t => { let k = 0; while (k < CAM.length - 1 && t > CAM[k + 1][0]) k++; if (k >= CAM.length - 1) return CAM[k][1];
    const [a, xa] = CAM[k], [b, xb] = CAM[k + 1]; if (t < a) return xa; const u = (t - a) / (b - a); return xa + (xb - xa) * (u * u * (3 - 2 * u)); };
  return { scene, camera: cam, bloom: { strength: .55, radius: .5, threshold: .55 },
    update(t) {
      const x = camX(t); cam.position.set(x - 3, 7, 17.5); cam.lookAt(x, 1.6, 0);
      for (const c of cols) { const u = ease((t - c.t0) / .35), o = clamp01((t - c.t0) / .2);
        c.d1.material.opacity = c.d1.userData.op * o; c.d2.material.opacity = c.d2.userData.op * clamp01((t - c.t0 - .12) / .2);
        c.d1.position.y = .55 + (1 - u) * 3; c.d2.position.y = 1.75 + (1 - ease((t - c.t0 - .12) / .35)) * 3; c.yl.material.opacity = o; }
      k1.material.opacity = fadeIn(t, A[0] + .3) * .9;
      const u = ease((t - L) / .5); la.material.opacity = .95 * fadeIn(t, L, .25); la.position.y = 1.7 + (1 - u) * 5; lal.material.opacity = fadeIn(t, L + .2);
      rings.forEach((r, k) => { r.material.opacity = fadeIn(t, L + .5 + k * .3, .25) * (.75 + .25 * Math.sin(t * 6 + k)); });
      h1.material.opacity = fadeIn(t, S) * (1 - fadeIn(t, L - .2, .4)); h1b.material.opacity = fadeIn(t, S + .3) * (1 - fadeIn(t, L - .2, .4));
      h2.material.opacity = fadeIn(t, H2); src.material.opacity = fadeIn(t, 1) * .9;
    } };
}
