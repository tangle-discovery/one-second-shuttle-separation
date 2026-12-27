import {drawEdges} from './section.js'
let edges=false
import {inspectFit} from './reading.js'
import {flight} from './flight.js'
import runs from './display.json'
import heat from './temperature.json'
let family=0
import * as T from 'three'
import p from './parameters.json'
const canvas=document.querySelector('canvas'),R=new T.WebGLRenderer({canvas,antialias:true,alpha:true,preserveDrawingBuffer:true}),scene=new T.Scene(),cam=new T.OrthographicCamera(-20,20,10,-10,.1,300),PI=Math.PI
function group(parent,x=0,y=0,z=0){let g=new T.Group();parent.add(g);g.position.set(x,y,z);return g}
let root=group(scene),body=group(root,0,-1.7),bell=group(body,0,10)
bell.rotation.x=p.cant*PI/180
const silver=[.87,.92,1],bronze=[.8,.64,.42],steel=[.48,.5,.54],black=[.11,.12,.14]
function metal(c){return new T.ShaderMaterial({side:T.DoubleSide,uniforms:{c:{value:new T.Vector3(...c)}},vertexShader:`
varying vec3 n,v,q,m;
void main(){m=normal;q=position;n=normalMatrix*normal;vec4 a=modelViewMatrix*vec4(position,1.);v=-a.xyz;gl_Position=projectionMatrix*a;}`,fragmentShader:`
varying vec3 n,v,q,m;uniform vec3 c;
float g(float a,float b){return exp(-a*a/b);}
float h(vec2 k){return fract(sin(dot(k,vec2(41.456,61.11)))*1243.67);}
void main(){vec3 N=normalize(n)*(gl_FrontFacing?1.:-1.);vec3 r=reflect(-normalize(v),N);
float u=r.y-.25*r.x;float a=h(floor(gl_FragCoord.xy))-.5;
float k=.12+.38*max(0.,N.y)+.35*g(u+.55,.06)+.59*g(u-.63,.14)+.65*g(u-.64,.007)+.41*g(u+.61,.002)+.22*g(u-.03,.003)+.38*g(r.x-.91,.012)+.72*pow(1.-abs(N.z),4.);
k+=a*.06+.042*(h(vec2(floor(q.y*143.),2.))-.5);
gl_FragColor=vec4(c*k*(dot(m.xz,q.xz)<-.01&&length(q.xz)<4.?smoothstep(-1.,8.,q.y)*.75+.06:1.)*mix(vec3(.84,.92,1.),vec3(1.,.96,.9),smoothstep(-.6,.7,u)),1.);}`})}
function lat(g,c,pts,seg=128){let m=new T.Mesh(new T.LatheGeometry(pts.map(([y,r])=>new T.Vector2(r,y)),seg),metal(c));g.add(m);return m}
function ring(g,c,y,r,w,d=.15,n=128){let e=Math.min(w*.2,.045);return lat(g,c,[[y,r-d],[y,r-e],[y+e,r],[y+w-e,r],[y+w,r-e],[y+w,r-d],[y,r-d]],n)}
let b=p.width/2
const shell=lat(body,silver,[[-12,0],[-12,1.7],[-11.6,3],[-11,4.6],[-10.6,5.5],[-10.4,6.3],[-10.25,b],[11.2,b],[11.32,6.3],[11.32,0]])
for(let y of [-10.2,-9.96,9.46,9.67,11.1])ring(body,steel,y,6.46,.075)
ring(body,silver,9.85,6.48,1.17);ring(body,steel,11.31,5.99,.12,4)
for(let i=0;i<24;i++){let t=2*PI*i/24,g=group(body,5.62*Math.sin(t),11.42,5.62*Math.cos(t));ring(g,black,0,.27,.04,.268);ring(g,silver,.04,.21,.16,.2,6);ring(g,steel,.2,.11,.015,.1,6)}
ring(body,silver,-12.7,2,.74,2);ring(body,steel,-13,1.57,.36,1.57);ring(body,bronze,-13.63,.89,.65,.88,6)
let lip=p.throat*Math.sqrt(p.expansion)/2
lat(bell,steel,[[0,2.4],[2,2.52],[2.5,2.52],[3,2.72],[4,3.02],[5.4,3.44],[6.6,3.73],[7.6,3.92],[7.61,lip],[6,3.48],[4,2.9],[2,2.09],[1,1.67],[0,1.56]])
ring(bell,silver,7.24,4.12,.47,.35);ring(bell,bronze,7.12,3.96,.09)
ring(bell,black,0,2.2,1,2.2);ring(bell,steel,2,2.8,.5,.3)
import {series,remaining} from './clock.js'
const $=x=>document.querySelector(x), sat=x=>Math.min(1,Math.max(0,x)),smooth=x=>sat(x)**2*(3-2*sat(x))
function box(g,c,x,y,z,w,h,d){let m=new T.Mesh(new T.BoxGeometry(w,h,d),metal(c));g.add(m);m.position.set(x,y,z);return m}
const hingeRoot=group(bell),cover=group(hingeRoot,0,7.74,4.18),plate=group(cover,0,0,-4.18)
hingeRoot.rotation.y=-PI*.51;ring(plate,silver,0,4,.16,4)
ring(plate,steel,.14,3.92,.09,.21)
box(plate,steel,0,.35,0,1.04,.32,8.56)
box(plate,silver,0,.55,0,.98,.09,8.48)
box(plate,silver,0,.31,0,7.96,.2,.65)
box(plate,steel,0,.73,3.37,1.24,.15,1.23)
for(let x of [-.4,.4])for(let z of [3.08,3.66,-3.77])ring(group(plate,x,.8,z),bronze,0,.115,.12,.1,6)
let pin=group(cover,-1.35,.31,0);pin.rotation.z=-PI/2
ring(pin,steel,0,.28,2.7,.28);ring(pin,silver,.24,.33,.41,.12);ring(pin,silver,2.04,.33,.41,.12)
for(let i=0;i<14;i++){
 let a=i*2*PI/14
 ring(group(bell,3.96*Math.sin(a),7.71,3.96*Math.cos(a)),steel,0,.11,.11,.11,6)
}
let front=group(body),back=group(body)
for(let obj of body.children.slice()){
 if(obj===back||obj===front||obj===shell)continue
 if(obj===bell||obj.position.y>8||obj.geometry?.parameters?.points?.[0].y>9)back.add(obj)
 else if(obj.geometry?.parameters?.points?.[0].y< -11)front.add(obj)
}
let starter=group(front,0,-12,0);ring(starter,black,0,.72,8.3,.72);ring(starter,steel,8.1,.83,.28,.83)
for(let i=0;i<8;i++){let g=group(front,1.73*Math.sin(PI*i/4),-13,1.73*Math.cos(PI*i/4));ring(g,silver,.06,.19,.24,.19,6)}
// A section through the bonded material. The hidden half is removed only in the view.
let cut=group(body),liner=group(cut)
function half(g,col,pts){
 let geom=new T.LatheGeometry(pts.map(([y,r])=>new T.Vector2(r,y)),100,PI/2,PI)
 let m=new T.Mesh(geom,metal(col));g.add(m);return m}
