// Render a three.js scene module to an MP4 (no AI, fully procedural 3D).
// usage: node editor/three3d/render3d.js <scene.mjs> <W> <H> <seconds> <out.mp4> [fps=30]
// Needs three@0.160 installed: npm i three@0.160.0 in THREE_DIR (env, default: this folder's node_modules parent).
// env: SUB=3 averages sub-frames for real motion blur (default 1 = off), MSAA (default 4), T0 = start time.
// A scene module exports  default async function (THREE, ctx) -> { scene, camera, update(t), bloom?:{strength,radius,threshold} }.
const { chromium } = require('playwright'); const http = require('http'); const fs = require('fs'); const path = require('path');
const { spawn } = require('child_process');
const [sceneFile, W, H, SEC, OUT, FPS = '30'] = process.argv.slice(2);
const THREE_DIR = process.env.THREE_DIR || path.join(__dirname);
const roots = { '/three/': path.join(THREE_DIR, 'node_modules/three/'), '/scene/': path.dirname(path.resolve(sceneFile)) + '/' };
const html = `<!doctype html><html><head><style>html,body{margin:0;background:#000}</style>
<script type="importmap">{"imports":{"three":"/three/build/three.module.js","three/addons/":"/three/examples/jsm/"}}</script></head><body>
<script type="module">
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import build from '/scene/${path.basename(sceneFile)}';
const W=${W},H=${H};
const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true}); r.setSize(W,H); r.setPixelRatio(1);
r.toneMapping=THREE.ACESFilmicToneMapping; r.outputColorSpace=THREE.SRGBColorSpace; document.body.appendChild(r.domElement);
const s=await build(THREE,{W,H,renderer:r,shot:${JSON.stringify(process.env.SHOT||'')}});
const rt=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:${+process.env.MSAA||4}});
const comp=new EffectComposer(r,rt); comp.addPass(new RenderPass(s.scene,s.camera));
const b=s.bloom||{strength:.9,radius:.6,threshold:.2}; comp.addPass(new UnrealBloomPass(new THREE.Vector2(W,H),b.strength,b.radius,b.threshold));
let bk=null; if(s.dof){ bk=new BokehPass(s.scene,s.camera,{focus:s.dof.focus,aperture:s.dof.aperture,maxblur:s.dof.maxblur}); comp.addPass(bk); }
comp.addPass(new OutputPass());
const upd=s.update; s.update=(t)=>{ upd(t); if(bk&&s.dof){ bk.uniforms.focus.value=s.dof.focus; bk.uniforms.aperture.value=s.dof.aperture; bk.uniforms.maxblur.value=s.dof.maxblur; } };
const SUB=${+process.env.SUB||1},ac=document.createElement('canvas');ac.width=W;ac.height=H;const ax=ac.getContext('2d');
window.frame=async(t)=>{ if(SUB<2){ s.update(t); comp.render(); return r.domElement.toDataURL('image/png'); }
  for(let k=0;k<SUB;k++){ s.update(t+k/SUB*.5/${+FPS}); comp.render(); ax.globalAlpha=1/(k+1); ax.drawImage(r.domElement,0,0); }   // 180-degree shutter
  return ac.toDataURL('image/png'); };
window.ready=true;
</script></body></html>`;
const srv = http.createServer((q, res) => {
  if (q.url === '/' ) { res.setHeader('content-type','text/html'); return res.end(html); }
  for (const [k, d] of Object.entries(roots)) if (q.url.startsWith(k)) {
    const f = path.join(d, decodeURIComponent(q.url.slice(k.length)).split('?')[0]);
    if (!fs.existsSync(f)) break;
    res.setHeader('content-type', f.endsWith('.js')||f.endsWith('.mjs') ? 'text/javascript' : 'application/octet-stream'); return res.end(fs.readFileSync(f));
  }
  res.statusCode = 404; res.end();
}).listen(0, async () => {
  const port = srv.address().port;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: +W, height: +H } }); p.on('console', m => console.log('page:', m.text())); p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto(`http://127.0.0.1:${port}/`); await p.waitForFunction('window.ready===true', null, { timeout: 120000 });
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', FPS, '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', OUT], { stdio: ['pipe', 'inherit', 'inherit'] });
  if (process.env.STILLS) { for (const t of process.env.STILLS.split(',')) { const d = await p.evaluate(t => window.frame(t), +t); fs.writeFileSync(OUT.replace(/\.mp4$/, '') + '_' + t + '.png', Buffer.from(d.split(',')[1], 'base64')); console.log('still', t); } ff.stdin.end(); await b.close(); srv.close(); return; }
  const N = Math.round(+SEC * +FPS);
  for (let i = 0; i < N; i++) {
    const d = await p.evaluate(t => window.frame(t), i / +FPS + (+process.env.T0 || 0));
    ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'));
    if (i % 30 === 0) console.log('frame', i, '/', N);
  }
  ff.stdin.end(); ff.on('close', async () => { await b.close(); srv.close(); console.log('done', OUT); });
});
