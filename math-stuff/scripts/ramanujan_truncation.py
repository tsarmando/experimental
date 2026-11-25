"""Ramanujan expansion  sigma(N)/N = zeta(2) * sum_{q>=1} c_q(N)/q^2,  c_q(N) Ramanujan sum.
Each c_q(N) = sum_{d | gcd(q,N)} mu(q/d) d is computable WITHOUT factoring N (only gcd, and q is small).
Exact identity for the truncation:
   sum_{q<=Q} c_q(N)/q^2 = sum_{d|N, d<=Q} (1/d) * sum_{m<=Q/d} mu(m)/m^2
so a divisor d of N influences the truncated sum only if d <= Q.  For N=pq (p<q) every truncation
with Q<p is the SAME function of Q for all such N  -> zero information about p until Q>=p.
This is the archimedean/analytic obstruction in its simplest form (Q ~ smallest factor = trial division)."""
import math, sys
from fractions import Fraction as F

def mu(n):
    r, m, p = 1, n, 2
    while p*p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0: return 0
            r = -r
        p += 1
    return -r if m > 1 else r

def c(q, N):
    g = math.gcd(q, N)
    return sum(mu(q//d)*d for d in range(1, g+1) if g % d == 0 and q % d == 0)

def main(out):
    Ns = [101*103, 101*107, 103*109, 997*1009]
    for Q in (50, 100, 102, 104, 110):
        vals = [sum(F(c(q, N), q*q) for q in range(1, Q+1)) for N in Ns]
        same = len(set(vals)) == 1
        out.write(f"Q={Q}: truncated sums identical across N={Ns}: {same}\n")
    # verify exact identity for one N
    N, Q = 101*103, 150
    lhs = sum(F(c(q, N), q*q) for q in range(1, Q+1))
    rhs = sum(F(1, d)*sum(F(mu(m), m*m) for m in range(1, Q//d+1)) for d in (1, 101, 103, N) if d <= Q)
    out.write(f"identity check N={N}, Q={Q}: {lhs == rhs}\n")

if __name__ == "__main__":
    with open(sys.argv[1], "w") as f: main(f)
