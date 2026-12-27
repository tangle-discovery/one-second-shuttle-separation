const {chromium}=require('playwright-core')
;(async()=>{
const b=await chromium.launch({executablePath:'/usr/bin/chromium', args:['--no-sandbox','--enable-unsafe-swiftshader']})
try{
let p=await b.newPage({viewport:{width:1200,height:740},offline:true})
p.on('pageerror',console.log);p.on('request',r=> console.log(r.url().split('/').pop()))
await p.goto('file://'+process.cwd()+'/index.html')
p.setDefaultTimeout(3000)
const shot=async n=>{await p.screenshot({path:__dirname+'/'+n+'.png'});console.log(n, (await p.locator('body').innerText()).replace(/\n/g,' ').slice(0,590))}
await shot('whole');await p.mouse.move(170,410);await p.mouse.down();await p.mouse.move(900,410);await p.mouse.up();await shot('open')
await p.keyboard.press('Home');await p.locator('#burn').click();await p.mouse.move(802,391);await p.mouse.down();await shot('late');await p.mouse.move(244,412);await shot('early');await p.mouse.up()
await p.locator('#silent').click();const hit=id=>p.locator('[aria-label="Silence '+id+'"]').click()
await hit('LN1');await p.locator('#one').click();await shot('nose');await p.locator('#pin').click();await hit('LN1');await hit('LT4');await shot('tail');await p.locator('#caption').click();await shot('gap')
await p.mouse.move(343,371);await p.mouse.down();await shot('back');await p.mouse.up()
await p.setViewportSize({width:390,height:844});await p.locator('#one').click();await shot('phone');await p.locator('#example').click();await p.keyboard.press('End');await shot('example')
await p.locator('#notes').click();await shot('notes')
}finally{await b.close()}
})()
