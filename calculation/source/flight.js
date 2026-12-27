import {sets,current,toggle} from './datasets.js'
import {whichAt,rankPanel} from './instant.js'
import * as T from 'three'
import p from './parameters.json'
let {paths:primary,scaled:alternative,gapband:gaps}=sets[current]
let paths=primary
import {series} from './clock.js'
export function flight(R,goTime){
let F=sets[current].parameters.flight
const $=q=>document.querySelector(q), pi=Math.PI, inch=.0254,L=F.boosterLength*inch,
 scene=new T.Scene(),cam=new T.OrthographicCamera(-20,20,30,-30,.1,300)
cam.position.z=100
const g=(parent,x=0,y=0,z=0)=>{let o=new T.Group();o.position.set(x,y,z);parent.add(o);return o}
const base=g(scene),white=0xe7e5dd,dark=0x222631,rust=0xbc5e2c,light=new T.DirectionalLight(0xffecd9,2.7)
light.position.set(-40,35,22);scene.add(light,new T.HemisphereLight(0xe3eeff,0x686f80,1.24))
const rim=new T.DirectionalLight(0xaad4ff,2.5);rim.position.set(22,1,-18);scene.add(rim)
let colors=new Map()
function part(parent,shape,color){
 if(!colors.has(color))colors.set(color,new T.MeshStandardMaterial({color,roughness:.66,metalness:.13}))
 let obj=new T.Mesh(shape,colors.get(color));parent.add(obj);return obj}
function lat(parent,points,color,n=48){return part(parent,new T.LatheGeometry(points.map(([y,r])=>new T.Vector2(r,y)),n),color)}
function band(parent,y,r,h,col){return lat(parent,[[y,r-.06],[y,r],[y+h,r],[y+h,r-.06]],col)}
function block(parent,x,y,z,w,h,d,col){let m=part(parent,new T.BoxGeometry(w,h,d),col);m.position.set(x,y,z);return m}
const tank=g(base),tr=F.tankRadius*inch
lat(tank,[[-19.2,.01],[-19,1.4],[-18.4,2.8],[-17.5,3.66],[-16,4.18],[-15.6,tr],[14,tr],[15.5,4.12],[17,3.9],[19.5,3.23],[23,1.72],[25.9,.12],[26,.01]],rust,88)
for(let i=0;i<76;i++){
 let a=i*2*pi/76
 block(tank,Math.sin(a)*tr,9,Math.cos(a)*tr,.075,5.9,.075,0xa25129)}
for(let y of [-15.4,-12,-5,0,5.95,11.9,14])band(tank,y,tr+.045,.105,0x853f22)
for(let side of [-1,1]){
 for(let z of [-1.45,1.45])block(tank,side*4.47,-14.8,z,1.2,.19,.21,0x90857c)
 block(tank,side*4.34,14,0,.47,.43,.36,dark)}
const mid=(F.boosterNose+F.boosterLength/2),r=F.bodyRadius*inch
let boosters=[],ghosts=[],plumes=[]
const hot=series('hot'),cold=series('cold')
for(let l=0;l<2;l++){
 let side=l?1:-1,b=g(base),ghost=g(base);boosters.push(b);ghosts.push(ghost)
 let profile=[[-L/2,1.87],[-21.7,2.2],[-20,2.14],[-18.9,r],[15.7,r],[16.2,1.75],[18.1,1.21],[19.1,1.2],[22,.36],[L/2,.015]]
 lat(b,profile,white)
 // A dark recess hides the far wall of the display body in the tail projection.
 lat(b,[[-21.48,.001],[-21.54,1.2],[-22.45,1.56],[-22.55,1.6],[-22.55,1.9],[-22.52,1.92]],0x25262a)
 lat(b,[[-22.57,1.56],[-22.58,1.64],[-22.56,1.66]],0x87817b)
 lat(b,[[-L/2-.01,1.92],[-22.13,2.14],[-21.75,2.23],[-21.67,2.23]],dark)
 lat(b,[[18.14,1.23],[18.67,1.23],[19.13,1.21]],dark)
 lat(b,[[21.35,.56],[22,.39],[L/2,.06]],dark)
 for(let y of [-18.8,-13.1,-6.4,.3,7,13.7,15.4]){
  band(b,y,r+.039,.104,dark);band(b,y+.125,r+.035,.06,0x736c60);band(b,y-.16,r+.025,.06,0x625a55)}
 for(let y of [-17.9,-17.2,14.4])band(b,y,r+.05,.22,dark)
 block(b,0,-1.5,r,.29,32.2,.092,0xaca9a1)
 for(let y of [-12,-5,2,9])block(b,0,y,r+.06,.31,.18,.055,0xdadad2)
 for(let j=0;j<4;j++)block(b,(j-1.5)*.37,-20.38,2.13,.27,.56,.2,dark)
 let outline=new T.LineBasicMaterial({color:0x70e6ff,transparent:true,opacity:1,depthTest:false})
 for(let h of [-1,1]){
 let a=new T.Line(new T.BufferGeometry().setFromPoints(profile.map(([y,r])=>new T.Vector3(h*r,y,0))),outline)
 a.renderOrder=2;ghost.add(a)
 let rail=new T.CurvePath()
 for(let j=1;j<profile.length;j++){
  let v=k=>new T.Vector3(h*profile[k][1],profile[k][0],0)
  rail.add(new T.LineCurve3(v(j-1),v(j)))}
 let edge=new T.Mesh(new T.TubeGeometry(rail,160,.072,6,false),new T.MeshBasicMaterial({color:0x71ddfa,depthTest:false,transparent:true,opacity:.82}))
 edge.renderOrder=3;ghost.add(edge)}
 for(let y of [-22,-18.8,-6.4,7,15.4,18.5]){
 let points=Array.from({length:42},(_,i)=>new T.Vector3(Math.cos(2*pi*i/41)*(y>18?1.2:r),y,Math.sin(2*pi*i/41)*(y>18?1.2:r)))
 let line=new T.Line(new T.BufferGeometry().setFromPoints(points),outline);line.renderOrder=2;ghost.add(line)}
 for(let aft of [0,1]){
 let jet=g(b,-side*(aft?.88:.32),(mid-p.stations[aft?2:0])*inch,aft?2.4:.84)
 let plume=lat(jet,[[0,.15],[.7,.34],[2.3,.87],[5,2.25]],0xf8eac0,32)
 plume.material=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{power:{value:0}},vertexShader:'varying float d;void main(){d=position.y;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying float d;uniform float power;void main(){gl_FragColor=vec4(1.,.74,.41,power*.28*exp(-d*.88));}'})
 jet.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),new T.Vector3(-side*p.axis[1],(aft?-1:1)*p.axis[0],p.axis[2]).normalize())
 plumes.push(plume)
 }
}
let before=null,pinned=null,cursor=0,masks=[0,0],state=0,focus=0,tip=0,special=false,which=0
const pop=m=>m.toString(2).split('1').length-1
let buttons=[]
for(let l=0;l<2;l++)for(let end=0;end<2;end++){
 let cluster=document.createElement('div');cluster.className='cluster '+(l?'right ':'left ')+(end?'aft':'nose')
 cluster.innerHTML='<label>'+(l?'Right':'Left')+' '+(end?'tail':'nose')+'</label>'
 for(let j=0;j<4;j++){
 let bt=document.createElement('button'),id=(l?'R':'L')+(end?'T':'N')+(j+1)
 bt.textContent=id;bt.title='Toggle '+id;bt.setAttribute('aria-label','Silence '+id);buttons.push(bt);cluster.append(bt)
 bt.onclick=()=>{if(special){special=false;masks=[0,0]}if(paths===alternative)masks[1-l]=0;focus=l;tip=end;masks[l]^=1<<(end*4+j);if(!masks[l]&&masks[1-l])focus=1-l;
 if(masks[focus]&&!(masks[focus]&(tip?240:15)))tip=1-tip;goTime(pinned?cursor:0,!pinned)}
 }
 $('#flight').append(cluster)}
