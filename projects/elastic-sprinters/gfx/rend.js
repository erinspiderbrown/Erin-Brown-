const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const [s,w,h,dur,out]=process.argv.slice(2);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:+w,height:+h}});
p.on('console',m=>console.log('PAGE',m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://127.0.0.1:8765/projects/elastic-sprinters/gfx/scenes.html?s=${s}&w=${w}&h=${h}`);
await p.waitForFunction('window.ready===true',{timeout:20000});await p.evaluate(()=>document.fonts.ready);
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-crf','12','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],{stdio:['pipe','inherit','inherit']});
const N=Math.round(+dur*30);
for(let i=0;i<N;i++){await p.evaluate(t=>window.go(t),i/30);const buf=await p.screenshot({type:'png'});ff.stdin.write(buf);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',out);})();
