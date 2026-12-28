const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1664,height:2496}});await p.goto('file://'+__dirname+'/ov.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.t,.r,.n,.s')].map(e=>e.textContent+':'+Math.round(e.getBoundingClientRect().right)+','+Math.round(e.getBoundingClientRect().bottom)).join(' | ')));
for(const [h,o] of [['plate','ov_board'],['board','ov_plate']]){await p.evaluate(h=>{for(const i of['plate','board'])document.getElementById(i).style.visibility=i==h?'hidden':'visible'},h);await p.screenshot({path:o+'.png',omitBackground:true})}
await b.close()})()
