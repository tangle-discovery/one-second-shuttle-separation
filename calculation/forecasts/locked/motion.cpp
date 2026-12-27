// Local right-handed vehicle axes +x noseward, +y starboard, +z ventral.
#include <cmath>
#include <algorithm>
#include "config.h"
using namespace std;
const double inch=.0254,deg=M_PI/180,lb=4.44822161526;
struct V{
 double x,y,z;
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator*(double a)const{return {x*a,y*a,z*a};}
 V mul(V a)const{return {x*a.x,y*a.y,z*a.z};}
 V inv()const{return {1/x,1/y,1/z};}
 double dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
 double norm()const{return sqrt(dot(*this));}
};
struct Q{
 double w=1; V v={};
 Q operator*(Q b)const{return {w*b.w-v.dot(b.v),b.v*w+v*b.w+v.cross(b.v)};}
 Q inv()const{return {w,v*(-1)};}
 V rotate(V r)const{return r+v.cross(r*w+v.cross(r))*2;}
};
struct Body{
 Q q;V x={},v={},w={},I={};
 void advance(V a,V M,double dt){
  V dw=(M-w.cross(I.mul(w))).mul(I.inv());
  V wm=w+dw*(dt*.5);
  w=w+(M-wm.cross(I.mul(wm))).mul(I.inv())*dt;
  V half=wm*(dt*.5);
  Q mid=q*Q{1,half*.5};
  V da=mid.rotate(a)*dt;
  x=x+(v+da*.5)*dt;v=v+da;
  double f=1./sqrt(1+half.dot(half));q=q*Q{f,half*f};
 }
};
double sq(double x){return x*x;}
V at(V pos,V axis,double station,double cg){return pos+axis*((cg-station)*inch);}
double pointLine(V point,V ctr,V ax,double a,double b){
 V d=point-ctr;return (d-ax*clamp(d.dot(ax),a,b)).norm();
}
double skins(V x,V ax,double cg){
 // Closest point of two finite capsule spines in tank frame.
 double a=(cg-skinEnd)*inch,b=(cg-skinStart)*inch,c=(shipStation-tankEnd)*inch,d=(shipStation-tankStart)*inch;
 double t=clamp(-(x.y*ax.y+x.z*ax.z)/max(1e-16,ax.y*ax.y+ax.z*ax.z),a,b);
 double s=clamp(x.x+ax.x*t,c,d);t=clamp(s*ax.x-x.dot(ax),a,b);
 V delta=x+ax*t;delta.x-=clamp(delta.x,c,d);
 return delta.norm()-(bodyRadius+tankRadius)*inch;
}
struct Jet{V force,moment;int shift;double size;};
constexpr int cells=10*6*11*5*5*12;
static inline void loadAir(const double* air,V travel,V axis,double side,double da,double db,double on,double dyn,double spread,V& f,V& m){
 // Linear interpolation within a simplex of the five-dimensional tunnel grid.
 double u[]={travel.x/(100*inch),1+travel.y/(50*inch),travel.z/(50*inch),
             3+(da-asin(clamp(axis.z,-1.,1.))/deg)/5,1+(db+side*atan2(axis.y,axis.x)/deg)/4};
 constexpr int inc[]={6*11*25*12,11*25*12,25*12,5*12,12},n[]={10,6,11,5,5};
 int order[5];double c[6]={};
 for(int i=0;i<5;i++){
  u[i]=clamp(u[i],0.,n[i]-1.0000001);int a=int(u[i]);air+=a*inc[i];u[i]-=a;
  int j=i;while(j>0&&u[order[j-1]]<u[i]){order[j]=order[j-1];j--;}order[j]=i;
 }
 double last=1;
 for(int j=0;j<=5;j++){
  double next=j==5?0:u[order[j]],factor=(last-next)*dyn*spread;
  for(int i=0;i<6;i++)c[i]+=factor*(air[i]+on*air[i+6]);
  if(j<5)air+=inc[order[j]];
  last=next;
 }
 f={-c[2],c[3],-c[0]};m=V{c[5],c[1],c[4]}*(refLength*inch);
}
constexpr int cols=26;
extern "C" void simulate(int count,int nsub,const double* air,const double* curves,const double* cases,double* outputs){
#pragma omp parallel for schedule(static) num_threads(2)
 for(int run=0;run<count;run++){
  const double* c=cases+run*32;
  double* out=outputs+run*(cols*29+24);
  int start=c[0],mask=c[1],late=c[2],legacy=c[3];
  double cg=c[4],I=c[5],mix=c[6],dyn=c[7]*area*lb,dt=step/nsub;
  Body ship,b[2];ship.I={shipInertia[0],shipInertia[1],shipInertia[2]};
  ship.w=V{starts[start][3],starts[start][4]*c[15],starts[start][5]}*deg;
  if(c[16]<0){ship.w.x*=-1;ship.w.z*=-1;}
  double minGap[8],minTime[8],first[8];for(int j=0;j<8;j++){minGap[j]=1e3;first[j]=-1;}
  Jet jets[16];double dz[2]={},refThrust=legacy?legacyForce/4:23000;
  double spread=deg*(legacy?legacyAngles[0]:atan2(axis[1],axis[2])/deg+c[10]);
  double lean=deg*(legacy?legacyAngles[1]:asin(axis[0])/deg+c[11]);
  for(int l=0;l<2;l++){
   double side=l?1:-1;
   b[l].x={(shipStation-cg)*inch,side*halfSpacing*inch,0};
   b[l].w=ship.w;b[l].v=ship.w.cross(b[l].x);b[l].I={rollInertia,I,I};
   for(int j=0;j<8;j++){
    int i=l*8+j;bool aft=j>=4;
    double theta=aft?aftAngles[j-4]*deg:20*deg;
    double radius=aft?aftRadius:noseOffsets[j][0],off=aft?0:noseOffsets[j][1];
    double sta=(legacy?legacyStations:stations)[aft?2:j/2];
    V r=V{cg-sta,side*(-radius*sin(theta)+off*cos(theta)),-radius*cos(theta)-off*sin(theta)}*inch;
    V f={sin(lean)*(aft?1:-1),side*cos(lean)*sin(spread),cos(lean)*cos(spread)};
    jets[i]={f,r.cross(f),int(round(c[12]/step))+(late&(1<<i)?50:0),mask&(1<<i)?0.:c[17+j]};
   }
  }
  V afs[2],ams[2],sf,sm;
  for(int k=0;k<=700*nsub;k++){
   int ix=k/nsub;
   double time=k*dt;
   double* row=out+ix/25*cols;
   double duty=0;
   for(int l=0;l<2;l++){
    auto& u=b[l];double side=l?1:-1;
    V pos=ship.q.inv().rotate(u.x-ship.x);
    Q rel=ship.q.inv()*u.q;V ax=rel.rotate({1,0,0});
    V nose=at(pos,ax,boosterNose,cg),tail=at(pos,ax,boosterNose+boosterLength,cg);
    dz[l]=nose.z;
    if(k%nsub==0){
     V mount=at(pos,ax,::forward,cg)+rel.rotate({0,-side*(halfSpacing-tankRadius-forwardGaps[1])*inch,0});
     V bolt={(shipStation-::forward)*inch,side*(halfSpacing-bodyRadius-forwardGaps[0])*inch,0};
     V stubPt={(shipStation-aft)*inch,side*(halfSpacing-stub[0])*inch,stub[1]*inch};
     double d[4]={skins(pos,ax,cg),pointLine(bolt,pos,ax,(cg-skinEnd)*inch,(cg-skinStart)*inch)-bodyRadius*inch,
      pointLine(mount,{},{1,0,0},(shipStation-tankEnd)*inch,(shipStation-tankStart)*inch)-tankRadius*inch,
      pointLine(stubPt,pos,ax,(cg-skinEnd)*inch,(cg-skinStart)*inch)-(bodyRadius+stub[2]+c[13])*inch};
     for(int j=0;j<4;j++){int id=l*4+j;
      if(d[j]<minGap[id]){minGap[id]=d[j];minTime[id]=time;}
      if(d[j]<=0&&first[id]<0)first[id]=time;
     }
     if(ix%25==0){
      auto r=row+13*l;
      r[0]=nose.x-(shipStation-boosterNose)*inch;r[1]=side*nose.y-halfSpacing*inch;r[2]=nose.z;
      r[3]=tail.x-(shipStation-boosterNose-boosterLength)*inch;r[4]=side*tail.y-halfSpacing*inch;r[5]=tail.z;
      r[6]=2*atan2(rel.v.x,rel.w);for(int j=0;j<4;j++)r[7+j]=d[j];
     }
    }
    V f={},m={};double unspent=0,cluster[2]={},baseline=0;
    for(int j=0;j<8;j++){
     auto& jet=jets[l*8+j];int a=ix-jet.shift;
     const double* v=curves+4*clamp(a,0,700);
     double thrust=0,burn=0;
     if(legacy){
      double elapsed=time-delay;
      thrust=elapsed<0?0:refThrust*clamp(1-(elapsed-legacyWeb)/legacyTail,0.,1.);
      burn=clamp(elapsed/legacyWeb,0.,1.);
     }else if(a>=0){thrust=v[0]*mix+v[1]*(1-mix);burn=v[2]*mix+v[3]*(1-mix);}
     int nominal=clamp(ix-int(round(c[12]/step)),0,700);
     baseline+=legacy?thrust:curves[4*nominal]*mix+curves[4*nominal+1]*(1-mix);
     double amp=jet.size*thrust;
     f=f+jet.force*(amp*lb);m=m+jet.moment*(amp*lb);
     cluster[j/4]+=amp;unspent+=jet.size>0?1-burn:1;
    }
    if(k%(25*nsub)==0){row[13*l+11]=cluster[0];row[13*l+12]=cluster[1];}
    double on=clamp(baseline/(refThrust*8.),0.,1.);
    duty+=on*.5;
    V &af=afs[l],&am=ams[l];
    if(k%nsub==0){
      V travel={(shipStation-boosterNose)*inch-nose.x,side*nose.y-halfSpacing*inch,nose.z};
      loadAir(air+l*cells,travel,ax,side,c[25+l],c[27+l],on,dyn,c[8+l],af,am);
    }
    V main={residual*lb*max(0.,1.-time/.65)*c[14],0,0};
    m=m+am+V{(cg-ref)*inch,0,0}.cross(af);
    u.advance((f+af+main)*(1./(spent+unspent*34.93)),m,dt);
   }
   if(k%nsub==0)loadAir(air+2*cells,V{4.,2.,5.}*(time*time),{1,0,0},1,0,0,duty,dyn,c[8],sf,sm);
   ship.advance(sf*(1./shipMass)+V{mainG*9.80665,0,0},sm,dt);
  }
  for(int j=0;j<8;j++){out[cols*29+j]=minGap[j];out[cols*29+8+j]=minTime[j];out[cols*29+16+j]=first[j];}
 }
}
