// fit a picture with 2D Gaussians, front-to-back alpha compositing, Adam.  gs in.raw W H out.bin
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define P 9
static double u(){return rand()/(double)RAND_MAX;}
int W,H,N; float *I; float par[4000*P],m1[4000*P],m2[4000*P],gr[4000*P];
static float sg(float x){return 1/(1+expf(-x));}
static float *C,*T; 
int cmp(const void*a,const void*b){return 0;}
double pass(int back){ // returns mse
  int n=W*H; for(int i=0;i<n;i++){C[3*i]=C[3*i+1]=C[3*i+2]=0;T[i]=1;}
  static float *w=0,*Tb=0; static long cap=0; static long off[4001]; static int bx[4000][4]; long k=0;
  for(int g=0;g<N;g++){float*p=par+g*P; float s=3*fmaxf(expf(p[2]),expf(p[3])); int x0=fmaxf(0,floorf(p[0]-s)),x1=fminf(W-1,ceilf(p[0]+s)),y0=fmaxf(0,floorf(p[1]-s)),y1=fminf(H-1,ceilf(p[1]+s)); bx[g][0]=x0;bx[g][1]=x1;bx[g][2]=y0;bx[g][3]=y1; off[g]=k; if(x1>=x0&&y1>=y0)k+=(long)(x1-x0+1)*(y1-y0+1);}
  if(k>cap){cap=k*3/2;w=realloc(w,cap*4);Tb=realloc(Tb,cap*4);}
  for(int g=0;g<N;g++){float*p=par+g*P; float c=cosf(p[4]),s=sinf(p[4]),ix=expf(-p[2]),iy=expf(-p[3]),a=sg(p[8]); long q=off[g]; for(int y=bx[g][2];y<=bx[g][3];y++)for(int x=bx[g][0];x<=bx[g][1];x++,q++){float dx=x-p[0],dy=y-p[1],e=(c*dx+s*dy)*ix,f=(-s*dx+c*dy)*iy,z=a*expf(-.5f*(e*e+f*f)); int i=y*W+x; w[q]=z;Tb[q]=T[i]; for(int j=0;j<3;j++)C[3*i+j]+=T[i]*z*p[5+j]; T[i]*=1-z;}}
  double L=0; static float *B=0,*D=0; B=realloc(B,n*12);D=realloc(D,n*12); for(int i=0;i<3*n;i++){float d=C[i]+T[i/3]*.5f-I[i]; L+=d*d; D[i]=2*d; B[i]=.5f;}
  if(back){memset(gr,0,sizeof gr); for(int g=N-1;g>=0;g--){float*p=par+g*P,*G=gr+g*P; float c=cosf(p[4]),s=sinf(p[4]),ix=expf(-p[2]),iy=expf(-p[3]),a=sg(p[8]); long q=off[g]; for(int y=bx[g][2];y<=bx[g][3];y++)for(int x=bx[g][0];x<=bx[g][1];x++,q++){int i=y*W+x; float z=w[q],t=Tb[q],dw=0; for(int j=0;j<3;j++){dw+=t*(p[5+j]-B[3*i+j])*D[3*i+j]; G[5+j]+=t*z*D[3*i+j]; B[3*i+j]=z*p[5+j]+(1-z)*B[3*i+j];} float dx=x-p[0],dy=y-p[1],e=(c*dx+s*dy)*ix,f=(-s*dx+c*dy)*iy,h=dw*z; G[0]+=h*(e*c*ix-f*s*iy); G[1]+=h*(e*s*ix+f*c*iy); G[2]+=h*e*e; G[3]+=h*f*f; G[4]+=-h*(e*(-s*dx+c*dy)*ix+f*(-c*dx-s*dy)*iy); G[8]+=h*(1-a);}}}
  return L/(3.*n);}
void add(int k,float s){ pass(0); int n=W*H; double S=0; double *E=malloc(n*8); for(int i=0;i<n;i++){double e=0; for(int j=0;j<3;j++){double d=C[3*i+j]+T[i]*.5-I[3*i+j]; e+=d*d;} S+=e; E[i]=S;}
  // new ones go to the front
  memmove(par+k*P,par,N*P*4); memmove(m1+k*P,m1,N*P*4); memmove(m2+k*P,m2,N*P*4);
  for(int q=0;q<k;q++){double r=u()*S; int lo=0,hi=n-1; while(lo<hi){int m=(lo+hi)/2; if(E[m]<r)lo=m+1; else hi=m;} float*p=par+q*P; p[0]=lo%W;p[1]=lo/W;p[2]=p[3]=logf(s);p[4]=u()*3.14;for(int j=0;j<3;j++)p[5+j]=I[3*lo+j];p[8]=.8; memset(m1+q*P,0,P*4); memset(m2+q*P,0,P*4);} N+=k; free(E);}
int main(int c,char**v){W=atoi(v[2]);H=atoi(v[3]); int n=W*H; I=malloc(n*12);C=malloc(n*12);T=malloc(n*4); FILE*f=fopen(v[1],"rb"); if(fread(I,4,3*n,f)!=3*n)return 1; fclose(f); srand(3); f=fopen(v[4],"wb"); add(30,16);
  float lr[P]={.35,.35,.03,.03,.03,.012,.012,.012,.05}; int t=0; int it=0,tot=2600; double L=0;
  for(it=0;it<=tot;it++){ if(it==200)add(70,8); if(it==500)add(150,5); if(it==900)add(350,3); if(it==1400)add(600,2.2);
    L=pass(1); t++; float dec=it>1800?.4:1; for(int i=0;i<N*P;i++){m1[i]=.9f*m1[i]+.1f*gr[i]; m2[i]=.99f*m2[i]+.01f*gr[i]*gr[i]; par[i]-=dec*lr[i%P]*(m1[i]/(1-powf(.9,t)))/(sqrtf(m2[i]/(1-powf(.99,t)))+1e-9f);} for(int g=0;g<N;g++)for(int j=0;j<2;j++){float*p=par+g*P+2+j; if(*p<-.6)*p=-.6; if(*p>4)*p=4;}
    if(it%20==0){fwrite(&it,4,1,f);fwrite(&N,4,1,f);float l=L;fwrite(&l,4,1,f);fwrite(par,4,N*P,f); if(it%200==0)printf("%d N %d rmse %.4f\n",it,N,sqrt(L));}}
  fclose(f);return 0;}
