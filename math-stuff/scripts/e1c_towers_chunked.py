"""E1c: chunked/parallel version of E1b for s up to SMAX, keeping only s with >=8 representations
(needed for depth>=5, i.e. 32 integer roots).  Reports depth histogram among those s."""
import sys, math
from collections import defaultdict
from multiprocessing import Pool
sys.path.insert(0, __import__('os').path.dirname(__file__))
from e1_squaring_towers_lib import best_depth_with_witness
SMAX = int(sys.argv[1]); CH = 5_000_000
def work(L):
    R = L + CH; reps = defaultdict(list)
    x = 1
    while 2 * x * x < R:
        zlo = max(x + 1, math.isqrt(max(0, L - x * x - 1)))
        z = zlo
        while x * x + z * z < R:
            v = x * x + z * z
            if v >= L: reps[v].append((x, z))
            z += 1
        x += 1
    hist = defaultdict(int); best = (0, None)
    for s, r in reps.items():
        if len(r) < 8: continue
        d, wit = best_depth_with_witness([a*a*b*b for a, b in r]); d += 2
        hist[d] += 1
        if d > best[0]: best = (d, (s, len(r), wit))
    return dict(hist), best
if __name__ == '__main__':
    H = defaultdict(int); B = (0, None)
    with Pool(18) as pool:
        for h, b in pool.imap_unordered(work, range(1, SMAX, CH)):
            for k, v in h.items(): H[k] += v
            if b[0] > B[0]: B = b; print("new best", b, flush=True)
    print("SMAX", SMAX, "hist (s with >=8 reps):", dict(H)); print("best", B)
