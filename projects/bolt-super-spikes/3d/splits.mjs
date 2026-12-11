// Bolt's 9.58 (Berlin 2009) on a glowing 100 m straight: official 10 m splits, 41 footprints, top speed 12.27 m/s at 65 m
import { fonts, label, ease, clamp01 } from './lib.mjs';
const SPL = [0, 1.89, 2.88, 3.78, 4.64, 5.47, 6.29, 7.10, 7.92, 8.75, 9.58];      // IAAF/DLV official cumulative splits
const STEPS = [6, 5, 4, 4, 4, 3, 4, 3, 4, 4];                                   // steps per 10 m (Stuhec et al. 2023) = 41
// scene time -> race time knots (slow motion through the voice section)
const K = [[0, 0], [3.6, 0], [4.2, 0.146], [9.2, 4.64], [13.4, 7.10], [17.5, 8.6], [20.5, 9.58]];
const rtOf = t => { for (let i = 1; i < K.length; i++) if (t <= K[i][0]) { const [a, b] = [K[i - 1], K[i]]; return b[1] - (b[1] - a[1]) * (1 - (t - a[0]) / (b[0] - a[0])) ; } return 9.58; };
const posOf = rt => { if (rt <= .146) return 0; for (let i = 1; i < SPL.length; i++) if (rt <= SPL[i]) { const f = (rt - SPL[i - 1]) / (SPL[i] - SPL[i - 1]); return (i - 1) * 10 + 10 * (i === 1 ? Math.pow(f, 1.6) : f); } return 100; };
export default async function (THREE, { W, H }) {
  await fonts();
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x04060b); scene.fog = new THREE.Fog(0x04060b, 60, 160);
  const cam = new THREE.PerspectiveCamera(40, W / H, .1, 400);
  scene.add(new THREE.AmbientLight(0x30384a, 1.2)); scene.add(cam); const dl = new THREE.DirectionalLight(0xffffff, 2.2); dl.position.set(20, 30, 20); scene.add(dl); const hl = new THREE.HemisphereLight(0x8fb0ff, 0x200a06, .9); scene.add(hl);
  const S = .5;                                                  // world units per metre
  const track = new THREE.Mesh(new THREE.PlaneGeometry(100 * S + 20, 9), new THREE.MeshStandardMaterial({ color: 0xa03424, roughness: .8 }));
  track.rotation.x = -Math.PI / 2; track.position.x = 50 * S; scene.add(track);
  const lm = new THREE.MeshBasicMaterial({ color: 0xbfc6d0 });
  for (const z of [-1.2, 1.2]) { const l = new THREE.Mesh(new THREE.PlaneGeometry(100 * S + 20, .05), lm); l.rotation.x = -Math.PI / 2; l.position.set(50 * S, .01, z); scene.add(l); }
  const gates = [], tags = [];
  for (let m = 0; m <= 100; m += 10) {
    const g = new THREE.Mesh(new THREE.PlaneGeometry(.08, 2.4), new THREE.MeshBasicMaterial({ color: m === 100 ? 0xffffff : 0x3df2ff, transparent: true, opacity: .55 }));
    g.rotation.x = -Math.PI / 2; g.position.set(m * S, .012, 0); scene.add(g);
    const d = label(THREE, m + 'M', { size: 60, font: 'MONO', color: '#8fa0b4', h: .55 }); d.position.set(m * S, .3, 2.2); scene.add(d);
    if (m) { const tg = label(THREE, SPL[m / 10].toFixed(2), { size: 90, color: m === 70 ? '#3df2ff' : '#ffffff', glow: m === 70 ? '#3df2ff' : null, h: .95 }); tg.material.opacity = 0; tg.position.set(m * S, 2.4, 0); scene.add(tg); tags.push([tg, m]); }
    gates.push(g);
  }
  // 41 footprints (left/right alternating), each lights when the runner reaches it
  const fp = []; let k = 0;
  for (let s = 0; s < 10; s++) for (let j = 0; j < STEPS[s]; j++) {
    const m = s * 10 + 10 * (j + 1) / STEPS[s] - (s === 0 ? 1.2 * (1 - (j + 1) / STEPS[s]) : 0);
    const f = new THREE.Mesh(new THREE.PlaneGeometry(.42, .2), new THREE.MeshBasicMaterial({ color: 0xffe500, transparent: true, opacity: 0 }));
    f.rotation.x = -Math.PI / 2; f.position.set(m * S, .02, (k % 2 ? .35 : -.35)); scene.add(f); fp.push([f, m]); k++;
  }
  const head = new THREE.Mesh(new THREE.SphereGeometry(.32, 24, 16), new THREE.MeshBasicMaterial({ color: 0xffffff })); scene.add(head);
  const trailM = new THREE.MeshBasicMaterial({ color: 0xffe500, transparent: true, opacity: .6 });
  const trail = new THREE.Mesh(new THREE.BoxGeometry(1, .16, .16), trailM); scene.add(trail);
  const clock = label(THREE, '0.00', { size: 150, color: '#ffffff', h: .9 }); cam.add(clock); clock.position.set(0, 1.45, -6);
  const title = label(THREE, 'BERLIN 2009 · OFFICIAL SPLITS', { size: 60, font: 'MONO', color: '#c8d0d8', h: .26 }); cam.add(title); title.position.set(0, 1.98, -6);
  const react = label(THREE, 'REACTION 0.146', { size: 80, color: '#ffe500', glow: '#ffb000', h: .42 }); react.material.opacity = 0; cam.add(react); react.position.set(0, .95, -6);
  const seg = label(THREE, '60→70M IN 0.81', { size: 80, color: '#3df2ff', glow: '#3df2ff', h: .42 }); seg.material.opacity = 0; cam.add(seg); seg.position.set(0, .95, -6);
  const vmax = label(THREE, 'TOP SPEED 12.27 M/S · 65M', { size: 80, color: '#ffffff', glow: '#3df2ff', h: .42 }); vmax.material.opacity = 0; cam.add(vmax); vmax.position.set(0, .95, -6);
  const stp = label(THREE, '41 STEPS', { size: 130, color: '#ffe500', glow: '#ffb000', h: .75 }); stp.material.opacity = 0; cam.add(stp); stp.position.set(0, .9, -6);
  return { scene, camera: cam, bloom: { strength: .4, radius: .4, threshold: .88 },
    update(t) {
      const rt = rtOf(t), x = posOf(rt) * S;
      head.position.set(x, .55, 0);
      const len = Math.max(.05, Math.min(6, x * .4)); trail.scale.x = len; trail.position.set(x - len / 2, .55, 0);
      clock.material.map.image; // keep
      const c = clock.material.map.image.getContext('2d'); const cw = clock.material.map.image.width, ch = clock.material.map.image.height;
      c.clearRect(0, 0, cw, ch); c.font = '150px MB'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#ffffff'; c.fillText(rt.toFixed(2), cw / 2, ch / 2); clock.material.map.needsUpdate = true;
      for (const [tg, m] of tags) tg.scale.set(tg.userData.sx || (tg.userData.sx = tg.scale.x), tg.userData.sy || (tg.userData.sy = tg.scale.y), 1), tg.material.opacity = clamp01((posOf(rt) - m + .5) / 1.5);
      for (const [f, m] of fp) f.material.opacity = posOf(rt) >= m ? (t > 23.2 ? .6 + .4 * Math.sin(t * 6 + m) : .75) : 0;
      // camera: follow, then pull back wide for the 41 steps
      const wide = ease((t - 21) / 2.2);
      const fx = Math.max(x + 2, 6);
      const P0 = new THREE.Vector3(fx - 4, 4.5, 11), L0 = new THREE.Vector3(fx, 1.0, 0), P1 = new THREE.Vector3(-7, 9, 8), L1 = new THREE.Vector3(24, 0, 0);
      cam.position.copy(P0.lerp(P1, wide)); cam.lookAt(L0.lerp(L1, wide));
      react.material.opacity = clamp01((t - 4.0) / .3) * (1 - clamp01((t - 8.2) / .4));
      seg.material.opacity = clamp01((t - 12.9) / .3) * (1 - clamp01((t - 15.6) / .4));
      vmax.material.opacity = clamp01((t - 15.9) / .3) * (1 - clamp01((t - 20.6) / .4));
      stp.material.opacity = clamp01((t - 23.2) / .4);
    } };
}
