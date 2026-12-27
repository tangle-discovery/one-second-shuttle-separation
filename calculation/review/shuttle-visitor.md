# Shuttle visitor report

**Tester** • Agent taking the part of a curious museum visitor with no engineering training. Human visitor results are not on file.

**Would I stay?** Yes. I stayed to try the same failure at the other end of the booster. I would leave after that comparison. I still couldn't answer which motor I'd least want to lose.

## First look

The bright stripe on the metal caught my eye. It looked like a small silver flask. “One of sixteen.” made me wonder where all sixteen went. I tapped the crossed piece on the right to see what it was. Nothing visibly changed. The page's drag hint worked. I tried tapping the brown filling too, hoping for its name. I got no visible response there either.

## Where I lost the thread and got it back

HOLD opened at 0.000 s. I stopped reading at “psia” and “lbf”. I had never played anything, so “Replay” was an odd first button. I tried it anyway. By the time I looked again the inside was dark.

**The turning point was pressing the graph.** At 0.398 s the inside glowed orange and the little circle had a much bigger hole. I could see the fuel disappearing from the inside out. That made me want to see what this short push actually moved.

SILENCE finally put the sixteen in place, four at each end of each booster. I chose LN1, turned it back on, then chose LT1. The blue outline made the change in tilt easy to spot. I wanted to see which failure brought the booster closer to the tank.

| Only motor off | Downward travel lost at the chosen end | “Closest now” |
| --- | ---: | ---: |
| LN1 | 3.55 m | 115.2 in |
| LT1 | 1.60 m | 114.7 in |

Both readings came from the SILENCE screen at 1.400 s with the starting settings. I initially took the bigger number in metres to mean more danger. But the tail run showed the smaller gap in inches. “Not settled · 0.0% unique worst” left me wondering if the calculation had finished. I opened Evidence on my own. Its first paragraph explained that the two readings answer different questions.

**My conclusion** • A brief push at either end changes how a booster tips as it comes away. In my two runs the nose lost more downward travel when I switched off LN1. That alone couldn't tell me which failure came closest to a collision during the whole separation, or whether either was safe.

## One change I'd make

Keep the blue outline and put the first lesson from Evidence right where the question disappears after a pick. For my LN1 run I'd use this caption.

> The left nose dropped 3.55 m less than the blue outline. The gap to the tank is a separate measurement. These runs haven't singled out one worst motor.

That would answer my guess while I can still see the booster. Opening Evidence covered the comparison I was trying to understand.

## Test record

I inspected Chromium screenshots of the supplied local page with playwright-core offline. I chose a 390 × 844 CSS pixel phone viewport, portrait, touch enabled, scale 1. This was emulation. Physical phone results are not on file. The viewport and waits were test choices. Touch positions came from the screenshots. All readings and quoted labels above came from the page. The suggested caption is my own.

I read `/path/to/page/bar.md` only after the visit through Evidence. I then checked the clock deliberately. On SILENCE I dragged left from 0.341 s to 0.158 s and saw 1.077 s after release. On HOLD I dragged left from 0.701 s to 0.246 s and saw 1.400 s after release. I found the graph without help on the first visit. Reversing both clocks was a follow-up check. No page code or outside sources were consulted.

### Commands

From `/path/to/page` I ran `NODE_PATH=./node_modules node -i` and entered the following in order. I inspected the successive `phone.png` captures between inputs. The last capture replaces the previous one. The blank line marks the break for `cat /path/to/page/bar.md` in the shell.

```js
const b=await require('playwright-core').chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox']}); const p=await b.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:1,offline:true}); const snap=async (ms=500)=>{await p.waitForTimeout(ms);await p.screenshot({path:'phone.png'})}; const tap=async(x,y,ms)=>{await p.touchscreen.tap(x,y);await snap(ms)}; await p.goto('file:///path/to/page/index.html'); await snap(1100)
await tap(316,452)
const c=await p.context().newCDPSession(p); const drag=async(x,y,z,w)=>{for(let i=0;i<=15;i++){await c.send('Input.dispatchTouchEvent',{type:i?'touchMove':'touchStart',touchPoints:[{x:x+(z-x)*i/15,y:y+(w-y)*i/15}]});await p.waitForTimeout(22)}await c.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await snap()}; await drag(90,412,289,412)
await tap(183,420)
await tap(189,40,850)
await snap()
await tap(48,783,420)
await snap()
const hold=async (x,y)=>{await c.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x,y}]});await snap(750)}; const release=async()=>{await c.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await snap(800)}; await hold(120,651)
await release()
await tap(194,40,1000)
await tap(30,261,1200)
await snap()
await tap(30,264,1600)
await tap(29,526,1850)
await tap(329,800)

await tap(332,35);await hold(95,414)
const move=async(x,y)=>{await c.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x,y}]});await snap()};await move(44,414)
await release()
await tap(184,36,900)
await hold(196,650)
await move(82,650)
await release()
await b.close()
.exit
```
