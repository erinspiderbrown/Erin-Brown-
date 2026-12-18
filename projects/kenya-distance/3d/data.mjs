// Full-screen (1080x1920) data scenes for "Why Kenya rules distance running". Every number is from ../research.md (sources noted per scene).
// Kinds: 'big' (big numbers, stacked), 'bars' (bars that grow on a cue), 'list' (rows of text on cues). Camera framed for portrait.
import { fonts, cues, label, ease, fin, stage, at, bar, GREY } from './lib.mjs';
const RED = 0xff3b3b, GRN = 0x39ff88, CY = 0x3df2ff, GD = 0xffc83d, GR = 0x55657e, MG = 0xff2bd6;
const hex = c => '#' + c.toString(16).padStart(6, '0');
export const CFG = {
  // Olympic men's steeple: Kenya won 1968, 1972 and every edition 1984–2016 (boycotted 1976, 1980). NBC Olympics; WA Tokyo report
  steeple: c => ({ kind: 'big', title: 'OLYMPIC STEEPLECHASE', src: 'KENYAN MEN · 1968–2016', items: [['11', 'GOLDS', c.eleven, GD], ['9', 'IN A ROW · 1984–2016', c.nine, CY]] }),
  // World Athletics heritage: Kenyan men won the senior team title 1986–2003
  xc: c => ({ kind: 'big', title: 'WORLD CROSS COUNTRY', src: 'MEN\'S TEAM TITLE · WORLD ATHLETICS', items: [['18', 'STRAIGHT · 1986–2003', c.n, GD]] }),
  // 2019 census (KNBS via The Star): Kalenjin 13.4%; Onywera et al. 2006 (J Sports Sci, 404 elite runners): 76% of international-level were Kalenjin, 44% Nandi
  kalenjin: c => ({ kind: 'bars', title: 'THE KALENJIN', src: 'KENYA CENSUS 2019 · ONYWERA 2006, 404 RUNNERS', lo: 0, hi: 100, fmtv: v => v + '%',
    rows: [['SHARE OF KENYA', 13.4, c.pop, GR], ['KENYA\'S INTERNATIONAL RUNNERS', 76, c.intl, GD], ['NANDI ALONE', 44, c.nandi, CY]] }),
  // Prommer et al. 2010 (Med Sci Sports Exerc): 10 elite Kenyans vs elite Germans; VO2max 71.5 vs 70.7; Hb mass 14.2 vs 14.0 g/kg
  blood: c => ({ kind: 'bars', title: 'ELITE KENYANS VS ELITE GERMANS', src: 'PROMMER ET AL. 2010', lo: 0, hi: 80, fmtv: v => v.toFixed(1),
    rows: [['KENYA · VO2MAX', 71.5, c.a, GD], ['GERMANY · VO2MAX', 70.7, c.a + .5, CY], ['KENYA · HB MASS G/KG', 14.2, c.b, GD], ['GERMANY · HB MASS G/KG', 14.0, c.b + .5, CY]] }),
  // Levine & Stray-Gundersen 1997 (J Appl Physiol): live high / train low, 4 weeks: 5 km 13.4 s faster
  altitude: c => ({ kind: 'big', title: 'LIVE HIGH, TRAIN LOW', src: 'LEVINE & STRAY-GUNDERSEN 1997 · 4 WEEKS', items: [['−13.4 S', 'OFF THEIR 5 KM', c.t, GRN]] }),
  // Onywera et al. 2006: 81% of international-level runners ran to school daily vs 22% of controls
  school: c => ({ kind: 'bars', title: 'RAN TO SCHOOL EVERY DAY', src: 'ONYWERA ET AL. 2006', lo: 0, hi: 100, fmtv: v => v + '%',
    rows: [['KENYA\'S INTERNATIONAL RUNNERS', 81, c.a, GD], ['REGULAR KENYANS', 22, c.b, GR]] }),
  // Saltin et al. 1995: VO2max ~62 in boys who regularly walked/ran vs ~47 in inactive boys
  boys: c => ({ kind: 'big', title: 'KENYAN BOYS · VO2MAX', src: 'SALTIN ET AL. 1995', items: [['62', 'WALKED OR RAN EVERY DAY', c.a, GD], ['47', 'INACTIVE', c.b, GR]] }),
  // Onywera et al. 2004: 76.5% of calories from carbohydrate at an elite training camp
  carbs: c => ({ kind: 'big', title: 'ELITE TRAINING CAMP DIET', src: 'ONYWERA ET AL. 2004', items: [['76.5%', 'OF CALORIES FROM CARBS', c.t, GD]] }),
  // BAA prize money: $150,000 to the open winner; World Bank GDP per capita Kenya 2024 $2,132; 150000/2132 = 70.4 (my math)
  money: c => ({ kind: 'big', title: 'WIN THE BOSTON MARATHON', src: 'BAA PRIZE MONEY · WORLD BANK 2024 · MY MATH', items: [['$150,000', 'FIRST PLACE', c.a, GRN], ['~70×', 'KENYA\'S GDP PER PERSON', c.b, GD]] }),
  // Reuters via Wikipedia: 10 of Kenya's 17 medallists at Daegu 2011 had been coached by Br. Colm O'Connell
  colm: c => ({ kind: 'big', title: 'BROTHER COLM O\'CONNELL', src: 'ST PATRICK\'S, ITEN · SINCE 1976', items: [['10 OF 17', 'KENYA\'S 2011 WORLDS MEDALLISTS', c.t, GD]] }),
  // World Athletics London 2026 report
  london: c => ({ kind: 'list', title: 'LONDON MARATHON 2026', src: 'WORLD ATHLETICS', rows: [['1:59:30', 'SAWE · KENYA · WORLD RECORD', c.a, GD], ['1:59:41', 'KEJELCHA · ETHIOPIA', c.b, CY], ['2:00:28', 'KIPLIMO · UGANDA', c.b + .8, GR]] }),
  // WA ratification: Kiptum 2:00:35, Chicago 8 Oct 2023
  kiptum: c => ({ kind: 'big', title: 'KELVIN KIPTUM · CHICAGO 2023', src: 'WORLD RECORD UNTIL APRIL 2026', items: [['2:00:35', '1999–2024', c.t, GD]] }),
  // WA records: Kipyegon 1500 3:48.68 (2025); Chebet 5000 13:58.06, 10,000 28:54.14
  women: c => ({ kind: 'list', title: 'KENYA\'S WOMEN · WORLD RECORDS', src: 'WORLD ATHLETICS', rows: [['3:48.68', 'KIPYEGON · 1500 M', c.a, GD], ['13:58.06', 'CHEBET · 5000 M', c.b, CY], ['28:54.14', 'CHEBET · 10,000 M', c.b + .6, CY]] }),
  // AIU ineligible list, end of 2024 (The Sports Examiner tally): Kenya 119, the most of any country -> shown as 100+
  doping: c => ({ kind: 'big', title: 'AIU BAN LIST · END OF 2024', src: 'ATHLETICS INTEGRITY UNIT', items: [['100+', 'KENYAN ATHLETES · MOST OF ANY COUNTRY', c.t, RED]] }),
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
    const R = P.rows.map(([a, b, t0, col], i) => ({ t0, y: 3.0 - i * 1.75, A: add(label(THREE, a, { size: 120, color: '#ffffff', glow: hex(col), h: .95 })),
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
