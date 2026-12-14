import build from './coliseum.mjs';
// ending: day card already up; rounds land on "One day, three rounds, one champion" (+6.5, +7.3, +8.4 s)
export default (THREE, ctx) => { globalThis.COL = { T: 7.4, RT: [7.4 + 6.4, 7.4 + 7.3, 7.4 + 8.3] }; return build(THREE, ctx); };
