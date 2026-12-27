const {chromium}=require('playwright-core');
(async()=>{let browser=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
let p=await browser.newPage({viewport:{width:1224,height:704}});
await p.goto('file:///path/to/page/index.html');
let m=p.mouse;for await (const line of require('readline').createInterface({input:process.stdin})){
for(let item of line.split(' ')){
let [op,x,y,n,v]=item.split(',');
if(op==='ss')await p.screenshot({path:'review/visit18/'+x+'.png'});
if(op==='c')await m.click(+x,+y);
if(op==='m')await m.move(+x,+y,{steps:+n||1});
if(op==='d')await m.down();
if(op==='u')await m.up();
if(op==='k')await p.keyboard.press(x);
if(op==='w')await p.waitForTimeout(+x);
if(op==='scroll')await m.wheel(0,+x);
}console.log('ready');} await browser.close();})();
