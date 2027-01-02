// Night stadium, blue track (the Berlin Olympiastadion track is blue), broadcast-style camera moves.
// Real geometry: 8 lanes x 1.22 m, inner radius 36.5 m, straights 84.39 m, 200 m stagger in lane 5, 100 m start on the straight extension.
// The pace line runs at Bolt's real 19.19 splits (5.60 / 9.92 / 14.44 / 19.19, IAAF biomechanics report).
// Times on screen are only on the stadium's own big screen and wind gauge. No runner model.
// SHOT env picks the camera move (see SHOTS below).
const C = 42.195, LS = 84.39, R0 = 36.5, LW = 1.22, NL = 8, ROUT = R0 + NL * LW;
const SPL = [[0, 0], [50, 5.60], [100, 9.92], [150, 14.44], [200, 19.19]];
export const dist = t => { for (let i = 1; i < SPL.length; i++) if (t <= SPL[i][1]) { const [d0, t0] = SPL[i - 1], [d1, t1] = SPL[i]; return d0 + (d1 - d0) * (t - t0) / (t1 - t0); } return 200; };
const rLane = l => R0 + (l - 1) * LW + (l === 1 ? .3 : .2);
// point on the oval at radius r, param p in [0,4): 0-1 home straight (+x, z=+r), 1-2 right bend, 2-3 back straight, 3-4 left bend
function ov(r, p) {
  const k = Math.floor(p) % 4, f = p - Math.floor(p);
  if (k === 0) return [-C + f * LS, r];
  if (k === 1) { const a = f * Math.PI; return [C + r * Math.sin(a), r * Math.cos(a)]; }
  if (k === 2) return [C - f * LS, -r];
  const a = f * Math.PI; return [-C - r * Math.sin(a), -r * Math.cos(a)];
}
// 200 m in lane L: s metres from the start -> [x, z] on the running line
function run200(s, L = 5) {
  const r = rLane(L), b = 200 - LS;
  if (s < b) { const ph = (b - s) / r; return [-C - r * Math.sin(ph), r * Math.cos(ph)]; }
  return [-C + (s - b), r];
}
function rng(seed) { let s = seed >>> 0; return () => ((s = Math.imul(s ^ (s >>> 15), 2246822519) + 0x9e3779b9 >>> 0) / 4294967296); }
function canvasTex(THREE, w, h, draw, { rep = [1, 1], srgb = true } = {}) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); draw(x, w, h);
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); t.anisotropy = 8; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t;
}
function noise(x, w, h, base, amp, seed, grain = 1) {
  const R = rng(seed), d = x.getImageData(0, 0, w, h), a = d.data;
  for (let i = 0; i < a.length; i += 4) { const n = (R() - .5) * amp * grain; a[i] = base[0] + n; a[i + 1] = base[1] + n; a[i + 2] = base[2] + n * 1.1; a[i + 3] = 255; }
  x.putImageData(d, 0, 0);
}
// quad strip between radii r0..r1 along the whole oval (or a param range), y0/y1 heights, u in metres
function strip(THREE, r0, r1, y0, y1, { p0 = 0, p1 = 4, n = 480 } = {}) {
  const pos = [], uv = [], idx = []; let u = 0, prev = null; const rm = (r0 + r1) / 2;
  for (let i = 0; i <= n; i++) {
    const p = p0 + (p1 - p0) * i / n, a = ov(r0, p), b = ov(r1, p), m = ov(rm, p);
    if (prev) u += Math.hypot(m[0] - prev[0], m[1] - prev[1]); prev = m;
    pos.push(a[0], y0, a[1], b[0], y1, b[1]); uv.push(u, 0, u, Math.hypot(r1 - r0, y1 - y0));
    if (i) { const j = 2 * i; idx.push(j - 2, j - 1, j, j - 1, j + 1, j); }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
  return g;
}
function rect(THREE, x0, x1, z0, z1, y = 0) { const g = new THREE.PlaneGeometry(x1 - x0, z1 - z0); g.rotateX(-Math.PI / 2); g.translate((x0 + x1) / 2, y, (z0 + z1) / 2);
  const uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * (x1 - x0), uv.getY(i) * (z1 - z0)); return g; }
