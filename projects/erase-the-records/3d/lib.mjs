// shared helpers for the MJ scenes: fonts, text sprites, cues, base stage (dark floor grid + slow camera drift)
export async function fonts() {
  for (const [n, f] of [['MB', 'Montserrat-Black.ttf'], ['MONO', 'IBMPlexMono-Medium.ttf']]) {
    const ff = new FontFace(n, `url(/scene/${f})`); await ff.load(); document.fonts.add(ff);
  }
}
export async function cues(name) { return (await (await fetch('/scene/cues.json')).json())[name].cues; }
export const GOLD = '#ffc83d', CYAN = '#3df2ff', MAG = '#ff2bd6', GREY = '#8d9ab0';
export function label(THREE, text, { size = 90, font = 'MB', color = '#ffffff', glow = null, h = 1, pad = 30 } = {}) {
  const c = document.createElement('canvas'), x = c.getContext('2d');
  x.font = `${size}px ${font}`; const w = Math.ceil(x.measureText(text).width) + pad * 2;
  c.width = w; c.height = Math.ceil(size * 1.4) + pad;
  x.font = `${size}px ${font}`; x.textBaseline = 'middle'; x.textAlign = 'center';
  if (glow) { x.shadowColor = glow; x.shadowBlur = size * .35; }
  x.fillStyle = color; x.fillText(text, w / 2, c.height / 2);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const m = new THREE.SpriteMaterial({ map: t, transparent: true, depthWrite: false, opacity: 0, toneMapped: false });
  const s = new THREE.Sprite(m); s.scale.set(h * w / c.height, h, 1); s.userData.ar = w / c.height; s.renderOrder = 5; return s;
}
export const ease = x => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);
export const clamp01 = x => Math.min(1, Math.max(0, x));
export const fin = (t, t0, d = .4) => clamp01((t - t0) / d);                 // fade in from t0
export const win = (t, t0, t1, d = .35) => fin(t, t0, d) * (1 - fin(t, t1, d)); // visible t0..t1
export function stage(THREE, W, H) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x05070c); scene.fog = new THREE.Fog(0x05070c, 14, 30);
  const cam = new THREE.PerspectiveCamera(34, W / H, .1, 100); scene.add(cam);
  scene.add(new THREE.AmbientLight(0x8090b0, 1.0)); const k = new THREE.DirectionalLight(0xffffff, 2.2); k.position.set(4, 8, 9); scene.add(k);
  const g = new THREE.GridHelper(60, 60, 0x1b2a3a, 0x101a26); g.position.y = -3.6; scene.add(g);
  return { scene, cam };
}
export function bar(THREE, color, { h = .5, d = .4 } = {}) {
  const m = new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: .5, roughness: .3, metalness: .3, transparent: true, opacity: 0, depthWrite: false });
  const b = new THREE.Mesh(new THREE.BoxGeometry(1, h, d), m); return b;
}
// put a sprite at x (left edge) instead of centre
export function at(s, x, y, z = 0, align = 'l') { s.position.set(align === 'l' ? x + s.scale.x / 2 : align === 'r' ? x - s.scale.x / 2 : x, y, z); return s; }
