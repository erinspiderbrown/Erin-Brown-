// Data scenes for "Can you beat 0.1 seconds?". Every number is from ../research.md (sources in the comments of CFG).
// Kinds: 'bars' (horizontal bars that grow on a cue), 'meter' (one value sliding along a scale), 'big' (big numbers), 'list' (rows of text on cues).
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, MAG, GREY } from './lib.mjs';
const RED = 0xff3b3b, GRN = 0x39ff88, CY = 0x3df2ff, GD = 0xffc83d, GR = 0x55657e, MG = 0xff2bd6;
const hex = c => '#' + c.toString(16).padStart(6, '0');
export const CFG = {
  // World Athletics TR 16.6: a block push < 0.100 s after the gun is a false start (UKA 2026-28 officials' rules; see research.md)
  line: c => ({ kind: 'meter', title: 'THE FALSE-START LINE', src: 'BLOCK SENSORS TIME YOUR PUSH FROM THE GUN', lo: 0, hi: 0.2, fmt: v => v.toFixed(3) + ' S', col: RED,
    steps: [[0, 0, 'THE GUN'], [0.1, c.line, 'UNDER 0.100 = FALSE START']] }),
  // Before 2003: own second chance; 2003-09: first false start warns the field (SI Vault 2011); vote Aug 2009, one-and-out from Jan 1, 2010 (LetsRun 2009)
  rules: c => ({ kind: 'list', title: 'THE FALSE-START RULE', src: 'WORLD ATHLETICS · HOW IT CHANGED',
    rows: [['BEFORE 2003', 'EVERY RUNNER GOT A 2ND CHANCE', c.a, GR], ['2003–2009', '1ST FALSE START WARNS THE FIELD', c.b, GD], ['SINCE 2010', 'ONE AND DONE', c.c, RED]] }),
  // Christie 0.086, Atlanta 1996 final (Roanoke Times); Allen 0.099, Eugene 2022 110mH final (Cronkite News, NFL.com)
  christie: c => ({ kind: 'big', title: 'LINFORD CHRISTIE · 1996 OLYMPIC FINAL', src: 'HIS SECOND FALSE START · REACTION TIME', items: [['0.086', 'SECONDS', c.t, RED]] }),
  dqs: c => ({ kind: 'bars', title: 'DISQUALIFIED', src: 'REACTION TIME · SECONDS', lo: 0.05, hi: 0.11, fmtv: v => v.toFixed(3),
    rows: [['CHRISTIE · 1996 OLYMPIC FINAL', 0.086, .3, RED], ['ALLEN · 2022 WORLDS FINAL', 0.099, c.al, RED], ['THE LINE', 0.100, c.al + .9, GR]], tag: ['0.001 UNDER THE LINE', c.one] }),
  // Pain & Hibbs 2007 (J Sports Sci, PMID 17127583): 9 sprinters; 5 averaged < 100 ms in at least one condition; 20% of starts < 100 ms in the first two conditions
  lab: c => ({ kind: 'big', title: '2007 LAB STUDY · 9 SPRINTERS', src: 'PAIN & HIBBS 2007 · J SPORTS SCI',
    items: [['5 OF 9', 'AVERAGED UNDER 0.100', c.five, CY], ['1 IN 5', 'STARTS UNDER THE LINE', c.one, RED]] }),
  // Brosnan et al. 2017 (PMID 27351870): Worlds/Europeans 1999-2014; threshold should be 115 ms (men), 119 ms (women)
  raise: c => ({ kind: 'big', title: '2017 STUDY: RAISE THE LINE TO', src: 'BROSNAN ET AL. 2017 · 15 YEARS OF CHAMPIONSHIP STARTS',
    items: [['0.115', 'MEN', c.men, GD], ['0.119', 'WOMEN', c.women, GD]] }),
  // Lipps et al. 2011 (PLoS One): Beijing 2008, 425 sprinters; men 166 ms, women 189 ms
  beijing: c => ({ kind: 'bars', title: 'AVERAGE REACTION · BEIJING 2008', src: '425 SPRINTERS · LIPPS 2011', lo: 0, hi: 0.2, fmtv: v => v.toFixed(3),
    rows: [['MEN', 0.166, c.men, CY], ['WOMEN', 0.189, c.women, MG], ['THE LINE', 0.100, c.women + .9, RED]] }),
  // Berlin 2009 final: Bolt 0.146 (9.58), Gay 0.144 (9.71), official results
  berlin: c => ({ kind: 'bars', title: 'BERLIN 2009 · 100 M FINAL', src: 'REACTION TIME · OFFICIAL RESULTS', lo: 0.1, hi: 0.16, fmtv: v => v.toFixed(3),
    rows: [['TYSON GAY · 9.71', 0.144, c.gay, GR], ['USAIN BOLT · 9.58 WR', 0.146, c.bolt, GD]], tag: ['BOLT WON BY 0.13 S', c.won] }),
  // Paris 2024 final reactions (FloTrack): Kerley 0.108 fastest, Lyles & Tebogo 0.178 joint-slowest; Lyles 9.784 vs Thompson 9.789
  paris: c => ({ kind: 'bars', title: 'PARIS 2024 · 100 M FINAL', src: 'REACTION TIME · SECONDS', lo: 0.08, hi: 0.19, fmtv: v => v.toFixed(3),
    rows: [['FRED KERLEY · FASTEST', 0.108, c.kerley, GR], ['LETSILE TEBOGO', 0.178, c.slow - .3, GR], ['NOAH LYLES · WON', 0.178, c.slow, GD]], tag: ['LYLES WON BY 0.005 S', c.won] }),
  // Tønnessen et al. 2013 (PMID 22739331): 1,319 World Championship sprinters 2003-09; reaction explained 8.5% (men) / 10.8% (women) of 100 m variance
  share: c => ({ kind: 'big', title: 'HOW MUCH REACTION EXPLAINS', src: '1,319 WORLD CHAMPS SPRINTERS · TØNNESSEN 2013', items: [['~9–11%', 'OF THE DIFFERENCE IN 100 M TIMES', c.pct, CY]] }),
  // calc: 0.18 - 0.12 = 0.06 s; 0.06 / 0.005 (Paris winning margin) = 12
  margin: c => ({ kind: 'big', title: '0.12 VS 0.18 REACTION', src: 'MY MATH · PARIS 2024 MARGIN 0.005 S',
    items: [['0.06 S', 'DIFFERENCE', c.six, GD], ['12×', 'THE PARIS WINNING MARGIN', c.twelve, RED]] }),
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
  } else if (P.kind === 'list') {
    const R = P.rows.map(([a, b, t0, col], i) => ({ t0, y: 1.6 - i * 1.45, A: add(label(THREE, a, { size: 96, color: '#ffffff', glow: hex(col), h: .62 })),
      B: add(label(THREE, b, { size: 50, color: hex(col === GR ? 0x9fb0c8 : col), h: .3 })) }));
    upd = t => { for (const r of R) { const o = fin(t, r.t0 - .1, .3), dx = (1 - ease((t - r.t0 + .1) / .45)) * -.4;
      r.A.position.set(dx, r.y + .2, 0); r.B.position.set(dx, r.y - .42, 0); r.A.material.opacity = r.B.material.opacity = o; } };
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
