// LA28: Opening Ceremony and swimming share SoFi Stadium, so athletics moves to week 1 and swimming to week 2 (AP; LA28).
// Athletics runs the whole Games for the first time: 13 days, 15-30 July (World Athletics). cue times from section 5 start (91.9 s)
import { fonts, label, ease, clamp01, stage, block, hudOn, txt, fadeIn, PINK, CYAN, GOLD } from './lib.mjs';
export default async function (THREE, { W, H }) {
  await fonts();
  const { scene, cam } = stage(THREE, W, H, { fog: [25, 90] });
  const wk = [['WEEK 1', -3.3], ['WEEK 2', 3.3]].map(([t, x]) => { const s = txt(THREE, scene, t, { size: 70, font: 'MONO', color: '#c9d3de', h: .5 }, [x, .2, 3.0]);
    const pad = new THREE.Mesh(new THREE.BoxGeometry(6.2, .14, 4.4), new THREE.MeshStandardMaterial({ color: 0x101826, emissive: 0x0a1a28, roughness: .4, metalness: .4 })); pad.position.set(x, .07, 0); scene.add(pad); return s; });
  const swim = block(THREE, scene, 5.2, 1.4, 3.2, 0x3a8cff), track = block(THREE, scene, 5.2, 1.4, 3.2, 0xd8452e);
  const sl = txt(THREE, scene, 'SWIMMING', { size: 80, color: '#ffffff', h: .5 }, [0, 0, 0]), tl = txt(THREE, scene, 'TRACK', { size: 80, color: '#ffffff', h: .5 }, [0, 0, 0]);
  const sofi = txt(THREE, scene, 'SOFI STADIUM', { size: 90, color: '#9fd0ff', glow: '#3a8cff', h: .6 }, [-3.3, 3.6, 0]);
  const sofi2 = txt(THREE, scene, 'OPENING CEREMONY + POOL', { size: 60, font: 'MONO', color: '#c9d3de', h: .34 }, [-3.3, 3.0, 0]);
  // 13 tiles: days of athletics
  const tiles = [...Array(13)].map((_, i) => { const b = block(THREE, scene, .82, .5, .82, 0xd8452e); b.position.set(-5.6 + i * .94, .3, -5); return b; });
  const tdl = txt(THREE, scene, 'ATHLETICS · 15–30 JULY', { size: 64, font: 'MONO', color: '#ffb59f', h: .4 }, [0, .2, -3.6]);
  const cnt = hudOn(THREE, cam, '', { size: 10, h: .1 }, 0);
  const h1 = hudOn(THREE, cam, '13 DAYS OF TRACK', { size: 110, color: '#ffffff', glow: '#d8452e', h: .36 }, 1.6);
  const h2 = hudOn(THREE, cam, 'FIRST DAY TO LAST DAY · A FIRST', { size: 60, font: 'MONO', color: '#ffb59f', h: .17 }, 1.25);
  const src = hudOn(THREE, cam, 'LA28 · WORLD ATHLETICS · AP', { size: 40, font: 'MONO', color: '#7c8a99', h: .1 }, -1.95);
  const TS = 9.4;   // "flipped it"
  const KEYS = [[0, [0, 9, 14], [0, .8, 0]], [12, [0, 8, 13], [0, .8, 0]], [27, [0, 12, 10], [0, 0, -3.5]], [35, [0, 11, 9], [0, 0, -4]]];
  const V = (a, b, u) => new THREE.Vector3(...a).lerp(new THREE.Vector3(...b), u);
  return { scene, camera: cam, bloom: { strength: .5, radius: .5, threshold: .6 },
    update(t) {
      let k = 0; while (k < KEYS.length - 2 && t > KEYS[k + 1][0]) k++;
      const [ta, pa, la] = KEYS[k], [tb, pb, lb] = KEYS[k + 1], u = ease(clamp01((t - ta) / (tb - ta))); cam.position.copy(V(pa, pb, u)); cam.lookAt(V(la, lb, u));
      wk.forEach(s => s.material.opacity = fadeIn(t, .3));
      const s = ease((t - TS) / 1.4), arc = Math.sin(clamp01((t - TS) / 1.4) * Math.PI) * 2.4;
      // before the flip: swimming week 1 (where the ceremony is), track week 2; after: swapped
      swim.position.set(-3.3 + 6.6 * s, .75 + arc, 0); track.position.set(3.3 - 6.6 * s, .75 + arc * .6, 0);
      swim.material.opacity = .9 * fadeIn(t, 2.0); track.material.opacity = .9 * fadeIn(t, 2.4);
      sl.position.set(swim.position.x, swim.position.y + .1, 1.7); tl.position.set(track.position.x, track.position.y + .1, 1.7);
      sl.material.opacity = fadeIn(t, 2.3); tl.material.opacity = fadeIn(t, 2.7);
      sofi.material.opacity = fadeIn(t, 4.8) * (1 - fadeIn(t, 9.0)); sofi2.material.opacity = fadeIn(t, 5.3) * (1 - fadeIn(t, 9.0));
      tiles.forEach((b, i) => { const t0 = 28.6 + i * .2; b.material.opacity = .9 * fadeIn(t, t0, .15); b.position.y = .3 + (1 - ease((t - t0) / .3)) * 1.5; });
      tdl.material.opacity = fadeIn(t, 28.4);
      h1.material.opacity = fadeIn(t, 31.0); h2.material.opacity = fadeIn(t, 31.4); src.material.opacity = fadeIn(t, 1) * .9;
    } };
}
