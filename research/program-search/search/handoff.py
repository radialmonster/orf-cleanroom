"""Pass results from one stage to the next; nothing here is typed in by hand. usage: handoff.py STEP"""
import glob, re, sys
from itertools import combinations
step = sys.argv[1]

def blocks(f):
    L = open(f).read().split('RESULTS\n')[1].strip().split('\n')
    return [(float(L[i].split()[1]), '\n'.join(L[i:i + 7])) for i in range(0, len(L), 7)]

def best_rule():
    """lowest scoring (R, C0) printed by the exhaustive refinement stages"""
    best = []
    for f in glob.glob('runs/e3.*.log') + glob.glob('runs/e4.*.log'):
        for l in open(f):
            m = re.match(r'score ([\d.]+) nodes \d+  R = (\S+)  C0 = (\S+)', l)
            if m:
                best.append((float(m[1]), m[2], m[3]))
    return min(best)

if step == 'table':        # rows stage, seed 1: the final table
    text = open('runs/rows.1.log').read().split('FINAL')[1]
    rows = re.findall(r'h=\d :\s+(.*)', text)
    open('runs/table_final.txt', 'w').write('\n'.join(rows) + '\n')
elif step == 'd1':         # best 12 of carry phase 1
    res = sorted(b for p in range(4) for b in blocks(f'runs/d1.{p}.log'))
    open('runs/d1_merged.txt', 'w').write(''.join(t + '\n' for _, t in res[:12]))
elif step == 'prediction':  # inputs for the prediction stages
    s, R, C = best_rule()
    print('rule used:', s, R, C)
    nb = 'W N NW NE WW NN X1 Y1 XY'.split()
    L1 = [f'{o}({a},{b})' for o in ('add', 'sub', 'min', 'max') for i, a in enumerate(nb) for j, b in enumerate(nb)
          if (o == 'sub' and i != j) or (o != 'sub' and i < j)] + [f'shr({a},{k})' for a in nb for k in (1, 2)]
    L2 = [f'shr({e},{k})' for e in L1 for k in (1, 2)] + [f'{o}({e},{b})' for e in L1 for b in nb for o in ('add', 'sub', 'min', 'max')] + [f'sub({b},{e})' for e in L1 for b in nb]
    P = nb + L1 + L2
    for part in range(4):
        open(f'runs/h1.in{part}.txt', 'w').write(''.join(f'P = {p}\nR = {R}\nV = add(P,R)\nC0 = {C}\nC1 = c1\n' for p in P[part::4]))
    nb = ['W', 'N', 'NW']
    pairs = list(combinations(nb, 2))
    cmp_ = [f'{o}({a},{b})' for a, b in pairs for o in ('lt', 'gt')]
    for a in nb:
        b, c = [x for x in nb if x != a]
        cmp_ += [f'lt({a},min({b},{c}))', f'gt({a},max({b},{c}))']
    absd = [f'abs(sub({a},{b}))' for a, b in pairs]
    ks = [2, 4, 8, 16, 32, 64, 128, 256]
    cond = cmp_ + [f'gt({d},{k})' for d in absd for k in ks] + [f'gt({a},{b})' for a in absd for b in absd if a != b]
    cond += [f'{o}({a},{b})' for a, b in combinations(cmp_, 2) for o in ('and', 'or')]
    cond += [f'{o}(gt({a},{k}),gt({b},{k}))' for a, b in combinations(absd, 2) for k in ks for o in ('and', 'or')]
    L1 = nb + [f'{o}({a},{b})' for o in ('add', 'sub', 'min', 'max') for a in nb for b in nb
               if a != b and (o == 'sub' or nb.index(a) < nb.index(b))] + [f'shr({a},{k})' for a in nb for k in (1, 2)]
    ops = L1[3:]
    L2 = [f'shr({e},{k})' for e in ops for k in (1, 2)] + [f'{o}({e},{b})' for e in ops for b in nb for o in ('add', 'sub', 'min', 'max')] + [f'sub({b},{e})' for e in ops for b in nb]
    open('runs/tree_cond.txt', 'w').write('\n'.join(cond) + '\n')
    open('runs/tree_leaf.txt', 'w').write('\n'.join(L1 + L2) + '\n')
elif step == 'final':      # decode all frames with what was found
    import subprocess
    s, R, C = best_rule()
    P = re.search(r'P = (\S+)', open('runs/tree.best').read())[1]
    subprocess.run([sys.executable, '-I', 'search/decode.py', P, R, C], check=True)
