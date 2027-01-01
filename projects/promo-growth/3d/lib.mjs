// shared studio for the growth video: black polished floor, softboxes, chrome type, real platform colours
import { Reflector } from 'three/addons/objects/Reflector.js';
import { SVGLoader } from 'three/addons/loaders/SVGLoader.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export { RoundedBoxGeometry };
export const TT_C = 0x25f4ee, TT_R = 0xfe2c55, YT = 0xff0033, GOLD = 0xffc65c;
export const c01 = x => Math.min(1, Math.max(0, x));
export const ease = x => 1 - Math.pow(1 - c01(x), 3);
export const io = x => { x = c01(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
export const back = x => { x = c01(x); const c = 1.5; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
export const lerp = (a, b, u) => a + (b - a) * u;
let G = null;
export async function init() {
  for (const [n, f] of [['K', 'Black'], ['B', 'Bold'], ['M', 'Medium']]) { const ff = new FontFace(n, `url(/scene/assets/InterDisplay-${f}.otf)`); await ff.load(); document.fonts.add(ff); }
  G = await (await fetch('/scene/assets/glyphs.json')).json();
}
export const img = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = '/scene/assets/' + src; });
export async function tex(THREE, src) { const t = new THREE.Texture(await img(src)); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.needsUpdate = true; return t; }
export function canvasTex(THREE, w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); draw(x, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.userData = { c, x }; return t;
}
export function studio(THREE, renderer, W, H, { fov = 30, floor = -2.2, mirror = .55, fog = [12, 34], bg = 0x050506 } = {}) {
  renderer.toneMapping = THREE.LinearToneMapping;            // true platform / photo colours
  const scene = new THREE.Scene(); scene.background = new THREE.Color(bg); scene.fog = new THREE.Fog(bg, ...fog);
  // softbox environment for reflections on chrome / glass
  const es = new THREE.Scene(); es.background = new THREE.Color(0x020203);
  const box = (x, y, z, w, h, c, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(i), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); es.add(m); };
  box(0, 9, 3, 12, 3, 0xffffff, 9); box(-9, 2, 4, 1.6, 9, 0xffffff, 7); box(9, 3, 3, 1.2, 9, 0xfff0e0, 6); box(0, 1, 11, 9, .5, 0xffffff, 4); box(5, -5, -8, 9, 2, 0xffffff, 2.5); box(-6, 5, -9, 2, 7, 0xffffff, 4); box(-3, 4.5, 9, 7, 2.4, 0xffffff, 3.2); box(4, -3, 10, 7, 1, 0xffffff, 1.6);
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(es, .02).texture;
  const cam = new THREE.PerspectiveCamera(fov, W / H, .05, 300); scene.add(cam);
  if (floor !== null) {
    const r = new Reflector(new THREE.PlaneGeometry(200, 200), { textureWidth: W, textureHeight: H, multisample: 4, clipBias: .001 }); r.rotation.x = -Math.PI / 2; r.position.y = floor; scene.add(r);
    const v = new THREE.Mesh(new THREE.PlaneGeometry(200, 200), new THREE.MeshBasicMaterial({ color: bg, transparent: true, opacity: 1 - mirror * .5 })); v.rotation.x = -Math.PI / 2; v.position.y = floor + .004; scene.add(v);
  }
  return { scene, cam };
}
// floating dust lit by the key light
export function dust(THREE, n = 260, box = [12, 8, 12], size = .035, color = 0xffffff, op = .55) {
  let s = 7; const R = () => (s = (s * 16807) % 2147483647) / 2147483647; const p = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) p[i * 3 + k] = (R() - .5) * box[k];
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3));
  const t = canvasTex(THREE, 64, 64, x => { const a = x.createRadialGradient(32, 32, 0, 32, 32, 32); a.addColorStop(0, 'rgba(255,255,255,1)'); a.addColorStop(.35, 'rgba(255,255,255,.5)'); a.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = a; x.fillRect(0, 0, 64, 64); });
  return new THREE.Points(g, new THREE.PointsMaterial({ map: t, size, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, color, opacity: op }));
}
export function glow(THREE, color, w, h, op = .5) {
  const t = canvasTex(THREE, 256, 256, x => { const a = x.createRadialGradient(128, 128, 0, 128, 128, 128); for (let i = 0; i <= 20; i++) { const q = i / 20; a.addColorStop(q, `rgba(255,255,255,${Math.pow(Math.cos(q * Math.PI / 2), 3.2).toFixed(4)})`); } x.fillStyle = a; x.fillRect(0, 0, 256, 256); });
  return new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, color, transparent: true, opacity: op, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
}
export function roundRect(THREE, w, h, r) {
  const s = new THREE.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h); s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y); return s;
}
// rounded picture card with a thin bright edge and a dark back
export function card(THREE, t, w, h, r = .08, { edge = 0xffffff, bright = 1 } = {}) {
  const g = new THREE.Group(), sg = new THREE.ShapeGeometry(roundRect(THREE, w, h, r), 10), p = sg.attributes.position, uv = new Float32Array(p.count * 2);
  for (let i = 0; i < p.count; i++) { uv[i * 2] = p.getX(i) / w + .5; uv[i * 2 + 1] = p.getY(i) / h + .5; }
  sg.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  const f = new THREE.Mesh(sg, new THREE.MeshBasicMaterial({ map: t, toneMapped: false, color: new THREE.Color(bright, bright, bright) })); f.position.z = .034; g.add(f); g.userData.face = f;
  const b = new THREE.Mesh(new THREE.ExtrudeGeometry(roundRect(THREE, w + .025, h + .025, r), { depth: .05, bevelEnabled: true, bevelSize: .008, bevelThickness: .008, bevelSegments: 2 }), new THREE.MeshStandardMaterial({ color: 0x3a3a3e, metalness: 1, roughness: .22 })); b.position.z = -.026; g.add(b);
  return g;
}
export const chrome = (THREE, c = 0xf2f4f8, rough = .12) => new THREE.MeshPhysicalMaterial({ color: c, metalness: 1, roughness: rough, clearcoat: 1, clearcoatRoughness: .05, envMapIntensity: 1.35 });
// extruded 3D type from Inter Display Black outlines. h = cap height in world units; centred on x
const gc = {};
export function type3d(THREE, str, h, mat, { depth = .28, track = 0 } = {}) {
  const k = h / (G.upm * .727), g = new THREE.Group(); let x = 0; const L = new SVGLoader(); g.userData.ch = [];
  for (const ch of str) {
    const q = G.g[ch]; if (!q) continue;
    if (q.d) {
      const key = ch + h + depth;
      if (!gc[key]) {
        const shapes = L.parse(`<svg xmlns="http://www.w3.org/2000/svg"><path d="${q.d}"/></svg>`).paths.flatMap(p => p.toShapes(true));
        const e = new THREE.ExtrudeGeometry(shapes, { depth: depth / k, bevelEnabled: true, bevelSize: 16, bevelThickness: 20, bevelSegments: 3, curveSegments: 10 }); e.scale(k, k, k); gc[key] = e;
      }
      const m = new THREE.Mesh(gc[key], mat); m.position.x = x; g.add(m); g.userData.ch.push(m);
    }
    x += q.w * k + track * h;
  }
  for (const m of g.children) { m.position.x -= x / 2; m.position.z -= depth / 2; }
  g.userData.w = x; return g;
}
const NOTE = 'M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z';
export const NOTE2D = NOTE;
export function tiktok(THREE, h) {
  const g = new THREE.Group(), sh = new SVGLoader().parse(`<svg xmlns="http://www.w3.org/2000/svg"><path d="${NOTE}"/></svg>`).paths.flatMap(p => p.toShapes(true)), k = h / 24;
  const lay = (c, dx, dy, z, mat) => { const e = new THREE.ExtrudeGeometry(sh, { depth: 3, bevelEnabled: true, bevelSize: .12, bevelThickness: .25, bevelSegments: 3, curveSegments: 16 }); e.translate(-12, -12, -1.5); e.scale(k, -k, -k); const m = new THREE.Mesh(e, mat); m.material.side = THREE.DoubleSide; m.position.set(dx * h, dy * h, z * h); g.add(m); };
  lay(0, -.035, .03, -.05, new THREE.MeshStandardMaterial({ color: TT_C, emissive: TT_C, emissiveIntensity: .55, roughness: .25 }));
  lay(0, .035, -.03, -.05, new THREE.MeshStandardMaterial({ color: TT_R, emissive: TT_R, emissiveIntensity: .7, roughness: .25 }));
  lay(0, 0, 0, .03, new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: .18, metalness: .1, clearcoat: 1, emissive: 0xffffff, emissiveIntensity: .22 }));
  return g;
}
export function youtube(THREE, w) {
  const g = new THREE.Group(), h = w * .7, r = new THREE.Mesh(new RoundedBoxGeometry(w, h, w * .2, 8, w * .095), new THREE.MeshPhysicalMaterial({ color: YT, roughness: .2, clearcoat: 1, emissive: YT, emissiveIntensity: .32 })); g.add(r);
  const s = new THREE.Shape(); s.moveTo(-.13 * w, -.17 * w); s.lineTo(.19 * w, 0); s.lineTo(-.13 * w, .17 * w); s.closePath();
  const t = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: w * .05, bevelEnabled: true, bevelSize: w * .008, bevelThickness: w * .01, bevelSegments: 3 }), new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: .2, clearcoat: 1, emissive: 0xffffff, emissiveIntensity: .35 })); t.position.z = w * .085; g.add(t); return g;
}
export const white = (THREE, e = .5) => new THREE.MeshPhysicalMaterial({ color: 0xffffff, metalness: .15, roughness: .2, clearcoat: 1, emissive: 0xffffff, emissiveIntensity: e });
// flat text plane (sharp, unlit). returns mesh with .userData.set(text)
export function text(THREE, str, h, { font = 'K', color = '#fff', px = 150, align = 'c', w = null, sh = false } = {}) {
  const cv = document.createElement('canvas'), x = cv.getContext('2d'); x.font = `${px}px ${font}`; const W = Math.ceil(w || x.measureText(str).width + 40), H = Math.ceil(px * 1.3); cv.width = W; cv.height = H;
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const set = s => { x.clearRect(0, 0, W, H); x.font = `${px}px ${font}`; x.textBaseline = 'middle'; x.textAlign = align === 'l' ? 'left' : align === 'r' ? 'right' : 'center'; if (sh) { x.shadowColor = 'rgba(0,0,0,.8)'; x.shadowBlur = 18; } x.fillStyle = color; x.fillText(s, align === 'l' ? 20 : align === 'r' ? W - 20 : W / 2, H / 2 + px * .03); t.needsUpdate = true; }; set(str);
  const k = h / (px * .727), m = new THREE.Mesh(new THREE.PlaneGeometry(W * k, H * k), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, toneMapped: false, fog: false })); m.userData.set = set; m.userData.w = W * k; m.renderOrder = 6;
  if (align === 'l') m.geometry.translate(W * k / 2 - 20 * k, 0, 0); if (align === 'r') m.geometry.translate(-W * k / 2 + 20 * k, 0, 0); return m;
}
export const fmtK = (v, d = 1) => (v / 1000).toFixed(d) + 'K';
export const TTV = ['p_7592886478984760606', 'p_7699342145890651422', 'p_7663243561386773791', 'p_7725626325557382414', 'p_7725611879233555726', 'p_7725610595373944077', 'p_7725267304589675789', 'p_7725162795586620686', 'p_7724855658973089037'];
export const YTV = ['nqzFGqvEdpg', 'kPf1d0eAMrE', 'IZ_dxsSR8OI', 'URoGMsAMuaw', 'YEclORM-5JM', 'nFvK6SZOkNM', '6u040gF6-Es', 'jSbwkoEA_Sc', 'gJtD0baBHsY', 'sCdo_AHtigU', 'g9Q3c8d4WDk', 'AfoYF5xZSvk', 'iKFqK7WEE4w'].map(v => 'yt_' + v);
