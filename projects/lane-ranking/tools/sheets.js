// Printed-paper graphics (1080x1920): default meet seeding, and the 2023 lane-draw change. usage: node tools/sheets.js
const {chromium}=require('playwright');
const css=`@font-face{font-family:I;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf)}@font-face{font-family:I;font-weight:700;src:url(file:///usr/share/fonts/opentype/inter/Inter-Bold.otf)}
body{margin:0;width:1080px;height:1920px;background:#7d3a2c;background-image:repeating-linear-gradient(90deg,#8f4030 0 214px,#e9e3da 214px 222px);font-family:I;position:relative;overflow:hidden}
.p{position:absolute;left:90px;top:250px;width:900px;box-sizing:border-box;padding:46px 54px;background:#fbfaf5;color:#1b1b1b;transform:rotate(-1.6deg);box-shadow:0 26px 60px rgba(0,0,0,.55)}
h1{font-size:50px;margin:0 0 4px;letter-spacing:-1px}h2{font-size:29px;font-weight:400;color:#666;margin:0 0 20px}
.r{display:flex;justify-content:space-between;font-size:45px;padding:11px 14px;border-top:2px solid #d9d6cc;position:relative}.r b{width:230px}
.c:after{content:"";position:absolute;inset:-3px -12px;border:7px solid #d2281e;border-radius:50%/60%;transform:rotate(.3deg)}.y{background:#ffef8a}`;
const row=(a,b,k='')=>`<div class="r ${k}"><b>${a}</b><span>${b}</span></div>`;
const P={gs_sheet:`<div class=p><h1>HEAT SHEET</h1><h2>Where the software puts you by default</h2>${['7th fastest','5th fastest','3rd fastest','FASTEST','2nd fastest','4th fastest','6th fastest','8th fastest'].map((x,i)=>row('Lane '+(i+1),x,i==0||i==7||i==6&&0?'c':i==3?'y':'')).join('')}</div>`,
gs_draw:`<div class=p><h1>200 M LANE DRAW</h1><h2>Lanes the top seeds can get</h2><div style="font-size:36px;font-weight:700;margin:22px 0 8px">BEFORE 2023</div>${row('Top 4','3, 4, 5, 6')}<div style="font-size:36px;font-weight:700;margin:52px 0 8px">SINCE 2023</div>${row('Top 3','5, 6, 7','y c')}</div>`};
(async()=>{const b=await chromium.launch();const g=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});const fs=require('fs');
for(const k in P){const f=process.cwd()+'/work/'+k+'.html';fs.writeFileSync(f,`<meta charset=utf8><style>${css}</style>${P[k]}`);await g.goto('file://'+f);await g.waitForTimeout(300);await g.screenshot({path:`broll/${k}.jpg`,type:'jpeg',quality:94})}await b.close()})();
