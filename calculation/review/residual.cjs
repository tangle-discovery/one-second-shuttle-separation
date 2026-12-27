const {chromium}=require('playwright-core'),assert=require('assert/strict')
;(async()=>{
let b=await chromium.launch({executablePath:process.env.BROWSER||'/usr/bin/chromium',args:['--no-sandbox','--enable-unsafe-swiftshader']})
try{for(let [width,height] of [[390,844],[1200,820]]){
let p=await b.newPage({viewport:{width,height},hasTouch:true,isMobile:true})
p.on('pageerror',console.error)
await p.goto('file://'+process.cwd()+'/index.html')
await p.tap('#burn')
await p.tap('#notes')
await p.evaluate(()=>document.querySelector('#reading').scrollIntoView({block:'center'}))
for(let id of [null,'whichEnd','whichTest','whichEnd']){
 if(id)await p.tap('#'+id)
 console.log(await p.locator('#whichTest').innerText(),await p.locator('#whichEnd').innerText(),await p.locator('#worst').innerText())
}
await p.screenshot({path:'review/error'+width+'.png'})
await p.tap('#worst')
assert.match(await p.locator('#caption').innerText(),/1.150/)
assert.match(await p.locator('#temp').innerText(),/22.2/)
await p.screenshot({path:'review/jump'+width+'.png'})
await p.close()
}}finally{await b.close()}})()
