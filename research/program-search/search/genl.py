"""Stage L candidate code from the stage I expression and the stage I condition and leaf lists. Writes search/l_gen.h."""
import re
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from expr import parse, show, to_c as c_of
def to_c(text): return c_of(parse(text))
P = re.search(r'P = (\S+)', open('runs/tree.best').read())[1]

tree = parse(P)
leaves = []
def walk(n):
    if not isinstance(n, str) and n[0] == 'if':
        walk(n[2]); walk(n[3])
    elif show(n) not in leaves:
        leaves.append(show(n))
walk(tree)
def body(n, target):
    if not isinstance(n, str) and n[0] == 'if':
        return f'({to_c(show(n[1]))}?{body(n[2], target)}:{body(n[3], target)})'
    return f'(C?E:{to_c(show(n))})' if show(n) == target else to_c(show(n))
conds = open('runs/tree_cond.txt').read().split()
exps = open('runs/tree_leaf.txt').read().split()
with open('search/l_gen.h', 'w') as o:
    o.write(f'#define NC {len(conds)}\n#define NE {len(exps)}\n#define NS {len(leaves)}\n')
    for i, c in enumerate(conds): o.write(f'static int c{i}(int W,int N,int NW){{(void)W;(void)N;(void)NW;return {to_c(c)};}}\n')
    for i, e in enumerate(exps): o.write(f'static int e{i}(int W,int N,int NW){{(void)W;(void)N;(void)NW;return {to_c(e)};}}\n')
    for i, t in enumerate(leaves): o.write(f'static inline int s{i}(int W,int N,int NW,int C,int E){{return {body(tree, t)};}}\n')
    for name, items, p in (('CF', conds, 'c'), ('EF', exps, 'e')):
        o.write(f'static int (*const {name}[])(int,int,int)={{' + ','.join(f'{p}{i}' for i in range(len(items))) + '};\n')
    for name, items in (('CN', conds), ('EN', exps), ('SN', leaves)):
        o.write(f'static const char*{name}[]={{' + ','.join(f'"{x}"' for x in items) + '};\n')
print('leaves of the start tree:', leaves, '; candidates', len(conds) * len(exps) * len(leaves))
