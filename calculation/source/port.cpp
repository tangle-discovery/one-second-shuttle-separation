// Historical, trace-constrained acoustic test. SI throughout, except delivered psi and mm/s.
// Constant RT. Uniform area along the axis changes with mean surface advance.
// Fixed extra storage is distributed along the port, independent of axial momentum.
#include <algorithm>
#include <cmath>
#include <vector>
using namespace std;
extern "C" int band(int n,int endms,const double* z,const double* geom,int m,double ds,
                    int law,double strength,double rough,double *out){
 const double psi=6894.757293,rt=z[0],cs=z[1],L=z[2],At=z[3],Acase=z[4],extra=z[5]/L,
   fuel=z[6],base=z[7],expn=z[8],ref=z[9],p0=z[10],dx=L/n,a=sqrt(rt);
 double w=z[11],ejected=0,initial=0,generated=0,peakN=0,peakR=0;
 int steps=ceil(.001*(a+300)/(.55*dx));double dt=.001/steps;
 vector<double> den(n),mom(n),src(n),F(n+1),H(n+1);
 double A=0,B=0,startA=0,rate=0,exitN=0;
 for(int k=0;k<=(endms-80)*steps;k++){
  int j=min(m-2,int(w/ds));double l=clamp(w/ds-j,0.,1.);
  A=Acase-(geom[2*j]*(1-l)+geom[2*j+2]*l)/L;
  B=max(0.,geom[2*j+1]*(1-l)+geom[2*j+3]*l);
  double D=4*A/max(B/L,2*sqrt(M_PI*A));
  if(k==0){
   startA=A;
   for(int i=0;i<n;i++){
    double u=(i+.5)/n*At*rt/(cs*A);
    den[i]=p0/rt*exp(-u*u/rt);mom[i]=den[i]*u;
    initial+=den[i]*(A+extra)*dx;
   }
  }
  F[0]=0;H[0]=A*(rt*den[0]-a*mom[0]);
  for(int i=1;i<n;i++){
   double u=mom[i-1]/den[i-1],v=mom[i]/den[i],s=a+max(abs(u),abs(v));
   F[i]=.5*A*(mom[i-1]+mom[i]-s*(den[i]-den[i-1]));
   H[i]=.5*A*(mom[i-1]*u+mom[i]*v+rt*(den[i-1]+den[i])-s*(mom[i]-mom[i-1]));
  }
  double U=At*rt/(cs*A),pf=(rt*den.back()+a*mom.back())/(1+a*U/rt);
  F[n]=At*pf/cs;H[n]=A*pf+F[n]*U;
  double sum=0;
  for(int i=0;i<=n;i++){
   double rho=i==n?pf/rt:den[i],g=abs(i==n?F[n]/A:mom[i]);
   double r=base*pow(rho*rt/ref,expn),er=0,N=0;
   if(g>1.e-8 && B>0){
    if(law==1 || law==2){
     double b=(law==1?53.:70.)*fuel/g, x=strength*2.86e-5*pow(g,.8)*pow(D,-.2)*exp(-b*r);
     // y exp(y) = b x, for the added rate y/b.
     double y=log1p(b*x);
     for(int step=0;step<4;step++){double ey=exp(y);y-=(y*ey-b*x)/((1+y)*ey);}
     er=y/b;
    }else if(law==3){
     double f=.165625/pow(log(rough/(3.7*D)),2),b=fuel*r/g/f;
     N=sqrt(2*f*g/(fuel*r)/(b+sqrt(b*b+4)));
     if(N>=.4928) er=max(0.,.03076*N-.01516)*.0254;
    }
   }
   peakN=max(N,peakN);peakR=max(peakR,er);
   if(i<n){src[i]=r+er;sum+=src[i];}else{rate=er;exitN=N;}
  }
  if(k%steps==0){
   auto q=out+k/steps*10;double current=0;
   for(int i=0;i<n;i++)current+=den[i]*(A+extra)*dx;
   q[0]=H[0]/A/psi;q[1]=pf/psi;q[2]=F[n]/A;q[3]=U/a;q[4]=rate*1000;
   q[5]=exitN;q[6]=peakN;q[7]=peakR*1000;q[8]=(initial+generated-ejected-current)/initial;q[9]=w;
  }
  if(k==(endms-80)*steps)break;
  double dw=dt*sum/n;
  w+=dw;
  j=min(m-2,int(w/ds));l=clamp(w/ds-j,0.,1.);
  double An=Acase-(geom[2*j]*(1-l)+geom[2*j+2]*l)/L;
  if(An<A-1.e-12 || !(An>0))return 1;
  double produced=fuel*(An-A);generated+=L*produced;ejected+=dt*F[n];
  for(int i=0;i<n;i++){
   den[i]=(den[i]*(A+extra)+dt/dx*(F[i]-F[i+1])+produced*src[i]*n/sum)/(An+extra);
   mom[i]=(mom[i]*A+dt/dx*(H[i]-H[i+1]))/An;
   if(!(den[i]>0) || abs(mom[i])>den[i]*300)return 2;
  }
 }
 return 0;
}
