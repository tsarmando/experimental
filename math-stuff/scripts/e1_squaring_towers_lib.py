import itertools
from collections import defaultdict
def best_depth_with_witness(vals):
    if len(vals) < 2: return 0, None
    best, wit = 1, None
    sums = defaultdict(list)
    for i, j in itertools.combinations(range(len(vals)), 2):
        sums[vals[i] + vals[j]].append((vals[i], vals[j]))
    for sig, prs in sums.items():
        if len(prs) >= 2:
            nv = [(2 * a - sig) ** 2 for a, b in prs]
            d, w2 = best_depth_with_witness(nv)
            if 1 + d > best: best, wit = 1 + d, (sig, prs, w2)
    return best, wit
