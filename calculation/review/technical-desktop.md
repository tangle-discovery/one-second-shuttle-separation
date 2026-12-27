# Desktop review | Propulsion historian | Agent

**I’d stay.** I’d use this in class to ask what a pressure test can tell us about the propellant’s shape. I’d hesitate to leave students alone with the clock.

The reflection on the case and the hinged nozzle cover made me want to check the drawing. I opened Evidence before touching the motor. It distinguished the published cover angle from the illustrative opening time. I dragged the motor apart, pressed End and saw the propellant stay inside the case.

**What changed my mind** was switching from AFT SEALED to AFT BURNS at 22.2°F with the clock at zero. The slots in the round section changed visibly, yet both fitted curves hugged the same test trace. That’s a reason to teach with it. I couldn’t identify the flown shape from that agreement.

**Where I lost the thread** was trying to hold the hot test at the start of the shaded region. Pressing there repeatedly gave 1.025 s and 97.0% delivered. I had to drag left off the graph to put the marker on the bend. There I saw 0.647 s and 79.2% delivered. About a fifth of the push was still to come. Evidence explains that the clock starts with the pressure record, before the main burn.

**My biggest improvement** would be to let me press directly on the curve and keep the marker under my pointer as I drag. I could then ask a student to find the remaining push by eye.

## Test record

Offline Chromium 156.0.8078.47, Playwright Core, 1920 × 1080 screen and viewport, pixel ratio 1. I read the values from screenshots and opened `bar.md` after trying the page. I did not check external sources. These commands reproduced the jump in a fresh browser.

```bash
NODE_PATH=./node_modules node <<'JS'
const {chromium}=require('playwright-core')
;(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/chromium'})
  const screen={width:1920,height:1080}
  const p=await b.newPage({screen,viewport:screen,offline:true})
  await p.goto('file:///path/to/page/index.html')
  await p.mouse.click(1819,68)
  for(const x of [1406,887]){
    await p.mouse.move(x,819)
    if(x===1406) await p.mouse.down()
    await p.waitForTimeout(450)
    await p.screenshot({path:x+'.png'})
  }
  await b.close()
})()
JS
```
