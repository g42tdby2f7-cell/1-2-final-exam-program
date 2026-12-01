const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const [,,dir]=process.argv;const b=await chromium.launch();const p=await b.newPage();
for(const [s,lab] of [['q','문제지'],['a','채점기준표']]){
await p.goto('file://'+dir+'/exam_'+s+'.html');await p.waitForTimeout(400);
const rep=await p.evaluate(()=>{const r=[];document.querySelectorAll('.page').forEach((pg,i)=>{
 pg.querySelectorAll('.col').forEach((c,j)=>{if(c.scrollHeight>c.clientHeight+1)r.push(`p${i+1}c${j} over ${c.scrollHeight-c.clientHeight}`); else r.push(`p${i+1}c${j} free ${c.clientHeight-[...c.children].reduce((a,e)=>a+e.offsetHeight,0)}`)});
 pg.querySelectorAll('.sp').forEach((sp,k)=>{if(sp.scrollHeight>sp.clientHeight+2)r.push(`p${i+1} sp${k} OVER ${sp.scrollHeight-sp.clientHeight}`); if(sp.clientHeight<30)r.push(`p${i+1} sp${k} small ${sp.clientHeight}`)})});return r});
console.log(s,rep.join(' | '));
await p.pdf({path:dir+'/2026_정보(데이터과학)_2회고사_전범위모의_'+lab+'.pdf',preferCSSPageSize:true,printBackground:true});}
await b.close()})();
