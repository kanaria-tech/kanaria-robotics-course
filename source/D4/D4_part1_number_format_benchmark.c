// speed of one long dot product in three number formats, one core. gcc -O3 -march=native -ffast-math bench.c -lm
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <time.h>
#include <immintrin.h>
#define N 4096
static double now(){struct timespec t;clock_gettime(CLOCK_THREAD_CPUTIME_ID,&t);return t.tv_sec+1e-9*t.tv_nsec;}
__attribute__((noinline)) float df(const float*a,const float*b){__m512 s[8];for(int i=0;i<8;i++)s[i]=_mm512_setzero_ps();for(int i=0;i<N;i+=128)for(int j=0;j<8;j++)s[j]=_mm512_fmadd_ps(_mm512_loadu_ps(a+i+16*j),_mm512_loadu_ps(b+i+16*j),s[j]);for(int j=1;j<8;j++)s[0]=_mm512_add_ps(s[0],s[j]);return _mm512_reduce_add_ps(s[0]);}
__attribute__((noinline)) int di(const uint8_t*a,const int8_t*b){__m512i s[8];for(int i=0;i<8;i++)s[i]=_mm512_setzero_si512();for(int i=0;i<N;i+=512)for(int j=0;j<8;j++)s[j]=_mm512_dpbusd_epi32(s[j],_mm512_loadu_si512(a+i+64*j),_mm512_loadu_si512(b+i+64*j));for(int j=1;j<8;j++)s[0]=_mm512_add_epi32(s[0],s[j]);return _mm512_reduce_add_epi32(s[0]);}
__attribute__((noinline)) long db(const uint64_t*a,const uint64_t*b){__m512i s=_mm512_setzero_si512();for(int i=0;i<N/64;i+=8)s=_mm512_add_epi64(s,_mm512_popcnt_epi64(_mm512_xor_si512(_mm512_loadu_si512(a+i),_mm512_loadu_si512(b+i))));return N-2*_mm512_reduce_add_epi64(s);}
__attribute__((noinline,target("no-avx512f,no-avx2,popcnt"),optimize("no-tree-vectorize"))) long d64(const uint64_t*a,const uint64_t*b){long s=0;for(int i=0;i<N/64;i++)s+=__builtin_popcountll(a[i]^b[i]);return N-2*s;}
__attribute__((noinline,optimize("no-tree-vectorize","no-fast-math"))) float dfs(const float*a,const float*b){float s=0;for(int i=0;i<N;i++)s+=a[i]*b[i];return s;}
int main(){static float fa[N],fb[N];static uint8_t ia[N];static int8_t ib[N];static uint64_t ba[N/64],bb[N/64];srand(1);long ref=0;for(int i=0;i<N;i++){int x=rand()&1,y=rand()&1;fa[i]=x?1:-1;fb[i]=y?1:-1;ref+=(x==y)?1:-1;ia[i]=rand()&255;ib[i]=(rand()&255)-128;ba[i/64]|=(uint64_t)x<<(i%64);bb[i/64]|=(uint64_t)y<<(i%64);}
 printf("same answer: loop %ld float %.0f binary %ld %ld\n",ref,df(fa,fb),db(ba,bb),d64(ba,bb));volatile double sink=0;double best[5];for(int k=0;k<5;k++)best[k]=1e9;int R[5]={20000,60000,300000,100000,3000};
 for(int rep=0;rep<60;rep++)for(int k=0;k<5;k++){double t=now();double s=0;for(int r=0;r<R[k];r++){__asm__ volatile(""::: "memory");s+=k==0?df(fa,fb):k==1?di(ia,ib):k==2?db(ba,bb):k==3?d64(ba,bb):dfs(fa,fb);}t=(now()-t)/R[k];sink+=s;if(t<best[k])best[k]=t;}
 const char*n[5]={"float32 vector","int8 vector","binary vector","binary 64-bit words","float32 one by one"};for(int k=0;k<5;k++)printf("%-22s %7.1f ns   %7.1f billion connections per second\n",n[k],best[k]*1e9,N/best[k]/1e9);
 // cellular automaton: rule 30 on 64*1024 cells, 64 cells per word
 enum{M=1024};static uint64_t c[M],d[M];for(int i=0;i<M;i++)c[i]=((uint64_t)rand()<<33)^((uint64_t)rand()<<10)^rand();double b=1e9;for(int rep=0;rep<200;rep++){double t=now();for(int r=0;r<200;r++){for(int i=0;i<M;i++){uint64_t l=(c[i]>>1)|(c[(i+M-1)%M]<<63),q=(c[i]<<1)|(c[(i+1)%M]>>63);d[i]=l^(c[i]|q);}for(int i=0;i<M;i++){uint64_t l=(d[i]>>1)|(d[(i+M-1)%M]<<63),q=(d[i]<<1)|(d[(i+1)%M]>>63);c[i]=l^(d[i]|q);}}t=(now()-t)/400;if(t<b)b=t;}printf("rule 30: %.0f billion cells per second (one core) %llu\n",M*64/b/1e9,(unsigned long long)(c[5]&1));return 0;}
