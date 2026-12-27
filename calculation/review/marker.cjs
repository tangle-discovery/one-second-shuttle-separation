const {chromium}=require('playwright-core');(async()=>{let b=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--enable-unsafe-swiftshader']});try{for(let [width,height] of [[1920,1080],[390,844]]){
 let p=await b.newPage({viewport:{width,height}});await p.goto('file://'+process.cwd()+'/index.html');await p.click('#burn')
 let r=await p.locator('#plot').boundingBox()
 for(let t of [.646,.22,1.10]){
 await p.mouse.move(r.x+r.width*t/1.4,r.y+.5*r.height);await p.mouse.down()
 let now=await p.locator('#caption b').textContent()
 console.log(width,t,now,await p.locator('#status').textContent())
 if(Math.abs(parseFloat(now)-t)>.005)throw Error('clock missed')
 await p.mouse.up()}
 await p.close()}}finally{await b.close()}})()
