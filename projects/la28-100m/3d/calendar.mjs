// Olympic women's 100 m by day (Olympedia; Paris times = local schedule): Tokyo 2021 R1 Fri 30 Jul, semi+final Sat 31 Jul;
// Paris 2024 R1 Fri 2 Aug, semi 7:50 pm + final 9:20 pm Sat 3 Aug. LA28: R1, semi, final all Sat 15 Jul 2028 (World Athletics).
// cue times = seconds from the start of section 3 (voice timeline 43.7 s)
import { fonts, label, ease, clamp01, stage, block, hudOn, txt, fadeIn, PINK, CYAN, GOLD } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const { scene, cam } = stage(THREE, W, H, { fog: [25, 80] });
  const ROWS = [   // [title, y(z), appear, days:[ [date, x, rounds:[[name, t, sub?]] ] ] ]
    ['PARIS 2024', 0, .2, [['FRI 2 AUG', -3.4, [['ROUND 1', 1.2]]], ['SAT 3 AUG', 3.4, [['SEMI', 3.3, '7:50 PM', 13.1], ['FINAL', 4.0, '9:20 PM', 15.2]]]]],
    ['TOKYO 2021', -5.2, 6.4, [['FRI 30 JUL', -3.4, [['ROUND 1', 6.6]]], ['SAT 31 JUL', 3.4, [['SEMI', 6.9], ['FINAL', 7.2]]]]],
    ['LA 2028', 5.4, 23.9, [['SAT 15 JULY', 0, [['ROUND 1', 27.3, 'MORNING'], ['SEMI', 29.3, 'EVENING'], ['FINAL', 31.4, 'SAME NIGHT']]]]]];
  const items = [];
  for (const [title, z, t0, days] of ROWS) {
    const la = title.startsWith('LA'), col = la ? PINK : CYAN;
    const tl = txt(THREE, scene, title, { size: 80, color: la ? '#ff4f9a' : '#ffffff', glow: la ? '#ff4f9a' : null, h: .55 }, [la ? -5.2 : -6.2, .25, z - 2.1]); tl.center.set(0, .5);
    items.push({ o: tl, t0 });
    for (const [date, x, rounds] of days) {
      const w = la ? 10.4 : 5.6;
      const pad = new THREE.Mesh(new THREE.BoxGeometry(w, .14, 3.4), new THREE.MeshStandardMaterial({ color: 0x101826, emissive: la ? 0x2a0a1a : 0x0a1a28, roughness: .4, metalness: .4, transparent: true, opacity: 0 }));
      pad.position.set(x, .07, z); scene.add(pad); items.push({ o: pad, t0, mat: true, op: 1 });
      const dl = txt(THREE, scene, date, { size: 64, font: 'MONO', color: '#c9d3de', h: .4 }, [x, .25, z + 2.0]); items.push({ o: dl, t0: t0 + .2 });
      rounds.forEach(([name, tr, sub, ts], k) => {
        const n = rounds.length, bw = la ? 3.0 : (n > 1 ? 2.5 : 3.2), bx = x + (k - (n - 1) / 2) * (bw + .3);
        const b = block(THREE, scene, bw, .9, 1.9, col); b.position.set(bx, .55, z); items.push({ o: b, t0: tr, drop: .55 });
        const l = txt(THREE, scene, name, { size: 70, color: '#ffffff', h: .4 }, [bx, .6, z + 1.0]); items.push({ o: l, t0: tr + .25, follow: b });
        if (sub) { const s = txt(THREE, scene, sub, { size: 64, font: 'MONO', color: la ? '#ffd0e4' : '#ffe08a', h: .36 }, [bx, 1.45, z + 1.0]); items.push({ o: s, t0: ts ?? tr + .4 }); }
      });
    }
  }
  // "sleep" moon between the Paris days
  const moon = txt(THREE, scene, '☾ SLEEP', { size: 70, font: 'MONO', color: '#9fb4ff', glow: '#6f8cff', h: .42 }, [0, 1.3, 0]); items.push({ o: moon, t0: 9.2, out: 20 });
  const tm = txt(THREE, scene, '☾ SLEEP', { size: 70, font: 'MONO', color: '#9fb4ff', glow: '#6f8cff', h: .42 }, [0, 1.3, -5.2]); items.push({ o: tm, t0: 9.4, out: 20 });
  const h1 = hudOn(THREE, cam, '2 ROUNDS IN 1 NIGHT', { size: 96, color: '#ffe08a', glow: '#ffc83d', h: .3 }, 1.6); 
  const h2 = hudOn(THREE, cam, '3 ROUNDS IN 1 DAY · FIRST TIME', { size: 96, color: '#ff4f9a', glow: '#ff4f9a', h: .3 }, -1.55);
  const src = hudOn(THREE, cam, 'OLYMPEDIA · PARIS 2024 / TOKYO 2020 TIMETABLES · WORLD ATHLETICS', { size: 40, font: 'MONO', color: '#7c8a99', h: .1 }, -1.95);
  // camera: Paris (0-6) -> pull back to Paris+Tokyo (6-12) -> Paris close for times (12-21) -> LA row (22-33)
  const KEYS = [[0, [0, 10, 18], [0, 0, 0]], [5.5, [0, 10, 18], [0, 0, 0]], [7.0, [0, 17, 19], [0, 0, -2.6]], [11.5, [0, 17, 19], [0, 0, -2.6]],
    [12.6, [2.5, 8, 13], [2.5, .5, 0]], [21.5, [2.5, 8, 13], [2.5, .5, 0]], [23.6, [0, 15, 23], [0, 0, 2.2]], [34, [0, 14, 22], [0, 0, 2.4]]];
  const V = (a, b, u) => new THREE.Vector3(...a).lerp(new THREE.Vector3(...b), u);
  return { scene, camera: cam, bloom: { strength: .5, radius: .5, threshold: .6 },
    update(t) {
      let k = 0; while (k < KEYS.length - 2 && t > KEYS[k + 1][0]) k++;
      const [ta, pa, la] = KEYS[k], [tb, pb, lb] = KEYS[k + 1], u = ease(clamp01((t - ta) / (tb - ta)));
      cam.position.copy(V(pa, pb, u)); cam.lookAt(V(la, lb, u));
      for (const it of items) {
        let o = fadeIn(t, it.t0, it.drop ? .2 : .35); if (it.out) o *= 1 - fadeIn(t, it.out);
        if (it.mat) it.o.material.opacity = o * it.op; else if (it.drop) { it.o.material.opacity = it.o.userData.op * o; it.o.position.y = it.drop + (1 - ease((t - it.t0) / .4)) * 3; }
        else it.o.material.opacity = o;
        if (it.follow) it.o.position.y = it.follow.position.y + .05;
      }
      h1.material.opacity = fadeIn(t, 16.5) * (1 - fadeIn(t, 22, .5)); h2.material.opacity = fadeIn(t, 31.8); src.material.opacity = fadeIn(t, 1) * .9;
    } };
}
