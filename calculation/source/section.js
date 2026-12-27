import {sets} from './datasets.js'
import p from './parameters.json'
const el=s=>document.querySelector(s)
const chart=el('#petals'),c=chart.getContext('2d')
function panel(x,top,width,height,f,i,test,active,compact){
 const src=sets[0].edges[test+f],r=src.edges[i],v=src.areas[i]
 const scale=Math.min(width*2.25,(height-(compact?51:78))*2.05)
 const radius=(u,j)=>scale*(1-u[96-Math.abs(j-96)]/10000)
 const theta=j=>(j-96)*Math.PI/(96*p.slots)
 const y=top+scale+2
 const line=(u,back=false)=>{
  for(let j=0;j<=192;j++){
    const k=back?192-j:j,a=theta(k),d=u?radius(u,k):scale
    c.lineTo(x+d*Math.sin(a),y-d*Math.cos(a))
  }
 }
 const shade=c.createLinearGradient(0,top,0,top+scale*.45)
 shade.addColorStop(0,'#a76636');shade.addColorStop(1,'#462920')
 c.beginPath();line(null);line(r[1],true);c.closePath();c.fillStyle=shade;c.fill()
 c.lineWidth=1.3;c.beginPath();line(null);c.strokeStyle='#b1a89d';c.stroke()
 c.beginPath();line(r[0]);line(r[2],true);c.closePath();c.fillStyle='#91dfed';c.fill()
 c.beginPath();line(r[1]);c.strokeStyle='#ffca88';c.lineWidth=1;c.stroke()
 const text=(yOffset,txt,font,col)=>{c.fillStyle=col;c.font=font;c.textAlign='center';c.fillText(txt,x,top+height-yOffset)}
 const pct=n=>(n/10).toFixed(1)
 text(compact?33:51,(f?'Aft burns':'Aft sealed')+(active?' ●':''),compact?'13px Arial':'16px Arial',active?'#ffbd70':'#ececec')
 text(compact?15:25,pct(v[1])+'% left',compact?'16px Arial':'21px Arial','#fff6ea')
 text(0,pct(v[0])+' to '+pct(v[2])+'%',compact?'11px monospace':'13px monospace','#9fe1f2')
}
export function drawEdges(t,test,family){
 let w=chart.clientWidth,h=chart.clientHeight,i=Math.min(140,Math.round(t*100))
 if(chart.width!==2*w||chart.height!==2*h){chart.width=2*w;chart.height=2*h}
 c.setTransform(2,0,0,2,0,0);c.clearRect(0,0,w,h)
 for(let f=0;f<2;f++)panel(w*(.25+.5*f),2,w*.5,h-8,f,i,test,f===family,h<205||w<460)
 el('#secNote').textContent='Middle slice at '+(i/100).toFixed(2)+' s · Blue spans 95% of refits'
}
