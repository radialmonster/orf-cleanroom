/* l.c : stage L. usage: l part nparts out    (residuals in $RDIR, default runs/r) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static inline int mn(int a,int b){return a<b?a:b;} static inline int mx(int a,int b){return a>b?a:b;}
#include "l_gen.h"
#define NF 14
static const char*nm[NF]={"P1010015","1993","1995","1997","P1010009","P1010013","P1010017","P1010010","P1010011","P1010012","P1010014","P1010016","P1010018","P1010019"};
static const int dark[NF]={0,0,0,0,1,1,1,0,1,0,0,0,1,1};
static long W[NF],H[NF]; static int*R[NF],*V[NF]; static int L[NF]; static float lg[1<<16];
typedef struct { int c,e,s; } C;
static double eval(C c,int rows,int nf,double cutoff,double*bad_out){
  int (*cf)(int,int,int)=CF[c.c],(*ef)(int,int,int)=EF[c.e];
  double bad=0,sm=0; long n=0, total=0; for(int k=0;k<nf;k++){ long rr=rows<H[k]?rows:H[k]; total+=(rr-2)*(W[k]-2); }
  for(int k=0;k<nf;k++){ long w=W[k]; int*v=V[k],*r=R[k]; long rr=rows<H[k]?rows:H[k]; int low=dark[k]?L[k]-25:0;
    for(long y=2;y<rr;y++){ int*cur=v+y*w,*up=cur-2*w,*res=r+y*w;
      for(int x=0;x<2;x++){ cur[x]=up[x]+res[x]; if(cur[x]<-100000)cur[x]=-100000; if(cur[x]>100000)cur[x]=100000; }
      for(long x=2;x<w;x++){ int Wv=cur[x-2],Nv=up[x],nw=up[x-2]; int C_=cf(Wv,Nv,nw),E_=C_?ef(Wv,Nv,nw):0; int pv;
        switch(c.s){ case 0: pv=s0(Wv,Nv,nw,C_,E_); break; case 1: pv=s1(Wv,Nv,nw,C_,E_); break; case 2: pv=s2(Wv,Nv,nw,C_,E_); break; default: pv=0; }
        int val=pv+res[x]; if(val<-100000)val=-100000; else if(val>100000)val=100000; cur[x]=val;
        if(val<low||val>4095) bad+=1;
        int d1=abs(val-cur[x-2]),d2=abs(val-up[x]); sm+=lg[d1<65535?d1:65535]+lg[d2<65535?d2:65535]; n++; }
      if(bad/total*1000+0 > cutoff) { if(bad_out)*bad_out=bad/total; return 1e9; } } }
  if(bad_out)*bad_out=bad/n; return bad/n*1000+sm/n;
}
typedef struct{double s;C c;}S;
static int cmp(const void*a,const void*b){double x=((const S*)a)->s,y=((const S*)b)->s;return x<y?-1:x>y;}
int main(int argc,char**argv){
  int part=atoi(argv[1]),np=atoi(argv[2]); const char*out=argv[3];
  const char*dir=getenv("RDIR")?getenv("RDIR"):"runs/r";
  for(int i=0;i<(1<<16);i++)lg[i]=log2f(1.0f+i);
  for(int k=0;k<NF;k++){ char p[256]; snprintf(p,sizeof p,"%s/%s.r",dir,nm[k]); FILE*f=fopen(p,"rb"); if(!f){perror(p);return 1;} unsigned hd[2]; if(fread(hd,4,2,f)!=2)return 1; W[k]=hd[0];H[k]=hd[1];
    R[k]=malloc(4*W[k]*H[k]); V[k]=malloc(4*W[k]*H[k]); if(fread(R[k],4,W[k]*H[k],f)!=(size_t)(W[k]*H[k]))return 1; fclose(f);
    for(int y=0;y<2;y++)for(long x=0;x<W[k];x++)V[k][y*W[k]+x]=(x>=2?V[k][y*W[k]+x-2]:0)+R[k][y*W[k]+x];
    L[k]=V[k][100]; }
  setvbuf(stdout,0,_IOLBF,0);
  S*all=malloc(sizeof(S)*(long)NC*NE*NS); long na=0;
  for(int ci=0;ci<NC;ci++)for(int ei=0;ei<NE;ei++)for(int si=0;si<NS;si++){ if((ci*NE*NS+ei*NS+si)%np!=part)continue; C c={ci,ei,si};
     if(eval(c,12,1,0.0,0)>=1e8)continue;   /* round 0: rows 2..11 of the saturated frame */
     double sc=eval(c,122,7,0.0,0); if(sc<1e8){all[na].s=sc;all[na].c=c;na++;} }
  qsort(all,na,sizeof(S),cmp); long n2=na<600/np?na:600/np; printf("round 1: %ld passed; best %.4f\n",na,all[0].s);
  for(long i=0;i<n2;i++) all[i].s=eval(all[i].c,600,7,0.0,0);
  qsort(all,n2,sizeof(S),cmp); long n3=n2<40/np?n2:40/np; printf("round 2: best %.4f\n",all[0].s);
  for(long i=0;i<n3;i++){ all[i].s=eval(all[i].c,100000,14,1e8,0); }
  qsort(all,n3,sizeof(S),cmp);
  FILE*o=fopen(out,"w"); for(long i=0;i<n3;i++){ double bad; eval(all[i].c,100000,14,1e8,&bad); fprintf(o,"%.6f %.3g leaf %s -> if(%s,%s,leaf)\n",all[i].s,bad,SN[all[i].c.s],CN[all[i].c.c],EN[all[i].c.e]); if(i>=5)break; } fclose(o);
  return 0;
}
