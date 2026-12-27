import {compareFamilies} from './compare.js'
import {sets,current} from './datasets.js'
export function whichAt(start,scaled,k){
 const [name,count,nose,tail,ties]=sets[current].instant.states[start][scaled?'scaled':'fixed'][k]
 return {name,count,nose,tail,ties}
}
export function rankPanel(start,scaled,t,visit,pick,side){
 const node=document.querySelector('#rankPanel')
 const at=k=>whichAt(start,scaled,k)
 const key=Math.round(t*20)
 const sample=[8,12,20,28]
 let graph=''
 for(let k=0;k<=28;k++){
   const {nose,tail}=at(k)
   let x=5+k*12
   graph+='<rect x="'+x+'" y="9" width="10" height="70" fill="#373b40"/><rect x="'+x+'" y="9" width="10" height="'+nose*.035+'" fill="#ffb466"/><rect x="'+x+'" y="'+(79-tail*.035)+'" width="10" height="'+tail*.035+'" fill="#93d8e7"/>'
 }
 node.innerHTML='<small>'+(start?'−8.8°':'+15°')+' slip · Air '+(scaled?'scaled':'fixed')+'</small>'+
 '<button id="placement"><span>Fittings · '+(current?'Drawing':'First guess')+'</span><b>Change ⇄</b></button>'+
 '<h2>Which loss leaves least room?</h2><p>At release, all sixteen tie. At first a fitting near the nose limits the gap. Later the lower strut can matter more. At each instant, compare the sixteen single losses in the same 2,000 trials.</p>'+
 '<svg viewBox="0 0 356 110" role="img" aria-label="Nose losses most often give least clearance early. Tail losses take over near six tenths of a second.">'+graph+
 '<path stroke="white" fill="none" d="M'+(4+key*12)+',6h12v76h-12Z"/><g fill="#bbb" font-family="monospace" font-size="12"><text x="5" y="99">0 s</text><text x="130" y="99" text-anchor="middle">0.5 s</text><text x="250" y="99" text-anchor="middle">1.0 s</text><text x="352" y="99" text-anchor="end">1.4 s</text></g></svg>'+
 '<div class="legend"><span>Nose</span><span>Tail</span><span>Tied</span></div>'+
 '<p>Jump to the motor that came closest most often. A motor counts only when it alone leaves the smallest gap. Grey marks ties.</p>'+
 sample.map(k=>{let r=at(k);return '<button data-tick="'+k+'"><span>'+(k/20).toFixed(2)+' s</span><b>'+r.name+' ↗</b><span>'+r.count.toLocaleString('en-US')+' of 2,000</span></button>'}).join('')+
 '<p>A jump replaces your selection with one silent motor on the central path. These labels describe positions in the model. The exact nozzle offsets and strut shapes are uncertain.</p>'
 if(current){
   const id=pick||(at(key).count?at(key).name:'LT4')
   node.insertAdjacentHTML('beforeend',compareFamilies(key,id,side||id[0],start,scaled))
 }
 node.querySelectorAll('[data-tick]').forEach(el=>el.onclick=()=>{const k=Number(el.dataset.tick);visit(k/20,at(k).name)})
}
