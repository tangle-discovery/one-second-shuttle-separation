const {chromium}=require('playwright-core'),assert=require('node:assert/strict')
;(async()=>{
const b=await chromium.launch({executablePath:require('child_process').execFileSync('which',['chromium']).toString().trim(),args:['--no-sandbox','--enable-unsafe-swiftshader']})
try{for(let [width,height] of [[390,844],[1200,740],[320,568],[840,720],[1440,900]]){
const p=await b.newPage({viewport:{width,height},hasTouch:true})
const errors=[];p.on('pageerror',e=>errors.push(e))
await p.goto('file://'+process.cwd()+'/index.html')
await p.tap('#burn')
await p.screenshot({path:'review/'+width+'base.png'})
await p.tap('#inspectEdges')
for(let [time,title] of [[0,'root'],[.65,'cuts'],[.93,'last']]){
 await p.evaluate(time=>{
 let v=document.querySelector('#stage')
 v.setPointerCapture=()=>{}
 v.onpointerdown({clientX:time/1.4*innerWidth,clientY:innerHeight/2})
 v.onpointercancel()
 },time)
 assert.match(await p.innerText('#secNote'),new RegExp(time.toFixed(2)))
 await p.screenshot({path:'review/'+width+title+'.png'})
}
await p.tap('#temp');await p.tap('#family')
await p.keyboard.press('Home')
assert.match(await p.innerText('#secNote'),/0.00/)
await p.tap('#inspectEdges');assert.equal(await p.isVisible('#twins'),false)
await p.tap('#silent');await p.tap('[aria-label="Silence LN1"]');await p.tap('#one');await p.tap('#pin')
await p.tap('[aria-label="Silence LN1"]');await p.tap('[aria-label="Silence LT4"]')
await p.screenshot({path:'review/'+width+'picks.png'})
console.log(width,await p.innerText('#caption'),errors)
assert.deepEqual(errors,[]);await p.close()
}}finally{await b.close()}
})()
