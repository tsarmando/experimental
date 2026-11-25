"""E5: check Gemini's claim that the b=1 slice T={c_{a,1}: r/2<=a<=r}, c_{a,1}=aN+1-ceil(sqrt(4aN)),
has O(r) (or zero) nontrivial additive quadruples c1+c4=c2+c3 at r ~ N^{1/3}. This would force any integer
difference cover T within G-B to have max(|G|,|B|)=Omega(r^{2/3}) (KST), i.e. Omega(N^{2/9}) at r=N^{1/3}."""
import random
from math import isqrt
from collections import defaultdict
from sympy import nextprime
def cs(n):
    s = isqrt(n); return s if s*s == n else s+1
for nb in [30, 36, 42]:
    rnd = random.Random(nb)
    N = nextprime(rnd.getrandbits(nb//2) | 1 << (nb//2-1)) * nextprime(rnd.getrandbits(nb//2) | 1 << (nb//2-1))
    for cfac in [0.25, 1.0, 4.0]:
        r = int(cfac * N**(1/3))
        T = [a*N + 1 - cs(4*a*N) for a in range(max(1, r//2), r+1)]
        sums = defaultdict(int)
        for i in range(len(T)):
            for j in range(i+1, len(T)):
                sums[T[i]+T[j]] += 1
        quads = sum(v*(v-1)//2 for v in sums.values())
        print(flush=True, *[f"nb={nb} r={cfac}*N^(1/3)={r} |T|={len(T)} nontrivial additive quadruples={quads}  (|T|^3 generic-AP scale={len(T)**3})"])
