const {chromium}=require('playwright-core'),assert=require('assert/strict')
;(async()=>{
const b=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--enable-unsafe-swiftshader']})
try{for(let [width,height] of [[390,844],[1024,768],[360,720]]){
 const p=await b.newPage({viewport:{width,height}})
 p.on('pageerror',console.error)
 await p.goto('file://'+process.cwd()+'/index.html')
 await p.keyboard.press('End')
 for(let y of [.47,.51,.55]){await p.mouse.click(width*.5,height*y);console.log(width,y,await p.locator('#status').innerText())}
 await p.click('#silent')
 for(let j of [1,2,3,4])await p.click('[aria-label="Silence LN'+j+'"]')
 await p.keyboard.press('End')
 await p.screenshot({path:'review/'+width+'cross.png'})
 await p.click('#caption')
 console.log(width,await p.locator('#slice').innerText())
 assert((await p.locator('#slice').innerText()).includes('20.5'))
 await p.screenshot({path:'review/'+width+'gap.png'})
 await p.keyboard.press('Home')
 assert((await p.locator('#slice').innerText()).includes('1.0 in'))
 await p.screenshot({path:'review/'+width+'lug.png'})
 await p.click('#caption');await p.click('#reset')
 await p.close()
}}finally{await b.close()}
})()
