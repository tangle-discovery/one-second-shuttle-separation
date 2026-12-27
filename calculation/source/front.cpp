// Historical reconstruction for two published Shuttle traces. Distances in inches.
#include <cmath>
#include <algorithm>
using namespace std;
extern "C" void shape(const double *a,const double *phys,double* tab,int n,int nq,int nz,int aft){
 const double r=a[0],h=a[1],tip=a[2],f=a[3],L=a[4],delta=a[5],dome=a[6],R=phys[0],half=M_PI/phys[1];
 const double pitch=1.5/n;
 fill(tab,tab+n+1,0.);
 for(int j=0;j<nq;j++){
  const double th=(j+.5)*half/nq,si=sin(th),co=cos(th);
  for(int k=0;k<nz;k++){
   double z=(k+.5)/nz;
   double c=tip-h+delta*(2*z-1)-dome*pow(max(0.,1-z*7.),2);
   double core=r;
   double cy=h+f,cx=sqrt((core+f)*(core+f)-cy*cy);
   double cross=cy*co-cx*si,mid=cx*co+cy*si;
   for(int i=0;i<=n;i++){
    double w=i*pitch,H=h+w;
    double d;
    if(H*co>c*si) d=c*co+sqrt(max(0.,H*H-c*c*si*si));
    else if(f>w && cross>=0 && H*co<cx*si)
      d=mid-sqrt(max(0.,(f-w)*(f-w)-cross*cross));
    else d=max(H/si,core+w);
    if(d>=R)break;
    // No outer burn source. Integrate only fuel with distance to free surface > w.
    tab[i]+=(R*R-d*d);
   }
  }
 }
 for(int i=0;i<=n;i++)tab[i]*=M_PI*(L-aft*i*pitch)/(nq*nz);
}
extern "C" void march(const double *tab,int n,const double *phys,double L,double rate,double cs,const double* rise,double* out,int m,double *info){
 double density=phys[2],At=phys[3],RT=cs*cs*phys[4]/386.08858,gas=0,d=0;
 double chamber=M_PI*phys[0]*phys[0]*L+phys[5],ejected=0,initial=0,step=1.5/n;
 auto vol=[&](double x){
  double u=x/step;
  if(u>=n)return 0.;
  int i=int(u);
  return tab[i]+(u-i)*(tab[i+1]-tab[i]);
 };
 double V=vol(0),P=rise[0];
 for(int i=0;i<m;i++){
  if(i<=80){P=rise[i];gas=P*(chamber-V)/RT;initial=gas;}
  out[i]=P;out[m+i]=d;
  double dw=.001*rate*pow(max(.00001,P/phys[6]),phys[7]);
  if(i<80)dw*=max(0.,min(1.,(P-15.)/500));
  d+=dw;double nv=vol(d);
  double produced=density*(V-nv);
  double coef=.001*At*386.08858/cs;
  double next=(gas+produced)/(coef+(chamber-nv)/RT);
  if(i>=80)ejected+=coef*next;
  else {ejected+=produced;}
  gas=next*(chamber-nv)/RT;P=next;V=nv;
 }
 info[0]=density*tab[0];info[1]=density*(tab[0]-V);info[2]=ejected;info[3]=gas-initial;
}
