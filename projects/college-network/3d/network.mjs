// Glowing network globe: people-nodes light up and connect (go to college to NETWORK)
export default async function (THREE, { W, H }) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x02040a); scene.fog = new THREE.FogExp2(0x02040a, 0.035);
  const cam = new THREE.PerspectiveCamera(40, W / H, 0.1, 200);
  const g = new THREE.Group(); scene.add(g);
  // dot sphere
  const N = 2200, pos = new Float32Array(N * 3), R = 6;
  for (let i = 0; i < N; i++) { const y = 1 - (i / (N - 1)) * 2, r = Math.sqrt(1 - y * y), th = Math.PI * (3 - Math.sqrt(5)) * i;
    pos.set([Math.cos(th) * r * R, y * R, Math.sin(th) * r * R], i * 3); }
  const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  g.add(new THREE.Points(pg, new THREE.PointsMaterial({ color: 0x3d8bff, size: 0.08, transparent: true, opacity: .85 })));
  // inner core
  g.add(new THREE.Mesh(new THREE.SphereGeometry(R * .97, 64, 64), new THREE.MeshBasicMaterial({ color: 0x030a18 })));
  // nodes
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const nodes = []; const nodeMat = () => new THREE.MeshBasicMaterial({ color: 0x9ff3ff, transparent: true, opacity: 0 });
  for (let i = 0; i < 46; i++) { const u = rnd() * 2 - 1, a = rnd() * Math.PI * 2, r = Math.sqrt(1 - u * u);
    const p = new THREE.Vector3(Math.cos(a) * r, u, Math.sin(a) * r).multiplyScalar(R * 1.01);
    const m = new THREE.Mesh(new THREE.SphereGeometry(.09, 16, 16), nodeMat()); m.position.copy(p); g.add(m);
    const halo = new THREE.Mesh(new THREE.RingGeometry(.14, .2, 32), new THREE.MeshBasicMaterial({ color: 0x3df2ff, transparent: true, opacity: 0, side: 2 }));
    halo.position.copy(p); halo.lookAt(p.clone().multiplyScalar(2)); g.add(halo);
    nodes.push({ p, m, halo, t0: .2 + rnd() * 3.2 }); }
  // arcs between nearby nodes
  const arcs = [];
  for (let i = 0; i < nodes.length; i++) { const d = nodes.map((n, j) => [n.p.distanceTo(nodes[i].p), j]).sort((a, b) => a[0] - b[0]);
    for (const [dist, j] of d.slice(1, 3)) { if (j < i) continue;
      const a = nodes[i].p, b = nodes[j].p, mid = a.clone().add(b).multiplyScalar(.5); mid.setLength(R * (1.08 + dist * .05));
      const c = new THREE.QuadraticBezierCurve3(a, mid, b); const pts = c.getPoints(60);
      const geo = new THREE.BufferGeometry().setFromPoints(pts); geo.setDrawRange(0, 0);
      const ln = new THREE.Line(geo, new THREE.LineBasicMaterial({ color: 0x7ff6ff, transparent: true, opacity: .9 })); g.add(ln);
      arcs.push({ geo, t0: Math.max(nodes[i].t0, nodes[j].t0) + .15 }); } }
  // stars
  const S = 1500, sp = new Float32Array(S * 3); for (let i = 0; i < S * 3; i++) sp[i] = (rnd() - .5) * 120;
  const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(sp, 3));
  scene.add(new THREE.Points(sg, new THREE.PointsMaterial({ color: 0xffffff, size: .06, transparent: true, opacity: .5 })));
  const ease = x => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);
  return { scene, camera: cam, bloom: { strength: 1.1, radius: .7, threshold: .15 },
    update(t) {
      const z = 40 - 12 * ease(t / 6); cam.position.set(Math.sin(t * .08) * 3, 2.2 - t * .15, z); cam.lookAt(0, 0, 0);
      g.rotation.y = t * .16; g.rotation.x = .25;
      for (const n of nodes) { const k = ease((t - n.t0) / .4); n.m.material.opacity = k; n.halo.material.opacity = k * .7 * (1 - ((t - n.t0) % 1.2) / 1.2);
        n.halo.scale.setScalar(1 + ((t - n.t0) % 1.2) * 1.5); }
      for (const a of arcs) a.geo.setDrawRange(0, Math.floor(61 * ease((t - a.t0) / .8)));
    } };
}
