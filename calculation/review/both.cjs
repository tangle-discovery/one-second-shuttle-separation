const {chromium}=require('playwright-core');(async()=>{let b=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--enable-unsafe-swiftshader']});try{for(let [width,height] of [[1200,730],[390,844]]){
 let p=await b.newPage({viewport:{width,height}});p.on('pageerror',e=>console.error(e));await p.goto('file://'+process.cwd()+'/index.html');await p.click('#silent')
 const shot=f=>p.screenshot({path:'review/'+width+f+'.png'})
 await shot('open')
 await p.click('button[aria-label="Silence LT1"]');await p.click('#one');await shot('one')
 await p.click('button[aria-label="Silence LT2"]');await p.click('#one');await shot('two')
 console.log(width,await p.locator('#compare').innerText());await p.click('#reset');await p.click('#startState');await p.click('#burn');await shot('hold')
 await p.close()}}finally{await b.close()}})()
