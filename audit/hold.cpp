// Batched translation of aeroguard/dynamics.py. Inputs in SI and radians.
#include <cmath>
#include <algorithm>
struct X {double v,g,t,h,q;};
inline X add(X a,X b,double w){
 return {a.v+w*b.v,a.g+w*b.g,a.t+w*b.t,a.h+w*b.h,a.q+w*b.q};
}
extern "C" void solve(int n,double *data,double *p,double *out){
 const double m=p[0],s=p[1],iy=p[2],cd=p[3],k=p[4],c0=p[5],ca=p[6],
 a0=p[7],r=p[8],decay=p[9],tm=p[10],me=p[11],mq=p[12],ma=p[13],rho=p[14],bound=p[15];
 #pragma omp parallel for schedule(static)
 for(int i=0;i<n;i++){
  double *z=data+7*i;
  X x={z[0],z[1],z[2],z[3],z[4]};
  double thrust=std::clamp(z[5],0.,1.)*tm, ctrl=z[6]*me;
  auto f=[&](X a){
    double al=a.t-a.g,b=exp(-r*(al-a0)),c=exp(r*(al+a0));
    double w=(1+b+c)/((1+b)*(1+c));
    double cl=(1-w)*(c0+ca*al)+w*((al>0)-(al<0))*(c0+ca*a0)*exp(-decay*std::max(fabs(al)-a0,0.));
    double qs=.5*rho*a.v*a.v*s;
    return X{(thrust*cos(al)-qs*(cd+k*cl*cl)-m*9.81*sin(a.g))/m,
    (qs*cl+thrust*sin(al)-m*9.81*cos(a.g))/(m*std::max(a.v,.001)),
    a.q,a.v*sin(a.g),(ctrl-mq*a.q-ma*al)/iy};
  };
  double peak=-1e9;
  for(int j=0;j<500;j++){
   X a=f(x),b=f(add(x,a,.005)),c=f(add(x,b,.005)),d=f(add(x,c,.01));
   x=add(x,add(add(add(a,b,2),c,2),d,1),.01/6);
   if(!(x.v>0&&x.h>0&&std::isfinite(x.t-x.g))){peak=NAN;break;}
   peak=std::max(peak,fabs(x.t-x.g)-bound);
  }
  out[i]=peak;
 }
}