$('#air').onclick=()=>{
 paths=paths===alternative?primary:alternative
 if(paths===alternative)masks[1-focus]=0
 pinned=null;special=false;goTime(cursor,false)
}
$('#pin').onclick=()=>{if(special){
 let snap=before;special=false;before=null
 ;({masks,tip,focus,pinned,paths,detail}=snap)
 document.body.classList.toggle('detail',detail)
 goTime(snap.cursor,false);return}pinned=pinned?null:{m:[...masks],label:buttons.filter((b,i)=>masks[i>>3]&(1<<(i%8))).map(b=>b.textContent).join(' ')||'Healthy'};goTime(cursor,false)}
$('#reset').onclick=()=>{pinned=null;masks=[0,0];special=false;focus=0;goTime(0,false)}
$('#one').onclick=()=>goTime(1,false)
$('#startState').onclick=()=>{pinned=null;special=false;state=1-state;goTime(1,false)}
$('#example').onclick=()=>{
 if(!special)before={masks:[...masks],tip,focus,pinned,paths,detail,cursor}
 which=special?1-which:1;paths=alternative;let e=paths.states[state].example[which];if(!e)return
 pinned=null;special=true;focus=e.side;masks=[0,0];masks[focus]=e.mask;tip=masks[focus]&240?1:0;goTime(0,true)}
