const { chromium } = require('playwright'); const fs=require('fs');
const jobs=JSON.parse(fs.readFileSync('/tmp/og/jobs.json','utf8'));
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1200,height:630},deviceScaleFactor:2});
for(const j of jobs){const p=await ctx.newPage();await p.goto('file://'+j.html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
 const ok=await p.evaluate(()=>document.fonts.check('600 40px Geist'));if(!ok)console.log('FONT MISSING',j.html);
 await p.screenshot({path:j.out});await p.close();}
await b.close();})();
