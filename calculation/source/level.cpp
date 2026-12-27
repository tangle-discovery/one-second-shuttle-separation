// Check the sectional approximation of front.cpp by independent normal propagation.
// Distances in mm. Angular symmetry through slot and vane. Fuel has positive sign.
#include <algorithm>
#include <cmath>
#include <vector>
using namespace std;
using Vec=vector<double>;
inline double sq(double x){return x*x;}
inline double weno(double a,double b,double c,double d,double e){
  double k=13./12., eps=1e-6;
  double A=.1/sq(eps+k*sq(a-2*b+c)+.25*sq(a-4*b+3*c));
  double B=.6/sq(eps+k*sq(b-2*c+d)+.25*sq(b-d));
  double C=.3/sq(eps+k*sq(c-2*d+e)+.25*sq(3*c-4*d+e));
  return (A*(2*a-7*b+11*c)+B*(-b+5*c+2*d)+C*(2*c+5*d-e))/(6*(A+B+C));
}
// Squared Godunov derivative along one coordinate. Minus of the right
// derivative is the left derivative in the reversed coordinate system.
inline double god(const double* p,int s,double id){
  double a=(p[-2*s]-p[-3*s])*id,b=(p[-s]-p[-2*s])*id;
  double c=(p[0]-p[-s])*id,d=(p[s]-p[0])*id;
  double e=(p[2*s]-p[s])*id,f=(p[3*s]-p[2*s])*id;
  return sq(max(0.,max(weno(a,b,c,d,e),-weno(f,e,d,c,b))));
}
struct Node{double r,t,v;};
// Triangle in (r,theta). Integrate r dr dtheta on the fuel side. Join zero
// crossings by chords. Return fuel area in mm² and free length in mm.
struct Surface{
 double area=0,length=0;
 void tri(Node a,Node b,Node c,double half){
   int n=(a.v>0)+(b.v>0)+(c.v>0);
   if(!n)return;
   double all=half*(a.r+b.r+c.r)/3;
   if(n==3){area+=all;return;}
   if((b.v>0)==(a.v>0))swap(a,c);
   else if((c.v>0)==(a.v>0))swap(a,b);
   double u=a.v/(a.v-b.v),v=a.v/(a.v-c.v);
   double x=a.r+u*(b.r-a.r),y=a.r+v*(c.r-a.r);
   double dt=u*(b.t-a.t)-v*(c.t-a.t);
   double sub=half*u*v*(a.r+x+y)/3;
   area+=n==1?sub:all-sub;
   length+=sqrt(sq(x-y)+4*x*y*sq(sin(dt/2)));
 }
};
extern "C" void section(const double* x,int slots,double R,double h,int bins,double pitch,double* out){
  double r=x[0],w=x[1],c=x[2]-w,f=x[3],cy=w+f,cx=sqrt(sq(r+f)-sq(cy));
  int nr=ceil((R-r)/h)+7,nt=ceil(R*M_PI/slots/h),s=nt+7;
  double ht=M_PI/slots/nt,r0=R-h*nr;
  Vec p(s*(nr+7)),a(p.size()),b(p.size());
  auto id=[&](int i,int j){return (i+3)*s+j+3;};
  for(int i=0;i<=nr;i++)for(int j=0;j<=nt;j++){
    double z=r0+i*h,X=z*cos(j*ht),Y=z*sin(j*ht);
    // Distances to the four tangent pieces of the starting outline.
    p[id(i,j)]=X>=c?hypot(X-c,Y)-w:X>=cx?Y-w:
       Y*cx<=X*cy?f-hypot(X-cx,Y-cy):z-r;
  }
  auto stage=[&](Vec& in,Vec& dst,double alpha,double dt){
    for(int i=0;i<=nr;i++)for(int k=1;k<=3;k++){
      in[id(i,-k)]=in[id(i,k)];in[id(i,nt+k)]=in[id(i,nt-k)];
    }
    // Outflow into inert material. Extend the normal slope at both radii.
    // No negative ghost at the wall, no wall segment counted in length.
    for(int j=0;j<=nt;j++)for(int k=1;k<=3;k++){
      in[id(-k,j)]=in[id(0,j)]+k*(in[id(0,j)]-in[id(1,j)]);
      in[id(nr+k,j)]=in[id(nr,j)]+k*(in[id(nr,j)]-in[id(nr-1,j)]);
    }
    for(int i=0;i<=nr;i++){
      double it=1/((r0+i*h)*ht);
      for(int j=0;j<=nt;j++){
        int m=id(i,j);const double* y=&in[m];
        double v=in[m]-dt*sqrt(god(y,s,1/h)+god(y,1,it));
        dst[m]=alpha*v+(1-alpha)*p[m];
      }
    }
  };
  int steps=ceil(pitch*(1/h+1/(r0*ht))/.8);
  double dt=pitch/steps;
  for(int k=0;k<=bins;k++){
    Surface t;
    for(int i=0;i<nr;i++)for(int j=0;j<nt;j++){
      int m=id(i,j);double ri=r0+i*h;
      Node A{ri,0,p[m]},B{ri+h,0,p[m+s]},C{ri+h,ht,p[m+s+1]},D{ri,ht,p[m+1]};
      t.tri(A,B,C,h*ht/2);t.tri(A,C,D,h*ht/2);
    }
    out[2*k]=t.area*2*slots;out[2*k+1]=t.length*2*slots;
    if(k==bins||t.area==0)break;
    for(int l=0;l<steps;l++){
      stage(p,a,1.,dt);stage(a,b,.25,dt);stage(b,p,2./3,dt);
    }
  }
}
