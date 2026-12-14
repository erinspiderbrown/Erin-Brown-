import build from './timeline.mjs';
// sec 12: "Women first ran track at the Olympics in 1928 (+3.9). LA28 (+5.7) is 100 years later (+6.6)"
export default (THREE, ctx) => { globalThis.TL = { appear: [0, 1.2], hud1: 99, la: 5.4, hud2: 6.5, cam: [[0, -20], [3.6, -20], [6.0, 25.5]],
  t2: '1928 → 2028 · 100 YEARS', y2: 1.62 }; return build(THREE, ctx); };