half(cut,silver,[[-12,0],[-12,1.7],[-11.6,3],[-11,4.6],[-10.6,5.5],[-10.4,6.3],[-10.25,b],[11.2,b],[11.32,6.3],[11.32,5.97],[-9.8,5.97],[-11,2.3],[-11,0]])
half(cut,black,[[-10,5.97],[10,5.97],[10,p.grain.R],[-10,p.grain.R]])
for(let side of [-1,1]){
 box(cut,silver,side*6.2,.45,0,.46,21.5,.045)
 box(cut,black,side*5.94,.25,.01,.1,20.5,.03)}
let throat=half(cut,black,[[8,2.55],[10,2.55],[10,1.565],[9.5,1.67],[9,1.84],[8,2.55]])
let hotEdge=[]
for(let side of [-1,1])for(let i=0;i<20;i++){
 let r=1.565+i*.049,strip=box(cut,black,side*r,9.85-i*.036,.012,.055,.29+i*.072,.04)
 hotEdge.push(strip)
}
let N=96,segments=8,geo=new T.BufferGeometry(),positions=new Float32Array((N+1)*4*3*segments),indices=[]
for(let j=0;j<segments;j++)for(let i=0;i<N;i++)for(let k=0;k<4;k++){
 let a=4*(j*(N+1)+i),u=a+k,v=a+(k+1)%4;indices.push(u,v,u+4,u+4,v,v+4)}