export default async function (THREE, ctx) {
  const { W, H, renderer } = ctx; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.toneMappingExposure = 1.05;
  const scene = new THREE.Scene(); scene.fog = new THREE.FogExp2(0x0b1322, .0042);
  // sky: deep night with warm light-pollution glow at the horizon
  const sky = new THREE.Mesh(new THREE.SphereGeometry(900, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: {}, vertexShader: 'varying vec3 v; void main(){ v=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: 'varying vec3 v; void main(){ float h=clamp(v.y,0.,1.); vec3 top=vec3(.004,.006,.014), mid=vec3(.025,.035,.06), hor=vec3(.11,.09,.085); vec3 c=mix(hor,mid,smoothstep(0.,.12,h)); c=mix(c,top,smoothstep(.12,.55,h)); gl_FragColor=vec4(c,1.); }' }));
  scene.add(sky);
  scene.add(new THREE.HemisphereLight(0x9fb4d8, 0x1a1d22, .55));
  const key = new THREE.DirectionalLight(0xfff3e2, 2.6); key.position.set(-30, 90, 70); key.castShadow = true; key.shadow.mapSize.set(2048, 2048);
  Object.assign(key.shadow.camera, { left: -80, right: 80, top: 60, bottom: -60, near: 10, far: 250 }); key.shadow.bias = -.0004; key.shadow.radius = 3; scene.add(key);
  const fill = new THREE.DirectionalLight(0xdfe8ff, 1.1); fill.position.set(40, 70, -80); scene.add(fill);
  // ---- track surface (blue polyurethane, granules) ----
  const tart = canvasTex(THREE, 512, 512, (x, w, h) => noise(x, w, h, [38, 84, 158], 46, 11), { rep: [.9, .9] });
  const tartB = canvasTex(THREE, 512, 512, (x, w, h) => noise(x, w, h, [128, 128, 128], 160, 12), { rep: [.9, .9], srgb: false });
  const trackM = new THREE.MeshStandardMaterial({ map: tart, bumpMap: tartB, bumpScale: .9, roughness: .86, metalness: 0 });
  const add = (g, m, sh = true) => { const o = new THREE.Mesh(g, m); o.receiveShadow = sh; scene.add(o); return o; };
  add(strip(THREE, R0 - .05, ROUT + 2.2, 0, 0, { n: 900 }), trackM);
  add(rect(THREE, -C - 20, -C, ROUT - NL * LW, ROUT + 2.2, 0.0005), trackM);              // home-straight extension to the 100 m start
  add(rect(THREE, C, C + 18, ROUT - NL * LW, ROUT + 2.2, 0.0005), trackM);               // run-out past the finish
  add(strip(THREE, ROUT + 2.2, ROUT + 9, 0, 0, { n: 600 }), new THREE.MeshStandardMaterial({ color: 0x24457e, roughness: .9, map: tart }));   // apron
  // infield grass with mowing stripes
  const grass = canvasTex(THREE, 1024, 1024, (x, w, h) => { noise(x, w, h, [44, 96, 46], 30, 5); for (let i = 0; i < 8; i++) { x.fillStyle = i % 2 ? 'rgba(255,255,255,.055)' : 'rgba(0,0,0,.05)'; x.fillRect(i * w / 8, 0, w / 8, h); } }, { rep: [1 / 10, 1 / 80] });
  const gs = new THREE.Shape(); for (let i = 0; i <= 400; i++) { const [a, b] = ov(R0 - .05, i / 100); i ? gs.lineTo(a, b) : gs.moveTo(a, b); }
  const gg = new THREE.ShapeGeometry(gs, 1); gg.rotateX(-Math.PI / 2); const gpos = gg.attributes.position, guv = gg.attributes.uv; for (let i = 0; i < gpos.count; i++) guv.setXY(i, gpos.getX(i), gpos.getZ(i));
  add(gg, new THREE.MeshStandardMaterial({ map: grass, roughness: .95 }));
  // kerb (raised aluminium rail on the inside edge)
  const kerb = new THREE.Mesh(strip(THREE, R0 - .05, R0 + 0.0, .05, .05, { n: 600 }), new THREE.MeshStandardMaterial({ color: 0xd8dde2, roughness: .35, metalness: .7 })); scene.add(kerb);
  const kerbSide = new THREE.Mesh(strip(THREE, R0 + 0.0, R0 + 0.0, 0, .05, { n: 600 }), new THREE.MeshStandardMaterial({ color: 0xbfc5cb, roughness: .35, metalness: .7, side: THREE.DoubleSide })); scene.add(kerbSide);
  // lane lines (5 cm white) + straight-extension lines
  const lineM = new THREE.MeshStandardMaterial({ color: 0xf2f2ee, roughness: .7 });
  for (let k = 1; k <= NL; k++) { const r = R0 + k * LW; add(strip(THREE, r - .025, r + .025, .003, .003, { n: 900 }), lineM);
    add(rect(THREE, -C - 20, -C, r - .025, r + .025, .003), lineM); add(rect(THREE, C, C + 18, r - .025, r + .025, .003), lineM); }
  add(rect(THREE, -C - 20, -C, R0 + .0, R0 + .05, .003), lineM);
  const across = (x, w = .05, col = lineM) => add(rect(THREE, x - w / 2, x + w / 2, R0, ROUT, .004), col);
  across(C); across(-C - 100 + LS + 0 + 0);                                  // finish line and the 100 m start (100 m before the finish)
  // 200 m staggered starts: a line across each lane at its start point
  const sts = [];
  for (let L = 1; L <= NL; L++) { const r = rLane(L), ph = (200 - LS) / r; const a = [-C - (R0 + (L - 1) * LW) * Math.sin(ph), (R0 + (L - 1) * LW) * Math.cos(ph)], b = [-C - (R0 + L * LW) * Math.sin(ph), (R0 + L * LW) * Math.cos(ph)];
    const g = new THREE.PlaneGeometry(Math.hypot(b[0] - a[0], b[1] - a[1]), .05); g.rotateX(-Math.PI / 2); g.rotateY(-Math.atan2(b[1] - a[1], b[0] - a[0])); g.translate((a[0] + b[0]) / 2, .004, (a[1] + b[1]) / 2); add(g, lineM); sts.push({ L, ph, r }); }
  // lane numbers at the finish and 100 start (painted)
  const numTex = n => canvasTex(THREE, 256, 256, (x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = '#f4f4f0'; x.font = 'bold 230px Arial'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(String(n), w / 2, h / 2 + 10); });
  for (let L = 1; L <= NL; L++) for (const [xx, rot] of [[C + 2.2, Math.PI / 2], [-C - 100 + LS - 1.4, Math.PI / 2]]) {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(.95, .95), new THREE.MeshStandardMaterial({ map: numTex(L), transparent: true, roughness: .7, depthWrite: false }));
    m.rotation.set(-Math.PI / 2, 0, rot); m.position.set(xx, .005, R0 + (L - .5) * LW); m.receiveShadow = true; scene.add(m); }
  // ---- stands: stepped bowl + crowd ----
  const concrete = new THREE.MeshStandardMaterial({ color: 0x5d6168, roughness: .95 }), seat = new THREE.MeshStandardMaterial({ color: 0x2e4f86, roughness: .8 });
  const wallM = new THREE.MeshStandardMaterial({ color: 0x18305c, roughness: .6 });
  add(strip(THREE, ROUT + 9, ROUT + 9, 0, 1.4, { n: 600 }), wallM);
  const S0 = ROUT + 11, ROWS = 34, DEP = .85, RISE = .45, Y0 = 1.6;
  for (let i = 0; i < ROWS; i++) { const r = S0 + i * DEP, y = Y0 + i * RISE; add(strip(THREE, r, r + DEP, y, y, { n: 480 }), i % 2 ? seat : concrete); add(strip(THREE, r, r, y - RISE, y, { n: 480 }), concrete); }
  add(strip(THREE, ROUT + 9, S0, Y0 - RISE, Y0 - RISE, { n: 480 }), concrete);
  const R = rng(7), seats = []; for (let i = 0; i < ROWS; i++) { const r = S0 + i * DEP + .45, y = Y0 + i * RISE; const per = 2 * LS + 2 * Math.PI * r, n = Math.floor(per / .55);
    for (let j = 0; j < n; j++) { if (R() < .12) continue; const p = (j + R() * .3) / n * 4; const [x, z] = ov(r, p); seats.push([x, y, z]); } }
  const body = new THREE.InstancedMesh(new THREE.BoxGeometry(.44, .62, .3), new THREE.MeshStandardMaterial({ roughness: .9 }), seats.length);
  const head = new THREE.InstancedMesh(new THREE.SphereGeometry(.11, 8, 6), new THREE.MeshStandardMaterial({ roughness: .8 }), seats.length);
  const cols = [0xf2f2f2, 0x1a1a1a, 0xd42a2a, 0xf0c419, 0x2a62c9, 0x2f8f3d, 0x7c7c7c, 0xe8692a, 0x8f1f5a, 0x3a3f55, 0xffe35a, 0x27a05a], skins = [0xf1c8a8, 0xd9a47e, 0xa86a45, 0x6b3f26, 0xe8b894, 0x3e2414];
  const mtx = new THREE.Matrix4(), col = new THREE.Color();
  seats.forEach(([x, y, z], i) => { const s = .9 + R() * .22; mtx.makeScale(1, s, 1); mtx.setPosition(x, y + .31 * s, z); body.setMatrixAt(i, mtx);
    body.setColorAt(i, col.setHex(cols[Math.floor(R() * cols.length)]).lerp(new THREE.Color(0x3a3d44), .45).multiplyScalar(.35 + R() * .25)); mtx.makeTranslation(x + (R() - .5) * .05, y + .7 * s + .06, z); head.setMatrixAt(i, mtx); head.setColorAt(i, col.setHex(skins[Math.floor(R() * skins.length)]).multiplyScalar(.5)); });
  scene.add(body, head);
  const NF = 260, flash = new THREE.InstancedMesh(new THREE.SphereGeometry(.09, 6, 4), new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false }), NF); const fs = [];
  for (let i = 0; i < NF; i++) fs.push(seats[Math.floor(R() * seats.length)].concat([R() * 20, .05 + R() * .06])); scene.add(flash);
  function flashes(t) { fs.forEach(([x, y, z, t0, d], i) => { const on = ((t + t0) % 1.7) < d; mtx.makeScale(on ? 1 : .0001, on ? 1 : .0001, on ? 1 : .0001); mtx.setPosition(x, y + .9, z); flash.setMatrixAt(i, mtx); }); flash.instanceMatrix.needsUpdate = true; }
  // roof ring with floodlights along its inner edge
  const RT = S0 + ROWS * DEP, YT = Y0 + ROWS * RISE;
  add(strip(THREE, RT, RT, YT, YT + 7, { n: 300 }), concrete);
  const roof = add(strip(THREE, RT - 22, RT + 2, YT + 9.5, YT + 9.5, { n: 300 }), new THREE.MeshStandardMaterial({ color: 0x20252e, roughness: .7, side: THREE.DoubleSide }));
  const lampM = new THREE.MeshBasicMaterial({ color: new THREE.Color(0xfff6e6).multiplyScalar(4), toneMapped: false }), lamps = new THREE.InstancedMesh(new THREE.BoxGeometry(.7, .32, .4), lampM, 220);
  for (let i = 0; i < 220; i++) { const [x, z] = ov(RT - 21.5, i / 55); mtx.makeTranslation(x, YT + 9.1, z); lamps.setMatrixAt(i, mtx); } scene.add(lamps);
  // ---- big screen at the west end (behind the 200 start) ----
  const scr = document.createElement('canvas'); scr.width = 1600; scr.height = 900; const sx = scr.getContext('2d'); const scrT = new THREE.CanvasTexture(scr); scrT.colorSpace = THREE.SRGBColorSpace;
  const screen = new THREE.Mesh(new THREE.PlaneGeometry(24, 13.5), new THREE.MeshBasicMaterial({ map: scrT, toneMapped: false })); screen.position.set(-C - RT + 3, YT + 2, 0); screen.rotation.y = Math.PI / 2; scene.add(screen);
  const frame = new THREE.Mesh(new THREE.BoxGeometry(.6, 14.6, 25.2), new THREE.MeshStandardMaterial({ color: 0x111317, roughness: .6 })); frame.position.set(screen.position.x - .35, screen.position.y, 0); scene.add(frame);
  let scrKey = '';
  function drawScreen(lines) {            // lines: [[text, size, color], ...] , the stadium board look (plain, centred, LED)
    const key = JSON.stringify(lines); if (key === scrKey) return; scrKey = key;
    sx.fillStyle = '#06080c'; sx.fillRect(0, 0, 1600, 900); sx.textAlign = 'center'; sx.textBaseline = 'middle';
    const tot = lines.reduce((a, l) => a + l[1] * 1.15, 0); let y = 450 - tot / 2;
    for (const [t, s, c] of lines) { sx.font = `900 ${s}px Inter, Arial`; sx.fillStyle = c || '#ffffff'; sx.fillText(t, 800, y + s * .575); y += s * 1.15; }
    const d = sx.getImageData(0, 0, 1600, 900), a = d.data; for (let yy = 0; yy < 900; yy++) if (yy % 4 === 3) for (let xx = 0; xx < 1600; xx++) { const i = (yy * 1600 + xx) * 4; a[i] *= .55; a[i + 1] *= .55; a[i + 2] *= .55; }
    sx.putImageData(d, 0, 0); scrT.needsUpdate = true;
  }
  drawScreen([['', 100]]);
  // ---- wind gauge beside the home straight ----
  const wg = document.createElement('canvas'); wg.width = 512; wg.height = 200; const wx = wg.getContext('2d'); const wgT = new THREE.CanvasTexture(wg); wgT.colorSpace = THREE.SRGBColorSpace;
  const wgBox = new THREE.Group(); const pole = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, 1.2), new THREE.MeshStandardMaterial({ color: 0xcccccc, metalness: .6, roughness: .4 })); pole.position.y = .6;
  const box = new THREE.Mesh(new THREE.BoxGeometry(.7, .32, .12), new THREE.MeshStandardMaterial({ color: 0x15171b })); box.position.y = 1.35;
  const face = new THREE.Mesh(new THREE.PlaneGeometry(.62, .24), new THREE.MeshBasicMaterial({ map: wgT, toneMapped: false })); face.position.set(0, 1.35, .065);
  wgBox.add(pole, box, face); wgBox.position.set(-C + 20, 0, ROUT + 1.2); wgBox.rotation.y = Math.PI; scene.add(wgBox); wgBox.traverse(o => o.castShadow = true);
  function drawWind(t) {                  // amber seven-segment LED, unlit segments faintly visible, like a real trackside gauge
    const SEG = { '0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abcdfg', '-': 'g' };
    wx.fillStyle = '#070605'; wx.fillRect(0, 0, 512, 200);
    const dw = 74, dh = 136, th = 14, y0 = 32; let x = 44;
    const seg = (c, on, ox) => { const P = { a: [ox + th, y0, dw - 2 * th, th], d: [ox + th, y0 + dh - th, dw - 2 * th, th], g: [ox + th, y0 + dh / 2 - th / 2, dw - 2 * th, th],
        f: [ox, y0 + th, th, dh / 2 - 1.5 * th], b: [ox + dw - th, y0 + th, th, dh / 2 - 1.5 * th], e: [ox, y0 + dh / 2 + th / 2, th, dh / 2 - 1.5 * th], c: [ox + dw - th, y0 + dh / 2 + th / 2, th, dh / 2 - 1.5 * th] }[c];
      wx.fillStyle = on ? '#ffa526' : '#2a1a0b'; if (on) { wx.shadowColor = 'rgba(255,150,40,.8)'; wx.shadowBlur = 10; } else wx.shadowBlur = 0; wx.beginPath(); wx.roundRect(P[0], P[1], P[2], P[3], 4); wx.fill(); };
    for (const ch of t.padStart(4, ' ')) { if (ch === '.') { wx.shadowBlur = 10; wx.fillStyle = '#ffa526'; wx.beginPath(); wx.arc(x - 12, y0 + dh - 7, 8, 0, 7); wx.fill(); continue; }
      for (const c of 'abcdefg') seg(c, (SEG[ch] || '').includes(c), x); x += dw + 26; }
    wx.shadowBlur = 0; wgT.needsUpdate = true; }
  drawWind('-0.3');
  // ---- starting blocks ----
  function blocks(x, z, rotY) { const g = new THREE.Group(); const rail = new THREE.Mesh(new THREE.BoxGeometry(.8, .035, .07), new THREE.MeshStandardMaterial({ color: 0xb8bec6, metalness: .8, roughness: .3 }));
    rail.position.y = .03; g.add(rail); const steel = new THREE.MeshStandardMaterial({ color: 0x9aa1a9, metalness: .85, roughness: .35 }), rub = new THREE.MeshStandardMaterial({ color: 0x1c1c1e, roughness: .9 });
    for (const [dx, dz] of [[-.16, -.07], [.16, .07]]) { const pl = new THREE.Group(); const plate = new THREE.Mesh(new THREE.BoxGeometry(.03, .19, .12), steel); const pad = new THREE.Mesh(new THREE.BoxGeometry(.012, .17, .11), rub); pad.position.x = -.02; pl.add(plate, pad);
      pl.rotation.z = -.78; pl.position.set(dx, .08, dz); g.add(pl); const brace = new THREE.Mesh(new THREE.BoxGeometry(.11, .02, .03), steel); brace.position.set(dx + .06, .04, dz); brace.rotation.z = .5; g.add(brace); }
    g.position.set(x, 0, z); g.rotation.y = rotY; g.traverse(o => { o.castShadow = true; o.receiveShadow = true; }); scene.add(g); return g; }
  for (const { L, ph } of sts) { const r = R0 + (L - .5) * LW; blocks(-C - r * Math.sin(ph) - .0, r * Math.cos(ph), ph + Math.PI); }
  for (let L = 1; L <= NL; L++) blocks(-C - 100 + LS - .45, R0 + (L - .5) * LW, 0);
  // ---- pace line (broadcast "record line") across lane 5 ----
  const paceM = new THREE.MeshBasicMaterial({ color: 0xf2efe6, transparent: true, opacity: .95, toneMapped: false });
  const pace = new THREE.Mesh(new THREE.PlaneGeometry(.1, LW * .96), paceM); pace.rotation.x = -Math.PI / 2; pace.position.y = .012; scene.add(pace);
  const glow = new THREE.Mesh(new THREE.PlaneGeometry(.7, LW * 1.2), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: .08, toneMapped: false, depthWrite: false })); glow.rotation.x = -Math.PI / 2; glow.position.y = .011; scene.add(glow);
  const trailPts = []; const trail = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: .12, toneMapped: false, depthWrite: false })); scene.add(trail);
  function setPace(s, show = true, trailOn = false) {
    pace.visible = glow.visible = show; if (!show) { trail.visible = false; return; }
    const [x, z] = run200(s), [x2, z2] = run200(Math.min(200, s + .05)); const ang = Math.atan2(z2 - z, x2 - x);
    for (const m of [pace, glow]) { m.position.x = x; m.position.z = z; m.rotation.z = -ang; }
    trail.visible = trailOn; if (trailOn) { const pos = [], n = 80, s0 = Math.max(0, s - 14); const r = rLane(5);
      for (let i = 0; i <= n; i++) { const ss = s0 + (s - s0) * i / n, [a, b] = run200(ss), [a2, b2] = run200(Math.min(200, ss + .05)); const an = Math.atan2(b2 - b, a2 - a), nx = -Math.sin(an), nz = Math.cos(an), w = .04 + .5 * (i / n);
        pos.push(a - nx * w, .011, b - nz * w, a + nx * w, .011, b + nz * w); }
      const idx = []; for (let i = 0; i < n; i++) { const j = 2 * i; idx.push(j, j + 1, j + 2, j + 1, j + 3, j + 2); }
      trail.geometry.dispose(); trail.geometry = new THREE.BufferGeometry(); trail.geometry.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); trail.geometry.setIndex(idx); }
  }
  // ---- camera ----
  const cam = new THREE.PerspectiveCamera(38, W / H, .05, 2000); scene.add(cam);
  const V = (a, b, c) => new THREE.Vector3(a, b, c), lerp = (a, b, f) => a + (b - a) * f, sm = f => f * f * (3 - 2 * f), cl = f => Math.min(1, Math.max(0, f));
  const dof = { focus: 20, aperture: .0002, maxblur: .006 };
  // each shot: dur, (t) -> {pos, look, fov?, race (race clock s), trail, screen, focus}
  const SHOTS = {
    // low rail-cam on the bend: pace line out of the blocks to the 100 mark (race 0 -> 9.92 at real speed)
    curve: { dur: 10.2, f: (t, RR) => { const rt = RR ?? cl(t / 9.92) * 9.92, s = dist(rt), [x, z] = run200(Math.max(0, s - 5)), [xo, zo] = run200(s + 2.5);
      const r = rLane(5), a = Math.atan2(z, -(x + C)), k = (r + 2.4) / r, cp = s < 115 ? [-C + (x + C) * k, z * k] : [x, z + 2.4];
      return { pos: V(cp[0], .55, cp[1]), look: V(xo, .05, zo), race: rt, fov: 44, focus: 7.5, ap: .006 }; } },
    lanes: { dur: 5, f: t => ({ pos: V(C + 3.4, .42, R0 + 1.0 + t * .9), look: V(C + 1.6, 0, R0 + 1.6 + t * .9), race: -1, fov: 40, focus: 2.4, ap: .012 }) },
    // head-on down the home straight: the second 100 (race 9.92 -> 19.19)
    straight: { dur: 9.5, f: (t, RR) => { const rt = RR ?? 9.92 + cl(t / 9.27) * 9.27, s = dist(rt), [x, z] = run200(s); return { pos: V(C + 26, 1.6 + .4 * t / 9.5, rLane(5) + .8), look: V(x, .2, z), race: rt, fov: 24, focus: C + 26 - x }; } },
    // side tracking along the straight, fast, motion-blurred (the flying start)
    fly: { dur: 6, f: t => { const rt = 11 + t * .9, s = dist(rt), [x, z] = run200(s); return { pos: V(x + 1.5, 1.0, ROUT + 4), look: V(x + 6, .3, z), race: rt, trail: true, fov: 34 }; } },
    // wide aerial over the west bend: the stagger, the big screen behind
    aerial: { dur: 6, f: t => { const a = lerp(-.55, -.2, sm(t / 6)); return { pos: V(-C + 40 * Math.cos(a) - 30, 38 - 6 * t / 6, 70 * Math.sin(a) + 62), look: V(-C - 22, 0, 8), race: -1, fov: 42, focus: 80 }; } },
    // low close-up on the lane 5 blocks at the 200 start, slow push
    blocks: { dur: 5, f: t => { const st = sts[4], r = R0 + 4.5 * LW, bx = -C - r * Math.sin(st.ph), bz = r * Math.cos(st.ph); return { pos: V(bx + 1.6 - .5 * t / 5, .32, bz + 1.4 - .3 * t / 5), look: V(bx, .12, bz), race: -1, fov: 30, focus: 2.0, ap: .012 }; } },
    // the open 100 start: low across all eight lanes of blocks
    start100: { dur: 5.5, f: t => { const x0 = -C - 100 + LS; return { pos: V(x0 + 7 - .8 * t, .55, ROUT + 3.5), look: V(x0 - .5, .1, R0 + 4 * LW), race: -1, fov: 34, focus: 9, ap: .004 }; } },
    // the big screen from the finish area (numbers set per cue with SCREEN)
    screen: { dur: 6, f: t => ({ pos: V(C - 6 - 2 * t / 6, 2.2, ROUT + 1), look: V(-C - RT + 3, YT + 2, 0), race: -1, fov: 13 - .8 * t / 6, focus: 130, ap: .0001, mb: .004 }) },
    // the wind gauge, close
    wind: { dur: 4, f: t => { const p = wgBox.position; return { pos: V(p.x - .5 + .15 * t, 1.3, p.z - 2.1 + .15 * t), look: V(p.x, 1.34, p.z), race: -1, fov: 30, focus: 1.9, ap: .01 }; } },
    // overhead of the whole 200 with the pace line sweeping round (race 0 -> 19.19 at 2x)
    top: { dur: 10, f: t => { const rt = cl(t / 9.6) * 19.19, s = dist(rt), [x, z] = run200(s); return { pos: V(10, 23, 56), look: V(lerp(-40, 20, sm(cl(t / 9.6))), 0, 20), race: rt, trail: true, fov: 44, focus: 90 }; } },
    // finish line, low, looking back up the straight
    finish: { dur: 6, f: (t, RR) => { const rt = RR ?? 16 + cl(t / 3.3) * 3.19, s = dist(rt), [x, z] = run200(s); return { pos: V(C + 1.5, .5, ROUT + 1.5 + .2 * t), look: V(C - 1.5, .05, rLane(5)), race: rt, fov: 38, focus: 3.5, ap: .004 }; } },
  };
  const [nm, ...cue] = (ctx.shot || 'curve').split('|'); const [name, r0, r1, rd] = nm.split('~'); const SH = SHOTS[name]; const RRf = r0 === undefined ? (t => undefined) : (t => +r0 + (+r1 - +r0) * cl(t / +rd));
  // SCREEN cues: "screen|9.58 + 9.58|19.16@2.5" -> lines appear one by one (t@ seconds optional)
  const lines = cue.map(c => { const [txt, at] = c.split('@'); return { txt, at: +(at || 0) }; });
  return { scene, camera: cam, bloom: { strength: .55, radius: .5, threshold: .82 }, dof,
    update(t) { const o = SH.f(Math.min(t, SH.dur), RRf(t)); cam.position.copy(o.pos); cam.fov = o.fov || 38; cam.updateProjectionMatrix(); cam.lookAt(o.look);
      dof.focus = o.focus || cam.position.distanceTo(o.look); dof.aperture = (o.ap || .0012); dof.maxblur = (o.mb || .045);
      flashes(t); if (o.race >= 0) setPace(dist(o.race), true, !!o.trail); else setPace(0, false);
      if (lines.length) drawScreen(lines.filter(l => t >= l.at).map((l, i, a) => [l.txt, i === a.length - 1 && a.length > 1 ? 230 : (a.length > 2 ? 150 : 200), i === a.length - 1 && a.length > 1 ? '#ffe11a' : '#ffffff']));
      else drawScreen([['', 100]]); } };
}
