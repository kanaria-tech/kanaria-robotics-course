// how punctual is a loop of 1 kHz? writes a histogram.  jit seconds file
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <stdint.h>
int cmp(const void*a,const void*b){double x=*(double*)a-*(double*)b;return x<0?-1:x>0;}
int main(int c,char**v){int n=atoi(v[1])*1000;double*l=malloc(n*8);struct timespec t,q;clock_gettime(CLOCK_MONOTONIC,&t);for(int i=0;i<n;i++){t.tv_nsec+=1000000;if(t.tv_nsec>=1000000000){t.tv_nsec-=1000000000;t.tv_sec++;}clock_nanosleep(CLOCK_MONOTONIC,TIMER_ABSTIME,&t,0);clock_gettime(CLOCK_MONOTONIC,&q);l[i]=(q.tv_sec-t.tv_sec)*1e6+(q.tv_nsec-t.tv_nsec)*1e-3;}FILE*f=fopen(v[2],"wb");fwrite(l,8,n,f);fclose(f);qsort(l,n,8,cmp);double s=0;for(int i=0;i<n;i++)s+=l[i];printf("cycles %d  mean %.0f us  median %.0f  99%% %.0f  99.9%% %.0f  max %.0f  later than 1 ms: %d\n",n,s/n,l[n/2],l[n*99/100],l[n*999/1000],l[n-1],({int k=0;for(int i=0;i<n;i++)k+=l[i]>1000;k;}));}
