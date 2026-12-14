// LA Memorial Coliseum (stylised, procedural): dusk fly-in, peristyle + torch, then the three women's 100 m rounds of day 1
// light the home straight one after another.  Facts: LA28 day 1 = Sat 15 July 2028; all three rounds that day (World Athletics, 12 Nov 2025).
import { fonts, label, ease, clamp01 } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const C = globalThis.COL || {}; const T = +(C.T || globalThis.SCENE_T || 0);
  const scene = new THREE.Scene();
  const sky = new THREE.Mesh(new THREE.SphereGeometry(900, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false,
    vertexShader: 'varying vec3 p; void main(){ p = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: 'varying vec3 p; void main(){ float h = clamp(p.y*1.6+.08,0.,1.); vec3 lo=vec3(1.0,.42,.18), mid=vec3(.42,.14,.32), hi=vec3(.03,.05,.14); vec3 c = h<.25? mix(lo,mid,h/.25) : mix(mid,hi,(h-.25)/.75); gl_FragColor=vec4(c*.85,1.); }' }));
  scene.add(sky);
  scene.fog = new THREE.Fog(0x2a1426, 380, 1100);
  const cam = new THREE.PerspectiveCamera(42, W / H, .5, 2000); scene.add(cam);
  scene.add(new THREE.AmbientLight(0x6a5a80, .9));
  const sun = new THREE.DirectionalLight(0xffa060, 1.6); sun.position.set(-200, 60, -80); scene.add(sun);
  scene.add(new THREE.HemisphereLight(0x8090ff, 0x301008, .7));
  const ZR = .56;                                   // oval: z scaled
  const g0 = new THREE.Mesh(new THREE.PlaneGeometry(8000, 8000), new THREE.MeshStandardMaterial({ color: 0x120c14, roughness: 1 }));
  g0.rotation.x = -Math.PI / 2; g0.position.y = -.2; scene.add(g0);
  // infield + track (oval rings)
  const ring = (r0, r1, col, y, op = 1) => { const m = new THREE.Mesh(new THREE.RingGeometry(r0, r1, 160, 1), new THREE.MeshStandardMaterial({ color: col, roughness: .85, transparent: op < 1, opacity: op }));
    m.rotation.x = -Math.PI / 2; m.scale.set(1, 1, 1); m.position.y = y; const g = new THREE.Group(); g.add(m); g.scale.z = ZR; scene.add(g); return m; };
  const inf = new THREE.Mesh(new THREE.CircleGeometry(48, 160), new THREE.MeshStandardMaterial({ color: 0x1f5a2a, roughness: .9 }));
  inf.rotation.x = -Math.PI / 2; const gi = new THREE.Group(); gi.add(inf); gi.scale.z = ZR; scene.add(gi);
  ring(48, 58, 0xa8382a, .02);
  for (let k = 0; k <= 8; k++) ring(48 + k * 1.25 - .06, 48 + k * 1.25 + .06, 0xe8e0d8, .04);
  // home straight glow (front straight, z > 0): a flat bar that lights per round
  const straight = new THREE.Mesh(new THREE.PlaneGeometry(56, 6), new THREE.MeshBasicMaterial({ color: 0x5ff6ff, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false }));
  straight.rotation.x = -Math.PI / 2; straight.position.set(0, .1, 53 * ZR); scene.add(straight);
  const runners = [];
  for (let k = 0; k < 8; k++) { const r = new THREE.Mesh(new THREE.SphereGeometry(.55, 12, 8), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0 }));
    r.position.set(-28, .6, (48.6 + k * 1.25) * ZR); scene.add(r); runners.push(r); }
  // bowl
  const bowl = new THREE.Mesh(new THREE.CylinderGeometry(118, 62, 34, 160, 1, true, Math.PI / 2 + .36, Math.PI * 2 - .72), new THREE.MeshStandardMaterial({ color: 0x3a3440, roughness: .95, side: THREE.DoubleSide }));
  bowl.position.y = 17; const gb = new THREE.Group(); gb.add(bowl);
  const wall = new THREE.Mesh(new THREE.CylinderGeometry(118.5, 118.5, 34, 160, 1, true, Math.PI / 2 + .36, Math.PI * 2 - .72), new THREE.MeshStandardMaterial({ color: 0x6a5446, roughness: .9 })); wall.position.y = 17; gb.add(wall); gb.scale.z = ZR * 1.08; scene.add(gb);
  // crowd: instanced points on the bowl surface (warm phone-light / shirt colours)
  const N = 60000, cg = new THREE.BufferGeometry(), pos = new Float32Array(N * 3), col = new Float32Array(N * 3), pal = [[1, .85, .6], [1, 1, 1], [.9, .3, .3], [.3, .6, 1], [1, .7, .2]];
  for (let i = 0; i < N; i++) { const a = Math.random() * Math.PI * 2, h = Math.random(); if (Math.cos(a) > .935) { i--; continue; }   // open east end (peristyle)
    const r = 63 + h * 54, y = .6 + h * 33.5; pos.set([Math.cos(a) * r, y, Math.sin(a) * r * ZR * 1.08], i * 3);
    const c = pal[(Math.random() * pal.length) | 0], s = .18 + Math.random() * .4; col.set([c[0] * s, c[1] * s, c[2] * s], i * 3); }
  cg.setAttribute('position', new THREE.BufferAttribute(pos, 3)); cg.setAttribute('color', new THREE.BufferAttribute(col, 3));
  const crowd = new THREE.Points(cg, new THREE.PointsMaterial({ size: .38, sizeAttenuation: true, vertexColors: true, transparent: true, opacity: .95 })); scene.add(crowd);
  // rim light ring
  const rim = new THREE.Mesh(new THREE.TorusGeometry(118, .5, 8, 200), new THREE.MeshBasicMaterial({ color: 0xffd9a0 }));
  rim.rotation.x = Math.PI / 2; const gr = new THREE.Group(); gr.add(rim); gr.scale.z = ZR * 1.08; gr.position.y = 34; scene.add(gr);
  // peristyle (east end, +x): colonnade of arches with a taller central arch and the torch
  const stone = new THREE.MeshStandardMaterial({ color: 0xc9b49a, roughness: .8 });
  const per = new THREE.Group(); per.position.set(104, 0, 0); scene.add(per);
  const nA = 13, span = 7.2;
  for (let i = 0; i <= nA; i++) { const z = (i - nA / 2) * span; const p = new THREE.Mesh(new THREE.BoxGeometry(3, 26, 2.2), stone); p.position.set(0, 13, z); per.add(p); }
  for (let i = 0; i < nA; i++) { const z = (i - nA / 2 + .5) * span; const big = i === (nA - 1) / 2;
    const ar = new THREE.Mesh(new THREE.TorusGeometry(span / 2 - 1.5, 1.4, 8, 20, Math.PI), stone); ar.rotation.y = Math.PI / 2; ar.position.set(0, big ? 26 : 19, z); per.add(ar);
    if (!big) { const fill = new THREE.Mesh(new THREE.BoxGeometry(2.2, 6, span), stone); fill.position.set(0, 26, z); per.add(fill); } }
  const top = new THREE.Mesh(new THREE.BoxGeometry(3.6, 2.4, nA * span + 3), stone); top.position.set(0, 30.4, 0); per.add(top);
  const tower = new THREE.Mesh(new THREE.BoxGeometry(5, 8, 10), stone); tower.position.set(0, 35.5, 0); per.add(tower);
  const bowlT = new THREE.Mesh(new THREE.CylinderGeometry(3.2, 1.6, 2.2, 24), new THREE.MeshStandardMaterial({ color: 0x8a6a3a, metalness: .6, roughness: .4 })); bowlT.position.set(0, 40.8, 0); per.add(bowlT);
  const flames = [];
  for (let k = 0; k < 5; k++) { const f = new THREE.Mesh(new THREE.ConeGeometry(1.8 - k * .25, 6 - k * .7, 12), new THREE.MeshBasicMaterial({ color: [0xff5a10, 0xff8a20, 0xffb030, 0xffd060, 0xfff0b0][k], transparent: true, opacity: .85, blending: THREE.AdditiveBlending, depthWrite: false }));
    f.position.set(0, 44, 0); per.add(f); flames.push(f); }
  const fl = new THREE.PointLight(0xff8a30, 900, 140, 2); fl.position.set(0, 46, 0); per.add(fl);
  // light towers
  for (const a of [.35, 1.2, 2.0, 2.8, 3.5, 4.3, 5.1, 5.9]) { const x = Math.cos(a) * 122, z = Math.sin(a) * 122 * ZR * 1.08;
    const m = new THREE.Mesh(new THREE.BoxGeometry(1, 18, 1), new THREE.MeshStandardMaterial({ color: 0x222 })); m.position.set(x, 43, z); scene.add(m);
    const l = new THREE.Mesh(new THREE.BoxGeometry(6, 3, .6), new THREE.MeshBasicMaterial({ color: 0xfff6e0 })); l.position.set(x, 53, z); l.lookAt(0, 0, 0); scene.add(l); }
  // HUD labels (camera-attached)
  const mk = (t, o) => { const s = label(THREE, t, o); s.material.opacity = 0; cam.add(s); return s; };
  const kick = mk('LOS ANGELES MEMORIAL COLISEUM', { size: 62, font: 'MONO', color: '#d8dee6', h: .15 }); kick.position.set(0, 1.62, -6);
  const yrs = mk('1932 · 1984 · 2028', { size: 120, color: '#ffffff', h: .36 }); yrs.position.set(0, 1.3, -6);
  const day = mk('DAY 1 · SAT 15 JULY 2028', { size: 110, color: '#ffffff', glow: '#ff8a30', h: .3 }); day.position.set(0, 1.6, -6);
  const ev = mk("WOMEN'S 100M · ALL 3 ROUNDS", { size: 80, font: 'MB', color: '#5ff6ff', glow: '#5ff6ff', h: .22 }); ev.position.set(0, 1.3, -6);
  const R = [['ROUND 1', 'MORNING'], ['SEMIFINAL', 'EVENING'], ['FINAL', 'SAME NIGHT']].map(([a, b], i) => {
    const s1 = mk(a, { size: 100, color: '#ffffff', h: .3 }), s2 = mk(b, { size: 56, font: 'MONO', color: '#5ff6ff', h: .15 });
    s1.position.set(-1.6 + i * 1.6, .88, -6); s2.position.set(-1.6 + i * 1.6, .62, -6); return [s1, s2]; });
  // timing (scene seconds): fly-in 0-7, day card 7-, rounds at 11, 14.5, 18
  const RT = C.RT || [13.5, 15.3, 17.2];
  if (H > W) cam.children.forEach(o => { o.scale.multiplyScalar(.5); o.position.x *= .5; o.position.y *= .82; });   // vertical (full-screen) render: shrink HUD to fit
  return { scene, camera: cam, bloom: { strength: .35, radius: .4, threshold: .9 },
    update(t) {
      t += T;
      const a = ease(t / 10);                                        // high wide orbit -> low on the home straight, looking at the peristyle
      const P0 = new THREE.Vector3(-320, 230, -150), P1 = new THREE.Vector3(-120, 110, -120), L0 = new THREE.Vector3(10, 0, 0), L1 = new THREE.Vector3(25, -22, 12);
      const P = P0.clone().lerp(P1, a); const sw = Math.sin(a * Math.PI) * 30 + (t > 10 ? (t - 10) * 1.2 : 0); P.z -= sw; cam.position.copy(P); cam.lookAt(L0.clone().lerp(L1, a));
      for (const [k, f] of flames.entries()) { f.scale.set(1 + .12 * Math.sin(t * 9 + k), 1 + .18 * Math.sin(t * 13 + k * 2), 1 + .12 * Math.cos(t * 11 + k)); f.position.y = 44 + k * .4; }
      fl.intensity = 800 + 200 * Math.sin(t * 17);
      kick.material.opacity = clamp01((t - .6) / .6) * (1 - clamp01((t - 6.6) / .5));
      yrs.material.opacity = clamp01((t - 1.4) / .6) * (1 - clamp01((t - 6.6) / .5));
      day.material.opacity = clamp01((t - 7.2) / .6); ev.material.opacity = clamp01((t - 8.0) / .6);
      let glow = 0;
      R.forEach(([s1, s2], i) => { const o = clamp01((t - RT[i]) / .4); s1.material.opacity = o * (i === RT.findLastIndex(x => t >= x) ? 1 : .55); s2.material.opacity = o; });
      const ri = RT.findLastIndex(x => t >= x);
      if (ri >= 0) { const u = (t - RT[ri]) / 2.4; glow = Math.max(0, 1 - Math.abs(u - .5) * 1.6);
        runners.forEach((r, k) => { r.material.opacity = u < 1.15 ? 1 : 0; r.position.x = -28 + 56 * ease(clamp01(u * (0.94 + .01 * ((k * 7 + ri * 3) % 6)))); }); }
      straight.material.opacity = .15 + .55 * glow;
    } };
}
