// Ghost race (full screen): Bolt 9.58 (real, Berlin 2009 splits) vs ~9.52 (studies' avg gain applied) vs 9.42 (UMass/PUMA model).
// Each ghost runs Bolt's real split profile scaled in time to its final mark.  Gaps at the line are computed from that profile.
import { fonts, label, ease, clamp01 } from './lib.mjs';
const SPL = [0, 1.89, 2.88, 3.78, 4.64, 5.47, 6.29, 7.10, 7.92, 8.75, 9.58];
const posReal = rt => { if (rt <= .146) return 0; for (let i = 1; i < SPL.length; i++) if (rt <= SPL[i]) { const f = (rt - SPL[i - 1]) / (SPL[i] - SPL[i - 1]); return (i - 1) * 10 + 10 * (i === 1 ? Math.pow(f, 1.6) : f); } return 100 + (rt - 9.58) * 11.5; };
const RACE0 = 14.0;                     // scene time of the gun
export default async function (THREE, { W, H }) {
  await fonts();
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x020308); scene.fog = new THREE.Fog(0x020308, 40, 150);
  const cam = new THREE.PerspectiveCamera(50, W / H, .1, 400); scene.add(cam);
  scene.add(new THREE.AmbientLight(0x303850, 1.1)); const hl = new THREE.HemisphereLight(0x8fb0ff, 0x200a06, .8); scene.add(hl);
  const dl = new THREE.DirectionalLight(0xffffff, 1.6); dl.position.set(10, 30, -40); scene.add(dl);
  const LW = 1.22, N = 8, L = 100;
  const track = new THREE.Mesh(new THREE.PlaneGeometry(N * LW + 4, L + 60), new THREE.MeshStandardMaterial({ color: 0x8a2c20, roughness: .85 }));
  track.rotation.x = -Math.PI / 2; track.position.z = -L / 2 - 5; scene.add(track);
  const lineM = new THREE.MeshBasicMaterial({ color: 0xd8dde3 });
  for (let i = 0; i <= N; i++) { const l = new THREE.Mesh(new THREE.PlaneGeometry(.05, L + 60), lineM); l.rotation.x = -Math.PI / 2; l.position.set((i - N / 2) * LW, .01, -L / 2 - 5); scene.add(l); }
  const fin = new THREE.Mesh(new THREE.PlaneGeometry(N * LW, .14), new THREE.MeshBasicMaterial({ color: 0xffffff })); fin.rotation.x = -Math.PI / 2; fin.position.set(0, .013, -L); scene.add(fin);
  const st = fin.clone(); st.position.z = 0; scene.add(st);
  for (const x of [-26, 26]) for (let k = 0; k < 6; k++) { const s = label(THREE, '●', { size: 80, color: '#fff6dd', glow: '#fff', h: 2.6 }); s.position.set(x, 18 + (k % 2) * 1.4, -10 - k * 20); scene.add(s); }
  const R = [
    { lane: 3, T: 9.58, col: 0xffffff, glow: '#ffffff', name: 'BOLT 2009', mark: '9.58 · REAL', t0: 13.7 },
    { lane: 4, T: 9.52, col: 0x3df2ff, glow: '#3df2ff', name: 'STUDY BOLT', mark: '≈9.52 · ESTIMATE', t0: 16.0 },
    { lane: 5, T: 9.42, col: 0xff2bd6, glow: '#ff2bd6', name: 'MODEL BOLT', mark: '9.42 · PUMA-FUNDED MODEL', t0: 19.0 }];
  for (const r of R) {
    r.x = (r.lane - (N - 1) / 2) * LW;
    r.m = new THREE.MeshStandardMaterial({ color: r.col, emissive: r.col, emissiveIntensity: 1.2, transparent: true, opacity: .85 });
    r.body = new THREE.Mesh(new THREE.CapsuleGeometry(.24, 1.1, 8, 16), r.m); scene.add(r.body);
    r.trailM = new THREE.MeshBasicMaterial({ color: r.col, transparent: true, opacity: .45 });
    r.trail = new THREE.Mesh(new THREE.BoxGeometry(.14, .14, 1), r.trailM); scene.add(r.trail);
    r.lane_ = new THREE.Mesh(new THREE.PlaneGeometry(LW - .1, L), new THREE.MeshBasicMaterial({ color: r.col, transparent: true, opacity: 0 })); r.lane_.rotation.x = -Math.PI / 2; r.lane_.position.set(r.x, .015, -L / 2); scene.add(r.lane_);
    r.tag = label(THREE, r.name, { size: 90, color: '#ffffff', glow: r.glow, h: .62 }); r.tag.material.opacity = 0; scene.add(r.tag);
    r.tag2 = label(THREE, r.mark, { size: 60, font: 'MONO', color: '#ffffff', h: .36 }); r.tag2.material.opacity = 0; scene.add(r.tag2);
  }
  // HUD
  const hud = (txt, o, y) => { const s = label(THREE, txt, o); cam.add(s); s.position.set(0, y, -6); return s; };
  const title = hud('THE GHOST RACE', { size: 110, color: '#ffffff', glow: '#3df2ff', h: .42 }, 2.6);
  const tsub = hud('BOLT’S REAL BERLIN SPLITS, SCALED TO EACH TIME', { size: 52, font: 'MONO', color: '#9aa6b8', h: .2 }, 2.28);
  const clock = hud('0.00', { size: 160, color: '#ffffff', h: .62 }, 1.85); clock.material.opacity = 0;
  // photo-finish gaps (where real Bolt was when each ghost crossed the line)
  const gaps = [{ ref: 9.52, col: 0x3df2ff, glow: '#3df2ff', txt: '≈0.7 M', t0: 24.3 }, { ref: 9.42, col: 0xff2bd6, glow: '#ff2bd6', txt: '≈1.9 M', t0: 26.9 }];
  const real = R[0];
  for (const g of gaps) {
    g.pos = posReal(g.ref);  // real Bolt's distance at that moment
    g.ghost = new THREE.Mesh(new THREE.CapsuleGeometry(.24, 1.1, 8, 16), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0 })); g.ghost.position.set(real.x, .8, -g.pos); scene.add(g.ghost);
    const len = 100 - g.pos;
    g.br = new THREE.Mesh(new THREE.BoxGeometry(.08, .08, len), new THREE.MeshBasicMaterial({ color: g.col, transparent: true, opacity: 0 })); g.br.position.set(real.x, 1.95 + (g.ref === 9.42 ? 1.1 : 0), -(g.pos + len / 2)); scene.add(g.br);
    g.lab = label(THREE, g.txt, { size: 120, color: '#ffffff', glow: g.glow, h: .6 }); g.lab.material.opacity = 0; g.lab.position.set(real.x, 2.45 + (g.ref === 9.42 ? 1.1 : 0), -(g.pos + len / 2)); scene.add(g.lab);
  }
  const note = hud('MODELLED · ILLUSTRATION', { size: 50, font: 'MONO', color: '#ffe500', h: .19 }, 2.0); note.material.opacity = 0;
  const setClock = v => { const im = clock.material.map.image, c = im.getContext('2d'); c.clearRect(0, 0, im.width, im.height); c.font = '160px MB'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#fff'; c.fillText(v.toFixed(2), im.width / 2, im.height / 2); clock.material.map.needsUpdate = true; };
  return { scene, camera: cam, bloom: { strength: .35, radius: .35, threshold: .86 },
    update(t) {
      const rt = Math.max(0, t - RACE0);
      for (const r of R) {
        const z = -Math.min(posReal(rt * 9.58 / r.T), 100 + Math.max(0, rt * 9.58 / r.T - 9.58) * 2);
        r.body.position.set(r.x, .8 + Math.abs(Math.sin(rt * 14)) * .08 * (rt > 0 ? 1 : 0), z);
        r.body.rotation.x = rt > .2 && -z < 99 ? -.25 : 0;
        const len = Math.max(.05, Math.min(10, -z * .35)); r.trail.scale.z = len; r.trail.position.set(r.x, .8, z + len / 2);
        const a = clamp01((t - r.t0) / .4); r.lane_.material.opacity = .14 * a;
        r.m.opacity = .25 + .6 * clamp01((t - 11.0) / .6);
        r.tag.position.set(.7, 2.9 + (r.lane - 3) * 1.25, z); r.tag2.position.set(.7, 2.4 + (r.lane - 3) * 1.25, z);
        if (t > 23.4) { const f = clamp01((t - 23.4) / .5); r.body.position.z = -100 - (r.lane === 3 ? 0 : 0); r.trail.scale.z = .01; r.m.opacity = r.lane === 3 ? .85 * (1 - f) : .85; }
        r.tag.material.opacity = a * (1 - clamp01((t - 23.6) / .4)); r.tag2.material.opacity = a * (1 - clamp01((t - 23.6) / .4));
      }
      clock.material.opacity = clamp01((t - 13.4) / .4) * (1 - clamp01((t - 23.6) / .4)); setClock(Math.min(rt, 9.58));
      title.material.opacity = tsub.material.opacity = 1;
      // camera: fly-in over the stadium -> behind the blocks -> chase -> side-on at the finish line
      let P, Lk;
      if (t < 11) { const f = ease(t / 11); P = new THREE.Vector3(14 - 12 * f, 26 - 19 * f, -60 + 68 * f); Lk = new THREE.Vector3(0, 0, -40 + 35 * f); }
      else if (t < RACE0 + .2) { P = new THREE.Vector3(2, 7, 8); Lk = new THREE.Vector3(0, .5, -5 - (t - 11) * 2); }
      else if (t < 23.4) { const lead = Math.max(...R.map(r => -r.body.position.z)); P = new THREE.Vector3(.9, 6.5, -lead + 10); Lk = new THREE.Vector3(.6, .6, -lead - 12); }
      else { const f = ease((t - 23.4) / 1.0); P = new THREE.Vector3(.9 + 7.4 * f, 6.5 - 4.0 * f, -90 - 9.0 * f); Lk = new THREE.Vector3(.6 - .6 * f, .6 + 1.2 * f, -112 + 12.9 * f); }
      cam.position.copy(P); cam.lookAt(Lk);
      for (const g of gaps) { const a = clamp01((t - g.t0) / .4); g.ghost.material.opacity = .45 * a; g.br.material.opacity = a; g.lab.material.opacity = a; }
      note.material.opacity = clamp01((t - 24.3) / .4); tsub.material.opacity = 1 - note.material.opacity;
    } };
}
