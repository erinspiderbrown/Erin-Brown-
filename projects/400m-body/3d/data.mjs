// Data scenes for "What a 400m does to your body". Every number is from ../research.md (sources in the comments of CFG).
// Three kinds: 'bars' (horizontal bars that grow on a cue), 'meter' (one value sliding along a scale), 'big' (big numbers).
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, MAG, GREY } from './lib.mjs';
const RED = 0xff3b3b, GRN = 0x39ff88, CY = 0x3df2ff, GD = 0xffc83d, GR = 0x55657e, MG = 0xff2bd6;
const hex = c => '#' + c.toString(16).padStart(6, '0');
export const CFG = {
  // Hirvonen et al. 1992: muscle creatine phosphate 15.8 -> 8.3 mmol/kg after 100 m (~47% gone, calc); 89% gone at 400 m
  fuel: c => ({ kind: 'meter', title: 'QUICK-ENERGY FUEL IN THE MUSCLE', src: 'CREATINE PHOSPHATE · MUSCLE BIOPSIES · HIRVONEN 1992',
    lo: 0, hi: 100, fmt: v => Math.round(v) + '%', col: GD, steps: [[100, 0, 'START'], [53, c.gone, 'AFTER 100 M: ~47% GONE']] }),
  // Michael Johnson 43.18, Seville 1999, World Athletics splits 11.10 / 21.22 / 31.66 -> sections 11.10, 10.12, 10.44, 11.52 (calc)
  mj1: c => ({ kind: 'bars', title: 'MICHAEL JOHNSON · 43.18 · 1999', src: 'EACH 100 M · OFFICIAL SPLITS · WORLD ATHLETICS', lo: 9.0, hi: 12.0,
    rows: [['0–100', 11.10, c.a, GR], ['100–200', 10.12, c.b, GD]] }),
  mj2: c => ({ kind: 'bars', title: 'MICHAEL JOHNSON · 43.18 · 1999', src: 'EACH 100 M · OFFICIAL SPLITS · WORLD ATHLETICS', lo: 9.0, hi: 12.0,
    rows: [['0–100', 11.10, 0, GR], ['100–200', 10.12, 0, GD], ['200–300', 10.44, .5, GR], ['300–400', 11.52, c.last, RED]], tag: ['+1.40 S', c.slower] }),
  // van Niekerk 43.03, Rio 2016: 10.7 / 20.5 (PJ Vazel video timing, unofficial) / 31.0 (World Athletics video analysis) / 43.03
  wvn: c => ({ kind: 'bars', title: 'WAYDE VAN NIEKERK · 43.03 WR · 2016', src: 'EACH 100 M · ESTIMATED FROM VIDEO · UNOFFICIAL', lo: 9.0, hi: 12.3,
    rows: [['0–100', 10.7, .3, GR], ['100–200', 9.8, c.b, GD], ['200–300', 10.5, c.b + .6, GR], ['300–400', 12.03, c.last, RED]], fmtv: v => v.toFixed(v === 12.03 ? 2 : 1), tag: ['+2.2 S', c.slower] }),
  // Spencer & Gastin 2001 (43%), Duffield 2005 (41/45%), Zouhal 2010 (37.4%): about 40% aerobic; crossover 15–30 s in
  energy: c => ({ kind: 'bars', title: 'WHERE THE ENERGY COMES FROM', src: 'WHOLE 400 M · 3 LAB STUDIES · 37–45% AEROBIC', lo: 0, hi: 70, fmtv: v => '~' + v + '%',
    rows: [['SPRINT (ANAEROBIC)', 60, c.aer - .6, MG], ['AEROBIC', 40, c.aer, CY]], tag: ['AEROBIC TAKES OVER 15–30 S IN', c.over] }),
  // Hanon 2010: VO2 peak 93.9% of max at ~192 m; Gupta 1999: peak HR 192 bpm (small sub-elite group)
  vitals: c => ({ kind: 'big', title: 'AROUND THE 200 M MARK', src: 'TRACK STUDIES · HANON 2010 · GUPTA 1999',
    items: [['~94%', 'OF MAX OXYGEN', c.o2, CY], ['~190', 'BEATS PER MINUTE', c.hr, RED]] }),
  // Costill 1983: calf muscle pH 7.03 at rest -> 6.63 after a 400 (4 runners)
  ph: c => ({ kind: 'meter', title: 'MUSCLE pH', src: 'AT REST VS AFTER A 400 · COSTILL 1983', lo: 7.3, hi: 6.4, fmt: v => v.toFixed(2), col: GRN,
    steps: [[7.03, 0, 'AT REST'], [6.63, c.after, 'AFTER A 400 · MORE ACIDIC']] }),
  // Hanon & Gajer 2009: fatigue index 22.99% (world class) vs 14.43% (national) vs 13.91% (regional)
  fatigue: c => ({ kind: 'bars', title: 'SPEED LOST DURING THE 400', src: 'HANON & GAJER 2009 · 50 M VIDEO ANALYSIS', lo: 0, hi: 26, fmtv: v => v + '%',
    rows: [['WORLD CLASS', 23, c.wc, RED], ['NATIONAL', 14.4, c.reg - .4, GR], ['REGIONAL', 13.9, c.reg, GR]] }),
  // Gupta 2021: post-race blood lactate in U20 runners, mmol/L: 100 11.05, 200 14.42, 400 18.27, 800 15.53, 1500 14.71
  lactate: c => ({ kind: 'bars', title: 'BLOOD LACTATE AFTER THE RACE', src: 'MMOL/L · U20 RUNNERS · GUPTA 2021', lo: 0, hi: 20, fmtv: v => v.toFixed(1),
    rows: [['100 M', 11.05, c.r100, GR], ['200 M', 14.42, c.r400 - .5, GR], ['400 M', 18.27, c.r400, RED], ['800 M', 15.53, c.r800, GR], ['1500 M', 14.71, c.r1500, GR]],
    tag: ['PEAKS ~4 MIN AFTER THE FINISH', 0] }),
  // Gupta 1996: lactate half-life 15.7 min with light active recovery vs 21.5 min sitting
  recovery: c => ({ kind: 'bars', title: 'CLEARING IT OUT', src: 'LACTATE HALF-LIFE · MINUTES · GUPTA 1996', lo: 0, hi: 24, fmtv: v => v + ' MIN',
    rows: [['SITTING', 21.5, c.sit, GR], ['LIGHT JOGGING', 15.7, c.jog, GRN]] }),
  // Wayde van Niekerk to Le Figaro, reported by NBC Sports (Sep 22, 2016): exact wording
  quote: c => ({ kind: 'quote', title: '', src: '', lines: ['"I HATE IT', 'BECAUSE I KNOW', 'WHAT IT DOES', 'TO MY BODY."'], by: 'WAYDE VAN NIEKERK · 400M WORLD RECORD HOLDER', when: 'TO LE FIGARO · 2016' }),
};
export function build(mode) { return async function (THREE, { W, H }) {
  await fonts(); const C = await cues(mode), P = CFG[mode](C);
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const title = add(label(THREE, P.title, { size: 62, h: .36 })); title.position.set(0, 3.05, 0);
  const src = add(label(THREE, P.src, { size: 40, font: 'MONO', color: GREY, h: .22 })); src.position.set(0, 2.62, 0);
  let upd;
  if (P.kind === 'bars') {
    const n = P.rows.length, gap = Math.min(1.05, 3.5 / n), X0 = -3.0, SC = 7.2 / (P.hi - P.lo), fv = P.fmtv || (v => v.toFixed(2));
    const R = P.rows.map(([lab, v, t0, col], i) => ({ v, t0, col, y: 1.85 - i * gap, b: add(bar(THREE, col, { h: Math.min(.5, gap * .45) })),
      L: add(label(THREE, lab, { size: 44, color: '#ffffff', h: .26 })), V: add(label(THREE, fv(v), { size: 70, color: '#ffffff', glow: hex(col), h: .42 })) }));
    const tag = P.tag ? add(label(THREE, P.tag[0], { size: 58, color: hex(RED === P.rows.at(-1)[3] ? RED : CY), glow: '#000000', h: .34 })) : null;
    upd = t => { for (const r of R) { const g = ease((t - r.t0) / .9), len = Math.max(.02, (r.v - P.lo) * SC * g);
      r.b.scale.x = len; r.b.position.set(X0 - 1.1 + len / 2, r.y, 0); r.b.material.opacity = fin(t, r.t0 - .2);
      at(r.L, X0 - 1.1, r.y + gap * .42); r.L.material.opacity = fin(t, r.t0 - .3);
      at(r.V, Math.min(X0 - 1.1 + len + .2, 4.3 - r.V.scale.x), r.y, .3); r.V.material.opacity = fin(t, r.t0 + .5); }
      if (tag) { tag.position.set(0, 1.85 - n * gap + .05, .3); tag.material.opacity = fin(t, P.tag[1] + .2); } };
  } else if (P.kind === 'meter') {
    const X = v => -3.6 + (v - P.lo) / (P.hi - P.lo) * 7.2, LY = -.9;
    const track = add(bar(THREE, 0x2a3548, { h: .5 })); track.scale.x = 7.2; track.position.set(0, LY, -.1);
    const fill = add(bar(THREE, P.col, { h: .5 }));
    const ends = [P.lo, P.hi].map(v => { const E = add(label(THREE, P.fmt(v), { size: 40, font: 'MONO', color: '#5f6d84', h: .22 })); E.position.set(X(v), LY - .5, 0); return E; });
    const val = add(label(THREE, P.fmt(P.steps[0][0]), { size: 160, color: '#ffffff', glow: hex(P.col), h: 1.0 }));
    const tags = P.steps.map(([, , s]) => add(label(THREE, s, { size: 52, color: hex(P.col), h: .3 })));
    let shown = null;
    upd = t => { let v = P.steps[0][0], k = 0;
      P.steps.forEach(([s, t0], i) => { if (i) { const g = ease((t - t0) / 1.2); v += (s - P.steps[i - 1][0]) * g; if (t > t0 + .3) k = i; } });
      const x = X(v), o = fin(t, .2); fill.scale.x = Math.max(.02, x + 3.6); fill.position.set(-3.6 + fill.scale.x / 2, LY, 0); fill.material.opacity = track.material.opacity = o;
      ends.forEach(E => E.material.opacity = .9 * o);
      const s = P.fmt(v); if (s !== shown) { const nv = label(THREE, s, { size: 160, color: '#ffffff', glow: hex(P.col), h: 1.0 }); val.material.map.dispose(); val.material.map = nv.material.map; val.scale.copy(nv.scale); shown = s; }
      val.position.set(0, .9, 0); val.material.opacity = o; tags.forEach((T, i) => { T.position.set(0, -.05, 0); T.material.opacity = o * (i === k ? 1 : 0); }); };
  } else if (P.kind === 'quote') {
    const L = P.lines.map((s, i) => ({ i, S: add(label(THREE, s, { size: 120, color: i === 3 ? '#ff3b3b' : '#ffffff', glow: i === 3 ? '#ff3b3b' : null, h: .78 })) }));
    const by = add(label(THREE, P.by, { size: 46, color: '#ffc83d', h: .27 })), wh = add(label(THREE, P.when, { size: 40, font: 'MONO', color: GREY, h: .22 }));
    upd = t => { for (const l of L) { const t0 = .15 + l.i * .45, o = fin(t, t0, .3), dy = (1 - ease((t - t0) / .45)) * -.25;
        l.S.position.set(0, 2.55 - l.i * .95 + dy, 0); l.S.material.opacity = o; }
      by.position.set(0, -1.35, 0); wh.position.set(0, -1.75, 0); by.material.opacity = wh.material.opacity = fin(t, 2.0); };
  } else {
    const I = P.items.map(([v, lab, t0, col], i) => ({ t0, x: (i - (P.items.length - 1) / 2) * 3.9,
      V: add(label(THREE, v, { size: 190, color: '#ffffff', glow: hex(col), h: 1.25 })), L: add(label(THREE, lab, { size: 46, color: hex(col), h: .27 })) }));
    upd = t => { for (const it of I) { const o = fin(t, it.t0 - .2), s = 1 + .18 * (1 - ease((t - it.t0 + .2) / .5));
      it.V.scale.set(it.V.userData.ar * 1.25 * s, 1.25 * s, 1); it.V.position.set(it.x, .55, 0); it.L.position.set(it.x, -.55, 0); it.V.material.opacity = it.L.material.opacity = o; } };
  }
  return { scene, camera: cam, bloom: { strength: .5, radius: .4, threshold: .8 },
    update(t) { title.material.opacity = src.material.opacity = fin(t, .1); upd(t); cam.position.set(Math.sin(t * .13) * .35, .3, 12.8); cam.lookAt(0, .3, 0); } };
}; }