geo.setIndex(indices);geo.setAttribute('position',new T.BufferAttribute(positions,3))
const grain=new T.Mesh(geo,new T.ShaderMaterial({side:T.DoubleSide,uniforms:{load:{value:0}},vertexShader:`varying vec3 q;void main(){q=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(q,1.);}`,fragmentShader:`
varying vec3 q;uniform float load;
void main(){vec3 n=normalize(cross(dFdx(q),dFdy(q)));float a=fract(sin(dot(floor(gl_FragCoord.xy),vec2(11.1,2.1)))*2232.1);
float l=.21+.76*abs(dot(n,normalize(vec3(.45,.7,.9))))+.065*a;float v=length(q.xz);
vec3 c=vec3(.72,.54,.37)*l;
float inside=(1.-smoothstep(.9,.99,abs(n.y)))*(1.-smoothstep(5.86,5.88,v));
c+=vec3(1.,.285,.048)*load*(.16+inside*(.53+.14*a));
gl_FragColor=vec4(c,1.);}`}))
grain.frustumCulled=false;geo.boundingSphere=new T.Sphere(new T.Vector3(),16);cut.add(grain)
function regen(w,load){
 let section=runs['section'+family]
 let i=0;grain.material.uniforms.load.value=load
 for(let j=0;j<segments;j++)for(let k=0;k<=N;k++){
 let angle=PI/2+2*PI*(j+k/N)/p.slots
 let r=remaining(w,Math.min(k,N-k)*2*PI/(N*p.slots),section)
 for(let n=0;n<4;n++){let d=n<2?r:p.grain.R
 positions[i++]=d*Math.sin(angle);positions[i++]=(n==0||n==3?-1:1)*section[4]/2-((n==1||n==2)?family*w:0);positions[i++]=d*Math.cos(angle)}}
 geo.attributes.position.needsUpdate=true}
