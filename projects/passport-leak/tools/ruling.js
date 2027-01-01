// Paper card with the exact sentence quoted in the arbitration decision (USADA v. Salazar, 2019).
const {chromium}=require('playwright');
(async()=>{const B=await chromium.launch(),p=await B.newPage({viewport:{width:1080,height:1920}});const g=(w)=>`<i style="width:${w}%"></i>`;
await p.setContent(`<style>*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;background:#6d6459;overflow:hidden;font-family:"Liberation Serif",Tinos,serif}
.p{position:absolute;left:-40px;top:-60px;width:1170px;height:2050px;background:#fbfaf6;transform:rotate(1.4deg);padding:190px 120px;color:#161616}
h1{font-size:50px;text-align:center;line-height:1.3}h2{font-size:38px;font-weight:400;text-align:center;margin:18px 0 70px;color:#444}
i{display:block;height:19px;background:#777;opacity:.42;filter:blur(6px);margin:27px 0;border-radius:6px}
q{display:block;quotes:none;font-size:66px;line-height:1.42;margin:56px 0}mark{background:#ffe75a;padding:4px 2px}b{font-size:42px}</style>
<div class="p"><h1>USADA v. ALBERTO SALAZAR</h1><h2>Arbitration decision, 2019</h2>${g(100)}${g(94)}${g(98)}<b>Nike CEO Mark Parker, email reply, 2009:</b>
<q><mark>"It will be interesting to determine the minimal amount of topical male hormone required to create a positive test."</mark></q>${[97,100,92,99,95,60].map(g).join('')}</div>`);
await p.screenshot({path:'gfx/ruling.png'});await B.close()})();
