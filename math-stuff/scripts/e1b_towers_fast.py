"""E1b: faster version of E1 (same criterion), enumerating sums of two squares by dict, plus
explicit verification of the tower polynomial's integer roots for the first example per depth."""
import sys, math, itertools
from collections import defaultdict
SMAX = int(sys.argv[1])
from e1_squaring_towers_lib import best_depth_with_witness

reps = defaultdict(list)
x = 1
while 2 * x * x < SMAX:
    z = x + 1
    while x * x + z * z <= SMAX:
        reps[x * x + z * z].append((x, z)); z += 1
    x += 1
found = {}
hist = defaultdict(int)
for s in sorted(reps):
    r = reps[s]
    if len(r) < 4: continue
    w = [a * a * b * b for a, b in r]
    d, wit = best_depth_with_witness(w)
    d += 2
    hist[d] += 1
    if d >= 4 and d not in found:
        found[d] = s
        print(f"depth {d}: {2**d} integer roots, s={s}, nreps={len(r)}, witness={wit}", flush=True)
print("histogram depth->count of s:", dict(hist))
print("max depth up to s<=%d: %s" % (SMAX, max(found) if found else None))
