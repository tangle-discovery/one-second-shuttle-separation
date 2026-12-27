import p from './parameters.json'
export function series(test){
 const r=p[test],a=r.trace,t0=r.start+r.web, pressure=t=>{
 let i=a.findIndex(v=>v[0]>=t)
 if(i<1)return i<0?a.at(-1)[1]:a[0][1]
 let [x,y]=a[i-1],[x1,y1]=a[i]
 return y+(y1-y)*(t-x)/(x1-x)}
 function force(t){
 const a=r.force;let i=a.findIndex(v=>v[0]>=t)
 if(i<1)return t>=2?a.at(-1)[1]:0
 let [x,y]=a[i-1],[x1,y1]=a[i]
 return y+(y1-y)*(t-x)/(x1-x)}
 let integral=[0]
 for(let i=1;i<=2000;i++)integral.push(integral[i-1]+force((i-.5)/1000)*.001)
 let split=integral[Math.round(t0*1000)],full=integral.at(-1)
 function spent(t){let f=integral[Math.round(t*1000)]
 return f<split? r.webImpulse*f/split:r.webImpulse+(r.impulse-r.webImpulse)*(f-split)/(full-split)}
 return {force,pressure,spent,r,t0}
}
export function remaining(w,theta,q){
 const [r,h,tip,f]=q,cy=h+f,cx=Math.sqrt((r+f)**2-cy**2),H=h+w,c=tip-h,si=Math.sin(theta),co=Math.cos(theta)
 const cross=cy*co-cx*si,mid=cx*co+cy*si
 let d
 if(H*co>c*si)d=c*co+Math.sqrt(Math.max(0,H*H-c*c*si*si))
 else if(f>w&&cross>=0&&H*co<cx*si)d=mid-Math.sqrt(Math.max(0,(f-w)**2-cross*cross))
 else d=Math.max(H/si,r+w)
 return Math.min(p.grain.R,d)
}
