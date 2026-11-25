"""E4: Structure of the Lehman/Harvey search space D = union over (a,b), ab<=r, of the exponent windows
   d in [aN+b - ceil(sqrt(4abN)) - L_ab, aN+b - ceil(sqrt(4abN))],  L_ab = N^{1/2}/(4 r sqrt(ab)),
 where the true d* = aN+b-(aq+bp) satisfies alpha^{d*} = 1 (mod p).  A BSGS/difference-cover search with
 baby set B, giant set G needs D subset of G - B.  Harvey (r=N^{1/5}) gets |B|=|G|=N^{1/5}; a full sqrt for
 r=N^{1/3} (|D|~N^{1/3}) would give N^{1/6}.  We measure: #windows R, total length |D|, and the
 spacing between window positions (if windows clustered within m=sqrt|D| of each other, an interval baby
 set could share giant steps; if spacing >> m, every window needs its own giant step => cost >= R).
"""
import math, random
from sympy import nextprime
from math import isqrt

def ceil_sqrt(n):
    s = isqrt(n); return s if s*s == n else s+1

for nb in [40, 50, 60]:
    rnd = random.Random(nb)
    p = nextprime(rnd.getrandbits(nb//2-2) | 1 << (nb//2-3)); q = nextprime(rnd.getrandbits(nb//2+2) | 1 << (nb//2+1)); N = p*q
    if p > q: p, q = q, p
    for expo in [1/5, 1/4, 1/3]:
        r = max(2, int(N**expo))
        assert (N/r)**0.5 <= p
        pos = []; tot = 0; found = None
        for a in range(1, r+1):
            for b in range(1, r//a + 1):
                c = a*N + b - ceil_sqrt(4*a*b*N)
                L = N**0.5/(4*r*math.sqrt(a*b))
                pos.append(c); tot += L + 1
                d = a*N + b - (a*q + b*p)
                if c - L - 1 <= d <= c and found is None: found = (a, b)
        pos.sort()
        gaps = [y - x for x, y in zip(pos, pos[1:])]
        m = math.sqrt(tot)
        close = sum(g < m for g in gaps)
        print(f"nb={nb} r=N^{expo:.3f}={r}: windows R={len(pos)}, |D|~{tot:.0f} (log_N={math.log(tot)/math.log(N):.3f}), "
              f"sqrt|D|={m:.0f}, min gap={min(gaps)}, #gaps<sqrt|D|={close}, Lehman pair found={found}")
