// 3a–3b: 400 m WR 43.18, Seville 1999: a runner goes round a lap, 100 m splits 11.10 / 10.12 / 10.44 / 11.52 land as he passes each mark; 21.22 at 200
import { fonts, cues, label, ease, fin, win, stage, at, GOLD, CYAN, GREY, clamp01 } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts(); const C = await cues('seville');
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  // stadium oval in the x-z plane: two straights (length L) + two bends (radius R); scale 1 unit = 10 m-ish
  const L = 2.4, R = 1.55, Y = -1.0;
  const pt = d => {                       // d in metres 0..400 from the start of the back... start at the end of the home bend (staggered start ignored)
    const P = 2 * L + 2 * Math.PI * R, u = (d / 400) * P;   // map 400 m onto the oval perimeter
    if (u < Math.PI * R) { const a = -Math.PI / 2 + u / R; return [L / 2 + R * Math.cos(a), R * Math.sin(a)]; }          // bend 1 (right)
    if (u < Math.PI * R + L) { const v = u - Math.PI * R; return [L / 2 - v, R]; }                                    // back straight
    if (u < 2 * Math.PI * R + L) { const a = Math.PI / 2 + (u - Math.PI * R - L) / R; return [-L / 2 + R * Math.cos(a), R * Math.sin(a)]; }
    const v = u - 2 * Math.PI * R - L; return [-L / 2 + v, -R];                                                         // home straight
  };
  const lanePts = []; for (let d = 0; d <= 400; d += 2) { const [x, z] = pt(d); lanePts.push(new THREE.Vector3(x, Y, z)); }
  const trackM = new THREE.MeshStandardMaterial({ color: 0x8a2a1c, roughness: .9, transparent: true, opacity: 0, depthWrite: false });
  const track = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(lanePts, true), 400, .32, 6, true), trackM); track.scale.y = .08; track.position.y = Y * .92; scene.add(track);
  const trailM = new THREE.LineBasicMaterial({ color: 0xffc83d, transparent: true, opacity: 0 }); const trailG = new THREE.BufferGeometry(); const trail = new THREE.Line(trailG, trailM); scene.add(trail);
  const dot = new THREE.Mesh(new THREE.SphereGeometry(.17, 24, 16), new THREE.MeshStandardMaterial({ color: 0xffc83d, emissive: 0xffa000, emissiveIntensity: 1.2 })); scene.add(dot);
  const title = add(label(THREE, '400M WORLD RECORD · SEVILLE 1999', { size: 64, color: '#ffffff', h: .36 })); title.position.set(0, 3.0, 0);
  const clock = add(label(THREE, '0.00', { size: 160, color: GOLD, glow: '#ff9a00', h: 1.0 }));
  const SPL = [11.10, 10.12, 10.44, 11.52], CUM = [11.10, 21.22, 31.66, 43.18];
  const marks = SPL.map((s, i) => { const S = add(label(THREE, (i ? '+' : '') + s.toFixed(2), { size: 70, color: i === 3 ? GOLD : '#ffffff', h: .42 })); const M = add(label(THREE, `${(i + 1) * 100}M · ${CUM[i].toFixed(2)}`, { size: 44, font: 'MONO', color: GREY, h: .24 })); return { S, M }; });
  const old = add(label(THREE, 'BROKE BUTCH REYNOLDS’ 43.29 (1988)', { size: 52, font: 'MONO', color: '#ffffff', h: .28 }));
  const age = add(label(THREE, 'AGE 31', { size: 90, color: GOLD, h: .55 }));
  // race clock runs from cue 'go' to 'wr' compressed? No: real-time-ish lap, 43.18 s shown over ~ (wr+? ) -> we map the lap across go..s400 so splits land when he says them
  const T0 = C.go, T1 = C.s400 + .6;
  const lapT = t => { const u = clamp01((t - T0) / (T1 - T0)); return u * 43.18; };        // race seconds shown
  const dist = rs => { let d = 0, c = 0; for (let i = 0; i < 4; i++) { if (rs <= CUM[i]) return d + 100 * (rs - c) / SPL[i]; d += 100; c = CUM[i]; } return 400; };
  return { scene, camera: cam, bloom: { strength: .6, radius: .5, threshold: .75 },
    update(t) {
      const rs = lapT(t), d = dist(rs), [x, z] = pt(d); dot.position.set(x, Y + .17, z);
      trackM.opacity = fin(t, 0, .6); title.material.opacity = fin(t, .1);
      const tp = []; for (let k = 0; k <= d; k += 2) { const [a, b] = pt(k); tp.push(new THREE.Vector3(a, Y + .05, b)); } if (tp.length > 1) { trailG.setFromPoints(tp); } trailM.opacity = fin(t, T0);
      clock.material.dispose; clock.position.set(0, 1.9, 0); clock.material.opacity = fin(t, T0 - .2);
      if (clock.userData.v !== rs.toFixed(2)) { clock.userData.v = rs.toFixed(2); const n = label(THREE, rs.toFixed(2), { size: 160, color: '#ffc83d', glow: '#ff9a00', h: 1.0 }); clock.material.map.dispose(); clock.material.map = n.material.map; n.material.dispose(); clock.scale.copy(n.scale); }
      marks.forEach((m, i) => { const [mx, mz] = pt((i + 1) * 100 - .01); const on = fin(t, T0 + (T1 - T0) * CUM[i] / 43.18 - .05, .25);
        m.S.position.set(mx * 1.18, Y + .75, mz * 1.18); m.M.position.set(mx * 1.18, Y + .32, mz * 1.18); m.S.material.opacity = on; m.M.material.opacity = on; });
      old.position.set(0, 1.05, 0); old.material.opacity = win(t, C.reyn - .2, C.s200 - .3);
      age.position.set(0, 1.05, 0); age.material.opacity = fin(t, C.age - .2);
      const k = clamp01((t - T0) / (T1 - T0));
      cam.position.set(Math.sin(t * .12) * .8, 4.6 - .6 * k, 9.6); cam.lookAt(0, -.6, 0);
    } };
}
