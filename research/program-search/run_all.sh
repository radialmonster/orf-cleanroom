#!/bin/sh
# Rerun the whole search from the raw files. Needs gcc, Python 3, x86-64 Linux, 4 cores.
# Put the raw files in data/zenodo/*.ORF and data/rpu/{1993.ORF,1995.ORI,1997.ORI}, then: sh run_all.sh
set -e
cd "$(dirname "$0")"
mkdir -p words runs decoded
say() { echo "== $(date -u +%H:%M:%S) $*"; }
say unpack
ls data/zenodo/*.ORF data/rpu/* | xargs -P 4 -n 1 python3 -I search/unpack.py words
sed "s/#define MAXN 64/#define MAXN 160/; s/char buf\\[4096\\]/char buf[16384]/" search/core.h > search/core_big.h
for p in rows rank carry refine tree; do gcc -O3 -march=native -o search/$p search/$p.c -lm; done
say "rows 0 and 1: learn a table (three seeds and the shuffled-word control)"
for s in 1 2 3; do search/rows -seed $s -iters 1000000 > runs/rows.$s.log & done
search/rows -seed 1 -iters 1000000 -shuffle > runs/rows_shuffled.log & wait
python3 -I search/handoff.py table
say "expressions that match the table and lose no words"
DARK=1 search/rank runs/table_final.txt words/P1010009.w words/P1010011.w words/P1010013.w words/P1010017.w words/P1010018.w words/P1010019.w > runs/rank_dark.log
say "carried values"
for p in 0 1 2 3; do search/carry 1 $p 4 runs/init_lossless.txt > runs/d1.$p.log & done; wait
python3 -I search/handoff.py d1
for p in 0 1 2 3; do search/refine shift $p 4 runs/e3.$p.txt > runs/e3.$p.log & done; wait
for p in 0 1 2 3; do search/refine wrap $p 4 runs/e4.$p.txt > runs/e4.$p.log & done; wait
say "prediction: tree growth (stage I)"
python3 -I search/handoff.py prediction
for p in 0 1 2 3; do search/tree -1 1 runs/h1.out$p.txt runs/h1.in$p.txt > runs/h1.log$p & done; wait
cat runs/h1.out[0-3].txt > runs/tree.start.txt
GROWONLY=1 sh search/tree.sh 4 runs/tree.start.txt
cp runs/tree.4.txt runs/tree.grown.txt
sh search/tree.sh 4 runs/tree.grown.txt
say "prediction: branches for large differences (stage L)"
python3 -I search/resid.py words runs/r
python3 -I search/genl.py
gcc -O2 -march=native -o search/l search/l.c -lm
for p in 0 1 2 3; do search/l $p 4 runs/l.$p.txt > runs/l.$p.log & done; wait
say "decode every frame"
python3 -I search/final.py | tee runs/full_decode.txt
say done