const face=new T.Scene(),facecam=new T.OrthographicCamera(-7,7,7,-7,.1,80);facecam.position.z=30;let disc=group(face);disc.rotation.x=PI/2;ring(disc,steel,9.45,6.45,.3,.55);for(let j=0;j<2;j++){let g=new T.Mesh(geo,grain.material);g.rotation.y=j*PI;g.frustumCulled=false;disc.add(g)}
const plot=$('#plot'),ctx=plot.getContext('2d')
let mode=0,t=0,apart=0,playing=0,dir=0,test='hot',trace=series(test),hold=false
function chart(){
 let w=plot.clientWidth,h=plot.clientHeight,d=2
 if(plot.width!==w*d||plot.height!==h*d){plot.width=w*d;plot.height=h*d}
 let c=ctx,X=s=>s*w/p.duration,Y=y=>h-3-y*(h-26)/2150
 c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,w,h)
 c.fillStyle='#ffac531a';c.fillRect(X(trace.t0),17,w-X(trace.t0),h-19)
 c.font='11px monospace';c.fillStyle='#adb5c2';c.fillText('PSIA · '+(test==='hot'?'HOT':'COLD'),1,11);c.fillStyle='#9399a4';c.fillText(test==='hot'?'Cold':'Hot',84,11);c.fillStyle='#ffb466';c.fillText('LAST '+(100*(1-trace.r.webImpulse/trace.r.impulse)).toFixed(1)+'%',X(trace.t0)+7,11)
 let fit=runs[test+family]
 c.beginPath();for(let i=0;i<=140;i++)c.lineTo(X(i*.01),Y(fit.high[i]));for(let i=140;i>=0;i--)c.lineTo(X(i*.01),Y(fit.low[i]));c.closePath();c.fillStyle='#82d6fa59';c.fill()
 c.beginPath();for(let i=0;i<=280;i++)c.lineTo(X(i*.005),Y(fit.model[i]));c.lineWidth=1.6;c.strokeStyle='#9fd9eb';c.stroke()
 for(let k of ['hot','cold']){c.beginPath();for(let [s,y] of p[k].trace)c.lineTo(X(s),Y(y))
 c.lineWidth=k==test?1.5:1;c.strokeStyle=k==test?'#ffcf8c':'#737881';c.stroke()}
 c.strokeStyle='#eee';c.lineWidth=1;c.beginPath();c.moveTo(X(t),17);c.lineTo(X(t),h);c.stroke()
 c.beginPath();c.arc(X(t),Y(trace.pressure(t)),3.3,0,PI*2);c.fillStyle='white';c.fill()
}
function setText(el,html){if(el.innerHTML!==html)el.innerHTML=html}
let act=flight(R,(v,run)=>{stop();t=Math.min(act.limit(),v);draw();if(run)play()})
function endTime(){return mode===2?act.limit():p.duration}
function draw(){
 document.body.classList.toggle('wide',mode===2)
 if(mode!==1)edges=false
 document.body.classList.toggle('edges',edges)
 $('#twins').hidden=!edges
 $('#play').textContent=t<.001?'▶ Play':'▶ Replay'
 $('#flight').hidden=mode!==2
 if(mode===2){$('#plot').hidden=true;$('#temp').hidden=true;$('#family').hidden=true;$('#play').hidden=false;act.render(t);return}
 $('#kicker').innerHTML='Space Shuttle &nbsp; / &nbsp; Separation motor';$('#caption').removeAttribute('tabindex');$('#caption').removeAttribute('role');$('#caption').removeAttribute('aria-expanded')
 let w=innerWidth,h=innerHeight,phone=w<700||h>=w,show=mode===1,sec=show||apart>.8
 let k=show?Math.max(37/w,38/h):Math.max((41+apart*27)/w,(31+apart*13)/h)
 cam.left=-w*k/2;cam.right=-cam.left;cam.top=h*k/2;cam.bottom=-cam.top;cam.position.z=80;cam.updateProjectionMatrix()
 root.rotation.set(show?-.44:.39-apart*.92,0,show?-1.68:-1.84+apart*.23,'ZYX')
 root.position.set(0,show&&phone?-.65:show?0:phone?-.25:-.5,0)
 body.rotation.y=show?0:-.23*(1-apart)
 shell.visible=!sec;cut.visible=sec;for(let mesh of body.children)if(mesh.geometry?.parameters?.points?.[0].y< -9.8)mesh.visible=!sec
 let f=show?0:apart,hinge=show?smooth((t-.022)/.058):smooth(f*5)
 cover.rotation.x=-hinge*p.door.rest*PI/180
 cover.position.y=7.74+smooth((f-.11)*7)*3
 front.position.y=-10*smooth((f-.19)*4.5)
 let screw=smooth((f-.42)/.35)
 back.position.y=show?0:9*screw;back.rotation.y=4*PI*screw
 bell.position.y=10+5*smooth((f-.72)/.28)
 let push=show?trace.spent(t)/trace.r.impulse:0
 let frame=Math.round(t*200),model=runs[test+family],temp=heat[test][frame]
 if(sec&&!edges){
 regen(show?model.depth[frame]:0,show?Math.sqrt(Math.max(0,model.model[frame]-15)/1920):0)
 for(let j=0;j<40;j++){
 let i=j%20,kelvin=temp[2]+(temp[0]-temp[2])*Math.exp(-i/Math.max(1,.4*19/Math.log(Math.max(1.01,(temp[0]-temp[2])/Math.max(1,temp[1]-temp[2])))))
 let u=sat((kelvin-740)/1330)
 hotEdge[j].material.uniforms.c.value.set(.18+2*u,.19+.75*u*u,.22+.25*u*u)
 }
 throat.material.uniforms.c.value.set(.14+.95*sat((temp[0]-760)/1340),.145+.24*sat((temp[0]-950)/1050),.14)
 }
 if(edges)drawEdges(t,test,family);else R.render(scene,cam)
 if(show&&!edges){let size=phone?Math.min(w*.34,h*.151):Math.min(w*.19,h*.295),x=phone?w*.035:w*.023,y=phone?h*.691-size/2:h*.23;R.autoClear=false;R.clearDepth();R.setViewport(x,y,size,size);R.render(face,facecam);R.setViewport(0,0,w,h);R.autoClear=true}
 $('#plot').hidden=!show;$('#play').hidden=!show;$('#temp').hidden=!show;$('#family').hidden=!show
 setText($('h1'),show?(edges?'One tooth, two fits.':'Hold the second.'):sec?'A cut through the case.':'One of sixteen.')
 setText($('#status'),show?(t>=trace.t0-.0005?'After main burn':t<trace.r.start?'Pressure rise':'Main burn')+' · '+(push*100).toFixed(1)+'% of push delivered':sec?'Section · The fuel stays inside':f>.42?'Closure and nozzle':f>.19?'Sealed starter':f>0?'Hinged cover':'20° nozzle  /  Forward motor')
 setText($('#guide'),show?'Drag to rewind. Release to play.':sec?'Drag left to put it back.':f?'Keep dragging to see inside.':'Drag right to open · Tap a part')
 setText($('#caption'),show?'<b>'+t.toFixed(3)+' s</b>'+(edges?'Area of fuel left':Math.round(trace.pressure(t)).toLocaleString('en-US')+' psia &nbsp; · &nbsp; '+Math.round(trace.force(t)).toLocaleString('en-US')+' lbf<br><span>Throat '+temp[0]+' K &nbsp; / &nbsp; back '+temp[2]+' K</span>')+'<button id="inspectEdges">'+(edges?'Back to motor ↙':'Compare cuts ↗')+'</button>':'')
 if(show)chart()
}
function stop(){cancelAnimationFrame(playing);playing=0}
function play(){
 stop();if(t>=endTime()-.001)t=0
 let a=performance.now()-t*1000
 function tick(now){t=Math.min(endTime(),Math.max(0,(now-a)/1000));draw();playing=t<endTime()?requestAnimationFrame(tick):0}
 playing=requestAnimationFrame(tick)}
