const {chromium}=require('playwright-core'),assert=require('assert/strict')
;(async()=>{
const b=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--enable-unsafe-swiftshader']})
try{for(let [width,height] of [[1200,730],[390,844],[360,720]]){
 const p=await b.newPage({viewport:{width,height}})
 p.on('pageerror',console.error)
 await p.goto('file://'+process.cwd()+'/index.html')
 await p.mouse.click(width*.71,height*.52)
 console.log(width,await p.locator('#status').innerText())
 await p.click('#silent')
 const hit=k=>p.click('[aria-label="Silence '+k+'"]')
 await hit('LN1');await p.click('#one');await p.click('#pin')
 let a=await p.locator('#caption').innerText()
 await hit('LN1');await hit('LT1')
 let c=await p.locator('#caption').innerText()
 console.log(width,a,c)
 assert(c.includes('1.000 s')&&c.includes('LN1')&&c.includes('pinned'))
 await p.screenshot({path:'review/'+width+'pinned.png'})
 if(width==1200){
 await p.setViewportSize({width:1200,height:630})
 await p.addStyleTag({content:'header,footer,nav,#notes,#caption,#flight{display:none!important}'})
 await p.screenshot({path:'ghost.png'})}
 await p.close()
}}finally{await b.close()}
})()
