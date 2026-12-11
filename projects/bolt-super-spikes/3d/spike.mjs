// Exploded side view: a 2009-style sprint spike (thin plate + pins) vs a super spike (foam + carbon plate + pins)
import { fonts, label, ease, clamp01 } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x05070c);
  const cam = new THREE.PerspectiveCamera(30, W / H, .1, 100); cam.position.set(0, 1.0, 25); cam.lookAt(0, .6, 0);
  scene.add(new THREE.AmbientLight(0x8090a0, 1.2));
  const key = new THREE.DirectionalLight(0xffffff, 3); key.position.set(4, 8, 6); scene.add(key);
  const rim = new THREE.PointLight(0x3df2ff, 60, 30); rim.position.set(-6, 3, -4); scene.add(rim);
  // sole outline (side profile is faked as a top-down footprint, tilted toward camera)
  const sole = () => { const s = new THREE.Shape(); s.moveTo(-2.3, 0); s.bezierCurveTo(-2.4, .75, -1.6, .95, -.6, .8); s.bezierCurveTo(.6, .7, 1.6, .95, 2.25, .55);
    s.bezierCurveTo(2.6, .2, 2.6, -.35, 2.1, -.55); s.bezierCurveTo(1.2, -.8, .2, -.55, -.6, -.6); s.bezierCurveTo(-1.6, -.7, -2.4, -.6, -2.3, 0); return s; };
  const slab = (th, mat) => { const g = new THREE.ExtrudeGeometry(sole(), { depth: th, bevelEnabled: true, bevelSize: .03, bevelThickness: .03, bevelSegments: 2, curveSegments: 40 });
    g.rotateX(-Math.PI / 2); return new THREE.Mesh(g, mat); };
  // carbon weave texture
  const cv = document.createElement('canvas'); cv.width = cv.height = 256; const c = cv.getContext('2d');
  for (let y = 0; y < 16; y++) for (let x = 0; x < 16; x++) { c.fillStyle = (x + y) % 2 ? '#1b1d22' : '#2c3038'; c.fillRect(x * 16, y * 16, 16, 16); }
  const ctex = new THREE.CanvasTexture(cv); ctex.wrapS = ctex.wrapT = THREE.RepeatWrapping; ctex.repeat.set(3, 3);
  const M = {
    upper: new THREE.MeshStandardMaterial({ color: 0xe9edf2, roughness: .55, transparent: true, opacity: .9 }),
    plate: new THREE.MeshStandardMaterial({ color: 0x9aa3ad, roughness: .4, metalness: .2 }),
    carbon: new THREE.MeshStandardMaterial({ map: ctex, roughness: .25, metalness: .6 }),
    foam: new THREE.MeshStandardMaterial({ color: 0x3df2ff, emissive: 0x0a6b78, emissiveIntensity: .8, roughness: .7 }),
    pin: new THREE.MeshStandardMaterial({ color: 0xd8dde3, metalness: 1, roughness: .2 })
  };
  const pins = () => { const g = new THREE.Group(); for (const [x, z] of [[1.9, 0], [1.4, .45], [1.4, -.4], [.8, .5], [.8, -.35], [.2, .45], [.2, -.3]]) {
    const p = new THREE.Mesh(new THREE.ConeGeometry(.07, .28, 16), M.pin); p.rotation.x = Math.PI; p.position.set(x, -.14, z); g.add(p); } return g; };
  function shoe(layers) {   // layers bottom->top: [mesh, explodeY]
    const g = new THREE.Group(); let y = 0; const parts = [];
    for (const [m, th, ex] of layers) { m.position.y = y; y += th + .02; g.add(m); parts.push({ m, y0: m.position.y, ex }); }
    return { g, parts };
  }
  const L = shoe([[ (() => { const p = new THREE.Group(); p.add(slab(.1, M.plate)); p.add(pins()); return p; })(), .1, 0 ],
                  [ slab(.08, M.carbon), .08, .9 ], [ slab(.7, M.upper), .7, 1.9 ]]);
  const R = shoe([[ (() => { const p = new THREE.Group(); p.add(slab(.1, M.plate)); p.add(pins()); return p; })(), .1, 0 ],
                  [ slab(.12, M.carbon), .12, .9 ], [ slab(.42, M.foam), .42, 1.9 ], [ slab(.7, M.upper), .7, 3.1 ]]);
  L.g.position.set(-3.3, -1.0, 0); R.g.position.set(3.3, -1.6, 0); L.g.scale.setScalar(1.15); R.g.scale.setScalar(1.15);
  scene.add(L.g, R.g);
  const t1 = label(THREE, 'BOLT 2009', { size: 110, color: '#d9dde2', h: .75 }); t1.position.set(-3.3, 5.2, 0); scene.add(t1);
  const t2 = label(THREE, 'TODAY', { size: 110, color: '#3df2ff', glow: '#3df2ff', h: .75 }); t2.position.set(3.3, 5.2, 0); scene.add(t2);
  const s1 = label(THREE, 'THIN CARBON PLATE + PINS', { size: 54, font: 'MONO', color: '#c8d0d8', h: .36 }); s1.position.set(-3.3, 4.4, 0); scene.add(s1);
  const s2 = label(THREE, 'SUPER FOAM + PLATE + PINS', { size: 54, font: 'MONO', color: '#c8d0d8', h: .36 }); s2.position.set(3.3, 4.4, 0); scene.add(s2);
  const tags = [['UPPER', 3], ['SUPER FOAM', 2], ['CARBON PLATE', 1], ['PIN PLATE', 0]].map(([txt, i]) => {
    const s = label(THREE, txt, { size: 50, font: 'MONO', color: (txt === 'SUPER FOAM' || txt === 'UPPER') ? '#05070c' : '#ffffff', glow: (txt === 'SUPER FOAM' || txt === 'UPPER') ? null : '#000000', h: .34 }); s.material.opacity = 0; s.material.depthTest = false; s.renderOrder = 10; scene.add(s); return [s, i]; });
  return { scene, camera: cam, bloom: { strength: .35, radius: .4, threshold: .9 },
    update(t) {
      const spin = -.18 + .12 * Math.sin(t * .5);
      for (const S of [L, R]) { S.g.rotation.set(.75, spin, 0); }
      const e = ease((t - 1.4) / 1.6);
      for (const S of [L, R]) for (const p of S.parts) p.m.position.y = p.y0 + p.ex * e * .85;
      for (const [s, i] of tags) { const p = R.parts[i]; const v = new THREE.Vector3(); p.m.getWorldPosition(v);
        s.position.set(v.x + .2, v.y + .35, v.z + 1.6); s.material.opacity = clamp01((t - 2.6 - (3 - i) * .2) / .4);  }
      for (const s of [t1, t2, s1, s2]) s.material.opacity = clamp01(t / .6);
      cam.position.x = Math.sin(t * .3) * .5;
    } };
}
