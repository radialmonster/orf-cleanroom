"""Put the stage L result into the stage I expression (mechanically) and decode every frame with it."""
import re, glob, subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from expr import parse, show, best_rule
rows = []
for f in glob.glob('runs/l.*.txt'):
    for line in open(f):
        m = re.match(r'([\d.]+) (\S+) leaf (\S+) -> if\((\S+),leaf\)$', line.strip())
        if m:
            rows.append((float(m[1]), float(m[2]), m[3], m[4]))
score, bad, leaf, rest = min(rows)
assert bad == 0, 'no candidate without impossible pixels'
cond, then = [show(a) for a in parse('pair(' + rest + ')')[1:]]
def substitute(n):
    if not isinstance(n, str) and n[0] == 'if':
        return ('if', n[1], substitute(n[2]), substitute(n[3]))
    return ('if', parse(cond), parse(then), n) if show(n) == leaf else n
P = show(substitute(parse(re.search(r'P = (\S+)', open('runs/tree.best').read())[1])))
_, R, C = best_rule(['runs/e3.*.log', 'runs/e4.*.log'])
print('P  =', P); print('R  =', R); print('C0 =', C, flush=True)
subprocess.run([sys.executable, '-I', 'search/decode.py', P, R, C], check=True)
