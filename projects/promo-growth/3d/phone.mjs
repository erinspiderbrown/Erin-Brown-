// his real TikTok profile on a phone (numbers read from the live profile on Jan 1, 2027)
import * as L from './lib.mjs';
export async function phone(THREE) {
  const av = await L.img('avatar_tt.jpg'), cov = await Promise.all(L.TTV.map(v => L.img(v + '.jpg'))), note = new Path2D(L.NOTE2D);
  const views = ['1.3M', '168.8K', '126K', '13.5K', '10K', '32.4K', '19.8K', '14.8K', '8K'];
  const draw = (x, W, H, p) => {
    x.fillStyle = '#fff'; x.fillRect(0, 0, W, H); x.textBaseline = 'middle'; x.fillStyle = '#111'; x.textAlign = 'left'; x.font = '40px B'; x.fillText('9:41', 84, 66); x.textAlign = 'right'; x.fillRect(W - 128, 52, 56, 28);
    x.textAlign = 'center'; x.font = '46px B'; x.fillText('Erin Spider Brown', W / 2, 166);
    x.save(); x.beginPath(); x.arc(W / 2, 358, 130, 0, 7); x.clip(); x.drawImage(av, 30, 0, 250, 250, W / 2 - 130, 228, 260, 260); x.restore();
    x.font = '42px B'; x.fillText('@erinspiderbrown', W / 2, 548);
    const s = [['111', 'Following'], [L.fmtK(214200 * p), 'Followers'], [(19.2 * p).toFixed(1) + 'M', 'Likes']];
    s.forEach(([a, b], i) => { const cx = W / 2 + (i - 1) * 290; x.fillStyle = '#111'; x.font = i ? '68px K' : '56px K'; x.fillText(a, cx, 640); x.fillStyle = '#77787c'; x.font = '34px M'; x.fillText(b, cx, 700); });
    x.fillStyle = '#fe2c55'; x.beginPath(); x.roundRect(150, 752, 440, 104, 14); x.fill(); x.fillStyle = '#fff'; x.font = '42px B'; x.fillText('Follow', 370, 806);
    x.fillStyle = '#f1f1f2'; x.beginPath(); x.roundRect(612, 752, 318, 104, 14); x.fill(); x.fillStyle = '#111'; x.fillText('Message', 771, 806);
    x.font = '34px M'; x.fillStyle = '#222'; x.fillText('SUB 2 MY YT 🎥🔥', W / 2, 912); x.fillText('Creator of "Rolled" in Track', W / 2, 962);
    x.fillStyle = '#e3e3e4'; x.fillRect(0, 1016, W, 2); x.fillStyle = '#111'; x.fillRect(W / 2 - 60, 1076, 120, 5); x.save(); x.translate(W / 2 - 22, 1026); x.scale(1.8, 1.8); x.fill(note); x.restore();
    const w = (W - 8) / 3, h = w * 1.34; cov.forEach((c, i) => { const X = (i % 3) * (w + 4), Y = 1086 + (i / 3 | 0) * (h + 4); x.drawImage(c, 0, c.height * .12, c.width, c.width * 1.34, X, Y, w, h); const q = x.createLinearGradient(0, Y + h - 110, 0, Y + h); q.addColorStop(0, 'rgba(0,0,0,0)'); q.addColorStop(1, 'rgba(0,0,0,.65)'); x.fillStyle = q; x.fillRect(X, Y + h - 110, w, 110); x.fillStyle = '#fff'; x.textAlign = 'left'; x.font = '36px B'; x.fillText('▷ ' + views[i], X + 16, Y + h - 34); x.textAlign = 'center'; if (i < 3) { x.fillStyle = '#fe2c55'; x.beginPath(); x.roundRect(X + 14, Y + 14, 132, 46, 8); x.fill(); x.fillStyle = '#fff'; x.font = '28px B'; x.fillText('Pinned', X + 80, Y + 38); } });
  };
  const t = L.canvasTex(THREE, 1080, 2340, (x, W, H) => draw(x, W, H, 0)); const g = new THREE.Group(), w = 2.3, h = w * 2340 / 1080;
  const c = L.card(THREE, t, w, h, .3, {}); g.add(c);
  const body = new THREE.Mesh(new THREE.ExtrudeGeometry(L.roundRect(THREE, w + .15, h + .15, .37), { depth: .2, bevelEnabled: true, bevelSize: .03, bevelThickness: .03, bevelSegments: 5, curveSegments: 20 }), L.chrome(THREE, 0x9a9ca3, .2)); body.position.z = -.235; g.add(body);
  const bez = new THREE.Mesh(new THREE.ShapeGeometry(L.roundRect(THREE, w + .12, h + .12, .35), 20), new THREE.MeshBasicMaterial({ color: 0x000000 })); bez.position.z = .003; g.add(bez); c.children[1].visible = false;
  const isl = new THREE.Mesh(new THREE.ShapeGeometry(L.roundRect(THREE, .58, .16, .079), 12), new THREE.MeshBasicMaterial({ color: 0x000000 })); isl.position.set(0, h / 2 - .145, .04); g.add(isl);
  let last = -1; g.userData.set = p => { p = Math.round(p * 400) / 400; if (p === last) return; last = p; draw(t.userData.x, 1080, 2340, p); t.needsUpdate = true; }; g.userData.h = h; return g;
}
export default async function (THREE, { W, H, renderer }) {
  await L.init(); const { scene, cam } = L.studio(THREE, renderer, W, H, { fov: 28, floor: -2.75, mirror: 1 }); const p = await phone(THREE); scene.add(p);
  const a = L.glow(THREE, L.TT_C, 10, 11, .34), b = L.glow(THREE, L.TT_R, 10, 11, .34); a.position.set(-2.6, .8, -3); b.position.set(2.6, -.4, -3); scene.add(a, b); const d = L.dust(THREE, 320, [8, 8, 8]); scene.add(d);
  const k = new THREE.DirectionalLight(0xffffff, 1.5); k.position.set(4, 5, 6); scene.add(k);
  return { scene, camera: cam, bloom: { strength: .16, radius: .7, threshold: .96 }, update(t) { const e = L.ease(t / 1.5); p.rotation.y = (1 - e) * -2.6 + .2 - t * .09; p.rotation.x = -.05 + (1 - e) * .3; p.position.y = (1 - e) * -2; p.userData.set(L.ease((t - .35) / 1.7)); const m = L.io((t - 1.3) / 2); cam.position.set(L.lerp(.9, .15, m), L.lerp(.3, .75, m), L.lerp(12.6, 9.1, m)); cam.lookAt(0, L.lerp(0, .78, m), 0); d.rotation.y = t * .1; } };
}
