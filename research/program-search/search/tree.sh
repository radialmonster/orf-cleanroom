#!/bin/sh
# grow the prediction one branch at a time. usage: tree.sh ROUNDS startfile
cp $2 runs/tree.0.txt
r=0
while [ $r -lt $1 ]; do
  for p in 0 1 2 3; do search/tree $p 4 runs/tree.part$p.txt runs/tree.$r.txt > runs/tree.out$p 2> runs/tree.err$p & done; wait
  r=$((r+1))
  search/tree -1 1 runs/tree.$r.txt runs/tree.part0.txt runs/tree.part1.txt runs/tree.part2.txt runs/tree.part3.txt > runs/tree.best 2>/dev/null
  echo "round $r at $(date -u +%H:%M:%S): $(cat runs/tree.best)"
done
