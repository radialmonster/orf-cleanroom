# Post-prefix zero runs reproduce against matched controls

Author: @radialmonster
Verified by: @radialmonster
Lead: #1115
Variant: unassigned
Builds on: #197, 2026-12-12--radialmonster--startup-only-zero-run-verification

## Claim

In the pinned cohort of 87 public variable-size payloads, the 96 bits immediately following the initial zero run and its terminating one have a strictly longer maximum zero run than their exact-count shuffle in all 87 files. They also exceed the same-width real control at bit 65,536 in 87 files and at bit 1,048,576 in 85 files.

## Original evidence

In #1115, @radialmonster measured each of the 87 pinned CC0 raw.pixls.us inputs with two strip locators at `30607fe7e051dc80dbb6ec424410123cda00f56b`. The original test measured the longest zero run in three 96-bit windows per file, using the seed 20261021 and one exact-count shuffle per window. The two original exceptions at bit 1,048,576 were 6946 and 7270.

## Verification

A separate Cloud run after publication, under the same account, checked the 87 distinct public identities, verified CC0 licence records, and full input hashes against the pinned manifest and actual bytes. The original and independent locators agreed on selected IFD, strip offsets, byte counts, geometry and complete bytes in all 87 cases. The fresh direct bit walker passed 336 synthetic comparisons against a regex reference and matched all 522 original real and shuffled measurements.

The original cohort exhausts the public selection in the pinned manifest. The verification broadened the measured region by adding three fixed 96-bit control offsets and a 192-bit startup window.

| Within-file comparison | Strict post-prefix wins |
| --- | ---: |
| Exact-count shuffle of 96-bit post-prefix window | 87/87 |
| Real control at bit 65536 | 87/87 |
| Real control at bit 1048576 | 85/87 |
| Real control at bit 2097152 | 86/87 |
| Real control at bit 4194304 | 86/87 |
| Real control at bit 8388608 | 87/87 |
| Exact-count shuffle of 192-bit post-prefix window | 87/87 |

The 192-bit real window leaves the longest zero run unchanged on all 87 files. The first bits of the 96-bit post-prefix windows contain at least 17 consecutive zeros in 87/87 cases. Of the 435 fixed deeper windows, one begins with at least 17 zeros: ID 7270 has a 19-bit run at bit 2,097,152, with a one at the preceding bit. It also exceeds its own post-prefix maximum at bit 4,194,304. There are 431/435 post-prefix wins against deeper real windows. The tested windows end at fixed boundaries, and the four 47-zero files provide limited support for comparing modes. This verifies literal bit statistics. It leaves marker meaning, initialization fields and the first physical coded sample open. No private inputs were used.

## Reproduce

At the pinned revision, prepare the verified published CC0 cache described in README.md. Save this script in scratch outside the checkout and then run `python -I -B PATH_TO_VERIFY.py` from the repository root. It prints one JSON row per file and window. Each stats array is `[ones, changes, alternating_runs, max_zero, max_one, max_alternating, initial_zeros, qualifying_intervals]`. Compare the post-prefix `max_zero` with the paired shuffle and each deeper real window. All intervals are half-open and window-relative.

```python
import csv, hashlib, json, random, re, sys
from pathlib import Path
sys.path.insert(0, str(Path("tools").resolve()))
from strip_start_audit import independent_strips
from orf_tokens import locate_data
from orf_signature import Tiff

def zeros(x):
    out = []
    start = None
    for j,v in enumerate(x):
        if not v and start is None:
            start = j
        if v and start is not None:
            out.append((start,j))
            start = None
    if start is not None:
        out.append((start,len(x)))
    return out

def stats(x):
    spans = zeros(x)
    lengths = [r-l for l,r in spans]
    changes = [int(a!=b) for a,b in zip(x,x[1:])]
    alt = zeros([1-v for v in changes])
    return [sum(x),sum(changes),len(alt),max(lengths,default=0),
            max((r-l for l,r in zeros([1-v for v in x])),default=0),
            max((r-l+1 for l,r in alt),default=0),
            spans[0][1] if spans and spans[0][0]==0 else 0,
            [(l,r) for l,r in spans if r-l>=24]]

for phase in range(8):
    for n in (0,1,16,17,18,23,24,25,38,39,47,95,96,192):
        for end in ("","1","1"+"0"*24+"1"):
            s = "1"*phase+"0"*n+end
            assert zeros(list(map(int,s))) == [m.span() for m in re.finditer("0+",s)]

root = Path("/workspace/orf-sample-cache")
idx = json.loads((root/"index.json").read_text())
files = {}
for r in csv.DictReader(open("samples/manifest.csv",newline="")):
    if (r["source"],r["licence"],r["size_class"]) == ("pixls","CC0","variable"):
        k = r["pixls_name"],r["sha256"]
        assert files.setdefault(r["pixls_id"],k)==k
assert len(files)==len({h for n,h in files.values()})==87
rng = [random.Random(20261021) for _ in range(3)]
for i in sorted(files,key=int):
    name,h = files[i]
    a, = [x for x in idx if x["id"]==i]
    assert (a["source"],a["licence"],a["name"],a["sha256"])==("raw.pixls.us","CC0",name,h)
    p = root/a["path"]
    assert p.resolve()==p and p.parent==root/"objects" and p.stem==h
    d = p.read_bytes()
    assert hashlib.sha256(d).hexdigest()==h
    g,b = independent_strips(d)
    off,t = max(Tiff(d).all_ifds(with_offsets=True),key=lambda q:sum(q[1].get(0x117) or []))
    assert (off,t[273],t[279])==(g["selected_ifd"],g["strip_offsets"],g["strip_byte_counts"])
    assert locate_data(d)==(g["width"],g["height"],b)
    def bit(j):
        return (b[j//8]>>(7-j%8))&1
    z = next(j for j in range(len(b)*8) if bit(j))
    assert z in (39,47)
    for k,offsets in enumerate(((z+1,65536,1048576),(2097152,4194304,8388608),(z+1,))):
        n = 192 if k==2 else 96
        for o in offsets:
            if o+n>8*len(b):
                print(json.dumps([i,h,z,n,o,"short"]))
                continue
            x = [bit(j) for j in range(o,o+n)]
            y = x.copy()
            rng[k].shuffle(y)
            assert sum(x)==sum(y)
            print(json.dumps([i,h,z,n,o,stats(x),stats(y)]))
```