function pair(l,selection=masks){
 let {groups,example,other}=paths.states[state],e=example[which],healthy=groups[l][0]
 if(special){
  let rec=e.records[1]
  return [{...e.trial,path:rec.path[l],contact:rec.contact,where:rec.where},{path:e.refPath}]}
 if(other&&selection[1-l]&&!selection[l])return [other[pop(selection[1-l])][l],healthy]
 return [groups[l][selection[l]],healthy]}
function limit(){return Math.min(1.4,pair(0)[0].contact,pair(1)[0].contact)}
function sample(seq,t){
 let dense=seq.length===701,s=dense?500:20,j=Math.min(seq.length-2,Math.floor(t*s)),u=t*s-j
 return seq[j].map((v,i)=>(v+(seq[j+1][i]-v)*u)/(dense?1e5:1000))}
function pose(body,row,l){
 let side=l?1:-1
 let n=new T.Vector3(side*(F.halfSpacing*inch+row[1]),L/2+row[0],-row[2])
 let a=new T.Vector3(side*(F.halfSpacing*inch+row[4]),-L/2+row[3],-row[5])
 body.position.copy(n).lerp(a,.5)
 body.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),n.sub(a).normalize())
 body.rotateY(row[6])}
let detail=false,axial=false
$('#along').onclick=()=>{
 axial=!axial
 $('#along').textContent=axial?'Side view ↻':'End view ↻'
 $('#along').setAttribute('aria-pressed',String(axial))
 goTime(cursor,false)
}
const showGap=()=>{
 if(!document.body.classList.contains('wide'))return
 detail=!detail;document.body.classList.toggle('detail',detail);goTime(cursor,false)}
