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
