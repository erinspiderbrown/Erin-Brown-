// Lower leg + foot on a super-spike sole: calf, Achilles, ankle, toe joint (MTP), navicular.  Names + sources only (no caption echo).
import { fonts, label, ease, clamp01 } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x04050a);
  const cam = new THREE.PerspectiveCamera(32, W / H, .1, 100); scene.add(cam);
  scene.add(new THREE.AmbientLight(0x6070a0, 1.1)); const k = new THREE.DirectionalLight(0xffffff, 2.4); k.position.set(4, 6, 8); scene.add(k);
  const rim = new THREE.PointLight(0x3df2ff, 50, 30); rim.position.set(-5, 3, -4); scene.add(rim);
  const G = new THREE.Group(); scene.add(G);
  const bone = new THREE.MeshStandardMaterial({ color: 0xe8e2d0, roughness: .5, transparent: true, opacity: .95 });
  const skin = new THREE.MeshStandardMaterial({ color: 0x9fb6d8, roughness: .3, transparent: true, opacity: .12, depthWrite: false });
  // tibia / fibula
  const tib = new THREE.Mesh(new THREE.CylinderGeometry(.22, .28, 5.2, 24), bone); tib.position.set(0, 3.3, 0); G.add(tib);
  const fib = new THREE.Mesh(new THREE.CylinderGeometry(.1, .12, 5.0, 16), bone); fib.position.set(-.05, 3.3, -.42); G.add(fib);
  // calf (gastrocnemius) as a lathe
  const pts = []; for (let i = 0; i <= 20; i++) { const y = i / 20; pts.push(new THREE.Vector2(.12 + .62 * Math.pow(Math.sin(Math.PI * Math.min(1, y * 1.15)), 1.3) * (y > .85 ? 1 - (y - .85) * 3 : 1), y * 3.6)); }
  const calfM = new THREE.MeshStandardMaterial({ color: 0xc23a3a, emissive: 0xff2020, emissiveIntensity: 0, roughness: .45, transparent: true, opacity: .8 });
  const calf = new THREE.Mesh(new THREE.LatheGeometry(pts, 40), calfM); calf.scale.set(1, 1, .75); calf.position.set(-.55, 2.0, 0); G.add(calf);
  const ach = new THREE.Mesh(new THREE.CylinderGeometry(.07, .1, 1.7, 12), new THREE.MeshStandardMaterial({ color: 0xf2e6c8, roughness: .4 })); ach.position.set(-.78, 1.15, 0); ach.rotation.z = -.08; G.add(ach);
  // foot bones
  const box = (w, h, d, x, y, z, m = bone) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d, 2, 2, 2), m); b.position.set(x, y, z); G.add(b); return b; };
  box(.95, .7, .6, -.55, .4, 0);              // calcaneus
  box(.6, .45, .55, .1, .75, 0);              // talus
  const navM = new THREE.MeshStandardMaterial({ color: 0xe8e2d0, emissive: 0xff2b2b, emissiveIntensity: 0, roughness: .4 });
  const nav = new THREE.Mesh(new THREE.SphereGeometry(.26, 24, 16), navM); nav.scale.set(1, .9, 1.3); nav.position.set(.62, .62, 0); G.add(nav);
  for (let i = 0; i < 5; i++) { const z = -.36 + i * .18;
    const mt = new THREE.Mesh(new THREE.CylinderGeometry(.06, .07, 1.35, 10), bone); mt.rotation.z = Math.PI / 2 + .22; mt.position.set(1.55, .42, z); G.add(mt);
    const ph = new THREE.Mesh(new THREE.CylinderGeometry(.05, .055, .55, 10), bone); ph.rotation.z = Math.PI / 2 + .05; ph.position.set(2.5, .22, z); G.add(ph); }
  const ring = (x, y, r) => { const m = new THREE.MeshBasicMaterial({ color: 0xffe500, transparent: true, opacity: 0 }); const o = new THREE.Mesh(new THREE.TorusGeometry(r, .03, 8, 48), m); o.position.set(x, y, .45); G.add(o); return o; };
  const ankR = ring(.1, .95, .42), mtpR = ring(2.2, .3, .3);
  // leg/foot skin hull
  const hull = new THREE.Mesh(new THREE.CapsuleGeometry(.75, 4.6, 8, 24), skin); hull.position.set(-.3, 3.3, 0); G.add(hull);
  const foot = new THREE.Mesh(new THREE.CapsuleGeometry(.42, 2.6, 8, 24), skin); foot.rotation.z = Math.PI / 2; foot.position.set(1.0, .4, 0); foot.scale.set(1, 1, 1.25); G.add(foot);
  // super-spike sole: foam + carbon plate + pins
  const foam = box(3.9, .32, 1.15, 1.0, -.22, 0, new THREE.MeshStandardMaterial({ color: 0x3df2ff, emissive: 0x0a6b78, emissiveIntensity: .7, roughness: .6 }));
  const plate = box(3.7, .06, 1.05, 1.1, -.44, 0, new THREE.MeshStandardMaterial({ color: 0x22252c, metalness: .6, roughness: .3 }));
  for (const x of [1.6, 2.1, 2.6]) for (const z of [-.3, .3]) { const p = new THREE.Mesh(new THREE.ConeGeometry(.05, .18, 10), new THREE.MeshStandardMaterial({ color: 0xd8dde3, metalness: 1, roughness: .2 })); p.rotation.x = Math.PI; p.position.set(x, -.56, z); G.add(p); }
  const tag = (txt, col) => { const s = label(THREE, txt, { size: 60, color: col, h: .34 }); s.material.opacity = 0; s.material.depthTest = false; s.renderOrder = 9; scene.add(s); return s; };
  const lCalf = tag('CALF', '#ff6b6b'), lAch = tag('ACHILLES', '#ffffff'), lAnk = tag('ANKLE', '#ffe500'), lMtp = tag('TOE JOINT', '#ffe500'), lNav = tag('NAVICULAR', '#ff4040'), lSole = tag('FOAM + CARBON PLATE', '#3df2ff');
  const hud = (txt, o, y) => { const s = label(THREE, txt, o); cam.add(s); s.position.set(0, y, -6); s.material.opacity = 0; return s; };
  const h1 = hud('5 CASES', { size: 150, color: '#ff4040', glow: '#ff0000', h: .62 }, 1.35);
  const h2 = hud('NAVICULAR BONE STRESS INJURIES · CARBON-PLATE SHOES', { size: 46, font: 'MONO', color: '#ffffff', h: .19 }, .92);
  const h3 = hud('TENFORDE ET AL. · SPORTS MEDICINE · 2023 · CASE SERIES', { size: 44, font: 'MONO', color: '#9aa6b8', h: .18 }, .7);
  const v = new THREE.Vector3();
  const at = (s, o, dx, dy) => { o.getWorldPosition(v); s.position.set(v.x + dx, v.y + dy, v.z + .9); };
  return { scene, camera: cam, bloom: { strength: .45, radius: .4, threshold: .8 },
    update(t) {
      const orbit = -.55 + t * .012 + .1 * Math.sin(t * .2);
      const focus = clamp01((t - 18.5) / 1.5);            // swing down to the foot for the navicular
      cam.position.set(Math.sin(orbit) * (15 - 3.5 * focus) + .6 * focus, 3.2 - 1.6 * focus, Math.cos(orbit) * (15 - 3.5 * focus)); cam.lookAt(.6 + .3 * focus, 2.4 - .6 * focus, 0);
      const c = clamp01((t - 6.4) / .4) * (1 - clamp01((t - 18.5) / .6)); calfM.emissiveIntensity = .9 * c * (.7 + .3 * Math.sin(t * 6));
      calf.scale.x = 1 - .12 * ease((t - 15.2) / 2.5); calf.scale.z = .75 * (1 - .12 * ease((t - 15.2) / 2.5));
      const j = clamp01((t - 9.6) / .4) * (1 - clamp01((t - 18.5) / .6)); ankR.material.opacity = mtpR.material.opacity = j; ankR.rotation.z = mtpR.rotation.z = t;
      const n = clamp01((t - 19.4) / .4); navM.emissiveIntensity = 1.6 * n * (.6 + .4 * Math.sin(t * 7)); nav.scale.set(1 + .25 * n, .9 + .25 * n, 1.3 + .25 * n);
      at(lCalf, calf, -1.1, 1.8); lCalf.material.opacity = c; at(lAch, ach, -1.1, 0); lAch.material.opacity = c;
      at(lAnk, ankR, -.2, .75); at(lMtp, mtpR, .4, .7); lAnk.material.opacity = lMtp.material.opacity = j;
      at(lNav, nav, 0, .75); lNav.material.opacity = n; at(lSole, foam, 0, -.75); lSole.material.opacity = clamp01((t - 1) / .5) * (1 - n);
      h1.material.opacity = clamp01((t - 19.4) / .4); h2.material.opacity = clamp01((t - 20.0) / .4); h3.material.opacity = clamp01((t - 24.6) / .4);
    } };
}
