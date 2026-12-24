"""Decode whole frames with expressions exactly as printed by the search, by translating them to C.
usage: python3 -I search/decode.py P R C0 [--out DIR]   (reads words/*.w, writes statistics and SHA-256)"""
import re, subprocess, sys, glob, os, hashlib, array

def to_c(text):
    tok = re.findall(r'-?\d+|[A-Za-z]\w*|[(),]', text)
    pos = 0
    def node():
        nonlocal pos
        t = tok[pos]; pos += 1
        if pos < len(tok) and tok[pos] == '(':
            pos += 1; args = [node()]
            while tok[pos] == ',':
                pos += 1; args.append(node())
            pos += 1
            two = dict(add='+', sub='-', mul='*', lt='<', gt='>', eq='==')
            two.update({'and': '&', 'or': '|', 'xor': '^'})
            a = args[0]
            if t in two: return f'({a}{two[t]}{args[1]})'
            if t == 'shl': return f'((int)((unsigned){a}<<({args[1]}&31)))'
            if t == 'shr': return f'({a}>>({args[1]}&31))'
            if t == 'abs': return f'abs({a})'
            if t == 'min': return f'mn({a},{args[1]})'
            if t == 'max': return f'mx({a},{args[1]})'
            if t == 'if': return f'({a}?{args[1]}:{args[2]})'
            raise ValueError(t)
        return f'({t})'
    return node()

P, R, C0 = sys.argv[1:4]
src = '''#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static inline int mn(int a,int b){return a<b?a:b;} static inline int mx(int a,int b){return a>b?a:b;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); unsigned hd[2]; if(fread(hd,4,2,f)!=2)return 1; int Wd=hd[0],Hd=hd[1];
  uint32_t*w=malloc(4L*Wd*Hd); int*v=malloc(4L*Wd*Hd); if(fread(w,4,(long)Wd*Hd,f)!=(size_t)((long)Wd*Hd))return 1;
  for(int y=0;y<Hd;y++){ int car[2]={0,0};
    for(int x=0;x<Wd;x++){ long i=(long)y*Wd+x; int h=(w[i]>>24)&7, m=w[i]&0xffffff, c0=car[x&1];
      int W=x>=2?v[i-2]:0, N=y>=2?v[i-2*Wd]:0, NW=(x>=2&&y>=2)?v[i-2*Wd-2]:0;
      int Rv=RULE_R; int R=Rv; int Pv=y<2?W:x<2?PRED_EDGE:PRED;
      int val=Pv+Rv; if(val<-65536)val=-65536; if(val>131071)val=131071; v[i]=val; car[x&1]=RULE_C; (void)R; (void)h; (void)m; (void)c0; (void)N; (void)NW; } }
  long low=0,high=0,first=-1; int lo=1<<30,hi=-(1<<30); double s=0;
  for(long i=0;i<(long)Wd*Hd;i++){ int q=v[i]; if(q<0)low++; if(q>4095)high++; if((q<0||q>4095)&&first<0)first=i/Wd; if(q<lo)lo=q; if(q>hi)hi=q; s+=q; }
  printf("min %d max %d mean %.1f below0 %ld above4095 %ld first_bad_row %ld\\n",lo,hi,s/((double)Wd*Hd),low,high,first);
  FILE*o=fopen(argv[2],"wb"); for(long i=0;i<(long)Wd*Hd;i++){ uint16_t u=(uint16_t)v[i]; fwrite(&u,2,1,o);} fclose(o); return 0; }
'''
pred = to_c(P)
# first two columns below row 1 have no left neighbour: the search evaluated P there too (missing neighbours read 0)
src = src.replace('PRED_EDGE', pred).replace('PRED', pred).replace('RULE_R', to_c(R)).replace('RULE_C', to_c(C0))
os.makedirs('decoded', exist_ok=True)
open('decoded/full.c', 'w').write(src)
subprocess.run(['gcc', '-O2', '-o', 'decoded/full', 'decoded/full.c'], check=True)
for f in sorted(glob.glob('words/*.w')):
    n = os.path.basename(f)[:-2]
    r = subprocess.run(['decoded/full', f, f'decoded/{n}.u16'], capture_output=True, text=True, check=True).stdout.strip()
    print(f'{n:9} {r}  sha256 {hashlib.sha256(open(f"decoded/{n}.u16","rb").read()).hexdigest()}', flush=True)
