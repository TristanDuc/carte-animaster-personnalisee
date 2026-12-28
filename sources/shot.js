const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:800,height:3200},deviceScaleFactor:2});
p.on('requestfailed',r=>console.log('fail',r.url()));
await p.goto('file://'+__dirname+'/card.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.title,.ab,.stats,.q,.bt')].map(e=>e.className+' '+e.scrollWidth+'/'+e.clientWidth+' '+(e.offsetTop+e.offsetHeight)).join(' | ')));
for(const i of['standard','signed','back'])await p.locator('#'+i).screenshot({path:i+'.png',omitBackground:true});await b.close()})()
