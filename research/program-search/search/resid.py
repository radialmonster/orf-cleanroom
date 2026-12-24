"""Residual of every pixel from the words alone, using R and C0 as printed by the search.
usage: resid.py WORDSDIR OUTDIR"""
import sys, os, glob, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from expr import parse, to_c, best_rule, C_HELPERS
score, R, C = best_rule(['runs/e3.*.log', 'runs/e4.*.log'])
print('rule', score, R, C)
src = '''#include <stdio.h>
#include <stdlib.h>
''' + C_HELPERS + '''int main(int argc,char**argv){ FILE*f=fopen(argv[1],"rb"); unsigned hd[2]; if(fread(hd,4,2,f)!=2)return 1; long W=hd[0],H=hd[1];
 unsigned*w=malloc(4*W*H); int*r=malloc(4*W*H); if(fread(w,4,W*H,f)!=(size_t)(W*H))return 1;
 for(long y=0;y<H;y++){ int car[2]={0,0}; for(long x=0;x<W;x++){ long i=y*W+x; int h=(w[i]>>24)&7,m=w[i]&0xffffff,c0=car[x&1]; int R=RULE_R; r[i]=R; car[x&1]=RULE_C; (void)h;(void)m;(void)c0; }}
 FILE*o=fopen(argv[2],"wb"); fwrite(hd,4,2,o); fwrite(r,4,W*H,o); fclose(o); return 0; }
'''
words, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
open(out + '/resid.c', 'w').write(src.replace('RULE_R', to_c(parse(R))).replace('RULE_C', to_c(parse(C))))
subprocess.run(['gcc', '-O2', '-o', out + '/resid', out + '/resid.c'], check=True)
for f in sorted(glob.glob(words + '/*.w')):
    subprocess.run([out + '/resid', f, f'{out}/{os.path.basename(f)[:-2]}.r'], check=True)