function go(n){stop();t=n&&mode?Math.min(t,n===2?act.limit():p.duration):0;mode=n;apart=0
 $('#silent').classList.toggle('active',n===2);$('#parts').classList.toggle('active',!n);$('#burn').classList.toggle('active',n===1);draw()}
$('#silent').onclick=()=>go(2);$('#parts').onclick=()=>go(0);$('#burn').onclick=()=>go(1)
$('#notes').onclick=()=>{stop();act.openRanks();inspectFit(test,family,(instant,selected,end)=>{
 $('#info').close();test=selected;family=end;trace=series(test)
 $('#family').textContent=family?'Aft burns ⇄':'Aft sealed ⇄';$('#temp').textContent=trace.r.F+'°F ⇄'
 go(1);t=instant;draw()
 });$('#info').showModal();$('#info').scrollTop=mode===2?0:$('#pulse').offsetTop-45}
$('#family').onclick=()=>{family=1-family;$('#family').textContent=family?'Aft burns ⇄':'Aft sealed ⇄';draw()}
$('#temp').onclick=()=>{test=test=='hot'?'cold':'hot';trace=series(test);$('#temp').textContent=trace.r.F+'°F ⇄';draw()}
$('#play').onclick=()=>{t=0;play()}
$('#caption').addEventListener('click',e=>{if(e.target.id!=='inspectEdges')return
 stop();edges=!edges;draw();$('#inspectEdges').focus({preventScroll:true})
})
onresize=()=>{R.setPixelRatio(Math.min(2,devicePixelRatio));R.setSize(innerWidth,innerHeight);draw()};onresize()
function scrub(e){if(!hold)return
 if(mode)t=Math.min(endTime(),p.duration*sat((e.clientX-hold.left)/hold.width))
 else apart=sat(hold.f+(e.clientX-hold.x)/(.45*innerWidth))
 draw()}
canvas.onpointerdown=e=>{stop();canvas.setPointerCapture(e.pointerId);let rect=plot.getBoundingClientRect(),onPlot=mode===1&&e.clientX>=rect.left&&e.clientX<=rect.right&&e.clientY>=rect.top-10&&e.clientY<=rect.bottom+10
 hold={f:apart,x:e.clientX,left:onPlot?rect.left:0,width:onPlot?rect.width:innerWidth};scrub(e)}
canvas.onpointermove=scrub
function inspect(e){
 let r=new T.Raycaster();r.setFromCamera(new T.Vector2(e.clientX/innerWidth*2-1,1-e.clientY/innerHeight*2),cam)
 let found=r.intersectObject(root).find(hit=>{for(let o=hit.object;o;o=o.parent)if(!o.visible)return false;return true})
 if(!found)return
 if(found.object===grain){$('#status').textContent='Solid fuel · Measured 76.7 to 77.3 lb';return}
 let labels=new Map([[cover,'Hinged steel cover · Published rest 166°'],[bell,'Steel nozzle · Published tilt 20°'],[back,'Aluminium closure · Shape estimated'],[front,'Starter · Shown as a sealed unit'],[throat,'Graphite throat · Heat estimated'],[grain,'Solid fuel · Measured 76.7 to 77.3 lb'],[body,'Aluminium case · Published alloy 7075-T73']])
 for(let o=found.object;o;o=o.parent)if(labels.has(o)){
 $('#status').textContent=labels.get(o);break}
}
canvas.onpointerup=e=>{if(!hold)return;let tap=Math.abs(hold.x-e.clientX)<4;scrub(e);hold=false;if(mode)play();else if(tap)inspect(e)}
canvas.onpointercancel=()=>hold=false
onkeydown=e=>{if($('#info').open)return
 if(['1','2','3'].includes(e.key)){go(+e.key-1);return}
 if(e.key==' '&&e.target.tagName!=='BUTTON'){e.preventDefault();if(!mode)go(1);playing?stop():play();return}
 if(!['ArrowRight','ArrowLeft','Home','End'].includes(e.key))return
 stop();e.preventDefault();let n=e.key=='ArrowRight'?1:e.key=='ArrowLeft'?-1:e.key=='End'?100:-100
 if(mode)t=Math.min(endTime(),p.duration*sat(t/p.duration+n/70));else apart=sat(apart+.1*n);draw()}
