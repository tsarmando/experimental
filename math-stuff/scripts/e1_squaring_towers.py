"""E1: integer analogue of the systematic equation x^q - x = prod(x-a).
Over F_q, x^q - x has SLP length ~log2 q and q distinct roots, all in the base field.
Over Z we ask: a depth-K tower f_1 = x^2, f_{k+1} = (f_k - c_k)^2 (monic quadratic in f_k,
constants absorbed), of SLP length ~2K, with 2^K DISTINCT INTEGER roots (symmetric root set).
Root condition (derived in REPORT): 2^{K-1} squares y_i paired with common sum s; pair values
w = y(s-y) paired with common sum sigma; next values v=(w-sigma/2)^2 paired with common sum; ...
We search s <= SMAX for the largest K achievable.  K=1..3 trivial, K=4 = 16 roots, K=5 = 32 roots.
"""
import sys, math, itertools
from collections import defaultdict
SMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000

def reps(s):
    out = []
    x = 0
    while 2 * x * x <= s:
        z2 = s - x * x
        z = math.isqrt(z2)
        if z * z == z2 and z != x:
            out.append((x, z))
        x += 1
    return out

def best_depth(vals, depth_needed_pairs):
    """vals: list of values at current level (one per block). Return max further depth achievable.
    A further level needs pairs of blocks with common sum; pairs with given sum are disjoint."""
    if len(vals) < 2:
        return 0
    best = 1  # any two blocks can be combined by one more level (choose centre = their mean)
    sums = defaultdict(list)
    for i, j in itertools.combinations(range(len(vals)), 2):
        sums[vals[i] + vals[j]].append((vals[i], vals[j]))
    for sig, prs in sums.items():
        if len(prs) >= 2:
            # recurse on block values (a - sig/2)^2 ; use 4*(...) to stay integral
            nv = [(2 * a - sig) ** 2 for a, b in prs]
            best = max(best, 1 + best_depth(nv, None))
    return best

records = {}
for s in range(1, SMAX + 1):
    r = reps(s) if s % 4 != 3 else []
    if len(r) < 4:
        continue
    # 0 allowed as root x=0 only once -> exclude reps with x==0 to keep 2^K distinct roots
    r = [(x, z) for x, z in r if x > 0]
    if len(r) < 4:
        continue
    w = [x * x * z * z for x, z in r]
    # level-2 blocks = pairs (x^2, z^2) summing to s, value w; depth = 2 + further
    d = 2 + best_depth(w, None)
    if d >= 4 and (d not in records):
        records[d] = (s, r)
        print(f"depth {d} ({2**d} integer roots, SLP ~{2*d} ops): s={s} reps={r}", flush=True)
    if 5 in records and d >= 5 and s > records[5][0] and len(records) > 2:
        pass
print("max depth found up to s<=%d: %s" % (SMAX, max(records) if records else None))
