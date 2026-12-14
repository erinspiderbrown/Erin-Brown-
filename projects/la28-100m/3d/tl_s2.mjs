import build from './timeline.mjs';
export default (THREE, ctx) => { globalThis.TL = {}; return build(THREE, ctx); };
