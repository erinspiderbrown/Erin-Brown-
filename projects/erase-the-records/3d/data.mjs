// Full-screen (1080x1920) data scenes for "Should track erase its 1980s records?". Sources noted per scene (see ../PLAN.md).
// Kinds: 'big' (big numbers, stacked), 'bars' (bars that grow on a cue), 'list' (rows of text on cues). Camera framed for portrait.
import { fonts, cues, label, ease, fin, stage, at, bar, GREY } from './lib.mjs';
const RED = 0xff3b3b, GRN = 0x39ff88, CY = 0x3df2ff, GD = 0xffc83d, GR = 0x55657e, MG = 0xff2bd6;
const hex = c => '#' + c.toString(16).padStart(6, '0');
export const CFG = {
  // World Athletics record list: Kratochvilova 1:53.28, Munich, 26 Jul 1983 (oldest individual WR; Guinness/Wikipedia)
  oldest: c => ({ kind: 'big', title: "WOMEN'S 800 M · WORLD RECORD", src: 'KRATOCHVÍLOVÁ · MUNICH · 1983', items: [['1:53.28', 'STILL STANDING · 43 YEARS', c.t, GD]] }),
  // Helsinki 1983: won 400 (47.99, first woman under 48) and 800
  helsinki: c => ({ kind: 'list', title: 'HELSINKI 1983 · FIRST WORLDS', src: 'KRATOCHVÍLOVÁ · WORLD ATHLETICS', rows: [['GOLD', '400 M', c.a, GD], ['GOLD', '800 M', c.a + .5, GD], ['47.99', 'FIRST WOMAN UNDER 48', c.b, CY]] }),
  // Olympics.com / WA records list (2026): all still standing
  list80s: c => ({ kind: 'list', title: 'STILL THE WORLD RECORD', src: 'WORLD ATHLETICS RECORD LIST · 2026', gap: 1.45, size: 100, rows: [['1:53.28', "800 M · KRATOCHVÍLOVÁ · 1983", c.r1, GD], ['47.60', '400 M · KOCH · 1985', c.r2, GD],
    ['86.74 M', 'HAMMER · SEDYKH · 1986', c.r3, CY], ['22.63 M', 'SHOT PUT · LISOVSKAYA · 1987', c.r4, CY], ['76.80 M', 'DISCUS · REINSCH · 1988', c.r5, CY]] }),
  // Franke & Berendonk 1997, Clinical Chemistry 43:1262 (PubMed 9216474)
  files: c => ({ kind: 'big', title: 'EAST GERMANY · SECRET FILES', src: 'FRANKE & BERENDONK · CLINICAL CHEMISTRY 1997', items: [['150+', 'DOCUMENTS ON STATE DOPING', c.t, RED]] }),
  // European Athletics taskforce, 2017 (CBC, Sky Sports, Running Magazine): reset records set before 2005; ~74 of 145 world records
  plan: c => ({ kind: 'big', title: 'EUROPEAN ATHLETICS PLAN · 2017', src: 'SAMPLES STORED SINCE 2005', items: [['PRE-2005', 'RECORDS WIPED', c.a, RED], ['~HALF', 'OF ALL WORLD RECORDS', c.b, GD]] }),
  // WA Tokyo 2025 report: McLaughlin-Levrone 47.78, Paulino 47.98 (18 Sep 2025)
  tokyo: c => ({ kind: 'list', title: "WOMEN'S 400 M · ALL-TIME", src: 'WORLD ATHLETICS', rows: [['47.60', 'KOCH · 1985 · WORLD RECORD', c.a, GR], ['47.78', 'McLAUGHLIN-LEVRONE · TOKYO 2025', c.a + .6, GD], ['47.98', 'PAULINO · TOKYO 2025', c.b, CY]] }),
  // Werro 1:53.70, Zurich, Aug 2026 (Wikipedia/SRF); 3rd fastest ever
  werro: c => ({ kind: 'list', title: "WOMEN'S 800 M", src: 'WORLD ATHLETICS · 2026', rows: [['1:53.28', 'KRATOCHVÍLOVÁ · 1983 · WORLD RECORD', c.a, GR], ['1:53.70', 'WERRO · ZURICH 2026', c.a + .6, GD], ['0.42 S', 'THE GAP', c.b, CY]] }),
};
export function build(mode) { return async function (THREE, { W, H }) {
  await fonts(); const C = await cues(mode), P = CFG[mode](C);
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const VW = 6.6, Z = VW / (W / H) / 2 / Math.tan(17 * Math.PI / 180);
  const title = add(label(THREE, P.title, { size: 70, h: .5 })); title.position.set(0, 4.75, 0);
  const src = add(label(THREE, P.src, { size: 40, font: 'MONO', color: GREY, h: .27 })); src.position.set(0, 4.25, 0);
  for (const s of [title, src]) if (s.scale.x > 6.2) s.scale.multiplyScalar(6.2 / s.scale.x);
  let upd;
  if (P.kind === 'bars') {
    const n = P.rows.length, gap = Math.min(1.5, 5.4 / n), X0 = -3.0, SC = 4.6 / (P.hi - P.lo), fv = P.fmtv;
    const R = P.rows.map(([lab, v, t0, col], i) => ({ v, t0, col, y: 3.1 - i * gap, b: add(bar(THREE, col, { h: .55 })),
      L: add(label(THREE, lab, { size: 46, color: '#ffffff', h: .34 })), V: add(label(THREE, fv(v), { size: 80, color: '#ffffff', glow: hex(col), h: .6 })) }));
    for (const r of R) if (r.L.scale.x > 6) r.L.scale.multiplyScalar(6 / r.L.scale.x);
    upd = t => { for (const r of R) { const g = ease((t - r.t0) / .9), len = Math.max(.02, (r.v - P.lo) * SC * g);
      r.b.scale.x = len; r.b.position.set(X0 + len / 2, r.y, 0); r.b.material.opacity = fin(t, r.t0 - .2);
      at(r.L, X0, r.y + .55); r.L.material.opacity = fin(t, r.t0 - .3);
      at(r.V, Math.min(X0 + len + .2, 3.2 - r.V.scale.x), r.y, .3); r.V.material.opacity = fin(t, r.t0 + .5); } };
  } else if (P.kind === 'list') {
    const R = P.rows.map(([a, b, t0, col], i) => ({ t0, y: 3.0 - i * (P.gap || 1.75), A: add(label(THREE, a, { size: P.size || 120, color: '#ffffff', glow: hex(col), h: .95 })),
      B: add(label(THREE, b, { size: 50, color: hex(col === GR ? 0x9fb0c8 : col), h: .36 })) }));
    for (const r of R) for (const q of [r.A, r.B]) if (q.scale.x > 6) q.scale.multiplyScalar(6 / q.scale.x);
    upd = t => { for (const r of R) { const o = fin(t, r.t0 - .1, .3), dx = (1 - ease((t - r.t0 + .1) / .45)) * -.4;
      r.A.position.set(dx, r.y + .25, 0); r.B.position.set(dx, r.y - .5, 0); r.A.material.opacity = r.B.material.opacity = o; } };
  } else {
    const n = P.items.length;
    const I = P.items.map(([v, lab, t0, col], i) => ({ t0, y: (n === 1 ? 1.6 : 2.75 - i * 2.75),
      V: add(label(THREE, v, { size: 200, color: '#ffffff', glow: hex(col), h: 1.7 })), L: add(label(THREE, lab, { size: 52, color: hex(col), h: .38 })) }));
    for (const it of I) { if (it.V.userData.ar * 1.7 > 6) it.V.userData.k = 6 / (it.V.userData.ar * 1.7); if (it.L.scale.x > 6) it.L.scale.multiplyScalar(6 / it.L.scale.x); }
    upd = t => { for (const it of I) { const o = fin(t, it.t0 - .2), s = (it.V.userData.k || 1) * (1 + .18 * (1 - ease((t - it.t0 + .2) / .5)));
      it.V.scale.set(it.V.userData.ar * 1.7 * s, 1.7 * s, 1); it.V.position.set(0, it.y, 0); it.L.position.set(0, it.y - 1.15, 0); it.V.material.opacity = it.L.material.opacity = o; } };
  }
  return { scene, camera: cam, bloom: { strength: .5, radius: .4, threshold: .8 },
    update(t) { title.material.opacity = src.material.opacity = fin(t, .1); upd(t); cam.position.set(Math.sin(t * .13) * .35, .3, Z); cam.lookAt(0, .3, 0); } };
}; }
