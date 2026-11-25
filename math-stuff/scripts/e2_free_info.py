"""E2: How much 'free' (poly-time, factoring-free) information about p mod s exists, vs. the
(1/4)log2 N bits Coppersmith/CHN (divisors in residue classes) needs?
Public constraint per small prime l (l !| N): p+q = x + N/x mod l for some x in F_l^*, equivalently
(p+q)^2 - 4N is a square mod l.  We count admissible residues of S=p+q mod l and of p mod l,
and accumulate the information (bits) over s = prod l until log2 s >= (1/4) log2 N.
Also verify on actual semiprimes that the true residue is always admissible (sanity).
"""
import math, random
from sympy import primerange, nextprime

def admissible_S(N, l):
    return {(x + N*pow(x, -1, l)) % l for x in range(1, l)}

for nb in [64, 128, 256, 512, 1024, 2048]:
    rnd = random.Random(nb)
    p = nextprime(rnd.getrandbits(nb//2) | 1 << (nb//2-1)); q = nextprime(rnd.getrandbits(nb//2) | 1 << (nb//2-1)); N = p*q
    target = nb/4
    logs = 0.0; info = 0.0; k = 0
    for l in primerange(3, 10**7):
        if N % l == 0: continue
        A = admissible_S(N, l) if l < 2000 else None
        if A is not None:
            assert (p+q) % l in A
            frac = len(A)/l
        else:
            frac = ((l+1)/2)/l if pow(N, (l-1)//2, l) == 1 else ((l-1)/2)/l  # (l±1)/2 values
        logs += math.log2(l); info += -math.log2(frac); k += 1
        if logs >= target: break
    print(f"nb={nb}: need {target:.0f} bits of p mod s; s=primorial-ish of {k} primes; free info = {info:.1f} bits "
          f"=> residual enumeration 2^{logs-info:.1f} (vs N^(1/4)=2^{target:.0f}); saving factor 2^{info:.1f}")
