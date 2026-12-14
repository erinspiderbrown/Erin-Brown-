import build from './coliseum.mjs';
export default (THREE, ctx) => { globalThis.COL = { T: 0, RT: [13.5, 15.3, 17.2] }; return build(THREE, ctx); };
