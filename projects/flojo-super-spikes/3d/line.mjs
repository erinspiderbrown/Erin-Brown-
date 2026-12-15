// 8a–9a: OUR MATH (illustration, not a prediction): time × (1 − gain). Women 100 0.90 % / top-20 1.10 %, 200 0.88 % / 1.17 % (Mason et al. 2023).
// proj: 10.49 -> 10.40 -> 10.37 ; 21.34 -> 21.15 -> 21.09.  legal: 10.61 (wind-legal) -> 10.49.  worst: 10.72 (model) -> 10.60.
import { fonts, cues, label, ease, fin, win, stage, at, bar, GOLD, CYAN, MAG, GREY } from './lib.mjs';
const CFG = {
  proj: c => [{ t0: 0, t1: c.h34 - .3, hi: 10.55, lo: 10.30, title: 'FLO-JO 100M + SUPER SPIKE BOOST', steps: [['10.49', c.w49, ''], ['10.40', c.p40, '−0.90%'], ['10.37', c.p37, '−1.10% (TOP 20)']],
               refs: [['THOMPSON-HERAH 10.54', 10.54, -1.2]] },
              { t0: c.h34 - .2, t1: 99, hi: 21.45, lo: 21.00, title: 'FLO-JO 200M + SUPER SPIKE BOOST', steps: [['21.34', c.h34, ''], ['21.15', c.p15, '−0.88%'], ['21.09', c.p09, '−1.17% (TOP 20)']],
               refs: [['JACKSON 21.41', 21.41, -1.2]] }],
  legal: c => [{ t0: 0, t1: 99, hi: 10.66, lo: 10.41, title: 'HER WIND-LEGAL 10.61 + BOOST', steps: [['10.61', c.l61, 'WIND +1.2 · LEGAL'], ['10.49', c.p49, '−1.10% (TOP 20)']],
               refs: [['HER WR 10.49 · 0.0 WIND', 10.49, -1.2], ['JEFFERSON-WOODEN 10.61', 10.61, -1.75]] }],
  worst: c => [{ t0: 0, t1: 99, hi: 10.76, lo: 10.51, title: 'IF THE 10.49 WAS REALLY ~10.72', steps: [['10.72', c.m72, 'MODEL ESTIMATE'], ['10.60', c.p60, '−1.10% (TOP 20)']],
               refs: [['FRASER-PRYCE 10.60', 10.60, -1.2], ['JEFFERSON-WOODEN 10.61', 10.61, -1.75]] }],
};
export function build(mode) { return async function (THREE, { W, H }) {
  await fonts(); const C = await cues(mode);
  const { scene, cam } = stage(THREE, W, H); const add = s => (scene.add(s), s);
  const LY = -.55, math = add(label(THREE, 'OUR MATH · NOT A PREDICTION', { size: 46, font: 'MONO', color: MAG, h: .26 })); math.position.set(0, 2.6, 0);
  const P = CFG[mode](C).map(p => {
    const X = v => -3.9 + (p.hi - v) / (p.hi - p.lo) * 7.8;
    const o = { p, X, title: add(label(THREE, p.title, { size: 60, h: .35 })), line: add(bar(THREE, 0x8d9ab0, { h: .05, d: .05 })),
      ends: [p.hi, p.lo].map(v => add(label(THREE, v.toFixed(2), { size: 38, font: 'MONO', color: '#5f6d84', h: .21 }))),
      refs: p.refs.map(([s, v, y]) => ({ v, y, tk: add(bar(THREE, 0xffffff, { h: 1, d: .04 })), L: add(label(THREE, s, { size: 44, color: '#ffffff', h: .26 })) })),
      vals: p.steps.map(([s]) => add(label(THREE, s, { size: 130, color: GOLD, glow: GOLD, h: .82 }))),
      tags: p.steps.map(([, , tg]) => tg ? add(label(THREE, tg, { size: 48, font: 'MONO', color: CYAN, h: .26 })) : null),
      ghost: add(label(THREE, p.steps[0][0], { size: 44, font: 'MONO', color: GREY, h: .25 })),
      stem: add(bar(THREE, 0xffc83d, { h: 1, d: .06 })) };
    o.line.scale.x = 8.0; return o; });
  return { scene, camera: cam, bloom: { strength: .5, radius: .4, threshold: .8 },
    update(t) {
      math.material.opacity = fin(t, .2);
      for (const o of P) { const { p, X } = o, vis = win(t, p.t0, p.t1);
        o.title.position.set(0, 3.05, 0); o.title.material.opacity = vis; o.line.position.set(0, LY, 0); o.line.material.opacity = vis;
        o.ends.forEach((E, i) => { E.position.set(X([p.hi, p.lo][i]), LY - .32, 0); E.material.opacity = .9 * vis; });
        for (const R of o.refs) { R.tk.scale.set(.04, Math.abs(R.y - LY) - .15, 1); R.tk.position.set(X(R.v), (R.y + LY) / 2 + .05, 0); R.tk.material.opacity = .6 * vis;
          R.L.position.set(Math.max(-4.1 + R.L.scale.x / 2, Math.min(4.1 - R.L.scale.x / 2, X(R.v))), R.y - .12, 0); R.L.material.opacity = vis * fin(t, p.t0 + .4); }
        let v = +p.steps[0][0], k = 0;
        p.steps.forEach(([s, t0], i) => { if (i) { const g = ease((t - t0) / 1.1); v += (+s - +p.steps[i - 1][0]) * g; if (t > t0 + .55) k = i; } });
        const x = X(v), on = vis * fin(t, p.steps[0][1] - .3);
        o.vals.forEach((V, i) => { V.position.set(Math.max(-3.4, Math.min(3.4, x)), 1.55, .1); V.material.opacity = on * (i === k ? 1 : 0); });
        o.tags.forEach((T, i) => { if (!T) return; T.position.set(Math.max(-4.1 + T.scale.x / 2, Math.min(4.1 - T.scale.x / 2, x)), .85, .1); T.material.opacity = on * (i === k ? 1 : 0); });
        o.ghost.position.set(X(+p.steps[0][0]), LY + .45, 0); o.ghost.material.opacity = .8 * on * fin(t, p.steps[1][1] + .2);
        o.stem.scale.set(.05, .95, 1); o.stem.position.set(x, LY + .5, 0); o.stem.material.opacity = on; }
      cam.position.set(Math.sin(t * .12) * .3, .3, 12.8); cam.lookAt(0, .3, 0);
    } };
}; }
export default build('proj');
