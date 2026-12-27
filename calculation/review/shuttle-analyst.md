# Shuttle separation motor | Desktop review

**Tester** Agent, reviewing as a mechanics teacher. **Would I stay?** Yes. I stayed to reverse the burn and compare failures. I would use this to teach how to question a model. I would stop short of teaching its exact interior or a safe number of motor failures as established facts.

## First look and what I did

The bright strip on the metal and the cross over the nozzle made me wonder how exhaust got out. I clicked the cross first. Nothing visible happened. The drag instruction worked straight away. The cover lifted clear, the case opened and the brown material stayed inside. I clicked the ridges for a name and got no visible label. I still wanted to see it fire.

In HOLD I replayed the burn, then went straight back to the bend in the graph. The slots in the round end view widened as the solid material burned away. At 0.650 s the hot run already said “AFTER MAIN BURN” with 79.6% of the push delivered. On a second pass I caught the start of the shading at 0.646 s and 79.1%. **Roughly a fifth of the impulse still comes after that bend.** That was worth rewinding for. The page explains why the test's 0.612 seconds of main burn and the clock on screen start at different points.

## Where I lost the thread

I opened Evidence from HOLD to find out what the curves meant. It opened on “Which end matters?” and described a blue ghost I had yet to see. I had to scroll to “The last fifth” and “Two cuts still fit.” Until then “TEST + FIT” left me guessing which line was pressure and whether orange meant temperature. The notes say orange on the fuel tracks pressure. They also say the throat temperature is an estimate and the cover timing is illustrative. Those distinctions matter when the numbers look so precise.

The strongest demonstration of uncertainty came when I switched “AFT SEALED” to “AFT BURNS” at 0.642 s. The cut changed visibly while the hot readout stayed at 1,883 psia and 23,482 lbf. The notes report similar pressure errors for the two fits. I learned why a convincing pressure match alone cannot identify the interior.

## The comparison that changed my answer

I picked LN1 first because the forward fitting started so close. I used “At 1 s”, reset, then tried LT1 at the same time. These are screen readings at +15° slip. Each loss is measured at the selected end against the blue outline.

| Silent motor | Downward travel lost | “Closest now” at left lower stub |
| --- | ---: | ---: |
| LN1 | 2.02 m at the nose | 39.0 in |
| LT1 | 0.92 m at the tail | 30.7 in |

I would have picked LN1 from the large number alone. **LT1 left the smaller gap at that instant.** The booster turns as it moves. Less travel at one end and less room at a fitting answer different questions. Neither snapshot ranks the minimum over the whole run.

I kept switching off left tail motors and changed the slip. With all four silent at +15° the display read “LEFT · 0 OF 200 DRAWS TOUCHED” and “Not settled · 0.0% unique worst”. I could easily read the second figure as another risk estimate. Evidence says it ranks single failures and ties at release can prevent a winner. Zero contacts in these model runs gives me no safe failure count.

## One biggest improvement

**Put the gap on the hardware.** At “At 1 s”, let me pin the previous run as a second tick on a magnified view of the closest fitting. Label the two ticks with the motor and gap, and keep the blue outline for travel. Seeing LN1 and LT1 side by side at that stub would let a visitor discover the reversal without memorising numbers in opposite corners.

## Test record

Desktop Chromium through playwright-core, offline, 1440 × 900 CSS pixels, device scale factor 1. Screen and viewport set in the commands below. I inspected screenshot pixels only. I read `bar.md` after the first pass through all three views. The last three browser command lines before `stop` were follow-up checks. Releasing the graph resumed playback and dragging left reassembled the motor. All figures above come from the named views or the page's Evidence panel. Independent verification of flight clearances, thermal results and the cited papers is not on file. No external services or source inspection. No blocker.

<details>
<summary>Commands and pointer positions</summary>

I ran the following in the workspace and entered the browser commands interactively, pausing to inspect the saved PNGs. Playback frames depend on timing.

```bash
cat > analyst.cjs <<'EOF'
const { chromium } = require('playwright-core')
;(async () => {
 const browser = await chromium.launch({executablePath:'/usr/bin/chromium', args:['--no-sandbox','--disable-background-networking']})
 const size={width:1440,height:900}
 const page=await browser.newPage({viewport:size,screen:size,deviceScaleFactor:1,offline:true})
 await page.goto('file:///path/to/page/index.html')
 const snap=async(name,ms=350)=>{await page.waitForTimeout(ms); await page.screenshot({path:name+'.png'});console.log('saved',name)}
 const click=(x,y)=>page.mouse.click(x,y)
 const wheel=y=>page.mouse.wheel(0,y)
 await snap('first')
 for await(const line of require('readline').createInterface({input:process.stdin})){
 if(line==='stop')break
 try {await eval('(async()=>{'+line+'})()')}catch(err){console.log(err)}
 }
 await browser.close()
})()
EOF
NODE_PATH=./node_modules node analyst.cjs
```

```js
await click(1117,546); await snap('cross')
await page.mouse.move(502,431); await page.mouse.down(); await page.mouse.move(870,431,{steps:12}); await snap('half'); await page.mouse.move(1370,431,{steps:15}); await page.mouse.up(); await snap('apart',750)
await snap('settled')
await click(705,450); await snap('fuel'); await click(1234,57); await snap('hold',1050)
await click(103,824); await snap('firing',390); await snap('after',1700)
await page.mouse.move(1047,702); await page.mouse.down(); await snap('knee'); await page.mouse.move(945,702,{steps:6}); await snap('early')
await page.mouse.up(); await click(1326,836); await snap('evidence')
await page.mouse.move(670,622); await wheel(700); await snap('last')
await wheel(670); await snap('notes'); await page.keyboard.press('Escape'); await click(1218,55); await snap('cold')
await click(1304,59); await snap('aft'); await click(1124,60); await snap('silence',1050)
await click(93,290); await snap('nose',520); await snap('endnose',1600)
await click(1212,775); await snap('nose1'); await click(1351,774); await click(89,636); await click(1212,775); await snap('tail1')
await click(138,636); await click(1212,775); await snap('two'); await click(183,636); await click(1212,775); await snap('three')
await click(233,635); await click(1212,775); await snap('four'); await click(1284,775); await click(1212,775); await snap('slip')
```

From a second shell after trying the page I ran `cat /path/to/page/bar.md`. I then entered these lines in the same browser session.

```text
await page.keyboard.press('2'); await snap('back'); await page.mouse.move(1050,712); await page.mouse.down(); await page.mouse.move(968,712,{steps:5}); await snap('paused'); await page.mouse.up(); await snap('released',2300)
await click(1214,59); await click(1303,59); await page.mouse.move(1045,685); await page.mouse.down(); await snap('edge'); await page.mouse.up(); await page.keyboard.press('Space'); await snap('space',750)
await click(1317,60); await snap('alternate'); await page.keyboard.press('1'); await page.keyboard.press('End'); await snap('open',600); await page.mouse.move(1140,438); await page.mouse.down(); await page.mouse.move(192,438,{steps:16}); await page.mouse.up(); await snap('closed',600)
stop
```
</details>
