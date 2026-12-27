const {chromium}=require('playwright-core'),fs=require('fs'),cp=require('child_process'),path=require('path')
process.chdir(path.dirname(__dirname))
const quick=process.argv.includes('--proof'),fps=24,dir=quick?'frames-proof':'frames',ff=args=>cp.execFileSync('ffmpeg',['-y','-loglevel','error',...args])
fs.mkdirSync(dir,{recursive:true})
;(async()=>{
const b=await chromium.launch({executablePath:process.env.CHROMIUM||cp.execFileSync('which',['chromium']).toString().trim(),args:['--no-sandbox','--enable-unsafe-swiftshader']})
try{
const p=await b.newPage({viewport:{width:1200,height:630},deviceScaleFactor:2})
p.on('pageerror',e=>{throw e})
await p.goto('file://'+path.resolve(process.env.PAGE||'index.html'))
await p.addStyleTag({content:'header,footer,nav,#notes,#caption,#flight>*:not(#slice){display:none!important}'})
await p.screenshot({path:'start.png',scale:'css'})
await p.addStyleTag({content:'body{background:#eae8e4}'})
await p.screenshot({path:'whole-light.png',scale:'css'})
await p.evaluate(()=>{silent.click();document.querySelector('[aria-label="Silence LN1"]').click();one.click()})
await p.addStyleTag({content:'body{background:#07080a}#stage{transform:translateY(-3%) scale(1.42) rotate(57deg)}'})
await p.screenshot({path:'ghost.png',scale:'css'})
await p.setViewportSize({width:540,height:675})
await p.reload()
await p.addStyleTag({content:`
header,footer,nav,#notes,#caption,#flight>*:not(#slice){display:none!important}
#stage{transform:translateY(1%)}
.wide #stage{transform:translateY(6%) scale(1.28)}
#plot{bottom:22%;height:9%}
#copy{position:fixed;inset:0;pointer-events:none;letter-spacing:-.025em;text-align:center}
#topic,#read,#sub,#label{position:absolute;left:4%;width:92%}
#label{font:15px monospace;color:#ffb466;letter-spacing:.08em;top:5%;text-transform:uppercase}
#topic{top:10%;font-size:36px;letter-spacing:-.045em;line-height:1.05}
#read{bottom:11%;font:27px monospace;color:#ffb466;letter-spacing:-.055em}
#sub{bottom:5%;font-size:20px;color:#e4e7eb}
#stamp{position:absolute;right:12%;top:23%;color:white;text-align:right;font:25px monospace}
#stamp small{font:15px monospace;letter-spacing:0}
.wide #stamp{top:39%;right:4%;font-size:21px}
.wide #stamp small{width:98px;white-space:normal}
#slice.two{top:19%;width:94%}#slice.two section{margin:0}#slice.two section div{margin-bottom:10px}
#slice.two small{font-size:15px}#slice.two strong{font-size:21px}
#slice.two svg{max-height:18vh;margin:5px auto}
#slice p{display:none}
#bar{position:absolute;width:100%;height:4px;bottom:0;background:#ffb466;transform-origin:left}
`})
await p.evaluate(()=>{
 document.body.insertAdjacentHTML('beforeend','<div id="copy"><div id="label"></div><div id="topic"></div><div id="stamp"></div><div id="read"></div><div id="sub"></div><div id="bar"></div></div>')
 const $=s=>document.querySelector(s)
 window.seek=x=>{let c=$('#stage');c.setPointerCapture=()=>{};c.onpointerdown({clientX:540*x/1.4,clientY:0})}
 window.shoot=s=>{
 let key=s<2?'outside':s<9?'cut':s<13?'LN1':s<14.5?'LT4':s<18?'both':'four'
 if(window.last!==key){
  if(key==='cut')$('#burn').click()
  else if(key==='both'){
   $('#silent').click();$('#reset').click()
   const hit=x=>$('[aria-label="Silence '+x+'"]').click()
   hit('LN1');$('#one').click();$('#pin').click();hit('LN1');hit('LT4');$('#caption').click()
  }else if(key==='four'){
   $('#silent').click();$('#reset').click();$('#example').click()
   if(!document.body.classList.contains('detail'))$('#caption').click()
  }
  else if(key!=='outside'){$('#silent').click();$('#reset').click();$('#pin').click();$('[aria-label="Silence '+(key==='end'?'LT4':key)+'"]').click()}
  window.last=key}
 const say=(a,b,c,d,e='')=>{for(let [i,v] of Object.entries({label:a,topic:b,read:c,sub:d,stamp:e}))$('#'+i).innerHTML=v}
 if(key==='outside'){
 let c=$('#stage');c.setPointerCapture=()=>{};if(!window.first){c.onpointerdown({clientX:0,clientY:0});window.first=true}
 c.onpointermove({clientX:243*Math.min(1,s/1.76)})
 say('Space Shuttle  /  separation','Sixteen little motors.','Two spent boosters.','What if one stayed silent?')
 }else if(key==='cut'){
 let t=s<6?Math.min(.646,(s-2)*.25):s<7.5?.646-(s-6)*(.646/1.5):Math.min(1.4,s-7.5)
 seek(t)
 let pct=$('#status').textContent.split('·').at(-1).trim().replace(' of push delivered','').replace(' of push','')
 say('Separation motor  /  hot test',s<4.625?'Watch the slots widen.':s<6?'The main burn ends.':s<7.5?'Run it backwards.':'Once at real speed.',
 s<4.625?'1/4 speed':s<6?'20.9% of push remains':s<7.5?'Rewind':'Real speed',
 s<4.625?'Two shapes fit the test. This is one.':s<6?'The test clock stops counting the main burn.':s<7.5?'The fuel comes back.':'Now pull back to the boosters.',
 t.toFixed(3)+' s<small>'+pct+' delivered</small>')
 }else if(key==='both'){
 let t=Math.max(0,Math.min(1,1-(s-15)/1.55))
 seek(t)
 say('Left booster  /  model · '+t.toFixed(2)+' s',s<15.5?'Less room at one second.':s<16.55?'Rewind to release.':'One inch in every case.',
 s<16.55?'Tail loss above · Nose below':'All single losses tie',
 s<16.55?'Compare the space between the surfaces.':'The closest gap was there at the start.')
 }else if(key==='four'){
 let t=Math.min(.614,.06+(s-18)*.170)
 seek(t)
 say('Right nose out  /  +15° · draw 2482 · '+t.toFixed(3)+' s',s<21.28?'Four nose motors silent.':'One model touches.',
 s<21.28?s<19.5?'Same draw · Two air loads':'The nearest fitting changes':'32 contacts vs 4',
 s<21.28?s<19.5?'Only the air correction changes.':'Watch the dot move from tank to booster.':'In 5,000 trials each. No safe count established.')
 }else{
 let t=key==='LN1'?Math.min(1,(s-9)*.48):key==='LT4'?1:Math.max(0,1-(s-16)*.8)
 seek(t)
 let g=$('#caption').innerText.split('·').at(1).split('in')[0].trim()
 let travel=$('#compare strong').textContent
 say('Shuttle separation  /  model · +15° slip',key==='LN1'?'One nose motor silent.':key==='LT4'?'Left tail four instead.':'Closest at release.',
 key==='end'?'All single losses tied':(key==='LN1'?'Nose':'Tail')+' travel lost  '+travel,
 key==='LN1'?'Blue shows the healthy path. Jets illustrative.':key==='LT4'?'Least room in 1,837 of 2,000 trials at 1 s.':'A one-inch minimum gives no safe count.',
 t.toFixed(2)+' s<small>Gap now<br>'+g+' in</small>')
 }
 $('#bar').style.transform='scaleX('+s/24+')'
 }
})
let k=Number(process.env.FROM||0)
for(let i=k;i<24*fps;i+=quick?fps:1){
 await p.evaluate(s=>shoot(s),i/fps)
 await p.screenshot({path:dir+'/'+String(k++).padStart(4,'0')+'.png'})
 if(i%fps===0)console.log(i/fps)
}
}finally{await b.close()}
if(quick)ff(['-i','frames-proof/%04d.png','-vf','scale=258:-2,tile=6x4:padding=4','-frames:v','1','-q:v','2','proof.jpg'])
else{
ff(['-framerate','24','-i','frames/%04d.png','-frames:v','576','-an','-c:v','libx264','-threads','4','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','film.mp4'])
fs.copyFileSync('frames/0000.png','film.png')
ff(['-i','film.mp4','-an','-c:v','libvpx-vp9','-crf','28','-b:v','0','-threads','4','-row-mt','1','-speed','4','film.webm'])
}
})().catch(e=>{console.error(e);process.exitCode=1})