$('#caption').onclick=showGap
$('#caption').onkeydown=e=>{if(['Enter',' '].includes(e.key)){e.preventDefault();e.stopPropagation();showGap()}}
function gapSection(site,side,gap,scale,label){
 // Normal section of the closest pair. Each capsule contributes its transverse radius.
 let [a,b,left,right]=[[F.tankRadius,F.bodyRadius,'Tank','Booster'],[0,F.bodyRadius,'Tank lug','Booster'],[F.tankRadius,0,'Tank','Booster lug'],[F.stub[2],F.bodyRadius,'Lower stub','Booster']][site]
 let d=Math.max(0,gap/inch),k=170/Math.max(scale/inch,1),a0=220-k*d/2,b0=440-a0
 let arc=(x,n,r,c)=>r?'<circle cx="'+(x+n*k*r)+'" cy="84" r="'+(k*r)+'" fill="'+c+'" stroke="#ffffff88"/>':'<circle cx="'+x+'" cy="84" r="5" fill="'+c+'"/>'
 return `<div><small>${label} · ${side}</small><strong>${left} to ${right.toLowerCase()}</strong>
 <svg viewBox="0 18 440 130" role="img" aria-label="Normal section, ${d.toFixed(1)} inches between closest points">
 ${arc(a0,-1,a,'#a7562b')}${arc(b0,1,b,'#a4afba')}
 <path d="M${a0},73v22m0,-11H${b0}m0,-11v22" stroke="#ffe0a9" fill="none" stroke-width="2"/>
 <text x="220" y="65" fill="#ffbc70" font-size="25" stroke="#07080a" stroke-width="6" paint-order="stroke" text-anchor="middle">${d.toFixed(special?2:1)} in</text></svg></div>`
}
// Project the controlling pair in the same coordinate frame as the booster silhouettes.
function marker(l,site,t,d){
 let m=$('#mark');m.hidden=detail;if(detail)return
 let row=sample(pair(l)[0].path,t),side=l?1:-1,V=(x,y,z)=>new T.Vector3(x,y,z)
 let n=V(side*(F.halfSpacing*inch+row[1]),L/2+row[0],-row[2])
 let a=V(side*(F.halfSpacing*inch+row[4]),-L/2+row[3],-row[5])
 let axis=n.clone().sub(a).normalize(),point=sta=>n.clone().addScaledVector(axis,(F.boosterNose-sta)*inch)
 let top=point(F.skinStart),end=point(F.skinEnd)
 let bs=new T.Line3(end,top),ts=new T.Line3(V(0,(mid-F.tankEnd)*inch,0),V(0,(mid-F.tankStart)*inch,0))
 let shape,origin
 let clamp=(line,x)=>line.closestPointToPoint(x,true,new T.Vector3())
 if(site===2){
  origin=point(F.forward).add(V(-side*(F.halfSpacing-F.tankRadius-F.forwardGaps[1])*inch,0,0).applyQuaternion(boosters[l].quaternion))
  shape=clamp(ts,origin)
 }else if(site===1||site===3){
  origin=site===1?V(side*(F.halfSpacing-F.bodyRadius-F.forwardGaps[0])*inch,(mid-F.forward)*inch,0):V(side*(F.halfSpacing-F.stub[0])*inch,(mid-F.aft)*inch,-F.stub[1]*inch)
  shape=clamp(bs,origin)
  if(site===3)origin.addScaledVector(shape.clone().sub(origin).normalize(),F.stub[2]*inch)
 }else{
  let along=-(end.x*axis.x+end.z*axis.z)/Math.max(1e-16,axis.x**2+axis.z**2)
  shape=clamp(bs,clamp(ts,end.clone().addScaledVector(axis,Math.max(0,Math.min(end.distanceTo(top),along)))))
  origin=clamp(ts,shape)
  origin.addScaledVector(shape.clone().sub(origin).normalize(),F.tankRadius*inch)
 }
 let pt=origin.addScaledVector(shape.sub(origin).normalize(),d/2)
 base.localToWorld(pt);pt.project(cam)
 m.style.left=(pt.x+1)*50+'%';m.style.top=(1-pt.y)*50+'%'
}
$('#mark').onclick=showGap
$('#verdict').onclick=()=>$('#notes').click()
function render(t){
 $('#caption').tabIndex=0;$('#caption').setAttribute('role','button')
 $('#caption').setAttribute('aria-expanded',String(detail))
 cursor=t
 let w=innerWidth,h=innerHeight,phone=w<740||h>=w,k=Math.max((phone?41:55)/w,(phone?123:80)/h)
 if(axial)k=Math.max((phone?45:54)/w,(phone?60:40)/h)
 cam.top=k*h/2;cam.bottom=-cam.top;cam.left=-k*w/2;cam.right=-cam.left;cam.updateProjectionMatrix()
 let total=pop(masks[0])+pop(masks[1])
 base.rotation.set(axial?-pi/2:0,axial?0:total?(focus?-.39:.39):-.04,0)
 base.position.x=axial?0:total?(focus?-1:1)*t*1.35:0;base.position.y=axial?(phone?7.5:5):phone?4.6:1.8
 let site=0,near=0,min=Infinity,who='',sideLabel=['Left','Right'],sites=['skins','tank lug','booster lug','lower stub']
 for(let l=0;l<2;l++){
  let [trial,ghost]=pair(l),row=sample(trial.path,t);pose(boosters[l],row,l);ghosts[l].visible=masks[l]!==0;pose(ghosts[l],sample(ghost.path,t),l)
  for(let j=0;j<4;j++)if(row[7+j]<min){min=row[7+j];site=j;near=l;who=sideLabel[l]+' '+sites[j]}
  for(let j=0;j<2;j++){
   let jet=plumes[2*l+j],power=Math.sqrt(Math.max(0,(4-pop((masks[l]>>(4*j))&15))*(hot.force(t)+cold.force(t))/192000))
   jet.scale.setScalar(power);jet.material.uniforms.power.value=power;jet.visible=power>.01
  }}
 if(!detail)R.render(scene,cam)
 for(let i=0;i<16;i++)buttons[i].setAttribute('aria-pressed',String(!!(masks[i>>3]&(1<<(i%8)))))
 let [trial,ghost]=pair(focus),loss=sample(ghost.path,t)[tip?5:2]-sample(trial.path,t)[tip?5:2]
 let band=trial.band.map(a=>sample(a,t)[tip]),atStop=Math.min(pair(0)[0].contact,pair(1)[0].contact)<=1.400001&&t>=limit()-.000001
 const fmt=x=>x.toFixed(2).replace('-','−'),st=paths.states[state]
 $('#startState').textContent=state?'−8.8° slip ⇄':'+15° slip ⇄'
 $('#air').textContent=paths===primary?'Air fixed ⇄':'Air scaled ⇄'
 $('#air').title='Switch the assumed change to air loads from the jets. Scaled uses one booster at a time.'
 $('#kicker').textContent='Shuttle  /  '+(current?'Drawing stations':'First guess')
 let next=alternative.states[state].example[special?1-which:1]
 let side=next.side?'right':'left',count=pop(next.mask)
 let lab=count===4?'4 '+side+' nose out':count+' on '+side
 $('#example').innerHTML=(special?'Other draw':'Rare case')+(total?'<span>'+lab+'</span>':'')
 $('#example').title='Play one draw with contact under scaled air loads'
 $('#example').hidden=false
 const pick=total===1?buttons.find((b,k)=>masks[k>>3]&(1<<(k%8))).textContent:''
 $('h1').textContent=atStop?'Contact.':pick?pick+' silent.':total?total+' silent.':'Silence one.'
 let previous='',prior=null,priorSite,priorName
 $('#pin').textContent=special?'My case':pinned?'Unpin':'Pin gap'
 if(pinned){
  let dist=[0,1].flatMap(l=>sample(pair(l,pinned.m)[0].path,t).slice(7,11));prior=Math.min(...dist);priorSite=dist.indexOf(prior)
  let label=pinned.label.length>12?'Selection':pinned.label
  priorName=label;previous='<div id="prior">'+label+' · '+(prior/inch).toFixed(1)+' in pinned</div>'
 }
 if(special){
  let rec=st.example[which].records[0],dist=rec.path.flatMap(rows=>sample(rows,t).slice(7,11))
  prior=Math.min(...dist);priorSite=dist.indexOf(prior);priorName='Air fixed'
  previous='<div id="prior">Fixed · '+(prior/inch).toFixed(2)+' in</div>'
  if(atStop){min=0;near=focus;site=trial.where}
 }
 let lossText=''
 if(total===1){
    let i=Math.round(t*20),id=pick
    let [low,mid,high]=gaps.states[state][paths===primary?'fixed':'scaled'][id][i]
    const cm=n=>(n/10).toFixed(1).replace(/\.0$/,'').replace('-','−')
    lossText='Gap lost at '+(i/20).toFixed(2)+' s · '+cm(mid)+' cm <span>(95% · '+cm(low)+' to '+cm(high)+')</span>'
 }
 marker(near,site,t,Math.max(0,min))
 if(detail){
  let k=Math.max(min,prior||0),rc=$('#slice')
  let now=buttons.filter((b,i)=>masks[i>>3]&(1<<(i%8))).map(b=>b.textContent).join(' ')||'Healthy'
  rc.classList.toggle('two',!!pinned||special)
  if(special)now='Air scaled'
  let past=Math.max(0,Math.min(min,...[0,1].map(l=>{let rows=pair(l)[0].path,dense=rows.length===701;return Math.min(...rows.slice(0,1+Math.floor(t*(dense?500:20))).flatMap(row=>row.slice(7,11)))/(dense?1e5:1000)})))
  rc.innerHTML='<section>'+gapSection(site,sideLabel[near],min,k,now.length>10?'Live':now)+(pinned||special?gapSection(priorSite%4,sideLabel[priorSite>>2],prior,k,priorName+' pinned'):'')+'</section>'+(lossText?'<p class="paired">'+lossText+'</p>':'')+'<p>Minimum since release · '+(past/inch).toFixed(special?2:1)+' in</p><p>Calculated section · '+(pinned||special?'Same scale for both.':'Zoom follows the gap.')+'<br>A dot marks a lug. Drag to rewind.</p>'
 }
 $('#caption').innerHTML='<b>'+t.toFixed(3)+' s</b>'+(atStop?'Contact at '+sites[trial.where]:'Gap now · '+(Math.max(0,min)/inch).toFixed(special?2:1)+' in<br>'+who)+previous
 $('#compare').innerHTML=total?'<span>'+sideLabel[focus]+' '+(tip?'tail':'nose')+' · travel '+(loss<0?'gained':'lost')+' ↓</span><strong>'+fmt(Math.abs(loss))+' m</strong><span>95% range &nbsp; '+fmt(loss<0?-band[1]:band[0])+' to '+fmt(loss<0?-band[0]:band[1])+' m</span><br><span class="ghost">'+(special?'Selected draw · Blue shows healthy travel.':total===1?lossText:total>=4?'Blue is healthy. Zero touches cannot prove safety.':'Central path · Blue shows healthy travel.')+'</span>':'Which would you least want to lose?<br><span>Pick a nose or tail motor.</span>'
 $('#status').textContent=total?(special?'Draw '+st.example[which].draw+' · ':'')+sideLabel[focus]+' · '+trial.hits+' of '+(total===1?2000:trial.size)+' touched':'Sixteen ready · pick your worst first'
 $('#guide').textContent=detail?'Tap the gap to return.':axial?'Looking from the tail. Drag time.':total>1&&!special?'Overlap in this view can hide a gap.':total?special?'My case brings yours back.':total===1?'Blue shows the healthy path.':paths===alternative?'One side at a time.':'Toggle another motor or drag time.':'Four per end on each booster.'
 let tick=Math.round(t*20),q=whichAt(state,paths===alternative,tick)
 $('#verdict').innerHTML=special?total+' silent · selected case':!total?'Not settled · 1 in at release':total>1?'Your combination · '+total+' out':tick===0?'All 16 tied at release · 0% sole worst':'Most often closest at '+(tick/20).toFixed(2)+' s<div class="now">'+q.name+' in '+q.count.toLocaleString('en-US')+' of 2,000 trials</div>'+(q.count<=1900?'Not settled':'')
}
function openRanks(){
 const selected=buttons.filter((b,k)=>masks[k>>3]&(1<<(k%8)))
 rankPanel(state,paths===alternative,cursor,(t,id)=>{
   special=false;pinned=null;masks=[0,0];focus=Number(id[0]==='R');tip=Number(id[1]==='T')
   masks[focus]=1<<(4*tip+Number(id[2])-1)
   detail=false;document.body.classList.remove('detail')
   $('#info').close();goTime(t,false)
 },selected.length===1?selected[0].textContent:null,selected.length?'LR'[focus]:null)
 $('#placement').onclick=()=>{
  const scaled=paths===alternative
  toggle()
  ;({paths:primary,scaled:alternative,gapband:gaps}=sets[current])
  F=sets[current].parameters.flight
  paths=scaled?alternative:primary
  if(special){
    let e=alternative.states[state].example[which]
    focus=e.side;masks=[0,0];masks[focus]=e.mask;tip=e.mask&240?1:0
    before.paths=before.paths===sets[1-current].scaled?alternative:primary
  }
  goTime(Math.min(cursor,limit()),false)
  openRanks()
 }
}
return {render,limit,openRanks}
}
