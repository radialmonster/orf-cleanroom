"""Read and write the expression language the searches print, and translate it to C."""
import re

def parse(text):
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
            return (t,) + tuple(args)
        return t
    return node()

def show(n):
    return n if isinstance(n, str) else n[0] + '(' + ','.join(map(show, n[1:])) + ')'

def to_c(n):
    if isinstance(n, str):
        return f'({n})'
    op, a = n[0], [to_c(x) for x in n[1:]]
    two = {'add': '+', 'sub': '-', 'mul': '*', 'lt': '<', 'gt': '>', 'eq': '==', 'and': '&', 'or': '|', 'xor': '^'}
    if op in two: return f'({a[0]}{two[op]}{a[1]})'
    if op == 'shl': return f'((int)((unsigned){a[0]}<<({a[1]}&31)))'
    if op == 'shr': return f'({a[0]}>>({a[1]}&31))'
    if op == 'abs': return f'abs({a[0]})'
    if op == 'min': return f'mn({a[0]},{a[1]})'
    if op == 'max': return f'mx({a[0]},{a[1]})'
    if op == 'if': return f'({a[0]}?{a[1]}:{a[2]})'
    raise ValueError(op)

C_HELPERS = 'static inline int mn(int a,int b){return a<b?a:b;} static inline int mx(int a,int b){return a>b?a:b;}\n'

def best_rule(patterns):
    """lowest scoring (R, C0) among the score lines the refinement stages printed"""
    import glob
    found = []
    for pattern in patterns:
        for f in glob.glob(pattern):
            for line in open(f):
                m = re.match(r'score ([\d.]+) nodes \d+  R = (\S+)  C0 = (\S+)', line)
                if m:
                    found.append((float(m[1]), m[2], m[3]))
    return min(found)
