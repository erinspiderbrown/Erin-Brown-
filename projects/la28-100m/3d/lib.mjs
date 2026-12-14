// shared helpers: font loading + text sprites
export async function fonts() {
  for (const [n, f] of [['MB', 'Montserrat-Black.ttf'], ['MONO', 'IBMPlexMono-Medium.ttf']]) {
    const ff = new FontFace(n, `url(/scene/${f})`); await ff.load(); document.fonts.add(ff);
  }
}
export function label(THREE, text, { size = 90, font = 'MB', color = '#ffffff', glow = null, h = 1, pad = 30 } = {}) {
  const c = document.createElement('canvas'), x = c.getContext('2d');
  x.font = `${size}px ${font}`; const w = Math.ceil(x.measureText(text).width) + pad * 2;
  c.width = w; c.height = Math.ceil(size * 1.4) + pad;
  x.font = `${size}px ${font}`; x.textBaseline = 'middle'; x.textAlign = 'center';
  if (glow) { x.shadowColor = glow; x.shadowBlur = size * .35; }
  x.fillStyle = color; x.fillText(text, w / 2, c.height / 2);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const m = new THREE.SpriteMaterial({ map: t, transparent: true, depthWrite: false });
  const s = new THREE.Sprite(m); s.scale.set(h * w / c.height, h, 1); return s;
}
export const ease = x => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);
export const clamp01 = x => Math.min(1, Math.max(0, x));
// dark studio stage shared by the data scenes
export function stage(THREE, W, H, { fov = 38, fog = [30, 120] } = {}) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x05070d); scene.fog = new THREE.Fog(0x05070d, fog[0], fog[1]);
  const cam = new THREE.PerspectiveCamera(fov, W / H, .1, 400); scene.add(cam);
  scene.add(new THREE.AmbientLight(0x404a60, 1.3)); const dl = new THREE.DirectionalLight(0xffffff, 1.6); dl.position.set(6, 14, 10); scene.add(dl);
  const grid = new THREE.GridHelper(240, 120, 0x1d3a4a, 0x0f1c26); grid.position.y = -.01; scene.add(grid);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshStandardMaterial({ color: 0x070a10, roughness: .6, metalness: .3 }));
  floor.rotation.x = -Math.PI / 2; floor.position.y = -.02; scene.add(floor);
  return { scene, cam };
}
export const PINK = 0xff4f9a, CYAN = 0x4fe8ff, GOLD = 0xffc83d;
export function block(THREE, scene, w, h, d, c, op = .92) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: .55, roughness: .35, metalness: .2, transparent: true, opacity: 0 }));
  m.userData.op = op; scene.add(m); return m;
}
export function hudOn(THREE, cam, text, o, y, x = 0) { const s = label(THREE, text, o); s.material.opacity = 0; s.material.depthTest = false; s.renderOrder = 10; cam.add(s); s.position.set(x, y, -6); return s; }
export function txt(THREE, scene, text, o, pos) { const s = label(THREE, text, o); s.material.opacity = 0; s.material.depthTest = false; s.renderOrder = 6; s.position.set(...pos); scene.add(s); return s; }
export const fadeIn = (t, t0, d = .4) => clamp01((t - t0) / d);
