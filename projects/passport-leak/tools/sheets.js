// Redraws the two leaked sheets as sharp 1080x1920 shots. Marks are copied from the owner's screenshots (2f161b42, 88d84618).
// ID numbers and the medical column are left out; every athlete not named in the video is blurred.
const {chromium}=require('playwright');
const S="Passport suspicious: further data is required",L="Likely doping";
const A={hassan:['Hassan','Sifan','NED',[S],'++','15/03/2016'],rupp:['Rupp','Galen','USA',[L],'+++','17/02/2016'],henrik:['Ingebrigtsen','Henrik','NOR',[S,S,L],'++','11/02/2016'],
 kiprop:['Kiprop','Asbel','KEN',[S],'+++','09/02/2016'],jager:['Jager','Evan','USA',[L,S,S],'+++++','09/02/2016'],farah:['Farah','Mohamed','GBR',[L,S],'Now flagged as "Normal" with the last sample','23/11/2015']};
const bl=(w)=>`<span class="b" style="width:${w}px"></span>`;
const css=`*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;background:#8d9196;overflow:hidden;font-family:Carlito,Calibri,Arial,sans-serif}
.p{position:absolute;left:-30px;top:-40px;width:1150px;height:2000px;background:#fff;transform:rotate(-1.6deg);box-shadow:0 0 60px #0006}
table{border-collapse:collapse;width:100%;font-size:35px}td,th{border:1.5px solid #cfd4da;padding:15px 18px;text-align:left;height:104px;vertical-align:middle}
th{background:#d9e1f2;font-size:31px}tr:nth-child(odd) td{background:#f7f7f7}.b{display:inline-block;height:26px;background:#6b7078;opacity:.45;filter:blur(8px);border-radius:6px}
.red{background:#f19c99!important}.hi td{font-weight:700;font-size:41px;border-top:5px solid #111;border-bottom:5px solid #111;height:210px;line-height:1.25}.dim td{opacity:.6}`;
function a(k){const o=['hassan','rupp','henrik','kiprop','jager','farah'];let r='',n=0;const W=[[150,520],[190,430],[120,560],[170,300]];
 const blur=()=>{const w=W[n++%4];return `<tr class="dim"><td>${bl(w[0])}</td><td class="${n%3==0?'red':''}">${bl(w[1])}</td></tr>`};
 for(let i=0;i<6;i++)r+=blur();
 const row=x=>{const v=A[x],hi=x==k;return `<tr class="${hi?'hi':''}"><td>${v[0]}<br>${v[1]} · ${v[2]}</td><td class="${v[3].includes(L)?'red':''}">${v[3].map(s=>s).join('; ')}</td></tr>`};
 if(k=='all'){r='';for(const x of o){r+=blur()+row(x)}}else{r+=row(k);for(let i=0;i<9;i++)r+=blur()}
 return `<div class="p"><div style="padding:90px 60px 0"><table><tr><th style="width:320px">Athlete</th><th>Hematological Expert report opinion</th></tr>${r}</table></div></div>`}
function b(k){let r='',n=0;const blur=()=>{n++;return `<tr class="dim"><td>${bl(140+n*37%90)}</td><td style="text-align:center">${bl(60+n*53%50)}</td></tr>`};
 for(let i=0;i<6;i++)r+=blur();const v=A[k];
 r+=`<tr class="hi"><td>${v[0]}<br>${v[1]} · ${v[2]}</td><td style="text-align:center;${v[4][0]=='+'?'font-size:88px;letter-spacing:8px;color:#b3261e':'font-size:46px'}">${v[4]}</td></tr>`;for(let i=0;i<9;i++)r+=blur();
 return `<div class="p"><div style="padding:90px 60px 0"><table><tr><th style="width:400px">Athlete</th><th style="background:#fff2cc">Priority Level (+ to +++)</th></tr>${r}</table></div></div>`}
(async()=>{const B=await chromium.launch(),p=await B.newPage({viewport:{width:1080,height:1920}});
 const go=async(n,h)=>{await p.setContent(`<style>${css}</style>${h}`);await p.screenshot({path:`gfx/${n}.png`})};
 await go('sheetA_all',a('all'));for(const k in A)await go('sheetA_'+k,a(k));for(const k of ['jager','rupp','kiprop','farah','henrik','hassan'])await go('sheetB_'+k,b(k));await B.close()})();
