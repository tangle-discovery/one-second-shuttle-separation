const {chromium}=require('playwright-core'),assert=require('assert/strict')
;(async()=>{
const b=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--enable-unsafe-swiftshader']})
try{for(let [width,height] of [[390,844],[320,568],[1200,820]]){
 const p=await b.newPage({viewport:{width,height}})
 p.on('pageerror',console.error)
 await p.goto('file://'+process.cwd()+'/index.html')
 await p.click('#silent')
 await p.click('[aria-label="Silence LN1"]');await p.click('#one');await p.click('#pin')
 await p.click('[aria-label="Silence LN1"]');await p.click('[aria-label="Silence LT1"]')
 await p.screenshot({path:'review/'+width+'pin2.png'})
 await p.click('#caption')
 for(let [x,y,z] of [[1,'31.0','39.3'],[.402,'12.5','11.4'],[0,'1.0','1.0']]){
 await p.evaluate(x=>{stage.setPointerCapture=()=>{};stage.onpointerdown({clientX:x*innerWidth/1.4,clientY:0})},x)
 let tx=await p.locator('#slice').innerText()
 console.log(width,x,tx)
 assert(tx.includes(y)&&tx.includes(z))
 await p.screenshot({path:'review/'+width+'pair'+x+'.png'})}
 await p.click('#one');await p.click('#burn')
 assert((await p.locator('#caption').innerText()).includes('1.000'))
 await p.screenshot({path:'review/'+width+'crossclock.png'})
 await p.close()
}}finally{await b.close()}
})()
