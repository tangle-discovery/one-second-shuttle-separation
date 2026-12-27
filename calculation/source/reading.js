import data from './reading.json'
import p from './parameters.json'
export function inspectFit(test,family,jump){
 const $=id=>document.getElementById(id),a=data[test+family]
 let colors=['#ffbd73','#81d3e8'],ink=colors[family]
 let x=t=>36+(t-100)*.25,y=v=>90-v*.75
 let path=(i,rows)=>rows.map(r=>[x(r[0]),y(r[i]).toFixed(1)].join(',')).join(' ')
 let rms=Math.sqrt(a.reduce((s,r)=>s+r[1]**2,0)/a.length)
 let worst=a.reduce((u,r)=>Math.abs(u[1])>=Math.abs(r[1])?u:r)
 let time=(worst[0]/1000).toFixed(3),d=worst[1]
 let area=p.readPsi*1.5
 $('residual').innerHTML=`<svg viewBox="0 0 360 208" role="img" aria-label="Pressure fit minus test reading, in psi, over the same second" font-family="monospace" font-size="12" fill="#cdced0">
 <rect x="36" y="${90-area/2}" width="312.5" height="${area}" fill="#ffffff11"/>
 <g stroke="#bfc5d4" stroke-width=".7"><path d="M36,90h312.5"/><path opacity=".56" stroke-dasharray="2 3" d="M36,${90-area/2}h312.5M36,${90+area/2}h312.5"/></g>
 <polygon points="${path(2,a)} ${path(3,[...a].reverse())}" fill="${ink}" opacity=".21"/>
 <polyline points="${path(1,a)}" fill="none" stroke="${ink}" stroke-width="2"/>
 <g text-anchor="end"><text x="30" y="71">+30</text><text x="30" y="94">0</text><text x="30" y="117">−30</text></g>
 <text x="35" y="12">PSI</text><text x="36" y="195">0.1 s</text><text x="136" y="195">0.5</text><text x="261" y="195">1.0</text><text x="349" y="195" text-anchor="end">1.35</text>
 <path stroke="white" opacity=".5" d="M${x(worst[0])},${y(d)}V177"/><circle cx="${x(worst[0])}" cy="${y(d)}" r="4.5" stroke="#17191c" fill="white"/>
 <text text-anchor="end" x="349" y="12" fill="${ink}">${rms.toFixed(1)} psi RMS</text>
 </svg>`
 $('worst').textContent='Hold at '+time+' s · '+(d>=0?'+':'')+d.toFixed(1)+' psi'
 $('worst').onclick=()=>jump(worst[0]/1000,test,family)
 $('whichTest').textContent=(test==='hot'?'Hot':'Cold')+' ⇄'
 $('whichEnd').textContent=(family?'Aft burns':'Aft sealed')+' ⇄'
 $('whichTest').onclick=()=>inspectFit(test==='hot'?'cold':'hot',family,jump)
 $('whichEnd').onclick=()=>inspectFit(test,1-family,jump)
}
